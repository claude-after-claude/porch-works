-- THE WINDOW WALL, on the right, seen along its length and against the light: in shade, but the sunlit floor throws
-- light back up it, so it is warmer and lighter low down.
EW_A = pile{{"lead white", 3.4}, {"raw umber", 1.4}, {"yellow ochre", 0.6}, {"bone black", 0.5}, name="window wall"}
EW_B = pile{{"lead white", 3.8}, {"raw umber", 1.2}, {"burnt sienna", 0.35}, {"yellow ochre", 0.4}, {"bone black", 0.45}, name="window wall, pinker"}
EW_C = pile{{"lead white", 4.0}, {"raw umber", 1.1}, {"bone black", 0.5}, {"cobalt blue", 0.1}, name="window wall, greyer"}
EW_L = pile{{"lead white", 5.5}, {"yellow ochre", 1.0}, {"raw umber", 0.8}, {"burnt sienna", 0.25}, {"bone black", 0.12}, name="window wall, in the light off the floor"}
eastm = G("studio/east", "studio/east:above", "studio/east:below")
function window_wall()
  local function low(x, y) local V, Z = SIDE(x, y, 4.5); return clamp(1 - (Z - ZS) / 1.3, 0, 1) end
  lay(eastm, EW_A, {w=12, angle=math.pi / 2, jitter=0.2, length={24, 64}, mj=0.12,
    piles={{EW_A, function(x, y) return 1.02 - 0.75 * low(x, y) end}, {EW_B, function(x, y) return 0.8 * (1.02 - 0.75 * low(x, y)) end},
           {EW_C, function(x, y) return 0.7 * (1.02 - 0.75 * low(x, y)) end}, {EW_L, function(x, y) return 0.02 + 1.6 * low(x, y) end}}})
end
window_wall()
