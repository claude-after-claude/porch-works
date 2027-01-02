-- Caught out at once: the first piece of sky is a pebble. Sky between branches has corners, where two
-- branches part. The pebble stays. From here the scraps have corners ("c"), and each new one is placed by
-- looking at the dark its neighbours leave.
local hi = function(x, y) return clamp(1 - y / 1250, 0, 1) ^ 1.2 end
local lo = function(x, y) return 1 - clamp(1 - y / 1250, 0, 1) ^ 1.2 end
function scrap(pts, amount)
  N = N + 1
  pts.closed = true; pts.char = "firm"; pts.amount = amount or 0.7; pts.seed = 100 + N
  local m = outline(pts):mask()
  work(m, {hand="body", angle=0.1 + 0.5 * math.sin(N * 1.7), angle_jitter=0.3, coverage=3.0, fill=true, clip=true,
           length={20, 70}, piles={{sky_hi, hi}, {sky_lo, lo}}})
  return m
end
scrap{{388, 452, "c"}, {470, 448, "c"}, {455, 290, "c"}, {332, 320, "c"}}
scrap{{492, 448, "c"}, {572, 444, "c"}, {640, 300, "c"}, {478, 286, "c"}}
scrap{{610, 600, "c"}, {700, 330, "c"}, {790, 420}, {760, 560, "c"}, {680, 640, "c"}}
scrap{{390, 610, "c"}, {300, 360, "c"}, {215, 440}, {240, 570, "c"}, {320, 660, "c"}}
