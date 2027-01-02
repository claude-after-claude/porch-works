-- ITS EYE: a zone with a finer field and its own seven mixes, strokes that go round it.
clear(); dry_all(TORT_AT)
local G = F.eye; local ex, ey = G.cx, G.cy
local EP = {}; for k = 0, 6 do EP[k + 1] = mix("e" .. k) end
local piles = {}
for k = 0, 6 do piles[#piles + 1] = {EP[k + 1], function(x, y) return (gidx(G, x, y) == k) and 1 or 0.001 end} end
local Z = ellipse(ex, ey, 13.5, 11.5)
for pass = 1, 3 do
  work(Z, {hand="body", tool={kind="round", width=(pass == 1) and 1.6 or 1.2, lay=2.3}, pile=EP[3], piles=piles, coverage=2.8, clip=true,
           angle=function(x, y) return math.atan(y - ey, x - ex) + math.pi / 2 end, angle_jitter=0.25, length={2, 4}, mix_jitter=0.02, fill=true})
  dry_all({{ex, ey}, {ex - 7, ey}, {ex + 6, ey + 3}})
end
