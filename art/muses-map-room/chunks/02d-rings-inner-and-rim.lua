lay_rings(9, NB - 1)
work(tablem - mapm, {hand="body", tool={kind="filbert", width=8, lay=2.3}, pile=RIM_D, piles={{RIM_D, 1}, {WOOD_L, function(x, y) return 2.5 * L(x, y) end}},
                     coverage=2.8, clip=true, angle=0, length={60, 140}, fill=true})
