-- WHERE THE WATER LANDS, and where the straw goes in: over dry paint, twice, with the finest reading; then the drops
-- thrown clear and the bubbles, each a touch and a light
clear(); dry_all(WATER_AT); dry_all(FALL_AT); group_mixes(F.slate)
local sp, en = F.slate.splash, F.slate.entry
for pass = 1, 2 do
  fur(box(sp.x0, sp.y0, 768, 399), F.slate, sp, {w=1.2, length={1.5, 5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at={{680, 363}, {620, 381}, {740, 381}}})
  fur(box(en.x0, en.y0, 372, 443), F.slate, en, {w=1.2, length={1.5, 5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at={{312, 381}, {300, 421}}})
end
local dk, body, lt = F.slate.P[3], F.slate.P[12], F.slate.P[14]
-- each drop: a dark touch, a lighter one over it a little up and to the left, and a point of light
for _, d in ipairs(F.drops) do dab(d[1], d[2], dk, d[3] * 2.2) end
for _, b in ipairs(F.bubbles) do dab(b[1], b[2], dk, b[3] * 2.3) end
dry_all({{680, 341}, {620, 363}})
for _, d in ipairs(F.drops) do dab(d[1] - d[3] * 0.25, d[2] - d[3] * 0.3, body, math.max(1.1, d[3] * 1.5)) end
for _, b in ipairs(F.bubbles) do dab(b[1], b[2], body, b[3] * 1.6) end
dry_all({{680, 341}, {620, 363}})
for _, d in ipairs(F.drops) do if d[3] > 1.6 then dab(d[1] - d[3] * 0.4, d[2] - d[3] * 0.45, lt, 1.0) end end
for _, b in ipairs(F.bubbles) do dab(b[1] - b[3] * 0.3, b[2] - b[3] * 0.3, lt, 1.0) end
