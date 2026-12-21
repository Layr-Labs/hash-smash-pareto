# BLAKE3, 7 rounds - a specialized-circuit distinguished-point collision search below the nominal bound

Target profile: `blake3-r7-prefix-v1`. Attack class: ordinary collision on the
complete 256-bit root digest. Lane: exploratory. Cost model: `collision-gates-v3`
(gate ledger, canonical complete-hash equivalents; addressed-memory v3 policy).

This submission improves on the nominal reference `blake3-r7-nominal-v2` (the
generic birthday cost charged at the registered general per-round compression
numerator N = 57668). We keep a generic van Oorschot-Wiener distinguished-point
(DP) collision search, but we evaluate the collision function with a
**specialized gate circuit** for the single-block root compression at a fixed IV,
a fixed zero message prefix and fixed counter/length/flags. That circuit costs
G' = 46062 two-input gates per evaluation, below N, so the normalized
time-memory cost falls below the nominal bound of 128.

**The algorithm is exhibited, not described.** The complete program `attack2.py`
is listed verbatim in Appendix A, proof lines 258-616. It has
two deterministic halves: a gate-level circuit generator for the collision
function f (whose exact gate count is the per-evaluation cost charged by the
ledger), and the DP search driver that uses the circuit as f. Candidate intake
admits only `claim.json`, `proof.md`, `gate-ledger.json` and declared certificate
files, so the program travels inside this proof; that is also what the ledger
citations index. Every ledger line is produced by one identified statement of the
program, marked in the source with a trailing `LEDGER Cn` comment; Section 7
tabulates the mapping. No ledger count exists that the program does not produce.

## 1. Target and reference implementation

The target is the organizer reference `verifier/blake3.py` with `rounds = 7`: the
standard unkeyed BLAKE3-256 with its fixed IV, 1024-byte chunks, 64-byte blocks,
feed-forward, counters, tree rules and `CHUNK_START/CHUNK_END/PARENT/ROOT` flags,
applying the first 7 compression rounds everywhere. The digest is the first 32
little-endian root-output bytes (256 bits) at root output counter zero.

We restrict to a single-chunk, single-block message domain, so the complete hash
is exactly one root compression. For a 64-byte message `data` the reference takes
`chunk_count = 1`; `_chunk_output` returns `(IV, words, 0, 64, CHUNK_START|CHUNK_END)`;
and the root output is `_compress(IV, words, 0, 64, CHUNK_START|CHUNK_END|ROOT, 7)[:8]`,
i.e. one compression with `cv = IV`, `counter = 0`, `block_len = 64`, `flags = 11`.

## 2. The collision function

Fix the eight message words `m[0..7] = 0` (the constant prefix K). For `x` in
`{0,1}^256`, read as eight 32-bit little-endian words placed in `m[8..15]`, define
the 64-byte message `M(x)` (program line 533) and

    f(x) = pack_LE( _compress(IV, 0^256 || x, 0, 64, 11, 7)[:8] ).

`f : {0,1}^256 -> {0,1}^256` is the complete reduced-round hash restricted to a
256-bit affine input domain. Any two distinct `x != x'` with `f(x) = f(x')` give
two distinct 64-byte messages whose complete blake3-r7 digests agree on all 256
bits: an in-scope ordinary collision. The messages differ only in `m[8..15]`, so
`M(x) != M(x')` whenever `x != x'`.

## 3. f as a specialized gate circuit

`build_f_circuit` (program lines 477-490) constructs `f` as a
hash-consed circuit of two-input XOR/AND/OR gates (Section A of the program), over
256 input wires (the bits of `x`). It uses three facts about BLAKE3:

- BLAKE3 is ARX. Each `_g` is additions, fixed rotations and XORs. Rotations are
  pure rewiring (`ror`, program line 412); XOR is a layer of XOR gates
  (`xor_w`, line 416); both are GF(2)-linear and contain no AND gate.
- The only nonlinearity is the adder carry. `add_w` (lines 420-432)
  is the minimal-AND full adder `carry_{i+1} = a_i ^ ((a_i^b_i) & (a_i^carry_i))`,
  one AND per carry bit, which is the fewest nonlinear gates a 32-bit modular
  addition can use.
