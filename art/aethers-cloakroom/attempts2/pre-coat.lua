-- a rehearsal: only the corner behind the coat, roughly, then the coat's own steps
N1 = pile{{"bone black", 2.6}, {"viridian", 0.9}, {"raw umber", 1.0}, {"lead white", 0.25}}
N2 = pile{{"bone black", 1.6}, {"viridian", 1.2}, {"raw umber", 0.9}, {"lead white", 1.2}, {"yellow ochre", 0.2}}
local box = rect(370, 390, 320, 400)
work(FARM * box, {hand="body", tool="filbert 26", pile=N1, coverage=2.4, clip=true, fill=true})
work(RIGHTM * box, {hand="body", tool="filbert 26", pile=N2, coverage=2.4, clip=true, fill=true})
OAK = pile{{"bone black", 3}, {"raw umber", 1.8}}
OAK_M = pile{{"bone black", 3}, {"raw umber", 1.7}}; OAK_L = pile{{"bone black", 3}, {"raw umber", 1.6}}
NEW_L = pile{{"bone black", 3}, {"raw umber", 1.5}}; NEW_M = pile{{"bone black", 3}, {"raw umber", 1.4}}; NEW_D = pile{{"bone black", 3}, {"raw umber", 1.3}}
WET = pile{{"bone black", 3}, {"raw umber", 1.2}}; WET_N = pile{{"bone black", 3}, {"raw umber", 1.1}}
BRASS_D = pile{{"raw umber", 2.0}, {"yellow ochre", 0.5}, {"bone black", 2.6}}
GLINT   = pile{{"Naples yellow", 2.5}, {"lead white", 3}, {"yellow ochre", 0.6}}
CAST = pile{{"bone black", 2.5}, {"viridian", 0.8}, {"raw umber", 1}, medium=0.5}
