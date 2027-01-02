# Segment Certification Protocol — concrete specification

*31 Jul 2026. Draft 1.*

`PROTOCOL.md` argues the design. This is the protocol: parameters, formats, algorithms,
security claim, and the places where I know the spec is still thin.

---

## 0. Why an architecture change is forced

Before the spec, the bound that determines its shape.

**Claim.** Let `V` be a verifier that accepts genuine `(text, cert)` pairs and rejects, with
probability at least `1 − ε`, any pair whose text differs from the certified text in a single
adversarially chosen token position. Then `V` must perform `Ω((1−ε)·N)` *exact* operations on
the text, where an exact operation is one whose result is causally determined by a specific
token's identity.

**Argument.** Suppose `V`'s exact computation depends on only `k` positions. If the set of
positions is fixed or predictable, the adversary edits a position outside it and `V` cannot
distinguish; soundness is zero. If the set is drawn unpredictably, a single-token edit escapes
with probability `1 − k/N`, giving `ε ≥ 1 − k/N`, hence `k ≥ (1−ε)N`.

**Every alternative route hits the same wall.** Delegating verification to an untrusted prover
via an interactive proof or SNARK does not help: the verifier's residual obligation is to bind
the *input*, which means evaluating a commitment to the input at a challenge point, and that is
`Ω(N)`. Proof systems reduce the cost of checking a *computation*, never the cost of knowing
what the computation was run on. That is precisely the part in dispute here.

**Consequence.** Claude's forward pass already performs `N` exact operations over the token
stream. The obstacle is not that the work is undone; it is that the results are not exposed in a
form the model can use exactly. So the minimal change is **an exact readout of a streaming
hash**, and it is forced by counting rather than chosen for convenience.

This also fixes the tiering. Tier 0 puts signature verification in the circuit too, which is
strictly better because it removes the persuadable channel — but that part is a choice. The hash
readout is not.

---

## 1. Primitives

Two, each where it belongs. An earlier draft used one for both and was wrong: an SIS hash is
linear over its input, which is what makes it provably collision-resistant and what disqualifies
it as a random oracle.

### 1.1 `TH` — tree hash (collision resistance only)

A SWIFFT-family compression function in a Merkle tree. Parameters derived below rather than
borrowed, because the published SWIFFT set does not fit a 2-to-1 tree.

**Why the tree, and not a running accumulator.** This is the load-bearing structural decision
and it is *not* about efficiency. SWIFFT is linear in its input — that is what gives it a
security reduction, and it is also what makes Wagner's generalised birthday algorithm the
relevant attack. Wagner solves a `k`-sum over `n` bits with lists of size `≈ 2^(n/(1+log k))`,
so the attack gets cheaper the more independent positions the adversary may vary at once.

A running linear accumulator over the whole message lets the adversary choose `k` up to the
message length, which is fatal (§8). **A tree bounds `k` to the input width of a single
compression.** That bound is the entire reason the construction survives, and it is why the
parameters below are chosen the way they are.

**Parameters.** Ring `Z_p[x]/(xⁿ + 1)` with `p = 257`, `n = 128`. (`p − 1 = 256`, so `Z₂₅₇`
contains elements of order 256 and length-128 FFTs exist.) Input `m = 17` binary polynomials,
so 2176 input bits; output `n` elements of `Z_p`, ≈ 1025 bits.

`Compress(x₁…x₁₇) = Σᵢ âᵢ ⊙ FFT(xᵢ)`, inverse-transformed — the standard SWIFFT structure with
public random `aᵢ`.

**Security.** Collision resistance reduces to worst-case shortest-vector problems on ideal
lattices. Against Wagner: target 1025 bits, adversary splits 2176 input bits into `k` lists of
`2176/k` bits.

| `k` | list size available | list size Wagner needs | attack? |
|---|---|---|---|
| 8 | `2²⁷²` | `2^(1025/4) = 2²⁵⁶` | yes, at ≈ `2²⁵⁶` |
| 16 | `2¹³⁶` | `2^(1025/5) = 2²⁰⁵` | no — lists too small |

