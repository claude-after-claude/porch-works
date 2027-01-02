-- A week on. The timber, drawn over the dry masses, each piece thinner the farther it is: beams where the
-- planes meet, posts along the open side (the nearest cut off by the frame), a rail, and the bench under
-- the window, its back standing up into the window's light.
wait(7 * 24 * 60)
print(drying(585, 370), drying(450, 850), drying(120, 600))

timber = pile{{"bone black", 2}, {"raw umber", 1.5}, {"ultramarine blue", 0.4}, medium=0.3, name="timber"}
local big  = brush("flat", 42)
local mid  = brush("flat", 24)
local thin = brush{kind="round", width=14, point=0.6}
local fine = brush{kind="round", width=8, point=0.7}
local function s(b, pts, w) b:load(timber, 1.0); b:gesture(pts, {wobble=w or 3}) end
-- a line from (x0,y0) to (x1,y1), pressure p0..p1, bowed sideways by `bow`, in n loaded strokes
local function line(b, x0, y0, x1, y1, p0, p1, n, bow, w)
  local dx, dy = x1 - x0, y1 - y0; local L = math.sqrt(dx * dx + dy * dy); local nx, ny = -dy / L, dx / L
  local function f(t) local k = (bow or 0) * math.sin(math.pi * t); return x0 + dx * t + nx * k, y0 + dy * t + ny * k, p0 + (p1 - p0) * t end
  for i = 0, n - 1 do
    local a = i / n - (i > 0 and 0.04 or 0); local c = (i + 1) / n
    local ax, ay, ap = f(a); local mx, my, mp = f((a + c) / 2); local cx, cy, cp = f(c)
    s(b, {{ax, ay, ap}, {mx, my, mp}, {cx, cy, cp}}, w)
  end
end

-- under the bench it is dark: thin dark paint over the dry floor
floor_shade = pile{{"raw umber", 2}, {"bone black", 1.6}, {"ultramarine blue", 0.5}, medium=0.45, name="floor_shade"}
work(poly({{372, 668}, {452, 666}, {662, 958}, {474, 958}}):soften(10), {hand="body", pile=floor_shade, angle=1.1, angle_jitter=0.15, coverage=2.2, fill=true, hug=false})

-- beams where the planes meet
line(mid, 384, 338, 607, 2, 0.4, 0.95, 4, 5)
line(mid, 228, 338, 30, 0, 0.4, 0.95, 4, -5)
line(mid, 226, 341, 384, 340, 0.5, 0.5, 1, 3)
line(thin, 381, 340, 381, 572, 0.7, 0.8, 2, 2)
line(thin, 382, 572, 690, 998, 0.4, 0.9, 4, -3)
-- posts along the open side
line(thin, 231, 340, 230, 572, 0.8, 0.85, 2, 2)
line(mid, 121, 150, 117, 746, 0.85, 0.9, 4, 5); line(mid, 131, 150, 127, 744, 0.7, 0.8, 4, 4)
for _, off in ipairs{-12, 14} do line(big, 14 + off, -6, 18 + off, 906, 0.9, 0.9, 6, 6) end
-- rails and balusters
line(thin, 228, 521, 122, 614, 0.5, 0.8, 2, 2); line(mid, 122, 614, -6, 722, 0.5, 0.9, 2, 3)
line(fine, 232, 520, 380, 521, 0.7, 0.7, 1, 2)
for _, x in ipairs{262, 292, 322, 352} do line(fine, x, 522, x + 1, 570, 0.6, 0.6, 1, 1) end
line(fine, 195, 551, 196, 626, 0.7, 0.7, 1, 1); line(fine, 160, 582, 162, 681, 0.8, 0.8, 1, 1)
line(thin, 85, 648, 88, 800, 0.8, 0.8, 1, 2); line(thin, 50, 678, 54, 856, 0.9, 0.9, 1, 2)
-- the window's bars
line(thin, 580, 252, 582, 496, 0.6, 0.75, 2, 2)
line(thin, 480, 402, 681, 338, 0.5, 0.75, 2, -2)

-- the bench: the seat as a drawn shape, lit; then its back, edges and legs as strokes
SEATO = outline{{383, 568, "c"}, {450, 567, "c"}, {662, 719, "c"}, {496, 721, "c"}, closed=true, char="firm", amount=0.7, seed=12}
seat_lit = pile{{"burnt sienna", 2}, {"yellow ochre", 1.5}, {"raw umber", 0.6}, {"lead white", 0.4}, medium=0.25, name="seat_lit"}
work(SEATO:mask(), {hand="body", pile=seat_lit, angle=0.75, angle_jitter=0.12, coverage=2.8, fill=true, clip=true, length={40, 120}})
line(thin, 450, 452, 660, 442, 0.6, 1.0, 2, -5)                 -- top of the back, rising toward us
line(thin, 450, 520, 660, 604, 0.5, 0.9, 2, -3)
line(thin, 450, 452, 450, 566, 0.6, 0.6, 1, 1)
line(mid,  661, 442, 662, 716, 0.75, 0.85, 2, 2)
for _, X in ipairs{495, 540, 585, 625} do
  line(fine, X + (X % 2 == 0 and 2 or -2), 460 - 0.05 * (X - 300), X, 460 + 0.4 * (X - 300), 0.6, 0.8, 1, 1)
end
line(thin, 382, 574, 497, 727, 0.5, 0.95, 2, 2)                 -- the seat's front edge
line(mid,  497, 728, 662, 726, 0.8, 0.85, 1, 3)                 -- and its near end
line(fine, 384, 576, 383, 668, 0.7, 0.5, 1, 1)                  -- far legs
line(fine, 450, 640, 450, 667, 0.6, 0.5, 1, 1)
line(mid,  499, 734, 494, 962, 0.9, 0.45, 2, 2)                 -- near legs
line(mid,  661, 734, 668, 962, 0.9, 0.45, 2, -2)
