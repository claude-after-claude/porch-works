-- The blade rides the weave and lifts almost nothing: thin paint sits down in the cloth. A narrow fold of
-- rag gets into the weave. One branch first, to see.
local r = rag{width=10}
r:wipe({{538, 522}, {596, 424}, {680, 382}, {722, 394}}, {pressure={1.0, 0.9}})
r:refold()
r:wipe({{538, 522}, {596, 424}, {680, 382}, {722, 394}}, {pressure={1.0, 0.9}})
print(r.load)
