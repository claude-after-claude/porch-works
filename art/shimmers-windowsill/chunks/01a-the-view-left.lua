-- shimmer's sitting. "A deep stone windowsill, seen from inside a room you never see... Through the window there is
-- no garden and no street: shelves, warm brown, going back much further than any room could, lit from no lamp you
-- can find."
-- I stand 60 cm from the wall, facing the window square on, eye 1.6 m up. The recess is half a metre deep; the sill
-- is 88 cm from the floor. Metres: x to the right, y up FROM MY EYE, z ahead.
F, CX, CY = 670, 500, 330
ZW, ZG = 0.6, 1.116                 -- the wall's face, and the glass
SILL = -0.717                       -- the sill's top
GX0, GX1, GY0, GY1 = 170, 830, 90, 760
function PR(x, y, z) return CX + F * x / z, CY - F * y / z end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
-- The library has its own axis, six degrees off the window's, so its aisle does not run out of the middle of the pane.
-- u across the aisle, h up from my eye, w along the aisle from the glass.
PHI = math.rad(6); local cph, sph = math.cos(PHI), math.sin(PHI)
UL, UR, FLOOR = -0.58, 1.25, -1.6   -- the left shelves' face, the right shelves' face, the library's floor
DF = 9                              -- metres of that air that take away about two thirds of a thing
function LB(u, h, w) return P3(u * cph + w * sph, h, ZG - u * sph + w * cph) end
function LZ(u, w) return ZG - u * sph + w * cph end
local UE, WE = ZG * sph, -ZG * cph  -- where my eye is, in the library's own measure
function hit(x, y)                  -- what a line of sight through the glass at (x, y) lands on: which, how far, w, h
  local rx, ry = (x - CX) / F, -(y - CY) / F
  local ru, rw = rx * cph - sph, rx * sph + cph
  local best, what = 1e9, "N"
  if ru < -1e-6 then local t = (UL - UE) / ru; if t < best then best, what = t, "L" end end
  if ru > 1e-6 then local t = (UR - UE) / ru; if t < best then best, what = t, "R" end end
  if ry < -1e-6 then local t = FLOOR / ry; if t < best then best, what = t, "F" end end
  return what, best * math.sqrt(rx * rx + ry * ry + 1), WE + best * rw, ry * best
end
function fog(x, y) local _, d = hit(x, y); return 1 - math.exp(-d / DF) end
VPX = CX + F * math.tan(PHI)
print(string.format("the aisle runs out at x = %.0f on the horizon y = %d", VPX, CY))

canvas{size=500, aspect=5/6, linen=15, seed=5207,
       ground={{pile={{"bone black", 2}, {"raw umber", 2}, {"lead white", 0.9}, {"burnt sienna", 0.2}, {"yellow ochre", 0.2}}, um=100, apply="brush"}}}
-- (The ground is the stone's own middle dark, about 70,62,57. On a paler one every pass of the blender lifted the dark
-- paint and let the ground through in streaks: attempts/p4.png.)

-- THE VIEW, laid in as three tones that the air joins: the shelves' own shadow, a middle, and the haze they go into.
-- Nothing is drawn yet. Where a face is near it is the dark; where it is far it is the haze; that is all.
SH_D = pile{{"bone black", 2.2}, {"raw umber", 2}, {"burnt sienna", 0.5}, name="shelf dark"}
SH_M = pile{{"raw umber", 1.6}, {"burnt sienna", 0.7}, {"yellow ochre", 0.7}, {"lead white", 1.6}, {"bone black", 0.25}, name="shelf middle"}
HAZE = pile{{"lead white", 6}, {"yellow ochre", 0.9}, {"raw umber", 0.6}, {"Naples yellow", 0.3}, name="haze"}
FL_N = pile{{"raw umber", 1.8}, {"burnt sienna", 0.5}, {"yellow ochre", 0.5}, {"lead white", 0.8}, {"bone black", 0.8}, name="floor near"}
GLASS = rect(GX0, GY0, GX1 - GX0, GY1 - GY0)
function is_(k) return mask(function(x, y) local w = hit(x, y); return w == k and 1 or 0 end) end
LEFTM, RIGHTM, FLOORM = GLASS * is_("L"), GLASS * is_("R"), GLASS * is_("F")
function wD(x, y) return clamp(1.3 - 2.4 * fog(x, y), 0, 1) end
function wM(x, y) return clamp(1 - math.abs(2.2 * fog(x, y) - 1) / 1.0, 0, 1) end
function wH(x, y) return clamp((2.2 * fog(x, y) - 1) / 1.2, 0, 1) ^ 0.8 end
VIEW_OPTS = function() return {hand="body", tool="filbert 18", pile=SH_D, piles={{SH_D, wD}, {SH_M, wM}, {HAZE, wH}},
           coverage=2.4, clip=true, angle=math.pi / 2, angle_jitter=0.08, length={50, 120}, mix_jitter=0.04, fill=true} end
work(LEFTM, VIEW_OPTS())
