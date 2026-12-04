# 39-Round SHA-256 Ordinary Collision at `2^96.741111924515` Canonical Complete-Hash Equivalents via Pure Word-RAM 4-Counter Gate Metering, `F9`-Biased Multi-`FIB` Synergy, and 34-Block Deduplicated `K4` Sweep (`Tuple 124`)

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`, exploratory lane).
**Claimed resources:** `time_log2 = 96.741111924515` `canonical-complete-hash-equivalents` (`B = 7822859495627775810687696115664314` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-2.331344` full bits (`5.03x` faster) below the live `r = 39` frontier `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` in **EVERY** phase at full `32 B/word + 250,000 B` code: Phase S peak `927,472 B` in `s1b`, Phase W peak `1,029,616 B <= K4_MEM = 1,030,672 B <= 1,048,576 B`, zero leaked setup globals, zero memory penalty: `normalizedTimeMemoryLog2 = 96.741111924515 + max(0, 20.0 - 20) = 96.741111924515`), `preprocessing_log2 = 51.250835800504` (matching `gate-ledger.json` exact preprocessing gates `G_preproc = 158280679380848673664` divided by `59,073`), `nonuniform_advice_log2_bytes = 7.78135971352466` (`220 B`), `success_probability >= 0.391 > 0.39`.
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65484 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `5b7826681688859ddc6c8e3d77fb092bb2c3339cd3f90bee4ff78de489659eb1`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]` across ALL production AND startup-setup code), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen algorithm and pure word-RAM 4-counter `Mach` model (verified **100.000% 0-op bit-for-bit identical** between the C panel mirror `walk_engine_v7.c` and shipped Python `Attack` across 3 full `win = 2^25` windows on all four counters `(ob, oc, ov, oh)`, all `36,864` 4-tuple claw stamps, `rmax`, and live inter-guard deltas including `ws_fin -> g8` and `g11 -> g12`, `0`-op discrepancy, `extras = [0, 0, 0, 0]`), applying a **28-way Bonferroni simultaneous family-wise adjustment (`alpha_i = 0.01 / 28 = 1/2800`, `>= 99%` joint FWER)** across all 28 statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `EN_SQ_UCB`, `p_tail`, plus all 20 individual FIB entry-level `R_eq(fi)` UCBs), using exact distribution-free Clopper-Pearson bounds for binary retention (`R_LB`) and exact regularized-incomplete-beta (`ibeta`) Student-t quantiles for continuous means. Every participant panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, non-selection of participant panels is explicitly disclosed as a heuristic premise (`H8-panel-seeds`).
- **ORGANIZER-EXECUTABLE:** 16 deterministic KATs declared in `experiments/manifest.json` executing the single shipped file `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container under fresh organizer-injected seeds (`r39-transplant-claw`, `r39k4-window-small`, `r39-mate-01..14`). The 28-run participant tail panel (`mate-28-v7`, Appendix E.4, `5,734,400` trials/arm) executes the exact shipped entry-weighted `_run_mate` routine on fixed sequential seeds, and the 14 organizer Docker KATs (`r39-mate-01..14`) independently re-execute that identical `_run_mate` routine on fresh organizer-injected seeds. Both offline preprocessing search loops (`stage1_sfs_search` and `stage2_t124_search`) are exhibited and `Mach`-metered live in `r39-transplant-claw` Trial 0.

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

### 1.3 Summary of breakthroughs (`-2.331344` full bits over live frontier `34f315ca`)
1. **Arbitrary Bit-Drop Multi-`FIB` Theorem (`k = 4`, `NB = 28`, 20 kept `FIB`s, Section 2.4):** Dropping the 4 bit positions `S_drop = {22, 23, 24, 28}` from the 32-bit claw match reduces the walk dimension from 32 bits to 28 bits (`4x` fewer walk steps per claw, raising the per-window gate from `944` to `3,072` claws in a `2^25`-step window!) while preserving low 22 bits `FIB_act = FIB_LO22 = 0x37f117 (mod 2^22)` unconditionally and sweeping 20 high-density fibres (`64.45%` of `F9` claws) simultaneously with exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence.
2. **Exact `diff`-Cancellation in `W[9]` + Zero-False-Merge `F9`-Biased Bijection (Sections 2.5 & 3):** In `W[9] = (C9_act - a1) mod 2^32`, the multi-`FIB` shift `diff` cancels identically across all 32 bits, yielding `W[9] = (T124_C9 - CA1) - a0 - s0(u) mod 2^32`. A provable GF(2) RREF bijection maps `(ze, zo) -> (a0, u)` with `4` forced dominant `F9` linear bits (`~4.85x` measured `F9` claw enrichment: `0.0770` vs `0.01587` unscreened baseline) and zero false merges, paired with a 7-bit `C_w9` screen (`scr_cw9_m`: `1/128` acceptance, `~129` `oh` compressions/window, zero `k4_scr` rejection).
3. **34-Block Deduplicated `K4_PL`/`K4_LM`/`K4_BO` & 3-Stage `k4q` Sweep (Section 4.1):** Because `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`, deduplicating shared 18-bit `a2` prefixes across paired families collapses `52` blocks (`12,928` prefixes) to **`34` flat blocks (`8,320` unique prefixes, `K4_PL[612]` = `19,584 B`)**, saving `34.6%` of `k4q` Stage-0 work and `-10,368 B` RAM.
4. **Disjoint `< 1 MiB` Phase-S + Phase-W Memory Architecture & 100% Metered Static RAM (`STRICT AST AUDIT: []`, Sections 4.2–4.3):** `_init_setup()` runs in 5 sequential disjoint sub-phases (`S0: _init_dfa`, `S1a: s1a`, `S1b: s1b`, `S2a: s2a`, `S2b: s2b`), freeing every setup temporary and returning ZERO leaked setup globals before Phase W. Every single array allocation in BOTH `_init_setup()` and `Attack.__init__` is explicitly zero-filled and metered via `Mach.za(n)` (`_zf`), eliminating any magic zero-fill constant (`K4_SETUP = _K4_BUILD_OPS = 42,673,618 <= 50,000,000`, `_K4_BUILD_OH = 0`, `Attack.__init__` `91,332 <= K4_INIT_PRICED = 100,000` charged to `k4_drive`'s `dm`). Peak RAM across the entire program lifetime at full `32 B/word + 250,000 B` code is `927,472 B` in Phase S (`s1b`) and `1,029,616 B <= K4_MEM = 1,030,672 B <= 1,048,576 B = 2^20` in Phase W. An explicit guard `s.cap(G_G11, "g12")` at the top of `_k4f` (`L624`) closes every inter-guard interval (`0 / 10,240` guard violations across all full windows).
5. **Exact Entry-Level Second-Order Overlap (`DIV`), 28-Way Bonferroni Bounds, and Strict `+0.001` Success Slack (`P(E_succ) >= 0.391 > 0.39`, Sections 5–6):** Term (ii) uses the exact algebraic cancellation identity for entry-level `equal-G` co-hits (`R_EQ_UB / 2 = 0.007380` from `20 x 1,024 = 20,480` exact entry-level draws, zero truncation); Term (iii) uses the exact Cauchy-Schwarz second-moment bound `E[X_c X_{c'}] / E[X_c] <= E[we^2] / E[X_c] <= EN_CROSS_UB = 2,411,893` (`F8`-valid entries, handling arbitrary `cv`-level correlation); and `p_tail = 2^-75.381583` is priced from 28 runs of entry-weighted `_run_mate` (`5,734,400` trials/arm, `786` verified K4 collisions, `188` parity-01 hits, `0 / 568` `F8`-valid mates past round 19).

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
All resident runtime tables (`K4_LW`, `MD1`, `TD2`, `T124_C9`, `C9_BASE`, `K4_C11`, `K4_CA10`, `K4_W11C`, `W9C`, `K4_QW`, `K4_GI`, `K4_BO`, `K4_PL`, `K4_LM`, `FMW`, `RI`, `FS`, `CL16`) are computed deterministically from these 220 B at startup by `Mach`-metered `_init_setup()` (`L184-L464`, verified live in `r39-transplant-claw`) with every temporary array freed upon return.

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

### 2.6 Concrete Bounded Offline Preprocessing Programs (`H3-advice-construction`, `preprocessing_log2 = 51.250835800504`, `220 B` advice)
The `220 B` nonuniform advice is constructed once offline by a concrete, explicitly bounded two-stage word-RAM procedure whose full outer search loops (`stage1_sfs_search` at `L473-L480`, calling `stage1_sfs_step` at `L465-L472`, and `stage2_t124_search` at `L482-L504`, calling `stage2_t124_step`, `_k4v_m`, and `_rch`) are directly exhibited in `experiments/r39joint_k8_f9syn_k4.py`, `Mach`-metered live in `r39-transplant-claw` Trial 0, and **fully priced** in both `gate-ledger.json` and `claim.json` (`preprocessing_log2 = 51.250835800504`):
- **Stage 1 — 39-round SFS collision anchor (`160 B`, ePrint 2026/1120 Table 23):**
  The bounded outer loop `stage1_sfs_search(m, cv, w0, mw, n_lim)` (`L473-L480`) executes at most `n_lim = 2^42` candidate pairs (`2^43 = 8,796,093,022,208` literal 39-round SHA-256 compressions, strictly bounding the ePrint 2026/1120 Table 23 93-pair local-collision neutral-bit/message-modification campaign). Each candidate pair invokes `stage1_sfs_step(m, cv, w1, w2, mw)` (`L465-L472`), which applies the neutral-bit mask `mw`, forms `w2 = (w1 + K4_DL) mod 2^32`, runs `2` literal `m.h` compressions, and checks 8-word equality (`418` word-RAM ops/pair; verified live in `r39-transplant-claw` Trial 0 for `n_lim = 1`: `stage1_ops = 616 = 198` `za(16)` init `+ 418` step `<= 2,812`, `m1.oh = 2`, `sfs_collision = 1`). Total Stage-1 work: at most `2^43` literal `sha256-r39` compressions and at most `2,812 * 2^43` auxiliary word-RAM ops. Output: `(CV_PUB, M_PUB)` (`160 B`).
- **Stage 2 — Exact `Tuple 124` + `FIB_CTR` algebraic DFA search (`60 B`, `0` target compressions):**
  Given `(CV_PUB, M_PUB)` and its step-16..19 states `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`, the bounded outer loop `stage2_t124_search(m, ta, te, tw, n_t, n_lo, n_hi)` (`L482-L504`) executes three deterministic sub-loops using **exact `0` target compressions** (asserted live `m2.oh == 0` in `r39-transplant-claw` Trial 0):
  1. Tuple-124 cube sweep (`n_t <= 2^18` candidate `(W[12..15], E[12..15])` tuples with bit 30 of `E[12]` and `E[13]` equal to `0` and matching `R2_MASK` cube geometry): computes `(c11, w11c)` and enumerates all `2^13 = 8,192` `E[11] = E11_BASE | m` cube points via `stage2_t124_step` (`17 <= 256` word-RAM ops/point; `q2 = 2,048` valid `F11` classes verified live on `Tuple 124` in `191,497` total ops for `(n_t, n_lo, n_hi) = (1, 1, 1)`), costing `<= 2^18 * (512 + 8,192 * 256) = 5.50e11` ops.
  2. Low-22-bit `FIB_LO22` filter (`n_lo <= 2^22`) using `_k4v_m` (`h4(a2, a3) & 0x3FFFFF == FIB_LO22`), costing `<= 2^22 * 64 = 2.68e8` ops.
  3. Upper-10-bit `FIB_CTR` neighborhood scoring (`n_hi <= 1,024`) using `_rch(m, ih)` and `FMW` (and full `_init_setup()` evaluation at `<= 50,000,000` ops/candidate), costing `<= 1,024 * 50,000,000 = 5.12e10` ops, selecting `FIB_CTR = 0x2837f117` (`20` kept fibres with `EN >= 10^7`, exact `REACH_DIST`-weighted mean `32,869,461.53` entries/kept claw).
  Total Stage-2 work: **exact `0` target compressions** and `<= 5.50e11 + 5.15e10 = 6.01e11 < 2^40 = 1,099,511,627,776` integer word-RAM ops in `<= 2^20` RAM.
- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`), `2,812 * 2^43 + 2^40 = 24735713090076672` offline auxiliary word-RAM ops (`K = 6,375`), and `K4_SETUP_PRICED = 50000000` startup setup word-RAM ops (`K = 6,375`), giving exact total preprocessing Boolean gates `G_preproc = 158280679380848673664` and `preprocessing_log2 = ceil_12(log2(158280679380848673664 / 59,073)) = 51.250835800504` (matching `claim.json:/claim/preprocessing_log2` identically).

---

## 3. Zero-False-Merge `F9`-Biased Bijection and Optimal 7-Bit `C_w9` Screening

### 3.1 Dominant branch of `F9` and exact GF(2) RREF bijection (PROVED)
In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns lie on the dominant branch defined by four linear bit constraints on `w = W[9]`:
`bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`.
By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (T124_C9 - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, acceptance `1/128`):** Requiring `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}` (128x rare, `P = 1/2 * (4/16)^3 = 1/128`) prevents incoming carries into the four dominant-branch target bits `{1, 12, 23, 27, 29}` from flipping with high probability, so `W[9]` obeys four `cv`-dependent linear target bits `(c3, c9, c6, c0) = f9_targets_m(m, Cw9)` derived purely from `Cw9`.
2. **Exact GF(2) RREF bijections (`_ma`, `_mu`, zero false merges):**
   - `_ma(ze)` (`L731`, `L971`) maps 28-bit `ze` (with `bit_0(ze) == 0`) bijectively onto 32-bit even `a0` by **zeroing bits `{12, 23, 27}`**, relocating `bit_12(ze) -> bit_28(a0)`, `bit_23(ze) -> bit_30(a0)`, `bit_27(ze) -> bit_31(a0)`, and copying `bit_1(ze) -> bit_29(a0)` (so `bit_1(a0) == bit_29(a0)`):
     `a0 = (ze & 0x077FEFFF) | ((ze & (1<<12))<<16) | ((ze & (1<<23))<<7) | ((ze & (1<<27))<<4) | ((ze & 2)<<28)`.
   - `_mu(zo, cu)` (`L732-L733`, `L972`) maps 28-bit `zo` (with `bit_0(zo) == 1`) bijectively onto 32-bit odd `u` solving the exact `4 x 32` GF(2) RREF linear system forcing the four `s0(u)` target parity bits `(c3, c9, c6, c0)` simultaneously with zero collisions (`u` is injective in `zo`, `a0` is injective in `ze`, and `(a0 & 1) == 0`, `(u & 1) == 1`).
   - Because `_ma` and `_mu` are exact bijections onto disjoint even/odd domains, the 28-bit walk `step_syn_fixed` introduces **zero false merges** (`_dcmp(_fs(a0, c)) == _dcmp(_fs(u, c))`, asserted on every claw when `check=True` and verified in `r39k4-window-small`). Note that the 4 linear constraints imposed on `a0` by `_ma(ze)` (`bit_12 = bit_23 = bit_27 = 0`, `bit_1 = bit_29`) affect `W[0..2]` and `W[8]` in rounds `0..8`, NOT rounds `16..38` after exact 16-step reconvergence; invariance of the rounds `18..38` tail under both `scr_cw9_m` screening and `_ma(ze)` constraints on `a0` is explicitly disclosed as part of heuristic premise `H2-entries`.

---

## 4. Complete Algorithm Specification: 34-Block `K4_PL`, 20 Kept `FIB`s, Walk/Stage-2/`k4q`/`k4_drive`, Pure Word-RAM 4-Counter `Mach`, Guards, and Disjoint Phase-S + Phase-W Memory Audit

### 4.1 Universal 34-block deduplicated `K4_PL`, 3-stage `k4q` sweep, and 20 kept `FIB`s (PROVED/EXHAUSTIVE)
Every one of the `2,048` valid `F11` classes `a3` yields one of `64` distinct `kappa(a3)` values, factoring orthogonally across `(4 FL2) x (4 MD1) x (4 TD2)`:
- `FL2 = (0x0834d2, 0x0c761d, 0x0c34d2, 0x10761d)` (notice `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`).
- Running the exact `Mach`-metered 22-bit backward bit-serial DFA (`_init_setup()`, `L184-L464`) with `Fn[22] = ALL states` exhaustively proves that across **all 1,024 fibres sharing low 22 bits `0x37f117`** and all `2,048` classes, the valid 18-bit `a2` prefix sets are invariant to `FIB[22..31]` (`1,312; 4,704; 1,536; 5,376`; sum `12,928`).

**Theorem 4.1 (Bit-18 Prefix Sharing across Paired `FL2` Families, PROVED/EXHAUSTIVE).** Because `FL2[2] - FL2[0] = 2^18` and `FL2[3] - FL2[1] = 2^18`, for every claw `(u, w2b)` the offset `r0 = (FL2[f] + W17PUB - u - w2b) mod 2^32` agrees identically on all **18 low bits `0..17`** within pair `(0, 2)` and within pair `(1, 3)`. Exhaustive set intersection shows:
- Pair `(0, 2)` shares **`1,024` exact 18-bit prefixes** (`4` full 256-lane blocks), with `288` (`2` blocks) exclusive to `0` and `512` (`2` blocks) exclusive to `2`.
- Pair `(1, 3)` shares **`3,584` exact 18-bit prefixes** (`14` full 256-lane blocks), with `1,120` (`5` blocks) exclusive to `1` and `1,792` (`7` blocks) exclusive to `3`.

Packing the shared and exclusive sets into flat 1D arrays (`K4_PL[612]`, `K4_LM[34]`, `K4_BO[7]`, `K4_GI[64]`, `K4_LW[4]`) yields **`34` blocks (`8,320` unique prefixes = `19,584 B`)** that evaluate all `12,928` `(lo22, prefix)` pairs identically via the 3-stage bit-sliced `k4q` sweep (`L680-L726`):
- **Stage 0 (shared bits `0..17` + family bits `18..21`):** For each of the `34` blocks (256 parallel lanes), add 18-bit prefix planes `K4_PL[18*bi..18*bi+17]` to `wb[0..17]` (`y[0..17]`), propagate `i = 0..13` to reconstruct `y[18..31]`, and check bits `14..17` once. Then for each family (`f` in `{0,2}` or `{1,3}`) owning that block, check bits `18..21` against `r0[f][18..21]`.
- **Stage 1 (`d1 in 0..3`, masked by `FMW[hi>>4]`):** Only for blocks surviving Stage 0 and active `d1` rows in `FMW[hi>>4]`, check bits `22..28` against `r1 = r0 + MD1[d1]` with early exit at `i = 25` and `i = 28` inside `_k4f` (`L623-L679`, guarded immediately at entry by `s.cap(G_G11, "g12")` at `L624`).
- **Stage 2 (`d2 in 0..3`, masked by `FMW[hi>>4]`):** Only for surviving `(block, d1)` pairs and active `(d1, d2)` bits in `FMW[hi>>4]`, check bits `29..31` against `r2 = r1 + TD2[d2]`.
- **Scalar survivor & mate verification (`_k4f`, `L623-L679`):** Each surviving lane extracts `y`, sets `a2 = (y - w2b) mod 2^32`, screens all 32 `a3` classes in group `K4_GI[go + (d1<<2) + d2]` via the `W9C` prefilter (unpacked from 256-bit `K4_QW` via `_qw(m, gb, k)`), checks full metered `kw_m` + `W[9] == w9` + `expand_w17_m == W17PUB` + `m.iF(W[10], D10, T10)`, and on a key hit evaluates all 32 mates `b3` in that group via `kw_m` + `m.iF(W[8], D8, T8)` + `2` literal 39-round compressions (`m.h(s.cv_w, wm)` vs `m.h(s.cv_w, w2)` with explicit `m.ld` equality checks). On collision, `_pk8` explicitly constructs the full 128-byte colliding messages `s.msg_a[0..3]` and `s.msg_b[0..3]`.

Of the 45 reachable fibres, we keep the **20 fibres with `EN >= 10,000,000`** (`165 / 256 = 64.45%` of `F9` claws; exact `REACH_DIST`-weighted theoretical mean `32,869,461.53` = `32.8695M` entries/kept claw, `2,311,134` `F8`-entries/kept claw), listed below in canonical `(EN descending, hi ascending)` tie-break order `[162, 159, 160, 158, 161, 226, 223, 163, 98, 95, 224, 222, 225, 155, 94, 96, 97, 227, 219, 99]` alongside their exact entry-level `equal-G` statistics (`1,024` i.i.d. `w` draws per FIB = `20,480` total draws, Appendix E.5):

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

### 4.2 Complete walk, stage-2, dedupe gate, `k4_drive`, pure word-RAM 4-counter `Mach`, composite-primitive audit, and deterministic 4-tuple guards (PROVED)
1. **Window setup (`Attack.ws()`, `L566-L593`):** Draws `M0` via `2` calls to `m.rnd256(s.orc)` (each charged `+1 ov`), unpacks `16` 32-bit words into `s.m0`, computes `sr = m.h(IV, m0)` (`+1 oh`), copies `sr` into `s.cv_w` via explicit `m.ld`/`m.st`, computes `consts_m(m, cw_)`, and checks `scr_cw9_m(m, w9)` (repeating up to `DTRY = 32,768`; on `32,768` consecutive failures, probability `(127/128)^32768 < 2^-370`, sets `s.sk = 1` and returns safely). Once `scr_cw9_m` passes, `ws()` invokes `s.cap(G_WS_FIN, "ws_fin")` (whose guard reserve `(1024, 130000, 512, 0)` stays **live across the `ws_fin -> g8` transition**, never cleared in `run_window`), computes `f9_targets_m`, fills the `161` 256-bit constant bit-masks `s.km[0..160]` via `_bkm`, zeroes `s.tab`, `s.qw`, `s.bmp`, and initializes `s.LA` and `s.R0` via metered `m.st` loops (`_zf`).
2. **Fixed combinational 28-bit walk step (`step_syn_fixed(m, z, o, k)`, `L505-L515`):** A single fixed straight-line bit-sliced combinational function calling only `Mach` primitives (`m.x`, `m.a`, `m.r`, `m.n`, `m.ld`, `m.st`, `m.lk`, `m.fa`, `m.my`, `m.mz`, `m.mc`, `m.mp`, `m.x3`, `m.mj`, `m.mq`, `m.ax`, zero inner closures). Every input word (`28` loads from `z` + `161` loads from `k`) is explicitly loaded via `m.ld`/`m.lk`, every output word (`28` stores to `o`) is explicitly stored via `m.st`, and every 2-input Boolean gate is counted in `m.ob` (`m.n` = `0`-gate NOT), costing **exact `(1,197 ob, 217 oc, 0 ov, 0 oh)` per 256-lane parallel step**.
3. **256-lane DP walk, stage-2 pair resolution, and `3,072`-claw dedupe gate (`P.WIN = 2^25`, `P.DPB = 5`, `P.CMP1 = 6`, `P.MIN_EL = 24`, `P.GATE = 3,072`, `P.DSLOTS = 4,096`):**
   - `iter1` (`L887-L906`) steps `256` parallel lanes via `step_syn_fixed`, extracts 23-bit DP hits (`DPB = 5`), hashes into the 6-slot-per-word table `s.tab` (`19,456` 256-bit words = `116,736` records) using `_slot6`, enqueues matching pairs into `s.qw` (`QCAP = 640`, flush at `QFULL = 384`), and executes `cutscan` every `CUTP = 128` iterations (`MAXS = 384`).
   - `stage2` (`L831-L886`) resolves queued pairs on the `WHEEL = 512` timing wheel, isolates the exact 28-bit merge pair `(va, vb)`, maps to `(a0, u)`, checks `F9` (`m.iF` / packed `W[9]` `s0` diff) and `FMW[hi>>4]`, deduplicates `(a0, u)` in the `4,096`-slot 64-bit open-addressed table `(s.kw_, s.bmp)` (`k4d`, `100%` metered via `Mach`), and invokes `k4_eval` on each novel claw up to `P.GATE = 3,072` (`GateFullStop`).
4. **Global outer driver (`k4_drive`, `L940-L947`) — exact deterministic worst-case proof:**
   - **One-time `Attack.__init__(..., dm=a)` (`L556-L562`):** Zero-fills all `32` `Attack` arrays via `a.za(n)` (`_zf(a, arr, n)` charges `4n + 2` `a.oc` ops; `sum(n) = 22,817`), charging exact `4 * 22,817 + 2 * 32 = 91,332 <= K4_INIT_PRICED = 100,000` `a.oc` ops once.
   - **Per-window loop body (`L942-L946`):** `a.jlt(i, nw)` (`2`) + four pre-launch budget checks `a.jlt(GB_*, a.ad(*, *))` (`4 * 3 = 12`) + `A.reset_window(a, f)` (`_zf(a, s.rf, 6)` = `4*6 + 2 = 26`) + four counter additions `a.ad(...)` (`4`) + `a.jnz(A.success)` (`2`) + `a.ic(i)` (`1`) = **exact `47 <= K4_DRV = 64` `a.oc` ops per window** (verified live in `r39k4-window-small` Trial 0: `drive_oc = 91,381 = 91,332 + 47 + 2`).
   - **Terminal exit iteration:** `a.jlt(i, nw)` failing (`2`) or `a.jlt` + `<= 4` budget checks breaking (`<= 14`), both **`<= 64 = K4_DRV`**.
   - **Deterministic worst-case upper bound across all `<= K4_BW` iterations:** `K4_INIT_PRICED + (K4_BW + 1) * K4_DRV = 100,000 + (15130210923491715409956 + 1) * 64 = 968333499103469786337248` `a.oc` ops, conservatively priced at `neutral_caps` `K = 6,375` (`4.16x` above `1,532`). Before launching each window, `k4_drive` enforces the exact zero-overshoot pre-check `GB_B < b + g or GB_C < c + h or GB_V < d + j or GB_H < e + k` so cumulative operations never exceed `(GB_B, GB_C, GB_V, GB_H)` on any execution path.
5. **Strict 4-counter `Mach` primitive & composite-method audit (`L18-L67`, `STRICT AST AUDIT (prod+setup): []`):**
   - **`m.ob` (`old_word_ram_primitive_caps: xor256 = 256` gates/op):** Exclusively 256-bit `xor256` (`m.x`), `and256` (`m.a`), `or256` (`m.r`). `not256` (`m.n`) and compile-time constant `fixed-shift256`/`fixed-rotate256` (`m.fsl/fsr/frl`) have published cap `0`.
   - **`m.oc` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates/op):** Exclusively `add-mod-2^256` (`m.ad`, `m.ic`: 1,274), `subtract-mod-2^256` (`m.sb`: 1,274), `not-equal256` (`m.ne`: 511), `jz/jnz/jeq/jne/jge/jlt` (`+2` ops = `3,064 >= 1,021 + 1,532 = 2,553` for compare + conditional branch), and every word-aligned array load/store `m.ld`/`m.st`/`m.lk` (`+1` `add-mod-2^256` address calculation + `0`-gate word load/store). `cap()` (`L907-L914`) uses authentic `m.ad` and `m.jlt` calls (`13` `oc` ops on pass, checking `w[1] < oc_after + R[1]`).
   - **`m.ov` (`neutral_caps: K = 6,375` gates/op):** Every variable shift/rotate (`m.vsl`, `m.vsr`, `m.vrl`, `m.vrr`) and every 256-bit oracle draw `m.rnd256(s.orc)` (`+1 ov`).
   - **`m.oh` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates/compression):** Every literal 39-round SHA-256 compression executed online via `m.h(cv, w16)` (`+1` per `M0` draw in `ws()`, `+2` per `W[17]`/`F8` collision verification in `_k4f()`).
   - **Exact gate-decomposition audit of every composite `Mach` helper (`L48-L67`):**

| `Mach` Composite Method (Line) | Exact Primitive Decomposition | Charged Counters | Exact Gate Bound vs Published Caps |
|---|---|---|---:|
| `a3(a,b)` / `s3(a,b)` (`L48-L49`) | 1 `ad`/`sb` + 1 `a(..., M)` | `+1 oc, +1 ob` | `1,532 + 256 = 1,788 >= 1,274 + 256` |
| `S0`/`S1`/`s0`/`s1` (`L50-L53`) | 2–3 fixed shifts (`0`) + 1 `or` + 2 `xor` | `+3 ob` | `3 * 256 = 768` (exact 3 256-bit logic ops) |
| `CH(e,f,g)` / `MJ(a,b,c)` (`L54-L55`) | `CH`: 1 `not` (`0`) + 2 `and` + 2 `xor` (or `and/xor/and/xor`); `MJ`: `a&b ^ c&(a^b)` = 2 `and` + 2 `xor` | `+4 ob` | `4 * 256 = 1,024` (exact 4 256-bit logic ops) |
| `iF(w,D,T)` (`L56`) | `jeq(s3(s0(a3(w,D)), s0(w)), T)` (calls metered methods) | `+8 ob, +4 oc` | Exact sum of metered callees |
| `fa(u,v,c)` (`L57`) | Full adder `t=u^v; s=t^c; co=(t&(v^c))^v` = 4 `xor` + 1 `and` | `+5 ob` | `5 * 256 = 1,280` (exact 5 256-bit logic ops) |
| `my(u,v)` / `mz(u,v)` (`L58-L59`) | 2:1 mux `v^(z&(u^v))` (`mz` adds 1 `not` = `0`) = 2 `xor` + 1 `and` | `+3 ob` | `3 * 256 = 768` (exact 3 256-bit logic ops) |
| `mc(i,e,j)` / `mp(i,v)` (`L60-L61`) | `mc`: 2 `lk` + 1 `xor` + 1 `and`; `mp`: 1 `lk` + 1 `not` (`0`) + 1 `and` | `+2 ob,+2 oc` / `+1 ob,+1 oc` | Exact sum of `lk` + bitwise ops |
| `x3` / `ax` / `mj` (`L62-L64`) | `x3`: 2 `xor`; `ax`: 1 `xor` + 1 `and`; `mj`: 3 `xor` + 1 `and` | `+2` / `+2` / `+4 ob` | Exact 256-bit logic op counts |
| `mq(s_,d,u,v,c)` (`L65`) | `my` (`3`) + `mz` (`3`) + `fa` (`5`) = 11 256-bit logic ops | `+11 ob` | `11 * 256 = 2,816` (exact sum `3 + 3 + 5`) |
| `za(n)` (`L67`) | Allocates `n`-word array + calls `_zf(s, a, n)` (`4n+2` `oc`) | `+(4n+2) oc` | 100% static-RAM zero-fill metered |

6. **Deterministic 4-tuple guard table & unconditional per-window caps (`WMAX_CAP = (235000000, 275000000, 15000000, 4000)`):** Every `cap(R)` call verifies `(m.ob + R[0] <= w[0])`, `(m.ov + R[2] <= w[2])`, `(m.oh + R[3] <= w[3])`, and `(m.oc_after + R[1] <= w[1])` using authentic `m.ad`/`m.jlt` ops, guaranteeing `(m.ob, m.oc, m.ov, m.oh) <= WMAX_CAP` upon `CapStop` or normal exit. In particular, **`s.cap(G_G11, "g12")` at the very top of `_k4f` (`L624`)** guarantees that even when multiple Stage-0 blocks trigger `_k4f` within a single `k4q` call, every inter-guard segment is strictly bounded by `G_G11 = (60000, 90000, 8000, 0)`. Across all **`10,240` full `win = 2^25` windows** (`4,096` selection + `4,096` held-out + `2,048` `en-2048x16` = `31,457,280` claws), INCLUDING live `ws_fin -> g8` and `g11 -> g12` checking: **`0 / 10,240` guard violations**, global maximum inter-guard deltas `max_d = (3,929, 82,608, 447, 2)` — strictly below every guard reserve:

| Guard | Location | Reserve `(ob, oc, ov, oh)` | Purpose / Deterministic Inter-Guard Envelope |
|---|---|---:|---|
| `G_WS` | `ws()` draw loop top (`L568`) | `(64, 512, 64, 2)` | Covers 1 `M0` draw (`2 rnd256`), `16` unpacks, `Compress_39` (`+1 oh`), `consts_m`, `scr_cw9_m` |
| `G_WS_FIN` | `ws()` post-screen init (`L582`, live `-> g8`) | `(1024, 130000, 512, 0)` | Covers `f9_targets_m`, `161` `s.km` masks, `_zf` on `tab/qw/bmp`, `LA`, `R0` (`max dc = 82,608`) |
| `G_G8`, `G_G1`, `G_G7`, `G_G9` | `iter1` (`it % 16 == 0`), DP hit, `stage2` entry/exit | `(32000, 28000, 4000, 0)` | Covers up to 16 `step_syn_fixed` steps (`19,152 ob`, `3,472+ oc`) + DP hit / `stage2` transition |
| `G_G2` | `iter1` `cutscan` (`it % 128 == 0`) | `(60000, 60000, 12000, 0)` | Covers up to 256-lane `cutscan` re-seeding + next 16 `iter1` steps |
| `G_G6`, `G_GF_CONT` | `stage2` merge + `k4d` / post-`k4_eval` | `(40000, 160000, 32000, 0)` | Covers adversarial `4,096`-slot `k4d` probing (`<= 120k oc`, `<= 16k ov`) |
| `G_G11` (`g11`, `g12`), `G_G13`, `G_G14` | `k4_eval` entry (`L612`), **`_k4f` entry (`L624`)**, survivor, class test | `(60000, 90000, 8000, 0)` | Bounds every `k4q` -> `_k4f` block sweep (`max db = 3,929`) and `_k4f` `W9C`/`kw_m` check |
| `G_G15` | `_k4f` mate verification (`L662`) | `(60000, 90000, 12000, 4)` | Covers mate `kw_m` + 2 literal 39-round compressions (`+2 oh`) + `_pk8` 128-byte output |
| `G_G10`, `G_GF_LAST` | `run_window` exit / `GateFullStop` | `(32, 64, 32, 0)` / `(0, 64, 0, 0)` | Covers terminal cleanup and return |

### 4.3 Complete Disjoint Phase-S & Phase-W Itemized Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase at Full `32 B/word`, `memory_log2_bytes = 20.0`)
Every single data word across **both** startup setup (**Phase S**: `_init_setup()`, `L184-L464`, running 5 sequential disjoint sub-functions `S0 -> S1a -> S1b -> S2a -> S2b` and freeing all temporary arrays upon return with **zero leaked setup globals**) and online execution (**Phase W**: `k4_drive` + `Attack`, `L555-L947`) is billed conservatively at a **full `32 B` (256-bit word) per entry** (zero sub-word bit-packing assumed), plus `64` stack/register words (`2,048 B`) and a `250,000 B` instruction-code/runtime envelope. Peak memory across EVERY sub-phase is strictly below `1 MiB = 1,048,576 B = 2^20`:

| Execution Phase | Live Persistent Globals (`32 B/w`) | Live Local / Temporary Arrays (`32 B/w`, verified via runtime `Mach.za` trace) | Stack (`32 B/w`) | Total Data (`32 B/w`) | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|---:|---:|:---:|
| **Phase S0 (`_init_dfa`, `L164`)** | `421` (`K, IV, CV_PUB, M_PUB, K4_DL, T124_*, RI, FS, W9C, G_*, _CA.._TS`, scalars) | `4,217` (`LA[396], LN[99], SD[3656], SN[33], SO[33]`) | `64` | `4,702` (`150,464 B`) | **`400,464 B`** (`391.1 KiB`) | YES |
| **Phase S1a (`s1a`, `L188`)** | `421` + `D[4,217]` | `7,072` (produces persistent `K4_LW[4], K4_GI[64], K4_QW[256], MD1[4], TD2[4]` + locals; freed on return) | `64` | `11,774` (`376,768 B`) | **`626,768 B`** (`612.1 KiB`) | YES |
| **Phase S1b (`s1b`, `L236`)** | `753` + `D[4,217]` | `16,137` (`K4_BO[7], K4_PL[612], K4_LM[34]` + `fm[2048], ua[1024], eh[6912], ex/ep[3072], ...`, `_mk_B[106]`; locals freed on return) | `64` | `21,171` (`677,472 B`) | **`927,472 B`** (`905.7 KiB`) | YES |
| **Phase S2a (`s2a`, `L325`)** | `1,406` + `D[4,217]` | `7,370` (8-packed `fw[1536], nf[1536], fh[640], fa[384], na[384], lh[2048], ul/uh[384], ...`, `_mk_B[106]`; returns `1,128` words `(fh, fa, ph, hb)`) | `64` | `13,057` (`417,824 B`) | **`667,824 B`** (`652.2 KiB`) | YES |
| **Phase S2b (`s2b`, `L380`)** | `1,406` + `D[4,217]` + `1,128` (`fh,fa,ph,hb`) | `13,958` (`eh[1600], bx[2200], bm_[8800], bm[384], bw/nb[640], ba/na[160], FMW[64], _mk_B[106], _rch[4]`; all temporaries + `D` freed on `_init_setup` exit) | `64` | `20,773` (`664,736 B`) | **`914,736 B`** (`893.3 KiB`) | YES |
| **Phase W (`k4_drive` + `Attack`, `L555-L947`)** | **`1,467`** (ALL 101 resident prod globals; ZERO leaked setup globals) | **`22,832`** (ALL 32 `Attack` arrays `22,817` w: `tab[19456], kw_[1024], qw[640], wh[512], LA[256], km[161], rec/fs[256], b2[96], R0/R1/sav[84], b1[56], y/r2/o2[96], ...` + `Attack` scalars) | `64` | **`24,363`** (`779,616 B`) | **`1,029,616 B`** (`<= K4_MEM = 1,030,672 B`) | **YES** |

- **Declared memory coordinate:** `memory_log2_bytes = 20.0` (strictly dominates BOTH Phase S `927,472 B` and Phase W `1,029,616 B <= K4_MEM = 1,030,672 B <= 1,048,576 B = 2^20`; even counting every post-`__init__` attribute, method reference, and full Python call-stack frame across the deepest call chain at `32 B/word` adds `< 430` words = `1,043,344 B < 1,048,576 B = 2^20`), giving `max(0, 20.0 - 20) = 0.0` memory penalty.

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 51.250835800504`, `220 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L184-L464`) executes once deterministically at startup using 100% `Mach`-metered flat 1D integer-array operations (`Mach.za` zero-fills every array directly; zero magic zero-fill constant, zero `for`/comprehensions/`dict`/`set`/`lambda`/`sorted`), measuring exact `K4_SETUP = _K4_BUILD_OPS = 42,673,618 <= K4_SETUP_PRICED = 50,000,000` with `_K4_BUILD_OH = 0` (asserted live in `r39-transplant-claw` and charged in `gate-ledger.json` under `one_time_setup_word_ops` at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 51.250835800504`):** Bounded Stage-1 (`stage1_sfs_search`) + Stage-2 (`stage2_t124_search`) advice construction (Section 2.6) is unconditionally charged at `2^43 = 8,796,093,022,208` literal `sha256-r39` target compressions (`N = 67,133`) **plus** `2,812 * 2^43 + 2^40 = 24735713090076672` auxiliary word-RAM operations (`K = 6,375`, `offline_preprocessing_aux_word_ops`) **plus** `K4_SETUP_PRICED = 50000000` startup word-RAM ops (`K = 6,375`), totaling `G_preproc = 158280679380848673664` Boolean gates = `2^51.250835800504` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 51.250835800504`).

