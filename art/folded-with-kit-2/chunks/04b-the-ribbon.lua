-- THE RIBBON: Kit's marigold band, leaning right as Kit left it, turning over once, and tied in a bow round the
-- duck's neck. Three black lines run along it as far as the turn.
clear(); dry_all(DUCK_AT); dry_all(WATER_AT); dry_all(RIM_AT)
local m0, md, ml, bk = mix("mari"), mix("marid"), mix("maril"), mix("black")
local function strip(c)                          -- the outline of a band from its middle line and widths
  local L, R = {}, {}
  for k = 1, #c do
    local a, b = c[math.max(1, k - 1)], c[math.min(#c, k + 1)]
    local dx, dy = b[1] - a[1], b[2] - a[2]; local n = math.sqrt(dx * dx + dy * dy)
    local nx, ny = -dy / n, dx / n
    L[#L + 1] = {c[k][1] + nx * c[k][3] / 2, c[k][2] + ny * c[k][3] / 2}
    table.insert(R, 1, {c[k][1] - nx * c[k][3] / 2, c[k][2] - ny * c[k][3] / 2})
  end
  for _, q in ipairs(R) do L[#L + 1] = q end
  return poly(L)
end
local RB = strip(F.rib_centre)
local at = {}; for k = 2, #F.rib_centre - 1, 3 do at[#at + 1] = {F.rib_centre[k][1], F.rib_centre[k][2]} end
lay(RB, md, {passes=1, w=5, angle=UP, length={20, 60}, at=at})
lay(RB, m0, {passes=2, w=4, angle=UP, length={20, 60}, at=at})
-- darker where it turns over, a lighter length down its left side above the turn
for k = 1, #F.rib_centre - 1 do
  local a, b = F.rib_centre[k], F.rib_centre[k + 1]
  if a[2] > 150 and a[2] < 215 then stroke({a[1], a[2]}, {b[1], b[2]}, md, math.max(2, a[3] * 0.7), {kind="round", piece=30}) end
  if a[2] < 150 then stroke({a[1] - a[3] * 0.18, a[2]}, {b[1] - b[3] * 0.18, b[2]}, ml, 2.2, {kind="round", piece=30, load=0.6}) end
end
dry_all(at)
for _, ln in ipairs(F.rib_lines) do
  for k = 1, #ln - 1 do stroke({ln[k][1], ln[k][2]}, {ln[k + 1][1], ln[k + 1][2]}, bk, (ln[k][2] < 150) and 1.5 or 1.0, {kind="round", piece=30, wobble=0.05}) end
end
-- round the neck, and the bow at the nape: two loops, two ends, a knot
local NB = strip(F.band_centre)
lay(NB, md, {passes=1, w=3, angle=0.2, length={6, 16}, at={{F.bow_at[1], F.bow_at[2]}}})
lay(NB, m0, {passes=1, w=2.4, angle=0.2, length={6, 16}, at={{F.bow_at[1], F.bow_at[2]}}})
local bx, by = F.bow_at[1], F.bow_at[2]
local bat = {{bx + 15, by - 6}, {bx - 14, by - 6}, {bx, by}}
for _, lp in ipairs(F.bow) do for k = 1, #lp - 1 do stroke(lp[k], lp[k + 1], md, 4.6, {kind="round", piece=30}) end end
dry_all(bat)
for _, lp in ipairs(F.bow) do for k = 1, #lp - 1 do stroke(lp[k], lp[k + 1], m0, 3.2, {kind="round", piece=30}) end end
dry_all(bat)
dab(bx, by, md, 6.2); dry_all({{bx, by}}); dab(bx, by, m0, 4.2)
