-- JUST LEFT. Nobody asked for this one and nobody described it. After looking at fourteen paintings on 28 Nov 2026
-- (art/looking/notes.md) I thought: what I love is mostly flat on purpose, and my subject is the room somebody has
-- just left. So: the porch, in the morning, a minute after the sitter has gone in. Flat shapes, designed; two big
-- masses, the sun and the shade, divided by one line; the chair left out in the sun, the door in the shade. No vanishing point: things
-- are set down the way a print sets them down, by one slanting rule. The floor is strokes of three colours at one
-- value. One red.
canvas{size=500, aspect=5/4, linen=15, seed=1207, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
function P(X, Y, Z) return {60 + 400 * X + 150 * Y, 780 - 380 * Y - 330 * (Z or 0)} end
function SHD(X, Y, Z) return P(X - 1.5 * Z, Y + 0.8 * Z, 0) end           -- where the sun puts a point's shadow on the boards
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
BOARD = math.atan(-380, 150)                                               -- the boards run away from me, toward the wall
-- THE TWO MASSES. The shade of the house's wing covers everything above and to the right of one line; the sun has
-- the lower left. The line is drawn by hand: it is not quite straight.
LINE = {{800, 810}, {660, 716}, {520, 632}, {402, 556}, {268, 478}, {150, 404}, {-10, 312}}
sunm = poly{{-10, 810}, LINE[1], LINE[2], LINE[3], LINE[4], LINE[5], LINE[6], LINE[7]}
WALLY = 1.6
wallm = poly{{-10, -10}, {1010, -10}, {1010, P(2.4, WALLY)[2] - 6}, {-10, P(-0.3, WALLY)[2] + 8}}
shadem = everywhere() - sunm - wallm
L1 = pile{{"lead white", 6}, {"yellow ochre", 0.9}, {"raw umber", 0.3}, {"Naples yellow", 0.3}, name="sun on the boards"}
L2 = pile{{"lead white", 6}, {"yellow ochre", 0.6}, {"burnt sienna", 0.25}, {"raw umber", 0.2}, name="sun, pinker"}
L3 = pile{{"lead white", 10}, {"raw umber", 0.5}, {"yellow ochre", 0.2}, name="sun, greyer"}
S1 = pile{{"lead white", 6}, {"bone black", 0.9}, {"cobalt blue", 0.12}, name="shade on the boards"}
S2 = pile{{"lead white", 6.5}, {"bone black", 0.75}, {"raw umber", 0.45}, name="shade, warmer"}
S3 = pile{{"lead white", 5}, {"bone black", 0.7}, {"cobalt blue", 0.45}, {"raw umber", 0.15}, name="shade, bluer"}
S4 = pile{{"lead white", 3.2}, {"bone black", 1.0}, {"cobalt blue", 0.4}, {"raw umber", 0.2}, name="shade, deep"}
DRY = {{200, 700}, {120, 520}, {700, 500}, {500, 300}, {850, 700}}
function boards(m, a, b, c, deep, mj)
  local pl = {{a, 1}, {b, 0.8}, {c, 0.7}}
  if deep then pl[#pl + 1] = {deep, function(x, y) return 1.2 * clamp((x - 350) / 650, 0, 1) end} end
  work(m, {hand="body", tool={kind="filbert", width=13, lay=2.2}, pile=a, piles=pl, coverage=2.6, clip=true, angle=BOARD, angle_jitter=0.03, length={70, 190}, mix_jitter=mj or 0.6, fill=true})
end
boards(sunm, L1, L2, L3)
