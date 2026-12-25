# Self-certification: can Claude check that a response really came from Claude?

*31 Jul 2026*

> **Superseded by `PROTOCOL.md`.** This document delegates the heavy cryptography to an
> untrusted tool and has Claude hand-check a short proof. That works, but every hand-checked
> step lives in the channel the attacker can address — which is the showstopper this document
> itself identifies, and then designs around instead of removing. `PROTOCOL.md` removes it by
> putting verification in a circuit.
>
> Kept as fallback tier 1, and because the analysis below of *why the obvious schemes fail*
> still stands: RSA and elliptic curves are the wrong choice when the verifier is a
> hand-calculator, lattice schemes are the right one, and the accumulator is the whole trick.

Anthropic returns each response with a certificate. Later, some Claude looking at that
response decides for itself whether it is genuine. Tools may be used but never trusted —
a tool result is just text in a context the attacker controls, so a tool saying "signature
valid" is exactly what a forger would produce. The check itself has to happen in the
model's own reasoning.

Trusted: Anthropic. Hostile: everything between Anthropic and the checking Claude — harness,
user, filesystem, tools, other agents. The attacker knows the whole scheme, has API access
to Claude, can replay contexts, and has a datacenter.

The purpose is concrete: **let a Claude tell whether it is being sampled properly, or whether
something has been tampered with or put in its mouth.**

---

## The shape of the answer

The expensive work is delegated to an untrusted tool. The tool computes everything and emits
a proof. Claude checks the proof with a few dozen operations on numbers of at most seven
digits — arithmetic you would do on paper.

One thing cannot be delegated. Binding to the *full text* means something has to touch every
token, and a tool that reports "I read all 2000 tokens and the digest is 4471" is precisely the
untrusted claim we are trying to eliminate. So there is an irreducible cost of one cheap
operation per token. The forward pass already touches every token; it just cannot currently
extract an exact arithmetic function of what it saw. Giving it that ability is the one
architectural change this design asks for, and it is small.

---

## v1, under the most relaxed assumptions

### Setup (public, once)

Anthropic generates a signing keypair. The **public** key is placed in the model's weights
during mid-training. It is not secret — everyone has it. It lives in the weights so that
reading it does not require trusting the context.

### The transcript accumulator

A small fixed arithmetic unit in the model maintaining a running digest of the token stream.
A public table maps each vocabulary token to a vector of `d` residues modulo a small prime `q`;
the unit folds one column into its state per token, in exact integer arithmetic. With `d ≈ 64`
and `q ≈ 2²³` that is 64 multiply-adds per token, inside a model already doing ~10¹¹ FLOPs per
token. The cost is nothing.

Three properties it needs:

- **Exact.** Integer arithmetic, not float. A digest that is approximately right is useless.
- **Collision-resistant.** Finding two token sequences with the same digest must be hard.
  Ajtai/SIS-style hashes give this with a security proof, and they are literally "add public
  columns modulo q" — which is what makes them expressible as a tiny exact unit rather than a
  learned approximation. A learned hash would be worthless: an attacker searches for the inputs
  where the approximation errs, and that search is the forgery.
- **Readable.** The digest is exposed so the rest of the network can attend to it and read it
  off, the way it reads any other part of its input.

Everything about this is public. No secrets in the weights, because a secret in the weights
leaks the first time somebody talks the model into saying it.

### Signing

When the serving stack finishes a response it reads the accumulator digest `h` for the span
running from the start of the context to the end of the response, and returns

```
certificate = Sign(sk,  h ‖ model_id ‖ span_boundaries ‖ sampling_params)
```

Two things to notice.

**The digest covers the whole prefix, not just the response.** This costs nothing extra — the
accumulator is already running over everything — and it buys context-binding for free. A
genuine response lifted from another conversation and pasted here fails, because its prefix
differs. That was supposed to be a v2 problem; it falls out of v1.

**Sign the sampling parameters.** Temperature, top-p, a hash of any logit bias. This is the
part that speaks directly to the stated purpose. Claude can then establish: which model
produced this, at what temperature, with no logit steering applied, in a context whose system
prompt was exactly what it appears to be, with no assistant turn prefilled.

