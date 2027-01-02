pass(WARMM * NOCAT, F.warm, F.warm.fine, {w=1.8, length={4, 14}, cov=2.6, at=F.at.warm})
-- the grain the lamp rakes: thin strokes along the lit wood, each a step or two lighter than where it lies
local br = brush{kind="round", width=1.3}; local pr = br:pressure_for(1.3)
for _, s in ipairs(F.streaks) do
  local k = gidx(F.warm.fine, s[1], s[2])
  if k >= 0 and inbox(s[1], s[2]) and FAMF:at(s[1], s[2]) > 2 / NF and FAMF:at(s[1], s[2]) < 3 / NF then
    k = math.min(k + 2, F.warm.K - 4)
    br:reload(F.warm.P[k + 1], 0.6)
    br:gesture({{s[1], s[2], pr * 0.5}, {(s[1] + s[3]) / 2, (s[2] + s[4]) / 2, pr}, {s[3], s[4], pr * 0.3}}, {wobble=0.08})
  end
end
dry_all(F.at.warm)
