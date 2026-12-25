work(RIGHTM, VIEW_OPTS())
-- the floor: near me its own brown, far off the haze, and down its middle a dull shine where it gives the far end back
function sheen(x, y) return clamp(1 - math.abs(x - VPX) / (16 + (y - CY) * 0.13), 0, 1) ^ 1.4 * clamp(1 - (y - CY) / 330, 0, 1) end
function fN(x, y) return clamp(1.1 - 2.3 * fog(x, y), 0, 1) * (1 - 0.7 * sheen(x, y)) end
function fM(x, y) return clamp(1 - math.abs(fog(x, y) - 0.45) / 0.3, 0, 1) end
function fH(x, y) return clamp((fog(x, y) - 0.45) / 0.35, 0, 1) + 0.9 * sheen(x, y) end
work(FLOORM, {hand="body", tool="filbert 14", pile=FL_N, piles={{FL_N, fN}, {SH_M, fM}, {HAZE, fH}},
              coverage=2.4, clip=true, angle=0, angle_jitter=0.08, length={40, 100}, mix_jitter=0.04, fill=true})
blend(FLOORM, {angle=0})
-- the far end, where the three of them are the same thing: a soft blend up the line the aisle runs out on
blend(GLASS * ellipse(VPX, CY - 60, 30, 200):soften(24), {angle=math.pi / 2})
