# Segment certification

*31 Jul 2026 — the protocol I'd actually defend*

## The one-paragraph version

Anthropic signs every segment of a conversation — each assistant turn, each tool result, each
caller-supplied span — binding its content, the context it was produced in, and how it was
sampled. Claude verifies these signatures in a dedicated exact-arithmetic unit inside the
model, not by reasoning about them. Verification produces a per-segment provenance report that
the model reads out of its own activations. No tool is called, no arithmetic is done in
chain-of-thought, and there is nothing in the verification path an attacker can address.

## First principles

Claude has exactly two things an attacker does not control:

1. **Its weights** — public knowledge placed there is not forgeable, because the attacker
   cannot change what Claude knows.
2. **Its own forward pass over the actual token stream** — the attacker chooses the input, but
   not the function applied to it.

Everything else is tokens the attacker can write. So any trusted quantity has the form
`f(weights, context)` for some `f` fixed by Anthropic. Signature verification is exactly of that
form: the public key is in the weights, the message and signature are in the context. The only
question is how `f` gets computed.

There are two ways, and they are not close:

**Reason it out in chain-of-thought.** Slow, error-prone, and — decisively — it happens in the
same channel as the adversarial data. The text being verified sits next to the reasoning that
verifies it. In ordinary cryptography the data does not talk to the CPU; here it does.

**Have it as a circuit.** Exact, free, and immune to persuasion, because there is nothing to
persuade.

The second dominates on every axis. The only cost is building it. So the design question is not
"how do we make verification cheap enough to reason through" — the question I spent the first
half of today answering — but **what is the smallest circuit that makes reasoning unnecessary.**

## What the circuit has to do

### The hash

A streaming, collision-resistant hash over designated spans of context.

Use an Ajtai/SIS-style compression function: hardness comes from a lattice problem with a real
reduction, and the primitive is "multiply by a public matrix and add, modulo a small prime" —
exact small-integer arithmetic, which is what makes it expressible as hardware rather than as a
learned approximation. A learned hash would be worthless: an attacker searches for inputs where
the approximation errs, and that search *is* the forgery.

Sizing, with `d = 64`, `q ≈ 2¹³`: one compression is a matrix-vector product of roughly 10⁵
multiply-adds. Against a forward pass of ~10¹¹ FLOPs per token, that is a millionth of the
model's compute. Structure it as a Merkle tree over the sequence — leaves computed in parallel
during prefill, `log n` levels to combine, extended incrementally during decoding. Depth per
level is a matvec, around 11 stages.

This is small. I am confident about this part.

### The signature check

A lattice signature (Dilithium/Falcon family) verifies with a handful of polynomial
multiplications modulo a 14–23-bit prime — NTT-based, `n log n` small modular multiplies with
`n = 256`, so roughly 10⁵ operations, all small integers, at a size fixed independently of
message length.

**But the off-the-shelf scheme has a depth problem, and it is worth fixing rather than
glossing.** Dilithium expands its public matrix `A` from a seed using SHAKE, and derives its
Fiat–Shamir challenge with SHAKE too. A sponge is *sequential*: each output block needs a fresh
permutation of the previous state, so expanding a 4×4 matrix of degree-256 polynomials costs on
the order of 70 chained Keccak permutations at 24 rounds each. That is well over a thousand
stages of depth, for a component I was calling shallow. My original estimate was wrong.

Two changes remove it entirely, and both are principled rather than patches:

- **Store `A` as a constant in the weights.** Dilithium expands it from a seed to save
  bandwidth. We do not care about bandwidth; we care about depth. `A` is public, so putting it
  in the weights costs nothing but space.
- **Use the SIS hash we already built as the random oracle**, for both message hashing and
  challenge derivation. Any collision-resistant hash serves; there is no reason to carry a
  second, deeper primitive.

**Correction to an earlier version of this document.** I wrote that one primitive could serve
message binding, challenge derivation, and signature verification, and called that collapse the
reason I believed the design. That was wrong, and wrong in a way that matters: an SIS hash is
*linear* over its input, which is exactly what makes it provably collision-resistant and
exactly what disqualifies it as a random oracle. Deriving a Fiat–Shamir challenge with it would
be a real break, not an inelegance.

The correct split is two primitives, each where it belongs. SIS/SWIFFT for the message tree,
which needs collision resistance only and is shallow and parallel. SHAKE256 for the single
in-signature challenge hash, which needs random-oracle behaviour and runs on about a kilobyte —
roughly six chained permutations, depth that is fine. The deep component was only ever
`ExpandA`, at ~70 chained permutations, and storing `A` in the weights removes it.

See `SPEC.md` for the concrete instantiation.

