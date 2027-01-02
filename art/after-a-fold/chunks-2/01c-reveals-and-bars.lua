-- the reveals and the sill take the light on its way in
local spts = {P3(WL, 0.85, 0.3), P3(WR, 0.85, 0.3), P3(-0.1, 0.82, SILL_H), P3(-0.1, TABLE_D, SILL_H - 0.015)}
for pass = 1, 2 do
  work(revl + revr, {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=REVEAL, coverage=2.8, clip=true, angle=math.pi / 2, length={80, 200}, mix_jitter=0.02, fill=true})
  work(sillm, {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=SILLP, coverage=2.8, clip=true, angle=0, length={80, 200}, mix_jitter=0.02, fill=true})
  work(sillf, {hand="body", tool={kind="filbert", width=7, lay=2.3}, pile=WALL_LT, coverage=2.8, clip=true, angle=0, fill=true})
  dry_all(spts)
end
-- the glazing bars: one upright, one across near the top; a few steps under the day, their edges soft along their length
local mb = (WL + WR) / 2 - 0.02
local b1, b2 = P3(mb, GLASS_D, SILL_H), up(mb, GLASS_D)
local ty = Y(GLASS_D, 0.43)
local upr, acr = ribbon({b1, b2}, {11, 15}) * glassm, rect(0, ty - 5, 1000, 10) * glassm
for pass = 1, 2 do
  work(upr, {hand="body", tool={kind="filbert", width=7, lay=2.3}, pile=BARP, coverage=2.8, clip=true, angle=math.pi / 2, length={80, 200}, fill=true})
  work(acr, {hand="body", tool={kind="filbert", width=7, lay=2.3}, pile=BARP, coverage=2.8, clip=true, angle=0, length={80, 200}, fill=true})
  if pass == 1 then dry_all({{(b1[1] + b2[1]) / 2, 200}, {X(-0.2, GLASS_D, 0.43), ty}}) end
end
blend(ribbon({b1, b2}, {19, 23}) * glassm, {angle=math.pi / 2})
blend(rect(0, ty - 9, 1000, 18) * glassm, {angle=0})
