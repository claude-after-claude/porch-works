-- What makes the room real: a skirting board, a socket, and the screen's cable going down to it. The boards give the
-- animal back as broken dashes. (A glaze to warm the pool at the screen's foot laid a pale disc with an edge, like a
-- moon on water; the pool is mixed warmer in the floor itself instead.)
local days = 0
while (drying(490, 960) ~= "dry" or drying(200, 1100) ~= "dry" or drying(735, 850) ~= "dry" or drying(100, 100) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
print("waited " .. days .. " days for the floor")
-- skirting: a low band, a breath lighter than the wall, warmer under the screen where the floor throws light back up
SK = pile{{"bone black", 3}, {"raw umber", 1.4}, {"lead white", 0.32}, {"Prussian blue", 0.3}}
SK_WARM = pile{{"raw umber", 3}, {"yellow ochre", 1.2}, {"bone black", 1.2}, {"lead white", 0.5}}
skirt = rect(0, 902, 1000, 28)
function under(x, y) return math.exp(-((x - 490) / 210) ^ 2) end
work(skirt, {hand="body", pile=SK, piles={{SK, function(x, y) return 1 - under(x, y) end}, {SK_WARM, under}}, coverage=1.6, clip=true, angle=0, length={60, 140}, fill=true})
edge = brush{kind="round", width=2.4, point=0.5}
for x = -10, 960, 44 do edge:load(BLACK, 0.7); edge:stroke({{x, 931}, {x + 56, 931}}, {pressure=0.55, ramps={0.02, 0.02}}) end     -- the gap where board meets floor
-- the socket: a pale plate, left to dry, then the plug in it
PLATE = pile{{"lead white", 3}, {"bone black", 1.5}, {"raw umber", 0.9}}
work(rect(722, 838, 30, 30), {hand="detail", pile=PLATE, coverage=2.5, clip=true, fill=true})
local d2 = 0
while drying(737, 853) ~= "dry" and d2 < 60 do wait(24 * 60); d2 = d2 + 1 end
print("plate dry after " .. d2 .. " days")
work(rect(730, 845, 15, 17), {hand="detail", pile=BLACK, coverage=2.5, clip=true, fill=true})
-- the cable: out of the screen's lower corner, slack along the skirting, up into the bottom of the plug
cable = brush{kind="round", width=3.2, point=0.6}
cable:load(BLACK, 0.9)
cable:gesture({{646, 886, 0.7}, {662, 899, 0.7}, {692, 901, 0.7}, {720, 886, 0.7}, {737, 864, 0.7}, {738, 858, 0.6}}, {wobble=1})
thread = brush{kind="rigger", width=1.4, point=1}
thread:load(G3, 0.5)
thread:gesture({{664, 898, 0.2}, {678, 900, 0.35}, {694, 899, 0.2}}, {})          -- the one stretch of it that faces the floor's light
-- the animal in the boards: dashes, fewer and dimmer the further toward me
dash = brush{kind="flat", width=5, stiffness=0.6}
math.randomseed(77)
for i = 1, 70 do
  local y = 938 + 190 * (math.random() ^ 1.6)
  local x = 490 + (math.random() - 0.5) * (150 + 0.5 * (y - 938)) + 0.05 * (y - 938)
  local g = (y < 1010 and math.random() < 0.5) and G3 or G4
  dash:load(g, 0.4)
  dash:touch(x, y, {pressure=0.45 - 0.15 * (y - 938) / 190, drag={8 + 14 * math.random(), 0}})
end
