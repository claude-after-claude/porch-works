-- The joists, and a plate where the hall's wall would stand. They catch a little of the hall's light at their near
-- ends and within a metre and a half are only just lighter than the dark between them.
JOIST = pile{{"raw umber", 2}, {"yellow ochre", 1}, {"lead white", 1.4}, {"bone black", 0.5}, {"burnt sienna", 0.3}, name="joists"}
joistm, platem = G("wing/joist*"), G("wing/plate")
-- how far a point of the wing's floor is from the hall's edge, 0 at the plate, 1 from a metre and a half out
function lost(x, y) local X, Y = FLOOR(x, y); return clamp((X - 8.14) / 1.5, 0, 1) end
function joists()
  lay(joistm, TIMBER_D, {w=6, angle=0, jitter=0.02, length={80, 220}, mj=0.06,
    piles={{JOIST, function(x, y) return 0.5 * (1 - lost(x, y)) ^ 2 end}, {STUD, function(x, y) return 0.9 * (1 - lost(x, y)) end}, {TIMBER_D, function(x, y) return 0.15 + 1.2 * lost(x, y) end}}})
  lay(platem, JOIST, {w=5, angle=BOARD, length={60, 160}, piles={{JOIST, 0.6}, {STUD, 1}}})
end
joists()
