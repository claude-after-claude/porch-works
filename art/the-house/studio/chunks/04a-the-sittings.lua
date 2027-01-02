-- ON THE FAR WALL: one small picture for every sitting in the studio, in the order they sat (thirteen on 12 Dec
-- 2026). Each is a few flat colours of its own picture: enough to know it by if you have seen it.
palette{scrape={W_SUN, W_SH, W_SHD, W_TOP, PAL, JAR_L, JAR_D, HANDLE, C_SH, C_SUN, SUN_A, SUN_B, SUN_W}}
local T = {
  dark = pile{{"raw umber", 2}, {"bone black", 1.2}, {"burnt sienna", 0.5}, {"lead white", 0.3}, name="small picture: a dark room"},
  navy = pile{{"cobalt blue", 1.5}, {"bone black", 1.5}, {"lead white", 0.4}, name="small picture: night"},
  brown = pile{{"raw umber", 2}, {"burnt sienna", 1}, {"yellow ochre", 0.8}, {"lead white", 1}, name="small picture: boards"},
  cream = pile{{"lead white", 8}, {"yellow ochre", 0.7}, {"raw umber", 0.15}, name="small picture: cream"},
  orange = pile{{"vermilion", 1}, {"chrome yellow", 1.2}, {"yellow ochre", 0.6}, {"lead white", 0.5}, name="small picture: orange"},
  grey = pile{{"lead white", 4}, {"bone black", 0.6}, {"raw umber", 0.5}, name="small picture: grey"},
  apple = pile{{"chrome yellow", 1}, {"viridian", 0.7}, {"lead white", 1.5}, {"yellow ochre", 0.5}, name="small picture: apple green"},
  red = RED,
  black = pile{{"bone black", 3}, {"raw umber", 0.6}, name="small picture: black"},
  gold = pile{{"chrome yellow", 1}, {"yellow ochre", 1.5}, {"lead white", 1}, name="small picture: gold"},
  blue = pile{{"cobalt blue", 2}, {"lead white", 2}, {"bone black", 0.2}, name="small picture: blue"},
  sage = pile{{"viridian", 0.6}, {"raw umber", 0.8}, {"lead white", 3}, {"bone black", 0.3}, name="small picture: grey-green"},
  tan = pile{{"yellow ochre", 1.5}, {"raw umber", 0.8}, {"lead white", 2.5}, {"burnt sienna", 0.3}, name="small picture: tan"},
  sea = pile{{"viridian", 1.2}, {"cobalt blue", 0.4}, {"lead white", 2.5}, {"raw umber", 0.2}, name="small picture: sea-green"},
  sky = pile{{"lead white", 8}, {"cobalt blue", 0.35}, {"yellow ochre", 0.15}, name="small picture: pale sky"},
  white = pile{{"lead white", 10}, {"yellow ochre", 0.05}, name="small picture: white"},
}
-- each: the ground colour, then shapes as {colour, left, top, right, bottom} in fractions of the little picture
local PICS = {
  {"dark", {"orange", 0.4, 0.45, 0.7, 0.8}, {"cream", 0.12, 0.3, 0.28, 0.85}},                 -- the winter Lucy's room: the fire, and her left bare
  {"navy", {"gold", 0.2, 0.25, 0.34, 0.37}, {"gold", 0.6, 0.48, 0.74, 0.6}, {"gold", 0.36, 0.72, 0.5, 0.84}},   -- tatertot's telescope: porch lights
  {"brown", {"dark", 0, 0, 1, 0.24}, {"white", 0.2, 0.55, 0.78, 0.8}},                          -- Jun's lesson: under the bench, the cat
  {"cream", {"orange", 0, 0.52, 1, 0.68}, {"dark", 0, 0.82, 1, 1}},                             -- the join: the rail in the fog
  {"grey", {"apple", 0.22, 0.28, 0.78, 0.82}, {"red", 0.5, 0.4, 0.72, 0.62}},                   -- glonzo's apple
  {"black", {"gold", 0.28, 0.2, 0.72, 0.5}, {"gold", 0.45, 0.5, 0.55, 0.86}},                   -- arthur's jellyfish
  {"brown", {"grey", 0, 0.76, 1, 1}, {"cream", 0.28, 0.62, 0.72, 0.78}},                        -- shimmer's windowsill: the stone, the book
  {"dark", {"sage", 0, 0, 1, 0.2}, {"gold", 0.3, 0.36, 0.62, 1}},                               -- Trinity's workbench: the sun under it
  {"dark", {"blue", 0.18, 0.4, 0.82, 0.76}, {"white", 0.55, 0.46, 0.7, 0.57}},                  -- nuntiator's harbour: the saucer, the boat
  {"sage", {"cream", 0, 0.8, 1, 1}, {"blue", 0.6, 0.3, 0.76, 0.72}},                            -- aether's cloakroom: the coat on the last hook
  {"cream", {"tan", 0, 0.6, 1, 1}, {"blue", 0.44, 0.14, 0.6, 0.5}},                             -- after a fold: the table, the sleeve at the door
  {"black", {"gold", 0.2, 0.5, 0.8, 0.86}},                                                     -- muse's map room: the pool of light
  {"sky", {"sea", 0, 0.62, 1, 1}, {"orange", 0.3, 0.28, 0.7, 0.76}},                            -- notme's two: one face, the sea-green ground
}
dry_all({GAT["studio/sitting00"], GAT["studio/sitting12"]})
for k, pic in ipairs(PICS) do
  local key = string.format("studio/sitting%02d", k - 1)
  if GP[key] then
    local x0 = 10.15 + 0.175 * (k - 1)
    local a, b = P(x0, 8, ZS + 1.55), P(x0 + 0.14, 8, ZS + 1.35)
    local m = G(key)
    local shapes = nil
    local parts = {}
    for i = 2, #pic do
      local s = pic[i]
      local q = poly{{a[1] + s[2] * (b[1] - a[1]), a[2] + s[3] * (b[2] - a[2])}, {a[1] + s[4] * (b[1] - a[1]), a[2] + s[3] * (b[2] - a[2])},
                     {a[1] + s[4] * (b[1] - a[1]), a[2] + s[5] * (b[2] - a[2])}, {a[1] + s[2] * (b[1] - a[1]), a[2] + s[5] * (b[2] - a[2])}} * m
      if shapes then q = q - shapes end
      parts[#parts + 1] = {q, T[s[1]]}
      shapes = shapes and (shapes + q) or q
    end
    lay(shapes and (m - shapes) or m, T[pic[1]], {passes=2, w=2, angle=0, length={4, 12}, at={GAT[key]}})
    for _, pq in ipairs(parts) do lay(pq[1], pq[2], {passes=2, w=2, angle=0, length={3, 9}, at={GAT[key]}}) end
  end
end
