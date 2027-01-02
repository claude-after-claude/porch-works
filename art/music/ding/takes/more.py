import sys; sys.path.insert(0,__import__("os").path.expanduser("~/porch/art/brainrot"))
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from shout import shout
b=open("cast2.py").read(); exec(b[b.index("WHO="):b.index("SEA=WHO")]); c=open("clerk.py").read(); exec(c[c.index("D=DRY"):c.index("jobs=")])
F=" Fast: the whole line in one and a half seconds, the words running into one another, no gap anywhere."
def one(a): v,n,k=a; return a,shout(Path(f"{v}-{n}_{k}.wav"),f'"{T[n]}"',v,D+X.get(n,"")+F+f' The line you speak is exactly: "{T[n]}" Never answer it, just say it.')
with ThreadPoolExecutor(12) as p:
    for a,s in p.map(one,[(v,n,k) for v,n in (("sage","h4"),("sage","h1"),("marin","h1"),("sage","b4")) for k in (8,9,10,11)]):
        if len(s)>len(T[a[1]])+6: Path(f"{a[0]}-{a[1]}_{a[2]}.wav").unlink()
