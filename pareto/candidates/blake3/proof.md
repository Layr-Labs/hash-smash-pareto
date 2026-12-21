# BLAKE3, 7 rounds: a conservatively accounted distinguished-point collision search

Target profile: `blake3-r7-prefix-v1`. Attack class: ordinary collision on the
complete 256-bit root digest. Lane: exploratory. Cost model:
`collision-gates-v3` (gate-ledger, canonical complete-hash equivalents).

This is a self-contained reference construction: a generic van Oorschot-Wiener
distinguished-point (DP) collision search on the complete reduced-round BLAKE3
digest, with every operation charged conservatively. It uses no differential or
structural property of the seven rounds. The purpose is a correct, fully
accounted baseline whose success probability and total cost are justified end to
end. It is not claimed to beat the current round/cost frontier.

**The algorithm is exhibited, not described.** The complete program `attack.py`
is listed verbatim in Appendix A of this document, at proof lines
262-468. (Candidate intake admits only `claim.json`,
`proof.md`, `gate-ledger.json` and declared certificate files, so the program
travels inside this proof; that is also what the ledger citations index, line by
line.) Every category of `gate-ledger.json` is produced by one identified
statement of that program, marked in the source with a trailing `LEDGER Cn`
comment, and Section 7 tabulates the mapping statement by statement. No count in
the ledger exists that the program does not produce, and no operation of the
program is left uncounted.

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

Program lines 284-320 of Appendix A are that reference primitive,
copied verbatim: the same `IV`, `PERMUTATION`, `_ror`, `_g` and `_compress`.

## 2. The collision function

Fix the eight constant message words `PREFIX = (0,...,0)` in positions `m[0..7]`
(program line 327). For `x` in `{0,1}^256`, interpreted as eight 32-bit
little-endian words placed in positions `m[8..15]`, define the 64-byte message

    M(x) = LE32(0) || ... || LE32(0) || LE32(x[0]) || ... || LE32(x[7]),

built by `message(x)` at program line 330, and the function

    f(x) = the 256-bit complete blake3-r7 digest of M(x)
         = pack_LE( _compress(IV, PREFIX||x, 0, 64, 11, 7)[:8] ),

implemented by `f` at program lines 335-343.

`f : {0,1}^256 -> {0,1}^256` is the complete reduced-round hash restricted to a
256-bit affine input domain. Any two distinct `x != x'` with `f(x) = f(x')` give
two distinct 64-byte messages `M(x) != M(x')` whose complete blake3-r7 digests
agree on all 256 bits: an in-scope ordinary collision. The messages differ only
in `m[8..15]`, so `M(x) != M(x')` whenever `x != x'`. The program returns exactly
this pair, at program line 451.

## 3. Existence

Because `f` maps a domain of size `2^256` into a codomain of size `2^256`, it is
not injective unless it is a bijection; the random-function model (Section 6,
heuristic H1) makes `f` non-injective with overwhelming probability, so colliding
pairs exist. The search below finds one.

## 4. The algorithm (distinguished-point collision search)

The program implements the standard van Oorschot-Wiener parallel collision search
with distinguished points, run on a single processor; all work is charged as total
gate work. Reading Appendix A:

- **Distinguished point (DP).** `x` is distinguished iff the top `d = 115` bits of
  `f(x)` are zero, tested at program line 397 as `y >> DP_SHIFT == 0` with
  `DP_SHIFT = 141`. The DP probability is `theta = 2^-115`.
- **Trails.** `search()` (program lines 384-410) takes the
  deterministic seed `trail_seed(index)` (line 390) and iterates
  `y <- f(y)` in the inner loop at line 394 until `y` is a DP (line
  397) or the trail reaches the cut age `c = 30 * 2^115` (line 399).
  A trail that is cut without reaching a DP is discarded at line 403.
- **Storage and detection.** The DP value is appended to the addressed table at
  line 408. Before storing, the program scans the stored values (loop at
  line 405, comparison at line 406); an equal stored value means the two
  trails have merged.
