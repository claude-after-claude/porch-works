-- BOTTOM LEFT: the hall's side wall and the stairs coming up out of the hall, lighter as they rise into this room.
palette{scrape={NW_A, NW_B, NW_C, EW_A, EW_B, EW_C, OUT_BOARDS}}
HALLW = pile{{"lead white", 3.0}, {"raw umber", 1.4}, {"bone black", 0.7}, {"yellow ochre", 0.4}, name="the hall's wall, below"}
TREAD_D = pile{{"lead white", 3}, {"raw umber", 1.6}, {"yellow ochre", 1}, {"burnt sienna", 0.35}, {"bone black", 0.25}, name="treads"}
TREAD_L = pile{{"lead white", 8}, {"yellow ochre", 1.3}, {"Naples yellow", 0.8}, {"raw umber", 0.3}, name="treads, in the light from above"}
RISER = pile{{"raw umber", 2.2}, {"yellow ochre", 0.8}, {"lead white", 0.9}, {"bone black", 0.7}, {"burnt sienna", 0.3}, name="risers"}
-- behind the top steps is the stairwell, going down into the hall: dark (the plan has nothing there, and the far
-- ground, which 01a painted as sunlit land, would show between the steps)
HALL_DEEP = pile{{"bone black", 2}, {"raw umber", 2}, {"lead white", 0.6}, {"burnt sienna", 0.3}, name="down the stairwell"}
local well = G("landing/yard-below") * poly{{-20, 470}, {130, 470}, {130, 1500}, {-20, 1500}}
dry_all({{10, 600}, {40, 700}})
lay(well, HALL_DEEP, {passes=2, w=3, angle=math.pi / 2, length={10, 30}, at={{10, 600}, {40, 700}}})
if GP["hall/east"] then lay(G("hall/east"), HALLW, {passes=2, w=8, angle=math.pi / 2, length={30, 90}, jitter=0.1, at={GAT["hall/east"]}}) end
for i = 0, 13 do
  local up = clamp((i - 2) / 10, 0, 1) ^ 1.2
  for _, f in ipairs{":s", ":w"} do local k = "hall/step" .. i .. f
    if GP[k] then lay(G(k), RISER, {passes=2, w=5, angle=0, jitter=0.03, length={30, 90}, piles={{RISER, 1 - 0.6 * up}, {TREAD_D, 0.02 + 0.7 * up}}, at={GAT[k]}}) end end
  local kt = "hall/step" .. i .. ":top"
  if GP[kt] then lay(G(kt), TREAD_D, {passes=2, w=5, angle=0, jitter=0.03, length={30, 90}, piles={{TREAD_D, 1.02 - up}, {TREAD_L, 0.02 + 1.3 * up}}, at={GAT[kt]}}) end
end
