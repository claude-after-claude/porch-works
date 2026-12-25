-- THE FLOOR, and on it the day that falls down the hatch: no edge, the floor itself getting lighter toward the foot
-- of the ladder.
FL_D = pile{{"raw umber", 2}, {"bone black", 2.3}, {"lead white", 0.28}, name="basement floor, in the dark"}
FL_M = pile{{"lead white", 1.8}, {"raw umber", 1.8}, {"bone black", 0.6}, {"yellow ochre", 0.4}, {"burnt sienna", 0.2}, name="basement floor"}
FL_L = pile{{"lead white", 7}, {"yellow ochre", 1.3}, {"raw umber", 0.6}, {"burnt sienna", 0.2}, name="basement floor, under the hatch"}
floorm = G("cellar/floor", "cellar/hatch-light", "cellar/cat-shadow")
local function tone_floor(x, y) local X, Y = FLOOR(x, y + 128 * ZB); return clamp(1.25 * TONE(LIGHT(X, Y, ZB, 0, 0, 1)), 0, 1) end
function cellar_floor()
  work(floorm, {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=FL_M, piles=piles3(FL_D, FL_M, FL_L, tone_floor),
    coverage=2.8, clip=true, angle=0, angle_jitter=0.5, length={9, 24}, mix_jitter=0.03, fill=true})
end
cellar_floor()