- **Recovery.** On a match the program calls `recover` (program lines
  418-453), which re-walks both trails from their seeds, aligns
  them by length, and steps in lockstep until the first pair of distinct points
  with equal images, returning `M(x)` and `M(x')` at line 451.
- **Budget.** The program performs at most `W = 3 * 2^127` evaluations of `f` in
  total across all trails, enforced by the global counter `budget` (initialised at
  line 388, tested at line 393, decremented at line 395),
  after which it halts at line 401.
  `W = 510423550381407695195061911147652317184`.

## 5. Parameters

All parameters are the module constants at program lines
350-359; the ledger uses these exact numbers.

- Total evaluations `W_BUDGET = W = 3 * 2^127` (line 350).
- DP bits `DP_BITS = 115`, `theta = 2^-115`; expected trail length `2^115`, cut
  age `CUT_AGE = 30 * 2^115` (line 353).
- Number of trails `TRAILS = W * theta = 3 * 2^12 = 12288` (line 354).
- DP table: one addressed array of `TABLE_SLOTS = 2^14 = 16384` 256-bit words
  (line 356), allocated at line 386. Since
  `TRAILS = 12288 <= 16384`, no record is ever evicted. Seeds are not stored: the
  seed of trail `j` is recomputed as `trail_seed(j)`, which is why recovery can
  work from indices alone.
- Table scan bound `SCAN_STEPS = TRAILS^2 = 150994944` (line 357).
- Recovery bound `RECOVERY_BOUND = 8 * CUT_AGE = 240 * 2^115 < 2^123` (line
  358): `recover` makes at most `2 * CUT_AGE` evaluations in the two
  `trail_length` calls, at most `CUT_AGE` in alignment and at most `2 * CUT_AGE`
  in the lockstep loop, so `8 * CUT_AGE` is a strict bound.
- Seed cost bound `SEED_OPS = 100` word operations per trail (line 359);
  `trail_seed` performs 4 lanes of 11 word operations = 44 <= 100.

## 6. Success probability (>= 0.39)

**Heuristic H1 (random-function model).** For the fixed function `f` of Section 2
(program lines 335-343) we model its outputs as independent uniform
256-bit values. This is the standard premise for generic collision search; its
scope is exactly the probability statement of this section and it asserts nothing
about the algorithm's gate cost.

Under H1, consider the `W` points evaluated by the inner loop at program line
394. By the birthday bound, the probability that the `W` evaluated outputs
contain at least one collision is at least `1 - exp(-W(W-1)/(2 * 2^256))`. With
`W = 3 * 2^127`, `W^2/(2 * 2^256) = 9 * 2^254 / 2^257 = 9/8 = 1.125`, so this
probability is at least `1 - exp(-1.125) = 0.6753`.

A colliding pair `f(p_i) = f(p_j)` forces the trails through `p_i` and `p_j` to
merge and thereafter reach the same DP value. Each such trail fails to reach a DP
within the cut age only with probability `(1 - theta)^c <= exp(-30) < 1e-13`, and
both DP values are retained because the number of trails `TRAILS = 12288` never
exceeds the table's `TABLE_SLOTS = 16384` slots. A uniformly random colliding
pair lies in two distinct trails except with probability at most `1/TRAILS`;
distinct merged trails are detected by the equal stored DP value at program line
406 and recovered by `recover`. Hence

    P(success) >= 0.6753 * (1 - 1/12288) * (1 - 2e-13) >= 0.39,

with wide margin. (Collisions internal to a single trail are an additional,
uncounted source of success; the bound above already clears 0.39 using
inter-trail merges alone.)

## 7. Resource accounting (gate ledger), mapped 1:1 to the program

