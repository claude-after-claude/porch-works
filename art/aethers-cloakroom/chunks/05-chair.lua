-- The chair is dark wood against a dark wall, so most of its edges are lost: it is found by the light on its seat and
-- on the top of its back, by its feet on the pale floor, and by the one new leg.
-- "The only other object is a wooden chair with one leg repaired in bright new wood, conspicuously lighter than the
-- other three." Against the far wall, left of the window's foot, turned a little toward the hooks. Its new leg is
-- the front one nearest me.
local days = 0
while (drying(250, 900) ~= "dry" or drying(250, 700) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={N3, FRAME, CURTAIN, WORN_N, WORN_F, RAIL, BRASS_M}}
OAK   = pile{{"bone black", 3}, {"raw umber", 1.8}, {"burnt sienna", 0.4}, {"lead white", 0.1}}             -- nearly the wall's value, warmer
OAK_L = pile{{"raw umber", 1.8}, {"burnt sienna", 0.5}, {"bone black", 1.1}, {"lead white", 1.3}}   -- where the window lies on it: about 90,78,70
OAK_D = pile{{"bone black", 3}, {"raw umber", 1.3}}
NEW   = pile{{"lead white", 6}, {"yellow ochre", 0.6}, {"raw umber", 0.3}, {"Naples yellow", 0.15}}
NEW_D = pile{{"yellow ochre", 1.6}, {"lead white", 1.4}, {"raw umber", 0.5}}
local cxm, czm, turn = 0.02, 2.55, math.rad(-24)
local cc, cs = math.cos(turn), math.sin(turn)
local function C(u, h, v)                              -- u across the seat (-0.2..0.2), h up, v back from its front (0..0.4)
  local x, z = u * cc - (v - 0.2) * cs, u * cs + (v - 0.2) * cc
  return P3(cxm + x, h, czm + z)
end
local s = SC(cxm, czm)
local function stick(p, q, wm, pile_, pr)
  local b = brush{kind="round", width=wm * s, point=0.05, lay=1.5}
  b:reload(pile_, 0.95); b:stroke({p, {(p[1] + q[1]) / 2, (p[2] + q[2]) / 2}, q}, {pressure=pr or 0.8, ramps={0.03, 0.03}})
end
local ln = brush{kind="rigger", width=1.6, point=0.8}
-- back legs, which run up to be the back's uprights (they lean back a little)
stick(C(-0.18, 0, 0.38), C(-0.18, 0.88, 0.43), 0.034, OAK)
stick(C(0.18, 0, 0.38), C(0.18, 0.88, 0.43), 0.034, OAK)
-- the back: top rail and one slat
stick(C(-0.19, 0.86, 0.43), C(0.19, 0.86, 0.43), 0.05, OAK)
stick(C(-0.18, 0.66, 0.415), C(0.18, 0.66, 0.415), 0.034, OAK)
ln:reload(OAK_L, 0.8); ln:stroke({C(-0.19, 0.885, 0.43), C(0.19, 0.885, 0.43)}, {pressure=0.4})
-- stretchers between the legs, low
stick(C(-0.18, 0.16, 0.02), C(-0.18, 0.16, 0.38), 0.022, OAK_D)
stick(C(0.18, 0.16, 0.02), C(0.18, 0.16, 0.38), 0.022, OAK_D)
stick(C(-0.18, 0.2, 0.02), C(0.18, 0.2, 0.02), 0.022, OAK)
-- the seat: its top, lit from the window above and behind it, and its front edge
seatm = poly({C(-0.21, 0.45, -0.01), C(0.21, 0.45, -0.01), C(0.21, 0.45, 0.40), C(-0.21, 0.45, 0.40)})
work(seatm, {hand="detail", tool={kind="filbert", width=7}, pile=OAK_L, coverage=2.6, clip=true, angle=0.1, fill=true})
stick(C(-0.21, 0.435, -0.01), C(0.21, 0.435, -0.01), 0.03, OAK_D)
-- the front legs: the far one old, the near one new and unstained
stick(C(0.18, 0.43, 0.02), C(0.18, 0, 0.02), 0.036, OAK)
NEWLEG = {C(-0.18, 0.43, 0.02), C(-0.18, 0, 0.02)}
stick(NEWLEG[1], NEWLEG[2], 0.036, NEW, 0.85)
ln:reload(NEW_D, 0.7); ln:stroke({{NEWLEG[1][1] + 0.012 * s, NEWLEG[1][2]}, {NEWLEG[2][1] + 0.012 * s, NEWLEG[2][2]}}, {pressure=0.35})
-- the damp floor under it: each foot stands on its own blurred double
WET = pile{{"bone black", 1.5}, {"raw umber", 1.5}, {"lead white", 0.6}, medium=0.7}
WET_N = pile{{"lead white", 4}, {"yellow ochre", 0.5}, {"raw umber", 0.3}, medium=0.7}
local rf = brush{kind="filbert", width=0.04 * s}
for _, f in ipairs{{C(0.18, 0, 0.38), WET, 45}, {C(-0.18, 0, 0.38), WET, 45}, {C(0.18, 0, 0.02), WET, 70}, {C(-0.18, 0, 0.02), WET_N, 80}} do
  rf:reload(f[2], 0.4)
  rf:gesture({{f[1][1], f[1][2] + 2, 0.45}, {f[1][1] + 1, f[1][2] + f[3] * 0.5, 0.3}, {f[1][1], f[1][2] + f[3], 0}})
end
print(string.format("chair: new leg from %.0f,%.0f to %.0f,%.0f; back top at y %.0f", NEWLEG[1][1], NEWLEG[1][2], NEWLEG[2][1], NEWLEG[2][2], C(0, 0.88, 0.43)[2]))
