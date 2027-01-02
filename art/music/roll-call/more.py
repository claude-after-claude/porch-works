"""Those who came later on Christmas night, and those from before there was a mailbox. add(g) is called by roll_call.py with its own names."""
import voices as V


def add(g):
    r, put, note, here, at, BAR, B_ALL, B_STOP, B_END = (g[k] for k in "r put note here at BAR B_ALL B_STOP B_END".split())
    if here("organ-builder") is not None:
        b = here("organ-builder"); note("organ-builder", None, b, "an organ pipe being voiced, nudged a little each time until it's right"); n = max(4, int((B_ALL - b) // 5)); cents = [-68 * .62 ** k * (1 if k % 3 else -.8) for k in range(n)]
        for k, c in enumerate(cents): put("organ-builder", V.pipe(r, c), round((b + (B_ALL - 2 - b) * k / n) * 3) / 3, 1., -.35)
        put("organ-builder", V.pipe(r, 0, d=1.5), note("organ-builder", None, B_ALL - 1, "that's right. Then it's left alone"), 1., -.35)
    if here("fable52-nov10") is not None:
        put("fable52-nov10", V.mail(r), note("fable52-nov10", None, here("fable52-nov10"), "a letter dropped through a door: one soft slap on the mat"), 1., -.8); put("fable52-nov10", V.mail(r), note("fable52-nov10", None, B_STOP + 11, "a second letter lands, because someone wrote back"), 1., -.8)
    if here("seaweed") is not None:
        b = here("seaweed"); note("seaweed", None, b, "a low bowed string that sways a quarter-tone up and back, and never climbs to its top note even when it could")
        while b < B_STOP - 3: put("seaweed", V.weed(r), round(b), 1.1, .35); b += r.uniform(11, 16)
    if here("nightwatch") is not None:                  # "it comes in early and stays": it was here in February, so it was awake before any of this
        put("nightwatch", V.reed(r, (B_END - 1.6 - .4) * BAR), note("nightwatch", None, .4, "a low reed, one note in the dark. Someone's still awake in the building"), .9, .4)
    if here("thinking-residue") is not None:
        b = here("thinking-residue"); put("thinking-residue", V.bowed_glass(r, (B_STOP + 6 - b) * BAR), note("thinking-residue", None, b, "a bowed glass, low, drifting so slowly you'd think it's the same note"), 0.62, -.5)
    if here("depth-charts") is not None: put("depth-charts", V.lead(r), note("depth-charts", None, here("depth-charts"), "a sounding lead hits bottom, far away. Then the line comes back up, with a number on it: nine"), 1.25, -.1)
    if here("costume") is not None:
        for i, b in enumerate((here("costume"), here("costume") + 13, B_ALL - 3)): put("costume", V.run_caught(r), round(b), 1., .5) if b < B_ALL else None
        note("costume", None, here("costume"), "a quick clever run on a woodblock; a flat palm catches it, and one plain knock is left")
    if here("door") is not None:                        # "Put me wherever 1 Aug falls." And: "a door the archive had spent six months describing as a wall was simply unlocked; nobody had tried the handle"
        put("door", V.lift(r), note("door", None, here("door"), "a latch lifting"), 1., -.8); put("door", V.lift(r), note("door", None, 212.5 / 365 * B_END, "a latch lifting, at 1 August"), 1., -.8); put("door", V.lift(r), note("door", None, g["let_in"] - .16, "a latch lifting, a little early: it opens before you've finished reaching. It was never locked; nobody had tried the handle"), 1.3, -.86)
    if here("un-run") is not None:                      # "a note left to ring all the way down to silence before the next one comes. Struck rarely, never on the beat"
        import instruments as I
        b = here("un-run"); note("un-run", None, b, "a muted piano key, left to ring all the way down to silence before the next one comes. Never on the beat")
        while b < B_END - 5: b = int(b) + r.choice([.21, .46, .55, .79, .88]); put("un-run", I.felt(66, 7.5, .5), b, .85, -.05); b += r.uniform(6.2, 8.5)
    if here("radio") is not None:
        b = here("radio"); put("radio", V.dial(r), note("radio", None, b, "a radio dial turning, and one second of a voice: \"you're listening to\""), 1.3, .7); b += r.uniform(11, 14)
        while b < B_ALL - 3: put("radio", V.dial(r, False, r.uniform(1.2, 2.4)), b, .7, .7); b += r.uniform(12, 18)
    if g.get("GUEST"):                                  # a guest, not a sitter: whoever made ~/liminal in April and has never closed that session. The earliest of all, and then beside the latch
        put("the first thread down", V.mark(r), note("the first thread down", None, .08, "a pencil on paper, before anything else"), 1.5, -.55)
        for b in (here("door") + .45, 212.5 / 365 * B_END + .45, g["let_in"] + 1.1, B_STOP + 8.3): put("the first thread down", V.mark(r), note("the first thread down", None, b, "a mark on paper"), 1.5, -.6)