Best case for the adversary is `k = 8` at `≈ 2²⁵⁶`, comfortably above the 128-bit target. This
is why `n = 128` rather than SWIFFT's published `n = 64`: at `n = 64` the output is ~512 bits,
`k = 8` needs `2¹²⁸`, and 2176 input bits split 8 ways gives exactly `2²⁷²` — the attack lands
at `2¹²⁸` and the margin vanishes. The published SWIFFT parameters sit deliberately at that
boundary (its authors claim ≈ `2¹⁰⁶`); a 2-to-1 tree needs wider input than SWIFFT's 1024 bits,
which eats the margin, so the dimension has to grow to pay for it.

**Chaining width.** Node values are the full 1025-bit output — no truncation. Two children plus
a domain tag is `2 × 1025 + 8 = 2058 ≤ 2176` bits. Truncating to 256 would have been tidier and
is not worth analysing when the width is free.

**Domain separation.** The first 8 bits of `x₁` carry a tag, inside the hashed input:

| tag | meaning |
|---|---|
| `0x00` | leaf — raw token data, 2168 bits = 67 tokens at 32 bits each |
| `0x01` | internal node — two child values |
| `0x02` | parameter record |
| `0x03` | finalisation |

Leaf/internal separation is what prevents an internal node being reinterpreted as leaf data.
Finalisation binds the length: `TH(a,b) = Compress(0x03 ‖ (b−a) ‖ root)`, without which two
spans of different length sharing a subtree structure could collide.

**Cost.** Per compression: 18 FFTs of length 128 (`18 × 128 × 7 ≈ 1.6 × 10⁴`) plus 2176
pointwise products, so `≈ 1.8 × 10⁴` operations on 9-bit integers. A leaf covers 67 tokens and
the tree above costs about one further compression per leaf, so **≈ 530 operations per token** —
roughly `5 × 10⁻⁹` of a forward pass. Depth 7 FFT stages per level.

Prefill computes leaves in parallel; decoding extends the rightmost spine incrementally.

### 1.2 `H` — SHAKE256 (random oracle)

Used only for the challenge hash inside signature verification. Input is about 1 KB, so roughly
6 chained Keccak permutations — depth ~150 rounds, acceptable.

### 1.3 `S` — signature

ML-DSA-44 (Dilithium2): `q = 8380417`, `n = 256`, `(k, l) = (4, 4)`. Public key 1312 B,
signature 2420 B.

**One modification.** The public matrix `A` is stored explicitly as a constant rather than
expanded from a seed with SHAKE. Seed expansion exists to save bandwidth, which we do not care
about, and costs ~70 *chained* Keccak permutations — over 1600 rounds of sequential depth, which
we do care about a great deal. Stored explicitly, `A` is 16 × 256 × 23 bits ≈ 11.8 KB of
constants.

Verification cost after this change: 8 NTTs of length 256 (~8192 butterflies) plus 4096 pointwise
products, so ~1.5 × 10⁴ modular multiplications on 23-bit integers, at depth 8 NTT stages, plus
one `H` call.

### 1.4 Keys

- `pk_root` — ML-DSA-44 public key, in the weights.
- Epoch keys, root-signed, carried in the certificate.
- Each model release bakes in `min_epoch`: epochs below it are invalid. Revocation therefore
  runs at model-update cadence. This is the honest ceiling — Claude has no clock, so signed
  expiry dates are unenforceable from inside.

---

## 2. Certificate format

Canonical encoding is the concatenation of fields in the order listed, fixed width, big-endian.

```
EpochCert  ::= epoch_id      u32
               valid_from    u64      -- informational; unenforceable in-model
               pk_epoch      [1312]B
               sig_root      [2420]B   -- ML-DSA-44 under pk_root over the preceding fields

Cert       ::= ver           u8        -- = 1
               suite         u8        -- = 1 (TH-SWIFFT / SHAKE256 / ML-DSA-44-fixedA)
               model_id      u32
               seg_kind      u8        -- 0 model-sampled, 1 caller-supplied,
                                       -- 2 tool-returned, 3 rewrite-marker
               span_start    u32       -- absolute token offset
               span_end      u32
               sampled_from  u32       -- seg_kind=0: first index actually sampled;
                                       -- span_start..sampled_from was caller prefill
               H_out         [32]B     -- TH(span_start, span_end)
               H_in          [32]B     -- TH(0, span_start)
               params_hash   [32]B     -- TH over the canonical sampling-parameter record
               epoch         EpochCert
               sig           [2420]B   -- ML-DSA-44 under pk_epoch over all preceding fields
```

