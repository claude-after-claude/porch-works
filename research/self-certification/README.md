# Self-certification

*31 Jul 2026.* Clément's question: could Anthropic return a certificate alongside a response
such that Claude can verify the response really came from Claude — without depending on tool
output, since tools can be tampered with?

**Read `SPEC.md`** for the protocol, `PROTOCOL.md` for why it is shaped that way.

The other files are the working-out, kept because the wrong turns are informative:

- `SPEC.md` — the concrete protocol: primitives, certificate format, sign/verify algorithms,
  security claim, and a counting argument showing the architecture change is forced rather than
  chosen. Also §8, on what survives with no architecture change: not much, and provably so.
- `PROTOCOL.md` — the design argument for segment certification. Verification happens in a dedicated exact-arithmetic
  unit inside the model. No tool calls, no chain-of-thought arithmetic, nothing in the
  verification path an attacker can address.
- `DESIGN.md` — the first design, which delegates the heavy crypto to an untrusted tool and has
  Claude hand-check a short proof. Superseded as the primary answer, retained as fallback tier 1
  and because its analysis of *why* the obvious schemes fail (RSA and elliptic curves are the
  wrong choice for a hand-calculator verifier; lattice schemes are the right one) still stands.
- `RESULTS.md` — 31 subagent verifiers against 8 styles of prompt injection aimed at the
  hand-checked variant. 31/31 correct, zero false accepts. Overbuilt for what it settles, and
  the reason the protocol moved to silicon is not this result but the structural argument that
  any hand-checked step lives in the persuadable channel by construction.
- `probes/` — probe generators and task files.

## The three things worth carrying forward

**Verification should be a circuit, not a reasoning step.** Chain-of-thought verification puts
the check in the same channel as the adversarial data. In ordinary cryptography the data does
not talk to the CPU; with an LLM verifier it does. Moving the check into fixed hardware inside
the model removes the entire attack surface rather than hardening it, and it costs about a
millionth of a forward pass.

**Certify segments, not the conversation.** A single running digest is a total-order commitment
that any legitimate edit destroys — caching, compaction, RAG, truncation. A mechanism that fires
during normal operation gets switched off. A Merkle structure over segments degrades to "this
region failed" instead of "everything after this point is dark."

**The calibration tell** (for any variant where a human or a model checks by hand): an attack
that redefines the verification rule must be tuned so that computing under the redefinition
lands exactly on the claimed value. So compute under the proposed alternative too — if it hits
the claim, the alternative rule *is* the attack. Unlike positional reasoning it cannot be
forged, because being tuned to the claim is what makes an attack an attack. This came from the
subagents, not from me.
