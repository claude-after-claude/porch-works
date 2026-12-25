-- THE STOOL. "dumped flat on its side with its weight actually given up to the floorboards, splayed legs sticking out
-- into the aisle where somebody kicked back too fast and never bothered to right it".
-- A three-legged shop stool (the first build's had four: from an eye 35 cm up, two legs in the air at that height
-- lie one behind the other and read as one). On its side it rests on the rim of its seat and two feet, so the seat
-- end is the higher and the whole thing slopes down toward the feet; the third leg sticks out level, a hand above the
-- other two, and its foot is the one that has lost its rubber. Its legs lie out across the sun, feet toward me and
-- to the left. Most of it stands in the beam: lit from above and behind, dark on the side I see, and it breaks the
-- patch with its shadow, thrown to the left and a little toward me.
local days = 0
while (drying(500, 480) ~= "dry" or drying(400, 520) ~= "dry" or drying(620, 400) ~= "dry" or drying(420, 380) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
ANG = math.rad(62); SEATM, SEATD = 0.28, 1.72
AXm, AXd, Um, Ud = -math.sin(ANG), -math.cos(ANG), math.cos(ANG), -math.sin(ANG)
function Q(t, r, th)                                   -- t along the stool from the seat's top, r out from its axis, th round it (0 = down)
  local s, c = math.sin(math.rad(th)), math.cos(math.rad(th))
  return SEATM + t * AXm + r * s * Um, SEATD + t * AXd + r * s * Ud, (0.162 - 0.068 * t) - r * c
end
function QP(t, r, th) local m, d, h = Q(t, r, th); return P3(m, d, h) end
function QS(t, r, th) local m, d, h = Q(t, r, th); return P3(m - KM * h, d - KD * h, 0) end      -- where that point's shadow falls
function QL(t, r, th) local m, d, h = Q(t, r, th); return lit(m, d, h) end
LEGS = {300, 180, 60}                                  -- far floor leg, the one in the air, near floor leg
function legr(t) return 0.13 + (0.21 - 0.13) * (t - 0.03) / 0.6 end
-- 1. what it throws on the sunlit boards
SUN_SH = pile{{"lead white", 1.6}, {"raw umber", 2}, {"bone black", 1.1}, {"burnt sienna", 0.4}, {"cobalt blue", 0.1}, name="shadow in the sun"}   -- 88,76,75
local function floor_band(m0, d0, m1, d1, w)
  local nx, ny = -(d1 - d0), (m1 - m0); local L = math.sqrt(nx * nx + ny * ny); nx, ny = nx / L * w, ny / L * w
  return poly{P3(m0 + nx, d0 + ny), P3(m1 + nx, d1 + ny), P3(m1 - nx, d1 - ny), P3(m0 - nx, d0 - ny)}
end
local function sh_md(t, r, th) local m, d, h = Q(t, r, th); return m - KM * h, d - KD * h end
local pts = {}
for th = 0, 350, 10 do pts[#pts + 1] = QS(0.015, 0.16, th) end
local shadow = poly(pts)
for _, th in ipairs(LEGS) do
  local N = 8
  for i = 0, N - 1 do
    local t0, t1 = 0.03 + 0.6 * i / N, 0.03 + 0.6 * (i + 1) / N
    local m0, d0 = sh_md(t0, legr(t0), th); local m1, d1 = sh_md(t1, legr(t1), th)
    shadow = shadow + floor_band(m0, d0, m1, d1, 0.016)
  end
end
for th = 0, 350, 10 do
  local m0, d0 = sh_md(0.42, 0.175, th); local m1, d1 = sh_md(0.42, 0.175, th + 10)
  shadow = shadow + floor_band(m0, d0, m1, d1, 0.011)
end
shadow = shadow * sun
work(shadow, {hand="detail", pile=SUN_SH, coverage=2.4, clip=true, angle=0, fill=true})
-- and on the boards the sun does not reach, only the dark it lies on
local cx, cy = X(SEATM, SEATD), Y(SEATD)
work(ellipse(cx + 4, cy + 1, 62, 7):soften(5) - sun, {hand="detail", pile=SUN_SH, coverage=1.6, clip=true, angle=0, fill=true})
-- 2. the seat: its underside toward me, dark; round its upper right the rim, which the sun finds
SEAT_D = pile{{"bone black", 3}, {"raw umber", 1.6}, {"lead white", 0.3}, name="seat, underside"}
RIM_D = pile{{"bone black", 1.8}, {"raw umber", 2}, {"lead white", 0.9}, {"burnt sienna", 0.3}, name="seat's rim in shade"}
RIM_L = pile{{"lead white", 6}, {"yellow ochre", 0.9}, {"raw umber", 0.3}, {"Naples yellow", 0.3}, name="seat's rim in the sun"}                -- 226,191,134
local function ring_pts(t, r) local o = {}; for th = 0, 350, 10 do o[#o + 1] = QP(t, r, th) end; return o end
work(poly(ring_pts(0, 0.16)), {hand="body", tool="filbert 6", pile=RIM_D, coverage=2.5, clip=true, angle=math.pi / 2, length={20, 50}, fill=true})
local rimb = brush{kind="round", width=5, point=0.3}
for th = 96, 196, 10 do
  if QL(0.012, 0.16, th) and QL(0.012, 0.16, th + 10) then
    rimb:reload(RIM_L, 0.9)
    rimb:stroke({QP(0.012, 0.162, th), QP(0.012, 0.162, th + 5), QP(0.012, 0.162, th + 10)}, {pressure=0.35 + 0.35 * clamp((th - 90) / 60, 0, 1), ramps={0.05, 0.05}})
  end
end
work(poly(ring_pts(0.03, 0.158)), {hand="body", tool="filbert 6", pile=SEAT_D, coverage=2.6, clip=true, angle=math.pi / 2, length={20, 50}, fill=true})
-- 3. legs and the foot ring: dark tubes, and along the top of each, where the beam has it, a line of light
STEEL_D = pile{{"bone black", 2.4}, {"lead white", 1}, {"cobalt blue", 0.15}, {"raw umber", 0.7}, name="steel, the side I see"}              -- 45,46,47
STEEL_L = pile{{"lead white", 10}, {"Naples yellow", 0.25}, {"raw umber", 0.08}, name="steel in the sun"}                                  -- 229,218,182
RUBBER = pile{{"bone black", 4}, {"raw umber", 0.6}, name="rubber"}
tube = brush{kind="round", width=11, point=0.15}
thin = brush{kind="round", width=5, point=0.3}
hair = brush{kind="rigger", width=2.2, point=0.8}
local function run(br, pl, f, t0, t1, load, press, dy)   -- a line along f from t0 to t1, in short pieces, each with fresh paint
  local a, b = f(t0), f(t1); local n = math.max(1, math.ceil(math.sqrt((a[1] - b[1]) ^ 2 + (a[2] - b[2]) ^ 2) / 45))
  for i = 0, n - 1 do
    local u0, u1 = t0 + (t1 - t0) * (i - 0.08) / n, t0 + (t1 - t0) * (i + 1.08) / n
    u0, u1 = math.max(u0, t0), math.min(u1, t1)
    local p0, pm, p1 = f(u0), f((u0 + u1) / 2), f(u1)
    br:reload(pl, load)
    br:stroke({{p0[1], p0[2] + (dy or 0)}, {pm[1], pm[2] + (dy or 0)}, {p1[1], p1[2] + (dy or 0)}}, {pressure=press, ramps={0.03, 0.03}})
  end
end
local function lit_runs(f_lit, t0, t1, N, each)          -- call each(a, b) for every stretch between t0 and t1 that is in the beam
  local start
  for i = 0, N do
    local t = t0 + (t1 - t0) * i / N
    if f_lit(t) and i < N then start = start or t
    elseif start then each(start, t); start = nil end
  end
end
local function leg(th, top)
  local f = function(t) return QP(t, legr(t), th) end
  run(tube, STEEL_D, f, 0.03, 0.63, 0.9, 0.7)
  lit_runs(function(t) return QL(t, legr(t), th) end, 0.03, 0.63, 16, function(a, b)
    if top then run(hair, STEEL_L, f, a, b, 0.8, 0.4, -4.5) else run(thin, STEEL_L, f, a, b, 0.8, 0.45, -3) end
  end)
end
local function ring(th0, th1)
  local f = function(th) return QP(0.42, 0.175, th) end
  run(thin, STEEL_D, f, th0, th1, 0.9, 0.6)
  lit_runs(function(th) return QL(0.42, 0.175, th) and math.cos(math.rad(th)) < 0.2 end, th0, th1, 18, function(a, b) run(hair, STEEL_L, f, a, b, 0.8, 0.35, -2) end)
end
leg(300)
ring(180, 360)
leg(180, true)
ring(0, 180)
leg(60)
-- 4. the feet: two rubber ones on the boards, and the bare end of the leg in the air, which is the brightest thing here
for _, th in ipairs{300, 60} do run(tube, RUBBER, function(t) return QP(t, legr(t), th) end, 0.595, 0.64, 1.0, 0.95) end
local f = function(t) return QP(t, legr(t), 180) end
run(thin, STEEL_L, f, 0.585, 0.632, 1.0, 0.8, -1)
do local e = f(0.632); print(string.format("the bare end is at %.0f, %.0f; lit: %s", e[1], e[2], tostring(QL(0.63, 0.21, 180)))) end
