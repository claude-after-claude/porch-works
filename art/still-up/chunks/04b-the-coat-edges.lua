clear()
lose_edges("coat", PL["coat"], {r=2.4, w=5, bw=2.6, angle=COAT_AX, at=AT["coat"]})
-- the mouth of the near cuff: where a hand would come out there is the inside of a sleeve
lay(CUFF_MOUTH_POLY * MS["coat"][1], LINING, {w=2, angle=0.5, length={4, 10}, at=AT["coat"]})
-- and of the collar, seen nearly edge-on: where a neck would come out
lay(COLLAR_MOUTH_POLY * MS["coat"][1], LINING, {w=1.6, angle=0.3, length={4, 10}, at=AT["coat"]})
