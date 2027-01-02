-- Everything that is far or overhead, each thing mixed toward the fog by how much fog lies in front of it: the two
-- cables, seventy centimetres thick, coming into the picture at the top already ten metres off and running on, thinner
-- and paler, over the place the deck goes to; their hangers, in pairs, every eight metres; and the left-hand railing, whose inner face is turned away
-- from the light. First the seams of the nearest boards.
days = 0
while (drying(300, 600) ~= "dry" or drying(500, 450) ~= "dry" or drying(350, 380) ~= "dry") and days < 300 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
BR = {}
function line(pts, p, width, press, ramps)            -- a line of a given width in canvas units through canvas points (ramps: how it is set down and lifted)
  local w = math.max(1, math.floor(width + 0.5))      -- A brush runs dry: a hanger drawn in one stroke came out a pale scumble.
  if not BR[w] then BR[w] = (w <= 4) and brush{kind="rigger", width=w, point=1} or brush{kind="round", width=w, lay=2} end
  local b, pr = BR[w], press or 0.8                   -- So the line goes on in pieces of fifty units, each with a fresh load, each begun inside the last.
  local piece, len = {{pts[1][1], pts[1][2], pr}}, 0
  for i = 2, #pts do
    local x0, y0, x1, y1 = pts[i - 1][1], pts[i - 1][2], pts[i][1], pts[i][2]
    local d = math.sqrt((x1 - x0) ^ 2 + (y1 - y0) ^ 2); local n = math.max(1, math.ceil(d / 25))
    for j = 1, n do
      local x, y = x0 + (x1 - x0) * j / n, y0 + (y1 - y0) * j / n
      piece[#piece + 1] = {x, y, pr}; len = len + d / n
      if len >= 50 then b:reload(p, 1); b:gesture(piece, {ramps=ramps}); piece = {piece[#piece - 1], {x, y, pr}}; len = 0 end
    end
  end
  if #piece > 1 and (len > 0 or #piece > 2) then b:reload(p, 1); b:gesture(piece, {ramps=ramps}) end
end
function thick(metres, z) return F * metres / z end
FOG_HI = {{"lead white", 6}, {"yellow ochre", 0.36}, {"orange chrome", 0.26}, {"raw umber", 0.14}, {"cobalt blue", 0.05}}   -- the fog as it is behind far things
function far(z) return clamp((z - 5) / 31, 0, 1) ^ 0.8 end           -- railings; slower than before, so they are not gone while the hangers behind them still show
TONES = {}
FOG_SKY = {{"lead white", 5}, {"raw umber", 0.42}, {"cobalt blue", 0.22}, {"yellow ochre", 0.36}, {"orange chrome", 0.14}}  -- and behind things overhead
function tone(base, z, fog)                           -- a colour as it is z metres off
  local a = math.floor(far(z) * 20 + 0.5) / 20
  fog = fog or FOG_HI
  TONES[base] = TONES[base] or {}; TONES[base][fog] = TONES[base][fog] or {}
  if not TONES[base][fog][a] then TONES[base][fog][a] = into(base, a, fog) end
  return TONES[base][fog][a]
end
-- A far thing has to go into the fog that is behind it, and that fog is a different colour in every part of the
-- picture. I laid it by rule, so the rule can say what is there: the same five heaps in the same shares as in the first chunk.
FOG_PARTS = {
  {{{"lead white", 5}, {"raw umber", 0.8}, {"cobalt blue", 0.6}, {"bone black", 0.14}}, function(x, y) return 0.75 * (1 - 0.7 * halo(x, y)) end},
  {{{"lead white", 6}, {"yellow ochre", 0.3}, {"orange chrome", 0.55}, {"orange vermilion", 0.14}}, function(x, y) return 2.6 * glow(x, y) end},
  {{{"lead white", 6}, {"orange chrome", 0.9}, {"yellow ochre", 0.3}, {"orange vermilion", 0.3}}, function(x, y) return 7 * core(x, y) + 1.2 * glow(x, y) end},
  {{{"lead white", 5}, {"yellow ochre", 0.5}, {"orange chrome", 0.32}, {"raw umber", 0.3}, {"cobalt blue", 0.14}}, function(x, y) return 1.0 * halo(x, y) * (1 - 0.7 * glow(x, y)) + 0.12 * clamp(1 - x / 600, 0, 1) end},
  {{{"lead white", 3.2}, {"raw umber", 1.0}, {"cobalt blue", 0.8}, {"bone black", 0.3}}, function(x, y) return (1 - halo(x, y)) * (0.4 + 0.55 * clamp((x - 550) / 450, 0, 1) + 0.4 * clamp((y - 520) / 230, 0, 1)) end}}
function fog_at(x, y)
  local sum, out = {}, {}
  for _, part in ipairs(FOG_PARTS) do
    local w = part[2](x, y)
    for _, c in ipairs(part[1]) do sum[c[1]] = (sum[c[1]] or 0) + w * c[2] / total(part[1]) end
  end
  for tube, parts in pairs(sum) do if parts > 0.0005 then out[#out + 1] = {tube, parts} end end
  table.sort(out, function(p, q) return p[1] < q[1] end)
  return out
end
function tone_at(base, z, x, y) return into(base, math.floor(far(z) * 20 + 0.5) / 20, fog_at(x, y)) end
SEAM = {{"bone black", 3}, {"raw umber", 0.6}}
s = math.ceil(1.9 / BOARD) * BOARD
while s < 9.5 do
  local xr, yr, z = RR(s, 0, 0.25); local xl, yl = LL(s, 0, 0.25)
  local t = (xl < -30) and (xr + 30) / (xr - xl) or 1
  line({{xr, yr}, {xr + (xl - xr) * t, yr + (yl - yr) * t}}, tone(SEAM, z + 3), 1, (s < 5) and 0.5 or 0.35)
  s = s + BOARD
end
for _, X in ipairs{-2.75, 0, 2.75} do                 -- three joints running along the bridge, which carry its bend
  local pts = {}
  for q = 1.9, 20, 0.5 do local x, y = proj(q, -K * q * q + X, 0); if x > -40 and y < 800 then pts[#pts + 1] = {x, y} end end
  if #pts > 1 then line(pts, tone(SEAM, 9), 1, 0.5) end
end

IRON = {{"bone black", 1.3}, {"raw umber", 1}, {"cobalt blue", 0.6}, {"lead white", 0.7}}
LIT  = {{"lead white", 3}, {"yellow ochre", 0.8}, {"orange chrome", 0.7}, {"raw umber", 0.9}}        -- iron where the low light from the left catches it
function cable_h(s) return 7 + 0.0012 * s * s end
function far_h(z) return clamp((z - 6) / 36, 0, 1) ^ 0.8 end          -- hangers
function far_c(z) return clamp((z - 6) / 46, 0, 1) ^ 0.8 end          -- the cables are the biggest things here, and the last the fog takes
function CB(side, s, dX, dh) return proj(s, -K * s * s + side * 6.1 + (dX or 0), cable_h(s) + (dh or 0)) end
for _, side in ipairs{1, -1} do
  for _, hs in ipairs{40.5, 40.95, 32.5, 32.95, 24.5, 24.95, 16.5, 16.95, 8.5, 8.95} do   -- hangers first (the cable passes in front of their tops), far pair first
    local x1, y1, z = CB(side, hs, 0, -cable_h(hs) - 0.25); local x2, y2 = CB(side, hs)
    local a = far_h(z)
    if a < 0.97 and x1 > -30 then
      local w = thick(0.09, z)
      local fog = fog_at(x1, (y1 + math.max(0, y2)) / 2)
      line({{x2, y2}, {x1, y1}}, into(IRON, math.min(1, a + 0.08), fog), w, 0.85)       -- top to foot
      if w >= 2.5 then line({{x2 - w * 0.42, y2}, {x1 - w * 0.42, y1}}, into(LIT, math.min(1, a + 0.15), fog), 1, 0.5) end
    end
  end
  local s = 54
  while s > 8.5 do                                    -- far to near, so the nearer piece lies over the further
    local step = (s > 30) and 1.5 or 0.75
    local up, dn, lt, n = {}, {}, {}, 3
    local _, _, zm = CB(side, s - step / 2)
    for i = 0, n do
      local q = s - (step + 0.15) * i / n
      local x, y, z = CB(side, q); local x2, y2 = CB(side, q - 0.3)
      local nx, ny = -(y2 - y), (x2 - x); local l = math.sqrt(nx * nx + ny * ny); nx, ny = nx / l, ny / l
      if nx > 0 then nx, ny = -nx, -ny end            -- n points to the picture's left
      local w = thick(0.7, z) / 2
      up[#up + 1] = {x + nx * w, y + ny * w}; dn[#dn + 1] = {x - nx * w, y - ny * w}; lt[#lt + 1] = {x + nx * w * 0.5, y + ny * w * 0.5}
    end
    local a = far_c(zm)
    if a < 0.995 then
      local xa, ya = CB(side, s); local xb, yb = CB(side, s - step)
      local ang, fog = math.atan(yb - ya, xb - xa), fog_at((xa + xb) / 2, (ya + yb) / 2)
      local whole = {}
      for i = 1, #up do whole[#whole + 1] = up[i] end
      for i = #dn, 1, -1 do whole[#whole + 1] = dn[i] end
      work(poly(whole, true), {hand="body", tool={kind="filbert", width=math.max(3, math.floor(thick(0.7, zm) / 3))}, angle=ang, angle_jitter=0.05,
           coverage=3, fill=true, clip=true, length={20, 70}, edge=(a > 0.8) and "lost" or (a > 0.5) and "soft" or "firm", pile=into(IRON, a, fog)})
      if side == 1 and a < 0.6 then                   -- the right-hand cable shows me its left side, where the light is; the left-hand one doesn't
        local part = {}
        for i = 1, #up do part[#part + 1] = up[i] end
        for i = #lt, 1, -1 do part[#part + 1] = lt[i] end
        work(poly(part, true), {hand="body", tool={kind="filbert", width=math.max(3, math.floor(thick(0.7, zm) / 6))}, angle=ang, angle_jitter=0.05,
             coverage=2.5, fill=true, clip=true, length={20, 70}, edge="soft", pile=into(LIT, math.min(1, a + 0.1), fog)})
      end
    end
    s = s - step
  end
end

-- the left-hand railing, Ines's orange in shade, from where it comes into the picture to where the fog has it
INES    = {{"red lead", 1.6}, {"burnt sienna", 0.9}, {"Indian red", 0.5}, {"orange vermilion", 0.5}, {"bone black", 0.05}}
INES_SH = {{"red lead", 1.1}, {"burnt sienna", 1.1}, {"Indian red", 0.7}, {"raw umber", 0.5}, {"bone black", 0.12}}
INES_LT = {{"red lead", 1.6}, {"orange vermilion", 0.9}, {"burnt sienna", 0.5}, {"orange chrome", 0.35}}                 -- a top face, which the sky lights
APRICOT = {{"lead white", 2.0}, {"orange chrome", 1.3}, {"deep cadmium", 0.7}, {"vermilion", 0.08}}
PITCH_BAR = 11 * 0.3048 / 33
i = math.floor(34 / PITCH_BAR)
while i * PITCH_BAR > 11.5 do
  local sb = i * PITCH_BAR
  local x1, y1, z = LL(sb, TOP - 0.14); local x2, y2 = LL(sb, BOT + 0.08)
  local xn = LL(sb + PITCH_BAR, TOP)
  local gap = math.abs(xn - x1)
  local every = (gap > 2.2) and 1 or (gap > 1.1) and 2 or 4
  if i % every == 0 and x1 > -20 and far(z) < 0.95 then line({{x1, y1}, {x2, y2}}, tone(INES_SH, z), 1, (every == 1) and 0.7 or 0.5) end
  i = i - 1
end
s = 38
while s > 11.5 do
  local s2 = s - 1.2
  local x1, y1, z = LL(s + 0.1, TOP - 0.07); local x2, y2 = LL(s2 - 0.1, TOP - 0.07)
  if far(z) < 0.97 and x2 > -60 then
    local here = tone_at(INES_SH, z, (x1 + x2) / 2, y1 + 20)
    line({{x1, y1}, {x2, y2}}, here, thick(0.14, z), 0.85)
    local xa, ya = LL(s + 0.1, BOT + 0.04); local xb, yb = LL(s2 - 0.1, BOT + 0.04)
    line({{xa, ya}, {xb, yb}}, here, thick(0.08, z), 0.8)
  end
  s = s2
end
