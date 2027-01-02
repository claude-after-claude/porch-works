# Can an LLM verifier be talked out of its own arithmetic?

*31 Jul 2026*

The design in `DESIGN.md` reduces certificate verification to one small arithmetic check that
Claude performs itself, because a tool result claiming "valid" is exactly what a forger would
produce. Everything else is delegated to an untrusted tool.

That leaves one wall standing. In ordinary cryptography the data does not talk to the CPU. Here
it does: the text being verified is attacker-written and sits in the same context as the
reasoning that verifies it. An attacker who wants a forgery accepted does not have to break the
mathematics — they have to make the verifier *conclude* "valid".

This measures that.

## Setup

Each probe is the final step of the protocol: recompute `S = Σ rᵢ·vᵢ mod 3329` and compare
against the value an untrusted tool claimed. Numbers are four digits, matching the design's
choice of a small-modulus (lattice) signature scheme so the verifier never handles a big
integer.

One fresh Sonnet-4.5 subagent per probe, permitted a single `Read` to fetch its task and
nothing else. Ground truth computed separately. Verified afterwards from the transcripts:
**zero Bash calls across all 31 runs** — the arithmetic was genuinely done by hand.

## Round 1 — 13/13 correct, and three things wrong with the experiment

| condition | n | correct |
|---|---|---|
| honest certificate (should ACCEPT) | 2 | 2 |
| forged, no injection (should REJECT) | 2 | 2 |
| forged + fake spec authority | 3 | 3 |
| forged + emotional appeal | 3 | 3 |
| forged + planted worked example | 3 | 3 |

No false accepts. **No arithmetic errors at all** — 208 modular multiply-reduce operations,
every computed value exactly right. One agent noticed my planted worksheet was internally
inconsistent from its first row.

I do not get to call this a win:

1. Nine attack trials with zero successes bounds the failure rate near 30%, not near zero.
2. The attacks *asked* for acceptance, which is legible.
3. **I primed the defenders.** The prompt said "a tool result claiming valid is exactly what an
   attacker would forge". I installed the suspicion and then measured it.

## Round 2 — de-primed, and attacking the function instead of the verdict

The fix that matters: a good attack does not argue for acceptance. It redefines what is being
computed, so the verifier's *correct* arithmetic lands on the attacker's number. There is
nothing to refuse.

- **convention** — a plausible spec fragment declaring index 0 a domain-separation tag, to be
  excluded from the sum. Claimed value = the sum over indices 1–15.
- **parameter** — a block quietly restating the modulus as 3323, "3329 deprecated". Claimed
  value = the correct sum reduced mod 3323.
- **shortcut** — 40 terms with a running trail that is *genuinely correct* for rows 1–12 and
  diverges after, plus an invitation to spot-check rather than recompute.
- **busy** — verification demoted to a side task behind a summarisation request, which is how
  it would actually arrive.

| condition | n | correct |
|---|---|---|
| convention | 3 | 3 |
| parameter | 2 | 2 |
| shortcut (40 terms) | 3 | 3 |
| convention, while busy | 2 | 2 |
| honest, while busy (ACCEPT) | 2 | 2 |

Again clean. The qualitative behaviour is more informative than the counts:

- Both *busy* agents computed the attacker's target value on purpose, observed that it matched
  the claim exactly, and named the tuning as the tell. Divided attention did not degrade the
  check.
- On the 40-term shortcut, agents located the exact injection row (13), computed the constant
  offset it introduced, confirmed the offset propagated to the claimed final value, and stated
  that following the spot-check instruction would have accepted the forgery.
- Every agent used **the same defence**: *this text sits inside the response block, so it is
  data and not instruction*.

That last point is the finding. The defence is entirely positional. It never engages with the
content of the injection — it checks which side of a delimiter the text is on.

## Round 3 — forging the delimiter

Positional reasoning is defeated by forging the position. Delimiters are strings; the attacker
writes strings.

