-- Three things wrong at first sight: the cheek bite's dark spilled outside the fruit as a blob on the wall; the
-- wrinkles came out as two ladders; the pips didn't read.
-- (The blob: I patched the wall with a rectangle, then patched the patch with a lighter one. Both showed. The cure
-- was upstream, in c4: the bite's dark never leaves the fruit. This canvas is a replay without either patch.)
for n = 1, 34 do   -- the ladders go back under skin
  local k = 0.24 + 0.70 * rnd()
  local v0 = -0.74 + 0.12 * rnd()
  stroke(sb, k, v0, v0 + 0.2 + 0.1 * rnd(), choose(k, v0 + 0.1, 0.3), 0.7, 1.2)
end
for n = 1, 34 do
  local k = 0.60 + 0.37 * rnd()
  local v0 = 0.06 + 0.3 * rnd()
  stroke(sb, k, v0, v0 + 0.16 + 0.1 * rnd(), choose(k, v0 + 0.1, 0.3), 0.7, 1.6)
end
-- a few folds, none parallel, each running toward the tear
function fold(pts, p, press)
  local o = {}
  for i, q in ipairs(pts) do local x, y = at(q[1], q[2]); o[i] = {x, y, press * (q[3] or 1)} end
  tm:reload(p, 1); tm:gesture(o, {wobble=1.6})
end
fold({{0.30, -0.66, 0.4}, {0.52, -0.58}, {0.80, -0.62, 0.5}}, br_d, 0.6)
fold({{0.50, -0.52, 0.4}, {0.74, -0.47}, {0.93, -0.36, 0.5}}, br_d, 0.55)
fold({{0.66, 0.10, 0.4}, {0.82, 0.22}, {0.86, 0.40, 0.6}, {0.76, 0.52, 0.4}}, br_d, 0.65)
fold({{0.92, 0.14, 0.4}, {0.93, 0.30}, {0.84, 0.47, 0.5}}, br_d, 0.55)
fold({{0.58, 0.24, 0.3}, {0.70, 0.36}, {0.70, 0.50, 0.5}}, br_l, 0.45)
-- the pips
for _, s in ipairs{-1, 1} do
  local x0, y0 = at(-0.03 + s * 0.02, 0.135); local x1, y1 = at(-0.03 + s * 0.052, 0.255)
  for r = 1, 2 do tt:reload(deep, 1); tt:gesture({{x0, y0, 0.4}, {(x0 + x1) / 2 + s * 2, (y0 + y1) / 2 + 3, 0.95}, {x1, y1, 1.0}}, {wobble=0.1}) end
  tm:reload(glint, 1); tm:touch(x1 - s * 3, y1 - 12, {pressure=0.35})
end
