-- IN FRONT OF ME, IN THE SHADE: "three loose sheets of graph paper covered in ink diagrams, held flat by a
-- wooden-handled screwdriver laid diagonally across them. One page has a dried coffee ring darker at the rim than the
-- middle." The second light of the picture, and a cool one: three greys a little apart, with no line round any
-- sheet. Where a sheet's edge lies on the dark boards it is found; where it lies on another sheet it nearly isn't.
palette{scrape={SUN_SH, SEAT_D, RIM_D, RIM_L, STEEL_D, RUBBER, FRAME, FRAME_L, WALL, AISLE, SUN_GAP}}
local days = 0
while (drying(500, 700) ~= "dry" or drying(300, 800) ~= "dry" or drying(420, 640) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
function FQ(m, d) return {X(m, d), Y(d)} end
function sheet(cx, cd, rot)                          -- a sheet 30 by 21 cm lying on the boards
  local c, s = math.cos(math.rad(rot)), math.sin(math.rad(rot))
  return function(u, v) return FQ(cx + u * c - v * s, cd + u * s + v * c) end
end
PAPER_1 = pile{{"lead white", 8}, {"bone black", 0.5}, {"cobalt blue", 0.14}, {"raw umber", 0.25}, name="paper in the shade"}       -- 138,142,152
PAPER_2 = pile{{"lead white", 7}, {"bone black", 0.56}, {"cobalt blue", 0.14}, {"raw umber", 0.3}, name="paper, a step down"}
PAPER_3 = pile{{"lead white", 6.2}, {"bone black", 0.64}, {"cobalt blue", 0.15}, {"raw umber", 0.3}, name="paper, deeper in"}
RULE = pile{{"lead white", 4}, {"cobalt blue", 0.5}, {"bone black", 0.55}, medium=0.3, name="the squares"}
INK = pile{{"bone black", 3}, {"Prussian blue", 1}, medium=0.2, name="ink"}
pen = brush{kind="rigger", width=1.5, point=1}
function dry_at(p) local n = 0; while drying(p[1], p[2]) ~= "dry" and n < 120 do wait(24 * 60); n = n + 1 end end
function lay_sheet(at, pilep)
  local m = poly{at(-0.15, -0.105), at(0.15, -0.105), at(0.15, 0.105), at(-0.15, 0.105)}
  work(m, {hand="detail", tool={kind="filbert", width=7, lay=2.4}, pile=pilep, coverage=3, clip=true, angle=0, fill=true})
  return m
end
function rule(at, m)
  for i = -6, 6 do pen:reload(RULE, 0.3); pen:stroke({at(i * 0.022, -0.1), at(i * 0.022, 0.1)}, {pressure=0.2, clip=m}) end
  for j = -4, 4 do pen:reload(RULE, 0.3); pen:stroke({at(-0.145, j * 0.022), at(0, j * 0.022), at(0.145, j * 0.022)}, {pressure=0.2, clip=m}) end
end
function ink(at, pts, press) local t = {}; for i, p in ipairs(pts) do t[i] = at(p[1], p[2]) end; pen:reload(INK, 0.5); pen:stroke(t, {pressure=press or 0.4}) end
function circle(at, u, v, r, n) local t = {}; for i = 0, (n or 14) do local a = i / (n or 14) * 2 * math.pi; t[#t + 1] = {u + r * math.cos(a), v + r * math.sin(a)} end; ink(at, t) end
A, B, C = sheet(-0.33, 0.62, -8), sheet(-0.07, 0.635, 12), sheet(-0.18, 0.50, 3)
ma = lay_sheet(A, PAPER_2); dry_at(A(0.1, 0.05)); rule(A, ma)
circle(A, -0.07, 0.02, 0.05); ink(A, {{-0.12, 0.02}, {-0.02, 0.02}}); ink(A, {{-0.07, -0.03}, {-0.07, 0.07}}); ink(A, {{-0.105, -0.015}, {-0.035, 0.055}})
ink(A, {{0.02, 0.06}, {0.06, 0.07}, {0.1, 0.05}, {0.12, 0.02}}); ink(A, {{0.12, 0.02}, {0.105, 0.035}}); ink(A, {{0.12, 0.02}, {0.125, 0.04}})
dry_at(A(0.1, 0.05))
mb = lay_sheet(B, PAPER_1); dry_at(B(-0.1, -0.05)); rule(B, mb)
ink(B, {{-0.13, -0.03}, {0.13, -0.03}}, 0.3)
local w = {}; for i = 0, 24 do w[#w + 1] = {-0.13 + i * 0.0105, -0.03 - 0.035 * math.sin(i * 0.9) * math.exp(-i * 0.06)} end; ink(B, w)
for i = 0, 5 do ink(B, {{-0.12 + i * 0.05, -0.036}, {-0.12 + i * 0.05, -0.024}}, 0.3) end
dry_at(B(-0.1, -0.05))
mc = lay_sheet(C, PAPER_3); dry_at(C(0, 0)); rule(C, mc)
for _, b in ipairs{{-0.12, 0.02}, {-0.03, 0.02}, {0.06, 0.02}} do ink(C, {{b[1], b[2]}, {b[1] + 0.05, b[2]}, {b[1] + 0.05, b[2] + 0.04}, {b[1], b[2] + 0.04}, {b[1], b[2]}}) end
ink(C, {{-0.07, 0.04}, {-0.03, 0.04}}); ink(C, {{0.02, 0.04}, {0.06, 0.04}}); ink(C, {{0.085, 0.02}, {0.085, -0.02}, {-0.095, -0.02}, {-0.095, 0.02}}, 0.3)
for j = 0, 2 do ink(C, {{-0.12, -0.05 - j * 0.015}, {-0.04 + j * 0.02, -0.05 - j * 0.015}}, 0.22) end
dry_at(C(0, 0)); dry_at(B(0.08, 0.08))
-- the coffee ring on B
COFFEE = pile{{"raw umber", 2}, {"burnt sienna", 1}, {"lead white", 1.2}, medium=0.5, name="coffee"}
COFFEE_D = pile{{"raw umber", 3}, {"burnt sienna", 1.2}, {"bone black", 0.3}, medium=0.2, name="coffee, the rim"}
local ringp = {}; for i = 0, 18 do local a = i / 18 * 2 * math.pi; ringp[#ringp + 1] = B(0.08 + 0.038 * math.cos(a), 0.045 + 0.038 * math.sin(a)) end
work(poly(ringp, true), {hand="glaze", pile=COFFEE, coverage=0.8})
cup = brush{kind="round", width=3.2, point=0.5}
for i = 1, #ringp - 1, 3 do cup:reload(COFFEE_D, 0.5); cup:stroke({ringp[i], ringp[i + 1], ringp[i + 2], ringp[math.min(i + 3, #ringp)]}, {pressure=0.45 + 0.2 * math.sin(i)}) end
-- the screwdriver, diagonally across all three: its shadow on the paper first, laid full, then handle and shaft
WOOD = pile{{"yellow ochre", 1.2}, {"burnt sienna", 1.0}, {"raw umber", 2.0}, {"bone black", 0.7}, {"lead white", 0.6}, {"cobalt blue", 0.2}, name="handle"}
WOOD_L = pile{{"yellow ochre", 1.6}, {"lead white", 1.2}, {"burnt sienna", 0.7}, {"raw umber", 1.2}, {"bone black", 0.2}, name="handle, its top"}
SHAFT = pile{{"lead white", 2}, {"bone black", 1.4}, {"cobalt blue", 0.4}, name="shaft"}
PSHADE = pile{{"lead white", 3.2}, {"bone black", 1.1}, {"cobalt blue", 0.3}, {"raw umber", 0.3}, name="shadow on paper"}
local h0, h1, tipp = FQ(-0.39, 0.735), FQ(-0.31, 0.69), FQ(-0.085, 0.555)
local mx, my = (h1[1] + tipp[1]) / 2, (h1[2] + tipp[2]) / 2
local un = brush{kind="filbert", width=6.5, lay=2.2}
un:reload(PSHADE, 0.95); un:stroke({{h1[1] + 5, h1[2] + 6}, {mx + 3, my + 5.5}}, {pressure=0.7, ramps={0.03, 0.02}})
un:reload(PSHADE, 0.95); un:stroke({{mx + 2, my + 5.5}, {tipp[1] + 2, tipp[2] + 4}}, {pressure=0.65, ramps={0.02, 0.2}})
hm = ribbon({h0, {(h0[1] + h1[1]) / 2, (h0[2] + h1[2]) / 2}, h1}, {19, 25, 21})
work(hm, {hand="detail", tool="filbert 5", pile=WOOD, coverage=2.8, clip=true, angle=math.atan(h1[2] - h0[2], h1[1] - h0[1]), fill=true})
pen2 = brush{kind="round", width=4, point=0.5}
pen2:load(WOOD_L, 0.7); pen2:stroke({{h0[1] + 8, h0[2] - 3}, {h1[1] - 6, h1[2] - 5}}, {pressure=0.4})
local sf = brush{kind="round", width=7, point=0.1, lay=2}
sf:reload(SHAFT, 0.95); sf:stroke({h1, {mx, my}}, {pressure=0.7, ramps={0.02, 0.01}})
sf:reload(SHAFT, 0.95); sf:stroke({{mx, my}, tipp}, {pressure={0.7, 0.55}, ramps={0.01, 0.06}})
local gl = brush{kind="round", width=2.4, point=0.6, lay=2.5}
GLINT_C = pile{{"lead white", 3}, {"cobalt blue", 0.15}, name="cool glint"}
gl:reload(GLINT_C, 0.8); gl:stroke({{h1[1] + 6, h1[2] - 1}, {tipp[1] - 8, tipp[2] - 2}}, {pressure=0.3})
