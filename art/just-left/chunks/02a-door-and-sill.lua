-- THE DOOR, with the lamp still on inside and its light on the sill. THE CHAIR out in the sun, a red cloth over its back.
-- THE CUP. Shadows are shapes: the chair's lies long across the sunlit boards toward the door.
palette{scrape={L1, L2, L3, S4, WALLP, WALLD}}
dry_all({{200, 60}, {500, 120}, {300, 500}, {200, 700}})
DOORP = pile{{"bone black", 3}, {"raw umber", 1}, {"cobalt blue", 0.3}, name="the doorway"}
LAMP = pile{{"lead white", 6}, {"Naples yellow", 1.2}, {"yellow ochre", 0.6}, name="the lamp, still on"}
LAMP_D = pile{{"lead white", 3}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.4}, name="lamplight, further in"}
SILL = pile{{"lead white", 4}, {"yellow ochre", 1.3}, {"raw umber", 0.8}, {"burnt sienna", 0.2}, name="the sill, in the lamp's light"}
WOOD_L = pile{{"yellow ochre", 2.5}, {"raw umber", 1.2}, {"burnt sienna", 0.3}, name="chair, in the sun"}
WOOD_D = pile{{"raw umber", 2.2}, {"yellow ochre", 1.0}, {"bone black", 1.2}, name="chair, in the shade"}
RED_L = pile{{"vermilion", 2}, {"yellow ochre", 0.6}, {"lead white", 0.3}, name="the red, in the sun"}
RED_D = pile{{"vermilion", 1}, {"burnt sienna", 1}, {"raw umber", 0.6}, {"cobalt blue", 0.2}, name="the red, turned from it"}
function lay(m, p, opt) opt = opt or {}
  for pass = 1, 2 do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
-- the doorway: from the floor line up out of the picture; a hand's breadth of lamplight down its right side
local d0, d1 = 0.55, 1.15
doorm = poly{P(d0, WALLY, 0), P(d1, WALLY, 0), P(d1, WALLY, 0.7), P(d0, WALLY, 0.7)}
lay(doorm, DOORP, {w=10, angle=math.pi / 2, at={P(0.85, WALLY, 0.25)}})
lampm = poly{P(d1 - 0.16, WALLY, 0), P(d1 - 0.02, WALLY, 0), P(d1 - 0.02, WALLY, 0.7), P(d1 - 0.16, WALLY, 0.7)}
lay(lampm, LAMP, {w=6, angle=math.pi / 2, at={P(d1 - 0.09, WALLY, 0.2)}, piles={{LAMP, 1}, {LAMP_D, function(x, y) return 1.5 * clamp((P(d1 - 0.07, WALLY)[1] - x) / 40, 0, 1) end}}})
-- the sill: a strip of board at the door's foot, warm where the lamp falls on it
sillm = poly{P(d0 - 0.03, WALLY - 0.02), P(d1 + 0.03, WALLY - 0.02), P(d1 + 0.03, WALLY - 0.12), P(d0 - 0.03, WALLY - 0.12)}
lay(sillm, S1, {w=6, at={P(0.7, WALLY - 0.07)}, piles={{S1, 1}, {SILL, function(x, y) return 3 * clamp((x - P(d1 - 0.45, WALLY)[1]) / 120, 0, 1) end}}})
