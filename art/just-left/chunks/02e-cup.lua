-- THE CUP, in the sun, and its shadow
local kx, ky = 1.02, 0.16
cupsh = poly({SHD(kx - 0.04, ky, 0), SHD(kx + 0.04, ky, 0), SHD(kx + 0.04, ky, 0.09), SHD(kx - 0.04, ky, 0.09)}, true) + ellipse(SHD(kx, ky, 0.09)[1], SHD(kx, ky, 0.09)[2], 17, 9)
lay(cupsh * sunm, S1, {w=5, angle=BOARD, mj=0.22, piles={{S1, 1}, {S2, 0.8}, {S3, 0.7}}, at={SHD(kx, ky, 0.05)}})
CUP = pile{{"lead white", 10}, {"yellow ochre", 0.15}, name="cup"}
CUP_S = pile{{"lead white", 5}, {"bone black", 0.5}, {"cobalt blue", 0.1}, name="cup, its far side"}
local c0, c1 = P(kx, ky, 0), P(kx, ky, 0.09)
cupm = poly{{c0[1] - 16, c0[2]}, {c0[1] + 16, c0[2]}, {c1[1] + 17, c1[2]}, {c1[1] - 17, c1[2]}} + ellipse(c0[1], c0[2], 16, 7) + ellipse(c1[1], c1[2], 17, 8)
lay(cupm, CUP, {w=5, angle=math.pi / 2, at={{c0[1], (c0[2] + c1[2]) / 2}}, piles={{CUP, function(x, y) return clamp((x - c0[1] + 6) / 14, 0, 1) end}, {CUP_S, function(x, y) return clamp((c0[1] - 2 - x) / 12, 0, 1) end}}})
lay(ellipse(c1[1], c1[2], 13, 5.5), DOORP, {w=4, at={c1}})
