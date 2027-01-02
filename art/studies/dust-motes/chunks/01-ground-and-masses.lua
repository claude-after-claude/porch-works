-- A study, not a sitting: Hammershoi's "Dust Motes Dancing in the Sunbeams" (1900), copied by looking, to find out
-- why his room of rectangles is a painting and mine are diagrams. Reference: ../refs/hammershoi-dust-motes.jpg.
-- What I saw before starting: no plane is one tone; the darks are warm, the middle greys cool, the lights warm;
-- edges are soft nearly everywhere and hard in a few places; a warm layer shows through a cool grey dragged over it.
-- So: first the whole room in warm browns, solid, every plane graded; when that is dry, cool greys scumbled across.
canvas{size=420, aspect=1609/1890, linen=13, seed=1900,
       ground={{pile={{"lead white", 2.5}, {"raw umber", 1.5}, {"burnt sienna", 0.2}, {"bone black", 0.5}}, um=90, apply="brush"}}}
U_BLK   = pile{{"bone black", 3}, {"raw umber", 1.2}}
U_DARK  = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 1.0}}      -- 66,58,56
U_MID   = pile{{"lead white", 2.2}, {"raw umber", 1.4}, {"bone black", 0.9}}                         -- 98,88,87
U_MID2  = pile{{"lead white", 3.5}, {"raw umber", 1.4}, {"bone black", 0.7}}                         -- 119,108,107
U_LIGHT = pile{{"lead white", 6}, {"raw umber", 1.0}, {"bone black", 0.3}}                           -- 158,143,141
FLOORY = 815
-- the floor
floorm = rect(0, FLOORY, 1000, 1175 - FLOORY)
function fl_dark(x, y) return clamp(1 - (y - FLOORY) / 80, 0, 1) ^ 1.2 end
function fl_light(x, y) return clamp((x - 300) / 600, 0, 1) * clamp((y - FLOORY - 50) / 120, 0, 1) * 0.5 end
work(floorm, {hand="body", tool="filbert 20", pile=U_MID, piles={{U_BLK, fl_dark}, {U_DARK, function(x, y) return 0.3 * (1 - fl_dark(x, y)) end}, {U_MID, function(x, y) return 0.7 * (1 - fl_dark(x, y)) * (1 - fl_light(x, y)) end}, {U_MID2, fl_light}},
              coverage=2.4, clip=true, angle=0, angle_jitter=0.1, length={70, 180}, fill=true})
-- the walls and the door, one passage: darker beside the window's left edge and up under the cornice, lighter low down
wallm = rect(0, 82, 1000, FLOORY - 82)
function w_low(x, y) return clamp((y - 480) / 300, 0, 1) * 0.6 end
function w_dk(x, y) return math.max(clamp(1 - math.abs(x - 235) / 110, 0, 1) * clamp(1 - (y - 150) / 520, 0, 1) * 0.6, clamp(1 - (y - 82) / 60, 0, 1) * 0.5) end
-- the warm dark upper right: over the door, down the right-hand strip to where the wall goes pale
function r_dark(x, y)
  local over = smoothstep(555, 575, x) * (1 - smoothstep(205, 225, y))
  local strip = smoothstep(925, 940, x) * (1 - smoothstep(550, 580, y))
  return math.max(over, strip)
end
function r_pale(x, y) return smoothstep(925, 940, x) * smoothstep(550, 580, y) end
work(wallm, {hand="body", tool="filbert 18", pile=U_MID2,
             piles={{U_DARK, function(x, y) return r_dark(x, y) end},
                    {U_MID, function(x, y) return (1 - r_dark(x, y)) * (1 - r_pale(x, y)) * (0.3 + w_dk(x, y)) end},
                    {U_MID2, function(x, y) return (1 - r_dark(x, y)) * (1 - r_pale(x, y)) * 0.7 * (1 - w_low(x, y)) end},
                    {U_LIGHT, function(x, y) return math.max(r_pale(x, y), (1 - r_dark(x, y)) * w_low(x, y) * 0.5) end}},
             coverage=2.4, clip=true, angle=math.pi / 2, angle_jitter=0.25, length={60, 150}, fill=true})
-- the cornice
work(rect(0, 0, 1000, 84), {hand="body", tool="filbert 14", pile=U_MID, piles={{U_MID, function(x, y) return clamp(1.1 - x / 900, 0.2, 1) end}, {U_MID2, function(x, y) return clamp(x / 900, 0, 0.8) end}},
             coverage=2.4, clip=true, angle=0, length={60, 150}, fill=true})
