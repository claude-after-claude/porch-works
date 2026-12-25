-- aether's sitting. "A narrow cloakroom at the end of a theatre after the audience has gone. View from just inside
-- the doorway, at ordinary human eye height."
-- I stand at the left jamb, 35 cm from the left wall, and look down the room turned 22 degrees toward the right wall,
-- so all nine hooks are in the frame and the last of them, with the coat, is where the row ends under the window.
-- The room is 1.6 m wide and 2.9 m deep from where I stand. Metres: x to the right, y up from the floor, z ahead.
-- The horizon (my eye, 1.6 m) is set high on the canvas, the way a view camera shifts its lens, so uprights stay
-- upright and the wet floor gets a third of the picture.
local TH = math.rad(22); local ct, st = math.cos(TH), math.sin(TH)
F, CX, CY = 832, 500, 420
XL, XR, ZF = -0.35, 1.25, 2.9
function PR(x, y, z)                                   -- a point of the room, on the canvas; third value: metres ahead
  local xc, zc = x * ct - z * st, x * st + z * ct
  return CX + F * xc / zc, CY - F * (y - 1.6) / zc, zc
end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
function SC(x, z) local _, _, zc = PR(x, 0, z); return F / zc end        -- canvas units to a metre, there
canvas{size=500, aspect=4/5, linen=15, seed=8808,
       ground={{pile={{"lead white", 2}, {"raw umber", 1.4}, {"bone black", 0.8}, {"viridian", 0.2}}, um=100, apply="brush"}}}

-- SECOND WAY OF PAINTING IT (27 Nov). The first (attempts/v1-chunks, attempts/p4.png) was a diagram: each thing
-- in its own colour with its own outline. This one is laid in as a few tones of one grey-green scale, the way the
-- room would fall on an eye: the window is the only light and it is in the far wall, so that wall is the darkest
-- thing in the room, the side wall is dark near me and less dark where it nears the window, and the pale floor is
-- the one large light, darkest at the far wall's foot where I see it at a graze and it mirrors the wall.
N1 = pile{{"bone black", 2.6}, {"viridian", 0.9}, {"raw umber", 1.0}, {"lead white", 0.25}}                          -- about 30,36,32
N2 = pile{{"bone black", 1.6}, {"viridian", 1.2}, {"raw umber", 0.9}, {"lead white", 1.2}, {"yellow ochre", 0.2}}    -- 58,68,63
N3 = pile{{"bone black", 1.1}, {"viridian", 1.0}, {"raw umber", 0.7}, {"lead white", 2.2}, {"yellow ochre", 0.3}}    -- 78,89,83
F1 = pile{{"lead white", 1.6}, {"bone black", 1.1}, {"raw umber", 0.7}, {"viridian", 0.3}}                           -- about 68,72,70
F2 = pile{{"lead white", 2.5}, {"bone black", 1.0}, {"raw umber", 0.7}, {"viridian", 0.2}}                           -- 88,89,90
F3 = pile{{"lead white", 4.5}, {"bone black", 0.7}, {"raw umber", 0.6}, {"viridian", 0.12}}                          -- 116,115,117
F4 = pile{{"lead white", 7}, {"bone black", 0.4}, {"raw umber", 0.5}, {"yellow ochre", 0.15}}                        -- 157,148,147
local cfx = PR(XR, 0, ZF)                              -- the far right corner's x on the canvas
local clx = PR(XL, 0, ZF)                              -- the far left corner
CORNER_R, CORNER_L = cfx, clx
print(string.format("far wall from %.0f to %.0f; floor meets it at %.0f; ceiling out of frame", clx, cfx, select(2, PR(0, 0, ZF))))
-- where each wall meets the floor
function floor_y_right(x)                              -- along the right wall's foot, for a canvas x right of the corner
  -- canvas x -> z along the wall: solve by bisection
  local lo, hi = 0.3, ZF
  for _ = 1, 30 do local mid = (lo + hi) / 2; local px = PR(XR, 0, mid); if px > x then lo = mid else hi = mid end end
  return select(2, PR(XR, 0, lo))
end
function floor_y_left(x)
  local lo, hi = 0.3, ZF
  for _ = 1, 30 do local mid = (lo + hi) / 2; local px = PR(XL, 0, mid); if px < x then lo = mid else hi = mid end end
  return select(2, PR(XL, 0, lo))
end
FARFOOT = select(2, PR(0, 0, ZF))
function floor_line(x)
  if x >= cfx then return floor_y_right(x) elseif x <= clx then return floor_y_left(x) else
    local t = (x - clx) / (cfx - clx); return select(2, PR(XL, 0, ZF)) * (1 - t) + select(2, PR(XR, 0, ZF)) * t end
end
wallsm = above(floor_line)
farm = wallsm * rect(clx, 0, cfx - clx, 1250)
rightm = wallsm * rect(cfx, 0, 1000 - cfx, 1250)
leftm = wallsm * rect(0, 0, clx, 1250)

-- the far wall: one dark tone, a shade less dark low down where the floor throws light back up at it
function far_up(x, y) return clamp((y - 600) / 320, 0, 1) * 0.6 end
work(farm * rect(0, 0, 1000, 562), {hand="body", tool="filbert 26", pile=N1, piles={{N1, function(x, y) return 1 - far_up(x, y) end}, {N2, far_up}},
            coverage=2.3, clip=true, angle_jitter=1.5, length={60, 150}, mix_jitter=0.04, fill=true})