---

## 5. Fresh Empirical Panels (28-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

Every single one of the **28** statistically estimated ledger parameters (`R_LB`, `MU_B`, `MU_C`, `MU_V`, `MU_H`, `EN_LB`, `EN_SQ_UCB`, `p_tail`, plus all `20` individual FIB entry-level `R_eq(fi)` UCBs) is measured on our **exact frozen `v7` algorithm** with a **28-way Bonferroni one-sided confidence bound (`alpha_i = 0.01 / 28 = 1/2800`, `>= 99%` joint FWER)**, using exact distribution-free Clopper-Pearson bounds for binary retention (`R_LB`) and exact regularized-incomplete-beta (`ibeta`) Student-t quantiles (`t_{27} = 3.818312654200`, `t_{1023} = 3.394362081750`, `t_{2047} = 3.389189532685`, `t_{4095} = 3.386610489586`) for continuous means.

### 5.1 Fresh 8,192-window `v7` 4-counter selection / capped held-out panel (`R_LB` and `MU_B, MU_C, MU_V, MU_H`)
- **0-op C-vs-Python parity (Appendix A):** Before running the 8,192-window panels, `walk_engine_v7.c` (incorporating `g12` at the top of `k4fin`) was verified **100.000000% 0-op identical** to shipped `experiments/r39joint_k8_f9syn_k4.py` across 3 full `win = 2^25` windows (`seeds 9,200,001..9,200,003`, `check=True`): exact `(ob, oc, ov, oh) = (211143263, 247677958, 12940741, 40)`, `(204538822, 242069277, 12543236, 75)`, `(210319960, 247171127, 12918595, 315)`, exact `cnt = 3,072`, exact `rmax`, and all `36,864` 4-tuple claw stamps, **`delta = (0, 0, 0, 0)`**, `guard_fail = 0` (including live `ws_fin -> g8` and `g11 -> g12`). Hence `extras = [0, 0, 0, 0]`.
- **Selection panel (`9,210,001..9,214,096`, `4,096` windows, uncapped):** `4,096 / 4,096` saturated `gate = 3,072` (`0` guard violations, `max_d = (3,929, 82,608, 401, 2)`), selection maxima `max(rmax) = (226,194,624, 261,076,341, 13,967,260, 1,245)`, means `(211,113,088.43, 247,983,766.93, 12,973,024.79, 136.50)`. Freezing the 4-tuple cap strictly from the selection panel with `> 6 sigma` headroom gives **`WMAX_CAP = (235,000,000, 275,000,000, 15,000,000, 4,000)`**.
- **Disjoint held-out pricing directly under frozen `WMAX_CAP` (`9,214,097..9,218,192`, `4,096` windows, Appendix E.1 block SHA-256 `ec356d42a39b486593721054dff472c12f856f547aa8e008d9cb891e9ff0495b`):**
  - Executed **directly under `WMAX_CAP = (235,000,000, 275,000,000, 15,000,000, 4,000)`**: **`4,096 / 4,096`** completed all `3,072` claws uncapped (`0` cap hits, `0` guard violations, `max_d = (3,922, 82,608, 447, 2)`).
  - **Distribution-free retention (`R_LB`):** Letting `S_full = #{i : cnt_i == 3,072} = 4,096 / 4,096`, the exact distribution-free Bonferroni-28 Clopper-Pearson lower bound on `P(cnt == 3,072)` is `(1/2800)^{1/4096}`, rounded down at 8 decimals to **`R_LB = 0.99806404`** (zero normality assumption on binary retention).
  - **Per-counter Bonferroni-28 exact Student-t UCBs (`df = 4,095`, `t = 3.386610489586`, `extras = [0, 0, 0, 0]`):**
    - `ob` (`256` gates): mean `211,097,360.44`, s.d. `3,776,847.56`, max `227,225,060 <= 235,000,000` -> **`MU_B = 211297216`**
    - `oc` (`1,532` gates): mean `247,970,482.44`, s.d. `3,266,439.23`, max `262,187,581 <= 275,000,000` -> **`MU_C = 248143329`**
    - `ov` (`6,375` gates): mean `12,972,290.51`, s.d. `237,616.91`, max `13,991,511 <= 15,000,000` -> **`MU_V = 12984865`**
    - `oh` (`67,133` gates): mean `128.96`, s.d. `127.40`, max `1,484 <= 4,000` -> **`MU_H = 136`**

