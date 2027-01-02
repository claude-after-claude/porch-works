-- They read as pairs of eyes: a yellow dot and a white dot the same size, and no light coming off the lamp. A trial on
-- the nearest steady pair before doing it to all: tone the clock down into the lamp's light, give the lamp a bloom.
tan   = pile{{"raw umber", 1}, {"yellow ochre", 1.2}, {"lead white", 0.5}, medium=0.5, name="tan"}
bloom = pile{{"Naples yellow", 2}, {"orange chrome", 0.7}, {"Indian yellow", 0.5}, thinner=0.35, name="bloom"}
hot   = pile{{"lead white", 3}, {"lead-tin yellow", 1}, name="hot"}
function relight(l)
  local s = l.s
  local cx, cy, r = clock_at(l)
  local t = brush("round", 2.3 * r); t:load(tan, 0.45)
  t:touch(cx, cy, {pressure=0.9, twist=0.6})
  local b = brush("round", 64 * s); b:load(bloom, 0.35)
  b:touch(l.x, l.y + 1 * s, {pressure=1, twist=0.5})
  local b2 = brush("round", 34 * s); b2:load(bloom, 0.6)
  b2:touch(l.x, l.y, {pressure=1, twist=0.5})
  local c = brush{kind="round", width=11 * s, lay=3}; c:load(lamp, 1)
  c:touch(l.x, l.y, {pressure=0.9, drag={0, 5 * s}})
  local h = brush{kind="round", width=5 * s, lay=3}; h:load(hot, 1)
  h:touch(l.x, l.y + 1 * s, {pressure=0.8})
end
trial = nil
for _, l in ipairs(lights) do if l.kind == "steady" and l.x > 380 and l.x < 620 and l.y > 700 and l.y < 860 then trial = l end end
relight(trial); trial.done = true
print(trial.x, trial.y, trial.s)
