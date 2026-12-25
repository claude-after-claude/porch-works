dry_all(DRY)
sky_and_ground()
dry_all(DRY)
KEEP = NOF
-- a few white clouds, flat underneath, the same sort over both halves but not the same clouds
CLOUD = pile{{"lead white", 10}, {"Naples yellow", 0.08}, name="cloud"}
CLOUDS = pile{{"lead white", 10}, {"vermilion", 0.04}, {"cobalt blue", 0.1}, {"raw umber", 0.08}, name="cloud, underneath"}
function cloud(x, y, k) local base = rect(x - 80 * k, y - 60 * k, 160 * k, 60 * k)
  return (ellipse(x - 30 * k, y - 4 * k, 26 * k, 15 * k) + ellipse(x, y - 12 * k, 30 * k, 22 * k) + ellipse(x + 30 * k, y - 5 * k, 28 * k, 16 * k) + ellipse(x + 8 * k, y, 46 * k, 9 * k)) * base end
clouds = {{350, 118, 1.0}, {196, 66, 0.6}, {600, 84, 0.9}, {912, 138, 0.75}, {800, 42, 0.5}}
cl = nil
for _, c in ipairs(clouds) do local m = cloud(c[1], c[2], c[3]); cl = cl and (cl + m) or m end
cl = cl * BOTH
lay(cl, CLOUDS, {w=6, passes=1, length={15, 50}})
