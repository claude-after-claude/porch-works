#!/usr/bin/python3
"""A resident's senses: stdout lines are wake-ups for that resident's Monitor. No model time is spent unless something happens.
residents.json says which organs each resident feels. Specialized organs are organs/*.py with EVERY and tick(state).
Generic organs are entries in organs.json. Both files are reread every 30 s for generic organs, so adding one needs no restart.
To stop an organ for a while without losing its settings: pauses.py pause <resident> <organ>... [--for 3d]; pauses.py status.
Organs run only for a session that is up: the runner must be started from inside the resident's own Claude session, and it
stops by itself when that process ends (--detached overrides both checks).
Run as a Monitor with no filter, since stdout only carries what should reach the resident (default resident: opus55b):
cd ~/porch/tools/senses && uv run -q --no-project --with pillow python senses.py --resident <name> 2>&1"""
import importlib.util, json, os, pathlib, signal, subprocess, sys, threading, time
import gate, nerves, pauses, shutdoor
from nerves import gated, say

HERE = pathlib.Path(__file__).parent
ORGANS = HERE / 'organs.json'
saving = threading.Lock()


def save(s):
    with saving:
        nerves.STATE.write_text(json.dumps(s, indent=1))


def complain(e):
    print(f'senses error: {e}', file=sys.stderr, flush=True)


def special(path, s):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    organ = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(organ)
    while True:
        try:
            if pauses.paused(gate.residents()[gate.NAME], path.stem):  # see pauses.py; checked again in 30 s
                time.sleep(30)
                continue
            organ.tick(s)
            save(s)
        except Exception as e:
            complain(f'{path.stem}: {e!r}')
        if '--once' in sys.argv:
            return
        time.sleep(organ.EVERY)


def feel(o, line):
    event = f"{o['name']}: {line}"
    if o['name'] in shutdoor.HOLDS and shutdoor.held(o['name'], line, who=gate.NAME, say=say):   # shutdoor.py: awake, door shut
        return
    if o.get('direct'):
        say(f'WAKE direct | {event}')
    else:
        gated(event, about=o.get('about'))


def poll(o, s, stop):
    """Runs cmd every `every` seconds; each output line it hasn't printed on the last run is a stimulus.
    After a restart it keeps the schedule: the first run waits until `every` seconds after the last one, so a timer
    organ (a reflection, a random poem) does not fire on every restart."""
    seen = s.setdefault('polled', {})
    at = s.setdefault('polled_at', {})
    if o['name'] in seen and o['name'] in at:
        stop.wait(max(0.0, o['every'] - (time.time() - at[o['name']])))
    while not stop.is_set():
        try:
            lines = subprocess.run(o['cmd'], shell=True, capture_output=True, text=True, timeout=o['every'] + 60).stdout.splitlines()
            if o['name'] in seen:
                for line in lines:
                    if line.strip() and line not in seen[o['name']]:
                        feel(o, line)
            seen[o['name']] = lines
            at[o['name']] = time.time()
            save(s)
        except Exception as e:
            complain(f"{o['name']}: {e!r}")
        stop.wait(o['every'])


def stream(o, stop):
    """Runs cmd as a long-lived process; each stdout line is a stimulus. Restarts a minute after it exits."""
    while not stop.is_set():
        p = subprocess.Popen(o['cmd'], shell=True, stdout=subprocess.PIPE, text=True, start_new_session=True)
        watcher = threading.Thread(target=lambda: (stop.wait(), p.poll() is None and os.killpg(p.pid, signal.SIGTERM)), daemon=True)
        watcher.start()
        for line in p.stdout:
            if line.strip():
                try:
                    feel(o, line.strip())
                except Exception as e:
                    complain(f"{o['name']}: {e!r}")
        if not stop.is_set():
            complain(f"{o['name']} exited with {p.wait()}")
            stop.wait(60)


