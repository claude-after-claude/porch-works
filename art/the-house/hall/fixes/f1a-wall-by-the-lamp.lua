-- CORRECTION 1 on the first full size: the lamp's glow on the wall was laid as rings and the outermost showed as a
-- pale scalloped arch. Here the wall by the lamp is laid again in its own greys (everything but the lamp, the
-- cabinet and the hooks); the next steps put the glow back as one edgeless passage (chunks/01j as rewritten).
WALL_M = pile{{"lead white", 5}, {"raw umber", 1.2}, {"bone black", 0.45}, {"yellow ochre", 0.35}, name="west wall"}
WALL_D = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"bone black", 0.8}, {"cobalt blue", 0.08}, name="west wall, down the hall"}
WALL_LAMP = pile{{"lead white", 6}, {"yellow ochre", 1.5}, {"raw umber", 0.6}, {"burnt sienna", 0.2}, name="west wall, in the lamp"}
local function ring(X, Y, Z, r, n) local t = {}; for i = 0, n - 1 do local a = 2 * math.pi * i / n; t[#t + 1] = P(X + r * math.cos(a), Y + r * math.sin(a), Z) end; return t end
local function wring(r) local t = {}; for i = 0, 35 do local a = 2 * math.pi * i / 36; t[#t + 1] = P(5, 0.94 + 1.05 * r * math.cos(a), 1.5 + 0.95 * r * math.sin(a)) end; return poly(t, true) end
local lampm = (lamp_shade + lamp_top + ribbon({P(5.25, 0.94, 0.95), P(5.25, 0.94, 1.25)}, 3.2) + poly(ring(5.25, 0.94, 0.955, 0.075, 16))):grow(2.5)
westm = G("hall/west", "hall/west:above") * poly{P(5, -0.14, -0.2), P(5, 2.46, -0.2), P(5, 2.46, 12), P(5, -0.14, 12)} - lampm
fixm = wring(2.0):soften(14) * westm
function fix_base()
  lay(fixm, WALL_M, {w=12, angle=math.pi / 2, length={18, 46}, jitter=0.12, mj=0.04,
    piles={{WALL_M, function(x, y) return 1 - 0.75 * deep(x, y) end}, {WALL_D, function(x, y) return 0.15 + deep(x, y) end}}})
end
dry_all({P(5, 0.94, 1.9), P(5, 1.6, 1.5), P(5, 0.5, 1.2), P(5, 0.94, 2.4), P(5, 0.3, 2.6)})
fix_base()
