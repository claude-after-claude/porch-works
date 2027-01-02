-- The loose ones, large enough to be seen: three crossing the bare side, the rest leaving downwind, each at its own tilt.
for i, q in ipairs{{556, 262, 0.35}, {600, 188, -0.5}, {634, 312, 0.7}, {812, 226, 0.4}, {834, 296, -0.7}, {852, 180, 0.9}, {880, 258, 0.15},
                   {900, 332, -0.35}, {922, 214, 1.1}, {944, 292, 0.5}, {958, 236, -0.9}, {806, 344, 0.8}, {868, 138, -0.3}} do
  dab:reload(i % 3 == 0 and leaf_l or leaf_d, 0.9)
  dab:touch(q[1], q[2], {pressure=0.65, drag={12 * math.cos(q[3]), 12 * math.sin(q[3])}, angle=q[3]})
end
