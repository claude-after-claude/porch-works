-- BEYOND THE PORCH: the sky, the trees the glow has gone down behind, the lawn gone pale with dew.
SKY_T = pile{{"lead white", 5}, {"cobalt blue", 0.5}, {"bone black", 0.25}, {"raw umber", 0.15}, name="sky, high"}                        -- 105,129,159
SKY_M = pile{{"lead white", 6}, {"cobalt blue", 0.2}, {"viridian", 0.06}, {"raw umber", 0.3}, {"Naples yellow", 0.2}, name="sky, middle"}   -- 156,166,170
SKY_L = pile{{"lead white", 8}, {"Naples yellow", 0.5}, {"yellow ochre", 0.15}, {"raw umber", 0.2}, {"cobalt blue", 0.12}, name="sky, low"} -- 189,182,158
GLOW = pile{{"lead white", 8}, {"Naples yellow", 0.9}, {"burnt sienna", 0.1}, {"raw umber", 0.12}, {"cobalt blue", 0.05}, name="the last glow"} -- 211,194,145
TREES = pile{{"viridian", 0.6}, {"bone black", 2}, {"raw umber", 1}, {"cobalt blue", 0.2}, {"lead white", 0.3}, name="trees"}               -- 35,40,38
TREES_D = pile{{"viridian", 0.5}, {"bone black", 2.4}, {"raw umber", 0.8}, {"cobalt blue", 0.3}, name="trees, their foot"}                  -- 22,27,23
LAWN_D = pile{{"lead white", 0.5}, {"viridian", 0.5}, {"yellow ochre", 0.3}, {"bone black", 1.8}, {"raw umber", 0.6}, name="lawn, dark"}     -- 51,54,49
LAWN_M = pile{{"lead white", 2}, {"viridian", 0.5}, {"yellow ochre", 0.4}, {"bone black", 1.3}, {"raw umber", 0.4}, {"cobalt blue", 0.15}, name="lawn"}   -- 73,80,80
LAWN_L = pile{{"lead white", 4.5}, {"viridian", 0.45}, {"yellow ochre", 0.4}, {"bone black", 0.9}, {"raw umber", 0.3}, {"cobalt blue", 0.2}, name="lawn, dew"} -- 99,110,112
-- the sky: deepest at the top, palest just over the trees, warmest low and to the right, where the sun went
local SKYM = BEYOND * rect(0, 0, 1000, HZ + 14)
local function st(x, y) return clamp(y / HZ, 0, 1.05) end
lay(SKYM, SKY_M, {w=9, angle=0.03, jitter=0.12, mj=0.02, length={25, 70}, cov=3, piles={
  {SKY_T, function(x, y) return math.max(0.004, clamp(1 - st(x, y) / 0.5, 0, 1)) end},
  {SKY_M, function(x, y) local t = st(x, y); return math.max(0.004, 1 - math.abs(t - 0.5) / 0.4) end},
  {SKY_L, function(x, y) local t = st(x, y); return math.max(0.004, clamp((t - 0.52) / 0.3, 0, 1) * (1 - 0.7 * clamp((t - 0.82) / 0.18, 0, 1) * smooth((x - 760) / 200))) end},
  {GLOW, function(x, y) local t = st(x, y); return math.max(0.004, clamp((t - 0.80) / 0.2, 0, 1) * smooth((x - 740) / 220)) end}}})
blend(SKYM, {angle=0.03})
dry_all{{850, 60}, {850, 180}}
-- the lawn: far, it lies nearly edge on and takes the sky; near the porch I look down into it; under the trees it is dark
local LAWNM = BEYOND * rect(0, HZ + 6, 1000, H)
local LN = noise{seed=5, octaves=3, period=120, stretch={0, 3.5}}
local function lt(x, y) local t = 0.62 - 0.44 * smooth((y - HZ - 24) / 200) + 0.22 * (LN:at01(x, y) - 0.5); t = t - 0.6 * clamp(1 - (y - HZ - 6) / 22, 0, 1); return clamp(t, 0, 1) end
lay(LAWNM, LAWN_M, {w=8, angle=0.02, jitter=0.2, mj=0.05, length={14, 44}, cov=3, piles=piles3(LAWN_D, LAWN_M, LAWN_L, lt)})
dry_all{{850, 300}, {850, 440}}
-- the trees: a hedge along the far side of the lawn, a round crown over it and a taller one at the edge. Trees are
-- told from rocks by their sky holes: a few small ones in the crown, and the last of the glow in slits between trunks.
function tree_mask()
  local function hedge(x) return 167 + 5 * math.sin(x * 0.05) + 3 * math.sin(x * 0.13 + 1) + 2 * math.sin(x * 0.31 + 2) end
  local m = below(hedge)
  for _, e in ipairs{{800, 148, 46, 26}, {772, 128, 24, 22}, {800, 112, 28, 24}, {828, 122, 24, 22}, {812, 94, 16, 14}, {786, 100, 15, 13}, {846, 142, 18, 16}, {756, 150, 16, 14},
                     {990, 150, 44, 30}, {984, 116, 30, 28}, {992, 84, 22, 24}, {986, 56, 15, 20}, {990, 36, 9, 14}} do m = m + ellipse(e[1], e[2], e[3], e[4]) end
  local holes = rect(0, 0, 0, 0)
  for _, e in ipairs{{786, 119, 2.6, 3.6}, {823, 137, 3.2, 2.3}, {767, 143, 2.1, 3.0}, {806, 128, 1.8, 2.4}, {741, 181, 1.7, 7}, {866, 182, 1.9, 8}, {873, 179, 1.2, 5}, {905, 184, 1.5, 6}, {700, 182, 1.4, 6}, {948, 172, 1.6, 5}} do holes = holes + ellipse(e[1], e[2], e[3], e[4]) end
  return ((m * rect(0, 0, 1000, HZ + 12) * BEYOND):roughen(3.5, 10, 7) - holes) end
TREEM = tree_mask()
lay(TREEM, TREES, {w=6, angle=UP, jitter=0.5, mj=0.06, length={10, 30}, cov=3, piles={{TREES, function(x, y) return math.max(0.004, clamp((HZ - y) / 60 + 0.2, 0, 1)) end}, {TREES_D, function(x, y) return math.max(0.004, clamp(1 - (HZ - y) / 60, 0, 1)) end}}})
blend((TREEM:grow(2) - TREEM:shrink(1.5)) * rect(0, 0, 1000, 150), {angle=UP})
dry_all{{800, 150}, {990, 120}}
