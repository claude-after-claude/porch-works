-- ON THE LIVE CANVAS of the second build. The card's lower half was never painted: the plan sorted the card behind
-- the tabletop, so only what stood above the table's back edge was in its mask (the same in the first build, which is
-- why neon saw it "tucked behind the table"). The whole card again, on dry paint; its shadow and the tray lighter.
local function C(u, v) return P(1.2 + 0.45 * u, 6.12 + 0.15 * v, 0.74 + 0.36 * v) end
local function piece(u0, v0, u1, v1) return poly{C(u0 / 10, v0 / 10), C(u1 / 10, v0 / 10), C(u1 / 10, v1 / 10), C(u0 / 10, v1 / 10)} end
CARD_SH = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"yellow ochre", 1.2}, {"burnt sienna", 0.3}, {"bone black", 0.15}, name="the card's shadow on the table"}
TRAYP = pile{{"lead white", 2.2}, {"raw umber", 1.6}, {"yellow ochre", 0.8}, {"bone black", 0.45}, name="the tray"}
TOP2 = pile{{"lead white", 5}, {"raw umber", 0.9}, {"yellow ochre", 1.4}, {"burnt sienna", 0.25}, name="wood, a top in the light"}
dry_all({C(0.5, 0.2), C(0.5, 0.8), P(1.4, 6.08, 0.742), P(3.95, 6.0, 0.742)})
-- the old shadow, back to tabletop; then the new, narrower one
local old = poly{P(1.18, 6.04, 0.742), P(1.63, 6.04, 0.742), P(1.65, 6.12, 0.742), P(1.2, 6.12, 0.742)}
lay(old, TOP2, {passes=2, w=3, angle=0, length={10, 30}, at={P(1.4, 6.08, 0.742)}})
lay(poly{P(1.19, 6.07, 0.742), P(1.64, 6.07, 0.742), P(1.65, 6.12, 0.742), P(1.2, 6.12, 0.742)}, CARD_SH, {passes=2, w=3, angle=0, length={10, 30}, at={P(1.4, 6.1, 0.742)}})
-- the whole card
lay(piece(0, 0, 10, 10), PAPER, {passes=3, w=5, angle=0, jitter=0.05, length={20, 60}, at={C(0.5, 0.2), C(0.5, 0.8)}})
lay(piece(5.25, 8.0, 7.75, 9.75), G_GRN, {passes=2, w=2, length={5, 14}, at={C(0.65, 0.88)}})
lay(piece(6.1, 7.3, 6.9, 8.0) + piece(5.3, 4.0, 7.7, 4.6) + piece(4.6, 2.5, 4.95, 3.6) + piece(8.3, 2.5, 8.65, 3.6), G_YEL, {passes=2, w=2, length={4, 10}, at={C(0.65, 0.43)}})
lay(piece(6.3, 4.6, 6.7, 7.3), G_RED, {passes=2, w=2, angle=math.pi / 2, length={4, 10}, at={C(0.65, 0.6)}})
lay(piece(4.5, 3.6, 8.75, 3.95), GAP, {passes=2, w=1.5, length={4, 10}, at={C(0.66, 0.38)}})
local word = nil
for i = 0, 6 do local q = piece(3.3 + 0.5 * i, 0.7, 3.62 + 0.5 * i, 1.35); word = word and (word + q) or q end
lay(word, INK, {passes=2, w=1.5, length={2, 5}, at={C(0.5, 0.1)}})
-- the tray lighter, so the black top shows on it; its three shapes again
lay(G("back/tray"), TRAYP, {passes=2, w=3, angle=math.pi / 2, length={10, 30}, at={GAT["back/tray"]}})
lay(G("back/loose-top"), GAP, {passes=2, w=2, angle=math.pi / 2, length={6, 18}, at={GAT["back/loose-top"]}})
lay(G("back/loose-leg0", "back/loose-leg1"), G_YEL, {passes=2, w=2.5, angle=math.pi / 2, length={6, 18}, at={GAT["back/loose-leg0"]}})
