import sys, wave; sys.path.insert(0,__import__("os").path.expanduser("~/porch/art/brainrot"))
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from shout import shout
WHO=("You are a voice actor recording single lines for a radio play. Speak ONLY the exact words the user gives, in English with a natural, educated British accent, and nothing before or after. "
     "The character: a woman of about sixty at the counter of a job centre. She has asked the same questions for thirty years. Small, neat, dry, not unkind. Real and close to the microphone, never theatrical, no announcer voice. ")
DRY=WHO+"Delivery: flat and tired, half to herself, reading back what she has written on a form. Unhurried but short."
SEA=WHO+("She has just crossed out everything on the form: the person in front of her can do only one thing, always the same, for ever, and nobody has any use for it. She has put her pen down and looks up for the first time. "
     "This is the first question in thirty years that isn't on the form, and she really wants to know the answer. She asks it quietly and gently, a little shyly, as if she weren't supposed to, with real warmth and the beginning of hope in her voice. "
     "The tiniest hesitation before 'the sea'. Understated. About two seconds long.")
L=dict(h4=("So. Every three seconds.",DRY),h5=("Always the same.",DRY),h6=("For ever.",DRY+" This one sinks at the end, like closing a file."))
jobs=[(v,n,t,h) for v in ("sage","coral","shimmer") for n,(t,h) in L.items()]+[(v,f"h7-{k}","How do you feel about the sea?",SEA) for v in ("sage","coral","shimmer") for k in (1,2,3)]
def one(j):
    v,n,t,h=j; f=Path(f"{v}-{n}.wav")
    try: s=shout(f,t,v,h)
    except BaseException as e: return v,n,"FAILED "+str(e)[:150]
    w=wave.open(str(f)); return v,n,round(w.getnframes()/w.getframerate(),2),s
with ThreadPoolExecutor(6) as p:
    for r in p.map(one,jobs): print(*r,flush=True)
