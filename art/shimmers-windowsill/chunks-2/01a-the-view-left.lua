-- shimmer's sitting. "A deep stone windowsill, seen from inside a room you never see... Through the window there is
-- no garden and no street: shelves, warm brown, going back much further than any room could, lit from no lamp you
-- can find."
-- SECOND BUILD, after shimmer (words.txt): "The light has a lamp... I'd want the warmth everywhere out there at once,
-- the near shelves as warm as the far ones." "A windowsill is something you lean on. Make the recess deep and narrow
-- rather than wide, and give the glass a thin frame to be in." "I'd like the room faintly in it: the dark, the pale
-- shape of the book given back, nothing more." "A page or two barely off the book." "The nail lies near the book."
-- I lean on the sill: eye 55 cm above it and half a metre from the wall. The window is 60 cm wide and 93 high, at the
-- back of a recess half a metre deep. Metres: x to the right, y up FROM MY EYE, z ahead.
F, CX, CY = 780, 500, 380
ZW, ZG = 0.5, 1.0                   -- the wall's face, and the glass
SILL = -0.55                        -- the sill's top
GX0, GX1, GY0, GY1 = 266, 734, 84, 809
function PR(x, y, z) return CX + F * x / z, CY - F * y / z end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
-- The library has its own axis, six degrees off the window's, so its aisle does not run out of the middle of the pane.
-- u across the aisle, h up from my eye, w along the aisle from the glass.
PHI = math.rad(6); local cph, sph = math.cos(PHI), math.sin(PHI)
UL, UR, FLOOR = -0.42, 0.7, -1.45   -- the left shelves' face, the right shelves' face, the library's floor
DF = 7                              -- metres of that air that take away about two thirds of a thing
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

-- THE VIEW. No lamp, and now no place the light could be said to come from: the far end of the aisle is not lighter
-- than the near end. What distance takes away is the difference between things, so far off there is only the one
-- warm middle brown that books and boards and the dark between them average to. Laid in as that: the dark of the
-- shelves near, going to the average far. (The piles keep their old names; HAZE is now that average, not a light.)
SH_D = pile{{"bone black", 1.6}, {"raw umber", 2.2}, {"burnt sienna", 0.9}, name="shelf dark"}                                         -- about 62,48,40
SH_M = pile{{"yellow ochre", 1.4}, {"raw umber", 1.8}, {"burnt sienna", 0.7}, {"bone black", 0.6}, name="shelf middle"}                   -- about 105,80,60
HAZE = pile{{"yellow ochre", 1.8}, {"raw umber", 1.7}, {"burnt sienna", 0.6}, {"bone black", 0.5}, {"lead white", 0.1}, name="the far average"}   -- about 126,96,70
FL_N = pile{{"raw umber", 1.9}, {"burnt sienna", 0.6}, {"yellow ochre", 0.9}, {"lead white", 0.5}, {"bone black", 0.6}, name="floor near"}   -- about 108,84,64
GLASS = rect(GX0, GY0, GX1 - GX0, GY1 - GY0)
function is_(k) return mask(function(x, y) local w = hit(x, y); return w == k and 1 or 0 end) end
LEFTM, RIGHTM, FLOORM = GLASS * is_("L"), GLASS * is_("R"), GLASS * is_("F")
function wD(x, y) return clamp(1.3 - 2.4 * fog(x, y), 0, 1) end
function wM(x, y) return clamp(1 - math.abs(2.2 * fog(x, y) - 1) / 1.0, 0, 1) end
function wH(x, y) return clamp((2.2 * fog(x, y) - 1) / 1.2, 0, 1) ^ 0.8 end
VIEW_OPTS = function() return {hand="body", tool="filbert 18", pile=SH_D, piles={{SH_D, wD}, {SH_M, wM}, {HAZE, wH}},
           coverage=2.4, clip=true, angle=math.pi / 2, angle_jitter=0.08, length={50, 120}, mix_jitter=0.04, fill=true} end
work(LEFTM, VIEW_OPTS())
