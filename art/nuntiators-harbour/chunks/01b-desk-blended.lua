blend(DESKM, {angle=0})
local px, py = PR(POOL[1], 0, POOL[2])
POOLM = ellipse(px, py + 20, 430, 250):soften(60) * DESKM
