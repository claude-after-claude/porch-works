-- the floor: pale tile, damp. Seen at a graze by the far wall it mirrors the wall's foot and is darkest there; it is
-- lightest at my feet, under the window, where the blurred light of the window begins to come up in the wet.
WIN_X0, WIN_X1 = PR(WX0, 0, ZF), PR(WX1, 0, ZF)
local wc = (WIN_X0 + WIN_X1) / 2
function f_near(x, y) return clamp((y - far_foot(x)) / (1250 - far_foot(x)), 0, 1) end           -- 0 at the far wall's foot, 1 at the bottom edge
function f_shine(x, y)
  local side = clamp(1 - math.abs(x - (wc + 40)) / (150 + (y - 900) * 0.5), 0, 1)
  return side ^ 1.5 * clamp((f_near(x, y) - 0.25) / 0.6, 0, 1)
end
work(FLOOR_LAY, {hand="body", tool="filbert 16", pile=F2,
              piles={{F1, function(x, y) return clamp(1 - f_near(x, y) * 2.6, 0, 1) end},
                     {F2, function(x, y) return clamp(1 - math.abs(f_near(x, y) - 0.32) * 2.6, 0, 1) end},
                     {F3, function(x, y) return clamp((f_near(x, y) - 0.25) * 1.7, 0, 1) * (1 - 0.8 * f_shine(x, y)) end},
                     {F4, function(x, y) return f_shine(x, y) * 1.1 + clamp((f_near(x, y) - 0.7) * 1.2, 0, 0.4) end}},
              coverage=2.5, clip=true, angle=0, angle_jitter=0.1, length={60, 150}, mix_jitter=0.04, fill=true})
