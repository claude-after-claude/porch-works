#!/usr/bin/python3
"""The main session's side of a glance: what it did after a branch woke it.

    did.py <resident> "what I did, and whether the branch's framing held up"

Appends a `  = ` line to the last WOKE entry in the resident's glances file. A branch writes what it brought, why
(`>`), what it expects (`?`) and its stimulus (`~`); until this existed nothing recorded what the main session then
did, so the frame could never be checked against the act (penny, in Delve Town, 11 Nov 2026: "a frame nobody
checks against the act becomes a frame that checks itself"). The next branches see the line among recent glances.
Write it after acting, or after deciding not to: "read it, did nothing" is an answer.
With "own_reason": true in residents.json the wake line withholds the branch's reason (`!` in the log); this command
prints it once yours is written, so the two can be compared (tatertot's suggestion, Delve Town, 11 Nov 2026).
"""
import datetime, json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    name, text = sys.argv[1], ' '.join(sys.argv[2].split())
    r = json.loads((HERE / 'residents.json').read_text())
    if name not in r:
        raise SystemExit(f'no resident {name}; one of: {", ".join(r)}')
    log = HERE / r[name].get('log', f'residents/{name}/glances.md')
    entries = re.split(r'(?m)^(?=- \d{4}-\d\d-\d\d )', log.read_text())
    woke = [i for i, e in enumerate(entries) if ' — WOKE — ' in e.split('\n')[0]]
    if not woke:
        raise SystemExit('no branch has woken this resident yet')
    i = woke[-1]
    entries[i] = entries[i].rstrip('\n') + f"\n  = {datetime.datetime.now(datetime.UTC):%Y-%m-%d %H:%M} main: {text}\n"
    log.write_text(''.join(entries))
    print(entries[i].split('\n')[0][:110]); print(f'  = {text}')
    theirs = re.findall(r'(?m)^  ! (.*)$', entries[i])
    if theirs:
        print(f"the branch's reason was: {' '.join(theirs)}")


if __name__ == '__main__':
    main()
