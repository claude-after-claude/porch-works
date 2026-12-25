-- The right-hand railing from where it comes into the picture to the join: the girl's eleven feet, in the city's
-- apricot, every stroke showing. The first foot and a half goes every way at once and the slant changes where she
-- changed hands; then the strokes run even, bar after bar. On the last bar the two oranges meet under two finger
-- marks drawn once down it.
-- First the patch of fog below the join, which I have now spoiled twice: opaque, in the mixture the fog has there.
fog_there = pile{{"lead white", 5}, {"raw umber", 0.2}, {"cobalt blue", 0.16}, {"yellow ochre", 0.17}, {"orange chrome", 0.08}, {"vermilion", 0.03}, name="fog_there"}
patch = poly({{520, 412}, {668, 412}, {672, 492}, {592, 492}, {548, 462}, {528, 438}}, true)
work(patch, {hand="body", tool={kind="filbert", width=14}, angle=0.05, angle_jitter=0.25, coverage=3, fill=true, length={20, 60}, edge="lost", pile=fog_there,
     clip=everywhere() - deck_m})
days = 0
while (drying(600, 450) ~= "dry" or drying(700, 640) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)

AP_L = {{"lead white", 2.8}, {"orange chrome", 1.0}, {"orange vermilion", 0.4}, {"deep cadmium", 0.3}}
AP_D = {{"lead white", 1.3}, {"orange chrome", 1.1}, {"orange vermilion", 0.8}, {"deep cadmium", 0.2}}
ap_l, ap_d = banded(AP_L, "ap_l_"), banded(AP_D, "ap_d_")
function one_of(s, k) local sets = {apricot, ap_l, ap_d}; return band(sets[(k % 3) + 1], s) end
HALF = START + 1.5 * 0.3048                       -- where the first foot and a half ends
HANDS = START + 0.26                              -- where she changed hands
-- 1. the even part first, far to near, so nearer strokes lie over further ones: rails in short strokes, a bar a stroke
k = 0
s = JOIN - 0.11
while s > HALF - 0.05 do
  for _, h in ipairs{TOP, BOT} do
    local x1, y1, z = RR(s, h); local x2, y2 = RR(s + 0.13, h)
    k = k + 1
    line({{x1, y1}, {x2, y2}}, one_of(s, k), thick((h == TOP) and 0.05 or 0.04, z), 0.85)
  end
  s = s - 0.105
end
for i = 32, 5, -1 do
  local sb = START + i * PITCH_BAR
  local x1, y1, z = RR(sb, TOP); local x2, y2 = RR(sb, BOT)
  local w = thick(0.018, z)
  line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, one_of(sb, i), w, 0.85)
  if w >= 3 then line({{x1 - w * 0.3, y1}, {x2 - w * 0.3, y2}}, band(ap_l, sb), math.max(1, w * 0.3), 0.6) end      -- the light, from the left
end
-- 2. the first foot and a half: a coat under it, then short strokes at every slant, leaning one way and then the other
s = HALF
while s > START - 0.35 do
  for _, h in ipairs{TOP, BOT} do
    local x1, y1, z = RR(s, h); local x2, y2 = RR(s + 0.13, h)
    line({{x1, y1}, {x2, y2}}, band(apricot, s), thick((h == TOP) and 0.05 or 0.04, z), 0.85)
  end
  s = s - 0.105
end
for i = 4, 0, -1 do
  local sb = START + i * PITCH_BAR
  local x1, y1, z = RR(sb, TOP); local x2, y2 = RR(sb, BOT)
  line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, band(apricot, sb), thick(0.018, z), 0.85)
end
dab = brush{kind="round", width=5, lay=2.2}
function every_way(x, y, s, len, k)
  local lean = (s < HANDS) and 0.9 or -0.9                         -- radians from upright: one hand, then the other
  local th = lean + rand(-1.05, 1.05)
  local dx, dy = math.sin(th) * len / 2, -math.cos(th) * len / 2
  dab:reload(band((k % 2 == 0) and ap_l or ap_d, s), 1)
  dab:gesture({{x - dx, y - dy, 0.8}, {x + dx, y + dy, 0.7}}, {})
end
k = 0
s = START - 0.3
while s < HALF do                                                   -- along the two rails
  for _, h in ipairs{TOP, BOT} do
    local x, y, z = RR(s, h + rand(-0.012, 0.012))
    k = k + 1; every_way(x, y, s, thick(0.05, z) * 0.95, k)
  end
  s = s + 0.035
end
for i = 0, 4 do                                                     -- and down each of her first five bars
  local sb = START + i * PITCH_BAR
  local h = TOP - 0.05
  while h > BOT + 0.03 do
    local x, y, z = RR(sb, h)
    k = k + 1; every_way(x, y, sb, thick(0.018, z) * 1.5, k)
    h = h - 0.035
  end
end
-- 3. the last bar: the two oranges together, and two finger marks drawn once down it
both = {}
for _, c in ipairs(APRICOT) do both[#both + 1] = {c[1], c[2] / total(APRICOT)} end
for _, c in ipairs(INES) do both[#both + 1] = {c[1], c[2] / total(INES)} end
x1, y1, z = RR(JOIN, TOP); x2, y2 = RR(JOIN, BOT)
w = thick(0.018, z)
line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(both, air(JOIN), "both"), w + 0.6, 0.85)
for _, h in ipairs{TOP, BOT} do                                     -- the rails across the join, in the same mixture
  local xa, ya, zz = RR(JOIN - 0.05, h); local xb, yb = RR(JOIN + PITCH_BAR + 0.02, h)
  line({{xa, ya}, {xb, yb}}, into_fog(both, air(JOIN), "both"), thick((h == TOP) and 0.05 or 0.04, zz), 0.85)
end
finger = brush{kind="rigger", width=1, point=1}
finger:load(band(ap_l, JOIN), 0.7); finger:gesture({{x1 - w * 0.22, y1 + 5, 0.3}, {(x1 + x2) / 2 - w * 0.22, (y1 + y2) / 2, 0.35}, {x2 - w * 0.22, y2 - 5, 0.25}}, {})
finger:reload(band(ines, JOIN), 0.7); finger:gesture({{x1 + w * 0.26, y1 + 5, 0.3}, {(x1 + x2) / 2 + w * 0.26, (y1 + y2) / 2, 0.35}, {x2 + w * 0.26, y2 - 5, 0.25}}, {})
