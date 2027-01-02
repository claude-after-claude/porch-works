-- "The last holds a storm-blue frock coat with EIGHT sleeves, all hanging separately, narrow and limp, brass clasps
-- fastened. The coat is too short for a human and hung at human shoulder height anyway."
-- aether, of the first build: the sleeves "read a little like fringe. I'd give each a recognizably empty cuff."
-- So it is a coat first: a short fitted body with a flared skirt, closed with three clasps, lapels, a stand collar,
-- and a yoke along each shoulder that the sleeves are sewn in under. It hangs by its loop from the ninth hook and has turned on it toward the door.
dry_all({{480, 520}, {520, 600}, {480, 700}, {560, 560}, {440, 600}})
palette{scrape={OAK_M, OAK_L, NEW_L, NEW_M, NEW_D, WET, WET_N, N2}}
STORM   = pile{{"cobalt blue", 1.0}, {"bone black", 1.2}, {"lead white", 2.0}, {"raw umber", 0.15}}          -- 51,67,83
STORM_L = pile{{"cobalt blue", 0.9}, {"bone black", 0.6}, {"lead white", 4.2}, {"raw umber", 0.1}}           -- 76,103,130
STORM_D = pile{{"cobalt blue", 0.7}, {"bone black", 2.2}, {"lead white", 0.6}, {"raw umber", 0.2}}           -- 30,34,39
STORM_M = pile{{"cobalt blue", 0.95}, {"bone black", 0.9}, {"lead white", 3.0}, {"raw umber", 0.12}}          -- about 63,85,106
STORM_S = pile{{"cobalt blue", 0.85}, {"bone black", 1.7}, {"lead white", 1.2}, {"raw umber", 0.18}}          -- about 40,50,60: a turned-away side, a fold
CUFF    = pile{{"cobalt blue", 0.6}, {"bone black", 0.45}, {"lead white", 6}, {"raw umber", 0.12}}           -- 101,124,150
-- its shadow on the wall behind, thrown toward me by the window: soft, close, and not the shape of anyone
CAST2 = pile{{"bone black", 2.5}, {"viridian", 0.8}, {"raw umber", 1}, medium=0.7}
do
  local far = SLEEVES[1]; for _, q in ipairs(SLEEVES) do if q.side > 0 and q.i == 3 then far = q end end
  local x0 = far.top[1] + far.w * 0.2
  local m = poly({{x0, far.top[2] + 4}, {x0 + 13, far.top[2] + 16}, {x0 + 15, far.tip[2] - 24}, {x0 + 2, far.tip[2] + 4}}):soften(5) * RIGHTM
  work(m, {hand="glaze", pile=CAST2, coverage=1.0, angle=UP})
end
-- the body: lit from the window, which is to its left and above
BODYM = poly(BODY_PTS)
local bx0, bx1 = BODY_PTS[5][1], BODY_PTS[9][1]
for pass = 1, 2 do
  work(BODYM, {hand="body", tool={kind="filbert", width=7, lay=2.3}, pile=STORM,
               piles={{STORM_L, function(x, y) return clamp(0.5 - (x - bx0) / (bx1 - bx0) * 1.2, 0, 0.55) end}, {STORM, 0.55},
                      {STORM_D, function(x, y) return clamp((x - bx0) / (bx1 - bx0) * 1.4 - 0.6, 0, 0.9) end}},
               coverage=2.7, clip=true, angle=UP, angle_jitter=0.12, length={10, 30}, mix_jitter=0.05, fill=true})
  dry_all({{CLASPS[2][1] + 14, CLASPS[2][2]}, {CLASPS[2][1] - 14, CLASPS[2][2] + 40}})
end
-- the front edge, from the collar down through the skirt, and its three clasps, fastened
local ln = brush{kind="rigger", width=2.2, point=0.6}
do local pts = {}; for _, p in ipairs(FRONT_LINE_PTS) do pts[#pts + 1] = {p[1], p[2], 0.4} end; ln:reload(STORM_S, 0.9); ln:gesture(pts, {wobble=0.5}) end
-- two folds in the skirt, where it flares
local fd = brush{kind="filbert", width=5, lay=1.6}
fd:reload(STORM_S, 0.9); fd:gesture({{CLASPS[3][1] - 16, CLASPS[3][2] + 22, 0.15}, {CLASPS[3][1] - 26, CLASPS[3][2] + 62, 0.3}, {CLASPS[3][1] - 32, CLASPS[3][2] + 92, 0.15}}, {wobble=0.5})
fd:reload(STORM_S, 0.9); fd:gesture({{CLASPS[3][1] + 20, CLASPS[3][2] + 26, 0.15}, {CLASPS[3][1] + 30, CLASPS[3][2] + 66, 0.3}, {CLASPS[3][1] + 36, CLASPS[3][2] + 94, 0.15}}, {wobble=0.5})
dry_all({{CLASPS[2][1] + 14, CLASPS[2][2]}})
local dot = brush{kind="round", width=3.4, lay=2.6}
for i = 1, 3 do
  local c = CLASPS[i]
  ln:reload(BRASS_D, 0.95); ln:stroke({{c[1] - 5, c[2]}, {c[1] + 5, c[2]}}, {pressure=0.6})
  dot:reload(GLINT, 1); dot:touch(c[1] - 1.5, c[2] - 0.4, {pressure=0.75})
end
dry_all({{CLASPS[2][1], CLASPS[2][2]}})
