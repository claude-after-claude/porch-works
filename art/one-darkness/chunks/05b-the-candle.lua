-- the candlestick, and the candle: wax lets the flame's light into it, so it is lightest at the top and fails downward
clear(); dry_all(AT["stool"])
if MSC["stick"] then masses("stick", PL["stick"], {w=1.6, angle=UP, jitter=0.1, length={4, 10}, at=AT["stick"]}) end
if MSC["jarbrush"] then masses("jarbrush", PL["jarbrush"], {w=1.2, angle=UP, jitter=0.1, length={5, 14}, at=AT["jarbrush"]}) end
WAX1 = ladder("canvas3", 1.0, "wax, by the flame"); WAX0 = ladder("canvas3", 0.45, "wax, lower down")
local fy = PT["flame"][2]; local wh = 0.20 * PT["flame_scale"]
lay(MSO["wax"]:grow(0.3), WAX0, {w=1.6, angle=UP, length={5, 14}, piles={{WAX1, function(x, y) return clamp(1 - (y - fy) / wh, 0, 1) end}, {WAX0, function(x, y) return clamp((y - fy) / wh, 0, 1) end}}, at=AT["wax"]})
