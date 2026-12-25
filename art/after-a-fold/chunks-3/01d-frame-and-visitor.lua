-- THE DOOR, AND WHO IS AT IT. The leaf stands between the bright hall and the wall as a middle dark, its edge
-- toward me; the edge has a thickness, which is where the fingers will come round. In the gap, hard against the
-- edge, a sliver of somebody: a shoulder and an arm in blue, a leg. Soft, because the light behind is strong.
dry_all({{560, 400}, {200, 300}, {900, 600}, {480, 840}, {300, 880}})
LEAF = pile{{"lead white", 3}, {"viridian", 0.5}, {"raw umber", 1.2}, {"bone black", 0.3}, {"yellow ochre", 0.5}, name="the door"}                 -- 124,123,110
LEAF_L = pile{{"lead white", 4.5}, {"viridian", 0.5}, {"raw umber", 1.0}, {"bone black", 0.15}, {"yellow ochre", 0.6}, name="the door, lighter"}  -- 140,142,124
LEAF_E = pile{{"lead white", 8}, {"viridian", 0.25}, {"yellow ochre", 0.6}, {"raw umber", 0.3}, name="the door's edge"}                           -- 185,187,159
TRIM = pile{{"lead white", 10}, {"raw umber", 0.3}, {"yellow ochre", 0.1}, name="the frame"}
BLUE = pile{{"lead white", 2}, {"ultramarine blue", 1}, {"bone black", 0.6}, {"raw umber", 0.3}, name="their sleeve"}                             -- 66,80,101
BLUE_L = pile{{"lead white", 3.5}, {"ultramarine blue", 1}, {"bone black", 0.3}, {"raw umber", 0.3}, name="their sleeve, lit"}                    -- 88,107,139
LEG = pile{{"bone black", 2}, {"raw umber", 1.6}, {"lead white", 1.0}, {"ultramarine blue", 0.2}, name="their leg"}
local cb, sb = math.cos(DB), math.sin(DB)
AX, AY = EX - 0.04 * sb, EY + 0.04 * cb                 -- the far arris of the door's edge, on the hall side
function LF(u, z) return PW(EX + u * cb, EY + u * sb, z) end        -- a point on the door's room side, u metres in from its edge
edgem = poly{PW(AX, AY, 0), PW(EX, EY, 0), PW(EX, EY, DH), PW(AX, AY, DH)}
-- the frame round the doorway, and the skirting
local tw = 0.07
trimm = poly{PW(DX0 - tw, WY, 0), PW(DX0, WY, 0), PW(DX0, WY, DH), PW(DX1, WY, DH), PW(DX1, WY, 0), PW(DX1 + tw, WY, 0), PW(DX1 + tw, WY, DH + tw), PW(DX0 - tw, WY, DH + tw)} - leafm - edgem
skirtm = poly{PW(-3, WY, 0), PW(5, WY, 0), PW(5, WY, 0.09), PW(-3, WY, 0.09)} - doorway - leafm - edgem - trimm - tablem
lay(trimm, TRIM, {w=6, angle=math.pi / 2, jitter=0.05, length={60, 200}, at={{PW(DX0 - 0.035, WY, 1.2)[1], PW(DX0 - 0.035, WY, 1.2)[2]}}})
lay(skirtm, TRIM, {w=6, angle=0.06, jitter=0.03, length={60, 200}, at={{200, PW(-0.8, WY, 0.045)[2]}}, piles={{TRIM, 1}, {WALL_D, 0.8}}})
-- somebody, in the doorway
local vy = WY + 0.10
-- a shoulder sloping up toward a neck that the door hides
bodym = poly{PW(1.00, vy, -0.05), PW(1.00, vy, 0.85), PW(0.985, vy, 1.20), PW(0.995, vy, 1.33), PW(1.13, vy, 1.47), PW(1.40, vy, 1.50), PW(1.40, vy, -0.05)} * doorway
legm = bodym * poly{PW(0.5, vy, -0.1), PW(2, vy, -0.1), PW(2, vy, 0.88), PW(0.5, vy, 0.88)}
lay(bodym - legm, BLUE, {w=8, angle=math.pi / 2, jitter=0.15, length={40, 120}, at={{PW(1.05, vy, 1.2)[1], PW(1.05, vy, 1.2)[2]}},
    piles={{BLUE, 1}, {BLUE_L, function(x, y) return 0.9 * clamp((PW(1.03, vy, 1.0)[1] + 8 - x) / 10, 0, 1) end}}})
lay(legm, LEG, {w=8, angle=math.pi / 2, jitter=0.1, length={40, 120}, at={{PW(1.05, vy, 0.4)[1], PW(1.05, vy, 0.4)[2]}}})
-- the arm comes straight toward me along the far side of the door, so it is seen nearly end on: the sleeve
-- swells beside the door's edge where the hand is, and that is all
local ax, ay = PW(AX, AY, 1.15)[1], PW(AX, AY, 1.15)[2]
cuffm = poly({{ax + 2, ay - 95}, {ax - 8, ay - 70}, {ax - 22, ay - 40}, {ax - 30, ay - 8}, {ax - 29, ay + 22}, {ax - 17, ay + 42}, {ax - 3, ay + 50}, {ax + 2, ay + 50}}, true) * doorway - leafm
local cf = {ax - 16, ay}
lay(cuffm, BLUE, {w=6, angle=1.4, jitter=0.2, length={20, 60}, at={{cf[1], cf[2]}}, piles={{BLUE, 1}, {BLUE_L, function(x, y) return 1.4 * clamp((ax - 14 - x) / 14, 0, 1) end}}})
-- against the light, their outline is a band and not a line
local soft = (bodym:grow(5) - bodym:shrink(5)) * doorway - leafm
blend(soft, {angle=math.pi / 2}); blend((cuffm:grow(4) - cuffm:shrink(4)) - leafm, {angle=1.2})
dry_all({{cf[1], cf[2]}, {PW(1.05, vy, 1.2)[1], PW(1.05, vy, 1.2)[2]}, {PW(1.05, vy, 0.4)[1], PW(1.05, vy, 0.4)[2]}})
