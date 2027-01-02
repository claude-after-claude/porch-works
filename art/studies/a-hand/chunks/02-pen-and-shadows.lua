-- THE PAPER, the second finger beside the pen, the shadows as glazes over the dry flesh, then the pen across all of
-- it. What I had wrong before I looked: the pen is not held between a finger and a thumb. Seen from here it lies in
-- front of the forefinger for the whole of its length, and what holds it is out of sight behind it.
dry_all({{700, 500}, {300, 350}, {420, 450}, {320, 590}, {450, 690}, {150, 440}})
PAPER = pile{{"lead white", 10}, {"yellow ochre", 0.7}, {"raw umber", 0.35}, name="paper"}                 -- 223,197,164
PAPER_S = pile{{"lead white", 4}, {"yellow ochre", 1.6}, {"raw umber", 1.4}, name="paper, near the hand"}  -- 200,161,113
paperv = paperm - handm - curlm - lowerm
lay(paperv, PAPER, {w=12, angle=0.5, jitter=0.5, length={30, 90}, at={{60, 400}, {200, 620}},
    piles={{PAPER, 1}, {PAPER_S, function(x, y) return 1.2 * clamp((x - 140) / 170, 0, 1) end}}})
-- the finger that lies on the near side of the pen: a short lit band
cm = ribbon({{505, 208}, {415, 338}}, {22, 26})
lay(cm, MID, {w=6, angle=2.18, jitter=0.1, length={20, 60}, at={{460, 270}},
    piles={{MID, 1}, {LIGHT, sum(1.8, ridge({{497, 211}, {407, 336}}, 9))}, {SHADE, sum(1.5, ridge({{516, 216}, {426, 346}}, 6))}}})
blend(cm:shrink(2), {angle=2.18})
dry_all({{460, 270}, {60, 400}, {200, 620}})
-- THE SHADOWS, transparent, over dry paint
SHG = pile{{"burnt sienna", 2}, {"raw umber", 1.6}, {"permanent alizarin", 0.3}, {"bone black", 0.3}, medium=0.55, name="shadow glaze"}
local gl = {{880, 560}, {450, 520}, {430, 350}, {130, 465}, {320, 600}, {600, 620}}
local rim = ribbon({{800, 372}, {860, 440}, {925, 520}, {935, 600}, {922, 720}}, 80):soften(40) * handm
local under = ribbon({{245, 512}, {330, 524}, {400, 518}, {475, 523}, {525, 543}, {565, 583}, {612, 652}, {636, 720}}, 40):soften(16) * (handm + curlm)
local web = ribbon({{446, 336}, {500, 312}, {562, 302}}, 7):soften(4) * handm
-- the dark between the fingers and the thumb: soft above, and stopped sharp by the top of the thumb
local d1 = poly({{340, 352}, {402, 318}, {450, 346}, {530, 364}, {560, 400}, {340, 404}}, true)
local low = ribbon({{325, 668}, {420, 650}, {520, 655}, {605, 690}}, 22):soften(10) * lowerm
work(under + web + (d1:soften(8) - thumbm) + curlm:soften(6) + low, {hand="glaze", pile=SHG, coverage=1.0}); dry_all(gl)
work(under:shrink(6) + (d1:soften(6) - thumbm) + (curlm - ellipse(310, 580, 24, 34)):soften(8), {hand="glaze", pile=SHG, coverage=1.0}); dry_all(gl)
work((d1:shrink(5):soften(6) - thumbm) + ribbon({{372, 532}, {372, 620}, {345, 646}}, 14):soften(6), {hand="glaze", pile=SHG, coverage=1.0}); dry_all(gl)
work(d1:shrink(9):soften(6) - thumbm, {hand="glaze", pile=SHG, coverage=1.0}); dry_all(gl)
-- the creases across the thumb's knuckle
for _, c in ipairs({{{340, 418}, {347, 436}, {343, 454}}}) do
  work(ribbon(c, 2.2):soften(2), {hand="glaze", pile=SHG, coverage=0.5})
