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

## Base patterns and ratios (serves 6; glasses of 150-200 ml)
| Pattern | Cards | Base | Set | Checked against |
|---|---|---|---|---|
| Chocolate ganache + cream | 01 | 150 g dark chocolate (70%), 100 g milk heated and poured over, cooled to lukewarm, folded into 300 g cream whipped with a little sugar | chocolate | eggless chocolate mousse recipes melt dark chocolate into hot cream or milk, then fold in whipped cream (vegrecipesofindia.com/eggless-chocolate-mousse-recipe; yummytummyaarthi.com eggless chocolate mousse: chocolate and cream only, fold only once the chocolate has cooled or the fat separates) |
| White chocolate + gelatin | 02, 09 | white chocolate (and pistachio paste) melted with warm milk, gelatin dissolved in, cooled, folded into whipped cream | gelatin 0.5-0.75% | giallozafferano.com white chocolate mousse (no eggs: 5 g gelatin, 125 g milk, 250 g cream, mixture folded in at 35-45 °C); dessertisans.com pistachio entremet (white chocolate + pistachio paste + about 0.5% gelatin) |
| Caramel + gelatin | 03 | dry caramel, hot cream slowly, butter, salt; gelatin dissolved in the warm caramel; cooled; folded into whipped cream | gelatin 0.7% | masterclass.com caramel mousse (caramel folded into whipped cream, often stabilised with gelatin); nationaltrust.org.uk salted caramel mousse (cream added in a steady stream, bubbles vigorously) |
| Mascarpone cream | 04 | mascarpone beaten with icing sugar and vanilla, cream whipped in, crushed cookies folded through | mascarpone | finefoodsblog.com eggless mango mousse without gelatin (mascarpone gives structure); sandhyahariharan.co.uk easy caramel mousse (a soft cheese sets a no-gelatin mousse) |
| Fruit purée + gelatin | 05, 07, 08, 10 | purée + sugar (+ lemon); gelatin dissolved in a warmed part; cooled; folded into whipped cream | gelatin 0.8-1.0% | arlafoods.co.uk strawberry mousse (3 gelatine sheets, 450 g strawberries, 75 g icing sugar, 250 ml double cream, 6 glasses of 200 ml, 2 h); food.com mango mousse (500 g mango, 1 tbsp gelatin, whipped cream) |
| Condensed milk + lemon | 06 | condensed milk + lemon juice and zest, whipped cream folded in | acid + milk protein | elmundoeats.com 3-ingredient lemon mousse (eggless); foodrepublic.com (condensed milk proteins coagulate with the lemon's acid); flourandspiceblog.com (condensed milk, cream, lemon, gelatin optional) |

Rules in `tools/validate.py` RULES['mousse']: gelatin 0.5-1.2% of the whole mousse (base list incl. the whipped
cream); added sugar 3-16%; portion 90-130 g; bloom water 5 x gelatin; **every card has gelatin or a set_note** naming
what sets it (E130). Bloom gelatin powder in 5 x its weight of cold water for 5 minutes; dissolve it in warm (not
boiling) liquid; never boil.

## Method skeleton (5 steps)
1. Bloom the gelatin (gelatin cards) / chop the chocolate.
2. Heat the liquid until steaming (or make the caramel); off the heat, stir in the chocolate / gelatin until smooth.
3. Cool to lukewarm (15 minutes; it must still pour). Too hot and the cream melts; too cold and gelatin sets in lumps.
4. Whip the cream (with any sugar) to soft peaks; fold in the base in two goes; spoon into 6 glasses. Chill 4 hours.
5. The top layer / garnish: coulis or compote simmered, sieved where needed, cooled 15 minutes; spoon a thin layer on
   the set mousse; garnish just before serving.

## Flavour table (D22)
| # | Flavour | Set by | Base change | Top layer | Garnish (render list 5.5a unless NEW) | Photo look |
|---|---|---|---|---|---|---|
| 01 | Dark Chocolate | chocolate | 150 g dark 70%, 100 g milk, 300 g cream, 20 g icing sugar | none | whipped cream dollop, 2 snapped dark chocolate shards | deep cocoa brown |
| 02 | White Chocolate & Raspberry | gelatin | 150 g white chocolate, 80 g milk, 4 g gelatin, 300 g cream | raspberry coulis | 2 raspberries, mint | ivory, ruby top |
| 03 | Salted Caramel | gelatin | caramel: 80 g sugar, 400 g cream (100 g hot for the caramel), 20 g butter, salt; 4 g gelatin | caramel sauce (kept back) | flaky sea salt | caramel beige, amber top |
| 04 | Cookies & Cream | mascarpone | 300 g cream, 150 g mascarpone, 50 g icing sugar, vanilla, 90 g crushed chocolate sandwich cookies | cookie crumbs | 1 sandwich cookie (NEW) | white flecked with dark crumbs |
| 05 | Strawberry | gelatin | 350 g strawberries blended, 60 g icing sugar, lemon, 6 g gelatin, 250 g cream | none | half a strawberry, mint | soft pink |
| 06 | Lemon | condensed milk + lemon | 397 g condensed milk (1 tin), 120 g lemon juice, zest, 200 g cream | none | whipped cream dollop, thin lemon half-slice (NEW) | pale lemon yellow |
| 07 | Mango | gelatin | 300 g tinned mango purée, lime, 6 g gelatin, 250 g cream | mango purée | 3 mango cubes, mint | pastel mango, orange top |
| 08 | Blueberry | gelatin | 300 g sieved blueberry purée (blend 400 g), icing sugar, lemon, 6 g gelatin, 250 g cream | blueberry compote | blueberries, mint | lilac, dark purple top |
| 09 | Pistachio | gelatin | 80 g pistachio paste (100%), 80 g white chocolate, 100 g milk, 3 g gelatin, 300 g cream | none | halved pistachios | soft pistachio green |
| 10 | Cherry | gelatin | 300 g sieved cherry purée (blend 380 g pitted, frozen fine), sugar, lemon, 6 g gelatin, 250 g cream | cherry compote | 1 fresh cherry with stem (NEW) | rosy cherry pink, deep red top |

Each flavour and garnish appears once (E04). Colours are distinct (brown, ivory/ruby, beige/amber, flecked white,
pink, pale yellow, orange, lilac, green, rosy red).

## Food safety and allergens (for the cards and the caption)
- No egg anywhere (D21) - no raw-egg risk (E58).
- Mango only tinned purée in the mousse (raw mango can stop gelatin, E02); fresh mango cubes only on top, just before
  serving. Strawberries, raspberries, blueberries and cherries are safe with gelatin.
- Caramel: hot cream goes in slowly, it spits (E40, E41).
- Allergens (generated by `tools/caption.py`): milk on every card; soy in most chocolate; gluten (and soy) in the
  cookies; pistachio (tree nut) on 09; caffeine in dark chocolate; gelatin on 02, 03, 05, 07, 08, 09, 10 (not
  vegetarian) - cards 01, 04 and 06 are vegetarian.

## Open points for the cards
- Cookie garnish, lemon slice and cherry are NEW garnishes: 3 seeds each in the edit job; fall back to the render
  list if two retakes fail (E01).
- Gelatin powder / sheet conversion tip on card 02 (the first gelatin card).
