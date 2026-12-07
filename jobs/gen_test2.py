"""Recipe studio, test 2: the brand look = cream home kitchen, hyper-real, refined plating that a home cook can copy.
Z-Image-Turbo only (candidates for the master shot). Prompts are built from SET (the fixed brand scene) + DISH (plating).
"""
import os
import tarfile
import time
from pathlib import Path

import torch
from huggingface_hub import HfApi

REPO = os.environ['REPO']
TAG = os.environ.get('TAG', 'recipe_test2')
OUT = Path('/work/out')
OUT.mkdir(parents=True, exist_ok=True)
api = HfApi()
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


CAMERA = ('Hyper-realistic professional food photograph, shot on a full-frame camera with a 100mm macro lens at f/2.8, '
          'soft natural daylight, true-to-life colour, real food textures, natural reflections and tiny real '
          'imperfections, not CGI, not illustrated, no text, no people, no hands.')

SET = {
    'counter45': ('Setting: a bright, warm cream-toned home kitchen. The plate rests on a honed cream travertine '
                  'countertop. Behind it, softly out of focus, cream shaker-style cabinets, a cream zellige tile '
                  'backsplash, a small ceramic jug with a sprig of thyme and warm brass details. Morning window light '
                  'from the left, gentle soft shadows. Camera at a 45-degree angle, the plate in the lower centre with '
                  'generous space around it. Palette: cream, ivory, warm beige, soft brass.'),
    'low30': ('Setting: a bright, warm cream-toned home kitchen. The plate rests on a honed cream travertine countertop '
              'beside a folded oatmeal linen napkin and a vintage brass dessert spoon. Behind it, deep and softly out of '
              'focus, cream cabinets, a window with sheer curtains and a few copper pans. Side light from a window on '
              'the right. Camera low at about 30 degrees, the dessert sharp in the foreground. Palette: cream, ivory, '
              'warm beige, brass.'),
    'tight60': ('Setting: a cream home kitchen. The plate rests on a honed cream travertine countertop with a corner of '
                'an oatmeal linen napkin, the kitchen behind only a soft cream blur. Soft diffused window light from the '
                'upper left. Camera at about 60 degrees, close and tight on the plate, the plate filling most of the '
                'frame. Palette: cream, ivory, warm beige.'),
}

PLATE = 'a wide-rimmed matte ivory handmade stoneware plate with a subtle speckle'

DISH = {
    'vanilla': ('Plating with Michelin-star restraint and precision, yet realistic and achievable at home: a single '
                'vanilla bean panna cotta unmoulded from a small smooth dome mould, ivory white with fine black vanilla '
                'seed flecks, satin-smooth with a gentle natural wobble, placed slightly off-centre on {plate}, lots of '
                'negative space. A neat glossy pool of amber salted caramel sauce spooned beside it, three small sauce '
                'dots in a curve, a thin crisp golden almond tuile leaning against the panna cotta, and one tiny edible '
                'flower.'),
}


def prompt(dish, s):
    return f'{CAMERA} {DISH[dish].format(plate=PLATE)} {SET[s]}'


if __name__ == '__main__':
    from diffusers import ZImagePipeline
    log('gpu', torch.cuda.get_device_name(0))
    pipe = ZImagePipeline.from_pretrained('Tongyi-MAI/Z-Image-Turbo', torch_dtype=torch.bfloat16, low_cpu_mem_usage=False)
    pipe.to('cuda')
    log('loaded')
    jobs = [(s, seed, 1440, 1152) for s in SET for seed in (7, 23, 51)] + [('counter45', 7, 1152, 1440),
                                                                           ('low30', 7, 1152, 1440)]
    for s, seed, w, h in jobs:
        img = pipe(prompt=prompt('vanilla', s), height=h, width=w, num_inference_steps=9, guidance_scale=0.0,
                   generator=torch.Generator('cuda').manual_seed(seed)).images[0]
        name = f'{s}_vanilla_s{seed}_{"land" if w > h else "port"}.png'
        img.save(OUT / name)
        log(name)
    (OUT / 'prompts.txt').write_text('\n\n'.join(f'{s}: {prompt("vanilla", s)}' for s in SET))
    tar = Path(f'/work/{TAG}.tar.gz')
    with tarfile.open(tar, 'w:gz') as t:
        t.add(OUT, arcname=TAG)
    api.upload_file(path_or_fileobj=str(tar), path_in_repo=f'recipe/outputs_{TAG}_A.tar.gz', repo_id=REPO,
                    repo_type='dataset', commit_message=f'{TAG}')
    log('uploaded')
