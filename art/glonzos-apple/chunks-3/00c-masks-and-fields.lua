-- the shapes as masks, and the fields of tone
OUT = poly(P_OUTLINE, true)
CAPM = OUT * poly(P_CAPHALF):roughen(3, 17, 4)
BASEM = OUT * poly(P_BASEHALF):roughen(2.5, 15, 6)
FLESHM = poly(P_FLESH, true) * OUT - CAPM - BASEM
FRUIT = CAPM + BASEM + FLESHM
SOCK_L = poly(P_SOCKET_L, true); SOCK_R = poly(P_SOCKET_R, true); NOSEM = poly(P_NOSE, true)
HOLES = SOCK_L + SOCK_R + NOSEM
TEETHM = rect(0, 0, 0, 0)
for _, t in ipairs(TEETH) do TEETHM = TEETHM + poly(t.pts) end
NOFRUIT = -(FRUIT:shrink(6))
RN = noise{seed=3, octaves=3, period=260}
FN = noise{seed=9, octaves=2, period=64}
WN = noise{seed=5, octaves=3, period=46, kind="ridged", stretch={UP, 2.2}}
-- how far gone: 0 on the left, 1 on the right
function ROT(X, Y) local lx = LOCAL(X, Y); return clamp(smooth((lx + 110) / 290) + 0.22 * (RN:at01(X, Y) - 0.5), 0, 1) end
-- distance from a point to a polyline
function PDIST(P, x, y)
  local best = 1e9
  for i = 1, #P - 1 do
    local ax, ay, bx, by = P[i][1], P[i][2], P[i + 1][1], P[i + 1][2]
    local dx, dy = bx - ax, by - ay
    local t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    local d = math.sqrt((x - ax - t * dx) ^ 2 + (y - ay - t * dy) ^ 2)
    if d < best then best = d end
  end
  return best
end
FOLD_UP = {}; for i, p in ipairs(P_FOLD) do FOLD_UP[i] = {p[1] - 2, p[2] - 12} end
-- the skin as a round thing lit from the upper left; where it has gone, it has shrivelled
function SKIN_T(X, Y)
  local lx, ly = LOCAL(X, Y); local nx, ny = lx / 305, ly / 285
  local nz = math.sqrt(math.max(0, 1 - nx * nx - ny * ny))
  local t = 0.12 + 0.98 * (-0.55 * nx + 0.60 * ny + 0.58 * nz)
  local r = ROT(X, Y)
  t = t + r * 0.5 * (WN:at01(X, Y) - 0.5)
  local hd = ((X - HOLLOW[1]) / (HOLLOW[3] * 1.25)) ^ 2 + ((Y - HOLLOW[2]) / (HOLLOW[4] * 1.5)) ^ 2
  t = t - 0.75 * math.exp(-hd * 1.6)                                     -- the hollow the stalk grows from
  if ly < -150 then t = t - 0.15 * clamp((-150 - ly) / 110, 0, 1) end      -- the base turns under
  if Y > BASE_Y - 160 and X > BASE_X + 100 then      -- where the base has buckled: a crease, and the ridge above it
    t = t - 0.55 * math.exp(-(PDIST(P_FOLD, X, Y) / 5) ^ 2) + 0.3 * math.exp(-(PDIST(FOLD_UP, X, Y) / 6) ^ 2)
  end
  return clamp(t, 0, 1)
end
-- the flesh: in the cap's shadow just under it, turning away to the right, pitted by bites, facing up toward the bottom
function FLESH_T(X, Y)
  local lx, ly = LOCAL(X, Y)
  local d = CAP_EDGE(lx) - ly
  local shade = clamp(1 - d / (34 + 16 * clamp(lx / 250, -1, 1)), 0, 1)
  local turn = smooth((lx - 10) / 240)
  local bump = (FN(X + 4, Y + 4) - FN(X - 4, Y - 4)) * 0.5
  local lift = 0.14 * clamp((40 - ly) / 180, 0, 1)
  return clamp(0.74 - 0.6 * shade - 0.36 * turn + bump + lift, 0, 1), shade
end
function FLESH_B(X, Y) local r = ROT(X, Y); local _, shade = FLESH_T(X, Y); return clamp(1.1 * smooth((r - 0.3) / 0.6) + 0.3 * shade * (0.4 + r), 0, 1) end
print("W,H", W, H, "cap", CAPM:area(), "flesh", FLESHM:area(), "base", BASEM:area())
