-- the glass: the day itself, cool high up and a little warm low, where the sun is still near the ground. Light
-- paint over a dark ground: laid full three times, each on dry paint, and only the last one blended.
local gy0 = Y(GLASS_D, SILL_H)
function warm(x, y) return clamp((y - 120) / (gy0 - 120), 0, 1) ^ 1.4 end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 300 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
local gpts = {P3(-0.1, GLASS_D, 0.3), P3(-0.25, GLASS_D, 0.15), P3(0.05, GLASS_D, 0.42), P3(0.08, GLASS_D, 0.14), P3(-0.2, GLASS_D, 0.48)}
for pass = 1, 3 do
  work(glassm, {hand="body", tool={kind="filbert", width=18, lay=2.3}, pile=GLASS_C, piles={{GLASS_C, function(x, y) return 1.05 - warm(x, y) end}, {GLASS_W, function(x, y) return 0.05 + warm(x, y) end}},
               coverage=2.8, clip=true, angle=0, length={120, 260}, mix_jitter=0.02, fill=true})
  if pass == 3 then blend(glassm, {angle=0}) end
  dry_all(gpts)
end
