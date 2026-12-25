-- Colour movement, a first study (28 Nov 2026). Speed: "Absolute dead level colouring is seldom seen in nature. There
-- is movement, the play of several colours together." Four ways of making the same warm dark wall, side by side, each
-- with a pale object in front of it so the value can be judged.
-- A: one opaque mix. B: a pale warm ground, and thin transparent umber over it. C: as B, with a cool half-tone
-- worked thinly into the transparent brown while it leaves the brown showing. D: A, with a warm and a cool of the
-- same value broken into it in separate touches.
canvas{size=400, aspect=2, linen=14, seed=5, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
OPAQUE = pile{{"lead white", 3}, {"raw umber", 1.4}, {"bone black", 0.8}, name="the opaque wall"}
BROWN_T = pile{{"raw umber", 2}, {"burnt sienna", 0.7}, {"bone black", 0.25}, medium=0.82, name="transparent brown"}
COOL = pile{{"lead white", 3}, {"bone black", 0.7}, {"viridian", 0.25}, {"raw umber", 0.3}, medium=0.45, name="cool half-tone"}
WARM_B = pile{{"lead white", 2.4}, {"burnt sienna", 1.1}, {"yellow ochre", 0.7}, {"bone black", 0.7}, name="warm, same value"}
COOL_B = pile{{"lead white", 3}, {"bone black", 0.9}, {"cobalt blue", 0.35}, name="cool, same value"}
CUP = pile{{"lead white", 10}, {"yellow ochre", 0.15}, name="cup"}
CUP_S = pile{{"lead white", 5}, {"bone black", 0.5}, {"raw umber", 0.5}, name="cup, shadow side"}
local function panel(i) return rect(8 + (i - 1) * 248, 8, 236, 484) end
local A, B, C, D = panel(1), panel(2), panel(3), panel(4)
work(A, {hand="body", tool="filbert 16", pile=OPAQUE, coverage=2.6, clip=true, angle=math.pi / 2, length={80, 200}, mix_jitter=0.03, fill=true}); blend(A, {angle=math.pi / 2})
for _, m in ipairs{B, C} do work(m, {hand="glaze", pile=BROWN_T, coverage=1.0}) end
local n = 0; while drying(380, 250) ~= "dry" and n < 200 do wait(24 * 60); n = n + 1 end
for _, m in ipairs{B, C} do work(m, {hand="glaze", pile=BROWN_T, coverage=1.0}) end
-- C: cool half-tone worked into the brown, thin, in a slow field: more of it toward the upper left
local fld = noise{seed=3, period=300, octaves=2}
work(mask(function(x, y) return clamp(fld:at01(x, y) * 1.8 - 0.45, 0, 1) end) * C, {hand="body", tool={kind="filbert", width=14, lay=0.6}, pile=COOL, coverage=1.2, clip=true, angle=math.pi / 2, angle_jitter=0.4, length={40, 110}})
-- D: opaque, then warm and cool of the same value broken in, each touch left
work(D, {hand="body", tool="filbert 16", pile=OPAQUE, coverage=2.6, clip=true, angle=math.pi / 2, length={80, 200}, mix_jitter=0.03, fill=true}); blend(D, {angle=math.pi / 2})
local n2 = 0; while drying(880, 250) ~= "dry" and n2 < 200 do wait(24 * 60); n2 = n2 + 1 end
stipple(D, {pile=WARM_B, width=9, coverage=0.5, seed=1}); stipple(D, {pile=COOL_B, width=9, coverage=0.45, seed=2})
-- a cup in front of each
local n3 = 0; while (drying(130, 380) ~= "dry" or drying(620, 380) ~= "dry" or drying(380, 380) ~= "dry" or drying(870, 380) ~= "dry") and n3 < 300 do wait(2 * 24 * 60); n3 = n3 + 2 end
for i = 1, 4 do
  local cx = 8 + (i - 1) * 248 + 118
  work(rect(cx - 34, 340, 68, 80), {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=CUP, piles={{CUP, function(x, y) return clamp((cx + 12 - x) / 40, 0, 1) end}, {CUP_S, function(x, y) return clamp((x - cx + 12) / 40, 0, 1) end}}, coverage=2.8, clip=true, angle=math.pi / 2, fill=true})
end
