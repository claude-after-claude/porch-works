-- My patch on the wall is a rectangle, darker than the wall round it: the same mistake as on the table yesterday.
-- A lighter mix worked loosely across and beyond it, soft at its edges, clipped only where the fruit is.
wallish = pile{{"raw umber", 2.2}, {"Prussian blue", 0.5}, {"burnt sienna", 0.3}, {"lead white", 0.75}, name="wallish"}
keep = rect(20, 440, 150, 320)
work(ribbon({{60, 500}, {110, 610}, {70, 720}}, 170), {hand="broad", angle=0.6, angle_jitter=0.6, coverage=1.5, fill=true, clip=keep,
     edge="lost", length={50, 130}, piles={{wallish, function(x, y) return 0.7 end}, {bg_dark, function(x, y) return 0.3 end}}})
