-- and off the walls and the ceiling: the canvas's shadow, the coat's, far larger than the coat
clear(); dry_all(AT["walle"]); dry_all(AT["walln"])
for _, P in ipairs({"walle", "walln", "wallw", "ceiling"}) do
  if PLN[P] then
    local S = shadow_part(P)
    if S then masses("sh_" .. P, S, {w=8, angle=UP, jitter=0.3, length={12, 32}, mj=0.02, over=FIG, at=AT["sh_" .. P]}) end
  end
end
