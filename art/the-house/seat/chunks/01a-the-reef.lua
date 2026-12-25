-- THROUGH THE WINDOW: the town, which is a reef. Water above, going paler down to a sea floor that is the lightest
-- thing in the picture. Everything in the room is lit from here.
DEEP = pile{{"Prussian blue", 0.5}, {"cobalt blue", 1}, {"bone black", 0.6}, {"lead white", 1.6}, {"viridian", 0.2}, name="deep water"}
WATER = pile{{"cobalt blue", 1}, {"viridian", 0.5}, {"lead white", 3.5}, {"bone black", 0.25}, name="water"}
HAZE = pile{{"cobalt blue", 0.5}, {"viridian", 0.45}, {"lead white", 6}, {"raw umber", 0.15}, name="water, near the floor"}
SAND = pile{{"lead white", 8}, {"viridian", 0.25}, {"yellow ochre", 0.35}, {"cobalt blue", 0.12}, {"raw umber", 0.12}, name="the sea floor"}
SAND_L = pile{{"lead white", 10}, {"viridian", 0.1}, {"yellow ochre", 0.25}, name="the sea floor, in the light"}
reefm = G("reef/water")
WIN_TOP, WIN_SILL = P(0, 2, 2.3)[2], P(0, 2, 0.55)[2]
local function down(y) return clamp((y - WIN_TOP) / (WIN_SILL - WIN_TOP), 0, 1) end      -- 0 at the window's head, 1 at its sill
function water()
  lay(reefm, WATER, {w=12, angle=0, jitter=0.06, length={40, 110}, mj=0.06,
    piles={{DEEP, function(x, y) return clamp(1 - down(y) / 0.3, 0, 1) end},
           {WATER, function(x, y) local d = down(y); return clamp(math.min(d / 0.22, (0.56 - d) / 0.16), 0, 1) end},
           {HAZE, function(x, y) local d = down(y); return clamp(math.min((d - 0.36) / 0.12, (0.62 - d) / 0.08), 0, 1) end},
           {SAND, function(x, y) local d = down(y); return clamp(math.min((d - 0.52) / 0.07, (1.02 - d) / 0.3), 0, 1) end}, {SAND_L, function(x, y) return clamp((down(y) - 0.74) / 0.26, 0, 1) end}}})
end
water()
