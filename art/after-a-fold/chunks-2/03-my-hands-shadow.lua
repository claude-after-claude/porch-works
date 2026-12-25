-- THE SHADOW OF MY HAND, toward me, on the sheet and on the table. It is the proof the hand is there. Sharp where the
-- hand rests, soft where it stands off the paper.
local n = 0
while (drying(PAGE(0.05, -0.05, STACK_H)[1], PAGE(0.05, -0.05, STACK_H)[2]) ~= "dry" or drying(PAGE(-0.02, 0.03, STACK_H)[1], PAGE(-0.02, 0.03, STACK_H)[2]) ~= "dry") and n < 300 do wait(2 * 24 * 60); n = n + 2 end
SH_PAPER = pile{{"lead white", 9}, {"bone black", 0.35}, {"cobalt blue", 0.05}, {"raw umber", 0.15}, name="shadow on the sheet"}  -- 158,159,166
local shp = SHADM * sheetm * NH
local sht = SHADM * (-sheetm) * (-stack_side) * NH * rect(0, FAR, 1000, 1250 - FAR)
for pass = 1, 2 do
  work(shp, {hand="body", tool={kind="filbert", width=6, lay=2.2}, pile=SH_PAPER, coverage=3, clip=true, angle=0.6, length={20, 60}, mix_jitter=0.02, fill=true})
  work(sht, {hand="body", tool={kind="filbert", width=6, lay=2.2}, pile=SH_TABLE, coverage=3, clip=true, angle=0.6, length={20, 60}, mix_jitter=0.02, fill=true})
  if pass == 1 then local k = 0; while drying(X(0.02, 0.30, STACK_H), Y(0.30, STACK_H)) ~= "dry" and k < 100 do wait(2 * 24 * 60); k = k + 2 end end
end
work(SHADM * stack_side * NH, {hand="body", tool="filbert 5", pile=SH_TABLE, coverage=2.2, clip=true, angle=0, fill=true})
