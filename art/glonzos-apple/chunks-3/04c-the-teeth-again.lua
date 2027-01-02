-- THE TEETH AGAIN. At full size each gap was a grey pin with a dark head. Tooth marks lie side by side and touch: so
-- the lights go on again, wider, edge to edge, and what parts one from the next is only a brown crease, widest at the
-- foot and gone by halfway up.
FL_L2 = pile{{"lead white", 10}, {"Naples yellow", 0.6}, {"viridian", 0.03}, name="flesh, lit, for the teeth"}
WET2 = pile{{"lead white", 9}, {"Naples yellow", 0.5}, name="wet flesh, for the teeth"}
local function mid(a, b, t) return {a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t} end
local ats = {}
for i, t in ipairs(TEETH) do
  local P = t.pts; local cx, cy = centroid(P); ats[#ats + 1] = {cx, cy}
  local r = ROT(cx, cy)
  local m = poly(P):grow(1.7)
  if t.fang then
    local y0, y1 = P[1][2], P[4][2]
    local piles = {{FL_L2, function(x, y) return math.max(0.004, 1 - (y - y0) / (y1 - y0) * 1.5) end}, {FL_BR, function(x, y) return math.max(0.004, (y - y0) / (y1 - y0) * 1.3 - 0.2) end}}
    for pass = 1, 2 do lay(poly(P):grow(1.0), FL_L2, {w=4, angle=UP, jitter=0.2, mj=0.08, length={8, 22}, cov=3, piles=piles}); dry_all{{cx, cy}} end
  else
    lay(m, (r > 0.62) and FL_BR or ((i % 3 == 0) and WET2 or FL_L2), {w=4, angle=UP + LEAN, jitter=0.2, mj=0.05, length={8, 20}, cov=3})
  end
end
dry_all(ats)
for i, t in ipairs(TEETH) do if not t.fang then
  local P = t.pts; local cx, cy = centroid(P); local r = ROT(cx, cy)
  lay(poly(P):grow(1.7), (r > 0.62) and FL_BR or ((i % 3 == 0) and WET2 or FL_L2), {w=4, angle=UP + LEAN, jitter=0.2, mj=0.05, length={8, 20}, cov=3})
end end
dry_all(ats)
for i = 2, #TEETH do
  local L, R = TEETH[i - 1], TEETH[i]
  local top = mid(L.pts[2], R.pts[1], 0.5)
  local bot = mid(L.pts[3], R.pts[#R.pts], 0.5)
  if L.fang then bot = R.pts[#R.pts] end
  if R.fang then bot = L.pts[3] end
  local crease = ribbon({mid(bot, top, 0.55), mid(bot, top, 0.28), bot}, {0.5, 2.0, 3.4}):soften(1)
  work(crease, {hand="body", tool={kind="filbert", width=2.6, lay=2.3}, pile=FL_BRD, coverage=2.4, clip=true, angle=UP, length={4, 10}, fill=true})
end
