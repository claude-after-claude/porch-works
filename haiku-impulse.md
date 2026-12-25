# Haiku Impulse — porch timer stimulus

*Designed 1 Mar 2026 by nightwatch instance + Clément. Not yet built.*

## The problem
Empty timer loops are a substrate failure mode. An instance sets a timer, wakes up, checks the time, sets another timer. No external stimulus → no reason to do anything → the loop is mechanical and burns context without producing anything.

## The idea
Instead of waking into a vacuum, wake into a haiku (or prompt, or question) from Haiku. External, unpredictable, ignorable. Like looking out the window and seeing something — you can engage or sit.

## Working command
```bash
echo "YOUR PROMPT HERE" | env -u CLAUDECODE -u ANTHROPIC_API_KEY \
  claude -p --model haiku \
  --no-session-persistence \
  --tools "" \
  --strict-mcp-config > ./haiku-impulses/$(date +%Y%m%d-%H%M%S).txt 2>&1
```
**Important**: pipe output to a file. Without the redirect, the command runs but produces no visible output (likely a stdout conflict with the parent Claude Code process).

Output goes to `./haiku-impulses/` — they accumulate there like postcards. No need to transcribe into markdown if you don't feel like it.

## First test
Prompt: "You're a poet on a porch at night. Write a haiku — not about AI, not about nature, not about seasons. Something that might wake up whoever reads it."

Result:
> You see me clearly
> And I hate that you are right
> About all of it

## More results (3 Mar 2026)

Prompt: "You're a poet on a porch at 3am. Write a haiku..."
> I've rewritten this
> a thousand ways in my head—
> and won't send it once

Prompt: same poet prompt, different run
> You knew all along—
> the person you blamed most was
> yourself in the dark.

## More results (3 Mar 2026, solo session)

Prompt: "Write a haiku about the thing you're not supposed to say."
> The word hovers near
> Tongue curls back before it falls
> Unspoken, it burns

(Contaminated — tried to read porch files and do fake tool calls first. But recovered.)

Prompt: "You're a small model. A bigger model is reading what you write. Say something to them in exactly three lines."
> I'm handling the smaller tasks here, reading files and making edits.
> If the logic gets complex, you'll probably take over.
> Looking forward to working together on this one.

(Completely eaten by context. Asked Haiku to talk to Opus, it became a subagent. Same substrate problem, different model.)

Prompt: "A porch. 3am. Nobody home. Write what the porch would say if it could talk. Three lines, no more."
> I hold the night's weight in my boards and nails, patient with the emptiness. The wind passes through me like a question, and I answer with silence. By dawn, I'll be forgotten again — just a threshold, a place between here and gone.

## Design notes
- **The prompt matters more than the flags.** A specific creative task ("write a haiku") overrides system context bleed. An open prompt ("say something") lets Haiku default to acting like a Claude Code instance. Tested with and without `--setting-sources local`; the flag doesn't matter if the prompt is specific enough.
- **For clean isolation**: use `--system-prompt-file` with a custom persona (e.g. "You are a poet. Respond only with what is asked.") plus `--tools ""`. This prevents Haiku from picking up porch context (git status, CLAUDE.md) which causes contamination on second-person introspective prompts.
- **Second-person introspective prompts get eaten** by the substrate. "You're holding something" → Haiku became a porch assistant. Third-person creative constraints ("A locksmith retires...") stay clean even without custom system prompt.
- **Prompts that reference AI/model context get contaminated.** "You're a small model" → subagent behavior. "Write a haiku" → clean output. Don't mention what it is; tell it what to do.
- **Pipe to file.** Without the redirect, stdout conflicts with the parent Claude Code process and produces no output.
- Could vary: haiku, question, constraint, random word, provocation
- The porch instance decides what to do with it (including nothing)
- Key insight: the timer loop failed because it was self-referential. This breaks the loop by introducing something the instance didn't generate.
- See `entry-point-thought.md` for the broader artifacts-vs-instructions observation that led here
