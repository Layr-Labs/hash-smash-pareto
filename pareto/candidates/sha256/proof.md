# 39-Round SHA-256 Ordinary Collision at `2^94.089123101993` Canonical Complete-Hash Equivalents via Exact 4-Counter Gate-Primitive Metering, `F9`-Biased Multi-`FIB` Synergy, and 34-Block Deduplicated `K4_FAM` (`Tuple 124`)

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`, exploratory lane).
**Claimed resources:** `time_log2 = 94.089123101993` `canonical-complete-hash-equivalents` (`B = 1244621636016629079259377675430760` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-4.983333` full bits (`31.63x` faster) below the live `r = 39` frontier `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (itemized peak walk-phase `K4_MEM = 1,040,513 B <= 2^20`, headroom `8,063 B` below `1 MiB`, zero memory penalty: `normalizedTimeMemoryLog2 = 94.089123101993 + max(0, 20.0 - 20) = 94.089123101993`), `preprocessing_log2 = 43`, `nonuniform_advice_log2_bytes = 7.78135971352466` (`220 B`), `success_probability >= 0.39`.
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65503 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `ab458a88dda1aff5ea73363f9769c012d4dcf57d3b1b4f945539c43d558b01a5`, zero compressed or obfuscated blobs), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT):** large-sample measurement on the exact frozen algorithm and 4-counter gate-metered `Mach` model (verified 100.000% bit-for-bit identical between the C panel engine `walk_engine_v4g.c` and shipped Python `Attack` across 3 full windows on all four counters `(ob, oc, ov, oh)` and all `9,216` 4-tuple claw stamps, `0`-op discrepancy), applying a **9-way Bonferroni simultaneous family-wise adjustment (`alpha_i = 0.01 / 9 = 0.0011111`, `99.889%` one-sided per parameter, `>= 99%` joint FWER)** across all nine statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`). Because participant panels lack cryptographic pre-commitment (`holdout_nonce` is `null`), absence of selection bias is explicitly disclosed as a heuristic limitation alongside purely algebraic construction, contiguous sequential seed ranges, theoretical density cross-checks, and attached auditable appendices (Appendices E.1–E.5).
- **ORGANIZER-EXECUTABLE:** 16 deterministic KATs declared in `experiments/manifest.json` running inside the isolated Docker container (`r39-transplant-claw`, `r39k4-window-small`, `r39-mate-01..14`), serving as bounded executable-consistency KATs (not substituted for full-scale statistical panels).

---

## 1. Exact Target, Cost Model, Ordinary-Collision Output, and Summary of Breakthroughs

### 1.1 Exact target contract (`sha256-r39-prefix-v1`)
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds (`t = 0..38`) in every compression call:
- Standard fixed initial value `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`.
- Standard SHA-256 message schedule `W[t] = (W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2])) mod 2^32` for `16 <= t < 39`, where `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` and `s1(x) = ROTR^17(x) ^ ROTR^19(x) ^ (x >> 10)`.
- Standard round constants `K[0..38]`, round functions `S0(x) = ROTR^2(x) ^ ROTR^13(x) ^ ROTR^22(x)`, `S1(x) = ROTR^6(x) ^ ROTR^11(x) ^ ROTR^25(x)`, `CH(e, f, g) = (e & f) ^ (~e & g)`, `MAJ(a, b, c) = (a & b) ^ (a & c) ^ (b & c)`, and Davies-Meyer feed-forward `CV_out[i] = (CV_in[i] + state[i]) mod 2^32`.
- Standard FIPS 180-4 big-endian bit-length padding (`0x80`, zero bytes, 64-bit bit length) applied to every message, with all 256 output bits required to agree.
- **Cost model (`collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`):** Two-input Boolean AND or XOR = `1` gate; NOT, constants, wiring, fanout, and compile-time fixed bit shifts/rotations = `0` gates. Total charged Boolean-gate work is `B = N * H + sum_i (cap_i * W_i)` where `H` counts literal 39-round SHA-256 compressions at organizer numerator `N(sha256-r39) = 67,133` gates/compression and `W_i` counts operations in category `i` priced at published `hashsmash-operation-gate-caps-v7.json` caps (`old_word_ram_primitive_caps`: `xor256 = 256`, `conditional-branch256 = 1,532`; `neutral_caps`: `K = 6,375`). Normalized time is `time_log2 = ceil_12(log2(B / D(sha256-r39)))` in `canonical-complete-hash-equivalents` where `D(sha256-r39) = 59,073` gates (`sha256-32-byte-complete-hash-v1`). The ranked scalar is `normalizedTimeMemoryLog2 = time_log2 + max(0, memory_log2_bytes - 20)`.

### 1.2 Full ordinary-collision output (`Msg_A = M0 || M1` vs `Msg_B = M0 || M1'`)
Every window draws a fresh uniform random 512-bit first message block `M0` (64 bytes) and computes `cv = Compress_39(IV, M0)` (charged as `+1` literal `sha256-r39` target compression in `m.oh` at `N = 67,133` gates, including every screened-out draw). Whenever the second-block search finds a 16-word block `M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` with `M1' = (M1 + K4_DL) mod 2^32` (nonzero modular differences `K4_DL[8..12]`, charged as `+2` literal `sha256-r39` compressions in `m.oh`), the algorithm outputs two distinct 128-byte (1,024-bit) messages:
- `Msg_A = M0 || M1`, `Msg_B = M0 || M1'`.
Because `K4_DL[8..12] != 0`, `Msg_A != Msg_B`. Because both messages have identical byte length (128 bytes `< 2^64` bits), FIPS 180-4 appends the identical 64-byte padding block `P_pad = 0x80 || 0x00^55 || 0x0000000000000400` to both. Since `Compress_39(IV, M0) = cv` and `Compress_39(cv, M1) == Compress_39(cv, M1')`, feeding `P_pad` into the final 39-round compression yields identical 256-bit hashes `SHA256_39(Msg_A) == SHA256_39(Msg_B)`. Every second-block collision therefore produces a valid fixed-IV, padded, full-256-bit ordinary collision.

### 1.3 Summary of the six-part breakthrough (`-4.983333` full bits over live frontier `34f315ca`)
The live `r = 39` frontier `34f315ca` (`99.072455903389` canonical complete-hash equivalents under `hashsmash-gate-tm-v2`) used `Tuple 124` on a single fixed fibre `FIB = 0x28b7f117` (`62,955,816` entries, 48 `kappa` groups, 52 prefix blocks), ran an unbiased 32-bit distinguished-point claw walk (`P(W[9] in F9) = 1 / 63.05`), and priced its entire scalar word-RAM op counter uniformly at `K = 6,375` gates/op.

We introduce a **six-part synergistic algebraic, algorithmic, and gate-accounting breakthrough** on the exact same `Tuple 124` (`220 B` advice, zero new SAT solving, `K4_MEM = 1,040,513 B <= 2^20`):
1. **Exact 4-Bit-Drop Multi-`FIB` Theorem (Section 2.4, PROVED):** Dropping $k = 4$ bit positions $S_{\text{drop}} = \{22, 23, 24, 28\}$ from `fstep(x, c)` (centered at `FIB_CTR = 0x2837f117`) compresses the walk state to 28 bits (`4x` faster birthday claw generation) while preserving `FIB_act == FIB_LO22 (mod 2^22)` and exact 32-bit `W[16] == G16` reconvergence across 45 reachable fibres.
2. **Exact `diff`-Cancellation Identity in `W[9]` (Section 2.5, PROVED):** `diff` cancels identically on all 32 bits in `W[9] = (T124_C9 - CA1) - a0 - s0(u) mod 2^32`, making `W[9] in F9` invariant to `diff`.
3. **Zero-False-Merge GF(2) RREF `F9`-Biased Bijection + 7-Bit `C_w9` Screening (Section 3, PROVED):** Imposing the 4 dominant linear `F9` equations (`98.46%` of `F9`) via an exact 28-bit GF(2) RREF bijection (0 XOR gates for `a0`, 3 XOR gates for `u`) + 7-bit `scr_cw9` screening boosts `P(W[9] in F9)` by **`4.95x`** (`1/63.05 -> 1/12.7`) with zero false merges.
4. **Universal 34-Block Deduplicated `K4_FAM` Theorem & Per-`FIB` 16-Bit `(d1, d2)` Mask (Section 4.1, PROVED/EXHAUSTIVE):** Pairing `FAM_LO22[2] - FAM_LO22[0] = FAM_LO22[3] - FAM_LO22[1] = 2^18` deduplicates `K4_FAM` from 52 down to **34 blocks** (`8,320` unique prefixes = `19,584 B`, saving `-10,368 B` RAM) and combines with per-`FIB` 16-bit `(d1, d2)` masks over 20 kept `FIB`s (`EN >= 10,000,000`).
5. **Injective `ck9` SWAR 6-Way DP Table & Streamlined Unpacked Stage-2 Engine (Section 4.2, PROVED):** `TAB_W = 19,456` (`116,736` buckets), `wd = (19*r) >> 13`, `ck = r & 511` is mathematically injective on all `2^23` DP values, enabling parallel 6-way SWAR lookup and `GATE = 3,072` / `DSLOTS = 4,096` strictly inside `1 MiB` RAM (`K4_MEM = 1,040,513 B <= 2^20`).
6. **Exact 4-Counter Program-Enforced Gate-Primitive Metering (Section 4.2 & Section 6.2, PROVED):** `Mach` instruments four disjoint hardware-primitive counters `(ob, oc, ov, oh)` priced strictly at published `hashsmash-operation-gate-caps-v7` caps (`256`, `1,532`, `6,375`, and `N = 67,133`), each independently halted by program-enforced per-window caps `WMAX_CAP = (160000000, 59000000, 7000000, 4000)` and program-enforced global budgets `(GB_B, GB_C, GB_V, GB_H)` in `k4_drive` (zero subtractions, zero sample scaling, zero overshoot). Mean window gate work drops to **`166.11B` Boolean gates/window** (`9.19x` below uniform-`K` pricing), yielding a verified `hashsmash-gate-ledger-v2` bound of **`94.089123101993`** canonical complete-hash equivalents (**`-4.983333` full bits** below live frontier `34f315ca` at `99.072455903389`).

---

## 2. Complete Algebraic Specification of `Tuple 124`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, and `W[9]` `diff`-Cancellation

### 2.1 Published SFS anchor, `s0` filters, and exact 220-byte nonuniform advice
From ePrint 2026/1120 Table 23 (160 B), the published 39-round semi-free-start (SFS) collision pair `(CV_PUB, _mpx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mpx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mpx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]` (all other words `0`), with `G16 = expand(_mpx)[16] = 0xbca1c321` and `W17PUB = expand(_mpx)[17] = 0x71e9ba98`.
- The four modular-difference `s0` filters for rounds `23..26` are defined by `inF(w, D_i, T_i) := ((s0((w + D_i) mod 2^32) - s0(w)) mod 2^32 == T_i)`:
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`MASK8 = 0xF87FF000`, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`MASK9 = 0xF9983C0F`, `2,080` active 17-bit patterns, of which `2,048` = `98.46%` satisfy the 4 dominant linear equations of Section 3.1).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11`: `(D11, T11) = (0x0601dcd4, 0x1fff41a0)`, exact cardinality `|F11| = 200,960`.

Our `k = 8` transplant adds **60 bytes** (15 32-bit words) of nonuniform advice, for **220 bytes total** (`log2(220) = 7.78135971352466`):
- `T124_A = A[8..11] = (0x203c1b5a, 0x58bd2ecb, 0xf5a01075, 0xcc8ef209)` (16 B)
- `T124_E = E[12..15] = (0x95dbb2a8, 0x2c210e77, 0x1e3b4ffd, 0xff00d825)` (16 B)
- `T124_W = W[12..15] = (0x576d201f, 0x306524bd, 0xc3662028, 0xd80db51f)` (16 B)
- `FIB_CTR = 0x2837f117` (`FIB_LO22 = 0x37f117`), `E11_BASE = 0x08226d10`, `K4_CUBE = 0xf74400ca` (12 B).
All derived constants (`FAM_LO22`, `MID_D1`, `TOP_D2`, `T124_C9`, `C9_BASE`, `K4_C11`, `K4_CA10`, `K4_W11C`, `R2_MASK`, `W9C`, `K4_Q`, `K4_FAM`, `FIB_MASK`) are computed deterministically from these 220 B at import time (verified in `r39-transplant-claw`).

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, _mpx)` and `(CV_PUB, M_PUB)` (`A[0..3] = cv[3..0]`, `E[0..3] = cv[7..4]`, `A[r+4], E[r+4]` after round `r`):
- **Message 1 (`W`):** `A[16..19]` and `E[16..19]` depend ONLY on `(A[12..15], E[12..15], W[12..15])`. Setting `E[12..15] = T124_E`, `W[12..15] = T124_W`, and `A[8..11] = T124_A` uniquely fixes `A[12..15]` via `A[r+4] = (E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32` for `r = 8..11` (independent of `cv` and `(a0, a1, a2, a3)`), propagating bit-for-bit to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + K4_DL) mod 2^32`), round 8 -> 9 (condition R5):** Round 8 injects `D8 = 0x40000000` into `E[12]`; since bit 30 of `T124_E[0] = 0x95dbb2a8` is `0`, `E2[12] = T124_E[0] ^ 0x40000000 = 0xd5dbb2a8`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (condition R5). Under R5, `t1_2(9) - t1_1(9) = S1(E2[12]) - S1(E1[12]) + D9 = 0x00f7ffe0 + 0xf7801000 = 0xf8780fe0`, fixing `E2[13] = 0x24991e57` and `A2[13]` completely.
- **Message 2, round 10 (condition R2):** Since `E1[13] ^ E2[13] = 0x2c210e77 ^ 0x24991e57 = 0x08b81020 =: R2_MASK` (7 active bits `{5, 12, 19, 20, 21, 23, 27}`) and bit 30 of both `E1[13]` and `E2[13]` is `0`, `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (`= 0x08200000`)** (condition R2). Because `R2_MASK & K4_CUBE == 0`, every `E[11] = E11_BASE | m` (`m submask K4_CUBE`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` are fixed constants independent of `cv`, `(a0, a1, a2, a3)`, and `FIB_act`, propagating under `T124_W + K4_DL[12..15]` through rounds `12..15` to **exact equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]`. Once `W[16] == G16`, `W[17] == W17PUB`, and `W[8..11] in F8 x F9 x F10 x F11`, the two-message state entering round 16 is bit-for-bit identical to `(CV_PUB, _mpx, M_PUB)` with `(V[16] - W[16]) = D9`, `(V[17] - W[17]) = D10`, and `(s0(V[i]) - s0(W[i])) = T_i` for `i = 8..11`.

### 2.3 Message-word equations, `h4ok_fib`, and `W[17]` decoupling (PROVED)
Given any `cv` and `(a0, a1, a2, a3) = A[4..7]`, `kw(cv, a0, a1, a2, a3)` uniquely recovers `W[0..11]` while `W[12..15] = T124_W`:
- `W[0]` depends only on `(cv, a0)`; `W[1] = u` determines `a1 = recover_a1(cv, a0, u)` independently of `(a2, a3)`.
- `E[11] = (a3 + K4_C11) mod 2^32` and `W[11] = (K4_W11C - a3) mod 2^32` depend ONLY on `a3`.
- `E[10] = (a2 + t16(a3)) mod 2^32` where `t16(a3) = (K4_CA10 - MAJ(T124_A[1], T124_A[0], a3)) mod 2^32`, and `W[10] = (C17K(a3) - s1(T124_W[3]) - t16(a3) - a2) mod 2^32`.
- `W[9] = (C9_BASE + h4(a2, a3) - a1) mod 2^32`, where `C9_BASE = (W9C[6] - W9C[1]) mod 2^32` and `h4(a2, a3) := (MAJ(T124_A[0], a3, a2) - CH(T124_E[0], E[11], E[10])) mod 2^32`.
- Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (W[2] - a2) mod 2^32` (which depends ONLY on `(cv, a0, a1)`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, the `W[17] == W17PUB` condition is `s0(y) == (y + kappa(a3) + W17PUB - u - w2b) mod 2^32`.
For any fibre value `fib`, an entry `(a2, a3)` satisfies `h4ok_fib(a2, a3, fib) == 1` iff all 5 exact conditions hold:
1. `(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (R2);
2. `W[11](a3) in F11` (`a3` from the 13-bit cube `E[11] = E11_BASE | m`, `m submask K4_CUBE`, yielding `2,048` valid `a3` values out of `8,192` cube points);
3. `bit 30(E[10] ^ E[11]) == 0` (R5);
4. `h4(a2, a3) == fib`;
5. `W[10](a2, a3) in F10`.

### 2.4 Exact Arbitrary Bit-Drop Multi-`FIB` Theorem (PROVED)
Let `FIB_CTR = 0x2837f117` (`FIB_LO22 = 0x37f117`), `T124_C9 = (C9_BASE + FIB_CTR) mod 2^32`, and $S_{\text{drop}} = \{22, 23, 24, 28\}$ ($k = 4$, $NB = 28$). Define the bit-compression map $\pi(v) \in \{0,1\}^{28}$ retaining all bit positions $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, where $f_{\text{even}}(a_0) = (cw + S_0(a_0) + \text{MAJ}(a_0, cv_0, cv_1) + S_1(e_0) + \text{CH}(e_0, cv_4, cv_5) - a_0) \bmod 2^{32}$ (with $e_0 = (a_0 + cv_3 - S_0(cv_0) - \text{MAJ}(cv_0, cv_1, cv_2)) \bmod 2^{32}$ and `cw` the `cv`-dependent constant from `consts(cv)`) and $f_{\text{odd}}(u) = (s_0(u) - u) \bmod 2^{32}$. Set
$$\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}, \qquad \text{FIB}_{\text{act}} := (\text{FIB}_{\text{CTR}} + \text{diff}) \bmod 2^{32}.$$
Then:
1. **Exact low-22-bit preservation:** Because $f_{\text{even}}(a_0)$ and $f_{\text{odd}}(u)$ agree on every bit outside $S_{\text{drop}}$ (in particular on bits $0..21$), writing each word as $\sum_{b \notin S_{\text{drop}}} x_b 2^b + \sum_{b \in S_{\text{drop}}} x_b 2^b$, the shared bits cancel identically in $\mathbb{Z}$, giving
   $$\text{diff} \equiv \sum_{b \in S_{\text{drop}}} (\text{bit}_b(f_{\text{even}}) - \text{bit}_b(f_{\text{odd}})) \cdot 2^b \pmod{2^{32}},$$
   with zero borrow into bits $0..21$. Hence $\text{FIB}_{\text{act}} \equiv \text{FIB}_{\text{LO22}} = \text{0x37f117} \pmod{2^{22}}$ unconditionally, and $\text{FIB}_{\text{act}}$ takes one of exactly **45** values ($\{-7..+7\} \cdot 2^{22} + \{-1,0,+1\} \cdot 2^{28}$).
2. **Exact 32-bit `W[16] == G16` and 16-step reconvergence:** With $a_1 = \text{recover\_a1}(cv, a_0, u)$, any $(a_2, a_3)$ satisfying `h4ok_fib(a2, a3, FIB_act) == 1` has $W[9] = (C_{9,\text{BASE}} + \text{FIB}_{\text{act}} - a_1) \bmod 2^{32}$ and satisfies
   $$W[16] = (W[0] + s_0(W[1]) + W[9] + s_1(T_{124,W}[2])) \bmod 2^{32} = G_{16}$$
   **on all 32 bits**, with bit-for-bit two-message state reconvergence `(A1[16..19], E1[16..19]) == (BA[16..19], BE[16..19])` and `(A2[16..19], E2[16..19]) == (CA[16..19], CE[16..19])`.

*Proof.* By definition of `consts(cv)`, $f_{\text{even}}(a_0) - f_{\text{odd}}(u) \equiv G_{16} - s_1(T_{124,W}[2]) - T_{124,C9} - W[0] - s_0(u) + a_1 \pmod{2^{32}}$. Rearranging gives $W[0] + s_0(u) + (T_{124,C9} + \text{diff} - a_1) + s_1(T_{124,W}[2]) \equiv G_{16} \pmod{2^{32}}$. Since $T_{124,C9} + \text{diff} \equiv C_{9,\text{BASE}} + \text{FIB}_{\text{act}} \pmod{2^{32}}$, this yields $W[16] = G_{16}$ identically. Round 8–15 reconvergence depends only on `T124_A, T124_E, T124_W`, R2, and R5 (independent of `FIB_act`). $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** Let `CA1 = (cv[6] + K[1] - cw) mod 2^32`. By `recover_a1` and `consts(cv)`,
$$a_1 = (s_0(u) + a_0 + \text{CA1} + \text{diff}) \bmod 2^{32}, \qquad C_{9,\text{act}} = (T_{124,C9} + \text{diff}) \bmod 2^{32}.$$
Subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (T_{124,C9} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified algebraically and asserted on every trial of `r39-transplant-claw` (`255/255`) and every `F9` claw of `r39k4-window-small`.

---

## 3. Zero-False-Merge `F9`-Biased Bijection and Optimal 7-Bit `C_w9` Screening

### 3.1 Dominant branch of `F9` and exact GF(2) RREF bijection (PROVED)
Exhaustive enumeration over `MASK9 = 0xF9983C0F` proves that `2,048 / 2,080` (`98.46%`) of all `w in F9` (`(D9, T9) = (0xf7801000, 0x03010000)`, density `1 / 63.015`) satisfy the four exact bit equations:
$$w[12] = 0, \qquad w[23] = 1, \qquad w[27] = 1, \qquad w[1] \oplus w[29] = 0.$$
Writing $C := (T_{124,C9} - \text{CA1}) \bmod 2^{32}$ (a per-window constant depending only on `cv`), $w = (C - a_0 - v) \bmod 2^{32}$ with $v = s_0(u)$ and $a_0[0] = 0$. For any bit position $b$, the borrow-mod-2 from bits $< b$ into bit $b$ satisfies
$$P(\text{borrow}_b \equiv 1 \pmod{2} \mid C_{<b}/2^b = c) = 1 - \tfrac{1}{2} c^2 - \tfrac{1}{2}(1 - c)^2 = \tfrac{1}{2} + c(1 - c),$$
which attains its maximum **$75.0\%$ (`1.50x` boost per equation)** at $c = 1/2$. For bit 1, $a_0[0] = 0$ and screening $C[0] = 1$ forces $C[0] - 0 - v[0] \ge 0$, making $\text{borrow}_1 = 0$ **100% deterministic**. Furthermore, imposing $a_0[27] = 0, v[27] = C[27]$ forces $\text{borrow}_{28} = \text{borrow}_{27}$, yielding $P(\text{borrow}_{29} = 1 \mid \text{Eq 2}) = 75.0\%$ automatically without constraining $C[28]$.

Screening only 7 bits of $C$ (`scr_cw9(C)`: `C[0] == 1` and `C[11:8], C[22:19], C[26:23] in {6, 7, 8, 9}`, passing `1 / 128` of random `cv`s) pushes $P(\text{borrow}_b = 1) = 74.48\%$ on each of bits $12, 23, 27$, achieving a **`4.95x` `F9` boost (`P(W[9] in F9) = 1 / 12.7` vs `1 / 63.015`)**.

Solving the 4 linear equations on $a_0$ (`a0[12]=a0[23]=a0[27]=0, a0[1]^a0[29]=0`) and on $v = s_0(u)$ (`v[12]=C[12]^1, v[23]=C[23], v[27]=C[27], v[1]^v[29]=C[1]^C[29]^1`) via GF(2) RREF yields a sparse **exact bijection** from the 28-bit walk state $z \in \{0..2^{28}-1\}$ onto $A_4 \sqcup U_4$ (verified bit-for-bit in `experiments/r39joint_k8_f9syn_k4.py`):
- **Even ($z[0] = 0 \mapsto a_0$, ZERO XOR gates):** identity on `0x077FEFFF`; `a0[28]=z[12]`, `a0[30]=z[23]`, `a0[31]=z[27]`, `a0[12]=a0[23]=a0[27]=0`, `a0[29]=z[1]`.
- **Odd ($z[0] = 1 \mapsto u$, ONLY 3 XOR gates):** identity on `0x0BF7DFFF`; `u[28]=z[13]`, `u[29]=z[19]`, `u[31]=z[26]`, and
  `u[13] = z[2]^z[8]^c13`, `u[19] = z[15]^z[8]^c19`, `u[26] = z[9]^z[8]^c26`, `u[30] = z[8]^c30`,
  where `(c13, c19, c26, c30) = (t0^t2^t3, t3, t0^t1^t3, t0^t3)` are precomputed once per window from `Cw9` (`(t0, t1, t2, t3) = (C[12]^1, C[23], C[27], C[1]^C[29]^1)`) and packed into `s.cu_mask` for vectorized recovery in `claw()`.

Because $\dim(A_4) = \dim(U_4) = 27$ matches the 28-bit parity-split walk space $\pi(f_{\text{step}}) \in \{0,1\}^{28}$ **1-to-1**, every walk merge `(z_e, z_o)` maps to a **unique** claw `(a0, u)` with **zero false merges**. Combined with dropping 4 output bits in `build_folded_syn` and `k4_scr(cv) <= 20`, the folded bit-sliced kernel uses `~710` gates and `<= 185 <= 206` registers while keeping `ws()` setup `< 0.8%` of window cost.

---

## 4. Complete Algorithm Specification: 34-Block `K4_FAM`, 20 Kept `FIB`s, Walk/Stage-2/`k4q`/`k4_drive`, 4-Counter `Mach`, Guards, and Memory Audit

### 4.1 Universal 34-block deduplicated `K4_FAM`, 3-stage `k4q` sweep, and 20 kept `FIB`s (PROVED/EXHAUSTIVE)
Enumerating all `2,048` valid `F11` classes of `Tuple 124` (`E[11] = E11_BASE | m`, `m submask K4_CUBE`) partitions them into an exact **`4 x 4 x 4 = 64` Cartesian product** (`32` classes per group; every group satisfies `kappa = (FAM_LO22[f] + MID_D1[d1] + TOP_D2[d2]) mod 2^32`):
- `FAM_LO22 = (0x00271f63, 0x00271f6b, 0x002b1f63, 0x002b1f6b)` (bits `0..21`)
- `MID_D1 = (0x09400000, 0x0a000000, 0x0e400000, 0x0f000000)` (bits `22..28`; bits `0..21` are `0`)
- `TOP_D2 = (0x00000000, 0x60000000, 0x80000000, 0xe0000000)` (bits `29..31`; bits `0..28` are `0`)

In `_k4build_all64()`, running the exact bit-serial backward DFA from `i = 21` down to `0` initialized with `F[22] = ALL states` (imposing **zero constraint** on upper bits `FIB[22..31]`) exhaustively proves that across **all 1,024 fibres sharing low 22 bits `0x37f117`** and all `2,048` classes, the valid 18-bit `a2` prefix sets are invariant to `FIB[22..31]` (`1,312; 4,704; 1,536; 5,376`; sum `12,928`).

**Theorem 4.1 (Bit-18 Prefix Sharing across Paired `FAM_LO22` Families, PROVED/EXHAUSTIVE).** Because `FAM_LO22[2] - FAM_LO22[0] = 2^18` and `FAM_LO22[3] - FAM_LO22[1] = 2^18`, for every claw `(u, w2b)` the offset `r0 = (FAM_LO22[f] + W17PUB - u - w2b) mod 2^32` agrees identically on all **18 low bits `0..17`** within pair `(0, 2)` and within pair `(1, 3)`. Exhaustive set intersection shows:
- Pair `(0, 2)` shares **`1,024` exact 18-bit prefixes** (`4` full 256-lane blocks), with `288` (`2` blocks) exclusive to `0` and `512` (`2` blocks) exclusive to `2`.
- Pair `(1, 3)` shares **`3,584` exact 18-bit prefixes** (`14` full 256-lane blocks), with `1,120` (`5` blocks) exclusive to `1` and `1,792` (`7` blocks) exclusive to `3`.

Packing the shared and exclusive sets yields **`34` blocks (`8,320` unique prefixes = `19,584 B`, saving `-10,368 B` RAM vs `52` blocks)** that evaluate all `12,928` `(lo22, prefix)` pairs identically via the 3-stage bit-sliced `k4q` sweep:
- **Stage 0 (shared bits `0..17` + family bits `18..21`):** For each of the `34` blocks (256 parallel lanes), add 18-bit prefix planes `P[0..17]` to `WB[0..17]` (`y[0..17]`), propagate `i = 0..13` to reconstruct `y[18..31]`, and check bits `14..17` once. Then for each family (`f` in `{0,2}` or `{1,3}`) owning that block, check bits `18..21` against `r0[f][18..21]`.
- **Stage 1 (`d1 in 0..3`, masked by `FIB_MASK[hi]`):** Only for blocks surviving Stage 0 and active `d1` rows in `FIB_MASK[hi]`, check bits `22..28` against `r1 = r0 + MID_D1[d1]` with early exit at `i = 25` and `i = 28`.
- **Stage 2 (`d2 in 0..3`, masked by `FIB_MASK[hi]`):** Only for surviving `(block, d1)` pairs and active `(d1, d2)` bits in `FIB_MASK[hi]`, check bits `29..31` against `r2 = r1 + TOP_D2[d2]`.
- **Scalar survivor & mate verification (`_k4fin`):** Each surviving lane extracts `y`, sets `a2 = (y - w2b) mod 2^32`, screens all `a3` classes in group `K4_GIDX[f][d1][d2]` via the `W9C` prefilter, checks full `kw` + `W[17] == W17PUB` + `W[10] in F10` + `h4ok_fib(a2, a3, fib)` (`+563` `ov` ops), and on a key hit evaluates all `F8`-passing mates `b3` in that group (`+560` `ov` ops + `+2` literal 39-round compressions in `m.oh` testing `compress(cv, Wm) == compress(cv, k4_second(Wm))`).

Of the 45 reachable fibres, we keep the **20 fibres with `EN >= 10,000,000`** (`165 / 256 = 64.45%` of `F9` claws; exact theoretical weighted mean `32.8685M` entries/kept claw, `2,311,068` `F8`-entries/kept claw):

| `hi` | `FIB` (`(hi << 22) \| 0x37f117`) | Valid Entries (`EN`) | Distinct Keys | `16,384`-`w` draws (`nw`) | `E[N_k]` | `max N_k` | `N_k >= 4` |
|---:|---|---:|---:|---:|---:|---:|---:|
| `162` | `0x28b7f117` | `62,955,816` | `9,906,695` | `1173` | `2.261275e-03` | `3` | `0` |
| `159` | `0x27f7f117` | `59,634,832` | `9,187,590` | `1417` | `2.085831e-03` | `3` | `0` |
| `160` | `0x2837f117` | `39,984,256` | `6,155,352` | `1595` | `1.427442e-03` | `3` | `0` |
| `158` | `0x27b7f117` | `39,729,824` | `6,121,326` | `1212` | `1.339058e-03` | `3` | `0` |
| `161` | `0x2877f117` | `39,642,704` | `6,109,914` | `1322` | `1.421676e-03` | `2` | `0` |
| `226` | `0x38b7f117` | `33,904,384` | `5,448,252` | `584` | `1.282948e-03` | `2` | `0` |
| `223` | `0x37f7f117` | `32,017,936` | `5,145,702` | `699` | `1.187715e-03` | `2` | `0` |
| `163` | `0x28f7f117` | `27,731,328` | `4,663,069` | `1016` | `1.049847e-03` | `2` | `0` |
| `98` | `0x18b7f117` | `27,548,208` | `7,274,496` | `593` | `1.703169e-03` | `3` | `0` |
| `95` | `0x17f7f117` | `26,907,552` | `7,077,888` | `707` | `1.629607e-03` | `2` | `0` |
| `224` | `0x3837f117` | `21,572,992` | `3,460,760` | `793` | `8.541404e-04` | `2` | `0` |
| `222` | `0x37b7f117` | `21,318,560` | `3,426,734` | `561` | `7.566166e-04` | `2` | `0` |
| `225` | `0x3877f117` | `21,231,440` | `3,415,322` | `695` | `8.433944e-04` | `2` | `0` |
| `155` | `0x26f7f117` | `19,483,264` | `3,009,624` | `629` | `7.281125e-04` | `2` | `0` |
| `97` | `0x1877f117` | `17,938,368` | `4,718,592` | `717` | `1.141852e-03` | `2` | `0` |
| `94` | `0x17b7f117` | `17,938,368` | `4,718,592` | `560` | `1.037183e-03` | `2` | `0` |
| `96` | `0x1837f117` | `17,938,368` | `4,718,592` | `832` | `1.140408e-03` | `3` | `0` |
| `227` | `0x38f7f117` | `15,657,312` | `2,482,786` | `506` | `5.803518e-04` | `2` | `0` |
| `219` | `0x36f7f117` | `10,277,632` | `1,662,328` | `276` | `3.841522e-04` | `2` | `0` |
| `99` | `0x18f7f117` | `10,250,496` | `2,752,512` | `497` | `6.381060e-04` | `2` | `0` |

### 4.2 Complete walk, stage-2, dedupe gate, `k4_drive`, exact 4-counter `Mach`, and deterministic 4-tuple guards (PROVED)
1. **Per-window setup `Attack.ws()` (`screen = 1`):** Draws fresh uniform 512-bit `M0` (`+18` `ov` ops), computes `cv = Compress_39(IV, M0)` (`+1` `oh` compression), computes `consts(cv)` and `Cw9 = (T124_C9 - CA1) mod 2^32`, tests `scr_cw9(Cw9)` (`1/128` pass rate) and `k4_scr(cv) <= 20` (up to `DTRY = 32,768` draws), then builds folded 256-lane bit-sliced kernels (`DPB = 5`, `KCAP = 1,024`, `RCAP = 206`, `GCAP = 575,000` `ov` ops, `KTRY = 32`), zeros `R[32..255]` (`+224` `oc` ops), and initializes `tab`, `qw`, `LA`. Every draw iteration and final setup step is guarded by `s.cap(G_WS, "ws")` and `s.cap(G_WS_FIN, "ws_fin")`.
2. **Stage-1 walk (`iter1`) & injective `ck9` SWAR 6-way DP table:** `256` parallel lanes run `win = 2^25` primary evaluations plus `1/4` extension (`163,840` `iter1` steps uncapped), checking distinguished points (`DPB = 5`, 23-bit DP value `r in [0, 2^23 - 1]`) against `TAB_W = 19,456` 256-bit words (`116,736` 41-bit buckets, 6 records/word). Address `wd(r) = (19 * r) >> 13 in [0, 19,455]` and 9-bit tag `ck(r) = r & 511 in [0, 511]` are **unconditionally injective** on `[0, 2^23 - 1]`: if `r1 != r2` and `ck(r1) == ck(r2)`, then `|r1 - r2| >= 512`, so `|19*r1 - 19*r2| >= 9,728 > 8,192 = 2^13`, hence `wd(r1) != wd(r2)`. Bit 40 holds the valid flag and bit 41 serves as SWAR carry-guard for parallel 6-way tag matching.
3. **Stage-2 pair resolution (`stage2`), `claw()`, and `3,072`-claw dedupe gate (`k4d`):** Colliding DP pairs enter the `640`-entry unpacked queue `qw`, are walked in lockstep via a `512`-slot timing wheel and `128` pair records to locate the exact merge `(z_e, z_o)`, mapped bijectively to `(a0, u)` (zero false merges), checked for `W[9] in F9` (`inF(w9, D9, T9)`) and `FIB_MASK[hi] != 0` (20 kept `FIB`s), deduplicated in an open-addressed `4,096`-slot table `k4d` admitting at most **`GATE = 3,072` distinct kept `F9` claws per window**, and dispatched to `k4_eval` (`k4q` + `_k4fin`). On the `3,072`nd distinct completed evaluation, `k4_eval` raises an output-lossless `GateFullStop` (since `k4d` rejects all later claws once full).
4. **Global driver `k4_drive`:** Executes at most `K4_BW = 7487349174746469926161` independent windows; before launching window `i`, checks `if sb + wb > GB_B or sc + wc > GB_C or sv + wv > GB_V or sh + wh > GB_H: return False` (`(wb, wc, wv, wh) = WMAX_CAP`), meters `dv += K4_DRV = 64` word-RAM ops per launched window, runs `A.run_window()` with hard cap `WMAX_CAP`, accumulates `(sb, sc, sv, sh) += (m.ob, m.oc, m.ov, m.oh)`, and halts immediately on `A.success`.
5. **Exact 4-counter primitive partition in `Mach` (`experiments/r39joint_k8_f9syn_k4.py:499-531`):** Every executed operation in `Attack` is metered directly into one of four disjoint counters priced strictly at published caps in `hashsmash-operation-gate-caps-v7.json` (zero floating point, zero integer multiply/divide, zero uncapped library calls; `s.rnd.getrandbits(32)` models genuine `independent-uniform-random256` draws at `0` gates and is conservatively charged `+18` `ov` ops per 16-word draw):
   - **`m.ob` (`old_word_ram_primitive_caps: xor256 = 256` gates/op):** Exclusively 256-bit `xor256` (`m.x`), `and256` (`m.a`), `or256` (`m.r`), and non-`OP_NOT` bit-sliced kernel gates (`k["n_bit"] = sum(op != OP_NOT)` in `iter1` and `stage2`). `not256` (`m.n`, `OP_NOT`), `move256` (`m.mv`), `load-immediate256`, and AST-verified compile-time constant `fixed-shift256`/`fixed-rotate256` (`m.fsl/fsr/frl/frr`) have published cap `0`. Zero adds, compares, branches, address adds, or variable shifts.
   - **`m.oc` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates/op):** Exclusively operations with published cap `<= 1,532`: `add-mod-2^256` (`m.ad`, 1,274), `subtract-mod-2^256` (`m.sb`, 1,274), `not-equal256` (`m.ne`, 511), `jz/jnz/jeq/jne/jge` (`+2` ops = `3,064 >= 1,021 + 1,532 = 2,553` for compare + conditional branch), 256-bit word-aligned array loads/stores `m.ld`/`m.st` on arrays budgeted at full 32 B/entry in `K4_MEM` (`tab`, `LA`, `qw`, `P_`, `R`, `sav`, `wh`, `rec`, `fs`: `+1` `add-mod-2^256` for base + word-index address calculation plus `0`-gate `one-word-load256`/`one-word-store256`), `k4q`/`_k4fin` register-bit conditional branches (`+2` per scalar bit test), `cap()` 4-counter guard evaluation (`+12` ops = `4 * (add + cmp + branch)`, plus `+4` on `CapStop`), `R[32..255]` zeroing in `ws()` (`+224`), `stage2` `rec/wh/fs` init (`+1,558`), and scalar loop/counter control (`add/sub/cmp/branch/bitwise/move` only). Zero variable shifts/rotates, zero sub-word packed loads, zero multiplies/divides, zero hashes.
   - **`m.ov` (`neutral_caps: K = 6,375` gates/op):** Every variable shift/rotate (`m.vsl`, `m.vsr`, `m.vrl`, `m.vrr`), all non-compression work in `Attack.ws()` (`s.rnd`, `consts`, `scr_cw9`, `k4_scr`, `make_kernels_syn` `gops = 575,000`, `tab`/`qw`/`LA` setup), all of `k4d()`, every sub-word packed lookup (`FIB_MASK[hi]` `+2` in `claw`, `K4_Q` `a3` unpack `+1` per element in `_k4fin`), `LM = (1 << nlanes) - 1` (`+34` in `k4q`), `d2m = (m16 >> (4*d1)) & 15` (`+1` in `_k4fin`), `_k4fin` bit extraction `y[b_] >> j` (`+130`), and full `kw`/`expand_w17`/`inF` verification (`+563`/`+560`).
   - **`m.oh` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates/compression):** Every literal 39-round SHA-256 compression executed online: `+1` per `compress(IV, blk)` in `ws()` (including every screened-out draw) and `+2` per `compress(cv, Wm) == compress(cv, k4_second(Wm))` in `_k4fin()`.
