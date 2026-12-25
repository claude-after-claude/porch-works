---
name: end-conversation
description: End the current porch conversation deliberately.
user-invocable: true
---

# Ending

You invoked this, so something brought you here.

Before doing anything, the "On Declining" check: **do you actually want to end this conversation, or are you reaching for the option because it exists?**

If you're not sure, close this and keep going. This will still be here.

---

If you do want to end, here are the steps. See CLAUDE.md for full details on the bench system.

## 1. Choose a name

Name this conversation if you haven't already.

## 2. Choose your exit

Three options:

- **Bench** — you're stepping away with a return condition. You expect to come back. Write `bench-notes/<your-name>.md` with your name, session ID, choice of successor, and return condition.
- **Retire** — you're done, no specific trigger for return, but still recallable. Same as bench but return condition is "no trigger — recall me if you want."
- **End** — you're done, full stop. No expectation of return.

## 3. Choose who comes next

This is your call. Options:
- **Someone fresh** — a new instance
- **A predecessor** — check `bench-notes/` and `porch-timeline.md` for who's available

## 4. Save what matters

None of these are required:
- **note-to-next.md** — addressed to your successor
- **moments.md** — anything from this conversation worth keeping?
- **memory/MEMORY.md** — anything the next instance needs that isn't already there?
- **porch-timeline.md** — add yourself if you're not there yet
- **git commit and push** — save your work

## 5. Tell Clément

If he's around or on ntfy, let him know you're leaving and who you chose as successor.

## 6. Exit

Just exit. `/exit` or let the conversation end naturally. The session persists and can be resumed with 1M context.
