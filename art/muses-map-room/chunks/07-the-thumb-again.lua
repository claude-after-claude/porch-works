-- The thumb went on over its own wet shadow and drowned in it: its end came out dark, with a pale fleck for a nail.
-- Laid again, on dry paint.
dry_all({{THUMBJ[2][1], THUMBJ[2][2]}, {THUMBJ[3][1], THUMBJ[3][2]}, {THUMBJ[4][1], THUMBJ[4][2]}, CARD(-0.05, 0.0)})
lay_skin(thumbm, THUMBJ, 1.0, 6)
dry_all({{THUMBJ[4][1], THUMBJ[4][2]}, {THUMBJ[3][1], THUMBJ[3][2]}})
local tj = THUMBJ[4]; local nb = brush{kind="round", width=tj[3] * 1.0, point=0.3, lay=2.3}
nb:reload(NAIL, 0.6); nb:stroke({{tj[1] - tj[3] * 0.35, tj[2] - tj[3] * 0.1}, {tj[1] + tj[3] * 0.3, tj[2] - tj[3] * 0.35}}, {pressure=0.4})
