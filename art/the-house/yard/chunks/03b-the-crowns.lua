-- THE CROWNS: where the leaves are, one dark green; no leaf is drawn, because I don't know what kind of tree it is.
CROWN_D = pile{{"viridian", 1.6}, {"raw umber", 0.9}, {"yellow ochre", 0.9}, {"bone black", 0.6}, {"lead white", 0.5}, name="leaves, turned from the sun"}
CROWN_M = pile{{"viridian", 1.3}, {"yellow ochre", 1.3}, {"lead white", 1.6}, {"raw umber", 0.5}, {"chrome yellow", 0.15}, name="leaves"}
CROWN_L = pile{{"lead white", 5}, {"chrome yellow", 0.45}, {"viridian", 0.7}, {"yellow ochre", 0.7}, name="leaves, in the sun"}
crownm = GALL("^yd/plant%d+%-crown")
function crowns() lay(crownm, CROWN_D, {w=4, angle=0.6, jitter=0.7, length={5, 14}, mj=0.12, piles={{CROWN_D, 1}, {CROWN_M, 0.3}}}) end
dry_all({GAT["yd/plant3-wood"], GAT["yd/fence-n"], GAT["ydfar/beyond"]})
crowns()
