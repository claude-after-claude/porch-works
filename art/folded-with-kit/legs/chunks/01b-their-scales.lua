-- over dry paint, twice, with a finer reading: the dark between the toes, the claws, what there is of scales
clear(); group_mixes(F.shank)
for pass = 1, 2 do
  for _, m in ipairs({SHB, SHF}) do fur(m, F.shank, F.shank.finer, {w=1.2, length={1.5, 4.5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at=SHANK_AT}) end
end
