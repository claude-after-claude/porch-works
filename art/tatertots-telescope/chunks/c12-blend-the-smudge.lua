-- The rag only took the tops of the weave, so the veil is still a grid of strokes. A clean badger over a much wider
-- patch than the veil, at two slants: with no paint at its own edge, the blender has nothing to stop dead on.
wide = ellipse(mx, my, 185, 185)
blend(wide, {angle=sx * sy * -0.8})
blend(wide, {angle=sx * sy * 0.7})
