-- Twice now the cat has been a lump filled into a mask, and filling makes bricks. Third time by hand: a few long
-- strokes of a wide brush along the body, dabs for the head, one tapering stroke for each ear. And a white cat:
-- it has to show against the dark under the piano and against the boards.
wait(3 * 24 * 60)
white_fur = pile{{"lead white", 4}, {"yellow ochre", 0.28}, {"raw umber", 0.16}, name="white_fur"}
grey_fur  = pile{{"lead white", 2}, {"raw umber", 1}, {"cobalt blue", 0.35}, {"bone black", 0.1}, name="grey_fur"}
warm_fur  = pile{{"lead white", 2.6}, {"yellow ochre", 0.8}, {"burnt sienna", 0.3}, {"raw umber", 0.3}, name="warm_fur"}
-- tidy the top edge behind it first: the dark it lies in front of
cut = brush("filbert", 16); cut:load(ebony, 1)
cut:gesture({{418, 446, 0.8}, {470, 438, 0.8}, {530, 446, 0.8}, {590, 434, 0.8}, {650, 442, 0.8}, {690, 462, 0.7}}, {})
cut:reload(ebony, 1); cut:gesture({{340, 452, 0.7}, {356, 440, 0.8}, {372, 432, 0.7}}, {})
big = brush("filbert", 34)
big:load(grey_fur, 1)
big:gesture({{436, 494, 0.85}, {500, 499, 0.9}, {565, 497, 0.9}, {645, 499, 0.8}}, {wobble=1})
big:reload(warm_fur, 0.8)
big:gesture({{462, 508, 0.45}, {510, 506, 0.5}, {560, 510, 0.45}}, {wobble=1})
big:reload(white_fur, 1)
big:gesture({{432, 472, 0.8}, {470, 464, 0.9}, {520, 473, 0.8}, {568, 464, 0.9}, {612, 460, 0.95}, {650, 476, 0.75}}, {wobble=1.5})
-- the haunch, round, in front of the body
dab = brush("filbert", 44); dab:load(white_fur, 1); dab:touch(606, 482, {pressure=0.95, drag={8, 4}})
big:reload(grey_fur, 0.8); big:gesture({{578, 504, 0.35}, {610, 511, 0.5}, {646, 500, 0.35}}, {})
-- the head: two dabs along the line of the eyes, crown to the upper left
hd = brush("round", 50); hd:load(white_fur, 1); hd:touch(399, 472, {pressure=0.95}); hd:reload(white_fur, 1); hd:touch(384, 485, {pressure=0.95})
hd:reload(warm_fur, 0.6); hd:touch(402, 492, {pressure=0.5})                               -- the muzzle's underside
ear = brush{kind="round", width=20, point=1}
ear:load(white_fur, 1); ear:gesture({{384, 458, 0.95}, {385, 447, 0.6}, {387, 434, 0}}, {})
ear:reload(white_fur, 1); ear:gesture({{368, 473, 0.95}, {359, 469, 0.6}, {348, 464, 0}}, {})
inner = brush{kind="round", width=9, point=1}
pink = pile{{"lead white", 2}, {"vermilion", 0.35}, {"raw umber", 0.5}, name="pink"}
inner:load(pink, 0.8); inner:gesture({{385, 455, 0.8}, {386, 446, 0.4}, {387, 439, 0}}, {})
inner:reload(pink, 0.8); inner:gesture({{366, 472, 0.8}, {358, 469, 0.4}, {352, 466, 0}}, {})
-- front legs out toward me, the hind foot folded forward, each one stroke; then the tail
lg = brush("filbert", 14)
for _, g in ipairs{{{452, 500}, {434, 516}, {416, 529}}, {{472, 508}, {458, 526}, {444, 538}}, {{598, 508}, {574, 520}, {548, 526}}} do
  lg:reload(white_fur, 1); lg:gesture({{g[1][1], g[1][2], 0.9}, {g[2][1], g[2][2], 0.85}, {g[3][1], g[3][2], 0.8}}, {})
end
tl = brush{kind="filbert", width=13}; tl:load(white_fur, 1)
tl:gesture({{656, 492, 0.9}, {692, 508, 0.85}, {726, 524, 0.8}, {738, 544, 0.7}, {716, 556, 0.5}, {686, 554, 0.25}}, {})
-- what separates one white thing from another: a few lines of shadow
dk = brush{kind="rigger", width=3, point=1}
shadow_line = pile{{"raw umber", 1.5}, {"cobalt blue", 0.4}, {"lead white", 0.5}, {"bone black", 0.3}, medium=0.2, name="shadow_line"}
dk:load(shadow_line, 0.8)
dk:gesture({{408, 500, 0.3}, {420, 508, 0.6}, {436, 506, 0.4}}, {})                     -- under the chin
dk:reload(shadow_line, 0.8); dk:gesture({{426, 470, 0.3}, {424, 486, 0.5}, {430, 500, 0.3}}, {})   -- behind the jaw
dk:reload(shadow_line, 0.8); dk:gesture({{572, 470, 0.2}, {566, 488, 0.5}, {576, 504, 0.4}}, {})   -- front of the thigh
dk:reload(shadow_line, 0.8); dk:gesture({{436, 520, 0.3}, {450, 512, 0.4}}, {})                     -- between the front legs
dk:reload(under, 0.9)
dk:gesture({{404, 532, 0.5}, {450, 541, 0.7}, {520, 522, 0.6}, {560, 530, 0.7}, {640, 526, 0.6}, {700, 520, 0.4}}, {wobble=0.5})
dk:reload(under, 0.9); dk:gesture({{690, 558, 0.4}, {722, 560, 0.6}, {744, 548, 0.4}}, {})
