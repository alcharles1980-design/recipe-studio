"""Recipe studio photo job (runs inside a Hugging Face GPU job). Reads /work/recipe/<TAG>.json:

{
  "masters": [{"name": "vanilla_s7", "prompt": "...", "w": 1792, "h": 896, "seed": 7}, ...],   # Z-Image-Turbo
  "covers":  [{"name": "cover_s7", "prompt": "...", "w": 1440, "h": 1152, "seed": 7}, ...],    # Z-Image-Turbo
  "edits":   {"from": "vanilla_s7", "keep": "...",                                              # Qwen-Image-Edit-2511
              "items": [{"name": "02_chocolate", "prompt": "..."}, ...]}                         #  + Lightning 8 steps
}
Outputs (PNG) go to /work/out/<TAG>/{masters,covers,edits}; uploaded after each stage as recipe/outputs_<TAG>_<stage>.tar.gz.
"""
import json
import math
import os
import shutil
import tarfile
import time
from pathlib import Path

import torch
from huggingface_hub import HfApi

REPO = os.environ['REPO']
TAG = os.environ['TAG']
SPEC = json.loads(Path(f'/work/recipe/{TAG}.json').read_text())
OUT = Path('/work/out') / TAG
api = HfApi()
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def upload(stage):
    tar = Path(f'/work/{TAG}_{stage}.tar.gz')
    with tarfile.open(tar, 'w:gz') as t:
        t.add(OUT, arcname=TAG)
    api.upload_file(path_or_fileobj=str(tar), path_in_repo=f'recipe/outputs_{TAG}_{stage}.tar.gz', repo_id=REPO,
                    repo_type='dataset', commit_message=f'{TAG} {stage}')
    log('uploaded', stage)


def generate():
    from diffusers import ZImagePipeline
    pipe = ZImagePipeline.from_pretrained('Tongyi-MAI/Z-Image-Turbo', torch_dtype=torch.bfloat16, low_cpu_mem_usage=False)
    pipe.to('cuda')
    log('Z-Image loaded')
    for group in ('masters', 'covers'):
        d = OUT / group
        d.mkdir(parents=True, exist_ok=True)
        for it in SPEC.get(group, []):
            img = pipe(prompt=it['prompt'], height=it['h'], width=it['w'], num_inference_steps=9, guidance_scale=0.0,
                       generator=torch.Generator('cuda').manual_seed(it['seed'])).images[0]
            img.save(d / f"{it['name']}.png")
            log(group, it['name'])
    del pipe
    torch.cuda.empty_cache()
    shutil.rmtree(Path.home() / '.cache/huggingface/hub/models--Tongyi-MAI--Z-Image-Turbo', ignore_errors=True)


def edit_all():
    from diffusers import FlowMatchEulerDiscreteScheduler, QwenImageEditPlusPipeline
    from PIL import Image
    ed = SPEC['edits']
    src = OUT / 'masters' / f"{ed['from']}.png"
    if not src.exists():  # master made by an earlier job: fetched beside the spec
        src = Path(f"/work/recipe/{TAG}_{ed['from']}.png")
    master = Image.open(src).convert('RGB')
    sched = FlowMatchEulerDiscreteScheduler.from_config({
        'base_image_seq_len': 256, 'base_shift': math.log(3), 'invert_sigmas': False, 'max_image_seq_len': 8192,
        'max_shift': math.log(3), 'num_train_timesteps': 1000, 'shift': 1.0, 'shift_terminal': None,
        'stochastic_sampling': False, 'time_shift_type': 'exponential', 'use_beta_sigmas': False,
        'use_dynamic_shifting': True, 'use_exponential_sigmas': False, 'use_karras_sigmas': False})
    pipe = QwenImageEditPlusPipeline.from_pretrained('Qwen/Qwen-Image-Edit-2511', scheduler=sched, torch_dtype=torch.bfloat16)
    pipe.to('cuda')
    pipe.load_lora_weights('lightx2v/Qwen-Image-Edit-2511-Lightning',
                           weight_name='Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors')
    log('Qwen edit + Lightning loaded')
    d = OUT / 'edits'
    d.mkdir(parents=True, exist_ok=True)
    for it in ed['items']:
        t = time.time()
        if it.get('src'):  # per-item source photo uploaded beside the spec (cheesecake post, 10 Dec 2026)
            src_img = Image.open(f"/work/recipe/{TAG}_{it['src']}.png").convert('RGB')
        else:
            src_img = Image.open(d / f"{it['from']}.png").convert('RGB') if it.get('from') else master
        with torch.inference_mode():
            img = pipe(image=[src_img], prompt=it['prompt'] + ' ' + ed['keep'], generator=torch.manual_seed(it.get('seed', 0)),
                       true_cfg_scale=1.0, negative_prompt=' ', num_inference_steps=8, guidance_scale=1.0,
                       height=master.height, width=master.width).images[0]
        img.save(d / f"{it['name']}.png")
        log('edit', it['name'], f'{time.time() - t:.1f}s')


if __name__ == '__main__':
    log('gpu', torch.cuda.get_device_name(0), 'tag', TAG)
    if SPEC.get('masters') or SPEC.get('covers'):
        generate()
        upload('A')
    if SPEC.get('edits'):
        edit_all()
        upload('B')
    log('done')
