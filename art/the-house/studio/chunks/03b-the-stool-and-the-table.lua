-- THE STOOL, pushed back into the shade between two windows; and the table by the wall, with the palette on it. The
-- first window's sun has one corner of the table.
W_TOP = pile{{"lead white", 3}, {"raw umber", 1.6}, {"yellow ochre", 1}, {"burnt sienna", 0.35}, {"bone black", 0.25}, name="a wooden top in the shade"}
PAL = pile{{"raw umber", 2}, {"burnt sienna", 0.9}, {"bone black", 0.5}, {"lead white", 0.5}, name="the palette"}
dry_all({GAT["studio/stool:top"], GAT["studio/bench:top"]})
lay(GALL("^studio/stool%-leg%d:s"), W_SH, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/stool-leg0:s"]}})
lay(GALL("^studio/stool%-leg%d:w"), W_SHD, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/stool-leg0:w"]}})
lay(G("studio/stool:top"), W_TOP, {passes=2, w=4, angle=BOARD, length={10, 30}, jitter=0.03, at={GAT["studio/stool:top"]}})
lay(G("studio/stool:s"), W_SH, {passes=2, w=3, angle=0, length={10, 30}, at={GAT["studio/stool:s"]}})
lay(G("studio/stool:w"), W_SHD, {passes=2, w=3, angle=BOARD, length={10, 30}, at={GAT["studio/stool:w"]}})
lay(GALL("^studio/bench%-leg%d:s"), W_SH, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/bench-leg0:s"]}})
lay(GALL("^studio/bench%-leg%d:w"), W_SHD, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/bench-leg0:w"]}})
if GP["studio/bench-leg0:top"] then lay(GALL("^studio/bench%-leg%d:top"), W_SH, {passes=2, w=2, angle=0, length={4, 10}, at={GAT["studio/bench-leg0:top"]}}) end
lay(G("studio/bench:top"), W_TOP, {passes=2, w=6, angle=BOARD, length={20, 60}, jitter=0.03, mj=0.1, at={GAT["studio/bench:top"]}})
lay(G("studio/bench-sun0"), SUN_A, {passes=2, w=4, angle=BOARD, length={10, 30}, jitter=0.03, at={GAT["studio/bench-sun0"]}})
lay(G("studio/bench:s"), W_SH, {passes=2, w=3, angle=0, length={20, 60}, at={GAT["studio/bench:s"]}})
lay(G("studio/bench:w"), W_SHD, {passes=2, w=3, angle=BOARD, length={20, 60}, at={GAT["studio/bench:w"]}})
lay(G("studio/palette"), PAL, {passes=2, w=3, angle=0, length={8, 20}, at={GAT["studio/palette"]}})
DABS = {}
for i, mix in ipairs{{{"vermilion", 2}, {"yellow ochre", 0.4}}, {{"chrome yellow", 2}, {"lead white", 1}}, {{"lead white", 5}}, {{"cobalt blue", 2}, {"lead white", 1.5}}, {{"viridian", 2}, {"lead white", 1.2}}} do
  local k = "studio/dab" .. (i - 1)
  if GP[k] then mix.name = "a dab on the palette, " .. i; DABS[#DABS + 1] = pile(mix); lay(G(k), DABS[#DABS], {passes=2, w=2, angle=0, length={3, 8}, at={GAT[k]}}) end
end
