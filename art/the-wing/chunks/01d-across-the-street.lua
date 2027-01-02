-- ACROSS THE STREET, OUR OWN EAVE, THE TREES' THICK WOOD: each piece of each thing inside its own outline (a front,
-- a flank, a roof's plane, glass, a door, a chimney, the soffit, each tree's limbs), small brushes, short strokes
-- along its courses, the mix its place asks for.
-- Rehearsal 1: they shared the sky's family and the sky's long strokes ran across the roofs. Rehearsal 2: one mask
-- for all of it, and every stroke that began on a wall ran on over the door, the glass, the corner: a comb at every
-- upright edge, the posts and corner boards gone. A thing is laid inside its own outline; a thin board is one stroke.
clear(); group_mixes(F.far)
do
  local NP = F.npiece + 1
  local PIECEF = mask(function(x, y) return (gidx(F.piece, x, y) + 0.5) / NP end)
  for k = 1, F.npiece do
    local lo, hi = k / NP, (k + 1) / NP
    local m = PIECEF:map(function(v) return (v > lo and v < hi) and 1 or 0 end)
    pass(m, F.far, F.far.fine, {w=3.0, length={6, 22}, cov=2.6, soft=0.25})
    pass(m, F.far, F.far.finer, {w=1.7, length={4, 12}, cov=2.2, soft=0.15, jitter=0.08})
  end
  dry_all(F.at.far)
end
