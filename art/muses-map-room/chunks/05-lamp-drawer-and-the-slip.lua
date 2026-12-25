-- THE LAMP: seen from above it is its shade, the darkest thing in the room, found against the part of the wall the
-- map lights. THE OPEN DRAWER on the right, and THE SLIP IN THE AIR between it and the table, "as if just arrived".
palette{scrape={RED_L, RED_M, RED_D, PIN_D, PIN_L, MINK, SEA}}
SHADE = pile{{"bone black", 3}, {"raw umber", 0.8}, name="the shade"}
SHADE_E = pile{{"lead white", 2}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.6}, name="the shade's lip"}
local RS, HS = 0.25, 0.25
local base = {}
for i = 0, 47 do local a = i / 48 * 2 * math.pi; base[#base + 1] = proj(LAMP[1] + RS * math.sin(a), LAMP[2] + RS * math.cos(a), LAMP[3]) end
local bl, br = proj(LAMP[1] - RS, LAMP[2], LAMP[3]), proj(LAMP[1] + RS, LAMP[2], LAMP[3])
local al, ar = proj(LAMP[1] - 0.035, LAMP[2], LAMP[3] + HS), proj(LAMP[1] + 0.035, LAMP[2], LAMP[3] + HS)
shadem = poly(base) + poly{bl, al, ar, br}
for pass = 1, 2 do
  work(shadem, {hand="body", tool={kind="filbert", width=12, lay=2.3}, pile=SHADE, coverage=2.8, clip=true, angle=math.pi / 2, length={60, 160}, fill=true})
  dry_all({{(bl[1] + br[1]) / 2, bl[2] - 20}})
end
local cord = brush{kind="round", width=3.4, point=0.2, lay=2}
local c0, c1 = proj(LAMP[1], LAMP[2], LAMP[3] + HS), proj(LAMP[1], LAMP[2], 3.6)
cord:reload(SHADE, 0.9); cord:stroke({c0, {(c0[1] + c1[1]) / 2, math.max(-5, (c0[2] + c1[2]) / 2)}, {c1[1], -8}}, {pressure=0.5})
-- the lip of the shade toward me takes a little of what comes back up off the map
local lip = {}
for i = 14, 34 do lip[#lip + 1] = {base[i + 1][1], base[i + 1][2] - 1.2} end
local lb = brush{kind="round", width=2.4, point=0.5, lay=2.4}
for i = 1, #lip - 3, 3 do lb:reload(SHADE_E, 0.6); lb:stroke({lip[i], lip[i + 1], lip[i + 2], lip[i + 3]}, {pressure=0.3}) end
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
