-- The sky still shows its patches as upright bands. Paint the whole opening again in one go, loosely,
-- over the rail and balusters; when it is dry, draw them back, and restate the post's sky side and the
-- underside of the eave where the sky ran onto them.
print(drying(100, 300), drying(230, 300))
local high = function(x, y) return clamp((580 - y) / 470, 0, 1) end
local low  = function(x, y) return 1 - clamp((580 - y) / 470, 0, 1) end
sky_top3 = pile{{"Prussian blue", 2}, {"ultramarine blue", 1.2}, {"bone black", 0.8}, {"lead white", 0.6}, medium=0.15, name="sky_top3"}
sky_low3 = pile{{"lead white", 3}, {"Naples yellow", 1.2}, {"rose madder", 0.5}, {"cobalt blue", 0.5}, medium=0.15, name="sky_low3"}
work(rect(0, 108, 304, 592), {hand="broad", angle=0.05, angle_jitter=0.15, coverage=2.8, fill=true, clip=true, length={90, 240},
     piles={{sky_top3, high}, {sky_low3, low}}})
wait(6 * 24 * 60)
print(drying(100, 300), drying(230, 600))

timber = pile{{"bone black", 2}, {"raw umber", 1.5}, {"ultramarine blue", 0.4}, medium=0.3, name="timber"}
local big  = brush("flat", 42)
local mid  = brush("flat", 24)
local thin = brush{kind="round", width=14, point=0.6}
local function s(b, pts, w) b:load(timber, 1.0); b:gesture(pts, {wobble=w or 4}) end
local function long(b, f, t0, t1, n, w)
  for i = 0, n - 1 do
    local a = t0 + (t1 - t0) * (i / n) - (i > 0 and 0.03 or 0)
    local c = t0 + (t1 - t0) * ((i + 1) / n)
    local m = (a + c) / 2
    local ax, ay = f(a); local mx, my = f(m); local cx, cy = f(c)
    s(b, {{ax, ay, 0.9}, {mx, my, 0.9}, {cx, cy, 0.85}}, w)
  end
end
long(big, function(t) return -12 + 1024 * t, 86 + 16 * math.sin(math.pi * t) end, 0, 0.36, 3, 5)      -- eave, over the sky
long(big, function(t) return -12 + 1024 * t, 4 + 4 * math.sin(math.pi * t) end, 0, 1, 7, 4)            -- and its top edge
long(big, function(t) return 317 - 10 * t + 9 * math.sin(math.pi * t), 96 + 680 * t end, 0, 1, 5, 5)   -- post, sky side
long(mid, function(t) return -8 + 316 * t, 568 - 7 * t + 4 * math.sin(math.pi * t) end, 0, 1, 3, 3)
for _, b0 in ipairs{{58, 4}, {150, -3}, {240, 3}} do
  s(thin, {{b0[1], 580, 0.9}, {b0[1] + b0[2] / 2, 670, 0.9}, {b0[1] + b0[2], 764, 0.8}}, 3)
  s(thin, {{b0[1] + b0[2], 766, 0.9}, {b0[1] + b0[2] / 2, 690, 0.8}}, 3)
end
