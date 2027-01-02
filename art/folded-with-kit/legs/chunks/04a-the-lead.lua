-- THE LEAD: the red cord from the fold, leaning right as Kit left it, down to the top of the shell; once round the
-- shell along a seam between two plates; and a bow on top, as on a parcel.
clear(); dry_all(TORT_AT)
local cd, c, cl = mix("cordd"), mix("cord"), mix("cordl")
local function cord(path, w0, w1, twist)
  local at = {}; for k = 2, #path - 1 do at[#at + 1] = path[k] end
  for k = 1, #path - 1 do stroke(path[k], path[k + 1], cd, w0, {kind="round", piece=40}) end
  dry_all(at)
  for k = 1, #path - 1 do stroke(path[k], path[k + 1], c, w1, {kind="round", piece=40}) end
  dry_all(at)
  if twist then
    for k = 1, #path - 1 do
      local a, b = path[k], path[k + 1]; local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
      local n = math.floor(L / 7)
      for i = 0, n - 1 do local t = (i + 0.5) / n; local x, y = a[1] + dx * t, a[2] + dy * t
        line({{x - 2.1, y - 1.6}, {x + 0.2, y + 1.4}}, cl, 1.3, {load=0.6, ends=0.7, wobble=0.05}) end
    end
  end
end
cord(F.band, 5.6, 4.0, true)
cord(F.lead, 6.2, 4.6, true)
-- the bow: two loops and two ends
local tx, ty = F.tie[1], F.tie[2]
local loops = {
  {{tx, ty}, {tx - 9, ty - 9}, {tx - 19, ty - 8}, {tx - 21, ty - 1}, {tx - 13, ty + 3}, {tx, ty}},
  {{tx, ty}, {tx + 8, ty - 10}, {tx + 18, ty - 10}, {tx + 21, ty - 3}, {tx + 13, ty + 2}, {tx, ty}},
  {{tx, ty}, {tx - 6, ty + 9}, {tx - 12, ty + 17}},
  {{tx, ty}, {tx + 5, ty + 9}, {tx + 12, ty + 15}}}
for _, lp in ipairs(loops) do for k = 1, #lp - 1 do stroke(lp[k], lp[k + 1], cd, 3.6, {kind="round", piece=30}) end end
dry_all({{tx - 19, ty - 8}, {tx + 18, ty - 10}})
for _, lp in ipairs(loops) do for k = 1, #lp - 1 do stroke(lp[k], lp[k + 1], c, 2.4, {kind="round", piece=30}) end end
dry_all({{tx - 19, ty - 8}, {tx + 18, ty - 10}})
dab(tx, ty, cd, 6.0); dry_all({{tx, ty}}); dab(tx, ty, c, 4.2)
