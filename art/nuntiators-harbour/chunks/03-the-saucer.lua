-- THE SAUCER. Deep blue, glazed. Its light comes from beyond it and above: the inner slope is lit all round, most on
-- the far side which is nearer the lamp; the lip is a light line; the outer wall on my side is in shadow and so is the
-- strip of desk under it. Its well is water, and water in a dark room is a dark mirror: laid in here as near black,
-- bluer toward the far side where the lit bottom shows through.
local days = 0
while (drying(500, 880) ~= "dry" or drying(500, 1000) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={WALL, WALL_W, DK_L, DK_H, GLOW_M, GRAIN, HOT}}
SB_K = pile{{"Prussian blue", 0.5}, {"cobalt blue", 1}, {"bone black", 1.6}, {"lead white", 0.2}, name="blue in shadow"}
SB_D = pile{{"cobalt blue", 1.5}, {"Prussian blue", 0.2}, {"bone black", 1.0}, {"lead white", 0.3}, {"raw umber", 0.4}, name="blue dark"}
SB_M = pile{{"cobalt blue", 2}, {"lead white", 1.2}, {"bone black", 0.5}, {"raw umber", 0.6}, name="blue middle"}
SB_L = pile{{"cobalt blue", 1.2}, {"lead white", 2.6}, {"raw umber", 0.5}, {"bone black", 0.12}, name="blue lit"}
SB_H = pile{{"lead white", 8}, {"cobalt blue", 0.5}, {"Naples yellow", 0.3}, name="blue highlight"}                           -- 132,163,182
WATER_K = pile{{"bone black", 3}, {"Prussian blue", 0.8}, {"raw umber", 0.5}, name="water"}                                   -- 8,10,12
SHADE = pile{{"bone black", 2.8}, {"raw umber", 2}, {"burnt sienna", 0.5}, name="shadow on wood"}
LIPM, WATERM, FOOTM = poly(ring(R_LIP, H_LIP)), poly(ring(R_W, H_W)), poly(ring(R_FOOT, 0))
SAUCERM = LIPM + FOOTM + poly({P3(-R_LIP, H_LIP, SZ), P3(R_LIP, H_LIP, SZ), P3(R_FOOT, 0, SZ), P3(-R_FOOT, 0, SZ)})
LIGHT = {0.012, 0.15, 0.665}                              -- about where the tube's light comes from
-- its shadow on the desk, thrown toward me
local sh = {}
for i = 0, 63 do
  local a = 2 * math.pi * i / 64; local px, pz = R_LIP * math.cos(a), SZ + R_LIP * math.sin(a)
  local k = H_LIP / (LIGHT[2] - H_LIP)
  sh[#sh + 1] = P3(px + (px - LIGHT[1]) * k * 0.6, 0, pz + (pz - LIGHT[3]) * k * 0.6)
end
local shadow = (poly(sh) + FOOTM:grow(3)) - SAUCERM
work(shadow, {hand="body", tool="filbert 8", pile=SHADE, coverage=2.2, clip=true, angle=0, length={30, 80}, fill=true})
blend(shadow:grow(6) - SAUCERM, {angle=0})
-- the outer wall, on my side
local outer = SAUCERM - LIPM
work(outer, {hand="body", tool="filbert 8", pile=SB_K, coverage=3, clip=true, angle=0, length={30, 90}, fill=true})
-- the inner slope
local slope = LIPM - WATERM
local function far(x, y) local wx, wz = plane_xz(x, y, 0.015); return clamp((wz - SZ) / R_LIP * 0.5 + 0.5, 0, 1) end      -- 0 nearest me, 1 farthest
local function rightness(x, y) local wx = plane_xz(x, y, 0.015); return clamp(wx / R_LIP * 0.5 + 0.5, 0, 1) end
work(slope, {hand="body", tool="filbert 7", pile=SB_M,
             piles={{SB_L, function(x, y) return clamp(far(x, y) * 2 - 1.15, 0, 1) * (0.25 + 0.75 * rightness(x, y)) end},
                    {SB_M, function(x, y) return clamp(1 - math.abs(far(x, y) - 0.6) / 0.45, 0.05, 1) end},
                    {SB_D, function(x, y) return clamp(1.1 - far(x, y) * 1.9, 0, 1) end}},
             coverage=3, clip=true, angle=function(x, y) local wx, wz = plane_xz(x, y, 0.015); return math.atan(wx, -(wz - SZ) * 0.5) end,
             length={25, 70}, mix_jitter=0.03, fill=true})
blend(slope, {angle=0})
-- the water, laid in
work(WATERM, {hand="body", tool="filbert 9", pile=WATER_K,
              piles={{WATER_K, function(x, y) return 1.2 - far(x, y) end}, {SB_K, function(x, y) return 0.3 + 0.5 * far(x, y) end}, {SB_D, function(x, y) return clamp(far(x, y) * 2 - 1.1, 0, 1) * 0.8 end}},
              coverage=3, clip=true, angle=0, length={40, 110}, mix_jitter=0.03, fill=true})
blend(WATERM, {angle=0})
