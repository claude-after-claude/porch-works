-- THE HATCH to the basement, open, its lid lying beside it and the top of a ladder standing out of it.
palette{scrape={TREAD_L, RISER, JOIST, FLANK2, TIMBER_D}}
CAB_F = pile{{"raw umber", 2.2}, {"burnt sienna", 0.8}, {"yellow ochre", 0.8}, {"bone black", 0.5}, {"lead white", 0.4}, name="cabinet, its faces"}
SHADE = pile{{"lead white", 8}, {"Naples yellow", 1.6}, {"yellow ochre", 0.5}, name="the lamp's shade, lit"}
lay(G("hall/hatch"), GAP, {passes=2, w=8, angle=BOARD, at={GAT["hall/hatch"]}})
-- (neon: in the first build the hatch and its lid read as two mats side by side.) The lid is the lightest wood on the
-- floor, three planks with two battens across and an iron ring; the hatch has a rim of the same wood round the dark.
LID = pile{{"lead white", 3.4}, {"raw umber", 1.3}, {"yellow ochre", 1.1}, {"burnt sienna", 0.3}, {"bone black", 0.15}, name="the hatch's lid"}
lay(G("hall/hatch-lid"), LID, {passes=2, w=8, angle=BOARD, jitter=0.03, length={40, 120}, mj=0.12, at={GAT["hall/hatch-lid"]}})
dry_all({GAT["hall/hatch-lid"], GAT["hall/hatch"]})
local seams = ribbon({P(6.27, 1.57), P(6.27, 2.83)}, 1.2) + ribbon({P(6.58, 1.57), P(6.58, 2.83)}, 1.2)
local battens = poly{P(5.97, 1.75), P(6.88, 1.75), P(6.88, 1.87), P(5.97, 1.87)} + poly{P(5.97, 2.53), P(6.88, 2.53), P(6.88, 2.65), P(5.97, 2.65)}
lay(battens, TREAD_D, {passes=2, w=3, angle=0, jitter=0.02, length={30, 90}, at={P(6.4, 1.81)}})
lay(seams - battens, CAB_F, {passes=2, w=1.5, angle=BOARD, jitter=0.02, length={20, 60}, at={P(6.27, 2.2)}})
local rc = P(6.42, 2.2)
lay(ellipse(rc[1], rc[2], 7, 6.5) - ellipse(rc[1], rc[2], 4.4, 4), GAP, {passes=2, w=1.5, length={4, 10}, at={{rc[1] + 5.6, rc[2]}}})
-- the hatch's rim
local rim = G("hall/hatch") - poly{P(7.07, 1.57), P(7.88, 1.57), P(7.88, 2.83), P(7.07, 2.83)}
lay(rim, LID, {passes=2, w=2, angle=BOARD, jitter=0.03, length={20, 60}, piles={{LID, 1}, {TREAD_D, 0.6}}, at={P(7.035, 2.2)}})
-- the top of the ladder, standing out of the hatch
local lad_top, lad_side = nil, nil
for k in pairs(GP) do
  if k:match("^hall/ladder.*:top$") or k:match("^hall/ladder.*:s$") then lad_top = lad_top and (lad_top + G(k)) or G(k) end
  if k:match("^hall/ladder.*:e$") then lad_side = lad_side and (lad_side + G(k)) or G(k) end
end
lay(lad_top, TREAD_D, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["hall/ladder-rail0:s"]}})
if lad_side then lay(lad_side, CAB_F, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["hall/ladder-rail1:e"]}}) end
