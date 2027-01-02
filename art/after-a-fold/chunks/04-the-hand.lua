-- The writing. Mine: blue-black, even, every line begun at the same margin. Too small to read; I can't read it from
-- here either, I only know the hand.
local days = 0
while drying(PG(0.1, 0.15)[1], PG(0.1, 0.15)[2]) ~= "dry" and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
palette{scrape={DUST_N, DUST_M, DUST_L}}
INK = pile{{"bone black", 2}, {"Prussian blue", 0.5}, {"lead white", 0.6}, {"raw umber", 0.3}, medium=0.2, name="my ink"}
local pen = brush{kind="rigger", width=1.5, point=0.8}
local rn = noise{seed=52, period=2.5, octaves=1}
local lines = 31
for i = 0, lines - 1 do
  local v = ST_D - 0.026 - i * 0.0082
  local u, u_end = 0.02, ST_W - 0.018
  local r = rn:at01(i * 1.3, 0.5)
  if i == 0 then u_end = 0.02 + 0.075 end                               -- how every page of mine begins: a short line
  if i == 1 then u = 1 end                                              -- and a space under it
  if i > 2 and r > 0.84 then u_end = lerp(u, u_end, 0.3 + 0.5 * rn:at01(i, 9)) end   -- a paragraph ends
  local w = 0
  while u < u_end - 0.006 do
    local len = math.min(0.008 + 0.022 * rn:at01(i * 3.1 + w, 4.2), u_end - u)
    local a, b, c = PG(u, v + 0.0006 * math.sin(w)), PG(u + len / 2, v + 0.0004), PG(u + len, v)
    pen:reload(INK, 0.6)
    pen:stroke({a, b, c}, {pressure=0.28, ramps={0.1, 0.1}, shake=0.5})
    u = u + len + 0.0045; w = w + 1
  end
end
