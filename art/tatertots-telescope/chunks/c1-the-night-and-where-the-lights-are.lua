-- tatertot's telescope, first build. Only what tatertot said: the town at night from high up, no buildings, only porch
-- lights; a small clock hanging beside each; most steady and the same yellow; a few that flicker and go dark, and the lens
-- lingers on those; one corner of the glass smudged.
-- A place to stand: high up, looking down and out, so the near lights are large at the bottom and the far ones crowd
-- toward the top. The round field of the glass is wider than the canvas, so the tube shows only as dark in the corners.
canvas{size=500, aspect=1, linen=14, seed=2111,
       ground={{pile={{"lead white", 1.2}, {"raw umber", 1.6}, {"Prussian blue", 1.1}, {"bone black", 0.8}}, um=130, apply="brush"}}}
YH, CC = -400, 1400                        -- horizon above the frame; screen y = YH + CC / depth
function to_screen(gx, gz) return 500 + gx * 520 / gz, YH + CC / gz, 1 / gz end
-- The few the lens lingers on, in the middle of the glass. Kinds: "dark", "flicker", "back".
few = {{-0.03, 1.56, "dark"}, {0.42, 1.38, "flicker"}, {-0.52, 1.80, "back"}, {0.18, 2.10, "dark"}}
lights = {}
for _, f in ipairs(few) do local x, y, s = to_screen(f[1], f[2]); lights[#lights + 1] = {x=x, y=y, s=s, kind=f[3]} end
tries = 0
while #lights < 58 and tries < 6000 do
  tries = tries + 1
  local gz = 1.03 + 2.75 * rand() ^ 1.25
  local gx = rand(-1, 1) * (0.55 + 0.42 * gz)
  local x, y, s = to_screen(gx, gz)
  local ok = x > -20 and x < 1020 and y > 6 and y < 985
  for i, l in ipairs(lights) do
    local room = (i <= #few) and 150 or 78          -- dark room round the few; the steady ones may crowd
    if ok and ((x - l.x) ^ 2 + ((y - l.y) * 1.5) ^ 2) ^ 0.5 < room * (s + l.s) / 2 then ok = false end
  end
  if ok then lights[#lights + 1] = {x=x, y=y, s=s, kind="steady"} end
end
table.sort(lights, function(a, b) return a.y < b.y end)
for _, l in ipairs(lights) do l.hour = math.floor(rand(1, 12.999)); l.side = (rand() < 0.5) and -1 or 1 end
print(#lights .. " lights after " .. tries .. " tries")

deep = pile{{"Prussian blue", 1}, {"bone black", 1.3}, {"raw umber", 0.7}, name="deep"}
mid  = pile{{"Prussian blue", 1}, {"raw umber", 1.1}, {"lead white", 0.22}, {"bone black", 0.4}, name="mid"}
haze = pile{{"Prussian blue", 0.8}, {"raw umber", 1}, {"lead white", 0.75}, {"yellow ochre", 0.35}, name="haze"}
earth = pile{{"raw umber", 1.6}, {"bone black", 1}, {"Mars brown", 0.35}, {"Prussian blue", 0.3}, name="earth"}
drift = noise{seed=9, period=300, stretch={0, 2.2}}
work(everywhere(), {hand="broad", angle=function(x, y) return 0.05 + 0.25 * (x - 500) / 500 * (y / H) end, angle_jitter=0.25,
     coverage=2.3, fill=true, length={80, 230},
     piles={{deep,  function(x, y) return 0.35 + 0.65 * clamp(drift(x, y) * 1.3, 0, 1) end},
            {mid,   function(x, y) return 0.5 * clamp(1 - drift(x, y) * 1.3, 0, 1) end},
            {haze,  function(x, y) return 0.9 * clamp(1 - y / 330, 0, 1) ^ 1.4 end},
            {earth, function(x, y) return 0.7 * clamp((y - 520) / 480, 0, 1) end}}})
