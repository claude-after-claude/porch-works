-- Caught out a third time. With sky as the only paint I cannot go from large to small: these wedges are
-- solid, so no branch can ever cross them, and five of them from one point make a shuttlecock. The frayed
-- open ends are right, though. While the paint is wet, take sky away: a narrow blade drawn through it
-- down to the ground. Still no dark paint; the branches are where the sky was lifted off.
local function cut(width, pts, p)
  local k = knife{width=width}
  k:scrape(pts, {pressure=p or 1.0})
  k:wipe()
end
-- the tall middle wedge
cut(9, {{477, 566}, {452, 490}, {428, 430}, {393, 398}})
cut(5, {{441, 458}, {450, 400}, {456, 330}}, 0.9)
cut(5, {{371, 334}, {398, 290}, {432, 248}}, 0.9)
-- the wide one to its right
cut(10, {{538, 522}, {596, 424}, {680, 382}, {722, 394}})
cut(6, {{598, 422}, {606, 360}, {612, 296}}, 0.9)
cut(3, {{662, 500}, {644, 468}, {630, 438}}, 0.8)
-- the left one
cut(8, {{350, 642}, {272, 522}, {214, 428}})
cut(4, {{270, 520}, {236, 544}, {203, 562}}, 0.9)
cut(3, {{318, 470}, {300, 420}, {290, 372}}, 0.8)
-- the low right one
cut(7, {{700, 792}, {792, 702}, {852, 618}})
cut(3, {{780, 716}, {826, 716}, {872, 704}}, 0.8)
-- the low left one
cut(3, {{252, 840}, {224, 800}, {198, 768}}, 0.9)
