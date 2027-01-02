-- the door itself, a little lighter toward its edge where the room's light reaches it
dry_all({{PW(DX0 - 0.035, WY, 1.2)[1], PW(DX0 - 0.035, WY, 1.2)[2]}})
local lx0, lx1 = PW(EX, EY, 1.1)[1], PW(DX1, WY, 1.1)[1]
lay(leafm, LEAF, {w=14, angle=math.pi / 2, jitter=0.06, length={120, 320}, mj=0.05, at={{(lx0 + lx1) / 2, 500}, {(lx0 + lx1) / 2, 150}},
    piles={{LEAF, 1}, {LEAF_L, function(x, y) return 1.2 * clamp((lx1 - x) / (lx1 - lx0), 0, 1) ^ 1.5 end}}})
lay(edgem, LEAF_E, {w=5, angle=math.pi / 2, jitter=0.03, length={120, 320}, at={{PW((AX + EX) / 2, (AY + EY) / 2, 1.5)[1], PW((AX + EX) / 2, (AY + EY) / 2, 1.5)[2]}}})
print(string.format("door edge x %.0f, arris x %.0f, hinge x %.0f; fingers near %.0f,%.0f; scale there %.0f", lx0, PW(AX, AY, 1.1)[1], lx1, LF(0, 1.15)[1], LF(0, 1.15)[2], SW(EX, EY, 1.15)))
