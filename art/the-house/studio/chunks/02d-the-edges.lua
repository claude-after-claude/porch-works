-- ROUND THE ROOM: the walls where they are cut, dark bands on the floor, with a gap where the stairs arrive. Beyond
-- the south end nothing is built: the dark, and one joist.
palette{scrape={FA, FB, FC, FNEAR, FWARM}}
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="a cut wall"}
VOID = pile{{"bone black", 3}, {"raw umber", 1.6}, {"lead white", 0.35}, {"cobalt blue", 0.15}, name="the dark under the wing"}
JOISTP = pile{{"raw umber", 2}, {"yellow ochre", 1}, {"lead white", 1.1}, {"bone black", 0.5}, {"burnt sienna", 0.3}, name="a joist"}
if GP["studio/void"] then lay(G("studio/void"), VOID, {passes=2, w=8, angle=0, length={40, 120}, at={GAT["studio/void"]}}) end
lay(GALL("^studio/cut"), GAP, {passes=2, w=5, angle=0, at={GAT["studio/cut-s"], GAT["studio/cut-w-a"]}})
if GP["studio/joist0"] then lay(GALL("^studio/joist"), JOISTP, {passes=2, w=4, angle=0, length={60, 160}, jitter=0.01, at={GAT["studio/joist0"]}}) end
