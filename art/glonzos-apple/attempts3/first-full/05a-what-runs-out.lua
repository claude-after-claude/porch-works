-- WHAT RUNS OUT OF IT: one brown thread from the older socket down the cheek, and a bead at its end.
JUICE = pile{{"burnt sienna", 1.2}, {"raw umber", 1.4}, {"yellow ochre", 0.5}, {"bone black", 0.3}, name="juice", medium=0.5}
local sx, sy = centroid(P_SOCKET_R)
local run = {{sx + 14, sy + 50}, {sx + 17, sy + 78}, {sx + 14, sy + 108}, {sx + 18, sy + 136}}
local thread = ribbon(run, {3.4, 2.6, 2.2, 3}):soften(1.2)
work(thread, {hand="glaze", pile=JUICE, coverage=1.0, angle=UP})
dry_all{run[2]}
local bead = ellipse(run[4][1], run[4][2] + 3, 3.6, 5)
lay(bead, FL_BRD, {w=3, angle=UP, length={4, 8}, cov=3, passes=2, at={run[4]}})
local g = brush{kind="round", width=2.2, lay=2.6}; g:reload(MOULD, 0.8); g:gesture({{run[4][1] - 1.2, run[4][2] + 0.5, 0.6}, {run[4][1] - 1.4, run[4][2] + 3, 0.5}}, {})
