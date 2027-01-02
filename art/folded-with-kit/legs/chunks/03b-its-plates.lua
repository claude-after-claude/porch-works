-- over dry paint, twice, with a finer reading: the seams between the plates, the grain of each
clear(); group_mixes(F.shell)
for pass = 1, 2 do fur(SHELLM, F.shell, F.shell.finer, {w=1.2, length={1.5, 4.5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at=TORT_AT}) end
