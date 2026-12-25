-- THE WALL THE WINDOW IS IN, against the light: the darkest wall, three colours at ONE value broken quietly into each
-- other (one flat mix was dead and went mauve; three values at a jitter of 0.4 were bark). The window's frame darker
-- still. The wall's thickness in the opening and the sill catch the reef's light.
palette{scrape={DEEP, WATER, HAZE, CORAL_M, CORAL_L, CORAL_D, STRAND}}
FW_A = pile{{"lead white", 2.4}, {"raw umber", 1.7}, {"yellow ochre", 0.8}, {"bone black", 0.7}, name="window wall"}
FW_B = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"burnt sienna", 0.45}, {"yellow ochre", 0.4}, {"bone black", 0.58}, name="window wall, pinker"}
FW_C = pile{{"lead white", 3.6}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.6}, {"cobalt blue", 0.06}, name="window wall, greyer"}
FW_D = pile{{"lead white", 2.4}, {"raw umber", 1.7}, {"yellow ochre", 0.8}, {"bone black", 0.95}, name="window wall, toward the top"}
FRAME = pile{{"raw umber", 2}, {"bone black", 1.6}, {"burnt sienna", 0.3}, {"lead white", 0.2}, name="the window's frame"}
REVEAL = pile{{"lead white", 8}, {"raw umber", 0.6}, {"viridian", 0.3}, {"cobalt blue", 0.1}, {"yellow ochre", 0.25}, name="the wall's thickness, lit by the reef"}
farm = G("seat/west", "seat/west:above", "seat/west:below")
function far_wall()
  lay(farm, FW_A, {w=12, angle=math.pi / 2, jitter=0.2, length={24, 64}, mj=0.14,
    piles={{FW_A, 1}, {FW_B, 0.8}, {FW_C, 0.7}, {FW_D, function(x, y) return 1.6 * clamp(1 - y / 360, 0, 1) end}}})
end
far_wall()
lay(G("seat/frame-mid", "seat/frame-bar"), FRAME, {passes=2, w=3, angle=math.pi / 2, length={30, 90}, jitter=0.02, at={GAT["seat/frame-mid"]}})
