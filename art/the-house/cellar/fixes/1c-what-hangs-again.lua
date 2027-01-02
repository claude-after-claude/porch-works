-- what hangs on the last hooks (a film's poster, two pictures, two tags) went on wet into wet and was a smear. The
-- hooks there are nine centimetres apart and the things are twenty wide, so they overlap like coats: each now goes on
-- over the one before, on dry paint.
palette{scrape={CAT_L, CAT_SH, EYE}}
HOOK = pile{{"bone black", 3}, {"raw umber", 1}, name="a hook"}
PAPER_H = pile{{"lead white", 2.2}, {"yellow ochre", 0.3}, {"raw umber", 0.7}, {"bone black", 0.2}, name="paper on a hook"}
REDP = pile{{"vermilion", 0.5}, {"raw umber", 1.6}, {"bone black", 0.3}, {"lead white", 0.4}, name="the red in a picture on a hook"}
ORANGE = pile{{"yellow ochre", 0.9}, {"raw umber", 1.4}, {"vermilion", 0.2}, {"lead white", 0.5}, name="an orange in a picture on a hook"}
local function hung(i, w, z1, z0, dy) local y = hook_y(i) + (dy or 0)
  return poly{P(5, y - w / 2, z1), P(5, y + w / 2, z1), P(5, y + w / 2, z0), P(5, y - w / 2, z0)} end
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
