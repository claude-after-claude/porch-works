-- THE CEILING: far from the flame, and the flame is below it. A slow field, close mixes.
clear()
if PM["ceiling"] then
  lay(PM["ceiling"], PLN["ceiling"].BP[2], {w=14, angle=0, jitter=0.3, length={20, 60}, mj=0.02, piles=plane_piles("ceiling", 1), at=AT["ceiling"]})
end
