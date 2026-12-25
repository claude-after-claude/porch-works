-- Three masses, wet into wet: the dark (ceiling, wall, floor), the cool (dusk through the openings),
-- the warm (glass, and its light on wall and floor). Every stroke of the dark runs toward the
-- vanishing point, so the brushwork itself recedes.
GLOW = GLASS:grow(34):blur(120)
local toVP  = function(x, y) return math.atan(y - VPY, x - VPX) end
local g     = function(x, y) return clamp(GLOW:at(x, y) * 1.25, 0, 1) end
local near  = function(x, y) return g(x, y) ^ 2.2 end
local ring  = function(x, y) local v = g(x, y); return 1.5 * v * (1 - v) + 0.2 * v end
local far   = function(x, y) return (1 - g(x, y)) ^ 1.3 end
local pool  = function(x, y) return clamp(PATCH:at(x, y), 0, 1) end
local unlit = function(x, y) return 1 - clamp(PATCH:at(x, y), 0, 1) end
local high  = function(x, y) return clamp((440 - y) / 400, 0, 1) end
local low   = function(x, y) return 1 - clamp((440 - y) / 400, 0, 1) end
local core  = function(x, y) return clamp(1 - math.sqrt(((x - 585) / 120) ^ 2 + ((y - 365) / 170) ^ 2), 0, 1) end
local rim   = function(x, y) return 1 - clamp(1 - math.sqrt(((x - 585) / 120) ^ 2 + ((y - 365) / 170) ^ 2), 0, 1) end

ceil_dark  = pile{{"bone black", 2.2}, {"raw umber", 1.3}, {"ultramarine blue", 0.8}, turps=0.3, name="ceil_dark"}
ceil_warm  = pile{{"raw umber", 2}, {"burnt sienna", 1}, {"bone black", 0.8}, turps=0.3, name="ceil_warm"}
wall_dark  = pile{{"bone black", 1.5}, {"ultramarine blue", 1.3}, {"raw umber", 1.1}, {"lead white", 0.4}, turps=0.3, name="wall_dark"}
wall_ring  = pile{{"burnt sienna", 2}, {"raw umber", 1.2}, {"yellow ochre", 0.7}, turps=0.3, name="wall_ring"}
wall_lit   = pile{{"yellow ochre", 2}, {"Naples yellow", 1}, {"orange chrome", 0.8}, {"lead white", 0.8}, turps=0.3, name="wall_lit"}
floor_dark = pile{{"raw umber", 2}, {"bone black", 1.5}, {"ultramarine blue", 0.5}, turps=0.3, name="floor_dark"}
floor_lit  = pile{{"yellow ochre", 2}, {"burnt sienna", 1.1}, {"Naples yellow", 1}, {"lead white", 0.5}, turps=0.3, name="floor_lit"}
sky_top    = pile{{"Prussian blue", 2}, {"ultramarine blue", 1.2}, {"bone black", 0.8}, {"lead white", 0.6}, turps=0.35, name="sky_top"}
sky_low    = pile{{"lead white", 3}, {"Naples yellow", 1.3}, {"rose madder", 0.6}, {"cobalt blue", 0.4}, turps=0.35, name="sky_low"}
land       = pile{{"bone black", 2}, {"Prussian blue", 1.1}, {"raw umber", 0.8}, {"lead white", 0.2}, turps=0.3, name="land"}
glass_core = pile{{"lead white", 3}, {"Naples yellow", 2}, {"cadmium yellow", 0.5}, name="glass_core"}
glass_rim  = pile{{"Indian yellow", 1.5}, {"orange chrome", 1.5}, {"cadmium yellow", 1}, {"lead white", 0.5}, name="glass_rim"}

work(CEIL,  {hand="body", angle=toVP, angle_jitter=0.08, coverage=2.4, fill=true, clip=true, length={60, 200}, piles={{ceil_dark, far}, {ceil_warm, ring}}})
work(WALL - GLASS, {hand="body", angle=toVP, angle_jitter=0.1, coverage=2.5, fill=true, clip=true, length={50, 170},
     piles={{wall_dark, far}, {wall_ring, ring}, {wall_lit, near}}})
work(FLOOR, {hand="body", angle=toVP, angle_jitter=0.06, coverage=2.5, fill=true, clip=true, length={80, 260}, piles={{floor_dark, unlit}, {floor_lit, pool}}})
work(SKYM,  {hand="body", angle=0.04, angle_jitter=0.15, coverage=2.5, fill=true, clip=true, piles={{sky_top, high}, {sky_low, low}}})
work(LANDM, {hand="body", pile=land, angle=0, angle_jitter=0.12, coverage=2.5, fill=true, clip=true})
work(GLASS, {hand="body", angle=1.45, angle_jitter=0.2, coverage=2.6, fill=true, clip=true, piles={{glass_core, core}, {glass_rim, rim}}})
