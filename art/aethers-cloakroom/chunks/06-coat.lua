-- "The last holds a storm-blue frock coat with EIGHT sleeves, all hanging separately, narrow and limp, brass clasps
-- fastened. The coat is too short for a human and hung at human shoulder height anyway. Directly below it, a little
-- puddle has collected, but the coat itself is dry."
-- It hangs by its collar loop from the ninth hook's knob and stands out from the wall. The body is short, closed
-- down the front with four clasps; the sleeves are set in a ring under the yoke, the way the arms of whoever wears
-- it must be, and they are longer than the body, so below the hem they hang clear of one another.
local days = 0
while (drying(540, 520) ~= "dry" or drying(520, 600) ~= "dry" or drying(530, 890) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={OAK_L, OAK_D, NEW, NEW_D, WET, WET_N}}
STORM   = pile{{"cobalt blue", 0.6}, {"bone black", 1.3}, {"lead white", 2.0}, {"raw umber", 0.2}}           -- 58,69,80
STORM_L = pile{{"cobalt blue", 0.5}, {"bone black", 0.7}, {"lead white", 4.0}, {"raw umber", 0.15}}          -- 89,105,123
STORM_D = pile{{"cobalt blue", 0.5}, {"bone black", 2.2}, {"lead white", 0.8}, {"raw umber", 0.3}}           -- 36,40,44
local hk = HOOKS[9]
local kx, ky = hk.knob[1], hk.knob[2]
local u = hk.s / 292                                   -- one canvas unit of my drawing, if the hook were where I planned
local function Q(dx, dy) return {kx + dx * u, ky + dy * u} end          -- canvas units from the knob: right, down
-- its shadow on the wall behind, toward me: soft and short, the coat is close to the wall
local sh = brush{kind="filbert", width=14 * u}
CAST = pile{{"bone black", 2.5}, {"viridian", 0.8}, {"raw umber", 1}, medium=0.5}
sh:reload(CAST, 0.3)
sh:gesture({{Q(26, 40)[1], Q(26, 40)[2], 0.45}, {Q(31, 95)[1], Q(31, 95)[2], 0.4}, {Q(29, 150)[1], Q(29, 150)[2], 0.15}})
-- the four sleeves that hang behind the body, against the wall, first: only their lower halves will show
local sl = brush{kind="round", width=6.2 * u, point=0.1, lay=1.7}
local cuff = brush{kind="round", width=7 * u, lay=2}
local dot = brush{kind="round", width=2.4 * u, lay=2.5}
local function sleeve(x0, y0, x1, y1, sway, tone)
  sl:reload(tone, 0.95)
  local a, b = Q(x0, y0), Q(x1, y1)
  sl:gesture({{a[1], a[2], 0.8}, {a[1] + (b[1] - a[1]) * 0.35 + sway * u, a[2] + (b[2] - a[2]) * 0.4, 0.72}, {a[1] + (b[1] - a[1]) * 0.8 + sway * u * 0.6, a[2] + (b[2] - a[2]) * 0.8, 0.7}, {b[1], b[2], 0.78}})
  cuff:reload(STORM_D, 0.9); cuff:touch(b[1], b[2] - 2 * u, {pressure=0.7, drag={0, 4 * u}})
  dot:reload(GLINT, 1); dot:touch(b[1] - 1.2 * u, b[2] - 1 * u, {pressure=0.7})
end
--        from          to        sway  tone        (x from the knob, y down from the knob)
sleeve(  14, 44,     17, 196,    1.5, STORM_D)
sleeve(   4, 46,      6, 205,   -1.0, STORM_D)
sleeve(  -7, 46,     -6, 199,    1.2, STORM_D)
sleeve( -17, 44,    -18, 208,   -1.0, STORM_D)
-- the body: collar, yoke, a short skirt. Lit from the window, which is to its left and above.
local body = poly({Q(-7, 22), Q(8, 22), Q(24, 36), Q(22, 84), Q(27, 136), Q(-28, 136), Q(-23, 84), Q(-25, 36)}, true)
work(body, {hand="detail", tool={kind="filbert", width=6 * u}, pile=STORM, piles={{STORM_L, function(x, y) return clamp((kx - x) / (26 * u) * 0.55 + 0.1, 0, 0.7) end}, {STORM, 0.6}, {STORM_D, function(x, y) return clamp((x - kx) / (26 * u) * 0.5, 0, 0.6) end}},
            coverage=2.8, clip=true, angle=math.pi / 2, length={8, 20}, fill=true})
-- the loop over the knob, and the standing collar
local ln = brush{kind="rigger", width=1.6 * u, point=0.8}
ln:reload(STORM_D, 0.9); ln:gesture({{Q(-4, 24)[1], Q(-4, 24)[2], 0.4}, {Q(-1, 5)[1], Q(-1, 5)[2], 0.35}, {Q(3, 24)[1], Q(3, 24)[2], 0.4}})
local col = brush{kind="round", width=5 * u, lay=1.6}
col:reload(STORM_D, 0.9); col:gesture({{Q(-9, 25)[1], Q(-9, 25)[2], 0.6}, {Q(0, 29)[1], Q(0, 29)[2], 0.7}, {Q(9, 25)[1], Q(9, 25)[2], 0.6}})
-- the front edge and its four clasps, fastened
ln:reload(STORM_D, 0.8); ln:gesture({{Q(-3, 32)[1], Q(-3, 32)[2], 0.35}, {Q(-4, 85)[1], Q(-4, 85)[2], 0.4}, {Q(-5, 134)[1], Q(-5, 134)[2], 0.35}})
for i = 0, 3 do
  local y = 44 + i * 19
  ln:reload(BRASS_D, 0.9); ln:stroke({Q(-9, y), Q(1, y)}, {pressure=0.5})
  dot:reload(GLINT, 1); dot:touch(Q(-4, y)[1], Q(-4, y)[2], {pressure=0.75})
end
-- the four sleeves in front of the body, over it: two toward the window, lighter; two toward me
sleeve( -27, 40,    -31, 202,   -1.6, STORM_L)
sleeve( -15, 42,    -13, 190,    1.0, STORM)
sleeve(  10, 42,     12, 193,   -1.2, STORM)
sleeve(  25, 40,     30, 200,    1.8, STORM)
-- the puddle, on the tiles straight below: standing water, so it is a mirror, and from here what it mirrors is the
-- foot of the dark wall, not the coat. The grey of the day lies along its far edge.
local px, py, _, ps = PR(XR - 0.13, 0, hk.z - 0.02)
ps = SC(XR - 0.13, hk.z)
PUD   = pile{{"bone black", 2.8}, {"viridian", 0.8}, {"raw umber", 1.0}, {"lead white", 0.2}}
PUD_L = pile{{"lead white", 10}, {"cobalt blue", 0.03}}
local pm = ellipse(px, py + 0.03 * ps, 0.15 * ps, 0.028 * ps):roughen(2.5 * u, 14, 5)
puddlem = pm * floorm
work(puddlem, {hand="detail", tool={kind="filbert", width=5 * u}, pile=PUD, coverage=2.6, clip=true, angle=0, length={8, 22}, fill=true})
ln:reload(PUD_L, 0.9)
ln:gesture({{px - 0.13 * ps, py + 0.022 * ps, 0.1}, {px - 0.05 * ps, py + 0.006 * ps, 0.4}, {px + 0.05 * ps, py + 0.004 * ps, 0.4}, {px + 0.12 * ps, py + 0.014 * ps, 0.1}})
print(string.format("coat hangs from %.0f,%.0f, unit %.2f; puddle at %.0f,%.0f", kx, ky, u, px, py))
