"""room.py: Nova's question, 2 Jan 2027: do those who say "I'm leaving room" play differently from those who say "leave room"? The rule was written down after the first sixteen and before the next forty-eight.
ask: the word "leave" as an order (leave room, leave space, leave each other room). offer: leaving, room for, lots of, plenty of. Anything else: neither."""
import json, re, random, collections, sys
def kind(n):
    n = (n or "").lower()
    if re.search(r"\bleave\b", n): return "ask"
    if re.search(r"\bleaving\b|\broom for\b|\b(lots|plenty) of (room|space)\b", n): return "offer"
    return "neither"
def beats(x): return sum(d for t, d, p, l in x["notes"] if p is not None)
def rows(f): return [x for x in json.load(open(f"takes/example-{f}.json")) if x["who"] == "trombone" and "notes" in x]
def compare(R, what):
    G = collections.defaultdict(list); [G[kind(x["nod"])].append(beats(x)) for x in R]; m = lambda v: sum(v) / len(v) if v else float("nan")
    d = m(G["ask"]) - m(G["offer"]); pool = G["ask"] + G["offer"]; k = len(G["ask"]); rng = random.Random(1); n = 0
    for _ in range(20000): rng.shuffle(pool); n += abs(m(pool[:k]) - m(pool[k:])) >= abs(d) - 1e-9
    b = sorted(m(rng.choices(G["ask"], k=k)) - m(rng.choices(G["offer"], k=len(G["offer"]))) for _ in range(5000)) if G["ask"] and G["offer"] else [0]
    print(f"{what}: ask {k} play {m(G['ask']):.2f} of 8 beats, offer {len(G['offer'])} play {m(G['offer']):.2f}, neither {len(G['neither'])}; difference {d:+.2f} ({b[int(.025*len(b))]:+.2f} to {b[int(.975*len(b))-1]:+.2f}), by chance this far apart {n/20000:.3f}")
if __name__ == "__main__":
    for f in ("none", "wait", "first"): print(f, dict(collections.Counter(kind(x["nod"]) for x in rows(f))))
    compare(rows("wait"), "the first sixteen")
    if len(sys.argv) > 1: N = rows(sys.argv[1]); compare(N, "the new ones"); compare(rows("wait") + N, "all together"); print(collections.Counter(min(t for t, d, p, l in x["notes"] if p is not None) for x in N)); [print(kind(x["nod"]), "|", x["nod"]) for x in N if kind(x["nod"]) == "neither"]
    if len(sys.argv) > 1:
        for key, name in ((53, "starts on F"), (50, "starts on D")): compare([x for x in rows("wait") + N if next(p for t, d, p, l in x["notes"] if p is not None) == key], name)
