"""Build the spec for the first full set: 10 panna cotta variations in the house style."""
import json
import sys
from house_style import CARD, COVER, KEEP, edit_prompt, master_prompt

VANILLA = ('a single vanilla bean panna cotta unmoulded from a smooth dome mould, ivory with fine black vanilla seed '
           'flecks, satin-smooth with a gentle natural wobble')
V_SAUCE = 'amber salted caramel sauce'
V_GARNISH = ('a thin shard of golden caramel brittle standing upright at an angle and a few flakes of sea salt.')
# House rule (Albert, 7 Dec 2026): covers show the whole dessert - no spoon, no bite taken.
COVER_EXTRA = 'The dessert is whole and untouched, with no spoon or cutlery anywhere in the frame.'

FLAVOURS = [  # garnish wording = the version behind each published photo (04, 05, 07 from v7; 03 from v6)
    ('02_chocolate', 'a dark chocolate panna cotta with a smooth, satin cocoa-brown surface and a perfectly even colour',
     'glossy dark chocolate sauce',
     'four or five small, short, flaky dark chocolate shavings with soft irregular edges, as made by pulling a vegetable peeler along a bar, and a pinch of flaky sea salt.'),
    ('03_pistachio', 'a pistachio panna cotta in a soft, muted, natural pistachio green with a perfectly smooth, even colour',
     'pale green pistachio cream sauce',
     # v6 (review 3): v4 came out like candy pieces; ask for matte, natural, unglazed kernels
     'a small scatter of roughly chopped natural roasted pistachio kernels, about a teaspoon: matte, unglazed, irregular pieces with dull green and pale-yellow centres and thin papery purple-brown skin on some edges.'),
    ('04_espresso', 'an espresso panna cotta in a soft cafe-au-lait coffee colour with a perfectly smooth, even colour',
     'glossy dark espresso caramel sauce',
     # v6 (review 3): beans came out a third of the top's width; give their size against the top
     'four small chocolate-coated coffee beans, each smooth all over with a glossy dark chocolate shell, slightly oval, grouped just off centre, each only about one fifth of the width of the top, and a light dusting of cocoa powder.'),
    ('05_coconut', 'a coconut panna cotta, pure snow white, satin-smooth with a perfectly even colour',
     'glossy pale golden coconut caramel sauce',
     # v6 (review 3): v5 read as rice and chives; ask for fine dry shreds and fine dark zest threads
     'a small, neat pinch of fine, dry, golden-brown toasted desiccated coconut shreds, as fine as grated parmesan, on the centre of the top.'),
    ('06_mango', 'a mango panna cotta in a soft pastel mango yellow with a perfectly smooth, even colour',
     'glossy bright orange mango coulis', 'three small neat cubes of fresh mango and one tiny mint leaf.'),
    ('07_matcha', 'a matcha panna cotta in a soft natural matcha green with a perfectly smooth, even colour',
     'glossy deep green matcha sauce',
     # v6 (review 3): v4 had a coarse crust down the sides and a thick curl; keep the sides clean, the shard flat
     'a very light, thin, sifted dusting of matcha powder on the flat top surface only, the sides smooth and clean, and one small, thin, flat, irregular snapped piece of plain white chocolate lying flat on the top.'),
    ('08_raspberry', 'a raspberry panna cotta in a soft natural raspberry pink with a perfectly smooth, even, uniform colour',
     'glossy ruby-red raspberry coulis', 'two fresh raspberries and one tiny mint leaf.'),
    ('09_passionfruit', 'a passion fruit panna cotta, ivory white, satin-smooth with a perfectly even colour',
     'glossy golden-yellow passion fruit sauce dotted with black passion fruit seeds',
     'a small dollop of glossy passion fruit pulp with its black seeds sitting on top of the dome, and no spoon.'),
    ('10_blueberry', 'a blueberry panna cotta in a soft natural lilac-purple with a perfectly smooth, even, uniform colour',
     'glossy deep violet blueberry compote with a few whole blueberries',
     'a few fresh blueberries with a natural bloom and one tiny mint leaf.'),
]

spec = {
    'masters': [{'name': f'01_vanilla_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH, COVER_EXTRA), 'w': COVER[0],
                'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': '01_vanilla_s7', 'keep': KEEP,
              'items': [{'name': n, 'prompt': edit_prompt(d, s, g)} for n, d, s, g in FLAVOURS]},
}
# v4 (7 Dec 2026, review round 2): flavours other than vanilla start from a CLEAN base (no specks, bare top),
# made from the vanilla master, so vanilla seeds never carry over.
CLEAN = ('Change only the dessert and its top: make the panna cotta a plain, smooth, uniform ivory-white with a '
         'perfectly even colour, and remove everything on top so the top is bare and smooth. Keep the amber caramel '
         'sauce pool exactly as it is.')
if __name__ == '__main__':
    # Modes (see docs/WORKFLOW.md):
    #   OUT.json                                   masters + covers + edits from the master (first look only)
    #   OUT.json --masters-only                    masters + covers, no edits (step 2)
    #   OUT.json --clean-only [--from NAME]        the clean base from the approved master (step 3); launch with the
    #                                              master PNG as an extra so the job finds recipe/<tag>_<NAME>.png
    #   OUT.json --from-image NAME [--only 02,03] [--seeds 0,1,2]   all flavours from the retouched base (step 4)
    #   --chain-clean / --edits-only               older modes, kept so jobs v4 / v3 can be re-made
    master = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else spec['edits']['from']
    if '--masters-only' in sys.argv:
        spec = {k: spec[k] for k in ('masters', 'covers')}
    elif '--clean-only' in sys.argv:
        spec = {'edits': {'from': master, 'keep': KEEP,
                          'items': [{'name': f'00_clean_s{sd}', 'prompt': CLEAN, 'seed': sd} for sd in (0, 1)]}}
    elif '--chain-clean' in sys.argv:        # python spec_pannacotta.py OUT.json --chain-clean --only 02,03 --seeds 0,1
        only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
        seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
        items = [{'name': f'00_clean_s{sd}', 'prompt': CLEAN, 'seed': sd} for sd in (0, 1)]
        items += [dict(it, name=f"{it['name']}_s{sd}", seed=sd, **{'from': '00_clean_s0'})
                  for it in spec['edits']['items'] if not only or it['name'][:2] in only for sd in seeds]
        spec = {'edits': {'from': spec['edits']['from'], 'keep': KEEP, 'items': items}}
    elif '--from-image' in sys.argv:        # v6: edit from an uploaded, retouched clean base (jobs/launch.py extras)
        name = sys.argv[sys.argv.index('--from-image') + 1]
        only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
        seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
        spec = {'edits': {'from': name, 'keep': KEEP,
                          'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items']
                                    if not only or it['name'][:2] in only for sd in seeds]}}
    elif '--edits-only' in sys.argv:          # re-edit from an approved master, several seeds per flavour
        seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
        spec = {'edits': {'from': spec['edits']['from'], 'keep': KEEP,
                          'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items'] for sd in seeds]}}
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    eds = spec.get('edits', {}).get('items', [])
    print('masters', len(spec.get('masters', [])), 'covers', len(spec.get('covers', [])), 'edits', len(eds),
          f"(from {spec['edits']['from']})" if eds else '')
