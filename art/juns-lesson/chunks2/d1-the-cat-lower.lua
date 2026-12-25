-- Second build. meitan, on the first: "Where the grey sole crosses the white fur, it looks to me as if Jun already has
-- her foot on the cat. In the lesson I see, the cat could roll over without being touched. Lift the heels enough to let
-- a narrow strip of brown boards show all the way under both soles."
-- In the first build the cat lay across the far edge of the floor, its back against the dark under the piano, so
-- lifting the heels alone would have shown dark and not boards. So the cat comes a hand nearer (DY lower on the
-- canvas), with boards behind its back, and the heels go up. Same white cat, same recipe as the one that worked:
-- a 16-wide filbert carrying paint, strokes side by side along the body, dabs for the haunch and head.
DY = 48
white_fur = pile{{"lead white", 4}, {"yellow ochre", 0.28}, {"raw umber", 0.16}, name="white_fur"}
grey_fur  = pile{{"lead white", 2}, {"raw umber", 1}, {"cobalt blue", 0.35}, {"bone black", 0.1}, name="grey_fur"}
warm_fur  = pile{{"lead white", 2.6}, {"yellow ochre", 0.8}, {"burnt sienna", 0.3}, {"raw umber", 0.3}, name="warm_fur"}
pink = pile{{"lead white", 2}, {"vermilion", 0.35}, {"raw umber", 0.5}, name="pink"}
under = pile{{"raw umber", 2}, {"bone black", 1}, {"burnt sienna", 0.5}, medium=0.4, name="under"}
shadow_line = pile{{"raw umber", 1.5}, {"cobalt blue", 0.4}, {"lead white", 0.5}, {"bone black", 0.3}, medium=0.2, name="shadow_line"}
function P(pts) local o = {}; for i, p in ipairs(pts) do o[i] = {p[1], p[2] + DY, p[3]} end; return o end
-- its shadow on the boards, under the belly and the tail
work(ribbon(P{{372, 512}, {430, 523}, {520, 521}, {600, 530}, {664, 524}, {720, 532}}, 8), {hand="glaze", tool={kind="filbert", width=9}, pile=under, coverage=1.2,
     edge="soft", angle=0.03, angle_jitter=0.15, length={20, 50}})
fb = brush{kind="filbert", width=16, lay=2.5}
function row(dy, p, press)
  fb:reload(p, 1)
  fb:gesture(P{{432, 468 + dy, press}, {470, 460 + dy, press}, {520, 469 + dy, press}, {568, 460 + dy, press}, {612, 456 + dy, press}, {650, 470 + dy, press * 0.8}}, {wobble=0.8})
end
row(27, grey_fur, 0.85); row(38, grey_fur, 0.8)
fb:reload(warm_fur, 1); fb:gesture(P{{446, 512, 0.7}, {500, 510, 0.75}, {560, 513, 0.7}, {640, 512, 0.6}}, {wobble=0.6})
row(18, white_fur, 0.85); row(9, white_fur, 0.9); row(0, white_fur, 0.9)
-- haunch and rump
hb = brush{kind="round", width=30, lay=2.5}
for _, p in ipairs{{606, 480}, {590, 488}, {622, 486}, {606, 492}, {646, 478}, {654, 492}, {646, 504}, {636, 468}} do hb:reload(white_fur, 1); hb:touch(p[1], p[2] + DY, {pressure=0.9}) end
hb:reload(grey_fur, 0.8); hb:touch(650, 506 + DY, {pressure=0.6}); hb:touch(636, 512 + DY, {pressure=0.55})
fb:reload(grey_fur, 0.9); fb:gesture(P{{576, 506, 0.4}, {608, 512, 0.55}, {644, 502, 0.4}}, {})
-- head: dabs along the line of the eyes, crown to the upper left
hh = brush{kind="round", width=28, lay=2.5}
for _, p in ipairs{{399, 470}, {386, 482}, {392, 476}, {404, 486}, {380, 489}, {410, 476}, {376, 478}} do hh:reload(white_fur, 1); hh:touch(p[1], p[2] + DY, {pressure=0.9}) end
hh:reload(grey_fur, 0.7); hh:touch(410, 494 + DY, {pressure=0.5}); hh:touch(398, 500 + DY, {pressure=0.45})
-- legs out toward me, the hind foot folded forward; the tail round
lg = brush{kind="filbert", width=14, lay=2}
for _, g in ipairs{{{452, 500}, {434, 516}, {416, 529}}, {{472, 508}, {458, 526}, {444, 538}}, {{598, 508}, {574, 520}, {548, 526}}} do
  lg:reload(white_fur, 1); lg:gesture(P{{g[1][1], g[1][2], 0.9}, {g[2][1], g[2][2], 0.85}, {g[3][1], g[3][2], 0.8}}, {})
end
tl = brush{kind="filbert", width=13, lay=2}; tl:load(white_fur, 1)
tl:gesture(P{{654, 494, 0.9}, {692, 508, 0.85}, {726, 524, 0.8}, {738, 544, 0.7}, {716, 556, 0.5}, {686, 554, 0.25}}, {})
