-- CORRECTION 1 on the first full size. The two walls were each one flat mix (and the window wall had gone mauve, as
-- umber and black do with white). Both are laid again as three colours at one value broken into each other, warmer.
palette{scrape={BENCH_T, BENCH_F, RED_L, RED_D, PENCIL, GAP, TEAL_L}}
FW_A = pile{{"lead white", 2.4}, {"raw umber", 1.7}, {"yellow ochre", 0.8}, {"bone black", 0.7}, name="window wall"}
FW_B = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"burnt sienna", 0.45}, {"yellow ochre", 0.4}, {"bone black", 0.65}, name="window wall, pinker"}
FW_C = pile{{"lead white", 3.6}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.75}, {"cobalt blue", 0.06}, name="window wall, greyer"}
farm = G("seat/west", "seat/west:above", "seat/west:below")
function far_wall2()
  lay(farm, FW_A, {w=12, angle=math.pi / 2, jitter=0.25, length={24, 64}, mj=0.4,
    piles={{FW_A, 1}, {FW_B, 0.8}, {FW_C, 0.7}, {FARW_D, function(x, y) return 0.9 * clamp(1 - y / 380, 0, 1) end}}})
end
dry_all({GAT["seat/west"], {120, 120}, {700, 150}, {400, 330}})
far_wall2()