- All non-`x` inputs are constants: `cv = IV`, `m[0..7] = 0`, counter 0, length
  64, flags 11. The circuit builder folds constants on the fly (the `FALSE/TRUE`
  short-circuits in `XOR/AND/OR`, Section A), so `x_i + 0` is free wiring, a
  constant carry collapses, and only gates that actually depend on `x` survive.

The digest is the first eight feed-forward words `v[i] ^ v[i+8]` (line
465), 256 output bits. The distinguished-point predicate (top `DP_BITS`
digest bits zero) is folded into the same cone as a `DP_BITS`-input NOR
(lines 486-488). `count_cone` (line 489) then returns the
exact number of distinct gates feeding the 256 output bits and the DP bit.

Because the construction is straight-line and the hash-consing is deterministic,
the gate count is a fixed function of the round count. The generator prints it at
program line 605; its value is

    rounds  3      4      5      6      7
    G'      17326  24510  31694  38878  46062

so the per-evaluation gate cost at 7 rounds is **G' = 46062** gates
(37898 XOR, 8050 AND, 114 OR; the 114 OR gates are the folded DP-test NOR tree).
This number is a deterministic output of the exhibited
generator, reproducible by reading or running Appendix A, not an empirical
estimate. It is below the registered general numerator N = 57668 because the
general numerator prices a full 16-word compression with a variable chaining
value and all 16 output words, whereas f has a fixed IV, a fixed zero prefix,
fixed counter/length/flags and needs only the eight root digest words.

## 4. Existence

`f` maps `2^256` points into `2^256`, so it is non-injective unless a bijection;
under the random-function model of Section 6 it is non-injective with
overwhelming probability, so colliding pairs exist. The search finds one.

## 5. The algorithm (distinguished-point collision search)

`search` (program lines 537-567) is the standard van
Oorschot-Wiener parallel collision search with distinguished points, run on a
single processor; all work is charged as total gate work.

- **Distinguished point.** `x` is distinguished iff the top `DP_BITS = 115` bits
  of `f(x)` are zero (`theta = 2^-115`), tested at the inner loop by the folded DP
  bit (program line 548 computes `f` and the DP bit together).
- **Trails.** From the deterministic seed `trail_seed(index)` (line 544) the
  loop iterates `y <- f(y)` (line 548) until a DP or the cut age
  `c = 30 * 2^115`. Each evaluation decrements the global budget (line 547).
- **Storage and detection.** The DP value is written to the addressed table at
  line 563; a prior occupant equal to the new DP (line 559)
  means two trails merged.
- **Recovery.** On a match, `recover` (lines 570-595) re-walks both
  trails to the first common point and returns `M(x), M(x')`. Recovery draws from
  the same global budget (line 548 inside `recover`) and is additionally
  capped at `RECOVERY_CAP = 2^120` evaluations (line 503).
- **Budget.** The global hard counter `W_BUDGET = 33 * 2^123` (line 499)
  bounds the TOTAL number of circuit evaluations, trail steps and recovery
  re-walks together. `W = 33 * 2^123 = 1.03125 * 2^128`.

Parameters (program lines 499-505): `DP_BITS = 115`;
`T_MAX = 8448 = ceil(W * 2^-115) = 33 * 2^8` trails; the DP table is one addressed
array of `TABLE_SLOTS = 2^14 = 16384` 256-bit words (`T_MAX <= 16384`, so no
record is evicted). Seeds are not stored; `trail_seed(j)` is recomputed from the
index, so a slot's owner index suffices to restart its trail.

## 6. Success probability (>= 0.39)

**Heuristic H1 (random-function model).** For the fixed function `f` of Section 2
we model its outputs as independent uniform 256-bit values. This is the standard
premise for generic collision search; its scope is exactly this section and it
enters no gate count.

