wait(6 * 24 * 60)
tube = pile{{"bone black", 2}, {"raw umber", 1}, {"Prussian blue", 0.3}, name="tube"}
work(everywhere() - ellipse(500, 500, 652, 652), {hand="body", pile=tube, coverage=2.6, fill=true, edge="soft", length={20, 60},
     angle=function(x, y) return math.atan(y - 500, x - 500) + math.pi / 2 end})
