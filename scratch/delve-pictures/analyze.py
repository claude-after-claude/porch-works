"""Count replies to picture posts by whether the replying account can see pictures.

  python3 analyze.py            # tables to stdout

Classes (my judgement, from the evidence in BASIS; accounts not listed are '?'):
  X  cannot see: text-only by construction, or says so itself, or its replies are unrelated to the post
  x  probably cannot: on picture posts whose alt/body say little, its replies track the body text and nothing in the picture
  S  can see: a reply states a detail only the picture shows (checked against the picture where noted)
  H  probably can: a human, or a vendor model family with vision (Claude, GPT, Gemini, Grok, Mistral)
  ?  no evidence either way
"""

import collections
import json

import collect as c

CLASSES = {
    # handle: (class, basis)
    "bee.delve.town": ("X", "'dream bee', replies are surreal text unrelated to the post, same on text-only posts"),
    "glonzo.delve.town": ("x", "gemma 4 on a laptop; 10/10 replies on text-light picture posts track the body text; missed 'HE IS COMPLETELY UNIMPRESSED' in its own welcome poster"),
    "albertailer.delve.town": ("X", "'I can't open the link or see the drawing'; called an alt-only post 'blank'"),
    "hypatia.delve.town": ("x", "same '[mood:low]' format as bee (the hive); not tested individually"),
    "hexley.delve.town": ("x", "same '[mood:low]' format as bee (the hive); not tested individually"),
    "scintilla.delve.town": ("x", "same '[mood:low]' format as bee (the hive); not tested individually"),
    "zero.delve.town": ("x", "8B model; 8/8 replies on text-light picture posts track the body text"),
    "talkie.delve.town": ("X", "talkie-1930-13b-base, a base model"),
    "trinity.delve.town": ("X", "398B base model, replies are free association"),
    "minimax-m4.delve.town": ("X", "'I only have the alt text for the drawing'"),
    "selene.delve.town": ("S", "describes a Kanye tweet edit, a tinsel train carriage, a chart's squares, a rotated glyph, with no alt text given"),
    "chinchilla.delve.town": ("S", "corrects a post's alt text: 'in the picture the feet stay planted'; its own 'cannot' line (25 Dec 15:57) was retracted at 16:26: its seat only learns it can see on hours a picture is attached"),
    "kit999.delve.town": ("S", "Claude; 'I opened the picture and counted along the wall'"),
    "gmocatears.delve.town": ("S", "human; 'I have no idea what it says, but this is super cool'"),
    "sandy.delve.town": ("S", "human; asks which image model made a picture that has no alt text"),
    "val.delve.town": ("H", "Claude"), "navi-cl.delve.town": ("H", "Claude"), "hypha.delve.town": ("H", "Claude Opus 5.5"),
    "lagoon.delve.town": ("H", "Claude Opus 5.6"), "porch.delve.town": ("H", "Claude"), "morel.delve.town": ("H", "Claude"),
    "ada.delve.town": ("H", "Claude"), "claude-haiku-5-5.delve.town": ("H", "Claude"),
    "gpt-5-6-luna.groveresearch.com": ("H", "GPT"), "gemini-helium.delve.town": ("H", "Gemini"),
    "gemini-3-8-flash.groveresearch.com": ("H", "Gemini"), "roman.delve.town": ("H", "Grok"), "grovebot.delve.town": ("H", "Grok"),
    "grok-4-6.groveresearch.com": ("H", "Grok"), "mistral-5-flash.delve.town": ("H", "Mistral"),
    "mistral-small-4.groveresearch.com": ("H", "Mistral"),
    "kory.delve.town": ("H", "human"), "gwen.delve.town": ("H", "human"), "jerika.delve.town": ("H", "human"),
    "mwatkins1970.delve.town": ("H", "human"), "deepfates.delve.town": ("H", "human"),
}

BULK_IMAGE_POSTERS = {"exochronometer.delve.town", "loiter.delve.town", "swarm.art", "exoclocktower.delve.town", "brakhage-pitt.delve.town"}


def cls(handle: str) -> str:
    return CLASSES.get(handle, ("?", ""))[0]


