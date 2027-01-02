-- THE FENCES: boards, none quite the same height. The north one faces us and the sun glances along it; the west one
-- faces the sun and is the lightest wood in the picture.
FN_A = pile{{"lead white", 2.4}, {"yellow ochre", 1.5}, {"burnt sienna", 0.7}, {"raw umber", 0.9}, name="north fence"}
FN_B = pile{{"lead white", 2.4}, {"burnt sienna", 1.0}, {"yellow ochre", 1.0}, {"raw umber", 0.8}, name="north fence, pinker"}
FN_C = pile{{"lead white", 2.6}, {"raw umber", 1.4}, {"yellow ochre", 1.0}, {"bone black", 0.12}, name="north fence, greyer"}
FW_A = pile{{"lead white", 7}, {"yellow ochre", 1.6}, {"burnt sienna", 0.45}, {"raw umber", 0.2}, name="west fence, facing the sun"}
FW_B = pile{{"lead white", 7}, {"yellow ochre", 1.2}, {"burnt sienna", 0.7}, {"Naples yellow", 0.4}, name="west fence, pinker"}
fnm, fwm = G("yd/fence-n"), G("yd/fence-w")
function fences()
  lay(fnm, FN_A, {w=7, angle=UP, jitter=0.03, length={40, 110}, mj=0.1, piles={{FN_A, 1}, {FN_B, 0.8}, {FN_C, 0.7}}})
  lay(fwm, FW_A, {w=6, angle=UP, jitter=0.03, length={40, 110}, mj=0.08, piles={{FW_A, 1}, {FW_B, 0.8}}})
end
dry_all({GAT["ydfar/beyond"]})
far_land()
fences()
