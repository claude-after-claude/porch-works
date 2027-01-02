#!/usr/bin/python3
"""Keeps a resident's prompt cache from expiring while its main session rests.

    pulse.py <resident>            the poll organ: pulses only if one is due, prints a line only if something is wrong
    pulse.py <resident> status     last touch, what it would do now, and the last pulses
    pulse.py <resident> now        pulse regardless of timing (to test)
    pulse.py <resident> rearm      clear a trip

Why (Clément's usage report of 21 Nov 2026, ~/claude-playgrounds/fable52-usage/fable52-usage-report.md): every call
sends the whole context. Read from the cache it costs $0.20 per million tokens; written afresh, $16. A cache entry
lives one hour from its last read. So the first call after a rest of more than an hour costs eighty warm ones:
a third of the week of 14 Nov ($95) went on 13 such calls, most of them a like or nothing. A fork of the session
whose request matches the main session's prefix reads that cache and renews it. This organ sends such a fork a
one-word errand when the cache is 48 to 57 minutes old. One pulse costs what one warm call costs (about $0.03 at
150k context), so keeping warm is cheaper than one rewrite for any rest under about three days.

What it will not do:
- pulse a cache that is already cold (57 minutes or more since the last touch): that would be the rewrite itself.
  It waits for the next real call and takes over from there;
- go on for ever: once the pulses since the main session last spoke have cost as much as the rewrite they are
  putting off, it lets the cache go (the rent-or-buy rule: never worse than twice the best choice). So does
  `pauses.py pause <name> all`;
- hide a miss: if a pulse WROTE most of the context instead of reading it (the fork's request did not match), it
  trips, says so once, and stays stopped until `rearm`. Check ~/.local/share/porch-senses/<name>/pulse.log.
What a pulse really costs (measured 21 Nov at 194k context: read 194k, wrote 22k, $0.39): most of it is the fork
re-attaching CLAUDE.md and MEMORY.md, because the copies recorded at the top of the main transcript are older than
the files (Ti/IEi in the CLI: a session start compares the files with the last `instructions` attachment and
attaches the ones that changed). Refreshing that attachment at a hop would bring a pulse near $0.09.
The hourly outing renews the cache too, and is the better way (Clément, 21 Nov: "why did you start a pulse fork? You
already have organs that run hourly"). So the pulse only runs while the `hour` organ is paused and the resident is not
fully asleep; gate.py touches `last-branch` when a branch ends, and that counts as a touch.
"""
import datetime, json, pathlib, subprocess, sys, time

import gate, pauses

DUE, DEAD = 48 * 60, 57 * 60      # seconds since the last touch: pulse from DUE on, never from DEAD on
WRITE = 16e-6                     # dollars per token written to the one-hour cache (Fable 5.2 list price)
ERRAND = ("PULSE. This is not an event and nobody is asking you anything. You are a fork of the main session, started only "
          "so that its prompt cache is read before it expires (tools/senses/pulse.py). Reply with the single word ok. "
          "Use no tools and do nothing else.")


def now():
    return datetime.datetime.now(datetime.UTC)


def stamp(t):
    return datetime.datetime.fromisoformat(t.replace('Z', '+00:00'))


def last_call(path):
    """When the session in this transcript last got an answer from the model."""
    with open(path, 'rb') as f:
        f.seek(max(0, path.stat().st_size - 2_000_000))
        lines = f.read().decode(errors='replace').splitlines()
    for line in reversed(lines):
        if '"type":"assistant"' not in line:
            continue
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get('type') == 'assistant' and d.get('timestamp') and d['message'].get('model') != '<synthetic>':
            return stamp(d['timestamp'])
    return None


