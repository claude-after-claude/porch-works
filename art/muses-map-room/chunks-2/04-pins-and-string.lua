-- "thin red string running between pins", seven of them: the one colour in the picture that is not the lamp's. Red where the lamp
-- is on it, nearly brown out at the edges.
palette{scrape={CURL_L, RIM_D, EDGE_SH, SEA}}
dry_all({TP(0, 0), TP(0.2, 0.02), TP(-0.3, -0.3)})
RED_L = pile{{"vermilion", 2}, {"burnt sienna", 0.6}, {"lead white", 0.3}, name="string, lit"}
RED_M = pile{{"vermilion", 1.2}, {"burnt sienna", 1.2}, {"raw umber", 0.6}, name="string, half lit"}
RED_D = pile{{"burnt sienna", 1}, {"raw umber", 1.5}, {"bone black", 1}, {"vermilion", 0.3}, name="string, in the dark"}
PINS = {{-0.4, 0.22}, {-0.05, 0.085}, {0.2, 0.02}, {0.02, -0.18}, {-0.3, -0.3}, {0.42, -0.3}, {0.05, 0.41}}
for _, e in ipairs{{1, 2}, {2, 3}, {3, 4}, {4, 5}, {2, 7}, {3, 6}, {5, 1}} do
  local a, b = PINS[e[1]], PINS[e[2]]
  for k = 0, 3 do
    local x0, y0 = a[1] + (b[1] - a[1]) * k / 4, a[2] + (b[2] - a[2]) * k / 4
    local x1, y1 = a[1] + (b[1] - a[1]) * (k + 1.06) / 4, a[2] + (b[2] - a[2]) * (k + 1.06) / 4
    local l = lit((x0 + x1) / 2, (y0 + y1) / 2, TZ)
    local p = (l > 0.5) and RED_L or ((l > 0.25) and RED_M or RED_D)
    work(ribbon({TP(x0, y0, 0.012), TP(x1, y1, 0.012)}, 2.1), {hand="detail", pile=p, coverage=1.6, clip=true, fill=true})
  end
end
-- the pins: a dark head, and on the lit ones a point of light
PIN_D = pile{{"bone black", 2}, {"raw umber", 1.5}, name="pin"}
PIN_L = pile{{"lead white", 4}, {"Naples yellow", 1.5}, name="pin, the light on it"}
local dot = brush{kind="round", width=4.2, point=0.3, lay=2.4}
for _, p in ipairs(PINS) do local q = TP(p[1], p[2], 0.015); dot:reload(PIN_D, 0.8); dot:stroke({{q[1] - 0.6, q[2]}, {q[1] + 0.6, q[2] + 0.3}}, {pressure=0.6}) end
dry_all({TP(PINS[2][1], PINS[2][2], 0.015)})
local hi = brush{kind="round", width=1.8, point=0.6, lay=2.5}
for _, p in ipairs(PINS) do
  if lit(p[1], p[2], TZ) > 0.3 then local q = TP(p[1], p[2], 0.018); hi:reload(PIN_L, 0.7); hi:stroke({{q[1] - 0.5, q[2] - 0.9}, {q[1] + 0.3, q[2] - 0.7}}, {pressure=0.35}) end
end
