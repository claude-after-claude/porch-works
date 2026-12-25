-- Second canvas. The first (attempt-1.png) caught me out twice in five scraps: a pebble, then four tiles in
-- a fan around it, bars all one width, symmetrical. Sky caught in a tree is not tiles. Between two limbs
-- it is a wedge with its point down at the fork; it is open at the top; and the dark between two pieces
-- is anything from a trunk to a hair. Only the sky that is caught gets painted. Outside the tree stays
-- dark, so the outermost gaps have no outer edge: they just thin out.
canvas{size=400, aspect=0.8, linen=14, seed=1112,
       ground={{pile={{"raw umber", 4}, {"bone black", 2.5}, {"ultramarine blue", 0.8}, {"lead white", 0.3}}, um=140, apply="knife", texture=0.3}}}
sky_hi = pile{{"lead white", 5}, {"cobalt blue", 0.9}, {"bone black", 0.12}, {"rose madder", 0.1}, name="sky_hi"}
sky_lo = pile{{"lead white", 5}, {"Naples yellow", 1.4}, {"rose madder", 0.35}, name="sky_lo"}
hi = function(x, y) return clamp(1 - y / 1250, 0, 1) ^ 1.2 end
lo = function(x, y) return 1 - clamp(1 - y / 1250, 0, 1) ^ 1.2 end
N = 0
-- a wedge of sky: its point at a fork, two edges running out from it, fading to nothing between d0 and d1 from the point
function wedge(apex, L, R, d0, d1)
  N = N + 1
  local pts = {{apex[1], apex[2], "c"}}
  for _, p in ipairs(L) do pts[#pts + 1] = p end
  for i = #R, 1, -1 do pts[#pts + 1] = R[i] end
  pts.closed = true; pts.char = "firm"; pts.amount = 0.8; pts.seed = 200 + N
  local far = L[#L]; local fr = R[#R]
  local ax = math.atan((far[2] + fr[2]) / 2 - apex[2], (far[1] + fr[1]) / 2 - apex[1])
  local f = function(x, y) local d = math.sqrt((x - apex[1]) ^ 2 + (y - apex[2]) ^ 2); return clamp(1 - (d - d0) / (d1 - d0), 0, 1) end
  local m = outline(pts):mask()
  work(m:times(f), {hand="body", angle=ax, angle_jitter=0.18, coverage=3.0, fill=true, clip=m, hug=false, load_at=f,
                    length={40, 150}, piles={{sky_hi, hi}, {sky_lo, lo}}})
  return m
end
wedge({455, 760}, {{400, 520}, {360, 240}}, {{478, 500}, {500, 220}}, 330, 520)
wedge({520, 700}, {{535, 500}, {560, 280}}, {{640, 520}, {770, 320}}, 260, 440)
wedge({380, 800}, {{250, 640}, {130, 460}}, {{345, 560}, {300, 320}}, 250, 430)
wedge({560, 790}, {{740, 690}, {910, 560}}, {{720, 790}, {890, 770}}, 200, 350)
wedge({340, 850}, {{220, 770}, {110, 710}}, {{230, 840}, {120, 830}}, 130, 230)
print(W, H, N)
