-- THE LAMP. A tube of milk glass with the bulb inside it, on an arm that comes down from above: it stands just beyond
-- the saucer and leans toward me over it, mouth down. From where I sit only its outside shows, glowing, brightest low
-- down where the bulb is. It is the lightest mass in the picture, and it is why there is any other tone at all.
local days = 0
while (drying(540, 300) ~= "dry" or drying(540, 620) ~= "dry" or drying(300, 100) ~= "dry" or drying(520, 420) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
do
  local ax, ay, az = AXIS[1], AXIS[2], AXIS[3]
  local n = math.sqrt(ay * ay + ax * ax); E1 = {ay / n, -ax / n, 0}                 -- across the axis, level
  E2 = {ay * E1[3] - az * E1[2], az * E1[1] - ax * E1[3], ax * E1[2] - ay * E1[1]}  -- across the axis, the other way
end
function TUBE(s, a, r, mirror)                           -- a point of the tube: s up the axis from the mouth, a round it
  local c, sn = math.cos(a or 0) * (r or 0), math.sin(a or 0) * (r or 0)
  local x = MOUTH[1] + AXIS[1] * s + E1[1] * c + E2[1] * sn
  local y = MOUTH[2] + AXIS[2] * s + E1[2] * c + E2[2] * sn
  local z = MOUTH[3] + AXIS[3] * s + E1[3] * c + E2[3] * sn
  if mirror then y = 2 * H_W - y end                     -- as the water has it
  return P3(x, y, z), select(3, PR(x, y, z))
end
function tube_ring(s, r, mirror) local o = {}; for i = 0, 35 do o[#o + 1] = (TUBE(s, 2 * math.pi * i / 36, r, mirror)) end; return o end
function tube_side(s0, s1, r, mirror)                    -- the tube's outline between two places on its axis: a mask
  local c0, z0 = TUBE(s0, 0, 0, mirror); local c1, z1 = TUBE(s1, 0, 0, mirror)
  local dx, dy = c1[1] - c0[1], c1[2] - c0[2]; local n = math.sqrt(dx * dx + dy * dy); local nx, ny = -dy / n, dx / n
  local w0, w1 = F * r / z0, F * r / z1
  return poly({{c0[1] + nx * w0, c0[2] + ny * w0}, {c1[1] + nx * w1, c1[2] + ny * w1}, {c1[1] - nx * w1, c1[2] - ny * w1}, {c0[1] - nx * w0, c0[2] - ny * w0}})
end
GLOW = pile{{"lead white", 8}, {"Naples yellow", 1.4}, {"yellow ochre", 0.3}, name="glow"}                                      -- 242,208,127
GLOW_M = pile{{"lead white", 5}, {"Naples yellow", 1.2}, {"yellow ochre", 0.9}, {"raw umber", 0.3}, name="glow middle"}        -- 230,190,113
GLOW_D = pile{{"lead white", 2}, {"yellow ochre", 1.2}, {"raw umber", 1}, {"burnt sienna", 0.3}, {"bone black", 0.3}, name="glow dim"}   -- 154,125,101
HOT = pile{{"lead white", 10}, {"Naples yellow", 0.6}, name="glow, where the bulb is"}
METAL = pile{{"bone black", 2.6}, {"raw umber", 1.6}, {"lead white", 0.3}, name="lamp metal"}
local c0 = TUBE(0, 0, 0); local c1 = TUBE(T_LEN, 0, 0)
TUBE_ANGLE = math.atan(c1[2] - c0[2], c1[1] - c0[1])
print(string.format("tube from %.0f,%.0f to %.0f,%.0f", c0[1], c0[2], c1[1], c1[2]))
local glass = tube_side(0, T_LEN * 0.9, T_R) + poly(tube_ring(0, T_R))
local function up(x, y) return clamp(((x - c0[1]) * (c1[1] - c0[1]) + (y - c0[2]) * (c1[2] - c0[2])) / ((c1[1] - c0[1]) ^ 2 + (c1[2] - c0[2]) ^ 2), 0, 1) end   -- 0 at the mouth, 1 at the top
local function off(x, y)                                 -- 0 on the axis, 1 at the outline
  local t = up(x, y); local px, py = lerp(c0[1], c1[1], t), lerp(c0[2], c1[2], t)
  return clamp(math.sqrt((x - px) ^ 2 + (y - py) ^ 2) / 52, 0, 1)
end
work(glass, {hand="body", tool="filbert 12", pile=GLOW,
             piles={{HOT, function(x, y) return 1.3 * clamp(1 - math.abs(up(x, y) - 0.27) / 0.2, 0, 1) * clamp(1 - off(x, y) * 1.5, 0, 1) end},
                    {GLOW, function(x, y) return clamp(1 - math.abs(up(x, y) - 0.3) / 0.45, 0, 1) * (1 - 0.6 * off(x, y) ^ 2) end},
                    {GLOW_M, function(x, y) return 0.35 + 0.8 * off(x, y) ^ 2 + clamp((up(x, y) - 0.5) * 1.5, 0, 1) end},
                    {GLOW_D, function(x, y) return clamp((up(x, y) - 0.72) * 3, 0, 1) + 0.5 * off(x, y) ^ 4 end}},
             coverage=3, clip=true, angle=TUBE_ANGLE, angle_jitter=0.05, length={50, 120}, mix_jitter=0.03, fill=true})
blend(glass, {angle=TUBE_ANGLE})
-- the metal cap the glass hangs from, and the arm going up out of the picture
local cap = tube_side(T_LEN * 0.88, T_LEN * 1.02, T_R * 1.06) + poly(tube_ring(T_LEN * 1.02, T_R * 1.06))
work(cap, {hand="body", tool="filbert 8", pile=METAL, coverage=3, clip=true, angle=TUBE_ANGLE + math.pi / 2, length={20, 60}, fill=true})
local top = TUBE(T_LEN * 1.02, 0, 0)
local away = P3(0.13, 0.46, 0.86)
local ab = brush{kind="flat", width=11, lay=1.4}
local n = 8
for i = 0, n - 1 do
  local a, b = {lerp(top[1], away[1], i / n), lerp(top[2], away[2], i / n)}, {lerp(top[1], away[1], (i + 1) / n), lerp(top[2], away[2], (i + 1) / n)}
  if a[2] > -20 then ab:reload(METAL, 0.9); ab:stroke({a, {b[1], b[2] - 2}}, {pressure=0.75, ramps={0.02, 0.02}}) end
end
-- the mouth's rim: a thin dark ring, the half of it that is toward me
local rim = tube_ring(0, T_R)
local rb = brush{kind="rigger", width=2.4, point=0.4}
local g = {}
for i = 1, #rim do local p = rim[i]; if p[2] > c0[2] - 1 then g[#g + 1] = p end end
table.sort(g, function(a, b) return a[1] < b[1] end)
rb:reload(METAL, 0.9)
local gg = {}; for i, p in ipairs(g) do gg[#gg + 1] = {p[1], p[2], 0.45} end
rb:gesture(gg)
