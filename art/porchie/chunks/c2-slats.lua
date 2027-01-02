-- It read as a table with a frame behind it. Slats between the two back rails make it a bench.
-- They cross the bottom of the lit glass, so: wait until that is dry, then a dark with a little oil in it,
-- laid densely (what the coals taught: stiff black will not cover wet light).
wait(6 * 24 * 60)
print(drying(640, 545), drying(640, 566))
SLATS = rect(578, 530, 14, 42) + rect(634, 530, 14, 42) + rect(766, 530, 14, 42) + rect(822, 530, 14, 42)
slat_dark = pile{{"bone black", 2}, {"raw umber", 1.5}, {"Prussian blue", 0.4}, medium=0.25, name="slat_dark"}
work(SLATS, {hand="body", tool="flat 7", pile=slat_dark, angle=1.57, coverage=3.2, fill=true, clip=true})
