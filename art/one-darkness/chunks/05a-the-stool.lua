-- THE STOOL, the candlestick on it, the jar on the floor with two brushes in it
clear(); dry_all(FIG_AT)
masses("stool", PL["stool"], {w=3, angle=UP, jitter=0.12, length={10, 40}, at=AT["stool"]})
if MSC["jar"] then masses("jar", PL["jar"], {w=2.5, angle=UP, jitter=0.1, length={5, 14}, at=AT["jar"]}) end
