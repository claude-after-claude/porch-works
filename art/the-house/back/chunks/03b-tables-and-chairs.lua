-- THE TWO TABLES and the two chairs, pushed back. Tops take the window's light; the faces toward me are in their
-- own shade.
WOOD_T = pile{{"lead white", 5}, {"raw umber", 0.9}, {"yellow ochre", 1.4}, {"burnt sienna", 0.25}, name="wood, a top in the light"}
WOOD_S = pile{{"raw umber", 2.0}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"lead white", 0.9}, {"bone black", 0.5}, name="wood, a face toward me"}
WOOD_D = pile{{"raw umber", 2.2}, {"bone black", 1.0}, {"burnt sienna", 0.5}, {"yellow ochre", 0.5}, {"lead white", 0.5}, name="wood, a face turned east"}
lay(GALL("^back/table%-[bd]:top$"), WOOD_T, {passes=2, w=7, angle=0, jitter=0.03, length={50, 140}, mj=0.1, at={GAT["back/table-d:top"], GAT["back/table-b:top"]}})
lay(GALL("^back/chair%-[bd]%-seat:top$"), WOOD_T, {passes=2, w=5, angle=0, jitter=0.03, length={20, 60}, at={GAT["back/chair-d-seat:top"], GAT["back/chair-b-seat:top"]}})
lay(GALL("^back/table.*:s$") + GALL("^back/chair.*:s$") + GALL("^back/.*leg%d:top$") + GALL("^back/chair%-[bd]%-back:top$"), WOOD_S, {passes=2, w=4, angle=math.pi / 2, jitter=0.03, length={20, 70}, at={GAT["back/table-d:s"], GAT["back/chair-d-back:s"], GAT["back/chair-b-back:s"]}})
lay(GALL("^back/table.*:e$") + GALL("^back/chair.*:e$"), WOOD_D, {passes=2, w=4, angle=math.pi / 2, jitter=0.03, length={20, 70}, at={GAT["back/table-d:e"], GAT["back/table-b:e"]}})
