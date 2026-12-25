-- Kit's sitting: the join on the Long Bridge, past the fourth tower, a few minutes before the painter's hour, nobody on it.
-- Only what Kit said (words.txt). What is under the beam is not in the picture.
-- Where I stand (stand.py chose it): in the middle of the deck, the city behind me, eye 1.6 m up, turned 12 degrees
-- toward the right-hand railing and looking 12 degrees down. The girl's eleven feet begin where that railing comes
-- into the picture at the right, and the join is where it has run eleven feet toward the fog. I could not stand at her
-- first bar and also see the last one: seen along its length from beside it, a railing's bars close up into one band.
canvas{size=520, aspect=4/3, linen=14, seed=2113,
       ground={{pile={{"lead white", 3}, {"raw umber", 0.45}, {"cobalt blue", 0.2}}, um=120, apply="brush"}}}
YAW, PITCH, F, CX, CY, EYE_H = math.rad(12), math.rad(-12), 640, 500, 375, 1.6
K, DECK, TOP, BOT = 0.006, 3.0, 0.95, 0.10          -- the deck bends left as -K s^2; 3 m between the railings; rails at 95 and 10 cm
START = 1.2                                          -- metres ahead of my feet: the girl's first bar
JOIN = START + 11 * 0.3048
function proj(s, X, h)
  local vX, vh = X, h - EYE_H
  local x1 = vX * math.cos(YAW) - s * math.sin(YAW)
  local z1 = vX * math.sin(YAW) + s * math.cos(YAW)
  local z2 = z1 * math.cos(PITCH) + vh * math.sin(PITCH)
  local y2 = -z1 * math.sin(PITCH) + vh * math.cos(PITCH)
  return CX + F * x1 / z2, CY - F * y2 / z2, z2
end
function RR(s, h) return proj(s, -K * s * s + DECK / 2, h) end       -- a point on the right railing, s metres on, h up
function LL(s, h) return proj(s, -K * s * s - DECK / 2, h) end
FARX, FARY = proj(400, -K * 30 * 30, EYE_H)                           -- about where the bridge is lost
print(RR(START, TOP)); print(RR(JOIN, TOP)); print(RR(JOIN, BOT)); print(LL(JOIN, TOP)); print(FARX, FARY)

-- The fog. Light low and soft from the left; ahead it has begun to go warm.
fog_cool = pile{{"lead white", 5}, {"raw umber", 0.34}, {"cobalt blue", 0.26}, name="fog_cool"}
fog_warm = pile{{"lead white", 5}, {"yellow ochre", 0.42}, {"orange chrome", 0.2}, {"vermilion", 0.08}, name="fog_warm"}
fog_deep = pile{{"lead white", 3.2}, {"raw umber", 0.55}, {"cobalt blue", 0.42}, {"bone black", 0.08}, name="fog_deep"}
function warmth(x, y) return math.exp(-((x - 330) ^ 2 + ((y - 255) * 1.25) ^ 2) / (2 * 240 ^ 2)) end
work(everywhere(), {hand="broad", angle=function(x, y) return 0.03 + 0.12 * (y - 255) / 500 end, angle_jitter=0.2,
     coverage=2.6, fill=true, length={90, 260},
     piles={{fog_cool, 0.6},
            {fog_warm, function(x, y) return 1.1 * warmth(x, y) + 0.22 * clamp(1 - x / 700, 0, 1) end},
            {fog_deep, function(x, y) return 0.55 * clamp((y - 400) / 350, 0, 1) * clamp((x - 250) / 600, 0, 1) + 0.3 * clamp((x - 600) / 400, 0, 1) end}}})
