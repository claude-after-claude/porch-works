-- WHAT IS DRAWN ON THE MAP: "a hand-drawn paper map of a small harbour town, with tiny ink names and thin red string
-- running between pins." The harbour is under the lamp, where it can be read; the rest of the town goes out into
-- the dark with the paper. Ink lines do not need light to be dark, so they are lost at the edges on their own.
palette{scrape={MAPP[5], MAPP[6], MAPP[7], MAPP[8], MAPP[9], MAPP[10], MAPP[11], MAPP[12], WOOD_L, WORN, BURN}}
dry_all({TP(0, 0), TP(0.5, 0.3), TP(-0.6, -0.2), TP(0, -0.8), TP(0.7, -0.5), TP(-0.3, 0.7), TP(0.2, 0.1)})
MINK = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.4}, medium=0.2, name="map ink"}
SEA = pile{{"cobalt blue", 0.4}, {"bone black", 0.2}, {"raw umber", 0.35}, medium=0.93, name="the sea, a wash"}
local pen = brush{kind="rigger", width=1.6, point=1}
function mline(pts, press, h)
  local buf = {}
  for i, p in ipairs(pts) do
    buf[#buf + 1] = TP(p[1], p[2], h or 0.001)
    if #buf == 5 or i == #pts then pen:reload(MINK, 0.5); pen:stroke(buf, {pressure=press or 0.36, clip=mapm}); buf = {buf[#buf]} end
  end
end
-- the coast: comes in from the far left, makes the harbour's bay in the middle, runs out to the right and toward me
COAST = {{-0.86, 0.36}, {-0.7, 0.42}, {-0.55, 0.38}, {-0.44, 0.44}, {-0.3, 0.40}, {-0.2, 0.30}, {-0.16, 0.18}, {-0.06, 0.12}, {0.06, 0.13}, {0.14, 0.2},
         {0.18, 0.32}, {0.28, 0.38}, {0.4, 0.33}, {0.46, 0.2}, {0.5, 0.06}, {0.6, -0.04}, {0.74, -0.1}, {0.88, -0.22}}
-- the sea beyond it: a thin cool wash, which the lamp turns nearly to nothing in the middle
local seap = {}
for _, p in ipairs(COAST) do seap[#seap + 1] = TP(p[1], p[2]) end
for a = -13, 78, 7 do seap[#seap + 1] = TP(RMAP * math.cos(math.rad(a)), RMAP * math.sin(math.rad(a))) end
for a = 85, 158, 7 do seap[#seap + 1] = TP(RMAP * math.cos(math.rad(a)), RMAP * math.sin(math.rad(a))) end
seam = poly(seap) * mapm
work(seam, {hand="glaze", pile=SEA, coverage=0.4})
dry_all({TP(0.2, 0.6), TP(-0.4, 0.7)})
mline(COAST, 0.42)
-- two piers closing the harbour, and the quay along the bay
mline({{-0.2, 0.30}, {-0.1, 0.36}, {-0.02, 0.36}}, 0.4); mline({{0.18, 0.32}, {0.1, 0.4}, {0.05, 0.41}}, 0.4)
mline({{-0.14, 0.15}, {-0.05, 0.085}, {0.07, 0.095}, {0.16, 0.17}}, 0.3)
-- little boats: a tick each
for _, b in ipairs{{-0.08, 0.25}, {0.02, 0.21}, {0.08, 0.29}, {-0.02, 0.31}, {0.3, 0.55}, {-0.35, 0.62}} do mline({{b[1] - 0.012, b[2]}, {b[1], b[2] + 0.006}, {b[1] + 0.012, b[2]}}, 0.3) end
-- waves, far out
for _, w in ipairs{{0.3, 0.62}, {0.5, 0.5}, {-0.1, 0.62}, {-0.5, 0.62}, {0.62, 0.3}, {0.1, 0.75}} do mline({{w[1] - 0.03, w[2]}, {w[1] - 0.015, w[2] + 0.008}, {w[1], w[2]}, {w[1] + 0.015, w[2] + 0.008}, {w[1] + 0.03, w[2]}}, 0.22) end
-- the streets: a main street back from the quay, lanes off it, the road out toward me, the road along the coast
STREETS = {
  {{-0.6, 0.26}, {-0.4, 0.22}, {-0.2, 0.08}, {0.0, 0.0}, {0.2, 0.02}, {0.38, 0.1}},
  {{-0.2, 0.08}, {-0.26, -0.1}, {-0.3, -0.3}, {-0.36, -0.52}, {-0.4, -0.78}},
  {{0.0, 0.0}, {0.02, -0.18}, {0.0, -0.4}, {0.05, -0.62}, {0.04, -0.86}},
  {{0.2, 0.02}, {0.28, -0.14}, {0.42, -0.3}, {0.6, -0.42}, {0.8, -0.44}},
  {{-0.26, -0.1}, {-0.1, -0.14}, {0.02, -0.18}, {0.16, -0.16}, {0.28, -0.14}},
  {{-0.3, -0.3}, {-0.14, -0.34}, {0.0, -0.4}, {0.2, -0.38}, {0.42, -0.3}},
  {{-0.4, 0.22}, {-0.46, 0.04}, {-0.56, -0.12}, {-0.72, -0.2}},
  {{-0.46, 0.04}, {-0.26, -0.1}}, {{-0.1, 0.05}, {-0.1, -0.14}}, {{0.12, 0.01}, {0.16, -0.16}}, {{-0.14, -0.34}, {-0.16, -0.5}, {-0.36, -0.52}}, {{0.2, -0.38}, {0.22, -0.56}, {0.05, -0.62}},
}
for _, s in ipairs(STREETS) do mline(s, 0.3) end
-- houses: small squares along the streets near the harbour
local sd = 97
local function rnd() sd = (sd * 1103515245 + 12345) % 2147483648; return sd / 2147483648 end
for _, s in ipairs(STREETS) do
  for i = 1, #s - 1 do
    local n = math.floor(3 + 3 * rnd())
    for k = 1, n do
      local f = (k - 0.5) / n; local x, y = s[i][1] + (s[i + 1][1] - s[i][1]) * f, s[i][2] + (s[i + 1][2] - s[i][2]) * f
      local side = (rnd() < 0.5) and 1 or -1; local dx, dy = s[i + 1][1] - s[i][1], s[i + 1][2] - s[i][2]; local ln = math.sqrt(dx * dx + dy * dy)
      local ox, oy = -dy / ln * 0.022 * side, dx / ln * 0.022 * side
      local w = 0.009 + 0.006 * rnd()
      if in_sheet(x + ox, y + oy) and rnd() < 0.75 then mline({{x + ox - w, y + oy - w}, {x + ox + w, y + oy - w}, {x + ox + w, y + oy + w}, {x + ox - w, y + oy + w}, {x + ox - w, y + oy - w}}, 0.24) end
    end
  end
end
-- the tiny names: a word of script beside a place
function name(x, y, len, tilt)
  local t, k = {}, 0
  for s = 0, len, 0.004 do k = k + 1; t[#t + 1] = {x + s, y + (tilt or 0) * s + 0.004 * math.sin(k * 2.3 + rnd()) + ((rnd() < 0.15) and 0.006 or 0)} end
  mline(t, 0.26)
end
for _, n in ipairs{{-0.05, 0.225, 0.07, 0}, {0.2, 0.44, 0.06, -0.3}, {-0.33, 0.47, 0.07, 0.2}, {-0.44, 0.13, 0.06, 0.4}, {0.05, -0.09, 0.07, 0}, {-0.2, -0.22, 0.06, 0}, {0.3, -0.24, 0.07, -0.5},
                   {0.5, 0.42, 0.09, 0}, {-0.62, 0.52, 0.08, 0}, {0.08, -0.5, 0.06, 0}, {-0.5, -0.3, 0.07, 0.2}, {0.55, -0.56, 0.06, 0}, {-0.14, 0.46, 0.05, 0}} do name(n[1], n[2], n[3], n[4]) end
-- a compass, off in the sea to the right
local cx, cy = 0.50, 0.50
for a = 0, 315, 45 do local r = (a % 90 == 0) and 0.06 or 0.035; mline({{cx, cy}, {cx + r * math.sin(math.rad(a)), cy + r * math.cos(math.rad(a))}}, 0.26) end
-- the sheet is pinned at three corners; the fourth, near me on the right, has let go and curls up out of the light.
-- Where it lay there is wood again; the lifted corner tilts its face toward the bulb, so it is a sliver lighter than
-- the dim paper round it, with a line of dark under it.
local k0, k1, k2 = SH(SHW, -SHH), SH(SHW - 0.15, -SHH), SH(SHW, -SHH + 0.13)
local f1, f2 = SH(SHW - 0.125, -SHH + 0.03, 0.045), SH(SHW - 0.03, -SHH + 0.115, 0.045)
CURL_L = pile{{"lead white", 3}, {"yellow ochre", 0.9}, {"raw umber", 1.6}, {"bone black", 0.5}, name="the lifted corner"}
work(poly{k0, k1, k2}, {hand="body", tool={kind="filbert", width=5, lay=2.3}, pile=RIM_D, coverage=2.8, clip=true, angle=0, fill=true})
dry_all({{(k0[1] + k1[1] + k2[1]) / 3, (k0[2] + k1[2] + k2[2]) / 3}})
local es2 = brush{kind="round", width=3.4, point=0.4, lay=2}
es2:reload(EDGE_SH, 0.8); es2:stroke({{k1[1] + 2, k1[2] + 2}, {(k1[1] + k2[1]) / 2 + 3, (k1[2] + k2[2]) / 2 + 3}, {k2[1] + 2, k2[2] + 2}}, {pressure=0.5})
for pass = 1, 2 do
  work(poly{k1, k2, f2, f1}, {hand="body", tool={kind="filbert", width=5, lay=2.3}, pile=CURL_L, coverage=2.8, clip=true, angle=0.6, fill=true})
  dry_all({{(k1[1] + f2[1]) / 2, (k1[2] + f2[2]) / 2}})
end
-- the three pins that hold it: at the other corners
for _, c in ipairs{SH(-SHW + 0.025, -SHH + 0.025, 0.01), SH(-SHW + 0.025, SHH - 0.025, 0.01), SH(SHW - 0.025, SHH - 0.025, 0.01)} do
  pen:reload(MINK, 0.8); pen:stroke({{c[1] - 1.5, c[2]}, {c[1] + 1.5, c[2] + 0.5}}, {pressure=0.7})
end