All counts below are charged in the `collision-gates-v3` gate basis and recorded,
one per line, in `gate-ledger.json`. Each ledger category cites the proof line
given here, which is the program statement that performs the operation. Reading
the program, the complete set of operations executed per inner-loop iteration is
exactly: one loop test (line 393), one evaluation of `f` (line 394),
two counter decrements (lines 395 and 396), and two 256-bit equality
tests (lines 397 and 399); the shift `>> DP_SHIFT` is a fixed shift,
priced at zero. Nothing else occurs in that loop, so C1-C4 below are exhaustive
for the dominant term.

C1 target_compressions: W = 3 * 2^127 complete blake3-r7 compressions, one per execution of program line 394, priced at the registered per-round numerator N = 57668.
C2 dp_test: 2W = 3 * 2^128 equality tests of 256-bit words, two per inner-loop iteration (program lines 397 and 399), each charged as one equal256 at 511 gates.
C3 iter_branch: W = 3 * 2^127 loop branches, one per inner-loop iteration (program line 393), each charged as one conditional-branch256 at 1532 gates.
C4 iter_counter: 2W = 3 * 2^128 countdown decrements, two per inner-loop iteration (program lines 395 and 396), each charged as one subtract-mod-2^256 at 1274 gates.
C5 dp_store: at most TRAILS = 12288 distinguished-point writes into the table (program line 408), each a 256-bit addressed write over an address space of 2^14 words.
C6 dp_lookup: at most SCAN_STEPS = 150994944 addressed reads of table slots (program line 406), each a 256-bit addressed read over an address space of 2^14 words.
C7 scan_branch: at most SCAN_STEPS = 150994944 scan-loop branches (program line 405), each charged as one conditional-branch256 at 1532 gates.
C7b dp_compare: at most SCAN_STEPS = 150994944 equality tests of a stored DP value against the current one (program line 406), each charged as one equal256 at 511 gates.
C8 seed_gen: at most TRAILS * SEED_OPS = 1228800 word operations for trail seeds and per-trail bookkeeping (program line 390), charged at the neutral cap K = 6375.
C9 recovery: at most 2^123 >= RECOVERY_BOUND further complete blake3-r7 compressions in `recover` and `trail_length` (program lines 418-453), charged at the hash cap blake3-compression = 59115 gates per call.

The counts in C1-C4 are worst-case upper bounds enforced by the global counter
`budget`; C5-C9 are program-enforced limits that each loop halts at (`TRAILS` for
the outer loop, `SCAN_STEPS` for the scan, `CUT_AGE` for every walk). No work is
omitted: preprocessing is only the seed generation C8 (no table is precomputed,
no parameter search is run, and the prefix is the fixed constant zero), failed and
cut trails are already inside the `W` evaluation budget, and all memory selection
is charged at the addressed-memory cap in C5 and C6. Conversely, no ledger
category lacks a producing statement: C1-C4 are the inner loop, C5-C7b the table
operations, C8 the seed line, C9 the recovery functions.

## 8. Memory

The search state is the DP table (`TABLE_SLOTS = 2^14` words of 32 bytes =
524,288 bytes, allocated at program line 386), the counters `stored`,
`budget`, `age` and `index`, the current point `y`, the seed, and the program
image (`attack.py`, under 8,704 bytes of source). The total is well under
`1,048,576 = 2^20` bytes, so `memory_log2_bytes = 20` and the memory penalty
`max(0, 20 - 20) = 0` is zero. Recovery adds only `len_a`, `len_b`, `a`, `b`,
`next_a`, `next_b`: six 256-bit or integer registers.

## 9. Correctness: f is the complete blake3-r7 digest

`f` is correct by construction against `verifier/blake3.py`; this is an identity
between two pieces of source text, not an empirical measurement, and the argument
below is a derivation that a reader can check by reading both files.

