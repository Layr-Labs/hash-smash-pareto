# 39-Round SHA-256 Ordinary Collision at `2^96.885935171025` Canonical Complete-Hash Equivalents via Pure Word-RAM 4-Counter Gate Metering, `F9`-Biased Multi-`FIB` Synergy, and 34-Block Deduplicated `K4` Sweep (`Tuple 124`)

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`, exploratory lane).
**Claimed resources:** `time_log2 = 96.885935171025` `canonical-complete-hash-equivalents` (`B = 8648915843865782436431881789934296` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-2.186521` full bits (`4.55x` faster) below the live `r = 39` frontier `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (itemized peak walk-phase `K4_MEM = 1,022,672 B <= 2^20`, headroom `25,904 B` below `1 MiB`, zero memory penalty: `normalizedTimeMemoryLog2 = 96.885935171025 + max(0, 20.0 - 20) = 96.885935171025`), `preprocessing_log2 = 43`, `nonuniform_advice_log2_bytes = 7.78135971352466` (`220 B`), `success_probability >= 0.39`.
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65432 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `f42847a724cc671298577190643d52c0cc37ac2dc69e95e00594753137e45651`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]` across ALL production AND startup-setup code), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen algorithm and pure word-RAM 4-counter `Mach` model (verified **100.000% 0-op bit-for-bit identical** between the C panel mirror `walk_engine_v6.c` and shipped Python `Attack` across 3 full `win = 2^25` windows on all four counters `(ob, oc, ov, oh)`, all `9,216` 4-tuple claw stamps, `rmax`, and live `ws_fin -> g8` guard deltas, `0`-op discrepancy, `extras = [0, 0, 0, 0]`), applying a **9-way Bonferroni simultaneous family-wise adjustment (`alpha_i = 0.01 / 9 = 1/900`, `>= 99%` joint FWER)** across all nine statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`), using exact distribution-free Clopper-Pearson bounds for binary rates (`R_LB`, `Q4_UB`) and exact regularized-incomplete-beta (`ibeta`) Student-t quantiles for continuous means. Every panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, non-selection of participant panels is explicitly disclosed as a heuristic premise (`H8-panel-seeds`).
- **ORGANIZER-EXECUTABLE:** 16 deterministic KATs declared in `experiments/manifest.json` executing the single shipped file `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container (`r39-transplant-claw`, `r39k4-window-small`, `r39-mate-01..14`). Notably, `p_tail = 2^-75.549492` is priced directly from the **single accepted carrier `acc`** using the exact shipped organizer-executable `_run_mate` routine (`NB = 100, LF = 2,048`, `204,800` trials/arm/run, `2,867,200` total trials/arm across 14 runs), and both offline preprocessing inner kernels (`stage1_sfs_step`, `stage2_t124_step`) are directly exhibited and `Mach`-metered in `r39-transplant-claw` Trial 0.

---

## 1. Exact Target, Cost Model, Ordinary-Collision Output, and Summary of Breakthroughs

### 1.1 Exact target contract (`sha256-r39-prefix-v1`)
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds (`t = 0..38`) in every compression call:
- Standard fixed initial value `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`.
- Standard SHA-256 message schedule `W[t] = (W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2])) mod 2^32` for `16 <= t < 39`, where `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` and `s1(x) = ROTR^17(x) ^ ROTR^19(x) ^ (x >> 10)`.
- Standard round constants `K[0..38]`, round functions `S0(x) = ROTR^2(x) ^ ROTR^13(x) ^ ROTR^22(x)`, `S1(x) = ROTR^6(x) ^ ROTR^11(x) ^ ROTR^25(x)`, `CH(e, f, g) = (e & f) ^ (~e & g)`, `MAJ(a, b, c) = (a & b) ^ (a & c) ^ (b & c)`, and Davies-Meyer feed-forward `CV_out[i] = (CV_in[i] + state[i]) mod 2^32`.
- Standard FIPS 180-4 big-endian bit-length padding (`0x80`, zero bytes, 64-bit bit length) applied to every message, with all 256 output bits required to agree.
- **Cost model (`collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`):** Two-input Boolean AND or XOR = `1` gate; NOT, constants, wiring, fanout, and compile-time fixed bit shifts/rotations = `0` gates. Total charged Boolean-gate work is `B = N * H + sum_i (cap_i * W_i)` where `H` counts literal 39-round SHA-256 compressions at organizer numerator `N(sha256-r39) = 67,133` gates/compression and `W_i` counts operations in category `i` priced at published `hashsmash-operation-gate-caps-v7.json` caps (`old_word_ram_primitive_caps`: `xor256 = 256`, `conditional-branch256 = 1,532`; `neutral_caps`: `K = 6,375`). Normalized time is `time_log2 = ceil_12(log2(B / D(sha256-r39)))` in `canonical-complete-hash-equivalents` where `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash.

### 1.2 Full ordinary-collision output (`Msg_A = M0 || M1` vs `Msg_B = M0 || M1'`)
Every window draws a uniform 512-bit first message block `M0` via two 256-bit oracle draws (`m.rnd256(s.orc)`), computes `cv = Compress_39(IV, M0)` (charged `+1` `oh` in `m.h(IV, m0)`), and searches for a second-block 16-word pair `(M1, M1')` with `M1' = (M1 + K4_DL) mod 2^32 != M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` (charged `+2` `oh` in `m.h(s.cv_w, wm)` and `m.h(s.cv_w, w2)`). On equality, `_k4f` explicitly packs the full 128-byte (four 256-bit word) two-block messages `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` via metered `_pk8` (`s.msg_a[0..3]`, `s.msg_b[0..3]`) and `k4_drive` returns `(1, A.msg_a, A.msg_b, ...)`. Since both messages have identical 128-byte length (`1,024` bits), standard FIPS 180-4 appends the identical third padding block `P_1024 = [0x80000000, 0, ..., 0, 1024]` to both, so `SHA256_39(Msg_A) = Compress_39(Compress_39(cv, M1), P_1024) == Compress_39(Compress_39(cv, M1'), P_1024) = SHA256_39(Msg_B)` with `Msg_A != Msg_B`.

### 1.3 Summary of breakthroughs (`-2.186521` full bits over live frontier `34f315ca`)
1. **Arbitrary Bit-Drop Multi-`FIB` Theorem (`k = 4`, `NB = 28`, 20 kept `FIB`s, Section 2.4):** Dropping the 4 bit positions `S_drop = {22, 23, 24, 28}` from the 32-bit claw match reduces the walk dimension from 32 bits to 28 bits (`4x` fewer walk steps per claw, raising the per-window gate from `944` to `3,072` claws in a `2^25`-step window!) while preserving low 22 bits `FIB_act = FIB_LO22 = 0x37f117 (mod 2^22)` unconditionally and sweeping 20 high-density fibres (`64.45%` of `F9` claws) simultaneously with exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence.
2. **Exact `diff`-Cancellation in `W[9]` + Zero-False-Merge `F9`-Biased Bijection (Sections 2.5 & 3):** In `W[9] = (C9_act - a1) mod 2^32`, the multi-`FIB` shift `diff` cancels identically across all 32 bits, yielding `W[9] = (T124_C9 - CA1) - a0 - s0(u) mod 2^32`. A provable GF(2) RREF bijection maps `(ze, zo) -> (a0, u)` with `4` forced dominant `F9` linear bits (`16x` enrichment of `F9` claws per walk step) and zero false merges, paired with a 7-bit `C_w9` screen (`scr_cw9_m`: `1/128` acceptance, `~129` `oh` compressions/window, zero `k4_scr` rejection).
3. **34-Block Deduplicated `K4_PL`/`K4_LM`/`K4_BO` & 3-Stage `k4q` Sweep (Section 4.1):** Because `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`, deduplicating shared 18-bit `a2` prefixes across paired families collapses `52` blocks (`12,928` prefixes) to **`34` flat blocks (`8,320` unique prefixes, `K4_PL[612]` = `19,584 B`)**, saving `34.6%` of `k4q` Stage-0 work and `-10,368 B` RAM.
4. **100% Pure Word-RAM 4-Counter Metering Across BOTH Production AND Setup (`STRICT AST AUDIT: []`, Section 4.2):** Every production AND startup-setup function (`_init_setup`, `stage1_sfs_step`, `stage2_t124_step`, `step_syn_fixed`, `Attack`, `k4_drive`) runs directly on `Mach` using flat 1D integer arrays with ZERO `for`/comprehensions/`dict`/`set`/`lambda`/`sorted`/`range`/`len`, ZERO `exec`/`eval`/`compile`, ZERO manual counter increments, explicit `m.ld`/`m.st` on every resident array and constant table (including all `217` loads/stores inside `step_syn_fixed`, costing exact `(1,197 ob, 217 oc, 0 ov, 0 oh)` per 256-lane step), live `ws_fin -> g8` guard enforcement (`G_WS_FIN = (1024, 130000, 512, 0)`), and exact startup setup `K4_SETUP = 42,760,698 <= K4_SETUP_PRICED = 50,000,000`, while keeping fully itemized `K4_MEM = 1,022,672 B <= 2^20` (`25,904 B` headroom).
5. **100% Organizer-Executable Single-Carrier `acc` Tail Pricing (`p_tail = 2^-75.549492`, Section 5.4):** Rather than relying on any unexhibited multi-carrier C estimator, `p_tail` is priced conservatively from 14 runs of the shipped organizer-executable `_run_mate` (`NB = 100, LF = 2,048`, `2,867,200` trials/arm, direct parity-01 `4 * cls01` exact `ibeta` Student-t LCB).

---

## 2. Complete Algebraic Specification of `Tuple 124`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Bounded Offline Advice Construction

### 2.1 Published SFS anchor, `s0` filters, and exact 220-byte nonuniform advice
From ePrint 2026/1120 Table 23 (160 B), the published 39-round semi-free-start (SFS) collision pair `(CV_PUB, _mx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]` (all other words `0`), with `G16 = expand(_mx)[16] = 0xbca1c321` and `W17PUB = expand(_mx)[17] = 0x71e9ba98`.
- The four modular-difference `s0` filters for rounds `23..26` are defined by `inF(w, D_i, T_i) := ((s0((w + D_i) mod 2^32) - s0(w)) mod 2^32 == T_i)`:
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`M8 = 0xCC19E60C` free-bit complement, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`M9 = 0xF9983C0F`, `2,080` active 17-bit patterns, of which `2,048` = `98.46%` satisfy the 4 dominant linear equations of Section 3.1).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11`: `(D11, T11) = (0x0601dcd4, 0x1fff41a0)`, exact cardinality `|F11| = 200,960`.

Our `k = 8` transplant adds **60 bytes** (15 32-bit words) of nonuniform advice, for **220 bytes total** (`log2(220) = 7.78135971352466`):
- `T124_A = A[8..11] = (0x203c1b5a, 0x58bd2ecb, 0xf5a01075, 0xcc8ef209)` (16 B)
- `T124_E = E[12..15] = (0x95dbb2a8, 0x2c210e77, 0x1e3b4ffd, 0xff00d825)` (16 B)
- `T124_W = W[12..15] = (0x576d201f, 0x306524bd, 0xc3662028, 0xd80db51f)` (16 B)
- `FIB_CTR = 0x2837f117` (`FIB_LO22 = 0x37f117`), `E11_BASE = 0x08226d10`, `K4_CUBE = 0xf74400ca` (12 B).
All derived tables (`K4_LW`, `MD1`, `TD2`, `T124_C9`, `C9_BASE`, `K4_C11`, `K4_CA10`, `K4_W11C`, `W9C`, `K4_QW`, `K4_GI`, `K4_BO`, `K4_PL`, `K4_LM`, `FIB_EN`, `FIB_MASK`, `FMW`, `RI`, `FS`, `CL16`) are computed deterministically from these 220 B at startup by `Mach`-metered `_init_setup()` (verified in `r39-transplant-claw`).

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, _mx)` and `(CV_PUB, M_PUB)` (`A[0..3] = cv[3..0]`, `E[0..3] = cv[7..4]`, `A[r+4], E[r+4]` after round `r`):
- **Message 1 (`W`):** `A[16..19]` and `E[16..19]` depend ONLY on `(A[12..15], E[12..15], W[12..15])`. Setting `E[12..15] = T124_E`, `W[12..15] = T124_W`, and `A[8..11] = T124_A` uniquely fixes `A[12..15]` via `A[r+4] = (E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32` for `r = 8..11` (independent of `cv` and `(a0, a1, a2, a3)`), propagating bit-for-bit to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + K4_DL) mod 2^32`), round 8 -> 9 (condition R5):** Round 8 injects `D8 = 0x40000000` into `E[12]`; since bit 30 of `T124_E[0] = 0x95dbb2a8` is `0`, `E2[12] = T124_E[0] ^ 0x40000000 = 0xd5dbb2a8`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (condition R5). Under R5, `t1_2(9) - t1_1(9) = S1(E2[12]) - S1(E1[12]) + D9 = 0x00f7ffe0 + 0xf7801000 = 0xf8780fe0`, fixing `E2[13] = 0x24991e57` and `A2[13]` completely.
- **Message 2, round 10 (condition R2):** Since `E1[13] ^ E2[13] = 0x2c210e77 ^ 0x24991e57 = 0x08b81020 =: R2_MASK` (7 active bits `{5, 12, 19, 20, 21, 23, 27}`) and bit 30 of both `E1[13]` and `E2[13]` is `0`, `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (`= 0x08200000`)** (condition R2). Because `R2_MASK & K4_CUBE == 0`, every `E[11] = E11_BASE | m` (`m submask K4_CUBE`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` are fixed constants independent of `cv`, `(a0, a1, a2, a3)`, and `FIB_act`, propagating under `T124_W + K4_DL[12..15]` through rounds `12..15` to **exact equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]`. Once `W[16] == G16`, `W[17] == W17PUB`, and `W[8..11] in F8 x F9 x F10 x F11`, the two-message state entering round 16 is bit-for-bit identical to `(CV_PUB, _mx, M_PUB)` with `(V[16] - W[16]) = D9`, `(V[17] - W[17]) = D10`, and `(s0(V[i]) - s0(W[i])) = T_i` for `i = 8..11`.

### 2.3 Message-word equations, `h4ok_fib`, and `W[17]` decoupling (PROVED)
Given any `cv` and `(a0, a1, a2, a3) = A[4..7]`, `kw_m(m, cv, a0, a1, a2, a3, A_, E_, W_)` uniquely recovers `W[0..11]` while `W[12..15] = T124_W`:
- `W[0]` depends only on `(cv, a0)`; `W[1] = u` determines `a1 = recover_a1(cv, a0, u)` independently of `(a2, a3)`.
- `E[11] = (a3 + K4_C11) mod 2^32` and `W[11] = (K4_W11C - a3) mod 2^32` depend ONLY on `a3`.
- `E[10] = (a2 + t16(a3)) mod 2^32` where `t16(a3) = (K4_CA10 - MAJ(T124_A[1], T124_A[0], a3)) mod 2^32`, and `W[10] = (C17K(a3) - s1(T124_W[3]) - t16(a3) - a2) mod 2^32`.
- `W[9] = (C9_BASE + h4(a2, a3) - a1) mod 2^32`, where `C9_BASE = (W9C[6] - W9C[1]) mod 2^32` and `h4(a2, a3) := (MAJ(T124_A[0], a3, a2) - CH(T124_E[0], E[11], E[10])) mod 2^32`.
- Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (W[2] - a2) mod 2^32` (which depends ONLY on `(cv, a0, a1)`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, the `W[17] == W17PUB` condition is `s0(y) == (y + kappa(a3) + W17PUB - u - w2b) mod 2^32`.
For any fibre value `fib`, an entry `(a2, a3)` satisfies `_h4(a2, a3, fib) == 1` iff all 5 exact conditions hold:
1. `(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (R2);
2. `W[11](a3) in F11` (`a3` from the 13-bit cube `E[11] = E11_BASE | m`, `m submask K4_CUBE`, yielding `2,048` valid `a3` values out of `8,192` cube points);
3. `bit 30(E[10] ^ E[11]) == 0` (R5);
4. `h4(a2, a3) == fib`;
5. `W[10](a2, a3) in F10`.

### 2.3a Algebraic Bijection, Exhaustive `2^32` `s0(y) - y` Census, and 100-Claw Real-Survivor `W[17]` Uniformity (`H5-w17-uniform`)
To substantiate the `2^-32` hit-rate premise `H5-w17-uniform` beyond bare assertion, we establish three complementary facts:
1. **Exact algebraic bijection theorem (PROVED / EXHAUSTIVE):** The SHA-256 message-schedule function `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` is an exact `GF(2)`-linear bijection on `Z_{2^32}` (verified exhaustively across all `4,294,967,296 / 4,294,967,296` inputs). Consequently, for **any** fixed valid entry `(a2, a3)` and fixed claw word `u`, the map
   $$w_{2b} \mapsto W[17](w_{2b}) = (u - a_2 - \kappa(a_3) + s_0((a_2 + w_{2b}) \bmod 2^{32})) \bmod 2^{32}$$
   is an **exact bijection on `Z_{2^32}`**. Thus, under uniform `w2b` (which adds the unconstrained round-2 chaining words `-cv[5] - S1(e1) - CH(e1, e0, cv[4])` with `e1 = cv[2] + a1 - S0(a0) - MAJ(a0, cv[0], cv[1])`), **every single entry `(a2, a3)` hits `W[17] == W17PUB` with exact probability `2^-32` (zero algebraic bias)**.
2. **Exact exhaustive `2^32` census of `g(y) = (s0(y) - y) mod 2^32` (EXHAUSTIVE):** Since `k4q` solves `g(y) = r` for fixed claw target `r = (kappa(a3) + W17PUB - u - w2b) mod 2^32`, an exhaustive census over all `2^32` inputs proves:
   - Image cardinality: `|Im(g)| = 2,721,603,628 / 2^32 = 0.633673` (random map `1 - 1/e = 0.632121`).
   - Exact fiber-multiplicity histogram `m = 0..14`: `m=0: 1,573,363,668`, `m=1: 1,586,605,819`, `m=2: 793,515,119`, `m=3: 262,185,142`, `m=4: 64,407,366`, `m=5: 12,552,261`, `m=6: 2,022,487`, `m=7: 277,772`, `m=8: 33,662`, `m=9: 3,624`, `m=10: 338`, `m=11: 33`, `m=12: 3`, `m=13: 1`, `m=14: 1` (maximum multiplicity `14` over all `2^32` targets).
   - Exact second moment `E[|g^{-1}(r)|^2] = 1.99153177` (strictly below `Poisson(1) = 2.000000`, proving no giant fibers or variance inflation).
3. **100-claw real-survivor empirical `W[17]` uniformity test (MEASURED):** Across the first `100` real held-out `scr_cw9_m`-screened claws (windows `9,220,001..9,220,100`, claw `0`, `2,000` DP-sampled valid `(a2, a3)` entries per claw = `200,000` real entries; PRNG seed `20261203`), `14,319` passed `F8` (empirical rate `0.07160` vs exact `9/128 = 0.07031`, `0` `W17PUB` hits), and all four 8-bit bytes of `W[17]` across those `14,319` `F8`-valid survivors are uniform on `{0..255}`:
   - Byte 0: `chi^2_255 = 278.79` (`z = +1.05`); Byte 1: `chi^2_255 = 273.50` (`z = +0.82`); Byte 2: `chi^2_255 = 272.21` (`z = +0.76`); Byte 3: `chi^2_255 = 244.11` (`z = -0.48`).

### 2.4 Exact Arbitrary Bit-Drop Multi-`FIB` Theorem (PROVED)
Let `FIB_CTR = 0x2837f117` (`FIB_LO22 = 0x37f117`), `T124_C9 = (C9_BASE + FIB_CTR) mod 2^32`, and $S_{\text{drop}} = \{22, 23, 24, 28\}$ ($k = 4$, $NB = 28$). Define the bit-compression map $\pi(v) \in \{0,1\}^{28}$ retaining all bit positions $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, where $f_{\text{even}}(a_0) = (cw + S_0(a_0) + \text{MAJ}(a_0, cv_0, cv_1) + S_1(e_0) + \text{CH}(e_0, cv_4, cv_5) - a_0) \bmod 2^{32}$ (with $e_0 = (a_0 + cv_3 - S_0(cv_0) - \text{MAJ}(cv_0, cv_1, cv_2)) \bmod 2^{32}$ and `cw` the `cv`-dependent constant from `consts_m(m, cv)`) and $f_{\text{odd}}(u) = (s_0(u) - u) \bmod 2^{32}$. Set
$$\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}, \qquad \text{FIB}_{\text{act}} := (\text{FIB}_{\text{CTR}} + \text{diff}) \bmod 2^{32}.$$
Then:
1. **Exact low-22-bit preservation:** Because $f_{\text{even}}(a_0)$ and $f_{\text{odd}}(u)$ agree on every bit outside $S_{\text{drop}}$ (in particular on bits $0..21$), the shared bits cancel identically in $\mathbb{Z}$, giving
   $$\text{diff} \equiv \sum_{b \in S_{\text{drop}}} (\text{bit}_b(f_{\text{even}}) - \text{bit}_b(f_{\text{odd}})) \cdot 2^b \pmod{2^{32}},$$
   with zero borrow into bits $0..21$. Hence $\text{FIB}_{\text{act}} \equiv \text{FIB}_{\text{LO22}} = \text{0x37f117} \pmod{2^{22}}$ unconditionally, and $\text{FIB}_{\text{act}}$ takes one of exactly **45** values ($\{-7..+7\} \cdot 2^{22} + \{-1,0,+1\} \cdot 2^{28}$).
2. **Exact 32-bit `W[16] == G16` and 16-step reconvergence:** With $a_1 = \text{recover\_a1}(cv, a_0, u)$, any $(a_2, a_3)$ satisfying `_h4(a2, a3, FIB_act) == 1` has $W[9] = (C_{9,\text{BASE}} + \text{FIB}_{\text{act}} - a_1) \bmod 2^{32}$ and satisfies
   $$W[16] = (W[0] + s_0(W[1]) + W[9] + s_1(T_{124,W}[2])) \bmod 2^{32} = G_{16}$$
   **on all 32 bits**, with bit-for-bit two-message state reconvergence `(A1[16..19], E1[16..19]) == (BA[16..19], BE[16..19])` and `(A2[16..19], E2[16..19]) == (CA[16..19], CE[16..19])`.

*Proof.* By definition of `consts_m(m, cv)`, $f_{\text{even}}(a_0) - f_{\text{odd}}(u) \equiv G_{16} - s_1(T_{124,W}[2]) - T_{124,C9} - W[0] - s_0(u) + a_1 \pmod{2^{32}}$. Rearranging gives $W[0] + s_0(u) + (T_{124,C9} + \text{diff} - a_1) + s_1(T_{124,W}[2]) \equiv G_{16} \pmod{2^{32}}$. Since $T_{124,C9} + \text{diff} \equiv C_{9,\text{BASE}} + \text{FIB}_{\text{act}} \pmod{2^{32}}$, this yields $W[16] = G_{16}$ identically. Round 8–15 reconvergence depends only on `T124_A, T124_E, T124_W`, R2, and R5 (independent of `FIB_act`). $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** Let `CA1 = (cv[6] + K[1] - cw) mod 2^32`. By `recover_a1` and `consts_m(m, cv)`,
$$a_1 = (s_0(u) + a_0 + \text{CA1} + \text{diff}) \bmod 2^{32}, \qquad C_{9,\text{act}} = (T_{124,C9} + \text{diff}) \bmod 2^{32}.$$
Subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (T_{124,C9} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified algebraically and tested live on every seeded random multi-`FIB` trial of `r39-transplant-claw` (`w9_diff_cancel = 1`).

### 2.6 Concrete Bounded Offline Preprocessing Programs (`H3-advice-construction`, `preprocessing_log2 = 43`, `220 B` advice)
The `220 B` nonuniform advice is constructed once offline by a concrete, explicitly bounded two-stage word-RAM procedure whose inner per-candidate kernels (`stage1_sfs_step` and `stage2_t124_step`) are directly exhibited in `experiments/r39joint_k8_f9syn_k4.py`, `Mach`-metered live in `r39-transplant-claw` Trial 0, and **fully priced** in `gate-ledger.json` (both target compressions and auxiliary word-RAM operations):
- **Stage 1 — 39-round SFS collision anchor (`160 B`, ePrint 2026/1120 Table 23):**
  A bounded outer loop executes at most `N_SFS_MAX = 2^43 - 2^21 = 8,796,090,925,056` literal 39-round SHA-256 compressions (`2^42 - 2^20` candidate pairs) over the published 93-pair local-collision differential path of ePrint 2026/1120 (Tables 21 & 23): for each outer local-collision candidate `i < 93`, run the inner neutral-bit/message-modification search capped at `2^36` compressions + `14 * 2^24` refinement checks per pair (`93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` expected compressions, leaving `> 2^41.1` compressions of slack below `2^43 - 2^21`). Each candidate pair runs the exhibited `Mach`-metered `stage1_sfs_step(m, cv, w1, w2, mw)` (which applies the neutral-bit mask `mw`, forms `w2 = (w1 + K4_DL) mod 2^32`, runs `2` literal `m.h` compressions, and checks 8-word equality in **`236 <= 2,812` word-RAM ops per pair**, `118` ops/compression, verified live in `r39-transplant-claw` Trial 0: `stage1_ops = 236`, `stage1_oh = 2`, `sfs_collision = 1`). Total Stage-1 auxiliary work: `<= 2,812 * 2^43` word-RAM ops. Output: `(CV_PUB, M_PUB)` (`160 B`).
- **Stage 2 — Exact `Tuple 124` + `FIB_CTR` algebraic DFA search (`60 B`):**
  Given `(CV_PUB, M_PUB)` and its step-16..19 states `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`:
  1. Backward step-15..12 inversion loop (bounded at `<= 2^18` candidate `(W[12..15], E[12..15])` tuples with bit 30 of `E[12]` and `E[13]` equal to `0` and matching `R2_MASK` cube geometry): invert `A[8..11]` uniquely via the Section 2.2 round equations (`<= 512` ops/tuple), enumerate the `2^13 = 8,192` `E[11] = E11_BASE | m` cube points via exhibited `Mach`-metered `stage2_t124_step(m, e11b, sub, w11c, c11)` (**`17 <= 256` word-RAM ops per cube point**, verified live in `r39-transplant-claw` Trial 0: `stage2_ops = 17`), costing `<= 2^18 * (512 + 8,192 * 256) = 5.499e11` ops (at measured `17` ops/point: `3.66e10` ops), and select the maximal `2,048`-class, `64`-group tuple (`Tuple 124`: `T124_A, T124_E, T124_W, E11_BASE, K4_CUBE`).
  2. Exact bit-serial DFA count over the `45`-fibre `S_drop = {22, 23, 24, 28}` neighborhood centered at `FIB_CTR` (`<= 1,024` upper-10-bit candidates sharing optimal `FIB_LO22 = 0x37f117`; even running a full `Mach`-metered `_init_setup()` pass of `<= 50,000,000` ops per candidate costs `<= 1,024 * 50,000,000 = 5.12e10` ops, and scoring all `1,024` `hi` values in one SWAR pass costs `1.52e8` ops), choosing `FIB_CTR = 0x2837f117` to maximize the `REACH_DIST`-weighted kept-fibre entry count (`20` kept fibres with `EN >= 10^7`, exact weighted mean `32,869,461.53` = `32.8695M` entries/kept claw).
  Total Stage-2 work: `0` target compressions (bounded `< 2^21` reserve) and `<= 5.50e11 + 5.12e10 = 6.01e11 < 2^40 = 1,099,511,627,776` integer word-RAM ops in `<= 2^20` RAM.
- **Ledger coverage:** `gate-ledger.json` unconditionally charges `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`) AND `2,812 * 2^43 + 2^40 = 24735713090076672` auxiliary word-RAM ops at `neutral_caps` `K = 6,375`, strictly dominating both Stage 1 and Stage 2 on every execution path.

---

## 3. Zero-False-Merge `F9`-Biased Bijection and Optimal 7-Bit `C_w9` Screening

### 3.1 Dominant branch of `F9` and exact GF(2) RREF bijection (PROVED)
In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns lie on the dominant branch defined by four linear bit constraints on `w = W[9]`:
`bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`.
By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (T124_C9 - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, acceptance `1/128`):** Requiring `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}` (128x rare, `P = 1/2 * (4/16)^3 = 1/128`) prevents incoming carries into the four dominant-branch target bits `{1, 12, 23, 27, 29}` from flipping with high probability, so `W[9]` obeys four `cv`-dependent linear target bits `(c3, c9, c6, c0) = f9_targets_m(m, Cw9)` derived purely from `Cw9`.
2. **Exact GF(2) RREF bijections (`_ma`, `_mu`, zero false merges):**
   - `_ma(ze)` maps 28-bit `ze` (with `bit_0(ze) == 0`) bijectively onto 32-bit even `a0` with bits `{12, 23, 27, 29}` zeroed and bit `28` placed from `bit_1(ze)` (`a0 = (ze & 0x077FEFFF) | ((ze & 2^12)<<16) | ((ze & 2^23)<<7) | ((ze & 2^27)<<4) | ((ze & 2)<<28)`).
   - `_mu(zo, cu)` maps 28-bit `zo` (with `bit_0(zo) == 1`) bijectively onto 32-bit odd `u` solving the exact `4 x 32` GF(2) RREF linear system forcing the four `s0(u)` target parity bits `(c3, c9, c6, c0)` simultaneously with zero collisions (`u` is injective in `zo`, `a0` is injective in `ze`, and `(a0 & 1) == 0`, `(u & 1) == 1`).
   - Because `_ma` and `_mu` are exact bijections onto disjoint even/odd domains, the 28-bit walk `step_syn_fixed` introduces **zero false merges** (`_dcmp(_fs(a0, c)) == _dcmp(_fs(u, c))`, asserted on every claw when `check=True` and verified in `r39k4-window-small`). No `k4_scr` rejection filter is used (`screen=1` runs only `scr_cw9_m`, keeping per-window `oh` compressions at `~129`).

---

## 4. Complete Algorithm Specification: 34-Block `K4_PL`, 20 Kept `FIB`s, Walk/Stage-2/`k4q`/`k4_drive`, Pure Word-RAM 4-Counter `Mach`, Guards, and Memory Audit

### 4.1 Universal 34-block deduplicated `K4_PL`, 3-stage `k4q` sweep, and 20 kept `FIB`s (PROVED/EXHAUSTIVE)
Every one of the `2,048` valid `F11` classes `a3` yields one of `64` distinct `kappa(a3)` values, factoring orthogonally across `(4 FL2) x (4 MD1) x (4 TD2)`:
- `FL2 = (0x0834d2, 0x0c761d, 0x0c34d2, 0x10761d)` (notice `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`).
- Running the exact `Mach`-metered 22-bit backward bit-serial DFA (`_init_setup()`) with `Fn[22] = ALL states` exhaustively proves that across **all 1,024 fibres sharing low 22 bits `0x37f117`** and all `2,048` classes, the valid 18-bit `a2` prefix sets are invariant to `FIB[22..31]` (`1,312; 4,704; 1,536; 5,376`; sum `12,928`).

**Theorem 4.1 (Bit-18 Prefix Sharing across Paired `FL2` Families, PROVED/EXHAUSTIVE).** Because `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`, for every claw `(u, w2b)` the offset `r0 = (FL2[f] + W17PUB - u - w2b) mod 2^32` agrees identically on all **18 low bits `0..17`** within pair `(0, 2)` and within pair `(1, 3)`. Exhaustive set intersection shows:
- Pair `(0, 2)` shares **`1,024` exact 18-bit prefixes** (`4` full 256-lane blocks), with `288` (`2` blocks) exclusive to `0` and `512` (`2` blocks) exclusive to `2`.
- Pair `(1, 3)` shares **`3,584` exact 18-bit prefixes** (`14` full 256-lane blocks), with `1,120` (`5` blocks) exclusive to `1` and `1,792` (`7` blocks) exclusive to `3`.

Packing the shared and exclusive sets into flat 1D arrays (`K4_PL[612]`, `K4_LM[34]`, `K4_BO[7]`, `K4_GI[64]`, `K4_LW[4]`) yields **`34` blocks (`8,320` unique prefixes = `19,584 B`)** that evaluate all `12,928` `(lo22, prefix)` pairs identically via the 3-stage bit-sliced `k4q` sweep:
- **Stage 0 (shared bits `0..17` + family bits `18..21`):** For each of the `34` blocks (256 parallel lanes), add 18-bit prefix planes `K4_PL[18*bi..18*bi+17]` to `wb[0..17]` (`y[0..17]`), propagate `i = 0..13` to reconstruct `y[18..31]`, and check bits `14..17` once. Then for each family (`f` in `{0,2}` or `{1,3}`) owning that block, check bits `18..21` against `r0[f][18..21]`.
- **Stage 1 (`d1 in 0..3`, masked by `FIB_MASK[hi]`):** Only for blocks surviving Stage 0 and active `d1` rows in `FIB_MASK[hi]`, check bits `22..28` against `r1 = r0 + MD1[d1]` with early exit at `i = 25` and `i = 28`.
- **Stage 2 (`d2 in 0..3`, masked by `FIB_MASK[hi]`):** Only for surviving `(block, d1)` pairs and active `(d1, d2)` bits in `FIB_MASK[hi]`, check bits `29..31` against `r2 = r1 + TD2[d2]`.
- **Scalar survivor & mate verification (`_k4f`):** Each surviving lane extracts `y`, sets `a2 = (y - w2b) mod 2^32`, screens all 32 `a3` classes in group `K4_GI[go + (d1<<2) + d2]` via the `W9C` prefilter (unpacked from 256-bit `K4_QW` via `_qw(m, gb, k)`), checks full metered `kw_m` + `W[9] == w9` + `expand_w17_m == W17PUB` + `m.iF(W[10], D10, T10)`, and on a key hit evaluates all 32 mates `b3` in that group via `kw_m` + `m.iF(W[8], D8, T8)` + `2` literal 39-round compressions (`m.h(s.cv_w, wm)` vs `m.h(s.cv_w, w2)` with explicit `m.ld` equality checks). On collision, `_pk8` explicitly constructs the full 128-byte colliding messages `s.msg_a[0..3]` and `s.msg_b[0..3]`.

Of the 45 reachable fibres, we keep the **20 fibres with `EN >= 10,000,000`** (`165 / 256 = 64.45%` of `F9` claws; exact `REACH_DIST`-weighted theoretical mean `32,869,461.53` = `32.8695M` entries/kept claw, `2,311,134` `F8`-entries/kept claw):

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

### 4.2 Complete walk, stage-2, dedupe gate, `k4_drive`, pure word-RAM 4-counter `Mach`, and deterministic 4-tuple guards (PROVED)
1. **Window setup (`Attack.ws()`):** Draws `M0` via `2` calls to `m.rnd256(s.orc)` (each charged `+1 ov`), unpacks `16` 32-bit words into `s.m0`, computes `sr = m.h(IV, m0)` (`+1 oh`), copies `sr` into `s.cv_w` via explicit `m.ld`/`m.st`, computes `consts_m(m, cw_)`, and checks `scr_cw9_m(m, w9)` (repeating up to `DTRY = 32,768`; on `32,768` consecutive failures, probability `(127/128)^32768 < 2^-370`, sets `s.sk = 1` and returns safely). Once `scr_cw9_m` passes, `ws()` invokes `s.cap(G_WS_FIN, "ws_fin")` (whose guard reserve `(1024, 130000, 512, 0)` stays **live across the `ws_fin -> g8` transition**, never cleared in `run_window`!), computes `f9_targets_m`, fills the `161` 256-bit constant bit-masks `s.km[0..160]` via `_bkm`, zeroes `s.tab`, `s.qw`, `s.bmp`, and initializes `s.LA` and `s.R0` via metered `m.st` loops (`_zf`).
2. **Fixed combinational 28-bit walk step (`step_syn_fixed(m, z, o, k)`):** Replaces dynamic kernel compilation with a single fixed straight-line bit-sliced combinational function calling only `Mach` primitives (`m.x`, `m.a`, `m.r`, `m.n`, `m.ld`, `m.st`, `m.lk`, `m.fa`, `m.my`, `m.mz`, `m.mc`, `m.mp`, `m.x3`, `m.mj`, `m.mq`, `m.xa`, `m.ax`, zero inner closures). Every input word (`28` loads from `z` + `161` loads from `k`) is explicitly loaded via `m.ld`/`m.lk`, every output word (`28` stores to `o`) is explicitly stored via `m.st`, and every 2-input Boolean gate is counted in `m.ob` (`m.n` = `0`-gate NOT), costing **exact `(1,197 ob, 217 oc, 0 ov, 0 oh)` per 256-lane parallel step** (100% bit-exact & 0-op delta verified against uncompressed `step_syn_fixed`).
3. **256-lane DP walk, stage-2 pair resolution, and `3,072`-claw dedupe gate (`P.WIN = 2^25`, `P.DPB = 5`, `P.GATE = 3,072`, `P.DSLOTS = 4,096`):**
   - `iter1` steps `256` parallel lanes via `step_syn_fixed`, extracts 23-bit DP hits (`DPB = 5`), hashes into the 6-slot-per-word table `s.tab` (`19,456` 256-bit words = `116,736` records) using `_slot6`, enqueues matching pairs into `s.qw` (`QCAP = 640`, flush at `QFULL = 384`), and executes `cutscan` every `CUTP = 128` iterations (`MAXS = 384`).
   - `stage2` resolves queued pairs on the `WHEEL = 512` timing wheel, isolates the exact 28-bit merge pair `(va, vb)`, maps to `(a0, u)`, checks `F9` (`m.iF` / packed `W[9]` `s0` diff) and `FMW[hi>>4]`, deduplicates `(a0, u)` in the `4,096`-slot 64-bit open-addressed table `(s.kw_, s.bmp)` (`k4d`, `100%` metered via `Mach`), and invokes `k4_eval` on each novel claw up to `P.GATE = 3,072` (`GateFullStop`).
4. **Global outer driver (`k4_drive`):** Runs at most `K4_BW` windows in a metered outer loop using its own `dm = Mach()` (`dm.jlt`, `dm.ad`, `dm.ic`, `dm.jnz`, plus `_zf(dm, s.rf, 6)` inside `reset_window` and `s.m.clr()` inside `class Mach`; verified `drive_oc = 49 <= K4_DRV = 64` per window in `r39k4-window-small` Trial 0). Before launching each window, `k4_drive` enforces the exact zero-overshoot pre-check `GB_B < sb + wb or GB_C < sc + wc or GB_V < sv + wv or GB_H < sh + wh` so cumulative operations never exceed `(GB_B, GB_C, GB_V, GB_H)` on any execution path.
5. **Strict 4-counter `Mach` primitive classification (`STRICT AST AUDIT (prod+setup): []`):**
   - **`m.ob` (`old_word_ram_primitive_caps: xor256 = 256` gates/op):** Exclusively 256-bit `xor256` (`m.x`), `and256` (`m.a`), `or256` (`m.r`). `not256` (`m.n`) and compile-time constant `fixed-shift256`/`fixed-rotate256` (`m.fsl/fsr/frl`) have published cap `0`.
   - **`m.oc` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates/op):** Exclusively `add-mod-2^256` (`m.ad`, 1,274; `m.ic`, 1,274), `subtract-mod-2^256` (`m.sb`, 1,274), `not-equal256` (`m.ne`, 511), `jz/jnz/jeq/jne/jge/jlt` (`+2` ops = `3,064 >= 1,021 + 1,532 = 2,553` for compare + conditional branch), and every word-aligned array load/store `m.ld`/`m.st`/`m.lk` (`+1` `add-mod-2^256` address calculation + `0`-gate word load/store, covering ALL arrays and constant tables including `s.R0/R1/sav`, `s.km`, `s.tab`, `s.LA`, `s.qw`, `s.wh`, `s.rec`, `s.fs`, `s.kw_`, `s.bmp`, `K4_PL`, `K4_LM`, `K4_BO`, `K4_GI`, `K4_LW`, `K4_QW`, `FMW`, `K`, `T124_A/E/W`, `W9C`, `s.y`, `s.kA/kE/wm/w2/m0/cv_w`, `h1_/h2_`). `cap()` itself uses authentic `m.ad` and `m.jlt` calls (`13` `oc` ops on pass, checking `w[1] < oc_after + R[1]`).
   - **`m.ov` (`neutral_caps: K = 6,375` gates/op):** Every variable shift/rotate (`m.vsl`, `m.vsr`, `m.vrl`, `m.vrr`) and every 256-bit oracle draw `m.rnd256(s.orc)` (`+1 ov`).
   - **`m.oh` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates/compression):** Every literal 39-round SHA-256 compression executed online via `m.h(cv, w16)` (`+1` per `M0` draw in `ws()`, `+2` per `W[17]`/`F8` collision verification in `_k4f()`).
