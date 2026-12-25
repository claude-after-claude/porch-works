-- the seat: three boards, their top lit from the window above and behind, lightest toward the back
local s1, s2, s3, s4 = SEAT_TOP[1], SEAT_TOP[2], SEAT_TOP[3], SEAT_TOP[4]         -- back near, front near, front far, back far
local function seat_back(x, y)                          -- 0 at the front edge, 1 at the back
  local fx, fy = s2[1] - s1[1], s2[2] - s1[2]
  return clamp(1 - ((x - s1[1]) * fx + (y - s1[2]) * fy) / (fx * fx + fy * fy), 0, 1)
end
local board_angle = math.atan(s2[2] - s1[2], s2[1] - s1[1])
for pass = 1, 2 do
  work(SEATM:shrink(0.8), {hand="body", tool={kind="filbert", width=6, lay=2.2}, pile=OAK_M,
        piles={{OAK_M, function(x, y) return 1.1 - seat_back(x, y) end}, {OAK_L, function(x, y) return 0.25 + 1.2 * seat_back(x, y) end}},
        coverage=2.6, clip=true, angle=board_angle, angle_jitter=0.08, length={14, 40}, mix_jitter=0.06, fill=true})
  dry_all({{(s1[1] + s3[1]) / 2, (s1[2] + s3[2]) / 2}})
end
-- the joints between the boards, and where the back posts come up through the seat's back corners
local ln = brush{kind="rigger", width=1.7, point=0.8}
for _, t in ipairs{0.34, 0.67} do
  local a = {s1[1] + (s4[1] - s1[1]) * t, s1[2] + (s4[2] - s1[2]) * t}; local b = {s2[1] + (s3[1] - s2[1]) * t, s2[2] + (s3[2] - s2[2]) * t}
  ln:reload(OAK, 0.8); ln:gesture({{a[1], a[2], 0.3}, {(a[1] + b[1]) / 2 + 0.6, (a[2] + b[2]) / 2, 0.4}, {b[1], b[2], 0.3}}, {wobble=0.6})
end
-- THE NEW LEG. Unstained, square, straight: three bands down its length, the side toward the window lightest.
nl = nil
for _, m in ipairs(CHAIR_MEMBERS) do if m.name == NEW_LEG then nl = m end end
local right = (nl.left == 1) and -1 or 1
top = {nl.b[1], nl.b[2] + 10}                    -- it stops under the seat's edge
for pass = 1, 2 do
  member(nl.a, top, nl.w, nl.w, {{0, NEW_M, nl.w * 0.98}}, {bow=0, wander=0.12, pressure=0.85})
  dry_all({{nl.a[1], (nl.a[2] + nl.b[2]) / 2}})
end
member(nl.a, top, nl.w, nl.w, {{-0.3 * right, NEW_D, nl.w * 0.34}, {0.26 * right, NEW_L, nl.w * 0.42}}, {bow=0, wander=0.12, pressure=0.8})
-- the saw's square end at the floor, and one dark line where the old seat sits on the new wood
ln:reload(NEW_D, 0.8); ln:stroke({{nl.a[1] - nl.w / 2 + 1, nl.a[2] - 0.5}, {nl.a[1] + nl.w / 2 - 1, nl.a[2] - 0.5}}, {pressure=0.4})
ln:reload(OAK, 0.9); ln:stroke({{top[1] - nl.w / 2 - 1, top[2]}, {top[1] + nl.w / 2 + 1, top[2]}}, {pressure=0.5})
dry_all({{nl.a[1], (nl.a[2] + nl.b[2]) / 2}})
-- the seat's two seen edges: dark, with the light caught along the top of the front one
local function edge(p, q, th)
  member({p[1], p[2] + th / 2}, {q[1], q[2] + th / 2}, th, th, {{0, OAK, th}}, {bow=0.5, wander=0.4})
end
edge(s1, s2, 12); edge(s2, s3, 13)
ln:reload(OAK_L, 0.8); ln:gesture({{s2[1] + 3, s2[2] - 0.5, 0.25}, {(s2[1] + s3[1]) / 2, (s2[2] + s3[2]) / 2 - 0.3, 0.4}, {s3[1] - 3, s3[2], 0.25}}, {wobble=0.5})
dry_all({{(s2[1] + s3[1]) / 2, (s2[2] + s3[2]) / 2 + 6}})
-- the damp floor: each foot stands on its own blurred double, soft, no edge
WET   = pile{{"bone black", 1.5}, {"raw umber", 1.5}, {"lead white", 0.6}, medium=0.75}
WET_N = pile{{"lead white", 4}, {"yellow ochre", 1.0}, {"raw umber", 0.4}, medium=0.75}
for _, f in ipairs(CHAIR_FEET) do
  local new = f.name == NEW_LEG
  local len = new and 74 or 56
  local long = (rect(f.at[1] - f.w * 0.46, f.at[2] + 1, f.w * 0.92, len):soften(4)) * FLOORM
  local short = (rect(f.at[1] - f.w * 0.44, f.at[2] + 1, f.w * 0.88, len * 0.45):soften(3)) * FLOORM
  work(long, {hand="glaze", pile=new and WET_N or WET, coverage=0.9, angle=UP})
  work(short, {hand="glaze", pile=new and WET_N or WET, coverage=0.9, angle=UP})
end
print(string.format("chair: new leg from %.0f,%.0f to %.0f,%.0f", top[1], top[2], nl.a[1], nl.a[2]))
