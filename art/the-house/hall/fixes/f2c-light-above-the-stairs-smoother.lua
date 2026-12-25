-- The light above the stairs went on in the far wall's long strokes, each one dip, and came out as a cloud. The whole
-- far wall once more in short strokes with hardly any jitter, the way the lamp's glow on the west wall was laid.
farm = G("hall/north", "hall/north:above")
function far_wall_short()
  work(farm, {hand="body", tool={kind="filbert", width=9, lay=2.2}, pile=FARW,
    piles={{GLOW_W, stair_glow}, {FARW_L, function(x, y) return (1 - stair_glow(x, y)) * (1.1 - x / 800) end}, {FARW, function(x, y) return (1 - stair_glow(x, y)) * (0.1 + x / 800) end}},
    coverage=2.8, clip=true, angle=0, angle_jitter=0.35, length={9, 24}, mix_jitter=0.02, fill=true})
end
dry_all({GAT["hall/north"], {700, 60}, {450, 200}, {760, 120}})
far_wall_short()
