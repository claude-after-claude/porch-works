-- CORRECTION 2. Correction 1 broke three mixes of different values into each other with a mix_jitter of 0.4 and
-- turned both walls into bark: my own note says above 0.2 a quiet plane becomes weather, and that broken colour
-- only works at one value. Laid again: three colours at ONE value, jitter 0.14, one slow darkening toward the top.
FW_A = pile{{"lead white", 2.4}, {"raw umber", 1.7}, {"yellow ochre", 0.8}, {"bone black", 0.7}, name="window wall"}
FW_B = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"burnt sienna", 0.45}, {"yellow ochre", 0.4}, {"bone black", 0.58}, name="window wall, pinker"}
FW_C = pile{{"lead white", 3.6}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.6}, {"cobalt blue", 0.06}, name="window wall, greyer"}
FW_D = pile{{"lead white", 2.4}, {"raw umber", 1.7}, {"yellow ochre", 0.8}, {"bone black", 0.95}, name="window wall, toward the top"}
farm = G("seat/west", "seat/west:above", "seat/west:below")
function far_wall3()
  lay(farm, FW_A, {w=12, angle=math.pi / 2, jitter=0.2, length={24, 64}, mj=0.14,
    piles={{FW_A, 1}, {FW_B, 0.8}, {FW_C, 0.7}, {FW_D, function(x, y) return 1.6 * clamp(1 - y / 360, 0, 1) end}}})
end
dry_all({GAT["seat/west"], {120, 120}, {700, 150}, {400, 330}})
far_wall3()
