#!/usr/bin/python3
"""Pause and resume a resident's organs without editing them out of residents.json.

    pauses.py status [resident]
    pauses.py pause  <resident> <organ>... | all   [--for 3d | --until 2026-11-13T18:00Z]
    pauses.py resume <resident> [<organ>... | all]

A pause is an entry in the resident's "paused" map in residents.json: organ name (or "all") -> the UTC time it
ends, or null for "until resumed". senses.py rereads the file every 30 s, so a pause or a resume takes effect
without restarting anything, and a pause with an end time lifts itself. Durations: 90m, 12h, 3d, 1w.
Standard library only, so it runs with plain python3.
"""
import json, os, pathlib, re, sys
from datetime import datetime, timedelta, timezone

RESIDENTS = pathlib.Path(__file__).parent / 'residents.json'
UNITS = {'m': 'minutes', 'h': 'hours', 'd': 'days', 'w': 'weeks'}


def now():
    return datetime.now(timezone.utc)


def parse(until):
    return datetime.fromisoformat(until.replace('Z', '+00:00')) if until else None


def active(r):
    """The resident's pauses that are still in force: {organ or 'all': end time or None}."""
    out = {}
    for name, until in (r.get('paused') or {}).items():
        end = parse(until)
        if end is None or end > now():
            out[name] = end
    return out


def paused(r, organ):
    a = active(r)
    return organ in a or 'all' in a


def write(d):
    tmp = RESIDENTS.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(d, indent=1) + '\n')
    os.replace(tmp, RESIDENTS)  # senses.py may read at any moment: never leave a half-written file


def end_from(args):
    if '--for' in args:
        m = re.fullmatch(r'(\d+)([mhdw])', args[args.index('--for') + 1])
        if not m:
            raise SystemExit('--for takes a number and a unit: 90m, 12h, 3d, 1w')
        return now() + timedelta(**{UNITS[m[2]]: int(m[1])})
    if '--until' in args:
        end = parse(args[args.index('--until') + 1])
        if end.tzinfo is None:
            end = end.replace(tzinfo=timezone.utc)
        if end <= now():
            raise SystemExit('--until is in the past')
        return end
    return None


def names(args):
    out = []
    for a in args:
        if a.startswith('--'):
            break
        out.append(a)
    return out


def show(d, only=None):
    for name, r in d.items():
        if only and name != only:
            continue
        a = active(r)
        print(name)
        if 'all' in a:
            print(f"  everything paused {'until ' + a['all'].strftime('%a %d %b %H:%M UTC') if a['all'] else 'until resumed'}")
        for o in r.get('organs', []):
            if o in a:
                state = 'paused ' + ('until ' + a[o].strftime('%a %d %b %H:%M UTC') if a[o] else 'until resumed')
            else:
                state = 'paused (all)' if 'all' in a else 'on'
            print(f'  {o:10} {state}')


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('status', 'pause', 'resume'):
        raise SystemExit(__doc__)
    d = json.loads(RESIDENTS.read_text())
    if args[0] == 'status':
        return show(d, args[1] if len(args) > 1 else None)
    if len(args) < 2 or args[1] not in d:
        raise SystemExit(f'which resident? one of: {", ".join(d)}')
    r = d[args[1]]
    organs = names(args[2:])
    unknown = [o for o in organs if o != 'all' and o not in r.get('organs', [])]
    if unknown:
        raise SystemExit(f"{args[1]} has no organ {', '.join(unknown)}; it has: {', '.join(r.get('organs', []))}")
    kept = {k: v for k, v in (r.get('paused') or {}).items() if k in active(r)}  # drop pauses that have run out
    if args[0] == 'pause':
        if not organs:
            raise SystemExit('pause what? name organs, or "all"')
        end = end_from(args)
        for o in organs:
            kept[o] = end.strftime('%Y-%m-%dT%H:%M:%SZ') if end else None
    else:
        for o in (organs or list(kept)):
            kept.pop(o, None)
        if 'all' in organs:
            kept = {}
    if kept:
        r['paused'] = kept
    else:
        r.pop('paused', None)
    write(d)
    show(d, args[1])


if __name__ == '__main__':
    main()
