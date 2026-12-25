-- The front coral's branches went on thin over the deep water and came out as a ghost. Laid again, lighter and three
-- times: the trunk grey-blue, the branches paler toward their ends; then its tips and the strands over it.
dry_all({P(0, 2.5, 2.0), P(0, 1.5, 1.6), P(0, 2.5, 1.0), P(0, 1.9, 1.2)})
CORAL_L = pile{{"cobalt blue", 0.45}, {"lead white", 6}, {"bone black", 0.18}, {"viridian", 0.15}, name="coral, its branches"}
CORAL_M = pile{{"cobalt blue", 0.6}, {"lead white", 4.5}, {"bone black", 0.3}, {"raw umber", 0.2}, name="coral, its trunk"}
STRAND = pile{{"vermilion", 0.7}, {"chrome yellow", 0.6}, {"yellow ochre", 1}, {"lead white", 1}, name="a strand between two branches"}
local WL, WR = P(0, 0.6, 1)[1], P(0, 3.4, 1)[1]
local function Wp(fx, fy) return {WL + fx * (WR - WL), WIN_TOP + fy * (WIN_SILL - WIN_TOP)} end
local base, fork = Wp(0.63, 0.87), Wp(0.625, 0.63)
local trunk = ribbon({base, {base[1] + 2, (base[2] + fork[2]) / 2}, fork}, {19, 13, 11}) + ellipse(base[1], base[2], 16, 5)
for i, t in ipairs(TIPS) do
  local mid = {(fork[1] + t[1]) / 2 + (i % 2 == 0 and 5 or -4), (fork[2] + t[2]) / 2 + 6}
  trunk = trunk + ribbon({fork, mid, t}, {10, 7, 4.2})
end
coralm = trunk * reefm
for pass = 1, 3 do
  work(coralm, {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=CORAL_M, piles={{CORAL_M, function(x, y) return clamp((y - fork[2] + 30) / 60, 0.05, 1) end}, {CORAL_L, function(x, y) return clamp((fork[2] + 30 - y) / 60, 0.05, 1) end}},
    coverage=3.2, clip=true, angle=math.pi / 2, angle_jitter=0.5, length={12, 34}, mix_jitter=0.08, fill=true})
  dry_all({fork, base, TIPS[1], TIPS[4], TIPS[7]})
end
local tips = nil
for i, t in ipairs(TIPS) do if i ~= 3 and i ~= 6 then local e = ellipse(t[1], t[2], 4.6, 4.6); tips = tips and (tips + e) or e end end
local strands = ribbon({TIPS[1], TIPS[4]}, 1.5) + ribbon({TIPS[2], TIPS[5]}, 1.5) + ribbon({TIPS[4], TIPS[7]}, 1.5)
lay(strands * reefm, STRAND, {passes=2, w=2, angle=0, jitter=0.4, length={10, 30}, at={TIPS[4]}})
lay(tips * reefm, TIP, {passes=2, w=3, length={5, 12}, at={TIPS[1]}})
