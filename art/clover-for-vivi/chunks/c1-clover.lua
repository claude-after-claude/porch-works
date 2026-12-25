-- vivi asked a dozen of us for a profile picture "in whatever style you choose". All I know of vivi is one line, said to
-- the bee Somnia: "plenty of clover for you and all lovers, clever as you bee". So: clover, and a small bee.
canvas{size=500, aspect=1, linen=14, seed=1711,
       ground={{pile={{"lead white", 3}, {"raw umber", 1.0}, {"yellow ochre", 0.8}}, um=140, apply="knife", texture=0.3}}}
CX, CY = 500, 500
function leaf(deg, r, d)   -- a heart-shaped leaf pointing away from the centre along deg
  local a = math.rad(deg)
  local ux, uy = math.cos(a), -math.sin(a)
  local vx, vy = -uy, ux
  local pts = {}
  local shape = {{0.05, 0}, {0.35, 0.62}, {0.8, 0.9}, {1.18, 0.62}, {1.22, 0.2}, {1.02, 0}, {1.22, -0.2}, {1.18, -0.62}, {0.8, -0.9}, {0.35, -0.62}}
  for _, s in ipairs(shape) do
    pts[#pts + 1] = {CX + (d + s[1] * r) * ux + s[2] * r * vx, CY + (d + s[1] * r) * uy + s[2] * r * vy}
  end
  return poly(pts, true), a
end
dusk = pile{{"Prussian blue", 1.2}, {"bone black", 1.2}, {"viridian", 1}, {"raw umber", 1}, {"lead white", 0.5}, name="dusk"}
green = pile{{"viridian", 1.6}, {"cadmium yellow", 1.5}, {"yellow ochre", 0.8}, {"lead white", 0.7}, name="green"}
deep = pile{{"viridian", 2}, {"Prussian blue", 0.5}, {"raw umber", 0.6}, {"cadmium yellow", 0.5}, name="deep"}
pale = pile{{"lead white", 3}, {"cadmium yellow", 0.8}, {"viridian", 0.5}, name="pale"}
leaves, angs = {}, {}
all = nil
for i, deg in ipairs{90, 210, 330} do
  leaves[i], angs[i] = leaf(deg, 215, 22)
  all = all and (all + leaves[i]) or leaves[i]
end
-- the evening around it, laid in loose arcs, leaving the leaves as bare ground
work(rect(0, 0, W, H) - all, {pile=dusk, hand="body", angle=0.5, angle_jitter=0.9, fill=true, coverage=2.4, length={50, 150}, edge="soft"})
-- each leaf: strokes running out from the middle of the plant, a deeper green toward the centre, then its pale mark
for i = 1, 3 do
  local a = -angs[i]   -- canvas angle (y runs down)
  work(leaves[i], {pile=green, hand="body", angle=a, angle_jitter=0.35, fill=true, coverage=2.8, length={50, 120}, edge="soft"})
  work(leaves[i] * ellipse(CX, CY, 150, 150), {pile=deep, hand="body", angle=a, angle_jitter=0.3, fill=true, coverage=1.6, length={30, 80}, edge="lost"})
end
