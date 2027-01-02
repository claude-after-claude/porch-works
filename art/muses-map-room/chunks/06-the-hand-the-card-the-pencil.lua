-- "at the near edge of the table, a hand holds a half-written filing card, blue pencil hovering."
-- Whose hand, I said I would decide alone. It is the map-keeper's LEFT hand, holding the card down by its end. The
-- pencil hovers by itself an inch off the card, and throws its shadow on it: the hand that writes is the one hand
-- nobody ever sees in their own picture.
-- Everything here is in the dark the lamp leaves at the edges: lit only on what faces the lamp.
palette{scrape={SHADE, DRAW_F, DRAW_S, DRAW_IN, SLIP_A, SLIP_B}}
dry_all({TP(0, -0.85), TP(-0.05, -0.92), TP(0.03, -0.8)})
-- bones, as for my own hand: {x, y, z, radius}. The hand comes up from the bottom of the picture, palm up; the card
-- lies across the fingers, whose ends show beyond its far edge, facing the lamp; the thumb comes over its left end.
ARM = {{-0.30, -1.50, 0.80, 0.052}, {-0.02, -1.0, 0.795, 0.032}, {-0.008, -0.915, 0.79, 0.045}}
FINGERS = {
  {{-0.040, -0.87, 0.790, 0.0092}, {-0.046, -0.792, 0.802, 0.0086}},
  {{-0.018, -0.87, 0.790, 0.0096}, {-0.019, -0.780, 0.802, 0.0090}},
  {{0.005, -0.87, 0.790, 0.0092}, {0.006, -0.785, 0.802, 0.0086}},
  {{0.027, -0.87, 0.790, 0.0084}, {0.031, -0.799, 0.800, 0.0078}},
}
THUMB = {{-0.058, -0.955, 0.80, 0.021}, {-0.079, -0.905, 0.815, 0.0145}, {-0.067, -0.872, 0.83, 0.0122}, {-0.040, -0.850, 0.832, 0.0108}}
function pjoints(B) local t = {}
  for i, b in ipairs(B) do local q = proj(b[1], b[2], b[3]); local q2 = proj(b[1] + b[4], b[2], b[3]); t[i] = {q[1], q[2], q2[1] - q[1]} end
  return t end