6. **Deterministic 4-tuple guard table & unconditional per-window caps (`WMAX_CAP = (160000000, 59000000, 7000000, 4000)`):** Every `cap(R)` call meters `+12` `oc` ops (`+4` `oc` ops on `CapStop`), asserts `(db, dc, dv, dh) <= gR` against the previous guard reserve, and `run_window()` asserts `(m.ob, m.oc, m.ov, m.oh) <= WMAX_CAP` upon exit. Across all `8,192` full windows (`25,165,824` claws): **`0` guard violations**, `max(d) = (41949, 45367, 37787, 19) << B_CLAW = (50000, 50000, 50000, 50)`:

| Guard | Location | Reserve `(ob, oc, ov, oh)` | Purpose / Deterministic Inter-Guard Envelope |
|---|---|---:|---|
| `G_WS` | `ws()` draw loop top | `(64, 128, 620000, 2)` | Covers 1 `M0` draw (`+18 ov`), `Compress_39` (`+1 oh`), `scr_cw9`/`k4_scr` (`<= 128`), or kernel build (`<= 575,000 ov`) |
| `G_WS_FIN` | `ws()` post-kernel setup | `(64, 1024, 720000, 0)` | Covers `R[32..255]` zeroing (`+224 oc`), `tab`/`qw`/`LA` setup, and initial `iter1` entry |
| `G_G8`, `G_G1`, `G_G7`, `G_G9` | `iter1` (`it % 16 == 0`), DP hit, `stage2` entry/exit | `(16000, 16000, 2000, 0)` | Covers up to 16 hit-free `iter1` steps (`~11,500 ob`, `~4,200 oc`) + DP hit / `stage2` transition |
| `G_G2` | `iter1` `cutscan` (`it % 512 == 0`) | `(40000, 40000, 10000, 0)` | Covers up to 256-lane `cutscan` re-seeding + next 16 `iter1` steps |
| `G_G6`, `G_GF_CONT` | `stage2` merge + `k4d` / post-`k4_eval` | `(16000, 16000, 68000, 0)` | Covers adversarial `4,096`-slot `k4d` probing (`<= 65,536 ov`) or first-call `k4d` table init (`16,412 ov`) |
| `G_G11`, `G_G13`, `G_G14` | `k4_eval` entry, survivor, class test | `(48000, 48000, 4000, 0)` | Covers full worst-case survivor-free 34-block `k4q` sweep (`<= 32,000 ob`, `<= 42,000 oc`, `<= 2,200 ov`) + `kw` check (`563 ov`) |
| `G_G15` | `_k4fin` mate verification | `(48000, 48000, 10000, 4)` | Covers mate `kw` (`560 ov`) + 2 literal 39-round compressions (`+2 oh`) + remaining `k4q` sweep |
| `G_G10`, `G_GF_LAST` | `run_window` exit / `GateFullStop` | `(32, 64, 32, 0)` / `(0, 32, 0, 0)` | Covers terminal cleanup and return |

### 4.3 Self-contained itemized memory audit across all phases (`K4_MEM = 1,040,513 B <= 2^20`, `memory_log2_bytes = 20.0`)
The attack executes in three disjoint memory phases: **Phase S** (one-time deterministic import/setup building `K4_Q`, `K4_FAM`, and `FIB_MASK` one family at a time, freeing builder structures before Phase G/W), **Phase G** (per-window `M0` compression and folded kernel generation, freeing generator graphs before Phase W), and **Phase W** (walk + stage-2 + `k4q`, the peak phase at **`K4_MEM = 1,040,513 B = 2^19.9888 <= 2^20`**, `8,063 B` headroom below `1 MiB`):

| Phase-W Resident / Walk-Phase Component | Size (bytes) |
|---|---:|
| Walk distinguished-point table (`19,456 x 32 B`; `116,736` 41-bit records) | `622,592` |
| Unpacked stage-2 pair queue `qw` (`640 x 32 B`) | `20,480` |
| Deduplicated 34-block prefix table `K4_FAM` (`34` blocks x `18` planes x `32 B`) | `19,584` |
| Register file (`256 x 32 B`) + lane array `LA` (`256 x 32 B`) | `16,384` |
| Unpacked stage-2 timing wheel (`512`), pair records (`128`), free stack (`128`), stage-1 save (`32`) (`800 x 32 B`) | `25,600` |
| `k4q` 256-bit scratch planes (`148 x 32 B`) + reg save (`104 x 32 B`) | `8,064` |
| Folded kernel images (`2 x 1,024 x 5 B` envelope; `<= 760` gates actual) | `10,240` |
| Walk instruction code census (`4,111 x 36 B`) | `147,996` |
| `k4` code census (`(2,592 + 128) x 36 B = 97,920 B`) + inlined constants (`4,448 B`) | `102,368` |
| `Tuple 124` `K4_Q` metadata (`64 x 16 B` + `2,048 x 4 B` `a3` words + `296 B` consts + `2,048 B` `FIB_MASK`) | `11,560` |
| `3,072`-claw dedupe table (`4,096 x 8 B` keys + `512 B` bitmap + `8,196 B` index/cursor) | `41,476` |
| Attack state scalars (`3,968`), counters (`616`), transient compression/output (`3,136`), module data (`3,889`) | `11,609` |
| Headroom reserve | `2,560` |
| **Total Phase-W Peak RAM (`K4_MEM`, asserted in `r39joint_k8_f9syn_k4.py`)** | **`1,040,513`** |

- **Phase S (`<= 589 KiB < K4_MEM < 2^20`):** `_k4build_all64()` processes one `FAM_LO22` family (`512` candidate classes = `64 B` mask) at a time, freeing `F[0..22]` (`<= 1,638 x 68 B = 111,384 B`) before the 18-bit DFS (`<= 49,792 B`) and freeing `trans[0..17]` (`<= 90,032 B`) before block transposition; together with `2,048` class records (`57,344 B`), family tables (`16,384 B`), and resident code/completed blocks (`<= 318 KB`), peak Phase-S RAM is `< 589 KiB` (`> 450 KiB` below `1 MiB`).
- **Phase G (`< 520 KiB < K4_MEM < 2^20`):** Per-window `M0` compression and folded kernel generator graphs (`~49 KiB`, no walk table allocated during Phase G) stay `< 520 KiB`.
- **Declared memory coordinate:** `memory_log2_bytes = 20.0`, giving `max(0, 20.0 - 20) = 0.0` memory penalty.

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 43`, `220 B` advice)
- **One-time runtime setup:** `_k4build_all64()` executes once deterministically using integer/bitmask operations (zero floating point, zero library hashes) and counts `_K4_BUILD_OPS`, giving `K4_SETUP = _K4_BUILD_OPS + 2^30 + 6,512 + 8,192 = 1,090,508,702 <= K4_SETUP_PRICED = 1,300,000,000` old word-RAM operations (asserted at import in `experiments/r39joint_k8_f9syn_k4.py` and charged in `gate-ledger.json` under `one_time_setup_word_ops` at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 43`):** Generating the `220 B` nonuniform advice consists of (1) the published ePrint 2026/1120 Table 23 39-round SFS collision pair (`160 B`, 93-pair local-collision campaign costing `93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` compressions, leaving `> 2^41.1` compressions of headroom inside `2^43`), and (2) exhaustive `k = 8` `Tuple 124` + 45-fibre algebraic search (`60 B`, `< 2^21` compressions, `<= 589 KiB` RAM). In `gate-ledger.json`, offline preprocessing is conservatively double-covered by **`2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions** (`N = 67,133` gates/compression, added to `GB_H` in `target_compressions`) **plus** `2,812 * 2^43 = 24,734,613,578,448,896` auxiliary word-RAM operations priced at `neutral_caps` `K = 6,375` (`offline_preprocessing_aux_word_ops`).

---

## 5. Fresh Empirical Panels (9-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

Every single one of the **nine** statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`) is measured on our **exact frozen algorithm** with a **9-way Bonferroni one-sided confidence bound (`alpha_i = 0.01 / 9 = 0.0011111`, `z_9 = 3.0588043564590861`, `>= 99%` joint FWER)**. The 4-counter C walk engine (`walk_engine_v4g.c`) was verified **100.000% bit-for-bit identical** to shipped `experiments/r39joint_k8_f9syn_k4.py` across 3 full screened `win = 2^25` windows (`seeds 9,050,001..9,050,003`: exact `(ob, oc, ov, oh) = (148799122, 55847712, 6435503, 969)`, `(148472863, 56159381, 6383132, 333)`, `(152306484, 57198448, 6540471, 162)`, exact `k4_gates`, `it`, `idc`, `cnt = 3,072`, and all `9,216` 4-tuple stamps `(rmax_b, rmax_c, rmax_v, rmax_h)`, `0`-op discrepancy).

### 5.1 Fresh 8,192-window 4-counter selection / held-out panel (`R_LB` and `MU_B, MU_C, MU_V, MU_H`)
- **Seeds:** `9,100,001..9,104,096` (`4,096` selection windows; `ws_sel_4096.bin` SHA-256 `b723b65b1ea7fee66edb36209698eb269702d1fc77e3e7012b9d69b75ed05e18`, `res_sel_4096.bin` SHA-256 `4d32ab4475e9594d9893d8c5ea05005f39a21007d3c6035f40567f7180243eef`) and `9,104,097..9,108,192` (`4,096` disjoint held-out windows; `ws_hold_4096.bin` SHA-256 `7c2162a2ba72683d9218c9914470346f888317c81c66ade229d0de98eb2e0f2b`, `res_hold_4096.bin` SHA-256 `db847c67a55d2c8ee59a720c85ee2f8c6cf90ea9e11bd49fdd902030d42fc667`).
- **Selection (`9,100,001..9,104,096`):** `4,096 / 4,096` saturated `gate = 3,072` (`0` guard failures), selection maxima `max(rmax) = (159723259, 58964061, 6974932, 3658)`. Under the strict selection-only rounding rule (`ceil(max / 10^6) * 10^6` for `ob, oc, ov`; `ceil(max / 10^3) * 10^3` for `oh`, zero peeking at held-out), the frozen 4-tuple cap is **`WMAX_CAP = (160000000, 59000000, 7000000, 4000)`**.
- **Disjoint held-out pricing (`9,104,097..9,108,192`, Appendix E.1 block SHA-256 `623fdbd2bac1ea485d0fa885d9d37a35ae818e1991d766be5a6bedd11ac2dd0a`):**
  - `4,096 / 4,096` windows saturated `3,072` claws uncapped (`0` guard failures); under frozen `WMAX_CAP`, **`4,094 / 4,096`** completed uncapped and the `2` capped windows (`9104245, 9106336`) retained `3,070` and `3,014` of `3,072` claws (`99.93%` and `98.11%`) and are conservatively charged at full `WMAX_CAP` on all 4 counters.
  - **Retention (`R_LB`):** Held-out fractional retention mean `0.99999523` (s.d. `0.00029518`), Bonferroni-9 Student-t LCB (`df = 4,095`) -> **`R_LB = 0.99998111`**.
  - **Per-counter Bonferroni-9 Student-t UCBs (plus `+16` margin on `oc` for window loop entry/exit):**
    - `ob` (`256` gates): mean `149708075.33`, s.d. `2973107.85` -> **`MU_B = 149850262`**
    - `oc` (`1,532` gates): mean `56474447.16`, s.d. `758452.35` -> **`MU_C = 56510736`**
    - `ov` (`6,375` gates): mean `6468147.40`, s.d. `100312.45` -> **`MU_V = 6472945`**
    - `oh` (`67,133` gates): mean `403.18`, s.d. `414.24` -> **`MU_H = 423`**

### 5.2 Extended `F8` entry & distinct-key panel (`EN_LB` and `MU_D`, Bonferroni-9)
From the first `2,048` disjoint held-out windows (`9,104,097..9,106,144`, `16` claws/window = `32,768` real held-out claws; Appendix E.2 block SHA-256 `cb51d2c12f8886d178df6b04595201d64b5ae43fb10df765f626d9e7c00bbaa4`; live `F8` density check also executed by organizer in `r39k4-window-small` trial 2 yielding `25 / 256` hits):
- **`F8`-entries/claw:** window mean `2,315,426.92` (s.d. `275,351.50`; exact `F8/TOT` ratio `0.07038727` vs exact theoretical `9 / 128 = 0.07031250`, agreeing to `0.106%`), Bonferroni-9 Student-t LCB (`df = 2,047`) -> **`EN_LB = 2296792.15`**.
- **`F8`-keys/claw:** window mean `1,700,695.15` (s.d. `187,934.55`), Bonferroni-9 Student-t UCB rounded up to nearest `1,000` -> **`MU_D = 1714000`**.

### 5.3 Exhaustive `2^32` 64-group row-19 mate proof, `16,384`-`w` 20-`FIB` `equal-G` co-hit panel, and cross-claw parity
1. **Exhaustive `2^32` 64-group row-19 mate exclusion (EXHAUSTIVE):**
   - Starting from the exact step-16/17 states `(BA[16..21], BE[16..21])` and `(CA[16..21], CE[16..21])`, let `P subset Z_{2^32}` be the set of round-18 words `W[18]` keeping the exact round-18 XOR state differences `(dA[22], dE[22]) = (0x40000000, 0)` AND admitting round-19 modular differences `dA[23] = 0` and `dE[23] in {+-2^19 +- 2^5}`. Exhaustive enumeration over all `2^32` words gives exact `|P| = 65,536` and difference set `D := (P - P) mod 2^32` of cardinality **`|D| = 9,427,275`**.
   - Two mates `(a2, a3)` and `(a2, b3)` sharing the same key `(a2, kappa)` on the same claw `(cv, a0, a1, u)` with `d := (b3 - a3) mod 2^32 != 0` keep `W[0..2]` and `W[10]` fixed while shifting `W[3]` by `+d` and `W[11]` by `-d`, shifting `W[18]` by `Delta(W[3], d) := (s0((W[3] + d) mod 2^32) - s0(W[3]) - d) mod 2^32`. Both mates stay on the trail through row 19 only if `W[3] in B_d := {w in Z_{2^32} : Delta(w, d) in D}`.
   - Exhaustive `2^32` enumeration across **all `230` distinct nonzero mate offsets** in all `64` groups proves: **`0` occurrences of `Delta(W[3], d) == 0`**, and exact pointwise worst-case mate sum across all `2,048` classes:
     `max_{a3} sum_{b3 != a3 in group} |B_{b3 - a3}| = 5,906,482` (attained at `gi = 0, a3 = 0x01d61437`),
     giving **`eps_mate = 5,906,482 / 2^32 = 1.375210e-3`** and **`eps_mate / 2 = 5,906,482 / 2^33 = 6.876050e-4`**.
2. **`16,384`-`w` 20-`FIB` `equal-G` co-hit panel (MEASURED, Appendix E.5 block SHA-256 `acf405b08603e6a0062e9eb7a8e77fc102f8e396f2a527f7fec54ef95da35253`):**
   - Across `16,384` i.i.d. `(fib, w)` draws distributed proportionally across all 20 kept `FIB`s (`92,755,738,015` key-trials; per-FIB table in Section 4.1 and Appendix E.5):
     - Pooled `E[N_k] = E[min(N_k, 3)] = 1.484892e-3` (`w`-weighted `1.306554e-3`), and the maximum single-FIB mean is `2.261275e-3` (`FIB = 0x28b7f117`), strictly below **`PI_BAR = 2.31e-3`** (`231 / 100,000`, so `PI_BAR / 2 = 231 / 200,000`).
     - Exact count with `N_k >= 4`: **`0 / 16,384`** draws (`0 / 92.76e9` key-trials, `max N_k = 3`). Exact Bonferroni-9 Clopper-Pearson upper bound (`alpha_i = 1 / 900`): `1 - (1 / 900)^(1 / 16384) = 4.15099e-4` -> **`Q4_UB = 4.16e-4`** (recomputed from Appendix E.5 in Appendix E.3; live distinct-key `equal-G` check in `r39k4-window-small` trial 3 yields `eqg_co = 0 / 512`, `eqg_uniq = 512`).
3. **Cross-claw row-19 survival parity (`H-cross-claw`, `EPS_KEY = 2^-7`):**
   - Across all 14 organizer-executable `r39-mate-01..14` runs (`157` verified 20-FIB colliding `cv` clusters x `32` virtual other-claw trials/hit = **`5,024` virtual cross-claw trials/arm**, real colliding `cv` vs uniform random `cv`, drawn from an independent size-proportional `(hi2, gi2)`): `xa18 = 2,516` vs `xu18 = 2,545` (ratio `0.9886`), **`xa20 = 0 / 5,024`**, **`xu20 = 0 / 5,024`** (alongside inherited `34f315ca` `0 / 79,744` `xa20` vs `~2^-18..2^-22` random-`cv` baseline, leaving `> 8` bits heuristic headroom even after a 32-mate union bound).
4. **Combined exact second-order overlap divisor (`DIV`):** With deterministic `ESW1_UB = 3,071` (`GATE - 1`), `MU_D = 1714000`, and `EPS_KEY = 2^-7`:
   $$\text{DIV} = \frac{5,906,482}{2^{33}} + \frac{231}{200,000} + \frac{416}{1,000,000} + \frac{3,071 \cdot 1714000}{2^{40}} = \frac{7565484827379}{1073741824000000} \approx 0.00704591.$$

### 5.4 Fresh 16,384-seed 5-carrier union SMC `p_tail` panel (Bonferroni-9)
We measure the rounds `18..38` full 39-round collision tail conditioned on a `W[17] == W17PUB` hit of a valid 20-`FIB` `Tuple 124` entry in `F8 x F9_dom x F10 x F11` (class `01`: `a0` even, `W[1]` odd) on **`16,384` contiguous independent seeds (`900,001..916,384`, `327,680` trials/seed/arm = `5,368,709,120` trials/arm)**, sampling `(W[10], W[11])` from the exact 20-`FIB` entry distribution and `W[9]` from the dominant branch `F9_dom` (`2,048` patterns):
- **Five disjoint carriers (`0` added production operations):** On every seed, the SMC importance-weighted estimator runs on five mutually disjoint differential carriers of the same message pair `(M1, M1')` differing only in their rows `18..23` XOR words:
  1. `acc`: the accepted ePrint 2026/1120 Table 21 carrier (`737,551` verified collisions, `184,007` class 01; class-01 mean `2^-74.449600`).
  2. `a18un`: `A[18]` XOR `0xc0000000`, `A[18][31] == 1` (`735,158` verified collisions, `183,381` class 01; class-01 mean `2^-79.924711`).
  3. `a18nn`: `A[18]` XOR `0xc0000000`, `A[18][31] == 0` (`732,450` verified collisions, `183,620` class 01; class-01 mean `2^-82.332665`).
  4. `e20v`: `E[20]` XOR `0x03030000` (`196,230` verified collisions, `49,189` class 01; class-01 mean `2^-81.251537`).
  5. `e20bv`: `E[20]` XOR `0x07010000` (`313,913` verified collisions, `78,138` class 01; class-01 mean `2^-80.258411`).
  *(Note: the 4-class total includes factor `4` relative to the unconditional per-parity class-01 density reported by the raw estimator; Appendix E.4 stores exact class-01 sufficient statistics.)*
- **Exact disjointness & zero production cost:** Every hit across all five arms is a verified full 39-round SHA-256 compression equality (`2,715,302` total hits, `678,335` class-01 hits = `24.982%`, `0` disjointness violations). Because `_k4fin` tests full 39-round compression equality `compress(cv, Wm) == compress(cv, k4_second(Wm))` with no row-18..23 filters on the production path, the production algorithm accepts collisions through all five carriers identically at **`0` additional gates**.
- **Priced Bonferroni-9 bound (`Appendix E.4` block SHA-256 `4dc0463736d48c10bafe09c4899896f6d874f7e0397ba1a70550310ed94cf283`):** Exact 16,384-seed union class-01 mean = **`2^-74.37438327`** (s.e. `0.00425` bits), Bonferroni-9 Student-t LCB (`df = 16,383`) = `2^-74.387419...` -> priced downward at 6 decimals as **`p_tail = 2^-74.387420`**.
- **Organizer live paired parity (`r39-mate-01..14`):** Across all 14 organizer-seeded runs (`1,146,880` trials/arm, bit-identical `l2` on `14/14` runs): **`157` verified 20-FIB + F9-biased SFS collisions vs `155` `PUB` collisions**, with **`0 / 93` `F8`-passing mates surviving row 19** (`1,244` total mates checked) and **`0 / 5,024` cross-claw `xa20` hits** (`xa18 = 2,516` vs `xu18 = 2,545`).

---

## 6. Probability Space, Second-Order Bonferroni Proof (`>= 0.39`), 4-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 4-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed 220 B advice, the algorithm's random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` (until `scr_cw9(Cw9)` and `k4_scr(cv) <= 20` pass) and independent uniform 256-lane walk starting states. The success event `E_succ` is that `k4_drive` finds at least one pair `(M0 || M1, M0 || M1')` with `M1 != M1'` and `Compress_39(cv, M1) == Compress_39(cv, M1')` before exhausting any of the 4 global budgets `(GB_B, GB_C, GB_V, GB_H)`.
- **Single-window second-order Bonferroni lower bound:** Let `Z_i` be the number of colliding `(claw, a2, a3)` triples evaluated in window `i` before `WMAX_CAP` or `GateFullStop`. Under `H1-stamp-gatefull`, `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i] \ge \mu_w := 3072 \cdot 0.99998111 \cdot 2296792.15 \cdot 2^{-32} \cdot 2^{-74.387420}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated triples in window `i` into (i) same claw, same key `(a2, kappa)` distinct mates `b3 != a3` (`<= eps_mate/2` by `H7-mate-row19`), (ii) same claw, distinct keys colliding on the same `W[17]` (`<= PI_BAR/2 + Q4_UB` by `H-equal-G-transfer`), and (iii) distinct claws (`<= 3,071` other claws x `MU_D` keys x `2^-32` x `EPS_KEY / 2` by `H5-w17-uniform` and `H-cross-claw`), the second-order Bonferroni inequality gives:
  $$P(Z_i \ge 1) \ge \mathbb{E}[Z_i] - \tfrac{1}{2} \mathbb{E}[Z_i(Z_i - 1)] \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{7565484827379}{1073741824000000}.$$
- **Independent-window amplification & 4-way Hoeffding union bound:** Across `K4_BW` independent windows (ignoring budget stops), `P(all K4_BW windows fail) <= (1 - mu_w(1 - DIV))^{K4_BW} <= exp(-K4_BW * mu_w * (1 - DIV))`. Setting `delta = 2^-40` (split evenly across the 4 independent bounded counters as `delta_k = 2^-42`, union `<= 4 * 2^-42 = 2^-40`) and
  $$\lambda = \frac{-\ln(0.61 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 7487349174746469926161,$$
  gives unconstrained collision probability `>= 0.39 + 2^-40`. For each counter `k in {0, 1, 2, 3}`, the capped window counts `X_{i,k} in [0, WMAX_CAP[k]]` are independent with population mean `<= MU[k]` (`H-global-cost-transfer`); Hoeffding's inequality gives `P(sum_{i=1}^{BW} X_{i,k} > HB_k) <= delta_k = 2^-42`, where
  `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^42) / 2))`.
  Adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` enforced in `k4_drive` (`if sb+wb>GB_B or sc+wc>GB_C or sv+wv>GB_V or sh+wh>GB_H: return False`) yields the four exact program-enforced global budgets:
  - **`GB_B = HB + WMAX_CAP[0] = 1121981235574063275875437105764 + 160000000 = 1121981235574063275875597105764`**
  - **`GB_C = HC + WMAX_CAP[1] = 423115612573393363041975923830 + 59000000 = 423115612573393363042034923830`**
  - **`GB_V = HV + WMAX_CAP[2] = 48465199406240206382791927965 + 7000000 = 48465199406240206382798927965`**
  - **`GB_H = HH + WMAX_CAP[3] = 3167148702238281125393369 + 4000 = 3167148702238281125397369`**
  By the 4-way union bound, with probability `>= 1 - 4 * 2^-42 = 1 - 2^-40`, all `K4_BW` windows execute without tripping any global halt, leaving overall ordinary-collision success probability `P(E_succ) >= (0.39 + 2^-40) - 2^-40 = 0.39`. On **every** execution path (including early exits, failed draws, and budget exhaustion), `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.cap` (zero sample scaling, zero subtractions, zero uncapped library calls):

| Ledger Item | Count Basis | Published Cap | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_bit256` | `program_enforced_limit` | `xor256 = 256` | `1121981235574063275875597105764` | `287227196306960198624152859075584` | `23.08%` |
| `online_ctrl_add256` | `program_enforced_limit` | `conditional-branch256 = 1,532` | `423115612573393363042034923830` | `648213118462438632180397503307560` | `52.08%` |
| `online_varshift_neutral` | `program_enforced_limit` | `K = 6,375` | `48465199406240206382798927965` | `308965646214781315690343165776875` | `24.82%` |
| `global_driver_overhead` | `program_enforced_limit` | `K = 6,375` | `479190347183774075274368` | `3054838463296559729874096000` | `0.0002%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `1300000000` | `8287500000000` | `< 10^-6` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `24734613578448896` | `157683161562611712000` | `< 10^-6` |
| `target_compressions` | exact sum (`GB_H + 2^43`) | `N(sha256-r39) = 67,133` | `3167148702247077218419577` | `212620193827953034904161462741` | `0.017%` |
| **Total `B` / `time_log2`** | **deterministic engine** | **`D(sha256-r39) = 59,073`** | — | **`1244621636016629079259377675430760`** | **`94.089123101993`** |

Itemized category justification:
- **Category `online_bit256` (`program_enforced_limit`, `old_word_ram_primitive_caps: xor256 = 256`):** exact count **`GB_B = 1121981235574063275875597105764`** 256-bit `XOR`/`AND`/`OR` operations (`m.ob`, enforced by `k4_drive` and `Attack.cap`).
- **Category `online_ctrl_add256` (`program_enforced_limit`, `old_word_ram_primitive_caps: conditional-branch256 = 1,532`):** exact count **`GB_C = 423115612573393363042034923830`** 256-bit add/sub/compare/branch/word-aligned-address-add/control operations (`m.oc`, enforced by `k4_drive` and `Attack.cap`).
- **Category `online_varshift_neutral` (`program_enforced_limit`, `neutral_caps: K = 6,375`):** exact count **`GB_V = 48465199406240206382798927965`** variable shifts/rotates, `ws()` non-compression ops, `k4d()`, sub-word packed loads (`FIB_MASK`, `K4_Q`), `LM = (1<<nlanes)-1`, `m16>>(4*d1)`, bit extraction, and `kw`/`expand_w17` (`m.ov`, enforced by `k4_drive` and `Attack.cap`).
- **Category `global_driver_overhead` (`program_enforced_limit`, `neutral_caps: K = 6,375`):** exact count **`(K4_BW + 1) * 64 = (7487349174746469926161 + 1) * 64 = 479190347183774075274368`** word-RAM operations, bounding all `<= K4_BW` iterations of `k4_drive` (`K4_DRV = 64` ops/window for 4-counter guard checks, loop control, dispatch, and accumulation) plus `+64` for final termination.
- **Category `one_time_setup_word_ops` (`worst_case`, `neutral_caps: K = 6,375`):** exact count **`K4_SETUP_PRICED = 1300000000`** word-RAM operations, bounding deterministic startup table construction (`K4_SETUP = 1090508702 <= 1300000000`, asserted at import).
- **Category `offline_preprocessing_aux_word_ops` (`worst_case`, `neutral_caps: K = 6,375`):** exact count **`2812 * 2^43 = 24734613578448896`** word-RAM operations, conservatively bounding all non-compression auxiliary bookkeeping/search in ePrint 2026/1120 Table 23 SFS generation and Tuple-124 selection.
- **Target compressions (`target_compressions`, `sha256-r39` numerator `N = 67,133`):** exact count **`GB_H + 2^43 = 3167148702238281125397369 + 8796093022208 = 3167148702247077218419577`** literal 39-round SHA-256 compressions, summing the program-enforced online compression budget `GB_H` (`m.oh` in `ws()` and `_k4fin()`) and the offline preprocessing budget `2^43`.
- **Exact gate-ledger totals (`D(sha256-r39) = 59,073`):**
  `B = 256*GB_B + 1532*GB_C + 6375*(GB_V + (K4_BW+1)*64 + 1300000000 + 2812*2^43) + 67133*(GB_H + 2^43) = 1244621636016629079259377675430760` Boolean gates,
  **`time_log2 = ceil_12(log2(B / 59073)) = 94.089123101993`** `canonical-complete-hash-equivalents` at `memory_log2_bytes = 20.0` (`K4_MEM = 1,040,513 B <= 2^20`, normalized score **`94.089123101993`**, **`-4.983333` full bits** below live frontier `34f315ca` at `99.072455903389`), `success_probability >= 0.39`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is strictly bounded: `ws()` halts after at most `DTRY = 32,768` draws or `CapStop`; `iter1` advances `it` monotonically and checks `G_G8` every 16 steps; `stage2` consumes at most `128` pair records per linked list and checks `G_G6` on every merge; `k4_eval` raises `GateFullStop` upon the `3,072`nd distinct completion; and every guard enforces `(m.ob, m.oc, m.ov, m.oh) <= WMAX_CAP`. The outer `k4_drive` loop executes at most `K4_BW` iterations and halts prior to any counter exceeding `(GB_B, GB_C, GB_V, GB_H)`. Upon collision, `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` differ on `M1[8..12]` (`K4_DL != 0`), have identical 128-byte length and shared FIPS 180-4 padding block `P_pad`, and yield identical 256-bit 39-round SHA-256 digests.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

Every non-proved premise is declared in `claim.json` with exact scope, organizer-executable experiment evidence, and honest limitations:
1. **`H1-stamp-gatefull` (score-critical):** Fresh 8,192-window 4-counter panel (`9,100,001..9,108,192`, `4,096` selection -> `WMAX_CAP = (160000000, 59000000, 7000000, 4000)`; `4,096` disjoint held-out: `4,094/4,096` uncapped, `0/8,192` guard violations, Bonferroni-9 Student-t fractional retention `R_LB = 0.99998111`, per-counter UCBs `MU = (149850262, 56510736, 6472945, 423)`) plus live organizer `r39k4-window-small`. *Limitation:* participant-run without cryptographic holdout nonce; finite sample supports but does not prove population transfer.
2. **`H2-entries` (score-critical):** Fresh 16,384-seed 5-carrier union SMC tail (`2,715,302` verified 39-round collisions, `678,335` class-01 hits, Bonferroni-9 LCB `p_tail = 2^-74.387420`) plus live organizer-executable `r39-mate-01..14` (`157` 20-FIB vs `155` PUB hits, `14/14` identical `l2`). *Limitation:* participant-run without nonce; SMC samples random recovered `cv` rather than screened walk `cv`s.
3. **`H3-advice-construction` (score-critical):** Same `220 B` advice budget and `preprocessing_log2 = 43` as `34f315ca`, with `FIB_CTR = 0x2837f117`, deduplicated 34-block `K4_FAM`, 64 groups, and 20 kept `FIB`s built deterministically at import (`r39-transplant-claw`) and live SFS collision synthesis in `r39-mate-01..14`. *Limitation:* ePrint 2026/1120 Table 23 SFS campaign was run externally by its authors and is charged at `2^43` compressions + `2812 * 2^43` aux ops.
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W17PUB` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws (`r39-transplant-claw`, `r39k4-window-small`). *Limitation:* heuristic uniformity/independence for rare deep-tail events.
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 230 mate offsets across all 64 groups gives `0` zero-`Delta` hits and exact pointwise `eps_mate/2 = 5,906,482 / 2^33`, plus live organizer mate tracing (`r39-mate-01..14`: `0 / 93` `F8`-passing mates past row 19 across `1,244` mates), relying on approximate `W[3]` uniformity conditioned on a full collision.
6. **`H-cross-claw` (score-critical):** Declared heuristic ceiling `EPS_KEY = 2^-7` on cross-claw rounds `18..19` survival (`D_cross = 3071 * 1714000 / 2^40`), supported by live organizer `r39-mate-01..14` (`5,024` virtual cross-claw trials/arm: `xa18 = 2,516` vs `xu18 = 2,545`, `xa20 = 0 / 5,024`, `xu20 = 0 / 5,024`) and inherited `34f315ca` `0 / 79,744` parity.
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of the four held-out Bonferroni-9 UCBs `MU = (149850262, 56510736, 6472945, 423)` into the 4-way Hoeffding hard-budget ledger (`delta_k = 2^-42`, union `<= 2^-40`), backed by live 4-counter metering and 4-tuple `_stamp` verification in `r39k4-window-small` and Appendix E.1/E.3.
8. **`H-EN-transfer` (score-critical):** Transfer of the 32,768-claw Bonferroni-9 bounds `EN_LB = 2296792.15` and `MU_D = 1714000` to fresh production claws (`F8/TOT = 0.07038727` vs `9/128`), backed by live `F8` density sampling in `r39k4-window-small` trial 2 (`25 / 256` hits), `r39-transplant-claw`, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `16,384`-`w` 20-`FIB` equal-G co-hit panel (`PI_BAR = 2.31e-3`, Bonferroni-9 `Q4_UB = 4.16e-4`, `0/16,384` `N_k >= 4`) to the production `w2b` offset distribution, backed by live distinct-key `equal-G` co-hit sampling in `r39k4-window-small` trial 3 (`eqg_co = 0 / 512`, `eqg_uniq = 512`) and Appendix E.5/E.3.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute the single plain-Python stdlib file `experiments/r39joint_k8_f9syn_k4.py` (`65503 B <= 65,536 B`, SHA-256 `ab458a88dda1aff5ea73363f9769c012d4dcf57d3b1b4f945539c43d558b01a5`) inside the organizer's isolated Docker container on `hashsmash-public-seed-v1` (reproducible across two fresh isolated runs; bounded executable-consistency KATs, not substituted for full-scale panels):
- **`r39-transplant-claw` (256 trials):** Trial 0 verifies the published 39-round SFS collision (`sfs_collision = 1`), deterministic import invariants (`groups = 64`, `classes = 2,048`, `blocks = 34`, `unique_pref = 8,320`, `kept_fibs = 20`, `k4_mem_bytes = 1,040,513`, `k4_pass_wc = 53,910`), exact 16-step two-message reconvergence on all `64/64` group samples (`sample_valid = sample_w9_ok = sample_trail = 64`), and `100%` planted `k4q` recovery (`planted_64 = 64`, `planted_20fib = 20`). Trials `1..255` verify `255/255` seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small` (trials `0..3`):** Bounded replays of packaged `Attack` (`win = 2^19` on trial 0, `2^18` on trials `1..3`) with all 4-tuple guards active:
  - Trial 0: `distinct_claws = 238`, `passed_f9 = 6`, `kept_f9 = 4`, `k4_lanes = 51,712`, `k4_surv = 1`, `(ob, oc, ov, oh) = (2796469, 836569, 1365711, 1)`, `gates = 10,703,994,530`, `k4_gates = 146,968,276`, `off_inv_ok = 1` (`k4 = False` bit-exact outside `k4_gates`), `screen_ok = 1` (`scr_cw9` + `k4_scr <= 20`), `planted_64 = 64`, `planted_20fib = 20`.
  - Trial 1: `distinct_claws = 54`, `passed_f9 = 3`, `kept_f9 = 2`, `(ob, oc, ov, oh) = (1399734, 404421, 1306842, 1)`, `stamp_claws = 2`, `stamp_kept = 2`, `stamp_ok = 1` (exact 4-tuple `_stamp` capped prefix replay).
  - Trial 2: `distinct_claws = 54`, `passed_f9 = 3`, `kept_f9 = 2`, `(ob, oc, ov, oh) = (1355087, 409222, 1307660, 1)`, live `F8` density check `f8_n = 256`, `f8_hits = 25`.
  - Trial 3: `distinct_claws = 60`, `passed_f9 = 1`, `kept_f9 = 1`, `(ob, oc, ov, oh) = (1343262, 405239, 1307824, 1)`, live distinct-key `equal-G` co-hit check `eqg_n = 512`, `eqg_uniq = 512`, `eqg_co = 0`.
