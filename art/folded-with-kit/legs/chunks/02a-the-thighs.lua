-- THE THIGHS: Kit's black band and Kit's buff band, carried on down as feathers and narrowing to a hem.
clear(); group_mixes(F.plume)
for _, m in ipairs({BLACKM, BUFFM}) do
  fur(m, F.plume, F.plume.mass, {w=5, length={10, 26}, at=PLUME_AT})
  fur(m, F.plume, F.plume.fine, {w=2.4, length={6, 15}, at=PLUME_AT})
end
