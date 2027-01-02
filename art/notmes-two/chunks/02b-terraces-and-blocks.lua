palette{scrape={MESAL, MESAL2, MESAS, MESAG, TOWL, TOWS}}
-- SOUTH: low terraces, seen from their shaded side, a lit lip along each top; and the grey blocks on the ground,
-- each with a long shadow coming left and toward me.
TERR = pile{{"lead white", 3}, {"raw umber", 1.6}, {"bone black", 0.6}, {"cobalt blue", 0.15}, name="terraces, shade"}
TERR2 = pile{{"lead white", 3}, {"raw umber", 1.9}, {"bone black", 0.45}, {"burnt sienna", 0.3}, name="terraces, shade, browner"}
LIP = pile{{"lead white", 8}, {"Naples yellow", 0.8}, {"yellow ochre", 0.4}, name="lit lip"}
BLK = pile{{"lead white", 4}, {"bone black", 1.0}, {"cobalt blue", 0.15}, {"raw umber", 0.3}, name="block, shade face"}
BLKL = pile{{"lead white", 8}, {"Naples yellow", 0.5}, {"bone black", 0.08}, name="block, lit"}
SHAD = pile{{"viridian", 1}, {"lead white", 2.5}, {"raw umber", 1.0}, {"bone black", 0.5}, {"cobalt blue", 0.15}, name="shadow on the ground"}
terr = {{688, 279}, {742, 271}, {770, 262}, {846, 262}, {868, 247}, {930, 247}, {944, 239}, {1010, 239}}
tp = {{688, HZ + 1}}
for i = 1, #terr do tp[#tp + 1] = terr[i] end
tp[#tp + 1] = {1010, HZ + 1}
-- stepped: square the profile
sq = {{688, HZ + 1}, {688, 279}, {742, 279}, {742, 271}, {770, 271}, {770, 262}, {868, 262}, {868, 247}, {944, 247}, {944, 239}, {1010, 239}, {1010, HZ + 1}}
terrm = poly(sq) * RP
lay(terrm, TERR, {w=6, mj=0.5, piles={{TERR, 1}, {TERR2, 0.7}}, length={20, 70}})
lay(rect(600, HZ, 400, 4) * RP, SHAD, {w=3, length={30, 80}})
function PS(X, d, up) return {CXS + F * X / d, HZ + F * (1.5 - (up or 0)) / d} end
blocks = {{-1.9, 14, 0.5}, {-3.4, 22, 0.6}, {-1.3, 7.2, 0.45}, {2.4, 16, 0.5}, {2.2, 9.5, 0.5}, {7, 26, 0.7}, {1.75, 5.6, 0.45}, {-6, 40, 0.8}, {5.4, 46, 0.9}}
shm = nil
for _, b in ipairs(blocks) do local X, d, s = b[1], b[2], b[3]
  local m = poly{PS(X, d), PS(X + s, d), PS(X + s - 4.33 * s, d - 1.79 * s), PS(X - 4.33 * s, d - 1.79 * s)} + poly{PS(X, d), PS(X, d + s), PS(X - 4.33 * s, d + s - 1.79 * s), PS(X - 4.33 * s, d - 1.79 * s)}
  shm = shm and (shm + m) or m
end
lay(shm * gndSm, SHAD, {w=6, angle=-0.25, length={30, 90}, mj=0.2, at={{560, 520}}})
for _, b in ipairs(blocks) do local X, d, s = b[1], b[2], b[3]
  local a, c = PS(X, d), PS(X + s, d); local ta, tc = PS(X, d, s), PS(X + s, d, s); local ba, bc = PS(X, d + s, s), PS(X + s, d + s, s)
  lay(poly{a, c, tc, ta}, BLK, {w=math.max(3, (c[1] - a[1]) / 5), angle=math.pi / 2, length={8, 40}})
  b.top = poly{ta, tc, bc, ba}
  if X + s < 0 then local fa, fta = PS(X + s, d + s), PS(X + s, d + s, s); b.side = poly{c, fa, fta, tc} end
end
dry_all{{560, 520}, {940, 500}, {900, 280}, {720, 290}}
for _, b in ipairs(blocks) do
  lay(b.top, BLKL, {w=3, length={6, 30}}); if b.side then lay(b.side, BLKL, {w=3, angle=math.pi / 2, length={6, 30}}) end
end
lipm = rect(688, 278, 55, 2.6) + rect(742, 270, 29, 2.6) + rect(770, 261, 99, 2.6) + rect(868, 246, 77, 2.6) + rect(944, 238, 60, 2.6)
lay(lipm * RP, LIP, {w=3, length={20, 60}, at={{900, 247}}})
lay(lipm * RP, LIP, {w=3, length={20, 60}, passes=1})
