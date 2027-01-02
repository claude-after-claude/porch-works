-- the blender drags the ground in along the canvas's left edge: that strip of the far wall again, unblended
work(FARM * rect(0, 0, 26, 1250), {hand="body", tool="filbert 12", pile=N1, piles={{N1, function(x, y) return 1 - far_up(x, y) end}, {N2, far_up}}, coverage=2.6, clip=true, angle=UP, length={40, 110}, mix_jitter=0.03, fill=true})
