-- What I look out through: the lip of the top along the upper edge and the bench's two front legs, all seen from their
-- dark side. Then the glazing bars across the aisle, the gaps between the boards, and the sun.
local days = 0
while (drying(500, 100) ~= "dry" or drying(500, 520) ~= "dry" or drying(500, 800) ~= "dry" or drying(500, 380) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
print("waited " .. days .. " days")
BAR = pile{{"lead white", 4}, {"raw umber", 0.7}, {"bone black", 0.2}, {"yellow ochre", 0.15}}
for _, m in ipairs{-1.5, -0.9, -0.3, 0.3, 0.9, 1.5} do
  work(rect(X(m, 2.3, 0.6) - 6, 0, 12, SILL), {hand="body", tool="filbert 8", pile=BAR, coverage=2, clip=true, angle=math.pi / 2, fill=true})
end
work(rect(0, SILL - 5, 1000, 10), {hand="body", tool="filbert 8", pile=BAR, coverage=2, clip=true, angle=0, fill=true})
-- the sun: one sharp trapezoid on the aisle boards from a window high on the right, so it leans to the left as it
-- comes toward me. It reaches ten centimetres in under the bench's front and no further.
sun = poly{{390, FAR + 16}, {520, FAR + 16}, {450, 622}, {150, 622}}   -- forty centimetres wide all the way: narrow far off, wide by the bench
SUN = pile{{"lead white", 3}, {"Naples yellow", 2}, {"yellow ochre", 1.5}, {"raw umber", 0.4}}
work(sun, {hand="body", tool="filbert 12", pile=SUN, coverage=2.6, clip=true, angle=0, length={40, 110}, fill=true})
