-- the hall through the doorway, and what little floor shows
lay(doorway - leafm, HALL, {w=18, angle=math.pi / 2, jitter=0.15, length={80, 220}, at={{560, 400}},
    piles={{HALL, 1}, {HALL_F, function(x, y) return 0.25 * clamp((y - 300) / 500, 0, 1) end}}})
lay(hallfloor - leafm, HALL_F, {w=12, angle=0.05, jitter=0.1, length={40, 120}, at={{560, 800}}})
lay(floorm, FLOOR, {w=14, angle=0.08, jitter=0.08, length={80, 220}, mj=0.08, at={{300, 880}, {950, 1000}},
    piles={{FLOOR, 1}, {FLOOR_D, function(x, y) return 0.5 + 0.8 * clamp((x - 700) / 300, 0, 1) end}}})
-- (the hall's light on the room's floor, and the visitor's shadow in it, are hidden from where I sit by the table)
