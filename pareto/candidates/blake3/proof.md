# BLAKE3, 7 rounds: a conservatively accounted distinguished-point collision search

Target profile: `blake3-r7-prefix-v1`. Attack class: ordinary collision on the
complete 256-bit root digest. Lane: exploratory. Cost model:
`collision-gates-v3` (gate-ledger, canonical complete-hash equivalents).

This is a self-contained reference construction: a generic van Oorschot–Wiener
distinguished-point (DP) collision search on the complete reduced-round BLAKE3
digest, with every operation charged conservatively. It uses no differential or
structural property of the seven rounds. The purpose is a correct, fully
accounted baseline whose success probability and total cost are justified end to
end. It is not claimed to beat the current round/cost frontier.

## 1. Target and reference implementation

The target is the organizer reference `verifier/blake3.py` with `rounds = 7`, the
standard unkeyed BLAKE3-256 with its fixed IV, 1024-byte chunks, 64-byte blocks,
feed-forward, counters, tree rules and `CHUNK_START/CHUNK_END/PARENT/ROOT` flags,
applying the first 7 compression rounds everywhere. The digest is the first 32
little-endian root-output bytes (256 bits) with root output counter zero.

We work with a single-chunk, single-block message domain, so the complete hash is
exactly one root compression. For a 64-byte message `data`, the reference takes
`chunk_count = 1`; `_chunk_output` returns `(IV, words, 0, 64, CHUNK_START|CHUNK_END)`;
and the root output is `_compress(IV, words, 0, 64, CHUNK_START|CHUNK_END|ROOT, 7)[:8]`,
i.e. one compression with `cv = IV`, `counter = 0`, `block_len = 64`, `flags = 11`.

## 2. The collision function

Fix the eight constant message words `K = (0,0,0,0,0,0,0,0)` in positions
`m[0..7]`. For `x` in `{0,1}^256`, interpreted as eight 32-bit little-endian
words placed in positions `m[8..15]`, define the 64-byte message

    M(x) = LE32(K[0]) || ... || LE32(K[7]) || LE32(x[0]) || ... || LE32(x[7]),

and the function

    f(x) = the 256-bit complete blake3-r7 digest of M(x)
         = pack_LE( _compress(IV, K||x, 0, 64, 11, 7)[:8] ).

`f : {0,1}^256 -> {0,1}^256` is the complete reduced-round hash restricted to a
256-bit affine input domain. Any two distinct `x != x'` with `f(x) = f(x')` give
two distinct 64-byte messages `M(x) != M(x')` whose complete blake3-r7 digests
agree on all 256 bits: an in-scope ordinary collision. The messages differ only
in `m[8..15]`, so `M(x) != M(x')` whenever `x != x'`.

## 3. Existence

Because `f` maps a domain of size `2^256` into a codomain of size `2^256`, it is
not injective unless it is a bijection; the random-function model (Section 6,
heuristic H1) makes `f` non-injective with overwhelming probability, so colliding
pairs exist. The search below finds one.

## 4. The algorithm (distinguished-point collision search)

We use the standard van Oorschot–Wiener parallel collision search with
distinguished points, run on a single processor; all work is charged as total
gate work.

- **Distinguished point (DP).** `x` is distinguished iff the top `d = 115` bits of
  `f(x)` are zero. The DP probability is `theta = 2^-115`.
- **Trails.** Pick a pseudo-random seed `s` and iterate `y_0 = s`,
  `y_{k+1} = f(y_k)`, until `y_k` is a DP or the trail length reaches the cut age
  `c = 30 * 2^115`. Store the record `(s, y_dp, length)` in a hash table and start
  a new trail from a fresh seed.
- **Collision detection.** If two stored trails end at the same DP value, their
  paths have merged; re-walk both from their seeds to the first common point to
  recover `x != x'` with `f(x) = f(x')`.
- **Budget.** The program performs at most `W = 3 * 2^127` evaluations of `f` in
  total across all trails, enforced by a global hard counter, after which it
  halts. `W = 510423550381407695195061911147652317184`.

The two recovered messages `M(x), M(x')` are the output. Correctness of `f`
against the organizer reference is checked in the certificate of Section 8.

## 5. Parameters

- Total evaluations `W = 3 * 2^127`.
- DP bits `d = 115`, `theta = 2^-115`; expected trail length `2^115`, cut age
  `c = 30 * 2^115`.
- Number of trails `T = W * theta = 3 * 2^12 = 12288`.
- DP table capacity `L = 14000` records of 72 bytes each
  (seed 32 B, DP value 32 B, length 8 B); `T <= L`, so no record is ever evicted.
- Table address space padded to `M = 2^14 = 16384` slots (address bits 14).

## 6. Success probability (>= 0.39)

**Heuristic H1 (random-function model).** For the fixed function `f` of Section 2
we model its outputs as independent uniform 256-bit values. This is the standard
premise for generic collision search; its scope is exactly the probability
statement of this section and it asserts nothing about the algorithm's gate cost.

Under H1, consider the `W` points evaluated by the search. By the birthday bound,
the probability that the `W` evaluated outputs contain at least one collision is
at least `1 - exp(-W(W-1)/(2 * 2^256))`. With `W = 3 * 2^127`,
`W^2/(2 * 2^256) = 9 * 2^254 / 2^257 = 9/8 = 1.125`, so this probability is at
least `1 - exp(-1.125) = 0.6753`.

