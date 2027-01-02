-- THE CANVAS: primed and nearly bare, the lightest thing in the room. The candle is low and to its left, so the
-- light on it is strongest at the bottom left and fails upward and to the right: one passage, no edge.
clear()
lay(MSO["canvas"]:grow(0.5), PLN["canvas"].BP[#PLN["canvas"].BP - 1], {w=7, angle=0, jitter=0.5, length={12, 34}, mj=0.015, piles=plane_piles("canvas", 1), at=AT["canvas"]})
