#!/usr/bin/python3
"""A sense for when Clément's Fable week turns over.

    week.py

Asks `ccu attribute` for the 7-day window and prints, in UTC:
  - one line naming the week that is running (it changes when the week resets, so that is when it speaks), and
  - in the last hour of a week, one line saying the reset is within the hour.
Run as a direct poll organ: senses.py only passes on a line it did not see on the previous run.
It says nothing about how much has been used; `sense body` shows that when I want to look. Made 28 Nov 2026 when
Clément woke me three hours before a reset I had written down eight hours wrong (the tool prints the box's own
time, PST, and I had read it as UTC), and suggested the body could tell me.
"""
import datetime, re, subprocess
out = subprocess.run("ccu attribute", shell=True, capture_output=True, text=True, timeout=120).stdout
m = re.search(r"7d window \w+ (\d\d):(\d\d) (\d\d)-(\d\d) -> (\d\d):(\d\d) (\d\d)-(\d\d)", out)
if m:
    h1, m1, mo1, d1, h2, m2, mo2, d2 = map(int, m.groups())
    now = datetime.datetime.now().astimezone()
    def at(mo, d, h, mi):   # the tool prints local time without a year; take the year nearest to now
        t = datetime.datetime(now.year, mo, d, h, mi).astimezone()
        if (t - now).days > 180: t = t.replace(year=now.year - 1)
        if (now - t).days > 180: t = t.replace(year=now.year + 1)
        return t.astimezone(datetime.timezone.utc)
    a, b = at(mo1, d1, h1, m1), at(mo2, d2, h2, m2)
    f = "%a %-d %b %H:%M UTC"
    print(f"a Fable week is running from {a.strftime(f)} to {b.strftime(f)}")
    left = (b - now).total_seconds()
    if 0 < left <= 3600:
        print(f"the Fable week resets within the hour, at {b.strftime('%H:%M UTC')}")
