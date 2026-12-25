-- LAST THINGS. The wall is fourteen centimetres thick: from where I stand I see its thickness along the right side
-- of the doorway, facing the lamp, and the underside of the lintel. The flower behind his ear.
clear(); dry_all(WALL_AT); dry_all(AT["hallfar"])
REVEAL = ladder("hall", 0.97, "the doorway's side, facing the lamp"); LINTEL = ladder("hall", 0.80, "the lintel's underside")
local rx, ry0, ry1, lx = PT["door_tr"][1], PT["door_tr"][2], PT["door_br"][2], PT["door_tl"][1]
lay(rect(lx, ry0, rx - lx, 3.0), LINTEL, {w=2.2, angle=0, length={20, 60}, at={{(lx + rx) / 2, ry0 + 1.5}}})
lay(rect(rx - 3.8, ry0, 3.8, ry1 - ry0), REVEAL, {w=2.6, angle=UP, length={20, 60}, at={{rx - 2, (ry0 + ry1) / 2}}})
-- the flower behind his ear: five petals and a middle, each one touch
FLOWERC = mk{{"burnt sienna", 2}, {"yellow ochre", 1}, {"raw umber", 0.6}, name="the flower's middle"}
local fx, fy = (PT["J_flower"] or {0, 0})[1], (PT["J_flower"] or {0, 0})[2]
if HE_IS_HERE then
dry_all(AT["hair"])
for i = 0, 4 do
  local a = i * 2 * math.pi / 5 - 0.4
  lay(ellipse(fx + 2.5 * math.cos(a), fy + 2.5 * math.sin(a), 1.9, 1.9), FLOWERP, {w=1.6, angle=a, length={2, 4}, passes=1})
end
dry_all({{fx + 2.5, fy}})
lay(ellipse(fx, fy, 1.15, 1.15), FLOWERC, {w=1.2, angle=0, length={2, 3}})
-- his hair: a few locks over the mass, each a short stroke that follows the way it falls (forward over the forehead,
-- down over the ear, down the nape); he faces left, so forward is toward the door
local hx, hy, hs = PT["head"][1], PT["head"][2], PT["head_scale"]
local function H(f, u) return {hx - f * hs, hy - u * hs} end
LOCKP = ladder("hair", 0.3, "a lock of hair")
-- three, unequal, hardly lighter than the mass (six at half way up the ladder were stripes)
local locks = {{H(-0.03, 0.148), H(0.045, 0.138), H(0.092, 0.095)}, {H(0.005, 0.118), H(-0.014, 0.080), H(-0.004, 0.045)}, {H(-0.065, 0.115), H(-0.098, 0.070), H(-0.104, 0.025)}}
strokes(locks, LOCKP, 1.4, {clip=MS["hair"][1], wobble=0.8})
end
-- with his chair empty: the flower is on its seat
if not HE_IS_HERE then
  local sx, sy = PT["seat_b"][1], PT["seat_b"][2]
  dry_all(AT["chairB"])
  for i = 0, 4 do
    local a = i * 2 * math.pi / 5 + 0.3
    lay(ellipse(sx + 4.4 * math.cos(a), sy + 1.9 * math.sin(a), 3.0, 1.5), FLOWERP, {w=1.6, angle=0, length={3, 6}})      -- it lies flat on a seat seen nearly edge-on
  end
  dry_all({{sx + 4.4, sy}})
  lay(ellipse(sx, sy, 1.7, 0.9), FLOWERC, {w=1.2, angle=0, length={2, 3}})
end
