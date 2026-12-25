-- the wall, in its own shade: one quiet grey-blue that deepens toward the right (the one slow gradation), the door
-- an opening darker than all of it, and in the door the lamp nobody put out
WALLP = pile{{"lead white", 3}, {"bone black", 1.2}, {"cobalt blue", 0.2}, {"raw umber", 0.5}, name="wall"}
WALLD = pile{{"lead white", 1.6}, {"bone black", 1.4}, {"cobalt blue", 0.25}, {"raw umber", 0.5}, name="wall, deeper"}
for pass = 1, 2 do
  work(wallm, {hand="body", tool={kind="filbert", width=16, lay=2.2}, pile=WALLP, piles={{WALLP, function(x, y) return 1.05 - x / 1000 end}, {WALLD, function(x, y) return 0.05 + x / 1000 end}},
               coverage=2.6, clip=true, angle=0, angle_jitter=0.05, length={90, 220}, mix_jitter=0.05, fill=true})
  dry_all({{200, 60}, {800, 60}, {500, 120}})
end
