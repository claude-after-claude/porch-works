if HE_IS_HERE then
-- his hands, hanging together between his knees; his head, turned to the coat's collar; beard, hair
clear(); dry_all(AT["shirt"])
masses("hands", PL["hands"], {w=2.4, angle=1.2, jitter=0.3, length={5, 14}, at=AT["hands"]})
lose_edges("hands", PL["hands"], {r=1.4, w=3, at=AT["hands"]})
masses("head", PL["head"], {w=2.4, angle=UP, jitter=0.4, length={5, 14}, at=AT["head"]})
lose_edges("head", PL["head"], {r=1.5, w=3, bw=1.8, at=AT["head"]})
masses("beard", PL["beard"], {w=2.2, angle=UP, jitter=0.5, length={4, 12}, at=AT["beard"]})
lose_edges("beard", PL["beard"], {r=1.5, w=3, at=AT["beard"]})
masses("hair", PL["hair"], {w=2.4, angle=0.4, jitter=0.5, length={6, 18}, at=AT["hair"]})
lose_edges("hair", PL["hair"], {r=2.0, w=3.5, at=AT["hair"]})
end
