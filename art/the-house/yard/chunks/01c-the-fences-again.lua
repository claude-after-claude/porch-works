-- the fences' second coat, and what the tree throws on them: the top of its crown, on the north fence and round the
-- corner onto the west one
ON_N = pile{{"lead white", 2.0}, {"raw umber", 1.7}, {"burnt sienna", 0.6}, {"bone black", 0.25}, {"yellow ochre", 0.3}, name="the tree's shadow on the north fence"}
ON_W = pile{{"lead white", 2.8}, {"raw umber", 1.6}, {"burnt sienna", 0.6}, {"bone black", 0.2}, {"yellow ochre", 0.4}, name="the tree's shadow on the west fence"}
onn, onw = GALL("^yd/plant%d+%-on%-n"), GALL("^yd/plant%d+%-on%-w")
function on_fences()
  if onn then lay(onn, ON_N, {w=5, angle=UP, jitter=0.05, length={20, 60}, mj=0.04}) end
  if onw then lay(onw, ON_W, {w=5, angle=UP, jitter=0.05, length={20, 60}, mj=0.04}) end
end
dry_all({GAT["yd/fence-n"], GAT["yd/fence-w"]})
fences()
on_fences()
