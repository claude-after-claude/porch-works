-- the boxes' second coat; then THE RIBBON. It marks the place in the largest box where I stopped reading, and hangs out
-- over the edge. It is the red in this room: whoever reads further may think a different sentence should have come
-- upstairs.
dry_all({GAT["cellar/box0:e"], GAT["cellar/box5:e"], GAT["cellar/box4-paper"]})
boxes()
RIB_L = pile{{"vermilion", 2}, {"yellow ochre", 0.4}, {"raw umber", 0.3}, {"lead white", 0.25}, name="the ribbon, on the paper"}
RIB_D = pile{{"vermilion", 2}, {"raw umber", 0.9}, {"bone black", 0.2}, name="the ribbon, hanging down the box"}
dry_all({GAT["cellar/box4:e"], GAT["cellar/box4-paper"]})
lay(G("cellar/ribbon-in", "cellar/ribbon-top"), RIB_L, {passes=2, w=1.8, angle=math.atan(-74, -34), jitter=0.03, length={5, 14}, at={GAT["cellar/ribbon-in"]}})
lay(G("cellar/ribbon-down"), RIB_D, {passes=2, w=1.8, angle=UP, jitter=0.03, length={5, 14}, at={GAT["cellar/ribbon-down"]}})
