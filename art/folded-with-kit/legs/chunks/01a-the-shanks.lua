-- THE SHANKS AND FEET, a rooster's, walking to our left: the masses first with a broad brush, then finer.
clear(); group_mixes(F.shank)
for _, m in ipairs({SHB, SHF}) do
  fur(m, F.shank, F.shank.mass, {w=4, length={8, 20}, at=SHANK_AT})
  fur(m, F.shank, F.shank.fine, {w=2.2, length={5, 12}, at=SHANK_AT})
end
