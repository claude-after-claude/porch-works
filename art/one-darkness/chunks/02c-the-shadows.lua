-- what stands in the candle's way takes its light off the floor: under the stool (the flame is above its seat), behind
-- the easel's legs and the jar, and the coat's, thrown to the right, which begins a step away from the hem: nothing
-- reaches from the coat down to the floor. Two flat tones, the deep and the half; not softened.
clear(); dry_all(AT["floor"])
SHF = shadow_part("floor")
if SHF then masses("sh_floor", SHF, {w=6, angle=board_angle, jitter=0.05, length={14, 40}, mj=0.02, over=FIG, at=AT["sh_floor"]}) end
-- a third coat on the deep of them (after two, specks of the lit floor came through)
if SHF then
  local m = MS["sh_floor"][1]; if MS["sh_floor"][2] then m = m - MS["sh_floor"][2]:grow(0.6) end
  lay(m, SHF[1], {w=6, angle=board_angle, jitter=0.05, length={14, 40}, passes=1, at=AT["sh_floor"]})
end
