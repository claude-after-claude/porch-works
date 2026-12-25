-- the right wall: darkest at the right edge of the picture and toward the top, rising two notes by the far corner
function r_t(x, y) return clamp(1 - (x - CORNER_X) / 480, 0, 1) end                      -- 1 at the corner, 0 near me
function r_top(x, y) return clamp(1 - y / 430, 0, 1) end
function right_wall(m)
  local function dull(x, y) return 1 - 0.93 * sheen_at(x, y) end
  work(m, {hand="body", tool="filbert 22", pile=N2,
           piles={{N3, function(x, y) return r_t(x, y) ^ 1.3 * (1 - 0.8 * r_top(x, y)) * dull(x, y) end},
                  {N2, function(x, y) return (0.25 + 0.75 * math.sin(math.pi * clamp(r_t(x, y), 0, 1))) * (1 - 0.6 * warm_at(x, y)) * dull(x, y) end},
                  {N2W, function(x, y) return (0.25 + 0.75 * math.sin(math.pi * clamp(r_t(x, y), 0, 1))) * 0.6 * warm_at(x, y) * dull(x, y) end},
                  {N1, function(x, y) return ((1 - r_t(x, y)) ^ 1.2 + 0.6 * r_top(x, y)) * dull(x, y) end},
                  {SHEEN, function(x, y) return 1.5 * sheen_at(x, y) end}},
           coverage=2.4, clip=true, angle=wall_angle, angle_jitter=0.9, length={50, 130}, mix_jitter=0.04, fill=true})
end
right_wall(RIGHTM * rect(0, 0, 1000, 562))
