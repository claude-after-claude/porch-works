-- Nearest of all, and last: the bench I am under. Its front rail across the top, which is why her legs begin where they
-- do, and its two front legs standing on the boards either side. Dark oak in its own shadow, soft because it is close.
wait(7 * 24 * 60)
oak_d = pile{{"raw umber", 2}, {"raw sienna", 0.9}, {"bone black", 0.5}, name="oak_d"}
oak_m = pile{{"raw sienna", 1.6}, {"raw umber", 1.2}, {"lead white", 0.35}, name="oak_m"}
oak_l = pile{{"raw sienna", 2}, {"yellow ochre", 0.8}, {"lead white", 0.7}, {"raw umber", 0.4}, name="oak_l"}
work(rect(150, 0, 700, 108), {hand="broad", tool={kind="filbert", width=24}, angle=0.01, angle_jitter=0.04, coverage=3, fill=true, length={120, 300}, edge="soft",
     piles={{oak_d, function(x, y) return 0.6 + clamp(y / 108, 0, 1) * 0.6 end}, {oak_m, function(x, y) return clamp(1 - y / 80, 0, 1) end}}})
for _, bx in ipairs{190, 810} do
  work(rect(bx - 27, 0, 54, 606), {hand="broad", tool={kind="filbert", width=20}, angle=1.56, angle_jitter=0.03, coverage=3, fill=true, length={120, 300}, edge="soft",
       piles={{oak_d, function(x, y) return clamp((x - bx + 27) / 40, 0.25, 1.2) end}, {oak_m, function(x, y) return clamp(1 - (x - bx + 27) / 34, 0, 1) end}}})
  local hl = brush{kind="filbert", width=7, lay=1.5}; hl:load(oak_l, 0.8)
  hl:gesture({{bx - 22, 120, 0.4}, {bx - 22, 300, 0.5}, {bx - 22, 480, 0.45}, {bx - 22, 596, 0.3}}, {wobble=0.6})
  -- where it stands: its shadow on the boards, falling away to the right
  work(poly({{bx - 24, 600}, {bx + 30, 600}, {bx + 150, 632}, {bx + 130, 650}, {bx - 10, 616}}, true), {hand="glaze", tool={kind="filbert", width=12}, pile=under, coverage=1.5,
       edge="lost", angle=0.25, angle_jitter=0.15, length={30, 80}})
end
-- the rail's shadow on the tops of her legs
work(rect(LX - 48, 106, 96, 30) + rect(RX - 48, 106, 96, 30), {hand="glaze", tool={kind="filbert", width=14}, pile=under, coverage=1.0, edge="lost", angle=0, angle_jitter=0.1, length={30, 70}})
