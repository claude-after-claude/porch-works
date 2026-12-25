-- the hexagons: twelve centimetres corner to corner, their joints darker than the tile because the wet sits in them.
local days = 0
while (drying(300, 1100) ~= "dry" or drying(700, 1150) ~= "dry" or drying(400, 950) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
print("floor dry after " .. days .. " days")
GROUT = pile{{"lead white", 1.7}, {"bone black", 1.1}, {"raw umber", 0.8}, {"viridian", 0.25}}   -- the far floor's own tone: the joints are lost there and found near me
local r = 0.06
local gl = brush{kind="rigger", width=1.8, point=0.9}
local n, k = 0, 0
for i = -6, 22 do
  for j = 6, 36 do
    local cx, cz = 1.5 * r * i, math.sqrt(3) * r * (j + (i % 2 == 1 and 0.5 or 0))
    if cx > XL - 0.05 and cx < XR + 0.05 and cz < ZF + 0.03 then
      local _, y0, zc = PR(cx, 0, cz)
      if y0 < 1290 and zc > 0.5 then
        local pr = clamp(0.36 - (zc - 1.6) * 0.16, 0.1, 0.36)   -- lighter with distance: far joints close into a tone
        for a = 0, 2 do
          local x0, z0 = cx + r * math.cos(a * math.pi / 3), cz + r * math.sin(a * math.pi / 3)
          local x1, z1 = cx + r * math.cos((a + 1) * math.pi / 3), cz + r * math.sin((a + 1) * math.pi / 3)
          if math.max(x0, x1) > XL and math.min(x0, x1) < XR and math.min(z0, z1) < ZF then
            x0 = math.max(XL, math.min(XR, x0)); x1 = math.max(XL, math.min(XR, x1)); z0 = math.min(ZF, z0); z1 = math.min(ZF, z1)
            if k % 9 == 0 then gl:reload(GROUT, 0.5) end
            k = k + 1
            gl:stroke({P3(x0, 0, z0), P3(x1, 0, z1)}, {pressure=pr, clip=floorm})
          end
        end
        n = n + 1
      end
    end
  end
end
print(n .. " tiles' joints")
