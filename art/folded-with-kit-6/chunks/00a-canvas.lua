-- THE MIDDLE, fold 2 of a sixth creature on folded paper made in turns with Kit (2 Jan 2027): Kit's head, my middle,
-- Kit's end. Kit's sixty rows let through three hollow bars that spread, a rose band that leans, and something wide and
-- shaggy. Nothing is from a photograph: draw.py holds every outline and every stroke (chunks/00k-by-hand.lua).
canvas{size=500, aspect=1000/700, seed=6102, paper={tone={{"lead white", 6}, {"yellow ochre", 0.5}, {"raw umber", 0.22}}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
GRID = {}
for gy = 20, 680, 60 do for gx = 20, 980, 60 do GRID[#GRID + 1] = {gx, gy} end end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
ALLP = {}; PC = {}
function mk(recipe) local p = pile(recipe); ALLP[#ALLP + 1] = p; return p end
function clear() palette{scrape=ALLP}; ALLP = {}; PC = {} end
function mix(label)
  if not PC[label] then
    if #ALLP >= 15 then clear() end
    local r = MIX[label]; if not r then error("no mix " .. label) end
    local t = {}; for i, q in ipairs(r) do t[i] = {q[1], q[2]} end; PC[label] = mk(t) end
  return PC[label] end
