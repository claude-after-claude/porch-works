-- The deck: boards laid across, dark with wet, bending gently left and going into the fog not far ahead.
days = 0
while (drying(300, 600) ~= "dry" or drying(600, 500) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
function air(s) return clamp((s - 2.5) / 14, 0, 1) ^ 0.9 end           -- how much fog lies between me and s metres on: 0 none, 1 all
-- how far along the deck a canvas point is: a table of the centre line's y, searched
DEPTH = {}
for i = 0, 400 do local s = 0.7 + i * 0.06; local _, y = proj(s, -K * s * s, 0); DEPTH[#DEPTH + 1] = {y, s} end
function s_at(x, y)
  for i = 1, #DEPTH do if DEPTH[i][1] <= y then return DEPTH[i][2] end end
  return DEPTH[#DEPTH][2]
end
edge = {}
for _, s in ipairs{0.85, 1.0, 1.25, 1.5, 2, 3, 4.85, 7, 10, 14, 18, 24, 34} do local x, y = RR(s, 0); edge[#edge + 1] = {x, y} end
for _, s in ipairs{34, 24, 18, 14, 10, 7, 4.85, 3, 2.4, 2, 1.6} do local x, y = LL(s, 0); edge[#edge + 1] = {x, y} end
edge[#edge + 1] = {-200, 1400}
deck_m = poly(edge, true)
wet_dark = pile{{"bone black", 2}, {"raw umber", 1.1}, {"cobalt blue", 0.5}, {"lead white", 0.2}, name="wet_dark"}
wet_mid  = pile{{"raw umber", 1.3}, {"cobalt blue", 0.55}, {"lead white", 1.1}, {"bone black", 0.6}, name="wet_mid"}
wet_far  = pile{{"lead white", 3}, {"raw umber", 0.75}, {"cobalt blue", 0.45}, {"yellow ochre", 0.15}, name="wet_far"}
function board_angle(x, y) return -0.06 - 0.09 * clamp((y - 430) / 300, 0, 1) end
work(deck_m, {hand="body", tool={kind="filbert", width=14}, angle=board_angle, angle_jitter=0.05, coverage=3, fill=true, length={50, 160}, edge="firm",
     piles={{wet_dark, function(x, y) return (1 - air(s_at(x, y))) ^ 1.6 end},
            {wet_mid,  function(x, y) local a = air(s_at(x, y)); return 0.25 + 1.2 * a * (1 - a) end},
            {wet_far,  function(x, y) return air(s_at(x, y)) ^ 1.3 end},
            {fog_warm, function(x, y) return 1.3 * clamp(air(s_at(x, y)) - 0.7, 0, 1) end}}})
