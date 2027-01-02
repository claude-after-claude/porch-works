-- The corals. Far ones dark and thin in the haze. In front, one whose trunk splits into seven; its newest tips are
-- white, and thin orange strands join branch ends that answered each other.
dry_all({P(0, 2.5, 2.0), P(0, 1.5, 1.6), P(0, 2.5, 1.0), P(0, 1.5, 0.75), P(0, 1.9, 0.8), P(0, 1.9, 1.2), P(0, 0.9, 0.7), P(0, 3.1, 0.7)})
CORAL_L = pile{{"cobalt blue", 0.45}, {"lead white", 6}, {"bone black", 0.18}, {"viridian", 0.15}, name="coral, its branches"}
CORAL_M = pile{{"cobalt blue", 0.6}, {"lead white", 4.5}, {"bone black", 0.3}, {"raw umber", 0.2}, name="coral, its trunk"}
CORAL_D = pile{{"Prussian blue", 0.4}, {"cobalt blue", 0.5}, {"bone black", 0.8}, {"lead white", 1.2}, name="corals in the haze"}
TIP = pile{{"lead white", 10}, {"yellow ochre", 0.1}, name="a coral's newest tips"}
STRAND = pile{{"vermilion", 0.7}, {"chrome yellow", 0.6}, {"yellow ochre", 1}, {"lead white", 1}, name="a strand between two branches"}
-- a point in the window by fractions: fx across (0 left, 1 right), fy down (0 head, 1 sill)
local WL, WR = P(0, 0.6, 1)[1], P(0, 3.4, 1)[1]
local function Wp(fx, fy) return {WL + fx * (WR - WL), WIN_TOP + fy * (WIN_SILL - WIN_TOP)} end
local far = nil
for _, c in ipairs{{0.1, 0.6, 0.36}, {0.2, 0.56, 0.24}, {0.42, 0.55, 0.22}, {0.8, 0.57, 0.26}, {0.95, 0.61, 0.34}} do
  local fx, fy, h = c[1], c[2], c[3]
  local m = ribbon({Wp(fx, fy), Wp(fx + 0.01, fy - h * 0.5), Wp(fx - 0.015, fy - h)}, {4, 3, 1.6}) + ribbon({Wp(fx + 0.008, fy - h * 0.45), Wp(fx + 0.05, fy - h * 0.8)}, {2.6, 1.4}) + ribbon({Wp(fx, fy - h * 0.3), Wp(fx - 0.045, fy - h * 0.62)}, {2.6, 1.4})
  far = far and (far + m) or m
end
lay(far * reefm, CORAL_D, {passes=2, w=3, angle=math.pi / 2, length={10, 30}, at={Wp(0.16, 0.45)}})
local base, fork = Wp(0.63, 0.9), Wp(0.625, 0.7)
TIPS = {Wp(0.27, 0.52), Wp(0.38, 0.4), Wp(0.55, 0.45), Wp(0.61, 0.3), Wp(0.72, 0.4), Wp(0.83, 0.34), Wp(0.92, 0.52)}
local trunk = ribbon({base, {base[1] + 2, (base[2] + fork[2]) / 2}, fork}, {19, 13, 11}) + ellipse(base[1], base[2], 16, 5)
for i, t in ipairs(TIPS) do
  local mid = {(fork[1] + t[1]) / 2 + (i % 2 == 0 and 5 or -4), (fork[2] + t[2]) / 2 + 6}
  trunk = trunk + ribbon({fork, mid, t}, {10, 7, 4.2})
end
coralm = trunk * reefm
-- a light thing over deep water: three coats, each on dry paint; grey-blue in the trunk, paler in the branches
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
-- the light on the sea floor: a net of paler lines, the edges of cells, that thicken, thin and fail, as light through
-- moving water does (at one width it read as paving)
local cells = worley{seed=5, period=34, jitter=0.9}
local thick = noise{seed=11, period=120, octaves=2}
local gaps = noise{seed=23, period=70, octaves=2}
local split = WIN_TOP + 0.62 * (WIN_SILL - WIN_TOP)
netm = (mask(function(x, y)
  if y < WIN_TOP or y > WIN_SILL + 4 then return 0 end
  if gaps:at01(x, y) < 0.3 then return 0 end
  local _, _, e = cells:at(x, y * 1.9)
  return e < (0.022 + 0.07 * thick:at01(x, y) ^ 1.5) and 1 or 0 end) * reefm * below(function(x) return split end)):soften(1.2) - coralm
lay(netm, SAND_L, {passes=2, w=2, angle=0, jitter=0.8, length={6, 18}, piles={{SAND_L, 1}, {TIP, 0.9}}, at={P(0, 1.2, 0.72), P(0, 2.8, 0.72)}})
netm = nil
