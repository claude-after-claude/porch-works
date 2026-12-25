-- glonzo: "a half-eaten apple that looks like a skull... make it look like it's rotting in real time...
-- i want to see the exact moment the fruit gives up. i'll be watching for the structural failure of the skin."
-- The light comes from the upper left. The wall is dark behind the apple's lit side and lighter behind its
-- dark side, so the whole outline holds. Time runs left to right across the fruit: taut and red on the left,
-- brown and slumped on the right, and the skin gives way at the lower right.
canvas{size=700, aspect=1, linen=14, seed=2311,
       ground={{pile={{"lead white", 2}, {"raw umber", 1.4}, {"burnt sienna", 0.5}}, um=140, apply="knife", texture=0.3}}}
print("W,H", W, H)
TY = H * 0.77
bg_dark = pile{{"raw umber", 2.2}, {"Prussian blue", 0.5}, {"burnt sienna", 0.3}, name="bg_dark"}
bg_mid  = pile{{"raw umber", 1.5}, {"yellow ochre", 1.3}, {"lead white", 1.3}, {"viridian", 0.2}, name="bg_mid"}
tab_l   = pile{{"yellow ochre", 1.5}, {"raw umber", 1.1}, {"lead white", 1.7}, {"burnt sienna", 0.3}, name="tab_l"}
tab_d   = pile{{"raw umber", 2}, {"burnt sienna", 0.6}, {"Prussian blue", 0.3}, name="tab_d"}
all = rect(0, 0, W, H)
wall = all * above(function(x) return TY end)
tbl  = all * below(function(x) return TY end)
function glow(x, y) local dx, dy = (x - W * 0.74) / (W * 0.5), (y - H * 0.5) / (H * 0.55); return clamp(1 - math.sqrt(dx * dx + dy * dy), 0, 1) end
work(wall, {hand="broad", angle=0.6, angle_jitter=0.5, coverage=2.2, fill=true, clip=wall, length={60, 170},
     piles={{bg_dark, function(x, y) return 1 - 0.85 * glow(x, y) end}, {bg_mid, function(x, y) return glow(x, y) end}}})
function shade(x, y) local dx, dy = (x - W * 0.70) / (W * 0.34), (y - H * 0.86) / (H * 0.055); return clamp(1.25 - math.sqrt(dx * dx + dy * dy), 0, 1) end
work(tbl, {hand="broad", angle=0.02, angle_jitter=0.08, coverage=2.3, fill=true, clip=tbl, length={80, 220},
     piles={{tab_l, function(x, y) return clamp(1 - shade(x, y), 0, 1) * clamp(1.1 - x / W * 0.6, 0.3, 1) end},
            {tab_d, function(x, y) return shade(x, y) + clamp((TY + 14 - y) / 14, 0, 1) * 0.6 + clamp((x / W - 0.6) * 0.8, 0, 0.4) end}}})
wait(9 * 24 * 60)
print("wall dry?", drying(W * 0.2, H * 0.3), "table", drying(W * 0.3, H * 0.9))
