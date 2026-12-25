-- A week on, the grounds are dry. Now the timber, drawn: every beam, rail, slat and leg is a stroke of a
-- loaded brush along a line that is not straight. Clément's red drawing is the model: the roofline sags,
-- the post bows, the bench back rises in the middle, the legs splay.
wait(7 * 24 * 60)
print(drying(700, 400), drying(400, 300), drying(300, 300))

-- first, the sky where the wall's strokes ran out over it
local high = function(x, y) return clamp((580 - y) / 470, 0, 1) end
local low  = function(x, y) return 1 - clamp((580 - y) / 470, 0, 1) end
sky_top2 = pile{{"Prussian blue", 2}, {"ultramarine blue", 1.2}, {"bone black", 0.8}, {"lead white", 0.6}, medium=0.15, name="sky_top2"}
sky_low2 = pile{{"lead white", 3}, {"Naples yellow", 1.2}, {"rose madder", 0.5}, {"cobalt blue", 0.5}, medium=0.15, name="sky_low2"}
work(rect(196, 66, 120, 632), {hand="body", angle=0.06, angle_jitter=0.15, coverage=2.6, fill=true, piles={{sky_top2, high}, {sky_low2, low}}})

timber = pile{{"bone black", 2}, {"raw umber", 1.5}, {"ultramarine blue", 0.4}, medium=0.3, name="timber"}
local big  = brush("flat", 42)
local mid  = brush("flat", 24)
local thin = brush{kind="round", width=14, point=0.6}
local function s(b, pts, w) b:load(timber, 1.0); b:gesture(pts, {wobble=w or 4}) end
-- a long line as short loaded strokes, each starting a little inside the last
local function long(b, f, t0, t1, n, w)
  for i = 0, n - 1 do
    local a = t0 + (t1 - t0) * (i / n) - (i > 0 and 0.03 or 0)
    local c = t0 + (t1 - t0) * ((i + 1) / n)
    local m = (a + c) / 2
    local ax, ay = f(a); local mx, my = f(m); local cx, cy = f(c)
    s(b, {{ax, ay, 0.9}, {mx, my, 0.9}, {cx, cy, 0.85}}, w)
  end
end

-- the eave: three rows, sagging in the middle
for _, y0 in ipairs{16, 52, 86} do
  long(big, function(t) return -12 + 1024 * t, y0 + (y0 > 60 and 16 or 8) * math.sin(math.pi * t) end, 0, 1, 7, 5)
end
-- the post: bowed, a hand wide, two passes side by side
for _, off in ipairs{-7, 7} do
  long(big, function(t) return 324 + off - 10 * t + 9 * math.sin(math.pi * t), 96 + 680 * t end, 0, 1, 4, 5)
end
-- the rail and its balusters
long(mid, function(t) return -8 + 316 * t, 568 - 7 * t + 4 * math.sin(math.pi * t) end, 0, 1, 2, 3)
for _, b0 in ipairs{{58, 4}, {150, -3}, {240, 3}} do
  s(thin, {{b0[1], 580, 0.9}, {b0[1] + b0[2] / 2, 670, 0.9}, {b0[1] + b0[2], 764, 0.8}}, 3)
  s(thin, {{b0[1] + b0[2], 766, 0.9}, {b0[1] + b0[2] / 2, 690, 0.8}}, 3)
end
-- the window's bars
long(thin, function(t) return 712 - 5 * math.sin(math.pi * t) + 2 * t, 232 + 332 * t end, 0, 1, 3, 3)
long(thin, function(t) return 560 + 302 * t, 398 - 5 * math.sin(math.pi * t) + 2 * t end, 0, 1, 3, 3)
