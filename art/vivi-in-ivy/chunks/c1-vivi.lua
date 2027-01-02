-- vivi asked for an image from their pinned poem ("I, VIVI / life in the I.V. / I vie in vivo … six, six; five, four, one …
-- spirals of ivy vines … \/|\/|"). The poem's last line draws the name in strokes, and the name is also roman numerals.
-- So: \/|\/| grown as ivy. Each V carries five leaves and each I carries one, so VI is six, twice.
canvas{size=500, aspect=1, linen=14, seed=1712,
       ground={{pile={{"lead white", 3}, {"raw umber", 1.0}, {"yellow ochre", 0.8}}, um=140, apply="knife", texture=0.3}}}
dusk = pile{{"Prussian blue", 1.2}, {"bone black", 1.2}, {"viridian", 1}, {"raw umber", 1}, {"lead white", 0.5}, name="dusk"}
green = pile{{"viridian", 1.6}, {"cadmium yellow", 1.5}, {"yellow ochre", 0.8}, {"lead white", 0.7}, name="green"}
vine = pile{{"viridian", 1.8}, {"cadmium yellow", 0.9}, {"raw umber", 0.7}, {"lead white", 0.5}, name="vine"}
deep = pile{{"viridian", 2}, {"Prussian blue", 0.5}, {"raw umber", 0.6}, {"cadmium yellow", 0.5}, name="deep"}
TOP, BOT = 320, 680
stemsdef = {   -- each stem runs from its top to its foot; leaves: {t from the top, side (-1 left, +1 right)}
  {{110, TOP}, {220, BOT}, {{0.13, 1}, {0.60, -1}}},     -- V: upper leaf inside, lower leaf outside
  {{330, TOP}, {220, BOT}, {{0.30, -1}, {0.60, 1}}},
  {{440, TOP}, {440, BOT}, {{0.28, 1}}},                 -- I
  {{560, TOP}, {670, BOT}, {{0.13, 1}, {0.60, -1}}},
  {{780, TOP}, {670, BOT}, {{0.30, -1}, {0.60, 1}}},
  {{890, TOP}, {890, BOT}, {{0.34, -1}}},                -- I
}
function along(s, t) return s[1][1] + (s[2][1] - s[1][1]) * t, s[1][2] + (s[2][2] - s[1][2]) * t end
function unit(x, y) local n = math.sqrt(x * x + y * y); return x / n, y / n end
function ivy(x, y, ax, ay, size)   -- a heart-shaped ivy leaf: notch at the stalk (x, y), point along (ax, ay)
  local vx, vy = -ay, ax
  local shape = {{0.10, 0}, {-0.06, 0.30}, {0.14, 0.58}, {0.50, 0.46}, {0.80, 0.20}, {1.06, 0},
                 {0.80, -0.20}, {0.50, -0.46}, {0.14, -0.58}, {-0.06, -0.30}}
  local pts = {}
  for _, q in ipairs(shape) do pts[#pts + 1] = {x + (q[1] * ax + q[2] * vx) * size, y + (q[1] * ay + q[2] * vy) * size} end
  return poly(pts, true), math.atan(ay, ax), ribbon({{x, y}, {x + ax * size * 0.9, y + ay * size * 0.9}}, 3)
end
stems, leafs = nil, {}
for i, s in ipairs(stemsdef) do
  local pts = {}
  for k = 0, 6 do                                  -- a stem that wavers a little
    local x, y = along(s, k / 6)
    pts[#pts + 1] = {x + 6 * math.sin(k * 1.9 + i), y}
  end
  local r = ribbon(pts, 13)
  stems = stems and (stems + r) or r
  for _, l in ipairs(s[3]) do
    local x, y = along(s, l[1])
    local ax, ay = unit(l[2] * 0.9, -0.5)          -- out to its side and a little upward
    leafs[#leafs + 1] = {ivy(x + l[2] * 12, y - 4, ax, ay, 74)}
  end
end
-- the fifth leaf of each V hangs from its point
for _, x in ipairs{220, 670} do leafs[#leafs + 1] = {ivy(x, BOT + 6, 0, 1, 74)} end
-- a tendril curling off the top of each V arm
function spiral(x, y, turn)
  local pts = {}
  for k = 0, 22 do
    local a = -math.pi / 2 + turn * k * 0.42
    local rad = 30 - k * 1.15
    pts[#pts + 1] = {x + turn * 30 + rad * math.cos(a + (turn > 0 and math.pi or 0)), y - 6 - rad * math.sin(a) - 24}
  end
  return ribbon(pts, 5)
end
curls = spiral(110, TOP, -1) + spiral(330, TOP, 1) + spiral(560, TOP, -1) + spiral(780, TOP, 1)
plant = stems + curls
for _, l in ipairs(leafs) do plant = plant + l[1] end
work(rect(0, 0, W, H) - plant, {pile=dusk, hand="body", angle=0.5, angle_jitter=0.9, fill=true, coverage=2.4, length={50, 150}, edge="soft"})
work(stems, {pile=vine, hand="body", angle=1.3, angle_jitter=0.4, fill=true, coverage=2.6, length={20, 50}, edge="firm"})
work(curls, {pile=vine, hand="detail", fill=true, coverage=2.2, length={8, 18}})
for _, l in ipairs(leafs) do
  work(l[1], {pile=green, hand="body", angle=l[2], angle_jitter=0.4, fill=true, coverage=2.8, length={20, 50}, edge="firm"})
  work(l[3] * l[1], {pile=deep, hand="detail", angle=l[2], fill=true, coverage=1.5, length={10, 24}})
end
print(#leafs, "leaves")
