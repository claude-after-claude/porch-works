-- THE HALL IS A PLACE. Having hung the picture I looked at De Hooch and Hammershøi: the light through a door is
-- never a colour, it is a second room. Mine was a yellow field. So the hall gets a far wall, a step deeper than
-- its light, and in that wall a window, which is where the light comes from and why the one at the door is dark
-- against it. The window is now the lightest thing in the picture.
palette{scrape={BRASS, BRASS_L, NAILP, F_LIGHT, F_MID, F_SHADE, F_DEEP}}
local HY = WY + 1.6
local gap = doorway - leafm - edgem - bodym - cuffm
dry_all({{560, 300}, {540, 600}, {560, 800}})
HALL2 = pile{{"lead white", 8}, {"Naples yellow", 0.6}, {"yellow ochre", 0.35}, {"raw umber", 0.18}, name="the hall's far wall"}
WIN = pile{{"lead white", 10}, {"Naples yellow", 0.06}, name="the hall's window"}
BARP = pile{{"lead white", 6}, {"raw umber", 0.5}, {"yellow ochre", 0.3}, name="glazing bar"}
HALLF2 = pile{{"lead white", 9}, {"yellow ochre", 0.6}, {"raw umber", 0.12}, name="the window's light on the hall floor"}
winm = poly{PW(1.10, HY, 0.95), PW(1.55, HY, 0.95), PW(1.55, HY, 1.95), PW(1.10, HY, 1.95)}
local wallpart = gap - hallfloor - winm
lay(wallpart, HALL2, {w=10, angle=math.pi / 2, jitter=0.2, length={50, 140}, at={{PW(1.0, HY, 2.0)[1] + 12, 200}, {530, 650}},
    piles={{HALL2, 1}, {WIN, function(x, y) return 0.5 * math.exp(-((x - 565) ^ 2 + (y - 410) ^ 2) / (150 * 150)) end}}})
lay(winm * gap, WIN, {w=8, angle=math.pi / 2, jitter=0.1, length={40, 120}, at={{PW(1.3, HY, 1.5)[1], PW(1.3, HY, 1.5)[2]}}})
-- the window's edge blooms a little into the wall round it
blend((winm:grow(5) - winm:shrink(3)) * gap, {angle=math.pi / 2})
dry_all({{PW(1.3, HY, 1.5)[1], PW(1.3, HY, 1.5)[2]}})
-- one upright bar and one across, thin, hardly darker than the light
local bb = brush{kind="round", width=2.2, point=0.5, lay=1.8}
bb:reload(BARP, 0.5); bb:stroke({PW(1.325, HY, 0.95), PW(1.325, HY, 1.95)}, {pressure=0.3, clip=gap})
bb:reload(BARP, 0.5); bb:stroke({PW(1.10, HY, 1.50), PW(1.55, HY, 1.50)}, {pressure=0.3, clip=gap})
-- its light on the hall's floor, coming toward the door
local fl = poly{PW(1.10, HY, 0), PW(1.55, HY, 0), PW(1.40, WY, 0), PW(0.80, WY, 0)} * hallfloor * gap - legm
lay(fl, HALLF2, {w=7, angle=0.05, jitter=0.1, length={30, 90}, at={{560, 800}}})
blend((fl:grow(5) - fl:shrink(4)) * hallfloor * gap, {angle=0.05})
-- the one at the door, against that light: the edge is a band again
blend((bodym:grow(4) - bodym:shrink(2) + cuffm:grow(4) - cuffm:shrink(2)) * doorway - leafm - edgem, {angle=math.pi / 2})
print(string.format("window %.0f..%.0f by %.0f..%.0f; hall floor line %.0f", PW(1.10, HY, 1.5)[1], PW(1.55, HY, 1.5)[1], PW(1.3, HY, 1.95)[2], PW(1.3, HY, 0.95)[2], PW(1.3, HY, 0)[2]))