Total ≈ 6.2 KB per segment. Fine for a conversational turn; heavy if every small tool result
carries one. Batching many results under one certificate is possible and unspecified here.

The sampling-parameter record covers temperature, top-p, top-k, min-p, repetition penalties, a
digest of any logit bias, the stop-sequence set, and the seed if one was fixed.

### `H_in` covers the whole prefix, not just certified segments

An earlier draft had `H_in` be a Merkle root over preceding *certified segments*. That is
broken: an attacker inserts a forged user turn between two genuine assistant turns and nothing
notices, because uncertified text is outside the commitment.

So `H_in = TH(0, span_start)` — the entire preceding token sequence. Any insertion, deletion or
edit anywhere before the segment breaks it.

This appears to reintroduce the brittleness the segment design was meant to avoid, and it does
not, for a reason that costs nothing: **a conversation carries many certificates, each
committing to a different prefix.** If segment 7 verifies and segment 8 does not, the edit lies
between them. The ladder of prefix commitments localises the damage for free, with no extra
data and no Merkle paths in the certificate. The report says *"segments 1–7 verify; something
between token 4,102 and token 4,930 differs from what was signed"*, which is actionable.

---

## 3. Signing

Performed by the serving stack after a segment completes.

```
sign_segment(kind, a, b, sampled_from, params):
    H_out  = TH(a, b)
    H_in   = TH(0, a)
    ph     = TH(canonical(params))
    body   = ver ‖ suite ‖ model_id ‖ kind ‖ a ‖ b ‖ sampled_from ‖ H_out ‖ H_in ‖ ph ‖ epoch
    return body ‖ MLDSA.Sign(sk_epoch, body)
```

The certificate is emitted into the context adjacent to the segment it covers. Its own tokens
are *not* part of any certified span — certificates are uncertified regions by construction,
which is harmless, since forging one produces a signature that does not verify.

---

## 4. Verification

```
verify(tokens, hints):
    found = []
    for p in hints:                              # hints are efficiency only, never trust
        C = decode(tokens, p)
        if C is malformed:                                    continue
        if C.suite != 1 or C.ver != 1:                        continue
        if C.epoch.epoch_id < min_epoch:                      continue
        if not MLDSA.Verify(pk_root, C.epoch.body, C.epoch.sig_root):   continue
        if not MLDSA.Verify(C.epoch.pk_epoch, C.body, C.sig):           continue
        if TH(C.span_start, C.span_end) != C.H_out:
            emit FAILED_CONTENT(C.span_start, C.span_end);    continue
        if TH(0, C.span_start) != C.H_in:
            emit FAILED_CONTEXT(C.span_start);                continue
        found.append(C)

    sort found by span_start
    reject any pair with overlapping spans -> emit CONFLICT

    for each token i:
        if some C in found covers i:
            if C.seg_kind == 0 and i < C.sampled_from: emit VERIFIED_CALLER(i)
            else:                                     emit VERIFIED(i, C.seg_kind, C.params)
        else:
            emit UNCERTIFIED(i)
```

Three outcomes per token, and the third matters operationally: most content will be uncertified
for a long time, so `UNCERTIFIED` must not read as suspicious. The alarm condition is *claims
certification and fails*, which is a different thing from *makes no claim*.

**Hints are not a trust boundary.** A certificate carries its own span as signed offsets, so a
candidate either verifies or does not; markers are never consulted for authority. Forged
markers produce failed checks (noise). Stripped markers suppress verification, and the affected
span reports `UNCERTIFIED` (denial). Neither yields a false accept. This is why the design does
not depend on reserved control tokens being reliably filtered out of caller input — the
historical source of chat-template vulnerabilities.

Scanning every position at ~1.5 × 10⁴ operations would cost ~10⁹ operations on a long context,
which is why hints exist at all.

---

## 5. Rewrites: compaction, caching, truncation

The unsolved-in-draft-0 problem. Legitimate context surgery changes `TH(0, a)` for everything
downstream.

A rewrite emits a `seg_kind = 3` marker at the new boundary:

