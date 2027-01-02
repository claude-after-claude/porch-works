-- ONE ISLAND, HALF BEHIND EACH. Left: the stepped mesa and its thin square tower. Right: low terraces, and far off
-- on the ground a handful of small grey blocks. The same light on both: from the upper left.
MESAL = pile{{"lead white", 1.5}, {"yellow ochre", 2.5}, {"burnt sienna", 0.8}, {"raw umber", 1.6}, name="mesa, lit"}
MESAL2 = pile{{"lead white", 1.8}, {"yellow ochre", 2.2}, {"burnt sienna", 1.2}, {"raw umber", 1.2}, name="mesa, lit, redder"}
MESAS = pile{{"lead white", 2}, {"raw umber", 2}, {"burnt sienna", 0.5}, {"bone black", 0.3}, {"cobalt blue", 0.1}, name="mesa, faces turned away"}
MESAG = pile{{"viridian", 0.9}, {"yellow ochre", 1.6}, {"lead white", 2.5}, {"raw umber", 0.6}, name="mesa, green"}
TOWL = pile{{"lead white", 6}, {"yellow ochre", 1.6}, {"burnt sienna", 0.2}, {"raw umber", 0.2}, name="tower, lit"}
TOWS = pile{{"lead white", 3}, {"raw umber", 1.5}, {"bone black", 0.3}, {"cobalt blue", 0.1}, {"burnt sienna", 0.2}, name="tower, turned away"}
BLK = pile{{"lead white", 4}, {"bone black", 1.0}, {"cobalt blue", 0.15}, {"raw umber", 0.3}, name="block"}
BLKL = pile{{"lead white", 8}, {"Naples yellow", 0.5}, {"bone black", 0.08}, name="block, lit"}
SHAD = pile{{"viridian", 1}, {"lead white", 2.5}, {"raw umber", 1.0}, {"bone black", 0.5}, {"cobalt blue", 0.15}, name="shadow on the ground"}
local function face(x0, x1, top, bot, side)
  lay(rect(x0, top, x1 - x0 - side, bot - top), MESAL, {w=5, mj=0.5, piles={{MESAL, 1}, {MESAL2, 0.6}}, length={16, 50}})
  if side > 0 then lay(rect(x1 - side, top, side, bot - top), MESAS, {w=4, angle=math.pi / 2, length={8, 24}}) end
end
tiers = {{-10, 206, 204, 34}, {14, 184, 176, 20}, {44, 160, 150, 14}, {70, 136, 128, 10}}
for i, t in ipairs(tiers) do face(t[1], t[2], t[3], (i == 1) and HZ or tiers[i - 1][3], t[4]) end
lay(rect(97, 44, 8, 85), TOWL, {w=4, angle=math.pi / 2, length={20, 50}})
lay(rect(105, 44, 4, 85), TOWS, {w=3, angle=math.pi / 2, length={20, 50}})
-- the terraces: low and long, three heights
terr = {{508, 566, 222, 0}, {566, 640, 212, 0}, {640, 706, 203, 7}, {706, 736, 213, 6}, {736, 792, 225, 8}}
for _, t in ipairs(terr) do face(t[1], t[2], t[3], HZ, t[4]) end
dry_all{{60, 220}, {100, 190}, {120, 160}, {100, 140}, {100, 80}, {540, 230}, {600, 225}, {670, 220}, {760, 230}}
for i, t in ipairs(tiers) do
  lay((rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 7) + rect(t[1] + 14 * i, t[3] + 6, 30, 4) + rect(t[2] - t[4] - 46, t[3] + 6, 18, 3)) * rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 40), MESAG, {w=4, length={10, 30}, at={{t[1] + 30, t[3] + 3}}})
end
for i, t in ipairs(terr) do
  lay((rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 5) + rect(t[1] + 6 * i, t[3] + 4, 20, 3)) * rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 30), MESAG, {w=3, length={10, 30}, at={{t[1] + 20, t[3] + 2}}})
end
-- a dropped handful
blocks = {{884, 251, 8}, {899, 246, 7}, {907, 260, 10}, {925, 250, 8}, {934, 267, 12}, {951, 254, 8}, {958, 276, 13}, {974, 259, 9}, {914, 279, 12}, {984, 247, 7}, {868, 266, 9}}
shm, bm, bl = nil, nil, nil
for _, b in ipairs(blocks) do local x, yb, s = b[1], b[2], b[3]
  local a = rect(x + s, yb - 2.6, 0.9 * s, 2.8); shm = shm and (shm + a) or a
  local c = rect(x, yb - s, s, s); bm = bm and (bm + c) or c
  local d = rect(x, yb - s, s, 0.32 * s) + rect(x, yb - s, 0.28 * s, s); bl = bl and (bl + d) or d
end
lay(shm, SHAD, {w=2.5, length={6, 16}, passes=1})
lay(bm, BLK, {w=3, angle=math.pi / 2, length={4, 10}, at={{934, 258}, {958, 264}}})
lay(bl, BLKL, {w=2, length={3, 8}, at={{934, 256}}})