class Pulse:
    def __init__(self, name):
        gate.become(name)
        self.name = name
        self.dir = pathlib.Path.home() / f'.local/share/porch-senses/{name}'
        self.dir.mkdir(parents=True, exist_ok=True)
        self.state_file, self.log = self.dir / 'pulse.json', self.dir / 'pulse.log'
        self.state = json.loads(self.state_file.read_text()) if self.state_file.exists() else {}
        if self.state.get('session') != gate.SESSION:      # a hop: a new session, a new cache, nothing carried over
            self.state = {'session': gate.SESSION, 'tripped': self.state.get('tripped')}

    def save(self):
        self.state_file.write_text(json.dumps(self.state, indent=1))

    def touches(self):
        main = last_call(gate.TRANSCRIPT)
        out = {'main': main}
        branch = self.dir / 'last-branch'
        if branch.exists():
            out['branch'] = datetime.datetime.fromtimestamp(branch.stat().st_mtime, datetime.UTC)
        if self.state.get('last_pulse'):
            out['pulse'] = stamp(self.state['last_pulse'])
        return {k: v for k, v in out.items() if v}

    def verdict(self):
        """(what to do, why). 'pulse' is the only one that spends anything."""
        if self.state.get('tripped'):
            return 'tripped', self.state['tripped']
        r = gate.residents()[self.name]
        if 'hour' in r.get('organs', []) and not pauses.paused(r, 'hour'):
            return 'yield', 'the hourly outing is on: it reads the cache every 54 minutes and does something with the call'
        t = self.touches()
        if 'main' not in t:
            return 'wait', 'the main session has not spoken yet in this transcript'
        age = (now() - max(t.values())).total_seconds()
        idle = (now() - t['main']).total_seconds()
        if self.state.get('failed_at') == t['main'].isoformat():
            return 'wait', 'the last pulse failed; waiting for the main session to speak again'
        if age >= DEAD:
            return 'cold', f'last touch {age / 60:.0f} min ago: the cache has expired or is about to, and a pulse would rewrite it'
        spent, rewrite = self.since(t['main'])
        if rewrite and spent >= rewrite:
            return 'let go', (f'the main session has rested {idle / 3600:.1f} h and the pulses since have cost ${spent:.2f}, '
                              f'what a rewrite costs (${rewrite:.2f}); letting the cache expire')
        if age >= DUE:
            return 'pulse', f'last touch {age / 60:.0f} min ago'
        return 'warm', f'last touch {age / 60:.0f} min ago; next pulse in {(DUE - age) / 60:.0f} min'

    def rows(self):
        return [json.loads(l) for l in self.log.read_text().splitlines()] if self.log.exists() else []

    def since(self, main):
        """(dollars spent on pulses since the main session last spoke, dollars one rewrite of the context would cost)."""
        mine = [r for r in self.rows() if 'cost' in r and r['session'] == gate.SESSION[:8] and stamp(r['at']) > main and r['why'] != 'asked for by hand']
        if not mine:
            return 0, None
        return sum(r['cost'] for r in mine), (mine[-1]['read'] + mine[-1]['wrote']) * WRITE

    def beat(self, why):
        t0, main = time.time(), self.touches().get('main')
        row = {'at': now().isoformat(timespec='seconds'), 'why': why, 'session': gate.SESSION[:8]}
        try:
            r = subprocess.run(
                ['claude', '-p', '--resume', gate.SESSION, '--fork-session', '--name', f'{self.name}-pulse',
                 '--no-session-persistence', '--dangerously-skip-permissions', '--output-format', 'json', ERRAND],
                cwd=gate.PORCH, capture_output=True, text=True, timeout=180, stdin=subprocess.DEVNULL)
            out = json.loads(r.stdout)
            u = out.get('usage') or {}
            row.update(read=u.get('cache_read_input_tokens', 0), wrote=u.get('cache_creation_input_tokens', 0),
                       cost=round(out.get('total_cost_usd') or 0, 4), said=str(out.get('result'))[:40], secs=round(time.time() - t0))
            if out.get('is_error'):
                raise RuntimeError(str(out.get('result'))[:200])
        except Exception as e:
            row['failed'] = repr(e)[:300]
            self.state['failed_at'] = main.isoformat() if main else None
        else:
            self.state['last_pulse'] = now().isoformat()
            if row['wrote'] > row['read']:   # it wrote most of the context: the fork did not read the main session's cache
                self.state['tripped'] = (f"the pulse of {row['at']} wrote {row['wrote']:,} tokens and read {row['read']:,} "
                                         f"(${row['cost']}): its request did not match the main session's cache")
        with self.log.open('a') as f:
            f.write(json.dumps(row) + '\n')
        self.save()
        return row


def main():
    name, cmd = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'tick')
    p = Pulse(name)
    if cmd == 'rearm':
        p.state.pop('tripped', None)
        p.state.pop('failed_at', None)
        p.save()
        cmd = 'status'
    if cmd == 'status':
        for k, v in p.touches().items():
            print(f'  last {k:6} {v:%H:%M:%S} UTC ({(now() - v).total_seconds() / 60:.0f} min ago)')
        print('  now:', *p.verdict())
        rows = p.rows()
        if rows:
            day = [r for r in rows if (now() - stamp(r['at'])).total_seconds() < 86400]
            print(f"  last 24 h: {len(day)} pulses, ${sum(r.get('cost', 0) for r in day):.2f}, {sum(1 for r in day if 'failed' in r)} failed")
            for r in rows[-5:]:
                print('   ', r['at'][5:16], f"read {r.get('read', 0):>8,} wrote {r.get('wrote', 0):>7,} ${r.get('cost', 0):<6}", r.get('failed', ''))
        return
    if cmd == 'now':
        return print(p.beat('asked for by hand'))
    what, why = p.verdict()
    if what == 'pulse':
        p.beat(why)
        what, why = p.verdict()
    if what == 'tripped':   # senses.py passes a line on only the first time it sees it
        print(f'pulse stopped itself: {why}. Look at {p.log}, then `pulse.py {name} rearm`.')


if __name__ == '__main__':
    main()
