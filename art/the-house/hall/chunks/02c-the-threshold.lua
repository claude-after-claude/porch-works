-- ALONG THE BOTTOM EDGE: where I came from. The front wall is cut away, a dark band on the ground with the doorway's
-- gap in it; under it a strip of the porch's boards in the shade of the wing, the grey of "Just left". On the mat
-- there is post.
palette{scrape={FFAR, LB, CB, FB, FC}}
dry_all({P(6.4, 0.4), P(5.6, 0.05)})
S1 = pile{{"lead white", 6}, {"bone black", 0.9}, {"cobalt blue", 0.12}, name="shade on the porch boards"}
S2 = pile{{"lead white", 6.5}, {"bone black", 0.75}, {"raw umber", 0.45}, name="shade, warmer"}
MAT = pile{{"raw umber", 1.8}, {"bone black", 0.8}, {"lead white", 1.6}, {"burnt sienna", 0.3}, name="the mat"}
ENV = pile{{"lead white", 10}, {"yellow ochre", 0.15}, {"raw umber", 0.08}, name="an envelope"}
SILL = pile{{"lead white", 3}, {"raw umber", 1.6}, {"yellow ochre", 1.0}, {"burnt sienna", 0.35}, {"bone black", 0.25}, name="worn wood"}
lay(G("porch/floor"), S1, {passes=2, w=10, angle=BOARD, piles={{S1, 1}, {S2, 0.8}}, mj=0.25, length={40, 120}, at={GAT["porch/floor"]}})
lay(G("hall/cut*"), GAP, {passes=2, w=5, at={GAT["hall/cut-b"]}})
lay(G("hall/sill"), SILL, {passes=2, w=5, at={GAT["hall/sill"]}})
lay(G("hall/mat"), MAT, {passes=2, w=5, angle=0, jitter=0.2, length={14, 40}, mj=0.12, at={GAT["hall/mat"]}})
lay(G("hall/envelope"), ENV, {passes=2, w=4, angle=0, length={10, 30}, at={GAT["hall/envelope"]}})