end
dry_all({{346, 440}})
work(curlm:shrink(3):soften(5) - thumbm, {hand="glaze", pile=SHG, coverage=0.8}); dry_all({{320, 600}})
work(curlm:shrink(3):soften(5) - thumbm - ellipse(308, 578, 20, 30), {hand="glaze", pile=SHG, coverage=0.8}); dry_all({{320, 600}})
-- WHERE ONE FORM LIES OVER ANOTHER there is a dark line, and nowhere else. This is most of what makes it a hand.
function line(pts, w, p) work(ribbon(pts, w), {hand="detail", pile=p or DEEP, coverage=1.8, clip=true, fill=true}) end
line({{248, 418}, {262, 400}, {300, 390}, {350, 384}, {430, 384}, {500, 386}, {548, 386}}, {2, 2.5, 3, 3.5, 4, 3, 1})     -- the top of the thumb, against the fingers
line({{240, 440}, {237, 455}, {238, 472}, {243, 490}, {252, 503}, {268, 514}, {290, 520}, {330, 520}, {372, 517}}, {1.5, 1.8, 2, 2.2, 2.5, 3, 3, 3, 3})                                    -- its tip and its underside
line({{114, 458}, {118, 470}, {128, 478}, {146, 479}, {165, 474}, {184, 465}, {200, 452}}, {1.5, 2, 2.5, 2.5, 2.5, 2.2, 2})                                                                -- under the forefinger's tip
line({{283, 527}, {276, 545}, {274, 565}, {275, 590}, {280, 612}, {290, 630}, {304, 642}, {322, 648}, {342, 648}, {356, 638}, {365, 624}}, 2.6, HOLLOW)                            -- the curled finger
dry_all({{430, 384}, {300, 640}})
-- THE PEN, a reed the colour of burnt orange, darker than the hand
PEN = pile{{"burnt sienna", 2.6}, {"yellow ochre", 1.2}, {"raw umber", 0.6}, {"lead white", 0.3}, name="pen"}
PEN_L = pile{{"lead white", 1.6}, {"yellow ochre", 1.6}, {"burnt sienna", 2}, {"raw umber", 0.4}, name="pen, lit"}
pen_up = ribbon({{700, -30}, {255, 411}}, 38)
pen_low = ribbon({{255, 411}, {150, 514}, {88, 576}}, {32, 18, 5})
-- its shadow on the finger beside it, and the dark line where it lies against the forefinger
work(ribbon({{513, 181}, {413, 280}, {392, 320}}, {3, 5, 8}), {hand="detail", pile=DEEP, coverage=2.0, clip=true, fill=true})
work(ribbon({{437, 204}, {245, 394}}, 3.2), {hand="detail", pile=DEEP, coverage=2.0, clip=true, fill=true})
dry_all({{450, 250}, {300, 366}})
lay(pen_up, PEN, {w=6, angle=2.36, jitter=0.05, length={40, 120}, at={{500, 175}, {300, 366}},
    piles={{PEN, 1}, {PEN_L, sum(3.0, ridge({{695, -35}, {250, 406}}, 12))}, {DEEP, sum(1.0, ridge({{713, -17}, {268, 424}}, 4))}}})
lay(pen_low, PEN, {w=4, angle=2.36, jitter=0.05, length={20, 60}, at={{200, 464}},
    piles={{PEN, 1}, {PEN_L, sum(1.2, ridge({{252, 406}, {170, 486}}, 5))}, {HOLLOW_D, sum(2.5, ridge({{262, 420}, {160, 520}, {88, 580}}, 5), 3, blob(100, 566, 30))}}})
blend(pen_up:shrink(2), {angle=2.36})
-- the nib's own shadow on the paper, and where the forefinger's tip stands on it
work(ribbon({{96, 586}, {150, 540}}, {3, 5}):soften(3) * paperv, {hand="glaze", pile=SHG, coverage=0.6})
