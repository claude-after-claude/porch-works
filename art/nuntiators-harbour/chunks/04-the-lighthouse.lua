-- THE LIGHTHOUSE. "Its reflection is a lighthouse." Nothing here is invented: it is the lamp's tube as the water has
-- it, every point of it as far below the surface as it is above. From where I sit the higher a thing is, the nearer
-- to me its reflection lies, so the tube stands in the water as a column rising from the near rim; and the mirror,
-- looking up from below, sees a little way into the mouth, which I cannot. That sliver of the bulb's own light is at
-- the top of the column. Dimmer than the lamp, and with one soft edge, since even still water is not glass.
local days = 0
while (drying(500, 850) ~= "dry" or drying(500, 940) ~= "dry" or drying(400, 800) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(5 * 24 * 60)
palette{scrape={SHADE, DK_D, DK_M}}  -- (TW piles below: the first try was as light as the lamp and stood in the saucer like a candle: attempts/p2.png)
TW_L = pile{{"lead white", 1.6}, {"Naples yellow", 0.6}, {"yellow ochre", 1.0}, {"raw umber", 1.2}, {"bone black", 0.5}, {"cobalt blue", 0.1}, name="tower lit"}   -- about 125,108,80
TW_D = pile{{"lead white", 0.5}, {"yellow ochre", 0.6}, {"raw umber", 1.5}, {"bone black", 1.6}, {"cobalt blue", 0.3}, name="tower dim"}           -- about 50,46,45
local m0 = TUBE(0, 0, 0, true); local m1 = TUBE(T_LEN, 0, 0, true)
print(string.format("in the water the mouth is at %.0f,%.0f and the tube runs toward %.0f,%.0f", m0[1], m0[2], m1[1], m1[2]))
local towerm = (tube_side(0, T_LEN, T_R, true) + poly(tube_ring(0, T_R, true))) * WATERM
TOWERM = towerm
local ang = math.atan(m1[2] - m0[2], m1[1] - m0[1])
local function down(x, y) return clamp(((x - m0[1]) * (m1[1] - m0[1]) + (y - m0[2]) * (m1[2] - m0[2])) / ((m1[1] - m0[1]) ^ 2 + (m1[2] - m0[2]) ^ 2), 0, 1) end
local function off(x, y) local t = down(x, y); local px, py = lerp(m0[1], m1[1], t), lerp(m0[2], m1[2], t); return clamp(math.sqrt((x - px) ^ 2 + (y - py) ^ 2) / 46, 0, 1) end
work(towerm, {hand="body", tool="filbert 7", pile=TW_L,
              piles={{TW_L, function(x, y) return clamp(1 - down(x, y) * 2.4, 0.15, 1) * (1 - 0.7 * off(x, y) ^ 2) end},
                     {TW_D, function(x, y) return 0.25 + down(x, y) * 2 + 0.9 * off(x, y) ^ 2 end}},
              coverage=3, clip=true, angle=ang, angle_jitter=0.04, length={30, 80}, mix_jitter=0.03, fill=true})
blend(towerm, {angle=ang})
-- its left edge lost a little into the water, its right kept
blend(ribbon({{m0[1] - 44, m0[2] + 10}, {m0[1] - 62, m0[2] + 170}}, 16) * WATERM, {angle=0})
blend(ribbon({{m0[1] + 44, m0[2] + 40}, {m0[1] + 30, m0[2] + 170}}, 8) * WATERM, {angle=0})
-- the lantern: the lit inside of the mouth, as the water sees it
do local d2 = 0; while drying(m0[1], m0[2] + 30) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(3 * 24 * 60) end
local lantern = poly(tube_ring(0, T_R * 0.86, true)) * WATERM
work(lantern, {hand="body", tool="filbert 4", pile=GLOW, coverage=3, clip=true, angle=0, length={10, 30}, fill=true})
-- the far inner slope of the saucer, as the water has it: a dull blue band just inside the far edge
local farband = (WATERM - poly(ring(R_W * 0.9, H_W, 64, 0, SZ - 0.004))) * rect(0, 0, 1000, select(2, PR(0, H_W, SZ + 0.02))) - towerm
work(farband, {hand="body", tool="filbert 4", pile=SB_D, piles={{SB_D, 0.6}, {SB_M, 0.4}}, coverage=1.6, clip=true, angle=0, length={20, 50}})
blend(farband:grow(3) * WATERM - towerm, {angle=0})
-- the lip: a light line all the way round, lightest on the far side where the glaze turns toward the lamp
local lip = ring(R_LIP - 0.0015, H_LIP, 72)
local lb = brush{kind="rigger", width=2.8, point=0.3, lay=1.6}
for i = 1, #lip do
  local a, b = lip[i], lip[i % #lip + 1]
  local farness = clamp(1 - (a[2] - select(2, PR(0, H_LIP, SZ + R_LIP))) / 250, 0, 1)
  lb:reload(farness > 0.55 and SB_H or SB_L, 0.9)
  lb:stroke({a, b}, {pressure=0.35 + 0.3 * farness, ramps={0.02, 0.02}})
end
-- the lamp in the glaze: one long highlight on the far inner slope, under the tube
local hb = brush{kind="filbert", width=5, lay=2.2}
local h0, h1 = P3(0.0, 0.016, SZ + 0.069), P3(0.03, 0.0155, SZ + 0.064)
hb:reload(SB_H, 1); hb:gesture({{h0[1], h0[2], 0.3}, {(h0[1] + h1[1]) / 2, (h0[2] + h1[2]) / 2 - 1, 0.8}, {h1[1], h1[2], 0.3}})
