work(rightm * rect(0, 558, 1000, 700), {hand="body", tool="filbert 26", pile=N2,
              piles={{N3, function(x, y) return r_t(x, y) ^ 1.3 * (1 - 0.8 * r_top(x, y)) end},
                     {N2, function(x, y) return 0.25 + 0.75 * math.sin(math.pi * clamp(r_t(x, y), 0, 1)) end},
                     {N1, function(x, y) return (1 - r_t(x, y)) ^ 1.2 + 0.6 * r_top(x, y) end}},
              coverage=2.3, clip=true, angle_jitter=1.5, length={70, 170}, mix_jitter=0.04, fill=true})
