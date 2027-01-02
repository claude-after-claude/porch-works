-- Through the west wall's two doorways, the rooms beyond, which have windows and are lighter than the hall; and the
-- wall's own thickness in each doorway, in their light.
BOARD = math.atan(-124, 52)
lay(G("seat/floor", "back/floor"), ROOM_F, {passes=2, w=6, angle=BOARD, at={GAT["seat/floor"], GAT["back/floor"]}})
lay(G("seat/north*", "back/north*"), ROOM_W, {passes=2, w=6, angle=math.pi / 2, at={GAT["seat/north"]}})
lay(G("hall/west:reveal*"), REVEAL, {passes=2, w=4, angle=math.pi / 2, length={40, 120}, jitter=0.02, at={GAT["hall/west:reveal0b"]}})
if GP["hall/west:sill1"] then lay(G("hall/west:sill*"), ROOM_F, {passes=2, w=4, angle=BOARD, at={GAT["hall/west:sill1"]}}) end
