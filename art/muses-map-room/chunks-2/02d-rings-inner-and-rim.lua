lay_rings(9, NB - 1)
-- THE WOOD round the sheet: dark, a little lit where the bulb is near; and worn pale along the near edge where arms
-- rest. The worn place goes on while the wood is still wet and the two are blended together: no edge.
woodm = tablem - mapm
WORN = pile{{"lead white", 1.5}, {"raw umber", 2.2}, {"yellow ochre", 0.6}, {"bone black", 1.0}, {"burnt sienna", 0.3}, name="wood, worn"}
local wc = TP(0, -0.80)
function lay_wood() work(woodm, {hand="body", tool={kind="filbert", width=10, lay=2.3}, pile=RIM_D, piles={{RIM_D, 1}, {WOOD_L, function(x, y) return 2.2 * L(x, y) end}},
               coverage=2.8, clip=true, angle=0, angle_jitter=0.15, length={60, 160}, mix_jitter=0.04, fill=true}) end
lay_wood()
dry_all({TP(0, -0.8), TP(0.85, 0), TP(-0.85, 0), TP(0, 0.85)})
lay_wood()
work(ellipse(wc[1], wc[2], 250, 34) * woodm, {hand="body", tool={kind="filbert", width=12, lay=2.3}, pile=WORN, coverage=2.4, clip=true, angle=0, length={80, 200}, mix_jitter=0.02, fill=true})
local wide = ellipse(wc[1], wc[2], 380, 96) * woodm
blend(wide, {angle=0}); blend(wide, {angle=0}); blend(wide, {angle=0})
dry_all({TP(0, -0.8), TP(0.85, 0), TP(-0.85, 0), TP(0, 0.85), {wc[1] - 200, wc[2]}, {wc[1] + 200, wc[2]}})
-- the sheet's thin shadow on the wood, toward me and away from the bulb, and its near edge found
EDGE_SH = pile{{"bone black", 3}, {"raw umber", 1}, name="under the sheet's edge"}
local es = brush{kind="round", width=3, point=0.4, lay=2}
for _, e in ipairs{{SH(-SHW, -SHH, -0.002), SH(0, -SHH - 0.006, -0.002), SH(SHW, -SHH, -0.002)}, {SH(-SHW - 0.004, -SHH, -0.002), SH(-SHW - 0.006, 0, -0.002), SH(-SHW - 0.004, SHH, -0.002)}, {SH(SHW + 0.004, -SHH, -0.002), SH(SHW + 0.006, 0, -0.002), SH(SHW + 0.004, SHH, -0.002)}} do
  es:reload(EDGE_SH, 0.8); es:stroke(e, {pressure=0.35, clip=woodm})
end