For any 64-byte `data`, the reference `blake3(data, 7)` computes
`chunk_count = max(1, (64 + 1023)//1024) = 1`, so the `for counter in range(0)`
loop is empty and `stack` is empty. `_chunk_output(data, 0, 7)` has
`last_offset = max(0, 63//64*64) = 0`, so its single iteration is `offset = 0`,
`flags = CHUNK_START`, `words = struct.unpack("<16I", data)`, `offset ==
last_offset`, and it returns `(IV, words, 0, 64, CHUNK_START|CHUNK_END)`. With
`stack` empty the `while stack` loop is skipped, so
`cv, words, _, block_len, flags = (IV, words, 0, 64, CHUNK_START|CHUNK_END)` and
the return value is
`struct.pack("<8I", *_compress(IV, words, 0, 64, CHUNK_START|CHUNK_END|ROOT, 7)[:8])`,
i.e. one compression with `flags = 11`.

Program line 341 computes `words = PREFIX + struct.unpack("<8I",
x.to_bytes(32, "little"))`, which is `struct.unpack("<16I", message(x))` because
`message(x)` is `struct.pack("<8I", *PREFIX) + x.to_bytes(32, "little")` and
little-endian 32-bit packing of the first eight words followed by the 32 bytes of
`x` is the same byte string. Line 342 applies the same `_compress`
(lines 284-320, copied verbatim from the reference) with the same
arguments `(IV, words, 0, 64, CHUNK_START|CHUNK_END|ROOT, ROUNDS)` and
`ROUNDS = 7`, and line 343 packs the first eight output words with
`struct.pack("<8I", ...)` and reads them back little-endian. Therefore

    f(x) = int.from_bytes(verifier.blake3.blake3(message(x), rounds=7), "little")

for every `x` in `{0,1}^256`, as an identity of the two programs. Consequently a
pair returned at program line 451 is a pair of distinct 64-byte
messages with identical complete 256-bit blake3-r7 digests.

The certificate manifest `certificates/manifest.json` is intentionally empty: the
correctness claim is the reference-code identity above and the exhibited program,
which need no separate certificate artifact, and the construction declares no
algebraic certificates and no experiments. In particular this submission makes no
experimental claim and reports no program output as evidence; the cost and
probability arguments are deductive given H1.

## 10. Heuristics, scope and limitations

- **H1** (Section 6) is the only heuristic; it is the standard random-function
  premise for generic collision search and is used solely for the >= 0.39
  probability bound. It enters no gate count.
- The construction is generic: it uses no property of the seven rounds and does
  not beat the birthday bound. Its normalized time-memory cost is therefore above
  the current frontier; it is submitted as a correct, fully accounted and fully
  exhibited reference, not as a frontier improvement.
- The accounting is deliberately conservative: each evaluation is charged a full
  compression (the general 7-round compression numerator N = 57668 exceeds the
  gates actually needed for a fixed-IV, 8-output-word digest), the per-step
  control is charged at full 256-bit word caps rather than bit-sliced across
  lanes, and the table scan is charged quadratically in the number of trails
  rather than using a hash index. A bit-sliced specialization of `f` would lower
  the cost toward the frontier; it is intentionally not used here to keep the
  program and its accounting transparent.

## Appendix A. The program (`attack.py`, verbatim)

The listing below is the complete program referred to throughout this proof. It
is plain Python 3 with no imports beyond `struct`, no dependencies and no I/O
other than printing the two colliding messages. Save it as `attack.py` and run
`python3 attack.py` to execute it as written. Every `LEDGER Cn` comment names
the `gate-ledger.json` category that the marked statement feeds, and every
ledger citation points at a line of this appendix.