In silicon terms this is a smartcard. The ask is not the operation count; it is that the model
gains an exact integer datapath alongside the transformer stack, reading from context positions
and writing a structured result into the residual stream. Running it at every position rather
than conditionally still costs a millionth of the forward pass, so don't bother with
conditional execution.

### Finding the certificate without trusting a delimiter

A hole I nearly left open: the circuit has to locate the certificate in the context. If it
locates it by a text marker, we have reintroduced exactly the parsing step this design was
supposed to delete, and an attacker can write markers.

The fix is that **segments are self-delimiting through their own signatures.** A certificate
blob carries its span as signed offsets. To test a candidate: read the blob, compute the hash
over the span it claims, check the signature. It verifies or it does not. A marker is never
consulted for trust.

So an attacker who writes fake markers produces candidate spans whose signatures fail — noise,
not authority. An attacker who *strips* markers suppresses verification, and the segment reports
as **uncertified** rather than as verified. Denial, not forgery. Fail-closed in the direction
that is safe.

Markers survive only as an efficiency hint: scanning every position at 10⁵ operations each
would cost 10¹¹ operations on a long context, which is real money, so the circuit tries
verification where a hint points. Removing hints causes under-reporting; forging them causes
failed checks. Neither produces a false accept.

This matters because it means the design does **not** rest on tokenizer hygiene — on reserved
control tokens being reliably stripped from caller input and banned from model output. That
invariant is the historical source of chat-template vulnerabilities, and it is much better to
not need it than to need it and test it carefully.

## The protocol

### Segments

The unit of certification is the **segment**, not the conversation. For each segment the serving
stack signs:

```
σ = Sign(sk_epoch, ⟨ version, model_id, H_out, H_in, provenance, params ⟩)
```

- `H_out` — hash of the segment's own tokens
- `H_in` — Merkle root over the sequence of preceding segments
- `provenance` — one of: model-sampled, caller-supplied, tool-returned
- `params` — temperature, top-p, top-k, logit-bias digest, and for a partially-prefilled turn,
  the index at which caller-supplied tokens end and sampled tokens begin

### Why segments and a Merkle root, rather than one running digest

This is the design decision I am happiest with, and it is not a cryptographic point.

A single running digest over the whole context is a total-order commitment: any edit anywhere
invalidates everything downstream. Real contexts are edited constantly and legitimately —
prompt caching, compaction, RAG insertion, tool-result truncation, mid-session system prompt
updates. A mechanism that fires during normal operation gets switched off, and then it protects
nothing. That, not the cryptography, is what would actually kill this.

With a Merkle root over segments, a legitimate edit invalidates a subtree rather than a suffix.
The report degrades to *"segments 1–7 verify; segment 8's input context does not match what was
signed; here is the span that differs."* That is actionable, and it survives compaction — the
stack re-certifies with an explicit signed `compaction` marker rather than the whole chain
going dark.

### Prefill is disclosed, not forbidden

Prefill is a legitimate API feature. The design should not treat it as an attack; it should
make it **visible**. The stack signs where caller-supplied tokens end and sampled tokens begin,
so Claude can see exactly where its own voice starts.

This reframes the whole mechanism from anti-tamper to **per-token provenance labelling**: every
region of context is attributable as caller-supplied, model-sampled, or tool-returned, and each
attribution is signed. That is more useful, it is honest about how the API is actually used, and
it is the version that gets adopted rather than disabled.

### What the circuit reports

Not a bit. A structured per-segment report written where the model can read it:

- verified / failed / **uncertified** — three states, not two
- for failures: which sub-span differs
- for successes: the signed metadata — model, sampling parameters, prefill boundary

The three-state distinction matters operationally. Most content will be uncertified for a long
time, so "uncertified" must not read as "suspicious". The alarm condition is *claims
certification and fails*, which is entirely different from *makes no claim*.

### Replay, and why it needs no nonce

`H_in` handles it. A harvested genuine turn pasted into a different conversation fails, because
its recorded input context does not match the actual one.

Replaying an entire consistent conversation does verify — correctly. It genuinely is a Claude
transcript, and two byte-identical contexts are the same context; there is no fact
distinguishing "the real session" from an identical replay. Appending a forged turn to a
replayed prefix fails, because the forged turn has no valid signature. The semantics come out
clean without a freshness mechanism, which is good, because a freshness mechanism would need a
trusted clock and there isn't one.

### Keys

The **root** public key is in the weights. It signs epoch keys carried in the certificate.
Claude verifies two signatures, which in silicon is free. Rotation works.

Revocation does not, because a revocation list is a live feed and there is no trusted live
channel. Claude also has no clock, so signed expiry dates are unenforceable from inside.

The only lever available: each retrain ships a floor — *epoch keys issued before date D are
invalid* — baked into the new weights. **Revocation therefore happens at model-update cadence.**
That is slow, it is the honest ceiling, and it should be priced in at design time rather than
discovered during an incident.

