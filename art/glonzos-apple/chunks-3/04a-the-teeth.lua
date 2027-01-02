-- THE TEETH are tooth marks: the last bite, along the bottom of the flesh, still wet. The first time I drew each tooth
-- (a light block with a grey side and a bar across its top) and got a row of price tags. A row of teeth is the gaps:
-- the walls between one tooth's groove and the next, in shadow, widest at the bottom and gone before the top. The
-- two outer marks are the fangs: they went on down and tore the skin of the base open.
WET = pile{{"lead white", 9}, {"Naples yellow", 0.5}, name="wet flesh"}                 -- 237,220,163
local function mid(a, b, t) return {a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t} end
-- the fangs first: flesh showing through the skin, paler at the top, browner toward the point; three coats on the dark
for _, t in ipairs(TEETH) do if t.fang then
  local P = t.pts; local m = poly(P)
  local cx, cy = centroid(P); local y0, y1 = P[1][2], P[4][2]
  local piles = {{FL_L, function(x, y) return math.max(0.004, 1 - (y - y0) / (y1 - y0) * 1.5) end}, {FL_BR, function(x, y) return math.max(0.004, (y - y0) / (y1 - y0) * 1.3 - 0.2) end}}
  for pass = 1, 3 do lay(m, FL_M, {w=4, angle=UP, jitter=0.2, mj=0.08, length={8, 22}, cov=3, piles=piles}); dry_all{{cx, cy}, mid(P[3], P[5], 0.5)} end
  -- the skin's cut edge down its left side, in shadow
  work(ribbon({mid(P[1], P[5], 0.75), P[5], mid(P[5], P[4], 0.6)}, {1.5, 3.2, 2}):soften(1.2), {hand="body", tool={kind="filbert", width=3, lay=2.4}, pile=RED_D, coverage=2.4, clip=true, angle=UP, length={5, 12}, fill=true})
end end
dry_all{PT(-120, -200)}
-- a light on each tooth, soft all round
for i, t in ipairs(TEETH) do if not t.fang then
  local P = t.pts; local cx, cy = centroid(P)
  local r = ROT(cx, cy)
  local m = poly(P):shrink(2.2):soften(3.5)
  lay(m, (r > 0.62) and FL_BR or ((i % 3 == 0) and WET or FL_L), {w=4, angle=UP + LEAN, jitter=0.2, mj=0.05, length={8, 20}, cov=2.4})
end end
dry_all{PT(-60, -130), PT(60, -130)}
-- the gaps
for i = 1, #TEETH + 1 do
  local L, R = TEETH[i - 1], TEETH[i]
  local top, bot
  if L and R then top = mid(L.pts[2], R.pts[1], 0.5); bot = mid(L.pts[3], R.pts[#R.pts], 0.5)
  elseif R then top = {R.pts[1][1] - 2, R.pts[1][2]}; bot = {R.pts[#R.pts][1] - 2, R.pts[#R.pts][2]}
  else top = {L.pts[2][1] + 2, L.pts[2][2]}; bot = {L.pts[3][1] + 2, L.pts[3][2]} end
  local r = ROT(top[1], top[2])
  local up = mid(bot, top, 0.86)
  local gap = ribbon({up, mid(bot, top, 0.45), bot}, {0.8, 2.6, 4.4}):soften(1.6)
  work(gap, {hand="body", tool={kind="filbert", width=3, lay=2.3}, pile=(r > 0.62) and FL_BRD or FL_SH, coverage=2.4, clip=true, angle=UP, length={5, 12}, fill=true})
  local foot = ribbon({mid(bot, top, 0.3), bot}, {1.2, 3.2}):soften(1.2)
  work(foot, {hand="body", tool={kind="filbert", width=2.6, lay=2.3}, pile=SOCK, coverage=2.2, clip=true, angle=UP, length={4, 9}, fill=true})
end
