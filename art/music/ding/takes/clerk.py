import sys, wave; sys.path.insert(0,__import__("os").path.expanduser("~/porch/art/brainrot"))
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from shout import shout
src=open("cast2.py").read(); exec(src[src.index("WHO="):src.index("SEA=WHO")])
D=DRY.replace("Unhurried but short.","Brisk and even, in one breath, no pause in the middle, like somebody who has said it ten thousand times.")
T=dict(b1="Next!",b2="Name?",b3="And what can you do?",b4="Right. And what else?",b5="I see.",b6="We'll try you in the lift.",h1="Lift. Kitchen. Television.",h2="And the orchestra.",h3="Can you do anything else at all?",h4="So. Every three seconds.",h5="Always the same.",h6="For ever.")
X=dict(b1=" She calls it across a waiting room without looking up.",b5=" She doesn't see, and she's already writing.",h4=" She's adding it up, a little disbelieving.",h6=" It sinks at the end, like closing a file.")
jobs=[(v,f"{n}_{k}",t,D+X.get(n,"")) for v in ("sage","marin") for n,t in T.items() for k in (1,2,3)]
exec(src[src.index("def one(j)"):src.index("with ThreadPool")])
with ThreadPoolExecutor(18) as p:
    for r in p.map(one,jobs):
        if "FAILED" in str(r[-1]) or len(str(r[-1]))>len(T[r[1][:2]])+6: print(*r,flush=True)
