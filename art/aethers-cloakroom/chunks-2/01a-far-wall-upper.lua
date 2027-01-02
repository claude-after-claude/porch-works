-- TONES FIRST. The window is the only light and it is in the far wall, so that wall is the darkest thing in the room;
-- the side wall is dark near me and rises two notes toward the corner; the pale floor is the one large light.
-- Each wall is a cool green and a warmer one of the same value broken into each other, so the plane is not dead.
N1  = pile{{"bone black", 2.6}, {"viridian", 0.9}, {"raw umber", 1.0}, {"lead white", 0.25}}                          -- 29,36,33
N1W = pile{{"bone black", 3.0}, {"viridian", 0.5}, {"raw umber", 1.7}, {"lead white", 0.15}}                          -- about 34,35,31
N2  = pile{{"bone black", 1.6}, {"viridian", 1.2}, {"raw umber", 0.9}, {"lead white", 1.2}, {"yellow ochre", 0.2}}    -- 53,64,61
N2W = pile{{"bone black", 1.9}, {"viridian", 0.7}, {"raw umber", 1.6}, {"lead white", 1.0}, {"yellow ochre", 0.3}}    -- about 60,62,57
N3  = pile{{"bone black", 1.1}, {"viridian", 1.0}, {"raw umber", 0.7}, {"lead white", 2.2}, {"yellow ochre", 0.3}}    -- 74,86,82
SHEEN = pile{{"lead white", 4.0}, {"bone black", 1.0}, {"viridian", 0.8}, {"cobalt blue", 0.04}, {"raw umber", 0.5}}                 -- about 86,100,98
F1 = pile{{"lead white", 1.6}, {"bone black", 1.1}, {"raw umber", 0.7}, {"viridian", 0.3}}                            -- 68,72,70
F2 = pile{{"lead white", 2.5}, {"bone black", 1.0}, {"raw umber", 0.7}, {"viridian", 0.2}}                            -- 88,89,90
F3 = pile{{"lead white", 4.5}, {"bone black", 0.7}, {"raw umber", 0.6}, {"viridian", 0.12}}                           -- 116,115,117
F4 = pile{{"lead white", 7}, {"bone black", 0.4}, {"raw umber", 0.5}, {"yellow ochre", 0.15}}                         -- 157,148,147
WARM = noise{seed=31, period=5, octaves=2}
function warm_at(x, y) return smooth((WARM:at01(x / 90, y / 90) - 0.35) / 0.4) end
-- the far wall: one dark tone, a shade less dark low down where the floor throws light back up at it
function far_up(x, y) return clamp((y - 640) / 330, 0, 1) * 0.6 end
function far_wall(m)
  work(m, {hand="body", tool="filbert 26", pile=N1,
           piles={{N1, function(x, y) return (1 - far_up(x, y)) * (1 - 0.7 * warm_at(x, y)) end},
                  {N1W, function(x, y) return (1 - far_up(x, y)) * 0.7 * warm_at(x, y) end}, {N2, far_up}},
           coverage=2.3, clip=true, angle_jitter=1.5, length={60, 150}, mix_jitter=0.04, fill=true})
end
far_wall(FARM * rect(0, 0, 1000, 562))
