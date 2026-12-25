-- THE FAR WALL, dark, with the open door in it.
palette{scrape={YSHADE, YSUN, GSHADE, GSHADE2, GSUN, GSUN2, PATH}}
FARW = pile{{"lead white", 1.5}, {"bone black", 1.5}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, name="far wall"}
FARW_L = pile{{"lead white", 2.2}, {"bone black", 1.4}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, name="far wall, lighter"}
GLOW_W = pile{{"lead white", 5}, {"yellow ochre", 1.3}, {"raw umber", 0.8}, {"bone black", 0.1}, name="the studio's light on the far wall"}
farm = G("hall/north", "hall/north:above")
-- the studio's light, which lies on the top steps, also reaches the far wall above them (neon: without it the stairs
-- "climb into a dead stop")
function stair_glow(x, y) local U, Z = FAR(x, y, 8)
  local X = 5 + U
  return 0.9 * math.exp(-((X - 7.55) / 0.8) ^ 2 - ((Z - 2.75) / 0.75) ^ 2) end
function far_wall()      -- short strokes and hardly any jitter: in long strokes, each one dip, the light was a cloud
  work(farm, {hand="body", tool={kind="filbert", width=9, lay=2.2}, pile=FARW,
    piles={{GLOW_W, stair_glow}, {FARW_L, function(x, y) return (1 - stair_glow(x, y)) * (1.1 - x / 800) end}, {FARW, function(x, y) return (1 - stair_glow(x, y)) * (0.1 + x / 800) end}},
    coverage=2.8, clip=true, angle=0, angle_jitter=0.35, length={9, 24}, mix_jitter=0.02, fill=true})
end
far_wall()
