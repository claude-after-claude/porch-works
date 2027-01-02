for i = 0, 11 do
  local w = 0.03 + 0.0175 + BAY * i
  for _, fu in ipairs{{UL, 0}, {UR, 2.1}} do
    local u, wmin = fu[1], fu[2]
    if w >= wmin then
      local top, bot = LB(u, 9, w), LB(u, FLOOR, w)
      local y0, y1 = math.max(top[2], GY0 - 5), math.min(bot[2], GY1 + 5)
      local y = y0
      while y < y1 do
        local yn = math.min(y + 55, y1)
        rg:reload(edge_pile(w), 0.85)
        rg:stroke({{top[1], y}, {top[1], yn + 2}}, {pressure=clamp(1.6 / LZ(u, w), 0.18, 0.8), ramps={0.03, 0.03}, clip=GLASS})
        y = yn
      end
    end
  end
end
