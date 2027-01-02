ORL = pile{{"lead white", 3}, {"chrome yellow", 0.5}, {"vermilion", 0.25}, {"yellow ochre", 1.5}, name="orange, lit"}
ORM = pile{{"vermilion", 0.8}, {"chrome yellow", 0.4}, {"burnt sienna", 0.8}, {"yellow ochre", 2}, {"lead white", 0.5}, name="orange, turning"}
ORS = pile{{"burnt sienna", 2}, {"vermilion", 0.3}, {"raw umber", 0.8}, {"bone black", 0.15}, name="orange, shade"}
function head(i) local cx = CXS[i]
  local function t(x, y) return 0.75 * (x - cx) / 96 + 0.9 * ((y - 236) / 229 - 0.45) end      -- grows down and to the right, away from the light
  lay(HEAD[i], ORM, {w=8, angle=math.pi / 2 + 0.25, length={25, 70}, mj=0.08, passes=1, piles={
    {ORL, function(x, y) return clamp((0.2 - t(x, y)) / 0.4, 0, 1) end},
    {ORM, function(x, y) return clamp(1 - math.abs(t(x, y) - 0.42) / 0.42, 0, 1) end},
    {ORS, function(x, y) return clamp((t(x, y) - 0.8) / 0.22, 0, 1) end}}})
end
HD = {{CXL - 40, 300}, {CXL + 50, 400}, {CXL, 440}, {CXR - 40, 300}, {CXR + 50, 400}, {CXR, 440}}
dry_all{{CXL, 470}, {CXR, 470}, {CXL + 60, 462}, {CXR + 60, 462}}
head(1); head(2)
dry_all(HD)
head(1); head(2)
dry_all(HD)