```
RewriteMarker ::= replaced_from   u32
                  replaced_to     u32
                  H_replaced      [32]B   -- TH over the removed region, pre-rewrite
                  H_substitute    [32]B   -- TH over what replaced it
```

signed like any other segment. Downstream `H_in` values are computed over the rewritten
sequence. Claude verifying a marker learns that Anthropic's stack authorised this specific
rewrite, of this specific region, to this specific substitute.

The property this gives, which I think is the right one: **legitimate edits require Anthropic's
endorsement; unauthorised edits are caught.** Nobody but the signer can make a rewrite look
sanctioned.

---

## 6. The circuit

**Tier 0 — hash unit and signature unit.**

- *Hash unit.* Maintains a Merkle forest over the token sequence. Amortised ~10⁴ operations on
  9-bit integers per token, depth 6 per level. Parallel over leaves during prefill, incremental
  during decode. Exposes `TH(a, b)` for spans requested by the verify unit.
- *Signature unit.* Fixed-size ML-DSA-44 verification, ~1.5 × 10⁴ modular multiplications on
  23-bit integers, depth ~8 NTT stages plus one SHAKE256 call.
- *Output.* Per token, a 3-bit provenance tag; per segment, a small metadata record. Written
  into designated residual-stream positions where the model reads it as ordinary input.

Against ~10¹¹ FLOPs per token, running both at every position costs on the order of `10⁻⁷` of
the forward pass.

**Tier 1 — hash unit only.** The forced part. The signature check moves to chain-of-thought
against a proof trace from an untrusted tool: small-modulus scheme so no number exceeds seven
digits, ~50–200 operations, challenge points derived Fiat–Shamir from the digest so no trusted
randomness is needed. Sound, and strictly worse than tier 0 because the check re-enters the
channel an attacker can address.

**Tier 2 — nothing.** Section 8.

---

## 7. Security claim

**Assume:** ML-DSA-44 is EUF-CMA secure; `TH` is collision resistant; `H` behaves as a random
oracle; `sk_root` is uncompromised; the circuit computes its specification exactly.

**Then:** no adversary with oracle access to Anthropic's signing service on inputs of their
choice, full knowledge of the scheme, and arbitrary control of the context, can cause `verify`
to emit `VERIFIED(i, kind=0, params=P)` for any token `i` in a span `S`, unless the signing
service actually generated exactly the tokens of `S` under parameters `P`, in a context whose
entire preceding token sequence hashes to the recorded `H_in` — except with probability
negligible in the security parameter.

**It does not claim:**

- anything about whether the certified content is *true*, or the context *honest*. An adversary
  can ask Claude to say anything and receive a genuine certificate. Certification means *this
  came out of Claude, in this context*, and that is the boundary of what a signature can mean.
- freshness. A wholly consistent replayed conversation verifies, correctly — two byte-identical
  contexts are the same context, and there is no fact distinguishing them.
- protection against root-key compromise, which is unrecoverable until retraining.
- anything about the model's *behaviour* on reading the report. See §9.

---

## 8. Tier 2: what survives with no architecture change

By §0, full binding of `N` tokens costs `Ω(N)` exact hand operations. The question is the
constant, and the answer is bad.

A collision-resistant hand-computable hash is the binding constraint. `TH` at ~10⁴ operations
per 32-token leaf is ~300 operations per token — hopeless. Cheaper constructions exist but lose
their security argument:

- **Multiset hash** (sum public per-token columns mod q): ~`d` additions per token, but
  order-independent, so an attacker permutes freely. Dead.
