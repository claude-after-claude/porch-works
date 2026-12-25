-- THE TABLE AND THE MAP ON IT: the one light. "a single hanging lamp throws a warm pool over the middle of the map
-- and leaves the edges in dark." The paper is nearly white under the lamp and goes down through its own half-tones
-- to almost the wall's dark at the rim. Laid three times, each on dry paint; blended only at the last.
palette{scrape={HOLE_D, HOLE_L, WOOD_D, WOOD_G, FLOOR, SLIP_L, SLIP_M, SLIP_D}}
-- The light falls off evenly from the middle, so the paper is laid in rings of the lamp's own strength, each ring one
-- mix, and the joins blended afterwards.
RIM_D = pile{{"bone black", 2.4}, {"raw umber", 1.8}, {"burnt sienna", 0.5}, name="table's rim"}
NB = 12
function tone(x, y) return clamp(L(x, y), 0, 1) ^ 0.8 end
MAPP, bandm = {}, {}
for i = 1, NB do
  local t = (i - 0.5) / NB
  MAPP[i] = pile{{"lead white", 0.5 + 9.5 * t ^ 1.3}, {"Naples yellow", 0.9 * t + 0.002}, {"yellow ochre", 0.3 + 0.25 * math.sin(t * math.pi)}, {"raw umber", 2.0 * (1 - t) ^ 1.2 + 0.05}, {"bone black", 1.7 * (1 - t) ^ 1.6 + 0.002}, name="paper, ring " .. i}
end
-- the lamp's strength at every point of the canvas, worked out once; each ring is a band of it
TONE = mask(function(x, y) return tone(x, y) end)
for i = 1, NB - 1 do
  local c0 = (i - 0.5) / NB
  local lo, hi = (i == 1) and -0.1 or c0, (i == NB - 1) and 1.1 or c0 + 1 / NB
  bandm[i] = TONE:band(lo, hi, 0) * mapm
end
function frac(i) local c0 = (i - 0.5) / NB; return function(x, y) return clamp((tone(x, y) - c0) * NB, 0, 1) end end
TPTS = {TP(0, 0), TP(0.5, 0.3), TP(-0.6, -0.2), TP(0, -0.8), TP(0.7, -0.5), TP(-0.3, 0.7), TP(0.3, -0.2), TP(-0.85, 0.1)}
function lay_rings(a, b)
  for i = a, b do
    local f = frac(i)
    work(bandm[i]:grow(1.5) * mapm, {hand="body", tool={kind="filbert", width=11, lay=2.3}, pile=MAPP[i], piles={{MAPP[i], function(x, y) return 1.001 - f(x, y) end}, {MAPP[i + 1], f}},
                                     coverage=2.8, clip=true, angle=0, angle_jitter=0.5, length={22, 60}, mix_jitter=0.02, fill=true})
  end
end
print("rings ready", bandm[1]:area(), bandm[6]:area(), bandm[11]:area())
