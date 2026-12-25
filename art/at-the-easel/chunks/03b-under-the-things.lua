-- under the easel, the coat, the stool and the jar: a dark, so that no thread of ground shows between their parts
clear()
FIG_AT = {AT["coat"][1], AT["easel"][1], AT["stool"][1]}
lay(FIG:grow(0.4) - MSO["canvas"]:shrink(3), UNDER, {w=8, angle=UP, jitter=0.3, length={20, 60}, passes=1, at=FIG_AT})
