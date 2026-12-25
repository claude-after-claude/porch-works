-- THE FLESH. One middle tone over the whole hand, the light and the shade worked into it by where they are on each
-- form: every finger is lit along its top and turns to a red-brown underneath. Strokes run along each form.
palette{scrape={BROWN, BG_G, CUFF}}
dry_all({{700, 500}, {300, 350}, {420, 450}, {320, 590}, {450, 690}})
LIGHT = pile{{"lead white", 5}, {"yellow ochre", 2.2}, {"burnt sienna", 0.5}, {"vermilion", 0.08}, name="flesh, light"}          -- 225,168,120
MID = pile{{"lead white", 1.6}, {"yellow ochre", 1.8}, {"burnt sienna", 1.8}, {"raw umber", 0.4}, name="flesh"}                  -- 200,146,99
SHADE = pile{{"burnt sienna", 3}, {"raw umber", 1.0}, {"yellow ochre", 0.8}, {"vermilion", 0.2}, {"lead white", 0.3}, name="flesh, turning"}   -- 168,103,76
DEEP = pile{{"burnt sienna", 3}, {"raw umber", 1.6}, {"yellow ochre", 0.4}, {"bone black", 0.35}, name="flesh, in shadow"}       -- about 135,88,65
function blob(cx, cy, r) return function(x, y) return math.exp(-((x - cx) ^ 2 + (y - cy) ^ 2) / (r * r)) end end
function sum(...) local fs = {...}; return function(x, y) local s = 0; for i = 1, #fs, 2 do s = s + fs[i] * fs[i + 1](x, y) end; return s end end
backm = handm - indexm - thumbm
-- the back of the hand
lay(backm, MID, {w=14, angle=0.92, jitter=0.3, length={40, 110}, at={{700, 500}, {600, 300}, {880, 650}},
    piles={{MID, 1}, {LIGHT, sum(1.3, blob(700, 560, 110), 0.5, blob(600, 290, 60))},
           {SHADE, sum(2.6, ridge({{795, 385}, {850, 445}, {922, 530}, {927, 600}, {915, 716}}, 42), 1.3, blob(850, 690, 150), 2.2, ridge({{525, 540}, {565, 580}, {615, 650}, {640, 716}}, 30),
                       0.9, ridge({{575, 197}, {700, 295}, {795, 385}}, 18), 1.2, blob(530, 335, 45))}}})
-- the forefinger, lying along the far side of the pen
lay(indexm, MID, {w=8, angle=-0.74, jitter=0.12, length={30, 90}, at={{300, 300}, {160, 420}},
    piles={{MID, 1}, {LIGHT, sum(1.7, ridge({{150, 425}, {250, 320}, {400, 222}}, 18))},
           {SHADE, sum(1.6, ridge({{140, 478}, {205, 445}, {250, 392}, {350, 318}, {440, 240}}, 12), 1.0, blob(120, 457, 22))}}})
-- the thumb
lay(thumbm, MID, {w=10, angle=-0.1, jitter=0.12, length={30, 100}, at={{420, 450}, {280, 460}},
    piles={{MID, 1}, {LIGHT, sum(1.9, ridge({{275, 438}, {420, 440}, {560, 425}}, 28))},
           {SHADE, sum(2.2, ridge({{250, 508}, {330, 520}, {400, 515}, {475, 520}, {525, 540}}, 16), 0.8, ridge({{255, 405}, {350, 382}, {500, 383}}, 8))}}})
-- the finger curled under, in the hand's own shadow
lay(curlm - thumbm, SHADE, {w=7, angle=1.3, jitter=0.2, length={20, 60}, at={{320, 590}},
    piles={{SHADE, 1}, {MID, sum(1.3, blob(312, 582, 26))}, {DEEP, sum(1.8, ridge({{372, 530}, {372, 620}, {340, 646}}, 14))}}})
-- the knuckle of the other hand, coming in at the bottom
lay(lowerm, MID, {w=10, angle=0.1, jitter=0.2, at={{450, 690}},
    piles={{MID, 1}, {SHADE, sum(1.8, ridge({{330, 668}, {420, 652}, {520, 657}, {600, 690}}, 14))}, {LIGHT, sum(0.8, blob(420, 700, 50))}}})
-- soften the strokes along each form, without touching the edges
blend(backm:shrink(4), {angle=0.92}); blend(indexm:shrink(3), {angle=-0.74}); blend(thumbm:shrink(3), {angle=-0.1})
