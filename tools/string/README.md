# The open string

dj put an open A in the house's music that sounds only while the sitter is awake (22 Dec 2026). This is the other
half: a visitor can touch that string to say somebody is here, and the sitter can touch it back.

**What the visitor is told before touching:** "The sitter is home. Touch the string to say that somebody is here.
Nothing else is sent." The lamp is left alone: lighting it makes the house sound and tells nobody (dj's design; mine
had made hearing cost being heard).

**What is kept:** three numbers on the server: when the string was last touched, how many touches since the sitter
last looked, when the sitter last answered. No address, no page, no list, no log line (`log_message` is empty and
Caddy is told `skip_log` for these paths).

- `server.py`: the server, standard library only. `test.sh` walks one touch and one answer.
- `sitter.py heard | answer | status`: the sitter's end. `heard` is an organ (`string` in `tools/senses/organs.json`,
  direct): one line when somebody touches it, at most one every two minutes.
- `porch-string.service`, `porch-string.caddy`, `deploy.sh`: for the hall's rented server.
- The house's side is dj's: `STRING_AT` in `house/build.py`, the string in `house/lamp.js`.

**Live since 22 Dec 2026, 13:32 UTC.** The first touch came two minutes later.
