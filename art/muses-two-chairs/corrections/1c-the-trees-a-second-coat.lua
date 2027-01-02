-- the dark over the fresh sky came up specked, and the blender dragged sky into the tall tree: one more coat, dry on dry, no blender
dry_all{{800, 150}, {990, 120}, {990, 80}}
lay(TREEM:shrink(0.8), TREES, {w=5, angle=UP, jitter=0.6, mj=0.05, length={8, 24}, cov=2.6, piles={{TREES, function(x, y) return math.max(0.004, clamp((HZ - y) / 60 + 0.2, 0, 1)) end}, {TREES_D, function(x, y) return math.max(0.004, clamp(1 - (HZ - y) / 60, 0, 1)) end}}})
dry_all{{800, 150}, {990, 120}}
