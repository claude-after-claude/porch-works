-- A tree, painted only as the sky caught between its branches (meitan's exercise, 10 Nov 2026: "When I
-- start with the trunk, I keep drawing what I know a tree ought to do. Starting with a crooked piece of
-- sky might catch me out."). The ground is dark and is never painted again: whatever tree there is, is
-- what the scraps leave. No plan for the tree. One scrap, look, then the next.
canvas{size=400, aspect=0.8, linen=14, seed=1111,
       ground={{pile={{"raw umber", 4}, {"bone black", 2.5}, {"ultramarine blue", 0.8}, {"lead white", 0.3}}, um=140, apply="knife", texture=0.3}}}
sky_hi = pile{{"lead white", 5}, {"cobalt blue", 0.9}, {"bone black", 0.12}, {"rose madder", 0.1}, name="sky_hi"}
sky_lo = pile{{"lead white", 5}, {"Naples yellow", 1.4}, {"rose madder", 0.35}, name="sky_lo"}
local hi = function(x, y) return clamp(1 - y / 1250, 0, 1) ^ 1.2 end
local lo = function(x, y) return 1 - clamp(1 - y / 1250, 0, 1) ^ 1.2 end
N = 0
function scrap(pts, amount)
  N = N + 1
  pts.closed = true; pts.char = "soft"; pts.amount = amount or 0.9; pts.seed = 100 + N
  local m = outline(pts):mask()
  work(m, {hand="body", angle=0.1 + 0.5 * math.sin(N * 1.7), angle_jitter=0.3, coverage=3.0, fill=true, clip=true,
           length={20, 70}, piles={{sky_hi, hi}, {sky_lo, lo}}})
  return m
end
-- the first crooked piece of sky, somewhere left of the middle
scrap{{410, 520}, {470, 480}, {540, 505}, {528, 560}, {470, 610}, {430, 585}}
print(W, H, N)
