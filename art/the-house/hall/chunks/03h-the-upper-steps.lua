-- They go up to the studio, which is full of morning; its light comes down the top steps.
TREAD_D = TREAD_D or pile{{"lead white", 3}, {"raw umber", 1.6}, {"yellow ochre", 1}, {"burnt sienna", 0.35}, {"bone black", 0.25}, name="treads"}
TREAD_L = TREAD_L or pile{{"lead white", 8}, {"yellow ochre", 1.3}, {"Naples yellow", 0.8}, {"raw umber", 0.3}, name="treads, in the light from above"}
RISER = RISER or pile{{"raw umber", 2.2}, {"yellow ochre", 0.8}, {"lead white", 0.9}, {"bone black", 0.7}, {"burnt sienna", 0.3}, name="risers"}
for i = 10, 13 do
  local up = clamp((i - 6) / 7, 0, 1) ^ 1.4
  local kt, ks = "hall/step" .. i .. ":top", "hall/step" .. i .. ":s"
  if GP[ks] then lay(G(ks), RISER, {passes=2, w=5, angle=0, jitter=0.03, length={40, 110}, piles={{RISER, 1 - 0.8 * up}, {TREAD_D, 0.02 + 0.9 * up}}, at={GAT[ks]}}) end
  if GP[kt] then lay(G(kt), TREAD_D, {passes=2, w=5, angle=0, jitter=0.03, length={40, 110}, piles={{TREAD_D, 1.02 - up}, {TREAD_L, 0.02 + 1.6 * up}}, at={GAT[kt]}}) end
end
