-- WHAT LEAVES ITS BEAK: it has been drinking. One bead hangs at the tip and four drops fall; the last is cut by the
-- fold.
clear()
local dm, dd, dl, gl = mix("drop"), mix("dropd"), mix("dropl"), mix("glint")
local X = 731
local function drop(x, y, r)
  local pts = {{x, y - 2.3 * r}}
  for k = 0, 12 do local a = math.rad(-52 + 284 * k / 12); pts[#pts + 1] = {x + r * math.cos(a), y + r * math.sin(a)} end
  if FREE then
    -- one touch, as a drop is made with a brush: set the point down lightly and press as the hand comes down
    local br = brush{kind="round", width=2 * r}; local pr = br:pressure_for(2 * r)
    for pass = 1, 2 do
      br:reload(dm, 0.9)
      br:gesture({{x, y - 2.3 * r, pr * 0.12}, {x, y - 1.3 * r, pr * 0.45}, {x, y - 0.3 * r, pr}, {x, y + 0.1 * r, pr}}, {wobble=0.02})
      dry_all({{x, y}})
    end
  else
    local M = poly(pts)
    lay(M, dm, {w=2.0, passes=2, length={2, 5}, angle=UP, cov=3.0, at={{x, y}}})
  end
  -- its dark side, low and to the right; its light, high and to the left
  local arc = {}
  for k = 0, 6 do local a = math.rad(-20 + 120 * k / 6); arc[#arc + 1] = {x + (r - 1.1) * math.cos(a), y + (r - 1.1) * math.sin(a)} end
  line(arc, dd, 1.7, {load=0.7, ends=0.6, wobble=0.05})
  dry_all({{x, y}})
  dab(x - 0.3 * r, y - 0.15 * r, dl, 0.55 * r)
  dry_all({{x, y}})
  dab(x - 0.42 * r, y - 0.5 * r, gl, 1.3)
end
drop(X, 420.5, 2.8)
drop(X, 470, 5.0); drop(X, 541, 5.3); drop(X, 622, 5.6); drop(X, 696, 5.8)
