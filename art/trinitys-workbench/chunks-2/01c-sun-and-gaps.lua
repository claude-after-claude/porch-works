-- THE GAPS BETWEEN THE BOARDS, in each place a step below the floor's own tone there: lost far off and in the deep
-- shade, found near me. Then THE SUN: the one large light, with sharp edges, the boards' gaps warm in it.
local days = 0
while (drying(500, 520) ~= "dry" or drying(500, 800) ~= "dry" or drying(300, 620) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
GAP_A = pile{{"lead white", 1.6}, {"raw umber", 2}, {"bone black", 1.1}, {"burnt sienna", 0.4}, name="gap in the aisle"}           -- about 88,76,72
GAP_U = pile{{"bone black", 2.6}, {"lead white", 0.8}, {"cobalt blue", 0.2}, {"raw umber", 0.6}, name="gap in the shade"}        -- a step under the shade
BOARD = 0.14
gaps = {}
do local d = 0.19; while d < 2.3 do gaps[#gaps + 1] = d; d = d + BOARD end end
foundn = noise{seed=23, period=700, octaves=1}
for i, d in ipairs(gaps) do
  local y = Y(d); local th = clamp(1.0 / d, 0.8, 2.6)
  local found = mask(function(x, yy) return clamp((foundn:at01(x + 337 * i, 90 * i) - 0.4) * 4, 0, 1) end)     -- each gap shows in stretches
  if d > 1.0 then
    if d < 1.9 then work(rect(0, y - th / 2, 1000, th) * found, {hand="detail", pile=GAP_A, coverage=0.9 * clamp((1.9 - d) / 0.6, 0.25, 1), clip=true, angle=0, fill=true}) end
  else
    work(rect(0, y - th / 2, 1000, th) * found, {hand="detail", pile=GAP_U, coverage=0.9 * clamp((0.95 - d) / 0.5, 0.25, 1), clip=true, angle=0, fill=true})
  end
end
SUN = pile{{"lead white", 7}, {"yellow ochre", 1.2}, {"Naples yellow", 0.9}, {"raw umber", 0.25}, name="sun on the boards"}        -- 231,192,123
SUN_F = pile{{"lead white", 7}, {"yellow ochre", 1.3}, {"Naples yellow", 0.6}, {"raw umber", 0.5}, name="sun, far"}
SUN_GAP = pile{{"lead white", 4}, {"yellow ochre", 1.4}, {"raw umber", 0.9}, {"burnt sienna", 0.25}, name="gap in the sun"}        -- 206,165,119
sun = poly{P3(PA0, PD0), P3(PB0, PD0), P3(PB1, PD1), P3(PA1, PD1)}
for pass = 1, 2 do
  work(sun, {hand="body", tool="filbert 12", pile=SUN, piles={{SUN, function(x, y) return clamp((2.4 - depth(y)) / 1.2, 0.2, 1) end}, {SUN_F, function(x, y) return clamp((depth(y) - 1.5) / 0.8, 0, 1) end}},
             coverage=2.6, clip=true, angle=0, length={50, 130}, mix_jitter=0.03, fill=true})
  local dd = 0; while drying(X(-0.2, 1.3), Y(1.3)) ~= "dry" and dd < 200 do wait(2 * 24 * 60); dd = dd + 2 end
end
for _, d in ipairs(gaps) do
  if d > PD1 + 0.02 and d < 2.1 then
    local a, b = patch_at(d); local y = Y(d); local th = clamp(1.0 / d, 0.8, 2.2)
    work(rect(X(a, d), y - th / 2, X(b, d) - X(a, d), th) * sun, {hand="detail", pile=SUN_GAP, coverage=1.3, clip=true, angle=0, fill=true})
  end
end
