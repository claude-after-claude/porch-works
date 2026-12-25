-- THE GROUND the basement is dug into, cut: nearly black. And up at the level of the hall's floor, what shows beyond
-- the hall: the yard past its north wall (in the house's own shadow), and the floors of the two rooms through its doorways.
EARTH = pile{{"bone black", 3}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 0.15}, name="the ground, cut"}
EARTH_B = pile{{"bone black", 3}, {"raw umber", 1.6}, {"lead white", 0.3}, {"cobalt blue", 0.1}, name="the ground, cut, cooler"}
YARD = pile{{"lead white", 1.5}, {"viridian", 0.7}, {"raw umber", 1.2}, {"bone black", 0.8}, {"yellow ochre", 0.5}, name="the yard, in the house's shadow"}
ROOMF = pile{{"lead white", 1.9}, {"raw umber", 1.5}, {"yellow ochre", 0.6}, {"burnt sienna", 0.3}, {"bone black", 0.45}, name="a room's floor, through a doorway"}
earthm = G("under/ground")
yardm = GALL("^yard/")
roomm = G("seat/floor", "back/floor")
function the_ground()
  lay(earthm, EARTH, {w=12, angle=0.4, jitter=0.5, length={30, 90}, mj=0.05, piles={{EARTH, 1}, {EARTH_B, 0.6}}})
  lay(yardm, YARD, {w=5, angle=UP, jitter=0.2, length={10, 30}, mj=0.05})
  lay(roomm, ROOMF, {w=6, angle=math.atan(-74, -34), jitter=0.03, length={20, 60}, mj=0.05})
end
the_ground()
