-- At full size the book in the glass was a ragged pale smear with a scratch through it (out/crop2-pane-foot.jpg): the
-- glaze's long strokes ran well past the shape I gave them, because I clipped them to the pane and not to the shape.
-- The smear stays; glass has such things. Over it, the book's two pages given back properly, each clipped to itself,
-- with the gutter left as the gap between them.
wait(6 * 24 * 60)
REFB2 = pile{{"lead white", 8}, {"raw umber", 0.4}, {"yellow ochre", 0.6}, medium=0.86, name="the book in the glass, again"}
local function bmir(s, t, h) return P3(BX + s * bx_ + t * ax, SILL + (h or 0), 2 * ZG - (BZ + s * bz_ + t * az)) end
for _, sg in ipairs{{-PW, -0.007}, {0.007, PW}} do
  local m = poly({bmir(sg[1], PH, 0.02), bmir(sg[2], PH, 0.02), bmir(sg[2], -PH, 0.02), bmir(sg[1], -PH, 0.02)}) * PANE
  work(m, {hand="glaze", pile=REFB2, coverage=1, angle=0, clip=m})
end
