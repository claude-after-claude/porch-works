dry_all({{200, 1000}, {150, 1200}})
-- the stack: its shadow toward me, its near side, the top sheet
stack_sh = poly{PAGE(-0.105, -0.148, 0), PAGE(0.105, -0.148, 0), PAGE(0.093, -0.176, 0), PAGE(-0.117, -0.176, 0)} * NH
lay(stack_sh, SH_TABLE, {w=6, at={{PAGE(0, -0.16, 0)[1], PAGE(0, -0.16, 0)[2]}}})
lay(stack_side * NH, EDGE, {w=5, at={{PAGE(-0.05, -0.148, 0.01)[1], PAGE(-0.05, -0.148, 0.01)[2]}}})
lay(sheetm * NH, PAPER, {w=10, angle=0.1, at={{PAGE(-0.06, 0.0, STACK_H)[1], PAGE(-0.06, 0.0, STACK_H)[2]}}})
-- THE SHADOW OF MY HAND, toward me and to the left, away from the hall's light. It stands off the page a little:
-- the hand has been lifted.
local shp = SHADM * sheetm * NH
local sht = SHADM * (-sheetm) * (-stack_side) * NH * tablem
lay(shp, SH_PAPER, {w=6, angle=0.6, length={20, 60}, at={{PAGE(0.03, -0.05, STACK_H)[1], PAGE(0.03, -0.05, STACK_H)[2]}}})
lay(sht, SH_TABLE, {w=6, angle=0.6, length={20, 60}, at={{PAGE(0.14, -0.1, 0)[1], PAGE(0.14, -0.1, 0)[2]}}})
blend((SHADM:grow(4) - SHADM:shrink(4)) * NH * (tablem), {angle=0.6})
