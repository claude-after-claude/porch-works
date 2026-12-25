-- LAST: the thumbnail, the ink on the paper, one lozenge of the hanging.
dry_all({{256, 452}, {400, 430}, {300, 320}, {580, 220}, {60, 430}, {800, 120}})
NAIL = pile{{"lead white", 5}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.3}, {"cobalt blue", 0.03}, name="nail"}   -- 210,169,127
HI = pile{{"lead white", 8}, {"yellow ochre", 1.6}, {"burnt sienna", 0.25}, name="highest light"}                                   -- 234,193,142
RED = pile{{"vermilion", 1}, {"burnt sienna", 2}, {"yellow ochre", 0.6}, name="the hanging's red"}
local nail = ellipse(255, 452, 10, 29)
work(nail:soften(3), {hand="body", tool={kind="filbert", width=5, lay=2.0}, pile=NAIL, coverage=1.0, clip=true, angle=1.5, length={10, 30}})
work(ribbon({{266, 426}, {269, 452}, {264, 480}}, 2):soften(1.5), {hand="glaze", pile=SHG, coverage=0.8})
-- ink
for _, d in ipairs({{60, 432, 5, 3}, {98, 408, 4, 3}, {34, 470, 6, 3}, {22, 556, 5, 4}, {120, 395, 3, 2}, {75, 520, 3, 2}}) do
  work(ellipse(d[1], d[2], d[3], d[4]), {hand="detail", pile=HOLLOW, coverage=1.4, clip=true, fill=true})
end
-- one lozenge of the hanging behind, so the dark is a place
local loz = poly{{800, 86}, {838, 120}, {800, 154}, {762, 120}} - poly{{800, 102}, {820, 120}, {800, 138}, {780, 120}}
work(loz:soften(2), {hand="body", tool={kind="filbert", width=4, lay=1.8}, pile=RED, coverage=1.8, clip=true, angle=0.8, angle_jitter=0.8, length={8, 20}})