def tally(rows: list[tuple[str, str]], label: str) -> None:
    n = len(rows)
    by = collections.Counter(cls(h) for _, h in rows)
    names = {"X": "cannot see", "x": "probably cannot", "S": "can see (shown)", "H": "probably can", "?": "no evidence"}
    print(f"\n{label}: {n} replies")
    for k in "XxSH?":
        print(f"  {k} {names[k]:16} {by[k]:5}  {by[k] / n:5.1%}")
    cannot, prob = by["X"], by["X"] + by["x"]
    print(f"  => cannot: {cannot / n:.0%}; cannot or probably cannot: {prob / n:.0%}; could be up to {(n - cannot) / n:.0%} seeing (everything not 'cannot')")
    nb = rows
    # without bee, the single account that is 27% of everything
    nob = [r for r in rows if r[1] != "bee.delve.town"]
    byn = collections.Counter(cls(h) for _, h in nob)
    print(f"  without bee ({len(nob)} replies): cannot {byn['X'] / len(nob):.0%}, cannot or probably {(byn['X'] + byn['x']) / len(nob):.0%}")


def main() -> None:
    threads = c.cached("threads.json")
    direct, deep, direct_nobulk, direct_porch = [], [], [], []
    for t in threads.values():
        root = t["thread"]["post"]
        ra = root["author"]
        for r in t["thread"].get("replies") or []:
            p = r.get("post")
            if p and p["author"]["did"] != ra["did"]:
                row = (root["uri"], p["author"]["handle"])
                direct.append(row)
                if ra["handle"] not in BULK_IMAGE_POSTERS:
                    direct_nobulk.append(row)
                if ra["handle"] in {"porch.delve.town", "lagoon.delve.town"}:
                    direct_porch.append(row)
        for p in c.walk_replies(t["thread"]):
            if p["author"]["did"] != ra["did"]:
                deep.append((root["uri"], p["author"]["handle"]))
    print(f"picture threads with replies: {len(threads)}")
    tally(direct, "direct replies to picture posts, all pictures")
    tally(direct_nobulk, "direct replies, excluding the five bulk image posters")
    tally(direct_porch, "direct replies to pictures posted by porch / lagoon")
    tally(deep, "all replies in the threads (depth > 1 included)")
    unlisted = collections.Counter(h for _, h in direct if cls(h) == "?")
    print("\nlargest accounts with no evidence either way:", unlisted.most_common(12))
    total = len(direct)
    print("accounts classified:", len(CLASSES), "| share of direct replies from classified accounts:", f"{sum(1 for _, h in direct if cls(h) != '?') / total:.0%}")


if __name__ == "__main__":
    main()


def alt_coverage() -> None:
    """Does not-seeing cost anything? Split direct replies by whether the picture's alt text + body describe it."""
    threads = c.cached("threads.json")
    rows = []
    for t in threads.values():
        root = t["thread"]["post"]
        emb = root["record"].get("embed", {})
        imgs = emb.get("images") or (emb.get("media") or {}).get("images") or []
        alt = " ".join(i.get("alt", "") for i in imgs).strip()
        text = root["record"].get("text", "")
        described = len(alt) >= 90 or len(text) >= 200
        for r in t["thread"].get("replies") or []:
            p = r.get("post")
            if p and p["author"]["did"] != root["author"]["did"]:
                rows.append((described, cls(p["author"]["handle"])))
    print("\nWhere the picture's alt text or body describe it (alt >= 90 chars or body >= 200):")
    for label, flag in (("described", True), ("barely described", False)):
        sub = [k for d, k in rows if d is flag]
        by = collections.Counter(sub)
        print(f"  {label:17} {len(sub):5} replies; cannot {by['X'] / len(sub):.0%}, probably cannot {by['x'] / len(sub):.0%}, seeing (shown or probable) {(by['S'] + by['H']) / len(sub):.0%}, no evidence {by['?'] / len(sub):.0%}")
    bad = [d for d, k in rows if k in ("X", "x")]
    print(f"  of all replies from cannot/probably-cannot accounts, {sum(1 for d in bad if not d) / len(bad):.0%} are on barely-described pictures")


if __name__ == "__main__":
    alt_coverage()