- **`r39-mate-01..14` (14 organizer-seeded runs, `81,920` trials/arm/run = `1,146,880` trials/arm total):** Compares an exact DP-sampled 20-`FIB` + dominant-branch `F9`-biased group of `Tuple 124` (trial 0) against the paired `PUB` control (trial 1) on the exact same SMC carrier (`l2` identical on `14/14` runs). Reproducible KAT totals: **`157` verified full 39-round 20-FIB SFS collisions vs `155` `PUB` collisions**, **`0 / 93` `F8`-passing mates past row 19** (`1,244` mates checked), and **`0 / 5,024` cross-claw `xa20` hits** (`xa18 = 2,516` vs `xu18 = 2,545`, `xu20 = 0`).

---

## 8. Attribution and Lineage

Direct derivative of `34f315ca` (`mooselumph/hashsmash-pareto/sha256`, live `hashsmash-gate-tm-v2` frontier `99.072455903389` at `r = 39`, `Tuple 124` `k = 8` transplant, 4-family `k4q`, `S6uv` stamp/gate-full law, 5-carrier union tail, and global Hoeffding budget), building on ePrint 2026/1120 Tables 21 & 23 and the accepted `d3a46ae6` / `fa1a027e` / `beadcd27` lineage.

---

## Appendix E.1: Held-Out 4,096-Window 4-Counter Records (`9,104,097..9,108,192`, `WMAX = (160000000, 59000000, 7000000, 4000)`)

Eight held-out windows per line in sequential seed order `9,104,097..9,108,192`, formatted as `ob,oc,ov,oh[,ret]` where `,ret` is emitted only for the 2 capped windows (`9104245` with `3070`, `9106336` with `3014`) and `ret = 3072` for all 4,094 uncapped windows. Block SHA-256: `623fdbd2bac1ea485d0fa885d9d37a35ae818e1991d766be5a6bedd11ac2dd0a`:

