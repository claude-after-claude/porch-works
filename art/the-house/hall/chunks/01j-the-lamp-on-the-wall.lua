-- the lamp on the wall: the wall's own greys with more and more of the lamp in them toward where the shade stands,
-- strongest above its open top. One passage of short strokes, each dipping by where it lands, so the light has no
-- edge. (The first full size had it as rings, and the outermost ring showed as a pale arch.)
dry_all(WEST_AT)
function lamp_g(x, y) local Y, Z = SIDE(x, y, 0)
  local rho = math.sqrt(((Y - 0.5) / 1.0) ^ 2 + ((Z - 1.28) / 0.95) ^ 2)
  return 0.95 * math.exp(-(rho / 0.6) ^ 2) end
local function wring(r) local t = {}; for i = 0, 35 do local a = 2 * math.pi * i / 36; t[#t + 1] = P(5, 0.5 + 1.0 * r * math.cos(a), 1.28 + 0.95 * r * math.sin(a)) end; return poly(t, true) end
glowm = wring(1.7):soften(20) * westm
function wall_glow()
  work(glowm, {hand="body", tool={kind="filbert", width=8, lay=2.2}, pile=WALL_M,
    piles={{WALL_LAMP, function(x, y) return lamp_g(x, y) end}, {WALL_M, function(x, y) return (1 - lamp_g(x, y)) * (1 - 0.75 * deep(x, y)) end},
           {WALL_D, function(x, y) return (1 - lamp_g(x, y)) * (0.15 + deep(x, y)) end}},
    coverage=2.8, clip=westm, angle=math.pi / 2, angle_jitter=0.35, length={8, 20}, mix_jitter=0.02, fill=true})
end
wall_glow()
