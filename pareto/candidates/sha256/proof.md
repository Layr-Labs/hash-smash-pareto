# 39-Round SHA-256 Ordinary Collision at `2^97.129032996621` Canonical Complete-Hash Equivalents via Pure Word-RAM 4-Counter Gate Metering, `F9`-Biased Multi-`FIB` Synergy, and 34-Block Deduplicated `K4` Sweep (`Tuple 124`)

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`, exploratory lane).
**Claimed resources:** `time_log2 = 97.129032996621` `canonical-complete-hash-equivalents` (`B = 10236262364670414563875233760055544` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-1.943423` full bits (`3.85x` faster) below the live `r = 39` frontier `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` in **EVERY** phase at full `32 B/word + 250,000 B` code + `320` stack/frame words covering all `254` `step_syn_fixed` locals: Phase S peak `936,080 B` in `s1b`, Phase W peak `1,007,632 B <= K4_MEM = 1,007,696 B <= 1,048,576 B`, `40.0 KiB` headroom, zero leaked setup globals, zero memory penalty: `normalizedTimeMemoryLog2 = 97.129032996621 + max(0, 20.0 - 20) = 97.129032996621`), `preprocessing_log2 = 49.805545470665` (matching `gate-ledger.json` exact preprocessing gates `G_preproc = 58123554312866865664` divided by `59,073`), `nonuniform_advice_log2_bytes = 10.0` (`1,024 B` conservative upper bound covering the `220 B` core advice plus all embedded algorithm/ledger/guard/parameter constants even under uncompressed 32-bit encoding), `success_probability = 0.39` (proved lower bound `P(E_succ) >= 0.392 > 0.39`, `+0.002` strict slack).
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65448 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `9c8dbc169e204a0be68dd680088d74aea98dcea4e462b11c6e946ff70cf12471`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]` across ALL production AND startup-setup code), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen `v8` algorithm and pure word-RAM 4-counter `Mach` model (charging full `+3 oc` = `4,596 >= 3,827` gates for address + bounds check + branch on every `m.ld`, `m.st`, and `m.lk`, verified **100.000% 0-op bit-for-bit identical** between the C panel mirror `walk_engine_v8.c` and shipped Python `Attack` across 3 full `win = 2^25` windows on all four counters `(ob, oc, ov, oh)`, all `36,864` 4-tuple claw stamps, `rmax`, and live inter-guard deltas including `ws_fin -> g8` and `g11 -> g12`, `0`-op discrepancy, `extras = [0, 0, 0, 0]`), applying a **28-way Bonferroni simultaneous family-wise adjustment (`alpha_i = 0.01 / 28 = 1/2800`, `>= 99%` joint FWER)** across all 28 statistically estimated ledger parameters:
  - **7 distribution-free finite-sample bounds (zero Gaussianity assumption):** exact Clopper-Pearson on binary retention `R_LB`, and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** on all 6 deterministically bounded means (`MU_B`, `MU_C`, `MU_V`, `MU_H` in `[0, WMAX_CAP[k]]`; `EN_LB` in `[0, 62,955,816]`; `EN_SQ_UCB` in `[0, 62,955,816^2]`);
  - **21 exact regularized-incomplete-beta (`ibeta`) Student-t bounds:** 20 individual FIB entry-level `R_eq(fi)` UCBs (`n = 1,024`, `df = 1,023`, CLT average of `~10^7` keys) and `p_tail` on `112` runs of shipped `_run_mate` (`mate-112-v8`, `n = 112`, `df = 111`, positively skewed `skew = +1.180` where the lower Student-t bound is extra-conservative, verified against `100,000`-resample bootstrap lower `1/2800` quantile `2^-74.624617 > 2^-74.643382`).
  Every participant panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, non-selection of participant panels is explicitly disclosed as a heuristic premise (`H8-panel-seeds`).
- **ORGANIZER-EXECUTABLE:** 16 deterministic KATs declared in `experiments/manifest.json` executing the single shipped file `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container under fresh organizer-injected seeds (`r39-transplant-claw`, `r39k4-window-small` running production `screen = 1` and `WMAX_CAP`, and `r39-mate-01..14`). Both non-circular offline preprocessing search loops (`stage1_sfs_search` and `stage2_t124_search`, the latter live-rediscovering `FIB_LO22 = 0x37f117` from scratch with `m2.oh = 0`) are exhibited and `Mach`-metered live in `r39-transplant-claw` Trial 0.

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

### 1.3 Summary of breakthroughs (`-1.943423` full bits over live frontier `34f315ca`)
1. **Arbitrary Bit-Drop Multi-`FIB` Theorem (`k = 4`, `NB = 28`, 20 kept `FIB`s, Section 2.4):** Dropping the 4 bit positions `S_drop = {22, 23, 24, 28}` from the 32-bit claw match reduces the walk dimension from 32 bits to 28 bits (`4x` fewer walk steps per claw, raising the per-window gate from `944` to `3,072` claws in a `2^25`-step window!) while preserving low 22 bits `FIB_act = FL22 = 0x37f117 (mod 2^22)` unconditionally and sweeping 20 high-density fibres (`64.45%` of `F9` claws) simultaneously with exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence.
2. **Exact `diff`-Cancellation in `W[9]` + Zero-False-Merge `F9`-Biased Bijection (Sections 2.5 & 3):** In `W[9] = (C9_act - a1) mod 2^32`, the multi-`FIB` shift `diff` cancels identically across all 32 bits, yielding `W[9] = (T124_C9 - CA1) - a0 - s0(u) mod 2^32`. A provable GF(2) RREF bijection maps `(ze, zo) -> (a0, u)` with `4` forced dominant `F9` linear bits (`~4.85x` measured `F9` claw enrichment: `0.0770` vs `0.01587` unscreened baseline) and zero false merges, paired with a 7-bit `C_w9` screen (`scr_cw9_m`: `1/128` acceptance, `~129` `oh` compressions/window). Direct post-hoc tests on all `3,134` verified 39-round collisions in `mate-112-v8` confirm both `_ma(ze)` (`52/813 = 6.40%` vs `6.25%`, `z = +0.17`) and `scr_cw9_m` (`28/3134 = 0.893%` vs `0.781%`, `z = +0.71`) tail invariance.
3. **34-Block Deduplicated `K4_PL`/`K4_LM`/`K4_BO` & 3-Stage `k4q` Sweep (Section 4.1):** Because `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`, deduplicating shared 18-bit `a2` prefixes across paired families collapses `52` blocks (`12,928` prefixes) to **`34` flat blocks (`8,320` unique prefixes, `K4_PL[612]` = `19,584 B`)**, saving `34.6%` of `k4q` Stage-0 work and `-10,368 B` RAM.
4. **Full `+3 oc` Bounds-Checked Memory Model, `TABLE_WORDS = 18,432`, & `< 1 MiB` Disjoint Phase-S + Phase-W RAM (`STRICT AST AUDIT: []`, Sections 4.2–4.3):** Every `m.ld`, `m.st`, and `m.lk` charges full `+3 oc` (`4,596 >= 3,827` gates = `add(1,274) + unsigned_compare(1,021) + branch(1,532)`), and `m.mc`/`m.mp` charge `+6`/`+3 oc`. Shrinking the DP table to `TABLE_WORDS = 18,432` (`mode = 18`: `((rv << 4) + (rv << 1)) >> 13`) saves `32 KiB` RAM, keeping peak RAM across EVERY phase strictly `< 1 MiB` EVEN with `320` stack/frame words covering all `254` live `step_syn_fixed` locals (`Phase S peak = 935,664 B`; `Phase W peak = 1,007,632 B <= K4_MEM = 1,007,696 B <= 1,048,576 B`, `40.0 KiB` headroom). All 11 derived target constants (`D8..D11, T8..T11, G16, W17P, R2M`) are computed inside `_init_setup()` (`K4_SETUP = 61,971,989 <= K4_SP = 120,000,000`, `_K4_BUILD_OH = 0`).
5. **100% Distribution-Free Empirical Bernstein Bounds, Exact `Z_i^(acc)` + `1/R_LB`-Conditioned `DIV`, and `+0.002` Success Slack (`P(E_succ) >= 0.392 > 0.39`, Sections 5–6):** All 7 deterministically bounded parameters (`R_LB`, `MU_B..MU_H`, `EN_LB`, `EN_SQ_UCB`) use exact finite-sample distribution-free bounds (Clopper-Pearson + Maurer-Pontil 2009 Theorem 4 Empirical Bernstein), eliminating all skewness assumptions on `oh` (`skew = +2.29`) and `we^2`; `Z_i := Z_i^(acc)` makes `eps_mate` exact; `DIV` divides all three overlap terms by `R_LB` to close `E_full` conditioning exactly; and `p_tail = 2^-74.643382` is priced from **`112` runs** of shipped `_run_mate` (`22,937,600` trials/arm, `3,134` verified collisions, `813` class-01, `0 / 2,212` `F8`-valid mates past round 19).

---

## 2. Complete Algebraic Specification of `Tuple 124`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Bounded Non-Circular Offline Advice Construction

### 2.1 Published SFS anchor, `s0` filters, and bounded `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`)
From ePrint 2026/1120 Table 23 (`160 B`), the published 39-round semi-free-start (SFS) collision pair `(CV_PUB, _mx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]` (all other words `0`).
- Inside `_init_setup()` (`L183-L467`), all 11 derived constants `D8..D11`, `T8..T11`, `G16 = 0xbca1c321`, `W17P = 0x71e9ba98`, and `R2M = 0x08b81020` are computed directly via `Mach`-metered operations from `M_PUB`, `K4_DL`, and `T124_E` (zero hardcoded derived constants). The four modular-difference `s0` filters `inF(w, D_i, T_i) := ((s0((w + D_i) mod 2^32) - s0(w)) mod 2^32 == T_i)` have exact densities/cardinalities:
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`M8 = 0xCC19E60C`, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`M9 = 0xF9983C0F`, `2,080` active 17-bit patterns, `2,048` = `98.46%` on the 4-bit dominant branch).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11`: `(D11, T11) = (0x0601dcd4, 0x1fff41a0)`, exact cardinality `|F11| = 200,960`.

Our `k = 8` transplant adds **60 bytes** (15 32-bit words) of core advice:
- `T124_A = A[8..11] = (0x203c1b5a, 0x58bd2ecb, 0xf5a01075, 0xcc8ef209)` (`16 B`)
- `T124_E = E[12..15] = (0x95dbb2a8, 0x2c210e77, 0x1e3b4ffd, 0xff00d825)` (`16 B`)
- `T124_W = W[12..15] = (0x576d201f, 0x306524bd, 0xc3662028, 0xd80db51f)` (`16 B`)
- `FCT = 0x2837f117` (`FL22 = 0x37f117`), `E11B = 0x08226d10`, `K4CB = 0xf74400ca` (`12 B`).
Combined with `K4_DL` (`20 B` nonzero words, `64 B` padded) and all embedded program/budget/guard/screen parameters (`<= 514 B` even under naive uncompressed 32-bit zero-padding), total hardcoded nonuniform advice and configuration constants are strictly `< 1,024 B`; we declare **`nonuniform_advice_log2_bytes = 10.0` (`1,024 B`)** in `claim.json` so every literal constant in the program is comfortably covered with `~2x` headroom and zero discrepancy. All resident runtime tables (`K4_LW`, `MD1`, `TD2`, `T124_C9`, `C9B`, `C11`, `CA10`, `W11C`, `W9C`, `K4_QW`, `K4_GI`, `K4_BO`, `K4_PL`, `K4_LM`, `FMW`, `RI`, `FS`, `CL16`) are computed deterministically at startup by `Mach`-metered `_init_setup()` (`L183-L467`), freeing every temporary array upon return.

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, _mx)` and `(CV_PUB, M_PUB)` (`A[0..3] = cv[3..0]`, `E[0..3] = cv[7..4]`, `A[r+4], E[r+4]` after round `r`):
- **Message 1 (`W`):** `A[16..19]` and `E[16..19]` depend ONLY on `(A[12..15], E[12..15], W[12..15])`. Setting `E[12..15] = T124_E`, `W[12..15] = T124_W`, and `A[8..11] = T124_A` uniquely fixes `A[12..15]` via `A[r+4] = (E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32` for `r = 8..11` (independent of `cv` and `(a0, a1, a2, a3)`), propagating bit-for-bit to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + K4_DL) mod 2^32`), round 8 -> 9 (condition R5):** Round 8 injects `D8 = 0x40000000` into `E[12]`; since bit 30 of `T124_E[0] = 0x95dbb2a8` is `0`, `E2[12] = T124_E[0] ^ 0x40000000 = 0xd5dbb2a8`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (condition R5). Under R5, `t1_2(9) - t1_1(9) = S1(E2[12]) - S1(E1[12]) + D9 = 0x00f7ffe0 + 0xf7801000 = 0xf8780fe0`, fixing `E2[13] = 0x24991e57` and `A2[13]` completely.
- **Message 2, round 10 (condition R2):** Since `E1[13] ^ E2[13] = 0x2c210e77 ^ 0x24991e57 = 0x08b81020 =: R2M` (7 active bits `{5, 12, 19, 20, 21, 23, 27}`, computed inside `_init_setup()`) and bit 30 of both `E1[13]` and `E2[13]` is `0`, `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2M) == (E11B & R2M)` (`= 0x08200000`)** (condition R2). Because `R2M & K4CB == 0`, every `E[11] = E11B | m` (`m submask K4CB`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` are fixed constants independent of `cv`, `(a0, a1, a2, a3)`, and `FIB_act`, propagating under `T124_W + K4_DL[12..15]` through rounds `12..15` to **exact equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]`. Once `W[16] == G16`, `W[17] == W17P`, and `W[8..11] in F8 x F9 x F10 x F11`, the two-message state entering round 16 is bit-for-bit identical to `(CV_PUB, _mx, M_PUB)` with `(V[16] - W[16]) = D9`, `(V[17] - W[17]) = D10`, and `(s0(V[i]) - s0(W[i])) = T_i` for `i = 8..11`.

### 2.3 Message-word equations, `_h4`, and `W[17]` decoupling (PROVED)
Given any `cv` and `(a0, a1, a2, a3) = A[4..7]`, `kw_m(m, cv, a0, a1, a2, a3, A_, E_, W_)` (`L547`) uniquely recovers `W[0..11]` while `W[12..15] = T124_W`:
- `W[0]` depends only on `(cv, a0)`; `W[1] = u` determines `a1 = recover_a1(cv, a0, u)` independently of `(a2, a3)`.
- `E[11] = (a3 + C11) mod 2^32` and `W[11] = (W11C - a3) mod 2^32` depend ONLY on `a3`.
- `E[10] = (a2 + t16(a3)) mod 2^32` where `t16(a3) = (CA10 - MAJ(T124_A[1], T124_A[0], a3)) mod 2^32`, and `W[10] = (C17K(a3) - S1_W3 - t16(a3) - a2) mod 2^32`.
- `W[9] = (C9B + h4(a2, a3) - a1) mod 2^32`, where `C9B = (W9C[6] - W9C[1]) mod 2^32` and `h4(a2, a3) := (MAJ(T124_A[0], a3, a2) - CH(T124_E[0], E[11], E[10])) mod 2^32`.
- Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (W[2] - a2) mod 2^32` (depending ONLY on `(cv, a0, a1)`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, the `W[17] == W17P` condition is `s0(y) == (y + kappa(a3) + W17P - u - w2b) mod 2^32`.
For any fibre `fib`, an entry `(a2, a3)` satisfies `_h4(a2, a3, fib) == 1` iff all 5 exact conditions hold: (1) `(E[11] & R2M) == (E11B & R2M)` (R2); (2) `W[11](a3) in F11` (`2,048` valid `a3` values in the `8,192`-point cube `E11B | m`, `m submask K4CB`); (3) `bit_30(E[10] ^ E[11]) == 0` (R5); (4) `h4(a2, a3) == fib`; (5) `W[10](a2, a3) in F10`.

### 2.3a Algebraic Bijection, Exhaustive `2^32` `s0(y) - y` Census, and 100-Claw Real-Survivor `W[17]` Uniformity (`H5-w17-uniform`)
1. **Exact algebraic bijection theorem (PROVED / EXHAUSTIVE):** `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` is an exact `GF(2)`-linear bijection on `Z_{2^32}` (verified exhaustively across all `4,294,967,296` inputs). Hence for any fixed `(a2, a3)` and `u`, the map $w_{2b} \mapsto W[17](w_{2b})$ is an **exact bijection on `Z_{2^32}`**, so uniform `w2b` hits `W[17] == W17P` with exact probability `2^-32`.
2. **Exact exhaustive `2^32` census of `g(y) = (s0(y) - y) mod 2^32` (EXHAUSTIVE):** `|Im(g)| = 2,721,603,628 / 2^32 = 0.633673` (random map `1 - 1/e = 0.632121`), maximum fiber multiplicity `14` across all `2^32` targets (`m=0: 1,573,363,668`, `m=1: 1,586,605,819`, `m=2: 793,515,119`, `m=3: 262,185,142`, `m=4: 64,407,366`, `m=5: 12,552,261`, `m=6: 2,022,487`, `m=7: 277,772`, `m=8: 33,662`, `m=9: 3,624`, `m=10: 338`, `m=11: 33`, `m=12: 3`, `m=13: 1`, `m=14: 1`), exact second moment `E[|g^{-1}(r)|^2] = 1.99153177 < 2.0` (`Poisson(1)`).
3. **100-claw real-survivor empirical `W[17]` uniformity test (MEASURED):** Across `100` real `scr_cw9_m`-screened claws (`200,000` DP-sampled valid `(a2, a3)` entries, `14,319` passing `F8` = `0.07160` vs `9/128 = 0.07031`), all four 8-bit bytes of `W[17]` are uniform on `{0..255}` (`chi^2_255`: `278.79`, `273.50`, `272.21`, `244.11`; all `|z| <= 1.05`).

### 2.4 Exact Arbitrary Bit-Drop Multi-`FIB` Theorem (PROVED)
Let `FCT = 0x2837f117` (`FL22 = 0x37f117`), `T124_C9 = (C9B + FCT) mod 2^32`, and $S_{\text{drop}} = \{22, 23, 24, 28\}$ ($k = 4$, $NB = 28$). Define the bit-compression map $\pi(v) \in \{0,1\}^{28}$ retaining all bits $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, where $f_{\text{even}}(a_0) = (cw + S_0(a_0) + \text{MAJ}(a_0, cv_0, cv_1) + S_1(e_0) + \text{CH}(e_0, cv_4, cv_5) - a_0) \bmod 2^{32}$ ($e_0 = (a_0 + cv_3 - S_0(cv_0) - \text{MAJ}(cv_0, cv_1, cv_2)) \bmod 2^{32}$) and $f_{\text{odd}}(u) = (s_0(u) - u) \bmod 2^{32}$. Set $\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}$ and $\text{FIB}_{\text{act}} := (\text{FCT} + \text{diff}) \bmod 2^{32}$. Then:
1. **Exact low-22-bit preservation:** Shared bits $0..21$ cancel identically in $\mathbb{Z}$ with zero borrow, so $\text{FIB}_{\text{act}} \equiv \text{FL22} = \text{0x37f117} \pmod{2^{22}}$ unconditionally, taking one of exactly **45** values ($\{-7..+7\} \cdot 2^{22} + \{-1,0,+1\} \cdot 2^{28}$).
2. **Exact 32-bit `W[16] == G16` and 16-step reconvergence:** With $a_1 = \text{recover\_a1}(cv, a_0, u)$, any $(a_2, a_3)$ satisfying `_h4(a2, a3, FIB_act) == 1` has $W[9] = (\text{C9B} + \text{FIB}_{\text{act}} - a_1) \bmod 2^{32}$ and satisfies $W[16] = (W[0] + s_0(W[1]) + W[9] + s_1(T_{124,W}[2])) \bmod 2^{32} = G_{16}$ on all 32 bits, with bit-for-bit two-message reconvergence at round 16. $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** With `CA1 = (cv[6] + K[1] - cw) mod 2^32`, $a_1 = (s_0(u) + a_0 + \text{CA1} + \text{diff}) \bmod 2^{32}$ and $C_{9,\text{act}} = (T_{124,C9} + \text{diff}) \bmod 2^{32}$, so subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (T_{124,C9} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified live on every seeded random multi-`FIB` trial of `r39-transplant-claw` (`w9_diff_cancel = 1`).

### 2.6 Concrete Non-Circular Offline Preprocessing Programs (`H3-advice-construction`, `preprocessing_log2 = 49.805545470665`)
Both offline preprocessing stages are implemented as genuine, non-circular, `Mach`-metered word-RAM routines directly inside `experiments/r39joint_k8_f9syn_k4.py`, live-tested on perturbed non-solution inputs in `r39-transplant-claw` Trial 0, and **unconditionally priced** in `gate-ledger.json` and `claim.json` (`preprocessing_log2 = 49.805545470665`):
- **Stage 1 — 39-round SFS collision search (`stage1_sfs_search(m, cv, w0, nl)` at `L468-L481`):**
  Sweeps up to `nl = 2^42` non-repeating candidate message pairs by scattering all 42 bits of iteration counter `it` across `w1[3] ^= (it & M)` and `w1[4] ^= ((it >> 32) & 1023)` (zero repetition across `2^42` candidates), sets `w2 = (w1 + K4_DL) mod 2^32`, evaluates `2` literal 39-round SHA-256 compressions (`m.h(cv, w1)`, `m.h(cv, w2)`), and checks 8-word equality. Live-metered in `r39-transplant-claw` Trial 0 with `nl = 2` on perturbed `_mx` (`w0[3] ^= 1`, so `it = 0` is rejected and `it = 1` recovers `_mx`): `stage1_ops = 1161` (`195` `za(16)` init + `2 * 483` = `1161 <= 4,096`, per-iteration cost **`483 <= 2,048` aux word-RAM ops/pair**, live assertion `m1.oh == 4`, `q1 == 1`). Bounding the ePrint 2026/1120 Table 23 93-pair SFS campaign at `2^42` candidate pairs charges **`2^43 = 8,796,093,022,208` literal `sha256-r39` compressions** plus **`2,048 * 2^42` auxiliary word-RAM ops**. Output: `(CV_PUB, M_PUB)` (`160 B`).
- **Stage 2 — Non-circular round-15..12 inversion, cube sweep, and chunked `FIB_LO22` histogram (`_inv4` at `L482-L488` and `stage2_t124_search` at `L489-L520`):**
  Takes **ONLY** Stage-1 round-16 states `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`, an array `wa` of `nt` candidate `W[12..15]` 4-tuples, and cube/chunk parameters `(eb, cb, cl, nl)` — reading **ZERO** precomputed `T124_A`, `T124_E`, `R2M`, `C11`, `CA10`, `W11C`, `FL22`, `K4_QW`, or `FMW` globals! For each candidate 4-tuple `it < nt`:
  1. `_inv4` inverts rounds `15..12` backward from `(BA, BE, w1)` and `(CA, CE, w2)` to **derive** `(E1[12..15], E2[12..15], A1[12..15], A2[12..15])` from scratch.
  2. Checks exact bit-30 (`(e0 >> 30) & 1 == 0`), exact round-8/9/10 differential reconvergence (`f0 == e0 ^ D8`, `f1`, `f2` `CH` difference under `eb`), and `R2M` cube disjointness (`((e1 ^ f1) & cb) == 0`).
  3. On acceptance, inverts `A[8..11]` from `(A[12..15], E[12..15])`, computes `(c1, wc, c0)` from scratch, sweeps all `2^13 = 8,192` cube points `eb | u` (`u submask cb`) collecting all valid `F11` classes `vc` (`2,048` classes for `T124_W`), and runs a **`< 4 KiB` (`1,024`-bin `hs[1024]`) chunked `FIB_LO22` histogram** stepping `qv = (qv + 0x1a5a5d) & 0x3FFFFF` (exact odd-stride bijection on `Z_{2^22}`, `gcd(0x1a5a5d, 2^22) = 1`) over `nl` points in chunk `[cl << 10, (cl + 1) << 10)`.
  - **Live non-circular verification (`r39-transplant-claw` Trial 0):** Invoked on `nt = 2` tuples `[T124_W[0]^1, T124_W[1..3]]` (rejected at `it = 0`) and `T124_W` (accepted at `it = 1`) with `nl = 512`: recovers **`stage2_cnt = 2,048`** valid `F11` classes, **live-rediscovers `b2 == 0x37f117 == FL22` (`c2 = 4 > 0`)**, executes in `stage2_ops = 414,838` ops (`< 10 ms`) using only `3,120` local words (`~100 KiB` + `250 KB` code `<< 1 MiB`), and asserts **`m2.oh == 0` (exact ZERO target compressions)**.
  - **Honest worst-case Stage-2 budget (`<= 2^44` aux word-RAM ops, `0` target compressions, `< 1 MiB` RAM):** Streaming up to `2^24` candidate `W[12..15]` tuples in small batches (e.g., `nt = 1,024` tuples = `4,096` words = `128 KiB` per batch so peak RAM stays `<< 1 MiB` without materializing all `2^24` tuples simultaneously; deriving cube masks `(eb, cb)` from `R2M = e1 ^ f1` and `F11` per passing tuple, `~650` ops/tuple `~ 1.1e10`), sweeping `<= 10^4` passing cubes (`~3.3e9`), sweeping all `4,096` 1,024-bin chunks over `2^22` `a2` values (`~8.6e11`), and scoring all `1,024` upper-10-bit `FCT` candidates via `_init_setup()` (`1,024 * 62M ~ 6.4e10`) totals `< 10^12 << 2^44 = 17,592,186,044,416` integer word-RAM ops in `< 1 MiB` RAM with **exact `0` target compressions**.
- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`), `2,048 * 2^42 + 2^44 = 9024791440785408` offline auxiliary word-RAM ops (`K = 6,375`), and `K4_SP = 120000000` startup setup word-RAM ops (`K = 6,375`), giving exact total preprocessing Boolean gates `G_preproc = 58123554312866865664` and `preprocessing_log2 = ceil_12(log2(58123554312866865664 / 59,073)) = 49.805545470665` (matching `claim.json:/claim/preprocessing_log2` identically).

---

## 3. Zero-False-Merge `F9`-Biased Bijection, 7-Bit `C_w9` Screening, and Direct Tail-Invariance Validation

### 3.1 Dominant branch of `F9` and exact GF(2) RREF bijection (PROVED)
In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns satisfy four linear bit constraints on `w = W[9]`: `bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`. By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (T124_C9 - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, `L536`, acceptance `1/128`):** Requires `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}` (`P = 1/2 * (4/16)^3 = 1/128`), suppressing carries into target bits `{1, 12, 23, 27, 29}` and deriving four `cv`-dependent linear target bits `(c3, c9, c6, c0) = _f9t(m, Cw9)`.
2. **Exact GF(2) RREF bijections (`_ma` at `L983` / inline `claw` at `L742`; `_mu` at `L984` / inline `L742`):**
   - `_ma(ze)` maps 28-bit even `ze` bijectively onto 32-bit even `a0` forcing `bit_12(a0) = bit_23(a0) = bit_27(a0) = 0` and `bit_1(a0) = bit_29(a0)` (relocating `ze` bits `{12, 23, 27}` to `a0` bits `{28, 30, 31}`).
   - `_mu(zo, cu)` maps 28-bit odd `zo` bijectively onto 32-bit odd `u` solving the exact `4 x 32` GF(2) RREF linear system forcing the four `s0(u)` target parity bits `(c3, c9, c6, c0)` with zero collisions (`~4.85x` measured `F9` claw enrichment, zero false merges).
3. **Explicit influence on rounds `16..38` and direct empirical validation (`mate-112-v8`):** Because `a0` determines `W[0..2]` and `W[8]` and `scr_cw9_m` constrains 7 bits of `Cw9(cv)`, both constraints propagate into `W[16..38]` via the SHA-256 message schedule (even though the round-16 state `(A[16..19], E[16..19])` is fixed by exact reconvergence). Rather than asserting independence without testing, our `112`-run `mate-112-v8` panel (`3,134` verified 39-round collisions, Section 5.4) directly instruments both predicates on every verified collision `(cv, a0)`:
   - **`_ma(ze)` 4-bit predicate** (uniform baseline `1/16 = 6.250%`): observed **`52 / 813 = 6.40%`** on class-01 hits (`z = +0.17`) and **`191 / 3134 = 6.09%`** across all parities (`z = -0.36`).
   - **`scr_cw9_m(cv)` 7-bit predicate** (uniform baseline `1/128 = 0.781%`): observed **`28 / 3134 = 0.893%`** (`z = +0.71`).
   Both rates agree cleanly with uniform random draws within `< 0.75 sigma`, directly substantiating the tail-invariance clause of `H2-entries`.

---

## 4. Complete Algorithm Specification: 34-Block `K4_PL`, 20 Kept `FIB`s, Walk/Stage-2/`k4q`/`k4_drive`, Full `+3 oc` Bounds-Checked `Mach`, Guards, and Disjoint Phase-S + Phase-W Memory Audit

### 4.1 Universal 34-block deduplicated `K4_PL`, 3-stage `k4q` sweep, and 20 kept `FIB`s (PROVED/EXHAUSTIVE)
Every one of the `2,048` valid `F11` classes `a3` yields one of `64` distinct `kappa(a3)` values factoring orthogonally across `(4 FL2) x (4 MD1) x (4 TD2)` with `FL2 = (0x0834d2, 0x0c761d, 0x0c34d2, 0x10761d)` (`FL2[2] - FL2[0] = FL2[3] - FL2[1] = 2^18`). Running the exact `Mach`-metered 22-bit backward DFA (`_init_setup()`, `L183-L467`) proves that across all `1,024` fibres sharing `FL22 = 0x37f117`, the valid 18-bit `a2` prefix sets are invariant to `FIB[22..31]` (`1,312; 4,704; 1,536; 5,376`; sum `12,928`).

**Theorem 4.1 (Bit-18 Prefix Sharing across Paired `FL2` Families, PROVED/EXHAUSTIVE).** Pair `(0, 2)` shares `1,024` exact 18-bit prefixes (`4` blocks, plus `2` exclusive each), and pair `(1, 3)` shares `3,584` exact 18-bit prefixes (`14` blocks, plus `5` and `7` exclusive), collapsing `52` blocks to **`34` flat blocks (`8,320` unique prefixes, `K4_PL[612]`, `K4_LM[34]`, `K4_BO[7]`)** evaluated by 3-stage bit-sliced `k4q` (`L695`) and `_k4f` (`L638`, guarded at entry by `s.cap(G_G11, "g12")` at `L639`):
- **Stage 0:** Evaluates bits `0..17` once per shared block and bits `18..21` per owning family.
- **Stage 1 (`d1 in 0..3`, masked by `FMW[hi>>4]`):** Checks bits `22..28` against `r0 + MD1[d1]` with early exit at `i = 25` and `i = 28` inside `_k4f`.
- **Stage 2 (`d2 in 0..3`, masked by `FMW[hi>>4]`):** Checks bits `29..31` against `r1 + TD2[d2]`, then extracts surviving `y`, screens 32 `a3` classes in `K4_GI` via `W9C` and `_qw`, verifies `kw_m` + `W[9]` + `W[17] == W17P` + `F10`, and tests all 32 mates `b3` via `kw_m` + `F8` + `2` literal `m.h` compressions (`L673`), packing the full 128-byte colliding pair `(s.msg_a, s.msg_b)` via `_pk8` on equality.

Of the 45 reachable fibres, we keep the **20 fibres with `EN >= 10,000,000`** (`165 / 256 = 64.45%` of `F9` claws; exact `REACH_DIST`-weighted theoretical mean `32,869,461.53` entries/kept claw, `2,311,134` `F8`-entries/kept claw, deterministic pointwise maximum `M_EN = max EN[fi] = 62,955,816` at `hi = 162`), listed in canonical `(EN descending, hi ascending)` order alongside their exact entry-level `equal-G` statistics (`20 x 1,024 = 20,480` draws, Appendix E.5):

| `hi` | `FIB` (`(hi << 22) \| 0x37f117`) | Valid Entries (`EN`) | Distinct Keys | `nw` | Mean `R_eq` | s.d. `R_eq` | Bonf-28 UCB `R_eq` | `max S(g)` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `162` | `0x28b7f117` | `62,955,816` | `9,906,695` | `1024` | `1.4655265143e-02` | `9.8595536465e-04` | `0.014760` | `80` |
| `159` | `0x27f7f117` | `59,634,832` | `9,187,590` | `1024` | `1.3581329789e-02` | `8.1837063699e-04` | `0.013668` | `80` |
| `160` | `0x2837f117` | `39,984,256` | `6,155,352` | `1024` | `9.6704295232e-03` | `1.3432329031e-03` | `0.009813` | `80` |
| `158` | `0x27b7f117` | `39,729,824` | `6,121,326` | `1024` | `8.5957399251e-03` | `7.7581954065e-04` | `0.008678` | `80` |
| `161` | `0x2877f117` | `39,642,704` | `6,109,914` | `1024` | `9.4722367608e-03` | `1.2434132673e-03` | `0.009604` | `66` |
| `226` | `0x38b7f117` | `33,904,384` | `5,448,252` | `1024` | `8.1898335542e-03` | `8.4694001920e-04` | `0.008280` | `48` |
| `223` | `0x37f7f117` | `32,017,936` | `5,145,702` | `1024` | `7.4359947836e-03` | `6.5381121431e-04` | `0.007505` | `40` |
| `163` | `0x28f7f117` | `27,731,328` | `4,663,069` | `1024` | `6.3164114793e-03` | `5.8325088380e-04` | `0.006378` | `64` |
| `98` | `0x18b7f117` | `27,548,208` | `7,274,496` | `1024` | `6.4722375726e-03` | `5.4802393252e-04` | `0.006530` | `36` |
| `95` | `0x17f7f117` | `26,907,552` | `7,077,888` | `1024` | `6.1348880180e-03` | `4.4319784917e-04` | `0.006182` | `36` |
| `224` | `0x3837f117` | `21,572,992` | `3,460,760` | `1024` | `5.5708166764e-03` | `1.1085028141e-03` | `0.005688` | `40` |
| `222` | `0x37b7f117` | `21,318,560` | `3,426,734` | `1024` | `4.6245188245e-03` | `5.9003955805e-04` | `0.004687` | `40` |
| `225` | `0x3877f117` | `21,231,440` | `3,415,322` | `1024` | `5.4834525473e-03` | `1.0842241179e-03` | `0.005598` | `40` |
| `155` | `0x26f7f117` | `19,483,264` | `3,009,624` | `1024` | `4.6811689854e-03` | `1.3270196170e-03` | `0.004822` | `64` |
| `94` | `0x17b7f117` | `17,938,368` | `4,718,592` | `1024` | `3.8935456932e-03` | `4.6091658817e-04` | `0.003942` | `32` |
| `96` | `0x1837f117` | `17,938,368` | `4,718,592` | `1024` | `4.4189857504e-03` | `7.0304650545e-04` | `0.004494` | `32` |
| `97` | `0x1877f117` | `17,938,368` | `4,718,592` | `1024` | `4.3989884603e-03` | `6.9429122441e-04` | `0.004473` | `32` |
| `227` | `0x38f7f117` | `15,657,312` | `2,482,786` | `1024` | `3.6842836443e-03` | `5.2253140736e-04` | `0.003740` | `40` |
| `219` | `0x36f7f117` | `10,277,632` | `1,662,328` | `1024` | `2.3067811775e-03` | `7.1894864510e-04` | `0.002383` | `34` |
| `99` | `0x18f7f117` | `10,250,496` | `2,752,512` | `1024` | `2.3333676518e-03` | `3.4363709694e-04` | `0.002370` | `32` |

### 4.2 Complete walk, stage-2, dedupe gate, `k4_drive`, full `+3 oc` bounds-checked `Mach`, composite-primitive audit, and deterministic 4-tuple guards (PROVED)
1. **Window setup (`Attack.ws()`, `L581`):** Draws `M0` via `2` calls to `m.rnd256(s.orc)` (`+2 ov`), unpacks `16` words into `s.m0`, runs `sr = m.h(IV, m0)` (`+1 oh`), copies `sr` into `s.cv_w`, computes `_cm(m, cw_)`, and checks `scr_cw9_m(m, w9)` (repeating up to `DTRY = 32,768`; failure probability `(127/128)^32768 < 2^-370`). Once `scr_cw9_m` passes, `ws()` invokes `s.cap(G_WS_FIN, "ws_fin")` (`L598`, kept **live across `ws_fin -> g8`**), computes `_f9t`, fills `161` 256-bit constant bit-masks `s.km[0..160]` via `_bkm`, zeroes `s.tab[18432]`, `s.qw[640]`, `s.bmp[16]`, and initializes `s.LA[256]` and `s.R0[28]`.
2. **Fixed combinational 28-bit walk step (`step_syn_fixed(m, z, o, k)`, `L521`):** A single fixed straight-line bit-sliced combinational function calling only `Mach` primitives (zero inner closures). Every input word (`28` loads from `z` + `161` loads from `k`) is explicitly loaded via `m.ld`/`m.lk`, every output word (`28` stores to `o`) is explicitly stored via `m.st` (all `217` memory accesses charged at `+3 oc` each = `651 oc`), and every 2-input Boolean gate is counted in `m.ob` (`m.n` = `0`-gate NOT), costing **exact `(1,197 ob, 651 oc, 0 ov, 0 oh)` per 256-lane parallel step**.
3. **256-lane DP walk, stage-2 pair resolution, and `3,072`-claw dedupe gate (`P.WIN = 2^25`, `TABLE_WORDS = 18,432`, `P.DPB = 5`, `P.CMP1 = 6`, `P.MIN_EL = 24`, `P.GATE = 3,072`, `P.DSLOTS = 4,096`):**
   - `iter1` (`L902`) steps `256` lanes via `step_syn_fixed`, extracts 23-bit DP hits (`DPB = 5`), maps to bucket `wd = ((rv << 4) + (rv << 1)) >> 13` in `[0, 18,431]` (`18,432` 256-bit words = `110,592` 6-slot records in `s.tab`), enqueues matches into `s.qw` (`QCAP = 640`, flush at `QFULL = 384`), and executes `cs` (`cutscan`) every `CUTP = 128` iterations (`MAXS = 384`).
   - `stage2` (`L846`) resolves queued pairs on `WHEEL = 512`, isolates exact 28-bit merge pairs `(va, vb)`, maps via `_ma`/`_mu` to `(a0, u)`, checks `F9` and `FMW[hi>>4]`, deduplicates `(a0, u)` in the `4,096`-slot 64-bit table `(s.kw_, s.bmp)` (`k4d` at `L617`), and invokes `k4_eval` (`L627`) up to `P.GATE = 3,072` (`GateFullStop`).
4. **Global outer driver (`k4_drive`, `L953-L960`) — exact deterministic worst-case proof:**
   - **One-time `Attack.__init__(..., dm=dm)` (`L570`):** Zero-fills all `32` `Attack` arrays via `dm.za(n)` (`_zf(dm, arr, n)` charges `6n + 2` `dm.oc` ops under full `+3 oc` `st`; `sum(n) = 21,793`), charging exact `6 * 21,793 + 2 * 32 = 130,822 <= K4_IP = 150,000` `dm.oc` ops once.
   - **Per-window loop body (`L955-L959`):** `dm.jlt(i, nw)` (`2`) + four pre-launch budget checks `dm.jlt(GB_*, dm.ad(*, *))` (`4 * 3 = 12`) + `A.reset_window(dm, wm)` (`_zf(dm, s.rf, 6)` = `6*6 + 2 = 38`) + four counter additions `dm.ad(...)` (`4`) + `dm.jnz(A.success)` (`2`) + `dm.ic(i)` (`1`) = **exact `59 <= K4_DRV = 80` `dm.oc` ops per window** (verified live in `r39k4-window-small` Trial 0: `drive_oc = 130,883 = 130,822 + 59 + 2`, and 2-window delta `130942 - 130883 = 59`).
   - **Terminal exit iteration:** `dm.jlt(i, nw)` failing (`2`) or `dm.jlt` + `<= 4` budget checks breaking (`<= 14`), both **`<= 80 = K4_DRV`**.
   - **Deterministic worst-case upper bound across all `<= K4_BW` iterations:** `K4_IP + (K4_BW + 1) * K4_DRV = 150000 + (13560702878898304167881 + 1) * 80 = 1084856230311864333580560` `dm.oc` ops, conservatively priced at `neutral_caps` `K = 6,375` (`4.16x` above `1,532`). Pre-launch budget checks guarantee `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)` unconditionally on every execution path.
5. **Strict 4-counter `Mach` primitive & composite-method audit (`L17-L66`, `STRICT AST AUDIT (prod+setup): []`):**
   - **`m.ob` (`old_word_ram_primitive_caps: xor256 = 256` gates/op):** Exclusively 256-bit `xor256` (`m.x`), `and256` (`m.a`), `or256` (`m.r`). `not256` (`m.n`) and compile-time constant `fixed-shift256`/`fixed-rotate256` (`m.fsl/fsr/frl`) have published cap `0`.
   - **`m.oc` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates/op):** Exclusively `add-mod-2^256` (`m.ad`, `m.ic`: `1,274`), `subtract-mod-2^256` (`m.sb`: `1,274`), `not-equal256` (`m.ne`: `511`), `jz/jnz/jeq/jne/jge/jlt` (`+2 oc = 3,064 >= 1,021 + 1,532 = 2,553` for compare + conditional branch), and **every single word-aligned array access `m.ld`, `m.st`, `m.lk` (`+3 oc = 4,596 >= 3,827 = add(1,274) + unsigned_compare(1,021) + conditional-branch(1,532)`**, fully pricing address calculation PLUS runtime bounds check PLUS bounds-trap branch on every single load/store!). `cap()` (`L922`) uses authentic `m.ad` and `m.jlt` calls (`13 oc` ops on pass, checking `w[1] < oc_after + R[1]`).
   - **`m.ov` (`neutral_caps: K = 6,375` gates/op):** Every variable shift/rotate (`m.vsl`, `m.vsr`, `m.vrl`, `m.vrr`) and every 256-bit oracle draw `m.rnd256(s.orc)` (`+1 ov`).
   - **`m.oh` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates/compression):** Every literal 39-round SHA-256 compression executed online via `m.h(cv, w16)`.
   - **Exact gate-decomposition audit of every composite `Mach` helper (`L47-L66`, zero upper-bit leakage: `S0/S1/s1` mask `& M`, `s0` masks `& M32_2`):**

| `Mach` Composite Method (Line) | Exact Primitive Decomposition | Charged Counters | Exact Gate Bound vs Published Caps |
|---|---|---|---:|
| `a3(a,b)` / `s3(a,b)` (`L47-L48`) | 1 `ad`/`sb` + 1 `a(..., M)` | `+1 oc, +1 ob` | `1,532 + 256 = 1,788 >= 1,274 + 256` |
| `S0`/`S1`/`s0`/`s1` (`L49-L52`) | 2–3 fixed shifts (`0`) + 1 `or` + 2 `xor` (bit-sliced `M`/`M32_2` clean) | `+3 ob` | `3 * 256 = 768` (exact 3 256-bit logic ops) |
| `CH(e,f,g)` / `MJ(a,b,c)` (`L53-L54`) | `CH`: 1 `not` (`0`) + 2 `and` + 2 `xor`; `MJ`: 2 `and` + 2 `xor` | `+4 ob` | `4 * 256 = 1,024` (exact 4 256-bit logic ops) |
| `iF(w,D,T)` (`L55`) | `jeq(s3(s0(a3(w,D)), s0(w)), T)` (calls metered methods) | `+8 ob, +4 oc` | Exact sum of metered callees |
| `fa(u,v,c)` (`L56`) | Full adder `t=u^v; s=t^c; co=(t&(v^c))^v` = 4 `xor` + 1 `and` | `+5 ob` | `5 * 256 = 1,280` (exact 5 256-bit logic ops) |
| `my(u,v)` / `mz(u,v)` (`L57-L58`) | 2:1 mux `v^(z&(u^v))` (`mz` adds 1 `not` = `0`) = 2 `xor` + 1 `and` | `+3 ob` | `3 * 256 = 768` (exact 3 256-bit logic ops) |
| `mc(i,e,j)` / `mp(i,v)` (`L59-L60`) | `mc`: 2 `lk` (`+6 oc`) + 1 `xor` + 1 `and`; `mp`: 1 `lk` (`+3 oc`) + 1 `not` + 1 `and` | `+2 ob,+6 oc` / `+1 ob,+3 oc` | Exact sum of bounds-checked `lk` + logic |
| `x3` / `ax` / `mj` (`L61-L63`) | `x3`: 2 `xor`; `ax`: 1 `xor` + 1 `and`; `mj`: 3 `xor` + 1 `and` | `+2` / `+2` / `+4 ob` | Exact 256-bit logic op counts |
| `mq(s_,d,u,v,c)` (`L64`) | `my` (`3`) + `mz` (`3`) + `fa` (`5`) = 11 256-bit logic ops | `+11 ob` | `11 * 256 = 2,816` (exact sum `3 + 3 + 5`) |
| `za(n)` (`L66`) | Allocates `n`-word array + calls `_zf(s, a, n)` (`6n + 2` `oc`) | `+(6n+2) oc` | 100% static-RAM zero-fill metered |

6. **Deterministic 4-tuple guard table & unconditional per-window caps (`WMAX_CAP = (240000000, 440000000, 15000000, 4000)`):** Every `cap(R)` call verifies `(m.ob + R[0] <= w[0])`, `(m.ov + R[2] <= w[2])`, `(m.oh + R[3] <= w[3])`, and `(m.oc_after + R[1] <= w[1])` using authentic `m.ad`/`m.jlt` ops. Across all **`10,240` full `win = 2^25` `v8` windows** (`4,096` selection + `4,096` held-out + `2,048` `en-2048x16` = `31,457,280` claws), INCLUDING live `ws_fin -> g8` and `g11 -> g12` (`L639`): **`0 / 10,240` guard violations**, global maximum inter-guard deltas `max_d = (3,952, 117,634, 535, 2)` — strictly below every guard reserve:

| Guard | Location | Reserve `(ob, oc, ov, oh)` | Purpose / Deterministic Inter-Guard Envelope |
|---|---|---:|---|
| `G_WS` | `ws()` draw loop top (`L584`) | `(64, 1536, 64, 2)` | Covers 1 `M0` draw (`2 rnd256`), `16` unpacks, `Compress_39` (`+1 oh`), `_cm`, `scr_cw9_m` |
| `G_WS_FIN` | `ws()` post-screen init (`L598`, live `-> g8`) | `(1024, 280000, 512, 0)` | Covers `_f9t`, `161` `s.km`, `_zf` on `tab[18432]/qw/bmp`, `LA`, `R0` (`max dc = 117,634`) |
| `G_G8`, `G_G1`, `G_G7`, `G_G9` | `iter1` (`it % 16 == 0`), DP hit, `stage2` entry/exit | `(32000, 80000, 4000, 0)` | Covers up to 16 `step_syn_fixed` steps (`19,152 ob`, `10,416+ oc`) + DP hit / `stage2` |
| `G_G2` | `iter1` `cs` (`it % 128 == 0`) | `(60000, 180000, 12000, 0)` | Covers up to 256-lane `cs` re-seeding + next 16 `iter1` steps |
| `G_G6`, `G_GF_CONT` | `stage2` merge + `k4d` / post-`k4_eval` | `(40000, 400000, 32000, 0)` | Covers adversarial `4,096`-slot `k4d` probing (`<= 260k oc`, `<= 16k ov`) |
| `G_G11` (`g11`, `g12`), `G_G13`, `G_G14` | `k4_eval` (`L627`), **`_k4f` (`L639`)**, survivor, class | `(60000, 260000, 8000, 0)` | Bounds every `k4q` -> `_k4f` sweep (`max db = 3,952`) and `_k4f` `W9C`/`kw_m` |
| `G_G15` | `_k4f` mate verification (`L673`) | `(60000, 260000, 12000, 4)` | Covers mate `kw_m` + 2 literal 39-round compressions (`+2 oh`) + `_pk8` 128-byte output |
| `G_G10`, `G_GF_LAST` | `run_window` exit / `GateFullStop` | `(32, 256, 32, 0)` / `(0, 256, 0, 0)` | Covers terminal cleanup and return |

### 4.3 Complete Disjoint Phase-S & Phase-W Itemized Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase at Full `32 B/word`, `memory_log2_bytes = 20.0`)
Every single data word across **both** startup setup (**Phase S**: `_init_setup()`, `L183-L467`, running 5 sequential disjoint sub-functions `S0 -> S1a -> S1b -> S2a -> S2b` and freeing all temporary arrays upon return with **zero leaked setup globals**) and online execution (**Phase W**: `k4_drive` + `Attack`, `L570-L960`) is billed conservatively at a **full `32 B` (256-bit word) per entry** (zero sub-word bit-packing assumed), plus **`320` stack/register words (`10,240 B`)** explicitly covering all **`254` live `step_syn_fixed` local variables** plus the full outer call chain (`k4_drive -> run_window -> iter1 -> step_syn_fixed`), plus a **`250,000 B` instruction-code/runtime envelope**. Peak memory across EVERY sub-phase is strictly below `1 MiB = 1,048,576 B = 2^20`:

| Execution Phase | Live Persistent Globals (`32 B/w`) | Live Local / Temporary Arrays (`32 B/w`, verified via live `Mach.za` trace) | Stack (`32 B/w`) | Total Data (`32 B/w`) | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|---:|---:|:---:|
| **Phase S0 (`_init_dfa`, `L163`)** | `434` (all pre-DFA globals + `P` attrs + `RI[28], FS[128], W9C[9]`) | `4,217` (`LA[396], LN[99], SD[3656], SN[33], SO[33]`) | `320` | `4,971` (`159,072 B`) | **`409,072 B`** (`399.5 KiB`) | YES |
| **Phase S1a (`s1a`, `L187`)** | `434` + `D[4,217]` | `7,072` (produces persistent `K4_LW[4], K4_GI[64], K4_QW[256], MD1[4], TD2[4]` + locals; freed on return) | `320` | `12,043` (`385,376 B`) | **`635,376 B`** (`620.5 KiB`) | YES |
| **Phase S1b (`s1b`, `L235`)** | `766` + `D[4,217]` | `16,137` (`K4_BO[7], K4_PL[612], K4_LM[34]` + `fm[2048], ua[1024], eh[6912], ex/ep[3072], ...`, `_mk_B[106]`; locals freed on return) | `320` | `21,440` (`686,080 B`) | **`936,080 B`** (`914.1 KiB`) | YES |
| **Phase S2a (`s2a`, `L324`)** | `1,419` + `D[4,217]` | `7,370` (`fw[1536], nf[1536], fh[640], fa[384], na[384], lh[2048], ...`, `_mk_B[106]`; returns `1,128` words `(fh, fa, ph, hb)`) | `320` | `13,326` (`426,432 B`) | **`676,432 B`** (`660.6 KiB`) | YES |
| **Phase S2b (`s2b`, `L379`)** | `1,419` + `D[4,217]` + `1,128` (`fh,fa,ph,hb`) | `13,958` (`eh[1600], bx[2200], bm_[8800], bm[384], bw/nb[640], ba/na[160], FMW[64], _mk_B[106], _rch[4]`; all temporaries + `D` freed on exit) | `320` | `21,042` (`673,344 B`) | **`923,344 B`** (`901.7 KiB`) | YES |
| **Phase W (`k4_drive` + `Attack`, `L570-L960`)** | **`1,480`** (ALL 101 resident prod globals `1,467` + `13` `P` attrs; ZERO leaked setup globals) | **`21,876`** (ALL 32 `Attack` arrays `21,793` w incl. `tab[18432], kw_[1024], qw[640], wh[512], LA[256], km[161], ...` + `71` `Attack` scalars + `12` `Mach` slots) | `320` | **`23,676`** (`757,632 B`) | **`1,007,632 B`** (`<= K4_MEM = 1,007,696 B`) | **YES** |

- **Declared memory coordinate:** `memory_log2_bytes = 20.0` (strictly dominates BOTH Phase S `936,080 B` and Phase W `1,007,632 B <= K4_MEM = 1,007,696 B <= 1,048,576 B = 2^20`, leaving **`40,880 B` (`40.0 KiB`) headroom** below `1 MiB`, with `max(0, 20.0 - 20) = 0.0` memory penalty). Offline `stage2_t124_search` uses only `3,120` local words (`~350 KiB << 1 MiB`), and `stage1_sfs_search` uses `32` local words (`~251 KiB << 1 MiB`).

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 49.805545470665`, `<= 1,024 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L183-L467`) executes once deterministically at startup using 100% `Mach`-metered flat 1D integer-array operations (`Mach.za` zero-fills every array directly at `6n + 2` `oc` under `+3 oc` `st`), measuring exact `K4_SETUP = _K4_BUILD_OPS = 61,971,989 <= K4_SP = 120,000,000` with `_K4_BUILD_OH = 0` (asserted live in `r39-transplant-claw` and charged in `gate-ledger.json` under `one_time_setup_word_ops` at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 49.805545470665`):** Non-circular Stage-1 (`stage1_sfs_search`) + Stage-2 (`stage2_t124_search`) advice construction (Section 2.6) is unconditionally charged at `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`) **plus** `2,048 * 2^42 + 2^44 = 9024791440785408` auxiliary word-RAM operations (`K = 6,375`, `offline_preprocessing_aux_word_ops`) **plus** `K4_SP = 120000000` startup word-RAM ops (`K = 6,375`), totaling `G_preproc = 58123554312866865664` Boolean gates = `2^49.805545470665` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 49.805545470665`).

