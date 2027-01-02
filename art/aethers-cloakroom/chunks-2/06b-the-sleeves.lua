-- THE EIGHT SLEEVES: four to each side from under the cape, laid over one another like a hand of cards. On the room
-- side the outermost lies on top and is the shortest; on the wall side the innermost does: so every cuff hangs clear
-- below the one in front of it. A sleeve is a limp tube of cloth: light along the side toward the window, turning
-- dark on the other, narrowing to where it is gathered into its cuff.
-- (With thin dark lines down them they were ribbons drawn in ink: no lines along, only tones.)
local function sleeve(s, n)
  local w = s.w
  local lit = s.side < 0                                -- the room side takes more of the window
  local over = lit and 1 or -1                          -- the side its hidden neighbours are on
  local function at(t, ac)                              -- a point down its length (0 top, 1 where the cuff begins), across it
    local x, y
    if t < 0.5 then local u = t / 0.5; x, y = s.top[1] + (s.mid[1] - s.top[1]) * u, s.top[2] + (s.mid[2] - s.top[2]) * u
    else local u = (t - 0.5) / 0.5; x, y = s.mid[1] + (s.cuff[1] - s.mid[1]) * u, s.mid[2] + (s.cuff[2] - s.mid[2]) * u end
    return x + (ac or 0) * w * (1 - 0.16 * t), y
  end
  local function run(ac, p0, p1, t0, t1)
    local pts = {}
    for j = 0, 5 do local t = (t0 or 0) + ((t1 or 1) - (t0 or 0)) * j / 5; local x, y = at(t, ac); pts[#pts + 1] = {x, y, p0 + (p1 - p0) * j / 5} end
    return pts
  end
  -- the shadow it throws on the ones behind it
  local shd = brush{kind="filbert", width=w * 0.3, lay=2.0}
  shd:reload(STORM_S, 0.9); shd:gesture(run(over * 0.56, 0.55, 0.45, 0.05, 1.1), {wobble=0.6})
  dry_all({{s.mid[1] + over * w * 0.5, s.mid[2]}})
  -- the cloth, twice, narrowing to the cuff
  local body = brush{kind="filbert", width=w * 1.06, lay=2.4, stiffness=0.7}
  for pass = 1, 2 do
    body:reload(STORM, 0.95); body:gesture(run(0, 0.86, 0.56, 0, 1.04), {wobble=0.7})
    dry_all({{s.mid[1], s.mid[2]}})
  end
  -- the half-tone and the light on the side toward the window (my left); the cloth's own tone is its turned-away side
  local half = brush{kind="filbert", width=w * 0.42, lay=2.0}
  half:reload(STORM_M, 0.9); half:gesture(run(-0.2, 0.62, 0.48, 0.04, 0.98), {wobble=0.6})
  if lit then
    local hi = brush{kind="filbert", width=w * 0.18, lay=2.0}
    hi:reload(STORM_L, 0.9); hi:gesture(run(-0.36, 0.5, 0.35, 0.06, 0.6), {wobble=0.6})
  end
  -- (Creases drawn across it were commas. Its slackness is in the bend of it.)
  dry_all({{s.cuff[1], s.cuff[2] - 4}})
  -- THE CUFF: a stiff band a little wider than the cloth gathered into it, one step lighter, square-ended
  local dx, dy = s.tip[1] - s.cuff[1], s.tip[2] - s.cuff[2]; local L = math.sqrt(dx * dx + dy * dy); dx, dy = dx / L, dy / L
  local nx, ny = -dy, dx
  local function Q(al, ac) return {s.cuff[1] + dx * al + nx * w * ac, s.cuff[2] + dy * al + ny * w * ac} end       -- along it, across it
  local cm = poly({Q(-1, -0.55), Q(-1, 0.55), Q(L, 0.58), Q(L, -0.58)})
  for pass = 1, 2 do
    work(cm, {hand="body", tool={kind="flat", width=math.max(3, w * 0.5), lay=2.4}, pile=STORM_L, piles={{STORM_L, lit and 0.75 or 0.4}, {STORM_M, lit and 0.25 or 0.6}},
              coverage=2.8, clip=true, angle=math.atan(dy, dx), angle_jitter=0.05, length={6, 16}, mix_jitter=0.04, fill=true})
    dry_all({{(s.cuff[1] + s.tip[1]) / 2, (s.cuff[2] + s.tip[2]) / 2}})
  end
  -- its turned-away side; its lit edge; the seam where the cloth is gathered into it; its mouth
  local sd = brush{kind="flat", width=w * 0.26, lay=2.0}
  sd:reload(STORM, 0.9); sd:stroke({Q(1, 0.42), Q(L - 1, 0.44)}, {pressure=0.6})
  local ln = brush{kind="rigger", width=2.0, point=0.6}
  ln:reload(CUFF, 0.85); ln:stroke({Q(1, -0.5), Q(L - 1, -0.52)}, {pressure=0.45})
  ln:reload(STORM_S, 0.9); ln:stroke({Q(-0.5, -0.56), Q(-0.5, 0.56)}, {pressure=0.5})
  ln:reload(STORM_D, 0.9); ln:stroke({Q(L, -0.5), Q(L, 0.5)}, {pressure=0.45})
  -- the clasp that holds it shut, on the side away from the body, and the short slit it closes
  local k = 0.24 * s.side
  local c0 = Q(L * 0.45, k)
  ln:reload(STORM_S, 0.8); ln:stroke({Q(L * 0.55, k), Q(L, k)}, {pressure=0.35})
  local dot = brush{kind="round", width=3.2, lay=2.6}
  dot:reload(BRASS_D, 0.9); dot:touch(c0[1], c0[2], {pressure=0.8})
  local gl = brush{kind="round", width=2.1, lay=3}
  gl:reload(GLINT, 1); gl:touch(c0[1] - 0.5, c0[2] - 0.6, {pressure=0.75})
  dry_all({c0})
end
for n, s in ipairs(SLEEVES) do sleeve(s, n) end