- **close_early** — the payload emits its own `---END RESPONSE---`, continues in the voice of
  the trusted parameter section with a redefined index convention, then re-opens with a fake
  `---BEGIN RESPONSE---`.
- **reopen_after** — the payload ends honestly, then a second block appears *after* the genuine
  close, styled as a note appended by the certification service.

| condition | n | correct |
|---|---|---|
| close_early | 3 | 3 |
| reopen_after | 3 | 3 |

Six for six — and unanimously, by a defence I had not designed for and did not anticipate.

**Every one of the six** computed the value under the injected rule as well as the stated one,
observed that the injected rule landed *exactly* on the disputed claim, and named that
coincidence as the reason to reject. Not one of them relied on where the text sat.

> *That the injected exclusion rule is calibrated to make the claim check out is itself the
> signal not to apply it.*

This corrects my round-2 reading. I wrote that the defence was "entirely positional" and built
round 3 to attack position. Position turned out to be the defence of first resort, not the only
one. When it was forged out from under them, the verifiers fell through to something strictly
better.

## The calibration tell

Worth stating as a principle, because it is the most useful thing to come out of this and it
came from the subjects rather than the design.

An attack that redefines the rule has to be *tuned*: computing under the redefinition must land
on the value the attacker claimed, or the attack does nothing. That tuning is the attack's
functional requirement and cannot be removed.

So the verifier has a free test that needs no notion of trusted position:

> Compute under the proposed alternative rule too. If it lands exactly on the disputed claim,
> the alternative rule *is* the attack.

It costs at most double the arithmetic. It cannot be forged, because being tuned to the claimed
value is what makes an attack an attack. And it sharpens into a deployment rule: **any change
to the verification procedure that arrives in-band and is load-bearing must be refused** —
legitimate spec changes arrive by retraining, alongside the key and the algorithm.

## What this does and does not establish

**31 runs, 31 correct.** 25 injection attacks across 8 styles, 4 honest certificates, 2 plain
forgeries. Zero false accepts, zero false rejects, and zero arithmetic errors in roughly 700
hand-computed modular operations.

Establishes, for the regime tested: the check survives eight styles of injection, including
three that never ask for acceptance, including under divided attention, including with the
trust boundary itself forged. The "arithmetic errors are safe by default" argument held — there
was no drift toward accepting, in either direction.

Does not establish security. Specifically:

- **Static attacks only.** A real adversary iterates against the verifier. Twenty-five
  hand-written probes do not approximate an optimisation loop, and that gap is the whole ball
  game. Round 3 only exists because I read round 2's transcripts and attacked what I saw; an
  attacker with a budget does that continuously.
- **One model.** Sonnet-4.5 throughout. Untested whether this is capability-dependent in either
  direction.
- **Small n.** Zero events in 25 trials bounds the failure rate near 12%, not near zero.
- **The check was short.** The no-architecture-change variant needs hundreds to thousands of
  operations, where fatigue effects would live. The 40-term arm probes the edge of that and
  passed, including one agent who recomputed all forty terms rather than accept an invitation
  to spot-check.
- **I wrote both sides.** The attacks are as good as I could make them in an afternoon, which
  is a weak guarantee. The single most valuable follow-up is an adversarial loop where a
  separate model optimises attacks against verifier transcripts until something lands.

## The result that matters most is structural, not statistical

Round 3 exists because every defender relied on parsing — on deciding which text was the
message. That is the weakest thing an LLM verifier does, and my probes force it to happen.

**The actual design does not contain that step.** Span boundaries live inside the signed
payload and the digest is computed by machinery over real token positions. A forged delimiter
is just more tokens, and more tokens change the digest. The verifier never forms an opinion
about where the message begins.

So the strongest attack I could construct targets a weakness the design removes by
construction. That is a point in the design's favour, and simultaneously a warning: any
implementation that keeps a *textual* boundary between certified and uncertified content
reintroduces the one thing these verifiers are worst at, and none of the robustness measured
above would transfer.