### 5.2 Independent `F8` entry & second-moment cross-claw panel (`EN_LB` and `EN_CROSS_UB`, Bonferroni-28)
From `2,048` fresh independent `scr_cw9_m`-screened windows (`seeds 9,220,001..9,222,048`, verified **`2,048 / 2,048` full windows under frozen `v7` `WMAX_CAP` with `walk_engine_v7`, `0` guard violations, `max_d = (3,892, 82,608, 405, 2)`, and 100.000% bit-exact 6,291,456-claw FIB-sequence parity with the extracted `en-2048x16` block**), extracting the `16` evenly spaced claws at indices `[0, 192, 384, ..., 2880]` per window (`32,768` real claws; Appendix E.2 block SHA-256 `2e1a8312823f45c8a98c64863346b82b1188d6114241f37886bf308f5666a34d`):
- **`F8`-entries/claw (`EN_LB`):** per-window 16-claw average `we_w` has mean `2,314,621.04` (s.d. `277,927.64`; exact `F8/TOT` ratio `0.07036470` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.074%`), Bonferroni-28 exact Student-t LCB (`df = 2,047`, `t = 3.389189532685`) -> **`EN_LB = 2293806.69`**.
- **Exact Cauchy-Schwarz cross-claw second-moment bound (`EN_CROSS_UB`, handling arbitrary `cv`-level correlation):** Letting `X_c` denote the `F8`-valid entry count of claw `c` in a window, for any 16-claw sample mean `we = (1/16) sum_{j=1}^{16} X_{c_j}` we have the exact inequality
  $$\mathbb{E}[we^2] = \frac{1}{16} \mathbb{E}[X_c^2] + \frac{15}{16} \mathbb{E}[X_c X_{c'}] \ge \mathbb{E}[X_c X_{c'}]$$
  (since $\mathbb{E}[X_c^2] \ge \mathbb{E}[X_c X_{c'}]$ by Cauchy-Schwarz). Taking the Bonferroni-28 Student-t UCB on `we^2` (`sqrt(EN_SQ_UCB) = 2,352,108.63`) and dividing by `EN_LB` gives the **exact `F8`-entry-level cross-claw ratio bound**
  $$\frac{\mathbb{E}[X_c X_{c'}]}{\mathbb{E}[X_c]} \le \frac{\text{UCB}_{28}(\mathbb{E}[we^2])}{\text{EN\_LB}} \le \text{EN\_CROSS\_UB} := 2411893,$$
  accounting for **both** exact `F8`-valid entry multiplicity AND any `cv`-level positive covariance between distinct claws in the same window.

### 5.3 Exhaustive `2^32` 64-group row-19 mate proof, `20,480`-`w` exact entry-level `equal-G` panel, and cross-claw parity
1. **Exhaustive `2^32` 64-group row-19 mate exclusion (EXHAUSTIVE):**
   - Starting from the exact step-16/17 states `(BA[16..21], BE[16..21])` and `(CA[16..21], CE[16..21])`, let `P subset Z_{2^32}` be the set of round-18 words `W[18]` keeping the exact round-18 XOR state differences `(dA[22], dE[22]) = (0x40000000, 0)` AND admitting round-19 modular differences `dA[23] = 0` and `dE[23] in {+-2^19 +- 2^5}`. Exhaustive enumeration over all `2^32` words gives exact `|P| = 65,536` and difference set `D := (P - P) mod 2^32` of cardinality **`|D| = 9,427,275`**.
   - Two mates `(a2, a3)` and `(a2, b3)` sharing the same key `(a2, kappa)` on the same claw `(cv, a0, a1, u)` with `d := (b3 - a3) mod 2^32 != 0` keep `W[0..2]` and `W[10]` fixed while shifting `W[3]` by `+d` and `W[11]` by `-d`, shifting `W[18]` by `Delta(W[3], d) := (s0((W[3] + d) mod 2^32) - s0(W[3]) - d) mod 2^32`. Both mates stay on the trail through row 19 only if `W[3] in B_d := {w in Z_{2^32} : Delta(w, d) in D}`.
   - Exhaustive `2^32` enumeration across **all `230` distinct nonzero mate offsets** in all `64` groups proves: **`0` occurrences of `Delta(W[3], d) == 0`**, and exact pointwise worst-case mate sum across all `2,048` classes:
     `max_{a3} sum_{b3 != a3 in group} |B_{b3 - a3}| = 5,906,482` (attained at `gi = 0, a3 = 0x01d61437`),
     giving **`eps_mate = 5,906,482 / 2^32 = 1.375210e-3`** and **`eps_mate / 2 = 5,906,482 / 2^33 = 6.876050e-4`** (empirically corroborated by **`0 / 568`** `F8`-passing mates past round 19 across `6,675` mates in `mate-28-v7`).
2. **Exact entry-level `20,480`-`w` 20-`FIB` `equal-G` panel (PROVED ALGEBRAIC CANCELLATION + MEASURED, Appendix E.5 block SHA-256 `6dc0694090eab283abeb12b65d7f0ca8dba9c2230098bc802e65b622dc4898ea`):**
   - For any fibre `fi` with `H4`-valid entry set `E(fi)` (`|E(fi)| = EN[fi]`) partitioned into keys `k = (a2, kappa)` of exact multiplicity `m(k) in {1..32}` (`sum_k m(k) = EN[fi]`), let `S(g) := sum_{k : G(k) = g} m(k)` be the total entry mass mapped to bucket `g = (s0((a2 + w) mod 2^32) - a2 - kappa) mod 2^32`.
   - For any ordered pair of distinct-key entries `(e in k, e' in k', k != k')` in the same claw, bounding the conditional probability `P(e' hits F8 & collides | e hits W17 & F8 & collides, G(k) = G(k')) <= 1` trivially (requiring NO independence assumption on `e'`), the factor `2^-32 * p_F8 * p_tail` **cancels identically** between the numerator `P(e hits W17 & F8 & collides)` and the denominator `E[Z_claw | fi] = EN[fi] * 2^-32 * p_F8 * p_tail`, leaving the **exact entry-level ratio** (with ZERO `Q4_UB` truncation and ZERO key-vs-entry mismatch):
     $$R_{\text{eq}}(fi, w) := \frac{\sum_g \left(S(g)^2 - \sum_{k : G(k) = g} m(k)^2\right)}{\text{EN}[fi]}.$$
   - Across `1,024` i.i.d. uniform `w` draws for **each** of the `20` kept `FIB`s (`20,480` total draws, `splitmix64` seed `0x20261204F9514007`, Appendix E.5), every fibre's mean matches the theoretical `EN[fi] / 2^32` to `~0.1%` (worst fibre `hi = 162`: `EN = 62,955,816`, `EN / 2^32 = 0.01465804`, observed mean `R_eq = 1.4655265143e-02`, s.d. `9.8595536465e-04`, `max S(g) = 80`). Taking the maximum over all 20 individual Bonferroni-28 Student-t UCBs (`df = 1,023`, `t = 3.394362081750`) yields **`R_EQ_UB = 0.014760`**, contributing **`R_EQ_UB / 2 = 0.007380`** uniformly across all 20 FIBs.
3. **Cross-claw parity (`H-cross-claw`):** In the 28-run `mate-28-v7` panel below (`25,152` virtual other-claw trials/arm across `786` verified colliding `cv` clusters), `xa18 = 12,589` vs random-`cv` baseline `xu18 = 12,683` (`ratio = 0.9926`), and **`xa20 = 0 / 25,152`**, **`xu20 = 0 / 25,152`** (confirming the `0 / 79,744` parity of `34f315ca` with `> 9` bits of empirical margin below `EPS_KEY = 2^-7`).

### 5.4 Single-carrier `acc` SMC tail panel (`p_tail = 2^-75.381583`, 28-run entry-weighted `_run_mate` participant panel + 14 independent organizer Docker KATs, Bonferroni-28)
To price `p_tail` conservatively on the **single accepted carrier `acc`** alone using exact entry-weighted `(hi, gi)` sampling (`P(hi, gi) proportional to REACH_DIST[hi] * tt(hi, gi)`, self-asserted `sum(gw) == _KEN[k]` inside `_dfg`), we executed **`28` independent runs** (`mate-28-v7`, `sha256("v7-mate-panel:r39-mate-XX:trial:T")`, `XX = 01..28`, `NB = 100` particles, `LF = 2,048` bit-sliced lanes -> `204,800` trials/arm/run, **`5,734,400` trials/arm total**) of the **exact shipped `_run_mate` routine inside `experiments/r39joint_k8_f9syn_k4.py`** (Appendix E.4 block SHA-256 `cba8e7465899e0d2e952de992519634f60a98161b21e11849b2ac2325994eda0`). Independently, the 14 organizer Docker KATs `r39-mate-01..14` re-execute the identical `_run_mate` function on fresh organizer-injected seeds. Every collision hit is verified end-to-end by full 39-round `_c39_w(cv, w) == _c39_w(cv, k2(w))` and classified by exact claw parity `(a0 & 1, W[1] & 1)`; the unbiased direct parity-01 (`a0` even, `u = W[1]` odd) estimator on run `i` is `p_i = 4 * 2^{l2_i} * cls01_i / 204,800`:

| Run | `hi` | `gi` | `l2` | `hits` | `cls01` | `PUB` | `mates` | `mates_f8` | `through19` | `xa18`/`xu18` | `xa20`/`xu20` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-01` | `161` | `27` | `-61.172468` | `24` | `5` | `32` | `255` | `31` | `0` | `401`/`387` | `0`/`0` |
| `r39-mate-02` | `160` | `59` | `-61.709165` | `27` | `6` | `33` | `245` | `19` | `0` | `404`/`449` | `0`/`0` |
| `r39-mate-03` | `163` | `53` | `-61.438031` | `36` | `10` | `23` | `254` | `13` | `0` | `558`/`587` | `0`/`0` |
| `r39-mate-04` | `226` | `31` | `-62.222660` | `30` | `8` | `27` | `192` | `14` | `0` | `480`/`473` | `0`/`0` |
| `r39-mate-05` | `162` | `24` | `-61.968496` | `24` | `3` | `25` | `324` | `28` | `0` | `382`/`383` | `0`/`0` |
| `r39-mate-06` | `222` | `61` | `-61.424323` | `21` | `2` | `22` | `155` | `14` | `0` | `342`/`348` | `0`/`0` |
| `r39-mate-07` | `162` | `59` | `-61.633560` | `39` | `9` | `30` | `437` | `29` | `0` | `626`/`585` | `0`/`0` |
| `r39-mate-08` | `158` | `63` | `-62.221296` | `38` | `9` | `26` | `418` | `27` | `0` | `609`/`603` | `0`/`0` |
| `r39-mate-09` | `160` | `59` | `-61.391947` | `28` | `13` | `34` | `320` | `28` | `0` | `431`/`456` | `0`/`0` |
| `r39-mate-10` | `161` | `10` | `-61.429639` | `26` | `8` | `30` | `178` | `9` | `0` | `430`/`441` | `0`/`0` |
| `r39-mate-11` | `161` | `59` | `-61.287057` | `22` | `3` | `35` | `286` | `27` | `0` | `353`/`353` | `0`/`0` |
| `r39-mate-12` | `159` | `26` | `-62.193135` | `16` | `3` | `30` | `132` | `9` | `0` | `244`/`263` | `0`/`0` |
| `r39-mate-13` | `223` | `27` | `-61.558184` | `25` | `8` | `27` | `221` | `17` | `0` | `413`/`408` | `0`/`0` |
| `r39-mate-14` | `162` | `39` | `-61.897153` | `30` | `11` | `36` | `88` | `13` | `0` | `482`/`503` | `0`/`0` |
| `r39-mate-15` | `162` | `58` | `-61.112790` | `31` | `11` | `27` | `265` | `28` | `0` | `513`/`496` | `0`/`0` |
| `r39-mate-16` | `162` | `58` | `-62.334537` | `16` | `4` | `28` | `165` | `12` | `0` | `269`/`264` | `0`/`0` |
| `r39-mate-17` | `161` | `58` | `-61.764246` | `24` | `5` | `20` | `284` | `23` | `0` | `419`/`389` | `0`/`0` |
| `r39-mate-18` | `224` | `59` | `-62.438597` | `24` | `6` | `31` | `194` | `17` | `0` | `398`/`405` | `0`/`0` |
| `r39-mate-19` | `162` | `27` | `-61.271105` | `37` | `12` | `26` | `299` | `23` | `0` | `587`/`584` | `0`/`0` |
| `r39-mate-20` | `96` | `11` | `-61.761776` | `25` | `7` | `18` | `74` | `12` | `0` | `381`/`395` | `0`/`0` |
| `r39-mate-21` | `160` | `58` | `-62.154850` | `30` | `6` | `27` | `330` | `22` | `0` | `471`/`479` | `0`/`0` |
| `r39-mate-22` | `161` | `59` | `-61.525171` | `26` | `6` | `24` | `302` | `29` | `0` | `424`/`418` | `0`/`0` |
| `r39-mate-23` | `162` | `10` | `-62.008545` | `37` | `5` | `39` | `277` | `34` | `0` | `586`/`611` | `0`/`0` |
| `r39-mate-24` | `225` | `59` | `-62.240310` | `38` | `5` | `37` | `316` | `30` | `0` | `634`/`600` | `0`/`0` |
| `r39-mate-25` | `225` | `57` | `-61.439997` | `22` | `7` | `28` | `150` | `13` | `0` | `343`/`371` | `0`/`0` |
| `r39-mate-26` | `98` | `27` | `-62.140431` | `29` | `5` | `35` | `192` | `13` | `0` | `458`/`444` | `0`/`0` |
| `r39-mate-27` | `95` | `47` | `-61.370461` | `32` | `5` | `23` | `125` | `13` | `0` | `498`/`524` | `0`/`0` |
| `r39-mate-28` | `163` | `20` | `-62.187221` | `29` | `6` | `43` | `197` | `21` | `0` | `453`/`464` | `0`/`0` |

- **Totals across 28 participant runs (`5,734,400` trials/arm):** **`786` verified full 39-round 20-`FIB` collisions** (`188` class-01 = `23.92%`) vs **`816` `PUB` collisions** (`190` class-01 = `23.28%`; all-parity mean `2^-74.539439` vs `PUB` `2^-74.505975`, matching `34f315ca`'s 61,440-seed `acc` mean `2^-74.438146` within `0.10` bits); **`6,675` mates checked -> `568` passed `F8` -> `through19 = 0 / 568`**; cross-claw `xa18 = 12,589` vs `xu18 = 12,683`, **`xa20 = 0 / 25,152`, `xu20 = 0 / 25,152`**.
- **Direct parity-01 exact Bonferroni-28 Student-t LCB (`df = 27`, `t = 3.818312654200`):** mean `2^-74.557082` (s.d. `2.171e-23`), exact LCB rounded conservatively down at 6 decimals to **`p_tail = 2^-75.381583`**. (Because `Attack._k4f` tests full 39-round compression equality `m.h(s.cv_w, wm) == m.h(s.cv_w, w2)` without restricting internal rounds `18..38`, any additional non-`acc` carriers can only increase true collision probability above this single-carrier `acc` lower bound.)

---

## 6. Probability Space, Second-Order Bonferroni Proof (`>= 0.391 > 0.39`), 4-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 4-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed 220 B advice, the algorithm's random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.rnd256(s.orc)` (until `scr_cw9_m(m, w9)` passes, capped at `DTRY = 32,768`) and walks deterministically from `RI` on the random `cv`-keyed 28-bit step function `step_syn_fixed`. The success event `E_succ` is that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` (`Msg_A != Msg_B`, `SHA256_39(Msg_A) == SHA256_39(Msg_B)`) before exhausting any of the 4 global budgets `(GB_B, GB_C, GB_V, GB_H)`.
- **Single-window second-order Bonferroni lower bound (conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 3072 \}$):** Let $Z_i$ be the number of colliding `(claw, a2, a3)` triples evaluated in window $i$ before `WMAX_CAP` or `GateFullStop`. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99806404$. Conditional on $E_{\text{full}}$ (note that `2,048/2,048` windows in `en-2048x16` satisfied $E_{\text{full}}$, so `EN_LB` and `EN_SQ_UCB` directly estimate moments conditional on $E_{\text{full}}$), under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 3072 \cdot 2293806.69 \cdot 2^{-32} \cdot 2^{-75.381583}, \qquad \mu_w := R_{\text{LB}} \cdot 3072 \cdot 2293806.69 \cdot 2^{-32} \cdot 2^{-75.381583}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes:
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded by `eps_mate / 2 = 5,906,482 / 2^33 = 0.00068761` (`H7-mate-row19`, exhaustive over all `2^32` words and all `230` offsets);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by exact entry-level ratio `R_EQ_UB / 2 = 14760 / 2,000,000 = 0.00738000` (`H-equal-G-transfer`, zero truncation, zero key-vs-entry mismatch);
  3. **Distinct claws `c != c'`:** bounded via Cauchy-Schwarz `E[X_c X_{c'} | E_full]/E[X_c | E_full] <= EN_CROSS_UB = 2411893` by `3,071 * EN_CROSS_UB * 2^-32 * EPS_KEY / 2 = 3,071 * 2411893 / 2^40 = 0.00673656` (`H5-w17-uniform`, `H-EN-transfer`, `H-cross-claw`);
  applying the second-order Bonferroni inequality conditional on $E_{\text{full}}$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ gives:
  $$P(Z_i \ge 1) \ge P(E_{\text{full}}) \cdot P(Z_i \ge 1 \mid E_{\text{full}}) \ge R_{\text{LB}} \cdot \mathbb{E}[Z_i \mid E_{\text{full}}] (1 - \text{DIV}) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{50866715349959}{3435973836800000} \approx 0.01480416.$$
- **Independent-window amplification & 4-way Hoeffding union bound (targeting `P(E_succ) >= 0.391 > 0.39`):** Across `K4_BW` independent windows (ignoring budget stops), `P(all K4_BW windows fail) <= (1 - mu_w(1 - DIV))^{K4_BW} <= exp(-K4_BW * mu_w * (1 - DIV))`. Setting `delta = 2^-40` (split evenly across the 4 independent bounded counters as `delta_k = 2^-42`, union `<= 4 * 2^-42 = 2^-40`) and targeting strict `+0.001` slack above `0.39`:
  $$\lambda = \frac{-\ln(0.609 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 15130210923491715409956,$$
  gives unconstrained collision probability `>= 0.391 + 2^-40`. For each counter `k in {0, 1, 2, 3}`, the capped window counts `X_{i,k} in [0, WMAX_CAP[k]]` are independent with population mean `<= MU[k]` (`H-global-cost-transfer`); Hoeffding's inequality gives `P(sum_{i=1}^{K4_BW} X_{i,k} > HB_k) <= delta_k = 2^-42`, where
  `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^42) / 2))`.
  Adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` enforced in `k4_drive` yields the four exact program-enforced global budgets:
  - **`GB_B = HB + WMAX_CAP[0] = 3196971445736872521503599811479 + 235000000 = 3196971445736872521503834811479`**
  - **`GB_C = HC + WMAX_CAP[1] = 3754460907156454376329164734462 + 275000000 = 3754460907156454376329439734462`**
  - **`GB_V = HV + WMAX_CAP[2] = 196463746270104661066630124173 + 15000000 = 196463746270104661066645124173`**
  - **`GB_H = HH + WMAX_CAP[3] = 2057708687472048722402499 + 4000 = 2057708687472048722406499`**
  By the 4-way union bound, with probability `>= 1 - 4 * 2^-42 = 1 - 2^-40`, all `K4_BW` windows execute without tripping any global halt, leaving overall ordinary-collision success probability **`P(E_succ) >= (0.391 + 2^-40) - 2^-40 = 0.391 > 0.39`**. On **every** execution path, `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.cap` or proved deterministically worst-case (zero sample scaling, zero subtractions, zero uncapped library calls):

| Ledger Item | Count Basis | Published Cap | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_bit256` | `program_enforced_limit` | `xor256 = 256` | `3196971445736872521503834811479` | `818424690108639365504981711738624` | `10.46%` |
| `online_ctrl_add256` | `program_enforced_limit` | `conditional-branch256 = 1,532` | `3754460907156454376329439734462` | `5751834109763688104536701673195784` | `73.53%` |
| `online_varshift_neutral` | `program_enforced_limit` | `K = 6,375` | `196463746270104661066645124173` | `1252456382471917214299862666602875` | `16.01%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `968333499103469786337248` | `6173126056784619887899956000` | `0.0001%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `50000000` | `318750000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `24735713090076672` | `157690170949238784000` | `<0.0001%` |
| `target_compressions` (`GB_H + 2^43`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `2057708687480844815428707` | `138140157316651554994175387031` | `0.0018%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`7822859495627775810687696115664314`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 64 + 100,000 = (15130210923491715409956 + 1) * 64 + 100000 = 968333499103469786337248` word-RAM operations (deterministic worst-case `91,332 <= 100,000` one-time `Attack.__init__` zero-fill + `47 <= 64`/window + `<= 14 <= 64` exit in `k4_drive` `L940-L947`, conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 50000000` (`K4_SETUP = 42,673,618 <= 50,000,000`, `_K4_BUILD_OH = 0`, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 2812 * 2^43 + 2^40 = 24735713090076672` (charged at `K = 6,375`).
- `target_compressions = GB_H + 2^43 = 2057708687472048722406499 + 8796093022208 = 2057708687480844815428707` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(7822859495627775810687696115664314 / 59,073)) = 96.741111924515` (`-2.331344` full bits below `34f315ca` at `99.072455903389`); `preprocessing_log2 = ceil_12(log2(158280679380848673664 / 59,073)) = 51.250835800504`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `cap()`, `P.DTRY = 32,768`, `P.GATE = 3,072`, or fixed finite constants (`28`, `32`, `34`, `128`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with `(sb, sc, sv, sh) <= (GB_B, GB_C, GB_V, GB_H)`. Whenever `k4_drive` returns `1`, `_k4f` has verified `m.h(s.cv_w, wm) == m.h(s.cv_w, w2)` with `w2 = (wm + K4_DL) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` and `Msg_B = M0 || w2` via `_pk8`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **10** score-critical heuristics (mirroring `claim.json` verbatim, with exact line-range citations):
1. **`H1-stamp-gatefull` (score-critical):** Selection-frozen `WMAX_CAP = (235000000, 275000000, 15000000, 4000)` retains `4,096/4,096` full `3,072`-claw held-out `v7` windows (`0` guard violations including live `ws_fin -> g8` and `g11 -> g12`), giving distribution-free Bonferroni-28 Clopper-Pearson `R_LB = 0.99806404` and exact Student-t UCBs `MU = [211297216, 248143329, 12984865, 136]` (`extras = [0, 0, 0, 0]`). *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Single-carrier `acc` parity-01 tail priced directly from 28 participant runs of shipped entry-weighted `_run_mate` (`5,734,400` trials/arm, `786` hits, `188` class-01, Bonferroni-28 exact Student-t LCB `p_tail = 2^-75.381583`); 14 organizer Docker KATs (`r39-mate-01..14`) verify deterministic assertion-passing completion of the identical `_run_mate` code on fresh organizer-injected seeds. *Limitation:* SMC samples random recovered `cv` and unconstrained `a0` rather than `scr_cw9_m`-screened walk `cv`s and `_ma(ze)`-constrained `a0` (`bit_12 = bit_23 = bit_27 = 0`, `bit_1 = bit_29`); invariance of the rounds `18..38` tail under `scr_cw9_m` screening and `_ma(ze)` constraints on `a0` is an explicit heuristic premise.
3. **`H3-advice-construction` (score-critical):** Bounded Stage-1 (`<= 2^43` compressions, exhibited `stage1_sfs_search` / `stage1_sfs_step = 616 <= 2,812` ops/pair) + Stage-2 (`0` compressions, `<= 6.01e11 < 2^40` word ops, exhibited `stage2_t124_search` / `stage2_t124_step = 17 <= 256` ops/point) offline construction of the `220 B` advice (Section 2.6) and 100% `Mach`-metered startup `_init_setup()` (`K4_SETUP = 42,673,618 <= 50,000,000`, `_K4_BUILD_OH = 0`), totaling `preprocessing_log2 = 51.250835800504`. *Limitation:* Stage-1 ePrint 2026/1120 Table 23 SFS campaign was executed externally by its authors and is priced conservatively at its worst-case `2^43` compression + `2,812 * 2^43 + 2^40` aux-op cap.
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W17PUB` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor byte-uniformity test (`|z| <= 1.05`, Section 2.3a). *Limitation:* heuristic independence for rare deep-tail events.
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 230 mate offsets across all 64 groups (`0` zero-`Delta` hits, exact pointwise `eps_mate/2 = 5,906,482 / 2^33`) + 28-run `_run_mate` tracing (`0 / 568` `F8`-passing mates past row 19 across `6,675` mates), relying on approximate `W[3]` uniformity conditioned on a full collision.
6. **`H-cross-claw` (score-critical):** Declared heuristic ceiling `EPS_KEY = 2^-7` on cross-claw rounds `18..19` survival (`D_cross = 3071 * 2411893 / 2^40`, using exact `F8`-entry second-moment bound `EN_CROSS_UB = 2411893`), backed by 28-run `_run_mate` (`xa18 = 12,589` vs `xu18 = 12,683`, `xa20 = 0 / 25,152`, `xu20 = 0 / 25,152`) and inherited `34f315ca` `0 / 79,744` parity.
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of `MU = [211297216, 248143329, 12984865, 136]` into the 4-way Hoeffding hard-budget ledger (`delta_k = 2^-42`, union `<= 2^-40`), backed by 0-op `v7` C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 32,768-claw Bonferroni-28 bounds `EN_LB = 2293806.69` and `EN_CROSS_UB = ceil(UCB_28(E[we^2]) / EN_LB) = 2411893` (`F8/TOT = 0.07036470` vs `9/128`) to fresh production claws, backed by 100% 6,291,456-claw parity under `walk_engine_v7`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `20,480`-`w` (`20 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (`R_EQ_UB = 0.014760`, worst FIB `hi = 162`, contributing `R_EQ_UB / 2 = 0.007380` via exact algebraic cancellation with zero truncation) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.
10. **`H8-panel-seeds` (score-critical):** Non-selection of contiguous participant panel seed blocks (`9,200,001..9,200,003` parity; `9,210,001..9,214,096` selection; `9,214,097..9,218,192` capped held-out; `9,220,001..9,222,048` `en-2048x16`; `0x20261204F9514007` `equal-g-20fib`; `v7-mate-panel:r39-mate-XX` 28-run tail panel). *Limitation:* no cryptographic `holdout_nonce` pre-commitment (`holdout_nonce` is `null`); absence of seed cherry-picking is explicitly disclosed as a heuristic premise, mitigated by contiguous sequential seed ranges, strict selection/held-out split, exact theoretical density cross-checks, and live organizer Docker execution of all 16 KATs under fresh organizer-injected seeds.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute the single plain-Python stdlib file `experiments/r39joint_k8_f9syn_k4.py` (`65484 B <= 65,536 B`, SHA-256 `5b7826681688859ddc6c8e3d77fb092bb2c3339cd3f90bee4ff78de489659eb1`) inside the organizer's isolated Docker container under fresh organizer-injected seeds (every experiment finishes well inside the `20.0s` Docker timeout):
- **`r39-transplant-claw`:** Trial 0 verifies the published 39-round SFS collision (`sfs_collision = 1`), exhibited `Mach`-metered offline search loops (`stage1_ops = 616 <= 1,024`, `stage1_oh = 2`, `stage2_ops = 191,497`, `stage2_cnt = 2,048`, `m2.oh = 0`), 100% `Mach`-metered startup invariants (`groups = 64`, `classes = 2,048`, `blocks = 34`, `unique_pref = 8,320`, `kept_fibs = 20`, `k4_mem_bytes = 1030672`, `k4_setup = 42673618 <= 50000000`, `_K4_BUILD_OH = 0`), exact 16-step two-message reconvergence on all `64/64` group samples, and `100%` planted `k4q` recovery (`planted_64 = 64`, `planted_20fib = 20`). Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive`:
  - Trial 0 (`win = 2^18`): verifies `k4 = False` off-invariance (`off_inv_ok = 1`), `k4_drive` initialization + outer-loop metering (`drive_ok = 1`, `drive_oc = 91,381 <= K4_INIT_PRICED + 2*K4_DRV = 100,128`), and `100%` 64-group planted recovery on a fresh random CV (`planted_64 = 64`; all 20 FIBs are also verified in `r39-transplant-claw`).
  - Trial 1 (`win = 2^19`): verifies exact 4-tuple `_stamp` capped prefix replay (`stamp_ok = 1`, non-vacuous `stamp_claws >= 1`, `C.m <= W` on all 4 counters).
  - Trial 2: live `F8` density check (`256` random `(hi, gi)` draws via entry-weighted `_dfg` across all 20 kept `FIB`s).
  - Trial 3: live distinct-key `equal-G` co-hit check (`512` distinct `a2` keys).
- **`r39-mate-01..14` (14 independent organizer-seeded runs, `NB = 100, LF = 2,048`, `204,800` trials/arm/run = `2,867,200` trials/arm total):** Runs the exact entry-weighted `_run_mate` single-carrier `acc` paired SMC comparison (20-`FIB` + dominant-branch `F9`-biased `W[9]` vs `PUB` on identical particle bank `l2`) under fresh organizer-injected Docker seeds with live mate tracing (`through19`) and cross-claw verification (`xa18/xu18`, `xa20/xu20`).

---

## 8. Attribution and Lineage

Direct derivative of `34f315ca` (`mooselumph/hashsmash-pareto/sha256`, live `hashsmash-gate-tm-v2` frontier `99.072455903389` at `r = 39`, `Tuple 124` `k = 8` transplant, 4-family `k4q`, `S6uv` stamp/gate-full law, and global Hoeffding budget), building on ePrint 2026/1120 Tables 21 & 23 and the accepted `d3a46ae6` / `fa1a027e` / `beadcd27` lineage.

---

## Appendix A: Predeclaration, 0-Op C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 9,200,001..9,200,003` (`3` full `win = 2^25` windows, `check=True` in Python vs `walk_engine_v7.c`).
   - **Selection panel:** `seeds 9,210,001..9,214,096` (`4,096` uncapped `v7` windows, used exclusively to freeze `WMAX_CAP = (235000000, 275000000, 15000000, 4000)`).
   - **Capped held-out panel (Appendix E.1):** `seeds 9,214,097..9,218,192` (`4,096` `v7` windows run directly under frozen `WMAX_CAP`).
   - **Extended `F8` entry/second-moment panel (Appendix E.2):** `seeds 9,220,001..9,222,048` (`2,048` independent windows x `16` evenly spaced claws `[0, 192, 384, ..., 2880]`, verified 100% 6,291,456-claw bit-exact under `walk_engine_v7`).
   - **Single-carrier `acc` tail panel (Appendix E.4):** `28` independent participant runs of shipped entry-weighted `_run_mate` (`sha256("v7-mate-panel:r39-mate-XX:trial:T")`, `XX = 01..28`); the 14 organizer Docker KATs `r39-mate-01..14` execute the identical `_run_mate` routine under independent organizer-injected seeds.
   - **20-`FIB` exact entry-level `equal-G` panel (Appendix E.5):** `20 x 1,024 = 20,480` i.i.d. `w` draws from `splitmix64` seed `0x20261204F9514007`.
2. **Exact 0-op 4-counter C-vs-Python parity (`walk_engine_v7.c` vs shipped `r39joint_k8_f9syn_k4.py`):**

| Seed | Python `(ob, oc, ov, oh)` | C `(ob, oc, ov, oh)` | Delta | `cnt` | Stamps (`3,072 x 4`) | `max_d` (incl. `ws_fin->g8`, `g11->g12`) | `guard_fail` |
|---:|---|---|---|---:|---|---|---:|
| `9200001` | `(211143263, 247677958, 12940741, 40)` | `(211143263, 247677958, 12940741, 40)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2706, 82608, 201, 2)` | `0` |
| `9200002` | `(204538822, 242069277, 12543236, 75)` | `(204538822, 242069277, 12543236, 75)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2704, 82608, 182, 2)` | `0` |
| `9200003` | `(210319960, 247171127, 12918595, 315)` | `(210319960, 247171127, 12918595, 315)` | `(0, 0, 0, 0)` | `3072` | `12,288 / 12,288` exact | `(2712, 82607, 181, 0)` | `0` |

3. **Global guard maxima across all `10,240` full `win = 2^25` `v7` windows (`31,457,280` claws, incl. live `ws_fin -> g8` and `g11 -> g12`):**
   - `sel_4096`: `4,096/4,096` full, `guard_fail = 0`, `max_d = (3,929, 82,608, 401, 2)`.
   - `hold_4096` (capped at `WMAX_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (3,922, 82,608, 447, 2)`.
   - `en_2048` (capped at `WMAX_CAP`): `2,048/2,048` full, `guard_fail = 0`, `max_d = (3,892, 82,608, 405, 2)`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional full `-0.50` bits beyond our conservative `df = 27` Bonferroni-28 LCB `2^-75.381583`, `time_log2` would be `97.24` — still **`-1.83` full bits** below the live frontier `34f315ca` (`99.072456`). Similarly, replacing `EPS_KEY = 2^-7` with `2^-6` shifts `DIV` by `+0.00674` (`+0.010` bits).

---

## Appendix E.1: Held-Out 4,096-Window 4-Counter Records (`9,214,097..9,218,192`, `WMAX_CAP = (235000000, 275000000, 15000000, 4000)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v7.c`):
```python
for sd in range(9214097, 9218193):
    rng = random.Random(sd)
    A = Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), check=False, k4=True, screen=1, wmax=WMAX_CAP, dm=Mach())
    A.run_window()
    # record (A.m.ob, A.m.oc, A.m.ov, A.m.oh) [and ,A.kc if A.kc != 3072]
```
Four held-out windows per line in sequential seed order `9,214,097..9,218,192` (`4,096 / 4,096` saturated `cnt = 3,072`). Block SHA-256: `ec356d42a39b486593721054dff472c12f856f547aa8e008d9cb891e9ff0495b`:

```text holdout-4096-4c
209455975,246398387,12854633,175 208572848,246132050,12842957,71 219318749,254886140,13479636,108 207475897,245069913,12776494,51
214162918,250623547,13186490,73 205374204,242894019,12602776,29 210198781,247308000,12913819,85 214001044,250330817,13152678,9
204743485,242008084,12537321,8 211649863,248456559,13029394,43 207443032,244848953,12707011,319 214624382,251449985,13210295,146
215036602,251486309,13226273,97 207030295,244737980,12752691,149 209814733,246676499,12898195,263 217501281,253659426,13388005,188
217202220,253279854,13340102,8 206867798,244350523,12738756,88 209260547,246373297,12835256,71 227225060,262187581,13991511,4
212530626,249362217,13078845,19 215376944,251924031,13246186,162 212612587,249400884,13069004,106 208066435,245486610,12779147,33
214299697,250582327,13151869,57 211121609,247746065,12967945,82 207525315,244759075,12748123,104 214383732,250607732,13167288,63
209130144,246557989,12856965,62 205333000,243141924,12650869,87 213570704,250057290,13126569,21 213876068,250655825,13166385,18
213944720,250319113,13151115,309 208265091,245271757,12762119,50 208887737,246276968,12837812,86 213031105,249555127,13085750,129
205992105,243506054,12615441,293 212529285,249122806,13052376,13 211162440,247828578,12954921,250 209777875,246737006,12877813,8
213687981,250166380,13134908,5 211044511,248077423,12969758,119 213936996,250245374,13154186,55 215642458,251899112,13289613,79
212945784,249642768,13074563,77 200856625,239092934,12319344,105 215977125,252483907,13314924,135 208701962,246067215,12828955,239
213589415,250148546,13154438,55 210984002,247823600,12922727,229 207130131,244518392,12716750,183 213421267,249775656,13103812,170
203319776,241416339,12482835,35 220738676,256367645,13578563,113 216349485,252297414,13287563,178 208779708,245736062,12806433,237
212446968,249411754,13064872,289 213533821,250131117,13145278,579 207687589,245176901,12756076,71 212532156,248931996,13056337,44
212427562,249396350,13071717,176 212073213,248929315,13048606,149 216256019,252652653,13309599,240 219285707,254907961,13481470,34
216139373,252669568,13285398,270 213162738,249603706,13070918,2 214087253,250440750,13160311,144 212276269,249150712,13084525,45
206922715,244361563,12679627,7 209359159,246590186,12863607,13 209255676,246180385,12841040,5 210926558,247922966,12950674,152
209835395,246954533,12900040,248 212709978,249373075,13093008,103 206954888,244354679,12697465,83 212556789,249266612,13066473,203
209821949,246871942,12904570,63 211760775,249038600,13066779,34 210303181,247379890,12935735,22 209752380,246687113,12887714,18
210916618,247738721,12957883,226 212797163,249382811,13056366,103 210096983,247136332,12923822,117 210523028,247812523,12947417,100
216946364,253191273,13336755,35 208499597,245486461,12787842,67 208430964,245803068,12807625,27 219697238,255105731,13490125,67
210865008,247862089,12966131,142 210440204,247633555,12962098,26 209951902,246910657,12882000,31 205970200,243706911,12668287,809
213462383,249823765,13117044,40 211669196,248489298,13020045,580 209207669,246577164,12863705,56 210617888,247307354,12923278,21
213893527,250679237,13178383,27 209176356,246228685,12861506,122 208911954,246407751,12886995,236 212205258,249204224,13053533,107
210464475,247118716,12897194,57 207978388,245306484,12771393,70 211802784,248920677,13039700,144 209071778,246077584,12823906,4
209390435,246348948,12854829,159 207054230,244635460,12754422,81 203430943,241147272,12464901,140 207294590,244521359,12729295,457
213834098,250368306,13155973,26 215478927,251978281,13289028,629 216256598,252454535,13296209,40 216121956,252297203,13284478,63
211117167,248032503,12982636,149 208716926,245984811,12841600,29 203358317,241350834,12514647,137 211267728,248417586,13024261,37
212971893,249813831,13108843,84 213376351,249891603,13102122,36 217256054,253563475,13369967,180 214943247,251134431,13199026,423
212353453,248902659,13012563,42 205902838,243546622,12670964,210 213832076,250199521,13155616,155 210640275,247831974,12953007,72
218417854,254460482,13426929,173 208288650,245473651,12773679,138 207983253,245252402,12781731,26 211004810,248292267,12999025,21
212143052,248777399,13056452,87 209204414,246112275,12822430,140 211961707,248749350,13002361,18 213308738,249947996,13091884,106
210029705,247258749,12945967,162 220790077,256585390,13628608,275 211701396,248267879,12993448,30 213058417,250079330,13155934,38
218384566,254203318,13405350,17 210767749,247762468,12950391,158 210978177,248151510,13010701,70 211466053,248183059,12986246,220
212233526,249000026,13054536,61 206953509,244685340,12741214,86 216813317,253042831,13360910,27 207845209,244962721,12744009,97
209443905,246321435,12865814,316 214881903,251488423,13232814,351 206660798,244108617,12676817,62 215538414,251888957,13264976,69
206451290,243715868,12661581,23 216032223,252303707,13298099,116 215683431,252418202,13285963,33 214074972,250645925,13171324,45
211067294,248236769,12982104,310 213261741,249887558,13163615,741 213158374,249846220,13085315,252 209177254,246149092,12830912,146
208552494,245777133,12815339,60 209322704,246495405,12837116,112 209182873,246638788,12876395,528 209364458,246598749,12874921,17
211070390,247972749,12932057,22 214384365,251044962,13241884,260 210045816,247210498,12918603,442 206232336,243655594,12655766,23
214208572,250857384,13197069,64 202621390,240997287,12455500,101 204686654,242408939,12577592,93 215181868,251535718,13244165,67
206334080,243428604,12663284,104 212784829,248919927,13063698,53 213251777,249468405,13080058,266 205416865,242627282,12594996,32
212649478,249353286,13084122,35 207459035,245039620,12775367,11 211159991,248229088,13005487,189 205788130,243332431,12677981,33
209179963,246138209,12839761,13 204400459,242220496,12540013,9 213117932,249964737,13123028,17 207961147,245461476,12812288,28
216631985,252572580,13315469,140 205189740,242680006,12627952,304 209548112,246532480,12857291,156 212096727,249338042,13058135,137
216833801,252985787,13335592,105 208709678,246007428,12818236,138 212661951,249864023,13098289,70 205642900,243529241,12641975,3
214264863,250789975,13176973,147 200778292,238675361,12318126,33 211683305,248441715,13002023,53 210151595,246384037,12845818,273
213889366,250160851,13106267,198 219135119,254657247,13466966,6 206604734,243698527,12663153,94 210665770,247489646,12948119,106
212180313,248880023,13018857,69 210000690,246645298,12853033,174 208040256,245098524,12782500,11 207555647,244856928,12755250,8
207014471,244662546,12726948,123 211856152,248771142,13015494,16 213291961,249867487,13112787,732 215939068,252146352,13244234,45
213093650,249697283,13098359,189 209668784,246577139,12872043,76 210536462,247391235,12905154,1 209147651,245853533,12828042,123
206281334,244007782,12672619,17 209522484,246657838,12884981,124 215869045,252085613,13273035,398 212818623,249578627,13078301,477
217184772,253354977,13377311,9 206593972,243762951,12669080,30 217195979,253029220,13333011,75 219558495,254605438,13439524,33
209436493,246386632,12872389,228 210174877,247540131,12932203,485 215290720,251547081,13232147,55 209942229,247213881,12895229,58
211701521,247808155,12967261,84 205586603,243680646,12672873,267 209058094,246008761,12825015,175 208704177,245940987,12820210,318
218595927,254143389,13433061,36 214089467,250242476,13161863,173 205963365,243526596,12645633,23 213138307,249673647,13105818,120
211645206,248304396,13003236,211 211876000,248650063,12997844,80 207674260,245276952,12796994,233 210962228,248130578,12963720,116
213409328,249615693,13107108,183 209375848,246519160,12871093,48 209329327,246275124,12853064,28 214768884,251518591,13210935,152
212022467,248618437,13031717,8 209804111,246758885,12903695,136 214917144,251174107,13181664,168 218914867,254702106,13453945,11
206359167,243901156,12681416,47 212559880,248691061,13004473,176 216973172,252306734,13300954,105 214624214,251123624,13218410,169
211947116,248829743,13032028,38 213826458,250506360,13135749,5 206544428,244187332,12699728,29 211435896,248382985,12988912,161
214035212,250708981,13164693,50 208855719,246004531,12850833,13 206843153,244560916,12731050,222 210818437,247383710,12913704,15
209668900,246917652,12900002,3 212751037,249379749,13071800,262 210735810,247920554,13000598,8 213407040,249757600,13098063,238
214497593,250848953,13158159,203 209714064,246641769,12887623,254 206308417,243625259,12656253,187 213518169,250285236,13119862,333
210940962,248049684,13007940,39 211850899,248633772,13015713,9 208764873,246302881,12838304,34 211341116,248324092,13018174,311
213764270,250402564,13150243,10 215752411,252315875,13289750,122 211271650,248072193,12974459,18 205942755,243194547,12630986,34
211277631,248030310,13002092,66 208801402,245867501,12804557,325 208077447,245201523,12781734,11 219560734,255369789,13497935,161
210752613,247583263,12946523,137 210753085,247918148,12968711,19 207667511,245197197,12767624,57 217522878,253500797,13380699,9
213254635,249759304,13088256,52 214633129,250925683,13174485,20 212560199,248946079,13057517,43 211346630,248127096,13004227,53
214648236,250533111,13156696,22 210408431,247464761,12972354,26 208120574,245745360,12805199,12 209883513,246927110,12893116,16
211265870,248471060,12995196,112 210966985,247967377,12976553,179 207038364,244391177,12701861,106 208951229,245945194,12819754,36
209486605,246410651,12848790,118 209282974,246118682,12834640,34 214461351,251100000,13195678,238 205681815,243822709,12648184,170
212661927,249023746,13032834,120 206598594,243979395,12668219,79 213496476,249841759,13119985,52 207663733,245061385,12761062,280
210074529,247106337,12929208,80 208299963,245893223,12791793,491 210161012,247188931,12914405,7 207710882,244950861,12743823,23
213140254,249375449,13078766,79 209831993,246581414,12861271,14 209139451,246284648,12848757,113 214186424,250531959,13175814,90
211645929,248577244,13022647,143 206324150,243627035,12659519,343 209204456,246311860,12843383,100 205110308,242632457,12584938,310
201692347,240047873,12406818,36 209301503,246225465,12827462,314 208771388,245854078,12803865,45 211772668,248853690,13041346,72
210264062,247233666,12902903,114 214431803,250736897,13177494,65 208833826,245979550,12834934,253 202478519,240452825,12440510,493
209124198,246286106,12845112,19 207634894,244848282,12757856,83 211711503,248864232,13035008,127 202047252,240336170,12392009,53
209828717,246628016,12866637,307 207167541,244628770,12743712,312 212192206,248922610,13062691,100 213397222,249599543,13113580,40
213411530,250022816,13105254,239 213437682,249680233,13083784,155 206388183,243975611,12679279,43 208125097,245428118,12801797,202
205923254,243194732,12626024,555 203929719,241707884,12525605,87 216149857,252557499,13316480,56 212319686,248979376,13044958,21
215553147,251721883,13274769,302 214459708,250840819,13175474,18 207753034,244861114,12769139,156 210459884,247334993,12920551,100
210439465,247379213,12957697,31 209005343,246326032,12847778,32 209402326,246602439,12876997,28 213616552,249915486,13109100,10
211253452,247808616,12960583,14 213826039,250249931,13147127,474 205835770,243118943,12620221,83 204576064,242600919,12576516,353
209742994,246608581,12861324,148 210962964,247608905,12967654,426 212376012,249312951,13058957,12 209872489,246749072,12881884,221
206044825,243627209,12670678,328 214463270,250723583,13190601,68 205974074,243775175,12672014,40 210981499,247587881,12930369,35
217164729,253397619,13373873,380 212240206,249389027,13070909,103 210876882,248069739,12968299,89 216205192,252446233,13301766,145
220381456,255809475,13543975,16 210699173,247659041,12979334,302 213836882,250460270,13154565,282 217482683,253551308,13354296,184
205015670,242643171,12595625,33 213616007,250115645,13128990,103 213955692,250707213,13159013,38 209993666,246834153,12884863,119
212430449,248860613,13023630,73 212827153,249433486,13094100,175 210012903,246950284,12907850,17 211435478,248646911,13038899,141
213557082,249904007,13098185,95 206049620,243505296,12685241,7 214266024,250519538,13150060,240 210932295,247462771,12934857,228
209742965,246137610,12862862,105 211388763,247961095,12989896,45 211107513,248330561,12989539,139 207192665,244951390,12751950,359
206952342,244112053,12695589,211 207398059,245097549,12778945,45 204059949,242007124,12526516,113 206865315,244217294,12719285,325
214819539,250737831,13153106,58 211544804,248132207,12976653,146 215716472,252174836,13268439,33 211990774,248807994,13034103,46
205307394,243304423,12628177,95 211654438,248907879,13029305,548 207346772,244953180,12719046,33 210494720,247643413,12952979,32
206674399,243953372,12685112,47 209615089,246790364,12858192,8 209861624,246609837,12878889,11 212404348,249241042,13065315,93
218957770,254694545,13468600,63 210815273,247512499,12950436,61 213904005,250487279,13177391,31 209905145,247208188,12924882,84
207579544,244899872,12748040,64 212615850,249340418,13067641,358 211862196,248323234,13011715,59 212437769,248782568,13026010,118
215448725,252233955,13309761,258 220643569,256471919,13598370,6 211573589,248295072,12986465,252 208639665,245678958,12818353,305
211754677,248412781,12999386,149 212073565,249079575,13072904,162 200460630,239089412,12333983,12 214026144,250584024,13162861,93
209710562,247305274,12926362,71 208376801,245400863,12757059,112 214012486,250554316,13154960,217 206810217,244543876,12733571,76
212522341,248782279,13040169,104 213723727,250603518,13176667,292 208237007,245795846,12820699,65 218044652,253686025,13408363,94
212861578,249408006,13057404,121 212480086,249388872,13095767,338 209731592,246849795,12928627,14 201510722,240135823,12389284,557
208855983,246069963,12819800,50 210892235,247492401,12960326,6 213479244,250064343,13120384,117 207291076,244587808,12704183,104
208414349,245624731,12807987,56 215907502,252606807,13295239,33 206993859,244601363,12736046,201 215456741,251540988,13220352,114
210378219,247515702,12915605,27 213218301,249384231,13040791,27 211700372,248370263,12993759,76 208008572,245427772,12784777,50
211101306,247409656,12921873,17 206112538,243457496,12636277,99 209059093,245692868,12816427,430 202140107,239958074,12390272,18
208330385,245650419,12781626,15 213593278,249983468,13081693,59 212724629,249341425,13070778,56 218404257,254625356,13468462,11
210367380,247191997,12928355,201 207609607,245024446,12757290,105 210418525,247655960,12917116,9 222051771,257435855,13641338,86
214316781,250625842,13172747,25 208186514,245160454,12782564,88 208771850,245588891,12797207,5 209840257,246672423,12884028,431
210776523,248153957,12981487,22 215059355,251694623,13216098,23 206408736,243562275,12615865,110 214483241,250440000,13164623,151
211684710,248629933,13026540,42 215422379,251734551,13223750,37 221036057,256490075,13580233,96 204986919,243196652,12625103,75
205565231,243073651,12627663,226 211467691,248590664,13041313,181 211788942,248049705,12969823,10 210418542,247319407,12922370,65
217839185,253353948,13349114,196 212544579,249477596,13082562,488 214291831,250636368,13136635,58 211940820,248379987,13008907,16
214681178,251126874,13200660,73 212037552,249128340,13079325,684 205113319,242572139,12565271,267 205608234,243360202,12641558,98
213512301,250118115,13103242,78 214248020,250622902,13168763,291 212992909,249379019,13092209,46 213942105,250875218,13179516,59
218641964,254491738,13478326,87 214120844,250407202,13134482,5 207508269,244789529,12724145,162 215131711,251531788,13237677,276
211434000,248325994,12987101,209 212615983,249514971,13080709,16 212564230,249429088,13079427,162 218695466,254794992,13484044,23
211369757,248308680,12993262,80 208407593,245253365,12741576,10 211684903,248485514,13005989,262 212069133,249029324,13040394,131
209774088,246663524,12864265,40 206787896,244011324,12686429,36 212123997,248680065,13003849,315 208800298,245598146,12817670,86
211516946,247991617,12971155,182 210474283,247416320,12937852,59 206632651,244136451,12658075,3 209098545,246004419,12843113,133
213216633,250105670,13146826,68 218314649,254090665,13422555,155 209447868,246740010,12901557,168 212733885,249623034,13120141,29
209264011,246621753,12879450,87 210422280,247389851,12946163,31 204961119,242364435,12567384,139 205763015,243245456,12599753,120
217748503,253905459,13387415,134 220945043,256672516,13611514,304 212648178,248762517,13018746,33 205101392,242620684,12585466,46
209687220,246941584,12924867,88 213063902,249606180,13108464,196 207859237,245126183,12774415,72 213068712,250098336,13144265,57
213921776,250532527,13161080,147 204732559,242163950,12545218,125 208500853,245470062,12802626,98 211906992,248535412,13011683,61
213000059,249480446,13093209,371 215492972,251542537,13219975,90 208402173,245456111,12787095,29 210065943,246883106,12888025,39
201383726,239508828,12378810,390 211567658,248828331,13044424,50 206783733,244032376,12678321,525 210696527,247764261,12963666,15
207661178,244553872,12734486,121 205321265,243572482,12678995,38 203037487,241470730,12490483,50 209302504,246540672,12859200,117
210200664,247353390,12943310,10 212836672,249475493,13086667,89 204227434,242561306,12553275,302 212952981,249732193,13113201,219
210893423,247904530,12971471,577 209541619,246808365,12907547,27 215842820,251959979,13288947,110 212578393,249459976,13072442,214
210465331,247187157,12893540,250 210652050,247339317,12908184,16 204689946,242386108,12593730,191 212810436,249359527,13042640,52
206019090,244001007,12650506,38 211325856,247863642,12968205,193 212665725,249534651,13082306,439 214050504,250460777,13149701,68
211599874,248259964,12995018,152 204086757,241599100,12527067,170 213196955,249794411,13120624,91 211809141,248721231,13046451,66
212299801,249609457,13095280,481 208144466,245289010,12787745,29 211442784,248186632,13004211,115 205308327,243002545,12617608,65
213563661,250289888,13141076,247 210716804,247770384,12974774,93 205163931,242917803,12584670,88 210152122,246964317,12908141,226
210721638,247587021,12956615,156 210276282,246911220,12878738,228 202830320,241078384,12480780,32 211603433,248147940,13002120,111
209041145,245945446,12842523,268 212062267,248579503,12992537,126 214363248,250762120,13155496,55 209649969,246295147,12875048,98
210347592,247533353,12935356,75 215465125,251596601,13201638,61 213582927,249807431,13122540,10 209815882,246713045,12877275,274
209104490,246422426,12885437,228 219197522,254668801,13431072,19 205683744,243474722,12654705,191 211773825,248474278,12998150,3
213132002,249488920,13115223,227 213049121,249583994,13112334,170 212957260,249759603,13065955,156 212555948,249624001,13098327,491
213413715,250104900,13137874,25 209440329,246502525,12864199,29 214741375,251536986,13214181,111 209817100,246994622,12911271,71
215721760,251954438,13276157,374 216649300,252635579,13315120,48 201922010,240084389,12407479,7 212586238,249342154,13076648,23
214083780,250632901,13146248,163 208293287,245644027,12800076,54 210670772,247433406,12952138,80 211536212,248636287,13018902,131
210218178,247244015,12902848,151 206921499,244134551,12697353,89 213061530,249628633,13082210,59 208317496,245519185,12790463,137
215753628,252134716,13261939,98 218515045,254428640,13460288,56 204751739,242547131,12553954,134 209306239,246122202,12822031,154
212383861,248836464,13008099,102 210265426,246876079,12875372,79 208998692,245842884,12834255,138 216543809,252147970,13277354,185
207716836,245389723,12757647,158 217373390,253514607,13381517,106 214480077,250802963,13191277,123 213176221,249827911,13073846,161
209296943,246654123,12871478,17 210294155,246995671,12920416,30 202954485,240810206,12467284,308 208595995,245881169,12837787,2
204600804,242346101,12587870,169 213723542,250429450,13143423,33 204804027,242713744,12596029,64 211450327,248019055,12971301,8
217402967,253114126,13358755,152 207779556,245523213,12793627,35 209858603,246891802,12887422,247 217418172,253225402,13367456,120
210378820,248183535,12999281,388 206617755,244255040,12709961,35 207227576,244009957,12655246,45 211170744,248111757,12977795,54
213404454,249928766,13091739,103 207702244,244859673,12762842,188 212682265,249265228,13084774,192 216239878,252505727,13343575,137
215390882,251289304,13221603,98 216265037,252265923,13287112,157 213435295,250133466,13131472,240 205229371,242944002,12597334,193
210049274,247540844,12948405,50 212623666,249729660,13069884,60 212761678,249920235,13102067,79 207916682,245194009,12774045,50
208846057,245789492,12807788,120 216769787,252566850,13286992,105 210552973,247545360,12945725,30 205130212,242584881,12567534,90
211258626,248000855,13009849,149 206814715,244655308,12760473,94 212171005,248584557,13023176,148 208324259,245491042,12771502,132
215160498,251473255,13268548,46 211386255,248395468,12979545,283 211017150,247923805,12945182,13 207671037,245049263,12755016,13
209464488,246284535,12866042,85 219161746,254550501,13436559,210 210200091,247296789,12933127,73 211516090,248443922,12992101,167
205417712,243090089,12646689,18 207927742,245496577,12775722,30 206120211,243419257,12635526,118 209462994,246637228,12870723,51
212806382,249696630,13105690,168 209279846,245961555,12796364,283 213570624,249941278,13126711,70 211937918,248626380,13020253,283
204424795,242289481,12575643,133 216588356,252386722,13271112,31 212488882,249226726,13048618,194 210173420,247277380,12925109,35
215240397,251733102,13264023,71 210233012,247468480,12933587,97 211645105,248502386,12985450,142 206766313,244255841,12696338,323
210325238,247192669,12908737,19 216510625,252428705,13328244,8 215973454,252258653,13260580,166 207810937,245218780,12777852,8
208773432,245888331,12814281,68 215737853,251704114,13219301,9 215663632,252174181,13293864,97 213246769,249726260,13079661,123
220377147,255789671,13532946,282 214934066,251615024,13257416,385 207017992,244637993,12754241,328 207672535,245008211,12778999,151
215774435,252297869,13282292,329 208568225,246062253,12819629,45 212526839,249052838,13039689,26 210479697,247388623,12918476,319
208258054,245666100,12826981,235 209589954,246881272,12898321,115 209294878,246676817,12883342,439 205575989,243671573,12660867,33
212200357,248682320,13028225,67 212876201,249313233,13097511,11 216840257,253418684,13377831,271 210282211,247152267,12921569,88
206593341,243958791,12674258,11 215845362,251803819,13257427,230 210015172,247155669,12920012,237 207257602,244777532,12722851,45
212595941,248857558,13053788,88 208857624,245934674,12829453,8 215957205,252131093,13269167,140 214685216,251245849,13193942,121
214477453,250588759,13154883,19 201212966,239505866,12333720,11 206856214,244305364,12708848,172 214338870,250844426,13186328,384
211849248,248292759,13000646,31 209428465,246739600,12881766,184 216229863,252615431,13306683,223 206899540,244019246,12679828,244
219687388,255378791,13525496,156 214233060,250940859,13193748,101 213390163,249640231,13114871,151 209517178,246306770,12830412,118
214160910,250635824,13160588,312 210187965,247021757,12898404,195 212292975,248511885,12992805,224 211269468,247692039,12943248,310
211663716,248409937,12964996,161 207933129,245210465,12785066,46 212675825,249325017,13079240,115 210288357,247355682,12910703,101
212687205,249179273,13064710,114 213879658,250191422,13148208,162 209269444,245855815,12802314,39 211174524,248177163,12967746,55
209162446,246580547,12845971,145 213673543,250449914,13152228,65 212043380,248202958,12963643,143 205807982,243228225,12629208,18
210225480,247196762,12906806,190 209016570,246379381,12844423,39 211525749,248446794,13025555,121 210286683,247389242,12934267,54
208042213,245296337,12764039,154 211122261,247685373,12933538,409 207673151,245040015,12778770,27 216106311,252066740,13275181,85
217098940,253486579,13377355,161 217071184,252911059,13314656,97 208093051,245194231,12775725,9 204999970,242516745,12556119,46
209363011,246391177,12839431,241 213958430,250524414,13160932,214 209382116,246728058,12861916,168 214418791,250874990,13182040,211
211532950,248382165,13028922,371 214074560,250382845,13173182,6 213786196,250538958,13172993,15 214485051,250494356,13174355,31
210617017,247602558,12974893,14 215344556,251477730,13243073,476 207751846,244788987,12775764,12 217701645,253829389,13390448,81
205932314,243102664,12602047,8 215226918,251962824,13282308,61 214901742,251085800,13216083,41 215168338,251565794,13238748,87
208793286,245572553,12789374,198 207148862,244210829,12698650,81 207973908,245534488,12788450,356 219106765,254671541,13456595,81
216353152,252884027,13314538,190 212834173,249537277,13066380,659 211741486,248046148,12999777,165 205587742,243354150,12604348,105
203479553,241218267,12487908,65 207315317,244686128,12738869,323 215191594,251484645,13236911,62 215037905,251355950,13219669,34
213909684,251265581,13221300,214 206989921,244795567,12761513,39 213526714,250175535,13156416,88 208519055,245980266,12834792,87
211917213,248394085,12996072,12 207260470,244524314,12723441,42 210584129,247415853,12951129,191 210240406,247250904,12911383,92
211174831,247986299,12977912,18 205722501,243698447,12629967,12 210653293,247415330,12937899,125 208686334,245563625,12781274,102
209948296,247429474,12947016,171 215850097,251901548,13261985,19 215457449,251424209,13192554,196 207749951,244779655,12719114,200
210743141,247521561,12954822,284 211718806,248887957,13045264,105 211852831,248842692,13039399,132 210378125,247147667,12920098,397
212909405,249432761,13083410,398 208354167,245145611,12759335,47 211589945,248764222,13028776,105 217608426,253833790,13346256,34
220291286,255868436,13550210,64 212985450,249746321,13106825,64 216643045,252862443,13283939,103 202935091,241204308,12508317,55
224997040,259506768,13801315,226 209500298,246683637,12862084,39 208030340,245372080,12803416,14 213831037,250398230,13173741,114
211546087,248592854,13007133,26 209703358,246687990,12875022,56 216989511,253367974,13326273,69 212651261,249417351,13067777,102
212409523,249061004,13016742,102 218918074,254910500,13485067,93 211221128,248528946,13020668,145 210331580,247562100,12929072,8
209370073,246009811,12788784,19 215563634,251192268,13205170,170 207728968,245207104,12767781,84 211566616,247588834,12967019,265
207945324,244896536,12755798,135 206294812,243785322,12679475,12 207669866,245253592,12782819,122 215242566,250879659,13168459,212
207765941,244948676,12764244,553 205077904,242576409,12561381,55 210224434,247386137,12934240,58 213650223,249879922,13117534,5
209122748,245942315,12827027,113 205142033,242745263,12608850,77 209266500,246519880,12880157,69 215386303,252096073,13285811,330
208721984,245440977,12784898,31 218561075,254656581,13439972,213 210221451,246960028,12897912,418 200356772,238949100,12353040,291
210810671,247681670,12969315,74 209345855,245984435,12827900,117 216504017,252864905,13316677,410 204356445,241955757,12543018,56
210762086,247562788,12957113,212 213431406,250157031,13113732,101 212392689,249267506,13069661,111 215153803,251567706,13226136,24
216060907,252304169,13299966,186 205770118,243435241,12631382,115 207302717,244449048,12732404,55 215605398,251802512,13252741,43
211024042,248012550,12973304,50 213993709,250525801,13153086,350 212789017,249349026,13064860,107 210819655,247636884,12935322,39
204536473,242860317,12593098,282 207161477,244869555,12737893,59 206144737,243837604,12646278,203 207575342,244916947,12734485,176
210960125,247489488,12957323,41 212853180,249240564,13093240,107 213762491,249984137,13124121,60 214177550,250875744,13169593,117
211300357,248147211,12994269,76 210617073,247286868,12921137,41 208873827,245976123,12819157,8 214563840,250709392,13178034,44
211697737,248623774,13000887,94 206928530,244397070,12733732,38 212933788,249286034,13057300,3 209107332,246039152,12851234,131
210834590,247518817,12956788,11 215007288,251473537,13244456,144 208627284,245593841,12779926,122 207353801,244651311,12732770,132
210545820,247700144,12965321,15 209162377,246063001,12883557,83 208699927,245653457,12796628,172 216897505,253054672,13374926,44
210518141,247241737,12909324,132 219420814,254854914,13465745,41 216124113,252542692,13332761,55 213983454,250693327,13175986,24
212664530,249237465,13080212,98 213275013,250575043,13147124,299 203907666,242013841,12543255,153 212132439,249147249,13024434,34
214483477,250491130,13172999,66 214665666,250987909,13203471,21 213557960,250424491,13124351,158 213402944,249887449,13107225,398
208545103,245653746,12795283,197 204394856,242088497,12561558,27 215129071,251288726,13219788,14 208876034,245921109,12812501,82
209509308,246865898,12872905,135 210781459,247584279,12940542,115 209911879,247189812,12902689,200 204036025,241640959,12540877,29
207537716,244958124,12755036,27 212887531,249230729,13059636,54 214632996,251399266,13218529,43 210555197,247086159,12910497,6
212361897,249608768,13092707,279 208281801,245614589,12801700,383 215569962,251507222,13210378,24 210664200,247614937,12954781,252
207405141,244476119,12719853,179 212803283,249817073,13129637,273 213974429,250777176,13164934,31 210531161,247560848,12926323,176
206765578,244178029,12693920,46 211757013,249210903,13084548,587 203146930,241335439,12490402,88 215716192,251544545,13246725,250
209716266,246777891,12880322,91 206855926,244444847,12705399,19 211360707,248350759,13020129,44 214456400,250689001,13160357,18
210433986,247655472,12941296,103 214896807,251331501,13225466,171 203974730,242118639,12538890,229 212334872,249244419,13052993,75
204649311,242279927,12551875,15 211017005,248184369,12985546,67 207550947,245139542,12761955,6 212857993,249929711,13102711,39
206680929,244379238,12744187,214 206313028,244007949,12668426,99 205725694,243706892,12645809,64 209563483,246415047,12862278,7
204656700,242661185,12556047,75 205363734,242947840,12615937,61 209905272,246822887,12906989,130 207912253,245060530,12741411,50
210769551,247811381,12938855,33 213280420,249881663,13109965,18 215751240,251534815,13222570,23 213369262,249615890,13076040,27
217536135,253892213,13355501,19 205600321,243087195,12604835,108 206605257,243999639,12718167,3 209754023,246815659,12893531,31
213165398,249930027,13103544,287 211525318,248108608,12986694,68 211209641,248415875,13001170,173 212093256,248965396,13024544,317
212082137,248908184,13050084,11 213081032,249654936,13074715,41 206610958,244337941,12702700,18 218126561,254031860,13387050,21
211943245,248842899,13052941,82 210088433,247175064,12907408,233 211757422,248544740,13038448,160 210718119,247915698,12988343,131
208107197,245182703,12744641,16 207274498,244980873,12771843,98 208334171,246099752,12843466,71 206643984,244231825,12720889,177
206540862,244122703,12695695,131 207749627,244536721,12700848,74 213900953,250317010,13118577,51 205743821,243564374,12645882,137
203880584,242182560,12533543,19 212700269,249370425,13044318,139 212245571,249264769,13065056,84 215202991,251315643,13212370,33
202059622,239928746,12370481,153 205759083,243337483,12629650,73 211686469,248546255,12994212,240 210473421,247416387,12956671,64
213243779,249369880,13069995,82 208637963,245437046,12820953,369 206853365,243817133,12676472,102 211240707,248357537,13007291,217
208896795,246016242,12827047,49 213797483,250257311,13160902,149 211402717,248090165,12981596,141 211491996,248408549,13007348,151
210139505,247280618,12934654,297 208826325,246439707,12879351,76 218256988,254154504,13425298,497 214241829,250328588,13137791,61
216843321,252843139,13311898,77 205929182,243627722,12679570,328 214174234,250926264,13182996,102 215541236,251886917,13278990,43
206446209,244273017,12691308,88 215791583,251979599,13281780,311 213832230,250132080,13144742,229 211938885,248704683,13031340,369
211376637,248052351,12963334,703 218117500,254003086,13435083,123 217687371,253561822,13368329,83 211622934,248138481,12976141,58
209556887,247112736,12888364,223 207462333,244892911,12724268,175 209626809,246483789,12862011,14 214490226,251138153,13216656,108
214477904,250802148,13167074,33 212932638,249811531,13086416,101 209966971,246630891,12884576,142 216863410,252922779,13336450,71
217582193,253279342,13345909,17 210451915,247666289,12948235,236 208988553,246373955,12878869,19 218961890,254622214,13435589,128
206229942,244013558,12690146,39 211644741,248874800,13039493,61 212492696,249141346,13036418,85 212844522,249322563,13074053,249
210633370,247259079,12924000,387 214223661,250882684,13180390,164 206246170,243811167,12675964,59 207504939,244965961,12746375,350
221337477,256793411,13608286,20 211666279,248286954,12998575,160 214441571,250820027,13186517,58 207724463,245039433,12753210,81
207970961,245121168,12742588,57 211510314,248772362,13011736,171 211102875,248266974,12985605,125 210698776,247283163,12932360,183
215358792,251037912,13156054,21 210822267,247961059,12994501,103 213694194,250223869,13133995,3 215425337,252050210,13272892,95
211075318,247642448,12947392,237 210378452,247427460,12927470,185 210063406,246927807,12893545,227 209490589,247153117,12906747,89
207268437,244174077,12697798,12 209541352,246748621,12882796,51 212251111,249032457,13031273,636 211530834,248349989,12969191,65
220936593,256457998,13579652,153 210407888,247123778,12889918,21 212810369,249354450,13081737,33 212279430,248944913,13067584,20
211481310,248335189,12984619,137 218180827,253790605,13395205,29 206064934,244034284,12683917,114 209993891,246992047,12898965,24
215088236,251648769,13248724,69 206053792,243331403,12645885,164 219661400,255580257,13521436,256 209037804,246577212,12863972,33
210273402,247264368,12934481,90 210398747,247271572,12888186,8 211068465,248131538,12967901,15 211398449,248356183,12995459,160
212341766,248715545,13018487,98 203580258,241171427,12489188,395 209119305,246507959,12881923,48 209543600,246599696,12881854,9
214861746,251588354,13234691,4 203351240,241066591,12507255,32 211471173,248334725,12976769,158 215418821,251841857,13262090,138
210624610,247229421,12923144,54 214489145,250856217,13145409,68 209063017,246218247,12828325,189 209738208,247129560,12912350,39
211438442,248351930,12964601,66 211565640,248365876,13002779,464 217454311,253130284,13357016,9 209222520,246290119,12835753,86
207587682,244988690,12764682,242 215887803,252657629,13313667,86 219869083,255643257,13542709,25 217261946,253704447,13364686,179
205980042,243599549,12667343,169 207120732,244623157,12707109,137 205230351,242817250,12611311,193 215978167,251836602,13239811,127
206475746,243588528,12636553,198 220777795,256459859,13583601,104 202960728,241296823,12492983,264 214673936,251120214,13193380,23
211819561,248659994,13041342,737 213471732,249796399,13082396,42 209530180,246407232,12882110,60 209715545,246771263,12865840,5
210408443,246862905,12869513,117 208929887,245872060,12810119,11 217944604,254160518,13414757,79 213016868,249804130,13126437,252
210726401,247615830,12944909,57 205528066,242896090,12579417,311 217228126,253352194,13363873,212 205310515,242970068,12614090,120
210553436,247676660,12939465,36 210066328,247319842,12956566,23 216438949,252137032,13277130,11 213234218,249915376,13117418,67
208452888,245861110,12819947,40 208950299,245959146,12817965,83 215604444,251782302,13243341,138 216064876,252396075,13291022,12
212364777,248654423,13039721,356 213913405,250056596,13110997,195 210500994,247909110,12985407,131 211673273,249094967,13038254,511
205951716,243725235,12646585,99 211864293,248743357,13037112,100 214690205,250505743,13130000,83 216598568,252655604,13296231,27
208962634,246002332,12854593,62 210799460,247243147,12892433,68 210381746,247250213,12927702,314 215545805,252101230,13298079,101
211373408,248213658,12998211,16 215191295,251580420,13231932,94 207243234,244594706,12719458,251 213274751,249980229,13109939,55
213500589,249758739,13122334,57 215524246,252502486,13296182,163 208656816,245493407,12806414,73 207554617,244887718,12753712,268
209055268,246386099,12861585,23 208351613,245442408,12781223,8 210188169,247227690,12913704,46 210498621,247400275,12908870,12
208391713,245599634,12805491,266 209223960,246650416,12900788,72 213511901,249749014,13133824,24 210131430,246817847,12899011,28
208389077,245656521,12834719,15 214028617,250235574,13165060,402 209218719,246489668,12878371,92 216683375,253295048,13389667,155
209823146,247098570,12901005,108 213630671,249956292,13102822,47 219393349,255014723,13481194,213 217039369,252977721,13330290,200
208458583,245857256,12804621,413 205704051,243192436,12628506,112 208098535,244871130,12729066,27 206917289,244715839,12729971,30
210965550,247572856,12929848,12 209207373,246319253,12836518,199 204915702,242465696,12568309,226 214075246,250443627,13141616,128
212720330,249557994,13090646,438 214539704,251035760,13183966,260 211759863,248624158,13005629,5 207293350,244546625,12740224,235
213380309,249931355,13142343,181 208805637,246115605,12839411,10 209363553,246596086,12855179,262 217155226,253144381,13357811,347
211444761,248318025,13009254,34 213993505,250452987,13155359,68 209017561,246041221,12857462,28 210293176,247273914,12915110,287
211170088,248117456,12983499,4 213514263,250342465,13154077,257 210938380,247621430,12967837,31 212184513,249424137,13029302,24
214790044,250788122,13182945,5 219696630,255281197,13488910,156 215137911,251509359,13244301,43 216389880,252567570,13312640,16
210234861,247304354,12947150,3 211003944,247733267,12943784,110 208112421,245038207,12779210,303 210220223,247366618,12935955,107
207493361,244912769,12757601,6 205768293,242690671,12576923,102 212793808,249036146,13046154,27 211348195,248117594,12985797,92
210559466,247610235,12982896,5 214355932,251164318,13208143,70 217661455,253858538,13392597,60 213292221,249938034,13123581,122
210817159,248054500,12962790,53 214151991,250326548,13163463,377 204342725,242413673,12564786,94 209407729,246414064,12877255,345
212021873,248727733,13009898,3 211159958,247952535,12966815,86 210074973,247261569,12928916,86 213121730,249935103,13127359,510
213439837,249961275,13108378,41 211335002,248213265,13005797,53 206344400,243855929,12676728,99 206272809,243628511,12699057,121
216013090,252473998,13305230,109 206937159,244499316,12729132,431 211771007,248495082,13034434,24 213158796,249789259,13115381,120
207722450,245297076,12772590,49 209862219,246938302,12915440,91 218312091,253980541,13440281,107 215039473,251162999,13213674,222
201189330,239202654,12347134,118 211494907,248322742,13001124,479 211334389,248176520,13012601,92 202370703,240532489,12453186,133
213885292,250014972,13110454,53 207907027,244910408,12732195,44 210747662,247788070,12991902,101 209061349,246679620,12853143,51
210372408,247351399,12926388,297 217045806,253014130,13319296,157 208025463,245017072,12746478,240 209649788,246868678,12876215,271
208192328,245676002,12777647,62 219040755,254814731,13470902,66 210035062,247183825,12917174,64 212578269,248981799,13050672,38
215220195,251785855,13245932,77 214089251,250738519,13179687,151 211916332,249229625,13069350,30 218036666,254109218,13398832,218
210286615,247445455,12940929,182 212341491,249133980,13063896,99 215797337,251817441,13236080,82 210954869,247798988,12971154,482
218204976,253899901,13425659,92 216941175,252765082,13318754,69 217715510,253780601,13401528,176 213164649,249792378,13092444,75
208882040,246220109,12850860,170 207841575,245339085,12797727,182 211422461,248126373,12996846,15 208849240,246031977,12818999,178
209818533,247103728,12913686,102 201248267,239801868,12382193,39 210123833,247443112,12952456,430 208243843,245365230,12796237,130
215749004,251912540,13243390,78 205659996,243051376,12587984,11 215634690,252023750,13287995,183 206571100,244524490,12738820,125
205406401,243250765,12638474,179 213530782,249691951,13096460,70 212726233,249265435,13052709,11 211275762,248124347,12986206,307
214910437,251571924,13223454,75 211288103,247997512,12968952,51 206511847,243549620,12635817,219 210828846,247410656,12932537,120
215001731,251735981,13268698,689 211646593,248371767,12998693,92 211685258,248531690,13014744,31 208410982,245567895,12803560,101
214449345,251257940,13209323,244 214882276,251291515,13226292,138 211553919,248608639,13015533,509 210136556,247777127,12968542,661
208590780,245709653,12796839,134 206921104,244774712,12735102,12 211630433,248838330,13063049,26 210893398,248017163,12934018,70
212505900,249158386,13075001,527 213944393,250380665,13136050,8 213747794,250186508,13102559,188 213704022,250375428,13133690,40
207515852,245011404,12749534,34 205072408,243115102,12624175,176 215760615,251530266,13226327,5 207244766,244509505,12765631,52
208288336,245162906,12768754,88 210506164,247370714,12925997,44 217993335,254219636,13442118,50 206576052,244185979,12692814,87
219592372,255286457,13493592,41 217437380,253886040,13429977,208 214731376,250842462,13188182,59 208872636,246059766,12828478,181
214000617,250931034,13171760,86 206441001,243769520,12657091,13 209619049,246849905,12867493,34 204565293,242072141,12543471,632
211028320,247923486,12977622,36 218861707,254896186,13477779,148 212996938,249582232,13076269,33 212575841,249470304,13087212,309
216109043,252304716,13279199,54 214237328,250378411,13160202,9 207232017,244471828,12730954,67 206678539,244127282,12711025,385
207228489,244852724,12755244,12 206264297,244102192,12699763,151 215949269,252322567,13267587,52 206921503,244515471,12739009,27
206686313,243880971,12678820,67 216241909,252170200,13277426,186 209146797,246402281,12863996,44 218426334,254457472,13452559,41
210138821,247317953,12908239,89 210822149,247704826,12939961,129 206318869,243747577,12648719,48 219008675,254982942,13491293,5
215127971,251797986,13278743,93 212312312,248758598,13016372,96 211110797,247848355,12967522,300 208256165,245064230,12768331,108
213331973,249733757,13098348,20 214586689,251282068,13203586,123 206147078,243477218,12644878,7 203926030,241850510,12539821,100
208705856,245649025,12804681,17 211386168,248515884,13010895,89 211793238,247974560,12992970,29 206674698,243932712,12679566,48
212982527,249749235,13119439,131 212017969,248846060,13044463,254 207194156,244778177,12755687,333 205850595,243275945,12636223,245
214471761,251027244,13199410,114 207328397,244554605,12726283,28 213170186,249971117,13110819,22 210601356,247638587,12959734,39
207276442,244649299,12707024,69 208857356,246263101,12832140,69 214433150,250977992,13184759,23 212340701,248799147,13018875,20
202876651,240645040,12441720,70 214689083,251362956,13216950,171 208170660,245478102,12775359,27 215604430,252168061,13272349,57
206128763,243768365,12670063,153 218867357,254827537,13419624,17 203242486,241100731,12463518,179 209683882,246620664,12882045,375
212590669,249108634,13057916,46 214126437,250260630,13144981,169 210744745,247484483,12931385,27 208540240,245689829,12809775,245
210906303,247864691,12942035,24 207613561,245144257,12770203,305 220370137,256514874,13588757,13 211223640,248066334,12963723,183
213162447,249487518,13072541,28 212462520,249524758,13056590,134 207896754,245322854,12758389,121 208811866,245898371,12839758,144
212942424,249388780,13082710,54 212425462,249171132,13073200,182 207946360,245361633,12800378,86 208197811,245395409,12758453,149
208640327,245804213,12812565,37 211872000,248593548,13009763,50 206192500,243961277,12678372,31 212065659,249106577,13069670,98
208802025,246500687,12837335,35 219649630,255140931,13525722,12 204415619,241763319,12528512,216 204706471,242561665,12594101,12
217832555,253386693,13371411,46 210339351,247498357,12950078,201 209982709,246743519,12867881,424 217688038,253830525,13411421,104
212597959,249070562,13056616,376 206833602,244421991,12707222,42 215151215,251561858,13219060,79 213287615,249685878,13091597,143
215887480,251955041,13248866,107 208992752,245774288,12808474,306 209952057,247038749,12885403,118 209784940,247141995,12920858,152
211689822,248217016,13004489,110 211977477,248448087,13009190,92 212280996,249291474,13051719,96 204924040,242949414,12598703,55
211924936,248229407,13009477,27 208171340,245336561,12798436,23 210910692,248132817,12991030,62 218404245,254167730,13435237,133
211376754,248075259,12960899,278 212341270,248982536,13062147,69 205911427,243341627,12640258,50 207447131,244892720,12728519,455
211622700,248316312,12991516,160 213081740,249878255,13102490,79 215653246,251873608,13261820,195 211402104,248171509,13019890,120
212098476,248843531,13052851,197 205611600,243195515,12613762,83 208670496,245883970,12796154,30 214713083,250936238,13185872,13
211401745,248058320,12974650,39 211263987,248106340,12985285,142 212860859,249540718,13061345,114 218216663,253678844,13412251,68
212150512,248715873,13028038,9 209601103,246237749,12847031,158 210216425,247119539,12898068,220 204289651,242512494,12576978,112
217097294,253236560,13355005,168 214968761,251759418,13238118,34 207451772,244640031,12718727,51 216894159,253056221,13368220,285
213430955,250215837,13163031,258 211600805,248684592,13027479,31 209677907,246111731,12837949,135 207323225,244816589,12737960,26
208331925,245022663,12746417,4 210836888,247741469,12947610,90 212744078,249934101,13150556,160 217109213,252615755,13312537,8
209967834,247028717,12888913,40 213359584,249690473,13066148,26 212279377,249171984,13040800,245 207709654,244557338,12725869,167
209556037,246254552,12846069,76 207376016,244964286,12748226,74 211352110,247684418,12970399,150 208783129,245986108,12836401,192
205403022,243290273,12596925,209 215059894,251118536,13189250,85 211209637,247944755,12959060,56 209092067,246611806,12880680,27
208731306,246465035,12854073,73 213351621,250247678,13117760,13 207543269,244667633,12721795,74 212304670,249078293,13084226,31
204630963,242458318,12600610,88 210225531,247470684,12915910,690 214564672,250989503,13203554,158 214015998,250779147,13182658,71
209984861,247346163,12895518,282 209666366,246594297,12848601,47 212811689,249766267,13107833,17 210910328,247973122,12939626,41
203208892,241238619,12469996,69 207275533,244589049,12717627,66 213953440,251090388,13200907,83 208166747,244832720,12781152,93
212013901,249200137,13054161,94 209779937,247035778,12899659,49 209931029,246886653,12927884,79 210005608,246544861,12879193,24
206080171,243945751,12682094,51 214865463,251226157,13234291,589 209312927,245962415,12843146,30 212422373,249249786,13055706,13
212278366,249054142,13056525,39 208365090,245298226,12792099,460 210784071,247927183,12938326,24 206900555,244605537,12755538,260
220829791,256507128,13607384,51 209197304,246115315,12832225,188 210655792,247656633,12956536,142 213679718,250071426,13138853,132
209813830,246766008,12870657,48 210060072,247088761,12889793,8 210959351,247828651,12991644,492 212403948,249219501,13075686,16
209348624,246803306,12861611,37 208024034,245080824,12741698,68 211387796,248353329,13014397,26 215509539,251775356,13260864,114
202738263,240734751,12463094,33 209011475,246297591,12869532,27 208536855,245587343,12791705,71 210460251,247611283,12981481,129
207905562,245218746,12761341,87 210917343,247943413,12956154,93 213857549,250431836,13138611,34 207509358,244563342,12733441,67
207209655,244493496,12739454,268 214720621,251101750,13239467,289 214465479,250503117,13155835,137 211852944,248868605,13035241,12
213529435,249781881,13083769,35 215122800,251236822,13187210,117 215852494,252227213,13267323,17 211686333,248783730,13028132,18
209348292,246240776,12857113,127 211211513,248018360,12987971,184 211193283,248368365,13025793,22 213310002,249542368,13080714,63
206404684,244359912,12695761,440 209085102,246257899,12839870,151 217607326,253880328,13386432,253 205851285,243330962,12624945,19
209486376,246636453,12877197,199 213071240,249752152,13110804,263 207736910,244880453,12752413,180 211192464,248061564,12968785,25
211903710,248319374,12983457,51 212227330,248870273,13025943,80 204084450,241906614,12518449,313 208625743,245884086,12836063,60
217425243,253463980,13377967,138 212840608,249721991,13083435,29 204079010,241887759,12540283,9 217294996,253713766,13395807,28
212278606,248765805,13043486,47 202612544,240810144,12463157,132 212608635,248777745,13037002,72 215246507,251571562,13221390,25
206080958,244035610,12674204,183 212627779,249401971,13078516,24 211373557,248661567,13013536,195 208747340,245710359,12816135,24
209821683,246932553,12890706,45 209283753,246423535,12870357,54 204263823,241819263,12546907,78 210269519,247049800,12899995,20
215762275,251695110,13253914,26 211352730,248073967,12962252,32 206385256,243766874,12645651,106 201853316,240108582,12414007,218
210476653,247711822,12966742,98 203441514,241365108,12492480,172 220645462,256941260,13619205,39 212924888,249257514,13043569,126
211184577,247682442,12976275,188 211032781,247820300,12961098,171 209933711,246854792,12889703,80 214700318,251155054,13222340,118
208628557,246190551,12797159,221 207077450,244644494,12746858,203 211734045,248226906,13012591,39 213855681,250179464,13118299,74
211395379,248614791,13025768,114 208943457,246270417,12823973,134 211709493,248640695,13049352,29 209068717,246284608,12874593,229
206942547,244568654,12746232,76 216639070,253499217,13389339,139 209321203,246642484,12867891,223 214833365,251123522,13174459,325
214490644,250532485,13142055,38 211143784,247943450,12967472,214 212257810,249562851,13087816,4 201346546,239443350,12375838,79
221840179,257801887,13683097,60 217390387,253510312,13393188,57 216799654,253386658,13356242,472 211677923,248349768,13007837,88
215364020,251712136,13236849,407 211184315,248134796,12976848,33 213484907,250111753,13148898,158 202001243,240143067,12390270,176
206902953,244181994,12698552,170 201947674,239866658,12402226,124 210685622,247774645,12932963,91 211720325,248395137,12992096,5
209041933,245881319,12799223,12 209938717,247180377,12924766,247 210033711,246850338,12898954,33 208299165,245513085,12833226,85
212830075,249267599,13068323,53 210946328,247630789,12961353,128 212567402,249261564,13054240,215 212731489,249321990,13066272,191
220067087,255219806,13486496,199 209424018,246570753,12868635,267 210544228,247138605,12924546,51 210734913,247737907,12940803,400
204728755,242339894,12573399,101 211891450,249201277,13086704,18 215028683,251171175,13215300,17 202108964,240044015,12414419,103
213709346,250378485,13144895,4 212881793,249369971,13064843,93 211545588,247971369,12947148,292 208763340,246135001,12852026,230
213189241,249769358,13100315,37 204908027,242550887,12569849,69 215631448,251919732,13263295,41 207309386,244181946,12690614,60
215159060,251317880,13228544,52 209282120,246488674,12858112,78 214990938,250605173,13156735,60 217505833,253485330,13379434,50
215042754,251006736,13186140,210 214964698,251494062,13210941,121 215198711,251401411,13210426,10 211509985,248065815,12978682,303
209071434,245982550,12829562,117 209914717,246968581,12886843,173 208229959,245370891,12770504,103 217905918,253953283,13410845,40
219673002,255704814,13560724,292 204565685,242345603,12558563,389 211507647,248193248,13029061,177 207302689,244627261,12730039,148
200601996,238766855,12314609,37 210340881,247369169,12923463,220 206479575,244156783,12707110,94 205259682,242984079,12621536,31
213231559,249816363,13097822,434 213305941,249529705,13099939,18 211646767,248608412,13031286,94 212172884,248953840,13044578,180
213567799,250045510,13133648,226 210494464,247350609,12941890,68 205821481,243293085,12646557,784 207665822,244794393,12730299,125
209289353,246820250,12878452,45 205349032,243065858,12597573,160 213809147,250411009,13154173,186 216024312,252174832,13308192,18
207865411,244970317,12729970,118 208007446,245222102,12769969,335 206583737,244001274,12643014,354 212724181,249592391,13076886,105
215654616,251606897,13243227,147 212949740,249941897,13082169,89 208661254,245646982,12789565,24 205836300,243169232,12635036,158
218237499,253870070,13428609,94 221702229,257138136,13622288,230 208899893,246326630,12865333,272 211959926,248833215,13017281,459
207824812,244552117,12744987,24 212464127,249036618,13032272,187 219144834,255217465,13509097,97 211338291,248539672,13002528,48
211151812,247608661,12939296,14 212115039,249378844,13095192,43 211390671,248117295,12983350,189 220465206,255974033,13566527,57
214837013,251370225,13225848,41 205984246,243462895,12662031,119 212085214,248773181,13031401,95 210239459,247328323,12888212,265
210194678,246731805,12878912,448 206612271,244179208,12689040,103 201166382,239517507,12322004,111 210562267,247284670,12933600,52
209081269,246372218,12862329,25 210814483,247578802,12961228,6 215700871,251736260,13229337,3 206316787,244124464,12698453,25
211357024,248350156,13015922,158 212853258,249219400,13057782,80 212224266,248666977,13046854,38 210882971,247837159,12954933,140
210599836,247735375,12924435,107 211334718,248037622,12976441,45 205983826,243632541,12638034,45 211807072,248387921,13003570,31
217649768,253940271,13382035,208 215004269,251731784,13242169,182 213934368,250399875,13144835,77 206617538,244025261,12686081,51
210757500,247908039,12965368,132 217020903,253375763,13351404,167 207173885,244397047,12715189,68 203832316,242085309,12543124,356
217563770,253472347,13361597,46 209997304,246980777,12916027,70 210885227,247289273,12892485,72 216518763,252524734,13286047,40
213366382,249589461,13075960,96 211660594,248058029,12981136,87 206557522,244732310,12721610,68 215605768,252065491,13244338,51
211991205,248731710,13021260,10 207054935,244520359,12743250,89 211456318,248397866,12994804,39 206379592,243653033,12638663,199
211641800,248342093,12973029,85 206640704,244034145,12672067,62 202112031,240179617,12416995,74 210550683,247532412,12921998,50
209593032,246343078,12859147,27 209659631,246743278,12892894,457 209341802,246633513,12877610,10 215575879,251899075,13269180,48
207917105,245467722,12797271,95 210932203,247701477,12937815,157 209023237,246170008,12853337,165 207188003,244407499,12689505,220
211903817,248569102,13026928,110 210782023,247215099,12939363,91 208783190,245867572,12822954,77 216528983,252386370,13290333,100
212291358,249000561,13034835,237 209246602,246418519,12859341,429 209124452,246213170,12837644,93 210702891,247608244,12941600,79
207677216,244991024,12740065,116 208971448,246016054,12779995,297 211762295,248664691,13048107,4 206499623,243844893,12685519,95
206080665,243882760,12679946,100 210925159,248090324,12989820,108 211874828,248856205,13018928,72 208319355,245634381,12796615,21
217208102,253120958,13362578,16 213829692,250285419,13140161,499 208871196,246422952,12886954,44 216674154,253000625,13328682,112
208273670,245406540,12796293,157 210394082,247618218,12926741,133 212234115,249242624,13071473,413 213804394,250015528,13124377,61
207839258,245058183,12764431,47 208733876,245435348,12795665,169 208010326,245667420,12817787,190 210376588,247397839,12928875,106
212730679,249385033,13100870,77 206190165,243795558,12662782,12 209586555,246178586,12846424,28 220378021,256105509,13580115,37
209687143,246931752,12895927,43 210319936,247146277,12924616,163 209679082,246714092,12878878,260 207750990,244960949,12746940,78
219030941,254830190,13447431,10 207095690,244559852,12721444,27 209460982,246354859,12853683,23 203331491,240915320,12467901,106
210279326,247267941,12915435,236 207638293,245280408,12792102,191 210612586,247310926,12920904,50 210086031,246723861,12897841,37
215135899,251768546,13267454,109 206903178,244157399,12683193,23 218654821,254783982,13489682,106 210789555,247709994,12962454,75
212693013,249389595,13090480,145 213184068,249937586,13104459,146 210328795,247201607,12899378,7 210867555,247638170,12957006,250
216035901,252159839,13254199,155 206687314,243953469,12682079,223 211786327,248193987,12990973,148 213387244,249479310,13096063,108
208901086,246136913,12850919,307 208892305,246293447,12870805,42 207955272,245415961,12804699,712 216789731,252997691,13329327,206
212006325,248466616,13011293,21 210769217,247875900,12981876,306 212540844,249317929,13097664,39 213481402,250222261,13156759,100
209951657,246946095,12917427,10 210747276,248138884,12991955,454 201464705,239736368,12377945,79 213307855,250451330,13161239,10
213021983,249629796,13110949,261 216693494,252685215,13324831,53 217019023,253103252,13345770,275 210699208,248105093,12988773,301
206814026,244164194,12702302,136 209189740,245976234,12838882,102 205590344,243153467,12628297,57 209114187,246465003,12853910,184
213366630,249672248,13099805,343 211050020,247812585,12981312,23 212918369,249599056,13102273,291 210040836,246830641,12891381,85
202864512,241033413,12480702,37 204692286,242208995,12564948,370 211428910,248459817,12989986,10 213834739,250040133,13182046,31
209540389,246624145,12895493,37 211779350,248467083,13019626,97 211859386,248742966,13049811,319 214932581,251473053,13224507,193
217586798,253512894,13364281,100 207799279,245054173,12749862,76 207972638,245287022,12763225,289 213699854,250222795,13139777,35
212963606,248889924,13015045,95 211720470,248637779,13011845,13 211035153,247788165,12972568,70 208911195,246771395,12910589,161
212267133,248856341,13044018,4 212097024,248602873,13010157,34 209585755,246112536,12805800,43 209505094,246514130,12869502,227
210646377,247338732,12932987,108 214451319,250935477,13179374,132 217456588,253370859,13383507,33 214095115,250710359,13181310,84
206662626,243960462,12665637,45 213568595,250148827,13137321,117 210157668,247124352,12891611,125 214430258,251085166,13207104,35
200168914,238325454,12300166,379 209873732,246783533,12877798,133 214518275,251391999,13209372,304 205075086,242877683,12602246,86
209973654,247094541,12905356,51 208053413,245174720,12753888,43 215426691,251559521,13226378,8 213441460,249949410,13109650,474
216021221,252388156,13295813,95 212965851,249772853,13093212,158 209041669,246083825,12824073,69 214946453,250620491,13146001,14
207457436,244817455,12739554,98 205952919,243349344,12622982,69 209265109,246502239,12877306,105 209999687,246949384,12878744,220
212945284,249734250,13099663,182 207860105,244915151,12761749,292 213008073,249590920,13096374,338 207480281,244760439,12721712,18
201168299,239749742,12362559,15 213972581,250498327,13182582,18 207521722,245160467,12742752,108 209492204,246803137,12904305,169
208169979,245433796,12788837,410 215054279,251627609,13234764,195 206590396,243845231,12675312,33 210799764,247735914,12954527,281
213666314,249763778,13120818,157 208979617,246467070,12873802,137 211543147,248443644,13013624,17 211619278,248533058,13008259,144
208608871,246310318,12820601,330 207169153,244694937,12712836,115 208338422,245245529,12782903,84 202458027,240194485,12397134,249
208779135,246218759,12861419,114 214826129,251318626,13199825,281 208470819,246223255,12844838,64 211575787,248675253,13058311,153
219838761,254839496,13517163,72 210631014,247485546,12923871,60 213280922,250101895,13138306,34 214653406,250745749,13156283,11
216796643,252972648,13322304,15 205083254,243137777,12589052,50 215098766,251348606,13213187,91 215097640,251296823,13217136,22
208898137,246079173,12827935,237 209379229,245959681,12834989,176 213159366,249830027,13115394,78 218834241,254305847,13440788,187
205103263,242625640,12595142,269 211346638,248492039,13028380,55 212342771,249311698,13080523,151 209680668,246918256,12893276,45
213114196,250113924,13103708,9 211731105,248492908,13016727,179 207740211,245358066,12793385,38 205275425,243161345,12621211,76
208061774,245398162,12760950,185 205818707,243640849,12661166,136 204411143,241761426,12507871,295 209058612,246095538,12818155,97
213788494,250501136,13161036,459 216328423,252158043,13277669,62 212962188,249780654,13126099,75 212389871,249054489,13063617,49
213584922,250311493,13153217,88 210402312,247420292,12948904,31 217331832,253103744,13356175,480 213018506,249803511,13116953,45
215504920,251906587,13244724,88 214072840,250390561,13127939,210 209372255,246607348,12858344,221 214740568,251386515,13218664,3
205599053,243071035,12635386,51 208119097,245705656,12797675,85 210112922,247027618,12890492,8 215034543,251299901,13201699,135
211120958,248105381,12994798,200 213152535,249179246,13059354,79 210232758,246834184,12899771,83 211397944,248828439,13029922,95
211239044,247760513,12977734,48 212485911,249229428,13037648,21 208400895,245593519,12794142,35 208500100,245652678,12779736,213
210857246,247722482,12960364,78 219486306,254903313,13490163,53 209938326,247219038,12940761,21 209862605,246890200,12898261,18
214134974,250744290,13204959,41 215591760,252072027,13279024,240 203446761,241588598,12519267,103 213596893,250000383,13105694,5
208748953,245976448,12821536,91 210867424,247761462,12964987,23 209787790,246809726,12888083,71 207966032,245516739,12777638,28
210354488,247359305,12905716,106 216541835,253086352,13341346,139 207344699,245064590,12754135,21 216890728,253386631,13369667,43
206107622,243679477,12681567,155 211848579,248412442,12972695,56 208790592,245942211,12825346,44 205107716,242370618,12570980,2
209191193,245856946,12836679,129 209485561,246462092,12863293,462 213680773,250455721,13160860,100 212806738,249113869,13048297,70
209692099,246612010,12858856,46 210772720,247571323,12953004,36 212567327,249339476,13072204,27 213188006,249888844,13105532,32
215788992,251830641,13265331,192 204688556,242573094,12570057,54 214246448,250631481,13183547,460 212143091,248892091,13036319,189
207964339,245223522,12760480,107 213606601,249992355,13110378,146 210552309,247680566,12955127,28 204912336,243279107,12650950,56
207828576,245215475,12760664,256 208688016,246206855,12853097,100 207438197,244984257,12753138,95 215401599,251729692,13281892,39
209585333,246572783,12847427,13 214051047,250714833,13171599,150 219672871,255293832,13506697,308 205163421,243140528,12623155,160
210483873,247619848,12961796,170 205742534,243294564,12641336,211 211743637,248355149,12974873,22 204009555,241429971,12515714,139
210347513,247434015,12936933,49 208152040,245313924,12748332,216 212018589,249313546,13040121,38 213896854,250473020,13138139,99
213607347,250495093,13159873,287 206867053,244515370,12719055,127 211684523,248694653,13018258,400 205482899,243277475,12639154,61
211924274,248733170,13038497,147 208179181,245690375,12834954,17 211198768,248412701,13018116,197 206924822,243721021,12658235,37
216378692,251882713,13244073,53 212145230,248564947,12989057,56 211962877,248661795,13006483,91 217021008,253078249,13343203,103
208519972,245842494,12822119,10 210917344,247936172,12954656,18 204076881,242440152,12545437,138 207138325,244940480,12730839,27
216594314,252246971,13286288,103 218168621,253608021,13379008,234 208186237,245840352,12810765,194 207745895,244830949,12739787,15
211581433,248693987,13066237,138 216177076,252110609,13264122,358 217864744,253992627,13392585,166 205098231,242583276,12558789,100
203381041,241508014,12488286,52 211242282,247985455,12990599,86 212353433,249040836,13054136,110 217052462,253122670,13338359,24
208010592,245214361,12784719,63 207707423,245058504,12731749,152 215741426,252013581,13307108,123 208226336,245365940,12794029,101
215425507,251423600,13241754,294 208491528,245754345,12799730,320 218117883,254212260,13443016,15 208136246,245326199,12781840,65
208255177,245401331,12788260,232 208203065,245256471,12794073,460 214547636,251063630,13175766,122 211205946,247942469,12969378,163
216846873,252977838,13332754,129 208347811,245434817,12793232,45 208655057,245503062,12770311,158 208258146,245953539,12820258,74
208744459,245887092,12812548,91 210705497,247921432,12961832,187 209817081,246825820,12881027,153 212914785,249676304,13094434,11
206496351,244195347,12686669,369 215388226,251923406,13277676,13 202890361,240702519,12452346,187 214770169,251319460,13216148,624
208003005,245305821,12759013,81 208863568,246173763,12846663,131 209126826,245727785,12809045,56 217373264,253263431,13362074,29
217565164,253681524,13381775,88 216333640,252342464,13297025,68 211756118,248539365,13006868,36 213239935,249930295,13100591,125
206859307,244444229,12719417,60 211714055,248621971,13008603,52 209449856,246733173,12882415,89 212723199,249423590,13070616,98
212222279,249069782,13040840,24 204690341,242310718,12569199,16 209106169,245967476,12847290,95 214435396,250407518,13145091,142
213072215,249668904,13128400,21 214208539,250689769,13172123,61 213206326,249917242,13108187,25 216692025,252679096,13330448,184
217019973,253267113,13358662,206 215284775,251532774,13205432,57 212966704,249453171,13124658,212 210121063,247180319,12927591,24
211434999,248357373,12986274,59 215472581,251477777,13208154,48 215433991,251771763,13262456,55 209678136,246660793,12893748,240
210234888,247368091,12924261,82 211776064,248467447,13030181,169 211839976,248715429,13022690,9 208684559,245973469,12834303,14
211998830,248725495,13002207,210 207686856,245124055,12765226,31 211056797,248359422,13022555,25 212810514,249816686,13113950,57
214043717,250253340,13118696,134 211819676,248338120,13023237,90 210125633,247190094,12924267,124 210150699,246957445,12912945,298
213264084,249678093,13096266,254 205603790,242908880,12632510,6 221194287,256715131,13591821,156 211156373,248450475,13005504,47
207573005,245191602,12771067,50 214388427,250613949,13167858,46 204414063,242164179,12557284,38 215883636,252106138,13248290,24
213144741,249609279,13096130,56 210600973,247639812,12949204,260 210009944,247359035,12937940,302 206453922,244122213,12666094,512
211757579,248740699,13034610,213 217556753,253497842,13373279,62 206414671,243801150,12691464,39 210087093,246800809,12913781,188
205969138,243578454,12683285,67 208335001,245394633,12773291,133 210380538,247561926,12931673,5 213306784,250230296,13180452,382
214968395,251169225,13218554,119 213474482,249958167,13127240,94 210325250,247267303,12923598,24 215725429,252386291,13270308,19
208200158,245403618,12810419,7 215236563,251625690,13223399,94 206110987,243681940,12681407,134 210144752,246817872,12880921,33
211223310,247865702,12993271,363 208686464,245788016,12837939,31 212190771,248722273,12981868,25 211260778,247769874,12939947,140
213825345,250603369,13164437,192 222772226,258278336,13717395,99 212357569,249411339,13072341,83 204254746,241952322,12525919,60
210843367,247679935,12981894,18 207079102,244560941,12738697,106 223598185,259083084,13753502,57 217290908,253321489,13358277,135
214795012,251065119,13182547,111 207749843,245271742,12756508,323 211600323,248454225,12990124,137 211434667,248332116,12963287,47
212305137,249247713,13057572,156 207191243,245036510,12746084,94 208422991,245860539,12831315,375 210224961,247338552,12897302,12
216361589,252339762,13269952,9 211331031,248311112,13000612,171 214493314,250564129,13163450,250 208838694,245977500,12826070,11
212091788,249075417,13053911,247 211368205,248271618,12993775,134 207769895,245087246,12776692,14 215108710,251699438,13220635,151
210100541,247241250,12929027,478 211614718,248091919,13019682,29 213762802,250141723,13112054,35 216133551,252124239,13256625,57
208730380,246126169,12837902,29 209830355,246419759,12865351,146 217519605,253356326,13361706,3 211541729,248501177,12988256,222
213352986,250182200,13119210,147 197938601,237027861,12162817,26 216055991,252090035,13250279,324 208493230,245951358,12839634,101
216234355,252660199,13312862,60 211245488,248198983,12987069,218 209716414,247146158,12927474,59 208751068,246171930,12811043,71
212463460,248907928,13048258,14 213489770,249984763,13127045,209 212127262,248958302,13044778,88 212399617,249402846,13091264,332
207067223,244442962,12694964,36 208406239,245881383,12831060,304 210791372,247464696,12948320,43 209196135,246378154,12848551,136
209324824,246631970,12868813,119 208311092,245749454,12790669,112 207956345,244940087,12737506,30 210541512,247519921,12935362,512
211705500,248885665,13022999,15 208034861,245311507,12783806,32 212910740,249457672,13067895,76 209736070,246666645,12886070,28
213989140,250427892,13148593,83 216348373,252928914,13353042,37 209071338,246320244,12854568,26 206306583,243971276,12662832,61
209980118,247006421,12924190,95 211871496,248502595,13011123,42 213112913,249860880,13069623,114 210737165,247552716,12961300,165
209247494,246111811,12836405,22 204101018,242003380,12541467,175 210755949,247901438,12992168,119 216274627,252721828,13320634,243
206827353,244175686,12707735,140 206614454,244504162,12741804,138 207174480,244571563,12721167,116 216847047,252548159,13311367,25
215430905,251667216,13242186,138 209392802,246229030,12858950,182 213565918,250366702,13166799,7 210931536,247532168,12950769,227
211745576,248764888,13045248,211 211766184,248332755,13011215,27 211531029,247931034,12945122,79 213697632,250069571,13124686,324
214901879,251173325,13203088,97 208970729,245753148,12813895,60 214903956,251144308,13191649,208 211489533,248509299,13054700,45
209079335,246100781,12824901,91 212828127,249831973,13087754,148 213423481,250246510,13115807,296 212716637,249263369,13042282,115
212829721,249542143,13054707,235 211154211,248236624,13023285,71 204039051,241428664,12526298,13 207666399,244806664,12750219,87
210353358,247606734,12942398,61 210651115,247775699,12944293,328 210413721,247295553,12910768,33 214085950,250139526,13144145,166
214709414,251360890,13198888,75 207281576,244601305,12714156,90 211800808,248368261,12967667,116 216775625,252684466,13302426,248
209988556,246840960,12892722,248 209953707,246958095,12891620,224 207273621,244548508,12712462,584 202966043,240448486,12452665,76
213607712,250297115,13128679,17 206288667,243539396,12648472,100 205514738,243225443,12622862,181 206451253,243996175,12696704,96
215959804,251965565,13263976,193 214525948,251114162,13183747,31 214900552,251482182,13223410,239 210448839,247376215,12930022,7
211405686,248302772,13000438,399 210253287,247540665,12931875,21 210675803,247477337,12936866,43 210130757,247013012,12898830,187
208959923,246119050,12840652,58 205299479,242612231,12585516,9 209598160,246639029,12872711,209 215181337,251383534,13243036,89
207237676,245162680,12771211,609 211304196,248065125,12955843,301 211442423,248091933,13004680,17 208491074,246267716,12860981,30
209131421,246210396,12847641,66 209585145,246670924,12885242,80 213660039,249905679,13106762,242 212671726,248791289,13043458,43
213743458,250407005,13162312,210 206825182,244310452,12712188,208 206861524,244191053,12694479,45 213305847,250176619,13138132,119
207031693,244580960,12717713,135 219887332,255591557,13512862,143 204010385,241888727,12540310,229 215869847,252225731,13292216,345
207705554,245110236,12764172,5 220221959,256084343,13560173,60 211938590,248471930,13006622,109 209617042,246831524,12881608,29
214047273,250647295,13156666,34 212373794,248569837,13036025,109 219114861,255070607,13508634,15 210551790,247135178,12910086,13
209777121,246695200,12890024,119 215029477,251582774,13238557,392 204067607,241982303,12505465,69 209640338,247241646,12937426,64
214151896,250435635,13147705,8 205258713,242982316,12624475,4 213926267,250117840,13139180,108 217345001,253632385,13390138,315
213385868,249806571,13084780,21 214376440,251144930,13189636,21 206746689,244281357,12707452,550 207747680,244964139,12754473,22
211600790,248662842,13037520,30 207926252,244955703,12764933,344 218987246,254509652,13462420,271 206511019,244168317,12671510,114
210576138,247293341,12900817,100 215571245,252114863,13294884,424 214261881,251123634,13211523,44 216207542,252240935,13248986,51
205493084,243265437,12619046,32 209590584,247297442,12915621,184 208478788,246216673,12841926,43 211068022,247895646,12964106,32
216228945,252461309,13293509,17 211052833,248096634,12981459,153 211450363,248510593,13014026,24 206404078,243852544,12689499,135
219446586,254926513,13461909,60 215852052,251884387,13248430,275 208964339,246086752,12862743,177 215459086,252427413,13306267,320
211409758,248186667,12954182,135 214292595,251173400,13205902,145 213100465,249671279,13115020,176 206687817,244442118,12710277,176
210432230,247341446,12944456,226 212608173,249199070,13033055,50 210166028,247086848,12901880,31 206927674,244290585,12702188,16
207862123,244885357,12767014,60 209780510,247083279,12907211,47 210132040,247122489,12936892,13 215002705,250893480,13175978,104
208075334,244823016,12732269,70 217342350,253195489,13321197,135 206199924,243988548,12680371,83 214756821,251285215,13231057,124
210797373,247639440,12966013,146 204931773,242459834,12590769,426 210170960,247475122,12946746,115 211782801,248424339,12991512,195
209599390,246605481,12878036,21 213772698,249680672,13081575,100 206483585,244095643,12729978,14 212237199,248704802,13005586,403
205878296,243872166,12683692,75 207122983,244776768,12755656,53 209297547,246110324,12855433,88 211112462,247724530,12944588,40
205877836,243416976,12662336,72 207236257,244749102,12724327,56 209985804,246986457,12900316,259 211018592,248162645,12980078,167
210383283,247354701,12940302,114 210103146,247393334,12928016,38 209464328,246493990,12866675,70 205210837,242836769,12612988,80
212186565,248864682,13038057,19 218945385,254389185,13456795,129 210890337,248419569,12960600,78 213136001,249980386,13122419,128
210600936,247632242,12958462,263 221407388,256507977,13577999,124 213046125,249406084,13093988,47 211987524,248533670,13012897,54
213212973,250112555,13110282,285 208092930,245443174,12775600,9 212601177,249407129,13049780,43 215861512,252002219,13274241,170
212232642,249247207,13056181,694 214270043,250929516,13162250,136 210359707,247280087,12892452,136 207428298,245177150,12771020,55
207032296,244818616,12725201,22 216302472,252277993,13260214,41 206190556,243815984,12680657,15 211736286,248700812,13002583,23
217246143,253237332,13361126,27 207820187,245099523,12755109,75 216312108,252369491,13331211,25 213360385,249916404,13094743,171
213126317,249756599,13105767,81 213396315,249784356,13103698,109 211081403,247303431,12908408,70 210743600,247745600,12963837,146
211846866,248745048,13025478,623 213161156,250036778,13140959,321 207717232,245145777,12763639,137 211381583,248272819,12977269,271
205421828,243040842,12658236,259 210159286,247246712,12912333,33 215124781,250855028,13179425,11 212040645,248981332,13041205,104
209982907,247307212,12952242,2 209977661,247169720,12890601,141 205615677,243268402,12648185,147 213476528,249674214,13080187,76
206697299,244074270,12718379,45 212421051,249058453,13051296,23 210945439,247905704,12979356,251 205405384,242951174,12607721,89
213775285,250082003,13117860,10 209644847,246537029,12861682,85 209378630,246653036,12897133,53 217507484,253221509,13376536,87
207927603,245560947,12786342,332 210314332,247023465,12915058,81 216475615,252508932,13266548,229 215171743,251554656,13203277,5
207658303,245518039,12791157,102 212211159,249277767,13068880,47 213792707,250243566,13141067,132 210517178,247656872,12956456,236
207148385,244373040,12696044,165 208862138,246247617,12875272,108 216744160,252725121,13330793,107 216818751,253214649,13371253,598
210244939,247375732,12920267,35 218129258,254104450,13402511,441 217809283,253453342,13357653,116 211350981,247957803,12977716,70
212475933,248932010,13022190,304 211394918,248237319,12983086,66 209520737,246600053,12873514,210 217367219,253506713,13384489,73
212418743,249242884,13067219,46 218333729,254125980,13397258,65 213408679,249837449,13108503,35 211623370,248390325,12992755,370
211674468,248216650,12975067,38 202722713,240646604,12420100,94 209709644,247165116,12955481,180 219067836,254811389,13466350,57
211875879,248391225,13009722,26 215230925,251299684,13208475,140 212917684,249755957,13100770,98 210846041,247835695,12946112,95
218070508,253682984,13381411,15 208547389,245861107,12798753,170 209766428,246844389,12896423,202 215935446,252229841,13290073,57
213284220,250020031,13139220,24 208185800,245469192,12783847,1 208843444,246079309,12843740,96 210521058,247351693,12935326,31
203718979,241662606,12524589,107 212275060,248935871,13034060,83 211063141,248031475,12960550,255 208486124,245642348,12812076,129
205661750,243152120,12644187,36 217888200,253611398,13363849,12 218057369,254022062,13425821,17 209919178,246924505,12904201,332
210170652,247549798,12961681,310 208495035,245834365,12823864,198 209162169,246647131,12863483,163 208794863,245669545,12795164,130
209643479,246889490,12861879,152 208120667,244868542,12753606,321 214118369,250534051,13158885,25 208982979,245781566,12796356,40
211905622,248425892,12992226,131 218638461,254749745,13449007,429 207297911,244985616,12743956,3 211680499,248227287,13013647,216
213688929,250437447,13148620,511 213133701,249927539,13108795,85 216947863,253480782,13412409,129 214128179,250355447,13146574,104
216001895,252664379,13275713,403 214134214,250425591,13121364,184 206751781,243905029,12680133,18 206416224,243744846,12689514,136
206747987,244309899,12728290,259 207041967,243974577,12687969,63 214207363,250482092,13154517,436 211205653,248382070,13001183,78
209546768,246586892,12854513,75 213669203,250495014,13170790,15 213537230,250120446,13161994,87 208143503,245423747,12789016,337
211782246,248683537,13001647,346 212032558,249110322,13027523,67 210143188,247094023,12914174,20 216174906,252242205,13273652,84
214059009,250860309,13178050,104 211426846,248215171,12977518,156 218569626,254714295,13455110,23 216631690,252739202,13317834,136
208453253,245374528,12797406,73 208982027,246129928,12852810,177 208822010,246448178,12851955,118 205937044,243673717,12676784,37
208848002,245968899,12815740,27 212223749,248792978,13041514,166 210481742,246985900,12925901,241 214355668,250716865,13155292,100
209574513,246746979,12875624,29 206528049,244308165,12687056,10 219726283,254865397,13468725,45 210836395,247875637,12981309,24
211921885,248434231,12991330,128 204438520,242403856,12552876,121 205014045,242672480,12593676,86 206517272,244260397,12719077,130
214279094,250821503,13164211,42 207530830,244894958,12774324,27 206268288,243267505,12615060,173 211537670,248330799,12986586,431
211171197,248129231,12993183,46 212963043,249417219,13088078,251 207704814,244580502,12719359,4 209178966,246781887,12882677,217
215732485,251836810,13233792,164 210814245,247656356,12944033,54 207621711,245082558,12760734,15 212464858,248732524,13014531,288
210114267,246741118,12880664,253 214262469,250864891,13189715,178 211064141,247638713,12942445,214 208583624,246237242,12843207,73
212247597,249039381,13016504,18 218451054,254191318,13441295,44 213703954,250461073,13149204,1026 216029822,252263830,13310289,327
209342450,246588894,12857439,191 210672582,247613905,12925068,144 213332039,249424037,13079835,12 211880391,248335654,12982496,102
209129358,246477707,12869730,88 218481629,254709328,13466921,26 204490121,242042449,12529562,149 216146662,252824763,13330367,48
207550902,245048262,12757439,87 210990010,247662287,12962040,35 205514546,243249187,12617972,153 209219747,246237177,12851213,8
207401262,244703276,12715491,63 214366252,250817405,13189680,163 208816116,245863949,12834661,69 211456549,248056961,13004076,400
211148533,248571170,13015134,15 210366288,247126967,12904825,119 207018648,244511462,12732197,272 214416184,250774098,13153159,260
204801487,242143488,12519544,335 216156383,252442230,13318799,130 214824251,251353974,13205465,419 214646289,251138678,13202359,93
216796355,252731367,13321027,136 205069438,242717835,12615140,83 210980008,247760301,12960203,120 214018229,250249074,13144971,54
212234847,248954232,13029803,93 215889359,251788185,13253490,64 207626664,245230667,12762344,87 215450359,251759992,13244833,185
209327453,246031699,12837396,160 210135067,246851754,12881065,145 206754741,244823767,12750575,15 208049020,244960134,12782268,112
213039381,249650176,13135215,95 212419751,249113275,13005344,237 211302326,248126452,12963416,150 212267665,249316163,13068279,50
214331318,250930361,13172814,135 210259092,246913700,12893382,105 213270256,249787338,13085469,51 211379429,248505836,13014761,166
206755962,244515978,12723134,163 213206664,249884424,13099563,127 210105874,247350188,12928352,362 214549146,250926393,13186328,70
208222833,245865397,12812268,76 213559375,249927704,13086251,17 211553142,248389406,13009380,128 217155949,253096207,13314933,30
217264753,253475432,13368643,96 209278872,246486034,12845237,48 214645301,251030228,13190724,186 215002330,251514837,13220606,136
211446267,247909542,12968245,126 213534677,250067049,13103841,72 204654333,242249643,12559439,161 214061405,250486719,13165558,20
210430866,246882768,12896512,335 209672959,246696139,12843324,24 209484135,246669418,12859400,77 206077917,243577306,12645290,15
211157050,248021310,12954123,98 204255901,241534342,12522395,15 209982634,247146235,12918313,102 215226876,251451925,13240625,138
211459661,248318007,13001621,791 209682784,246285869,12844824,33 211598624,248864758,13019767,361 213213330,249900927,13127768,19
211328244,248415422,12996530,107 206840760,244152198,12689162,270 203236249,240809901,12484065,23 212929131,249216788,13068365,152
211769442,248366072,12995421,29 209694934,246833748,12880234,205 213031947,249645516,13110562,277 214154217,250729123,13169381,115
210354906,247410198,12950689,15 216334136,252348967,13294784,212 212889982,249810488,13105071,244 207120540,244748265,12736150,54
215902886,252749899,13317631,96 209158689,246415025,12880323,248 207867533,245108857,12754995,88 210343477,247089109,12896206,52
210337403,247179554,12931054,30 212117470,248513989,13030920,53 210239137,247023678,12901908,203 205709987,243147209,12609552,115
207275960,244556579,12740452,87 211423503,248126863,12988711,50 210834234,247685390,12936986,71 207983668,245148313,12762189,49
207163375,244417122,12686059,41 213363463,249692518,13106863,145 207626588,245254619,12756821,3 211465746,248296597,13024424,670
205290945,243090041,12620711,167 212148853,249513200,13079596,37 208231892,245398134,12798592,69 205501923,243058934,12610274,42
210534448,247352747,12929414,50 209859314,246572011,12879528,103 210537494,247411848,12900806,117 206196130,243539042,12638364,32
211608210,248376615,12996611,130 206612278,244031205,12690970,54 210452788,247360840,12894771,10 210453068,247703176,12931686,140
215358111,251867357,13248677,34 216227242,252253299,13305832,259 217028867,253064149,13342185,198 212980438,249651116,13098843,20
214094583,250569279,13170960,48 216597337,253001436,13320149,38 204075510,241935557,12517586,15 205626262,243433086,12612935,576
211213325,248184363,12957011,301 210991289,248126365,12981932,90 215496545,251837367,13264990,577 211368708,248331502,13002702,141
203474650,241760589,12548615,32 206430279,243670135,12666777,17 207634659,244762304,12759167,79 213243028,249989557,13117155,238
217911291,253840159,13405241,220 210162742,247137176,12939823,83 215397630,251770029,13256720,18 211859924,248604195,13009167,126
211159366,248243119,13006420,67 215702706,252133434,13268004,218 209828209,246918007,12890878,200 214031734,250384356,13132885,15
221470724,256880684,13635418,92 209779788,247218138,12911999,12 211105569,248221803,12955709,34 208184959,245364383,12782707,119
210902494,247838357,12927526,82 205467649,243027650,12602906,160 210003193,247170715,12927069,8 212307553,248849734,13058136,716
213610439,249923741,13083554,235 210843167,247953065,12993721,449 204707940,242666566,12614727,13 216867067,253346063,13345151,64
210322631,246885311,12896841,43 213389919,250293156,13120368,294 210208356,247506782,12936616,339 209746414,246598426,12855162,149
221142085,256708741,13617305,23 215752058,251564782,13227785,73 204469701,242260503,12561417,24 214787839,251157364,13236892,124
216536507,252753389,13309414,30 206874323,243864912,12673351,92 214073984,250797706,13179507,86 206379846,243768742,12656032,48
215214365,251729504,13246877,72 209674660,247262813,12896397,420 205294404,243111136,12636140,61 206427903,244012739,12680475,62
211692289,248525686,13027569,455 209756521,246704544,12868220,136 206797713,244116415,12709939,128 216517025,252015644,13250610,170
213756683,250408599,13139898,324 213114011,249564514,13067223,68 210432671,247356054,12915131,79 213187943,249704071,13083366,99
209191617,246310003,12885775,407 213631379,249986390,13127317,135 212947335,249775354,13095720,53 209756665,247316915,12893935,354
209875768,246825363,12897297,260 206558690,243890179,12661462,60 208926272,246199744,12840467,34 207059511,244785778,12734138,126
218741934,254957002,13481504,54 214598670,250838360,13169602,100 213654408,250298939,13137246,363 212092884,249075762,13023381,419
203979426,241677774,12535058,70 216827081,253163073,13374686,73 210433902,247360668,12966806,109 209578522,246563455,12900554,6
211840571,248760537,13040983,164 206480582,243718363,12645323,115 218349612,254471734,13446068,151 207665853,245113495,12772166,78
214281664,250625780,13150790,87 210664622,247844166,12966134,220 210789527,247712476,12971611,78 215135575,250964727,13173134,82
212048574,248745545,13029843,22 211754032,248188763,12986941,142 210264272,246888840,12894080,38 215003305,251753814,13244084,75
207625943,245112193,12749041,54 215016151,251552821,13241752,142 207020481,244173298,12720267,29 208362156,245444249,12814810,7
208175207,245041403,12765339,562 214710149,251402229,13212256,52 207190022,245109359,12746885,68 205840170,243221266,12639937,21
211724120,248354503,13015504,245 201132726,239459676,12358249,54 209534201,246190564,12840351,370 204682216,242491160,12543194,55
219480154,255006767,13473357,206 208860084,246382010,12842081,15 203976890,241417430,12499909,107 215185205,251656146,13224605,36
215711224,252092726,13261422,110 218500576,254112571,13433919,64 214278304,249940097,13113737,254 212694889,249452570,13097258,159
205754196,243421452,12614162,32 209585134,246794794,12874320,72 213599111,249477892,13068664,61 210038552,246930779,12902263,43
203471318,241597337,12511183,170 216661809,252592572,13311535,337 208792032,245966353,12825856,4 213111482,249470761,13105426,5
208912958,246076872,12822997,58 216162453,252204156,13275943,16 212757863,249364748,13066459,134 210632109,247194888,12931304,94
218021747,253747621,13397567,2 212278255,248643491,13018892,261 212437451,249024643,13061089,336 211894323,249015535,13053234,94
210350445,247181289,12903548,22 215420544,251711471,13218246,306 213360264,249781661,13142149,53 215459318,251459428,13195304,30
205824614,243143027,12627936,39 212610109,249214721,13062174,289 207927236,245167016,12773193,251 215085407,251648609,13237680,93
202572928,240765467,12456203,22 213479619,249885328,13127983,5 215794639,251783500,13249447,52 211555059,248384738,12992075,58
207706630,244591084,12727813,75 213149366,250099922,13133763,49 217261399,253609081,13416919,17 208888321,245791226,12822164,173
210172097,247253644,12922122,95 212062419,248998343,13014991,249 214988591,251380487,13231913,133 202541860,240438967,12455970,42
215026493,251228016,13195602,191 218156441,254246808,13432368,336 210079476,247258232,12934157,443 212463437,249190489,13047432,71
200150480,238742096,12312695,60 205010022,243029300,12603287,241 213325224,250091922,13113702,60 211200177,248112597,12960323,126
213104590,249904536,13104001,68 208577931,245912945,12842016,181 214237691,250436818,13149206,114 212292566,248894520,13036528,47
211122266,247881984,12963907,214 205763445,243535784,12650721,189 207603579,244439345,12695057,22 204291330,241883463,12523078,74
213697517,250171142,13140640,241 215388316,251478238,13226069,138 207971864,245524275,12799581,29 209557473,246301422,12838148,94
215010658,251237282,13195005,15 209263484,246172349,12850118,86 214020525,250371626,13134460,67 212666074,249615556,13070594,77
208372561,245537859,12798343,355 209058117,246275024,12833271,29 214227606,250675513,13137523,108 212542148,249172624,13034635,221
209509678,246440164,12837198,89 216308456,252624201,13283139,26 219627817,255100101,13489708,235 205763426,243291101,12625257,10
213965881,250093187,13131487,377 206532318,243847325,12670368,312 208137634,245520968,12806291,73 211994036,248668452,13002973,401
212471026,249547852,13068431,199 207264136,244433538,12715685,156 212831265,249590189,13070093,72 207873838,245108011,12736009,101
210180184,247556691,12960648,58 207963716,245392784,12791490,239 208412073,245894402,12843042,45 208547625,245526517,12773892,117
211351392,247962912,12957845,187 208599610,245701527,12795365,24 207024624,243795585,12677648,114 215094789,251531712,13226488,3
209935254,246664664,12877182,16 212173812,248988220,13039912,27 208324965,245984797,12836129,71 210847844,247793557,12953581,17
212507340,249428889,13075483,151 214523066,251035865,13202621,357 207242760,245032516,12767459,226 209654135,247019032,12901788,145
210060620,247009022,12929266,35 208327836,245777252,12815963,184 213160441,249595072,13075747,73 208484212,245640715,12811027,576
208021368,245281281,12763746,52 210304905,247322056,12923976,131 211745169,248368163,12976347,199 207140052,244553408,12725925,29
205030347,242642079,12593580,160 208381340,245712583,12811423,140 211150274,247814652,12951487,12 212741690,249136182,13044069,185
210907031,247772050,12970466,84 209964274,246789748,12913211,61 208665523,245709883,12797010,67 206155497,243857903,12674020,167
213790329,250198461,13128841,139 212964532,249548160,13099639,62 213660743,249870840,13114560,209 206753061,243944111,12680991,126
211332105,248382624,13033827,34 206318743,244164340,12689137,179 218282471,254131979,13411643,15 211657847,248364918,12992321,59
212635374,249075845,13073076,88 207644940,245297710,12772361,80 209692627,246656363,12882576,25 211271959,247828532,12944853,51
206919912,244106236,12702042,315 206874067,244128723,12679987,159 211115097,248286884,12972036,206 210098663,247023715,12913939,16
210873330,247878472,12966249,275 209563084,246370086,12851834,87 203258419,241174676,12470624,33 212166298,248711777,13004166,32
205613844,242752746,12571475,219 210567846,247747682,12993474,25 212754387,249566006,13098213,59 209659584,246680407,12860185,201
211447456,248059452,12972826,224 203374868,241365748,12438686,317 208982635,246707769,12896269,341 210678526,247466774,12960894,3
215202212,251705210,13242109,619 210729399,247393596,12936721,111 209803852,247329472,12915366,154 209758061,246854189,12909953,264
215817551,251880697,13254495,257 213508741,249881408,13113917,125 207200605,244647167,12737100,21 212634190,249382732,13087116,65
203185189,241376337,12494512,159 209599074,246951903,12884938,58 208658941,245956732,12812284,222 213900522,249992547,13135104,169
213849209,250757602,13156592,127 207988754,245369022,12787147,31 216888990,252965993,13323767,79 211534358,248544874,13030241,114
208524105,246159529,12835879,183 209804603,246383099,12844364,68 208462172,245328815,12776224,64 217219535,252985692,13331679,68
210299312,247219266,12917124,60 212402062,249418112,13089894,50 211604851,248523157,13026377,161 216412640,252829073,13312886,13
211985831,248827692,12996093,77 209023041,246362160,12849032,135 215930916,252069530,13284265,246 209847467,246927253,12890075,34
207542546,245234370,12793112,71 214257616,250895777,13178213,90 209463223,246391027,12881119,632 210442491,247167138,12902748,54
206858240,244151628,12697027,44 209206899,245840098,12806915,19 216805528,252838523,13308822,32 210891853,247698306,12959063,197
206731479,244524309,12723999,142 216884028,252829961,13316170,12 216452282,252462541,13298016,196 208180711,245539788,12787363,209
209513873,246254906,12859135,13 212905996,249783910,13107281,10 212164903,248768171,13063377,28 205406042,243157373,12611911,127
207859090,244945721,12754566,185 211149858,248115946,12981154,143 209340674,246861725,12893171,193 214578990,250836493,13193840,48
213523831,249897784,13110196,184 210779145,247274139,12910541,19 210385798,247239057,12916712,19 204608291,242363151,12547341,22
209772635,246868868,12875327,17 205731861,242944578,12611551,196 210568669,247536820,12927289,142 220232813,255669904,13558845,549
217358470,253387069,13382017,409 209335329,246624697,12864567,87 211830227,248414604,13006115,286 209039491,246262501,12847501,166
213875821,250694497,13176008,141 211053264,248329381,13005412,26 206776304,243940714,12689861,607 209982886,247319116,12918957,168
209192849,246362802,12852901,6 207179835,243916700,12675134,9 213404086,249618613,13100817,258 205197752,242669567,12555972,193
208995646,245653360,12822625,33 214172227,250708632,13160567,289 209352703,246341662,12847626,81 206951488,244468485,12711344,182
210748060,247326727,12941971,405 207555179,245267259,12745588,114 210467893,247202972,12925014,85 209796019,246720918,12872494,58
215951712,252223960,13310211,233 214779865,251726292,13229160,482 217705851,253752836,13416400,31 215206652,251612517,13230518,74
210075310,247542437,12927137,52 211359185,248211323,12985311,116 206114423,243460686,12634133,79 212458379,249420975,13088223,33
211957146,248490231,13021927,37 203718479,241155075,12478563,333 208096384,245312318,12779517,169 212377819,249255716,13074919,15
205736674,243306241,12633733,622 205998771,243306462,12630771,24 222125304,257592621,13629530,71 212948876,249285962,13084953,65
206795752,244349064,12722031,204 207221683,244689113,12724662,48 212953975,249437964,13081604,43 206890494,244509380,12725620,52
212073298,249228594,13061102,138 211401761,247958160,12959037,5 213176958,249874416,13144605,57 213349251,249834803,13099212,31
216185415,252139996,13267639,190 213606226,249808241,13112898,18 220070536,255565560,13502197,82 212657744,249391205,13119215,49
214747988,250832310,13140671,68 212060050,248883531,13040476,18 209760343,246776492,12885103,32 209567584,246296554,12841788,145
213111093,249910802,13116143,104 212605686,248808307,13037850,12 207654794,244946168,12752284,119 206399651,244155157,12700957,167
205895553,243661760,12661075,171 214950732,251260843,13213881,113 208105810,245670913,12781090,9 210864408,247663730,12947378,55
207358664,244616538,12732095,113 213194627,249599415,13097200,852 210629834,247950034,13003560,118 207043635,244731734,12745230,379
210391817,247571263,12959374,423 210779484,247479607,12960298,1 209409771,246717948,12882984,58 215913190,252384691,13279816,220
212809186,249581059,13054822,45 210722788,247761321,12947907,256 217800163,253692265,13395423,285 211214006,247605321,12917794,18
213578375,249936959,13116241,185 210736404,247973632,12969811,31 216012696,252185428,13274398,26 209905975,247084103,12892097,97
210287757,247446180,12919352,23 210692189,247591402,12961992,46 214157316,250560560,13149548,8 209751416,247156712,12905055,85
205495211,242996708,12611784,73 207555562,244930087,12733645,15 213420970,249825905,13094176,488 209815127,247574048,12938497,103
213483507,249777622,13096957,107 209062540,246439015,12840699,383 212768329,249391284,13117586,214 216735946,252533341,13306878,110
207739669,244663291,12743821,133 214479450,251046444,13197951,40 211781425,248574727,13018158,91 207213407,244490818,12706495,106
211080316,247862229,12982677,12 216223786,252154537,13288125,66 213757460,249991474,13117516,366 208692778,245720666,12812931,101
215729518,252171537,13278561,188 211704385,248359742,13019837,12 211129444,247913925,12969087,229 211657568,248431305,13019349,71
212459239,249330256,13101907,93 213549168,250163209,13125100,217 206435438,243657671,12663363,286 208466347,245839146,12805789,5
213775503,250283688,13132557,65 209415970,246609085,12864445,62 206763336,244215247,12681709,63 208959235,246308555,12845672,508
215193508,251563726,13231895,143 208267947,245506606,12791619,294 207676389,245045666,12769775,174 214017546,250536666,13165953,76
216390927,252397180,13310245,76 211116853,247835467,12959381,74 215681394,251512661,13230593,139 213834592,250735377,13165738,297
218545232,254413802,13453179,30 209263597,246659399,12860431,146 209041697,246320184,12865763,46 210516526,247397483,12923956,60
209128273,246321053,12847375,14 219013371,254300905,13416918,121 207084810,244425433,12720825,111 215609585,252045151,13243782,997
198378367,236943594,12153477,417 208406323,245541581,12776738,122 211622225,248353589,13024878,174 216498475,252993488,13363250,238
202766363,240940141,12465924,207 210635321,247713842,12984257,155 218301655,254175965,13438632,129 211749011,249027922,13051457,29
204382223,242391387,12537921,78 210344313,247523507,12940884,57 211569714,248497022,13012441,13 215092303,251437139,13238148,162
209380707,246588713,12874385,38 208059792,245476376,12785316,17 215819642,251857955,13249778,228 208111893,245451327,12782869,110
219447189,255460527,13511502,153 212323410,249034001,13034436,178 205828214,243214390,12642224,75 207439956,244637188,12734481,37
214454171,250757362,13166430,352 210830570,247666962,12931089,103 208795944,245545854,12797900,13 213539329,249721221,13090587,268
213460828,249840596,13098664,66 216781535,252890657,13312433,75 207703281,244950862,12720236,49 212581424,249159359,13055007,156
216949757,252934764,13332495,162 206422566,244269893,12698084,30 212442787,249298387,13086530,193 217598650,253458232,13343373,63
206986535,244325640,12720702,85 207152328,244542410,12719088,85 214851887,251136821,13198432,63 211196996,248269621,13012569,28
212096014,248696951,13000043,68 211452595,248562954,13002268,60 208491667,245560332,12785670,20 207101054,244866361,12729023,103
215450526,252190635,13264023,27 217196371,253439747,13360534,29 215301471,251400157,13230614,284 208559058,245938436,12823344,13
208775605,246022365,12836624,36 208201975,245446828,12798710,36 213439262,249873177,13097298,41 212822470,249407425,13091347,53
206585110,244138905,12677165,52 211058862,247865338,12957879,170 214774264,251087620,13197928,102 211184814,248077281,12972958,61
210432836,247622644,12932968,63 206232416,243373110,12623795,19 211470117,248193195,12989331,611 208916837,246234898,12834187,52
214426890,250936901,13205068,148 211499861,248275921,13002782,223 211083974,248339437,12993186,28 211503744,248426580,12994266,199
212202392,249213583,13047418,266 210019650,246877964,12873594,158 207428589,244986849,12762285,64 210835675,247814172,12952686,7
207732576,245327585,12800031,125 207742445,245062588,12735057,29 209329758,245844075,12812844,78 216395198,252563397,13310900,315
213510126,250186747,13169029,411 211573619,248807306,13021005,154 211194909,247813803,12945067,335 204275110,242307215,12551875,14
208913421,246443573,12864192,78 209297215,246442666,12853314,88 213940110,250048775,13117806,133 211205034,248331910,12993265,217
209555212,246389618,12884679,71 208140503,245306410,12784342,49 218016472,254148000,13443282,120 214145852,250880171,13208304,136
209316234,246577603,12879958,81 212727738,249345136,13045718,28 211276099,248497124,13000678,119 212699687,249032394,13056893,134
205786268,243772336,12650333,80 218447454,254031230,13406995,161 204744289,242527898,12578609,204 212571143,249113105,13023649,272
210567777,247270725,12907476,133 202786927,241592342,12486961,9 208226595,245274166,12748438,3 215506125,251338552,13199108,165
212309125,248699269,13022930,354 210116498,246780189,12911783,165 206801615,244509602,12710930,116 205545354,243364237,12645983,6
211880440,248880225,13029449,46 207818124,245219508,12748250,40 222963466,257617804,13689013,97 212499639,249291303,13067693,108
215071866,251065843,13198744,137 215669045,252492742,13342116,57 212529031,249299488,13081216,88 210255703,246987897,12898319,110
215145186,251210124,13217874,40 212634183,249476351,13067522,165 209482128,247010426,12928983,132 208140352,245471404,12813323,47
207696449,245103628,12757236,8 209673509,246648317,12892940,20 212705467,249642525,13100791,343 211352562,248124628,12966665,57
209287873,246272028,12833049,149 215379220,251556099,13239714,270 210187254,247430920,12935083,27 212045015,248801734,13023944,16
200801463,238729075,12315853,50 207436852,244982968,12781025,166 212598952,248997773,13028596,22 213740609,250413736,13151245,244
207448659,244832446,12752009,11 215154010,251773151,13215458,147 218173414,253996092,13434827,265 207833874,245298671,12778246,139
209907814,246787382,12886729,149 206851547,244116487,12718860,24 207290827,244708173,12749018,149 208814511,246092836,12857464,57
213678420,250181858,13143320,67 213763983,250186081,13140232,16 209187998,245860745,12828496,26 212763263,249209410,13066082,113
205357194,242631813,12614611,22 210262630,247626414,12924616,52 205284462,242803346,12613997,121 218291814,254362473,13444933,9
210720104,248027361,12971686,190 210376656,247801321,12961822,154 204393312,242370985,12551739,125 212829708,249530177,13096672,47
216208836,252511511,13299033,13 213647851,250309736,13136985,22 210526477,247397974,12921568,571 211079527,248112366,12965958,243
207329415,244737217,12737767,24 217464476,253184325,13378375,65 212001416,248855671,13035260,58 214009749,250882417,13181304,74
212678189,249533852,13091458,132 213234601,249331653,13069548,30 207378328,244693508,12700474,76 206516028,243690038,12668076,23
203063091,240901497,12479094,627 208926130,246073704,12861168,747 216971218,253178696,13347984,269 202702136,240999168,12465134,95
212817108,249523521,13099360,50 211499256,248304129,12991071,236 214179969,250479872,13179834,76 209011029,246513308,12845324,70
215816940,252436712,13260465,90 210396039,247162856,12923452,95 217168654,253064357,13341381,158 206574424,244601608,12739243,47
207716930,245192332,12790428,162 216064667,252036416,13265915,279 210899778,247959018,12995840,141 204695868,242443927,12582338,82
209811330,246828801,12902783,114 212785470,249203591,13065929,99 209903421,246964014,12866407,190 212956713,249229069,13055486,108
215971103,252086360,13264915,84 213354413,249567880,13095272,53 214169172,250366329,13148406,364 204651377,242301123,12566743,49
206064816,243680046,12670954,75 218125881,253939726,13423581,221 216503196,252499818,13303425,138 205672296,243100130,12616495,160
211102476,247563850,12940637,6 217023144,253765136,13382180,37 206637901,244325475,12699282,3 207948525,245232723,12791428,41
213468588,249563783,13065458,27 201410058,239810332,12401242,208 214926813,251272176,13209824,112 206436432,243930279,12685214,61
214759046,251070539,13207603,74 218493600,254509327,13472366,90 210763174,248071739,12971925,23 209841008,246713659,12873301,157
203861916,241824190,12538416,37 208555618,245734220,12803490,199 214254814,250177894,13141153,32 211571460,248209848,12983004,73
207248827,244737564,12718140,120 207993672,245414581,12803239,454 207076504,244389826,12698832,58 206142182,243719534,12660599,32
204028880,241746893,12538396,160 209758592,246906214,12898751,20 212555145,249581750,13077434,8 216108107,252216457,13264733,792
211264101,248104052,12938331,73 210350229,247116220,12937873,100 213974713,250526871,13134637,234 220678596,256563701,13577927,29
206575618,244147904,12709235,95 209876498,246546163,12881295,64 210244348,246802915,12848563,5 210264078,247311771,12927450,308
205092178,243011915,12624529,54 214177493,250800094,13181179,132 214166949,250596342,13138391,49 208973624,246352817,12873049,11
213760990,250104989,13136681,27 208535965,246039766,12843443,27 219771283,254805712,13492534,139 213172444,249876086,13112494,30
218797133,254971489,13493790,243 214331547,250271339,13165482,87 204794787,242728711,12604308,37 213935597,250322750,13141632,171
209946648,246705268,12899984,106 215179629,251282417,13210076,44 212343671,249021397,13008882,126 209853899,246748433,12898992,120
208049727,245396969,12798386,48 216785642,253052665,13356316,35 205745786,243364105,12627940,170 205945956,243545099,12666283,179
205376741,243139247,12610428,348 204110151,242455285,12579316,259 214506108,250891471,13163391,147 211428544,248173972,12994168,124
208202946,245292212,12765574,69 207414520,245059213,12797991,117 206143072,243775082,12650241,133 211676669,247943142,12967360,216
208675985,246095623,12812058,74 210508506,247013725,12894674,484 211506631,247756806,12947351,645 208919314,246374796,12860830,33
212747678,249522796,13093492,105 209453725,246112611,12838565,27 212066565,249108880,13064512,17 217512429,253779615,13374790,174
214185070,250370351,13167565,57 206944203,244544468,12697009,16 207156800,244967629,12774731,67 212905772,249438830,13071143,120
210211878,247121753,12894860,162 209016284,246204779,12832037,185 217173644,253583581,13383609,117 212126081,248669670,13017784,117
211649468,248337888,12995799,413 214479849,250838998,13182471,169 214948405,250849206,13215405,371 211890181,248954884,13040060,208
212237280,249089428,13065739,17 206020116,243409941,12631070,119 209755865,247341624,12917264,78 219811294,255782446,13544813,25
208447832,246130482,12824970,98 216897780,252443637,13271620,101 210678307,247487067,12933261,71 207198350,244796693,12732937,178
207739332,245520792,12763772,287 212433002,249169779,13072379,289 209343508,246398810,12851461,57 208029708,245393053,12768361,22
216206809,252294964,13247666,16 212286799,248957479,13043916,129 209845027,247053649,12883636,136 210794419,247591294,12977771,79
208787373,246245118,12823059,127 206352166,243956109,12667769,33 211242062,248352313,13023634,62 212918798,249811142,13101315,19
207489871,244927753,12738697,35 208007667,245486153,12789495,19 216055435,252736368,13326107,115 214300282,250610352,13149404,91
206857261,244402617,12709432,96 210922787,247633308,12975806,9 211449227,248445528,13014066,25 210592793,247338916,12930327,268
213074380,249893096,13112901,54 213952368,250242235,13130078,261 213472419,250168532,13154607,89 206084187,243323136,12625661,157
211147709,247739434,12946967,43 217526833,253287840,13375546,90 211104335,247945329,12983041,79 210324419,247097799,12904246,138
211150565,247791809,12955394,327 213791828,250361412,13144222,954 208530214,245988399,12817783,30 205048615,242498000,12599981,19
212427963,248694100,13019740,154 206772154,244205639,12684978,202 210975974,248008500,12987038,139 207832276,245420649,12769410,171
206901532,244631394,12696754,61 204628892,242535707,12582415,117 205455766,243436418,12650439,193 211853846,248471164,13004555,175
209620424,246807320,12879984,53 216685870,253036797,13324059,38 207768396,245063824,12786963,68 208739919,246420530,12853673,205
211109618,248031961,12965194,30 212197334,249150404,13067898,365 208998078,245863161,12804490,179 212277225,249100253,13074277,105
206746564,243923161,12662107,19 207708733,245492791,12803095,416 209505948,246608022,12873657,119 206853394,244256724,12682545,18
211834884,248711968,13016721,49 214997349,251314224,13223161,733 210950896,248327936,13000478,299 215726028,251774566,13271162,305
213875403,250264488,13132604,28 217880964,253547878,13396889,65 211943020,248607199,13021780,9 206531043,243803022,12673120,13
209836634,246881801,12914397,101 206726191,243777638,12668128,240 210266613,247276483,12925449,176 210580530,247598817,12942046,79
209706278,246678877,12857191,116 214706965,250958431,13172801,19 208672126,245786814,12818789,11 212542719,249666319,13066069,83
213083593,249435503,13079131,175 208992236,246134362,12827367,288 209114034,246548406,12859008,33 213666380,249896847,13126579,10
215764173,252203409,13268522,111 204298751,242022219,12554466,45 212519672,248962323,13037337,27 209841828,246506876,12882320,178
208017283,245405226,12807065,88 204268980,241679447,12503393,197 221518817,256990032,13639729,409 210603248,247214260,12897099,95
210318912,247137390,12909385,30 211104313,248464746,13014355,92 207372802,244968673,12735781,173 213606950,249906910,13119361,88
210135499,247150973,12913144,16 204876909,242980459,12597986,147 210809719,247950167,12952402,38 210224698,246838710,12877733,34
214020829,250843934,13211988,81 212068180,248775544,13032178,41 209831562,246883931,12894910,319 207541037,244881436,12751045,303
204682979,242480309,12563790,87 208837533,246121088,12852326,76 211035869,247844602,12944305,180 205960792,242660098,12598491,34
209034555,246198343,12842199,54 217644926,253706213,13391815,9 206679674,244547702,12701992,41 208516197,245696939,12793260,121
206799733,244225280,12700590,235 211678818,248616435,13000022,6 209150199,246524618,12883284,93 206405032,244081284,12675385,212
216563507,252806536,13355788,112 214720834,250631448,13174126,230 214969452,251032049,13184901,32 218570374,254867074,13499287,19
211416904,248518461,13008152,558 210694208,247527186,12940303,126 210381626,247118878,12923693,29 211245778,248118002,13013784,83
208475390,245449167,12790313,331 207215205,244688331,12754756,50 210921525,247772449,12951118,210 215799744,251717752,13262124,59
201810962,240044664,12402063,241 218138029,253857865,13412061,73 215038157,251331748,13239476,186 214364762,250452564,13156243,399
210624177,247824571,12974885,129 208891526,245991810,12840642,38 208266980,245627137,12818254,661 214594014,250987548,13179423,216
213797308,250406925,13119958,192 210903447,247576200,12926978,192 208807417,246613164,12822785,35 214399672,250461169,13153177,296
202588648,240625026,12440964,43 212501441,249046276,13044219,93 209162707,246085655,12819301,35 206338555,243750079,12684268,152
211434775,247740838,12948802,117 210483487,247733796,12980661,214 213024387,249119264,13050138,323 207748276,244955761,12761616,255
216512615,252417482,13302641,75 209265274,246432908,12867374,92 206396004,244321407,12681839,131 212905050,249007644,13047205,35
211067657,247778235,12950712,51 206372220,244027924,12689866,68 214821086,250933517,13175445,200 212637230,248945998,13027678,12
215926713,252093709,13258840,105 210439277,247369771,12952384,79 202149046,240700740,12459779,186 204959508,242298244,12543046,334
205983453,243522375,12629879,37 209837194,246679208,12894383,6 216022094,251932351,13248359,4 207560858,245277316,12780961,145
207506263,244939606,12766700,244 211988124,249198242,13068212,13 215982423,252399492,13306663,52 216293839,252824225,13333385,121
207467425,245143661,12788377,106 209414002,246430537,12860164,232 216239334,252298791,13297560,104 209696052,246669070,12891043,35
210392967,247447740,12914782,124 211417843,248724171,13032777,14 211970902,248613045,13054837,48 215236897,251585756,13261044,454
217205837,253193592,13360790,93 212621845,249119398,13050373,323 212875757,249358099,13074647,124 210367970,247043274,12916677,11
217628599,253794819,13380761,46 209104705,246719809,12912068,153 213179746,250185961,13109923,10 215227226,251519030,13236878,42
207881416,245346019,12782453,108 213188628,249977023,13115957,35 206081346,243360224,12652489,55 202380317,240699174,12459506,115
210671542,247851143,12969689,124 204934217,242818699,12598124,77 207148006,244371162,12681199,312 212132345,248725937,13025519,347
209401113,246480843,12872662,343 213985214,250350176,13157503,297 206885903,244150591,12695190,48 208458533,245995824,12838010,289
209903723,246832817,12898514,206 213594764,249873291,13109490,153 210286833,247664608,12937981,13 215284533,251421582,13226569,3
212507643,249346021,13057292,58 208182543,245573370,12813135,180 213268367,249774482,13094575,36 209788432,246917862,12889367,10
216084233,252377430,13302981,454 206682105,243869164,12659827,217 214971916,251248884,13204627,21 206882358,243925827,12655889,170
211327084,248234509,12976623,70 218238030,254359745,13427863,108 210903052,247682075,12946444,153 218515298,254053672,13420792,259
215001082,251298635,13222135,43 210130619,247162393,12903581,183 214906215,251726696,13225873,11 213453555,250026972,13108228,35
215890242,252167438,13289201,8 209470770,246462285,12847828,210 212244664,249053394,13050179,115 212780051,249567725,13113807,283
210361434,247111070,12909432,32 211169906,248415406,12997765,93 209111485,246179240,12833404,146 213935449,249985322,13112059,100
212133793,248371381,13020180,91 218530452,254354075,13453551,91 204166269,241771665,12508548,195 214244943,250851283,13182342,43
212682258,249390623,13089172,81 203526737,241232319,12485522,159 216827763,253145269,13367207,150 211336350,247841187,12968531,92
207805985,245001743,12779053,252 214238031,250590002,13164917,10 210842923,247530305,12942510,63 210821170,247832898,12942187,164
211865030,248799371,13077010,29 211178393,247830574,12922537,22 211623220,248398697,12993217,137 207210761,244484985,12726895,18
207776649,244928041,12753447,21 213108956,250001308,13147529,186 215574615,251764866,13263896,49 209511088,246444419,12859426,57
215740268,252171554,13302295,92 209328633,246648857,12890751,320 210987433,248325686,12994076,32 206304698,243517552,12670573,32
208821339,245703875,12832366,7 211786864,248568155,13019720,178 206894497,244182413,12690627,87 211842901,248603763,13036986,127
216240288,252570831,13333776,344 212532142,248857090,13028576,34 203748738,240945065,12485197,16 213342676,249565349,13080772,12
212851592,249351128,13056356,10 207894889,245018762,12735105,65 212182761,248884891,13061844,9 208316122,245779572,12823825,13
210003234,246931676,12910149,141 207021869,244455365,12711707,101 217929290,253628230,13373780,93 212176550,248488392,13030565,10
216200580,252248619,13288814,153 213484972,250027712,13146199,24 209038620,246556047,12908614,151 210812401,247888760,12959865,227
209117318,246090950,12823745,117 218967477,254646990,13467296,25 211037430,247779338,12947670,207 215443264,251733250,13246532,36
208792128,245516956,12788800,12 210063593,247483792,12917022,71 207966992,245051697,12753808,167 212722075,249970690,13105641,177
207634923,245398563,12778993,87 208899309,246293991,12852052,272 210278451,247026063,12909512,347 208840349,246329677,12886701,99
208025415,245519743,12789995,76 200140684,238764153,12300821,367 216079402,252172241,13256372,63 206584940,243571967,12652735,16
211840613,248483551,13025696,17 208741195,246261758,12846729,86 205368281,242521535,12567193,311 214325159,250899613,13191335,131
210988649,247559209,12949479,629 216530569,252712703,13330335,300 208867817,246245280,12852178,99 215085493,251620976,13251655,22
214130158,250725823,13184495,386 208393707,245659654,12809251,237 211804101,248629523,13022539,127 214163791,250710159,13162447,50
210773245,248016833,12976142,49 213480270,249757783,13111404,185 207586966,245104423,12790192,212 210733506,247465144,12927837,78
209923166,247194313,12907476,167 210993652,248075738,12991996,93 212287638,248994840,13056821,71 211491389,248251045,12969679,681
211072047,247586356,12946337,42 205472922,243199797,12611564,153 208227856,245770095,12827340,77 211484649,247913682,12972350,42
208325487,245347245,12793338,465 211823898,248379174,13017399,26 212942265,249765464,13097876,30 208819053,246131952,12851308,237
208051384,245361346,12795562,43 211972746,248827054,13037788,19 204925591,242674090,12579145,10 215561590,251729877,13240292,31
209006561,245870473,12815192,171 201126536,239495667,12352526,88 213345963,250082056,13109627,224 216833372,253042762,13339531,136
204106742,241766138,12541130,636 210701607,247365002,12947398,83 208058642,245642014,12829180,167 207130626,244311205,12725084,61
210462241,247605532,12934093,166 211269001,248135300,12983764,176 210764829,247450578,12924214,77 210141984,247626772,12948570,55
211471591,247832214,12957352,490 211346968,248479826,13011683,75 208427165,245721196,12812081,25 206259424,243831744,12637892,21
208457271,245644086,12805446,27 211796882,248651682,13047515,346 208720121,245749990,12817008,262 209406898,246261829,12860646,9
211742070,248728413,13023410,104 214159721,250688518,13159822,16 211147112,248053747,12967134,54 217342502,252971035,13329765,73
218168534,254090630,13417152,89 213168687,249809029,13100928,95 219155038,255149976,13471079,139 210687283,247964691,12969343,299
213823333,249941582,13105206,33 217017921,253455015,13368722,161 212171062,248939200,13038673,90 211661456,248288627,12982406,242
214123281,250415300,13153330,57 218862800,254554115,13461139,23 217299725,252634967,13282075,7 216830794,252531733,13308551,412
212925898,249285642,13054718,155 211296700,248276733,12995516,192 202507894,240627557,12431273,59 210731898,247859939,12952604,106
209244687,246439830,12853055,152 211928028,248165773,13004657,26 214745334,250986257,13199051,153 207901738,245207390,12764261,143
214436067,250793554,13171872,77 216476448,252813626,13313368,199 208383313,245596530,12808249,197 207750852,244659814,12742920,38
212693822,248981595,13060980,43 211668220,248335156,12988634,17 213259121,249965701,13120927,20 211694223,248499595,13021124,79
214240421,250436881,13167267,31 215864984,251741778,13220093,180 211293282,247844106,12964788,82 213666926,250207050,13140327,73
215526391,251846326,13264538,144 213189619,249451429,13073982,49 209688456,246676657,12868480,96 207682844,245006630,12765759,141
210645347,247265342,12918651,223 211797831,248829062,13035555,195 213329834,249960672,13110024,110 207449897,245316575,12754113,650
207546241,245355515,12761325,31 211397764,248077344,12998267,198 213429949,249931151,13097865,397 213221068,249588408,13078285,66
211991453,248639350,13022901,37 211440545,248377303,13021588,102 211213358,248252915,12996161,55 210311774,247319214,12912038,14
211878959,248713112,13014693,236 210973820,248360854,13008877,105 216341528,252778236,13294404,88 208500242,245521651,12781860,50
208909604,245606523,12811003,12 207612471,245069314,12748651,303 208693987,245729272,12813748,254 206828235,244344364,12721800,60
211109094,247727343,12984669,84 212463471,248798009,13019804,209 210470203,247492770,12924100,118 214146642,251012048,13193972,49
211316105,248340126,12980505,229 203639302,241487222,12485395,119 214237820,250586308,13172580,84 208506115,246099351,12840977,72
211082463,247839244,12941841,208 217843590,253560654,13401352,44 211070739,247709286,12933188,33 209804678,247259271,12935781,248
208728807,246133217,12851714,61 215918869,252280983,13296325,12 219734841,255176765,13485305,211 211482153,248566719,12997649,26
211646460,248270749,13041743,135 215120318,251344868,13227291,159 216127970,252296611,13278738,119 215150126,251853628,13266623,119
209953558,246642898,12847299,2 211041337,247848204,12986730,56 213887907,250434706,13162298,55 210838635,247743454,12917398,29
207313946,244661103,12723270,161 215475326,251691590,13238314,52 213412977,249388147,13059332,318 215773992,252135204,13280560,6
208987732,245936727,12832669,24 210652914,247376246,12914743,251 218028422,254253632,13440103,67 210125389,247355541,12955435,373
209540252,246672211,12856192,140 207702671,245013186,12729712,40 210544283,247531275,12934152,184 210644326,247915868,12929485,93
204987162,242611833,12589742,96 212770607,249225491,13071364,98 209492452,246546943,12848620,149 219455907,254691395,13429260,48
211268977,248163814,12982583,196 211839742,248503741,13000012,95 213942990,250190709,13134010,99 205873974,243412279,12645626,58
202043129,240274297,12429306,298 211946270,248753169,13037395,62 207262771,244912973,12747787,123 205775972,243335519,12644843,368
210015961,247002608,12877063,43 209080037,246129517,12808454,57 207772332,245096690,12747535,240 215554951,251869938,13246376,596
214396316,251244408,13225386,13 211021002,247602907,12945046,40 209441886,246366926,12862295,122 214076476,250242711,13166949,21
209043228,246606967,12871073,362 209910190,247205504,12932228,404 212072701,248657668,13050865,93 203719272,241823345,12519145,62
213180733,249598959,13083697,122 208909226,246278345,12852209,87 210612469,247643257,12942974,53 221257492,256822037,13610939,40
207803450,245261566,12789814,167 210512921,247392201,12934522,12 206023800,243706763,12669322,80 210784883,247343948,12903710,120
210323195,247452181,12945920,21 210119500,246996221,12912675,178 209395852,246493505,12862921,106 207130970,244476236,12732877,111
215124604,251434985,13214186,70 212746086,249516353,13090367,42 210055296,246965406,12912356,55 215801913,252255505,13295233,447
210254359,247174068,12930105,24 214558135,250401542,13175761,88 211056995,247945787,12986587,565 207700385,245112790,12744307,172
208145382,245537672,12797317,7 214700096,251480042,13243482,40 212790974,249392504,13072562,321 208943914,245846312,12818912,16
207323429,245185776,12746199,59 211361244,248618408,13021980,341 213885118,250182462,13130544,134 203661822,241720410,12505859,33
217317592,253494877,13391025,73 201534383,239597679,12367148,40 212537167,248800655,13036299,8 206854525,244552784,12719623,19
211387416,248097221,12979890,42 210848490,248058790,12986275,80 206342827,243560445,12619829,148 217274169,253179202,13334994,10
204212301,242029601,12541697,52 206407971,244221809,12700417,349 215245059,251316931,13223932,43 210438850,247448012,12950394,38
213214907,249881861,13125868,448 206853100,244661379,12747485,35 208849724,246167810,12839028,58 214107682,250184216,13119702,350
217603179,253306439,13391336,128 212931632,249448155,13073764,202 215012821,251470596,13217591,58 207741967,245186396,12796650,227
213464336,249899163,13118652,74 207321817,244877734,12761857,53 217612233,253195540,13368465,389 209792464,246838982,12892972,9
212338608,248706429,13008360,127 209225775,246727574,12875917,49 212882443,249586779,13100774,140 216930767,252921357,13341711,236
206102164,243848396,12690714,4 208688189,245997650,12838658,62 208479961,245889964,12833194,280 207185831,244742206,12742615,45
213849068,250228695,13139054,69 213088818,249352464,13040119,15 212446635,249220333,13095486,415 211378183,248299326,12993749,105
208686893,245697486,12802896,76 212498721,249136345,13061664,6 208131095,244908775,12772713,526 214361826,250749987,13195497,33
213056562,249542351,13078897,29 213677080,250202091,13135751,67 211280444,248238632,13001247,146 208586249,245449843,12793386,50
214957749,251417834,13207476,290 212431127,248668358,13043226,192 216171314,252379392,13291238,40 210516526,247763800,12970097,850
205965871,243791166,12681792,35 215036507,251295951,13241473,149 212111839,249054190,13058950,251 213679567,250304043,13183447,404
209210537,246603814,12879044,60 219516460,254941763,13482761,118 215700111,252130281,13271904,104 212208348,249203988,13051361,78
214630400,251303656,13205389,61 206455771,243904458,12682298,76 209550384,246713389,12882497,398 202564003,239991665,12420423,156
211888135,248636226,13010291,19 208506637,246040942,12852891,61 209068817,246512122,12842236,11 208218227,245183016,12754106,13
208996245,245741717,12803986,83 214842541,251094252,13189338,594 216790615,252802129,13320571,375 214618366,251076194,13182170,35
209259390,246244608,12883190,1484 207390642,244408269,12735124,245 215063753,251286949,13219872,198 207448375,244584140,12738299,63
211258923,248265352,13000579,52 217248264,253359805,13366475,118 207828076,245334649,12765300,297 208698649,246032027,12865108,125
205993344,243425544,12641737,106 216281438,252229754,13281389,16 211639496,248503265,13010342,65 207239598,244549821,12713650,30
212066024,248709485,13007214,3 215359711,251500576,13197980,78 215826886,252233740,13269368,40 205125117,242820739,12595631,8
211174957,248092739,12987721,200 208470388,245640001,12785476,40 215218389,251834618,13271481,32 214387030,250451670,13129510,99
208142115,245891691,12814565,36 210655834,247870310,12972312,332 209543508,246534372,12857744,181 204422841,242040962,12534681,175
212989279,249793579,13097058,156 213602215,250160825,13139396,186 208895450,246248746,12863154,278 213394105,249981438,13137963,104
207207529,244523038,12717694,24 205797832,243449926,12674647,12 210348131,247630199,12940321,42 209841402,246531268,12895190,193
214460870,251007487,13205458,142 212270141,248713891,13039423,5 213943048,250343111,13119002,101 210569648,247025922,12928060,161
211310831,247892492,12974574,206 212288763,248566154,13024379,179 209700118,246669575,12880154,57 209862162,246939390,12893511,87
210098422,247351377,12951865,391 212152420,248724100,13036449,191 213245179,249783389,13112788,23 214052016,250644242,13128113,12
202283269,240112390,12383096,112 213848967,250389195,13136900,42 216012994,251979121,13273275,17 216770934,253007869,13324272,239
215755637,251991632,13241567,74 209883725,246943037,12902222,28 207642447,245021652,12765216,28 213906903,251000512,13207116,327
207836080,244770572,12723864,15 217988568,254384403,13464046,589 215585403,251988762,13240360,54 204783061,242755098,12580925,82
210163098,247380761,12913271,138 212388470,248956690,13058640,82 209575733,246421380,12867711,410 221200276,257086857,13620886,193
214785481,251120290,13197081,74 210861725,247755524,12950237,247 208384301,245508931,12790942,206 210846620,247542932,12922305,54
207177788,244618934,12737550,74 213485194,249833491,13106122,45 207817026,245282909,12806798,267 209574484,246898618,12894398,57
211348816,248417455,12971852,64 212263806,248796427,13014193,224 210050833,247145199,12927562,19 212091536,248653717,13025818,134
206008885,243287508,12628655,139 211125388,247791229,12933122,225 209670571,246884420,12890126,7 212700994,249046418,13061714,69
212195374,248690351,13026014,22 214872065,250795622,13189393,113 208564085,245605995,12794257,64 211280344,247877090,12970364,111
212416198,248780722,13022040,36 213879733,250369067,13180014,51 201887532,239712177,12369782,61 212216727,249093041,13056139,83
217018294,252948040,13314778,6 204677952,242551604,12609548,67 218761453,254832089,13470518,399 211835399,248612036,13039673,82
210476569,247598752,12981874,165 207877254,245136989,12748111,51 210424736,247839323,12964936,143 208782372,245761732,12790442,12
212550427,248996109,13073332,446 204127745,242020780,12560619,43 217901344,254360061,13436440,278 209310142,246785622,12849412,75
212949467,249309404,13058042,51 208489969,246030814,12841763,327 207654368,244931581,12759333,14 209100065,246598874,12892119,43
211925340,248793376,13010303,68 204570081,242533646,12582513,101 209591282,246981671,12904539,59 219747253,255309334,13505707,72
208579826,245986296,12796113,26 210667326,247605732,12952045,75 213181815,249918357,13112755,66 207298057,244710416,12707220,15
210374972,247279394,12926918,36 208739571,245798255,12822467,6 207515398,244868906,12750190,32 206501594,243883881,12675380,78
214040434,250543364,13155294,92 214646391,251263755,13227677,21 206753915,244085387,12690432,124 213924841,250732215,13147160,406
209177916,246637208,12864925,203 210107330,247177234,12922526,53 213324538,250286491,13139386,140 209725023,246557814,12882373,15
218000299,254205687,13427082,344 214257318,250213125,13132551,190 210124957,246887595,12860319,133 210585756,247641614,12945645,31
216316683,252837178,13313359,47 216242111,252518171,13290457,41 210591517,247411297,12932597,121 213961587,250609479,13181989,86
213028774,249983773,13112976,163 216329788,252563170,13301410,30 212124683,249311136,13075419,10 203687567,241495455,12488244,81
210088850,247387352,12922745,61 217483616,253526992,13381582,3 214655831,251016942,13187223,174 208152758,244999480,12736985,20
217383497,253241070,13338227,126 208981089,245774671,12810454,55 212547235,249343127,13058524,55 211570266,248224780,13014932,94
218900760,254836078,13496235,200 214736829,250918059,13177374,38 208296142,245515566,12799234,147 208692166,246078781,12833299,44
212717230,248966105,13025044,85 212590807,249317697,13087300,322 214387489,250829025,13199385,27 209222994,246612369,12866708,115
208911464,246200376,12847831,397 214645923,251341073,13226734,26 207159796,244517110,12695458,105 214799753,251600738,13233683,13
210077440,246822482,12866682,44 206747045,244215649,12719270,36 207315132,244776548,12727505,164 213137615,250072822,13127422,105
218057825,253933522,13420326,55 213046663,250067084,13080574,345 212146044,248767761,13033967,153 205891505,243539756,12640349,47
213346109,249838650,13099733,33 209145350,246094042,12851272,1 214936450,251358484,13250616,69 208715001,245707983,12789178,226
210010607,247018020,12928400,52 211113556,248201423,13001720,318 211935439,248584661,13004818,19 210147824,247603465,12943685,379
208182297,245806547,12836634,178 215650506,251753679,13252505,34 207217964,244544652,12705805,55 214941417,250937542,13184011,90
208155965,245130532,12784142,316 213747485,250284393,13146995,643 215725945,251833239,13280212,220 214485844,250960609,13173075,310
214903329,251203093,13207371,122 214113432,251069658,13194941,187 211964807,248769493,13033233,88 209097574,245945721,12852616,70
217498426,253575358,13360940,39 210423766,247738170,12945729,23 209343684,246881572,12879658,124 213913520,250394882,13149263,66
203713254,241460394,12493473,60 211591276,248331604,12978788,84 210756535,247787130,12951813,76 207229072,245001615,12760740,80
213275691,249823262,13099599,154 209720920,246877485,12892506,248 209344477,245978204,12817645,97 203108397,241320087,12499863,31
212299589,249333624,13075449,127 205437684,243001050,12615016,238 205731183,243586306,12638937,34 207730325,244584190,12742739,124
209882279,247032362,12893125,132 202344314,240544760,12429897,41 214071221,250908063,13184972,332 215993751,252316419,13283386,199
212702431,249693527,13103795,171 207175942,244556673,12748530,547 212704332,249563220,13096709,45 205145624,242964473,12616886,74
209216453,246001698,12844103,69 212525522,248725292,13022095,78 209223501,246141103,12848077,157 205391497,242720956,12593654,96
217295962,253204663,13362418,89 212937519,249674009,13110131,272 211796381,248357960,13018617,17 209557704,246879539,12877794,21
210588286,247561006,12962864,318 210927625,247889750,12937692,86 215002573,251465190,13261559,49 206120051,243665725,12653902,251
205486734,243125165,12634669,27 209411479,246362851,12895356,809 216249575,252009250,13267014,49 208982376,246430273,12874234,9
206298709,243787797,12656612,46 211656458,248281401,13011281,31 207295629,244847099,12729457,103 204342037,241966305,12533210,27
216093052,252439427,13280652,100 216231543,252546309,13298716,28 216469899,252464798,13297122,23 211992668,248826145,13022362,10
212933380,249762053,13108036,70 211790067,248506560,12994815,22 212195352,248844045,13028531,55 212341300,249010946,13038487,31
215772510,251801124,13232668,104 214417397,250749966,13176972,183 207678087,244984330,12757843,101 218850946,254663948,13445720,196
206384973,243471823,12621425,25 211025214,247588014,12941441,141 210981772,248133363,12960546,141 207349344,244374821,12704980,333
213560856,250498402,13150329,170 214325475,250822529,13184312,36 212069694,249083690,13056177,42 214371326,250526063,13143765,165
213403658,249624271,13098763,75 207749705,245690988,12817156,20 212465890,248860443,13042193,147 205114769,242924209,12604037,17
224705233,259923957,13821528,42 208334948,245781382,12802456,7 212779511,249416885,13085979,157 206109506,243904874,12667798,27
215864182,252131947,13276321,17 215466476,251420708,13209884,45 210125372,247023911,12907126,229 211704270,248581403,13032249,117
208845721,245750364,12809833,58 214965725,251271290,13191441,49 212261103,248839549,13019307,49 210817741,247488817,12941861,20
211050183,247750354,12961559,472 211157916,248255836,12998999,12 218062246,254009798,13418817,384 207156763,244954039,12731981,153
208718612,245805408,12822105,91 213572212,249905189,13108747,306 212234686,249236714,13072722,115 213420697,250103216,13132091,88
208669700,245825921,12822662,14 210639500,247771503,12953657,62 207878969,245455763,12773892,106 217101618,252967826,13341976,14
221335618,256607747,13573048,63 210728420,247908602,13000154,117 218007229,253776152,13405594,14 211262402,247894337,12965031,91
219103791,255210059,13511343,63 207323795,244896340,12729014,195 208749340,246159687,12852857,12 205740129,243733139,12647270,208
213711792,250210689,13151412,245 210196904,246846679,12885306,193 208134795,245502859,12780938,21 208826644,246269793,12863600,99
217527008,253544186,13377895,29 214020864,250488872,13147946,140 210806472,247860214,12951296,257 207791285,245081099,12754052,138
214733047,250846775,13204894,138 222501429,257855314,13682776,32 205665266,243698254,12674277,30 216030692,252265252,13297087,147
211992413,248782449,13050515,324 213329126,250105784,13132616,32 209933698,247399570,12949255,22 211870419,248325188,13014870,126
210218053,246805252,12913409,15 207083089,244348950,12724554,353 213410949,249693583,13082415,73 209779240,246809561,12879755,304
213870625,250505909,13134859,40 210821219,246922037,12886878,240 219318855,255261854,13497518,54 208094794,245289313,12749649,26
208419214,245976664,12845665,79 207268339,244905019,12729539,203 214361729,250884544,13184190,370 214538854,251144029,13210145,342
213208930,249816328,13128828,240 208963694,245890181,12802875,83 215816767,251682483,13241367,125 206138121,243800932,12666854,194
215032117,251081790,13170882,4 211143996,248186241,12996679,134 215654948,251551834,13228045,141 214928260,251046258,13197293,78
210324875,247096521,12906256,105 207346216,244892902,12758921,279 219474401,255348844,13500702,141 208151742,245257233,12759944,40
214441286,250648105,13138089,116 203503700,241702622,12512634,6 209588820,246597723,12891159,97 206517678,243815094,12675744,335
209555945,246735517,12856549,60 211314759,248051398,12982341,209 215245304,251389560,13217157,61 214077049,250590122,13156348,85
210843286,248118501,12979922,68 210159269,247563795,12907913,65 210347158,247778242,12968578,94 209446810,246897854,12878505,33
216601752,252563853,13328560,85 206488911,243822649,12688183,158 212057593,249102722,13020644,220 208330680,245227556,12781568,56
211512700,247985557,12993420,89 211472118,248495937,13025716,72 204935561,242637593,12576747,138 215856659,251999305,13256548,326
204731725,242510544,12569000,269 208872357,246528043,12848435,287 212257492,249216453,13062571,411 206071668,244077103,12709497,165
221495727,257026477,13640540,74 211040654,247793568,12938669,25 217804544,253692701,13385033,36 208201596,245410860,12787976,45
```

---

## Appendix E.2: Independent 2,048-Window x 16-Claw `F8` Entry & Distinct-Key Sums (`9,220,001..9,222,048`)

Exact generator specification (16 evenly spaced claw indices `[0, 192, 384, ..., 2880]` per window; 100% 6,291,456-claw FIB-sequence parity verified under `walk_engine_v7`):
```python
CLAW_IDXS = [192 * j for j in range(16)]  # [0, 192, 384, ..., 2880]
for sd in range(9220001, 9222049):
    rng = random.Random(sd)
    # Run Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), screen=1, wmax=WMAX_CAP, dm=Mach())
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

Run `python3 agg_v7.py proof.md` to verify all four attached block SHA-256 digests and recompute every 28-way Bonferroni bound (`ibeta` Student-t + Clopper-Pearson) and every integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes every 28-way Bonferroni bound and ledger integer from proof.md!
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
    # Exact one-sided Student-t quantile at alpha = 0.01/28 = 1/2800 (two-sided 1/1400)
    lo, hi = 2.0, 12.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df, 0.5, df / (df + mid * mid)) > 1.0 / 1400.0: lo = mid
        else: hi = mid
    return D(str(hi))

# 1. Held-out 4,096 windows directly under selection-frozen WMAX_CAP (gate = 3,072) -> 5 bounds (R_LB + 4 MU)
WMAX = [235000000, 275000000, 15000000, 4000]
h_raw = block("holdout-4096-4c", "ec356d42a39b486593721054dff472c12f856f547aa8e008d9cb891e9ff0495b")
h_rows = [[int(x) for x in tok.split(",")] for tok in h_raw.split()]
h_rows = [r if len(r) == 5 else r + [3072] for r in h_rows]
assert len(h_rows) == 4096 and sum(1 for r in h_rows if r[4] == 3072) == 4096
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(4))
R_lb = (((D(1) / D(2800)) ** (D(1) / D(4096))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU = []
for k in range(4):
    xs = [r[k] for r in h_rows]
    mc = D(sum(xs)) / D(4096); vc = sum((D(x) - mc)**2 for x in xs) / D(4095)
    MU.append(int((mc + tq_bonf28(4095) * (vc / D(4096)).sqrt()).to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99806404" and MU == [211297216, 248143329, 12984865, 136]

# 2. Independent 2,048 windows x 16 evenly-spaced claws = 32,768 real claws -> 2 bounds (EN_LB + EN_SQ_UCB)
e_raw = block("en-2048x16", "2e1a8312823f45c8a98c64863346b82b1188d6114241f37886bf308f5666a34d")
e_rows = [[int(x) for x in tok.split(",")] for tok in e_raw.split()]
assert len(e_rows) == 2048
we = [D(r[0]) / D(16) for r in e_rows]; we2 = [x * x for x in we]
me = sum(we) / D(2048); ve = sum((x - me)**2 for x in we) / D(2047)
me2 = sum(we2) / D(2048); ve2 = sum((x - me2)**2 for x in we2) / D(2047)
t2047 = tq_bonf28(2047)
EN_LB = ((me - t2047 * (ve / D(2048)).sqrt()) * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
EN_SQ_UCB = me2 + t2047 * (ve2 / D(2048)).sqrt()
EN_CROSS_UB = int((EN_SQ_UCB / EN_LB).to_integral_value(rounding=ROUND_CEILING))
assert str(EN_LB) == "2293806.69" and EN_CROSS_UB == 2411893

# 3. 20,480-w (20 FIBs x 1,024 w) exact entry-level equal-G panel (Appendix E.5) -> 20 individual FIB UCBs
q_raw = block("equal-g-20fib", "6dc0694090eab283abeb12b65d7f0ca8dba9c2230098bc802e65b622dc4898ea")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 20
t1023 = tq_bonf28(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
assert all(int(r[5]) == 1024 for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.014760"

# 4. 28-run entry-weighted single-carrier acc SMC tail (Appendix E.4, direct parity-01 4*cls01) -> 1 bound (p_tail)
m_raw = block("mate-28-v7", "cba8e7465899e0d2e952de992519634f60a98161b21e11849b2ac2325994eda0")
m_rows = [ln.split() for ln in m_raw.strip().splitlines() if ln.strip()]
assert len(m_rows) == 28
p_c01 = [D(4) * (D(2) ** D(r[3])) * D(int(r[5])) / D(204800) for r in m_rows]
mt_d = sum(p_c01) / D(28); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(27)
lcb_t = mt_d - tq_bonf28(27) * (vt_d / D(28)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-75.381583"

# 5. Exact entry-level second-order overlap DIV and 4-budget Hoeffding gate ledger (target P(E_succ) >= 0.391 > 0.39)
r_eq_num = int(R_EQ_UB * D(10**6))
DIV_F = F(5906482, 2**33) + F(r_eq_num, 2 * 10**6) + F(3071 * EN_CROSS_UB, 2**40)
assert (DIV_F.numerator, DIV_F.denominator) == (50866715349959, 3435973836800000)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -42
lam = (-(D("0.609") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(3072) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.391")
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(4)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(4)]
DRV_OPS = (BW + 1) * 64 + 100000
K4_SETUP_PRICED = 50000000
OFFLINE_AUX = 2812 * (2**43) + (2**40)
H_TOTAL = B_glob[3] + (2**43)
B_gates = 256 * B_glob[0] + 1532 * B_glob[1] + 6375 * (B_glob[2] + DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * (2**43)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim), str(preproc_log2)) == (
    15130210923491715409956,
    [3196971445736872521503834811479, 3754460907156454376329439734462, 196463746270104661066645124173, 2057708687472048722406499],
    968333499103469786337248,
    2057708687480844815428707,
    7822859495627775810687696115664314,
    "96.741111924515",
    "51.250835800504",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, preproc_log2={preproc_log2}, BW={BW}, B_gates={B_gates}")
````

---

## Appendix E.4: 28-Run Entry-Weighted Single-Carrier `acc` SMC Tail Panel (`mate-28-v7`, `5,734,400` Trials/Arm)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._run_mate`; the 14 organizer Docker KATs `r39-mate-01..14` invoke the identical `_run_mate` function under independent organizer-injected seeds):
```python
for idx in range(1, 29):
    eid = f"r39-mate-{idx:02d}"
    trials = [{"trial": tr, "seed": hashlib.sha256(f"v7-mate-panel:{eid}:trial:{tr}".encode()).hexdigest()} for tr in range(2)]
    rows = _run_mate({"experiment_id": eid, "trials": trials})
    # Emit: eid hi group l2 hits cls01 pub_hits pub_cls01 mates mates_f8 through19 xa18 xu18 xa20 xu20 digest48
```
Block SHA-256: `cba8e7465899e0d2e952de992519634f60a98161b21e11849b2ac2325994eda0`:

```text mate-28-v7
r39-mate-01 161 27 -61.172468 24 5 32 7 255 31 0 401 387 0 0 198782629085531
r39-mate-02 160 59 -61.709165 27 6 33 13 245 19 0 404 449 0 0 147425605208469
r39-mate-03 163 53 -61.438031 36 10 23 5 254 13 0 558 587 0 0 251261664916509
r39-mate-04 226 31 -62.222660 30 8 27 6 192 14 0 480 473 0 0 263164275235169
r39-mate-05 162 24 -61.968496 24 3 25 5 324 28 0 382 383 0 0 118904114522049
r39-mate-06 222 61 -61.424323 21 2 22 6 155 14 0 342 348 0 0 26985824602430
r39-mate-07 162 59 -61.633560 39 9 30 8 437 29 0 626 585 0 0 227356386165421
r39-mate-08 158 63 -62.221296 38 9 26 6 418 27 0 609 603 0 0 170044376140112
r39-mate-09 160 59 -61.391947 28 13 34 7 320 28 0 431 456 0 0 209281245993507
r39-mate-10 161 10 -61.429639 26 8 30 7 178 9 0 430 441 0 0 184821091598326
r39-mate-11 161 59 -61.287057 22 3 35 3 286 27 0 353 353 0 0 45828952017474
r39-mate-12 159 26 -62.193135 16 3 30 8 132 9 0 244 263 0 0 148019335026916
r39-mate-13 223 27 -61.558184 25 8 27 8 221 17 0 413 408 0 0 129963411378812
r39-mate-14 162 39 -61.897153 30 11 36 9 88 13 0 482 503 0 0 191824759396859
r39-mate-15 162 58 -61.112790 31 11 27 7 265 28 0 513 496 0 0 279552741052506
r39-mate-16 162 58 -62.334537 16 4 28 4 165 12 0 269 264 0 0 24817572568742
r39-mate-17 161 58 -61.764246 24 5 20 4 284 23 0 419 389 0 0 215656950817620
r39-mate-18 224 59 -62.438597 24 6 31 6 194 17 0 398 405 0 0 173919226224012
r39-mate-19 162 27 -61.271105 37 12 26 4 299 23 0 587 584 0 0 170884144700325
r39-mate-20 96 11 -61.761776 25 7 18 2 74 12 0 381 395 0 0 146451358702906
r39-mate-21 160 58 -62.154850 30 6 27 7 330 22 0 471 479 0 0 261798524419515
r39-mate-22 161 59 -61.525171 26 6 24 2 302 29 0 424 418 0 0 173722184679219
r39-mate-23 162 10 -62.008545 37 5 39 9 277 34 0 586 611 0 0 4554099490275
r39-mate-24 225 59 -62.240310 38 5 37 10 316 30 0 634 600 0 0 61348243180370
r39-mate-25 225 57 -61.439997 22 7 28 9 150 13 0 343 371 0 0 74234550783055
r39-mate-26 98 27 -62.140431 29 5 35 11 192 13 0 458 444 0 0 248316437223172
r39-mate-27 95 47 -61.370461 32 5 23 4 125 13 0 498 524 0 0 153248382240512
r39-mate-28 163 20 -62.187221 29 6 43 13 197 21 0 453 464 0 0 123405418206560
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
