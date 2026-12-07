"""Recipe studio, test 1 (runs inside a Hugging Face GPU job).

Stage A  Z-Image-Turbo: three candidate brand looks ("sets"), two seeds each, vanilla panna cotta.
Stage A2 Z-Image-Turbo: same seed and prompt as the first look, only the flavour words changed (consistency by prompt).
Stage B  Qwen-Image-Edit-2511: the first look's image edited into three flavours (consistency by editing).
Outputs are uploaded after each stage, so a timeout keeps what is finished.
"""
import os
import shutil
import tarfile
import time
from pathlib import Path

import torch
from huggingface_hub import HfApi

REPO = os.environ['REPO']
TAG = os.environ.get('TAG', 'recipe_test1')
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


COMMON_TAIL = ('Overhead three-quarter view at about 45 degrees, the plate centred with generous empty space around it. '
               'Shallow depth of field, crisp focus on the dessert, photorealistic, editorial cookbook photography, '
               'minimal and elegant composition, no text, no people, no hands.')

SETS = {
    'ivory': ('Seamless warm cream background, soft diffused natural window light from the upper left, a gentle soft '
              'shadow falling to the lower right. Wide matte off-white handmade stoneware plate with a thin raised rim.'),
    'moody': ('Dark charcoal slate surface, low-key chiaroscuro lighting from the left, deep soft shadows. Wide matte '
              'charcoal-black stoneware plate with a thin raised rim.'),
    'sage': ('Seamless pale sage-green linen background, bright airy soft daylight from above, faint soft shadow. Wide '
             'glossy pale blush-pink ceramic plate with a scalloped rim.'),
}

DESSERT = {
    'vanilla': ('a single unmoulded vanilla panna cotta, ivory white, glossy and silky, made in a tall fluted dariole '
                'mould with crisp vertical ridges, standing in the centre of the plate. A shallow pool of glossy amber '
                'caramel sauce around its base and a split vanilla pod resting beside it.'),
    'chocolate': ('a single unmoulded dark chocolate panna cotta, deep cocoa brown, glossy and silky, made in a tall '
                  'fluted dariole mould with crisp vertical ridges, standing in the centre of the plate. A shallow pool '
                  'of glossy dark chocolate sauce around its base and a few curls of dark chocolate on top.'),
    'pistachio': ('a single unmoulded pistachio panna cotta, pale pistachio green, glossy and silky, made in a tall '
                  'fluted dariole mould with crisp vertical ridges, standing in the centre of the plate. A shallow pool '
                  'of glossy pistachio cream sauce around its base and chopped bright green pistachios on top.'),
    'raspberry': ('a single unmoulded raspberry panna cotta, soft pink, glossy and silky, made in a tall fluted dariole '
                  'mould with crisp vertical ridges, standing in the centre of the plate. A shallow pool of glossy ruby '
                  'red raspberry coulis around its base and three fresh raspberries on top.'),
}


def prompt(dessert, look):
    return f'Professional food photograph of {DESSERT[dessert]} {SETS[look]} {COMMON_TAIL}'


def stage_a():
    from diffusers import ZImagePipeline
    log('loading Z-Image-Turbo')
    pipe = ZImagePipeline.from_pretrained('Tongyi-MAI/Z-Image-Turbo', torch_dtype=torch.bfloat16, low_cpu_mem_usage=False)
    pipe.to('cuda')
    log('loaded')
    d = OUT / 'A_looks'
    d.mkdir(exist_ok=True)
    for look in SETS:
        for seed in (11, 42):
            t = time.time()
            img = pipe(prompt=prompt('vanilla', look), height=1280, width=1280, num_inference_steps=9, guidance_scale=0.0,
                       generator=torch.Generator('cuda').manual_seed(seed)).images[0]
            img.save(d / f'{look}_vanilla_s{seed}.png')
            log('A', look, seed, f'{time.time() - t:.1f}s')
    d2 = OUT / 'A2_same_seed'
    d2.mkdir(exist_ok=True)
    for flavour in ('vanilla', 'chocolate', 'pistachio', 'raspberry'):
        img = pipe(prompt=prompt(flavour, 'ivory'), height=1280, width=1280, num_inference_steps=9, guidance_scale=0.0,
                   generator=torch.Generator('cuda').manual_seed(11)).images[0]
        img.save(d2 / f'ivory_{flavour}_s11.png')
        log('A2', flavour)
    (OUT / 'prompts.txt').write_text('\n\n'.join(f'{k}/{f}: {prompt(f, k)}' for k in SETS for f in DESSERT))
    del pipe
    torch.cuda.empty_cache()
    shutil.rmtree(Path.home() / '.cache/huggingface/hub/models--Tongyi-MAI--Z-Image-Turbo', ignore_errors=True)


EDITS = {
    'chocolate': ('Turn the panna cotta into a dark chocolate panna cotta: deep glossy cocoa-brown colour, the caramel '
                  'sauce becomes a glossy dark chocolate sauce, and replace the vanilla pod with a few curls of dark '
                  'chocolate on top.'),
    'pistachio': ('Turn the panna cotta into a pistachio panna cotta: pale pistachio-green colour, the caramel sauce '
                  'becomes a glossy pistachio cream sauce, and replace the vanilla pod with chopped bright green '
                  'pistachios on top.'),
    'raspberry': ('Turn the panna cotta into a raspberry panna cotta: soft pink colour, the caramel sauce becomes a glossy '
                  'ruby-red raspberry coulis, and replace the vanilla pod with three fresh raspberries on top.'),
}
KEEP = (' Keep everything else exactly the same: the same fluted mould shape and size, the same plate, the same '
        'background, the same lighting, shadows and camera angle. Photorealistic.')


def stage_b():
    from diffusers import QwenImageEditPlusPipeline
    from PIL import Image
    log('loading Qwen-Image-Edit-2511')
    pipe = QwenImageEditPlusPipeline.from_pretrained('Qwen/Qwen-Image-Edit-2511', torch_dtype=torch.bfloat16)
    pipe.to('cuda')
    log('loaded')
    master = Image.open(OUT / 'A_looks' / 'ivory_vanilla_s11.png').convert('RGB')
    d = OUT / 'B_edits'
    d.mkdir(exist_ok=True)
    for flavour, instr in EDITS.items():
        t = time.time()
        with torch.inference_mode():
            img = pipe(image=[master], prompt=instr + KEEP, generator=torch.manual_seed(0), true_cfg_scale=4.0,
                       negative_prompt=' ', num_inference_steps=40, guidance_scale=1.0, num_images_per_prompt=1).images[0]
        img.save(d / f'ivory_{flavour}_edit.png')
        log('B', flavour, f'{time.time() - t:.1f}s', img.size)


if __name__ == '__main__':
    log('gpu', torch.cuda.get_device_name(0), 'torch', torch.__version__)
    import diffusers
    import transformers
    log('diffusers', diffusers.__version__, 'transformers', transformers.__version__)
    stage_a()
    upload('A')
    stage_b()
    upload('B')
    log('done')