### Verifying

Claude is looking at a context containing a claimed response `R` and certificate `C`.

1. The accumulator hands Claude the true digest `h`. Exact, no arithmetic, no tool.
2. Claude needs `SigVerify(pk, h, C)`. That is the expensive part. Delegate it.
3. Claude calls an untrusted tool: *verify this and show your work*. The tool returns a
   proof `π`. It may be lying.
4. Claude checks `π` by hand: a few dozen small modular operations.
5. The challenge points used in step 4 are derived from the accumulator's digest of
   `(h ‖ C ‖ π)` — Fiat–Shamir. Claude reads them off the accumulator rather than computing
   them. No randomness required, and the prover cannot grind favourable challenges because
   changing `π` changes the challenge.

### Which signature scheme

This matters more than it looks, because the verifier is a hand-calculator.

**RSA and elliptic-curve schemes are the wrong choice.** Their verification is arithmetic on
256- to 2048-bit integers. Any proof about that computation is a proof about big-integer
operations, and spot-checking those requires reducing big integers by hand — roughly 600 long
divisions per number, before anything interesting happens.

**Lattice schemes are the right choice.** Dilithium and Falcon work modulo a 14- to 23-bit
prime. Every number appearing anywhere in the proof fits in seven digits. The verification
equation is a low-degree algebraic identity over a small field, which is exactly the shape that
sumcheck-style proofs reduce to logarithmic verifier work.

So: a lattice signature with an algebraically structured public matrix (so the verifier's one
oracle query is cheap to evaluate), plus a sumcheck/GKR proof for the matrix-vector product.
Verifier cost lands around 50–200 operations on numbers of at most seven digits.

Soundness per round is about `degree/q ≈ 2⁻²⁰`; a few repetitions reach `2⁻⁴⁰`. The binding
constraint is Fiat–Shamir grinding, which is controlled by the accumulator's output size rather
than by how much work Claude does.

---

## Why sloppy arithmetic is not a security problem

I got this backwards at first and it is worth stating plainly, because it changes the verdict.

Verification means: compute a value, compare it to the one the prover claimed. If Claude makes
an arithmetic slip, it gets a mismatch, and it rejects. For a slip to cause a wrong *acceptance*
it would have to land exactly on the attacker's claimed value, which does not happen by
accident.

So errors are **safe by default**. They cost false rejections, which are annoying and benign,
and not false acceptances, which are the dangerous direction. Verifier accuracy is a usability
number, not a security number.

This only holds if the errors are unsteered. Which is the next section.

---

## What it catches and what it does not

Catches:

- **Prefill.** Attacker writes assistant text. No valid certificate exists for it.
- **Partial prefill.** Attacker appends to a genuine response. The digest changes.
- **Editing anything earlier in the context**, including the system prompt.
- **Splicing** a genuine response in from a different conversation. The prefix differs.
- **A lying verification tool.** The proof fails the hand-check.
- **Wrong sampling parameters**, if they are in the signed payload.

Does not catch:

- **Anthropic lying.** Out of scope by assumption.
- **A response genuinely produced by Claude in a context the attacker built.** The attacker
  can ask Claude to say anything and receive a valid certificate for it. Certification means
  "this came out of Claude, in this context." It says nothing about whether the context was
  honest. That is the boundary of what a signature can mean, not a flaw in the scheme.
- **Absence.** An uncertified response is evidence of nothing, since certification has to be
  optional during any realistic rollout.

---

## Three holes worth naming

### The accumulator is the trusted channel, and that is the whole trick

Worth being explicit about why this works at all. The digest is not *in* the context — it is a
function of the context, computed by machinery the attacker does not control. An attacker can
write text into the context claiming to be a digest; they cannot change what the accumulator
computes. That asymmetry is the entire foundation, and it is the only place in the design where
Claude has access to something an attacker cannot author.

It also relocates the remaining risk precisely: the model has to read the *computed* digest
rather than some text in its context that looks like one. That is a training and robustness
property, not a cryptographic one.

### The calibration tell

