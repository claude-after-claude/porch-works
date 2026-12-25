work(SILLM, {hand="body", tool="filbert 18", pile=SL_M,
             piles={{SL_L, function(x, y) return clamp((sill_light(x, y) - 0.5) / 0.45, 0, 1) end},
                    {SL_M, function(x, y) return clamp(1 - math.abs(sill_light(x, y) - 0.5) / 0.4, 0, 1) end},
                    {ST_D, function(x, y) return clamp((0.5 - sill_light(x, y)) / 0.3, 0, 1) end}},
             coverage=3.2, clip=true, angle=0, angle_jitter=0.06, length={70, 170}, mix_jitter=0.03, fill=true})
