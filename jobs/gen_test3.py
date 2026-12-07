"""Recipe studio, test 3: closer framing in the cream kitchen + flavour edits (fast 8-step add-on vs full 40 steps).

Stage A  Z-Image-Turbo: vanilla master candidates, close 45-degree framing (4 landscape, 2 portrait).
Stage B  Qwen-Image-Edit-2511 + Lightning 8-step LoRA: two masters x three flavours, full resolution.
Stage C  Same model without the LoRA, 40 steps: chocolate on both masters, to compare quality.
"""
import math
import os
import shutil
import tarfile
import time
from pathlib import Path

import torch
from huggingface_hub import HfApi

REPO = os.environ['REPO']
TAG = os.environ.get('TAG', 'recipe_test3')
OUT = Path('/work/out')
OUT.mkdir(parents=True, exist_ok=True)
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


CAMERA = ('Hyper-realistic professional food photograph, shot on a full-frame camera with a 100mm macro lens at f/2.8, '
          'soft natural daylight, true-to-life colour, real food textures, natural reflections and tiny real '
          'imperfections, not CGI, not illustrated, no text, no people, no hands.')
SET = ('Setting: a bright, warm cream-toned home kitchen. The plate rests on a honed cream travertine countertop. '
       'Camera at a 45-degree angle and close: the plate fills about two-thirds of the frame width, the dessert large, '
       'sharp and in the centre. Behind it, softly blurred, cream shaker-style cabinets, a cream zellige tile backsplash, '
       'a small ceramic jug with a sprig of thyme and warm brass details. Morning window light from the left, gentle soft '
       'shadows. Palette: cream, ivory, warm beige, soft brass.')
DISH = ('Plating with Michelin-star restraint and precision, yet realistic and achievable at home: a single vanilla bean '
        'panna cotta unmoulded from a small smooth dome mould, ivory white with fine black vanilla seed flecks, '
        'satin-smooth with a gentle natural wobble, on a wide-rimmed matte ivory handmade stoneware plate with a subtle '
        'speckle, lots of negative space. Glossy amber salted caramel spooned over the top so a little runs down one '
        'side into a neat pool, three small caramel dots in a curve, a thin crisp golden almond tuile set on top at an '
        'angle, and one small viola flower beside it.')
PROMPT = f'{CAMERA} {DISH} {SET}'

EDITS = {
    'chocolate': ('Change only the dessert: make it a dark chocolate panna cotta with a deep cocoa-brown satin surface '
                  '(silky, not a shiny glaze). The caramel becomes a glossy dark chocolate sauce in the same places, the '
                  'almond tuile becomes a thin crisp dark cocoa tuile, and the viola stays.'),
    'pistachio': ('Change only the dessert: make it a pistachio panna cotta in a soft natural muted pistachio green (not '
                  'neon). The caramel becomes a pale green pistachio cream sauce in the same places, add a small scatter '
                  'of roughly chopped real pistachios with purple-brown skins on top, the tuile stays, the viola stays.'),
    'raspberry': ('Change only the dessert: make it a raspberry panna cotta in a soft natural raspberry pink. The caramel '
                  'becomes a glossy ruby raspberry coulis in the same places, add two halved fresh raspberries beside it, '
                  'the tuile stays, the viola stays.'),
}
KEEP = (' Keep everything else exactly the same: the same dome shape and size, the same plate, countertop, kitchen '
        'background, lighting, shadows, framing and camera angle. Hyper-realistic food photograph.')


def stage_a():
    from diffusers import ZImagePipeline
    pipe = ZImagePipeline.from_pretrained('Tongyi-MAI/Z-Image-Turbo', torch_dtype=torch.bfloat16, low_cpu_mem_usage=False)
    pipe.to('cuda')
    log('Z-Image loaded')
    d = OUT / 'A_master'
    d.mkdir(exist_ok=True)
    for seed, w, h in [(7, 1440, 1152), (23, 1440, 1152), (51, 1440, 1152), (88, 1440, 1152), (7, 1152, 1440),
                       (23, 1152, 1440)]:
        img = pipe(prompt=PROMPT, height=h, width=w, num_inference_steps=9, guidance_scale=0.0,
                   generator=torch.Generator('cuda').manual_seed(seed)).images[0]
        name = f'vanilla_s{seed}_{"land" if w > h else "port"}.png'
        img.save(d / name)
        log('A', name)
    (OUT / 'prompt.txt').write_text(PROMPT + '\n\nEDITS:\n' + '\n'.join(f'{k}: {v}{KEEP}' for k, v in EDITS.items()))
    del pipe
    torch.cuda.empty_cache()
    shutil.rmtree(Path.home() / '.cache/huggingface/hub/models--Tongyi-MAI--Z-Image-Turbo', ignore_errors=True)


def edit(pipe, master, flavour, steps, cfg, out):
    from PIL import Image
    im = Image.open(master).convert('RGB')
    t = time.time()
    kw = dict(image=[im], prompt=EDITS[flavour] + KEEP, generator=torch.manual_seed(0), true_cfg_scale=cfg,
              negative_prompt=' ', num_inference_steps=steps, guidance_scale=1.0, num_images_per_prompt=1)
    with torch.inference_mode():
        try:
            img = pipe(**kw, height=im.height, width=im.width).images[0]
        except Exception as e:  # pipeline may not take an explicit size
            log('size kwargs refused:', type(e).__name__, str(e)[:120])
            img = pipe(**kw).images[0]
    img.save(out)
    log('edit', out.name, f'{time.time() - t:.1f}s', img.size)


def stage_bc():
    from diffusers import FlowMatchEulerDiscreteScheduler, QwenImageEditPlusPipeline
    sched = FlowMatchEulerDiscreteScheduler.from_config({
        'base_image_seq_len': 256, 'base_shift': math.log(3), 'invert_sigmas': False, 'max_image_seq_len': 8192,
        'max_shift': math.log(3), 'num_train_timesteps': 1000, 'shift': 1.0, 'shift_terminal': None,
        'stochastic_sampling': False, 'time_shift_type': 'exponential', 'use_beta_sigmas': False,
        'use_dynamic_shifting': True, 'use_exponential_sigmas': False, 'use_karras_sigmas': False})
    pipe = QwenImageEditPlusPipeline.from_pretrained('Qwen/Qwen-Image-Edit-2511', scheduler=sched, torch_dtype=torch.bfloat16)
    pipe.to('cuda')
    log('Qwen edit loaded')
    masters = [OUT / 'A_master' / 'vanilla_s7_land.png', OUT / 'A_master' / 'vanilla_s7_port.png']
    d = OUT / 'B_fast'
    d.mkdir(exist_ok=True)
    try:
        pipe.load_lora_weights('lightx2v/Qwen-Image-Edit-2511-Lightning',
                               weight_name='Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors', adapter_name='fast')
        log('lightning LoRA loaded')
        for m in masters:
            for f in EDITS:
                edit(pipe, m, f, 8, 1.0, d / f'{m.stem}_{f}_fast8.png')
        upload('B')
        pipe.unload_lora_weights()
        log('LoRA unloaded')
    except Exception as e:
        log('fast stage failed:', type(e).__name__, str(e)[:300])
    d = OUT / 'C_full'
    d.mkdir(exist_ok=True)
    for m in masters:
        edit(pipe, m, 'chocolate', 40, 4.0, d / f'{m.stem}_chocolate_full40.png')


if __name__ == '__main__':
    log('gpu', torch.cuda.get_device_name(0))
    stage_a()
    upload('A')
    stage_bc()
    upload('C')
    log('done')