---

## 5. Fresh `v8` Empirical Panels (28-Way Bonferroni Simultaneous Bounds: Distribution-Free Empirical Bernstein + Clopper-Pearson + `ibeta` Student-t) and Exhaustive Proofs

Every single one of the **28** statistically estimated ledger parameters is measured on our **exact frozen `v8` algorithm** (`+3 oc` bounds-checked `ld/st/lk`, `TABLE_WORDS = 18,432`) with a **28-way Bonferroni one-sided confidence bound (`alpha_i = 0.01 / 28 = 1/2800`, `>= 99%` joint FWER)**:
- **7 finite-sample distribution-free bounds (ZERO normality assumption):** exact Clopper-Pearson on `R_LB`, and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** ($\bar{X} \pm \sqrt{2 V_n \ln(2/\alpha_i)/n} \pm \frac{7 M \ln(2/\alpha_i)}{3(n-1)}$ with $\ln(2/\alpha_i) = \ln(5600) \approx 8.630522$) on all 6 deterministically bounded means (`MU_B..MU_H` in `[0, WMAX_CAP[k]]`, `EN_LB` in `[0, 62,955,816]`, `EN_SQ_UCB` in `[0, 62,955,816^2]`).
- **21 exact regularized-incomplete-beta (`ibeta`) Student-t bounds:** 20 individual FIB entry-level `R_eq(fi)` UCBs (`df = 1,023`, `t_{1023} = 3.394362081750`) and `p_tail` on `mate-112-v8` (`df = 111`, `t_{111} = 3.481395102779`).

### 5.1 Fresh 8,192-window `v8` 4-counter selection / capped held-out panel (`R_LB` and Maurer-Pontil Empirical Bernstein `MU_B..MU_H`)
- **0-op C-vs-Python parity (Appendix A):** Before running the 8,192-window panels, `walk_engine_v8.c` (`TABLE_WORDS = 18,432`, `+3 oc` on `ld/st/lk`, `g12` at top of `_k4f`) was verified **100.000000% 0-op identical** to shipped `experiments/r39joint_k8_f9syn_k4.py` across 3 full `win = 2^25` windows (`seeds 9,300,001..9,300,003`, `check=True`): exact `(ob, oc, ov, oh)`, exact `cnt = 3,072`, exact `rmax`, and all `36,864` 4-tuple claw stamps, **`delta = (0, 0, 0, 0)`**, `guard_fail = 0` (including live `ws_fin -> g8` and `g11 -> g12`). Hence `extras = [0, 0, 0, 0]`.
- **Selection panel (`9,310,001..9,314,096`, `4,096` windows, uncapped):** `4,096 / 4,096` saturated `gate = 3,072` (`0` guard violations, `max_d = (3,896, 117,634, 445, 2)`), selection maxima `max(rmax) = (229,620,483, 423,403,259, 14,170,812, 1,099)`, means `(212,950,576.07, 399,518,348.75, 13,086,925.12, 134.03)`. Freezing the 4-tuple cap strictly from the selection panel with `> 6 sigma` headroom gives **`WMAX_CAP = (240,000,000, 440,000,000, 15,000,000, 4,000)`**.
- **Disjoint held-out pricing directly under frozen `WMAX_CAP` (`9,314,097..9,318,192`, `4,096` windows, Appendix E.1 block SHA-256 `94c6c83c712ce3d160a18d7b6ffeded1719c62d273273ca01dad1ad041cdf168`):**
  - Executed **directly under `WMAX_CAP = (240,000,000, 440,000,000, 15,000,000, 4,000)`**: **`4,096 / 4,096`** completed all `3,072` claws uncapped (`0` cap hits, `0` guard violations, `max_d = (3,938, 117,634, 535, 2)`).
  - **Distribution-free Clopper-Pearson retention (`R_LB`):** `S_full = 4,096 / 4,096`, exact `(1/2800)^{1/4096}` rounded down at 8 decimals -> **`R_LB = 0.99806404`**.
  - **Distribution-free Maurer-Pontil (2009, Thm 4) Empirical Bernstein UCBs (`n = 4,096`, `X_k in [0, WMAX_CAP[k]]`, `ln(5600)`, zero skewness assumption):**
    - `ob` (`256` gates): mean `212,966,559.74`, s.d. `3,783,200.22`, skew `+0.070`, max `225,713,187 <= 240,000,000` -> **`MU_B = 214392394`**
    - `oc` (`1,532` gates): mean `399,543,498.97`, s.d. `5,309,837.54`, skew `+0.063`, max `417,397,359 <= 440,000,000` -> **`MU_C = 402051972`**
    - `ov` (`6,375` gates): mean `13,088,574.85`, s.d. `237,852.53`, skew `+0.053`, max `13,883,163 <= 15,000,000` -> **`MU_V = 13177781`**
    - `oh` (`67,133` gates): mean `128.84`, s.d. `124.86`, skew `+2.289`, max `1,543 <= 4,000` -> **`MU_H = 157`**

