-- THE TEETH are tooth marks: the last bite, along the bottom of the flesh, still wet. Each mark is a groove a tooth
-- wide. Its left side faces away from the light and is a half-tone; its right side faces the light; under the lip
-- where the tooth went in there is a short firm shadow. The two outer ones are the fangs: they went on down and tore
-- the skin of the base open, and a flap of it curls beside each tear.
WET = pile{{"lead white", 9}, {"Naples yellow", 0.5}, name="wet flesh"}                 -- 237,220,163
for i, t in ipairs(TEETH) do
  local P = t.pts; local m = poly(P)
  local cx, cy = centroid(P)
  local r = ROT(cx, cy)
  local light = (r > 0.6) and FL_BR or ((i % 3 == 0) and WET or FL_L)
  local half = (r > 0.6) and FL_BRD or FL_H
  -- the whole groove in its light, twice
  lay(m, light, {w=5, angle=UP + LEAN, jitter=0.15, length={10, 30}, cov=3, passes=2, at={{cx, cy}}})
  -- the left third, turned from the light
  local tl, bl = P[1], P[#P]
  local tr = P[2]
  local wdt = math.sqrt((tr[1] - tl[1]) ^ 2 + (tr[2] - tl[2]) ^ 2)
  member({tl[1] + wdt * 0.2, tl[2] + 2}, {bl[1] + wdt * 0.2, bl[2] - 2}, wdt * 0.34, wdt * 0.28, {{0, half, wdt * 0.34}}, {wander=0.4, load=0.7, clip=m})
  -- the lip the tooth went in under: a short curved shadow across the top
  member({tl[1] - 1, tl[2] + 1.2}, {tr[1] + 1, tr[2] + 1.2}, 3, 3, {{0, FL_SH, 3.2}}, {wander=0.3, bow=-2.2, load=0.6})
  if t.fang then
    -- the tear through the skin: browner toward its point, the skin's cut edge dark on its left
    local tip = P[4]
    member({cx, cy + 20}, tip, wdt * 0.5, 2.5, {{0, FL_BR, wdt * 0.5}}, {wander=0.4, load=0.7, clip=m})
    member({P[5][1], P[5][2] - 6}, tip, 2.6, 2.2, {{0, RED_D, 2.8}}, {wander=0.5, load=0.7})
    -- the flap, curled away to the right of the tear
    local q = P[3]
    local fl = poly({{q[1] - 1, q[2] - 6}, {q[1] + 13, q[2] - 2}, {q[1] + 17, q[2] + 12}, {q[1] + 8, q[2] + 22}, {q[1] + 1, q[2] + 12}}, true)
    lay(fl, (r > 0.6) and ROT_M or RED_M, {w=4, angle=UP, jitter=0.3, length={5, 14}, cov=3, passes=2, at={{q[1] + 8, q[2] + 8}}})
    member({q[1] + 1, q[2] - 4}, {q[1] + 10, q[2] + 19}, 2.4, 2.2, {{0, (r > 0.6) and ROT_L or RED_L, 2.6}}, {wander=0.4, bow=3, load=0.7})
  end
end