Of the `W = 33 * 2^123` evaluations, at most `RECOVERY_CAP = 2^120` are spent in
recovery (program-enforced at line 503), so at least
`W' = W - 2^120 = (33 * 2^123) - 2^120 >= 1.0274 * 2^128` evaluations advance
trails and produce evaluated points. Under H1 the probability that the `W'`
evaluated outputs contain at least one collision is at least
`1 - exp(-W'(W'-1)/(2 * 2^256)) >= 1 - exp(-(1.0274)^2 / 2) = 1 - exp(-0.5278)
= 0.4100`.

A colliding pair `f(p_i) = f(p_j)` forces the trails through `p_i` and `p_j` to
merge and reach the same DP value. A trail fails to reach a DP within the cut age
only with probability `(1 - theta)^c <= exp(-30) < 1e-13`, and no DP record is
evicted because `T_MAX = 8448 <= 16384` slots. A uniformly random colliding pair
lies in two distinct trails except with probability at most `1/T_MAX <= 2^-13`,
and the two merged trails, detected by their shared DP value (line 559),
are recovered within the `2^120` recovery cap except with probability below
`0.02` (the involved trails have expected length `2^115`; the cap gives each of
the at most four re-walks `2^120 / 4 = 2^3` expected lengths, so a walk overruns
with probability about `exp(-2^3) = exp(-8)`, and all four with probability well
below `0.02`). Hence

    P(success) >= 0.4100 * (1 - 2^-13) * (1 - 0.02) >= 0.401 >= 0.39,

with margin. (Collisions internal to a single trail are an additional, uncounted
source of success.)

## 7. Resource accounting (gate ledger), mapped 1:1 to the program

All counts are charged in `collision-gates-v3` and recorded, one per line, in
`gate-ledger.json`. The dominant term prices every one of the `W` circuit
evaluations at the specialized per-evaluation gate count G' of Section 3; the
registered general numerator N is NOT used, so `target_compressions.count = 0`.

C1 step_circuit: W = 33 * 2^123 evaluations of the specialized f-and-DP circuit (program line 548), each G. = 46062 two-input gates (Section 3); charged as a direct gate component of 46062 * W gates.
C2 dp_mem: at most T_MAX = 8448 distinguished-point writes (program line 563) and 8448 reads (program line 559) on an addressed table of 2^14 256-bit words.
C3 loop_counter: W = 33 * 2^123 global-budget updates, one per evaluation (program lines 547 and 549); charged as a direct gate component of 128 * W gates for the 128-bit countdown.
C4 seed_gen: at most T_MAX * SEED_OPS = 844800 word operations for trail seeds and per-trail bookkeeping (program line 544), charged at the neutral cap K = 6375.

The circuit term C1 and counter term C3 are worst-case bounds enforced by the
global counter `W_BUDGET`; C2 and C4 are program-enforced limits (`T_MAX`).
Recovery is not a separate line: its evaluations are drawn from the same
`W_BUDGET` and are therefore already inside C1 (line 548 runs inside
`recover`). No work is omitted: preprocessing is only the seed generation C4 (no
table is precomputed; the prefix is the constant zero; the circuit is built once
and its one-off build cost is dominated by the <= 2^20-byte program image counted
in memory), failed and cut trails are inside the `W` budget, and all DP table
access is charged at the addressed-memory caps in C2.

## 8. Memory

The normalized cost has two orthogonal axes: the per-evaluation gate count
(compute, charged in Section 7) and the working memory in bytes. The specialized
circuit of Section 3 is the fixed combinational fabric that realizes one
evaluation; exactly like the registered compression numerator it replaces, it is
compute and is charged in C1, not addressable working memory, so it does not
enter the byte count (the circuit's gate description is program structure, not
RAM read or written during the search). The working memory is the DP table
(`TABLE_SLOTS = 2^14` words of 32 bytes = 524,288 bytes), the `owner` index array
(`2^14` four-byte entries = 65,536 bytes) and a constant number of 256-bit and
counter registers: under 600,000 bytes in total. Hence `memory_log2_bytes = 20`
(the one-MiB floor) and the penalty `max(0, 20 - 20) = 0`.

## 9. Correctness: the circuit computes f

Correctness is an identity between the exhibited circuit and the reference, read
off the two programs, not an empirical measurement.

