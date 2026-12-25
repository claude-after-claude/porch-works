-- Everything that is far: the cables going out overhead, their hangers, the left-hand railing (its inner face turned
-- away from the light), and the right-hand railing beyond the join. Each thing is mixed toward the fog by how much fog
-- lies in front of it; nothing is veiled afterwards.
days = 0
while (drying(300, 600) ~= "dry" or drying(420, 360) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
-- First the deck's far end, which I laid as a pale horn with a hard edge. It should be gone by eighteen metres:
-- fog over it from sixteen on, and a thin veil of fog from nine to sixteen.
function stretch_of_deck(s0, s1)
  local pts = {}
  for s = s0, s1, 1 do local x, y = RR(s, 0); pts[#pts + 1] = {x + 6, y} end
  for s = s1, s0, -1 do local x, y = LL(s, 0); pts[#pts + 1] = {x - 6, y} end
  return poly(pts, true)
end
fog_here = {{fog_cool, 0.6}, {fog_warm, function(x, y) return 1.1 * warmth(x, y) + 0.22 * clamp(1 - x / 700, 0, 1) end}}
work(stretch_of_deck(15, 37), {hand="body", tool={kind="filbert", width=14}, angle=0.05, angle_jitter=0.2, coverage=3, fill=true, length={30, 90}, edge="lost", piles=fog_here})
work(stretch_of_deck(9, 16), {hand="glaze", tool={kind="filbert", width=16}, angle=-0.05, angle_jitter=0.15, coverage=0.9, length={40, 120}, edge="lost", piles=fog_here})
blend(stretch_of_deck(8, 37), {angle=0.1})
wait(6 * 24 * 60)
FOG = {{"lead white", 5}, {"yellow ochre", 0.3}, {"orange chrome", 0.12}, {"raw umber", 0.15}, {"cobalt blue", 0.1}}
function total(l) local t = 0; for _, c in ipairs(l) do t = t + c[2] end; return t end
function into_fog(base, a, name)                      -- the base colour with a share a of fog in it, 4 units in all
  local t, tb, tf = {}, total(base), total(FOG)
  local sum = {}                                       -- a tube may be in both lists, and a part must be more than nothing
  for _, c in ipairs(base) do sum[c[1]] = (sum[c[1]] or 0) + 4 * c[2] / tb * (1 - a) end
  for _, c in ipairs(FOG) do sum[c[1]] = (sum[c[1]] or 0) + 4 * c[2] / tf * a end
  for tube, parts in pairs(sum) do if parts > 0.001 then t[#t + 1] = {tube, parts} end end
  t.name = name
  return pile(t)
end
BANDS = {0, 0.2, 0.4, 0.6, 0.78, 0.9}
function banded(base, name) local o = {}; for i, a in ipairs(BANDS) do o[i] = into_fog(base, a, name .. i) end; return o end
function band(set, s)                                 -- the mixture for something s metres on
  local a, best, bi = air(s), 9, 1
  for i, b in ipairs(BANDS) do if math.abs(b - a) < best then best, bi = math.abs(b - a), i end end
  return set[bi]
end
APRICOT = {{"lead white", 2.0}, {"orange chrome", 1.3}, {"deep cadmium", 0.7}, {"vermilion", 0.08}}        -- the city's orange
INES    = {{"red lead", 1.4}, {"orange vermilion", 1.0}, {"burnt sienna", 0.55}, {"cadmium red", 0.35}}     -- redder and darker
APRICOT_SH = {{"lead white", 1.2}, {"orange chrome", 1.3}, {"deep cadmium", 0.5}, {"raw sienna", 0.7}, {"raw umber", 0.4}}
INES_SH    = {{"red lead", 1.2}, {"orange vermilion", 0.8}, {"burnt sienna", 0.8}, {"raw umber", 0.5}, {"permanent alizarin", 0.25}}
IRON = {{"bone black", 1.2}, {"raw umber", 1}, {"cobalt blue", 0.5}, {"lead white", 0.6}}
apricot, ines, apricot_sh, ines_sh, iron = banded(APRICOT, "apricot"), banded(INES, "ines"), banded(APRICOT_SH, "apricot_sh"), banded(INES_SH, "ines_sh"), banded(IRON, "iron")
warm_edge = pile{{"lead white", 4}, {"yellow ochre", 0.7}, {"orange chrome", 0.45}, name="warm_edge"}

BR = {}                                               -- one brush for each width I need, made once
function line(pts, p, width, press)                   -- a line of a given width in canvas units through canvas points
  local w = math.max(1, math.floor(width + 0.5))
  if not BR[w] then BR[w] = (w <= 4) and brush{kind="rigger", width=w, point=1} or brush{kind="round", width=w, lay=2} end
  local g = {}
  for i, q in ipairs(pts) do g[i] = {q[1], q[2], press or 0.8} end
  BR[w]:reload(p, 1); BR[w]:gesture(g, {})
end
function thick(metres, z) return F * metres / z end

-- the two cables, lowest about here and climbing into the fog toward the next tower; then a hanger every three and a half metres
function cable_h(s) return 3.2 + 0.012 * (s - 2) ^ 2 end
for _, side in ipairs{1, -1} do
  local s = 4.5
  while s < 27 do
    local s2 = s + 1.5
    local x1, y1, z = proj(s, -K * s * s + side * (DECK / 2 + 0.4), cable_h(s))
    local x2, y2 = proj(s2, -K * s2 * s2 + side * (DECK / 2 + 0.4), cable_h(s2))
    if air(s) < 0.97 then
      local w = thick(0.08, z)
      line({{x1, y1}, {x2, y2}}, band(iron, s + 2), w, 0.85)
      if air(s) < 0.75 then line({{x1 - w * 0.4, y1 - w * 0.15}, {x2 - w * 0.4, y2 - w * 0.15}}, into_fog({{"lead white", 4}, {"yellow ochre", 0.7}, {"orange chrome", 0.45}}, air(s) * 0.6, "we"), math.max(1, w * 0.28), 0.6) end
    end
    s = s2
  end
  for _, hs in ipairs{6.5, 10, 13.5, 17, 20.5} do
    if air(hs) < 0.97 then
      local X = -K * hs * hs + side * (DECK / 2 + 0.4)
      local x1, y1, z = proj(hs, X, -0.1)
      local x2, y2 = proj(hs, X, cable_h(hs))
      local w = thick(0.03, z)
      line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, band(iron, hs + 2), w, 0.8)
      if hs < 11 then line({{x1 - w * 0.5, y1}, {x2 - w * 0.5, y2}}, into_fog({{"lead white", 4}, {"yellow ochre", 0.7}, {"orange chrome", 0.45}}, air(hs) * 0.6, "we"), 1, 0.5) end
    end
  end
end

-- a railing from s0 to s1: top rail, bottom rail, and a bar every hand's width (fewer where they would close up)
PITCH_BAR = 11 * 0.3048 / 33
function railing(P, s0, s1, lit_a, lit_i)
  local s = s0
  while s < s1 do                                     -- the rails, in short pieces so their width can change
    local s2 = math.min(s1, s + ((s < 6) and 0.4 or 1.2))
    local set = (s < JOIN) and lit_a or lit_i
    for _, h in ipairs{TOP, BOT} do
      local x1, y1, z = P(s, h); local x2, y2 = P(s2, h)
      if air(s) < 0.97 then line({{x1, y1}, {x2, y2}}, band(set, s), thick((h == TOP) and 0.05 or 0.04, z), 0.85) end
    end
    s = s2
  end
  local i = math.ceil((s0 - START) / PITCH_BAR)
  while START + i * PITCH_BAR < s1 do
    local sb = START + i * PITCH_BAR
    local x1, y1, z = P(sb, TOP); local x2, y2 = P(sb, BOT)
    local gap = thick(PITCH_BAR, z) * 0.35             -- roughly how far apart neighbours are on the canvas
    local every = (gap > 1.4) and 1 or (gap > 0.7) and 2 or 4
    if i % every == 0 and air(sb) < 0.95 then
      line({{x1, y1}, {x2, y2}}, band((sb < JOIN - 0.01) and lit_a or lit_i, sb), thick(0.018, z), (every == 1) and 0.8 or 0.55)
    end
    i = i + 1
  end
end
railing(LL, 2.6, 30, apricot_sh, ines_sh)             -- the left-hand railing, as far as it can be seen
railing(RR, JOIN + PITCH_BAR, 30, apricot, ines)      -- the right-hand one after the join: Ines's orange, even
