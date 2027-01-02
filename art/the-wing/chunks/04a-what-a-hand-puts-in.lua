-- LAST: the porch's seams; the chair, far off, against the houses; the window across the street; stars.
clear()
local seamn = mix("seamn")      -- a step under the porch's boards. (It was the cool family's darkest, which since the wall was lifted is LIGHTER than the porch: pale seams, and a pale ellipse under the chair: r8.)
do
  local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
  for _, q in ipairs(F.seams) do                       -- in the boards' own tone a step down, never ink
    if inbox(q[1], q[2]) then br:reload(seamn, 0.35); br:gesture({{q[1], q[2], pr * 0.5}, {(q[1] + q[3]) / 2, (q[2] + q[4]) / 2, pr * 0.8}, {q[3], q[4], pr * 0.5}}, {wobble=0.04}) end
  end
  local c = F.chair[1]                                  -- where the chair stands, the night is a little darker
  work(boxed(ellipse((c[1] + F.chair[2][1]) / 2, c[2] + 1.5, 34, 4.5):soften(4)), {hand="body", tool={kind="filbert", width=4, lay=2.3}, pile=seamn, coverage=1.3, clip=true, angle=0, length={8, 20}, fill=true})
end
clear()
local d1 = mix("d00")                                  -- the darkest dark; the whole dark family (eleven piles) is not needed here
local lapm = mix("lap")                                -- the shadow under a lap: a step under the board, not ink (in d00 the laps were black dashes)
-- the wall's laps near us: a dark thread under each board, found and lost (28 Dec; the wall was one fill)
for _, q in ipairs(F.laps) do
  -- not all one strength (the seventh: thin ruled lines of one width and one teal): each found length has its own load
  local ld = 0.26 + 0.34 * ((q[1] * 0.731 + q[2] * 0.377) % 1)
  if inbox(q[1], q[2]) then line({{q[1], q[2]}, {q[1] * 0.67 + q[3] * 0.33, q[2] * 0.67 + q[4] * 0.33}, {q[1] * 0.33 + q[3] * 0.67, q[2] * 0.33 + q[4] * 0.67}, {q[3], q[4]}}, lapm, q[5], {ends=0.4, load=ld, wobble=0.05, kind="flat"}) end
end
-- the seams where the lamp lies on the porch's boards, and the doormat's edge: the pool of light is broken by joints
local sw = mix("seamw")
for _, q in ipairs(F.seams_lit) do
  if inbox(q[1], q[2]) then line({{q[1], q[2]}, {(q[1] + q[3]) / 2, (q[2] + q[4]) / 2}, {q[3], q[4]}}, sw, 1.2, {ends=0.5, load=0.4, wobble=0.03}) end
end
local seatp = mix("seat")
for _, c in ipairs(F.chair) do
  if inbox(c[1], c[2]) then line({{c[1], c[2]}, {(c[1] + c[3]) / 2, (c[2] + c[4]) / 2}, {c[3], c[4]}}, (c[6] == 1) and seatp or d1, c[5], {ends=0.85, load=0.75, wobble=0.03, kind="flat"}) end
end
-- a touch of the darkest dark under each foot that shows: it is what makes a thing stand on the boards (nuntiator,
-- of the cup on the painted porch: "its little oval of shadow meets the base so neatly that I can feel it sitting")
for k = 1, 2 do
  local c = F.chair[k]
  if c and inbox(c[1], c[2]) then line({{c[1] - 2.6, c[2] + 0.7}, {c[1], c[2] + 0.9}, {c[1] + 2.6, c[2] + 0.7}}, d1, 1.5, {ends=0.5, load=0.8, wobble=0.02}) end
end
clear()
local sh = mix("shave")
for _, q in ipairs(F.shavings) do
  local a, r = q[3], q[4]
  if inbox(q[1], q[2]) then line({{q[1] - math.cos(a) * r, q[2] - math.sin(a) * r * 0.5}, {q[1] + math.sin(a) * r * 0.3, q[2] - math.cos(a) * r * 0.3}, {q[1] + math.cos(a) * r, q[2] + math.sin(a) * r * 0.5}}, sh, 1.2, {ends=0.3, load=0.45}) end
end
local st = mix("star")
for _, q in ipairs(F.stars) do if inbox(q[1], q[2]) then dab(q[1], q[2], st, 1.2, {load=0.25 + 0.3 * (q[3] - 0.5)}) end end
