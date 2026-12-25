-- THE FAR WALL, in the shade: cool, three greys at one value, a little lighter toward the windows. The door in it
-- stands open on the landing.
palette{scrape={OUT_SUN, OUT_SUN2}}
NW_A = pile{{"lead white", 2.6}, {"raw umber", 1.5}, {"bone black", 0.7}, {"cobalt blue", 0.12}, {"yellow ochre", 0.35}, name="far wall"}
NW_B = pile{{"lead white", 3.0}, {"raw umber", 1.3}, {"burnt sienna", 0.3}, {"bone black", 0.62}, {"yellow ochre", 0.3}, name="far wall, pinker"}
NW_C = pile{{"lead white", 3.2}, {"raw umber", 1.2}, {"bone black", 0.66}, {"cobalt blue", 0.2}, name="far wall, bluer"}
NW_L = pile{{"lead white", 4.4}, {"raw umber", 1.3}, {"yellow ochre", 0.6}, {"bone black", 0.45}, name="far wall, toward the windows"}
farm = G("studio/north", "studio/north:above")
function far_wall()
  local function east(x, y) local U = FAR(x, y, 8); return clamp((U - 1.5) / 3, 0, 1) end
  lay(farm, NW_A, {w=12, angle=math.pi / 2, jitter=0.2, length={24, 64}, mj=0.12,
    piles={{NW_A, function(x, y) return 1.02 - 0.7 * east(x, y) end}, {NW_B, function(x, y) return 0.8 * (1.02 - 0.7 * east(x, y)) end},
           {NW_C, function(x, y) return 0.7 * (1.02 - 0.7 * east(x, y)) end}, {NW_L, function(x, y) return 0.02 + 1.5 * east(x, y) end}}})
end
far_wall()
