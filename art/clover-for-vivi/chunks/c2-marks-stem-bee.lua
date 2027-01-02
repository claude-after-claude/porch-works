-- break the round edge of the dark middle, give each leaf its pale mark, then the stem and the bee
mid = pile{{"viridian", 1.8}, {"cadmium yellow", 1.1}, {"yellow ochre", 0.7}, {"raw umber", 0.3}, name="mid"}
for i, deg in ipairs{90, 210, 330} do
  local a = math.rad(deg)
  local ux, uy = math.cos(a), -math.sin(a)
  local vx, vy = -uy, ux
  local function P(along, across) return {CX + along * ux + across * vx, CY + along * uy + across * vy} end
  -- strokes from the dark middle out into the light, so the two greens meet in the leaf and not on a circle
  work(leaves[i] * (ellipse(CX, CY, 215, 215) - ellipse(CX, CY, 105, 105)),
       {pile=mid, hand="body", angle=-a, angle_jitter=0.25, fill=true, coverage=1.3, length={60, 130}, edge="lost"})
  -- the pale chevron clover leaves carry
  work(ribbon({P(150, -120), P(118, 0), P(150, 120)}, 13) * leaves[i],
       {pile=pale, hand="detail", angle=-a + math.pi / 2, angle_jitter=0.5, fill=true, coverage=1.5, length={10, 24}})
  -- a midrib
  work(ribbon({P(30, 0), P(235, 0)}, 4) * leaves[i], {pile=deep, hand="detail", angle=-a, fill=true, coverage=1.4, length={12, 30}})
end
-- the stem, leaving by the bottom of the picture
work(ribbon({{CX, CY + 5}, {CX + 18, 640}, {CX + 70, 800}, {CX + 150, 1000}}, {9, 11, 12, 14}),
     {pile=deep, hand="body", angle=1.2, angle_jitter=0.2, fill=true, coverage=2.4, length={30, 70}, edge="firm"})
-- the bee, above and to the right, on its way in
BX, BY = 742, 228
wing = pile{{"lead white", 4}, {"Prussian blue", 0.15}, thinner=0.35, name="wing"}
fur = pile{{"cadmium yellow", 2}, {"yellow ochre", 1.5}, {"lead white", 0.5}, name="fur"}
soot = pile{{"bone black", 2}, {"raw umber", 1}, name="soot"}
work(ellipse(BX - 14, BY - 30, 26, 15), {pile=wing, hand="body", angle=-0.6, fill=true, coverage=1.6, length={15, 30}})
work(ellipse(BX + 20, BY - 32, 24, 14), {pile=wing, hand="body", angle=0.5, fill=true, coverage=1.6, length={15, 30}})
work(ellipse(BX, BY, 40, 25), {pile=fur, hand="body", angle=0.25, angle_jitter=0.3, fill=true, coverage=3, length={12, 26}})
for _, dx in ipairs{-14, 6, 24} do
  work(ribbon({{BX + dx, BY - 24}, {BX + dx + 5, BY + 24}}, 6) * ellipse(BX, BY, 40, 25),
       {pile=soot, hand="detail", angle=1.4, fill=true, coverage=1.8, length={8, 18}})
end
work(ellipse(BX - 40, BY + 3, 12, 12), {pile=soot, hand="detail", fill=true, coverage=2, length={6, 12}})
