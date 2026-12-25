work(rect(0, SILL, 1000, FAR - SILL), {hand="body", tool="filbert 14", pile=PLINTH, coverage=2.2, clip=true, angle=0, length={60, 150}, fill=true})
-- the boards run along the aisle. In the aisle they are a worn warm brown in daylight; from the bench's front toward
-- me they go blue-grey and then dark.
B_AISLE = pile{{"raw umber", 3}, {"burnt sienna", 0.7}, {"lead white", 1.6}, {"yellow ochre", 0.6}, {"bone black", 0.4}}
B_SHADE = pile{{"bone black", 2.2}, {"cobalt blue", 0.9}, {"raw umber", 1.6}, {"lead white", 0.8}}
B_DEEP = pile{{"bone black", 3}, {"cobalt blue", 0.7}, {"raw umber", 1.2}, {"lead white", 0.25}}
floorm = rect(0, FAR, 1000, 1000 - FAR)
function w_aisle(x, y) return 1 - smoothstep(FRONT - 22, FRONT + 30, y) end
function w_deep(x, y) return clamp((y - FRONT - 50) / 320, 0, 1) end
work(floorm, {hand="body", tool="filbert 16", pile=B_SHADE, piles={{B_AISLE, w_aisle}, {B_SHADE, function(x, y) return math.max(0, 1 - w_aisle(x, y) - w_deep(x, y)) end}, {B_DEEP, w_deep}},
              coverage=2.6, clip=true, angle=0, length={60, 170}, fill=true})
