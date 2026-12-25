-- THE GAME, as it was left. On the describer's table the picture, propped, and the letter written from it. On the
-- builder's the board, with the shade, the bulb, the stem and the foot down, and the tabletop and the two legs not
-- yet. On the wall, past rounds, pinned.
palette{scrape={SCR_L, SCR_D, WOOD_T, WOOD_S, WOOD_D, FDARK, DAY_A}}
dry_all({GAT["back/table-d:top"], GAT["back/table-b:top"], GAT["back/pinboard"]})
PAPER = pile{{"lead white", 10}, {"yellow ochre", 0.15}, {"raw umber", 0.06}, name="paper"}
INK = pile{{"lead white", 3}, {"bone black", 1}, {"cobalt blue", 0.2}, name="writing, from here"}
G_RED = pile{{"vermilion", 2}, {"yellow ochre", 0.4}, {"lead white", 0.2}, name="the game's red"}
G_YEL = pile{{"chrome yellow", 1.2}, {"yellow ochre", 1.0}, {"lead white", 1.2}, name="the game's yellow"}
G_GRN = pile{{"viridian", 1.2}, {"chrome yellow", 0.35}, {"lead white", 1.6}, {"yellow ochre", 0.3}, name="the game's green"}
-- under the propped card, its shadow on the wood: it stands on the table, not behind it
CARD_SH = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"yellow ochre", 1.2}, {"burnt sienna", 0.3}, {"bone black", 0.15}, name="the card's shadow on the table"}
TRAYP = pile{{"lead white", 2.2}, {"raw umber", 1.6}, {"yellow ochre", 0.8}, {"bone black", 0.45}, name="the tray"}
lay(G("back/card-shadow"), CARD_SH, {passes=2, w=3, angle=0, length={10, 30}, at={GAT["back/card-shadow"]}})
lay(G("back/tray"), TRAYP, {passes=2, w=3, angle=math.pi / 2, length={10, 30}, at={GAT["back/tray"]}})
lay(G("back/board", "back/sheet", "back/sheet-b", "back/card"), PAPER, {passes=2, w=5, angle=0, jitter=0.05, length={20, 60}, at={GAT["back/board"], GAT["back/sheet"], GAT["back/sheet-b"], GAT["back/card"]}})
-- the letter's lines, on the describer's copy and on the builder's: the builder has the words and nothing else
local lines = nil
for _, x0 in ipairs{0.9, 2.95} do
  for k = 0, 4 do
    local y = 5.78 + 0.055 * k
    local r = ribbon({P(x0 + 0.004 * k, y + 0.02, 0.742), P(x0 + 0.2 + 0.004 * k - (k == 4 and 0.09 or 0), y, 0.742)}, 0.9)
    lines = lines and (lines + r) or r
  end
end
lay(lines, INK, {passes=2, w=1.5, angle=0, length={6, 16}, at={P(1.0, 5.9, 0.742), P(3.05, 5.9, 0.742)}})
-- the board's pieces, flat colours
lay(G("back/piece-shade"), G_GRN, {passes=2, w=3, angle=0, length={8, 24}, at={GAT["back/piece-shade"]}})
lay(G("back/piece-bulb", "back/piece-foot", "back/loose-leg0", "back/loose-leg1"), G_YEL, {passes=2, w=2.5, angle=0, length={6, 18}, at={GAT["back/piece-foot"]}})
lay(G("back/piece-stem"), G_RED, {passes=2, w=2.5, angle=math.pi / 2, length={6, 18}, at={GAT["back/piece-stem"]}})
lay(G("back/loose-top"), GAP, {passes=2, w=2, angle=0, length={6, 18}, at={GAT["back/loose-top"]}})
-- the picture on the card: the whole lamp, small. A point on the card by (u across, v up), both 0..1.
local function C(u, v) return P(1.2 + 0.45 * u, 6.12 + 0.15 * v, 0.74 + 0.36 * v) end
local function piece(u0, v0, u1, v1) return poly{C(u0 / 10, v0 / 10), C(u1 / 10, v0 / 10), C(u1 / 10, v1 / 10), C(u0 / 10, v1 / 10)} end
dry_all({GAT["back/card"]})
lay(piece(5.25, 8.0, 7.75, 9.75), G_GRN, {passes=2, w=2, length={5, 14}, at={C(0.65, 0.88)}})
lay(piece(6.1, 7.3, 6.9, 8.0) + piece(5.3, 4.0, 7.7, 4.6) + piece(4.6, 2.5, 4.95, 3.6) + piece(8.3, 2.5, 8.65, 3.6), G_YEL, {passes=2, w=2, length={4, 10}, at={C(0.65, 0.43)}})
lay(piece(6.3, 4.6, 6.7, 7.3), G_RED, {passes=2, w=2, angle=math.pi / 2, length={4, 10}, at={C(0.65, 0.6)}})
lay(piece(4.5, 3.6, 8.75, 3.95), GAP, {passes=2, w=1.5, length={4, 10}, at={C(0.66, 0.38)}})
-- the picture's word, on the card's lower edge: seven letters, too small to read from here
local word = nil
for i = 0, 6 do local q = piece(3.3 + 0.5 * i, 0.7, 3.62 + 0.5 * i, 1.35); word = word and (word + q) or q end
lay(word, INK, {passes=2, w=1.5, length={2, 5}, at={C(0.5, 0.1)}})
-- past rounds on the pinboard: ten small sheets in two rows. Each shows a pair: the picture, and beside it what was
-- built from the letter, a little off (and now and then not off at all)
local sheets, marks_r, marks_y, marks_g, marks_k = nil, nil, nil, nil, nil
local function add(a, m) return a and (a + m) or m end
for row = 0, 1 do for k = 0, 4 do
  local y0, z0 = 5.14 + 0.45 * k, 1.02 + 0.44 * row
  local function W(dy, dz) return P(0.001, y0 + dy, z0 + dz) end
  sheets = add(sheets, poly{W(0, 0), W(0.3, 0), W(0.3, 0.34), W(0, 0.34)})
  local i = row * 5 + k
  local function mark(dy, dz, w, h) return poly{W(dy, dz), W(dy + w, dz), W(dy + w, dz + h), W(dy, dz + h)} end
  local off = 0.03 * ((i % 3) - 1)
  local head = mark(0.035, 0.2, 0.09, 0.07) + mark(0.175 + off, 0.2 - 0.6 * off, 0.09, 0.07)
  if i % 3 == 0 then marks_g = add(marks_g, head) elseif i % 3 == 1 then marks_r = add(marks_r, head) else marks_y = add(marks_y, head) end
  marks_k = add(marks_k, mark(0.07, 0.07, 0.02, 0.13) + mark(0.21 + off, 0.07, 0.02, 0.13 - 0.6 * off))
end end
lay(sheets, PAPER, {passes=2, w=3, angle=math.pi / 2, length={8, 22}, at={P(0.001, 5.3, 1.2), P(0.001, 7.0, 1.6)}})
lay(marks_r, G_RED, {passes=2, w=1.5, length={3, 8}, at={P(0.001, 5.22, 1.1)}})
lay(marks_y, G_YEL, {passes=2, w=1.5, length={3, 8}, at={P(0.001, 5.3, 1.22)}})
lay(marks_g, G_GRN, {passes=2, w=1.5, length={3, 8}, at={P(0.001, 5.22, 1.24)}})
lay(marks_k, GAP, {passes=2, w=1.5, length={3, 8}, at={P(0.001, 5.78, 1.1)}})
