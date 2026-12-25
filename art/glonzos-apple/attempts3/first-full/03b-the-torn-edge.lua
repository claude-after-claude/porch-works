-- THE TORN EDGE of the cap: the skin's own thickness seen in shadow, and flaps of skin left hanging over the flesh.
local function edge_line(x0, x1)
  local n = math.max(1, math.floor((x1 - x0) / 46 + 0.5))
  for i = 1, n do
    local xa, xb = x0 + (x1 - x0) * (i - 1) / n - 2, x0 + (x1 - x0) * i / n + 2
    local xm = (xa + xb) / 2
    local X = select(1, TOCANVAS(xm, CAP_EDGE(xm)))
    local r = ROT(X, select(2, TOCANVAS(xm, CAP_EDGE(xm))))
    member(PT(xa, CAP_EDGE(xa) - 1.5), PT(xb, CAP_EDGE(xb) - 1.5), 3.2, 3.2, {{0, r > 0.55 and ROT_D or RED_D, 3.4}}, {wander=1.1, phase=i, load=0.8, bow=(i % 2 == 0) and 1.6 or -1.6})
  end
end
edge_line(-250, 246)
dry_all{PT(-100, CAP_EDGE(-100) - 1.5), PT(150, CAP_EDGE(150) - 1.5)}
-- flaps: {x along the edge, width, how far it hangs, lean of its tip}
FLAPS = {{-128, 30, 40, -9}, {52, 22, 26, 8}, {186, 16, 18, -4}}
for i, f in ipairs(FLAPS) do
  local x, w, h, lean = f[1], f[2], f[3], f[4]
  local pts = {PT(x - w / 2, CAP_EDGE(x - w / 2) + 3), PT(x + w / 2, CAP_EDGE(x + w / 2) + 3), PT(x + w * 0.3 + lean * 0.5, CAP_EDGE(x) - h * 0.55), PT(x + lean, CAP_EDGE(x) - h), PT(x - w * 0.34 + lean * 0.3, CAP_EDGE(x) - h * 0.5)}
  local m = poly(pts, true)
  local c = PT(x + lean * 0.4, CAP_EDGE(x) - h * 0.4)
  local r = ROT(c[1], c[2])
  -- its shadow on the flesh first, down and to the right
  local shp = {}; for k, p in ipairs(pts) do shp[k] = {p[1] + 5, p[2] + 6} end
  local sh = (poly(shp, true) - m):soften(3)
  work(sh * FLESHM, {hand="glaze", pile=(r > 0.55) and FL_BRD or FL_H, coverage=1.0, angle=0.6})
  lay(m, (r > 0.55) and ROT_M or RED_M, {w=4, angle=UP, jitter=0.3, length={6, 16}, cov=3, passes=2, at={c}})
  -- the light along its left side
  member(pts[1], pts[4], 2.6, 2.2, {{0.15, (r > 0.55) and ROT_L or RED_L, 2.6}}, {wander=0.5, load=0.7})
end
