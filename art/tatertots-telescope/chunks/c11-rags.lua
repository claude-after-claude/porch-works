-- The smudge went on as chalk hatching and the wipes barely touched it. It is still open: a rag over all of it, twice,
-- until it is a film in the weave and not a drawing. And the patch reads as a bush: a thin dark veil over its hatching,
-- wiped while wet, keeping off the two lamps and their clocks.
print("smudge is " .. drying(mx, my))
thumb2 = rag{width=44}
thumb2:wipe(smear:grow(18), {pressure=0.6, passes=2, angle=sx * sy * -0.8, refold=0.5})
mid_thin = pile{{"Prussian blue", 1}, {"raw umber", 1.1}, {"lead white", 0.2}, {"bone black", 0.4}, thinner=0.4, name="mid_thin"}
keep = everywhere()
for _, l in ipairs{trial, other} do
  local cx, cy, r = clock_at(l)
  keep = keep - ellipse(l.x, l.y, 13 * l.s, 14 * l.s) - ellipse(cx, cy, r + 3, r + 3)
end
bush = ellipse(538, 786, 92, 80) * keep
work(bush, {hand="glaze", tool={kind="filbert", width=16}, pile=mid_thin, coverage=1.5, clip=keep, edge="lost", angle=0.4, angle_jitter=0.5, length={30, 70}})
soft = rag{width=40}
soft:wipe(bush, {pressure=0.3, passes=1, angle=0.5})
