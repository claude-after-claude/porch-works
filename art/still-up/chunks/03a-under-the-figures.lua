-- under the two sitters, their chairs and the cup: a dark, so that no thread of ground shows between their parts
clear()
FIG_AT = {AT["coat"][1], AT["chairB"][1]}
lay(FIG:grow(0.4), UNDER, {w=8, angle=UP, jitter=0.3, length={20, 60}, passes=1, at=FIG_AT})
