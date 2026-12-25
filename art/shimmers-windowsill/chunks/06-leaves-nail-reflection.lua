-- THE LIFTED PAGES, THE GLASS'S REFLECTION, THE NAIL.
local days = 0
while (drying(BK(0.08, 0, 0.02)[1], BK(0.08, 0, 0.02)[2]) ~= "dry" or drying(700, 1080) ~= "dry") and days < 400 do wait(24 * 60); days = days + 1 end
wait(6 * 24 * 60)
palette{scrape={COVER, SEAM, HAZE}}
-- "its pages lifted a little as if by air": three leaves of the right-hand side stand up from the gutter, each a
-- little more than the one under it, each twisted a little (lifted more at the far end, where the air would come
-- from if there were any). Lowest first; the higher ones are painted over the far parts of the lower.
local function leaf_edge(theta, R, t, n)                     -- the leaf's section at height t along the spine: canvas points
  local s, h, o = 0.004, 0.012, {}
  for i = 0, n do
    o[#o + 1] = BK(s, t, h)
    local phi = theta * (1 - 0.6 * (i / n))
    s = s + (R / n) * math.cos(phi); h = h + (R / n) * math.sin(phi)
  end
  return o
end
local leaves = {{th=16, R=0.146}, {th=33, R=0.147}, {th=54, R=0.148}}
local lg = brush{kind="rigger", width=1.6, point=0.8}
for li, L in ipairs(leaves) do
  local far = leaf_edge(math.rad(L.th * 1.22), L.R, PH, 12)
  local near = leaf_edge(math.rad(L.th * 0.82), L.R, -PH, 12)
  local o = {}
  for i = 1, #far do o[#o + 1] = far[i] end
  for i = #near, 1, -1 do o[#o + 1] = near[i] end
  local m = poly(o)
  local xg, xt = (far[1][1] + near[1][1]) / 2, (far[#far][1] + near[#near][1]) / 2
  local function out(x, y) return clamp((x - xg) / (xt - xg), 0, 1) end
  -- the shadow this leaf lays on what is under it: a soft darker passage just below its near edge
  local sh = {}
  for i = 1, #near do sh[#sh + 1] = {near[i][1] - 2, near[i][2] + 1} end
  for i = #near, 1, -1 do sh[#sh + 1] = {near[i][1] - 6 - 3 * li, near[i][2] + 6 + 5 * li} end
  work(poly(sh, true), {hand="body", tool="filbert 4", pile=PG_M, piles={{PG_M, 0.6}, {PG_D, 0.4}}, coverage=1.2, angle=0.3, length={10, 25}, clip=true})
  blend(poly(sh, true):grow(4), {angle=0.3})
  work(m, {hand="body", tool="filbert 6", pile=PG_L,
           piles={{PG_H, function(x, y) return out(x, y) ^ 1.3 * (li == 3 and 1.3 or 0.8) end},
                  {PG_L, function(x, y) return 1 - math.abs(out(x, y) - 0.5) end},
                  {PG_M, function(x, y) return clamp(1 - out(x, y) * 2.2, 0, 1) * (li == 1 and 0.6 or 1.2) end}},
           coverage=2.6, angle=-RHO - 0.2, angle_jitter=0.1, length={20, 50}, clip=true, fill=true, mix_jitter=0.03})
  blend(m, {angle=-RHO - 0.2})
  -- its near edge: the thinnest dark line under it, so it is a sheet and not a patch
  lg:reload(PG_D, 0.7)
  local g = {}
  for i = 1, #near do g[#g + 1] = {near[i][1], near[i][2] + 0.6, 0.12 + 0.2 * (i / #near)} end
  lg:gesture(g)
  -- and its free edge, where the light from beyond catches the paper's edge
  lg:reload(PG_H, 0.9)
  lg:gesture({{far[#far][1], far[#far][2], 0.15}, {(far[#far][1] + near[#near][1]) / 2, (far[#far][2] + near[#near][2]) / 2, 0.3}, {near[#near][1], near[#near][2], 0.2}})
  do local d2 = 0; while drying((xg + xt) / 2, (far[6][2] + near[6][2]) / 2) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(3 * 24 * 60) end
end

-- THE REFLECTION. Ordinary glass gives back a little of what is in front of it. The lit stone of the sill shows in the
-- foot of the pane, upside down and faint, laid over the library's floor; over the last hand's breadth of it.
REFL = pile{{"lead white", 4.6}, {"raw umber", 0.8}, {"bone black", 0.4}, {"yellow ochre", 0.9}, medium=0.9, name="sill in the glass"}
local function mir(x, z, h) return P3(x, SILL + (h or 0), 2 * ZG - z) end
local top = mir(0, ZW)[2]
local sillrefl = mask(function(x, y)
  if x < GX0 or x > GX1 or y > GY1 or y < top then return 0 end
  return 0.7 * ((y - top) / (GY1 - top)) ^ 2.2
end)
work(sillrefl, {hand="glaze", pile=REFL, coverage=1, angle=0, clip=GLASS})
-- (The book's own reflection, tried, was a pale cloud lying on the library's floor: attempts/p5.png. Left out.)

-- THE NAIL. "Near the book, on the inner edge of the sill, one iron nail, lying where someone put it down."
IRON = pile{{"bone black", 3}, {"cobalt blue", 0.15}, {"lead white", 0.5}, {"raw umber", 0.4}, name="iron"}                 -- 29,30,31
IRON_L = pile{{"bone black", 1.2}, {"cobalt blue", 0.12}, {"lead white", 2.6}, {"raw umber", 0.3}, name="iron lit"}         -- about 95,98,102
local hd, pt = P3(0.238, SILL + 0.004, 0.652), P3(0.180, SILL + 0.002, 0.627)
NAIL_HEAD, NAIL_POINT = hd, pt
local function along(t, dy) return {lerp(hd[1], pt[1], t), lerp(hd[2], pt[2], t) + (dy or 0)} end
-- its shadow, toward me
local sb = brush{kind="filbert", width=5, lay=1.2}
sb:reload(SHADOW, 0.7)
sb:gesture({{along(-0.03, 4.5)[1] + 1, along(-0.03, 4.5)[2], 0.55}, {along(0.5, 4)[1], along(0.5, 4)[2], 0.4}, {along(1.0, 2.5)[1], along(1.0, 2.5)[2], 0.12}})
blend(ribbon({along(-0.05, 5), along(1.02, 3)}, 9), {angle=0.4})
-- the shank: pressed at the head, lifted to the point
local nb = brush{kind="round", width=4.6, point=0.9, lay=1.8}
nb:reload(IRON, 1)
nb:gesture({{hd[1], hd[2], 0.95}, {along(0.5)[1], along(0.5)[2], 0.7}, {along(0.93)[1], along(0.93)[2], 0.28}, {pt[1], pt[2], 0.02}})
-- the head: a flat disc on end
local hb = brush{kind="round", width=8.5, lay=2}
hb:reload(IRON, 1); hb:touch(hd[1] + 1.5, hd[2] - 1.5, {pressure=0.85, drag={0.6, -1.6}})
-- what the light from beyond does to it: a dull line along the side of the shank that faces the glass, one glint on the head
local hl = brush{kind="rigger", width=1.2, point=1}
hl:reload(IRON_L, 0.8)
hl:gesture({{along(0.1, -1.6)[1], along(0.1, -1.6)[2], 0.16}, {along(0.5, -1.3)[1], along(0.5, -1.3)[2], 0.14}, {along(0.85, -0.8)[1], along(0.85, -0.8)[2], 0.05}})
local gl = brush{kind="round", width=2.2, lay=3}
gl:reload(PG_L, 1); gl:touch(hd[1] + 1.2, hd[2] - 4.6, {pressure=0.7})
