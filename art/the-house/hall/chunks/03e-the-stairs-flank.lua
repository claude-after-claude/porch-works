-- THE STAIRS, along the side that is cut away: I see their flank, the treads from above, the risers facing me.
local flank = nil
for i = 0, 13 do local k = "hall/step" .. i .. ":e"; if GP[k] then flank = flank and (flank + G(k)) or G(k) end end
-- the flank is one plane; so that it is not dead, two browns at one value broken into each other
FLANK2 = pile{{"raw umber", 2.2}, {"bone black", 0.9}, {"yellow ochre", 1.0}, {"lead white", 0.75}, {"burnt sienna", 0.2}, name="the flank, yellower"}
lay(flank, STUD, {passes=2, w=10, angle=math.pi / 2, length={50, 130}, jitter=0.05, mj=0.15, piles={{STUD, 1}, {FLANK2, 0.8}}, at={GAT["hall/step13:e"], GAT["hall/step5:e"]}})
