-- CORRECTION on the second build (neon, 12 Dec, of the first: "the stairs climb into a dead stop... the eye climbs
-- the steps and bonks"). The studio's light, which lies on the top steps, also reaches the far wall above them. The
-- whole far wall is laid again with that light in it: a whole plane laid again leaves no seam, a patch does.
FARW = pile{{"lead white", 1.5}, {"bone black", 1.5}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, name="far wall"}
FARW_L = pile{{"lead white", 2.2}, {"bone black", 1.4}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, name="far wall, lighter"}
GLOW_W = pile{{"lead white", 5}, {"yellow ochre", 1.3}, {"raw umber", 0.8}, {"bone black", 0.1}, name="the studio's light on the far wall"}
farm = G("hall/north", "hall/north:above")
function stair_glow(x, y) local U, Z = FAR(x, y, 8)
  local X = 5 + U
  return 0.9 * math.exp(-((X - 7.55) / 0.8) ^ 2 - ((Z - 2.75) / 0.75) ^ 2) end
function far_wall()
  lay(farm, FARW, {w=14, length={40, 110}, jitter=0.08, mj=0.06,
    piles={{GLOW_W, stair_glow}, {FARW_L, function(x, y) return (1 - stair_glow(x, y)) * (1.1 - x / 800) end}, {FARW, function(x, y) return (1 - stair_glow(x, y)) * (0.1 + x / 800) end}}})
end
dry_all({GAT["hall/north"], {700, 60}, {450, 200}})
far_wall()
