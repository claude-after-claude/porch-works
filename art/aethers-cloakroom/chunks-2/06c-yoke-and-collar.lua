-- the lapels, the yoke along the shoulders that every sleeve is sewn in under, the collar, the loop
local AT = {{COAT_TOP[1], COAT_TOP[2] + 30}, {COAT_TOP[1] - 40, COAT_TOP[2] + 40}, {COAT_TOP[1] + 50, COAT_TOP[2] + 42}}
for _, lp in ipairs{LAPEL_L_PTS, LAPEL_R_PTS} do
  local m = poly(lp)
  for pass = 1, 2 do
    work(m, {hand="body", tool={kind="filbert", width=4, lay=2.3}, pile=STORM_M, piles={{STORM_M, lp == LAPEL_L_PTS and 0.8 or 0.35}, {STORM, lp == LAPEL_L_PTS and 0.2 or 0.65}}, coverage=2.7, clip=true, angle=UP, length={6, 18}, fill=true})
    dry_all(AT)
  end
  local ln = brush{kind="rigger", width=2.0, point=0.6}
  ln:reload(STORM_S, 0.9); ln:gesture({{lp[2][1], lp[2][2], 0.3}, {lp[3][1], lp[3][2], 0.4}, {lp[4][1], lp[4][2], 0.3}}, {wobble=0.3})
end
-- the shadow the yoke's lower edge throws on the sleeve heads
local sb = brush{kind="filbert", width=4.5, lay=2.0}
for _, low in ipairs{CAPE_LOW_L_PTS, CAPE_LOW_R_PTS} do
  local pts = {}; for _, p in ipairs(low) do pts[#pts + 1] = {p[1], p[2] + 3, 0.45} end
  sb:reload(STORM_S, 0.9); sb:gesture(pts, {wobble=0.4})
end
dry_all(AT)
CAPEM = poly(CAPE_PTS)
local cx0, cx1 = CAPE_PTS[1][1], CAPE_PTS[25][1]
local function cu(x) return clamp((x - cx0) / (cx1 - cx0), 0, 1) end
for pass = 1, 2 do
  work(CAPEM, {hand="body", tool={kind="filbert", width=5, lay=2.3}, pile=STORM_M,
               piles={{STORM_L, function(x, y) return clamp(0.8 - cu(x) * 1.5, 0, 0.8) end},
                      {STORM_M, function(x, y) return clamp(1 - math.abs(cu(x) - 0.45) * 2.0, 0, 1) end},
                      {STORM, function(x, y) return clamp((cu(x) - 0.55) * 2.2, 0, 1) end}},
               coverage=2.7, clip=true, angle=0.2, angle_jitter=0.25, length={8, 24}, mix_jitter=0.05, fill=true})
  dry_all(AT)
end
-- one firm dark line under each strap, where it lies over the sleeve heads, and nowhere else
local ln = brush{kind="rigger", width=2.0, point=0.6}
for _, low in ipairs{CAPE_LOW_L_PTS, CAPE_LOW_R_PTS} do
  local pts = {}; for _, p in ipairs(low) do pts[#pts + 1] = {p[1], p[2] + 0.5, 0.4} end
  ln:reload(STORM_D, 0.95); ln:gesture(pts, {wobble=0.3})
end
-- the standing collar, and the loop over the knob
COLLARM = poly(COLLAR_PTS)
for pass = 1, 2 do
  work(COLLARM, {hand="body", tool={kind="filbert", width=4, lay=2.3}, pile=STORM_S, piles={{STORM_S, 0.6}, {STORM, 0.4}}, coverage=2.7, clip=true, angle=UP, length={6, 16}, fill=true})
  dry_all({{COAT_TOP[1], COAT_TOP[2] + 8}})
end
local rg = brush{kind="rigger", width=1.5, point=0.8}
rg:reload(STORM_L, 0.7); rg:gesture({{COLLAR_PTS[1][1] + 1.5, COLLAR_PTS[1][2] - 1, 0.3}, {COLLAR_PTS[2][1] + 1.5, COLLAR_PTS[2][2] + 2, 0.4}})
rg:reload(STORM_D, 0.9)
rg:gesture({{COAT_TOP[1] + 4, COAT_TOP[2] + 3, 0.4}, {HOOK9[1] - 1.5, HOOK9[2] - 3, 0.35}, {HOOK9[1] + 2.5, HOOK9[2] + 2, 0.35}, {COAT_TOP[1] + 12, COAT_TOP[2] + 5, 0.4}}, {wobble=0.3})
