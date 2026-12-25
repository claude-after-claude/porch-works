-- the holes: one mask for all of them, each 9 degrees of wall wide and 26 cm high
dry_all({{150, 300}, {850, 300}, {300, 120}, {700, 480}})
COLS, ROWH = 9, 0.26
holes = mask(function(x, y)
  local a, z = on_wall(x, y); if z < 0.02 or z > 4 then return 0 end
  local fa, fz = (a / COLS) % 1, (z / ROWH) % 1
  local ea = math.min(fa - 0.07, 0.93 - fa) * COLS * 12        -- soft edges, in rough canvas units
  local ez = math.min(fz - 0.10, 0.92 - fz) * ROWH * 330
  return clamp(math.min(ea, ez) + 0.5, 0, 1)
end) - tablem
work(holes, {hand="body", tool="filbert 14", pile=HOLE_D, piles={{HOLE_D, function(x, y) return 1.05 - G(x, y) end}, {HOLE_L, function(x, y) return 0.8 * G(x, y) end}, {WOOD_L, function(x, y) return 4.0 * near_bulb(x, y) ^ 1.3 end}},
             coverage=2.4, clip=true, angle=0, length={50, 120}, mix_jitter=0.03, fill=true})
