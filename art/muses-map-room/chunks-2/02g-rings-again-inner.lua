palette{scrape={MAPP[1], MAPP[2], MAPP[3], MAPP[4]}}
lay_rings(9, NB - 1)
-- "The middle burns out almost white": where the bulb is nearest, plain white over the cream, soft at its edge
dry_all({TP(0, 0.07), TP(0.15, 0.1), TP(-0.15, 0.1), TP(0, 0.3), TP(0, -0.15)})
BURN = pile{{"lead white", 10}, {"Naples yellow", 0.12}, name="burnt out"}
burnm = mask(function(x, y) return clamp((L(x, y) - 0.95) / 0.45, 0, 1) end) * mapm
for pass = 1, 2 do
  work(burnm, {hand="body", tool={kind="filbert", width=10, lay=2.3}, pile=BURN, coverage=2.4, clip=true, angle=0, angle_jitter=0.5, length={22, 60}, fill=true})
  if pass == 2 then blend(burnm:grow(10) * mapm, {angle=0}) end
  dry_all({TP(0, 0.07), TP(0.12, 0.1), TP(-0.12, 0.1)})
end
