-- The rag lifts it. So: the branches that cross the wedges, wiped out of the wet sky. Wide fold twice for
-- a branch, narrow fold once for a twig, a fresh fold each time so it lifts and doesn't smear.
local function lift(w, pts, twice)
  local r = rag{width=w}
  r:wipe(pts, {pressure={1.0, 0.85}})
  if twice then r:refold(); r:wipe(pts, {pressure={1.0, 0.85}}) end
end
-- the tall middle wedge
lift(9, {{477, 566}, {452, 490}, {428, 430}, {393, 398}}, true)
lift(5, {{441, 458}, {450, 400}, {456, 330}, {470, 262}})
lift(5, {{371, 334}, {398, 290}, {432, 248}})
lift(4, {{463, 640}, {440, 600}, {424, 566}})
-- the wide one: two twigs off the branch already lifted
lift(6, {{598, 422}, {606, 360}, {612, 296}}, true)
lift(4, {{662, 500}, {644, 468}, {630, 438}})
lift(4, {{690, 380}, {700, 340}, {728, 306}})
lift(5, {{528, 640}, {560, 590}, {604, 566}})
-- the left one
lift(8, {{350, 642}, {272, 522}, {214, 428}}, true)
lift(5, {{270, 520}, {236, 544}, {203, 562}})
lift(4, {{318, 470}, {300, 420}, {290, 372}})
lift(4, {{240, 470}, {262, 430}, {268, 396}})
-- the low right one
lift(7, {{700, 792}, {792, 702}, {852, 618}}, true)
lift(4, {{780, 716}, {826, 716}, {872, 704}})
lift(4, {{640, 772}, {668, 744}, {706, 722}})
-- the low left one
lift(4, {{252, 840}, {224, 800}, {198, 768}})
