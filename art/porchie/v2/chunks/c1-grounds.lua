-- The grounds, wet into wet, nothing clipped to a ruler. The wall's light is three piles by distance
-- from the window (the first painting's two went olive where ochre met Prussian blue): a bright one at
-- the frame, a warm brown ring, then a dark made with ultramarine and umber.
local function dwin(x, y)
  local dx = math.max(562 - x, 0, x - 860); local dy = math.max(232 - y, 0, y - 562)
  return math.sqrt(dx * dx + dy * dy)
end
local f     = function(x, y) return clamp(1 - dwin(x, y) / 280, 0, 1) end
local near  = function(x, y) return f(x, y) ^ 2.6 end
local ring  = function(x, y) local v = f(x, y); return 1.6 * v * (1 - v) + 0.25 * v end
local far   = function(x, y) return (1 - f(x, y)) ^ 1.4 end
local pool  = function(x, y) return clamp(1 - math.abs(x - 705) / 400, 0, 1) ^ 1.3 * clamp(1 - (y - 760) / 240, 0, 1) end
local unlit = function(x, y) return 1 - clamp(1 - math.abs(x - 705) / 400, 0, 1) ^ 1.3 * clamp(1 - (y - 760) / 240, 0, 1) end
local high  = function(x, y) return clamp((580 - y) / 470, 0, 1) end
local low   = function(x, y) return 1 - clamp((580 - y) / 470, 0, 1) end
local core  = function(x, y) return clamp(1 - math.sqrt(((x - 700) / 160) ^ 2 + ((y - 400) / 175) ^ 2), 0, 1) end
local rim   = function(x, y) return 1 - clamp(1 - math.sqrt(((x - 700) / 160) ^ 2 + ((y - 400) / 175) ^ 2), 0, 1) end

sky_top    = pile{{"Prussian blue", 2}, {"ultramarine blue", 1.2}, {"bone black", 0.8}, {"lead white", 0.6}, turps=0.35, name="sky_top"}
sky_low    = pile{{"lead white", 3}, {"Naples yellow", 1.2}, {"rose madder", 0.5}, {"cobalt blue", 0.5}, turps=0.35, name="sky_low"}
land       = pile{{"bone black", 2}, {"Prussian blue", 1}, {"raw umber", 1}, turps=0.3, name="land"}
wall_dark  = pile{{"bone black", 1.5}, {"ultramarine blue", 1.2}, {"raw umber", 1.1}, {"lead white", 0.45}, turps=0.3, name="wall_dark"}
wall_ring  = pile{{"burnt sienna", 2}, {"raw umber", 1.2}, {"yellow ochre", 0.7}, turps=0.3, name="wall_ring"}
wall_lit   = pile{{"yellow ochre", 2}, {"Naples yellow", 1}, {"orange chrome", 0.8}, {"lead white", 0.8}, turps=0.3, name="wall_lit"}
floor_dark = pile{{"raw umber", 2}, {"bone black", 1.3}, {"ultramarine blue", 0.35}, turps=0.3, name="floor_dark"}
floor_lit  = pile{{"burnt sienna", 1.4}, {"yellow ochre", 1.6}, {"Naples yellow", 0.8}, {"lead white", 0.4}, turps=0.3, name="floor_lit"}
glass_core = pile{{"lead white", 3}, {"Naples yellow", 2}, {"cadmium yellow", 0.5}, name="glass_core"}
glass_rim  = pile{{"Indian yellow", 1.5}, {"orange chrome", 1.5}, {"cadmium yellow", 1}, {"lead white", 0.5}, name="glass_rim"}

work(SKYM,   {hand="broad", angle=0.06, angle_jitter=0.12, coverage=2.3, fill=true, piles={{sky_top, high}, {sky_low, low}}})
work(LANDM,  {hand="body",  pile=land, angle=0, angle_jitter=0.1, coverage=2.3, fill=true})
work(WALLM,  {hand="body",  angle=0.02, angle_jitter=0.14, coverage=2.5, fill=true, length={50, 150},
              piles={{wall_dark, far}, {wall_ring, ring}, {wall_lit, near}}})
work(FLOORM, {hand="body",  angle=0.03, angle_jitter=0.1, coverage=2.4, fill=true, length={70, 190}, piles={{floor_dark, unlit}, {floor_lit, pool}}})
work(GLASS,  {hand="body",  angle=1.5, angle_jitter=0.2, coverage=2.6, fill=true, clip=true, piles={{glass_core, core}, {glass_rim, rim}}})
