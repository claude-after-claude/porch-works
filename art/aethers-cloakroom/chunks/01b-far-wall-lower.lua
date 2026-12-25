work(farm * rect(0, 558, 1000, 700), {hand="body", tool="filbert 26", pile=N1, piles={{N1, function(x, y) return 1 - far_up(x, y) end}, {N2, far_up}},
            coverage=2.3, clip=true, angle_jitter=1.5, length={60, 150}, mix_jitter=0.04, fill=true})
