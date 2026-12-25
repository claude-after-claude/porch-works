-- THE TILES: each one a patch of short strokes in two directions, each its own colour; the joints one pale dragged stroke.
RED = pile{{"red earth", 1.2}, {"burnt sienna", 1}, {"raw umber", 2.5}, {"bone black", 0.8}, name="red tile"}
RED_L = pile{{"red earth", 1.4}, {"burnt sienna", 1}, {"raw umber", 1}, {"lead white", 0.3}, name="red tile, light"}
BROWN = pile{{"raw sienna", 1.5}, {"raw umber", 3}, {"bone black", 0.3}, name="brown tile"}
PINK = pile{{"red earth", 0.5}, {"lead white", 0.5}, {"yellow ochre", 1}, {"raw umber", 2}, name="pink tile"}
OLIVE = pile{{"yellow ochre", 1.5}, {"viridian", 0.4}, {"raw umber", 2.6}, {"bone black", 0.3}, name="olive"}
GREENS = pile{{"yellow ochre", 1.2}, {"viridian", 0.6}, {"raw umber", 1.4}, {"lead white", 0.3}, name="green strokes"}
JOINT = pile{{"lead white", 0.9}, {"yellow ochre", 0.8}, {"viridian", 0.12}, {"raw umber", 1.1}, name="joint"}
JOINT_G = pile{{"lead white", 0.9}, {"yellow ochre", 0.8}, {"viridian", 0.4}, {"raw umber", 0.8}, name="joint, green"}
local function weave(a, cell) return function(x, y) local u, v = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
  return ((math.floor(u / cell) + math.floor(v / cell)) % 2 == 0) and a or a + UP end end
local function tile(m, p1, p2, a, at)
  work(m, {hand="body", tool={kind="filbert", width=13, lay=2.6}, pile=p1, coverage=2.4, clip=true, angle=weave(a, 60), angle_jitter=0.2, length={34, 60}, mix_jitter=0.1, fill=true})
  work(m, {hand="body", tool={kind="filbert", width=10, lay=2.4}, pile=p2, coverage=0.3, clip=true, angle=weave(a, 60), angle_jitter=0.2, length={30, 56}, mix_jitter=0.1})
end
local ALL = rect(0, 0, 1000, H)
local T_LEFT = poly{{0, 0}, {320, 0}, {300, 430}, {270, 600}, {150, H}, {0, H}}
local T_RED = poly{{300, 0}, {560, 0}, {420, 260}, {300, 330}}
local T_MID = poly{{300, 320}, {440, 250}, {720, 150}, {600, 360}, {505, 540}, {330, 430}}
local T_PINK = poly{{720, 150}, {1000, 30}, {1000, 520}, {800, 690}, {650, 625}, {505, 540}, {600, 360}}
local T_BOT = poly{{330, 430}, {505, 540}, {650, 625}, {800, H}, {150, H}, {270, 600}, {300, 430}}
local T_TOP = poly{{560, 0}, {1000, 0}, {1000, 30}, {720, 150}, {440, 250}, {420, 260}}
work(ALL, {hand="body", tool={kind="filbert", width=16, lay=2.4}, pile=OLIVE, coverage=2.2, angle=0.5, angle_jitter=0.4, length={30, 70}, fill=true})
tile(T_LEFT, BROWN, OLIVE, 0.2)
tile(T_RED, RED, RED_L, 1.2)
tile(T_TOP, OLIVE, RED, 0.5)
tile(T_MID, OLIVE, PINK, 0.9)
tile(T_PINK, PINK, GREENS, 0.75)
tile(T_BOT, OLIVE, GREENS, 0.35)
work(poly{{300, 560}, {470, 590}, {450, H}, {290, H}}, {hand="body", tool={kind="filbert", width=12, lay=2.4}, pile=RED, coverage=1.6, angle=0.1, angle_jitter=0.3, length={20, 50}, mix_jitter=0.1})
-- the joints, into the wet
local jb = brush{kind="filbert", width=11, lay=3}
local function joint(pts, p) jb:reload(p, 0.9); jb:gesture(pts, {wobble=3}) end
joint({{600, 362, 0.7}, {560, 440, 0.8}, {507, 536, 0.8}, {560, 590, 0.7}, {650, 624, 0.5}}, JOINT)
joint({{318, 434, 0.6}, {410, 480, 0.8}, {505, 540, 0.7}}, JOINT_G)
joint({{650, 624, 0.7}, {730, 655, 0.8}, {810, 692, 0.6}}, JOINT_G)
joint({{300, 440, 0.6}, {285, 520, 0.7}, {268, 600, 0.5}}, JOINT_G)
joint({{725, 152, 0.6}, {860, 100, 0.7}, {1000, 40, 0.6}}, JOINT_G)
dry_all{{500, 400}, {100, 300}, {850, 350}, {400, 620}}
