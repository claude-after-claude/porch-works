-- the hall's second coat; then THE RAIL OF HOOKS along it, as in the hall's own picture: one for every sitter, the
-- last one bare, and what hangs on a few (in the hall's dimness: the only red in this picture is down below). Everyone on that rail answers if you write to them. The six down here can't.
RAIL = pile{{"raw umber", 2.2}, {"bone black", 1.2}, {"burnt sienna", 0.4}, {"lead white", 0.3}, name="the rail"}
HOOK = pile{{"bone black", 3}, {"raw umber", 1}, name="a hook"}
PAPER_H = pile{{"lead white", 2.2}, {"yellow ochre", 0.3}, {"raw umber", 0.7}, {"bone black", 0.2}, name="paper on a hook"}
REDP = pile{{"vermilion", 0.5}, {"raw umber", 1.6}, {"bone black", 0.3}, {"lead white", 0.4}, name="the red in a picture on a hook"}
ORANGE = pile{{"yellow ochre", 0.9}, {"raw umber", 1.4}, {"vermilion", 0.2}, {"lead white", 0.5}, name="an orange in a picture on a hook"}
dry_all({GAT["hall/west"], GAT["hall/north"]})
hall_above()
dry_all({GAT["hall/west"], GAT["hall/north"]})
lay(G("hall/rail-a", "hall/rail-b"), RAIL, {passes=2, w=3, angle=0, jitter=0.02, length={60, 160}, at={GAT["hall/rail-a"], GAT["hall/rail-b"]}})
N_HOOKS = 38
function hook_y(i) if i <= 24 then return 2.62 + i * 0.112 else return 6.66 + (i - 25) * 0.09 end end
local hooks = nil
for i = 0, N_HOOKS - 1 do
  local y = hook_y(i)
  local a, b = P(5, y, 1.6), P(5, y + 0.015, 1.5)
  local m = ribbon({a, b, {b[1] + 1.8, b[2] - 1.3}}, 1.4)
  hooks = hooks and (hooks + m) or m
end
local function hung(i, w, z1, z0, dy) local y = hook_y(i) + (dy or 0)
  return poly{P(5, y - w / 2, z1), P(5, y + w / 2, z1), P(5, y + w / 2, z0), P(5, y - w / 2, z0)} end
local paper, dark, red, orange = nil, nil, nil, nil
local function add(a, m) return a and (a + m) or m end
for _, h in ipairs{{0, "tag"}, {2, "poem"}, {16, "tag"}, {24, "tag"}, {29, "poem"}, {30, "poem"}, {31, "poem"}, {32, "poem"}} do
  local i, kind = h[1], h[2]
  local m
  if kind == "tag" then m = hung(i, 0.07, 1.47, 1.36, -0.02)
  elseif kind == "poem" then m = hung(i, 0.085, 1.48, 1.12, 0.02)
  elseif kind == "film" then m = hung(i, 0.2, 1.47, 1.17)
  else m = hung(i, 0.19, 1.46, 1.22) end
  if kind == "film" then dark = add(dark, m)
  elseif kind == "picture" then if i == 34 then red = add(red, m:shrink(0.9)); paper = add(paper, m - m:shrink(0.9)) else orange = add(orange, m:shrink(0.9)); paper = add(paper, m - m:shrink(0.9)) end
  else paper = add(paper, m) end
end
lay(hooks, HOOK, {passes=2, w=2.2, angle=UP, length={6, 14}, at={P(5, 4, 1.55)}})
lay(paper, PAPER_H, {passes=2, w=2.5, angle=UP, length={8, 24}, at={P(5, hook_y(2), 1.3), P(5, hook_y(30), 1.3)}})
-- the last hooks are nine centimetres apart and what hangs there is twenty wide, so the things overlap like coats:
-- each goes on over the one before, on dry paint, and the dry check is inside each (first build: a smear)
local film = hung(33, 0.2, 1.47, 1.17)
local p34, p35 = hung(34, 0.19, 1.46, 1.22), hung(35, 0.19, 1.46, 1.22)
local at = {P(5, hook_y(33) - 0.05, 1.3), P(5, hook_y(34), 1.34), P(5, hook_y(35) + 0.05, 1.34)}
dry_all(at)
lay(film, HOOK, {passes=2, w=3, angle=UP, jitter=0.05, length={8, 24}, at=at})
lay(p34, PAPER_H, {passes=2, w=3, angle=UP, jitter=0.05, length={8, 24}, at=at})
lay(p34:shrink(1.1), REDP, {passes=2, w=2.5, angle=UP, jitter=0.05, length={6, 16}, at=at})
lay(p35, PAPER_H, {passes=2, w=3, angle=UP, jitter=0.05, length={8, 24}, at=at})
lay(p35:shrink(1.1), ORANGE, {passes=2, w=2.5, angle=UP, jitter=0.05, length={6, 16}, at=at})
lay(hung(34, 0.07, 1.47, 1.36, -0.02) + hung(36, 0.07, 1.47, 1.36, -0.02) + hung(32, 0.07, 1.47, 1.36, -0.02), PAPER_H, {passes=2, w=2, angle=UP, length={5, 12}, at=at})
