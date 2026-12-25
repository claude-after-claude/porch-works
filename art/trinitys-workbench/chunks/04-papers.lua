-- In front of me, in the shade: three loose sheets of graph paper with ink diagrams, a wooden-handled screwdriver laid
-- across them, a coffee ring on one, and beside the paper's far edge a small brass tuning fork on its side, its bend
-- just out in the sun.
if STEEL then palette{scrape={B_AISLE, B_SHADE, B_DEEP, FRAME, STEEL, STEEL_D, STEEL_L, RUBBER, SUNLIT}} end
local days = 0
while (drying(500, 700) ~= "dry" or drying(300, 800) ~= "dry" or drying(420, 615) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
print("waited " .. days .. " days")
function Q(m, d) return {X(m, d), Y(d)} end
function sheet(cx, cd, rot)                          -- a sheet 30 by 21 cm lying on the boards; returns a function from sheet coordinates (m) to the canvas
  local c, s = math.cos(math.rad(rot)), math.sin(math.rad(rot))
  return function(u, v) return Q(cx + u * c - v * s, cd + u * s + v * c) end
end
PAPER = pile{{"lead white", 3}, {"cobalt blue", 0.14}, {"bone black", 0.26}, {"raw umber", 0.14}}
PAPER_D = pile{{"lead white", 3}, {"cobalt blue", 0.2}, {"bone black", 0.45}, {"raw umber", 0.2}}
RULE = pile{{"lead white", 1.4}, {"cobalt blue", 1}, {"bone black", 0.3}, medium=0.3}
INK = pile{{"bone black", 3}, {"Prussian blue", 1}, medium=0.2}
EDGE = pile{{"bone black", 2.5}, {"cobalt blue", 0.5}, {"raw umber", 0.8}, medium=0.2}
pen = brush{kind="rigger", width=1.5, point=1}
function dry_at(p) local n = 0; while drying(p[1], p[2]) ~= "dry" and n < 90 do wait(24 * 60); n = n + 1 end end
function lay_sheet(at, pilep)
  local m = poly{at(-0.15, -0.105), at(0.15, -0.105), at(0.15, 0.105), at(-0.15, 0.105)}
  work(m, {hand="detail", tool={kind="filbert", width=7, lay=2.4}, pile=pilep, coverage=3, clip=true, angle=0, fill=true})   -- thick enough to hide the sheet under it
  return m
end
function rule(at, m)                                  -- the squares of the paper, every two centimetres
  for i = -6, 6 do pen:reload(RULE, 0.35); pen:stroke({at(i * 0.022, -0.1), at(i * 0.022, 0.1)}, {pressure=0.3, clip=m}) end
  for j = -4, 4 do pen:reload(RULE, 0.35); pen:stroke({at(-0.145, j * 0.022), at(0, j * 0.022), at(0.145, j * 0.022)}, {pressure=0.3, clip=m}) end
end
function ink(at, pts, press) local t = {}; for i, p in ipairs(pts) do t[i] = at(p[1], p[2]) end; pen:reload(INK, 0.5); pen:stroke(t, {pressure=press or 0.4}) end
function circle(at, u, v, r, n) local t = {}; for i = 0, (n or 14) do local a = i / (n or 14) * 2 * math.pi; t[#t + 1] = {u + r * math.cos(a), v + r * math.sin(a)} end; ink(at, t) end
A, B, C = sheet(-0.33, 0.62, -8), sheet(-0.07, 0.635, 12), sheet(-0.18, 0.50, 3)
ma = lay_sheet(A, PAPER_D); rule(A, ma)
-- sheet A: a wheel with spokes and an arrow going round it
circle(A, -0.07, 0.02, 0.05); ink(A, {{-0.12, 0.02}, {-0.02, 0.02}}); ink(A, {{-0.07, -0.03}, {-0.07, 0.07}}); ink(A, {{-0.105, -0.015}, {-0.035, 0.055}})
ink(A, {{0.02, 0.06}, {0.06, 0.07}, {0.1, 0.05}, {0.12, 0.02}}); ink(A, {{0.12, 0.02}, {0.105, 0.035}}); ink(A, {{0.12, 0.02}, {0.125, 0.04}})
dry_at(A(0.1, 0.05))                                  -- each sheet dries before the next lies on it
mb = lay_sheet(B, PAPER); rule(B, mb)
-- sheet B: a wave along a line, with ticks
ink(B, {{-0.13, -0.03}, {0.13, -0.03}}, 0.3)
local w = {}; for i = 0, 24 do w[#w + 1] = {-0.13 + i * 0.0105, -0.03 - 0.035 * math.sin(i * 0.9) * math.exp(-i * 0.06)} end; ink(B, w)
for i = 0, 5 do ink(B, {{-0.12 + i * 0.05, -0.036}, {-0.12 + i * 0.05, -0.024}}, 0.3) end
dry_at(B(-0.1, -0.05))
mc = lay_sheet(C, PAPER); rule(C, mc)
-- sheet C: boxes joined by lines, and a few lines of writing
for _, b in ipairs{{-0.12, 0.02}, {-0.03, 0.02}, {0.06, 0.02}} do ink(C, {{b[1], b[2]}, {b[1] + 0.05, b[2]}, {b[1] + 0.05, b[2] + 0.04}, {b[1], b[2] + 0.04}, {b[1], b[2]}}) end
ink(C, {{-0.07, 0.04}, {-0.03, 0.04}}); ink(C, {{0.02, 0.04}, {0.06, 0.04}}); ink(C, {{0.085, 0.02}, {0.085, -0.02}, {-0.095, -0.02}, {-0.095, 0.02}}, 0.3)
for j = 0, 2 do ink(C, {{-0.12, -0.05 - j * 0.015}, {-0.04 + j * 0.02, -0.05 - j * 0.015}}, 0.22) end
dry_at(C(0, 0)); dry_at(B(0.08, 0.08))
-- the near edges of the sheets, and where one lies on another
for _, at in ipairs{A, B, C} do pen:reload(EDGE, 0.5); pen:stroke({at(-0.15, -0.107), at(0.15, -0.107)}, {pressure=0.35}); pen:reload(EDGE, 0.4); pen:stroke({at(0.152, -0.105), at(0.152, 0.105)}, {pressure=0.25}) end
-- the coffee ring on B: darker at the rim than the middle
COFFEE = pile{{"raw umber", 2}, {"burnt sienna", 1}, {"lead white", 1.2}, medium=0.5}
COFFEE_D = pile{{"raw umber", 3}, {"burnt sienna", 1.2}, {"bone black", 0.3}, medium=0.2}
local ringp = {}; for i = 0, 18 do local a = i / 18 * 2 * math.pi; ringp[#ringp + 1] = B(0.08 + 0.038 * math.cos(a), 0.045 + 0.038 * math.sin(a)) end
work(poly(ringp, true), {hand="glaze", pile=COFFEE, coverage=0.8})
cup = brush{kind="round", width=3.2, point=0.5}
for i = 1, #ringp - 1, 3 do cup:reload(COFFEE_D, 0.5); cup:stroke({ringp[i], ringp[i + 1], ringp[i + 2], ringp[math.min(i + 3, #ringp)]}, {pressure=0.45 + 0.2 * math.sin(i)}) end
-- the screwdriver, diagonally across all three: wooden handle at the far end, the blade toward me
WOOD = pile{{"yellow ochre", 2}, {"burnt sienna", 1.2}, {"raw umber", 1}, {"lead white", 0.8}, {"cobalt blue", 0.2}}
WOOD_L = pile{{"yellow ochre", 2}, {"lead white", 2}, {"burnt sienna", 0.5}}
SHAFT = pile{{"lead white", 2}, {"bone black", 1.4}, {"cobalt blue", 0.4}}
local h0, h1, tipp = Q(-0.39, 0.735), Q(-0.31, 0.69), Q(-0.085, 0.555)
local under = brush{kind="round", width=9, point=0.2}
under:load(EDGE, 0.6); under:stroke({{h0[1] + 4, h0[2] + 9}, {h1[1] + 4, h1[2] + 8}, {tipp[1] + 3, tipp[2] + 5}}, {pressure={0.6, 0.3}})        -- what little shadow it has
hm = ribbon({h0, {(h0[1] + h1[1]) / 2, (h0[2] + h1[2]) / 2}, h1}, {19, 25, 21})
work(hm, {hand="detail", tool="filbert 5", pile=WOOD, coverage=2.8, clip=true, angle=math.atan(h1[2] - h0[2], h1[1] - h0[1]), fill=true})
pen2 = brush{kind="round", width=4, point=0.5}
pen2:load(WOOD_L, 0.7); pen2:stroke({{h0[1] + 8, h0[2] - 3}, {h1[1] - 6, h1[2] - 5}}, {pressure=0.45})
sm = ribbon({h1, tipp}, {7, 6})
work(sm, {hand="detail", tool="round 2.5", pile=SHAFT, coverage=2.8, clip=true, angle=math.atan(tipp[2] - h1[2], tipp[1] - h1[1]), fill=true})
pen:reload(pile{{"lead white", 3}, {"cobalt blue", 0.15}}, 0.5); pen:stroke({{h1[1] + 6, h1[2] + 2}, {tipp[1] - 8, tipp[2] - 3}}, {pressure=0.25})
-- the tuning fork: prongs toward me in the shade, the bend and the stem out where the sun reaches
BRASS = pile{{"yellow ochre", 2}, {"raw umber", 1.3}, {"lead white", 0.6}, {"cobalt blue", 0.2}}
BRASS_SUN = pile{{"Naples yellow", 2}, {"yellow ochre", 1.5}, {"lead white", 1.6}}
fk = brush{kind="round", width=5, point=0.3}
local p1a, p1b, p2a, p2b = Q(-0.185, 0.84), Q(-0.12, 0.912), Q(-0.165, 0.832), Q(-0.102, 0.902)
fk:load(BRASS, 0.9); fk:stroke({p1a, p1b}, {pressure=0.6, ramps={0.03, 0.02}})
fk:reload(BRASS, 0.9); fk:stroke({p2a, p2b}, {pressure=0.6, ramps={0.03, 0.02}})
local bend, stem = Q(-0.098, 0.924), Q(-0.055, 0.965)
fk:reload(BRASS_SUN, 0.95); fk:stroke({p1b, {bend[1] - 2, bend[2] - 3}, bend, {bend[1] + 6, bend[2] + 3}, p2b}, {pressure=0.65, ramps={0.02, 0.02}})
fk:reload(BRASS_SUN, 0.95); fk:stroke({bend, stem}, {pressure=0.6, ramps={0.02, 0.05}})
print(string.format("fork bend at %.0f, %.0f; sheets from y %.0f to %.0f", bend[1], bend[2], C(0, -0.105)[2], B(0, 0.105)[2]))
