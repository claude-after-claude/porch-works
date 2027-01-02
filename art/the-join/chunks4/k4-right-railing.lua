-- The right-hand railing, far to near. Past ten metres it is seen so nearly along its length that the bars close
-- into one band; from there back to the join every bar is Ines's, even, as if nobody had painted it; then the bar
-- where the two oranges meet; then the girl's eleven feet in the city's apricot with every stroke showing, and by my
-- knee, at the picture's right edge, her first foot and a half going every way at once.
days = 0
while (drying(800, 450) ~= "dry" or drying(600, 400) ~= "dry" or drying(900, 600) ~= "dry") and days < 300 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
START = 2.6; JOIN = START + 11 * 0.3048
HALF = START + 1.5 * 0.3048                       -- where the first foot and a half ends
HANDS = START + 0.26                              -- where she changed hands
R_TOP0, R_BOT1 = TOP - 0.14, BOT + 0.08           -- the underside of the top rail, the top of the bottom rail
function ribbon(s0, s1, h0, h1)
  local pts, n = {}, 3
  for i = 0, n do local s = s0 + (s1 - s0) * i / n; local x, y = RR(s, h1); pts[#pts + 1] = {x, y} end
  for i = n, 0, -1 do local s = s0 + (s1 - s0) * i / n; local x, y = RR(s, h0); pts[#pts + 1] = {x, y} end
  return poly(pts, true)
end
function along(s, h) local x1, y1 = RR(s, h); local x2, y2 = RR(s + 0.3, h); return math.atan(y2 - y1, x2 - x1) end
function rail_piece(s0, s1, h0, h1, p, edge)
  local _, _, z = RR(s0, h0)
  work(ribbon(s0, s1, h0, h1), {hand="body", tool={kind="filbert", width=math.min(6, math.max(3, math.floor(thick(h1 - h0, z) / 2.2)))}, angle=along(s0, h0), angle_jitter=0.03,
       coverage=3, fill=true, clip=true, length={12, 50}, edge=edge or "firm", pile=p})
end
-- 1. beyond eight metres: one band, going into the fog, laid in thin strokes along its length, the top one last, so
-- that its top is one line. (Filled as a shape it was an orange cloud, and then a row of scallops.)
s = 37
while s > 8.4 do
  local xq, yq, zq = RR(s - 0.5, 0.6)
  if far(zq) < 0.97 then
    local body, rails = tone_at(INES, zq + 1.5, xq, yq), tone_at(INES, zq, xq, yq)
    local _, yt = RR(s - 0.5, TOP); local _, yb = RR(s - 0.5, BOT)
    local rows, d = math.max(2, math.ceil((yb - yt) / 2.6)), 1.6 * zq / F
    for r = 0, rows do
      local h = BOT + d + (TOP - BOT - 2 * d) * r / rows
      local x1, y1 = RR(s + 0.4, h); local x2, y2 = RR(s - 1.4, h)   -- each metre begun well inside the last: with a hand's overlap there was a seam of fog every metre
      line({{x1, y1}, {x2, y2}}, (h > R_TOP0 or h < R_BOT1) and rails or body, 3, 0.85)
    end
  end
  s = s - 1
end
-- 2. from there back to the join: Ines's. Bars first, because a stroke leaves a tail where the brush lifts, and the
-- rails go on over the tails. (I stopped the bars short of the rail to be safe, and they hung in the air above it.
-- Clément saw that; I hadn't. A stroke also thins to a point over its last part as the brush lifts, so each bar is
-- lifted late and runs most of the way through the bottom rail, which is painted over it.)
BLUNT = {0.04, 0.06}
i = math.floor((9.6 - START) / PITCH_BAR)
while i > 33 do
  local sb = START + i * PITCH_BAR
  local x1, y1, z = RR(sb, R_TOP0 + 0.02); local x2, y2 = RR(sb, BOT + 0.03)
  line({{x1, y1}, {x2, y2}}, tone(INES, z), thick(0.025, z), 0.85, BLUNT)
  i = i - 1
end
s = 9.6
while s > JOIN + 0.05 do
  local s2 = math.max(JOIN + 0.03, s - 0.6)
  local _, _, z = RR(s2, TOP)
  rail_piece(s2, s, BOT, R_BOT1, tone(INES, z))
  rail_piece(s2, s, R_TOP0, TOP, tone(INES, z))
  local x1, y1 = RR(s, TOP); local x2, y2 = RR(s2, TOP)
  line({{x1, y1}, {x2, y2}}, tone(INES_LT, z), 1, 0.55)
  s = s2
end
function rivet(s, light, dark)                    -- a rivet head in the top rail: a light point upper left, a dark crescent lower right
  local x, y, z = RR(s, TOP - 0.07)
  local r = thick(0.032, z) / 2
  if r < 0.9 then return end
  line({{x - r * 0.3, y + r}, {x + r * 0.75, y + r * 0.7}, {x + r, y - r * 0.3}}, dark, math.max(1, r * 0.7), 0.8)
  line({{x - r * 0.7, y - r * 0.2}, {x - r * 0.1, y - r * 0.7}}, light, math.max(1, r * 0.7), 0.8)
end
s = JOIN + 0.06 + 0.12 * 20
RIV_I = {{"Indian red", 1}, {"raw umber", 0.8}, {"bone black", 0.3}}
while s > JOIN + 0.05 do local _, _, z = RR(s, TOP); rivet(s, tone(INES_LT, z), tone(RIV_I, z)); s = s - 0.12 end

-- 3. the girl's eleven feet. Three apricots, near enough that a stroke shows beside its neighbour and a bar is still one colour.
AP_L = {{"lead white", 2.5}, {"orange chrome", 1.15}, {"deep cadmium", 0.6}, {"vermilion", 0.05}}
AP_D = {{"lead white", 1.6}, {"orange chrome", 1.35}, {"deep cadmium", 0.6}, {"orange vermilion", 0.3}}
AP_SH = {{"burnt sienna", 1}, {"raw umber", 0.6}, {"orange chrome", 0.6}}
AP_TOP = {{"lead white", 4}, {"orange chrome", 0.7}, {"deep cadmium", 0.5}}
function one_of(z, k) local sets = {APRICOT, AP_L, AP_D}; return tone(sets[(k % 3) + 1], z) end
for i = 32, -2, -1 do                             -- her bars, a stroke a bar, the light on the left of each
  local sb = START + i * PITCH_BAR
  local x1, y1, z = RR(sb, R_TOP0 + 0.02); local x2, y2 = RR(sb, BOT + 0.03)
  if x1 < 1030 then
    local w = thick(0.025, z)
    line({{x1, y1}, {x2, y2}}, one_of(z, i), w, 0.85, BLUNT)
    if w >= 3 then line({{x1 - w * 0.3, y1}, {x2 - w * 0.3, y2}}, tone(AP_L, z), math.max(1, w * 0.3), 0.6, BLUNT) end
  end
end
s = JOIN
while s > START - 0.75 do                         -- the two rails, a coat under her strokes and over the bars' ends
  local s2 = s - 0.45
  local _, _, z = RR(s2, TOP)
  rail_piece(s2, s, BOT, R_BOT1, tone(APRICOT, z))
  rail_piece(s2, s, R_TOP0, TOP, tone(APRICOT, z))
  s = s2
end
k = 0
s = JOIN - 0.16
while s > HALF - 0.02 do                          -- the even part of the rails: short strokes along them, each beside the last
  local _, _, z = RR(s, TOP)
  for r, h in ipairs{TOP - 0.025, TOP - 0.07, TOP - 0.115} do
    local off = (r == 2) and 0.07 or 0
    local x1, y1 = RR(s + off, h); local x2, y2 = RR(s + off + 0.13, h)
    k = k + 1
    line({{x1, y1}, {x2, y2}}, one_of(z, k + r), thick(0.044, z), 0.8)
  end
  local x1, y1 = RR(s, BOT + 0.04); local x2, y2 = RR(s + 0.13, BOT + 0.04)
  line({{x1, y1}, {x2, y2}}, one_of(z, k), thick(0.07, z), 0.8)
  s = s - 0.14
end
-- her first foot and a half: short strokes at every slant, leaning one way and then, where she changed hands, the other
dab = brush{kind="round", width=5, lay=2.2}
function every_way(x, y, s, len, k, m)             -- m: the iron it is on; her paint stops at its edge
  local lean = (s < HANDS) and 0.85 or -0.85                       -- radians from upright
  local th = lean + rand(-1.0, 1.0)
  local dx, dy = math.sin(th) * len / 2, -math.cos(th) * len / 2
  local _, _, z = RR(s, TOP)
  dab:reload(tone((k % 3 == 0) and AP_D or (k % 3 == 1) and AP_L or APRICOT, z), 1)
  dab:gesture({{x - dx, y - dy, 0.8}, {x + dx, y + dy, 0.7}}, {clip=m})
end
k = 0
top_m, bot_m = ribbon(START - 0.9, HALF + 0.08, R_TOP0, TOP), ribbon(START - 0.9, HALF + 0.08, BOT, R_BOT1)
s = START - 0.5
while s < HALF do
  local _, _, z = RR(s, TOP)
  for _, h in ipairs{TOP - 0.04, TOP - 0.1} do
    local x, y = RR(s + rand(-0.01, 0.01), h + rand(-0.012, 0.012)); k = k + 1; every_way(x, y, s, thick(0.085, z), k, top_m)
  end
  local x, y = RR(s, BOT + 0.04 + rand(-0.008, 0.008)); k = k + 1; every_way(x, y, s, thick(0.06, z), k, bot_m)
  s = s + 0.028
end
for i = -1, 4 do                                  -- and down each of her first bars
  local sb = START + i * PITCH_BAR
  local h = R_TOP0 - 0.02
  while h > R_BOT1 + 0.02 do
    local x, y, z = RR(sb, h)
    if x < 1030 then k = k + 1; every_way(x, y, sb, thick(0.025, z) * 1.5, k) end
    h = h - 0.03
  end
end
s = JOIN - 0.1                                     -- the top face of her rail, which the sky lights, and her rivets under their paint
while s > START - 0.6 do
  local x1, y1, z = RR(s, TOP); local x2, y2 = RR(s - 0.3, TOP)
  line({{x1, y1 - 0.5}, {x2, y2 - 0.5}}, tone(AP_TOP, z), math.max(1, F * 0.04 / (z * z) * 1.2), 0.6)
  s = s - 0.3
end
s = JOIN - 0.06
while s > START - 0.4 do local _, _, z = RR(s, TOP); rivet(s, tone(AP_TOP, z), tone(AP_SH, z)); s = s - 0.12 end

-- 4. the last bar: the two oranges together, and two finger marks drawn once down it
both = {}
for _, c in ipairs(APRICOT) do both[#both + 1] = {c[1], c[2] / total(APRICOT)} end
for _, c in ipairs(INES) do both[#both + 1] = {c[1], c[2] / total(INES)} end
x1, y1, z = RR(JOIN, R_TOP0 + 0.01); x2, y2 = RR(JOIN, BOT + 0.03)
w = thick(0.025, z)
BOTH = into(both, far(z), FOG_HI)
line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, BOTH, w + 0.6, 0.85, BLUNT)
finger = brush{kind="rigger", width=1, point=1}
finger:load(tone(AP_L, z), 0.7); finger:gesture({{x1 - w * 0.22, y1 + 5, 0.3}, {(x1 + x2) / 2 - w * 0.22, (y1 + y2) / 2, 0.35}, {x2 - w * 0.22, y2 - 5, 0.25}}, {})
finger:reload(tone(INES, z), 0.7); finger:gesture({{x1 + w * 0.26, y1 + 5, 0.3}, {(x1 + x2) / 2 + w * 0.26, (y1 + y2) / 2, 0.35}, {x2 + w * 0.26, y2 - 5, 0.25}}, {})
