"""Second edit for the Basque slice (02): the base-removal edit left a pool of cream on the plate. Clean the plate.
Usage: python spec_cheesecake_noplate.py OUT.json"""
import json
import sys

KEEP = ('Keep everything else exactly the same: the cheesecake slice, its dark caramelised top, the plate rim, the '
        'background, the lighting and the camera angle.')
EDIT = ('Replace the pool of cream around the base of the slice with clean, smooth, empty ivory plate, so the slice stands '
        'neatly on a clean plate.')
spec = {'edits': {'from': '02_basque_nb2', 'keep': KEEP, 'items':
                  [{'name': f'02_basque_c{src[-1]}{s}', 'src': src, 'seed': s, 'prompt': EDIT}
                   for src in ('02_basque_nb2', '02_basque_nb1') for s in (0, 1, 2)]}}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    print('edits', len(spec['edits']['items']))
