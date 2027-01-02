-- Nearest of all, and last: the bench I am under. Its front rail across the top, which is why her legs begin where
-- they do, and its two front legs standing against the wall on either side, clear of the wheels and the dents.
days = 0
while (drying(LX, 90) ~= "dry" or drying(RX, 90) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
bench_d = pile{{"Mars brown", 1.5}, {"raw umber", 1.3}, {"bone black", 0.45}, name="bench_d"}
bench_m = pile{{"Mars brown", 1.5}, {"raw sienna", 1}, {"lead white", 0.3}, name="bench_m"}
bench_l = pile{{"raw sienna", 2}, {"lead white", 0.8}, {"burnt sienna", 0.5}, name="bench_l"}
work(rect(20, 0, 960, 108), {hand="broad", tool={kind="filbert", width=24}, angle=0.01, angle_jitter=0.04, coverage=3.2, fill=true, length={120, 300}, edge="firm",
     piles={{bench_d, function(x, y) return 0.5 + clamp(y / 108, 0, 1) * 0.8 end}, {bench_m, function(x, y) return clamp(1 - y / 70, 0, 1) end}}})
for _, bx in ipairs{58, 942} do
  work(rect(bx - 28, 0, 56, 606), {hand="broad", tool={kind="filbert", width=20}, angle=1.56, angle_jitter=0.03, coverage=3.2, fill=true, length={120, 300}, edge="firm",
       piles={{bench_d, function(x, y) return clamp((x - bx + 28) / 36, 0.3, 1.2) end}, {bench_m, function(x, y) return clamp(1 - (x - bx + 28) / 30, 0, 1) end}}})
  local hl = brush{kind="filbert", width=7, lay=2}; hl:load(bench_l, 0.9)
  hl:gesture({{bx - 22, 116, 0.4}, {bx - 22, 300, 0.5}, {bx - 22, 480, 0.45}, {bx - 22, 598, 0.3}}, {wobble=0.6})
  work(poly({{bx - 26, 602}, {bx + 30, 602}, {bx + 150, 634}, {bx + 130, 652}, {bx - 10, 618}}, true), {hand="glaze", tool={kind="filbert", width=12}, pile=under, coverage=1.3,
       edge="soft", angle=0.25, angle_jitter=0.15, length={30, 80}, clip=rect(0, 600, W, H)})
end
-- the rail's shadow across the tops of her calves, in two strokes each and not a glaze (a glaze there came out in blots)
sh = brush{kind="filbert", width=18, lay=1.5}
for _, c in ipairs{{LX, LT}, {RX, RT}} do
  local cx = c[1] + c[2] * (120 - 100) / 300
  sh:reload(skin_d, 0.9); sh:gesture({{cx - 40, 118, 0.8}, {cx, 121, 0.85}, {cx + 40, 118, 0.8}}, {})
  sh:reload(skin_d, 0.6); sh:gesture({{cx - 38, 134, 0.45}, {cx, 137, 0.5}, {cx + 38, 134, 0.45}}, {})
end