```python
#!/usr/bin/env python3
"""Exhibited attack program for the blake3-r7 candidate.

This file IS the algorithm: every count in gate-ledger.json is produced by
one identified statement below, marked with a trailing `LEDGER Cn` comment.
proof.md Section 7 tabulates the mapping, and proof.md Appendix A reproduces
this file verbatim so the ledger can cite its lines.

The program is written to be read and executed exactly as written. Its total
work is the claimed ~2^128.9 gates, so it terminates only in principle; no
part of the accounting or the correctness argument depends on having run it.
Correctness of `f` is an identity with the organizer reference
`verifier/blake3.py` (proof.md Section 9), not an empirical observation.
"""

import struct

# ---------------------------------------------------------------------------
# Section A. The target primitive, verbatim from the organizer reference
# verifier/blake3.py (IV, G function, permutation, feed-forward, flags).
# ---------------------------------------------------------------------------

IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
CHUNK_START, CHUNK_END, ROOT = 1, 2, 8
MASK = 0xFFFFFFFF
ROUNDS = 7


def _ror(value, count):
    return ((value >> count) | (value << (32 - count))) & MASK


def _g(v, a, b, c, d, x, y):
    v[a] = (v[a] + v[b] + x) & MASK
    v[d] = _ror(v[d] ^ v[a], 16)
    v[c] = (v[c] + v[d]) & MASK
    v[b] = _ror(v[b] ^ v[c], 12)
    v[a] = (v[a] + v[b] + y) & MASK
    v[d] = _ror(v[d] ^ v[a], 8)
    v[c] = (v[c] + v[d]) & MASK
    v[b] = _ror(v[b] ^ v[c], 7)


def _compress(cv, words, counter, block_len, flags, rounds):
    v = list(cv) + list(IV[:4]) + [counter & MASK, counter >> 32, block_len, flags]
    m = list(words)
    for _ in range(rounds):
        _g(v, 0, 4, 8, 12, m[0], m[1])
        _g(v, 1, 5, 9, 13, m[2], m[3])
        _g(v, 2, 6, 10, 14, m[4], m[5])
        _g(v, 3, 7, 11, 15, m[6], m[7])
        _g(v, 0, 5, 10, 15, m[8], m[9])
        _g(v, 1, 6, 11, 12, m[10], m[11])
        _g(v, 2, 7, 8, 13, m[12], m[13])
        _g(v, 3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERMUTATION]
    return tuple(v[i] ^ v[i + 8] for i in range(8)) + tuple(v[i + 8] ^ cv[i] for i in range(8))


# ---------------------------------------------------------------------------
# Section B. The collision function f on a 256-bit domain.
# ---------------------------------------------------------------------------

PREFIX = (0, 0, 0, 0, 0, 0, 0, 0)   # the fixed message words m[0..7]


def message(x):
    """The 64-byte message M(x): eight zero words, then x as eight LE words."""
    return struct.pack("<8I", *PREFIX) + x.to_bytes(32, "little")


def f(x):
    """The complete blake3-r7 digest of M(x), as a 256-bit integer.

    Identical to int.from_bytes(verifier.blake3.blake3(message(x), 7), "little");
    see proof.md Section 9 for the reference-code identity.
    """
    words = PREFIX + struct.unpack("<8I", x.to_bytes(32, "little"))
    root = _compress(IV, words, 0, 64, CHUNK_START | CHUNK_END | ROOT, ROUNDS)
    return int.from_bytes(struct.pack("<8I", *root[:8]), "little")


# ---------------------------------------------------------------------------
# Section C. Parameters. These are the exact numbers used by the gate ledger.
# ---------------------------------------------------------------------------

W_BUDGET = 3 << 127                 # total evaluations of f: W = 3 * 2^127
DP_BITS = 115                       # distinguished point: top 115 digest bits zero
DP_SHIFT = 256 - DP_BITS            # = 141
CUT_AGE = 30 << 115                 # maximum trail length, 30 * 2^115
TRAILS = 12288                      # number of trails, T = W * 2^-115
ADDRESS_BITS = 14                   # DP table address space, 2^14 words
TABLE_SLOTS = 1 << ADDRESS_BITS     # = 16384 >= TRAILS, so no record is evicted
SCAN_STEPS = TRAILS * TRAILS        # = 150994944, bound on table scan steps
RECOVERY_BOUND = 8 * CUT_AGE        # = 240 * 2^115 < 2^123, bound on C9
SEED_OPS = 100                      # bound on word operations per trail seed

GOLDEN = 0x9E3779B97F4A7C15
W64 = (1 << 64) - 1


def trail_seed(index):
    """Deterministic 256-bit seed for trail `index`; at most SEED_OPS word ops."""
    seed = 0
    for lane in range(4):
        z = ((index + 1) * GOLDEN + lane * 0x165667B19E3779F9) & W64
        z ^= z >> 30
        z = (z * 0xBF58476D1CE4E5B9) & W64
        z ^= z >> 27
        z = (z * 0x94D049BB133111EB) & W64
        z ^= z >> 31
        seed |= z << (64 * lane)
    return seed


# ---------------------------------------------------------------------------
# Section D. The van Oorschot-Wiener distinguished-point search.
# Each LEDGER mark names the gate-ledger.json category fed by that statement.
# ---------------------------------------------------------------------------

def search():
    """Run the DP search. Returns two colliding 64-byte messages, or None."""
    table = [0] * TABLE_SLOTS            # addressed array of 2^14 256-bit words
    stored = 0                           # number of distinguished points held
    budget = W_BUDGET                    # global hard bound on evaluations of f
    for index in range(TRAILS):
        seed = trail_seed(index)                           # LEDGER C8 (seed_gen)
        y = seed
        age = CUT_AGE
        while budget:                                      # LEDGER C3 (iter_branch)
            y = f(y)                                       # LEDGER C1 (target_compressions)
            budget -= 1                                    # LEDGER C4 (iter_counter, 1 of 2)
            age -= 1                                       # LEDGER C4 (iter_counter, 2 of 2)
            if y >> DP_SHIFT == 0:                         # LEDGER C2 (dp_test, 1 of 2)
                break
            if age == 0:                                   # LEDGER C2 (dp_test, 2 of 2)
                break
        if budget == 0:
            return None                  # global budget exhausted: search fails
        if y >> DP_SHIFT:
            continue                     # trail cut before a DP: discard it
        for slot in range(stored):                         # LEDGER C7 (scan_branch)
            if table[slot] == y:                           # LEDGER C6 (dp_lookup) + C7b (dp_compare)
                return recover(trail_seed(slot), seed)
        table[stored] = y                                  # LEDGER C5 (dp_store)
        stored += 1
    return None                          # all trails used, no merge observed


# ---------------------------------------------------------------------------
# Section E. Recovery of the colliding pair from two merged trails.
# Every evaluation of f below is charged to LEDGER C9 (recovery).
# ---------------------------------------------------------------------------

def trail_length(seed):
    """Re-walk a trail from its seed and return its length to the DP."""
    y = seed
    steps = 0
    while steps < CUT_AGE:
        y = f(y)                                           # LEDGER C9 (recovery)
        steps += 1
        if y >> DP_SHIFT == 0:
            return steps
    return steps


def recover(seed_a, seed_b):
    """Given two seeds whose trails end at the same DP, return the collision.

    Returns (M(x), M(x')) with x != x' and f(x) = f(x'), i.e. two distinct
    64-byte messages with the same complete blake3-r7 digest; or None if the
    two trails turn out to coincide (a Robin Hood, retried by the caller).
    """
    len_a = trail_length(seed_a)
    len_b = trail_length(seed_b)
    a, b = seed_a, seed_b
    common = min(len_a, len_b)
    for _ in range(len_a - common):
        a = f(a)                                           # LEDGER C9 (recovery)
    for _ in range(len_b - common):
        b = f(b)                                           # LEDGER C9 (recovery)
    for _ in range(common):
        if a == b:
            return None                  # the trails coincide: no collision here
        next_a = f(a)                                      # LEDGER C9 (recovery)
        next_b = f(b)                                      # LEDGER C9 (recovery)
        if next_a == next_b:
            return message(a), message(b)
        a, b = next_a, next_b
    return None


def main():
    result = search()
    if result is None:
        print("no collision within the declared budget")
        return 1
    left, right = result
    print(left.hex())
    print(right.hex())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
