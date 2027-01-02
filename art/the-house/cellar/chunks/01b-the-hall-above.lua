-- THE HALL, above: its west wall with the two doorways (to the window seat and to the back room), its north wall with
-- the back door, and the floor in section as a dark band. Dim and cool (neon, of the mock: a light hall up there
-- pulls the eye out of the basement): the lightest thing in the picture has to be down here.
HALL_A = pile{{"lead white", 1.5}, {"raw umber", 1.5}, {"bone black", 0.8}, {"yellow ochre", 0.3}, {"cobalt blue", 0.12}, name="the hall's wall"}
HALL_B = pile{{"lead white", 1.5}, {"raw umber", 1.4}, {"burnt sienna", 0.25}, {"bone black", 0.8}, {"cobalt blue", 0.1}, name="the hall's wall, pinker"}
HALL_C = pile{{"lead white", 1.6}, {"raw umber", 1.3}, {"bone black", 0.85}, {"cobalt blue", 0.22}, name="the hall's wall, bluer"}
HALL_N = pile{{"lead white", 1.1}, {"raw umber", 1.5}, {"bone black", 1.0}, {"cobalt blue", 0.2}, name="the hall's far wall"}
REVEAL = pile{{"lead white", 2.4}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.4}, name="the thickness of a wall in a doorway"}
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="a cut floor"}
hallw = G("hall/west")
halln = G("hall/north", "hall/north:above")
function hall_above()
  lay(hallw, HALL_A, {w=9, angle=UP, jitter=0.25, length={12, 34}, mj=0.05, piles={{HALL_A, 1}, {HALL_B, 0.7}, {HALL_C, 0.7}}})
  lay(halln, HALL_N, {w=7, angle=UP, jitter=0.25, length={12, 34}, mj=0.05})
  lay(GALL("^hall/.*reveal"), REVEAL, {w=3, angle=UP, jitter=0.03, length={20, 60}})
  lay(GALL("^hall/.*sill"), ROOMF, {w=3, angle=0, jitter=0.03, length={10, 30}})
  lay(G("cellar/floor-cut-w", "cellar/floor-cut-n"), GAP, {w=4, angle=0, jitter=0.03, length={30, 90}})
end
dry_all({GAT["under/ground"]})
the_ground()
hall_above()
