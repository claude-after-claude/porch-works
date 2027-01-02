-- the right wall: darkest at the right edge of the picture and toward the top, rising two notes by the far corner
function r_t(x, y) return clamp(1 - (x - CORNER_R) / 420, 0, 1) end                      -- 1 at the corner, 0 near me
function r_top(x, y) return clamp(1 - y / 430, 0, 1) end
work(rightm * rect(0, 0, 1000, 562), {hand="body", tool="filbert 26", pile=N2,
              piles={{N3, function(x, y) return r_t(x, y) ^ 1.3 * (1 - 0.8 * r_top(x, y)) end},
                     {N2, function(x, y) return 0.25 + 0.75 * math.sin(math.pi * clamp(r_t(x, y), 0, 1)) end},
                     {N1, function(x, y) return (1 - r_t(x, y)) ^ 1.2 + 0.6 * r_top(x, y) end}},
              coverage=2.3, clip=true, angle_jitter=1.5, length={70, 170}, mix_jitter=0.04, fill=true})