6. **Deterministic 4-tuple guard table & unconditional per-window caps (`WMAX_CAP = (235000000, 275000000, 15000000, 4000)`):** Every `cap(R)` call verifies `(m.ob + R[0] <= w[0])`, `(m.ov + R[2] <= w[2])`, `(m.oh + R[3] <= w[3])`, and `(m.oc_after + R[1] <= w[1])` using authentic `m.ad`/`m.jlt` ops, guaranteeing `(m.ob, m.oc, m.ov, m.oh) <= WMAX_CAP` upon `CapStop` or normal exit. Across all **`10,240` full `win = 2^25` windows** (`4,096` selection + `4,096` held-out + `2,048` `en-2048x16` = `31,457,280` claws), INCLUDING live `ws_fin -> g8` checking: **`0 / 10,240` guard violations**, global maximum inter-guard deltas `max_d = (11,862, 82,608, 447, 2)` — strictly below every guard reserve:

| Guard | Location | Reserve `(ob, oc, ov, oh)` | Purpose / Deterministic Inter-Guard Envelope |
|---|---|---:|---|
| `G_WS` | `ws()` draw loop top | `(64, 512, 64, 2)` | Covers 1 `M0` draw (`2 rnd256`), `16` unpacks, `Compress_39` (`+1 oh`), `consts_m`, `scr_cw9_m` |
| `G_WS_FIN` | `ws()` post-screen init (`live -> g8`) | `(1024, 130000, 512, 0)` | Covers `f9_targets_m`, `161` `s.km` masks, `_zf` on `tab/qw/bmp` (`19,456+640+16`), `LA`, `R0` (`max observed dc = 82,608`) |
| `G_G8`, `G_G1`, `G_G7`, `G_G9` | `iter1` (`it % 16 == 0`), DP hit, `stage2` entry/exit | `(32000, 28000, 4000, 0)` | Covers up to 16 `step_syn_fixed` steps (`19,152 ob`, `3,472+ oc`) + DP hit / `stage2` transition |
| `G_G2` | `iter1` `cutscan` (`it % 128 == 0`) | `(60000, 60000, 12000, 0)` | Covers up to 256-lane `cutscan` re-seeding + next 16 `iter1` steps |
| `G_G6`, `G_GF_CONT` | `stage2` merge + `k4d` / post-`k4_eval` | `(40000, 160000, 32000, 0)` | Covers adversarial `4,096`-slot `k4d` probing (`<= 120k oc`, `<= 16k ov`) |
| `G_G11`, `G_G13`, `G_G14` | `k4_eval` entry, survivor, class test | `(60000, 90000, 8000, 0)` | Covers full 34-block `k4q` sweep + `_k4f` `W9C` & `kw_m` check |
| `G_G15` | `_k4f` mate verification | `(60000, 90000, 12000, 4)` | Covers mate `kw_m` + 2 literal 39-round compressions (`+2 oh`) + `_pk8` 128-byte output |
| `G_G10`, `G_GF_LAST` | `run_window` exit / `GateFullStop` | `(32, 64, 32, 0)` / `(0, 64, 0, 0)` | Covers terminal cleanup and return |

### 4.3 Self-contained itemized memory audit across all phases (`K4_MEM = 1,022,672 B <= 2^20`, `memory_log2_bytes = 20.0`)
The algorithm runs in two disjoint memory phases (**Phase S**: one-time startup `_init_setup()`, freeing temporary DP arrays before Phase W; **Phase W**: walk + stage-2 + `k4q`, peak RAM **`K4_MEM = 1,022,672 B = 2^19.9639 <= 2^20`**, `25,904 B` headroom below `1 MiB`). Every instance array in `Attack.__init__` AND every resident module-level lookup array is budgeted at a full `32 B` (256-bit word) per entry, matching `K4_MEM` in `experiments/r39joint_k8_f9syn_k4.py` to the exact byte:

| Phase-W Resident / Walk-Phase Component | Words (`32 B`) | Size (bytes) |
|---|---:|---:|
| Walk distinguished-point table `s.tab` (`19,456` 256-bit words; `116,736` 41-bit records) | `19,456` | `622,592` |
| Stage-2 pair queue `s.qw` (`P.QCAP = 640`) | `640` | `20,480` |
| Lane array `s.LA` (`256`) | `256` | `8,192` |
| Stage-2 timing wheel `s.wh` (`512`), pair records `s.rec` (`128`), free stack `s.fs` (`128`) | `768` | `24,576` |
| `3,072`-claw dedupe keys `s.kw_` (`1,024`) + bitmap `s.bmp` (`16`) | `1,040` | `33,280` |
| Bit-slice state banks `s.R0, s.R1, s.sav` (`3 x 28`) + `step_syn_fixed` key masks `s.km` (`161`) | `245` | `7,840` |
| `s.m0[16], s.cv_w[8], s.wm[16], s.w2[16], s.kA[12], s.kE[16], s.msg_a[4], s.msg_b[4]` (`92`) | `92` | `2,944` |
| `k4q` bit-slice scratch `s.y[32]` (`32`) + `s.wb/ba/bb/d1/r1/o1/b1/r2/o2/b2/rf` (`288`) | `320` | `10,240` |
| Flat 34-block prefix table `K4_PL[612]`, `K4_LM[34]`, `K4_GI[64]`, `K4_BO[7]`, `K4_LW[4]` (`721`) | `721` | `23,072` |
| Packed `FMW[64]` + packed `K4_QW[256]` (`320`) | `320` | `10,240` |
| Resident tables `RI[28], FS[128], W9C[9], K[39], IV[8], CV_PUB[8], K4_DL[16], T124_*/MD1/TD2[20]` + scalar/register envelope (`32`) (`288`) | `288` | `9,216` |
| Fixed instruction code census (`step_syn_fixed` + walk + `k4q` + `k4_drive`) & reserve envelope | — | `250,000` |
| **Total Phase-W Peak RAM (`K4_MEM`, asserted in `r39joint_k8_f9syn_k4.py`)** | **`24,146`** + code | **`1,022,672`** |

- **Declared memory coordinate:** `memory_log2_bytes = 20.0`, giving `max(0, 20.0 - 20) = 0.0` memory penalty.

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 43`, `220 B` advice)
- **One-time runtime setup:** `_init_setup()` executes once deterministically at startup using 100% `Mach`-metered flat 1D integer-array operations (SWAR 16-lane x 16-bit backward DP, zero `for`/comprehensions/`dict`/`set`/`lambda`/`sorted`), measuring exact `_K4_BUILD_OPS = 42,664,698`, giving `K4_SETUP = _K4_BUILD_OPS + 96,000 = 42,760,698 <= K4_SETUP_PRICED = 50,000,000` (asserted live in `r39-transplant-claw` and charged in `gate-ledger.json` under `one_time_setup_word_ops` at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 43`):** Bounded Stage-1 + Stage-2 advice construction (Section 2.6, with exhibited `stage1_sfs_step` and `stage2_t124_step`) is conservatively charged at `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`) **plus** `2,812 * 2^43 + 2^40 = 24735713090076672` auxiliary word-RAM operations at `neutral_caps` `K = 6,375` (`offline_preprocessing_aux_word_ops`).

---

## 5. Fresh Empirical Panels (9-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

Every single one of the **nine** statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`) is measured on our **exact frozen algorithm** with a **9-way Bonferroni one-sided confidence bound (`alpha_i = 0.01 / 9 = 1/900`, `>= 99%` joint FWER)**, using exact distribution-free Clopper-Pearson bounds for binary rates (`R_LB`, `Q4_UB`) and exact regularized-incomplete-beta (`ibeta`) Student-t quantiles (`t_{13} = 3.796461490510`, `t_{2047} = 3.062677663596`, `t_{4095} = 3.060739413252`) for continuous means.

### 5.1 Fresh 8,192-window 4-counter selection / capped held-out panel (`R_LB` and `MU_B, MU_C, MU_V, MU_H`)
- **0-op C-vs-Python parity (Appendix A):** Before running the 8,192-window panels, `walk_engine_v6.c` was verified **100.000000% 0-op identical** to shipped `experiments/r39joint_k8_f9syn_k4.py` across 3 full `win = 2^25` windows (`seeds 9,200,001..9,200,003`, `check=True`): exact `(ob, oc, ov, oh) = (211143263, 246460547, 12940741, 40)`, `(204538822, 240853543, 12543236, 75)`, `(210319960, 245953651, 12918595, 315)`, exact `cnt = 3,072`, exact `rmax`, and all `9,216` 4-tuple stamps, **`delta = (0, 0, 0, 0)`**, `guard_fail = 0` (including live `ws_fin -> g8`). Hence `extras = [0, 0, 0, 0]`.
- **Selection panel (`9,210,001..9,214,096`, `4,096` windows, uncapped):** `4,096 / 4,096` saturated `gate = 3,072` (`0` guard violations, `max_d = (11,794, 82,608, 401, 2)`), selection maxima `max(rmax) = (226,186,260, 259,861,946, 13,967,260, 1,245)`, means `(211,113,088.43, 246,766,442.07, 12,973,024.79, 136.50)`. Freezing the 4-tuple cap strictly from the selection panel with `> 6 sigma` headroom gives **`WMAX_CAP = (235,000,000, 275,000,000, 15,000,000, 4,000)`**.
- **Disjoint held-out pricing directly under frozen `WMAX_CAP` (`9,214,097..9,218,192`, `4,096` windows, Appendix E.1 block SHA-256 `a6b32e480c8da01e8968572ab993cf0ecec33b529b5a515bab8a13f6b567eb71`):**
  - Executed **directly under `WMAX_CAP = (235,000,000, 275,000,000, 15,000,000, 4,000)`**: **`4,096 / 4,096`** completed all `3,072` claws uncapped (`0` cap hits, `0` guard violations, `max_d = (11,862, 82,608, 447, 2)`).
  - **Distribution-free retention (`R_LB`):** Letting `S_full = #{i : cnt_i == 3,072} = 4,096 / 4,096`, the exact distribution-free Bonferroni-9 Clopper-Pearson lower bound on `P(cnt == 3,072)` is `(1/900)^{1/4096} = 0.998340633...`, rounded down at 8 decimals to **`R_LB = 0.99834063`** (zero normality assumption on binary retention).
  - **Per-counter Bonferroni-9 exact Student-t UCBs (`df = 4,095`, `t = 3.060739413252`, `extras = [0, 0, 0, 0]`):**
    - `ob` (`256` gates): mean `211,097,360.44`, s.d. `3,776,847.56`, max `227,225,060 <= 235,000,000` -> **`MU_B = 211277985`**
    - `oc` (`1,532` gates): mean `246,753,137.50`, s.d. `3,266,450.19`, max `260,969,806 <= 275,000,000` -> **`MU_C = 246909353`**
    - `ov` (`6,375` gates): mean `12,972,290.51`, s.d. `237,616.91`, max `13,991,511 <= 15,000,000` -> **`MU_V = 12983655`**
    - `oh` (`67,133` gates): mean `128.96`, s.d. `127.40`, max `1,484 <= 4,000` -> **`MU_H = 136`**

### 5.2 Independent `F8` entry & distinct-key panel (`EN_LB` and `MU_D`, Bonferroni-9)
From `2,048` fresh independent `scr_cw9_m`-screened windows (`seeds 9,220,001..9,222,048`, verified `2,048 / 2,048` full windows under frozen `WMAX_CAP` with `walk_engine_v6`, `0` guard violations, `max_d = (11,323, 82,608, 405, 2)`), extracting the `16` evenly spaced claws at indices `[0, 192, 384, ..., 2880]` per window (`32,768` real claws; exact 16-claw parity verified on seed `9,220,001` against `r39joint_k8_f9syn_k4.py`; Appendix E.2 block SHA-256 `2e1a8312823f45c8a98c64863346b82b1188d6114241f37886bf308f5666a34d`):
- **`F8`-entries/claw:** window mean `2,314,621.04` (s.d. `277,927.64`; exact `F8/TOT` ratio `0.07036470` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.074%`), Bonferroni-9 exact Student-t LCB (`df = 2,047`, `t = 3.062677663596`) -> **`EN_LB = 2295811.93`**.
- **`F8`-keys/claw:** window mean `1,698,924.20` (s.d. `189,376.17`), Bonferroni-9 exact Student-t UCB rounded up to nearest `1,000` -> **`MU_D = 1712000`**.

### 5.3 Exhaustive `2^32` 64-group row-19 mate proof, `16,384`-`w` 20-`FIB` `equal-G` co-hit panel, and cross-claw parity
1. **Exhaustive `2^32` 64-group row-19 mate exclusion (EXHAUSTIVE):**
   - Starting from the exact step-16/17 states `(BA[16..21], BE[16..21])` and `(CA[16..21], CE[16..21])`, let `P subset Z_{2^32}` be the set of round-18 words `W[18]` keeping the exact round-18 XOR state differences `(dA[22], dE[22]) = (0x40000000, 0)` AND admitting round-19 modular differences `dA[23] = 0` and `dE[23] in {+-2^19 +- 2^5}`. Exhaustive enumeration over all `2^32` words gives exact `|P| = 65,536` and difference set `D := (P - P) mod 2^32` of cardinality **`|D| = 9,427,275`**.
   - Two mates `(a2, a3)` and `(a2, b3)` sharing the same key `(a2, kappa)` on the same claw `(cv, a0, a1, u)` with `d := (b3 - a3) mod 2^32 != 0` keep `W[0..2]` and `W[10]` fixed while shifting `W[3]` by `+d` and `W[11]` by `-d`, shifting `W[18]` by `Delta(W[3], d) := (s0((W[3] + d) mod 2^32) - s0(W[3]) - d) mod 2^32`. Both mates stay on the trail through row 19 only if `W[3] in B_d := {w in Z_{2^32} : Delta(w, d) in D}`.
   - Exhaustive `2^32` enumeration across **all `230` distinct nonzero mate offsets** in all `64` groups proves: **`0` occurrences of `Delta(W[3], d) == 0`**, and exact pointwise worst-case mate sum across all `2,048` classes:
     `max_{a3} sum_{b3 != a3 in group} |B_{b3 - a3}| = 5,906,482` (attained at `gi = 0, a3 = 0x01d61437`),
     giving **`eps_mate = 5,906,482 / 2^32 = 1.375210e-3`** and **`eps_mate / 2 = 5,906,482 / 2^33 = 6.876050e-4`**.
2. **`16,384`-`w` 20-`FIB` `equal-G` co-hit panel (MEASURED, Appendix E.5 block SHA-256 `540eedd1c22c29277284b86db187d432feba870ffa874c47e135f3b28b4ca6e5`):**
   - Across `16,384` i.i.d. `(fib, w)` draws distributed proportionally across all 20 kept `FIB`s (`92,755,738,015` key-trials; deterministic `splitmix64` seed `0x20261202F9514004` exhibited in Appendix E.5):
     - Worst single-FIB mean co-hit count: `max_{fi} E[N_k] = 2.261275e-3 < PI_BAR := 2.31e-3` (pooled `1.48489e-3`, `w`-weighted `1.30655e-3`).
     - Maximum observed `N_k = 3`; **`0 / 16,384`** draws had any key with `N_k >= 4`. Exact distribution-free Bonferroni-9 Clopper-Pearson UCB on `P(exists k : N_k >= 4)` is `1 - (1/900)^{1/16384} = 0.00041519...`, rounded up to **`Q4_UB = 0.000416`**.
3. **Cross-claw parity (`H-cross-claw`):** In the 14-run `r39-mate-01..14` panel below (`11,904` virtual other-claw trials/arm across `372` verified colliding `cv` clusters), `xa18 = 5,921` vs random-`cv` baseline `xu18 = 5,982` (`ratio = 0.9898`), and **`xa20 = 0 / 11,904`**, **`xu20 = 0 / 11,904`** (confirming the `0 / 79,744` parity of `34f315ca` with >`8` bits of heuristic margin below `EPS_KEY = 2^-7`).

### 5.4 Single-carrier `acc` SMC tail panel (`p_tail = 2^-75.549492`, 14 organizer-executable `r39-mate-01..14` runs, Bonferroni-9)
To eliminate any reliance on an unexhibited external C multi-carrier estimator, **`p_tail` is priced 100% directly from the shipped organizer-executable `_run_mate` routine inside `experiments/r39joint_k8_f9syn_k4.py`** (`NB = 100` particles, `LF = 2,048` bit-sliced lanes -> `204,800` trials/arm/run, **`2,867,200` trials/arm across 14 runs**), on the **single accepted carrier `acc`** alone. Every collision hit is verified end-to-end by full 39-round `_c39_w(cv, w) == _c39_w(cv, k2(w))` and classified by exact claw parity `(a0 & 1, W[1] & 1)`. On run `i`, the unbiased direct parity-01 (`a0` even, `u = W[1]` odd) estimator is `p_i = 4 * 2^{l2_i} * cls01_i / 204,800` (conditioning directly on parity class `01` without assuming parity independence; Appendix E.4 block SHA-256 `49a8550a6fbd8d4f220ca08d28a40a10a075cecf82b909860812d243eca3cc08`, bit-exact reproduction verified directly on shipped `r39joint_k8_f9syn_k4._run_mate`):

| Run | `hi` | `gi` | `l2` | `hits` | `cls01` | `PUB` | `mates` | `mates_f8` | `through19` | `xa18`/`xu18` | `xa20`/`xu20` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-01` | `96` | `58` | `-61.588658` | `29` | `7` | `23` | `194` | `19` | `0` | `450`/`471` | `0`/`0` |
| `r39-mate-02` | `158` | `63` | `-62.005122` | `27` | `6` | `36` | `259` | `19` | `0` | `424`/`434` | `0`/`0` |
| `r39-mate-03` | `159` | `30` | `-61.015454` | `23` | `5` | `24` | `233` | `21` | `0` | `375`/`372` | `0`/`0` |
| `r39-mate-04` | `160` | `24` | `-61.072658` | `31` | `11` | `23` | `290` | `17` | `0` | `505`/`499` | `0`/`0` |
| `r39-mate-05` | `161` | `41` | `-61.445460` | `30` | `7` | `30` | `204` | `17` | `0` | `447`/`481` | `0`/`0` |
| `r39-mate-06` | `96` | `41` | `-61.439167` | `24` | `9` | `36` | `94` | `5` | `0` | `394`/`400` | `0`/`0` |
| `r39-mate-07` | `224` | `58` | `-61.792650` | `28` | `5` | `26` | `212` | `13` | `0` | `445`/`438` | `0`/`0` |
| `r39-mate-08` | `159` | `41` | `-62.079452` | `32` | `11` | `19` | `242` | `17` | `0` | `505`/`535` | `0`/`0` |
| `r39-mate-09` | `225` | `24` | `-62.283386` | `30` | `9` | `25` | `270` | `26` | `0` | `496`/`503` | `0`/`0` |
| `r39-mate-10` | `159` | `31` | `-61.084584` | `22` | `3` | `21` | `282` | `31` | `0` | `352`/`364` | `0`/`0` |
| `r39-mate-11` | `162` | `15` | `-61.824425` | `19` | `7` | `27` | `155` | `13` | `0` | `310`/`304` | `0`/`0` |
| `r39-mate-12` | `161` | `25` | `-62.046290` | `29` | `3` | `14` | `294` | `28` | `0` | `458`/`418` | `0`/`0` |
| `r39-mate-13` | `162` | `10` | `-61.822828` | `23` | `4` | `21` | `161` | `10` | `0` | `382`/`371` | `0`/`0` |
| `r39-mate-14` | `160` | `25` | `-61.218712` | `25` | `5` | `32` | `219` | `20` | `0` | `378`/`392` | `0`/`0` |

- **Totals across 14 runs (`2,867,200` trials/arm):** **`372` verified full 39-round 20-`FIB` collisions** (`92` class-01 = `24.73%`) vs **`357` `PUB` collisions** (all-parity mean `2^-74.495058` vs `PUB` `2^-74.526995`, matching `34f315ca`'s 61,440-seed `acc` mean `2^-74.438146` within `0.06` bits); **`3,109` mates checked -> `256` passed `F8` -> `through19 = 0 / 256`**; cross-claw `xa18 = 5,921` vs `xu18 = 5,982`, **`xa20 = 0 / 11,904`, `xu20 = 0 / 11,904`**.
- **Direct parity-01 exact Student-t LCB (`df = 13`, `t = 3.796461490510`):** mean `2^-74.510787` (s.d. `1.879e-23`), Bonferroni-9 LCB `2^-75.549491`, conservatively rounded down at 6 decimals to **`p_tail = 2^-75.549492`**. (Because `Attack._k4f` tests full 39-round compression equality `m.h(s.cv_w, wm) == m.h(s.cv_w, w2)` without restricting internal rounds `18..38`, any additional non-`acc` carriers can only increase true collision probability above this single-carrier `acc` lower bound.)

---

## 6. Probability Space, Second-Order Bonferroni Proof (`>= 0.39`), 4-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 4-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed 220 B advice, the algorithm's random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.rnd256(s.orc)` (until `scr_cw9_m(m, w9)` passes, capped at `DTRY = 32,768`) and walks deterministically from `RI` on the random `cv`-keyed 28-bit step function `step_syn_fixed`. The success event `E_succ` is that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` (`Msg_A != Msg_B`, `SHA256_39(Msg_A) == SHA256_39(Msg_B)`) before exhausting any of the 4 global budgets `(GB_B, GB_C, GB_V, GB_H)`.
- **Single-window second-order Bonferroni lower bound:** Let `Z_i` be the number of colliding `(claw, a2, a3)` triples evaluated in window `i` before `WMAX_CAP` or `GateFullStop`. Under `H1-stamp-gatefull`, `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i] \ge \mu_w := 3072 \cdot 0.99834063 \cdot 2295811.93 \cdot 2^{-32} \cdot 2^{-75.549492}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated triples in window `i` into (i) same claw, same key `(a2, kappa)` distinct mates `b3 != a3` (`<= eps_mate/2 = 5,906,482 / 2^33` by `H7-mate-row19`), (ii) same claw, distinct keys colliding on the same `W[17]` (`<= PI_BAR/2 + Q4_UB = 231/200,000 + 416/1,000,000` by `H-equal-G-transfer`), and (iii) distinct claws (`<= 3,071 * MU_D * 2^-32 * EPS_KEY / 2 = 3,071 * 1712000 / 2^40` by `H5-w17-uniform` and `H-cross-claw`), the second-order Bonferroni inequality gives:
  $$P(Z_i \ge 1) \ge \mathbb{E}[Z_i] - \tfrac{1}{2} \mathbb{E}[Z_i(Z_i - 1)] \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{944935847563}{134217728000000}.$$
- **Independent-window amplification & 4-way Hoeffding union bound:** Across `K4_BW` independent windows (ignoring budget stops), `P(all K4_BW windows fail) <= (1 - mu_w(1 - DIV))^{K4_BW} <= exp(-K4_BW * mu_w * (1 - DIV))`. Setting `delta = 2^-40` (split evenly across the 4 independent bounded counters as `delta_k = 2^-42`, union `<= 4 * 2^-42 = 2^-40`) and
  $$\lambda = \frac{-\ln(0.61 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 16789687377323030759815,$$
  gives unconstrained collision probability `>= 0.39 + 2^-40`. For each counter `k in {0, 1, 2, 3}`, the capped window counts `X_{i,k} in [0, WMAX_CAP[k]]` are independent with population mean `<= MU[k]` (`H-global-cost-transfer`); Hoeffding's inequality gives `P(sum_{i=1}^{K4_BW} X_{i,k} > HB_k) <= delta_k = 2^-42`, where
  `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^42) / 2))`.
  Adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` enforced in `k4_drive` yields the four exact program-enforced global budgets:
  - **`GB_B = HB + WMAX_CAP[0] = 3547291317976919329104395912840 + 235000000 = 3547291317976919329104630912840`**
  - **`GB_C = HC + WMAX_CAP[1] = 4145530847543045509336328681686 + 275000000 = 4145530847543045509336603681686`**
  - **`GB_V = HV + WMAX_CAP[2] = 217991508472432461072442658298 + 15000000 = 217991508472432461072457658298`**
  - **`GB_H = HH + WMAX_CAP[3] = 2283397485293373818699330 + 4000 = 2283397485293373818703330`**
  By the 4-way union bound, with probability `>= 1 - 4 * 2^-42 = 1 - 2^-40`, all `K4_BW` windows execute without tripping any global halt, leaving overall ordinary-collision success probability `P(E_succ) >= (0.39 + 2^-40) - 2^-40 = 0.39`. On **every** execution path, `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.cap` (zero sample scaling, zero subtractions, zero uncapped library calls):

