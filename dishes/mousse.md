# Dish brief: egg-free mousse, 10 variations (post 2)

Decisions: D20 (small glasses on the gold-rim plate), D21 (no egg), D22 (the 10 flavours). Albert, 7 Dec 2026 20:05.

## What it is
An airy mousse made **without eggs**: whipped heavy cream folded into a flavoured base, set in small glasses in the
fridge. What sets it, per card:
- **dark chocolate** sets itself (cocoa butter) - no gelatin;
- **gelatin** for white chocolate, caramel, pistachio and the fruit mousses;
- **mascarpone** holds cookies & cream;
- **condensed milk + lemon juice**: the acid thickens the milk proteins - no gelatin.

## Serving form for the photos (D20)
One small, clear, straight-sided glass tumbler (about 150-200 ml; 8 cm tall, 7 cm wide), filled to about 1.5 cm below
the rim, standing in the centre of the house gold-rim coupe plate; same cream background, angle and light
(`jobs/house_style.py` GLASS, KEEP_GLASS). A thin top layer (coulis, caramel, purée, compote) where the flavour has
one; a small garnish on top. Cover = the whole dessert, no spoon, no bite.

## Base patterns and ratios (serves 6; glasses of 180 ml / ¾ cup)
| Pattern | Cards | Base | Set | Checked against |
|---|---|---|---|---|
| Chocolate ganache + cream | 01 | 175 g dark chocolate (70%), chopped; 100 g milk heated until just simmering and poured over, 2 minutes, stirred smooth; cooled 15 min until just warm; folded into 300 g cream whipped with 20 g icing sugar | chocolate | eggless chocolate mousse recipes melt dark chocolate into hot cream or milk, then fold in whipped cream (vegrecipesofindia.com eggless chocolate mousse; yummytummyaarthi.com: fold only once the chocolate has cooled) |
| White chocolate + gelatin | 02, 09 | white chocolate (and pistachio paste) under hot milk with the gelatin dissolved in (02: milk just simmering, 2 minutes before stirring - 1.9 x its weight of chocolate, E141; 09: steaming); cooled 15 min until just warm; folded into whipped cream | gelatin 0.68-0.70% | giallozafferano.com white chocolate mousse (no eggs: 5 g gelatin, 125 g milk, 250 g cream); dessertisans.com pistachio entremet (white chocolate + pistachio paste + about 0.5% gelatin) |
| Caramel + gelatin | 03 | 90 g sugar to amber, 150 g steaming milk slowly, 20 g butter, half the salt; off the heat keep 3 tbsp back (chilled, covered, until serving), gelatin into the rest; cooled 30 min until just warm; folded into 300 g whipped cream | gelatin 0.85% | masterclass.com caramel mousse (caramel folded into whipped cream, stabilised with gelatin); nationaltrust.org.uk salted caramel mousse (liquid added in a steady stream, it bubbles) |
| Mascarpone cream | 04 | 175 g mascarpone beaten with 50 g icing sugar and 4 g vanilla extract; 350 g cream whipped and folded in; crushed cookies and a whole cookie on top just before serving | mascarpone | finefoodsblog.com eggless mango mousse without gelatin (mascarpone gives structure) |
| Fruit purée + gelatin | 05, 07, 08, 10 | 300 g fruit blended (unsieved: strawberry seeds, blueberry and cherry skin flecks show) or tinned mango purée, with icing sugar and lemon/lime; a third heated until steaming, gelatin dissolved off the heat, the rest stirred in; cooled 10 min; folded into 250 g whipped cream | gelatin 0.91-0.95% | arlafoods.co.uk strawberry mousse (3 gelatine sheets, 450 g strawberries, 75 g icing sugar, 250 ml double cream, 6 glasses); food.com mango mousse (500 g mango, 1 tbsp gelatin, whipped cream) |
| Condensed milk + lemon | 06 | 397 g condensed milk (1 tin) whisked 1 min with 120 g lemon juice and the zest of 2 lemons; 240 g whipped cream folded in | acid + milk protein | elmundoeats.com 3-ingredient lemon mousse (397 g condensed milk, 120 ml lemon juice, 240 ml cream); foodrepublic.com (condensed milk proteins thicken with the lemon's acid) |

Lemon juice yield: a medium lemon gives about 30-48 g juice (USDA FoodData Central: juice of 1 lemon = 48 g), so
120 g takes 3-4 lemons; the slices on top need one more, unzested lemon.

Rules in `tools/validate.py` RULES['mousse']: gelatin 0.5-1.2% of the whole mousse (base list incl. the whipped
cream); added sugar 3-16%; portion 90-130 g; bloom water 5 x gelatin; **every card has gelatin or a set_note** naming
what sets it (E130). Bloom gelatin in 5 x its weight of cold water for 10 minutes; dissolve it in a steaming or just-simmering
(never boiling) liquid off the heat; never boil.

## Method skeleton (5 steps)
1. Bloom the gelatin in the cold water for 10 minutes (gelatin cards) / chop the chocolate.
2. Heat the milk or a third of the purée until steaming (or make the caramel); off the heat, dissolve the gelatin /
   melt the chocolate (cards 01 and 02: milk until just simmering, then 2 minutes before stirring - E141).
3. Cool 10-30 minutes (caramel 30), until just warm but still pourable (too hot melts the cream; too cold and it sets in streaks).
4. Whip the cream to soft peaks; fold in the base in two goes; fill 6 glasses of 180 ml (¾ cup); chill 4 hours.
5. The top layer / garnish: coulis, compote or sauce simmered and cooled 15-20 minutes (cherry blended to a sauce);
   spoon a thin layer on the set mousse; garnish just before serving.

## Flavour table (D22; as on the cards and photos, 7 Dec 2026)
| # | Flavour | Set by | Top layer | Garnish | Photo look |
|---|---|---|---|---|---|
| 01 | Dark Chocolate | chocolate | none | whipped cream dollop, 2 thin chocolate pieces | cocoa brown |
| 02 | White Chocolate & Raspberry | gelatin 4 g | raspberry coulis (sieved) | 2 raspberries, mint | ivory, ruby top |
| 03 | Salted Caramel | gelatin 5 g | 3 tbsp kept-back caramel | caramel brittle shard, flaky sea salt | caramel beige, amber top |
| 04 | Cookies & Cream | mascarpone | coarse cookie crumbs | 1 sandwich cookie (plain wafers) | plain cream, dark crumb top |
| 05 | Strawberry | gelatin 6 g | none | half a strawberry, mint sprig | soft pink, seed flecks |
| 06 | Lemon | condensed milk + lemon | none | piped cream swirl, half-moon lemon slice | pale lemon yellow |
| 07 | Mango | gelatin 6 g | tinned mango purée | 4 mango cubes, mint leaf | pastel mango, orange top |
| 08 | Blueberry | gelatin 6 g | blueberry compote | blueberries, mint sprig | violet, skin flecks |
| 09 | Pistachio | gelatin 4 g | none | chopped pistachios | soft pistachio green |
| 10 | Cherry | gelatin 6 g | blended cherry sauce | 1 fresh cherry with stem (stone in) | rosy pink, deep red top |

Each flavour and garnish appears once (E04); 01 and 06 both use whipped cream, each with its own accent.

## Food safety and allergens (for the cards and the caption)
- No egg anywhere (D21) - no raw-egg risk (E58).
- Mango only tinned purée in the mousse (raw mango can stop gelatin, E02); fresh mango cubes only on top, just before
  serving. Strawberries, raspberries, blueberries and cherries are safe with gelatin.
- Caramel: the steaming milk goes in slowly, it spits (E40, E41); the caramel base starts near 100 °C (212 °F), so it
  cools 30 minutes, until just warm, before the fold.
- Allergens (generated by `tools/caption.py`): milk on every card; soy in most chocolate; gluten (and soy) in the
  cookies; pistachio (tree nut) on 09; caffeine in dark chocolate; gelatin on 02, 03, 05, 07, 08, 09, 10 (not
  vegetarian) - cards 01, 04 and 06 are vegetarian.

## Open points for the cards
- Gelatin powder / sheet conversion tip on card 02 (the first gelatin card).
- Photo history: assets/mousse/SOURCES.md (retakes v4-v7; cards changed to match good photos: 4 mango cubes, unsieved
  blueberry and cherry, chopped pistachios, crumbs on top of the cookies & cream).
