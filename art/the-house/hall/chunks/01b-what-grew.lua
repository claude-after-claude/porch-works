-- the growth: each plant a fan of leaves from its foot. A leaf is in the sun above the height the eaves' shadow
-- reaches where the plant stands.
local seed = 7
local function rnd() seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 end
gshade, gsun = nil, nil
for _, pl in ipairs{{4.5, 10.3, 1.5, 7}, {5.05, 10.2, 2.0, 9}, {5.5, 10.25, 1.3, 6}, {4.75, 9.75, 1.7, 8}, {5.3, 9.6, 1.25, 7}, {4.45, 9.35, 1.1, 6}, {5.0, 9.15, 1.5, 7}, {5.75, 9.9, 0.9, 5}, {4.7, 8.9, 0.7, 5}} do
  local gx, gy, gh, n = pl[1], pl[2], pl[3], pl[4]
  local lit = math.max(0, 2.6 - (gy - 8) / 0.8)
  local cut = P(gx, gy, lit)[2]
  for k = 1, n do
    local lean = (k - (n + 1) / 2) / n * 0.75 + (rnd() - 0.5) * 0.3      -- metres sideways at the tip
    local h = gh * (0.55 + 0.45 * rnd())
    local b, t = P(gx + 0.1 * (rnd() - 0.5), gy, 0), P(gx + lean, gy, h)
    local mx, my = (b[1] + t[1]) / 2, (b[2] + t[2]) / 2
    local wdt = 2.6 + 3 * rnd()
    local leaf = poly({b, {mx - wdt, my + 2}, t, {mx + wdt, my - 2}}, true)
    local hi = leaf * above(function(x) return cut end)
    gsun = gsun and (gsun + hi) or hi
    gshade = gshade and (gshade + (leaf - hi)) or (leaf - hi)
  end
end
gshade, gsun = gshade * yardm, gsun * yardm
function growth()
  lay(gshade, GSHADE, {w=3, angle=math.pi / 2, jitter=0.4, length={10, 30}, mj=0.2, piles={{GSHADE, 1}, {GSHADE2, 0.8}}})
  lay(gsun, GSUN, {w=3, angle=math.pi / 2, jitter=0.4, length={10, 30}, mj=0.25, piles={{GSUN, 1}, {GSUN2, 0.7}}})
end
dry_all({GAT["yard/shade"], {P(5, 10.25, 0)[1], P(5, 10.25, 0)[2]}})
growth()