ARMJ, THUMBJ = pjoints(ARM), pjoints(THUMB)
function cap(x, y, J)               -- deepest capsule of a chain at a point: depth inside, and how far up it the point sits (-1 near me .. 1 far)
  local best, up = -1e9, 0
  for i = 1, #J - 1 do
    local a, b = J[i], J[i + 1]
    local dx, dy = b[1] - a[1], b[2] - a[2]
    local t = clamp(((x - a[1]) * dx + (y - a[2]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
    local cx, cy, r = a[1] + t * dx, a[2] + t * dy, a[3] + t * (b[3] - a[3])
    local v = r - math.sqrt((x - cx) ^ 2 + (y - cy) ^ 2)
    if v > best then best, up = v, (cy - y) / r end
  end
  return best, up
end
function chainmask(J) return mask(function(x, y) if y < 820 or x > 760 then return 0 end; local v = cap(x, y, J); return clamp(v + 0.5, 0, 1) end) end
armm, thumbm = chainmask(ARMJ), chainmask(THUMBJ)
SKIN_L = pile{{"lead white", 3}, {"yellow ochre", 1.2}, {"burnt sienna", 0.9}, {"raw umber", 0.5}, name="skin, toward the lamp"}
SKIN_M = pile{{"lead white", 1}, {"burnt sienna", 1.2}, {"raw umber", 1.6}, {"yellow ochre", 0.4}, {"bone black", 0.3}, name="skin, turning"}
SKIN_D = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.7}, name="skin, away from the lamp"}
function shade_of(J, gain)
  local function up(x, y) local _, u = cap(x, y, J); return u end
  return {{SKIN_L, function(x, y) return (gain or 1) * clamp((1215 - y) / 170, 0.05, 1) * clamp((up(x, y) - 0.15) / 0.6, 0, 1) end},
          {SKIN_M, function(x, y) return clamp((1235 - y) / 190, 0.08, 1) * clamp(1 - math.abs(up(x, y) + 0.05) / 0.6, 0.05, 1) end},
          {SKIN_D, function(x, y) return clamp((-0.2 - up(x, y)) / 0.5, 0, 1) + 1.5 * clamp((y - 1100) / 130, 0, 1) end}}
end
function lay_skin(m, J, gain, w)
  for pass = 1, 2 do
    work(m, {hand="body", tool={kind="filbert", width=w or 9, lay=2.3}, pile=SKIN_M, piles=shade_of(J, gain), coverage=2.8, clip=true, angle=0.9, length={30, 80}, mix_jitter=0.02, fill=true})
    blend(m, {angle=0.9})
    if pass == 1 then dry_all({{J[2][1], J[2][2]}, {J[#J][1], J[#J][2]}}) end
  end
end
-- the ends of the fingers first (the card will lie on the rest of them), then the palm and the arm coming up out of
-- the dark: the farther down the arm, the less light
for _, fb in ipairs(FINGERS) do local J = pjoints(fb); lay_skin(chainmask(J), J, 1.15, 5) end
lay_skin(armm, ARMJ, 0.7, 12)
dry_all({{ARMJ[2][1], ARMJ[2][2]}, {ARMJ[3][1], ARMJ[3][2]}})
-- the card: 12.5 by 7.5 cm, lying on the fingers, its near edge a little up
CARD_C = {0.0, -0.85}
function CARD(u, v) local a = math.rad(7); local c, s = math.cos(a), math.sin(a)
  return proj(CARD_C[1] + u * c - v * s, CARD_C[2] + u * s + v * c, TZ + 0.03 - v * 0.12) end
CARDP = pile{{"lead white", 4.5}, {"yellow ochre", 0.9}, {"raw umber", 1.3}, {"bone black", 0.3}, name="the card"}
CARDP_F = pile{{"lead white", 6}, {"yellow ochre", 0.8}, {"raw umber", 0.8}, {"Naples yellow", 0.3}, name="the card, its far end"}
CARD_SH = pile{{"bone black", 2.2}, {"raw umber", 1.8}, {"lead white", 0.5}, name="shadow on the card"}
cardm = poly{CARD(-0.0625, -0.0375), CARD(0.0625, -0.0375), CARD(0.0625, 0.0375), CARD(-0.0625, 0.0375)}
-- its shadow on the map, toward me
work(poly{CARD(-0.06, -0.055), CARD(0.066, -0.055), CARD(0.066, 0.02), CARD(-0.06, 0.02)} * mapm - cardm, {hand="body", tool="filbert 6", pile=CARD_SH, coverage=1.4, clip=true, angle=0, fill=true})
local cy0 = CARD(0, 0.0375)[2]; local cy1 = CARD(0, -0.0375)[2]
for pass = 1, 2 do
  work(cardm, {hand="body", tool={kind="filbert", width=8, lay=2.3}, pile=CARDP, piles={{CARDP, function(x, y) return clamp((y - cy0) / (cy1 - cy0), 0.05, 1) end}, {CARDP_F, function(x, y) return clamp((cy1 - y) / (cy1 - cy0), 0, 1) end}},
               coverage=2.8, clip=true, angle=0.12, length={40, 110}, mix_jitter=0.02, fill=true})
  dry_all({CARD(0.02, 0), CARD(-0.03, 0.02), CARD(0.04, -0.02)})
end
-- the card is ruled: one dull red line near the top; and half-written, in blue pencil
RULE_R = pile{{"vermilion", 1}, {"burnt sienna", 1}, {"lead white", 1.5}, medium=0.3, name="the card's red rule"}
BLUE_W = pile{{"cobalt blue", 1.5}, {"Prussian blue", 0.4}, {"lead white", 1.4}, {"bone black", 0.3}, medium=0.2, name="blue pencil, written"}
local fine = brush{kind="rigger", width=1.5, point=1}
fine:reload(RULE_R, 0.4); fine:stroke({CARD(-0.058, 0.024), CARD(0, 0.024), CARD(0.058, 0.024)}, {pressure=0.24})
local sd = 13
local function rnd() sd = (sd * 1103515245 + 12345) % 2147483648; return sd / 2147483648 end
function cscript(u0, u1, v)
  local u = u0
  while u < u1 - 0.003 do
    local wl = math.min(0.008 + 0.014 * rnd(), u1 - u); local t, k = {}, 0
    for s = 0, wl, 0.0017 do k = k + 1; t[#t + 1] = CARD(u + s, v + 0.0026 * (0.5 + 0.5 * math.sin(k * 2.2 + rnd())) + ((rnd() < 0.12) and 0.003 or 0)) end
    if #t > 1 then fine:reload(BLUE_W, 0.5); fine:stroke(t, {pressure=0.34}) end
    u = u + wl + 0.004
  end
end
cscript(-0.02, 0.03, 0.028)                       -- the heading, above the rule
cscript(-0.03, 0.052, 0.013); cscript(-0.03, 0.05, 0.003); cscript(-0.03, 0.012, -0.007)    -- and it stops
-- the thumb, on top of the card, holding it
dry_all({CARD(-0.04, 0), CARD(-0.03, -0.02)})
local tsh = mask(function(x, y) if y < 820 or x > 760 then return 0 end; local v = cap(x - 1.5, y - 5, THUMBJ); return clamp(v + 0.5, 0, 1) end) * cardm - thumbm
work(tsh, {hand="body", tool="filbert 5", pile=CARD_SH, coverage=1.6, clip=true, angle=0, fill=true})
lay_skin(thumbm, THUMBJ, 1.0, 6)
dry_all({{THUMBJ[4][1], THUMBJ[4][2]}})
NAIL = pile{{"lead white", 4}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, name="thumbnail"}
local tj = THUMBJ[4]; local nb = brush{kind="round", width=tj[3] * 1.0, point=0.3, lay=2.3}
nb:reload(NAIL, 0.6); nb:stroke({{tj[1] - tj[3] * 0.35, tj[2] - tj[3] * 0.1}, {tj[1] + tj[3] * 0.3, tj[2] - tj[3] * 0.35}}, {pressure=0.4})
-- THE PENCIL, in the air over the unwritten part: its shadow on the card first, a finger's width toward me
function PEN(t) return {0.020 + 0.105 * t, -0.857 - 0.075 * t, TZ + 0.05 + 0.125 * t} end       -- t 0 at the point, 1 at the far end
function shadow_on_card(p) local k = (p[3] - (TZ + 0.03)) / (LAMP[3] - p[3]); return proj(p[1] + (p[1] - LAMP[1]) * k, p[2] + (p[2] - LAMP[2]) * k, TZ + 0.031) end
local sp = {}; for i = 0, 6 do sp[#sp + 1] = shadow_on_card(PEN(i / 6 * 0.4)) end
local shb = brush{kind="round", width=4, point=0.4, lay=2.2}
shb:reload(CARD_SH, 0.8); shb:stroke(sp, {pressure={0.3, 0.55}, clip=cardm})
BLUE_L = pile{{"cobalt blue", 2}, {"lead white", 1.6}, {"Prussian blue", 0.3}, name="the pencil, lit"}
BLUE_D = pile{{"Prussian blue", 1}, {"bone black", 1.5}, {"cobalt blue", 0.5}, name="the pencil, its near side"}
WOODP = pile{{"lead white", 3}, {"yellow ochre", 1.5}, {"burnt sienna", 0.5}, name="the pencil's cut wood"}
local function pp(t) local p = PEN(t); return proj(p[1], p[2], p[3]) end
local function pw(t) local p = PEN(t); local a, b = proj(p[1], p[2], p[3]), proj(p[1] + 0.0075, p[2], p[3]); return b[1] - a[1] end
local body = {}; local bw = {}
for i = 0, 6 do local t = 0.12 + 0.88 * i / 6; body[#body + 1] = pp(t); bw[#bw + 1] = pw(t) end
pencilm = ribbon(body, bw)
work(pencilm, {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=BLUE_D, coverage=3, clip=true, angle=math.atan(body[7][2] - body[1][2], body[7][1] - body[1][1]), fill=true})
work(ribbon({pp(0.035), pp(0.12)}, {pw(0.035) * 0.35, pw(0.12)}), {hand="detail", pile=WOODP, coverage=2.4, clip=true, fill=true})
local gp = brush{kind="round", width=2.2, point=0.9, lay=2.2}
gp:reload(BLUE_D, 0.8); gp:stroke({pp(0.04), pp(0.0)}, {pressure={0.5, 0.15}})
dry_all({body[4]})
-- the light along the pencil's far upper edge
local ang = math.atan(body[7][2] - body[1][2], body[7][1] - body[1][1]); local ox, oy = math.sin(ang) * 0.3, -math.cos(ang) * 0.3
local hl = brush{kind="round", width=2.6, point=0.5, lay=2.4}
hl:reload(BLUE_L, 0.8); hl:stroke({{body[1][1] + ox * bw[1], body[1][2] + oy * bw[1]}, {body[4][1] + ox * bw[4], body[4][2] + oy * bw[4]}, {body[7][1] + ox * bw[7], body[7][2] + oy * bw[7]}}, {pressure=0.4})