| Ledger Item | Count Basis | Published Cap | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_bit256` | `program_enforced_limit` | `xor256 = 256` | `3547291317976919329104630912840` | `908106577402091348250785513687040` | `10.50%` |
| `online_ctrl_add256` | `program_enforced_limit` | `conditional-branch256 = 1,532` | `4145530847543045509336603681686` | `6350953258435945720303676840342952` | `73.43%` |
| `online_varshift_neutral` | `program_enforced_limit` | `K = 6,375` | `217991508472432461072457658298` | `1389695866511756939336917571649750` | `16.07%` |
| `global_driver_overhead` | `program_enforced_limit` | `K = 6,375` | `1074539992148673968628224` | `6850192449947796550004928000` | `0.0001%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `50000000` | `318750000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `24735713090076672` | `157690170949238784000` | `<0.0001%` |
| `target_compressions` (`GB_H + 2^43`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `2283397485302169911725538` | `153291323380790572683870542554` | `0.0018%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`8648915843865782436431881789934296`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 64 = (16789687377323030759815 + 1) * 64 = 1074539992148673968628224` word-RAM operations (`k4_drive` metered `dm.oc = 49 <= K4_DRV = 64` per window, conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 50000000` (`K4_SETUP = 42,760,698 <= 50,000,000`, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 2812 * 2^43 + 2^40 = 24735713090076672` (charged at `K = 6,375`).
- `target_compressions = GB_H + 2^43 = 2283397485293373818703330 + 8796093022208 = 2283397485302169911725538` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(8648915843865782436431881789934296 / 59,073)) = 96.885935171025` (`-2.186521` full bits below `34f315ca` at `99.072455903389`).

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `cap()`, `P.DTRY = 32,768`, `P.GATE = 3,072`, or fixed finite constants (`28`, `32`, `34`, `128`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)`. Whenever `k4_drive` returns `1`, `_k4f` has verified `m.h(s.cv_w, wm) == m.h(s.cv_w, w2)` with `w2 = (wm + K4_DL) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` and `Msg_B = M0 || w2` via `_pk8`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **10** score-critical heuristics (mirroring `claim.json` verbatim, with exact line-range citations):
1. **`H1-stamp-gatefull` (score-critical):** Selection-frozen `WMAX_CAP = (235000000, 275000000, 15000000, 4000)` retains `4,096/4,096` full `3,072`-claw held-out windows (`0` guard violations including live `ws_fin -> g8`), giving distribution-free Bonferroni-9 Clopper-Pearson `R_LB = 0.99834063` and exact Student-t UCBs `MU = [211277985, 246909353, 12983655, 136]` (`extras = [0, 0, 0, 0]`). *Limitation:* finite-sample transfer to unseen windows.
2. **`H2-entries` (score-critical):** Single-carrier `acc` parity-01 tail priced directly from 14 organizer-executable `_run_mate` runs (`2,867,200` trials/arm, `372` hits, `92` class-01, Bonferroni-9 exact Student-t LCB `p_tail = 2^-75.549492`). *Limitation:* SMC samples random recovered `cv` rather than `scr_cw9_m`-screened walk `cv`s; tail invariance under 7-bit `scr_cw9_m` screening is an explicit heuristic premise.
3. **`H3-advice-construction` (score-critical):** Bounded Stage-1 (`<= 2^43 - 2^21` compressions, exhibited `stage1_sfs_step = 236 <= 2,812` ops/pair) + Stage-2 (`<= 6.01e11 < 2^40` word ops, exhibited `stage2_t124_step = 17 <= 256` ops/point) offline construction of the `220 B` advice (Section 2.6) and 100% `Mach`-metered startup `_init_setup()` (`K4_SETUP = 42,760,698 <= 50,000,000`). *Limitation:* Stage-1 ePrint 2026/1120 Table 23 SFS campaign was executed externally by its authors and is priced conservatively at `2^43` compressions + `2,812 * 2^43 + 2^40` aux ops.
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W17PUB` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor byte-uniformity test (`|z| <= 1.05`, Section 2.3a). *Limitation:* heuristic independence for rare deep-tail events.
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 230 mate offsets across all 64 groups (`0` zero-`Delta` hits, exact pointwise `eps_mate/2 = 5,906,482 / 2^33`) + 14-run `_run_mate` tracing (`0 / 256` `F8`-passing mates past row 19 across `3,109` mates), relying on approximate `W[3]` uniformity conditioned on a full collision.
6. **`H-cross-claw` (score-critical):** Declared heuristic ceiling `EPS_KEY = 2^-7` on cross-claw rounds `18..19` survival (`D_cross = 3071 * 1712000 / 2^40`), backed by 14-run `_run_mate` (`xa18 = 5,921` vs `xu18 = 5,982`, `xa20 = 0 / 11,904`, `xu20 = 0 / 11,904`) and inherited `34f315ca` `0 / 79,744` parity.
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of `MU = [211277985, 246909353, 12983655, 136]` into the 4-way Hoeffding hard-budget ledger (`delta_k = 2^-42`, union `<= 2^-40`), backed by 0-op C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 32,768-claw Bonferroni-9 bounds `EN_LB = 2295811.93` and `MU_D = 1712000` (`F8/TOT = 0.07036470` vs `9/128`) to fresh production claws, backed by 100% claw parity on seed `9,220,001`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `16,384`-`w` 20-`FIB` `equal-G` co-hit panel (`PI_BAR = 2.31e-3`, Clopper-Pearson `Q4_UB = 0.000416`, `0 / 16,384` `N_k >= 4`) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.
10. **`H8-panel-seeds` (score-critical):** Non-selection of contiguous participant panel seed blocks (`9,200,001..9,200,003` parity; `9,210,001..9,214,096` selection; `9,214,097..9,218,192` capped held-out; `9,220,001..9,222,048` `en-2048x16`; `0x20261202F9514004` `equal-g-20fib`; `v5-mate-panel:r39-mate-XX` 14-run tail panel). *Limitation:* no cryptographic `holdout_nonce` pre-commitment (`holdout_nonce` is `null`); absence of seed cherry-picking is explicitly disclosed as a heuristic premise, mitigated by contiguous sequential seed ranges, strict selection/held-out split, exact theoretical density cross-checks, and live organizer Docker execution of all 16 KATs under fresh organizer-injected seeds.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute the single plain-Python stdlib file `experiments/r39joint_k8_f9syn_k4.py` (`65432 B <= 65,536 B`, SHA-256 `f42847a724cc671298577190643d52c0cc37ac2dc69e95e00594753137e45651`) inside the organizer's isolated Docker container (every experiment finishes well inside the `20.0s` Docker timeout):
- **`r39-transplant-claw`:** Trial 0 verifies the published 39-round SFS collision (`sfs_collision = 1`), exhibited `Mach`-metered offline inner kernels (`stage1_ops = 236 <= 2,812`, `stage1_oh = 2`, `stage2_ops = 17 <= 256`), 100% `Mach`-metered startup invariants (`groups = 64`, `classes = 2,048`, `blocks = 34`, `unique_pref = 8,320`, `kept_fibs = 20`, `k4_mem_bytes = 1022672`, `k4_setup = 42760698 <= 50000000`), exact 16-step two-message reconvergence on all `64/64` group samples, and `100%` planted `k4q` recovery (`planted_64 = 64`, `planted_20fib = 20`). Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive`:
  - Trial 0 (`win = 2^18`): verifies `k4 = False` off-invariance (`off_inv_ok = 1`), `k4_drive` outer-loop metering (`drive_ok = 1`, `drive_oc = 49 <= K4_DRV = 64`), and `100%` planted recovery (`planted_64 = 64`, `planted_20fib = 20`).
  - Trial 1 (`win = 2^19`): verifies exact 4-tuple `_stamp` capped prefix replay (`stamp_ok = 1`, non-vacuous `stamp_claws >= 1`, `C.m <= W` on all 4 counters).
  - Trial 2: live `F8` density check (`256` random `(hi, gi)` draws across all 20 kept `FIB`s).
  - Trial 3: live distinct-key `equal-G` co-hit check (`512` distinct `a2` keys).
- **`r39-mate-01..14` (14 organizer-seeded runs, `NB = 100, LF = 2,048`, `204,800` trials/arm/run = `2,867,200` trials/arm total):** Runs the exact `_run_mate` single-carrier `acc` paired SMC comparison (20-`FIB` + dominant-branch `F9`-biased `W[9]` vs `PUB` on identical particle bank `l2`) under fresh organizer-injected Docker seeds with live mate tracing (`through19`) and cross-claw verification (`xa18/xu18`, `xa20/xu20`).

---

## 8. Attribution and Lineage

Direct derivative of `34f315ca` (`mooselumph/hashsmash-pareto/sha256`, live `hashsmash-gate-tm-v2` frontier `99.072455903389` at `r = 39`, `Tuple 124` `k = 8` transplant, 4-family `k4q`, `S6uv` stamp/gate-full law, and global Hoeffding budget), building on ePrint 2026/1120 Tables 21 & 23 and the accepted `d3a46ae6` / `fa1a027e` / `beadcd27` lineage.

---

## Appendix A: Predeclaration, 0-Op C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 9,200,001..9,200,003` (`3` full `win = 2^25` windows, `check=True` in Python vs `walk_engine_v6.c`).
   - **Selection panel:** `seeds 9,210,001..9,214,096` (`4,096` uncapped windows, used exclusively to freeze `WMAX_CAP = (235000000, 275000000, 15000000, 4000)`).
   - **Capped held-out panel (Appendix E.1):** `seeds 9,214,097..9,218,192` (`4,096` windows run directly under frozen `WMAX_CAP`).
   - **Extended `F8` entry/key panel (Appendix E.2):** `seeds 9,220,001..9,222,048` (`2,048` independent windows x `16` evenly spaced claws `[0, 192, 384, ..., 2880]`).
   - **Single-carrier `acc` tail panel (Appendix E.4):** `14` independent participant runs of shipped `_run_mate` (`sha256("v5-mate-panel:r39-mate-XX:trial:T")`); organizer Docker KATs execute the identical `_run_mate` routine under independent organizer-injected seeds.
   - **20-`FIB` `equal-G` co-hit panel (Appendix E.5):** `16,384` i.i.d. `(fib, w)` draws from `splitmix64` seed `0x20261202F9514004`.
2. **Exact 0-op 4-counter C-vs-Python parity (`walk_engine_v6.c` vs shipped `r39joint_k8_f9syn_k4.py`):**

| Seed | Python `(ob, oc, ov, oh)` | C `(ob, oc, ov, oh)` | Delta | `cnt` | Stamps (`3,072 x 4`) | `max_d` (incl. `ws_fin->g8`) | `guard_fail` |
|---:|---|---|---|---:|---|---|---:|
| `9200001` | `(211143263, 246460547, 12940741, 40)` | `(211143263, 246460547, 12940741, 40)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(10603, 82608, 254, 2)` | `0` |
| `9200002` | `(204538822, 240853543, 12543236, 75)` | `(204538822, 240853543, 12543236, 75)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(10596, 82608, 242, 2)` | `0` |
| `9200003` | `(210319960, 245953651, 12918595, 315)` | `(210319960, 245953651, 12918595, 315)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(10668, 82607, 250, 0)` | `0` |

3. **Global guard maxima across all `10,240` full `win = 2^25` windows (`31,457,280` claws, incl. live `ws_fin -> g8`):**
   - `sel_4096`: `4,096/4,096` full, `guard_fail = 0`, `max_d = (11,794, 82,608, 401, 2)`.
   - `hold_4096` (capped at `WMAX_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (11,862, 82,608, 447, 2)`.
   - `en_2048` (capped at `WMAX_CAP`): `2,048/2,048` full, `guard_fail = 0`, `max_d = (11,323, 82,608, 405, 2)`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional full `-0.50` bits beyond our conservative `df = 13` Bonferroni-9 LCB `2^-75.549492` (to `2^{-76.049492}`), `time_log2` would be `97.39` — still **`-1.68` full bits** below the live frontier `34f315ca` (`99.072456`). Similarly, replacing `EPS_KEY = 2^-7` with `2^-6` shifts `DIV` by `+0.00478` (`+0.007` bits).

---

## Appendix E.1: Held-Out 4,096-Window 4-Counter Records (`9,214,097..9,218,192`, `WMAX_CAP = (235000000, 275000000, 15000000, 4000)`)

Exact generator specification (verified 100.000% 0-op identical between Python and C):
```python
for sd in range(9214097, 9218193):
    rng = random.Random(sd)
    A = Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), check=False, k4=True, screen=1, wmax=WMAX_CAP)
    A.run_window()
    # record (A.m.ob, A.m.oc, A.m.ov, A.m.oh) [and ,A.kc if A.kc != 3072]
```
Eight held-out windows per line in sequential seed order `9,214,097..9,218,192` (`4,096 / 4,096` saturated `cnt = 3,072`). Block SHA-256: `a6b32e480c8da01e8968572ab993cf0ecec33b529b5a515bab8a13f6b567eb71`:

```text holdout-4096-4c
209455975,245179754,12854633,175 208572848,244915289,12842957,71 219318749,253668690,13479636,108 207475897,243853854,12776494,51 214162918,249408645,13186490,73 205374204,241679806,12602776,29 210198781,246090290,12913819,85 214001044,249111443,13152678,9
204743485,240789815,12537321,8 211649863,247239369,13029394,43 207443032,243624418,12707011,319 214624382,250229350,13210295,146 215036602,250264920,13226273,97 207030295,243523052,12752691,149 209814733,245457814,12898195,263 217501281,252442067,13388005,188
217202220,252063041,13340102,8 206867798,243135465,12738756,88 209260547,245151167,12835256,71 227225060,260969806,13991511,4 212530626,248141816,13078845,19 215376944,250707400,13246186,162 212612587,248180197,13069004,106 208066435,244272085,12779147,33
214299697,249365358,13151869,57 211121609,246531540,12967945,82 207525315,243542106,12748123,104 214383732,249393740,13167288,63 209130144,245339941,12856965,62 205333000,241920756,12650869,87 213570704,248838098,13126569,21 213876068,249436750,13166385,18
213944720,249104068,13151115,309 208265091,244054567,12762119,50 208887737,245060766,12837812,86 213031105,248336143,13085750,129 205992105,242290281,12615441,293 212529285,247912246,13052376,13 211162440,246609750,12954921,250 209777875,245520531,12877813,8
213687981,248948878,13134908,5 211044511,246859778,12969758,119 213936996,249031642,13154186,55 215642458,250680635,13289613,79 212945784,248424395,13074563,77 200856625,237879592,12319344,105 215977125,251268433,13314924,135 208701962,244852833,12828955,239
213589415,248931603,13154438,55 210984002,246607541,12922727,229 207130131,243299980,12716750,183 213421267,248556594,13103812,170 203319776,240195457,12482835,35 220738676,255147894,13578563,113 216349485,251082278,13287563,178 208779708,244522538,12806433,237
212446968,248194538,13064872,289 213533821,248916215,13145278,579 207687589,243957891,12756076,71 212532156,247714416,13056337,44 212427562,248183489,13071717,176 212073213,247714413,13048606,149 216256019,251433604,13309599,240 219285707,253694281,13481470,34
216139373,251451338,13285398,270 213162738,248384735,13070918,2 214087253,249224977,13160311,144 212276269,247937799,13084525,45 206922715,243148533,12679627,7 209359159,245372671,12863607,13 209255676,244963702,12841040,5 210926558,246705035,12950674,152
209835395,245732702,12900040,248 212709978,248158108,13093008,103 206954888,243136449,12697465,83 212556789,248050852,13066473,203 209821949,245654882,12904570,63 211760775,247820955,13066779,34 210303181,246164351,12935735,22 209752380,245470170,12887714,18
210916618,246524040,12957883,226 212797163,248164633,13056366,103 210096983,245917387,12923822,117 210523028,246588963,12947417,100 216946364,251970430,13336755,35 208499597,244269934,12787842,67 208430964,244584552,12807625,27 219697238,253887826,13490125,67
210865008,246649657,12966131,142 210440204,246419225,12962098,26 209951902,245691309,12882000,31 205970200,242490449,12668287,809 213462383,248604885,13117044,40 211669196,247272433,13020045,580 209207669,245358375,12863705,56 210617888,246086186,12923278,21
213893527,249464036,13178383,27 209176356,245012184,12861506,122 208911954,245194643,12886995,236 212205258,247984551,13053533,107 210464475,245901357,12897194,57 207978388,244094247,12771393,70 211802784,247702057,13039700,144 209071778,244862357,12823906,4
209390435,245131238,12854829,159 207054230,243421780,12754422,81 203430943,239928834,12464901,140 207294590,243305014,12729295,457 213834098,249154158,13155973,26 215478927,250759700,13289028,629 216256598,251236916,13296209,40 216121956,251076477,13284478,63
211117167,246814546,12982636,149 208716926,244771144,12841600,29 203358317,240132721,12514647,137 211267728,247201527,13024261,37 212971893,248596238,13108843,84 213376351,248673386,13102122,36 217256054,252346740,13369967,180 214943247,249914745,13199026,423
212353453,247688563,13012563,42 205902838,242329692,12670964,210 213832076,248983111,13155616,155 210640275,246612873,12953007,72 218417854,253241459,13426929,173 208288650,244253965,12773679,138 207983253,244035368,12781731,26 211004810,247076377,12999025,21
212143052,247559182,13056452,87 209204414,244891120,12822430,140 211961707,247532355,13002361,18 213308738,248732197,13091884,106 210029705,246041078,12945967,162 220790077,255367251,13628608,275 211701396,247048440,12993448,30 213058417,248863843,13155934,38
218384566,252984646,13405350,17 210767749,246548684,12950391,158 210978177,246934905,13010701,70 211466053,246968430,12986246,220 212233526,247780509,13054536,61 206953509,243470022,12741214,86 216813317,251825394,13360910,27 207845209,243741631,12744009,97
209443905,245099708,12865814,316 214881903,250275432,13232814,351 206660798,242892246,12676817,62 215538414,250672261,13264976,69 206451290,242496234,12661581,23 216032223,251088922,13298099,116 215683431,251195240,13285963,33 214074972,249432388,13171324,45
211067294,247018760,12982104,310 213261741,248673254,13163615,741 213158374,248626547,13085315,252 209177254,244934125,12830912,146 208552494,244556004,12815339,60 209322704,245278241,12837116,112 209182873,245423210,12876395,528 209364458,245385186,12874921,17
211070390,246756274,12932057,22 214384365,249833713,13241884,260 210045816,245994400,12918603,442 206232336,242436194,12655766,23 214208572,249637360,13197069,64 202621390,239776782,12455500,101 204686654,241195636,12577592,93 215181868,250320543,13244165,67
206334080,242210803,12663284,104 212784829,247702178,13063698,53 213251777,248247458,13080058,266 205416865,241405828,12594996,32 212649478,248135602,13084122,35 207459035,243823964,12775367,11 211159991,247009194,13005487,189 205788130,242117594,12677981,33
209179963,244919407,12839761,13 204400459,241001590,12540013,9 213117932,248747144,13123028,17 207961147,244243636,12812288,28 216631985,251354610,13315469,140 205189740,241466547,12627952,304 209548112,245319866,12857291,156 212096727,248122607,13058135,137
216833801,251767180,13335592,105 208709678,244793761,12818236,138 212661951,248649953,13098289,70 205642900,242313039,12641975,3 214264863,249568833,13176973,147 200778292,237452906,12318126,33 211683305,247227814,13002023,53 210151595,245171878,12845818,273
213889366,248942270,13106267,198 219135119,253439784,13466966,6 206604734,242482325,12663153,94 210665770,246273158,12948119,106 212180313,247665420,13018857,69 210000690,245427029,12853033,174 208040256,243880216,12782500,11 207555647,243641103,12755250,8
207014471,243446630,12726948,123 211856152,247558021,13015494,16 213291961,248648464,13112787,732 215939068,250925041,13244234,45 213093650,248479937,13098359,189 209668784,245357466,12872043,76 210536462,246175072,12905154,1 209147651,244637162,12828042,123
206281334,242784157,12672619,17 209522484,245441129,12884981,124 215869045,250868228,13273035,398 212818623,248361021,13078301,477 217184772,252136903,13377311,9 206593972,242546736,12669080,30 217195979,251812420,13333011,75 219558495,253392044,13439524,33
209436493,245166166,12872389,228 210174877,246320731,12932203,485 215290720,250327603,13232147,55 209942229,245991634,12895229,58 211701521,246592551,12967261,84 205586603,242463014,12672873,267 209058094,244796017,12825015,175 208704177,244724694,12820210,318
218595927,252926472,13433061,36 214089467,249026196,13161863,173 205963365,242311395,12645633,23 213138307,248457432,13105818,120 211645206,247091418,13003236,211 211876000,247432548,12997844,80 207674260,244054536,12796994,233 210962228,246913570,12963720,116
213409328,248399855,13107108,183 209375848,245306169,12871093,48 209329327,245061119,12853064,28 214768884,250304274,13210935,152 212022467,247401949,13031717,8 209804111,245535455,12903695,136 214917144,249953355,13181664,168 218914867,253482342,13453945,11
206359167,242684863,12681416,47 212559880,247472766,13004473,176 216973172,251090298,13300954,105 214624214,249905641,13218410,169 211947116,247610941,13032028,38 213826458,249285777,13135749,5 206544428,242969050,12699728,29 211435896,247164287,12988912,161
214035212,249491167,13164693,50 208855719,244788888,12850833,13 206843153,243348367,12731050,222 210818437,246165974,12913704,15 209668900,245697472,12900002,3 212751037,248159478,13071800,262 210735810,246703637,13000598,8 213407040,248539500,13098063,238
214497593,249633440,13158159,203 209714064,245424423,12887623,254 206308417,242407354,12656253,187 213518169,249066577,13119862,333 210940962,246831662,13007940,39 211850899,247413683,13015713,9 208764873,245081323,12838304,34 211341116,247104575,13018174,311
213764270,249187740,13150243,10 215752411,251100583,13289750,122 211271650,246854639,12974459,18 205942755,241976694,12630986,34 211277631,246816071,13002092,66 208801402,244646528,12804557,325 208077447,243986582,12781734,11 219560734,254150272,13497935,161
210752613,246364409,12946523,137 210753085,246699047,12968711,19 207667511,243978928,12767624,57 217522878,252285206,13380699,9 213254635,248542088,13088256,52 214633129,249706413,13174485,20 212560199,247729981,13057517,43 211346630,246912493,13004227,53
214648236,249313087,13156696,22 210408431,246245894,12972354,26 208120574,244528690,12805199,12 209883513,245717148,12893116,16 211265870,247255001,12995196,112 210966985,246746586,12976553,179 207038364,243175690,12701861,106 208951229,244725183,12819754,36
209486605,245191563,12848790,118 209282974,244900582,12834640,34 214461351,249884383,13195678,238 205681815,242613553,12648184,170 212661927,247804775,13032834,120 206598594,242762491,12668219,79 213496476,248629002,13119985,52 207663733,243845664,12761062,280
210074529,245890239,12929208,80 208299963,244672601,12791793,491 210161012,245966944,12914405,7 207710882,243732215,12743823,23 213140254,248154658,13078766,79 209831993,245363938,12861271,14 209139451,245069551,12848757,113 214186424,249314002,13175814,90
211645929,247359131,13022647,143 206324150,242411496,12659519,343 209204456,245094449,12843383,100 205110308,241415605,12584938,310 201692347,238833751,12406818,36 209301503,245008912,12827462,314 208771388,244636784,12803865,45 211772668,247638255,13041346,72
210264062,246017945,12902903,114 214431803,249523308,13177494,65 208833826,244758564,12834934,253 202478519,239232346,12440510,493 209124198,245065588,12845112,19 207634894,243632743,12757856,83 211711503,247644936,13035008,127 202047252,239123257,12392009,53
209828717,245408512,12866637,307 207167541,243409461,12743712,312 212192206,247701325,13062691,100 213397222,248381534,13113580,40 213411530,248804716,13105254,239 213437682,248463693,13083784,155 206388183,242761073,12679279,43 208125097,244213684,12801797,202
205923254,241979024,12626024,555 203929719,240490122,12525605,87 216149857,251341310,13316480,56 212319686,247761679,13044958,21 215553147,250504823,13274769,302 214459708,249624643,13175474,18 207753034,243643235,12769139,156 210459884,246114254,12920551,100
210439465,246159527,12957697,31 209005343,245111494,12847778,32 209402326,245383650,12876997,28 213616552,248694656,13109100,10 211253452,246591075,12960583,14 213826039,249035965,13147127,474 205835770,241901662,12620221,83 204576064,241382338,12576516,353
209742994,245390819,12861324,148 210962964,246389232,12967654,426 212376012,248095605,13058957,12 209872489,245531128,12881884,221 206044825,242408992,12670678,328 214463270,249509760,13190601,68 205974074,242558531,12672014,40 210981499,246366791,12930369,35
217164729,252180637,13373873,380 212240206,248168730,13070909,103 210876882,246852289,12968299,89 216205192,251230369,13301766,145 220381456,254595132,13543975,16 210699173,246442826,12979334,302 213836882,249241481,13154565,282 217482683,252333299,13354296,184
205015670,241428113,12595625,33 213616007,248896843,13128990,103 213955692,249486201,13159013,38 209993666,245618562,12884863,119 212430449,247642955,13023630,73 212827153,248215035,13094100,175 210012903,245735239,12907850,17 211435478,247431190,13038899,141
213557082,248683190,13098185,95 206049620,242290030,12685241,7 214266024,249304142,13150060,240 210932295,246250586,12934857,228 209742965,244922448,12862862,105 211388763,246741292,12989896,45 211107513,247114840,12989539,139 207192665,243732783,12751950,359
206952342,242892887,12695589,211 207398059,243876420,12778945,45 204059949,240788803,12526516,113 206865315,243001014,12719285,325 214819539,249522045,13153106,58 211544804,246913301,12976653,146 215716472,250953512,13268439,33 211990774,247592845,13034103,46
205307394,242084334,12628177,95 211654438,247687283,13029305,548 207346772,243737589,12719046,33 210494720,246424884,12952979,32 206674399,242740199,12685112,47 209615089,245571783,12858192,8 209861624,245390307,12878889,11 212404348,248021395,13065315,93
218957770,253477641,13468600,63 210815273,246293463,12950436,61 213904005,249274288,13177391,31 209905145,245990400,12924882,84 207579544,243683891,12748040,64 212615850,248120693,13067641,358 211862196,247103678,13011715,59 212437769,247563740,13026010,118
215448725,251012553,13309761,258 220643569,255251648,13598370,6 211573589,247074229,12986465,252 208639665,244460559,12818353,305 211754677,247194811,12999386,149 212073565,247866142,13072904,162 200460630,237874926,12333983,12 214026144,249365924,13162861,93
209710562,246088734,12926362,71 208376801,244184700,12757059,112 214012486,249334071,13154960,217 206810217,243321590,12733571,76 212522341,247565024,13040169,104 213723727,249388889,13176667,292 208237007,244580086,12820699,65 218044652,252470226,13408363,94
212861578,248191726,13057404,121 212480086,248169849,13095767,338 209731592,245629602,12928627,14 201510722,238913433,12389284,557 208855983,244849042,12819800,50 210892235,246275094,12960326,6 213479244,248841914,13120384,117 207291076,243368031,12704183,104
208414349,244406527,12807987,56 215907502,251394973,13295239,33 206993859,243385317,12736046,201 215456741,250323187,13220352,114 210378219,246297511,12915605,27 213218301,248166079,13040791,27 211700372,247154425,12993759,76 208008572,244213455,12784777,50
211101306,246190334,12921873,17 206112538,242240566,12636277,99 209059093,244478590,12816427,430 202140107,238738804,12390272,18 208330385,244427665,12781626,15 213593278,248763626,13081693,59 212724629,248122376,13070778,56 218404257,253407334,13468462,11
210367380,245976913,12928355,201 207609607,243804448,12757290,105 210418525,246438718,12917116,9 222051771,256219770,13641338,86 214316781,249408964,13172747,25 208186514,243939949,12782564,88 208771850,244373391,12797207,5 209840257,245455103,12884028,431
210776523,246933062,12981487,22 215059355,250477082,13216098,23 206408736,242345696,12615865,110 214483241,249220366,13164623,151 211684710,247409506,13026540,42 215422379,250517049,13223750,37 221036057,255270272,13580233,96 204986919,241979254,12625103,75
205565231,241859685,12627663,226 211467691,247374358,13041313,181 211788942,246835219,12969823,10 210418542,246097784,12922370,65 217839185,252139280,13349114,196 212544579,248258261,13082562,488 214291831,249422090,13136635,58 211940820,247162368,13008907,16
214681178,249908709,13200660,73 212037552,247913191,13079325,684 205113319,241357445,12565271,267 205608234,242144611,12641558,98 213512301,248903304,13103242,78 214248020,249406102,13168763,291 212992909,248160295,13092209,46 213942105,249656910,13179516,59
218641964,253274886,13478326,87 214120844,249187399,13134482,5 207508269,243574731,12724145,162 215131711,250316561,13237677,276 211434000,247105138,12987101,209 212615983,248294037,13080709,16 212564230,248213029,13079427,162 218695466,253577802,13484044,23
211369757,247091243,12993262,80 208407593,244038931,12741576,10 211684903,247268857,13005989,262 212069133,247809599,13040394,131 209774088,245452366,12864265,40 206787896,242788505,12686429,36 212123997,247468036,13003849,315 208800298,244380267,12817670,86
211516946,246768499,12971155,182 210474283,246202640,12937852,59 206632651,242917740,12658075,3 209098545,244786241,12843113,133 213216633,248887687,13146826,68 218314649,252869822,13422555,155 209447868,245520987,12901557,168 212733885,248413800,13120141,29
209264011,245406604,12879450,87 210422280,246173493,12946163,31 204961119,241148493,12567384,139 205763015,242030255,12599753,120 217748503,252687580,13387415,134 220945043,255453532,13611514,304 212648178,247549240,13018746,33 205101392,241407472,12585466,46
209687220,245718375,12924867,88 213063902,248391395,13108464,196 207859237,243910670,12774415,72 213068712,248879482,13144265,57 213921776,249314947,13161080,147 204732559,240942639,12545218,125 208500853,244250779,12802626,98 211906992,247322863,13011683,61
213000059,248261202,13093209,371 215492972,250323007,13219975,90 208402173,244237855,12787095,29 210065943,245664785,12888025,39 201383726,238284527,12378810,390 211567658,247609659,13044424,50 206783733,242815134,12678321,525 210696527,246544783,12963666,15
207661178,243335226,12734486,121 205321265,242355994,12678995,38 203037487,240248470,12490483,50 209302504,245325692,12859200,117 210200664,246139918,12943310,10 212836672,248261787,13086667,89 204227434,241342179,12553275,302 212952981,248513859,13113201,219
210893423,246685273,12971471,577 209541619,245594854,12907547,27 215842820,250741814,13288947,110 212578393,248238249,13072442,214 210465331,245969109,12893540,250 210652050,246125650,12908184,16 204689946,241169724,12593730,191 212810436,248139802,13042640,52
206019090,242784402,12650506,38 211325856,246645880,12968205,193 212665725,248316148,13082306,439 214050504,249239583,13149701,68 211599874,247044945,12995018,152 204086757,240384276,12527067,170 213196955,248579873,13120624,91 211809141,247510996,13046451,66
212299801,248390486,13095280,481 208144466,244068349,12787745,29 211442784,246967557,13004211,115 205308327,241786356,12617608,65 213563661,249079172,13141076,247 210716804,246556327,12974774,93 205163931,241703239,12584670,88 210152122,245745112,12908141,226
210721638,246368323,12956615,156 210276282,245698749,12878738,228 202830320,239859101,12480780,32 211603433,246935248,13002120,111 209041145,244724018,12842523,268 212062267,247362378,12992537,126 214363248,249545645,13155496,55 209649969,245078048,12875048,98
210347592,246314642,12935356,75 215465125,250378410,13201638,61 213582927,248590059,13122540,10 209815882,245495270,12877275,274 209104490,245211333,12885437,228 219197522,253451247,13431072,19 205683744,242257584,12654705,191 211773825,247253461,12998150,3
213132002,248272081,13115223,227 213049121,248369183,13112334,170 212957260,248544116,13065955,156 212555948,248408943,13098327,491 213413715,248886293,13137874,25 209440329,245285283,12864199,29 214741375,250318509,13214181,111 209817100,245774052,12911271,71
215721760,250735506,13276157,374 216649300,251419728,13315120,48 201922010,238870800,12407479,7 212586238,248122130,13076648,23 214083780,249417648,13146248,163 208293287,244428423,12800076,54 210670772,246216359,12952138,80 211536212,247418395,13018902,131
210218178,246029360,12902848,151 206921499,242916854,12697353,89 213061530,248409688,13082210,59 208317496,244301709,12790463,137 215753628,250914302,13261939,98 218515045,253211190,13460288,56 204751739,241329915,12553954,134 209306239,244905883,12822031,154
212383861,247617519,13008099,102 210265426,245655535,12875372,79 208998692,244630582,12834255,138 216543809,250934446,13277354,185 207716836,244170817,12757647,158 217373390,252300147,13381517,106 214480077,249589101,13191277,123 213176221,248606613,13073846,161
209296943,245437063,12871478,17 210294155,245777961,12920416,30 202954485,239591014,12467284,308 208595995,244664291,12837787,2 204600804,241124998,12587870,169 213723542,249209257,13143423,33 204804027,241497087,12596029,64 211450327,246799317,12971301,8
217402967,251897404,13358755,152 207779556,244306946,12793627,35 209858603,245678421,12887422,247 217418172,252006808,13367456,120 210378820,246963875,12999281,388 206617755,243037993,12709961,35 207227576,242791571,12655246,45 211170744,246896829,12977795,54
213404454,248714514,13091739,103 207702244,243645408,12762842,188 212682265,248048090,13084774,192 216239878,251289512,13343575,137 215390882,250077587,13221603,98 216265037,251044209,13287112,157 213435295,248915067,13131472,240 205229371,241728645,12597334,193
210049274,246322471,12948405,50 212623666,248510377,13069884,60 212761678,248703071,13102067,79 207916682,243977716,12774045,50 208846057,244572666,12807788,120 216769787,251348763,13286992,105 210552973,246327078,12945725,30 205130212,241374763,12567534,90
211258626,246779947,13009849,149 206814715,243444241,12760473,94 212171005,247371696,13023176,148 208324259,244271772,12771502,132 215160498,250259367,13268548,46 211386255,247176692,12979545,283 211017150,246708240,12945182,13 207671037,243826639,12755016,13
209464488,245064433,12866042,85 219161746,253334910,13436559,210 210200091,246084071,12933127,73 211516090,247224756,12992101,167 205417712,241872483,12646689,18 207927742,244277541,12775722,30 206120211,242203549,12635526,118 209462994,245418218,12870723,51
212806382,248477945,13105690,168 209279846,244743338,12796364,283 213570624,248726103,13126711,70 211937918,247407786,13020253,283 204424795,241072590,12575643,133 216588356,251167933,13271112,31 212488882,248009575,13048618,194 210173420,246057772,12925109,35
215240397,250520085,13264023,71 210233012,246247221,12933587,97 211645105,247286327,12985450,142 206766313,243034699,12696338,323 210325238,245972918,12908737,19 216510625,251213192,13328244,8 215973454,251041502,13260580,166 207810937,243999887,12777852,8
208773432,244669100,12814281,68 215737853,250487470,13219301,9 215663632,250957732,13293864,97 213246769,248507042,13079661,123 220377147,254570726,13532946,282 214934066,250394987,13257416,385 207017992,243422649,12754241,328 207672535,243790202,12778999,151
215774435,251079093,13282292,329 208568225,244845024,12819629,45 212526839,247833100,13039689,26 210479697,246167468,12918476,319 208258054,244448377,12826981,235 209589954,245664615,12898321,115 209294878,245458145,12883342,439 205575989,242453148,12660867,33
212200357,247461438,13028225,67 212876201,248095601,13097511,11 216840257,252201065,13377831,271 210282211,245933413,12921569,88 206593341,242741965,12674258,11 215845362,250588670,13257427,230 210015172,245943289,12920012,237 207257602,243556754,12722851,45
212595941,247639211,13053788,88 208857624,244717666,12829453,8 215957205,250916607,13269167,140 214685216,250027190,13193942,121 214477453,249374884,13154883,19 201212966,238287974,12333720,11 206856214,243089786,12708848,172 214338870,249627197,13186328,384
211849248,247074386,13000646,31 209428465,245519303,12881766,184 216229863,251399099,13306683,223 206899540,242803681,12679828,244 219687388,254161510,13525496,156 214233060,249726152,13193748,101 213390163,248420064,13114871,151 209517178,245090958,12830412,118
214160910,249417997,13160588,312 210187965,245806647,12898404,195 212292975,247295735,12992805,224 211269468,246483247,12943248,310 211663716,247194307,12964996,161 207933129,243990818,12785066,46 212675825,248115510,13079240,115 210288357,246138830,12910703,101
212687205,247961953,13064710,114 213879658,248974258,13148208,162 209269444,244639873,12802314,39 211174524,246957867,12967746,55 209162446,245365749,12845971,145 213673543,249235623,13152228,65 212043380,246987510,12963643,143 205807982,242010645,12629208,18
210225480,245978064,12906806,190 209016570,245160462,12844423,39 211525749,247229214,13025555,121 210286683,246173014,12934267,54 208042213,244077613,12764039,154 211122261,246467234,12933538,409 207673151,243824112,12778770,27 216106311,250849797,13275181,85
217098940,252268401,13377355,161 217071184,251690268,13314656,97 208093051,243977522,12775725,9 204999970,241303143,12556119,46 209363011,245177523,12839431,241 213958430,249308381,13160932,214 209382116,245507241,12861916,168 214418791,249654849,13182040,211
211532950,247164091,13028922,371 214074560,249160819,13173182,6 213786196,249320923,13172993,15 214485051,249277023,13174355,31 210617017,246382235,12974893,14 215344556,250259799,13243073,476 207751846,243571173,12775764,12 217701645,252610769,13390448,81
205932314,241883394,12602047,8 215226918,250746089,13282308,61 214901742,249864216,13216083,41 215168338,250347096,13238748,87 208793286,244354609,12789374,198 207148862,242991936,12698650,81 207973908,244311279,12788450,356 219106765,253453220,13456595,81
216353152,251666408,13314538,190 212834173,248319034,13066380,659 211741486,246827489,12999777,165 205587742,242134802,12604348,105 203479553,239998854,12487908,65 207315317,243465662,12738869,323 215191594,250268456,13236911,62 215037905,250138643,13219669,34
213909684,250049301,13221300,214 206989921,243574542,12761513,39 213526714,248957812,13156416,88 208519055,244762985,12834792,87 211917213,247176388,12996072,12 207260470,243309061,12723441,42 210584129,246199495,12951129,191 210240406,246035521,12911383,92
211174831,246771475,12977912,18 205722501,242480841,12629967,12 210653293,246195410,12937899,125 208686334,244345616,12781274,102 209948296,246210412,12947016,171 215850097,250683942,13261985,19 215457449,250204198,13192554,196 207749951,243559410,12719114,200
210743141,246307387,12954822,284 211718806,247670897,13045264,105 211852831,247626295,13039399,132 210378125,245934260,12920098,397 212909405,248215805,13083410,398 208354167,243928122,12759335,47 211589945,247545719,13028776,105 217608426,252612765,13346256,34
220291286,254651298,13550210,64 212985450,248530314,13106825,64 216643045,251644317,13283939,103 202935091,239985207,12508317,55 224997040,258291827,13801315,226 209500298,245466187,12862084,39 208030340,244153798,12803416,14 213831037,249182782,13173741,114
211546087,247376301,13007133,26 209703358,245469162,12875022,56 216989511,252151408,13326273,69 212651261,248200603,13067777,102 212409523,247839277,13016742,102 218918074,253691386,13485067,93 211221128,247314746,13020668,145 210331580,246343246,12929072,8
209370073,244793466,12788784,19 215563634,249976742,13205170,170 207728968,243991058,12767781,84 211566616,246374946,12967019,265 207945324,243674276,12755798,135 206294812,242565844,12679475,12 207669866,244033841,12782819,122 215242566,249664757,13168459,212
207765941,243733007,12764244,553 205077904,241357906,12561381,55 210224434,246174316,12934240,58 213650223,248661809,13117534,5 209122748,244726893,12827027,113 205142033,241527553,12608850,77 209266500,245308527,12880157,69 215386303,250878025,13285811,330
208721984,244221304,12784898,31 218561075,253435569,13439972,213 210221451,245743228,12897912,418 200356772,237735641,12353040,291 210810671,246460775,12969315,74 209345855,244768935,12827900,117 216504017,251647221,13316677,410 204356445,240739971,12543018,56
210762086,246347106,12957113,212 213431406,248940023,13113732,101 212392689,248052448,13069661,111 215153803,250344445,13226136,24 216060907,251084691,13299966,186 205770118,242214736,12631382,115 207302717,243233483,12732404,55 215605398,250584516,13252741,43
211024042,246796101,12973304,50 213993709,249303632,13153086,350 212789017,248128716,13064860,107 210819655,246420045,12935322,39 204536473,241637121,12593098,282 207161477,243647958,12737893,59 206144737,242621376,12646278,203 207575342,243695987,12734485,176
210960125,246266799,12957323,41 212853180,248026572,13093240,107 213762491,248771549,13124121,60 214177550,249659490,13169593,117 211300357,246931776,12994269,76 210617073,246072707,12921137,41 208873827,244760571,12819157,8 214563840,249496336,13178034,44
211697737,247410341,13000887,94 206928530,243177631,12733732,38 212933788,248069754,13057300,3 209107332,244819960,12851234,131 210834590,246300509,12956788,11 215007288,250259090,13244456,144 208627284,244376547,12779926,122 207353801,243430455,12732770,132
210545820,246484072,12965321,15 209162377,244848554,12883557,83 208699927,244438399,12796628,172 216897505,251837066,13374926,44 210518141,246024820,12909324,132 219420814,253643600,13465745,41 216124113,251325515,13332761,55 213983454,249479127,13175986,24
212664530,248017857,13080212,98 213275013,249355461,13147124,299 203907666,240793492,12543255,153 212132439,247926237,13024434,34 214483477,249276553,13172999,66 214665666,249775204,13203471,21 213557960,249206521,13124351,158 213402944,248669947,13107225,398
208545103,244439273,12795283,197 204394856,240873179,12561558,27 215129071,250072992,13219788,14 208876034,244702710,12812501,82 209509308,245648058,12872905,135 210781459,246370170,12940542,115 209911879,245968202,12902689,200 204036025,240424770,12540877,29
207537716,243741662,12755036,27 212887531,248016867,13059636,54 214632996,250178449,13218529,43 210555197,245870373,12910497,6 212361897,248389056,13092707,279 208281801,244398257,12801700,383 215569962,250286093,13210378,24 210664200,246398345,12954781,252
207405141,243257551,12719853,179 212803283,248606851,13129637,273 213974429,249559323,13164934,31 210531161,246344776,12926323,176 206765578,242960501,12693920,46 211757013,247997314,13084548,587 203146930,240117040,12490402,88 215716192,250330605,13246725,250
209716266,245560857,12880322,91 206855926,243229698,12705399,19 211360707,247133933,13020129,44 214456400,249469263,13160357,18 210433986,246438893,12941296,103 214896807,250113583,13225466,171 203974730,240899304,12538890,229 212334872,248026462,13052993,75
204649311,241064856,12551875,15 211017005,246965853,12985546,67 207550947,243925147,12761955,6 212857993,248712586,13102711,39 206680929,243162984,12744187,214 206313028,242791786,12668426,99 205725694,242485672,12645809,64 209563483,245196752,12862278,7
204656700,241440316,12556047,75 205363734,241725671,12615937,61 209905272,245602473,12906989,130 207912253,243845030,12741411,50 210769551,246590733,12938855,33 213280420,248663823,13109965,18 215751240,250316767,13222570,23 213369262,248396581,13076040,27
217536135,252674737,13355501,19 205600321,241866365,12604835,108 206605257,242784828,12718167,3 209754023,245594296,12893531,31 213165398,248712109,13103544,287 211525318,246890534,12986694,68 211209641,247199387,13001170,173 212093256,247748323,13024544,317
212082137,247688433,13050084,11 213081032,248435432,13074715,41 206610958,243121999,12702700,18 218126561,252809561,13387050,21 211943245,247629778,13052941,82 210088433,245957692,12907408,233 211757422,247327771,13038448,160 210718119,246701901,12988343,131
208107197,243959845,12744641,16 207274498,243762045,12771843,98 208334171,244886813,12843466,71 206643984,243012373,12720889,177 206540862,242908126,12695695,131 207749627,243319726,12700848,74 213900953,249100574,13118577,51 205743821,242346534,12645882,137
203880584,240963901,12533543,19 212700269,248151896,13044318,139 212245571,248045278,13065056,84 215202991,250104693,13212370,33 202059622,238709554,12370481,153 205759083,242119526,12629650,73 211686469,247329078,12994212,240 210473421,246194023,12956671,64
213243779,248150701,13069995,82 208637963,244223262,12820953,369 206853365,242602790,12676472,102 211240707,247146717,13007291,217 208896795,244799000,12827047,49 213797483,249040849,13160902,149 211402717,246870765,12981596,141 211491996,247194258,13007348,151
210139505,246062726,12934654,297 208826325,245222868,12879351,76 218256988,252936742,13425298,497 214241829,249109968,13137791,61 216843321,251623609,13311898,77 205929182,242412300,12679570,328 214174234,249709165,13182996,102 215541236,250670611,13278990,43
206446209,243053656,12691308,88 215791583,250763605,13281780,311 213832230,248914981,13144742,229 211938885,247487285,13031340,369 211376637,246829883,12963334,703 218117500,252787092,13435083,123 217687371,252342565,13368329,83 211622934,246926569,12976141,58
209556887,245896040,12888364,223 207462333,243671158,12724268,175 209626809,245265624,12862011,14 214490226,249922185,13216656,108 214477904,249584555,13167074,33 212932638,248592430,13086416,101 209966971,245410971,12884576,142 216863410,251705563,13336450,71
217582193,252068197,13345909,17 210451915,246448670,12948235,236 208988553,245155387,12878869,19 218961890,253405401,13435589,128 206229942,242796771,12690146,39 211644741,247660782,13039493,61 212492696,247927523,13036418,85 212844522,248109091,13074053,249
210633370,246043046,12924000,387 214223661,249668159,13180390,164 206246170,242592131,12675964,59 207504939,243745820,12746375,350 221337477,255578119,13608286,20 211666279,247067814,12998575,160 214441571,249604371,13186517,58 207724463,243821775,12753210,81
207970961,243903302,12742588,57 211510314,247554236,13011736,171 211102875,247052163,12985605,125 210698776,246066298,12932360,183 215358792,249823049,13156054,21 210822267,246739865,12994501,103 213694194,249007264,13133995,3 215425337,250834463,13272892,95
211075318,246428248,12947392,237 210378452,246213195,12927470,185 210063406,245709616,12893545,227 209490589,245930233,12906747,89 207268437,242957407,12697798,12 209541352,245530781,12882796,51 212251111,247818192,13031273,636 211530834,247132890,12969191,65
220936593,255239183,13579652,153 210407888,245909656,12889918,21 212810369,248139275,13081737,33 212279430,247727021,13067584,20 211481310,247114775,12984619,137 218180827,252569411,13395205,29 206064934,242822632,12683917,114 209993891,245774766,12898965,24
215088236,250429616,13248724,69 206053792,242113550,12645885,164 219661400,254363366,13521436,256 209037804,245357305,12863972,33 210273402,246045618,12934481,90 210398747,246054265,12888186,8 211068465,246917377,12967901,15 211398449,247138304,12995459,160
212341766,247499005,13018487,98 203580258,239956668,12489188,395 209119305,245292004,12881923,48 209543600,245382285,12881854,9 214861746,250371788,13234691,4 203351240,239852677,12507255,32 211471173,247120083,12976769,158 215418821,250622457,13262090,138
210624610,246013297,12923144,54 214489145,249643031,13145409,68 209063017,245000537,12828325,189 209738208,245910446,12912350,39 211438442,247130983,12964601,66 211565640,247148452,13002779,464 217454311,251911469,13357016,9 209222520,245069874,12835753,86
207587682,243774568,12764682,242 215887803,251440699,13313667,86 219869083,254427003,13542709,25 217261946,252488271,13364686,179 205980042,242385609,12667343,169 207120732,243405109,12707109,137 205230351,241597967,12611311,193 215978167,250623559,13239811,127
206475746,242378748,12636553,198 220777795,255244021,13583601,104 202960728,240081440,12492983,264 214673936,249901074,13193380,23 211819561,247443363,13041342,737 213471732,248576999,13082396,42 209530180,245192265,12882110,60 209715545,245556270,12865840,5
210408443,245647210,12869513,117 208929887,244654727,12810119,11 217944604,252948372,13414757,79 213016868,248586511,13126437,252 210726401,246399394,12944909,57 205528066,241678874,12579417,311 217228126,252136733,13363873,212 205310515,241752085,12614090,120
210553436,246460575,12939465,36 210066328,246094878,12956566,23 216438949,250915396,13277130,11 213234218,248701813,13117418,67 208452888,244645103,12819947,40 208950299,244742242,12817965,83 215604444,250564579,13243341,138 216064876,251181290,13291022,12
212364777,247437623,13039721,356 213913405,248836104,13110997,195 210500994,246692271,12985407,131 211673273,247875255,13038254,511 205951716,242508175,12646585,99 211864293,247528715,13037112,100 214690205,249287097,13130000,83 216598568,251440988,13296231,27
208962634,244784960,12854593,62 210799460,246030325,12892433,68 210381746,246032958,12927702,314 215545805,250883325,13298079,101 211373408,246992347,12998211,16 215191295,250361332,13231932,94 207243234,243375956,12719458,251 213274751,248764573,13109939,55
213500589,248540860,13122334,57 215524246,251284932,13296182,163 208656816,244275567,12806414,73 207554617,243677145,12753712,268 209055268,245169975,12861585,23 208351613,244222761,12781223,8 210188169,246010786,12913704,46 210498621,246183579,12908870,12
208391713,244379649,12805491,266 209223960,245432745,12900788,72 213511901,248538025,13133824,24 210131430,245602633,12899011,28 208389077,244438824,12834719,15 214028617,249019086,13165060,402 209218719,245271022,12878371,92 216683375,252078846,13389667,155
209823146,245880626,12901005,108 213630671,248738452,13102822,47 219393349,253795284,13481194,213 217039369,251757632,13330290,200 208458583,244635919,12804621,413 205704051,241977924,12628506,112 208098535,243655708,12729066,27 206917289,243498194,12729971,30
210965550,246353027,12929848,12 209207373,245101465,12836518,199 204915702,241245542,12568309,226 214075246,249227997,13141616,128 212720330,248340206,13090646,438 214539704,249817959,13183966,260 211759863,247408515,13005629,5 207293350,243328499,12740224,235
213380309,248711435,13142343,181 208805637,244896985,12839411,10 209363553,245377011,12855179,262 217155226,251930571,13357811,347 211444761,247100263,13009254,34 213993505,249235823,13155359,68 209017561,244821509,12857462,28 210293176,246055788,12915110,287
211170088,246899577,12983499,4 213514263,249125639,13154077,257 210938380,246405488,12967837,31 212184513,248201305,13029302,24 214790044,249568176,13182945,5 219696630,254066438,13488910,156 215137911,250294093,13244301,43 216389880,251347962,13312640,16
210234861,246090271,12947150,3 211003944,246512801,12943784,110 208112421,243820510,12779210,303 210220223,246148102,12935955,107 207493361,243692784,12757601,6 205768293,241472571,12576923,102 212793808,247822648,13046154,27 211348195,246897908,12985797,92
210559466,246393825,12982896,5 214355932,249947947,13208143,70 217661455,252643389,13392597,60 213292221,248718426,13123581,122 210817159,246833930,12962790,53 214151991,249111724,13163463,377 204342725,241194104,12564786,94 209407729,245197069,12877255,345
212021873,247513806,13009898,3 211159958,246732823,12966815,86 210074973,246043976,12928916,86 213121730,248716743,13127359,510 213439837,248744501,13108378,41 211335002,246993527,13005797,53 206344400,242639805,12676728,99 206272809,242408513,12699057,121
216013090,251256496,13305230,109 206937159,243285181,12729132,431 211771007,247275682,13034434,24 213158796,248571757,13115381,120 207722450,244079704,12772590,49 209862219,245719864,12915440,91 218312091,252764534,13440281,107 215039473,249949332,13213674,222
201189330,237988259,12347134,118 211494907,247105123,13001124,479 211334389,246958615,13012601,92 202370703,239318991,12453186,133 213885292,248799706,13110454,53 207907027,243692620,12732195,44 210747662,246568553,12991902,101 209061349,245458114,12853143,51
210372408,246133234,12926388,297 217045806,251796277,13319296,157 208025463,243796684,12746478,240 209649788,245646119,12876215,271 208192328,244453495,12777647,62 219040755,253597658,13470902,66 210035062,245967298,12917174,64 212578269,247768002,13050672,38
215220195,250572162,13245932,77 214089251,249516922,13179687,151 211916332,248009692,13069350,30 218036666,252893302,13398832,218 210286615,246230540,12940929,182 212341491,247921886,13063896,99 215797337,250596312,13236080,82 210954869,246583150,12971154,482
218204976,252682594,13425659,92 216941175,251550544,13318754,69 217715510,252563190,13401528,176 213164649,248577593,13092444,75 208882040,245001281,12850860,170 207841575,244124807,12797727,182 211422461,246909339,12996846,15 208849240,244814683,12818999,178
209818533,245886889,12913686,102 201248267,238584756,12382193,39 210123833,246224063,12952456,430 208243843,244155619,12796237,130 215749004,250696156,13243390,78 205659996,241831118,12587984,11 215634690,250808952,13287995,183 206571100,243301307,12738820,125
205406401,242037579,12638474,179 213530782,248478986,13096460,70 212726233,248044592,13052709,11 211275762,246906598,12986206,307 214910437,250352407,13223454,75 211288103,246783520,12968952,51 206511847,242333678,12635817,219 210828846,246191451,12932537,120
215001731,250519636,13268698,689 211646593,247153615,12998693,92 211685258,247311783,13014744,31 208410982,244350068,12803560,101 214449345,250042323,13209323,244 214882276,250071790,13226292,138 211553919,247390058,13015533,509 210136556,246554659,12968542,661
208590780,244492567,12796839,134 206921104,243558770,12735102,12 211630433,247620217,13063049,26 210893398,246795644,12934018,70 212505900,247942626,13075001,527 213944393,249163332,13136050,8 213747794,248968785,13102559,188 213704022,249153753,13133690,40
207515852,243794604,12749534,34 205072408,241897951,12624175,176 215760615,250307993,13226327,5 207244766,243293134,12765631,52 208288336,243945079,12768754,88 210506164,246156475,12925997,44 217993335,253004110,13442118,50 206576052,242971103,12692814,87
219592372,254065393,13493592,41 217437380,252667498,13429977,208 214731376,249626390,13188182,59 208872636,244844006,12828478,181 214000617,249714208,13171760,86 206441001,242553006,12657091,13 209619049,245631532,12867493,34 204565293,240851987,12543471,632
211028320,246704814,12977622,36 218861707,253685574,13477779,148 212996938,248359413,13076269,33 212575841,248254102,13087212,309 216109043,251090321,13279199,54 214237328,249163093,13160202,9 207232017,243254417,12730954,67 206678539,242907765,12711025,385
207228489,243635794,12755244,12 206264297,242884898,12699763,151 215949269,251105897,13267587,52 206921503,243297384,12739009,27 206686313,242665744,12678820,67 216241909,250957560,13277426,186 209146797,245188328,12863996,44 218426334,253246782,13452559,41
210138821,246100854,12908239,89 210822149,246483749,12939961,129 206318869,242532766,12648719,48 219008675,253766805,13491293,5 215127971,250579262,13278743,93 212312312,247534414,13016372,96 211110797,246634012,12967522,300 208256165,243845155,12768331,108
213331973,248514890,13098348,20 214586689,250063357,13203586,123 206147078,242255062,12644878,7 203926030,240635517,12539821,100 208705856,244431692,12804681,17 211386168,247294482,13010895,89 211793238,246758371,12992970,29 206674698,242715145,12679566,48
212982527,248535425,13119439,131 212017969,247630196,13044463,254 207194156,243557633,12755687,333 205850595,242059756,12636223,245 214471761,249814864,13199410,114 207328397,243336908,12726283,28 213170186,248753732,13110819,22 210601356,246421241,12959734,39
207276442,243431602,12707024,69 208857356,245043324,12832140,69 214433150,249762895,13184759,23 212340701,247588080,13018875,20 202876651,239430788,12441720,70 214689083,250146052,13216950,171 208170660,244261068,12775359,27 215604430,250951807,13272349,57
206128763,242552254,12670063,153 218867357,253607903,13419624,17 203242486,239887714,12463518,179 209683882,245403929,12882045,375 212590669,247891938,13057916,46 214126437,249041620,13144981,169 210744745,246263887,12931385,27 208540240,244472015,12809775,245
210906303,246643367,12942035,24 207613561,243928614,12770203,305 220370137,255289611,13588757,13 211223640,246845140,12963723,183 213162447,248269886,13072541,28 212462520,248303928,13056590,134 207896754,244108030,12758389,121 208811866,244679595,12839758,144
212942424,248173280,13082710,54 212425462,247952538,13073200,182 207946360,244141778,12800378,86 208197811,244176451,12758453,149 208640327,244586295,12812565,37 211872000,247374668,13009763,50 206192500,242743658,12678372,31 212065659,247893118,13069670,98
208802025,245278518,12837335,35 219649630,253920374,13525722,12 204415619,240541085,12528512,216 204706471,241345840,12594101,12 217832555,252175327,13371411,46 210339351,246282220,12950078,201 209982709,245526069,12867881,424 217688038,252611021,13411421,104
212597959,247857584,13056616,376 206833602,243198600,12707222,42 215151215,250341561,13219060,79 213287615,248468350,13091597,143 215887480,250731481,13248866,107 208992752,244552678,12808474,306 209952057,245817152,12885403,118 209784940,245924610,12920858,152
211689822,246998747,13004489,110 211977477,247235161,13009190,92 212280996,248078301,13051719,96 204924040,241730612,12598703,55 211924936,247010865,13009477,27 208171340,244123375,12798436,23 210910692,246916134,12991030,62 218404245,252950891,13435237,133
211376754,246859564,12960899,278 212341270,247761888,13062147,69 205911427,242122019,12640258,50 207447131,243674139,12728519,455 211622700,247093701,12991516,160 213081740,248655124,13102490,79 215653246,250649008,13261820,195 211402104,246953435,13019890,120
212098476,247623520,13052851,197 205611600,241975764,12613762,83 208670496,244665779,12796154,30 214713083,249722675,13185872,13 211401745,246842898,12974650,39 211263987,246889436,12985285,142 212860859,248323684,13061345,114 218216663,252461498,13412251,68
212150512,247505742,13028038,9 209601103,245023796,12847031,158 210216425,245899918,12898068,220 204289651,241297956,12576978,112 217097294,252015496,13355005,168 214968761,250541006,13238118,34 207451772,243419240,12718727,51 216894159,251839850,13368220,285
213430955,248997334,13163031,258 211600805,247465348,13027479,31 209677907,244891785,12837949,135 207323225,243600049,12737960,26 208331925,243811193,12746417,4 210836888,246523226,12947610,90 212744078,248717314,13150556,160 217109213,251401113,13312537,8
209967834,245815128,12888913,40 213359584,248472399,13066148,26 212279377,247949620,13040800,245 207709654,243334324,12725869,167 209556037,245040131,12846069,76 207376016,243747135,12748226,74 211352110,246466214,12970399,150 208783129,244767371,12836401,192
205403022,242072914,12596925,209 215059894,249903283,13189250,85 211209637,246727630,12959060,56 209092067,245396956,12880680,27 208731306,245246233,12854073,73 213351621,249028811,13117760,13 207543269,243448207,12721795,74 212304670,247866472,13084226,31
204630963,241240972,12600610,88 210225531,246254313,12915910,690 214564672,249774796,13203554,158 214015998,249558837,13182658,71 209984861,246126048,12895518,282 209666366,245375638,12848601,47 212811689,248548492,13107833,17 210910328,246751213,12939626,41
203208892,240018582,12469996,69 207275533,243372925,12717627,66 213953440,249874979,13200907,83 208166747,243617480,12781152,93 212013901,247979320,13054161,94 209779937,245819316,12899659,49 209931029,245672570,12927884,79 210005608,245328906,12879193,24
206080171,242726884,12682094,51 214865463,250007654,13234291,589 209312927,244740064,12843146,30 212422373,248031972,13055706,13 212278366,247836341,13056525,39 208365090,244081166,12792099,460 210784071,246709148,12938326,24 206900555,243386696,12755538,260
220829791,255290510,13607384,51 209197304,244897488,12832225,188 210655792,246436336,12956536,142 213679718,248852845,13138853,132 209813830,245546842,12870657,48 210060072,245867762,12889793,8 210959351,246613879,12991644,492 212403948,248002571,13075686,16
209348624,245584959,12861611,37 208024034,243865181,12741698,68 211387796,247136945,13014397,26 215509539,250557737,13260864,114 202738263,239519017,12463094,33 209011475,245082598,12869532,27 208536855,244369685,12791705,71 210460251,246393313,12981481,129
207905562,243997448,12761341,87 210917343,246725040,12956154,93 213857549,249214607,13138611,34 207509358,243344384,12733441,67 207209655,243277528,12739454,268 214720621,249884885,13239467,289 214465479,249286525,13155835,137 211852944,247647710,13035241,12
213529435,248569319,13083769,35 215122800,250022453,13187210,117 215852494,251006487,13267323,17 211686333,247564473,13028132,18 209348292,245024171,12857113,127 211211513,246798167,12987971,184 211193283,247151877,13025793,22 213310002,248323059,13080714,63
206404684,243137600,12695761,440 209085102,245041567,12839870,151 217607326,252663398,13386432,253 205851285,242113226,12624945,19 209486376,245420550,12877197,199 213071240,248533909,13110804,263 207736910,243662626,12752413,180 211192464,246844621,12968785,25
211903710,247104784,12983457,51 212227330,247651146,13025943,80 204084450,240687448,12518449,313 208625743,244671537,12836063,60 217425243,252247375,13377967,138 212840608,248502617,13083435,29 204079010,240671765,12540283,9 217294996,252495796,13395807,28
212278606,247543727,13043486,47 202612544,239589457,12463157,132 212608635,247558436,13037002,72 215246507,250355269,13221390,25 206080958,242818225,12674204,183 212627779,248182623,13078516,24 211373557,247438098,13013536,195 208747340,244493546,12816135,24
209821683,245715428,12890706,45 209283753,245207645,12870357,54 204263823,240600890,12546907,78 210269519,245833949,12899995,20 215762275,250479558,13253914,26 211352730,246854489,12962252,32 206385256,242547266,12645651,106 201853316,238889611,12414007,218
210476653,246497063,12966742,98 203441514,240145552,12492480,172 220645462,255723576,13619205,39 212924888,248038816,13043569,126 211184577,246464030,12976275,188 211032781,246602213,12961098,171 209933711,245640189,12889703,80 214700318,249933951,13222340,118
208628557,244968174,12797159,221 207077450,243427798,12746858,203 211734045,247014864,13012591,39 213855681,248959544,13118299,74 211395379,247399031,13025768,114 208943457,245047910,12823973,134 211709493,247426261,13049352,29 209068717,245069238,12874593,229
206942547,243353011,12746232,76 216639070,252282599,13389339,139 209321203,245424436,12867891,223 214833365,249906085,13174459,325 214490644,249318675,13142055,38 211143784,246723842,12967472,214 212257810,248345739,13087816,4 201346546,238225302,12375838,79
221840179,256583917,13683097,60 217390387,252289391,13393188,57 216799654,252175318,13356242,472 211677923,247137713,13007837,88 215364020,250493594,13236849,407 211184315,246914954,12976848,33 213484907,248894953,13148898,158 202001243,238926254,12390270,176
206902953,242966585,12698552,170 201947674,238648831,12402226,124 210685622,246555375,12932963,91 211720325,247175464,12992096,5 209041933,244662244,12799223,12 209938717,245958611,12924766,247 210033711,245634058,12898954,33 208299165,244297078,12833226,85
212830075,248046002,13068323,53 210946328,246414808,12961353,128 212567402,248039044,13054240,215 212731489,248099093,13066272,191 220067087,254005008,13486496,199 209424018,245353056,12868635,267 210544228,245920986,12924546,51 210734913,246519742,12940803,400
204728755,241125473,12573399,101 211891450,247983333,13086704,18 215028683,249951788,13215300,17 202108964,238827761,12414419,103 213709346,249159722,13144895,4 212881793,248151923,13064843,93 211545588,246755050,12947148,292 208763340,244919098,12852026,230
213189241,248545187,13100315,37 204908027,241333827,12569849,69 215631448,250696289,13263295,41 207309386,242966498,12690614,60 215159060,250101938,13228544,52 209282120,245270301,12858112,78 214990938,249385188,13156735,60 217505833,252267399,13379434,50
215042754,249793420,13186140,210 214964698,250276326,13210941,121 215198711,250184104,13210426,10 211509985,246849132,12978682,303 209071434,244770846,12829562,117 209914717,245746893,12886843,173 208229959,244155885,12770504,103 217905918,252739304,13410845,40
219673002,254486103,13560724,292 204565685,241125891,12558563,389 211507647,246975980,13029061,177 207302689,243413074,12730039,148 200601996,237550367,12314609,37 210340881,246144972,12923463,220 206479575,242936460,12707110,94 205259682,241768475,12621536,31
213231559,248593791,13097822,434 213305941,248313867,13099939,18 211646767,247388544,13031286,94 212172884,247736390,13044578,180 213567799,248827657,13133648,226 210494464,246132340,12941890,68 205821481,242075349,12646557,784 207665822,243577268,12730299,125
209289353,245601955,12878452,45 205349032,241846419,12597573,160 213809147,249196120,13154173,186 216024312,250955601,13308192,18 207865411,243752451,12729970,118 208007446,244003339,12769969,335 206583737,242783642,12643014,354 212724181,248375188,13076886,105
215654616,250390396,13243227,147 212949740,248720391,13082169,89 208661254,244432223,12789565,24 205836300,241947453,12635036,158 218237499,252653504,13428609,94 221702229,255924313,13622288,230 208899893,245107100,12865333,272 211959926,247618144,13017281,459
207824812,243333471,12744987,24 212464127,247816750,13032272,187 219144834,253999066,13509097,97 211338291,247319934,13002528,48 211151812,246395423,12939296,14 212115039,248161212,13095192,43 211390671,246901860,12983350,189 220465206,254755712,13566527,57
214837013,250154322,13225848,41 205984246,242248955,12662031,119 212085214,247554782,13031401,95 210239459,246108988,12888212,265 210194678,245515031,12878912,448 206612271,242959353,12689040,103 201166382,238298822,12322004,111 210562267,246070613,12933600,52
209081269,245152285,12862329,25 210814483,246361482,12961228,6 215700871,250519265,13229337,3 206316787,242901892,12698453,25 211357024,247136632,13015922,158 212853258,247999870,13057782,80 212224266,247452868,13046854,38 210882971,246618487,12954933,140
210599836,246514506,12924435,107 211334718,246821511,12976441,45 205983826,242415741,12638034,45 211807072,247170770,13003570,31 217649768,252719935,13382035,208 215004269,250515985,13242169,182 213934368,249180280,13144835,77 206617538,242807941,12686081,51
210757500,246688886,12965368,132 217020903,252156493,13351404,167 207173885,243182834,12715189,68 203832316,240866845,12543124,356 217563770,252255053,13361597,46 209997304,245769255,12916027,70 210885227,246068053,12892485,72 216518763,251308285,13286047,40
213366382,248371842,13075960,96 211660594,246843426,12981136,87 206557522,243514600,12721610,68 215605768,250842841,13244338,51 211991205,247513428,13021260,10 207054935,243303208,12743250,89 211456318,247179155,12994804,39 206379592,242432372,12638663,199
211641800,247125111,12973029,85 206640704,242817111,12672067,62 202112031,238961595,12416995,74 210550683,246317731,12921998,50 209593032,245125108,12859147,27 209659631,245530768,12892894,457 209341802,245417129,12877610,10 215575879,250679428,13269180,48
207917105,244248829,12797271,95 210932203,246485145,12937815,157 209023237,244956848,12853337,165 207188003,243187904,12689505,220 211903817,247352445,13026928,110 210782023,245992943,12939363,91 208783190,244651019,12822954,77 216528983,251170454,13290333,100
212291358,247779354,13034835,237 209246602,245199691,12859341,429 209124452,244994485,12837644,93 210702891,246391769,12941600,79 207677216,243775420,12740065,116 208971448,244794691,12779995,297 211762295,247445265,13048107,4 206499623,242626520,12685519,95
206080665,242667377,12679946,100 210925159,246873394,12989820,108 211874828,247636376,13018928,72 208319355,244417412,12796615,21 217208102,251901896,13362578,16 213829692,249064693,13140161,499 208871196,245205424,12886954,44 216674154,251784592,13328682,112
208273670,244189987,12796293,157 210394082,246404044,12926741,133 212234115,248022288,13071473,413 213804394,248800327,13124377,61 207839258,243839459,12764431,47 208733876,244219198,12795665,169 208010326,244448904,12817787,190 210376588,246178673,12928875,106
212730679,248167947,13100870,77 206190165,242580968,12662782,12 209586555,244958692,12846424,28 220378021,254887526,13580115,37 209687143,245715654,12895927,43 210319936,245928905,12924616,163 209679082,245498072,12878878,260 207750990,243745813,12746940,78
219030941,253613572,13447431,10 207095690,243343780,12721444,27 209460982,245138397,12853683,23 203331491,239698273,12467901,106 210279326,246053988,12915435,236 207638293,244066312,12792102,191 210612586,246093450,12920904,50 210086031,245507815,12897841,37
215135899,250552227,13267454,109 206903178,242937908,12683193,23 218654821,253565453,13489682,106 210789555,246493792,12962454,75 212693013,248175330,13090480,145 213184068,248719447,13104459,146 210328795,245980166,12899378,7 210867555,246420382,12957006,250
216035901,250943286,13254199,155 206687314,242738671,12682079,223 211786327,246978201,12990973,148 213387244,248264798,13096063,108 208901086,244921673,12850919,307 208892305,245075074,12870805,42 207955272,244201553,12804699,712 216789731,251780384,13329327,206
212006325,247248217,13011293,21 210769217,246660062,12981876,306 212540844,248097801,13097664,39 213481402,249004642,13156759,100 209951657,245724212,12917427,10 210747276,246921707,12991955,454 201464705,238520725,12377945,79 213307855,249231007,13161239,10
213021983,248410942,13110949,261 216693494,251469169,13324831,53 217019023,251881018,13345770,275 210699208,246884848,12988773,301 206814026,242953595,12702302,136 209189740,244758290,12838882,102 205590344,241932104,12628297,57 209114187,245251531,12853910,184
213366630,248452536,13099805,343 211050020,246591872,12981312,23 212918369,248381879,13102273,291 210040836,245614088,12891381,85 202864512,239814585,12480702,37 204692286,240990323,12564948,370 211428910,247242666,12989986,10 213834739,248823138,13182046,31
209540389,245407540,12895493,37 211779350,247252415,13019626,97 211859386,247526751,13049811,319 214932581,250254290,13224507,193 217586798,252297589,13364281,100 207799279,243831614,12749862,76 207972638,244067232,12763225,289 213699854,249003070,13139777,35
212963606,247669783,13015045,95 211720470,247418990,13011845,13 211035153,246572392,12972568,70 208911195,245551371,12910589,161 212267133,247636603,13044018,4 212097024,247385527,13010157,34 209585755,244900663,12805800,43 209505094,245299709,12869502,227
210646377,246127561,12932987,108 214451319,249719925,13179374,132 217456588,252157361,13383507,33 214095115,249492922,13181310,84 206662626,242743376,12665637,45 213568595,248930493,13137321,117 210157668,245911517,12891611,125 214430258,249867625,13207104,35
200168914,237108810,12300166,379 209873732,245566616,12877798,133 214518275,250176798,13209372,304 205075086,241657321,12602246,86 209973654,245877949,12905356,51 208053413,243959298,12753888,43 215426691,250342253,13226378,8 213441460,248730114,13109650,474
216021221,251175087,13295813,95 212965851,248559849,13093212,158 209041669,244865504,12824073,69 214946453,249403964,13146001,14 207457436,243600291,12739554,98 205952919,242133857,12622982,69 209265109,245287142,12877306,105 209999687,245731765,12878744,220
212945284,248517333,13099663,182 207860105,243699924,12761749,292 213008073,248372937,13096374,338 207480281,243536931,12721712,18 201168299,238530251,12362559,15 213972581,249279993,13182582,18 207521722,243942445,12742752,108 209492204,245587455,12904305,169
208169979,244213941,12788837,410 215054279,250408898,13234764,195 206590396,242630394,12675312,33 210799764,246518841,12954527,281 213666314,248550280,13120818,157 208979617,245253286,12873802,137 211543147,247226064,13013624,17 211619278,247318403,13008259,144
208608871,245088526,12820601,330 207169153,243477838,12712836,115 208338422,244027390,12782903,84 202458027,238976112,12397134,249 208779135,245002947,12861419,114 214826129,250102606,13199825,281 208470819,245001775,12844838,64 211575787,247456490,13058311,153
219838761,253623866,13517163,72 210631014,246267576,12923871,60 213280922,248884419,13138306,34 214653406,249530080,13156283,11 216796643,251757863,13322304,15 205083254,241921562,12589052,50 215098766,250133626,13213187,91 215097640,250083182,13217136,22
208898137,244863725,12827935,237 209379229,244747522,12834989,176 213159366,248613786,13115394,78 218834241,253091309,13440788,187 205103263,241412012,12595142,269 211346638,247276578,13028380,55 212342771,248096757,13080523,151 209680668,245699038,12893276,45
213114196,248893029,13103708,9 211731105,247278396,13016727,179 207740211,244138484,12793385,38 205275425,241942049,12621211,76 208061774,244178138,12760950,185 205818707,242425791,12661166,136 204411143,240542507,12507871,295 209058612,244879479,12818155,97
213788494,249280644,13161036,459 216328423,250938071,13277669,62 212962188,248564465,13126099,75 212389871,247831735,13063617,49 213584922,249087686,13153217,88 210402312,246204012,12948904,31 217331832,251888283,13356175,480 213018506,248586334,13116953,45
215504920,250694025,13244724,88 214072840,249174333,13127939,210 209372255,245389001,12858344,221 214740568,250165750,13218664,3 205599053,241853819,12635386,51 208119097,244485632,12797675,85 210112922,245809271,12890492,8 215034543,250082373,13201699,135
211120958,246885955,12994798,200 213152535,247961809,13059354,79 210232758,245615915,12899771,83 211397944,247612393,13029922,95 211239044,246546105,12977734,48 212485911,248015722,13037648,21 208400895,244374184,12794142,35 208500100,244437126,12779736,213
210857246,246506059,12960364,78 219486306,253688710,13490163,53 209938326,246001276,12940761,21 209862605,245673023,12898261,18 214134974,249530246,13204959,41 215591760,250858113,13279024,240 203446761,240368925,12519267,103 213596893,248786469,13105694,5
208748953,244762287,12821536,91 210867424,246545221,12964987,23 209787790,245593953,12888083,71 207966032,244297118,12777638,28 210354488,246139138,12905716,106 216541835,251868629,13341346,139 207344699,243843253,12754135,21 216890728,252172262,13369667,43
206107622,242464302,12681567,155 211848579,247193328,12972695,56 208790592,244729298,12825346,44 205107716,241154884,12570980,2 209191193,244638313,12836679,129 209485561,245243914,12863293,462 213680773,249235710,13160860,100 212806738,247897953,13048297,70
209692099,245398161,12858856,46 210772720,246353977,12953004,36 212567327,248123313,13072204,27 213188006,248674436,13105532,32 215788992,250616285,13265331,192 204688556,241357971,12570057,54 214246448,249413316,13183547,460 212143091,247672002,13036319,189
207964339,244002484,12760480,107 213606601,248772734,13110378,146 210552309,246460399,12955127,28 204912336,242058550,12650950,56 207828576,243998545,12760664,256 208688016,244993097,12853097,100 207438197,243769433,12753138,95 215401599,250512970,13281892,39
209585333,245352707,12847427,13 214051047,249497019,13171599,150 219672871,254078774,13506697,308 205163421,241923819,12623155,160 210483873,246402242,12961796,170 205742534,242075359,12641336,211 211743637,247140858,12974873,22 204009555,240212183,12515714,139
210347513,246219971,12936933,49 208152040,244096032,12748332,216 212018589,248092781,13040121,38 213896854,249256389,13138139,99 213607347,249279385,13159873,287 206867053,243303887,12719055,127 211684523,247478685,13018258,400 205482899,242056528,12639154,61
211924274,247515447,13038497,147 208179181,244470520,12834954,17 211198768,247197617,13018116,197 206924822,242506652,12658235,37 216378692,250665770,13244073,53 212145230,247347627,12989057,56 211962877,247438339,13006483,91 217021008,251861306,13343203,103
208519972,244625889,12822119,10 210917344,246718540,12954656,18 204076881,241219634,12545437,138 207138325,243720430,12730839,27 216594314,251030353,13286288,103 218168621,252389258,13379008,234 208186237,244619665,12810765,194 207745895,243611211,12739787,15
211581433,247476693,13066237,138 216177076,250890611,13264122,358 217864744,252773903,13392585,166 205098231,241364188,12558789,100 203381041,240290902,12488286,52 211242282,246770631,12990599,86 212353433,247822151,13054136,110 217052462,251902204,13338359,24
208010592,243998458,12784719,63 207707423,243839637,12731749,152 215741426,250798471,13307108,123 208226336,244151688,12794029,101 215425507,250212572,13241754,294 208491528,244536947,12799730,320 218117883,252993224,13443016,15 208136246,244110868,12781840,65
208255177,244182399,12788260,232 208203065,244038605,12794073,460 214547636,249843658,13175766,122 211205946,246725123,12969378,163 216846873,251760414,13332754,129 208347811,244214702,12793232,45 208655057,244285911,12770311,158 208258146,244739521,12820258,74
208744459,244668875,12812548,91 210705497,246702851,12961832,187 209817081,245607915,12881027,153 212914785,248457073,13094434,11 206496351,242978833,12686669,369 215388226,250705514,13277676,13 202890361,239488475,12452346,187 214770169,250103180,13216148,624
208003005,244087331,12759013,81 208863568,244955195,12846663,131 209126826,244517199,12809045,56 217373264,252042211,13362074,29 217565164,252464074,13381775,88 216333640,251127627,13297025,68 211756118,247317040,13006868,36 213239935,248712780,13100591,125
206859307,243226792,12719417,60 211714055,247407901,13008603,52 209449856,245517634,12882415,89 212723199,248208389,13070616,98 212222279,247851526,13040840,24 204690341,241093658,12569199,16 209106169,244750117,12847290,95 214435396,249191121,13145091,142
213072215,248451012,13128400,21 214208539,249470278,13172123,61 213206326,248697582,13108187,25 216692025,251462868,13330448,184 217019973,252051080,13358662,206 215284775,250319549,13205432,57 212966704,248234941,13124658,212 210121063,245964741,12927591,24
211434999,247140313,12986274,59 215472581,250259781,13208154,48 215433991,250554859,13262456,55 209678136,245443252,12893748,240 210234888,246150771,12924261,82 211776064,247250998,13030181,169 211839976,247496341,13022690,9 208684559,244755642,12834303,14
211998830,247508825,13002207,210 207686856,243909894,12765226,31 211056797,247141621,13022555,25 212810514,248598443,13113950,57 214043717,249036423,13118696,134 211819676,247127079,13023237,90 210125633,245971175,12924267,124 210150699,245738279,12912945,298
213264084,248461722,13096266,254 205603790,241694446,12632510,6 221194287,255495276,13591821,156 211156373,247233610,13005504,47 207573005,243972371,12771067,50 214388427,249400672,13167858,46 204414063,240946612,12557284,38 215883636,250888389,13248290,24
213144741,248389398,13096130,56 210600973,246427848,12949204,260 210009944,246140298,12937940,302 206453922,242904113,12666094,512 211757579,247524991,13034610,213 217556753,252282563,13373279,62 206414671,242587873,12691464,39 210087093,245581669,12913781,188
205969138,242359678,12683285,67 208335001,244174089,12773291,133 210380538,246346244,12931673,5 213306784,249010922,13180452,382 214968395,249952789,13218554,119 213474482,248739092,13127240,94 210325250,246054325,12923598,24 215725429,251167593,13270308,19
208200158,244182736,12810419,7 215236563,250405523,13223399,94 206110987,242459004,12681407,134 210144752,245596184,12880921,33 211223310,246648317,12993271,363 208686464,244573660,12837939,31 212190771,247500975,12981868,25 211260778,246550565,12939947,140
213825345,249381642,13164437,192 222772226,257057090,13717395,99 212357569,248193395,13072341,83 204254746,240734560,12525919,60 210843367,246467750,12981894,18 207079102,243344245,12738697,106 223598185,257860902,13753502,57 217290908,252104091,13358277,135
214795012,249851569,13182547,111 207749843,244050379,12756508,323 211600323,247232524,12990124,137 211434667,247115433,12963287,47 212305137,248029067,13057572,156 207191243,243821361,12746084,94 208422991,244640034,12831315,375 210224961,246119269,12897302,12
216361589,251123157,13269952,9 211331031,247092830,13000612,171 214493314,249349201,13163450,250 208838694,244760895,12826070,11 212091788,247857083,13053911,247 211368205,247052764,12993775,134 207769895,243868847,12776692,14 215108710,250479245,13220635,151
210100541,246017313,12929027,478 211614718,246879331,13019682,29 213762802,248926210,13112054,35 216133551,250905021,13256625,57 208730380,244910734,12837902,29 209830355,245203219,12865351,146 217519605,252135106,13361706,3 211541729,247281296,12988256,222
213352986,248961942,13119210,147 197938601,235809982,12162817,26 216055991,250872910,13250279,324 208493230,244731672,12839634,101 216234355,251442749,13312862,60 211245488,246983665,12987069,218 209716414,245932868,12927474,59 208751068,244955052,12811043,71
212463460,247689867,13048258,14 213489770,248764934,13127045,209 212127262,247744557,13044778,88 212399617,248184395,13091264,332 207067223,243223237,12694964,36 208406239,244664765,12831060,304 210791372,246248299,12948320,43 209196135,245155738,12848551,136
209324824,245410724,12868813,119 208311092,244528364,12790669,112 207956345,243715019,12737506,30 210541512,246304122,12935362,512 211705500,247667383,13022999,15 208034861,244098516,12783806,32 212910740,248240404,13067895,76 209736070,245455409,12886070,28
213989140,249209363,13148593,83 216348373,251707512,13353042,37 209071338,245106928,12854568,26 206306583,242752123,12662832,61 209980118,245793131,12924190,95 211871496,247284768,13011123,42 213112913,248637853,13069623,114 210737165,246334265,12961300,165
209247494,244894673,12836405,22 204101018,240785683,12541467,175 210755949,246683949,12992168,119 216274627,251508083,13320634,243 206827353,242954544,12707735,140 206614454,243285984,12741804,138 207174480,243355829,12721167,116 216847047,251333699,13311367,25
215430905,250454862,13242186,138 209392802,245012828,12858950,182 213565918,249150500,13166799,7 210931536,246313236,12950769,227 211745576,247544331,13045248,211 211766184,247117294,13011215,27 211531029,246709281,12945122,79 213697632,248850340,13124686,324
214901879,249953041,13203088,97 208970729,244535581,12813895,60 214903956,249924427,13191649,208 211489533,247296867,13054700,45 209079335,244883851,12824901,91 212828127,248615004,13087754,148 213423481,249026174,13115807,296 212716637,248044593,13042282,115
212829721,248327566,13054707,235 211154211,247020214,13023285,71 204039051,240211916,12526298,13 207666399,243588005,12750219,87 210353358,246394354,12942398,61 210651115,246563891,12944293,328 210413721,246078103,12910768,33 214085950,248924325,13144145,166
214709414,250142101,13198888,75 207281576,243383413,12714156,90 211800808,247151877,12967667,116 216775625,251467562,13302426,248 209988556,245626773,12892722,248 209953707,245740346,12891620,224 207273621,243328874,12712462,584 202966043,239235339,12452665,76
213607712,249083968,13128679,17 206288667,242323675,12648472,100 205514738,242003729,12622862,181 206451253,242777451,12696704,96 215959804,250746347,13263976,193 214525948,249896751,13183747,31 214900552,250261443,13223410,239 210448839,246157686,12930022,7
211405686,247086323,13000438,399 210253287,246323254,12931875,21 210675803,246262097,12936866,43 210130757,245795679,12898830,187 208959923,244903316,12840652,58 205299479,241398096,12585516,9 209598160,245423529,12872711,209 215181337,250166396,13243036,89
207237676,243943670,12771211,609 211304196,246850054,12955843,301 211442423,246874431,13004680,17 208491074,245050214,12860981,30 209131421,244996846,12847641,66 209585145,245455827,12885242,80 213660039,248686864,13106762,242 212671726,247572968,13043458,43
213743458,249190491,13162312,210 206825182,243090987,12712188,208 206861524,242971692,12694479,45 213305847,248958701,13138132,119 207031693,243367267,12717713,135 219887332,254375017,13512862,143 204010385,240671823,12540310,229 215869847,251006929,13292216,345
207705554,243891720,12764172,5 220221959,254866958,13560173,60 211938590,247254961,13006622,109 209617042,245613203,12881608,29 214047273,249431522,13156666,34 212373794,247351893,13036025,109 219114861,253854665,13508634,15 210551790,245921238,12910086,13
209777121,245475059,12890024,119 215029477,250368067,13238557,392 204067607,240767362,12505465,69 209640338,246023611,12937426,64 214151896,249217873,13147705,8 205258713,241765763,12624475,4 213926267,248901859,13139180,108 217345001,252419004,13390138,315
213385868,248585949,13084780,21 214376440,249926843,13189636,21 206746689,243066702,12707452,550 207747680,243751473,12754473,22 211600790,247447836,13037520,30 207926252,243738461,12764933,344 218987246,253294399,13462420,271 206511019,242950295,12671510,114
210576138,246071276,12900817,100 215571245,250900455,13294884,424 214261881,249905664,13211523,44 216207542,251025799,13248986,51 205493084,242046089,12619046,32 209590584,246077028,12915621,184 208478788,244998326,12841926,43 211068022,246680575,12964106,32
216228945,251247343,13293509,17 211052833,246876805,12981459,153 211450363,247293520,13014026,24 206404078,242633573,12689499,135 219446586,253707672,13461909,60 215852052,250670291,13248430,275 208964339,244865493,12862743,177 215459086,251207493,13306267,320
211409758,246965746,12954182,135 214292595,249956886,13205902,145 213100465,248454596,13115020,176 206687817,243226267,12710277,176 210432230,246123593,12944456,226 212608173,247982543,13033055,50 210166028,245866213,12901880,31 206927674,243074422,12702188,16
207862123,243671352,12767014,60 209780510,245864737,12907211,47 210132040,245905806,12936892,13 215002705,249679410,13175978,104 208075334,243601276,12732269,70 217342350,251980314,13321197,135 206199924,242770253,12680371,83 214756821,250066478,13231057,124
210797373,246421574,12966013,146 204931773,241243034,12590769,426 210170960,246257217,12946746,115 211782801,247205043,12991512,195 209599390,245390085,12878036,21 213772698,248466433,13081575,100 206483585,242880052,12729978,14 212237199,247487430,13005586,403
205878296,242659877,12683692,75 207122983,243562204,12755656,53 209297547,244891535,12855433,88 211112462,246510291,12944588,40 205877836,242197160,12662336,72 207236257,243531522,12724327,56 209985804,245769501,12900316,259 211018592,246948003,12980078,167
210383283,246138928,12940302,114 210103146,246172049,12928016,38 209464328,245273563,12866675,70 205210837,241616446,12612988,80 212186565,247647817,13038057,19 218945385,253173477,13456795,129 210890337,247203185,12960600,78 213136001,248760141,13122419,128
210600936,246415546,12958462,263 221407388,255290332,13577999,124 213046125,248192456,13093988,47 211987524,247314309,13012897,54 213212973,248893207,13110282,285 208092930,244224073,12775600,9 212601177,248188353,13049780,43 215861512,250789163,13274241,170
212232642,248028158,13056181,694 214270043,249712300,13162250,136 210359707,246067057,12892452,136 207428298,243962274,12771020,55 207032296,243599515,12725201,22 216302472,251059425,13260214,41 206190556,242597910,12680657,15 211736286,247481503,13002583,23
217246143,252025576,13361126,27 207820187,243881774,12755109,75 216312108,251148180,13331211,25 213360385,248698278,13094743,171 213126317,248540865,13105767,81 213396315,248567140,13103698,109 211081403,246083810,12908408,70 210743600,246533714,12963837,146
211846866,247526532,13025478,623 213161156,248821044,13140959,321 207717232,243928340,12763639,137 211381583,247057670,12977269,271 205421828,241828059,12658236,259 210159286,246028183,12912333,33 215124781,249634991,13179425,11 212040645,247763336,13041205,104
209982907,246088215,12952242,2 209977661,245953167,12890601,141 205615677,242051160,12648185,147 213476528,248451577,13080187,76 206697299,242858523,12718379,45 212421051,247840119,13051296,23 210945439,246686031,12979356,251 205405384,241735414,12607721,89
213775285,248865892,13117860,10 209644847,245318877,12861682,85 209378630,245436119,12897133,53 217507484,252008271,13376536,87 207927603,244338947,12786342,332 210314332,245806821,12915058,81 216475615,251292847,13266548,229 215171743,250335698,13203277,5
207658303,244300537,12791157,102 212211159,248058458,13068880,47 213792707,249026272,13141067,132 210517178,246441463,12956456,236 207148385,243155746,12696044,165 208862138,245028503,12875272,108 216744160,251507606,13330793,107 216818751,251993598,13371253,598
210244939,246155643,12920267,35 218129258,252881384,13402511,441 217809283,252239701,13357653,116 211350981,246736271,12977716,70 212475933,247719097,13022190,304 211394918,247020480,12983086,66 209520737,245384644,12873514,210 217367219,252289978,13384489,73
212418743,248025668,13067219,46 218333729,252909895,13397258,65 213408679,248626837,13108503,35 211623370,247174552,12992755,370 211674468,246998758,12975067,38 202722713,239427360,12420100,94 209709644,245947250,12955481,180 219067836,253593601,13466350,57
211875879,247174542,13009722,26 215230925,250081259,13208475,140 212917684,248538338,13100770,98 210846041,246618856,12946112,95 218070508,252471423,13381411,15 208547389,244641369,12798753,170 209766428,245624898,12896423,202 215935446,251016395,13290073,57
213284220,248799591,13139220,24 208185800,244250676,12783847,1 208843444,244863107,12843740,96 210521058,246129355,12935326,31 203718979,240447067,12524589,107 212275060,247714846,13034060,83 211063141,246815624,12960550,255 208486124,244427043,12812076,129
205661750,241933851,12644187,36 217888200,252392570,13363849,12 218057369,252804287,13425821,17 209919178,245711345,12904201,332 210170652,246331048,12961681,310 208495035,244617747,12823864,198 209162169,245432814,12863483,163 208794863,244452108,12795164,130
209643479,245667906,12861879,152 208120667,243652626,12753606,321 214118369,249315340,13158885,25 208982979,244567262,12796356,40 211905622,247209534,12992226,131 218638461,253530488,13449007,429 207297911,243765397,12743956,3 211680499,247011982,13013647,216
213688929,249219334,13148620,511 213133701,248712143,13108795,85 216947863,252262812,13412409,129 214128179,249136411,13146574,104 216001895,251446786,13275713,403 214134214,249204397,13121364,184 206751781,242690543,12680133,18 206416224,242531816,12689514,136
206747987,243093931,12728290,259 207041967,242757296,12687969,63 214207363,249260807,13154517,436 211205653,247162098,13001183,78 209546768,245371574,12854513,75 213669203,249274691,13170790,15 213537230,248902268,13161994,87 208143503,244207025,12789016,337
211782246,247464605,13001647,346 212032558,247895108,13027523,67 210143188,245874740,12914174,20 216174906,251020595,13273652,84 214059009,249640376,13178050,104 211426846,246994276,12977518,156 218569626,253497950,13455110,23 216631690,251521791,13317834,136
208453253,244155856,12797406,73 208982027,244914012,12852810,177 208822010,245228076,12851955,118 205937044,242455448,12676784,37 208848002,244754855,12815740,27 212223749,247574930,13041514,166 210481742,245768281,12925901,241 214355668,249501508,13155292,100
209574513,245529282,12875624,29 206528049,243092587,12687056,10 219726283,253651821,13468725,45 210836395,246658525,12981309,24 211921885,247220915,12991330,128 204438520,241188668,12552876,121 205014045,241457552,12593676,86 206517272,243041127,12719077,130
214279094,249603117,13164211,42 207530830,243681564,12774324,27 206268288,242046285,12615060,173 211537670,247112543,12986586,431 211171197,246910078,12993183,46 212963043,248199795,13088078,251 207704814,243364170,12719359,4 209178966,245562383,12882677,217
215732485,250616617,13233792,164 210814245,246439283,12944033,54 207621711,243866187,12760734,15 212464858,247513839,13014531,288 210114267,245522706,12880664,253 214262469,249651562,13189715,178 211064141,246418741,12942445,214 208583624,245020416,12843207,73
212247597,247818642,13016504,18 218451054,252971086,13441295,44 213703954,249244351,13149204,1026 216029822,251044989,13310289,327 209342450,245369845,12857439,191 210672582,246396624,12925068,144 213332039,248209057,13079835,12 211880391,247118724,12982496,102
209129358,245262350,12869730,88 218481629,253489421,13466921,26 204490121,240825623,12529562,149 216146662,251608262,13330367,48 207550902,243831631,12757439,87 210990010,246446839,12962040,35 205514546,242033635,12617972,153 209219747,245022574,12851213,8
207401262,243489388,12715491,63 214366252,249602893,13189680,163 208816116,244645355,12834661,69 211456549,246837769,13004076,400 211148533,247357906,13015134,15 210366288,245901522,12904825,119 207018648,243293336,12732197,272 214416184,249557077,13153159,260
204801487,240919772,12519544,335 216156383,251225430,13318799,130 214824251,250140723,13205465,419 214646289,249923867,13202359,93 216796355,251516153,13321027,136 205069438,241501113,12615140,83 210980008,246543865,12960203,120 214018229,249036252,13144971,54
212234847,247738108,13029803,93 215889359,250565301,13253490,64 207626664,244015674,12762344,87 215450359,250542633,13244833,185 209327453,244815640,12837396,160 210135067,245636280,12881065,145 206754741,243600714,12750575,15 208049020,243744816,12782268,112
213039381,248432908,13135215,95 212419751,247897541,13005344,237 211302326,246905466,12963416,150 212267665,248099519,13068279,50 214331318,249710779,13172814,135 210259092,245694924,12893382,105 213270256,248568757,13085469,51 211379429,247292273,13014761,166
206755962,243295837,12723134,163 213206664,248664764,13099563,127 210105874,246131282,12928352,362 214549146,249709489,13186328,70 208222833,244646374,12812268,76 213559375,248712126,13086251,17 211553142,247168186,13009380,128 217155949,251878081,13314933,30
217264753,252257904,13368643,96 209278872,245266829,12845237,48 214645301,249810984,13190724,186 215002330,250297413,13220606,136 211446267,246693548,12968245,126 213534677,248849339,13103841,72 204654333,241032635,12559439,161 214061405,249269139,13165558,20
210430866,245663407,12896512,335 209672959,245478689,12843324,24 209484135,245446820,12859400,77 206077917,242361455,12645290,15 211157050,246809359,12954123,98 204255901,240320116,12522395,15 209982634,245927719,12918313,102 215226876,250236698,13240625,138
211459661,247099751,13001621,791 209682784,245067600,12844824,33 211598624,247643395,13019767,361 213213330,248685622,13127768,19 211328244,247200429,12996530,107 206840760,242935710,12689162,270 203236249,239593790,12484065,23 212929131,248001470,13068365,152
211769442,247146217,12995421,29 209694934,245616818,12880234,205 213031947,248425193,13110562,277 214154217,249511166,13169381,115 210354906,246193385,12950689,15 216334136,251132297,13294784,212 212889982,248591816,13105071,244 207120540,243529060,12736150,54
215902886,251527626,13317631,96 209158689,245193376,12880323,248 207867533,243887338,12754995,88 210343477,245867681,12896206,52 210337403,245963170,12931054,30 212117470,247294303,13030920,53 210239137,245804551,12901908,203 205709987,241930188,12609552,115
207275960,243337751,12740452,87 211423503,246907580,12988711,50 210834234,246471541,12936986,71 207983668,243931656,12762189,49 207163375,243198944,12686059,41 213363463,248478968,13106863,145 207626588,244041342,12756821,3 211465746,247080382,13024424,670
205290945,241873306,12620711,167 212148853,248293670,13079596,37 208231892,244178383,12798592,69 205501923,241838585,12610274,42 210534448,246138508,12929414,50 209859314,245353131,12879528,103 210537494,246195048,12900806,117 206196130,242324790,12638364,32
211608210,247158034,12996611,130 206612278,242809608,12690970,54 210452788,246142961,12894771,10 210453068,246483919,12931686,140 215358111,250649283,13248677,34 216227242,251036902,13305832,259 217028867,251847193,13342185,198 212980438,248433211,13098843,20
214094583,249349606,13170960,48 216597337,251785195,13320149,38 204075510,240717613,12517586,15 205626262,242214258,12612935,576 211213325,246965197,12957011,301 210991289,246911229,12981932,90 215496545,250622907,13264990,577 211368708,247111023,13002702,141
203474650,240547455,12548615,32 206430279,242451918,12666777,17 207634659,243547467,12759167,79 213243028,248772003,13117155,238 217911291,252627753,13405241,220 210162742,245926070,12939823,83 215397630,250550135,13256720,18 211859924,247389618,13009167,126
211159366,247024551,13006420,67 215702706,250914567,13268004,218 209828209,245702455,12890878,200 214031734,249164345,13132885,15 221470724,255663572,13635418,92 209779788,245998647,12911999,12 211105569,247002819,12955709,34 208184959,244145009,12782707,119
210902494,246621362,12927526,82 205467649,241810356,12602906,160 210003193,245957256,12927069,8 212307553,247633727,13058136,716 213610439,248708735,13083554,235 210843167,246736993,12993721,449 204707940,241446438,12614727,13 216867067,252127690,13345151,64
210322631,245667991,12896841,43 213389919,249075329,13120368,294 210208356,246292335,12936616,339 209746414,245378532,12855162,149 221142085,255490030,13617305,23 215752058,250347345,13227785,73 204469701,241041558,12561417,24 214787839,249938068,13236892,124
216536507,251537811,13309414,30 206874323,242648047,12673351,92 214073984,249581400,13179507,86 206379846,242553463,12656032,48 215214365,250512340,13246877,72 209674660,246044271,12896397,420 205294404,241897209,12636140,61 206427903,242796017,12680475,62
211692289,247308028,13027569,455 209756521,245488823,12868220,136 206797713,242900018,12709939,128 216517025,250799845,13250610,170 213756683,249184779,13139898,324 213114011,248345738,13067223,68 210432671,246138110,12915131,79 213187943,248482825,13083366,99
209191617,245094828,12885775,407 213631379,248771553,13127317,135 212947335,248559087,13095720,53 209756665,246100609,12893935,354 209875768,245609018,12897297,260 206558690,242671468,12661462,60 208926272,244980734,12840467,34 207059511,243565767,12734138,126
218741934,253735860,13481504,54 214598670,249618219,13169602,100 213654408,249084388,13137246,363 212092884,247859820,13023381,419 203979426,240461572,12535058,70 216827081,251945324,13374686,73 210433902,246145948,12966806,109 209578522,245344796,12900554,6
211840571,247544803,13040983,164 206480582,242499418,12645323,115 218349612,253253452,13446068,151 207665853,243896240,12772166,78 214281664,249407667,13150790,87 210664622,246624766,12966134,220 210789527,246495403,12971611,78 215135575,249747420,13173134,82
212048574,247529213,13029843,22 211754032,246970923,12986941,142 210264272,245676993,12894080,38 215003305,250538873,13244084,75 207625943,243889998,12749041,54 215016151,250335462,13241752,142 207020481,242955705,12720267,29 208362156,244225720,12814810,7
208175207,243822757,12765339,562 214710149,250181074,13212256,52 207190022,243895289,12746885,68 205840170,242001736,12639937,21 211724120,247136845,13015504,245 201132726,238244527,12358249,54 209534201,244972490,12840351,370 204682216,241272527,12543194,55
219480154,253791163,13473357,206 208860084,245165392,12842081,15 203976890,240200526,12499909,107 215185205,250441790,13224605,36 215711224,250877018,13261422,110 218500576,252890168,13433919,64 214278304,248725182,13113737,254 212694889,248235536,13097258,159
205754196,242203703,12614162,32 209585134,245575979,12874320,72 213599111,248260013,13068664,61 210038552,245716228,12902263,43 203471318,240381226,12511183,170 216661809,251371495,13311535,337 208792032,244749787,12825856,4 213111482,248252765,13105426,5
208912958,244855756,12822997,58 216162453,250988487,13275943,16 212757863,248152160,13066459,134 210632109,245979635,12931304,94 218021747,252533408,13397567,2 212278255,247427419,13018892,261 212437451,247808025,13061089,336 211894323,247799840,13053234,94
210350445,245959926,12903548,22 215420544,250494710,13218246,306 213360264,248566447,13142149,53 215459318,250239365,13195304,30 205824614,241924745,12627936,39 212610109,247998324,13062174,289 207927236,243950203,12773193,251 215085407,250431796,13237680,93
202572928,239548719,12456203,22 213479619,248669009,13127983,5 215794639,250567753,13249447,52 211555059,247166339,12992075,58 207706630,243377651,12727813,75 213149366,248884019,13133763,49 217261399,252396155,13416919,17 208888321,244573542,12822164,173
210172097,246043292,12922122,95 212062419,247778670,13014991,249 214988591,250162257,13231913,133 202541860,239224130,12455970,42 215026493,250005288,13195602,191 218156441,253024587,13432368,336 210079476,246041978,12934157,443 212463437,247973559,13047432,71
200150480,237524620,12312695,60 205010022,241814112,12603287,241 213325224,248875837,13113702,60 211200177,246898436,12960323,126 213104590,248687996,13104001,68 208577931,244696535,12842016,181 214237691,249223203,13149206,114 212292566,247671805,13036528,47
211122266,246663572,12963907,214 205763445,242320674,12650721,189 207603579,243223455,12695057,22 204291330,240668600,12523078,74 213697517,248953185,13140640,241 215388316,250262920,13226069,138 207971864,244306890,12799581,29 209557473,245080657,12838148,94
215010658,250020586,13195005,15 209263484,244958240,12850118,86 214020525,249154358,13134460,67 212666074,248397937,13070594,77 208372561,244324556,12798343,355 209058117,245055299,12833271,29 214227606,249459077,13137523,108 212542148,247950871,13034635,221
209509678,245222844,12837198,89 216308456,251404515,13283139,26 219627817,253877516,13489708,235 205763426,242075822,12625257,10 213965881,248874580,13131487,377 206532318,242625988,12670368,312 208137634,244301217,12806291,73 211994036,247453745,13002973,401
212471026,248328595,13068431,199 207264136,243216270,12715685,156 212831265,248374442,13070093,72 207873838,243890613,12736009,101 210180184,246339644,12960648,58 207963716,244173592,12791490,239 208412073,244676731,12843042,45 208547625,244308144,12773892,117
211351392,246744669,12957845,187 208599610,244481464,12795365,24 207024624,242581320,12677648,114 215094789,250314990,13226488,3 209935254,245445355,12877182,16 212173812,247768053,13039912,27 208324965,244771182,12836129,71 210847844,246572792,12953581,17
212507340,248211985,13075483,151 214523066,249819936,13202621,357 207242760,243816886,12767459,226 209654135,245805651,12901788,145 210060620,245791065,12929266,35 208327836,244562870,12815963,184 213160441,248377661,13075747,73 208484212,244419859,12811027,576
208021368,244067627,12763746,52 210304905,246105217,12923976,131 211745169,247151155,12976347,199 207140052,243339169,12725925,29 205030347,241425045,12593580,160 208381340,244496823,12811423,140 211150274,246594017,12951487,12 212741690,247919200,13044069,185
210907031,246556199,12970466,84 209964274,245575145,12913211,61 208665523,244492966,12797010,67 206155497,242639244,12674020,167 213790329,248980673,13128841,139 212964532,248327837,13099639,62 213660743,248653403,13114560,209 206753061,242724646,12680991,126
211332105,247163419,13033827,34 206318743,242946656,12689137,179 218282471,252917259,13411643,15 211657847,247147507,12992321,59 212635374,247863699,13073076,88 207644940,244082587,12772361,80 209692627,245441461,12882576,25 211271959,246610289,12944853,51
206919912,242888240,12702042,315 206874067,242909713,12679987,159 211115097,247070435,12972036,206 210098663,245806395,12913939,16 210873330,246660450,12966249,275 209563084,245153247,12851834,87 203258419,239957486,12470624,33 212166298,247495003,13004166,32
205613844,241529862,12571475,219 210567846,246531142,12993474,25 212754387,248349323,13098213,59 209659584,245463191,12860185,201 211447456,246845720,12972826,224 203374868,240147921,12438686,317 208982635,245489851,12896269,341 210678526,246251651,12960894,3
215202212,250487110,13242109,619 210729399,246175678,12936721,111 209803852,246114167,12915366,154 209758061,245636648,12909953,264 215817551,250665210,13254495,257 213508741,248662294,13113917,125 207200605,243429171,12737100,21 212634190,248169286,13087116,65
203185189,240156300,12494512,159 209599074,245733894,12884938,58 208658941,244737774,12812284,222 213900522,248776618,13135104,169 213849209,249534978,13156592,127 207988754,244148049,12787147,31 216888990,251750974,13323767,79 211534358,247326085,13030241,114
208524105,244940181,12835879,183 209804603,245170537,12844364,68 208462172,244108310,12776224,64 217219535,251770322,13331679,68 210299312,245999268,12917124,60 212402062,248200025,13089894,50 211604851,247305538,13026377,161 216412640,251612104,13312886,13
211985831,247608383,12996093,77 209023041,245144762,12849032,135 215930916,250851560,13284265,246 209847467,245709348,12890075,34 207542546,244014801,12793112,71 214257616,249674453,13178213,90 209463223,245177477,12881119,632 210442491,245948921,12902748,54
206858240,242936479,12697027,44 209206899,244622271,12806915,19 216805528,251617212,13308822,32 210891853,246480323,12959063,197 206731479,243308614,12723999,142 216884028,251615150,13316170,12 216452282,251247613,13298016,196 208180711,244320271,12787363,209
209513873,245037586,12859135,13 212905996,248564900,13107281,10 212164903,247552281,13063377,28 205406042,241939013,12611911,127 207859090,243735512,12754566,185 211149858,246901200,12981154,143 209340674,245649046,12893171,193 214578990,249619875,13193840,48
213523831,248674536,13110196,184 210779145,246052880,12910541,19 210385798,246022894,12916712,19 204608291,241149107,12547341,22 209772635,245653628,12875327,17 205731861,241726556,12611551,196 210568669,246325844,12927289,142 220232813,254453767,13558845,549
217358470,252168202,13382017,409 209335329,245405336,12864567,87 211830227,247194320,13006115,286 209039491,245048912,12847501,166 213875821,249476813,13176008,141 211053264,247111424,13005412,26 206776304,242726930,12689861,607 209982886,246102602,12918957,168
209192849,245141114,12852901,6 207179835,242699302,12675134,9 213404086,248401462,13100817,258 205197752,241445110,12555972,193 208995646,244440798,12822625,33 214172227,249494991,13160567,289 209352703,245118479,12847626,81 206951488,243252452,12711344,182
210748060,246111344,12941971,405 207555179,244048353,12745588,114 210467893,245985795,12925014,85 209796019,245509214,12872494,58 215951712,251010436,13310211,233 214779865,250512586,13229160,482 217705851,252538545,13416400,31 215206652,250392857,13230518,74
210075310,246325806,12927137,52 211359185,246999502,12985311,116 206114423,242242105,12634133,79 212458379,248203629,13088223,33 211957146,247271819,13021927,37 203718479,239937716,12478563,333 208096384,244095557,12779517,169 212377819,248039774,13074919,15
205736674,242086269,12633733,622 205998771,242089714,12630771,24 222125304,256375366,13629530,71 212948876,248068980,13084953,65 206795752,243127181,12722031,204 207221683,243471273,12724662,48 212953975,248217654,13081604,43 206890494,243295154,12725620,52
212073298,248008713,13061102,138 211401761,246740255,12959037,5 213176958,248657135,13144605,57 213349251,248614259,13099212,31 216185415,250919322,13267639,190 213606226,248592559,13112898,18 220070536,254351035,13502197,82 212657744,248170960,13119215,49
214747988,249610349,13140671,68 212060050,247666432,13040476,18 209760343,245557911,12885103,32 209567584,245081366,12841788,145 213111093,248695003,13116143,104 212605686,247595225,13037850,12 207654794,243729095,12752284,119 206399651,242938266,12700957,167
205895553,242442750,12661075,171 214950732,250048151,13213881,113 208105810,244452566,12781090,9 210864408,246452130,12947378,55 207358664,243402221,12732095,113 213194627,248378962,13097200,852 210629834,246733598,13003560,118 207043635,243517222,12745230,379
210391817,246356231,12959374,423 210779484,246262469,12960298,1 209409771,245501356,12882984,58 215913190,251167722,13279816,220 212809186,248364883,13054822,45 210722788,246544170,12947907,256 217800163,252473463,13395423,285 211214006,246387247,12917794,18
213578375,248724046,13116241,185 210736404,246755753,12969811,31 216012696,250964949,13274398,26 209905975,245868707,12892097,97 210287757,246225311,12919352,23 210692189,246376149,12961992,46 214157316,249340523,13149548,8 209751416,245941797,12905055,85
205495211,241778270,12611784,73 207555562,243715666,12733645,15 213420970,248608637,13094176,488 209815127,246358431,12938497,103 213483507,248559262,13096957,107 209062540,245220850,12840699,383 212768329,248172703,13117586,214 216735946,251313889,13306878,110
207739669,243446517,12743821,133 214479450,249827811,13197951,40 211781425,247356822,13018158,91 207213407,243274928,12706495,106 211080316,246643752,12982677,12 216223786,250943873,13288125,66 213757460,248771879,13117516,366 208692778,244505751,12812931,101
215729518,250949199,13278561,188 211704385,247142604,13019837,12 211129444,246695825,12969087,229 211657568,247214245,13019349,71 212459239,248111688,13101907,93 213549168,248947514,13125100,217 206435438,242444212,12663363,286 208466347,244623035,12805789,5
213775503,249066602,13132557,65 209415970,245390621,12864445,62 206763336,242993897,12681709,63 208959235,245093198,12845672,508 215193508,250343949,13231895,143 208267947,244286829,12791619,294 207676389,243829685,12769775,174 214017546,249319437,13165953,76
216390927,251182928,13310245,76 211116853,246617393,12959381,74 215681394,250296849,13230593,139 213834592,249516861,13165738,297 218545232,253199056,13453179,30 209263597,245441000,12860431,146 209041697,245101967,12865763,46 210516526,246178850,12923956,60
209128273,245102121,12847375,14 219013371,253083117,13416918,121 207084810,243210635,12720825,111 215609585,250826037,13243782,997 198378367,235723219,12153477,417 208406323,244325236,12776738,122 211622225,247135814,13024878,174 216498475,251775245,13363250,238
202766363,239722509,12465924,207 210635321,246500578,12984257,155 218301655,252955889,13438632,129 211749011,247805155,13051457,29 204382223,241174899,12537921,78 210344313,246304588,12940884,57 211569714,247276075,13012441,13 215092303,250221197,13238148,162
209380707,245372381,12874385,38 208059792,244256131,12785316,17 215819642,250640999,13249778,228 208111893,244231030,12782869,110 219447189,254240971,13511502,153 212323410,247817123,13034436,178 205828214,241998448,12642224,75 207439956,243418451,12734481,37
214454171,249538235,13166430,352 210830570,246446717,12931089,103 208795944,244330289,12797900,13 213539329,248507450,13090587,268 213460828,248623016,13098664,66 216781535,251671816,13312433,75 207703281,243735518,12720236,49 212581424,247941948,13055007,156
216949757,251719433,13332495,162 206422566,243051273,12698084,30 212442787,248084707,13086530,193 217598650,252241536,13343373,63 206986535,243109737,12720702,85 207152328,243322984,12719088,85 214851887,249921776,13198432,63 211196996,247047907,13012569,28
212096014,247476225,13000043,68 211452595,247348715,13002268,60 208491667,244341764,12785670,20 207101054,243647273,12729023,103 215450526,250970559,13264023,27 217196371,252224507,13360534,29 215301471,250180744,13230614,284 208559058,244717190,12823344,13
208775605,244803433,12836624,36 208201975,244230496,12798710,36 213439262,248656299,13097298,41 212822470,248189390,13091347,53 206585110,242920532,12677165,52 211058862,246648798,12957879,170 214774264,249868311,13197928,102 211184814,246857673,12972958,61
210432836,246405597,12932968,63 206232416,242152020,12623795,19 211470117,246977630,12989331,611 208916837,245015589,12834187,52 214426890,249719555,13205068,148 211499861,247059628,13002782,223 211083974,247118867,12993186,28 211503744,247209533,12994266,199
212202392,247997446,13047418,266 210019650,245661437,12873594,158 207428589,243767462,12762285,64 210835675,246598672,12952686,7 207732576,244110226,12800031,125 207742445,243843279,12735057,29 209329758,244626963,12812844,78 216395198,251347819,13310900,315
213510126,248971624,13169029,411 211573619,247589856,13021005,154 211194909,246597523,12945067,335 204275110,241088725,12551875,14 208913421,245228827,12864192,78 209297215,245230208,12853314,88 213940110,248827269,13117806,133 211205034,247114512,12993265,217
209555212,245172506,12884679,71 208140503,244088128,12784342,49 218016472,252932734,13443282,120 214145852,249664125,13208304,136 209316234,245356136,12879958,81 212727738,248129766,13045718,28 211276099,247278920,13000678,119 212699687,247821002,13056893,134
205786268,242553105,12650333,80 218447454,252815262,13406995,161 204744289,241307328,12578609,204 212571143,247897722,13023649,272 210567777,246051039,12907476,133 202786927,240375386,12486961,9 208226595,244053258,12748438,3 215506125,250124079,13199108,165
212309125,247481832,13022930,354 210116498,245562596,12911783,165 206801615,243290345,12710930,116 205545354,242148581,12645983,6 211880440,247656899,13029449,46 207818124,243998236,12748250,40 222963466,256401082,13689013,97 212499639,248072046,13067693,108
215071866,249849134,13198744,137 215669045,251273459,13342116,57 212529031,248081609,13081216,88 210255703,245768874,12898319,110 215145186,249992518,13217874,40 212634183,248258277,13067522,165 209482128,245795056,12928983,132 208140352,244256112,12813323,47
207696449,243887062,12757236,8 209673509,245431946,12892940,20 212705467,248424191,13100791,343 211352562,246912157,12966665,57 209287873,245053655,12833049,149 215379220,250340443,13239714,270 210187254,246210545,12935083,27 212045015,247588041,13023944,16
200801463,237512132,12315853,50 207436852,243765804,12781025,166 212598952,247782572,13028596,22 213740609,249193959,13151245,244 207448659,243619221,12752009,11 215154010,250558236,13215458,147 218173414,252777784,13434827,265 207833874,244079531,12778246,139
209907814,245569568,12886729,149 206851547,242899063,12718860,24 207290827,243490645,12749018,149 208814511,244875880,12857464,57 213678420,248964343,13143320,67 213763983,248968501,13140232,16 209187998,244643256,12828496,26 212763263,247994300,13066082,113
205357194,241414571,12614611,22 210262630,246403907,12924616,52 205284462,241588860,12613997,121 218291814,253147493,13444933,9 210720104,246811861,12971686,190 210376656,246585353,12961822,154 204393312,241152625,12551739,125 212829708,248311414,13096672,47
216208836,251295283,13299033,13 213647851,249092013,13136985,22 210526477,246180979,12921568,571 211079527,246890743,12965958,243 207329415,243519442,12737767,24 217464476,251968838,13378375,65 212001416,247639131,13035260,58 214009749,249661119,13181304,74
212678189,248314933,13091458,132 213234601,248113670,13069548,30 207378328,243475122,12700474,76 206516028,242479374,12668076,23 203063091,239688272,12479094,627 208926130,244857528,12861168,747 216971218,251964353,13347984,269 202702136,239780093,12465134,95
212817108,248304043,13099360,50 211499256,247088239,12991071,236 214179969,249263579,13179834,76 209011029,245292634,12845324,70 215816940,251217806,13260465,90 210396039,245945185,12923452,95 217168654,251843215,13341381,158 206574424,243385224,12739243,47
207716930,243973374,12790428,162 216064667,250818498,13265915,279 210899778,246742348,12995840,141 204695868,241225996,12582338,82 209811330,245610350,12902783,114 212785470,247986778,13065929,99 209903421,245745251,12866407,190 212956713,248013608,13055486,108
215971103,250872862,13264915,84 213354413,248354850,13095272,53 214169172,249146591,13148406,364 204651377,241084336,12566743,49 206064816,242467185,12670954,75 218125881,252719156,13423581,221 216503196,251285384,13303425,138 205672296,241885761,12616495,160
211102476,246347934,12940637,6 217023144,252543331,13382180,37 206637901,243111418,12699282,3 207948525,244017080,12791428,41 213468588,248347633,13065458,27 201410058,238591738,12401242,208 214926813,250051450,13209824,112 206436432,242712842,12685214,61
214759046,249857301,13207603,74 218493600,253291604,13472366,90 210763174,246850974,12971925,23 209841008,245496248,12873301,157 203861916,240608417,12538416,37 208555618,244515821,12803490,199 214254814,248963499,13141153,32 211571460,246991475,12983004,73
207248827,243523663,12718140,120 207993672,244197989,12803239,454 207076504,243171492,12698832,58 206142182,242498912,12660599,32 204028880,240532927,12538396,160 209758592,245687646,12898751,20 212555145,248366640,13077434,8 216108107,250998253,13264733,792
211264101,246884652,12938331,73 210350229,245897626,12937873,100 213974713,249305482,13134637,234 220678596,255345263,13577927,29 206575618,242933457,12709235,95 209876498,245327504,12881295,64 210244348,245583723,12848563,5 210264078,246092917,12927450,308
205092178,241795596,12624529,54 214177493,249584347,13181179,132 214166949,249374615,13138391,49 208973624,245136355,12873049,11 213760990,248885888,13136681,27 208535965,244826320,12843443,27 219771283,253589224,13492534,139 213172444,248657934,13112494,30
218797133,253755755,13493790,243 214331547,249051159,13165482,87 204794787,241512717,12604308,37 213935597,249107315,13141632,171 209946648,245486453,12899984,106 215179629,250065097,13210076,44 212343671,247802621,13008882,126 209853899,245536703,12898992,120
208049727,244180559,12798386,48 216785642,251834825,13356316,35 205745786,242152752,12627940,170 205945956,242327792,12666283,179 205376741,241918794,12610428,348 204110151,241237640,12579316,259 214506108,249672838,13163391,147 211428544,246953935,12994168,124
208202946,244075412,12765574,69 207414520,243842725,12797991,117 206143072,242559010,12650241,133 211676669,246727746,12967360,216 208675985,244875352,12812058,74 210508506,245799733,12894674,484 211506631,246544621,12947351,645 208919314,245155084,12860830,33
212747678,248309753,13093492,105 209453725,244897579,12838565,27 212066565,247886698,13064512,17 217512429,252559357,13374790,174 214185070,249150197,13167565,57 206944203,243324912,12697009,16 207156800,243747956,12774731,67 212905772,248221848,13071143,120
210211878,245902457,12894860,162 209016284,244988798,12832037,185 217173644,252367483,13383609,117 212126081,247453390,13017784,117 211649468,247119931,12995799,413 214479849,249617284,13182471,169 214948405,249630586,13215405,371 211890181,247741906,13040060,208
212237280,247871952,13065739,17 206020116,242189995,12631070,119 209755865,246119208,12917264,78 219811294,254564190,13544813,25 208447832,244911459,12824970,98 216897780,251230659,13271620,101 210678307,246273621,12933261,71 207198350,243583052,12732937,178
207739332,244299728,12763772,287 212433002,247953642,13072379,289 209343508,245177200,12851461,57 208029708,244174524,12768361,22 216206809,251074823,13247666,16 212286799,247738300,13043916,129 209845027,245835302,12883636,136 210794419,246373415,12977771,79
208787373,245026095,12823059,127 206352166,242739036,12667769,33 211242062,247139257,13023634,62 212918798,248594420,13101315,19 207489871,243711720,12738697,35 208007667,244268105,12789495,19 216055435,251518814,13326107,115 214300282,249388092,13149404,91
206857261,243188534,12709432,96 210922787,246417210,12975806,9 211449227,247230613,13014066,25 210592793,246123052,12930327,268 213074380,248673202,13112901,54 213952368,249026397,13130078,261 213472419,248954306,13154607,89 206084187,242107831,12625661,157
211147709,246522205,12946967,43 217526833,252072665,13375546,90 211104335,246730388,12983041,79 210324419,245884210,12904246,138 211150565,246577258,12955394,327 213791828,249142389,13144222,954 208530214,244771027,12817783,30 205048615,241281304,12599981,19
212427963,247475974,13019740,154 206772154,242986096,12684978,202 210975974,246787813,12987038,139 207832276,244199416,12769410,171 206901532,243407392,12696754,61 204628892,241315020,12582415,117 205455766,242220983,12650439,193 211853846,247254143,13004555,175
209620424,245590910,12879984,53 216685870,251821843,13324059,38 207768396,243846933,12786963,68 208739919,245203314,12853673,205 211109618,246811937,12965194,30 212197334,247932603,13067898,365 208998078,244647271,12804490,179 212277225,247884155,13074277,105
206746564,242704411,12662107,19 207708733,244276485,12803095,416 209505948,245395655,12873657,119 206853394,243042043,12682545,18 211834884,247493608,13016721,49 214997349,250099387,13223161,733 210950896,247110954,13000478,299 215726028,250556401,13271162,305
213875403,249042956,13132604,28 217880964,252333054,13396889,65 211943020,247387539,13021780,9 206531043,242586677,12673120,13 209836634,245664169,12914397,101 206726191,242562957,12668128,240 210266613,246057707,12925449,176 210580530,246378234,12942046,79
209706278,245462194,12857191,116 214706965,249742073,13172801,19 208672126,244573446,12818789,11 212542719,248450975,13066069,83 213083593,248220744,13079131,175 208992236,244915443,12827367,288 209114034,245330137,12859008,33 213666380,248683518,13126579,10
215764173,250988624,13268522,111 204298751,240800856,12554466,45 212519672,247745770,13037337,27 209841828,245286592,12882320,178 208017283,244184097,12807065,88 204268980,240459709,12503393,197 221518817,255776586,13639729,409 210603248,245996615,12897099,95
210318912,245917392,12909385,30 211104313,247248128,13014355,92 207372802,243750638,12735781,173 213606950,248689694,13119361,88 210135499,245931911,12913144,16 204876909,241763594,12597986,147 210809719,246738593,12952402,38 210224698,245618920,12877733,34
214020829,249627940,13211988,81 212068180,247562306,13032178,41 209831562,245666858,12894910,319 207541037,243666235,12751045,303 204682979,241267890,12563790,87 208837533,244910073,12852326,76 211035869,246625969,12944305,180 205960792,241440984,12598491,34
209034555,244982713,12842199,54 217644926,252487372,13391815,9 206679674,243328952,12701992,41 208516197,244480074,12793260,121 206799733,243011522,12700590,235 211678818,247396281,13000022,6 209150199,245307532,12883284,93 206405032,242867201,12675385,212
216563507,251593246,13355788,112 214720834,249415922,13174126,230 214969452,249811310,13184901,32 218570374,253643059,13499287,19 211416904,247298788,13008152,558 210694208,246311907,12940303,126 210381626,245905237,12923693,29 211245778,246906441,13013784,83
208475390,244231548,12790313,331 207215205,243473936,12754756,50 210921525,246552542,12951118,210 215799744,250497117,13262124,59 201810962,238826980,12402063,241 218138029,252643119,13412061,73 215038157,250113570,13239476,186 214364762,249234984,13156243,399
210624177,246607693,12974885,129 208891526,244771851,12840642,38 208266980,244411858,12818254,661 214594014,249767823,13179423,216 213797308,249191555,13119958,192 210903447,246364626,12926978,192 208807417,245396325,12822785,35 214399672,249244473,13153177,296
202588648,239408694,12440964,43 212501441,247824926,13044219,93 209162707,244873444,12819301,35 206338555,242531381,12684268,152 211434775,246522933,12948802,117 210483487,246520610,12980661,214 213024387,247903140,13050138,323 207748276,243741119,12761616,255
216512615,251199239,13302641,75 209265274,245214938,12867374,92 206396004,243104230,12681839,131 212905050,247793548,13047205,35 211067657,246557678,12950712,51 206372220,242808862,12689866,68 214821086,249716301,13175445,200 212637230,247728691,13027678,12
215926713,250878014,13258840,105 210439277,246151853,12952384,79 202149046,239486995,12459779,186 204959508,241085201,12543046,334 205983453,242305185,12629879,37 209837194,245461628,12894383,6 216022094,250712392,13248359,4 207560858,244064390,12780961,145
207506263,243720921,12766700,244 211988124,247979505,13068212,13 215982423,251183095,13306663,52 216293839,251606944,13333385,121 207467425,243922272,12788377,106 209414002,245213373,12860164,232 216239334,251081107,13297560,104 209696052,245454415,12891043,35
210392967,246232630,12914782,124 211417843,247508671,13032777,14 211970902,247395686,13054837,48 215236897,250368748,13261044,454 217205837,251975232,13360790,93 212621845,247902429,13050373,323 212875757,248142404,13074647,124 210367970,245828775,12916677,11
217628599,252580424,13380761,46 209104705,245499551,12912068,153 213179746,248965092,13109923,10 215227226,250306312,13236878,42 207881416,244129700,12782453,108 213188628,248763668,13115957,35 206081346,242145335,12652489,55 202380317,239476550,12459506,115
210671542,246633628,12969689,124 204934217,241598168,12598124,77 207148006,243152230,12681199,312 212132345,247511113,13025519,347 209401113,245263952,12872662,343 213985214,249131881,13157503,297 206885903,242932972,12695190,48 208458533,244778725,12838010,289
209903723,245619345,12898514,206 213594764,248656309,13109490,153 210286833,246446235,12937981,13 215284533,250203274,13226569,3 212507643,248127609,13057292,58 208182543,244357545,12813135,180 213268367,248552131,13094575,36 209788432,245700542,12889367,10
216084233,251161761,13302981,454 206682105,242655341,12659827,217 214971916,250032578,13204627,21 206882358,242710301,12655889,170 211327084,247012327,12976623,70 218238030,253143920,13427863,108 210903052,246459750,12946444,153 218515298,252835585,13420792,259
215001082,250073619,13222135,43 210130619,245947959,12903581,183 214906215,250512119,13225873,11 213453555,248810471,13108228,35 215890242,250951327,13289201,8 209470770,245241416,12847828,210 212244664,247834553,13050179,115 212780051,248354383,13113807,283
210361434,245895934,12909432,32 211169906,247197410,12997765,93 209111485,244961413,12833404,146 213935449,248768236,13112059,100 212133793,247152865,13020180,91 218530452,253139303,13453551,91 204166269,240548443,12508548,195 214244943,249634236,13182342,43
212682258,248174512,13089172,81 203526737,240016949,12485522,159 216827763,251927845,13367207,150 211336350,246628183,12968531,92 207805985,243787556,12779053,252 214238031,249372643,13164917,10 210842923,246310996,12942510,63 210821170,246610066,12942187,164
211865030,247586185,13077010,29 211178393,246614541,12922537,22 211623220,247179856,12993217,137 207210761,243264129,12726895,18 207776649,243714127,12753447,21 213108956,248786562,13147529,186 215574615,250550263,13263896,49 209511088,245228672,12859426,57
215740268,250952635,13302295,92 209328633,245432668,12890751,320 210987433,247109211,12994076,32 206304698,242301883,12670573,32 208821339,244490000,12832366,7 211786864,247355476,13019720,178 206894497,242963910,12690627,87 211842901,247385273,13036986,127
216240288,251352952,13333776,344 212532142,247638457,13028576,34 203748738,239730085,12485197,16 213342676,248345039,13080772,12 212851592,248135719,13056356,10 207894889,243802092,12735105,65 212182761,247665387,13061844,9 208316122,244561095,12823825,13
210003234,245714941,12910149,141 207021869,243241594,12711707,101 217929290,252409233,13373780,93 212176550,247270955,13030565,10 216200580,251031169,13288814,153 213484972,248812875,13146199,24 209038620,245337986,12908614,151 210812401,246670569,12959865,227
209117318,244874306,12823745,117 218967477,253432270,13467296,25 211037430,246561979,12947670,207 215443264,250515358,13246532,36 208792128,244301430,12788800,12 210063593,246260609,12917022,71 207966992,243833467,12753808,167 212722075,248750861,13105641,177
207634923,244180151,12778993,87 208899309,245079492,12852052,272 210278451,245810095,12909512,347 208840349,245112409,12886701,99 208025415,244301422,12789995,76 200140684,237547743,12300821,367 216079402,250952581,13256372,63 206584940,242355206,12652735,16
211840613,247265698,13025696,17 208741195,245049547,12846729,86 205368281,241303279,12567193,311 214325159,249682046,13191335,131 210988649,246345802,12949479,629 216530569,251494070,13330335,300 208867817,245027739,12852178,99 215085493,250405944,13251655,22
214130158,249507840,13184495,386 208393707,244442685,12809251,237 211804101,247412177,13022539,127 214163791,249491266,13162447,50 210773245,246798200,12976142,49 213480270,248539618,13111404,185 207586966,243889521,12790192,212 210733506,246244704,12927837,78
209923166,245980269,12907476,167 210993652,246858847,12991996,93 212287638,247780809,13056821,71 211491389,247028122,12969679,681 211072047,246371441,12946337,42 205472922,241981021,12611564,153 208227856,244550448,12827340,77 211484649,246701172,12972350,42
208325487,244123698,12793338,465 211823898,247168055,13017399,26 212942265,248551043,13097876,30 208819053,244915009,12851308,237 208051384,244137734,12795562,43 211972746,247607914,13037788,19 204925591,241459591,12579145,10 215561590,250515508,13240292,31
209006561,244652685,12815192,171 201126536,238281909,12352526,88 213345963,248866153,13109627,224 216833372,251824428,13339531,136 204106742,240548753,12541130,636 210701607,246149723,12947398,83 208058642,244423082,12829180,167 207130626,243094470,12725084,61
210462241,246389343,12934093,166 211269001,246918370,12983764,176 210764829,246233726,12924214,77 210141984,246407151,12948570,55 211471591,246615596,12957352,490 211346968,247264820,13011683,75 208427165,244506892,12812081,25 206259424,242609406,12637892,21
208457271,244422840,12805446,27 211796882,247439432,13047515,346 208720121,244532449,12817008,262 209406898,245046407,12860646,9 211742070,247508779,13023410,104 214159721,249470626,13159822,16 211147112,246832202,12967134,54 217342502,251750673,13329765,73
218168534,252873154,13417152,89 213168687,248587601,13100928,95 219155038,253929302,13471079,139 210687283,246747683,12969343,299 213823333,248725523,13105206,33 217017921,252238566,13368722,161 212171062,247723583,13038673,90 211661456,247069994,12982406,242
214123281,249194379,13153330,57 218862800,253337172,13461139,23 217299725,251410731,13282075,7 216830794,251311072,13308551,412 212925898,248070987,13054718,155 211296700,247056761,12995516,192 202507894,239406454,12431273,59 210731898,246639928,12952604,106
209244687,245224252,12853055,152 211928028,246950247,13004657,26 214745334,249767429,13199051,153 207901738,243984610,12764261,143 214436067,249575740,13171872,77 216476448,251594330,13313368,199 208383313,244376636,12808249,197 207750852,243442143,12742920,38
212693822,247767486,13060980,43 211668220,247115561,12988634,17 213259121,248750552,13120927,20 211694223,247279753,13021124,79 214240421,249222811,13167267,31 215864984,250523067,13220093,180 211293282,246627865,12964788,82 213666926,248991433,13140327,73
215526391,250629097,13264538,144 213189619,248236540,13073982,49 209688456,245466981,12868480,96 207682844,243787672,12765759,141 210645347,246046449,12918651,223 211797831,247610520,13035555,195 213329834,248744262,13110024,110 207449897,244095589,12754113,650
207546241,244138585,12761325,31 211397764,246861467,12998267,198 213429949,248718082,13097865,397 213221068,248369593,13078285,66 211991453,247421822,13022901,37 211440545,247159411,13021588,102 211213358,247034555,12996161,55 210311774,246096902,12912038,14
211878959,247500836,13014693,236 210973820,247142403,13008877,105 216341528,251558862,13294404,88 208500242,244304747,12781860,50 208909604,244394611,12811003,12 207612471,243852046,12748651,303 208693987,244515072,12813748,254 206828235,243125679,12721800,60
211109094,246512740,12984669,84 212463471,247581742,13019804,209 210470203,246274631,12924100,118 214146642,249794949,13193972,49 211316105,247118464,12980505,229 203639302,240267575,12485395,119 214237820,249368117,13172580,84 208506115,244884150,12840977,72
211082463,246621066,12941841,208 217843590,252343334,13401352,44 211070739,246491667,12933188,33 209804678,246041509,12935781,248 208728807,244917444,12851714,61 215918869,251060140,13296325,12 219734841,253957807,13485305,211 211482153,247347748,12997649,26
211646460,247052675,13041743,135 215120318,250122023,13227291,159 216127970,251079564,13278738,119 215150126,250636113,13266623,119 209953558,245421249,12847299,2 211041337,246631625,12986730,56 213887907,249220272,13162298,55 210838635,246525224,12917398,29
207313946,243440260,12723270,161 215475326,250474556,13238314,52 213412977,248170710,13059332,318 215773992,250920471,13280560,6 208987732,244718302,12832669,24 210652914,246158250,12914743,251 218028422,253035701,13440103,67 210125389,246136674,12955435,373
209540252,245453201,12856192,140 207702671,243793617,12729712,40 210544283,246311914,12934152,184 210644326,246696572,12929485,93 204987162,241394929,12589742,96 212770607,248006299,13071364,98 209492452,245332574,12848620,149 219455907,253477156,13429260,48
211268977,246945675,12982583,196 211839742,247285303,13000012,95 213942990,248971972,13134010,99 205873974,242197676,12645626,58 202043129,239055183,12429306,298 211946270,247539359,13037395,62 207262771,243696004,12747787,123 205775972,242119876,12644843,368
210015961,245788837,12877063,43 209080037,244912535,12808454,57 207772332,243878980,12747535,240 215554951,250652059,13246376,596 214396316,250027296,13225386,13 211021002,246386380,12945046,40 209441886,245148969,12862295,122 214076476,249025677,13166949,21
209043228,245390401,12871073,362 209910190,245985428,12932228,404 212072701,247440023,13050865,93 203719272,240605869,12519145,62 213180733,248379338,13083697,122 208909226,245057957,12852209,87 210612469,246425625,12942974,53 221257492,255604379,13610939,40
207803450,244046105,12789814,167 210512921,246174270,12934522,12 206023800,242486713,12669322,80 210784883,246125809,12903710,120 210323195,246233964,12945920,21 210119500,245777367,12912675,178 209395852,245281502,12862921,106 207130970,243262595,12732877,111
215124604,250217743,13214186,70 212746086,248299566,13090367,42 210055296,245746149,12912356,55 215801913,251037301,13295233,447 210254359,245957398,12930105,24 214558135,249185782,13175761,88 211056995,246727700,12986587,565 207700385,243894131,12744307,172
208145382,244318129,12797317,7 214700096,250260980,13243482,40 212790974,248175509,13072562,321 208943914,244626379,12818912,16 207323429,243971108,12746199,59 211361244,247399281,13021980,341 213885118,248962139,13130544,134 203661822,240506860,12505859,33
217317592,252278324,13391025,73 201534383,238377564,12367148,40 212537167,247584778,13036299,8 206854525,243334671,12719623,19 211387416,246885023,12979890,42 210848490,246842575,12986275,80 206342827,242346505,12619829,148 217274169,251969006,13334994,10
204212301,240814218,12541697,52 206407971,243005542,12700417,349 215245059,250099221,13223932,43 210438850,246231693,12950394,38 213214907,248661577,13125868,448 206853100,243440575,12747485,35 208849724,244947435,12839028,58 214107682,248970068,13119702,350
217603179,252089756,13391336,128 212931632,248226246,13073764,202 215012821,250251677,13217591,58 207741967,243969648,12796650,227 213464336,248680296,13118652,74 207321817,243657671,12761857,53 217612233,251980547,13368465,389 209792464,245624223,12892972,9
212338608,247483805,13008360,127 209225775,245510488,12875917,49 212882443,248369108,13100774,140 216930767,251707105,13341711,236 206102164,242629893,12690714,4 208688189,244781175,12838658,62 208479961,244674685,12833194,280 207185831,243525692,12742615,45
213849068,249010764,13139054,69 213088818,248134520,13040119,15 212446635,247998580,13095486,415 211378183,247080901,12993749,105 208686893,244484027,12802896,76 212498721,247920182,13061664,6 208131095,243689037,12772713,526 214361826,249537399,13195497,33
213056562,248324810,13078897,29 213677080,248987046,13135751,67 211280444,247019440,13001247,146 208586249,244232835,12793386,50 214957749,250197251,13207476,290 212431127,247454561,13043226,192 216171314,251156729,13291238,40 210516526,246546727,12970097,850
205965871,242574704,12681792,35 215036507,250076161,13241473,149 212111839,247836363,13058950,251 213679567,249090259,13183447,404 209210537,245388964,12879044,60 219516460,253721414,13482761,118 215700111,250914261,13271904,104 212208348,247983470,13051361,78
214630400,250088130,13205389,61 206455771,242690089,12682298,76 209550384,245492624,12882497,398 202564003,238771641,12420423,156 211888135,247416189,13010291,19 208506637,244822829,12852891,61 209068817,245295738,12842236,11 208218227,243968010,12754106,13
208996245,244523240,12803986,83 214842541,249878102,13189338,594 216790615,251586733,13320571,375 214618366,249859628,13182170,35 209259390,245027756,12883190,1484 207390642,243191508,12735124,245 215063753,250071280,13219872,198 207448375,243361971,12738299,63
211258923,247048734,13000579,52 217248264,252145423,13366475,118 207828076,244110881,12765300,297 208698649,244812120,12865108,125 205993344,242207613,12641737,106 216281438,251014891,13281389,16 211639496,247285867,13010342,65 207239598,243334399,12713650,30
212066024,247488980,13007214,3 215359711,250282905,13197980,78 215826886,251012000,13269368,40 205125117,241601963,12595631,8 211174957,246877785,12987721,200 208470388,244423747,12785476,40 215218389,250618338,13271481,32 214387030,249235897,13129510,99
208142115,244672499,12814565,36 210655834,246652808,12972312,332 209543508,245316038,12857744,181 204422841,240822719,12534681,175 212989279,248574491,13097058,156 213602215,248941360,13139396,186 208895450,245034468,12863154,278 213394105,248763091,13137963,104
207207529,243300739,12717694,24 205797832,242234478,12674647,12 210348131,246412944,12940321,42 209841402,245311296,12895190,193 214460870,249793118,13205458,142 212270141,247494868,13039423,5 213943048,249123230,13119002,101 210569648,245810565,12928060,161
211310831,246675848,12974574,206 212288763,247348483,13024379,179 209700118,245456220,12880154,57 209862162,245720731,12893511,87 210098422,246132354,12951865,391 212152420,247506026,13036449,191 213245179,248568331,13112788,23 214052016,249427273,13128113,12
202283269,238895278,12383096,112 213848967,249169977,13136900,42 216012994,250763283,13273275,17 216770934,251788690,13324272,239 215755637,250771270,13241567,74 209883725,245727485,12902222,28 207642447,243799054,12765216,28 213906903,249780709,13207116,327
207836080,243551861,12723864,15 217988568,253166225,13464046,589 215585403,250772183,13240360,54 204783061,241535113,12580925,82 210163098,246166886,12913271,138 212388470,247739357,13058640,82 209575733,245205516,12867711,410 221200276,255870629,13620886,193
214785481,249900318,13197081,74 210861725,246531977,12950237,247 208384301,244293106,12790942,206 210846620,246323506,12922305,54 207177788,243401107,12737550,74 213485194,248614403,13106122,45 207817026,244065316,12806798,267 209574484,245683768,12894398,57
211348816,247197522,12971852,64 212263806,247579692,13014193,224 210050833,245929855,12927562,19 212091536,247433680,13025818,134 206008885,242071956,12628655,139 211125388,246572934,12933122,225 209670571,245669869,12890126,7 212700994,247830775,13061714,69
212195374,247472537,13026014,22 214872065,249576014,13189393,113 208564085,244390391,12794257,64 211280344,246659406,12970364,111 212416198,247562141,13022040,36 213879733,249155166,13180014,51 201887532,238493804,12369782,61 212216727,247875357,13056139,83
217018294,251732007,13314778,6 204677952,241331827,12609548,67 218761453,253615172,13470518,399 211835399,247401801,13039673,82 210476569,246387646,12981874,165 207877254,243921372,12748111,51 210424736,246621730,12964936,143 208782372,244541669,12790442,12
212550427,247779946,13073332,446 204127745,240804565,12560619,43 217901344,253140700,13436440,278 209310142,245562530,12849412,75 212949467,248089874,13058042,51 208489969,244811089,12841763,327 207654368,243714911,12759333,14 209100065,245378252,12892119,43
211925340,247574587,13010303,68 204570081,241311646,12582513,101 209591282,245770149,12904539,59 219747253,254092469,13505707,72 208579826,244763737,12796113,26 210667326,246392052,12952045,75 213181815,248701518,13112755,66 207298057,243492238,12707220,15
210374972,246066650,12926918,36 208739571,244577087,12822467,6 207515398,243652470,12750190,32 206501594,242666717,12675380,78 214040434,249326122,13155294,92 214646391,250047345,13227677,21 206753915,242868613,12690432,124 213924841,249509851,13147160,406
209177916,245421760,12864925,203 210107330,245959277,12922526,53 213324538,249072889,13139386,140 209725023,245338726,12882373,15 218000299,252989173,13427082,344 214257318,248996390,13132551,190 210124957,245676138,12860319,133 210585756,246421681,12945645,31
216316683,251619520,13313359,47 216242111,251301423,13290457,41 210591517,246191299,12932597,121 213961587,249394395,13181989,86 213028774,248763099,13112976,163 216329788,251344875,13301410,30 212124683,248088928,13075419,10 203687567,240274534,12488244,81
210088850,246166808,12922745,61 217483616,252307098,13381582,3 214655831,249803197,13187223,174 208152758,243784591,12736985,20 217383497,252024985,13338227,126 208981089,244557286,12810454,55 212547235,248122219,13058524,55 211570266,247007421,13014932,94
218900760,253620760,13496235,200 214736829,249701155,13177374,38 208296142,244301496,12799234,147 208692166,244856963,12833299,44 212717230,247750995,13025044,85 212590807,248097881,13087300,322 214387489,249613382,13199385,27 209222994,245394178,12866708,115
208911464,244985214,12847831,397 214645923,250127562,13226734,26 207159796,243299608,12695458,105 214799753,250386850,13233683,13 210077440,245599936,12866682,44 206747045,242995794,12719270,36 207315132,243561529,12727505,164 213137615,248849639,13127422,105
218057825,252720102,13420326,55 213046663,248850245,13080574,345 212146044,247552287,13033967,153 205891505,242323073,12640349,47 213346109,248621434,13099733,33 209145350,244876371,12851272,1 214936450,250142971,13250616,69 208715001,244490793,12789178,226
210010607,245803729,12928400,52 211113556,246980229,13001720,318 211935439,247364910,13004818,19 210147824,246386834,12943685,379 208182297,244588148,12836634,178 215650506,250534357,13252505,34 207217964,243330023,12705805,55 214941417,249720742,13184011,90
208155965,243913758,12784142,316 213747485,249065513,13146995,643 215725945,250618545,13280212,220 214485844,249738544,13173075,310 214903329,249984421,13207371,122 214113432,249854067,13194941,187 211964807,247552615,13033233,88 209097574,244729649,12852616,70
217498426,252358376,13360940,39 210423766,246520031,12945729,23 209343684,245666332,12879658,124 213913520,249176288,13149263,66 203713254,240246909,12493473,60 211591276,247115545,12978788,84 210756535,246572150,12951813,76 207229072,243785244,12760740,80
213275691,248606371,13099599,154 209720920,245659697,12892506,248 209344477,244755671,12817645,97 203108397,240105133,12499863,31 212299589,248114705,13075449,127 205437684,241786629,12615016,238 205731183,242366945,12638937,34 207730325,243365973,12742739,124
209882279,245815445,12893125,132 202344314,239329507,12429897,41 214071221,249686973,13184972,332 215993751,251100386,13283386,199 212702431,248474569,13103795,171 207175942,243340835,12748530,547 212704332,248344769,13096709,45 205145624,241746789,12616886,74
209216453,244789006,12844103,69 212525522,247511586,13022095,78 209223501,244921469,12848077,157 205391497,241507042,12593654,96 217295962,251989475,13362418,89 212937519,248457222,13110131,272 211796381,247143175,13018617,17 209557704,245663311,12877794,21
210588286,246347274,12962864,318 210927625,246673262,12937692,86 215002573,250249794,13261559,49 206120051,242447313,12653902,251 205486734,241911719,12634669,27 209411479,245146220,12895356,809 216249575,250796636,13267014,49 208982376,245217399,12874234,9
206298709,242569983,12656612,46 211656458,247068111,13011281,31 207295629,243625684,12729457,103 204342037,240748803,12533210,27 216093052,251220911,13280652,100 216231543,251325427,13298716,28 216469899,251251391,13297122,23 211992668,247608812,13022362,10
212933380,248540157,13108036,70 211790067,247288135,12994815,22 212195352,247625815,13028531,55 212341300,247790623,13038487,31 215772510,250583388,13232668,104 214417397,249534141,13176972,183 207678087,243768934,12757843,101 218850946,253449462,13445720,196
206384973,242255556,12621425,25 211025214,246366443,12941441,141 210981772,246913521,12960546,141 207349344,243155720,12704980,333 213560856,249279821,13150329,170 214325475,249603740,13184312,36 212069694,247867033,13056177,42 214371326,249312539,13143765,165
213403658,248409551,13098763,75 207749705,244475241,12817156,20 212465890,247642707,13042193,147 205114769,241704926,12604037,17 224705233,258706156,13821528,42 208334948,244564075,12802456,7 212779511,248200059,13085979,157 206109506,242688061,12667798,27
215864182,250912612,13276321,17 215466476,250205117,13209884,45 210125372,245812662,12907126,229 211704270,247364590,13032249,117 208845721,244530418,12809833,58 214965725,250053528,13191441,49 212261103,247621995,13019307,49 210817741,246274825,12941861,20
211050183,246531838,12961559,472 211157916,247036488,12998999,12 218062246,252794337,13418817,384 207156763,243733768,12731981,153 208718612,244587841,12822105,91 213572212,248687830,13108747,306 212234686,248018627,13072722,115 213420697,248885909,13132091,88
208669700,244607275,12822662,14 210639500,246555288,12953657,62 207878969,244234400,12773892,106 217101618,251750259,13341976,14 221335618,255386839,13573048,63 210728420,246689722,13000154,117 218007229,252559638,13405594,14 211262402,246677459,12965031,91
219103791,253997224,13511343,63 207323795,243678344,12729014,195 208749340,244945630,12852857,12 205740129,242515065,12647270,208 213711792,248992771,13151412,245 210196904,245628995,12885306,193 208134795,244287320,12780938,21 208826644,245051420,12863600,99
217527008,252326476,13377895,29 214020864,249268627,13147946,140 210806472,246645078,12951296,257 207791285,243863896,12754052,138 214733047,249629195,13204894,138 222501429,256637201,13682776,32 205665266,242480856,12674277,30 216030692,251050493,13297087,147
211992413,247567495,13050515,324 213329126,248888360,13132616,32 209933698,246178870,12949255,22 211870419,247107348,13014870,126 210218053,245592001,12913409,15 207083089,243133099,12724554,353 213410949,248478083,13082415,73 209779240,245591448,12879755,304
213870625,249282804,13134859,40 210821219,245703716,12886878,240 219318855,254045275,13497518,54 208094794,244070927,12749649,26 208419214,244762828,12845665,79 207268339,243687322,12729539,203 214361729,249667224,13184190,370 214538854,249927567,13210145,342
213208930,248600425,13128828,240 208963694,244670521,12802875,83 215816767,250464331,13241367,125 206138121,242584197,12666854,194 215032117,249863521,13170882,4 211143996,246966542,12996679,134 215654948,250333448,13228045,141 214928260,249829978,13197293,78
210324875,245881307,12906256,105 207346216,243672176,12758921,279 219474401,254134371,13500702,141 208151742,244038340,12759944,40 214441286,249426950,13138089,116 203503700,240489319,12512634,6 209588820,245379155,12891159,97 206517678,242601817,12675744,335
209555945,245518587,12856549,60 211314759,246839694,12982341,209 215245304,250174112,13217157,61 214077049,249375532,13156348,85 210843286,246902013,12979922,68 210159269,246348633,12907913,65 210347158,246564978,12968578,94 209446810,245682406,12878505,33
216601752,251347859,13328560,85 206488911,242607071,12688183,158 212057593,247884245,13020644,220 208330680,244009547,12781568,56 211512700,246769277,12993420,89 211472118,247279488,13025716,72 204935561,241423536,12576747,138 215856659,250787341,13256548,326
204731725,241288323,12569000,269 208872357,245307369,12848435,287 212257492,248003410,13062571,411 206071668,242862773,12709497,165 221495727,255808416,13640540,74 211040654,246576768,12938669,25 217804544,252475017,13385033,36 208201596,244195958,12787976,45
```

---

## Appendix E.2: Independent 2,048-Window x 16-Claw `F8` Entry & Distinct-Key Sums (`9,220,001..9,222,048`)

Exact generator specification (16 evenly spaced claw indices `[0, 192, 384, ..., 2880]` per window; 100% 16-claw parity verified on seed `9,220,001` against `r39joint_k8_f9syn_k4.py`):
```python
CLAW_IDXS = [192 * j for j in range(16)]  # [0, 192, 384, ..., 2880]
for sd in range(9220001, 9222049):
    rng = random.Random(sd)
    # Run Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), screen=1, wmax=WMAX_CAP)
    # Capture (a0, a1, u, hi) at each k4_eval index idx in CLAW_IDXS; sum exact F8 entries & distinct (gi,a2) keys across the 16 claws.
```
Eight windows per line in sequential seed order `9,220,001..9,222,048`, formatted as `sum16_f8_entries,sum16_f8_keys`. Block SHA-256: `2e1a8312823f45c8a98c64863346b82b1188d6114241f37886bf308f5666a34d`:

```text en-2048x16
34167480,24952111 36767024,26992297 41413362,30159919 43597356,31902570 38143272,27504425 40253229,29315455 33080543,24458516 39989066,28926846
38441057,27923284 40272135,29611061 41236547,29660879 32472560,24290275 37159131,26984873 34761771,25701856 26887378,20514769 33651685,25167978
37820756,27893179 28605320,21464416 44169957,32303385 50277114,36413938 35474649,26184941 39664966,29171034 33213245,24561208 40979314,29802179
35915258,26732301 35122774,25757592 40974603,29434158 32125034,23736338 28371351,20961430 34486488,25983708 32204783,24215510 38482418,28036419
32232896,23927166 27279822,20478005 37112460,27675033 38375927,27586288 30994486,23367865 45270015,33060287 35858326,26438102 37573911,27539877
42631069,31271671 36992871,27407361 40201295,29579413 40678149,29433628 43812121,32320705 41157036,30708592 30464106,22892774 41330974,30841844
41603074,30327174 45003441,32709820 34491043,25280096 39453265,28985371 28934741,21689735 42356377,30437324 40251712,29734349 33596424,24471911
31418596,22919029 36165876,26556908 36880714,27030963 37623637,27384641 36456118,26648110 42677850,31105289 36187189,26709880 48430839,35073514
37379147,26685490 38797046,28627074 34163367,25462019 39758636,29336911 32612168,24149532 32465850,23914992 37369022,27372030 35690185,26686083
29969288,22451362 38054324,28065511 35325837,25719230 33987968,25082918 33113223,24455198 39320978,28382255 42406778,30860627 42057947,30592962
36585002,26884031 38623179,28350382 36930268,27278378 37453132,27492162 43457197,31877035 32521674,24256986 41146634,29618122 28360190,21152826
36148706,26976752 29941169,22037146 37730352,28006350 32611493,24160553 35061261,25870508 30432456,22292307 31501420,23195038 40870040,29843768
35171988,25979014 31086791,22450319 41897707,30416826 39932302,28953808 41221899,29881210 41288975,30075012 27790019,21224695 32440785,24400762
36796658,26602937 38787642,28221226 30761555,22757014 33036175,24469649 34346728,25277171 34776588,25346624 38971630,28598730 40939123,29782914
38902692,28316333 46825265,33509039 33159588,25195616 36658617,27442224 32154861,24038360 39626908,28688220 43393198,31669632 31792032,23472896
44381897,32751373 40699962,29727911 32713071,24360408 33119197,24558303 41274041,30089590 32770649,24434472 44949886,33264371 31834977,23449034
36398530,26857961 38471475,27898868 31115992,23102796 28178215,21318521 33729240,24909677 37357235,27347800 29799765,22535148 32299471,23734209
45055773,32836236 44079171,32006150 35157693,25748938 41945391,30023786 30623020,22895506 40115595,29745779 37528438,27257578 35682348,26079273
36117708,26498852 44329633,32102139 30530207,22837329 38104228,28384461 34050955,25048124 36390865,26681075 35529194,26076055 31543185,23210263
36640093,26401868 41976864,30987987 43672275,31478850 35502988,25972619 31236685,23592838 34492868,25309855 38822081,28614112 29507102,22007450
43739452,32065566 33267197,24514610 39618199,28883269 38239398,28485533 36099539,26845629 32769885,24367739 34698872,24996937 34905711,25534850
37806640,28031680 35505644,26608191 31174963,23389382 42875225,31182413 33681441,25084902 38968635,28930730 34890232,25156247 39499379,28989732
37784382,27679261 35149005,25875976 41308493,30122574 35745323,26101379 41961201,30553192 30830943,22901119 30075924,22457067 35345926,26512718
46668477,33986541 41663288,30487833 48647537,34900784 32124105,23911803 29671651,22098092 37158938,27370103 38895168,28746200 42478229,30605909
33083888,24780076 27015877,20289081 36892148,26802785 37403789,27676908 36611147,26831432 35344357,26550604 32547744,24427597 38640266,28489153
39704875,28335291 30579657,23143766 37082594,26791172 31324714,23162993 27693395,20551891 35820033,26277961 37824690,28161435 34856556,25546220
41089018,29731561 39964410,28941752 36151342,26852306 40333958,29573968 31922818,23721083 35241899,26601899 41520024,30011539 29907616,22337207
34270081,25427863 34627203,25849419 34364004,25963412 48039402,34419019 35083482,26024010 34160656,24875007 33385312,24660596 32556883,24582833
38893412,28640128 37333876,26446116 38577937,28618388 39792237,29502349 42724478,31206758 39350657,28724350 42011350,30613455 31167106,23176973
41272581,30576083 32930445,24694206 36234120,27159589 33388278,24877427 30240886,22480399 30987810,22598512 29232060,21171450 33981484,25171678
42151671,30361273 37192534,26857673 40260513,29390152 40283569,29765305 37548333,27079884 47620126,34056616 31770637,23850282 35610536,26461760
35818252,26162047 42041538,31087382 47647179,33971909 36297979,26699199 32682572,24420061 46414670,34217766 45357858,32911012 39861596,28964680
35179801,25787204 35538874,25830206 29138295,22029971 35233210,26054746 38610899,28359246 36622648,27125455 40621845,29694984 34413519,25619000
32564983,24462330 40049451,29653184 37837032,27633519 37971029,27667187 31185240,22950883 40848866,30158684 41311875,30312930 28608079,21120356
37301688,27616189 33595937,25320552 41818288,30969025 39970192,28999824 35987634,26370403 37958006,27836271 39658507,29400613 42485052,30343981
46520953,33144155 36051739,26281469 41431787,30489723 41440905,29502775 34556980,25579262 39059503,28729201 38011374,27840383 41277236,29679766
44268392,31871556 42150428,30922722 36183159,26055727 33301451,24430378 37330682,26555661 36441786,26734334 34712708,25365049 28877097,21816395
29715500,22695604 42768212,31436755 38453439,28032577 39339775,29195176 34690628,25138418 38862226,28714823 32686139,23794952 32199059,24259311
28634762,21304721 40985739,29969382 33713490,24965795 39828149,29481951 34175068,25215081 37650832,27991486 31712311,24005034 46130498,33594055
26434242,20031458 32538020,23709989 30581723,22888595 38378347,27557079 35096718,25967976 28102220,20857825 40152142,29327770 35243086,26423245
33165361,23944423 33595837,25033149 32746532,24407077 39370686,28499221 45771076,33089535 33920418,25437765 37478663,28060776 31607492,23548677
35677174,26754869 40808129,29337539 35922467,26379475 30476673,22130167 32352075,23946260 29402322,21766823 37439988,27099337 31247321,23207775
36913704,27257263 33027496,24384727 36788207,26507211 37842717,27515615 33451401,24870607 34249898,24652781 35565115,25827981 40893477,29343642
38457421,27989490 39310744,28737434 34169329,24959355 42699877,31210003 33985767,25355845 33018682,24928436 39517909,28981552 43079132,30678493
35199504,25567307 35139075,25766565 36358072,27103876 34085342,25516115 44061157,31944980 33252207,24690941 37049288,26569719 34062334,25116444
44244444,31260582 43208715,32018935 36799485,26913462 35508118,25687215 38640670,27871109 40458129,29048706 35396759,26021446 36676352,26766834
41338733,29647657 30716823,22910019 33022706,24342761 36277219,26603625 39611825,28757332 46156409,33465663 38636541,28261460 33162497,24385342
40487359,28832584 33090558,24087132 34668917,25328941 36690079,27073400 33324077,24862605 37460880,27345124 36519999,27054039 32115285,23686302
33373871,25041611 42393093,30951089 35233045,26188100 33223093,25119323 40024409,28998047 37872592,27300047 43185769,31287435 38432201,28518651
44887744,32631838 36671265,26995777 34270396,25485226 36026714,26747900 34650061,25382445 33200461,24407076 33821283,25238798 42354537,30662354
31733338,23583605 41628405,30130966 38803129,27938534 41086040,30235943 33040707,24605606 38871774,28251259 38913213,28435402 37487538,27601762
41781925,30774282 26073017,19800895 39098616,29328754 33834440,25288457 46521676,33988812 45335080,32559277 43929168,32174228 34916341,26289734
32675822,24673926 32657629,23485962 38606801,27842503 34431762,25363912 31780030,24115670 33513937,25158624 37846074,27460782 35625462,26214818
34755989,25888143 37008524,26992985 37598043,26892303 34098167,25343682 44218069,32461476 29499405,21961411 34988297,25472728 47724642,34191289
38139059,27889628 32642759,24063357 44361190,32096190 35157558,26218721 31506048,23538635 38574145,28225737 37218602,27657032 38652570,28742463
44072345,31819722 38520341,27674456 45157932,32740369 36633083,27291562 37325530,26893373 35447939,25766392 41135404,29531232 29099620,21602232
34393117,25346986 37232403,27300153 42415909,31054948 39531419,29810075 36630613,26879998 45044318,32573212 35725222,26297084 33235895,25226628
30760194,22670991 33348487,24844086 34079316,25096207 33833096,25453231 36820927,26873255 44576212,32392106 29793629,22009360 32467907,24067502
40948143,30311627 34097906,25601395 37869362,27653953 38469765,28188063 34403250,25100227 39245921,28805316 29772391,21878079 37915288,27650649
49926724,35985908 30910293,23211690 39890480,28732939 43969047,31791765 34824291,26149477 42760959,30936985 38197715,28606473 44731474,32003911
42461641,30669722 41723921,29922294 31597678,23580040 27877369,21375486 36506568,26242558 30232298,22904008 46588990,32845711 42790387,30662695
36733749,26975759 33166995,24338734 42930474,31779384 35989322,26204773 37139356,27256953 38135201,27845883 34504635,25788572 38127109,28151814
43634321,31643710 35109865,26081728 37791854,27899018 36305751,26437596 31302397,23084495 40337000,30241102 38603739,28212726 36650585,26538093
45026709,33253906 46822147,33402673 40625891,30102331 36100439,26961667 44017718,32067414 38626972,28342742 38999411,28360740 39409397,28632669
43639339,31977412 40961203,30064457 32488777,23798916 38651047,28793027 35153780,25731942 34226823,25221926 35407067,26344049 43763911,31185787
38010332,27747624 44167777,31749121 35551957,26702942 32508976,23908251 40812001,29758772 35039583,26270798 39457429,28628386 30789641,22723453
38602373,28629607 32743954,24051803 33211004,24665314 35987430,26096075 27990670,21281314 44643918,31769241 34755475,25410387 33178110,24037376
40721124,29602368 36234667,27080844 37942806,27433591 38006559,27974602 44592550,32747961 33300739,24617664 42178490,30540794 35621075,26371717
27372657,20609008 39874131,29089810 35264024,26144211 43923630,31909795 31660902,23778391 38786276,28544057 40270536,29112597 33342231,24374151
49654715,35434473 39758282,28856951 36973818,26938293 36957672,27637965 35207530,26051046 40477646,29421052 31644144,22741912 38353187,28459942
43948912,31528892 33295008,24472297 38612157,28364742 39010767,28053379 37125152,27704698 35246739,25747838 34302765,25340859 43721352,32185548
41927298,30467237 34063692,25243857 42660472,31036670 37600206,28135484 30090879,22448677 31838966,23858160 30755251,22900198 32519450,24009929
33629358,24615799 33305943,24108375 38247099,27416081 33123291,24179385 37865532,27098224 35149794,26507626 46884549,33735847 34048151,24935193
34765805,25720017 27730128,20980683 33645681,24945302 34814217,26185359 38311578,28157989 45827489,33023523 43462254,31698638 42487563,30401816
35989217,26322166 37800340,27822596 35614890,26260824 34232020,25219265 33822102,24481765 44902068,32317605 36343705,26917544 35997141,26515227
37411354,26949178 37328306,27206639 41326507,30088736 40062942,29636411 30421928,22571053 48524248,36050144 37824115,27429005 39408420,28658354
32014200,23612455 44032649,32000352 32837459,24145953 43365812,32009375 40384478,29289728 32788244,24419572 32457718,24156931 44363977,32168754
35860452,26421350 35182215,26413333 41885131,30907456 41278627,29773473 35395169,25659335 44021313,31169415 40704346,29433648 36671989,26774660
39621485,28664026 31034656,23509580 31733968,23544272 34614483,25801862 40256788,29257745 45845796,33061970 35914515,26589653 36197006,26328456
35864861,26365353 34099573,25059545 36067885,26597258 42741083,31131912 33366166,24677820 37094181,27039672 37689371,27784036 35477596,26090660
38266152,28812160 40139903,29052104 32276076,23712291 40316783,29671220 34295478,25453228 42304958,30992608 45169842,32723950 34386604,25254480
37015729,27502750 39301619,28753256 39539332,28827261 34802206,25345992 41677392,30199171 45534671,33214202 35770642,26800737 38266607,28096957
41362347,30309210 44774906,32556557 42161480,30767631 35895831,26458472 35418096,25773379 38004069,27148728 33887515,24965491 36493980,27085962
34515061,25452614 45992635,33346293 33099978,23953496 37935156,28298924 34495066,25687188 39074552,28898029 38900575,28308593 37018368,27203589
38044166,27725788 39529428,28988833 35861951,26502401 35503282,25904055 42397315,31094248 33718782,24979243 33295545,24474167 36422013,26948273
40030409,29254992 39033577,28727044 34786958,25700665 38385108,28336399 33228210,25101900 36359165,27443369 35755715,26044991 45329130,32795971
36264690,26418607 41300377,30046825 30228044,22960042 30561146,22499070 31691589,23363269 39811786,28994263 42035390,30380011 34498260,25762901
38174272,27847965 38879974,28865240 36370328,26831514 37627818,27487574 40649183,30028643 37880508,28362327 41882841,30954567 28776491,21741673
29878018,22436831 38583198,28253734 38651167,28776719 35155085,25701921 36488262,27073117 34922473,25566530 35066504,25629684 44518511,31716823
32979852,24319995 33628782,24726227 32239141,24142179 39391561,28563302 45645080,33234428 40517021,28859080 35740603,26396970 34070048,25139284
41950858,30904123 37635749,27267131 36528440,26869454 39138096,28622258 42115626,31028459 47012240,33805185 40297491,29870016 36685873,26835778
36607280,26724388 31551172,23468360 43207336,32068973 35756185,26086133 36190588,26561025 31420175,23154540 41753708,30938079 34056641,25081628
35608987,26363314 31096410,22943307 36338252,26870918 41639415,30142977 40194258,29614169 31301230,23092341 33901194,24999614 30157603,22701765
33363991,24620300 45782572,33219424 39491320,28561112 33996729,25095807 34088148,25046319 37784656,27185149 41940326,30730000 36150010,27361639
43354891,31117359 44858538,32347823 45275168,33326955 44502766,32008148 37826833,27263818 34553404,25452749 32411098,24004154 36364695,26563184
33265613,24746586 35183009,25850489 43282456,31008214 35412207,26068778 27954718,21198924 31637398,23735162 37592244,27261506 37413143,27463343
42971564,31443346 41289954,29996600 36784821,27085387 37408329,27644714 34077662,24904722 31641967,23393731 43938061,31924844 29503126,21819387
36748022,26979895 43155171,31121916 32015720,24213662 29895973,22433964 44457334,32050547 34801204,26215966 40873529,29798359 34385107,25534006
41099914,29717782 36456988,26836364 34698733,25430021 36150701,26331188 41835989,30518793 35259417,25752431 29836373,21911407 33522590,24555473
34414151,24786552 29811912,22296120 34354830,25231993 37619217,28191513 36330941,27256102 40299973,29781865 43699746,31960649 39227614,29316340
43382496,31499923 41745966,30868848 33293914,24458914 37481190,27331938 32909883,24275403 30506896,22960454 38403489,28601982 46720744,33843221
43409659,31864185 36262545,26868068 41499089,29696174 29977601,22342141 31362467,23695301 37415504,27316083 41825457,30313399 39517082,28871596
33261872,24561462 28938249,21570272 39419203,28679220 38559165,28537209 39507375,29219611 35916925,26389017 46768634,33701127 40155695,29498658
33867286,25455464 38440880,28445277 37356627,27355901 33750046,25023703 36406118,26969948 36109845,26466516 37279728,27306452 32461314,24018515
32931025,24129838 38091176,27854465 40438237,29451002 40363488,29471657 40123869,29039005 27197153,20666876 38218089,28103211 34989000,25687766
36473166,27082804 43914503,31868695 39299621,28857836 39574086,28758841 43219525,31908876 39936983,29398758 34253145,25362028 35772492,26589548
36924088,27528642 39172025,28741949 46754048,33268096 40021231,29372332 39914931,29412938 31830331,23458129 38033497,27482467 43476174,31212087
41020346,29982986 31477089,23398432 36107858,25920515 39199783,28149779 44127910,31659562 42947234,31381361 33219735,24346657 38140350,27426392
26840485,20332959 35422912,26186444 44424851,31825988 32577438,24118903 44105335,32020924 36608909,26988110 34056706,25408277 44981855,32532882
43694542,31190414 34580247,25897382 26694124,20013506 33363745,23781143 34742461,25103128 33053512,23885277 46430738,33077633 32211220,23534575
31418692,23510998 40736179,29834295 39974954,29533092 39061431,28301322 32345769,23674088 33632771,24661065 39090571,28434874 30651429,22933742
33863160,25632697 46577155,33758260 35848379,25910587 37516569,27623387 30540833,22195505 32071447,23482147 38582078,28459416 36556592,26860955
27161361,20249173 45579260,32729446 31263609,23960878 43232689,31614716 44027618,31650618 40470211,29367239 35066514,26498602 36770612,26913255
42057254,30580554 46844919,33650043 32402358,23609623 43019014,31564474 30641630,22761837 31809289,23342367 41646334,29589327 40492887,29794560
30505667,22238773 43486866,31408423 29024149,21781827 36629420,27196547 37371526,27460880 31751735,23769609 30558582,22919900 37087989,26964257
39726088,28624748 31682776,23160279 28020093,21354095 36421710,26795509 38224597,27691252 32777055,24530910 34367373,25659301 41688099,30473322
42647525,30920667 38044757,27618742 33984695,25207849 40872048,29656077 38424453,28447762 39015762,28734793 41278839,30013773 33767839,25072920
35711914,25867832 33462841,25354045 36904514,27218613 33128777,24846838 38621884,28947914 32996815,24073614 37280179,27256081 31178170,23364497
32086587,23835230 39253496,28372120 36141524,26291977 40378840,29716315 30431347,23082779 40563476,29634199 33963102,25205516 41993282,30712644
37006221,27595936 38129555,28436890 39021592,28958768 38112827,27561860 40860645,29700040 40704947,29549219 47817985,33860900 32114400,24399441
39114291,28702479 36725382,26842474 32634579,23419422 36696776,26992095 32089317,24165915 40367316,29253740 41580899,30216911 42450901,31380181
35454102,25800548 32836924,24158375 46100357,32957609 36661000,26699995 36407337,27564966 36329597,26508312 42963023,31189719 31888938,23281888
38049482,28423358 35546225,26154406 30169248,22245196 29739887,22302826 40188162,29216325 25126268,19270862 35594073,26157515 32390974,23565322
31889237,23511535 42848292,31179146 36408389,26931210 36640439,27387493 34176303,25965753 34030485,25371989 36545761,26521540 31809052,24117844
38694773,28414624 28074030,21205557 36359935,26362158 34736596,25769879 34822231,25968283 38337998,28279715 46084856,33463289 30080743,22845013
40235081,29191218 31796248,23587729 42330842,30698683 35230414,26570340 43902936,32245913 35526667,25986867 33839855,24957857 36457540,27161403
38638132,28408329 34707953,26086994 39627258,28438608 41847782,30522741 33680288,24900324 33006394,23999481 34213373,25827870 40028397,28890907
33703050,24957689 37047515,27127970 38639215,27787263 38080234,27814935 37738288,27831573 37451503,27525191 36373217,27079420 32827925,24581363
35377271,26196522 41560581,29964272 39818817,29539814 35005699,25753351 29374032,22184983 37789355,27177391 40607691,29427760 43096817,31173990
45228653,33103685 45741010,31723061 35811200,26890108 41140446,29638437 43980551,32063476 28085766,21212483 42610842,30496506 35871960,26048906
42368661,30565145 43905347,31878331 41496424,30234827 33967809,25150027 33555046,24736353 39554698,28475973 36156000,26474999 43409732,31031265
33085968,23762393 35097699,25624953 41445016,29591969 36964561,27278151 43004616,31594358 43138709,31312006 32372718,23716040 31439028,23144012
33823360,25182392 33579370,24579829 34632956,25754331 37323597,27246188 34292191,25163505 30969671,22733830 40490957,29301979 35371088,25902862
47167056,34205941 39523507,28619284 30862969,23097956 37304343,27442172 41389761,30180751 32414039,24208728 36977877,27186430 31928510,23494745
34756778,25655635 39899831,29282245 30351403,22900533 41620985,30749714 37764209,28128260 37708427,27511396 35126291,25572388 41514386,30899675
37644443,28075603 36035625,26634680 35987398,26163075 38108986,27513446 39904187,29386106 30018923,22323228 38802498,28465265 41174792,30081185
41406293,29894395 46635648,33388279 39732717,29049653 48267179,34947822 34215285,25026829 41834459,30091873 35429822,26266259 35385403,26167054
32999169,24459570 33894994,24597602 36580442,27146304 36772542,26838329 40686020,29173715 44615008,32126798 40026012,28584108 45815887,33059727
49014314,35104690 35118859,25823644 35913408,26350559 34913144,25856831 29219936,21712985 37870431,28074303 36461196,26474277 36461455,26274893
34286768,25859108 38930985,27873663 31014025,22984357 40398098,29414076 34300890,24951180 38217514,28238044 29164945,22165024 36740888,27014324
32952584,24559564 34138509,25753004 34872190,25850737 38300482,28212558 37643631,27580608 29824714,22681887 45731619,32775572 32946955,24554299
36423198,26633328 33676292,25361551 38987567,28497184 32545307,23967779 38151077,27605849 41057796,29409645 34687857,25530941 35963861,26667613
40846501,29689970 34454457,25432355 34662477,25203511 39046243,28824736 38337203,28103597 34625965,25541322 37484270,27428385 32609943,24367944
37593399,27434098 38443565,28433385 34401333,24998947 33373959,24654025 43624049,32099792 35624075,26086865 39605591,28665484 44229633,32192633
38966417,28411626 36105654,26114945 35019715,25516753 32872781,24581669 36966058,26928480 32637596,24540704 28751713,21731473 36607793,26444701
32666000,24293041 35951326,25942251 30982258,23122105 42558917,31333802 34120843,25539936 32612501,24200235 40901676,29572333 38075177,27732567
29699415,22460405 36841247,27334998 36181508,26921804 34008236,25107231 45559452,33291461 44989172,32896583 45204450,32827534 37177393,27176623
33676148,24913286 34318414,24802790 41120376,29835259 29689318,21820599 38552450,28851710 38995528,28489637 32776462,23993095 34319857,25040599
39357651,28752561 35456559,25690556 43317088,31804418 31511690,23088035 33950921,24890433 36483013,26594510 36105877,26810675 40228247,29047085
35301006,26094362 38299255,27999142 40494843,30201953 40987790,30157185 36061381,26016668 39293414,29014734 39704690,28442202 36795407,27290252
36984387,26657479 36484001,26558856 37348447,27928734 38540623,28283948 38022954,27592935 34350003,25380505 33425933,24786524 34798318,25253801
36175719,26853851 34725501,25906869 44731391,32664727 35140072,26108530 35633679,26104630 37062354,27469955 42222185,30317694 39381124,29121790
37267728,27201177 32246787,23892714 47857036,33822945 36025978,26801446 29472811,21991247 36899014,26869510 41860426,30290287 34793104,25512695
27405439,20623109 38665970,28347565 30871442,23074932 38653849,27495922 33330303,24888659 35852590,26329526 32907848,24448142 36943314,27235123
31153040,23667740 29569419,22050316 39330824,28450533 31065424,23171587 37838097,27716682 41874227,30161080 37212952,27363734 37720170,28142100
46057491,33299574 38836319,28390274 39340924,28848315 36673824,27210923 39520886,28641645 29563748,22151231 40309106,29118391 29676216,21546925
39700877,29330265 34269556,25548267 37057574,27160412 27353000,20646607 37569818,28090444 38998351,28448330 40864673,29898911 37327525,27396529
31796009,23677422 39299652,28613296 37650965,27576004 40851007,29499864 44421622,32393632 47035031,33699293 40768603,29362385 36035199,26479832
37743504,27442666 41715495,30317242 41424291,29905558 41536024,30324969 28176078,20581191 38398827,28100166 35129654,26115470 37454817,28206183
40288036,29407802 39212378,28401631 35121013,26093709 35173895,25716829 36112991,26350860 39573410,28829502 34537100,25022816 38142553,28244155
34760794,25218945 31360252,23562954 33286037,24469815 33030809,24462734 40749767,29831614 34581801,25917536 34280196,25798556 30233277,22565272
35248774,25713488 36478012,27010111 34365250,25795759 28590719,21758710 32349833,24198686 36296583,26583513 34556549,25944986 37690472,28210327
34714735,26001350 36217116,26584025 36425499,26774859 29014872,21779618 37284243,27223862 23512137,18038316 38488351,27651117 32957256,24053849
37867053,27629681 34896046,25956736 40136824,29393104 42922698,31359437 44650371,32710787 28897788,21681965 42736448,31226940 36867963,27061519
36680385,26737868 39893943,29006777 41793165,29915006 44014913,32087946 37114212,27556267 39608566,29292328 30443697,23171130 42555224,30698735
35121558,26394075 43604374,32475512 31568192,23965861 35815214,25941439 36224811,26612011 33320616,24839886 31514656,23231500 36669428,26958427
37166292,27360979 39701627,28955168 38491221,28065625 39197800,28997285 30938345,23719543 38249295,28195377 36317978,26560495 44086585,32058184
33784828,25097800 38445927,28198065 32672614,24417639 31294727,22860481 36905538,26708925 36049222,26103484 33444552,24983265 40911647,29552012
33906456,24667563 35284139,26725586 42566771,30959210 37826711,27722032 32837785,24360491 33460997,24804441 32910266,24214160 34819760,26374843
44461067,32126052 36776765,26538471 31540080,23235516 38001374,27729551 32140658,24389262 32281869,23433433 35834808,26713953 48170336,34544482
34412811,25562247 29677188,21972437 38937826,27953196 35964157,26749861 32976299,24474173 39349276,28712289 38152770,27610439 35559750,25995781
39167133,28990965 38865331,28971799 37676269,27324403 36250858,26935177 43240289,31347361 43523735,31760194 39390257,28542565 27214560,20542765
39020973,28695688 34999754,26098717 36401742,26938545 32992108,24251784 41645925,30494132 34485087,25288359 39227214,28752152 41954599,30559604
36935163,26606976 43064744,30662666 32283923,24223908 30022086,22413675 34818147,25870560 35090406,25193913 35674578,25700206 29956180,22323829
30918164,23051662 31963717,23945648 33545062,24582183 34235149,25058730 28747979,21268593 32420878,24132959 32247860,23451244 41508800,30546812
35651402,26172006 38605041,28024025 38353916,28508024 35607663,26366944 34160182,25229461 37413107,27362362 32077396,23793416 42554686,30683425
37092803,27172279 38000084,27929444 41178545,29375043 33936780,25195666 36928549,27733476 36845478,27126646 31733439,23590147 45688884,33389571
39894656,29121868 35179451,25242954 31140958,23857692 48233777,34465062 34215515,25164963 41172089,29595301 38600726,28755940 27318340,20742726
43808540,31760064 37012835,27048809 41213074,29729408 45060070,32807522 32188750,24147035 35184162,26446171 37950292,27061473 36107914,26075842
42082499,30661193 33780961,24929074 41797757,30337504 31750070,23855884 31409496,23196561 40979598,29720403 37930965,27596169 41925374,30388373
41853990,29944413 41314566,28786372 33816362,25075561 42456432,31727767 31797252,23947812 45970493,32653729 40499506,29159375 32458131,23641211
33044900,25028182 30846995,23317100 42187520,30422146 53080108,38064501 40229231,29890260 41726971,30304835 37411445,27180929 37943201,27874546
34240497,25546911 42418033,31241727 39673272,29368125 41720403,30285276 43058326,30859605 39970360,29202832 34129090,25155158 31609016,23524287
41441575,29749835 34325301,25075358 40828016,29834995 41908162,30413094 38960745,28615769 41803167,30461387 37764136,27490922 38602631,28803037
32038022,23978681 33038286,24400851 38949901,28992690 32133981,23426591 40148483,29559766 42206924,30734949 37326366,27332582 37674569,27509848
37469041,27640833 34048133,24849119 37532822,27989791 43898164,32378964 37373933,27737130 39583172,29377650 40082740,29361495 33091654,24298853
44941457,32412385 44827517,32651145 38615299,28142110 34384829,25430743 39615703,28834230 40867904,30404850 44858301,31809227 43200381,31609067
35451691,25934079 34378766,25777164 37490815,27838298 38153551,28435208 37366444,27758709 35163171,25896881 33298910,24804798 37731562,27083184
37822518,27451601 35261253,26105163 35605559,26648814 41634318,30934136 34455242,25310414 39442794,29120313 29651645,22497443 35085989,26183025
37799025,27492794 35697574,26336864 35609758,26579431 39597514,28747331 31426350,23293781 38724186,27470717 33921279,25102769 31946480,23619621
40349358,29257667 32051226,23842461 35775511,26421156 36557812,27279430 41280682,30222611 38915505,28599731 41928006,30530522 37348433,27340382
37946925,27707089 33948414,25208006 39012912,28037500 38427937,28596013 33944551,24723513 42239627,30942785 35362719,26021467 36764069,27099311
32302023,23842197 36686961,27284983 31351822,23160124 41998232,30363976 34540876,25139830 39420287,28990293 31512849,23840238 40852831,29512818
38528393,28114922 38787907,28322729 31143291,23383203 34115421,24812366 37278433,27053068 39240578,27954686 41364961,30294172 35790880,26089553
42633250,31504522 40211002,29381322 31655267,23813143 31779168,23397019 33475488,24446442 31349666,23581299 36947367,26924306 41592256,30471004
45676350,33229071 39826511,29003604 37752282,27787181 33988859,25565325 32450312,24442359 39949405,29415948 32154065,23564405 37350668,27068373
37734800,28328348 32715442,24047938 38147437,27830726 30444993,22265324 31655658,23740869 32007638,23285390 33313312,24538126 35714079,26457798
35921821,26243485 30877528,23446947 35163485,25684540 43964008,32371979 45539021,33558608 28777189,21614472 33047661,24700425 31978799,23530246
33307748,24525220 38507520,28814401 37388263,27148265 36322872,27102511 38858854,28062205 33354589,24696463 35739690,26323355 35664399,26021826
39620019,29156741 34612201,24891391 44539217,31776715 39220780,28910452 33502036,25031584 32103707,23630800 42369273,30335614 35794661,26385118
37851480,27991209 38754704,28730049 38513564,27864075 41631590,29913405 43689956,31129877 37013215,27463936 34300526,25530217 32175222,24343901
31058896,23295779 37595889,27618596 32824712,24728189 33972874,24124923 33577183,24778330 31133391,22975912 37741336,27777929 37717927,27904867
28420021,21284808 41260327,29777447 36682717,26988843 39072943,28581475 36513891,26967457 31393779,23520728 29176223,21849827 36832974,26966456
36926446,26724569 40390450,29366928 36137238,26529828 34746829,26017610 40461763,29629019 40884514,29853232 35408628,26103331 32639585,24785381
38368037,28490208 29190331,21755652 39763061,28933561 35040976,25796580 32512537,24089499 42035550,30730348 36091666,26883272 39865719,28789483
34431492,25310337 42898321,31139075 38241438,28075648 39960251,29418497 34220460,25378690 42798991,31755194 36495396,26869252 42465686,31040054
32138882,24071754 30709816,23011241 38681421,28790524 37130317,27175351 33219146,24672575 32047288,23804420 39501960,28298007 49171199,35175984
34428112,24967557 38850658,28683233 38572618,28202749 33777838,24893192 35054235,25820586 37625616,27566215 40881445,30175788 41909151,30646390
29275765,21840749 48400712,34920024 30606515,22836388 35637819,26378128 33640223,24913183 40019344,29033069 31906028,23573862 42395631,30744215
34171130,24999576 37496862,27883245 31117551,23597296 35586292,25891248 41089826,30213312 46299969,33508986 38126709,28287815 35191963,25603469
36765303,27515070 30817719,22814018 38427234,28182230 36902462,27164485 26682788,19711627 43113380,30979800 40169139,29041709 36642782,26781128
43646769,31862029 39735076,28842318 40291638,28239719 41137894,30008062 34099769,25636107 32826898,24015437 43300696,31583697 33374548,24364210
33155177,24523156 35100656,25835941 36690339,26439638 39980783,29330929 35654103,26243872 36053980,26237267 39512144,28718715 33764231,25133595
28234478,21246708 40158226,29026343 35915964,26404503 31563161,23567284 41397133,30310974 33834152,24847494 34456798,25302926 35122632,25781194
43253220,31060247 38939564,28234170 38660210,28438609 34387528,25785151 27894020,20958008 41775517,30595984 30330111,23008502 42172983,30788082
44538648,33235390 41541301,30556887 30841192,22972094 36295272,26385008 41840479,30491186 31525150,24014786 34761989,25405039 33288075,24614193
41001434,30213696 35883995,26334942 29313926,21826224 40994704,30557244 38984645,28506133 29847490,22690019 46552516,33859772 46744503,33019863
36669159,27470432 33589945,25134812 33750555,25023104 42955223,31153680 33133014,24658312 35221237,25723004 26677308,20300844 40551205,29752572
43023107,31060200 40348898,29031396 42523270,30364473 55187086,39401039 37690433,27774265 29788374,22722041 35921166,26117988 35059144,26417964
36303545,26292624 41848648,30496706 43537581,31676184 41137897,29275674 28058580,20866780 32313663,24596102 35623673,26418423 34444429,24858706
28111011,21247374 33204666,24498153 41251667,30503758 45328862,32781671 33221414,25042142 37953292,27496159 32381961,24272873 35642181,26528436
30717975,22847468 40994038,29887159 42263970,31010221 31002638,22650881 32973982,24330883 41334259,29787210 33324638,24686876 34959837,25171187
41970152,30432261 32433470,23954299 32904196,24109394 36420582,26649277 42308010,30881981 40001386,29117112 39847604,29067414 37464576,26916944
48295005,34981593 42947076,31588135 40146299,28766995 35761734,26276911 38577158,28416181 37750764,27814242 34136304,24886684 40544664,29844246
32057387,23646831 36912990,27320138 36519938,26783826 34075598,25293139 38749425,29023213 41000145,29545728 39146578,28526490 41715266,29358740
31842981,23679261 37891308,28006206 41195483,29835982 34566955,25123242 35785976,26361122 39118039,28622787 39682518,28485244 31361818,23464204
43717494,32021940 28989234,21595696 32167039,24058510 38750252,27822349 30089799,22475193 38020073,27879683 43885090,31876298 31160661,23138785
40339095,29293578 35591166,26422293 32822464,24291449 43449236,32317702 42544532,31040929 34282437,25777830 37120359,27583478 38217423,27720291
35846916,26498808 41118280,30066291 41806917,30271367 34790039,25321800 35540857,26162867 36181172,26754217 33815078,24650124 43362723,32146206
35624748,26268324 32455243,24303864 36004211,26299870 39985169,28062850 41254845,29756061 44010995,31139398 35868885,26233107 36560188,26345285
34125235,25597328 40415424,29409861 33379354,24491114 38945373,28725295 37342787,26995518 37506871,27730937 35052733,25832868 41383352,30354896
38310974,28223801 40654196,29587202 36832265,26876477 32117877,23978549 36046034,26414882 38718270,28298219 34305092,25484940 30419768,23066396
38764223,28542831 32849563,24304530 32664016,24614447 39399831,29085438 35932756,26029379 35500033,25728855 29876463,22381955 36068536,26561506
40588611,29283947 33454501,24839377 31483409,23151399 32042531,24285061 36731199,26942570 36033705,26424952 30330946,22488536 37941965,27999616
39038743,28935418 30568205,22694823 40508270,29560312 38021128,28029815 35993146,26154938 37654115,27503742 37760653,28126726 36732711,27131324
31999761,24144303 32159136,23657995 33013575,24696986 42191399,30535448 42637083,30760086 39235888,29138375 40691354,29752197 28760605,21676822
33526235,24841133 34774185,25754668 41393473,30362598 41977793,30889843 35010900,25454102 38189240,28518238 40623764,29654900 35679046,25758662
35260358,26080157 35801600,26391177 34280397,25781115 37495844,27283286 37816172,27497599 41974140,30523173 31377849,23507916 39473230,28918322
33642479,25027358 36653324,26344277 33429423,24844693 38283401,28237790 37145044,26860281 28094403,21198513 40375079,29451643 37318250,27695584
40661948,29529857 37335605,27368310 35807935,26322136 36154274,26455392 37222796,27226094 25764952,19572478 35378834,25898995 41738765,30673561
35064228,26761400 42531776,30482139 32457198,24123923 35406233,26210054 33703918,24945945 41961183,30395497 41175695,29308877 35020474,25771599
34704028,25391504 36586583,26776350 31356646,23245191 36812691,26542046 29552576,21798045 40624053,29030032 38476022,28454388 40977957,30088486
24405255,18751638 43744667,31420393 41848308,30416663 35016771,25572000 39921428,29141228 35531820,26051025 34939589,25405675 37077994,27121854
33517281,25029746 40826716,29832640 39085062,28948326 32235467,23965583 43387262,31156405 39671599,28965919 40051817,29272435 42662831,30656433
38445198,28377288 35493750,26284519 37534456,27540587 35628951,26188069 37259226,27147714 30135677,22376698 39786456,29056948 47426030,34804161
40737434,29180815 34118112,24771548 34478820,25373572 32847736,23935531 31096161,23274095 41242081,30088777 38203374,27740322 37480373,27287419
37936688,27823297 35042495,25419405 35247561,25757103 37376315,27422828 41077760,29616108 42249718,30747435 28809049,21666444 43413697,31669962
41340753,29480164 35877291,26649642 41101841,29995620 36885241,27317217 41134021,29322204 37987288,27953098 38185230,28310903 32100787,23525336
36981998,27172969 37806532,27236648 42491303,30850890 36406799,27061092 33202101,24581905 34596470,25398014 33680736,24960618 43795969,31985050
28351910,21583267 32470928,24177480 37893662,27537183 39199186,28557521 38474183,27397826 41302732,29720679 33874380,25021788 31594634,23529910
35445200,26193888 43336669,31408066 42350185,31240931 34150360,25390870 36362688,26983250 43484870,31974581 45169696,32535492 42413183,31110655
36214783,26028876 34253167,25346979 40056551,29285862 47533229,34006363 42676015,31131720 32578032,24225399 36053429,26525548 44104076,31888963
43415490,31111798 36233923,25989847 34184855,25095945 40331984,29459533 29426969,21750152 38973519,28562955 32332879,24142632 30581013,22939081
35653298,25707517 34354445,25462148 40299970,29067551 40685273,29445229 28768394,21524367 38235492,27800296 40467671,30080436 40437605,29869304
32177514,23774438 36038168,26846094 28463731,21600646 39712873,29709517 32174689,24128843 31679876,23225698 42241244,31061116 38902675,28784936
29301854,21931312 33526703,24967291 40631224,29481485 38380529,28156680 41871545,30031239 48734060,34969169 39861052,29130477 36369339,26482653
```

---

## Appendix E.3: Standalone Reproducible Ledger Aggregator

Run `python3 agg_v6.py proof.md` to verify all four attached block SHA-256 digests and recompute every Bonferroni-9 bound (`ibeta` Student-t + Clopper-Pearson) and every integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes every priced bound and ledger integer from proof.md!
import re, sys, math, hashlib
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

def _ibeta_cf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0; d = 1.0 - qab * x / qap
    d = 1e-30 if abs(d) < 1e-30 else d; d = 1.0 / d; h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = 1e-30 if abs(d) < 1e-30 else d
        c = 1.0 + aa / c; c = 1e-30 if abs(c) < 1e-30 else c
        d = 1.0 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = 1e-30 if abs(d) < 1e-30 else d
        c = 1.0 + aa / c; c = 1e-30 if abs(c) < 1e-30 else c
        d = 1.0 / d; delta = d * c; h *= delta
        if abs(delta - 1.0) < 1e-15: break
    return h

def ibeta(a, b, x):
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0): return bt * _ibeta_cf(a, b, x) / a
    return 1.0 - bt * _ibeta_cf(b, a, 1.0 - x) / b

def tq_bonf9(df):
    # Exact one-sided Student-t quantile at alpha = 1/900 (P(T_df > t) = 1/900)
    lo, hi = 2.0, 10.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df, 0.5, df / (df + mid * mid)) > 1.0 / 450.0: lo = mid
        else: hi = mid
    return D(str(hi))

