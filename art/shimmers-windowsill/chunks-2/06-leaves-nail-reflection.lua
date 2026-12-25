-- THE LIFTED PAGES, THE GLASS'S REFLECTION, THE NAIL.
local days = 0
while (drying(BK(0.08, 0, 0.02)[1], BK(0.08, 0, 0.02)[2]) ~= "dry" or drying(700, 1000) ~= "dry") and days < 400 do wait(24 * 60); days = days + 1 end
wait(6 * 24 * 60)
palette{scrape={COVER, HAZE, FRAME_D}}
-- "its pages lifted a little as if by air". shimmer, of the first build: "a page or two barely off the book, not
-- three standing up." Two leaves, then, the upper hardly a finger's breadth off the lower, each twisted a little (lifted more at the far end, where the air would come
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
local leaves = {{th=7, R=0.146}, {th=15, R=0.147}}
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
           piles={{PG_H, function(x, y) return out(x, y) ^ 1.3 * (li == 2 and 1.3 or 0.8) end},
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

-- THE REFLECTION. shimmer: "I'd like the room faintly in it: the dark, the pale shape of the book given back, nothing
-- more." The room is dark and gives the glass nothing. The book's pale top is the one light thing on my side, and
-- the pane holds it, as far behind the glass as the book is in front, faint, with a soft edge. (In the first build I
-- tried this as a smudge and it was a cloud on the library's floor. This time it has the book's own shape.)
REFB = pile{{"lead white", 8}, {"raw umber", 0.5}, {"yellow ochre", 0.55}, medium=0.9, name="the book in the glass"}
local function bmir(s, t, h) return P3(BX + s * bx_ + t * ax, SILL + (h or 0), 2 * ZG - (BZ + s * bz_ + t * az)) end
local bookrefl = (poly({bmir(-PW, PH, 0.02), bmir(PW, PH, 0.02), bmir(PW, -PH, 0.03), bmir(-PW, -PH, 0.02)}):soften(4)) * PANE
do local d2 = 0; while drying(450, 730) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(3 * 24 * 60) end
work(bookrefl, {hand="glaze", pile=REFB, coverage=1, angle=0, clip=PANE})
-- its gutter, given back too: the one dark line that makes the pale shape a book
local gb = brush{kind="rigger", width=1.6, point=0.7}
gb:reload(PG_D, 0.5); gb:stroke({bmir(0, PH, 0.02), bmir(0, -PH, 0.02)}, {pressure=0.2, ramps={0.1, 0.1}, clip=PANE})

-- THE NAIL. "Near the book, on the inner edge of the sill, one iron nail, lying where someone put it down."
-- shimmer, of the first build: "the nail lies near the book, not out by the front edge; head away from me is right."
IRON = pile{{"bone black", 3}, {"cobalt blue", 0.15}, {"lead white", 0.5}, {"raw umber", 0.4}, name="iron"}                 -- 29,30,31
IRON_L = pile{{"bone black", 1.2}, {"cobalt blue", 0.12}, {"lead white", 2.6}, {"raw umber", 0.3}, name="iron lit"}         -- about 95,98,102
local hd, pt = P3(0.20, SILL + 0.004, 0.745), P3(0.145, SILL + 0.002, 0.705)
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
