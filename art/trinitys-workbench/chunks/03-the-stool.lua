-- The stool, in the aisle just outside the overhang: a metal laboratory stool on its side, three black rubber feet
-- and one missing, on the top leg. It lies to the right of the sun, its legs aimed left along the aisle: the sunbeam
-- leans in from the right, so it passes over the boards the stool lies on and catches only the highest thing, the
-- bare end of the top leg. (On the left of the patch nothing above the floor could be lit.)
-- It lies along a line turned 25 degrees from the aisle. P(along, across, up) is a point of it: metres from the seat
-- toward the feet, across the stool away from me, and above the floor.
-- the palette holds sixteen piles: the greenhouse, the gaps and the sun are done with
if GLASS then palette{scrape={GLASS, LEAF_L, LEAF_D, PLINTH, BAR, GAP_A, GAP_U, GAP_S, FRAME_L, SUN}} end
local days = 0
while (drying(700, 400) ~= "dry" or drying(750, 540) ~= "dry" or drying(600, 560) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
print("waited " .. days .. " days")
local ca, sa = math.cos(math.rad(25)), math.sin(math.rad(25))
function P(t, u, h)
  local Xm, d = 0.72 - t * ca - u * sa, 1.47 - t * sa + u * ca
  return {X(Xm, d, h), Y(d, h)}
end
STEEL = pile{{"lead white", 2.4}, {"bone black", 1}, {"cobalt blue", 0.3}, {"raw umber", 0.4}}
STEEL_D = pile{{"bone black", 2.2}, {"lead white", 0.7}, {"cobalt blue", 0.3}, {"raw umber", 0.6}}
STEEL_L = pile{{"lead white", 4}, {"cobalt blue", 0.12}, {"yellow ochre", 0.1}}
RUBBER = pile{{"bone black", 4}, {"raw umber", 0.5}}
tube = brush{kind="round", width=11, point=0.1}
line = brush{kind="rigger", width=2.6, point=0.8}
function leg(u, h0, h1, lit)                         -- from the seat's underside out to a foot
  local a, b = P(0.03, u * 0.5, 0.17 + (h0 - 0.2) * 0.5), P(0.6, u, h1)
  tube:reload(STEEL, 0.9); tube:stroke({a, {(a[1] + b[1]) / 2, (a[2] + b[2]) / 2}, b}, {pressure=0.7, ramps={0.02, 0.02}})
  line:reload(STEEL_D, 0.6); line:stroke({{a[1] + 1, a[2] + 5}, {b[1] + 1, b[2] + 5}}, {pressure=0.5})          -- its underside
  line:reload(STEEL_L, 0.6); line:stroke({{a[1], a[2] - 3}, {b[1], b[2] - 3}}, {pressure=0.35})                 -- the light along its top
  return b
end
function foot(b, bare)
  local d = P(0.66, 0, 0.2); local c = P(0.6, 0, 0.2)
  local ax, ay = d[1] - c[1], d[2] - c[2]                                  -- the way the legs run, on the canvas
  if bare then line:reload(STEEL_L, 0.9); line:touch(b[1] + ax * 0.2, b[2] + ay * 0.2, {pressure=0.9})
  else tube:reload(RUBBER, 0.9); tube:stroke({{b[1] - ax * 0.3, b[2] - ay * 0.3}, {b[1] + ax * 0.5, b[2] + ay * 0.5}}, {pressure=0.85, ramps={0.02, 0.02}}) end
end
-- the two far legs first
local f1 = leg(0.2, 0, 0.0);  foot(f1)
local f2 = leg(0.2, 0.4, 0.4); foot(f2)
-- the seat, seen from underneath: a dark pan with a paler rim
local rim = {}
for i = 0, 15 do local a = i / 16 * 2 * math.pi; rim[#rim + 1] = P(0, 0.16 * math.cos(a), 0.17 + 0.16 * math.sin(a)) end
seat = poly(rim, true)
work(seat, {hand="detail", pile=STEEL_D, coverage=2.6, clip=true, fill=true})
-- its thickness: the edge of the pan, on the side away from the legs
local back = {}
for i = 4, 12 do local a = i / 16 * 2 * math.pi; back[#back + 1] = P(-0.035, 0.16 * math.cos(a), 0.17 + 0.16 * math.sin(a)) end
ringb0 = brush{kind="round", width=7, point=0.2}
for i = 1, #back - 1, 2 do ringb0:reload(STEEL, 0.9); ringb0:stroke({back[i], back[i + 1], back[math.min(i + 2, #back)]}, {pressure=0.7, ramps={0.02, 0.02}}) end
rim[#rim + 1] = rim[1]
line:reload(STEEL, 0.9); line:stroke(rim, {pressure=0.5})
-- the footrest ring
local ring = {}
for i = 0, 16 do local a = i / 16 * 2 * math.pi; ring[#ring + 1] = P(0.36, 0.215 * math.cos(a), 0.19 + 0.215 * math.sin(a)) end
ringb = brush{kind="round", width=6, point=0.2}
for i = 1, #ring - 1, 2 do ringb:reload(STEEL, 0.9); ringb:stroke({ring[i], ring[i + 1], ring[math.min(i + 2, #ring)]}, {pressure=0.7, ramps={0.02, 0.02}}) end
-- the two near legs over everything
local f3 = leg(-0.2, 0, 0.0);  foot(f3)
TIP = leg(-0.2, 0.4, 0.4); foot(TIP, true)             -- the top leg: no rubber foot, bare tube end
SUNLIT = pile{{"lead white", 4}, {"Naples yellow", 1.2}}
line:reload(SUNLIT, 0.9); line:stroke({{TIP[1] + 14, TIP[2] - 1}, {TIP[1] - 3, TIP[2] - 3}}, {pressure=0.8})     -- the sun on the bare end
print(string.format("bare tip at %.0f, %.0f", TIP[1], TIP[2]))
