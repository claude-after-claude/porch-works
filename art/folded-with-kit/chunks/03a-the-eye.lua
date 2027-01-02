-- THE EYE: a zone with a finer field and its own eight mixes, a brush half the width, strokes that go round it.
clear(); dry_all(FUR_AT)
local ex, ey = 563, 402
local EP = {}; for k = 0, 7 do EP[k + 1] = mix("e" .. k) end
local G = F.eye
local function eidx(x, y)
  local row = G.rows[math.floor((y - G.y0) / G.d) + 1]; if not row then return -1 end
  local b = row:byte(math.floor((x - G.x0) / G.d) + 1); if not b then return -1 end
  return b - 97
end
local piles = {}
for k = 0, 7 do piles[#piles + 1] = {EP[k + 1], function(x, y) return (eidx(x, y) == k) and 1 or 0.002 end} end
local Z = ellipse(ex, ey, 31, 28)
if BOX then Z = Z * BOX end
for pass = 1, 3 do
  work(Z, {hand="body", tool={kind="round", width=(pass == 1) and 2.0 or 1.2, lay=2.3}, pile=EP[4], piles=piles, coverage=2.8, clip=true,
           angle=function(x, y) return math.atan(y - ey, x - ex) + math.pi / 2 end, angle_jitter=0.25, length={2, 5}, mix_jitter=0.02, fill=true})
  dry_all({{ex, ey}, {ex - 20, ey}, {ex + 18, ey + 10}})
end