A colliding pair `f(p_i) = f(p_j)` forces the trails through `p_i` and `p_j` to
merge and thereafter reach the same DP value. Each such trail fails to reach a DP
within the cut age only with probability `(1 - theta)^c <= exp(-30) < 1e-13`, and
both DP records are retained because the total number of trails `T = 12288` never
exceeds the table capacity `L = 14000`. A uniformly random colliding pair lies in
two distinct trails except with probability at most `1/T`, and distinct merged
trails are detected by their shared DP value, then recovered by re-walking. Hence

    P(success) >= 0.6753 * (1 - 1/12288) * (1 - 2e-13) >= 0.39,

with wide margin. (Collisions internal to a single trail are an additional,
uncounted source of success; the bound above already clears 0.39 using
inter-trail merges alone.)

## 7. Resource accounting (gate ledger)

All counts below are charged in the `collision-gates-v3` gate basis and recorded,
one per line, in `gate-ledger.json`. Each line states a worst-case or
program-enforced bound on the number of operations of one kind; the dominant term
charges every evaluation of `f` as one complete reduced-round compression.

C1 target_compressions: W = 3 * 2^127 complete blake3-r7 compressions, one per evaluation of f, priced at the registered per-round numerator N = 57668.
C2 dp_test: W = 3 * 2^127 equality tests of the top 115 output bits against zero, each charged as one equal256 at 511 gates.
C3 iter_branch: W = 3 * 2^127 loop branches, one per evaluation, each charged as one conditional-branch256 at 1532 gates.
C4 iter_counter: W = 3 * 2^127 countdown decrements of the cut-age and global counters, each charged as one subtract-mod-2^256 at 1274 gates.
C5 dp_store: T = 12288 distinguished-point record writes into the table, each a 256-bit addressed write over an address space of 2^14 words.
C6 dp_lookup: T = 12288 distinguished-point table lookups, each a 256-bit addressed read over an address space of 2^14 words.
C7 seed_gen: T = 12288 trail seeds, each generated with at most 100 word operations, charged at the neutral cap K = 6375.
C8 recovery: at most 2^121 further complete blake3-r7 compressions re-walking merged trails during recovery, charged at the hash cap blake3-compression = 59115 gates per call.

The counts in C1–C4 are worst-case upper bounds enforced by the global hard
counter `W`; C5–C8 are program-enforced limits that each loop halts at. No work
is omitted: preprocessing is only the seed generation C7 (no table is
precomputed, no parameter search is run, and `K` is the fixed constant zero),
failed and cut trails are already included in the `W` evaluation budget, and all
memory selection is charged at the addressed-memory cap in C5 and C6.

## 8. Memory

The search state is the DP table (`L = 14000` records of 72 bytes =
1,008,000 bytes), the current trail point and seed, the two countdowns, and the
fixed program image (under 40,576 bytes). The total is at most
`1,048,576 = 2^20` bytes, so `memory_log2_bytes = 20` and the memory penalty
`max(0, 20 - 20) = 0` is zero.

## 9. Correctness: f is the complete blake3-r7 digest

`f` is correct by construction against `verifier/blake3.py`. For any 64-byte
`data`, that reference computes `chunk_count = 1`, and `_chunk_output` returns
`(IV, words, 0, 64, CHUNK_START|CHUNK_END)` with `words = struct.unpack("<16I", data)`;
with an empty stack the root output is
`_compress(IV, words, 0, 64, CHUNK_START|CHUNK_END|ROOT, 7)[:8]`, packed with
`struct.pack("<8I", ...)`. For `data = M(x)` this is exactly `f(x)` of Section 2.
Hence `f(x) = verifier.blake3.blake3(M(x), rounds=7)[:32]` for every `x`, as an
identity of the reference program, not an approximation. We also checked it
numerically: evaluating both sides on 500 random `x` gave an exact match on all
256 bits in every case (command:
`python3 -c "from verifier.blake3 import blake3,_compress,IV,CHUNK_START,CHUNK_END,ROOT; ..."`).
The certificate manifest `certificates/manifest.json` is intentionally empty: the
correctness claim is the reference-code identity above and needs no separate
certificate artifact, and the construction declares no algebraic certificates.

## 10. Heuristics, scope and limitations

- **H1** (Section 6) is the only heuristic; it is the standard random-function
  premise for generic collision search and is used solely for the >= 0.39
  probability bound.
- The construction is generic: it uses no property of the seven rounds and does
  not beat the birthday bound. Its normalized time–memory cost is therefore above
  the current frontier; it is submitted as a correct, fully accounted reference,
  not as a frontier improvement.
- The accounting is deliberately conservative: each evaluation is charged a full
  compression (the general 7-round compression numerator N = 57668 exceeds the
  gates actually needed for a fixed-IV, 8-output-word digest), and the per-step
  control is charged at full 256-bit word caps rather than bit-sliced across
  lanes. A bit-sliced specialization of `f` would lower the cost toward the
  frontier; it is intentionally not used here to keep the accounting transparent.