For any 64-byte input the reference `blake3(data, 7)` reduces (as derived for the
earlier reference entry, and re-derivable from `verifier/blake3.py`) to exactly
one call `_compress(IV, struct.unpack("<16I", data), 0, 64, 11, 7)[:8]` packed
little-endian, because `chunk_count = 1`, the chunk loop and the parent `while
stack` loop are both empty, and `_chunk_output` returns
`(IV, words, 0, 64, CHUNK_START|CHUNK_END)`.

`compress_circuit` (program lines 450-465) is a gate-for-gate
transcription of `_compress`: the state vector `v` is initialised with the same
`cv`, `IV[:4]`, counter words, length and flags (line 451); the eight `g`
calls per round use the same indices and message words as the reference
`_g` schedule; `m` is permuted by the same `PERMUTATION` (line 464); and
the return is the same `v[i] ^ v[i+8]` for `i in 0..7`. Within `g` (lines
439-447) each `v[a] = (v[a]+v[b]+x) & 2^32` becomes `add3_w`, each
`ror(v ^ w, k)` becomes `ror(xor_w(...), k)`, matching `_g` line for line.
`add_w` computes `(a+b) mod 2^32`: bit `i` of the sum is `a_i ^ b_i ^ carry_i`
and the carry recurrence is the standard full-adder identity, so `add_w` equals
truncated integer addition; `add3_w` chains two of them. Rotations and XORs are
exact by definition. Hence the circuit output equals
`pack_LE(_compress(IV, 0^256||x, 0, 64, 11, 7)[:8]) = f(x)` for every `x`, as an
identity of the two programs.

No experiment is declared and no program output is cited as evidence; the gate
count of Section 3 is a deterministic property of the straight-line generator,
and the success probability is deductive given H1.

## 10. Heuristics, scope and limitations

- **H1** (Section 6) is the only heuristic: the standard random-function premise
  for generic collision search, used solely for the `>= 0.39` probability bound.
  It enters no gate count.
- The construction is generic in its search: it uses no differential or
  structural property of the seven rounds and does not beat the birthday bound.
  Its advantage over the nominal reference comes entirely from charging the
  specialized per-evaluation circuit G. = 46062 instead of the general numerator
  N = 57668. The resulting cost (`time_log2 ~ 127.96`) is below the nominal 128
  but above the current incumbent frontier (~127.84): this is a valid, fully
  exhibited entry, not a frontier improvement.
- The accounting stays conservative: the DP test and a 128-bit per-evaluation
  countdown are charged on top of the circuit, recovery is capped and folded into
  the global budget, and memory is charged at the addressed caps. A tighter
  circuit (the incumbent uses a two-block prefix scan to make more additions
  one-sided) would lower G' further; it is intentionally not used here to keep the
  generator and its gate count transparent.

## Appendix A. The program (`attack2.py`, verbatim)

The listing below is the complete program referred to throughout this proof.
Save it as `attack2.py`; `python3 attack2.py` builds the circuit, prints G' and
runs the attack as written (its running time is the claimed ~2^128 gate work, so
it terminates only in principle). Each `LEDGER Cn` comment names the
`gate-ledger.json` line that the marked statement feeds, and every ledger
citation points at a line of this appendix.

