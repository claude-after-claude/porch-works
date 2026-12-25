-- the boards' front edges and the uprights: wood taking the same sourceless light, thin, and gone by ten metres
ED1 = pile{{"yellow ochre", 1.4}, {"raw umber", 1.2}, {"burnt sienna", 0.5}, {"lead white", 1.2}, {"bone black", 0.1}, name="edge near"}   -- about 160,124,90
ED2 = mix{{ED1, 0.6}, {HAZE, 0.4}, name="edge middle"}
ED3 = mix{{ED1, 0.3}, {HAZE, 0.7}, name="edge far"}
function edge_pile(w) if w < 2.2 then return ED1 elseif w < 5.5 then return ED2 else return ED3 end end
rg = brush{kind="rigger", width=1.8, point=0.5}
function run(u, h, w0, w1)                                      -- a line along a face at one height, in loads
  local w = w0
  while w < w1 do
    local step = math.max(0.12, 0.09 * LZ(u, w) ^ 1.6)               -- about fifty units of canvas a load
    local wn = math.min(w + step, w1)
    local a, b = LB(u, h, w), LB(u, h, wn + 0.02)
    if a[1] > GX0 - 20 and a[1] < GX1 + 20 and a[2] > GY0 - 30 and a[2] < GY1 + 30 then
      rg:reload(edge_pile(w), 0.85)
      rg:stroke({a, b}, {pressure=clamp(1.5 / LZ(u, w), 0.18, 0.75), ramps={0.03, 0.03}, clip=GLASS})
    end
    w = wn
  end
end
for k = 0, 30 do
  local h = H0 + PITCH * k
  run(UL, h, 0.0, 11); run(UR, h, 2.1, 11)
end
