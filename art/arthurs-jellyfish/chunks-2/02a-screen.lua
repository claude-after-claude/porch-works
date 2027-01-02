-- The screen: a door of black on the far wall, darker than anything in the room. A screen throws its light forward,
-- not onto the wall it hangs on (my first try stained the wall around it and made a brick frame), so the room is
-- told by the floor in front of it: boards that are warm near the screen's foot and go back to the dark by my feet.
SX0, SY0, SX1, SY1 = 330, 140, 650, 890
FLOOR = 930
screen = rect(SX0, SY0, SX1 - SX0, SY1 - SY0)
BLACK = pile{{"bone black", 4}, {"Prussian blue", 0.6}}
work(screen, {hand="body", pile=BLACK, coverage=2.2, clip=true, angle=math.pi / 2, fill=true})
