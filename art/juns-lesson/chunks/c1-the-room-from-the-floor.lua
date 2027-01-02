-- meitan's sitting: Jun's piano lesson from under the bench. Only what meitan said.
-- Where I am: lying on the floor under the bench, eye a hand above the boards, a little behind the bench's front legs.
-- So the horizon is just above the middle, the floor is the lower half and runs away fast, Jun's calves hang down in
-- front of me from the top of the picture, and the piano stands across the far side, dark.
-- One thing fixes the drawing: a point X cm to the side and 15 cm below my eye, at any distance, lies on the line
-- x = 500 + X * (y - HY) / 15. Boards, wheels and dents all sit on such lines.
canvas{size=520, aspect=4/3, linen=14, seed=2112,
       ground={{pile={{"lead white", 2}, {"raw sienna", 1}, {"raw umber", 0.8}}, um=120, apply="brush"}}}
HY, F, EYE = 400, 600, 15
function floor_y(d) return HY + EYE * F / d end                 -- where the floor is, d cm away
function sx(X, d) return 500 + X * F / d end
PIANO_D = 112
PL, PR = sx(-76, PIANO_D), sx(68, PIANO_D)                      -- the piano's two ends; it was moved a little to the left
FY = floor_y(PIANO_D)                                           -- the line where its front meets the floor
GAP = FY - 5 * F / PIANO_D                                      -- its underside: it stands on wheels
print(PL, PR, FY, GAP)

wood_lit  = pile{{"yellow ochre", 2}, {"raw sienna", 1.2}, {"lead white", 1.5}, {"raw umber", 0.5}, name="wood_lit"}
wood_mid  = pile{{"raw sienna", 2}, {"raw umber", 1.1}, {"lead white", 0.5}, {"Mars brown", 0.4}, name="wood_mid"}
wood_dark = pile{{"raw umber", 2}, {"bone black", 0.7}, {"Mars brown", 0.7}, name="wood_dark"}
walnut = pile{{"Mars brown", 1.5}, {"bone black", 1.1}, {"raw sienna", 0.4}, name="walnut"}
ebony  = pile{{"bone black", 2}, {"Mars brown", 0.9}, {"permanent alizarin", 0.3}, name="ebony"}
wall   = pile{{"lead white", 3}, {"yellow ochre", 0.6}, {"raw umber", 0.55}, {"cobalt blue", 0.15}, name="wall"}
wall_d = pile{{"lead white", 2}, {"raw umber", 1}, {"cobalt blue", 0.3}, {"yellow ochre", 0.3}, name="wall_d"}

-- the wall behind, lighter to the left where the light is
work(rect(0, 0, W, FY - 24), {hand="broad", angle=1.45, angle_jitter=0.2, coverage=2.2, fill=true, length={80, 200},
     piles={{wall, function(x, y) return clamp(1.1 - x / 900, 0.15, 1) end}, {wall_d, function(x, y) return clamp(x / 800, 0.1, 1) end}}})
-- the floor: strokes run the way the boards run, away from me. Lit beyond the bench, dark under it and near.
work(rect(0, FY - 26, W, H - FY + 26), {hand="broad", angle=function(x, y) return math.atan(y - HY + 30, x - 500) end, angle_jitter=0.06,
     coverage=2.4, fill=true, length={60, 220},
     piles={{wood_lit,  function(x, y) return clamp(1 - (y - FY) / 110, 0, 1) * clamp(1.25 - x / 1000, 0.3, 1) end},
            {wood_mid,  function(x, y) return clamp(1 - math.abs(y - 560) / 130, 0.1, 1) end},
            {wood_dark, function(x, y) return clamp((y - 560) / 150, 0, 1) + 0.25 * clamp((x - 600) / 400, 0, 1) end}}})
-- the piano: one dark mass across the far side, from its underside up out of the picture
work(rect(PL, 0, PR - PL, GAP), {hand="broad", angle=1.52, angle_jitter=0.08, coverage=2.5, fill=true, length={90, 240}, edge="firm",
     piles={{walnut, function(x, y) return clamp(0.9 - (x - PL) / 900, 0.25, 1) end}, {ebony, function(x, y) return clamp((x - PL) / 700, 0.15, 1) + clamp((150 - y) / 150, 0, 1) end}}})
-- under it, the dark it stands over
work(rect(PL + 4, GAP - 2, PR - PL - 8, FY - GAP + 3), {hand="body", pile=ebony, angle=0, angle_jitter=0.1, coverage=2.4, fill=true, length={30, 80}, edge="soft"})
