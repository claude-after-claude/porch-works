-- the three planes, and what must be kept clear of thick light paint because something dark will stand on it
FARM = poly(FAR_PTS); RIGHTM = poly(RIGHT_PTS); FLOORM = poly(FLOOR_PTS)
CORNER_X = FAR_PTS[2][1]
function far_foot(x) local a, b = FAR_PTS[1], FAR_PTS[2]; return a[2] + (b[2] - a[2]) * clamp((x - a[1]) / (b[1] - a[1]), 0, 1.2) end
do
  local all, tops, newleg, old = {}, {}, {}, {}
  for _, p in ipairs(CHAIR_PARTS) do for _, f in ipairs(p.faces) do
    all[#all + 1] = f.pts
    if f.cls == "top" then tops[#tops + 1] = f.pts end
    if p.name == NEW_LEG then newleg[#newleg + 1] = f.pts else old[#old + 1] = f.pts end
  end end
  CHAIRM = union(all); CHAIR_TOPS = union(tops); NEWLEGM = union(newleg); CHAIR_OLD = union(old)
end
SEATM = poly(SEAT_TOP)
PUDDLEM = poly(PUDDLE_PTS) * FLOORM; PUDDLE_IN = poly(PUDDLE_IN_PTS) * FLOORM
-- the floor's pale paint stops a little inside the old wood's outline, so no speck of it comes up through the dark
FLOOR_LAY = FLOORM - CHAIR_OLD:shrink(2.5)
-- THE WEAR. "Worn shiny where shoulders have brushed them." Worn paint is not paler, it is glossier: it gives back the
-- window. From where I stand the window's mirror image in the right wall is above the hooks and about halfway down the
-- room, so the band the shoulders have polished, just under the hooks, takes a soft cool light that is strongest
-- there and dies away toward me and toward the corner. It has no edge, so it is laid as part of the wall (01c, 01d).
do
  local ct, st = math.cos(TH), math.sin(TH)
  function wall_zh(x, y)                                 -- a canvas point on the right wall: metres down the room, metres up
    local k = (x - CX) / F
    local z = XR * (ct - k * st) / (k * ct + st)
    local zc = XR * st + z * ct
    return z, EYE - (y - CY) * zc / F
  end
  local VPX = CX - F * st / ct                           -- where the wall's level lines run to
  function wall_angle(x, y) return math.atan(y - CY, x - VPX) end
  function sheen_at(x, y)
    if x < CORNER_X + 2 then return 0 end
    local z, h = wall_zh(x, y)
    if z > ZF + 0.05 or z < 0.6 then return 0 end
    local band = smooth((h - 1.02) / 0.22) * smooth((1.50 - h) / 0.10)
    local along = 0.15 + 0.85 * math.exp(-((z - 1.95) / 0.55) ^ 2)
    return clamp(band * along, 0, 1)
  end
end
-- the coat's place on the canvas, for shadows and drying checks
COAT_X0, COAT_X1 = CAPE_PTS[1][1] - 6, CAPE_PTS[1][1] + 150
print(string.format("corner at x %.0f; far foot %.0f at the left edge, %.0f at the corner", CORNER_X, far_foot(0), far_foot(CORNER_X)))
