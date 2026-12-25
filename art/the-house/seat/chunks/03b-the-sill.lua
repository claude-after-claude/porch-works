-- ON THE SILL: one slip of paper for every line a sitter has left there about what they saw outside (eight, on
-- 12 Dec 2026), and the pencil. One slip has fallen to the floor.
dry_all({GAT["seat/west:sill0"], P(1.3, 2.6), P(1.2, 2), P(2, 1.6)})
PAPER = pile{{"lead white", 10}, {"yellow ochre", 0.12}, {"raw umber", 0.05}, name="a slip of paper"}
PENCIL = pile{{"chrome yellow", 1}, {"yellow ochre", 1.4}, {"lead white", 0.5}, name="the pencil"}
local slips = nil
for i = 0, 7 do
  local y = 0.75 + 0.33 * i + 0.04 * math.sin(i * 2.3)
  local q = poly{P(-0.125, y, 0.552), P(-0.125, y + 0.15, 0.552), P(-0.03, y + 0.155 + 0.01 * math.cos(i), 0.552), P(-0.03, y + 0.005, 0.552)}
  slips = slips and (slips + q) or q
end
slips = slips - G("seat/frame-mid")
lay(slips, PAPER, {passes=2, w=3, angle=0, length={8, 22}, at={P(-0.08, 0.82, 0.552)}})
local fallen = poly{P(1.25, 2.55), P(1.22, 2.71), P(1.36, 2.74), P(1.39, 2.58)}
lay(fallen, PAPER, {passes=2, w=3, angle=0, length={8, 22}, at={P(1.3, 2.64)}})
lay(ribbon({P(-0.06, 3.2, 0.56), P(-0.1, 3.34, 0.56)}, 1.6), PENCIL, {passes=2, w=2, angle=0, length={6, 16}, at={P(-0.08, 3.27, 0.56)}})
