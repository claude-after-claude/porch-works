-- "The only other object is a wooden chair with one leg repaired in bright new wood, conspicuously lighter than the
-- other three." Against the far wall under the window, turned a little toward the hooks. Old dark wood against a
-- dark wall, so most of it is lost: it is found by the light on its seat and along the tops of its rails, and by its
-- feet on the pale floor. Drawn with the brush, member by member: the old wood bows and wanders; the new leg is
-- straight and square, because it is new.
dry_all({{250, 900}, {150, 700}, {120, 1100}, {280, 1000}})
palette{scrape={FRAME, CURTAIN, RAIL, BRASS_M}}
OAK   = pile{{"bone black", 3}, {"raw umber", 1.8}, {"burnt sienna", 0.4}, {"lead white", 0.1}}       -- nearly the wall's value, warmer
OAK_M = pile{{"raw umber", 1.8}, {"burnt sienna", 0.5}, {"bone black", 1.8}, {"lead white", 0.5}}     -- 63,54,50
OAK_L = pile{{"raw umber", 1.8}, {"burnt sienna", 0.5}, {"bone black", 1.1}, {"lead white", 1.3}}     -- where the window lies on it: about 90,78,70
NEW_L = pile{{"lead white", 6}, {"yellow ochre", 1.3}, {"raw umber", 0.25}, {"Naples yellow", 0.6}}   -- 229,190,123
NEW_M = pile{{"lead white", 3}, {"yellow ochre", 1.8}, {"raw umber", 0.6}, {"Naples yellow", 0.3}}    -- 216,172,107
NEW_D = pile{{"yellow ochre", 1.6}, {"lead white", 0.8}, {"raw umber", 1.6}, {"bone black", 0.15}}    -- about 165,128,80
local AT = {{150, 740}, {200, 900}, {70, 1000}, {280, 1000}, {140, 1100}}
-- its dark shape, a hair inside its edges, twice so nothing pale comes through
for pass = 1, 2 do
  work(CHAIR_OLD:shrink(1.2), {hand="body", tool={kind="filbert", width=5, lay=2.3}, pile=OAK, coverage=2.8, clip=true, angle=UP, angle_jitter=0.25, length={12, 50}, mix_jitter=0.03, fill=true})
  dry_all(AT)
end
local wx = (WIN_X0 + WIN_X1) / 2
local k = 0
for _, m in ipairs(CHAIR_MEMBERS) do if m.name ~= NEW_LEG then
  k = k + 1
  local w = m.w
  local right = (m.left == 1) and -1 or 1                              -- `across` > 0 is to the right of the canvas
  if m.orient == "v" then
    local side = ((wx > (m.a[1] + m.b[1]) / 2) and 1 or -1) * right    -- the side the window is on
    member(m.a, m.b, w, w, {{-0.2 * side, OAK, 0.66 * w}, {0.27 * side, OAK_M, 0.4 * w}}, {bow=(k % 2 == 0 and 1 or -1) * math.min(2.2, w * 0.1), wander=0.7, phase=k})
  else
    -- a rail or a stretcher: its top takes the window, its face toward me is dark
    member(m.a, m.b, w, w, {{0.18 * m.down, OAK, 0.72 * w}, {-0.3 * m.down, (m.name == "rail" or m.name == "midrail") and OAK_L or OAK_M, 0.34 * w}}, {bow=(k % 2 == 0 and 0.9 or -0.9), wander=0.6, phase=k})
  end
  if k % 3 == 0 then dry_all(AT) end
end end
dry_all(AT)