# 1. Held-out 4,096 windows directly under selection-frozen WMAX_CAP (gate = 3,072)
WMAX = [235000000, 275000000, 15000000, 4000]
h_raw = block("holdout-4096-4c", "a6b32e480c8da01e8968572ab993cf0ecec33b529b5a515bab8a13f6b567eb71")
h_rows = []
for tok in h_raw.split():
    parts = [int(x) for x in tok.split(",")]
    assert len(parts) in (4, 5)
    h_rows.append(parts if len(parts) == 5 else parts + [3072])
assert len(h_rows) == 4096
rets = [r[4] for r in h_rows]
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(4)) and all(0 <= r <= 3072 for r in rets)
s_full = sum(1 for r in rets if r == 3072)
assert s_full == 4096
r_cp = (D(1) / D(900)) ** (D(1) / D(4096))
R_lb = (r_cp * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
# Exact 0-op parity => extras = [0, 0, 0, 0]
MU = []
for k in range(4):
    xs = [r[k] for r in h_rows]
    mc = D(sum(xs)) / D(4096); vc = sum((D(x) - mc)**2 for x in xs) / D(4095)
    ucb = mc + tq_bonf9(4095) * (vc / D(4096)).sqrt()
    MU.append(int(ucb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99834063" and MU == [211277985, 246909353, 12983655, 136]

# 2. Independent 2,048 windows x 16 evenly-spaced claws = 32,768 real held-out claws
e_raw = block("en-2048x16", "2e1a8312823f45c8a98c64863346b82b1188d6114241f37886bf308f5666a34d")
e_rows = [[int(x) for x in tok.split(",")] for tok in e_raw.split()]
assert len(e_rows) == 2048
we = [D(r[0]) / D(16) for r in e_rows]; wk = [D(r[1]) / D(16) for r in e_rows]
me = sum(we) / D(2048); ve = sum((x - me)**2 for x in we) / D(2047)
lcb_e = me - tq_bonf9(2047) * (ve / D(2048)).sqrt()
EN_LB = (lcb_e * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
mk = sum(wk) / D(2048); vk = sum((x - mk)**2 for x in wk) / D(2047)
ucb_k = mk + tq_bonf9(2047) * (vk / D(2048)).sqrt()
MU_D = int((ucb_k / D(1000)).to_integral_value(rounding=ROUND_CEILING)) * 1000
assert str(EN_LB) == "2295811.93" and MU_D == 1712000

# 3. 16,384-w 20-FIB equal-G co-hit panel (Appendix E.5)
q_raw = block("equal-g-20fib", "540eedd1c22c29277284b86db187d432feba870ffa874c47e135f3b28b4ca6e5")
q_rows = [ln.split(",") for ln in q_raw.strip().splitlines()]
assert len(q_rows) == 20
nw_tot = sum(int(r[5]) for r in q_rows)
ge4_tot = sum(int(r[8]) for r in q_rows)
max_enk = max(D(r[6]) for r in q_rows)
assert nw_tot == 16384 and ge4_tot == 0 and max_enk < D("0.00231")
q4_cp = D(1) - (D(1) / D(900)) ** (D(1) / D(16384))
Q4_UB = (q4_cp * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(Q4_UB) == "0.000416"

# 4. 14-run organizer-executable single-carrier acc SMC tail (r39-mate-01..14, direct parity-01 4*cls01)
m_raw = block("mate-14-v5", "49a8550a6fbd8d4f220ca08d28a40a10a075cecf82b909860812d243eca3cc08")
m_rows = [ln.split() for ln in m_raw.strip().splitlines()]
assert len(m_rows) == 14
p_c01 = [D(4) * (D(2) ** D(r[3])) * D(int(r[5])) / D(204800) for r in m_rows]
mt_d = sum(p_c01) / D(14); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(13)
lcb_t = mt_d - tq_bonf9(13) * (vt_d / D(14)).sqrt()
el = lcb_t.ln() / D(2).ln()
pt = -((-el) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-75.549492"

# 5. Exact second-order overlap DIV and 4-budget Hoeffding gate ledger
DIV_F = F(5906482, 2**33) + F(231, 200000) + F(416, 1000000) + F(3071 * MU_D, 2**40)
assert (DIV_F.numerator, DIV_F.denominator) == (944935847563, 134217728000000)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -42
lam = (-(D("0.61") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(3072) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(4)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(4)]
DRV_OPS = (BW + 1) * 64
K4_SETUP_PRICED = 50000000
OFFLINE_AUX = 2812 * (2**43) + (2**40)
H_TOTAL = B_glob[3] + (2**43)
B_gates = 256 * B_glob[0] + 1532 * B_glob[1] + 6375 * (B_glob[2] + DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
t_val = (D(B_gates) / D(59073)).ln() / D(2).ln()
claim = (t_val * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim)) == (
    16789687377323030759815,
    [3547291317976919329104630912840, 4145530847543045509336603681686, 217991508472432461072457658298, 2283397485293373818703330],
    1074539992148673968628224,
    2283397485302169911725538,
    8648915843865782436431881789934296,
    "96.885935171025",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, BW={BW}, B_gates={B_gates}")
````

---

## Appendix E.4: 14-Run Single-Carrier `acc` SMC Tail Panel (`r39-mate-01..14`, `2,867,200` Trials/Arm)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._run_mate`; the 14 organizer Docker KATs `r39-mate-01..14` invoke the identical `_run_mate` function under independent organizer-injected seeds):
```python
for idx in range(1, 15):
    eid = f"r39-mate-{idx:02d}"
    trials = [{"trial": tr, "seed": hashlib.sha256(f"v5-mate-panel:{eid}:trial:{tr}".encode()).hexdigest()} for tr in range(2)]
    rows = _run_mate({"experiment_id": eid, "trials": trials})
    # Emit: eid hi group l2 hits cls01 pub_hits pub_cls01 mates mates_f8 through19 xa18 xu18 xa20 xu20 digest48
```
Block SHA-256: `49a8550a6fbd8d4f220ca08d28a40a10a075cecf82b909860812d243eca3cc08`:

```text mate-14-v5
r39-mate-01 96 58 -61.588658 29 7 23 4 194 19 0 450 471 0 0 251367053568218
r39-mate-02 158 63 -62.005122 27 6 36 6 259 19 0 424 434 0 0 147417947992512
r39-mate-03 159 30 -61.015454 23 5 24 6 233 21 0 375 372 0 0 191959070484041
r39-mate-04 160 24 -61.072658 31 11 23 8 290 17 0 505 499 0 0 189041214561947
r39-mate-05 161 41 -61.445460 30 7 30 7 204 17 0 447 481 0 0 149430779961514
r39-mate-06 96 41 -61.439167 24 9 36 8 94 5 0 394 400 0 0 195891641781713
r39-mate-07 224 58 -61.792650 28 5 26 6 212 13 0 445 438 0 0 138071972751357
r39-mate-08 159 41 -62.079452 32 11 19 3 242 17 0 505 535 0 0 14079013974275
r39-mate-09 225 24 -62.283386 30 9 25 6 270 26 0 496 503 0 0 156863073156149
r39-mate-10 159 31 -61.084584 22 3 21 9 282 31 0 352 364 0 0 174914894231366
r39-mate-11 162 15 -61.824425 19 7 27 6 155 13 0 310 304 0 0 59063893117512
r39-mate-12 161 25 -62.046290 29 3 14 3 294 28 0 458 418 0 0 122562944474209
r39-mate-13 162 10 -61.822828 23 4 21 5 161 10 0 382 371 0 0 1937462512410
r39-mate-14 160 25 -61.218712 25 5 32 8 219 20 0 378 392 0 0 165960577224085
```

---

## Appendix E.5: 16,384-`w` 20-`FIB` `equal-G` Co-Hit Panel Summary (`92,755,738,015` Key-Trials)

Exact PRNG & draw specification (`splitmix64` seed `0x20261202F9514004`, `REACH_DIST` weights `KEPT_W` summing to `165`):
```python
def splitmix64(x):
    x = (x + 0x9e3779b97f4a7c15) & 0xFFFFFFFFFFFFFFFF
    z = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & 0xFFFFFFFFFFFFFFFF
    return x, z ^ (z >> 31)
# Draw 16,384 i.i.d. (fi, w): w = r >> 32; u = (r & 0xFFFFFFFF) % 165 selects fi via KEPT_W;
# for each distinct key (gi, a2) of FIB fi, compute G = (s0((a2 + w) & M) - a2 - K4_Q_KAP[gi]) & M and count co-hits N_k.
```
Block SHA-256: `540eedd1c22c29277284b86db187d432feba870ffa874c47e135f3b28b4ca6e5` (`hi,fib_hex,EN,KEYS,claws,nw,E_Nk,max_Nk,ge4` across all 20 kept `FIB`s; verified by Appendix E.3):

```text equal-g-20fib
162,0x28b7f117,62955816,9906695,2296,1173,2.261275e-03,3,0
159,0x27f7f117,59634832,9187590,2826,1417,2.085831e-03,3,0
160,0x2837f117,39984256,6155352,3155,1595,1.427442e-03,3,0
158,0x27b7f117,39729824,6121326,2415,1212,1.339058e-03,3,0
161,0x2877f117,39642704,6109914,2833,1322,1.421676e-03,2,0
226,0x38b7f117,33904384,5448252,1209,584,1.282948e-03,2,0
223,0x37f7f117,32017936,5145702,1398,699,1.187715e-03,2,0
163,0x28f7f117,27731328,4663069,2043,1016,1.049847e-03,2,0
98,0x18b7f117,27548208,7274496,1204,593,1.703169e-03,3,0
95,0x17f7f117,26907552,7077888,1401,707,1.629607e-03,2,0
224,0x3837f117,21572992,3460760,1598,793,8.541404e-04,2,0
222,0x37b7f117,21318560,3426734,1177,561,7.566166e-04,2,0
225,0x3877f117,21231440,3415322,1431,695,8.433944e-04,2,0
155,0x26f7f117,19483264,3009624,1190,629,7.281125e-04,2,0
97,0x1877f117,17938368,4718592,1307,717,1.141852e-03,2,0
94,0x17b7f117,17938368,4718592,1163,560,1.037183e-03,2,0
96,0x1837f117,17938368,4718592,1580,832,1.140408e-03,3,0
227,0x38f7f117,15657312,2482786,977,506,5.803518e-04,2,0
219,0x36f7f117,10277632,1662328,610,276,3.841522e-04,2,0
99,0x18f7f117,10250496,2752512,955,497,6.381060e-04,2,0
```
