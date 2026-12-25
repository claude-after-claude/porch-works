-- THE FRAME AND THE GLASS. shimmer: "give the glass a thin frame to be in... You were right that a frame says picture.
-- I think it also says glass." A thin dark wooden frame just inside the stone, seen against the light so it is nearly
-- a silhouette; but its inner returns, the narrow faces that look across the pane at each other, take the warmth
-- from beyond, and that thin warm line all round the pane is the frame's way of saying where the light is.
-- Then the green "at the edge where it is thickest": along the foot of the pane, a breath of it up the sides.
local days = 0
while (drying(300, 400) ~= "dry" or drying(600, 600) ~= "dry" or drying(700, 300) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
palette{scrape={ED1, ED2, ED3}}
FW = 19                                                       -- the frame's width on the canvas: two and a half centimetres
PX0, PX1, PY0, PY1 = GX0 + FW, GX1 - FW, GY0 + FW, GY1 - FW * 1.25
PANE = rect(PX0, PY0, PX1 - PX0, PY1 - PY0)
FRAME_D = pile{{"bone black", 2.6}, {"raw umber", 1.6}, {"burnt sienna", 0.3}, name="frame"}                                            -- about 40,33,28
FRAME_L = pile{{"yellow ochre", 1.2}, {"raw umber", 1.6}, {"burnt sienna", 0.6}, {"bone black", 0.5}, {"lead white", 0.3}, name="frame's returns"}   -- about 110,85,62
local framem = GLASS - PANE
work(framem, {hand="body", tool="filbert 6", pile=FRAME_D, coverage=3, clip=true,
              angle=function(x, y) if x < PX0 or x > PX1 then return math.pi / 2 end; return 0 end, length={30, 90}, fill=true})
do local d2 = 0; while drying(GX0 + 8, 400) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(4 * 24 * 60) end
local fl = brush{kind="flat", width=2.6, lay=1.4}
local function line(a, b, pr)
  local n = math.max(1, math.floor(math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2) / 50 + 0.5))
  for i = 0, n - 1 do
    fl:reload(FRAME_L, 0.9)
    fl:stroke({{lerp(a[1], b[1], i / n), lerp(a[2], b[2], i / n)}, {lerp(a[1], b[1], (i + 1) / n), lerp(a[2], b[2], (i + 1) / n)}}, {pressure=pr, ramps={0.02, 0.02}})
  end
end
line({PX0 - 1.2, PY0}, {PX0 - 1.2, PY1}, 0.55); line({PX1 + 1.2, PY0}, {PX1 + 1.2, PY1}, 0.45)
line({PX0, PY1 + 1.4}, {PX1, PY1 + 1.4}, 0.6); line({PX0, PY0 - 1.2}, {PX1, PY0 - 1.2}, 0.35)
-- the green
GREEN2 = pile{{"viridian", 1}, {"lead white", 0.6}, {"yellow ochre", 0.3}, medium=0.8, name="glass green"}
local foot = mask(function(x, y)
  if x < PX0 or x > PX1 or y < PY0 or y > PY1 then return 0 end
  local b = clamp(1 - (PY1 - y) / 15, 0, 1) ^ 1.4
  local s = 0.35 * clamp(1 - math.min(x - PX0, PX1 - x) / 6, 0, 1) ^ 1.4
  local t = 0.25 * clamp(1 - (y - PY0) / 5, 0, 1) ^ 1.4
  return math.max(b, s, t)
end)
work(foot, {hand="glaze", pile=GREEN2, coverage=1, angle=0, clip=PANE})