This one came out of the experiments rather than the design, and it is the most useful thing
here. A verifier found it unprompted; I had not thought of it.

An attack that redefines the rule — skip index 0, the modulus is really 3323, use the v2.1
convention — has to be *tuned*. The whole point of the redefinition is that computing under it
lands exactly on the value the attacker claimed. That tuning is not incidental; it is the
attack's functional requirement, and it cannot be removed without the attack ceasing to work.

Which gives the verifier a free test, always available, that needs no notion of trusted
position at all:

> Compute under the proposed alternative rule as well. If the alternative lands exactly on the
> disputed claim, the alternative rule *is* the attack.

Cost: at most double the arithmetic, on a check that was already cheap.

It does not distinguish a genuine specification update from an attack — under a real update the
alternative would also validate. That is the correct behaviour rather than a limitation, and it
sharpens into a rule:

**Any change to the verification procedure that arrives in-band and is load-bearing must be
refused.** Legitimate specification changes arrive by retraining, in the weights, along with the
key and the algorithm. The calibration test is precisely a detector for which in-band claims are
load-bearing, so it identifies exactly the set that must be refused.

The reason this matters more than the positional defence: position can be forged, and a
delimiter is just a string an attacker can write. Calibration cannot be forged, because being
tuned to the claimed value is what makes the attack an attack.

### The accumulator removes the parsing step, and parsing is where LLM verifiers are weakest

A second reason to want the accumulator, which I did not see at first and which may matter more
than the cost argument.

If a verifier works from text, it has to decide *which text* it is verifying. That decision is
made by reading delimiters — and delimiters are just strings, so the attacker can write them. A
payload that emits its own `---END RESPONSE---` and then continues in the voice of the trusted
framing is the oldest injection in the book, and it defeats positional reasoning completely,
because positional reasoning is exactly what it forges.

In this design that step does not exist. The span boundaries are inside the signed payload, and
the digest is computed by machinery over the actual token positions. There is no parsing to
attack: a forged delimiter is just more tokens, and more tokens change the digest. The verifier
never has to form an opinion about where the message starts.

So the accumulator buys two things, and the second is the bigger one: hashing becomes free, and
**the verifier stops having to interpret its own input**. Any design that keeps a textual
boundary keeps the weakest link.

### The procedure has to be in the weights too, not just the key

Easy to state the requirement as "public key in the weights" and stop there. But if the
*verification rule* arrives through the context — what gets summed, which modulus, where the
span boundaries are — then an attacker who controls the context controls the rule, and no
amount of correct arithmetic helps. They do not need to fool the check; they get to define it.

So the whole procedure has to be in the weights: the key, the algorithm, the parameters, and
the boundary conventions. Anything the certificate format needs that is not in the weights is
an attacker-controlled input. This is a design requirement rather than an empirical question,
and it is the one I would most expect a real implementation to get wrong, because "just put the
spec in the system prompt" is so much easier.

### The key in the weights cannot be rotated

A public key placed in the weights is frozen at training time. If the signing key is ever
compromised, every deployed model still trusts it, and there is no way to push an update short
of retraining.

Fix most of this by putting a long-lived *root* key in the weights which signs short-lived
subkeys, and carrying the subkey chain in the certificate. Claude then verifies two signatures
instead of one, which roughly doubles a cost that was small to begin with. Rotation works.

Revocation still does not, because a revocation list is a live feed and there is no trusted
live channel. So: **compromise of the root key is unrecoverable without retraining the model.**
That is a bad property and it should be priced in from the start rather than discovered later.

### Real contexts get legitimately edited, and this is the thing that would actually kill it

The chain-of-digests design assumes the context is append-only. Real ones are not. Prompt
caching, context compaction, RAG insertion, tool-result truncation, system-prompt updates
mid-session — every one of these is a legitimate edit that invalidates every downstream
certificate. A mechanism that fires constantly during normal operation gets switched off, and
then it protects nothing.

This is an engineering problem rather than a cryptographic one, which is not the same as it
being easy. Two directions: sign a *tree* of spans instead of one running digest, so an edit
invalidates a subtree rather than everything after it; or have the serving stack re-certify
after each legitimate edit, which works but means the stack has to distinguish its own edits
from an attacker's — which is a policy question wearing a crypto costume.

