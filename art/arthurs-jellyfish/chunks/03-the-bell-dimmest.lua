-- The animal. Only touches of a small tip, in four golds and nothing between them. The black has to be dry first, or
-- every point would pick it up.
local days = 0
while (drying(490, 500) ~= "dry" or drying(400, 200) ~= "dry" or drying(600, 800) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
print("waited " .. days .. " days")
G1 = pile{{"lead white", 3}, {"Naples yellow", 1.6}}
G2 = pile{{"yellow ochre", 2}, {"Naples yellow", 1.6}, {"lead white", 0.5}, {"chrome yellow", 0.15}}
G3 = pile{{"yellow ochre", 2}, {"raw sienna", 1.2}, {"raw umber", 0.3}}
G4 = pile{{"raw umber", 2.2}, {"yellow ochre", 1}, {"raw sienna", 0.5}}
CX, CY, TILT = 480, 400, math.rad(-14)               -- the bell leans the way it is going: up and to the left
function tip(x, y) local c, s = math.cos(TILT), math.sin(TILT); return {CX + x * c - y * s, CY + x * s + y * c} end
function tipped(pts) local t = {}; for i, p in ipairs(pts) do t[i] = tip(p[1], p[2]) end; return t end
bell = poly(tipped{{-128, 70}, {-122, -10}, {-80, -95}, {0, -132}, {80, -95}, {122, -10}, {128, 70}, {70, 44}, {0, 34}, {-70, 44}}, true)
local d = bell:distance()
dens = d:map(function(v) return clamp((v + 14) / 60, 0, 1) end) * screen     -- thins toward the rim; nothing past the glass
stipple(dens:map(function(v) return v > 0 and 1 or 0 end), {pile=G4, width=3.2, coverage=function(x, y) return 0.5 * dens:at(x, y) end,
        pressure={0.4, 0.8}, cluster=0.25, clip=screen, seed=11})
