-- THE NEAR SIDE: the wing, the room that isn't built. First the dark under it.
palette{scrape={S1, S2, MAT, ENV, SILL, FA, LA, CA}}
earthm = G("wing/floor")
function earth() lay(earthm, GAP, {w=14, angle=0, length={60, 160}}) end
earth()
