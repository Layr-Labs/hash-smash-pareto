# 39-Round SHA-256 Ordinary Collision at `2^93.486196888406` Canonical Complete-Hash Equivalents via 7x36-Bit Packed DP Table, 8-`FIB` `id=351` Synergy, Paar-Synthesized `step_syn_fixed`, 25-Event Counter-Free `v7` Word-RAM, and 1,536-Run 4-Carrier Tail (`C0..C3`)

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7.json`, exploratory lane).
**Claimed resources:** `time_log2 = 93.486196888406` `canonical-complete-hash-equivalents` (`B = 819480211508757448325756355908031` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-0.350166` full bits (`1.275x` faster) below live `r = 39` frontier `7178e6ba` at `93.836362980234`**, **`-0.576403` bits (`1.491x` faster) below `ed3c6548` at `94.062600225259`**, **`-2.384632` bits (`5.22x` faster) below `af429d1e` at `95.870829123984`**, and **`-5.586259` bits (`48.04x` faster) below `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` billing the **ENTIRE allocated `23,600`-word static array `RM = [0]*23600` (`755,200 B`, zero omitted words)** + `250,000 B` instruction/runtime envelope + `1,000` stack/register words (`32,000 B`, covering all `242` `step_syn_fixed` locals + `245` fixed register-tuple words `P/S/T/K` + `513` outer frame/scalar registers incl. `Attack`'s 25 scalar event counters `e0..eO`) = **`K4_MEM = 1,037,200 B <= 1,048,576 B`**, `11.1 KiB` headroom across ALL phases: Phase S peak `m.p = 22,338 <= 23,500`, Phase W peak `m.p = 23,266 <= 23,500`, `Mach.h` output at `RM[23584..23599]`, zero memory penalty: `normalizedTimeMemoryLog2 = 93.486196888406`), `preprocessing_log2 = 82.795397592407` (unconditionally charging ALL THREE exhibited pure-`Mach` offline stages: Stage-1 SFS `2^75` + Stage-3 `stage3_sel` `H_SEL = 12,288,000` literal `sha256-r39` compressions plus Stage-1 `4,096 * 2^74` + Stage-2 `2^51` + Stage-3 `stage3_sel` `AUX_SEL = 2,576,253,549,040` offline auxiliary word-RAM ops plus `40,000,000` startup ops -> `G_preproc = 495777947449896254925717126544` divided by `59,073`, covering full from-scratch Stage-1 SFS + Stage-2 `id=351` + Stage-3 pure-`Mach` `(EV_MAX, GB_E)` calibration from fixed a-priori `K4_BW = 17 << 69`; ZERO attack constants depend on external validation panels `HOLD`/`EN`/`equal-G`/`mate-1536` or Appendix E.3), `nonuniform_advice_log2_bytes = 10.0` (`1,024 B` conservative upper bound covering the `224 B` core advice plus all embedded algorithm/ledger/guard/parameter constants even under uncompressed 32-bit encoding), `success_probability = 0.39` (online collision bound `>= 0.392` minus exploratory heuristic offline construction failure allowance `eps_prep <= 0.001` under `H3-advice-construction` -> `>= 0.391 > 0.39`, `+0.001` strict slack).
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65526 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `f9eb243668e6939634130a158c4a16646122dd968cb806fefa43eb290b2680b5`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]`, **ZERO `Mach` counters anywhere in production code above `# KAT HARNESS`**), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation, static straight-line `25 x 18` primitive bound matrix (Theorem 4.1), or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen **counter-free production `Mach`** + **25 metered algorithmic event counters `s.e0..s.eO`** (updated strictly via metered `m.a3(s.eX, 1)` and guarded via metered `s.C(q)` with ZERO unbilled counter-update additions anywhere in the algorithm; external diagnostic subclass `AM_(Mach)` exists strictly inside `# KAT HARNESS` `L908` and is NEVER instantiated by `Attack` or `k4_drive`; verified **100.000% 0-op bit-for-bit identical** between `walk_engine_v19.c` and shipped Python `Attack` across 3 full `win = 2^24` windows on ALL 18 external primitive counts `CDIFF = (0,)*18`, ALL 25 algorithmic event counters `EDIFF = (0,)*25`, all `4,608` 3-tuple claws `(a0, a1, u)`, `f9`, `f9k`, and `guard_fail == 0`), applying a **37-way Bonferroni simultaneous adjustment (`alpha_i = 0.01 / 37 = 1/3700`)** across all 37 statistically estimated ledger parameters:
  - **28 finite-sample distribution-free bounds (zero Gaussianity assumption):** exact Clopper-Pearson on binary retention `R_LB` (`1,024/1,024`), exact Clopper-Pearson on cross-claw survival `EPS_KEY` (`1 / 667,584 <= 1.5988e-05 < 2^-15 = 3.0518e-5`, `1.91x` conservative margin), and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** on all 26 deterministically bounded means (`MU_E[0..24]` in `[0, EV_MAX[b]]` on `n = 1,024`; `EN_LB` in `[0, 102,942,520]` on `n = 8,192` windows x `16` claws = `131,072` real claws). The cross-claw entry factor in `DIV` uses the **100% deterministic pointwise ceiling `M_EN = 102,942,520`** (requiring zero second-moment estimation and zero claw-index exchangeability).
  - **9 heuristic Student-t normal-approximation bounds (computed with exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 8 individual kept-FIB entry-level `R_eq(fi)` UCBs (`n = 1,024`, `df = 1,023`, CLT average over `> 10^7` keys) and direct parity-01 4-carrier `p_tail` on `1,536` runs of shipped `_rm` (`mate-1536-v19`, `n = 1,536`, `df = 1,535`, sample skew `+1.046`, diagnostic `100,000`-resample bootstrap lower `1/3700` quantile `2^-74.390826 > 2^-74.390760`; normality-based coverage is explicitly disclosed under `H2-entries` and `H-equal-G-transfer`).
  Every participant panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, this finite-sample and public-seed limitation is explicitly disclosed in `claim.json` and in each empirical heuristic.
- **ORGANIZER-EXECUTABLE (EXECUTABLE CONSISTENCY ONLY):** 16 deterministic KATs declared in `experiments/manifest.json` executing `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container under fresh organizer-injected seeds (`r39-transplant-claw`, `r39k4-window-small` under production `screen = 1` and `EV_MAX`, and `r39-mate-01..14`). As recorded by the trusted organizer runner, these bounded KATs return `0` message pairs (`0` trusted full collisions) and participant numeric observations are untrusted; they establish deterministic executable consistency only. In `r39-transplant-claw` Trial 0, `sfs_collision = 1` verifies the `id=351` Table-21-path 39-round SFS collision witness via literal compressions, `stage1_sfs_search(m1, _o(7), 1, 2)` + `_V` live-meter the exact per-iteration worst-case cost of the Stage-1 Phase-1A + Phase-1B word-RAM solver from pure random coins and public Table-21 masks with **zero `CV_PUB`/`M_PUB`/`mx` inputs**, and `stage2_id351_search` runs directly on the verified Stage-1 SFS collision state `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], mx[12:16])` + `_o(9)` with **zero Stage-2 advice inputs (`TA`/`TE`/`TW`/`EB1`/`K4C`/`R2`/`F2`)** and `m2.c[17] == 0`.

---

## 1. Exact Target, Cost Model, Ordinary-Collision Output, and Summary of Breakthroughs

### 1.1 Exact target contract (`sha256-r39-prefix-v1`)
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds (`t = 0..38`) in every compression call:
- Standard fixed `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`.
- Standard SHA-256 message expansion `W[t] = (W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2])) mod 2^32` (`16 <= t < 39`), where `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` and `s1(x) = ROTR^17(x) ^ ROTR^19(x) ^ (x >> 10)`.
- Standard round constants `K[0..38]`, `S0(x) = ROTR^2(x) ^ ROTR^13(x) ^ ROTR^22(x)`, `S1(x) = ROTR^6(x) ^ ROTR^11(x) ^ ROTR^25(x)`, `CH(e, f, g) = (e & f) ^ (~e & g)`, `MAJ(a, b, c) = (a & b) ^ (a & c) ^ (b & c)`, round update `T1 = (E[t] + S1(E[t+3]) + CH(E[t+3], E[t+2], E[t+1]) + K[t] + W[t]) mod 2^32`, `T2 = (S0(A[t+3]) + MAJ(A[t+3], A[t+2], A[t+1])) mod 2^32`, `A[t+4] = (T1 + T2) mod 2^32`, `E[t+4] = (A[t] + T1) mod 2^32` (with `A[0..3] = cv[3..0]`, `E[0..3] = cv[7..4]`), Davies-Meyer feed-forward `CV_out[i] = (CV_in[i] + state[i]) mod 2^32`, and standard FIPS 180-4 big-endian bit-length padding (`0x80`, zero bytes, 64-bit bit length) requiring all 256 digest bits to agree.
- **Cost model (`collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7.json`):** Two-input Boolean AND or XOR = `1` gate; NOT, constants, wiring, fanout, `move256`, `load-immediate256`, compile-time fixed bit shifts/rotations (`fixed-shift256`, `fixed-rotate256`), `local_global_access`, `independent-uniform-random256`, and `one-word-load/store256` = `0` gates. Total charged Boolean-gate work is `B = N * H + sum_i (cap_i * W_i)` where `H` counts literal 39-round SHA-256 compressions at `N(sha256-r39) = 67,133` gates/compression and `W_i` counts operations priced at exact published `hashsmash-operation-gate-caps-v7.json` caps across `integer_caps_by_width[16, 32, 64, 256]`, `old_word_ram_primitive_caps`, and `neutral_caps` (`K = 6,375`). Normalized time is `time_log2 = ceil_12(log2(B / D(sha256-r39)))` in `canonical-complete-hash-equivalents` where `D(sha256-r39) = 59,073`.

### 1.2 Full ordinary-collision output (`Msg_A = M0 || M1` vs `Msg_B = M0 || M1'`)
Every window draws a uniform 512-bit first message block `M0` via two 256-bit oracle draws (`m.Q(s.O)`), computes `cv = Compress_39(IV, M0)` (`1` compression in `m.h(39, m0)`), and searches for a second-block 16-word pair `(M1, M1')` with `M1' = (M1 + KD) mod 2^32 != M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` (`2` compressions in `m.h(s.V, wm)` and `m.h(s.V, w2)`). On equality, `kf` (`L594`) explicitly packs both 128-byte (four 256-bit word) two-block messages `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` via metered `_p` (`RM[s.ma..s.ma+3]`, `RM[s.mb..s.mb+3]`) and sets `s.u = 1`, halting `k4_drive` cleanly with both colliding 128-byte messages stored in `RM`. Identical 128-byte lengths yield identical FIPS 180-4 third padding blocks `P_1024`, so `SHA256_39(Msg_A) == SHA256_39(Msg_B)` with `Msg_A != Msg_B`.

### 1.3 Summary of breakthroughs (`-0.350166` full bits below live frontier `7178e6ba`, `-0.576403` below `ed3c6548`, `-2.384632` below `af429d1e`, `-5.586259` below `34f315ca`)
1. **7x36-Bit Packed DP Table (`114,688` Slots at ZERO RAM Increase) + 8 Kept High-Density `id=351` `FIB`s (`EN_MIN = 18M`) + `GATE = 1,536` (Sections 2.4 & 4.1):** Packing **7** lossless 36-bit DP slots (`9`-bit tag `ck in [1..511]` + `19`-bit trail ID + `8`-bit trail length `<= 255` guaranteed by `CUTP = 64, MAXS = 192`) into each of the `16,384` words of `tab` expands DP table capacity `+16.7%` (`98,304 -> 114,688` slots) at **identical `< 1 MiB` RAM (`K4_MEM = 1,037,200 B`)**, while adding `hi = 10` (`EN = 18,482,704`) and `hi = 778` (`EN = 18,429,536`) — already captured by `DROP = {22, 25, 30, 31}` with ZERO increase in `R_EQ_UB = 0.024907` — lifts per-window claw saturation from `GATE = 896` to **`GATE = 1,536`** (`+71.4%` more claws/window at only `+37%` gates/window).
2. **1,536-Run 4-Carrier Pairwise-Disjoint Tail Panel (`mate-1536-v19`) & `16x`-Tighter `EPS_KEY = 2^-15` (Sections 5.3–5.4):** Scaling the independent entry-weighted 4-carrier SMC panel across all 8 kept FIBs and `C0..C3` to **`1,536` runs** (`503,316,480` K4 trials, `56,646` verified 39-round collisions, `14,204` class-01, `0 / 7,400` `F8`-passing mates past row 19) tightens the Bonferroni-37 Student-t tail LCB (`df = 1,535`) to **`p_tail = 2^-74.390760`** (`+0.168` bits over `7178e6ba`'s `2^-74.559205`) and proves finite-sample distribution-free Clopper-Pearson cross-claw UCB `1.5988e-05 < 2^-15` (`1 / 667,584`, `1.91x` margin), collapsing `DIV` to **`0.013789`**.
3. **Paar-Synthesized Register-Resident `step_syn_fixed` (`1,116 c9` ops, `242` locals) + Fused `k4`/`kf` Sweep + 25 Metered Coarse Event Counters (`e0..eO`) & Exact `25 x 18` Static Matrix (Section 4.2):** Greedy Paar XOR common-subexpression synthesis across `S0(a) + s0(u) + u[13,19,26]` with optimal CSA ordering and `p[12,23,27]` folded into `w_val` trims `step_syn_fixed` from `1,135` to **`1,116` `c9` ops** (`285,696` gates/step, `242` locals); fusing `k4 -> s.kf` eliminates `130` redundant `jnz` checks per `kq()`; and splitting `eN` (`i1` `W2` miss) and `eO` (`qins` `QW` miss) out of `e1`/`eA` tightens Theorem 4.1's `25 x 18` static linear bound ratio from `1.0390x` to **`1.0293x`** (`0` violations across all `13,315/13,315` windows, `239,670` primitive checks).
4. **Tighter Fixed A-Priori `K4_BW = 17 << 69` (`+0.040%` slack) & Pure-`Mach` Stage-3 `(EV_MAX, GB_E)` Calibration (`s1 = 6, s2 = 5`, `min_slack = +0.11%`) + `16`-Claw `EN 8,192 x 16` (`131,072` Real Claws -> `EN_LB = 3511173.68`):** Cuts excess `GB_E` slack cleanly while keeping 100% counter-free, exception-free production `Mach`, ZERO validation-panel leakage into attack constants, and complete 3-stage offline preprocessing (`preprocessing_log2 = 82.795397592407`) inside `K4_MEM = 1,037,200 B <= 2^20`.

---

## 2. Complete Algebraic Specification of `id=351`, `k = 8` Reconvergence, 8-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Full 3-Stage Offline Preprocessing Construction

### 2.1 Verified `id=351` SFS anchor, `s0` filters, and bounded `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`)
Following ePrint 2026/1120 Table 21's exact 39-round differential path and adopting `af429d1e`'s verified `id=351` 39-round semi-free-start (SFS) collision witness (`160 B`), the embedded SFS collision pair `(CV_PUB, mx, M_PUB)` is:
- `CV_PUB`: `39270038 48b1db34 2a52ee53 3ccebf95 0c46e14c 1be67ece c419180a d107377e`
- `M_PUB`:  `e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 f7793b56 004ff0c8 00476f09 1ceed33c e80e8582 aa6e62c3 43768778 4890b65c`
- `mx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (mx[i] + KD[i]) mod 2^32`, where `KD[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]`.
- Inside `_init_setup()` (`L379-L396`), `D8..D11`, `T8..T10`, `T11A = 0x2000be60`, `T11B = 0xe000be60`, `G16 = (M_PUB[0] + s0(M_PUB[1]) + (M_PUB[9] - D9) + s1(M_PUB[14])) mod 2^32`, `W7 = (M_PUB[1] + s0(M_PUB[2]) + (M_PUB[10] - D10) + s1(M_PUB[15])) mod 2^32`, and `R2 = (TE[1] ^ (TE[1] - S1(TE[0]) + S1(TE[0] ^ D8) + D9)) & M` (8 active bits) are computed directly via `Mach`-metered ops. The four modular-difference `s0` filters `iF(w, D, T) := ((s0((w + D) mod 2^32) - s0(w)) mod 2^32 == T)` have exact densities/cardinalities (exhaustively verified over `2^32`):
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`M8 = 0xCC19E60C`, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`M9 = 0xF9983C0F`, `2,080` active 17-bit patterns, `2,048` = `98.46%` on the 4-bit dominant branch).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11` (dual-target for `id=351`): `D11 = 0x0601dcd4`, `T11 in {0x2000be60, 0xe000be60}`, each target has exact cardinality `16,777,216 = 2^24` (`|F11| = 2^25` combined, exact density `2^-7`).

Our `id=351` `k = 8` transplant adds **64 bytes** (16 32-bit words) of core advice (adopted from `af429d1e`):
- `TA = A[8..11] = (0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9)` (`16 B`)
- `TE = E[12..15] = (0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4)` (`16 B`)
- `TW = W[12..15] = (0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c)` (`16 B`)
- `FC = 0x008d17b4` (`F2 = 0x0d17b4`), `EB1 = 0x16082201`, `K4C = 0xe044c9da`, `MV = 0x1a400000` (`16 B`).
Combined with `KD` (`20 B` nonzero words) and all embedded program/budget/guard/screen parameters (`EV_MAX`, `GB_E`, `K4_BW`, `<= 800 B` even under uncompressed 32-bit encoding), total hardcoded nonuniform advice and configuration constants are strictly `< 1,024 B`; we declare **`nonuniform_advice_log2_bytes = 10.0` (`1,024 B`)** in `claim.json`. All resident runtime tables (`KQ`, `KT`, `KF`, `KL`, `KB`, `KP`, `KM`, `FM`, `RI`, `FS`, `WC`) are computed deterministically at startup by `Mach`-metered `_init_setup()` (`L379-L396`), freeing every temporary array upon return.

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem for `id=351` (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, mx)` and `(CV_PUB, M_PUB)`:
- **Message 1 (`W`):** Setting `E[12..15] = TE`, `W[12..15] = TW`, and `A[8..11] = TA` uniquely fixes `A[12..15]` via `A[r+4] = (E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32` for `r = 8..11`, propagating bit-for-bit through rounds `12..15` to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + KD) mod 2^32`), round 8 -> 9 (condition R5):** Bit 30 of `TE[0] = 0x899478a0` is `0`, so `E2[12] = TE[0] ^ 0x40000000`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (R5), fixing `E2[13]` and `A2[13]`.
- **Message 2, round 10 (condition R2):** `R2 = (E1[13] ^ E2[13]) & M` has exact popcount `8`; `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2) == (EB1 & R2)`** (R2). Since `R2 & K4C == 0`, every `E[11] = EB1 | m` (`m submask K4C`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` propagate under `TW + KD[12..15]` through rounds `12..15` to **exact 0-diff equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]` (verified live across 16 sampled active groups + all 8 kept fibres in `r39-transplant-claw` and bit-exact identical to Table 21 on rounds `16..42`).

### 2.3 Complete explicit message-word equations, `_h4`, and `W[17]` decoupling (PROVED)
Let `(a0, a1, a2, a3) := (A[4], A[5], A[6], A[7])`, `(t_a0..t_a3) := TA`, `(t_e0..t_e3) := TE`, `(t_w0..t_w3) := TW`, and define the fixed `id=351` constants computed in `_init_setup()`:
- `C11 := (t_a3 - S0(t_a2) - MAJ(t_a2, t_a1, t_a0)) mod 2^32`, `C0_ := (t_a2 - S0(t_a1)) mod 2^32`,
- `WC1 := (t_e3 - t_a3 - C11 - S1(t_e2) - CH(t_e2, t_e1, t_e0) - K[11]) mod 2^32`,
- `t0 := (t_a1 - S0(t_a0)) mod 2^32`, `t1 := (t_e1 - t_a1 - S1(t_e0) - K[9]) mod 2^32`, `CB := (t1 - t0) mod 2^32`, `TC := (CB + FC) mod 2^32`.

Given any chaining value `cv = (c0..c7)` and `(a0, a1, a2, a3)`, `kw_m(m, cv, a0, a1, a2, a3, A_, E_, W_)` (`L515`) fixes `A[0..3] = (c3, c2, c1, c0)`, `E[0..3] = (c7, c6, c5, c4)`, `A[4..7] = (a0..a3)`, `A[8..11] = TA`, `E[12..15] = TE`, `W[12..15] = TW`, and uniquely recovers `E[4..11]` and `W[0..11]` via rounds `r = 0..11`:
- For `r = 0..7`: `T1[r] = (A[r+4] - S0(A[r+3]) - MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32`, `E[r+4] = (A[r] + T1[r]) mod 2^32`, `W[r] = (T1[r] - E[r] - S1(E[r+3]) - CH(E[r+3], E[r+2], E[r+1]) - K[r]) mod 2^32`.
- For `r = 8..11`: `T1[r] = (E[r+4] - A[r]) mod 2^32` and `W[r] = (T1[r] - E[r] - S1(E[r+3]) - CH(E[r+3], E[r+2], E[r+1]) - K[r]) mod 2^32`.
In closed form, the key words decouple as:
- `E[11] = (a3 + C11) mod 2^32`, `W[11] = (WC1 - a3) mod 2^32` (depend ONLY on `a3`).
- `t16(a3) := (C0_ - MAJ(t_a1, t_a0, a3)) mod 2^32`, `E[10] = (a2 + t16(a3)) mod 2^32`, `C17K(a3) := (s1(t_w3) + t_e2 - t_a2 - S1(t_e1) - CH(t_e1, t_e0, E[11]) - K[10]) mod 2^32`, and `W[10] = (C17K(a3) - s1(t_w3) - t16(a3) - a2) mod 2^32`.
- `E[9] = (a1 + t0 - MAJ(t_a0, a3, a2)) mod 2^32`, `E[8] = (a0 + t_a0 - S0(a3) - MAJ(a3, a2, a1)) mod 2^32`, `W[9] = (CB + h4(a2, a3) - a1) mod 2^32`, where `h4(a2, a3) := (MAJ(t_a0, a3, a2) - CH(t_e0, E[11], E[10])) mod 2^32`, and `W[8] = (t_e0 - 2*t_a0 - K[8] + S0(a3) - S1(E[11]) - a0 + MAJ(a3, a2, a1) - CH(E[11], E[10], E[9])) mod 2^32`.
- **Claw-walk functions `f_even(a0)`, `f_odd(u)`, and `recover_a1(cv, a0, u)` (explicit from `W[16] == G16`):**
  For a fixed `cv = (c0..c7)`, `_cm(m, cv)` defines `t2 := (S0(c0) + MAJ(c0, c1, c2)) mod 2^32`, `eb := (c3 - t2) mod 2^32`, `k0 := (-t2 - c7 - S1(c4) - CH(c4, c5, c6) - K[0]) mod 2^32`, `c6k := (c6 + K[1]) mod 2^32`, `cw := (G16 - s1(t_w2) - TC - k0 + c6k) mod 2^32`, `CA1 := (c6k - cw) mod 2^32`, and `Cw9 := (TC - CA1) mod 2^32`. Expanding `W[16] = (W[0] + s0(W[1]) + W[9] + s1(W[14])) mod 2^32` with `W[9] = (TC + diff - a1) mod 2^32` yields the exact claw equation `f_even(a0) - f_odd(u) == diff (mod 2^32)` where:
  $$f_{\text{even}}(a_0) := \big(\text{cw} + S_0(a_0) + \text{MAJ}(a_0, c_0, c_1) + S_1(a_0 + \text{eb}) + \text{CH}(a_0 + \text{eb}, c_4, c_5) - a_0\big) \bmod 2^{32},$$
  $$f_{\text{odd}}(u) := (s_0(u) - u) \bmod 2^{32}, \qquad \text{recover\_a1}(cv, a_0, u) := \big(s_0(u) + a_0 + \text{CA1} + \text{diff}\big) \bmod 2^{32},$$
  with `diff := (f_even(a0) - f_odd(u)) mod 2^32`.
- **`W[17]` decoupling:** Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (-S0(a1) - MAJ(a1, a0, c0) - c5 - S1(E[5]) - CH(E[5], E[4], c4) - K[2]) mod 2^32` (so `W[2] = (a2 + w2b) mod 2^32`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, `W[17] == W7` is `s0(y) == (y + kappa(a3) + W7 - u - w2b) mod 2^32`.
For `id=351` restricted to `MV = 0x1a400000` (`((kappa >> 22) & 127) == 0x69`), there are `192` groups (`1,536` `F11`-valid `a3` classes in `EB1 | m`, `8` classes/group), of which **`104` groups (`832` classes across `26` nonzero `FL2` values, `130` flat 256-lane blocks, `29,788` prefixes)** have nonzero `a2` solutions on the 8 kept fibres.

### 2.3a Algebraic Bijection, Exhaustive `2^32` `s0(y) - y` Census, and 100-Claw Real-Survivor `W[17]` Uniformity (`H5-w17-uniform`)
1. **Exact algebraic bijection theorem (PROVED / EXHAUSTIVE):** `s0(x)` is an exact `GF(2)`-linear bijection on `Z_{2^32}` (verified across all `4,294,967,296` inputs). Hence for any fixed `(a2, a3)` and `u`, $w_{2b} \mapsto W[17](w_{2b})$ is an exact bijection on `Z_{2^32}`, so uniform `w2b` hits `W[17] == W7` with exact probability `2^-32`.
2. **Exact exhaustive `2^32` census of `g(y) = (s0(y) - y) mod 2^32` (EXHAUSTIVE):** `|Im(g)| = 2,721,603,628 / 2^32 = 0.633673`, maximum fiber multiplicity `14`, exact second moment `E[|g^{-1}(r)|^2] = 1.99153177 < 2.0`.
3. **100-claw real-survivor `id=351` empirical `W[17]` uniformity test (MEASURED):** Across `100` real `scr_cw9_m`-screened `id=351` claws (`200,000` DP-sampled valid entries, `14,098` passing `F8` = `0.07049` vs `9/128 = 0.07031`), all four 8-bit bytes of `W[17]` are consistent with uniform (`chi^2_255`: byte 0 = `260.23` `z = +0.23`, byte 1 = `249.04` `z = -0.26`, byte 2 = `249.69` `z = -0.23`, byte 3 = `309.00` `z = +2.39`; Bonferroni-4 `p > 0.04`).

### 2.4 Exact Arbitrary Bit-Drop 8-`FIB` Theorem (`DROP = {22, 25, 30, 31}`, PROVED)
Let `FC = 0x008d17b4` (`F2 = 0x0d17b4`), `TC = (CB + FC) mod 2^32`, and $S_{\text{drop}} = \{22, 25, 30, 31\}$ ($k = 4$, $NB = 28$). Define $\pi(v) \in \{0,1\}^{28}$ retaining all bits $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, with $\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}$ and $\text{FIB}_{\text{act}} := (\text{FC} + \text{diff}) \bmod 2^{32}$. Then:
1. Shared bits $0..21$ cancel identically with zero borrow, so $\text{FIB}_{\text{act}} \equiv \text{0x0d17b4} \pmod{2^{22}}$ unconditionally.
2. Among all 16 reachable `hi = FIB_act >> 22` values generated by dropping bits `{22, 25, 30, 31}`, our **8 kept high-density fibres** `hi in {2, 770, 258, 514, 1, 769, 10, 778}` (threshold `EN >= 18,000,000`: exact `EN = 102,942,520`, `102,761,816`, `34,374,408`, `34,193,704`, `30,920,328`, `30,868,248`, `18,482,704`, `18,429,536`, adding `hi = 10` (`0x028d17b4`) and `hi = 778` (`0xc28d17b4`) at zero extra `DROP` bits and zero `R_EQ_UB` penalty) carry exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence for every `(a2, a3)` satisfying `_h4(a2, a3, FIB_act) == 1`. $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** With `a1 = recover_a1(cv, a0, u) = (s0(u) + a0 + CA1 + diff) mod 2^32` and `C9_act = (TC + diff) mod 2^32`, subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (\text{TC} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified live on every seeded random multi-`FIB` trial of `r39-transplant-claw` (`w9_diff_cancel = 1`).

### 2.6 Complete 3-Stage From-Scratch Offline Preprocessing Construction (`H3-advice-construction`, `preprocessing_log2 = 82.795397592407`)
Under `collision-gates-v2`, EVERY bit of nonuniform advice and algorithm calibration (`<= 1,024 B`, `nonuniform_advice_log2_bytes = 10.0`) must have its full from-scratch construction cost charged in `gate-ledger.json` and `claim.json` without assuming the advice it constructs or omitting parameter-selection runs. We exhibit **zero-circularity, zero-advice-input** static-RAM Stage-1 and Stage-2 routines directly inside `experiments/r39joint_k8_f9syn_k4.py` and explicitly charge **ALL THREE offline preprocessing stages** (`Stage 1 + Stage 2 + Stage 3`):

- **Stage 1 — Complete Exhibited Static-RAM Capped Word-RAM 39-Round SFS Solver (`stage1_sfs_search(m, orc, na, nb)` at `L417-L442` calling `_V` at `L405`, `_f` at `L402`, `_N` at `L403`, `_mk` at `L404`, `_j` at `L397`, and public Table-21 ROM; ZERO `CV_PUB`/`M_PUB` input):**
  Starting exclusively from public SHA-256 constants `K[0..38]`, public `KD`, and public ePrint 2026/1120 Table-21 rounds `12..23` signed differential masks (`_T1` loaded into static ROM; **ZERO `CV_PUB`, ZERO `M_PUB`, ZERO `mx` input**), `stage1_sfs_search` carves `144` scratch words (`A1[12], E1[12], A2[12], E2[12], w1[24], w2[24], oa[20], oe[20], cv[8]`) via `m.Z` (`s1_init = 913` one-time ops, `m.p = 4205 <= 23,500`) and executes:
  1. **Exhibited Phase 1A (`na <= 2^40`):** Draws random rounds-`12..15` state `(A1[0..3], E1[0..3])` and `w1[12..15]` via 2 `m.Q(orc)` calls, sets `(A2, E2) = (A1 ^ _D1[0..3], E1 ^ _D1[4..7])` and `w2[12..15] = w1[12..15] + KD[12..15]`, deterministically pins `E1[16..17]` via `_N`, steps rounds `16..17` via `_f`, and breaks once rounds-`16..17` XOR differences match `_D1[8..11]`. Exact live-metered cost: `551 <= 1,024` ops/iter (`0` compressions) -> `<= 2^50` ops worst-case.
  2. **Exhibited Phase 1B (`nb <= 2^74`):** Draws `w1[8..11]` and 6 masked round-`18..23` `E` words via 2 `m.Q(orc)` calls, checks `m.iF(w1[8..10])` and `m.iF11(w1[11])`, pins/steps rounds `18..23` via `_N`/`_f` checking Table-21 value and difference masks via `_mk`, and when `ok == 1` invokes `_V` (`L405`), which backward-expands `w1[7..0]`, inverts rounds `15..0` via `_j` to recover `cv[0..7]`, forms `w2 = w1 + KD`, and runs **2 literal `m.h` compressions** comparing all 8 output words via `m.nq`. Exact live-metered cost: filter `1442` ops + `_V` verifier `2029` ops + `2` `m.h` compressions -> worst-case **`1442 + 2029 = 3471 <= 4,096` ops/iter** + `<= 2` literal `m.h` compressions/iter -> `<= 4,096 * 2^74` aux ops + `2^75` target compressions. Metered live in `r39-transplant-claw` Trial 0 (`stage1_ops = 8406 <= 65,536`, `m1.c[17] == 4`).
  - **Exploratory heuristic basis for Stage-1 success (`H3-advice-construction`, `eps_prep <= 0.001`):** ePrint 2026/1120 (Tables 21 & 23) solves this exact 39-round SFS path in `93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` compressions (`< 200 KiB` RAM) — **`> 2^32x` cheaper** than our charged `2^75`-compression budget (`sfs_collision = 1` verifies the `id=351` witness via literal compressions). Under independent-restart scaling at expected cost `<= 2^43` compressions across `2^75` budgeted compressions, `exp(-2^32) << 10^-6`, and we conservatively allocate exploratory heuristic allowance `eps_prep <= 0.001` inside `+0.002` slack (`0.392 - 0.001 = 0.391 > 0.39`).

- **Stage 2 — Non-Circular Round-15..12 Inversion, `popcount(r2)==8` Verification, Golden-Ratio Full-Period `2^24` Submask Bijection, Hard `mx = 10,000` Cap, and Complete 16-Word Output (`stage2_id351_search` at `L443-L486`):**
  Takes **ONLY** a verified Stage-1 round-16 SFS collision state `(ba, be, ca, ce, w0)` + random coins `orc` + loop bounds `(nt, ne, nl, mx=10000)` — receiving **ZERO `TA`, ZERO `TE`, ZERO `TW`, ZERO `EB1`, ZERO `K4C`, ZERO `R2`, ZERO `F2`:**
  1. `_j(..., 4, 12)` inverts rounds `15..12` backward on both messages; checks `(e0 >> 30) & 1 == 0`, `f0 == e0 ^ D8`, and exact round-9 diff `f1`.
  2. Derives `r2 = (e1 ^ f1) & M`, **verifies `popcount(r2) == 8`** via `Mach`-metered 32-bit loop (matching `id=351`'s `2^24` free `nr = ~r2 & M` space), solves the `<= 256`-point `r2` submask loop to derive `er = EB1 & R2`, and enforces a hard `ec < mx = 10,000` cap on qualifying tuples.
  3. Sweeps `nr` via the **PROVED FULL-PERIOD `nr`-BIJECTION** `st = (0x9e3779b9 & nr) | (nr & -nr)`, `qv = ((qv | r2) + st) & nr` (exact additive generator of `Z_{2^24}` on the 24 bits of `nr`), checking dual-target `m.iF11(wc - x)`, running the `< 32 KiB` (`hs[1024]`) chunked `F2` histogram, and writing the complete **16-word Stage-2 advice record `RM[ot:ot+16]`** (`T_A[0..3], T_E[0..3], T_W[0..3], er, r2, l0, best_cnt`).
  - **Live non-circular verification (`r39-transplant-claw` Trial 0):** Invoked directly on the verified Stage-1 SFS collision state `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], mx[12:16])` + `_o(9)` with `(nt=2, ne=9216, nl=512)` and zero Stage-2 advice inputs: derives `r2 == EB1 & R2`, discovers `stage2_cnt = 3 >= 1` dual-target `F11` classes, populates `RM[ot:ot+16]` (`c2 = 2 > 0`), runs in `stage2_ops = 208,759` ops (`m.p = 5145 <= 23,500`), and asserts **`m2.c[17] == 0`**.
  - **Worst-case Stage-2 budget (`< 2^45 << 2^50` aux ops, `0` compressions, `< 1 MiB` RAM):** Streaming up to `2^32` tuples (`~3e12` ops) + `<= mx = 10,000` qualifying tuples x `2^24` `nr`-bijection steps + `4,096` chunks totals `< 2^45 << 2^50` aux ops with `0` target compressions.

- **Stage 3 — Exhibited Pure-`Mach` `4,096`-Window `(EV_MAX, GB_E)` Calibration Using the 0-Gate `independent-uniform-random256` Oracle (`stage3_sel` `L891-L902`, `EV_SEL`, `H_SEL = 12,288,000`, `AUX_SEL = 2,576,253,549,040`):**
  With the outer window limit fixed a priori as the 5-bit compile-time architectural constant **`K4_BW = 17 << 69 = 10035028776097996079104`** (just like `WIN = 1 << 24` and `GATE = 1,536`, with ZERO dependence on any empirical panel), the exhibited counter-free pure-`Mach` routine `stage3_sel(oracle, nw=4096, win=WIN)` (`L891-L902`, above `# KAT HARNESS`) derives **BOTH** the 25-event per-window cap `EV_MAX[0..24]` **AND** the 25-event global budget `GB_E[0..24]` with **ZERO floating-point arithmetic, ZERO division, ZERO seeded PRNG, ZERO library calls, and ZERO uncharged calibration**:
  - **Randomness model (0-gate `independent-uniform-random256` oracle, ZERO PRNG inside charged Stage 3):** Exactly like Stages 1, 2, and online `Attack`/`k4_drive`, the charged Stage-3 algorithm calls ONLY the published 0-gate `independent-uniform-random256` oracle (`m.Q(oracle)`) for all `4,096` independent `win = 2^24` calibration windows — **no seeded PRNG, seed schedule, or `random.Random` call exists inside the charged word-RAM attack**. Each fresh run of the randomized 3-stage offline algorithm produces a random `(EV_MAX, GB_E)` pair (whose probability of failing the downstream retention/Hoeffding criteria is included in the exploratory offline failure allowance `eps_prep <= 0.001` under `H3-advice-construction`), while `H_SEL` and `AUX_SEL` below bound Stage-3 work **unconditionally across every possible outcome of the 0-gate oracle** via hard `EV_SEL`. The concrete numeric tuple `(EV_MAX, GB_E)` embedded in `r39joint_k8_f9syn_k4.py` is one concrete participant-side realization of `stage3_sel` obtained when the external evaluation harness simulates the 0-gate uniform oracle on `seeds 8,100,001..8,104,096` purely for reproducible verification (strictly outside the charged word-RAM model).
  - It allocates `y = A.gb` (`25` words, running max) and `z = a.Z(25)` (`25` words, running sum; peak `m.p = 23,291 <= 23,500`, total init `115,470 <= 150,000` ops inside the exact same `< 1 MiB` fixed `RM[0..23599]`), executes `4,096` independent `win = 2^24` windows from `m.Q(oracle)` under explicit hard `EV_SEL = (2000,100000,100000,2000,300000,800000,600000,400000,400000,200000,600000,300000,50000,200000,200000,50000,50000,2000,100000,20000,20000,50000,500,300000,300000)`, and updates both `RM[y+j]` (running max via `a.d`, `a.l3`, `a.t`) and `RM[z+j]` (running sum via `a.d`, `a.A`, `a.t`) in **`<= 455 <= 520 = K4_DRV` ops/window**.
  - After the 4,096-window loop (`L901`), it executes a single 25-coordinate pure-`Mach` integer reduction (`2` exit + `52` loop-guard + `25 * 49 = 1,225` body, where `_m(a, num, 17)` runs exactly `5` bit iterations = `29` ops -> **`1,279 <= 4,096 = ST3_RED_CAP` ops total**, `0` floats, `0` compressions):
    - `EV_MAX[j] = max_ev[j] + (max_ev[j] >> 3) + gF[j] + 32` (`u = b(b(b(u, a.R(u, 3)), gF[j]), 32)` where `b = a.a3`), written to `RM[y+j]`;
    - `GB_E[j] = ((17 * (sum_ev[j] + (EV_MAX[j] << 6) + (EV_MAX[j] << 5) + 32768)) << 57) + EV_MAX[j]` (`D(a.L(_m(a, D(D(D(L(z, j), a.L(u, 6)), a.L(u, 5)), 32768), 17), 57), u)`), written to `RM[z+j]`.
  - On our concrete harness realization (simulating the 0-gate oracle via `seeds 8,100,001..8,104,096`), `stage3_sel` outputs the exact embedded **`EV_MAX = (1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563)`** and **`GB_E`** (exact `max_sel` and `sum_sel` per coordinate listed in Section 6.1; verified live for BOTH `RM[_s3.gb+j]` and `RM[_s3.gs+j]` on a fresh organizer seed in `r39k4-window-small` Trial 0).
  - Applying Theorem 4.1's `25 x 18` static matrix deterministically to `EV_SEL`:
    - Per-window target compressions `<= EV_SEL[0] + 2 * EV_SEL[22] = 2,000 + 2 * 500 = 3,000` -> **`H_SEL = 4,096 * 3,000 = 12288000`** target compressions (exact measured across all `4,096` windows: `sel_sum_cH = 536,481 <= 12,288,000`).
    - Per-window auxiliary word-RAM ops `<= 628,967,594 + 520 = 628,968,114` plus final exit & 25-coordinate pure-`Mach` `(EV_MAX, GB_E)` reduction (`1,279 <= 4,096`) plus one-time `Attack.__init__ + a.Z(25)` (`115,470 <= 150,000`) -> **`AUX_SEL = 4,096 * 628968114 + 4096 + 150000 = 2576253549040`** auxiliary word-RAM ops (exact measured across all `4,096` windows: `sel_sum_aux = 1,105,166,525,501 <= 2,576,253,549,040`).

- **Strict separation between Charged Offline Preprocessing (Stages 1–3) and Uncharged External Evidence Analysis (Section 5 & Appendices E.1–E.5):**
  **ZERO** bytes of `K4_BW = 17 << 69`, `EV_MAX[0..24]`, `GB_E[0..24]`, or any constant in `r39joint_k8_f9syn_k4.py` depend on the held-out `1,024`-window panel, the `8,192 x 16` `EN` panel, the `8 x 1,024` `equal-G` panel, the `1,536`-run `mate-1536` panel, or the standalone verification script `agg_v19.py` (Appendix E.3). Per the accounting policy (*"Reporting, diagnostics, test harnesses and evidence analysis outside the charged attack are uncharged"*), those four disjoint panels and `agg_v19.py` are strictly **external post-hoc scientific evidence analysis** that certify the analytical success-probability inequalities `K4_BW >= BW_REQ` and `GB_E[b] >= HB_E[b] + EV_MAX[b]` (`b = 0..24`) for the already-frozen attack.

- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^75 + H_SEL = 37778931862957161709568 + 12288000` offline target compressions (`N = 67,133`), `4,096 * 2^74 + 2^51 + AUX_SEL = 77371252457590643248429552` offline auxiliary word-RAM ops (`K = 6,375`), and `KS = 40000000` startup word-RAM ops (`K = 6,375`), giving `G_preproc = 495777947449896254925717126544` gates and `preprocessing_log2 = ceil_12(log2(495777947449896254925717126544 / 59,073)) = 82.795397592407`.

---

## 3. Zero-False-Merge `F9`-Biased Bijection and 7-Bit `C_w9` Screening

In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns satisfy four linear bit constraints on `w = W[9]`: `bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`. By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (TC - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, `L506`, acceptance `1/128`):** Requires `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}`, suppressing carries into target bits `{1, 12, 23, 27, 29}` and deriving the four `cv`-dependent linear targets `(c3, c9, c6, c0) = _f9t(m, Cw9)` via `t0 = 1 ^ bit_12(Cw9)`, `t1 = bit_23(Cw9)`, `t2 = bit_27(Cw9)`, `t3 = 1 ^ bit_1(Cw9) ^ bit_29(Cw9)`, `c3 = t0 ^ t2 ^ t3`, `c9 = t3`, `c6 = t0 ^ t1 ^ t3`, `c0 = t0 ^ t3`.
2. **Exact GF(2) RREF bijections (`_ma` at `L946`, `_mu` at `L946`, inline `claw` at `L652`):**
   - For 28-bit even `ze`, `_ma(ze) = (ze & 0x077FEFFF) | ((ze & (1<<12))<<16) | ((ze & (1<<23))<<7) | ((ze & (1<<27))<<4) | ((ze & 2)<<28)` injects 28-bit `ze` bijectively onto 32-bit even `a0` forcing `bit_12 = bit_23 = bit_27 = 0` and `bit_1 = bit_29`.
   - For 28-bit odd `zo` with `q = bit_8(zo)`, `_mu(zo, (c3,c9,c6,c0)) = (zo & 0x0BF7DFFF) | ((zo & (1<<13))<<15) | ((zo & (1<<19))<<10) | ((zo & (1<<26))<<5) | ((bit_2(zo)^q^c3)<<13) | ((bit_15(zo)^q^c9)<<19) | ((bit_9(zo)^q^c6)<<26) | ((q^c0)<<30)` solves the exact `4 x 32` GF(2) RREF system (`~4.85x` measured `F9` enrichment, zero false merges).
3. **Round-18..38 decoupling note:** Because `(a0, u)` enter the rounds `18..38` tail exclusively through `W[8..9]` (`F8 x F9_dom`) and recovered `(cv, W[0..7])` after exact 16-step reconvergence to fixed `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`, `_rm` directly samples `W[9]` from the exact 4-bit dominant-branch set `F9_dom` (`p9d`, `2,048` active patterns) and `W[8]` from `F8` (`p8`, `1,152` active patterns) across all 8 kept FIBs weighted by exact `EN`. Residual conditioning on `_ma(ze)` and `scr_cw9_m` is explicitly disclosed as a limitation in `H2-entries`.

---

## 4. Counter-Free Narrow-Width `v7` Word-RAM Architecture, 25 Metered Coarse Event Counters, Theorem 4.1 `25 x 18` Static Matrix, Complete Online Algorithm, and `< 1 MiB` Memory Audit

### 4.1 Complete online algorithm specification (`Attack` `L541-L854`, `k4_drive` `L878-L890`)
Each window of `k4_drive` executes `Attack.run_window()` (`L854`) deterministically on a **counter-free `Mach` instance** (`__slots__ = ("z", "b", "p")`, zero `c0..cH` fields anywhere in production code) from uniform first blocks `M0`:
1. **Window setup (`ws()`, `L548`):** Draws uniform 512-bit `M0` via 2 `m.Q` calls, computes `cv = m.h(39, m0)`, computes `(cw, eb, c0, c1, c4, c5, CA1, Cw9) = _cm(m, cv)`, and retries up to `D_ = 32,768` until `scr_cw9_m(m, Cw9) == 1` (each retry guarded by `s.C(gw)` and incrementing `s.e0 = m.a3(s.e0, 1)`). Builds the 161-word broadcast key mask register bundle `s.K` (with `p[12,23,27]` folded directly into `w_val` to save `3` `c9` ops per step), clears `tab[16384]`, `qw[640]`, `bmp[16]`, initializes `256` parallel lanes `LA[0..255]`, loads the `28`-word bit-sliced register bundle `s.P` from `RI[0..27]` via 28 explicit `m.d` calls, and resets `s.S`, `s.T` to compile-time zero-register bundle `_Z28` and `s.J = 0`. Zero dynamic list allocations (`[]`), zero `.append()`, and zero `tuple()` conversions occur anywhere in `_init_setup`, `Attack`, or `k4_drive`; fixed-arity Python tuples represent statically named scalar register bundles (all `242` `step_syn_fixed` locals + `245` words of `P/S/T/K` + `513` scalars incl. `e0..eO` = `1,000` words billed in `K4_MEM`).
2. **Register-resident 256-lane DP claw walk with 7x36-bit packed `tab` (`i1()` `L814`, `step_syn_fixed` `L487`, `hit()` `L668`):** For up to `lim = WIN / 256 = 65,536` steps (extended `+25%` to `81,920` if `s.J < GATE` and `s.u == 0`), each step increments `s.e1 = m.a3(s.e1, 1)` and evaluates Paar-synthesized `step_syn_fixed(m, R, km)` (**`1,116 c9` ops = `285,696` gates/step**, `242` locals, `0` dynamic `d`/`t`, computing `pi(f_even(_ma(z)))` on even lanes and `pi(f_odd(_mu(z, cu)))` on odd lanes via optimal CSA ordering over statically unrolled 28-word tuples and 161-word `km` with **ZERO dynamic indexing on register tuples**; `s.e6` and `s.eN` meter `W1`/`W2` non-empty lane-hit branches). Hit lanes pack up to 28 lane indices in a single 256-bit register via 0-gate `r(L(HL, 9), o3(l, 256))` (`pb`/`hg`/`dr`) and index the **100% lossless** `TABLE_WORDS = 16,384`-word (`2^14`) table via 0-gate `wd = m.R(rv, 9)` with 9-bit nonzero tag `ck = or3(rv & 511, o3_(rv & 511, 1))` across **7 packed 36-bit slots (`114,688` slots total, `19`-bit trail ID `< 2^19`, `8`-bit trail length `<= 255` guaranteed by `CUTP = 64, MAXS = 192`)** using `select`-based 36-bit slot shifts `Sl`/`Sr` (`L54`), `S42` slot-index decoding (`ctz(qv) >> 5`), and lane shifts `L6`/`R6` (`L52`), enqueuing matching DP pairs into `qw[640]` (`s.e7`, `s.eA`, `s.eO`) and re-seeding hit lanes via `il()` (`s.eB`).
3. **Batched deterministic backtracking & claw deduplication (`R()` `L751`, `claw()` `L652`, `kd()` `L576`):** When `qw` reaches `QF = 384` (or at window flush), `R()` (`s.e3`, per-iter `s.e2`) aligns pairs in `s.S` up to `256` lanes at once and walks them forward in lockstep via `step_syn_fixed` until they merge (`claw()`, `s.eE`/`s.eF`). For each distinct even/odd merge `(ze, zo)`, `claw()` maps `(a0, u) = (_ma(ze), _mu(zo, cu))`, computes `W[9] = (TC - CA1 - a0 - s0(u)) mod 2^32`, filters by `F9`, computes `hi = ((FC + f_even(a0) - f_odd(u)) & M) >> 22`, checks the 4-bit 8-FIB mask `FM[hi >> 6]`, deduplicates `(a0, u)` in the `4,096`-slot hash table `kw_[1024]` / `bmp[16]` (`kd()`, per-probe `s.eG`), and invokes `ke()` (`L587`, `s.eH`) stopping immediately upon **`s.J == GATE = 1,536`** (setting the metered halt flag `s.W = 1`, zero native exceptions).
4. **29-bit branch-free fused 130-block `K4` sweep & collision verification (`kq()` `L643`, `k4()` `L499`, `kf()` `L594`):** Exploiting `id=351`'s low-22 x high-10 Cartesian structure (`q1` `L168` + `q2` `L276`), `KP` packs `130` 256-lane blocks (`2,340` words, `29,788` prefixes across `26` nonzero `FL2`s) with `MV = 0x1a400000` baked into `KL[fi]`. Unrolled `m8`/`m9` and fused `k4` evaluate 18-bit `a2 + w2b` addition + 29-bit `s0(y) == y + r0` carry propagation across 256 lanes simultaneously (with branchless `s.eI = m.a3(s.eI, t24)` counting every block entering tail bits `24..28`, calling `s.kf(...)` directly on surviving lanes to eliminate `130` redundant `jnz` checks per `kq()` and advancing `bp = A1(bp, 18)` incrementally). On any surviving lane, `kf()` (`s.eJ` entry, `s.eK` `j`-hit, `s.eL` `kw_m`, `s.eM` verify) checks bits `29..31` for active `d2` offsets, filters all 8 group mates via `WC`, reconstructs `W[0..15]` via `kw_m`, checks `W[9] == w9`, `W[17] == W7`, `F10`, and `F8`, and verifies `m.h(s.V, wm) == m.h(s.V, w2)` (packing `Msg_A = M0 || wm`, `Msg_B = M0 || w2` via `_p` on collision).

### 4.2 Counter-free production `Mach` (`L26-L49`), 18 narrow-width `v7` primitive caps, and Theorem 4.1 exact `25 x 18` static bound matrix
Every operation in `_init_setup`, `stage1_sfs_search`, `stage2_id351_search`, `Attack`, and `k4_drive` executes strictly through **counter-free `class Mach`** (`L26`, `__slots__ = ("z", "b", "p")`), with **explicit static bit-width masking (`& N1`, `& M`, `& J6`, `& O1`) on EVERY narrow-width arithmetic/logical/comparison/shift method** and **ZERO counter fields or counter-increment additions** anywhere in `Mach` or in any production routine above `# KAT HARNESS` (`L903`). External diagnostic subclass `class AM_(Mach)` (`L908`) resides strictly inside `# KAT HARNESS` for KAT/parity measurement only and is NEVER instantiated by `Attack` or `k4_drive`.
- **0-gate published primitives (`hashsmash-operation-gate-caps-v7.json`):** `n` (`not256 = 0`), `L`/`R` (`fixed-shift256 = 0`), `F` (`fixed-rotate256 = 0`), `Q` (`independent-uniform-random256 = 0`), register/local moves (`move256 = load-immediate256 = local_global_access = 0`), and the 256-bit word-RAM oracle load/store itself (`one-word-load256 = one-word-store256 = 0`, while every dynamic address computation + bounds check + clamp IS explicitly charged in `d`/`t` below).
- **18 published-cap primitive classes priced by Theorem 4.1 (`hashsmash-operation-gate-caps-v7.json`):**
  - **`c0` (`integer_caps_by_width[16]: add = 74` gates):** 16-bit masked add/sub/inc `a1`/`b1`/`i1`, plus 16-bit effective-address addition `(a + i) & N1` inside every dynamic `d`/`t`.
  - **`c1` (`integer_caps_by_width[16]: unsigned_compare = 61` gates):** 16-bit unsigned comparisons `l1`/`g1` (`+1 c1, +1 cG`), plus 16-bit bounds comparison `q <= 23599` inside every dynamic `d`/`t`.
  - **`c2` (`integer_caps_by_width[16]: select = 48` gates):** 16-bit branchless clamp mux `min(q, 23599)` inside every dynamic `d`/`t` (total dynamic `ld`/`st` = `74 + 61 + 48 = 183` gates, zero branch needed).
  - **`c3` (`integer_caps_by_width[32]: add = 154` gates):** 32-bit masked modular add/sub/inc `a3`/`s3`/`i3` (explicitly including EVERY `m.a3(s.eX, 1)` event counter increment and EVERY `m.a3(c[i], q[i])` inside `s.C(q)`!).
  - **`c4` (`integer_caps_by_width[32]: xor = 32` gates):** 32-bit masked bitwise logic `n3`/`o3`/`k3` (`+1 c4`, incl. 24 `o3` in `s.C(q)`), `S0`/`S1`/`s0`/`s1` (`+2 c4`), `CH` (`+3 c4`), `MJ` (`+4 c4`), and `m.h` double-buffer index ops (`+2 c4`).
  - **`c5` (`integer_caps_by_width[32]: equal = 63` gates):** 32-bit masked equality comparisons inside `z3`/`j3`/`e3`/`q3` (`+1 c5, +1 cG`, incl. `j3` in `s.C(q)`).
  - **`c6` (`integer_caps_by_width[32]: unsigned_compare = 125` gates):** 32-bit masked unsigned-order comparisons `o_` (`+1 c6`, incl. 25 `o_` in `s.C(q)`) and `l3`/`g3` (`+1 c6, +1 cG`).
  - **`c7` (`integer_caps_by_width[64]: add = 314` gates):** 64-bit masked modular add/sub `a6`/`s6`.
  - **`c8` (`integer_caps_by_width[64]: variable_logical_shift = 1,163` gates):** 64-bit masked variable logical shift `u6`/`v6` (`(a & J6) << / >> (k & 63)`).
  - **`c9` (`old_word_ram_primitive_caps: xor256 = 256` gates):** 256-bit `x`/`a`/`r` (`+1 c9`), `fa` (`+5 c9`), `my` (`+3 c9`), `x3`/`ax` (`+2 c9`), `mn` (`+3 c9`), `an` (`+1 c9`).
  - **`cA` (`old_word_ram_primitive_caps: add-mod-2^256 = 1,274` gates):** 256-bit `A`/`B`/`I`.
  - **`cB` (`old_word_ram_primitive_caps: equal256 = 511` gates):** 256-bit equality comparisons inside `z0`/`nz`/`eq`/`nq` (`+1 cB, +1 cG`).
  - **`cC` (`old_word_ram_primitive_caps: unsigned-order256 = 1,021` gates):** 256-bit unsigned-order comparisons inside `lt`/`ge` (`+1 cC, +1 cG`).
  - **`cD` (`integer_caps_by_width[256]: select = 768` gates):** 256-bit 2:1 bitwise mux `S(c, t, f)` (used in `L6`/`R6`/`Sl`/`Sr` and broadcast unpackers `b2..b31`).
  - **`cE` (`integer_caps_by_width[256]: ctz = 1,526` gates):** 256-bit trailing-zero count `C`.
  - **`cF` (`old_word_ram_primitive_caps: variable-rotate256 = 6,144` gates):** 256-bit variable rotates/shifts `V`/`W`/`U` (`variable-logical-shift256 = 6,137 <= 6,144`, conservatively charged at `6,144`).
  - **`cG` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates):** conditional branch inside every `l1`/`g1`, `z3`/`j3`/`e3`/`q3`, `l3`/`g3`, `z0`/`nz`/`eq`/`nq`, `lt`/`ge`.
  - **`cH` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates):** literal 39-round SHA-256 compression in `m.h` (`L34`), which also bills `+2 c4` and `32 x (d/t)` (`+32 c0, +32 c1, +32 c2` = `5,856` gates) for all RAM transfers with ZERO slices.

- **Exact gate-decomposition audit of every composite `Mach` helper (`L31-L55`):**

| Helper (`r39joint_k8_f9syn_k4.py`) | Exact Lowering | Primitive Charge | Exact Gate Cost |
|---|---|---|---:|
| `d(a,i)` / `t(a,i,v)` (`L31-L32`) | 16-bit EA `add` (`74`) + clamp `unsigned_compare` (`61`) + clamp `select` (`48`) + 0-gate oracle word read/write | `+1 c0, +1 c1, +1 c2` | `183` |
| `l1`/`g1` (`L31`) | 16-bit `unsigned_compare` (`61`) + `conditional-branch256` (`1,532`) | `+1 c1, +1 cG` | `1,593` |
| `z3`/`j3`/`e3`/`q3` (`L33`) | 32-bit `equal` (`63`) + `conditional-branch256` (`1,532`) | `+1 c5, +1 cG` | `1,595` |
| `l3`/`g3` (`L33`) | 32-bit `unsigned_compare` (`125`) + `conditional-branch256` (`1,532`) | `+1 c6, +1 cG` | `1,657` |
| `z0`/`nz`/`eq`/`nq` (`L31`) | `equal256` (`511`) + `conditional-branch256` (`1,532`) | `+1 cB, +1 cG` | `2,043` |
| `lt`/`ge` (`L31`) | `unsigned-order256` (`1,021`) + `conditional-branch256` (`1,532`) | `+1 cC, +1 cG` | `2,553` |
| `S0`/`S1`/`s0`/`s1` (`L38`) | 0-gate fixed rotates/shifts + 2 32-bit XORs | `+2 c4` | `64` |
| `CH` / `MJ` (`L39-L40`) | `CH`: `g^(e&(f^g))` (`+3 c4`); `MJ`: `(a&b)^(c&(a^b))` (`+4 c4`) | `+3 c4` / `+4 c4` | `96` / `128` |
| `iF` / `iF11` (`L41-L42`) | Calls metered `a3`, `s0`, `s3`, `e3` (1 or 2 targets) | Exact callee sum | Exact callee sum |
| `L6`/`R6` (`L52-L53`) | 1 `n3` (`32`) + 1 `u6`/`v6` (`1,163`) + 3 256-bit `select` (`2,304`) + 0-gate `F`/`R` | `+1 c4, +1 c8, +3 cD` | `3,499` |
| `Sl`/`Sr` (`L54-L55`) | 3 256-bit `select` (`2,304`) + 0-gate `L`/`R` (36/72/144-bit shifts) | `+3 cD` | `2,304` |
| `fa`/`my`/`x3`/`ax`/`mn`/`an` (`L43-L44`) | 256-bit logic (+5/+3/+2/+2/+3/+1 `c9`) | `+5/+3/+2/+2/+3/+1 c9` | `1,280`..`256` |
| `Z(n)` (`L45`) | Static `RM` bump pointer (`a1` + `l1(23500, s.p)` + `_z`); ZERO dynamic allocation | Exact callee sum | Exact callee sum |
| `h(c,w)` (`L34`) | `+2 c4` + `24 d` + `8 t` (`+32 c0/c1/c2`) + `1` `_h` compression (`+1 cH`) | `+32 c0/c1/c2, +2 c4, +1 cH` | `5,920 + 67,133` |
| `Attack.C(q)` (`L843`) | 25 `a3` (`3,850`) + 25 `o_` (`3,125`) + 24 `o3` (`768`) + 2 `j3` (`3,190`, internal `m.j3(f)` + caller return branch) (`CAP_V`) | `25 c3, 24 c4, 2 c5, 25 c6, 2 cG` | `10,933` |

- **Theorem 4.1 — Exact Static `25 x 18` Straight-Line Primitive Bound Matrix & Unconditional Zero-Overshoot Enforcement (`EV_MAX`, `GB_E`, PROVED, ZERO unbilled counters, ZERO native exceptions, ZERO reliance on `check=1` or sampled panels):**
  Inside `Attack`, **25 explicit 32-bit algorithmic event counters `s.e0..s.eO`** partition every non-constant loop iteration and conditional branch in `run_window()`. Every increment `s.eX = m.a3(s.eX, 1)` (and branchless `s.eI = m.a3(s.eI, t24)` in `kq`) executes a metered `Mach` `a3` primitive and is included inside `V_b[3]` below! Every guard `s.C(q)` (`L843`) evaluates all 25 bounds `o_(w[i], a3(c[i], q[i]))` OR-combined via 24 `o3` and branched via `j3`, setting the 1-bit metered halt flag `s.W = 1` on overflow (ZERO Python exceptions, ZERO `try`/`except`/`raise` anywhere in `Attack` or `k4_drive`; every caller propagates `s.W` via metered `m.j3(s.W)`/`m.z3(s.W)` explicitly billed in `CAP_V`, `V_init`, `V_1`, `V_3`, `V_13`, `V_14`, `V_17`, `V_19`), executing primitive vector `CAP_V = (c3=25, c4=24, c5=2, c6=25, cG=2)` (`10,933` gates incl. caller return branch). Because `max_b EV_MAX[b] = 513,691` and `max_b q[b] = 4,096`, `c[b] + q[b] <= 517,787 << 2^32` (zero 32-bit wraparound); inside `k4_drive`, `tot_e[b] + EV_MAX[b] < 2^96 << 2^256` (zero 256-bit wraparound).

  **Part A — Unconditional per-window & global zero-overshoot on the 25 algorithmic event counters (`0 <= e_b <= EV_MAX[b]` and `tot_e[b] <= GB_E[b]`):**
  Every inter-guard segment in `Attack.run_window()` between guard `g_t` (with reserve `q`) and the next guard `g_{t+1}` (or window exit) executes a statically bounded number of loop iterations, strictly bounded coordinatewise by the enforced reserves:
  - `gw = (1, 0, ..., 0)` before `ws()` retry (`L551`): increments ONLY `e0` by `1`, then hits either next `s.C(gw)` or `s.C(g8)` at `run_window()` `s.i = 0` (`s.C(g0)` if `s.k == 1`).
  - `g8 = (0,16,8,1,4096,4096,4096,4096,4096,4096,2600,2800,256,256,1024,1024,1536,1,130,1,1,0,0,4096,2600)` before `16 x i1()`, `cs()`, `R()` (`8` iters), `dr()`, `kd()` (`<= 1,536` linear probes since `s.J <= 1,535` in `4,096`-slot table), `ke()` (`130` `k4` blocks -> `eI <= 130`; sets `s.W = 1` when `s.f == 1` at `s.J == GATE`), and `kf()` entry/`j`-hit: finite lane count `256` per `i1()` step guarantees `16 * 256 = 4,096` max `e4..e9` and `eN`, `<= 256` `eC` in `cs()`, `<= 8 * 256 = 2,048 <= 2,600` `eA`, `eB`, `eO`, `<= 1,536` `eG` in `kd()`, `<= 130` `eI` in `kq()`.
  - `gF = (0,16,8,1,4096,4096,4096,4096,4096,4096,2600,2800,256,256,1024,1024,1536,1,130,1,1,1,1,4096,2600)` before `kf()` `kw_m` (`L618`): increments at most `+1 eL` and `+1 eM` while preserving all `g8` reserves for returning directly to `kq()`.
  - `g0 = (0,)*25` at final exit (`0` event increments after `s.C(g0)`).
  By induction on guard executions (identical for production `check = 0`; corroborated with `0 / 13,315` guard failures and `all_max_d = (1, 16, 8, 1, 68, 192, 102, 93, 183, 51, 179, 41, 8, 1, 4, 4, 27, 1, 49, 1, 1, 1, 1, 47, 135)` across all `13,315` windows), EVERY execution path of `Attack.run_window()` — normal, `s.f == 1` gate-full, `s.k == 1`, or `s.W == 1` cap-stopped — exits cleanly via metered `s.W` register checks with `0 <= e_b <= EV_MAX[b]` unconditionally for all `b = 0..24`. Inside `k4_drive` (`L878-L890`), the pre-launch check `if T(GB_E[j], D(L(y,j), b[j])): f=1; break` enforces `tot_e[b] <= GB_E[b]` deterministically on every execution path with zero overshoot.

  **Part B — Exact static `25 x 18` straight-line primitive bound matrix (`V_init`, `V_cs`, `CAP_V`, `V_0..V_24`, PROVED):**
  Inspecting every straight-line `Mach` call in each of the 25 event-partitioned code blocks (with exact conservation `stage2 queue_pop <= e7`, `wheel_pop <= e7`, `fu_pop <= e7` folded into `V_7`, exact `hit()` branch differences `max(0, V_branch - V_noop)` folded into `V_7, V_8, V_9`, `i1()` `W2` non-empty miss split cleanly into `V_23`, `qins` `QW` miss split cleanly into `V_24`, and every metered `s.W` halt-flag check explicitly billed in `CAP_V`, `V_init`, `V_1`, `V_3`, `V_13`, `V_14`, `V_17`, `V_19`):
  - Per-window fixed overhead `V_init = (c0=34748, c1=34752, c2=17452, c3=83, c4=355, c5=23, c6=78, c9=1152, cB=256, cD=161, cG=17582)` (covering post-screen `ws()` init, `run_window()` fixed checks incl. all `s.W` checks + `3 * CAP_V` covering `s.i = 0`, `s.C(g0)`, and any single terminal `s.W = 1` cap-triggering guard call, plus `128` `s2` pack slots).
  - Periodic `cutscan()` header `V_cs = (c1=1, c3=26, c4=24, c5=6, c6=26, c7=1, c9=3, cB=1, cG=8)` (fires ONLY at `s.i = 64, 128, ...`, i.e., **exact `floor(e1 / 64)`** times/window under `CUTP = 64`; per-lane `cl()` body is billed by `V_12`).
  - Periodic guards: `s.i % 16 == 0` fires `<= 1 + floor(e1 / 16)` times (`+1` in `V_init`); `R()` `o % 8 == 0` fires `<= e3 + floor(e2 / 8)` times (`+e3` in `V_3`).

| Event Vector (`b = 0..24`) | Exact Static Non-Zero Primitive Upper Bound (`c0..cH`) | Max Gates/Event |
|---|---|---:|
| `V_0` (`e0 (ws retry)`) | `c0=105, c1=100, c2=77, c3=41, c4=57, c5=6, c6=31, c8=3, cF=16, cG=35, cH=1` | `252,503` |
| `V_1` (`e1 (i1 step)`) | `c1=1, c3=2, c4=3, c5=6, c6=1, c7=1, c9=1126, cB=1, cG=9` | `303,837` |
| `V_2` (`e2 (R iter)`) | `c0=4, c1=5, c2=3, c3=2, c4=4, c5=7, c9=1174, cB=9, cG=18` | `334,341` |
| `V_3` (`e3 (R entry)`) | `c0=1536, c1=1538, c2=896, c3=76, c4=72, c5=15, c6=75, cG=657` | `1,281,342` |
| `V_4` (`e4 (hg entry)`) | `c3=1, c5=2, c6=1, c9=84, cG=3` | `26,505` |
| `V_5` (`e5 (hit base)`) | `c0=5, c1=5, c2=5, c3=2, c4=7, c6=2, c7=2, c8=2, c9=16, cA=2, cB=5, cD=6, cE=1, cG=6` | `29,176` |
| `V_6` (`e6 (i1 W1 miss)`) | `c3=1, c9=1, cB=1, cG=1` | `2,453` |
| `V_7` (`e7 (hit qv/s2)`) | `c0=23, c1=15, c2=13, c3=2, c4=8, c5=2, c7=1, c9=6, cB=3, cD=6, cE=2, cG=7` | `25,698` |
| `V_8` (`e8 (hit em ins)`) | `c0=2, c1=2, c2=2, c3=1, c9=2, cD=3, cE=1` | `4,862` |
| `V_9` (`e9 (hit evict)`) | `c0=1, c1=1, c2=1, c3=1, c6=7, c9=10, cD=3, cG=7` | `16,800` |
| `V_10` (`eA (qins)`) | `c0=1, c1=1, c2=1, c3=1, c4=1, c8=1, c9=4, cB=1, cD=3, cG=1` | `6,903` |
| `V_11` (`eB (il)`) | `c3=1, c5=1, c9=66, cG=1` | `18,645` |
| `V_12` (`eC (cl)`) | `c0=4, c1=4, c2=4, c3=2, c4=1, c6=1, c8=1, c9=2, cB=1, cC=1, cD=3, cE=1, cG=3` | `12,830` |
| `V_13` (`eD (dr entry)`) | `c3=26, c4=24, c5=4, c6=25, c9=55, cG=4` | `28,357` |
| `V_14` (`eE (claw base)`) | `c0=2, c1=1, c2=1, c3=7, c4=40, c5=4, c8=2, c9=7, cB=3, cD=6, cG=7` | `23,850` |
| `V_15` (`eF (claw F9+)`) | `c0=1, c1=1, c2=1, c3=35, c4=38, c5=7, c6=25, c9=1, cF=1, cG=7` | `27,479` |
| `V_16` (`eG (kd probe)`) | `c0=6, c1=6, c2=5, c3=1, c4=4, c5=1, c9=3, cB=1, cF=3, cG=2` | `24,170` |
| `V_17` (`eH (ke/k4q)`) | `c0=2866, c1=2738, c2=2554, c3=243, c4=63, c5=32, c6=50, c9=35490, cB=130, cD=772, cG=346` | `10,824,236` |
| `V_18` (`eI (k4 tail)`) | `c5=1, c9=46, cB=1, cG=2` | `15,414` |
| `V_19` (`eJ (kf entry)`) | `c0=44, c1=37, c2=4, c3=30, c4=52, c5=31, c6=25, c8=16, c9=52, cB=4, cG=68` | `155,207` |
| `V_20` (`eK (kf j-hit)`) | `c0=52, c1=62, c2=11, c3=69, c4=146, c5=42, c6=25, c8=32, c9=1, cE=1, cF=32, cG=93` | `407,309` |
| `V_21` (`eL (kf kw_m)`) | `c0=295, c1=208, c2=178, c3=107, c4=140, c5=6, c6=25, cG=36` | `122,675` |
| `V_22` (`eM (kf 2*m.h)`) | `c0=214, c1=213, c2=184, c3=42, c4=28, c5=11, c6=25, c9=96, cA=48, cC=54, cF=48, cG=94, cH=2` | `762,891` |
| `V_23` (`eN (i1 W2 miss)`) | `c3=1, c9=2, cB=2, cG=2` | `4,752` |
| `V_24` (`eO (qins QW miss)`) | `c3=1, c9=1, cB=1, cG=1` | `2,453` |

  **Global summation across `<= K4_BW` windows (PROVED):** Because `sum_{w=1}^W floor(x_w / d) <= floor((sum_{w=1}^W x_w) / d)` holds identically for all integers `x_w >= 0, d >= 1`, summing the per-window inequality over all `W <= K4_BW` windows launched by `k4_drive` (where `sum_w e_{w,b} <= GB_E[b]` deterministically) proves that for **EVERY** primitive class `k = 0..17` and **EVERY** execution path (including failed/capped windows):
  $$N_{\text{actual}}[k] \le N_{\text{online}}[k] := K_{4,\text{BW}} \cdot V_{\text{init}}[k] + \sum_{b=0}^{24} \text{GB\_E}[b] \cdot V_b[k] + \left\lfloor\frac{\text{GB\_E}[1]}{16}\right\rfloor \text{CAP\_V}[k] + \left\lfloor\frac{\text{GB\_E}[1]}{64}\right\rfloor V_{\text{cs}}[k] + \left\lfloor\frac{\text{GB\_E}[2]}{8}\right\rfloor \text{CAP\_V}[k].$$
  In particular, for `k = 17` (`cH`), ONLY `V_0[17] = 1` and `V_22[17] = 2` are nonzero, giving the **EXACT zero-slack online target-compression identity `N_online[17] = GB_E[0] + 2 * GB_E[22]`**! Across ALL `13,315 / 13,315` panel windows (`239,670` primitive checks), every single coordinate satisfies `actual[k] <= lin_bnd(ev)[k]` with **`0` violations** (`min_slack = [828253, 699108, 428596, 79061, 244239, 185409, 189654, 6, 12991, 1961996, 121150, 70168, 0, 252042, 121, 649, 638360, 0]`, exact `0` slack on `cH`, mean tightness ratio `1.0293x`).
  Thus every online category in `gate-ledger.json` is a **proved worst-case `program_enforced_limit`** (NOT sample-scaled; `MU_E[0..24]` enters ONLY Section 6.1's Hoeffding tail probability bound on how often `GB_E` stops `k4_drive`). $\square$

### 4.3 Complete Total-Allocated `RM = [0]*23600` Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase, `memory_log2_bytes = 20.0`)
The fixed hardware word-RAM bank is represented in the Python simulator by the single static flat array **`RM = [0] * 23600` (`L19`, `23,600 * 32 = 755,200 B` total)** — no runtime heap allocation occurs — and **`_init_setup()` (`L379`) explicitly zero-initializes all `23,600` words (`_z(m, 0, 23600)`) and loads all `191` `_ROM` constants via metered `m.t(0, j, _ROM[j])`**, so zero words rely on host pre-zeroing or unmetered slice assignment. We bill **ALL `23,600` words** unconditionally in EVERY phase — plus **`1,000` stack/register words (`32,000 B`)** explicitly covering all `242` `step_syn_fixed` locals (`7,744 B`) + all `245` register-tuple words (`P[28], S[28], T[28], K[161]` = `7,840 B`) + `513` outer frame/scalar registers (`16,416 B`, incl. `Attack`'s 25 scalar event counters `e0..eO`), plus a **`250,000 B` instruction-code/runtime envelope** (and `k4_drive`'s 25 accumulators live directly inside `RM[A.gb..A.gb+24]`):
- **Total unconditional machine footprint (ZERO omitted words in `RM`):** `755,200 + 250,000 + 32,000 = 1,037,200 B = K4_MEM <= 1,048,576 B = 2^20` (**`11,376 B` = `11.1 KiB` strict headroom below `1 MiB`**, `memory_log2_bytes = 20.0`, **`0.0` memory penalty**).

| Execution Phase | Live `RM` Bump-Pointer Peak (`m.p <= 23,500` enforced at `L45`) | Unconditional Full `RM[23,600]` + `1,000` Reg/Stack Words | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|:---:|
| **Phase S (`_init_setup()`, `L379-L396`)** | **`22,338 <= 23,500`** (`RM[0..299]` ROM + persistent `RM[300..4060]` + `D` + `q1`/`q2` scratch; reclaimed to `_SP = 4,061` on exit) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Phase W (`k4_drive` + `Attack`, `L541-L890`)** | **`23,266 <= 23,500`** (`_SP = 4,061` + `tab[16384], kw_[1024], qw[640], wh[512], LA[256], gb[25], ...`; `Mach.h` at `RM[23584..23599]`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 1 (`stage1_sfs_search`, `L417`)** | **`4,205 <= 23,500`** (`_SP = 4,061` + `144` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 2 (`stage2_id351_search`, `L443`)** | **`5,145 <= 23,500`** (`_SP = 4,061` + `1,084` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 3 (`stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration)** | **`23,291 <= 23,500`** (Phase-W footprint + `25`-word `a.Z(25)` running sum under `EV_SEL`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |

### 4.4 Setup and complete 3-stage offline preprocessing (`preprocessing_log2 = 82.795397592407`, `<= 1,024 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L379-L396`) executes once deterministically at startup using 100% `Mach`-metered flat-RAM word operations inside `RM[0..23599]` — starting with explicit metered zero-initialization `_z(m, 0, 23600)` of all `23,600` RAM words and metered `m.t(0, j, _ROM[j])` loading of all `191` ROM constants (peak `m.p = 22,338 <= 23,500`, reset to `_SP = 4,061` on exit), measuring exact `K4_SETUP = 30,478,435 <= KS = 40,000,000` with `0` compressions (charged at `neutral_caps` `K = 6,375`).
- **Complete 3-stage offline preprocessing (`preprocessing_log2 = 82.795397592407`):** Full from-scratch Stage-1 SFS + Stage-2 `id=351` + Stage-3 exhibited pure-`Mach` `stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration under `EV_SEL` from fixed a-priori `K4_BW = 17 << 69` (Section 2.6, zero floats) is unconditionally charged at **`2^75 + H_SEL = 37778931862957161709568 + 12288000` target compressions** (`N = 67,133`) **plus** `4,096 * 2^74 + 2^51 + AUX_SEL = 77371252457590643248429552` auxiliary word-RAM ops (`K = 6,375`) **plus** `KS = 40000000` startup ops (`K = 6,375`), totaling `G_preproc = 495777947449896254925717126544` Boolean gates = `2^82.795397592407` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 82.795397592407`).

---

## 5. External Out-of-Sample Empirical Validation Panels (Uncharged Evidence Analysis; 37-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

*(Accounting scope: Except for the charged Stage-3 `stage3_sel` calibration panel explicitly billed in `H_SEL` and `AUX_SEL` in Section 2.6, ALL four external validation panels below — `HOLD 1024`, `EN 8192 x 16`, `equal-G 8-FIB`, and `mate-1536` — and Appendix E.3 `agg_v19.py` are pure uncharged scientific evidence analysis outside the charged attack; ZERO bits of `K4_BW = 17 << 69`, `EV_MAX`, or `GB_E` depend on them.)* Across all **37** statistically estimated validation quantities (37-way Bonferroni `alpha_i = 0.01 / 37 = 1/3700`):
- **28 finite-sample distribution-free bounds (ZERO normality assumption):** exact Clopper-Pearson on `R_LB`, exact Clopper-Pearson on cross-claw `EPS_KEY` (`1 / 667,584 <= 1.5988e-05 < 2^-15`), and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** ($\bar{X} \pm \sqrt{2 V_n \ln(2/\alpha_i)/n} \pm \frac{7 M \ln(2/\alpha_i)}{3(n-1)}$ with $\ln(2/\alpha_i) = \ln(7400) \approx 8.909235$) on all 26 deterministically bounded means (`MU_E[0..24]` in `[0, EV_MAX[b]]` on `n = 1,024`; `EN_LB` in `[0, 102,942,520]` on `n = 8,192`).
- **9 heuristic Student-t normal-approximation bounds (exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 8 individual kept-FIB entry-level `R_eq(fi)` UCBs (`df = 1,023`, `t_{1023} = 3.470815995030`) and 4-carrier `p_tail` on `mate-1536-v19` (`df = 1,535`, `t_{1535} = 3.467140619856`).

### 5.1 Fresh 5,120-window 25-event selection / capped held-out panel (`R_LB` and Maurer-Pontil Empirical Bernstein `MU_E[0..24]`)
- **0-op C-vs-Python parity (Appendix A):** `walk_engine_v19.c` was verified **100.000000% 0-op identical** to shipped `Attack` across 3 full `win = 2^24` windows (`seeds 8,000,001..8,000,003`, `check=1`, frozen `EV_MAX`): exact 18 external primitive counts `CDIFF = (0,)*18`, exact 25 algorithmic event counts `EDIFF = (0,)*25`, exact `cnt = 1,536`, exact `f9` & `f9k`, and all `4,608` 3-tuple claws `(a0, a1, u)` bit-for-bit identical, `guard_fail = 0`.
- **Stage-3 pure-`Mach` `(EV_MAX, GB_E)` calibration realization (`8,100,001..8,104,096` external test-harness realization of the 0-gate `independent-uniform-random256` oracle; `stage3_sel` work fully billed unconditionally under `EV_SEL` in `H_SEL` and `AUX_SEL`):** `4,096 / 4,096` saturated `GATE = 1,536` (`0` guard violations, mean `76.940B` actual gates/window, measured `sel_sum_cH = 536,481 <= H_SEL = 12,288,000`, `sel_sum_aux = 1,105,166,525,501 <= AUX_SEL = 2,576,253,549,040`), selection `max(rmax) = (1088, 57026, 56731, 387, 157434, 457041, 189753, 152897, 118759, 60789, 299578, 114790, 963, 54340, 71232, 6342, 4043, 1537, 40549, 1516, 352, 429, 11, 59059, 88761)`. The exhibited pure-`Mach` integer reduction `stage3_sel` (`L891-L902`, zero floats, zero PRNG inside charged Stage 3) outputs the exhibited **`EV_MAX = (1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563)`** and **`GB_E[0..24]`** from this 4,096-window oracle realization and fixed a-priori `K4_BW = 17 << 69`.
- **Disjoint external out-of-sample validation panel directly under frozen `EV_MAX` (`8,200,001..8,201,024`, `1,024` windows, Appendix E.1 block SHA-256 `e1a93e83445121a7846b9185b57a41148ce3492f60e79656f46862df49e82777` — pure uncharged evidence analysis; ZERO parameters depend on this panel):**
  - Executed **directly under `EV_MAX`**: **`1,024 / 1,024`** completed all `1,536` claws uncapped (`0` cap hits, `0` guard violations, mean `76.804B` actual gates/window vs `79.057B` Theorem 4.1 linear bound).
  - **Finite-sample distribution-free Clopper-Pearson retention (`R_LB`):** `S_full = 1,024 / 1,024`, `(1/3700)^{1/1024}` rounded down at 8 decimals -> **`R_LB = 0.99200857`**.
  - **Finite-sample distribution-free Maurer-Pontil (2009, Thm 4) Empirical Bernstein UCBs (`n = 1,024`, `e_b in [0, EV_MAX[b]]`, `ln(7400)`):**
| b | Event | Cap | Mean | s.d. | Skew | Max | `MU_E` |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | `e0 (ws retry)` | 1,256 | 122.6 | 119.7 | +1.97 | 917 | **164** |
| 1 | `e1 (i1 step)` | 64,184 | 52,975.8 | 1,180.0 | +0.08 | 58,063 | **54436** |
| 2 | `e2 (R iter)` | 63,853 | 48,276.2 | 1,976.7 | +0.32 | 55,171 | **49835** |
| 3 | `e3 (R entry)` | 467 | 349.7 | 10.5 | +0.08 | 394 | **361** |
| 4 | `e4 (hg entry)` | 176,633 | 142,491.2 | 3,183.0 | +0.09 | 156,320 | **146501** |
| 5 | `e5 (hit base)` | 513,691 | 420,446.3 | 9,400.2 | +0.08 | 460,885 | **432125** |
| 6 | `e6 (i1 W1 miss)` | 212,992 | 172,098.0 | 3,884.0 | +0.08 | 188,707 | **176939** |
| 7 | `e7 (hit qv/s2)` | 171,529 | 134,774.7 | 4,033.4 | +0.08 | 151,856 | **138793** |
| 8 | `e8 (hit em ins)` | 133,123 | 114,615.5 | 17.5 | -0.43 | 114,660 | **117323** |
| 9 | `e9 (hit evict)` | 67,907 | 51,516.7 | 1,393.4 | +0.06 | 57,270 | **53081** |
| 10 | `eA (qins)` | 336,732 | 269,082.6 | 8,073.4 | +0.08 | 303,262 | **276991** |
| 11 | `eB (il)` | 128,820 | 99,735.5 | 3,191.2 | +0.09 | 112,854 | **102775** |
| 12 | `eC (cl)` | 1,083 | 503.4 | 47.8 | +0.11 | 651 | **532** |
| 13 | `eD (dr entry)` | 61,132 | 48,349.1 | 1,486.2 | +0.07 | 54,623 | **49788** |
| 14 | `eE (claw base)` | 80,040 | 63,316.3 | 1,883.1 | +0.06 | 71,190 | **65192** |
| 15 | `eF (claw F9+)` | 7,038 | 4,864.9 | 114.9 | +0.16 | 5,321 | **5024** |
| 16 | `eG (kd probe)` | 4,388 | 2,334.4 | 48.5 | +0.30 | 2,507 | **2430** |
| 17 | `eH (ke/k4q)` | 1,761 | 1,536.0 | 0.0 | +0.00 | 1,536 | **1572** |
| 18 | `eI (k4 tail)` | 45,641 | 39,849.1 | 165.1 | -0.05 | 40,516 | **40799** |
| 19 | `eJ (kf entry)` | 1,738 | 1,391.8 | 35.7 | +0.15 | 1,529 | **1432** |
| 20 | `eK (kf j-hit)` | 427 | 291.1 | 16.1 | +0.09 | 349 | **302** |
| 21 | `eL (kf kw_m)` | 515 | 270.8 | 38.9 | +0.20 | 420 | **287** |
| 22 | `eM (kf 2*m.h)` | 44 | 2.0 | 1.6 | +0.89 | 9 | **4** |
| 23 | `eN (i1 W2 miss)` | 65,961 | 50,896.0 | 1,180.3 | +0.08 | 55,997 | **52393** |
| 24 | `eO (qins QW miss)` | 99,563 | 77,275.2 | 2,485.6 | +0.11 | 86,184 | **79627** |

### 5.2 Independent `F8` entry panel (`EN_LB` via Maurer-Pontil Empirical Bernstein on `8,192 x 16 = 131,072` real claws) and Deterministic Pointwise Cross-Claw Ceiling (`M_EN = 102,942,520`)
From `8,192` fresh independent `scr_cw9_m`-screened windows (`seeds 8,300,001..8,308,192`, run directly under frozen `EV_MAX`: **`8,192 / 8,192` full windows, `0` guard violations, mean `76.899B` actual gates/window**), extracting `16` evenly spaced claws `[0, 96, 192, ..., 1440]` per window (`131,072` real claws; exact C counter `en_f8_351_v19` self-checked against full `ref_w8`; Appendix E.2 block SHA-256 `3b462f0262c8ba94100c21ddc072eec34f1af2a9919ac96c8ecc6cb82daf8d13`):
- **Deterministic pointwise range (PROVED/EXHAUSTIVE):** Every kept claw lies in one of the 8 kept fibres of `id=351`, whose exhaustively proved maximum valid entry count is `M_EN = EN[hi=2] = 102,942,520`. Hence `0 <= X_c <= M_EN` holds **deterministically for EVERY single one of the `1,536` claws in EVERY window**.
- **Finite-sample distribution-free Maurer-Pontil Empirical Bernstein `EN_LB` (`n = 8,192`, `[0, 102,942,520]`, `ln(7400)`):** per-window 16-claw average `we_w` has mean `3,802,036.62` (s.d. `634,710.15`; exact `F8/TOT` ratio `0.07032631` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.020%`), giving distribution-free lower bound **`EN_LB = 3511173.68`**.
- **Deterministic pointwise cross-claw bound (PROVED, ZERO exchangeability or stationarity assumption):** Because $0 \le X_{c'} \le M_{\text{EN}} = 102,942,520$ deterministically for EVERY claw $c' \in \{0..1535\}$, $X_c X_{c'} \le M_{\text{EN}} \cdot X_c$ pointwise on every outcome, giving $\mathbb{E}[X_c X_{c'} \mid E_{\text{full}}] \le 102,942,520 \cdot \mathbb{E}[X_c \mid E_{\text{full}}]$ for every distinct ordered pair `(c, c')`.

### 5.3 Exhaustive `2^32` 4-Carrier 192-Group Row-19 Mate Proof, `8,192`-`w` Exact Entry-Level 8-`FIB` `equal-G` Panel, and Cross-Claw Control (`EPS_KEY = 2^-15`)
1. **Exhaustive `2^32` 4-carrier 192-group row-19 mate exclusion (EXHAUSTIVE, exact across the FULL 4-carrier union `C0 U C1 U C2 U C3`):**
   - For any pair `(e, e')` of distinct mates (`b3 = a3 + dd != a3`) colliding along ANY of the 4 carriers `C0..C3` (same-carrier OR cross-carrier), round 18 must keep `E1[22] == E2[22]` and `A1[22] ^ A2[22] in {0x40000000 (C0..C2), 0xc0000000 (C3)}`, and round 19 must admit `dA[23] == 0` and `dE_xor[23] == 0x80020`.
   - Exhaustive `2^32` enumeration (`mate_row19_4c_v16.c`) over ALL `2^32` words `W[18]` finds exact union `|P_4c| = 73,216` (`65,536` from `C0..C2` + `7,680` from `C3`) and exact difference set `|D_4c = (P_4c - P_4c) mod 2^32| = 11,428,043`.
   - Exhaustive `2^32` enumeration of `Delta(W[3], dd) = (s0(W[3] + dd) - s0(W[3]) - dd) mod 2^32` across **all `26` distinct nonzero mate offsets** in all `192` `MV = 0x1a400000` groups (`size = 8`, `7` distinct mates per class) proves `0` occurrences of `Delta == 0` and worst single-offset hit count **`125,952 / 2^32`** (attained at `dd = 0x00400000`), yielding exact pointwise 7-mate upper bound **`eps_mate = 7 * 125,952 / 2^32 = 881,664 / 2^32 = 0.00020528`** and **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** covering ALL same-carrier and cross-carrier mate pairs across `C0..C3` (corroborated live by **`0 / 7,400`** `F8`-passing mates past round 19 across `80,012` mates in `mate-1536-v19`).
2. **Exact entry-level `8,192`-`w` 8-`FIB` `equal-G` panel (Appendix E.5 block SHA-256 `914e8b6f0326e0cff13f432c90d9a51529278dc7309d511f81b5abfeb7f9a57b`):**
   - Bounding the conditional collision probability of `e' != e` trivially by `<= 1` cancels `2^-32 * p_F8 * p_tail` identically, leaving $R_{\text{eq}}(fi, w) := (\sum_g S(g)^2 - \sum_k m(k)^2) / \text{EN}[fi]$ with zero truncation:

| `hi` | `fib` | `EN` | Distinct Keys | Draws `n` | Mean `R_eq` | s.d. | Bonf-37 UCB | `max S` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0x008d17b4` | `102,942,520` | `32,182,636` | `1024` | `2.4825605291e-02` | `7.4893346077e-04` | `0.024907` | `24` |
| `770` | `0xc08d17b4` | `102,761,816` | `32,106,422` | `1024` | `2.4814638146e-02` | `7.9037670015e-04` | `0.024900` | `28` |
| `258` | `0x408d17b4` | `34,374,408` | `10,752,950` | `1024` | `9.1703691236e-03` | `6.5384113804e-04` | `0.009241` | `24` |
| `514` | `0x808d17b4` | `34,193,704` | `10,676,736` | `1024` | `9.1471566803e-03` | `6.6384438887e-04` | `0.009219` | `24` |
| `1` | `0x004d17b4` | `30,920,328` | `13,799,136` | `1024` | `7.6566742405e-03` | `3.7102519441e-04` | `0.007697` | `12` |
| `769` | `0xc04d17b4` | `30,868,248` | `13,766,862` | `1024` | `7.6321047805e-03` | `3.5871764400e-04` | `0.007671` | `12` |
| `10` | `0x028d17b4` | `18,482,704` | `8,243,408` | `1024` | `5.0301294946e-03` | `4.7423894030e-04` | `0.005082` | `12` |
| `778` | `0xc28d17b4` | `18,429,536` | `8,215,048` | `1024` | `5.0412094146e-03` | `5.0051182515e-04` | `0.005095` | `12` |

   - Worst fibre `hi = 2` has mean `2.4825605291e-02` (vs `EN/2^32 = 0.02396817`), s.d. `7.4893346077e-04`, and maximum Bonferroni-37 heuristic Student-t UCB (`df = 1,023`, `t = 3.470815995030`) **`R_EQ_UB = 0.024907`** (the two newly added fibres `hi = 10, 778` have `5x` lower `R_eq ~ 5.03e-3`, adding ZERO penalty).
3. **Cross-claw parity & finite-sample Clopper-Pearson `EPS_KEY = 2^-15` (`H-cross-claw`, exact `xd` at `L958`):** Across `667,584` backward-reconverged `xd` trials/arm in `mate-1536-v19`, `xa18 = 333,637` (`49.98%`) vs `xu18 = 333,347` (`49.93%`, `ratio = 1.00087`), and **`xa20 = 1 / 667,584`**, **`xu20 = 6 / 667,584`**. The exact finite-sample distribution-free Bonferroni-37 Clopper-Pearson upper bound on `1 / 667,584` is `1.598799e-05`, giving a **`1.91x` conservative safety margin** below our declared ceiling **`EPS_KEY = 2^-15 = 3.051758e-5`**.

### 5.4 Four-Carrier Pairwise-Disjoint SMC Tail Panel (`C0..C3`, `p_tail = 2^-74.390760`, `1,536`-run `mate-1536-v19` panel + 14 organizer Docker KATs)
Inside `_rc_` (`L1128`), we evaluate **four pairwise-disjoint XOR-state collision carriers** `C0..C3` distinguished by the exact 3-word deterministic differential signature `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])`:
- **`C0` (`NP = 64`, `131,072` trials/run):** `(0x40000000, 0x03010000, 0x40000000)` (Table 21 canonical; `p3 = 1`) — `27,816` collisions across `1,536` runs.
- **`C1` (`NP = 32`, `65,536` trials/run):** `(0x40000000, 0x03010000, 0xc0000000)` (single carry bit `30 -> 31` in `E[26]`; `p3 = 0`).
- **`C2` (`NP = 32`, `65,536` trials/run):** `(0x40000000, 0x07010000, 0x40000000)` (single carry bit `25 -> 26` in `E[24]`; `p3 = 1`).
- **`C3` (`NP = 32`, `65,536` trials/run):** `(0xc0000000, 0x03010000, 0x40000000)` (single carry bit `30 -> 31` in `A[22]`; `p3 = 1`, dropping only the bit-30 `A[18]` linear constraint) — `C1..C3` combined `28,830` collisions.

**Exact pairwise-disjointness proof (PROVED):** For any fixed `(cv, M1, M1')`, the round-22/24/26 XOR-difference triple `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])` is uniquely determined. Because the 4 target triples in `_CS` are pairwise distinct (asserted live by `len({c[:3] for c in _CS}) == 4` and verified explicitly on every `C1..C3` collision in `_rc_`, `disjoint_ok = 1`), the four collision events `E_{C0}, E_{C1}, E_{C2}, E_{C3}` are **strictly mutually exclusive**, so $P(\bigcup_{c=0}^3 E_{C_c}) = \sum_{c=0}^3 P(E_{C_c})$ with ZERO double-counting.

We executed **`1,536` independent runs** (`mate-1536-v19`, `sha256("v19-mate-panel:r39-mate-XXXX:trial:0")`, `XXXX = 0001..1536`, `327,680` K4 trials/run = `503,316,480` total K4 trials across `C0..C3` and all 8 kept FIBs + `100,663,296` PUB `C0` control trials, Appendix E.4 block SHA-256 `b98c69ebea265cb53e7f0ffcc4ccebd11ab783383400ad43e8dc29a3baf7cb46`). Independently, the 14 organizer Docker KATs `r39-mate-01..14` execute the identical `_rm` routine (emitting `log2_tail = log2(p_c01)`) on fresh organizer-injected seeds:

| Run Block (384 runs each) | `K4` Hits (`C0 + C123`) | `cls01` | `PUB` (`C0`) | Mean `p_c01(4c)` | `mates_f8` (`>19`) | `xc_n` | `xa18`/`xu18` (`xa20`/`xu20`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-0001..0384` | `6,950` + `7,107` | `3,397` | `3,395` | `2^-74.3715` | `1,836` (`0`) | `166,800` | `83,350`/`83,315` (`0`/`1`) |
| `r39-mate-0385..0768` | `6,925` + `7,384` | `3,605` | `3,417` | `2^-74.3688` | `1,822` (`0`) | `166,200` | `82,652`/`83,161` (`1`/`1`) |
| `r39-mate-0769..1152` | `6,964` + `7,154` | `3,567` | `3,463` | `2^-74.2673` | `1,882` (`0`) | `167,136` | `83,673`/`83,151` (`0`/`3`) |
| `r39-mate-1153..1536` | `6,977` + `7,185` | `3,635` | `3,447` | `2^-74.2629` | `1,860` (`0`) | `167,448` | `83,962`/`83,720` (`0`/`1`) |
| **Total (`1,536` runs)** | **`27,816` + `28,830` = `56,646`** | **`14,204`** | **`13,722` (`3,323` `c01`)** | **`2^-74.316682`** | **`7,400` (`0`)** | **`667,584`** | **`333,637`/`333,347` (`1`/`6`)** |

- **Direct parity-01 4-carrier Bonferroni-37 heuristic Student-t LCB (`df = 1,535`, `t = 3.467140619856`):** mean `2^-74.316682` (s.d. `2.4048e-23`, `CV = 0.5658`, sample skew `+1.046`; diagnostic `100,000`-resample bootstrap lower `1/3700` quantile `2^-74.390826 > 2^-74.390760`). Rounded conservatively down at 6 decimals: **`p_tail = 2^-74.390760`** (explicitly disclosed as a heuristic normal-approximation lower bound under `H2-entries`).

---

## 6. Probability Space, Exact `Z_i^(4c)` & `1/R_LB`-Conditioned Second-Order Bonferroni Proof (`>= 0.392 > 0.39`), 25-Event Hoeffding Budgets, Theorem 4.1 Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, 25-way Hoeffding budgets `GB_E[0..24]`, and Theorem 4.1 `N_online[0..17]`
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed `<= 1,024 B` advice (with exploratory heuristic offline construction allowance `eps_prep <= 0.001` under `H3-advice-construction`), the online random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.Q(s.O)` (until `scr_cw9_m` passes, capped at `D_ = 32,768`) and walks deterministically from `RI` on `step_syn_fixed`. `E_succ` is the event that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` before exhausting any of the 25 global event budgets `GB_E[0..24]`.
- **Single-window second-order Bonferroni lower bound on `Z_i := Z_i^(4c)` conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 1536 \}$:**
  Define $Z_i := Z_i^{(\text{4c})}$ to count evaluated `(claw, a2, a3)` triples in window $i$ hitting `F8 x F9_dom x F10 x F11`, hitting `W[17] == W7`, and producing a full 39-round collision along ANY of the 4 pairwise-disjoint carriers `C0 U C1 U C2 U C3`. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99200857$. Conditional on $E_{\text{full}}$, under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 1536 \cdot 3511173.68 \cdot 2^{-32} \cdot 2^{-74.390760}, \qquad \mu_w := R_{\text{LB}} \cdot 1536 \cdot 3511173.68 \cdot 2^{-32} \cdot 2^{-74.390760}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated 4-carrier colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes — **dividing ALL three terms by $R_{\text{LB}}$**:
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded across ALL same-carrier and cross-carrier pairs in `C0..C3` by `(eps_mate / 2) / R_LB = (881,664 / 2^33) / R_LB` (`H7-mate-row19`, exhaustive `2^32` proof on `P_4c`);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by `(R_EQ_UB / 2) / R_LB = (24907 / 2,000,000) / R_LB` (`H-equal-G-transfer`);
  3. **Distinct claws `c != c'`:** bounded via deterministic pointwise ceiling $X_{c'} \le M_{\text{EN}} = 102,942,520$ and `EPS_KEY = 2^-15` (`1.91x` above Clopper-Pearson UCB `1.5988e-05` on `1 / 667,584`) by `(1535 * 102,942,520 / 2^47) / R_LB` (`H5-w17-uniform`, `H-cross-claw`).
  Applying the second-order Bonferroni inequality in $(\Omega, \mathbb{P}(\cdot \mid E_{\text{full}}))$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ yields:
  $$P(Z_i \ge 1) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{94000794062943225}{6817030984802762752} \approx 0.01378911.$$
- **Independent-window amplification & 25-way Hoeffding out-of-sample verification (`P(E_succ) >= 0.392 - 0.001 = 0.391 > 0.39`):** Setting `delta = 2^-40` (`delta_b = 2^-45` per event counter, 25-way union `25 * 2^-45 = (25/32) * 2^-40 < 2^-40`), external evidence analysis verifies that our fixed a-priori compile-time window limit `K4_BW = 17 << 69 = 10035028776097996079104` strictly exceeds the analytical requirement `BW_REQ`:
  $$\lambda = \frac{-\ln(0.608 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad B_{W,\text{req}} = \lceil \lambda / \mu_w \rceil = 10031007107104143921665 \le K_{4,\text{BW}} = 17 \cdot 2^{69} = 10035028776097996079104,$$
  yielding unconstrained online collision probability `>= 0.392121 + 2^-40 > 0.392 + 2^-40`. Independently, by Hoeffding's inequality on independent capped event counters `e_{i,b} in [0, EV_MAX[b]]` with out-of-sample Maurer-Pontil population-mean UCB `MU_E[b]` (`H-global-cost-transfer`), `HB_E[b] = ceil(K4_BW * MU_E[b] + EV_MAX[b] * sqrt(K4_BW * ln(2^45) / 2))`, and every one of the 25 global budgets `GB_E[0..24]` produced inside Stage-3 `stage3_sel` (`L891-L902`) strictly satisfies **`GB_E[b] >= HB_E[b] + EV_MAX[b]`** (`min slack = +0.11%` across all `25` coordinates, enforced directly in `k4_drive` `L878-L890`):
| b | Event | `max_sel` | `sum_sel` | `GB_E` (`stage3_sel`) | `HB_E + EV_MAX` |
|---:|---|---:|---:|---:|---:|
| 0 | `e0 (ws retry)` | 1088 | 519713 | **1648961514393112535893224** | 1645744719776952986002597 |
| 1 | `e1 (i1 step)` | 57010 | 217453359 | **547927738866150005522102968** | 546266826481062115260856942 |
| 2 | `e2 (R iter)` | 56723 | 198188559 | **500651934315329213337500013** | 500095659082104289584968883 |
| 3 | `e3 (R entry)` | 386 | 1436394 | **3709222010947194696237523** | 3622645388356124769872464 |
| 4 | `e4 (hg entry)` | 153338 | 584855991 | **1474496382375699085418213881** | 1470141750797009667518234508 |
| 5 | `e5 (hit base)` | 452945 | 1725822762 | **4349091964788091724270917275** | 4336386810074565999072794921 |
| 6 | `e6 (i1 W1 miss)` | 185657 | 706349147 | **1780701026721621210592133120** | 1775587956698264325000343661 |
| 7 | `e7 (hit qv/s2)` | 148801 | 553615176 | **1396757251259102035152379401** | 1392791748988827138712979560 |
| 8 | `e8 (hit em ins)` | 114663 | 469469766 | **1181571577190902141244540931** | 1177339681150809503782746839 |
| 9 | `e9 (hit evict)` | 56693 | 211556094 | **534355320797188111902771523** | 532669362490922173173095368 |
| 10 | `eA (qins)` | 296978 | 1105346652 | **2787331386218379806882734940** | 2779612655853373363719687723 |
| 11 | `eB (il)` | 111990 | 409598364 | **1033877096745982247775106868** | 1031350082514433562516844624 |
| 12 | `eC (cl)` | 707 | 2059153 | **5379836255887952273474619** | 5338635309312575637203545 |
| 13 | `eD (dr entry)` | 54084 | 198620031 | **501069054398166942932332236** | 499624012728551238775151171 |
| 14 | `eE (claw base)` | 70208 | 260128216 | **656208622160376749648591016** | 654203596003044896047804972 |
| 15 | `eF (claw F9+)` | 5318 | 19970373 | **50662168620570972715490174** | 50415984573900610092111095 |
| 16 | `eG (kd probe)` | 2507 | 9559047 | **24531585776826691629355300** | 24385119927654051322685796 |
| 17 | `eH (ke/k4q)` | 1536 | 6291456 | **15908264563296288081184481** | 15775065236722712693613447 |
| 18 | `eI (k4 tail)` | 40426 | 163228284 | **410717332685434717850350153** | 409419139054078013393256806 |
| 19 | `eJ (kf entry)` | 1516 | 5701479 | **14457436068234376018659018** | 14370161208059894295510480 |
| 20 | `eK (kf j-hit)` | 351 | 1191540 | **3099932107030467392307627** | 3030578690550518745503751 |
| 21 | `eL (kf kw_m)` | 429 | 1106358 | **2911937014719651076112899** | 2880053258943862166860662 |
| 22 | `eM (kf 2*m.h)` | 10 | 8384 | **111169303160210612813868** | 40140115121798665588152 |
| 23 | `eN (i1 W2 miss)` | 54963 | 208866525 | **527308297787877410132263337** | 525765262692196901830790060 |
| 24 | `eO (qins QW miss)` | 86161 | 317548525 | **801477710138851315610125547** | 799059236393742893051218754 |
  Subtracting `25 * 2^-45 < 2^-40` (25-way Hoeffding budget stops) leaves online collision probability `>= 0.392121 > 0.392`, and subtracting `eps_prep <= 0.001` leaves **`P(E_succ) >= 0.391 > 0.39`**.
- **Exact Theorem 4.1 global online primitive totals `N_online[0..17]` (from `K4_BW`, `GB_E[0..24]`, and the `25 x 18` static matrix, independently verified by Appendix E.3):**
  - **`N_online[0] (c0 (a16)) = 116582527167115992581304121996`**
  - **`N_online[1] (c1 (o16)) = 103448705070456064894995920448`**
  - **`N_online[2] (c2 (s16)) = 92827118732468765298933517159`**
  - **`N_online[3] (c3 (a32)) = 50962883796476931895973580944`**
  - **`N_online[4] (c4 (b32)) = 93865413775439251437039576109`**
  - **`N_online[5] (c5 (e32)) = 20404430840887548199685200837`**
  - **`N_online[6] (c6 (o32)) = 32543043019256015547403148268`**
  - **`N_online[7] (c7 (a64)) = 10651430290621219083052599777`**
  - **`N_online[8] (c8 (v64)) = 13138776085431109017455294165`**
  - **`N_online[9] (c9 (b256)) = 2113851806465170386974670388926`**
  - **`N_online[10] (cA (a256)) = 8703520056127873557956900214`**
  - **`N_online[11] (cB (e256)) = 41959942541063684051880953148`**
  - **`N_online[12] (cC (o256)) = 11382978626539325365423491`**
  - **`N_online[13] (cD (s256)) = 64221057273130183267385047267`**
  - **`N_online[14] (cE (z256)) = 8332657812860116355485999254`**
  - **`N_online[15] (cF (v256)) = 255174264158005914146757386`**
  - **`N_online[16] (cG (br)) = 83100118154827077001372331525`**
  - **`N_online[17] (cH (oh)) = 1871300120713533761520960`**

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`, `hashsmash-operation-gate-caps-v7.json`)
Every category in `gate-ledger.json` is an exact, non-overlapping worst-case bound derived deterministically from `k4_drive`'s enforced `GB_E[0..24]` and `K4_BW` via Theorem 4.1 or proved deterministically worst-case:

| Ledger Item | Count Basis | Published Cap (`v7`) | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_add16` (`c0`) | `program_enforced_limit` | `add[16] = 74` | `116582527167115992581304121996` | `8627107010366583451016505027704` | `1.05%` |
| `online_ord16` (`c1`) | `program_enforced_limit` | `unsigned_compare[16] = 61` | `103448705070456064894995920448` | `6310371009297819958594751147328` | `0.77%` |
| `online_sel16` (`c2`) | `program_enforced_limit` | `select[16] = 48` | `92827118732468765298933517159` | `4455701699158500734348808823632` | `0.54%` |
| `online_add32` (`c3`) | `program_enforced_limit` | `add[32] = 154` | `50962883796476931895973580944` | `7848284104657447511979931465376` | `0.96%` |
| `online_bit32` (`c4`) | `program_enforced_limit` | `xor[32] = 32` | `93865413775439251437039576109` | `3003693240814056045985266435488` | `0.37%` |
| `online_eq32` (`c5`) | `program_enforced_limit` | `equal[32] = 63` | `20404430840887548199685200837` | `1285479142975915536580167652731` | `0.16%` |
| `online_ord32` (`c6`) | `program_enforced_limit` | `unsigned_compare[32] = 125` | `32543043019256015547403148268` | `4067880377407001943425393533500` | `0.50%` |
| `online_add64` (`c7`) | `program_enforced_limit` | `add[64] = 314` | `10651430290621219083052599777` | `3344549111255062792078516329978` | `0.41%` |
| `online_varshift64` (`c8`) | `program_enforced_limit` | `variable_logical_shift[64] = 1,163` | `13138776085431109017455294165` | `15280396587356379787300507113895` | `1.86%` |
| `online_bit256` (`c9`) | `program_enforced_limit` | `xor256 = 256` | `2113851806465170386974670388926` | `541146062455083619065515619565056` | `66.04%` |
| `online_add256` (`cA`) | `program_enforced_limit` | `add-mod-2^256 = 1,274` | `8703520056127873557956900214` | `11088284551506910912837090872636` | `1.35%` |
| `online_eq256` (`cB`) | `program_enforced_limit` | `equal256 = 511` | `41959942541063684051880953148` | `21441530638483542550511167058628` | `2.62%` |
| `online_ord256` (`cC`) | `program_enforced_limit` | `unsigned-order256 = 1,021` | `11382978626539325365423491` | `11622021177696651198097384311` | `0.00%` |
| `online_sel256` (`cD`) | `program_enforced_limit` | `select[256] = 768` | `64221057273130183267385047267` | `49321771985763980749351716301056` | `6.02%` |
| `online_ctz256` (`cE`) | `program_enforced_limit` | `ctz[256] = 1,526` | `8332657812860116355485999254` | `12715635822424537558471634861604` | `1.55%` |
| `online_varrot256` (`cF`) | `program_enforced_limit` | `variable-rotate256 = 6,144` | `255174264158005914146757386` | `1567790678986788336517677379584` | `0.19%` |
| `online_branch256` (`cG`) | `program_enforced_limit` | `conditional-branch256 = 1,532` | `83100118154827077001372331525` | `127309381013195081966102411896300` | `15.54%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `5218214963570957961284600` | `33266120392764857003189325000` | `0.0041%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `40000000` | `255000000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `77371252457590643248429552` | `493241734417140350708738394000` | `0.0602%` |
| `target_compressions` (`GB_E[0] + 2*GB_E[22] + 2^75 + H_SEL`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `1909079052576490935518528` | `128162204036617565974165340224` | `0.0156%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`819480211508757448325756355908031`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 520 + 150000 = (10035028776097996079104 + 1) * 520 + 150000 = 5218214963570957961284600` word-RAM operations (deterministic worst-case `115,315 <= 150,000` one-time `Attack.__init__` zero-fill + `486 <= 520`/window outer loop in `k4_drive` `L878-L890` + `231 <= 520` worst-case exit, maintaining all 25 accumulators inside fixed `RM[A.gb..A.gb+24]` with zero heap allocation; conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 40000000` (`K4_SETUP = 30,478,435 <= 40,000,000`, including explicit metered zeroing of all `23,600` words of `RM` and `191` ROM stores, `0` compressions, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 4096 * 2^74 + 2^51 + 2576253549040 = 77371252457590643248429552` (covering Stage-1 SFS + Stage-2 `id=351` + Stage-3 exhibited pure-`Mach` `stage3_sel` `L891-L902`: `4,096` windows under `EV_SEL` + `<= 455 <= 520`/win running max/sum + `1,279 <= 4,096` final exit & pure-`Mach` integer `(EV_MAX, GB_E)` reduction + `115,470 <= 150,000` `Attack.__init__ + a.Z(25)`, zero floats, charged at `K = 6,375`).
- `target_compressions = (GB_E[0] + 2 * GB_E[22]) + 2^75 + (4,096 * 3,000) = 1871300120713533761520960 + 37778931862957161709568 + 12288000 = 1909079052576490935518528` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(819480211508757448325756355908031 / 59,073)) = 93.486196888406` (`-0.350166` full bits below live frontier `7178e6ba` at `93.836362980234`); `preprocessing_log2 = ceil_12(log2(495777947449896254925717126544 / 59,073)) = 82.795397592407`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `C()`, `D_ = 32,768`, `GATE = 1,536`, or fixed finite constants (`26`, `28`, `32`, `128`, `130`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with RAM accumulators `RM[A.gb..A.gb+24] <= GB_E[0..24]`. Whenever `k4_drive` terminates with `A.u == 1`, `kf` has verified `m.h(s.V, wm) == m.h(s.V, w2)` with `w2 = (wm + KD) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` (at `RM[A.ma..A.ma+3]`) and `Msg_B = M0 || w2` (at `RM[A.mb..A.mb+3]`) via `_p`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **9** score-critical heuristics (mirroring `claim.json` verbatim; contiguous public panel seeds without cryptographic `holdout_nonce` are explicitly disclosed in every empirical heuristic and in Appendix E):
1. **`H1-stamp-gatefull` (score-critical):** Stage-3 selection-frozen 25-event cap `EV_MAX = (1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563)` retains `1,024/1,024` full `1,536`-claw held-out windows (`0` guard violations across all `13,315` windows), giving finite-sample distribution-free Bonferroni-37 Clopper-Pearson `R_LB = 0.99200857` and Maurer-Pontil Empirical Bernstein UCBs `MU_E = [164, 54436, 49835, 361, 146501, 432125, 176939, 138793, 117323, 53081, 276991, 102775, 532, 49788, 65192, 5024, 2430, 1572, 40799, 1432, 302, 287, 4, 52393, 79627]`. *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Four-carrier pairwise-disjoint (`C0..C3`) parity-01 tail priced from `1,536` participant runs of shipped entry-weighted `_rm` (`503,316,480` K4 trials across `C0..C3` and all 8 kept FIBs, `56,646` verified collisions, `14,204` class-01, `disjoint_ok = 1` on all 1,536/1,536 runs, Bonferroni-37 heuristic Student-t LCB `df = 1,535` `p_tail = 2^-74.390760`, diagnostic 100k bootstrap `2^-74.390826`); 14 organizer Docker KATs (`r39-mate-01..14`) re-execute the identical `_rm` code on fresh organizer-injected seeds. *Limitation:* Student-t interval relies on normal-approximation sampling stability rather than a finite-sample distribution-free bound, and SMC samples random recovered `cv` and unconstrained `a0` rather than conditioning directly on `scr_cw9_m`-screened walk `cv` and `_ma(ze)`-constrained `a0`.
3. **`H3-advice-construction` (score-critical):** Complete 3-stage exhibited pure-`Mach` offline construction of the `<= 1,024 B` nonuniform advice plus BOTH `EV_MAX` and `GB_E` (`nonuniform_advice_log2_bytes = 10.0`, fixed a-priori `K4_BW = 17 << 69`) — combining Stage-1 ePrint 2026/1120 Table 21/23 39-round SFS solver (`2^42.545` compressions in `< 200 KiB` RAM; `id=351` witness verified as `sfs_collision = 1`), Stage-2 non-circular static-RAM `id=351` search (`stage2_id351_search` at `L443`, `< 2^45 << 2^50` aux ops, `0` compressions), and Stage-3 exhibited pure-`Mach` `stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration under `EV_SEL` (`L891-L902`, zero floats, `H_SEL = 12,288,000`, `AUX_SEL = 2,576,253,549,040`; ZERO attack constants depend on external validation panels `HOLD`/`EN`/`equal-G`/`mate-1536`) — is unconditionally charged at **`2^75 + H_SEL` literal `sha256-r39` compressions + `4,096 * 2^74 + 2^51 + AUX_SEL` aux word-RAM ops** (`> 2^32x` above Table 23; exploratory heuristic offline failure allowance `eps_prep <= 0.001`) plus deterministic static-RAM startup `K4_SETUP = 30,478,435 <= 40,000,000` (`0` compressions, `preprocessing_log2 = 82.795397592407`). *Limitation:* the full `2^40`-step Phase-1A + `2^74`-step Phase-1B Stage-1 search (`stage1_sfs_search` + `_V`, Section 2.6) is not executed to completion inside the bounded 20s container (`r39-transplant-claw` meters its per-iteration cost separately from verifying the Stage-1 SFS witness `sfs_collision = 1` and running Stage 2 on that verified witness with zero Stage-2 advice inputs); `eps_prep <= 0.001` is an exploratory heuristic rather than a formal proof; organizer KATs return `0` pairs with untrusted observations (executable consistency only).
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W7` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor `id=351` byte-uniformity test (`14,098` `F8`-valid entries, Bonferroni-4 `p > 0.04`, Section 2.3a).
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 26 nonzero mate offsets across all 192 `MV=0x1a400000` groups covering the FULL 4-carrier union `P_4c` (`|P_4c| = 73,216`, `|D_4c| = 11,428,043`, `0` zero-`Delta` hits, worst single-offset `125,952 / 2^32` at `dd = 0x00400000`, exact 7-mate `eps_mate/2 = 881,664 / 2^33` across all same-carrier and cross-carrier mate pairs in `C0..C3`, divided by `R_LB`) + 1,536-run `_rm` tracing (`0 / 7,400` `F8`-passing mates past row 19 across `80,012` mates).
6. **`H-cross-claw` (score-critical):** Conservative ceiling `EPS_KEY = 2^-15 = 3.05e-5` on cross-claw rounds `18..19` survival (`D_cross = (1535 * 102,942,520 / 2^47) / R_LB`, using deterministic pointwise `M_EN = 102,942,520`), backed by 1,536-run `mate-1536-v19` (`xa18 = 333,637` vs `xu18 = 333,347`, `xa20 = 1 / 667,584`, `xu20 = 6 / 667,584`, exact finite-sample distribution-free Bonferroni-37 Clopper-Pearson UCB `1.598799e-05`, `1.91x` headroom below `2^-15`).
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of distribution-free Maurer-Pontil `MU_E = [164, 54436, 49835, 361, 146501, 432125, 176939, 138793, 117323, 53081, 276991, 102775, 532, 49788, 65192, 5024, 2430, 1572, 40799, 1432, 302, 287, 4, 52393, 79627]` into the 25-way Hoeffding hard-budget ledger `GB_E[0..24]` (`delta_b = 2^-45`, union `25 * 2^-45 < 2^-40`) mapped via Theorem 4.1's exact static `25 x 18` matrix to `N_online[0..17]`, backed by 0-op C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 131,072-claw distribution-free Maurer-Pontil lower bound `EN_LB = 3511173.68` (`F8/TOT = 0.07032631` vs `9/128`, deterministic range `[0, 102,942,520]`) to fresh production claws conditioned on `E_full`, backed by `8,192/8,192` full windows under `EV_MAX`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `8,192`-`w` (`8 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (heuristic Bonferroni-37 Student-t UCB `R_EQ_UB = 0.024907`, worst FIB `hi = 2`, contributing `(R_EQ_UB / 2) / R_LB`) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute `experiments/r39joint_k8_f9syn_k4.py` (`65526 B <= 65,536 B`, SHA-256 `f9eb243668e6939634130a158c4a16646122dd968cb806fefa43eb290b2680b5`) inside the organizer's isolated Docker container under fresh organizer-injected seeds (returning `0` message pairs, establishing executable consistency only):
- **`r39-transplant-claw`:** Trial 0 emits 16 keys (`sfs_collision = 1`, `stage1_ops = 8406`, `stage2_ops = 208759`, `stage2_cnt = 3`, `groups = 104`, `classes = 832`, `blocks = 130`, `unique_pref = 29,788`, `kept_fibs = 8`, `k4_mem_bytes = 1037200`, `k4_setup = 30478435`, `sample_valid = 16`, `sample_w9_ok = 16`, `sample_trail = 16`, `planted_16 = 16`, `planted_6fib = 8`) and asserts live Stage-1/Stage-2 bounds (using diagnostic `AM_` inside `# KAT HARNESS`), `RM[o2+12..15]` Stage-2 advice output, `0` setup/Stage-2 compressions, `K4_SETUP <= KS`, and `K4_MEM <= 2^20`. Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack`, `k4_drive`, and `stage3_sel` under actual production `screen = 1` and 25-event `EV_MAX`/`EV_SEL`: Trial 0 (`win = 2^17`, `off_inv_ok = 1`, `drive_ok = 1`, `planted_16 = 16`, live `stage3_sel` check for BOTH `EV_MAX` and `GB_E`), Trial 1 (`win = 2^18`, `stamp_ok = 1`), Trial 2 (live `F8` density check), Trial 3 (live distinct-key `equal-G` co-hit check).
- **`r39-mate-01..14`:** 14 independent organizer-seeded paired entry-weighted 4-carrier disjoint SMC runs (`C0..C3`, `327,680` K4 trials across all 8 kept FIBs + `65,536` PUB trials/run, asserting `disjoint_ok = 1` and emitting `log2_tail = log2(p_c01)`) with mate tracing and cross-claw checks.

---

## 8. Attribution and Lineage

Builds directly on:
1. **`7178e6ba-c29b-46fd-9232-5cf9c6d4fc7d`** (`mooselumph/hashsmash-pareto/sha256`, live `r = 39` frontier `93.836362980234`, our direct predecessor establishing the counter-free exception-free `Mach` architecture, static `event x 18` primitive matrix Theorem 4.1, fixed a-priori `K4_BW` + pure-`Mach` `stage3_sel`, and `< 1 MiB` total-allocated `RM[23,600]` billing);
2. **`ed3c6548-83fb-49e3-acea-dc684dc45ebe`** (`94.062600225259`, adopting its narrow-width `integer_caps_by_width[16/32/64/256]` gate-ledger methodology, `183`-gate branchless clamped 16-bit addressing, `select`-based shift/unpack lowering, and multi-carrier disjoint rounds `18..23` tail-union concept);
3. **`af429d1e-d8b3-4005-8e8e-d134dc37fd7e`** (`95.870829123984`, adopting its `id=351` witness and pure-primitive register-resident static-walk inspiration);
4. **`34f315ca-82ec-4ab8-93b9-c74f09dd6502`** (`99.072455903389`, `k = 8` transplant, `K4` prefix table architecture, `S6uv` stamp/gate-full Hoeffding ledger, and 16-KAT organizer harness);
as well as ePrint 2026/1120 Tables 21 & 23. All four prior Yukon submissions are explicitly declared in `dependencies.json`.

---

## Appendix A: Predeclaration, 0-Op 18-Primitive + 25-Event C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 8,000,001..8,000,003` (`3` full `win = 2^24` windows, `check=1` in Python vs `walk_engine_v19.c` under frozen `EV_MAX`).
   - **Stage-3 calibration realization (charged unconditionally under `EV_SEL` in `H_SEL` and `AUX_SEL`; charged `stage3_sel` consumes only the 0-gate `independent-uniform-random256` oracle with zero PRNG):** external harness realization `seeds 8,100,001..8,104,096` (`4,096` windows under `EV_SEL`, producing the exhibited `EV_MAX = (1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563)` and `GB_E[0..24]` from fixed a-priori `K4_BW = 17 << 69`).
   - **External out-of-sample held-out validation panel (Appendix E.1, uncharged evidence analysis):** `seeds 8,200,001..8,201,024` (`1,024` windows run directly under frozen `EV_MAX`; ZERO attack constants depend on this panel).
   - **External `F8` entry validation panel (Appendix E.2, uncharged evidence analysis):** `seeds 8,300,001..8,308,192` (`8,192` independent windows under `EV_MAX` x `16` evenly spaced claws `[0, 96, 192, ..., 1440]` = `131,072` real claws; ZERO attack constants depend on this panel).
   - **External 4-carrier disjoint tail validation panel (Appendix E.4, uncharged evidence analysis):** `1,536` independent participant runs of shipped entry-weighted `_rm` (`sha256("v19-mate-panel:r39-mate-XXXX:trial:0")`, `XXXX = 0001..1536`, `503,316,480` K4 trials across `C0..C3` and all 8 kept FIBs; ZERO attack constants depend on this panel).
   - **External 8-`FIB` exact entry-level `equal-G` validation panel (Appendix E.5, uncharged evidence analysis):** `8 x 1,024 = 8,192` i.i.d. `w` draws from `splitmix64` (`0x3510000015` on the original 6 FIBs + `0x3510000019` on `hi = 10, 778`; ZERO attack constants depend on this panel).
2. **Exact 0-op C-vs-Python parity (`walk_engine_v19.c` vs shipped `r39joint_k8_f9syn_k4.py` at full `WIN = 2^24, GATE = 1,536`):**

| Seed | 25-Event `e0..eO` (C == Python) | `CDIFF` / `EDIFF` | `cnt` | Claws `(1,536 x 3)` | `guard_fail` |
|---:|---|---|---:|---|---:|
| `8000001` | `(239, 53301, 50157, 353, 143572, 423864, 173733, 136073, 114599, 51943, 272056, 101576, 457, 49029, 63869, 4886, 2333, 1536, 39886, 1437, 350, 376, 2, 51508, 76562)` | `(0,)*18` / `(0,)*25` | `1,536` | `4,608 / 4,608` exact | `0` |
| `8000002` | `(22, 52718, 47947, 347, 141888, 418419, 171444, 133758, 114628, 51379, 267111, 98887, 403, 48301, 63389, 4870, 2371, 1536, 39840, 1366, 315, 353, 3, 50863, 76558)` | `(0,)*18` / `(0,)*25` | `1,536` | `4,608 / 4,608` exact | `0` |
| `8000003` | `(229, 52023, 45776, 339, 139255, 409974, 167311, 130673, 114594, 50237, 260748, 95904, 486, 46503, 61205, 4868, 2369, 1536, 39671, 1378, 275, 309, 4, 49012, 76040)` | `(0,)*18` / `(0,)*25` | `1,536` | `4,608 / 4,608` exact | `0` |

3. **Global guard maxima & Theorem 4.1 verification across all `13,315` full `win = 2^24` windows (`20,451,840` claws):**
   - `sel_4096` (under `EV_SEL_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 65, 191, 102, 89, 183, 51, 179, 41, 7, 1, 4, 4, 27, 1, 48, 1, 1, 1, 1, 47, 135)`.
   - `hold_1024` (under `EV_MAX`): `1,024/1,024` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 64, 191, 99, 90, 172, 46, 171, 39, 7, 1, 4, 4, 22, 1, 47, 1, 1, 1, 1, 45, 133)`.
   - `en_8192` (under `EV_MAX`): `8,192/8,192` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 68, 192, 102, 93, 182, 47, 177, 41, 8, 1, 4, 3, 27, 1, 49, 1, 1, 1, 1, 46, 133)`.
   - Theorem 4.1 linear bound `actual[k] <= lin_bnd(ev)[k]`: **`13,315 / 13,315` passed (`239,670` primitive checks) with `0` violations**, `min_slack = [828253, 699108, 428596, 79061, 244239, 185409, 189654, 6, 12991, 1961996, 121150, 70168, 0, 252042, 121, 649, 638360, 0]`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional `-0.30` bits beyond our conservative `df = 1,535` Bonferroni-37 LCB `2^-74.390760`, `time_log2` would be `93.79` — still strictly below live `#1` `7178e6ba` (`93.836363`). Similarly, relaxing `EPS_KEY` `16x` from `2^-15` to `2^-11` (`30x` above our Clopper-Pearson UCB `1.60e-05`) shifts `DIV` by `+0.017` (`+0.025` bits -> `93.51`, still `-0.32` bits below `7178e6ba`).

---

## Appendix E.1: Held-Out 1,024-Window 25-Event Records (`8,200,001..8,201,024`, `EV_MAX = (1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v19.c`):
```python
for sd in range(8200001, 8201025):
    rng = random.Random(sd)
    A = Attack(win=WIN, oracle=lambda: rng.getrandbits(256), check=0, k4=1, screen=1, wmax=EV_MAX, dm=Mach())
    A.run_window()
    # record A.ev() = (e0..eO) as plain base-36 integers, decoded via int(tok, 36) [1,024/1,024 reached GATE=1536]
```
One held-out window per line in sequential seed order `8,200,001..8,201,024` (25 comma-separated base-36 integers, decoded verbatim via `int(x, 36)`). Block SHA-256: `e1a93e83445121a7846b9185b57a41148ce3492f60e79656f46862df49e82777`:

```text holdout-1024-25e
s,137c,y6w,98,2xib,8n7h,3jrp,2qpz,2gfb,11p8,5h81,205m,bo,zbv,1anf,3q5,1t7,16o,umn,13y,7y,7t,0,11ws,1lys
8,14s0,11cv,9o,31an,8yif,3nr0,2vil,2gfp,13na,5qnc,24ol,f8,11bi,1cx0,3ox,1r1,16o,unx,11g,7m,4z,1,12sm,1mth
8f,144m,zg4,9h,2zn1,8u24,3m7a,2tea,2gfl,12t2,5m9q,22cf,dh,1076,1bgy,3r4,1vn,16o,us0,12a,81,8j,2,12f7,1n52
14,139l,yma,98,2xlx,8n93,3jaj,2qpw,2gep,11rl,5gxr,20uk,cn,z74,1a1e,3m7,1te,16o,unu,14d,8i,7d,3,11n2,1li4
38,15my,11pw,9y,33ww,95q9,3r2x,2yid,2gfj,14kd,5wqc,26il,fx,1231,1dz6,3wl,1rx,16o,um2,10l,7k,79,0,13wr,1pde
49,14ap,105a,9j,30cl,8uvg,3mg8,2tzt,2gfm,12ls,5nmo,23de,cz,10lv,1bvx,3q2,1ta,16o,uun,12q,8m,85,0,12hh,1n1g
3v,14m6,110l,9n,31f8,8yav,3o3k,2v7j,2gf8,137n,5pye,24df,dl,1180,1cqz,3tc,1vl,16o,uwr,12v,83,78,2,13b2,1n3s
u,15p6,140d,a1,34dj,981l,3s0l,2zde,2gfu,14sh,5y40,28oy,dm,12r2,1e9n,3vf,1tx,16o,uwo,12d,7q,7v,3,1459,1nwd
2l,15y1,14ou,a3,352s,99n4,3ssm,2zy3,2gg3,15eu,5zcs,296y,bb,137a,1evl,3ub,1rw,16o,uj9,10p,6w,68,3,14jr,1ntm
22,15v0,11s8,a0,34tm,98c0,3s2z,2z1g,2ggf,1530,5xzu,26q4,d9,12im,1elz,3tk,1wd,16o,utw,12f,8s,8a,4,14e0,1q08
4j,15xt,11wx,a3,34qa,98qk,3s82,2zxf,2gfq,14xo,5z8b,278h,du,12dw,1eeu,3uk,1sq,16o,ull,124,8e,81,2,149s,1qke
4,1684,12dx,a3,35as,99d4,3s0f,2zyi,2ggd,156p,5zc1,27ny,ff,12ly,1ejr,3r5,1tg,16o,un4,12p,8a,74,2,145j,1q3l
48,146o,116b,9h,306x,8v0s,3mp5,2tf7,2gf4,1310,5m8a,23md,c0,10p1,1brn,3lh,1ss,16o,uvr,112,8b,84,1,12p6,1l5k
8,15qy,12u1,a0,34h2,97ta,3rxk,2z3e,2ggj,14yp,5xuh,27j3,eh,12o9,1ehx,3va,1u1,16o,uwc,13n,8b,8y,2,149l,1oum
6d,15ez,11vm,9x,33jh,955u,3quw,2y78,2gg0,14dr,5vz1,26fo,ds,11yk,1drm,3s5,1u4,16o,upn,12u,87,89,3,142u,1oyf
7,15bx,11at,9w,339a,94eu,3qlu,2xvj,2gfd,148z,5vht,25y7,cr,11oj,1dfr,3op,1rd,16o,upc,12z,7w,6v,2,13y7,1pi9
88,15bk,10w8,9v,3392,94l1,3qqr,2xlp,2gfy,14hf,5ut8,25ik,dy,11lm,1djp,3se,1tu,16o,uxb,13p,8j,88,2,13zv,1pna
47,15oy,11q6,a1,344d,97cr,3rnk,2zbr,2ggd,14lg,5y3k,2723,dy,127d,1eac,3uz,1tz,16o,uvh,14z,8t,8n,1,143e,1qct
2n,15s7,12x7,9z,3459,96wf,3ri8,2yr2,2ggi,14lx,5x4a,27fh,fh,12d2,1e3m,3wq,1t5,16o,uw7,139,82,6z,2,13zp,1o97
1,14vq,zh5,9p,31sx,8zto,3o6k,2vs7,2gfh,13o4,5r1o,23rr,fj,10xz,1cqc,3uu,1q0,16o,usx,12m,7x,67,0,135f,1pcp
6r,14nh,11i2,9k,30zk,8x9c,3n3g,2uat,2gfd,13fr,5odq,247t,hi,10tc,1c30,3rg,1u0,16o,uoj,13l,8c,7v,3,12g8,1lgn
h,150w,11cx,9t,32k0,92o0,3q0d,2wyu,2gg3,1473,5tiq,25h0,db,11mt,1d71,3si,1sd,16o,upi,148,83,6a,1,13mm,1oa2
2u,14tq,10mf,9p,31nc,9028,3okp,2vrv,2gfs,13u7,5reh,24fn,eu,11c4,1d2t,3sg,1su,16o,umh,12j,83,7h,1,139x,1o2g
n,142b,10on,9g,2zh0,8t6t,3lky,2t3k,2gfh,12hx,5lx5,23a5,ec,109q,1bcc,3p9,1rp,16o,ur9,13o,8t,9g,0,126f,1lmy
h,1522,11ho,9r,329b,9217,3pdy,2wcy,2gg4,148d,5skd,259j,d0,11k8,1d8l,3r9,1v0,16o,upq,14e,8k,61,1,1365,1npo
s,16wi,14fj,ac,378e,9ftv,3urg,32n1,2ggf,163o,653v,2alf,fd,13vt,1g2n,3xj,1ry,16o,uwa,12l,8r,7h,1,14xo,1qoa
5p,15d1,12xq,9w,3386,93k5,3q5v,2xu4,2gg7,13sl,5v20,26xu,cn,12bw,1dyg,3u5,1s0,16o,ux9,123,87,6i,1,13nn,1nbw
5f,1743,12mp,ae,37v5,9hkp,3vn3,337y,2ggo,16e6,65xi,29gs,gb,13o5,1gb6,3x1,1t3,16o,uk7,13i,7m,4p,1,1583,1ssv
13,14dt,110n,9l,30ti,8xbp,3nor,2um1,2gfx,137a,5onx,2411,dc,10jz,1c2q,3mz,1so,16o,upx,11o,6y,73,3,131n,1m8v
4l,142z,zir,9h,2zy2,8tz4,3m48,2tfl,2gf6,12kc,5mb7,22gz,dk,1024,1bfm,3on,1t9,16o,uhe,11x,8j,7t,5,12i3,1n1f
56,14xc,1126,9s,32en,9199,3paa,2wo7,2gg5,13oz,5sqo,254h,dh,11de,1d2u,3rr,1t5,16o,uu4,13k,85,64,2,13kc,1o5g
2o,13pt,zyk,9f,2yw4,8r79,3ky6,2ssh,2gf2,124s,5lfm,22mc,d0,zwt,1b2d,3kf,1sw,16o,usl,12p,8o,7t,6,121j,1m26
41,15wv,13co,a1,34h7,98aa,3roq,2zd3,2ggc,14kk,5yas,27yb,fk,12qw,1ekc,3qq,1s0,16o,uom,11x,85,7e,2,13yl,1op0
49,14iv,12gm,9n,315q,8xsx,3nyg,2v5g,2gg2,13ab,5pxc,259d,d5,11e2,1ckz,3pi,1rs,16o,uom,12w,86,8a,3,137k,1lfx
57,14se,12lt,9q,31yz,8zqc,3okg,2w4j,2gff,13n1,5rvb,25xm,e3,11i0,1cr4,3rx,1wt,16o,ulw,13g,81,9i,2,13fl,1md6
k,1546,10y5,9r,32fi,91f4,3p2n,2wd8,2gfw,13w4,5s53,24uu,eb,11li,1dgt,3sv,1tk,16o,urm,123,8i,8n,4,136g,1o5j
2v,141i,zum,9h,2zmu,8sq0,3lnb,2teq,2gfy,12bj,5mpw,22pz,cp,10ni,1c51,3rk,1t2,16o,unz,13q,8d,a6,3,12e0,1mrh
a,15gf,122b,9w,337j,93xz,3pth,2xv6,2gg2,14b1,5vdd,26d4,fr,11wv,1dlk,3wd,1t1,16o,ul1,134,89,6q,3,13lu,1oet
s,15r9,121b,9z,34ci,97fd,3rtc,2yri,2gg1,14vs,5x1j,26xl,gd,12cg,1eav,3rt,1u1,16o,uxe,11y,87,73,0,148l,1p9a
2g,13mz,109o,9b,2yei,8pxd,3k63,2rm9,2gfd,1298,5j2v,224q,dm,zy6,1b15,3ku,1r3,16o,urg,10y,86,7t,2,11se,1kl3
6y,15kc,10oq,9y,33t0,95sy,3r11,2yh3,2gfr,144y,5wi9,25yo,dw,127b,1ear,3vm,1sv,16o,ulb,12k,7u,6o,1,13wy,1qxa
e,14jw,10pw,9m,30wz,8xad,3n7c,2uvl,2gg6,1313,5paq,245t,f5,10v9,1c83,3qg,1tj,16o,uv2,11s,8m,76,1,12u2,1n56
3,13kg,yp9,9b,2ybo,8pqu,3kd9,2rnz,2gf5,12dh,5j10,213h,bd,zhc,1alu,3l7,1s2,16o,upg,11c,7h,70,3,11yh,1mgc
5,14wc,10ez,9q,31vy,8zs6,3ofl,2w2j,2gg4,13ky,5rm8,249p,dm,111j,1cmx,3nz,1sl,16o,uta,11y,82,76,4,139c,1odn
g,1569,11ph,9t,32ns,92kl,3pkn,2wz1,2gfy,13z4,5tme,25n9,di,11kg,1d84,3t7,1sq,16o,ukt,116,8d,7y,0,13ei,1nxo
h,13vi,zyy,9f,2zc3,8tch,3lzs,2sud,2gfg,12s6,5lh4,22i1,au,101e,1b8d,3m2,1s5,16o,usd,13s,87,6c,2,12ew,1lxj
3x,14kc,10wf,9m,30uu,8xk9,3nfr,2uva,2gg3,133p,5p8m,249s,f6,10yp,1c9e,3qr,1w8,16o,uor,11v,8b,77,3,12kw,1mw3
1o,154l,12uo,9r,32lq,92c4,3pq3,2wdh,2gg3,1464,5s86,269g,ek,11m0,1czf,3u3,1ug,16o,uub,13j,8e,96,4,13iq,1md1
1p,1289,xjo,8v,2ujx,8erc,3fuy,2mut,2gej,10jz,59jx,1xwm,e1,xs3,18e1,3hm,1rx,16o,uqo,11u,8c,7a,1,10ho,1iw0
r,15ng,141c,a0,34ao,96vz,3rew,2z30,2ggg,14cf,5y15,28ef,dt,12pb,1e9u,3sk,1rl,16o,ul0,12p,81,5t,1,14c7,1nl3
4q,155h,12dk,9u,32t3,93aa,3q3m,2xae,2ggm,142y,5ty6,26es,ec,11yp,1di5,3pm,1sm,16o,umx,11q,82,74,3,13qc,1ngl
k,148e,10al,9j,308i,8vxm,3myq,2u1b,2gfi,134i,5nqn,23ei,cv,10ew,1bsm,3qt,1qi,16o,urz,12e,7o,74,3,12o8,1mw8
k,13mv,yab,9b,2yqx,8qjf,3ku7,2rm2,2gfc,12b1,5ims,20uz,ek,zgo,1avj,3n7,1qv,16o,uqi,12i,8x,98,1,123h,1mld
2p,1463,108n,9h,302q,8uma,3mf7,2te9,2gfn,134e,5me9,22yx,e9,10gg,1bmz,3qc,1tu,16o,upe,12v,7t,6h,0,12jm,1m6a
5y,146q,10tr,9i,30aa,8va6,3mwi,2tpb,2gfq,132s,5n30,23g0,d9,10nv,1c0q,3q6,1u4,16o,uuh,13k,8r,7b,1,12qn,1lyz
27,15v0,13be,a1,34w0,9910,3sme,2zcv,2gg0,152u,5yfn,27y9,cq,12dq,1dxw,3s9,1r8,16o,usp,12q,8j,6w,2,14gv,1oqi
14,14z9,11nl,9r,32iy,91si,3pqi,2wd1,2gfy,140l,5she,258r,ek,11gg,1d19,3ti,1vc,16o,uoz,12c,7w,93,2,13no,1nf2
3f,15ik,1261,9w,33qm,95wl,3r19,2xv9,2gfv,1504,5vgm,26g6,di,11wk,1dqt,3rr,1sv,16o,uq0,13x,7y,7h,1,13u6,1oih
o,13pj,10hx,9c,2yl5,8qfz,3ko4,2rwy,2gf0,12f6,5jh5,22e3,ee,101b,1b00,3mm,1rq,16o,umr,12t,7f,5z,2,11yp,1knq
2d,14fm,10x9,9j,30nh,8vzw,3mzj,2u00,2gfm,12rl,5nto,23q5,e1,10qm,1bzv,3sy,1sh,16o,uq6,12c,8g,8j,1,12oi,1m7l
5w,136m,zpe,98,2xe2,8mut,3j5x,2qpx,2gf4,11ka,5hc1,21dl,cb,zh8,1abt,3n8,1t1,16o,uut,141,8a,6s,3,11nt,1khw
25,154i,11xx,9s,32u4,9324,3q3e,2wni,2gfz,14is,5t3b,25yt,fk,11ij,1d2f,3ry,1pn,16o,up6,12n,8h,81,2,13te,1nr0
6n,155p,10hr,9t,32kh,9219,3pb4,2wxs,2ggc,141n,5tif,24ux,g4,11fi,1d89,3v8,1us,16o,uwy,13e,8n,9d,3,13ct,1p5g
r,14qw,114u,9p,31oo,8yxn,3o7k,2vs4,2gft,135x,5r4a,24nb,do,115q,1ckd,3u9,1qs,16o,us9,13o,89,7c,0,134r,1ngn
1u,14m4,10pz,9m,311v,8y9w,3o00,2uwu,2gfx,13hq,5pe1,23zb,dl,10yo,1cfq,3nf,1rn,16o,uqt,127,7z,79,4,12v0,1mzt
15,16o8,12sw,ac,36on,9f18,3up4,32mv,2gg2,15ly,64ry,29f8,da,13ft,1fky,3uf,1t6,16o,uno,147,8u,7w,3,14s6,1sg3
3g,15yv,11z6,a1,34qz,97zp,3rpq,2zdi,2gfm,14tt,5ykd,277w,ge,12gc,1eg6,3w3,1pt,16o,upq,148,9f,7l,2,142s,1q57
8,16co,130y,a6,35ye,9c4m,3tjb,30vd,2ggb,15ad,6180,28n6,ew,137m,1fcq,3tw,1r5,16o,uu9,112,84,8v,0,14px,1qg7
y,13pj,zci,9c,2ymk,8qg1,3kjc,2rwp,2gew,126l,5jf6,21hv,dp,zsz,1az1,3lz,1qu,16o,uol,11k,7x,4z,1,120d,1ln4
9f,16kg,12xz,ab,36l7,9e94,3upr,32ba,2gg0,15nw,64g2,2980,ec,1385,1fmp,3ti,1u8,16o,usu,13m,8n,98,6,154f,1rys
k,1419,zxg,9e,2zj0,8t62,3log,2sii,2gfx,12wl,5ki5,223l,e6,1034,1b9y,3lq,1t5,16o,uq1,12p,8t,89,3,129c,1ld8
3g,14dt,10ge,9k,30nm,8x4j,3nl4,2uaf,2gg1,13la,5o72,23id,c4,10qd,1c12,3rk,1si,16o,v2c,16h,99,89,3,12wd,1mnu
1a,153c,11m2,9s,32ka,92cb,3pkc,2woc,2gfx,144n,5t7e,25di,ds,11m5,1d96,3vs,1sv,16o,uoo,12p,87,6n,2,13hm,1nr5
1a,159i,1433,9v,32y9,92zu,3pqk,2xle,2gfn,146e,5ukr,27o6,fp,121y,1dc0,3p4,1rk,16o,uwb,12m,7u,6q,1,13mc,1m27
5r,155j,113h,9s,32gs,929j,3pdc,2woq,2gfo,1409,5sw3,2521,dc,11mr,1dd8,3vz,1su,16o,utf,11o,7v,7b,1,139r,1o72
1j,14nw,10mq,9n,31e7,8z4g,3o4p,2v68,2gfw,13vc,5pqe,243p,ct,10vb,1c8l,3ok,1s9,16o,uom,141,7z,89,2,1331,1nke
75,15fh,11p4,9x,33qk,95ed,3r39,2y64,2gfm,14a2,5vx8,268x,c5,1225,1dz2,3tn,1t3,16o,urz,12e,8k,7i,3,145p,1p1x
23,15so,124c,9z,34c0,97jt,3rgb,2yqd,2gge,14x0,5x9u,26og,e4,120u,1dz4,3t9,1s2,16o,uom,124,84,7p,2,142e,1p1v
4,14kw,zsk,9m,315s,8yej,3o2o,2uwn,2gfs,13lj,5plj,23en,c7,10vr,1cg1,3sq,1v3,16o,ur5,122,7n,5s,3,1302,1ob5
3g,13rc,yzy,9d,2z3m,8scy,3lul,2s85,2gf7,12qo,5k69,21m3,c2,zw7,1b7k,3r8,1t5,16o,uyb,116,7h,7p,4,12hq,1mma
cg,16ud,12ma,ad,37c4,9g4y,3v90,32xn,2ggb,162t,65l1,29hb,en,13bk,1fqr,3v0,1qo,16o,un8,131,7m,63,1,15ay,1swa
4j,14up,10zz,9o,31az,8xnc,3n27,2via,2gfo,13ba,5qo4,24rz,fe,115h,1co7,3sp,1rh,16o,v03,12b,7t,7f,1,12fn,1nik
9p,164p,13o4,a7,35ji,9be6,3ti7,315k,2gg5,1532,624l,291z,bp,137p,1f3q,3xd,1u6,16o,ur0,12v,87,7m,1,14n8,1psn
4q,130s,yw0,95,2x2n,8m9h,3j6n,2pw6,2gfc,11iu,5fdp,20b3,d0,z2s,1a16,3l3,1tg,16o,uw8,11g,7s,7f,1,11kj,1k6w
1g,161l,14vh,a3,34yi,98wg,3s3l,2zyu,2gfs,14hh,5zfl,29cd,g1,131o,1emk,3se,1sb,16o,utx,10v,7h,6a,1,14ba,1ngp
4h,14yz,11wv,9r,329m,90yx,3oti,2wcx,2ggd,13mg,5sha,25ot,fr,11p2,1d4b,3ws,1v1,16o,uvw,124,7j,4b,1,13c1,1nb0
b,15g4,10kn,9x,33bd,9576,3qx7,2y6g,2gg9,1463,5vr9,25ht,ej,11o9,1do1,3q0,1rq,16o,unm,12s,7m,7p,3,13lc,1qd2
1p,15k4,12kf,9z,33zm,97h5,3rtx,2yqy,2gfk,14pe,5wyl,274d,d6,12ab,1dsr,3qg,1qi,16o,uze,150,8f,6k,0,142e,1ovu
18,159x,10sr,9u,32zi,9446,3qdk,2xa0,2gfq,14j4,5ubt,25fo,by,11ut,1dvz,3tu,1ti,16o,uqx,13a,82,7q,2,13ss,1pie
l,13i4,z7m,9a,2y3p,8osy,3jrz,2rcp,2gez,125f,5icx,21cp,f5,ziw,1arc,3o5,1tn,16o,v0j,138,7t,85,3,11oa,1lg6
16,1437,zyx,9g,2zwm,8tm3,3m1v,2t5o,2gg1,12u1,5lt9,22mt,dx,10dg,1btq,3np,1r1,16o,uo5,11a,80,7l,1,12lu,1m3g
1c,16jo,138o,a9,36ay,9dow,3uf0,31pg,2gge,15pa,62y2,294z,e4,13g6,1fg9,3w8,1r8,16o,use,132,7j,7w,0,14wy,1qy2
46,13hh,z1n,9b,2ycl,8pul,3kpk,2rmp,2gev,125v,5j00,213o,bs,zpq,1axv,3nq,1sm,16o,uwj,12i,8o,7a,1,126e,1lpg
2h,15c3,10u0,9v,33ib,95pa,3r8f,2xjo,2gg8,14kq,5ujh,25c6,eq,11pl,1dr1,3qs,1ul,16o,up5,128,86,6s,1,1421,1pdk
4w,1434,za7,9h,2zte,8udt,3mbs,2te9,2gf8,12pg,5m5n,224z,dm,1094,1bmr,3s6,1rt,16o,uwq,13e,9a,90,3,12iu,1n1i
25,14cx,106e,9k,30j9,8vs1,3mx4,2ub0,2gfd,12uk,5o8d,23eu,eo,10qv,1c2g,3oz,1tj,16o,usf,120,8t,6k,1,12m0,1n4w
3h,1419,zr4,9f,2zqi,8tb0,3lu4,2src,2gf3,12tm,5l9k,22dx,du,100o,1bdr,3rf,1t8,16o,upk,12i,8b,76,2,12h5,1m4g
3h,15zm,12tl,a4,34xp,99jc,3sik,309c,2gg7,157n,60bn,287h,du,12ys,1euu,3wl,1sm,16o,ujq,11k,8d,8j,2,14hl,1qb7
41,14dk,10ue,9k,30cr,8vdx,3mj6,2ua3,2gg6,12yg,5obc,23v0,dm,10yd,1ccy,3rd,1sg,16o,uvp,14d,8l,9b,2,12fc,1mly
1l,159g,11ka,9v,32yc,933o,3prs,2xkw,2gfz,13ph,5ums,25vw,e0,11sc,1dkn,3sj,1u5,16o,uxo,146,8e,7x,5,13ie,1orv
2y,16bi,134d,a6,363e,9cs1,3u4x,30v8,2ggk,15ny,615b,28k5,dk,12z9,1f2f,3vg,1qw,16o,upj,123,7n,72,1,14zs,1q1o
8r,166v,12lv,a4,355l,9adu,3sjp,308h,2ggb,159p,60de,27w2,gx,12q1,1er8,3rw,1sz,16o,urb,11v,7i,6l,5,144y,1q7o
55,151c,10h6,9s,3232,90ml,3oqt,2wnx,2gg4,13ly,5t3f,24xq,dq,11e9,1d0a,3t2,1vc,16o,upn,127,8j,8c,3,138q,1pin
2f,15iz,10zx,9x,33kv,95re,3qwo,2y71,2ggi,14s6,5w59,25uk,eu,11vx,1dy1,3s1,1se,16o,ufw,13f,8n,6o,1,13t5,1pwy
31,15hs,13c3,9z,33yg,96k7,3rsh,2ypr,2gga,14hd,5x2k,27wg,d2,12ab,1dr2,3v5,1v7,16o,urq,129,83,7b,3,149b,1o97
1z,14u3,10h2,9o,31xj,904b,3ou0,2vhb,2gfj,13le,5qv4,24az,dp,116y,1cw8,3rx,1uf,16o,un6,11d,7w,75,0,13fg,1o9v
1y,14xw,10dx,9r,320s,90pa,3orl,2wf8,2gfk,13ns,5skb,24io,dq,112v,1cov,3rb,1u3,16o,unz,10t,83,7e,2,138s,1ozw
7t,12k9,yob,90,2vuf,8ib7,3hcr,2obv,2ge1,10z3,5c1k,1zbj,cw,yjw,194g,3mv,1sv,16o,upu,11y,8j,9n,0,112x,1izg
81,14tv,zsq,9p,31sg,904s,3olu,2vs3,2gfh,13ta,5r7r,23z0,cb,10v9,1cmt,3px,1sf,16o,unj,12r,7z,8j,3,1370,1pa9
6t,15qk,131n,9z,34c4,974r,3rli,2ys1,2gg8,14qi,5wzk,27dp,dd,12g3,1e7s,3x2,1vm,16o,utm,14c,8k,aa,1,149d,1o8n
b3,147c,zh9,9h,3018,8uzh,3mfq,2ted,2gf6,133p,5mk6,22ht,e2,10fb,1bxn,3t1,1vm,16o,ujr,13n,8d,76,2,12m2,1n1m
4,15n0,11xy,9z,3425,96uf,3rcp,2ysg,2gft,14m8,5xbc,26uw,g9,120b,1dt5,3v7,1uf,16o,urr,133,8l,8t,2,143s,1pfz
2h,14gg,10i2,9l,30g0,8va0,3m46,2um6,2gey,12o5,5owz,23rt,df,10ol,1c3c,3p7,1rb,16o,ujf,11o,7u,6f,2,128i,1mzm
5o,14k7,109n,9m,316t,8yll,3o41,2uwp,2gfo,13rw,5pa1,23mn,dp,10qe,1c94,3qj,1uu,16o,umx,127,8h,7p,2,132n,1njs
k,16bx,14r8,a7,35xf,9buu,3tkz,3162,2ggj,1590,61q5,29rb,de,131p,1eqb,3v3,1u8,16o,uvr,123,8j,9a,2,14p5,1otz
x,144w,10ea,9h,2zqf,8tso,3m01,2tew,2gfa,12l5,5mps,22zr,es,10jv,1bu3,3p2,1v0,16o,uqp,12g,7m,7i,2,12at,1lze
7,14qd,10wo,9n,31ah,8y6k,3nck,2v6z,2gfo,13k5,5q5p,242h,c1,110b,1cjh,3q6,1sj,16o,ure,13v,9a,9m,3,12u9,1mzx
7h,138b,zch,96,2xg2,8mqc,3j3z,2q4l,2geo,11oj,5fzs,20w8,d9,zdn,1aen,3po,1tt,16o,uqn,135,7m,7d,1,11lc,1k5d
4f,13xf,z14,9f,2zeq,8t8w,3lvj,2ssp,2gf1,137w,5kze,21p9,ce,1003,1bha,3o8,1rk,16o,ult,139,7c,6m,2,12ep,1mvk
2o,14kh,zz1,9o,31ew,8zh9,3oqy,2vhp,2gfz,13by,5qlt,23lr,ds,10yv,1cqx,3sa,1uo,16o,uo7,11v,7i,7m,3,13ig,1oao
h,13yk,102m,9g,2zsk,8u07,3m83,2t3g,2gft,12uw,5m2n,22jk,ch,1070,1bff,3m9,1s2,16o,une,113,7x,92,2,12od,1lzq
6l,14b6,10nc,9i,30cd,8w4o,3mso,2tpf,2gfh,13e8,5n35,23ig,dg,10ns,1c34,3su,1s4,16o,uvn,14a,8t,86,0,12lx,1m1v
9k,1600,119j,a1,34oc,98jg,3rp1,2ze3,2gg4,14rp,5ybm,26jp,fq,12go,1emi,3ry,1qw,16o,unb,12f,83,7x,1,13zj,1qtk
85,16do,13xn,a7,360c,9cf2,3tut,314j,2ggi,15nk,61r1,297h,fr,135u,1ezb,3t7,1t2,16o,uol,11n,8m,7v,6,14sh,1pjz
1,16po,12tx,a9,36ue,9ewe,3utm,31r4,2ggg,1690,63bu,28sa,er,13ep,1fug,3xg,1uo,16o,uo8,139,80,5p,1,14yg,1raq
8q,14i1,zu7,9m,30ue,8x1k,3nf8,2uva,2gf7,132t,5pab,23g7,ev,10od,1c7k,3ri,1v0,16o,uok,12b,86,6o,2,12wo,1nzf
3g,14k8,11ok,9o,31ib,8zkw,3oz4,2vhl,2gft,13l8,5quq,24z3,cu,112k,1cej,3rj,1rc,16o,uqs,128,7k,73,1,13r0,1mns
1v,15l5,11x4,9z,3401,96xp,3rg0,2yro,2gge,14q0,5xem,26vy,bu,126a,1e31,3qm,1sd,16o,ut8,135,8q,9u,2,1446,1pna
u,155l,11h0,9u,32w5,92r2,3q05,2x9n,2gg7,142v,5u2u,25uv,go,11g2,1d4p,3p9,1up,16o,uik,12w,84,64,1,13ng,1olq
6x,14c0,105p,9j,309g,8v2y,3mbe,2u1l,2gf6,132i,5nng,23aw,e8,10gz,1bxm,3ra,1rm,16o,utv,11p,86,7l,1,12h8,1mu7
5n,13uf,1070,9d,2z3a,8rtv,3l5r,2s8i,2gfd,12n2,5k0u,22f5,fq,1046,1b80,3pi,1rm,16o,usp,11u,7v,6k,0,125d,1l8s
12,14ea,10fg,9m,30gw,8wp7,3n22,2uw1,2gf5,1381,5pgw,23w3,cd,10un,1c99,3ql,1wm,16o,unn,11w,77,65,3,12n6,1nit
4k,14vi,11j7,9r,321s,90kc,3ors,2wez,2gfu,13ml,5si0,25dm,dj,11hx,1d5i,3q5,1sy,16o,uma,130,7y,6z,2,13ci,1nt4
19,15eg,11ot,9v,33ek,93yc,3q3w,2xke,2gfu,146c,5uhf,2663,f3,11th,1dja,3t2,1sp,16o,utj,11l,8h,7s,2,13sc,1ou2
1,14mt,10ex,9m,30yl,8xhz,3nge,2uvn,2gfk,1384,5phw,23sf,fa,1110,1clh,3t6,1s9,16o,uqf,14d,8a,6n,1,12qb,1nha
e,142x,107r,9f,2zy4,8ulx,3mho,2ssa,2gex,137w,5l1v,22mf,d7,10er,1bnb,3pb,1qg,16o,uyc,14q,8b,79,2,12p5,1lnd
1m,16k7,14ao,a8,3697,9cxx,3tui,31h4,2gg8,15n9,62gs,29q6,dg,13ma,1fmz,3u3,1qz,16o,uti,10q,8i,9d,4,14nt,1pom
4e,14hs,114p,9l,30yj,8x3r,3n5v,2uls,2gfc,1333,5oxz,248w,ff,10zj,1c8n,3lz,1un,16o,upd,130,85,5q,0,12t0,1mh2
j,14zr,111h,9r,32ee,91iz,3pgb,2wdo,2gfn,141y,5sbv,2528,cm,11bf,1czm,3om,1ud,16o,um5,121,7s,7v,2,13hr,1o3x
21,139h,zgq,97,2xgc,8mvd,3ivl,2qej,2geu,11ox,5g7m,2119,dn,z78,1a1o,3o9,1qp,16o,upq,11v,7f,7q,4,117f,1k0f
3t,14no,zzc,9p,31dg,8yro,3oa2,2vqo,2gft,138n,5qz1,23yv,d2,10tt,1cl2,3pq,1rx,16o,utv,13w,8f,7c,1,136h,1oo4
5e,14sj,12su,9q,31ra,8zrp,3ob8,2w3s,2gfr,13j8,5rwo,264n,df,11kh,1cv2,3tk,1rg,16o,uu5,14p,8n,as,0,1330,1m62
q,14cd,z9p,9j,30l9,8wbi,3n2d,2tzz,2gfh,134y,5nhg,22os,ed,10ak,1bv3,3mk,1r0,16o,uxe,13p,8e,7z,1,12st,1nxw
3g,13u4,yuc,9c,2yw4,8rer,3krz,2rxk,2gfb,12j5,5jn5,21ib,e7,zoa,1b3t,3mo,1ty,16o,v0a,11q,79,5w,3,11wc,1mki
4j,14m6,11tr,9l,310r,8xh6,3ne7,2ulc,2gfn,13bp,5ou3,24m0,gc,114a,1ccg,3ou,1ty,16o,us4,13l,8f,6r,1,12tu,1lqu
5b,14ew,1153,9k,30t4,8xmz,3nv9,2uaq,2gfy,13nd,5od1,246w,e4,10p5,1byl,3p4,1rk,16o,uy2,12h,7p,7f,3,12zw,1m4o
32,156a,11mn,9u,32vj,932n,3ptl,2x9y,2gfv,13xn,5u8c,261u,gh,11lt,1d3f,3ot,1qe,16o,upd,12y,89,78,0,13sy,1omi
3p,148b,105l,9i,3055,8vce,3msj,2tpd,2gfu,12zs,5n79,22zx,cd,10dm,1bpj,3mk,1sm,16o,umd,11l,8b,7k,1,12il,1ml4
1t,13n5,zci,9c,2yhn,8qhn,3kku,2rxh,2gf2,12gk,5jbi,21lc,d6,zq8,1au1,3ot,1s8,16o,unp,11u,8c,6q,1,120q,1lkw
1z,13l3,z00,9a,2ylv,8p94,3kd3,2rcw,2gf3,11wp,5i9w,214i,e1,zjm,1amo,3pb,1uy,16o,uoh,12u,81,75,2,125a,1lin
6q,14aq,zz2,9l,30u5,8y1k,3o4z,2ukd,2gga,13k2,5oq7,232v,bg,10m8,1c4x,3og,1ur,16o,ur7,11o,88,7i,0,136t,1ncy
2a,15ae,11h8,9v,3383,94f5,3qva,2xjx,2gg2,14cm,5uwy,25yo,f5,11vz,1dl7,3sb,1uo,16o,us5,13w,8k,73,1,13wg,1owi
3c,14px,10dy,9o,31la,900k,3ovd,2vg3,2gff,13s3,5qrq,245f,cp,118g,1cwj,3r3,1u1,16o,usw,111,7h,7d,2,13c0,1o3h
1i,16lt,12l7,ab,36l2,9e8e,3um8,32by,2gg6,15zf,64jb,28wr,c2,13ag,1fn6,3v0,1sh,16o,uw5,13f,8m,63,0,14ub,1sdo
o,130v,yn8,93,2wrp,8kut,3i93,2p84,2gee,11fr,5ebw,1zye,dc,yuz,19o3,3mi,1tz,16o,unp,129,7l,78,2,1184,1k3p
3a,14ow,10v8,9o,31gf,8z98,3oi6,2vj3,2gf9,13gj,5qfv,24i9,h8,1148,1con,3rm,1tp,16o,uwj,132,89,9c,2,135k,1nho
14,14p9,109g,9n,31bu,8yat,3no7,2v6x,2gf9,13fk,5q2x,23vt,e3,10zp,1chs,3p6,1t0,16o,ui7,11a,72,6w,0,12sh,1ntj
38,14fy,11i4,9k,313b,8yey,3o65,2ubi,2gfk,13tp,5o78,24c4,dv,10zn,1c1d,3qd,1sh,16o,uva,126,8h,7i,0,138i,1lsu
3c,14bd,yxw,9i,30in,8vf7,3msk,2tot,2gfm,139z,5mq5,224u,dy,107u,1bsz,3p7,1sj,16o,uo3,12q,8a,85,3,12np,1nxv
l,15pz,14ld,a0,34bh,97as,3rpn,2z2y,2ggh,14i1,5xnu,28vn,ex,12xw,1eed,3sa,1tz,16o,uup,138,8l,7z,3,143t,1n57
1b,14ch,107w,9k,30lp,8wpt,3nei,2ub2,2gfg,133j,5obd,23ja,dr,10qk,1c6c,3pj,1rw,16o,uqf,11p,7v,7t,3,12xx,1nay
1s,14t9,10wt,9p,31xk,90iz,3oyi,2vs4,2gfu,13sy,5r1i,24h3,cj,11d1,1cv9,3sp,1tz,16o,upo,10u,7f,5j,0,13bi,1nl3
37,14vj,ztz,9q,31ym,90ks,3p16,2w4h,2gg8,13nd,5rla,2445,co,1103,1cov,3sn,1tx,16o,uoh,13t,8c,83,3,13br,1p9a
4a,151l,zur,9s,32jb,92jx,3pvq,2wmw,2gfp,14d4,5suf,24ij,da,117l,1d30,3qn,1so,16o,uqu,12t,78,6c,3,13nz,1pvv
3,13ox,11s8,9c,2yyw,8rbl,3l6b,2rye,2gfn,12g4,5jl7,23i6,bx,107j,1auj,3pv,1rv,16o,ux7,11c,7j,85,1,129i,1jiu
2p,14vk,1070,9q,322e,913p,3p0g,2w33,2gfj,13s7,5s00,2480,dl,116k,1cxg,3tg,1rf,16o,uo4,12l,8e,7l,4,13e8,1ox6
e6,15lp,12h6,9x,33ys,968e,3rf1,2y6x,2gfr,1502,5w1b,26tx,f1,1249,1dsx,3sn,1tm,16o,und,11v,89,7i,3,13z9,1ogg
t,15s0,12by,9y,34cq,9750,3rdl,2ygo,2gg8,14xh,5wsx,2717,d0,12dp,1e6w,3rz,1rv,16o,uls,13a,8r,8c,1,141f,1ovz
8o,1568,10yj,9t,3296,91j8,3osi,2x0g,2gfr,13ig,5tlo,25ah,e4,11n7,1dd4,3sw,1sz,16o,ut7,11h,7l,70,1,12wa,1oyj
c,15mz,12hi,9x,33pz,95j6,3qo8,2y5v,2gfv,14ln,5w3n,272j,ei,12b6,1e7g,3rt,1tq,16o,urk,12c,7l,68,2,13kg,1oj0
1j,15pp,136y,9z,3477,97bh,3rlz,2ysp,2gfp,14r9,5x5v,27py,dz,12hi,1e4p,3vy,1qy,16o,uqf,12r,7j,6v,0,1411,1o9r
7t,15m2,13nc,9y,33ry,95k0,3qne,2yga,2gfz,14nu,5wjf,27ov,dy,12gm,1e4y,3q6,1rt,16o,ur2,135,88,6i,3,13sl,1n6m
x,13r8,zd8,9d,2yvr,8rha,3kxz,2s6m,2gel,12g3,5jyu,21po,cc,zul,1b0a,3nq,1va,16o,ups,11q,7x,6k,3,1219,1ls4
2z,13uz,10cd,9d,2z5b,8s5i,3leq,2s7h,2gf9,12mi,5k70,22dy,ar,104m,1b6h,3k8,1rb,16o,uni,13s,8f,8n,3,1287,1l1l
47,15eb,11eg,9w,336p,94c2,3qa8,2xvt,2ggh,14bv,5vaa,25t1,eg,11wf,1dwb,3qb,1rv,16o,usa,127,87,74,2,13ji,1p3s
19,14i7,1038,9m,30zi,8wii,3n9t,2uvf,2gg8,12sx,5peu,23mg,eb,10sk,1ca1,3ps,1ub,16o,upi,11x,81,8s,2,12xp,1ny2
2q,139m,zks,98,2xqv,8nph,3jh4,2qpz,2gfg,11p8,5gtf,211t,cq,z8i,1a5n,3ll,1rp,16o,uyl,13u,7y,43,0,11pa,1ka0
1c,14ot,10z6,9o,31gf,8ytn,3o4x,2vig,2gf5,13e9,5qmz,24he,dt,112w,1cmd,3re,1sl,16o,upc,13x,8f,7h,1,135c,1ncu
15,144k,zfu,9g,2zsn,8trp,3lot,2t4m,2gga,12s8,5m4p,22cn,cr,1092,1bpi,3lf,1sn,16o,upp,118,7e,5y,1,128a,1mtl
1r,15ka,12b7,9z,33rq,967h,3r5j,2yte,2gft,14h4,5x66,2722,fj,1272,1dzp,3r8,1sv,16o,uq4,12q,8k,9j,0,142i,1oxj
4,16tz,12zp,ab,37em,9g8g,3vey,32ch,2gg3,161r,644s,29gc,e4,13ff,1fpu,3wl,1q4,16o,uvl,122,7q,82,2,15gk,1rz8
10,14rg,11eu,9o,319c,8ye0,3nip,2vhf,2gg6,1358,5qq7,24sp,fk,1199,1cqg,3rk,1rg,16o,ue2,12h,7j,7i,1,12o8,1myx
6y,12n8,yaj,91,2vvd,8j36,3hki,2onl,2ges,11bt,5cyd,1zbu,d6,yrt,19jh,3le,1rd,16o,upn,13u,8g,8h,4,1129,1juo
7e,14sm,10rb,9n,318s,8xxb,3n5o,2v7m,2gfn,13dg,5q12,24aa,g1,113n,1cnk,3sr,1t4,16o,upz,139,8f,6r,1,12ge,1n8q
8u,147b,yup,9i,30iw,8wc4,3nhj,2tps,2gfh,13g1,5n47,22ab,eh,10d7,1bxx,3mz,1qp,16o,ulv,14c,89,9g,8,131o,1o8z
1,14zb,11bl,9r,32fr,91qr,3pu4,2we9,2gfy,1481,5s8e,25a6,f2,11dz,1cz0,3rk,1tb,16o,urk,13q,7w,54,1,13mq,1o1t
9g,13l0,z1x,9a,2ym5,8qo0,3kni,2rbw,2gfc,12gl,5i3o,2176,c0,zrx,1az0,3ko,1t8,16o,uqr,12t,8f,8i,2,1296,1lk6
6r,14rc,10w9,9o,31g3,8yut,3o63,2vhf,2gfp,13hp,5qwf,24b7,ea,11dp,1cwi,3pt,1sw,16o,uth,129,8g,9k,3,12wt,1nff
k,15ob,10p3,9y,342v,97al,3rpc,2yhp,2ggm,150h,5wes,25ul,ej,11wr,1e2h,3sf,1ta,16o,uvo,122,85,86,6,1463,1qn1
25,160r,12im,a1,34zv,98oe,3s5p,2zdp,2ggu,14s7,5y7j,27eq,e6,12lm,1eh9,3sj,1v3,16o,uvq,12v,8h,8m,2,14cc,1pfo
j,14jj,zqr,9m,318h,8zlr,3ori,2uw7,2gfx,13z4,5php,23go,cg,10xb,1cnm,3si,1ri,16o,uq6,13y,85,7q,2,137w,1oaa
2q,1507,10ag,9r,329c,91mz,3p7d,2wdb,2gfp,13w6,5s4s,24he,ch,113d,1csk,3py,1tw,16o,uhs,13z,7n,7p,0,138f,1p1l
5d,14jw,10bb,9m,310g,8xr3,3np0,2uxx,2gf1,1379,5pik,23qn,da,10rl,1c86,3ub,1ud,16o,upf,127,7w,76,0,12rq,1nj9
5x,14v1,11uu,9p,31xa,8zr2,3oej,2vsa,2gfp,13p5,5r26,25dd,eh,11g7,1cxh,3nc,1s8,16o,uwu,13f,8s,8w,4,1375,1mne
1y,13tb,z5i,9d,2z3g,8rp7,3l7m,2s7a,2gey,12g4,5jw9,21gk,de,zum,1b3a,3nl,1rs,16o,usy,11l,7w,6j,3,125k,1m8q
3m,15xa,13f3,9z,349v,96w2,3qwf,2ys9,2ggb,14tw,5xan,27q1,gj,12kx,1e7a,3rp,1us,16o,upa,12d,7q,8i,2,13le,1nvk
9e,15i8,11pq,9x,33np,96b6,3rgp,2y64,2ggi,14ya,5voj,26gz,e4,125o,1dzg,3r6,1sh,16o,ull,127,7f,85,1,13zf,1p94
5m,148i,106j,9i,308v,8vso,3mti,2tow,2gfx,131w,5n9s,22wt,c6,10c7,1bma,3rv,1vf,16o,uof,12r,7z,5f,2,12n4,1mq3
s,14ht,10kx,9m,310y,8xln,3np8,2uw6,2gfm,13hb,5ppz,23ws,ei,110g,1cdu,3uw,1tp,16o,unr,124,7n,86,1,1339,1n97
93,14aj,11zn,9j,30c7,8vjd,3mvu,2tzf,2gfg,138h,5ngp,24q6,f4,10rz,1bts,3ox,1rw,16o,uvm,12x,7t,63,2,12oc,1l2p
2k,14bx,1090,9i,30cp,8utz,3m41,2tpg,2gg5,12w6,5n39,231v,dk,10fy,1bpi,3nm,1t0,16o,usp,129,8f,8u,1,12gg,1mfk
e,1581,10tk,9t,32u1,9377,3pso,2wxm,2ggb,14fa,5tqf,24z3,eo,11pb,1diw,3u8,1r8,16o,uu7,11x,7j,5j,1,13ky,1p0i
1k,15ru,12iu,a0,34bk,97l6,3rn4,2z1x,2gg7,14n7,5xii,27fs,e0,12e4,1e1j,3sb,1tx,16o,uqt,11h,7k,8q,3,143a,1p6m
7v,15cc,10pj,9w,337c,94ak,3qgq,2xve,2gfe,149a,5v78,25hd,g3,11hb,1dcl,3tu,1uq,16o,umd,131,7h,4p,1,13ws,1pvl
3a,14q1,11go,9p,31j6,8zaa,3od7,2vsm,2gfc,13j4,5rgp,253k,cw,112w,1cmj,3rd,1r6,16o,uo2,13e,7u,65,2,1377,1nic
i,15a5,136u,9u,32s2,92u3,3pho,2xay,2gfw,13ve,5uai,26u8,et,11zv,1d9v,3sb,1sr,16o,umh,13c,7n,6y,3,13af,1mrp
1,14h2,10fw,9n,30xp,8xto,3nlp,2v75,2gfi,132p,5pxr,242k,bw,10qv,1c82,3om,1sf,16o,uzv,13m,80,62,2,12zq,1nsa
t,1421,z1z,9g,2zsm,8tzp,3m3d,2t3h,2gg2,12yx,5lzx,223y,dw,101f,1bpf,3mn,1t9,16o,uly,11v,7v,6e,0,12dk,1n4w
10,14cs,107p,9k,30og,8wfu,3n99,2u9o,2gfl,137u,5o0e,23cq,ee,10sb,1c8k,3r2,1so,16o,umi,11i,80,6f,2,12up,1n16
2a,15jj,13hr,9x,33p0,95h4,3qvp,2y5z,2gfg,14hd,5w3c,27ji,fr,12df,1dsz,3sj,1tq,16o,urp,13p,8n,99,4,140l,1ncm
w,154j,12mn,9s,32ok,91zd,3pm4,2woy,2ggl,13u1,5tb8,2685,gp,11xl,1ddk,3rf,1so,16o,ugq,151,8a,68,1,13ql,1mpp
4o,15xt,143k,a2,34xd,99k9,3smj,2zmz,2ggi,15if,5ys3,28ng,ci,1351,1etp,3uz,1tv,16o,uwj,12b,87,8k,1,14gr,1o08
2q,13mj,11uh,9b,2yse,8qvl,3l03,2rl5,2gey,12fp,5ip8,235s,ch,104j,1alp,3k6,1qk,16o,une,12d,7q,7s,2,12bq,1irs
19,14xt,11lw,9q,3235,90w9,3oy3,2w2m,2gfx,145p,5rt1,2581,dj,11l9,1d3h,3p3,1sh,16o,urn,12b,89,6n,3,138q,1nbf
7o,15ea,11ch,9v,3364,93l5,3pqo,2xkl,2ggn,13zk,5uli,25ry,c6,11pw,1dhz,3ts,1qi,16o,uve,12w,7b,7v,3,13k4,1oxy
2h,14s3,1216,9r,31ou,904y,3or7,2wd5,2gfl,13f1,5se9,25ma,dk,11jc,1d3m,3p3,1tg,16o,uvu,11j,7a,7b,0,139s,1n4k
16,157a,10wz,9t,32v5,92xz,3q30,2wzb,2gfc,142k,5tmi,25gu,di,11ji,1df0,3st,1tb,16o,uim,128,7w,76,1,13qs,1p6w
4l,174q,13sn,af,382h,9imx,3whx,33i8,2ggr,1690,66gc,2aga,eh,13vy,1gen,3xq,1uv,16o,upc,13p,84,59,1,15ka,1s8b
bv,14c9,10xe,9j,30gr,8vqa,3ms6,2tzm,2gfr,131a,5nfd,23ss,em,10oj,1bzd,3qf,1t9,16o,uv3,13f,7r,85,4,12qc,1lx3
2n,15hl,12a1,9w,33bz,946x,3q4s,2xvn,2ggd,14kv,5vhy,26q6,gy,124n,1dsp,3qr,1rt,16o,uu7,137,83,80,1,13j9,1of6
4,13w1,10dt,9g,2za6,8s19,3laq,2t3p,2gfo,121c,5m50,22w2,cr,10be,1bhk,3of,1sh,16o,urw,110,7p,6c,1,12cc,1lro
u,14mf,10xp,9p,314b,8yez,3nqn,2vsi,2gg9,135b,5qzh,24ri,g4,118v,1ctv,3q3,1sm,16o,urb,10b,76,87,4,12vs,1nsl
13,15g9,11ku,9x,33f6,953c,3qnn,2y5a,2gfr,14gf,5w6r,263k,cw,122g,1dz6,3vz,1ss,16o,uq4,13x,8a,7z,0,13sj,1ph0
47,14ko,10ff,9m,31d2,8y0x,3nx9,2uxy,2gg1,13bh,5pju,23uc,e3,115p,1cu7,3pz,1qt,16o,umy,11p,7u,5o,2,137j,1nh4
2,1510,10wy,9r,32d7,926f,3por,2wdq,2ggh,1497,5soo,24y8,en,11j2,1dao,3q8,1sl,16o,ung,139,8l,9h,7,13f0,1oge
14,152f,zyp,9s,32md,922b,3pot,2woz,2gft,13u6,5szq,24m0,f8,1109,1cpx,3nl,1vf,16o,uze,13f,89,7y,3,13qg,1pu8
1,14lg,103x,9n,31gx,8yzg,3oku,2v7z,2gg1,13ix,5q9v,23qe,fi,10vx,1cgb,3r9,1wd,16o,uy4,13m,7z,7n,3,13bn,1o5b
4j,140d,11gv,9f,2ze3,8sg7,3lbs,2ssz,2gfc,12fb,5l8v,23c8,eo,10c7,1bh9,3n7,1u9,16o,uv3,13f,8d,8h,2,11zh,1k7u
15,15qh,125k,a0,349i,97t8,3s54,2z2e,2gfz,14pn,5xkt,270r,ex,1265,1dx7,3s9,1tf,16o,uo1,12z,8c,81,4,145f,1pio
5x,15a8,12ei,9v,33a2,944i,3ql3,2xmh,2gfu,14cl,5v36,26kw,dd,11wk,1dcw,3ow,1qf,16o,ury,13y,99,8f,6,13re,1o0h
6y,14ru,117a,9o,31lv,8zih,3o6h,2vhw,2gfq,13re,5qw4,24t7,dm,11bd,1cnw,3u0,1v0,16o,uqu,11j,8i,6k,2,132r,1nkn
f,15ri,12rl,9y,34bw,979q,3rgy,2yhy,2gg2,14mq,5wsl,27bm,f9,1270,1dwv,3qq,1t0,16o,umj,128,7s,65,2,13zw,1of9
6l,15cy,11ts,9w,33ta,963n,3rwg,2xw9,2gg9,14rv,5vat,26c1,dv,123k,1dxf,3ti,1w2,16o,uqn,11p,7v,a7,2,14k1,1osa
40,16a7,12ab,a6,35kf,9b8f,3t41,30tk,2gf5,150b,61ce,284i,e8,12w9,1f0y,3zn,1um,16o,usx,12m,7g,5l,2,14gh,1rb9
7y,14s5,105s,9o,31y3,9015,3oqu,2vhs,2gg5,13o4,5qpr,23ui,di,10yy,1cmr,3qk,1ri,16o,uwu,12u,7z,7x,1,13ix,1obi
r,13vl,zwj,9e,2yz5,8s8n,3ljd,2sit,2gf8,12hz,5knx,22h7,ec,1015,1b73,3n9,1to,16o,uk3,11q,8l,76,3,125p,1lt2
bc,14cu,10d8,9k,30v7,8x4j,3np2,2ubj,2gfj,13ho,5ody,23c7,cg,10jk,1byf,3rx,1sy,16o,uwh,10l,7m,8h,1,135t,1mz4
1j,15gq,135m,9x,33de,94xu,3qqc,2y4s,2ggh,148t,5vy2,27de,fr,12dk,1dxl,3q0,1uh,16o,uke,13t,8a,74,0,13sc,1nqq
2u,13pq,1048,9c,2z5c,8rii,3lcs,2rw5,2gfl,12mq,5jhw,226f,e3,zwj,1awv,3pw,1tr,16o,unh,12j,85,7h,0,12ik,1kwu
j3,155g,11co,9s,32fg,91ue,3p9v,2wo1,2gg0,1427,5sw6,2560,ef,11a4,1cvy,3s5,1uw,16o,un6,12i,89,7p,1,13eq,1o1l
cz,167i,12w4,a5,35gb,9be8,3th4,30js,2gg7,15c7,60m3,289m,de,12s0,1epi,3sv,1sj,16o,uqj,12t,83,7f,0,14n8,1q42
27,1413,10sn,9f,2zld,8u5r,3lyz,2ssy,2gff,12x0,5lah,2395,dk,10ha,1bnj,3pm,1s4,16o,uzh,130,88,8x,3,12b1,1l7s
z,14j0,105c,9l,313i,8xpm,3nvl,2umb,2gfj,13eh,5ooa,23ps,e4,10qy,1c9d,3oj,1rt,16o,ujm,11n,7y,6n,2,12zw,1nhj
e,13zt,10tp,9g,2zsa,8ufm,3mju,2t4i,2gf8,12y4,5lpb,234b,cp,10d2,1bil,3ou,1s8,16o,upd,12x,7g,7c,0,12ky,1l8m
3x,166p,13f2,a4,35b7,9a9v,3sj8,308v,2ggf,14vb,60el,28nm,g1,1311,1ewy,3vp,1t7,16o,usx,12g,7t,7g,1,14bl,1ph0
3k,13q1,104w,9d,2z2k,8rpk,3lgq,2s7p,2gf9,12nk,5jxd,22ch,dv,zzi,1b22,3ni,1tq,16o,ung,122,8a,7m,2,12a8,1l4x
1i,16g0,14rx,a7,36ds,9ddl,3u7d,3142,2gg5,15wl,61nn,29vt,ei,13gx,1f6d,3vp,1t0,16o,ur0,12l,8i,8b,4,1539,1osg
jg,14fn,11g5,9l,30r2,8xd1,3nl0,2ulw,2gfk,135s,5ou8,24er,cf,10vc,1c7c,3pv,1sp,16o,uyu,14v,8q,7h,4,12rw,1m6r
bk,152y,16g5,9s,32nv,92fy,3pkp,2wnu,2gg0,148q,5t3r,28ly,d7,12ja,1ddj,3ox,1ty,16o,uqr,12z,79,8d,2,13jw,1j0p
a,150i,122k,9r,324g,90ry,3omu,2wf1,2gfv,13n2,5sj5,25u1,d8,11kj,1d27,3ni,1s3,16o,umk,11y,7p,84,3,136k,1n1t
5z,14fi,11xj,9k,30p0,8wiv,3mya,2uc2,2gfv,13cs,5ogf,24py,g5,10t5,1bve,3pi,1rw,16o,uny,11s,8d,6t,3,12n4,1leu
6r,13bf,ygi,9a,2y11,8pj1,3kxt,2rce,2gee,120r,5i5n,20p1,cb,zd8,1aje,3ns,1rj,16o,un9,13z,7w,6n,1,12eg,1m69
5,15g8,12v7,9v,33ii,94sb,3qoe,2xkj,2gg1,14lt,5v05,26w5,es,124w,1dlb,3pn,1s9,16o,utc,151,8n,7v,2,13ov,1nfu
4v,146r,zg3,9h,3098,8vn5,3n0o,2tfd,2gf1,1343,5mc5,22lh,dm,106s,1bmx,3rg,1tb,16o,uli,14y,7y,98,3,12xa,1n6o
47,15qc,11pe,a0,34aq,96uw,3rfy,2z19,2gfu,14ml,5xqk,26pm,dw,12gs,1ejg,3rv,1r6,16o,urf,12x,8h,7z,1,13zl,1q15
2d,15kw,12j2,9z,33xp,96cu,3r8w,2yrf,2gft,14tv,5xe9,27e3,dy,12i6,1e8y,3ww,1uk,16o,uqr,105,7w,77,3,13ts,1p32
1j,14sg,zip,9o,31m7,8yry,3o3c,2vjf,2gfm,13c8,5qnh,23kp,f9,10ma,1cfu,3p3,1u4,16o,uma,12a,7x,9e,1,130h,1p35
4a,13t6,104l,9e,2yzd,8s7m,3lc0,2sit,2gfd,12gd,5ksf,22gu,cj,zw1,1b0w,3pp,1sr,16o,urx,132,8f,9n,2,1289,1lh8
26,15fd,118d,9w,33kt,959x,3qvo,2xv4,2gg7,14dn,5v60,25rb,cx,1226,1dxp,3vf,1tp,16o,uuv,140,8o,92,1,144x,1pa3
6p,1684,12is,a6,35kr,9b4u,3t7l,30ud,2gg4,15af,615n,283b,f2,12x8,1f73,3sx,1rh,16o,uju,12b,7m,7n,1,14of,1qry
6a,1544,113d,9s,32s5,92sl,3pqv,2wos,2gfw,148i,5suv,25bo,dh,11eq,1d83,3u4,1sg,16o,ujl,10z,7w,8j,2,13mf,1oie
1u,16wd,13qd,ae,376l,9g6q,3v5d,337e,2ggn,15wr,668p,2a6c,dj,13uw,1g93,3wg,1un,16o,urr,120,84,6r,3,14zh,1rxl
36,14fv,10dk,9k,30sr,8xj3,3nlp,2ubk,2gft,13d6,5o1b,23dd,co,10pb,1c5w,3ri,1sa,16o,uz1,14t,8s,8i,5,12u4,1mqe
3j,13af,zv6,97,2xbf,8mx7,3j12,2qg6,2gex,11r8,5g8u,215t,ff,z8u,1a1l,3n4,1tt,16o,uv9,13q,92,9r,4,11cv,1jmd
1e,14yy,11bl,9q,3262,917g,3p1w,2w2e,2gfy,1419,5rp3,250k,dk,11di,1cvz,3q5,1t2,16o,utd,11h,7q,6s,4,13bu,1nmm
4v,16fv,13le,a6,35xs,9btn,3t5a,30uf,2gge,15ex,619y,2913,e7,1348,1f7i,3yl,1sn,16o,ux5,12j,8k,99,3,14l3,1pwm
c,15k1,12dj,9y,33xu,962i,3r9z,2yhe,2ggp,14k5,5wu6,26vw,et,1294,1e02,3sl,1s6,16o,usr,129,8b,8z,5,148m,1oue
2r,15zx,120b,a4,34wq,99iv,3shm,308k,2gg1,14wy,5zub,27e8,d1,12f5,1ejh,3wc,1ux,16o,ut7,12u,88,6v,1,14by,1qtz
42,14df,10z0,9k,30zn,8xid,3o14,2ub2,2gf9,1377,5o9g,23nl,cc,10oq,1byu,3qp,1qg,16o,uof,137,8g,6o,4,13c5,1m5j
8b,160c,12dh,a2,3502,9931,3sb1,2zo7,2gga,157n,5z1k,27jo,gb,12km,1ejq,3v8,1rw,16o,ut4,118,7m,76,3,14ey,1pwi
2d,148b,zff,9i,309d,8vk2,3mwp,2tqp,2gez,136s,5n2b,22me,dd,10a7,1bsj,3pj,1sc,16o,usg,12n,88,6s,2,12n5,1nfe
4h,15bj,10gz,9v,3335,94bp,3qhd,2xkr,2gfx,14iy,5und,256k,d4,11q9,1duh,3un,1rn,16o,uoe,11c,86,7r,2,13m1,1puv
2l,15ep,11ud,9x,33gm,94yq,3qr6,2y4x,2gga,148a,5vzz,26cj,e1,11zc,1dtf,3s6,1rv,16o,uqg,11p,8e,8g,3,13us,1osr
2,1425,zp4,9g,2zr0,8u42,3mfu,2t3h,2gff,135e,5lwr,22ho,d5,1075,1bjw,3mp,1tr,16o,uzl,12m,7k,54,2,12lw,1mkf
q,15yx,12oa,a2,34tj,98wu,3s6t,2zod,2ggi,1547,5z0e,27nm,fb,12q3,1ep6,3vt,1s8,16o,upv,125,7h,8p,2,1486,1pji
24,15e2,11x1,9y,33f8,94w5,3qmp,2yi2,2gga,140f,5wen,26jr,c9,127q,1e7f,3s3,1rj,16o,ukb,13j,8o,8m,4,13ww,1p14
1t,14ch,10bl,9l,30fk,8vx0,3mq7,2ulz,2gf8,12om,5okp,23ip,bo,10vr,1ccv,3rd,1sk,16o,uqd,11v,7y,7y,3,12kn,1nbb
8e,14i2,10ys,9l,30zu,8xc1,3nk6,2ukr,2gfp,139b,5ojy,23zz,dy,10ol,1bwu,3mz,1si,16o,uqm,12j,7r,5v,0,12yx,1mjw
2r,16fg,15d8,a6,3639,9c57,3tht,30tp,2ggt,15nh,61kx,2a0n,f8,13qq,1ffx,409,1rw,16o,uwi,149,8e,6w,3,14pp,1nry
5t,13jg,10e0,9b,2yg4,8qnx,3ktb,2rna,2gf0,12jb,5j2f,22gh,eu,zt1,1are,3qo,1sq,16o,ul8,13b,83,78,0,12ai,1klk
19,13xd,109u,9e,2ywq,8rh2,3km9,2sjc,2gew,12dy,5kj7,22sd,ea,10av,1bfa,3ks,1qt,16o,uv8,12q,7y,7a,0,11um,1lgm
3u,14ji,10lo,9n,315w,8yuo,3o7d,2v6k,2gfm,13kb,5q63,249s,br,10zv,1ccx,3nr,1sh,16o,uko,149,8c,8r,3,1361,1nqa
11,15az,10z1,9v,33ho,94z0,3qwc,2xjc,2gft,14jz,5unm,25fo,cw,11ql,1dn2,3rn,1ro,16o,ush,12o,84,73,2,148l,1ph9
ap,14cv,10de,9k,30to,8x7s,3nq0,2uai,2gg1,13fl,5o4a,23ba,d3,10l5,1bzo,3o1,1um,16o,upj,10n,7d,7l,2,134s,1mn3
9z,140b,yz9,9h,2zk4,8tpg,3m16,2tdv,2gfg,12k2,5m9z,228e,dt,1025,1bmh,3pr,1sa,16o,uuh,128,7t,64,2,12km,1npy
1d,150a,1330,9r,32b9,91fi,3phm,2wd2,2gff,13yk,5s2j,26hc,df,124a,1di0,3ry,1ta,16o,uq8,120,7l,87,1,13ew,1m1j
4a,14pa,10uf,9n,31fq,8yym,3nyv,2v84,2gfv,13pc,5pvh,24cm,ea,1141,1cps,3nq,1qt,16o,uun,13l,84,8e,0,12yb,1n8y
3o,13dl,yku,99,2xue,8or7,3jvg,2r18,2gfd,122s,5hwz,20qh,cp,z6r,1a8v,3iq,1rk,16o,urz,133,8l,8v,2,11v8,1ltg
4r,15s2,118s,a1,34hf,980e,3ry6,2zc7,2gfy,150q,5y4j,26kp,cw,12by,1ehu,3tu,1qs,16o,uz5,13m,8z,9m,4,149n,1qws
51,14k9,10uc,9l,312y,8ycg,3nza,2ul2,2gev,13rh,5ovv,23wl,et,10kf,1c04,3sk,1tn,16o,ux2,136,7r,6g,4,12ye,1mnc
4p,14wr,10tk,9p,31y6,90g1,3ofe,2vrv,2gfy,13pu,5r9d,24kk,h8,11ax,1cyc,3su,1tb,16o,uud,138,8w,9d,2,1314,1nvi
1a,14n3,11jw,9m,314o,8xoa,3nh0,2uvv,2gf2,13gx,5p7m,24f4,do,110a,1c6x,3r8,1vk,16o,uov,12j,82,5y,2,12u4,1m2x
59,14rt,10dr,9q,31q1,906n,3ow9,2w2e,2gfz,13tz,5rl9,24b7,cw,116w,1cxw,3rs,1sh,16o,ugf,13p,8h,52,3,13bx,1ofs
7c,14gm,10js,9l,30ou,8wp2,3n11,2uks,2gfp,135b,5p0x,23n8,dg,10v8,1cbh,3qr,1sm,16o,uiq,11f,7q,7x,1,12r0,1n0f
3l,13px,106v,9d,2zap,8ti1,3mk9,2s8w,2get,130o,5k4j,226f,bv,103n,1bak,3qc,1u9,16o,uq7,125,86,74,5,12pv,1l3i
i,13jr,zq8,9c,2yqu,8r13,3l9b,2rwi,2gfm,12jk,5joh,21za,dy,zui,1axm,3og,1u3,16o,uq3,127,8l,8g,3,12dg,1l82
k,14dn,12dm,9j,30lo,8vsb,3mvx,2u19,2gft,1353,5ngo,24kx,ev,10y6,1c1y,3r3,1tv,16o,uh8,14o,8j,9f,3,12nz,1kef
1o,16bn,13e2,a7,35wi,9ccz,3tr4,316g,2gg5,15le,61y0,28uf,dp,13ae,1fha,3uc,1ub,16o,upy,zw,6j,61,2,14vn,1q42
4j,14fm,zwh,9k,30po,8wua,3nft,2ub8,2gg4,13ad,5oi4,232z,eq,10tz,1ck7,3ra,1wf,16o,ut7,12w,7q,69,1,12v9,1njy
2h,13o5,11th,9b,2yp4,8qiv,3kmy,2rn1,2gf6,126s,5io2,23aq,g4,108p,1atn,3m2,1ru,16o,uom,11r,8b,6w,0,1238,1ixw
1,15j1,139v,9y,3434,96t3,3rqa,2ygo,2gg1,14rd,5wsh,27ie,cd,12gz,1e05,3ud,1rb,16o,upu,121,82,98,0,14cg,1nz0
69,12x8,zlr,93,2w9k,8kdc,3hxb,2p9q,2ge0,11dc,5e7g,20nf,f9,z2t,19oi,3me,1rs,16o,uq7,13n,87,68,0,10vi,1j1f
16,16fu,129q,a8,35yh,9cqv,3txl,31g8,2ggk,15j0,62hw,28j8,dk,134l,1ff3,3y4,1v4,16o,umj,11w,8r,86,3,14ot,1rza
u,14j2,ztn,9l,310n,8xdz,3nkn,2uls,2gfd,13bb,5ord,233r,cz,10oi,1c8j,3ou,1r8,16o,urr,12o,80,7m,2,12zg,1njk
25,15kr,12mc,9w,33jt,94ob,3q0n,2xwe,2gg7,1468,5vey,26ue,gc,1212,1dkp,3u1,1tj,16o,uky,12i,84,8c,0,13jt,1nwe
10,16of,12ng,a9,36pr,9esg,3uw8,31pm,2ggr,15t2,637c,28sc,e8,13a6,1fhl,3sx,1rt,16o,ujd,104,7j,6n,3,14v0,1rm2
z,13yz,10sv,9f,2zfg,8t87,3lua,2sv9,2gfa,12px,5lm4,2392,e4,10de,1bkc,3pw,1r0,16o,uqz,128,8b,81,1,12bb,1ldf
30,13f6,yrx,99,2xy4,8om2,3jul,2r1l,2gfc,11uf,5hko,20tk,eu,zdp,1ajh,3k7,1rz,16o,uoe,128,8b,6s,1,11wj,1lca
5a,14zc,10v3,9r,32hz,91ww,3pg1,2wdl,2gft,145f,5sb8,24zg,bq,11dn,1d1d,3um,1tc,16o,ujt,13q,8c,81,4,13iu,1ogl
j,14mz,12ln,9o,31kf,8yvw,3o78,2vi4,2gfp,13h1,5qs2,25m9,eb,11bm,1clg,3oa,1sb,16o,us0,12o,73,78,1,1358,1lpg
2o,15tp,12xp,9z,34bf,96zu,3rdh,2ytg,2ggf,14qd,5x31,27h7,fm,12fk,1e92,3v1,1tl,16o,uwb,12x,7z,8k,1,13xh,1o8h
ax,1472,10dn,9h,2zxr,8une,3m8g,2teo,2gfv,12wo,5mpg,233c,ek,10ks,1bus,3p5,1u4,16o,umc,133,8h,7i,1,12dt,1m6n
4z,13mr,zmz,9b,2ybm,8pwb,3k8g,2rm5,2gfb,125m,5iqa,21s5,dk,zr5,1aws,3le,1rk,16o,urw,13e,87,8p,9,11jo,1l7i
6j,130h,zga,96,2x2z,8lxk,3iz6,2q3n,2gf6,11i9,5fy3,20v5,e7,zas,1a8p,3lv,1tn,16o,ulf,131,7p,6w,3,11mm,1jtc
10,13h6,ykn,99,2y5d,8ook,3jwz,2r1d,2gfh,124g,5hx7,20uy,e1,znt,1awc,3oc,1sd,16o,uqx,144,7s,6c,0,11sm,1m06
3d,14g0,1041,9l,3123,8xhv,3nxk,2uk9,2gf4,13dr,5oxk,23lq,df,10ke,1bvf,3ti,1t2,16o,uha,116,7g,8j,1,138k,1nqc
43,15lq,1163,9x,33nt,94rw,3q9f,2y5y,2gfu,14iw,5w4h,264r,dj,11za,1dy7,3tv,1uq,16o,urn,11r,7z,7l,2,13nq,1q05
1t,156l,10sg,9w,3329,94au,3qps,2xv3,2gg0,14em,5vdk,25qj,cg,11ee,1d9q,3pq,1sr,16o,uma,11u,7x,79,1,13y3,1qal
w,1303,z67,95,2wuf,8la7,3im8,2puk,2geo,11dc,5fgv,20dr,cd,z5b,19s5,3pv,1s5,16o,uwy,13k,8e,62,3,11fl,1jxe
v,158s,1223,9v,33aa,94ll,3qyy,2xm1,2gg5,148h,5uqt,267u,bz,11ws,1dkc,3vr,1s5,16o,uru,13g,8o,85,3,13y1,1o95
6,13y4,11s6,9h,2zn6,8tmj,3lyn,2te0,2gfl,12h7,5m71,23w6,c0,10mb,1bk8,3q4,1s6,16o,ush,11c,85,7b,0,12hi,1kf5
i,15g4,11y9,9x,337b,944c,3qah,2y6j,2gfe,148t,5vw5,26e0,eo,1235,1dvy,3tj,1sm,16o,un4,11y,7t,7r,4,13nd,1orw
1,151v,130v,9t,32nn,92fu,3ppm,2x02,2gg9,13wg,5tdg,26om,dr,11vz,1de3,3r3,1up,16o,usb,13c,8a,8b,3,13os,1mk2
3b,14ta,11m0,9q,31u8,90e4,3ox4,2w2q,2gfy,13ju,5rvl,258y,dx,11e5,1cva,3nv,1t7,16o,urv,117,80,87,6,13d2,1n4r
22,15yu,11gs,a2,34sf,98bx,3s0f,2zo3,2gg7,14s2,5z88,26y9,el,12ap,1ecb,3t3,1ry,16o,ut3,13g,7w,6f,3,14bd,1qyf
d,14pd,1156,9o,318q,8yaq,3nik,2vhf,2gff,13bp,5qkd,24nv,e9,113u,1cln,3pt,1t6,16o,uqo,126,7i,8p,4,12t8,1n6z
s,15la,134q,9x,33e5,947y,3puc,2y59,2ggf,1490,5vxs,276b,hw,12jd,1e55,3tu,1rp,16o,uij,12k,81,8v,5,13j1,1nlq
k,152c,138a,9r,32oz,92wk,3q2o,2wed,2ggb,1484,5sq3,26kf,g0,11x4,1d8k,3rg,1tt,16o,ujb,12n,7x,7c,2,13s2,1m2e
2m,15md,13ft,9y,3469,97ld,3rx4,2yha,2gg5,14v9,5wll,27p4,bd,125e,1drz,3sr,1se,16o,ur3,138,8v,8f,1,1498,1nsw
8i,15ed,1112,9w,336l,94oe,3qei,2xw1,2gfn,14gn,5vde,25q6,c8,11mc,1db2,3t2,1s1,16o,uut,14a,87,81,1,13na,1ps5
4y,13su,12iy,9e,2yyj,8s3l,3lc6,2siy,2gfb,12g5,5kri,2448,da,10dv,1b84,3nh,1rk,16o,uib,12c,7x,5m,2,123k,1izk
o,14g1,zb8,9l,30s3,8x0s,3n9q,2um1,2gfa,1382,5okj,22sg,co,10hn,1cc7,3o1,1sf,16o,uw1,13o,7u,5z,2,12v8,1o69
1u,18sv,16kj,ay,3cm8,9vmd,41lv,3968,2gh0,186u,6hzy,2f2u,fr,165b,1ixi,3z1,1tp,16o,ur3,127,85,7r,2,177h,1ui0
13,14gs,zqj,9k,30tk,8xkz,3nu4,2u9r,2gg6,13ep,5oaj,2340,dc,10lz,1c4z,3s1,1uc,16o,ups,11z,8p,81,1,12xh,1nn8
1h,13sg,103l,9c,2yxc,8rn6,3l90,2rxz,2gf0,12j9,5j9q,224g,c6,zvf,1awc,3la,1rn,16o,ur9,13o,81,6l,4,127i,1l1t
7n,162o,11il,a4,357g,99jt,3sit,308b,2gfl,14rp,5zuz,277g,d6,12lt,1evf,3vc,1uo,16o,us3,12n,87,7q,1,14hv,1rfg
39,158h,11my,9t,32vu,92uh,3pw4,2wzm,2ggj,1433,5twl,25ve,f0,11sv,1deq,3vw,1tw,16o,uyb,135,8d,87,2,13qo,1oar
28,16da,13e5,a7,35qp,9c95,3tj1,315h,2gg9,15ie,61ru,28t8,cn,13gr,1fjx,3xh,1sk,16o,ur4,147,8q,87,1,14mu,1qbt
1l,15j8,129w,9x,33t1,9569,3r0a,2y5u,2ggk,14h1,5vpk,26oi,ei,122l,1dr1,3tr,1rp,16o,uu6,123,7r,81,1,144a,1of0
g,163q,14f0,a4,35cb,9atj,3t1y,308n,2gg5,156z,5zv3,2976,dw,12y8,1eq0,3t1,1t8,16o,uyb,11a,7e,74,3,14cm,1o59
d,15ys,13lt,a2,34rd,99fa,3sd5,2zn8,2ggb,154v,5z72,28fc,cx,12wk,1es0,3sy,1sr,16o,um3,133,88,7w,2,145b,1om0
1x,15o0,11yt,9x,3477,96i3,3r6p,2y5t,2gfu,14v2,5w3b,26rd,hg,1239,1dxx,3rw,1t8,16o,ux5,163,96,7j,3,1403,1p4s
w,15ld,11at,9z,33z3,96g9,3rdh,2ypx,2gfv,14ez,5wyu,26c2,g1,11x0,1dx6,3sl,1s8,16o,um4,128,82,7u,1,1454,1q2l
8x,14jx,10p6,9n,30zs,8xxx,3nqo,2v79,2gfq,134m,5pxj,248u,f2,10wy,1cf3,3qf,1si,16o,uqz,13h,9c,8n,5,12xn,1nbj
18,14ia,z0a,9l,31a0,8y56,3o6j,2um4,2gf9,13hx,5ozw,230a,f7,10lu,1cam,3o6,1t3,16o,urs,13a,8g,8v,1,13bp,1p3x
39,13jp,z80,9b,2yg0,8qf6,3kou,2rlj,2gf7,12ib,5ilb,21dv,c0,zh2,1agv,3pw,1qk,16o,up7,131,8j,58,0,1248,1lhx
2n,14w2,11ra,9r,326q,90lr,3ovz,2wdi,2gfr,13tv,5s4r,25g6,dv,11ei,1cs2,3qk,1sf,16o,up7,10z,7r,7d,1,13hg,1nex
q,1590,113z,9v,3393,93sm,3qc3,2xjo,2ggp,144m,5uk5,25ig,ew,11me,1dgr,3pz,1t8,16o,uve,14t,8o,7f,1,13z6,1p31
11,15bf,12cw,9w,32w0,93xy,3q51,2xuq,2gfr,14cq,5v5i,26it,cm,11sr,1ddu,3rx,1sq,16o,usf,zq,7m,8c,1,13m3,1nwh
7,15q9,126m,9z,34bw,977s,3rnf,2ytc,2gfo,14n8,5xfr,26xf,dj,124n,1dvf,3va,1sf,16o,ux9,123,8b,67,3,144y,1pd1
6x,14vb,10an,9r,31yx,90pt,3ow0,2wep,2gfo,13n2,5sma,24rw,cw,11fq,1d95,3tt,1v8,16o,usc,11o,7z,90,2,139k,1pb9
1o,14dx,11uv,9j,30dg,8vgp,3mix,2tzi,2gfb,131p,5nul,24dq,di,10we,1c00,3rj,1sr,16o,us2,12i,7i,78,2,12a5,1l6i
1,15jc,13e8,9z,33m1,94r8,3q46,2yq2,2gfw,1422,5x45,27ou,d5,12bo,1dv0,3un,1tl,16o,ura,12x,81,6u,2,13s9,1nuh
38,146c,zmu,9h,305g,8uzt,3moa,2tfz,2gfv,13ao,5mcc,22d9,dy,10ax,1bpz,3m1,1uh,16o,urj,12h,7t,5t,4,12pk,1mlj
2,15kr,11sh,9w,33yt,95m5,3qse,2xvf,2gg5,14pw,5v7p,268h,g2,11z4,1do4,3s5,1tq,16o,uu8,131,82,8c,4,13zv,1ooh
s,14n7,117b,9m,31ce,8yug,3o9b,2uvf,2gft,13u8,5p4f,2456,c8,10w7,1cf0,3pv,1t4,16o,ull,13y,8g,6t,1,137f,1md8
1g,147d,1088,9i,2zwe,8uoh,3m7p,2tqn,2gf4,130p,5mtw,237d,fv,10k2,1bxm,3r6,1tj,16o,uj0,12q,7s,5q,2,12c8,1mmd
o,15pp,12hx,9z,34f2,984t,3s9q,2ys9,2ggd,14zb,5xb4,277i,dk,12m9,1eii,3ws,1rv,16o,uth,13w,8l,88,2,14i2,1p1r
30,14fa,z9t,9k,30vg,8xhr,3nog,2uay,2gfn,13cx,5o92,22y0,di,10ic,1c4w,3pl,1t6,16o,ufb,11h,8u,70,3,132f,1oe3
2n,1685,13uq,a5,35fy,9baj,3t4t,30jp,2ggm,157s,60oq,28wy,gn,131i,1ew1,3vy,1tc,16o,ulq,11p,7w,74,4,14d8,1p43
e5,13e2,yfh,98,2y3v,8oue,3jvv,2qpx,2gec,123u,5h7b,20he,e6,z7o,1aft,3mc,1to,16o,usv,12q,7p,70,1,1204,1lqm
3m,1684,11vp,a3,35j4,9awe,3t3n,2zy3,2gfy,15ky,5zo2,27gr,eg,12gy,1eh7,3y4,1un,16o,uou,13d,8f,7r,0,14ge,1qtv
4,14g1,103t,9k,306n,8uwj,3lp3,2u9z,2gfb,12ru,5o0c,238n,fa,10k3,1c00,3ts,1sh,16o,utj,136,9b,bo,2,11x3,1n1h
5v,14pz,11c6,9o,31g9,8z48,3o5b,2vh4,2gfp,13tc,5qhk,24om,ex,1179,1cqw,3pq,1tb,16o,uop,13e,82,6o,3,1303,1mxq
5v,1525,13c5,9t,32mg,92w7,3q1l,2x00,2gfb,13xr,5tnj,26te,d8,11t4,1d4i,3qj,1uj,16o,ur7,11l,7n,7o,1,13mo,1meq
1q,15gi,12nk,9w,33bw,94oo,3qgi,2xwb,2gg1,14b4,5vpr,26yd,f6,11wn,1dku,3q5,1rz,16o,ur5,137,8m,82,1,13in,1nyq
41,15l8,11ef,9x,33qs,95yr,3r6c,2y5v,2gg7,14ng,5w6m,266z,d4,11zk,1dw5,3us,1r5,16o,usn,127,7s,8d,4,13vd,1pku
4x,157i,11sb,9t,32nb,9168,3ote,2wxw,2gg5,13od,5tjf,25t0,f1,11ln,1d6u,3q0,1q0,16o,uo5,116,81,8l,4,133n,1nwz
8,1600,12fz,a3,34wh,98wc,3s8q,2zzu,2gfo,14zu,5zls,27oo,ej,12mw,1equ,3uy,1qi,16o,uqx,12k,8w,9e,3,14d2,1q0z
2n,150m,112y,9q,32d5,91s4,3pk8,2w3j,2gg1,1478,5rl6,24ts,e3,11cz,1cw7,3qz,1td,16o,utp,13h,9m,6l,2,13ld,1ns4
91,14aw,100e,9i,308m,8v4c,3mon,2tpp,2gfx,12y7,5msk,22v1,eh,10ku,1c19,3tr,1sc,16o,uq9,12g,89,94,5,12kn,1mf3
5j,13vl,znf,9d,2yya,8rc2,3kos,2s7z,2gfq,12lg,5kbo,2259,fl,zx4,1b5m,3pm,1th,16o,uol,146,87,90,0,11to,1lv2
23,15q4,119q,9y,340h,96i2,3r5r,2yhy,2ggb,14qx,5wf4,26be,gd,11ss,1dpp,3px,1s2,16o,ul6,11r,8o,6j,2,13xd,1py5
3s,1555,13bl,9t,32q4,9317,3q44,2wz9,2gg4,14bg,5tk6,26v9,e5,121x,1dcl,3p3,1t8,16o,uty,126,7t,6a,1,13mx,1mds
2c,159a,12cu,9u,331z,93kq,3q53,2xbd,2gf5,14cr,5uih,26aw,hf,11y8,1dj2,3uj,1t2,16o,ujq,11h,82,af,5,13u2,1nnn
52,13zz,10fp,9g,2zjl,8t6o,3lqy,2t48,2gfv,12ox,5lws,232b,di,10j8,1bpn,3sg,1sq,16o,uqb,13h,8k,7u,4,12e2,1ls2
2h,13u2,10jl,9c,2z7r,8rck,3l3g,2rx8,2gfj,12k7,5jqm,22h5,en,zxg,1axr,3ok,1sg,16o,uwg,137,7n,6i,0,12a5,1kii
29,15im,120b,9x,33nc,95ob,3r35,2y6r,2ggc,14fk,5vz1,26im,fe,126g,1e1s,3vb,1ve,16o,urx,11r,7o,72,2,13to,1or0
2n,14g7,10bv,9k,313d,8y03,3ntz,2uag,2gfe,13qf,5nyl,23ey,d6,10j6,1byh,3pd,1rf,16o,uqy,13o,85,9i,7,1359,1mwa
2w,15pz,117y,a0,34dy,96hs,3r7o,2z25,2gg7,14el,5xum,26j4,f8,1270,1e74,3v5,1rn,16o,uq4,11o,88,a7,4,1423,1qjx
1,13tv,10es,9e,2z9r,8s60,3lrq,2sjp,2gf8,12ii,5kzs,22rs,dv,108u,1bax,3mi,1uo,16o,ut6,11x,7h,6e,0,12fh,1ljq
18,15g3,13ok,9v,33pu,959a,3qsh,2xk1,2gfs,14kz,5uhx,27ci,cl,1244,1dka,3u4,1tr,16o,umk,11d,7s,63,4,13zr,1mk3
4,137r,zmf,96,2xmz,8nxb,3ju0,2q4k,2geq,1245,5g4x,214p,dh,zkq,1ak6,3nl,1rq,16o,uqg,13z,8j,5y,0,11td,1jya
7,155t,11j0,9t,32fs,91bc,3oyh,2wz1,2gfj,13mh,5tne,25oa,fj,11nc,1dgg,3sw,1rc,16o,ut4,12a,8b,97,0,133p,1oce
6g,154m,11n6,9s,32ey,921w,3p8h,2wp6,2gg2,140y,5ssj,25j4,dh,11lp,1d0m,3px,1so,16o,uwr,12o,83,6q,1,139q,1nxq
1b,13wn,za7,9f,2zgo,8tfb,3m78,2stz,2gf7,12x2,5l5j,224c,bo,107v,1bn1,3lj,1rp,16o,uoa,135,83,6x,1,12e6,1mps
s,155d,114u,9t,32na,92t0,3pqa,2wyp,2gg3,14ho,5tlk,25ej,er,11jc,1de2,3t9,1si,16o,uyj,11a,81,6p,2,13fw,1onn
18,13st,zh0,9e,2z13,8rps,3lao,2skk,2gfe,12o1,5kno,21oh,cv,zw2,1b2a,3pc,1q3,16o,un1,12d,87,6l,2,129y,1lw2
49,13ka,znp,9b,2yta,8rks,3ljk,2rm6,2gfc,12zg,5j12,21q9,c5,zrx,1axb,3pk,1vt,16o,upm,13i,81,90,1,12gy,1l5a
8i,14na,zzt,9n,31gv,8z1j,3oh5,2v7q,2gg6,13sw,5pxd,23l0,cj,10qo,1cdo,3kz,1qz,16o,un9,12t,8t,6s,5,13bq,1nyb
19,14tq,10z8,9p,31rl,8zpk,3odv,2vsx,2gfw,13nk,5r3x,24mb,d8,11ej,1d26,3qh,1sj,16o,uo4,158,92,95,6,137g,1nrs
3u,155g,13t1,9t,32oy,92zk,3pv4,2wyn,2gfc,142c,5tu9,2769,eh,12c3,1dn1,3pn,1sw,16o,uxm,11w,86,8e,0,13hu,1lui
7,14df,1118,9k,30s9,8xf0,3nxg,2ua6,2gg3,13gq,5o06,23uw,d8,10ro,1c1z,3pd,1s5,16o,uoy,13a,81,7x,2,131u,1m2d
1z,148e,ztk,9h,305q,8v57,3miu,2tfd,2gfe,12ya,5mee,22qh,fp,10if,1bwb,3p8,1r1,16o,ux8,137,7w,6q,3,12k7,1mr3
7v,15wo,126u,a2,34hj,97z0,3roo,2znj,2gfy,14gj,5z2f,27i8,gs,12jn,1eej,3vr,1vm,16o,urd,11v,81,6i,3,140a,1q69
eu,13sy,103s,9d,2z61,8snu,3li3,2s8m,2gf8,12sw,5kei,22hb,fx,103o,1bdh,3o3,1rr,16o,uu9,13m,8r,95,3,12dj,1lcx
78,144p,zyz,9i,2zxt,8umm,3mi4,2toa,2gfo,12xt,5n4m,22ve,cv,10gx,1bxo,3n9,1qz,16o,uqs,12n,7t,6o,1,12q5,1mn4
8m,15io,11ut,9x,33v6,96iz,3rk8,2y6s,2gfy,14jp,5vw6,26h4,es,1296,1e3l,3rx,1s9,16o,uwt,130,86,9d,0,142k,1p0g
8,15dj,12ga,9u,33ec,94jp,3qhv,2x8z,2gfx,14f8,5twq,26d7,cy,122o,1dll,3s2,1tr,16o,uxz,12s,7n,6r,1,13xy,1ngd
6,15ji,12cz,9x,33me,95v4,3qry,2y6d,2gfz,14rv,5w9o,26xt,dq,12fx,1e5h,3ra,1sq,16o,uxy,127,7v,6o,1,13rz,1or9
c,14yb,10mq,9s,32ii,9177,3pmd,2wo3,2gg3,13l8,5st8,24u9,fp,114a,1cr3,3qa,1re,16o,uo5,137,8l,90,1,13sp,1ovl
3u,15tn,11lg,a0,34k3,989a,3s1k,2z1d,2ggi,14yc,5xg4,26xc,fb,12ck,1emg,3vc,1se,16o,urm,12w,8v,8v,2,146z,1qcg
5r,14iu,zmz,9l,31a3,8ycm,3o28,2uki,2gfr,13i8,5ooj,237s,f6,10o1,1cbf,3ol,1sr,16o,uub,144,8s,72,2,13a1,1o34
2j,163q,133n,a4,35l7,9b6e,3tfi,30ae,2ggk,15ji,60ac,289b,dw,12wy,1evb,3sn,1rq,16o,usv,11t,7y,6w,6,14uf,1pr5
93,13q0,zur,9d,2ywi,8s2p,3lht,2s8s,2gfp,12n8,5kb3,2276,cj,1056,1bif,3n0,1sc,16o,uul,14i,95,79,4,127n,1lra
2m,15g3,121l,9w,339a,947g,3q57,2xwm,2gfe,14bw,5vd9,26gg,cr,11tr,1dms,3tj,1se,16o,uo0,10m,6w,66,0,13q5,1oin
g,160u,14h8,a4,356m,99z9,3spx,30a0,2ggd,152b,5zyn,291k,dp,12zw,1ep7,3sa,1tt,16o,uqh,12c,7o,7m,1,14hg,1nx2
u,14pz,110p,9o,31cz,8z3c,3o7f,2vi2,2gg4,13iz,5qlh,24iv,ef,11de,1d21,3ro,1td,16o,ul9,12g,7r,6a,3,12yu,1nfi
2r,14ox,11t2,9n,31mo,8zni,3olb,2v6q,2gga,13st,5q2f,24xz,g7,1194,1cl4,3u2,1s9,16o,ur4,12s,7c,8i,0,13a5,1md5
1k,153x,12s9,9t,32od,933i,3pzn,2wyt,2gg8,14c8,5tv0,26iv,ct,11wx,1dcb,3ty,1uo,16o,uy4,12s,80,8f,5,13qa,1n0q
7o,14z4,117j,9r,329t,90z5,3p1e,2wdu,2gf0,13sj,5s62,250b,d1,11iu,1d8j,3s3,1ss,16o,ust,12e,84,6k,1,1385,1nti
w,13en,z4c,98,2xjo,8nrh,3j22,2qqn,2ges,12d2,5hc2,2101,d8,zeg,1ai6,3m5,1si,16o,uph,130,8j,82,2,11c4,1kvr
41,13su,zyx,9e,2z7x,8sgk,3lmq,2sic,2gg5,12jj,5kng,22dn,c3,105m,1be2,3i8,1tf,16o,ukn,119,7g,8l,2,12h2,1loq
4i,15z1,12q6,a0,3509,99f6,3sna,2z1u,2ggl,15i6,5xu4,27t7,e6,12gf,1e78,3we,1r8,16o,uh6,12l,7t,7o,1,14kh,1p2x
e,156l,1162,9s,32up,934g,3pzp,2wq1,2ggb,147s,5tbk,25io,h5,11m0,1dax,3r9,1t7,16o,upt,148,7t,6l,0,13n3,1opz
u,1492,10q2,9i,3044,8vez,3mk9,2tpn,2gfu,12zu,5n18,23nw,em,10f6,1bmo,3le,1r3,16o,unc,11z,87,7h,3,12lc,1m58
1r,163y,11yp,a3,357k,9ad3,3sqj,2zxh,2gg0,15hn,5z9r,27c8,e5,12eg,1edo,3sr,1sp,16o,un3,137,7x,7y,2,14cl,1qdz
4,154k,1046,9s,32kl,929c,3pk9,2wnv,2gg1,148w,5szb,24m4,df,11ar,1d9m,3pu,1qe,16o,uox,138,7t,5t,2,13di,1pmv
1z,15z3,137v,a1,34gt,96z7,3r7a,2zcu,2gfw,14ic,5yk3,283w,fc,12wf,1es8,3s5,1uk,16o,uso,11k,7q,8p,3,13sz,1ow7
b,13pe,zqs,9c,2yp8,8q0e,3kcx,2rxe,2gf7,1252,5j7w,21x4,e6,zxu,1b14,3of,1t4,16o,ur9,141,86,8q,4,1236,1lbv
gv,1364,y8q,97,2xff,8n5h,3j82,2qgr,2gee,11u8,5gg1,208i,e6,z1g,1a1k,3lx,1sl,16o,uwh,12s,87,71,0,11o4,1lnm
29,141o,zys,9g,2zlu,8t94,3lpk,2t3u,2gfj,12mt,5m4i,22sw,eq,108u,1bmw,3pk,1t5,16o,uui,14e,8w,7n,1,128i,1mco
f,15ew,11sh,9v,336s,93q9,3prp,2xll,2gfj,13ye,5urp,25zh,ex,11sd,1dfi,3qf,1r1,16o,uq5,14m,8t,8i,4,13hd,1o9o
21,16tb,161f,ab,36w6,9etb,3ubz,32bp,2ggq,162p,64df,2baj,f2,141b,1fuh,3vw,1um,16o,utl,10z,87,7i,2,14mp,1okx
t,152u,13dy,9s,326v,918v,3ot3,2wnp,2gf1,13t9,5st9,26j3,dn,11pb,1cz0,3n5,1tf,16o,uq8,10y,7b,61,0,133u,1lqw
3e,14xl,10yd,9r,31u4,8zrb,3odb,2wdh,2gfw,13jw,5skr,252v,dn,11e1,1d5c,3qo,1s0,16o,ut5,132,84,7q,0,134z,1old
c,15eg,11kg,9x,33ig,94yj,3qvb,2y5s,2gg4,14n0,5vzu,26b6,ci,11wg,1dr8,3sd,1tc,16o,umw,13f,8x,6q,2,1420,1pc5
1j,14rd,13dg,9p,31aq,8z24,3o27,2vrx,2gg5,13mv,5rar,269r,eq,11bn,1cjj,3qb,1tz,16o,ur8,11r,7i,67,4,12x5,1l2c
2e,13b1,yge,97,2xpn,8ntu,3jku,2qfe,2gey,122z,5gig,2097,ee,z75,1acq,3mu,1te,16o,uww,112,6x,66,4,11y2,1l9d
17,14rw,11g6,9o,31lu,8zg9,3ofv,2vib,2gfj,13il,5qw1,250p,hh,10z2,1cfl,3r8,1rl,16o,unj,12i,80,7x,3,132n,1n3v
y,1566,10zc,9r,32nu,928c,3pf0,2wcx,2gfo,141f,5s3b,24o5,ge,11az,1d3u,3s9,1tn,16o,url,125,72,5j,0,1395,1o1m
5g,166d,13j8,a3,359m,99eo,3s8x,2zz1,2gg2,153a,5zn8,28kq,h2,1311,1evg,3rc,1si,16o,uq2,12a,7t,6m,3,1479,1ovf
4,13bv,z2t,98,2xof,8nbo,3jbj,2qpg,2gee,11sd,5gv0,20rx,dq,zfl,1ajm,3o4,1sl,16o,urs,126,7o,73,2,11ka,1kpi
1k,15g6,14g6,9v,33rf,94lg,3qfz,2xjq,2gfs,14ki,5uju,27pz,e8,12d2,1dp7,3rl,1s8,16o,v12,139,83,6i,2,141z,1li7
1r,14fz,10y4,9k,30vf,8wht,3n1m,2ua5,2gfg,132u,5nxc,23p9,dd,10nn,1bxh,3p6,1t3,16o,ur9,11r,7x,8s,2,12vq,1lz9
o,15kq,114v,9w,33lu,950s,3qai,2xvh,2gfi,14rl,5vjb,25u4,f9,11qv,1dmd,3sg,1ud,16o,uru,12r,7b,5u,1,13p7,1pnh
4,14a9,zwa,9k,3097,8vy4,3mun,2u9f,2gff,12xu,5o0s,234u,d5,10dy,1bu1,3rn,1s3,16o,uip,11z,94,9f,5,12kc,1n80
6d,13u2,zpe,9d,2z0h,8rvk,3l5a,2s7u,2gf8,12kb,5k9d,224s,bs,zya,1b3y,3l6,1sb,16o,uw1,10r,7s,74,3,129v,1ls4
3h,16cc,1484,a7,361l,9bje,3td8,315v,2gg6,157p,61wf,29he,ee,13f6,1f5m,3yd,1sf,16o,upe,11u,7f,79,5,14tv,1p82
1m,156z,129x,9u,32vf,941w,3qgc,2xak,2gg2,147r,5u0m,267r,b9,120r,1dma,3yu,1ts,16o,uvc,13e,8j,8g,1,13n1,1nv3
u,15u3,12iq,a2,34v7,99cj,3sxh,2zmx,2gfu,1533,5z75,27pm,d6,12ll,1eh8,3to,1ug,16o,uod,139,7m,6u,1,14ni,1q0h
35,1454,10e6,9i,307g,8v1v,3mu9,2tqb,2gfp,1305,5mw3,236v,ei,10fb,1bvi,3q8,1t5,16o,uqh,141,8a,8s,1,12s8,1lzc
1u,15i1,11eq,9y,33y8,970w,3s19,2yfs,2gfz,14z6,5wnw,26gx,d5,11wb,1dmr,3wi,1r5,16o,usy,13s,8d,7d,4,14dw,1q3f
5m,13x5,101m,9e,2z4s,8su8,3lk9,2sj9,2gf8,12ns,5ko3,22nv,eq,10da,1bje,3r2,1ur,16o,unr,13m,80,6q,1,122x,1lu9
2t,152w,11jp,9u,32mv,92vn,3pzi,2x9i,2gge,143k,5uas,25qg,en,11r8,1db4,3pv,1st,16o,urn,14h,7s,6p,3,13ow,1oh6
v,14cn,zvt,9k,30la,8x01,3nmc,2ub1,2gfr,137u,5o2o,22ys,do,10nd,1c61,3ry,1vb,16o,usg,110,83,6p,1,134p,1nb7
40,15be,13cz,9v,32wo,93lo,3pvs,2xjy,2gg5,147t,5url,270u,em,122i,1dlh,3pp,1uc,16o,upg,13a,7e,7h,0,13gr,1mpl
5e,14yt,13el,9r,31ui,8ztk,3o0e,2wcn,2gfu,13bm,5ski,26i5,cy,11rb,1cyy,3pq,1t5,16o,uut,124,80,7g,2,12x2,1lke
3,1301,xui,93,2x4k,8m3a,3j1j,2p8s,2gfc,11s2,5duf,1z9v,dk,ykw,19iv,3im,1tw,16o,uoe,12v,7p,6j,2,11tu,1kul
c,15lo,12rg,9w,33jo,94pm,3q79,2xvr,2gfl,14c2,5vot,26y2,fd,122v,1dpd,3uf,1v1,16o,urh,12a,7g,6h,1,13fs,1nqe
p,15lt,128p,9y,33zy,95yo,3r47,2ygy,2gg6,14j6,5wi2,270a,e9,125j,1dz2,3t6,1s0,16o,uvh,14z,8j,7u,5,142n,1oue
n,15yu,13ev,a3,350l,9a11,3t4l,2zyq,2gfz,153p,5znr,28ju,ej,130h,1erh,3vm,1vc,16o,upj,14e,85,60,2,14kr,1pm0
5g,14pg,10cr,9n,31aj,8yl2,3nr3,2v78,2gfc,13cz,5prg,23zu,ex,10wt,1cn1,3sj,1uo,16o,uj1,137,8y,a4,1,133g,1not
2v,154b,11i5,9s,32ln,91q0,3p5p,2wpi,2gg2,1419,5tbu,25ow,fj,11og,1d80,3tf,1ts,16o,uvt,10r,77,75,0,13ir,1o84
1a,14pr,100o,9n,31im,8z3z,3o67,2v5g,2gg6,13lm,5q8o,23uc,d8,10xv,1co3,3op,1s7,16o,uwy,13w,7r,5l,0,137x,1oi2
3j,14sf,10jm,9q,31nw,90ev,3ozl,2w3c,2gft,13mp,5rwr,24ie,cc,1134,1cvj,3oj,1s9,16o,uij,11s,7r,8n,2,13bj,1ojn
ct,141g,1116,9g,2ziq,8t70,3lm3,2t4l,2gfg,12jt,5lya,23bd,dm,10fo,1bhu,3qr,1rg,16o,ukx,139,89,74,4,1248,1kyh
47,1467,122z,9h,2zsp,8tus,3lsf,2tez,2gf6,12nt,5mj8,243g,ee,10qc,1bo4,3ql,1s8,16o,uty,129,7n,7o,3,12hd,1k6c
58,13nn,z6w,9b,2yc5,8ph8,3jzl,2rnb,2gez,11wh,5itt,21en,dw,zmr,1ak2,3ov,1qt,16o,us9,124,8h,7l,2,11nm,1lon
3d,14r0,zt2,9m,31qg,903c,3ozi,2uvh,2gg1,13yt,5p43,23jy,eg,10lf,1c0u,3tv,1u3,16o,up9,13y,8z,9g,5,13ch,1o1b
1w,15ap,11fc,9v,33aa,94tp,3qut,2xkv,2ggf,14ft,5uzk,25v0,da,11mx,1dex,3qs,1qe,16o,uob,12p,7q,7s,4,13uz,1p2s
42,15np,12p3,a0,342s,97bn,3rrb,2z2m,2ggj,14jh,5xlu,27f7,eq,12im,1eda,3sn,1rt,16o,unz,154,90,8j,4,140n,1p13
1g,156h,11aq,9t,32it,92hw,3pfd,2wy5,2gfy,145f,5tbp,25d1,e8,1183,1cny,3sb,1tk,16o,uxy,12p,8g,81,3,139l,1o7s
34,14uf,1237,9m,31d7,8yg9,3niz,2uw5,2gfo,13lo,5pi7,2515,h6,1128,1c71,3l7,1s7,16o,ut3,12w,85,6y,0,12n0,1lhz
3p,14gj,10cc,9l,30yu,8xl8,3nu4,2ukt,2gfm,13gf,5ov9,23rs,fu,10q1,1c06,3mm,1u0,16o,v0q,12w,7j,6q,0,131r,1na1
1m,14ns,zhy,9n,31p6,8zoo,3ow6,2v69,2gfx,13oq,5q0p,23er,dp,10th,1cgr,3q9,1ur,16o,uwa,123,7w,6r,3,13dg,1osj
11,145i,zjl,9g,300w,8ud4,3mi5,2t4e,2gf8,1309,5luj,22e8,f3,104z,1be4,3no,1rp,16o,uqa,12e,7s,51,1,12ls,1mny
14,158b,12j2,9u,32wo,9384,3pu2,2xaj,2gge,149j,5u8z,26fz,br,11xu,1dft,3rw,1t0,16o,uyy,11w,7u,6w,0,13kr,1nm5
c,15lj,11lz,9x,33va,95u1,3qyn,2y6s,2ggc,14jn,5w83,26ds,e6,121m,1dvu,3te,1ql,16o,uj6,13f,8w,7i,0,13tx,1pko
3x,16f7,1488,a7,35zw,9bk9,3t92,314b,2gg0,157c,61lc,29gm,dj,13ha,1f9e,3wf,1w5,16o,uty,12o,83,8f,4,14lc,1p8k
9q,159i,118n,9w,33aw,94ce,3ql9,2xwf,2gfs,144q,5vpv,25v3,d3,11t4,1dvp,3tp,1v7,16o,ujp,12p,7v,8m,4,13wh,1peo
6,152o,1322,9t,32nj,92my,3puo,2wzo,2gfr,1413,5ttd,26oz,dn,11q2,1cz4,3so,1u2,16o,uyu,13d,8k,6r,4,13p3,1mm1
x,13sx,101o,9d,2yv1,8rde,3kvb,2s7y,2gfi,12h1,5jsx,2262,fj,zu3,1b1j,3ob,1r5,16o,ume,130,84,7l,0,122o,1l9q
4u,15xi,12ia,a2,350q,992i,3sl1,2zod,2gg9,159b,5z71,27pl,cj,12om,1eng,3xk,1t1,16o,uur,12r,7s,79,2,14kq,1py1
1s,159e,10ul,9t,32pc,939x,3ptd,2wyq,2gfi,14ar,5tcd,255n,et,11s1,1dmk,3r5,1sj,16o,us5,13a,7y,8u,2,13c5,1otw
2f,14nv,11h6,9n,31ce,8yx2,3o07,2v5w,2gg1,13l9,5pr9,24nz,dn,10zd,1cb0,3rr,1tt,16o,ujo,11b,7b,6o,1,134u,1mfs
80,15dw,12f3,9v,33do,94st,3qnz,2xl3,2gg2,14ro,5uut,26kp,eb,11w7,1dgj,3t6,1qq,16o,umo,11m,86,7f,4,13zd,1nva
3,13h4,yqe,99,2y5g,8pnj,3kbx,2qzz,2gfm,121h,5he5,20rg,cy,zek,1afi,3sj,1uk,16o,uh6,144,8f,8w,5,11te,1lho
26,172j,12vr,ae,37u8,9hv6,3vph,337z,2ggd,168d,65sj,29qk,f1,13wq,1gkc,3z3,1ti,16o,uyq,12a,7c,6a,1,15dj,1sw8
z,1533,10ez,9r,327j,918y,3p2m,2we9,2gfy,143d,5sdl,24mk,ds,11bh,1d2v,3qr,1w4,16o,usm,13r,8b,5r,1,13ev,1p2s
7p,13x3,zf3,9e,2z8x,8t66,3lr0,2sir,2gft,12yc,5kwo,2238,dw,zyp,1bc8,3ng,1rl,16o,uwm,12k,8i,6f,1,129t,1mb2
5a,13lf,z7f,9c,2yo2,8qu1,3ktt,2rxc,2gex,11wx,5jm7,21iv,bj,zp1,1avf,3p8,1sb,16o,uuo,13v,7g,59,1,124n,1lwz
2z,163a,11hm,a3,358y,9a2n,3slq,2zyb,2gft,153m,5zat,2785,ej,12db,1eko,3uo,1tg,16o,up6,11y,87,5s,2,14fm,1r64
c,13ll,zxm,9b,2yhi,8qc3,3kim,2rn6,2gg4,12dj,5iqx,21vp,ec,zpf,1ap9,3mj,1ty,16o,utt,129,8b,86,1,11vs,1kvc
61,13rb,zdz,9f,2z85,8sc4,3lpj,2stq,2gfq,12jx,5l94,21xx,as,105v,1bpy,3mt,1tn,16o,upk,11a,75,7j,5,12n4,1min
20,13r3,yqq,9d,2z3k,8skz,3m08,2s7p,2gfm,12r3,5k8n,218x,cb,zxu,1bdp,3ni,1r0,16o,uxx,137,7n,5c,1,12jt,1mqz
4z,12ro,xt3,8z,2w4u,8jfo,3hqp,2o2x,2gex,11rd,5bit,1ypb,el,yb4,192g,3me,1tx,16o,upg,13a,7k,7q,2,111t,1jns
4l,14jv,12e6,9l,30z1,8xgc,3naw,2uly,2gf8,13l8,5ose,24zz,eb,110y,1c3h,3qi,1t5,16o,uq2,129,86,7z,5,12u9,1l0y
6i,13x2,zhg,9f,2z6k,8sf0,3lbj,2ss8,2gfi,12ew,5lfl,226c,dx,1013,1bc2,3nx,1r7,16o,uqk,148,8p,8p,2,1248,1mgn
1y,1507,11oz,9s,32gy,91y6,3pl4,2wnp,2gfm,13zh,5t7l,25gx,e5,11kd,1d5n,3sg,1qk,16o,upj,11w,86,8n,5,13oa,1nm0
a,165w,12u2,a6,35hq,9bql,3tja,30uu,2ggo,15p7,61cx,28he,ey,1312,1f5m,3y5,1tk,16o,uv5,12u,7s,7r,0,14p0,1qnu
2h,16kl,135h,a9,36aa,9d3z,3ts2,31pl,2ggi,15nf,63a3,29dg,g7,134z,1fbh,3v7,1sp,16o,uqv,116,6j,7k,0,14jw,1rm4
4j,14le,1162,9o,31bt,8z7t,3ogd,2vgu,2gfh,13jx,5ql2,24o7,fa,10uq,1c7q,3ux,1s9,16o,utf,129,8l,7v,2,1384,1n5f
c,14lx,112p,9n,31cs,8yx7,3o4s,2v7h,2gfn,13f5,5q92,24ko,df,111c,1ckm,3rw,1sz,16o,up7,11s,87,8h,1,1342,1n6m
3,16ct,1326,a7,35n7,9bkn,3t0j,314c,2gfu,1552,61v7,28kd,eb,12yq,1ey5,3tp,1s5,16o,uqf,12f,83,6p,1,14er,1qfp
el,14cn,1098,9j,30ik,8vhn,3mi5,2u00,2gg5,12yh,5nu2,2361,d6,10oy,1c65,3sn,1s4,16o,uo7,11i,7v,7l,3,12hh,1mut
38,13mn,z32,9a,2y81,8p3z,3jtu,2rat,2gf3,1262,5iat,21gi,er,zm1,1avl,3mi,1t0,16o,uv2,14g,8n,90,1,11px,1lrw
2v,15ad,11a0,9v,332y,93qn,3q9a,2xl8,2gg7,1472,5uzm,25mg,dq,11ub,1ds8,3sr,1rs,16o,v25,11u,7x,7w,0,13o6,1p06
7n,15w7,13fc,a1,34ic,984m,3rpx,2zcr,2ggq,14ry,5y2g,280x,dj,12og,1ehm,3uh,1un,16o,ulj,11p,7z,7g,1,13xt,1o6y
y,154l,125i,9t,32jk,936t,3pqo,2wy0,2gfo,14h8,5tql,262f,cd,11xm,1dbw,3s4,1tb,16o,use,13p,8b,8u,0,13nb,1njy
y,13ie,zv5,9b,2yca,8pb0,3kdq,2rn5,2gfh,125b,5ixt,21zk,dc,zpp,1aqa,3or,1t9,16o,ur3,13x,7r,8j,3,11t5,1kzo
1u,15b2,11ru,9u,32uk,934c,3pj6,2xbx,2gfu,148r,5u1y,262l,dq,11sx,1dgv,3rz,1s9,16o,utw,11h,71,6m,5,13bv,1ohh
s,151z,11a7,9s,32fj,91yh,3pj2,2wo7,2gfp,13r3,5t8c,25fp,ff,11nk,1ddj,3p0,1uf,16o,uje,128,8n,9g,2,13m5,1o94
e,152h,11mh,9r,32j2,9246,3pdo,2wdu,2gfp,1496,5s9i,259z,el,11k8,1d3r,3q0,1tu,16o,uor,11h,7q,64,2,13k1,1ncw
5e,14bi,10bj,9j,30n6,8ws6,3niy,2u0h,2gft,13fo,5nsh,23as,b9,10gf,1bul,3le,1p1,16o,unr,12o,84,8h,5,12x9,1mrr
1v,13jc,10om,9a,2y5f,8pbg,3k71,2rcw,2gfj,11xa,5iji,228x,eu,zti,1aj2,3n7,1s3,16o,umn,11y,7z,69,0,11qc,1jsi
1f,15g0,12ac,9v,33fu,94yp,3qo4,2xl3,2gfw,14m9,5ut7,26gz,ev,11yc,1dch,3r8,1qr,16o,up8,10u,7b,5y,1,13wg,1nyy
86,15f2,12km,9w,33e4,941q,3qab,2xwd,2gfh,14ff,5vh5,26ww,d6,121g,1dnm,3sg,1tp,16o,uhi,141,8k,7t,1,13p3,1o5t
40,14zj,10gf,9q,32ak,9102,3p34,2w2r,2gg3,13ta,5rjt,24lb,ef,114s,1cu6,3lo,1uk,16o,ul7,13q,85,8d,1,13ek,1ok2
9p,14nb,10bo,9n,315y,8y0t,3nof,2v64,2gfw,13h4,5ptp,23vr,d5,10p0,1cbm,3pd,1u7,16o,uue,13t,8o,6p,1,12ue,1nk4
87,1682,11mv,a5,35ep,9aqs,3t0y,30k2,2ggd,1575,60xx,27l6,dw,12h1,1erw,3to,1u1,16o,upd,11j,82,6b,1,14e7,1rw2
69,14vi,zou,9p,322s,910q,3p1u,2vsf,2gg1,13sb,5rds,23l9,dh,111x,1cx0,3qd,1so,16o,usm,11m,8c,71,3,13gd,1p14
t,15ly,11n1,a1,348q,97k4,3sbd,2zdg,2gfo,14lb,5yjm,26yh,cj,12gc,1em0,3rq,1s3,16o,uk4,10x,7k,70,1,14in,1qgy
5o,14xj,126p,9q,31sk,8z6f,3nug,2w2r,2gfz,13hv,5rxy,25q6,cw,11t3,1d6n,3uz,1t4,16o,up9,112,7y,88,2,12ze,1mr5
15,14eb,zt0,9m,30l5,8x7z,3nly,2uv9,2gfo,134x,5plc,23fv,d1,10pd,1cco,3wm,1u1,16o,us4,130,8d,85,7,12o8,1o91
46,15tf,13be,9z,34du,974d,3r6f,2yrz,2gfs,14r8,5x9s,27ui,eg,12rf,1eec,3ws,1wu,16o,ulk,131,7o,7w,1,13y7,1o3j
w,14rd,11ti,9p,31s0,8zdh,3od7,2vsb,2gfu,13bd,5rds,25b2,dj,11go,1cy2,3rj,1vi,16o,uu3,11v,8a,6p,0,136a,1mvy
30,15cz,12ye,9v,338t,93vl,3q8y,2xkr,2gg6,146j,5uuy,26wp,dr,121v,1di4,3qp,1qt,16o,uqy,13f,8e,79,1,13r3,1nel
1r,159j,142t,9v,335s,94bh,3qh1,2xl5,2gfw,14co,5v0n,27hx,ci,12ed,1dyl,3sb,1ss,16o,uww,120,82,8m,2,13ro,1m2i
3f,15od,13bz,9y,342h,96qh,3rhy,2yfx,2gg6,14n9,5wbh,278i,ev,12dy,1dx0,3s3,1td,16o,upr,11t,7i,7l,2,143h,1n9i
kn,15uc,13r6,a0,34bx,97le,3rlb,2z3c,2gg1,14yh,5xy0,283b,dx,12lr,1ec5,3qx,1tm,16o,us7,12u,8m,5z,1,142m,1nrj
7,14dy,11eg,9k,30o7,8w9i,3mwb,2ua1,2gfi,1387,5o7q,247r,c1,10u5,1by4,3mn,1s4,16o,uqh,127,84,7q,0,12sp,1lw5
65,15m9,12yt,9x,33t1,95if,3qto,2y6l,2gfw,14r5,5w00,27bu,fv,12d5,1e1f,3uo,1tg,16o,uq8,11v,7h,5n,0,13nf,1nui
m,153k,12mu,9s,32nv,92b9,3pis,2wo9,2gfi,14a1,5t3e,2669,dl,11up,1dgl,3uy,1rw,16o,uq5,13s,87,6w,4,13ip,1mom
1q,15d4,11td,9x,33nj,95df,3r6q,2y62,2gg3,14in,5w57,26gs,d0,11v7,1dpv,3ti,1ul,16o,ui4,12t,7u,79,2,1492,1pba
3f,1611,12p6,a2,34x1,99jp,3si2,2zo2,2gfy,1596,5z55,27ng,ee,12ly,1edu,3rh,1s4,16o,uy2,12y,87,6m,3,14dg,1pem
2f,13wd,z45,9g,2zs3,8vdt,3n9j,2t3x,2gfg,136n,5lys,21up,c3,1070,1bom,3tn,1tk,16o,uoq,13e,85,8w,6,132g,1n3x
16,14kb,11nx,9l,3164,8ymf,3o6i,2ume,2gfd,13j1,5ow0,24mi,dr,113p,1c8p,3qw,1s0,16o,unn,11n,7x,7a,1,132b,1ltl
2h,16rl,13ox,ab,371a,9f3l,3us6,32br,2ggf,15p6,64ba,29s6,hl,13d4,1fms,3us,1sf,16o,uml,13d,8j,7z,1,1516,1qzs
2p,14ci,ztn,9j,30gt,8w2m,3mth,2u1f,2gfs,132g,5nmd,234d,ch,10jo,1c0p,3pi,1qr,16o,urr,122,7z,6x,1,12mu,1nhv
1i,16b4,12n1,a7,35uu,9c6r,3tql,314k,2ggt,15fg,61zq,28hq,dy,12xy,1ew7,3tq,1wx,16o,utk,11y,8j,91,7,14o0,1r2y
62,14gw,11lb,9l,30v4,8wz6,3njp,2uln,2gg1,13a6,5otu,24jy,dv,10vu,1c4b,3pz,1ro,16o,unh,13j,7k,6s,0,134g,1lxj
j,14m4,10x4,9o,31ob,8zp1,3owf,2vj9,2gfl,13r2,5qn6,24hi,cz,113s,1cm5,3x4,1rf,16o,uik,11t,7u,5x,1,13dx,1nft
36,15g8,12wq,9x,33q3,95gk,3qpu,2y6y,2gg3,145t,5vzg,2728,ed,12cv,1e3b,3ts,1s8,16o,usq,12t,8v,7g,4,141d,1npo
28,142w,zmd,9g,2zrd,8tkr,3lyd,2t41,2gf8,12p4,5lzu,22g6,f2,10c0,1bo5,3ov,1rx,16o,ull,125,7v,74,1,12ky,1miz
3f,14nj,117p,9l,30wb,8x0f,3myy,2uld,2gg6,13cb,5oxc,24az,ff,10wp,1c7u,3qq,1s1,16o,ult,123,7x,87,2,12ga,1mb4
hf,13c8,zha,98,2y1p,8o8u,3jys,2qr2,2gey,12bu,5gw6,213m,di,zgv,1aer,3lz,1ud,16o,uu1,11x,7l,5v,2,11v9,1kfh
1a,13wr,11iv,9e,2z9m,8s1s,3lbj,2shk,2gey,12gm,5kr8,23b7,ec,10jn,1bkp,3o2,1ru,16o,um8,12s,86,75,5,12ab,1jz3
n,15pv,12v9,a3,34nz,98mb,3sl6,2zzo,2gg2,14up,5zl5,27yt,em,12pu,1elr,3s2,1rv,16o,uqm,12z,8c,9f,4,14o7,1pqr
88,13xm,zqw,9d,2z6v,8s20,3l30,2s9k,2gez,12ah,5kgo,2271,gc,103r,1b74,3np,1t5,16o,up0,11u,7r,8f,2,122e,1lua
73,152k,12m3,9r,32iw,92em,3pn4,2we3,2gfw,14e1,5sn2,25x1,dy,11r5,1dej,3qd,1qt,16o,ut2,146,8h,7g,1,13ih,1mgf
1,16q5,134c,ad,370t,9fpr,3v6f,32xl,2ggx,15xz,657k,29re,ez,13ol,1g6v,3yd,1ri,16o,uun,11j,83,6x,2,155g,1s7z
11,15ms,12ud,9y,33ya,966e,3r5v,2yhl,2ggg,14p4,5wm0,2772,f5,12bi,1e07,3qo,1sv,16o,utj,139,7v,71,1,13w8,1o32
17,14gw,11f7,9m,316d,8yvk,3okj,2uw9,2gfg,13w2,5pey,24cb,bs,1149,1ci1,3ps,1r2,16o,upv,135,7h,5p,2,13co,1m8x
2y,14uy,10oa,9q,31p9,906i,3olq,2w27,2gg1,13qg,5rvw,24mv,e9,117z,1cq5,3rr,1sp,16o,uu7,13j,8t,9t,4,1310,1o9v
5h,14dx,110d,9k,30kj,8wf6,3nc4,2u9l,2gfv,132v,5ogz,243f,di,10pq,1c39,3m2,1ry,16o,uk3,12k,82,6l,3,12rj,1mjk
47,15ek,10f7,9v,3385,94ip,3qez,2xjq,2ggg,14ep,5ut1,255j,eh,11on,1dr8,3tz,1t4,16o,utt,12k,7o,6n,1,13l0,1q4x
2l,143n,10rj,9i,2zs9,8uwd,3mj3,2tpx,2gfj,12x9,5myp,23dt,bh,10hc,1bov,3r4,1sq,16o,ut6,12j,7y,7i,1,12ds,1ltg
8,16u0,12xg,ab,376w,9fmh,3v2w,32cg,2gge,166r,64cp,297g,dw,13mb,1ftc,3yy,1u3,16o,uo5,12a,7y,7a,2,1547,1ro7
p,13b0,10q9,96,2xk5,8miy,3iw3,2q54,2ged,11pb,5g4z,21xt,f1,zm4,1aa2,3nh,1rp,16o,uoj,11i,7x,6j,1,11go,1irc
25,14hn,zv0,9n,310y,8yl5,3ocy,2v67,2gfj,13l3,5q5n,23p2,c3,10ll,1ca9,3p5,1sf,16o,ukx,12u,7y,6s,2,131f,1omg
15,146q,10lm,9i,301n,8uye,3mcg,2to9,2gfc,12q3,5mwx,23bo,ds,10og,1bx2,3oq,1ra,16o,upe,12b,82,7a,3,12f9,1lw5
81,166a,12zz,a5,35qu,9axu,3t9n,30k7,2ggd,15dv,60q3,2860,dv,12t0,1esv,3q5,1ug,16o,ur1,12u,8g,8k,2,14vh,1pvc
i,153k,112v,9s,32ch,91jx,3ox8,2wny,2gfz,13di,5swm,252g,d9,11f3,1d0j,3sv,1to,16o,uq0,14h,8m,6z,3,134x,1oby
f,153b,11hb,9r,32fx,912u,3owc,2wdu,2gfd,13vq,5s6h,2544,fe,11gv,1d55,3r9,1sr,16o,uq3,124,7l,7w,3,13ec,1nfr
v,14ei,10i6,9l,30ti,8wmg,3nex,2uk4,2gfi,13br,5owr,23wr,e9,10tx,1cf0,3qc,1qw,16o,ur4,136,8k,7x,6,12ze,1nez
2l,15nz,11o4,a0,349g,97oa,3s1c,2z2k,2gg8,14xn,5xqo,26tf,bz,124q,1e3l,3sd,1qn,16o,urd,13q,87,61,2,14ct,1q7u
1k,15y6,13nk,a2,34og,98c2,3rs2,2zmp,2gfw,14t0,5yxl,28j9,ei,12sa,1eid,3s2,1rb,16o,uxj,115,81,7h,3,145a,1ouw
dp,17qj,156l,an,39oc,9nmr,3y41,35x4,2ggr,173u,6bd2,2che,g8,14x0,1hht,3xq,1u5,16o,uko,12a,7x,9t,3,15x8,1spk
z,14fz,12ej,9k,30re,8wo7,3nd5,2uav,2gfp,134q,5o3b,24ow,dm,119g,1ccm,3p7,1rn,16o,ulo,12a,7t,5p,1,12wo,1kik
4e,1417,10hk,9h,2zoc,8tka,3lyf,2tg1,2gfo,12hq,5mhl,23dr,e8,10eh,1bpg,3ob,1tr,16o,urp,12w,7s,7b,1,12dx,1m5e
z,15ni,13o5,9z,3473,96uj,3raa,2yrl,2ggm,14qa,5x0z,282j,d5,12l5,1e5p,3t4,1qu,16o,uyp,12m,7k,7f,2,145s,1nsj
1f,14s6,zfs,9n,31vg,8zvb,3ots,2v77,2ggc,13sg,5q74,23hs,dh,10yd,1cog,3tq,1st,16o,us1,126,8k,8o,1,13ez,1p3c
3,160q,140f,a3,35bw,9act,3t3o,2zzj,2ggc,15bf,5zl5,28sy,fl,12wj,1elo,3vf,1t4,16o,unm,133,80,7t,1,14l6,1odz
3c,154h,12mx,9s,32m3,91ku,3p5z,2wof,2gfn,13sr,5t57,26lk,cw,11sx,1dc4,3rv,1rw,16o,uo6,12w,8r,7p,4,13cz,1n4x
a,15jf,10i5,9y,33lt,954w,3qhj,2yhd,2ggc,14ci,5wod,25ph,do,11wo,1e25,3wk,1vr,16o,ur8,12g,7s,6h,2,13vp,1r4b
4q,14nj,10xl,9m,3115,8xu7,3nk2,2uw4,2gg1,13dh,5pch,243e,do,10t9,1c8n,3n1,1qu,16o,uvw,132,8h,84,0,12tc,1mqt
3x,1611,12ie,a3,34u7,993m,3rzc,2zy3,2gg8,14yy,5zah,27nu,eh,12tj,1eu5,3zq,1vt,16o,uln,12y,83,70,1,13u1,1pss
bj,13z7,zp3,9g,2zku,8tqw,3mev,2t2m,2gfb,12kx,5m2o,22rh,d0,107k,1bif,3t8,1sp,16o,uqp,14w,84,7x,1,12mh,1msp
4d,14jk,10k9,9k,30j3,8vif,3mbh,2ubd,2gfc,12yx,5oed,23ms,fw,10re,1c2r,3q3,1s6,16o,upx,13y,7r,6o,2,127l,1mqg
11,143t,znz,9h,304b,8v0v,3mwp,2tef,2gff,136a,5mmv,22ja,cn,105t,1bm3,3n6,1s6,16o,uz8,149,8o,92,6,12wd,1mys
k,14f1,136w,9n,3159,8y94,3ode,2v72,2gfg,13e4,5qc8,25u0,cp,11bv,1cd4,3qp,1u6,16o,uv7,13j,8l,9f,2,13ew,1l1w
41,14qn,10kn,9n,31hq,8y8m,3no8,2v57,2gfs,137n,5pus,24ek,hh,10ur,1cdd,3sk,1tm,16o,uus,13v,7p,8v,1,12w0,1nng
1n,13go,z76,99,2y4b,8oq8,3ju3,2r0v,2gff,1235,5hl1,214g,f8,zga,1af8,3kx,1ro,16o,uwf,13x,8o,98,2,11u0,1ktj
2g,1429,ztn,9g,2zp2,8u1b,3m9r,2t53,2gff,12pv,5lsy,22kb,dl,zvg,1azd,3on,1qj,16o,ut2,125,7u,6s,0,12ke,1mdo
cl,137r,z94,97,2xt2,8oh5,3k9r,2qej,2gfk,12e9,5gpw,20sp,ap,zft,1al8,3ol,1rx,16o,up8,13c,88,8g,0,126f,1ko4
2m,149u,10f4,9h,30b0,8v90,3mdp,2ten,2gfj,136t,5mg4,232r,fd,10j7,1buv,3pp,1sg,16o,umt,137,8f,7z,1,12gl,1m6f
8j,14yg,10iz,9q,31um,90e6,3oe3,2w2k,2gf7,13ql,5rpd,24lp,fp,116v,1cx2,3rh,1qr,16o,uu4,134,88,6r,3,133b,1ogm
x,1408,10bw,9f,2zk4,8smj,3lgc,2ssn,2gfq,12nk,5l3h,22mf,bf,104v,1b7q,3q4,1tq,16o,uun,13p,7d,7s,1,1293,1liz
11,16f3,14ve,a8,366j,9c9q,3tso,31gr,2ggo,159j,62d3,2a62,ee,13al,1f21,3uz,1vd,16o,upt,11d,7y,71,0,14wc,1p17
4d,14ar,12l4,9i,306g,8ubv,3m3j,2tpt,2gfl,12lv,5n63,24w7,gk,10z5,1bw9,3oa,1ud,16o,uq4,12z,7t,8l,3,12el,1k33
1l,1590,11jk,9u,335t,93gy,3q6m,2x9f,2gfz,14as,5ub5,25xl,dt,11te,1dl9,3ux,1t3,16o,um4,117,8e,87,2,13qx,1oqp
5,1507,1150,9r,32aa,91nw,3paq,2wds,2gfw,14er,5sha,256f,ci,11j8,1d52,3ts,1rw,16o,uj4,12n,8h,9n,0,13ll,1odk
54,14fo,zr0,9n,30yq,8xyt,3o2e,2v75,2gf6,139o,5q19,23gf,cj,10n7,1c6i,3pu,1uc,16o,uti,120,7f,56,1,1353,1ohw
cb,14d8,11q8,9j,309a,8uyi,3m6z,2tz5,2gfm,12th,5nsk,2495,d0,10uw,1c0g,3my,1t1,16o,unr,11k,88,7l,4,12bf,1laz
6,14la,104c,9n,30yp,8xoz,3ndb,2v7j,2gfk,1346,5pu1,23s6,dw,10hy,1c0u,3qn,1ue,16o,uqc,125,7y,7w,2,12nr,1o3x
4g,14uc,117n,9p,31ls,8z85,3o7a,2vtk,2gfx,13eq,5rh4,24zf,e5,11aa,1cwq,3pu,1sn,16o,us1,127,8e,9k,5,12xu,1njf
2y,15kr,11x0,9x,33uk,96mz,3rfy,2y69,2ggi,14tt,5vsz,26fr,g7,11qv,1dhl,3qc,1s7,16o,uuh,12l,7w,6p,1,13va,1orl
z,150t,1182,9u,32rc,92wf,3q3n,2x9b,2gg1,13vn,5u18,25g5,c9,11bz,1d1x,3qf,1ua,16o,umc,13c,8e,6y,4,13ux,1otu
4b,13tb,zrd,9e,2z08,8ssr,3lt3,2shx,2gf8,12mb,5kfh,21zz,e0,zs5,1aub,3pb,1sm,16o,uq1,14w,9i,9h,3,12fe,1lto
2u,16eu,14ds,a7,35xa,9c49,3tis,314i,2ggj,15e1,624b,29mr,cz,13ln,1fk4,3vv,1su,16o,uo3,124,82,7h,4,14jt,1p8g
4g,13co,yn0,98,2xrj,8o0c,3jqt,2qpx,2gf5,121p,5gud,20hb,df,z78,1a94,3n6,1r0,16o,urq,13t,8g,8b,1,11lc,1l6v
3b,13fe,zya,99,2y2u,8p4n,3k4v,2r1o,2gf0,1241,5hsa,21nj,cu,zog,1aic,3p9,1sp,16o,uu9,13d,86,8q,1,11ys,1ke2
2a,158z,11pv,9v,33af,94sj,3qs0,2xk7,2gfi,14f0,5uhv,260w,do,11za,1dri,3va,1sf,16o,urm,13g,7y,96,3,142a,1op3
6,162i,12fi,a4,356y,99mp,3soj,3083,2gg1,154p,60ak,27xg,ff,12px,1es0,3x3,1t6,16o,uu5,11y,7v,7u,4,14d6,1qdr
4w,13nh,yu5,9d,2ykx,8rdr,3l15,2s7f,2gfs,12jp,5k37,21ay,b9,zyd,1bch,3pj,1su,16o,uql,127,8b,6s,4,1212,1mgc
78,157q,11jb,9u,32v1,93ib,3q3s,2xap,2ggn,1403,5ub0,25er,bf,11pm,1dht,3tm,1rr,16o,ukq,134,7s,85,0,13ku,1odx
38,16z3,145m,ac,37pk,9h2z,3vqg,32ly,2ggm,16el,64mb,29ze,fh,13n5,1fv1,3wz,1tx,16o,ut5,11l,7p,77,1,15fm,1qjn
2b,144q,113y,9h,304t,8utu,3ml7,2tfq,2gfl,12v5,5mef,23ip,co,10fc,1bju,3m7,1rc,16o,uu2,140,8f,af,3,12nl,1l8w
2g,13xf,10pr,9g,2z9b,8suy,3lhr,2t3v,2gfc,12gk,5lmh,2339,dc,109j,1bd0,3og,1qx,16o,utp,11a,84,6h,0,1270,1l75
11,14re,10gw,9o,31h6,8zk7,3oht,2vht,2gfl,13pi,5qwp,243l,co,10xy,1clo,3r6,1t5,16o,uzw,12r,8c,89,2,134g,1o0z
3k,14v8,11ky,9q,31y9,90hv,3ou7,2w33,2gfc,13x5,5rng,24zf,fn,11bx,1ct3,3q0,1vc,16o,uo0,13y,8a,8z,1,13cd,1mz6
d3,16s8,1468,ad,3747,9fwu,3v8c,32y3,2ggb,15vo,65s3,2ah3,dx,13vo,1g4f,3xp,1t3,16o,umq,12l,7v,74,2,159n,1r69
9n,14ee,10hy,9j,30n9,8wdg,3n19,2u0p,2gf8,13bf,5nt7,23rk,dy,10j1,1bpm,3rv,1ri,16o,ujn,129,7c,6y,6,12pn,1mx0
1p,13w9,znh,9f,2z9p,8srj,3li6,2sva,2gez,12i9,5lcd,22dq,e6,106g,1bi0,3ok,1sy,16o,uuo,12k,7s,6z,2,12da,1mix
18,14lz,104i,9l,318f,8y6r,3o22,2ule,2gfw,13o9,5oq8,23mo,es,10mm,1c3w,3nw,1r4,16o,uuc,11u,88,95,2,1342,1nay
22,16ie,14v5,a6,367o,9c99,3te1,30ua,2ggb,15ob,61ia,29xt,hf,13fy,1f6l,3sz,1ta,16o,ui5,12i,81,7u,0,14kf,1olb
f,13ht,z61,9c,2yau,8qct,3kt1,2rxp,2ger,12be,5jgp,21m2,bc,zsq,1b6d,3mu,1un,16o,ujz,11j,7i,71,3,122z,1m8h
73,14in,11vg,9l,30sa,8xha,3neq,2uml,2gg6,13lh,5p5i,24tv,dx,10rt,1bxx,3o5,1s0,16o,upt,13s,7s,8o,2,12nl,1lqb
3y,1610,131e,a4,354a,9a8f,3stu,309c,2gft,155r,60en,28ge,dz,12xf,1evh,3ro,1rp,16o,up4,123,7a,5x,0,14d3,1q0t
y,158r,13da,9u,331f,945o,3qil,2x9f,2gfv,1474,5uc5,26vv,cp,126n,1dr7,3t8,1sl,16o,uqf,11p,8m,6y,5,13sb,1me4
8i,1437,z8c,9j,2zvd,8usx,3mc5,2u0a,2gfd,12wr,5npx,22qx,en,101z,1bkn,3na,1t5,16o,ut9,11q,7u,7r,0,12jf,1o39
12,14p2,zt5,9m,30yv,8y0k,3nhd,2uvt,2gfz,138n,5pim,23nm,fm,10rj,1cij,3ns,1sz,16o,uvq,11t,83,6g,3,12lq,1oad
3t,16zs,13c1,af,37tz,9hzl,3wfg,33ip,2ggn,167m,66l3,29zi,ck,13qy,1g4h,3yt,1tj,16o,uzt,11k,7m,7l,0,15o9,1so1
7z,15yi,13kv,a4,34rr,98rr,3sdl,3088,2gfv,14mm,6030,28mr,e4,12v7,1enp,3uf,1t0,16o,usu,12d,8f,9d,2,14eb,1p6o
1p,13l3,z65,9a,2ym9,8q1i,3kvg,2rd4,2geo,12cd,5ibl,2192,db,zk8,1as9,3s4,1sc,16o,uua,13s,82,9x,2,120m,1lel
19,14tm,zxv,9r,31wm,90ys,3p80,2wen,2gfw,13vu,5sqz,24d9,c8,114a,1cvt,3sl,1rx,16o,upj,148,7v,7n,3,13ap,1pny
2z,1503,11s5,9u,32i4,92un,3pxt,2x9r,2ggf,147n,5uao,25zr,bt,11qy,1de6,3s0,1u7,16o,uyv,118,7q,7d,2,13to,1obb
11,14ro,zxm,9o,320i,90mw,3pb9,2vi7,2gg0,143q,5qx4,23uc,d5,1121,1cuj,3r3,1pz,16o,uq7,10z,80,6w,0,13nt,1ohg
5m,13u1,zc2,9c,2z4m,8s0i,3las,2rxa,2gfb,12mk,5jis,21o4,cj,zkh,1ap3,3qz,1ul,16o,uzz,12q,7t,67,3,129p,1lwu
3s,157w,11fs,9t,32qi,92ii,3pht,2wzp,2gfs,1419,5tp7,25qx,f1,11p6,1dct,3r4,1rl,16o,urs,10q,7x,77,2,13cs,1oo6
15,14jy,11gm,9m,30xy,8x5k,3n6r,2uvu,2gfs,12yl,5p6l,24ma,dq,10ub,1c1f,3q7,1ua,16o,umb,123,85,91,3,12pr,1m8m
3c,16om,14gq,ac,36rn,9edo,3ues,32mn,2ggd,15el,64o5,2a5d,dj,13sc,1fxi,3x5,1xn,16o,us0,11w,7v,6r,2,14ww,1q4f
1m,140y,106t,9f,2znm,8tjy,3m06,2su8,2gfr,12n4,5lj0,22ql,fc,10ez,1boz,3q9,1ql,16o,uo5,11k,86,7h,2,12eg,1lu7
1h,14jb,10v2,9o,31pb,8zdk,3p3v,2vh6,2gfw,13m3,5qga,24fu,as,119f,1csx,3qi,1so,16o,uof,11c,7w,78,1,13q4,1nll
q,13yj,1155,9g,2zgp,8thc,3m3l,2t3j,2gf9,12mr,5lun,23gs,ev,10gd,1bks,3ng,1s0,16o,uny,114,7q,9p,2,12h9,1kuy
9,15tu,12j7,a1,34je,97ke,3rui,2zbo,2gge,14nv,5y7f,27hr,ff,12cb,1dyc,3t1,1tk,16o,una,13n,7j,5w,3,147z,1pg4
55,1593,111g,9s,32ph,92t6,3pi8,2woz,2gg1,149s,5t93,25ez,el,11gp,1d43,3pe,1tl,16o,urr,12d,8h,70,7,13b9,1owl
6b,152b,11hj,9p,327m,905f,3o7q,2vsa,2gfn,13si,5r6t,24xb,gc,11g5,1cvj,3u0,1to,16o,uq8,11j,8h,7s,2,1318,1n26
60,15mn,10tz,a0,33yv,96la,3rl1,2z2o,2gfr,1488,5xw8,26eu,e1,127q,1eex,3r7,1t4,16o,unf,11p,7l,6j,1,140r,1rgo
3v,14i8,10d3,9m,30sr,8wda,3mwj,2ux4,2gff,1317,5pmk,23wd,dw,10tx,1c5u,3o3,1s0,16o,us3,12b,8c,6z,1,12kj,1nmc
1x,149k,10kj,9j,3075,8vfo,3mlw,2txw,2gfr,12t4,5nl8,23eb,e1,10ke,1bxp,3pn,1v7,16o,ut0,14c,87,78,3,12ge,1m3o
am,152f,102j,9r,3281,90r5,3os3,2we0,2gfj,13l1,5sl3,24e8,el,1148,1d33,3sh,1t3,16o,up2,120,8e,75,0,134a,1pc9
99,16gu,12il,a9,36bx,9dl0,3ud0,31pm,2gg0,15lz,63bn,28ro,ed,13cd,1fr0,3um,1sm,16o,uhx,141,7r,6u,2,1509,1rz7
3,13o5,z61,9c,2ylg,8rgk,3lbm,2rw3,2gfa,12pg,5ja4,21f5,dj,zl7,1aus,3ny,1r3,16o,umt,12u,84,9y,1,121u,1lx8
m,13x5,1009,9e,2z9z,8s7i,3lb6,2si4,2gff,12lf,5kqq,22f8,et,1029,1b3y,3o1,1sm,16o,usv,12p,7q,6g,4,127h,1lnn
5h,14ou,zz3,9m,31q5,900d,3p3x,2uxb,2gfd,147w,5pj6,23jl,ds,10y0,1coa,3n5,1t7,16o,ux5,156,88,6g,4,13iv,1nzy
1m,14lj,10zx,9n,3159,8y7g,3ntz,2v7i,2gfu,13bj,5pu5,2497,cx,10v6,1c60,3q6,1s2,16o,umn,12n,8h,8l,1,12yc,1n08
w,15mk,12xe,9y,33ll,963u,3qpw,2ygq,2gfp,14mo,5wio,27c8,f9,12gd,1e49,3tp,1sp,16o,uws,124,7g,78,3,13ii,1o3h
e4,141f,zu2,9g,2zjr,8tfq,3lr3,2t4o,2gfg,12p4,5lrv,22hs,ej,zyb,1b97,3m2,1rw,16o,uoo,14s,8o,5o,0,12a0,1md8
2i,14mt,11cp,9o,31mf,8yv4,3obe,2vgw,2gfq,13cu,5qfn,24pw,ec,119y,1cjx,3r1,1tn,16o,umg,10l,7s,7s,4,13bb,1mu0
d,15wm,11mn,a2,34ro,98jc,3s4x,2zm4,2gfv,14qy,5ylm,2724,ei,12ci,1efv,3vo,1u8,16o,uxr,12y,88,8m,7,14a4,1qng
6a,1591,115d,9u,334q,93ph,3qe3,2xb4,2ggm,13z0,5u8h,25tg,dz,11fv,1d39,3um,1uc,16o,ui7,12p,7h,7e,2,13u9,1pdp
3p,15p9,14c9,9y,33q5,95wa,3qm8,2yib,2gg5,14k4,5wwi,28c8,ft,12sk,1eb5,3qw,1sf,16o,us7,12t,8a,71,2,13m5,1mpr
9,15o7,131f,9z,33w8,96aw,3qp2,2ys1,2gf9,1456,5wzk,27ie,f2,12fo,1e38,3pg,1ry,16o,utj,13l,7t,88,2,13oq,1o4e
1j,13kt,zez,9a,2ybt,8plv,3kcb,2rbk,2gfl,12dc,5iea,21de,ck,zt9,1awh,3po,1rv,16o,upw,13g,8i,7r,1,11z9,1kzw
2a,14i7,10xz,9m,310a,8xxd,3nr8,2uwh,2gg2,138f,5pge,243q,cn,10pk,1c1h,3r0,1uf,16o,uw2,13d,7d,8i,1,12w2,1mta
3z,14l1,10jc,9m,30zm,8xmb,3ndp,2uwa,2gfg,13ak,5p7m,23ws,eq,10lt,1bxx,3pm,1sa,16o,usz,12q,83,a9,6,12pr,1n25
5z,15ic,11m6,9w,33c7,943z,3puw,2xvi,2gfz,148k,5vkx,269g,ee,11zg,1dx3,3ta,1u0,16o,uqr,13r,84,7w,2,13c1,1p2o
3b,14ra,11h8,9q,31mx,8z8j,3o8e,2w46,2gff,13d0,5ro7,24y6,bz,1170,1cno,3s5,1tf,16o,uq8,130,7o,7o,1,12xp,1n5t
22,16dm,133g,a7,368d,9d3t,3u10,315k,2ggg,15pj,628r,28s3,fk,13ax,1fcm,3we,1tb,16o,uq3,12i,7v,7e,4,150o,1qpm
j,14wy,12g9,9p,31ua,8zlm,3oc4,2vsk,2gfz,13g8,5rck,25pp,cy,119r,1cm8,3qw,1v1,16o,utw,119,7n,6h,1,1308,1m82
43,15eb,108n,9v,32xz,933h,3pc8,2xjo,2gfu,145b,5ul9,250l,dx,11jn,1dmh,3v9,1tb,16o,upl,13c,7p,7i,2,136m,1q77
d0,155x,12ey,9u,32io,91pr,3pch,2x8y,2gf9,13rx,5uar,26bs,e7,11tu,1ddi,3sc,1rl,16o,uqf,138,89,6y,2,139i,1ncx
4i,15ov,121c,9y,33ig,9549,3q9v,2yh9,2gg1,14cq,5wpm,26xn,e9,124f,1dqo,3rk,1vv,16o,ush,12h,7w,7k,0,13dt,1pca
5,16f8,12xx,a8,3687,9cut,3tu8,31f5,2ggd,156x,62ei,28uh,fd,131g,1f8c,3xf,1rs,16o,usz,12j,7z,74,3,14xy,1r26
11,14rq,11cf,9o,31x2,8zug,3ot8,2vgz,2gg2,13ir,5qlq,24u5,d5,117f,1cs0,3pb,1r4,16o,unx,10u,7n,6g,2,13kp,1n1w
6v,15j8,11uo,9y,33lh,955i,3qft,2yh2,2gfl,13zx,5wmb,26o5,dq,125t,1dxi,3tt,1r8,16o,uw4,130,88,8g,2,13ng,1pie
1,13fe,11of,99,2y4q,8osg,3jpj,2r1l,2gf2,127k,5hwu,22vk,du,103j,1avn,3p8,1s2,16o,uu6,10c,82,7v,0,11sf,1ihz
3k,14j5,11ev,9l,30tq,8x3e,3n6o,2ul2,2gfw,1357,5oq4,24en,e7,10za,1cf3,3su,1tl,16o,us5,13w,90,7x,3,12wm,1m74
41,14gs,10or,9l,3167,8xns,3nu7,2uld,2gg7,13br,5p34,240x,d4,10sj,1c7h,3r5,1rq,16o,uw3,125,8e,7h,1,134x,1nd2
2w,15n8,12gp,9z,342p,96jj,3rn0,2yr2,2gfx,14o2,5x22,271s,ef,1217,1dny,3oj,1u3,16o,uo4,141,85,6g,1,141d,1oz6
5g,15o6,124b,a1,33yn,97l1,3rt9,2zcl,2ggf,14ia,5ymq,27c1,d1,12ae,1e49,3vd,1sb,16o,uwf,13d,8k,4r,0,141j,1q52
6,14s8,10vb,9p,31sa,9089,3oxk,2vti,2gg9,13ur,5r3r,249a,cr,11a5,1d1k,3sw,1rj,16o,ufm,11l,88,7f,2,13ds,1nnz
18,14bp,10py,9l,30t3,8y4i,3o2z,2uk9,2gfe,13j1,5ozp,23ms,ae,10su,1c8h,3nq,1sv,16o,url,12u,84,72,0,12zt,1mmc
4,16jo,13db,ab,36a7,9dhp,3u9k,32cg,2gfi,15a9,642q,29l1,eg,13nk,1fyz,3wv,1u6,16o,ujp,12l,7v,80,2,14sc,1rks
2a,16e4,133p,a7,361i,9bqj,3t8n,3152,2gg8,159v,61p9,2917,g9,12xv,1f4g,3sn,1uq,16o,utn,12t,8o,9f,4,14pb,1qse
v,14q7,1060,9o,31ry,8zyi,3ox2,2vih,2gfh,13qt,5qqr,241f,cy,10xx,1cnk,3t5,1sl,16o,ui4,135,88,8t,3,13ib,1oha
10,15yi,138b,a2,34zb,99lf,3slr,2zn4,2gg1,158s,5z04,27vt,bx,12sq,1eli,3tx,1t5,16o,us1,12a,7y,7b,2,14fi,1oqd
26,14z3,10ie,9r,32bf,91cx,3p5a,2we0,2gfm,13wb,5sng,24r3,ek,11es,1d8g,3r2,1sl,16o,uo8,118,7p,7n,1,13i0,1oyg
9,13qn,11jm,9c,2yqf,8rf2,3l65,2rxc,2gfj,12gf,5jll,233w,ep,1080,1b2c,3oa,1rv,16o,upa,140,8m,8r,1,122z,1jby
dd,14rh,11kz,9p,31pf,8zd6,3oev,2vrx,2gfa,13fp,5rd3,251q,g2,117d,1clx,3r2,1qi,16o,usy,13f,83,6p,3,136u,1n24
8y,15vh,136r,a1,34ws,99n3,3t6w,2ze4,2gfs,1580,5ygz,27vq,du,12gv,1e70,3ug,1sk,16o,uye,13q,8s,7g,3,14ne,1ovg
f,16tw,14km,ab,37b0,9g7j,3vml,32cw,2ggw,1601,647p,2ahn,go,13it,1fp2,3xd,1rp,16o,v1o,11q,7g,77,0,15b7,1q73
j,155x,11r6,9u,32p3,92oa,3pui,2xa0,2gg2,13to,5u90,25tu,f3,11u3,1di3,3wx,1r6,16o,upq,13z,8i,7x,1,13m9,1o49
61,14zn,12l9,9r,32nh,9241,3ps0,2wdi,2gfh,148n,5sic,261x,cy,11q6,1d6s,3s9,1uf,16o,uzd,13y,7u,84,3,13xt,1mob
4a,15fz,12q4,9w,33my,95gb,3r2s,2xvf,2gfz,14u7,5v9n,271v,d8,1276,1dou,3t5,1te,16o,uq3,13d,95,8w,2,143g,1nyk
5q,14y0,11dr,9r,325b,91hm,3pe5,2we8,2gfy,13sa,5sd7,254s,by,11eg,1d23,3qn,1s1,16o,ux1,128,7r,8w,3,13l8,1ntx
3o,13nc,104p,9d,2yld,8qgi,3kt2,2s8v,2ger,125g,5jwo,22e5,dl,zyt,1b03,3ob,1tj,16o,uvs,11n,7c,7b,2,11zt,1la7
2c,14bc,11nz,9k,30py,8x48,3nwd,2uc2,2gfq,139k,5o52,246k,cd,10vs,1bw4,3u0,1qp,16o,uuw,14f,7p,7j,1,12yu,1le3
q,15k5,13ae,9x,33ls,94q0,3q9i,2y63,2ggm,143j,5vvt,277h,fh,12f5,1dw6,3zp,1td,16o,uvg,11h,7h,6v,1,13nm,1n6g
1b,15lp,12mf,a0,344g,9781,3rvp,2z0z,2gg6,14pr,5xey,2778,dm,128u,1e40,3vu,1uw,16o,um0,13l,85,7d,3,1427,1ou0
2,14zt,12rv,9s,329k,91w6,3phc,2wo2,2gfl,13v8,5sx7,26b3,c9,11o7,1d0o,3t7,1sm,16o,uta,10u,7k,8v,6,13gt,1mri
e,14b7,zmz,9j,30f2,8vy5,3n49,2txy,2gfl,137b,5npm,22ws,d6,10ff,1buy,3p9,1u3,16o,uug,12g,7m,65,2,12rv,1nnf
8s,147j,10hg,9i,3099,8vlr,3mv3,2ton,2gfj,13a7,5mt2,232j,bv,10dl,1bnt,3n8,1sp,16o,uu4,136,84,8f,2,12o3,1m26
5,1431,zab,9h,2zhy,8tug,3ly1,2tdi,2gg2,12ej,5mbj,22a8,dv,1035,1bjk,3ow,1ui,16o,uq4,11v,7u,7m,3,125i,1nab
2c,15lp,113t,9z,33vc,964q,3r1i,2ys2,2gfv,143f,5wx1,266y,cx,11uk,1dri,3pi,1te,16o,uzn,12w,8d,7s,1,13wc,1qgh
2v,13gt,10nd,9a,2yaf,8owq,3k9q,2rce,2get,11zf,5iik,228j,f1,zm7,1ad8,3mp,1uh,16o,uwp,12j,7y,6u,4,125i,1joy
3t,150b,12b0,9s,32bc,90y7,3ovj,2wpq,2gge,13kh,5ta6,260x,d2,11qz,1d87,3ss,1rs,16o,ulw,130,88,7r,1,13ct,1n6d
3m,15z8,151v,a3,34v6,99ad,3s6c,2zy5,2ggi,153e,5zms,29uw,f4,133a,1end,3v4,1t8,16o,uum,139,7u,79,1,14cz,1npj
4r,16si,15ia,aa,379b,9fe2,3v2y,3232,2gfr,169c,63yx,2b10,ep,13tn,1fmw,3u4,1s6,16o,usd,136,8o,7w,1,15d2,1p37
2g,1425,zri,9f,2zcz,8sii,3kzl,2stw,2gfo,12g1,5l2b,227l,c7,106q,1bi4,3ok,1rw,16o,uvv,12j,7i,7v,1,121m,1m1n
7,14nx,1178,9n,310b,8xv6,3nb1,2v8u,2gff,1331,5q96,24di,dw,10yw,1cb5,3q0,1sx,16o,ur0,12z,8g,7b,5,12eb,1msl
41,13ok,zb8,9d,2yly,8q3h,3k93,2s7z,2gf4,1260,5jtk,21v3,fp,zrc,1aun,3pp,1qx,16o,uq4,123,8h,8n,6,11vq,1m2t
2z,1489,z60,9k,30f7,8wmv,3n8s,2uc9,2gft,135j,5o3a,22nk,eq,108z,1bpn,3r2,1vk,16o,umo,12o,7o,6n,5,12w5,1o4t
s,17dr,1325,ah,38tk,9kht,3x6l,345f,2ggs,16qq,683c,2a9s,hd,146c,1gxf,3wy,1td,16o,usg,142,8i,6p,0,15rt,1to8
1b,165p,13v3,a3,356g,9aeu,3sji,2zyl,2gge,15i0,5zln,28rx,dz,12vz,1eto,3wh,1u0,16o,us9,133,8l,75,0,1496,1ou9
6,16bx,12ur,a7,35so,9btt,3tge,3154,2ggd,151s,61nu,28s9,eu,12sy,1esq,3v1,1tr,16o,ul5,11n,7t,79,2,14nr,1qw5
g,15ki,113t,9z,345a,96ng,3rp8,2yr5,2gg7,14lr,5xf6,26c5,dg,126j,1eal,3pq,1sj,16o,utw,13a,7r,7q,3,14if,1qph
r,13ax,yfg,96,2xhs,8mtz,3is4,2q4x,2gf6,11qu,5fvx,201f,f1,ywn,19u9,3on,1sm,16o,umq,12u,7n,8n,0,11d1,1kyq
2a,14gt,10s3,9l,311h,8y4x,3o7a,2ulq,2gfr,13tw,5p3a,241f,e5,10o4,1bzy,3pr,1s0,16o,uwl,12g,8i,9k,3,13ap,1n1e
1,14k0,12o4,9n,3158,8xul,3nt3,2v8m,2gfu,1368,5q2i,25el,ao,11g0,1cow,3ql,1re,16o,uqx,149,8v,6u,1,132k,1l4l
3d,14eh,10ro,9j,30bt,8wg4,3n3a,2u14,2gff,13jb,5nq5,23l1,cl,10tr,1c70,3pm,1tg,16o,urw,130,8c,9g,3,12ml,1m6z
7,148x,zc5,9j,30d6,8vlv,3mw3,2u04,2gfa,133s,5nwo,22p6,e9,10fm,1c1c,3pw,1s1,16o,ulc,13m,88,9s,2,12nd,1nvn
a5,13mg,z2r,9d,2yez,8q62,3kdz,2s73,2gf1,11xy,5k8s,21ke,cx,zla,1ay9,3oh,1sa,16o,umu,121,8g,7g,0,11tt,1mdb
72,14pb,11a8,9m,311c,8y82,3nhx,2ux3,2gfs,13p9,5phk,24e0,cs,115b,1ceu,3pi,1qw,16o,us7,12v,8w,5y,0,12n8,1mid
gy,15i3,14tl,9x,33sj,962e,3rdb,2y60,2gfr,14qz,5vwp,28d2,dn,12on,1dza,3to,1su,16o,uql,12w,7t,7m,4,142u,1lvz
f,158q,11jq,9t,32od,9249,3p45,2wxz,2gfl,140r,5thr,25v3,h2,11o6,1daf,3ta,1sc,16o,uos,12o,7u,7g,2,13bv,1od8
35,168x,12td,a6,35jg,9bce,3sy2,30ue,2gg8,14zr,61m6,28e8,ej,12r7,1et6,3ri,1tv,16o,uny,13o,91,7j,2,14bk,1qut
3a,152k,11c2,9t,32fk,9261,3pfh,2wyh,2gfy,13yd,5tuo,25fu,ea,11lw,1daq,3su,1rh,16o,up0,136,7n,68,4,13m2,1oji
10,165e,129j,a4,357t,99qu,3sbw,307q,2gg8,1565,5zye,27m3,et,12pu,1epa,3v4,1so,16o,uoz,12o,85,6t,0,149m,1qiu
1t,15e0,11v1,9w,33gl,94yi,3qo9,2xvc,2gg0,14mq,5v9i,265a,el,11vo,1dn5,3s9,1sn,16o,uiy,12z,7h,6y,2,13to,1oma
20,15z8,13dz,a2,34vz,98pm,3rzk,2zmy,2gg3,14yk,5yvv,281b,eu,12oz,1eje,3sx,1tj,16o,uq2,13w,8e,9d,0,1444,1ouf
41,1635,14t4,a5,35k2,9b6z,3tkk,30k0,2ggc,155k,60vz,29hk,d1,1328,1epd,3ub,1t3,16o,uo0,12z,8z,7h,1,14rm,1o26
1z,14db,10si,9j,30hy,8wp9,3nfm,2tzm,2gfi,138u,5nph,23s9,gv,10ty,1c4l,3pv,1t0,16o,us8,11v,82,7d,1,12st,1m94
1v,14fv,113s,9k,30my,8wa6,3n2w,2ubi,2gfz,13d7,5obe,240a,ed,10zk,1cb9,3po,1t8,16o,use,12v,8e,7o,1,12pv,1m1i
p,13dz,104f,99,2xyc,8oqn,3k58,2r14,2gfh,1202,5hux,21pn,c1,zke,1aek,3nh,1sf,16o,ur6,12u,7v,86,7,121g,1k6z
1b,148c,12xz,9j,302s,8us2,3md5,2tzr,2gg0,12rt,5nh5,255j,e3,10ur,1bjk,3q1,1sy,16o,usy,117,88,5p,0,12hp,1jqd
1,155q,12jp,9r,32q6,924k,3php,2wee,2gga,14eo,5s9n,267q,ga,11op,1d36,3qh,1s5,16o,uvo,120,8q,7f,2,13j5,1mnu
2v,14om,10i9,9n,31a1,8xvu,3nf5,2v7c,2gg2,134w,5pry,245m,fl,111g,1cmm,3ss,1ri,16o,unt,13k,8h,70,1,130l,1nkd
al,14cu,zqe,9j,30ga,8w18,3mvq,2u0p,2gg4,12vj,5nlo,22w3,et,10hx,1bun,3pw,1se,16o,uwb,129,81,7c,4,12jc,1ncn
2n,153v,10lb,9r,327q,919r,3oqb,2wcn,2gfu,1447,5s4c,24mg,g0,11in,1d9u,3pw,1q2,16o,uuv,12g,7z,7v,3,1318,1oit
68,13k5,z02,9a,2yn8,8qap,3l3a,2rbq,2gf8,12jw,5i89,212i,fb,zh4,1ai7,3ls,1tb,16o,urx,12y,8n,76,3,12dm,1ljd
2p,13la,10aq,9a,2y5l,8p4l,3k0t,2rb4,2gf1,123k,5i2x,21yn,ez,zmg,1aho,3le,1ss,16o,us6,13o,8j,8j,2,11kx,1k1t
5m,16ba,122q,a6,35pf,9bpm,3t8n,30ux,2ggm,15b6,61ff,2832,ei,12wc,1f47,3r6,1sb,16o,ulc,138,7x,88,2,14h4,1rfc
4g,14pa,11ws,9n,313w,8xyd,3ndd,2v8t,2gf8,1357,5q0i,24wu,dh,114b,1cdb,3rj,1tf,16o,ut6,13f,8m,7f,2,12ik,1lww
1r,14e7,11bs,9m,30yb,8xuw,3o1k,2uwl,2ger,13ek,5pmk,24l8,es,10za,1c8o,3sd,1rh,16o,ui1,123,83,7s,1,135z,1moh
y,15j9,112i,9w,33au,9482,3q0z,2xv9,2gfy,142n,5v5f,25tw,fr,1229,1e3h,3vk,1v5,16o,uwf,12i,7z,8c,1,13bj,1pnp
2i,15lh,12af,9z,33zs,963i,3r5q,2ypv,2ggd,147s,5x1a,272q,dn,124q,1dwc,3v5,1ub,16o,uug,152,9p,9g,1,140d,1p99
1m,15sr,13np,a0,34gi,987u,3s85,2z3z,2gga,14vg,5xx8,287u,gm,12mh,1e9p,3uh,1u2,16o,uk8,10x,76,74,2,14al,1nye
k,157i,1200,9u,32v7,937n,3poq,2x9q,2gfq,14b6,5twj,25z7,dq,11pm,1d9i,3u1,1ud,16o,ule,137,8f,7t,2,13kw,1nw2
88,13up,z4j,9f,2z9y,8rve,3lbb,2ssp,2geo,12cx,5lfz,21yd,ew,zsg,1b9j,3ns,1s3,16o,uf7,12v,7r,5h,0,12cz,1mvk
a,1603,12wg,a2,34xq,990b,3s2g,2zo0,2gfz,156b,5z0h,27vf,d3,12sm,1enp,3p7,1uq,16o,utb,123,7b,6e,4,148c,1pem
54,146e,zex,9i,308f,8w22,3n7f,2tq3,2gf7,137e,5mv3,22ii,es,10bu,1bxz,3pw,1s9,16o,uir,12s,7u,8v,2,12x4,1ner
n,15qk,132e,a0,34dp,97f6,3rmd,2z2b,2gfp,14ws,5xzt,27lt,co,12lw,1eia,3q8,1v1,16o,ut9,12n,8c,9f,2,145o,1oo3
5t,14uz,10b2,9p,31oz,8zvd,3o9h,2vrk,2gfl,13pw,5r7h,2437,ec,117g,1cwg,3p8,1rl,16o,uqe,11v,84,7k,2,12zc,1ocy
4,14d0,1186,9l,30ye,8x4a,3nou,2uk3,2gf1,12yr,5onp,24a9,b6,114y,1cl0,3sx,1sg,16o,uno,13w,8m,9r,1,138s,1mh3
bp,14st,102q,9q,31u8,908b,3p3t,2w2c,2gfy,13nv,5rtg,24a8,dp,116w,1d0l,3r1,1u5,16o,url,11w,83,7a,2,13e7,1p4p
p,158r,11ad,9v,32tk,92uj,3pie,2xk3,2gfw,13u0,5uqh,25v6,f7,11ti,1dng,3qi,1t6,16o,ujv,10i,7o,7e,3,13iq,1p4x
6p,14fd,10bw,9l,30ut,8wvx,3nha,2um1,2gfx,131c,5omd,23ib,e4,10sq,1c7h,3ra,1wq,16o,urz,10i,8a,8z,4,130v,1myv
b,16ci,12ba,a5,35u2,9b3y,3sxu,30jc,2ggc,15a9,60fz,281y,fl,12ri,1etv,3v3,1ur,16o,unk,12g,7o,7e,2,14g8,1qur
1d,15fj,12si,9w,33l7,95lh,3r1o,2xvz,2gg8,14ll,5vkk,26vt,ee,124a,1dri,3s4,1se,16o,um6,13g,8g,6f,1,1417,1nt9
3j,14z6,12wc,9t,329j,915s,3p8t,2wzv,2gft,13qn,5tsr,26nf,dg,11v8,1dao,3qy,1sc,16o,upb,124,8d,6b,1,13gh,1myh
a,13rs,yub,9c,2z38,8s31,3lfr,2rwy,2gey,12va,5j93,2191,dc,zje,1aon,3n9,1rw,16o,um4,12d,77,7e,1,12ho,1m7x
28,15do,12pb,9v,3311,931j,3pk6,2xm9,2gfh,13r8,5v31,26s0,e1,12bs,1dtk,3sh,1ui,16o,uwg,13d,8k,8e,1,13i4,1nql
3o,15ty,12bg,a0,34o8,98rm,3sfa,2z39,2ggd,15cj,5xyk,27bh,ed,12h6,1eck,3ru,1po,16o,umy,12o,8h,6w,1,14ag,1piq
g1,146q,zbs,9h,30aj,8v48,3mw9,2tfk,2gfk,134k,5mih,22ge,dq,1092,1bnb,3rl,1tf,16o,uob,12o,8i,7e,1,12xc,1nbh
5q,15s6,11ai,9z,34jx,96pg,3r60,2yqv,2gg3,14si,5wus,262t,gc,120f,1dyx,3um,1t6,16o,uqq,12g,7h,6x,0,141c,1prp
3c,15vg,15yq,a0,34pa,98vb,3sfq,2z30,2ggh,14zg,5y2b,29sn,fy,133m,1eg2,3rf,1rk,16o,uq1,12y,8a,5m,3,14ff,1lsb
1y,140e,z6h,9h,2znu,8srw,3liw,2tdm,2gff,12bp,5mk5,22a3,bz,108f,1bt5,3qb,1st,16o,uhu,10w,76,6g,0,12ca,1nip
20,16mp,14ct,a9,36jp,9dlv,3u1d,31qn,2ggg,15lp,638q,2a20,ep,13kg,1fi9,3v8,1ui,16o,v3f,13p,8n,8h,2,14sa,1pt9
1w,14x1,10hk,9q,320j,90du,3ooz,2w3c,2gfo,13mf,5rki,24gu,gn,119y,1d04,3ob,1so,16o,uml,121,8j,7h,3,139r,1ocr
n6,154p,116d,9r,32gb,91xq,3p1n,2wdf,2gfo,14ac,5sn1,2592,ex,11dq,1d1y,3rw,1tk,16o,v3x,13f,81,8v,4,13fa,1obs
2n,14l4,11pj,9m,30yk,8xjd,3ngb,2uvx,2gfh,135f,5po5,24vk,en,10ya,1c32,3r9,1rn,16o,uso,120,7z,88,4,12ob,1meo
j,14jn,12jx,9k,30ny,8wh2,3mxy,2ua2,2gfy,139u,5o0k,24v0,fa,1110,1c21,3mg,1r9,16o,unt,12y,80,75,1,12gp,1kbg
3q,162x,134g,a4,3580,99rj,3srg,3094,2ggp,14y2,60eu,28bu,e0,12z8,1f2r,3q0,1sr,16o,uin,13f,7o,6s,3,14gm,1pou
3f,14p0,10s8,9n,316l,8ycl,3nmw,2v80,2gft,13jv,5q5n,24b4,c7,115l,1cnc,3kw,1qe,16o,v0y,13b,8r,ac,8,12w4,1ndp
52,14cj,zco,9l,30ts,8x2g,3nu2,2ukt,2gfm,136r,5opl,2363,e5,10er,1c10,3mp,1u1,16o,up0,13j,8d,8a,1,133r,1oly
44,14lo,1119,9n,31c4,8yjk,3o4x,2v71,2gfb,13f7,5pz7,24ct,c6,114m,1cmf,3tb,1t0,16o,v0j,126,72,64,2,133d,1n2o
4o,16a5,13w0,a6,35j9,9cba,3tk7,30uy,2gge,15fs,61fb,294l,cx,13ch,1fdy,3rw,1re,16o,uvz,13s,7w,8w,1,14cw,1pai
38,15n9,127e,9z,33rw,96bw,3qzn,2yri,2gft,14p7,5xg1,26tx,c1,12eu,1eck,3v3,1uo,16o,uve,12h,8f,a6,1,13tl,1p6d
2h,13x6,zo1,9e,2z3n,8s18,3l12,2shw,2gf1,12dy,5kgw,223d,dy,105b,1bey,3o7,1tu,16o,uv0,13w,8i,7v,5,11yi,1lwu
15,13xt,zjg,9e,2zc1,8s5o,3lez,2sjk,2gg2,12i2,5kla,21vc,dt,zri,1awr,3pj,1s0,16o,umi,126,8j,6z,4,1232,1lvr
9w,15lx,11ub,9y,33t8,963w,3qyl,2yg3,2gfs,14jn,5wfd,26dw,e6,124y,1dx6,3x1,1rb,16o,us2,11g,7y,7f,1,13ti,1p5c
6i,14n7,10ih,9m,314o,8xmq,3nhu,2uxr,2gf4,13ok,5pom,23uv,ec,10rs,1cbt,3tq,1rg,16o,ulh,111,81,6y,3,12ta,1ngu
9a,155c,10vk,9t,32hr,91t3,3p6m,2wzy,2gfk,13uz,5tmy,25a3,fm,11l4,1dju,3ql,1s6,16o,uou,14o,92,ax,0,13db,1p4l
e,12wt,xif,93,2wvm,8lf0,3ilm,2p8o,2gf9,11x0,5dtt,1yub,eh,ypi,19wr,3li,1tn,16o,us0,120,7m,71,3,11lt,1l00
2j,13v9,zs5,9c,2z9v,8saj,3lav,2ryl,2gfo,12qq,5joa,21xo,f4,zy5,1b6n,3pj,1su,16o,utj,11p,7g,62,4,128b,1l7i
1n,14lq,100y,9n,3179,8yqs,3o3t,2v74,2gfp,13h0,5qao,23mk,c8,10sw,1chc,3nk,1st,16o,uyf,138,7v,7n,2,134o,1o8w
1u,14ne,11en,9n,3165,8y8i,3nv7,2v7t,2gf8,13k3,5qbo,24la,c6,1141,1cf0,3pu,1q4,16o,ugp,13u,89,76,0,130b,1mrj
3c,14vz,10qu,9p,31u2,8zpr,3ob0,2vrt,2gfz,13h5,5r7e,24k7,fe,113w,1cpf,3p9,1sl,16o,usb,12s,7z,5h,1,131b,1o3h
29,13mo,zzf,9c,2yj0,8qda,3kkn,2rxk,2ges,123u,5jle,226x,fb,101d,1b4m,3rs,1tj,16o,umm,113,75,6m,2,11zb,1laf
5m,15h3,10wn,9v,337t,949h,3q3t,2xk9,2gg9,14bj,5uqy,25kc,f4,11pg,1don,3ud,1s2,16o,uu8,14x,9h,8a,1,13fd,1pjr
39,14xr,11pa,9q,31wh,90co,3okc,2w44,2gfv,13q7,5ru5,25cl,fe,11m5,1d3h,3sz,1sa,16o,uqj,12k,7t,7z,2,12ta,1n6m
z,15s1,13oc,a0,34ds,983v,3rx6,2z3b,2gft,156f,5xjf,280j,do,12ca,1dux,3s5,1v7,16o,ujt,12b,7p,7g,4,14au,1ns8
27,14v5,11vz,9r,32ef,92di,3q7t,2wdr,2ggf,149f,5slw,25nz,c8,11om,1db5,3r6,1sm,16o,upc,129,8g,7e,1,13xa,1nh0
da,15dz,11hi,9w,32tp,934f,3pct,2xud,2gfs,13td,5v6n,260u,ey,11y4,1dpb,3rf,1td,16o,umy,12m,75,69,1,135q,1p50
v,159l,10pa,9v,3338,941j,3q66,2xkk,2gfs,14a9,5uv0,25nz,dc,11ma,1djz,3q7,1sz,16o,uxi,13c,8n,84,3,13sk,1q08
6z,14kh,10bz,9n,314z,8yc9,3nur,2v83,2gf3,138y,5q4h,23ys,ds,10lm,1c3t,3nc,1v3,16o,uyj,12v,7h,8f,3,12xq,1ns0
8,13jv,yks,9b,2yli,8qd1,3l15,2rn3,2gfk,12cn,5inj,20qx,bt,zoq,1aw9,3ny,1qf,16o,uqv,12d,8e,6n,3,123w,1m43
39,14wc,127t,9s,322d,91ml,3pkr,2wp1,2gfh,13oi,5t7h,25v5,b9,11pe,1d9g,3sa,1sg,16o,ux7,136,7x,69,1,13fb,1n8n
65,14is,10pw,9l,30y4,8x2h,3nkg,2um1,2gfk,13ce,5p4s,241o,ev,1101,1cga,3q7,1se,16o,umv,125,8g,7l,1,12s7,1n0c
1f,13sl,zj4,9e,2z6l,8sc1,3ljx,2sjk,2gee,12ah,5kx0,2222,e9,100p,1b9l,3lz,1tk,16o,uqk,120,7j,6r,7,12bc,1m5b
4,146d,10dw,9i,3083,8vn4,3n0x,2tpo,2gfu,1314,5n9p,23cf,d1,10jv,1bxn,3rm,1t5,16o,urs,137,82,7h,1,12vy,1mh8
q,15yc,12qb,a3,352s,9acz,3t93,2zyy,2ggr,154h,5zm5,281k,c0,12qv,1ep0,3ss,1uy,16o,uvm,119,7n,79,2,14oz,1px5
1g,13iu,zb7,9a,2yho,8pch,3kc0,2rdn,2gf9,11p9,5iiu,21f5,et,zfw,1ak6,3le,1ts,16o,v2w,124,76,5u,2,126z,1lb9
3y,15d8,1224,9v,33bk,94j9,3q90,2xkv,2gfr,14iv,5us0,269j,dc,11yd,1dt3,3rm,1ri,16o,un9,11y,7s,70,0,13ot,1o8o
1f,14o5,10rd,9n,31bi,8yx6,3o3j,2v69,2gfj,13sf,5qa2,24ek,en,10t2,1ccc,3q6,1ru,16o,upn,132,88,7r,3,132i,1npr
1i,145i,10or,9h,2zyx,8una,3mbm,2tfd,2gg0,12vp,5mad,235x,ey,10f3,1blg,3qn,1rf,16o,uiw,120,85,7m,0,12iy,1llp
3j,14pm,10cf,9o,31pm,8z7b,3odc,2vi8,2gfk,13nw,5qp9,2406,g3,10zb,1cne,3oj,1sw,16o,uwe,122,8b,6t,0,136m,1o17
1p,13u2,11ip,9d,2z0r,8rnz,3l5r,2s85,2gf8,12dy,5k7f,2325,f7,10hh,1bi7,3o0,1s1,16o,uuu,13g,88,77,1,121a,1jk7
1d,153v,12xt,9t,32qe,92cy,3put,2wx8,2gg5,144o,5tnx,26j2,co,11zk,1dgi,3t3,1s9,16o,uq2,12m,7p,6t,1,13m4,1mjp
27,14uh,1476,9p,326b,90sn,3p90,2vrt,2gfn,13qo,5rdv,26y2,d1,11w7,1cu4,3s3,1sa,16o,uwx,13m,7z,7j,5,13ij,1kg4
21,15d0,11vf,9v,334h,94j4,3qbz,2xlq,2gfn,145v,5ust,2694,eb,11th,1dko,3ud,1rs,16o,urq,138,88,85,4,13kj,1olb
2n,14ph,11av,9n,315h,8y1b,3nc6,2v6r,2gfm,13d8,5q6i,24or,f0,1162,1cky,3sf,1tf,16o,ujx,13p,7u,7n,0,12mj,1ms6
1s,15u2,12c2,a0,34lt,97z1,3ry1,2z22,2gg7,14z1,5xnk,274c,fn,128x,1e32,3s3,1v3,16o,uqf,131,80,91,1,14em,1p5v
1l,13xy,zh7,9f,2zqh,8uaa,3mp0,2sts,2gfv,132w,5l0c,227x,dy,102k,1bdf,3ot,1si,16o,v0p,129,8d,6d,3,12wl,1mft
1,13sl,zmv,9e,2ytx,8qz8,3ktg,2sik,2gf6,1277,5kex,21zg,dh,zpi,1axf,3my,1ug,16o,ura,13c,80,6f,1,123f,1lw6
2z,163e,12dl,a6,35fc,9aow,3t8h,30ue,2ggk,153v,61is,287s,ct,131v,1f6t,3sd,1si,16o,uw1,13w,7v,6p,1,14nl,1rc8
17,14oe,zxa,9o,31ak,8ywk,3o70,2vij,2gg0,13if,5qs7,23q8,c3,111q,1cpm,3qo,1rz,16o,ux3,153,8n,7m,3,12z8,1olj
9h,15iw,11he,9x,33yr,96ov,3ru4,2y72,2gfs,153a,5vsu,265a,dk,11zm,1dvj,3pd,1pv,16o,uzp,14r,85,6l,1,1485,1pd0
w,15q2,12o3,9z,34dg,97d9,3rwa,2yrd,2ggj,14x1,5x7y,27jc,cn,12j7,1e8m,3q7,1s4,16o,ugd,12g,71,62,1,14cq,1oys
p,15bp,11eh,9u,337a,94fp,3qo4,2x9q,2gg6,14ac,5twi,25or,dr,11oh,1df3,3ul,1rb,16o,uky,11q,7y,7j,4,13xs,1ojx
7,134m,xuw,95,2x9k,8mln,3j1w,2put,2gfn,11z2,5fei,1zpb,ep,z5z,1afq,3r8,1sh,16o,uwb,13r,7r,8r,2,11m8,1la1
q,14nr,117n,9q,31lg,8zwj,3oqe,2w34,2gfw,13gx,5rvt,24wp,bc,111c,1cj8,3q7,1rm,16o,uw3,13d,8f,8s,6,13c4,1nv9
1d,14xh,124p,9p,31zi,9081,3okm,2vst,2gfu,13gn,5qyg,25hy,f9,11bo,1cpw,3pt,1rq,16o,ut4,11w,8e,6s,1,135q,1mkt
ba,14f6,125v,9k,3114,8xok,3ns1,2ucf,2gfk,13mg,5o22,24qv,dz,110z,1c15,3qm,1sv,16o,un0,10u,84,8n,1,1345,1kz8
1,155u,11qz,9u,32nx,920m,3p9r,2xa4,2gfe,13n7,5u13,25ty,eb,11ix,1d0x,3t1,1rr,16o,uxy,14o,7v,86,0,13df,1ocm
1b,13i4,10ka,9a,2y4d,8oes,3jmu,2rc4,2gez,11z3,5i3j,223x,dt,zir,1ac7,3mg,1s4,16o,usc,11s,7t,5t,0,11tm,1jvy
z,144q,zei,9i,2zpr,8t5q,3lgb,2tpf,2geq,12cg,5my1,22dn,df,106h,1boa,3sm,1t1,16o,uzg,10x,7j,6h,2,125e,1ncx
80,14cy,11d8,9j,30td,8wzh,3not,2u19,2gfv,13fz,5nh6,23xm,ee,10qs,1bzx,3pt,1so,16o,uks,13d,7q,7h,1,1340,1lgb
i,16io,1405,a8,36ct,9d1f,3tx5,31h7,2ggk,15ol,62v4,29ni,f3,13ly,1foa,3ud,1sn,16o,unt,122,7v,7j,0,14nx,1pz7
17,163w,123x,a5,355f,9ajs,3t0a,30jw,2gge,1508,60rs,27qd,dm,12ps,1ev0,3t5,1ue,16o,uke,12e,8d,76,0,14gf,1r0b
5f,15dd,10po,9u,335i,93k0,3pxx,2xa9,2gg1,14f8,5udn,25jx,e5,11la,1ddo,3oo,1t8,16o,usl,137,8w,7p,2,13jl,1pph
6d,154e,11eg,9s,32h1,91ej,3ots,2wq3,2gg2,13nt,5t8a,25al,ee,11ov,1dfu,3nk,1sr,16o,uwh,10d,7g,7x,1,1380,1o1v
y,14el,10wa,9j,30sb,8woh,3nap,2u13,2gfq,13as,5nui,23sg,ex,10mr,1c0c,3s0,1wo,16o,urq,12f,8c,6o,0,12wn,1mci
3v,15em,10o0,9t,3356,93fk,3pqg,2x0b,2gfr,14gu,5tvf,258x,gi,11nb,1djv,3s6,1rp,16o,ur1,13a,8o,7r,1,13fb,1pb4
4f,16d2,12u5,a6,35ov,9c08,3t6y,30um,2gge,15mh,61ac,28aa,ck,12yl,1f68,3yf,1uq,16o,umh,11n,8m,8v,3,14hy,1qad
2y,134l,yif,96,2xdk,8ngm,3jlp,2q5o,2gfe,124c,5g43,207u,ek,z5i,1a4c,3n1,1rj,16o,ux7,12l,87,6z,1,11qh,1kyf
t,14aj,10tz,9i,30iz,8vqs,3n0w,2tpb,2gfv,13ca,5mwe,23jt,dl,10ep,1bl6,3mk,1sa,16o,unf,137,8c,7b,4,12tz,1lx6
f,147h,10ow,9h,2zwd,8u1q,3lsk,2tf0,2gf3,12p0,5mn3,23f9,c5,10my,1bxj,3ru,1tt,16o,uz9,12v,8d,7j,1,12ai,1lwq
s,151r,109w,9r,32mv,92f3,3puz,2wfm,2gg0,14g9,5sgv,24fk,e6,112r,1cx6,3pc,1r6,16o,ujm,13k,8k,77,1,13u9,1p6k
x,14i1,zhe,9l,30om,8wu6,3n7x,2ulh,2gft,138a,5olj,231r,dk,10la,1c8i,3oo,1t7,16o,uzj,11n,7j,7b,1,12m2,1obi
c6,14wm,10o5,9p,320m,908b,3osa,2vrd,2gfa,13l9,5rg6,24i6,fu,11dp,1d33,3uo,1q7,16o,uv3,12l,7y,8x,2,138e,1o3k
ph,14ac,zvt,9j,30aw,8w4x,3n3b,2u0u,2gfn,13d2,5nk5,22xy,cz,10hz,1bvk,3s0,1s7,16o,uqe,10o,7p,70,0,12p9,1n71
3,13uw,zwy,9f,2zlo,8tt5,3mfv,2st2,2gfo,12yj,5kyn,228s,ax,10ah,1bli,3oz,1st,16o,un2,123,85,7u,1,12tj,1lqq
6,15lp,1250,9w,33rv,95bk,3qmk,2xvm,2gfo,14es,5vkt,26ry,et,11zu,1dso,3uu,1ts,16o,utr,12s,80,75,3,13qd,1opi
4a,13wo,10zl,9d,2z7w,8san,3lcu,2s9m,2gf2,12rv,5jzp,22wu,ej,zyc,1au8,3mh,1r7,16o,uum,13g,86,8c,0,12ct,1k92
22,14nr,10ok,9m,3199,8xw4,3np9,2uw5,2gf4,13dt,5pe3,23z4,g0,10so,1cde,3pp,1vb,16o,us8,12j,7p,5r,2,12xj,1n0v
7y,15x9,12f3,a3,34v4,98sr,3saw,2zyl,2gg9,14y6,5znn,27vh,e6,12um,1eu1,3w7,1rr,16o,ukc,13v,84,8e,5,14by,1q6n
3y,12j2,xhq,8z,2vo0,8hr2,3hcf,2o29,2gf1,10xg,5bra,1yg1,cp,yb0,199a,3jd,1sa,16o,umd,120,83,6z,1,114x,1k2b
1l,14k6,10lk,9m,310s,8xz4,3nxj,2uwg,2gfo,134c,5pa9,2416,dn,10rc,1c99,3rp,1ri,16o,ur5,121,71,51,1,131q,1na3
3i,13tb,zzj,9e,2ytk,8qqv,3k8y,2sik,2gfp,125a,5kl2,229s,e9,zvj,1axz,3oc,1sz,16o,utj,11w,7o,5j,0,11zl,1ljx
2j,15kn,14gt,9z,343v,97db,3rzl,2ys3,2gga,14yo,5x0q,285g,cd,12n9,1e3l,3qk,1si,16o,un0,13z,8n,9y,1,14dp,1mlq
u,14od,1131,9n,31b5,8yzg,3o77,2v6k,2gfo,13ji,5q8c,24jq,d5,112o,1cin,3s0,1st,16o,uqi,13n,8e,6f,3,12y5,1n1p
3s,15bw,11ep,9v,336y,945e,3qhr,2xjx,2gfr,14ch,5ugv,25xv,e4,11o4,1dgd,3t0,1u6,16o,umm,11f,7v,7x,3,13qk,1oxn
3a,147e,zje,9i,302d,8uye,3mfl,2to1,2gf6,12vl,5mzf,22pe,cg,108d,1bmo,3nr,1t9,16o,uvm,12b,7x,8p,4,12gy,1n81
5s,14el,10bz,9l,30yd,8ww9,3nv7,2um8,2gfu,135s,5olp,23r5,g1,10kt,1bya,3ri,1rt,16o,up0,139,89,7s,1,136v,1nf1
6z,14h3,11yd,9l,316q,8ym6,3o70,2uml,2gft,13q8,5oqc,24ny,c9,10wg,1bxo,3pk,1ry,16o,ulp,120,86,6z,4,137t,1le4
s,14dl,10j5,9m,30w1,8x1n,3nsv,2uxm,2gfq,131l,5pl9,241f,cp,111z,1cld,3vf,1uv,16o,ur8,119,7y,7o,7,136d,1ngt
7d,1567,11rl,9s,32rb,92en,3pcw,2wow,2gg6,148r,5t6p,25l7,dy,11ub,1dk4,3tt,1s3,16o,uq3,12g,7p,5e,1,13id,1nt2
3x,16zo,14bt,ae,385d,9i89,3wkw,338p,2ggh,16fm,66c4,2anz,f3,13zf,1g8q,3vg,1t4,16o,uqr,12x,8b,95,2,15zr,1r61
7,15rj,12qn,a0,34mt,98d4,3s61,2z0j,2ggc,152z,5xlk,27dj,b3,12fl,1e63,3tt,1ql,16o,us0,10x,7h,82,4,14g3,1on2
1h,148q,11dp,9h,3068,8vb2,3msg,2tg3,2gf9,136y,5msj,23or,dl,10rl,1bzc,3nq,1so,16o,uui,12k,8n,83,4,12mj,1l4j
4t,149u,111w,9i,3031,8v70,3mfi,2tpe,2gfc,1308,5n4v,23lq,d3,10m8,1buh,3sl,1uo,16o,us0,12d,8e,9r,3,12bu,1lmq
24,1598,11o1,9v,32xo,93ui,3q4d,2xkj,2ggf,1429,5ux1,265u,ei,11rf,1dib,3tv,1vw,16o,umj,12o,8m,95,4,13jt,1or2
8t,13bl,zrq,99,2y13,8p0o,3kgb,2qzy,2gf8,120s,5hp5,21pe,ds,zny,1ao4,3mj,1rb,16o,ulk,118,7q,70,1,1230,1kqz
1w,14dv,zyt,9k,30g9,8wgn,3myu,2uau,2gfs,138n,5ob0,23a1,g8,10fx,1bxb,3o6,1qo,16o,ux3,14d,7y,66,0,12my,1nit
3g,14ti,108l,9n,31bt,8ybs,3nio,2v65,2gfi,13eb,5pro,23vw,gd,10xy,1ck2,3o3,1ut,16o,uq0,138,8j,a0,5,12n5,1nz6
2n,14g1,12v7,9l,30nv,8x42,3nfj,2ulq,2gfz,139d,5p1z,25e2,ea,113g,1bz4,3mq,1sh,16o,ula,120,8k,7e,4,12qz,1kp0
1l,14kj,107d,9k,315y,8xh8,3nh0,2u9j,2gft,13vi,5oc9,23ik,fv,10mm,1c7f,3qn,1rh,16o,unx,10r,7t,7a,2,12x0,1mzn
1d,158y,1207,9t,32vw,92qx,3pnh,2wz5,2gg2,144w,5tom,25vh,di,11zl,1drh,3wu,1tj,16o,usr,12r,83,5i,2,13r8,1nq6
46,14sd,15if,9q,31i0,90h3,3oph,2w3c,2gfy,13hk,5rtj,27wf,ct,1214,1cwi,3p9,1tg,16o,uvu,12k,7o,7p,0,132u,1jm0
5u,14yc,117j,9s,323d,90mc,3oiq,2woo,2gfm,138m,5suf,255h,d0,11f2,1d1m,3s8,1u4,16o,ums,12g,8k,8w,4,136m,1o1a
2o,16d8,12ei,a7,35lr,9bjb,3sv2,315v,2gg6,15b1,61oj,28b5,f8,132y,1fc1,3tv,1tj,16o,uqs,13e,86,73,3,14d8,1r75
2h,14la,10k9,9n,31gk,8zbh,3o74,2v79,2gg3,13v1,5pzc,23vl,dj,113l,1ctt,3v1,1t6,16o,uol,128,6w,7o,6,1378,1nfa
1z,13i8,yzc,9a,2ya7,8pvl,3kle,2rce,2gff,129d,5i54,20wz,e5,zpc,1ax3,3oe,1sc,16o,usg,12q,8u,7y,0,11we,1l5l
18,1609,14cb,a1,3553,99f4,3snw,2zd1,2gg7,1553,5yfo,28ld,e1,12tc,1eel,3sb,1t9,16o,urf,13m,87,8f,1,14i7,1nfm
5,152m,10t0,9t,32oi,93bg,3qfu,2wzw,2gg4,147r,5tvo,259d,c9,11gw,1dar,3rq,1s0,16o,uts,14d,8d,77,2,13sc,1p8t
53,149e,10jn,9h,2zyu,8uq6,3m3w,2tdb,2gfm,134t,5mb7,23a9,f9,10ik,1bof,3oe,1tz,16o,ug9,11u,83,70,1,12ad,1lw2
1o,13za,109t,9g,2zqa,8twr,3mcj,2t41,2gf6,12t8,5m3a,22qu,c7,1084,1bah,3p1,1ui,16o,upq,128,7u,8h,3,12l5,1lz5
79,15yx,12ud,a1,34we,98xf,3s7u,2ze6,2gg8,157b,5y96,27ts,ez,12nd,1egk,3ri,1sv,16o,ug2,11u,70,5z,1,147n,1p2w
25,14ez,106y,9k,30it,8wiy,3mvt,2ubd,2gfp,13bx,5nz7,239l,df,10lo,1c3n,3qv,1sn,16o,uw7,12y,83,73,3,12qd,1myq
j,14i4,106l,9m,3150,8ye5,3o9u,2uvh,2gg0,13dw,5pkv,23ox,d0,10r8,1cav,3od,1t5,16o,uq3,12h,7y,9q,1,13cu,1ntl
1c,162q,121u,a4,35fd,9at3,3taw,307i,2gg4,15jo,608m,27ry,em,12te,1f14,3vl,1qq,16o,unz,121,7v,6q,1,14m0,1qwf
54,1502,10st,9r,3273,90p6,3oz1,2wd4,2gg3,13pk,5sg5,24p5,fu,119m,1cy6,3rq,1w9,16o,ut5,11c,7k,78,1,13a5,1ocu
3p,1519,11i6,9s,32e5,92ob,3q1m,2wpd,2gga,146s,5sw1,25i0,e4,11ht,1cxz,3q5,1ts,16o,usj,13m,89,89,2,13nf,1o1p
53,176r,145a,ah,37xv,9i6g,3w31,3458,2gga,1649,67z4,2b89,dn,14a2,1gon,43t,1tq,16o,umx,12n,88,7c,3,15e1,1sgi
61,15js,11f4,9y,33kx,95ie,3r09,2ygu,2ggb,14dt,5wny,26ao,cn,1295,1e8b,3p4,1sa,16o,usf,13b,7k,6a,2,13sv,1puf
h,154z,10pk,9t,32pj,92oo,3pj5,2x06,2gg8,13u1,5twy,257l,di,11h2,1dfy,3s3,1u7,16o,ulx,12a,7w,6d,1,13gq,1pjy
21,14s6,zxd,9q,320z,90yy,3pdf,2w30,2gfk,142l,5s1x,243q,dx,112t,1cwx,3ra,1r6,16o,uru,145,92,6e,2,13iw,1p8d
10,13xu,zwk,9g,2zcb,8sh9,3lhv,2t1s,2gew,121h,5lz3,22py,fd,10ac,1bh2,3mn,1s3,16o,uyk,12e,7m,6f,1,129c,1m7k
1x,141d,z3s,9h,2zsr,8vde,3mxd,2ter,2gf5,139z,5mak,226o,em,109q,1bs9,3qd,1uo,16o,urv,12h,8k,5p,1,12n4,1ngp
2m,168d,12pn,a5,3584,9a8t,3sav,30jv,2gg7,150f,60t5,2868,da,12vr,1eyh,3vu,1ru,16o,uq8,10q,78,5u,1,1453,1q84
2e,15x1,13zu,a1,34wg,993y,3s4h,2zcv,2gg2,152x,5ykc,28is,dp,12tx,1eiq,3rd,1u2,16o,uqv,116,7k,6p,1,14em,1nwu
1l,14tk,10gb,9p,31qu,8zxt,3onr,2vtz,2gfy,13o7,5r5w,245w,db,10sm,1chf,3px,1qa,16o,uqw,13y,8a,88,1,138h,1nyh
1i,14ek,11nj,9k,30sk,8wt1,3nil,2uat,2gg5,137c,5odn,24jm,ex,11cb,1cox,3qr,1tg,16o,uqz,14a,82,7t,3,131i,1lo8
c4,15ac,12z9,9u,32uo,93ku,3q56,2xa6,2gg4,1469,5u9i,26u6,fw,122r,1djc,3s1,1s2,16o,uss,12w,7c,7b,0,13q1,1n58
3y,1497,1082,9j,30c1,8vto,3n4n,2tzx,2gfh,136a,5nqv,23gm,f5,10he,1bv6,3om,1v5,16o,uqf,134,7g,7l,5,12r3,1n3z
25,13ek,zz7,99,2y7q,8pj5,3kdp,2r0f,2gfk,1293,5hyh,21mi,d7,zn3,1aji,3o8,1rr,16o,unx,13q,7x,5v,0,127e,1kbc
4t,155y,12nl,9s,32dj,91r9,3ou6,2wn9,2gg0,13z3,5sra,2685,ej,121l,1dp9,3sr,1vm,16o,uwg,14d,8i,7r,6,130l,1mld
8l,14of,14pw,9p,31em,8yyc,3o7c,2vs3,2gfs,13bk,5qx3,2708,et,11qm,1cnu,3pk,1w3,16o,uq2,13w,7z,88,2,1325,1jo5
1g,15oz,1107,9z,33zn,969p,3qzc,2yrm,2gfp,14jh,5x6i,26bf,fc,129a,1eft,3uw,1vv,16o,ut5,13g,8k,78,1,13w2,1qkp
5h,16d3,16ka,a6,35te,9c63,3tgw,30uy,2gg9,15rd,61fe,2auz,fb,13fu,1erl,3q7,1s6,16o,up0,13n,8z,8g,3,14l4,1mw9
4y,14xk,10zo,9q,32e1,91gm,3pgm,2w3z,2gg5,13qq,5s24,24jl,ct,11cs,1d4b,3u6,1u8,16o,utt,12k,85,6o,1,13qj,1nvf
8,14qj,107h,9p,319v,8yc4,3nrv,2vsb,2gfw,131m,5r5z,242j,em,10z6,1cki,3pc,1sa,16o,uyj,137,8y,a0,4,12ts,1okf
3w,13wd,10km,9f,2z9m,8st8,3lqh,2ssb,2gfs,12my,5l1k,22qo,bj,10d5,1bjj,3o8,1rh,16o,usb,128,7l,6z,4,12ed,1l04
2s,15g8,10nb,9w,33kh,94sz,3qq7,2xvd,2gfg,14bu,5v90,25h4,c6,11xd,1dwu,3up,1tu,16o,urg,12l,87,ad,3,142m,1q3o
17,146s,10mu,9j,304j,8vcq,3mth,2u03,2gfg,136d,5nly,23fg,bl,10it,1brr,3lo,1se,16o,uhe,11p,82,7k,0,12py,1m8c
2q,16ag,12x0,a5,35p5,9bdv,3tcd,30jo,2gg9,158p,60op,2881,eg,12tg,1esr,3x3,1tf,16o,uqy,111,7z,6i,1,14md,1q16
1h,14tn,12oi,9p,31mt,8ziz,3o9w,2vsv,2gg0,13fj,5r58,25nx,ei,11ir,1cr6,3td,1tv,16o,upb,11e,7r,7y,3,130e,1lg4
1e,15hx,13kb,9w,33id,94yr,3qm6,2xvg,2gg6,14lw,5vk3,27h5,f1,12cd,1dvn,3q9,1tl,16o,uon,121,89,8a,3,13rm,1mz9
4a,170x,13xu,af,37vg,9hns,3vzi,33k8,2ggj,16bd,66ii,2akm,f8,1449,1gh8,42a,1s5,16o,uw4,12e,8p,7y,3,15jr,1s1o
1w,14gr,zyu,9k,30v2,8yc6,3o91,2ub6,2gfz,13tu,5oe9,23d8,cc,10qz,1cdk,3op,1r2,16o,uu1,12o,7w,5y,4,135s,1nhb
e,12wo,yze,94,2wbr,8kqt,3i8e,2pk1,2ge3,11hu,5en2,209k,dj,z4d,19xu,3nm,1rn,16o,upd,127,7z,8m,4,111q,1k42
79,15em,12jh,9w,33oe,95g5,3r63,2xvh,2gfq,14hn,5v8q,26jy,c8,122u,1dr2,3s6,1r1,16o,ufy,12q,8k,7e,4,1471,1ntf
1m,13zh,10ca,9h,2zl0,8tp8,3lz1,2tfe,2gfh,12hd,5mgk,22r7,a7,10c9,1bk7,3oc,1rd,16o,utr,12a,7v,7r,2,12dj,1lvt
1d,15eb,125b,9v,33dn,948d,3q5p,2xjt,2gg5,14ap,5uw0,26iw,i3,11xp,1dlb,3ph,1tl,16o,ux3,139,8w,8p,4,13o2,1o8z
2y,15v5,11j0,a0,34bd,97ly,3rof,2z29,2gg4,14r9,5xzt,26s7,ej,129j,1ecx,3ws,1u1,16o,uop,13b,7n,66,0,13y9,1qh3
4c,15ae,108o,9v,3381,953v,3quo,2xl4,2gfr,14cm,5uli,24pp,e3,11h9,1dkp,3so,1re,16o,ukv,11c,8a,6g,2,13un,1py1
3l,15fz,12rj,9w,33n9,952h,3qv6,2xw0,2gfv,14ko,5v9v,26qw,cs,125i,1dnv,3su,1st,16o,uvy,12f,7h,63,1,13wk,1nrx
4p,16av,13ka,a5,35i1,9akh,3sln,30jx,2ggk,15df,60pv,28sc,gu,1319,1evz,3v5,1rt,16o,uvd,12t,7v,8d,8,14b9,1pbf
4e,16b8,13rb,a6,3619,9c9k,3txd,30tw,2gg8,15kh,61di,292z,fl,13gp,1fqe,3vz,1ol,16o,ug6,121,87,87,2,14up,1pid
84,15ex,10so,9x,33ht,95l5,3qyh,2y5j,2ggb,14lc,5vo9,25n6,fe,11oh,1dot,3st,1tl,16o,uj5,15d,8m,72,1,13v7,1q2p
1z,15md,11bz,9y,3427,96wz,3rkk,2ygq,2gg3,14l2,5wc1,265b,d3,11tp,1dop,3sn,1s8,16o,urh,14c,8a,6v,4,1404,1prm
22,145y,zp2,9g,2zoj,8tb2,3lgr,2t4v,2gfg,12su,5lp1,22mt,gp,10cg,1bqa,3ox,1t8,16o,uxh,131,7p,85,2,123q,1mhh
8t,12vt,yva,94,2ww3,8lc4,3j09,2pko,2geq,11j9,5eoi,2024,b9,yzo,19ue,3le,1vf,16o,uin,12r,7y,87,2,11pk,1k3t
4,13s7,z0r,9d,2z0d,8rpe,3l04,2s7l,2gfh,12bx,5kc2,21ut,d5,zww,1b7v,3k8,1ro,16o,uva,13a,8n,8c,2,1251,1mpp
6o,157i,1085,9u,32ym,93r1,3q7o,2x9w,2gfp,14e3,5u67,24ya,di,118n,1d17,3qd,1r4,16o,ukj,12e,7y,6j,3,13n1,1qa5
87,16e5,11rw,a8,369r,9dp7,3ufa,31hb,2ggb,15kj,62g6,27ux,dr,1315,1fdd,3y8,1vz,16o,ust,12p,7p,6e,1,14wx,1s70
4d,13b6,z2h,97,2xt4,8nu8,3jto,2qfq,2gfl,11uf,5ghz,20sv,d1,zaz,1aat,3nh,1qq,16o,uln,12t,8h,82,2,11wh,1kma
3n,158u,12ud,9u,3331,949k,3qij,2xbe,2gfk,14di,5uhx,26rx,b4,126g,1dos,3r7,1ts,16o,uwk,12a,88,8j,2,13xm,1nb6
6y,14qi,101g,9p,31mz,903m,3orp,2vtn,2gga,13km,5rb2,24cv,cj,115p,1cwz,3qx,1un,16o,uef,12y,7y,7j,3,139w,1p2y
14,14cj,zw5,9l,30qh,8wd5,3n6n,2ulh,2gf0,12x5,5p17,23fa,dm,10ki,1c3l,3pu,1rh,16o,uus,12z,7u,76,2,12ux,1nxt
88,14lh,10k6,9o,31ac,8yms,3o4b,2vh7,2gfs,13ej,5qho,245h,cp,10ws,1cc1,3p3,1uj,16o,uq7,12a,87,86,2,131u,1no2
4q,14vy,12he,9p,31su,8zu7,3ofc,2vtf,2gg4,13no,5rf0,25nf,fw,11l2,1cy6,3sb,1se,16o,uqt,132,7x,64,3,132x,1m04
5,15g2,12d9,9v,33f2,94cr,3qe2,2xl1,2gga,14dq,5ush,26f6,g4,11w8,1dkh,3sb,1tr,16o,uol,102,7q,6n,0,13p2,1nhn
1h,15x4,122w,a3,353k,99lp,3t0r,2zxh,2gfu,14wx,5zh3,27os,fb,12jl,1ed7,3qu,1rr,16o,v2e,12a,8t,7e,1,14r6,1qlh
2a,15ti,12dp,a1,34p0,97ss,3ru9,2zdd,2gfy,14uy,5yb3,27fi,ev,12da,1e81,3ws,1t1,16o,ukd,11y,7z,9a,2,14b8,1pqq
3f,169o,13gl,a6,35vs,9c0k,3tug,30ud,2gfy,15ek,61lt,28mi,dh,131d,1f5v,3u0,1rh,16o,uyc,12l,86,6z,5,14qb,1pqz
2f,13ze,10je,9h,2zkw,8tj4,3m03,2tf0,2gfo,12n4,5mh0,23d5,bv,107p,1bct,3oc,1u3,16o,uu0,12j,7u,7s,0,12fu,1lz7
c2,14r0,10p6,9o,31jh,8zar,3obt,2vhq,2gfn,13lf,5qql,24bg,fm,1160,1cuv,3tk,1ry,16o,us7,12t,7t,7m,1,132u,1nqi
h,134d,yaf,95,2x9q,8nbg,3jrn,2pua,2gf6,11yc,5feb,1zwa,f4,z1i,1a3i,3nu,1sm,16o,uy0,132,8m,a7,5,11mn,1l0c
87,137f,y4c,95,2x4e,8lx5,3ih2,2puk,2gf8,11bd,5fdd,1zob,c3,yyg,19xd,3n6,1sr,16o,uby,118,7i,65,0,119t,1l3u
8r,124m,x3f,8v,2uvs,8fko,3gnp,2mvl,2gej,10jp,59na,1xov,bp,y7r,18w8,3km,1sk,16o,uol,11t,83,8m,6,10z6,1jkf
1b,14kd,10tc,9o,31ak,8yro,3ocm,2vib,2gg7,13km,5qis,24gs,cg,112h,1cne,3sn,1tr,16o,unn,123,7g,8e,3,13aj,1not
9,14i2,10pl,9n,316c,8xzb,3nyu,2v7h,2gfo,139e,5pty,23us,b1,110p,1cn4,3pe,1uz,16o,usj,120,7y,7y,3,135w,1n39
1k,14uz,11q0,9p,31u3,903k,3onl,2vte,2gfi,13o8,5r86,258i,ev,11iv,1cyi,3qa,1sh,16o,uus,13y,85,6w,5,134x,1muu
n,14sh,114y,9n,31ia,8z8u,3o5r,2v53,2gfw,13ow,5q5o,24nh,fp,111d,1cgt,3q2,1t6,16o,uto,11i,7o,7m,2,12xg,1n35
1f,14e2,zmv,9k,30ls,8wc0,3mxb,2uaz,2gfa,13b1,5o66,230x,g2,10ad,1bw6,3ob,1sk,16o,ump,12u,7u,7e,2,12q1,1nuk
5j,14ph,zu0,9o,31db,8yiy,3ns2,2vig,2gf8,139d,5qxg,23v2,f3,10u8,1cm7,3q7,1tp,16o,ufn,13j,7z,78,2,12vp,1os8
7,15re,11uo,9z,34eh,9855,3rx2,2yqk,2ggi,14wy,5x2h,26q4,dp,129b,1e3y,3tl,1t7,16o,ux7,148,7q,7d,2,14at,1po0
67,1470,10hj,9i,3074,8vu8,3n8b,2tpl,2gf9,1386,5nb3,23aj,g5,10i6,1bpv,3ny,1qy,16o,uo1,11p,7k,6v,0,12v0,1m7j
1d,13ti,z4f,9c,2z1d,8r5r,3kqy,2rw2,2gfv,1235,5jc8,21k2,eh,zrh,1b2s,3qg,1so,16o,up2,133,7o,6m,0,11xx,1m2k
2x,1463,10ps,9h,3065,8vfu,3mwr,2tdi,2gfe,136j,5m50,23bp,d2,10ge,1bi8,3m1,1sk,16o,uod,140,8e,78,3,12r1,1ljq
30,12ew,xqf,8y,2va4,8gtb,3gv2,2nrw,2ger,10rs,5b1o,1yby,e4,yg7,191o,3lk,1s3,16o,uu7,127,8e,69,1,10yq,1jdx
3a,14u2,10pz,9q,326i,90zm,3pdt,2w4j,2gf7,13mc,5s4h,24ux,fi,10zp,1co9,3ra,1un,16o,un3,13i,8e,8o,4,13kf,1ojy
e,14rx,10zv,9o,31nf,8ybi,3nvw,2vgl,2gfv,13et,5qfp,24gv,f6,111d,1cmc,3qx,1tr,16o,uj2,12n,7o,7b,1,1347,1ncs
6x,1523,zt3,9s,32qo,93je,3qh0,2wod,2gg8,14ho,5srs,24d5,ee,118f,1dao,3si,1rj,16o,uu1,11z,89,73,0,13tb,1pwv
1j,154f,11i8,9s,32jh,90vu,3ow8,2wor,2gfe,13lu,5t2h,25k9,eb,11cs,1d0y,3u4,1ue,16o,ush,15r,8p,6s,0,13ar,1o13
7n,14jp,129i,9m,30y6,8xd2,3nk1,2uvv,2gfo,136w,5p7x,254p,fu,116z,1ceb,3qd,1ti,16o,up8,12s,7w,72,1,12v7,1lc9
u,156j,11dd,9u,32y5,938b,3q4n,2x9l,2gg6,14c7,5u8f,25p4,du,11ry,1dl2,3sh,1qw,16o,us4,132,8t,8l,1,13re,1ou2
c,1570,111v,9t,331f,943h,3qn9,2x09,2gg3,148u,5tfj,25f0,co,11py,1dmc,3vt,1s8,16o,uik,13p,83,70,1,140a,1otq
6b,12s0,xvb,93,2ws2,8ln9,3jcn,2pa7,2gf1,11vn,5e1m,1z6w,bh,ykq,19hu,3mb,1ro,16o,uvq,156,8j,7p,2,11um,1kob
2g,15r9,137u,9z,347c,973f,3re9,2yr5,2gfp,14pg,5xdt,27jn,cu,12c1,1dzj,3vk,1ri,16o,uhx,12f,84,86,2,142y,1o8q
y,14id,107j,9l,30wu,8wia,3n5j,2uld,2gfg,131q,5oxj,23o8,dp,10ra,1caz,3th,1qs,16o,udu,11x,7z,7j,3,12xs,1nic
53,1288,xmb,8u,2uoi,8exq,3g1k,2mla,2ge6,10ru,58us,1xwv,en,xp1,187u,3io,1s7,16o,uuz,11r,8i,7z,2,10n9,1ija
2s,13vu,zhj,9d,2z4u,8s8w,3lci,2s8w,2gey,12p3,5k90,220y,cn,zzb,1b5e,3m6,1sl,16o,uwe,12r,7y,7o,3,1225,1m2v
83,169j,125h,a5,35ht,9b11,3t4a,30l7,2ggd,15d5,60jq,27rh,ek,12kj,1esw,3u8,1sd,16o,uvh,13y,8e,8r,3,14hp,1qxr
3i,14y3,zws,9q,325l,91hm,3p7z,2w24,2gf4,147d,5ryh,242v,ef,10yw,1cro,3ox,1ua,16o,utz,11n,87,7s,4,13bz,1p9q
7w,1565,11d1,9t,32vh,930v,3q3z,2wxs,2gfe,146z,5tic,25hy,df,11nc,1deb,3py,1sc,16o,umw,zt,7y,87,1,13s8,1oir
5c,14yd,127f,9p,324b,8zl0,3od2,2vs9,2gfa,13qd,5qzj,25ie,d7,11lf,1cr6,3oe,1ue,16o,ump,100,7r,5f,0,13b1,1m80
15,158i,11rv,9v,32t1,93of,3qc7,2xka,2gfx,146k,5urk,266f,ba,11zd,1dmi,3uy,1r5,16o,uoy,127,7t,8n,2,13iz,1ol9
14,14u3,10ii,9q,32k2,925a,3q8f,2w36,2gfm,1497,5s2q,24js,ef,119k,1d4w,3ts,1tz,16o,um4,113,7m,61,1,1410,1oiz
2y,155r,110z,9t,32zv,93kd,3q0j,2x00,2gfh,14br,5tny,25db,cr,11jc,1db5,3p8,1t7,16o,uyu,12v,83,77,3,13ni,1oze
60,1585,11rr,9t,32uo,92ic,3pdy,2wzn,2gg4,140u,5twh,25wj,em,11wo,1djb,3r6,1qt,16o,upa,12y,81,84,5,13hj,1o8m
4u,14f7,1048,9k,30t9,8wta,3ndn,2uag,2gfk,138u,5oca,23io,fh,10ok,1c59,3rh,1tb,16o,upl,11w,78,72,2,12sb,1ncm
56,136q,zhn,97,2xbh,8mw6,3j6r,2qf8,2gfa,11t9,5gq8,20xq,d0,zar,1a96,3ns,1u0,16o,ur9,12p,8q,86,2,11k6,1k2p
26,15un,116e,a1,34hn,98q3,3scl,2zde,2ggm,1585,5yo2,26q3,db,12in,1est,3qt,1sg,16o,uys,12g,8i,72,0,147i,1rcf
3g,16in,13ed,aa,36qk,9dww,3un0,3210,2ggd,15qh,63se,29dv,dr,138k,1fcw,3z1,1ug,16o,uvy,13c,8f,7t,0,15ac,1r0r
2d,163f,1414,a6,35h8,9bo0,3to0,30v9,2gfz,15ik,61bz,298d,dd,1305,1ery,3uf,1u0,16o,uhs,11s,7d,6a,2,14x1,1p8g
1d,13u4,yog,9c,2yyf,8r0i,3krq,2rvx,2gfn,12m2,5j8g,2187,dh,zmm,1axm,3m9,1sa,16o,uke,14s,8d,8u,1,121e,1mjt
e,14cz,1069,9m,30p3,8x97,3nmv,2uw5,2gfr,13cp,5pj3,23ls,ch,10sv,1cet,3q2,1t6,16o,upy,13a,8e,7t,2,12sk,1nke
23,13yy,yos,9e,2z9o,8s4d,3l2q,2sir,2gff,12c9,5kmi,21ls,fn,zul,1b9l,3qv,1s2,16o,unt,11v,7w,88,1,122j,1nb6
61,1413,10lw,9f,2zsf,8tp9,3lz6,2ssq,2gfw,12yh,5kyl,22uf,ee,108j,1bcg,3oj,1ur,16o,uvi,13g,7y,6d,1,12da,1l30
1j,13vd,zpa,9d,2za4,8s56,3lit,2s8s,2gf4,12nf,5jvw,21x3,e9,zrp,1awu,3p7,1tz,16o,utv,12e,7u,59,1,12dx,1lj0
22,15lw,11fn,9x,33tk,95xx,3r1i,2y75,2gft,14cz,5w1y,265m,bx,1257,1e03,3tf,1w0,16o,unf,11h,7b,72,0,13tp,1pkb
2z,146p,112c,9h,308z,8v3i,3mqe,2teh,2gfy,135l,5mia,23cl,fb,10as,1bhg,3ne,1rf,16o,uu6,12z,7k,77,1,12xo,1l4b
1v,1592,12w1,9u,335q,935t,3q2x,2x9h,2gg1,13wh,5tze,26q6,g3,11vn,1dbn,3r7,1sq,16o,uu3,133,8v,79,1,13pq,1n0n
w,155v,12zw,9s,32jb,91tk,3p89,2wom,2gfr,1400,5t2v,26cl,fj,11pf,1czx,3ra,1su,16o,uwl,13e,84,7o,3,138t,1mg7
3g,14r1,10j9,9o,31ew,8ync,3nx9,2vha,2gf9,13l4,5qev,246j,d1,110d,1civ,3qc,1v0,16o,usc,130,84,7k,4,12yp,1o20
v,12q3,xz3,92,2w7w,8jr9,3hys,2oxt,2ge0,11cz,5d8e,1z99,cr,yl8,19kc,3iu,1rj,16o,uua,12a,85,6u,0,11ai,1kf0
1i,14lb,10xx,9m,3176,8y13,3nse,2uyr,2gfu,13nu,5pel,24bq,ed,117c,1cnh,3pn,1ud,16o,uw8,12s,8k,6k,2,12x5,1mzk
au,13uf,z8p,9f,2zkh,8ttk,3m7h,2stq,2gfa,12u6,5l7c,21zt,d8,zxf,1ban,3lg,1sz,16o,urj,12v,7m,85,3,12la,1mv0
3t,13ol,zc8,9e,2yxb,8rca,3l87,2sk1,2gfd,128e,5kpc,223i,df,zrn,1b1o,3lt,1sk,16o,uqf,11q,7z,7u,3,12d9,1mli
l,15ql,12kl,a1,34gr,98dk,3sj1,2zcm,2gg6,14n7,5yda,27gs,dy,12ky,1eqv,3sp,1rm,16o,uv0,12g,8d,75,2,14de,1p9r
16,142e,zgu,9i,2zl1,8t51,3ljw,2to7,2gey,1278,5ms2,22kz,eb,1016,1bbd,3on,1sv,16o,uth,12l,80,5x,2,129j,1n9x
2n,14b8,zi8,9j,30dc,8vgo,3mve,2u08,2gfj,12sc,5nnn,22ue,cb,10cg,1bsq,3r2,1st,16o,ur0,11e,85,7j,1,12r9,1nky
6y,14r2,10fj,9o,31n8,8z5v,3ofg,2vhh,2gfs,13ji,5qfc,240b,f7,10ue,1cil,3rl,1r7,16o,uow,135,86,7g,4,136k,1nnu
5w,14rm,12em,9o,31l5,901v,3ojd,2vhs,2gg5,13r1,5qgz,25ao,ef,11aa,1cj5,3tc,1r0,16o,uz3,137,8t,8d,2,1373,1lnf
30,15f9,13jz,9x,338z,93jc,3ptm,2y5x,2gfl,13nu,5w4u,27h9,fg,1263,1dm3,3sw,1s6,16o,uvy,12m,8f,78,1,13ll,1n5w
2t,13t0,z8c,9d,2yy6,8rhp,3kzl,2s7t,2gfh,12on,5k41,21ls,bv,zvb,1b6a,3p2,1sm,16o,uuj,13t,7c,6p,2,124a,1m61
2b,14z2,119t,9r,329n,90os,3owl,2wcy,2gg1,13q5,5shv,251k,dy,11n0,1db1,3pv,1rw,16o,unm,11a,7t,6y,4,13g1,1nyx
p,14v8,10jx,9r,322f,916s,3p7x,2we7,2gg5,13rv,5sa5,24k2,by,11bh,1d4y,3pl,1rc,16o,uom,132,81,6y,1,13ay,1orc
7y,13kn,z8r,9b,2yfg,8pfx,3k9w,2rm7,2gev,123e,5j2y,21fb,dc,zr6,1axk,3mu,1tc,16o,uka,131,7m,7u,2,1203,1lix
u,15rc,11aj,a0,34dd,96tn,3r9h,2z2q,2gfy,14hw,5xzl,26jw,cx,12bl,1edt,3s4,1r2,16o,uuk,12w,87,6b,1,13x7,1qki
1i,16i2,13zx,a7,35yn,9ck4,3tdq,3168,2gga,15j5,629u,29hl,ey,13g5,1fgg,3rf,1vk,16o,uus,132,7z,66,1,14j6,1ptw
4r,150l,11mq,9r,32br,9249,3pni,2wc7,2gfx,146f,5s7o,25ll,gt,11ld,1d6e,3py,1t3,16o,uom,11e,83,84,1,13l0,1nq3
2u,167q,126f,a5,35u8,9bbg,3tcm,30ke,2gg7,15hn,611v,2814,ez,12vu,1f1x,3rc,1si,16o,utl,12y,8i,64,0,14ul,1rak
6w,14v6,10jt,9q,325t,90yu,3pcm,2w2c,2gfg,13r3,5rpv,24b0,d3,113u,1cw8,3mk,1so,16o,v0j,12m,8c,7v,3,13g8,1o9n
2z,14g8,11fa,9l,30gr,8w8d,3mpv,2uky,2gf9,12wk,5otg,24kr,dw,10qu,1bud,3pr,1sw,16o,upq,122,7w,6c,0,12hd,1m8u
46,15fv,11ku,9x,33hc,95jg,3r1o,2y61,2gge,14mc,5vsw,2628,bx,11wo,1dmk,3t5,1qp,16o,uie,11d,7e,5t,1,143e,1p5n
4b,1586,106e,9s,330p,93eo,3pzd,2wov,2gft,14bp,5syk,24ld,el,119u,1d6k,3r9,1st,16o,utt,12s,84,7x,4,13on,1pbv
da,14i9,10dj,9m,30s5,8x45,3nan,2uwd,2ggg,135j,5p75,23rs,au,10z1,1cgw,3o5,1t0,16o,uk9,123,7t,70,4,12qs,1ng0
8e,16oi,12k6,a8,36k4,9cwy,3thl,31fj,2gga,15jx,62jv,28is,h4,131z,1f99,3z1,1ug,16o,usm,13q,98,8c,0,14n5,1rge
eo,15t0,13dt,a1,34aa,9745,3rhv,2zc9,2gg7,14c8,5ye0,27y6,dv,12m9,1ehr,3uh,1ru,16o,ukq,11t,8a,7j,1,13xn,1ohg
29,150k,11rl,9s,32kr,92ii,3pxh,2wp2,2gfj,141a,5t7x,2615,fm,11ya,1djs,3qt,1rm,16o,uui,11i,7n,8q,2,13uk,1o2r
11,1472,zd2,9j,30dk,8wi9,3ng3,2tzz,2gfs,134y,5ndi,22kh,c1,10ef,1bxt,3ph,1rf,16o,uqd,154,92,7o,3,131i,1nn3
1h,13t0,10tq,9d,2yz5,8rfr,3l00,2s7n,2gf3,12ac,5jz3,22pr,f1,102w,1b10,3ll,1su,16o,v9g,10x,7w,7o,0,124i,1kdi
3z,15mm,11we,9y,3444,9698,3r5y,2yg5,2gfw,14jg,5wi8,26lz,ep,12dm,1e9p,3sw,1qo,16o,v09,11e,7h,50,1,1487,1p8h
7n,13i4,z49,99,2y9a,8pde,3kar,2r08,2gf2,126g,5hov,20xo,df,zcb,1adl,3of,1st,16o,uxf,12x,7h,8l,3,125c,1l2r
2h,14vk,11mq,9q,324o,90mb,3ox1,2w3i,2gft,13u5,5rzo,255b,bx,11f6,1cyh,3lb,1ro,16o,uu5,11g,83,85,5,13g9,1neb
3y,14et,zfs,9k,30ml,8w1m,3mre,2ub7,2gfi,1394,5ofr,22zc,ec,10g4,1c5c,3qo,1sd,16o,ums,11s,8e,7a,2,12qr,1o49
3o,14gg,10l7,9m,30q7,8y10,3nt6,2uw4,2gfy,1344,5pmi,241g,ey,10jw,1bwe,3u2,1u9,16o,us8,12l,7x,7x,0,12uc,1nhm
20,140m,z1n,9f,2ztb,8ua1,3m9r,2stn,2gf5,12zv,5l0r,21xp,du,104o,1bit,3or,1qr,16o,upb,13g,7q,6i,2,12lw,1mrm
5,136v,zok,96,2x8d,8lwa,3ipz,2q4e,2gfq,11f0,5fpb,20rp,d2,ze1,1a1g,3ol,1t1,16o,uvu,11w,7o,83,2,11i7,1jg3
c3,1482,10am,9i,2zt8,8u23,3liz,2tpu,2gfn,12pf,5mvd,238z,en,1055,1b8i,3mp,1uu,16o,uqh,13l,87,7p,0,1203,1mcq
8l,12ky,x4e,8z,2vr7,8iid,3hkn,2o23,2ge5,10xd,5bmo,1yeg,fo,yfq,19db,3ly,1qt,16o,umx,12z,8c,6r,0,1174,1kow
6a,159f,12bf,9v,32y2,93k8,3q3b,2xjv,2gg6,1419,5umq,26hg,gz,11tr,1dcb,3rr,1s1,16o,uma,12l,8b,7a,0,13n3,1nx4
8w,14yr,114l,9q,324w,913l,3ovl,2w3i,2gg8,142v,5ryr,24zo,dx,11ly,1d67,3oi,1uz,16o,ur2,11z,7r,75,1,1389,1nvd
1p,15eo,128a,9v,335y,94yv,3qo5,2xjz,2ggb,14du,5uzv,26k6,fu,120s,1dpt,3tr,1tr,16o,ur2,12b,8l,6q,0,13o9,1o3q
6,15dq,119a,9u,33ay,94ub,3qk7,2x9k,2gfy,14od,5tx9,259m,e4,11q9,1dj5,3pq,1rx,16o,uv2,12u,82,6w,0,13rz,1ojw
3t,13zq,yxn,9f,2zi0,8s9o,3lbt,2stg,2gfm,12bx,5lkc,21x0,fj,zxr,1bdi,3m6,1uu,16o,us3,12n,8e,7b,2,12cb,1nca
1x,14r2,12cd,9p,31nc,8zwt,3osg,2vsb,2gg0,13jx,5r06,25qt,fr,11ax,1clt,3ra,1sj,16o,urw,12o,8c,8q,2,13db,1m6w
1x,158l,12pz,9t,32r7,93pt,3q2l,2wyv,2gf8,14hh,5tkg,26aa,fh,11xo,1de8,3sf,1ra,16o,uli,12m,84,85,3,13i6,1moi
w,15a6,10zm,9v,330o,93o3,3q4c,2xl8,2gg0,143u,5uob,25n4,dw,11ni,1dmk,3tb,1sd,16o,upq,13t,85,87,4,13px,1pit
m,131a,yb6,96,2wzf,8lv2,3iv0,2q50,2geg,11k1,5fxw,2049,cg,z6f,1a6m,3ly,1tm,16o,url,113,85,6y,3,11l4,1l4v
5o,149y,10zy,9j,3044,8ue9,3m0g,2tyf,2gf5,12lk,5nrg,240k,g4,10lm,1bsu,3s7,1st,16o,upn,12u,8l,8g,3,12dy,1mas
18,14rv,1106,9o,31qv,8zpw,3orb,2vi5,2ggd,13sm,5qed,24jh,f6,11a5,1ctk,3sm,1tn,16o,uss,13k,87,a6,4,13c2,1n64
7u,14mj,10p8,9m,314u,8xtb,3nh9,2uvz,2gfs,1394,5phi,242b,e5,10us,1ce0,3mv,1sg,16o,uyb,13t,8b,6z,1,12sw,1nai
5b,16f0,1287,a7,366i,9d1y,3u2y,315l,2ggl,15lg,61u5,284g,fi,131r,1f99,3ug,1rh,16o,uqw,12a,8i,6t,0,14vt,1rc2
l,151z,1197,9s,32lt,92rg,3pvy,2wpw,2gfz,1499,5taa,25bz,bh,11md,1dbi,3op,1sj,16o,unr,15d,7y,6k,1,13qr,1oe5
1v,14ne,10bw,9o,31j0,8zb0,3ojg,2vhw,2gfp,13ma,5qcy,23rw,da,110o,1clo,3p5,1t1,16o,uwy,12r,7x,82,5,13gl,1nr2
fj,150e,10ae,9s,32mb,929x,3q0q,2wns,2gfy,13w1,5sq9,24o0,dt,110n,1cs6,3sg,1ty,16o,uug,11v,8a,7z,4,13rw,1pgt
```

---

## Appendix E.2: Independent 8,192-Window x 16-Claw `F8` Entry Sums (`8,300,001..8,308,192`)

Exact generator specification (`16` evenly spaced claw indices `[96 * j for j in range(16)]` per window under frozen `EV_MAX`):
```python
CLAW_IDXS = [96 * j for j in range(16)]
for sd in range(8300001, 8308193):
    # Run Attack(win=WIN, oracle=_o(sd), screen=1, wmax=EV_MAX, dm=Mach())
    # Capture (a0, a1, u, hi) at each ke() index in CLAW_IDXS; sum exact F8 entries across the 16 claws (base-36 int).
```
Sixteen windows per line in sequential seed order `8,300,001..8,308,192` (`sum16_f8_entries`, plain base-36 integers decoded verbatim via `int(tok, 36)`). Block SHA-256: `3b462f0262c8ba94100c21ddc072eec34f1af2a9919ac96c8ecc6cb82daf8d13`:

```text en-8192x16
un3ci 112b13 14j0sk ufxyz zw8ce up3ru xw5d2 10am7d z4nkw xa72v t4wmj 12av8p zyvs6 14v1m3 zetdc ybipo
18tzgv 114hxl vzoi3 vfrik vq9fl qsbrx whu7f wzjhv p22da qsq23 zuvxe vivtc ynflh 1080wi wbw72 xzc29
15kh6v spz8o 10619c yyobr 15gzmp tasrp sg818 106jmu xl71l vpv5l 19tzfn 10zfnw ztadq se6ac 1epwlr wrh3q
zwlfs 10ahuw rbi7y 104qxl 151ls1 xxhne 14p3k4 125onk 15uwwd 111aep 106pi7 zrmji wh1dh 121ero ujupt 1c761p
11lh9p pp2ef sfmvr 17xzcm pjhtr 17sfxw xuba1 ts2vv 1cgli0 z7p4v 11ip6i 1d3p6e z4gdy 12t98b zli5s 10bsxi
t4jec 12c6it 13dz9z vt9w2 z9dr0 zaxul vwogu 12w1c4 wc3az yxauz 11mr5h 10t36r t5maw 147y91 10u33m wyhyb
xfhla xzg7l 141t7j vonl2 xl6uz yhycp 15itm2 121yxq simqq ttdwu 19otw5 16gvj8 uoo98 1148ow 15qhx3 sjjcj
16fiu3 12ftrd 11p2o8 sxwns tln20 uwp5b ywrdl 1au7ae ysjqg 1224ui 16xoww 11d72n 12m6xc r47fa 113apr 13elbk
15oefw owd95 1a4zjj wj0lz 161h73 yan69 12kvur yhpvf zcnba 15xtgl 10ldqm 12epet 18f6ao 10xag0 1282vr 10fmye
153n9j siqas zzfi5 sr1vr 1b8oty 13l2xh 1228wo 11m04g ti46d 14sr8a wfr8h 15ypkn 13decn 11b46o pluf8 14wwuu
1aoxxr 14j0bh x6smi 1bdy77 13xua2 znhzw sq78d 19ey4d 19nok8 17tble udq1v qiw0x wmdz2 1bsinz 13ju3l vsssi
11jfdh 12d2gf u0gi8 zptie sp6qu 112nt3 122rnk s232j useig q853q 10t4vg uq00r w0a2v y4mui wemhj z108r
t181t wx7pm xk4ta uda3b 1eq2jo whjqj 13c8nd 18pcm0 pfumj s77c6 13tpu5 131k8i xvilp uk4so 10p3sg 1a23k5
12sh55 ycfkp sc95k 115dop 150ecs w7ac0 odf6d tnjap 14jzmf 17lxj4 18rfws 1a41z9 16b07f zzudj oqbep s3p4o
r19fa 1c9bjr 13dnht yffym 12prco 12ch38 1031aq t348t z914r 17us0a ycr41 uua0b xscl5 s8pv5 15ck87 10f5n7
ry9zx vwdws zigtl zmsnp 13d9d7 u29t1 1e2ofs 12tgiy xmj9b 1aoab4 199fyb 12641w 1bfusz o5qle 14m24d 198iq6
1276k0 xfodk 184qcl 14102y t0wgq 1123zi 16f1l0 qec20 ztqmz 16njnd v3ob8 116vgf 12xo6h 18msd5 14c0ta vee89
17ih8m 10lawc wy6mf y9zor wiw60 vlou4 xbmed 10zo28 vpdc0 vadss 12ckaj x6zmb 1f7zch 14k51k 1cyc1q 11yiro
snxjn xh0vs uqvp0 yp043 zh9dz 1096yw 137zpm vapbk yq9k5 18l5sh s0cl1 ykfr2 17txq9 xlkwt 19i10c st5yo
14fw0a r5jil 1421dh 131tdr s3rnr xkib5 133duq 12f5xn 10schp wol1q 16o934 veoiu 1d2z8j oj5jh 151fbc 1a4keg
rrq58 15wnvl 116g1j 13udvv 13f2hy 11zetd s2dyc 12gu5b u7ln8 nmeam tp9r8 17nbvd 12zeue 153ru2 146a3r 10qjl1
12tvt9 122uty 11a7ww rm8cw 11gwqj 115fre ugasp 13pfwp 138fbc 13ekfr 19xp4m qy2sq zav6x 129tzh 1arfje 12hob8
13y3in m39lh urlt6 yrejv r8e5h 13e7py vb54z 164d65 qn6xb szk0i rba7f oxxeh rxc6r tifid 12ajpk xd97g
xoffh y1o3y 13e8vx t23q5 vwhfv wxahd 14ilt4 13ae4h 1fxx5i 11bzkj 116ofn ttap9 wbql4 xaoeg 15m4nb 1cu33b
141kb0 18f52w nsyq9 qs7t3 wc6cc y3ams zoukl zp03e xyzvg z6czo 11vya8 1b0po8 13o0t3 xe6o2 17o2wp w8dqa
1d2tcv 15831x 1aidbz z38qj 11c1sy 14ux5l 151hkf 17tmxz 1evqhl z93bb xy7vp xuglq 14zhel zi4hs xz2eg 14q6wd
11iske 163xct 11tfmi 130hu3 100bie 14be7z sdk5c yfany xcijw 11k0ws 12gaes 11se48 15m4et 126x1h q70cu yht65
vuszt 142k1n xkhka y2yua vrll6 13kjpd zvdid xmo2b vnkli zrfj3 y7yem 1006b9 15ec94 zslbq pen61 1c0t8t
11ga6d 11bh6v y2wzz 11c756 ufaw8 125776 12x6ov 10ovgz 17vsil 1614r0 wodz6 yrrgb 15sfqa 12dk44 pk3h7 18xfgi
swia8 156gu4 11ayov 1302ak 10u1mt txis1 1dzy77 177t92 v6ito 13fn3s 12sbxg 124sjm 11gpae 17xwzu xx284 10i1dh
1121lw 1477d3 zy833 y8tf3 13nm2c 13vv7w xx690 z94gw u8vgx y4ciz phwxb 13m8vk 10jub2 tucvi 13ooeu 10yjur
15ic3u z94dx vhask 184dq1 157clp 1au0ol t789e 13n07n 180bxd 19efat ta48d x3g8d 10vfie 11ntnw w5fh5 yya20
14olbn q624r 1bahbe xkxru w1hvn 19r9e9 16sgwb 170rns wzjjs 12335q rw002 117728 10u5ut 1kash5 wcsp5 171wl4
12kqmd 101ty8 11g4g5 thi0p 16owe2 zspar 131o6h 161avu 155uxo 1b0kbv 1438aj 127afs xw2z0 wws40 1dwxg9 1blm3j
10czp4 135e34 up76s xd6lt 1868sp yzjhv tou6k 10bpu4 10l7fv 11q1wn x2pc9 z665a 13g7sn sgcp7 yqxw4 wvl1f
x996v 19hy61 1igkb9 zgonj 1521mf pwbpo 135pai 14y6g1 xjgk5 19zzo6 12c3du 1eli9x 145ika 1gzvi7 sz7y9 1dql2a
14o3av 1cbw1w yt8ug rwa6o 1b74ed 116og4 wopky wuxdi 14ov72 13gonu ycqp7 19dje6 ufc6t 1b7oj2 stj6m uyxd2
tisx3 15ahbx 11zwrs qp0d6 vn325 tqqpa 18z810 18p32r 1889ih 13aejq 1emneq x5ugu yvhvq 165kje t31x2 16qjsb
141h7h 13n23v 17nazw 10y8x8 1ctzvb 14k8hr pxzgf tfkqr 11mi4v wr10h 14ih45 vr8ym 14za3b zff8f m8v12 nngof
swksz y1rma 1adobz 12lzj2 whven 136n60 127xm8 r5okk 15ziw7 t7b35 ko7f4 vceyg po2ii 11am0l twxnd 10og83
my30a u9jd8 18hb0r 10pf62 yb7p4 15hrrz 10yyrs yh5yh 18izca ol5a0 1cag0x x6g2u ztqdz 13r23a ye2d7 zxohr
qjtzn 150i24 strbr 172ljo 10aqx6 uzcok xf48d 13k2mo ww76y 17vndk xozv4 14bkes 10y5gx qwomt zwb4w 157y1f
13i04c 14e1tn 13oysx 110653 qv4c2 16tb17 13773h 10o7uh 121f5u nunh7 1cm9ma 11orqk 1bjwjf x7srv wndsb xfc6h
130stm ukzhr x0g13 z0n53 x0ux8 z8c61 v7823 z50jj xcpx5 10otm6 17ygd7 1820df xzxut 11bxp0 ue9k1 zc73i
ym4vz 10lzco 12nneb pv3rg 194qem xc67c 14hdra vwse7 x0why 14dufy 12518z t5aot spwao 1c3ul2 sjxzr v6hoy
17jtnt vf5az 10ch1s zk0ti rnoyb 14iw3c mz3en y1k7n 1afze5 xs5ov 1b5xiu xbhro mk2hq 147gr8 16krww z3l7q
sj6zy v81qc xajqk 1785h3 zf3jz yfquo 13od92 1d3lz0 13ihsd 1fajz3 p11jc 10gnja ugjyu 120axv upugs 1ab8hq
179j2r 10hn2s 109whg rvnmw 16merq z2rbl un01k yqcv2 vifaj wtz5e x4zg7 v2slk 169qvx yw5mr 18gxib w9trv
vm99u 1a3d4i s7tz3 13v1j8 125lth wi4x9 166ths 1ciy3g 13gcwg 1ay7he nc9y2 11w0gl u0bmx ulx5q x7na9 odb5o
11e10o 159ok5 xv3ap 12f3ov w85zu smami 17e7zg 12kee1 vlnkb 1eocr9 u98zq 19wja1 16on5d 12wodr w2yv5 16yrr0
z93se 121v4a s9poy mfyxs 187m81 16qaz4 wmpj6 yy266 r3315 17ixnd wu63r 15z94p sro2e 13yptv vm8e2 12pr7e
1amn7g 17dn72 14d8lp yenf2 139qib 15vl61 176ywz vhraa 1bwj24 16wr8h z9tvj uyjdc wormv 187mqr xyyk4 uj4el
1795td yce5g 194i3d rg0ug 112drc ujckq xvx6t swj7u 16ofcj yxd4o 1433jn rhoks yyxgg w4ire 104fhp 1e2khp
123ct2 10oc95 xpl7q 10yfe1 ubnu9 vjcvl z6j1d vam0e z1h8h 1cb8ku pglhb 14xrse 10wt2f uc3b0 16f2vm wqd2n
1cr6un pr0us 17q4yu 11vtw0 tyfx9 1154jo oycju tow4b wn8yl 109uh7 ualmf 13957a 13szpy 12e9r3 z5qzk 129xif
129jrv 190ot3 xwuih 15920m 1542js 1078hi 11apte 11p2tx 11t11n 1a8t9p qjn21 ye22m 10mjbo xwus9 u0li4 10hjbn
10vji8 x0lf5 qruw2 19vrmv 14j3ku x0lsr ujwx1 xxuzh zl2dw 16ltex 18lo8c 10zs78 uv1b9 14dy9q 17l6pj 16x6l4
108kn0 14xihc ti59o 117a64 14124i 18t21v w441l yemgt qsuaw 10x31g wk86b vrrpm 124wn1 12gjky 14ta76 1c85v5
14o8z3 wbt8p 10o8ho 15herr 14k5j9 169dlw z5y2r 10n6p3 12kuz1 12b6pw wnhs5 11yrhm 18i6qq xjmst y9lfv yt2fz
12dmy0 11py5j v3px7 ws25q 14gzzj sdad1 youil 10pxhy 13yk86 xtofs 1388hm wxbzq z2tw4 tgyv0 148b0s 107f34
zwvjb z1xp1 139451 whxvh 149b4b w1xa6 11ecw5 vyakr ulqzl ytr83 139hqz 1185id 1241cv 12y0e6 z7cat 147f83
17eycq v6ni4 yrs98 113ua5 141fv8 xdro3 14neap urv4n 12ksr7 un7fq 10kd59 13pvb5 u7j09 rz9c2 1d3x0p vwr7z
17uof3 zwhjq syhqa ri4p4 vnpmi qtvrx 126hrm v58hv 1atist 13njxp 11hci4 u2rm6 180wbc 17p90u 13kn1t oam8o
12buut 11t93o 11clkh 13lgzh sh67p 12yina 15l2ce 14nk1d 10aouz 168ybd v9l7h vecmu 16tjve ory9y 10tedm 17g8a9
188wmv 100jme wdj6m yay6u ukn8a 193n7d w7n74 z2y2w 1j9s2s tanut 123jua 10jtrw rlnbe xkqva qhz9m wn3hx
179h6q qgcxs zud0h u6ug7 16em5h 14v1gs 1734nb v5dj7 138nli 10gc7w t9arx xsi33 162wty 18hfgm wqrmd n0o8t
wrxnk 1aoiw4 1895vy vl8z1 19h8ep 17zdc6 rdgns 108emv xcl8f ywuy1 10t9j0 utuh5 sfh0r v5npv 10sh87 10b513
1606rf 14eo8v 16wyjq w41hw v69vv 17gk48 wkyoa 15aedq 13ztsj svujn w0d0p 15u5l5 zq5jp 11dh7y tazt3 z19v8
z8m5m xtass 15idz7 yd7c8 r9zxp vkt2s wlyjx y8ixz yzs4r 148lbh xmxo8 11okm5 10vr6i y3jln tzvrh wgl1u
17jibg 12o7zo x2kvu 11brwm zzjni z2n1s 10kqom 15zutq u79rz 13obm3 138hd6 1319w8 12wnm4 12ns2m s7no7 vliik
pkur5 199ihw 15r149 vo5jx 19wepr 12bfvb 1047l1 vb37b 14ek2v 12esj5 xzs28 ugdm4 15g929 107dzz r46za pyqcn
zdty2 1acwiw 128dmh x6faz 17z9dh s2fc3 10rl2u s5r6z ymzpz 18dgbc 179a0l 193clw ymius y6xz8 13b8gw 10f2mw
nells 14745q vwc25 v3kw8 11ttw2 17a2k6 1575pg 19oxum 147vue 166wcz 12wve3 101n0c 18lgcz nvsza 100o6b yd89e
su8sm 16jqdn qk52y tjaja 14x667 yyzlp 106vvl 11geze 14grfy u662d 10tq3o t9fbk 1c1jwx 1b6f4z vzvt1 ulpd1
12w2wh 12l6fx 195blp 15eo9l 13amzk tjn2o wx7vj noy01 vw7jm zy4zp 15te6v rssph 10mam6 11wg9w qki67 w7pru
1afqsd yw583 1461rn q93da q1w0k 121rzx 17q6wt 11jvmb xehnw 142x64 193qu7 10cy19 14njs6 10h6gu 1bpdie yuokm
131ic8 1246fp wqnri 16vsaj 17150w 15jfr8 12hocj usqie 12t6ot x677v 13m1dq zv2bt 10q41m 16q5gm 13ve7h 1cogh4
z3j9f 18b0ky w4d9r 1328dq ycivh vluh7 14n72d 12c9n2 ssuxe zyshx veqb4 1193pu r81ym 13wt2j 13i3fk 1c9w3p
kiln7 1h9frm 15fpqx 19aiso 153k03 yhe2z 10rbs6 zvdcw z6378 ud9q7 1013mx z63gw zrner 107g6w 18jo8n vvsc4
wwvvc 19njlm 17djpy xzsz5 lbv7u 16aape 16pdm3 1000s8 txnox sd3h5 1185c1 zfhle xr7iw 16595f w5phh 15b8js
12lhxw 10w0ml 19ra4e 12igm0 qyvh7 1fghcj rrt33 129ozx 118994 16vdij 12xrqx 10aixa 15s9qq xjwe2 15wak8 12cozy
138xu3 10bgmo ze7m2 v8e1b 12ce5i zxcn5 y8724 scgpj yb644 r17um 102yg6 132z38 15kvjz xdeu3 184ncc 12wzbw
vvgy9 vntvf z5mw4 11z2lm 17d9oa ysl22 w0dn4 vzemt xv7tb 1ah79o 12z546 vduoo 155m3a y2d4o 193bs5 1998vp
13t2x3 yjv5b 1ejm3q 10r8e3 wu4xt 1blijk yl3kf 14une3 yrkbb 14hfvn 1b9fze 17xzi1 oe8iw wbwb4 19mdqf 18nax6
ty9fg 1cc0vf 15u9zz x72xv yklz7 u9et6 yh7yh 122dcp 13n1y8 16uhwf 10x096 11hk70 122mtn vohlh 13bctf 1436bx
ugfo8 11hwoe 13lrq6 1arocz 16js1l qx0nq 1dke2l 151dwp 13sb3c 10aoyh 11139s 11re0q s985j 139ubw v6gh6 15ddwy
17qgkq 16m193 wznf9 ufrec wjm3y ryhg9 179r23 z8qyj xhqej 13tc68 19hm8e 1583vz urlp4 xlp9p 1akzc6 v5tve
11wu21 mh97t ytpgo 15xno5 172dpv 128i5o 17msxp zwupd 14rhfp yttmf 14898i yx5q3 zpo4h uxhtp sxpqc v6yq2
zf0mw 11uke8 s4xzk wdj64 s1wx8 yy7yz 14se56 18qo9r 10ykw7 ucyxs vl69l 11k99k ykmir 14v8q6 156lj8 yso1z
rnx6o x100s 19gpxn 123ryo 10u6ma wx39j qjhrf 12s0t3 169hg4 10tfuv 11i6at 1b0ois rav7k u16ha 150dy2 11g4dj
1202gz vwkz7 xc1tb 136zw4 15n8wh 13cspn 11vjie wrie7 13phvr u2xg5 pt8c9 w2t0z xh07h 1b8skh puz1y sbun0
16jfei rjiy4 131957 smmxi yrea0 1b93x8 15dfe2 vbs5y 12fo1w 14nd46 x2g80 1a3r79 x6h3u 11v343 1dgqjg 18bosa
187uqt zp0ab 123dld p0gqz 15hygz 15lgmc 12yopj urtkl 19aspe y9ewy wdmmu qyz69 12s4ib 10pha8 1cxuki 101fqv
15rzfz 15y7js y55g3 11zpja 14ovhz v5m6f 1crik3 16iqgz 14yong 17emox 1471tj 13oyqv s3w99 wb23s 19fiit z6q4l
wzhxb vgxdi 10ol6t 19beif 196bee ylhlj 18sg44 nxjdg wuhvt 169n8p 10vs3b 11mt80 13nn08 18tyyc 10dxfe zynf4
x19fy ur2bi 11x6ec ycd72 tn84r 1cd9sy 12nhkn 15uqli w78vj 179a3v 173ayr 16ixuh yj7w9 zf9h6 14gykj 13mv00
v8yss 1cjbqx xeqrf 14tcwn 18du19 12clzf 10t3uk 10meuk 16b7k2 11xv6e xr4zo 11gffz wyhxn wp59a xx8jp 16gesw
xm0rc 11krt2 t2mmy 12tgej 14g81z 16uj57 13lvta 12fsdj vbxcv 10eq5b vdn7u 11tjlz 12kn0l 15pgx0 15tmr7 11iysh
onf4y 13ab3q xjem5 uwcyb wkz1r x0cdu w7f40 uo05r s0cjo 1mbmjs 15bprv yf965 v1u6x zl5wb 11f43d xa3kp
qnx07 tjelw 16qr8e x6fop 11o7ep vmpep uferj 10325s 15n7ar 11bich zd2a8 wewki 1frm14 17jmqe wk6hr 10tn1t
15yzgh 13wrpd 1f9nfa 18icvr 176eh4 whfal wbcfj ygnlc 12g3aa 11ch9n yf8m9 zfki7 1284og 169hgq wd5cp wjb30
tgetj uskvn rviqq leuep zjcq5 10wn04 uneoj 159nbc 1144ag 1156fx z25qe z0vg5 y3yh1 12y4t1 zsypw 12ibsx
11ijjb zpyey 123nrh 1248h3 zkl1s 14lqoc 11vm4d 13wikv nfd4k zadca 131ou6 y3ph6 1h8tpp 104n62 zut6o 1047hn
159alk 120a55 wmlgj 176yba uubms 13bjd2 16exg3 11uwy8 rt2i5 t8gjk 126vu7 yd4vf 14mwp7 stm3g 132lh1 11vwh4
12p4zs wstu8 z0zbl 17a82a zekuf tv4kp 1dozwt wcgmm 11prxe 1h4efq 17reoo 19gam6 qfofb 10ioyp zdnfd ylovc
18z4lm zb6cj 19adpz z1icd 12lqcf 10b85o xgkyw ravb6 urx60 19dkhi x169q wy8nn 1bwzx1 153e2t ytqh8 q5ldl
woi2p 141i32 15ugv9 t6pen 179wvn xqhqn 115wmi wpmkj uh5sh 184285 19w4b6 13f0gq 19mcin 10of6w 1686jy xhr9g
rlvsc x5pxy v2rue 1b03nf 107tl7 reacq r0vvb 150ark 10k3ek 13a623 12pthe z4426 x1zh7 xvxl9 tuk2y z9vtj
tijt1 tvg6x ta7bu 13z68f 11tdh8 y58w7 t7xch 11zmol 150uya yaui4 17f9d9 sw9g6 1anfz3 19rbb3 vrvoc 1643gw
vr6ij vjlnz z8wxx woysn 11btc1 15vlbe qfcwf 1120zf 135jlz uzx9u nomgc 1a1t1g 193v5j 17iqfr 1axfb9 17rr2p
1auf1b 18qg4w 17lk80 11cm2o vgk4o v74uv ug0w9 13bmrg 19js8o 11dc8d 118dgc yv83f 18prcm 1caw6p tgbjm 11fpvi
sbkld vtwrx 11h2td r9npe 14r2i1 12ypq9 v95si 10xe6k yqk3d yv96b v0hw7 10u6yi 17dmzx y64zl 1b3gdr qmhgc
rmu99 tikwl twjle sa1o3 tv7i4 znlde 15kms1 vp1tc yg25a 11vnz4 wrv3z 10pk2w 12ldzb 15c77q w75t7 xpgp9
11i78j 18quph 10emvb 1a4uh5 xnq8q 1b7qte ugouj y8ei3 pet3k 136mka y52v5 19r5pz p4ewo y0fq3 tlq0c 16q9uv
uiuam 1158sf 11r2av 1d3w6x ydxdi vm1pk z0alc 16danp shjuh x2iky 11ss9a xxij5 ufrjb 11w1mp 10rrtu 1ayejh
qcdbg vti13 zsxb2 xh0yx w2qrr ydw6m x4g41 z540e yf2mm 12c6eu 12fkan 10tt0g 14w04m 11iub9 140ukv zrnti
10vja4 t4keq uu6xh uaf9g 10jbc6 rzr44 r5tcb 1533me 11hmmb 10fmz7 zsqok qt9oy mtdw8 tt1j2 r6vfc sez2p
12yfxl xzlek xuq9d 18ktp2 po7hc q0ggt 15fjuw 10zz8v 1a33u4 12b9v6 xe13d 13ccvv 12p49i vyy0b 15kutn tuuk9
10qa9w 1744wa 18ry1h x6g6k z7q55 niqgm 1couxp 116iiv ttzew 10vtm8 15clev xo3sl w8ka3 y9bj7 usqpu u0jj6
1cgd1f s0pte urfhq 1alevy y2dcz zytx8 ydojs wmmaq 19rkmj pq9fi ug65u 12m8op 17gj7g 10nux0 1c7m7j y9qzx
vv2k1 1dj8da qmfmf 18xcia n65sw 12bynl xq475 wqmrt ytuxu 165xpf tolgo rhaqi 15drub 15s0iy 11x1sp 14uczj
vcvig zjsvl 11enn5 15w021 vmqm1 11wdim 187tpu yl676 tvjm5 tju3r 1b1i03 onjlm 10vd7o 12trda 140dx9 13nqen
sx83o p4lkx 11586l 14a386 ve2x7 13lq59 17vapr vgrey 1bvv42 ymwtv sdmlf 12t9mw 148i9z 14h1g6 rqxsy yt8ue
xu3ix zsedb wgfvw zsgkn ykjte xwpn9 1b9meg wwjz9 14i3vq smjbg 14xvc6 18rb6n r9fse zxqb4 123f1r ycoj8
14yxvx 12b78v 11ooi2 10dgu4 12oyi6 t07kw 15wok4 wfyhx phtjd sb56m 14zt77 115wsg wxpch q8137 12qzf9 ww4ll
181dxp 14nzmu yfw21 178vjl wljq6 z3vrv 14cx0w znhcl 1cshda 154wmn 14e6sa whbmh ytfux uetbm 129k5x 119trd
13yjs3 wun4h 1bgi7x zobus 10kgek xamcq rgs50 1dldd1 wjkvt upjbn vfzai 17qk55 1690fi 13luml vnfrb vidwh
11lequ wwo29 ys02n 14z2ls 18w4zg vdzn7 wuw39 1au9ft twlvl 17r8u3 x8a4s ysbjc 106mvn 12dqzy 19cs04 wmzeb
y5mzs 10dhwk x47ec rzsk3 wg7hf ysgnb 105mj5 ymca5 12fxq6 1c4yfd 10hk13 wylc3 12sjg0 zc926 o81cs 1dtbhu
139c4u thwzh sbx6i tatip nd5j9 z90mh 110fve 165k1u 17edns 17nss4 parrc 1bb1zw t9t1o zcoom r9tlt wtap2
11ye9w xla8g 11q9pp zsf43 vhtx3 15juek 10rnjz xh0a8 qdsku ynhny vkkpz sd1xr 14q0k3 10a5g9 19shcv 10lgj1
17r0mz 17ffn7 x7bcu 16445i 11k5q2 16yrs3 101wuu 17nbp3 1b39ss 154wro 16ywo3 wyucv yf6de v0c7i wxhn1 ykod8
1ggsh5 1624oy uneqz 17s2ug slmtm 13vonx 157eju 12f99j sf5ss 162hxu 10apy5 w943f 13n9cy 10mgb5 17t8wu 117tsx
z2bee 15ntpw tpn9u u0tva pk4it z4gzg 116oxr z49am 12k15i zc7fq 19afzx rjwna w0kkv 13u3pu 1a4ilq 114dyl
13o41t xyacg un22s 1087dj 119zg9 11a43t sdtki w602l x4q1f vu96v 157gf7 15016g 100mc2 167488 y3w5t ucgg6
tvm60 qgqv1 14jz73 17ge3d 11l3c5 zt4a9 tb58p 1eup9e xl4oi 1216mg 12nmbp 185skk v9me1 q91n0 178gmj 13a99y
16r6io 14aivz tskcg y538w 13nn2o zxnre 18jerq 168gui v6h2k xxni7 ys9kd uy9rr 12odrf 12f781 102m22 16fuka
wx1n1 x96ld wxgf8 170prh u2d58 16e4nj 10bdzd 17m2do 1bwg63 uphm9 xuwr2 rldvd 13ahvb xre9e 12622d uik3q
q1ztw 155hn1 111ewg q7ezk 19y0bn 1360xq ubplw wyzuz x8z7k y3a81 v3mvb sakzc wcdjd xtbk4 way25 o3tqd
141t25 13x6tp 16dxey lreid ykdtb 11rjd4 1bgitt ssvmk 131csj 12p9cy 118l68 nuqrh 123dvj p4k6d vmq3m 11wl1v
12trip 1hedg5 sjqj8 vecux scz9z zc87m 1243g2 uvekc 11od1r 1abat6 q8xby x0vac uth8r w2c3m 16wgzm yg0la
100n0s sbeth yqsh5 wyi7q tw8o8 1dkvjx 153cci 1532jd xgber 1258bl 1a4w85 y152z ydwp3 1bdq5q 19uhti x7eeq
15atjf 16rce1 st9dy 139zt2 10s2ta 15vfsu yegsq zpv5l udk4b 10ns8h 17ihea ye93p xzghr y00v0 130pax z6tft
yp3jf ychs6 yum8z 113hds wqtmk 138vqe 18lh1o 13gyls 18aiwd 12ur2v uaeef 15grkd 17bq44 ywylo zr6t7 p82s3
xn83k 11nfji 1aq8si 15fdnf qxztu va9qx 10e234 v7fxi 136ktn zqfsz 1c7trr 10stju z45up 18pixi 13a9ny 121553
128kx7 12c5tw 14pppy 10bkep tes2w tzxc0 16oa2y 16r5t9 14droe pi572 xo9gb 19nbki r23kj yeemt 103vkq 15uda1
x5m8j 102x9j 12dd86 zvb2o w41pt u3lsz w7xp8 p4no1 15gm7f xxnys w203r xqjpm zwgeh nv3gl ny3nx xyjzx
15lujl smvhb 16b5lw 1f078n 11l635 17obz9 11bbyk 11cor7 o8lhh yzdh5 12g1ig 1ae842 15ilij 19oa1y z7tb1 hydef
txiio va722 pl9kj 1bg9k8 150o2s 13o8yr vxmse ww6ch rw9wm 13dvus 1azr25 12wf9x powve 12m0fz 163h14 167ugw
1aernl p2te3 zok8a rheaa xap42 11duxw 11r9ua veb38 yf8u1 l4zl5 rdfof wyfmn 16plj2 10wzdl 12ltwj snxre
13n7u4 oyfsn 13b2a6 vmpky 16ivny vnkpg 15c0d5 qi3e5 vy8z6 scphw sx5jv 13nrxi s8ffn 13qzfl ywc0a 17gk7o
11khhx rs6y8 14r9vq 1h9sj3 rtci7 11a286 12of82 136c5j quiv5 17w8j3 yor0s y7d89 yrdwb ry5yd rg7w2 16fbyz
1070kt 193bpn 18gy0v tqq9d w1xyr x1luy 15ihyw nhz9j 10rpj2 r4ysu vm3yv w86rh watgs x969n 11joz0 11ik4j
14v1yy vghph 11b2fy 1dfoxw 15a4nf 11afzt 13atvq 12b4bp 101yed zf414 xet3y urkt4 pcjia rl37i 1dgrq5 ynx4q
yh45a zqqdi y9xvm 1c7lcl 1brjil si9nm 10qtj4 wnv0w 159vw4 111yfb 19vjm1 sww3d 16o3bs t6lvv 1ds9ql 1am9dk
ywgdz z7vxo ycuvf w7vom w4vhq ye373 12hbf5 12wgsw 163gii 19vxf1 12x7m7 180i0y tv2hb 181avk 15aaj4 wtvdx
1169vl y58aq 16dwxx 16x2z1 yi29m zdzuw 16suq5 ztni3 11dy0i 15g8mk 16jzuu uwck6 17uvs3 zj1gh 12j04q 12hwh8
119gs2 187g70 xbeq3 xzw10 s3alj 12nkxe mkaqq yw8tu 19flq3 11jtim 15acbx sgnc5 oa3og z2zrm yrsv0 x4k8c
wa4wr xhjjs y38t9 s42hr 14g510 xf5ym 1avbwj 186li9 12uaho 12yy8p xktlh qd208 13q1i4 zmhfz 12rckw uy0kd
vniv2 r7vds ok81n 15muld uwsrh r2x94 n5tjp s2hkd 19k73l tucp0 17xpvf 11yiu3 13uc7c vnlqf yc8wc 1dl6dz
s18e7 10r10h 11mex4 17ko19 16si29 zzmz0 z676n vgt8f 122l9x uqxdo 13b5mo v1etb sq2bq s8x8c 1483fs w53ly
seibi x919j 10yw2i shu94 mr7dt 13h2t3 15v13w xicpp 12x4i7 vqoju zxyyj 17udhm vaqa9 1277vv x9pfs 19crlg
vk72n 14jcry 11tbo1 10hyk7 110nmu z9b4l 12li21 tkc1m 11i328 13n4f0 ye8oi 12hyxg 12nxlm wzv58 14n7ft wvm3c
17sujw 101dmg 16r3r7 149lsu xzulf 10y9cj 11e80k 18osi2 19yfrg zpdou 18nysq 10jlr8 wt5ny y2xi5 10c2ip 1ckghx
tepw9 13a615 16w1xk 14z6fb 107eyk 18k5hy 15rz5z 194s05 13cm3m yikxm vxg1g 11aa0e 12g2qj sqdiw w1pt3 13d61u
12sp8y 17ruht s0u4y 134apk yf3tr 1cccd3 10hjd4 14zihb 11mykg z80az yk0ex 15f74t t9bdo 17purb woz2a 16h94f
1c9j2c 17e5vg 102hwe rf8ux s6gdj wef9k 1dn53f 14zqyj yj8f8 u11ic 144wi7 13qof4 wzktc pm1t5 xim88 16b9z2
uj5ww uz1f9 ysyql 13d1yj uojao sc8dt zt2hv 11yfx4 19ldi3 w9nu3 1cpvnt ue4l8 v9cbn 128em9 nrbif 15mad5
14opvr xqbi1 w0305 tfpl5 n24bu 19os59 yee40 12r91k xsa4o xqzp0 xdluu 1242il 17wiz5 16glb4 1a6fuj rcv3w
uh42k 12y1tx 1a8wsr 14wr93 x5hz5 tkh6j rvtio 1b86nz vlzf5 vd9db 18mdz8 13xjwa qltgy 1cpjoe 191a62 w4z04
zvwje 14xp6w 15mlyj suhbb 16g8k5 yjq09 11j212 vf05s 12tqkb zj9l3 u3e9w 1azuu7 17p1n5 tj508 y6x0u u9lsx
zgvjc 1b3q0o 163dvo vpn8h 10hyjh vr8q8 13u9gx wjh41 12mxq7 sxuef wcbac syur5 xma0b 16eev4 ya85o 193uzq
132v6v w50ry 1agqc9 w4oej znjqb 10nxvh 11m5gz sdum3 119lvq 18dy07 vvp2k 1479nh pxiv7 13aha3 t1h9i 1bztn3
wfiu2 15vi8q 142fls 1eq9sp t072d 1259d2 qjosq 10lmim x5r2u vjf10 11qyu2 11en1f 11vlmd uaxne wwu30 13goyr
ygnh6 y6wa1 wu3pl 10ynfp 19l87d 18o5si xpbjr szxur uun05 vymtb 15k5tk wjan8 wsuqt 15l5tu wupo7 rind8
14n1ns 11pvyr 15lper lgidd 15uz1j xdyw4 16q2su ugv0k wpbnq vhd1m 131t6e q47cm ucup1 114oao 11d46v 14k362
12eqah wpqvy 16kir4 12dkq5 zskvk 17e4k4 x2vhu ttm1a 12u605 twfyo ojp9i 1dc6kb ztza7 16x226 zguo6 ryi3t
zbhpt 10fsgv 17auhb 11fngu 126jb0 10621v 1cx8y1 zh4ke xis55 159cc5 10emeh mvjhg 1809tt sv2xm 136qs6 ymieu
xqate 13eai2 19051n 11s5hj 16uax2 yyxfm r65bl se52t 15d7mx tdatn 18ghxz 16ivut 11xrlq 15c7ui 140xn0 1cl0da
ur506 11mxv8 11o64s 125x75 ssu24 zs5e4 1a6esm zd9fa ykevk x5lce vmxsi 12dk0j q0fyr ycdgz yrkc0 zlpaw
11binm 1gq7qw 1bcvxr 1b1905 11nyfv 10cnrp uvvun 11l6aj 11kvoy yoq0a 191hu8 1dxagm ncd5t z3kx4 up0ki tdwhd
xehvj x3a8r 1eeh17 ym402 qz9hl xwhsq z8e6e 13i1ey xg0kk w603j typ19 169s94 xbrkt 11ry9j qn411 xeh0n
1403uc 1338bt xtmhm 12ralh ubd8i wzy58 118gzu wx1c5 16wdn6 s57z8 1422zc t7oyf 140ryh zmjv6 s9qz9 121vuh
ujdx9 zw136 zpzea xds2d lg6qf 166s10 w83s1 179jcr z4x1m 10k405 12qpc6 15trmm z4ap0 11fy8e y3v35 vyw7g
10uxqm 16jskd uhgny o4byv xgkx9 ruj2o 10cvzr xmwst yeul9 psy76 17aad2 ser6o 11i8o3 rsrnl 125mfk ulebp
1344yr 176io1 w9849 vyq6p 10ap92 11l6jz 18v4fa wdxqh t5tl8 10wu8j 12m6d3 wxchv vlb79 zxqic 12gid5 1bo8e0
u7pgy y4szw 10boul 185r70 1439g5 ysb7p 14lgpr 1bqtyl 17k4y8 xd21e 16hw0h 16cskw 1679q2 pv2ur 13jbil 12fqqh
qu58z 15btth vw63q 11s6w7 1ajmvq 10rdoj 12ci2d ukjlv yhuyj t5w5r t5lvl 14bec1 1anei2 ynl4j 13y26e uz5c8
16837h x7pu8 1buvcn zszz9 wh3rv tb0z1 1ap3sa 147fzx seui9 18wfyf yfjeb tx0sh zykme vb4zo 1by70c vcviz
18litl r37k3 u6jbz 10k7qq 124x6w u0r79 r0c64 1ambvg xo4i0 1127nj 15rta7 1ew1x5 1466zb 13a6s6 xa5xt 15rm0k
1717di t2zdm 186j46 yuz4b 1avzn9 13jzyy ut589 10yg22 10t0pp 16d6bv pd5s1 y9ozd t54ov 116ru4 166leg 185k8u
yizu7 rr8vx ws6s2 wzbfj qp5v7 z6oq4 16dpat u9hj9 109nfi zjmke yf383 zd58p 11y3r4 ztzkx 15av33 qzwxx
11qis1 pzphj 13le8p 18lpe4 13uab1 1cxpts zq9e4 nub7p v3iio tia4v 16657t 15ulqc ufc5g x1tdv wudlw 17vhdd
xhsvy 13o45z 15rpbj 11mpk1 u10wi si576 10u2jn 134z88 13lwhe ya8jk qvvsf 161l2w 150f1b rw4ht ty816 11trr9
13ijjf 19qllp xw98t ug7xw ucofe zuotj xwwvt 11r5r2 tbp6y udshv z6rma zynfj 156rtq vk8rk 16tjtn 12go0x
wx6pq unfun 16v75y 169poo wkq4r r0rz4 y2q45 ze43y 109b7v 12eg3h racn6 u9qkc 13uty7 13gn0v saoth x0f35
13jepa pbkd3 rb2wh 12l70p 18h2r6 160cpa yvnp5 16blzh 10pjgs q46qo ygutd xlsug 1dcei8 14yvm2 198jcv wtz8w
15qkkz 1bjevc 12ld2j 11l18g 167fno t4ql2 13tpei stvj3 16vwnq 110o5y zii89 vw3yj u1cz5 169wsx 16bexw 12pocs
10l0f9 z0abo 10nq23 1d4fwz 16s24t 11pqui w8hxh 18pqlf zvwt3 t7595 ujrb3 116su4 16hy3r 13id7a wx0g4 scyt8
z25x7 sngn1 qavbd som25 tlu99 pph7k wdvy9 1brc3t 11bi9q zun1i 12b6ef 15ldk2 1ak932 kcxle 14byhp 13smhd
10n207 1fa3z3 vf066 xnlhq 15ae3r 15wv41 169pyq xaxc5 wc82q 17l1jm 11yufh w1nph 1cla7h 1ca7hf z6tsc ryd2n
14brrd t8zfi 17ravj 14mpw9 10tjfo 19m3fx 14ib2y 1gu51f yjrwv 1259fh 16j746 12j1bm 11zui1 v87p6 uqg62 zk3ux
x0gb9 1188p7 16hmgd 10x73k 103h2l wi1hs upzuo 15dg5e 13r6yf yq0q9 14zkvp 186yhf 176cnk p9x6n wwm61 r0an2
y76i7 127goi 1aj1i5 xagm6 zo0qd 17sluo 18zni7 11qwux qf6gn uvp2z 124dx3 10062k ptbj5 14mho0 nnj85 1396sk
wh9ra zn4t6 18h8s6 1akcd7 16o5zv xnk0n rmroh mz6sp 19rnij x4735 spfpl 106w75 tu0p2 rehz8 wk9x2 z95v0
sr1i8 w8e9s 14jt2u 13zr8a 11riit xnb7e 137a5e 11go0c 1b6ngw vzgb5 wu698 x6p2k wtjvr vpify zq2vk tp49f
vbtvu 1feo6j vxgqm wswsm zlzyo tg1tm y0b5a 10dase wn3ne 1a9oy7 137dee tuabd 198dml 147mdt vp83r 149hc1
149ih5 z50mg 14wey3 118ovz 199bli xyh8c 171fft vt8bd wbxlj vb1cs xyryk 11j021 148eu1 wk70w ph2vx urkfd
14kzjl sajau x1jeh w2yrn 19a54q oyoel 10oim9 10h2wf 12zgc1 13qh2u k95ed 146kp1 195xbw 10cg0z 152934 1ao6og
11h1lt x5k4a 1ab940 15mrjh 1b2nid 146nk8 13fapb wb433 10rsz5 1118mk troew uud79 z8rjy 1dijrl zumcg zvk7v
10oc1t 10lgtk 15hd3j xe5qr 16ar79 16wka3 yh74y 11ehy2 102uxv 10m9co uopbq 1233hq wtz18 19ugsb r3kk3 t6u6j
z1et6 wp6ev 1cy648 120hic zv3k2 ztt4x 10kovq 12ofa8 nhm8y xbn34 16ift5 v34r0 123a09 ybrhe xh090 10ojab
zqb53 x5p24 vdncy xntxd 1gh8mk tm0zf 16lw4y z1ye5 tb4a9 143xjd zbb5r vy139 15x6ps m8dah 12n70w 104jwy
10uoro 10oieu rq2x8 146elm 14fcao 14cmq5 16i3hx 14oqz5 tg0qz sjner 14k0c7 13yfoo 15d3pt w8ac8 165626 y5uza
vjoqe 19zwyg 15dw8v vukts q6prp z89pu wor8v ttryy znl59 11kxl7 vpxv9 12zd86 ys4dr wwp4q y86do 14sd4d
176222 tdg87 n8svh 12663p 1355j4 108vpn hn3ak 19hiyn o3v3r 109tt2 w8vxm 16416b z7w7y 10cf94 zxufx vaan1
z5f6b 18kckd 11wat5 10v3l8 shdm0 qwa2e y41jl yhg0y tg8w1 vurm8 11dvsq ulvp1 1d632x 13m35r 16msv2 16c5fq
vuj4m 1ce6ll xs7ov 11rbkl 18ygbt 10k9lv 1czuv4 11wywd 11o6g8 zs20y 13dtak wi12k x68wp 16u4o8 up7b2 12zwin
175aq3 19nlqz 1ahf8x 12ox41 v8ajg vo7yn m72pi rmzke 11pnpy zozbc 15bik0 p2j0r ybsun uhe61 mnv4e 15fp8l
xijfx 19p6jk 10a4w5 12nlvs 14qlsc 11tvho 12tp6j w2u7u 13w1uo 14uo20 19h6lg 14fyk8 11fum9 yhy7r wr1ob 16xff2
wcfzc 15lsdj 159i5h 13de3w xs1n9 19c6d4 16fqf5 w8sr3 1dva54 zwig3 x4fdk zaawc 1b0wb8 xnipg wf9mi 13ccsj
156p0s z5h0x uxhjq 12x50d 16x01z 15m6f6 112x16 qmvol 10c27z zfwsz u95z0 zcio5 1fq9v1 11e7fp 17xwon 103irc
123nh7 10uwe8 1k8d6a y957g 15kldg 1cwdg7 sm3kr 140324 v24y4 1d0xn6 10fzfa 11vyt2 175et6 s1j0k 121kqa vnk3k
1dubhz tqgr7 11dztu ydhnw wapm3 zcczf 10qmr7 xtnhs 10dc4n 12sqhk wcxdy rarjk sdc09 vvdcw 19h7hk 1384pp
1ac63c 11otfp 176x6n y98dt 19oyxr 11j4mj snl48 1329wj z13x4 11cths 1398dz 1bauql wo0t1 186t3q 16lmhf 13bxhg
vfgo3 ylsk8 prizh z9t3f ybxag xletr 11zjr7 16jndm zxmf1 12a6r0 xh5sj 12ii0i 11lp0s w99ni zm2rp o3y8h
157c86 ycst1 vwcia xj79o v1eq3 1c8ia7 zj3sr 1835je 1927jk xt0ku 1046m2 1aqdys wxl9m 18nyn5 tpdvt 14misy
rbbz9 15lwpa v6k3o 18mf0i zypww 12jq9a 14ni6k 18hxxd 10g0th 17taeo 11clgp 16zrn9 tky45 137g82 wloj2 15l0vm
xpztf ym7mv 1iawb5 xs9jl swffl yty36 14mpts qntjl 12tfwq 19zqw2 10vifj 11kjwm xeo5x 14atf3 vrg9y 10ufqb
v9slf 14lgll zj45k 105hqk 10k8a6 10w22q 1cl6fg 15mkrg vs06c u160v x8iyn 1414os 15pylw 10hezm 15f2im 1dr2ib
p74mo ves0m 1dggk6 va1rd yrsoz 13gns5 w8voh yd2w7 mcl3u s2d5e 1amxb0 wicgj v46p7 19116b 14qjf2 147m08
1758nw ncdqp 10yk74 t2v1x 13nnee 10bemj p3th9 15em6m wue1g xaxiq 12j6w2 10axk7 14lcst qwhvm rmdqm yovjp
sqs61 12qel2 qd0cn 1a1kn4 yww9w 1bjpxu 14osbe 1114hm u0r7s 13np0m tk2dd rtfil 1383v8 16j3hd siuu4 14if4s
197qyl 15rfm6 12vycg po1w3 ypkl9 12gz9o 1aw25k 16ff22 zqf23 15m6m8 16fjdg ve23l uvijl 131upa 1378pp 165b2k
ytb1d z2u68 w4e2v 195q7p te1u4 15h8uc t0646 wlnb7 trwr3 zullz s8hfn vaxpr yskkh s5u4d 15ndbq 10tzpd
wlapu 17cha5 vzt0f zy995 yy33u xqevw 1atagq 11zi4o 12ybhh vukt2 10lktj 1f8h79 13gwfl y0256 1bxq6v 16qtsd
1290af z50q3 15ootj uaql3 12hime xt8ib 18oqs4 tc6it 1530h8 13nxxx 166wgh t6x32 xezkv w9kob ykqn3 zvko9
o6j0h 196wo4 w3lgp 1146ey xd037 xw8om 14t0rb v17eq 193ouu tq320 19rdfs 10r8eh 149bsw 15hzbi 14tobb zqugp
ucxa2 yq8o9 13fe7u 13wbr7 v81ap 16q7wy wsif1 zlbxm qgx0t q4h38 zg1tg pml92 wswz7 si3hj zn84y tesoc
x7meb ufqyk vgiql rx5qt 157x4v q9zxq 150mk8 14hll4 u0ugu 11qmvn zo38f xq8e7 toh7p 12kirl 12mc72 xe56d
yub5y x6xt9 1294o0 t27v9 opqit 11xbte 11o8po 1gqra2 ztolz 15d9tt 18c1ic x6peq 1f1pw6 vwajg pc26h o5e5v
omat5 18et0w 15dsxm zfrd8 14gxrm 118l0y scadt y3x4a 1658u5 11p0ox qs9pv u8zni utn2p 1a8e8c ozbtp 11ffbf
ltmq3 10orqv ux7en vtm7e ycfvo sox98 v49ay 11wyyu uhmrt ttcxu xahy8 15m33y 10l7az yzk9b osko7 10hyz4
r95rj 140ryx r1ii8 sy1i2 159p3n 13k5ss 14bh41 11xhxo onhti uq9v4 x8cd3 14idnf 11yknw 1azihu thyzi 1139r6
11qzo0 vcsx7 wrwjf 11cw3q 14m81y tkky3 11b23x x1gaq qnnv3 10ur27 11ugxw 17vzen t6ahq 117a1x zjrk9 13nt7s
14hr8t zfrl5 1atlty 13gxoo s2q81 we02w pyov6 12rh7i t2hcm 1a771d zls2f lh91t yvahs 11e9x7 uzshp u3pk4
t1abn xtbxi u1wxr 17sejs 10ved0 xleat yl5ws q55r2 1861zq setr6 rnay2 16fqkm yk0zv yu7y0 v94lm 158qcf
tnj89 vfe1z 13ij5v uiqiw ypldq 18mj3r 18ia9w 18mwub 12n699 zcqni s08lc rtkuu 13t3yz yueo5 vnj05 17nc1s
xskmz yziw0 11gbu5 11qimt yz0x8 1196rs vknd7 wkcoh zmybf ze78w rs6zs ysc0a rvmku 13m5bj 13nc6n vb4x5
uzre3 177vbz 174783 zz4yf 170g46 17e2lz y2q1p v2rkb 12fr4h ooqyv 15wgpu 137tbt w5rtg zklls zuolj 132lcg
ytawb xmpxu 16rpv8 xe04o 16dr5l 1ci2wz 12x35e to5zp zccy6 roeod 14l34q wkrbe n06de zpf5a tpazv urg10
12ic61 13em4u tm8tc 16n3kb yq839 1owiyk yilet 10ik0g 11ix1n 1ahgjb 10f9oq pk7iw 130cec p2x0v 105ev8 zbovu
tt19j 18xs04 177ztj y4xks 18mh1f zhusf wl5xq 10jc58 q2bug yjc2b x4q24 my6zx 10axu2 14y9hb zqu7i xykox
19yy8r 155qm7 xzkwz rrqex owyu0 yl1wu twy72 p775i 15xbdt xczrz wv62a 10h3nz 1c3ayg 126pxk 113x31 vf33j
s88cp 12t1yo qg3nb pon0n 14p620 snkpm 13acz0 yuctx wtghz 1csul2 119wcg 10lnd5 xeqtz xops4 15kwfw v5z5e
uqjxd uu3i3 nx2cu 16fuu2 11xltp 11rw1v qsx6x 16qob9 1bbfc4 znuyp 117ai6 176hpp y95x7 z2yvv 13a47m y6a0v
1fmeko 1713i1 nbrny zd4xc kun89 11l1ds xmv6v 18bkz3 rxpcr 153634 rs74z 1bd6ai p75ou 15919i z3npa xl937
view8 13ahvz 16y1l7 14pbeh rw886 166ir2 q62iv wkgy1 xyw3p vhv91 ujreh pfthy vohn1 ykji0 wza8y ye638
14e05x 112m2z x80ms 14nqah vxkel 189dnn mfam6 ux5fq zpa60 y6lms 1at5fx xp7gi 158nps 14aiz4 zkmzs 124p74
zpc9g 182ufq wd5ij 16kwx5 142gcx 136gik qa5w3 1alj56 wnglq to7gy vtz03 ytt0u 11z1yq x31cm 16ub9k nvjk0
10y6p8 zguvd 11pzk2 14gkxg 13wrqk 15qx5e o6071 19k85v uksb2 qrpnq yve0r 14tw1v 15b2hr 10e1jg zirio w7eum
11pgeo v55gm ys9da s7yep rljif 12drk4 12w7mh 13t46m t973u 12ee3n 1am43x xoytk 13ia6g 100ci6 ugoeu 1259xh
tk9lb x0a1w w3b96 19i8mn 13w7de 13b767 143bp6 onf9r 15gb5e 12aqoz x4pze w6fy1 111tv2 14b236 tpp70 z1gen
10m7n5 xcfo9 10bn7w ve22o tg5sn 1ac28z xba1z 15gbim zgg29 yzdne ucm0h 152prx 146qfl w9wt2 10yay5 lgral
wr81l 14n1lu 12f5gx zhkv2 17adzj z5r9x 19vhgl priab y4q2w ph95z 15tzg2 18tf8c 180c5k xo7br 12wclo nxz90
tpe14 17lbqg 10a3rl xreyk xczt7 m2w3a 133f9i 11qqx2 ve2qt x6mi9 11mbgn 19wlts 125w6d v19n1 pd9ph zkvx6
zsatj yihkh 18eboh x38gg zjb5s tv7qd 1d5cwi xfyhm qgvdn 129dfo 1at842 13rqjx x4ehl 10fqg0 t406e w9w6y
ze22z sucsw 12pdmt zwbfe rp4hf x41vw 114zmt 11v2je 14cftc z92fj upxyc 119tgu 129g2k 12c2zt wlu76 14e68s
12e9yy 11m20y ydb2m 14ni36 y68ea xcpij 13czvo wd59q 110xq1 w8aew 15jrgt 154aoz 14k1t1 ykh3i q93hx 17a5t3
16bfb7 zbwps 11rque y5u22 uuq6a zuv8d 19qlff 16upnh 17xdn8 11xfgs unfxu xjp7w x86b1 15bv9z 14c9cr wevly
144wwb 1axyt9 1554xl zsq1l x1pto 1a5xxb 119m79 vznmk w6rz3 16x38v 18aw5g 11mn8x 12145k wixgd ocl19 smdql
10a0ij 17m1ij 13r42b 1aok51 yb5qf 104m8n t5iq7 wwpph tp6xj 164kfd 17eotr 112oga u9eok xd4m0 15vtpp zv89k
zob2t wryer q5q6e 11uklq zm1cp 10tmi7 v3hao 1068zm 134d6g t0jrv 125p2p w48r2 u3s4p sbjup 12v6w8 zfazx
14zetr shk7p rczl4 xs4x7 z9xzr 12q3el 12gv1f y4yno xq7y4 1129cm 1b4d8h 137jz2 nxrbw 16zq2w 1bcfsy 10dzgn
10yr9k y5c1e t181t 11fwlk wn2ng 1abeee ychc0 17cn5e 1a16bp x7sc5 u92xn 108msw 15dpps r1el1 quz7w sszrs
17qxot xiuxu xif8u yxkg9 172mhg 12rqp6 y4got vmbfw 1dd5oj 167ttj yntuu 150s2y zhf18 ytyqs wlfre za8ej
114n4m 130wqt 12vkpp zqvbv 13rsu7 14y6j8 1asv4o 1197j2 vesgo rjq8p 10jqtj vu02c 13rno4 100lnq tgfja 11m1wz
17wnif 1lkukc osuuk ra94g scpwb 12gpar 181n3m 1067me uaq99 y2yec uyjgd v0gcn xslo3 w4qmj sdc0c 10gccx
15qc7x 1105v1 1b9p8o 10yl2w 1182di 19pbo8 14g5fo yv4sa vou9s 1508jg qx2gl ugvte 12l1c8 130a3o zlkvv 164zyy
xnrcj 16jk4y 14o9r4 uga2a uhz67 wxouy qf5yj 10aprx sep36 1b9uqa 1690uh zt6rd 11sfs5 1620ow 13j8zs 126q67
s3714 xz5f7 rbi3u 179c8u 10csme 12hvn8 yfi5j zotgw w5tj6 18onbx 10421o rn2n9 12y0xn ttcax z1tce yf61n
ynk5z yzyre 11hfke xx4pd 1e27dl twzms 157dps z8hdt 125d9f 1a1w2q 13upxg r31f1 15dyxc 134iou wmxan 10aamt
ms6ac x4vi5 19dctd 170ih1 1a0w5l w9ogi 18x24f 16u5zo zvw2v qq2lr vzt5z 153a3z rigsh 11xy15 vqrjp yrxw4
13b3ff t9ilr uh1ie 1105k3 sbmv2 10tos9 12txn5 s7fbg zr43m z1syr 19j4ky 15h56n 165nko 11qcak 14921l 12syju
tguzl 14gfws 10twfe xtssb 1a0lc4 wem0g 15akkz 18l2vo 1383t1 z03en 15x452 12v2ty rnh1d vahfw z50kh 14xssj
1075fs 12qcx1 wr46o 1drzr4 wb1ln sk004 150lnu vvntc x6xz9 tjkkw zn0lb t4oer x5x2q 19d7gh qruqg um7qb
vbz2x 146m9h y63rn 1678up 16axwo 16yinf ovmsh 186eqd whs3i 14rjm2 rvdzz 14s01x 184z81 yv5dc t7pht qhcoz
18sw58 ygkdm xv14g yo0m7 yfazk xyd0r ojx92 105dc8 x79nl zsxzz 18vad2 16mjxu ut4ch 144e1n zi4lc 14gyg9
10eeq8 18di61 xuc2w w0oy8 v2ss5 14ddfn 14izvu rqom0 15ny2v 185krz pd297 11ftkb wvs35 tob0c rp0po q2bhx
17xqii 11ukid 146zhu t02uf wzqsm yrx22 17egct 17jeh7 10ksq3 u50gm z0hz7 zlzu2 12vyfp 10fmv9 xege5 uxj0l
16j27r ry3e4 t45t7 ucoui rn05k 15c92s 11mblx zbbum tyl71 tg6zi 11ogqa 15l9of 18fzht wtk4a rxvcs 1co040
10y7ib 11uyj5 uqym0 10gr1m 1d3sbl 155ftz 18jotd 12g3fa 17v8ur x5ffa zdrli wztg0 16hoyu 13sevz zmi36 12aq6y
12xz3n zdvnq y8yjn s8wyf w4v33 uqyqt 12ax19 10uot4 13yhb6 zyb84 149owd 1dvmz3 wcsc1 1dxq5k uw04u pt5mi
1akrdz sua0d vg1f7 vupon 184n6k 13yxv7 1121vg 136hlo 12i5q0 19h0a7 qn7vg w1i4p qs05j 14q9yv ruvmy xgyfs
t5k75 113yo4 u11gh jlodu r51zi vbg4g tl9ai xbn9x 14za9l pld9a uee4n tyt3j 13jlxj 1104g1 w4c9j pbboz
wvbvv 14vagt 15u1ls t7q3t 15t45i 11d1bx 14hfpx 120fpj pdmov ycdtx y5k9n uzm9l tr96y 105m8k oawu8 13gn7b
108kpf y75r5 19l5m7 17kq59 17im68 11zd6h 18xht0 ztzmf tktzo wckvw 10pbbn 18e4nj py4e0 15g7c0 14el6u 157me7
13jike unvae wq0js zhpkj y5l2r 11ji4v 11ssre 15r1e5 s17cq 16e89p 1658d7 zhcgz 151unp vi2uw 1cl6tt 1231q3
si7cs vniah yi703 vs3a2 uwca2 x5wmx y2ks3 z4jim ry45z 10weby 12sor6 weu72 wuyj0 14s7yb 14bznw 125q6m
rkhyb 19fhy0 v1788 v7jyj 10zpwg 10mesn vk7oh 13700g 167r3r xmc5j vvd6w urhuf w3785 x6ka4 11jsxd 185mrq
vdkma u0o6b 10c2h9 172egl 1a25ij v2374 15b317 xu2wb z7ksq vh6a1 u4qwk 122u1f 13dozl 1b8rth 10ljf1 14l921
19i0zw 18wzv5 wv91q pdpru 169gzw 149nd4 upu8d 102ef8 wwycp yfn1g lxk9f qml5g 15c80s w9uxe 141hb1 13abva
11nxfe 1a7c8p zwua0 xfzt1 rp0j1 wy62d ozlhb 1262qd zswsc 14zu6n 13tb54 15zz8g 1bj22j 19cvmm y7rie 160gdq
17jjhe yefzn xatvs 13dhxy svt2y pm7hm x7byh 18ec5v 186cpt z8xj1 12iwg1 zel5f zqdut wpkvp w70di 141ddo
1bnvo5 13nqtd 136weq 19qh5o txtnx 12z40e s0hly wmbev x4m4d 120bva 125ip2 14e2e1 10r8v9 1119vl yuw5v zfb14
suf4k 17sh4g txy1f 12zxak tdpms 16kmfz 1j2g4x yyiwy 15s8cz 13gc9s qg8md qzspv 18eduz 13x35c y3sdg 128omw
ueyub ozysf zrpwo v7kd6 vz2r4 kllq4 w75oo 15cuv3 w2lwp 17urq3 zz5wv yjtf3 yi9t0 y6fjq 14noqd qvm9k
rssr1 s41zm wft7e 13v74u xx1uc zlo54 13y4s5 1ao53c 162x8k 14c5oq 107fxw 1aal3h 19vip1 yrpr1 us82z n4lcx
16h16l 188puq 15rof8 13mwov whuq1 zcwuc 16p1tk v8i15 xdq9m 1140ks tlo8j 1420w5 1dhkdx 11vj1a rk9r2 xnehc
19y2cp 122qeh x7jwj 17nbtx w5bha qntak 17ifao 13t0z9 wz4sf zc1pt jo57m v8n3o 1dtc45 12k1x4 z3171 1asbgz
16lkzi za4nk 106pl1 11nhx5 1hv7h6 15wd04 19kqgb 15upwk v8c5i zcdq8 16ff21 1fg1dg u1i6d 12qgkh swtkf 119wlg
yajmu 12xj75 uyzad ykmmt 1alc4u ve2xa 14ifid 14dc10 125hjd x0rl0 124odv r0ou5 16i8j0 139jny 191odl wvkuc
14x3ve z1b8d 1a95m4 10j4bj 14w1kf vu1kr sr39r 1632x9 u6old 120vdu 14gy4h 11yaun 12x2h4 xyjhy 10t4s5 vkh49
ucaoi 11dxe0 152k5s sdbv5 13qp4r 12njlx s53pb 14jouv spnd8 10ecif vxbiu zca28 s6pf7 142ui1 wkr7k 1a8vyd
16i6y8 16s5k4 14j3uq uyr48 134uci zkxvu zlqns 15g0gz 10lkzw zrqkr 14hfci 14u9e4 zdied 15e8m8 zwdeo 1gnm5j
10tldq sqh2m saei5 1a5q8g x2o1z 11r904 14nyhw 11n8hv 10agkk 16joql 1acisp 137np2 qjk6w za77v rrevo wmq9o
w7htd swqj0 18yg8p 110oew zg2qw 10wjdt 1417tg 10cgv6 174bur r2655 124x3g vkf7x 19bnhi xc4do 13vifv yu1fo
re1y2 wf9e5 vvoxt xk20l ws3bu xjeuv yc60n svzmp wqc5u xrc19 12k4dn zq23b zg7a3 zsocq sx5gh y4lrt
xhcrs 14x467 x4guh qpxmy snznl zcsoy y1e1u 110mh7 1272nk lpfvc 15jil9 17s3vk s6d7c 102ui1 ykf81 189xn3
1fkbph x94ts u3d3c 144u5l rf13q 134py9 1al1nm 15dc43 1chnaw qiihn vquam 1248xy 15g3dr xohg5 10gmah 13qoy9
ton7z xpm1a tm7ve 12h3oi 15eg44 zhr84 zdlu2 y158u wypj0 tbwem yhd75 14syca tkyev sovpt 1cwal0 15jmww
18o9th tmiol snkdn 1gxgqz 131p99 w6g98 17jbg4 16kqu7 xyxml yebti yq8y1 vbhkg y3052 19pgqz y3czb 12cp4p
1at3kv 13vo59 za5i4 usf44 15csub uixyp ptzgr 11a6al 147exu s0fre xjaae 11g1h1 rs96v t8fki 1d1unq vzmtc
18y5vm 16p12b y3n9y vheul ypd78 gph35 wrvbp peoxi yjsrz 11l8vq 16myyk wokam 12o7az tlhpn yjpg5 xf6om
tdzd3 138g2n 15rwq3 z19jd 15clku 111qlz sgjgs 10q99r y18p6 wzrdn tc7py 1e918a xrlnl wh12n 138fht zaq5t
1351u7 zmlav 11sstl vsxtp w1jw6 zcd1o z87b0 v1jwq 196ion 17n4r5 z1fq0 11yi71 zl10z r88fn vnyqq 1bltsn
stpqi 1002rb 1ddeyz rww88 xzljt rbetx 12zjfu o2rbg t2ogr 17oqi9 1hzkkc vxrip tgxb3 z43zb 13lujf tune1
11jrrb 12wmqo qzrd0 10a8s5 12aqfz 149hxm wudzs wdfwn 12si4v xi8kn wzgnx vrrgm nwri2 110zrm 116732 115p57
122o6g yrvo0 185can tkw4z 16xavr t05ai 19p7yn 174wfk 10a9js s1lu3 13j0pn wsjjp 10ts0o 1gqvdn 110f56 t50kz
yzgf8 ry5rn 14m38g 13l3e3 wbaml 19k2lf 145ll1 10vv4w 12zbd0 yg5hu xtu4v 17c60s 13s30t 15zz6s urbhf 16bsrp
u0ikc 15h86r 14tnoa 1blake wb0ns pwpob z2zv8 u6p2b w459k 143ul1 17uolj zhmmr 12623m 10g5kz yqx49 190n94
zsh78 wn7w8 12wb3e 13abzj zxc19 tdjkz yzs9r 104bto z7pn2 15wsgu s6j4z 11jo4w 11ycdd 12mke4 144ymq 1aoonw
10la70 102j2t 153cxv prucz vbopv ujzx9 11bjfw z06ow y2vc5 ywtq1 ottnh 12bswi udlj9 svjhc tbo0y x796h
yiul6 12ixqn xfzqj tfg43 12uj09 xk7w2 107fvd zq3q9 p8m68 1b3m0i xjqba zbf5e zmkdr swutv tinqu xwo1o
vmrv0 14jz0x 14plj7 1ayr30 14peso zvl0x 11u012 v7b1q tl5hl 100h6d 13cqxp xqhhr wc8ey r31qn yb2ab o9hvc
14lmlp 182u27 103ka0 zz2ga zldxe qbyau 1bjm7x q4a3s 10ljbo 14wub6 t3z9z xljkm 1a6av3 1cggh0 12gdah vqa8c
1a34qd 1313iq vlwa1 vl7cy q9ciz rpk18 yij3s 15ag6v 11chrg uf9no 155gd5 x9bvl znzvj s3e3n 17rhlh suoob
u4ybq 11od6n wkljh 1b8nu7 18lh2z 17gvij xwkqd rny00 rxs6r xg08g 1bbcu3 14ohu4 11776m vmddy 145c09 m4ib6
sd56h zchpw 13te9l 1jn7bt 11y39t uhu32 xquac wufvj vihqe x8aq0 131bzz wr0qy qjou7 urnd5 sccep xbp8a
pek64 11vw7t 16jq0z 163sxh 1n5iby 17awvm 10xyl1 wjg9r 15lewb zsgv4 1225cw uo849 1530xx w52ox 1f6ek6 172bv3
xwk7e wm03q qwrpe 198aea vhyqe 19op7t xb9y5 188heq ud9lt ycv9i we96x wx19j 1d7idw wl8ta xylxx 18mbgo
12j7b3 14door rsigd 11e4ic nacrm ysl37 xnpd8 11rhyf w6afk nbvqx uxpcf 1bc741 r5eea 1946xq 11qr1w zyewe
127ral wqqan v0owc 138yu4 19broo 15madh xajv4 14puyt txj1b oa2tr vqm3d n3kyz s0gle 139ut8 yra91 zrqw5
1296o6 wqb6r 1902j4 w54ej rqavu 17bprn 12fszj w76as 1g9oot 17pt6k vcllj oc5n6 rpklx 102rwy 159l91 1b734m
timiz ws008 19pzj4 r814y zp5vu 10p179 12cgdw 100r3j rg5br 12risu 13jsw1 vqcfy 13kxaq rqrcm 10jr3x vrzyr
yvtlv xoitg p24l5 13dlfw v8vvq ss0u1 1fvyhr 15zmry 13b2ek sknc9 xzey2 qp3q6 12p5mg 117mm2 xil4n 160kgd
osaop wwds8 19jgt6 1avx8a 14aya4 17hy43 n4x7u 1303lw 11ngrc tbeci uh076 u9khd zgd6x v8dr0 wyp9x ye5tp
zjqaa 1808dk 15edra sgy5d 16nwef y5i3e ukh14 y4kqg 11s9i7 197t6c 1eaoix vnodi zibxn 10bkxw tiwwa ydpdd
zqtrj vdvl1 1et1i2 w9k09 15i26j 1398sr occxi w5gsd qye5u 14vh11 13gi6q wb0dy 14navr 162k37 wfxbq peo30
ykgaw vow5a 1a9wpx wnx1z 1472qi plwoy rlbov urmgc 111w1b s9cmu 19cjnx 15s7iq 10day4 17xefw zrumj zd482
11z9do 1d0akc 124goh 14y8u9 yeli9 13ekqr yjknd ypz7u ugfz1 113brx 15ff89 126wzo 16ldz7 nru8w 13m6gu vyr1y
1blyc5 1inqo2 ui6d6 17ez4s yv9yk 143rwh vz2sy 10t982 td3n9 otmlg 13qc4r v00d9 18s5ys 1204x3 11mk1z 10ddkh
11eo5t 1cvua5 15f10u 12z5ij yxo35 qzcyk 10i4mq 187si1 1evvss 175ndl xz2vj 1700sm 106tcm 123ch5 1gx1sm 1d6rh0
tooxg 14z4l3 14di00 1bi354 18sy6b 11ddpv 14ma8k 12u5ep 101cvf 10v76c uz1wl wzhzh 178be2 126ek7 11lll2 ykani
1625jz 14yoc0 1aptzg 172a3c z4lmx y5zza yduau w1x6v 10xtf8 zb3al yjxt7 x0yh6 18b630 rau7y yxhmh 163g11
y4dhv 176y33 zk3yr z0fwb vtxxa 19ehea ycvcv siysd zgqbl 14q4v0 wa0cy 109aq1 17xow9 15cowb 104keh v63rq
x3g3c wq3j2 wi86v 15twy8 14igdy uk7kv qg8jv 12mw2q 13pgoq 15g7fx 175gbh qoifu rnlzr 12dr28 108pgx 11vamp
1az95r sttcx x5l9b qkm4c 17dx3l w8i9f 11oy99 tg3jh 1ayeb5 10gg0k 126l9o 14f20y xmw9m q8zc5 ymc9u x8x70
17bo6z 163ka6 10dz2t 187jz8 19mrzh w5is1 uapba vzhf9 13fqxd 15dzvr u043r 100we6 1136mt 10adr6 1255q7 16z9xs
up06a tqyxa 17dgs0 y5bio 145v5q zb1ys 1ektln vecia we12s 132uyl tx8pa x253t 10vqj2 15vcns 13pr6c ow7sl
1b0uyy yz8l9 1650fa 1138wa 10lkzo 1af82e 14vnls 14u16u 155m0e mnjm2 10qbvj 11t4f2 ronn6 u67gr 15nfrf 16rsk5
s5nc2 14pxs6 znm2t 11wkuc 11atok 17i9dx 1ejkbv 13qi6u 15zj9f vkvd9 pp4db 12w5j0 16gwhd zruh1 qk0hr 13h1u5
vsuu2 x7ksb za1g6 13eohm rwgux vryop tk7fh 12vdbo 1584o1 vxrhx 110k9k 112155 neq3k 12wts1 164jdv vk37h
ym6kl 16ia7g xwfz1 ww18o zhgl5 1dpzbq 154r4x 196i2r x2z3t wsoum 15i636 120tva yot7h 10ljv4 16ni5h 19lqiz
zbwde zipq4 u6u4n 1bbmp7 wt9p0 zzy90 up7ky 10qbn6 156a6q z5xzv z69dr x6xi8 xdk7l 1607zz ztumb 10wkp8
zt91h 163fvd 16d1oi zv42b 11yl9y vfhow trgyw vwwfc nxdjr 11s7sc 10wjmy uosqm zx27x tqa9w 14e5vz 119ey9
15zgtd zbtc2 13bucg 110v91 xeiqx ypxxj 10ku5o 1ejc6b 14t7kq ys9ka 11saud 10wuxb xwl2b 11zki7 14j2v2 1bluth
1bn6pl zox9o xehd4 zs458 rjirh 14l65v uu6h3 seudk 14vd2w y4xkr 13acuu l8z8q plvja r3j1v osdx7 139jhh
13ppgk uqunf 12b3d2 11128o 16dapp 174m9x 112t5o 13rm5p 137eeq 134vwi z4efr w8ild vp1c7 10m0gl 11hb8h ta7hl
v8izl 10wmak wwjx8 wfwg9 whv3a t1o27 nl5of ryytz ic4vv 13kf2g 13603k wd1a9 xpkvu 10irji vac8z qhqxq
115cyi woiis 13q8j6 1bxpf4 r2alx 128urf vyqyz 12c5fh 10xcc1 1cwkch 10hzsx 16ohyj twr7g ngn64 x8pqf sgqrq
11a9ln x5znc rcb9y ut4gc xsjoj 11eq4i 12rm9i 16pq1d 15bjn5 ydvct w9fdm 14i29r saxie u0gop 12vl8s 1ga3az
10yb2y 18vfvc yseox x5eo9 sf62c 11xw0q win2o zakoo 101tt1 10hff1 wx8vg wjwx5 vg7ot spv9r 12wp91 wm238
152mcs 133trh 10b4hh vyyp7 yjupy 1b0anh w2cv2 y8otg 11eyy2 1amqp4 11e4mx x55v6 vzq36 16euxj 11lnlw 11i8ug
10da04 16l7fb z72ks 13d2gb 13l6u8 14ubcy 138mpn r8g6h x1cyh 10jf83 sl0pj 157j02 tp5p3 sxgix 15qlct wbxq8
zv7or 16tkrc 13gjle q1ozk m30fi qqryh 194esg yyitp 11vajg 127vfs 12usrl ts5yk 133to6 v79fm 17y5hq xvsc0
xa0lg 132d8z zc18o n9jah 13brft xo4mn 10w6lo 14ox69 ypzqa ql3jc rqsdu vw51h 13hau8 xicz7 zyrdy 13ygjt
yoe3d 1796w9 ywu3g reg7c zvxca 12jitz pdp8g 17eez1 16mci1 10pnu0 ydkga 1bck53 yrcnx vnsbf tpslo 11mikq
s8ic7 upno5 11anue vyjqp z8umj wh1n1 rjqdl ulo6h ym85z 16hu1z wtuf6 195urj v4niy 10f8y7 123949 vkol5
ymygm 1aqr6m 1an5w0 10k73y yyrnl u1osd 12u9tv 14pai7 yeq13 13a5qg xbdkj oqfvu ybnth 110z5c x1rzo 1ey79a
xbe0g 123wqz um8og teojc xuaxi tijbi vp235 qyqfr 12kvnb x9rs3 tnf23 14yt10 z1zjs yimf2 11c9yb 12gk5s
112v3d 14gr3g 15t5rp xx08x 1dat3g y0h00 1gye4s u88ez wdeeu 10zdn3 sdnm6 19wuiv uqphh 12rvcv 1560hn rm57s
sy7ik srh92 177giv zh91z ig62j xm8hy 195r9m 155cch 11ib1u y133a 12trd1 10ds9d yed2c 11v2e1 1de6su ynzui
osf10 u49di 103xoe 142kmh w34ay rpejj 19dp69 sbhea 1677sr 1g515n 1a1e5l 174oqf 12c2sk 140xbo pr398 zyjun
161wkj oj0xj 16anar w5f4v 12sy6s 10k8ub 106l28 19cewr 10svm4 urdn6 xamtd pi13y 1799c5 10upfn vqzfn 14te4g
s9ahw x5m0v 12ed13 17q6mx 1620gx 12wz9f zjyvl u1to8 12om8u 18vfl3 yqqsn 10b33x 10ycnk 1b5p0f 12seul qnlhq
11mmj7 szufb 10c4si tfh3y 16z0ww vy6t4 128ugm 13druk 14bulq uj5kj mqcb8 p9n2b sq1f9 qttwg yww9z 13r47b
pmn3b yuwft ubdfb 101aso 18oswc x3wxo 13fuyn 14ntcm 17za53 wk6vf xtbpd x3s52 rjort 13e5ug 13uh9s 11nu7k
yy1sh 12g1u8 13dm1d 1afrk7 zksrc ymkhv yuabc zez3h 1958d8 utbxc 1416j7 11bnvd 10yqa1 13enhg tjx7x 11drdj
1houak 105tbu og5op qxulx xzez2 ydep7 10r4v9 10or2y yf2op rl3fr xh2pw 12jhwl 11lglt 17y049 1g7eky wjmgr
yvysk xsnra r9ki5 11tyhe 17jfxv r5u8y 1dh5oh zpk1o yrour 104l18 183tp7 16reiz 16clio xhxyp th9nz 1bgqru
10sq9q x8uth 12eupo ze0j0 xvwtd wjjas 128u9m 11tcbb vfq1e v6m9g z1ifp 13ua5f 12aysy 10xrlt 1avgtg utkda
z2xfd 105fcd 165cie 1drisz 150cqu 12lngx ylywv yugkn 13kh2s zvl4s 17ad2v jjcdl xtr0m or7bm 19ypyd 10am77
14pwz4 1ap608 lgvu3 10e2rd x5bfl 18k0iy v7bxb 142wxb 14oqlj xn5so sbkhk xklz5 rvb5w 12fl71 xcxif pawx6
zvfkb 18opvi 11em5t 1a3zxn 12rwoe 136ks3 1apbeo 14fw44 11bkgg 119wu7 16hcc9 172tuy 15hefc udg38 115w8m 15059z
r94qy 12jss1 133bln z4cdw 179wec v26kz vabzs 17v74l 1228ym wzx8o 14w37l xyx10 ypnoi sbt0z 16ggkn 1bao7u
ttnmv 1299mv ux7ax uowmq nbbme yxg6l 14sf4d sv40d 116bbq 13lp14 10emdx vuwpw xisxm 18jpct o31pa 14exbv
vg3ga 10v8og 1fbmyv 13dpcf vnm81 y0hc4 wwi4f 1el1ol z3wzd 1300n9 y4xun 12ihc8 vc65l ufyuw wjn8n trlvj
ul9dw 18xwlf rpwqy x4rmx v0rr4 110jii zvdot 10xoxl ywr1c 12rjgv zrdh6 z0ffu 16j18b sfgpl x2qvv 19nkqh
15yr98 1axmt4 qbfi3 115qwe svd6i zta2q tt1yi xyj1z 155b80 138qw1 z3q6e pxlud 101ohe tiyka 13tlq5 1ct9of
x5q7y wa9ez 193ur9 19u7m5 12uf79 119h5z 12r911 ubd43 1h8rd1 11xkr0 yup6n 123iml w004n 17x2e5 1ae793 qt0d0
vuol2 14v9ts u2i3i 14risw p744l 1515gn 13nu7i 17e8qd ypw3w 11dp55 13e38v 13wpb3 zwe8p u69bv s7vps q4ofk
101ghh 117su1 ypsfb tyh94 x5o6c wk6o5 156y7b 13vgju ygtub xktlz 12z0pp 11ijbs 13myqs xugtw xv454 yi0cv
17ax0a 149k8i ycztu 13nrzx oziab 103isd y0ot5 wbj7a 11q60b y6xgc z90f4 14368g 18ipx2 z1e7m 11tu82 yfn7j
z3wpd 12udcs 153ina 1101kw y8995 11zx1b zfcja x0osc 1892xv ymd5f yosyc 129q4m xgsub 12mxvh rbfqn 17uodn
14qt8c 10xz20 135898 12ihe5 wrhye 1ate9a 10v5zc 11muuv 13rf91 15pkj0 tralk ufae4 10k58n tko6w wvnw6 138mfi
xadpv 1763y7 s5u34 xkpxc zb8u9 11x54a 10y2mx pyxo7 118a84 zfv45 wtrho 15i2uc 134gvk 11w03g u9cvn 11u3mx
105wbu 12dxfq qd10k 16coln w66lh xjlo2 14udaj zesyk uynx3 13r6nq xkpw7 x2euu u04s0 12x88k xj6jj wktn4
z5m9n 11f731 t0p4z 15huj8 uxc47 13qc8h zmc2e 161o7w smz6o 10b677 ruryx 1250lg u5pru 12jtx0 1bsneh 18jyv0
11kdai xvy2t tj2mq z5m3f nwqeb vd19o ty54f vy2mr 113t45 1afrnq wxkwq wz2uc wjsh1 14d5u0 13az9j 14b49p
17dib1 wi25b 10t02h 17m50e 1496pq r9tiz 14g1t4 xughj vbi40 wutvc vmxz1 pvo7w gys8v 11e4u3 15xcb8 10p2eg
103ece v9gxl w5h2c 11lmyx st8gi zjrwa zgn0x 14tln6 17fg2n 11bl4c 10unyl zedkz 112qkk ssuug xiobi woc7i
ysmpl 10gha3 11evkj 11wrr7 s71er 10270s 13jdpi sekpk 11fvlg wwtkv t3gg5 13tgzn 11wi4p p7tex 1ddgr3 1c45oc
102zhk ppc61 s8ruy vu68d 11auss vq2r3 13q5ph 1313ni 14g071 1ekfv2 t6xu5 10oqzx 1dg1mp 10xqyz 16jv8d pg9qs
16qgmk xynw6 16eluv z6arw ws36f 12y5d0 18jjh8 11em0e xvsvc 14fhph 14b4u0 16g2a8 xg546 109p5m p5udy wzjbj
1egjwc 14wqkb zh64c 13301t 15sz50 18r9iv mo8qp 18vzns 13ofp4 wmjy7 pl3nf xoavy 171sbe wcncd 10fe0d 140v6q
yrbb4 rumqq zdkxs vmbtl pupij 19y2gd t4qc1 s1z20 q0lya yvz81 12bfmp zyksq 10e172 140gpc 18hb6p 16kwg2
111era ul6ea 15ha7b vruua 14cw7p xdy44 st2g1 zu4k9 12lhqp 15bap5 s33po wp72t 10b6nb 10oquk zg5gy wkaak
vpodg ykz0j xbewd 12r1w4 143h6g ws7j0 12dokw 107ec6 17d2ei 1ezff0 zfs9x 136jyn tvgwm 18qpn1 120q3s 11vquw
xdt3v 10bekv 17wb82 y8lpb zo95i 10ropl zkpju 14u41u x7hsn yppd0 141tem sktdj 1gg8c1 1anvtg xzu9j vbji4
15hofr zh1i7 19arm9 17k1qh 18tljl pnpnr t9f1l 15qn9g xydn0 wui6d uo7nr zvxym 125kul z4dbg shhtn 1365e2
vvhrz 12t8zh ouwvq x028k tzsxj qr6p3 164hgt tyo6k 12iobg wv4jc mrv36 utx55 yjkiq w1ury r6m71 121z49
13x8wr y6bf5 15c6lo 18jeha vit03 13c5ir z97fx wurb9 15jm1o ol0b3 18wm52 sv5b0 x3zb7 x6k73 tueyh 1ac7ev
kssnn 12nozu 10rxh3 w7t9p vx1jz twfqj 11r59t 1ab4qt usytl 124ecn n9cdn sxu2g 13hftn 11pe6m tjvo4 13ronl
1irgit zig3h 1ayxxs xyr9v 14ykka yhrfr vmitx sa8dg 15sqih z7b5g 13tqwl 1b9wc9 ytn13 snuaf 142vnm onfk3
135fsn 119697 rhtdy ty2q7 qkwsi z9ldr 137am6 s8hkx u7s64 1065cj 10n3oz yqucf z2q47 xjzuy vxstx 1104sd
1dxpql ujvon 10ieoy yk3bc wuf5f 11a0ci 131gmh ygx1o wk86k w5oyg 17g32n ui5lc tzqjq tod1p s690k 18drjd
16605z wcth9 15trqn 17kyzn 17cz9o 16tqpt x0p6r 1bgdmf toh8k q5bd8 vz84q 146wg6 w1vdr ozvi8 vmlqc zyi57
13vu08 xigb8 s7yrx 142t8v 15wy2h suonq 15o2a7 1b2a6g 142ble v2swz rn9ws 16hodh 141c9m 1bgi94 w4447 xed30
utjk0 xmf8j 108p2h z3gmo 12cuza nn54v y68ux 1c15gj y2193 trw02 1a85ec rcnuf y381n ssgl7 s2anh xllyf
1896fr 17net4 xgivd 15qyyj tm75b sywxi 1c2npi 1dsa11 10jp0d ta08j v8x18 wa83k r1dex 1jrfbj 15mbmv n6nvg
11aicx q06hl u8lvv 1092y0 12ff9w 118qs9 14a1km 12dfvs 143myt vyixd z36la 1acpyi 12q5f9 tuwha zbqnm 11zceb
zsbnp ur11p xnp0v 153ll4 16lfdp 11t165 13yjg5 u93lm x9gmy 115k55 15ikwz 11jd55 1527oe x1bai 13vv12 12mfwp
xoa0f yl35i 18fs6m 10k5px 1875js 1297gr zy1zz 17idcb 16qv4o 11e8sy tqgaq 151ag8 17to0r 13wh1g 134yxh zz5mo
15znb2 1617w4 1d8xlk 1lf09r 10qt7v y2vop tiznb 19kqr0 u1ivh peijo w9weq xeh3b lz5fd v7kve wdxts 19ogo7
r6mue ve2os 1gta3v rrfwy 1cls8l 169cyd vxzgf 16rprz 134idc t46yp 10wvgh umst6 15z9xw 158zul vm3em 18cqsr
sbyy3 w0dc3 17xn23 1723b0 rrrpi 14gzfq xar4r w8o2a tzygt 12cpym 10y5mm 17z2jz 153lto 17d50d vg89i 15gqlv
tk7xa 12cimk 12me1m 14zieo 17p14u qgfan 14ehid uijkc zbl1k 17mcdh 17qlil ylmr6 11d4f7 wkj4l 1df0m0 qz76n
xvojp 126uqk wep6w 13cp4h 136jkm 17rr0l lxo0d t2zux w93qv p2cmh ruypk xx5tq 10erua 10jm4q 1allnj 1c9rsl
10dle6 10whs3 1b7q50 12pvep zjh3v u4wmi r6fo6 o6grb 16vcwt 18jgq7 18oyih 19358x pns6o 12msfe yjgm0 znbm9
14jqw5 vdra6 zt23e ougpg 1a93v9 uuqsp 1a3fqh v7hgq 12btpg ublhz xtx4e 1duklb z1zl3 yn0rf 1076y3 10iv16
1ewncl r1uiw 15dv6q 12ecv7 zt7fj oqn82 13fbf4 zschr 11cdmo 1d9bkk 11dra1 126m56 l1a0r zjhgi ycqle 121n4h
qpu3z p8aya yduva 1bwwlp 1534ct 12txqj zufhd 142s51 1amo0z 18it3r 14467x 192bf1 rvf5f utafj p5xvg zysg5
vg5mc pyqo7 xbegg wkua7 xuowg 1f6zko 10rv2o zp2vg n3y3u 140sja 148p01 11ytq7 15j2ep 151yuc v7wen ztsrx
190vmh q2ra7 14citq 13f95o 11fe99 1fi6nz 1bv232 s3bt5 17jj1k 142n42 178phm 154fub 10buxu 149g58 qhzub vqrvw
xc0n2 tth5g snt9w 1aas09 1ldbrm x23hu wfrjn 1epph4 s1jl7 xe50f u6gs7 orlhd zjyeq 13c5x7 14esej 10w4uc
196yzl 10tgni wkmo1 17szfp 11ikr9 10f34t ysvb2 zti18 u5bct yyzyn 13gv4l xh922 zdl27 wu2vi 10puks 10howi
14w5lc y95sj 14hc71 13s2hh 10qbwg 178krj tys00 1a48a0 125lf5 yjw49 s4eiy 11s9v3 183aaw sdh92 tvmtg xxezq
twfih qxcs8 163474 wdbwp xpdpc 10vzid 15aog1 te0la ra728 vfc3r z3mxk wmlik zdv59 15gqvc 12pf7t 1aln2c
wn3k4 yxfcn 15fvl8 12lu08 s9kdb 18wixc 11kh4p 12wabb 10epuz 12ua7g vmke8 17tap5 13gl2y qnina pbtyk yw8tm
143h0t pxgk4 15vht9 11kk6q vfpcq zs19n x9kc7 13hsiy y0trf zyskk zjv7x 128xm3 104wn6 tgb78 w87p2 120alm
wzywl 1as2ml 12wjbn z6s9s twt29 12weqy xphmq woty3 104edk zepbs 17pvzd 15if3q 115pff xkq97 y0k1p 129kpb
ync3b zzs9b 113cxj 100cm1 zwong vfmqs z79m3 xj4ml 15fqzd 184fco yuvvr ympkk xhw5z 16nqep 15wt5i 121f55
v618v 10916c nexuk 13qfi9 14awr4 ylpd9 xf4zu tqsla 1ho3sn 121vd0 189422 qhnzp ussev vuu6n 1kircb sg5f0
rcc16 q8lj8 z0axj 13je8q um7s2 ov67x 18nzkh y7vim 10gqxu 11hs0f 15kk3u 12pfyx 10lif1 vz6ci z0f2b 119uug
ys3nk 144pmn 10w1xm 151z7p xafr6 toehx vrqxc xpv9s 1c8v94 14h5s6 xgz42 1ag1a6 12h916 qbe8b 12qx6u zez9o
uri71 yo3q1 1ejgmu 158u2r 10zu64 xahti 11plmy wpd6e vg5dj xnn6j yxp9m zk337 11fm8w 1903av r2nzc 16a7dh
wby6w 12thzx gz1ws 12wu6t yb97j xolu3 w41oh z3tii umpvh sm43e 11hm7p 12lr9b uqw0s 10caa9 wjyyr q2kaa
12fs3s 148393 1bn0zu 1226co 19lkw0 zevvy sv3as wpztq peiv3 rz0a6 13da3r u8iw9 14e63a 1avnja qfaw1 szkjc
th1er 15nvur 10ldgd 14haxi 159vo4 11q86c y7d4l rgb1d yoamv 16eg90 1cwzbp 19f3v4 14uowl 15c4d2 pvfub se0zz
1balz0 10wnmf yk3w9 wmet1 w2rte 15f0ft ty5lw vbich xdv7j 11hcko zc6qf tvok2 wqm1b sxhha t9jra tzc69
123fnk 17xvrp xweh3 xeipv qpj4r 11gof5 twqgy y2hlp z8wbd 10ocnv yq6t5 q9q0g 18em26 zzofi 1201z5 179k6t
1564bz x1eye z89le wzir3 19e8yk zk15s 1e1zro 11wkx6 swwy0 1175i3 16wie8 10h01y wkfn7 y68pe qr2i8 v5xyr
q41c8 vu3hj 155kfv yb4yo 10u34f sblk5 12n21q 113949 169z1f 12f7dk 10wofl udsh9 urxzy xoif6 x8vkx 11rcb1
12euvs vyhrr xgy0b upx82 lun3m weuoj utiod 12cfuq 1338rx 10hkwe 10kxqr w2kmq 18e5ch sphwt qvepr zb8m5
yc3nz 1223mb zen12 mh2nv 19rf59 14c0i0 u9mus ytpcp xxpvf ow1bn svg48 10addm 124iu3 oz5ep zcs2s 10js72
143vhi t6i7a 13gw41 13ka3e 153ow7 1bd8yl ringb 119bpf 13qxyj s3blu 1472sy 14glyv 1ara9i 16cvrc 17ieog tmvqi
uzc3d 1huwe7 12jqyl y82dw 1dtgar lq4w2 wtiji 15abz1 13aysa vv1dg vtj3w xf52y x2n2l 13d00k vc2ms z2f6d
pz830 12r3t4 xn091 1a2src 1a4ehs zigo6 odqlg 1atp12 10kzhm yah7a xxrnk 11k7t2 t862r 1510fm qwvh7 12djie
z59sd 11sea0 zfvzf 14i6vj yi1yp 16z22b zmxfn sihue ww3j9 11qv2j 15y56f 13fs3r x9aip 1b4hv4 wk01n t6qf9
wcg6j 11nvre tr8hn twm2z uwggt 14vkl2 v3cj5 15rznp 18lbiu 1ggx8m x2pyd 14pi6d 132pp8 1b2p3a tcvyq qd31b
vyz4r 18v33s racgo yq7dy 1f2qa8 up0x3 120vtz zahwp 1eq7v1 101zhh wtndb yajrv zm2qu 12b1ac 13gzew 15eqdg
1ansam ztcea x184e 14b27h 1cfuw3 z929q 17tgo8 x1zr9 yq4ns q7bup 10rw6w z9h0t rstl7 xq993 u7tpq u2vqy
tpcm3 xpc8r s2te6 poqva 16xm5s wov8a v0syp t11wz 115i87 18eyeq 19r8hd 15g68r ugvk4 15k8ua tbs8m uq988
160oju ua8us 10iqzq vohsg 13oke0 okqif 19xz8f 13m9h7 rude1 12rt27 wq4oj u25k1 rzt4i 1277rt 12fjv9 1hcm0v
vvn18 yu618 115613 shtqo sg30j 115783 11f9lo 11oam9 10sg1m 18fuoi 14sa4u 14p00n 13cjec 18lbmi xlq9a 11tnm7
124pvv pvio9 oddwm 16yo92 19zdwo 109iuc yfcaz 1cosu0 11opwr 11dvm4 y5r3m 17404g 12tfm0 1b8tzz vd20x 112dct
zbcky tymwd rz0gn vwrc0 n871f 131ogz 1fuzwe y0m6t wu2rd wmrr2 ykwjo vuvnc 11nbei 10eh2j 1euwts unzhs
1191ef 12t8p3 11m2h3 uw3ro t5ugt 17lyat 12nyjd wht0j qpzj2 1cwnab 147ayo 1ej420 17sj5a t86o0 14kuj1 vtyj6
1bg68z 15pysm 17kkee 110yjz 132lcb wn6k5 zf789 xnjpk 105nzt xqaxf zf1tv zcm38 qzrj2 12c26k w5qpg 160kc5
17uo7g vybnq rt14i 12iagp q95ka 1540q3 12ziwh 10ksb2 znuow zt1w9 kxavb 153ttu 14xp2u z8805 y4n10 sudfz
12dv7d rzywe 123566 112fe1 17gd3u 10gcq0 18g74r 12qna5 pruar zlsgr 17v8je 10to1r 1c52o0 18qu1l uppxf wqf0s
111q6h w7wz5 t8hx5 su1v0 uk5yd 1dr0ku kgz2i 16hv9o 16jpeq 148vmy tk9qd 1382i7 vqveo z8kp1 119ppo 11475z
18anun slabp v3zwu 12prjn 1dj6nz ohmrg tk5xw p1her 14mqyb zfrvs 11omu9 1a347e 114yz7 11ijog 11s1yu po1g9
u7r6k yrz4y 1c4iv7 wf3qm 13d6zz tvpkh uecox r6d8z uoawn xjk7s picvn 14fefn yf6n9 xdep0 10hihe sn4p5
rpvyz s95re okd3m yq2g3 xg68g r3kbq 167vvc whdeg s649q yx1tf x7f88 y624d 13abgs 18q5ve t2lqt 1dlvsb
1av56i 19p2os 153zr2 z93e9 vph56 19trib 1b3prz 18046j 1245ne tgyy7 vmr8i 1bfryo 170ohk zqjfr x01x6 yfx90
155om4 kikg8 16lp8p uerez w6zau 18zhp7 ww25s 192t8q 1hrjdz 15cq5t 1d7m5t xbvos stld7 ywq0b y7wqv xsb0b
11dwdm 11qzno w4sts 1er75s vytmd 17ykbt sm3oq v5m0y rhcgd x3qeh 16x9mc 11jyjh 156vrs zcek3 xk2n0 vs7ww
vqilq wfu2h 10tgto xk1mf 15o8n2 10aw1a q277a 13xqfd 194suc 12klt2 n2x8o tzh5l 135z3z 11naac vb7r5 14xb7a
xyzd8 tr75f ztoe8 sxhze wd7kb 16dp2n zvj3u xkq72 rs1xl 15942h 10c2gy yuoar 12u4om ux0f7 191cjx 10su4h
15j5vr nuude vcf28 149p2k vleim z8m7o sol12 yljxe 16ntah yjpyk 163x7v rodew y61yf shl6t 160wax 19u586
wu2dj 10q5yr 13zko1 wvn2n sx1uq 18u2mm 100ryy wxo20 105qh0 16q99y uet8g x4ogl 13je1g r21wk 10yni5 153j88
xe2iq 152qu8 vxp3w sv8tm 1bbv9n 16uz2j 1akrb5 102vcl 137mpu 108qqk 10dbk0 t9st8 wi1iz wb3a5 124sac 12yr5q
15fg4z w2phk 12ku32 18e9tf x2nwk wv2b6 vdu29 wfebf padpd vf2dl 11arfw w2u5y x9uxc zq4ld u2c11 1aznqi
14uito 12ils8 ok0zw 13rfva y9j53 t31sx 12chop 16udyf o3clh n8bs3 14afmu 11mqxc 16gvkb t2gas 1720wt t7mmn
19p332 165lts t6g15 pfto9 1azqvd ssekv s3gsc sh7js zjp9z 12ixr3 105h0e yjuos 10gj8e pvd9u uq0es s577u
x4ql5 x3lc5 x52pm w9raf 116c6a 11pnfs 138p1i 13471p xtmj5 v8q8l 10wvax xo3li zct87 1a5piy 144ame wkspy
10mjiw wk781 11ckl0 yfyyd 17h4bo zt13x 116m2p v9lle xu1v5 17qcya x7vh4 1fvswh rq5pa 14lu79 119i99 15s6le
1ag4sc p6n8e w2ivq zu0l9 zp1ev 10r098 12vlo6 zzlks 148353 13r2mm v6jb2 1emdfx zpixw sn84q 19rbal 12wc1a
15u5sg y9re1 15z60e vd80c tk1wn z57r0 17e9oy 11tbv5 zl03p xamq0 124lct 12w8vz qaul4 12nlbo zpwz2 zrpn6
u74ku 105tja 1gku4a 13ncyw 189nto vyfyj 12j6ky 13y1zv yrql2 12swmd wu4ne zdqw2 vn15o rwx5r 12wlvv 17l6re
11iblv x5g0a wbxc9 16qhin s49t1 uce4l w3ya5 11y51c 133iq3 1288ai vqkqn 1h0dtd 14sa1f y252m xgs0h yuqkv
r7769 vy1ov ve25x td2s5 v7igw zgbi1 xklf6 z2usc 13mt1j 11dif4 u6355 s21fe vrz6q uvv7t ysex8 10r0w4
tu9c6 xh641 1260vr vff03 xkibt se4lh yefqn wd55j 150hwl ujnh7 zoovs 1eqqxm yb393 u7tt4 15r8pb x1yok
14d0x8 yonfp vdmaq 13wfon xcgu4 tiji2 182hdk vdg94 11jxw4 v4jy3 1a5xjd 109944 z1t8h 10hzp0 z1gte y1o2p
13hqrs 11mvdp 11xrbg 14v8tg yzjwa 13m5cr vipo0 x6x5h 13bwp2 152wg5 zkqcx 10a0es xyok8 y8u1g x5fwc 19lzc8
y623l zw3j2 11qn5u w9yvz uv0v4 yi1m1 tqak1 qvavf yqnn3 16pzg9 13a1u1 1cdwfh u7hdl 15bvxc 14nzj6 rx3d2
vkkzz zrksb 11lp8t 10nt15 yervg 12bsbu 17s5lg usv06 1634a6 10o9eb zs4jt 166v2i onlhe 138t1m 18333k 1b2hj3
13wapp 14zq33 11nwi1 tlo7n 14aupp 18o2bd smuxr 1cdezv wbrg6 1332fy tul86 yxlu7 13hvhs 106tsr 187xli vzqdk
10e9yg v5kn2 13ep1b z40bp uywcz 164uu3 vp3rw 12g8iz 162h54 txv9o 17t22i ybyce 11k38i 16uic3 uww7o 144wyf
129xdk w6jhe 19ns33 15wlfr 13az7j 16jbkj ylk3l 141kho 17rypa 16lhbf 13xlj6 107ebn 11p9df 10rov0 r7360 1266nr
```

---

## Appendix E.3: Standalone External Evidence-Analysis & Ledger Verification Script (`agg_v19.py`, Uncharged External Analysis)

**Accounting scope:** This standalone verification script is **NOT** part of the charged attack or its offline preprocessing — ZERO constants of `r39joint_k8_f9syn_k4.py` (`K4_BW = 17 << 69`, `EV_MAX`, `GB_E`) are derived by this script or by the four external validation panels (`HOLD 1024`, `EN 8192 x 16`, `equal-G 8-FIB`, `mate-1536`). Run `python3 agg_v19.py proof.md` to verify all four attached block SHA-256 digests, check the analytical success-probability inequalities `K4_BW >= BW_REQ` and `GB_E[b] >= HB_E[b] + EV_MAX[b]` (`b = 0..24`), and verify every exact integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes all 37 Bonferroni bounds,Theorem 4.1 25x18 matrix,and every ledger integer from proof.md!
import re,sys,math,hashlib
from decimal import Decimal as D,getcontext,ROUND_CEILING,ROUND_FLOOR
from fractions import Fraction as F
getcontext().prec = 100
txt = open(sys.argv[1]).read()
def block(tag,want_sha):
    m = re.search(rf"```text {tag}\n(.*?)```",txt,re.S)
    assert m,f"missing block {tag}"
    raw = m.group(1)
    assert hashlib.sha256(raw.encode("utf-8")).hexdigest() == want_sha,f"sha mismatch {tag}"
    return raw
def _ibeta_cf(a,b,x):
    qab,qap,qam = a + b,a + 1.0,a - 1.0
    c = 1.0; d = 1.0 - qab * x / qap
    d = 1e-30 if abs(d) < 1e-30 else d; d = 1.0 / d; h = d
    for m in range(1,300):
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
def ibeta(a,b,x):
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0): return bt * _ibeta_cf(a,b,x) / a
    return 1.0 - bt * _ibeta_cf(b,a,1.0 - x) / b
def tq_bonf37(df):
    lo,hi = 2.0,12.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df,0.5,df / (df + mid * mid)) > 1.0 / 1850.0: lo = mid
        else: hi = mid
    return D(str(hi))
ln2a = D(7400).ln()
EV_MAX = [1256,64184,63853,467,176633,513691,212992,171529,133123,67907,336732,128820,1083,61132,80040,7038,4388,1761,45641,1738,427,515,44,65961,99563]
EV_SEL_CAP = [2000,100000,100000,2000,300000,800000,600000,400000,400000,200000,600000,300000,50000,200000,200000,50000,50000,2000,100000,20000,20000,50000,500,300000,300000]
CAPS = [74,61,48,154,32,63,125,314,1163,256,1274,511,1021,768,1526,6144,1532,67133]
V_init = [34748,34752,17452,83,355,23,78,0,0,1152,0,256,0,161,0,0,17582,0]
V_cs = [0,1,0,26,24,6,26,1,0,3,0,1,0,0,0,0,8,0]
CAP_V = [0,0,0,25,24,2,25,0,0,0,0,0,0,0,0,0,2,0]
Vs = [[105,100,77,41,57,6,31,0,3,0,0,0,0,0,0,16,35,1],[0,1,0,2,3,6,1,1,0,1126,0,1,0,0,0,0,9,0],[4,5,3,2,4,7,0,0,0,1174,0,9,0,0,0,0,18,0],[1536,1538,896,76,72,15,75,0,0,0,0,0,0,0,0,0,657,0],[0,0,0,1,0,2,1,0,0,84,0,0,0,0,0,0,3,0],[5,5,5,2,7,0,2,2,2,16,2,5,0,6,1,0,6,0],[0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,1,0],[23,15,13,2,8,2,0,1,0,6,0,3,0,6,2,0,7,0],[2,2,2,1,0,0,0,0,0,2,0,0,0,3,1,0,0,0],[1,1,1,1,0,0,7,0,0,10,0,0,0,3,0,0,7,0],[1,1,1,1,1,0,0,0,1,4,0,1,0,3,0,0,1,0],[0,0,0,1,0,1,0,0,0,66,0,0,0,0,0,0,1,0],[4,4,4,2,1,0,1,0,1,2,0,1,1,3,1,0,3,0],[0,0,0,26,24,4,25,0,0,55,0,0,0,0,0,0,4,0],[2,1,1,7,40,4,0,0,2,7,0,3,0,6,0,0,7,0],[1,1,1,35,38,7,25,0,0,1,0,0,0,0,0,1,7,0],[6,6,5,1,4,1,0,0,0,3,0,1,0,0,0,3,2,0],[2866,2738,2554,243,63,32,50,0,0,35490,0,130,0,772,0,0,346,0],[0,0,0,0,0,1,0,0,0,46,0,1,0,0,0,0,2,0],[44,37,4,30,52,31,25,0,16,52,0,4,0,0,0,0,68,0],[52,62,11,69,146,42,25,0,32,1,0,0,0,0,1,32,93,0],[295,208,178,107,140,6,25,0,0,0,0,0,0,0,0,0,36,0],[214,213,184,42,28,11,25,0,0,96,48,0,54,0,0,48,94,2],[0,0,0,1,0,0,0,0,0,2,0,2,0,0,0,0,2,0],[0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,1,0]]
# 1. Held-out 1,024 windows (25 events,base-36 integers) -> Clopper-Pearson R_LB + 25 Maurer-Pontil EB MU_E
h_raw = block("holdout-1024-25e","e1a93e83445121a7846b9185b57a41148ce3492f60e79656f46862df49e82777")
h_rows = [[int(x,36) for x in tok.split(",")] for tok in h_raw.split()]
assert len(h_rows) == 1024 and all(len(r) == 25 for r in h_rows)
assert all(0 <= r[b] <= EV_MAX[b] for r in h_rows for b in range(25))
R_lb = (((D(1) / D(3700)) ** (D(1) / D(1024))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU_E = []
for b in range(25):
    xs = [D(r[b]) for r in h_rows]
    mc = sum(xs) / D(1024); vc = sum((x - mc)**2 for x in xs) / D(1023)
    eb = mc + (D(2) * vc * ln2a / D(1024)).sqrt() + D(7) * D(EV_MAX[b]) * ln2a / (D(3) * D(1023))
    MU_E.append(int(eb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99200857" and MU_E == [164,54436,49835,361,146501,432125,176939,138793,117323,53081,276991,102775,532,49788,65192,5024,2430,1572,40799,1432,302,287,4,52393,79627]
# 2. Independent 8,192 windows x 16 claws = 131,072 claws (base-36 sums) -> Maurer-Pontil EB EN_LB
M_EN = 102942520
e_raw = block("en-8192x16","3b462f0262c8ba94100c21ddc072eec34f1af2a9919ac96c8ecc6cb82daf8d13")
e_vals = [int(tok,36) for tok in e_raw.split()]
assert len(e_vals) == 8192
we = [D(v) / D(16) for v in e_vals]
assert all(D(0) <= x <= D(M_EN) for x in we)
me = sum(we) / D(8192); ve = sum((x - me)**2 for x in we) / D(8191)
EN_LB = ((me - (D(2) * ve * ln2a / D(8192)).sqrt() - D(7) * D(M_EN) * ln2a / (D(3) * D(8191))) * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
assert str(EN_LB) == "3511173.68"
# 3. 8,192-w (8 FIBs x 1,024 w) exact entry-level equal-G panel -> 8 Student-t UCBs
q_raw = block("equal-g-8fib","914e8b6f0326e0cff13f432c90d9a51529278dc7309d511f81b5abfeb7f9a57b")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 8 and all(int(r[5]) == 1024 for r in q_rows)
t1023 = tq_bonf37(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.024907"
# 4. 1,536-run entry-weighted 4-carrier disjoint SMC tail -> Student-t LCB (df=1535) + Clopper-Pearson EPS_KEY
m_raw = block("mate-1536-v19","b98c69ebea265cb53e7f0ffcc4ccebd11ab783383400ad43e8dc29a3baf7cb46")
m_toks = [tok.split(",") for tok in m_raw.split()]
assert len(m_toks) == 1536
tot_xc = sum(int(t[4]) for t in m_toks)
tot_xa20 = sum(int(t[5]) for t in m_toks)
lo,hi = 0.0,1.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    tail = (1.0 - mid) ** tot_xc if tot_xa20 == 0 else ibeta(tot_xc - tot_xa20,tot_xa20 + 1,1.0 - mid)
    if tail > 1.0 / 3700.0: lo = mid
    else: hi = mid
eps_key_cp = D(str(hi))
assert eps_key_cp < D(2) ** -15
p_c01 = [D(2) ** D(t[0]) for t in m_toks]
mt_d = sum(p_c01) / D(1536); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(1535)
lcb_t = mt_d - tq_bonf37(1535) * (vt_d / D(1536)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.390760"
# 5. External post-hoc verification of fixed a-priori K4_BW = 17 << 69 and Stage-3 pure-Mach (EV_MAX,GB_E)
BW = 17 << 69
SEL_SUM = [519713,217453359,198188559,1436394,584855991,1725822762,706349147,553615176,469469766,211556094,1105346652,409598364,2059153,198620031,260128216,19970373,9559047,6291456,163228284,5701479,1191540,1106358,8384,208866525,317548525]
GB_E = [((17 * (SEL_SUM[b] + (EV_MAX[b] << 6) + (EV_MAX[b] << 5) + 32768)) << 57) + EV_MAX[b] for b in range(25)]
r_eq_num = int(R_EQ_UB * D(10**6))
r_lb_num = int(R_lb * D(10**8))
DIV_F = (F(881664,2**33) + F(r_eq_num,2 * 10**6) + F(1535 * M_EN,2**47)) / F(r_lb_num,10**8)
assert (DIV_F.numerator,DIV_F.denominator) == (94000794062943225,6817030984802762752)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -45
lam = (-(D("0.608") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(1536) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW_REQ = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert BW >= BW_REQ
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.392")
HB_E = [int((D(BW) * D(MU_E[b]) + D(EV_MAX[b]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for b in range(25)]
assert all(GB_E[b] >= HB_E[b] + EV_MAX[b] for b in range(25))
N_online = [
    BW * V_init[k] + sum(GB_E[b] * Vs[b][k] for b in range(25))
    + (GB_E[1] // 16) * CAP_V[k] + (GB_E[1] // 64) * V_cs[k] + (GB_E[2] // 8) * CAP_V[k]
    for k in range(18)
]
assert N_online[17] == GB_E[0] + 2 * GB_E[22]
sel_bnd = [
    V_init[k] + sum(EV_SEL_CAP[b] * Vs[b][k] for b in range(25))
    + (EV_SEL_CAP[1] // 16) * CAP_V[k] + (EV_SEL_CAP[1] // 64) * V_cs[k] + (EV_SEL_CAP[2] // 8) * CAP_V[k]
    for k in range(18)
]
H_SEL = 4096 * sel_bnd[17]
AUX_SEL = 4096 * (sum(sel_bnd[:17]) + 520) + 4096 + 150000
DRV_OPS = (BW + 1) * 520 + 150000
K4_SETUP_PRICED = 40000000
OFFLINE_AUX = 4096 * (2**74) + (2**51) + AUX_SEL
H_TOTAL = N_online[17] + (2**75) + H_SEL
B_gates = sum(CAPS[k] * N_online[k] for k in range(17)) + 6375 * (DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * ((2**75) + H_SEL)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW,N_online,DRV_OPS,H_SEL,AUX_SEL,H_TOTAL,B_gates,str(claim),str(preproc_log2)) == (
    10035028776097996079104,
    [116582527167115992581304121996,103448705070456064894995920448,92827118732468765298933517159,50962883796476931895973580944,93865413775439251437039576109,20404430840887548199685200837,32543043019256015547403148268,10651430290621219083052599777,13138776085431109017455294165,2113851806465170386974670388926,8703520056127873557956900214,41959942541063684051880953148,11382978626539325365423491,64221057273130183267385047267,8332657812860116355485999254,255174264158005914146757386,83100118154827077001372331525,1871300120713533761520960],
    5218214963570957961284600,
    12288000,
    2576253549040,
    1909079052576490935518528,
    819480211508757448325756355908031,
    "93.486196888406",
    "82.795397592407",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim},preproc_log2={preproc_log2},BW={BW},B_gates={B_gates}")
````

---

## Appendix E.4: 1,536-Run Entry-Weighted 4-Carrier Disjoint SMC Tail Panel (`mate-1536-v19`, `503,316,480` K4 Trials)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._rm` across `C0..C3` and all 8 kept FIBs on identical RNG streams):
```python
for idx in range(1, 1537):
    eid = f"r39-mate-{idx:04d}"
    s0_ = hashlib.sha256(f"v19-mate-panel:{eid}:trial:0".encode()).hexdigest()
    rows = _rm({"experiment_id": eid, "trials": [{"trial": 0, "seed": s0_}, {"trial": 1, "seed": s0_}]})
    # Emit 4 runs/line, each token: log2_p_c01,hits_C0,hits_C123,cls01,xc_n,xa20 (all 1,536/1,536 had disjoint_ok=1, through19=0)
```
Block SHA-256: `b98c69ebea265cb53e7f0ffcc4ccebd11ab783383400ad43e8dc29a3baf7cb46`:

```text mate-1536-v19
-77.280795,17,11,3,408,0 -74.021479,15,25,10,360,0 -74.536982,16,16,6,384,0 -74.178919,28,12,8,672,0
-73.870979,19,12,14,456,0 -74.369488,14,17,8,336,0 -74.253111,19,18,15,456,0 -74.743552,14,12,8,336,0
-74.687138,20,16,9,480,0 -74.552932,17,22,9,408,0 -74.477740,21,20,12,504,0 -75.229614,14,12,8,336,0
-74.222828,20,16,9,480,0 -73.855869,18,17,8,432,0 -74.728713,14,16,8,336,0 -73.628714,24,12,9,576,0
-72.880971,15,12,11,360,0 -75.023157,18,17,6,432,0 -72.763203,30,17,15,720,0 -73.770067,19,20,11,456,0
-75.651837,10,19,6,240,0 -75.277256,18,12,9,432,0 -72.961327,24,14,13,576,0 -74.436525,15,13,6,360,0
-74.549284,17,24,12,408,0 -73.781461,19,17,9,456,0 -74.881980,17,14,10,408,0 -74.318008,17,25,13,408,0
-75.321039,18,15,6,432,0 -74.518273,14,23,9,336,0 -74.415203,18,28,12,432,0 -74.327329,24,16,6,576,0
-75.637531,11,26,9,264,0 -73.543844,26,11,5,624,0 -75.427269,19,20,9,456,0 -75.360075,12,15,6,288,0
-75.543812,12,19,6,288,0 -74.431093,18,12,7,432,0 -73.162171,28,25,18,672,0 -74.666821,23,10,10,552,0
-74.534709,14,13,12,336,0 -75.370650,20,18,9,480,0 -74.478753,16,25,10,384,0 -74.481542,19,13,6,456,0
-73.958593,23,21,13,552,0 -73.965104,25,26,11,600,0 -72.895336,18,18,12,432,0 -74.421037,14,20,6,336,0
-74.930932,15,23,8,360,0 -74.532942,16,23,11,384,0 -74.366554,17,20,8,408,0 -75.241357,13,21,8,312,0
-75.618144,21,22,7,504,0 -74.697351,18,22,9,432,0 -74.089413,17,14,11,408,0 -76.245571,9,6,3,216,0
-74.436320,14,26,13,336,0 -73.795129,16,17,6,384,0 -73.723589,13,10,8,312,0 -73.997919,22,14,8,528,0
-74.520114,15,16,8,360,0 -74.476698,15,18,11,360,0 -74.992749,19,29,10,456,0 -75.891599,9,23,9,216,0
-73.484179,18,19,12,432,0 -73.289152,15,19,10,360,0 -74.128966,19,19,8,456,0 -74.374326,19,18,9,456,0
-75.773364,14,22,3,336,0 -75.182107,16,16,6,384,0 -73.425073,30,23,17,720,0 -74.738124,18,28,11,432,0
-75.557457,16,20,9,384,0 -76.674256,11,15,2,264,0 -74.824559,18,14,8,432,0 -73.867306,20,13,9,480,0
-74.726475,21,17,10,504,0 -73.753201,29,21,12,696,0 -75.957592,11,11,5,264,0 -74.335739,15,12,10,360,0
-76.233379,18,21,8,432,0 -73.774434,18,9,10,432,0 -73.973329,22,18,9,528,0 -75.031781,16,20,10,384,0
-74.119842,21,21,10,504,0 -73.960013,28,15,8,672,0 -73.602035,26,17,10,624,0 -74.940795,14,25,9,336,0
-74.202578,25,12,6,600,0 -74.734930,26,7,5,624,0 -74.144123,17,23,13,408,0 -73.968617,17,24,12,408,0
-74.182962,15,17,7,360,0 -74.568123,13,11,7,312,0 -74.374317,10,12,8,240,0 -75.725253,16,18,5,384,0
-74.784909,20,10,7,480,0 -74.393043,27,21,10,648,0 -74.185431,15,9,9,360,0 -73.715801,21,23,11,504,0
-74.769942,16,14,7,384,0 -74.261134,30,18,12,720,0 -73.851456,19,16,7,456,0 -73.633569,13,10,8,312,0
-74.709488,17,11,7,408,0 -75.313883,20,23,10,480,0 -74.168052,16,22,8,384,0 -74.654966,19,21,12,456,0
-75.894942,32,20,4,768,0 -73.666243,21,10,10,504,0 -74.208349,15,20,9,360,0 -74.258284,17,16,8,408,0
-73.214940,24,21,14,576,0 -75.397875,15,20,5,360,0 -74.252196,22,19,10,528,0 -73.807042,16,19,9,384,0
-74.382632,24,29,15,576,0 -75.765006,16,18,5,384,0 -74.079284,21,15,7,504,0 -74.288640,16,10,9,384,0
-75.214028,15,25,5,360,0 -74.259863,20,22,7,480,0 -73.481349,18,17,11,432,0 -75.499552,21,22,10,504,0
-75.547358,21,9,7,504,0 -74.852938,11,17,6,264,0 -74.290260,11,17,11,264,0 -74.887619,18,17,8,432,0
-74.805494,16,24,6,384,0 -73.779669,27,19,15,648,0 -75.072062,8,23,5,192,0 -75.494037,20,35,13,480,0
-74.645988,15,21,7,360,0 -76.289522,15,17,4,360,0 -74.648165,20,20,10,480,0 -74.485809,23,21,11,552,0
-72.847136,22,22,17,528,0 -76.178288,12,14,4,288,0 -75.625303,19,20,10,456,0 -74.214999,23,13,5,552,0
-75.972509,13,12,3,312,0 -73.563775,23,14,10,552,0 -74.269053,25,25,11,600,0 -74.773660,17,23,8,408,0
-74.921720,17,11,7,408,0 -75.275303,25,19,12,600,0 -75.691009,10,25,7,240,0 -74.824884,20,18,10,480,0
-75.097052,11,26,9,264,0 -74.044110,9,16,9,216,0 -74.562270,17,31,13,408,0 -75.744835,19,22,8,456,0
-74.106278,19,21,11,456,0 -74.096925,17,26,12,408,0 -74.630398,19,23,9,456,0 -74.303386,24,21,9,576,0
-72.709959,27,15,12,648,0 -74.773077,17,25,10,408,0 -75.563751,18,11,6,432,0 -74.169051,18,17,14,432,0
-73.953863,20,14,10,480,0 -74.994088,13,18,7,312,0 -74.389714,14,21,8,336,0 -73.747064,25,21,13,600,0
-74.614344,18,18,7,432,0 -74.961880,16,15,3,384,0 -73.582547,19,26,10,456,0 -74.636853,14,15,8,336,0
-74.941069,15,23,8,360,0 -74.942251,20,20,12,480,0 -74.193398,12,17,6,288,0 -72.564433,20,26,22,480,0
-73.823881,19,25,8,456,0 -73.577103,18,14,10,432,0 -75.333290,13,22,10,312,0 -74.601974,14,17,8,336,0
-73.955519,18,25,10,432,0 -74.425117,19,26,12,456,0 -75.337660,13,16,5,312,0 -75.422794,17,20,7,408,0
-74.841867,18,12,7,432,0 -74.980935,20,20,8,480,0 -74.344538,15,19,7,360,0 -73.871761,24,11,6,576,0
-74.293727,20,20,10,480,0 -73.920180,15,23,10,360,0 -75.913580,25,16,6,600,0 -73.890625,18,12,9,432,0
-75.152638,13,24,11,312,0 -74.196704,25,20,13,600,0 -73.612132,18,17,9,432,0 -74.801267,16,20,10,384,0
-74.293209,17,18,10,408,0 -73.717979,17,17,10,408,0 -73.936013,27,24,13,648,0 -75.674444,9,13,5,216,0
-75.671878,17,27,5,408,0 -73.384985,21,15,12,504,0 -74.226651,17,13,8,408,0 -76.426741,20,18,7,480,0
-75.703710,18,19,5,432,0 -74.982930,10,16,7,240,0 -74.039064,17,18,8,408,0 -73.363989,23,13,14,552,0
-74.266400,20,12,9,480,0 -74.296063,20,23,11,480,0 -73.682448,17,23,9,408,0 -73.162094,23,14,11,552,0
-75.753115,19,25,6,456,0 -76.048103,17,23,4,408,0 -75.221498,23,17,12,552,0 -73.749593,22,19,10,528,0
-75.428874,22,20,9,528,0 -75.818699,15,21,9,360,0 -74.093782,21,16,7,504,0 -76.357195,23,22,6,552,0
-75.144669,15,21,8,360,0 -75.629423,14,7,6,336,0 -73.938810,19,16,9,456,0 -75.653067,22,18,6,528,0
-74.052759,17,18,11,408,0 -73.623912,18,21,11,432,0 -73.562258,19,19,11,456,0 -74.711076,18,17,8,432,0
-75.493514,26,23,9,624,0 -73.075614,22,16,12,528,0 -75.397883,26,15,8,624,0 -74.398343,16,21,9,384,0
-73.412314,25,13,10,600,0 -76.539169,11,24,9,264,0 -74.492828,13,20,8,312,0 -73.346629,24,12,6,576,0
-73.986014,24,16,12,576,0 -75.191371,24,21,6,576,0 -74.710754,20,25,12,480,0 -73.386006,19,15,11,456,0
-75.505788,19,25,11,456,0 -74.920189,20,13,7,480,0 -74.035461,18,19,9,432,0 -75.313695,17,12,5,408,0
-74.368878,21,17,13,504,0 -75.060016,14,24,6,336,0 -73.782650,17,20,13,408,0 -73.272716,22,22,12,528,0
-74.680468,24,15,8,576,0 -73.728725,16,26,10,384,0 -72.987371,16,33,10,384,0 -74.613265,22,18,5,528,0
-74.048604,15,19,8,360,0 -73.883107,22,16,12,528,0 -76.252933,10,7,3,240,0 -75.960283,11,19,7,264,0
-74.237691,15,17,6,360,0 -72.993081,21,22,16,504,0 -73.711814,18,28,12,432,0 -74.960175,20,17,7,480,0
-74.290841,28,20,8,672,0 -73.832627,17,14,14,408,0 -74.437741,10,24,6,240,0 -73.694986,21,14,7,504,0
-73.802626,17,20,11,408,0 -75.179447,18,10,7,432,0 -73.679051,16,14,8,384,0 -75.027539,15,16,6,360,0
-75.388482,13,20,5,312,0 -76.408898,18,21,6,432,0 -74.222136,16,19,7,384,0 -75.197366,17,16,9,408,0
-73.596869,24,11,8,576,0 -75.136881,15,24,9,360,0 -75.210004,19,18,7,456,0 -74.183771,15,23,8,360,0
-75.285611,18,20,6,432,0 -75.219804,23,12,6,552,0 -73.921672,15,15,8,360,0 -76.051000,26,25,6,624,0
-74.591716,28,24,17,672,0 -75.830905,14,17,6,336,0 -74.507043,18,31,8,432,0 -74.329919,11,10,5,264,0
-75.481247,20,17,10,480,0 -74.682756,22,23,12,528,0 -76.119329,10,17,4,240,0 -74.521634,14,21,8,336,0
-74.519112,18,19,10,432,0 -74.252666,19,9,5,456,0 -73.212850,23,23,13,552,0 -75.528813,24,14,7,576,0
-74.285605,14,18,8,336,0 -74.091248,12,17,9,288,0 -75.504897,9,19,6,216,0 -75.820691,15,22,12,360,0
-73.627398,14,21,12,336,0 -74.658935,18,24,9,432,0 -73.749849,20,14,15,480,0 -75.207210,21,19,10,504,0
-76.882129,13,18,4,312,0 -73.301422,21,26,18,504,0 -73.887333,15,17,12,360,0 -74.050042,21,22,13,504,0
-75.728197,18,32,13,432,0 -74.619157,16,18,7,384,0 -73.588198,19,19,10,456,0 -74.073778,22,14,5,528,0
-74.830841,19,10,8,456,0 -76.964047,10,12,4,240,0 -74.427640,16,21,9,384,0 -75.205998,13,16,6,312,0
-74.785095,19,22,10,456,0 -73.738477,13,20,11,312,0 -75.842104,16,16,3,384,0 -74.489739,18,15,8,432,0
-74.902370,15,12,5,360,0 -75.223614,16,25,9,384,0 -74.703804,25,20,8,600,0 -74.027847,16,10,6,384,0
-76.410682,22,16,4,528,0 -73.998525,24,32,11,576,0 -74.782236,20,17,8,480,0 -73.942530,15,24,12,360,0
-73.073530,20,21,15,480,0 -74.810014,20,21,10,480,0 -74.494709,15,23,13,360,0 -75.835162,22,19,3,528,0
-76.003211,15,16,7,360,0 -73.366635,26,27,19,624,0 -74.060185,25,18,9,600,0 -76.253117,12,16,4,288,0
-75.197769,21,30,9,504,0 -77.126661,18,20,4,432,0 -75.136275,9,14,7,216,0 -73.735459,19,20,8,456,0
-76.032255,10,12,4,240,0 -75.397324,16,10,5,384,0 -73.505695,24,29,14,576,0 -74.719731,19,9,5,456,0
-73.629955,19,16,12,456,0 -74.110466,23,23,15,552,0 -75.974166,18,15,5,432,0 -73.639388,15,21,7,360,0
-75.187497,14,14,6,336,0 -75.847668,16,27,6,384,0 -75.125219,16,18,11,384,0 -76.211502,13,21,10,312,0
-74.266070,16,8,7,384,0 -75.057488,14,13,3,336,0 -75.539038,15,24,4,360,0 -73.999022,13,20,13,312,0
-74.157776,15,17,10,360,0 -75.282564,17,22,10,408,0 -75.348283,19,17,8,456,0 -74.776475,17,19,7,408,0
-73.660041,18,21,11,432,0 -74.227830,22,13,12,528,0 -74.236953,28,18,10,672,0 -73.598064,22,24,9,528,0
-74.865890,19,24,9,456,0 -73.496494,19,15,9,456,0 -73.919306,18,13,10,432,0 -73.987863,18,22,10,432,0
-75.414975,21,23,4,504,0 -74.603979,15,16,7,360,0 -75.196353,24,19,9,576,0 -74.608856,9,18,10,216,0
-73.886101,18,15,11,432,0 -75.337668,16,10,4,384,0 -74.708331,21,19,12,504,0 -75.246719,21,19,8,504,0
-73.886393,20,21,14,480,0 -74.528408,18,25,9,432,0 -75.665476,18,16,6,432,0 -74.813736,18,23,7,432,0
-73.274369,20,12,9,480,0 -75.965488,12,22,5,288,0 -80.672050,11,15,2,264,0 -73.529027,26,22,20,624,0
-75.100505,16,3,3,384,0 -74.457438,20,31,14,480,0 -74.583578,21,20,7,504,0 -73.359136,16,18,16,384,0
-74.209976,22,29,12,528,0 -75.734389,11,26,9,264,0 -77.678226,16,25,4,384,0 -74.695304,15,11,6,360,0
-74.178460,22,21,13,528,0 -73.396557,20,21,12,480,0 -74.241457,22,19,8,528,0 -75.168552,17,16,7,408,0
-74.970120,12,14,5,288,0 -75.897774,22,13,6,528,0 -74.959279,16,15,9,384,0 -74.575193,22,16,11,528,0
-75.187622,10,17,8,240,0 -75.713312,13,10,5,312,0 -75.224742,21,22,10,504,0 -73.254934,12,20,10,288,0
-74.868418,20,26,9,480,0 -75.913795,16,17,6,384,0 -75.132156,21,21,4,504,0 -74.889010,17,21,8,408,0
-74.130770,14,19,11,336,0 -76.074122,21,18,4,504,0 -73.916705,18,21,7,432,0 -74.400895,27,19,14,648,0
-76.785033,22,17,8,528,0 -74.895166,27,21,13,648,0 -73.167571,18,11,11,432,0 -73.717662,15,18,9,360,0
-73.870693,20,23,13,480,0 -74.352821,21,18,7,504,0 -73.805494,17,23,17,408,0 -73.581647,27,16,13,648,0
-74.667280,15,23,9,360,0 -75.609703,16,23,6,384,0 -75.423857,12,24,9,288,0 -75.859690,16,16,7,384,0
-73.811741,11,26,11,264,0 -75.305496,13,14,6,312,0 -74.679522,15,16,10,360,0 -73.007968,21,10,10,504,0
-75.306250,9,17,6,216,0 -74.793040,25,18,8,600,0 -74.720234,14,22,12,336,0 -74.631288,24,21,7,576,0
-74.325797,12,27,8,288,0 -75.497081,18,7,3,432,0 -76.056483,16,17,6,384,0 -73.454336,19,25,14,456,0
-75.685616,18,22,6,432,0 -74.730581,22,15,8,528,0 -75.152122,17,16,9,408,0 -74.667795,21,28,13,504,0
-75.073888,24,17,10,576,0 -74.162939,19,21,9,456,0 -73.632819,18,19,9,432,0 -74.700872,16,18,6,384,0
-73.891228,18,20,15,432,0 -74.277108,17,14,8,408,0 -76.149704,14,18,5,336,0 -73.827782,21,18,8,504,0
-74.648749,19,5,7,456,0 -74.886367,20,22,11,480,0 -74.334856,23,17,8,552,0 -74.067491,27,19,9,648,0
-75.137755,9,23,10,216,0 -75.176650,16,15,6,384,0 -73.060488,15,26,13,360,0 -74.099878,26,20,8,624,0
-74.201801,23,15,10,552,0 -73.251650,19,17,11,456,0 -75.977288,10,15,7,240,0 -76.213731,10,21,8,240,0
-74.860024,14,25,11,336,0 -74.516181,20,19,8,480,0 -75.323621,18,17,6,432,0 -75.415559,13,26,7,312,0
-75.065058,19,25,8,456,0 -74.283292,16,14,11,384,0 -75.406230,21,14,6,504,0 -74.213660,17,13,6,408,0
-74.833157,21,17,9,504,0 -73.766589,20,18,18,480,0 -73.616620,19,16,16,456,0 -74.634720,17,20,14,408,0
-74.445795,22,24,14,528,0 -74.245962,16,19,10,384,0 -75.495954,19,15,5,456,0 -75.359979,13,29,6,312,0
-73.597577,13,22,9,312,0 -74.529467,15,15,6,360,0 -77.651898,8,23,5,192,0 -74.547785,16,14,12,384,0
-75.730087,19,12,6,456,0 -75.045291,14,16,4,336,0 -74.072684,26,16,10,624,0 -74.813406,16,23,11,384,0
-75.270872,14,15,9,336,0 -76.551813,13,18,5,312,0 -74.931358,17,16,8,408,0 -74.777370,24,17,6,576,0
-75.239571,15,18,8,360,0 -74.799223,23,20,10,552,0 -74.446190,16,21,10,384,0 -73.836637,15,17,11,360,0
-75.096424,25,7,8,600,0 -75.303402,7,24,9,168,0 -74.090297,17,30,8,408,0 -73.943176,15,13,8,360,0
-73.538018,11,5,6,264,0 -75.292448,16,14,6,384,0 -75.504350,17,21,8,408,0 -74.296456,14,21,7,336,0
-77.904424,13,20,6,312,0 -75.191469,17,23,11,408,0 -74.605031,22,26,11,528,0 -74.413114,19,30,14,456,0
-75.130615,18,14,7,432,0 -75.415354,17,24,8,408,0 -74.687778,9,13,6,216,0 -74.546421,16,25,10,384,0
-75.740745,15,19,4,360,0 -74.904084,19,17,9,456,0 -74.384702,24,16,11,576,0 -74.364436,12,20,8,288,0
-74.618564,18,23,9,432,0 -75.001525,22,20,8,528,0 -73.607554,19,27,14,456,0 -73.806906,11,23,9,264,0
-75.729722,11,17,6,264,0 -74.243135,16,15,10,384,0 -74.613691,24,25,10,576,0 -73.897805,17,14,10,408,0
-74.861539,18,23,9,432,0 -73.898391,19,21,9,456,0 -73.795459,24,22,15,576,0 -74.698254,19,26,12,456,0
-74.323754,16,16,9,384,0 -73.842556,16,23,13,384,0 -74.329823,19,21,9,456,0 -74.100202,20,15,11,480,0
-74.965538,18,14,7,432,0 -75.331343,22,13,10,528,0 -74.369162,22,15,8,528,0 -76.002035,11,18,3,264,0
-74.802709,18,20,8,432,0 -74.569760,26,21,13,624,0 -75.054759,16,20,7,384,0 -75.348077,20,24,9,480,0
-74.388112,20,24,12,480,0 -73.556517,23,27,9,552,0 -75.557131,16,11,4,384,0 -75.561133,17,7,4,408,0
-73.759473,26,25,14,624,0 -72.845641,21,16,16,504,0 -73.554121,20,12,11,480,0 -79.005259,12,16,3,288,0
-74.499883,12,21,8,288,0 -75.724068,24,17,5,576,0 -74.491866,13,15,10,312,0 -74.258712,23,19,10,552,0
-75.558639,15,13,4,360,0 -74.449181,10,18,11,240,0 -74.027989,28,23,10,672,0 -75.803365,12,16,4,288,0
-73.641732,9,24,11,216,0 -74.968380,17,20,6,408,0 -74.878753,20,17,9,480,0 -75.590195,12,16,7,288,0
-75.394159,13,15,8,312,0 -74.532974,20,14,7,480,0 -74.136175,19,25,11,456,0 -74.171606,17,18,14,408,0
-74.440454,17,19,9,408,0 -75.069006,17,19,9,408,0 -75.251994,17,15,9,408,0 -74.483022,19,25,12,456,0
-74.258943,18,25,10,432,0 -74.750213,21,31,12,504,0 -76.176629,19,19,3,456,0 -74.972909,13,27,15,312,0
-73.810756,19,20,10,456,0 -73.736964,22,22,18,528,0 -74.602400,22,26,14,528,0 -74.193912,19,26,15,456,0
-74.814432,23,26,15,552,0 -74.948786,15,16,8,360,0 -74.218237,24,15,9,576,0 -74.218049,16,22,12,384,0
-73.851957,24,19,10,576,0 -74.471601,16,16,9,384,0 -74.927793,16,12,9,384,0 -74.230646,11,21,5,264,0
-74.357677,16,22,13,384,0 -73.941106,17,30,15,408,0 -74.160508,15,20,8,360,0 -74.688494,12,18,12,288,0
-74.197950,28,8,11,672,0 -73.697465,16,25,11,384,0 -75.324816,15,7,7,360,0 -74.777200,17,22,10,408,0
-73.837264,22,20,9,528,0 -74.506389,23,24,7,552,0 -73.906149,17,9,8,408,0 -74.055733,22,10,8,528,0
-75.090055,24,13,6,576,0 -73.906789,14,29,12,336,0 -74.567721,15,25,10,360,0 -74.153884,23,16,7,552,0
-73.750368,19,22,13,456,0 -73.540331,17,13,11,408,0 -73.654607,21,18,12,504,0 -74.416108,22,17,10,528,0
-75.581812,15,26,9,360,0 -76.840474,13,15,2,312,0 -74.387126,18,18,5,432,0 -74.033853,13,25,15,312,0
-73.937304,16,33,18,384,0 -74.990588,15,19,9,360,0 -75.794681,15,23,5,360,0 -74.187256,16,18,10,384,0
-74.779400,15,28,16,360,0 -73.605941,19,24,14,456,0 -74.309347,15,27,11,360,0 -75.517442,14,16,5,336,0
-74.318118,21,19,13,504,0 -73.345459,19,19,11,456,0 -75.490730,14,22,8,336,0 -73.298840,22,18,13,528,0
-74.354616,17,27,15,408,0 -74.179977,14,15,9,336,0 -73.263352,22,17,11,528,0 -74.875682,13,14,6,312,0
-75.122895,19,19,5,456,0 -74.438562,18,27,13,432,0 -74.875536,18,22,8,432,0 -74.738979,14,20,10,336,0
-73.344987,25,8,9,600,0 -74.665043,24,21,8,576,0 -75.697272,24,15,8,576,0 -73.954960,23,11,6,552,0
-75.133616,18,29,8,432,0 -75.002300,18,25,9,432,0 -74.559508,11,15,7,264,0 -73.829496,21,16,14,504,0
-74.247880,28,24,14,672,0 -75.592905,20,17,7,480,0 -75.110015,18,19,8,432,0 -75.458127,16,15,5,384,0
-75.508711,26,13,7,624,0 -73.798852,18,17,14,432,0 -72.817119,18,21,12,432,0 -75.143928,10,6,5,240,0
-74.221073,17,19,10,408,0 -75.151686,18,23,9,432,0 -72.849209,22,24,14,528,0 -73.454968,26,24,12,624,0
-74.349706,27,30,16,648,0 -73.807136,15,21,10,360,0 -73.007021,21,17,14,504,0 -75.299123,15,18,9,360,0
-73.833098,20,29,12,480,0 -76.198674,20,15,6,480,0 -74.785394,17,21,9,408,0 -74.667469,23,20,12,552,0
-76.630561,12,23,5,288,0 -75.028273,19,18,4,456,0 -74.541979,12,15,7,288,0 -75.336104,15,16,2,360,0
-74.729194,25,16,13,600,0 -76.298659,16,15,4,384,0 -73.331877,21,33,13,504,0 -74.284575,20,17,8,480,0
-75.043442,19,24,13,456,0 -74.522512,16,17,10,384,0 -74.329782,19,22,10,456,0 -74.735299,22,10,5,528,0
-74.004301,16,27,13,384,0 -74.326480,12,14,8,288,0 -73.355552,23,16,11,552,0 -74.318263,16,20,9,384,0
-74.217934,20,29,14,480,0 -75.273572,14,23,10,336,0 -74.726949,10,15,9,240,0 -74.884667,21,17,9,504,0
-75.651956,16,20,8,384,0 -74.279567,17,29,16,408,0 -74.465016,16,15,7,384,0 -74.223418,19,19,8,456,0
-74.216424,14,28,11,336,0 -74.225491,18,21,11,432,0 -73.568819,21,25,18,504,0 -74.041270,13,21,10,312,0
-76.224051,20,20,10,480,0 -75.302690,16,17,5,384,0 -73.731415,25,15,11,600,0 -75.415058,26,18,8,624,0
-74.242377,20,26,10,480,0 -73.464817,22,19,15,528,0 -73.121373,19,18,15,456,0 -74.821617,13,18,9,312,1
-73.898048,17,19,10,408,0 -72.558365,24,22,15,576,0 -75.974597,18,27,10,432,0 -74.654591,20,14,11,480,0
-75.085572,13,17,4,312,0 -75.706373,17,18,4,408,0 -73.349302,17,27,17,408,0 -73.909758,20,22,11,480,0
-73.344601,20,20,13,480,0 -76.570864,15,15,2,360,0 -74.316139,18,19,8,432,0 -74.490495,25,19,9,600,0
-74.385064,22,17,9,528,0 -76.226470,23,12,7,552,0 -75.248971,19,19,9,456,0 -75.232813,14,27,11,336,0
-73.016255,25,19,12,600,0 -72.761316,18,16,12,432,0 -73.605548,18,25,12,432,0 -73.591360,26,27,16,624,0
-76.440889,11,19,4,264,0 -74.234036,22,20,10,528,0 -73.041910,26,27,20,624,0 -74.534920,15,28,14,360,0
-73.325263,18,23,12,432,0 -72.880422,29,24,16,696,0 -73.345304,26,16,12,624,0 -74.031427,15,20,9,360,0
-75.597385,17,12,7,408,0 -75.292494,17,27,7,408,0 -74.739807,18,12,8,432,0 -77.504105,17,27,7,408,0
-74.358428,21,21,6,504,0 -74.884377,15,22,10,360,0 -74.344812,13,14,8,312,0 -74.198385,24,22,10,576,0
-73.118028,24,15,9,576,0 -74.875203,20,27,6,480,0 -74.877003,22,21,7,528,0 -72.857949,25,23,12,600,0
-74.115048,22,16,14,528,0 -74.522602,18,16,9,432,0 -74.493623,19,18,8,456,0 -73.057610,18,21,14,432,0
-74.670456,17,22,15,408,0 -74.469896,23,22,7,552,0 -74.991377,17,16,9,408,0 -74.449627,17,22,12,408,0
-74.648885,18,20,11,432,0 -73.728884,15,24,13,360,0 -74.883179,16,22,8,384,0 -74.502001,19,11,7,456,0
-74.432506,18,20,7,432,0 -74.778151,21,19,10,504,0 -74.655238,18,27,12,432,0 -74.307279,18,16,9,432,0
-75.945812,13,25,5,312,0 -74.030931,18,18,9,432,0 -73.769848,12,14,8,288,0 -73.672310,15,21,11,360,0
-74.168236,16,20,9,384,0 -73.594143,19,18,13,456,0 -74.642015,16,26,15,384,0 -75.011911,13,10,7,312,0
-74.840359,20,17,8,480,0 -74.872720,18,16,7,432,0 -73.898740,18,20,7,432,0 -74.949606,12,9,7,288,0
-74.432529,21,23,8,504,0 -74.380491,19,21,7,456,0 -75.038790,13,20,7,312,0 -75.063898,9,12,3,216,0
-74.981262,23,13,10,552,0 -75.302450,17,20,9,408,0 -74.821044,15,19,9,360,0 -74.740968,19,19,7,456,0
-73.977944,21,19,16,504,0 -74.776952,21,19,9,504,0 -75.539792,10,13,3,240,0 -74.423573,19,13,7,456,0
-74.302973,20,18,11,480,0 -73.070114,22,12,12,528,0 -75.078352,19,18,11,456,0 -76.248281,18,23,6,432,0
-74.453789,15,18,10,360,0 -79.421144,14,18,3,336,0 -73.897029,19,7,10,456,0 -73.614149,22,22,13,528,0
-75.852674,23,12,5,552,0 -73.755036,24,16,11,576,0 -73.343513,19,16,13,456,0 -75.678132,15,22,6,360,0
-74.077058,25,18,11,600,0 -75.804850,9,24,11,216,0 -74.332014,13,23,9,312,0 -73.453387,15,8,9,360,0
-73.860567,20,22,12,480,0 -75.430704,12,18,7,288,0 -76.880381,12,18,6,288,0 -73.592626,13,16,10,312,0
-73.961625,23,15,11,552,0 -72.877557,19,21,11,456,0 -75.695302,15,16,7,360,0 -76.986600,20,13,2,480,0
-76.808221,14,12,6,336,0 -74.707324,15,26,8,360,0 -74.979182,18,23,10,432,0 -73.434628,31,22,14,744,0
-74.838988,25,14,6,600,0 -73.277165,25,16,11,600,0 -74.872268,24,15,7,576,0 -74.442892,24,21,9,576,0
-73.144701,21,15,9,504,0 -73.884724,26,22,17,624,0 -73.066339,21,23,11,504,0 -74.523991,13,13,7,312,0
-74.271694,18,15,8,432,0 -72.960069,27,15,12,648,0 -75.337484,15,17,7,360,0 -73.203844,22,28,16,528,0
-74.068026,17,22,11,408,0 -74.862659,17,22,6,408,0 -76.691575,12,18,4,288,0 -75.870220,17,22,13,408,0
-74.513027,22,33,10,528,0 -75.864993,9,19,4,216,0 -75.009680,27,21,10,648,0 -73.934256,25,11,10,600,0
-73.931796,21,22,12,504,0 -74.440392,14,21,9,336,0 -73.719835,25,18,8,600,0 -74.980014,18,22,13,432,0
-74.104872,27,14,9,648,0 -73.778988,23,21,10,552,0 -76.703855,8,16,8,192,0 -74.874933,24,19,9,576,0
-74.592407,18,14,5,432,0 -74.093028,25,22,12,600,0 -74.028527,18,13,8,432,0 -76.213290,12,20,9,288,0
-73.947090,23,14,8,552,0 -76.799326,23,21,5,552,0 -74.241885,10,24,7,240,0 -74.280895,22,21,8,528,0
-73.699594,21,25,15,504,0 -74.684026,15,16,11,360,0 -73.812096,18,10,10,432,0 -73.791540,22,15,13,528,0
-73.286385,17,19,12,408,0 -74.923794,15,25,8,360,0 -74.113696,26,13,9,624,0 -75.764966,12,24,7,288,0
-74.174341,18,20,11,432,0 -75.530064,10,25,6,240,0 -74.682179,13,14,7,312,0 -73.603172,21,20,10,504,0
-74.847418,12,18,6,288,0 -75.428376,11,16,7,264,0 -73.551854,19,12,11,456,0 -73.817444,15,9,7,360,0
-73.708018,19,16,11,456,0 -73.668725,18,22,13,432,0 -74.404643,19,11,4,456,0 -74.246580,18,14,6,432,0
-74.820922,19,14,5,456,0 -74.525330,13,24,12,312,0 -74.407916,24,20,7,576,0 -73.172542,27,20,18,648,0
-73.703079,23,20,10,552,0 -73.635345,21,24,11,504,0 -73.729354,12,14,7,288,0 -73.656693,19,11,11,456,0
-74.637269,17,16,11,408,0 -73.563339,23,26,13,552,0 -75.127156,20,16,8,480,0 -72.569293,24,15,15,576,0
-74.313700,11,18,5,264,0 -73.440054,21,17,14,504,0 -73.474908,19,20,15,456,0 -73.993241,21,17,8,504,0
-75.536709,16,22,7,384,0 -73.772021,14,18,14,336,0 -74.578297,9,19,9,216,0 -73.546920,20,12,9,480,0
-74.817179,12,18,7,288,0 -75.213685,13,15,8,312,0 -74.886602,6,25,6,144,0 -74.367540,23,16,10,552,0
-73.756376,18,22,15,432,0 -74.098365,14,24,12,336,0 -75.393491,10,15,9,240,0 -73.891623,22,18,13,528,0
-73.745846,19,23,15,456,0 -74.095166,28,31,10,672,0 -75.117715,15,22,9,360,0 -75.911335,12,14,7,288,0
-75.056029,22,16,6,528,0 -74.820771,25,29,14,600,0 -75.828099,17,10,6,408,0 -74.894196,21,16,8,504,0
-74.580979,17,11,8,408,0 -73.827968,23,25,11,552,0 -74.228531,18,28,9,432,0 -74.736564,21,13,7,504,0
-75.390307,13,24,5,312,0 -74.922039,10,23,5,240,0 -75.673820,16,20,7,384,0 -74.010181,21,12,10,504,0
-76.478255,16,9,4,384,0 -73.377106,22,23,9,528,0 -74.934878,16,15,9,384,0 -75.364294,14,18,9,336,0
-75.800090,16,16,5,384,0 -75.308080,12,7,4,288,0 -73.976016,20,18,9,480,0 -74.709255,17,16,6,408,0
-73.841184,22,18,9,528,0 -75.272955,15,11,9,360,0 -73.337412,22,18,10,528,0 -74.511768,16,19,11,384,0
-76.746526,13,16,6,312,0 -75.300740,14,11,6,336,0 -74.285494,15,12,9,360,0 -74.592540,15,14,5,360,0
-75.644391,7,23,7,168,0 -75.051711,10,23,12,240,0 -75.135314,16,14,11,384,0 -73.306540,20,21,10,480,0
-76.164276,29,27,11,696,0 -74.558883,15,29,7,360,0 -74.013128,18,16,10,432,0 -73.592781,20,15,9,480,0
-72.999803,24,15,13,576,0 -74.649748,12,22,9,288,0 -74.432157,16,16,5,384,0 -73.938618,20,25,13,480,0
-75.177573,14,23,4,336,0 -73.646821,25,14,12,600,0 -73.045461,22,14,15,528,0 -72.995791,19,24,18,456,0
-74.303786,17,21,9,408,0 -73.938957,23,14,13,552,0 -74.907833,15,21,9,360,0 -74.306771,20,20,10,480,0
-73.619088,17,15,6,408,0 -76.159875,24,23,8,576,0 -75.911798,14,23,8,336,0 -76.055898,12,26,11,288,0
-73.381979,21,27,17,504,0 -74.976546,14,22,7,336,0 -76.529572,12,24,9,288,0 -73.911875,23,27,11,552,0
-74.726247,23,21,9,552,0 -74.965097,14,29,10,336,0 -73.833008,29,12,10,696,0 -74.259365,23,22,12,552,0
-75.145076,19,16,7,456,0 -75.606809,13,18,10,312,0 -74.047768,18,14,8,432,0 -72.740957,17,17,14,408,0
-78.533467,8,19,5,192,0 -74.912701,12,15,6,288,0 -74.841939,14,19,10,336,0 -73.646427,13,22,14,312,0
-76.263916,15,17,5,360,0 -74.335695,28,17,13,672,0 -74.555738,13,18,12,312,0 -74.068905,19,26,9,456,0
-73.190684,27,15,12,648,0 -73.949116,22,31,15,528,0 -76.764046,14,23,6,336,0 -74.229794,17,26,15,408,0
-73.344480,18,16,11,432,0 -74.061820,13,27,10,312,0 -75.706409,14,14,4,336,0 -74.839177,20,23,9,480,0
-74.409234,25,17,8,600,0 -75.055299,14,11,6,336,0 -75.279578,15,20,7,360,0 -74.420450,15,13,7,360,0
-74.235250,18,20,7,432,0 -73.596796,27,15,14,648,0 -73.355753,19,33,17,456,0 -74.362575,17,19,8,408,0
-73.711985,15,21,12,360,0 -75.778347,12,13,6,288,0 -73.808719,19,19,11,456,0 -74.190321,20,19,8,480,0
-74.452960,15,18,10,360,0 -73.916083,18,8,6,432,0 -77.063991,11,20,4,264,0 -76.038175,12,18,9,288,0
-74.285761,30,24,9,720,0 -74.340030,19,22,10,456,0 -73.713123,19,23,12,456,0 -73.313440,20,20,16,480,0
-73.930331,26,23,14,624,0 -80.011442,11,13,3,264,0 -74.229097,16,23,9,384,0 -73.442564,19,16,9,456,0
-74.321637,21,15,8,504,0 -74.583349,12,19,7,288,0 -73.853224,20,20,13,480,0 -75.063399,17,20,6,408,0
-73.166274,19,14,15,456,0 -73.715415,24,26,14,576,0 -74.667690,13,22,14,312,0 -74.171548,21,17,8,504,0
-76.726477,16,18,5,384,0 -73.757950,21,15,9,504,0 -74.274681,13,26,12,312,0 -73.164455,21,13,12,504,0
-73.362611,18,14,13,432,0 -75.540897,21,15,8,504,0 -74.178952,23,14,11,552,0 -75.141155,13,14,10,312,0
-73.523203,17,12,10,408,0 -75.143107,17,21,7,408,0 -74.797119,22,15,6,528,0 -75.064936,19,22,6,456,0
-72.579789,25,17,14,600,0 -75.063457,9,27,10,216,0 -79.929817,10,11,1,240,0 -76.382893,15,24,7,360,0
-73.469837,12,29,14,288,0 -73.657066,20,23,14,480,0 -74.164334,17,16,11,408,0 -74.938202,18,16,6,432,0
-74.958570,22,18,10,528,0 -74.482825,26,19,8,624,0 -73.993921,17,25,9,408,0 -75.494328,16,17,11,384,0
-74.498025,18,26,11,432,0 -75.103066,23,19,7,552,0 -74.077619,19,21,7,456,0 -74.971135,20,20,7,480,0
-75.577930,19,15,4,456,0 -74.404179,20,15,11,480,0 -74.124342,21,11,6,504,0 -75.423576,22,19,8,528,0
-73.574697,28,21,13,672,0 -76.014486,11,13,9,264,0 -74.608136,14,17,9,336,0 -74.553315,16,15,5,384,0
-75.425609,15,23,8,360,0 -74.715872,29,21,15,696,0 -73.922371,18,20,9,432,0 -73.426846,27,20,11,648,0
-74.462211,12,23,6,288,0 -73.957191,18,21,11,432,0 -75.176466,16,10,5,384,0 -75.004528,16,23,6,384,0
-73.298227,28,10,11,672,0 -73.337949,19,26,11,456,0 -74.200209,18,13,6,432,0 -74.137821,18,22,12,432,0
-74.034218,18,16,10,432,0 -75.573076,14,23,6,336,0 -73.240082,24,23,14,576,0 -75.775423,16,17,4,384,0
-74.756678,22,24,8,528,0 -75.028419,21,3,6,504,0 -73.653568,18,17,12,432,0 -73.803911,19,18,12,456,0
-74.828291,17,21,10,408,0 -73.915920,26,6,6,624,0 -75.177448,13,25,9,312,0 -73.008803,21,36,11,504,0
-78.079992,13,16,3,312,0 -76.301562,9,23,10,216,0 -73.816932,27,24,10,648,0 -74.520510,19,22,7,456,0
-73.978536,21,19,15,504,0 -74.008423,15,22,12,360,0 -73.975765,16,21,12,384,0 -76.032462,17,20,9,408,0
-74.354557,15,24,13,360,0 -73.552971,19,13,9,456,0 -73.288667,25,16,10,600,0 -74.999004,12,13,6,288,0
-73.900101,22,19,12,528,0 -74.821080,24,24,11,576,0 -73.215144,30,18,14,720,0 -76.338712,15,15,7,360,0
-72.594829,22,20,15,528,0 -72.842591,16,24,16,384,0 -74.009588,9,20,12,216,0 -75.994594,9,30,6,216,0
-74.281920,23,15,9,552,0 -73.266151,18,14,8,432,0 -75.283762,17,18,7,408,0 -75.489978,13,14,4,312,0
-73.840737,15,16,10,360,0 -73.630848,24,16,11,576,0 -74.381518,24,16,9,576,0 -74.675595,14,13,6,336,0
-74.074819,14,15,9,336,0 -75.331221,16,20,7,384,0 -76.723031,15,13,6,360,0 -74.032908,25,21,13,600,0
-73.719141,22,7,8,528,0 -74.248414,16,26,10,384,0 -73.194808,25,23,15,600,0 -74.241856,16,12,9,384,0
-74.226216,20,13,7,480,0 -74.855418,24,14,10,576,0 -74.921481,18,24,8,432,0 -74.453555,22,19,9,528,0
-74.795384,26,20,9,624,0 -76.227042,14,26,7,336,0 -75.799038,13,17,8,312,0 -74.741803,17,12,6,408,0
-74.634103,10,15,9,240,0 -73.818668,21,27,13,504,0 -74.977981,17,19,9,408,0 -75.819413,13,21,10,312,0
-73.600692,20,18,10,480,0 -74.226019,17,13,9,408,0 -73.960845,21,21,16,504,0 -73.290856,25,19,15,600,0
-75.767253,15,24,6,360,0 -74.114343,15,7,5,360,0 -74.337041,22,23,13,528,0 -73.518033,27,13,12,648,0
-73.976389,22,29,13,528,0 -74.709635,16,19,13,384,0 -74.367963,27,17,10,648,0 -74.835290,16,23,10,384,0
-73.412816,19,18,7,456,0 -75.861790,14,16,8,336,0 -73.697477,17,17,9,408,0 -74.522082,13,24,9,312,0
-73.868662,23,12,10,552,0 -77.157547,10,27,3,240,0 -74.804655,11,22,9,264,0 -74.394879,17,25,11,408,0
-75.000941,15,17,6,360,0 -74.180512,21,24,10,504,0 -73.759280,25,10,8,600,0 -74.054791,18,19,11,432,0
-74.892464,21,11,8,504,0 -74.163668,22,13,5,528,0 -75.099892,24,13,6,576,0 -73.802927,23,23,14,552,0
-75.069461,20,17,10,480,0 -74.945286,16,18,12,384,0 -74.590035,19,24,15,456,0 -74.594034,23,17,9,552,0
-74.201329,23,16,10,552,0 -76.853317,14,20,3,336,0 -74.361985,18,15,8,432,0 -75.397555,11,27,11,264,0
-74.063599,23,20,8,552,0 -75.701169,19,16,5,456,0 -75.057302,12,21,8,288,0 -74.579312,22,17,10,528,0
-74.152637,27,22,8,648,0 -74.663323,13,17,9,312,0 -75.315617,9,11,4,216,0 -74.563450,15,14,8,360,0
-73.522869,18,15,9,432,0 -76.349364,14,9,4,336,0 -74.359646,19,26,10,456,0 -74.451451,18,28,13,432,0
-73.803923,20,18,10,480,0 -73.469016,20,5,8,480,0 -75.161651,14,15,7,336,0 -75.953151,16,29,11,384,0
-74.987035,8,19,7,192,0 -74.157076,18,18,13,432,0 -74.133648,14,17,7,336,0 -76.048062,9,18,5,216,0
-74.803011,15,16,7,360,0 -73.957623,16,19,10,384,0 -74.574555,13,16,6,312,0 -74.271481,28,13,10,672,0
-75.497859,18,7,5,432,0 -72.971941,16,18,12,384,0 -73.613032,19,25,14,456,0 -74.395324,16,27,13,384,0
-73.785360,20,16,13,480,0 -74.055231,22,14,8,528,0 -74.766230,22,20,8,528,0 -74.386976,14,19,8,336,0
-73.863672,16,15,12,384,0 -73.751320,16,11,8,384,0 -75.866765,15,20,8,360,0 -73.926148,18,11,12,432,0
-77.493390,8,27,7,192,0 -75.271960,18,18,12,432,0 -74.025311,15,17,8,360,0 -74.712786,24,22,12,576,0
-74.924967,17,23,9,408,0 -73.453749,20,16,13,480,0 -74.827635,24,17,8,576,0 -75.124908,21,17,8,504,0
-73.810445,17,16,10,408,0 -73.918910,14,20,10,336,0 -74.654846,14,16,4,336,0 -73.758285,11,18,14,264,0
-75.281826,21,19,6,504,0 -75.049431,18,16,5,432,0 -74.162907,21,18,7,504,0 -75.612877,20,25,10,480,0
-72.485183,26,24,17,624,0 -73.748006,21,14,10,504,0 -73.291440,30,21,15,720,0 -74.528583,14,22,7,336,0
-74.255302,22,19,8,528,0 -74.501230,16,17,9,384,0 -74.837471,14,7,4,336,0 -73.998870,21,25,13,504,0
-74.593549,20,24,12,480,0 -74.416965,23,13,8,552,0 -74.099837,21,22,10,504,0 -76.157696,15,13,5,360,0
-75.144744,23,21,7,552,0 -73.503541,26,16,11,624,0 -77.196063,20,20,8,480,0 -75.278688,17,22,8,408,0
-73.644422,19,19,15,456,0 -73.970051,20,14,9,480,0 -74.653121,17,21,11,408,0 -73.828684,17,12,9,408,0
-74.428158,14,14,4,336,0 -74.921869,24,19,12,576,0 -73.982667,25,19,11,600,0 -74.724344,15,16,11,360,0
-74.371477,18,10,5,432,0 -74.104140,14,27,12,336,0 -73.196460,18,23,11,432,0 -76.266788,15,20,3,360,0
-74.975958,18,13,7,432,0 -73.758693,22,15,14,528,0 -75.067732,16,17,6,384,0 -74.844191,20,24,14,480,0
-73.788370,19,19,15,456,0 -74.061274,23,20,11,552,0 -74.177919,22,21,14,528,0 -74.388478,20,21,9,480,0
-74.091461,19,20,11,456,0 -73.683770,20,17,9,480,0 -73.798859,17,22,8,408,0 -74.535592,14,24,13,336,0
-72.730745,22,20,11,528,0 -78.850444,17,20,8,408,0 -75.116255,13,31,9,312,0 -74.812842,12,10,6,288,0
-75.417681,17,24,7,408,0 -74.879234,24,12,7,576,0 -73.327235,26,15,10,624,0 -73.920176,21,19,9,504,0
-79.288468,11,18,3,264,0 -74.410216,24,23,10,576,0 -72.784880,32,20,13,768,0 -74.971770,17,12,6,408,0
-74.686095,15,19,9,360,0 -74.364598,15,21,8,360,0 -74.560708,15,11,5,360,0 -73.640811,21,19,10,504,0
-73.452341,28,11,12,672,0 -73.251873,26,24,12,624,0 -74.157201,15,14,8,360,0 -74.592452,16,16,10,384,0
-74.776476,18,24,9,432,0 -74.227187,16,16,6,384,0 -74.687121,16,22,12,384,0 -75.487169,20,18,7,480,0
-77.083119,9,16,3,216,0 -75.183296,12,24,10,288,0 -74.127530,21,22,9,504,0 -74.663070,21,17,7,504,0
-75.331567,14,13,6,336,0 -73.243156,20,18,12,480,0 -74.775719,17,22,12,408,0 -74.144620,25,17,11,600,0
-74.656042,11,14,9,264,0 -74.114518,15,20,10,360,0 -74.135905,19,17,7,456,0 -74.398336,16,20,7,384,0
-75.383483,20,19,9,480,0 -74.383454,14,24,6,336,0 -74.052633,24,18,12,576,0 -73.412475,28,29,20,672,0
-74.784254,18,19,6,432,0 -75.534340,16,17,7,384,0 -74.022819,17,15,7,408,0 -74.156772,17,16,9,408,0
-75.168253,13,22,9,312,0 -74.241593,19,25,7,456,0 -74.960525,19,24,12,456,0 -74.547865,20,15,13,480,0
-73.802186,19,11,7,456,0 -74.655951,14,24,10,336,0 -73.318159,24,25,14,576,0 -74.853104,15,21,8,360,0
-73.989433,18,17,7,432,0 -73.699955,22,33,20,528,0 -74.061689,26,21,7,624,0 -73.566599,23,15,9,552,0
-74.577705,27,19,14,648,0 -73.685220,23,20,12,552,0 -74.571467,10,22,8,240,0 -74.163504,17,14,8,408,0
-73.642909,19,23,10,456,0 -75.004716,18,26,10,432,0 -74.786050,20,11,9,480,0 -73.675123,21,19,15,504,0
-74.674378,22,25,11,528,0 -74.139935,16,12,8,384,0 -73.304206,23,21,9,552,0 -74.868142,12,23,8,288,0
-74.881928,16,22,7,384,0 -74.173145,14,21,13,336,0 -73.508929,15,24,11,360,0 -74.753894,21,16,9,504,0
-73.173685,21,20,15,504,0 -73.430374,17,17,15,408,0 -74.565787,20,25,12,480,0 -75.597642,15,18,7,360,0
-74.175153,16,20,7,384,0 -74.111561,25,18,8,600,0 -74.248514,19,24,12,456,0 -74.641473,23,17,12,552,0
-73.490396,25,14,11,600,0 -76.520820,12,24,8,288,0 -76.697455,18,17,8,432,0 -73.511216,27,21,17,648,0
-75.141277,21,18,7,504,0 -74.332541,12,27,10,288,0 -73.650691,19,27,14,456,0 -76.918249,9,17,4,216,0
-75.216001,17,11,8,408,0 -73.239474,35,10,17,840,0 -75.071317,9,19,7,216,0 -75.278424,18,26,8,432,0
-74.423322,20,21,9,480,0 -74.580302,21,16,7,504,0 -74.580264,16,19,12,384,0 -73.191981,20,20,17,480,0
-74.891174,19,26,16,456,0 -74.078150,22,11,6,528,0 -73.239892,14,25,15,336,0 -73.462916,13,11,6,312,0
-75.230913,19,25,11,456,0 -74.345737,16,16,7,384,0 -74.165225,13,18,9,312,0 -74.796320,18,19,11,432,0
-73.944882,16,12,11,384,0 -74.759722,22,13,8,528,0 -74.652421,19,12,9,456,0 -74.428005,16,18,8,384,0
-75.421464,14,19,7,336,0 -74.157832,17,20,10,408,0 -73.195743,18,14,9,432,0 -74.307870,16,18,8,384,0
-74.009658,16,30,16,384,0 -74.492631,23,28,15,552,0 -73.530642,24,12,11,576,0 -74.288730,12,16,7,288,0
-76.409975,24,19,10,576,0 -74.103112,30,18,14,720,0 -73.324373,22,21,16,528,0 -74.664974,13,18,8,312,0
-74.931848,19,23,16,456,0 -74.938797,22,23,10,528,0 -74.065487,17,23,13,408,0 -74.345719,21,24,6,504,0
-73.734684,26,14,11,624,0 -73.261402,19,13,10,456,0 -74.397509,11,20,8,264,0 -73.665658,18,28,11,432,0
-80.148305,14,17,3,336,0 -75.367658,20,17,10,480,0 -73.361509,19,23,8,456,0 -75.220663,23,10,10,552,0
-73.850954,15,6,7,360,0 -73.803077,23,19,15,552,0 -75.387450,16,24,8,384,0 -74.332398,26,20,13,624,0
-73.486400,30,16,12,720,0 -74.070112,25,19,12,600,0 -75.639367,8,18,8,192,0 -74.124777,21,27,7,504,0
-74.448658,15,21,9,360,0 -74.696809,20,24,9,480,0 -73.662946,16,11,7,384,0 -74.982700,16,15,6,384,0
-76.944418,15,20,5,360,0 -77.519006,16,20,6,384,0 -74.457543,15,16,8,360,0 -75.522533,19,16,11,456,0
-73.064538,17,18,10,408,0 -75.358093,26,17,9,624,0 -76.812154,12,20,8,288,0 -75.371587,18,17,8,432,0
-74.191030,25,24,15,600,0 -74.574985,13,23,11,312,0 -73.654318,13,21,14,312,0 -73.267139,23,16,10,552,0
-74.383028,18,19,7,432,0 -73.955318,26,14,7,624,0 -73.622797,24,24,14,576,0 -75.446703,15,14,6,360,0
-73.381368,16,20,10,384,0 -73.858636,17,10,7,408,0 -75.074575,17,13,7,408,0 -74.819940,10,25,5,240,0
-74.395761,20,22,12,480,0 -73.623964,22,26,11,528,0 -76.734867,14,24,7,336,0 -73.688575,16,20,11,384,0
-75.569005,16,23,6,384,0 -72.958245,18,18,12,432,0 -76.231267,13,16,8,312,0 -73.893975,19,26,12,456,0
-74.263449,11,24,12,264,0 -75.578687,15,21,9,360,0 -75.483980,17,9,5,408,0 -75.082046,22,19,9,528,0
-76.045798,11,14,4,264,0 -74.913220,11,30,7,264,0 -73.605480,19,24,12,456,0 -76.798905,12,16,5,288,0
-75.327455,13,18,9,312,0 -74.255896,15,27,11,360,0 -74.136090,21,17,13,504,0 -73.247438,22,17,13,528,0
-74.538815,21,20,10,504,0 -74.828218,14,12,5,336,0 -76.405040,8,18,3,192,0 -74.591097,16,32,10,384,0
-74.624356,22,15,7,528,0 -74.099457,27,18,10,648,0 -73.987547,22,19,11,528,0 -73.718195,18,6,8,432,0
-74.218613,9,25,10,216,0 -73.401999,15,22,12,360,0 -74.431531,19,17,5,456,0 -74.905966,19,18,10,456,0
-75.503178,13,20,7,312,0 -74.545974,20,16,6,480,0 -74.347818,15,13,8,360,0 -74.085904,20,20,12,480,0
-74.794282,14,17,8,336,0 -74.117192,17,19,11,408,0 -73.883236,21,21,10,504,0 -74.095613,15,14,8,360,0
-73.688912,23,21,10,552,0 -73.988942,16,13,7,384,0 -73.456764,17,11,10,408,0 -74.391684,16,16,10,384,0
-76.102881,19,28,11,456,0 -75.075371,15,19,7,360,0 -73.450701,19,17,12,456,0 -75.975352,9,8,6,216,0
-74.757635,21,21,12,504,0 -73.803702,19,21,12,456,0 -74.252950,23,21,8,552,0 -75.086156,17,19,9,408,0
-73.368811,17,11,10,408,0 -74.221964,11,14,9,264,0 -72.825894,23,20,16,552,0 -74.813283,17,20,10,408,0
-73.564840,25,19,13,600,0 -74.814937,20,12,4,480,0 -74.784969,16,18,9,384,0 -75.840180,4,12,6,96,0
-76.028414,9,22,10,216,0 -74.198960,24,16,7,576,0 -75.011602,11,23,6,264,0 -74.211693,15,14,7,360,0
-74.582294,17,22,8,408,0 -74.171078,18,19,12,432,0 -75.685857,17,17,5,408,0 -74.434558,22,23,11,528,0
-75.842901,13,18,7,312,0 -74.483244,16,23,7,384,0 -73.172276,24,27,16,576,0 -74.287715,16,18,8,384,0
-74.473794,21,11,5,504,0 -75.315034,14,14,6,336,0 -74.470711,20,15,8,480,0 -74.142460,21,25,13,504,0
-74.561815,17,15,8,408,0 -74.063563,23,19,7,552,0 -73.937816,15,15,8,360,0 -75.915583,15,14,6,360,0
-74.098400,24,23,11,576,0 -73.713535,23,16,12,552,0 -73.255080,26,22,13,624,0 -73.797368,19,22,14,456,0
-76.478049,13,18,5,312,0 -75.735881,26,14,6,624,0 -74.967596,10,13,6,240,0 -74.776753,21,13,6,504,0
-73.998453,20,40,16,480,0 -75.658563,9,17,7,216,0 -73.951020,21,23,17,504,0 -73.603573,20,12,9,480,0
-73.362708,23,10,7,552,0 -74.552096,11,15,5,264,0 -75.051492,18,24,12,432,0 -73.773436,20,19,11,480,0
-75.242733,15,8,8,360,0 -75.000939,16,17,8,384,0 -74.747014,13,17,8,312,0 -74.007199,23,23,16,552,0
-74.421876,18,16,6,432,0 -74.275589,15,18,7,360,0 -73.224742,17,17,8,408,0 -75.206180,12,16,7,288,0
-74.605343,12,27,10,288,0 -73.925822,32,12,19,768,0 -74.513312,16,4,5,384,0 -74.706493,17,23,12,408,0
-73.932681,13,25,11,312,0 -74.606165,17,17,7,408,0 -73.742384,33,21,14,792,0 -73.380916,18,23,15,432,0
-74.361140,12,24,12,288,0 -73.361940,24,21,14,576,0 -74.323979,12,17,8,288,0 -73.692364,18,19,7,432,0
-75.754067,12,20,6,288,0 -74.140276,17,22,9,408,0 -75.124095,19,18,6,456,0 -74.758620,22,20,6,528,0
-73.833127,21,12,10,504,0 -74.829623,14,17,4,336,0 -74.879281,12,21,12,288,0 -75.910219,9,25,12,216,0
-73.954987,20,21,14,480,0 -74.808758,17,29,16,408,0 -73.996072,12,21,12,288,0 -74.791405,13,19,8,312,0
-75.714461,18,12,3,432,0 -74.884080,16,17,5,384,0 -73.971880,24,20,14,576,0 -73.311181,21,27,16,504,0
-74.099022,17,22,10,408,0 -74.223775,17,25,9,408,0 -74.123779,20,17,9,480,0 -74.856633,14,19,7,336,0
-75.737767,12,12,6,288,0 -73.829261,20,15,13,480,0 -75.666803,20,23,5,480,0 -74.395178,19,20,5,456,0
-74.754271,20,13,10,480,0 -75.152513,26,22,10,624,0 -73.901292,16,12,12,384,0 -73.680699,19,10,6,456,0
-74.355454,20,19,6,480,0 -74.222502,18,18,10,432,0 -74.373202,21,20,11,504,0 -74.214533,22,14,8,528,0
```

---

## Appendix E.5: 8,192-`w` (8 `FIB`s x 1,024 `w`) Exact Entry-Level `equal-G` Panel Summary

Exact PRNG & draw specification (`splitmix64`, 1,024 i.i.d. uniform `w` draws per EACH of the 8 kept `FIB`s `hi in {2, 770, 258, 514, 1, 769, 10, 778}`; seed `0x3510000015` for `fi = 0..5`, `0x3510000019` for `fi = 6..7`):
```python
def splitmix64(x):
    x = (x + 0x9e3779b97f4a7c15) & 0xFFFFFFFFFFFFFFFF
    z = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & 0xFFFFFFFFFFFFFFFF
    return x, z ^ (z >> 31)
# For each fi in 0..7, draw 1,024 i.i.d. w = r >> 32; map every distinct key k=(gi,a2) with exact multiplicity m(k)
# to bucket G(k) = (s0((a2 + w) & M) - a2 - KAP[gi]) & M; compute R_eq(fi, w) = (sum_g S(g)^2 - sum_k m(k)^2) / EN[fi].
```
Block SHA-256: `914e8b6f0326e0cff13f432c90d9a51529278dc7309d511f81b5abfeb7f9a57b` (`fi hi fib en keys ndraw mean_req sd_req max_req max_S` across all 8 kept `FIB`s; verified by Appendix E.3):

```text equal-g-8fib
# fi hi fib en keys ndraw mean_req sd_req max_req max_S
0 2 0x008d17b4 102942520 32182636 1024 2.4825605291e-02 7.4893346077e-04 2.8515058695e-02 24
1 770 0xc08d17b4 102761816 32106422 1024 2.4814638146e-02 7.9037670015e-04 2.8622966336e-02 28
2 258 0x408d17b4 34374408 10752950 1024 9.1703691236e-03 6.5384113804e-04 1.2942244707e-02 24
3 514 0x808d17b4 34193704 10676736 1024 9.1471566803e-03 6.6384438887e-04 1.2689646024e-02 24
4 1 0x004d17b4 30920328 13799136 1024 7.6566742405e-03 3.7102519441e-04 9.2601216908e-03 12
5 769 0xc04d17b4 30868248 13766862 1024 7.6321047805e-03 3.5871764400e-04 9.4093451627e-03 12
6 10 0x028d17b4 18482704 8243408 1024 5.0301294946e-03 4.7423894030e-04 7.2485064956e-03 12
7 778 0xc28d17b4 18429536 8215048 1024 5.0412094146e-03 5.0051182515e-04 7.9796908615e-03 12
```
