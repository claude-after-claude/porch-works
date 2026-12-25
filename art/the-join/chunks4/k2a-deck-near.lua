-- The deck: boards laid across, dark with wet, eleven metres from railing to railing, bending gently left and going
-- into the fog. Nothing veiled: fifteen bands, each mixed further toward the glow before it goes on, wet into wet,
-- with no blender (one worked along the bridge combed the far end into teeth). It runs a quarter of a metre past the railing's line, so the railing
-- stands on it.
days = 0
while (drying(300, 600) ~= "dry" or drying(600, 300) ~= "dry" or drying(GX, GY) ~= "dry" or drying(GX, GY - 40) ~= "dry" or drying(700, 500) ~= "dry") and days < 300 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
function air(d) return clamp((d - 4) / 26, 0, 1) ^ 0.9 end           -- how much fog lies in front of something d metres off
FOG_GLOW = {{"lead white", 6}, {"yellow ochre", 0.3}, {"orange chrome", 0.26}, {"orange vermilion", 0.07}}
FOG_MID  = {{"lead white", 5}, {"yellow ochre", 0.4}, {"orange chrome", 0.2}, {"raw umber", 0.4}, {"cobalt blue", 0.25}}
function total(l) local t = 0; for _, c in ipairs(l) do t = t + c[2] end; return t end
N_MIX = 0
function into(base, a, fog)                           -- the base colour with a share a of fog in it, 4 units in all
  local t, sum = {}, {}
  for _, c in ipairs(base) do sum[c[1]] = (sum[c[1]] or 0) + 4 * c[2] / total(base) * (1 - a) end
  for _, c in ipairs(fog) do sum[c[1]] = (sum[c[1]] or 0) + 4 * c[2] / total(fog) * a end
  for tube, parts in pairs(sum) do if parts > 0.001 then t[#t + 1] = {tube, parts} end end
  table.sort(t, function(p, q) return p[1] < q[1] end)
  N_MIX = N_MIX + 1; t.name = "mix" .. N_MIX
  return pile(t)
end
BANDS = {0, 0.12, 0.25, 0.4, 0.55, 0.7, 0.82, 0.92}
function banded(base, fog) local o = {}; for i, a in ipairs(BANDS) do o[i] = into(base, a, fog or FOG_MID) end; return o end
function band(set, d)                                 -- the mixture for something d metres off
  local a, best, bi = air(d), 9, 1
  for i, b in ipairs(BANDS) do if math.abs(b - a) < best then best, bi = math.abs(b - a), i end end
  return set[bi]
end
function deck_between(s0, s1)
  local pts, n = {}, 5
  for i = 0, n do local s = s0 + (s1 - s0) * i / n; local x, y = RR(s, 0, 0.25); pts[#pts + 1] = {x, y} end
  for i = n, 0, -1 do                                 -- the left side, cut off just outside the canvas along the seam's own line
    local s = s0 + (s1 - s0) * i / n
    local xr, yr = RR(s, 0, 0.25); local xl, yl = LL(s, 0, 0.25)
    local t = (xl < -60) and (xr + 60) / (xr - xl) or 1
    pts[#pts + 1] = {xr + (xl - xr) * t, yr + (yl - yr) * t}
  end
  if s0 < 2.5 then pts[#pts + 1] = {-60, 900}; pts[#pts + 1] = {1100, 900} end
  return poly(pts, true)
end
WET = {{"bone black", 2.2}, {"raw umber", 1.2}, {"cobalt blue", 0.55}, {"lead white", 0.12}}
SHEEN = {{"bone black", 1.1}, {"raw umber", 1.0}, {"cobalt blue", 0.75}, {"lead white", 0.6}}       -- a board that holds more water
function ground(x, y)                                 -- the point of the deck seen at a canvas point: s metres on, X across
  local dx, dy = (x - CX) / F, (CY - y) / F
  local t = -EYE_H / (math.sin(PITCH) + dy * math.cos(PITCH))
  if t <= 0 then return 60, 0 end
  local z1, x1 = t * (math.cos(PITCH) - dy * math.sin(PITCH)), t * dx
  return -x1 * math.sin(YAW) + z1 * math.cos(YAW), x1 * math.cos(YAW) + z1 * math.sin(YAW) + XE
end
BOARD = 0.22
function board_sheen(x, y)                            -- every board its own share of sheen, the same all along it
  local b = math.floor(ground(x, y) / BOARD)
  local h = (math.sin(b * 12.9898) * 43758.5453) % 1
  return 0.5 * h * h
end
function seam_angle(s) local xr, yr = RR(s, 0); local xl, yl = LL(s, 0); return math.atan(yr - yl, xr - xl) end
deck_all = deck_between(1.9, 33)                    -- strokes are not kept inside their mask unless told: every band is clipped to the deck
edges = {1.9, 3.0, 4.0, 5.2, 6.6, 8.2, 10, 12, 14.2, 16.5, 19, 21.5, 24, 26.5, 29, 32}
function lay_deck(i0, i1)
  for i = i0, i1 do
  local s0, s1 = edges[i], edges[i + 1]
  local a = air((s0 + s1) / 2) ^ 1.15
  if i == #edges - 1 then a = 0.97 end
  work(deck_between(s0, s1 + 0.15), {hand="body", tool={kind="filbert", width=(s0 < 8) and 14 or 9}, angle=seam_angle((s0 + s1) / 2), angle_jitter=0.04,
       coverage=3, fill=true, clip=deck_all, length={60, 200}, edge=(i >= #edges - 2) and "lost" or "firm",
       piles={{into(WET, a, FOG_GLOW), 1}, {into(SHEEN, a, FOG_GLOW), board_sheen}}})
end
end
lay_deck(1, 4)
