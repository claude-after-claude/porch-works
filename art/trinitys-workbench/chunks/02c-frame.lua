-- the frame, last, so its edges are clean: dark timber seen from its unlit side
FRAME = pile{{"bone black", 3}, {"raw umber", 1.8}, {"burnt sienna", 0.3}}
FRAME_L = pile{{"raw umber", 3}, {"yellow ochre", 1.4}, {"lead white", 1.6}}
LIP = Y(1.0, 0.74)
work(rect(0, 0, 1000, LIP), {hand="body", tool="filbert 14", pile=FRAME, coverage=2.4, clip=true, angle=0, length={100, 240}, fill=true})
for _, m in ipairs{-0.6, 0.6} do
  local x = X(m, 1.0, 0.4)
  work(rect(x - 27, LIP - 2, 54, FRONT + 8 - LIP), {hand="body", tool="filbert 12", pile=FRAME, coverage=2.4, clip=true, angle=math.pi / 2, length={80, 200}, fill=true})
  work(rect(x + 21, LIP + 2, 6, FRONT + 4 - LIP), {hand="detail", pile=FRAME_L, coverage=2, clip=true, angle=math.pi / 2, fill=true})      -- the edge the sun finds
end
