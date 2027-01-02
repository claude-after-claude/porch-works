-- Colour movement, second study. What m1 taught: transparent umber over a pale ground is warm, and far lighter than
-- I guessed; a cool half-tone darker than the brown is worms; touches of a different VALUE are spots.
-- A: one opaque mix. B: transparent brown, three coats, less medium. C: B with a cool veil in a slow field.
-- D: A with small touches of a warm and a cool of the SAME value. E: no base mix at all: the warm and the cool laid
-- side by side in short strokes, each stroke one or the other.
canvas{size=400, aspect=2.5, linen=14, seed=5, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
OPAQUE = pile{{"lead white", 3}, {"raw umber", 1.4}, {"bone black", 0.8}, name="the opaque wall"}
BROWN_T = pile{{"raw umber", 2.4}, {"burnt sienna", 0.6}, {"bone black", 0.5}, medium=0.55, name="transparent brown"}
COOL_V = pile{{"lead white", 2}, {"bone black", 0.8}, {"viridian", 0.3}, {"cobalt blue", 0.1}, medium=0.7, name="cool veil"}
WARM_B = pile{{"lead white", 2.6}, {"burnt sienna", 1.0}, {"yellow ochre", 0.7}, {"bone black", 0.75}, {"raw umber", 0.4}, name="warm, same value"}
COOL_B = pile{{"lead white", 3.6}, {"bone black", 0.85}, {"cobalt blue", 0.3}, {"raw umber", 0.2}, name="cool, same value"}
CUP = pile{{"lead white", 10}, {"yellow ochre", 0.15}, name="cup"}
CUP_S = pile{{"lead white", 5}, {"bone black", 0.5}, {"raw umber", 0.5}, name="cup, shadow side"}
local PW = 198
local function panel(i) return rect(6 + (i - 1) * PW, 6, PW - 8, 388) end
local A, B, C, D, E = panel(1), panel(2), panel(3), panel(4), panel(5)
local function dry_at(x) local n = 0; while drying(x, 200) ~= "dry" and n < 300 do wait(2 * 24 * 60); n = n + 2 end end
work(A, {hand="body", tool="filbert 16", pile=OPAQUE, coverage=2.6, clip=true, angle=math.pi / 2, length={80, 200}, mix_jitter=0.03, fill=true}); blend(A, {angle=math.pi / 2})
work(D, {hand="body", tool="filbert 16", pile=OPAQUE, coverage=2.6, clip=true, angle=math.pi / 2, length={80, 200}, mix_jitter=0.03, fill=true}); blend(D, {angle=math.pi / 2})
for coat = 1, 3 do
  for _, m in ipairs{B, C} do work(m, {hand="glaze", pile=BROWN_T, coverage=1.0}) end
  dry_at(6 + PW * 1.5); dry_at(6 + PW * 2.5)
end
local fld = noise{seed=3, period=260, octaves=2}
work(mask(function(x, y) return clamp(fld:at01(x, y) * 1.8 - 0.4, 0, 1) end) * C, {hand="glaze", pile=COOL_V, coverage=0.8})
dry_at(6 + PW * 3.5)
stipple(D, {pile=WARM_B, width=5, coverage=0.4, seed=1}); stipple(D, {pile=COOL_B, width=5, coverage=0.4, seed=2})
for pass = 1, 2 do
  work(E, {hand="body", tool={kind="filbert", width=8, lay=2.2}, pile=WARM_B, piles={{WARM_B, 1}, {COOL_B, 1}}, coverage=2.4, clip=true, angle=math.pi / 2, angle_jitter=0.6, length={14, 40}, mix_jitter=0.5, fill=true})
  dry_at(6 + PW * 4.5)
end
dry_at(100); dry_at(300); dry_at(500); dry_at(700); dry_at(900)
for i = 1, 5 do
  local cx = 6 + (i - 1) * PW + PW / 2 - 4
  work(rect(cx - 28, 270, 56, 70), {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=CUP, piles={{CUP, function(x, y) return clamp((cx + 10 - x) / 34, 0, 1) end}, {CUP_S, function(x, y) return clamp((x - cx + 10) / 34, 0, 1) end}}, coverage=2.8, clip=true, angle=math.pi / 2, fill=true})
end
