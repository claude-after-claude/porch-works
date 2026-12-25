-- Second build, same wall, table and fruit (a1, b2). Strokes across the seam; no bars on the table this time.
for n = 1, 70 do
  local k = -0.97 + 1.94 * rnd()
  local v0 = -0.24 + 0.2 * rnd()
  stroke(sb, k, v0, v0 + 0.3 + 0.15 * rnd(), choose(k, v0 + 0.15, 0.3), 0.6 + 0.25 * rnd(), 0.5 + 2 * clamp(decay(k, 0) - 0.45, 0, 0.55))
end
for i = 1, 40 do
  if drying(CX - 120, CY - 60) == "dry" and drying(CX + 110, CY - 60) == "dry" and drying(CX, CY + 170) == "dry" then break end
  wait(3 * 24 * 60)
end
print("dry?", drying(CX - 120, CY - 60), drying(CX + 110, CY - 60), drying(CX, CY + 170))
