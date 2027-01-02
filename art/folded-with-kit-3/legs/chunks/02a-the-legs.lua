-- KIT'S TWO SMOOTH BLACK BANDS, taken at their word: two thin legs. Each leaves the fold exactly as wide as Kit's
-- band is there (measured on the strip's last row), and goes down into its boot, which is painted over its end.
-- Third canvas: I had only extended the bands as straight bars, and two lookers who knew nothing called them "metal
-- poles" and "straps". A leg has a joint. These are a bird's: down and a little back to the joint, which is thicker,
-- then down and a little forward to the foot, narrowing.
clear()
local ink = mix("ink")
-- x of the middle at the fold, half width at the fold, where Kit's cream line runs (from the middle), the joint's y
LEGS = {{x=224.3, h=11.6, seam=3.9, jy=212, top=455}, {x=449.85, h=11.85, seam=-4.1, jy=226, top=455}}
function leg_mid(g, y)
  if y < 40 then return g.x end
  if y < g.jy then local t = (y - 40) / (g.jy - 40); return g.x - 11 * (t * t * (3 - 2 * t)) end
  local t = (y - g.jy) / (g.top - g.jy); return g.x - 11 + 11 * (t * t * (3 - 2 * t))
end
function leg_half(g, y)
  local base = g.h - 1.2 * clamp(y / g.jy, 0, 1) - 2.2 * clamp((y - g.jy) / (g.top - g.jy), 0, 1)
  local knob = 4.3 * math.exp(-((y - g.jy) / 15) ^ 2)
  return base + knob
end
for _, g in ipairs(LEGS) do
  local L, R = {}, {}
  for y = -3, g.top + 12, 6 do
    L[#L + 1] = {leg_mid(g, y) - leg_half(g, y), y}; table.insert(R, 1, {leg_mid(g, y) + leg_half(g, y), y})
  end
  for _, q in ipairs(R) do L[#L + 1] = q end
  g.mask = poly(L)
  lay(g.mask, ink, {w=6, passes=2, length={50, 110}, angle=UP, cov=3.0, jitter=0.04, at={{g.x, 100}, {g.x - 6, 300}}})
end
