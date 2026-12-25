-- THE SKIN GIVES WAY: the stalk; one light on the sound side; the split that runs from the stalk down the far side of
-- the cap; the pale pustules of the rot. (The hollow and the buckled fold in the base are in the skin's own tone, 00c.)
palette{scrape={WET, FL_L, FL_M, FL_H, FL_SH, SOCK, FL_BRM}}
MOULD = pile{{"lead white", 3}, {"Naples yellow", 0.6}, {"raw umber", 0.9}, {"yellow ochre", 0.3}, name="pustules"}     -- 202,169,114
GLINT = pile{{"lead white", 9}, {"Naples yellow", 0.4}, {"vermilion", 0.1}, name="the glint"}
-- the stalk
for i = 1, #P_STEM - 1 do
  local a, b = P_STEM[i], P_STEM[i + 1]
  local w = 8 - i * 1.1
  member(a, b, w, w - 1, {{0, DEEP, w}, {-0.22, ROT_M, w * 0.4}}, {wander=0.4, load=0.9})
end
-- the light on the sound skin: a soft-edged shape, laid twice on dry paint
local gl = ribbon(P_GLINT, {2, 7, 2.5}):soften(2.5)
lay(gl, GLINT, {w=4, angle=-0.7, jitter=0.2, length={8, 20}, cov=2.6, passes=2, at={P_GLINT[2]}})
-- the split: the skin has parted from the stalk down the far side. A lens of dark, brown flesh lit inside it on the
-- side the light reaches, and no line anywhere else.
local hw = {0.6, 2.4, 5.2, 7.2, 5.4, 2.6, 0.6}
local left, right = {}, {}
for i, p in ipairs(P_CRACK) do left[i] = {p[1] - hw[i], p[2] + 1}; right[#P_CRACK + 1 - i] = {p[1] + hw[i], p[2] - 1} end
local lens = {}; for _, p in ipairs(left) do lens[#lens + 1] = p end; for _, p in ipairs(right) do lens[#lens + 1] = p end
local split = poly(lens, true)
lay(split, DEEP, {w=3, angle=UP, jitter=0.4, length={5, 14}, cov=3, passes=2, at={P_CRACK[4]}})
local inside = {}
for i = 2, 6 do inside[#inside + 1] = {P_CRACK[i][1] + hw[i] * 0.45, P_CRACK[i][2]} end
work(ribbon(inside, {0.8, 2.6, 3.6, 2.6, 0.8}):soften(1) * split, {hand="body", tool={kind="filbert", width=2.6, lay=2.3}, pile=FL_BRD, coverage=2.6, clip=true, angle=UP, length={4, 10}, fill=true})
dry_all{P_CRACK[4]}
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
    local r = (4.0 - 2.0 * clamp(dist, 0, 1.3)) * (0.6 + 0.6 * math.random())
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
