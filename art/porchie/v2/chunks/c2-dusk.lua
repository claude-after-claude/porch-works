-- The light reached too far: the whole wall went lamp-brown and it stopped being dusk. While it is wet,
-- work the dark back into the wall away from the window, heaviest at the edges, kept inside the wall.
local function dwin(x, y)
  local dx = math.max(562 - x, 0, x - 860); local dy = math.max(232 - y, 0, y - 562)
  return math.sqrt(dx * dx + dy * dy)
end
local out = function(x, y) return clamp((dwin(x, y) - 70) / 150, 0, 1) ^ 1.2 end
dusk = pile{{"bone black", 1.5}, {"ultramarine blue", 1.6}, {"raw umber", 0.8}, {"lead white", 0.35}, turps=0.2, name="dusk"}
work(WALLM:times(out), {hand="body", pile=dusk, angle=0.02, angle_jitter=0.14, coverage=2.0, length={50, 140}, load_at=out, clip=WALLM, hug=false})
