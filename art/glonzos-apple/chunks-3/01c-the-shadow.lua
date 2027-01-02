-- THE FRUIT'S SHADOW on the table: a soft shape, glazed twice, and once more close under the fruit.
SHADOW = pile{{"bone black", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.3}, medium=0.45, name="the shadow"}
local far = ellipse(CBX + 215, CBY + 8, 420, 44):soften(70) * rect(0, TABLE_Y + 2, 1000, H)
local near = ellipse(CBX - 50, CBY - 2, 240, 26):soften(16) * rect(0, TABLE_Y + 2, 1000, H)
work((far + near) * NOFRUIT, {hand="glaze", pile=SHADOW, coverage=1.0, angle=0.02})
dry_all{{700, 900}, {560, 880}}
work((far + near) * NOFRUIT, {hand="glaze", pile=SHADOW, coverage=1.0, angle=0.02})
dry_all{{700, 900}, {560, 880}}
work((ellipse(CBX + 60, CBY + 4, 250, 30):soften(26) + near) * NOFRUIT, {hand="glaze", pile=SHADOW, coverage=1.0, angle=0.02})
dry_all{{700, 900}, {560, 880}}