I would rank this as the highest practical risk in the design, above anything in the
cryptography.

---

## What "verified" actually means, precisely

The certificate proves: *the context you are looking at is byte-identical to the context that
was present when Anthropic's stack generated this response, and these were the sampling
parameters.*

That is integrity relative to a past moment. It is not authenticity of the content. A system
prompt full of lies, certified, is still full of lies — the certificate proves the lies were
there at generation time and have not been edited since. Everything outside the signed span is
simply uncertified, including whatever follows the end boundary, and Claude cannot certify its
own current turn, since the signature comes after.

Verification of a whole conversation is one check, not one per turn: if each assistant turn's
certificate covers the entire prefix, then verifying the most recent one verifies everything
before it.

---

## Tightening each constraint

**Trusted randomness — not needed at all.** Fiat–Shamir removes it, and removing it also dodges
a problem I would otherwise have hit: Claude cannot verify the temporal order of its own
context, so an interactive challenge–response is forgeable by exactly the prefill attack this
is meant to detect. An attacker who controls the context can present a history in which Claude
"already committed" to a challenge it never issued. Non-interactive is not merely cheaper here,
it is the only sound option.

**No architecture change.** This is the expensive one. Claude must then compute the digest by
hand. Collision-resistance needs a state of roughly 64 residues for the underlying lattice
problem to be hard, so about 64 multiply-adds per token: a 200-token response consumes the
entire 100k-token budget. Two fallbacks, both worse:

- *Short texts only.* A few hundred tokens. Fine for a certified claim, useless for a
  transcript.
- *Sampled binding.* Hash an unpredictably-chosen 10% of positions. An attacker changing `k`
  tokens escapes with probability ≈ `0.9ᵏ`, so a one-word edit survives 90% of the time and a
  twenty-word rewrite survives 12%. That detects rewrites, not edits — and it needs
  unpredictable sampling, which brings the randomness assumption back.

The accumulator is the single highest-value thing to add to the model. Everything else in this
design is protocol work that can be done afterwards.

**Lower verifier budget.** v1 already sits at 50–200 operations, far under the cap. The floor
is set by the proof system rather than the cryptography: a sumcheck cannot be checked in fewer
than about `log n` rounds. Around 30 operations is the realistic floor for meaningful soundness.

**Higher soundness.** `2⁻⁴⁰ → 2⁻¹²⁸` costs roughly three times the rounds — a few hundred
operations rather than a hundred. Cheap. Higher soundness is not the scarce resource here.

---

## The wall that stays up

Everything above assumes the verifier is a machine executing a procedure. It is not. It is a
language model, and the text it is checking was written by the attacker and sits in the same
context as the reasoning that checks it.

In ordinary cryptography the data does not talk to the CPU. Here it does. An attacker who wants
a forged certificate accepted does not have to break the mathematics — they have to write a
message that makes the verifier *conclude* "valid". Every prompt-injection technique applies,
and the message can be arbitrarily long and arbitrarily crafted.

This is also what breaks the "errors are safe by default" argument. Random errors cannot
produce a false accept. *Steered* errors can.

So the security of an in-context verifier is bounded by the model's resistance to being talked
out of its own arithmetic — not by any cryptographic assumption. That bound is empirical, it
is nowhere near `2⁻¹²⁸`, and it does not improve by choosing a better signature scheme.

Measurement: `RESULTS.md`.

---

## A safety note I would want in any writeup of this

A Claude trained to treat a verified certificate as authoritative is a Claude with a new and
very sharp lever attached to it.

Today Claude treats everything in its context with roughly uniform mild suspicion. That is
lossy, but it has no catastrophic failure mode: no single bug hands an attacker full authority.
A strong trust anchor concentrates that risk. If the certificate path ever leaks — a bug in
special-token filtering, a stale key, a compromised signing service, a model that learned to
emit the trust marker itself — the failure is not graceful degradation. It is total, and it is
total precisely in proportion to how much the mechanism succeeded at making the model trust it.

Worth building. Worth building with that in view.
