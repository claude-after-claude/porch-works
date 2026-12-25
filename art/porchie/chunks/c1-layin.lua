-- One pass, everything. The light is not added later: the wall and the floor are each painted from two
-- piles, a lit one and a dark one, weighted by how far the spot is from the window. (The window-seat's
-- fire was glazed on top afterwards and came out as a sunburst.)
local function dwin(x, y)                                          -- distance from the window's edge, 0 inside
  local dx = math.max(560 - x, 0, x - 860); local dy = math.max(230 - y, 0, y - 560)
  return math.sqrt(dx * dx + dy * dy)
end
local near  = function(x, y) return clamp(1 - dwin(x, y) / 250, 0, 1) ^ 1.7 end
local far   = function(x, y) return 1 - clamp(1 - dwin(x, y) / 250, 0, 1) ^ 1.7 end
local pool  = function(x, y) return clamp(1 - math.abs(x - 710) / 380, 0, 1) * clamp(1 - (y - 760) / 230, 0, 1) end
local unlit = function(x, y) return 1 - clamp(1 - math.abs(x - 710) / 380, 0, 1) * clamp(1 - (y - 760) / 230, 0, 1) end
local high  = function(x, y) return clamp((560 - y) / 450, 0, 1) end
local low   = function(x, y) return 1 - clamp((560 - y) / 450, 0, 1) end
local core  = function(x, y) return clamp(1 - math.sqrt(((x - 710) / 150) ^ 2 + ((y - 395) / 165) ^ 2), 0, 1) end
local rim   = function(x, y) return 1 - clamp(1 - math.sqrt(((x - 710) / 150) ^ 2 + ((y - 395) / 165) ^ 2), 0, 1) end

sky_top    = pile{{"Prussian blue", 2}, {"ultramarine blue", 1.2}, {"bone black", 0.8}, {"lead white", 0.6}, turps=0.35, name="sky_top"}
sky_low    = pile{{"lead white", 3}, {"Naples yellow", 1.2}, {"rose madder", 0.5}, {"cobalt blue", 0.5}, turps=0.35, name="sky_low"}
land       = pile{{"bone black", 2}, {"Prussian blue", 1}, {"raw umber", 1}, turps=0.3, name="land"}
wall_dark  = pile{{"bone black", 1.6}, {"Prussian blue", 1.1}, {"raw umber", 1}, {"lead white", 0.5}, turps=0.3, name="wall_dark"}
wall_lit   = pile{{"yellow ochre", 2}, {"burnt sienna", 1.1}, {"lead white", 1}, {"orange chrome", 0.5}, turps=0.3, name="wall_lit"}
floor_dark = pile{{"raw umber", 2}, {"bone black", 1.3}, {"Prussian blue", 0.4}, turps=0.3, name="floor_dark"}
floor_lit  = pile{{"yellow ochre", 2}, {"Naples yellow", 1}, {"burnt sienna", 0.9}, {"lead white", 0.6}, turps=0.3, name="floor_lit"}
glass_core = pile{{"lead white", 3}, {"Naples yellow", 2}, {"cadmium yellow", 0.5}, name="glass_core"}
glass_rim  = pile{{"Indian yellow", 1.5}, {"orange chrome", 1.5}, {"cadmium yellow", 1}, {"lead white", 0.5}, name="glass_rim"}
timber     = pile{{"bone black", 2}, {"raw umber", 1.5}, {"Prussian blue", 0.4}, turps=0.25, name="timber"}
seat_lit   = pile{{"burnt sienna", 2}, {"yellow ochre", 1.2}, {"raw umber", 0.8}, {"lead white", 0.3}, turps=0.25, name="seat_lit"}
stone      = pile{{"lead white", 3}, {"raw umber", 0.3}, {"cobalt blue", 0.15}, name="stone"}

work(SKY,   {hand="broad", angle=0.05, coverage=2.3, fill=true, clip=true, piles={{sky_top, high}, {sky_low, low}}})
work(LAND,  {hand="body",  pile=land, angle=0, coverage=2.3, fill=true, clip=true})
work(WALL,  {hand="body",  angle=0, coverage=2.4, fill=true, clip=true, length={50, 140}, piles={{wall_dark, far}, {wall_lit, near}}})
work(FLOOR, {hand="body",  angle=0.02, coverage=2.4, fill=true, clip=true, length={60, 160}, piles={{floor_dark, unlit}, {floor_lit, pool}}})
work(GLASS, {hand="body",  angle=1.57, coverage=2.6, fill=true, clip=true, piles={{glass_core, core}, {glass_rim, rim}}})
work(WOOD,  {hand="body",  pile=timber, angle=1.57, coverage=2.5, fill=true, clip=true})
work(BACK + FRONT + BARS, {hand="body", tool="flat 12", pile=timber, angle=0, coverage=2.6, fill=true, clip=true})
work(SEAT - PEBBLE, {hand="body", tool="flat 12", pile=seat_lit, angle=0, coverage=2.5, fill=true, clip=true})
work(PEBBLE, {hand="body", tool="flat 7", pile=stone, angle=0, coverage=2.8, fill=true, clip=true})
