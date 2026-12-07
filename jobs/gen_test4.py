"""Recipe studio, test 4: the reference post's format (seamless cream background, high three-quarter view, plate filling
the width, dessert in a pool of sauce, garnish on top) with our own plate and mould. Z-Image-Turbo only.
Card band 1792x896 (2:1) and cover 1440x1152.
"""
import os
import tarfile
import time
from pathlib import Path

import torch
from huggingface_hub import HfApi

REPO = os.environ['REPO']
TAG = os.environ.get('TAG', 'recipe_test4')
OUT = Path('/work/out')
OUT.mkdir(parents=True, exist_ok=True)
api = HfApi()
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


CAMERA = ('Hyper-realistic professional studio food photograph for a luxury cookbook, shot on a full-frame camera with a '
          '100mm lens, true-to-life colour, real food textures, natural reflections and tiny real imperfections, not CGI, '
          'not illustrated, no text, no people, no hands.')
FORMAT = ('Seamless plain warm cream background and tabletop of exactly the same soft cream colour, no props, no kitchen, '
          'nothing else in the frame. Camera about 35 degrees above the table looking down at the plate, which appears '
          'as a wide oval centred in the frame and filling about 85 percent of the frame width. Soft, even, diffused '
          'daylight from the upper left, a soft natural shadow under the plate. Elegant, calm, minimal catalogue style.')

STYLES = {
    'dome_gold': ('a single vanilla bean panna cotta unmoulded from a smooth dome mould, ivory with fine black vanilla '
                  'seed flecks, satin-smooth with a gentle natural wobble, in the centre of a wide shallow ivory porcelain '
                  'coupe plate with a thin gold rim.'),
    'flower_ribbed': ('a single vanilla bean panna cotta unmoulded from a tall flower-shaped mould with soft rounded petal '
                      'ridges, ivory with fine black vanilla seed flecks, satin-smooth with a gentle natural wobble, in '
                      'the centre of a wide matte ivory stoneware plate with a finely ribbed rim.'),
    'bundt_scallop': ('a single vanilla bean panna cotta unmoulded from a small tall fluted bundt mould with deep crisp '
                      'ridges and a hollow centre, ivory with fine black vanilla seed flecks, satin-smooth with a gentle '
                      'natural wobble, in the centre of a wide ivory porcelain plate with a raised scalloped rim.'),
}
SAUCE = ('It stands in a wide, even, glossy pool of amber salted caramel sauce that fills the well of the plate. Garnish '
         'on top with refined restraint, achievable at home: a small curl of split vanilla pod and a thin shard of golden '
         'caramel brittle.')


def prompt(style):
    return f'{CAMERA} A dessert: {STYLES[style]} {SAUCE} {FORMAT}'


if __name__ == '__main__':
    from diffusers import ZImagePipeline
    log('gpu', torch.cuda.get_device_name(0))
    pipe = ZImagePipeline.from_pretrained('Tongyi-MAI/Z-Image-Turbo', torch_dtype=torch.bfloat16, low_cpu_mem_usage=False)
    pipe.to('cuda')
    log('loaded')
    for style in STYLES:
        for seed, w, h in [(7, 1792, 896), (23, 1792, 896), (7, 1440, 1152)]:
            img = pipe(prompt=prompt(style), height=h, width=w, num_inference_steps=9, guidance_scale=0.0,
                       generator=torch.Generator('cuda').manual_seed(seed)).images[0]
            name = f'{style}_s{seed}_{"card" if w / h > 1.5 else "cover"}.png'
            img.save(OUT / name)
            log(name)
    (OUT / 'prompts.txt').write_text('\n\n'.join(f'{s}: {prompt(s)}' for s in STYLES))
    tar = Path(f'/work/{TAG}.tar.gz')
    with tarfile.open(tar, 'w:gz') as t:
        t.add(OUT, arcname=TAG)
    api.upload_file(path_or_fileobj=str(tar), path_in_repo=f'recipe/outputs_{TAG}_A.tar.gz', repo_id=REPO,
                    repo_type='dataset', commit_message=TAG)
    log('uploaded')
