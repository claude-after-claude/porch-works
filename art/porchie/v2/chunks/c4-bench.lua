-- Two faults from the last pass. The repainted strip of sky shows as a rectangle with a straight left
-- edge, and the post and rail were drawn through it while it was wet, so they came out grey. Soften the
-- seam now with the clean blender; then let it all dry and draw the post and rail again. Then the bench.
blend(rect(140, 110, 120, 440), {angle=0})
wait(6 * 24 * 60)
print(drying(260, 300), drying(322, 400))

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
for _, off in ipairs{-7, 7} do
  long(big, function(t) return 324 + off - 10 * t + 9 * math.sin(math.pi * t), 96 + 680 * t end, 0, 1, 5, 5)
end
long(mid, function(t) return -8 + 316 * t, 568 - 7 * t + 4 * math.sin(math.pi * t) end, 0, 1, 3, 3)
s(thin, {{243, 580, 0.9}, {244, 670, 0.9}, {246, 764, 0.8}}, 3)

-- the bench. The seat first, as a shape drawn by hand and filled; then everything else as strokes.
SEATO = outline{{474, 646, "c"}, {700, 638}, {934, 648, "c"}, {958, 700, "c"}, {712, 712}, {456, 700, "c"}, closed=true, char="firm", amount=0.8, seed=11}
SEATM = SEATO:mask() - ellipse(694, 670, 17, 9)
seat_lit = pile{{"burnt sienna", 2}, {"yellow ochre", 1.3}, {"raw umber", 0.7}, {"lead white", 0.35}, medium=0.25, name="seat_lit"}
work(SEATM, {hand="body", pile=seat_lit, angle=0.02, angle_jitter=0.12, coverage=2.8, fill=true, clip=true, length={60, 160}})
stone = pile{{"lead white", 3}, {"raw umber", 0.3}, {"cobalt blue", 0.15}, name="stone"}
local dab = brush("round", 14)
dab:load(stone, 1.0); dab:touch(690, 670, {pressure=0.7, drag={1, 0}})
dab:load(stone, 0.8); dab:touch(698, 669, {pressure=0.6, drag={1, 0}})

-- back: a top rail that rises in the middle, a lower rail, uprights, five slats none quite upright
long(mid, function(t) return 512 + 396 * t, 518 - 24 * math.sin(math.pi * t) end, 0, 1, 3, 3)
long(mid, function(t) return 520 + 382 * t, 586 - 10 * math.sin(math.pi * t) end, 0, 1, 3, 3)
s(mid, {{516, 512, 0.9}, {514, 580, 0.9}, {513, 640, 0.85}}, 3)
s(mid, {{906, 512, 0.9}, {908, 580, 0.9}, {910, 642, 0.85}}, 3)
for _, sl in ipairs{{590, -3}, {650, 2}, {708, -1}, {768, 3}, {830, -2}} do
  s(thin, {{sl[1], 506 - 6, 0.9}, {sl[1] + sl[2], 582, 0.8}}, 2)
end
-- the front edge of the seat, and four legs that splay
long(mid, function(t) return 458 + 500 * t, 708 + 9 * math.sin(math.pi * t) end, 0, 1, 3, 3)
s(mid, {{486, 720, 0.9}, {478, 800, 0.85}, {468, 870, 0.5}}, 3)
s(mid, {{934, 720, 0.9}, {944, 800, 0.85}, {955, 868, 0.5}}, 3)
s(mid, {{524, 722, 0.85}, {521, 790, 0.8}, {518, 836, 0.5}}, 3)
s(mid, {{898, 722, 0.85}, {901, 790, 0.8}, {905, 834, 0.5}}, 3)