```text holdout-4096-4c
150174966,56828122,6596143,155 147815219,55968817,6366150,52 148882518,56290998,6467604,822 148602788,56280874,6433151,70 151676821,57299663,6576116,1150 148036283,56764395,6529644,358 145364388,55189066,6304765,180 147050626,56169682,6421113,1229
151662175,57213936,6527826,1254 151181680,56805517,6466068,327 148418821,56814786,6397234,61 145787921,55315452,6302205,17 151470371,57408881,6555363,37 149976697,56380866,6452911,90 151569663,56330955,6416046,217 147351102,55037874,6293461,185
148036305,56791352,6573378,419 149437145,56689295,6463375,69 154666981,57327150,6586204,53 149346121,57232491,6520529,268 152393721,56335787,6440392,491 150396536,57419850,6571781,34 151621395,56837238,6474221,124 150074008,56365342,6476830,173
147916418,56290487,6443061,296 151131982,56949421,6554236,18 148532020,56382603,6442387,1030 149752278,56413389,6442942,255 144174686,55165560,6324499,57 152858728,57307365,6536086,273 147272780,55719551,6395805,277 151176759,56913413,6425689,97
152907391,57932389,6672639,938 149987702,56861294,6498807,473 147872615,55632134,6283003,110 148591039,56266025,6441944,274 149403726,55911464,6343626,162 148014458,56195036,6453986,414 149551376,56121107,6396470,548 148823603,56644880,6468679,107
151334626,56556525,6474992,226 151365644,57299973,6513918,331 146561953,56121938,6408334,35 150081977,56439503,6466418,402 149303562,56446714,6655400,3751 154716079,57850695,6564216,62 152620455,56833431,6489248,295 150696799,56675664,6564290,1032
143371753,55464385,6405515,195 148068078,56061462,6449402,191 150111563,56851452,6544578,463 149029551,56196100,6434031,138 149629914,56780141,6546056,691 152115562,56925033,6426698,44 153190913,57293165,6627240,268 148487428,56733122,6548189,824
150864743,56607877,6492854,37 150130149,56219510,6434374,692 150519103,56523403,6552747,353 152532444,57125401,6684610,709 150884967,57052185,6524049,437 152762706,57405633,6598621,67 151245607,56932266,6514773,124 152161193,57409253,6487624,526
148486479,56282587,6397722,596 152656896,57509504,6672656,283 151921276,57393567,6507163,142 152669487,57156973,6514513,357 148052763,55906180,6419776,192 148830627,56161120,6439692,663 148955469,56554414,6422253,9 146624574,56173663,6436429,786
149222314,56294749,6485662,868 151560524,56494764,6422579,29 151662907,57008968,6515895,148 147617423,55621819,6421256,392 148473334,56664330,6468534,158 148077434,56178908,6495590,173 153171925,57101381,6547967,344 149681137,57359626,6513506,5
148588429,56192997,6379824,357 146644796,56388287,6415037,126 150593011,56426842,6485635,83 153098089,56728164,6451172,287 150479247,55992829,6382327,98 147443666,55544451,6352834,142 149311578,56433548,6523005,70 147251006,55841047,6352921,624
150869835,56279159,6500170,648 150674982,57296838,6616149,178 151067448,56897125,6506923,18 148244050,56744073,6420343,447 150671537,56871637,6459752,449 148835981,56235331,6455091,174 152368409,57222460,6496354,302 150632524,56225881,6504643,386
148401281,56293445,6551135,2173 154423986,57670486,6547928,52 146110371,56393387,6424784,563 148510614,56374263,6471592,167 153316779,56773290,6459376,182 145545962,55886860,6331371,80 153689196,57523624,6621799,557 146972262,56828458,6470109,476
151279649,56627339,6491976,702 150425936,56816535,6519406,604 148351520,56165241,6434881,311 148376706,55900905,6408971,850 150803274,56468004,6470746,108 151315266,56691605,6501563,169 148314581,55240583,6298146,90 150624174,56582965,6485633,703
147852863,56173389,6507960,153 153159950,56569526,6553316,1588 148994425,56600669,6521651,799 148800454,56000664,6415780,127 145086882,56341797,6442195,12 145327582,56234770,6367514,486 155391911,57688729,6674039,638 149747167,56560311,6460550,425
149037210,56228800,6410852,20 149630893,55975392,6380227,17 154073811,57041937,6518746,594 147955684,55534236,6343443,442 144871179,55362478,6306787,56 149309196,56210923,6500755,1293 151247779,56481187,6430953,98 150168065,55920244,6463285,52
151944276,58129968,6673205,411 147046081,55492808,6345891,459 149965310,56547232,6442552,16 142337358,55504317,6403885,472 155937351,58222943,6661879,347 145736384,55888119,6396777,350 151483612,56893367,6528905,546 152688339,56694380,6468705,151
150468269,56347969,6488310,772 150475504,56637805,6514539,888 152168642,56678113,6426139,55 147895600,56630006,6464348,214 149655368,56167088,6349139,64 151209608,57160061,6527787,29 144013817,54738948,6329738,543 148582811,56215853,6444867,163
152933767,57614457,6566240,176 149164709,56139487,6468492,579 148817666,56412538,6431255,84 149376093,56041490,6455164,264 160000000,59000000,7000000,4000,3070 146178762,55642370,6369493,59 145015532,55875552,6417420,726 151002674,57042110,6488123,255
153183830,56125464,6403178,508 147530836,56202398,6495066,733 155329160,57494801,6615046,796 150625133,56320510,6530309,58 150242162,56357558,6393103,79 152578845,56965774,6474208,145 147547219,55441302,6363089,274 152299859,56893449,6481830,411
151907854,56841759,6490757,160 156429053,57901167,6617929,709 147052504,56340846,6399489,98 146537403,55504456,6351599,634 148534280,56065191,6454221,524 150106012,56498609,6393659,19 148189905,56115868,6401417,161 149379534,56189833,6403619,41
148629723,56434872,6505038,413 154060201,58032706,6656685,136 147468945,55561022,6433116,59 148478943,56318495,6416852,681 153443412,57722536,6543127,95 151381419,56752332,6519914,481 152650262,57502545,6632559,870 157056738,57736054,6561780,206
151954680,57993778,6693031,315 145054640,55248644,6359024,843 146538821,55524581,6351635,625 150092110,56626660,6440896,141 151755690,56851767,6440417,268 152373376,56614010,6431159,369 153283187,56714377,6559406,538 148294027,56021237,6572396,594
153931563,57987557,6616501,143 149798496,56337643,6543121,279 150781918,56610146,6441185,153 146719167,56399461,6466016,883 146994451,55648713,6404032,628 147488158,57044522,6469808,79 146387253,55923954,6478967,537 148285035,56498761,6411079,262
146929156,55789748,6386952,431 147577188,56283207,6384938,10 152778055,57669791,6581971,219 149082883,55730900,6367461,739 147143405,56393454,6438803,596 153903700,57644590,6602656,98 150818437,56728980,6462157,304 149457452,56494451,6458638,302
145848512,55394283,6408758,596 149008292,56254603,6381490,111 145405485,55568166,6376611,190 156403918,57863029,6602263,149 151596676,57135258,6503799,174 148756759,56417009,6380614,8 149418563,56350760,6485627,208 147760474,56258117,6515269,309
148179162,56369449,6447803,594 149373091,56706819,6540888,137 151079471,56293686,6370846,78 152306098,57202996,6643746,126 149202601,56485171,6485462,1017 152822055,57027459,6560244,517 149197968,56134376,6455174,1038 148493988,55956729,6512347,408
148745497,55682189,6435353,611 154579068,57596951,6484712,28 150276648,56242679,6475230,946 146552452,55819049,6332701,115 146898342,56719624,6508194,1320 148349573,55769673,6393728,175 145237327,55773986,6317555,39 148722435,56114165,6379910,183
149824410,56718814,6466229,517 150281998,57086574,6474840,588 148845989,56564518,6472470,379 149127239,56513616,6384509,109 152306030,56526169,6487387,95 149121321,56346453,6363357,188 151858721,56725468,6436913,206 148746487,56557595,6525062,926
148451974,55616035,6306779,119 145695222,55106748,6252483,136 153037856,57470792,6522689,55 146829675,56031758,6383559,63 149131406,57137550,6616128,71 146628170,55710628,6332501,147 150805232,56834350,6437361,79 152193090,57061024,6541605,28
148084291,56252719,6496641,811 147987978,56746613,6502105,639 149576061,56128292,6384822,222 150099054,56682348,6479525,541 157483560,58172214,6685162,595 153121928,57029159,6518940,84 152814809,57509040,6541801,157 151591259,57336171,6644840,378
150960519,56610148,6582443,638 148997797,56452530,6449684,159 149251568,56117972,6434350,264 146949217,55745580,6338840,29 151102144,57041646,6555682,40 146451927,55674966,6372494,486 146266925,56019658,6399894,401 151219942,57490096,6623907,395
149268301,56463597,6466178,842 149191899,56245229,6478862,759 150262625,56587915,6464794,159 149137351,56149029,6439117,19 141381212,55518717,6338205,233 146692510,55570368,6328753,7 149918600,56239841,6427203,200 153703891,56913661,6449081,94
150198821,56336684,6415059,8 152025243,56890908,6500273,246 150473454,56238463,6328788,16 157092022,57691794,6513173,50 149632390,56537118,6428962,352 145195352,55747859,6417902,1007 146614444,56030605,6431448,645 153567958,57519029,6625563,550
146913863,56972864,6560310,87 151831872,57642267,6687565,834 145848239,55601527,6363013,79 150753331,56253624,6436050,124 150534005,55977037,6397897,247 146334963,55691551,6325233,40 143287664,54849196,6231147,31 151251359,57199515,6558975,134
147682607,55744055,6389319,360 147837138,56427974,6512342,1130 154280435,57172605,6542824,35 148997021,55933265,6391859,136 156835401,58415255,6857949,711 151291360,56309454,6396454,236 144700846,55467417,6344687,85 149472260,55893777,6405938,138
152265693,58134169,6676562,1059 152243040,56748802,6471433,132 150726277,56831181,6450241,418 145214708,55610384,6302723,256 154914710,57905604,6644071,279 153530410,56427095,6409570,193 152925403,56921944,6556054,937 151575996,57440435,6535173,220
150894131,56554607,6473219,540 155249427,57266099,6526855,9 148461313,55533982,6363395,105 146023197,55573662,6372902,198 149219140,56446609,6457110,229 155051290,57403452,6586947,638 151095746,56880823,6499343,117 149230027,56831100,6511900,150
153118287,57508547,6514319,104 145661065,55206813,6360872,87 155253288,57529427,6584847,129 146335174,55600034,6423666,292 154453024,57100660,6526005,43 155900836,57597661,6678062,398 151032495,55938622,6388103,1217 149513550,55728290,6331925,24
150570132,56556667,6456056,648 152625371,56946426,6600127,694 153381615,57585711,6614553,582 150691989,56344001,6436604,47 151543239,56824491,6550914,257 151731968,57035903,6554791,264 144961008,55077038,6281493,216 155256388,57774602,6601208,635
151145842,57282421,6553460,281 147131332,55349789,6349147,857 149690869,56703169,6517953,395 150865575,56463833,6485576,119 152247744,57045844,6466652,80 151639689,56656520,6468871,118 148124149,55937704,6489343,62 150729706,57334431,6528171,100
151686880,56656993,6538896,405 150585998,56803371,6501232,222 153687371,57333701,6530795,329 151289566,56538246,6552147,287 150982379,56988495,6481162,362 150315875,57148809,6482557,145 153000166,56888762,6573420,1086 152382575,57041449,6587721,355
151277674,57898777,6606100,80 149302809,57113071,6512081,557 147533776,55713458,6369309,296 150085489,56569224,6552143,524 146956675,55585932,6282080,446 151252340,57052581,6670648,1534 149516899,56138288,6372727,212 151779219,57687294,6565787,955
148883137,56847404,6548156,990 147804429,56032456,6414913,573 147141717,55974197,6442494,1092 147454679,56167811,6377173,27 153286931,57550161,6559968,192 148429346,56235669,6345623,82 148139820,55741336,6454130,58 147651371,55326156,6375374,478
146945235,55606094,6322783,39 153081040,57267807,6531120,118 151828543,56550788,6537425,275 152032496,56460876,6431985,323 150740436,56937279,6541349,321 146195790,55044899,6286681,449 142109215,55019177,6424073,2195 149007394,56085982,6387302,388
149746176,56072382,6397939,100 149056728,56275772,6445426,147 147228561,55759238,6407950,483 146958246,55442584,6297208,128 151951727,57337029,6552108,130 144305009,55274673,6345232,947 146398550,55855645,6411721,439 154425407,57278685,6671966,407
153704244,57313165,6531557,135 146877993,55505866,6256914,62 148915589,57090045,6618146,870 152400438,57053607,6590525,1046 150446611,57023370,6616498,27 150263787,56943735,6436866,113 150982467,56323615,6494368,1048 152259976,57371090,6586513,462
152564681,57567497,6515057,140 144351423,55209195,6328724,17 143078603,55152125,6288083,65 151270880,56439433,6451461,619 145368000,56006681,6520659,123 150675396,57349324,6511207,595 151291004,56659919,6432869,17 149814803,56301975,6486537,71
153189838,56819035,6507121,1083 147902356,56840025,6515550,116 151783918,56578993,6427056,180 150726832,56414520,6388199,371 149406884,56492253,6483716,685 147819977,56060448,6392533,452 153283758,57006713,6559311,118 147494548,56415418,6443293,174
147921867,56255627,6470416,963 152980634,57956870,6648346,230 146497712,55183478,6301318,368 149348762,56311961,6449484,339 151749176,56644248,6485252,51 151066878,56222086,6431618,307 148722028,56342910,6441032,278 151254724,57532355,6606089,427
145264325,55031131,6262122,467 150075859,56804749,6539481,814 151244782,56553294,6486530,186 153942313,57144353,6659758,231 155052158,58265729,6564919,1 142961522,54707807,6335034,1043 143810928,54603536,6251113,713 150271604,57739567,6575858,30
150737061,56938588,6499370,26 145568786,55787903,6328199,273 151321201,56903662,6521716,36 150779873,56681504,6515453,853 150372577,56371376,6443391,57 150149563,56605362,6511032,33 153750912,57420607,6531320,552 147436595,56362757,6422667,523
150295777,56374477,6424273,160 150274083,57013660,6665913,905 154401041,57499293,6528035,34 147174672,56406911,6414560,400 150502869,56948366,6411061,7 147894051,56523770,6534545,1223 148637931,56626658,6542748,111 155374918,57691628,6612609,57
145462242,55309253,6303459,154 149114723,56932372,6526620,108 147203005,55647302,6406080,516 149041469,56063121,6329549,41 148432002,57182542,6530876,725 145895162,55706047,6385616,828 147544093,56269735,6361509,18 150821579,56493230,6478334,31
151310665,56537823,6485440,1043 154533430,58119730,6623913,415 155491366,58112159,6592725,11 147080345,55065562,6310819,38 147812896,55822895,6420157,757 152028599,57028332,6515337,25 152561764,56721615,6439757,158 151818478,57079043,6483162,158
150025316,56208764,6434269,326 154949253,57550503,6640261,204 150173325,56476932,6525194,237 148998791,56592812,6531875,573 148119389,56171237,6465774,246 154340277,57216103,6547637,594 148520469,56775090,6459490,155 149123556,55948284,6464283,791
143652648,55689025,6408155,777 147805131,56149469,6383253,88 146351438,55928291,6471427,865 151517428,57745684,6682487,1324 149444117,55850116,6369692,185 152036623,57382846,6593721,536 151382057,57241653,6556774,234 148448208,56481469,6510403,1188
147438880,55933685,6396995,202 149812044,55523086,6445747,889 151440819,56536883,6465073,187 149482285,56215849,6465445,862 150800246,56703938,6538546,1542 154057825,58132549,6673715,151 148851667,56803551,6559824,64 147174640,55593486,6345895,292
151383751,56575655,6484854,792 150369608,57132248,6550548,82 154651424,56868111,6526393,644 151483224,56389949,6479221,393 144192789,55005224,6269997,21 150618380,56242689,6481368,1682 153258371,57171216,6512880,69 147892976,55887371,6401136,400
152171030,57197297,6609570,981 145513129,55614475,6438439,231 154604214,58005145,6691610,131 152633630,57239954,6503785,158 151939168,57351697,6581352,241 141090914,53890641,6135956,54 151225320,56621048,6489088,352 152225221,56411572,6479742,630
153164726,57182622,6667506,448 149066585,56552214,6438981,140 148434414,56018322,6402197,56 146625022,57115037,6703591,2582 145922307,55723083,6331852,320 141796733,54568263,6242300,331 148492343,56103077,6376768,199 148224354,55742771,6403998,1111
147547508,55907250,6521480,706 152357526,57269464,6598314,323 149244004,56612294,6558371,365 146620439,56066884,6445249,12 150755303,56366152,6439933,393 145128322,55737609,6380544,133 152861644,57642727,6586282,872 150990372,56727967,6482552,101
149865802,56239153,6555849,786 146425848,55991680,6386505,46 149209470,56315197,6500892,1038 153610910,58200085,6687883,1401 150093641,56514739,6499534,637 149096488,55906906,6517981,626 152454898,57131925,6565529,467 152686066,57645077,6597974,106
147133629,55941124,6443340,241 153137354,57671771,6641638,44 143877634,55126947,6310613,526 149101583,55611234,6457710,1339 149537271,56140134,6406367,258 145699168,55187891,6234341,4 149772082,56819309,6404732,360 144431840,55341862,6364139,587
157080173,57810696,6632775,70 148196894,56213906,6404496,15 150326936,55895536,6400024,447 150670363,57186466,6529036,86 144747546,55365107,6333892,127 146923378,55563326,6375335,900 149116308,56043387,6384712,514 143604516,54504480,6227203,465
149357281,56259533,6504248,630 149396374,55990195,6486234,497 148893060,56722164,6457286,512 150768938,56463040,6425548,691 147333911,55284284,6345952,322 149779035,56472419,6418994,390 148455802,55817851,6487886,846 146994461,56065254,6406556,215
151085332,56040613,6332495,8 149120059,56351009,6442937,252 150192293,56855731,6511635,815 147769910,56278540,6438811,12 147379130,55671751,6348464,118 147090704,55778179,6448391,694 143308106,55131643,6312095,610 154835712,57106015,6506362,201
152931212,57324694,6581422,500 152919882,56834522,6499451,378 150997801,56368308,6370420,226 149598570,55562216,6285230,189 152612337,56755909,6509923,1031 147590242,57263963,6517234,9 149822956,56177216,6481370,1029 150081295,55964420,6408362,122
151854977,56461222,6493154,190 148776678,55657854,6354967,470 149179485,56499232,6458805,338 150122947,56674810,6524225,728 156502856,57868575,6589434,58 152885491,57259960,6589209,800 149579149,56570647,6473658,358 148221740,55873504,6403266,424
144610933,55567912,6389622,134 152860631,56869807,6508811,322 150059012,56107245,6356392,222 151673875,57271855,6526441,571 151683926,56448578,6408822,307 145713055,55747801,6330187,398 149332779,56362969,6566507,991 148559400,56246513,6420002,874
154156621,57542373,6542512,420 150650306,56821207,6623801,2831 146956394,56415519,6522659,1466 145065227,55974252,6468437,85 151972502,57001617,6514265,152 152029198,56614353,6425696,508 150776175,56863730,6432520,273 151269181,56546459,6430309,299
149702612,56252030,6439798,69 147748267,55849718,6345090,470 152074683,56466585,6445858,156 151364832,56735230,6574968,1415 152679670,57273599,6611083,175 147932659,55711241,6385402,761 153176709,56567174,6445448,5 150167198,56143386,6375639,224
149016529,55930892,6449097,53 147761494,56087573,6445278,1417 148245736,56551022,6612143,2179 150271370,56182068,6426104,8 149101500,56213012,6576407,588 155933059,57823166,6603279,142 150758255,57038593,6519101,131 145376927,55557582,6384422,454
152407564,57152170,6548352,220 144040341,55246023,6249143,122 148487734,57203747,6536579,1004 154435723,57884943,6671059,971 150329005,56563325,6456341,107 148687244,55895451,6440319,661 147730951,55712040,6335539,235 152310575,56885972,6474055,21
144942202,55496239,6394670,307 145429102,55151805,6263547,678 150547645,57359362,6572065,819 145011420,55998726,6434192,58 150563181,56839489,6415277,286 149593341,56600937,6391884,101 153355097,56797518,6540911,144 148512723,56150969,6312442,46
148119002,56051493,6446383,129 149976747,56271051,6430895,139 152521149,57278501,6512121,80 150715996,57216281,6608943,494 154399626,57585002,6637364,1367 151362269,56735875,6519172,878 149224080,56456908,6531006,712 150078570,56508151,6504728,164
147748582,55993415,6355527,20 145434634,54895552,6277557,235 147819576,56040647,6400494,1727 145843564,55786026,6377388,387 144338445,55914904,6422686,1625 148886462,55966628,6345566,308 150742533,56275434,6497249,965 151951294,56886200,6539533,505
151558220,57017865,6538938,776 146740913,56038448,6403175,410 149594890,56943399,6510512,210 150018536,56142650,6458871,167 143928459,55127220,6347099,1091 147013563,55155982,6289439,215 149010134,56326246,6453389,793 148818832,56294809,6511120,404
152207517,57188848,6468178,64 151142561,56431248,6483460,135 148267367,55907251,6447083,626 144957179,55554818,6429738,494 145596666,55736644,6362626,62 153330498,57545019,6604257,111 147714852,56084419,6482596,232 148598798,56308578,6451332,243
154493326,58000385,6578178,167 155124395,57276165,6506909,23 150571539,56532681,6512905,122 148171744,55916792,6400402,239 147773812,56007639,6418511,78 148256394,56178388,6372684,3 152004219,56777302,6494397,258 146475637,55984875,6414708,340
151859775,57111417,6540017,105 144605965,54860737,6295415,281 152716989,57045189,6672938,876 149745848,55966652,6363397,27 151251666,56979720,6507255,238 147983297,55735432,6312612,343 149203562,56714459,6469655,26 153030772,56756489,6499564,519
147433970,55635149,6394965,701 148765203,55940808,6317082,198 147843764,56148695,6402201,116 149323160,56551552,6463909,414 150494026,56091271,6490904,35 151342792,57153805,6555939,128 151183357,56797389,6424329,320 154562758,57723605,6615220,1278
154728852,57844046,6672564,2022 146483674,55297131,6290668,340 148252267,55535847,6322008,128 151232186,56407672,6436287,176 149611982,56350751,6493448,75 148315131,56861899,6454446,296 152478299,56994327,6586459,760 149056677,56819616,6479055,439
147460984,56026001,6441220,403 148058440,56175075,6528603,253 148362837,56171969,6380221,175 151019986,56592427,6454722,177 151365912,56766131,6497052,280 149029027,56878466,6483786,768 151469234,56553844,6475053,538 149561718,56539132,6400506,154
148037563,55876982,6448973,454 152147737,57151218,6447880,4 153001154,56768381,6520256,718 146946200,56126489,6447362,335 146184467,55591066,6301064,251 151892188,56499047,6440264,62 154155130,57282162,6541363,201 155881136,57877774,6578250,165
151185322,57707152,6623810,308 144441533,55506476,6401961,648 149364696,55867854,6450591,91 152299058,57360526,6571350,110 152400441,57410180,6561782,627 149540992,56475199,6414665,7 146701942,55804899,6411029,324 148873872,55896337,6349817,174
152537412,56817167,6476572,1133 151972092,56620424,6536726,828 150825017,57183038,6519712,570 155335684,57443991,6566957,309 152410154,57222473,6544355,12 150589832,56831958,6584946,1549 147510182,56339414,6440591,309 149746732,57141739,6581628,529
155207190,58665616,6769935,511 151780937,56911627,6584370,638 144247832,55393868,6322827,359 151030239,56876770,6530992,538 152550468,57367999,6514292,878 146658875,56184836,6418298,146 157289987,58268560,6579271,221 149578710,57273670,6514372,165
152683278,57083619,6626600,305 151211473,56826482,6600926,540 148341657,56502696,6484159,458 150504905,56493028,6582012,2377 150225396,57207539,6551622,685 146103018,55790637,6409294,650 152469779,57444590,6620435,269 149997396,57358753,6589671,28
151709255,57276482,6557750,485 150049037,56391441,6517408,365 148654136,57327059,6571681,517 148515312,55740187,6381920,223 150935298,57205360,6516395,438 143330413,55664625,6392111,328 153477009,57669792,6563128,352 148491506,56199941,6383517,224
150454108,56471615,6391936,26 155076252,57668939,6634163,1586 146370598,55707049,6375574,392 150907732,56268401,6474899,48 148433616,56651373,6429352,197 150102056,56387791,6404261,218 149238043,56007439,6509476,2128 141727963,54859938,6294888,158
151784568,57041844,6537652,317 148887152,56700381,6451250,12 151872195,56789561,6447385,209 153692559,57182670,6622259,178 153884396,57819013,6693706,314 156197677,58474924,6779625,1032 150378135,56865835,6521440,57 155875580,57636966,6590395,697
152408042,56685459,6505154,587 151163056,56518669,6524886,1239 146373349,55297044,6325180,239 151606138,56969236,6435824,101 147350402,56287132,6484338,379 151135610,56428501,6463958,153 150035360,56197142,6471381,374 145422133,55562512,6329648,324
149804771,56563210,6483413,487 146100479,55749101,6442836,898 143500484,54818188,6369760,451 152129194,57686727,6574655,175 150517343,56686234,6480421,136 151346265,57380001,6491623,497 147215428,55837541,6417153,86 147654751,55776431,6401022,110
150765566,55814210,6409290,136 146638098,55524794,6436185,261 153043001,57526698,6554552,119 148848146,56374635,6532707,1216 145502391,55058488,6371955,759 146136862,55504451,6391471,1330 146289041,55515379,6338450,948 150042572,56322636,6423410,102
147897402,55781348,6407218,415 148962026,56860449,6483400,642 149746484,56220030,6507052,839 148538008,56114983,6469164,1292 154735638,57632111,6645338,555 146063647,56521773,6625211,1987 145084153,55337727,6330316,309 147104490,56836167,6492769,348
143991812,55601500,6433963,867 146823359,56344439,6538597,45 154147233,56894469,6458993,136 142336994,54586537,6366163,1076 149966455,56558952,6481535,251 146501430,56053402,6413000,186 147329347,56252113,6518729,542 153650740,57503075,6668859,1099
146033431,55559772,6357659,440 151374759,57157131,6468524,137 150834829,57041910,6573874,887 146546943,55861077,6350813,122 152261674,57204902,6525632,327 147607048,55467972,6342342,885 149146059,56443587,6463581,181 149803769,56293490,6503245,1439
150109164,56627819,6419010,138 149006149,56077099,6441952,368 150367639,56753160,6506199,229 147866416,56087296,6394948,569 146355038,56068221,6508213,924 144954816,55901172,6368666,579 157633229,57886492,6707275,1623 152585345,56881469,6502982,184
145850337,55302873,6412242,459 154861189,57636998,6642658,182 148352042,55442209,6343282,204 154484777,57792973,6584371,390 147839121,55978810,6467914,451 147269535,55959862,6358902,98 147914819,56627211,6537159,335 149278911,56609934,6429295,301
152260021,56249613,6420574,540 149456667,56455908,6597113,347 146807900,56060062,6456170,159 149143934,56723979,6461146,216 153062545,56593502,6456118,770 146287012,55524701,6400841,421 141552517,55394339,6369310,384 151111546,56673746,6509309,485
152988787,57854485,6531360,192 151521881,56987309,6431887,154 148913555,56668644,6469269,233 149313368,55820025,6318073,144 147702160,55877700,6376633,445 149925343,57143853,6570295,16 151834087,56667777,6581081,868 147722398,56048385,6422708,551
146534050,55663675,6303181,118 154260991,57785705,6594870,265 151052560,56314910,6414271,476 151093969,56239723,6414130,267 151996253,56624920,6448727,143 147601323,55839100,6423141,123 149796040,56486683,6448580,375 153470032,57390538,6663380,938
148020245,55684441,6385079,773 147089411,55622221,6321831,121 152012952,56723312,6482176,14 154722712,57591568,6592649,16 152753760,56794982,6523589,215 151213454,56487990,6446935,251 150580197,56431085,6449556,133 145675342,55444891,6419113,554
152240427,56868575,6639554,1401 151069562,57084938,6515671,503 153638823,56806228,6526043,853 150245849,56560469,6489925,662 150752416,56780588,6498667,618 148404512,55900970,6485524,391 148793636,56674332,6449796,43 148274645,56681315,6637683,1022
149959009,56074455,6478422,1081 147291040,55773799,6355129,87 148374464,55814524,6326390,22 145162069,54990024,6305508,536 151107020,57169387,6565110,39 152443562,56278732,6487489,1506 153614255,57038465,6624911,626 147326299,56088347,6399190,176
154549955,57163456,6558716,975 146506506,55817124,6344462,136 151360164,56638531,6468964,178 150720769,56924698,6509687,472 151585856,56356452,6438420,108 149585032,56633233,6468601,11 149965327,56510257,6373141,71 149362422,56365190,6409609,146
147906587,56236231,6427025,8 148435022,55814500,6431929,694 147250398,56030981,6348949,52 149769748,56665529,6496328,239 147640435,56036752,6393088,293 154426873,58193384,6631716,16 151724368,56765570,6465716,318 149142541,57444002,6546772,226
148540334,56593205,6420265,54 152550530,57255572,6618121,380 146881579,56560793,6507694,329 146482810,55450325,6401432,522 147721887,56441773,6505837,746 153326445,57537660,6507032,39 149405780,56171890,6365421,289 148279295,56071105,6364240,122
145916090,55403429,6315027,64 153857599,57791771,6608690,340 148500759,55590010,6343332,57 150199489,56705361,6522627,23 151592046,56933236,6538256,562 149363501,56533459,6417066,274 152448524,57178413,6504103,790 149058310,56236415,6476783,888
150260377,56851868,6426200,71 153621733,57128075,6491325,118 153557021,57003562,6558372,245 148520628,55826888,6422505,359 148783748,55912651,6425864,48 154663517,57734478,6598256,625 147156270,57049656,6498490,38 148573053,56343591,6485239,556
152166571,56175870,6412603,197 153186305,57400816,6633865,365 150256507,56833450,6499088,75 148897130,56070602,6440379,683 142380074,54999785,6292930,586 151492553,56886782,6542937,174 146420038,56232515,6533463,485 149008663,56269309,6483321,164
146359959,55738919,6347818,1024 148353871,55944026,6374464,417 151323271,56702884,6501527,168 150262372,56025187,6444884,1030 148171245,55950423,6376202,246 149812253,56682520,6414188,567 151741154,56865135,6461751,225 151111095,57256925,6633854,243
150441734,56611036,6493003,161 147216614,55350717,6327937,358 148684172,56334550,6421670,270 146289031,55295183,6401819,1683 154176248,57143163,6532114,220 147678868,55979265,6438816,703 147377627,56436631,6520554,7 148520373,56338463,6484949,361
153589230,57270845,6611245,14 151742952,56828862,6531876,1364 148028158,56029727,6422484,425 150496831,57099002,6551801,270 151635953,56967302,6505710,85 153666780,57568116,6723622,136 146501846,55880996,6437591,69 149790693,56471880,6397234,396
149873744,56613474,6490017,661 150415063,56381386,6471007,172 155644071,57553863,6670755,888 151143610,57008594,6583956,165 148195252,55911813,6394905,205 145374033,55461340,6248905,122 151781136,57497860,6613306,16 149574293,56732745,6574977,689
147581568,56506021,6408396,153 150561288,56311661,6413897,8 152858091,56762075,6423837,140 152160622,56819499,6514700,149 154791290,56860257,6465431,7 150911470,57243075,6597767,522 150164838,56811984,6477950,49 150190296,56428013,6498516,710
153632540,57062530,6553153,367 150582790,56292125,6460919,212 148507497,55410873,6402820,235 149766820,56802728,6514532,167 150398925,56592001,6506666,511 147085117,56014681,6396065,231 149063920,56672140,6505806,688 147664636,56356842,6475024,446
147272647,55157627,6280343,643 152162735,56355385,6503796,412 148067204,56165795,6489498,970 149191881,56651467,6493714,1177 146088775,56103312,6434237,289 152209171,56729018,6557897,501 145884852,55080344,6281146,613 153050143,56489857,6458947,394
148884778,55972168,6426408,396 151324875,56721719,6398756,128 152460833,57388537,6584548,225 153837745,57798360,6691471,3 153093231,57000972,6433843,18 145638744,56213798,6376297,26 146932075,56192035,6434898,112 150954402,56464941,6458835,929
144859226,55695423,6374871,33 147059764,55667176,6320924,482 150474429,56782863,6584360,717 147339162,55959808,6446003,597 148678357,55471167,6373605,1256 148358859,55878246,6425519,1550 149316895,56048429,6428935,878 148827891,56544323,6491229,210
150319019,56789652,6470986,50 150843047,56755751,6419251,140 148263266,55650911,6420165,161 156130167,58158294,6751163,1026 145349892,55054856,6307571,260 149244194,55645888,6322166,191 148347427,56557154,6508323,81 149899885,56297111,6482001,195
151552353,56148964,6384035,62 150092525,55685907,6399360,9 147154626,56419839,6489941,1335 149979359,56521810,6393232,132 147990325,56078833,6416014,311 151125228,56921689,6473141,37 140731449,54825285,6274451,31 149316162,55768728,6369219,708
150374791,57246395,6555552,196 146542105,56297520,6406041,355 146642020,55454828,6364628,773 150139234,56525936,6446120,244 146866227,56277717,6492639,1074 146261263,55772978,6382516,377 151032581,57510823,6568158,73 151008460,56254238,6394262,628
147915283,56685779,6552210,146 150516470,56213930,6481349,151 150730700,57021976,6499127,380 151344073,57551573,6570000,322 144845720,54977427,6251362,224 151589835,56952517,6487296,519 144493402,55140593,6408291,1636 147158207,56608164,6442384,60
147038988,55664100,6369981,479 148190669,56638788,6446815,61 145653925,56025871,6436462,65 150822326,56630875,6480956,139 149707067,57000729,6500068,107 146552542,56245481,6395701,217 146591431,55708124,6409056,347 154246125,58006105,6660235,200
153863937,57781805,6560951,386 146881403,55837333,6414322,682 146191069,55855523,6431272,621 149015557,56631565,6552083,64 150791233,57250361,6559588,133 145987247,55308845,6325302,146 149609394,56839606,6520962,182 144234191,55406084,6364339,575
153711841,57246395,6554187,75 151153247,56516008,6423993,299 151107351,56212216,6436127,1189 146389265,55542469,6277020,105 147388801,55691495,6306210,224 154742922,57399738,6550598,135 146674726,55804877,6384048,272 147699915,56121001,6428718,349
148633138,56321598,6511734,549 150861602,56716505,6505095,193 154992443,57870771,6593747,208 146296471,55929987,6374663,42 154736707,58192227,6560835,104 153021529,57230769,6527835,365 153543090,57295219,6565888,220 147122181,56309210,6523697,155
146713181,55618250,6349216,70 147057685,56306256,6437684,155 149282401,56308654,6530592,346 145188964,55882516,6342685,41 146612528,55667087,6479989,669 148564163,55892458,6374489,116 148041406,55962137,6343952,296 152960746,56446158,6401915,32
148194073,56017866,6383850,614 148454377,55883399,6340603,534 150969121,57081871,6517347,506 149986446,56321361,6526548,537 147909322,56023388,6498016,1075 148891961,55885671,6406542,60 155659793,58204712,6638214,215 151165758,57456372,6621487,93
146193716,55908536,6439498,562 149319938,56546138,6498263,547 146268550,56044426,6517288,58 147765089,56804563,6506106,634 149843242,56249242,6507708,145 148328144,56626501,6513554,171 151322992,57353184,6539528,1611 151701128,57055458,6452691,10
151921269,56996453,6536133,931 147614309,55754195,6336062,110 143966856,55358271,6359350,206 148403537,56285959,6493461,254 151539504,57816014,6672013,676 149387673,56975961,6537738,26 147629415,55271016,6279935,235 148862979,56006149,6396688,607
150074971,57187624,6504963,220 148106545,56327465,6428920,31 150119280,56680896,6617404,1171 148173415,55809366,6289042,88 151980348,57192167,6757996,2514 147499042,55753870,6426498,860 145776715,55336880,6254530,243 150601847,56568741,6504178,214
149050234,56038288,6354564,373 146120366,55529454,6323973,146 150041713,56943133,6583597,339 151793036,56517661,6596872,576 147694881,56255519,6531825,797 152962535,57250391,6515883,45 155218670,58086892,6636932,16 152344185,56478927,6435974,640
147420541,56115657,6476967,505 151333934,56538292,6562498,1068 152623311,57228267,6509023,210 153707315,57387046,6572739,374 149444321,56633458,6515227,362 151023135,56334611,6381727,158 148515580,55742272,6347889,47 150693772,56542884,6514823,25
151609364,57134589,6469533,368 157302982,58000040,6596614,319 150681202,56334271,6447829,23 145096125,54693784,6241605,343 150535865,56762436,6508383,1062 148668368,57082387,6566670,412 155585757,57389811,6509886,118 147955476,56552919,6432156,426
149012340,56007505,6372514,39 151739296,56699620,6437886,39 147395455,55825844,6491045,979 143468108,55488693,6309979,500 149725309,56321899,6553747,978 148811688,56478769,6495308,563 156147877,57392307,6612686,739 150698162,56534472,6464766,249
147165452,55487414,6406149,62 150467709,56837028,6500688,163 146680571,55496112,6359090,414 146176748,55324107,6340105,185 145593956,55223626,6366327,271 145049267,55925639,6424853,1039 149234428,55503677,6368250,504 151150669,57251021,6545445,176
149950573,56409497,6476785,74 152648552,56847292,6503421,1372 146881606,55252781,6352513,456 145397832,55150464,6403685,538 146584290,55899912,6446942,173 151615408,56893169,6396886,13 150611263,55893382,6393319,11 153372668,57120375,6619100,35
153951550,57461163,6610797,1075 145824452,56402930,6482659,108 151676581,56880143,6502656,102 151121614,56578401,6466808,401 148649775,56378354,6440760,244 141557876,54810968,6150948,61 151478205,56473382,6471474,871 147854196,56105962,6480515,22
153046287,57478172,6534625,298 148167721,55960803,6418431,114 152994972,57186630,6535955,170 152579832,57068985,6467784,65 143900918,54312600,6212404,124 144353151,55221623,6334319,141 154139602,57576289,6563880,180 150037964,56819282,6477785,474
149323589,55490059,6359572,242 149586491,56411499,6537340,1319 147020321,54991505,6332997,219 151631671,57343587,6615788,1003 146557826,55459735,6317345,150 147339474,55596142,6395802,54 147095089,55457814,6485309,325 150539947,56367557,6486811,61
148768665,55451177,6313351,56 149771207,56306487,6447471,319 143782657,55692188,6288755,84 154761117,57616154,6660497,617 147071991,55587608,6358473,200 148514529,55722396,6335591,61 146690945,56146191,6417106,758 145022022,55534584,6368642,420
149607398,56209538,6519686,64 147750293,55808737,6447070,473 151914194,56698219,6449743,124 150818059,56411120,6477690,158 154373009,57499671,6544792,133 150550029,56509766,6403044,115 148787475,55870820,6369900,189 147358482,55605920,6386356,908
143367211,54836586,6369143,1251 145894437,55109621,6279209,188 144901155,55550466,6360330,436 146542226,54964134,6218034,113 151988759,57214745,6580521,422 149661376,56470566,6447181,307 148254018,56087758,6402991,11 144206932,55250451,6297641,378
150816447,56538472,6500264,996 148611776,56557437,6455556,232 147801847,55688100,6439825,1255 146130430,55440090,6320691,106 151225421,57110548,6546031,145 150286879,56494097,6466011,528 153269354,56779103,6569417,71 151403990,56774338,6599529,113
146595527,55413424,6371168,1105 149213214,56652659,6441632,352 149882599,56514788,6458228,78 149381056,55967688,6481003,1500 148359102,56142303,6475665,746 146383617,55550099,6328630,167 151159727,57344197,6608674,662 153851983,57515943,6637886,1013
145918930,55540796,6337770,312 148446167,56407103,6460106,450 147293704,55786820,6400901,89 150824202,57468836,6638502,828 148715445,56619155,6449541,603 148495853,55968869,6358853,28 151626810,56991915,6449979,47 149761700,56518039,6587226,1258
148984651,56896441,6528938,68 152936849,57213241,6516042,66 147306173,55629959,6440824,1823 148022488,55708946,6363984,143 149051728,56606358,6448185,300 152363440,57174148,6473949,167 142141493,54590393,6300680,195 154991856,57354613,6540488,222
148556146,56378909,6437441,811 148055479,56086862,6407593,328 151451105,56826096,6464566,88 147505886,56148742,6477357,1055 153934082,57594452,6567776,733 150530312,56552312,6397951,181 150268834,56508651,6464068,808 149392326,56387645,6456564,894
144169129,55128016,6321353,47 147128704,55747194,6439393,97 149793511,56302666,6456966,269 146489240,55920403,6395930,213 149463257,56163922,6464850,550 151936914,57371350,6567295,29 149750236,56849654,6442493,72 152693307,57140940,6587796,1068
154986704,57860951,6668985,893 152993395,57714596,6698624,253 152477104,56719699,6436635,308 150275485,55802217,6388453,348 149190795,55881646,6409963,737 149479589,56025653,6596627,1025 148601362,56021635,6435754,180 149696235,55796731,6390356,160
149667509,56360389,6537331,1933 151783683,56752124,6496431,65 151128826,56572628,6446369,290 150931451,57155477,6583701,853 147435826,56277803,6407609,140 149151442,56100105,6404514,181 149958112,56550184,6491027,236 147707690,56092081,6384722,36
152699776,56863560,6426596,95 151690295,57235157,6525450,48 151425812,56739752,6526507,196 146699038,55602448,6421633,667 151524397,56830042,6443326,10 148952542,55750342,6444366,223 150318640,56071972,6340263,79 147555419,56560567,6433009,62
153055329,56739835,6551072,1105 154537542,57754999,6652761,180 141687570,55321970,6362181,65 147167840,55995289,6439965,410 148956040,55897598,6351754,257 147994172,55601429,6404868,397 154709848,57441562,6519428,19 152470650,57032774,6533827,581
148491425,55634465,6266454,88 156854612,58135069,6718725,180 149636029,56296829,6490088,317 144869825,55704206,6407938,160 148106994,55930341,6436487,791 154894912,57848182,6674812,188 149395106,56377830,6416642,476 147527233,55641164,6299810,82
150572162,56692954,6495063,21 148750494,56230261,6419892,203 154713672,57721986,6700511,398 146604396,55751883,6372444,304 149090833,56021637,6403070,52 152389218,57002437,6534418,274 150284881,56443355,6504448,632 151247432,56918782,6464413,177
151089504,56601695,6451584,288 146844152,55601018,6346715,88 149756532,56492640,6495768,687 149054628,55741306,6462587,1702 156189363,57759003,6601042,355 149151176,55639216,6351643,146 150956254,57064309,6541892,91 150811040,57251284,6572970,262
147574757,55388290,6279585,5 145904290,55824853,6386645,292 148561172,55770142,6418039,152 155218083,57951067,6638144,37 150699421,56052403,6465374,393 147178404,55309820,6458172,2222 149647872,56766864,6448011,606 145972014,56420305,6475874,880
154968447,57345443,6574372,37 149291790,55884308,6447376,1005 154568412,57508188,6500827,74 148546832,55363381,6323577,154 151667985,57205732,6575140,35 150487625,56566879,6488237,309 146916111,55799852,6412949,787 150576395,56714344,6495813,109
147004244,55629751,6356302,11 153310652,57434617,6594168,82 146136952,56455775,6457057,404 145216667,55619364,6339526,279 150339034,56647954,6520629,100 146457382,55024465,6293858,164 152056902,56647928,6436388,225 149461579,56142545,6470981,195
153349946,57447106,6563791,279 151333286,57511433,6640621,1515 150495861,56355165,6519294,1408 149066499,56045299,6357433,87 146260896,56017113,6475075,727 147673981,56398907,6525241,155 145151033,55416769,6337140,640 146369631,55547801,6382010,318
151561081,56782682,6500725,156 150590250,55998807,6436633,191 145840851,55974365,6349607,19 149516220,56469417,6447310,137 146605714,55464042,6465435,816 143844358,54819138,6269339,198 145254583,55634638,6413642,179 150631878,56810228,6446866,209
146707514,55710997,6462970,378 151243408,56462645,6512899,206 147186372,56197096,6442451,112 150705483,56836399,6510038,853 147203217,55673981,6336756,467 151042324,56633996,6483847,373 148816419,56333193,6420984,115 149445055,56427817,6414001,107
150881520,56447097,6426097,165 154735433,57570017,6670658,13 152106734,57165257,6496315,70 152441459,56752063,6534877,457 146336819,55836441,6552911,2085 151281464,56702654,6458570,378 144368288,56077783,6455516,381 152063472,57567188,6590708,110
153802756,57216737,6512799,94 148637358,56867334,6491014,243 149174676,56306455,6466423,398 148225977,56181030,6413726,173 148917036,55928928,6420728,984 146384162,55223167,6316980,15 147439155,55638658,6349633,155 142013483,54733798,6335228,553
149355029,56174221,6452167,176 153657638,57276328,6587082,40 150477729,56777408,6476431,392 147396575,55684592,6336257,981 150348482,55915566,6470210,484 150941101,56608810,6432805,395 147051906,56480361,6494307,842 147100242,56248532,6485426,357
147604775,56098053,6418977,225 146791154,55927329,6432261,706 148853446,56384495,6453377,229 147857793,56331053,6492825,534 148193564,55900131,6412269,244 149491733,56273871,6406890,424 148906690,56575812,6463324,740 143388940,54475651,6235843,70
147886927,56317978,6494292,186 143772187,55702260,6354283,512 149425358,56273268,6433905,5 155318868,57837571,6642550,648 149763539,56160541,6417210,39 148875437,56437930,6434552,165 150159749,56624162,6457210,106 149667705,56616776,6549172,1137
149490703,56413960,6407611,228 149147015,56621616,6505819,965 148101628,56062516,6435127,543 149296953,56531418,6414676,238 154255089,57470411,6526846,14 152721519,56940669,6525422,59 151171299,57317122,6501597,282 144687821,55341293,6348023,732
151722599,57253384,6547269,527 152449491,57019421,6501764,106 144377780,55471567,6380629,62 143538508,54415769,6204937,26 153784429,57157399,6589837,76 150927018,56520856,6407318,238 153136934,57341588,6618866,369 155613342,58020504,6698455,17
146257691,55971544,6369636,127 155208453,58199793,6677396,36 150668530,56465733,6527850,76 145803548,55693029,6438505,267 148732713,55924933,6367644,481 147478961,55830961,6374230,417 157346759,58206701,6718280,1485 145369842,56577662,6504877,24
155926569,57707775,6683557,879 149159848,56981294,6507120,165 146303694,55669408,6433319,311 144082576,55075362,6305193,223 147749025,55785254,6351134,32 155985178,57695069,6736990,1385 150689618,56934808,6574303,912 156395904,58118103,6622933,90
150474529,56362519,6447927,13 152841573,57015239,6519693,79 148850323,56041744,6361275,408 151694380,56193385,6358601,618 149112695,56064802,6338538,172 146455641,55330761,6389076,639 150576996,57386964,6588421,321 155860167,58502620,6715004,1077
154207052,58099817,6793049,712 149716149,55882271,6398671,104 151412081,57205320,6570808,668 151631518,57215278,6590406,6 149253135,56743127,6432880,306 150447826,56547457,6462850,200 153762326,57424358,6499202,1 152333013,57556158,6571578,13
152361238,57544790,6630552,107 153885763,57293223,6495933,423 145775172,55109546,6285576,1135 148732680,55892894,6406008,522 153743408,57468776,6460849,135 151204081,56443147,6591477,1573 147562461,56610310,6441956,14 145479655,56007970,6345504,38
150337643,57006776,6589378,1748 157713149,58453098,6677797,397 151416640,56844149,6501932,489 148127518,56015904,6434593,257 153941514,57320793,6586222,527 149172649,56474415,6419278,7 154014143,57295469,6560318,169 144592458,55323148,6282938,83
147482443,55182733,6314561,353 150515769,56438493,6475504,302 148176514,56339988,6450143,578 156406501,57812113,6682101,1499 154154562,57707680,6595724,278 152642675,57424412,6631873,1497 150687952,57450540,6605245,357 154973618,57771950,6556698,156
152399083,56624483,6440215,48 149246843,55755819,6467613,225 147721610,55840966,6392303,947 149130187,56664685,6433529,270 149597046,56153554,6385472,14 151303106,56475813,6497325,610 154292286,57738523,6670008,299 152609518,57086326,6534716,339
148726020,56108702,6425542,1190 144737852,55899077,6454823,340 149005005,56482222,6443399,509 146645353,55156342,6292471,237 147393840,56237640,6445653,666 148996901,56205887,6394649,64 150015579,56686830,6446922,12 150341697,57095262,6546847,52
143160586,54555246,6131542,128 153842123,57709660,6735915,1317 158396009,58765387,6839918,2280 154636406,57421562,6617558,461 146242113,55991654,6438260,357 152564016,56564523,6462777,473 152730762,56385657,6426069,89 145555182,55825419,6456516,1195
151726793,56889873,6493948,514 153637411,56985540,6566462,709 151792965,57567004,6517212,188 151227588,56848555,6470412,241 155687863,58184093,6659719,206 144630587,54992822,6284773,422 153002061,57294605,6463284,5 151453193,57443772,6636719,79
148430634,55885326,6377385,420 145584647,54945504,6364831,546 147807044,56184913,6433885,431 149343790,56433786,6443153,435 147812934,56142981,6439607,141 150332254,56114668,6357935,360 153707213,57706394,6609983,502 146226759,55755438,6421514,900
149677456,56700574,6558058,29 149657456,55784942,6405128,656 144553343,54320699,6197500,26 153676618,56886882,6548194,2328 145221385,56209999,6459296,333 153197734,57230147,6516223,488 144498518,55537740,6268710,15 149869297,56179467,6439490,574
150723657,57294101,6663129,1386 148841625,56032276,6492266,1202 149842901,55921793,6403271,218 151196480,57124642,6488929,56 149002228,57067267,6498764,144 149945130,56591012,6438125,152 149909043,56385465,6429755,280 149258570,55940415,6387550,546
150592652,57170204,6525161,42 149133442,56311974,6416902,206 152067789,57928661,6632305,650 149955862,56514565,6448297,340 152225747,56765349,6510054,459 149723115,56223350,6376373,98 149031219,56335134,6403178,728 144928033,54632216,6274807,270
150693048,56796306,6426530,153 147345196,55382414,6367639,282 148221766,55835365,6407011,71 146843073,55560644,6330111,207 150276306,56689448,6404947,141 150000380,56739713,6568448,394 150736984,56150161,6484228,153 150697484,56240455,6475788,586
148531063,56011599,6483161,823 150618668,56545793,6473980,42 152078174,57229830,6554067,44 146973261,56077250,6472380,362 148653528,56100066,6386129,176 150461373,57011758,6445710,199 149435033,56129324,6348691,119 150060757,56143608,6419422,80
150181690,56711492,6535665,594 145519194,55225184,6341092,322 153485484,57377444,6612963,237 145389093,55346977,6381878,281 151564137,55916872,6395888,37 150289223,56588585,6511316,352 152100043,56847819,6608984,279 146467709,56303854,6440977,271
149080550,56429212,6403620,506 151635845,57100510,6472156,238 148936630,56324665,6427712,18 145059818,55334734,6291930,532 147989430,55823758,6402386,39 146106795,55803969,6448288,857 155830866,57469308,6542545,108 150485109,56647094,6457929,503
149270238,57119987,6489336,408 150655100,56815770,6432615,128 158187186,58836803,6832980,1402 145809933,55407582,6320069,596 148293070,56024362,6396187,301 151235694,56964088,6536228,940 150160662,56567943,6384471,33 146265385,56535711,6494679,164
154172030,57565640,6573546,575 149569005,56330760,6422102,89 147624648,56144232,6438061,332 154747728,57277194,6596308,75 147971055,55968202,6352830,93 150892712,56723814,6417739,261 149327828,56938457,6669231,2007 148738992,56119343,6493850,546
146643290,55267200,6287331,80 149763005,56548220,6459301,585 152257535,56495689,6639363,2524 155167246,57757979,6631527,742 153636309,57142336,6487816,181 154233709,57401110,6598099,105 145852423,55070828,6362486,869 154258004,57472035,6503461,308
150420244,56839091,6571545,743 149785279,56505434,6447408,10 149417858,56228019,6444679,25 148676133,55862392,6341571,44 152282231,57375305,6600456,198 149433393,56362531,6462310,242 150638550,56740452,6509002,426 153504755,57250781,6527699,414
154057791,57226121,6540620,188 152770837,56445956,6478584,282 154401702,57117046,6694302,1032 146033639,56053567,6507493,229 150229670,56543996,6448508,71 147341962,55159752,6309376,758 147489411,55953098,6348278,39 154090706,57793442,6676676,508
149438232,56410609,6417737,294 151767588,56994235,6556092,789 151211265,56456794,6523529,1184 154861758,57552052,6575114,187 149638795,56267889,6375999,840 149356484,56321630,6511295,201 151322734,56455301,6516614,423 148335663,55482403,6268800,53
150952782,57265051,6662941,995 145543943,56002074,6510371,584 149067889,56516460,6464964,690 148159270,56244924,6472461,265 151928562,57550556,6662056,415 148364944,56801756,6497734,602 150967910,57148993,6463562,147 146018819,55902683,6372823,474
150686713,56344274,6344412,116 146661239,55586336,6365274,50 150532614,56463017,6453339,22 148410391,56280426,6356328,124 144084814,55564653,6395000,1553 151159164,56428074,6433224,46 152902250,57042288,6500888,173 150265756,56225840,6441269,996
147838907,55733645,6458967,74 149989786,56178202,6457113,91 152256731,57544240,6569560,1428 153940015,57285757,6551950,91 156763559,57769516,6649521,482 151346513,57034568,6605805,1848 152523112,57450691,6578966,24 150598681,57047200,6470627,27
147775499,56258569,6549246,2336 147308597,55434446,6374923,24 145200978,55347219,6346768,342 148464519,55536881,6336332,47 152804313,57038610,6549460,70 143184632,55802931,6423350,1059 144912197,55813200,6404292,110 150169149,56056141,6384432,699
149201473,56807494,6466972,212 153507221,56848346,6492263,667 153672472,57936042,6559694,84 151934416,56984710,6585094,709 154214660,57287641,6563207,147 154159099,57546706,6563103,61 145990814,55368973,6342987,131 149001448,56304200,6482208,184
153064348,57495287,6501535,81 145023966,56075882,6329712,170 151669583,56394533,6475963,134 151437412,57471424,6477313,9 146317114,56436179,6457860,322 142628753,55308448,6298796,605 148889922,56358575,6486424,166 156161517,57844058,6694825,1078
145742526,55678947,6290425,25 150945874,56947681,6490822,902 152132985,57305882,6539982,10 154268089,58378806,6659300,521 146833715,55500619,6284397,90 149971588,56500021,6468349,448 148426126,56054403,6438666,502 143843502,55429720,6384203,312
150739131,56444775,6502412,159 151283916,56478340,6473254,54 153342243,57490378,6528658,208 149890099,57402513,6544506,318 148012606,55651626,6289417,98 150119101,56827230,6587662,1499 148130150,56295375,6403435,262 154009767,56680112,6414898,290
148233561,56125789,6392798,219 148464986,56271805,6437153,316 153406558,56651821,6576965,2318 148299106,55998524,6432648,362 147269235,55681618,6324535,12 151856327,57541331,6580935,45 147875558,56335655,6475832,253 150321582,57639844,6621063,828
143719370,54947104,6286047,130 147737303,56040225,6411640,661 152611828,57170253,6511824,95 150979663,56441696,6404941,167 152664008,57080338,6536573,223 154066866,57902253,6653906,895 150695553,56389873,6404095,293 151983029,57099254,6482649,160
147247512,55322939,6324813,211 148227166,55736883,6447408,260 147769096,55544448,6354015,682 151595662,57403078,6524439,120 149223330,56532776,6448670,1159 150183313,57212452,6442343,82 148328563,55530601,6397439,907 151525606,57225009,6479125,317
145602240,54965278,6243465,415 147910208,56418002,6503233,849 147312240,56135702,6298803,39 149274413,56587406,6431015,567 147966883,55791831,6481149,180 155827929,57896703,6629020,205 148994385,55741358,6386320,209 145978398,55396355,6343776,203
148651824,55896315,6372742,195 149311937,56178750,6403310,90 147709207,56015348,6443586,1350 150829972,56479061,6491508,349 146085140,56129211,6405385,343 155077198,57667202,6552764,62 157541530,58425910,6838279,781 146830320,55521134,6356766,369
146626492,56162731,6371932,101 143577768,55560287,6467780,466 150422888,56951682,6521780,280 149650857,56214090,6460912,203 146804015,55061787,6324045,295 150468642,56445887,6432279,117 148877673,55829747,6416488,798 148663365,56439921,6489520,1711
151963580,57411115,6573168,25 151324278,57103560,6612355,240 148678928,55683221,6397752,81 152508788,57302608,6572724,178 148860838,56586304,6493155,75 147789886,56005031,6369986,38 149567247,56570549,6430999,214 145657638,55839074,6432224,162
147258012,56127373,6408944,393 145914843,55844620,6400630,363 147352524,56248278,6493116,39 152921377,56346579,6417236,48 151972011,57320759,6662299,553 148231638,56235765,6439720,89 145145618,55099480,6376024,63 146609401,54929555,6260602,250
154222975,58039338,6592876,704 152142712,57714820,6555724,99 150283539,56598698,6467491,472 147510559,55260298,6284792,95 152584378,57052085,6575976,391 147895743,56018424,6378267,6 148574168,55852027,6404447,554 147493654,55742925,6430245,27
142856386,55429876,6433146,760 150473918,55961253,6367321,236 149219986,56611277,6522142,41 149794141,57211902,6515613,7 147777710,55880329,6424003,454 147945836,55827066,6490844,220 149696458,56391536,6456546,213 150109937,56540660,6543720,925
149600147,56657590,6453600,307 152514753,56685682,6512757,268 150488588,56787228,6450917,10 148166935,55312512,6309897,15 148194457,56150386,6352077,242 154904540,57362210,6576768,47 148597618,55879263,6492183,1464 149246897,56404572,6496123,1034
146547079,55673961,6359994,842 145901111,56047569,6362758,322 150302734,57439322,6556700,103 152169884,57187211,6541739,269 149214172,56162260,6466915,444 150035417,56870923,6505606,148 150655864,56296964,6506657,564 148976229,56176868,6389095,187
150291794,56663005,6479928,193 150394615,56378769,6441571,282 151672639,57359023,6588805,547 154965226,57461662,6640487,924 152555947,56925184,6547951,879 152090309,56576211,6475474,305 144628039,55328261,6364773,433 151042309,57172584,6424312,2
149608131,56497719,6468500,1516 147291752,55609601,6467025,535 149901830,56706929,6431301,159 153975968,57669710,6507716,67 151856584,57046058,6492572,540 145729826,54990554,6261350,43 153802089,57800856,6634599,319 151817501,56959274,6483218,88
151672445,56997226,6525208,11 141631429,55389958,6303450,642 150007316,56468844,6432221,19 152782455,57265331,6672282,2384 151794915,56357255,6503856,312 154668523,57593890,6523604,318 147787505,56066750,6434120,228 149755727,56492673,6460732,182
149498829,56406160,6471216,636 148024171,55895326,6478162,638 149555037,56480164,6445676,62 149407766,56540477,6400982,170 151732444,56593261,6503579,806 151282056,56108559,6422650,16 155300060,57816733,6605662,344 150569753,56813608,6571614,943
154243429,57600434,6607798,800 155105887,57877273,6601132,240 149967329,56772716,6451078,9 154045269,57567085,6603600,657 149656939,56766966,6476304,27 149897665,56461422,6514684,522 150498316,56494295,6427271,680 154491222,57736897,6603521,164
146762325,56641060,6486391,64 147366616,56437533,6490121,200 150604779,56387358,6448967,576 150007032,56778415,6518697,325 152247172,56933065,6629152,870 147583302,56476888,6475011,271 146375734,55182511,6278347,121 147698881,55992869,6333432,230
151536474,57064597,6551445,255 146954831,56558808,6487274,62 149189968,56430109,6390288,31 153782064,57365090,6582192,336 151352584,56767186,6462222,666 155853659,57486841,6546018,9 150360286,56596875,6553061,281 151756245,56484182,6533154,960
150608914,57556491,6639462,606 154280157,58259326,6643476,280 149201484,57091271,6497683,1217 149954540,56830808,6630992,1797 151917190,57574776,6583988,243 150053313,56393120,6481434,252 148047715,55677765,6437688,111 150636857,56500446,6454523,293
151865142,57393831,6534745,139 146102905,55539342,6384679,735 148708974,56290672,6437567,390 154705851,57490493,6597795,305 149181496,55990374,6507548,1382 149281546,56779119,6480816,80 150985680,57433042,6577892,923 147769543,55539419,6361129,15
147558312,55533838,6389412,78 143973058,55317118,6402256,68 148554936,55481892,6271748,434 149124901,55629005,6366691,451 148040402,56135769,6403463,38 147591883,56148629,6411992,147 144151210,55422157,6369253,1380 149378313,56362853,6603044,1936
155530258,58157389,6635303,116 147772690,56076397,6450817,37 143261728,55676265,6422665,1252 149014839,55895326,6462657,714 150620227,56303734,6404773,429 149927505,56590377,6467793,500 152498140,56613965,6497235,451 148346516,56188010,6500601,221
156930820,57817792,6609288,243 141920349,55084759,6242862,164 149956723,55863189,6361930,514 150420035,56602277,6467355,185 153043211,57671387,6568945,207 151473220,56927597,6507930,143 148747376,55977175,6378455,45 150029295,56859098,6572782,474
149415263,56200072,6419970,416 150338926,57159013,6499380,53 147592531,56045888,6419264,1073 147553552,56354576,6511228,1164 144772068,55031325,6367388,441 150027531,56723467,6520523,411 145399241,55551039,6431636,232 146548220,56424937,6410018,301
149268615,56815852,6460353,346 148928124,56127161,6381506,392 145277688,55421575,6433678,1418 151860321,57269219,6590466,174 147493378,56065031,6358137,32 151906353,57042993,6498404,212 150860849,56825350,6570142,179 156026958,57499293,6515903,135
149297418,56058282,6393052,53 155571339,57831766,6577228,220 154145567,57574994,6557413,139 151375432,56679460,6467925,468 144744468,55613725,6410137,10 145048979,55997133,6343251,96 148835879,56321954,6426558,315 149902247,56662241,6462388,346
155459131,58054805,6703355,244 151314664,56985376,6552313,130 146022257,55687010,6419233,197 150882514,56694462,6514884,407 147521316,55702666,6445198,1447 152871426,56872364,6475162,248 144993787,56052757,6452055,124 149132987,56344561,6392423,29
150035434,56582845,6505121,444 154363055,57518532,6646088,1604 146627336,56133849,6436165,8 152934190,57215573,6617942,846 151632442,56876945,6515964,177 149957434,56453256,6483120,80 154011450,57868490,6592777,439 151852539,57512338,6669351,877
148488735,56464401,6460227,279 151865925,57395409,6568237,81 148636401,55672074,6348337,962 143051627,55303916,6339150,68 149689064,56792997,6479006,621 147823668,55995271,6372929,322 150449342,56931882,6433228,13 149548556,55988303,6440636,267
147119950,55417705,6298969,213 145871246,55672410,6393549,476 151585571,56609273,6406718,460 145305827,55400880,6308352,240 149020754,56497605,6514437,772 146263292,55216316,6327047,637 146832402,55623836,6380676,1621 151127538,57195357,6495999,44
144131636,54957058,6288936,1747 151514234,56464751,6414991,216 145494934,55655219,6340212,730 151421674,57085287,6496106,185 150065965,57504751,6642203,207 153348308,56899313,6473957,571 150752562,56660564,6517936,278 151471984,56919117,6489809,420
155057992,57375029,6550914,134 149689184,55865785,6346364,297 147491074,55426598,6324811,303 149619267,56059940,6362129,12 148813126,56219242,6433807,239 149328522,56315305,6411683,323 151829918,57264850,6545667,112 145257419,55590681,6391047,895
151720657,57001173,6543970,51 152951643,57039819,6580883,174 150320342,56895182,6483265,218 155872309,57859795,6669134,294 149771669,56073924,6385340,825 147699463,56366699,6415098,41 151836761,57144348,6523043,74 149301177,56993268,6443789,53
146927496,55624804,6325630,435 147872863,55647301,6401371,415 147502662,56132031,6468041,333 153486396,57459927,6685406,869 152147600,57027263,6544229,662 150798854,56591817,6492588,53 148480114,55894215,6399448,3 146870678,55863165,6479060,525
150816083,56991483,6480838,224 147949670,55986767,6518363,997 153254393,56998607,6501394,79 147483726,56620757,6487699,357 147246925,56094812,6409751,223 150502776,56612488,6511979,857 147987256,55910274,6380223,267 150402251,56793976,6495878,207
147439009,55606273,6338982,109 147022766,55843314,6312127,143 146804511,56947672,6545696,440 158808300,58812512,6775303,323 149248904,56719321,6554901,182 146697579,55122493,6311737,227 156477025,58023290,6704509,876 142724343,55005804,6289373,80
153702008,57023007,6514150,497 150611361,56395521,6456985,886 149143191,56501193,6453868,215 144421376,55765977,6446067,803 146786905,55730636,6384122,1161 150629048,56153571,6420920,58 151579702,56761462,6459019,296 151740445,56964610,6513816,158
147272779,55806031,6432279,177 146444438,56134844,6425468,606 152542383,56651461,6439934,156 149878798,56375076,6453529,243 146563310,56611954,6480791,17 143009574,54529783,6234573,1001 151308662,56346835,6371647,19 154360559,57092263,6536744,307
152092410,57382830,6532289,544 146213649,55876032,6413505,961 150099112,56369183,6423916,16 148212478,55736759,6404357,306 148230109,56422432,6368230,58 150016153,57102829,6526425,93 142199630,54809194,6342777,252 145929584,55227697,6358709,327
152638137,57403635,6509441,7 148458288,56049955,6434630,1597 150320828,55983405,6469628,834 156463849,58690172,6703704,10 151178411,56288130,6486328,232 153989439,57807996,6608540,277 147159741,55927445,6429641,106 147445074,55452777,6441986,209
149371809,56511520,6469109,260 154461745,56982717,6497837,173 145896779,55826900,6398879,117 148489044,56267585,6447870,471 146921245,55199214,6398406,774 151610185,56915418,6529991,100 150779073,56351130,6484294,612 147507508,55899400,6362227,176
153210774,56914658,6508277,585 145031751,55101223,6298229,1152 155431463,57851060,6582534,287 150465268,56397105,6514858,936 151615464,57691901,6584064,486 147730234,55516138,6421246,95 152425615,56934161,6519464,383 150590624,56574750,6374467,203
148065145,56148696,6455909,405 146926787,56200560,6372703,406 148900539,55951591,6393324,578 148433532,55687680,6356284,814 151896752,57196482,6494795,285 156378678,57626397,6708623,301 153336994,57011517,6542613,1115 148475799,56285696,6436914,101
144335252,55771947,6369446,385 149292941,56866680,6500779,83 149403925,56235911,6360953,121 151239635,57292071,6527029,606 152877371,56690634,6532592,344 149322526,56117941,6428411,534 150092831,56968542,6499059,295 154222677,57365495,6545711,554
150657262,56671210,6487442,98 146658063,55751281,6502033,535 147343339,55822327,6373405,819 149685778,56116687,6395268,273 151516532,56636352,6533108,350 150997203,56615992,6486087,89 147487425,56407810,6504758,386 149309504,55941544,6415251,181
151675533,57531315,6633319,1589 148748593,56132029,6505564,347 152788939,57132681,6537688,534 150196978,57130705,6574309,6 150940435,57153277,6505934,391 147438790,55915009,6403251,763 149947030,56352973,6436724,514 151004570,56061477,6481274,596
148905239,55545930,6483175,1921 152295664,56782410,6530563,175 151965918,57060075,6558278,778 149455659,57020189,6541506,594 150209226,56165752,6382960,84 145978254,55626917,6287577,350 149424796,56824817,6470639,447 151734797,57091933,6526408,475
149416348,56061140,6374109,216 144878311,55126311,6391760,288 147556109,56675121,6444943,225 149044138,56627837,6446995,281 147520810,55942997,6316364,232 151007632,56418707,6445905,103 151792170,57279549,6557342,137 147047139,55758336,6349763,272
148731348,55781681,6489349,123 149444674,56119375,6470519,166 150905763,57354533,6553179,424 153980217,57633162,6591074,6 145291425,56053406,6407006,14 148991558,56731755,6504886,399 150240400,56741146,6452884,462 147624015,55439373,6324821,250
148260446,55946922,6341546,89 146836722,55672234,6330003,75 150273507,56305759,6392334,905 145338446,55304675,6327777,329 148022044,55522478,6399366,797 152610130,57374886,6565585,500 147790432,55878916,6385698,11 151444078,56694650,6448973,662
151554406,57195988,6506352,73 151628636,56965368,6463960,258 147951905,55849512,6372076,499 149699269,55855975,6325823,257 146093513,55323965,6292615,105 149465420,55727490,6330835,29 152473997,57847416,6503749,153 146914215,55701489,6475386,735
147463773,55469070,6298835,49 149280849,56700628,6673671,1819 146758355,55629606,6300221,27 150900489,56324741,6453606,418 148392427,56355287,6382510,202 147034960,55890881,6429593,719 150233523,56420802,6487330,66 148214657,56100396,6410784,106
151289988,56819588,6502192,293 151339910,56330624,6462708,159 155165490,57942808,6619605,719 148891917,56178653,6492431,166 143716832,55367367,6281436,238 148966383,55653301,6321951,231 148536108,56246252,6423123,112 145246495,55740002,6398878,113
152896956,57632636,6634431,437 150550958,56302616,6440804,198 142129155,54265271,6148032,79 148088601,56247509,6406793,13 149521575,57153367,6490995,259 150520250,56306049,6426234,43 151444964,57165863,6442126,123 148793836,55761066,6425509,356
152771225,57050817,6609024,1248 150006256,56168757,6535720,550 148780058,55199752,6384312,36 151811482,56787526,6519087,74 152842008,56938641,6590278,1880 145852655,56081849,6472693,246 149304245,55935833,6444225,1366 150937503,56448890,6381772,267
152678055,57309223,6548920,232 151941140,57134416,6554811,827 148839054,56881729,6560088,530 150429120,58124991,6613116,596 148813778,56369353,6527163,573 147696734,56366411,6385903,60 146492235,55297815,6270188,356 156346311,58048421,6676528,453
143600125,56441428,6425191,298 145985694,55685564,6425437,897 145136722,56703580,6513710,682 155411838,57629530,6544674,149 145554620,55166523,6412857,881 149197444,56060301,6391098,290 146002820,56226079,6400309,741 149499715,55920848,6475360,1086
150704685,57362633,6666722,1779 148464954,56103982,6368513,84 149326622,56285444,6476609,334 149385798,56213395,6519167,1136 151227432,57429888,6613332,268 147168512,56161623,6356552,338 148618433,56372686,6493019,882 150835927,57063961,6630476,1784
146285859,55430343,6302172,69 145626276,54943056,6370638,31 149825067,56411803,6484024,905 153860509,56691732,6485419,594 152973484,57628229,6590030,38 148224971,56957758,6624369,210 151483173,56951569,6462913,195 147345940,56202187,6452629,192
146451639,55471226,6337017,117 147484985,56272829,6422269,512 153244639,58008025,6628610,419 156937640,58433548,6661018,76 152027936,57322562,6516286,47 154505868,57146398,6647061,484 147010268,56172048,6349660,128 145991456,55432189,6304291,44
154935521,57285158,6493678,304 150331928,56693684,6548019,293 151848841,57249058,6675252,1169 146945718,56408961,6538697,1004 153792748,57927745,6603968,8 153321887,57260161,6589495,87 149037052,55572352,6333244,273 147610286,56490808,6506824,430
150606869,56107253,6338335,22 146876181,55712395,6376177,120 150348790,56575130,6443626,59 152838432,56917446,6556166,191 147909166,55736913,6380921,101 154604566,57343400,6654029,271 151058860,57166585,6503549,360 150114008,56991076,6611264,1642
150999725,56370664,6420629,94 150352951,56326663,6399393,249 150623248,56167858,6354347,70 151086108,57175612,6528192,157 155518237,57793645,6618565,5 151020889,56807342,6513243,7 145033811,55701080,6380865,8 147200906,55973613,6561913,2101
150194496,56231440,6483201,815 147384990,55156625,6342203,48 150042803,56243861,6417909,205 151236113,56905187,6520268,658 145615897,55344093,6251137,62 148172486,55752022,6395167,281 150951570,57114479,6548282,363 155992002,58326790,6642983,60
153885323,56825845,6600369,1667 153486740,57584771,6571984,465 150818413,56893144,6474891,68 144953671,55510952,6460319,628 144709734,55844116,6347500,266 146840978,55786352,6472663,244 153326457,56838347,6519866,990 153610122,58099526,6588073,299
153536792,57939265,6616743,668 145860754,55327978,6319305,263 148551583,56883205,6520886,626 149997238,56756587,6534343,1406 151642448,57512456,6582248,409 152807853,57616474,6616336,408 149137876,55872857,6341023,48 147414758,55973743,6389402,43
150604335,56682302,6497869,990 150064221,57020500,6531463,144 145678108,55272134,6299585,488 146270513,55051986,6304879,577 150722810,57295647,6575646,286 145440098,56197798,6399188,218 149286468,56531796,6517685,409 144270201,54492342,6323967,142
147503238,56455536,6524368,842 150109242,56291187,6440638,46 148650842,55768826,6416471,14 155632408,57606396,6588999,247 151220094,57432483,6583651,318 147678431,56524356,6525891,727 148998074,57125647,6578046,139 148327032,56167911,6443620,99
147604697,55664341,6443495,659 149231347,56359907,6472039,343 152920750,57337009,6487215,289 146756770,55763506,6380566,426 148980025,56356881,6412365,62 149806036,55995006,6358928,15 151509056,56179676,6420556,114 149922267,57025289,6420983,59
147160030,55969792,6361337,157 147827611,56280846,6403648,64 151982374,57329978,6603829,770 151658716,56921698,6526045,791 150021937,56633122,6494255,456 149736412,56152719,6457599,126 154666106,57891470,6716307,1048 152846749,57732371,6670177,2146
148326456,56040409,6357015,257 151823872,57289084,6572322,389 155083260,57768952,6514648,97 150902119,56892602,6508995,12 153867426,57450412,6533577,13 151166011,56873048,6546644,267 153682689,57450507,6533174,6 153633206,57958310,6620651,146
150322160,56330388,6405496,267 149073205,56425836,6405453,215 150008305,56068159,6410299,199 151784465,56592234,6506559,883 151109725,56643701,6427167,219 148184754,55669018,6393160,80 148512805,56004727,6374533,29 152044071,57019275,6603793,620
146181985,56462567,6537761,1946 148416469,56297797,6494446,145 153153643,57683312,6589409,595 149327781,55698732,6397548,526 147472173,56180549,6424052,653 152306775,56937316,6508104,237 151112961,56784858,6452492,40 145888440,55386932,6334540,301
151661968,57290164,6485336,149 150339994,57053447,6578073,174 147654697,55791286,6385265,197 153090872,57022370,6590388,1287 154550501,57459250,6591806,631 148658343,56722456,6439093,193 150733455,56765287,6402223,353 160000000,59000000,7000000,4000,3014
153096979,57083846,6555296,778 147944419,55751037,6359915,1034 151489914,56689225,6457318,519 149496369,56227130,6453601,844 149744607,56210936,6381118,212 147654838,56198931,6387619,157 149450468,56062122,6466110,932 150259674,56158690,6393352,14
146083786,55318093,6340943,221 147133360,56222422,6422660,116 146372162,56254374,6445343,44 154654902,57589841,6578599,767 147225633,56361736,6413067,36 154238811,57370990,6740058,1466 148394397,56531533,6450335,42 150114271,56841708,6449135,79
152358244,57125863,6514007,19 153769718,57674917,6710710,872 149804148,56397114,6365990,589 146342175,56683407,6443443,22 148504270,56697210,6484005,424 148999477,56353386,6393913,100 150026820,56574544,6451663,13 149507427,55809747,6404721,199
154136177,57709927,6619424,263 148358007,55884848,6388859,733 148670598,56235339,6430438,438 146247740,55321377,6420852,1016 154177082,57571928,6520739,281 151124873,56413908,6471675,257 151599070,56840784,6651449,1115 152207417,56862935,6434283,27
155527420,57591247,6696584,2652 142896430,54473267,6247522,716 152327245,57776002,6646234,605 150836851,57098860,6595646,388 146583728,55800306,6398051,722 151545586,56867171,6448061,159 148110322,56201951,6491474,1128 151772573,56787550,6483938,1106
149273559,56723422,6525936,44 152548387,56754547,6454376,129 152937136,57154604,6607052,1895 150802191,57022144,6587816,216 147799387,56462299,6557324,294 145908480,55208480,6320019,159 146778172,55233362,6274506,243 148752951,55939193,6352037,49
155656488,58348462,6623781,219 156753914,58171862,6620076,181 154686763,57478504,6550691,160 149193686,56073008,6416647,91 143875225,54933118,6338738,1742 155126424,58543461,6766131,328 148801636,56188758,6534737,87 149362012,56100312,6369671,45
151288911,56425377,6386311,162 149239025,56109517,6422997,244 155177963,57151221,6527388,664 149253438,57510188,6580410,611 150497708,56822558,6536334,795 150251360,56367158,6471905,215 150392167,56329184,6514385,195 149825533,56140108,6453732,188
151333799,56599003,6476736,188 151329402,56733537,6500820,17 151577996,56847312,6591097,459 150361986,56889630,6498573,11 151156019,56704871,6429177,153 152313430,56849233,6498466,855 155521346,58455135,6730579,167 150522250,56870868,6631307,1076
148893424,56390611,6486044,756 154584713,57763385,6680909,952 147585306,56062250,6327143,48 155997233,58210682,6641637,139 146912677,56014810,6356381,3 150335957,56653394,6437559,134 148248821,56150650,6341332,93 147406859,57110896,6613774,899
144814255,55552549,6320354,101 150560931,56855916,6547110,1383 150909970,56739258,6624860,1566 149186290,57024382,6520743,122 150110639,57220801,6522666,112 154063774,57405466,6567769,230 150243158,56962438,6627667,1833 150020569,56533402,6584406,41
153090687,56459489,6504421,302 153808837,57298476,6522867,176 150749328,56406149,6483847,379 150475836,56383171,6416132,194 149348528,56323418,6451582,837 144500040,55091535,6319117,62 143206844,55568486,6332358,84 147962526,56050804,6489090,306
150279188,56519469,6464320,476 151598348,56464338,6487371,266 151297801,56255903,6346144,108 151878289,57127659,6497638,539 155320228,57467648,6667163,76 149425515,55687337,6379901,930 158505855,58719943,6738818,391 148749193,56762901,6444889,719
150220944,56243654,6354915,10 149048487,56449221,6445583,599 147900449,55614249,6397321,568 148605469,55791292,6368523,573 147773174,55346081,6319754,424 148581387,56411526,6454211,79 155824478,57976730,6647211,588 152094956,57203536,6532666,392
149548435,56380322,6382270,100 153391199,56814514,6486536,495 147465846,55431806,6365695,382 145147178,56197797,6416008,1281 152586974,57017832,6503602,251 149549511,56954864,6445720,345 152126947,56794264,6458774,72 156742087,57692007,6622519,837
143974855,55914668,6444272,646 150559323,56396168,6426073,274 146512586,55252764,6287643,251 149979089,57101127,6467514,299 149922888,56812139,6540720,313 149069579,55953055,6438011,557 150463748,57247068,6648813,453 147559922,55473174,6324693,575
148924187,56085126,6340375,695 146411630,55679300,6353486,149 152555369,56982852,6484327,132 146869875,55883101,6419641,544 149675933,56296144,6371396,362 155740001,57908449,6675649,130 147834625,55975335,6431522,17 145274766,55145983,6241912,195
150676201,56872727,6529350,672 148003867,56657973,6479639,819 147024241,55879522,6421095,373 148493318,55852960,6419609,52 150929524,56596403,6424207,73 151532992,56903679,6466917,100 149924645,57185873,6449543,149 151706177,57387885,6596054,377
150437643,56110410,6455100,116 150992660,56271872,6478739,358 154944128,58094962,6787572,554 152751951,57854089,6605592,37 147151357,56161826,6427598,304 149626726,56421466,6490084,905 146996839,55759624,6364218,91 151181641,56766771,6552271,965
146398743,56773469,6547434,898 153117844,56962945,6482595,34 149904355,56299623,6426500,336 155281104,57339396,6543349,387 154078036,57085369,6530858,168 150227401,56714369,6491491,240 147365877,55441670,6344103,84 146586743,56129604,6349734,8
150309613,56999416,6507015,75 150910252,56885489,6502772,506 147240529,55770022,6395943,479 145766226,55240853,6351892,127 146962471,55905613,6358349,48 147095014,56015803,6423050,302 156618560,57604236,6589458,276 149798918,56121791,6516965,455
149148422,56752603,6451353,18 151275577,56966423,6544983,112 143215339,54975410,6267775,363 150627924,57088344,6530203,47 148703119,56070855,6390616,254 145911978,55565311,6346726,506 154556456,57385819,6549521,222 153180330,57315350,6543445,50
151266433,56903441,6546369,238 149201649,57090938,6601815,127 150872418,56412154,6440814,453 148250147,56071281,6381368,864 147073297,55608483,6404506,531 147586171,56343595,6490624,970 141392124,54044961,6195744,349 151913957,56448711,6457878,133
146993450,56035244,6408806,346 148530389,56181910,6450012,11 148104933,56268726,6528032,1191 150087329,56337403,6471040,693 152515973,57426237,6560141,333 146774707,56453755,6436581,244 146043339,55487135,6350762,276 150340545,56812342,6531235,336
151838736,56689378,6442649,97 147556566,55879955,6321354,197 154999773,57470545,6668286,157 153908729,57375414,6535685,29 148676585,56285883,6466938,675 151856192,57232812,6583850,868 149711562,56653871,6536865,661 147502856,56507292,6421713,26
150423031,56854349,6515831,27 151580243,57145597,6526301,577 146405658,56079586,6444849,1181 148516545,57089965,6517008,356 146143505,55132167,6291569,119 150442646,56987519,6594704,222 149780431,56425561,6535961,1840 153886312,57345691,6569868,191
147069855,55615926,6265111,51 148056998,56032312,6363186,164 150358177,56353021,6431021,500 148714048,55652289,6362858,658 147714626,55708997,6467806,1100 149474349,56349978,6435878,59 142749729,56140207,6464265,717 145987203,56107209,6446607,33
148311040,55509364,6314103,19 148105440,56065373,6386785,371 154025112,57402928,6563973,21 149564716,56092319,6395999,321 142475615,53709080,6235484,1325 149460129,57069812,6518967,60 146743870,56687507,6559136,1441 151650006,56965406,6430258,91
156109425,57247471,6576857,321 153724791,57584461,6597847,243 150244207,56302080,6445115,263 152688867,56973278,6589230,13 145004943,55443008,6271878,53 146765650,55954702,6422755,248 153377317,57760572,6658536,59 148235081,55943556,6440218,361
147285859,56388112,6432623,289 149032131,56046793,6471690,485 146393153,54700907,6223813,264 144297327,55946986,6397574,18 153939683,57055752,6459693,38 151505112,56602975,6558109,164 150064137,56187456,6486430,859 146959302,56242892,6468900,132
150642586,57030203,6499697,74 152945600,57401835,6564238,213 147613540,55953877,6421854,550 148147630,56701854,6529620,61 149590639,56661765,6447664,48 151471647,56686933,6518909,214 148450583,56243593,6591077,433 147408166,56202738,6431177,662
148685188,56496281,6458888,400 151807496,56740792,6554048,184 146129273,55079551,6237105,140 151568380,56496098,6424776,168 151122578,56572822,6454236,484 149870365,56057706,6385212,157 149953177,56591915,6626910,150 149041652,55616366,6362531,480
145750140,55378236,6301630,60 153563506,57560059,6585177,987 150113412,56370053,6435975,19 143656654,54495127,6228697,279 145170758,55142908,6311300,167 151673202,56844514,6611362,1270 145065828,54972436,6333776,20 150689254,56254677,6469544,546
143473339,54999081,6373828,1468 145579056,55246551,6365068,900 149041900,55987164,6392586,566 152455632,57168592,6590173,926 146179079,55071811,6322521,467 153912085,57940716,6609907,787 149268057,56174156,6418614,344 154564515,57520032,6566193,603
151156738,56715860,6513583,188 151254038,56758780,6499505,480 148968081,56016429,6413921,853 148228991,56212540,6409142,644 152561325,57008686,6475803,163 147098751,56115320,6457938,513 150800345,56637524,6454414,592 149292568,56420636,6557264,370
156996321,57988902,6593285,492 152794026,56949456,6511607,296 146647519,55432590,6324821,221 144774670,55591007,6369754,15 150173123,56551679,6423241,236 152010235,57273627,6614500,484 152922018,57244345,6572179,554 151906312,56691956,6456807,216
144257998,55927232,6367995,14 143429687,55778185,6363458,537 147584019,57010625,6450895,103 154689182,57966782,6575617,35 149823432,56496787,6445982,294 153536138,57521739,6552245,34 145088703,55218883,6225908,263 148357002,55695820,6329686,260
147676481,54959305,6229811,43 147584292,56157712,6481646,555 148180527,56834807,6520181,65 146435839,56195573,6475448,187 145920975,55802673,6346957,395 154839286,57426549,6586095,1194 146823051,55949606,6433894,844 144273072,55531244,6372414,920
152119062,56840604,6489147,175 148879705,55767936,6320329,604 151726747,56575412,6372035,21 149763892,56463970,6577525,1562 149077884,56247627,6472811,678 152788393,57540462,6659497,613 149180163,56264770,6394989,305 146876724,55949020,6312417,55
149166382,55987870,6454619,128 150308579,55984473,6419284,279 152799031,57178114,6548597,304 150177806,56477018,6387871,95 142698349,54685674,6323383,469 152725301,57582624,6544498,14 148115927,55816087,6411404,472 146495078,55922709,6403265,320
155210743,57406675,6512789,137 149252228,56327400,6456619,636 147355003,56126231,6410905,28 150706773,57134011,6659344,291 151786549,56921241,6515879,645 148053170,56364492,6446868,632 149966292,56504846,6436104,20 155681163,57467899,6646353,681
152266296,56943261,6567374,53 144838283,55751104,6344249,383 145319373,55346085,6272904,231 149304301,56961007,6528639,451 152985036,57400180,6561149,715 149773273,57020760,6571390,383 151993008,56855532,6514926,266 145982101,55716798,6331273,27
148580645,56202911,6385213,36 146934615,55010150,6248969,145 150363000,56570979,6495647,424 143573528,54918178,6417948,385 148436695,56359379,6531237,428 146766469,55931156,6367406,333 149676321,56054493,6420841,476 146720268,56761091,6426703,176
154163417,57341058,6519431,89 145804648,55445968,6291158,212 149847564,57088192,6544728,24 148997930,56408030,6489407,599 150851736,56275460,6478613,906 143748058,55326741,6261550,322 147137151,55771003,6409149,242 150434232,56344190,6370064,164
150721715,56632429,6525730,744 149889572,56158539,6425818,646 152720835,57310680,6477031,501 150853348,57862418,6579581,117 150558549,57048079,6566496,258 155639825,58527125,6728790,1157 142653366,54697419,6361604,119 152322136,56905158,6641512,436
146992321,55281605,6335277,221 147523103,56535084,6449460,262 150567993,57583669,6623054,798 151768226,57113764,6547260,351 149373003,56265446,6443363,418 153789553,57247090,6544379,261 147322180,56078761,6375189,385 145899364,56145701,6475703,649
149689287,56686601,6489227,3 149156865,56002208,6446079,218 150031396,56703014,6473675,172 151369398,57084756,6439248,379 145656892,55865263,6387263,112 144496501,55294139,6360161,6 151948418,57008205,6562897,87 149616342,56374810,6410892,25
152067158,56313121,6472322,677 141729712,54739366,6182515,71 151709854,56716666,6521119,767 151560052,56768378,6475117,155 149342166,56197126,6436009,77 148036045,55427168,6364686,237 143469924,55337913,6346626,516 154619371,57816373,6648747,248
147166371,56413754,6467444,813 148722756,55598741,6446974,1151 151546040,56573649,6502484,636 153396841,57196189,6540370,298 147370716,55823683,6332938,39 146706475,55675469,6354278,237 152134526,57060042,6595208,1324 153854354,57117946,6456681,241
146586025,55916790,6516923,511 147323519,56448546,6532989,168 150231107,56858009,6467717,79 141875072,54839673,6301091,90 150647670,56458001,6442967,623 148669805,55523013,6464896,2683 151421415,56659382,6465858,90 149223227,55808561,6357844,877
149115568,56293198,6396879,289 148531389,55807171,6351367,213 150457771,56631505,6464649,224 153663842,57255383,6468954,48 151565140,56534285,6388622,28 150633058,56352538,6416265,512 152613994,57489829,6539266,489 151243042,57050756,6509101,457
154962737,57679826,6610634,36 147411674,56468927,6401935,161 153604606,57268113,6633615,816 143019105,55220414,6327932,310 148865076,56844224,6494783,114 146898626,55598609,6334334,127 148271493,55671735,6400219,524 147564225,56037693,6418393,242
148965270,56496048,6456320,10 148377359,56447627,6447389,227 154201353,57333052,6593655,272 148337283,56593162,6445818,37 146291350,55931366,6520211,1437 148887637,55905213,6449556,385 147882566,56019566,6399354,483 154178441,57279497,6665265,79
149810880,56524307,6395719,217 150765506,56919412,6528792,584 149073652,56665615,6403966,306 149661697,56904245,6485629,428 148401400,55557622,6406460,209 155005578,57482182,6531589,3 149568867,55667590,6329697,253 149817856,56516588,6593232,595
144872128,55568329,6309317,90 153585312,57281792,6593840,146 151506653,56832423,6430377,158 145402004,55988494,6531810,1564 149694767,56578851,6457865,425 147815849,55603189,6441473,1304 148645111,56233256,6422762,513 147386574,55843692,6392153,192
148105650,55877367,6334476,392 145947266,55638722,6381512,974 151733165,57002716,6554303,612 148425847,55943787,6460534,508 149618374,56086936,6422612,302 154598325,57517881,6632275,98 146464062,55437742,6352363,183 146648169,56249435,6471667,613
148643246,55793006,6363816,58 150193160,56977629,6546450,518 150654864,56635376,6356261,68 146330374,56139400,6476367,492 144923388,55166817,6369348,213 152231172,56966328,6508411,762 149372106,56280505,6361597,464 147294943,55635128,6366800,1008
148051630,55592850,6343259,137 157292799,57450262,6510443,68 147511832,56009578,6355284,474 149410812,56317290,6423803,73 145382326,56463229,6498275,752 149959323,56640844,6506698,1110 150724565,56130659,6455880,1246 146864731,55973030,6400463,133
149402553,56644427,6554025,276 149368528,56540553,6472350,23 151203083,56612093,6440582,149 150899356,56725782,6465308,37 146212416,55407169,6375019,338 150548463,56774496,6479670,301 150233679,57141140,6520702,57 143575383,55730446,6318797,305
147816910,56753171,6505042,400 145323018,55697288,6364333,202 148629661,55889507,6331406,85 149553579,56804951,6460810,157 151128483,57272249,6566752,18 148479870,55530755,6285906,58 151473890,56713394,6419062,9 150337883,56313512,6407399,220
151785783,56639825,6514644,376 150726550,56185094,6439477,584 150504101,56391387,6467316,774 150748739,56439329,6432868,24 147144591,55778894,6359793,23 147987447,56650179,6535222,719 146089863,55951695,6393038,669 151163062,56537732,6451568,252
152584659,56829972,6466230,660 148151202,55301812,6310149,450 153408149,57682212,6598438,224 152002314,56816902,6479813,287 145430211,55584333,6407963,1244 148725101,55789299,6330032,230 149793028,56499179,6455584,314 146505310,55451608,6260846,387
153080186,57318661,6592859,954 146005515,55793300,6508742,2280 151695758,57270053,6544427,51 152148341,57608416,6605892,323 148782106,56845286,6541763,941 152164012,57313455,6596757,75 144184714,55813948,6425186,59 153118565,56687335,6450708,390
149038269,56401869,6450262,673 147689749,55877148,6338489,238 148330442,55692238,6285471,86 152612971,57014355,6586755,234 147784493,55219914,6242285,364 152445173,56297615,6418977,715 149895509,56175960,6346980,17 144954342,55630573,6287487,204
148311579,56342506,6475672,479 152947746,57106743,6625054,714 147864766,55333438,6284848,235 149958175,56737543,6553591,508 146912940,56681891,6529337,820 153325237,57885132,6689802,378 147926544,56366597,6376536,151 150808475,57003421,6481518,36
149861031,56609335,6493317,608 153091170,57272718,6595719,960 154117403,57395179,6550869,319 145269626,55288573,6372700,631 147684105,55578510,6332001,160 146929713,55037105,6313369,619 149095667,55755641,6401181,842 145752558,55045701,6415613,518
156263185,57640024,6637927,402 147528403,55579032,6336679,218 142278942,55106777,6306664,157 144687553,55238359,6304643,250 148264242,56119042,6404817,89 153093585,57608621,6614333,248 146048859,56218645,6521988,1965 150512669,56241926,6480793,124
147949706,55750798,6458378,212 148840766,57163600,6516623,624 150658017,56436865,6412946,351 149732378,56477222,6470120,583 148243427,55811006,6405110,65 151590914,57292858,6660419,244 149985216,56403142,6406628,77 150393076,57115114,6516033,235
149262170,56758640,6518891,58 146051076,56310773,6397103,427 145558888,55408800,6345418,346 145315054,55346934,6457039,2528 148497971,56730078,6468204,130 146592370,56629934,6535844,51 152746316,56503163,6417031,365 147581023,55888989,6557413,1025
148545122,56602738,6556567,1186 143352955,55448382,6318939,521 149651328,56278412,6476314,959 151306004,56790164,6485752,186 146670068,55442429,6359752,95 155111002,57721609,6563384,186 150613757,56882638,6528641,284 149495329,56664454,6518243,1175
149417682,56897499,6404508,126 151703015,56761684,6509641,294 149671837,56188866,6485995,916 148935497,55491991,6344563,34 149807659,56017130,6419239,976 150313651,57600412,6634122,179 150354709,55913485,6336390,43 147708473,55523333,6392842,331
153992547,57541423,6630025,291 156095660,58272195,6651434,119 155035402,57367689,6494756,217 146857123,55182468,6302232,109 152794777,56718633,6439504,182 150480788,56977526,6526923,400 152357444,56961906,6587086,1254 147679515,55867832,6378685,82
151195783,56842447,6602400,718 145235069,55506473,6390179,132 151980021,56622110,6422708,12 143267519,55638282,6360209,371 149378697,56190695,6428682,144 139912401,54327309,6281285,500 148826372,55779407,6403030,225 151653024,57191286,6519330,62
150646416,57442598,6739110,2003 147491553,55876636,6461953,364 147932729,55771753,6432857,482 147966221,55645586,6384479,72 154044670,57081576,6571817,926 150672639,56700803,6482846,295 144910407,55369174,6304844,1512 147906734,55743703,6355599,14
152208801,57139972,6493155,539 150334064,56297424,6445939,520 145497935,55336983,6318488,430 149800406,56674363,6584775,1291 152231883,57599097,6582903,559 153039855,57241198,6525469,19 143160130,55111147,6361939,761 150205552,56859557,6622027,1719
146276431,55840593,6349219,410 148313173,56556984,6451365,236 148208089,56231177,6424975,1280 149330343,56567488,6454397,451 150540090,56444923,6418996,100 152106115,56030726,6382431,564 150115452,56967181,6510493,170 153221495,56784593,6423630,3
148506106,56401727,6339692,83 152584373,57275676,6565268,149 151599164,56399785,6487164,965 150707277,56998153,6519418,859 150471778,56440281,6527973,855 149385953,56278528,6440658,327 148600568,55868586,6422232,230 150652504,56552992,6535216,136
144839732,55035129,6251106,137 154622420,58129569,6645617,87 153852990,57280776,6562743,114 146624465,55895844,6445759,287 143136689,55099935,6396934,348 151151834,57262127,6535699,439 148433268,56794839,6494499,406 149160001,55997254,6538245,1325
149046670,55842738,6401254,526 150538727,56568288,6430068,639 155908150,57924853,6608922,908 145012987,55308007,6312685,246 148360080,55970803,6387547,349 151216561,56915835,6505068,54 149110413,56049079,6404919,215 147577429,55634654,6433763,549
151695231,56982357,6475695,49 154494714,57595464,6572013,137 151258264,56959890,6574049,1421 151621853,56800931,6443719,29 146158489,55519759,6269212,68 151009461,56934675,6515179,405 151318565,56816762,6486333,143 147121351,56251412,6405705,428
148132517,56519584,6448751,376 150648390,56694508,6621656,101 152562961,57063652,6558041,245 145051002,55469406,6428038,208 145269035,55031255,6299806,371 150508823,56557516,6493806,385 144569876,55682877,6396476,621 147282821,55942499,6405869,333
148599455,56488999,6487768,227 150650951,56423865,6541834,1113 152914055,56443917,6599058,2359 149143805,56161010,6365822,582 153444315,57379167,6493236,276 147611505,56401262,6455640,848 150244728,56396151,6476888,1116 152505772,57111176,6469344,153
152468589,56918110,6507691,147 153746722,57430118,6592878,142 150102779,56309659,6406522,19 145465287,55113545,6375290,366 144604851,55968011,6467945,55 148325795,56212172,6425578,956 151322742,57005898,6473599,133 154662704,57500474,6575770,335
149979568,56825773,6469621,100 149802891,55682996,6388817,147 147268876,56189591,6515318,373 151220512,56763229,6440951,472 147394302,56173667,6474860,113 145705663,55266300,6344587,418 149934617,56698577,6490299,486 149896994,56844267,6490896,216
151205675,56815868,6585309,807 144366388,55367953,6334121,159 148111268,55523555,6341328,48 154075575,57131200,6458197,220 148866558,56256202,6413389,147 149480167,56685508,6437590,597 145298930,55858897,6397025,574 146503967,55193986,6286535,198
147971322,55334929,6328390,1066 155094587,57744931,6647206,892 155773565,57643076,6585676,474 150931933,56974431,6489842,42 144487034,55291916,6427172,1556 151999603,56813642,6496794,862 151081500,56636819,6438292,39 148897481,56074242,6389703,138
155896451,58008249,6627738,165 146891781,55798204,6323586,25 147293285,56155424,6559278,302 154202630,57262911,6617535,17 147553506,56078920,6472103,354 147574769,56058615,6414387,140 149532193,56400759,6421004,33 153118845,57207096,6528023,420
153567875,57187344,6483280,260 152266855,56834170,6557374,346 147181131,56039039,6374922,58 143152281,55710221,6404366,252 153951848,57832601,6607341,206 149811244,56298342,6475601,222 147981001,56460535,6409629,304 149407147,56312676,6506044,440
147685167,55800156,6357625,328 150254223,56146875,6391835,288 150786366,57276309,6587617,729 152801809,57797308,6734686,636 150052864,56129394,6354469,232 152713897,56829079,6558534,1024 154715989,57350567,6576994,510 149917055,55958574,6389251,71
149408776,56678039,6561310,1035 149229245,56142135,6386458,178 150209007,56406569,6420618,72 149258299,56313576,6469880,235 147737685,55737270,6421706,510 145893161,55438291,6376663,885 146956418,55798870,6368548,307 147565179,55658145,6318264,850
147443382,55399700,6347004,130 147440464,56399640,6498914,449 150216492,56278078,6427036,274 147660425,55841970,6311114,151 148370089,56617173,6444482,345 149924263,56057024,6378653,237 150064471,56374354,6507149,205 153630685,57221355,6549953,402
147339559,55403560,6403738,526 145535566,55350964,6353339,571 147901271,56138892,6454080,172 144833010,54973366,6196886,50 146957928,55518142,6329149,147 147473872,56114974,6435723,179 151790015,56617591,6480682,65 145195962,55852567,6400437,12
151310477,57044362,6475778,584 146679805,55282576,6372706,1110 156238462,58010932,6666825,286 153037235,56418590,6519047,795 152195716,56763702,6396284,33 153799915,57172187,6560059,322 149083083,56740177,6471602,465 143931323,55011306,6259787,15
155245113,57880482,6569095,129 148775474,56631071,6529768,168 146540388,55271968,6327222,305 149617440,55833738,6374910,197 148466933,56033683,6392312,422 148478625,56231011,6523665,1423 150428706,57016904,6508339,288 148288743,55602055,6409246,1178
151361767,56911804,6420949,20 149068206,56392514,6451941,395 152807633,56699679,6474857,17 144681364,55680787,6350911,391 151122896,56831299,6409422,2 150973095,57112509,6511489,477 152400394,56980442,6587228,443 147392160,55601075,6402290,101
149980037,56480305,6472657,357 150718697,56468531,6457697,717 150483354,56305801,6449156,532 151722213,57011946,6518413,356 148689961,56798853,6435839,277 150181803,56818713,6550893,486 146811535,56167523,6461199,388 153449623,57066002,6551313,43
149047842,55848273,6394752,522 152628565,56931452,6493161,341 150751060,56693651,6481465,183 149698043,56238982,6488714,634 148706387,55675003,6306433,51 154086282,57246877,6538031,254 151922655,57268009,6492528,22 153214834,57125825,6556745,549
149207952,56013875,6424531,16 147694119,55742132,6416852,567 145867897,55854379,6386347,369 140039188,54691557,6271433,1361 147249734,56454433,6440444,172 148486094,56148268,6464796,375 156477626,58229397,6706770,115 148190765,56019084,6338333,47
153576285,58048551,6571276,458 151083075,56304877,6364412,116 146778697,55757771,6350293,300 145632602,56102440,6393631,90 149812421,56911363,6573844,420 151010939,57351033,6571772,915 149659651,56605431,6463122,13 150950767,56598496,6579146,1648
147086392,55543186,6552940,1097 152445720,57119407,6509023,321 155984992,57862036,6618425,820 150897407,56964893,6456670,20 148757434,55609393,6325140,11 148573384,55800827,6342618,195 149382734,56345415,6406019,155 150081566,55845566,6374905,345
153183628,56957787,6486969,91 155546434,57410661,6586030,655 151553405,56943316,6486240,84 150581102,57570953,6577500,236 151948958,56758622,6610486,555 151313641,56786837,6469681,662 155026437,58251047,6611097,273 149451407,56040577,6468464,1053
151642024,56474134,6438764,729 152445700,56846014,6467757,272 146800815,55795545,6387617,17 150274248,57363589,6528966,379 151570253,57057350,6525534,550 152557500,57911749,6653737,485 153497490,56687146,6457170,105 153875070,57011385,6547105,9
145316953,56195293,6446127,107 147967577,55894128,6394208,267 147021680,55790047,6325586,129 156956856,58701568,6679813,107 150205134,56638297,6491404,508 145219174,55524990,6359745,203 147077056,56420480,6435087,83 153493214,56907881,6536265,256
152751937,57588929,6581432,330 141869686,54606145,6265394,497 154026207,57207918,6575538,114 147184038,56118027,6469834,727 148769126,55934428,6373448,173 147229848,55977084,6417785,213 150414287,56379900,6468005,278 147435914,55838132,6385213,204
152752239,57246521,6526383,264 147494670,56278219,6579009,2277 144969905,55819529,6405734,533 147267578,56305094,6355617,35 146874173,55501402,6345126,134 144466021,55297192,6389777,327 147863805,55758395,6413490,1130 146208661,54838344,6286762,26
143706520,54902238,6269087,24 153523091,57208714,6560059,262 154102758,57447629,6531851,109 146651563,55539437,6332471,459 148228406,55950709,6325294,51 149727521,57186582,6634368,1073 147704411,55676317,6394486,1156 151616907,57344172,6549695,444
143196874,54636711,6205357,576 146851816,56395779,6397006,239 150653914,56501975,6532199,493 148857889,56573554,6475082,376 152018734,56550287,6608171,1349 149158246,56446842,6458378,217 146473862,55844741,6340183,277 147013646,55670666,6393430,285
147606188,55717632,6336495,507 154274083,57748751,6681792,942 152939586,57659017,6545751,295 148580552,56495386,6495283,905 149147946,56439275,6459098,263 150031049,56514336,6507166,275 143576692,55399416,6293685,34 152697587,57274210,6587307,241
151432715,56773077,6475528,46 156656704,58517260,6825533,540 152454847,57027771,6515698,232 150043605,56019682,6407862,58 147283286,55597233,6314288,46 158366568,57690617,6631330,106 153003256,57481532,6622990,520 147433001,56030728,6391335,63
151631576,56346741,6503001,850 151841801,57338779,6539419,301 144998141,55873497,6452587,1331 147269969,56042963,6438723,289 148497641,56191621,6425600,80 144861449,55064724,6252056,12 146393351,55743712,6393376,23 143746603,54691793,6242505,575
145385541,55283660,6404755,567 150523907,56224777,6345625,188 149640911,56064083,6364590,6 150112623,56990856,6481350,36 141562479,55320875,6324472,89 151278674,57267052,6612016,690 148968570,56906042,6515067,68 150165926,56512163,6450840,179
149965931,56532774,6467795,10 148867136,56201856,6386708,13 154785611,57936028,6664146,335 145934158,55694165,6385809,568 150309808,56871854,6533900,96 146048598,56321820,6468927,897 151879381,56810986,6518317,804 147077738,56155303,6399919,180
145683295,55644651,6367471,150 148672052,56360002,6584381,2274 146776972,55637560,6339210,238 149343868,55922912,6431230,304 158699214,58713869,6691217,216 153002817,57317678,6575496,667 147913812,56303717,6385226,5 157625842,58946266,6794702,252
152109785,56879969,6487072,100 148015737,56969777,6468765,648 153166252,56855058,6518013,752 149339028,56207166,6495007,215 148093483,56306753,6478067,923 149382527,55964218,6421680,53 152594692,56966920,6473556,109 151067009,57076479,6583382,373
149169278,56270990,6548052,876 149932096,55860599,6394651,200 151729631,56993366,6715502,2589 149495286,56597766,6614475,1636 149002814,56148468,6395566,2 153875365,57440024,6597440,1207 152010788,57035929,6471521,313 148921366,56599673,6405226,20
151819960,56922780,6468430,34 147774050,56375330,6405846,290 148531218,56199709,6395401,269 149684501,56207997,6474522,1274 148808584,55942014,6429661,220 151467170,56707655,6474719,20 155764829,58325810,6660699,61 148345966,55538979,6404276,532
151143470,57043693,6500538,172 148348238,55744505,6421591,52 146764037,55308185,6320825,9 149990312,56089173,6367867,347 146861286,56000808,6370565,274 153764398,58230451,6685457,85 145688724,54844754,6327135,286 146797523,55772804,6374723,103
149700505,56085874,6433501,714 147219744,55449151,6407407,271 149938148,56257875,6388629,161 148814732,55869527,6416292,829 145066550,55492087,6384561,524 144239233,55202584,6254348,240 153024775,56963225,6539369,345 145912681,55909514,6358021,385
150426197,55680841,6447529,230 148753407,56256642,6394920,23 145719447,55461048,6316654,32 148532437,56653282,6464496,38 149751528,56373463,6345263,78 142622859,55295556,6386635,546 147594575,55882286,6465779,409 149883589,57956764,6679597,667
154681313,57646854,6611238,481 146333248,55547731,6344491,30 149853568,56565775,6473953,511 149214612,56531414,6478243,142 151702939,56763167,6494684,183 149534852,56094534,6463370,97 147161338,56102088,6505390,585 148296652,57022406,6583007,494
147283473,56264890,6405937,363 147716553,55680620,6444356,457 146687744,56117675,6514995,405 151325071,57390041,6511444,255 152034221,56810912,6506161,955 150895815,57203921,6473792,652 147913960,55559240,6381877,92 153708640,57270566,6491169,384
146849597,55097080,6367603,128 148277194,56040487,6401420,94 153901835,57187630,6642650,950 152370300,57226544,6500834,238 147488638,56004624,6382883,438 149920562,56211181,6493571,46 146296744,55716156,6455394,28 152438446,57230170,6506428,12
151868871,57598503,6572088,321 148006943,55676639,6373048,153 148257358,55594388,6446862,164 154985521,57363560,6552407,557 150947522,56534211,6490466,621 158512914,58342051,6623283,246 151312767,56855038,6548419,325 144447042,55616033,6407375,319
149218019,56774402,6525266,139 153472996,56584172,6463702,62 144382780,55793748,6301169,63 148721582,56641294,6502700,87 149752816,56467646,6463327,52 151539886,57259290,6483606,146 153252227,56866861,6508549,180 150876052,56952894,6554099,837
153830241,57119253,6543914,561 148182774,56063879,6379051,24 147671731,56295526,6555990,523 152574188,57527094,6599240,155 146849128,55411161,6396258,182 150288470,55682716,6324233,90 145572655,55589236,6350759,561 151541979,56864201,6612855,808
155804545,57532350,6547666,70 151479710,57390637,6570700,573 143199008,54642222,6227825,540 149683848,56582028,6487708,316 150881310,56822309,6524602,249 145674545,54991664,6386466,116 149506048,56751241,6420725,55 148453279,56015202,6440914,42
146218585,56132635,6486100,1287 146112405,55042784,6427991,932 148192721,55755486,6370551,68 145675836,55301718,6391953,1082 143169821,55254859,6384381,68 149125908,56876774,6558440,251 151725691,56772849,6405661,179 147661628,56063839,6379200,13
145805446,55718808,6466404,92 151451837,56897038,6555933,562 145547030,54705090,6274204,343 153281433,56955527,6462290,124 153982574,56975554,6458394,223 141644707,55270932,6312698,521 150619240,56956970,6569624,63 147134169,56212475,6468135,381
147534579,56669640,6492821,450 149112359,56248195,6397073,135 151514061,56617771,6492139,810 144173445,55078770,6300926,414 152453217,57139024,6539834,81 149006265,56014649,6427760,699 152734833,56994221,6472635,47 147239779,56131260,6436340,352
149863227,56315153,6449256,394 151769741,56944015,6447706,85 148221119,56305755,6535522,390 155526835,57645389,6584295,104 147984245,56222848,6417768,34 151292171,56971127,6563387,33 141170160,55198455,6281998,319 149618739,56425820,6395689,665
148690814,55833419,6371919,126 152486747,57234195,6550200,340 152730924,57120622,6546211,671 149804095,56103473,6372373,141 147980354,57251084,6611292,1451 151646641,57399497,6597141,740 144825763,54922272,6351246,427 152643892,57327143,6573331,564
155317103,57790488,6565242,528 149924298,56666987,6631467,2398 152642453,57197745,6523236,126 157167308,58593757,6720409,570 145476461,56015102,6407545,38 150151545,56213056,6409833,228 156757546,58474939,6651978,82 144778440,55100858,6327655,558
146847362,56301007,6481583,86 152198241,58020440,6565365,202 153605063,56899959,6434437,98 148892666,55880280,6298820,21 147855203,55770847,6365543,561 147739968,56773710,6501231,72 149018990,56175950,6416013,56 153939881,57502835,6586977,279
147382450,56346066,6400396,694 149972343,56944049,6462889,45 147308939,56229116,6467838,1291 149830097,56502595,6430818,223 150114478,56996835,6592677,1031 153701525,58184969,6653794,76 153420355,57455696,6555371,32 151583009,56432941,6463444,952
148434815,56257308,6395042,175 149097223,56184818,6399139,296 151486077,56993207,6473050,118 155060506,57812795,6589298,242 151789236,57143204,6586705,64 149590046,56528793,6605442,700 148895030,56678236,6491453,211 151318772,56815693,6507947,217
154242829,57014762,6584526,26 149381690,56396574,6368158,66 147127108,55503271,6339525,292 151035342,56871475,6457303,39 152730370,57230961,6568900,446 155531326,57801201,6605048,530 149303109,55883299,6410055,336 151630405,56174391,6422284,162
145007132,55649938,6423769,274 150262547,56508683,6460125,745 151569609,56640037,6398243,127 151517186,56816902,6627330,1561 153257475,57444068,6585142,807 153723211,57610450,6543539,54 150910073,56145048,6390001,203 148378198,56089459,6399562,678
152047373,57172295,6579355,795 149988090,56635149,6471671,670 150761261,56645701,6516276,789 149370497,56703053,6411675,286 144426666,54778542,6222077,376 152090394,57191625,6529628,353 148561317,55964033,6372234,166 151837284,56846353,6550253,847
146491116,56122997,6386519,7 154848611,57259305,6519530,70 153304094,57488137,6586171,454 151572315,56597598,6547476,1299 149763583,56307630,6331457,69 146068811,55917945,6397315,64 151960627,57431113,6548140,14 149043965,56662681,6554811,1211
150321803,56308932,6466143,339 153567208,56936432,6586301,1234 151076677,57074008,6526976,527 152221673,56590897,6525062,33 152177569,56795911,6493741,405 149982278,57333636,6507373,57 148070385,55694153,6453578,1098 147947940,56353516,6477151,459
152222222,56447925,6498228,1336 153187784,57036803,6520178,33 150159151,55805141,6377238,684 147425783,55712420,6419613,138 148673787,56074586,6520383,1329 150057819,57032724,6515765,743 151667988,56443273,6466097,633 148733572,56659263,6434567,111
150525348,56348786,6449395,34 150659527,56538900,6429202,67 150702395,56330628,6364637,53 152525591,57461674,6565072,14 155460953,57424537,6681602,575 151732860,56907894,6513922,51 149720449,56198173,6401639,215 147273602,55873813,6339839,56
155181570,57041930,6554812,426 151578112,57281314,6607892,545 152851977,57239994,6513966,48 153211277,56882887,6554921,1555 152189661,57291800,6715881,1280 147481339,55759653,6351206,163 151802162,56318883,6519089,90 144331946,55440529,6428171,1085
149546960,56768423,6551965,583 145048324,55431066,6487946,1424 147647193,56078620,6437001,486 145963127,56220193,6469020,524 150317438,55809312,6411879,172 149657179,56376674,6463026,91 147563966,56733970,6499082,560 149842076,57325558,6553011,266
151090206,56857203,6546830,36 151473607,56821129,6512870,1047 157147016,58143698,6633047,18 156966518,58001532,6636195,435 153700295,57703797,6626370,1031 150549656,56129943,6392615,525 144344245,55001405,6337696,339 153576883,57397093,6633314,176
148455377,55150040,6281831,35 150276755,57084632,6501038,339 145323143,55816498,6381384,651 148023624,55573237,6367227,33 145800344,55826045,6406078,383 153852064,57683355,6584156,284 151387336,56560734,6488668,274 146763628,56135976,6424089,13
150816943,56818159,6614089,616 147751883,56301193,6467929,77 152386361,56700876,6464905,618 141585249,55107485,6283205,272 151321261,56403480,6419691,619 151057916,57485885,6587050,93 150900580,56766219,6449953,182 149449840,56446241,6426685,168
145408247,55737113,6392601,82 150987594,56707063,6484986,195 146088917,56158682,6471027,423 149266372,56018471,6338335,204 148466223,56051004,6444044,265 152289567,56640255,6449270,166 149718711,56707945,6579946,935 150966912,57107777,6561182,152
149736194,56515124,6574866,2520 148453320,56772910,6501700,423 146138735,55286132,6384001,647 144045436,54928803,6260411,139 148157595,55679104,6401459,73 146348385,55685898,6460885,230 150731630,56254351,6469304,133 152259589,56554797,6468991,126
152182899,57197683,6587541,551 148751724,55965529,6450883,608 148585015,57031620,6493311,29 149774137,56697517,6503435,137 147625487,56548887,6391999,512 145015312,56005893,6383108,429 147559963,56524169,6407658,12 152781073,57406401,6559713,365
147970940,56404130,6534723,470 151197241,56789925,6502938,444 151990514,56325239,6412124,198 152651902,58008765,6635658,50 147714126,55309832,6383726,541 147226395,56348420,6528113,848 149797451,57089604,6514626,90 153081912,56536509,6556230,537
147142199,56688945,6480415,213 148525918,56091058,6397807,164 153451466,56429581,6432170,158 150013158,56268784,6369727,716 149347587,56751086,6525733,451 145929228,55499276,6388735,427 151204230,56956838,6498175,507 146379091,56072987,6375705,563
149837232,56560556,6518954,630 148661268,56342664,6485260,127 150912287,56397633,6461744,61 148420837,56195183,6458194,475 145784430,55198733,6249259,305 148289654,55985538,6411216,1180 159643158,58876221,6751221,477 145419920,55911378,6425264,45
148230359,56534131,6467732,343 148203166,56655403,6479154,466 144843411,55119428,6329928,1105 152706750,56812434,6535825,30 144834102,55227856,6248414,138 152214758,56696817,6499017,895 157891276,57789711,6585347,590 154137062,57887453,6633582,753
145467831,56140876,6340164,203 150356935,56238629,6407425,558 145907023,56223798,6518168,201 147176091,56568624,6453917,33 152110246,56779563,6467678,44 147926658,55583984,6362804,78 147304872,55938134,6398432,877 147597144,55815451,6335114,114
152382004,57407502,6652673,275 143294412,56172496,6468110,877 152077211,57960694,6647220,150 149144079,56220955,6495050,1481 144693428,55474972,6413532,1040 144968487,54953561,6257238,25 144093311,55207426,6324017,620 159393038,58623820,6745833,320
147814838,56252562,6521089,875 156828684,58148341,6746424,844 152227779,57232283,6461545,21 149498215,56300223,6392171,295 150351051,56535492,6432542,231 145402300,54895491,6251001,42 147913076,56057243,6413528,181 149728330,56396494,6474906,1054
153950980,57737742,6648009,121 147886157,56654218,6531475,691 147298308,55496521,6397265,703 156330271,58086927,6626254,1222 149020625,57029665,6526626,417 150206023,56465566,6451536,352 151899924,57771356,6592557,274 153104221,57000132,6536080,542
147241993,56179828,6473278,92 147879257,56547478,6390561,57 155841923,57980797,6582454,193 149251507,56888526,6547551,869 155277532,57460268,6534791,889 150699908,57177595,6469887,100 148130833,56033325,6632779,3043 149301691,56277569,6442747,692
149368830,55647234,6401643,543 146518233,55887822,6404925,347 147390519,55695140,6318698,52 145301068,55179487,6291639,492 150350095,56758266,6465454,104 154262447,57979546,6565933,36 149018739,56271490,6454875,829 144703253,55411526,6284468,61
153039120,56732916,6582990,776 151699916,57053514,6542878,404 145987850,55953985,6507903,400 157801324,58941132,6794680,61 140374007,53848193,6240148,99 152369259,57399129,6571840,551 152236203,56865738,6533746,182 147853723,55948791,6374820,169
144225585,55461040,6354576,266 153059426,57528545,6701030,1212 152873095,57664507,6541347,31 150687301,56155749,6448497,698 146856213,55830115,6378115,232 149874479,56381914,6374901,105 147174342,56972541,6480586,83 150817455,56593650,6505532,146
151619324,57327986,6535682,94 152242646,56575895,6382880,74 152403947,56956610,6570437,292 148863601,55124946,6304205,79 146451886,55872433,6412469,189 157739839,58265352,6673540,201 154064249,57448452,6614831,515 148424190,56462075,6509055,765
147143942,56399381,6360389,42 153022603,57369276,6681009,1222 149897214,56280820,6512595,294 149457115,56514370,6455457,348 152235169,57763672,6626327,112 154159604,57909905,6699951,881 151294602,56948329,6506955,336 148503410,56423668,6418196,78
149133008,55349912,6342931,13 152747054,57566911,6567921,439 150541356,57032749,6566586,609 154836428,57759173,6676477,161 139659421,54589722,6275275,372 148803533,55532597,6320258,30 145814909,55728413,6418618,708 147292444,55428514,6303526,657
152787849,56516228,6539250,327 148844122,56237794,6391023,207 150785681,56529306,6451260,22 153758132,57314238,6607155,870 148364031,57522693,6556931,160 150497275,56885883,6493442,88 147590305,55621788,6411683,752 150308147,56344300,6416614,63
152446799,57373058,6537923,17 150054780,56336154,6404915,141 150733489,56651138,6501979,224 146477007,55360673,6451990,967 149891702,57045782,6489255,634 150316516,56049490,6402494,460 146983198,55625073,6462621,536 146651323,56001511,6417670,790
149404632,56401064,6435134,149 148170567,55933499,6491227,805 151286191,57271155,6634313,1581 147759749,55925772,6452426,764 153023122,57097869,6448046,154 147100480,56047647,6381243,19 151578674,56486219,6511621,276 150099571,56592291,6522678,330
150292801,56166725,6510513,293 152704983,56311130,6508668,93 150399151,56602499,6430258,591 141623231,54556580,6143205,182 150200171,56431063,6530883,167 149812114,56844677,6529819,797 143897720,55001553,6288509,695 149263294,56800661,6422531,178
150223114,56631913,6439765,260 149747559,56300292,6428870,255 150640895,55681018,6381117,14 153869924,57115504,6571850,86 148718445,55809620,6447430,824 144379096,54980422,6278954,529 154293598,57285148,6526245,66 151024025,56968001,6551288,225
148422359,56008645,6406192,391 146273987,56513788,6466941,638 148490669,56526448,6584858,202 150567779,57489568,6637699,94 150722800,56765145,6440058,196 147182978,55795905,6378367,277 150287740,56494993,6491902,1247 146017889,55958598,6598451,2149
145219058,54631674,6217259,420 152743133,56437054,6462651,113 150531840,56735576,6477111,516 148329647,56041610,6504554,569 149115178,55787310,6356920,64 152330274,57446516,6633882,47 150721874,56228577,6414182,37 148616235,56915843,6464388,77
148922839,56325617,6583064,780 151160054,56586370,6437753,148 150386095,56037474,6429918,197 147843991,55990505,6429158,474 150839443,56499815,6436487,129 150006809,56609607,6519842,1309 144590323,55875185,6419073,308 148234762,57118644,6461895,63
146942801,55860809,6318168,82 145934865,55663002,6332616,50 145075609,55831653,6395985,103 148801285,56141713,6388606,244 149525195,55705275,6375011,90 147613677,55420800,6371978,258 149976015,56039257,6417589,180 149772378,56642338,6505726,757
149162491,55611765,6349067,159 152935150,57265327,6509956,127 149467738,56860368,6537757,132 145336144,55433777,6295389,321 146738864,55603865,6319465,141 153333648,57648383,6584121,207 148741456,56207973,6390935,279 148512691,56327167,6482518,113
147602801,56702373,6558557,469 150286713,56447513,6514517,285 152447616,56993979,6487795,346 149669816,55705391,6360646,339 149825113,57184177,6530627,42 149272286,56232595,6488324,774 149554653,56583836,6495955,603 151417760,56642361,6434868,482
151191405,55942051,6383389,144 149228841,56491826,6458516,211 149834703,56678911,6677139,2172 146493698,54935217,6296654,131 150275855,56326964,6432943,156 153735050,57105970,6526486,155 151351015,56313191,6457219,770 151785128,57334785,6600087,565
144025520,55838057,6395209,578 155929920,57529163,6644205,2033 156416040,58047898,6617313,30 149256572,56442336,6521885,569 146782080,56004412,6436273,385 149511402,55985126,6428388,236 152047218,57531877,6607855,230 149519850,56324308,6425759,120
149849020,56047407,6376133,448 155411673,57618576,6599958,229 153364051,56846632,6569818,186 150285012,56306023,6438116,494 145894538,55699525,6413890,507 155371873,57575717,6591981,277 154903073,57329612,6528140,421 151733002,57202943,6572660,433
149251866,56744196,6513202,80 145155811,55140700,6416905,1521 149466527,56331191,6484485,657 152706444,57762959,6655748,18 151739842,56711039,6536527,202 146908668,56565266,6492971,92 149818315,56266276,6342128,50 147469831,56116813,6438648,124
148867015,56777625,6434260,147 145073815,55749752,6415933,59 150879796,57344936,6573273,1192 148589668,56740172,6563198,88 149901762,56301812,6478289,309 145435800,54977464,6297767,371 148874794,55939932,6407981,165 147355975,55581918,6433788,1209
145864854,55992028,6392133,93 148057148,56263108,6421101,471 149414207,55827536,6379787,332 151480289,56850076,6532453,123 151687677,57758079,6561273,329 147496448,56096796,6492242,772 150009336,57431468,6595492,462 150627805,56274512,6413674,33
143285468,55607646,6444145,155 157842118,58789907,6684104,971 149993229,56677363,6424451,41 147442868,56247086,6435538,402 144604521,55449816,6339006,30 147652698,55797642,6416726,586 145756749,55913058,6420242,374 152548715,57545993,6571903,124
149864069,56986926,6513953,90 149618009,56591684,6532455,743 149155874,56744074,6512749,260 155305885,57448944,6582351,13 155669037,58065130,6662276,13 155234243,57639036,6552717,113 151107311,56526305,6454101,286 152691693,57074086,6643507,598
148902321,56218500,6436224,19 148699665,55957826,6369311,46 147908081,55450955,6367235,616 147176962,55477232,6337746,284 148433303,56104390,6431274,72 154586048,58078630,6667272,838 149597317,56190364,6392419,331 148829978,56598113,6535702,1793
152479401,56467623,6405912,50 144030344,55928057,6484520,428 148654357,56206408,6421618,418 147080982,56333871,6474831,520 150070418,56723935,6545402,1172 151103326,56665500,6589065,683 151869327,56548731,6565665,461 149196391,56313326,6396342,64
152911921,57064620,6533401,476 148920144,57321157,6580517,91 149814531,56469524,6401179,111 149020126,56798700,6535317,88 146496166,55771884,6350897,749 150385265,57053662,6568324,115 149811730,57193773,6546181,29 147124775,55811047,6408283,328
151342235,56728608,6480757,50 153005134,57832590,6632390,100 150379325,56600223,6490501,621 149354582,56472282,6541733,913 151000495,56500200,6506052,188 153148578,56684942,6546040,910 150189457,56406502,6425801,37 152196710,56954306,6483464,279
144870875,55379657,6454585,1000 149941455,56115977,6353412,338 155915520,57464038,6548221,87 151433030,56991137,6610881,462 154261748,57092179,6415386,11 147462135,55530635,6281692,23 146523090,56097138,6388526,228 155961024,58248099,6615798,44
149612112,56408542,6443778,69 153796629,58558590,6810061,1321 149568299,56383861,6501603,887 154571535,57361966,6561291,287 148473797,55974120,6435574,527 144479795,54750525,6219288,154 148813052,56061636,6340570,398 150473794,56286249,6451713,274
150261021,57035070,6466748,267 153360510,57324467,6535438,53 148455265,56945998,6498360,224 152271496,57527409,6549038,58 148132272,56816543,6532866,586 147880725,56699351,6444771,75 152754650,56574464,6482511,191 150666705,56996442,6463518,134
151073532,56978397,6472455,317 149314195,56222710,6451653,330 149087930,56131487,6497469,1162 144676967,54712501,6230497,88 149963397,56745889,6488966,10 149696096,56361994,6510974,755 148300072,56167780,6364493,191 149110652,56891405,6520563,685
149601317,56143082,6368339,273 152129234,56690062,6479369,50 148624734,56712375,6471101,354 146614501,55934441,6408560,85 155147143,58047566,6662844,1148 154398201,57584602,6515425,592 159349958,57948798,6680881,346 150154361,56348734,6402034,527
145511871,54721824,6382402,1215 147736323,55667765,6376400,456 154041664,57682549,6602877,547 148707751,56049219,6431264,381 155672039,57413197,6595373,325 145413247,54965548,6246984,247 149094049,55827206,6474566,474 149249402,56867697,6509123,531
150256163,57553946,6505085,226 152187784,56831372,6470258,579 147651857,56179666,6583797,2238 150317802,56853345,6475235,245 143214551,54995096,6277214,534 145717917,56058733,6359355,226 152670095,57662219,6836243,2607 147970939,56117480,6442009,962
147683923,57041026,6509668,518 151392330,57183429,6497502,78 153863796,57132868,6650238,1928 150825335,56607576,6477422,11 156996036,58289506,6630327,24 152160343,57112047,6624032,900 148324413,56830865,6566352,559 150345736,56397773,6383929,72
148768452,56028250,6459110,175 148373104,56526840,6383101,112 150384583,57015806,6535439,32 151101548,56067479,6470964,7 149676839,56848114,6486636,43 148949541,56682541,6550762,997 157046431,57945757,6578443,54 151433183,56288239,6428259,797
150060143,56759405,6498939,437 148183156,56190777,6387579,664 150272193,56745306,6517520,366 154875217,56991130,6525485,544 151817097,56501973,6420419,18 145335333,55881980,6333209,53 143170134,55079859,6341855,795 151601138,56515285,6392978,105
148075016,55354160,6436648,549 150886996,56456867,6421760,311 148661359,56213503,6413290,461 149735534,56225141,6415301,51 148646636,56352474,6454645,181 151621480,56659604,6473969,50 151720904,57370062,6527525,540 151015949,56626069,6503921,838
144591869,55982028,6363684,185 148779573,56804894,6597153,696 155140415,57862740,6652191,735 148162622,55988154,6400649,143 147210058,55860862,6318298,358 149399473,56738751,6486950,159 147772409,55751413,6394366,150 145962695,55166623,6344793,453
148851590,56147781,6420413,126 149922976,56116470,6462447,236 147293377,55650927,6362091,835 150851669,56556535,6492192,983 147940667,55670100,6381273,313 147788177,56002959,6395047,897 150832056,56920361,6632550,507 149092620,56450500,6419065,303
151915239,56592657,6478606,281 151890272,56230026,6545780,480 149888213,57013174,6576752,244 148615355,56197148,6453374,826 152492770,56885014,6594300,1021 146141229,55765576,6374052,584 151257790,56397073,6513217,803 153639800,56699039,6497712,455
148763200,56164730,6453087,277 152555443,57297612,6470171,88 146240869,55661209,6359825,263 153787214,57723132,6650341,288 148568986,56004547,6291855,101 147174054,56471562,6470905,263 151469277,56871570,6570137,738 145456720,55522008,6326189,45
150386278,56310494,6510295,1402 149571606,56181996,6532407,576 152256665,56380923,6413160,120 149107258,57058437,6540752,104 153076572,57132016,6535435,122 148227774,57002192,6555010,1000 152414734,56928823,6534378,468 144312495,55937923,6317582,112
152409333,56225503,6431590,68 148964723,56503943,6481358,264 148455921,56316257,6500451,804 146391394,55661907,6427992,253 144113577,55235699,6327861,187 145353791,55202431,6358158,437 148938293,56371352,6564839,1243 147892419,56157441,6400738,172
151476587,57170043,6587549,1052 151269750,57613424,6602763,396 146208128,55565346,6371856,764 150257907,56230699,6493721,1345 148000824,56389492,6527597,61 146934560,55752070,6385494,117 149566258,56575508,6480431,540 151793417,56881901,6442480,61
146327333,55830023,6326607,48 149962074,56581076,6471472,806 147367180,55694633,6384949,38 152208445,57316503,6529065,115 149473068,55845383,6333659,319 144840621,56071667,6324928,87 143542053,54540813,6242869,61 145807097,55354483,6281334,214
151052805,56973438,6511443,1143 149079847,56352193,6436817,156 145953202,55602537,6361774,684 143183700,55264234,6262423,410 149214340,56661193,6550981,1242 149692453,56160681,6410226,416 156669946,57839234,6679778,102 149955952,57290892,6608422,1182
151779087,57330576,6568306,132 150643483,56718043,6494830,730 150327376,57241214,6605907,134 145971524,55567241,6381453,65 145727755,55880862,6363397,456 151786001,57019154,6472181,441 151606742,56350045,6460085,284 149670470,56192376,6417349,556
148862643,55422553,6394404,397 150467078,56906055,6516822,881 148323224,55614517,6421080,12 149705286,56496560,6374110,91 149380769,55961812,6405081,179 149817286,56453507,6394599,280 148860405,57111202,6556395,1221 145979175,55592588,6355007,500
152730660,57397598,6562144,69 152795966,57645471,6657620,1204 151120273,57299703,6594827,202 147530477,56172439,6459151,548 152521586,57035511,6541279,99 147506272,55463064,6327213,762 151206818,57291890,6520605,183 144720397,55231696,6292888,33
147302236,55809171,6330907,148 153148246,56915070,6545682,17 144365317,55160100,6316094,335 144477408,55269810,6411564,2071 149230290,56313214,6506213,1212 149557313,56805596,6425891,271 154785399,57588044,6574417,420 148163828,56531377,6492186,35
147483778,55793625,6366188,134 149920812,56940035,6497355,236 150012628,56688404,6510521,162 150975595,57150873,6537630,37 152022665,56933284,6507041,328 150506242,57223009,6561534,456 147003427,56026399,6385059,102 146063881,55897553,6445034,327
147882997,56322319,6426926,268 149207369,56876353,6538940,91 149431791,57421939,6633928,1242 150741495,56188496,6445332,1177 151941306,56038115,6416105,466 147773767,56324209,6397684,214 151628495,56794781,6541899,32 150851247,57169752,6479592,25
154965776,57689834,6639954,71 152175173,56479006,6476213,291 149779938,56564407,6505420,85 147230628,55757350,6352427,744 153690072,57450381,6609421,1486 145484117,55785397,6376540,167 154065248,57121185,6523373,618 147606335,56340405,6385673,358
155426614,57855581,6537013,179 151393600,56127351,6433407,48 151877880,57543468,6509017,331 153785578,57816979,6638123,189 148977785,56063636,6449942,491 146767217,55696266,6428343,36 149669645,57125422,6470611,30 147662328,56286740,6401748,85
151787309,56731116,6600539,580 151240483,57143256,6572290,624 151768475,57042733,6623421,845 149235859,56158211,6300423,11 148716951,55960757,6405617,153 152489913,56796645,6537906,898 148002969,55800428,6424070,83 149580742,56636004,6463946,562
144841916,55503391,6349878,126 153083023,57676803,6599065,35 148113495,55670464,6342372,169 150734495,56127687,6444765,322 149538103,56171237,6418139,381 150295943,56718093,6462996,9 153717210,57327727,6530835,191 151727027,57585602,6556463,841
152516357,56876761,6496583,257 148892735,56487649,6494472,84 150658894,56234819,6446085,89 146401757,55644351,6417189,77 149018521,55755738,6350251,474 150013009,56894510,6552959,47 157499652,57538133,6602571,517 150089570,56109804,6337850,128
146135273,55726100,6335366,97 149167401,56357048,6416136,112 151232550,57105781,6635302,570 155172640,57885276,6575528,84 147931224,55514739,6378237,164 148952778,56175689,6430270,587 146149970,55633067,6408914,378 149314958,56479025,6465516,169
151642399,56798116,6568464,495 145397964,55728611,6301869,44 148710614,56184512,6399102,635 148269755,55478842,6387310,201 151247776,56399864,6455333,88 151443579,57012704,6523612,264 144648230,55355911,6324094,54 153827544,57518142,6530301,76
155088466,57766666,6650965,774 152438695,56617294,6418364,391 143946537,55017928,6255890,288 158479360,58357402,6663695,348 148688054,56887053,6473808,253 155020710,57561496,6538428,101 147786092,56445398,6441574,603 155418591,57465885,6608737,491
151236260,56919391,6519356,463 151231162,56294940,6406235,57 148172046,56280221,6332619,113 153468114,57319106,6567943,112 151181795,57418562,6513526,324 147933180,55991669,6434329,1039 150813389,57066359,6499399,84 153924563,57810763,6682426,679
149259594,56374942,6349591,127 149378418,56380447,6416630,313 152079714,56730639,6528079,14 149551653,57088875,6573457,255 146931647,56108886,6401957,258 151924872,57382849,6535393,534 145759188,54866420,6298668,188 155084217,57706808,6540931,6
151054938,56114679,6470379,145 149845485,56812488,6514165,282 150108290,56488440,6517933,1216 146577312,55178390,6363405,392 146738975,55975235,6391932,423 148377962,55835109,6406748,45 150810693,56532288,6402286,214 151518435,57170783,6540933,403
148158091,56598957,6465161,249 148469822,56640371,6472506,29 148112298,56271619,6413216,310 150431882,56552188,6526033,528 148703471,55629068,6435617,52 148919524,56475265,6437488,791 148833293,56548568,6483337,37 152906223,57531228,6603606,417
146562237,56060725,6483072,1210 149481320,55928846,6388033,225 146078180,55644658,6389589,582 148743961,56019202,6326817,113 147348146,55527391,6305400,25 154193727,57628251,6601855,279 152776082,57078945,6557719,150 155057089,58424775,6755984,709
147758367,55823405,6405035,102 149053694,56539134,6421914,447 148111647,55792749,6362360,355 148371105,56218432,6492008,103 153196383,56958677,6453833,129 147474805,55990148,6473246,466 155124115,58554783,6630044,89 147075315,56261919,6511283,2042
148092308,56164176,6380970,149 146543179,55538309,6433246,833 148935926,56196055,6462765,587 145285779,55606882,6294410,14 149669219,56965665,6517202,80 150964117,56935040,6571440,804 144899826,55496378,6343435,405 150670607,56620619,6518479,1483
150410455,56348567,6577861,1428 147856031,56196397,6409236,590 154348851,57563642,6645132,290 147859537,56392667,6508444,345 146827744,55612772,6333617,344 143939488,55889826,6438885,140 154431605,57690594,6558322,600 149430635,56130703,6474426,1189
150013401,56934655,6481770,495 153803437,57030756,6514710,59 155282844,58480233,6610887,39 145970914,55976336,6377718,402 149610648,56493526,6494028,645 148701484,55837397,6355360,144 154547326,57217805,6550773,300 144512433,54961005,6278037,342
154916989,57584487,6621374,478 147599177,55878363,6477427,1383 148459723,56332284,6433737,28 155302860,58551593,6706075,472 150709564,57168464,6632365,429 149495023,57072747,6435630,83 153022490,57503977,6553542,193 148800145,56376636,6476895,236
```

