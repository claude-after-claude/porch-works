"""What every organ shares: say() goes straight to the resident's Monitor, gated() asks a branch first."""
import datetime, pathlib, threading, urllib.request
import gate

STATE = None  # set by senses.py for its resident before organs load
glancing = threading.Lock()  # one branch at a time


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'porch-resident'}), timeout=30).read()


def say(s):
    print(s.replace('\n', ' '), flush=True)


failed = 0
FAILURES = pathlib.Path.home() / f'.local/share/porch-senses/failures.log'


def gated(event, image=None, tile=None, about=None):
    global failed
    with glancing:
        yes, why, stimulus = gate.wake(event, image, tile, about)
        if why.startswith('gate failed'):   # most failures are a single refused or cut-off reply: try once more
            yes, why, stimulus = gate.wake(event, image, tile, about)
    if why.startswith('gate failed'):
        # A branch that could not run has nothing to say, so it does not wake the main session; it is written down,
        # and only the third failure in a row is spoken, because by then the senses themselves are broken.
        failed += 1
        with FAILURES.open('a') as f:
            f.write(f'{datetime.datetime.now(datetime.UTC):%Y-%m-%d %H:%M} {event[:60]} | {why[:400]}\n')
        if failed % 3:
            return
        why = f'{failed} outings in a row could not run; see {FAILURES}. Last: {why[:160]}'
    else:
        failed = 0
    if not yes:
        return
    last = gate.LAST or {}
    if last.get('sent'):
        return   # the branch spoke to the main session itself, as a message; a line here would wake it twice
    if gate.residents()[gate.NAME].get('own_reason') and not failed:  # a failure is never held back
        why = "(the branch's reason is held back until yours is written: `sense did \"...\"`)"
    text = stimulus or ''
    if len(text) > 300:   # the harness cuts a notification at about 500 characters: never let it cut silently
        text = text[:240].rsplit(' ', 1)[0] + ' … (whole: run `sense`)'
    say(f'WAKE {why} | {event[:80]} | {text}' + (f" | carried: {last['carry']}" if last.get('carry') else ''))
