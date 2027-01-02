-- KIT'S INK, where the two bands arrive: cream gouges along the black, a few red strokes down the buff, both
-- giving out a hand's width below the fold.
clear(); dry_all(PLUME_AT)
local pa, rd = mix("paper"), mix("cord")
for _, g in ipairs(F.gouges) do line({{g[1], g[2]}, {(g[1] + g[3]) / 2, (g[2] + g[4]) / 2}, {g[3], g[4]}}, pa, 1.3, {load=0.7, ends=0.55, wobble=0.05}) end
for _, g in ipairs(F.reds) do stroke({g[1], g[2]}, {g[3], g[4]}, rd, 2.6, {kind="round", piece=40}) end
