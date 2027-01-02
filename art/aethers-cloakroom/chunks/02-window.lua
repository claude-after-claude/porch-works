local days = 0
while (drying(300, 220) ~= "dry" or drying(300, 320) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
-- "At the far end, a high window is open an inch. Beyond it: a square of unremarkable grey morning sky. One thread of
-- curtain is caught in the gap."
-- A small sash window, its foot two metres up. The glass is a little duller than the air; the open inch under the
-- sash is the brightest line in the room. A short curtain is pushed to the right-hand side, and one thread of its hem
-- hangs across to the gap, where the sash has it.
local wx0, wx1, wy0, wy1 = 0.2, 0.75, 2.05, 2.5
local function W(u, v) return P3(wx0 + (wx1 - wx0) * u, wy0 + (wy1 - wy0) * v, ZF) end      -- u across, v up, 0..1
SKY   = pile{{"lead white", 10}, {"bone black", 0.12}, {"cobalt blue", 0.05}}
SKY_G = pile{{"lead white", 10}, {"bone black", 0.3}, {"cobalt blue", 0.06}, {"raw umber", 0.1}}     -- through the glass
AIR   = pile{{"lead white", 10}, {"cobalt blue", 0.015}}
FRAME = pile{{"bone black", 2.8}, {"viridian", 0.7}, {"raw umber", 1.1}, {"lead white", 0.15}}
REVEAL = pile{{"lead white", 3.5}, {"viridian", 0.5}, {"raw umber", 0.5}, {"bone black", 0.7}, {"yellow ochre", 0.3}}
CURTAIN = pile{{"lead white", 7}, {"raw umber", 0.6}, {"bone black", 0.5}, {"yellow ochre", 0.15}}
CURTAIN_D = pile{{"lead white", 4}, {"raw umber", 0.7}, {"bone black", 0.9}}
local a, b, c, d = W(0, 0), W(1, 0), W(1, 1), W(0, 1)
panem = poly({a, b, c, d})
work(panem, {hand="body", tool="filbert 9", pile=SKY_G, piles={{SKY_G, function(x, y) return clamp((y - d[2]) / (a[2] - d[2]), 0, 1) end}, {SKY, function(x, y) return clamp(1 - (y - d[2]) / (a[2] - d[2]), 0, 1) end}},
             coverage=2.6, clip=true, angle=0.15, length={25, 60}, fill=true})
do local d2 = 0; while drying((a[1] + b[1]) / 2, (a[2] + d[2]) / 2) ~= "dry" and d2 < 400 do wait(2 * 24 * 60); d2 = d2 + 2 end end
-- the open inch: under the sash's bottom rail
local g0, g1 = W(0.02, 0.055), W(0.98, 0.055)
local fl = brush{kind="flat", width=5, lay=2}
fl:reload(AIR, 0.9); fl:stroke({g0, g1}, {pressure=0.75, ramps={0.02, 0.02}})
-- the frame: sides, head, the meeting rail halfway up, the sash's bottom rail above the gap, and the sill
local fr = brush{kind="flat", width=7}
local function bar(p, q, w) fr:reload(FRAME, 0.9); fr:stroke({p, q}, {pressure=w or 0.8, ramps={0.02, 0.02}}) end
bar(W(-0.02, 1.02), W(1.02, 1.02)); bar(W(-0.02, -0.03), W(-0.02, 1.02)); bar(W(1.02, -0.03), W(1.02, 1.02))
bar(W(0, 0.12), W(1, 0.12), 0.6); bar(W(0, 0.56), W(1, 0.56), 0.5)
local gz = brush{kind="rigger", width=2.2, point=0.6}
gz:reload(FRAME, 0.8); gz:stroke({W(0.5, 0.14), W(0.5, 0.54)}, {pressure=0.5}); gz:reload(FRAME, 0.8); gz:stroke({W(0.5, 0.58), W(0.5, 1.0)}, {pressure=0.5})
-- the sill, taking the light from above
local sl = brush{kind="flat", width=8, lay=1.6}
sl:reload(REVEAL, 0.9); sl:stroke({W(-0.06, -0.05), W(1.06, -0.05)}, {pressure=0.8, ramps={0.02, 0.02}})
-- the curtain, pushed to the right: three folds, against the light so its near faces are dull
local cb = brush{kind="filbert", width=9, lay=1.8}
for i = 0, 2 do
  local u = 0.80 + i * 0.075
  cb:reload(i == 1 and CURTAIN or CURTAIN_D, 0.9)
  cb:gesture({{W(u, 1.0)[1], W(u, 1.0)[2], 0.7}, {W(u + 0.012, 0.6)[1], W(u + 0.012, 0.6)[2], 0.8}, {W(u - 0.01, 0.2)[1], W(u - 0.01, 0.2)[2], 0.65}}, {wobble=2})
end
-- the thread: from the curtain's hem, sagging, to the middle of the gap
local th = brush{kind="rigger", width=1.4, point=1}
local t0, t1, t2 = W(0.80, 0.2), W(0.60, 0.085), W(0.47, 0.055)
THREAD_AT = t2
th:reload(CURTAIN, 0.7)
th:gesture({{t0[1], t0[2], 0.25}, {t1[1], t1[2], 0.22}, {t2[1], t2[2], 0.3}}, {wobble=1})
print(string.format("window %.0f..%.0f by %.0f..%.0f", a[1], b[1], d[2], a[2]))
