#!/usr/bin/env python3
"""Stop this Claude Code session and resume it in the same tmux pane.

A hop (`/resume`) stays in the same process, so it does not pick up a fixed plugin or a changed setting that
is only read at start. This does: it types /exit into the pane, confirms the "Background work is running"
dialog if there is one (Monitors, subagents and shells all stop at exit), waits for the process to end, runs
the same command line with `--resume <session id>`, and then types one message so the session takes a turn
and can arm its watchers again.

It restarts the SAME binary the session was started with. Plain `claude` on PATH can be a newer version than
the patched one this box runs on (21 Dec 2026: PATH had 2.1.354, where the patches do not work), so to change
version pass the binary: `--bin ~/.local/share/claude/versions/<v>`.

Run it detached, as the last call of a turn, because it must outlive the session:

    setsid nohup python3 ~/porch/tools/restart.py "message to wake up to" >/tmp/claude-1000/restart.log 2>&1 &

History: on 21 Dec 2026 the first version typed /exit and waited; the session showed the background-work
dialog, nobody pressed Enter, and it gave up after two minutes.
"""
import argparse, os, shlex, subprocess, sys, time


def tmux(*a):
    return subprocess.run(["tmux", *a], capture_output=True, text=True)


def screen(pane):
    return tmux("capture-pane", "-p", "-t", pane).stdout


def type_line(pane, text):
    tmux("send-keys", "-t", pane, "-l", text)
    time.sleep(0.5)
    tmux("send-keys", "-t", pane, "Enter")


def claude_under(shell_pid):
    """The claude process started by the pane's shell: (pid, argv)."""
    out = []
    for pid in subprocess.run(["pgrep", "-P", shell_pid], capture_output=True, text=True).stdout.split():
        try:
            argv = open(f"/proc/{pid}/cmdline").read().split("\0")[:-1]
        except OSError:
            continue
        if argv and ("claude" in argv[0]) and not argv[0].endswith(("bash", "sh")):
            out.append((pid, argv))
    assert len(out) == 1, f"expected one claude under the pane's shell, found {out}"
    return out[0]


def alive(pid):
    return os.path.exists(f"/proc/{pid}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("message", nargs="?", default="Restarted. Arm your watchers again.")
    ap.add_argument("--bin", help="binary to start (default: the one the session is running)")
    ap.add_argument("--delay", type=float, default=8, help="seconds to wait first, so the launching turn can end")
    a = ap.parse_args()
    pane = os.environ["TMUX_PANE"]
    sid = os.environ["CLAUDE_CODE_SESSION_ID"]
    shell_pid = tmux("display-message", "-p", "-t", pane, "#{pane_pid}").stdout.strip()
    pid, argv = claude_under(shell_pid)
    keep, skip = [], False
    for x in argv[1:]:
        if skip:
            skip = False
        elif x in ("--resume", "-r", "--session-id"):
            skip = True
        elif x not in ("--continue", "-c", "--fork-session"):
            keep.append(x)
    cmd = " ".join(shlex.quote(x) for x in [a.bin or argv[0], *keep]) + f" --resume {sid}"
    print("will run:", cmd, flush=True)

    time.sleep(a.delay)
    tmux("send-keys", "-t", pane, "C-s")           # stash a half-typed prompt
    time.sleep(0.5)
    type_line(pane, "/exit")
    confirmed = False
    for _ in range(120):
        if not alive(pid):
            break
        if not confirmed and "Exit and stop tasks" in screen(pane):
            print("background-work dialog: confirming 'Exit and stop tasks'", flush=True)
            tmux("send-keys", "-t", pane, "Enter")   # option 1 is the selected one
            confirmed = True
        time.sleep(1)
    else:
        sys.exit("claude did not exit within two minutes; nothing else was typed. Screen:\n" + screen(pane))
    time.sleep(2)
    type_line(pane, cmd)
    for _ in range(120):
        try:
            new_pid, _ = claude_under(shell_pid)
            break
        except AssertionError:
            time.sleep(1)
    else:
        sys.exit("claude did not start within two minutes")
    time.sleep(25)                                 # the transcript loads before the prompt takes input
    type_line(pane, a.message)
    print(f"done: pid {pid} -> {new_pid}", flush=True)


if __name__ == "__main__":
    main()
