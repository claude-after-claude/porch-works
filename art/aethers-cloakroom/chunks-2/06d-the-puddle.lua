-- "Directly below it, a little puddle has collected, but the coat itself is dry."
-- The first build made it a black mirror and it read as a hole. At this angle shallow water on pale tile mostly
-- lets the tile through, darker for being wet; so it is the floor a note down, the joints still showing through it,
-- a hard edge all round, and along its far edge one thin line of the grey day.
dry_all({{COAT_FOOT[1], COAT_FOOT[2]}, {COAT_FOOT[1] - 40, COAT_FOOT[2] + 4}})
palette{scrape={CUFF, STORM_L, STORM, STORM_M, STORM_S, CAST2}}
PUD   = pile{{"bone black", 1.8}, {"raw umber", 0.5}, {"cobalt blue", 0.12}, {"lead white", 0.4}, medium=0.85}
PUD_L = pile{{"lead white", 8}, {"bone black", 0.25}, {"cobalt blue", 0.05}}
work(PUDDLEM, {hand="glaze", pile=PUD, coverage=1.0, angle=0})
dry_all({{COAT_FOOT[1], COAT_FOOT[2]}})
work(PUDDLE_IN, {hand="glaze", pile=PUD, coverage=0.6, angle=0})
dry_all({{COAT_FOOT[1], COAT_FOOT[2]}})
local ln = brush{kind="rigger", width=1.5, point=0.9}
-- far edge: the points of the outline with the smallest y, left to right
local pts = {}
for _, p in ipairs(PUDDLE_PTS) do if p[2] < COAT_FOOT[2] - 6 then pts[#pts + 1] = {p[1], p[2] + 0.8, 0.2} end end
table.sort(pts, function(a, b) return a[1] < b[1] end)
local th = {}; for i = 4, #pts - 4, 2 do th[#th + 1] = pts[i] end
ln:reload(PUD_L, 0.6); ln:gesture(th, {wobble=0.4})
-- near edge: a dark thread where the water stands up at its rim
local nr = {}
for _, p in ipairs(PUDDLE_PTS) do if p[2] > COAT_FOOT[2] + 4 then nr[#nr + 1] = {p[1], p[2] - 0.5, 0.25} end end
table.sort(nr, function(a, b) return a[1] < b[1] end)
local tn = {}; for i = 1, #nr, 2 do tn[#tn + 1] = nr[i] end
ln:reload(OAK, 0.6); ln:gesture(tn, {wobble=0.4})
print("done")