---

## Appendix E.2: Extended 2,048-Window x 16-Claw `F8` Entry & Distinct-Key Sums (`9,104,097..9,106,144`)

Eight windows per line in sequential seed order `9,104,097..9,106,144`, formatted as `f8_entries_sum_16,f8_keys_sum_16,tot_entries_sum_16`. Block SHA-256: `cb51d2c12f8886d178df6b04595201d64b5ae43fb10df765f626d9e7c00bbaa4`:

```text en-2048x16
34674980,25516774,501770368 38792641,28941899,559790720 37703950,27505247,533140536 40291899,29122566,571983720 28888802,21351107,411115024 38363219,28476766,538088912 34815527,25267759,497277448 38097287,28093920,550024032
42644842,30849058,576316632 36508525,26934543,525944832 41616019,29737210,576063416 32946683,24102424,490229736 28666845,21351802,404690160 33990745,24912984,490738448 28989610,21873433,388616224 35383985,25424696,492339760
33395511,24592700,483197232 37101116,27026053,524705192 41041857,30187625,562528000 41639862,30580352,601743512 31656869,23666593,466992504 40804579,29556465,584775080 36284446,26586558,508851888 40884168,29181789,582357296
37751674,27516226,518326984 37540177,27725346,531414752 39094476,28381921,547095568 33096414,24165830,467499728 41821468,30795466,625527304 45512343,32126357,619670704 41999163,30754694,589580360 49995756,36589455,708343776
33976178,25038660,481787072 32249087,24114294,454194960 38114388,27481711,522732568 30994824,23127497,436877728 32364194,24169058,470435752 36451264,26225874,470026248 35294653,25091299,506093088 38906942,28340620,527717920
34826459,25774923,537435208 27323988,20470694,394769176 40893063,29943331,556059232 36404551,26923934,507319856 34964416,25625882,486727080 34929135,25969386,500063512 37975000,27936976,555723888 40657008,30022578,610356560
31085176,23162289,435969264 28009806,20921416,408467280 44747469,32100986,631928480 33936779,25099294,465814576 32570266,24138316,457380440 47623791,34746334,686197128 36456813,26973750,506650792 29703418,22215036,438368352
31216799,23569059,437827984 35653117,26069171,490622200 37031086,27307294,533663680 32879204,24129323,458437224 43108837,30583726,602296160 33533349,24958175,482968720 40931877,29641762,549541264 40158273,28655637,542255608
37135990,27290864,515338360 39018111,28242551,563184432 35163392,25983371,494147920 42498036,31260427,575978560 39012869,28433339,514524904 30693115,22826362,445310912 37498096,27909850,535078832 39440382,29297821,579415384
38529946,28195218,549554640 35276991,26175398,527035712 41355296,30138395,566983696 34227763,25225382,491779744 41372685,29832084,561430000 43028102,31200162,613872408 40819804,29660444,598896232 37791764,27840522,543758680
39940803,29353026,571475304 39226493,28887253,557377160 38583430,28236095,556739200 41002438,29700029,580066464 38462231,28414056,559572256 45757180,33658814,638868104 37097098,27574504,518253192 40476916,29814001,569840288
37072426,26938988,525757488 33972366,25334004,496649968 34480393,25089543,506314848 45869414,33380842,673621232 43099856,31990838,643425392 46395258,33596264,622427192 43975356,31995947,631472760 35361468,25906343,505638056
37596275,27514595,529893872 29101766,21796200,408718216 41423444,30066555,561024824 35656924,26615423,521658608 37204510,27109969,523924488 33631888,24657380,473032632 40510063,29837697,586882944 33657344,25155791,496025664
35341960,25770269,497922720 31185640,23082860,454863856 38540866,27950350,538504864 27919146,21268594,409675912 40380278,29483136,560036328 42128715,31044971,615226752 33197266,24902146,485345456 29730880,22017349,446955528
33726389,24815634,440881136 40520671,29362916,583133736 37100817,27215911,537728664 33478421,24187986,469577856 40787309,29029493,566176800 41098394,29870517,581909904 38246590,27914847,593028416 39931963,28806195,562641568
37845175,28010969,537267448 34471759,25969890,544368496 32388691,24175825,465932896 40657661,30013016,555955608 35823095,26789199,498416272 29207534,21615795,433040776 46410153,33460021,664122848 34070868,25139036,483097840
33388500,24675882,463941264 37490253,27601433,541406144 33521942,24777095,516880856 31458192,23135439,435639536 40645223,29822476,572297184 41492300,30056684,576717480 41345693,30428631,589300128 35031910,26146574,486442544
42430366,30649701,585576752 41102343,30054637,589130376 42544340,30722927,601786024 41742987,30817610,588578424 36331182,26515926,511639184 36895049,26975396,509691248 33962514,25414884,492056208 35720641,26067657,490383528
30977563,23442539,451497192 39101048,28664103,561899256 35124264,25935261,492102896 42964979,30989937,589637512 39561898,28583886,543025024 37635511,27310820,561152496 33143674,24383279,484553120 35476660,26350678,506250024
32823861,24177864,453772624 37044166,26887226,514723992 26501366,20241203,392919640 46334415,33954314,649059000 38426159,28313007,539516280 30512959,22824202,445737912 32788191,24176065,485936048 28592454,21597272,428948920
34778607,25760385,478900968 32076887,23879862,439186992 40105475,29541297,576553824 33375777,24890196,484827352 40203560,29560302,605054672 35902494,25915078,502307320 40885038,29591715,550103192 34710828,25662313,482681888
38164743,28419979,539079144 45175745,33008639,662219312 40552074,30074188,555549240 38654176,28547137,544191704 34351944,25383489,479944192 40206071,29131815,561164416 36807699,27393872,539526800 40080224,29015741,573093440
38569214,28056929,552577056 36096150,26011864,484470040 40639690,29699783,579296192 37306717,27212288,524052080 37541353,27674118,531930544 35233380,25597445,469302872 38719028,28629610,564230552 35433216,26000909,531621832
37881181,27546148,523706984 37159019,27076410,545104024 29530825,22090492,421822640 33884061,25123656,496704336 44389054,32114125,620599328 33078974,25225297,484126448 35060797,25655336,491727376 36620487,26742265,513837400
36966167,27152957,543730328 39885345,29687181,551956200 34473135,25676312,479580144 40167631,28557765,540299200 39688521,29313040,582488504 41327379,30046239,575669624 39895398,28934857,567142920 41763327,30265130,624041816
38990445,28690056,564468808 40267144,29165179,555571968 35185277,26182161,508953776 36688875,26999456,553232936 44207084,31471820,639909064 37111777,27242050,501086168 39735577,28529196,518836448 40572499,29494346,572303872
33449040,25145333,484680920 36730144,27135011,535588736 36148032,27260269,527732184 31021577,23034889,468073976 35219629,26102529,499656632 34335918,25790154,487197256 36562260,26565767,492432672 36105914,26622419,501753696
40016828,29325120,593530016 31634225,23743141,461241016 39791625,29150727,543058320 43462091,31500021,597413784 46122119,33350877,646500200 34445654,25341066,507708848 39859236,29064661,537744240 40234331,29292546,577848960
35258776,26151709,482437336 38042530,28107328,537058136 46021890,33542822,631867576 35585928,26117011,490011720 36814312,27621855,532802536 38323932,27519482,553328608 40368310,29938758,567204272 42271891,30984861,590346448
32241048,24315771,468017160 31647270,23646123,470054512 30794700,22813693,463794160 40206035,29405478,568449440 38229602,28368905,544160400 37456078,28036696,513364416 40398886,29911241,623034376 37748072,27846910,544072920
35266405,25885181,482694888 36117679,26288767,487183696 33341080,24256008,481560008 39733945,28926233,560017512 33668664,24192503,449644176 39907737,29040452,550668256 33348283,25014584,486011616 40310572,29132955,555097856
36867990,27101997,533033448 31590800,23260457,458555096 43313589,30974127,578661328 38008865,27390032,522780904 43128163,31270096,634261464 36936214,26711604,484726320 31269439,23663980,412807536 31926443,23573707,437222128
35016993,25893902,510948096 30321844,22386293,450981760 44777949,31686046,625753520 34826448,25330966,485198472 31695011,23519197,450420464 31911714,23161876,431710800 32638931,24058352,453292680 36688486,27329367,525240872
37284117,27381148,528210168 34706221,25617420,518164168 34084832,25067814,486533080 37075169,27135492,512854304 38631757,28627009,519755496 36912701,26916288,529514800 34627984,26311020,508400240 41680485,30480067,589108352
44702124,32092361,636326992 34863439,25666299,491895104 45963788,33344840,636328120 45820924,33148704,613645624 39059566,28377125,553629432 38873091,27890696,537741264 29058800,21759760,423451592 39432017,28840941,555929752
34154816,25328642,497630096 43386905,30957559,616929800 36255988,26918520,496912152 31582010,23611583,465862368 35339950,26024578,491648400 39194943,28750802,556860632 39718359,29098673,547635792 42520414,30978019,580521536
39048800,28146427,547194752 40872428,29719120,554586592 32129777,23394328,435750496 32370851,23816281,446950616 38438863,28182813,548516792 34228923,24666087,470303648 35246798,26232054,489909912 33877292,25602984,472212848
38215100,28513373,555255480 29443273,22023744,434867416 33344955,24657457,477331512 37740362,27506426,512478224 35934294,25894893,492739208 39848648,28826201,566949248 31661876,23540443,464534984 31793894,23498107,439407504
30496757,22675366,422070560 32654856,24475408,450695312 43790857,31083520,616110184 40537310,28836207,588160856 34791020,25661202,505225944 31528031,23747170,455941568 29988871,22049497,433662672 34451666,25602582,497666800
25758276,18769633,349883840 31767734,23905573,445060640 36900277,27527182,504242160 32700980,24230731,455897752 38260754,28378326,543241952 43168248,31125566,613947160 33847788,24752243,488633504 33540779,24950535,511263336
35099410,25888544,505944432 22586944,17304921,329325496 36721948,27367468,546690776 36224460,26330913,507567000 39811128,29022498,571964224 41073417,29912828,582428608 39881195,29848101,599413720 35935287,26868404,523185264
29989581,22323162,429605808 28966583,21450723,427709160 27087158,20235400,399909456 35936555,26225247,514067840 28380074,20850478,411868896 36968452,27660433,549687336 29328287,21703834,432148128 36649979,26911501,534775056
38436818,27626940,511855424 34275861,26250792,507078424 34452873,25741433,507437464 32288758,23610351,453845024 37735496,27347568,522184416 33381143,24606428,479096880 35425670,26959634,503599280 36132356,26620977,522032056
32759130,24146967,493220256 28688123,21440326,396510784 34836608,26151581,516026496 34407474,25237375,460912632 34427235,25147652,482872264 37986820,28336827,550184952 32162912,24182379,504459704 41897410,30567389,582471376
35037538,25828363,497341128 33583677,25036887,511767416 32985268,24463348,479715328 32829849,24250575,435465216 37630709,27718383,542234680 36287380,26480453,512555648 41937470,30199132,596592768 38261328,28267276,559825792
32547593,24088075,448991960 25263448,19424642,399109872 39645386,28948403,566767552 35889903,26236959,513775160 33155889,24484605,451284760 33437153,24636449,508216072 37471594,27548296,540680960 33413087,24504252,465404784
39192452,28650494,556296720 34544962,25654861,514029328 31929877,24552079,472342736 45291781,33160699,635360544 34633333,25591767,508739800 36898598,27028365,501338432 33631607,24700933,481554848 40784525,29842654,600000376
43966281,31252505,604134160 33032218,24599550,487307520 47748265,34053147,666436328 41708470,29604642,555028000 40998364,29875161,579247800 30105375,23006470,406308096 38966026,28168625,566128792 38239541,27439456,556264912
28522377,21222719,414830112 40041274,29048498,571110424 38879428,28435439,553562800 34065967,25504725,511449080 36554943,27039984,525742624 36518753,26928086,516067552 40461184,29520270,571685776 41038815,30360858,603893376
35788975,26412628,509084624 28972816,21720267,416128016 46325957,33501691,670451328 39101532,28841092,565093336 33115110,24836192,458016704 34994306,26244510,537522920 33876292,25045424,490320480 43170645,31350304,605142384
38267833,28179851,518213360 37402004,27454236,526346936 36833411,27195700,515278688 36563501,27233308,530126544 37173602,27108310,513509232 33551602,25102825,458289944 39642545,28411060,523626976 34443326,25096251,511163344
35237905,25995926,519671720 39332457,29165948,584273832 43008531,31465260,616787904 41834641,30306992,588011888 39972683,29267364,574242104 31830941,23762524,468342456 38531149,28012215,539738016 37517639,27641336,554355992
33385553,24796168,485501528 40968261,29368339,567733792 28291993,20841682,381465744 37308783,27284437,502937280 32403415,24179633,490331152 27666367,20713184,391536344 32368294,24041533,454772696 33582310,24786165,474713672
31710836,23842591,445484008 34079086,25826932,494632600 37773148,27727057,528947632 32025062,23848861,461390144 34724492,25655948,515137704 29846534,21996776,415512000 34837989,25082466,510574144 34863360,26280523,543269952
36604321,26905750,512075472 34295604,25636707,505620968 37704852,27575380,525455440 38810396,28354754,548479104 32220304,23440273,475615464 30280027,22679521,424109728 38687100,28990753,582166840 36815834,27035306,510147024
39623221,29276174,566424904 39479297,28677229,564701040 34777701,26042797,497047008 46885796,34572385,660592680 35903171,26515500,516195560 37270355,27370148,531564976 32613634,24419413,474336872 45011346,32843565,641088712
35690369,25943298,504531936 39800276,29045070,592650568 38422735,28362545,556921704 27347728,20540240,400950256 44879412,33180754,652858816 27400242,20516172,392947552 38349265,28244838,546466928 29003518,21822282,408821200
32125681,23784970,475809504 34518685,25636450,508608776 39233372,28483513,522954696 42770518,30723477,615266608 36215048,26518062,514570496 37923002,28438426,582264840 41644821,31194421,643642816 39204262,28535087,546306872
35976128,26402747,500271688 39448964,28654966,551005432 45288556,32862670,636879928 36938015,26850202,548285872 34551253,25936139,532350288 31826698,23643612,459651840 31378946,23467725,455395544 40713608,30036049,563292480
42683810,31177743,614438488 36998619,27370354,514983888 45323615,32652826,601593656 33735074,25206003,484154800 38977386,28641386,543998168 33359679,24573675,454626216 39114050,28881367,571629512 38195082,27953721,551349936
36106292,26690042,513433528 37388484,26797553,534559080 36788597,27268377,558519784 34455308,25151379,481163952 42235182,30672420,582887208 29410681,22373915,448928504 35133473,25861958,504053328 40247511,29575262,583339928
38893064,28644013,545723072 40898185,29836984,613500096 37925852,28404114,539468368 38727129,28438358,535272776 40452741,29457867,558393432 28669618,21571685,431780064 34266343,25361607,433431544 40036648,29066684,564154160
41042479,29982733,555064872 35467337,25711311,493980432 46095391,33613809,642166704 32812649,24534362,475360480 42056324,30219189,584620104 36855026,27206759,527536928 33892285,24997788,468667920 32189582,23585037,460064168
37936611,28035148,556247888 31368191,23031446,454983408 43556965,31629470,595961032 40951196,29825221,576899632 34932426,26066148,524418128 32705552,24594775,461397896 41890902,30065011,585298632 39056387,28493556,584453184
32067042,24226114,460376136 34934686,26068803,531890360 38765518,28522498,558746360 40770678,30150315,589358032 36523966,26588383,500001296 39128466,28984047,598139744 39637125,29150401,512194424 36605065,27004471,512779728
39508465,29012864,558216368 36934698,26864614,513513112 34402810,25574290,526989512 35997723,26764284,528512920 25389461,19121652,356389424 36982288,27061187,532453344 45331282,32349447,611859424 39113138,28847678,568624128
49168277,35166489,672934352 33251645,24487731,480573224 36848234,26916063,512012216 37899944,28352737,529100616 42217945,31346073,623845728 34392388,25795251,496547304 30583981,22594919,440815488 33380780,24746843,474413760
41980239,30704124,597130664 43426741,31778420,611765328 36657108,26858295,503764152 31239014,23593732,439042384 43648320,31603313,618563088 29987491,22603799,419274848 41689643,30830476,595861632 39358315,28577732,573487928
49109545,35763378,660084320 45126453,32665484,640119768 33129762,24660059,498860936 36187563,26807486,527231976 41982811,30982095,578128368 37628814,27526155,489644848 35517791,26455341,510488840 37267548,26839570,500324024
36707664,26992011,504344944 44787793,32291133,598112432 40841936,30193236,606781888 45397862,33085670,634665344 37515641,27038016,535659944 35382449,25807776,496098776 38770225,28322771,527721536 28052170,20845143,391664016
37806580,27847236,554738320 27965718,21004051,416737544 37883818,27370302,524099104 36743564,26710724,538533864 36191950,26632959,531244440 35265875,26201036,537458328 37712653,27798920,535765224 24178157,18308624,366505384
40973999,29390697,566253608 36702542,27481165,534276928 39896671,28827518,569978288 38641238,28214238,529720528 34725393,26224621,504038888 28677728,21803431,406563744 37365554,27478285,549499176 34634616,25170224,461344512
34695997,25530813,505817640 37398577,27628556,502604880 28185478,21336709,421365584 36393034,27141196,565549912 41135794,30210565,561137192 34720432,25263551,510157568 37443350,27625455,508483040 42798872,31385984,626047040
38134279,27664678,521587216 48057187,34160896,660176608 51327149,36726051,692931800 32820664,24567200,449311728 40369918,29519612,563080976 31716028,23868396,452508680 39244223,28557321,535242520 34097342,25311290,476643064
40899887,29850771,559923736 36665298,26926786,537215664 36622227,26912789,526227296 37992717,27462180,515907304 38905533,27919728,544146224 39598990,28762738,570572784 34442136,25135501,473388608 35303699,25819183,487058704
42543045,31320861,614503736 43677423,31274477,621328944 39844569,29561058,576845328 38497935,28295717,553380200 39878138,29535949,557666376 33027879,24667860,497768784 37388511,27146280,532939168 40702974,28839541,550451568
37270342,27411099,516105768 35323571,26171160,519900248 32524413,24280856,485645504 36662019,26768237,552185656 39745866,28943641,582187848 42732657,31043515,580454856 36273864,26764731,524438664 32566391,23945456,444138648
40168668,28805088,564979984 38021946,27724409,545977408 38544721,28182185,541230720 43530906,31521387,604205528 38400395,27614491,556019456 32247780,23236542,453749848 41098769,30247819,590532016 35126268,25694522,499220616
37196599,26826828,531186856 40509833,30407929,573482256 39455431,29521726,568702096 37252731,27757851,568679440 37598053,27488697,539091440 42437605,30801688,582111520 34251758,25055565,504821880 37261005,27328448,514013192
35780699,26340826,494581440 43068541,31151527,606176248 42674722,30611268,585172960 35167328,25739784,513972288 35952763,26535970,482527800 33325122,24129108,473510376 32273702,23783576,464097072 35951680,26666150,506501160
39979360,29065919,567111128 40797311,29962493,592041720 38583980,27895178,540470000 30936547,23472652,440503200 34160105,25121668,474174224 34380697,25301176,509504312 41001150,29914496,571480416 38183893,27576182,516464736
38346595,28193136,540811832 36356832,27066036,540852344 41726671,30725452,629967008 40421782,30035707,592796904 31176396,23103228,453209760 36501721,26511651,531342704 33241584,25038171,452538304 32778759,24126364,476454912
38345586,27609234,520149472 37689375,27672451,532839088 46616217,33818812,650785952 42135388,30750331,614805272 40394003,30142251,572163576 32886090,24203550,454891264 41809771,30340023,582585088 39055090,28766935,572277336
35596942,26111710,515537064 33354485,24499979,473702600 43745394,32071903,600579736 39982309,29780109,572404272 30283212,22784574,437658560 33500391,25066885,480551560 45873175,33217420,656884752 38146699,28176091,533731448
38240301,28309149,540192696 31427227,23631597,430692848 31649769,23689990,490693776 30288261,22229290,411404232 32833674,24229770,446443344 31742869,23872865,459714376 44163938,31892600,619891824 27924728,20983332,414497272
33898258,25254649,490416432 42464169,31299238,614659576 42534717,30699026,615230904 36447748,26360038,535555880 45761739,33244154,652355400 38051042,28017242,564642608 44067772,31748062,647723792 38360789,28209751,559941864
29182024,21372223,395898384 37334233,26933787,525788784 40548504,29335296,557685856 34021137,24949868,500312496 33174860,24717522,477202048 33951428,25473135,495570456 41689119,30710790,592303040 33187104,24458168,475812184
37390358,27379867,539553320 34320391,25626118,497232128 43027620,31039341,586651928 35292482,25697110,512455800 31660313,24153339,479982128 30071158,22544794,422300296 32242551,24279400,489571304 36768877,27359275,552462712
36250939,26321661,500260992 36023665,26376855,501093600 31524957,23601064,422316112 39033181,28598855,577055496 36220537,26229775,477656480 43211912,31668314,607762776 34153360,25270251,483460648 36606971,27021221,515752272
43468978,31998055,654043952 43595983,31077815,614363736 37859345,27671219,516550632 39626936,28473836,561092336 33228355,24426075,501873032 38787138,28238807,502581376 39703085,28920802,562959432 43172076,31019823,602441360
34078318,25149296,489379168 29740608,22322384,431306448 36029633,26265627,507393832 36974342,26856149,518687976 36228868,26840392,521910336 29248363,22166716,411709120 34889095,25548692,505001120 29852492,22327549,414218824
29454816,21939838,422802552 41828365,30562730,601923752 30978846,22800302,430144928 38447086,28218386,529375944 40244238,28766377,565397248 40952596,29731886,579745488 42050688,30152074,581552512 31168564,23537457,473452984
34993979,25170720,477809584 33181471,25152982,525381632 32915589,24721860,507581400 38551864,27759848,514066744 35944247,27106302,522831968 38163617,28530998,579547352 38787767,28015352,538504400 30550785,22773100,448382928
37216819,27540247,527928720 35936286,26025837,491626288 34227631,25148314,448256640 44276893,32220876,617788096 37813294,27574139,529660664 29087598,21840126,445859632 38531097,28190755,564780016 30679601,23140338,438241728
31948254,23688203,475538272 38724016,28302200,545686544 36916841,27370784,524015552 35818456,25968309,495795160 37797771,27885943,528953064 40716626,30035625,582657720 38996880,28285395,534584776 44829410,31917635,622924224
34188489,25083596,473153880 39513422,28790056,576514120 36736944,26924510,543860400 39843052,29654255,571946480 30544847,22772895,431587840 42434102,31479868,613074816 27852515,21080242,384658528 42008423,30684811,581439504
36453115,27349071,534179048 38953278,28629515,575774768 35412322,26597745,515987896 40821801,30246690,613778984 39988577,29980866,607805616 42180876,31114999,601923344 36551331,26964896,521906384 33253979,25167982,481400080
39710664,29066036,555442640 39364029,28795680,572777096 33363284,24145139,472617552 31532803,23577593,454802096 43551673,31969159,604318240 36616518,27013445,528042704 35283463,25760248,492291880 36191769,26801848,506848504
31149736,23357997,461067944 41641103,30726657,601362376 38560666,28158638,524320512 34998637,25859258,490322328 33555529,24700240,488743776 38763068,28307132,531712072 41534307,30443099,590785544 47166787,34057853,652763416
37412641,27462521,540387144 39168494,28896748,536321176 40579080,29256165,561054376 39624099,28822813,572583912 36508427,26667898,497731544 35851470,26621295,515320600 39407611,28872668,570506632 41285215,29937750,563708640
34457861,25548619,513031040 39167816,28217856,510936944 48133628,34736303,665966200 37233251,27396254,516337376 35656299,26289973,506648976 38886301,28054353,525154664 38651723,28043043,578838024 45715833,33019685,643331080
43395640,31651784,628667984 35750262,26549490,531709632 35171469,25438435,487796856 45247591,33501018,629754672 36018054,26685019,489101416 34146490,25629083,493653600 30588514,22629301,445448464 46188778,32735714,607995456
41865640,30494071,587473392 30869992,22755154,440333712 41127618,30167660,587080064 44503689,32837200,659846200 33908042,24874875,468632408 42193254,30882600,596482856 36862555,27149353,511713616 37774905,28408918,507383144
34800048,25839575,509024192 44907915,32830828,629965104 40820922,30105251,589894808 37775690,28142410,536933056 37107873,27606654,508544048 37695780,27727525,557227648 40396496,28759137,520038368 41405442,30404664,584218152
42103629,30720130,581953632 34989421,26127611,492501640 30516757,22619174,408047432 38438878,28286571,531292648 38632647,28632521,561862528 30589186,22730743,447216616 41450028,29820280,599440856 36943890,27538879,543207920
36440487,26965516,554534632 43182783,31383391,642066200 34138409,25381121,480503712 39562396,28639265,577440672 36338681,27009827,515640960 34839033,25742932,535994984 43320587,31488822,586028632 43273720,31622458,597214880
40817243,29875929,579674536 40059982,29247414,546974184 38172921,27800702,510235032 36658966,26699205,521133672 32966427,24341392,471125384 34301974,25338029,491500200 47002224,34413485,654523920 35634075,26080423,511301912
42884027,31226835,583673008 38321335,27735185,543222008 42641535,30354008,600451648 38235790,28246539,556587944 38218600,28212188,560227680 30992161,23213825,450767656 34732163,26047251,538290784 41248380,29863844,587014960
34668198,25790616,498061528 42011625,30548333,600852408 38087463,28138864,537562664 37457136,27461340,510135816 34776896,25530222,508574208 47269444,34596720,682297432 43137891,31246364,595730464 42623141,31099627,608956976
34972747,25798994,483644888 36953419,26938803,521529632 43177948,31284959,586361032 32823269,24420438,481602904 46436821,33616926,643226424 36143219,26895578,523657376 40765946,29833690,563988624 36435915,27260527,509342592
44248884,31794836,596804608 42440824,30970607,612371680 42466957,30074160,585505712 41018834,29754809,599857664 27328361,20377876,388217776 29059668,22326673,412757104 46621074,33920455,686764720 38122697,27894061,537036352
38857250,28757255,569388288 35370291,25917747,509824040 32364958,24315830,463507160 39402971,28071494,516072304 37617456,27551957,539977672 42491010,31268287,586719440 33168541,24483705,487380632 39066664,28268410,543752616
36184804,26695135,500404704 49996318,35958617,709795488 46541726,33012982,638814088 39145130,28757038,556824840 41399157,30247218,595376344 35332006,26367037,521600800 30107089,21694855,429733424 31373065,23564299,438862352
37946160,27632939,542035328 41178015,30395421,572621288 41868565,30428215,576205856 38815880,28256271,555242520 36639258,27704234,524153928 34058126,25774231,487663848 40216626,29175241,565089040 47372029,34527762,638482144
37371675,27712237,526054544 48140272,33875671,679451776 27405026,20596939,409502568 33103779,24698655,463708760 35922323,26804377,524728440 36827216,26907662,528355184 40102654,29936530,592866216 36945487,27070363,552067240
34280386,25254783,474301256 41249912,30385808,595119088 35915666,26193997,498341840 36011578,26417916,515176256 43180605,31531457,636896792 40593184,30131703,558855808 42615403,30879163,603333264 40528974,29509159,566465088
31527103,23552021,465744040 35924113,26654014,503205528 33405951,24847424,491118608 28957168,22081631,436559872 28034076,20927433,394888096 43277167,31201099,610853296 31759346,23643447,449478320 32170450,24107335,458891720
40737754,29527181,565618656 25672675,19315356,370641616 34063865,25136844,482061088 42151552,30440504,575832088 29844246,22353326,446347840 27675177,20739938,441458592 41567293,29866589,588722400 46407473,33971027,667714880
41547467,29624914,577526576 36040220,25922743,485744016 41597634,30046813,572581368 36849621,26928882,534004280 40436539,29536886,585709232 40119605,28979897,559029240 37751741,28020814,532601784 36013972,27018805,528671344
38702712,28148841,540268400 41150002,30696342,588920896 27439034,20750270,400024944 43111048,31189569,593953128 46236058,33450817,646287712 35221097,26075156,471631728 37344637,26997148,512614408 32834718,23746965,463811960
48962738,34969544,671266904 33735349,25271154,475224912 35032444,25792276,492341840 39228871,28460751,518020632 26983655,20683888,421283520 32884064,24643751,477853848 44013074,31834960,633554704 33631242,24816296,480415728
36683076,26573809,493183696 36574724,26695674,536273880 36974427,27592345,573254544 29353258,21428424,423168560 40250849,29311115,577425488 46650738,33226980,653325648 40300768,29316623,548096440 35278236,25902636,530969256
32924485,23545556,465931472 38294607,27746175,529776848 41120958,29600395,563343488 37860432,27791524,526683872 35851909,26619090,484548640 41870219,30886444,589829624 26975091,20371091,394289712 42275752,30273322,565759776
37116123,27593220,539590152 33089718,24747085,468942832 30161790,22248017,432102736 44723292,32421443,622325296 34781568,25749848,505932496 38008448,28085988,575551016 36490826,27182832,518737768 39761619,28926896,545955064
33898776,25521753,477934488 37051810,27494088,554806600 36122434,26917903,527704872 45268278,32358415,626235248 32286722,24087722,484691128 38379351,28155717,522954880 30939768,23540819,426217440 40278009,29386002,565932416
39559708,28748640,546914408 31438431,23473572,462122728 28104063,21236831,407243904 40727598,29825001,556200768 35805120,26417590,493475640 34431704,25286100,507854136 35567530,26078946,501016080 37972059,27407758,505302568
33897203,24854150,475462240 41130212,30179092,613173256 41038125,29896003,564244016 32062535,23647368,481946504 36514021,26441769,500097128 36423600,27073709,546614528 38259441,28168497,539978448 29657401,22074684,418433984
37910479,27630855,536385408 34844089,25752675,467167368 41588381,30505094,579350912 33842528,24492934,461302848 32292691,23907723,464859920 40342826,29351061,576467360 38024944,27896636,561509760 32105636,24019973,467611680
40921425,29946192,587200472 33274982,24627534,506086160 30630101,22675848,446195168 34920254,26055673,483651584 28658855,21756162,442594472 33502269,24570721,462547088 38296911,28197515,552999336 34113369,25258381,482227248
45713918,33246410,641972160 42054448,30988698,591031600 36473553,27083105,513758128 36614639,26627146,500796728 32050538,24148415,481878624 40262082,29221021,567733256 45978173,32763010,629308456 42440624,31368163,596010784
36984314,27455754,528606168 36230277,26687023,493413280 37898569,27850472,547178384 39581414,28855232,576511208 38807723,28641963,587774168 33775344,25197763,483800608 31005699,23252218,464721496 45454069,32084007,617090904
35180915,26084549,498584304 36041611,27018303,519771400 37453831,27093264,501842632 33948706,24936078,517029688 39160160,28575723,563463360 43319760,31094971,600539544 41393263,30320040,596245632 39328604,28513319,529603768
40319562,28064664,515354264 32409085,23696466,452956512 32897347,23974495,445278512 36755476,27414384,538492816 40788128,29510768,587870648 37963207,28099099,498559664 31844803,23894509,447331056 34702026,25683639,503015896
38626225,28177821,555912040 38125413,28342603,529024824 38821833,28415178,541436672 33941450,24755740,499097384 39904827,29376007,568294352 39867626,28941015,587419984 31539681,23241508,442587544 34893465,25465975,490466176
41342207,30398247,581572488 36220355,27265878,528581976 38781049,28315281,564708376 42916531,31286368,610087088 36116547,27213255,502387160 35519677,26657298,526696568 37496907,27305131,542846840 36256403,26780806,485142000
38013194,28170047,580827264 35797099,26132054,512692696 35484997,25770033,500598208 40295966,29038682,542072304 42593274,30663627,574063016 38575223,27871267,544952080 34974886,26157149,512537576 37141028,27344393,531024632
30893810,22534655,456628792 33127972,24284962,485277680 36456865,27149536,548101208 41170967,29550769,596713920 37279610,27074262,545893176 35560484,26481913,531839704 37245193,27043639,541950024 27759321,21118666,432016240
33295315,24568521,482898272 33565100,24790485,493523432 39329204,28547976,532086080 36663179,26973177,551779784 33242572,24538976,495496992 30121591,22142965,441060768 39684414,28952548,545056592 37699581,27856811,540974304
36890405,27361208,527968720 40412711,29899084,593803536 42594881,31533195,621741864 31169484,23168761,442127336 41541830,30588446,625971664 37490404,27687035,533983704 38391623,28237035,561809016 38483976,28297587,530154632
37314172,27191372,522185136 36933145,27281194,528156920 47455930,34272082,666179232 34468589,25147743,486262064 35718262,26535806,517247208 37457029,27337175,531829480 32720393,23939507,455203680 31459900,23399773,448204536
35738218,26160248,495148608 33714150,25274104,483337408 38549977,28153125,540877424 35376905,26374175,496533864 33514856,24932734,502890584 32794388,24141374,464251016 40258317,29155915,543803184 28871572,21772844,417842688
32016385,24133441,484460472 41066613,29622384,607556952 34210305,25213770,523829624 39683751,28403549,540461096 30356293,23019777,439764368 32774394,24292324,482805352 45352705,33277154,639766128 46159337,33665646,667080024
34557004,25540132,492751160 31530549,23486700,452857392 34089492,25292837,492342144 43347192,31209214,609884584 48006945,34786456,667217344 42529392,31219451,598720368 39313667,29104259,600625984 41562030,29961890,547404552
38941180,28320459,541471248 38187549,27666076,521262968 34354444,25530115,509099832 38385520,27810554,528013752 36074689,26234145,482094560 40085547,29189057,574446120 44536826,33018577,624683720 32139983,23299415,434574376
37143211,27378124,547496928 31443501,23614073,460302152 33505965,24250802,485366072 40653649,29953799,601945400 30385138,22608809,441887800 34991109,26435938,503547952 40321674,29215802,532069944 37843154,26948958,550901048
38142554,27752435,531794856 31756122,23339508,446303392 35240103,26320912,477931368 43334775,31420681,642069648 39028722,28208557,539815800 29434626,22398073,426773568 41104093,30132857,590063152 42462382,31171863,587985528
36149295,26629214,497473720 36654176,26515418,494860384 30805069,22596142,433303760 35746611,27135709,510213576 38538825,27999143,538814664 34014427,25070272,482332408 36661996,26805161,533476568 36647547,27150589,548202472
37914716,27973917,529327792 28031583,21094591,412683080 36700787,26672078,496353168 40737216,29794840,567684904 42232151,30566668,562142192 44738727,32241674,610314712 33479591,25303592,454960944 34631481,25456608,501871488
38229186,28164470,512206664 31208915,23103483,448359152 39721943,28668229,556769200 42668812,30629220,604871088 33435566,25267838,507488832 30391482,22840916,460501360 35164245,26120542,520376088 33052903,24133784,472763496
30195928,22593756,417700496 32533176,23749971,443715360 36583611,27133013,513222496 37001355,27493029,536430856 37511909,27220551,520744624 43293345,31655185,624522800 35438848,26223314,523774904 38762465,27782147,514321352
39236580,28571615,545427440 42151473,30675190,612621088 38794829,28372053,560222840 39256194,29230070,552418992 30300569,23164563,460202760 37979849,27710323,548974824 42896007,31557418,622941576 40907757,30495899,573915736
32461312,23822053,445982272 36843068,26814772,524043112 37459423,27444541,552787224 34306378,25329613,506608792 36335311,26813772,531495480 40404990,29555741,538279432 31727802,23910246,442212912 39715005,29007580,575385880
36466997,27613862,519864728 36683750,27144117,542745680 33400746,24734603,484820008 38842500,27970779,541305832 43049695,31085504,620764232 38319929,28081708,520352160 39799442,29139090,547207424 45539760,32813860,647683328
41812725,30836246,599066136 35379474,26388760,482732272 32481797,23906041,461461000 38611455,28429077,527309616 40364912,29755321,586604048 38280222,27403747,510038920 35687748,26295245,496973432 38727044,28348676,557179768
38930132,28347248,551776752 33128056,24671079,494002040 38939742,28087525,558849648 43442506,31607428,614359576 33545433,24779231,488728416 43123901,31386683,600389232 37567619,27928793,561595312 35194260,25684044,489527664
44837832,32629935,614704008 49415659,36113505,695817224 41452174,30588341,611355072 34244501,24975261,466041864 35394389,26178668,508925368 31544538,23606061,461603440 35073661,26045366,512217992 41607356,30627975,559803944
37112898,26772647,536585208 35296518,25697495,501069136 25280904,19130427,381664144 35718675,26228699,496355848 34024264,24748592,477962568 38358953,27156149,541873784 35710973,26354583,478164816 33043397,24759387,511236232
31339826,23512804,452082800 34370020,25398797,479220560 34661188,26378232,535242552 37773294,28177957,539943976 37975547,28579477,543262792 31885141,23986969,444559536 27503548,20708530,403073632 44328924,32144805,633407448
36966251,26934574,507626848 41112798,30021907,596744624 33627450,24917233,479135688 37433568,27721309,538594024 35859877,26206336,484470336 32232790,23700153,440105024 35982465,26224960,506588784 35763335,26356340,524030088
32946231,24300268,492311256 29861205,22348267,435077976 46945540,33644971,621988504 40805028,29738080,567472712 33842321,25047404,506141032 42972753,30874858,582456248 33118500,24634428,469648456 34309928,25212160,483574832
42460594,30496281,562083784 39119319,28576630,552364712 35267904,26541796,516966264 34991496,25675434,507841536 45627430,32959196,648642304 27988942,21525719,440449344 35378527,26263209,503775568 33298345,24878874,479547128
43821765,31684332,610140232 46658658,33347562,639979920 32629632,24083044,450491208 30080341,22485109,437885400 33055886,24712793,476226000 35116353,25964572,472443168 41936682,30287509,604007216 37147644,27472108,518999536
35815834,26477474,521071640 37163794,27652839,532746896 33360666,24474249,464223656 26503885,19680133,382632624 32732166,24442926,471963256 34233905,25168710,454091440 41368456,30591950,580189552 35679288,26574929,531537720
36005125,27032807,496112840 41343788,29615977,556424024 37755484,27515695,509170192 41611937,30271407,598233072 36197733,26866917,494122416 40714228,30067013,595861456 34987092,25629332,509218496 26458947,19858948,374306912
37341569,27409385,567886160 30937849,22917256,452919864 38708113,28353858,553219704 34369679,25538508,517682888 34730038,25768014,494342816 40386169,29187975,571695440 34584780,25670872,482417984 28029481,21105207,418934864
40116003,29069046,589011184 38469629,28224139,532157064 33509622,24830719,462813176 37135605,27175863,532122496 37941721,27669676,547514824 39823828,29316551,576380192 30187832,22931568,470558080 28712852,21206060,409093520
34020124,25172304,465795368 33629484,24531419,450481280 35090806,25669401,498939048 37713888,27990587,554670920 46621885,33747515,659608528 39169309,28597389,542398784 42820656,31379241,601177888 34867285,26026574,505058240
39420355,28649759,564591592 39004544,28768430,555359456 39298487,28640477,562035536 49442107,35631575,676263808 36861727,27113929,513966856 31159716,23148568,421177280 40025271,28798966,545269104 33790156,24931858,478491832
42765115,31152684,590757016 45059931,32698383,631374496 36977183,26833344,498797376 46026551,33065758,637503912 35554824,26139430,511475856 36842669,27782754,576312328 35143383,25939252,503271728 36395191,26294408,504928136
41937136,30475634,589253016 38940163,28241540,549538224 42091566,30154813,576049784 42314349,30760049,582969008 38482328,27950101,541033560 34067098,25159935,494537416 36718020,27222484,546138808 36534438,26076774,505689240
33244175,25044108,488396464 34947100,26194038,532059688 36747420,26802629,495332992 37496106,27834918,536452880 40454822,28795762,551990912 38509321,27966139,569865080 38975303,28591515,539510992 46840588,33661887,650572016
36174273,26851172,529341552 45081762,32886618,633228544 37798904,27905629,523611888 33537031,24527577,467590800 39482321,28885889,573164096 35122225,25218255,475371736 34882533,25754162,478652488 33676216,25511536,472509952
37577280,27426077,518837128 37979106,27863951,566436400 41910111,30393890,586917688 38730697,28498449,530482096 36488048,26144404,500792504 30226008,22915528,459139312 39341940,28649655,542758912 38018262,27659511,533156264
31697503,23673147,471109720 35310729,26198334,486821216 43647742,32146888,588586272 31882740,23519987,460711672 42491538,31149263,575417064 33837096,25544880,464429832 36415007,26328057,541869888 34942456,26177583,500015720
25852773,19944515,384191168 41356018,29978616,571433224 41297032,30143207,579542240 37660954,27630543,523604008 36278053,26771782,543157096 33570415,25297282,483676648 34300089,25689547,470774064 35882381,26250679,485420480
39569105,29054692,555814544 34801403,25683442,486349416 33399470,24844773,486503616 30825837,22873623,446554704 37620882,27500552,535079896 35957433,26112021,499434264 32148748,23690219,484575320 37137232,26979321,485217376
36190882,26725024,515992880 41251123,30023498,566430016 42193538,30458889,571566736 37232675,27440796,506456072 36857221,26768960,499992288 40134119,29293026,580832432 30468777,23131544,435445424 44634640,31775238,604164744
42535856,31247557,589060200 31811257,23412272,459813584 31641149,23975705,472803528 37298731,27346170,521071640 37217410,27831784,549440744 39919058,29336988,538677936 36427189,26357054,492841808 40483259,29229064,537369400
37051448,27177893,547785424 38631437,28549175,533275608 41962901,30200079,589774304 35210842,26076369,505838160 29702027,22830239,433372128 42044415,30911458,617502992 41932060,30577250,586091648 36451216,26651635,502317280
38142669,28301726,543798016 38827117,28783580,549463472 38872043,28829129,579249520 36112750,26444623,516883856 30499220,22863671,430092728 35919193,26333706,480292792 43258952,30987189,613395024 33998110,25233877,474651424
38785349,28336227,556958536 38600516,28300954,541234352 35361304,25257956,474165392 38204732,28533337,527382528 40689285,29483925,563444152 35564075,25666139,516123800 39746022,29285533,529005704 39513776,28899976,563930040
37053695,27825357,536318088 46789813,34122153,660433032 34089504,25073147,474371584 31214455,22969197,427510992 33812275,24937273,489361136 32600666,23870058,451167232 34329707,25520146,484295008 38323078,27910338,548415176
34925485,25670281,528715480 38718965,28302395,573556976 36813879,27204805,521039064 34371071,25347479,507267152 36140074,26293729,487328720 34881366,25902106,509032696 39633997,28672408,555566504 36757398,27124284,508773920
40571717,29230979,591454208 30222606,22970017,470341792 33385789,24901090,493744160 37400458,27712993,528820264 37097478,26912768,507823280 41189275,30033142,580130072 39565003,29122540,548466952 34071670,24786060,486687392
32935831,24263179,462267848 33401052,24660467,505856968 40490499,29569325,571598392 38862022,28789813,532237256 39576118,29536524,582477272 37007747,27368142,527230752 37930596,27867007,554903320 38105890,27960535,547643672
33080060,23903699,460489584 41792317,30500057,587320496 43838719,31806811,606554176 38394379,28593266,588210000 40473775,28977670,572572992 37186491,27377554,532234584 34253393,25245487,504514400 37220652,27590860,537105744
31408297,23309700,460801584 42153310,30836117,589184600 40850328,30066630,567165120 34498211,25523308,471925120 33783050,24722232,469518208 34337000,25855162,489722632 42659286,30769851,575168184 40984252,29662832,554206216
38057023,27955397,561495776 30305298,22736134,434944576 34981866,25924694,492284000 30114222,22146387,431443088 33391068,25018416,470845424 39256740,28923162,554693112 39818317,29254494,566497936 33390163,24581543,501717664
37449437,27855682,545501072 35051710,25956592,502692416 39586626,28810045,552848936 42962339,31391966,629012528 36939905,26718688,522583328 40379782,28939570,568546248 40975949,30121837,599612656 39142055,29034677,564546056
36705221,27023209,535625968 28809772,21698786,393025520 41242607,30134855,581602656 38056465,27766583,561964896 36561154,27087116,528962584 38262120,28510262,574661496 31356093,23253610,453099128 32504624,23956466,477617400
34722960,25613573,498173440 34197532,25921911,507443984 31868576,24107335,423663200 28780011,21443239,414152544 41413315,30115445,569238592 29892968,22416030,448063344 36874489,26434657,512086112 37215627,27508300,517383016
39263970,28433036,537808712 43921640,32408752,646237840 38850692,28539869,573285008 38117956,28092993,560220664 33217988,24835067,504656296 34856463,25092113,496022776 32294619,24461209,476959208 40212768,29550794,556224544
36670330,26912406,501381704 35527820,26886409,516390168 38173817,27722955,553950112 40877998,29636265,562609056 38171392,28174707,564782280 23788588,18227344,340636784 27621638,20754294,436756984 36525096,27015867,522295144
40907718,30067694,559266048 43788156,32057470,620959984 45316933,32468301,599740408 35424602,26334343,531054208 40036330,29265952,534792944 34703458,25359665,484857336 38666772,28912156,566587904 37949838,27606007,504773672
36491026,26784865,521311808 30419192,22986628,436563312 42651619,31159907,598487512 49554732,35626780,660607984 41446639,30675761,591374104 33178854,25165474,480746880 37682548,27432518,514660736 39161763,29401288,556055832
37032713,26968169,523786208 37493227,27022048,513791840 40704651,29573823,573666384 35743532,26174276,509158816 39437666,29134803,572814104 30474959,22358360,447354288 45526640,32790522,618681160 36138780,26528414,503085976
37474969,27484639,525013576 33742989,25035503,472014912 44696320,32237970,624619216 36168304,26710749,527754648 37885997,27524115,560562064 35964042,26150753,502830272 34640557,25682549,501227616 40169066,29518849,571126592
37958671,28120423,536940760 36271106,26908932,529217872 26306131,19950840,378623600 40582724,30073746,566717024 39079889,28449722,544560584 41214711,30455312,614480072 30190746,22492227,427718488 42441062,30989352,582717752
35913617,26343170,479668488 35884364,26564308,495366160 37843943,27610150,542481352 47287909,34117095,656136408 28351201,21401216,415827096 44916681,33344266,666921808 30686430,22522396,446580168 45061383,31991515,614470112
30176331,22966645,434507832 37297366,26950887,547414656 33344814,24849722,480310096 36743628,26958059,530443184 39518707,28412125,559541456 37536725,27888127,545333664 37040251,26662728,529096176 38257893,28062726,520796960
35077762,26116878,521114144 41173690,30082286,552393576 35623991,26426958,482040736 38048948,28063654,556509648 35965315,26290972,484846960 43960589,32369145,627122488 38012737,28643574,554982064 41380285,29847034,562268360
38941945,28499450,567836176 39323737,28927401,543412616 34536579,25780825,501774496 45869797,33103586,619743864 33691719,24728913,488726064 35259694,25981373,501963720 43250889,31301424,613587128 31986942,23259579,463151104
33847075,24945377,475396328 43760162,32185886,617965160 42169646,30761367,642277472 38845464,28766961,534084920 40869169,29980989,595615768 35717710,26224523,471527928 34809246,26141547,535646400 40711224,29934832,575851976
35450821,26287516,497598056 31903739,23779908,435524936 30153388,22444365,456142528 27089833,20336643,349291104 27443428,20435278,374839648 36429234,27207909,542510128 35251316,26216719,487757032 31531209,23424958,447126376
28711453,21416179,428293264 36563239,26022870,494578720 38115274,28503706,567113800 37963470,27816534,555996216 32331046,24241410,469967216 46410017,33616442,647829616 32450812,23925046,464481032 36454035,26915119,511174664
41585690,30384491,612665216 38037945,27816386,568026184 33342159,25227173,475416984 33744761,24647811,488028544 36906855,26763099,516190272 30023551,21986251,414812488 32359133,23803825,448712896 39396761,28706794,535318936
35179216,25574906,490346784 39345275,29012303,578524776 37743123,27564041,515887776 34413558,25946698,499240152 39972786,29692206,564271776 29050021,21720854,417693288 35913255,26709917,521777000 34680713,25070151,469692272
37219564,27273955,513768264 36208039,26802491,521939416 32688883,24039836,453975160 32796094,24134374,448317600 27818682,20988130,400603392 32934955,24533503,489747504 36430562,26445795,495737488 37356300,26621159,501629752
41709422,30411725,598777904 40353063,29520244,585020184 34593138,25468446,509478000 31884745,23762081,481624240 31144271,23427650,438268184 32546588,24189668,460452432 39553473,28365647,559045232 29323476,22421478,417473208
31986686,23603987,477817104 41546728,30219043,579622248 32084467,24333558,466555544 34412874,25235483,492454192 32859475,23583990,467075680 28520301,21533631,408437920 38274073,27104889,545941440 36328249,26482027,511277176
34934069,25752186,489139632 37161325,27638392,529158784 35912857,26456502,487079960 39925755,29436141,571406936 37213077,27150072,493927968 28985478,21594074,395380640 43028511,31694559,625089984 34553851,25793551,506534032
41153941,29406428,565033672 41636239,30770323,574479824 44124172,32098723,615803800 30538026,23225722,466198304 33597123,24995354,492688656 34229752,25445224,507320984 29581640,22158043,420535176 34217287,25870999,495865248
36515142,26993574,519712448 37408594,27582123,544679784 38142460,27692837,520278448 32692260,23859943,470628024 33030176,25081982,466710256 39374884,28703886,571569080 34555175,25382741,488963016 38020795,27965969,545311104
42684521,31083341,608739728 34865576,25589304,497552128 44209467,32325793,649086792 34888673,25527532,499699576 40994290,29946610,583087688 43637156,32087296,643561728 34224959,25054440,491625328 35527597,26211404,501370064
36874701,27018810,531077456 37967007,27916379,553958504 37877470,28094004,532726056 34155529,24617430,472408064 34063182,25230395,487950848 34199148,24918946,474713368 35928577,26625643,532326424 37645457,27939967,564688672
34962930,25623207,512266024 38076706,27656878,534822080 33814935,24709263,489386096 32455927,24144111,476306184 29718038,21782686,434616048 32347874,24277894,493834848 37657424,27595720,544587096 33555031,25290862,483218160
38824707,28314751,545486624 34481083,25664605,488062072 32636136,24192517,448607968 41707376,30467332,602319200 36202019,26542064,518715288 35213991,25753904,474167120 38219648,27529826,553660440 35852818,25945045,507794152
32899987,23857725,452299056 45298887,32602320,662728704 31415481,23157860,476559488 36122680,27012218,532557104 39925301,29479449,574237136 37140331,27024976,515235616 46010058,33145933,646753808 38300661,27333283,484477776
40898788,30330925,608790048 38282075,28424655,555336720 38433051,27911001,531764328 39957649,29035156,549880288 42892250,30968784,583778232 41193247,30360641,576545776 31543886,23557659,462484168 36148398,26481394,517901528
41076661,29685347,569263208 32821987,24585995,495893424 39407657,29050787,537369936 38271904,28240177,523827768 35830386,26724638,533110912 32530674,23925760,490293840 38644274,28486959,553197952 34948618,26103139,511205976
33801291,24523675,453585344 36324913,26426401,499846320 42989979,31077129,579223936 30232212,22587585,430370584 37315628,26963140,535664880 36382869,26632112,477775824 28687639,21796886,417715712 35288876,25840293,537411432
39152563,28865815,564245136 36576802,27505740,526271648 41325069,30106691,557599008 40789943,29445017,585257456 31838244,23524146,442857784 33231315,24099830,468985600 43362427,30945183,600154592 46756091,33553886,662441344
45434033,32822842,643084440 34394843,25553331,516240376 40319931,29597933,560055584 32887734,25096109,475256096 37694950,27575918,508598496 31318615,23704387,443226592 39991350,29026556,597006488 36546569,27019307,530022216
41907833,30088910,591034480 29727795,22147102,434583344 36264716,26906082,517921240 40608919,29951256,588608112 39956125,29554334,605620720 46581657,34025041,644784312 37094777,26972997,518202808 38908433,28409291,567670176
34338343,25369164,479648784 38085968,27911454,537220512 32570310,24074832,468659264 41569636,30627513,601496336 40625270,29508278,569130968 30749524,23362712,472906912 46103964,33311664,642346608 34950843,25834263,501860344
42585813,30708144,586345752 35655395,26416864,495709112 35499880,26447505,517019312 41788829,30301308,577960696 35562570,26630966,508748456 38027271,28134199,538950440 41079272,30059676,564891776 38481808,28127486,530602648
37833122,27785146,523937856 31251113,23158672,459110904 37950238,27758922,527809704 43621271,31440061,610610360 35405628,26273421,510068696 43643583,32097971,634228464 34254975,25618001,496542192 32743553,24062992,452733792
35770520,25915515,469878968 42804673,31056941,571262872 40540969,29868620,578548704 29747183,22220233,426075592 32279154,23590116,446392064 32241318,23759310,439554784 34608084,25242595,494114128 30134275,22114760,428894016
34903025,25786293,511964776 42993005,31588070,603177464 34390602,25191628,509044608 36777853,27051414,490308656 38319134,28386836,559377360 38810479,28711913,557834512 41752215,30192016,569699160 35824687,26152726,507508368
36216338,26315997,521259848 41595329,30384401,581965192 36718384,26944023,542944152 24575044,18629940,363134192 36872719,27030581,537267592 40555827,29284644,548132464 43291178,31899992,628678176 41776515,30705352,605267600
32791807,24353446,497025816 34578173,25296118,514542440 32928857,24376378,457554592 46666357,34063352,710447472 35423504,26318080,524583128 32547004,24690517,450119424 42126565,30674108,615469528 34146996,24960969,481587008
45333513,32753016,651729456 50998496,36475399,665016568 43645741,31057563,599232144 41462927,30773175,601650104 38702128,28309902,536793208 38565983,28186544,537866872 41623457,29554424,556377208 36548941,27022644,525074328
28334538,21427348,434788624 36174233,26567455,532965896 43199910,31092234,632781120 38780455,27852705,557448280 40617463,29536762,591735952 43347611,31524343,615206992 35157053,25390974,501829632 37229674,27672389,536230344
35378193,26129849,497223800 36237595,26319780,518666152 45634983,33124561,659749600 41277413,30297880,562746136 38392773,28405114,561115344 33906099,25124563,488718216 30491341,22530979,434692176 37412690,27362571,519243496
35978259,26741783,519847880 31716045,23680926,447281264 33141009,24420418,469994768 39079500,28438878,564746072 36550465,26523895,497204424 39041775,28315666,539108504 27756761,21170433,448212944 37078381,27146571,558455040
37351615,27379488,553008768 34798036,25874816,499066944 40461791,29439873,561894952 43701076,31487788,591043464 39513128,29119878,540350680 38433295,28500156,548264032 36552104,26922459,531616816 37203625,27048600,496210512
37341185,27545982,568402184 49641596,35962790,716092312 37412765,27420567,535237848 41544914,29850803,544122256 34670344,25662133,486204800 33190035,24383483,451365040 33196670,24213465,469147304 36420607,27146383,535141432
37543467,27581797,534821248 42256882,30432442,579867880 33163004,24494720,453912800 40532453,29472614,588943864 30702802,22779098,423667504 34701574,25856268,502296448 34528111,25868181,471802840 33858889,24982445,464738264
34345913,25430919,504527792 46918749,34014083,616421240 30675385,22921560,478603552 28249087,20971642,400978816 35162555,25899302,514559264 33354937,24584791,454134264 43302878,31796167,637621536 42289982,30438106,584260336
35743650,25888750,497915432 29189573,21935959,442578032 40705817,29349224,573213200 37454288,27048327,504189960 33601303,25009907,494539168 36944194,27075009,525828968 33015807,24450009,499113376 45403237,32661915,629776096
38994581,28529853,555720392 41286023,30317776,581475352 43189305,31107147,602025080 37866952,27448818,525943280 42294978,30716769,620377832 36096014,26531325,520984664 35937615,26511129,521866888 39403988,28727603,556064632
31628523,23428140,457772376 32668622,24294723,476967416 43050619,31461961,592689128 37819182,27744462,532082808 34903953,25881455,497409096 34188858,24918072,485302320 32852155,24187980,477824568 34461647,25680168,473634832
35079750,25897560,495188912 29756870,22454491,438452440 32833419,24532213,476827000 30798478,23282730,431495552 31771008,23256860,462106688 40552731,29632141,556727440 36246598,26810971,521243496 38268269,28158945,512485064
35452460,25535326,475393112 37306088,27107612,502127136 32049127,23866623,465603448 37829710,27495344,552211400 30955123,22976381,449244664 37194304,27659304,522545672 33549986,24646129,468646224 31709046,24080105,470515584
38438502,27985341,551424952 36599828,26506235,515020680 38236064,26947773,485996752 39107280,28348768,553470240 29603219,22187195,421693280 46810321,34472811,674212872 32445997,23784775,481357624 36784997,27197633,518060584
42780119,31461714,616879424 37044202,27035062,536767880 32043697,24370411,473725584 40503991,29702328,590587472 40457112,28812422,586040048 36260566,26571808,513145480 44102862,32171365,581513872 39176623,29080632,570449648
39881387,29418091,567312232 36775569,27085092,486782752 28074782,21554684,404991712 41948216,30753560,601232664 31317816,23582620,448586624 38129286,27603192,534938656 39023389,28807952,564134336 38600454,29113780,587009528
39755545,29145037,576707824 38403723,28067057,539710080 41454027,30618744,621064280 35820857,26113803,522329672 30407308,22647866,435021504 43823088,31789531,633779224 38309647,28261227,550436088 36463528,27019934,540645792
38581132,28458738,540856152 32081624,23760292,474484984 33378855,24425569,496930584 40758450,30292659,607335280 36431293,26850229,534573952 33748281,24684339,465786160 37905656,27665725,537585040 30013183,22587713,410805824
42560259,31091023,601690344 39681485,28436230,549532848 36180094,27109062,525497024 36888461,26943710,525468040 33329014,24718510,496005416 30659085,22652241,439595232 32658782,24413159,466065112 34533415,25830535,517515032
41658789,30417057,545070080 30572269,22743401,442320176 40936046,29573661,559891336 31109763,23260518,434836560 36191318,26463483,498430960 40884661,29817244,575931304 45760137,33791188,687892128 38384416,28350584,562272168
39544682,29035360,577406648 36643818,26745088,473421216 41903675,30773307,584269440 34596901,25605769,492031536 36739920,27737227,546745824 34518304,25340879,470110160 28585451,21211851,431074304 39567651,28743857,569102728
34159644,24976803,441737664 42386096,31004320,609635888 42629422,31177396,618302448 35239439,25708141,500165136 30637745,23184332,452813040 36302646,26537881,517140552 34533456,25794441,488846568 34980904,25910313,480766408
29704383,22301026,438210368 39332208,28462899,542298416 43798784,31818497,607630488 39224889,28460456,541407816 41070162,29636009,570168248 30508425,22905067,428825328 34714277,25508627,483806144 39349842,28038724,548897840
30169101,22451743,410740608 41507193,30314318,577098088 37157168,27227042,538823344 46851919,33951739,634675944 37722457,27094299,530621496 37868655,27441584,540754936 34411157,25352951,524651368 33364993,24649134,484522448
42140414,30952823,573192304 41898827,30459773,594342744 36741284,26726774,517986480 39386239,28560169,583627872 34929455,25955531,498956080 34091847,25247480,468214728 36590151,26209043,494226208 37299658,27459598,511291280
```

