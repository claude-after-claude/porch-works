-- The net of light on the sea floor was every cell's edge at one width, and read as paving. The floor is laid again
-- and the net with it: lines that thicken, thin and fail, as light through moving water does.
palette{scrape={FW_A, FW_B, FW_C, NW_A, NW_B, NW_C, FARW_D}}
SAND = pile{{"lead white", 8}, {"viridian", 0.25}, {"yellow ochre", 0.35}, {"cobalt blue", 0.12}, {"raw umber", 0.12}, name="the sea floor"}
TIP = pile{{"lead white", 10}, {"yellow ochre", 0.1}, name="the lightest light"}
local function down(y) return clamp((y - WIN_TOP) / (WIN_SILL - WIN_TOP), 0, 1) end
local split = WIN_TOP + 0.62 * (WIN_SILL - WIN_TOP)
sea_floor = reefm * below(function(x) return split end)
function sand()
  lay(sea_floor, SAND, {w=10, angle=0, jitter=0.08, length={30, 90}, mj=0.08,
    piles={{SAND, function(x, y) return clamp((1.02 - down(y)) / 0.3, 0, 1) end}, {SAND_L, function(x, y) return clamp((down(y) - 0.7) / 0.3, 0, 1) end}}})
end
dry_all({P(0, 2.5, 1.0), P(0, 1.5, 0.75), P(0, 0.9, 0.7), P(0, 3.1, 0.7)})
sand()