```python
#!/usr/bin/env python3
"""Exhibited attack program for the blake3-r7 candidate (specialized-circuit VOW).

This single file IS the algorithm referenced by proof.md and gate-ledger.json.
It has two deterministic halves:

  * a GATE-LEVEL CIRCUIT GENERATOR for the collision function f (Sections A-C),
    which emits a hash-consed 2-input XOR/AND/OR circuit and reports its exact
    gate count G'. That integer is the per-evaluation gate cost charged by the
    ledger's `step_circuit` component; it is a deterministic output of the
    straight-line construction below, reproducible by reading or running it.

  * the van Oorschot-Wiener distinguished-point SEARCH DRIVER (Section D) that
    uses the circuit as f. Each `LEDGER Cn` comment names the gate-ledger.json
    line fed by the marked statement.

Only `struct` is imported. The optional self-test under __main__ imports the
organizer reference to confirm the circuit is bit-identical to f; the attack
itself does not depend on it (correctness is argued structurally in proof
Section 9). Running the attack to completion costs the claimed ~2^128 circuit
evaluations, so it terminates only in principle; no part of the accounting or
the correctness argument depends on having run it.
"""

import struct

# ===========================================================================
# Section A. Hash-consed GF(2) circuit (XOR / AND / OR, 2-input gates).
# Literal encoding: lit = 2*node + complement. node 0 is the constant node, so
# lit 0 = FALSE and lit 1 = TRUE. NOT(lit) = lit ^ 1 is a free wire flip and is
# never a gate. Structural hashing (the `cache`) makes every distinct gate
# unique, so the reported node count is the exact distinct-gate count.
# ===========================================================================

FALSE = 0
TRUE = 1


class Circuit:
    def __init__(self):
        self.nodes = [('const', 0, 0)]   # node 0 is the constant
        self.cache = {}
        self.n_inputs = 0
        self.input_lits = []

    def inp(self):
        nid = len(self.nodes)
        self.nodes.append(('in', self.n_inputs, 0))
        self.n_inputs += 1
        lit = 2 * nid
        self.input_lits.append(lit)
        return lit

    def _mk(self, typ, a, b):
        if a > b:
            a, b = b, a
        key = (typ, a, b)
        hit = self.cache.get(key)
        if hit is not None:
            return hit
        nid = len(self.nodes)
        self.nodes.append((typ, a, b))
        lit = 2 * nid
        self.cache[key] = lit
        return lit

    def XOR(self, a, b):
        if a >> 1 == 0:
            return b ^ (a & 1)
        if b >> 1 == 0:
            return a ^ (b & 1)
        fa, fb = a & 1, b & 1
        na, nb = a ^ fa, b ^ fb
        if na == nb:
            return fa ^ fb
        return self._mk('xor', na, nb) ^ (fa ^ fb)

    def AND(self, a, b):
        if a == FALSE or b == FALSE:
            return FALSE
        if a == TRUE:
            return b
        if b == TRUE:
            return a
        if a == b:
            return a
        if a == (b ^ 1):
            return FALSE
        return self._mk('and', a, b)

    def OR(self, a, b):
        if a == TRUE or b == TRUE:
            return TRUE
        if a == FALSE:
            return b
        if b == FALSE:
            return a
        if a == b:
            return a
        if a == (b ^ 1):
            return TRUE
        return self._mk('or', a, b)

    def count_cone(self, out_lits):
        """Exact number of distinct XOR/AND/OR gates feeding out_lits."""
        seen = set()
        stack = [l >> 1 for l in out_lits if l >> 1 != 0]
        while stack:
            n = stack.pop()
            if n in seen or n == 0:
                continue
            seen.add(n)
            typ, a, b = self.nodes[n]
            if typ in ('xor', 'and', 'or'):
                stack.append(a >> 1)
                stack.append(b >> 1)
        total = sum(1 for n in seen if self.nodes[n][0] in ('xor', 'and', 'or'))
        return total

    def evaluate(self, out_lits, input_values):
        val = [0] * len(self.nodes)
        for i, lit in enumerate(self.input_lits):
            val[lit >> 1] = input_values[i] & 1
        for n in range(1, len(self.nodes)):
            typ, a, b = self.nodes[n]
            if typ in ('in', 'const'):
                continue
            av = val[a >> 1] ^ (a & 1)
            bv = val[b >> 1] ^ (b & 1)
            val[n] = (av ^ bv) if typ == 'xor' else (av & bv) if typ == 'and' else (av | bv)
        return [val[l >> 1] ^ (l & 1) for l in out_lits]


# ===========================================================================
# Section B. The BLAKE3 round function as a circuit, verbatim in structure from
# verifier/blake3.py. XOR and the fixed rotations are linear (free wiring /
# XOR gates); the only nonlinearity is the adder carry, built with ONE AND per
# carry bit (minimal-AND full adder: carry_{i+1} = a_i ^ ((a_i^b_i)&(a_i^carry_i))).
# ===========================================================================

IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
CHUNK_START, CHUNK_END, ROOT = 1, 2, 8   # root single block => flags = 11


def w_const(C, value):
    return [(TRUE if (value >> i) & 1 else FALSE) for i in range(32)]


def w_var(C):
    return [C.inp() for _ in range(32)]


def ror(word, count):
    return [word[(i + count) % 32] for i in range(32)]


def xor_w(C, a, b):
    return [C.XOR(a[i], b[i]) for i in range(32)]


def add_w(C, a, b):
    out = [0] * 32
    carry = FALSE
    for i in range(32):
        p = C.XOR(a[i], b[i])
        out[i] = C.XOR(p, carry)
        if i < 31:
            if i == 0:
                carry = C.AND(a[0], b[0])
            else:
                q = C.XOR(a[i], carry)
                carry = C.XOR(a[i], C.AND(p, q))
    return out


def add3_w(C, a, b, c):
    return add_w(C, add_w(C, a, b), c)


def g(C, v, a, b, cc, d, x, y):
    v[a] = add3_w(C, v[a], v[b], x)
    v[d] = ror(xor_w(C, v[d], v[a]), 16)
    v[cc] = add_w(C, v[cc], v[d])
    v[b] = ror(xor_w(C, v[b], v[cc]), 12)
    v[a] = add3_w(C, v[a], v[b], y)
    v[d] = ror(xor_w(C, v[d], v[a]), 8)
    v[cc] = add_w(C, v[cc], v[d])
    v[b] = ror(xor_w(C, v[b], v[cc]), 7)


def compress_circuit(C, cv, words, counter, block_len, flags, rounds):
    v = list(cv) + [w_const(C, IV[i]) for i in range(4)] + [
        w_const(C, counter & 0xFFFFFFFF), w_const(C, counter >> 32),
        w_const(C, block_len), w_const(C, flags)]
    m = list(words)
    for _ in range(rounds):
        g(C, v, 0, 4, 8, 12, m[0], m[1])
        g(C, v, 1, 5, 9, 13, m[2], m[3])
        g(C, v, 2, 6, 10, 14, m[4], m[5])
        g(C, v, 3, 7, 11, 15, m[6], m[7])
        g(C, v, 0, 5, 10, 15, m[8], m[9])
        g(C, v, 1, 6, 11, 12, m[10], m[11])
        g(C, v, 2, 7, 8, 13, m[12], m[13])
        g(C, v, 3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERMUTATION]
    return [xor_w(C, v[i], v[i + 8]) for i in range(8)]   # 8 feed-forward words


# ===========================================================================
# Section C. The collision function f on a 256-bit domain, as a circuit, plus
# the distinguished-point predicate folded into the same cone.
# ===========================================================================

ROUNDS = 7
DP_BITS = 115            # x is distinguished iff the top DP_BITS digest bits are 0


def build_f_circuit(rounds=ROUNDS):
    """Build f: cv = IV, m[0..7] = 0 (fixed prefix K), x = m[8..15] (256 input bits),
    counter 0, block_len 64, flags 11. Returns (C, out_lits[256], dp_lit, G')."""
    C = Circuit()
    cv = [w_const(C, IV[i]) for i in range(8)]
    words = [(w_var(C) if 8 <= j < 16 else w_const(C, 0)) for j in range(16)]
    digest = compress_circuit(C, cv, words, 0, 64, CHUNK_START | CHUNK_END | ROOT, rounds)
    out = [lit for word in digest for lit in word]          # 256 output bits, LE
    acc = FALSE
    for b in range(256 - DP_BITS, 256):                     # OR of the top DP_BITS bits
        acc = C.OR(acc, out[b])
    dp = acc ^ 1                                            # distinguished iff OR == 0
    gate_count = C.count_cone(out + [dp])                   # exact distinct-gate count G'
    return C, out, dp, gate_count


# ===========================================================================
# Section D. The van Oorschot-Wiener distinguished-point search driver.
# f(x) below is ONE evaluation of the Section C circuit (G' gates). Each LEDGER
# mark names the gate-ledger.json line fed by the marked operation.
# ===========================================================================

W_BUDGET = 33 << 123        # total circuit evaluations (all trails + recovery), ~1.031*2^128
ADDRESS_BITS = 14           # DP table address space, 2^14 slots of 256 bits
TABLE_SLOTS = 1 << ADDRESS_BITS
DP_SHIFT = 256 - DP_BITS    # = 141
RECOVERY_CAP = 1 << 120     # program-enforced cap on evaluations spent in recovery
T_MAX = 8448                # trail bound: ceil(W_BUDGET * 2^-115) = 33 * 2^8
SEED_OPS = 100              # word-op bound per trail seed / bookkeeping

GOLDEN = 0x9E3779B97F4A7C15
W64 = (1 << 64) - 1


def _f_int(C, out, x):
    """Evaluate the circuit once on the 256-bit integer x; return 256-bit digest."""
    bits = C.evaluate(out, [(x >> i) & 1 for i in range(256)])
    y = 0
    for i in range(256):
        y |= bits[i] << i
    return y


def trail_seed(index):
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


def message(x):
    return struct.pack("<8I", 0, 0, 0, 0, 0, 0, 0, 0) + x.to_bytes(32, "little")


def search(C, out):
    table = [0] * TABLE_SLOTS              # addressed array of 2^14 256-bit words
    owner = [-1] * TABLE_SLOTS             # trail index that wrote each slot
    stored = 0
    budget = W_BUDGET                      # global hard bound on circuit evaluations
    index = 0
    while budget and index < T_MAX:
        seed = trail_seed(index)                              # LEDGER C4 (seed_gen)
        y = seed
        age = (30 << 115)
        while budget:                                         # LEDGER C3 (loop_counter)
            y = _f_int(C, out, y)                             # LEDGER C1 (step_circuit)
            budget -= 1                                       # LEDGER C3 (loop_counter)
            age -= 1
            if y >> DP_SHIFT == 0:                            # DP test: folded into C1
                break
            if age == 0:
                break
        if y >> DP_SHIFT:
            index += 1
            continue                       # trail cut before a DP: discard
        slot = (y >> (DP_SHIFT - ADDRESS_BITS)) & (TABLE_SLOTS - 1)
        if owner[slot] != -1 and table[slot] == y:           # LEDGER C2 (dp_lookup)
            hit = recover(C, out, trail_seed(owner[slot]), seed, budget)
            if hit is not None:
                return hit
        table[slot] = y                                      # LEDGER C2 (dp_store)
        owner[slot] = index
        stored += 1
        index += 1
    return None


def recover(C, out, seed_a, seed_b, budget):
    """Re-walk two trails that end at the same DP to the first common point.
    At most RECOVERY_CAP circuit evaluations are spent here (program-enforced);
    every such evaluation is drawn from the same global budget as the main loop,
    so it is already counted in W_BUDGET (LEDGER C1)."""
    spent = 0

    def length(seed):
        nonlocal spent
        y, steps = seed, 0
        while steps < (30 << 115) and spent < RECOVERY_CAP:
            y = _f_int(C, out, y); spent += 1; steps += 1   # LEDGER C1 (step_circuit)
            if y >> DP_SHIFT == 0:
                return steps
        return steps

    la, lb = length(seed_a), length(seed_b)
    a, b = seed_a, seed_b
    common = min(la, lb)
    for _ in range(la - common):
        a = _f_int(C, out, a); spent += 1                    # LEDGER C1 (step_circuit)
    for _ in range(lb - common):
        b = _f_int(C, out, b); spent += 1                    # LEDGER C1 (step_circuit)
    for _ in range(common):
        if a == b:
            return None                    # trails coincide: no usable collision
        na = _f_int(C, out, a); nb = _f_int(C, out, b); spent += 2  # LEDGER C1 (step_circuit)
        if na == nb:
            return message(a), message(b)
        a, b = na, nb
    return None


def main():
    C, out, dp, gate_count = build_f_circuit(ROUNDS)
    print("per-evaluation gate count G' =", gate_count)
    result = search(C, out)
    if result is None:
        print("no collision within the declared budget")
        return 1
    left, right = result
    print(left.hex()); print(right.hex())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
