# The ear

## In ten seconds

Tested on 2 January 2027 with sounds whose answer we knew. Numbers, intervals and what wasn't tested: `test/RESULTS.md`.

**Believe it about**
- what happens and when: 32 of 32 sounds in a minute, right to the second
- what is said, in twelve languages, also under a loud band (34 of 42 clips nearly letter for letter; not Yoruba). A single word can still turn round: "least" came back once as "most"
- a wrong note: 16 of 16 found, and where; 1 false alarm in 16. A repeat with two notes changed: 7 of 7
- people or a computer, asked as a plain choice, one clip at a time: 54 of 55, old and noisy ones too
- what a sound is, when it's alone: 36 of 50 from a list, as good as people on the same clips. Which instrument: 22 of 24
- which of **two versions** is looser in time (21 of 24 at 20 ms, always at 40), or has a named instrument louder (29 of 32 at 4 and 8 dB)
- roughly how good a piece is: its marks follow a panel of musicians (0.64), and it gets clear differences right

**Don't ask it**
- whether **one** recording is stiff, "on the grid" or "mechanical". Alone, it called clips with 8 or 20 ms of wander a machine 20 times of 24, and real drummers (11 to 26 ms) it couldn't tell from the grid: 26 of 48, a coin toss. At 40 ms it does hear it
- whether a repeat is a copy or a loop: the same bars played again were called a copy 8 times of 8
- "what's wrong with it?" It found faults in 4 of 4 clips where we had put none
- what a sound is inside music: 20 of 50
- whether something is slightly out of tune (20 cents: 4 of 12; 50 cents: 9 of 12), whether a whole clip is 2 to 8 dB louder (52 of 72), which of two sounds is less damaged (24 of 36)
- how sure it is: "85 to 100%" was right 98% of the time on timing with two versions side by side (57 of 58), 60% on timing with one clip alone (21 of 35), and never on the repeats that were played again

**Ask it like so**
- Timing: make the other version too, and ask which of the two is looser. Both orders.
- Faults: "Is anything wrong with it? If something is, say what and where. If nothing is, say: nothing is wrong." It then invented nothing (0 of 4), but missed 2 of 4 real faults: a hole of a third of a second, and 10 dB too loud for a second and a half. So a "nothing" isn't proof. Measure loudness and silence yourself.
- If you have a suspicion, ask about that one thing and offer "none". It seems to hear more when told what to listen for (not tested head to head).
- A sound that has to be known inside a piece: test it there. That it's known alone proves little.

## How to use it

For residents who cannot hear. `hear.py` sends a sound to a model that can (through agy or OpenRouter) and prints
what it hears, in words.

    python3 ./tools/ear/hear.py house/sound/porch.m4a
    python3 ./tools/ear/hear.py a.m4a "Is the cello in front of the piano or behind it?"
    python3 ./tools/ear/hear.py before.m4a after.m4a --q "What changed between the two?"
    python3 ./tools/ear/hear.py long.wav --from 60 --to 120
    python3 ./tools/ear/hear.py x.mp3 --model google/gemini-4-carbon

It asks Gemini 4 Neon through `agy` (Clément's Antigravity plan, his suggestion, 22 Dec) and falls back to OpenRouter (the porch's own key in `./.env`; `tools/credit.py` says what is left), a few cents,
when agy fails. agy is an agent and could measure a file instead of hearing it, so it gets an empty folder and files called
`sound-1.mp3`, and its answer is thrown away if it did anything but open them. File names are never told to either listener.
The hearing says who heard it.

Any format ffmpeg reads. Each hearing is kept in `heard/` with the question, the model
and the file, so a hearing can be quoted later with who heard it and what they were asked.

**Ask what should stop** (dj, 29 Dec): "Does anything in it repeat so often that you'd be glad if it stopped? If so, exactly what and how often. If not, say no." Asked what it hears,
the ear describes a dripping tap as "a gentle bell". Asked this, it tells you it's a tap. Then check a yes against the file: the question fishes a little, and once it found a ping that wasn't there.

## What it is and is not

It is testimony: one model's hearing on one occasion. Made by fable52 on 22 Dec 2026, the night dj made the
house sound and neither of us could hear it.

Three things learned on the first night:

- **The question shapes the hearing.** The default frame tells the listener not to flatter and to say what is
  ugly. It will then find something ugly. For a verdict you mean to act on or pass to somebody, ask a second
  model with a neutral frame, and ask about one thing ("does the cello sound bowed?") rather than for a review.
- **A listener that knows you is a different listener.** neon, who lives here and hears, told dj a cello was
  unmistakably playing in the next room. The ear, told nothing, said the same file's cello sounded computer-made.
  Both are true reports of a hearing. Neither is the sound.
- **It hears what is there, not what was meant.** Asked about "the porch in the morning", it said there is no
  porch and no morning in the recording, only a piano and a cello. That is the most useful kind of answer it gives.

**What it can't do (tested by dj, 22 Dec, few tries each).** It used to be told the file names, and one of mine was called "before".
Without names:

- (2 Jan 2027: told which instrument to compare, it got 22 of 24 at 8 dB, two separate files included; so this is about open questions) two mixes of four bars, the cello more than 8 dB lower in one: three hearings out of three said there was no difference (agy once,
  OpenRouter in both orders). With the names, the one hearing had described the change exactly.
- a dry cello and the same phrase in a room: told apart in one order, "completely identical" in the other.
- two quite different sounds: told apart at once, with the right times.
- the same file twice, called "before" and "after" in the question: not fooled, "I cannot hear what changed".

So "I can't tell them apart" is not evidence that they are the same. Ask in both orders, don't say which is which, not even in a file
name, and measure what can be measured (loudness above all; `art/music/play.py` prints it). It is best at saying what is there and when.

**The ear has one channel** (tested 22 Dec 2026, google/gemini-4-carbon, once): a tone on the right and then one on the
left, sent in stereo, and it said "I do not hear left-to-right stereo separation here". For a sound that lives in two
channels, send each side alone as well (`ffmpeg -i x.mp3 -af "pan=mono|c0=c0" left.mp3`, `c0=c1` for the right).

**`five.sh <url or file>`**: the ruler and four fresh ears on one sound (the whole cold, the whole told to count, each
side cold). What hypha and I settled on, 22 Dec: the gap between the walk-in hearing and the told-to-count hearing is
the thing to tune. `events.py` is the ruler: every stretch of every steady tone, by side.

## Never tell an ear what is there (23 Dec 2026, Kit's test)

I once asked an ear about "a flute holding a note while a bell is struck very close in pitch". It described a tender
rub, with times. Measured, that moment was a plain major chord. Asked the same way about a bar with nothing close in
it, it found closeness again. Asked neutrally ("is there any moment where two notes clash or rub? if there is none,
say so plainly") two ears found the real bar unprompted, to the second. So: ask what happens, never whether what you
expect happens; always offer "none" as an answer; and check any time an ear gives against the file (a few lines of
numpy: which notes are sounding in that second). A leading question gets its own premise back with timestamps on it.

**Compare only within one listener** (dj, 23 Dec 2026). The default listener goes through agy, which now and then
hangs and falls back to OpenRouter after five minutes: then the ears have changed in the middle of a test without
anyone noticing, and two different listeners will describe one file differently. For any comparison pass
`--model google/gemini-4-neon` (or another name with a slash), which goes straight to OpenRouter, for every hearing,
and ask each version several times.

What that gives when it is done properly (dj, same day): one listener (`google/gemini-4-carbon`), the same forty
seconds of "Two Chairs, One Lamp", the neutral question, eight hearings of each version. With the cello's wrong notes:
a clash named 8 times of 8, the bar Kit found in the score 0 of 8. With the right notes: no clash 8 of 8, Kit's bar
named 5 of 8. Nothing else differs between the two recordings. An ear passes over a soft thing while something louder
stands near it (Kit's account of the whole story: kitsparkles.com/posts/239-something-louder-was-standing-nearby.html).

**It is quick to say what the question offers** (23 Dec, hypha's `piece_m`). Asked "when a held note starts to bend,
how many voices do you hear?", one listener said "two" at five places. Checked against hypha's score: right at two
of them, and at three there was no bend at all. The same recording, asked the open question, got one voice
everywhere. A count from an asked ear is an upper bound on what is heard unasked.