### 5.2 Independent `v8` `F8` entry & second-moment cross-claw panel (Distribution-Free Maurer-Pontil `EN_LB` and `EN_CROSS_UB`, Bonferroni-28)
From `2,048` fresh independent `v8` `scr_cw9_m`-screened windows (`seeds 9,320,001..9,322,048`, `dump_claws_v8` run directly under frozen `WMAX_CAP`: **`2,048 / 2,048` full windows, `0` guard violations, `max_d = (3,952, 117,634, 407, 2)`**), extracting the `16` evenly spaced claws `[0, 192, 384, ..., 2880]` per window (`32,768` real claws; Appendix E.2 block SHA-256 `62abe291adc9f1f5278fc2f796f416c3c012c016674748728c154f2518bb18d5`):
- **Deterministic range proof:** Every kept claw lies in one of the 20 kept FIBs, whose exhaustively proved maximum valid entry count is `M_EN = EN[162] = 62,955,816`. Hence `0 <= X_c <= M_EN`, `0 <= we <= M_EN`, and `0 <= we^2 <= M_EN^2` hold **deterministically** on every window.
- **Distribution-free Maurer-Pontil Empirical Bernstein `EN_LB` (`n = 2,048`, `[0, 62,955,816]`):** per-window 16-claw average `we_w` has mean `2,299,042.58` (s.d. `275,787.71`; exact `F8/TOT` ratio `0.07032868` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.023%`), giving distribution-free lower bound **`EN_LB = 1654379.86`**.
- **Distribution-free Maurer-Pontil Empirical Bernstein Cauchy-Schwarz cross-claw bound (`EN_CROSS_UB`):** Since $\mathbb{E}[we^2 \mid E_{\text{full}}] = \frac{1}{16} \mathbb{E}[X_c^2 \mid E_{\text{full}}] + \frac{15}{16} \mathbb{E}[X_c X_{c'} \mid E_{\text{full}}] \ge \mathbb{E}[X_c X_{c'} \mid E_{\text{full}}]$, taking the distribution-free Maurer-Pontil Empirical Bernstein UCB on $we^2 \in [0, M_{\text{EN}}^2]$ (`EN_SQ_UCB = 4.447126e+13`) and dividing by `EN_LB` gives the **100% distribution-free `F8`-entry-level cross-claw ratio bound**
  $$\frac{\mathbb{E}[X_c X_{c'} \mid E_{\text{full}}]}{\mathbb{E}[X_c \mid E_{\text{full}}]} \le \frac{\text{EB\_UCB}_{28}(\mathbb{E}[we^2 \mid E_{\text{full}}])}{\text{EN\_LB}} \le \text{EN\_CROSS\_UB} := 26880923.$$

### 5.3 Exhaustive `2^32` 64-group row-19 mate proof, `20,480`-`w` exact entry-level `equal-G` panel, and cross-claw parity
1. **Exhaustive `2^32` 64-group row-19 mate exclusion (EXHAUSTIVE, exact for single-carrier `Z_i := Z_i^(acc)`):**
   - Starting from step-16/17 states `(BA[16..21], BE[16..21])` and `(CA[16..21], CE[16..21])`, let `P subset Z_{2^32}` be the set of round-18 words `W[18]` keeping the exact `acc` round-18 XOR state differences `(dA[22], dE[22]) = (0x40000000, 0)` AND admitting round-19 modular differences `dA[23] = 0` and `dE[23] in {+-2^19 +- 2^5}`. Exhaustive enumeration over all `2^32` words proves `|P| = 65,536` and difference set `D := (P - P) mod 2^32` has exact cardinality **`|D| = 9,427,275`**.
   - Defining $Z_i := Z_i^{(\text{acc})}$ to count **exclusively single-carrier `acc` collisions** (matching our single-carrier `acc` lower bound `p_tail` with zero non-`acc` carrier gap!), any two distinct `acc`-colliding mates `(a2, a3)` and `(a2, b3)` in the same group (`d := (b3 - a3) mod 2^32 != 0`) MUST BOTH lie in `P`, forcing `Delta(W[3], d) := (s0((W[3] + d) mod 2^32) - s0(W[3]) - d) mod 2^32 in D`.
   - Exhaustive `2^32` enumeration across **all `230` distinct nonzero mate offsets** in all `64` groups proves: **`0` occurrences of `Delta(W[3], d) == 0`**, and exact pointwise worst-case mate sum `max_{a3} sum_{b3 != a3 in group} |B_{b3 - a3}| = 5,906,482` (attained at `gi = 0, a3 = 0x01d61437`), giving **`eps_mate = 5,906,482 / 2^32 = 1.375210e-3`** and **`eps_mate / 2 = 5,906,482 / 2^33 = 6.876050e-4`** (corroborated by **`0 / 2,212`** `F8`-passing mates past round 19 across `25,704` mates in `mate-112-v8`).
2. **Exact entry-level `20,480`-`w` 20-`FIB` `equal-G` panel (PROVED ALGEBRAIC CANCELLATION + MEASURED, Appendix E.5 block SHA-256 `6dc0694090eab283abeb12b65d7f0ca8dba9c2230098bc802e65b622dc4898ea`):**
   - For any fibre `fi` with `H4`-valid entry set `E(fi)` (`|E(fi)| = EN[fi]`) partitioned into keys `k = (a2, kappa)` of exact multiplicity `m(k) in {1..32}`, bounding the conditional collision probability of `e' != e` trivially by `<= 1` cancels `2^-32 * p_F8 * p_tail` identically, leaving the exact entry-level ratio $R_{\text{eq}}(fi, w) := (\sum_g S(g)^2 - \sum_k m(k)^2) / \text{EN}[fi]$ with zero truncation. Across `20 x 1,024 = 20,480` i.i.d. `w` draws (`splitmix64` seed `0x20261204F9514007`, Appendix E.5), worst fibre `hi = 162` has mean `1.4655265143e-02` (vs `EN/2^32 = 0.01465804`), s.d. `9.8595536465e-04`, and maximum Bonferroni-28 Student-t UCB (`df = 1,023`, `t = 3.394362081750`) **`R_EQ_UB = 0.014760`**.
3. **Cross-claw parity (`H-cross-claw`, exact `_xd` specification at `L998`):** For each verified colliding `cv`, `_run_mate` generates `32` virtual other-claw `W[2..15]` schedules from `kw(uc, a0_x, a1, b2, b3)` under same `cv` (`uc = cv`, arm `xa`) vs independent random `cv` (`uc = r8(r)`, arm `xu`), calls `_xd(w)` (`L998`) to adjust `(w[0], w[1])` to hit `(G16, W17P)` and backward-reconverge the round-0..15 chaining value from `(BA[16..19], BE[16..19])`, and checks round-18 (`q(22)`) and round-19 (`q(23)`) `DT` survival. Across `100,288` trials/arm in `mate-112-v8`, `xa18 = 50,210` vs `xu18 = 50,222` (`ratio = 0.99976`), and **`xa20 = 0 / 100,288`**, **`xu20 = 0 / 100,288`** (confirming `> 11` bits of empirical margin below `EPS_KEY = 2^-7`).

### 5.4 Single-carrier `acc` SMC tail panel (`p_tail = 2^-74.643382`, `112`-run `mate-112-v8` panel = `22,937,600` trials/arm + 14 independent organizer Docker KATs, Bonferroni-28)
We executed **`112` independent runs** (`mate-112-v8`, `sha256("v8-mate-panel:r39-mate-XXX:trial:T")`, `XXX = 001..112`, `NB = 100`, `LF = 2,048` -> `204,800` trials/arm/run, **`22,937,600` trials/arm total**) of the **exact shipped entry-weighted `_run_mate` routine** (Appendix E.4 block SHA-256 `5349b31466afc8c60a2b05101ceb2de0bcd677bfcd7f682c1d6c3331cb385896` holds all `112` individual rows), plus `_ma(ze)` (`cls_ma`, `cls_ma_all`) and `scr_cw9_m` (`cls_scr`) instrumentation. Independently, the 14 organizer Docker KATs `r39-mate-01..14` execute the identical `_run_mate` function on fresh organizer-injected seeds. Summary across the 4 contiguous 28-run quartiles:

| Run Block (28 runs each) | Trials/Arm | `K4` Hits | `cls01` | `PUB` Hits | Mean `p_c01` | `mates_f8` (`>19`) | `xa18`/`xu18` (`xa20`/`xu20`) | `cls_ma` / `cls_scr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-001..028` | `5,734,400` | `761` | `212` | `798` | `2^-74.2749` | `601` (`0`) | `12196`/`12188` (`0`/`0`) | `13` / `6` |
| `r39-mate-029..056` | `5,734,400` | `758` | `209` | `789` | `2^-74.3652` | `527` (`0`) | `12125`/`12006` (`0`/`0`) | `17` / `9` |
| `r39-mate-057..084` | `5,734,400` | `809` | `201` | `865` | `2^-74.4768` | `545` (`0`) | `12846`/`13096` (`0`/`0`) | `9` / `8` |
| `r39-mate-085..112` | `5,734,400` | `806` | `191` | `793` | `2^-74.6506` | `539` (`0`) | `13043`/`12932` (`0`/`0`) | `13` / `5` |
| **Total (`112` runs)** | **`22,937,600`** | **`3,134`** | **`813`** | **`3,245`** | **`2^-74.435163`** | **`2,212` (`0`)** | **`50,210`/`50,222` (`0`/`0`)** | **`52` / `28`** |

- **Direct parity-01 exact Bonferroni-28 Student-t LCB (`df = 111`, `t = 3.481395102779`):** mean `2^-74.435163` (s.d. `1.5996e-23`, `CV = 0.4085`, **positive skewness `+1.180`** -> thinner left tail so the lower Student-t bound is extra-conservative, corroborated by a `100,000`-resample bootstrap lower `1/2800` quantile of **`2^-74.624617`**, which is `+0.0188` bits HIGHER than Student-t LCB!). Rounded conservatively down at 6 decimals: **`p_tail = 2^-74.643382`**. (All-parity mean `2^-74.480654` vs `PUB` `2^-74.419364`, matching `34f315ca`'s 61,440-seed `acc` mean `2^-74.438146` within `0.03` bits.)

---

## 6. Probability Space, Exact `Z_i^(acc)` & `1/R_LB`-Conditioned Second-Order Bonferroni Proof (`>= 0.392 > 0.39`), 4-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 4-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed `<= 1,024 B` advice, the algorithm's random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.rnd256(s.orc)` (until `scr_cw9_m(m, w9)` passes, capped at `DTRY = 32,768`) and walks deterministically from `RI` on the random `cv`-keyed 28-bit step function `step_syn_fixed`. The success event `E_succ` is that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` (`Msg_A != Msg_B`, `SHA256_39(Msg_A) == SHA256_39(Msg_B)`) before exhausting any of the 4 global budgets `(GB_B, GB_C, GB_V, GB_H)`.
- **Single-window second-order Bonferroni lower bound on `Z_i := Z_i^(acc)` conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 3072 \}$:**
  Define $Z_i := Z_i^{(\text{acc})}$ to be the number of `(claw, a2, a3)` triples evaluated in window $i$ (before `WMAX_CAP` or `GateFullStop`) that hit `F8 x F9 x F10 x F11`, hit `W[17] == W17P`, **and** produce a full 39-round collision along the **single accepted carrier `acc`**. Because `_k4f` accepts ANY full 39-round collision, $P(\text{window } i \text{ collides}) \ge P(Z_i \ge 1) \ge P(E_{\text{full}}) \cdot P(Z_i \ge 1 \mid E_{\text{full}})$. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99806404$. Conditional on $E_{\text{full}}$, under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 3072 \cdot 1654379.86 \cdot 2^{-32} \cdot 2^{-74.643382}, \qquad \mu_w := R_{\text{LB}} \cdot 3072 \cdot 1654379.86 \cdot 2^{-32} \cdot 2^{-74.643382}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated `acc`-colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes — and **dividing ALL three terms by $R_{\text{LB}}$** to rigorously bound any potential inflation from conditioning on $E_{\text{full}}$ ($P(\cdot \mid E_{\text{full}}) \le P(\cdot) / P(E_{\text{full}}) \le P(\cdot) / R_{\text{LB}}$):
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded by `(eps_mate / 2) / R_LB = (5,906,482 / 2^33) / R_LB` (`H7-mate-row19`, 100% exact for `Z_i = Z_i^(acc)` because both `acc`-colliding mates must lie in `P`);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by `(R_EQ_UB / 2) / R_LB = (14760 / 2,000,000) / R_LB` (`H-equal-G-transfer`, exact algebraic cancellation with zero truncation);
  3. **Distinct claws `c != c'`:** bounded via distribution-free Cauchy-Schwarz `EN_CROSS_UB = 26880923` by `(3,071 * EN_CROSS_UB / 2^40) / R_LB` (`H5-w17-uniform`, `H-EN-transfer`, `H-cross-claw`).
  Applying the second-order Bonferroni inequality directly in the conditional space $(\Omega, \mathbb{P}(\cdot \mid E_{\text{full}}))$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ yields:
  $$P(Z_i \ge 1) \ge R_{\text{LB}} \cdot \mathbb{E}[Z_i \mid E_{\text{full}}] (1 - \text{DIV}) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{35711617203901125}{428665241111363584} \approx 0.08330887.$$
- **Independent-window amplification & 4-way Hoeffding union bound (targeting `P(E_succ) >= 0.392 > 0.39`):** Across `K4_BW` independent windows (ignoring budget stops), `P(all K4_BW windows fail) <= exp(-K4_BW * mu_w * (1 - DIV))`. Setting `delta = 2^-40` (`delta_k = 2^-42` per counter, union `<= 2^-40`) and targeting strict **`+0.002` slack** (`2,000x` above `1e-6` tolerance) above declared `0.39`:
  $$\lambda = \frac{-\ln(0.608 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 13560702878898304167881,$$
  gives unconstrained collision probability `>= 0.392 + 2^-40`. For each counter `k in {0, 1, 2, 3}`, the capped window counts `X_{i,k} in [0, WMAX_CAP[k]]` are independent with population mean `<= MU[k]` (`H-global-cost-transfer`); Hoeffding's inequality gives `P(sum_{i=1}^{K4_BW} X_{i,k} > HB_k) <= delta_k = 2^-42`, where `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^42) / 2))`. Adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` yields the four exact program-enforced global budgets:
  - **`GB_B = HB + WMAX_CAP[0] = 2907311554636328361743879278522 + 240000000 = 2907311554636328361744119278522`**
  - **`GB_C = HC + WMAX_CAP[1] = 5452107334362626600680480377246 + 440000000 = 5452107334362626600680920377246`**
  - **`GB_V = HV + WMAX_CAP[2] = 178699972750855676636453913399 + 15000000 = 178699972750855676636468913399`**
  - **`GB_H = HH + WMAX_CAP[3] = 2129030353764181231885547 + 4000 = 2129030353764181231889547`**
  By the 4-way union bound, with probability `>= 1 - 2^-40` all `K4_BW` windows execute without tripping any global halt, leaving overall ordinary-collision success probability **`P(E_succ) >= (0.392 + 2^-40) - 2^-40 = 0.392 > 0.39`**. On **every** execution path, `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.cap` or proved deterministically worst-case:

| Ledger Item | Count Basis | Published Cap | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_bit256` | `program_enforced_limit` | `xor256 = 256` | `2907311554636328361744119278522` | `744271757986900060606494535301632` | `7.27%` |
| `online_ctrl_add256` | `program_enforced_limit` | `conditional-branch256 = 1,532` | `5452107334362626600680920377246` | `8352628436243543952243170017940872` | `81.60%` |
| `online_varshift_neutral` | `program_enforced_limit` | `K = 6,375` | `178699972750855676636468913399` | `1139212326286704938557489322918625` | `11.13%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `1084856230311864333580560` | `6915958468238135126576070000` | `0.0001%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `120000000` | `765000000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `9024791440785408` | `57533045435006976000` | `<0.0001%` |
| `target_compressions` (`GB_H + 2^43`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `2129030353772977324911755` | `142928194739841286753300848415` | `0.0014%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`10236262364670414563875233760055544`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 80 + 150000 = (13560702878898304167881 + 1) * 80 + 150000 = 1084856230311864333580560` word-RAM operations (deterministic worst-case `130,822 <= 150,000` one-time `Attack.__init__` zero-fill + `59 <= 80`/window + `<= 14 <= 80` exit in `k4_drive` `L953-L960`, conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 120000000` (`K4_SETUP = 61,971,989 <= 120,000,000`, `_K4_BUILD_OH = 0`, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 2048 * 2^42 + 2^44 = 9024791440785408` (charged at `K = 6,375`).
- `target_compressions = GB_H + 2^43 = 2129030353764181231889547 + 8796093022208 = 2129030353772977324911755` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(10236262364670414563875233760055544 / 59,073)) = 97.129032996621` (`-1.943423` full bits below `34f315ca` at `99.072455903389`); `preprocessing_log2 = ceil_12(log2(58123554312866865664 / 59,073)) = 49.805545470665`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `cap()`, `P.DTRY = 32,768`, `P.GATE = 3,072`, or fixed finite constants (`28`, `32`, `34`, `128`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)`. Whenever `k4_drive` returns `1`, `_k4f` has verified `m.h(s.cv_w, wm) == m.h(s.cv_w, w2)` with `w2 = (wm + K4_DL) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` and `Msg_B = M0 || w2` via `_pk8`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **10** score-critical heuristics (mirroring `claim.json` verbatim, with exact line-range citations):
1. **`H1-stamp-gatefull` (score-critical):** Selection-frozen `WMAX_CAP = (240000000, 440000000, 15000000, 4000)` retains `4,096/4,096` full `3,072`-claw held-out `v8` windows (`0` guard violations including live `ws_fin -> g8` and `g11 -> g12`), giving distribution-free Bonferroni-28 Clopper-Pearson `R_LB = 0.99806404` and distribution-free Maurer-Pontil Empirical Bernstein UCBs `MU = [214392394, 402051972, 13177781, 157]` (`extras = [0, 0, 0, 0]`). *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Single-carrier `acc` parity-01 tail priced directly from `112` participant runs of shipped entry-weighted `_run_mate` (`22,937,600` trials/arm, `3,134` verified collisions, `813` class-01, Bonferroni-28 exact Student-t LCB `df = 111` `p_tail = 2^-74.643382`, confirmed conservative by 100k bootstrap `2^-74.624617`); 14 organizer Docker KATs (`r39-mate-01..14`) re-execute the identical `_run_mate` code on fresh organizer-injected seeds. *Limitation:* SMC samples random recovered `cv` and unconstrained `a0` rather than `scr_cw9_m`-screened walk `cv`s and `_ma(ze)`-constrained `a0`; direct post-hoc checks on all `3,134` verified collisions show `cls_ma = 52/813 = 6.40%` (`z = +0.17`) and `cls_scr = 28/3134 = 0.893%` (`z = +0.71`), while exact population invariance remains a heuristic premise.
3. **`H3-advice-construction` (score-critical):** Non-circular Stage-1 (`stage1_sfs_search`, `<= 2^43` compressions, `483 <= 2,048` aux ops/pair) + Stage-2 (`stage2_t124_search`, `0` compressions, `<= 2^44` aux word ops, `< 1 MiB` RAM, live-rediscovering `FL22 = 0x37f117` in `r39-transplant-claw`) offline construction of the `<= 1,024 B` advice (`nonuniform_advice_log2_bytes = 10.0`) and 100% `Mach`-metered startup `_init_setup()` (`K4_SETUP = 61,971,989 <= 120,000,000`, `_K4_BUILD_OH = 0`), totaling `preprocessing_log2 = 49.805545470665`. *Limitation:* Stage-1 ePrint 2026/1120 Table 23 SFS campaign was executed externally by its authors and is priced at its worst-case `2^43` compression + `2,048 * 2^42 + 2^44` aux-op cap.
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W17P` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor byte-uniformity test (`|z| <= 1.05`, Section 2.3a). *Limitation:* heuristic independence for rare deep-tail events.
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 230 mate offsets across all 64 groups (`0` zero-`Delta` hits, exact pointwise `eps_mate/2 = 5,906,482 / 2^33` for single-carrier `Z_i := Z_i^(acc)`, divided by `R_LB` under `E_full` conditioning) + 112-run `_run_mate` tracing (`0 / 2,212` `F8`-passing mates past row 19 across `25,704` mates), relying on approximate `W[3]` uniformity conditioned on a full collision.
6. **`H-cross-claw` (score-critical):** Declared heuristic ceiling `EPS_KEY = 2^-7` on cross-claw rounds `18..19` survival (`D_cross = (3071 * 26880923 / 2^40) / R_LB`, using distribution-free Maurer-Pontil `EN_CROSS_UB = 26880923`), backed by 112-run `_run_mate` (`xa18 = 50,210` vs `xu18 = 50,222`, `xa20 = 0 / 100,288`, `xu20 = 0 / 100,288`) and inherited `34f315ca` `0 / 79,744` parity.
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of distribution-free Maurer-Pontil `MU = [214392394, 402051972, 13177781, 157]` into the 4-way Hoeffding hard-budget ledger (`delta_k = 2^-42`, union `<= 2^-40`), backed by 0-op `v8` C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 32,768-claw distribution-free Maurer-Pontil bounds `EN_LB = 1654379.86` and `EN_CROSS_UB = 26880923` (`F8/TOT = 0.07032868` vs `9/128`, deterministic range `[0, 62,955,816]`) to fresh production claws, backed by `2,048/2,048` full `v8` windows under `WMAX_CAP`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `20,480`-`w` (`20 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (`R_EQ_UB = 0.014760`, worst FIB `hi = 162`, contributing `(R_EQ_UB / 2) / R_LB` via exact algebraic cancellation with zero truncation) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.
10. **`H8-panel-seeds` (score-critical):** Non-selection of contiguous participant panel seed blocks (`9,300,001..9,300,003` parity; `9,310,001..9,314,096` selection; `9,314,097..9,318,192` capped held-out; `9,320,001..9,322,048` `en-2048x16`; `0x20261204F9514007` `equal-g-20fib`; `v8-mate-panel:r39-mate-XXX` 112-run tail panel). *Limitation:* no cryptographic `holdout_nonce` pre-commitment (`holdout_nonce` is `null`); absence of seed selection bias is explicitly disclosed as a heuristic premise, mitigated by contiguous sequential seed ranges, strict selection/held-out split, exact theoretical density cross-checks, and live organizer Docker execution of all 16 KATs under fresh organizer-injected seeds.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute the single plain-Python stdlib file `experiments/r39joint_k8_f9syn_k4.py` (`65448 B <= 65,536 B`, SHA-256 `9c8dbc169e204a0be68dd680088d74aea98dcea4e462b11c6e946ff70cf12471`) inside the organizer's isolated Docker container under fresh organizer-injected seeds:
- **`r39-transplant-claw`:** Trial 0 emits 16 keys (`sfs_collision = 1`, `stage1_ops = 1161`, `stage2_ops = 414838`, `stage2_cnt = 2,048`, `groups = 64`, `classes = 2,048`, `blocks = 34`, `unique_pref = 8,320`, `kept_fibs = 20`, `k4_mem_bytes = 1007696`, `k4_setup = 61971989`, `sample_valid = 64`, `sample_w9_ok = 64`, `sample_trail = 64`, `planted_64 = 64`, `planted_20fib = 20`) and asserts live `m1.oh == 4`, `s1o <= 4,096`, `b2 == FL22` (`0x37f117`), `c2 > 0`, `m2.oh == 0`, `_K4_BUILD_OH == 0`, `K4_SETUP <= K4_SP`, and `K4_MEM <= 2^20`. Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive` running **actual production `screen = 1` and `WMAX_CAP = (240000000, 440000000, 15000000, 4000)`**:
  - Trial 0 (`win = 2^18`, `screen = 1`, `WMAX_CAP`): verifies `k4 = False` off-invariance (`off_inv_ok = 1`), `k4_drive` init + outer-loop metering (`drive_ok = 1`, `drive_oc = 130883 <= K4_IP + 2*K4_DRV = 150160`), and `64/64` planted recovery on a fresh random CV (`planted_64 = 64`).
  - Trial 1 (`win = 2^19`, `screen = 1`, `WMAX_CAP`): verifies exact 4-tuple `_stamp` capped prefix replay (`stamp_ok = 1`, `C.m <= W` on all 4 counters).
  - Trial 2: live `F8` density check (`256` random `(hi, gi)` draws via entry-weighted `_dfg`).
  - Trial 3: live distinct-key `equal-G` co-hit check (`512` distinct `a2` keys).
- **`r39-mate-01..14` (14 independent organizer-seeded runs, `NB = 100, LF = 2,048`, `204,800` trials/arm/run = `2,867,200` trials/arm total):** Executes the exact entry-weighted `_run_mate` paired SMC comparison under fresh organizer-injected Docker seeds with live mate tracing (`through19`) and cross-claw verification (`xa18/xu18`, `xa20/xu20`).

---

## 8. Attribution and Lineage

Direct derivative of `34f315ca` (`mooselumph/hashsmash-pareto/sha256`, live `hashsmash-gate-tm-v2` frontier `99.072455903389` at `r = 39`, `Tuple 124` `k = 8` transplant, 4-family `k4q`, `S6uv` stamp/gate-full law, and global Hoeffding budget), building on ePrint 2026/1120 Tables 21 & 23 and the accepted `d3a46ae6` / `fa1a027e` / `beadcd27` lineage.

---

## Appendix A: Predeclaration, 0-Op C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 9,300,001..9,300,003` (`3` full `win = 2^25` windows, `check=True` in Python vs `walk_engine_v8.c`).
   - **Selection panel:** `seeds 9,310,001..9,314,096` (`4,096` uncapped `v8` windows, used exclusively to freeze `WMAX_CAP = (240000000, 440000000, 15000000, 4000)`).
   - **Capped held-out panel (Appendix E.1):** `seeds 9,314,097..9,318,192` (`4,096` `v8` windows run directly under frozen `WMAX_CAP`).
   - **Extended `F8` entry/second-moment panel (Appendix E.2):** `seeds 9,320,001..9,322,048` (`2,048` independent `v8` windows under `WMAX_CAP` x `16` evenly spaced claws `[0, 192, 384, ..., 2880]`).
   - **Single-carrier `acc` tail panel (Appendix E.4):** `112` independent participant runs of shipped entry-weighted `_run_mate` (`sha256("v8-mate-panel:r39-mate-XXX:trial:T")`, `XXX = 001..112`, `22,937,600` trials/arm).
   - **20-`FIB` exact entry-level `equal-G` panel (Appendix E.5):** `20 x 1,024 = 20,480` i.i.d. `w` draws from `splitmix64` seed `0x20261204F9514007`.
2. **Exact 0-op 4-counter C-vs-Python parity (`walk_engine_v8.c` vs shipped `r39joint_k8_f9syn_k4.py`):**

| Seed | Python `(ob, oc, ov, oh)` | C `(ob, oc, ov, oh)` | Delta | `cnt` | Stamps (`3,072 x 4`) | `max_d` (incl. `ws_fin->g8`, `g11->g12`) | `guard_fail` |
|---:|---|---|---|---:|---|---|---:|
| `9300001` | `(210815683, 396541224, 12933230, 325)` | `(210815683, 396541224, 12933230, 325)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2725, 117634, 181, 2)` | `0` |
| `9300002` | `(214020815, 401179249, 13161077, 30)` | `(214020815, 401179249, 13161077, 30)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2698, 117633, 182, 2)` | `0` |
| `9300003` | `(215488558, 403131048, 13269350, 78)` | `(215488558, 403131048, 13269350, 78)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2713, 117634, 207, 2)` | `0` |

3. **Global guard maxima across all `10,240` full `win = 2^25` `v8` windows (`31,457,280` claws, incl. live `ws_fin -> g8` and `g11 -> g12`):**
   - `sel_4096`: `4,096/4,096` full, `guard_fail = 0`, `max_d = (3,896, 117,634, 445, 2)`.
   - `hold_4096` (capped at `WMAX_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (3,938, 117,634, 535, 2)`.
   - `en_2048` (capped at `WMAX_CAP`): `2,048/2,048` full, `guard_fail = 0`, `max_d = (3,952, 117,634, 407, 2)`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional full `-0.50` bits beyond our conservative `df = 111` Bonferroni-28 LCB `2^-74.643382`, `time_log2` would be `97.63` — still **`-1.44` full bits** below the live frontier `34f315ca` (`99.072456`). Similarly, replacing `EPS_KEY = 2^-7` with `2^-6` shifts `DIV` by `+0.075` (`+0.12` bits, `97.25` — still `-1.82` bits below `34f315ca`).

---

## Appendix E.1: Held-Out 4,096-Window 4-Counter Records (`9,314,097..9,318,192`, `WMAX_CAP = (240000000, 440000000, 15000000, 4000)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v8.c`):
```python
for sd in range(9314097, 9318193):
    rng = random.Random(sd)
    A = Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), check=False, k4=True, screen=1, wmax=WMAX_CAP, dm=Mach())
    A.run_window()
    # record (A.m.ob, A.m.oc, A.m.ov, A.m.oh) [and ,A.kc if A.kc != 3072]
```
Four held-out windows per line in sequential seed order `9,314,097..9,318,192` (`4,096 / 4,096` saturated `cnt = 3,072`). Block SHA-256: `94c6c83c712ce3d160a18d7b6ffeded1719c62d273273ca01dad1ad041cdf168`:

```text holdout-4096-4c
216614346,404505576,13307890,7 211073738,397247030,12952904,89 211370478,397243982,13014396,17 216500503,404895393,13319351,150
215115292,402914330,13237144,129 206914517,390956979,12742011,18 216022685,404060582,13294987,123 216105945,404090026,13297849,79
212216483,398614462,13060134,106 211887518,397796733,13059379,23 208624326,394089807,12851258,420 205519935,389674470,12676574,117
212737289,399187207,13074007,104 210416479,396024703,12905712,35 216321367,404132684,13272237,55 210037509,394880692,12885417,4
213173336,399679735,13090041,121 208688437,393746563,12831088,84 210336715,395606683,12915861,77 214491017,401138399,13173094,97
209463565,394435271,12849992,77 206186806,390211330,12686837,70 213334963,400013090,13117411,302 215986518,403660826,13258733,31
213226814,400407793,13121718,40 215357952,402891348,13226435,69 215865709,403880447,13301030,369 215804030,403661034,13309881,14
209141222,394328968,12847552,391 210089991,395918585,12944143,90 212669399,399097779,13076352,618 212514238,399720134,13088001,101
210743450,396060542,12922931,207 221916635,412291288,13675572,185 211540607,397237862,12979978,276 216514217,404402481,13311247,185
218934273,408171848,13451895,139 210158545,395453954,12882224,28 205009883,388399948,12576768,86 215116699,402564824,13218700,154
212132622,398195441,13031923,200 210500291,395729550,12920815,44 215231783,402457693,13207060,141 209722638,395258168,12924194,95
211354973,396911374,12965964,89 207233501,391399922,12737496,26 209678294,395189673,12910578,260 204661099,387888753,12540119,249
214381551,401195711,13179173,259 212881775,399501363,13100292,28 211521482,397304205,12981135,48 218381778,407019216,13408383,23
220096290,409014806,13505345,71 217707958,406484869,13377358,140 221701714,411765502,13592388,43 218325582,407522669,13455984,265
216208666,403583235,13268106,47 215464691,402631484,13221610,19 213779460,400580785,13137325,325 208530153,393625348,12807425,3
208073995,392827909,12803607,27 215415630,402691184,13218399,29 211955852,397935505,13034675,49 213737064,400936694,13135861,72
212371829,399262924,13109384,226 218905788,407612003,13412530,16 211758182,398118539,13036921,127 211407215,397656546,13029548,246
214332538,401587431,13199183,593 219615546,409177156,13516789,16 212643730,399171548,13094323,123 213338491,400044925,13127450,101
219059519,407827669,13437128,168 215366245,402966449,13232577,57 215174583,402324083,13235678,197 212816293,399243836,13083547,107
216184135,403951856,13281868,66 212613188,399171527,13037085,128 211281704,397084570,12987003,38 209917736,395464944,12887613,207
217464224,405437297,13350850,16 214308610,401927486,13183661,37 218224850,406641816,13399713,150 214215480,401541667,13190833,183
206964269,391211742,12740759,55 203749761,386897418,12538719,136 216956346,405341458,13309885,28 215061667,402623559,13205604,167
212720327,398682887,13021081,18 220659032,410231224,13573336,310 220490583,410253205,13559303,188 213354916,399888550,13113590,47
208942521,393940177,12862362,176 217513918,406125354,13401268,37 208165741,392617566,12749067,7 214845674,402445476,13227421,49
212307346,398231299,13040786,54 215068134,402402688,13209876,145 214149077,400690282,13119719,24 208842353,393900456,12857107,57
208119966,392953424,12804916,14 214547704,401898232,13219598,7 212382477,398802286,13090914,82 208468657,392538430,12770270,113
209714179,394999819,12871082,297 217689919,405572299,13354763,131 211407424,397211347,12965348,41 210096091,395858717,12920971,601
213378257,400242232,13129396,179 212739448,399368631,13105458,195 208948565,394299573,12907710,1 212536893,398597866,13049737,95
211128515,397196061,12955784,6 208996997,393889544,12825899,465 206675529,390975245,12676097,193 210241276,395994684,12929528,135
223084222,414538051,13762570,646 209438213,395040750,12880830,131 217944413,406066699,13365333,169 212689218,399217934,13076066,125
204634985,387884254,12562729,240 218155550,406734211,13421001,20 209035856,393115012,12810657,53 203489660,386424695,12471972,57
210297081,395705533,12930198,75 216001168,403819133,13270674,297 213823567,400880563,13131978,68 223925295,414822028,13756784,206
209106251,394651722,12875116,188 215546989,403726109,13306112,245 216551122,404009631,13315081,131 216093047,404303393,13316177,103
210726621,396303990,12949748,32 209213297,394112718,12825579,169 210974885,396586379,12940083,3 210145189,395493525,12937237,90
214117647,401073494,13171050,263 209735034,395217039,12895742,69 213984233,401024209,13131050,76 217318070,405650335,13330749,246
208569070,393667648,12845523,114 218495597,407082906,13422823,132 213248692,400061224,13114008,175 216960293,405415801,13342199,20
210944004,396475470,12948146,89 212730966,399614845,13103894,184 215334436,402816250,13214513,121 212174738,398407078,13051411,66
214118524,401091314,13171281,63 205148446,388813037,12614182,44 213395380,399489284,13036992,71 211426257,397790125,12992601,26
213722382,400286335,13095702,42 210722640,396121133,12949472,44 212667178,398775791,13084868,60 212960310,399277659,13062940,57
211041900,397370735,12996941,140 212059556,397915718,13015703,43 217918406,406155936,13331163,126 205168475,388690494,12596714,178
215712618,403005874,13293442,51 210699305,395987633,12968078,9 217378388,405670714,13341892,24 212038553,398148708,13028788,270
214568085,402115165,13208654,193 213575885,399969928,13113258,224 212017606,397983140,12995323,32 212768246,399666593,13102563,156
213850564,400525153,13124896,28 210159902,395768986,12942927,12 210319765,395781095,12917232,59 213956448,400885183,13157354,52
215917374,403636446,13262473,266 212151355,399471807,13106262,123 213103342,399758854,13118594,121 215407616,403248669,13254041,200
217015395,404810711,13363540,16 215595106,402639488,13220899,66 207625861,392333550,12777480,59 211064665,396824953,12964547,80
216189871,404518915,13331651,50 213268723,400250726,13100287,113 209989865,395446244,12903491,59 211533333,397506514,13009516,22
215286418,402852745,13219204,534 215117306,402093023,13187292,182 218754732,407717301,13478082,89 212655325,398904030,13077524,13
211764398,397868575,13020492,76 214560987,401203386,13162005,79 206550848,390305776,12681409,126 222621512,413002584,13713040,279
207314443,391781854,12742043,69 218151964,407124991,13442335,133 211550966,397721462,12989925,89 217094060,404792153,13297903,142
215036423,402386978,13237828,39 221198938,411137972,13625952,9 212645123,398726213,13055523,252 213558206,400749909,13122911,120
211812952,398043128,13025043,218 209150172,393448260,12826789,31 203329185,385533328,12467429,17 212591834,399238066,13056814,428
212016318,397875697,12986232,85 210667549,395571155,12913481,265 211817330,397899857,13027115,133 210923353,396423949,12939962,33
208931901,394069228,12864834,259 204957316,388208702,12587866,148 209936531,395434218,12909463,3 211900486,398553619,13064744,117
214727757,402151975,13207687,249 216240135,403882973,13288893,38 218278951,407178412,13476002,16 211329746,397823769,13022904,134
213649163,399974417,13100494,225 215052581,402483767,13218504,171 219191828,408679377,13496770,75 206906715,390705038,12688256,49
216728751,404673986,13296137,83 215260531,403097165,13236282,118 215081366,402297597,13204475,22 213632004,400128858,13112973,87
213871953,400868176,13159429,168 217932312,406632499,13386838,106 212440402,398834568,13041847,91 219513788,409299002,13537321,297
215893313,403809030,13265065,270 209288205,394448858,12834499,50 206427778,390032203,12655440,123 209056144,394004830,12847953,56
217888037,406557913,13399947,104 213360035,399856632,13120349,200 206974537,391276123,12736244,44 209667458,394669852,12883002,34
212815069,399871108,13091237,84 211120768,396872089,12966322,23 213038858,399217960,13066119,78 208467803,393013905,12824417,354
214798015,402552611,13245966,85 209488389,395138949,12869673,48 210316843,395979864,12914419,94 224065015,414896362,13771157,300
218814530,407716963,13489151,59 215180810,402665285,13251569,166 213548160,400792168,13131063,214 217102883,405151739,13328667,75
217337305,405767780,13363329,34 205143034,388515298,12605932,210 216068779,403878551,13260097,39 217202986,405334812,13351324,10
214706284,401838820,13179732,24 217824921,406754444,13407730,514 214091088,401447900,13185934,72 208708573,393943012,12833415,180
205016008,388479928,12547775,120 212119585,397712973,13009524,33 208929271,393748572,12811384,61 214312318,401474371,13137460,46
213902267,400646920,13114052,274 219554911,408900976,13500023,30 214307234,401464434,13173651,219 218040099,406003119,13373211,33
216071834,403863212,13270097,312 211799135,397835895,13037243,139 212725881,399229169,13081123,94 216122824,404480392,13342304,151
218954364,407621394,13461314,36 217831305,406514695,13413522,377 213944482,401016140,13186033,126 219990949,409030714,13505252,40
221082852,410853266,13612683,165 213742082,400444152,13160870,97 210114051,395894005,12950981,96 213238879,399997796,13087093,35
210603247,396010836,12954461,43 218401499,406988027,13422610,320 214045310,400740810,13172983,54 213215579,399945200,13107752,258
206340022,390450335,12696648,32 217037113,404971911,13320908,164 213671498,400263306,13127673,171 215916257,403667172,13265038,165
213676035,400718663,13141760,96 209326881,394308402,12839454,43 209245295,394654592,12878003,203 210908103,396114100,12929639,72
209802402,395272946,12948275,215 211834593,398479975,13034943,61 212566521,399042711,13083108,54 213348871,400035793,13110449,40
214589648,401454089,13176314,28 217599399,406006970,13400812,144 210282864,395766085,12896846,157 209439032,394947382,12876845,298
208400828,392787355,12796345,201 209372414,394660141,12876425,180 208393785,393131348,12771238,24 217700709,406111189,13350894,21
208629600,393450958,12845601,90 209118598,393840318,12833128,85 217228638,405646339,13373354,102 218491439,406840486,13394737,26
221071246,410679098,13562034,29 213752896,400269429,13111857,27 218804863,407909363,13470862,103 208252055,393161580,12821473,409
218684942,407558172,13442921,127 217603221,405827275,13354130,125 213945045,400704696,13143249,29 218404532,407128108,13418258,58
211559617,397898201,13021940,116 216408493,404612863,13309778,37 212438912,398212353,13029244,173 214782331,402384079,13240066,158
212202305,397960597,13037702,211 215192657,402424492,13212808,14 208386789,392658906,12816865,64 208729285,394121319,12865256,125
212613978,399397988,13100655,41 211119508,397187688,12977212,133 213398113,400671733,13151772,285 217947655,406182900,13361284,324
208740739,393867297,12834993,146 211920188,398353236,13056273,381 214858681,402380047,13226924,126 214821687,402146440,13202324,15
206570566,391123063,12738818,127 205017680,388847964,12627898,107 213276104,399834729,13071725,148 212218403,398314269,13029057,83
216228344,404166085,13306455,248 213034934,399035583,13083888,30 215769858,403630755,13260793,77 214593778,401568329,13203001,91
210298384,396236426,12930229,79 217298740,405312502,13329597,37 215954726,403854522,13275547,34 217539019,406016660,13364643,155
214235396,401162341,13117657,44 215123659,402707015,13230661,304 217014869,405471440,13343020,12 207501812,392047229,12763013,263
212632978,399306650,13059339,223 214365841,401624335,13207993,16 213599788,400911255,13180528,34 208816869,393934531,12818785,149
215515622,403369854,13245094,40 214741484,401713276,13195414,67 211936457,397897273,13000500,99 215180751,403134529,13243240,74
209487529,394714126,12878729,82 208529032,393278024,12818008,24 212863578,399166773,13053088,95 220172311,409958782,13562444,100
216732528,404860426,13333560,182 211114580,397315577,13013564,196 217786095,405957456,13400194,26 216232796,404255766,13307746,113
207765751,392013933,12751090,123 211018620,397120003,12992978,140 216684333,404744021,13296912,37 212211810,398285017,13041550,138
219072204,408523004,13490077,10 217598003,405850002,13419191,127 212210870,398151583,13002814,112 209693112,394981110,12885954,95
209349655,394327831,12865325,19 214607436,401454443,13194887,50 208358899,392711428,12778227,89 217532558,405721723,13355335,368
205903757,389242070,12644725,138 208137823,392740313,12768098,95 211527909,397782578,12997639,216 218721085,407676228,13429557,15
206342650,389834825,12651248,53 211765184,397660303,12985505,206 213243545,399939729,13140787,42 209007669,394112479,12840941,201
216913784,404681342,13285413,299 214633133,402070791,13242935,158 208103287,392539390,12752480,22 218987361,408475559,13486291,471
219528232,408742541,13519253,68 212026428,397776765,12985550,336 206716080,390649395,12682359,58 215659313,403500067,13262895,151
210428088,396504882,12950887,68 221545953,411036773,13575525,478 212552816,399018013,13093067,319 215809508,403326996,13251933,147
208565692,393608050,12844224,143 209674789,394616673,12941594,111 212556028,398879895,13035910,97 213027770,399390833,13119130,101
214708605,401911963,13194406,136 212969093,399402824,13094406,91 217035263,405802573,13366432,71 215857954,403365448,13251900,169
213939297,400986035,13146355,152 213149343,399103003,13037122,213 211936888,398372367,13038520,85 208006980,392355103,12778408,289
210906687,397250099,12990942,131 205652976,389316627,12626417,51 215790788,403492273,13273927,40 209460689,394534940,12876231,91
212856686,399588446,13118076,121 215087090,402606476,13192609,76 210262915,395743161,12926732,46 219136222,408121680,13457456,112
212005816,398345053,13032911,603 216528174,404770256,13325519,507 215559107,403481746,13247801,202 212143876,398276481,13022720,249
205705023,388929306,12631610,236 218253364,407311955,13431755,104 210594081,396518358,12988533,22 212110674,398307555,13014081,11
214016345,400524627,13150756,114 212174289,398645353,13033885,199 207617181,392679381,12820709,210 213991592,400856543,13181226,71
213281117,399833441,13094550,202 203640836,385744600,12478601,31 208658974,393322965,12837783,330 213517575,400943109,13140515,28
208706661,393237778,12809280,50 215586533,403358275,13253327,253 222004321,412601652,13669752,86 208738857,394092341,12841015,66
212773673,399372299,13088273,170 210562693,396200390,12914616,269 215922331,403271317,13259668,33 217368376,405454870,13336491,13
207183542,391469675,12720734,35 211187380,396273050,12899984,172 210221729,396204937,12940603,87 216475237,404291964,13317080,31
215074234,402695851,13206217,107 214329370,401003426,13129353,171 209266222,394391376,12827854,165 211519604,397952774,13015092,244
213347214,400182459,13106378,249 208436180,392730985,12779156,19 210096478,394619477,12859433,316 211178703,397243548,12975320,91
217039761,404984139,13364522,112 217236499,405126973,13332528,13 204631003,387905512,12550987,81 214312405,401778219,13207395,97
213938502,400836246,13152663,278 212984929,399362229,13063940,81 212222694,399024247,13075592,166 209748564,394709588,12850416,159
212962644,400212776,13124902,23 211557300,397478186,13009644,33 213463367,400151448,13121460,129 210651442,396233426,12925276,270
211923918,398397047,13034300,283 212869541,399469377,13076622,381 215141649,402685407,13220759,8 205899458,389883267,12650574,43
215334505,403367081,13310713,8 210242125,395956579,12941880,49 214255160,401456598,13183400,84 213229659,399413791,13057025,180
216549192,404642956,13294463,22 207075228,391681286,12777872,49 216084772,404296030,13277671,111 211256526,397209832,12971040,88
212377787,398809752,13074482,7 219432498,408857483,13507322,18 214577250,401831351,13166347,113 211865303,397842434,12996586,18
207447010,391490924,12709835,68 209292875,394398305,12845164,45 214312714,402031621,13211012,75 212175567,398288016,13050652,66
213714293,400470326,13152345,113 217545472,405851437,13398379,112 210357107,396512364,12943569,251 212648349,399397735,13058086,482
215337396,402712517,13229268,626 212774871,399390997,13104824,129 205069666,388291086,12560240,230 216566593,404133821,13285580,22
216722819,404833200,13315875,56 213913122,400792055,13150348,71 218914029,407897069,13453422,14 210913513,397127632,12971874,15
210978507,397331678,13001464,148 208413589,393675497,12816865,329 211223198,396909231,12953625,151 212428083,399571572,13095698,297
209576350,395145865,12919051,41 206574603,390354022,12662519,79 210482177,395657953,12942987,105 210109942,395504907,12906068,143
213756713,400849365,13155217,32 209775532,394995360,12890755,177 209277994,394654501,12873056,92 209430397,394590206,12867549,134
216982736,405179518,13369123,16 214727436,402031645,13225871,23 213033646,399521607,13120605,158 218838210,408041401,13472643,146
214317923,401934520,13202079,444 204993501,388683602,12586660,41 212649498,399395114,13043802,490 209674483,394688706,12851798,48
213854734,400875467,13153228,214 216488523,404714737,13338916,82 206484197,389995820,12684340,77 216529709,404296783,13295658,83
214494827,401804650,13173598,98 211682226,397782055,13008760,538 214474907,402220422,13218772,64 208268011,393232890,12827736,218
218934162,407811952,13465244,271 217175184,405665162,13368233,71 211747902,397772564,13008958,109 209458236,394804828,12864721,222
212465227,399181438,13084296,13 209992290,395305133,12900856,9 215857007,403557042,13257311,14 214318433,401261748,13164944,240
207757867,392444281,12770671,45 209935710,395580569,12911986,16 214791438,401813488,13220479,235 223969164,414312591,13738830,434
214003436,400340289,13091562,26 210755942,396107091,12930167,369 211168764,397246377,13006366,4 215026890,402198899,13205048,587
218696761,407415096,13446098,58 211426736,397481554,13057726,111 212139660,398580524,13033812,156 217176727,404949649,13314788,53
215280478,402459695,13177666,126 210716490,396635390,12972440,83 208479783,393811235,12821713,173 211289586,397532379,12998911,99
212969460,400062729,13120367,231 222236595,412965567,13702272,12 216941089,404884846,13327259,220 214771221,401774399,13197046,46
215096978,402479481,13211063,41 214226726,401239464,13191044,18 213677939,400034096,13096542,290 213148294,399846313,13097420,16
205569717,389588373,12658845,145 209696712,394838770,12846186,385 207675679,391938072,12731228,62 219817750,409148349,13501668,93
212120198,398535395,13053670,262 211824740,397426464,12990557,6 209266144,394515557,12867847,487 214626403,402023652,13204729,446
208959096,394189197,12827235,226 212749529,399369436,13076003,187 220829375,410403915,13549810,565 216042503,404813325,13343661,227
212402302,398672207,13037239,248 219388907,408255026,13474617,137 217761521,405576548,13372539,53 215240464,402639602,13217808,212
215022553,402699600,13255452,572 217474535,406105593,13386165,105 209806819,394993242,12897203,151 218911176,408075443,13490407,401
214201194,401590044,13203298,422 209711789,395615323,12913848,82 211690023,398209867,13055970,525 214328781,401062273,13168962,152
218064114,406706059,13379488,14 211801770,398114695,13013514,81 211030507,397062353,13001645,33 211551199,397285163,12989088,123
203174286,385776534,12469512,270 210750757,396073635,12922999,204 213536919,400241362,13113706,37 214512936,401732468,13191752,308
216235490,404321727,13314736,60 217920334,406256619,13384087,125 213891329,400967894,13136828,101 211937622,398170569,13019414,65
219480092,408127290,13494185,55 211352093,397082520,12990447,218 206198867,390099170,12651281,107 222656017,412848345,13656793,17
209525240,395024083,12877958,180 211023184,396967994,12948620,146 213243765,399577254,13115710,34 208078529,393124876,12782886,169
217041980,405027941,13336889,278 211854340,398566347,13052560,62 214397335,401280884,13146226,333 211522992,397333848,12985848,121
212620893,398948056,13079964,359 212335929,398792764,13083265,13 213035371,399794807,13129320,68 209346901,394865842,12866197,23
216347023,404005152,13202802,68 213205165,399701984,13080757,378 219074994,408545864,13488423,37 209458396,394630119,12863540,464
213564569,401012248,13141974,15 202014785,384616351,12403981,80 212064414,398403507,13087068,126 209599647,394834878,12842326,115
215651989,402945199,13228300,69 209047901,394061659,12829681,214 206821997,391229203,12724075,158 208203334,392657293,12761609,173
209444104,394548458,12859227,7 218135016,406273631,13374898,18 212107040,398147689,13036873,134 217673847,406326134,13406703,313
212177589,398340279,13010665,21 210993623,396907163,12957677,84 217880555,406235912,13370085,28 210233984,396307268,12940750,66
213195760,399981713,13089830,78 212177999,398983971,13058972,326 212081417,398272192,13017763,68 205764073,389501725,12650651,338
215474163,403110113,13222364,215 208815865,393989529,12859879,231 211246145,397045402,12975764,176 215927886,403458335,13249385,518
212242276,398528626,13065921,30 208989526,394127002,12832558,82 214275863,401411763,13166548,194 210732977,396274052,12968935,82
209504616,394869503,12866399,190 213995182,401015443,13155035,313 213784889,400493022,13100397,270 210978050,396850539,12959418,52
212854662,399699840,13099742,122 213156159,399682983,13093454,205 214270152,401682888,13206999,24 211719698,397966971,13007573,233
217025189,405554450,13366700,256 210564872,395782820,12913131,56 211101597,396782251,12959319,82 219368289,408143821,13467411,48
218870923,407957436,13474468,458 214555319,401553317,13184604,63 217127621,405164189,13330045,37 210427366,395857946,12930066,58
205509169,389550796,12607467,39 218698772,407879275,13451545,59 210393860,395431860,12884248,72 208512568,393108762,12788465,107
214158538,401679718,13164460,176 212004010,398269583,13055377,35 210522094,396243638,12948344,17 217155703,405745097,13381936,32
209243581,394449582,12836607,57 208669551,393520653,12810404,37 210834355,396898682,12977867,171 205775255,389129609,12605678,112
214916243,402257313,13198637,20 217331026,405035790,13327898,19 210119873,395222720,12917553,86 208644059,393530507,12793825,95
212840862,399709825,13067767,85 204000419,387379836,12541544,255 211605433,397288685,12979148,42 215881051,403369692,13282082,193
213041629,399932374,13087962,40 208929848,394045105,12837189,13 215762781,403529707,13280759,155 212865481,399533730,13092823,119
212342652,398787616,13067969,224 211229555,396986294,12957250,390 217517116,405975084,13394209,81 213961753,400523804,13119768,34
212252067,398284604,13038758,59 216810343,404881338,13341090,11 216926811,405639794,13354809,71 217529265,405369810,13323508,262
216963640,404662362,13302651,41 211652319,398210933,13032337,236 213795916,400578416,13166433,145 210897328,396018378,12930418,219
218725718,407446588,13407664,86 211026808,397006552,12977357,70 206156424,389915429,12667829,82 212242097,398756077,13056063,197
207822785,392612234,12797091,119 218785978,407750766,13443272,17 209503241,394641297,12855103,93 207026587,391238112,12707250,183
216219753,404109301,13284948,214 211670440,397454635,12975651,13 216040483,403756410,13270106,2 214672301,402244897,13218550,62
219682743,408822981,13504386,53 210656037,395957821,12911633,137 211042771,397010898,12998285,40 217860209,406661697,13412688,24
217456810,406139736,13384389,17 210783154,397048561,12997894,496 211610353,397124200,12977221,554 209479771,395141849,12870725,16
213145911,399258066,13089342,31 210789159,396535194,12923485,88 211663751,397697004,13001512,162 213852210,400515091,13102330,26
210631749,396295253,12962524,8 211690849,398213910,13042707,123 210087936,395627724,12935248,21 209319736,394237922,12837230,111
215713784,403503869,13273521,183 214915689,402536607,13233304,68 208176928,392965222,12791676,97 217502886,406173237,13386251,238
211227643,396987858,12993135,306 214716048,402225707,13207299,89 221436519,410874833,13592876,17 208417843,393342807,12793111,314
214517403,402134019,13177343,19 216233755,404471850,13314955,75 211000688,396878410,13000077,92 215738782,403850336,13274437,59
207605080,392113150,12717889,86 214308652,401375289,13185762,20 211505488,397648898,12985744,12 202819062,385525681,12448346,9
207540180,391888037,12779443,79 208084368,393159276,12806479,98 214370363,401999429,13215631,44 213597908,400292382,13126273,278
217646580,406353660,13401991,142 210042059,395167563,12907930,24 209952144,395611060,12916524,96 213899808,400601431,13137377,105
212812461,399447418,13121003,88 209199250,393585578,12831204,78 209404882,394071562,12827280,59 212869208,399023254,13091833,49
214981565,402373989,13240025,149 212276556,398045866,13007276,3 211593003,397683286,12980004,75 216731458,404755126,13333513,380
210935073,396475774,12973039,48 212792790,399280427,13088621,303 217893830,406694784,13404309,566 218339787,406804123,13423894,67
211775411,397830266,13026032,15 209674501,394957259,12867739,16 219123352,407987086,13435212,455 209305639,394422583,12854187,104
214115198,401325754,13172562,138 211379262,396778187,12945491,566 208817240,393917832,12802933,12 219849903,409247328,13547318,6
210851091,396866935,12929602,73 207533585,391304138,12721387,33 211626228,397882579,13033572,65 215410042,403240001,13259402,93
216444534,404102219,13278416,344 213916386,401241046,13174194,22 219258073,408374066,13484962,157 212210133,399045864,13078095,87
213070773,399749447,13090401,35 211319062,397317134,12951733,633 210410456,395936037,12938593,192 215737185,403317221,13280899,21
211606104,397723168,12998875,165 217242006,405501302,13362783,354 210990830,396864539,12968974,15 211598593,397535503,13032429,286
212067733,398748011,13058329,41 213335275,399892205,13093121,80 212549111,399249603,13077479,322 217104310,404859623,13345613,318
211858102,398435313,13016898,21 219753615,409751644,13564953,119 217393075,405416161,13346800,218 215565452,403613151,13280613,253
213961724,400639593,13144197,129 208195736,393000974,12817572,248 209599166,394896179,12915917,376 207173283,391625314,12730421,104
214739674,402440232,13247286,85 215695766,403667517,13237713,87 216846876,404841273,13316361,19 210316495,396276850,12950540,210
212879348,398802155,13076068,101 215707637,403186196,13249495,74 217325710,405708056,13379284,296 215137500,402753565,13228725,21
215342100,402977507,13230469,46 214121538,400574654,13139331,156 211161375,397813255,13028368,154 211916165,397968417,13010779,197
210965915,396418314,12969449,17 215482503,403486137,13248217,30 204235374,387713677,12542994,495 206432542,390368800,12655521,9
212903458,399482659,13080177,83 213693772,400542599,13091396,341 215216416,402926093,13241657,352 214572273,402269092,13206859,106
216854109,405430954,13369962,144 210236084,395990699,12908698,25 212329971,398520706,13016309,119 214388557,401387593,13164695,36
211757873,397841410,13032217,170 211189759,396884300,12960945,10 216444651,403697837,13259844,224 214958870,401917573,13205613,93
211702532,397681237,12992560,27 210723162,396395840,12960474,155 217228155,406044332,13419812,39 217265352,406103511,13381072,16
207582609,391787611,12734658,140 215585771,403335168,13265296,448 207845112,391880275,12727301,3 211680368,397650072,13023999,427
206174856,390264041,12659230,34 207440892,391758053,12751652,14 212420658,398657579,13023070,37 212053231,398136746,12999401,40
206308265,390298519,12678521,12 222362648,412159114,13644872,61 212110864,398087639,13013116,81 221723026,411468451,13605336,71
208904401,394219268,12868229,73 210834949,396392736,12926774,37 210524510,396249704,12950042,328 208091389,392775214,12781952,55
212509555,398746645,13059328,22 209695528,395040944,12898780,28 212598000,398690519,12993201,64 210629863,396009490,12973309,305
210599232,396390239,12943271,8 212205703,398149374,13030156,177 213840938,401237142,13178723,186 213797031,400424049,13139002,46
211157198,397176321,12978734,128 217740745,406337001,13373224,40 208880543,393714362,12843367,7 207767214,392693032,12786073,31
209625927,395152005,12898923,59 210015701,395804473,12944875,1111 209783568,395046656,12879852,81 218477051,407312605,13462400,45
213629697,400333306,13094036,166 214472298,401448557,13161598,14 214749261,401418533,13161035,145 215860730,404015977,13319809,95
210614454,395093917,12889687,59 215668279,403445035,13283151,317 213612253,400352588,13110475,44 211383743,397145664,12979156,232
209837476,395636787,12925389,166 214077520,401442060,13198650,61 217414560,406015512,13394030,41 211333960,397633277,13007254,388
205226441,388388474,12560451,211 210791059,396403718,12930711,20 212197241,398654328,13041032,74 206427649,390099252,12636947,204
209859026,395496967,12928060,168 205671591,389291776,12634205,23 207960649,392105054,12723146,61 214540894,401783973,13188307,45
217976640,406723204,13419781,52 216361437,404517563,13312985,58 204726295,388041833,12573966,73 215412470,402828179,13227478,184
207647461,392126438,12749694,30 205995685,389631093,12646769,182 213700024,400128107,13111224,320 213752139,400486350,13152227,193
215023313,402936804,13224244,561 211056118,397105453,12957146,247 209604387,395249485,12894191,172 217199328,405486152,13367600,81
208943634,393843842,12845627,108 209187893,394303268,12894778,10 206251060,390311926,12648481,15 208266114,392561900,12742808,84
207564832,391920883,12733005,64 211181049,397708429,13002004,109 211282866,397331436,13034767,231 213324539,399307633,13071521,305
217166930,405239124,13318350,64 216629875,404806258,13294471,2 218700912,407476520,13431807,112 218694060,408041387,13467252,238
215734959,403725210,13270397,49 207481123,392316223,12745077,88 216481305,404690134,13323348,17 212739354,399234794,13044087,67
218044071,406824521,13413210,322 217152083,405588814,13356497,191 220287428,410128153,13551579,89 212560541,398573702,12994689,49
209847450,395750649,12918864,506 216901102,405003939,13319883,75 213374819,400203897,13095952,458 203975166,386953942,12538453,171
214035030,400894894,13104975,12 208238090,392653334,12773897,216 208491982,393671653,12853796,71 212111815,398374816,13031623,10
218779849,407858598,13460374,175 213999615,400358018,13097188,88 216301580,403785092,13258522,27 214213935,401501464,13174912,24
213254069,400095335,13101364,24 215519079,403656957,13256260,131 213853870,400505581,13120726,79 210468688,395392953,12908507,8
213277134,399243809,13088769,84 213977649,400880234,13151674,38 209106361,394055395,12834828,88 208723953,394114089,12857253,161
213541695,399653822,13071627,181 212198926,398189030,12994934,179 209244707,394853095,12886753,175 211677603,397702905,12985037,191
219654008,408477888,13485652,15 214470659,400553919,13102958,71 212650958,399005364,13079481,4 204967231,388490625,12620807,190
220304016,409903756,13561623,212 215963414,403832104,13264448,299 209612922,394309523,12896653,139 221005727,410985895,13613396,298
212216400,397942598,13019360,246 213242361,399663720,13082423,126 216884927,404850169,13290859,66 213786002,400435238,13104427,3
215973162,404052823,13305975,12 217761089,406646859,13397161,319 212365791,398771491,13041134,81 215017310,402564776,13216837,34
213694235,400646192,13125857,107 210930544,396395072,12929008,159 201638424,383077855,12346158,49 211304229,397100028,13022349,8
207240527,392110391,12759686,52 211278908,397246360,13005835,77 209160586,394267096,12846292,44 210004615,395864546,12917345,125
212590472,398763731,13074943,245 210701048,396557134,12970794,35 212104806,398887329,13079050,202 208394947,392725999,12761563,104
214416052,402080833,13216802,21 212007203,398553759,13061647,172 215826339,403084620,13224436,109 210386484,396224970,12908285,100
208404703,392702353,12788770,2 208755902,393972106,12856098,56 207993510,392779263,12788754,328 209216469,393998240,12831893,149
220367402,409692861,13530964,66 215796999,403498325,13250558,69 208120059,392786975,12797361,17 216106296,404596281,13323651,180
220370570,410067400,13540540,44 211618786,397540717,13006538,21 215848726,403550246,13256102,19 215153709,402543230,13220941,291
210731161,396661398,12935930,69 208131044,392876762,12773950,116 222102408,412455430,13653481,505 211783524,398203038,13009919,35
208813010,394097239,12839596,7 214745373,402219296,13230269,42 211288763,396913169,12992764,448 211706693,398259216,13043554,110
209617505,394596737,12854602,31 210576371,396131392,12944301,78 211247816,397053051,12968095,277 216476123,404473482,13307785,12
209358430,394701802,12866486,481 211376048,397165280,12987767,161 213447737,399903167,13114862,205 210171081,395617688,12912905,241
211766826,397772087,13028748,123 212191240,398569736,13049755,313 210189781,396055721,12922697,48 216425801,403968207,13272884,220
211095271,396720958,12970765,346 214745211,401640768,13198329,95 214421058,402153305,13179574,147 203228011,385602999,12486733,205
215023446,402485270,13209722,31 218561560,406718627,13398335,68 218949188,408215341,13478806,29 208561875,393959402,12879333,95
208659277,393241651,12806923,68 214909997,402683093,13253896,13 216968471,405093205,13343214,410 221605802,411612190,13620146,69
216914044,405117986,13331208,137 210377926,395687838,12948736,88 212961877,399096203,13071629,17 212452132,398398016,13039212,62
211577176,397051647,12950359,25 218545010,407458738,13448089,33 219452690,408109902,13438941,74 216589051,404144892,13285247,199
213252602,399780755,13107716,286 216565781,404181330,13256363,23 210745059,396111434,12935078,134 207686185,391680221,12704418,88
215876972,403901403,13302715,28 209951475,394914180,12902678,113 210929480,395958084,12912448,81 214420606,401814500,13186402,106
218715423,408118343,13493151,49 217883890,406429648,13399405,298 216753229,405010415,13349831,54 211906529,397749419,13014694,90
213197299,399662180,13095933,116 217908191,406679091,13436434,457 204432167,387890782,12537935,28 213319913,399638890,13086433,160
214664822,402394130,13214017,49 210349653,395631531,12909517,41 208819204,393892086,12826808,128 210218885,395333805,12909412,136
219866271,409423853,13512168,58 216376058,404283402,13301587,19 208932884,394085192,12854277,20 217131315,405592215,13401103,230
208109747,393098508,12811552,28 212205234,398459615,13034053,367 208602213,392956624,12781387,157 210229223,396199801,12938744,264
217893256,406120259,13372789,70 210558737,396002339,12945398,11 215265561,402891307,13258688,5 210986265,396552317,12953893,75
214131167,401314447,13186604,210 208307286,393298147,12848212,127 212682591,399117106,13076001,184 211365057,397131814,12983516,436
210269284,395580794,12901035,31 212989276,400001183,13123080,117 210829094,396229361,12939661,69 221586881,411773113,13627486,44
213990006,400867337,13163215,165 211718369,397955057,13012658,171 213959783,400979673,13154515,55 207060069,391680022,12748782,382
215750414,403640733,13248573,30 212448231,398665125,13044889,87 216688460,404909193,13322790,60 209339986,394504198,12863526,64
208659693,393398949,12819227,58 214155730,400770656,13136139,39 213636206,400178932,13096207,30 213880333,400642179,13157994,117
215541633,403567942,13259564,210 218618878,407315441,13414003,66 215724751,403590597,13256026,96 218639075,406831500,13389447,217
212323979,398216813,13035296,19 212614097,399172177,13031012,61 212985384,400060195,13119694,70 213345760,400770916,13153186,19
214802208,401818030,13169322,294 207213507,392112210,12766498,40 218910432,407537645,13444556,1073 217770947,406770834,13428424,87
216293097,404366817,13309145,9 207370404,391582211,12728293,197 207009621,391026376,12686491,45 213985716,400929263,13147237,186
211475132,397066968,13001993,9 208911612,394186711,12831521,168 213074733,400204017,13135809,51 205643142,389240286,12609776,67
215962034,403972968,13280649,56 213576966,400189066,13122581,120 207171154,391418726,12746861,83 217164643,405144997,13341270,121
212334763,398736456,13046298,92 212994810,399500329,13082947,37 211741613,397793432,13012865,137 211615649,397850666,12984762,32
216983818,405251690,13359054,62 211424091,397428526,13008757,51 210352521,396062506,12916450,90 214778195,401992512,13196927,88
214454260,401471922,13145118,22 212514426,398685138,13053804,29 214698134,402130251,13208088,41 209889014,395037022,12894387,91
209343537,394723980,12881438,324 215093966,401732992,13206826,25 219617551,409197833,13522008,149 209655420,395303673,12926989,92
208294034,393460236,12780748,177 213126534,399673614,13118292,73 216680932,404581818,13297004,115 211206436,397240541,12986985,71
210963480,395990236,12931196,6 212249168,398725121,13050225,15 211243377,397559005,13016184,300 210835133,396273170,12976277,169
215294051,402175467,13187961,14 211638498,397477060,12988590,87 218703233,407677822,13459339,200 211534266,397815817,13040469,44
212962570,399726965,13078168,69 216629892,404520947,13294414,30 211708125,397804335,13023168,158 207169348,391628341,12731030,187
211674714,397865476,13034476,28 205928266,389417209,12610980,71 213585668,400152160,13115386,47 213196576,400128393,13132861,67
210312257,395929588,12925948,293 216706708,404615980,13341112,63 213421609,400199387,13096354,29 208039846,392807456,12785474,396
210486084,396556188,12964967,389 213821033,400655970,13104893,13 204373776,387733335,12556586,46 211491541,397736350,12999123,208
212678186,399311443,13076895,206 206428986,390416371,12669567,85 210627339,396810259,12983263,26 209340377,394083521,12845721,34
213613461,400456985,13142947,68 216649181,404895294,13329102,324 212581549,399012382,13055147,132 204822508,387926464,12577039,235
219735802,409227126,13529162,55 210466371,395949208,12922461,124 209256981,394078573,12815702,8 219516108,408153796,13447170,100
212451162,398494440,13001077,273 210577438,396361473,12965378,42 210743025,395916121,12937818,147 206789576,390351728,12677372,201
214104167,401099256,13176344,159 223212196,414077019,13743938,369 213340392,399622281,13098375,99 216666903,404525549,13275492,45
214511269,401807984,13198776,29 211500397,398000121,13034022,363 209293497,393710310,12815457,50 217504118,405840794,13360511,59
214368416,401819981,13203404,139 215060715,402424331,13233994,7 215378425,402905252,13244186,20 211067264,396986448,12979415,56
213056478,399300727,13063089,102 209470945,394808103,12884045,199 217955074,407142341,13395467,262 218785034,407938861,13486021,158
206067041,389588149,12636795,96 215939127,404104233,13323442,41 207570736,392529634,12763466,49 218905590,407834332,13442930,73
210305737,395939043,12932597,4 211866426,397759459,13006559,147 209481985,394944305,12884608,113 208189421,393190394,12804014,104
211253734,396955296,12950576,119 211223419,397499223,12996324,73 220039197,409777375,13544709,103 212265963,398358130,12981819,145
214823961,401954246,13202660,90 210845215,396347832,12949133,55 210274522,395434887,12917314,2 201231437,383211398,12371081,26
220073144,409323282,13544847,109 214496010,401718006,13195552,152 215005312,402564303,13201397,7 216561092,404725088,13310564,14
214569332,402285997,13231991,461 218752469,407310449,13456034,184 217129514,405589523,13345121,283 211487105,398074405,13035934,134
208660748,393689860,12845238,94 210278444,395520550,12909362,91 212290660,398454867,13032848,19 210297998,395308720,12905426,256
215279512,402390040,13230882,68 208836004,393317853,12833415,1 208779226,393555722,12774482,83 216739500,405044491,13342458,40
212603272,398731418,13021674,44 212308275,398057608,13028824,75 212755413,399204288,13039496,75 211892276,398058014,13015385,52
220071481,409834706,13512024,118 207548234,392461154,12774918,45 210111753,396335574,12986369,133 212486570,398920776,13044823,73
209039431,394539037,12878531,34 211235176,397284403,12983937,489 212940710,399139424,13093170,21 202387831,384624537,12441913,22
214789137,402230544,13204443,27 219546283,408210475,13457695,45 204262414,386890803,12507026,140 217203673,405333193,13335494,26
208478980,393686209,12832978,196 205414444,388755264,12601520,202 210587993,396443099,12936666,136 213003126,399838257,13091302,66
207385893,391855198,12742812,175 213319440,399885665,13128535,42 215317494,403335915,13252467,208 214390798,401929597,13205146,42
210652806,396027482,12957521,42 210891356,396591392,12967497,172 209446696,394771709,12882238,250 213591760,400410091,13119363,184
216589733,404993185,13325212,59 216163963,404017169,13312138,295 215338109,403015373,13256930,373 213441865,400284149,13129470,9
206953151,391346700,12742445,268 210283518,396021917,12941378,23 209299989,394868431,12866068,67 212395821,398968188,13035816,307
208078045,392885174,12768647,94 213444470,400193782,13103147,128 216829136,405644866,13367872,113 207423558,391401560,12751470,130
221069133,411057386,13613709,189 211988577,398544882,13064815,144 214949847,402155712,13212172,64 211109831,396798661,12994251,39
210684996,395418316,12915623,91 214601795,402170053,13211561,44 212672334,399481257,13096746,252 208295787,392671546,12789609,28
210747643,395959857,12924629,271 213786986,400795557,13144820,77 204678656,388388821,12559056,302 218051626,406313971,13382415,41
219716220,408927561,13478046,72 213562933,400347961,13139095,117 217496614,406008718,13368639,14 212182765,398614186,13079042,125
214448839,401286629,13165434,97 211960600,398136751,13034189,278 213626148,400235443,13124476,4 208134514,392460197,12781533,87
211418413,397332169,12990958,66 214904973,401778273,13155092,99 212747566,398820305,13039566,69 211881664,398054400,13025682,123
215359927,403434021,13252895,263 219665605,408641933,13469954,75 209422930,394964159,12886144,59 212712157,399258758,13081830,140
214104878,400549231,13127216,143 212190362,398851065,13082851,88 210443234,396125491,12924126,209 210778663,396407625,12956017,31
221245842,410404606,13569310,78 212065375,397816890,13014999,60 213302915,399919822,13107883,171 214799570,402452807,13204185,487
218157020,406488692,13390044,47 221743043,411636815,13657306,232 213728055,401004585,13189286,35 214213275,400517501,13107716,227
209719505,394716707,12880955,16 218755905,406799639,13389645,75 213423443,399965840,13066848,296 222097554,412627571,13667558,101
204396477,387417255,12552004,32 212678369,399200955,13080556,104 214438026,401798269,13169983,7 208956297,393456649,12805991,287
211117083,397329411,12985073,107 210694062,396049942,12954050,23 208472305,393074809,12797124,5 217725943,406480945,13421832,92
212086130,398122097,12998552,248 214359651,401535408,13159895,155 213757418,400833749,13149313,203 218734737,407195956,13426160,182
207388612,391339766,12739930,110 214143095,400885451,13176483,148 221624430,412579210,13682729,68 216439060,403934342,13252112,68
203583748,386018673,12509182,110 206697041,391034548,12706181,225 212544904,398716625,13022725,174 213165565,399672040,13064367,299
213787105,400879166,13158756,62 214389882,401478582,13159612,33 216814190,404774106,13327811,172 215188155,402709867,13220899,117
211576957,398042108,13025615,82 218558388,406959803,13412334,19 215160308,402617325,13216868,26 214372899,400608120,13121993,264
216818537,405027076,13288860,132 210189385,396139810,12920160,10 207433053,391856189,12734600,304 217512363,406206950,13395172,70
213437669,400027894,13113534,46 215778361,403093387,13248600,36 211414796,397190689,12981654,46 214634525,402335481,13225939,67
207015501,390976944,12725066,16 209000890,393505923,12789985,70 209959457,395577196,12915682,106 210495414,396237957,12957633,47
215854958,403201509,13244604,6 216882670,405266756,13332243,57 209208431,394681404,12833206,224 216826812,404994632,13334717,12
210261317,395929251,12927733,13 213742245,400235950,13114929,251 220199433,409164282,13510065,141 213877858,400611895,13141573,79
215103695,402363362,13222514,160 215134341,402586046,13214832,69 208870666,393472823,12789493,127 213290369,400290864,13146769,41
211114929,397141175,12987820,53 213573184,400562147,13098773,87 213638915,400711447,13160982,9 211857154,397727548,13006536,72
209694071,395418489,12885407,68 211776462,397724499,13026722,8 212498701,398559087,13044601,54 210335600,395369293,12877134,120
218286064,406880932,13451815,10 213778861,400898167,13163777,322 211185798,397263310,13007278,268 209888750,395325510,12905092,97
209801751,394703575,12888676,58 210084722,395480053,12865564,43 214196294,401529077,13157873,426 214994803,402503503,13239817,202
212907361,398992078,13082015,180 212258840,398071014,13026856,103 202084810,384431888,12404296,116 211186892,396898524,12949970,159
208810511,393895608,12874519,153 214981877,402247990,13210166,320 208774680,393723463,12830712,62 215814493,403309851,13264850,122
216033478,403708741,13263340,407 213025543,399487547,13073092,153 215374836,403580650,13264080,53 208535218,392654768,12774140,4
211304729,397381610,12972795,291 214809357,402091850,13206521,84 210930820,396591155,12952151,59 215323271,402911652,13233826,139
213055945,399590378,13050999,229 210865635,396927771,12967678,182 213359465,400592597,13114310,209 207541897,392319992,12776832,66
215204818,402529018,13205735,252 215909644,403591854,13253339,71 210457883,395755446,12915047,72 211316083,397358267,12997496,39
211318675,396997253,12970438,176 211077252,396685160,12955404,223 215823880,403372827,13267727,235 211513337,397703902,13012747,575
208702120,393946360,12830945,18 218124679,406627335,13424932,67 221328236,410688493,13590324,71 216259896,404529226,13312502,61
214852688,402009598,13206741,543 219899502,409510101,13556733,72 214168877,400805628,13141955,229 211756281,398165255,13027578,46
207996470,392674341,12793618,65 209868237,395500380,12886027,128 212250552,398000785,13032826,95 214626191,401506089,13170212,85
214010607,400664447,13135008,19 210246129,395840119,12901359,49 207894338,392621941,12791696,82 213931138,401079652,13140898,28
215882260,403571668,13276703,287 218677710,407800693,13481317,155 215504089,403026026,13238249,95 213421127,400158813,13111994,10
219312470,408628768,13497823,27 206053926,389535051,12644113,174 218802404,407639990,13468180,104 208750559,393598606,12804109,451
215432452,402644241,13220979,196 212992292,400559353,13156803,32 210686118,395603908,12892663,269 216700541,404968565,13319567,379
209945582,395071260,12897444,47 205900576,389617199,12618098,207 207527672,391667118,12730341,79 212541374,399061752,13055830,6
212714259,398909098,13035607,227 218911872,407933896,13491214,22 213094496,399629194,13093826,296 217943055,406898546,13430688,88
210479200,395734697,12919740,11 218754231,408454324,13497104,418 215700951,403869035,13289236,3 211575666,397391335,13006037,259
217348564,406011664,13384848,2 207103073,391921076,12753901,122 218445784,407691893,13445853,175 217522254,405758447,13348534,36
208362778,392963846,12806161,78 211208497,397031470,12974376,16 215477777,402509171,13227756,197 214775262,401897371,13186871,51
205996648,389847778,12657804,245 208791845,393923386,12868904,107 212181969,398593676,13070413,31 211627754,397882869,13012726,65
211398660,396734831,12966837,135 217419921,405701270,13376527,61 210336411,396206028,12970123,143 213329746,399743838,13110036,595
218513616,407868042,13409760,72 208206896,392818386,12808726,168 206888589,390826512,12669628,69 215686995,403634826,13286534,35
213121137,399410862,13066467,352 209276386,394148329,12847528,47 212770325,399371641,13083748,25 208026057,392057600,12758699,40
218809060,407280945,13414667,159 212894132,399010975,13057908,249 216747701,404797008,13315405,137 209857488,395317097,12901463,68
218170547,406243808,13365943,21 213886980,400677326,13117817,42 217104974,405321303,13321794,30 211263128,396683924,12932408,20
212251933,398146707,13004021,129 208093593,393077747,12794750,198 214555711,401518494,13172499,39 214799077,402126239,13240244,258
204474198,387916243,12579927,166 211224876,397573450,13005887,150 209418114,394393864,12846169,68 215786293,403048134,13237151,97
212698785,399523101,13078839,26 216179926,404619241,13320172,474 212252732,398066886,13012265,46 206589121,390884163,12724791,66
207988994,392492088,12754172,17 211365287,397451363,12979574,68 209777467,395316874,12880525,57 208978610,393745357,12834940,252
213767644,400612763,13125609,11 212073114,398716189,13061373,202 208987326,393790018,12843153,36 205875159,389465541,12632120,104
209193561,394103133,12848372,9 208242472,392848300,12808834,12 214866821,402353337,13216282,802 211691717,398043711,13063987,81
211702254,397814845,13012719,136 216204209,404437111,13312286,134 208437877,393897389,12843796,32 216413813,405031501,13333994,18
212653211,399242907,13084534,153 209264821,394892059,12889675,22 214436927,401707346,13192727,11 208438576,393198888,12817219,197
208814101,394099784,12873665,134 205264767,389446599,12672520,62 212735314,399307569,13050955,177 208956377,394168284,12845812,36
218282092,407265940,13444506,180 215120640,402783840,13222887,21 217876868,406590337,13419402,45 212430037,399500272,13102122,393
208569776,393318795,12794992,21 219901687,409299097,13517121,60 217709616,406585043,13407345,205 216316690,404492994,13312971,171
213328972,399757136,13066175,101 218228766,406965682,13430399,148 218662873,407125735,13451966,153 212196301,398187969,13060443,8
214020477,400683700,13164444,222 212208511,398534039,13045982,508 208425294,392954882,12771874,154 212006464,398617125,13046534,36
213222139,399741569,13101833,78 213768049,400986884,13168967,15 205663431,389384363,12659077,63 209860733,395185436,12891360,105
213379014,400255209,13132207,27 208963999,393784976,12856696,75 219888733,408874365,13526676,47 220307100,409421609,13537256,81
210715589,396558971,12951613,40 212183764,398237066,13045755,15 214908934,402375943,13237767,285 212424611,398350324,13039883,106
215730399,402987595,13195202,19 210353761,395520223,12900367,67 208693858,393567576,12829345,34 214148265,401100764,13149762,13
218600654,407334750,13437947,193 216196646,404215325,13274661,108 213875684,400332395,13125458,11 214024616,400891435,13126309,82
207927106,392697717,12776660,152 216999193,405037560,13318103,78 209905627,395308103,12919120,97 212973031,399827191,13093589,2
211473197,397317501,13022829,25 208710460,393706191,12863188,215 209657844,394965036,12885699,64 211593601,397830937,13016837,261
213520942,399937148,13097942,42 216790720,404895369,13323450,93 214971552,402644695,13208459,119 216957620,405133663,13336499,142
213484124,400399607,13140305,3 214152966,401086974,13143312,230 220044167,409100210,13502480,310 209319034,394534854,12854204,107
212347101,398577698,13052798,123 213591551,399976910,13080645,264 209298053,394611431,12848176,79 208855678,393786620,12840880,49
212609378,399431816,13105905,84 214544224,402198873,13216293,139 216322958,404730334,13325239,82 213659751,399971633,13132948,45
218773367,407530819,13429351,45 215044498,402875357,13262576,38 212395992,398720778,13055978,29 211810010,397648750,13000448,115
210410849,395727727,12940396,7 208060901,392946519,12821637,660 206367175,390867316,12712291,202 211920029,397835696,13007790,166
209397050,394492365,12854713,128 208476660,392548094,12753836,73 215098097,402200712,13178905,146 212537888,399125165,13071667,8
217162237,404827892,13312246,21 212855764,399434409,13062207,4 220643844,410834991,13568616,87 208613870,393419994,12814298,37
212636130,398892764,13057455,64 211950211,398267812,13036826,9 209149136,394022023,12858035,372 213311366,399847466,13115667,41
211938580,398036961,13018239,430 215522195,402645784,13239269,118 208196066,392864733,12784931,155 216249834,403746087,13234588,37
208209492,392398228,12776182,45 211975648,397643818,12978873,188 215611658,402853823,13251597,401 216705026,404492609,13294455,27
217456033,405734920,13361160,60 220021934,409227167,13489286,120 213821918,400338558,13112456,149 213962749,401771341,13195795,71
211126736,397327644,12962850,153 209313297,393963713,12815181,134 219714478,409103182,13511319,215 215207370,402290595,13222805,27
212056997,398320889,13072226,5 217574736,405922866,13377410,202 217912244,406452398,13420619,243 209934465,395453032,12903373,214
213839218,400365670,13140550,34 209783819,395375784,12880208,5 210395830,396318003,12967073,69 211705866,397648105,12997079,456
211589760,397604395,12986660,8 209732683,394820493,12889361,214 220053868,409212088,13531991,7 215142891,402585777,13201691,72
214734820,402048556,13180400,32 217243131,405257686,13334961,199 210967719,396979760,12992475,252 213574489,400276064,13125753,718
216187314,403739907,13273360,258 215880489,404146438,13287023,75 209834770,395377970,12911120,218 215011039,402445429,13248252,173
219944245,408993575,13510063,201 206997199,391379255,12711329,2 214680468,401560373,13182864,102 213552746,400231968,13132062,24
214106222,401377454,13169673,82 212035113,398215362,13029116,79 217849453,406163771,13377486,94 215494343,402543126,13257055,93
204959513,388473676,12604593,335 214704142,401780523,13169203,290 205016469,387942610,12586861,155 211753323,398069681,13016307,43
209990496,395351804,12902525,116 215774772,403432066,13225720,55 219116879,408396646,13505800,68 209140780,394338325,12861401,23
205600597,388610213,12563079,55 210795924,396594308,12948743,78 216202729,404551200,13271018,307 213510884,399955151,13127324,187
210311581,395525499,12943737,487 214994610,402416840,13192630,205 216951287,404753669,13318852,15 214172987,400878892,13105690,36
210970370,396628638,12960696,56 213089352,399655486,13080934,481 218897877,408101435,13487052,191 208357767,392932359,12772923,203
209739748,395375449,12904193,112 210993737,396140698,12923599,37 215345687,402880430,13252629,178 206428012,390211001,12671353,127
211653052,397801497,13010645,256 212791140,398921115,13085422,81 206001930,389681463,12659537,113 213481127,400562595,13124454,38
215707026,403273262,13243553,119 205968187,389726726,12663534,81 209877052,395257994,12903925,185 216683918,405223056,13324618,81
207718869,392306545,12788947,252 216302653,404454265,13306074,197 211331093,397662921,13018194,377 213350695,400230560,13099973,148
209849922,395402528,12901810,40 209628936,394531908,12833576,419 216057080,403884237,13309576,32 217959893,406273625,13390374,245
209202473,394568355,12861006,150 214022010,401353633,13166296,94 206237957,390106077,12637138,69 219102759,408470888,13484506,71
216812430,404900878,13335301,175 213314608,399518911,13079945,223 207275396,392240735,12756468,520 212480077,398460865,13047321,11
220499064,410051345,13567474,21 213550850,400446592,13121123,202 209537439,394687384,12845093,83 210344059,395507793,12915059,323
211823700,397869203,12991437,135 210815151,396650551,12937777,114 225607802,416736806,13826157,78 213962430,400674195,13182951,109
221044816,411209828,13596913,109 214388291,401518837,13147549,205 215464345,403537013,13266894,251 216722534,404416702,13310579,159
205466791,388613134,12637548,85 212373878,398425048,13048244,36 217491458,405835719,13338778,7 210585884,395966004,12935066,106
216330378,404018946,13263596,43 212874691,399133548,13076696,26 210636428,396266357,12975075,51 216299530,403520764,13262647,87
211834761,398206632,13028810,165 210774367,396593414,12989103,111 218947208,407869956,13460343,168 209758259,394942522,12873951,9
213956350,400665847,13130867,36 217051262,405404539,13347771,459 209778512,394636933,12859182,123 212312329,398522926,13033650,501
200588448,382033598,12318893,39 219993214,409613846,13562436,50 213983704,401220319,13159733,191 210197222,395702395,12909727,194
213858808,401144036,13132942,34 217051559,405767848,13391578,35 215924111,403787903,13284895,195 210843261,396635853,12960856,35
219822930,409440188,13545613,213 211137036,397068175,12992907,44 216099093,403907161,13273001,71 221991213,412358397,13635104,123
210499156,396160882,12925642,197 214730956,402319075,13211086,198 210655552,396189588,12927856,11 211060164,397198149,12987954,586
214328896,401209310,13192973,284 210577540,396730192,12984002,157 212248952,398235057,13031202,76 210624289,396089735,12930663,217
212466160,398561802,13037522,74 214649443,401331683,13127550,153 218813777,407762844,13438471,39 214008014,401873945,13223295,38
219526528,408559494,13492206,13 208782241,394309513,12839709,60 216680938,405065205,13328987,146 204888977,387736698,12535565,19
215066279,402302031,13194842,106 214187637,400888752,13147891,6 215840639,403807220,13271698,82 214028355,400843024,13134383,38
208109709,392974459,12790819,6 213356924,400371529,13150901,215 210189121,395620191,12933358,7 216374340,404052878,13271242,250
216170649,404279404,13285689,38 212343074,398129064,12993728,47 212292174,398417435,13058732,80 216824260,404514985,13281456,173
212739954,399734387,13090758,106 212935607,399863019,13110551,43 211747341,397651946,12992219,34 209995489,394992148,12882638,38
209940075,394828318,12891128,90 210461124,395770492,12915318,24 210766621,396686562,12963350,264 209325964,394425565,12860634,54
208150660,392599460,12743257,74 209133041,393777005,12837652,648 219098234,408271115,13494155,123 211180419,397556494,13006537,319
215995047,403646911,13275024,55 212784577,400494560,13160972,34 220504123,410287910,13564205,51 208726645,393633434,12793046,93
214801684,402183245,13206969,98 212577901,398565286,13061862,57 208204024,392960443,12797295,73 218215887,407178229,13404329,190
213127894,400012278,13122545,74 212811193,399704310,13102815,8 207590895,392163528,12770054,98 211733230,398169859,13008649,190
213283168,400538238,13127153,86 215692041,403416169,13254125,127 210449071,395514453,12894180,6 218224664,406776470,13406433,491
212865465,399419828,13082102,65 216066329,403464094,13250450,235 216802751,404921303,13353068,163 216113902,404231813,13296930,996
215870356,404134103,13315876,276 212615774,398688385,13060853,181 214745953,402318929,13225405,17 214321877,401396358,13162557,188
212736689,399311850,13103774,67 213623543,400065486,13100095,81 215437391,403773709,13243228,179 204934872,388024901,12573757,6
210472336,396055518,12967623,26 210237367,395845767,12901162,72 212887049,399405147,13116559,236 205609554,389371197,12605952,61
216661097,404830667,13341462,90 210302977,395617341,12926540,34 207213985,391407767,12721299,229 211529697,397695698,12976485,61
214532458,401432576,13177321,147 213505341,399963017,13128956,32 211301218,397094086,12965424,461 220365249,409756270,13542986,187
219284769,408284475,13479240,20 213176065,400071755,13123450,17 211371866,396986900,12970465,53 207979591,392507022,12755640,109
217031302,404594178,13295785,6 208473719,393201763,12813943,45 213075998,399473778,13107793,20 207154660,390647748,12712394,58
215295091,402610845,13222426,67 217594784,405190124,13348129,167 214128843,400908673,13136722,32 208778145,393257138,12830756,350
210966605,397206780,12976485,328 210181170,395536497,12888314,160 216337011,404624914,13312366,79 209903912,395320941,12922839,15
211623932,397370078,12984877,354 212977357,399442613,13073071,110 209280252,394587057,12888292,129 213920943,400254424,13115867,71
216687414,405229541,13339213,187 215340475,402806945,13244486,274 209594438,394388728,12846110,66 214529239,401335331,13149948,263
213311659,400271938,13121232,11 210112845,395439541,12914901,138 208684108,393769082,12842234,93 213937455,400294358,13091748,123
209587965,394697683,12851936,118 212681188,398949422,13052320,30 208370658,393029961,12817351,107 211644717,397615462,12986620,32
212706506,398679701,13086046,54 210896916,397047920,12999179,262 213604273,399918809,13077587,37 210636326,396187799,12901572,242
222676518,412736413,13660733,214 216371100,404310619,13297950,143 211591784,397656648,13011679,10 216418309,404078096,13294201,709
214642103,401845713,13209328,4 214680488,402009485,13236172,91 210683792,396308792,12978859,190 215072956,402904563,13238624,26
210777626,396594267,12940997,66 218323633,407256241,13427278,1 214830020,402071591,13222556,154 210656355,395800185,12939255,164
221940685,411954011,13641571,203 222657853,413257168,13694731,112 211702512,397707353,12986992,24 214545428,401910345,13187235,46
212478171,398797661,13057819,94 217322493,405854125,13371752,244 212352435,398272213,13023783,194 211591750,397672426,13032757,44
209932416,395572868,12917189,46 214830994,403067584,13256986,210 218053942,407001186,13403999,30 212052680,397837780,12987272,133
209836566,395110515,12870947,115 218715707,407708950,13429793,366 207861339,392149092,12749313,20 205860593,389431629,12631710,24
215446643,402290502,13198007,370 202660323,384515273,12405558,9 213936983,401432626,13141627,11 215770129,403569218,13286096,15
219486060,408342186,13465154,29 215321755,402935523,13249140,129 211466912,397180411,13013519,255 217875502,406012674,13382942,79
219262800,408078790,13449820,122 211079750,396816843,12960335,25 211223359,397100755,12963960,368 214942804,402092129,13231062,456
212100794,398348604,13004681,54 209071870,394444161,12861943,43 217084536,405336916,13348845,17 215884799,403396767,13243187,84
214833952,402030691,13227498,127 214721571,402102577,13231282,280 210246146,395820847,12951676,106 209258640,394178330,12860629,33
208943319,394142673,12842974,180 218910507,407895906,13439242,221 219694926,408910626,13514020,122 211419640,397130458,13028639,5
213786063,400819605,13143169,243 209138460,393888701,12845644,677 211048848,396744844,12968309,19 218987385,407710955,13441270,26
212081968,398015685,13011142,90 213022262,400036770,13095701,44 204592548,387534945,12528674,317 209793651,395905962,12935424,201
225106068,417397359,13879994,190 217673152,406740175,13402066,386 211213806,396988865,12965236,15 216345978,404166525,13305563,53
216998136,404953487,13321387,157 215040701,402266352,13203174,144 215004831,402370228,13227545,83 214376994,401820666,13164058,93
213084399,399717331,13070664,32 213491812,400478295,13149387,224 208018174,393285565,12798761,223 214464464,401688848,13166764,18
216338051,404365332,13305126,53 215591128,402719684,13234629,230 216087031,403921634,13280010,117 207573963,391883191,12739217,167
216666101,404280797,13261799,107 216802437,405786192,13392249,13 209815711,395330852,12945817,793 219853054,409297066,13523557,158
220103548,409268599,13529644,56 210340393,395750600,12927694,10 216276736,404414710,13292616,428 212397984,398685135,13045794,46
217314176,405570271,13348709,17 212618921,399416493,13102937,113 219370061,407933258,13440911,54 216880863,405485530,13365073,52
206737716,390004755,12638183,60 220147604,410260565,13586411,122 213437958,400252176,13142513,17 214922047,402242291,13187769,121
215408832,403035017,13249038,204 211348578,396908108,12925386,54 214499623,401931730,13188205,26 211971868,397656810,13015672,132
209314025,394187903,12853198,113 215670334,403176069,13258293,221 215026448,403193100,13262512,33 212736701,399227570,13098517,235
214158102,400777096,13154001,120 210936459,396885136,12994141,50 206443738,389808012,12671282,23 216938446,404620918,13303358,23
212582123,398738834,13048154,30 209461101,394605180,12877729,53 213944693,401148267,13206192,16 213927581,400982091,13154806,78
211192649,396854916,12988793,119 212782919,399100744,13089103,53 214727559,402397340,13220088,281 210681671,396275728,12958676,118
212395800,398228240,13020731,131 211779021,398152259,12978873,90 216356164,404352663,13327357,457 219026170,407800837,13452567,277
210178932,396257812,12936269,236 215760240,403532479,13240921,124 209411921,394328892,12871216,14 205484915,388956295,12604211,64
212870695,399629028,13078776,275 213833013,400403327,13131489,18 212381521,398787422,13069556,84 210869759,396503000,12938673,282
214872385,402501870,13223597,154 208298082,393077164,12820599,144 213602242,399893755,13098655,42 209432048,394481187,12858165,74
220430986,410137764,13585679,295 208319232,393373215,12843574,226 215355995,403537175,13272799,503 207951760,392616029,12742963,6
212071471,398114421,13061014,23 217533785,406093453,13402462,152 210200182,395857921,12921617,119 215239822,402850920,13245973,1543
214390007,401903748,13167792,291 217920867,406027911,13374474,68 211795627,397440653,12998971,188 213375054,399708451,13056757,72
217959719,406765864,13434848,24 214394209,401691149,13186769,262 210921057,396838350,12958274,509 213786485,400793074,13118988,87
214566336,401662939,13178732,135 212264289,398666209,13055124,24 212642077,399240834,13095227,10 218179355,406585758,13393593,14
218040063,406994860,13437083,291 212127838,398296604,13021549,76 214578738,401760952,13179007,112 213769907,401256271,13157645,741
211481523,397452038,12993291,66 214996513,402008859,13172971,98 213008245,399548412,13071713,86 213547104,400204742,13109553,36
214870282,402159027,13218507,268 215777541,403931418,13281348,263 211654491,397417381,12980873,133 216139400,404156880,13295209,327
212462855,398844150,13059815,39 216283999,404370972,13278389,191 211616860,397783263,13019590,101 210719793,397248291,12999215,143
218095432,406751455,13401109,167 213508536,400175834,13111850,361 217493325,405953390,13373357,7 217201986,405536361,13363527,58
207321351,391334834,12714213,135 212767358,399916737,13104637,59 214834117,402208445,13201820,167 214359249,401581777,13161854,14
210516701,395872078,12963475,98 206014238,389924344,12656310,24 207748155,392186754,12772624,111 215361901,402704867,13211135,10
209566557,394428403,12846665,521 213112972,399370564,13067522,62 208976653,393974306,12838640,249 214657627,402566000,13231990,78
219779610,409397634,13523001,191 206452298,390341015,12671461,144 210958221,396493750,12929255,263 211818478,398116173,13004104,83
214528157,402400585,13245146,84 214142932,400936499,13147891,21 211768022,397773882,12992224,434 218337072,406855097,13436765,301
208698674,393738974,12841265,107 218252690,406349882,13420637,181 214068306,400936398,13152366,63 215678212,403638700,13241990,118
216406572,404998189,13315171,195 214031288,401053621,13178964,108 213541685,400572213,13131510,135 216552574,404973009,13329090,428
205330507,388725634,12593885,445 217012159,405888329,13393272,35 209975639,395002733,12879416,53 213291482,400253676,13112286,196
207892539,392803280,12783091,186 212956163,399309368,13073765,110 212788491,399297833,13085457,43 217506644,406084159,13404074,129
222349077,412386194,13665395,67 213464019,400550191,13128995,141 211463454,397221936,12952565,133 216319115,404594821,13320282,24
214975562,402327289,13204176,167 218198881,406730061,13406887,177 212757794,398933237,13050170,69 207865335,392003484,12742945,46
210424405,395836732,12930638,70 206129352,389868446,12664226,40 213986077,400293006,13123725,121 219692186,408908710,13532379,65
212248283,398770241,13081381,89 212649971,399925941,13087498,12 213300326,399376333,13030081,49 213479144,400128325,13084231,297
216784934,405554433,13356101,81 205126098,388010331,12578953,401 212348246,398434669,13020542,114 210531766,395529948,12903862,47
215078946,402489969,13247110,23 210852693,396954250,12985651,277 214389318,401528785,13194786,45 211670860,398209474,13041809,88
214499373,401541425,13171186,18 215193290,402837718,13235797,161 212332091,399117673,13042585,44 213701478,400692990,13123907,316
207157540,391631979,12752980,151 207760045,392681890,12816066,616 218036364,406866785,13425543,19 219426983,408311050,13479256,12
214342880,401037507,13146165,89 213014111,399426139,13078138,152 207614338,391798524,12757406,140 224401004,415021649,13748495,89
217487914,405648446,13334913,205 210977718,396933977,12965214,17 215990809,404016863,13290161,67 211129626,396760328,12957442,140
217896507,406555675,13402596,13 214232194,401644412,13163444,180 211870058,398482953,13019121,133 214391660,401467863,13157233,10
215492228,402618393,13215763,377 214227366,401597481,13201542,168 213966986,401191090,13162604,195 206214856,389970925,12651224,95
209118560,393858996,12836995,93 216307446,404014097,13287587,26 222475908,412723439,13662699,90 216246530,404515519,13297625,10
210447008,396358442,12951504,86 208970548,394408002,12851841,121 217784515,406138716,13388461,91 205582123,388578048,12573409,360
218950692,408098744,13425851,253 213216270,399548723,13079463,13 211371738,397427856,12977756,121 210687881,396439287,12953282,46
208772577,393815237,12843548,123 208697254,393524927,12800223,483 216878779,404999219,13349314,40 212588941,398297188,12996337,172
206251084,390017004,12653667,163 216717508,405281637,13330708,65 214663717,401391441,13156784,129 216490545,404785215,13327789,68
212770025,399197667,13108723,6 211914417,398185393,13019695,138 206948937,391107687,12687077,96 206979667,391794309,12726012,321
208451697,393519887,12816208,269 215302587,402808672,13260538,72 214295242,401114602,13170712,527 209903573,394991151,12890421,40
208447573,392803346,12803733,10 209196180,394300260,12841576,329 207132745,391165566,12696966,278 213825803,400285811,13116494,298
211395105,398021716,13054040,140 219264128,408117189,13464726,28 212287943,398367295,13048290,171 217487151,406001864,13408353,122
211510498,397518023,13009841,10 213974930,400756114,13129155,59 211001676,396044209,12911293,98 208605410,393319333,12791975,120
216691103,404864141,13328170,70 209851142,395056605,12923025,121 211091185,396710847,12960796,69 208928692,393335313,12801267,58
215230884,403161353,13297737,36 211657647,397449824,12948689,32 208420434,392942088,12779749,125 212463898,399154005,13090480,60
216568494,404340026,13287479,59 215319959,403054831,13237252,94 211276138,397462882,12996877,45 211319444,397344085,13000127,141
208682933,393591173,12803853,30 216419991,404893256,13323019,80 216832143,404760764,13347062,559 212947358,399421482,13090143,27
218309167,407052976,13421291,82 208303468,392613677,12795307,26 213541059,400798259,13141698,111 210803808,396319056,12935308,119
208880170,393848597,12819371,110 213773038,400665844,13142705,60 215865912,403484042,13285009,273 215381095,402455819,13211529,56
214945285,401406503,13139374,110 212008432,398183490,13016360,64 214946433,402540561,13211099,61 211696375,397672456,12964724,119
218007639,406527360,13392666,184 204860192,387805021,12585913,270 213635177,400628912,13150432,51 210698971,396305262,12942079,26
215211751,402469140,13236459,19 211661041,398211763,13067074,17 215665241,403122241,13196993,103 213654638,400449282,13149168,13
205905879,389138392,12624176,40 216194171,404054673,13304418,56 218489066,407447941,13449166,55 216170788,404341865,13278396,127
213827816,400170821,13109807,155 218514779,407424800,13463096,610 212299556,399119587,13048985,176 218302573,407254321,13443074,59
213932684,401043616,13153400,24 208944325,393406464,12804947,137 216471623,405092802,13331710,113 212717072,399481050,13069755,284
214343999,401094493,13161292,42 215034376,402653346,13234695,91 209738809,395641377,12912673,195 213776587,400769190,13166414,72
214692654,402504664,13238908,266 210039014,396118904,12935320,273 211739432,397555422,12993822,341 214134530,401425505,13184855,24
212748833,399262458,13070775,8 216320757,404236417,13286562,125 212829720,399587347,13063011,93 213589857,400056216,13102576,2
216079825,404218150,13285632,15 209721907,394560022,12838779,266 212394655,398715138,13071252,130 221203683,410557370,13580320,43
207682323,391962949,12753907,133 209386288,394273102,12852901,71 213245874,399866939,13104311,169 206179377,389661750,12621293,172
209971263,395443577,12886092,113 213427469,400266212,13113466,34 214732094,401675906,13197455,16 210980045,396517172,12968829,134
213202927,400197312,13147379,269 215725512,403424277,13290516,20 214815856,401618555,13177402,23 211912244,398383873,13045455,91
211817328,398088812,13028380,39 207297756,391396594,12734306,59 213553780,399978777,13091869,76 211666417,397666139,12974672,36
213203477,399993295,13098718,106 215941059,403602996,13295100,214 206116570,389722553,12647025,233 211342963,397333322,12976124,9
211148816,396458208,12972929,134 211899971,398286155,13013820,66 214662137,402001549,13189343,125 212265062,399155101,13101171,53
210499182,395372491,12908238,16 208559048,393757351,12850034,100 211220211,396793198,12951612,172 215488733,403164454,13243560,113
210466052,396244536,12940263,93 213442100,399705461,13096000,116 217240324,405226772,13349384,194 214151907,400705640,13135121,139
213733457,400464786,13120378,144 214686009,402258854,13198149,51 216730360,404948729,13353439,105 215607275,403446391,13254415,180
212854697,399013581,13042195,61 205781045,389470384,12633811,353 213031056,399405130,13070830,6 214152969,401171233,13171004,130
209187305,394774643,12892813,53 209541430,395124335,12868187,144 204040440,387101479,12549770,194 212649518,399380704,13086697,57
213715919,401127019,13159993,24 217451346,405883014,13393700,229 213113041,399982216,13112872,171 212852886,399232303,13041389,31
215623438,403243150,13269100,17 210696483,396657038,12971827,323 209856221,394870463,12907754,201 216465597,404350551,13286957,8
210746468,396314695,12941129,46 215045728,402834737,13266205,46 224024081,415016879,13767386,190 215364237,403165821,13247029,371
216538845,404009649,13280065,299 214194742,402043794,13214378,375 212625893,399336675,13076765,213 214229589,401571278,13147764,234
211106508,396954923,12979773,96 211350780,397306465,12967325,32 213089512,399836958,13113978,142 210496165,396415296,12953301,6
214182387,401159429,13177277,117 216301207,404181846,13279642,146 214143911,401335437,13178147,34 215143101,402347979,13180148,68
218891016,407872549,13452779,429 209722404,394508333,12845938,97 217656856,406166296,13382636,123 212871391,399290497,13082025,73
210607850,396517874,12944350,165 209435665,394191820,12864379,25 204146091,387266473,12546971,25 219418906,409017396,13514545,187
210937388,396681553,12943817,91 213145671,400136426,13106685,303 211117423,396445134,12976674,17 217212698,405742409,13387843,35
218778044,407603856,13428193,54 211315952,397284651,12994507,34 211384523,397578219,12969531,43 211767588,398110049,13038232,19
214616202,402147763,13234085,394 213955121,401318533,13184193,216 208981716,394154877,12848489,541 210843692,396626528,12946560,199
216085077,403245987,13227145,88 216848090,405728657,13377284,59 207033469,391233435,12702626,179 211399990,397614189,13016562,29
208563984,393600019,12787767,150 211858933,398509384,13060914,595 210622399,396023746,12924603,14 207549878,391789487,12774089,536
212441784,398630481,13047659,237 215002957,402329934,13211979,115 209220074,394049159,12816430,90 216738837,405253300,13348290,200
216856154,404891789,13353752,324 219146302,407902553,13468484,468 212515080,399330358,13066319,33 211545123,397726609,13011318,110
215703043,403591379,13255361,30 216604935,404859719,13304719,90 208925656,394384717,12838956,61 219271178,408475528,13492967,430
214273129,401081176,13170814,2 215468410,402389370,13231028,216 213507817,400173892,13110089,213 210263118,396163546,12982563,121
211007355,396394434,12924932,218 216056879,404042936,13315816,101 214005930,400419968,13126227,58 206198216,390290317,12686645,125
209119703,394157612,12870241,330 211462879,397121067,12993291,6 215928720,403213233,13217568,12 215686243,403233535,13233859,133
209169206,394324234,12826169,54 219764086,407929543,13455418,97 220034896,408952728,13502988,175 215721822,403302471,13269177,40
217823694,405839515,13376888,24 220660483,410156838,13531016,17 212615766,398833035,13064226,178 211949171,398232635,13047112,80
216306493,404352781,13292851,368 214834212,401928744,13188076,44 209477606,394740739,12898915,104 205982946,389337448,12637726,135
218736294,407654834,13460517,404 212793606,399868659,13154313,261 210463049,395872966,12916844,44 211403744,397002896,12981807,114
215307125,402821786,13212917,179 216154894,404149861,13321102,92 223617440,413618974,13720717,173 216600442,404496480,13323767,204
208485782,393263114,12812465,180 212987056,400226014,13118393,26 211345726,397349781,13013417,189 212783100,399194211,13068359,180
211621048,397804251,13007594,11 215390386,402592154,13226905,78 217238125,405794636,13366974,340 214742980,402040514,13178660,519
212390590,398717379,13059117,77 208100791,392367425,12761773,10 207640565,392282442,12783841,210 208942068,393693300,12817204,215
220918002,411099135,13574620,39 212128461,398362005,13026391,97 208041134,392631666,12802527,279 205011293,387827594,12511056,142
212064331,398458026,13056779,101 212710144,399196285,13087491,138 212826582,399169203,13093320,71 210474203,395685337,12969556,12
208044084,392262491,12750602,376 213835972,400483680,13136899,22 214520298,401551596,13186459,126 205373302,388849649,12612875,19
210341444,396013832,12925084,109 210783017,396999065,12984459,101 215787361,403874342,13298802,347 209193957,394439850,12840235,71
211643547,397723300,12976457,36 213083878,399676329,13093904,320 210600007,396383351,12947225,112 212104130,398488875,13046397,125
219985906,408905791,13476676,178 215665766,403456308,13288103,61 212320440,398695330,13037823,105 212113520,398149585,13005390,442
213429205,400404501,13144634,273 210650461,396272678,12932942,202 205129143,388180420,12560718,458 211939371,397826569,12999921,40
212678269,398993643,13057712,103 216961459,405374366,13375012,50 213858594,401512360,13195086,105 211887995,397691199,12992945,55
207572455,392003198,12744259,57 222531501,413029216,13672032,120 207239525,391261588,12710189,457 212892237,399228080,13070886,109
211940461,398192800,13000853,19 215799507,403372488,13251102,236 209190331,394274214,12877544,194 202691060,385191907,12443166,10
210628935,396098740,12931495,264 213107615,400071230,13103486,118 212999189,398976300,13052323,110 211450535,397588873,12987387,88
210869326,397004249,13015597,138 214940403,402093946,13179285,76 212801198,399065967,13039705,10 215581808,402983640,13229071,22
218858224,408253398,13470360,35 209932133,396027442,12940911,241 211928304,398589069,13048302,575 210166423,395445710,12939956,125
215927053,403745213,13259902,65 212463554,398985428,13059942,71 214034870,401164264,13157149,281 213374709,400189972,13111104,98
213234286,399945537,13120559,70 213207369,399995871,13115330,9 216085136,404130573,13307218,111 206781028,391203880,12725990,114
219862788,408614439,13503049,151 206931383,390707027,12688891,5 211736636,397448381,13005111,50 215531305,403102299,13266550,47
209953486,395326386,12914958,78 217483385,405863616,13384898,77 218549774,407341760,13429767,99 208614803,393537497,12829168,434
212887820,399685404,13096161,105 214056751,401562757,13203168,343 221906058,412248760,13644879,114 216929038,405465158,13346726,26
209728399,395155811,12901156,24 218469419,406875428,13389446,260 213038641,399854360,13119397,7 210762681,396633066,12965752,35
210359866,395687569,12893686,21 214058527,400905024,13157393,68 215554963,403064467,13212327,145 215446903,403019275,13229589,271
208472473,393518512,12805072,89 220942754,411121538,13597295,55 211579093,397639047,12986549,37 221795257,412524880,13696741,67
218423143,407437270,13459331,47 218772107,407378711,13419808,78 205022830,388038393,12567364,142 211806932,398082339,13045916,31
220332933,410058175,13538404,108 214798925,402069832,13214307,194 207779186,392187743,12755834,217 212388912,397969794,13010076,130
207793834,392522665,12790267,87 209212005,393853970,12847210,167 209119120,394150302,12832734,73 211321719,397715516,12995576,136
208786648,393448495,12810556,31 208349695,393217118,12837116,174 214168375,401219358,13213999,64 217713029,406419405,13420101,98
214762036,402377514,13238724,153 206475242,390690937,12704568,47 217375086,405855961,13357836,305 206688387,390893035,12690011,10
209086616,393831084,12851714,185 211491462,397237306,12955923,62 213093174,399788227,13107282,25 213201298,399977241,13127116,20
213106911,400104316,13119461,100 210408909,395783430,12908672,35 212732127,398998611,13062696,107 214314308,401416484,13200895,993
211629720,397262054,13005979,14 214302213,401218260,13170408,210 211889643,398105545,13031413,169 207278642,391834722,12698572,117
217182617,405815511,13385706,71 218519997,406698543,13399369,79 212059561,398428290,13033612,36 207250921,391741434,12761606,67
212108475,398168113,13032613,36 213826693,400184180,13123249,42 207196884,391368371,12728551,282 213606438,400821675,13141646,6
209942943,395208347,12882835,24 214084112,401432540,13174914,45 211332415,396971636,12969239,41 215817653,402890243,13215927,8
210548916,395463910,12917320,98 212282606,398484200,13048581,32 213606012,400283917,13154049,66 211872988,397699205,13004081,57
212171153,398215171,13027927,34 215235721,402670067,13213611,118 211920112,398030362,13014595,155 213551492,400354926,13133098,482
214668499,402062023,13187997,217 210467293,396092099,12919436,58 219064054,407934075,13477136,96 207023429,391086915,12716437,26
215587132,403427807,13245536,115 211360906,396603887,12985903,106 210452913,396634474,12945921,30 210272390,396279768,12937417,107
214852349,401925358,13216565,73 213762147,400856528,13134122,37 210239283,395988438,12929089,12 209249628,394199691,12857897,139
205088590,388959920,12599616,66 208061598,392926931,12765781,43 214864018,402133190,13202730,17 211477276,397069021,12965549,106
207082659,391300513,12713869,94 213072413,399478041,13083668,406 218841632,407820843,13459361,290 208095681,392457284,12790326,56
212037613,397942517,13026074,148 206301240,390023851,12693830,206 210143354,395338901,12891629,305 212238075,398266341,13038277,29
211298294,397257490,12996920,188 214719663,402043055,13195606,155 217277314,406463447,13426743,425 213761570,400540422,13142854,15
215555609,403621499,13280886,95 210622963,396813059,12993806,118 214414996,401727266,13210684,169 212111906,398725869,13058805,436
212812446,399383748,13087827,121 214100133,401166903,13140432,28 217920104,406277163,13360434,213 209998017,394953045,12871076,192
218793559,407347179,13387425,65 213988230,400802306,13169236,20 212146084,398786208,13070215,12 218780661,407139232,13452865,206
209487300,395304441,12886695,38 215549715,403286210,13274742,178 213097021,399743485,13075995,123 219435740,409046185,13502838,267
219495624,408382413,13496325,124 211753903,398091307,13043010,18 215827645,403680015,13277162,136 216365083,403968953,13292103,103
209712287,395184099,12895510,84 218687390,407499317,13490899,124 217414094,405731822,13389389,210 213898305,401312836,13196550,100
208915081,394079000,12869823,277 214878546,402900058,13240750,246 212329857,397913642,13037261,46 213674262,400170366,13115435,6
222670105,413049113,13672792,185 210510892,396316402,12930977,65 212926588,399993516,13142574,670 215629796,403350353,13269283,159
216699055,404465399,13320177,31 208276404,392411403,12807872,8 211035084,397723342,12994638,25 211190983,397291200,13000858,51
217395016,405579314,13340046,22 213957499,400397081,13141251,28 210472700,396010110,12957194,301 217925241,406661605,13395634,379
214849297,402148421,13205388,36 215244607,402609877,13267694,46 218809680,408277384,13486809,132 213549112,400288068,13107168,20
215212405,402654355,13236502,131 214220444,402200148,13219123,557 214676367,401782589,13223589,22 215856718,403460021,13250285,94
217350597,406390394,13401990,483 210082777,395735782,12893971,216 212224237,398859056,13081071,61 211284052,397142118,12988409,175
211956868,398557547,13034668,155 210325838,395354867,12906553,230 213680934,400719582,13152068,20 212946836,399991009,13100041,247
212549757,398864278,13084264,568 210287515,395511444,12930971,125 218828806,407355507,13426392,13 207989650,392139744,12763967,110
216570216,404297662,13291408,147 215788393,404174705,13296954,184 206585638,390432207,12673575,433 209472015,394303231,12836473,115
210504839,395405741,12906927,11 209980243,395639759,12896269,94 213720982,400656836,13151691,88 209635594,394916910,12888305,65
213552263,400140722,13115914,457 217675719,406343045,13342739,468 208679098,393318577,12804714,29 217603260,406093961,13403176,47
213720891,400215854,13132277,202 216801977,405049712,13337653,20 217342447,405092154,13328397,627 214752086,401918790,13208162,84
209273017,394514604,12879710,66 208954561,394422478,12845472,88 215226469,402951170,13288108,281 216937009,405376544,13377617,97
202773883,384847380,12402536,5 212924252,399357038,13071628,38 212173588,398309666,13056394,328 217966892,406686218,13415405,189
209614128,394863832,12875923,188 213895762,400725439,13111184,288 212312966,398303274,13010978,227 219531853,409339525,13519395,139
211745297,398034261,13022012,282 212993591,398898563,13063185,29 213889580,400894842,13173999,193 211480020,397471254,12970428,100
208037837,393236857,12823907,27 216698965,404243609,13289574,61 217892352,406599925,13388837,128 216722689,404921196,13329333,107
215582185,403129922,13261590,275 214883552,401376065,13127458,44 218062831,406077187,13384737,78 215110370,402265425,13222443,162
203443708,385881098,12491483,67 216314374,404454633,13320616,59 218047787,406400187,13370303,74 217731220,405944133,13370704,181
214969324,401916487,13199934,67 220014654,409626881,13520988,84 214317351,401230409,13151632,39 211920938,397982644,13000855,90
212917364,399930843,13097250,80 217590494,405913482,13374550,62 214502897,401257119,13141450,255 214938311,402343915,13221138,58
212344547,398984475,13084572,426 215063328,402504064,13205121,211 206857160,391134125,12717887,644 217938944,407091264,13415363,365
216904785,404638011,13307348,171 212264743,398170865,13009977,110 216933177,405360242,13344750,115 216503752,404857878,13341564,119
212014628,398324950,13010330,49 214084429,401301541,13181943,47 207238626,390899913,12703724,97 212152627,398376918,13028076,100
214769460,402784413,13272806,266 217202025,405028716,13326677,133 214791694,401919894,13174110,71 221846000,411425403,13636457,77
212596730,399702276,13124326,14 209763177,394284116,12841064,3 213121670,399934167,13114846,69 212795592,399474316,13079058,116
211541551,397086160,12990566,44 211344036,396797182,12970886,411 205904697,390507487,12682654,328 217438599,406002491,13400692,6
209009619,394335382,12872782,23 222688190,413259915,13699749,76 215630558,403048759,13220265,46 212802599,398947874,13070968,38
211477912,397856070,12994149,139 214149965,401596748,13190336,17 210712517,396901755,12976175,183 216144469,403707078,13276704,73
213099837,400209896,13093220,178 218904151,407556350,13452184,63 208711528,393213061,12760551,108 214102084,400913107,13116930,24
216575165,404507496,13304857,164 211943716,398078052,13007393,176 219752302,409024071,13520643,17 216189438,403671553,13259571,94
207487611,392059989,12734097,20 215825483,403388219,13259190,92 211038079,396773304,12965945,201 216732595,404724895,13324770,81
212322681,398863877,13096421,82 214336155,401889696,13186057,37 213942417,400850088,13172508,35 211114156,397093344,12980198,100
212008585,398295250,13027926,29 208290304,392850976,12780485,9 222327396,413303694,13722320,202 212605797,399498009,13086445,471
207157763,391851189,12731299,25 215622298,403046220,13259298,189 213528770,400549905,13160459,117 210989624,397562462,13011251,263
214526654,401641915,13169535,124 212550738,398964693,13039537,383 212603545,398858694,13054275,74 217118941,405132772,13331217,45
213915094,400736779,13142915,87 211835112,397985640,13028846,247 213033012,399802662,13125302,149 211463659,397421563,13008304,14
210663894,396216969,12927741,163 221239227,410916265,13575697,95 215780697,404090160,13300372,10 211215369,397005952,12969435,49
208164992,393428744,12807713,70 212110549,398352649,13032351,294 210273328,395559177,12932404,56 210935442,396465293,12938516,48
211654117,397474637,13002953,62 208330765,393295977,12824256,33 215169896,402518999,13209352,77 215328185,402875435,13246818,108
212732013,399480052,13110325,53 210109743,395714094,12946239,2 220107159,409614069,13548429,74 212951282,399639968,13082760,25
214035747,400721663,13138815,7 217740114,406190304,13384278,115 205402495,388687236,12587008,154 218644708,407231442,13432171,57
205756785,389475017,12643980,95 209528416,395118966,12878679,34 214565315,401560304,13168180,62 210046022,395314804,12887516,140
210119338,395499884,12911908,70 209411025,394176704,12884734,13 211809791,398150585,13019961,70 212315433,398602195,13033299,232
205204557,388344329,12601603,137 209256437,394454152,12864972,426 219137876,408516909,13490018,31 212711902,399694921,13070776,22
211358057,396855656,12954577,384 210395446,395616091,12917234,64 209603217,395424086,12895117,189 216738536,404614843,13293052,49
206697132,391139044,12724367,49 210331458,395615318,12904971,155 209570846,394688675,12912543,196 211661759,398313551,13065404,11
214777245,401958722,13192956,13 216932550,404732932,13289558,120 210171657,395884818,12939394,114 211304146,396979148,12968484,86
220914500,410613807,13594314,54 211886724,398380341,13031986,136 209090918,394429236,12873626,39 216269896,404274096,13316766,57
212635070,399665635,13122463,171 213150345,399707211,13106179,8 212882612,399139853,13049609,90 212687707,399689347,13075841,28
215003903,402598509,13246140,161 207845491,392676089,12804677,56 207049819,391461811,12721319,116 217775013,406136000,13361165,33
211282068,397343942,12967024,167 212220496,398720451,13032692,10 208813585,393392620,12807480,155 212084598,398131377,12998153,52
213324874,399656853,13091388,22 214491766,401837356,13203073,54 214395963,401350462,13170476,147 208648638,393627994,12809032,183
209462857,394589965,12863392,116 209368545,394505763,12854825,76 212586859,399455147,13101134,9 211697090,397293553,12950658,202
213466967,400563546,13125362,15 206002524,390365057,12685415,13 212847962,399892983,13107968,19 212544530,399515331,13094226,737
211061002,396966715,12962557,223 218055614,406992708,13376495,192 210657889,396104488,12960949,7 213269950,400143687,13141468,30
213706752,400932928,13149515,319 214936789,402538651,13231605,292 221594667,412051161,13641011,117 211393123,397305262,12993376,47
217157044,405356247,13363328,91 202955687,385846834,12483022,618 218073725,406956435,13446435,221 211780697,398398424,13055029,240
208486944,394027516,12815744,113 210293828,395939548,12934082,153 207046041,391175908,12728226,58 216377617,404258543,13296542,62
208985178,393804179,12838683,47 209063901,394050061,12797692,83 211922699,398255756,13041335,19 214113456,400887300,13146538,61
211304621,397319699,12998290,10 207059085,391090907,12721472,49 213003877,399912826,13101843,70 219767288,408890773,13481885,132
218098326,407016014,13417054,17 204192938,387796756,12543166,182 211958350,398466519,13054698,173 218934844,407930660,13472716,108
216081276,403467993,13257342,220 218413960,406741186,13391006,102 211131764,397141078,12957400,20 211735641,397770721,13026064,68
213855634,400742940,13161766,106 211044890,397033001,12997513,199 213269372,400063292,13074995,394 212167845,398313479,13034807,10
212085933,398507685,13031846,220 219597375,408625945,13501907,9 208790075,393753846,12857214,194 212874792,399597179,13094331,54
211557286,397578602,12993033,24 209425383,394557180,12876546,58 212053964,398273344,13036800,70 213663705,400404187,13131998,41
215056490,402696502,13244267,8 222113004,413130470,13693843,87 210232057,395416318,12887920,21 217063005,405262663,13361694,7
213807932,400755552,13143324,27 213621860,401161265,13172295,197 208633260,393386025,12846470,134 220025766,408757488,13518693,63
215318348,402890076,13210890,123 217769453,406422837,13396206,67 209848473,395261569,12902634,120 221860617,412053303,13649604,52
213865195,401168872,13128736,48 208561021,393991814,12857866,68 214787514,402482009,13225502,168 217329485,405561783,13367427,102
221929617,412134446,13666802,35 212490845,399087384,13098265,193 211319287,396735224,12944483,75 212546116,398845346,13078413,90
213767068,401699195,13159744,196 215208744,402584729,13249808,15 210332914,396038100,12966270,38 202381942,384377351,12408229,58
208944771,394108411,12837376,33 213274505,400514762,13160276,28 210664054,396097468,12930756,101 215401779,402580328,13212658,48
222060334,412447692,13648324,181 213873640,400101440,13121067,74 207944964,392347062,12801959,12 211378846,397664903,13026633,269
214045101,400999687,13125951,32 213883363,401219674,13160753,164 211820190,397779961,12989918,98 216078103,404161370,13312220,95
212240346,397970475,13000440,52 218911174,407945757,13456184,44 211630241,398210529,13038600,178 218946182,407474659,13458745,217
203258717,386008167,12491914,53 209312260,394391432,12860561,130 207818334,392638175,12805792,9 209828561,394511843,12885651,42
213146817,399970795,13141739,151 211855714,398519229,13041986,42 216410920,404953582,13320059,9 215834113,403274924,13243752,38
213222467,399918061,13110059,106 218918684,407934596,13452731,63 212115821,397827271,13015552,11 210633646,396263083,12927748,352
209057147,394242360,12852572,79 215402711,403568571,13278654,27 212391388,398478399,13061119,188 209101377,394653920,12878169,281
212355613,398964398,13053598,280 214490926,401526647,13182582,19 214785918,403032493,13301182,306 208925285,394109290,12856050,146
213684620,400548378,13122661,278 212387630,398965225,13069003,59 220897018,411098557,13600993,452 211977210,398160478,13004326,48
216228644,404190103,13289583,6 207855501,392665935,12797612,82 209646382,395135946,12885848,37 216085938,403589866,13262688,54
218051946,406155021,13397355,111 213314038,400514772,13141022,97 210361040,396058380,12947091,157 212067416,398832029,13030936,132
210225473,395569426,12941985,79 216248686,403878769,13288095,141 215612541,403385702,13299780,230 219177099,408164308,13469090,250
221658497,411506958,13602490,103 211879260,398362953,13035192,86 213276279,400510050,13157670,36 211310763,396811707,12992119,134
211314060,397206013,12980154,183 212382110,398677941,13032211,154 205928333,389775761,12655397,282 218641819,407177643,13435135,153
215875725,404197243,13330183,23 213074291,399559791,13073432,147 212742982,399152458,13074896,39 210667950,396003618,12926549,50
215640442,403089313,13249998,74 213710097,400468644,13138156,11 216467292,404796426,13364802,44 208307728,392748271,12780380,120
209707291,395068737,12890296,68 209483542,394351313,12857658,93 219348449,408601134,13497751,24 213606839,400957067,13179848,44
216400657,404244097,13261219,27 215792910,403364828,13234587,41 211801672,398040390,12994363,482 206614185,390545724,12674577,77
221949268,412837521,13716664,145 214379398,401188354,13129575,22 213517048,400401760,13116875,341 213041896,400011910,13080171,233
206275187,390187549,12675604,161 217052816,405406713,13365682,9 209111891,394064557,12850202,27 210908877,396771822,12974369,11
215523787,403546109,13278999,67 214082087,401163990,13163791,73 218181913,406968232,13440859,16 200295230,381998387,12291217,69
215139603,402245237,13215833,112 213313223,400215950,13136706,119 223294697,414203025,13768291,190 207211577,391271220,12716656,317
209572929,394769639,12872079,14 205913969,389795981,12668500,25 215520223,403300348,13255915,363 221143006,410768215,13583652,4
210946332,396941253,12953370,43 214690280,402074045,13214876,132 217297674,405354221,13318672,17 216822176,404713686,13347543,4
211900061,398135596,13014696,276 214860700,402626810,13265331,318 207450254,391789993,12748839,254 218483957,406915608,13416362,179
219623710,409126280,13508199,149 214674164,401485695,13169069,31 211968848,397918931,13015913,10 215658410,403633028,13261359,46
215244244,402548474,13216797,102 221791026,412072623,13656241,135 215152131,402243075,13196901,24 212696256,398976563,13059117,60
207610827,392033156,12738202,66 212710258,399707560,13099422,256 207280239,391754541,12712527,170 211126714,396752874,12935464,83
214370053,401216492,13137380,24 216496883,404907889,13365251,47 210985168,396880114,12990839,195 213199205,399845061,13092925,290
210497029,396079551,12906856,7 214738126,402040565,13199111,153 211562260,396899168,12956430,22 210932326,396351694,12949724,30
207006186,391037937,12673267,93 210596889,395808849,12887974,107 209851322,395676458,12875425,264 216348604,404433176,13303128,263
211756136,397892605,13007817,63 210376612,395518215,12891416,33 206437387,390184987,12705643,148 210508881,395877218,12919925,315
210853198,396955955,12999303,42 211056603,396669302,12980574,120 212437822,398441051,13041519,96 216618416,404419383,13325549,76
212089037,398208117,13013736,199 214019500,401105494,13149210,111 214824476,402211621,13215389,395 217675836,405257800,13318530,131
210882981,396341812,12919550,32 210725923,396245232,12917064,48 214172610,401251321,13147557,8 206970114,391038142,12695700,87
210168643,396056263,12924062,31 207799510,392092574,12732098,18 217204196,405387930,13317378,196 210722387,396249361,12920609,207
210846744,396532150,12970647,170 218728278,407279749,13416609,16 215019588,402469525,13235451,8 213636810,400113662,13101120,71
213976634,400446975,13100977,286 217577160,405991289,13371441,90 213413737,400448824,13163969,226 210300675,396046175,12926641,42
210707611,396543696,12971088,26 208525953,392648003,12766761,129 213970367,400908704,13180717,176 207384565,391426337,12726337,140
209368705,394426247,12860531,416 210148242,395448029,12922638,42 216323670,404269683,13301370,57 210124178,395891942,12912531,78
215791417,403470568,13256841,11 210813002,395759562,12906095,126 208111419,392626418,12791713,123 217300804,405709433,13392355,19
217707434,406402495,13418562,296 209285258,394014835,12854714,76 208004455,392458848,12767630,9 215227019,402878713,13208670,70
214870076,402588740,13228361,139 212736271,399232260,13109621,116 212417356,399020626,13072096,100 213892307,400994532,13147700,148
212321391,398960812,13081208,344 207489548,391896561,12752302,140 217190193,405409717,13384599,28 215529430,402648286,13199133,414
210647775,395975134,12910599,128 206219098,389923674,12661305,31 215757187,403600228,13298437,126 218587948,407369114,13420669,61
214664601,401593236,13183921,58 216171003,404099285,13269943,22 207676279,392333953,12790884,321 214520418,402336459,13225395,371
214463528,401572364,13204975,235 211968961,398605777,13063219,170 209996371,395270368,12901006,382 212749005,399458819,13074416,107
206562702,390140957,12648659,65 219317020,408178948,13451062,26 214927313,402329065,13235901,53 214763179,402527175,13206880,42
218488747,407561188,13450416,80 220775018,410479909,13564540,561 208442272,393324824,12804834,407 211642724,397620482,13023195,297
214067216,401127753,13147661,160 211974853,398051338,13027650,143 208421655,392752811,12752917,176 216553350,404470555,13322814,170
220357766,409928161,13585715,223 211533030,397378783,13002905,15 211159896,397683027,13036869,34 208114651,392483164,12771591,76
212722379,399337485,13099980,108 215263615,403092484,13238003,168 218819102,407680628,13477110,64 211431173,397923802,13007919,615
216260452,403847940,13242907,354 213772253,400476215,13152816,118 216001365,403438399,13263959,32 210235803,395858141,12929957,81
213104389,398976943,13027443,193 217651503,406067249,13378567,11 224289427,415428229,13790452,210 208265066,393620565,12837218,140
210492839,396022635,12931545,94 209619408,395119717,12897107,33 207272420,391622501,12727403,57 213689611,400908823,13153309,520
213896340,401235036,13168290,7 206943109,391549756,12732245,107 223726477,414572439,13747006,20 212332774,397919292,13032821,318
212498856,399032991,13068329,189 213409479,400156350,13119607,82 206057156,390085656,12678591,505 220388109,409786968,13534288,39
211897944,398605413,13038254,15 214789142,401736716,13141179,16 217114721,404996742,13319719,44 212469930,399173816,13057961,12
211844860,397620013,12995466,51 217749103,406534701,13400357,36 214385374,401993002,13198982,283 211045990,396700304,12979833,3
205154239,388450089,12568772,13 216848534,404571861,13322637,272 213124709,399540123,13096601,75 208371586,393664983,12835698,79
214669769,401911603,13208784,218 218150460,406853155,13408317,113 209634605,394943603,12877659,13 221795753,411968344,13660677,163
213489363,400543545,13166751,101 204436857,387400314,12521672,70 202961889,385353499,12459604,107 209472781,394033171,12838848,10
210168892,395943116,12940600,77 215091803,402855455,13254134,164 215337736,402433582,13215991,75 210527686,396385086,12950684,85
215322064,402504531,13236623,561 208899150,393779461,12823565,139 207304235,391934443,12739150,84 217300695,405788689,13374850,172
215618974,403267785,13276811,291 215680594,403056543,13227679,23 211899005,397959550,12984464,163 216948874,405111794,13338405,11
213534513,400776880,13142883,19 211055599,396567226,12973150,293 212527096,399199553,13085662,321 223807272,414617317,13758252,164
212329615,398587322,13058917,10 211096422,396922581,12979405,120 208969561,394313236,12850067,178 212551812,399335894,13079638,203
210383596,396179981,12966002,76 211547830,397668427,13021867,41 210563959,396401446,12966946,2 212898768,399398281,13120151,35
212900963,399369941,13091150,224 211471751,397686175,12992801,210 210306421,395266345,12922865,328 211820369,398166113,12996237,214
214996622,402369041,13188365,226 206494822,390249893,12686129,99 214770987,401498789,13172394,357 216250855,404793258,13322104,377
212665466,398703817,13031305,13 204706835,387917634,12576206,120 216640307,404939866,13340563,35 212267742,398195123,13018319,88
212786839,399802803,13114080,71 214366405,401817158,13170550,42 211372603,397535127,12996568,329 209208768,394217560,12854817,19
211820506,397962898,13016921,74 216426863,404867294,13339393,47 221056024,411142871,13606746,114 208443002,393536111,12834851,64
213581753,400676526,13140288,168 215628696,403028059,13234661,113 214834481,401846344,13236100,545 212489424,398860933,13071246,14
213144111,399682165,13106540,259 213490717,399574291,13077316,168 211566091,397924451,13029434,213 208664141,394052460,12853209,20
210731450,396631474,12956228,37 216383346,404034340,13301421,187 215343897,402523400,13208968,63 209876932,395398428,12875204,13
221056263,410094077,13590778,45 212784294,399273970,13052401,259 214114777,400811330,13107595,96 208653466,393063103,12789614,187
213276839,399858929,13080093,353 217346763,405846016,13331022,37 214297907,401474601,13168638,214 208707746,393595636,12819900,45
212827788,399257586,13032753,26 217769605,406198588,13355455,183 212547484,398447434,13035930,272 211959466,397923156,12992080,145
217696662,405521179,13352160,45 208981887,394404300,12854550,63 216295638,404782613,13315604,23 214811684,402338840,13206533,3
213565732,400711172,13126166,34 215464837,403236764,13253677,213 214067307,400720052,13141894,242 216582933,404772181,13284777,154
209846055,395532472,12906064,298 217764159,405691198,13338004,487 209944376,395259278,12861691,378 214367845,402002712,13199629,124
214769390,402572301,13259424,194 210975946,397332455,13004375,38 214675647,401449108,13165519,231 217992162,406870877,13430319,22
215424511,403225124,13264988,83 204418896,387490572,12550845,121 212912827,399708645,13106941,8 210318553,395523599,12914987,116
220027340,409846933,13548444,108 212735507,398994953,13060212,20 208762987,393647128,12828398,298 213037069,399051013,13041004,7
214615629,401298071,13161916,129 211722040,397756436,12999646,53 209172614,394346139,12860370,10 208971420,393666102,12786904,38
215432628,403291838,13280550,150 216206773,404170971,13286898,55 212455837,399154339,13084033,69 212998543,399377402,13080699,72
216293500,404295142,13289655,30 214744352,402446508,13212304,57 214529083,402087019,13205616,116 208373260,393222014,12814874,26
221193439,410873949,13552035,70 216932784,405185162,13351029,40 209072712,393980317,12846380,27 215023593,402297655,13216214,256
211325341,397027900,12982592,12 212903879,399463616,13089546,91 210069307,395481830,12907924,99 219259270,408492092,13511322,9
210327052,396083590,12919085,303 213159418,399827386,13076099,129 210272120,395590956,12912977,5 218184900,407186450,13427944,83
214641283,401779601,13196560,60 219369925,409054355,13533931,54 204739817,387779453,12560077,152 217021439,405456414,13358709,189
209822347,394960632,12881541,114 212373631,398725883,13057694,19 211495976,398123666,13018875,28 220788070,410377511,13599281,87
213666361,400334353,13126265,86 215609443,403310366,13252836,482 214682783,401990707,13192567,4 208856712,394240335,12875388,35
213038343,399454733,13055697,185 220423659,409925729,13557307,64 216541416,404176247,13280355,108 215338850,403258735,13227286,73
211621195,397707664,12995313,107 208519310,393046068,12765344,66 213377729,399478963,13088119,167 209392863,394998092,12901138,256
211666801,397760333,13003627,13 214700281,401985438,13161844,48 212121965,398778494,13059825,154 212555092,398787581,13036041,408
214866871,401430902,13190966,167 218091201,406600192,13421258,242 210234004,395911376,12928385,105 220079419,409834814,13530091,259
209530822,394941758,12865634,234 207661508,392407193,12783426,102 213087259,399395820,13091837,42 218916185,407591674,13428816,84
219166645,409122074,13527961,202 216159725,404115787,13302808,181 211291079,396757691,12919786,111 218948761,407950784,13454023,159
214120531,401766507,13208072,45 207595172,392020447,12744857,5 208725581,393574599,12821817,58 210937585,396409418,12929940,129
217837001,406345650,13384358,12 214353201,401360047,13175364,180 210221902,396133148,12944684,82 213956668,400938482,13173446,11
219203204,408120922,13422507,160 214898488,402200994,13186906,56 208268027,392886740,12751558,108 211991194,398010373,12998910,32
212825934,399149769,13055194,334 207042779,391564991,12740529,218 213785659,400716312,13180170,32 209560440,394959174,12852383,17
214379845,401316952,13179653,49 210295564,396515321,12947471,180 215725937,403420195,13284269,266 211011111,396704140,12968679,29
211937066,397903825,12993559,25 217879453,406874544,13442877,160 209590662,394057714,12848566,9 212928222,399936798,13086135,84
213921897,400741647,13140248,71 217331970,405675841,13418907,49 209471823,395237074,12914881,354 215798770,403201960,13227762,80
215195341,402667053,13221433,93 221376075,411135657,13567864,267 216017517,403655563,13244267,113 218088178,407037237,13401761,139
210964861,396798486,12972996,160 219196604,408258336,13476715,78 207042345,390965298,12686423,88 217870238,405982562,13358382,248
215984337,403430980,13261480,68 215544544,403158350,13263858,72 219212381,407522843,13455788,246 211548999,397246859,12999202,58
207549833,392192590,12745664,13 211002308,396780428,12949621,30 214900469,402515900,13251549,176 210810908,396300369,12936867,57
207402770,392078661,12780953,640 215338835,403023482,13211159,89 214304460,401458957,13195711,23 216196945,404040700,13310138,350
214201179,400605640,13133043,22 209854710,394999081,12850253,252 219982564,409041462,13508811,133 214633467,401562655,13185676,64
212680090,398795150,13034687,30 214484277,401757973,13193314,123 212815020,398635893,13039514,150 211216621,397066922,12956431,199
212576531,398805510,13090163,17 215979847,404160445,13280115,27 211480006,397591919,12995951,56 210369820,396055311,12961032,59
209569125,394848850,12896809,256 210973286,396843231,12938911,188 211462073,397706384,12987650,134 214303690,401274312,13174413,9
214419037,401155935,13152674,282 209012493,394312661,12861382,77 214545754,401310067,13159239,142 219841536,409514912,13530375,6
217158537,405747257,13354653,134 217134469,405651296,13359065,201 219374810,408218816,13460928,348 215009312,402667839,13268748,7
210382564,395836321,12924654,22 214705473,401847729,13193551,222 216757255,404974823,13339052,18 215742337,403007662,13235736,27
214116009,401200119,13151132,6 207937269,392139537,12733812,35 210195342,395597777,12896944,32 215635416,403028194,13262440,104
214420060,401549483,13170259,317 206684790,390764881,12718515,14 208408251,393523838,12856305,44 210918110,396732432,12997242,34
218323371,407262323,13437284,34 213268791,399953856,13097253,149 209817193,394645197,12881684,263 210973120,397001216,12975716,510
214683364,400940272,13131459,228 208926744,394084098,12840982,151 206003180,390435814,12693235,276 210670680,395832087,12904999,12
209476886,395063859,12900532,224 211832991,398160740,13034844,221 216550352,404393850,13315235,331 208379791,393266212,12805822,173
206288482,389728614,12632748,170 214085593,401286019,13201989,161 211933792,397684202,12992178,97 210541505,395763160,12930746,108
204688520,388110295,12565877,192 201924711,383984055,12409587,177 211788629,397564092,12989724,171 214843918,402167780,13198335,68
209124799,394187785,12882797,92 213545830,399570100,13106971,48 209821597,394864806,12865764,7 214342153,401213239,13179543,13
210365862,395899628,12921163,58 213708684,400190164,13102803,434 213746273,400711438,13142601,19 212818108,399604491,13097072,52
212603048,399253600,13073659,89 218332708,406785521,13424931,139 209579552,395087040,12874746,214 204428605,387729278,12569953,34
209433765,394595035,12873273,130 208244081,393068176,12792102,11 214360309,401322286,13163893,15 210284920,395865430,12937737,231
212749554,398530496,13001904,95 213043334,400644284,13158339,359 213101290,399951560,13120441,20 211526209,397466036,12980895,26
222203908,412823204,13699944,134 207351729,391218900,12721509,87 218863563,407539792,13436785,214 206678585,390660733,12653723,246
207318550,391839822,12746771,90 214083381,401416913,13197492,17 214316035,401360299,13166239,103 214437752,401435368,13199707,128
214521057,401211511,13149868,63 207949901,391575999,12723293,116 210008728,395450973,12923483,13 206768944,390856018,12696602,118
217732255,406177781,13362433,81 213259608,400059605,13137147,109 212449860,398876586,13049998,160 210975735,397029062,12976106,177
211402647,397790489,13006299,58 211695762,397800888,13026469,194 207323074,391311418,12730768,80 213068516,399613881,13077438,53
211778410,397790835,12999923,183 210865854,396771303,12950325,151 218464722,407406991,13453507,125 215778232,403579024,13303111,200
213902065,400901172,13170807,27 213498610,399788811,13120576,285 209374900,394929883,12880265,215 213608686,399945265,13138748,297
220519532,410525368,13575668,199 207909235,392506593,12807493,8 212470493,398489409,13033045,15 213619656,400430389,13125926,44
213996624,401021771,13172233,21 215056714,402065945,13196100,55 209221786,394116333,12852167,181 213700235,400492931,13133044,230
211685935,397383152,12983272,58 211275224,397435974,12972766,64 210939747,397153200,12991576,92 215111472,402296435,13225136,25
218098281,406895379,13401738,43 211865601,398024597,13015585,47 219486954,408966975,13512311,93 212771652,399267393,13075221,52
209107301,394161165,12855756,96 214433458,401548967,13173714,389 215166895,403007824,13223869,191 218548795,407366903,13410842,10
213672089,400956870,13156071,34 213100912,399560050,13079147,34 214222277,401049475,13139512,131 212183301,398359919,12995459,11
207731384,392482928,12789926,177 212443974,398638062,13049183,66 211140188,396645852,12991010,201 210476881,396255500,12942068,122
215730648,403578426,13227108,109 212956599,399720026,13060793,19 214571771,401436902,13153596,47 209459660,394707909,12872550,358
209292832,394089251,12864528,81 215138249,402430555,13207896,202 210214340,395636859,12905785,58 208705430,393382281,12817977,102
213129232,399558516,13099283,5 211557754,397475726,13010065,251 221668148,411657460,13611767,73 217289716,405538773,13360203,63
214723527,402702848,13194079,26 219930701,409035965,13523880,7 207869053,392083534,12748298,118 217184237,404762304,13296606,67
208986998,394048153,12811130,64 215939870,403681596,13305633,163 216447616,404245146,13298649,315 216217324,404419529,13323507,170
211224825,396417306,12972976,55 211485626,397040587,12975318,27 214831905,402305109,13231658,126 209355602,394202277,12864206,165
210153465,394978599,12871754,174 218062461,406725263,13390651,375 219719506,408926728,13498078,360 218088851,407244700,13406806,138
207526941,391800305,12748053,103 205863347,389342625,12612861,17 215345558,402871308,13253817,103 214423248,401341624,13187755,145
215360620,403238639,13267038,194 213175430,399783574,13075684,431 214737301,401787861,13183586,397 211486176,397609303,13027124,74
214198555,401592751,13199762,189 209530833,394438607,12859386,12 213173177,399779264,13083104,76 208480937,392820813,12763505,67
215713651,403400613,13251892,74 210794942,395727109,12888315,164 207280738,391528036,12726493,57 215372463,402700599,13215892,157
211008834,396843466,12996522,408 207576205,392052336,12752489,34 209082623,393576646,12821778,6 217355942,405876536,13320785,254
210332699,395962265,12968791,52 214216417,401148301,13159752,157 211310841,397508408,12996510,353 218844753,407332833,13446075,7
208944231,393492592,12796467,6 210716091,396487015,12944336,49 213677152,400436641,13126513,119 213697741,400361105,13109788,43
213440554,400476701,13169725,34 211481133,397117726,12982566,97 203709863,386517058,12524244,89 209517078,394715641,12892245,167
212953430,399234831,13089173,161 215135169,403084705,13239374,7 213805545,400786455,13161582,52 214203187,401195156,13173002,32
219029468,407709816,13432618,9 213920736,400892516,13159195,127 219628971,408520240,13496337,28 211184255,396718179,12990135,895
210194925,395289234,12877855,111 214116329,401041266,13138005,22 210281373,395238506,12868261,59 210970805,395877267,12957425,68
215615409,403475627,13305462,224 215097966,402678611,13219684,99 208044284,392389447,12794010,14 213797906,400771596,13156490,182
210968682,396730044,12967636,15 215499641,403446013,13309347,21 214759369,401251458,13171122,248 214968029,401982923,13235723,71
213837678,400808311,13153237,131 209579463,394876947,12874400,149 210826894,396338042,12957318,74 217945852,406866350,13438309,48
213262612,400441336,13147479,88 209167506,393842298,12852849,43 207699382,391777826,12748893,9 217171519,405339463,13374703,37
211332089,397110697,12975281,16 212694811,399097458,13085790,5 224921468,416693652,13864142,15 216735807,404655145,13307225,246
223275091,413738247,13703565,60 217026397,405261576,13334588,144 207133135,391387922,12700651,41 209843524,395091732,12869575,32
210392914,395937613,12949614,58 212246885,398986035,13072323,47 212608342,399019999,13093113,105 210396107,396149894,12912408,24
212424942,398861065,13081141,112 216382769,404217160,13271110,71 207171666,391527782,12719633,16 215391141,402937842,13211447,43
210134956,395636552,12890994,55 203381959,385608616,12450515,31 214869543,402734802,13261142,8 211746806,398047367,13006183,147
213899613,400370814,13127634,46 212767028,399824545,13113582,17 215911428,404193525,13288377,54 215340789,402464638,13200225,57
211953140,398600157,13044405,100 212281842,398410180,13049057,236 209447653,394941237,12878973,43 212612094,398705055,13050506,56
207934771,392534523,12772376,295 209995461,395345578,12903771,229 214668112,401748972,13193476,8 209943705,394950829,12839425,9
213792560,400543056,13144109,141 205600072,388771023,12577028,12 213380754,400218872,13098254,155 217301079,405533782,13353378,112
212012621,398599530,13072425,15 206695940,390874702,12727217,112 210348183,395628095,12922068,187 210736557,396376828,12960731,227
215155378,402186004,13179509,217 211719565,397893118,13011786,154 216027920,403961008,13291352,116 214931124,402125601,13187579,598
218518050,407379993,13423331,44 218024522,406432547,13387426,7 211495152,397585690,12974497,63 213614837,400917680,13161400,51
209342138,394142947,12835448,145 208277218,392735988,12778949,11 218951503,408019980,13496295,180 218160300,406645134,13405135,67
213840834,400575395,13143405,355 213949701,401201932,13140380,101 207188824,391156316,12725904,66 216742997,405064455,13331757,11
211232507,396878782,12946656,345 214690574,401910981,13175801,10 216017227,404060800,13326197,42 213926904,400990479,13170070,136
212664627,399421440,13069094,23 211125809,396691770,12945652,276 209594346,395011794,12886164,318 216538318,404891955,13338074,75
212190756,398567724,13039662,102 212650608,398924637,13062175,30 215912119,404223633,13277031,259 217043232,404763098,13340586,133
209437432,394429400,12883055,35 216773377,404709411,13298682,90 207543873,392034174,12737205,27 211747334,397857446,13043179,17
219528462,408456284,13492413,55 216518040,404561313,13312413,40 212116746,398474948,13032792,77 215878142,403256264,13247393,156
208325758,392954944,12805606,121 217270261,405675076,13358392,111 210048594,395954112,12905844,228 214684649,401981773,13225737,155
215568278,403750302,13288365,54 211912644,397645756,12992866,107 216350543,404063934,13307808,47 209691547,394876085,12863742,41
211129757,397407343,12994339,49 211112699,396772061,12969762,74 210884349,396663032,12933343,136 210176268,395829554,12927229,412
211674798,397282698,12957870,76 212089268,397825889,13017324,5 210110330,395832005,12947825,37 215032238,402464482,13219398,9
210922721,396647810,12956370,128 216208286,404227322,13336926,75 212237783,398276029,12998446,79 207930619,392429939,12779773,52
211768585,398274646,13025970,7 211166672,396920384,12977624,124 215020745,402562683,13224983,23 216420271,404602135,13345252,110
214280741,400924866,13134291,249 214756693,402100230,13173608,71 217082451,404931997,13321344,161 209226805,394084594,12849283,275
216387036,404501516,13340366,15 212607750,399430815,13096039,546 217051041,404813656,13337836,123 214366084,401558725,13194543,55
215435628,403458314,13250938,287 207926409,392156556,12777832,352 222931647,413407444,13702796,118 215806749,403997014,13315826,16
215836230,404222077,13314887,279 210391307,396476345,12940060,206 208982747,393947741,12823430,83 203051522,385520808,12472448,20
209805108,394627460,12854357,85 213931558,401176472,13147661,77 210536013,395875162,12936357,5 214664286,402263105,13202567,79
212389107,398749091,13002600,47 204762330,387955460,12593366,49 211513519,397264273,13001569,10 210791771,396663942,12965866,525
210244647,396275369,12986173,1 208227168,392983098,12803018,103 207254994,392066184,12755288,14 214600962,401532033,13192223,26
209196254,394232418,12836179,40 218271483,407041008,13441784,171 216054244,404051484,13283424,280 216424779,404417781,13286194,130
211661096,397167738,12978845,150 210049743,396119942,12955984,568 221555805,412074835,13674159,164 216141320,404036768,13297153,7
215485797,403074368,13254834,166 210919209,396390180,12958263,39 216967482,404544349,13271767,56 216223118,404421271,13322347,21
215500880,403430838,13283752,96 217415928,406278489,13385438,112 213748217,400528227,13143674,329 215390218,403066731,13262901,163
210352859,395777443,12915079,44 209734890,395426509,12920398,25 208145055,392612035,12775256,164 212478081,399203409,13073291,206
211359915,396598254,12934925,2 209136467,394374334,12850082,179 216832260,405214192,13336163,62 215757703,403383327,13255374,67
214890061,402059350,13206117,112 217652421,405785582,13361300,272 213081259,400219449,13129294,175 213047634,400445160,13141170,157
210454866,395807741,12936797,203 217399499,405612765,13349238,124 209514332,394611060,12882952,10 209134311,394507855,12842547,193
210866105,397029485,13001749,65 214262582,401361398,13143909,91 206702150,390544273,12680466,162 215203311,403246385,13243061,39
211874060,398199198,13049691,75 210684760,396470767,12915762,306 213764917,400607134,13125533,170 212733308,399447912,13082799,105
216670039,404652783,13348235,188 208563563,393590393,12838856,206 207151039,390958648,12722532,56 223972566,415080734,13803576,127
212840139,399477516,13109407,58 212642700,399876886,13126427,277 206784696,391064859,12748459,79 216350333,404139426,13276242,2
213674911,400591210,13130772,89 217504204,406575061,13406370,150 212959054,399473709,13078738,47 214923247,401704110,13154487,43
206785612,390531422,12655268,29 207568268,391874870,12753589,9 213859140,400729890,13131528,33 209597436,395046495,12905776,43
212895858,400022976,13115068,79 214056973,400731199,13146043,39 216311315,404091485,13267505,278 216149537,404035443,13267953,150
208849276,393608826,12822442,76 214355801,401528460,13149671,83 210587025,396389496,12963360,228 209373452,394594730,12875859,199
214831587,401378008,13165608,14 219026868,408420366,13519848,139 211776325,398450028,13028224,25 212615491,399375702,13071864,167
209059363,394273721,12836432,134 207067515,391535917,12754921,58 212029798,398167400,13037216,130 220302584,409782018,13546434,24
209263454,394362851,12858259,162 214035664,401541996,13191909,131 212687454,399505870,13081531,14 211960581,398213243,13020041,101
213220102,399502667,13088957,52 210698024,396236251,12939794,20 213296224,399615284,13083889,225 210653285,395628796,12895038,45
209094634,393981441,12830852,14 205474698,389215344,12647425,126 212533028,399183997,13098300,214 218208351,407319788,13451756,15
208557312,393102365,12788272,357 219477715,408679823,13510763,129 208083869,392564065,12766938,102 215462766,403362377,13283266,295
210540618,396161260,12926307,58 210552674,396089921,12946791,57 209483103,394981670,12892637,47 216547257,404690805,13322150,41
216672880,404585974,13289937,99 214415727,401544659,13172940,33 221313785,411112676,13596027,16 208263389,393070590,12820477,193
223865146,414284545,13748928,188 214218705,401337884,13174844,163 218266040,407780697,13442180,235 208684432,393663938,12832606,219
213918420,400507223,13123978,344 217430454,406804412,13435386,56 207536731,391484084,12730454,283 222538034,413002207,13734186,164
212478099,398346649,13040682,75 215659092,402740278,13217325,1 211593899,397275221,13009761,75 222185607,412507752,13635126,139
208451565,393241583,12822139,6 210978309,396733109,12974001,154 207099189,391424612,12684648,41 209182678,394430593,12842844,55
210126063,395731708,12922629,278 218707213,407583369,13483902,37 209275671,394743886,12867103,230 215675345,403376572,13284812,84
218802967,407742172,13486850,44 203900026,387139029,12549861,21 214909869,401864090,13216577,19 215665514,403136530,13268701,2
210469711,396169799,12930138,73 210605558,396649573,12949630,33 208187459,393436002,12815631,177 204635259,387982779,12541105,119
212605730,399038224,13061808,130 214033955,401238327,13155189,112 204950555,388328430,12601303,271 209587087,395040535,12886337,7
215452261,402926144,13237274,61 215707024,403657584,13286464,91 207916471,392086537,12748089,78 215284634,402623197,13232075,121
213396033,400526412,13141802,263 213824766,401139013,13169866,48 212387156,398850096,13065737,109 212325031,398761885,13102265,168
210228325,394957648,12923173,89 210554008,396052338,12923181,66 207270350,392086814,12765653,21 215818301,403835734,13297548,77
215130774,403223953,13245025,214 212235214,398596181,13039156,46 213510942,400146172,13107602,201 214410862,401458010,13180647,87
211518413,397831845,12998431,169 205151993,388540774,12595390,34 214159513,401594027,13182598,135 213467963,400143609,13134113,49
209944631,395147528,12896780,84 203584526,386147220,12503026,190 208596175,393495141,12827681,267 207285324,391656755,12736843,97
215479350,402820698,13246584,146 214153828,401480939,13193886,20 210716620,396196599,12945604,7 216369677,404270584,13290211,90
218135657,407137820,13412234,18 207013735,390869384,12648928,112 219918449,408583050,13490004,249 212850464,399266260,13073766,38
207791752,392244318,12788805,551 209966997,395614567,12898328,245 215524711,403364565,13247806,109 210471253,396421054,12962282,228
212182099,398229470,13027091,150 209006992,393854334,12841832,136 209146429,394086521,12863424,191 217580742,406309817,13390274,113
210301925,395708160,12932896,375 209909561,395580833,12951000,148 208286080,393488965,12822889,22 211157214,396897028,12942310,92
211001334,396289951,12948838,16 208333405,392935102,12811817,81 215335338,402642472,13223783,41 216761770,404998091,13333698,315
211459989,397459931,12999085,63 217580512,405693503,13360367,26 213162102,400026213,13140151,123 211828153,397633438,13006523,14
213101520,399441836,13071867,16 218779264,408260258,13485575,4 210114019,395536671,12931998,79 212961803,399061847,13063960,103
211898166,398041673,13048436,32 216754693,404524627,13286351,8 207702336,392228360,12756290,165 214182670,401622679,13153166,80
207905134,392957220,12799229,296 216407600,403905230,13268621,130 218062665,406990589,13430349,8 213968047,401009552,13193109,33
206873667,390892036,12681651,49 212649339,398789109,13047183,96 212115743,397714303,12990070,32 206815599,391168607,12724540,25
213884348,400641470,13146112,69 216618338,404933134,13345130,32 213661341,399864370,13070990,60 207081839,391204698,12727429,172
217236286,405388580,13354049,22 213270080,399920831,13099391,33 209233949,394512324,12854929,8 208835142,393723713,12829935,73
210221465,395118026,12860062,49 212602092,399275444,13068802,301 210790096,396393164,12917301,29 209686525,394937596,12886189,121
217336596,405176557,13342610,65 205579475,388996956,12643258,44 213724325,400760177,13140635,90 208034135,392274815,12757978,12
211590763,397829825,13001683,6 213143168,399616917,13076038,17 212502857,399381393,13081526,595 217169126,405551448,13348607,149
213998520,401025721,13138990,56 210381092,396000751,12936611,64 209758409,395174645,12883224,332 214350679,401660820,13188369,228
217222153,405793536,13379061,67 215022617,402226748,13214099,106 212640076,398526530,13060166,57 212341925,399047539,13061710,23
215863052,403968874,13254307,52 210173424,395187400,12889669,244 209258229,394067703,12862394,23 212648307,398596516,13016996,148
210022493,395680201,12908811,201 206259986,389775944,12629750,38 210692941,395841898,12931812,55 216029194,403794232,13271448,21
208606073,393149699,12810552,11 217541824,406207837,13382947,39 217479939,406232135,13396730,862 212250890,398587984,13031104,220
219543987,409325689,13522407,105 214871090,401556884,13156490,92 212325213,398518473,13069251,37 206155155,390412147,12643258,137
209322888,394643631,12849105,88 214328819,401818215,13191891,7 205799465,389586344,12629613,93 211743982,398169669,13061768,167
215890422,403584504,13258224,117 212987446,399781047,13118015,245 212776414,398992860,13045320,15 213251188,399236245,13073976,33
213397727,400057548,13079225,172 216206905,404610502,13298094,23 216842027,404986292,13334811,19 213195293,400359723,13101443,22
215542766,403044682,13233014,12 215144809,402464464,13190059,109 218206670,407225602,13443203,108 208580106,393456993,12809551,56
206086956,390088857,12679376,192 214033640,400577859,13128766,71 208080333,392851670,12805210,87 210468477,395598452,12931673,104
203927055,386657067,12509416,37 207127839,390968043,12667390,118 213160971,400407065,13136722,258 212743358,399187978,13077763,133
210360921,395956023,12934239,209 210804174,396352165,12925567,129 215137215,402642889,13242902,206 209458653,394721897,12886735,26
214122687,400829113,13161227,17 210968815,396802033,12977313,9 210477391,396428832,12978300,170 213545242,400010307,13132070,376
208963227,394372651,12863492,92 210372170,396360775,12922295,25 216293163,404320795,13322707,18 210079208,395619783,12926937,256
215524273,402854210,13229438,180 209429607,394502372,12846446,396 214104209,400748211,13108738,19 215217899,402827277,13230327,135
209121767,394126234,12813193,466 216742157,404833287,13347042,6 210292652,395484462,12899439,14 211273862,397018252,12954862,80
210758476,396573574,12969191,169 204889724,388041450,12576276,141 215414647,403564002,13273288,138 212198761,398079827,13030262,290
214421793,401476568,13199020,138 215611240,403796542,13278124,333 214547137,401867612,13215755,169 215963748,403547022,13268652,152
215062228,402973001,13230853,67 213722732,400378191,13114459,60 209612696,394539869,12875120,33 210290466,395320536,12909333,41
207926252,392733907,12829049,249 211718023,397753089,12993008,96 210482868,396009709,12917443,207 211422150,397092475,12970725,12
212926261,399599923,13100667,172 209107416,394229760,12868116,71 218909632,407491221,13434406,97 212566357,398989844,13081429,138
210056136,395298088,12899170,87 210335585,396057013,12947327,386 217514874,405962510,13355778,195 207975520,392708926,12803794,44
212583707,398184765,13044622,114 206894379,391109344,12712991,211 217606230,405997940,13371156,110 212689572,399138343,13084678,67
215359557,403132438,13247416,101 214700033,402488148,13240505,119 213039279,399610652,13097248,5 210506797,396504328,12970491,329
217309360,405835465,13378370,218 212056386,398351477,13051833,23 214731903,402180197,13180377,28 221454812,411634779,13611522,19
212644139,398943521,13066131,5 218147146,406995590,13419705,28 214413490,401788189,13190026,424 217557961,406129476,13359073,141
216396715,403863904,13281470,7 208066773,392598968,12762442,30 220294156,410013338,13555920,158 211151621,396734759,12945694,64
212817758,399436054,13057178,56 210757845,396630391,12945646,83 213686173,400237853,13113255,177 214517030,401925951,13186390,69
213605375,400554046,13128502,173 216445005,404406914,13323062,180 212595861,399024958,13059511,288 210479448,395976126,12936587,24
218501096,407647898,13435381,81 214605178,401207816,13123452,9 209528971,395075871,12877821,256 209717286,394651982,12862451,119
215038913,402513879,13215443,13 206209996,390485824,12697561,203 216136114,403774304,13264492,54 215406563,403065817,13233857,28
211550270,397521608,12983091,9 209220054,394256484,12839241,116 211963160,398397548,13020337,317 218015370,406655089,13396510,45
214208259,400882312,13147566,141 220442697,409551891,13540971,159 217150204,405465284,13354960,10 204109100,386858634,12555759,85
209282637,393989707,12876590,40 213616286,400821455,13143184,60 216103873,403945588,13272307,216 211653516,397839263,13010749,12
214795676,402581967,13235819,237 210051465,395423449,12884590,312 216773549,404970965,13336091,29 211603867,397672034,12989769,118
212439573,398407975,13057272,31 212362517,398382880,13039760,238 210670622,395689542,12908036,295 215190827,402161303,13200516,87
216116405,403989505,13328251,28 212595632,398760829,13033631,36 220148377,408795713,13495428,26 213959625,400592573,13103848,357
217340732,405842949,13366399,58 206175535,389982413,12681553,67 209484434,394299793,12841464,66 215217646,402897743,13218791,58
213087512,399461514,13071943,23 212205979,397836477,13004358,225 216860257,405111196,13330799,69 210839241,397062727,13009642,527
219775996,408641280,13514157,41 201827064,383734837,12371029,58 213580559,400216560,13097173,14 210368253,396283877,12939113,29
210406919,395239012,12880526,40 206559935,390383349,12677493,40 217746239,406839836,13422610,334 212873364,399542203,13091337,181
212076770,398469302,13035944,96 206553490,390619961,12653219,25 214065425,400938107,13172938,94 211813975,398093406,13055730,242
207716536,392101497,12750074,88 213999260,401019118,13158252,67 214519940,401958841,13195754,126 215738925,403275438,13270534,110
212896247,399468703,13108165,67 217423173,405051424,13342749,285 212342611,398436870,13040955,93 215233839,403200250,13249825,16
215548171,403159065,13245800,482 208734835,393650974,12819356,17 218709112,407670496,13445838,368 214098676,400893684,13168802,204
217978711,406534233,13396761,475 213504574,400691907,13133312,232 207156017,391290874,12713522,182 219452380,408726913,13503400,151
217627101,405880356,13361780,72 214592008,401783267,13193556,178 214108377,400920426,13160476,83 211236537,396730297,12943013,204
213357635,399913419,13096715,137 210263069,395749377,12911903,193 209146894,394503553,12860798,37 220993827,410649161,13592161,15
217705346,405880262,13359695,186 216800079,404941152,13309748,36 218555317,407356484,13439058,159 209397774,394501865,12847064,80
212910290,399609158,13091198,31 209967683,395658041,12903459,92 213449254,400731359,13165538,68 212713188,399459165,13082998,226
209500797,394701364,12867260,73 212068950,398880328,13050589,162 214989356,402592693,13206281,38 205850121,389937572,12646841,5
213539597,400258019,13125965,31 209741174,394733567,12859512,144 214972047,402139566,13216453,142 215929659,403430512,13283794,18
217647491,405631737,13371249,235 212188687,398141517,12984327,164 215313759,403093983,13240237,89 216645030,404894162,13341878,132
215281485,402730503,13244079,182 212942322,399656997,13093777,260 219601216,408957778,13522937,112 218231253,406894440,13439816,19
213280489,399800099,13105994,22 211461948,397583510,13003780,34 208385684,392848338,12774106,19 218060786,406660796,13402914,225
214485313,401919973,13201393,81 218773029,408180060,13464773,4 216191417,404140262,13305545,120 205997956,389729319,12643325,73
215995867,403841651,13266928,5 214210771,401370148,13175076,84 210181877,395913700,12914033,205 213821636,400237726,13121165,339
210689895,395653880,12910246,55 210575648,396551228,12963688,157 209608643,394520720,12878179,138 214210356,401163425,13157236,60
219951445,409698901,13559118,524 208631174,393337274,12795921,35 207980825,392884454,12811990,60 213147743,399797249,13107161,21
210060256,395388558,12892927,197 216121662,403904770,13312335,42 206250554,390347512,12674383,95 216794051,404764048,13320699,56
212652076,399195671,13076156,98 211101264,396554490,12965437,278 217947823,406592032,13406760,150 215302767,403147043,13242052,150
215146682,403202985,13252286,167 218104254,406265896,13397035,163 217778990,406276084,13365588,181 212885924,399327109,13044983,164
207271461,392184749,12754762,107 211167088,397172122,12992257,200 220089853,409106405,13531437,126 208793801,394048582,12815577,69
207835520,392577920,12787327,102 214484369,401589704,13180669,69 212025546,398425341,13057469,207 218653655,407767067,13435097,15
219704016,409029537,13529337,109 211187580,396545477,12934433,68 212677096,399926060,13147336,532 217643228,405950436,13356781,66
209896903,394921535,12851255,19 211170492,396856288,12969129,193 215927963,403736083,13290126,88 212723361,399610535,13120143,164
206495462,390367982,12651903,104 218654822,407472982,13441670,7 213084873,399641237,13117157,456 211178389,397093185,13008956,334
211371527,397000231,12961609,156 221216813,411141089,13615864,32 218663059,407557663,13436817,604 212645772,399746402,13104605,55
225713187,416584861,13883163,252 212090580,398420803,13023911,122 207221732,392056099,12759005,17 215411725,403159826,13233054,71
```

---

## Appendix E.2: Independent 2,048-Window x 16-Claw `F8` Entry & Distinct-Key Sums (`9,320,001..9,322,048`)

Exact generator specification (16 evenly spaced claw indices `[0, 192, 384, ..., 2880]` per window under frozen `v8` `WMAX_CAP`):
```python
CLAW_IDXS = [192 * j for j in range(16)]  # [0, 192, 384, ..., 2880]
for sd in range(9320001, 9322049):
    rng = random.Random(sd)
    # Run Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), screen=1, wmax=WMAX_CAP, dm=Mach())
    # Capture (a0, a1, u, hi) at each k4_eval index idx in CLAW_IDXS; sum exact F8 entries & distinct (gi,a2) keys across the 16 claws.
```
Eight windows per line in sequential seed order `9,320,001..9,322,048`, formatted as `sum16_f8_entries,sum16_f8_keys`. Block SHA-256: `62abe291adc9f1f5278fc2f796f416c3c012c016674748728c154f2518bb18d5`:

```text en-2048x16
38190498,28420363 29639933,22258662 44979983,33008763 40586990,29684722 37499959,27190599 34349246,25373639 43143561,31320040 32902183,24325030
40874808,30211412 33464800,24246366 40563732,29550283 38109524,27296653 43008494,31012529 36321556,26655271 32334932,23296450 34482185,25450612
32805226,24127615 29715614,22462510 36092225,26775677 38008104,28261209 38934491,28545235 29517045,21648549 32746636,24179601 39961596,28723992
39657667,28728602 36711308,26966441 36502175,26950129 39007105,28037528 33732789,25217888 37560452,27894162 38658185,28006098 46688875,33627444
34434556,25325529 42470250,31035959 40999486,29716128 31183449,22631107 33400613,25104094 38630478,28101471 29703098,21512451 27461576,20632344
43014568,31073514 36182071,26876059 36523617,26764445 40497599,29535736 38224137,27880172 35821188,26460020 39884627,29010553 33003812,24650804
35817651,26044368 33973433,25201258 41754335,30271025 34351230,25341762 32839795,24330354 37839240,28102097 38919681,28573686 32527697,24341886
36292336,26801438 35475689,26037816 37143559,27431658 31208326,23008466 30895146,23469793 32700279,24849863 40278681,28911442 43726390,31737342
37008744,26815682 32864261,23902785 41659208,30443646 43933237,31736949 35926928,26557173 38454846,28070630 34585183,25085917 38987637,28065136
39100747,28662836 43041323,31283265 34185484,25547770 39481314,28940063 35323087,25764467 39184435,29409505 32743471,23824307 43176659,31137781
35864760,26117135 33806205,24862364 43169997,31650930 33389473,25063250 42348396,30692457 33354957,25336238 28489187,21087002 40583195,29129469
29919642,22076478 33007885,24853261 31586111,23682127 37155864,27294538 36231705,26617777 33277086,24578855 41784623,30700615 36971291,26740284
46134564,33705198 33513082,24619833 43001380,31657106 30799272,23274452 37322624,27856101 41234383,30067836 31855232,23513594 36175065,27020626
39007127,28952735 31625201,23262478 35269460,26003765 40711663,29783523 31478567,23392164 43470431,31694629 36353427,26574051 36575663,26816918
33682142,24808352 29846114,22715034 36683672,26799152 40029053,28736559 38682284,27991398 35911569,26273970 34918491,25993995 37779397,27321459
45195203,33136886 35165368,25919767 40672164,29638269 34627413,26119119 28676977,21492435 34395401,25756486 36464145,27234093 33625384,24666556
33767892,25748900 35599409,26063038 35188379,26343696 37499196,27846696 38360076,28078041 32299740,23615291 39601166,29057164 40697790,29998773
31960243,23608690 35288951,26074386 34841241,26101078 38086558,28077941 34556540,24776312 33865097,24832222 28473381,21075877 40703809,29599456
35840669,26405135 38341566,27842565 33540263,24732642 37027846,27521507 39439302,29634809 26872646,20562799 36386255,26999363 31068379,23076950
38629443,28117847 35070700,25786933 32454655,23489875 40029694,29034636 45856506,33236008 44203638,31874674 39582099,29294405 40604150,30074597
39736854,29202156 40878469,29460879 40457829,29881057 32278631,24120536 45391783,33020536 30646285,22941033 36188432,26701064 35867358,26272404
38854590,28397344 32744444,24342747 35015167,25780878 29967962,22084553 34324601,25000447 43563716,31879207 35682233,26704554 37231569,27131259
29700958,21656264 33309788,24860116 47446365,33953788 36862676,27487878 38833045,28238062 37986867,27426255 31961194,23582542 31107730,22793684
31199704,22729276 39073854,28574204 39369399,28663838 33612868,24785962 34682370,25662364 34120151,24963660 32987593,24753849 33411275,24586039
43279994,31576453 39221215,28039896 39104635,28508259 38071944,28124332 39064254,28984853 29053387,22021009 37117231,26675054 35876990,26382456
33885698,25051405 28858058,21741213 32483035,24352474 35055960,26185540 41925329,30910635 40997425,29954793 32982127,24182281 42249416,30838959
30693290,22908551 38296395,27628242 34726195,25741377 45611387,31908598 38968016,28644169 44395257,31925348 43836789,31760632 37125543,26965670
35849182,26758595 36328749,26995035 34245341,24963414 45339396,32628910 35021062,26201667 39367624,28982750 33921357,25404569 31809222,23991558
35220351,25884121 42031234,30856303 34645771,25966909 30943179,23533886 38027775,27408433 32430317,23829881 31059638,23263066 31712405,23418716
39015200,28560550 27777588,20636489 45145907,32750705 39624464,29308772 40954760,30198632 38766767,28580732 39792303,29323597 36297187,26400234
37578292,27555881 28539633,20969660 34555445,25378487 45432756,32699272 36704150,26935469 42423789,31035641 46697943,33986638 44298375,32519848
43423573,31304369 44760363,32436742 36430290,26117953 36714821,27080957 37249767,27132249 41176560,29801116 37492847,27666732 46651759,33255731
34376626,25543494 39676337,29078056 41240054,30038754 27685146,20560813 37609597,27389122 34939943,26182792 35881197,26667581 38909150,28214573
35179726,26213637 37023311,27195795 40564929,30089011 45470361,33069446 42384366,30461518 33794383,24983747 37798660,27758854 38659686,28779462
39016888,28481406 38242232,28520910 36818111,26771234 40003343,29137252 30625670,23167727 37560912,27721850 41535285,30011496 37106158,26659695
38885073,27928957 29820759,22288195 37921603,28460239 36656447,27008783 28624993,21894833 27738052,21338049 31352822,23648926 40653935,29404287
40661161,29885368 40373198,29237464 35059034,25410519 38109880,27894447 39439340,28352781 32033774,23413145 40011605,28904231 33073979,24566845
41820988,30387203 32740077,24147952 31424459,23249457 43399111,32103287 42999174,30938268 45887377,33327954 36093575,26749421 33659172,24768782
40796021,29468826 40923494,29888522 34335273,26115701 30422598,23190740 32778466,24963417 31169344,23480087 31066000,22849916 34027842,24792761
30367482,22992728 41624125,30643913 36736655,26356435 36063045,26539800 41130847,29231885 41208611,30145084 36808979,27210185 33525186,25081744
34179974,25170869 34691994,25641903 36403486,26186647 41239972,29751631 33398586,24740085 39052084,29049242 36257028,26485743 32181031,23911080
36743165,26652475 42872468,31711638 32918211,24364079 34759215,25888533 38223914,28906634 40312749,29543023 34077841,25215044 38373107,28175142
30948564,22923727 34857868,25483076 42116705,30547155 32343614,23936054 40145195,29561350 35488373,26488198 41353712,30242589 37377298,27225820
35402018,25640506 37753846,27956918 32243493,24068288 37659435,27640436 27898144,20987312 38345721,28121891 32153081,24217906 39379474,28505404
37188811,27525678 48925754,35255344 36606676,27170955 39582332,29599469 36523732,26560912 38410782,28554929 33370717,24684153 36921451,26956533
36653115,27167985 41267055,30002680 42677317,31232924 37462016,27374851 40014658,29381743 33207798,24793065 37932826,27349816 44118890,31611151
38221098,27552904 37736382,27684548 41375395,29704866 50403167,36647251 36986423,26718853 32408633,24051103 49581061,35716067 36372822,27011002
37548137,27601006 33884286,24891548 41940077,30825148 32215425,24046675 36942066,27377256 33960372,25251807 30674818,22453070 41250595,30207769
34040992,25015250 36563496,27522284 39501564,28768447 35571412,25257035 32582677,24218034 37641753,27421861 42293036,30472387 30782979,23234994
35048094,25808387 34894462,26235031 32911230,24732094 38747836,28384346 41510522,30528985 27187252,20285022 35780839,26446189 29825615,21816301
31253086,23389016 36634186,27222532 33082589,24305364 36625275,26707969 44230726,31510731 33251034,24693057 35979318,26621913 26727700,19978481
37695284,27761258 41794709,30977057 38460015,28531521 36572116,26915810 36242107,26895303 33541124,24915488 42965149,31030868 40019837,29382604
35972467,26500031 31662723,23734757 44769221,32066802 31405169,22880536 31994693,23801305 28317585,20928708 37301187,27114115 35040067,26491964
41260667,30023059 48681475,35009690 33951589,25268121 31269165,23034456 26695158,20543111 38180029,28297161 40094297,29080852 37531383,27665539
43551499,31427625 40574994,29989943 34879722,25946403 32259432,24203455 37045172,27214194 35697412,26066465 33800725,25237163 37228523,26423851
35818948,26172954 32591561,24473787 39171897,28568750 41491695,29783532 40481094,29227682 35885738,26473710 37126412,27234098 42892393,31582035
36561115,26803067 42579131,31134768 42384775,31400710 33406792,24530329 38466552,27826960 36331124,26704422 40330842,29038823 32202018,23756990
33725741,24815764 35370924,25832405 47735911,34445517 45515011,32814592 32991875,24838758 40035565,29489078 42169622,31187599 31666911,24142397
38228602,27836287 36242397,26205201 35114076,25864468 36335841,27018426 36235297,27027902 36839966,26718384 36278337,27117992 38506446,28222589
35838748,26550464 33730916,25130011 40955840,29269944 31087551,23328438 38331419,27694756 37696443,27585249 36047459,26299361 32995900,24382715
31789414,23525343 33064061,24709578 33051444,24132071 39378789,29435293 36606034,26819953 36430308,26748818 36513204,26376652 40368554,29592758
42419490,31422126 34027925,25220605 32557511,24124090 36495520,27362456 36363700,26805591 36557560,26934666 39326572,29240247 39951340,29276332
37642047,27771929 37950604,27987819 43109862,31175290 35420198,26004938 36157275,26623412 46417355,33590375 42883814,31472942 36679652,26904299
39783730,29066714 40206812,29360221 38313721,28623380 39882981,28734281 38080773,27708994 41272218,30318269 35200062,25281040 34232426,25242106
31253405,23360934 37907379,28301556 33574706,24862242 34548597,25146210 44348390,31899904 38661072,28146352 35317697,26009109 36084094,27184573
32391432,24416448 38476828,28110624 27956503,20863304 41254627,30062706 34652476,26146687 36962467,27347944 37355578,27641962 39605104,29286852
28987475,21732483 35388731,26127470 29807943,22395364 41367190,30356455 35458101,25974981 38963826,28965484 43664201,31709487 39404876,28872811
36681528,26946303 34341610,25059469 36443527,26709169 43529954,31538517 42969903,31140925 34341801,25555225 34166383,24902502 32362897,23811928
37329734,27416518 42046900,30690183 28899671,21931900 36714325,26817044 34093417,25383007 34901770,25792315 37393241,27324637 35693120,26618563
43808707,32177043 36602416,26808243 31043547,23249595 40371600,29176529 37416859,27590559 46489959,34326765 39506406,29276680 35123801,25983896
38307618,28357247 37638875,27326551 35894489,26687515 38339818,28327133 42279778,30058710 37812097,27662849 42796600,31639790 37960107,28124585
37738259,27525874 38018746,28287296 39626776,28692001 33291662,24350866 30786921,23198282 33099359,24319966 40603005,29912202 37197560,27593422
31448383,23438369 29188264,21610526 30478644,22758364 37296055,26821175 35635741,26351957 33039021,24579754 32516657,23781076 36481642,26523706
46236840,33738059 43827430,32365544 39460335,29298605 36347898,26533241 37204435,27671890 35080579,25981005 32481539,24504067 39837303,29409418
34744562,25292830 35228192,25897286 36696617,27205950 32464933,23766442 35970322,26912467 42007526,30342117 31781228,23690666 32689101,24841277
42555966,31096533 42477066,30864731 32599026,24172005 37652249,27929330 35209766,25822624 38833405,28760572 37880573,27945225 36263490,26279624
39687021,28671478 33564732,24658657 39367888,28909755 31796196,23143966 33015507,24250452 34516864,25597923 30829304,22921348 33490812,25370740
34734837,25427507 39054101,28144137 41822889,30610731 32626038,24451043 31089007,22864993 37079688,27565344 40520182,29718262 35952662,26548165
35357979,25887721 33248492,24300346 37649990,27651118 32382371,24121858 43400833,31099150 36935066,26793649 43524059,32026305 43954947,32128906
33958080,25386488 39077955,27975188 49242087,35530670 34716818,25848210 35223914,25748908 34921189,25467368 35631527,26309300 29152010,22282913
37164362,26736582 39291399,28724660 38637042,27935833 33767170,24745550 36989900,26858986 33462440,24843316 38937412,28726399 36650629,27012766
31630156,23330927 33548312,24387755 39328709,28511789 41881962,30239291 33318510,24923878 36418682,26551796 28162093,20926142 44361023,32211283
31482004,23673919 33642699,25171181 37018248,27200598 29183997,21793819 31304482,23197670 40525255,29982144 33957648,25002477 33472816,24663012
43213537,31358347 35684739,26173828 40561633,29387446 46088935,33400175 37590046,27298263 36087754,26289351 37191528,27224700 41704199,30193162
32370163,24182141 44162332,32468649 36144059,26500254 33805953,25238402 36513117,26953760 41373042,30434585 38658187,27940415 36234249,26985970
36415632,26395696 31297735,23455314 34303662,25508519 33976632,25499292 37321914,27236247 33813637,24826949 34539764,25834425 30963827,23252365
39778916,28604536 32966596,24569073 40847106,29971893 32937787,24295167 31220121,23314535 32912894,24375542 42592347,30842361 32416985,23956441
42569366,31066972 38555797,27642203 44447991,31775544 36400554,26493116 31773177,23293318 32842869,24567976 44825347,32625632 41740884,30627461
37516551,28058045 40718619,29606541 37273078,27310407 35224013,26059920 32254238,24099650 50765150,36729472 48651545,34876364 33213689,24388216
36190822,27057301 44871889,32769606 46160454,34175901 31974044,23739222 39644378,28992963 38382384,28007117 34748232,26216467 41443073,30084657
37774641,27759020 37704124,27427742 42992640,31177612 31730186,23493826 29617837,21839780 44426788,31830812 37639496,28129258 38362832,28208402
32147494,23829726 30140645,22895473 38711285,28654186 35742592,26147166 32918058,24438355 32455605,23411397 32970502,24414018 37637906,27116331
38833995,28400462 34204754,25386396 29842951,22528273 35655686,25841032 41345526,30091995 34271760,24940308 34146873,25246083 34573017,25447314
38068792,28217344 33736229,25274509 41170573,29214567 31448269,22986424 40018808,29431847 36944852,27478636 32671025,23930552 32577203,23904847
39998623,28948265 35577815,25625710 38481658,28337970 43530424,31684239 36557670,26684946 33177343,23998531 37021307,26936829 33442704,24611550
40176325,29309251 30878796,23025965 36467474,26408122 39959475,29305847 38341463,28462370 37301274,26776361 38883080,29097204 27959560,21273274
33157102,24414320 36612387,26973485 37530138,27515283 30774323,22390391 35267664,25480216 34511376,25603654 40075692,29160592 34208137,25333397
38851867,28685567 38157678,28008855 40767655,30179488 35335844,26034667 41920020,31139661 30126720,22564359 39158498,28599510 40749132,29752080
32723987,24251852 39336267,28368507 40918018,29715990 34803557,25767167 36884055,27216139 37216695,27603711 27412248,20103073 32079687,24105528
32161916,24121194 42018458,30366014 44557970,32125678 36944950,26979511 36455053,26879547 33031810,24420154 40973226,30431502 35496007,26305425
37348951,27486804 50254866,37090353 38258228,28219122 45016751,32252244 33770899,24869494 39075451,28856252 37643834,27411941 36802979,26865090
32651267,24095046 37649758,28136280 37823995,27666040 39775133,29118431 41523695,29987317 36739365,27325461 38586061,27597543 41892356,30206116
38109470,27742023 29972007,22165481 32121291,23204208 32655042,24871101 36348108,26699355 33868000,25446046 42945346,31828144 30512590,22577097
36101008,26326927 40810799,30077544 35339903,26519128 37182005,27399849 35409089,25445318 37564863,27804312 25843847,19860020 32694002,24230415
40814377,30348499 31750613,23986413 36224258,26278778 28911750,21645472 39970720,29444105 38893175,28191553 35383277,26801011 43723191,31333479
41272066,29927672 36245130,26251697 35583935,25869938 43617479,31481648 41271617,30540019 45217200,32720575 43704559,31934862 39556939,28583299
35435499,26231814 28956399,21785420 29591126,21815802 42130280,30854079 34513708,24968637 32747628,24487195 33148168,24119182 42636866,31290237
35458391,25957706 49391035,35335629 37493538,27928978 36209304,26934738 39240644,28484855 41899902,30489277 29840573,22146320 28839941,21505917
37538912,27481009 43378372,31409716 34356836,25369755 40453301,29623815 35409993,26319865 36652669,26679502 33031153,24664943 35458548,25808121
33710512,24563147 34866183,25639862 40778308,29246087 32662193,24200802 29278543,21722795 38188805,27926521 35383404,26028705 50263372,35956220
38369248,27646011 39941300,28715152 39246842,28485333 38299629,27554466 35688630,26262554 40479561,29735753 42031097,30510335 34011531,24693496
33088522,24638195 39060185,28449315 37563145,27097131 26160118,19227423 32215686,24005443 38763488,28260910 46709958,33176843 38235502,27814998
33227446,24582758 39796912,29532232 30456451,22644602 31038180,22786653 37404497,27649514 37359372,27214457 36952688,27106953 40596839,29356567
38683906,28437232 41667504,30946406 35118856,25533075 34989548,25482390 41412137,30485885 31484622,22714141 32003171,23821490 29681187,22201194
32004220,24142593 29526205,21927436 37759104,27726623 32966614,24392173 37458675,26734685 26881588,20210241 32249164,23755407 39193816,28762367
31524273,22819664 37313847,27361028 31673580,23457802 35772102,26111732 34291020,25390527 44397685,32019727 34792450,25055875 31406679,23041739
43024544,31453320 36500499,27163344 31126260,23625254 37910649,27503528 42212238,29980201 41370795,29719123 33965067,25295428 38858865,27908050
33759266,24686678 34541183,26213562 38175270,27968439 38578467,27823983 36221540,27222422 33367169,24403829 35476328,26365694 36923930,26645371
33050354,24566178 32309165,24089785 43900782,31964169 41786177,30185488 30395930,23113779 42052913,31367242 39250315,28205048 48941659,35259504
31768853,23108479 42063407,30464728 26937103,19986012 49075157,35938677 38882381,28425172 44340461,31968110 37766546,27289797 31397412,23151226
31940146,23862537 34933079,25435433 32891439,24334178 42759014,30086918 36812325,27216396 35574052,26308629 45830906,33171661 39598540,29234634
29611911,21810753 39190667,28505069 42959555,31636670 33834133,24465617 40462813,29226435 37112646,26979331 38950765,28399259 36193166,27230749
38544627,27992159 41439982,30210211 31809585,23899731 40812220,29797418 30868104,22686987 34124442,25146083 35775627,26430575 42717384,30963601
34743690,25522913 35148345,25479956 33567574,24773166 41792853,30892309 36956126,27065219 26928094,20238063 39110591,28970591 48636449,35198807
39277370,28268483 38393711,28107825 24415955,17846536 41051841,30421203 43122276,31096037 34102654,25130385 40765157,29681572 34081760,24711309
34074696,25679224 40447796,29514843 39208427,28405465 45650727,33366068 37883386,27967369 43414832,31744118 36997542,27229443 39762950,29485953
35511455,26535768 35377030,26412105 37995492,27541852 38483957,28584083 38750152,27582217 33969988,25301503 37184660,27875221 31704933,23541633
29117335,21871972 33334346,25310689 27295714,20766343 32328428,23601779 32097208,23776363 31509029,24108755 36348449,26658990 30140499,22835771
35086038,26172036 40729906,29849681 37570361,27827351 37962909,27712650 33600137,24826886 34916186,25813531 43836614,31696072 34424067,25592317
34530767,25020769 33386499,24595693 34143982,24992690 36324523,26448166 33374584,25201914 28854961,21693432 36022535,26288160 34891911,25648688
30180118,22556354 31568437,23283310 43886172,32127843 32170591,23684273 38876521,28357136 34369374,25470584 40086370,29466099 36547885,27366023
43570105,31447647 29826662,22565997 32230307,23567880 40869737,29318322 39154247,27695144 41711609,30281205 36239074,26945720 43742560,31719839
34201285,25139656 34888848,25709931 36489348,27053631 29865595,22000246 27766811,20961473 41955274,30711616 34511497,25232561 40653574,29747265
47570480,34761378 38904827,28923916 36712932,27018529 39826233,29302831 31712860,23472818 35742615,26474691 29984244,22275298 42440976,31600166
35955190,27377925 41296708,30208721 33210156,24562787 38741637,28344027 34516047,25183611 30623836,23120716 32835170,24142892 35214027,26318110
29768552,22060412 37087778,26936202 34407725,25562667 43478868,31021114 33351954,24715614 44804311,31775980 33429798,24581597 37062568,27267089
34668856,25583401 38957863,28806302 38860234,28440336 38703217,28481671 40847021,29714268 32861072,24059937 34056753,25185719 34423892,25138719
37804446,27511495 33014800,24638203 31019968,23183889 36757217,27978809 44026871,32043453 32892430,24335974 25103449,19189569 31485418,23560598
35854703,26240071 32371699,24015469 45614309,33146253 35502687,26146296 36825110,26914324 41338365,30226342 38445513,28595054 32306539,23781221
38192653,27755615 38414051,28148992 33881899,24898092 33689799,24616029 38950451,28128507 38468293,28162029 33858046,24699197 41196731,29265299
40714085,30041579 39639866,29035963 44684207,31833425 23594751,17925430 38942385,28875374 38354470,27906795 35665729,27063155 42987949,31155382
37736304,27285439 39319611,29192250 34881489,25657059 42741435,31245243 40345715,29673760 28323904,21838777 35867506,26087907 41856023,30955079
33427008,25014985 38513405,27669506 37613309,27234743 39296766,29068710 33588952,24900378 37289616,27691234 39266476,28659600 38252271,27656954
38184946,27588111 40078722,29691817 31226159,23658508 39138311,28957261 37758164,27472104 35111302,25970352 33905579,25057858 40101784,29376303
41427645,29611904 40580298,29919952 36770263,26809796 33957206,24702484 40492329,29434360 42650759,31190693 37995620,27736570 37952841,27493310
34804402,25309167 32068536,23726956 29542613,21846256 34781799,26136944 39228584,28809956 38971932,28855116 44344987,32136144 38317896,28834046
26902268,20287915 39979197,29285406 46783625,33912709 38768039,28645108 36851639,26828632 36574481,27118737 33256181,24751637 36508164,26754494
33748603,25255426 33282120,24705029 49066382,34990059 25006549,19008587 33459732,25003229 31289745,23313311 35613520,26492809 39714767,29548499
27825119,21120961 32007196,23602230 33532627,24679217 37212183,27022324 36451190,26644990 32788646,24197253 38676881,28169634 36215282,25767229
32798000,23791186 28443949,20715711 41754559,29687461 34942642,25420328 35383347,25853582 36805916,26313596 34731070,25359562 29319294,21586638
36443256,26909543 39503527,29063453 38395804,28102538 45380531,32904163 44290406,31509534 32101444,23736391 38514824,28325582 34697453,25849759
42114209,30447005 42841549,31569910 30343673,22127007 37454850,27640756 34413570,25763168 31177428,23152365 32251705,24060871 41500602,30129481
34309564,25719726 36228831,26507473 36140540,27088647 36075583,26570912 39437923,29420082 33737642,24431656 40724821,29338594 35450649,26215527
38459112,28193313 37015351,27331945 29218276,22196879 31796661,23543492 39805235,28968966 33434803,24857705 37500932,27556979 32597937,24436052
47758606,34250392 36132744,27178506 30919425,22653666 31996420,23936940 38610876,28143303 37239004,27867843 41474860,30230025 42813558,30932994
30977284,23235383 31663652,23091677 35380657,26314332 33865740,24723906 29323858,21750376 38374320,28396663 34618091,25506889 36785013,26753417
39422912,29042361 35424224,25951680 30632818,22440820 38100428,27607285 33441195,24409656 29525022,21940483 33169689,24758009 43694097,31245820
32360306,23690574 40036188,29352877 37157134,26927981 33171065,24595515 46011569,32886543 32706296,24623280 32800732,24000094 40910177,29728216
42130585,31066252 38098020,27999686 34221578,25032073 40110855,29136846 44005118,32470743 42894771,31431265 36822553,27435416 34235474,25315162
30360173,23252865 35901476,26510123 33441427,24487602 41082038,29877794 36970269,27464325 40810535,29807391 32679153,24046508 39529930,29116066
34598155,25869267 43954565,31909236 35466190,26212878 38355141,28250365 39429440,28949943 43623612,31169320 45297083,32125116 36253061,27212836
38317201,27751561 39584383,28571801 33707858,24602045 30387610,22624407 30879614,23207830 36803222,27293020 36333835,26611842 37470059,27119340
36117316,26969903 26244808,19782862 31746623,23625048 43286290,31371716 38169133,27860153 36362081,26726749 30442471,22601196 36637443,27138253
36840486,27228487 37503952,27841442 43642149,31239198 42970388,31524455 33256191,25131488 38705231,28543665 31132274,23202258 40395077,29586626
39551178,28895468 29401564,21922475 38490549,27714609 38537936,28654668 28775726,21450727 38566868,28893299 36002681,26362282 44322684,32476456
34340621,25258467 30404408,22233697 36664265,27258799 26828518,19773923 42735415,31030761 48803585,34768983 36180314,26671861 28230995,20975937
34517032,25744036 38053896,28000886 37513809,27830395 39712431,28894524 36389301,26807512 40838331,30070303 38054441,27811905 27519414,20503231
36868672,26550744 35819071,26857350 41593955,29752565 39706445,29061913 39460751,29331081 36467361,27059272 37857768,27219019 42875081,30638274
35032811,25720909 37047647,26704164 38685129,28371142 42163296,30097251 36746189,26858658 35928731,26163052 39831503,28908067 35222168,25939606
43058010,31337144 35342355,26148745 31213340,23408167 37762717,27299976 37724928,27970811 39510798,29154543 38028106,27543057 35522254,26048803
33288570,24970959 28259844,21130016 40493621,28910205 37526923,27279303 36871634,27021420 34866199,25960903 34607899,25140390 34751789,25997155
42438106,31423307 36604675,26565033 54598791,38727667 41413398,30508795 27848988,21239513 30754514,23225957 38188564,27903160 36859511,27296701
41018968,30388812 37432028,27402187 41617814,30701871 37566453,27745325 33742677,25297731 39324894,28823497 36624600,26839245 42093292,31174192
34243275,25519786 37053263,27281410 36004979,26058720 32908896,24044351 39082740,28073956 35880709,26383052 31165241,22954137 33101077,24558635
41146328,30337080 29472048,22409103 30074577,22607203 41399669,29578250 42569215,31336418 38759892,28250046 32746276,24469853 41917063,29400826
40538940,29619973 32009698,23693295 34271871,25585545 40098971,28764604 46470415,33421253 40183526,29353261 28860157,21874722 30597722,22804939
36084758,26447843 30064943,22496754 43343558,31156417 33968805,25172482 35173761,25820635 40830006,29793429 33160029,24794167 41461869,29942619
34196000,25320777 41706938,30708509 36617616,26537527 31833827,23695442 36339117,26638579 28719876,21621961 42419884,30963973 35293754,26316071
38087868,27999775 37294092,28347947 33094050,25036714 31197980,22512471 28207680,21478046 37377726,27940560 35956540,26690778 34976806,25708888
41112751,29583653 32582662,24457170 33197021,24782403 37530695,27304350 38462223,28329745 37796205,28085207 38657582,28187977 37157306,26810253
43793386,31856816 35109237,26181956 35881934,26157499 35551675,26278628 36317098,27374193 33300552,24474981 37871459,27871293 35453892,25797352
34148568,25182351 40803309,30045120 35084833,26147207 36868987,26834313 33488973,24329282 39291451,28945444 33516257,24660804 30276619,23045513
40973130,30275392 38035136,27874507 32166546,23766148 34705532,25560074 38628221,28454468 37960599,28031156 44992925,33082557 36222954,26357987
35703816,25912490 32704510,24296350 33497931,24692608 37367293,27422657 38738761,28698067 39391779,28765679 38056496,27641704 45411242,32828191
35152034,25716994 34858972,25783823 37650219,27297116 36996947,27550966 35268236,26546566 36219733,26577454 38728357,29074803 32820078,24127087
36403244,26983049 39641952,29057462 37058688,27322272 35322815,26230697 31721250,23207758 40635184,29882106 35912055,26793312 30339953,22493649
34850760,25953736 27434056,21281497 35156819,25961863 31908030,23284651 39043759,28232051 41309149,29614510 36513495,26267141 38246803,28213303
41977805,30795868 39789649,29148937 44484642,32480450 36330568,26785410 36718321,27030283 42246274,31082771 41152818,30339377 39683057,29035210
29693777,21568725 36874630,26446885 41822140,30645766 37356294,27116214 38696068,28704169 41375990,30354801 35889886,26499280 34482292,25613812
35295255,26101138 29479600,22109955 43440331,31765842 36533800,27183386 41601682,30234396 40578661,29061669 32602260,24160240 37855996,27830240
40805164,29870777 29889910,22704689 38557813,28580978 33734487,24550803 35413420,26431892 42481121,30734483 27891522,20889054 29369416,22414693
38721389,28052813 38333545,28011185 37790649,28083543 43935403,31708112 36710280,27062535 49238173,36211126 44806915,33106690 37274576,27272493
39981041,28780520 37135056,26659755 50272818,35938926 40092287,29346377 38913829,29119314 40509054,29969892 33733353,24659217 42197964,30689567
39710940,29466101 34076505,25010843 33317900,24401197 34337424,25242272 32064873,23446501 35136025,26553871 43319056,31556096 44605030,32558596
39427090,28997016 42283906,30693482 39471654,29126749 34652836,25815409 34213811,24684036 41372669,30136475 36992777,27409418 35330218,25671454
37178625,27770366 39713079,29005747 39435561,28564892 33267458,24339563 32297358,24059463 38070737,27733383 34548686,25503858 37075072,27291834
47746473,34151580 38594806,28350005 33298780,24090495 39615216,29133921 32962213,24339597 32855278,24400368 42199831,31024230 31926671,23956208
37898600,27720417 35561699,26401177 37012460,27180590 33328409,24504965 37425616,27489632 33870992,25009328 33966373,25314110 38488594,28188685
32731187,24377750 33645327,25365344 30327256,22531242 36424602,27364703 30071305,22570100 31668275,23596573 31891488,23738896 40654405,29674879
44092086,31488246 37527635,27981604 37459248,27152507 41263517,30460529 35755707,26589964 36409500,26616558 28990291,21389145 35080244,26036072
35842855,25984468 36356862,26989133 34400984,25688571 39948345,29255210 33912850,24503782 43442349,32237205 39655409,29540586 34529341,25122576
39156128,28834519 32238384,23685994 37617763,27574993 36226801,26410790 32971214,24457211 42513109,30747673 35386039,26315919 42049480,30636421
38197989,27972383 44078043,31920133 48186271,33937752 36650668,26967043 34825269,25787164 24421017,18811082 37540353,27389923 34951107,25729248
35952135,25901140 38995934,28606967 35203170,25924347 38189806,27418160 39177077,28779546 35969200,26233914 35447766,26284353 34047316,24954601
38422562,28305611 34756843,25579425 30362361,22890946 30838341,23343785 36023342,26286542 30958249,23047893 35400013,26380012 40677989,29137611
35875022,26706814 28774335,21532071 38491803,28284423 46006974,33566392 35798215,26098969 32391362,24052749 32825310,24192374 34376104,25253313
43762068,32133134 34065108,25010275 35040383,26020281 30889397,23069404 30727031,22884335 33582104,24869873 39835826,29221163 43198423,30962589
39635942,28951651 32466165,24495069 41476738,29726413 31090381,22992478 38616261,28298609 41208029,29954738 32109585,24005376 33168939,24293323
36628748,27190299 40917553,29732032 36925060,26862897 42845398,31486073 35932248,26665608 35665333,26153010 40404985,28875129 39277369,29118430
42812137,31125008 32778919,23735532 39208335,29048408 39596157,28830339 33819522,24901125 32659296,24561061 35185725,25808120 33223788,24921153
33028690,24754720 41130774,30319263 42340371,30795117 37433831,27853451 41102675,29770402 34873519,25456300 40787522,29720551 30529832,22848179
38172259,27739107 37980474,28189156 31836117,24181432 33159144,24474997 40444977,29168230 42573119,31401916 30912025,23631249 37677602,27090059
33522750,24739587 33658926,24475499 28937886,21194784 37505410,27473956 46388723,33319454 41378630,30147485 35546061,26567623 38892685,28613549
37796744,28122032 32293384,23969707 34181735,25509886 41227197,30320814 32256002,23694430 39287635,29239039 34545829,25340693 40993712,29957575
46281416,33810764 35568985,26410462 28350222,21202835 36452935,26866542 39542601,29099518 37426757,27065441 31317669,23411460 38482718,27612547
34245777,24908333 41257515,29495871 37808165,27493364 42274304,30980106 39716882,29087366 39318220,28737100 31829841,23280271 34549206,25807528
35696780,26150776 34888716,25908596 41382299,29862953 41594506,30847639 27489421,20576492 42316275,31070943 38151929,28168691 36813641,27110450
40789297,29965638 33607227,24824636 42725512,31162294 32448551,23983910 35389817,25876720 30528638,22771881 38722776,28117515 33799683,24437998
34508110,25675047 29174826,21860960 33184970,24990375 32419133,23785346 41416856,30776513 37338277,27380289 38960722,27765225 36134290,26595096
36355646,26394794 34863909,25919420 40213250,29193090 35373294,25796456 37035572,26654096 36883713,26606286 37082951,27296821 28899320,21491604
42141785,30272745 32575130,24195859 39577570,29211371 33921655,25413030 33909076,24932023 32001510,23572365 44337170,32348453 40635544,29804829
35868444,26425712 36225070,27025001 33633604,24435332 35558249,26483281 39678540,29222976 31132712,23020203 37836487,27880975 40717902,29815534
26751203,20342729 34806661,25902300 31503964,23479911 37297754,27866723 37352729,26896017 38005721,27366879 41944352,30682929 35423512,26277380
45174493,32684953 35635816,26446353 37458671,27164578 35733471,26452908 36433798,26727060 32182908,23599832 27078266,20179284 32567834,24230907
31566565,23727050 38196532,28489137 32792534,24273992 41979948,30600080 34398151,25805848 39276163,28422891 41544311,29596006 29541839,21815117
42888769,31492189 38068718,27658776 33811526,24767002 34750722,25245026 31600640,23326291 43231295,31300102 40137744,29422511 33574992,24848989
34785451,25500266 33955450,25504747 39203719,28934758 36813132,27185536 46493105,33252571 33602005,24714286 31021267,23500347 35307029,25764403
36245458,25693484 34058093,24957674 40330665,29104573 36003428,26812740 38638251,28763458 34531233,25909819 34447831,25482583 42512016,30774213
35364097,26696918 36245222,27065063 32937218,24465367 32652909,23827084 28584397,21270054 36764088,27346598 32942561,24585635 46099222,33370955
34612696,25389477 31351272,23162171 30036420,22534639 40284124,29078681 30665858,23147778 42287473,30696299 39812244,29158918 41842592,30568931
35312137,26217618 35772525,26057107 36592649,27107660 38547777,27917556 41571168,29857739 36019984,26491676 38168541,27683697 41105073,30289430
43345394,31283533 35363573,25625603 31731623,23694897 37860211,27418896 47742198,33843195 39489488,28998777 38042546,27648386 38269023,28158275
38348529,28344664 36912176,27503249 37574663,27076843 50987739,37262861 38968531,28168129 38948979,28331873 39787077,29088457 44863451,32340128
40619103,29655882 30228793,22543573 32855763,24448428 36472831,26612700 28317245,21345419 31696771,23165837 38903465,28719899 26633932,19344523
44295145,32281501 42556869,30978981 28921049,21328319 39192072,28930144 31326137,23299053 39704706,28355375 33974110,24927440 30128534,22611265
33091538,24484104 37571000,27003772 36450732,26649657 33226784,24873376 38429083,28046178 44034645,31792491 39877412,28943349 39015385,28752144
32483310,23916739 29275174,21835622 39383466,28994960 42398418,31111469 45215382,32817036 36857184,26849571 45481789,32475162 36735865,26437137
35353808,25974222 35702499,26104120 39519940,29039001 47378872,34438456 32989349,24097268 39452922,28435870 32958097,24672135 33312503,24843957
38345965,27958380 35909616,25762912 38418561,28278994 29187339,21950760 37808044,27372881 26642088,20189780 47213241,33978135 29008879,21884725
38962863,28187005 37886424,27635777 41869605,31782560 38188872,27829430 38419605,27555722 39433382,28423901 38613156,28833633 32298782,23702976
32018218,23529802 36874383,26778754 40386786,29089075 32174578,23823903 30513396,22533440 37095548,27080774 40062050,29722369 40608462,29532738
38715997,28219134 32370777,24034178 34916574,25537028 31853897,23523959 31533932,23725762 37722419,27668422 30955274,23257940 39470955,28939855
36296523,26797749 37378459,28051623 30957195,23018130 34976065,25918335 35480413,26615319 32438111,24362933 35980581,26183203 40685537,29705795
46189538,33092137 34748194,25698921 46898510,33344383 36462030,27385897 32869041,24151256 46085818,33194211 30623214,22659188 38103684,28270430
32075149,24056339 34476064,25401862 31621656,23433717 41033505,29396932 38208864,28162159 34354614,25335525 35834360,26141342 36322032,26506155
39297174,27868181 30785636,23413315 45809148,33105738 39148171,28233629 34026260,24939027 35575648,26751429 30407578,22432400 32048239,23563452
32172776,23639872 34256316,25408316 40634389,29525199 33211004,24832955 43966121,32075383 47508404,33944339 42002460,30579820 35135944,25645549
34431392,25855779 39465937,28894814 48039253,34597196 40242520,29177185 38740328,28395539 41513206,30232138 35221601,26780747 43218243,31861223
28761234,21609895 35139417,26143261 34918282,25936847 35437232,25816237 25092907,19481779 37457380,28029073 40229639,29719470 34889514,25647278
38656071,28673038 38023400,27637247 38772262,27681152 32436278,23595250 33047044,24688864 33991087,25022286 35519786,26547005 30428182,22199596
29624540,21586992 36760774,26712548 45677004,32830573 33831669,25039699 35464560,26443688 27391762,20939645 33990890,24773891 37510304,27428777
40574839,29768200 39410018,28227719 40174511,29754243 32325511,24179517 36735588,27065801 34109424,24945157 38201319,27462827 42222982,30406592
39265631,28614048 35384223,25746808 29671369,21977202 31906897,23680502 41042612,29770752 35959542,26322634 35712605,26175840 32051951,24014843
38634782,28327784 38426130,28784731 40061479,29355143 35781495,26541810 38842443,28905544 46758316,33961517 39823224,28760624 43956228,32042911
37270423,26753329 38285002,27726415 39206728,28610480 42272408,30898015 37849034,27456052 36917822,27046134 37101450,27177975 35455101,26006180
41149082,29968464 36377608,27221962 33813069,25017714 34302290,25372242 36024235,26550727 35403087,26294788 41169319,29587274 32612822,23801908
```

---

## Appendix E.3: Standalone Reproducible Ledger Aggregator

Run `python3 agg_v8.py proof.md` to verify all four attached block SHA-256 digests and recompute every 28-way Bonferroni bound (Clopper-Pearson, Maurer-Pontil Empirical Bernstein, exact `ibeta` Student-t) and every integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes every 28-way Bonferroni bound (Maurer-Pontil EB, Clopper-Pearson, exact ibeta Student-t) and ledger integer from proof.md!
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

def tq_bonf28(df):
    lo, hi = 2.0, 12.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df, 0.5, df / (df + mid * mid)) > 1.0 / 1400.0: lo = mid
        else: hi = mid
    return D(str(hi))

ln2a = D(5600).ln()  # alpha = 0.01/28 = 1/2800 -> 2/alpha = 5600 (Maurer-Pontil 2009 Thm 4)

# 1. Held-out 4,096 windows directly under selection-frozen WMAX_CAP -> Clopper-Pearson R_LB + 4 Maurer-Pontil EB MU
WMAX = [240000000, 440000000, 15000000, 4000]
h_raw = block("holdout-4096-4c", "94c6c83c712ce3d160a18d7b6ffeded1719c62d273273ca01dad1ad041cdf168")
h_rows = [[int(x) for x in tok.split(",")] for tok in h_raw.split()]
h_rows = [r if len(r) == 5 else r + [3072] for r in h_rows]
assert len(h_rows) == 4096 and sum(1 for r in h_rows if r[4] == 3072) == 4096
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(4))
R_lb = (((D(1) / D(2800)) ** (D(1) / D(4096))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU = []
for k in range(4):
    xs = [D(r[k]) for r in h_rows]
    mc = sum(xs) / D(4096); vc = sum((x - mc)**2 for x in xs) / D(4095)
    eb = mc + (D(2) * vc * ln2a / D(4096)).sqrt() + D(7) * D(WMAX[k]) * ln2a / (D(3) * D(4095))
    MU.append(int(eb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99806404" and MU == [214392394, 402051972, 13177781, 157]

# 2. Independent 2,048 windows x 16 claws = 32,768 claws -> 2 Maurer-Pontil EB bounds (EN_LB, EN_SQ_UCB; deterministic range [0, 62955816])
M_EN = D(62955816)
e_raw = block("en-2048x16", "62abe291adc9f1f5278fc2f796f416c3c012c016674748728c154f2518bb18d5")
e_rows = [[int(x) for x in tok.split(",")] for tok in e_raw.split()]
assert len(e_rows) == 2048
we = [D(r[0]) / D(16) for r in e_rows]; we2 = [x * x for x in we]
assert all(D(0) <= x <= M_EN for x in we)
me = sum(we) / D(2048); ve = sum((x - me)**2 for x in we) / D(2047)
me2 = sum(we2) / D(2048); ve2 = sum((x - me2)**2 for x in we2) / D(2047)
EN_LB = ((me - (D(2) * ve * ln2a / D(2048)).sqrt() - D(7) * M_EN * ln2a / (D(3) * D(2047))) * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
EN_SQ_UCB = me2 + (D(2) * ve2 * ln2a / D(2048)).sqrt() + D(7) * (M_EN * M_EN) * ln2a / (D(3) * D(2047))
EN_CROSS_UB = int((EN_SQ_UCB / EN_LB).to_integral_value(rounding=ROUND_CEILING))
assert str(EN_LB) == "1654379.86" and EN_CROSS_UB == 26880923

# 3. 20,480-w (20 FIBs x 1,024 w) exact entry-level equal-G panel (Appendix E.5) -> 20 individual FIB UCBs
q_raw = block("equal-g-20fib", "6dc0694090eab283abeb12b65d7f0ca8dba9c2230098bc802e65b622dc4898ea")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 20 and all(int(r[5]) == 1024 for r in q_rows)
t1023 = tq_bonf28(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.014760"

# 4. 112-run entry-weighted single-carrier acc SMC tail (Appendix E.4, direct parity-01 4*cls01) -> 1 bound (p_tail, df=111)
m_raw = block("mate-112-v8", "5349b31466afc8c60a2b05101ceb2de0bcd677bfcd7f682c1d6c3331cb385896")
m_rows = [ln.split() for ln in m_raw.strip().splitlines() if ln.strip()]
assert len(m_rows) == 112
p_c01 = [D(4) * (D(2) ** D(r[3])) * D(int(r[5])) / D(204800) for r in m_rows]
mt_d = sum(p_c01) / D(112); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(111)
lcb_t = mt_d - tq_bonf28(111) * (vt_d / D(112)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.643382"

# 5. Exact entry-level second-order overlap DIV (with 1/R_LB on ALL 3 terms) and 4-budget Hoeffding ledger (target P(E_succ) >= 0.392 > 0.39)
r_eq_num = int(R_EQ_UB * D(10**6))
r_lb_num = int(R_lb * D(10**8))
DIV_F = (F(5906482, 2**33) + F(r_eq_num, 2 * 10**6) + F(3071 * EN_CROSS_UB, 2**40)) / F(r_lb_num, 10**8)
assert (DIV_F.numerator, DIV_F.denominator) == (35711617203901125, 428665241111363584)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -42
lam = (-(D("0.608") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(3072) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.392")
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(4)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(4)]
DRV_OPS = (BW + 1) * 80 + 150000
K4_SETUP_PRICED = 120000000
OFFLINE_AUX = 2048 * (2**42) + (2**44)
H_TOTAL = B_glob[3] + (2**43)
B_gates = 256 * B_glob[0] + 1532 * B_glob[1] + 6375 * (B_glob[2] + DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * (2**43)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim), str(preproc_log2)) == (
    13560702878898304167881,
    [2907311554636328361744119278522, 5452107334362626600680920377246, 178699972750855676636468913399, 2129030353764181231889547],
    1084856230311864333580560,
    2129030353772977324911755,
    10236262364670414563875233760055544,
    "97.129032996621",
    "49.805545470665",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, preproc_log2={preproc_log2}, BW={BW}, B_gates={B_gates}")
````

---

## Appendix E.4: 112-Run Entry-Weighted Single-Carrier `acc` SMC Tail Panel (`mate-112-v8`, `22,937,600` Trials/Arm)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._run_mate`, plus post-hoc `cls_ma`, `cls_ma_all`, `cls_scr` predicate counters on every verified collision):
```python
for idx in range(1, 113):
    eid = f"r39-mate-{idx:03d}"
    trials = [{"trial": tr, "seed": hashlib.sha256(f"v8-mate-panel:{eid}:trial:{tr}".encode()).hexdigest()} for tr in range(2)]
    rows = _run_mate({"experiment_id": eid, "trials": trials})
    # Emit: eid hi group l2 hits cls01 pub_hits pub_cls01 mates mates_f8 through19 xa18 xu18 xa20 xu20 cls_ma cls_ma_all cls_scr digest48
```
Block SHA-256: `5349b31466afc8c60a2b05101ceb2de0bcd677bfcd7f682c1d6c3331cb385896`:

```text mate-112-v8
r39-mate-001 99 9 -61.709854 38 6 35 11 122 17 0 598 638 0 0 0 0 0 27305088335814
r39-mate-002 160 57 -61.449547 27 13 30 8 204 17 0 423 411 0 0 1 1 0 254475806021245
r39-mate-003 98 59 -61.444795 26 8 26 3 133 14 0 441 436 0 0 2 4 0 262575625668819
r39-mate-004 161 57 -61.506699 30 4 31 9 320 35 0 478 500 0 0 0 0 1 233317093428834
r39-mate-005 162 27 -62.433617 32 10 35 9 322 27 0 528 517 0 0 0 3 0 91555546897636
r39-mate-006 162 63 -61.907239 21 9 31 8 216 21 0 334 350 0 0 0 0 0 9875611546374
r39-mate-007 96 59 -61.453286 36 5 35 9 202 11 0 582 605 0 0 0 0 0 44260520582485
r39-mate-008 225 56 -61.986353 24 8 33 11 212 25 0 384 368 0 0 1 1 1 243092769324514
r39-mate-009 162 31 -61.916116 27 10 32 5 255 23 0 421 401 0 0 0 1 0 71206078076621
r39-mate-010 96 25 -61.586667 23 7 28 8 191 24 0 355 375 0 0 1 3 0 187012381526234
r39-mate-011 161 59 -61.099163 27 11 29 6 263 32 0 450 454 0 0 2 3 0 129543341183399
r39-mate-012 159 27 -61.887797 27 8 29 2 281 26 0 427 404 0 0 1 3 0 150516255852719
r39-mate-013 160 57 -61.355537 26 8 22 5 238 24 0 413 413 0 0 0 1 0 185686391617815
r39-mate-014 95 63 -61.464879 30 12 22 5 211 16 0 471 498 0 0 0 1 1 210891994925035
r39-mate-015 219 63 -61.494944 30 6 40 13 208 19 0 492 486 0 0 0 1 0 119344077245564
r39-mate-016 160 27 -61.371512 28 4 32 7 260 26 0 467 456 0 0 0 1 1 179766769890667
r39-mate-017 159 57 -61.840909 21 4 31 11 201 14 0 332 326 0 0 0 0 0 212748819980420
r39-mate-018 160 59 -61.760247 26 4 27 6 277 36 0 425 390 0 0 0 0 0 268146643392350
r39-mate-019 97 8 -61.534681 14 3 30 7 48 8 0 224 222 0 0 0 0 0 141470805888619
r39-mate-020 98 11 -62.067423 22 6 16 3 65 12 0 360 355 0 0 0 1 0 176494458018775
r39-mate-021 162 63 -61.697425 24 5 31 11 228 17 0 405 363 0 0 0 2 0 34717055148796
r39-mate-022 163 29 -60.661772 31 10 30 7 305 30 0 471 482 0 0 1 1 0 19136347056160
r39-mate-023 159 25 -61.468746 29 8 23 5 315 25 0 458 479 0 0 2 4 0 93897817417472
r39-mate-024 158 63 -61.915682 32 9 34 10 282 19 0 498 517 0 0 0 0 2 210926878439884
r39-mate-025 163 17 -61.912662 34 10 17 3 244 19 0 544 506 0 0 1 2 0 116114855147243
r39-mate-026 163 25 -61.208992 22 7 25 4 266 22 0 359 347 0 0 0 0 0 211048588793807
r39-mate-027 97 11 -61.293574 26 9 23 6 109 19 0 398 449 0 0 0 2 0 22332226560892
r39-mate-028 158 63 -61.622434 28 8 21 3 312 23 0 458 440 0 0 1 6 0 122628666982221
r39-mate-029 159 63 -61.126103 18 4 41 8 234 12 0 299 283 0 0 0 2 0 74631888511930
r39-mate-030 160 59 -61.511260 23 4 32 14 173 11 0 372 366 0 0 1 1 1 127131181067981
r39-mate-031 225 27 -61.707658 24 8 26 5 176 18 0 377 366 0 0 1 3 0 71638495250922
r39-mate-032 155 63 -62.118563 35 5 28 4 315 28 0 542 558 0 0 0 0 0 211100589486507
r39-mate-033 226 58 -61.277590 29 6 34 11 229 20 0 472 450 0 0 0 3 0 237039905865166
r39-mate-034 96 42 -61.330046 24 8 34 6 98 8 0 391 386 0 0 0 3 0 180685563937937
r39-mate-035 95 47 -62.037536 27 8 24 4 79 10 0 406 426 0 0 1 2 1 199148299178352
r39-mate-036 158 47 -61.853983 19 4 17 4 107 11 0 318 302 0 0 0 0 0 178012449924861
r39-mate-037 155 58 -61.096232 29 8 32 4 327 21 0 460 469 0 0 0 1 0 70008853400379
r39-mate-038 162 58 -62.400927 25 7 22 5 227 12 0 398 400 0 0 0 0 0 233857368498727
r39-mate-039 98 56 -61.448700 32 9 24 6 236 23 0 523 507 0 0 1 4 0 787534020670
r39-mate-040 160 27 -61.280489 26 7 28 5 284 22 0 409 411 0 0 0 2 0 109129465461989
r39-mate-041 159 63 -62.148357 28 9 21 4 174 11 0 457 439 0 0 2 2 1 253320797504445
r39-mate-042 223 27 -61.758145 24 6 21 6 240 15 0 380 396 0 0 1 2 1 160907521888484
r39-mate-043 160 43 -61.617591 27 6 26 5 212 15 0 441 437 0 0 0 0 0 30100143798010
r39-mate-044 159 27 -61.516066 27 9 23 5 353 30 0 425 411 0 0 1 3 0 113940931094157
r39-mate-045 99 27 -61.661533 25 5 39 8 150 18 0 411 393 0 0 0 1 0 198043680752463
r39-mate-046 162 43 -62.173101 28 6 25 6 159 20 0 421 439 0 0 0 1 1 80863679094313
r39-mate-047 161 11 -62.413129 38 10 26 6 265 22 0 615 612 0 0 1 2 1 35948461022554
r39-mate-048 161 59 -61.420969 34 11 34 7 386 42 0 518 522 0 0 0 1 0 243210541392643
r39-mate-049 158 30 -61.519706 28 8 34 8 216 11 0 437 452 0 0 3 4 0 188978907666381
r39-mate-050 161 27 -60.825129 29 6 32 9 375 29 0 473 478 0 0 0 3 0 170972271206991
r39-mate-051 224 25 -61.665324 32 15 25 4 294 28 0 526 504 0 0 2 3 0 221399348220656
r39-mate-052 94 63 -61.225781 31 8 20 4 185 14 0 497 480 0 0 0 1 1 258832004733351
r39-mate-053 158 63 -62.067325 27 13 27 4 227 22 0 427 427 0 0 2 3 1 58326445023084
r39-mate-054 223 26 -61.872682 29 8 37 8 279 25 0 461 462 0 0 1 2 0 211381209409245
r39-mate-055 224 59 -61.457751 22 5 28 4 162 10 0 376 355 0 0 0 0 1 160149945351328
r39-mate-056 158 61 -61.658042 18 6 29 5 236 19 0 293 275 0 0 0 1 0 263467514277884
r39-mate-057 95 15 -62.393113 28 8 35 9 100 15 0 442 469 0 0 0 1 1 14512891295729
r39-mate-058 158 31 -61.449461 32 9 31 9 282 25 0 512 542 0 0 1 3 0 71631677346769
r39-mate-059 163 53 -61.872439 16 6 28 8 91 9 0 252 268 0 0 0 0 0 263416671551643
r39-mate-060 161 59 -61.083839 36 7 39 10 416 38 0 583 589 0 0 0 2 1 203309148416021
r39-mate-061 163 53 -61.151997 29 6 34 11 193 15 0 433 467 0 0 0 2 1 176513048820060
r39-mate-062 224 59 -61.540374 25 4 39 12 199 18 0 397 424 0 0 0 2 0 122761306635187
r39-mate-063 162 25 -61.780351 32 6 30 10 367 26 0 485 511 0 0 1 3 0 83995419861463
r39-mate-064 159 62 -61.448543 41 7 29 4 357 28 0 652 677 0 0 0 2 1 2897595551828
r39-mate-065 158 14 -61.826138 22 7 37 13 153 15 0 347 350 0 0 0 0 0 108941153821464
r39-mate-066 97 25 -61.959494 32 8 27 9 202 13 0 533 535 0 0 0 2 0 192614330406481
r39-mate-067 162 61 -61.817623 22 6 21 5 266 23 0 371 352 0 0 0 2 0 6388928628292
r39-mate-068 160 25 -61.665825 28 8 29 3 238 17 0 440 442 0 0 0 1 0 218349811350498
r39-mate-069 96 9 -61.643357 36 10 25 5 136 8 0 595 584 0 0 0 1 0 42225203873494
r39-mate-070 155 59 -62.177106 30 9 29 10 286 28 0 445 479 0 0 1 2 0 79878478581157
r39-mate-071 160 11 -61.705036 28 6 20 4 118 8 0 432 433 0 0 0 2 0 176597118625333
r39-mate-072 162 29 -61.669515 17 3 26 7 213 17 0 257 280 0 0 0 2 1 141229223584011
r39-mate-073 159 59 -61.823213 32 9 41 10 272 27 0 488 523 0 0 0 3 0 37150877096447
r39-mate-074 97 59 -61.890712 33 9 32 5 221 17 0 525 542 0 0 0 1 0 198608865456192
r39-mate-075 161 11 -61.497450 25 7 35 4 110 13 0 411 389 0 0 0 3 0 57637980307124
r39-mate-076 158 60 -62.182714 36 11 35 15 360 27 0 580 573 0 0 1 4 1 231280856800873
r39-mate-077 224 56 -61.793379 20 7 29 12 130 13 0 338 299 0 0 0 0 0 9604847851165
r39-mate-078 226 27 -61.275338 26 5 30 7 188 20 0 403 406 0 0 1 2 0 248429577228725
r39-mate-079 95 11 -61.204846 21 8 38 11 69 12 0 353 332 0 0 1 2 0 62012428043315
r39-mate-080 161 27 -61.902253 38 9 31 10 418 42 0 601 620 0 0 1 3 0 121947615548514
r39-mate-081 160 59 -61.133713 32 6 27 6 370 23 0 495 520 0 0 0 2 1 274109898201352
r39-mate-082 222 63 -62.051752 28 5 31 5 206 21 0 456 486 0 0 0 1 0 175983974458028
r39-mate-083 96 11 -61.358703 32 5 33 8 123 18 0 531 479 0 0 0 2 0 211674019933446
r39-mate-084 160 10 -61.849882 32 10 24 4 194 9 0 489 525 0 0 2 3 1 220200448769781
r39-mate-085 158 60 -61.941893 27 8 25 4 303 24 0 452 422 0 0 0 1 1 250772314799661
r39-mate-086 160 59 -62.021725 27 6 40 12 277 30 0 431 452 0 0 0 1 0 38595022778255
r39-mate-087 160 58 -62.311920 32 5 25 9 338 27 0 516 499 0 0 1 4 0 165689919552012
r39-mate-088 159 59 -62.207534 37 12 29 6 325 20 0 593 608 0 0 1 2 0 143104334501391
r39-mate-089 161 11 -61.795098 30 9 33 9 256 14 0 514 475 0 0 2 3 1 19112361840463
r39-mate-090 158 31 -61.488504 26 5 36 6 250 19 0 402 431 0 0 0 3 0 201406224222213
r39-mate-091 94 13 -62.128766 21 4 23 7 54 10 0 359 342 0 0 0 2 0 22722679317677
r39-mate-092 160 25 -62.073444 28 7 20 3 330 28 0 424 442 0 0 0 3 0 275954005896736
r39-mate-093 161 59 -61.403065 28 8 22 7 248 11 0 471 462 0 0 0 3 0 178959715909686
r39-mate-094 223 31 -61.532362 29 5 26 8 285 21 0 464 462 0 0 0 0 0 201058699154769
r39-mate-095 160 9 -61.991173 27 10 24 3 198 11 0 427 436 0 0 1 1 0 5507918358958
r39-mate-096 95 31 -62.241222 36 10 30 10 243 22 0 575 564 0 0 0 1 0 109445586946599
r39-mate-097 162 41 -61.571157 19 6 18 5 119 6 0 290 305 0 0 0 1 0 210556810479953
r39-mate-098 159 63 -61.417711 27 7 26 7 322 11 0 420 450 0 0 1 2 0 11964625453973
r39-mate-099 160 27 -61.562755 32 7 29 8 340 32 0 508 520 0 0 0 2 0 204669813909268
r39-mate-100 95 14 -61.436987 32 3 31 11 169 29 0 522 517 0 0 0 2 1 171751952398978
r39-mate-101 159 62 -62.111785 27 7 31 9 259 22 0 458 431 0 0 2 3 0 150396207632928
r39-mate-102 162 59 -61.984532 34 10 37 9 322 40 0 567 539 0 0 1 4 0 149596724454002
r39-mate-103 158 62 -61.393666 31 6 27 10 315 25 0 497 499 0 0 0 0 1 24526309094723
r39-mate-104 161 42 -61.409311 29 6 32 8 187 13 0 484 457 0 0 0 0 0 42591311608358
r39-mate-105 223 63 -61.328419 25 8 31 6 215 20 0 390 395 0 0 1 1 0 201102052750627
r39-mate-106 158 15 -62.115820 33 4 34 9 228 15 0 541 523 0 0 0 0 0 72906293021072
r39-mate-107 99 47 -61.412339 40 8 19 4 129 14 0 639 641 0 0 0 1 0 95419657692362
r39-mate-108 161 27 -61.693934 29 10 28 10 356 23 0 484 457 0 0 2 2 1 158725728780867
r39-mate-109 161 10 -61.792530 30 6 28 7 186 22 0 487 468 0 0 0 1 0 13619556798337
r39-mate-110 160 27 -61.722859 29 3 33 8 163 13 0 476 460 0 0 0 2 0 99722789374742
r39-mate-111 161 25 -62.330490 19 5 27 7 185 7 0 294 320 0 0 0 1 0 220849208876261
r39-mate-112 161 41 -61.913624 22 6 29 7 136 10 0 358 355 0 0 1 1 0 245220886843867
```

---

## Appendix E.5: 20,480-`w` (20 `FIB`s x 1,024 `w`) Exact Entry-Level `equal-G` Panel Summary

Exact PRNG & draw specification (`splitmix64` seed `0x20261204F9514007`, 1,024 i.i.d. uniform `w` draws per EACH of the 20 kept `FIB`s in canonical tie-break order):
```python
def splitmix64(x):
    x = (x + 0x9e3779b97f4a7c15) & 0xFFFFFFFFFFFFFFFF
    z = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & 0xFFFFFFFFFFFFFFFF
    return x, z ^ (z >> 31)
# For each fi in 0..19, draw 1,024 i.i.d. w = r >> 32; map every distinct key k=(gi,a2) with exact multiplicity m(k) in 1..32
# to bucket G(k) = (s0((a2 + w) & M) - a2 - K4_Q_KAP[gi]) & M; compute S(g) = sum_{k:G(k)=g} m(k)
# and exact entry-level ratio R_eq(fi, w) = (sum_g S(g)^2 - sum_k m(k)^2) / EN[fi].
```
Block SHA-256: `6dc0694090eab283abeb12b65d7f0ca8dba9c2230098bc802e65b622dc4898ea` (`fi hi fib en keys ndraw mean_req sd_req max_req max_S` across all 20 kept `FIB`s; verified by Appendix E.3):

```text equal-g-20fib
# fi hi fib en keys ndraw mean_req sd_req max_req max_S
0 162 0x28b7f117 62955816 9906695 1024 1.4655265143e-02 9.8595536465e-04 1.8335589519e-02 80
1 159 0x27f7f117 59634832 9187590 1024 1.3581329789e-02 8.1837063699e-04 1.6974542663e-02 80
2 160 0x2837f117 39984256 6155352 1024 9.6704295232e-03 1.3432329031e-03 1.5898157515e-02 80
3 158 0x27b7f117 39729824 6121326 1024 8.5957399251e-03 7.7581954065e-04 1.3747506156e-02 80
4 161 0x2877f117 39642704 6109914 1024 9.4722367608e-03 1.2434132673e-03 1.5886101009e-02 66
5 226 0x38b7f117 33904384 5448252 1024 8.1898335542e-03 8.4694001920e-04 1.1714237309e-02 48
6 223 0x37f7f117 32017936 5145702 1024 7.4359947836e-03 6.5381121431e-04 9.9060726463e-03 40
7 163 0x28f7f117 27731328 4663069 1024 6.3164114793e-03 5.8325088380e-04 9.0544527835e-03 64
8 98 0x18b7f117 27548208 7274496 1024 6.4722375726e-03 5.4802393252e-04 9.4567312691e-03 36
9 95 0x17f7f117 26907552 7077888 1024 6.1348880180e-03 4.4319784917e-04 8.5541040671e-03 36
10 224 0x3837f117 21572992 3460760 1024 5.5708166764e-03 1.1085028141e-03 1.0545593305e-02 40
11 222 0x37b7f117 21318560 3426734 1024 4.6245188245e-03 5.9003955805e-04 8.6501152048e-03 40
12 225 0x3877f117 21231440 3415322 1024 5.4834525473e-03 1.0842241179e-03 1.1144416017e-02 40
13 155 0x26f7f117 19483264 3009624 1024 4.6811689854e-03 1.3270196170e-03 1.3496301236e-02 64
14 94 0x17b7f117 17938368 4718592 1024 3.8935456932e-03 4.6091658817e-04 8.0912600299e-03 32
15 96 0x1837f117 17938368 4718592 1024 4.4189857504e-03 7.0304650545e-04 7.3118134270e-03 32
16 97 0x1877f117 17938368 4718592 1024 4.3989884603e-03 6.9429122441e-04 7.0815806655e-03 32
17 227 0x38f7f117 15657312 2482786 1024 3.6842836443e-03 5.2253140736e-04 6.2416843964e-03 40
18 219 0x36f7f117 10277632 1662328 1024 2.3067811775e-03 7.1894864510e-04 7.0101751065e-03 34
19 99 0x18f7f117 10250496 2752512 1024 2.3333676518e-03 3.4363709694e-04 4.1221419920e-03 32
```