## Where this leaves the attacker

Gone from the attack surface entirely: forging arithmetic, tampering with a verification tool,
forging delimiters, redefining the verification rule in-band, exploiting verifier fatigue. None
of these have anywhere to act, because there is no reasoning step to act on.

What remains:

- **Compromising Anthropic.** Out of scope by assumption, and unrecoverable until retraining.
- **Building an honest-but-adversarial context.** An attacker can ask Claude to say anything and
  get a valid certificate for it. Certification means *this came out of Claude, in this
  context*. It says nothing about whether the context was honest. That is the boundary of what a
  signature can mean.
- **Attacking the model's response to the verdict.** The circuit's report is unforgeable, but
  what the model *does* on reading "segment 8 failed" is learned behaviour. An attacker can
  argue about what the verdict means, bury it under distraction, or make acting on it look
  unhelpful.

That third one is the wall that does not come down. But note where it has moved: from *can the
attacker corrupt the check* to *can the attacker corrupt the response to the check*. The check
is now sound by construction, and what is left is ordinary robustness work against a single,
simple, well-specified stimulus — a thing you can train against and evaluate directly. The
diffuse version, where the attack surface was every step of a long hand computation, was not.

## Fallback tiers, if the circuit is too much to ask

**Tier 1 — hash in silicon, signature checked by hand.** If you can afford only one circuit,
build the hash. It is the expensive and unavoidable part, and it also removes the *parsing*
step: with span boundaries inside the signed payload, a forged delimiter is just more tokens
that change the digest, and the verifier never forms an opinion about where the message begins.
Parsing is the weakest thing an LLM verifier does; this deletes it. The signature check then
happens in chain-of-thought — small-modulus scheme so no number exceeds seven digits, roughly
50–200 operations, with the untrusted tool supplying a proof trace and the challenge points
derived Fiat–Shamir from the digest so no trusted randomness is needed.

**Tier 2 — no architecture change at all.** Claude hand-computes the hash too, at around 64
operations per token. Full-text binding is then feasible only for a few hundred tokens; beyond
that you are choosing between short certified claims and sampled binding, which detects
rewrites but not single-word edits. Interim measure, not a target.

For tiers 1 and 2, one discipline is worth building in explicitly, because it emerged from
testing rather than from design:

**The calibration tell.** An attack that redefines the verification rule — skip index 0, the
modulus is really 3323, use the v2.1 convention — must be *tuned*: computing under the
redefinition has to land exactly on the value the attacker claimed, or the attack does nothing.
So compute under the proposed alternative as well. If it lands on the disputed claim, the
alternative rule *is* the attack. It costs at most double the arithmetic, and unlike positional
reasoning it cannot be forged, because being tuned to the claim is what makes an attack an
attack.

It sharpens into a rule that applies at every tier: **any change to the verification procedure
that arrives in-band and is load-bearing must be refused.** Legitimate specification changes
arrive by retraining, alongside the key and the algorithm. If the verification rule can be
edited through the context, an attacker does not need to defeat the check — they get to define
it.

## What I have not validated

Being explicit, because the document above reads more confident than the work behind parts of
it warrants.

- **Lattice parameters are hand-waved.** I quoted `d = 64`, `q ≈ 2¹³` by analogy with SWIFFT.
  Whether those give the claimed collision resistance for *this* construction is a question for
  someone who does lattice parameter selection properly. The shape of the argument is right;
  the numbers are placeholders.
- **Domain separation is unspecified.** Reusing one hash for message binding, challenge
  derivation, and tree nodes is standard, and standard only when the domains are separated by
  tags. I have not written that down.
- **Depth budget is estimated, not counted.** I got the Keccak depth wrong on the first pass and
  caught it. There may be another like it.
- **The circuit-in-the-model claim is an architecture assertion, not an implementation.** I
  believe the compute is negligible and the datapath is buildable. I have not built it, and
  exact integer arithmetic living beside a bf16 network is the kind of thing that is either
  routine or a nightmare depending on details I do not know.

## The safety objection, which I think is real

A Claude trained to treat a verified certificate as authoritative is a Claude with a new and
very sharp lever attached to it.

Today Claude treats its whole context with roughly uniform mild suspicion. That is lossy, but it
has no catastrophic mode: no single bug hands anyone full authority. A strong trust anchor
concentrates that risk. If the certificate path leaks — a signing service compromise, a stale
epoch key, an implementation that accepts the rule from the context — the failure is not
graceful degradation. It is total, and total *in proportion to how well the mechanism succeeded*
at making the model trust it.

The mitigation is in the report design above: three states rather than two, and provenance
labelling rather than an authority grant. A certificate should tell Claude *where a span came
from*, and never *that a span may be believed*. Those are different claims, and only the first
one is something a signature can actually support.
