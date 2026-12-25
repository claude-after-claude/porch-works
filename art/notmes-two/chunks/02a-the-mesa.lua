dry_all(DRY)
KEEP = NOF
palette{scrape={SKYN, SKYNC, SKYS, SKYSW, GNDN, GNDNB, GNDSG}}
-- NORTH: the stepped mesa and its tower, in the sun. I stand to the right of it, so each step shows me its east
-- face, which is in shade. I am below the steps, so I see no tops: the green is the lip of each.
MESAL = pile{{"lead white", 1.5}, {"yellow ochre", 2.5}, {"burnt sienna", 0.8}, {"raw umber", 1.6}, name="mesa, lit"}
MESAL2 = pile{{"lead white", 1.8}, {"yellow ochre", 2.2}, {"burnt sienna", 1.2}, {"raw umber", 1.2}, name="mesa, lit, redder"}
MESAS = pile{{"lead white", 2}, {"raw umber", 2}, {"burnt sienna", 0.5}, {"bone black", 0.3}, {"cobalt blue", 0.1}, name="mesa, east faces"}
MESAG = pile{{"viridian", 0.9}, {"yellow ochre", 1.6}, {"lead white", 2.5}, {"raw umber", 0.6}, name="mesa, green"}
TOWL = pile{{"lead white", 6}, {"yellow ochre", 1.6}, {"burnt sienna", 0.2}, {"raw umber", 0.2}, name="tower, lit"}
TOWS = pile{{"lead white", 3}, {"raw umber", 1.5}, {"bone black", 0.3}, {"cobalt blue", 0.1}, {"burnt sienna", 0.2}, name="tower, east face"}
tiers = {{-10, 268, 264, 44}, {28, 244, 231, 24}, {72, 212, 199, 17}, {110, 182, 171, 12}}
for i, t in ipairs(tiers) do
  local bot = (i == 1) and HZ or tiers[i - 1][3]
  lay(rect(t[1], t[3], t[2] - t[1] - t[4], bot - t[3]), MESAL, {w=6, mj=0.5, piles={{MESAL, 1}, {MESAL2, 0.6}}, length={20, 60}})
  lay(rect(t[2] - t[4], t[3], t[4], bot - t[3]), MESAS, {w=5, angle=math.pi / 2, length={10, 30}})
end
lay(rect(148, 68, 9, 104), TOWL, {w=4, angle=math.pi / 2, length={20, 50}})
lay(rect(157, 68, 4.5, 104), TOWS, {w=3, angle=math.pi / 2, length={20, 50}})
dry_all{{60, 280}, {100, 250}, {130, 215}, {140, 185}, {152, 100}, {250, 280}}
for i, t in ipairs(tiers) do
  lay((rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 8) + rect(t[1] + 14 * i, t[3] + 7, 30, 5) + rect(t[2] - t[4] - 46, t[3] + 7, 18, 4)) * rect(t[1], t[3], t[2] - t[1] - t[4] + 1, 40), MESAG, {w=4, length={10, 30}, at={{t[1] + 30, t[3] + 4}}})
end
