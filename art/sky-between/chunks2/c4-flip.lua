-- Caught out a fourth time, and this is the best one: a branch wiped out of a pale wedge is a vein, and
-- the five pieces of sky are five leaves. Pale shapes alone on a dark field are things, not gaps. (Saved
-- as five-leaves.png before going on.) To find out whether the dark can become the tree, the sky has to
-- surround it. So the rule gives way here: sky outside the tree too. The limbs are still only what was
-- left between the wedges; I am not adding any, only declining to paint over them.
local function W(apex, L, R, seed)
  local pts = {{apex[1], apex[2], "c"}}
  for _, p in ipairs(L) do pts[#pts + 1] = p end
  for i = #R, 1, -1 do pts[#pts + 1] = R[i] end
  pts.closed = true; pts.char = "firm"; pts.amount = 0.8; pts.seed = seed
  return outline(pts):mask()
end
local U = W({455, 760}, {{400, 520}, {360, 240}}, {{478, 500}, {500, 220}}, 201)
        + W({520, 700}, {{535, 500}, {560, 280}}, {{640, 520}, {770, 320}}, 202)
        + W({380, 800}, {{250, 640}, {130, 460}}, {{345, 560}, {300, 320}}, 203)
        + W({560, 790}, {{740, 690}, {910, 560}}, {{720, 790}, {890, 770}}, 204)
        + W({340, 850}, {{220, 770}, {110, 710}}, {{230, 840}, {120, 830}}, 205)
-- what was left between them, followed outward
LIMBS = ribbon({{490, 740}, {508, 500}, {530, 250}, {544, 120}}, {40, 30, 13, 5})
      + ribbon({{420, 800}, {372, 540}, {330, 290}, {306, 150}}, {46, 32, 14, 5})
      + ribbon({{545, 750}, {700, 600}, {850, 440}, {930, 330}}, {42, 26, 11, 4})
      + ribbon({{360, 830}, {230, 700}, {110, 560}, {40, 470}}, {38, 22, 9, 4})
      + ribbon({{540, 818}, {720, 832}, {900, 800}, {985, 770}}, {30, 18, 8, 4})
      + ribbon({{345, 872}, {220, 872}, {100, 850}, {30, 826}}, {26, 15, 7, 4})
TRUNK = ribbon({{455, 770}, {452, 900}, {446, 1040}, {440, 1180}}, {170, 112, 100, 132})
GROUND = below({{0, 1150}, {200, 1138}, {440, 1152}, {700, 1140}, {1000, 1156}})
TREE = (LIMBS + TRUNK):roughen(5, 40, 7)
local keep = TREE + GROUND
local halo = (U + TREE):grow(95):blur(45)
FAR  = everywhere() - halo - GROUND
NEAR = halo - U - keep
local out = function(x, y) return math.atan(y - 780, x - 455) end
work(FAR,  {hand="broad", angle=0.08, angle_jitter=0.2, coverage=2.6, fill=true, hug=false, length={90, 260}, piles={{sky_hi, hi}, {sky_lo, lo}}})
-- near the tree the strokes run outward and do not close up: what shows between them is twig
work(NEAR, {hand="body", tool="flat 12", angle=out, angle_jitter=0.22, coverage=1.25, hug=false, clip=everywhere() - keep,
            length={50, 150}, piles={{sky_hi, hi}, {sky_lo, lo}}})