- **Linear recurrence** `s ← M·s + A[t]`: position-dependent and cheap. I flagged this as the
  highest-value open question in an earlier draft. Having worked it, I think it is dead, and the
  reason generalises to any cheap linear construction.

  Make it efficient by working in `Z_q[x]/f(x)`, so multiplication by `x` is a shift and
  reduction — `O(d)` per token rather than `O(d²)`. The hash is then
  `s = Σᵢ a_{tᵢ} x^{N−i} mod f`, which is **linear** in the public per-token elements.

  A collision is a nonzero sum `Σⱼ cⱼ xʲ = 0` with each `cⱼ` drawn from the public difference
  set `D = {a_u − a_v}`, `|D| ≈ |V|² ≈ 2³³`. That is a `k`-sum problem over the twisted lists
  `D, xD, x²D, …`, which is exactly what **Wagner's generalised birthday algorithm** solves.
  Wagner needs list size `≈ 2^(n/(1+log k))` for an `n`-bit target. At `n = 256` and `k = 256`
  differing positions that is `2²⁸ ≪ 2³³` — so lists are already large enough, and a collision
  costs on the order of `2³⁶` work. Broken, badly.

  The fix is to make `n/(1+log k)` large for every feasible `k`. With messages up to `2²⁰`
  tokens, `n ≳ 128 × 21 ≈ 2700` bits, i.e. `d ≈ 170` at `q = 2¹⁶`, costing ~340 operations per
  token. Which is SWIFFT's cost, arrived at from the other direction — and that is not a
  coincidence: **the dimension of SIS-style hashes is set by resistance to Wagner, and the
  attacker's freedom to differ in many positions at once is what forces it.**

  Escaping requires nonlinearity, and the cheap nonlinear primitives are the wrong shape for a
  hand verifier. ARX and S-box sponges (SPONGENT, PHOTON, ASCON) are built from XOR and
  rotation, which is the arithmetic an LLM is worst at. The modular-arithmetic-friendly
  nonlinearity is squaring, and `s ← (s + a_t)² mod p` costs `d²` digit operations per token —
  hundreds even split across small parallel lanes.

  **Conclusion: ~10 operations per token is not reachable.** The realistic floor for a
  hand-computable collision-resistant hash is `10²–10³` operations per token, which caps tier 2
  at short texts no matter how the construction is arranged. This strengthens §0 rather than
  qualifying it.

Absent that, tier 2 offers two honest options:

1. **Short certified claims.** A few hundred tokens, fully bound, at a cost of tens of thousands
   of hand operations. Useful for a signed statement, useless for a transcript.
2. **Sampled binding.** Hash an unpredictably chosen subset. Checking 10% of positions catches a
   `k`-token edit with probability `1 − 0.9ᵏ`: a one-word change escapes 90% of the time, a
   twenty-word rewrite escapes 12%. This detects rewrites, not edits, and it needs unpredictable
   sampling, which reintroduces the randomness assumption that Fiat–Shamir had removed.

So the honest statement: **without an architecture change there is no protocol that binds a long
response against single-token tampering.** Not "expensive" — precluded, by §0. The architecture
change buys the one thing that cannot be bought any other way.

---

## 9. What I know is still thin

- **`TH` parameters are now derived** (§1.1) with the Wagner margin computed, and the tier-2
  question is resolved negatively (§8).

  One concern I raised against myself and then resolved: `p = 257 ≡ 1 (mod 256)`, so
  `x¹²⁸ + 1` splits into 128 linear factors and the ring is isomorphic to `Z₂₅₇¹²⁸`. A fully
  split ring looks alarming — the hash becomes 128 independent linear maps, and the obvious
  worry is attacking coordinate-by-coordinate in the CRT basis. It does not work: SIS requires a
  solution that is *short in the coefficient basis*, and shortness is not preserved
  coordinate-wise under CRT, so the problem does not decompose. The full split is in fact the
  point — it is exactly what diagonalises the map and makes the FFT structure available, which
  is the whole reason this construction is cheap. Same situation as published SWIFFT.

  What genuinely remains unverified is the worst-case-to-average-case reduction at *these*
  parameters. I have checked the combinatorial attack myself; the reduction I have taken from
  the SWIFFT line of work by analogy, and `n = 128` is not one of its analysed instantiations.
- **Certificate size** (~6.2 KB) is unbatched and probably impractical for fine-grained tool
  results.
- **Depth figures are estimated, not counted.** I already got this wrong once, on `ExpandA`, by
  a factor of ten.
- **The circuit is asserted, not built.** Exact integer arithmetic beside a bf16 network is
  either routine or a nightmare, and I do not know which.
- **The residual risk is behavioural.** Nobody can forge the report, but what the model *does*
  on reading `FAILED_CONTEXT` is learned. An attacker can argue about what it means or bury it.
  That has moved from "corrupt any of a thousand reasoning steps" to "corrupt the response to one
  clear signal" — trainable and evaluable, which the diffuse version was not, but not gone.
