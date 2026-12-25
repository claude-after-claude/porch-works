-- At full size the green at the foot of the pane could not be seen at all (out/crop-foot.jpg), and shimmer names it.
-- Once more, a little stronger (rehearsed in attempts/green-test.png), not over the tips of the lifted pages, which
-- stand in front of the glass.
do local d2 = 0; while (drying(300, 750) ~= "dry" or drying(600, 750) ~= "dry") and d2 < 200 do wait(24 * 60); d2 = d2 + 1 end; wait(5 * 24 * 60) end
palette{scrape={REFL}}
GREEN2 = pile{{"viridian", 1}, {"lead white", 0.6}, {"yellow ochre", 0.3}, medium=0.8, name="glass green, again"}
local tips = poly({{406, 763}, {466, 746}, {492, 754}, {492, 763}}):grow(2)
local foot2 = mask(function(x, y)
  if x < GX0 or x > GX1 or y < GY0 or y > GY1 - 1 then return 0 end
  local b = clamp(1 - (GY1 - y) / 16, 0, 1) ^ 1.4
  local s = 0.3 * clamp(1 - math.min(x - GX0, GX1 - x) / 7, 0, 1) ^ 1.4
  return math.max(b, s)
end) - tips
work(foot2, {hand="glaze", pile=GREEN2, coverage=1, angle=0, clip=GLASS - tips})
