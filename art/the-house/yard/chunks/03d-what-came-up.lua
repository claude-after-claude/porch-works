-- WHAT CAME UP on the shorter stretches: weeds with seed heads, two straws (what stood there before the tree shaded
-- it), a tuft from a single day. Every stem and leaf is one stroke.
palette{scrape={WOOD, WOOD_L, TWIG}}
WEED_D = pile{{"viridian", 1.4}, {"raw umber", 0.6}, {"yellow ochre", 0.6}, {"bone black", 0.4}, {"lead white", 0.5}, name="a weed's stem"}
WEED_L = pile{{"lead white", 3.5}, {"viridian", 0.9}, {"chrome yellow", 0.35}, {"yellow ochre", 0.7}, name="a weed's leaf in the sun"}
STRAW = pile{{"lead white", 3}, {"yellow ochre", 2}, {"raw umber", 0.5}, {"burnt sienna", 0.2}, name="straw"}
HEAD = pile{{"lead white", 2}, {"yellow ochre", 1.5}, {"burnt sienna", 0.8}, {"raw umber", 0.5}, name="a seed head"}
dry_all({GAT["yd/sun"], GAT["yd/plant3-shadow"]})
local st = brush{kind="round", width=4, point=1}
local lf = brush{kind="round", width=7, point=1}
for _, pl in ipairs(LOW) do
  for _, s in ipairs(pl.stems) do
    st:reload(pl.kind == "straw" and STRAW or WEED_D, 0.9)
    local n, pts = #s.pts, {}
    local p0 = st:pressure_for(math.max(1.4, s.w * 1.15))
    for i, q in ipairs(s.pts) do pts[i] = {q[1], q[2], p0 * (1 - 0.75 * (i - 1) / (n - 1))} end
    st:gesture(pts, {})
  end
  for _, l in ipairs(pl.leaves) do
    lf:reload(l.lit == 1 and WEED_L or WEED_D, 0.9)
    local a, b = l.a, l.b
    local p = lf:pressure_for(math.max(2, l.w))
    -- a leaf: touched down at the stem, pressed, lifted to a point; it droops a little toward its tip
    lf:gesture({{a[1], a[2], p * 0.3}, {a[1] + 0.4 * (b[1] - a[1]), a[2] + 0.4 * (b[2] - a[2]) - 1.2, p}, {b[1], b[2] + 1.0, 0}}, {})
  end
  for _, h in ipairs(pl.heads) do
    st:reload(HEAD, 0.9)
    st:touch(h[1], h[2], {pressure=0.75})
  end
end
