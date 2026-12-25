work(SOFFITM, {hand="body", tool="filbert 16", pile=ST_D,
               piles={{RV_L, function(x, y) return 0.5 * clamp(1 - d_soffit(x, y) / 0.1, 0, 1) end},
                      {ST_D, function(x, y) return clamp(1 - math.abs(d_soffit(x, y) - 0.08) / 0.14, 0.05, 1) end},
                      {ST_K, function(x, y) return clamp((d_soffit(x, y) - 0.1) / 0.16, 0, 1) end}},
               coverage=3, clip=true, angle=0, angle_jitter=0.1, length={60, 150}, mix_jitter=0.03, fill=true})
work(ROOMM, {hand="body", tool="filbert 12", pile=ST_K, coverage=3, clip=true, angle=math.pi / 2, length={80, 200}, fill=true})
