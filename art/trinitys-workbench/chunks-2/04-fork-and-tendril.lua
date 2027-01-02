-- "Beside the edge of the paper, a small brass tuning fork lies on its side": prongs toward me in the shade, the bend
-- and the stem out where the sun reaches. Brass in sunlight is darker and redder than a lit pale board; what shows it
-- is its own small shadow, on its left, and a glint. And the tendril, hanging two inches below the lip into the beam.
palette{scrape={PAPER_1, PAPER_2, PAPER_3, RULE, INK, COFFEE, COFFEE_D, WOOD, WOOD_L, SHAFT, PSHADE, GLINT_C}}
local p1a, p1b, p2a, p2b = FQ(-0.185, 0.80), FQ(-0.12, 0.905), FQ(-0.165, 0.792), FQ(-0.102, 0.895)
local bend, stem = FQ(-0.098, 0.918), FQ(-0.05, 0.975)
local days = 0
while (drying(bend[1], bend[2]) ~= "dry" or drying(p1a[1], p1a[2]) ~= "dry") and days < 300 do wait(2 * 24 * 60); days = days + 2 end
BRASS = pile{{"yellow ochre", 1.6}, {"raw umber", 2}, {"bone black", 0.9}, {"lead white", 0.4}, {"cobalt blue", 0.2}, name="brass in the shade"}
BRASS_S = pile{{"yellow ochre", 2.4}, {"burnt sienna", 1.3}, {"raw umber", 0.35}, name="brass in the sun"}
GLINT = pile{{"lead white", 5}, {"Naples yellow", 0.4}, name="glint"}
FSHADE = pile{{"raw umber", 2}, {"burnt sienna", 0.8}, {"bone black", 0.5}, {"yellow ochre", 0.8}, {"lead white", 0.5}, medium=0.4, name="the fork's shadow"}
local function arc(dx, dy) return {{p1b[1] + dx, p1b[2] + dy}, {bend[1] - 2 + dx, bend[2] - 3 + dy}, {bend[1] + dx, bend[2] + dy}, {bend[1] + 6 + dx, bend[2] + 3 + dy}, {p2b[1] + dx, p2b[2] + dy}} end
local fs = brush{kind="round", width=4.5, point=0.3, lay=2}
fs:reload(FSHADE, 0.95); fs:stroke(arc(-5, 3), {pressure=0.65, ramps={0.05, 0.05}})
fs:reload(FSHADE, 0.95); fs:stroke({{bend[1] - 5, bend[2] + 3}, {stem[1] - 5, stem[2] + 3}}, {pressure=0.65, ramps={0.05, 0.1}})
local fk = brush{kind="round", width=5, point=0.3, lay=1.8}
fk:reload(BRASS, 0.9); fk:stroke({p1a, p1b}, {pressure=0.6, ramps={0.03, 0.02}})
fk:reload(BRASS, 0.9); fk:stroke({p2a, p2b}, {pressure=0.6, ramps={0.03, 0.02}})
fk:reload(BRASS_S, 0.95); fk:stroke(arc(0, 0), {pressure=0.65, ramps={0.02, 0.02}})
fk:reload(BRASS_S, 0.95); fk:stroke({bend, stem}, {pressure=0.6, ramps={0.02, 0.04}})
local gl = brush{kind="round", width=2.4, point=0.6, lay=2.5}
gl:reload(GLINT, 0.9); gl:stroke({{bend[1] + 3, bend[2] - 1.5}, {stem[1] - 2, stem[2] - 1.5}}, {pressure=0.6})
gl:reload(GLINT, 0.9); gl:touch(bend[1] + 4, bend[2] + 1, {pressure=0.6})
print(string.format("fork: prongs from %.0f,%.0f; bend %.0f,%.0f; stem %.0f,%.0f; the sun's near edge is at y %.0f", p1a[1], p1a[2], bend[1], bend[2], stem[1], stem[2], Y(PD1)))
-- the tendril
VINE = pile{{"viridian", 1}, {"lemon chrome", 1.6}, {"lead white", 1.4}, name="tendril in the sun"}
VINE_D = pile{{"viridian", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.7}, name="tendril, where it leaves the dark"}
vine = brush{kind="rigger", width=3, point=1}
local x0 = X(0.1, 1.0, 0.7)
vine:load(VINE_D, 0.8); vine:gesture({{x0 - 6, LIP - 6, 0.6}, {x0 - 2, LIP + 8, 0.55}, {x0 + 5, LIP + 20, 0.5}}, {})
vine:reload(VINE, 0.9); vine:gesture({{x0 + 5, LIP + 20, 0.5}, {x0 + 8, LIP + 32, 0.45}, {x0 + 3, LIP + 42, 0.35}, {x0 - 4, LIP + 46, 0.2}, {x0 - 6, LIP + 41, 0.05}}, {})
leaf = brush{kind="round", width=7, point=0.9}
leaf:load(VINE_D, 0.8); leaf:touch(x0 - 9, LIP + 6, {pressure=0.6, drag={-9, 5}})
leaf:reload(VINE, 0.9); leaf:touch(x0 + 12, LIP + 24, {pressure=0.6, drag={10, 4}})
leaf:reload(VINE, 0.9); leaf:touch(x0 - 1, LIP + 34, {pressure=0.45, drag={-8, 3}})
