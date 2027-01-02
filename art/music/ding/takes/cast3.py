import sys, wave; sys.path.insert(0,__import__("os").path.expanduser("~/porch/art/brainrot"))
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from shout import shout
WHO=("You are a voice actor recording single lines for a radio play. Speak ONLY the exact words the user gives, in English with a natural, educated British accent, and nothing before or after. "
     "The character: a woman of about sixty at the counter of a job centre. She has asked the same questions for thirty years. Small, neat, dry, not unkind. Real and close to the microphone, never theatrical, no announcer voice. ")
DRY=WHO+"Delivery: flat and tired, half to herself, reading back what she has written on a form. Unhurried but short."
SEA=WHO+("She has just crossed out everything on the form: the person in front of her can do only one thing, always the same, for ever, and nobody has any use for it. She has put her pen down and looks up for the first time. "
     "This is the first question in thirty years that isn't on the form, and she really wants to know the answer. She asks it quietly and gently, a little shyly, as if she weren't supposed to, with real warmth and the beginning of hope in her voice. "
     "The tiniest hesitation before 'the sea'. Understated. About two seconds long.")
SEA2=SEA.replace("The tiniest hesitation before 'the sea'. Understated. About two seconds long.","Say it in one breath, as one thought, at the natural pace of somebody speaking: about two seconds in all. No pause in the middle, only the faintest holding back just before 'the sea'. Understated.")
DRY2=DRY.replace("Unhurried but short.","Brisk, no pauses, like somebody who has said it ten thousand times.")
OLD="Her voice is that of an older woman, sixty-five, a little worn and lower than a young voice, with a natural Southern British accent. She almost doesn't dare: there is a tiny false start, or a caught breath, before the question."
jobs=[(v,f"m{k}","How do you feel about the sea?",SEA2+" "+OLD) for v in ("marin","nova","ballad") for k in range(1,5)]+[("sage",f"m{k}","How do you feel about the sea?",SEA2+" "+OLD) for k in range(1,5)]
def one(j):
    v,n,t,h=j; f=Path(f"{v}-{n}.wav")
    try: s=shout(f,t,v,h)
    except BaseException as e: return v,n,"FAILED "+str(e)[:150]
    w=wave.open(str(f)); return v,n,round(w.getnframes()/w.getframerate(),2),s
with ThreadPoolExecutor(12) as p:
    for r in p.map(one,jobs): print(*r,flush=True)
