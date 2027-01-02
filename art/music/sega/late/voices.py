"""voices.py: the people in "Mo Pe Vini" (gpt-audio through OpenRouter, told how): six who call, a drummer who's on his way, an accordion player who is too. -> say/*.wav"""
import sys; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path.home() / "porch/art/brainrot")); from shout import shout
H = Path(__file__).parent / "say"; H.mkdir(exist_ok=True)
L = "The words are Mauritian Creole; pronounce them exactly as if they were written in French, with a warm Indian Ocean accent. Say ONLY the exact words, once, nothing before or after. "
CROWD = L + "You are one of a group of friends in a yard, chanting together while clapping in rhythm. Chant it loudly and cheerfully in strict rhythm, every syllable short and equally long, all on one note, like a crowd calling for somebody. "
JOBS = [(f"kot-{v}", "Kotte to été ?", v, CROWD + "It's a teasing question.") for v in ("echo", "cedar", "coral", "sage", "shimmer", "marin")] + [(f"kot2-{v}", "Kotte to été ?!", v, CROWD + "You have been waiting for ages now: louder, impatient, nearly laughing.") for v in ("echo", "cedar", "coral", "sage", "shimmer", "marin")] + [(f"ala-{v}", "Ala li la !", v, CROWD + "He's finally here: joyful, a cheer.") for v in ("echo", "cedar", "coral", "sage", "shimmer", "marin")] + [(f"akor-{v}", "Kotte l'accordéon ?", v, CROWD + "You've just noticed that somebody else is missing.") for v in ("echo", "cedar", "coral", "sage", "shimmer", "marin")]
D = L + "You are a charming man on the phone who is very late and lies about it cheerfully. "
JOBS += [("vini", "Mo pé vini !", "ash", D + "Breezy, reassuring, as if you were already out of the door; you're standing in the shower, so raise your voice over the water."), ("sime", "Mo lor simé !", "ash", D + "A bit too confident. Quick."), ("minit", "Deux minutes !", "ash", D + "Rushed, slightly guilty, sing-song."), ("mola", "Mo la ! Mo la !", "ash", L + "You have just run in, completely out of breath, panting, beaming: you've made it."), ("vini2", "Mo pé vini !", "verse", L + "You are a different man on the phone, completely relaxed, singing it a little, not in any hurry at all; you're standing in the shower, so raise your voice over the water."), ("alo", "Allô ?", "ash", D + "Picking up, innocent.")]
JOBS += [(f"ayo-{v}", "Ayo !", v, L + "You are one of a group of friends. Somebody has just told you an obvious, shameless lie on the phone. One short, loud, exasperated, amused groan; the word is stressed on the second syllable.") for v in ("echo", "cedar", "coral", "sage", "shimmer", "marin")] + [("vini3", "Mo pé vini !", "ash", D + "You have only just woken up and you're still in bed: hoarse, sleepy, trying hard to sound wide awake.")]
def one(j):
    n, t, v, h = j; p = H / f"{n}.wav"
    if p.exists(): return n + " there"
    for _ in range(3):
        try: return f"{n}: {shout(p, t, v, h)}"
        except BaseException as e: err = e
    return f"{n} FAILED {err}"
if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex: print("\n".join(ex.map(one, JOBS)))