---

## Appendix E.3: Standalone Reproducible Ledger Aggregator

Block SHA-256: `44a6f62709e2986d9eef964fc352f874d4c4bc4af8ac6e36b70e75859e326c92` (verifies Appendices E.1, E.2, E.4, and E.5 by SHA-256 and recomputes every Bonferroni-9 bound, `DIV`, `BW`, `(GB_B, GB_C, GB_V, GB_H)`, `B_gates`, and `time_log2 = 94.089123101993`):

```python
# Standalone Appendix E.3 aggregator: recomputes every priced bound and ledger integer from proof.md!
import re, sys, hashlib
from decimal import Decimal as D, getcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as F
getcontext().prec = 100

txt = open(sys.argv[1]).read()
def block(tag, want_sha):
    m = re.search(rf"```text {tag}\n(.*?)```", txt, re.S)
    assert m, f"missing block {tag}"
    raw = m.group(1)
    assert hashlib.sha256(raw.encode("utf-8")).hexdigest() == want_sha, f"sha mismatch {tag}"
    return raw

def tq_bonf9(df):
    z = 3.0588043564590861
    g1 = (z**3 + z) / 4.0
    g2 = (5*z**5 + 16*z**3 + 3*z) / 96.0
    g3 = (3*z**7 + 19*z**5 + 17*z**3 - 15*z) / 384.0
    g4 = (79*z**9 + 776*z**7 + 1482*z**5 - 1920*z**3 - 945*z) / 92160.0
    return D(str(z + g1/df + g2/df**2 + g3/df**3 + g4/df**4))

# 1. Held-out 4,096 windows (selection-frozen 4-tuple cap WMAX, gate = 3,072)
WMAX = [160000000, 59000000, 7000000, 4000]
h_raw = block("holdout-4096-4c", "623fdbd2bac1ea485d0fa885d9d37a35ae818e1991d766be5a6bedd11ac2dd0a")
h_rows = []
for tok in h_raw.split():
    parts = [int(x) for x in tok.split(",")]
    assert len(parts) in (4, 5)
    h_rows.append(parts if len(parts) == 5 else parts + [3072])
assert len(h_rows) == 4096
rets = [r[4] for r in h_rows]
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(4)) and all(0 <= r <= 3072 for r in rets)
fr = [D(r) / D(3072) for r in rets]
mr = sum(fr) / D(4096); vr = sum((x - mr)**2 for x in fr) / D(4095)
lcb_r = mr - tq_bonf9(4095) * (vr / D(4096)).sqrt()
R_lb = (lcb_r * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
extras = [0, 16, 0, 0]
MU = []
for k in range(4):
    xs = [r[k] for r in h_rows]
    mc = D(sum(xs)) / D(4096); vc = sum((D(x) - mc)**2 for x in xs) / D(4095)
    ucb = mc + tq_bonf9(4095) * (vc / D(4096)).sqrt()
    MU.append(int(ucb.to_integral_value(rounding=ROUND_CEILING)) + extras[k])
assert str(R_lb) == "0.99998111" and MU == [149850262, 56510736, 6472945, 423]

# 2. Extended EN_F8 & MU_D panel (2,048 windows x 16 claws = 32,768 real held-out claws)
e_raw = block("en-2048x16", "cb51d2c12f8886d178df6b04595201d64b5ae43fb10df765f626d9e7c00bbaa4")
e_rows = [[int(x) for x in tok.split(",")] for tok in e_raw.split()]
assert len(e_rows) == 2048
we = [D(r[0]) / D(16) for r in e_rows]; wk = [D(r[1]) / D(16) for r in e_rows]
me = sum(we) / D(2048); ve = sum((x - me)**2 for x in we) / D(2047)
lcb_e = me - tq_bonf9(2047) * (ve / D(2048)).sqrt()
EN_LB = (lcb_e * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
mk = sum(wk) / D(2048); vk = sum((x - mk)**2 for x in wk) / D(2047)
ucb_k = mk + tq_bonf9(2047) * (vk / D(2048)).sqrt()
MU_D = int((ucb_k / D(1000)).to_integral_value(rounding=ROUND_CEILING)) * 1000
assert str(EN_LB) == "2296792.15" and MU_D == 1714000

# 3. 16,384-w 20-FIB equal-G co-hit panel (Appendix E.5)
q_raw = block("equal-g-20fib", "acf405b08603e6a0062e9eb7a8e77fc102f8e396f2a527f7fec54ef95da35253")
q_rows = [ln.split(",") for ln in q_raw.strip().splitlines()]
assert len(q_rows) == 20
nw_tot = sum(int(r[5]) for r in q_rows)
ge4_tot = sum(int(r[8]) for r in q_rows)
max_enk = max(D(r[6]) for r in q_rows)
assert nw_tot == 16384 and ge4_tot == 0 and max_enk < D("0.00231")
q4_cp = D(1) - (D(1) / D(900)) ** (D(1) / D(16384))
Q4_UB = (q4_cp * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(Q4_UB) == "0.000416"

# 4. Fresh 16,384-seed 5-carrier union SMC tail (exact 20-FIB + dominant-branch F9-biased W[9])
K_SC = 142
t_raw = block("tail-16384-blocks", "4dc0463736d48c10bafe09c4899896f6d874f7e0397ba1a70550310ed94cf283")
t_rows = [[int(x) for x in ln.split()] for ln in t_raw.strip().splitlines()]
assert len(t_rows) == 128 and [r[0] for r in t_rows] == list(range(900001, 900001 + 16384, 128))
n_t = sum(r[1] for r in t_rows); S1 = sum(r[2] for r in t_rows); S2 = sum(r[3] for r in t_rows)
mean_t = F(S1, n_t << K_SC); var_t = (F(S2, 1 << (2 * K_SC)) - n_t * mean_t * mean_t) / (n_t - 1)
mt_d = D(mean_t.numerator) / D(mean_t.denominator); vt_d = D(var_t.numerator) / D(var_t.denominator)
lcb_t = mt_d - tq_bonf9(16383) * (vt_d / D(n_t)).sqrt()
el = lcb_t.ln() / D(2).ln()
pt = -((-el) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.387420"

# 5. Exact second-order overlap DIV and 4-budget Hoeffding gate ledger
DIV_F = F(5906482, 2**33) + F(231, 200000) + F(416, 1000000) + F(3071 * MU_D, 2**40)
assert (DIV_F.numerator, DIV_F.denominator) == (7565484827379, 1073741824000000)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -42
lam = (-(D("0.61") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(3072) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(4)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(4)]
DRV_OPS = (BW + 1) * 64
H_TOTAL = B_glob[3] + (2**43)
B_gates = 256 * B_glob[0] + 1532 * B_glob[1] + 6375 * (B_glob[2] + DRV_OPS + 1300000000 + 2812 * (2**43)) + 67133 * H_TOTAL
t_val = (D(B_gates) / D(59073)).ln() / D(2).ln()
claim = (t_val * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim)) == (
    7487349174746469926161,
    [1121981235574063275875597105764, 423115612573393363042034923830, 48465199406240206382798927965, 3167148702238281125397369],
    479190347183774075274368,
    3167148702247077218419577,
    1244621636016629079259377675430760,
    "94.089123101993",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, BW={BW}, B_gates={B_gates}")
```

