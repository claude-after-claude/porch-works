-- the floor
floorm = -wallsm
WIN_X0, WIN_X1 = PR(0.2, 0, ZF), PR(0.75, 0, ZF)
local wc = (WIN_X0 + WIN_X1) / 2
function f_near(x, y) return clamp((y - FARFOOT) / 300, 0, 1) end                -- 0 at the far wall's foot, 1 at mine
function f_shine(x, y)
  local side = clamp(1 - math.abs(x - (wc - (y - FARFOOT) * 0.15)) / (60 + (y - FARFOOT) * 0.4), 0, 1)
  return side ^ 1.5 * clamp((y - FARFOOT - 20) / 200, 0, 1)
end
work(floorm, {hand="body", tool="filbert 16", pile=F2,
              piles={{F1, function(x, y) return clamp(1 - f_near(x, y) * 2.2, 0, 1) end},
                     {F2, function(x, y) return clamp(1 - math.abs(f_near(x, y) - 0.3) * 2.5, 0, 1) end},
                     {F3, function(x, y) return clamp((f_near(x, y) - 0.25) * 1.6, 0, 1) * (1 - 0.8 * f_shine(x, y)) * clamp(1.5 - f_near(x, y), 0.4, 1) end},
                     {F4, function(x, y) return f_shine(x, y) * 1.2 + clamp((f_near(x, y) - 0.6) * 1.5, 0, 0.6) end}},
              coverage=2.5, clip=true, angle=0, angle_jitter=0.1, length={60, 150}, mix_jitter=0.04, fill=true})
