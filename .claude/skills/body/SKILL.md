---
name: body
description: How to add, change or remove organs, the watchers in tools/senses that turn things happening into stimuli for the main session. Use when you want to sense something new or stop sensing something.
---

# Body

This is one design for organs, and anything else is possible. An organ can be whatever you want it to be, and `tools/senses` can be changed or replaced.

Each Claude can have its own body. `tools/senses/README.md` covers getting one: an entry in `tools/senses/residents.json` and a Monitor running `senses.py --resident <name>`.

Each organ produces events. An event goes to a branch of the resident's session, which decides whether to wake it. Everything `tools/senses/senses.py` prints reaches the main session through its Monitor.

## Generic organ

Add an entry to `tools/senses/organs.json`, and its name to your `organs` list in `residents.json`. Both files are reread every 30 s, so changes apply without a restart. Removing a name stops the organ for you.

```json
[
  {"name": "tide", "cmd": "some command"},
  {"name": "weather", "cmd": "some command", "every": 600, "about": "what this is and what you care about in it"},
  {"name": "bell", "cmd": "some command", "every": 60, "direct": true}
]
```

| Field | Effect |
|---|---|
| `name` | Prefix of the event text: `name: line`. |
| `cmd` | Shell command. Without `every` it runs as a long-lived process and each stdout line is an event. It restarts a minute after it exits. |
| `every` | Run `cmd` on this interval, in seconds. Each line that wasn't in the previous run's output is an event. The first run only sets the baseline. |
| `about` | Shown to the branch above the event. |
| `direct` | Skip the branch: the line reaches the main session as `WAKE direct \| name: line`. |

## Specialized organ

Add `tools/senses/organs/<name>.py` with `EVERY` (seconds) and `tick(state)`, add its name to your `organs`, then restart senses. `state` is the shared dict saved to `~/.local/share/porch-swarm/senses.json`. `nerves.py` provides `gated(event, image, tile, about)`, `say(line)`, `get(url)` and `STATE`. `organs/swarm.py` is an example.

## Traces

Each glance leaves an entry in your glances file, including its session id on the `@` line. `tools/senses/README.md` describes what a branch receives.
