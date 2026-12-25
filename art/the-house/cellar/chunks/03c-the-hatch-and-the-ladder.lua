-- THE HATCH, from below: what is left of the hall's floor is the frame of beams round the opening, dark, with the
-- day only along its inner lip (neon: drawn light it was a shelf on the back wall). And THE LADDER standing in the
-- light, leaning on the frame.
palette{scrape={INSIDE, RIB_L, RIB_D}}
BEAM = pile{{"raw umber", 2}, {"bone black", 1.2}, {"burnt sienna", 0.3}, {"lead white", 0.5}, name="a beam of the hatch's frame"}
BEAM_D = pile{{"raw umber", 2}, {"bone black", 1.8}, {"lead white", 0.25}, name="a beam's side"}
LIP = pile{{"lead white", 6}, {"yellow ochre", 1.5}, {"burnt sienna", 0.3}, {"raw umber", 0.2}, name="the hatch's inner lip, in the day"}
LAD_L = pile{{"lead white", 5}, {"yellow ochre", 1.7}, {"raw umber", 0.6}, {"burnt sienna", 0.3}, name="the ladder, in the light"}
LAD_M = pile{{"lead white", 2.6}, {"raw umber", 1.5}, {"yellow ochre", 1.0}, {"burnt sienna", 0.35}, {"bone black", 0.2}, name="the ladder, lower down"}
dry_all({GAT["cellar/west"], GAT["cellar/floor"], GAT["cellar/box2:e"]})
lay(GALL("^cellar/frame.*:top$"), BEAM, {passes=2, w=3, angle=0, jitter=0.5, length={10, 30}, at={GAT["cellar/frame-n:top"]}})
lay(GALL("^cellar/frame.*:[es]$"), BEAM_D, {passes=2, w=3, angle=0, jitter=0.05, length={10, 30}, at={GAT["cellar/frame-n:top"]}})
local lip = ribbon({P(7.0, 1.5, 0), P(8.0, 1.5, 0)}, 1.6) + ribbon({P(7.0, 2.9, 0), P(8.0, 2.9, 0)}, 1.6) + ribbon({P(7.0, 1.5, 0), P(7.0, 2.9, 0)}, 1.6)
lay(lip, LIP, {passes=2, w=1.6, angle=0, jitter=0.3, length={10, 30}, at={GAT["cellar/frame-n:top"]}})
-- the ladder: lighter toward the top, where it is nearer the day
local rails = G("cellar/ladder-rail0", "cellar/ladder-rail1")
local rungs = GALL("^cellar/ladder%-rung")
local top = P(7.5, 2.8, 0)[2]
local bot = P(7.5, 2.0, ZB)[2]
local function up(x, y) return clamp((bot - y) / (bot - top), 0, 1) end
for pass = 1, 2 do
  work(rails + rungs, {hand="body", tool={kind="filbert", width=2.5, lay=2.3}, pile=LAD_L,
    piles={{LAD_L, function(x, y) return 0.3 + up(x, y) end}, {LAD_M, function(x, y) return 1.2 - up(x, y) end}},
    coverage=2.8, clip=true, angle=math.atan(top - bot, P(7.5, 2.8, 0)[1] - P(7.5, 2.0, ZB)[1]), angle_jitter=0.05, length={12, 40}, mix_jitter=0.03, fill=true})
  dry_all({GAT["cellar/ladder-rail0"], GAT["cellar/ladder-rail1"]})
end
