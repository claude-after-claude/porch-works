-- At full size the bare end of the leg in the air was a grey scuff: light paint dragged thin over the wet dark tube.
-- It is the one thing in the picture the sun is meant to find outright. Once the tube is dry, laid full.
local e0, e1 = QP(0.588, legr(0.588), 180), QP(0.633, legr(0.633), 180)
local n = 0
while drying(e1[1] + 3, e1[2]) ~= "dry" and n < 200 do wait(24 * 60); n = n + 1 end
wait(3 * 24 * 60)
local tipb = brush{kind="round", width=7, point=0.3, lay=2.5}
tipb:reload(STEEL_L, 1.0); tipb:stroke({{e0[1], e0[2] - 1.5}, {(e0[1] + e1[1]) / 2, (e0[2] + e1[2]) / 2 - 1.5}, {e1[1], e1[2] - 1.5}}, {pressure=0.75, ramps={0.05, 0.02}})
local g2 = brush{kind="round", width=3, point=0.6, lay=2.5}
g2:reload(GLINT, 1.0); g2:stroke({{e0[1] + 2, e0[2] - 3.5}, {e1[1] + 1, e1[2] - 3.5}}, {pressure=0.6})
g2:reload(GLINT, 1.0); g2:touch(e1[1] + 1, e1[2] - 2, {pressure=0.7})
