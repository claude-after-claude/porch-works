-- WHAT THE PLANTS THROW: the tree's whole shape lying on the grass toward the fence corner, the two shrubs', and a
-- thin one from every weed and straw. Lighter than the house's shadow: there is more sky over an open crown.
T_SH = pile{{"lead white", 3.4}, {"viridian", 0.9}, {"yellow ochre", 0.9}, {"raw umber", 0.5}, {"bone black", 0.2}, name="a plant's shadow on the grass"}
T_SH_B = pile{{"lead white", 3.2}, {"viridian", 0.9}, {"cobalt blue", 0.2}, {"yellow ochre", 0.6}, {"raw umber", 0.5}, {"bone black", 0.2}, name="a plant's shadow, bluer"}
plantsh = GALL("^yd/plant%d+%-shadow")
local low = nil
for _, pl in ipairs(LOW) do
  for _, st in ipairs(pl.stems) do local m = ribbon(st.shadow, math.max(1.5, st.w)); low = low and (low + m) or m end
  for _, lf in ipairs(pl.leaves) do local m = poly(lf.shadow, true); low = low and (low + m) or m end
end
plantsh = plantsh + low * sunm
function plant_shadows() lay(plantsh, T_SH, {w=5, angle=UP, jitter=0.22, length={10, 30}, mj=0.06, piles={{T_SH, 1}, {T_SH_B, 0.6}}}) end
dry_all({GAT["yd/sun"], GAT["yd/house-shade"]})
plant_shadows()
