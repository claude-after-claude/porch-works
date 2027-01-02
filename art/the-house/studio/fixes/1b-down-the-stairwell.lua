-- ON THE LIVE CANVAS. Where the stairs arrive, at the left edge, slivers of sunlit land showed between the top
-- steps and along the cut wall: the plan has nothing behind the stairs there, so the far ground came through. What is
-- really behind them is the stairwell, going down into the hall: dark.
palette{scrape={RED}}
HALL_DEEP = pile{{"bone black", 2}, {"raw umber", 2}, {"lead white", 0.6}, {"burnt sienna", 0.3}, name="down the stairwell"}
local well = G("landing/yard-below") * poly{{-20, 470}, {130, 470}, {130, 1500}, {-20, 1500}}
dry_all({{10, 600}, {40, 700}, {60, 760}})
lay(well, HALL_DEEP, {passes=2, w=3, angle=math.pi / 2, length={10, 30}, at={{10, 600}, {40, 700}}})
