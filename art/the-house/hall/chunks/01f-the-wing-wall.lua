-- To the right of the far wall, the wall of the wing, which is only studs with the dark between them.
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="the dark under the wing"}
STUD = pile{{"raw umber", 2.4}, {"bone black", 1.0}, {"burnt sienna", 0.5}, {"yellow ochre", 0.6}, {"lead white", 0.6}, name="studs and the stairs' flank"}
-- (neon, 12 Dec, of the first build: the wing's timbers "vibrate too loud" and pull the eye off the edge; a dark
-- viewing mass has to stay dark. So they are only a little lighter than the dark between them.)
TIMBER_D = pile{{"raw umber", 2}, {"bone black", 1.6}, {"burnt sienna", 0.3}, {"lead white", 0.2}, name="timber in the dark of the wing"}
wingw, studm = G("wing/north*"), G("wing/stud*")
function wing_wall()
  lay(wingw, GAP, {w=10, angle=math.pi / 2})
  lay(studm, TIMBER_D, {w=6, angle=math.pi / 2, length={80, 200}, jitter=0.02, piles={{TIMBER_D, 1}, {STUD, 0.3}}})
end
wing_wall()
