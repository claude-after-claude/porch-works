-- Kit's sitting, third build (Kit on the second: the cables stop too soon; one clean line along the top of Ines's far
-- railing; and the deck ran straight, where the story has it curving gently left). What follows is the second build's note.
-- Kit's sitting, second build. Kit on the first: too small ("on foot it's fifty miles. Standing on it, it should feel
-- like the fifty"), Ines's orange darker so that the join is the biggest change of colour in the picture, and the fog
-- warmest right where the deck goes into it, as if the light were inside it.
-- Where I stand now (stand2.py): on a deck eleven metres wide, 2.6 m from the right-hand railing, eye 1.6 m up, turned
-- 5 degrees to the right and looking 4 degrees down. The railing is 1.1 m with a top rail 14 cm deep; the cables are
-- 70 cm thick, seven metres up at their lowest, and come into the picture at the top already in fog.
canvas{size=520, aspect=4/3, linen=14, seed=5081,
       ground={{pile={{"lead white", 3}, {"raw umber", 0.5}, {"cobalt blue", 0.25}}, um=120, apply="brush"}}}
YAW, PITCH, F, CX, CY, EYE_H = math.rad(5), math.rad(-4), 600, 500, 375, 1.6
K, DECK, XE = 0.006, 11.0, 5.5 - 2.6                -- the deck bends left as -K s^2; XE: my eye, right of the centre line
TOP, BOT = 1.1, 0.1
START = 2.45                                          -- the girl's first bar, where the railing comes into the picture
JOIN = START + 11 * 0.3048
function proj(s, X, h)
  local vX, vh = X - XE, h - EYE_H
  local x1 = vX * math.cos(YAW) - s * math.sin(YAW)
  local z1 = vX * math.sin(YAW) + s * math.cos(YAW)
  local z2 = z1 * math.cos(PITCH) + vh * math.sin(PITCH)
  local y2 = -z1 * math.sin(PITCH) + vh * math.cos(PITCH)
  return CX + F * x1 / z2, CY - F * y2 / z2, z2
end
function RR(s, h, out) return proj(s, -K * s * s + DECK / 2 + (out or 0), h) end   -- the right railing's line, s metres on, h up
function LL(s, h, out) return proj(s, -K * s * s - DECK / 2 - (out or 0), h) end
GX, GY = proj(30, -K * 900, 0.4)                      -- where the deck goes into the fog
print(GX, GY); print(RR(JOIN, TOP)); print(RR(START, TOP))

fog_cool = pile{{"lead white", 5}, {"raw umber", 0.8}, {"cobalt blue", 0.6}, {"bone black", 0.14}, name="fog_cool"}
fog_deep = pile{{"lead white", 3.2}, {"raw umber", 1.0}, {"cobalt blue", 0.8}, {"bone black", 0.3}, name="fog_deep"}
fog_warm = pile{{"lead white", 5}, {"yellow ochre", 0.5}, {"orange chrome", 0.32}, {"raw umber", 0.3}, {"cobalt blue", 0.14}, name="fog_warm"}
fog_glow = pile{{"lead white", 6}, {"yellow ochre", 0.3}, {"orange chrome", 0.55}, {"orange vermilion", 0.14}, name="fog_glow"}
glow2    = pile{{"lead white", 6}, {"orange chrome", 0.9}, {"yellow ochre", 0.3}, {"orange vermilion", 0.3}, name="glow2"}
-- The glow is laid with the fog, in the same pass, so that it has no edge of its own. (I first put it on afterwards
-- inside an oval, and it was a sun.)
function glow(x, y) return math.exp(-((x - GX) ^ 2 / (2 * 150 ^ 2) + (y - GY + 25) ^ 2 / (2 * 95 ^ 2))) end
function core(x, y) return math.exp(-((x - GX) ^ 2 / (2 * 80 ^ 2) + (y - GY + 14) ^ 2 / (2 * 45 ^ 2))) end
function halo(x, y) return math.exp(-((x - GX) ^ 2 / (2 * 330 ^ 2) + (y - GY + 25) ^ 2 / (2 * 230 ^ 2))) end
work(everywhere(), {hand="broad", angle=function(x, y) return 0.05 + 0.1 * (y - GY) / 500 end, angle_jitter=0.2,
     coverage=2.6, fill=true, length={90, 260},
     piles={{fog_cool, function(x, y) return 0.75 * (1 - 0.7 * halo(x, y)) end},
            {fog_glow, function(x, y) return 2.6 * glow(x, y) end},
            {glow2,    function(x, y) return 7 * core(x, y) + 1.2 * glow(x, y) end},
            {fog_warm, function(x, y) return 1.0 * halo(x, y) * (1 - 0.7 * glow(x, y)) + 0.12 * clamp(1 - x / 600, 0, 1) end},
            {fog_deep, function(x, y) return (1 - halo(x, y)) * (0.4 + 0.55 * clamp((x - 550) / 450, 0, 1) + 0.4 * clamp((y - 520) / 230, 0, 1)) end}}})
blend(everywhere(), {angle=0.4})
blend(everywhere(), {angle=-0.7})
