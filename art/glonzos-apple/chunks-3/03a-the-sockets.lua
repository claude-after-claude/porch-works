-- THE SOCKETS AND THE NOSE. Each socket is a bite two teeth wide that went deep under the cap. The light comes from the
-- upper left, so the upper left wall of each is the dark and the lower right wall climbs back into the light with no
-- edge. The right one is older and browner. The middle bite reached the core: the seed chamber, with its two pips.
SOCK = pile{{"raw umber", 1.6}, {"burnt sienna", 1}, {"bone black", 1.0}, name="in the bite"}      -- 71,55,48
DEEP = pile{{"bone black", 3}, {"raw umber", 0.8}, name="the deep"}                               -- 24,23,18
local function pit(M, P, lift, floorpile, hw, hh)
  local cx, cy = centroid(P); hw, hh = hw or 62, hh or 52
  local function s(x, y) return clamp(0.22 + lift + 0.95 * (((x - cx) / hw) * 0.42 + ((y - cy) / hh) * 0.62), 0, 1) end
  local piles = {{DEEP, function(x, y) return math.max(0.004, clamp((0.5 - s(x, y)) / 0.3, 0, 1)) end},
                 {SOCK, function(x, y) return math.max(0.004, 1 - math.abs(s(x, y) - 0.55) / 0.35) end},
                 {FL_BRD, function(x, y) return math.max(0.004, 1 - math.abs(s(x, y) - 0.8) / 0.25) end},
                 {floorpile, function(x, y) return math.max(0.004, clamp((s(x, y) - 0.8) / 0.2, 0, 1)) end}}
  lay(M, SOCK, {w=6, angle=0.9, jitter=0.8, mj=0.12, length={7, 18}, cov=3, piles=piles})
  dry_all{{cx, cy}}
  lay(M, SOCK, {w=5, angle=0.2, jitter=0.8, mj=0.12, length={6, 16}, cov=3, piles=piles})
  blend(M:shrink(3), {angle=0.9})
  local lowright = mask(function(x, y) return smooth((((x - cx) / hw) * 0.5 + ((y - cy) / hh) * 0.7 - 0.2) / 0.5) end)
  blend((M:grow(2.5) - M:shrink(3)) * lowright, {angle=0.7})
  dry_all{{cx, cy}, {cx + 0.5 * hw, cy + 0.5 * hh}}
  -- the dark again where it is deepest, soft all round
  local core = (M:shrink(2) * mask(function(x, y) return clamp((0.46 - s(x, y)) / 0.22, 0, 1) end)):soften(4) * M
  work(core, {hand="glaze", pile=DEEP, coverage=1.0, angle=0.9})
  dry_all{{cx - 0.3 * hw, cy - 0.3 * hh}}
end
pit(SOCK_L, P_SOCKET_L, 0.1, FL_BR)
pit(SOCK_R, P_SOCKET_R, -0.04, FL_BRM)
-- the seed chamber
pit(NOSEM, P_NOSE, -0.12, FL_BRD, 26, 44)
for _, p in ipairs{{-17, -84, -0.2}, {8, -86, 0.25}} do          -- two pips, each a brown teardrop with one glint
  local X, Y = TOCANVAS(p[1], p[2])
  local pip = poly({{X - 4.5, Y + 7}, {X - 5.5, Y - 1}, {X + p[3] * 6, Y - 9.5}, {X + 5.5, Y - 1}, {X + 4.5, Y + 7}, {X, Y + 9.5}}, true)
  lay(pip, ROT_M, {w=4, angle=UP, jitter=0.2, length={5, 12}, cov=3, passes=2, at={{X, Y}}})
  local g = brush{kind="round", width=2.4, lay=2.6}; g:reload(ROT_L, 0.8); g:gesture({{X - 2, Y - 4, 0.6}, {X - 2.4, Y + 1, 0.5}}, {})
end
