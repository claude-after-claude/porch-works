-- The cables stopped: each ended in a stub twenty metres out, a tenth darker than the fog. They should go out into it.
-- Again over themselves once dry, the same seventy centimetres in the same place, in pieces half as long, taking
-- fog more slowly (gone at thirty metres, like the deck) and all the way to nothing.
days = 0
while (drying(560, 60) ~= "dry" or drying(80, 70) ~= "dry" or drying(500, 130) ~= "dry") and days < 300 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
function far_c(z) return clamp((z - 6) / 24, 0, 1) ^ 0.85 end
for _, side in ipairs{1, -1} do
  local s = 31
  while s > 8.5 do
    local up, dn, lt, n = {}, {}, {}, 3
    local _, _, zm = CB(side, s - 0.4)
    for i = 0, n do
      local q = s - 0.9 * i / n
      local x, y, z = CB(side, q); local x2, y2 = CB(side, q - 0.3)
      local nx, ny = -(y2 - y), (x2 - x); local l = math.sqrt(nx * nx + ny * ny); nx, ny = nx / l, ny / l
      if nx > 0 then nx, ny = -nx, -ny end
      local w = thick(0.7, z) / 2
      up[#up + 1] = {x + nx * w, y + ny * w}; dn[#dn + 1] = {x - nx * w, y - ny * w}; lt[#lt + 1] = {x + nx * w * 0.5, y + ny * w * 0.5}
    end
    local a = far_c(zm)
    if a < 0.995 then
      local xa, ya = CB(side, s); local xb, yb = CB(side, s - 0.9)
      local ang, fog = math.atan(yb - ya, xb - xa), fog_at((xa + xb) / 2, (ya + yb) / 2)
      local whole = {}
      for i = 1, #up do whole[#whole + 1] = up[i] end
      for i = #dn, 1, -1 do whole[#whole + 1] = dn[i] end
      work(poly(whole, true), {hand="body", tool={kind="filbert", width=math.max(4, math.floor(thick(0.7, zm) / 3))}, angle=ang, angle_jitter=0.05,
           coverage=3, fill=true, clip=true, length={20, 70}, edge=(a > 0.8) and "lost" or (a > 0.5) and "soft" or "firm", pile=into(IRON, a, fog)})
      if side == 1 and a < 0.7 then
        local part = {}
        for i = 1, #up do part[#part + 1] = up[i] end
        for i = #lt, 1, -1 do part[#part + 1] = lt[i] end
        work(poly(part, true), {hand="body", tool={kind="filbert", width=math.max(3, math.floor(thick(0.7, zm) / 6))}, angle=ang, angle_jitter=0.05,
             coverage=2.5, fill=true, clip=true, length={20, 70}, edge="soft", pile=into(LIT, math.min(1, a + 0.1), fog)})
      end
    end
    s = s - 0.75
  end
end
