-- WHAT I LOOK OUT FROM UNDER: the lip of the top and the two front legs, the darkest things here, seen from their
-- unlit side. Their feet go into the shade on the floor and are not found there.
local days = 0
while (drying(500, 100) ~= "dry" or drying(80, 300) ~= "dry" or drying(920, 500) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={GLASS, LEAF_L, LEAF_D, BAR, AISLE_L, SUN_F, GAP_A, GAP_U}}
FRAME = pile{{"bone black", 3}, {"raw umber", 1.5}, {"burnt sienna", 0.3}, name="bench"}                                           -- 38,34,29
FRAME_L = pile{{"bone black", 1.6}, {"raw umber", 2}, {"lead white", 1.3}, {"burnt sienna", 0.3}, name="bench, the face the day reaches"}
lipm = rect(0, 0, 1000, LIP)
work(lipm, {hand="body", tool="filbert 14", pile=FRAME, coverage=2.6, clip=true, angle=0, length={120, 260}, fill=true})
-- A leg is a square timber, nine centimetres a side, standing at the bench's front. From the middle I see the face
-- toward me, which is the dark one, and beside it the face toward the middle, which takes a little of the day.
for _, sgn in ipairs{-1, 1} do
  local m0, m1 = sgn * 0.645, sgn * 0.555                                  -- outer and inner edge of the leg
  local xo, xi, xb = X(m0, 1.0, 0.4), X(m1, 1.0, 0.4), X(m1, 1.09, 0.4)   -- outer, inner near, inner far
  local front = poly{{xo, LIP - 2}, {xi, LIP - 2}, {xi, FRONT + 5}, {xo, FRONT + 5}}
  local side = poly{{xi, LIP - 2}, {xb, LIP - 2}, {xb, Y(1.09) + 3}, {xi, FRONT + 5}}
  work(side, {hand="body", tool="filbert 8", pile=FRAME_L, coverage=2.6, clip=true, angle=math.pi / 2, length={90, 220}, fill=true})
  work(front, {hand="body", tool="filbert 12", pile=FRAME, coverage=2.6, clip=true, angle=math.pi / 2, length={90, 220}, fill=true})
end
