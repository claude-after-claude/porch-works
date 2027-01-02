-- THE BULB: bare, on a cord, 42 cm above the sheet. "painful to look at from above, so what you made black is really
-- white glare." A cord and a socket, a wide soft glare over whatever is behind it, and a core of plain white.
-- THE OPEN DRAWER on the right, and THE SLIP IN THE AIR, the one thing in the room that floats.
palette{scrape={RED_L, RED_M, RED_D, PIN_D, PIN_L, MINK}}
GLARE = pile{{"lead white", 10}, {"Naples yellow", 0.2}, name="the bulb"}
SHADE = pile{{"bone black", 3}, {"raw umber", 0.8}, name="cord and socket"}
SHADE_E = pile{{"lead white", 2}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.6}, name="brass"}
local b = proj(LAMP[1], LAMP[2], LAMP[3])
local c1 = proj(LAMP[1], LAMP[2], 3.6)
local cord = brush{kind="round", width=3.0, point=0.2, lay=2}
cord:reload(SHADE, 0.9); cord:stroke({{c1[1], -8}, {(c1[1] + b[1]) / 2, (b[2] - 26) / 2}, {b[1], b[2] - 26}}, {pressure=0.5})
work(ellipse(b[1], b[2] - 21, 6.5, 9), {hand="body", tool={kind="filbert", width=4, lay=2.3}, pile=SHADE, coverage=2.8, clip=true, fill=true})
dry_all({{b[1], b[2] - 21}, {b[1], b[2] - 60}})
-- the glare is already in the wall round it. Here only its heart: a small warm ring laid wet and blended out, and
-- then the bulb, plain white
G3 = pile{{"lead white", 8}, {"Naples yellow", 1.0}, {"yellow ochre", 0.3}, name="glare, inner"}
work(ellipse(b[1], b[2], 34, 31), {hand="body", tool={kind="filbert", width=8, lay=2.3}, pile=G3, coverage=2.6, clip=true, angle=0, angle_jitter=1.5, length={12, 30}, fill=true})
blend(ellipse(b[1], b[2], 62, 54), {angle=0}); blend(ellipse(b[1], b[2], 62, 54), {angle=math.pi / 2})
dry_all({{b[1] + 14, b[2]}, {b[1], b[2]}, {b[1], b[2] + 30}})
bulbm = ellipse(b[1], b[2] + 1, 15, 18)
for pass = 1, 3 do
  work(bulbm, {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=GLARE, coverage=3, clip=true, fill=true})
  dry_all({{b[1], b[2]}})
end
-- the drawer: pulled 30 cm out of its hole
local A0, A1, Z0, Z1, OUT = 27.7, 35.4, 1.07, 1.28, 0.32
DRAW_F = pile{{"raw umber", 2}, {"burnt sienna", 0.9}, {"yellow ochre", 0.4}, {"lead white", 0.45}, {"bone black", 0.8}, name="drawer front"}
DRAW_S = pile{{"bone black", 1.6}, {"raw umber", 2}, {"burnt sienna", 0.5}, {"lead white", 0.25}, name="drawer side"}
DRAW_IN = pile{{"bone black", 3}, {"raw umber", 1}, name="in the drawer"}
SLIP_A = pile{{"lead white", 6}, {"Naples yellow", 0.6}, {"yellow ochre", 0.5}, {"raw umber", 0.5}, name="the slip in the air"}
SLIP_B = pile{{"lead white", 3}, {"yellow ochre", 0.8}, {"raw umber", 1.2}, {"bone black", 0.3}, name="its turned side"}
local function dq(pts, p, ang) work(poly(pts), {hand="body", tool={kind="filbert", width=6, lay=2.3}, pile=p, coverage=2.8, clip=true, angle=ang or 0, fill=true}) end
dq({WP(A0, Z0, 0), WP(A0, Z0, OUT), WP(A0, Z1, OUT), WP(A0, Z1, 0)}, DRAW_S, 0)
dq({WP(A0, Z1, OUT), WP(A1, Z1, OUT), WP(A1, Z1, 0), WP(A0, Z1, 0)}, DRAW_IN, 0)
dq({WP(A0, Z0, OUT), WP(A1, Z0, OUT), WP(A1, Z1, OUT), WP(A0, Z1, OUT)}, DRAW_F, 0)
dry_all({WP((A0 + A1) / 2, (Z0 + Z1) / 2, OUT), WP((A0 + A1) / 2, Z1, OUT / 2)})
local dab = brush{kind="filbert", width=3.4, lay=2.3}
for i = 0, 3 do local o = 0.05 + 0.06 * i; dab:reload(SLIP_B, 0.8); dab:stroke({WP(A0 + 1.3, Z1 + 0.004, o), WP(A1 - 1.6 - 0.5 * (i % 2), Z1 + 0.004, o + 0.01)}, {pressure=0.4}) end
local kn = brush{kind="round", width=3.6, point=0.3, lay=2.4}
kn:reload(SHADE_E, 0.7); local kq = WP((A0 + A1) / 2, (Z0 + Z1) / 2, OUT); kn:stroke({{kq[1] - 0.6, kq[2]}, {kq[1] + 0.6, kq[2]}}, {pressure=0.5})
-- the slip: a folded paper turning in the air above the table's far right, at the edge of the lamp's cone
local sx, sy, sz = 0.47, 0.70, 0.99
local s1, s2, s3, s4 = proj(sx - 0.045, sy, sz + 0.012), proj(sx, sy + 0.02, sz + 0.03), proj(sx + 0.006, sy - 0.01, sz - 0.022), proj(sx - 0.04, sy - 0.03, sz - 0.03)
local s5, s6 = proj(sx + 0.05, sy + 0.01, sz + 0.004), proj(sx + 0.048, sy - 0.02, sz - 0.04)
dq({s1, s2, s3, s4}, SLIP_A, 0); dq({s2, s5, s6, s3}, SLIP_B, 0)
