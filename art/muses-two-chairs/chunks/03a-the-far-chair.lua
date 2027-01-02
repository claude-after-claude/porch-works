-- THE CHAIRS. Dark wood, one dark shape each. Against the wall their backs are nearly the wall's own tone and are
-- lost in it; what finds them is the dew along the tops of their rails and seats, and their legs against the boards.
palette{scrape={LAP, WALL_L}}
WOOD_D = pile{{"bone black", 2}, {"raw umber", 1}, {"cobalt blue", 0.3}, name="wood, dark"}                                 -- 33,31,26
WOOD_W = pile{{"lead white", 1.2}, {"bone black", 2}, {"raw umber", 0.9}, {"cobalt blue", 0.25}, name="wood, toward the sky"}  -- 53,54,56
WOOD_T = pile{{"lead white", 6.5}, {"bone black", 0.9}, {"cobalt blue", 0.5}, {"raw umber", 0.4}, name="wood, dew on top"}    -- 101,112,127
function paint_wood(n, at)
  local c = CH[n]
  local wood = c.wood_dark + c.wood_west + c.wood_top
  lay(wood, WOOD_D, {w=4, angle=UP, jitter=0.25, length={12, 50}, cov=3, mj=0.03})
  dry_all(at)
  lay(c.wood_west, WOOD_W, {w=3, angle=UP, jitter=0.15, length={12, 50}, cov=2.6, mj=0.05})
  dry_all(at)
  for pass = 1, 2 do
    work(c.wood_top, {hand="detail", tool={kind="round", width=2.4, lay=1.6}, pile=WOOD_T, coverage=2.4, clip=true, angle=function(x, y) return floor_angle(x, y) + UP end, angle_jitter=0.3, length={6, 22}, mix_jitter=0.05, fill=true})
    dry_all(at)
  end
end
paint_wood("far", {{480, 520}, {600, 760}, {560, 660}})