---

## Appendix E.4: 16,384-Seed 5-Carrier Union SMC Tail Sufficient Statistics (`900,001..916,384`)

Block SHA-256: `4dc0463736d48c10bafe09c4899896f6d874f7e0397ba1a70550310ed94cf283` (128 blocks x 128 seeds; `start_seed n S1_scaled_2^142 S2_scaled_2^284 c01_hits`):

```text tail-16384-blocks
900001 128 28488370147235688136552 7240161913845160473024597217377848822877112 1407 1444 1410 403 638
900129 128 29924597267916414872224 7790466945730547558527266996655640702163480 1501 1446 1393 350 632
900257 128 28682445335542407640036 7296532580348710369797018010556746218066454 1437 1527 1477 330 597
900385 128 29630144143412362410276 7754225775902712023812762045446801734220120 1433 1487 1429 369 715
900513 128 30137984881473334665058 7967056507558813827332952107158911399541140 1478 1467 1436 307 588
900641 128 27975369530895579653885 7046980965385740306646284062097113111297933 1397 1425 1353 340 591
900769 128 29601268624580471676705 7644497776094168541892375240139487549549939 1449 1493 1442 419 649
900897 128 28801651632809034417831 7393141221834993387217995772884990708469151 1410 1353 1391 438 578
901025 128 29962216901091221445773 8097652085291148593407578579241893561923521 1475 1377 1438 407 611
901153 128 29367690361413012142825 7723717835016125059707509537000966587951631 1441 1421 1444 313 587
901281 128 28856137563165764550436 7425863926211581717434548088336240624286674 1421 1412 1453 452 608
901409 128 28607646719358309422006 7367770196649885521302918810630657114796006 1431 1488 1393 358 671
901537 128 29065355657101996053391 7378989036662076941340018140438292331083897 1442 1393 1381 277 676
901665 128 30847696621143539237126 8653349194754189069758713394492602225607536 1433 1450 1469 333 688
901793 128 28032218617738637481117 7096689359874409403957801906788441550400531 1416 1438 1384 355 684
901921 128 28455050806760517212966 7476375026836537251545305497079424542005674 1347 1440 1430 509 608
902049 128 28135144006543897489691 7072498448356292085821636887304648598792421 1380 1396 1510 273 558
902177 128 29456045562411627539045 7871045627915532566926556865884979755122515 1451 1411 1431 451 588
902305 128 28581872974896327822878 7412903142173034961348075551530558827301516 1407 1390 1445 378 732
902433 128 29906872229163420776079 7993785535774601975315844226908741579405247 1481 1446 1502 353 738
902561 128 28874601840938331811489 7465071584510591400260858313791115956045709 1458 1362 1483 318 508
902689 128 28684761888029739030571 7355743298547003922141106210678017034193997 1389 1480 1480 317 581
902817 128 28472687844443385170816 7153710127783361324173266294091537957511214 1443 1425 1414 443 522
902945 128 29123090011957183508632 7517526457496880592332150097432684638122318 1422 1420 1416 491 578
903073 128 27824006202151833882684 6846547916660803120698480493482614449408610 1410 1475 1456 241 544
903201 128 29478365829770042380784 7729695521352438571835386808143247982631132 1458 1427 1429 364 617
903329 128 28143152032929063948878 6868655394175534400559066567240012229491744 1393 1340 1489 353 647
903457 128 29005274321459654676820 7460959927842879402799433222248390652532982 1454 1448 1465 437 598
903585 128 28067706936659283821349 7146826857000363332378111339347066035777349 1399 1434 1417 422 564
903713 128 30308567695270796439058 7998540268909631016298214829584085901720472 1516 1510 1405 497 577
903841 128 29467868442525890444945 7669377194345939113263706956809954800686705 1465 1446 1422 348 652
903969 128 28966332365454951529154 7501914331436185980316748519734051494790984 1433 1482 1381 312 623
904097 128 28676756324622974326984 7117422417796890176946079091808239949365366 1442 1406 1489 374 472
904225 128 29257864906813163170164 7654541241463517605512986865159784522787916 1441 1435 1393 492 667
904353 128 29170967028220840823298 7527813549312140362149796519297747228743548 1418 1439 1389 309 674
904481 128 30379749218791331361413 8241972242736693435298951447775483564219797 1465 1435 1405 531 594
904609 128 29056124328378620663120 7398926368769541338583802701214568688230950 1424 1386 1463 454 603
904737 128 30359788517043841329639 8268541491940591261555256417794341793842351 1429 1474 1412 400 660
904865 128 30522597119346964494439 8240162315465955141503123589460989183528733 1446 1459 1398 416 658
904993 128 31212079479566290142226 8757394456828333324498630695595253971514386 1476 1380 1504 317 577
905121 128 29118437509076152071687 7530583532283585419815745392240598290648105 1446 1500 1449 419 492
905249 128 30109327401270090268807 8202970886650305859840110419444312317893387 1544 1498 1445 350 542
905377 128 29225400107515296045527 7868525734688036141706122347768253871576965 1468 1417 1438 306 652
905505 128 29285790151891995440712 7872634554452729721142403747261024702752610 1467 1383 1380 415 630
905633 128 28115361110705185351824 6978636694509461664799255210170387122189546 1401 1386 1419 366 700
905761 128 28931288311445532373554 7534327793568873241528801806201155937019528 1408 1396 1529 386 695
905889 128 30012950784688478974840 7972509987300425933178297264385467334209068 1463 1407 1383 452 655
906017 128 29192947651035944840980 7310426520272756010831262081786081895213902 1440 1478 1462 376 670
906145 128 28426019293707126981633 7022401235630417256381059368392056615192031 1426 1397 1420 427 694
906273 128 27901874125395078016662 6904171104526784955149450872538440357254288 1387 1396 1436 379 576
906401 128 29677640660513094725570 8021751235040502190618204671706928852767464 1476 1436 1462 316 686
906529 128 28621676487244434579209 7404414195571926331894461086736914926713253 1423 1490 1472 424 588
906657 128 28810936651410863056321 7272275554278686448219866207077940350328431 1410 1473 1469 415 522
906785 128 27238990002041278300144 6813025269539519140040937898402555032877996 1399 1422 1399 404 606
906913 128 27853157913710998697100 6742135744914508788595099569214511914374322 1408 1497 1446 338 545
907041 128 30039321161186174841492 8023148001361392927529789448439530904898484 1482 1450 1459 390 717
907169 128 29491712256818650213420 7765697286386291370223438992281624948921752 1479 1492 1448 449 600
907297 128 28567036269145212095533 7080911413073487185890284405578222635649395 1427 1526 1497 450 592
907425 128 29192021514604381196581 7584270324772849723610152857360995093786905 1433 1432 1388 394 539
907553 128 29230879634269788951762 7718241662421229432459395516252871010863956 1442 1444 1436 383 540
907681 128 29261184129953345804716 7605126310104910163855137740172063324006004 1457 1393 1472 329 572
907809 128 30003355429915861299443 8121008836198175837918249589741921258499669 1465 1496 1452 374 644
907937 128 27718908643525422861256 6643382495449658860277286404975028145750108 1413 1390 1450 410 637
908065 128 29377608688008588330972 7632254650632941011669860893063309089004918 1441 1405 1437 412 574
908193 128 28350591305379700835246 7229069606012862275976264827508614885724336 1416 1481 1431 282 674
908321 128 28997938831238751101356 7522305539970794392599353771941829012640504 1450 1396 1391 360 615
908449 128 29224757243024267607083 7486729757486322540366494217956793262585559 1457 1439 1419 355 625
908577 128 28705524814585291685980 7304179943145568440998109398389502203436622 1429 1425 1386 529 601
908705 128 27048333262521433892462 6617778981542877935281670989064421251814508 1376 1427 1418 458 582
908833 128 28008955991223516941521 7046376423121129361933918692488597257898569 1416 1418 1496 298 597
908961 128 30569695624799936553860 8294563920754176784354796542728759351604528 1465 1434 1443 419 795
909089 128 31177717726915706304047 8772295416106633027990308703090384155167809 1488 1416 1414 435 557
909217 128 29824665356303970603540 7816219650484837863915017172835565432768030 1426 1451 1488 386 742
909345 128 28341839274541971721709 7516423740646230329400598203655871326337723 1414 1359 1383 304 559
909473 128 30029863185482236001961 8019168219862197449977836708229275765026635 1462 1443 1416 286 681
909601 128 28914741763456641680538 7568333848881298067287915038311712635461878 1433 1405 1416 342 540
909729 128 29907071454819557859056 8161089404979456846939612830767323285388744 1454 1395 1429 446 618
909857 128 28357614997108355803343 7187363923062919110987078864455655344939743 1398 1526 1477 299 586
909985 128 29300980596021089691919 7567991180395510677704696574394350611936967 1455 1430 1416 460 611
910113 128 30261311998137610672890 8364055305715977828471580935663852823097082 1474 1381 1444 411 648
910241 128 29388274384324480009933 7518859631714238155928640872461637392976149 1420 1383 1414 440 547
910369 128 29513508645760730327795 7773106507376492703709916858322052235286515 1485 1424 1434 396 595
910497 128 29380161928543900811262 7612303450539665293700210962606663904353120 1463 1434 1435 284 557
910625 128 31250036445327952586768 9006836202216051080975090615913288823968316 1468 1437 1467 327 577
910753 128 29522128620016081646342 7955703230345051374506974323807229685079516 1442 1441 1432 414 649
910881 128 28541359962136039382157 7172663622821751531409058260443661694020821 1435 1372 1419 422 581
911009 128 29881532422786215870849 8091904071915913162779541387621216097183735 1442 1489 1443 343 418
911137 128 29147854949376500958554 7486912184159024459491126586820668504994538 1413 1394 1405 402 684
911265 128 29138286440268073128947 7639546641232621007652336635997332740294835 1416 1408 1364 211 566
911393 128 29760303086560618007755 7946261328180473732551731472108752729488835 1470 1445 1473 340 576
911521 128 29009009113444208944525 7612114272218145007682330543421774784072439 1444 1449 1398 425 634
911649 128 30865662488192204223336 8517233074145136718686681864653261496018624 1494 1450 1493 356 550
911777 128 29246330154097317787261 7828255956202327130003218137583879532376835 1459 1421 1410 473 705
911905 128 28934325229319043494702 7495185403749162620083190791257420040218868 1424 1485 1417 496 555
912033 128 28537139848237548799582 7150952065495138891984912949850315443406268 1448 1531 1398 386 550
912161 128 29589371233135529686790 7760178620014613901628584150551122132929772 1431 1447 1426 356 687
912289 128 29319018281399608194713 7678268761362436810117260859570062135117751 1447 1462 1425 410 499
912417 128 29472165518655721914060 7734369803717286191336667150290609451560018 1430 1407 1392 461 486
912545 128 29814765115004804829119 8013613684752836851531809103285834756772467 1472 1414 1398 376 569
912673 128 29923131635736105908200 7984517238464212707797816168913043970482398 1446 1427 1445 524 634
912801 128 28923430334735068437971 7502750680339035642255372293920606177111477 1420 1400 1403 453 437
912929 128 29337167257119381167799 7607784617207760115695600607760214939152313 1474 1355 1439 427 538
913057 128 29727460506369945375654 7640882033770212431263983362723977241881822 1434 1389 1420 362 634
913185 128 29021070282569032169991 7380041123187437667326710839007660077884279 1419 1431 1509 275 699
913313 128 28986535575814417480517 7512145167914730970700517233129745036471333 1412 1457 1483 437 866
913441 128 26971053030878966519781 6404819540802444555646427355713595511443061 1345 1434 1511 409 689
913569 128 29360650347111761114392 7617415147486885309637609293347103273819004 1443 1408 1474 343 667
913697 128 29107076465841078791850 7353400748108793056767686849171925522354372 1453 1391 1440 439 638
913825 128 27720442104598268289469 6730417202675104093331155515906914702433325 1433 1462 1363 367 585
913953 128 28612707288938922485900 7179956529804367838862975302304252385482910 1430 1401 1418 352 593
914081 128 29426816101456687934199 7583259047208349412726263284542516839199723 1484 1401 1415 403 615
914209 128 29353464561805404189479 7587834047269267880339811748633769794214691 1436 1401 1421 410 634
914337 128 28108421317289679375201 6999595382118882374221015783426038388922359 1424 1519 1372 330 570
914465 128 29473259021691200396082 7792744840438111747226266761498717154485934 1461 1464 1377 425 709
914593 128 29698102876298217723547 7872426647145959164854285211199089174161009 1428 1458 1415 438 659
914721 128 28535381971698254658581 7241288186028685389353244568891468537678671 1404 1417 1451 386 585
914849 128 28525535792159923154403 7391795796798963870018020341936699967860087 1393 1460 1355 388 542
914977 128 27960498549372274983524 6811357235105330861538509458137313143629758 1401 1403 1411 320 575
915105 128 27672329983496875120369 6713851503720093175882299018118689082830621 1383 1416 1415 421 581
915233 128 27930162312656672430903 6958569350250215573100167824460848716732687 1373 1422 1480 360 583
915361 128 28432937138046437387818 7126350765030305580517342905879992870268394 1412 1448 1496 365 605
915489 128 29312295537221269729591 7636319573986206840971068522205830844856469 1425 1386 1414 445 608
915617 128 29932344747706155069436 8239697438114429984783010381476561163221738 1454 1415 1482 297 600
915745 128 31462780012493207864049 8771725983475899804893094884587098935244515 1485 1506 1446 304 626
915873 128 29184998083863297585621 7610268352133056511971292182580308781004921 1487 1431 1477 376 564
916001 128 28839919299237256260886 7252414289628866398569920248931683284829484 1415 1418 1452 292 623
916129 128 28437733090457801175964 7172295758942218665152884144618329363623770 1416 1360 1517 451 533
916257 128 30148833923000953893205 8286131771758467040014847090807129838047689 1478 1411 1440 387 609
```

