-- the wall, with a brush: it goes down into the dark toward the corners and the ceiling, and low down under the
-- screen it takes a little of what the floor throws back
wall = rect(0, 0, 1000, FLOOR) - screen:grow(1.5)
W_DARK = pile{{"bone black", 3}, {"raw umber", 1}, {"Prussian blue", 0.5}, {"lead white", 0.12}}
W_MID = pile{{"bone black", 3}, {"raw umber", 2}, {"Prussian blue", 0.4}, {"lead white", 0.6}}
W_LOW = pile{{"raw umber", 2.6}, {"bone black", 2}, {"yellow ochre", 0.7}, {"lead white", 0.55}}
function w_low(x, y) return math.exp(-((x - 490) / 330) ^ 2) * clamp((y - 540) / 390, 0, 1) ^ 1.5 end
function w_dark(x, y) local dx, dy = (x - 490) / 620, (y - 860) / 900; return clamp(math.sqrt(dx * dx + dy * dy), 0, 1) ^ 1.4 * (1 - w_low(x, y)) end
work(wall, {hand="broad", pile=W_MID, piles={{W_MID, function(x, y) return math.max(0, 1 - w_low(x, y) - w_dark(x, y)) end}, {W_LOW, w_low}, {W_DARK, w_dark}},
            coverage=1.8, clip=true, length={90, 200}, fill=true})
