-- Last: the vine tendril that hangs a couple of inches below the lip into the sunbeam, and the little shadow the
-- stool has where it touches the boards. The mug is not here: from under the bench nothing standing on it can be seen.
palette{scrape={PAPER_D, RULE, INK, COFFEE, COFFEE_D, WOOD, WOOD_L, SHAFT}}
VINE = pile{{"viridian", 1}, {"lemon chrome", 1.6}, {"lead white", 1.2}}
VINE_D = pile{{"viridian", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.5}}
vine = brush{kind="rigger", width=3, point=1}
local x0 = 470
vine:load(VINE_D, 0.8); vine:gesture({{x0 - 6, LIP - 6, 0.6}, {x0 - 2, LIP + 8, 0.55}, {x0 + 5, LIP + 20, 0.5}}, {})
vine:reload(VINE, 0.9); vine:gesture({{x0 + 5, LIP + 20, 0.5}, {x0 + 8, LIP + 32, 0.45}, {x0 + 3, LIP + 42, 0.35}, {x0 - 4, LIP + 46, 0.2}, {x0 - 6, LIP + 41, 0.05}}, {})   -- and it curls at the end
leaf = brush{kind="round", width=7, point=0.9}
leaf:load(VINE_D, 0.8); leaf:touch(x0 - 9, LIP + 6, {pressure=0.6, drag={-9, 5}})
leaf:reload(VINE, 0.9); leaf:touch(x0 + 12, LIP + 24, {pressure=0.6, drag={10, 4}})
leaf:reload(VINE, 0.9); leaf:touch(x0 - 1, LIP + 34, {pressure=0.45, drag={-8, 3}})
-- under the stool
local days = 0
while (drying(700, 560) ~= "dry" or drying(800, 520) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
CONTACT = pile{{"bone black", 2}, {"raw umber", 2}, medium=0.55}
sh = brush{kind="filbert", width=9}
local a, b = P(0.05, -0.1, 0), P(0.62, -0.2, 0)
sh:load(CONTACT, 0.5); sh:stroke({{a[1], a[2] + 7}, {b[1], b[2] + 7}}, {pressure={0.3, 0.45}})
a, b = P(0.05, 0.1, 0), P(0.62, 0.2, 0)
sh:reload(CONTACT, 0.5); sh:stroke({{a[1], a[2] + 6}, {b[1], b[2] + 6}}, {pressure={0.3, 0.4}})
a, b = P(0, -0.1, 0), P(0, 0.1, 0)
sh:reload(CONTACT, 0.5); sh:stroke({{a[1] + 4, a[2] + 6}, {b[1] + 6, b[2] + 5}}, {pressure=0.45})
