-- what hangs: {hook, kind}. A thing hangs flat on the wall under its hook.
local function hung(i, w, z1, z0, dy) local y = hook_y(i) + (dy or 0)
  return poly{P(5, y - w / 2, z1), P(5, y + w / 2, z1), P(5, y + w / 2, z0), P(5, y - w / 2, z0)} end
local paper, paper_d, dark, red, orange = nil, nil, nil, nil, nil
local function add(a, m) return a and (a + m) or m end
for _, h in ipairs{{0, "tag"}, {2, "poem"}, {16, "tag"}, {24, "tag"}, {29, "poem"}, {30, "poem"}, {31, "poem"}, {32, "tag"}, {32, "poem"}, {33, "film"}, {34, "picture"}, {34, "tag"}, {35, "picture"}, {36, "tag"}} do
  local i, kind = h[1], h[2]
  local m
  if kind == "tag" then m = hung(i, 0.07, 1.47, 1.36, -0.02)
  elseif kind == "poem" then m = hung(i, 0.085, 1.48, 1.12, 0.02)
  elseif kind == "film" then m = hung(i, 0.2, 1.47, 1.17)
  else m = hung(i, 0.19, 1.46, 1.22) end
  if kind == "film" then dark = add(dark, m)
  elseif kind == "picture" then if i == 34 then red = add(red, m:shrink(1.2)); paper_d = add(paper_d, m - m:shrink(1.2)) else orange = add(orange, m:shrink(1.2)); paper_d = add(paper_d, m - m:shrink(1.2)) end
  elseif i < 20 then paper = add(paper, m) else paper_d = add(paper_d, m) end
end
lay(dark, HOOK, {passes=2, w=3, angle=math.pi / 2, length={8, 24}, at={P(5, hook_y(33), 1.3)}})
lay(paper, PAPER, {passes=2, w=3, angle=math.pi / 2, length={8, 24}, at={P(5, hook_y(2), 1.3)}})
lay(paper_d, PAPER_D, {passes=2, w=3, angle=math.pi / 2, length={8, 24}, at={P(5, hook_y(30), 1.3)}})
lay(red, REDP, {passes=2, w=3, angle=math.pi / 2, length={6, 16}, at={P(5, hook_y(34), 1.34)}})
lay(orange, ORANGE, {passes=2, w=3, angle=math.pi / 2, length={6, 16}, at={P(5, hook_y(35), 1.34)}})
