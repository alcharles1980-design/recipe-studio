"""Edit job (Albert, 10 Dec 2026: "Edit the base out"): remove the biscuit layer that Z-Image drew under the crustless
Basque (02) and Japanese (03) slices, from retake picks r3. Usage: python spec_cheesecake_nobase.py OUT.json"""
import json
import sys

KEEP = ('Keep everything else exactly the same: the plate, the background, the lighting, the camera angle, the top of '
        'the slice and its colour.')
EDIT = ('Replace the biscuit crumb layer at the bottom of the cheesecake slice with more of the same {f}, so the {f} '
        'reaches all the way down to the plate with a thin, smooth, lightly browned bottom edge.')
spec = {'edits': {'from': '02_basque_r3', 'keep': KEEP, 'items':
                  [{'name': f'02_basque_nb{s}', 'src': '02_basque_r3', 'seed': s, 'prompt': EDIT.format(f='creamy pale filling')}
                   for s in (0, 1, 2)] +
                  [{'name': f'03_japanese_nb{s}', 'src': '03_japanese_r3', 'seed': s, 'prompt': EDIT.format(f='airy pale golden sponge')}
                   for s in (0, 1, 2)]}}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    print('edits', len(spec['edits']['items']))
