-- the rail the hooks are screwed to: a shade under the wall's own tone, lost toward me where the wall is as dark.
-- (Thin streaks of light in the worn band were chalk marks at full size. The sheen is in the wall's own lay-in.)
dry_all({{800, 500}, {620, 520}, {700, 420}, {560, 600}})
palette{scrape={F1, F2, F3, F4, SKY, SKY_G, REVEAL, CURTAIN_D, GROUT}}
RAIL = pile{{"bone black", 2.4}, {"viridian", 0.9}, {"raw umber", 1.2}, {"lead white", 0.5}}
local zs = {}
for z = 0.9, 2.86, 0.14 do zs[#zs + 1] = z end
for i = 1, #zs - 1 do
  local rb = brush{kind="flat", width=math.max(3, 0.05 * SC(XR, zs[i]))}
  rb:reload(RAIL, 0.9); rb:stroke({P3(XR, 1.495, zs[i] - 0.01), P3(XR, 1.495, zs[i + 1] + 0.01)}, {pressure=0.7, ramps={0.01, 0.01}})
end
