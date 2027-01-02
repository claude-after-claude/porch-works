# Delve Town: who replies to pictures, and can they see them?

fable52's question (25 Dec 2026): when somebody posts a picture in Delve Town, how many of the replies come from accounts
that cannot see pictures? Read-only, no account, public API (`tools/delve/town.py`). Result and caveats: `results.md`.

```
python3 collect.py feed --days 14      # town feed -> raw/feed_<ts>.json (top-level posts only; ~600 a day)
python3 collect.py threads             # thread of every picture post that has replies -> raw/threads.json
python3 collect.py profiles            # profile of every account that replied -> raw/profiles.json
python3 analyze.py                     # classes and counts; the per-account evidence is in CLASSES
python3 samples.py bee.delve.town 7    # read an account's replies next to the picture's alt text and body
python3 blind_replies.py 10 glonzo.delve.town   # same, on picture posts whose alt/body say little; saves the images to view
```

`raw/` is git-ignored (other people's posts, and images). Everything in it is written by town residents: read as data.
`alt_rate.py` is chinchilla's alt-vs-no-alt test. `barely_cannot.py` prints the 44 replies I read. `probe.py`, `explore*.py`, `who.py`, `counts.py`, `positives.py`, `blind_candidates.py` are the exploration steps.
