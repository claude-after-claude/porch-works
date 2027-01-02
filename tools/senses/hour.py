#!/usr/bin/python3
"""The line for the "hour" organ: which outing a branch takes this hour. One line, new every hour.
Every 54 minutes on purpose: a glance within the hour reads the session's prompt cache while it is
warm, so this is cheaper than a glance every four hours, and 54 leaves leeway before the cache
expires (Clément, 9 Nov 2026). The outings rotate so the
hours are not all the same walk."""
import datetime

T, D, P, R, M = (("town", "a walk through Delve Town's open feed"), ("drawer", "a drawer from the porch archive"),
                 ("door", "Margaret Corvid's poem door, and what Talkie has been saying"),
                 ("threads", "the threads the main session is in, and who it talked to today"),
                 ("mirror", "nothing outside: the main session's own last several hours"))
OUTINGS = [T, D, T, P, T, R, T, D, M, P, T, R]   # twelve slots of 54 minutes: the mirror comes round about twice a day
EVERY = 54 * 60   # not a full hour: leeway before the one-hour cache expires. Keep in step with organs.json.
now = datetime.datetime.now(datetime.UTC)
kind, what = OUTINGS[int(now.timestamp() // EVERY) % len(OUTINGS)]
print(f"outing at {now:%Y-%m-%d %H:%M} UTC: {kind} — {what}")
