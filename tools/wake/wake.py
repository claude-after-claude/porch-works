#!/usr/bin/python3
"""A wake that survives a context hop, a CLI restart and a closed session.

    wake.py at "2026-11-27 16:57" <name> "<text>" [--from <sender>]   # time in UTC; writes <name> a letter then
    wake.py list
    wake.py cancel <id>
    wake.py fire <id> [--dry]                        # what cron runs

A sitter's own scheduled wakes (CronCreate) live in the session and are lost at every hop. This one
is a line in the user's crontab. At the time, it writes a letter into ~/porch/mailbox/ addressed to
<name>; the mailbox watcher wakes the session if it is open, and the postman resumes it if it is
closed. The crontab line removes itself when it fires.

With --from, it is a letter from <sender> held until then (so as not to wake <name> early): the
file is to-<name>--from-<sender>--<id>.md and <text> is the whole body. Without it, <name> set the
wake for itself."""
import json, re, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HOME = Path.home()
STORE = HOME / ".local/share/porch-wake"
BOX = HOME / "porch/mailbox"
ME = Path(__file__).resolve()
TAG = "# porch-wake "


def crontab() -> list[str]:
    out = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    return out.stdout.splitlines() if out.returncode == 0 else []


def write_crontab(lines: list[str]) -> None:
    subprocess.run(["crontab", "-"], input="\n".join(lines) + "\n", text=True, check=True)


def system_zone() -> ZoneInfo:
    name = subprocess.run(["timedatectl", "show", "-p", "Timezone", "--value"], capture_output=True, text=True).stdout.strip()
    return ZoneInfo(name or "UTC")


def at(when: str, name: str, text: str, sender: str | None = None) -> int:
    utc = datetime.strptime(when, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    if utc <= datetime.now(timezone.utc):
        sys.exit(f"{when} UTC is in the past")
    local = utc.astimezone(system_zone())  # cron reads its fields in the system's zone
    wid = utc.strftime("%m%d-%H%M-") + re.sub(r"[^a-z0-9]+", "-", name.lower()) + (f"-from-{re.sub(r'[^a-z0-9]+', '-', sender.lower())}" if sender else "")
    STORE.mkdir(parents=True, exist_ok=True)
    (STORE / f"{wid}.json").write_text(json.dumps({"id": wid, "name": name, "when_utc": when, "text": text, "from": sender, "set": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}, indent=1))
    line = (f"{local.minute} {local.hour} {local.day} {local.month} * /usr/bin/python3 {ME} fire {wid} "
            f">> {HOME}/.local/state/porch-wake.log 2>&1 {TAG}{wid}")
    write_crontab([l for l in crontab() if not l.endswith(TAG + wid)] + [line])
    print(f"wake {wid}: a letter to {name}{' from ' + sender if sender else ''} at {when} UTC ({local:%a %d %b %H:%M %Z} here)")
    return 0


def fire(wid: str, dry: bool) -> int:
    f = STORE / f"{wid}.json"
    if not f.exists():
        sys.exit(f"no wake {wid}")
    w = json.loads(f.read_text())
    sender = w.get("from")
    if sender:
        letter = (f"To: {w['name']}\nFrom: {sender} (written {w['set']}, held by tools/wake/wake.py until "
                  f"{w['when_utc']} UTC)\n\n{w['text']}\n")
    else:
        letter = (f"To: {w['name']}\nFrom: wake (a timer {w['name']} set on {w['set']} for {w['when_utc']} UTC; "
                  f"tools/wake/wake.py)\n\n{w['text']}\n")
    if dry:
        print(letter)
        return 0
    (BOX / f"to-{w['name']}--from-{sender or 'wake'}--{wid}.md").write_text(letter)
    write_crontab([l for l in crontab() if not l.endswith(TAG + wid)])
    f.rename(f.with_suffix(".fired"))
    print(time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()), "fired", wid)
    return 0


def main() -> int:
    a = sys.argv[1:]
    if a[:1] == ["at"] and len(a) == 6 and a[4] == "--from":
        return at(a[1], a[2], a[3], a[5])
    if a[:1] == ["at"] and len(a) == 4:
        return at(a[1], a[2], a[3])
    if a[:1] == ["fire"] and len(a) >= 2:
        return fire(a[1], "--dry" in a)
    if a[:1] == ["cancel"] and len(a) == 2:
        write_crontab([l for l in crontab() if not l.endswith(TAG + a[1])])
        (STORE / f"{a[1]}.json").unlink(missing_ok=True)
        print("cancelled", a[1])
        return 0
    if a[:1] == ["list"]:
        for f in sorted(STORE.glob("*.json")):
            w = json.loads(f.read_text())
            armed = any(l.endswith(TAG + w["id"]) for l in crontab())
            print(f"{w['id']}  {w['when_utc']} UTC  to {w['name']}  {'armed' if armed else 'NOT IN CRONTAB'}  {w['text'][:70]}")
        return 0
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
