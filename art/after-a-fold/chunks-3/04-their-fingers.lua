-- THEIR FINGERS, round the edge of the door. The only flesh in the picture, and painted from looking: each finger
-- one middle tone with a light along its top and a red-brown turning tone underneath, and a dark line only where
-- one finger lies against the next (art/studies/a-hand, after Holbein). They lie across the thickness of the door
-- and their tips have just turned onto my side of it.
palette{scrape={CALP, NUMP, INK, PENP, PEN_L2, STEEL, GROUNDP, SH_PAPER, PAPER}}
local fz = {1.186, 1.164, 1.142, 1.121}
local fr = {0.0088, 0.0094, 0.0090, 0.0080}
local fl = {0.030, 0.040, 0.037, 0.026}
dry_all({{LF(0, 1.15)[1], LF(0, 1.15)[2]}, {PW(AX, AY, 1.15)[1], PW(AX, AY, 1.15)[2]}})
F_LIGHT = pile{{"lead white", 5}, {"yellow ochre", 2.2}, {"burnt sienna", 0.5}, {"vermilion", 0.08}, name="flesh, light"}
F_MID = pile{{"lead white", 1.6}, {"yellow ochre", 1.8}, {"burnt sienna", 1.8}, {"raw umber", 0.4}, name="flesh"}
F_SHADE = pile{{"burnt sienna", 3}, {"raw umber", 1.0}, {"yellow ochre", 0.8}, {"vermilion", 0.2}, {"lead white", 0.3}, name="flesh, turning"}
F_DEEP = pile{{"burnt sienna", 3}, {"raw umber", 1.6}, {"yellow ochre", 0.4}, {"bone black", 0.35}, name="flesh, in shadow"}
SHG = pile{{"burnt sienna", 1.2}, {"raw umber", 2}, {"bone black", 0.6}, medium=0.55, name="shadow glaze"}
function ridge(pts, r)
  return function(x, y)
    local best = 1e9
    for i = 1, #pts - 1 do
      local ax, ay, bx, by = pts[i][1], pts[i][2], pts[i + 1][1], pts[i + 1][2]
      local dx, dy = bx - ax, by - ay
      local t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
      local px, py = ax + t * dx - x, ay + t * dy - y
      local d = px * px + py * py
      if d < best then best = d end
    end
    return math.exp(-best / (r * r))
  end
end
local SC = SW(EX, EY, 1.15)
local fm, pts = {}, {}
local all
for k = 1, 4 do
  local r = fr[k] * SC
  local a, b, c = PW(AX, AY, fz[k] + 0.003), PW(EX, EY, fz[k]), LF(fl[k], fz[k] - 0.004)
  a = {a[1] - 1.5, a[2]}
  pts[k] = {a, b, c, r}
  fm[k] = ribbon({a, b, c}, {2 * r, 2 * r, 1.8 * r}) + ellipse(c[1], c[2], 0.9 * r, 0.9 * r)
  all = all and (all + fm[k]) or fm[k]
end
-- what they throw on the door: a small soft dark under and beside them
local lowest = pts[4]
work((all:grow(1.6) - all):soften(1.5) * (edgem + leafm) * poly{{0, pts[1][1][2] - 2}, {1000, pts[1][1][2] - 2}, {1000, 1250}, {0, 1250}}, {hand="glaze", pile=SHG, coverage=0.6})
dry_all({{lowest[2][1], lowest[2][2] + lowest[4] + 2}})
-- each finger, from the farthest (the little one, lowest) to the first
for k = 4, 1, -1 do
  local a, b, c, r = pts[k][1], pts[k][2], pts[k][3], pts[k][4]
  local function off(p, d) return {p[1], p[2] + d} end
  lay(fm[k], F_MID, {w=3, angle=math.atan(c[2] - a[2], c[1] - a[1]), jitter=0.05, length={8, 24}, at={{b[1], b[2]}},
      piles={{F_MID, 1}, {F_LIGHT, function(x, y) return 2.0 * ridge({off(a, -0.4 * r), off(b, -0.4 * r), off(c, -0.35 * r)}, 0.55 * r)(x, y) end},
             {F_SHADE, function(x, y) return 2.2 * ridge({off(a, 0.75 * r), off(b, 0.75 * r), off(c, 0.7 * r)}, 0.4 * r)(x, y) end}}})
end
dry_all({{pts[2][2][1], pts[2][2][2]}, {pts[4][2][1], pts[4][2][2]}})
-- the dark line where one finger lies against the next, and under the last
for k = 1, 4 do
  local a, b, c, r = pts[k][1], pts[k][2], pts[k][3], pts[k][4]
  work(ribbon({{a[1], a[2] + r}, {b[1], b[2] + r}, {c[1] + 0.3 * r, c[2] + 0.85 * r}}, {1.3, 1.5, 0.9}), {hand="detail", pile=F_DEEP, coverage=1.8, clip=true, fill=true})
end
-- a nail on each tip, seen nearly edge on: one small light
NAILP = pile{{"lead white", 6}, {"yellow ochre", 1.4}, {"burnt sienna", 0.35}, {"raw umber", 0.2}, name="nail"}
local nbr = brush{kind="round", width=1.8, point=0.6, lay=2}
dry_all({{pts[1][3][1], pts[1][3][2]}})
for k = 1, 4 do local b, c, r = pts[k][2], pts[k][3], pts[k][4]
  nbr:reload(NAILP, 0.6); nbr:stroke({{(b[1] + c[1]) / 2 + 0.2 * r, c[2] - 0.25 * r}, {c[1] + 0.35 * r, c[2] - 0.2 * r}}, {pressure=0.35})
end
-- the handle, lower down on my side: brass, small
BRASS = pile{{"yellow ochre", 2}, {"raw umber", 1.4}, {"lead white", 0.8}, {"bone black", 0.15}, name="brass"}
BRASS_L = pile{{"lead white", 4}, {"Naples yellow", 1.5}, {"yellow ochre", 0.6}, name="brass, lit"}
local h0, h1 = LF(0.055, 1.02), LF(0.17, 1.02)
work(ellipse(h0[1], h0[2], 0.022 * SC * 0.25, 0.022 * SC), {hand="detail", pile=BRASS, coverage=2, clip=true, fill=true})
work(ribbon({h0, h1}, 0.016 * SC), {hand="detail", pile=BRASS, coverage=2.2, clip=true, fill=true})
dry_all({{h0[1], h0[2]}})
local hb = brush{kind="round", width=1.6, point=0.6, lay=2}
hb:reload(BRASS_L, 0.6); hb:stroke({{h0[1] + 1, h0[2] - 0.004 * SC}, {h1[1] - 1, h1[2] - 0.004 * SC}}, {pressure=0.3})
print(string.format("fingers: %.0f units long, %.0f thick, from x %.0f to %.0f at y %.0f..%.0f", pts[2][3][1] - pts[2][1][1], 2 * pts[2][4], pts[2][1][1], pts[2][3][1], pts[1][1][2], pts[4][1][2]))
