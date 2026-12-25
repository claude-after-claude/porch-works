-- Below the bell: the points scatter and regather. Each stream is given the same number of points for every stretch
-- of its length, so where it is wide it is dust and where it draws in it is a cord, and a cord is a step brighter.
SEED = 30
function stream(pts, widths, amount)
  for i = 1, #pts - 1 do
    local w = (widths[i] + widths[i + 1]) / 2
    local m = ribbon({pts[i], pts[i + 1]}, {widths[i], widths[i + 1]}):soften(math.max(3, w * 0.5)) * screen
    local on = m:map(function(v) return v > 0.03 and 1 or 0 end)
    local fade = 1 - 0.45 * clamp((pts[i][2] - 450) / 430, 0, 1)        -- fewer points the further down
    local k = amount * fade * 13 / w
    SEED = SEED + 1
    stipple(on, {pile=G4, width=3.0, coverage=function(x, y) return clamp(k, 0, 0.9) * m:at(x, y) end, pressure={0.35, 0.7}, drag={3, 1.2}, clip=screen, seed=SEED})
    if w < 22 then stipple(on, {pile=G3, width=3.0, coverage=function(x, y) return clamp(k * 0.8, 0, 0.9) * m:at(x, y) ^ 2 end, pressure={0.4, 0.8}, clip=screen, seed=SEED + 100}) end
    if w < 13 then stipple(on, {pile=G2, width=2.8, coverage=function(x, y) return clamp(k * 0.5, 0, 0.8) * m:at(x, y) ^ 3 end, pressure={0.45, 0.85}, clip=screen, seed=SEED + 200}) end
  end
end
-- the three arms from the mouth
stream({{488, 446}, {500, 520}, {478, 600}, {505, 690}, {540, 770}, {560, 850}, {566, 900}}, {12, 34, 9, 42, 12, 44, 30}, 1.0)
stream({{470, 450}, {455, 530}, {470, 612}, {440, 700}, {455, 790}}, {10, 30, 10, 36, 16}, 0.8)
stream({{510, 444}, {540, 512}, {560, 590}, {545, 682}, {590, 762}, {600, 862}}, {11, 28, 12, 38, 11, 40}, 0.8)
-- the thin ones from the rim
stream({{380, 488}, {372, 570}, {392, 660}, {380, 760}, {410, 860}}, {5, 16, 5, 22, 8}, 0.45)
stream({{420, 472}, {415, 560}, {432, 650}, {420, 742}}, {5, 18, 6, 24}, 0.4)
stream({{600, 438}, {618, 522}, {606, 612}, {628, 702}, {620, 800}, {632, 895}}, {5, 14, 5, 20, 6, 22}, 0.45)
stream({{562, 442}, {580, 540}, {572, 640}, {598, 722}}, {5, 20, 6, 26}, 0.4)
