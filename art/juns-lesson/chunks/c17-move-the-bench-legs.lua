-- The bench's legs stand exactly in front of the left dent and the right wheel, the things meitan named first. A bench
-- is wider than I drew it. Scrape the two legs off, give back what was behind them, and stand the legs further out,
-- against the wall on either side. The rail gets a second, warmer coat right across.
k2 = knife{width=56}
for _, bx in ipairs{190, 810} do
  k2:scrape({{bx, 108}, {bx, 300}, {bx, 480}, {bx, 610}}, {pressure=1}); k2:wipe()
  k2:scrape({{bx + 40, 606}, {bx + 150, 640}}, {pressure=1}); k2:wipe()
end
wait(8 * 24 * 60)
upper = rect(0, 108, W, GAP - 108)
for _, bx in ipairs{190, 810} do
  work(rect(bx - 36, 108, 72, GAP - 108), {hand="broad", tool={kind="filbert", width=20}, angle=1.54, angle_jitter=0.05, coverage=3, fill=true, length={60, 150}, clip=upper,
       piles={{walnut, function(x, y) return clamp(1 - (x - PL) / 700, 0.2, 1) * ((y < 300) and 1 or 0.6) end}, {ebony, function(x, y) return clamp((x - PL) / 600, 0.25, 1) end}}})
  work(rect(bx - 36, GAP - 1, 72, FY - GAP + 1), {hand="body", pile=ebony, angle=0, angle_jitter=0.08, coverage=2.8, fill=true, length={20, 50}, clip=true})
  local fl = rect(bx - 44, FY + 1, 220, 190)
  work(fl, {hand="body", tool={kind="filbert", width=14}, angle=function(x, y) return math.atan(y - HY + 30, x - 500) end, angle_jitter=0.05,
       coverage=2.6, fill=true, length={30, 90}, clip=rect(0, FY + 1, W, H),
       piles={{wood_lit, function(x, y) return clamp(1 - (y - FY) / 90, 0.05, 1) * clamp(1.25 - x / 1000, 0.3, 1) end}, {wood_mid, 0.5}, {warm, 0.9}, {shade, function(x, y) return clamp((y - 575) / 130, 0, 1) end}}})
end
days = 0
while (drying(190, 300) ~= "dry" or drying(810, 465) ~= "dry" or drying(200, 520) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
for k = -9, 9 do
  local X = k * 9 + 2.5
  local xa = on_floor(X, 540)
  if (xa > 130 and xa < 380) or (xa > 750 and xa < 990) then
    fine:reload(seam, 0.8)
    fine:gesture({{on_floor(X, FY + 1), FY + 1, 0.15}, {on_floor(X, 520), 520, 0.3}, {on_floor(X, 580), 580, 0.48}, {on_floor(X, 680), 680, 0.7}}, {wobble=0.5})
  end
end
-- the right wheel and the left dent, which were behind the legs
do
  local wx, wy = wheels[2], FY - 13
  local w = brush("round", 27); w:load(brass_d, 1); w:touch(wx, wy, {pressure=0.95})
  fine:reload(brass_d, 1); fine:stroke({{wx - 9, GAP - 2}, {wx - 9.5, wy + 2}}, {pressure=0.9}); fine:stroke({{wx - 11, GAP - 1}, {wx + 11, GAP - 1}}, {pressure=0.9})
  local w2 = brush("round", 18); w2:load(brass, 1); w2:touch(wx - 2, wy - 1.5, {pressure=0.9})
  fine:reload(glint, 1); fine:gesture({{wx - 8.5, wy - 6, 0.5}, {wx - 10.5, wy - 1, 0.7}, {wx - 9, wy + 4, 0.4}}, {})
  fine:reload(seam, 0.9); fine:stroke({{wx - 11, FY + 2}, {wx + 16, FY + 2.5}}, {pressure=0.7})
  local dx, dy = dents[1][1], dents[1][2]
  local p = brush("round", 9); p:load(pale, 1); p:touch(dx - 8, dy, {pressure=0.9, drag={16, 0}})
  fine:reload(seam, 0.9)
  fine:gesture({{dx - 19, dy - 0.5, 0.35}, {dx - 10, dy + 4.6, 0.7}, {dx + 2, dy + 5.6, 0.75}, {dx + 14, dy + 4.4, 0.65}, {dx + 21, dy, 0.3}}, {})
  fine:reload(wood_dark, 0.6); fine:gesture({{dx - 18, dy - 2, 0.25}, {dx, dy - 5, 0.4}, {dx + 19, dy - 2, 0.25}}, {})
end
-- the bench, where it should stand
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