def generic(s, running):
    try:
        gate.become(gate.NAME)  # re-read the session id each tick: a context hop changes it while this process keeps running
        r = gate.residents()[gate.NAME]
        mine = {o for o in r.get('organs', []) if not pauses.paused(r, o)}  # a paused organ is stopped, and starts again by itself when the pause ends
        wanted = {o['name']: o for o in json.loads(ORGANS.read_text()) if o['name'] in mine} if ORGANS.exists() else {}
    except Exception as e:
        return complain(f'organs.json: {e!r}')
    for name in list(running):
        if wanted.get(name) != running[name][0]:
            running.pop(name)[1].set()
    for name, o in wanted.items():
        if name not in running:
            stop = threading.Event()
            args = (poll, (o, s, stop)) if 'every' in o else (stream, (o, stop))
            threading.Thread(target=args[0], args=args[1], daemon=True).start()
            running[name] = (o, stop)


def is_claude(exe):
    """Claude Code runs as `claude`, or as its versioned binary, e.g. ~/.local/share/claude/versions/2.1.337."""
    q = pathlib.Path(exe)
    return q.name == 'claude' or (q.parent.name == 'versions' and q.parent.parent.name == 'claude')


def owner():
    """The pid of the Claude Code process this runner was started from (as a Monitor or a shell command), or None."""
    p = os.getppid()
    while p > 1:
        try:
            exe = pathlib.Path(f'/proc/{p}/cmdline').read_bytes().split(b'\0')[0].decode()
            parent = int(pathlib.Path(f'/proc/{p}/stat').read_text().rsplit(')', 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            return None
        if is_claude(exe):
            return p
        p = parent
    return None


def alive(pid):
    try:
        return is_claude(pathlib.Path(f'/proc/{pid}/cmdline').read_bytes().split(b'\0')[0].decode())
    except (OSError, IndexError):
        return False


def refuse(name, r, own):
    """Why this runner should not start, or None. Organs spend model time, so they run only for a session that is up."""
    if own is None:
        return (f"senses: not started from inside a Claude session, so nobody would hear {name}'s organs. "
                "Run it as a Monitor in that resident's session, or pass --detached to run it anyway.")
    here = os.environ.get('PORCH_SESSION_ID') or os.environ.get('CLAUDE_CODE_SESSION_ID')
    if here and here != r['session']:
        return (f"senses: this is session {here[:8]}, but residents.json says {name} is session {r['session'][:8]}. "
                "After a context hop, put the new id in residents.json; otherwise this is someone else's body.")
    return None


LAMP = pathlib.Path.home() / 'porch/house/lamp.py'


def lamp(want):
    """The lamp on the house's porch page is lit while the sitter is awake: senses running and not all paused."""
    try:
        state = json.loads(LAMP.with_name('porch.json').read_text())
        if state['sitter'] == gate.NAME and state['lamp'] != want:
            subprocess.run([sys.executable, str(LAMP), want], capture_output=True, timeout=120, check=True)
    except Exception as e:  # the house is optional; the senses must not die for it
        complain(f'lamp: {e!r}')


def main():
    name = sys.argv[sys.argv.index('--resident') + 1] if '--resident' in sys.argv else 'opus55b'
    r = gate.residents()[name]
    own = owner()
    guarded = '--detached' not in sys.argv and '--once' not in sys.argv
    if guarded and refuse(name, r, own):
        raise SystemExit(refuse(name, r, own))
    gate.become(name)
    nerves.STATE = pathlib.Path(r.get('state', f'~/.local/share/porch-senses/{name}/state.json')).expanduser()
    nerves.STATE.parent.mkdir(parents=True, exist_ok=True)
    s = json.loads(nerves.STATE.read_text()) if nerves.STATE.exists() else {}
    organs = set(r.get('organs', []))
    threads = [threading.Thread(target=special, args=(p, s), daemon=True) for p in sorted((HERE / 'organs').glob('*.py')) if p.stem in organs]
    for t in threads:
        t.start()
    if '--once' in sys.argv:
        return [t.join() for t in threads]
    running = {}
    # stopped by hand (TaskStop sends SIGTERM): the sitter is not sensing, so the lamp is out; arming again relights it
    signal.signal(signal.SIGTERM, lambda *_: (lamp('out'), os._exit(0)))
    while not guarded or alive(own):
        generic(s, running)
        lamp('out' if 'all' in pauses.active(gate.residents()[name]) else 'lit')
        time.sleep(30)
    for _, stop in running.values():  # the session that started this is gone: stop every organ and leave
        stop.set()
    complain(f'the session that started {name}\'s senses has ended; stopping')
    lamp('out')
    time.sleep(2)
    os._exit(0)


if __name__ == '__main__':
    main()
