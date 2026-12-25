-- THE DENT, again: a hollow, not a stain. The light comes from the window behind it, so the side of the hollow
-- toward me faces the window and is the lightest red in the room; the side under the window is turned away.
local c = P(0.28, 2.4, 0.53)
dry_all({c})
RED_HL = pile{{"vermilion", 2}, {"yellow ochre", 1}, {"lead white", 0.9}, name="the red, facing the window"}
RED_DD = pile{{"vermilion", 1}, {"burnt sienna", 1}, {"raw umber", 1}, {"cobalt blue", 0.3}, name="the red, under the rim"}
local e = ellipse(c[1], c[2], 50, 9)
local near = (ellipse(c[1], c[2] + 1.5, 51, 9.5) - ellipse(c[1], c[2] - 2.2, 53, 9.5)) * G("seat/cushion:top")
local far = (e - ellipse(c[1], c[2] + 1.8, 53, 9)) * G("seat/cushion:top")
lay(far:soften(2.5), RED_DD, {passes=1, cov=1.2, w=2, angle=0, jitter=0.02, length={10, 30}, at={c}})
lay(near:soften(1), RED_HL, {passes=2, w=2, angle=0, jitter=0.02, length={10, 30}, at={c}})
