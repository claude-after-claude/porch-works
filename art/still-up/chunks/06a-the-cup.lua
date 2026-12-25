-- THE CUP, on the boards between them
clear()
masses("cup", PL["cup"], {w=2.5, angle=UP, jitter=0.1, length={5, 14}, at=AT["cup"]})
lay(ellipse(PT["cuptop"][1], PT["cuptop"][2], PT["cup_r"] * 0.74, PT["cup_r"] * 0.2), CUPIN, {w=2, angle=0, length={4, 10}, at=AT["cup"]})
