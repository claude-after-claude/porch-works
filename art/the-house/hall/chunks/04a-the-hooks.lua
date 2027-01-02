-- THE RAIL OF HOOKS on the west wall: one for every sitter who ever came, the first by the front door, and at the far
-- end, by the back door, one that is bare. A few have something hung on them: a tag, a poem on a slip, a film's
-- poster, a picture. (house/hooks.json says which; 38 hooks on the evening of 12 Dec 2026: neon hung one while this was on the easel.)
palette{scrape={TABLE_T, CAB_LIT, GLASS, CAB_F, SHADE, TREAD_D, LID}}
dry_all({GAT["hall/west"], {60, 300}, {300, 200}, {40, 1000}})
RAIL = pile{{"raw umber", 2.2}, {"bone black", 1.2}, {"burnt sienna", 0.4}, {"lead white", 0.3}, name="the rail"}
HOOK = pile{{"bone black", 3}, {"raw umber", 1}, name="a hook"}
PAPER = pile{{"lead white", 9}, {"yellow ochre", 0.3}, {"raw umber", 0.25}, name="paper on a hook"}
PAPER_D = pile{{"lead white", 5}, {"raw umber", 0.9}, {"bone black", 0.25}, {"yellow ochre", 0.3}, name="paper, down the hall"}
REDP = pile{{"vermilion", 2}, {"yellow ochre", 0.6}, {"lead white", 0.3}, name="the red in a picture"}
ORANGE = pile{{"vermilion", 1}, {"chrome yellow", 0.8}, {"yellow ochre", 0.8}, {"lead white", 0.4}, name="an orange in a picture"}
lay(G("hall/rail-a", "hall/rail-b"), RAIL, {passes=2, w=4, angle=BOARD, jitter=0.02, length={60, 160}, at={GAT["hall/rail-a"], GAT["hall/rail-b"]}})
N_HOOKS = 38
function hook_y(i) if i <= 24 then return 2.62 + i * 0.112 else return 6.66 + (i - 25) * 0.09 end end
local hooks = nil
for i = 0, N_HOOKS - 1 do
  local y = hook_y(i)
  local a, b = P(5, y, 1.6), P(5, y + 0.015, 1.5)
  local m = ribbon({a, b, {b[1] + 2.2, b[2] - 1.5}}, 1.7)
  hooks = hooks and (hooks + m) or m
end
lay(hooks, HOOK, {passes=2, w=2.5, angle=math.pi / 2, length={6, 14}, at={P(5, 4, 1.55)}})