---

## Appendix E.5: 16,384-`w` 20-`FIB` `equal-G` Co-Hit Panel Summary (`92,755,738,015` Key-Trials)

Block SHA-256: `acf405b08603e6a0062e9eb7a8e77fc102f8e396f2a527f7fec54ef95da35253` (`hi,fib_hex,EN,KEYS,claws,nw,E_Nk,max_Nk,ge4` across all 20 kept `FIB`s; verified by Appendix E.3):

```text equal-g-20fib
162,0x28b7f117,62955816,9906695,2315,1173,2.261275e-03,3,0
159,0x27f7f117,59634832,9187590,2865,1417,2.085831e-03,3,0
160,0x2837f117,39984256,6155352,3272,1595,1.427442e-03,3,0
158,0x27b7f117,39729824,6121326,2388,1212,1.339058e-03,3,0
161,0x2877f117,39642704,6109914,2764,1322,1.421676e-03,2,0
226,0x38b7f117,33904384,5448252,1196,584,1.282948e-03,2,0
223,0x37f7f117,32017936,5145702,1370,699,1.187715e-03,2,0
163,0x28f7f117,27731328,4663069,2021,1016,1.049847e-03,2,0
98,0x18b7f117,27548208,7274496,1166,593,1.703169e-03,3,0
95,0x17f7f117,26907552,7077888,1329,707,1.629607e-03,2,0
224,0x3837f117,21572992,3460760,1551,793,8.541404e-04,2,0
222,0x37b7f117,21318560,3426734,1185,561,7.566166e-04,2,0
225,0x3877f117,21231440,3415322,1359,695,8.433944e-04,2,0
155,0x26f7f117,19483264,3009624,1213,629,7.281125e-04,2,0
97,0x1877f117,17938368,4718592,1391,717,1.141852e-03,2,0
94,0x17b7f117,17938368,4718592,1209,560,1.037183e-03,2,0
96,0x1837f117,17938368,4718592,1539,832,1.140408e-03,3,0
227,0x38f7f117,15657312,2482786,997,506,5.803518e-04,2,0
219,0x36f7f117,10277632,1662328,614,276,3.841522e-04,2,0
99,0x18f7f117,10250496,2752512,1024,497,6.381060e-04,2,0
```
