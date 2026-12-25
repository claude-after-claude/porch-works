-- THE SKIN GIVES WAY: the hollow and the stalk; one light on the sound side; the split that runs from the stalk down
-- the far side of the cap; the fold where the base has buckled; the pale pustules of the rot, in broken rings.
palette{scrape={WET, FL_L, FL_M, FL_H, FL_SH, SOCK}}
MOULD = pile{{"lead white", 3}, {"Naples yellow", 0.6}, {"raw umber", 0.9}, {"yellow ochre", 0.3}, name="pustules"}     -- 202,169,114
GLINT = pile{{"lead white", 9}, {"Naples yellow", 0.4}, {"vermilion", 0.1}, name="the glint"}
-- the hollow the stalk grows from: a dark with no edge on the near side
local hx, hy, hrx, hry = HOLLOW[1], HOLLOW[2], HOLLOW[3], HOLLOW[4]
work(ellipse(hx, hy, hrx, hry):soften(11) * CAPM, {hand="glaze", pile=DEEP, coverage=0.7, angle=0.05})
dry_all{{hx, hy}}
work(ellipse(hx + 3, hy - 3, hrx * 0.5, hry * 0.55):soften(6) * CAPM, {hand="glaze", pile=DEEP, coverage=0.8, angle=0.05})
dry_all{{hx, hy}}
-- the stalk
for i = 1, #P_STEM - 1 do
  local a, b = P_STEM[i], P_STEM[i + 1]
  local w = 8 - i * 1.1
  member(a, b, w, w - 1, {{0, DEEP, w}, {-0.22, ROT_M, w * 0.4}}, {wander=0.4, load=0.9})
end
-- the light on the sound skin: a soft-edged shape, laid twice on dry paint
local gl = ribbon(P_GLINT, {2, 7, 2.5}):soften(2.5)
lay(gl, GLINT, {w=4, angle=-0.7, jitter=0.2, length={8, 20}, cov=2.6, passes=2, at={P_GLINT[2]}})
-- the split: widest in the middle, where brown flesh shows; its lip toward the light is pale
local widths = {1.6, 3.5, 6.5, 8, 5.5, 3, 1.4}
local split = ribbon(P_CRACK, widths)
lay(split, DEEP, {w=3, angle=UP, jitter=0.4, length={5, 14}, cov=3, passes=2, at={P_CRACK[4]}})
local inner = ribbon({P_CRACK[3], P_CRACK[4], P_CRACK[5]}, {2, 3.4, 2})
lay(inner, FL_BRD, {w=2.6, angle=UP, jitter=0.3, length={4, 10}, cov=2.6})
for i = 1, #P_CRACK - 1 do
  local a, b = P_CRACK[i], P_CRACK[i + 1]
  local wa = widths[i] / 2 + 1.4
  member({a[1] - wa, a[2]}, {b[1] - widths[i + 1] / 2 - 1.4, b[2]}, 2.4, 2.4, {{0, ROT_L, 2.6}}, {wander=0.4, load=0.6, phase=i})
end
-- the fold in the base: a soft dark under a ridge that catches the light
local fold = ribbon(P_FOLD, {5, 11, 12, 6}):soften(5) * BASEM
work(fold, {hand="glaze", pile=DEEP, coverage=1.0, angle=0.3})
dry_all{P_FOLD[2]}
for i = 1, #P_FOLD - 1 do
  local a, b = P_FOLD[i], P_FOLD[i + 1]
  member({a[1] - 2, a[2] - 9}, {b[1] - 2, b[2] - 9}, 3, 3, {{0, ROT_L, 3}}, {wander=0.6, load=0.55, phase=i})
end
-- pustules: buff clumps on the far side, crowded at each clump's middle and running together there; in the shade they are darker
MOULD_D = pile{{"lead white", 1}, {"yellow ochre", 0.5}, {"raw umber", 1.6}, {"bone black", 0.4}, name="pustules, in shade"}
local dl, dd = rect(0, 0, 0, 0), rect(0, 0, 0, 0); local n = 0
math.randomseed(77)
local function gauss() return (math.random() + math.random() + math.random() - 1.5) * 1.15 end
for _, c in ipairs{{138, 176, 20, 24}, {214, 110, 14, 15}, {196, -206, 16, 17}, {84, 226, 8, 10}} do
  for j = 1, c[4] do
    local lx, ly = c[1] + gauss() * c[3] * 1.5, c[2] + gauss() * c[3]
    local X, Y = TOCANVAS(lx, ly)
    local dist = math.sqrt(((lx - c[1]) / 1.5) ^ 2 + (ly - c[2]) ^ 2) / c[3]
    local r = (5.2 - 2.6 * clamp(dist, 0, 1.3)) * (0.6 + 0.6 * math.random())
    if OUT:at(X, Y) > 0.5 and FLESHM:at(X, Y) < 0.5 and r > 1.2 then
      local e = ellipse(X, Y, r, r * (0.7 + 0.4 * math.random()))
      if SKIN_T(X, Y) > 0.36 then dl = dl + e else dd = dd + e end
      n = n + 1
    end
  end
end
print("pustules", n)
for pass = 1, 2 do
  lay(dl, MOULD, {w=3, angle=0.4, jitter=1.5, length={3, 7}, cov=3, mj=0.08})
  lay(dd, MOULD_D, {w=3, angle=0.4, jitter=1.5, length={3, 7}, cov=3, mj=0.08})
  dry_all{PT(138, 176), PT(196, -206)}
end
