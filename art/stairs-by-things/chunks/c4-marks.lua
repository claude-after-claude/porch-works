-- A few marks by hand, the fewest that make the lump at the top a cat and the lump at the bottom a shoe.
fine = brush{kind="round", width=7, point=1, stiffness=0.6}
-- two ears, pressed at the root and lifted to a point
fine:load(cat_dk, 0.8)
fine:gesture({{449, 342, 0.95}, {452, 326, 0.6}, {455, 311, 0.0}}, {})
fine:gesture({{470, 344, 0.95}, {475, 328, 0.6}, {479, 314, 0.0}}, {})
-- the light along the near edge of each ear, and the top of the head between them
fine:reload(cat_lt, 0.7)
fine:gesture({{446, 340, 0.3}, {449, 326, 0.25}, {454, 312, 0.0}}, {})
fine:gesture({{467, 342, 0.3}, {471, 328, 0.25}, {478, 315, 0.0}}, {})
fine:gesture({{455, 343, 0.3}, {462, 341, 0.4}, {468, 344, 0.2}}, {})
-- three stripes over the back, following its curve
fine:gesture({{372, 349, 0.0}, {368, 362, 0.45}, {366, 378, 0.0}}, {})
fine:gesture({{397, 346, 0.0}, {394, 360, 0.45}, {393, 377, 0.0}}, {})
fine:gesture({{422, 347, 0.0}, {420, 361, 0.4}, {420, 376, 0.0}}, {})
-- whiskers
rig = brush{kind="rigger", width=3, point=1}
rig:load(cat_lt, 0.6)
rig:gesture({{484, 372, 0.25}, {500, 368, 0.15}, {516, 362, 0.0}}, {})
rig:gesture({{484, 376, 0.25}, {501, 378, 0.15}, {517, 381, 0.0}}, {})
-- the shoe: three laces across the instep, and the pale welt along its flat underside
fine:reload(shoe_lt, 0.7)
fine:gesture({{368, 866, 0.0}, {378, 870, 0.5}, {388, 866, 0.0}}, {})
fine:gesture({{374, 877, 0.0}, {384, 881, 0.5}, {394, 877, 0.0}}, {})
fine:gesture({{381, 888, 0.0}, {391, 892, 0.5}, {401, 888, 0.0}}, {})
fine:gesture({{296, 934, 0.0}, {350, 936, 0.35}, {430, 936, 0.35}, {492, 932, 0.0}}, {})
-- the rim of the pot catching the window
fine:reload(pot_lt, 0.7)
