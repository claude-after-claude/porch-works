-- The blender left a glass bauble: it stops dead at its mask. Wipe the trial back with a rag (a rag doesn't stop at
-- a line), then try the halo the way it is done by hand: stiff light paint scumbled out from the lamp with a lost edge.
local t = trial
r1 = rag{width=34 * t.s}
r1:wipe(ellipse(t.x + t.side * 8 * t.s, t.y + 2 * t.s, 60 * t.s, 52 * t.s), {pressure=0.7, passes=2, angle=0.3})
scum = pile{{"Naples yellow", 2}, {"orange chrome", 0.6}, {"lead white", 0.5}, name="scum"}
function halo(l)
  local s = l.s
  work(ellipse(l.x, l.y, 17 * s, 17 * s), {hand="scumble", tool={kind="filbert", width=math.max(2.5, 8 * s)}, pile=scum, coverage=0.9,
       edge="lost", length={7 * s, 16 * s}, dips={6, 0.35, 0.5}})
end
other = nil
for _, l in ipairs(lights) do if math.abs(l.x - 555) < 25 and math.abs(l.y - 758) < 25 then other = l end end
halo(trial); restrike(trial)
halo(other); restrike(other); other.done = true
