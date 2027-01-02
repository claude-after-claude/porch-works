-- THE LAMP: what it stands on, a dark solid whose top the lamp finds; its stem; then the shade.
-- (A glowing disc there was read twice as a sun through a window. A shade on a stem on a piece of furniture is a lamp.
-- Until the ninth canvas each was one flat shape in one mix, cut clean, and a cold eye named them first among the
-- places that look like vector graphics, twice: "a flat, solid pale-cream trapezoid with crisp, ruled straight
-- edges". Now the shade is a warm body with a soft edge and the light itself low in its middle, the lightest paint
-- in the picture; and the table has a top.)
clear()
lay((poly(F.table) + poly(F.stem)) * WARMM, mix("tabled"), {w=2.2, passes=2, length={4, 12}, angle=0, cov=3.0})
do
  local a, b = F.table[1], F.table[2]                                   -- its top edge, left to right
  local top = poly({{a[1], a[2] - 0.6}, {b[1], b[2] - 0.6}, {b[1], b[2] + 1.6}, {a[1], a[2] + 1.6}}):soften(0.6)
  lay(top * WARMM, mix("winl"), {w=1.6, passes=1, length={4, 10}, angle=0, cov=2.0})
end
dry_all({{F.lamp[1], F.lamp[2] + 50}})
lay(poly(F.shade):soften(1.5) * WARMM, mix("lampw"), {w=2.0, passes=2, length={3, 8}, angle=UP, cov=3.0})
lay(ellipse(F.lamp[1], F.lamp[2] + 2.5, 8.0, 7.0):soften(2.4) * WARMM, mix("lamp"), {w=1.6, passes=2, length={3, 6}, angle=UP, cov=2.6})
dry_all({{F.lamp[1], F.lamp[2]}})
