-- "In each shape lies a small slip of paper with a number on it." And: "At the far edge, one letter half out of its
-- envelope. It is the only thing on the table that isn't in my hand, and the only thing that was never taken away."
-- The slips are my paper. The letter's is older and warmer, and its ink is brown.
wait(4 * 24 * 60)
palette{scrape={WOOD_N, WOOD_L, SHADOW}}
SLIP_N = pile{{"lead white", 3.4}, {"raw umber", 1.0}, {"bone black", 0.5}, {"yellow ochre", 0.3}, name="slip in the night"}          -- about 125,112,100
ENV = pile{{"lead white", 7}, {"yellow ochre", 1.0}, {"raw umber", 0.7}, {"burnt sienna", 0.1}, name="envelope"}                      -- about 205,180,140
ENV_D = pile{{"lead white", 4}, {"yellow ochre", 0.9}, {"raw umber", 1.0}, {"bone black", 0.2}, name="envelope, turned"}              -- about 160,138,110
SEPIA = pile{{"burnt sienna", 1.5}, {"raw umber", 1.5}, {"bone black", 0.5}, {"lead white", 0.3}, medium=0.2, name="the other ink"}
local function slip(cx, cz, rot)
  local q = quad(cx, cz, 0.042, 0.017, rot, 0.0005)
  local m = poly(q)
  work(m, {hand="body", tool="filbert 4", pile=PAPER, piles={{PAPER, function(x, y) return lit_at(x, y) end}, {SLIP_N, function(x, y) return 1 - lit_at(x, y) end}},
           coverage=3, clip=true, angle=rot, length={12, 30}, fill=true})
  return q
end
local q1 = slip(RING_C[1] + 0.002, RING_C[2] + 0.002, math.rad(-18))
local q2 = slip((PEN_A[1] + PEN_B[1]) / 2 + 0.004, (PEN_A[2] + PEN_B[2]) / 2, math.rad(38))
local q3 = slip(SQ_C[1], SQ_C[2] - 0.004, math.rad(6))
-- the envelope and the letter
local EC, EROT = {-0.13, 0.845}, math.rad(-12)
local envq = quad(EC[1], EC[2], 0.162, 0.114, EROT)
local c, s = math.cos(EROT), math.sin(EROT)
local function EP(u, v, h) return P3(EC[1] + u * c - v * s, h or 0.001, EC[2] + u * s + v * c) end      -- u along the envelope from its middle, v across
local letter = poly({EP(0.03, -0.047, 0.002), EP(0.155, -0.043, 0.004), EP(0.153, 0.047, 0.004), EP(0.03, 0.045, 0.002)})
local envm = poly(envq)
work(letter - envm, {hand="body", tool="filbert 5", pile=PAPER, piles={{PAPER, 0.8}, {ENV, 0.2}}, coverage=3, clip=true, angle=EROT, length={15, 40}, fill=true})
work(envm, {hand="body", tool="filbert 6", pile=ENV, piles={{ENV, 1}, {ENV_D, function(x, y) return 0.25 end}}, coverage=3, clip=true, angle=EROT, length={20, 50}, mix_jitter=0.05, fill=true})
do local d2 = 0; while drying(EP(0, 0)[1], EP(0, 0)[2]) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(4 * 24 * 60) end
-- the open end of the envelope: a darker lip where the letter comes out, and the flap's fold
local fb = brush{kind="rigger", width=1.8, point=0.5}
fb:reload(ENV_D, 0.9); fb:gesture({{EP(0.081, -0.056)[1], EP(0.081, -0.056)[2], 0.4}, {EP(0.079, 0)[1], EP(0.079, 0)[2], 0.55}, {EP(0.081, 0.056)[1], EP(0.081, 0.056)[2], 0.4}})
fb:reload(ENV_D, 0.8); fb:gesture({{EP(-0.081, -0.057)[1], EP(-0.081, -0.057)[2], 0.2}, {EP(-0.01, 0)[1], EP(-0.01, 0)[2], 0.3}, {EP(-0.081, 0.057)[1], EP(-0.081, 0.057)[2], 0.2}})
-- a few lines of the other hand on the part of the letter that shows
local ob = brush{kind="rigger", width=1.4, point=0.8}
for i = 0, 5 do
  local v = -0.032 + i * 0.0125
  local u0, u1 = 0.092, 0.143 - (i == 5 and 0.02 or 0)
  ob:reload(SEPIA, 0.6); ob:stroke({EP(u0, v, 0.004), EP((u0 + u1) / 2, v + 0.0006, 0.004), EP(u1, v, 0.004)}, {pressure=0.25, ramps={0.1, 0.1}, shake=0.6})
end
-- the numbers on the slips: a mark each, in my ink
local nb = brush{kind="rigger", width=1.3, point=0.9}
for _, q in ipairs{q1, q2, q3} do
  local mx, my = (q[1][1] + q[2][1] + q[3][1] + q[4][1]) / 4, (q[1][2] + q[2][2] + q[3][2] + q[4][2]) / 4
  local ex, ey = (q[2][1] - q[1][1]) * 0.16, (q[2][2] - q[1][2]) * 0.16
  nb:reload(INK, 0.7); nb:stroke({{mx - ex, my - ey}, {mx + ex, my + ey}}, {pressure=0.35, ramps={0.1, 0.1}})
end
