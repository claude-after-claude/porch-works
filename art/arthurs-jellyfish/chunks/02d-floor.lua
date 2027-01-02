floor = rect(0, FLOOR, 1000, 1250 - FLOOR)
F_DARK = pile{{"bone black", 3}, {"raw umber", 1.2}, {"Prussian blue", 0.3}}
F_LIT = pile{{"raw umber", 2.5}, {"yellow ochre", 2.2}, {"raw sienna", 0.8}, {"bone black", 0.3}, {"lead white", 0.3}}
function lit(x, y)                                   -- how much of the screen's light reaches the boards here
  local dx, dy = (x - 490) / (260 + 1.1 * (y - FLOOR)), (y - FLOOR) / 300
  return clamp(1.25 * math.exp(-(dx * dx) - dy * 1.2), 0, 1)
end
work(floor, {hand="broad", pile=F_DARK, piles={{F_DARK, function(x, y) return 1 - lit(x, y) end}, {F_LIT, lit}},
             coverage=2, clip=true, angle=0, length={120, 260}, fill=true})
