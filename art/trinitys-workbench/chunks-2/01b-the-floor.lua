-- THE FLOOR, in two tones: the aisle in the greenhouse's own light, and the cool shade under the bench, with no
-- line between them (the shade deepens over forty centimetres as the floor goes in under the top).
AISLE = pile{{"lead white", 2.4}, {"raw umber", 2}, {"bone black", 0.7}, {"burnt sienna", 0.35}, {"yellow ochre", 0.4}, name="aisle"}       -- 119,100,91
AISLE_L = pile{{"lead white", 3.6}, {"raw umber", 1.7}, {"bone black", 0.4}, {"burnt sienna", 0.3}, {"yellow ochre", 0.5}, name="aisle far"} -- 144,121,108
UNDER = pile{{"lead white", 1.4}, {"bone black", 2}, {"cobalt blue", 0.25}, {"raw umber", 0.6}, name="under the bench"}                   -- 53,56,59
UNDER_L = pile{{"lead white", 2.2}, {"bone black", 1.5}, {"cobalt blue", 0.2}, {"raw umber", 0.7}, name="shade, nearer the front"}        -- 71,73,77
floorm = rect(0, FAR, 1000, 1000 - FAR)
function shade(x, y) return clamp((1.08 - depth(y)) / 0.42, 0, 1) end              -- 0 in the aisle, 1 well under the bench
function f_far(x, y) return (1 - shade(x, y)) * clamp((depth(y) - 1.5) / 0.8, 0, 1) end
function f_aisle(x, y) return (1 - shade(x, y)) * (1 - clamp((depth(y) - 1.5) / 0.8, 0, 1)) end
function f_ul(x, y) local s = shade(x, y); return s * (1 - s) * 1.1 + 0.25 * s * clamp((0.5 - depth(y)) / 0.3, 0, 1) end
function f_u(x, y) local s = shade(x, y); return s * s end
work(floorm, {hand="body", tool="filbert 16", pile=AISLE, piles={{AISLE_L, f_far}, {AISLE, f_aisle}, {UNDER_L, f_ul}, {UNDER, f_u}},
              coverage=2.5, clip=true, angle=0, angle_jitter=0.05, length={90, 220}, mix_jitter=0.04, fill=true})
blend(floorm, {angle=0})
