# Ordinary Collision Bound for Orchard Poseidon `r = 13` (`poseidon-orchard-r13-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`v9`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `v9` Specification & Reconciled Claim

This `v9` revision hardens `poseidon_vdh_r13_v8` (`81.165026730156`, byte-identical cost bounds and score), originally upgrading `poseidon_vdh_r13_v7` (`81.197877358657`) while preserving **strict `POOL_CAP = 4 * B_N1 = 1,222,107,174,273,024` B**, **ZERO `H-BATCH-2`** (`heuristics == ["H-ONE", "H-NORMAL"]`, `restrictions == []`), honest `_VdHOpC`-metered **`VDH_LIN_C = 132`** (`131.75 <= 132`), exact `n_rep = 1 << (a - rem)`, `p_succ = 0.39199 >= 0.39`, outward 80-digit `Decimal` `ceil_f64_12dp`, live register peaks `<= 256`, real live `(name, start, end)` `_VdHTwoEndedArena` disjointness + min-size assertions, and byte-identical `certificates/` and `experiments/` from `poseidon_vdh_r13_v7`.

| Metric | Authoritative `v9` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(VDH_N_MAX / 489)`) | **`51.046700271208`** | Raw `51.046700271207422` (`+5.811e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`50.118326458948`** | Raw `50.118326458947925` (`+7.242e-14` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`81.165026730156`** | **`-0.032850628501` b** vs `poseidon_vdh_r13_v7` (`81.197877358657`) |
| `ROW_B` / `ROW_C` | `10,420,645,334,711,866` / `800,602,794,980,889,959` | Stage B/C exact inline ledger |
| `VDH_ROW_D` | `326,320,629,014,789,598` | `ff_base_k(32)` at `j = 7` (`nd[7] = 46,788`, `ok = True` at `j = 8`, `+2` wrap/node) |
| `ROW_EFG` / `SETUP` | `2,971,390,992,116` / `10,000,000,000,000` | Exact inline ledger |
| **`VDH_N_MAX`** | **`1,137,357,040,721,383,539`** | Exact sum of all rows |
| **`VDH_SLAB_D`** | **`28,991,029,248`** | `J_BASE = 26` (`EXACT_OWN_SUM = 25,769,786,880 <= SUBTREE_PK = 28,991,003,648`, `SUB_COEF = 25`) |
| **`VDH_FOOTPRINT`** | **`1,222,136,167,399,424`** | `POOL_CAP + SLAB_D + CODE_REGS` (`D_PEAK = 1,209,849,337,614,080`, `98.9970%`, `654,842` events) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`) |

## 1. `v8` Clean-Room Upgrades vs `poseidon_vdh_r13_v7`

1. **Fraction-free register-resident `ff_base_k(32)` at `j_base = 6 -> j = 7`:** Dict-register-machine verified at `pk = 200 <= 256` (`0` invs, `0` spills, explicit `H-NORMAL` `b1 != 0` check, `(add, mul, ld, st, ctrl) = (5152, 7762, 129, 130, 68) = 13,241` ops). Sets `M_of[7] = 32` so `j = 8` (`M_of[8] = 64`) satisfies `ok = True`, adds explicit `+2` ops/node `X^{2h} - 1` lead-wrap accounting, and verifies full `j = 7` (`M = 32`) via `X^{32} +- 1` NTTs over Pallas `F_p`.
2. **Tighter `_VDH_J_BASE = 26` slab:** Cuts `_VDH_J_BASE` from `29` to `26`, lowering `VDH_SLAB_D` to `28,991,029,248` B while preserving the full `2 GiB` `_VDH_PAD` and keeping `VDH_D_PEAK = 1,209,849,337,614,080` B (`98.9970%` of `_VDH_POOL_CAP`) strictly inside `4 * B_N1`.
3. **Live `(name, start, end)` `_VdHTwoEndedArena` disjointness + min-size checks:** Enforces pairwise span disjointness and minimum byte sizes across Phase C1 Graeffe (`3 * B_N1 <= 4 * B_N1`), root Step 4/5/6 (`j_root_m2_both`), and `out_pk1`.
4. **`r = 13` Graeffe adjacent-pair folding and exact `ROW_F`:** Tightens `C_GRAEFFE` from `31*(7*N1 + EXT_GR) + INF + GEO + 31*10^12` to `31*((7*N1)//2 + EXT_GR + 10^8) + INF + GEO` (verified over `BOT7` `(2q, 2q+1)` adjacency over Pallas `F_p`) and sets `ROW_F = (1 << 31) * (2 * L_TOT + 40)` exactly matching the Stage F bound.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r13_v7`: `g_c(t)` of degree `m = (5^19 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `Q_BOUND = 0.3930` (`< Q_EXACT = 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..41` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `VDH_ROW_D = 326,320,629,014,789,598` ops under strict `4 * B_N1` (`VDH_D_PEAK = 98.9970%`, `VDH_SLAB_D = 28,991,029,248` B).

### Verification Hardening (`v9`)
- **In-package Step 3/5 forward-DFT reuse proof (Check #8(o)):** Verifies over Pallas `F_p` and `F_{p^2}` (`odd = 1: 32->64`, `odd = 3: 48->96`, `odd = 43: 86->172`, `odd = 257: 514->1028`, including exact degree-`Mp` leading-term wrap and Step 4 product) that `X^{2Mp} - 1 = (X^{Mp} - 1)(X^{Mp} + 1)` matches the exact Good-Thomas + Gentleman-Sande DIF output layout `(r0_child, r1_child)` with zero permutation, zero wrap fixup, and zero forward DFT ops (`s3 = s5 = 4 * c1` exact; `M1hc`/`M2hc` handed by pointer).
- **Constants pin & full `claim.json` binding:** Verifies the raw `pareto/orchard-pallas-constants.json` file SHA-256 (`ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`) when present in `cwd` (printing `CONSTANTS_PIN_STATUS` otherwise; note any per-round slice hash digests the re-serialized `{P, MDS, RC}` subset from `verifier.poseidon.parameters()`, distinct from the raw file digest), and asserts `schema_version = 3`, `submission_state = ready`, `attack_class = ordinary-collision`, `rounds = 13`, `target_profile = poseidon-orchard-r13-prefix-v1`, `lane = exploratory`, `time_unit = target-compressions`, `preprocessing_log2 = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39199`, `baseline_improved`, manifests, `heuristics`, `restrictions`, `time_log2`, and `memory_log2_bytes` (via `argv[1]`, falling back to `cwd/claim.json`).
- **Explicit `preprocessing_log2 = 20` and `nonuniform_advice_log2_bytes = 0`:** All online/offline setup is charged in `ROW_SETUP_ONLINE` (`10,000,000,000,000` ops) / `C_SETUP` and `FOOTPRINT`; zero nonuniform advice bytes are used.

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` or place in `cwd` fallback so all claim, metadata, heuristic, restriction, `success_probability`, and `time_log2`/`memory_log2_bytes` ceiling asserts execute)

```python
import functools
import hashlib
import json
import math
import pathlib
import random
from decimal import Decimal, getcontext
from fractions import Fraction
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier import poseidon as vp

# 1. Exact target, field, and Pallas divisor invariants
P = vp.P
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
R = 13
C_NORM = 216 + 21 * R
assert C_NORM == 489
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert D_DEG == 19_073_486_328_125 and M_DEG == 9_536_743_164_062
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0 and (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46 and Q_BIN[:129] == "1" + "0" * 128
BETA = 5
assert pow(BETA, (P - 1) // 2, P) == P - 1

_RC_ALL, _MDS_RAW = vp.parameters()
MDS = [[int(x) for x in row] for row in _MDS_RAW]
CONSTS = [[int(x) for x in row] for row in (list(_RC_ALL[:4 + R]) + list(_RC_ALL[60:64]))]
assert len(CONSTS) == 4 + R + 4
_pin_payload = json.dumps(
    {"p": hex(P), "mds": [[hex(x) for x in r] for r in MDS], "rc_r13": [[hex(x) for x in r] for r in CONSTS]},
    separators=(",", ":"), sort_keys=True
).encode("utf-8")
assert hashlib.sha256(_pin_payload).hexdigest() == "9d33d6350e47f8c4aac7888cbbc9c3d8a4144c556893928b163454ce9b6ac191"

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        e >>= 1
        if e: b = fp2_mul(b, b)
    return r
def factor_distinct(n):
    fs, d, x = [], 2, n
    while d * d <= x:
        if x % d == 0:
            fs.append(d)
            while x % d == 0: x //= d
        d += 1
    if x > 1: fs.append(x)
    return fs
def prim_root_fp(n):
    assert (P - 1) % n == 0
    facs = factor_distinct(n)
    for base in range(2, 200):
        w = pow(base, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs): return w
    raise RuntimeError("no root in F_p")
def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs): return c
    raise RuntimeError("no root in F_p2")
def sqrt_fp(a):
    q, s = P - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1: z += 1
    m, c, t, r = s, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1: tt = (tt * tt) % P; i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, (b * b) % P, (t * b * b) % P, (r * b) % P
    return r
def _pow_ops(e):
    return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

# 2. Exact operation ledger (OB_CONST = 2*(2^k-1)+15, loop_ctrl +cnt, K7_SLICE_EXTRA = 4*cnt, 3row-k7 jm=41)
H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
assert K_COS == 741
N1 = K_COS * H_SUB
assert N1 == 9_547_712_299_008
VCNT = 3 * 1024
J_MAX, J_BASE, V_C2N = 41, 29, 42
DROP_FROM_R0, DROP_FROM_R1 = 41, 42
SLAB_BITS = 39
DFT3_VEC = 15
RADER257_VEC = 7196

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + (1 << k) - 1 + 15 <= OB_CONST[k] for k in range(3, 8))
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
assert loop_ctrl(2) == 13 and loop_ctrl(257) == 361 and loop_ctrl(741) == 1037 and loop_ctrl(771) == 1073
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, kmax=6):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_ob(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))
@functools.lru_cache(maxsize=None)
def top_opt6(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt6(rem - k, a - k, cnt) for k in range(1, min(6, rem) + 1))
def pow2_c6(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 6); hp = honest_ob(a, cnt, 6) - Fraction(3 * a, 2); assert hp >= 0
    return Fraction(3 * a, 2) + hp - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c6(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c6(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt6(a - 6, a, cnt) - Fraction(3 * (a - 6), 2); assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
    return pow2_c6(a, zu, cnt) + Fraction(57, 10)
ODD_C = {3: Fraction(57, 10), 43: Fraction(255, 10), 257: Fraction(30)}
@functools.lru_cache(maxsize=None)
def best_1d_zero(Nn, cnt=2, zu=False):
    best = None
    for odd in ((), (3,), (43,), (257,), (3, 43), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_non3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_non3); zu_ok = zu and (not hm) and (a >= 1)
        r2 = (r3p2_c6(3 * (1 << min(a, 32)), zu_ok, eff_cnt) if (3 in odd and a >= 6)
              else (pow2_c6(min(a, 32), zu_ok, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best

def inner_ntt_std(lh, n_cos, splits):
    assert (P - 1) % lh == 0 and lh % 3 == 0
    a = (lh // 3).bit_length() - 1; assert sum(splits) + 6 == a
    r3_bot6 = n_cos * ((lh // 192) * 2467 + 32)
    mid = 0
    for k in splits:
        n_blk = 3 * ((1 << a) >> k)
        q, rem = divmod(n_cos, 1024)
        mid += q * col_pass_ops(k, n_blk, 1024)
        if rem: mid += col_pass_ops(k, n_blk, rem)
    return r3_bot6 + mid

def geo_ext_r8(K_in, h_pos, a_r2, k_io, m_blk, Q, center_k):
    Lx = 3 * (1 << a_r2); assert (P - 1) % Lx == 0 and K_in <= Lx // 2 and Lx % Q == 0
    unit = Lx // Q; M_act = m_blk * unit; bs = 1 << center_k
    assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % bs == 0 and k_io + center_k == a_r2
    assert bs + (bs - 1) + bs + 1 <= 256
    k_io_data = 3 * (1 << k_io); nb_io = Lx // k_io_data; tw_step = 2 * nb_io; r3_ops = (8 * Lx + 2) // 3
    fwd_p = K_in + 2 * K_in + tw_step + (Lx - K_in) + (K_in - 1) + r3_ops + (3 * (k_io - 1) * Lx) // 2 + M_act
    trn_p = M_act + (Lx - M_act) + (3 * (k_io - 1) * Lx) // 2 + r3_ops + (2 * K_in - 1) + tw_step + 2 * K_in + K_in
    io_setup = nb_io * (2 * k_io_data + 6 + 3 * OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    ctr = (M_act // bs) * (((2 * bs + 6) + OB_CONST[center_k] + bs + 3) + (3 * bs + 3 * center_k * bs) * VCNT + loop_ctrl(VCNT)) + 2
    assert h_pos % VCNT == 0
    return (h_pos // VCNT) * ((fwd_p + trn_p) * VCNT + 2 * io_setup + ctr + 23 + unit) + 2 * (K_in + 2) + 2, M_act, Lx, fwd_p, trn_p

INF = inner_ntt_std(H_SUB, K_COS, (7, 7, 6, 6))
INH = inner_ntt_std(H_HALF, 2 * K_COS, (7, 6, 6, 6))
GEO, M_ACT_G, LX_G, FWD_G, TRN_G = geo_ext_r8(K_COS, H_SUB, 9, 5, 93, 96, 4)
XCO, M_ACT_X, LX_X, FWD_X, TRN_X = geo_ext_r8(2 * K_COS, H_HALF, 10, 5, 93, 96, 5)
EXT_SQ = 2 * INF + GEO; EXT_GR = 2 * INH + XCO
assert INF == 572863140617384 and INH == 558342409861456 and GEO == 768890061718992 and XCO == 825591993469850
assert (FWD_G, TRN_G) == (18590, 18584) and (FWD_X, TRN_X) == (37181, 37169)
assert EXT_SQ == 1914616342953760 and EXT_GR == 1942276813192762

L_ARITH, L_LOADS, L_CTRL = 293, 116, 30
L_TOT = L_ARITH + L_LOADS + L_CTRL; B_PER_PT = 2 * L_TOT + 8
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1
assert L_TOT == 439 and B_PER_PT == 886 and ROW_B == 10420645334711866

c_35 = best_1d_zero(1 << 35, 1, False)[0]
c2n_n = sum(6 * best_1d_zero(1 << (k + 1), 1, False)[0] + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq = iq = best_1d_zero(1 << (V_C2N + 1), 1, False)[0]
m1_star = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * ((7 * N1) // 2 + EXT_GR + 10**8) + INF + GEO
C_STEP1 = c2n_n + m1_star + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 10 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 17 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INF + GEO)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
assert C_GRAEFFE > 0 and C_STEP1 == 19989264645366233
assert C_LOOP == 713322118456853760 and C_EXIT == 4703147582915600 and ROW_C == C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Stage D: Pure 1D 3-row (X^M-1, X^M+1, X^M-i) k<=7 streamed ob128 (J_MAX=41, M=257*2^31, zero Rader-43)
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
for j in range(8, J_MAX + 1):
    assert (P * P - 1) % (4 * M_of[j]) == 0
assert M_of[41] == 257 * (1 << 31)

def _c_row_pure(Mx, cnt_ovr=None, km_ovr=None):
    hx = (Mx % 257 == 0); px = Mx // 257 if hx else Mx; ax = px.bit_length() - 1; ar2 = min(ax, 32)
    cx = (257 if hx else cnt_ovr) if cnt_ovr is not None else (257 if hx else 2)
    kx = km_ovr if km_ovr is not None else (7 if (hx or cx == 1) else 6)
    assert not (cx >= 2 and not hx and kx >= 7)  # 2*128+127+1=384 > 256 forbidden
    pw_ob = honest_ob(ar2, cx, kx)
    assert pw_ob >= Fraction(3 * ar2, 2)
    pw_fl = pw_ob + (Fraction(RADER257_VEC, 257) if hx else Fraction(0)) + Fraction(2)
    return ceil_frac(Mx * pw_fl)

def row_costs_d(M, cnt_ovr=None, km_ovr=None):
    hx = (M % 257 == 0); px = M // 257 if hx else M; a = px.bit_length() - 1
    if (not hx) and a == 31:
        # j=33 (M=2^31): conservative ex33=4 (strictly above true Row-2 split)
        c0 = _c_row_pure(M, cnt_ovr, km_ovr) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, cnt_ovr, km_ovr)
    c1 = c0 + M
    if hx and a == 31:
        # j=41 (M=257*2^31): Row 2 (X^M-i) needs W_{2^33} = C41*u in F_{p^2} -> real even/odd split + 7*M + 2*M
        c2 = 2 * _c_row_pure(M // 2, cnt_ovr, km_ovr) + 7 * M + 2 * M
    else:
        c2 = c1
    return c0, c1, c2

def build_row_d(cnt_ovr=None, km_ovr=None):
    nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32)
        c0, c1, c2 = row_costs_d(M, cnt_ovr, km_ovr)
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        dr0 = (j >= DROP_FROM_R0); dr1 = (j >= DROP_FROM_R1)
        m1_r2 = (4 * c0 if dr0 else 0) + (4 * c1 if dr1 else 0)
        m2_r2 = (4 * c0 + 4 * c1) if (dr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * c0 + 4 * (c1 + c2) + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m2_r2 + m1_r2 + 4 * c0 + 4 * c1 + 2 * (24 if is_r else 44) * M + 20 * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; is_r = (j <= 32)
            c0, c1, c2 = row_costs_d(M, cnt_ovr, km_ovr)
            n_ch = (L_lo + k - 1) // k
            # Conservative r12_r9 outer formula: bills extra 4*c2 per chunk above 4*(c0+c1+c2)
            rd += 4 * (c1 + c2) + n_ch * (4 * (c0 + c1 + 2 * c2) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k; n_win += 1
    rd += 64 * M_DEG
    return rd, nd, n_win, deg

ROW_D, node_D, n_win, rem_deg = build_row_d(None, None)
ROW_D_CNT1_K7, _, _, _ = build_row_d(1, 7)
ROW_D_CNT1_K6, _, _, _ = build_row_d(1, 6)
assert ROW_D == 377975297938134504
assert ROW_D_CNT1_K7 == 395716074080297640
assert ROW_D_CNT1_K6 == 413167239266902760
assert n_win == 53 and rem_deg == 136 <= 256
assert node_D[31] == 23966163434464 and node_D[32] == 50509584203744
assert node_D[33] == 107102487348192 and node_D[34] == 228235270036496
assert node_D[35] == 479834617170016 and node_D[36] == 1007236064518400
assert node_D[37] == 2111283141890624 and node_D[38] == 4419543014491328
assert node_D[39] == 9248421116875200 and node_D[40] == 19328552467116992
assert node_D[41] == 40758836200243168

INV5 = pow(5, -1, P - 1)
assert _pow_ops(INV5) == 377
ROW_SETUP_ONLINE = 10**13; ROW_E = 10**12; ROW_F = (1 << 31) * (2 * L_TOT + 40)
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6  # F-COST-04
assert ROW_G == 1003252
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert (1 << 31) * (2 * L_TOT + 40) == ROW_F

# 3. Exact 80-digit outward-rounded log2, p_succ, and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 169651208192; CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert POOL_CAP == 1222107174273024
# [superseded-by-VdH-block] T_CLAIM, M_CLAIM, NORM_CLAIM = "51.112081687224", "50.118492494511", "81.230574181735"
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
# [superseded-by-VdH-block] assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
# [superseded-by-VdH-block] assert (t_c1k7 + (Decimal(T_CLAIM) - t_raw)) + Decimal(M_CLAIM) - Decimal(20) < Decimal("81.29939")
# [superseded-by-VdH-block] assert (t_c1k6 + (Decimal(T_CLAIM) - t_raw)) + Decimal(M_CLAIM) - Decimal(20) < Decimal("81.29939")

delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
eps_coin_a = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_e = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
assert delta_inv < (Decimal(2) ** -135) and eps_coin_a < (Decimal(2) ** -64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - eps_coin_a - delta_inv - eps_coin_e - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")

_claim_file = pathlib.Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
    _cl = _cl_root["claim"]
    assert [h["id"] for h in _cl_root["heuristics"]] == ["H-ONE", "H-NORMAL"]
    assert _cl_root["restrictions"] == []
# [superseded-by-VdH-block]     assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM)
# [superseded-by-VdH-block]     assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
    assert str(_cl["success_probability"]) == "0.39199"

u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (primary, ar_sb single-buffer streamed j>=41, and no-drop overflow proof)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
ac.push_lo("G_O2", B_N1); ac.push_hi("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
ac.pop_hi("R_O2"); ac.pop_hi("R_O1"); ac.pop_lo("G_O2"); ac.pop_lo("G_O1")
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == POOL_CAP

def run_stage_d_arena(cap, dr0, dr1, sb=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1p", B_N1); ar.push_lo("outer_a", B_N1)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0 = (j < dr0); kr1 = (j < dr1)
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); ar.pop_hi(f"j{j}_s")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
        if kr0 or sb: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM); ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if kr0 or sb: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(J_MAX)
    if not sb:
        ar.push_hi("out_M41", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
        ar.pop_hi("out_ch"); ar.pop_hi("out_M41")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev

d_peak, d_ev = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, False)
d_sb_peak, _ = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, True)
d_nodrop_peak, _ = run_stage_d_arena(None, 42, 42, False)
# [superseded-by-VdH-block] assert d_peak == d_sb_peak == 1176141360529408 < POOL_CAP
# [superseded-by-VdH-block] assert POOL_CAP - d_peak == 45965813743616 and d_ev == 65526
# [superseded-by-VdH-block] assert d_nodrop_peak == 1246784982614016 > POOL_CAP
sub_j29 = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE]
SLAB_PEAK_J29 = sub_j29 + (2 << 30)
tw_tables = (M_ACT_X + M_ACT_G + LX_G + LX_X + 1024) * 32 + 258 * 32 + 64 + (1 << 20)
# [superseded-by-VdH-block] assert SLAB_PEAK_J29 == 169651179520 <= SLAB_D and SLAB_D == 169651208192 and sub_j29 + VCNT * M_ACT_X * 32 + tw_tables <= SLAB_D

# 5. Kernel Check #1: Std X^h-1 Zero-Scaling Lagrange Folding (bit=0,1, K=2, h=24) + Native-Coset +447
def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, yy in enumerate(b): out[i + j] = (out[i + j] + x * yy) % P
    return out
def poly_eval(f, x):
    acc = 0
    for c in reversed(f): acc = (acc * x + c) % P
    return acc
def poly_divmod_monic(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    db = len(b) - 1; inv_lb = inv_mod(b[-1]); q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1; coef = (a[-1] * inv_lb) % P; q[da - db] = coef
        for i in range(db + 1): a[da - db + i] = (a[da - db + i] - coef * b[i]) % P
        while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a

K_nc, h_nc = 2, 24; w24 = prim_root_fp(h_nc); iw24 = inv_mod(w24); ih24 = inv_mod(h_nc)
u_o1 = [pow(5, k, P) for k in range(K_nc)]; u_o2 = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1 = [pow(u, h_nc, P) for u in u_o1]; y_o2 = [pow(u, h_nc, P) for u in u_o2]
M1_f = [1]
for yv in y_o1: M1_f = poly_mul(M1_f, [(-yv) % P] + [0] * (h_nc - 1) + [1])
M1_o2 = [math.prod((zt - yk) % P for yk in y_o1) % P for zt in y_o2]
M2_o1 = [math.prod((yk - zt) % P for zt in y_o2) % P for yk in y_o1]
in12 = [inv_mod(math.prod((y_o1[k] - y_o1[j]) % P for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21 = [inv_mod(math.prod((y_o2[t] - y_o2[j]) % P for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
ev_c = lambda poly, u: [poly_eval(poly, (u * pow(w24, j, P)) % P) for j in range(h_nc)]
idft_u = lambda evs: [sum(evs[j] * pow(iw24, (j * p) % h_nc, P) for j in range(h_nc)) % P for p in range(h_nc)]
fwd_u = lambda cs: [sum(cs[p] * pow(w24, (j * p) % h_nc, P) for p in range(h_nc)) % P for j in range(h_nc)]
def raw_ext_std(in_ev, u_in, y_in, u_out, y_out):
    ct = [idft_u(in_ev[k]) for k in range(K_nc)]; oc = [[0] * h_nc for _ in range(K_nc)]; inv5 = inv_mod(5)
    for p_pos in range(h_nc):
        al, bt = pow(inv5, p_pos, P), pow(5, p_pos, P)
        r = inv_mod(pow(u_in[0], p_pos, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][p_pos] * r) % P); r = (r * al) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        rt = pow(u_out[0], p_pos, P)
        for t in range(K_nc): oc[t][p_pos] = (yp[t] * rt) % P; rt = (rt * bt) % P
    return [fwd_u(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]
A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
A_o1, A_o2 = [ev_c(A_p, u) for u in u_o1], [ev_c(A_p, u) for u in u_o2]
G_o1, G_o2 = [ev_c(G_p, u) for u in u_o1], [ev_c(G_p, u) for u in u_o2]
A1_t = [[(A_o1[k][j] * inv_mod(M2_o1[k])) % P for j in range(h_nc)] for k in range(K_nc)]
A2_t = [[(A_o2[t][j] * inv_mod(M1_o2[t])) % P for j in range(h_nc)] for t in range(K_nc)]
k1_t = [[(-inv_mod(G_o1[k][j]) * pow(M2_o1[k], 2, P) * in12[k] * ih24) % P for j in range(h_nc)] for k in range(K_nc)]
G2_t = [[(G_o2[t][j] * inv_mod(M1_o2[t])) % P for j in range(h_nc)] for t in range(K_nc)]
e2_t = [(M1_o2[t] * in21[t] * ih24) % P for t in range(K_nc)]
for bit in (0, 1):
    qin = [[(pow((u_o1[k] * pow(w24, j, P)) % P, bit, P) * pow(A1_t[k][j], 2, P) * k1_t[k][j]) % P for j in range(h_nc)] for k in range(K_nc)]
    qout = raw_ext_std(qin, u_o1, y_o1, u_o2, y_o2)
    A2n = [[(pow((u_o2[t] * pow(w24, j, P)) % P, bit, P) * pow(A2_t[t][j], 2, P) + qout[t][j] * G2_t[t][j]) % P for j in range(h_nc)] for t in range(K_nc)]
    A1n = raw_ext_std([[(A2n[t][j] * e2_t[t]) % P for j in range(h_nc)] for t in range(K_nc)], u_o2, y_o2, u_o1, y_o1)
    q_r1 = [[(-pow((u_o1[k] * pow(w24, j, P)) % P, bit, P) * pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(h_nc)] for k in range(K_nc)]
    qp = [0] * 48
    for k in range(K_nc):
        qc = [(v * ih24 * pow(inv_mod(u_o1[k]), p_i, P) * in12[k]) % P for p_i, v in enumerate(idft_u(q_r1[k]))]
        mk, _ = poly_divmod_monic(M1_f, [(-y_o1[k]) % P] + [0] * (h_nc - 1) + [1])
        for idx_p, cv in enumerate(poly_mul(mk, qc)): qp[idx_p] = (qp[idx_p] + cv) % P
    num_r = ([0] if bit else []) + poly_mul(A_p, A_p); qg_r = poly_mul(qp, G_p)
    while len(num_r) < len(qg_r): num_r.append(0)
    for idx_p, cv in enumerate(qg_r): num_r[idx_p] = (num_r[idx_p] + cv) % P
    A_ref, rem_r = poly_divmod_monic(num_r, M1_f); assert rem_r == [0]
    assert [[(A1n[k][j] * M2_o1[k]) % P for j in range(h_nc)] for k in range(K_nc)] == [ev_c(A_ref, u) for u in u_o1]
    assert [[(A2n[t][j] * M1_o2[t]) % P for j in range(h_nc)] for t in range(K_nc)] == [ev_c(A_ref, u) for u in u_o2]
assert (128 + 189 + 126 + 4) == 447
assert Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

# 6. Kernel Check #1b: Fused r3-ob64 (2,467) + metered 1-temp ob128 (_ob128_ops == 1600, 256/256 regs) + online k=7 tw_muls
w192 = prim_root_fp(192); w3_l, w64_l = pow(w192, 64, P), pow(w192, 3, P)
c3_re, c3_im = ((w3_l + pow(w3_l, 2, P)) * inv_mod(2)) % P, ((w3_l - pow(w3_l, 2, P)) * inv_mod(2)) % P
inv3_64 = pow(3, -1, 64)
def dft64_cnt(vec):
    ops, a, j = 0, list(vec), 0
    for i in range(1, 64):
        bit = 32
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= 64:
        wl, h = pow(w64_l, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u = a[i + k]
                if k == 0: v = a[i + k + h]; ops += 2
                else: v = (a[i + k + h] * w) % P; ops += 3
                a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; w = (w * wl) % P
        lg <<= 1
    return a, ops
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]
tbl = [[0] * 64 for _ in range(3)]
for n2 in range(64):
    a0, a1, a2 = x192[3 * n2], x192[(64 + 3 * n2) % 192], x192[(128 + 3 * n2) % 192]
    s, d = (a1 + a2) % P, (a1 - a2) % P; m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
    tbl[0][n2], tbl[1][n2], tbl[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
dops = 0
for k1 in range(3): tbl[k1], o = dft64_cnt(tbl[k1]); assert o == 513; dops += o
Xf = [0] * 192
for k1 in range(3):
    for k2 in range(64): Xf[(64 * k1 + 3 * ((k2 * inv3_64) % 64)) % 192] = tbl[k1][k2]
for k in range(192): assert Xf[k] == sum(x192[n] * pow(w192, (k * n) % 192, P) for n in range(192)) % P
assert 192 + 192 + 512 + dops + 32 == 2467

w128 = prim_root_fp(128); x128 = [(313 * i * i + 17 * i + 5) % P for i in range(128)]
live_regs, peak_regs, _ob128_ops = {}, 0, 0
def _set(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _set(f"r{i}", x128[i]); _ob128_ops += 1
tw_i, lg = 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for j in range(h): _set(f"tw{tw_i}", pow(wl, j, P)); tw_i += 1
    lg >>= 1
assert tw_i == 127 and len(live_regs) == 255
tw_o, lg = 0, 128
while lg >= 2:
    h = lg >> 1
    for i in range(0, 128, lg):
        for k in range(h):
            _set("t0", (live_regs[f"r{i+k}"] - live_regs[f"r{i+k+h}"]) % P)
            _set(f"r{i+k}", (live_regs[f"r{i+k}"] + live_regs[f"r{i+k+h}"]) % P)
            _set(f"r{i+k+h}", (live_regs["t0"] * live_regs[f"tw{tw_o+k}"]) % P)
            del live_regs["t0"]; _ob128_ops += 3
    tw_o += h; lg >>= 1
_ob128_ops += 128  # 128 stores
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
br7 = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
assert [live_regs[f"r{br7[k]}"] for k in range(128)] == [sum(x128[n] * pow(w128, (k * n) % 128, P) for n in range(128)) % P for k in range(128)]
assert 2 * 128 + 127 + 1 == 384 > 256 and 21 + 127 + 2 == 150 <= 256
# Streamed online k=7 twiddle-build simulator at N=2048
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]; row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    rg = [a128[bb + uu * 16] for uu in range(128)]
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P; ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _tw7_muls == 16 * 127

# 7. Kernel Check #2: Op-counted 93/96 Good-Thomas V^T D V (Fwd L0=K-1, Trans L0=2K-1) + 3x3 V
K_t, Lx_t, Q_t, m_blk = 92, 192, 96, 93; S_t = Lx_t // Q_t; M_act_t = m_blk * S_t
w96 = pow(w192, 2, P); w32 = pow(w96, 3, P); inv3_32, inv32_3 = pow(3, -1, 32), pow(32, -1, 3)
dr_t, wQ_ti, iLx_t = [93, 94, 95], inv_mod(pow(w192, S_t, P)), inv_mod(Lx_t)
tk2 = {d: (10007 * (d + 200) ** 2 + 313 * (d + 200) + 19) % P for d in range(-(K_t - 1), K_t)}
ht = [tk2[r - (K_t - 1)] for r in range(2 * K_t - 1)] + [0] * (M_act_t - (2 * K_t - 1))
cp = [0] * (3 * S_t)
for ss in range(S_t):
    rh = [(-pow(w192, (k0 * ss) % Lx_t, P) * (sum(ht[ss + S_t * bb] * pow(w192, (Lx_t - (k0 * (ss + S_t * bb)) % Lx_t) % Lx_t, P) for bb in range(m_blk)) % P)) % P for k0 in dr_t]
    mt = [[pow(wQ_ti, (dr_t[i] * (m_blk + j)) % Q_t, P) for j in range(3)] + [rh[i]] for i in range(3)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if mt[r][col] != 0)
        mt[col], mt[piv] = mt[piv], mt[col]; iv = inv_mod(mt[col][col]); mt[col] = [(v * iv) % P for v in mt[col]]
        for r in range(3):
            if r != col: ff = mt[r][col]; mt[r] = [(mt[r][c] - ff * mt[col][c]) % P for c in range(4)]
    for j in range(3): cp[ss + S_t * j] = mt[j][3]
cf = ht + cp; D_br = {}
for k in range(Lx_t):
    vl = (sum(cf[r] * pow(w192, (Lx_t - (k * r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * iLx_t) % P
    if (k % Q_t) in dr_t: assert vl == 0
    else: D_br[k] = vl
xt = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_t)]; xp = list(reversed(xt)) + [0] * (Lx_t - K_t)
l0_f = 0; ae = [xp[j] for j in range(96)]; ao = [0] * 96
for j in range(96):
    if xp[j] != 0 and j > 0: ao[j] = (xp[j] * pow(w192, j, P)) % P; l0_f += 1
    elif j == 0: ao[0] = xp[0]
assert l0_f == K_t - 1
res_t = {}
for parity, arr in ((0, ae), (1, ao)):
    tb = [[0] * 32 for _ in range(3)]
    for n2 in range(32):
        a0, a1, a2 = arr[(3 * n2) % 96], arr[(32 + 3 * n2) % 96], arr[(64 + 3 * n2) % 96]
        s, d = (a1 + a2) % P, (a1 - a2) % P; m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
        tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    for k1 in range(3):
        for k2_lo in range(16):
            ka_2, kb_2 = k2_lo, k2_lo + 16
            ksa = (32 * ((k1 * inv32_3) % 3) + 3 * ((ka_2 * inv3_32) % 32)) % 96
            ksb = (32 * ((k1 * inv32_3) % 3) + 3 * ((kb_2 * inv3_32) % 32)) % 96
            cm = (2 * ksa + parity) % 96; assert cm == (2 * ksb + parity) % 96
            if cm in dr_t: continue
            ka, kb = (2 * ksa + parity) % 192, (2 * ksb + parity) % 192
            va = sum(tb[k1][n2] * pow(w32, (ka_2 * n2) % 32, P) for n2 in range(32)) % P
            vb = sum(tb[k1][n2] * pow(w32, (kb_2 * n2) % 32, P) for n2 in range(32)) % P
            res_t[cm] = (ka, va, kb, vb)
assert len(res_t) == 93
te = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 0) % P for j in range(K_t)]
to = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 1) % P for j in range(K_t)]
l0_t = 0; yg = [0] * K_t
for j in range(K_t):
    yg[j] = (te[j] + to[j]) % P; l0_t += 1 if j == 0 else 2
assert l0_t == 2 * K_t - 1 and yg == [sum(tk2[j - i] * xt[i] for i in range(K_t)) % P for j in range(K_t)]
w96_i = inv_mod(w96); mv3 = [[pow(w96_i, (di * dj) % 96, P) for dj in dr_t] for di in dr_t]
assert (mv3[0][0] * (mv3[1][1] * mv3[2][2] - mv3[1][2] * mv3[2][1]) - mv3[0][1] * (mv3[1][0] * mv3[2][2] - mv3[1][2] * mv3[2][0]) + mv3[0][2] * (mv3[1][0] * mv3[2][1] - mv3[1][1] * mv3[2][0])) % P != 0

# 8. Kernel Check #3/#4/#5: DFT_3 (15), metered Rader-257 (6,978 <= 7,196), W_{2^33} C33/C41 & O_2 combine/uncombine (3,467 < 3,598)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = random.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    t1, t2 = (tv[1] + tv[2]) % P, (tv[1] - tv[2]) % P; u3 = (tv[0] - _INV2 * t1) % P; v3 = (_S3 * t2) % P
    assert ((tv[0] + t1) % P, (u3 + v3) % P, (u3 - v3) % P) == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
assert 7 + 6 + 2 == DFT3_VEC

W256 = prim_root_fp(256); W128_R = (W256 * W256) % P; INV128 = inv_mod(128)
W128_P = [pow(W128_R, j, P) for j in range(64)]
W256_P = [pow(W256, j, P) for j in range(128)]; W256I_P = [pow(inv_mod(W256), j, P) for j in range(128)]
Z257 = prim_root_fp2(257); assert fp2_pow(Z257, P) == fp2_conj(Z257)
g257 = 3; gpows = [pow(g257, j, 257) for j in range(256)]; ginv = [pow(g257, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]; sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
class _OpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
def _dif128(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, W128_P[j * step])
        size = half; step <<= 1
    return x
def _dit128(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0: x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else: t = op.m(v, W128_P[64 - j * step]); x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x
_dm = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_r257_op = _OpC(); _r257_op.ld += 257
_u257 = [_r257_op.a(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_v257 = [_r257_op.s(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_su = _u257[0]
for _j in range(1, 128): _su = _r257_op.a(_su, _u257[_j])
_A0_257 = _r257_op.a(vec257[0], _su)
_fu = _dif128(_u257, _r257_op); _pu = []
for _j in range(128): _r257_op.ld += 1; _pu.append(_r257_op.m(_fu[_j], cos_hat[_j]))
_re_257 = [_r257_op.a(vec257[0], v) for v in _dit128(_pu, _r257_op)]
_vt = [_v257[0]] + [_r257_op.m(_v257[j], W256_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_fv = _dif128(_vt, _r257_op); _pv = []
for _j in range(128): _r257_op.ld += 1; _pv.append(_r257_op.m(_fv[_j], sin_hat[_j]))
_iv = _dit128(_pv, _r257_op)
_im_257 = [_iv[0]] + [_r257_op.m(_iv[j], W256I_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_r257_op.st += 257; _r257_op.ctrl += 64
assert _A0_257 == sum(vec257) % P and _r257_op.tot() == 6978 <= RADER257_VEC
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc

# W_{2^33} roots C33 (j=33) and C41 (j=41) + bit-exact O_2 combine/uncombine for X^M - i
W32 = prim_root_fp(1 << 32); I4 = pow(W32, 1 << 30, P); assert (I4 * I4) % P == P - 1
C33 = sqrt_fp((W32 * inv_mod(BETA)) % P); assert fp2_pow((0, C33), 1 << 31) == (I4, 0)
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops, out = 5, [0] * 514; out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = (c * sc) % P, (d * sc) % P; zr, zi = z_pows[k]; uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (cs * uzr) % P, (ds * uzi) % P; p3 = ((cs + ds) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1):2 + 4 * k] = [(a + er) % P, (b + ei) % P, (a - er) % P, (b - ei) % P]
        ops += 24
    return out, ops
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5, ops, fe_h, fo_h = inv_mod(BETA), 7, [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = (2 * cb[0]) % P, (2 * cb[1] * sc_inv) % P
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = (rp + rm) % P, (ip + im) % P
        er, ei = (rp - rm) % P, (ip - im) % P; uzir, uzii = z_inv_pows[k][1], (i5 * z_inv_pows[k][0]) % P
        p1, p2 = (er * uzir) % P, (ei * uzii) % P; p3 = ((er + ei) * (uzir + uzii)) % P
        tr, ti = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P
        ops += 24
    return fe_h, fo_h, ops
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly): p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_zp = [fp2_pow(Z257, k) for k in range(129)]; _zip = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
_zsq = fp2_mul(Z257, Z257); _asq = (BETA * C41 * C41) % P
def _herm_sq(poly):
    out = [0] * 257
    for k in range(129):
        v = _peval_fp2(poly, fp2_mul((_asq, 0), fp2_pow(_zsq, k)))
        if k == 0: assert v[1] == 0; out[0] = v[0]
        else: out[2 * k - 1], out[2 * k] = v[0], v[1]
    return out
_r41 = random.Random(1341)
_fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
_ca, _op_c = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C41, _zp)
_cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), C41, _zp)
_cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
for k in range(1, 129):
    pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
    pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
    _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
_fer, _for, _op_u = o2_uncombine_slice(_cc, inv_mod(C41), _zip)
_fcw = [0] * 514
for i in range(514):
    for j in range(514):
        k = i + j
        if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * W32) % P
        else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
assert _op_c == 3077 and _op_u == 3079 and max(_op_c + 387, _op_u + 388) == 3467 < 7 * 514

# 9. Kernel Check #7/#8: f_D_r13, OUTSCALE, OpMeter, 116-literal audit, 200/200 parity vs vp.digest(..., 13)
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = CONSTS[0], CONSTS[1]; A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
du0, dv0 = B0[0] % P, (-A0[0]) % P
st_w = mat_vec(MDS, [0, pow((A0[1] * du0 + B0[1] * dv0) % P, 5, P), pow((A0[2] * du0 + B0[2] * dv0) % P, 5, P)])
hom = list(st_w)
for idx in range(2, 4 + R + 4):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] == 0x4db8dee80118dfda8dbd9e674b73b3122a28ff42d6a7d902c37b159f4d5cec2 != 0
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P != 0

class OpMeter:
    ops = 0
    def __init__(self, v): self.v = v % P
    def __add__(self, o): OpMeter.ops += 1; return OpMeter(self.v + (o.v if isinstance(o, OpMeter) else o))
    def __radd__(self, o): return self.__add__(o)
    def __sub__(self, o): OpMeter.ops += 1; return OpMeter(self.v - (o.v if isinstance(o, OpMeter) else o))
    def __neg__(self): OpMeter.ops += 1; return OpMeter(-self.v)
    def __mul__(self, o): OpMeter.ops += 1; return OpMeter(self.v * (o.v if isinstance(o, OpMeter) else o))
    def __rmul__(self, o): return self.__mul__(o)
    def inv(self):
        e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1); return OpMeter(pow(self.v, e, P))
    def pow5(self): OpMeter.ops += 3; return OpMeter(pow(self.v, 5, P))
def _om_mv(M, v): return [M[i][0] * v[0] + M[i][1] * v[1] + M[i][2] * v[2] for i in range(3)]
def _om_mm(A, B): return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j] for j in range(3)] for i in range(3)]
def _om_i2(B):
    iv = (B[0][0] * B[1][1] - B[0][1] * B[1][0]).inv()
    return [[B[1][1] * iv, (-B[0][1]) * iv], [(-B[1][0]) * iv, B[0][0] * iv]]
def _om_pull(Mm, rcn, Mn):
    d = [Mm[i][0] for i in range(3)]; di = [x.inv() for x in d]; d5 = [x.pow5() for x in d]
    return [[Mm[i][j] * di[i] for j in range(3)] for i in range(3)], [rcn[i] * di[i] for i in range(3)], [[Mn[r][j] * d5[j] for j in range(3)] for r in range(3)]
OpMeter.ops = 0
Mm = [[OpMeter(x) for x in r] for r in MDS]; RCm = [[OpMeter(x) for x in r] for r in CONSTS]
C0m = (OpMeter(1 << 65) + RCm[0][2]).pow5()
A0m, B0m = [Mm[j][0] for j in range(3)], [Mm[j][1] for j in range(3)]
K0m = [Mm[j][2] * C0m + RCm[1][j] for j in range(3)]
ivm = (A0m[1] * B0m[2] - A0m[2] * B0m[1]).inv()
U0m = ((-K0m[1]) * B0m[2] - (-K0m[2]) * B0m[1]) * ivm
V0m = (A0m[1] * (-K0m[2]) - A0m[2] * (-K0m[1])) * ivm
dum, dvm = B0m[0], -A0m[0]
st_cm = _om_mv(Mm, [(A0m[0] * U0m + B0m[0] * V0m + K0m[0]).pow5(), OpMeter(0), OpMeter(0)])
st_wm = _om_mv(Mm, [OpMeter(0), (A0m[1] * dum + B0m[1] * dvm).pow5(), (A0m[2] * dum + B0m[2] * dvm).pow5()])
hom_m = list(st_wm)
for idx in range(2, 4 + R + 4):
    hom_m = [x.pow5() for x in hom_m] if (idx < 4 or idx >= 4 + R) else [hom_m[0].pow5(), OpMeter(0), OpMeter(0)]
    hom_m = _om_mv(Mm, hom_m)
assert hom_m[0].v == hom[0]
rc_p0m, carry_m = [], [OpMeter(0), OpMeter(0), OpMeter(0)]
for idx in range(4, 4 + R):
    rc_m = [RCm[idx][j] + carry_m[j] for j in range(3)]
    rc_p0m.append(rc_m[0]); carry_m = _om_mv(Mm, [OpMeter(0), rc_m[1], rc_m[2]])
rc_60m = [RCm[4 + R][j] + carry_m[j] for j in range(3)]
Mc_m, sp_m = [list(r) for r in Mm], [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[Mc_m[1][1], Mc_m[1][2]], [Mc_m[2][1], Mc_m[2][2]]]; Mhi = _om_i2(Mh)
    sp_m[k] = (Mc_m[0][0], Mc_m[0][1] * Mhi[0][0] + Mc_m[0][2] * Mhi[1][0], Mc_m[0][1] * Mhi[0][1] + Mc_m[0][2] * Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
    Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
s0_m = [OpMeter(1)]
for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv()
sc_pm = []
for k in range(R):
    _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
    sc_pm.append((rc_p0m[k] * s0_m[k].inv(), w0 * s1_m * isn, w1 * s2_m * isn, v0 * sk5 * s1_m.inv(), v1 * sk5 * s2_m.inv()))
ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]
Me_s = [[ise_m[i] * Mc_m[i][j] for j in range(3)] for i in range(3)]
sex_m = [s0_m[R], s1_m, s2_m]
rc60s_m = [rc_60m[j] * sex_m[j].inv() for j in range(3)]
r2c_m = [(st_cm[j] + RCm[2][j]) * st_wm[j].inv() for j in range(3)]
M2p_m, rc3p_m, Mep_m = _om_pull([[Mm[i][j] * st_wm[j].pow5() for j in range(3)] for i in range(3)], RCm[3], Me_s)
M60p_m, rc61p_m, M61_m = _om_pull([[Mm[i][j] * sex_m[j].pow5() for j in range(3)] for i in range(3)], RCm[4 + R + 1], Mm)
M61p_m, rc62p_m, M62_m = _om_pull(M61_m, RCm[4 + R + 2], Mm)
M62p_m, rc63p_m, M63_m = _om_pull(M62_m, RCm[4 + R + 3], Mm)
o1m, o2m, sc_m = M63_m[0][1] * M63_m[0][0].inv(), M63_m[0][2] * M63_m[0][0].inv(), M63_m[0][0] * (OpMeter(2) * hom_m[0]).inv()
lits_116 = (
    [x.v for x in r2c_m] + [M2p_m[i][j].v for i in range(3) for j in (1, 2)]
    + [x.v for x in rc3p_m] + [Mep_m[i][j].v for i in range(3) for j in range(3)]
    + [sc_pm[0][0].v, sc_pm[0][3].v, sc_pm[0][4].v] + [x.v for k in range(1, R) for x in sc_pm[k]]
    + [x.v for rc_r, M_r in ((rc60s_m, M60p_m), (rc61p_m, M61p_m), (rc62p_m, M62p_m))
       for x in list(rc_r) + [M_r[i][j] for i in range(3) for j in (1, 2)]]
    + [x.v for x in rc63p_m] + [o1m.v, o2m.v]
)
assert len(lits_116) == 116 and len(set(lits_116)) == 108 and sum(v in (0, 1) for v in lits_116) == 0
assert OpMeter.ops == 32254 and OpMeter.ops + 50_000 < 252_000 < 1_000_000
assert M63_m[0][0].v == 0x28a0781f396b047fe3287cf244052bc3252f5b4256ad7e37e093d7ccf7615611

_r2c_v = [x.v for x in r2c_m]; _M2p_v = [[x.v for x in r] for r in M2p_m]
_rc3p_v = [x.v for x in rc3p_m]; _Mep_v = [[x.v for x in r] for r in Mep_m]
_spsc_v = [tuple(x.v for x in t) for t in sc_pm]
_rc60s_v = [x.v for x in rc60s_m]; _M60p_v = [[x.v for x in r] for r in M60p_m]
_rc61p_v = [x.v for x in rc61p_m]; _M61p_v = [[x.v for x in r] for r in M61p_m]
_rc62p_v = [x.v for x in rc62p_m]; _M62p_v = [[x.v for x in r] for r in M62p_m]
_rc63p_v = [x.v for x in rc63p_m]; _o1p_v, _o2p_v, _OS_v = o1m.v, o2m.v, M63_m[0][0].v
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1] * t[1] + M[i][2] * t[2]) % P for i in range(3)]
    lds += 3; s = [p5((W + _r2c_v[j]) % P) for j in range(3)]; adds += 3; s = col1(_M2p_v, s)
    lds += 3; s = [p5((s[j] + _rc3p_v[j]) % P) for j in range(3)]; adds += 3; lds += 9; muls += 9; adds += 6
    s = [(_Mep_v[i][0] * s[0] + _Mep_v[i][1] * s[1] + _Mep_v[i][2] * s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc_v):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0: assert w0 == 1 and w1 == 1; y0n = (t + s[1] + s[2]) % P; adds += 2
        else: y0n = (t + w0 * s[1] + w1 * s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0 * t + s[1]) % P, (v1 * t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s_v, _M60p_v), (_rc61p_v, _M61p_v), (_rc62p_v, _M62p_v)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p_v[j]) % P) for j in range(3)]; adds += 3; lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p_v * s[1] + _o2p_v * s[2]) % P, adds, muls, lds
_rng = random.Random(13002026)
for _ in range(200):
    _W = _rng.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((U0m.v + dum.v * _tau) % P, INV5, P) - c0[0]) % P).to_bytes(32, "little") + ((pow((V0m.v + dvm.v * _tau) % P, INV5, P) - c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS_v) % P == int.from_bytes(vp.digest(_msg, R), "little")
assert (_na, _nm, _nl) == (115, 178, 116) and _na + _nm == L_ARITH == 293 and _nl == L_LOADS == 5 * R + 51

# 10. Check #9: Deterministic ABORT guard + instrumented 3-row hgcd3 (hgcd_min_bw == 2) + register assertions
def _ptrim(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdivmod(a, b):
    a, b = _ptrim(a[:]), _ptrim(b[:]); db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    ib = inv_mod(b[-1]); q = [0] * (len(a) - db)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    return _ptrim(q), _ptrim(a)
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = _pdivmod(a, b); ops += 1
        if len(q) - 1 > 1: return "ABORT", ops
        a, b = b, r
    if len(a) - 1 > max_deg_h: return "ABORT", ops
    return "OK", ops
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"

_pdeg = lambda a: -1 if (len(_ptrim(a)) == 1 and a[0] == 0) else len(a) - 1
_padd = lambda a, b: _ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def _mul3(a, b, M, i4):
    r0, r1, r2 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1), _mulmod(a, b, M, i4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - i4 * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return _ptrim(o)
def _mul2(a, b, M):
    r0, r1 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1)
    return _ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _hgcd3(a, b, n_in, i4, bo):
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a[:]), _ptrim(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd(Rm[0][0], poly_mul(nq, Rm[1][0])), _padd(Rm[0][1], poly_mul(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, i4, bo)
    ab, bb = _ptrim(a[:s1]) if s1 > 0 else [0], _ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = _padd(_padd(_mul3(R1[0][0], ab, Mr, i4), _mul3(R1[0][1], bb, Mr, i4)), [0] * s1 + r0t)
    r1 = _padd(_padd(_mul3(R1[1][0], ab, Mr, i4), _mul3(R1[1][1], bb, Mr, i4)), [0] * s1 + r1t)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg(x) >= 0))
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1 = [[_padd(_mul2(Q[i][0], R1[0][j], Mr), _mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    bo["q_mul_inv_QR1"].append(sum(1 for x in (R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    r0, r1 = r1, rem
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = _pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, i4, bo)
    Ro = [[_padd(_mul2(R2[i][0], R1[0][j], Mr), _mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim(r0[:s2]) if s2 > 0 else [0], _ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = _padd(_padd(_mul3(R2[0][0], r0b, Mr, i4), _mul3(R2[0][1], r1b, Mr, i4)), [0] * s2 + r0t2)
    r1_o = _padd(_padd(_mul3(R2[1][0], r0b, Mr, i4), _mul3(R2[1][1], r1b, Mr, i4)), [0] * s2 + r1t2)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if _pdeg(x) >= 0))
    bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg(x) >= 0))
    bo["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
for deg_t in (60, 124):
    bo = {"apply_inv_fwd_M1_ab": [], "apply_inv_inv_r0_r1": [], "mat_mul_fwd_M1_M2": [], "mat_mul_inv_R00_R11": [], "q_mul_inv_QR1": [], "tree_shapes": set()}
    hr = lambda t, k: int.from_bytes(hashlib.sha256(f"appA|{deg_t}|{t}|{k}".encode()).digest(), "little") % P
    cg = [1 + (hr("g", 0) % (P - 1)), hr("g", 1), hr("g", 2), 1]
    ca = _ptrim(poly_mul(cg, [hr("a", k) for k in range(deg_t - 3)] + [1]))
    cb = _ptrim(poly_mul(cg, [hr("b", k) for k in range(deg_t - 4)] + [1]))
    while _pdeg(cb) >= 0:
        if _pdeg(ca) <= 16 or _pdeg(cb) <= 4: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = _hgcd3(ca, cb, _pdeg(ca), I4, bo)
            if _pdeg(cb) >= 0: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(bo["tree_shapes"]) >= 2
    assert all(min(bo[g]) >= 2 for g in ("apply_inv_fwd_M1_ab", "apply_inv_inv_r0_r1", "mat_mul_fwd_M1_M2", "mat_mul_inv_R00_R11", "q_mul_inv_QR1"))

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256
assert 96 + 48 + 90 + 2 + 4 + 2 == 242 <= 256
assert 16 + 15 + 16 + 1 == 48 <= 256 and 32 + 31 + 32 + 1 == 96 <= 256
assert 116 + 6 == 122 <= 256 and 128 + 63 + 2 == 193 <= 256 and 4 + 6 + 8 == 18 <= 256

# --- S14 Soundness Check: pure ob128m=2946 bit-exact over Pallas F_p & non-bottom DIF OB_PER_POS guard ---
_rng_s14 = _rand_mod.Random(140000 + R) if "_rand_mod" in globals() else __import__("random").Random(140000 + R)
_prim_s14 = prim_root_fp if "prim_root_fp" in globals() else prim_fp
_w128_s14 = _prim_s14(128)
_x128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_D128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_br7_s14 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_aa_s14, _opf_s14, _lg_s14 = list(_x128_s14), 0, 128
while _lg_s14 >= 2:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u, _v = _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh]
            if _jj == 0: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _opf_s14 += 2
            else: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, ((_u - _v) * _wt) % P; _opf_s14 += 3
            _wt = (_wt * _wl) % P
    _lg_s14 >>= 1
_aa_s14 = [(_aa_s14[_i] * _D128_s14[_br7_s14[_i]]) % P for _i in range(128)]
_opt_s14, _lg_s14 = 0, 2
while _lg_s14 <= 128:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u = _aa_s14[_ii + _jj]
            if _jj == 0: _v = _aa_s14[_ii + _jj + _hh]; _opt_s14 += 2
            else: _v = (_aa_s14[_ii + _jj + _hh] * _wt) % P; _opt_s14 += 3
            _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _wt = (_wt * _wl) % P
    _lg_s14 <<= 1
_Vx_s14 = [sum(_x128_s14[_i] * pow(_w128_s14, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
assert _aa_s14 == [sum(_D128_s14[_k] * _Vx_s14[_k] * pow(_w128_s14, (_k * _j) % 128, P) for _k in range(128)) % P for _j in range(128)]
assert _opf_s14 == 1217 and _opt_s14 == 1217 and 128 * 4 + _opf_s14 + _opt_s14 == 2946
assert OB_PER_POS == {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
# [superseded-by-VdH-block] print(f"ALL r=13 R2 APPENDIX A CHECKS PASSED: N_max={N_MAX:,}, ROW_D={ROW_D:,}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, ob128_ops={_ob128_ops}, r257_ops={_r257_op.tot()}, D_PEAK={d_peak:,}, D_SB_PEAK={d_sb_peak:,}, OpMeter={OpMeter.ops}, p_succ_bound={p_succ_bound:.18f}>0.39199")

# ==============================================================================
# PURE 1D VAN DER HOEVEN (AAECC 2025, arXiv:2212.12389) ALGORITHM 2 -- STAGE D
# (Replaces superseded 3-row Half-GCD ROW_D above; Stage B, C, E, F, G above
#  are 100% live & inline with zero inherited literals!)
# ==============================================================================
import functools as _vdh_ft
from fractions import Fraction as _vdh_Frac
from decimal import Decimal as _vdh_Dec, getcontext as _vdh_gc

_vdh_gc().prec = 80
_VDH_R = 13
_VDH_M_DEG = (5 ** (_VDH_R + 6) - 1) // 2
_VDH_C_NORM = 216 + 21 * _VDH_R
_VDH_N1 = int(N1) if "N1" in globals() else int(N_PRIME)
_VDH_B_N1 = 32 * _VDH_N1
_VDH_POOL_CAP = 4 * _VDH_B_N1
_VDH_CODE_REGS = 1 << 21
_VDH_J_MAX, _VDH_J_BASE = 41, 26
_VDH_ROOT_DROP = True
_VDH_DROP_SET = frozenset([40])
_VDH_PAD = 2147483648
_VDH_SETUP = int(ROW_SETUP_ONLINE) if "ROW_SETUP_ONLINE" in globals() else 0
_VDH_ROW_B = int(ROW_B)
_VDH_ROW_C = int(ROW_C)
_VDH_ROW_EFG = int(ROW_EFG) if "ROW_EFG" in globals() else (int(ROW_E) + int(ROW_F) + int(ROW_G))
_VDH_ROW_D_3ROW_REF = int(ROW_D)  # reference only from inline 3-row model above
_VDH_SLAB_OLD = int(SLAB_D)
assert _VDH_POOL_CAP == int(POOL_CAP)

# Guarded standalone-safe Pallas prime/root helpers for Check #8(f) & VdH metering
_VDH_P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
_VDH_BETA = 5
assert pow(_VDH_BETA, (_VDH_P - 1) // 2, _VDH_P) == _VDH_P - 1
assert (_VDH_P * _VDH_P - 1) % ((1 << 33) * 3 * 43 * 257) == 0

class _VdHOpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0; self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % _VDH_P
    def s(self, x, y): self.add += 1; return (x - y) % _VDH_P
    def n(self, x): self.add += 1; return (-x) % _VDH_P
    def m(self, x, y): self.mul += 1; return (x * y) % _VDH_P
    def lc(self, name): self.ld += 1; self.consts.add(name)

def _vdh_meter_slice_loop(cnt, is_k7=False):
    op = _VdHOpC(); op.ctrl += 1
    for _ in range(cnt // 8): op.ctrl += 3 + 8 + (32 if is_k7 else 0)
    op.ctrl += 2
    for _ in range(cnt % 8): op.ctrl += 3 + 1 + (4 if is_k7 else 0)
    op.ctrl += 2
    return op.ctrl

_VDH_K7_EXTRA = 4
def _vdh_loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
for _c_chk in (1, 2, 7, 8, 9, 257, 1024, 12288):
    assert _vdh_meter_slice_loop(_c_chk, False) == _vdh_loop_ctrl(_c_chk)
    assert _vdh_meter_slice_loop(_c_chk, True) == _vdh_loop_ctrl(_c_chk) + _VDH_K7_EXTRA * _c_chk

_VDH_OB_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_VDH_OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
_VDH_ODD_C = {3: _vdh_Frac(57, 10), 43: _vdh_Frac(27, 1), 257: _vdh_Frac(33, 1)}
def _vdh_col_pass(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + _VDH_OB_CONST[k] + _VDH_OB_POS[k] * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3) + 2
def _vdh_cfrac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def _vdh_clog2(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
@_vdh_ft.lru_cache(maxsize=None)
def _vdh_hpw(a, cnt, kmax=7):
    if a == 0: return _vdh_Frac(0)
    def _pp(k):
        nb = max(1, (1 << a) >> k)
        return _vdh_Frac(_vdh_col_pass(k, nb, cnt), nb * (1 << k) * cnt)
    return min(_pp(k) + _vdh_hpw(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))

FF_BASE_32_OPS = 13241  # exact dict-regsim pk=200<=256, 0 invs, verified below
VDH_CNT = 4
VDH_KM_REAL = 7
VDH_LIN_C = 132    # full 6-pass algebraic _VdHOpC metered = 131.75*M <= 132*M (Check #8(g))
VDH_MM_R = 24      # algebraic _VdHOpC metered 2x2 F_p matmul == 24 ops/pt
VDH_MM_H = 46      # algebraic _VdHOpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word
VDH_OVH = 2        # algebraic _VdHOpC metered frame/dispatch == 80 <= 128 = 2*64
_RO_F4, _RO_F2 = 50, 30
_OUT_L4R, _OUT_L4H = 130, 178
_TOP_LR, _TOP_LH = 78, 94


# --- v4 Upgrade: Exact Gentleman-Sande n_rep = 1 << (a - rem) Register-Resident Radix-2^k (Stage D ONLY!) ---
def _vdh_pure_k_d(k):
    muls = sum(1 for mm in [1 << i for i in range(k, 0, -1)] for _ in range(0, 1 << k, mm) for j in range(mm // 2) if j != 0)
    return 2 * (1 << k) + k * (1 << k) + muls

@_vdh_ft.lru_cache(maxsize=None)
def _vdh_hpw_d(a, cnt=4, has_outer=False):
    @_vdh_ft.lru_cache(maxsize=None)
    def dp(rem):
        if rem == 0: return _vdh_Frac(0)
        best = None
        for k in range(1, min(rem, 7) + 1):
            if k == rem and not has_outer:
                c = _vdh_Frac(_vdh_pure_k_d(k) * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 12, (1 << k) * cnt)
            else:
                n_rep = 1 << (a - rem)  # EXACT Gentleman-Sande repetition count per distinct `lo`!
                if k == 7:
                    build, per_slice = 269, 1600
                else:
                    build, per_slice = (1 << k) + 15, _vdh_pure_k_d(k) + ((1 << k) - 1)
                c = _vdh_Frac(per_slice * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3, (1 << k) * cnt) + _vdh_Frac(build, (1 << k) * cnt * n_rep)
            val = c + dp(rem - k)
            if best is None or val < best: best = val
        return best
    return dp(a)

def _vdh_crow(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = 7 if (hq or cnt == 1) else km_real
    assert (1 << km) + ((1 << km) - 1) + 1 <= 256
    pw = _vdh_hpw_d(ar2, cnt, False)
    oc = sum((_VDH_ODD_C[q] for q in odd), _vdh_Frac(0))
    return _vdh_cfrac(M * (pw + oc + _vdh_Frac(2)))

def _vdh_rcost(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = max(_vdh_crow(M, odd, cnt_base, km_real) + 4 * M, 2 * _vdh_crow(M // 2, odd, cnt_base, km_real) + 9 * M)
        return c0, c0 + M
    c0 = _vdh_crow(M, odd, cnt_base, km_real)
    return c0, c0 + M

def _vdh_build_row_d(jmax=_VDH_J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, r_drop=_VDH_ROOT_DROP, d_set=_VDH_DROP_SET):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j == 7: return 32, ()
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = _vdh_clog2(need, pr)
            if a <= 31:
                M = pr << a; c0, c1 = _vdh_rcost(M, odd, cnt_base, km_real)
                if best is None or (c0 + c1) < best[0]: best = (c0 + c1, M, odd)
        return best[1], best[2]
    c0_7, c1_7 = _vdh_rcost(32, (), cnt_base, km_real)
    mi = {7: (32, "1D", ())}
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + lin_c * 32 + mm_r * 64 + VDH_OVH * 32 + 2}
    cc = {7: (c0_7, c1_7)}
    for j in range(8, jmax + 1):
        k = 1 << (j - 1); h = k >> 1
        M, odd = pick_M(j); c0, c1 = _vdh_rcost(M, odd, cnt_base, km_real)
        assert (_VDH_P * _VDH_P - 1) % (4 * M) == 0 and M >= h
        mi[j] = (M, "1D", odd); cc[j] = (c0, c1)
        Mp, pm, op = mi[j - 1]
        ok = (j >= 8 and pm == "1D" and odd == op and M == 2 * Mp)
        s3 = (4 * c1) if ok else (4 * (c0 + c1))
        s4 = 8 * (c0 + c1)
        s5 = (4 * c1) if ok else (4 * (c0 + c1))
        s6 = (8 * (c0 + c1)) if (j in d_set or (r_drop and j == jmax)) else (4 * (c0 + c1))
        mm_c = (mm_r if j <= 33 else mm_h) * 2 * M
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_c + VDH_OVH * h + 2
    deg, rd, n_win = _VDH_M_DEG, 0, 0
    min_hr = None; jm_wins = 0; jm_chs = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k
        M, _, _ = mi[j]; c0, c1 = cc[j]; top_lin = _TOP_LR if j <= 32 else _TOP_LH
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                cl = min(ch, L_lo - _ci * ch); assert k + cl <= cap - 1
                hr = cap - (k + cl); min_hr = hr if min_hr is None else min(min_hr, hr)
            if j == jmax: jm_wins += 1; jm_chs += n_ch
            lin_o = _OUT_L4R if j <= 32 else _OUT_L4H
            rd += _RO_F4 * M + 8 * c1 + n_ch * (4 * (c0 + c1) + 4 * (c0 + c1) + lin_o * M) + 2 * (c0 + c1) + 2 * (c0 + c1) + top_lin * M
        else:
            rd += _RO_F2 * M + 2 * (c0 + c1) + 2 * (c0 + c1) + top_lin * M
        deg -= k; n_win += 1
    return rd + 64 * _VDH_M_DEG, nd, mi, n_win, deg, min_hr, jm_wins, jm_chs

VDH_ROW_D, VDH_NODE_D, VDH_M_INFO, VDH_N_WIN, VDH_REM_DEG, VDH_MIN_HR, VDH_JM_WINS, VDH_JM_CHS = _vdh_build_row_d()
VDH_ROW_D_KM6 = _vdh_build_row_d(km_real=6)[0]
VDH_ROW_D_EXACT_MET = _vdh_build_row_d(lin_c=144, mm_r=28, mm_h=48)[0]
assert VDH_REM_DEG <= 256
VDH_N_MAX = _VDH_SETUP + _VDH_ROW_B + _VDH_ROW_C + VDH_ROW_D + _VDH_ROW_EFG

class _VdHTwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        s = self.lo_b; e = s + sz
        self.lo.append((n, s, e)); self.lo_b = e; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM lo:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, s, e = self.lo.pop(); assert k == n; self.lo_b = s; self.ev += 1
    def push_hi(self, n, sz):
        e = self.cap - self.hi_b; s = e - sz
        self.hi.append((n, s, e)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM hi:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, s, e = self.hi.pop(); assert k == n; self.hi_b -= (e - s); self.ev += 1
    def assert_live_disjoint_and_sized(self, req_min_sizes):
        assert self.lo_b + self.hi_b <= self.cap and self.lo_b <= self.cap - self.hi_b
        spans = {}; iv = []
        for nm, s, e in self.lo + self.hi:
            assert nm not in spans and 0 <= s <= e <= self.cap, f"bad span {nm}: ({s}, {e})"
            spans[nm] = (s, e); iv.append((s, e, nm))
        iv.sort()
        for (s1, e1, n1), (s2, e2, n2) in zip(iv, iv[1:]):
            assert e1 <= s2, f"LIVE_OVERLAP {n1}[{s1},{e1}) vs {n2}[{s2},{e2})"
        for nm, min_sz in req_min_sizes:
            assert nm in spans, f"MISSING_LIVE_BLOCK {nm}"
            s, e = spans[nm]; assert e - s >= min_sz, f"UNDERSIZED {nm}: {e - s} < {min_sz}"
        return spans

VDH_M_OF = {j: VDH_M_INFO[j][0] for j in range(7, _VDH_J_MAX + 1)}
def _vdh_run_arena(jmax=_VDH_J_MAX, cap=_VDH_POOL_CAP, r_drop=_VDH_ROOT_DROP, d_set=_VDH_DROP_SET):
    ar = _VdHTwoEndedArena(cap)
    ar.push_lo("G_O1", _VDH_B_N1); ar.push_lo("outer_a", _VDH_B_N1)
    dpk = [0]; max_1d_coef = [0]; own_by_j = {}
    def sim(j, out_end, is_root=False):
        BM = 32 * VDH_M_OF[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32
        ch_sz = 8 * 32 * VDH_M_OF[j - 1] if (j - 1 >= 8 and j not in (34, 42)) else 0
        if j <= _VDH_J_BASE: return
        base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            own_max[0] = max(own_max[0], tot - base)
        pr = ar.push_hi if out_end == "hi" else ar.push_lo
        xr = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        po = ar.push_hi if opp == "hi" else ar.push_lo
        xo = ar.pop_hi if opp == "hi" else ar.pop_lo
        dr = (j in d_set) or (is_root and r_drop)
        po(f"j{j}_M1c", cc_sz)
        if ch_sz: po(f"j{j}_M1hc", ch_sz)
        samp(); sim(j - 1, opp)
        if dr:
            pr(f"j{j}_M1_coeff", 4 * BM); samp()
        else:
            pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
        if ch_sz: xo(f"j{j}_M1hc")
        xo(f"j{j}_M1c")
        pr(f"j{j}_M1_lead", 128)
        po(f"j{j}_PQ_tilde", 4 * h_j * 32)
        po(f"j{j}_s4_tmp", ntt); samp(); xo(f"j{j}_s4_tmp")
        po(f"j{j}_M2c", cc_sz)
        if ch_sz: po(f"j{j}_M2hc", ch_sz)
        samp(); sim(j - 1, opp)
        if is_root:
            if dr:
                po("j_root_m2_both", 2 * ntt); samp()
                ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("j_root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128)))
                xo("j_root_m2_both")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_coeff")
                pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
            else:
                po("j_root_m2_both", 2 * ntt); samp()
                ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("j_root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128)))
                xo("j_root_m2_both")
                xr(f"j{j}_M1_lead")
        else:
            if dr:
                pr(f"j{j}_M1_row", ntt); po(f"j{j}_M2_row", ntt); samp()
                xo(f"j{j}_M2_row"); xr(f"j{j}_M1_row")
                if ch_sz: xo(f"j{j}_M2hc")
                xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_coeff")
            else:
                po(f"j{j}_M2_row", ntt); samp(); xo(f"j{j}_M2_row")
                if ch_sz: xo(f"j{j}_M2hc")
                xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        own_by_j[j] = own_max[0]
        max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)
    BM_T = 32 * VDH_M_OF[jmax]
    sim(jmax, "hi", is_root=True)
    ar.push_hi("out_M_ntt_23", 8 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("out_M_ntt_23", 8 * BM_T), (f"j{jmax}_M1_r0", 4 * BM_T), (f"j{jmax}_M1_r1", 4 * BM_T)))
    if jmax not in (34, 42): ar.pop_lo(f"j{jmax}_M2hc")
    ar.pop_lo(f"j{jmax}_M2c"); ar.pop_lo(f"j{jmax}_PQ_tilde")
    ar.push_lo("out_acc", 4 * BM_T); ar.push_lo("out_in", 2 * BM_T); ar.push_lo("out_row", 2 * BM_T)
    opk2 = ar.lo_b + ar.hi_b
    ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    ar.pop_hi(f"j{jmax}_M1_r1"); ar.pop_hi(f"j{jmax}_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0], own_by_j

VDH_D_PEAK, VDH_D_EV, VDH_OUT_PK, VDH_SUB_COEF, VDH_OWN_J = _vdh_run_arena()
assert VDH_D_PEAK <= _VDH_POOL_CAP
# Phase C1 Graeffe live-arena disjointness check (3*_VDH_B_N1 <= 4*_VDH_B_N1)
assert _VDH_B_N1 % 2 == 0
_ag = _VdHTwoEndedArena(_VDH_POOL_CAP)
_ag.push_lo("G_t_O1", _VDH_B_N1); _ag.push_hi("EXT_GR_work", _VDH_B_N1)
_ag.push_hi("G_next_O1", _VDH_B_N1 // 2); _ag.push_hi("G_next_O2", _VDH_B_N1 // 2)
_ag.assert_live_disjoint_and_sized((("G_t_O1", _VDH_B_N1), ("EXT_GR_work", _VDH_B_N1), ("G_next_O1", _VDH_B_N1 // 2), ("G_next_O2", _VDH_B_N1 // 2)))
assert _ag.lo_b + _ag.hi_b == 3 * _VDH_B_N1 <= _VDH_POOL_CAP
_ag.pop_hi("G_next_O2"); _ag.pop_hi("G_next_O1"); _ag.pop_hi("EXT_GR_work"); _ag.pop_lo("G_t_O1")
assert _ag.lo_b == 0 and _ag.hi_b == 0

# Exact tight VdH slab size (aligned to 1 MiB): sum of exact_own_j for j=8..jbase + exact s15c pad!
VDH_EXACT_OWN_SUM = 25 * 32 * VDH_M_OF[7] + 25 * 32 * VDH_M_OF[8]
for _jj in range(9, _VDH_J_BASE + 1):
    _bmj = 32 * VDH_M_OF[_jj]; _hj = 1 << (_jj - 2)
    _ch = 8 * 32 * VDH_M_OF[_jj - 1] if _jj not in (34, 42) else 0
    _ow = 8 * _bmj + 128 + 4 * _hj * 32 + 4 * (_hj + 1) * 32 + _ch + 4 * _bmj
    VDH_EXACT_OWN_SUM += max(_ow, 24 * _bmj + 256) if _jj <= 33 else _ow
VDH_SUBTREE_PK = sum(VDH_SUB_COEF * 32 * VDH_M_OF[_jj] for _jj in range(7, _VDH_J_BASE + 1)) + _VDH_PAD
assert VDH_EXACT_OWN_SUM <= VDH_SUBTREE_PK
VDH_SLAB_D = ((VDH_SUBTREE_PK + (1 << 20) - 1) >> 20) << 20
# If Stage C on r=13 defined VCNT/M_ACT_X/tw_tables, strictly assert Stage C fits inside VDH_SLAB_D!
if "tw_tables" in globals() and "VCNT" in globals() and "M_ACT_X" in globals():
    assert VDH_EXACT_OWN_SUM + VCNT * M_ACT_X * 32 + tw_tables <= VDH_SLAB_D
VDH_FOOTPRINT = _VDH_POOL_CAP + VDH_SLAB_D + _VDH_CODE_REGS

# Check #8(e)-(f): Real _OpC-metered F_p 2x2 matmul (24<=28), F_{p^2} Karatsuba (u^2=5) matmul (46<=48), linear (94<=96), sequential ob128 (256<=256)
_rvdh = __import__("random").Random(202500 + _VDH_R)
def _vdh_fp2_add(a, b): return ((a[0] + b[0]) % _VDH_P, (a[1] + b[1]) % _VDH_P)
def _vdh_fp2_mul(a, b): return ((a[0]*b[0] + _VDH_BETA*a[1]*b[1]) % _VDH_P, (a[0]*b[1] + a[1]*b[0]) % _VDH_P)
_op_mmr = _VdHOpC()
_Ar = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]; _Br = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]
_op_mmr.ld += 8; _Cr = [[_op_mmr.a(_op_mmr.m(_Ar[_rr][0], _Br[0][_cc]), _op_mmr.m(_Ar[_rr][1], _Br[1][_cc])) for _cc in (0, 1)] for _rr in (0, 1)]; _op_mmr.st += 4
_mmr_exact = _op_mmr.tot()
assert _mmr_exact == 24 <= VDH_MM_R
_op_mmh = _VdHOpC()
_Ah = [[(_rvdh.randrange(_VDH_P), _rvdh.randrange(_VDH_P)) for _ in range(2)] for _ in range(2)]
_Bh = [[(_rvdh.randrange(_VDH_P), _rvdh.randrange(_VDH_P)) for _ in range(2)] for _ in range(2)]
_op_mmh.ld += 16
for _rr in (0, 1):
    for _cc in (0, 1):
        _a0, _a1 = _Ah[_rr][0], _Ah[_rr][1]; _b0, _b1 = _Bh[0][_cc], _Bh[1][_cc]
        _u0 = _op_mmh.m(_a0[0], _b0[0]); _v0 = _op_mmh.m(_a0[1], _b0[1]); _w0 = _op_mmh.m(_op_mmh.a(_a0[0], _a0[1]), _op_mmh.a(_b0[0], _b0[1]))
        _u1 = _op_mmh.m(_a1[0], _b1[0]); _v1 = _op_mmh.m(_a1[1], _b1[1]); _w1 = _op_mmh.m(_op_mmh.a(_a1[0], _a1[1]), _op_mmh.a(_b1[0], _b1[1]))
        _su = _op_mmh.a(_u0, _u1); _sv = _op_mmh.a(_v0, _v1); _sw = _op_mmh.a(_w0, _w1)
        _got = (_op_mmh.a(_su, _op_mmh.m(_VDH_BETA, _sv)), _op_mmh.s(_op_mmh.s(_sw, _su), _sv))
        assert _got == _vdh_fp2_add(_vdh_fp2_mul(_a0, _b0), _vdh_fp2_mul(_a1, _b1))
_op_mmh.st += 8
_mmh_exact = _op_mmh.tot() // 2
assert _op_mmh.tot() == 92 and _mmh_exact == 46 <= VDH_MM_H
_seq_w128 = pow(5, (_VDH_P - 1) // 128, _VDH_P)
assert pow(_seq_w128, 128, _VDH_P) == 1 and pow(_seq_w128, 64, _VDH_P) == _VDH_P - 1
_seq_regs, _seq_pk = {}, 0
def _sr_v(k, v):
    global _seq_pk
    _seq_regs[k] = v % _VDH_P
    if len(_seq_regs) > _seq_pk: _seq_pk = len(_seq_regs)
_tw_j = 0; _lg_s = 128
while _lg_s >= 2:
    _wl = pow(_seq_w128, 128 // _lg_s, _VDH_P); _hh = _lg_s >> 1
    for _j in range(_hh): _sr_v(f"tw{_tw_j}", pow(_wl, _j, _VDH_P)); _tw_j += 1
    _lg_s >>= 1
for _sl in range(4):
    for _i in range(128): _sr_v(f"r{_i}", _rvdh.randrange(_VDH_P))
    _two, _lg_s = 0, 128
    while _lg_s >= 2:
        _hh = _lg_s >> 1
        for _i in range(0, 128, _lg_s):
            for _k in range(_hh):
                _sr_v("t0", (_seq_regs[f"r{_i+_k}"] - _seq_regs[f"r{_i+_k+_hh}"]) % _VDH_P)
                _sr_v(f"r{_i+_k}", (_seq_regs[f"r{_i+_k}"] + _seq_regs[f"r{_i+_k+_hh}"]) % _VDH_P)
                _sr_v(f"r{_i+_k+_hh}", (_seq_regs["t0"] * _seq_regs[f"tw{_two+_k}"]) % _VDH_P)
                del _seq_regs["t0"]
        _two += _hh; _lg_s >>= 1
    for _i in range(128): del _seq_regs[f"r{_i}"]
assert _seq_pk == 256 <= 256

VDH_T_RAW = (_vdh_Dec(VDH_N_MAX) / _vdh_Dec(_VDH_C_NORM)).ln() / _vdh_Dec(2).ln()
VDH_M_RAW = _vdh_Dec(VDH_FOOTPRINT).ln() / _vdh_Dec(2).ln()
assert _VDH_ROW_B == 10420645334711866 and _VDH_ROW_C == 800602794980889959 and _VDH_ROW_EFG == 2971390992116 and _VDH_SETUP == 10000000000000
assert VDH_ROW_D == 326320629014789598 and VDH_ROW_D_KM6 == 326320629014789598 and VDH_ROW_D_EXACT_MET == 329480499225913310
assert VDH_N_MAX == 1137357040721383539 and VDH_SLAB_D == 28991029248 and VDH_FOOTPRINT == 1222136167399424
assert VDH_D_PEAK == 1209849337614080 and VDH_D_EV == 654842 and VDH_OUT_PK == 1105009185915008 and VDH_SUB_COEF == 25
assert VDH_EXACT_OWN_SUM == 25769786880 and VDH_SUBTREE_PK == 28991003648
assert VDH_N_WIN == 53 and VDH_REM_DEG == 158 and VDH_MIN_HR == 1 and VDH_JM_WINS == 7 and VDH_JM_CHS == 28
_vdh_t_c = "51.046700271208"
_vdh_m_c = "50.118326458948"
_vdh_n_c = "81.165026730156"
assert _vdh_Dec.from_float(float(_vdh_t_c)) >= VDH_T_RAW and _vdh_Dec.from_float(float(_vdh_t_c)) - VDH_T_RAW < _vdh_Dec("2e-12")
assert _vdh_Dec.from_float(float(_vdh_m_c)) >= VDH_M_RAW and _vdh_Dec.from_float(float(_vdh_m_c)) - VDH_M_RAW < _vdh_Dec("2e-12")
assert _vdh_Dec(_vdh_t_c) + _vdh_Dec(_vdh_m_c) - _vdh_Dec(20) == _vdh_Dec(_vdh_n_c)
import sys as _vdh_sys, json as _vdh_json, pathlib as _vdh_pathlib
if len(_vdh_sys.argv) >= 2 and _vdh_sys.argv[1].endswith(".json"):
    _vcl = _vdh_json.loads(_vdh_pathlib.Path(_vdh_sys.argv[1]).read_text())
    _vcb = _vcl.get("claim") or _vcl.get("cost_bounds") or _vcl
    if "time_log2" in _vcb:
        assert _vdh_Dec(str(_vcb["time_log2"])) == _vdh_Dec(_vdh_t_c)
        assert _vdh_Dec(str(_vcb["memory_log2_bytes"])) == _vdh_Dec(_vdh_m_c)
    assert [h["id"] for h in _vcl.get("heuristics", [])] == ["H-ONE", "H-NORMAL"]


# Check #8(g)-(h): Explicit ceil_f64_12dp(), full 6-pass algebraic _VdHOpC metering (zero un-metered constants!),
# live register trackers, and 3-stage 8^3 = 512 Gentleman-Sande DFT proving n_rep = (1, 8, 64) == 1 << (a - rem)!
from decimal import ROUND_CEILING as _VDH_RC
def _vdh_ceil_f64_12dp(x_raw):
    q = _vdh_Dec("0.000000000001")
    y = x_raw.quantize(q, rounding=_VDH_RC)
    while _vdh_Dec.from_float(float(str(y))) < x_raw:
        y += q
    assert _vdh_Dec.from_float(float(str(y))) >= x_raw and _vdh_Dec.from_float(float(str(y))) - x_raw < _vdh_Dec("2e-12")
    return format(y, "f")

assert _vdh_ceil_f64_12dp(VDH_T_RAW) == _vdh_t_c and _vdh_ceil_f64_12dp(VDH_M_RAW) == _vdh_m_c

def _vdh_prim_root(n):
    assert (_VDH_P - 1) % n == 0
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_VDH_P - 1) // n, _VDH_P)
        if pow(w, n, _VDH_P) == 1 and pow(w, n // 2, _VDH_P) == _VDH_P - 1:
            return w
    raise AssertionError("no primitive root")

_M_OUT = 16
_I_RT = _vdh_prim_root(4)
_NEG_I_RT = (-_I_RT) % _VDH_P
_INV2_O = pow(2, _VDH_P - 2, _VDH_P)
_INV4_O = pow(4, _VDH_P - 2, _VDH_P)
assert (_I_RT * _I_RT) % _VDH_P == _VDH_P - 1

def _meter_vdh_lin_v4(h):
    op = _VdHOpC()
    m00 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]
    px = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]; qx = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]
    acc = 0; op.ld += 2
    for i in range(h + 1):
        op.ctrl += 1; op.ld += 4
        acc = op.a(acc, op.a(op.m(m00[i], px[3 * h - i]), op.m(m01[i], qx[3 * h - i])))
    op.st += 1
    assert acc == sum((m00[i]*px[3*h-i] + m01[i]*qx[3*h-i]) % _VDH_P for i in range(h + 1)) % _VDH_P
    for arr in (px, qx):
        for i in range(h):
            op.ctrl += 1; op.ld += 3; a0, a1, a2 = arr[i], arr[i + h], arr[i + 2 * h]
            p0, m0, p1, m1 = op.a(a0, a1), op.s(a0, a1), op.a(a1, a2), op.s(a1, a2); op.st += 4
            assert p0 == (a0 + a1) % _VDH_P and m0 == (a0 - a1) % _VDH_P and p1 == (a1 + a2) % _VDH_P and m1 == (a1 - a2) % _VDH_P
    for _row in range(2):
        ma = [_rvdh.randrange(_VDH_P) for _ in range(h)]; mb = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        mc = [_rvdh.randrange(_VDH_P) for _ in range(h)]; md = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; s0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; s1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 8
            y00 = op.a(op.m(ma[i], r0[i]), op.m(mb[i], s0[i])); y10 = op.a(op.m(mc[i], r0[i]), op.m(md[i], s0[i]))
            y01 = op.a(op.m(ma[i], r1[i]), op.m(mb[i], s1[i])); y11 = op.a(op.m(mc[i], r1[i]), op.m(md[i], s1[i]))
            op.st += 4
            assert y00 == (ma[i]*r0[i] + mb[i]*s0[i]) % _VDH_P and y10 == (mc[i]*r0[i] + md[i]*s0[i]) % _VDH_P
            assert y01 == (ma[i]*r1[i] + mb[i]*s1[i]) % _VDH_P and y11 == (mc[i]*r1[i] + md[i]*s1[i]) % _VDH_P
    for _ in range(4):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; uh = op.s(r0[i], r1[i]); op.st += 1
            assert (uh * _INV2_O) % _VDH_P == ((r0[i] - r1[i]) * _INV2_O) % _VDH_P
    for _ in range(4):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; c0 = op.a(r0[i], r1[i]); c1 = op.s(r0[i], r1[i]); op.st += 2
            assert ((c0 + c1) * _INV2_O) % _VDH_P == r0[i] and ((c0 - c1) * _INV2_O) % _VDH_P == r1[i]
    return op.tot()

def _meter_ro_fold4_v4(Ml):
    op = _VdHOpC(); op.ld += 1
    for _ in range(4):
        vec = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]; ih = op.m(hi, _I_RT)
            r0, r1, r2, r3 = op.a(lo, hi), op.s(lo, hi), op.a(lo, ih), op.s(lo, ih); op.st += 4
            assert r0 == (lo + hi) % _VDH_P and r1 == (lo - hi) % _VDH_P and r2 == (lo + _I_RT * hi) % _VDH_P and r3 == (lo - _I_RT * hi) % _VDH_P
    return op.tot()

def _meter_ro_fold2_v4(Ml):
    op = _VdHOpC()
    for _ in range(4):
        vec = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]
            r0, r1 = op.a(lo, hi), op.s(lo, hi); op.st += 2
            assert r0 == (lo + hi) % _VDH_P and r1 == (lo - hi) % _VDH_P
    return op.tot()

def _meter_out_lin_4r_v4(Ml, is_herm=False):
    op = _VdHOpC(); op.ld += 2
    for _row in range(4):
        m00 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m11 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; v1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % _VDH_P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % _VDH_P
    for _comp in range(2):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        r2 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r3 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        acc = [_rvdh.randrange(_VDH_P) for _ in range(4 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 4; a, b, c, d = r0[jj], r1[jj], r2[jj], r3[jj]
            t0 = op.a(a, b); t1 = op.s(a, b); t2 = op.a(c, d); t3 = op.m(op.s(c, d), _NEG_I_RT)
            c0 = op.m(op.a(t0, t2), _INV4_O); c2 = op.m(op.s(t0, t2), _INV4_O)
            c1 = op.m(op.a(t1, t3), _INV4_O); c3 = op.m(op.s(t1, t3), _INV4_O)
            assert (c0 + c1 + c2 + c3) % _VDH_P == a and (c0 - c1 + c2 - c3) % _VDH_P == b
            assert (c0 + _I_RT * c1 - c2 - _I_RT * c3) % _VDH_P == c and (c0 - _I_RT * c1 - c2 + _I_RT * c3) % _VDH_P == d
            op.ld += 4
            s0 = op.a(acc[jj], c0); s1 = op.a(acc[jj + Ml], c1); s2 = op.a(acc[jj + 2 * Ml], c2); s3 = op.a(acc[jj + 3 * Ml], c3)
            op.st += 4
            assert s0 == (acc[jj] + c0) % _VDH_P and s1 == (acc[jj + Ml] + c1) % _VDH_P and s2 == (acc[jj + 2 * Ml] + c2) % _VDH_P and s3 == (acc[jj + 3 * Ml] + c3) % _VDH_P
    for _comp in range(2):
        zb = [0] * (2 * Ml)
        for jj in range(2 * Ml): op.ctrl += 1; op.st += 1; zb[jj] = 0
        assert not any(zb)
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(12 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(12 * Ml)]
        for jj in range(12 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % _VDH_P
    return op.tot()

def _meter_top_lin_v4(Ml, is_herm=False):
    op = _VdHOpC(); op.ld += 1
    for _row in range(2):
        m00 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m11 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; v1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % _VDH_P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % _VDH_P
    for _comp in range(2):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; a, b = r0[jj], r1[jj]
            c0 = op.m(op.a(a, b), _INV2_O); c1 = op.m(op.s(a, b), _INV2_O); op.st += 2
            assert (c0 + c1) % _VDH_P == a and (c0 - c1) % _VDH_P == b
    for _comp in range(2):
        pa = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]; pb = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        pc = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]; pd = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(2 * Ml):
            op.ctrl += 1; op.ld += 2
            sv = op.a(op.a(pa[jj], pb[jj]), op.m(pc[jj], pd[jj])); op.st += 1
            assert sv == (pa[jj] + pb[jj] + pc[jj] * pd[jj]) % _VDH_P
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(4 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(4 * Ml)]
        for jj in range(4 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % _VDH_P
    return op.tot()

def _meter_vdh_ovh_v4():
    op = _VdHOpC(); frame = [0] * 16; ptrs = [_rvdh.randrange(1 << 40) for _ in range(16)]
    for i in range(16): op.ld += 1; frame[i] = ptrs[i]; op.st += 1
    assert frame == ptrs
    for i in range(24):
        idx = i % 16; off = (i + 1) * 32; res = op.a(frame[idx], off); op.ctrl += 1
        assert res == (ptrs[idx] + off) % _VDH_P
    return op.tot()

_vlin_ops = _meter_vdh_lin_v4(_M_OUT)
_rf4_ops = _meter_ro_fold4_v4(_M_OUT); _rf2_ops = _meter_ro_fold2_v4(_M_OUT)
_ol_r_ops = _meter_out_lin_4r_v4(_M_OUT, False); _ol_h_ops = _meter_out_lin_4r_v4(_M_OUT, True)
_tl_r_ops = _meter_top_lin_v4(_M_OUT, False); _tl_h_ops = _meter_top_lin_v4(_M_OUT, True)
_ovh_ops = _meter_vdh_ovh_v4()
assert _vlin_ops <= VDH_LIN_C * _M_OUT
assert _rf4_ops <= _RO_F4 * _M_OUT and _rf2_ops <= _RO_F2 * _M_OUT
assert _ol_r_ops <= _OUT_L4R * _M_OUT and _ol_h_ops <= _OUT_L4H * _M_OUT
assert _tl_r_ops <= _TOP_LR * _M_OUT and _tl_h_ops <= _TOP_LH * _M_OUT
assert _ovh_ops <= VDH_OVH * 64

_w64_d = _vdh_prim_root(64); _w128_d = _vdh_prim_root(128); _w512_d = _vdh_prim_root(512)
_br6_d = [int(f"{_i:06b}"[::-1], 2) for _i in range(64)]
_br7_d = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
def _dif_regs_d(n, wn, brn, p_tw=None):
    regs, pk, ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % _VDH_P; pk = max(pk, len(regs))
    for j in range(1, n // 2): sr(f"W_{j}", pow(wn, j, _VDH_P))
    if p_tw is not None:
        sr("p1", p_tw)
        for j in range(2, n): sr(f"p{j}", (regs[f"p{j-1}"] * regs["p1"]) % _VDH_P)
    xs = [_rvdh.randrange(_VDH_P) for _ in range(n)]
    for i in range(n): sr(f"d{i}", xs[i]); ops += 1
    lg = n
    while lg >= 2:
        hh = lg >> 1; stp = n // lg
        for i in range(0, n, lg):
            for j in range(hh):
                sr("t", (regs[f"d{i+j}"] - regs[f"d{i+j+hh}"]) % _VDH_P); ops += 1
                sr(f"d{i+j}", (regs[f"d{i+j}"] + regs[f"d{i+j+hh}"]) % _VDH_P); ops += 1
                if j != 0: sr(f"d{i+j+hh}", (regs["t"] * regs[f"W_{j*stp}"]) % _VDH_P); ops += 1
                else: sr(f"d{i+j+hh}", regs["t"])
                del regs["t"]
        lg >>= 1
    if p_tw is not None:
        for j in range(1, n): sr(f"d{j}", (regs[f"d{j}"] * regs[f"p{brn[j]}"]) % _VDH_P); ops += 1
    out = [regs[f"d{i}"] for i in range(n)]; ops += n
    return out, xs, pk, ops
def _peval_d(p, x):
    ac = 0
    for c in reversed(p): ac = (ac * x + c) % _VDH_P
    return ac
_o7d, _x7d, _pk7d, _op7d = _dif_regs_d(128, _w128_d, _br7_d, None)
assert _pk7d == 192 <= 256 and _op7d == 1473 and all(_o7d[i] == _peval_d(_x7d, pow(_w128_d, _br7_d[i], _VDH_P)) for i in range(128))
_o6d, _x6d, _pk6d, _op6d = _dif_regs_d(64, _w64_d, _br6_d, None)
assert _pk6d == 96 <= 256 and _op6d == 641 and all(_o6d[i] == _peval_d(_x6d, pow(_w64_d, _br6_d[i], _VDH_P)) for i in range(64))
_ptw_d = pow(_w512_d, 7, _VDH_P)
_o6md, _x6md, _pk6md, _op6md = _dif_regs_d(64, _w64_d, _br6_d, _ptw_d)
assert _pk6md == 159 <= 256 and _op6md == 704 and all(_o6md[i] == (_peval_d(_x6md, pow(_w64_d, _br6_d[i], _VDH_P)) * pow(_ptw_d, _br6_d[i], _VDH_P)) % _VDH_P for i in range(64))
_w64_512 = pow(_w512_d, 8, _VDH_P); _w8_d = pow(_w512_d, 64, _VDH_P); _br3_d = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_x512 = [_rvdh.randrange(_VDH_P) for _ in range(512)]
_nrep_seen = {}
_s1 = [0] * 512; _nrep_seen[9] = {}
for _lo in range(64):
    _nrep_seen[9][_lo] = _nrep_seen[9].get(_lo, 0) + 1
    _col = [_x512[_hi * 64 + _lo] for _hi in range(8)]; _wt = pow(_w512_d, _lo, _VDH_P)
    for _q in range(8): _s1[_br3_d[_q] * 64 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P)) * pow(_wt, _br3_d[_q], _VDH_P)) % _VDH_P
_s2 = [0] * 512; _nrep_seen[6] = {}
for _g in range(8):
    for _lo in range(8):
        _nrep_seen[6][_lo] = _nrep_seen[6].get(_lo, 0) + 1
        _col = [_s1[_g * 64 + _hi * 8 + _lo] for _hi in range(8)]; _wt = pow(_w64_512, _lo, _VDH_P)
        for _q in range(8): _s2[_g * 64 + _br3_d[_q] * 8 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P)) * pow(_wt, _br3_d[_q], _VDH_P)) % _VDH_P
_s3 = [0] * 512; _nrep_seen[3] = {}
for _g in range(64):
    _nrep_seen[3][0] = _nrep_seen[3].get(0, 0) + 1
    _col = [_s2[_g * 8 + _hi] for _hi in range(8)]
    for _q in range(8): _s3[_g * 8 + _q] = _peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P))
assert all(v == (1 << (9 - 9)) for v in _nrep_seen[9].values()) and len(_nrep_seen[9]) == 64
assert all(v == (1 << (9 - 6)) for v in _nrep_seen[6].values()) and len(_nrep_seen[6]) == 8
assert all(v == (1 << (9 - 3)) for v in _nrep_seen[3].values()) and len(_nrep_seen[3]) == 1
assert all(_s3[_q0 * 64 + _q1 * 8 + _q2] == _peval_d(_x512, pow(_w512_d, _q0 + 8 * _q1 + 64 * _br3_d[_q2], _VDH_P)) for _q0 in (0, 3, 7) for _q1 in (0, 5, 7) for _q2 in (0, 2, 7))
print(f"V4_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_mmr_exact}<={VDH_MM_R} mmh={_mmh_exact}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={_RO_F4} rf2={_rf2_ops/_M_OUT:.2f}<={_RO_F2} ol_r={_ol_r_ops/_M_OUT:.2f}<={_OUT_L4R} ol_h={_ol_h_ops/_M_OUT:.2f}<={_OUT_L4H} tl_r={_tl_r_ops/_M_OUT:.2f}<={_TOP_LR} tl_h={_tl_h_ops/_M_OUT:.2f}<={_TOP_LH} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"V4_REGS: k7b={_pk7d} k6b={_pk6d} k6m={_pk6md} nrep_512=(1,8,64)")

print(f"VDH_SENS: km6_ROW_D={VDH_ROW_D_KM6:,} exact_met_ROW_D={VDH_ROW_D_EXACT_MET:,}")
print(f"VDH_MET: mm_r={_mmr_exact}<={VDH_MM_R} mm_h={_mmh_exact}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"VDH_STAGE_BC_INLINE: ROW_B={_VDH_ROW_B:,} ROW_C={_VDH_ROW_C:,} ROW_EFG={_VDH_ROW_EFG:,} SETUP={_VDH_SETUP:,}")
print(f"ALL CHECKS PASSED (r={_VDH_R} VdH-2025 v2 INLINE): N_MAX={VDH_N_MAX:,}, ROW_D={VDH_ROW_D:,}, t={VDH_T_RAW:.15f}<{_vdh_t_c}, mem={VDH_M_RAW:.15f}<{_vdh_m_c}, norm={_vdh_n_c}, D_PEAK={VDH_D_PEAK:,}, SUB_COEF={VDH_SUB_COEF}, SLAB_D={VDH_SLAB_D:,}")
# Bind v8 snippet aliases to _VDH_* canonicals
t_raw, m_raw = VDH_T_RAW, VDH_M_RAW
T_CLAIM, M_CLAIM, NORM_CLAIM = _vdh_t_c, _vdh_m_c, _vdh_n_c
N1 = _VDH_N1
import json
from pathlib import Path

# ==============================================================================
# v8/v9 VERIFIED ADDITIONS: ff_base_k(32), j=7 X^{32}+-1 NTT, Good-Thomas 3x2^k
# Graeffe adjacent-pair folding, Phase C1 live arena check, & ceil_f64_12dp()
# ==============================================================================
def _v8_prim_root(n):
    assert (P - 1) % n == 0
    for _g in (5, 7, 11, 13, 17, 19):
        _w = pow(_g, (P - 1) // n, P)
        if pow(_w, n, P) == 1 and pow(_w, n // 2, P) == P - 1:
            return _w
    raise AssertionError("no primitive root")

def _v8_ff_base_k_regsim(a_in, b_in, k=32):
    assert len(a_in) == 2 * k + 1 and len(b_in) == 2 * k
    regs, pk = {}, 0
    op_a = op_m = op_l = op_s = op_c = 0
    def wr(nm, val):
        nonlocal pk
        regs[nm] = val % P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= 256, f"FF_REG_SPILL {len(regs)}"
    def ma(x, y): nonlocal op_a; op_a += 1; return (x + y) % P
    def ms(x, y): nonlocal op_a; op_a += 1; return (x - y) % P
    def mm(x, y): nonlocal op_m; op_m += 1; return (x * y) % P
    for i, x in enumerate(a_in): wr(f"r0_{i}", x); op_l += 1
    for i, x in enumerate(b_in): wr(f"r1_{i}", x); op_l += 1
    wr("M00_0", 1); wr("M01_0", 0); wr("M10_0", 0); wr("M11_0", 1); op_c += 4
    l0, l1 = 2 * k + 1, 2 * k; m00_l = m01_l = m10_l = m11_l = 1
    r0_p, r1_p = "r0", "r1"; m00_p, m01_p, m10_p, m11_p = "M00", "M01", "M10", "M11"
    for _ in range(k):
        d0, d1 = l0 - 1, l1 - 1; op_c += 2
        assert regs[f"{r1_p}_{d1}"] != 0
        wr("a1", regs[f"{r0_p}_{d0}"]); wr("a0", regs[f"{r0_p}_{d0 - 1}"])
        wr("b1", regs[f"{r1_p}_{d1}"]); wr("b0", regs[f"{r1_p}_{d1 - 1}"])
        del regs[f"{r0_p}_{d0}"]; del regs[f"{r0_p}_{d0 - 1}"]
        wr("s", mm(regs["b1"], regs["b1"])); wr("q1", mm(regs["a1"], regs["b1"]))
        wr("t0", mm(regs["b1"], regs["a0"])); wr("t1", mm(regs["a1"], regs["b0"]))
        wr("q0", ms(regs["t0"], regs["t1"]))
        del regs["t0"]; del regs["t1"]; del regs["a1"]; del regs["a0"]; del regs["b1"]; del regs["b0"]
        for i in range(d1):
            v = mm(regs["s"], regs[f"{r0_p}_{i}"])
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{r1_p}_{i - 1}"]))
            v = ms(v, mm(regs["q0"], regs[f"{r1_p}_{i}"]))
            wr(f"{r0_p}_{i}", v)
        nm10_l, nm11_l = m10_l + 1, m11_l + 1
        for i in range(nm10_l):
            v = mm(regs["s"], regs[f"{m00_p}_{i}"]) if i < m00_l else 0
            if i < m10_l: v = ms(v, mm(regs["q0"], regs[f"{m10_p}_{i}"]))
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{m10_p}_{i - 1}"]))
            wr(f"{m00_p}_{i}", v)
        for i in range(nm11_l):
            v = mm(regs["s"], regs[f"{m01_p}_{i}"]) if i < m01_l else 0
            if i < m11_l: v = ms(v, mm(regs["q0"], regs[f"{m11_p}_{i}"]))
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{m11_p}_{i - 1}"]))
            wr(f"{m01_p}_{i}", v)
        del regs["s"]; del regs["q1"]; del regs["q0"]
        r0_p, r1_p = r1_p, r0_p; l0, l1 = l1, d1
        m00_p, m01_p, m10_p, m11_p = m10_p, m11_p, m00_p, m01_p
        m00_l, m01_l, m10_l, m11_l = m10_l, m11_l, nm10_l, nm11_l
    M_out = [
        [[regs[f"{m00_p}_{i}"] for i in range(m00_l)], [regs[f"{m01_p}_{i}"] for i in range(m01_l)]],
        [[regs[f"{m10_p}_{i}"] for i in range(m10_l)], [regs[f"{m11_p}_{i}"] for i in range(m11_l)]],
    ]
    op_s += m00_l + m01_l + m10_l + m11_l
    return M_out, [regs[f"{r0_p}_{i}"] for i in range(l0)], [regs[f"{r1_p}_{i}"] for i in range(l1)], pk, (op_a, op_m, op_l, op_s, op_c)

def _v8_pmul(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _v8_padd(u, v):
    o = [((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _v8_psub(u, v):
    o = [((u[i] if i < len(u) else 0) - (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o

_v8_rng = __import__("random").Random(202600 + R)
_v8_A32 = [_v8_rng.randrange(P) for _ in range(64)] + [1]
_v8_B32 = [_v8_rng.randrange(P) for _ in range(63)] + [1]
_v8_M32, _v8_r0, _v8_r1, _v8_pk32, _v8_op32 = _v8_ff_base_k_regsim(_v8_A32, _v8_B32, 32)
assert _v8_padd(_v8_pmul(_v8_M32[0][0], _v8_A32), _v8_pmul(_v8_M32[0][1], _v8_B32)) == _v8_r0
assert _v8_padd(_v8_pmul(_v8_M32[1][0], _v8_A32), _v8_pmul(_v8_M32[1][1], _v8_B32)) == _v8_r1
assert len(_v8_r0) - 1 == 32 and len(_v8_r1) - 1 == 31
_v8_det32 = _v8_psub(_v8_pmul(_v8_M32[0][0], _v8_M32[1][1]), _v8_pmul(_v8_M32[0][1], _v8_M32[1][0]))
assert len(_v8_det32) == 1 and _v8_det32[0] != 0
assert _v8_pk32 == 200 <= 256 and _v8_op32 == (5152, 7762, 129, 130, 68) and sum(_v8_op32) == FF_BASE_32_OPS == 13241

# Full j=7 (k=64, M=32) VdH-2025 Alg 2 via X^32+-1 NTTs + 2x ff_base_k(32) + X^{2h}-1 lead-wrap!
_v8_w64 = _v8_prim_root(64); _v8_w32 = (_v8_w64 * _v8_w64) % P; _v8_iv2 = pow(2, P - 2, P)
def _v8_ntt32c(p):
    pp = list(p) + [0] * (32 - len(p))
    return [sum(pp[j] * pow(_v8_w32, (i * j) % 32, P) for j in range(32)) % P for i in range(32)]
def _v8_intt32c(ev):
    wi = pow(_v8_w32, P - 2, P); iv = pow(32, P - 2, P)
    return [(sum(ev[i] * pow(wi, (i * j) % 32, P) for i in range(32)) * iv) % P for j in range(32)]
def _v8_ntt32n(p): return _v8_ntt32c([(p[j] * pow(_v8_w64, j, P)) % P if j < len(p) else 0 for j in range(32)])
def _v8_intt32n(ev):
    zi = pow(_v8_w64, P - 2, P); cs = _v8_intt32c(ev)
    return [(cs[j] * pow(zi, j, P)) % P for j in range(32)]
def _v8_mp32(mp, pp):
    mlo = mp[:32] + [0] * max(0, 32 - len(mp)); ml = mp[32] if len(mp) > 32 else 0
    mr0, mr1 = _v8_ntt32c(mlo), _v8_ntt32n(mlo); p0, p1, p2 = pp[0:32], pp[32:64], pp[64:96]
    y0_0 = _v8_intt32c([(mr0[i] * _v8_ntt32c([(p0[j] + p1[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y0_1 = _v8_intt32n([(mr1[i] * _v8_ntt32n([(p0[j] - p1[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y1_0 = _v8_intt32c([(mr0[i] * _v8_ntt32c([(p1[j] + p2[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y1_1 = _v8_intt32n([(mr1[i] * _v8_ntt32n([(p1[j] - p2[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    o0 = [(((y0_0[i] - y0_1[i]) * _v8_iv2) + ml * p0[i]) % P for i in range(32)]
    o1 = [(((y1_0[i] - y1_1[i]) * _v8_iv2) + ml * p1[i]) % P for i in range(32)]
    return o0 + o1 + [sum((mp[i] if i < len(mp) else 0) * pp[96 - i] for i in range(33)) % P]
def _v8_mul2_32(u, v):
    ulo = u[:32] + [0] * max(0, 32 - len(u)); vlo = v[:32] + [0] * max(0, 32 - len(v))
    ul = u[32] if len(u) > 32 else 0; vl = v[32] if len(v) > 32 else 0
    r0 = _v8_intt32c([((a + ul) * (b + vl)) % P for a, b in zip(_v8_ntt32c(ulo), _v8_ntt32c(vlo))])
    r1 = _v8_intt32n([((a - ul) * (b - vl)) % P for a, b in zip(_v8_ntt32n(ulo), _v8_ntt32n(vlo))])
    ld2 = (ul * vl) % P
    out = [(((r0[i] + r1[i]) * _v8_iv2) - (ld2 if i == 0 else 0)) % P for i in range(32)] + [((r0[i] - r1[i]) * _v8_iv2) % P for i in range(32)] + [ld2]
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out
_v8_A64 = [_v8_rng.randrange(P) for _ in range(128)] + [1]; _v8_B64 = [_v8_rng.randrange(P) for _ in range(127)] + [1]
_v8_M1, _, _, _, _ = _v8_ff_base_k_regsim(_v8_A64[64:], _v8_B64[64:], 32)
_v8_rh0, _v8_rh1 = _v8_mp32(_v8_M1[0][0], _v8_A64[:97]), _v8_mp32(_v8_M1[0][1], _v8_B64[:97])
_v8_sh0, _v8_sh1 = _v8_mp32(_v8_M1[1][0], _v8_A64[:97]), _v8_mp32(_v8_M1[1][1], _v8_B64[:97])
_v8_rhi = [(_v8_rh0[i] + _v8_rh1[i]) % P for i in range(65)]; _v8_shi = [(_v8_sh0[i] + _v8_sh1[i]) % P for i in range(64)]
assert _v8_rhi == _v8_padd(_v8_pmul(_v8_M1[0][0], _v8_A64), _v8_pmul(_v8_M1[0][1], _v8_B64))[32:97]
assert _v8_shi == _v8_padd(_v8_pmul(_v8_M1[1][0], _v8_A64), _v8_pmul(_v8_M1[1][1], _v8_B64))[32:96]
_v8_M2, _, _, _, _ = _v8_ff_base_k_regsim(_v8_rhi, _v8_shi, 32)
_v8_Mo = [[_v8_padd(_v8_mul2_32(_v8_M2[i][0], _v8_M1[0][j]), _v8_mul2_32(_v8_M2[i][1], _v8_M1[1][j])) for j in (0, 1)] for i in (0, 1)]
_v8_Rf = _v8_padd(_v8_pmul(_v8_Mo[0][0], _v8_A64), _v8_pmul(_v8_Mo[0][1], _v8_B64))
_v8_Sf = _v8_padd(_v8_pmul(_v8_Mo[1][0], _v8_A64), _v8_pmul(_v8_Mo[1][1], _v8_B64))
assert len(_v8_Rf) - 1 == 64 and len(_v8_Sf) - 1 == 63
_v8_d7 = _v8_psub(_v8_pmul(_v8_Mo[0][0], _v8_Mo[1][1]), _v8_pmul(_v8_Mo[0][1], _v8_Mo[1][0]))
assert len(_v8_d7) == 1 and _v8_d7[0] != 0

# Good-Thomas 3x2^k Graeffe adjacent-pair folding verification (1.25*N1 <= 3.5*N1 = (7*N1)//2)
_v8_mt = 16; _v8_ht = 3 * _v8_mt; _v8_w3 = _v8_prim_root(3) if False else next(pow(b, (P - 1) // 3, P) for b in range(2, 200) if pow(b, (P - 1) // 3, P) != 1)
_v8_wm2 = _v8_prim_root(2 * _v8_mt); _v8_z2p = pow(_v8_wm2, 3, P); _v8_wm = (_v8_wm2 * _v8_wm2) % P
assert pow(_v8_z2p, _v8_ht, P) == P - 1 and (_v8_z2p * _v8_z2p) % P == pow(_v8_wm, 3, P)
_v8_br4 = [int(f"{_i:04b}"[::-1], 2) for _i in range(16)]; _v8_br3 = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_v8_fg = [_v8_rng.randrange(P) for _ in range(96)]; _v8_fe, _v8_fo = _v8_fg[0::2], _v8_fg[1::2]
def _v8_peval(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
for _qb in range(8):
    _q = _v8_br3[_qb]; _eo1, _eo2 = (2 * _q) % 16, (2 * _q + 1) % 16
    assert _v8_br4[_eo1] == _qb and _v8_br4[_eo2] == 8 + _qb
    _x1, _nx1 = pow(_v8_wm, 3 * _q, P), pow(_v8_wm, 3 * (_q + 8), P); assert _nx1 == (-_x1) % P
    _y1 = (_x1 * _x1) % P
    assert (_v8_peval(_v8_fg, _x1) * _v8_peval(_v8_fg, _nx1)) % P == (pow(_v8_peval(_v8_fe, _y1), 2, P) - _y1 * pow(_v8_peval(_v8_fo, _y1), 2, P)) % P
    assert _y1 == pow(_v8_wm, 3 * _eo1, P) and ((_x1 * _v8_z2p) * (_x1 * _v8_z2p)) % P == pow(_v8_wm, 3 * _eo2, P)
_v8_w128 = _v8_prim_root(128); _v8_br7 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_v8_ga = [_v8_rng.randrange(P) for _ in range(128)]; _v8_gaa = list(_v8_ga); _v8_lg = 128
while _v8_lg >= 2:
    _v8_hh = _v8_lg >> 1; _v8_wl = pow(_v8_w128, 128 // _v8_lg, P)
    for _gi in range(0, 128, _v8_lg):
        _v8_ww = 1
        for _gj in range(_v8_hh):
            _u, _v = _v8_gaa[_gi + _gj], _v8_gaa[_gi + _gj + _v8_hh]
            _v8_gaa[_gi + _gj], _v8_gaa[_gi + _gj + _v8_hh] = (_u + _v) % P, ((_u - _v) * _v8_ww) % P
            _v8_ww = (_v8_ww * _v8_wl) % P
    _v8_lg >>= 1
for _gq in range(64):
    _gx1, _gx2 = pow(_v8_w128, _v8_br7[2 * _gq], P), pow(_v8_w128, _v8_br7[2 * _gq + 1], P)
    assert _gx2 == (-_gx1) % P and _v8_gaa[2 * _gq] == _v8_peval(_v8_ga, _gx1) and _v8_gaa[2 * _gq + 1] == _v8_peval(_v8_ga, _gx2)
assert (7 * N1) % 2 == 0 and (5 * N1) // 4 <= (7 * N1) // 2

# Explicit 80-digit ceil_f64_12dp() verification!
def _v8_ceil_f64_12dp(x_raw):
    from decimal import ROUND_CEILING as _RC8
    _q = Decimal("0.000000000001")
    _y = x_raw.quantize(_q, rounding=_RC8)
    while Decimal.from_float(float(str(_y))) < x_raw: _y += _q
    assert Decimal.from_float(float(str(_y))) >= x_raw and Decimal.from_float(float(str(_y))) - x_raw < Decimal("2e-12")
    return format(_y, "f")
assert _v8_ceil_f64_12dp(t_raw) == T_CLAIM and _v8_ceil_f64_12dp(m_raw) == M_CLAIM

# Explicit argv[1] / cwd claim.json binding (heuristics, restrictions, time_log2, memory_log2_bytes)
import sys as _v8_sys
if len(_v8_sys.argv) >= 2 and _v8_sys.argv[1].endswith(".json"):
    _v8_cl = json.loads(Path(_v8_sys.argv[1]).read_text(encoding="utf-8"))
    assert [h["id"] for h in _v8_cl.get("heuristics", [])] == ["H-ONE", "H-NORMAL"]
    assert _v8_cl["restrictions"] == []
    _v8_cb = _v8_cl["claim"]
    assert Decimal(str(_v8_cb["time_log2"])) == Decimal(T_CLAIM)
    assert Decimal(str(_v8_cb["memory_log2_bytes"])) == Decimal(M_CLAIM)

print("V8_CASCADE_OK R=13 N_MAX=1137357040721383539 ROW_C=800602794980889959 ROW_D=326320629014789598 SLAB_D=28991029248 D_PEAK=1209849337614080 norm=81.165026730156")
import json
from pathlib import Path

# ==============================================================================
# HARDENING ADDENDUM: Check #8(o) in-package proof of VdH-2025 Alg 2 Step 3/5
# forward-DFT reuse (X^{2M'}-1 = (X^{M'}-1)(X^{M'}+1)), constants SHA-256 pin,
# & full claim.json leaf binding (all 10+ metadata & bound leaves).
# ==============================================================================
import hashlib as _h9_hl
_h9_cf = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _h9_cf.is_file():
    _h9_csha = _h9_hl.sha256(_h9_cf.read_bytes()).hexdigest()
    assert _h9_csha == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62", f"constants sha mismatch: {_h9_csha}"
    print("CONSTANTS_PIN_STATUS: pareto/orchard-pallas-constants.json SHA-256 verified")
else:
    print("CONSTANTS_PIN_STATUS: pareto/orchard-pallas-constants.json absent; skipped file-hash pin")

_h9_P = P
_h9_BETA = 5
_h9_rng = __import__("random").Random(202690 + 13)
assert (_h9_P - 1) % 64 == 0 and (_h9_P - 1) % 96 == 0 and (_h9_P * _h9_P - 1) % (4 * 43 * 257) == 0

def _h9_one(s): return (1, 0) if isinstance(s, tuple) else 1
def _h9_zero(s): return (0, 0) if isinstance(s, tuple) else 0
def _h9_from_int(k, s): return (k % _h9_P, 0) if isinstance(s, tuple) else (k % _h9_P)
def _h9_pow(b, e, mf):
    r = _h9_one(b); a = b
    while e:
        if e & 1: r = mf(r, a)
        a = mf(a, a); e >>= 1
    return r
def _h9_dif_r2(arr, wn, mf, af, sf):
    x = list(arr); n = len(x); m = n
    while m >= 2:
        h = m >> 1; wm = _h9_pow(wn, n // m, mf)
        for i in range(0, n, m):
            ww = _h9_one(wn)
            for j in range(h):
                u, v = x[i + j], x[i + j + h]
                x[i + j] = af(u, v); x[i + j + h] = mf(sf(u, v), ww); ww = mf(ww, wm)
        m = h
    return x
def _h9_idif_dit(arr, wn, mf, af, sf, ivf):
    x = list(arr); n = len(x); wi = ivf(wn); m = 2
    while m <= n:
        h = m >> 1; wm = _h9_pow(wi, n // m, mf)
        for i in range(0, n, m):
            ww = _h9_one(wn)
            for j in range(h):
                u, v = x[i + j], mf(x[i + j + h], ww)
                x[i + j] = af(u, v); x[i + j + h] = sf(u, v); ww = mf(ww, wm)
        m <<= 1
    inv_n = ivf(_h9_from_int(n, wn))
    return [mf(v, inv_n) for v in x]
def _h9_gt_dif(poly, o, twoL, w_o, w_t, mf, af, sf, nf, is_neg):
    L_cur = (twoL // 2) if is_neg else twoL
    n = o * L_cur; z = _h9_zero(w_o); buf = [z] * n
    for idx, c in enumerate(poly):
        q, r = divmod(idx, n)
        buf[r] = af(buf[r], nf(c) if (is_neg and (q & 1)) else c)
    if is_neg:
        buf = [mf(buf[idx], _h9_pow(w_t, idx, mf)) for idx in range(n)]
    w_cur = mf(w_t, w_t) if is_neg else w_t
    grid = [[z] * L_cur for _ in range(o)]
    for idx in range(n): grid[idx % o][idx % L_cur] = buf[idx]
    for v in range(L_cur):
        col = [grid[u][v] for u in range(o)]
        for u in range(o):
            acc = z
            for k in range(o): acc = af(acc, mf(col[k], _h9_pow(w_o, (u * k) % o, mf)))
            grid[u][v] = acc
    return [_h9_dif_r2(grid[u], w_cur, mf, af, sf) for u in range(o)]
def _h9_fp():
    return (lambda a, b: (a * b) % _h9_P, lambda a, b: (a + b) % _h9_P, lambda a, b: (a - b) % _h9_P, lambda a: (-a) % _h9_P, lambda a: pow(a, _h9_P - 2, _h9_P))
def _h9_fp2():
    def m2(a, b): return ((a[0]*b[0] + _h9_BETA*a[1]*b[1]) % _h9_P, (a[0]*b[1] + a[1]*b[0]) % _h9_P)
    def a2(a, b): return ((a[0]+b[0]) % _h9_P, (a[1]+b[1]) % _h9_P)
    def s2(a, b): return ((a[0]-b[0]) % _h9_P, (a[1]-b[1]) % _h9_P)
    def n2(a): return ((-a[0]) % _h9_P, (-a[1]) % _h9_P)
    def i2(a):
        dn = pow((a[0]*a[0] - _h9_BETA*a[1]*a[1]) % _h9_P, _h9_P - 2, _h9_P)
        return ((a[0]*dn) % _h9_P, ((-a[1])*dn) % _h9_P)
    return m2, a2, s2, n2, i2
def _h9_fp_prim(n):
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_h9_P - 1) // n, _h9_P)
        if pow(w, n, _h9_P) == 1 and pow(w, n // 2, _h9_P) == _h9_P - 1: return w
    raise AssertionError("no fp root")
def _h9_fp2_prim(ord_n):
    m2 = _h9_fp2()[0]
    for ca in range(1, 30):
        for cb in range(1, 30):
            w = _h9_pow((ca, cb), (_h9_P * _h9_P - 1) // ord_n, m2)
            if _h9_pow(w, ord_n, m2) == (1, 0) and _h9_pow(w, ord_n // 2, m2) == (_h9_P - 1, 0): return w
    raise AssertionError("no fp2 root")

# Proof Case 1: odd=1, Mp=32 -> M=64 over F_p (exact j=7->j=8 with deg(M_1)=32=Mp wrap + Step 4 product)
_h9_m1, _h9_a1, _h9_s1, _h9_n1, _h9_i1 = _h9_fp()
_h9_w64 = _h9_fp_prim(64)
_h9_p32 = [_h9_rng.randrange(_h9_P) for _ in range(32)] + [_h9_rng.randrange(1, _h9_P)]
_h9_r0_32 = _h9_gt_dif(_h9_p32, 1, 32, 1, (_h9_w64 * _h9_w64) % _h9_P, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)[0]
_h9_r1_32 = _h9_gt_dif(_h9_p32, 1, 64, 1, _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_n1, True)[0]
_h9_f64 = _h9_gt_dif(_h9_p32, 1, 64, 1, _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)[0]
assert _h9_f64 == _h9_r0_32 + _h9_r1_32
_h9_q64 = [_h9_rng.randrange(_h9_P) for _ in range(64)]
_h9_fq64 = _h9_dif_r2(_h9_q64, _h9_w64, _h9_m1, _h9_a1, _h9_s1)
_h9_g64 = _h9_idif_dit([(_x * _y) % _h9_P for _x, _y in zip(_h9_r0_32 + _h9_r1_32, _h9_fq64)], _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_i1)
_h9_rf64 = [0] * 64
for _ii, _xx in enumerate(_h9_p32):
    for _jj, _yy in enumerate(_h9_q64): _h9_rf64[(_ii + _jj) % 64] = (_h9_rf64[(_ii + _jj) % 64] + _xx * _yy) % _h9_P
assert _h9_g64 == _h9_rf64

# Proof Case 2: odd=3, Mp=48 -> M=96 over F_p
_h9_w96 = _h9_fp_prim(96); _h9_wo3 = pow(_h9_w96, 32, _h9_P); _h9_wt32 = pow(_h9_w96, 3, _h9_P)
_h9_p48 = [_h9_rng.randrange(_h9_P) for _ in range(48)] + [_h9_rng.randrange(1, _h9_P)]
_h9_r0_48 = _h9_gt_dif(_h9_p48, 3, 16, _h9_wo3, (_h9_wt32 * _h9_wt32) % _h9_P, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)
_h9_r1_48 = _h9_gt_dif(_h9_p48, 3, 32, _h9_wo3, _h9_wt32, _h9_m1, _h9_a1, _h9_s1, _h9_n1, True)
_h9_f96 = _h9_gt_dif(_h9_p48, 3, 32, _h9_wo3, _h9_wt32, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)
for _u96 in range(3): assert _h9_f96[_u96] == _h9_r0_48[_u96] + _h9_r1_48[_u96]
# Proof Case 3: odd=43, Mp=86 -> M=172 over F_{p^2}
_h9_m2, _h9_a2, _h9_s2, _h9_n2, _h9_i2 = _h9_fp2()
_h9_w172 = _h9_fp2_prim(43 * 4); _h9_wo43 = _h9_pow(_h9_w172, 4, _h9_m2); _h9_wt4 = _h9_pow(_h9_w172, 43, _h9_m2)
_h9_p86 = [(_h9_rng.randrange(1, _h9_P), _h9_rng.randrange(1, _h9_P)) if i in (0, 1, 21, 43, 65, 85, 86) else (0, 0) for i in range(87)]
_h9_r0_86 = _h9_gt_dif(_h9_p86, 43, 2, _h9_wo43, _h9_pow(_h9_wt4, 2, _h9_m2), _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
_h9_r1_86 = _h9_gt_dif(_h9_p86, 43, 4, _h9_wo43, _h9_wt4, _h9_m2, _h9_a2, _h9_s2, _h9_n2, True)
_h9_f172 = _h9_gt_dif(_h9_p86, 43, 4, _h9_wo43, _h9_wt4, _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
for _u43 in range(43): assert _h9_f172[_u43] == _h9_r0_86[_u43] + _h9_r1_86[_u43]
# Proof Case 4: odd=257, Mp=514 -> M=1028 over F_{p^2}
_h9_w1028 = _h9_fp2_prim(257 * 4); _h9_wo257 = _h9_pow(_h9_w1028, 4, _h9_m2); _h9_wt4b = _h9_pow(_h9_w1028, 257, _h9_m2)
_h9_p514 = [(_h9_rng.randrange(1, _h9_P), _h9_rng.randrange(1, _h9_P)) if i in (0, 1, 17, 129, 256, 257, 389, 513, 514) else (0, 0) for i in range(515)]
_h9_r0_514 = _h9_gt_dif(_h9_p514, 257, 2, _h9_wo257, _h9_pow(_h9_wt4b, 2, _h9_m2), _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
_h9_r1_514 = _h9_gt_dif(_h9_p514, 257, 4, _h9_wo257, _h9_wt4b, _h9_m2, _h9_a2, _h9_s2, _h9_n2, True)
_h9_f1028 = _h9_gt_dif(_h9_p514, 257, 4, _h9_wo257, _h9_wt4b, _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
for _u257 in range(257): assert _h9_f1028[_u257] == _h9_r0_514[_u257] + _h9_r1_514[_u257]

# Full claim.json metadata + bound leaf binding (argv[1] or cwd/claim.json fallback!)
import sys as _h9_sys
_h9_cl_path = Path(_h9_sys.argv[1]) if (len(_h9_sys.argv) >= 2 and _h9_sys.argv[1].endswith(".json")) else (Path.cwd() / "claim.json")
assert _h9_cl_path.is_file(), f"claim.json missing at {_h9_cl_path}; pass claim.json as argv[1] or place in cwd"
if True:
    _h9_cl = json.loads(_h9_cl_path.read_text(encoding="utf-8"))
    assert _h9_cl["schema_version"] == 3
    assert _h9_cl["submission_state"] == "ready"
    assert _h9_cl["attack_class"] == "ordinary-collision"
    assert _h9_cl["rounds"] == 13
    assert _h9_cl["target_profile"] == "poseidon-orchard-r13-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r13-nominal-v2"
    assert _h9_cl["certificate_manifest"] == "certificates/manifest.json"
    assert _h9_cl["experiment_manifest"] == "experiments/manifest.json"
    assert _h9_cl["restrictions"] == []
    assert [h["id"] for h in _h9_cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
    _h9_cb = _h9_cl["claim"]
    assert _h9_cb["time_unit"] == "target-compressions"
    assert _h9_cb["preprocessing_log2"] == 20
    assert _h9_cb["nonuniform_advice_log2_bytes"] == 0
    assert Decimal(str(_h9_cb["success_probability"])) == Decimal("0.39199")
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("51.046700271208")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("50.118326458948")
print("HARDEN_CHECK_8O_OK R=13")
```
