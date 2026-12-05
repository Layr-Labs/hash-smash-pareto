# 39-Round SHA-256 Ordinary Collision at `2^93.738263187929` Canonical Complete-Hash Equivalents via Counter-Free Narrow-Width `v7` Word-RAM with 23 Metered Coarse Event Counters, 4-Carrier Pairwise-Disjoint Tail (`C0..C3`), `id=351` 6-`FIB` `F9`-Biased Synergy, and 130-Block 29-Bit `K4` Sweep

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7.json`, exploratory lane).
**Claimed resources:** `time_log2 = 93.738263187929` `canonical-complete-hash-equivalents` (`B = 975928470876017130460178555968112` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-0.098100` full bits (`1.07x` faster) below live `r = 39` frontier `7178e6ba` at `93.836362980234`**, **`-0.324337` bits below `ed3c6548` at `94.062600225259`**, **`-2.132566` bits below `af429d1e` at `95.870829123984`**, and **`-5.334193` bits below `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` billing the **ENTIRE allocated `23,600`-word static array `RM = [0]*23600` (`755,200 B`, zero omitted words)** + `250,000 B` instruction/runtime envelope + `1,000` stack/register words (`32,000 B`, covering all `646` `step_syn_fixed` locals + `245` fixed register-tuple words `P/S/T/K` + `109` outer frame/scalar registers incl. `Attack`'s 23 scalar event counters `e0..eM`) = **`K4_MEM = 1,037,200 B <= 1,048,576 B`**, `11.1 KiB` headroom across ALL phases: Phase S peak `m.p = 22,338 <= 23,500`, Phase W peak `m.p = 23,264 <= 23,500`, `Mach.h` output at `RM[23584..23599]`, zero memory penalty: `normalizedTimeMemoryLog2 = 93.738263187929 + max(0, 20.0 - 20) = 93.738263187929`), `preprocessing_log2 = 88.795397592366` (unconditionally charging ALL THREE exhibited pure-`Mach` offline stages: Stage-1 SFS `2^81` + Stage-3 `stage3_sel` `H_SEL = 12,288,000` literal `sha256-r39` compressions plus Stage-1 `4,096 * 2^80` + Stage-2 `2^51` + Stage-3 `stage3_sel` `AUX_SEL = 2,360,635,099,632` offline auxiliary word-RAM ops plus `40,000,000` startup ops -> `G_preproc = 31729788635887945084639701052816` divided by `59,073`, covering full from-scratch Stage-1 SFS + Stage-2 `id=351` + Stage-3 pure-`Mach` `(EV_MAX, GB_E)` calibration from `K4_BW = 55 << 68` (smallest `n << 68 >= BW_REQ`); only the `K4_BW` multiplier `55` depends on external validation panels `HOLD`/`EN`/`equal-G`/`mate-112` or Appendix E.3), `nonuniform_advice_log2_bytes = 10.0` (`1,024 B` conservative upper bound covering the `224 B` core advice plus all embedded algorithm/ledger/guard/parameter constants even under uncompressed 32-bit encoding), `success_probability = 0.39` (online collision bound `>= 0.392` minus exploratory heuristic offline construction failure allowance `eps_prep <= 0.001` under `H3-advice-construction` -> `>= 0.391 > 0.39`, `+0.001` strict slack).
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65493 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `8217272a5f84576bd24aff83f904271453e22a4a7652b847f416e17b2a9536ad`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]`, **ZERO `Mach` counters anywhere in production code above `# KAT HARNESS`**), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation, static straight-line `23 x 18` primitive bound matrix (Theorem 4.1), or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen **counter-free production `Mach`** + **23 metered algorithmic event counters `s.e0..s.eM`** (updated strictly via metered `m.a3(s.eX, 1)` and guarded via metered `s.C(q)` with ZERO unbilled counter-update additions anywhere in the algorithm; external diagnostic subclass `AM_(Mach)` exists strictly inside `# KAT HARNESS` `L907` and is NEVER instantiated by `Attack` or `k4_drive`; verified **100.000% 0-op bit-for-bit identical** between `walk_engine_v17.c` and shipped Python `Attack` across 3 full `win = 2^24` windows on ALL 18 external primitive counts `CDIFF = (0,)*18`, ALL 23 algorithmic event counters `EDIFF = (0,)*23`, all `2,688` 3-tuple claws `(a0, a1, u)`, `f9`, `f9k`, and `guard_fail == 0`), applying a **33-way Bonferroni simultaneous adjustment (`alpha_i = 0.01 / 33 = 1/3300`)** across all 33 statistically estimated ledger parameters:
  - **26 finite-sample distribution-free bounds (zero Gaussianity assumption):** exact Clopper-Pearson on binary retention `R_LB` (`1,024/1,024`), exact Clopper-Pearson on cross-claw survival `EPS_KEY` (`1 / 51,336 <= 2.05e-04 << 2^-11 = 4.88e-4`, `2.38x` conservative margin), exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** on the 23 bounded means `MU_E[0..22]` (in `[0, EV_MAX[b]]`, `n = 1,024`), and a **Waudby-Smith-Ramdas betting** bound on `EN_LB` (in `[0, 102,942,520]`, `n = 8,192` windows x `8` claws). The cross-claw entry factor in `DIV` uses the **100% deterministic pointwise ceiling `M_EN = 102,942,520`** (requiring zero second-moment estimation and zero claw-index exchangeability).
  - **7 heuristic Student-t normal-approximation bounds (computed with exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`n = 1,024`, `df = 1,023`, CLT average over `> 10^7` keys) and direct parity-01 4-carrier `p_tail` on `112` runs of shipped `_rm` (`mate-112-v16`, `n = 112`, `df = 111`, sample skew `+1.521`, diagnostic `100,000`-resample bootstrap lower `1/3300` quantile `2^-74.516913 > 2^-74.559205`; normality-based coverage is explicitly disclosed under `H2-entries` and `H-equal-G-transfer`).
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
Every window draws a uniform 512-bit first message block `M0` via two 256-bit oracle draws (`m.Q(s.O)`), computes `cv = Compress_39(IV, M0)` (`1` compression in `m.h(39, m0)`), and searches for a second-block 16-word pair `(M1, M1')` with `M1' = (M1 + KD) mod 2^32 != M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` (`2` compressions in `m.h(s.V, wm)` and `m.h(s.V, w2)`). On equality, `kf` (`L595`) explicitly packs both 128-byte (four 256-bit word) two-block messages `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` via metered `_p` (`RM[s.ma..s.ma+3]`, `RM[s.mb..s.mb+3]`) and sets `s.u = 1`, halting `k4_drive` cleanly with both colliding 128-byte messages stored in `RM`. Identical 128-byte lengths yield identical FIPS 180-4 third padding blocks `P_1024`, so `SHA256_39(Msg_A) == SHA256_39(Msg_B)` with `Msg_A != Msg_B`.

### 1.3 Summary of breakthroughs (`-0.098100` full bits below live frontier `7178e6ba`, `-0.324337` below `ed3c6548`, `-2.132566` below `af429d1e`, `-5.334193` below `34f315ca`)
1. **Counter-Free, Exception-Free Production Narrow-Width `v7` Word-RAM + 23 Metered Coarse Event Counters + Exact `23 x 18` Static Matrix (Section 4.2, building on `ed3c6548`):** Production `class Mach` (`L26`) maintains **ZERO primitive counters (`c0..cH`)** and `Attack`/`k4_drive` use **ZERO native Python exceptions (`try`/`except`/`raise`)** for attack control flow — eliminating every unbilled counter-update addition and exception dispatch at the architectural root. Instead, `Attack` maintains **23 explicit 32-bit algorithmic event counters `s.e0..s.eM`** incremented strictly via metered `m.a3(s.eX, 1)` (plus branchless `m.a3(s.eI, t24)` in `k4q`) and guarded via metered `s.C(q)` (`10,311` gates incl. caller return branch) setting a 1-bit metered halt flag `s.W = 1` propagated solely through metered `m.j3(s.W)`/`m.z3(s.W)` register checks, while `k4_drive` accumulates them in `RM[A.gb..A.gb+22]` via metered 256-bit `Mach` ops. Theorem 4.1's exact straight-line `23 x 18` matrix maps `GB_E[0..22]` and `K4_BW` deterministically to exact worst-case primitive bounds `N_online[0..16]` and exact `H_ONLINE = GB_E[0] + 2 * GB_E[22]` (`1.0390x` tightness ratio, mean `53.538B` actual vs `55.624B` linear bound, `0` violations across all `13,315/13,315` panel windows). Replacing coarse 256-bit arithmetic/addressing (`3,827`-gate `ld/st`, `6,144`-gate variable shifts) with statically bit-masked 16/32/64-bit `integer_caps_by_width` primitives (`183`-gate branchless clamped 16-bit `m.d`/`m.t`) cuts per-window gate cost **`1.65x`** vs `91.57B`.
2. **4-Carrier Pairwise-Disjoint XOR-State Tail `C0..C3` + Exhaustive `2^32` 4-Carrier Mate-Row-19 Proof (Sections 5.3–5.4, inspired by `ed3c6548`):** Summing 4 pairwise-disjoint rounds `18..22` XOR-state carriers (`C0..C3`, verified disjoint on `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])`) lifts the direct parity-01 Bonferroni-33 Student-t tail LCB to **`p_tail = 2^-74.559205`** (`+0.10` full bits above single-carrier `C0`), while our exhaustive `2^32` 4-carrier mate-row-19 census (`mate_row19_4c_v16.c`, `|P_4c| = 73,216`, `|D_4c| = 11,428,043`) proves **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** across ALL same-carrier and cross-carrier mate pairs in `C0 U C1 U C2 U C3`.
3. **`id=351` Multi-`FIB` Arbitrary Bit-Drop Synergy (`DROP = {22, 25, 30, 31}`, `NB = 28`, 6 kept `FIB`s, Section 2.4) + Zero-False-Merge `F9`-Biased Bijection (Section 3):** Adopting `af429d1e`'s high-density `id=351` witness with `k = 4` bit-drop (`WIN = 2^24`, `GATE = 896`, 100% lossless 16,384-word DP table) and our exact GF(2) RREF `F9`-biased bijection + 7-bit `C_w9` screen delivers `4,297,893.79` mean `F8`-valid entries/claw (`8,192 x 8 = 65,536` real claws -> distribution-free betting bound **`EN_LB = 4245955.50`**).
4. **Register-Resident `step_syn_fixed` (`290.56k` gates/step, `0` dynamic loads/stores) + 29-Bit Branch-Free 130-Block `K4` Sweep (`k4`, `L500`, Section 4.1) + Tight `EPS_KEY = 2^-11` Cross-Claw Ceiling (`1 / 51,336` Clopper-Pearson UCB `2.05e-04 << 2^-11`)**: Cuts `DIV` from `0.097` to **`0.023213`** (`-0.11` bits).
5. **Complete `< 1 MiB` RAM Billing (`K4_MEM = 1,037,200 B <= 2^20`), Complete 3-Stage Exhibited Pure-`Mach` Offline Preprocessing Budget (Stage-1 `2^81` SFS + Stage-2 `id=351` + Stage-3 `stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration under `EV_SEL` from `K4_BW = 55 << 68` (smallest `n << 68 >= BW_REQ`), zero floats), and Disjoint External 33-Way Bonferroni Validation (Sections 2.6, 4.3, 5–6).**

---

## 2. Complete Algebraic Specification of `id=351`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Full 3-Stage Offline Preprocessing Construction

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
Combined with `KD` (`20 B` nonzero words) and all embedded program/budget/guard/screen parameters (`EV_MAX`, `GB_E`, `K4_BW`, `<= 780 B` even under uncompressed 32-bit encoding), total hardcoded nonuniform advice and configuration constants are strictly `< 1,024 B`; we declare **`nonuniform_advice_log2_bytes = 10.0` (`1,024 B`)** in `claim.json`. All resident runtime tables (`KQ`, `KT`, `KF`, `KL`, `KB`, `KP`, `KM`, `FM`, `RI`, `FS`, `WC`) are computed deterministically at startup by `Mach`-metered `_init_setup()` (`L379-L396`), freeing every temporary array upon return.

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem for `id=351` (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, mx)` and `(CV_PUB, M_PUB)`:
- **Message 1 (`W`):** Setting `E[12..15] = TE`, `W[12..15] = TW`, and `A[8..11] = TA` uniquely fixes `A[12..15]` via `A[r+4] = (E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32` for `r = 8..11`, propagating bit-for-bit through rounds `12..15` to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + KD) mod 2^32`), round 8 -> 9 (condition R5):** Bit 30 of `TE[0] = 0x899478a0` is `0`, so `E2[12] = TE[0] ^ 0x40000000`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (R5), fixing `E2[13]` and `A2[13]`.
- **Message 2, round 10 (condition R2):** `R2 = (E1[13] ^ E2[13]) & M` has exact popcount `8`; `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2) == (EB1 & R2)`** (R2). Since `R2 & K4C == 0`, every `E[11] = EB1 | m` (`m submask K4C`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` propagate under `TW + KD[12..15]` through rounds `12..15` to **exact 0-diff equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]` (verified live across 16 sampled active groups + all 6 kept fibres in `r39-transplant-claw` and bit-exact identical to Table 21 on rounds `16..42`).

### 2.3 Complete explicit message-word equations, `_h4`, and `W[17]` decoupling (PROVED)
Let `(a0, a1, a2, a3) := (A[4], A[5], A[6], A[7])`, `(t_a0..t_a3) := TA`, `(t_e0..t_e3) := TE`, `(t_w0..t_w3) := TW`, and define the fixed `id=351` constants computed in `_init_setup()`:
- `C11 := (t_a3 - S0(t_a2) - MAJ(t_a2, t_a1, t_a0)) mod 2^32`, `C0_ := (t_a2 - S0(t_a1)) mod 2^32`,
- `WC1 := (t_e3 - t_a3 - C11 - S1(t_e2) - CH(t_e2, t_e1, t_e0) - K[11]) mod 2^32`,
- `t0 := (t_a1 - S0(t_a0)) mod 2^32`, `t1 := (t_e1 - t_a1 - S1(t_e0) - K[9]) mod 2^32`, `CB := (t1 - t0) mod 2^32`, `TC := (CB + FC) mod 2^32`.

Given any chaining value `cv = (c0..c7)` and `(a0, a1, a2, a3)`, `kw_m(m, cv, a0, a1, a2, a3, A_, E_, W_)` (`L516`) fixes `A[0..3] = (c3, c2, c1, c0)`, `E[0..3] = (c7, c6, c5, c4)`, `A[4..7] = (a0..a3)`, `A[8..11] = TA`, `E[12..15] = TE`, `W[12..15] = TW`, and uniquely recovers `E[4..11]` and `W[0..11]` via rounds `r = 0..11`:
- For `r = 0..7`: `T1[r] = (A[r+4] - S0(A[r+3]) - MAJ(A[r+3], A[r+2], A[r+1])) mod 2^32`, `E[r+4] = (A[r] + T1[r]) mod 2^32`, `W[r] = (T1[r] - E[r] - S1(E[r+3]) - CH(E[r+3], E[r+2], E[r+1]) - K[r]) mod 2^32`.
- For `r = 8..11`: `T1[r] = (E[r+4] - A[r]) mod 2^32` and `W[r] = (T1[r] - E[r] - S1(E[r+3]) - CH(E[r+3], E[r+2], E[r+1]) - K[r]) mod 2^32`.
In closed form, the key words decouple as:
- `E[11] = (a3 + C11) mod 2^32`, `W[11] = (WC1 - a3) mod 2^32` (depend ONLY on `a3`).
- `t16(a3) := (C0_ - MAJ(t_a1, t_a0, a3)) mod 2^32`, `E[10] = (a2 + t16(a3)) mod 2^32`, `C17K(a3) := (s1(t_w3) + t_e2 - t_a2 - S1(t_e1) - CH(t_e1, t_e0, E[11]) - K[10]) mod 2^32`, and `W[10] = (C17K(a3) - s1(t_w3) - t16(a3) - a2) mod 2^32`.
- `E[9] = (a1 + t0 - MAJ(t_a0, a3, a2)) mod 2^32`, `E[8] = (a0 + t_a0 - S0(a3) - MAJ(a3, a2, a1)) mod 2^32`, `W[9] = (CB + h4(a2, a3) - a1) mod 2^32`, where `h4(a2, a3) := (MAJ(t_a0, a3, a2) - CH(t_e0, E[11], E[10])) mod 2^32`, and `W[8] = (t_e0 - 2*t_a0 - K[8] + S0(a3) - S1(E[11]) - a0 + MAJ(a3, a2, a1) - CH(E[11], E[10], E[9])) mod 2^32`.
- **Claw-walk functions `f_even(a0)`, `f_odd(u)`, and `recover_a1(cv, a0, u)` (explicit from `W[16] == G16`):**
  For a fixed `cv = (c0..c7)`, `_cm(m, cv)` defines `t2 := (S0(c0) + MAJ(c0, c1, c2)) mod 2^32`, `eb := (c3 - t2) mod 2^32`, `k0 := (-t2 - c7 - S1(c4) - CH(c4, c5, c6) - K[0]) mod 2^32`, `c6k := (c6 + K[1]) mod 2^32`, `cw := (G16 - s1(t_w2) - TC - k0 + c6k) mod 2^32`, `CA1 := (c6k - cw) mod 2^32`, and `Cw9 := (TC - CA1) mod 2^32`. Because `W[0] = (a0 + k0) mod 2^32`, `E[4] = (a0 + eb) mod 2^32`, and `W[1] = u = (a1 - S0(a0) - MAJ(a0,c0,c1) - c6 - S1(E[4]) - CH(E[4],c4,c5) - K[1]) mod 2^32`, expanding `W[16] = (W[0] + s0(W[1]) + W[9] + s1(W[14])) mod 2^32` with `W[9] = (TC + diff - a1) mod 2^32` yields the exact claw equation `f_even(a0) - f_odd(u) == diff (mod 2^32)` where:
  $$f_{\text{even}}(a_0) := \big(\text{cw} + S_0(a_0) + \text{MAJ}(a_0, c_0, c_1) + S_1(a_0 + \text{eb}) + \text{CH}(a_0 + \text{eb}, c_4, c_5) - a_0\big) \bmod 2^{32},$$
  $$f_{\text{odd}}(u) := (s_0(u) - u) \bmod 2^{32}, \qquad \text{recover\_a1}(cv, a_0, u) := \big(s_0(u) + a_0 + \text{CA1} + \text{diff}\big) \bmod 2^{32},$$
  with `diff := (f_even(a0) - f_odd(u)) mod 2^32`.
- **`W[17]` decoupling:** Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (-S0(a1) - MAJ(a1, a0, c0) - c5 - S1(E[5]) - CH(E[5], E[4], c4) - K[2]) mod 2^32` (so `W[2] = (a2 + w2b) mod 2^32`, with `w2b` depending ONLY on `(cv, a0, a1)`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, `W[17] == W7` is `s0(y) == (y + kappa(a3) + W7 - u - w2b) mod 2^32`.
For `id=351` restricted to `MV = 0x1a400000` (`((kappa >> 22) & 127) == 0x69`), there are `192` groups (`1,536` `F11`-valid `a3` classes in `EB1 | m`, `8` classes/group), of which **`104` groups (`832` classes across `26` nonzero `FL2` values, `130` flat 256-lane blocks, `29,788` prefixes)** have nonzero `a2` solutions on the 6 kept fibres.

### 2.3a Algebraic Bijection, Exhaustive `2^32` `s0(y) - y` Census, and 100-Claw Real-Survivor `W[17]` Uniformity (`H5-w17-uniform`)
1. **Exact algebraic bijection theorem (PROVED / EXHAUSTIVE):** `s0(x)` is an exact `GF(2)`-linear bijection on `Z_{2^32}` (verified across all `4,294,967,296` inputs). Hence for any fixed `(a2, a3)` and `u`, $w_{2b} \mapsto W[17](w_{2b})$ is an exact bijection on `Z_{2^32}`, so uniform `w2b` hits `W[17] == W7` with exact probability `2^-32`.
2. **Exact exhaustive `2^32` census of `g(y) = (s0(y) - y) mod 2^32` (EXHAUSTIVE):** `|Im(g)| = 2,721,603,628 / 2^32 = 0.633673`, maximum fiber multiplicity `14`, exact second moment `E[|g^{-1}(r)|^2] = 1.99153177 < 2.0`.
3. **100-claw real-survivor `id=351` empirical `W[17]` uniformity test (MEASURED):** Across `100` real `scr_cw9_m`-screened `id=351` claws (`200,000` DP-sampled valid entries, `14,098` passing `F8` = `0.07049` vs `9/128 = 0.07031`), all four 8-bit bytes of `W[17]` are consistent with uniform (`chi^2_255`: byte 0 = `260.23` `z = +0.23`, byte 1 = `249.04` `z = -0.26`, byte 2 = `249.69` `z = -0.23`, byte 3 = `309.00` `z = +2.39`; Bonferroni-4 `p > 0.04`).

### 2.4 Exact Arbitrary Bit-Drop Multi-`FIB` Theorem (`DROP = {22, 25, 30, 31}`, PROVED)
Let `FC = 0x008d17b4` (`F2 = 0x0d17b4`), `TC = (CB + FC) mod 2^32`, and $S_{\text{drop}} = \{22, 25, 30, 31\}$ ($k = 4$, $NB = 28$). Define $\pi(v) \in \{0,1\}^{28}$ retaining all bits $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, with $\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}$ and $\text{FIB}_{\text{act}} := (\text{FC} + \text{diff}) \bmod 2^{32}$. Then:
1. Shared bits $0..21$ cancel identically with zero borrow, so $\text{FIB}_{\text{act}} \equiv \text{0x0d17b4} \pmod{2^{22}}$ unconditionally.
2. Among all reachable `hi = FIB_act >> 22`, our 6 kept high-density fibres `hi in {2, 770, 258, 514, 1, 769}` (with `EN >= 30,000,000`: `102,942,520`, `102,761,816`, `34,374,408`, `34,193,704`, `30,920,328`, `30,868,248`, capturing `45.3%` of `F9` claws with mean `EN = 61.35M`) carry exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence for every `(a2, a3)` satisfying `_h4(a2, a3, FIB_act) == 1`. $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** With `a1 = recover_a1(cv, a0, u) = (s0(u) + a0 + CA1 + diff) mod 2^32` and `C9_act = (TC + diff) mod 2^32`, subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (\text{TC} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified live on every seeded random multi-`FIB` trial of `r39-transplant-claw` (`w9_diff_cancel = 1`).

### 2.6 Complete 3-Stage From-Scratch Offline Preprocessing Construction (`H3-advice-construction`, `preprocessing_log2 = 88.795397592366`)
Under `collision-gates-v2`, EVERY bit of nonuniform advice and algorithm calibration (`<= 1,024 B`, `nonuniform_advice_log2_bytes = 10.0`) must have its full from-scratch construction cost charged in `gate-ledger.json` and `claim.json` without assuming the advice it constructs or omitting parameter-selection runs. We exhibit **zero-circularity, zero-advice-input** static-RAM Stage-1 and Stage-2 routines directly inside `experiments/r39joint_k8_f9syn_k4.py` and explicitly charge **ALL THREE offline preprocessing stages** (`Stage 1 + Stage 2 + Stage 3`):

- **Stage 1 — Complete Exhibited Static-RAM Capped Word-RAM 39-Round SFS Solver (`stage1_sfs_search(m, orc, na, nb)` at `L417-L442` calling `_V` at `L405`, `_f` at `L402`, `_N` at `L403`, `_mk` at `L404`, `_j` at `L397`, and public Table-21 ROM; ZERO `CV_PUB`/`M_PUB` input):**
  Starting exclusively from public SHA-256 constants `K[0..38]`, public `KD`, and public ePrint 2026/1120 Table-21 rounds `12..23` signed differential masks (`_T1` loaded into static ROM; **ZERO `CV_PUB`, ZERO `M_PUB`, ZERO `mx` input**), `stage1_sfs_search` carves `144` scratch words (`A1[12], E1[12], A2[12], E2[12], w1[24], w2[24], oa[20], oe[20], cv[8]`) via `m.Z` (`s1_init = 913` one-time ops, `m.p = 4205 <= 23,500`) and executes:
  1. **Exhibited Phase 1A (`na <= 2^40`):** Draws random rounds-`12..15` state `(A1[0..3], E1[0..3])` and `w1[12..15]` via 2 `m.Q(orc)` calls, sets `(A2, E2) = (A1 ^ _D1[0..3], E1 ^ _D1[4..7])` and `w2[12..15] = w1[12..15] + KD[12..15]`, deterministically pins `E1[16..17]` via `_N`, steps rounds `16..17` via `_f`, and breaks once rounds-`16..17` XOR differences match `_D1[8..11]`. Exact live-metered cost: `551 <= 1,024` ops/iter (`0` compressions) -> `<= 2^50` ops worst-case.
  2. **Exhibited Phase 1B (`nb <= 2^80`):** Draws `w1[8..11]` and 6 masked round-`18..23` `E` words via 2 `m.Q(orc)` calls, checks `m.iF(w1[8..10])` and `m.iF11(w1[11])`, pins/steps rounds `18..23` via `_N`/`_f` checking Table-21 value and difference masks via `_mk`, and when `ok == 1` invokes `_V` (`L405`), which backward-expands `w1[7..0]`, inverts rounds `15..0` via `_j` to recover `cv[0..7]`, forms `w2 = w1 + KD`, and runs **2 literal `m.h` compressions** comparing all 8 output words via `m.nq`. Exact live-metered cost: filter `1442` ops + `_V` verifier `2029` ops + `2` `m.h` compressions -> worst-case **`1442 + 2029 = 3471 <= 4,096` ops/iter** + `<= 2` literal `m.h` compressions/iter -> `<= 4,096 * 2^80` aux ops + `2^81` target compressions. Metered live in `r39-transplant-claw` Trial 0 (`stage1_ops = 8406 <= 65,536`, `m1.c[17] == 4`).
  - **Exploratory heuristic basis for Stage-1 success (`H3-advice-construction`, `eps_prep <= 0.001`):** ePrint 2026/1120 (Tables 21 & 23) solves this exact 39-round SFS path in `93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` compressions (`< 200 KiB` RAM) — **`> 2^38x` cheaper** than our charged `2^81`-compression budget (`sfs_collision = 1` verifies the `id=351` witness via literal compressions). Under independent-restart scaling at expected cost `<= 2^43` compressions across `2^81` budgeted compressions, `exp(-2^38) << 10^-6`, and we conservatively allocate exploratory heuristic allowance `eps_prep <= 0.001` inside `+0.002` slack (`0.392 - 0.001 = 0.391 > 0.39`).

- **Stage 2 — Non-Circular Round-15..12 Inversion, `popcount(r2)==8` Verification, Golden-Ratio Full-Period `2^24` Submask Bijection, Hard `mx = 10,000` Cap, and Complete 16-Word Output (`stage2_id351_search` at `L443-L486`):**
  Takes **ONLY** a verified Stage-1 round-16 SFS collision state `(ba, be, ca, ce, w0)` + random coins `orc` + loop bounds `(nt, ne, nl, mx=10000)` — receiving **ZERO `TA`, ZERO `TE`, ZERO `TW`, ZERO `EB1`, ZERO `K4C`, ZERO `R2`, ZERO `F2`:**
  1. `_j(..., 4, 12)` inverts rounds `15..12` backward on both messages; checks `(e0 >> 30) & 1 == 0`, `f0 == e0 ^ D8`, and exact round-9 diff `f1`.
  2. Derives `r2 = (e1 ^ f1) & M`, **verifies `popcount(r2) == 8`** via `Mach`-metered 32-bit loop (matching `id=351`'s `2^24` free `nr = ~r2 & M` space), solves the `<= 256`-point `r2` submask loop to derive `er = EB1 & R2`, and enforces a hard `ec < mx = 10,000` cap on qualifying tuples.
  3. Sweeps `nr` via the **PROVED FULL-PERIOD `nr`-BIJECTION** `st = (0x9e3779b9 & nr) | (nr & -nr)`, `qv = ((qv | r2) + st) & nr` (exact additive generator of `Z_{2^24}` on the 24 bits of `nr`), checking dual-target `m.iF11(wc - x)`, running the `< 32 KiB` (`hs[1024]`) chunked `F2` histogram, and writing the complete **16-word Stage-2 advice record `RM[ot:ot+16]`** (`T_A[0..3], T_E[0..3], T_W[0..3], er, r2, l0, best_cnt`).
  - **Live non-circular verification (`r39-transplant-claw` Trial 0):** Invoked directly on the verified Stage-1 SFS collision state `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], mx[12:16])` + `_o(9)` with `(nt=2, ne=9216, nl=512)` and zero Stage-2 advice inputs: derives `r2 == EB1 & R2`, discovers `stage2_cnt = 3 >= 1` dual-target `F11` classes, populates `RM[ot:ot+16]` (`c2 = 2 > 0`), runs in `stage2_ops = 208,759` ops (`m.p = 5145 <= 23,500`), and asserts **`m2.c[17] == 0`**.
  - **Worst-case Stage-2 budget (`< 2^45 << 2^50` aux ops, `0` compressions, `< 1 MiB` RAM):** Streaming up to `2^32` tuples (`~3e12` ops) + `<= mx = 10,000` qualifying tuples x `2^24` `nr`-bijection steps + `4,096` chunks totals `< 2^45 << 2^50` aux ops with `0` target compressions.

- **Stage 3 — Exhibited Pure-`Mach` `4,096`-Window `(EV_MAX, GB_E)` Calibration (`stage3_sel` `L890-L901`, `EV_SEL`, `H_SEL = 12,288,000`, `AUX_SEL = 2,360,635,099,632`):**
  With the outer window limit fixed as the 6-bit compile-time constant **`K4_BW = 55 << 68 = 16233134784864405422080`** (smallest `n << 68 >= BW_REQ`, Appendix F), the exhibited counter-free pure-`Mach` routine `stage3_sel(oracle, nw=4096, win=WIN)` (`L890-L901`, above `# KAT HARNESS`) derives **BOTH** the 23-event per-window cap `EV_MAX[0..22]` **AND** the 23-event global budget `GB_E[0..22]` with **ZERO floating-point arithmetic, ZERO division, ZERO library functions, and ZERO uncharged calibration**:
  - It allocates `y = A.gb` (`23` words, running max) and `z = a.Z(23)` (`23` words, running sum; peak `m.p = 23,287 <= 23,500`, total init `115,446 <= 150,000` ops inside the exact same `< 1 MiB` fixed `RM[0..23599]`), executes `4,096` independent `win = 2^24` windows (`seeds 8,100,001..8,104,096`) under explicit hard `EV_SEL = (2000,100000,100000,2000,300000,800000,600000,300000,400000,200000,500000,300000,50000,200000,200000,50000,50000,1000,100000,20000,20000,50000,500)`, and updates both `RM[y+j]` (running max via `a.d`, `a.l3`, `a.t`) and `RM[z+j]` (running sum via `a.d`, `a.A`, `a.t`) in **`<= 419 <= 480 = K4_DRV` ops/window**.
  - After the 4,096-window loop (`L900`), it executes a single 23-coordinate pure-`Mach` integer reduction (`2` exit + `48` loop-guard + `23 * 56 = 1,288` body, where `_m(a, num, 55)` runs exactly `6` bit iterations = `37` ops -> **`1,338 <= 4,096 = ST3_RED_CAP` ops total**, `0` floats, `0` compressions):
    - `EV_MAX[j] = max_ev[j] + (max_ev[j] >> 3) + gF[j] + 32` (`u = b(b(b(u, a.R(u, 3)), gF[j]), 32)` where `b = a.a3`), written to `RM[y+j]`;
    - `GB_E[j] = ((55 * (sum_ev[j] + (EV_MAX[j] << 7) + 65536)) << 56) + EV_MAX[j]` (`D(a.L(_m(a, D(D(L(z, j), a.L(u, 7)), 65536), 55), 56), u)`), written to `RM[z+j]`.
  - Running `stage3_sel` on `seeds 8,100,001..8,104,096` reproduces **BOTH `EV_MAX = (1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43)` AND `GB_E` bit-for-bit** (exact `max_sel` and `sum_sel` per coordinate listed in Section 6.1; verified live for BOTH `RM[_s3.gb+j]` and `RM[_s3.gs+j]` on a fresh organizer seed in `r39k4-window-small` Trial 0).
  - Applying Theorem 4.1's `23 x 18` static matrix deterministically to `EV_SEL`:
    - Per-window target compressions `<= EV_SEL[0] + 2 * EV_SEL[22] = 2,000 + 2 * 500 = 3,000` -> **`H_SEL = 4,096 * 3,000 = 12288000`** target compressions (exact measured across all `4,096` windows: `sel_sum_cH = 530,591 <= 12,288,000`).
    - Per-window auxiliary word-RAM ops `<= 576,326,411 + 480 = 576,326,891` plus final exit & 23-coordinate pure-`Mach` `(EV_MAX, GB_E)` reduction (`1,338 <= 4,096`) plus one-time `Attack.__init__ + a.Z(23)` (`115,446 <= 150,000`) -> **`AUX_SEL = 4,096 * 576326891 + 4096 + 150000 = 2360635099632`** auxiliary word-RAM ops (exact measured across all `4,096` windows: `sel_sum_aux = 762,623,406,152 <= 2,360,635,099,632`).

- **Strict separation between Charged Offline Preprocessing (Stages 1–3) and Uncharged External Evidence Analysis (Section 5 & Appendices E.1–E.5):**
  Except the `K4_BW` multiplier `55` (Appendix F), **ZERO** bytes of `EV_MAX[0..22]`, the `stage3_sel` inputs of `GB_E`, or any constant in `r39joint_k8_f9syn_k4.py` depend on the held-out `1,024`-window panel, the `8,192 x 8` `EN` panel, the `6 x 1,024` `equal-G` panel, the `112`-run `mate-112` panel, or the standalone verification script `agg_v17.py` (Appendix E.3). Per the accounting policy (*"Reporting, diagnostics, test harnesses and evidence analysis outside the charged attack are uncharged"*), those four disjoint panels and `agg_v17.py` are strictly **external post-hoc scientific evidence analysis** that certify the analytical success-probability inequalities `K4_BW >= BW_REQ` and `GB_E[b] >= HB_E[b] + EV_MAX[b]` (`b = 0..22`) for the already-frozen attack.

- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^81 + H_SEL = 2417851639229258349412352 + 12288000` offline target compressions (`N = 67,133`), `4,096 * 2^80 + 2^51 + AUX_SEL = 4951760157143775260045281776` offline auxiliary word-RAM ops (`K = 6,375`), and `KS = 40000000` startup word-RAM ops (`K = 6,375`), giving `G_preproc = 31729788635887945084639701052816` gates and `preprocessing_log2 = ceil_12(log2(31729788635887945084639701052816 / 59,073)) = 88.795397592366`.

---

## 3. Zero-False-Merge `F9`-Biased Bijection and 7-Bit `C_w9` Screening

In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns satisfy four linear bit constraints on `w = W[9]`: `bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`. By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (TC - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, `L507`, acceptance `1/128`):** Requires `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}`, suppressing carries into target bits `{1, 12, 23, 27, 29}` and deriving the four `cv`-dependent linear targets `(c3, c9, c6, c0) = _f9t(m, Cw9)` via `t0 = 1 ^ bit_12(Cw9)`, `t1 = bit_23(Cw9)`, `t2 = bit_27(Cw9)`, `t3 = 1 ^ bit_1(Cw9) ^ bit_29(Cw9)`, `c3 = t0 ^ t2 ^ t3`, `c9 = t3`, `c6 = t0 ^ t1 ^ t3`, `c0 = t0 ^ t3`.
2. **Exact GF(2) RREF bijections (`_ma` at `L940`, `_mu` at `L940`, inline `claw` at `L657`):**
   - For 28-bit even `ze`, `_ma(ze) = (ze & 0x077FEFFF) | ((ze & (1<<12))<<16) | ((ze & (1<<23))<<7) | ((ze & (1<<27))<<4) | ((ze & 2)<<28)` injects 28-bit `ze` bijectively onto 32-bit even `a0` forcing `bit_12 = bit_23 = bit_27 = 0` and `bit_1 = bit_29`.
   - For 28-bit odd `zo` with `q = bit_8(zo)`, `_mu(zo, (c3,c9,c6,c0)) = (zo & 0x0BF7DFFF) | ((zo & (1<<13))<<15) | ((zo & (1<<19))<<10) | ((zo & (1<<26))<<5) | ((bit_2(zo)^q^c3)<<13) | ((bit_15(zo)^q^c9)<<19) | ((bit_9(zo)^q^c6)<<26) | ((q^c0)<<30)` solves the exact `4 x 32` GF(2) RREF system (`~4.85x` measured `F9` enrichment, zero false merges).
3. **Round-18..38 decoupling note:** Because `(a0, u)` enter the rounds `18..38` tail exclusively through `W[8..9]` (`F8 x F9_dom`) and recovered `(cv, W[0..7])` after exact 16-step reconvergence to fixed `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`, `_rm` directly samples `W[9]` from the exact 4-bit dominant-branch set `F9_dom` (`p9d`, `2,048` active patterns) and `W[8]` from `F8` (`p8`, `1,152` active patterns). Residual conditioning on `_ma(ze)` and `scr_cw9_m` is explicitly disclosed as a limitation in `H2-entries`.

---

## 4. Counter-Free Narrow-Width `v7` Word-RAM Architecture, 23 Metered Coarse Event Counters, Theorem 4.1 `23 x 18` Static Matrix, Complete Online Algorithm, and `< 1 MiB` Memory Audit

### 4.1 Complete online algorithm specification (`Attack` `L542-L853`, `k4_drive` `L877-L889`)
Each window of `k4_drive` executes `Attack.run_window()` (`L853`) deterministically on a **counter-free `Mach` instance** (`__slots__ = ("z", "b", "p")`, zero `c0..cH` fields anywhere in production code) from uniform first blocks `M0`:
1. **Window setup (`ws()`, `L549`):** Draws uniform 512-bit `M0` via 2 `m.Q` calls, computes `cv = m.h(39, m0)`, computes `(cw, eb, c0, c1, c4, c5, CA1, Cw9) = _cm(m, cv)`, and retries up to `D_ = 32,768` until `scr_cw9_m(m, Cw9) == 1` (each retry guarded by `s.C(gw)` and incrementing `s.e0 = m.a3(s.e0, 1)`). Builds the 161-word broadcast key mask register bundle `s.K` via pure fixed-arity `select`-based bit extractors `b2/b4/b8/b6/b3_/b1_` (using only metered `m.S` and 0-gate `m.R`), clears `tab[16384]`, `qw[640]`, `bmp[16]`, initializes `256` parallel lanes `LA[0..255]`, loads the `28`-word bit-sliced register bundle `s.P` from `RI[0..27]` via 28 explicit `m.d` calls, and resets `s.S`, `s.T` to compile-time zero-register bundle `_Z28` and `s.J = 0`. Zero dynamic list allocations (`[]`), zero `.append()`, and zero `tuple()` conversions occur anywhere in `_init_setup`, `Attack`, or `k4_drive`; fixed-arity Python tuples represent statically named scalar register bundles (all `245` words of `P/S/T/K` + `646` `step_syn_fixed` locals + `109` scalars incl. `e0..eM` are billed in `K4_MEM`).
2. **Register-resident 256-lane DP claw walk (`i1()` `L815`, `step_syn_fixed` `L487`, `hit()` `L673`):** For up to `lim = WIN / 256 = 65,536` steps (extended `+25%` to `81,920` if `s.J < GATE` and `s.u == 0`), each step increments `s.e1 = m.a3(s.e1, 1)` and evaluates `step_syn_fixed(m, R, km)` (`1,135 c9` ops = `290,560` gates/step, `0` dynamic `d`/`t`, computing `pi(f_even(_ma(z)))` on even lanes and `pi(f_odd(_mu(z, cu)))` on odd lanes via 135 full adders `m.fa` + 27 muxes `m.my` over statically unrolled 28-word tuples and 161-word `km` with **ZERO dynamic indexing on register tuples**). Hit lanes pack up to 28 lane indices in a single 256-bit register via 0-gate `r(L(HL, 9), o3(l, 256))` (`pb`/`hg`/`dr`) and index the **100% lossless** `TABLE_WORDS = 16,384`-word (`2^14`) table via 0-gate `wd = m.R(rv, 9)` with 9-bit tag `rv & 511` (`5 + 14 + 9 = 28 = NB` bits -> zero false DP collisions) across 6 packed 42-bit slots using `select`-based 42-bit slot shifts `Sl`/`Sr` (`L54`) and lane shifts `L6`/`R6` (`L52`), enqueuing matching DP pairs into `qw[640]` (`s.e7`) and re-seeding hit lanes via `il()` (`s.eB`).
3. **Batched deterministic backtracking & claw deduplication (`R()` `L752`, `claw()` `L657`, `kd()` `L577`):** When `qw` reaches `QF = 384` (or at window flush), `R()` (`s.e3`, per-iter `s.e2`) aligns pairs in `s.S` up to `256` lanes at once and walks them forward in lockstep via `step_syn_fixed` until they merge (`claw()`, `s.eE`/`s.eF`). For each distinct even/odd merge `(ze, zo)`, `claw()` maps `(a0, u) = (_ma(ze), _mu(zo, cu))`, computes `W[9] = (TC - CA1 - a0 - s0(u)) mod 2^32`, filters by `F9`, computes `hi = ((FC + f_even(a0) - f_odd(u)) & M) >> 22`, checks the 4-bit kept-fibre mask `FM[hi >> 6]`, deduplicates `(a0, u)` in the `4,096`-slot hash table `kw_[1024]` / `bmp[16]` (`kd()`, per-probe `s.eG`), and invokes `ke()` (`L588`, `s.eH`) stopping immediately upon `s.J == GATE = 896` (setting the metered halt flag `s.W = 1`, zero native exceptions).
4. **29-bit branch-free 130-block `K4` sweep & collision verification (`kq()` `L644`, `k4()` `L500`, `kf()` `L595`):** Exploiting `id=351`'s low-22 x high-10 Cartesian structure (`q1` `L168` + `q2` `L276`), `KP` packs `130` 256-lane blocks (`2,340` words, `29,788` prefixes across `26` nonzero `FL2`s) with `MV = 0x1a400000` baked into `KL[fi]`. Unrolled `m8`/`m9` and branch-free `k4` evaluate 18-bit `a2 + w2b` addition + 29-bit `s0(y) == y + r0` carry propagation across 256 lanes simultaneously (with branchless `s.eI = m.a3(s.eI, t24)` counting every block entering tail bits `24..28`). On any surviving lane, `kf()` (`s.eJ` entry, `s.eK` `j`-hit, `s.eL` `kw_m`, `s.eM` verify) checks bits `29..31` for active `d2` offsets, filters all 8 group mates via `WC`, reconstructs `W[0..15]` via `kw_m`, checks `W[9] == w9`, `W[17] == W7`, `F10`, and `F8`, and verifies `m.h(s.V, wm) == m.h(s.V, w2)` (packing `Msg_A = M0 || wm`, `Msg_B = M0 || w2` via `_p` on collision).

### 4.2 Counter-free production `Mach` (`L26-L49`), 18 narrow-width `v7` primitive caps, and Theorem 4.1 exact `23 x 18` static bound matrix
Every operation in `_init_setup`, `stage1_sfs_search`, `stage2_id351_search`, `Attack`, and `k4_drive` executes strictly through **counter-free `class Mach`** (`L26`, `__slots__ = ("z", "b", "p")`), with **explicit static bit-width masking (`& N1`, `& M`, `& J6`, `& O1`) on EVERY narrow-width arithmetic/logical/comparison/shift method** and **ZERO counter fields or counter-increment additions** anywhere in `Mach` or in any production routine above `# KAT HARNESS` (`L902`). External diagnostic subclass `class AM_(Mach)` (`L907`) resides strictly inside `# KAT HARNESS` for KAT/parity measurement only and is NEVER instantiated by `Attack` or `k4_drive`.
- **0-gate published primitives (`hashsmash-operation-gate-caps-v7.json`):** `n` (`not256 = 0`), `L`/`R` (`fixed-shift256 = 0`), `F` (`fixed-rotate256 = 0`), `Q` (`independent-uniform-random256 = 0`), register/local moves (`move256 = load-immediate256 = local_global_access = 0`), and the 256-bit word-RAM oracle load/store itself (`one-word-load256 = one-word-store256 = 0`, while every dynamic address computation + bounds check + clamp IS explicitly charged in `d`/`t` below).
- **18 published-cap primitive classes priced by Theorem 4.1 (`hashsmash-operation-gate-caps-v7.json`):**
  - **`c0` (`integer_caps_by_width[16]: add = 74` gates):** 16-bit masked add/sub/inc `a1`/`b1`/`i1`, plus 16-bit effective-address addition `(a + i) & N1` inside every dynamic `d`/`t`.
  - **`c1` (`integer_caps_by_width[16]: unsigned_compare = 61` gates):** 16-bit unsigned comparisons `l1`/`g1` (`+1 c1, +1 cG`), plus 16-bit bounds comparison `q <= 23599` inside every dynamic `d`/`t`.
  - **`c2` (`integer_caps_by_width[16]: select = 48` gates):** 16-bit branchless clamp mux `min(q, 23599)` inside every dynamic `d`/`t` (total dynamic `ld`/`st` = `74 + 61 + 48 = 183` gates, zero branch needed).
  - **`c3` (`integer_caps_by_width[32]: add = 154` gates):** 32-bit masked modular add/sub/inc `a3`/`s3`/`i3` (explicitly including EVERY `m.a3(s.eX, 1)` event counter increment and EVERY `m.a3(c[i], q[i])` inside `s.C(q)`!).
  - **`c4` (`integer_caps_by_width[32]: xor = 32` gates):** 32-bit masked bitwise logic `n3`/`o3`/`k3` (`+1 c4`, incl. 22 `o3` in `s.C(q)`), `S0`/`S1`/`s0`/`s1` (`+2 c4`), `CH` (`+3 c4`), `MJ` (`+4 c4`), and `m.h` double-buffer index ops (`+2 c4`).
  - **`c5` (`integer_caps_by_width[32]: equal = 63` gates):** 32-bit masked equality comparisons inside `z3`/`j3`/`e3`/`q3` (`+1 c5, +1 cG`, incl. `j3` in `s.C(q)`).
  - **`c6` (`integer_caps_by_width[32]: unsigned_compare = 125` gates):** 32-bit masked unsigned-order comparisons `o_` (`+1 c6`, incl. 23 `o_` in `s.C(q)`) and `l3`/`g3` (`+1 c6, +1 cG`).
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
| `Sl`/`Sr` (`L54-L55`) | 3 256-bit `select` (`2,304`) + 0-gate `L`/`R` | `+3 cD` | `2,304` |
| `fa`/`my`/`x3`/`ax`/`mn`/`an` (`L43-L44`) | 256-bit logic (+5/+3/+2/+2/+3/+1 `c9`) | `+5/+3/+2/+2/+3/+1 c9` | `1,280`..`256` |
| `Z(n)` (`L45`) | Static `RM` bump pointer (`a1` + `l1(23500, s.p)` + `_z`); ZERO dynamic allocation | Exact callee sum | Exact callee sum |
| `h(c,w)` (`L34`) | `+2 c4` + `24 d` + `8 t` (`+32 c0/c1/c2`) + `1` `_h` compression (`+1 cH`) | `+32 c0/c1/c2, +2 c4, +1 cH` | `5,920 + 67,133` |
| `Attack.C(q)` (`L842`) | 23 `a3` (`3,542`) + 23 `o_` (`2,875`) + 22 `o3` (`704`) + 2 `j3` (`3,190`, internal `m.j3(f)` + caller return branch) (`CAP_V`) | `23 c3, 22 c4, 2 c5, 23 c6, 2 cG` | `10,311` |

- **Theorem 4.1 — Exact Static `23 x 18` Straight-Line Primitive Bound Matrix & Unconditional Zero-Overshoot Enforcement (`EV_MAX`, `GB_E`, PROVED, ZERO unbilled counters, ZERO native exceptions, ZERO reliance on `check=1` or sampled panels):**
  Inside `Attack`, **23 explicit 32-bit algorithmic event counters `s.e0..s.eM`** partition every non-constant loop iteration and conditional branch in `run_window()`. Every increment `s.eX = m.a3(s.eX, 1)` (and branchless `s.eI = m.a3(s.eI, t24)` in `kq`) executes a metered `Mach` `a3` primitive and is included inside `V_b[3]` below! Every guard `s.C(q)` (`L842`) evaluates all 23 bounds `o_(w[i], a3(c[i], q[i]))` OR-combined via 22 `o3` and branched via `j3`, setting the 1-bit metered halt flag `s.W = 1` on overflow (ZERO Python exceptions, ZERO `try`/`except`/`raise` anywhere in `Attack` or `k4_drive`; every caller propagates `s.W` via metered `m.j3(s.W)`/`m.z3(s.W)` explicitly billed in `CAP_V`, `V_init`, `V_1`, `V_3`, `V_13`, `V_14`, `V_17`, `V_19`), executing primitive vector `CAP_V = (c3=23, c4=22, c5=2, c6=23, cG=2)` (`10,311` gates incl. caller return branch). Because `max_b EV_MAX[b] = 430,000` and `max_b q[b] = 4,096`, `c[b] + q[b] <= 434,096 << 2^32` (zero 32-bit wraparound); inside `k4_drive`, `tot_e[b] + EV_MAX[b] < 2^96 << 2^256` (zero 256-bit wraparound).

  **Part A — Unconditional per-window & global zero-overshoot on the 23 algorithmic event counters (`0 <= e_b <= EV_MAX[b]` and `tot_e[b] <= GB_E[b]`):**
  Every inter-guard segment in `Attack.run_window()` between guard `g_t` (with reserve `q`) and the next guard `g_{t+1}` (or window exit) executes a statically bounded number of loop iterations, strictly bounded coordinatewise by the enforced reserves:
  - `gw = (1, 0, ..., 0)` before `ws()` retry (`L552`): increments ONLY `e0` by `1`, then hits either next `s.C(gw)` or `s.C(g8)` at `run_window()` `s.i = 0` (`s.C(g0)` if `s.k == 1`).
  - `g8 = (0, 16, 8, 1, 4096, 4096, 4096, 4096, 4096, 4096, 2600, 2800, 256, 256, 1024, 1024, 896, 1, 130, 1, 1, 0, 0)` before `16 x i1()`, `cs()`, `R()` (`8` iters), `dr()`, `kd()` (`<= 896` linear probes since `s.J <= 895` in `4,096`-slot table), `ke()` (`130` `k4` blocks -> `eI <= 130`; sets `s.W = 1` when `s.f == 1` at `s.J == GATE`), and `kf()` entry/`j`-hit: finite lane count `256` per `i1()` step guarantees `16 * 256 = 4,096` max `e4..e9`, `<= 256` `eC` in `cs()`, `<= 8 * 256 = 2,048 <= 2,600` `eA` and `eB`, `<= 896` `eG` in `kd()`, `<= 130` `eI` in `kq()`.
  - `gF = g8[:21] + (1, 1)` before `kf()` `kw_m` (`L619`): increments at most `+1 eL` and `+1 eM` while preserving all `g8` reserves for returning directly to `kq()`.
  - `g0 = (0,)*23` at final exit (`0` event increments after `s.C(g0)`).
  By induction on guard executions (identical for production `check = 0`; corroborated with `0 / 13,315` guard failures and `all_max_d = (1, 16, 8, 1, 67, 190, 100, 83, 183, 52, 179, 43, 3, 1, 4, 3, 15, 1, 49, 1, 1, 1, 1)` across all `13,315` windows), EVERY execution path of `Attack.run_window()` — normal, `s.f == 1` gate-full, `s.k == 1`, or `s.W == 1` cap-stopped — exits cleanly via metered `s.W` register checks with `0 <= e_b <= EV_MAX[b]` unconditionally for all `b = 0..22`. Inside `k4_drive` (`L877-L889`), the pre-launch check `if T(GB_E[j], D(L(y,j), b[j])): f=1; break` enforces `tot_e[b] <= GB_E[b]` deterministically on every execution path with zero overshoot.

  **Part B — Exact static `23 x 18` straight-line primitive bound matrix (`V_init`, `V_cs`, `CAP_V`, `V_0..V_22`, PROVED):**
  Inspecting every straight-line `Mach` call in each of the 23 event-partitioned code blocks (with exact conservation `stage2 queue_pop <= e7`, `wheel_pop <= e7`, `fu_pop <= e7` folded into `V_7`, exact `hit()` branch differences `max(0, V_branch - V_noop)` folded into `V_7, V_8, V_9`, and every metered `s.W` halt-flag check explicitly billed in `CAP_V`, `V_init`, `V_1`, `V_3`, `V_13`, `V_14`, `V_17`, `V_19`):
  - Per-window fixed overhead `V_init = (c0=34748, c1=34752, c2=17452, c3=76, c4=347, c5=23, c6=72, c9=1152, cB=256, cD=161, cG=17582)` (covering post-screen `ws()` init, `run_window()` fixed checks incl. all `s.W` checks + `3 * CAP_V` covering `s.i = 0`, `s.C(g0)`, and any single terminal `s.W = 1` cap-triggering guard call, plus `128` `s2` pack slots).
  - Periodic `cutscan()` header `V_cs = (c1=1, c3=24, c4=22, c5=6, c6=24, c7=1, c9=3, cB=1, cG=8)` (fires ONLY at `s.i = 128, 256, ...`, i.e., **exact `floor(e1 / 128)`** times/window; per-lane `cl()` body is billed by `V_12`).
  - Periodic guards: `s.i % 16 == 0` fires `<= 1 + floor(e1 / 16)` times (`+1` in `V_init`); `R()` `o % 8 == 0` fires `<= e3 + floor(e2 / 8)` times (`+e3` in `V_3`).

| Event Vector (`b = 0..22`) | Exact Static Non-Zero Primitive Upper Bound (`c0..cH`) | Max Gates/Event |
|---|---|---:|
| `V_0` (`e0 (ws retry)`) | `c0=105, c1=100, c2=77, c3=39, c4=55, c5=6, c6=29, c8=3, cF=16, cG=35, cH=1` | `251,881` |
| `V_1` (`e1 (i1 step)`) | `c1=1, c3=2, c4=3, c5=6, c6=1, c7=1, c9=1144, cB=1, cG=9` | `308,445` |
| `V_2` (`e2 (R iter)`) | `c0=4, c1=5, c2=3, c3=2, c4=4, c5=7, c9=1193, cB=9, cG=18` | `339,205` |
| `V_3` (`e3 (R entry)`) | `c0=1536, c1=1538, c2=896, c3=70, c4=66, c5=15, c6=69, cG=657` | `1,279,476` |
| `V_4` (`e4 (hg entry)`) | `c3=1, c5=2, c6=1, c9=86, cG=3` | `27,017` |
| `V_5` (`e5 (hit base)`) | `c0=5, c1=5, c2=5, c3=2, c4=8, c6=1, c7=2, c8=2, c9=14, cA=1, cB=5, cD=6, cE=1, cG=6` | `27,297` |
| `V_6` (`e6 (i1 W1 miss)`) | `c3=1, c9=3, cB=3, cG=3` | `7,051` |
| `V_7` (`e7 (hit qv/s2)`) | `c0=23, c1=15, c2=13, c3=2, c4=7, c5=2, c7=1, c9=7, cB=3, cD=6, cE=2, cG=7` | `25,922` |
| `V_8` (`e8 (hit em ins)`) | `c0=2, c1=2, c2=2, c3=1, c9=2, cD=3, cE=1` | `4,862` |
| `V_9` (`e9 (hit evict)`) | `c0=1, c1=1, c2=1, c3=1, c4=7, c6=6, c9=9, cD=3, cG=6` | `15,111` |
| `V_10` (`eA (qins)`) | `c0=1, c1=1, c2=1, c3=1, c4=1, c8=1, c9=5, cB=2, cD=3, cG=2` | `9,202` |
| `V_11` (`eB (il)`) | `c3=1, c5=1, c9=68, cG=1` | `19,157` |
| `V_12` (`eC (cl)`) | `c0=4, c1=4, c2=4, c3=2, c4=1, c6=1, c8=1, c9=2, cB=1, cC=1, cD=3, cE=1, cG=3` | `12,830` |
| `V_13` (`eD (dr entry)`) | `c3=24, c4=22, c5=4, c6=23, c9=55, cG=4` | `27,735` |
| `V_14` (`eE (claw base)`) | `c0=2, c1=1, c2=1, c3=7, c4=40, c5=4, c8=2, c9=7, cB=3, cD=6, cG=7` | `23,850` |
| `V_15` (`eF (claw F9+)`) | `c0=1, c1=1, c2=1, c3=33, c4=36, c5=7, c6=23, c9=1, cF=1, cG=7` | `26,857` |
| `V_16` (`eG (kd probe)`) | `c0=6, c1=6, c2=5, c3=1, c4=4, c5=1, c9=3, cB=1, cF=3, cG=2` | `24,170` |
| `V_17` (`eH (ke/k4q)`) | `c0=2996, c1=2738, c2=2554, c3=239, c4=59, c5=6, c6=46, c9=35490, cB=260, cD=772, cG=450` | `11,056,732` |
| `V_18` (`eI (k4 tail)`) | `c9=46, cB=1, cG=1` | `13,819` |
| `V_19` (`eJ (kf entry)`) | `c0=44, c1=37, c2=4, c3=28, c4=50, c5=31, c6=23, c8=16, c9=52, cB=4, cG=68` | `154,585` |
| `V_20` (`eK (kf j-hit)`) | `c0=52, c1=62, c2=11, c3=67, c4=144, c5=42, c6=23, c8=32, c9=1, cE=1, cF=32, cG=93` | `406,687` |
| `V_21` (`eL (kf kw_m)`) | `c0=295, c1=208, c2=178, c3=105, c4=138, c5=6, c6=23, cG=36` | `122,053` |
| `V_22` (`eM (kf 2*m.h)`) | `c0=214, c1=213, c2=184, c3=40, c4=26, c5=11, c6=23, c9=96, cA=48, cC=54, cF=48, cG=94, cH=2` | `762,269` |

  **Global summation across `<= K4_BW` windows (PROVED):** Because `sum_{w=1}^W floor(x_w / d) <= floor((sum_{w=1}^W x_w) / d)` holds identically for all integers `x_w >= 0, d >= 1`, summing the per-window inequality over all `W <= K4_BW` windows launched by `k4_drive` (where `sum_w e_{w,b} <= GB_E[b]` deterministically) proves that for **EVERY** primitive class `k = 0..17` and **EVERY** execution path (including failed/capped windows):
  $$N_{\text{actual}}[k] \le N_{\text{online}}[k] := K_{4,\text{BW}} \cdot V_{\text{init}}[k] + \sum_{b=0}^{22} \text{GB\_E}[b] \cdot V_b[k] + \left\lfloor\frac{\text{GB\_E}[1]}{16}\right\rfloor \text{CAP\_V}[k] + \left\lfloor\frac{\text{GB\_E}[1]}{128}\right\rfloor V_{\text{cs}}[k] + \left\lfloor\frac{\text{GB\_E}[2]}{8}\right\rfloor \text{CAP\_V}[k].$$
  In particular, for `k = 17` (`cH`), ONLY `V_0[17] = 1` and `V_22[17] = 2` are nonzero, giving the **EXACT zero-slack online target-compression identity `N_online[17] = GB_E[0] + 2 * GB_E[22]`**! Across ALL `13,315 / 13,315` panel windows, every single one of the `18` coordinates satisfies `actual[k] <= lin_bnd(ev)[k]` with **`0` violations** (`min_slack = [538549, 453682, 278092, 51234, 255145, 94284, 146289, 4, 7283, 1550443, 0, 312670, 0, 162546, 121, 202, 679166, 0]`, exact `0` slack on `cH`, mean tightness ratio `1.0390x`).
  Thus every online category in `gate-ledger.json` is a **proved worst-case `program_enforced_limit`** (NOT sample-scaled; `MU_E[0..22]` enters ONLY Section 6.1's Hoeffding tail probability bound on how often `GB_E` stops `k4_drive`). $\square$

### 4.3 Complete Total-Allocated `RM = [0]*23600` Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase, `memory_log2_bytes = 20.0`)
The fixed hardware word-RAM bank is represented in the Python simulator by the single static flat array **`RM = [0] * 23600` (`L19`, `23,600 * 32 = 755,200 B` total)** — no runtime heap allocation occurs — and **`_init_setup()` (`L379`) explicitly zero-initializes all `23,600` words (`_z(m, 0, 23600)`) and loads all `191` `_ROM` constants via metered `m.t(0, j, _ROM[j])`**, so zero words rely on host pre-zeroing or unmetered slice assignment. We bill **ALL `23,600` words** unconditionally in EVERY phase — plus **`1,000` stack/register words (`32,000 B`)** explicitly covering all `646` `step_syn_fixed` locals (`20,672 B`) + all `245` register-tuple words (`P[28], S[28], T[28], K[161]` = `7,840 B`) + `109` outer frame/scalar registers (`3,488 B`, incl. `Attack`'s 23 scalar event counters `e0..eM`), plus a **`250,000 B` instruction-code/runtime envelope** (and `k4_drive`'s 23 accumulators live directly inside `RM[A.gb..A.gb+22]`):
- **Total unconditional machine footprint (ZERO omitted words in `RM`):** `755,200 + 250,000 + 32,000 = 1,037,200 B = K4_MEM <= 1,048,576 B = 2^20` (**`11,376 B` = `11.1 KiB` strict headroom below `1 MiB`**, `memory_log2_bytes = 20.0`, **`0.0` memory penalty**).

| Execution Phase | Live `RM` Bump-Pointer Peak (`m.p <= 23,500` enforced at `L45`) | Unconditional Full `RM[23,600]` + `1,000` Reg/Stack Words | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|:---:|
| **Phase S (`_init_setup()`, `L379-L396`)** | **`22,338 <= 23,500`** (`RM[0..299]` ROM + persistent `RM[300..4060]` + `D` + `q1`/`q2` scratch; reclaimed to `_SP = 4,061` on exit) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Phase W (`k4_drive` + `Attack`, `L542-L889`)** | **`23,264 <= 23,500`** (`_SP = 4,061` + `tab[16384], kw_[1024], qw[640], wh[512], LA[256], gb[23], ...`; `Mach.h` at `RM[23584..23599]`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 1 (`stage1_sfs_search`, `L417`)** | **`4,205 <= 23,500`** (`_SP = 4,061` + `144` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 2 (`stage2_id351_search`, `L443`)** | **`5,145 <= 23,500`** (`_SP = 4,061` + `1,084` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 3 (`stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration)** | **`23,287 <= 23,500`** (Phase-W footprint + `23`-word `a.Z(23)` running sum under `EV_SEL`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |

### 4.4 Setup and complete 3-stage offline preprocessing (`preprocessing_log2 = 88.795397592366`, `<= 1,024 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L379-L396`) executes once deterministically at startup using 100% `Mach`-metered flat-RAM word operations inside `RM[0..23599]` — starting with explicit metered zero-initialization `_z(m, 0, 23600)` of all `23,600` RAM words and metered `m.t(0, j, _ROM[j])` loading of all `191` ROM constants (peak `m.p = 22,338 <= 23,500`, reset to `_SP = 4,061` on exit), measuring exact `K4_SETUP = 30,478,437 <= KS = 40,000,000` with `0` compressions (charged at `neutral_caps` `K = 6,375`).
- **Complete 3-stage offline preprocessing (`preprocessing_log2 = 88.795397592366`):** Full from-scratch Stage-1 SFS + Stage-2 `id=351` + Stage-3 exhibited pure-`Mach` `stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration under `EV_SEL` from `K4_BW = 55 << 68` (smallest `n << 68 >= BW_REQ`) (Section 2.6, zero floats) is unconditionally charged at **`2^81 + H_SEL = 2417851639229258349412352 + 12288000` target compressions** (`N = 67,133`) **plus** `4,096 * 2^80 + 2^51 + AUX_SEL = 4951760157143775260045281776` auxiliary word-RAM ops (`K = 6,375`) **plus** `KS = 40000000` startup ops (`K = 6,375`), totaling `G_preproc = 31729788635887945084639701052816` Boolean gates = `2^88.795397592366` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 88.795397592366`).

---

## 5. External Out-of-Sample Empirical Validation Panels (Uncharged Evidence Analysis; 33-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

*(Accounting scope: Except for the charged Stage-3 `stage3_sel` calibration panel explicitly billed in `H_SEL` and `AUX_SEL` in Section 2.6, ALL four external validation panels below — `HOLD 1024`, `EN 8192`, `equal-G`, and `mate-112` — and Appendix E.3 `agg_v17.py` are pure uncharged scientific evidence analysis outside the charged attack; ZERO bits of `EV_MAX` or the `stage3_sel` inputs depend on them; the `K4_BW` multiplier `55` does, Appendix F.)* Across all **33** statistically estimated validation quantities (33-way Bonferroni `alpha_i = 0.01 / 33 = 1/3300`):
- **26 finite-sample distribution-free bounds (ZERO normality assumption):** exact Clopper-Pearson on `R_LB`, exact Clopper-Pearson on cross-claw `EPS_KEY` (`1 / 51,336 <= 2.05e-04 << 2^-11`), and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** ($\bar{X} \pm \sqrt{2 V_n \ln(2/\alpha_i)/n} \pm \frac{7 M \ln(2/\alpha_i)}{3(n-1)}$ with $\ln(2/\alpha_i) = \ln(6600) \approx 8.794825$) on the 23 bounded means `MU_E[0..22]` (in `[0, EV_MAX[b]]`, `n = 1,024`); `EN_LB` (in `[0, 102,942,520]`, `n = 8,192`) uses a Waudby-Smith-Ramdas betting bound, Appendix F.
- **7 heuristic Student-t normal-approximation bounds (exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`df = 1,023`, `t_{1023} = 3.439607654721`) and 4-carrier `p_tail` on `mate-112-v16` (`df = 111`, `t_{111} = 3.530016942730`).

### 5.1 Fresh 5,120-window 23-event selection / capped held-out panel (`R_LB` and Maurer-Pontil Empirical Bernstein `MU_E[0..22]`)
- **0-op C-vs-Python parity (Appendix A):** `walk_engine_v17.c` was verified **100.000000% 0-op identical** to shipped `Attack` across 3 full `win = 2^24` windows (`seeds 8,000,001..8,000,003`, `check=1`, frozen `EV_MAX`): exact 18 external primitive counts `CDIFF = (0,)*18`, exact 23 algorithmic event counts `EDIFF = (0,)*23`, exact `cnt = 896`, exact `f9` & `f9k`, and all `2,688` 3-tuple claws `(a0, a1, u)` bit-for-bit identical, `guard_fail = 0`.
- **Stage-3 pure-`Mach` `(EV_MAX, GB_E)` calibration panel (`8,100,001..8,104,096`, `4,096` windows executed by `stage3_sel` under explicit hard `EV_SEL`, fully billed in `H_SEL` and `AUX_SEL`):** `4,096 / 4,096` saturated `GATE = 896` (`0` guard violations, mean `53.655B` actual gates/window, measured `sel_sum_cH = 530,591 <= H_SEL = 12,288,000`, `sel_sum_aux = 762,623,406,152 <= AUX_SEL = 2,360,635,099,632`), selection `max(rmax) = (1088, 44927, 36013, 271, 124887, 360165, 149776, 108124, 102324, 53789, 210409, 80276, 281, 37435, 49998, 4776, 2179, 897, 23766, 910, 210, 320, 10)`. The exhibited pure-`Mach` integer reduction `stage3_sel` (`L890-L901`, zero floats) freezes **BOTH** `EV_MAX = (1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43)` (`max_ev[j] + (max_ev[j] >> 3) + gF[j] + 32`) **AND** `GB_E[0..22]` (`((55 * (sum_ev[j] + (EV_MAX[j] << 7) + 65536)) << 56) + EV_MAX[j]`) strictly from this charged 4,096-window run and the constant `K4_BW = 55 << 68`.
- **Disjoint external out-of-sample validation panel directly under frozen `EV_MAX` (`8,200,001..8,201,024`, `1,024` windows, Appendix E.1 block SHA-256 `af6497a4ecf74930c540026418885e6adb4ab93f470320c04a2ab4bacfa7e21c` — pure uncharged evidence analysis; no parameter depends on this panel except the `K4_BW` multiplier `55` (Appendix F)):**
  - Executed **directly under `EV_MAX`**: **`1,024 / 1,024`** completed all `896` claws uncapped (`0` cap hits, `0` guard violations, mean `53.538B` actual gates/window vs `55.624B` Theorem 4.1 linear bound).
  - **Finite-sample distribution-free Clopper-Pearson retention (`R_LB`):** `S_full = 1,024 / 1,024`, `(1/3300)^{1/1024}` rounded down at 8 decimals -> **`R_LB = 0.99211942`**.
  - **Finite-sample distribution-free Maurer-Pontil (2009, Thm 4) Empirical Bernstein UCBs (`n = 1,024`, `e_b in [0, EV_MAX[b]]`, `ln(6600)`):**
| b | Event | Cap | Mean | s.d. | Skew | Max | `MU_E` |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | `e0 (ws retry)` | 1,256 | 122.6 | 119.7 | +1.97 | 917 | **164** |
| 1 | `e1 (i1 step)` | 50,572 | 41,013.1 | 1,122.2 | +0.20 | 45,963 | **42175** |
| 2 | `e2 (R iter)` | 40,545 | 31,599.5 | 1,227.9 | +0.21 | 37,012 | **32574** |
| 3 | `e3 (R entry)` | 336 | 238.1 | 9.0 | +0.22 | 277 | **246** |
| 4 | `e4 (hg entry)` | 140,017 | 110,307.8 | 3,017.1 | +0.20 | 123,390 | **113512** |
| 5 | `e5 (hit base)` | 404,705 | 325,507.6 | 8,906.9 | +0.22 | 364,808 | **334794** |
| 6 | `e6 (i1 W1 miss)` | 168,018 | 133,222.3 | 3,669.3 | +0.22 | 149,349 | **137074** |
| 7 | `e7 (hit qv/s2)` | 121,159 | 91,716.6 | 3,457.0 | +0.22 | 106,697 | **94601** |
| 8 | `e8 (hit em ins)` | 114,634 | 98,128.8 | 37.7 | -0.31 | 98,239 | **100434** |
| 9 | `e9 (hit evict)` | 60,032 | 44,345.8 | 1,561.6 | +0.20 | 51,064 | **45755** |
| 10 | `eA (qins)` | 236,417 | 182,961.1 | 6,910.2 | +0.22 | 212,919 | **188610** |
| 11 | `eB (il)` | 89,992 | 68,071.0 | 2,591.4 | +0.23 | 79,421 | **70216** |
| 12 | `eC (cl)` | 316 | 1.8 | 2.6 | +2.66 | 23 | **9** |
| 13 | `eD (dr entry)` | 42,114 | 32,682.8 | 1,232.0 | +0.22 | 38,003 | **33690** |
| 14 | `eE (claw base)` | 56,151 | 43,113.1 | 1,616.1 | +0.21 | 49,920 | **44452** |
| 15 | `eF (claw F9+)` | 5,277 | 3,312.4 | 103.6 | +0.17 | 3,618 | **3432** |
| 16 | `eG (kd probe)` | 2,371 | 1,173.0 | 22.8 | +0.19 | 1,242 | **1224** |
| 17 | `eH (ke/k4q)` | 1,041 | 896.0 | 0.0 | +0.00 | 896 | **917** |
| 18 | `eI (k4 tail)` | 26,775 | 23,247.1 | 121.9 | +0.09 | 23,651 | **23801** |
| 19 | `eJ (kf entry)` | 1,055 | 812.1 | 27.9 | +0.08 | 911 | **837** |
| 20 | `eK (kf j-hit)` | 268 | 163.5 | 12.2 | +0.05 | 205 | **171** |
| 21 | `eL (kf kw_m)` | 393 | 180.0 | 31.8 | +0.27 | 294 | **193** |
| 22 | `eM (kf 2*m.h)` | 43 | 1.3 | 1.3 | +1.06 | 7 | **3** |

### 5.2 Independent `F8` entry panel (`EN_LB` via a Waudby-Smith-Ramdas betting bound on `8,192 x 8 = 65,536` real claws) and Deterministic Pointwise Cross-Claw Ceiling (`M_EN = 102,942,520`)
From `8,192` fresh independent `scr_cw9_m`-screened windows (`seeds 8,300,001..8,308,192`, run directly under frozen `EV_MAX`: **`8,192 / 8,192` full windows, `0` guard violations, mean `53.626B` actual gates/window**, with ALL `8,192 x 896` claws verified **100.000% bit-for-bit identical** to the `en-8192x8` claw stream), extracting `8` evenly spaced claws `[0, 112, 224, ..., 784]` per window (`65,536` real claws; exact C counter self-checked against full `ref_w8`; Appendix E.2 block SHA-256 `b420e6bd9bc9ee9aee2605f5f022e52fcfc4bca97999d74e513e35118e03ee4a`):
- **Deterministic pointwise range (PROVED/EXHAUSTIVE):** Every kept claw lies in one of the 6 kept fibres of `id=351`, whose exhaustively proved maximum valid entry count is `M_EN = EN[hi=2] = 102,942,520`. Hence `0 <= X_c <= M_EN` holds **deterministically for EVERY single one of the `896` claws in EVERY window**.
- **Finite-sample distribution-free Waudby-Smith-Ramdas betting `EN_LB` (`n = 8,192`, `[0, 102,942,520]`, one-sided `1/3300`, Appendix F):** per-window 8-claw average `we_w` has mean `4,297,893.79` (s.d. `877,511.12`; exact `F8/TOT` ratio `0.07028186` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.044%`), giving distribution-free lower bound **`EN_LB = 4245955.50`** (Maurer-Pontil on the same data: `3999325.77`).
- **Deterministic pointwise cross-claw bound (PROVED, ZERO exchangeability or stationarity assumption):** Because $0 \le X_{c'} \le M_{\text{EN}} = 102,942,520$ deterministically for EVERY claw $c' \in \{0..895\}$, $X_c X_{c'} \le M_{\text{EN}} \cdot X_c$ pointwise on every outcome, giving $\mathbb{E}[X_c X_{c'} \mid E_{\text{full}}] \le 102,942,520 \cdot \mathbb{E}[X_c \mid E_{\text{full}}]$ for every distinct ordered pair `(c, c')`.

### 5.3 Exhaustive `2^32` 4-Carrier 192-Group Row-19 Mate Proof, `6,144`-`w` Exact Entry-Level `equal-G` Panel, and Cross-Claw Control (`EPS_KEY = 2^-11`)
1. **Exhaustive `2^32` 4-carrier 192-group row-19 mate exclusion (EXHAUSTIVE, exact across the FULL 4-carrier union `C0 U C1 U C2 U C3`):**
   - For any pair `(e, e')` of distinct mates (`b3 = a3 + dd != a3`) colliding along ANY of the 4 carriers `C0..C3` (same-carrier OR cross-carrier), round 18 must keep `E1[22] == E2[22]` and `A1[22] ^ A2[22] in {0x40000000 (C0..C2), 0xc0000000 (C3)}`, and round 19 must admit `dA[23] == 0` and `dE_xor[23] == 0x80020`.
   - Exhaustive `2^32` enumeration (`mate_row19_4c_v16.c`) over ALL `2^32` words `W[18]` finds exact union `|P_4c| = 73,216` (`65,536` from `C0..C2` + `7,680` from `C3`) and exact difference set `|D_4c = (P_4c - P_4c) mod 2^32| = 11,428,043`.
   - Exhaustive `2^32` enumeration of `Delta(W[3], dd) = (s0(W[3] + dd) - s0(W[3]) - dd) mod 2^32` across **all `26` distinct nonzero mate offsets** in all `192` `MV = 0x1a400000` groups (`size = 8`, `7` distinct mates per class) proves `0` occurrences of `Delta == 0` and worst single-offset hit count **`125,952 / 2^32`** (attained at `dd = 0x00400000`), yielding exact pointwise 7-mate upper bound **`eps_mate = 7 * 125,952 / 2^32 = 881,664 / 2^32 = 0.00020528`** and **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** covering ALL same-carrier and cross-carrier mate pairs across `C0..C3` (corroborated live by **`0 / 571`** `F8`-passing mates past round 19 across `6,356` mates in `mate-112-v16`).
2. **Exact entry-level `6,144`-`w` 6-`FIB` `equal-G` panel (Appendix E.5 block SHA-256 `6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770`):**
   - Bounding the conditional collision probability of `e' != e` trivially by `<= 1` cancels `2^-32 * p_F8 * p_tail` identically, leaving $R_{\text{eq}}(fi, w) := (\sum_g S(g)^2 - \sum_k m(k)^2) / \text{EN}[fi]$ with zero truncation:

| `hi` | `fib` | `EN` | Distinct Keys | Draws `n` | Mean `R_eq` | s.d. | Bonf-33 UCB | `max S` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0x008d17b4` | `102,942,520` | `32,182,636` | `1024` | `2.4825605291e-02` | `7.4893346077e-04` | `0.024906` | `24` |
| `770` | `0xc08d17b4` | `102,761,816` | `32,106,422` | `1024` | `2.4814638146e-02` | `7.9037670015e-04` | `0.024900` | `28` |
| `258` | `0x408d17b4` | `34,374,408` | `10,752,950` | `1024` | `9.1703691236e-03` | `6.5384113804e-04` | `0.009241` | `24` |
| `514` | `0x808d17b4` | `34,193,704` | `10,676,736` | `1024` | `9.1471566803e-03` | `6.6384438887e-04` | `0.009219` | `24` |
| `1` | `0x004d17b4` | `30,920,328` | `13,799,136` | `1024` | `7.6566742405e-03` | `3.7102519441e-04` | `0.007697` | `12` |
| `769` | `0xc04d17b4` | `30,868,248` | `13,766,862` | `1024` | `7.6321047805e-03` | `3.5871764400e-04` | `0.007671` | `12` |

   - Worst fibre `hi = 2` has mean `2.4825605291e-02` (vs `EN/2^32 = 0.02396817`), s.d. `7.4893346077e-04`, and maximum Bonferroni-33 heuristic Student-t UCB (`df = 1,023`, `t = 3.439607654721`) **`R_EQ_UB = 0.024907`**.
3. **Cross-claw parity & finite-sample Clopper-Pearson `EPS_KEY = 2^-11` (`H-cross-claw`, exact `xd` at `L952`):** Across `51,336` backward-reconverged `xd` trials/arm in `mate-112-v16`, `xa18 = 25,874` (`50.40%`) vs `xu18 = 25,549` (`49.77%`, `ratio = 1.01272`), and **`xa20 = 1 / 51,336`**, **`xu20 = 0 / 51,336`**. The exact finite-sample distribution-free Bonferroni-33 Clopper-Pearson upper bound on `1 / 51,336` is `2.054548e-04`, giving a **`2.38x` conservative safety margin** below our declared ceiling **`EPS_KEY = 2^-11 = 4.882812e-4`**.

### 5.4 Four-Carrier Pairwise-Disjoint SMC Tail Panel (`C0..C3`, `p_tail = 2^-74.559205`, `112`-run `mate-112-v16` panel + 14 organizer Docker KATs)
Inside `_rc_` (`L1121`), we evaluate **four pairwise-disjoint XOR-state collision carriers** `C0..C3` distinguished by the exact 3-word deterministic differential signature `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])`:
- **`C0` (`NP = 64`, `131,072` trials/run):** `(0x40000000, 0x03010000, 0x40000000)` (Table 21 canonical; `p3 = 1`) — `2,139` collisions (`539` class-01) across 112 runs.
- **`C1` (`NP = 32`, `65,536` trials/run):** `(0x40000000, 0x03010000, 0xc0000000)` (single carry bit `30 -> 31` in `E[26]`; `p3 = 0`) — `134` collisions (`37` class-01).
- **`C2` (`NP = 32`, `65,536` trials/run):** `(0x40000000, 0x07010000, 0x40000000)` (single carry bit `25 -> 26` in `E[24]`; `p3 = 1`) — `1,011` collisions (`224` class-01).
- **`C3` (`NP = 32`, `65,536` trials/run):** `(0xc0000000, 0x03010000, 0x40000000)` (single carry bit `30 -> 31` in `A[22]`; `p3 = 1`, dropping only the bit-30 `A[18]` linear constraint) — `1,015` collisions (`260` class-01).

**Exact pairwise-disjointness proof (PROVED):** For any fixed `(cv, M1, M1')`, the round-22/24/26 XOR-difference triple `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])` is uniquely determined. Because the 4 target triples in `_CS` are pairwise distinct (asserted live by `len({c[:3] for c in _CS}) == 4` and verified explicitly on every `C1..C3` collision in `_rc_`, `disjoint_ok = 1`), the four collision events `E_{C0}, E_{C1}, E_{C2}, E_{C3}` are **strictly mutually exclusive**, so $P(\bigcup_{c=0}^3 E_{C_c}) = \sum_{c=0}^3 P(E_{C_c})$ with ZERO double-counting.

We executed **`112` independent runs** (`mate-112-v16`, `sha256("v16-mate-panel:r39-mate-XXX:trial:0")`, `XXX = 001..112`, `327,680` K4 trials/run = `36,700,160` total K4 trials across `C0..C3` + `7,340,032` PUB `C0` control trials, Appendix E.4 block SHA-256 `a6ecb0797cb2407ecca9df8ab8da09d24f54882b6683738e3c013992d8489a63`). Independently, the 14 organizer Docker KATs `r39-mate-01..14` execute the identical `_rm` routine (emitting `log2_tail = log2(p_c01)`) on fresh organizer-injected seeds:

| Run Block (28 runs each) | `K4` Hits (`C0 + C123`) | `cls01` | `PUB` (`C0`) | Mean `p_c01(4c)` | `mates_f8` (`>19`) | `xc_n` | `xa18`/`xu18` (`xa20`/`xu20`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-001..028` | `552` + `559` | `275` | `260` | `2^-74.3464` | `151` (`0`) | `13,248` | `6645`/`6524` (`0`/`0`) |
| `r39-mate-029..056` | `497` + `514` | `246` | `236` | `2^-74.1648` | `122` (`0`) | `11,928` | `6035`/`5953` (`0`/`0`) |
| `r39-mate-057..084` | `533` + `541` | `268` | `283` | `2^-74.1879` | `147` (`0`) | `12,792` | `6385`/`6454` (`0`/`0`) |
| `r39-mate-085..112` | `557` + `546` | `271` | `261` | `2^-74.3085` | `151` (`0`) | `13,368` | `6809`/`6618` (`1`/`0`) |
| **Total (`112` runs)** | **`2,139` + `2,160` = `4,299`** | **`1,060`** | **`1,040` (`239` `c01`)** | **`2^-74.249820`** | **`571` (`0`)** | **`51,336`** | **`25,874`/`25,549` (`1`/`0`)** |

- **Direct parity-01 4-carrier Bonferroni-33 heuristic Student-t LCB (`df = 111`, `t = 3.530016942730`):** mean `2^-74.249820` (s.d. `2.5763e-23`, `CV = 0.5787`, sample skew `+1.521`; diagnostic `100,000`-resample bootstrap lower `1/3300` quantile `2^-74.516913 > 2^-74.559205`). Rounded conservatively down at 6 decimals: **`p_tail = 2^-74.559205`** (explicitly disclosed as a heuristic normal-approximation lower bound under `H2-entries`).

---

## 6. Probability Space, Exact `Z_i^(4c)` & `1/R_LB`-Conditioned Second-Order Bonferroni Proof (`>= 0.392 > 0.39`), 23-Event Hoeffding Budgets, Theorem 4.1 Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, 23-way Hoeffding budgets `GB_E[0..22]`, and Theorem 4.1 `N_online[0..17]`
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed `<= 1,024 B` advice (with exploratory heuristic offline construction allowance `eps_prep <= 0.001` under `H3-advice-construction`), the online random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.Q(s.O)` (until `scr_cw9_m` passes, capped at `D_ = 32,768`) and walks deterministically from `RI` on `step_syn_fixed`. `E_succ` is the event that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` before exhausting any of the 23 global event budgets `GB_E[0..22]`.
- **Single-window second-order Bonferroni lower bound on `Z_i := Z_i^(4c)` conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 896 \}$:**
  Define $Z_i := Z_i^{(\text{4c})}$ to count evaluated `(claw, a2, a3)` triples in window $i$ hitting `F8 x F9_dom x F10 x F11`, hitting `W[17] == W7`, and producing a full 39-round collision along ANY of the 4 pairwise-disjoint carriers `C0 U C1 U C2 U C3`. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99211942$. Conditional on $E_{\text{full}}$, under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 896 \cdot 4245955.50 \cdot 2^{-32} \cdot 2^{-74.559205}, \qquad \mu_w := R_{\text{LB}} \cdot 896 \cdot 4245955.50 \cdot 2^{-32} \cdot 2^{-74.559205}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated 4-carrier colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes — **dividing ALL three terms by $R_{\text{LB}}$**:
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded across ALL same-carrier and cross-carrier pairs in `C0..C3` by `(eps_mate / 2) / R_LB = (881,664 / 2^33) / R_LB` (`H7-mate-row19`, exhaustive `2^32` proof on `P_4c`);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by `(R_EQ_UB / 2) / R_LB = (24907 / 2,000,000) / R_LB` (`H-equal-G-transfer`);
  3. **Distinct claws `c != c'`:** bounded via deterministic pointwise ceiling $X_{c'} \le M_{\text{EN}} = 102,942,520$ and `EPS_KEY = 2^-11` (`2.38x` above Clopper-Pearson UCB `2.05e-04` on `1 / 51,336`) by `(895 * 102,942,520 / 2^43) / R_LB` (`H5-w17-uniform`, `H-cross-claw`).
  Applying the second-order Bonferroni inequality in $(\Omega, \mathbb{P}(\cdot \mid E_{\text{full}}))$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ yields:
  $$P(Z_i \ge 1) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{9891529481839225}{426112046262648832} \approx 0.02321345.$$
- **Independent-window amplification & 23-way Hoeffding out-of-sample verification (`P(E_succ) >= 0.392 - 0.001 = 0.391 > 0.39`):** Setting `delta = 2^-40` (`delta_b = 2^-45` per event counter, 23-way union `23 * 2^-45 = (23/32) * 2^-40 < 2^-40`), external evidence analysis verifies that our compile-time window limit `K4_BW = 55 << 68 = 16233134784864405422080` strictly exceeds the analytical requirement `BW_REQ`:
  $$\lambda = \frac{-\ln(0.608 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad B_{W,\text{req}} = \lceil \lambda / \mu_w \rceil = 16133671526302548259385 \le K_{4,\text{BW}} = 55 \cdot 2^{68} = 16233134784864405422080,$$
  yielding unconstrained online collision probability `>= 0.393862 + 2^-40 > 0.392 + 2^-40`. Independently, by Hoeffding's inequality on independent capped event counters `e_{i,b} in [0, EV_MAX[b]]` with out-of-sample Maurer-Pontil population-mean UCB `MU_E[b]` (`H-global-cost-transfer`), `HB_E[b] = ceil(K4_BW * MU_E[b] + EV_MAX[b] * sqrt(K4_BW * ln(2^45) / 2))`, and every one of the 23 global budgets `GB_E[0..22]` produced inside Stage-3 `stage3_sel` (`L890-L901`) strictly satisfies **`GB_E[b] >= HB_E[b] + EV_MAX[b]`** (`min slack = +1.23%` across all `23` coordinates, enforced directly in `k4_drive` `L877-L889`):
| b | Event | `max_sel` | `sum_sel` | `GB_E` (`stage3_sel`) | `HB_E + EV_MAX` |
|---:|---|---:|---:|---:|---:|
| 0 | `e0 (ws retry)` | 1088 | 519713 | **2956590457226608676701416** | 2662234105349730108218306 |
| 1 | `e1 (i1 step)` | 44911 | 168382442 | **693242021223489971809207692** | 684632459577102052201642534 |
| 2 | `e2 (R iter)` | 36005 | 129850720 | **535447794915538798043504225** | 528778132502573721129853743 |
| 3 | `e3 (R entry)` | 270 | 978185 | **4306889241118386337874256** | 3993351157245705135092074 |
| 4 | `e4 (hg entry)` | 120791 | 452873948 | **1866103708936766799793496817** | 1842655595769979192498158463 |
| 5 | `e5 (hit base)` | 356069 | 1336394290 | **5501915340354571533476572385** | 5434756127367524684585469407 |
| 6 | `e6 (i1 W1 miss)` | 145680 | 546982210 | **2253275030793587989151912018** | 2225140717585043266317172549 |
| 7 | `e7 (hit qv/s2)` | 104028 | 376862107 | **1555289648746917451635218759** | 1535670783843919850415463990 |
| 8 | `e8 (hit em ins)` | 98228 | 401946804 | **1651394471321664776998862794** | 1630358659040750815209051664 |
| 9 | `e9 (hit evict)` | 49693 | 182208676 | **752836625309762320167135872** | 742747082111676507112460732 |
| 10 | `eA (qins)` | 207809 | 751819000 | **3099775393292649945115106177** | 3061731551892230831961420956 |
| 11 | `eB (il)` | 77476 | 279732059 | **1154536416530156564334600072** | 1139825792099319369754344712 |
| 12 | `eC (cl)` | 25 | 6905 | **447398035334120572191036** | 146098213222777871412662 |
| 13 | `eD (dr entry)` | 37179 | 134320394 | **553957793307022663939564674** | 546894310923271853945709182 |
| 14 | `eE (claw base)` | 48974 | 177162598 | **730869397231210921208109911** | 721595307485045427031146481 |
| 15 | `eF (claw F9+)` | 3752 | 13604777 | **56854687932014027467658397** | 55712118584309809094444921 |
| 16 | `eG (kd probe)` | 1283 | 4806119 | **20509959436022347087219011** | 19869356977867022065162805 |
| 17 | `eH (ke/k4q)` | 896 | 3670016 | **15332703089766457933825041** | 14885784598244448220595187 |
| 18 | `eI (k4 tail)` | 23656 | 95216123 | **391199758937298810773203095** | 386364841028029793863863699 |
| 19 | `eJ (kf entry)` | 909 | 3325666 | **13975088298352009449309215** | 13587133815462340011881304 |
| 20 | `eK (kf j-hit)` | 209 | 667108 | **3039543519771041506263308** | 2775866048346659921038137 |
| 21 | `eL (kf kw_m)` | 320 | 730561 | **3354429080821293362708873** | 3132995013676571706864222 |
| 22 | `eM (kf 2*m.h)` | 9 | 5439 | **303099100393467983953963** | 48699404376229050356112 |
  Subtracting `23 * 2^-45 < 2^-40` (23-way Hoeffding budget stops) leaves online collision probability `>= 0.393862 > 0.392`, and subtracting `eps_prep <= 0.001` leaves **`P(E_succ) >= 0.391 > 0.39`**.
- **Exact Theorem 4.1 global online primitive totals `N_online[0..17]` (from `K4_BW`, `GB_E[0..22]`, and the `23 x 18` static matrix, independently verified by Appendix E.3):**
  - **`N_online[0] (c0 (a16)) = 129475924826305240421178162013`**
  - **`N_online[1] (c1 (o16)) = 113215333758081424570510685217`**
  - **`N_online[2] (c2 (s16)) = 101653998483506803933684292727`**
  - **`N_online[3] (c3 (a32)) = 55366154165874591522707512597`**
  - **`N_online[4] (c4 (b32)) = 116553812825447332463958823605`**
  - **`N_online[5] (c5 (e32)) = 22474785973554301422966288561`**
  - **`N_online[6] (c6 (o32)) = 30858195272492202791620870550`**
  - **`N_online[7] (c7 (a64)) = 13257778303970359005802330656`**
  - **`N_online[8] (c8 (v64)) = 15895528843277534280476139349`**
  - **`N_online[9] (c9 (b256)) = 2389752005263549780173894440119`**
  - **`N_online[10] (cA (a256)) = 5516464097173457996706362609`**
  - **`N_online[11] (cB (e256)) = 57303833802873721980016714637`**
  - **`N_online[12] (cC (o256)) = 16814749456581391705705038`**
  - **`N_online[13] (cD (s256)) = 75081268301874501620665180499`**
  - **`N_online[14] (cE (z256)) = 10267376050725176375824327041`**
  - **`N_online[15] (cF (v256)) = 277504163007266598986754166`**
  - **`N_online[16] (cG (br)) = 103932776303579653676358639613`**
  - **`N_online[17] (cH (oh)) = 3562788658013544644609342`**

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`, `hashsmash-operation-gate-caps-v7.json`)
Every category in `gate-ledger.json` is an exact, non-overlapping worst-case bound derived deterministically from `k4_drive`'s enforced `GB_E[0..22]` and `K4_BW` via Theorem 4.1 or proved deterministically worst-case:

| Ledger Item | Count Basis | Published Cap (`v7`) | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_add16` (`c0`) | `program_enforced_limit` | `add[16] = 74` | `129475924826305240421178162013` | `9581218437146587791167183988962` | `0.98%` |
| `online_ord16` (`c1`) | `program_enforced_limit` | `unsigned_compare[16] = 61` | `113215333758081424570510685217` | `6906135359242966898801151798237` | `0.71%` |
| `online_sel16` (`c2`) | `program_enforced_limit` | `select[16] = 48` | `101653998483506803933684292727` | `4879391927208326588816846050896` | `0.50%` |
| `online_add32` (`c3`) | `program_enforced_limit` | `add[32] = 154` | `55366154165874591522707512597` | `8526387741544687094496956939938` | `0.87%` |
| `online_bit32` (`c4`) | `program_enforced_limit` | `xor[32] = 32` | `116553812825447332463958823605` | `3729722010414314638846682355360` | `0.38%` |
| `online_eq32` (`c5`) | `program_enforced_limit` | `equal[32] = 63` | `22474785973554301422966288561` | `1415911516333920989646876179343` | `0.15%` |
| `online_ord32` (`c6`) | `program_enforced_limit` | `unsigned_compare[32] = 125` | `30858195272492202791620870550` | `3857274409061525348952608818750` | `0.40%` |
| `online_add64` (`c7`) | `program_enforced_limit` | `add[64] = 314` | `13257778303970359005802330656` | `4162942387446692727821931825984` | `0.43%` |
| `online_varshift64` (`c8`) | `program_enforced_limit` | `variable_logical_shift[64] = 1,163` | `15895528843277534280476139349` | `18486500044731772368193750062887` | `1.89%` |
| `online_bit256` (`c9`) | `program_enforced_limit` | `xor256 = 256` | `2389752005263549780173894440119` | `611776513347468743724516976670464` | `62.69%` |
| `online_add256` (`cA`) | `program_enforced_limit` | `add-mod-2^256 = 1,274` | `5516464097173457996706362609` | `7027975259798985487803905963866` | `0.72%` |
| `online_eq256` (`cB`) | `program_enforced_limit` | `equal256 = 511` | `57303833802873721980016714637` | `29282259073268471931788541179507` | `3.00%` |
| `online_ord256` (`cC`) | `program_enforced_limit` | `unsigned-order256 = 1,021` | `16814749456581391705705038` | `17167859195169600931524843798` | `0.00%` |
| `online_sel256` (`cD`) | `program_enforced_limit` | `select[256] = 768` | `75081268301874501620665180499` | `57662414055839617244670858623232` | `5.91%` |
| `online_ctz256` (`cE`) | `program_enforced_limit` | `ctz[256] = 1,526` | `10267376050725176375824327041` | `15668015853406619149507923064566` | `1.61%` |
| `online_varrot256` (`cF`) | `program_enforced_limit` | `variable-rotate256 = 6,144` | `277504163007266598986754166` | `1704985577516645984174617595904` | `0.17%` |
| `online_branch256` (`cG`) | `program_enforced_limit` | `conditional-branch256 = 1,532` | `103932776303579653676358639613` | `159225013297084029432181435887116` | `16.32%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `7791904696734914602748880` | `49673392441685080592524110000` | `0.0051%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `40000000` | `255000000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `4951760157143775260045281776` | `31567471001791567282788671322000` | `3.2346%` |
| `target_compressions` (`GB_E[0] + 2*GB_E[22] + 2^81 + H_SEL`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `5980640297242803006309694` | `401498325074801094222588687302` | `0.0411%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`975928470876017130460178555968112`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 480 + 150000 = (16233134784864405422080 + 1) * 480 + 150000 = 7791904696734914602748880` word-RAM operations (deterministic worst-case `115,303 <= 150,000` one-time `Attack.__init__` zero-fill + `448 <= 480`/window outer loop in `k4_drive` `L877-L889` + `213 <= 480` worst-case exit, maintaining all 23 accumulators inside fixed `RM[A.gb..A.gb+22]` with zero heap allocation; conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 40000000` (`K4_SETUP = 30,478,437 <= 40,000,000`, including explicit metered zeroing of all `23,600` words of `RM` and `191` ROM stores, `0` compressions, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 4096 * 2^80 + 2^51 + 2360635099632 = 4951760157143775260045281776` (covering Stage-1 SFS + Stage-2 `id=351` + Stage-3 exhibited pure-`Mach` `stage3_sel` `L890-L901`: `4,096` windows under `EV_SEL` + `<= 419 <= 480`/win running max/sum + `1,338 <= 4,096` final exit & pure-`Mach` integer `(EV_MAX, GB_E)` reduction + `115,446 <= 150,000` `Attack.__init__ + a.Z(23)`, zero floats, charged at `K = 6,375`).
- `target_compressions = (GB_E[0] + 2 * GB_E[22]) + 2^81 + (4,096 * 3,000) = 3562788658013544644609342 + 2417851639229258349412352 + 12288000 = 5980640297242803006309694` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(975928470876017130460178555968112 / 59,073)) = 93.738263187929` (`-0.098100` full bits below live frontier `7178e6ba` at `93.836362980234`); `preprocessing_log2 = ceil_12(log2(31729788635887945084639701052816 / 59,073)) = 88.795397592366`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `C()`, `D_ = 32,768`, `GATE = 896`, or fixed finite constants (`26`, `28`, `32`, `128`, `130`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with RAM accumulators `RM[A.gb..A.gb+22] <= GB_E[0..22]`. Whenever `k4_drive` terminates with `A.u == 1`, `kf` has verified `m.h(s.V, wm) == m.h(s.V, w2)` with `w2 = (wm + KD) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` (at `RM[A.ma..A.ma+3]`) and `Msg_B = M0 || w2` (at `RM[A.mb..A.mb+3]`) via `_p`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **9** score-critical heuristics (mirroring `claim.json` verbatim; contiguous public panel seeds without cryptographic `holdout_nonce` are explicitly disclosed in every empirical heuristic and in Appendix E):
1. **`H1-stamp-gatefull` (score-critical):** Stage-3 selection-frozen 23-event cap `EV_MAX = (1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43)` retains `1,024/1,024` full `896`-claw held-out windows (`0` guard violations across all `13,315` windows), giving finite-sample distribution-free Bonferroni-33 Clopper-Pearson `R_LB = 0.99211942` and Maurer-Pontil Empirical Bernstein UCBs `MU_E = [164, 42175, 32574, 246, 113512, 334794, 137074, 94601, 100434, 45755, 188610, 70216, 9, 33690, 44452, 3432, 1224, 917, 23801, 837, 171, 193, 3]`. *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Four-carrier pairwise-disjoint (`C0..C3`) parity-01 tail priced from `112` participant runs of shipped entry-weighted `_rm` (`36,700,160` K4 trials across `C0..C3`, `4,299` verified collisions, `1,060` class-01, `disjoint_ok = 1` on all 112/112 runs, Bonferroni-33 heuristic Student-t LCB `df = 111` `p_tail = 2^-74.559205`, diagnostic 100k bootstrap `2^-74.516913`); 14 organizer Docker KATs (`r39-mate-01..14`) re-execute the identical `_rm` code on fresh organizer-injected seeds. *Limitation:* Student-t interval relies on normal-approximation sampling stability rather than a finite-sample distribution-free bound, and SMC samples random recovered `cv` and unconstrained `a0` rather than conditioning directly on `scr_cw9_m`-screened walk `cv` and `_ma(ze)`-constrained `a0`.
3. **`H3-advice-construction` (score-critical):** Complete 3-stage exhibited pure-`Mach` offline construction of the `<= 1,024 B` nonuniform advice plus BOTH `EV_MAX` and `GB_E` (`nonuniform_advice_log2_bytes = 10.0`, `K4_BW = 55 << 68` (smallest `n << 68 >= BW_REQ`)) — combining Stage-1 ePrint 2026/1120 Table 21/23 39-round SFS solver (`2^42.545` compressions in `< 200 KiB` RAM; `id=351` witness verified as `sfs_collision = 1`), Stage-2 non-circular static-RAM `id=351` search (`stage2_id351_search` at `L443`, `< 2^45 << 2^50` aux ops, `0` compressions), and Stage-3 exhibited pure-`Mach` `stage3_sel` `4,096`-window `(EV_MAX, GB_E)` calibration under `EV_SEL` (`L890-L901`, zero floats, `H_SEL = 12,288,000`, `AUX_SEL = 2,360,635,099,632`; only the `K4_BW` multiplier `55` depends on external validation panels `HOLD`/`EN`/`equal-G`/`mate-112`) — is unconditionally charged at **`2^81 + H_SEL` literal `sha256-r39` compressions + `4,096 * 2^80 + 2^51 + AUX_SEL` aux word-RAM ops** (`> 2^38x` above Table 23; exploratory heuristic offline failure allowance `eps_prep <= 0.001`) plus deterministic static-RAM startup `K4_SETUP = 30,478,437 <= 40,000,000` (`0` compressions, `preprocessing_log2 = 88.795397592366`). *Limitation:* the full `2^40`-step Phase-1A + `2^80`-step Phase-1B Stage-1 search (`stage1_sfs_search` + `_V`, Section 2.6) is not executed to completion inside the bounded 20s container (`r39-transplant-claw` meters its per-iteration cost separately from verifying the Stage-1 SFS witness `sfs_collision = 1` and running Stage 2 on that verified witness with zero Stage-2 advice inputs); `eps_prep <= 0.001` is an exploratory heuristic rather than a formal proof; organizer KATs return `0` pairs with untrusted observations (executable consistency only).
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W7` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor `id=351` byte-uniformity test (`14,098` `F8`-valid entries, Bonferroni-4 `p > 0.04`, Section 2.3a).
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 26 nonzero mate offsets across all 192 `MV=0x1a400000` groups covering the FULL 4-carrier union `P_4c` (`|P_4c| = 73,216`, `|D_4c| = 11,428,043`, `0` zero-`Delta` hits, worst single-offset `125,952 / 2^32` at `dd = 0x00400000`, exact 7-mate `eps_mate/2 = 881,664 / 2^33` across all same-carrier and cross-carrier mate pairs in `C0..C3`, divided by `R_LB`) + 112-run `_rm` tracing (`0 / 571` `F8`-passing mates past row 19 across `6,356` mates).
6. **`H-cross-claw` (score-critical):** Conservative ceiling `EPS_KEY = 2^-11 = 4.88e-4` on cross-claw rounds `18..19` survival (`D_cross = (895 * 102,942,520 / 2^43) / R_LB`, using deterministic pointwise `M_EN = 102,942,520`), backed by 112-run `mate-112-v16` (`xa18 = 25,874` vs `xu18 = 25,549`, `xa20 = 1 / 51,336`, `xu20 = 0 / 51,336`, exact finite-sample distribution-free Bonferroni-33 Clopper-Pearson UCB `2.054548e-04`, `2.38x` headroom below `2^-11`).
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of distribution-free Maurer-Pontil `MU_E = [164, 42175, 32574, 246, 113512, 334794, 137074, 94601, 100434, 45755, 188610, 70216, 9, 33690, 44452, 3432, 1224, 917, 23801, 837, 171, 193, 3]` into the 23-way Hoeffding hard-budget ledger `GB_E[0..22]` (`delta_b = 2^-45`, union `23 * 2^-45 < 2^-40`) mapped via Theorem 4.1's exact static `23 x 18` matrix to `N_online[0..17]`, backed by 0-op C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 65,536-claw distribution-free betting lower bound `EN_LB = 4245955.50` (`F8/TOT = 0.07028186` vs `9/128`, deterministic range `[0, 102,942,520]`) to fresh production claws conditioned on `E_full`, backed by `8,192/8,192` full windows under `EV_MAX` (bit-for-bit identical claws), live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `6,144`-`w` (`6 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (heuristic Bonferroni-33 Student-t UCB `R_EQ_UB = 0.024907`, worst FIB `hi = 2`, contributing `(R_EQ_UB / 2) / R_LB`) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute `experiments/r39joint_k8_f9syn_k4.py` (`65493 B <= 65,536 B`, SHA-256 `8217272a5f84576bd24aff83f904271453e22a4a7652b847f416e17b2a9536ad`) inside the organizer's isolated Docker container under fresh organizer-injected seeds (returning `0` message pairs, establishing executable consistency only):
- **`r39-transplant-claw`:** Trial 0 emits 16 keys (`sfs_collision = 1`, `stage1_ops = 8406`, `stage2_ops = 208759`, `stage2_cnt = 3`, `groups = 104`, `classes = 832`, `blocks = 130`, `unique_pref = 29,788`, `kept_fibs = 6`, `k4_mem_bytes = 1037200`, `k4_setup = 30478437`, `sample_valid = 16`, `sample_w9_ok = 16`, `sample_trail = 16`, `planted_16 = 16`, `planted_6fib = 6`) and asserts live Stage-1/Stage-2 bounds (using diagnostic `AM_` inside `# KAT HARNESS`), `RM[o2+12..15]` Stage-2 advice output, `0` setup/Stage-2 compressions, `K4_SETUP <= KS`, and `K4_MEM <= 2^20`. Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive` under actual production `screen = 1` and 23-event `EV_MAX`: Trial 0 (`win = 2^17`, `off_inv_ok = 1`, `drive_ok = 1`, `planted_16 = 16`), Trial 1 (`win = 2^18`, `stamp_ok = 1`), Trial 2 (live `F8` density check), Trial 3 (live distinct-key `equal-G` co-hit check).
- **`r39-mate-01..14`:** 14 independent organizer-seeded paired entry-weighted 4-carrier disjoint SMC runs (`C0..C3`, `327,680` K4 trials + `65,536` PUB trials/run, asserting `disjoint_ok = 1` and emitting `log2_tail = log2(p_c01)`) with mate tracing and cross-claw checks.

---

## 8. Attribution and Lineage

This filing is soispoke's **`7178e6ba-c29b-46fd-9232-5cf9c6d4fc7d`** with `EN_LB` changed (Appendix F); all else is 7178e6ba's, which builds directly on:
1. **`ed3c6548-83fb-49e3-acea-dc684dc45ebe`** (`mooselumph/hashsmash-pareto/sha256`, live `r = 39` frontier `94.062600225259`, adopting its narrow-width `integer_caps_by_width[16/32/64/256]` gate-ledger methodology, `183`-gate branchless clamped 16-bit addressing, `select`-based shift/unpack lowering, and multi-carrier disjoint rounds `18..23` tail-union concept);
2. **`af429d1e-d8b3-4005-8e8e-d134dc37fd7e`** (`95.870829123984`, adopting its `id=351` witness and pure-primitive register-resident static-walk inspiration);
3. **`34f315ca-82ec-4ab8-93b9-c74f09dd6502`** (`99.072455903389`, `k = 8` transplant, `K4` prefix table architecture, `S6uv` stamp/gate-full Hoeffding ledger, and 16-KAT organizer harness);
as well as ePrint 2026/1120 Tables 21 & 23. All three prior Yukon submissions are explicitly declared in `dependencies.json`.

---

## Appendix A: Predeclaration, 0-Op 18-Primitive + 23-Event C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 8,000,001..8,000,003` (`3` full `win = 2^24` windows, `check=1` in Python vs `walk_engine_v17.c` under frozen `EV_MAX`).
   - **Stage-3 calibration panel (fully billed in `H_SEL` and `AUX_SEL`):** `seeds 8,100,001..8,104,096` (`4,096` windows executed by pure-`Mach` `stage3_sel` under explicit hard `EV_SEL`, deriving BOTH `EV_MAX = (1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43)` AND `GB_E[0..22]` from `K4_BW = 55 << 68` (smallest `n << 68 >= BW_REQ`)).
   - **External out-of-sample held-out validation panel (Appendix E.1, uncharged evidence analysis):** `seeds 8,200,001..8,201,024` (`1,024` windows run directly under frozen `EV_MAX`; the only attack constant that depends on it is the `K4_BW` multiplier `55`, set from the certified bound set of Appendix F).
   - **External `F8` entry validation panel (Appendix E.2, uncharged evidence analysis):** `seeds 8,300,001..8,308,192` (`8,192` independent windows under `EV_MAX` x `8` evenly spaced claws `[0, 112, 224, ..., 784]` = `65,536` real claws; all `8,192 x 896` claws verified 100.000% bit-for-bit identical; the only attack constant that depends on it is the `K4_BW` multiplier `55`, set from the certified bound set of Appendix F).
   - **External 4-carrier disjoint tail validation panel (Appendix E.4, uncharged evidence analysis):** `112` independent participant runs of shipped entry-weighted `_rm` (`sha256("v16-mate-panel:r39-mate-XXX:trial:0")`, `XXX = 001..112`, `36,700,160` K4 trials across `C0..C3`; the only attack constant that depends on it is the `K4_BW` multiplier `55`, set from the certified bound set of Appendix F).
   - **External 6-`FIB` exact entry-level `equal-G` validation panel (Appendix E.5, uncharged evidence analysis):** `6 x 1,024 = 6,144` i.i.d. `w` draws from `splitmix64` seed `0x3510000015` (the only attack constant that depends on it is the `K4_BW` multiplier `55`, set from the certified bound set of Appendix F).
2. **Exact 0-op C-vs-Python parity (`walk_engine_v17.c` vs shipped `r39joint_k8_f9syn_k4.py` at full `WIN = 2^24, GATE = 896`):**

| Seed | 23-Event `e0..eM` (C == Python) | `CDIFF` / `EDIFF` | `cnt` | Claws `(896 x 3)` | `guard_fail` |
|---:|---|---|---:|---|---:|
| `8000001` | `(239, 40873, 31232, 237, 110136, 325211, 133279, 91323, 98097, 44230, 182417, 67710, 0, 32450, 42814, 3224, 1145, 896, 23344, 850, 205, 253, 2)` | `(0,)*18` / `(0,)*23` | `896` | `2,688 / 2,688` exact | `0` |
| `8000002` | `(22, 41703, 32237, 243, 112177, 331635, 136033, 93630, 98166, 45594, 187120, 69622, 0, 33612, 44414, 3422, 1202, 896, 23168, 810, 190, 231, 2)` | `(0,)*18` / `(0,)*23` | `896` | `2,688 / 2,688` exact | `0` |
| `8000003` | `(229, 40803, 31515, 235, 109191, 321487, 131204, 90529, 98118, 43996, 180602, 67270, 1, 32227, 42494, 3334, 1217, 896, 23181, 798, 166, 221, 2)` | `(0,)*18` / `(0,)*23` | `896` | `2,688 / 2,688` exact | `0` |

3. **Global guard maxima & Theorem 4.1 verification across all `13,315` full `win = 2^24` windows (`11,930,240` claws):**
   - `sel_4096` (under `EV_SEL_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 65, 189, 100, 83, 183, 52, 179, 43, 2, 1, 4, 3, 15, 1, 48, 1, 1, 1, 1)`.
   - `hold_1024` (under `EV_MAX`): `1,024/1,024` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 62, 190, 96, 79, 175, 48, 170, 40, 2, 1, 4, 3, 12, 1, 47, 1, 1, 1, 1)`.
   - `en_8192` (under `EV_MAX`): `8,192/8,192` full, `guard_fail = 0`, `max_d = (1, 16, 8, 1, 67, 189, 98, 83, 178, 50, 177, 41, 3, 1, 4, 3, 15, 1, 49, 1, 1, 1, 1)`.
   - Theorem 4.1 linear bound `actual[k] <= lin_bnd(ev)[k]`: **`13,315 / 13,315` passed with `0` violations**, `min_slack = [538549, 453682, 278092, 51234, 255145, 94284, 146289, 4, 7283, 1550443, 0, 312670, 0, 162546, 121, 202, 679166, 0]`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional `-0.20` bits beyond our conservative `df = 111` Bonferroni-33 LCB `2^-74.559205`, `time_log2` would be `93.93` (`K4_BW = 63 << 68`), still below `ed3c6548` (`94.062600`). Similarly, relaxing `EPS_KEY` `16x` from `2^-11` to `2^-7` (to `38x` above our Clopper-Pearson UCB `2.05e-04`) shifts `DIV` to `0.175` (`+0.24` bits -> about `93.98`).

---

## Appendix E.1: Held-Out 1,024-Window 23-Event Records (`8,200,001..8,201,024`, `EV_MAX = (1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v17.c`):
```python
for sd in range(8200001, 8201025):
    rng = random.Random(sd)
    A = Attack(win=WIN, oracle=lambda: rng.getrandbits(256), check=0, k4=1, screen=1, wmax=EV_MAX, dm=Mach())
    A.run_window()
    # record A.ev() = (e0..eM) [all 1,024/1,024 reached GATE=896, 0 guard failures]
```
One held-out window per line in sequential seed order `8,200,001..8,201,024` (`1,024 / 1,024` saturated `cnt = 896`). Block SHA-256: `af6497a4ecf74930c540026418885e6adb4ab93f470320c04a2ab4bacfa7e21c`:

```text holdout-1024-23e
28,39564,30139,228,106333,314487,128862,87831,98102,42244,175206,64920,0,31343,41518,3344,1200,896,23241,849,165,189,0
8,40553,31176,234,108807,320603,130986,90155,98127,43760,179472,66861,0,32379,42560,3177,1129,896,23215,796,147,122,0
303,39596,30008,227,106472,313895,128450,87437,98084,42283,174462,64870,9,31119,41052,3208,1194,896,23145,846,189,213,1
40,41677,32239,244,111884,330665,135337,93997,98138,45029,187692,69620,6,33308,43908,3479,1196,896,23205,856,176,177,2
116,41435,32032,241,111268,327850,133931,92857,98107,44856,185094,68714,1,33060,43538,3403,1161,896,23181,758,148,142,0
153,40042,30505,230,107634,316535,129217,88615,98095,42445,176619,65836,2,31543,41623,3254,1200,896,23262,802,179,175,0
139,41857,32532,245,112759,332268,136094,94397,98147,45029,188267,70076,2,33830,44702,3471,1223,896,23345,830,166,171,2
30,41286,31643,241,111157,328302,134653,92845,98130,44853,184987,68707,4,32908,43458,3341,1172,896,23403,810,159,193,3
93,42961,33511,254,115528,341818,139968,97883,98172,47641,195484,72348,0,34931,46244,3487,1195,896,23000,799,143,114,1
74,40811,31209,236,109703,323710,132832,90908,98121,44065,181223,67280,5,32405,42937,3295,1242,896,23235,791,185,225,4
163,41325,31789,242,111055,328138,134358,93277,98108,44823,185846,68930,4,32964,43471,3331,1199,896,23168,804,187,189,1
4,42132,32836,246,113171,332762,136127,94792,98168,45670,188822,70600,2,33701,44425,3362,1212,896,23113,812,179,212,1
152,40967,31427,237,110217,325131,133020,91329,98125,44324,181821,67583,0,32540,42998,3216,1156,896,23320,790,178,201,0
8,41315,31914,241,111347,328381,134565,92856,98142,44761,185186,68832,0,33141,43825,3429,1176,896,23369,821,155,203,0
229,41157,31582,240,111073,327102,134050,92456,98138,44678,184722,68626,2,32917,43351,3298,1201,896,23108,844,185,215,3
7,41689,32417,244,112453,331445,135862,94025,98141,45474,187771,70023,1,33353,44005,3289,1193,896,23242,783,147,156,2
296,40995,31431,238,110609,326053,133759,91646,98167,44540,182969,67989,2,32587,43050,3270,1169,896,23235,853,187,232,2
151,40821,31618,238,110092,325026,133479,91693,98128,44050,183124,68334,1,32723,43085,3306,1184,896,23447,856,179,198,1
95,41310,31957,240,111083,327222,133645,92432,98158,44661,184463,68852,0,33069,43470,3357,1173,896,23329,786,160,154,1
1,41473,32386,241,111690,328769,134590,92844,98122,44954,185595,69256,1,33245,43682,3448,1119,896,23249,826,169,135,0
243,40529,31032,232,108827,319858,130435,89415,98107,43546,178551,66546,0,32010,42047,3305,1172,896,23165,824,164,152,0
17,40830,31232,238,109847,325272,133397,91713,98115,44472,183238,67793,0,32648,42996,3315,1166,896,23181,856,174,142,0
102,40834,31429,237,109962,324198,132952,91320,98137,44122,181953,67723,0,32673,43171,3297,1161,896,23280,829,164,224,1
23,39588,30257,227,106309,313204,128026,87441,98077,41976,174698,64835,1,31101,41039,3232,1172,896,23289,850,175,254,0
17,40948,31466,237,110276,325298,133552,91331,98120,44653,181927,67684,0,32611,42976,3267,1177,896,23261,799,154,136,1
28,43932,34865,261,118286,348227,142438,100545,98201,48523,200993,75083,0,36000,47430,3576,1189,896,23281,811,185,208,1
205,41288,32216,241,110804,326909,133456,92835,98131,43926,184871,68747,2,33133,43668,3348,1158,896,23482,822,173,165,1
195,40946,31510,237,110015,325207,133063,91320,98148,44450,182436,67824,0,32606,42964,3231,1149,896,23074,831,137,96,0
39,41216,31830,240,110869,327712,134345,92454,98140,44643,184733,68648,5,33001,43480,3267,1140,896,23169,818,134,168,2
165,40765,31414,236,109795,323446,132494,90933,98108,43677,181578,67720,0,32353,42558,3304,1196,896,22993,779,169,158,1
186,41740,32147,245,112321,331452,135553,94387,98168,45224,188336,69756,3,33573,44378,3393,1159,896,23340,829,157,147,1
96,39505,30217,228,106374,313812,128473,87835,98043,41912,175154,65017,0,31118,41073,3208,1192,896,23125,815,178,192,5
145,41465,32362,242,111454,328586,134487,93242,98135,44291,185881,69351,15,33315,43924,3264,1164,896,23189,790,139,128,1
153,40141,30659,232,108101,318493,130360,89349,98126,42941,178175,66116,0,31819,41979,3153,1162,896,23271,860,174,212,2
187,41453,32056,243,111561,329099,134731,93626,98141,44938,186456,69148,4,33334,43760,3425,1188,896,23132,836,167,227,1
20,40698,31198,235,109245,322417,131824,90536,98116,43727,180946,67245,0,32579,43037,3284,1166,896,23263,808,165,221,2
103,40638,31336,235,108965,321072,131165,90586,98136,43564,180663,67432,1,32578,43024,3348,1191,896,23230,870,178,244,0
10,42669,33357,251,114394,337586,137787,96697,98172,46426,192803,71520,1,34349,45252,3528,1199,896,23068,840,177,168,2
28,42633,33368,251,114597,338147,138181,96687,98164,46422,193096,71769,3,34695,45668,3390,1168,896,23110,740,165,159,0
88,40151,30856,231,107862,317771,129978,89006,98100,42960,177804,66098,0,32005,42227,3250,1134,896,23231,771,166,191,2
250,42998,33993,254,115756,341102,139656,97873,98170,46674,195504,73010,0,35091,46211,3531,1174,896,23020,812,152,124,1
14,40672,31303,235,109324,322483,132114,90530,98117,43497,180963,67451,4,32155,42463,3334,1169,896,23368,806,181,184,1
3,39709,29960,228,106774,314980,128848,87866,98077,42860,175078,64908,3,31018,40936,3185,1175,896,23220,763,154,177,3
5,40976,31739,238,110020,324461,132882,91680,98158,44030,182570,68080,1,32417,42777,3251,1182,896,23265,816,167,174,2
16,41743,32403,244,112158,330996,135213,93962,98170,45257,187623,69830,3,33479,44175,3437,1164,896,23051,762,172,176,0
17,39909,30236,230,107329,317462,129948,88632,98118,42998,176571,65294,0,31287,41320,3165,1161,896,23268,842,160,145,2
141,40821,31366,236,109514,323428,132139,90935,98124,43788,181349,67392,4,32409,42737,3310,1198,896,23126,768,158,174,3
60,41683,32187,242,112199,330704,135685,93245,98160,45479,186182,69550,8,33253,43870,3434,1225,896,23394,863,169,187,2
61,38980,29257,221,104604,308413,126043,85130,98072,41708,169427,63182,0,30133,39665,3098,1185,896,23158,774,154,149,0
27,42148,33138,248,113188,335002,137311,95570,98162,45567,190957,71165,0,34069,44980,3413,1137,896,23113,808,166,141,0
170,42755,33793,253,115119,340045,139114,97433,98199,46594,194545,72397,1,35023,46097,3445,1150,896,23235,790,176,191,3
20,39707,30305,228,106961,315550,129130,87819,98070,42887,174943,65149,0,31202,41155,3279,1127,896,23231,794,160,169,2
20,39795,30047,228,107261,316006,129378,87844,98101,42717,174952,65031,1,31309,41496,3244,1119,896,23304,856,192,219,1
97,40466,31048,233,109018,321202,131539,89754,98141,43739,179273,66849,2,32002,42207,3331,1183,896,23273,821,177,182,0
214,39021,29285,222,105127,310036,126791,85476,98058,41952,170793,63157,0,30492,40400,3130,1150,896,23348,839,166,161,0
79,41913,32663,245,112803,333524,136800,94382,98152,45866,188240,70165,0,33360,43824,3313,1165,896,23087,789,155,153,1
40,40012,30367,230,107996,318474,130830,88592,98079,43244,177052,65732,0,31438,41527,3279,1202,896,23256,802,162,257,2
123,40731,31013,235,109586,323593,132467,90523,98127,44404,180249,66979,1,32261,42503,3268,1194,896,23309,809,167,189,1
24,40647,31467,235,109085,322207,131953,90505,98098,43867,180813,67355,1,32279,42683,3261,1167,896,23119,800,150,148,1
85,40225,30697,231,108235,318478,130067,88975,98111,42933,177755,66272,4,31753,41869,3411,1169,896,23197,857,174,230,0
212,39595,30339,228,106335,313871,128299,87817,98088,42144,174993,65296,0,31106,41164,3187,1161,896,23458,854,168,158,2
77,42277,33118,248,113809,336001,137451,95567,98181,46255,190992,70998,0,33967,44876,3456,1158,896,23259,807,175,185,2
239,42094,32827,247,112986,333237,136238,95169,98167,45513,189611,70571,7,33861,44660,3464,1200,896,23395,811,165,171,1
27,40307,30992,233,108240,319865,130465,89783,98104,42987,178904,66677,0,31833,41842,3326,1166,896,23474,829,171,176,0
66,40265,30795,232,108465,319826,131039,89359,98101,43322,178283,66307,0,32032,42258,3193,1148,896,23196,806,161,159,3
41,42637,33279,252,114639,338394,138512,97093,98181,46354,193666,71960,0,34337,45261,3359,1177,896,23144,845,182,195,2
124,43397,34391,257,116650,343252,140484,99014,98172,47212,197547,73704,0,35436,46474,3523,1155,896,23104,848,195,188,2
8,43626,34577,259,117356,346248,141732,99799,98211,47561,199361,74404,3,35869,47254,3443,1158,896,23387,782,166,186,0
34,40713,31254,235,109336,322333,131798,90589,98095,43816,180582,67039,4,32099,42518,3255,1177,896,23187,800,177,142,1
339,42281,33104,250,113907,335997,137773,96331,98147,46063,192323,71567,0,34232,45225,3374,1208,896,23181,865,173,214,6
20,40759,31377,235,109305,322932,131710,90550,98140,43807,180849,67265,1,32438,42821,3242,1160,896,23107,817,184,191,3
124,41688,32280,243,112512,331625,135856,93595,98142,45747,186338,69352,0,33367,43927,3388,1174,896,23501,882,173,179,2
46,41234,31740,240,111110,327900,134395,92469,98155,44791,184760,68539,0,33002,43480,3446,1185,896,23040,774,163,161,2
46,41168,31956,240,110532,325860,133309,92446,98122,44751,184553,68652,0,32829,43347,3210,1173,896,23187,803,148,174,1
207,41647,32207,243,111911,330158,134918,93629,98148,45164,186770,69505,2,33389,44020,3434,1185,896,23270,768,157,143,1
55,40338,30742,232,108712,320359,131390,89353,98120,43811,178568,66552,1,31899,42008,3235,1151,896,23267,837,152,197,2
257,41032,31716,239,110545,326199,133974,92080,98099,44201,183298,68400,0,32760,43263,3302,1193,896,23313,816,183,178,3
75,42331,33011,248,113826,335742,137382,95580,98185,46346,190536,70833,1,33879,44725,3446,1154,896,23185,803,162,198,2
4,41202,31693,240,110876,327793,134252,92439,98137,44748,184204,68672,1,33024,43555,3433,1207,896,23332,776,148,138,2
124,40890,31228,237,110185,325272,133432,91277,98125,44610,182204,67460,0,32530,43029,3381,1201,896,23323,752,152,177,2
448,44073,34979,264,118464,350163,143487,101744,98202,48541,203207,75335,1,36051,47698,3523,1166,896,23203,804,165,145,1
163,40338,30900,232,108008,317685,129559,89400,98106,42890,177951,66305,1,31817,41968,3283,1149,896,23597,824,160,180,0
349,42671,33588,253,115137,339816,139372,97492,98162,46586,194783,72459,1,34671,45671,3458,1170,896,23425,821,158,195,0
170,39554,30118,227,106563,314435,129030,87428,98094,42175,174670,64998,5,31201,41106,3165,1179,896,23299,760,162,159,1
52,41366,32204,241,110921,327018,133286,92850,98118,44178,185320,69128,0,33099,43702,3254,1174,896,23388,797,156,163,1
161,41182,32004,240,110755,326477,133711,92481,98120,44249,184467,68778,3,33103,43394,3484,1175,896,23354,800,148,103,0
11,42393,33005,250,114171,336531,137729,96322,98185,45869,191910,71244,4,34150,44950,3354,1149,896,23168,816,157,188,0
61,42529,33046,251,114739,339562,139225,96681,98177,46736,192589,71272,0,34253,45157,3372,1157,896,23334,840,162,149,0
44,42130,32756,247,113298,334788,137064,95152,98149,45855,189480,70369,0,33996,45059,3449,1240,896,23203,806,166,199,2
21,40052,30363,230,107398,316978,129675,88606,98087,43002,176830,65623,5,31555,41673,3242,1193,896,23458,810,148,194,1
42,39519,30039,226,106165,313249,128110,87058,98095,42185,173564,64755,1,31305,41279,3179,1154,896,23207,784,165,180,1
48,43726,34496,260,117304,346939,141954,100197,98189,48049,199760,74313,0,35604,46950,3549,1175,896,23233,836,162,210,0
150,38609,29306,220,103936,307032,126058,84741,98034,40895,169101,62966,1,30212,39917,3148,1189,896,23449,820,173,158,0
89,41396,31912,241,111631,329913,135106,92830,98158,45133,185299,68838,1,33219,43927,3315,1191,896,23126,818,172,170,0
176,40576,31235,235,109214,321942,131729,90513,98130,43390,180655,67166,1,32368,42506,3380,1176,896,23398,825,189,226,2
77,40053,30623,231,107803,317224,129841,88987,98097,42768,177601,65900,5,31825,41977,3223,1180,896,23194,773,162,136,0
125,41414,31916,241,111138,328425,134197,92830,98135,44957,185178,68934,4,33060,43660,3503,1156,896,23203,819,171,177,2
125,41795,32539,245,112633,332264,136210,94382,98164,45758,188165,70136,0,33520,44350,3465,1170,896,23166,791,187,212,2
145,41758,32432,244,112171,330373,135236,94037,98184,45067,187449,69987,0,33584,44285,3372,1191,896,23389,818,166,194,1
57,41475,31959,242,111457,328892,134772,93248,98170,44691,185719,69178,0,33036,43739,3321,1209,896,23379,860,177,213,5
106,43279,34068,256,116599,344438,141091,98635,98204,47871,196446,73325,0,35178,46309,3527,1147,896,23295,804,145,190,1
315,44068,34693,262,118296,349225,142774,100960,98206,48432,201571,75031,0,36020,47391,3498,1194,896,23278,807,159,165,3
185,40049,30584,231,107381,316788,129527,88967,98106,42505,177655,65692,4,31668,41752,3241,1202,896,23241,808,186,218,2
87,42745,33555,252,115041,339362,138957,97129,98184,46924,193474,72012,2,34571,45560,3471,1198,896,23089,826,171,142,1
109,41705,32480,245,112371,332331,136104,94348,98170,45247,188112,70148,2,33296,43915,3464,1232,896,23114,796,166,166,1
71,39718,30251,227,106886,315336,129215,87411,98074,42531,174651,65203,1,31279,41289,3217,1175,896,23181,803,163,195,0
70,41717,32402,244,112106,331055,135086,93994,98136,45439,187488,69727,3,33198,43801,3391,1201,896,23297,762,166,196,1
281,39936,30596,230,107263,316950,129607,88620,98069,42695,176808,65818,0,31662,41788,3326,1175,896,23313,776,164,227,0
289,39759,30053,228,107084,316073,129545,87840,98076,42684,174880,64973,0,31077,40909,3098,1150,896,23244,808,153,206,3
245,42126,32994,247,113331,334617,137000,95164,98152,45777,190016,70736,0,33917,44900,3516,1201,896,23334,826,165,271,0
399,39970,30450,230,107735,317931,130224,88559,98121,43105,176611,65678,0,31879,42130,3302,1182,896,23023,829,170,171,1
4,41821,32661,245,112338,332595,135907,94358,98168,45490,188478,70492,4,33415,44012,3417,1188,896,23320,829,189,203,1
89,40122,30937,231,107578,316693,129355,88984,98075,42585,177600,66292,0,31804,41841,3238,1163,896,23062,791,161,157,1
204,40311,30929,233,108669,320926,131715,89770,98100,43673,179394,66732,0,31910,42177,3281,1184,896,23243,808,172,176,1
20,42066,32592,247,113451,334480,137320,95152,98173,45897,189584,70580,3,33614,44286,3402,1190,896,23270,766,166,221,0
33,40475,31286,234,108643,320770,131194,90167,98092,43112,180183,67060,0,32299,42642,3262,1242,896,23344,812,164,215,1
7,40933,31530,237,109963,324317,132711,91298,98142,44337,182361,68021,0,32638,42925,3296,1134,896,23346,826,188,235,3
269,39294,29712,224,105680,311416,127529,86301,98057,41795,171831,63981,0,30793,40821,3263,1217,896,23217,816,153,163,1
159,39836,30398,229,107122,316546,129641,88201,98075,43192,175934,65437,3,31668,41825,3251,1144,896,23172,812,142,154,1
96,40371,30831,234,109048,321820,132279,90156,98149,43663,179928,66842,0,32201,42538,3313,1174,896,23276,769,146,169,2
17,39445,29889,226,106383,314369,128811,87078,98089,42590,173836,64614,0,31012,40833,3123,1173,896,23129,758,159,219,1
237,39732,30116,227,106887,315791,129234,87473,98103,42789,174728,64875,0,31385,41268,3276,1151,896,23320,847,179,175,0
344,43596,34562,257,116990,344586,140587,99042,98182,47670,197864,74019,0,35555,46672,3477,1178,896,23198,841,174,204,1
293,43423,34401,258,116787,344787,141366,99416,98201,47795,198508,73972,3,35316,46460,3469,1193,896,23252,798,161,155,3
1,42371,33095,248,113689,336763,137515,95555,98181,46540,190622,70841,1,34290,45160,3422,1177,896,23355,826,170,167,1
314,41629,32188,243,111651,329614,134943,93583,98127,45033,186638,69430,0,33233,43871,3442,1208,896,23249,835,167,178,2
124,41003,31543,239,110745,327116,134400,92071,98113,44676,183611,68266,4,32606,42973,3277,1168,896,23213,771,150,193,1
67,43259,33773,256,116558,344126,141464,98622,98200,47924,196450,72985,4,35028,46121,3374,1164,896,23277,857,185,243,2
30,42800,33683,253,115288,340120,139467,97484,98182,46871,194880,72745,14,34717,45690,3428,1188,896,23114,853,181,158,1
249,42416,33261,249,114006,335754,137291,95948,98170,46280,191266,71503,0,34151,45072,3506,1175,896,23228,785,150,166,1
203,39943,30464,229,107481,316540,129660,88220,98104,42912,176129,65715,1,31640,41651,3305,1118,896,23356,793,157,156,0
38,40684,31245,236,109380,322912,132020,90968,98100,43929,181756,67636,2,32440,42866,3316,1191,896,23181,806,151,153,1
164,41293,31950,241,111073,328047,134324,92854,98139,44702,185248,68798,2,33202,43889,3298,1183,896,23259,788,148,119,0
45,41370,32112,241,111040,327818,134028,92826,98134,44697,185444,69312,0,33099,43686,3363,1160,896,23192,802,183,202,1
1,41631,32480,243,111652,329165,134501,93621,98135,44695,186627,69561,3,33423,44102,3462,1197,896,23346,812,172,168,0
14,39092,29262,222,105096,311008,127301,85538,98044,42196,170278,63338,4,30598,40366,3182,1142,896,23466,874,175,192,2
58,43854,34666,260,117818,347159,142039,100176,98193,48296,200223,74676,5,35940,47510,3529,1168,896,23227,750,164,243,2
158,40558,31193,234,109074,321559,131672,90163,98114,43614,180188,67122,1,32092,42424,3170,1193,896,23152,835,145,118,0
19,40761,31273,236,109750,323644,132431,90941,98103,44175,181202,67512,0,32403,42804,3242,1175,896,23105,784,159,172,2
73,39687,30142,227,106498,313814,128294,87452,98083,42331,174739,64850,1,31135,41083,3270,1115,896,23195,789,149,193,2
137,40341,30856,234,108470,320172,131148,90158,98104,43395,179928,66757,1,32119,42328,3275,1166,896,23344,845,173,181,1
194,41586,32105,243,111786,329789,134851,93622,98135,45049,186596,69527,2,33167,43764,3429,1174,896,23252,862,187,260,0
26,40973,31509,237,110531,325401,133614,91314,98113,44349,182518,67990,3,32616,43078,3284,1141,896,23381,821,169,175,0
124,40659,31086,234,108924,321728,131147,90138,98117,43786,180169,66961,0,32287,42644,3285,1168,896,23588,775,139,104,2
163,40063,30486,229,107446,316723,129301,88211,98084,42947,175857,65523,8,31623,41713,3186,1171,896,23269,837,159,135,0
191,39966,30322,229,107427,317786,130311,88217,98100,43427,176293,65576,13,31502,41628,3262,1156,896,23440,801,159,177,3
110,40602,31136,235,109357,322496,132001,90566,98104,43797,180438,67293,2,32063,42195,3181,1125,896,23207,804,160,169,0
133,39479,30133,226,106368,313347,128293,87057,98073,42132,173341,64631,1,31004,40798,3120,1164,896,23139,775,158,147,1
65,39709,30168,228,106737,315190,128853,87853,98091,42687,175356,65184,0,31202,41260,3231,1139,896,23249,858,188,167,1
71,39490,30233,226,106023,312557,127690,87069,98099,41815,173911,64841,1,30902,40813,3249,1212,896,23145,801,162,180,1
242,39840,30485,230,107373,318277,130617,88639,98132,43326,176949,65671,1,31598,41702,3208,1176,896,23291,774,172,154,0
82,39967,30606,230,107605,317606,130158,88627,98093,43163,176992,65814,0,31579,41613,3182,1184,896,23298,832,165,181,1
120,40902,31499,237,110189,325517,133523,91302,98130,44550,182463,67864,5,32723,43152,3296,1186,896,23351,795,152,182,0
54,42889,33686,254,115475,340795,139591,97855,98158,47276,195078,72677,0,34666,45735,3386,1157,896,23267,819,171,149,0
24,39119,29453,222,105038,309807,126876,85536,98058,41547,170617,63485,3,30480,40124,3129,1160,896,23236,797,149,170,2
118,41197,31760,240,110773,327135,133687,92481,98112,44637,184452,68488,2,32984,43498,3366,1162,896,23239,807,167,216,1
40,39587,30007,226,106290,313273,128212,87055,98061,42038,173624,64752,5,31006,40862,3151,1178,896,23066,780,151,161,0
116,38845,29352,221,104747,309896,127174,85119,98058,41890,169862,63085,0,30396,40045,3190,1169,896,23268,859,184,169,0
120,40512,30949,233,108657,321089,131315,89769,98113,43945,178788,66433,1,31975,42259,3270,1152,896,23254,813,170,202,0
21,42110,32951,247,113384,334265,136787,95157,98165,45723,189682,70936,8,34105,44824,3358,1168,896,23238,845,176,206,3
47,41821,32292,245,112673,332594,136429,94409,98150,45443,188068,69841,0,33603,44505,3427,1191,896,23212,768,148,143,3
64,41440,32101,241,111589,329800,135252,92831,98146,45256,185366,69103,0,33122,43745,3369,1201,896,23349,761,143,143,0
115,41013,31457,238,110420,325750,133587,91720,98147,44339,183322,68058,0,32742,43196,3392,1225,896,23119,824,156,213,1
154,42022,32512,246,113196,334055,136854,94806,98156,46026,188929,70033,13,33643,44461,3387,1171,896,23199,835,144,141,3
3,40001,30494,230,107512,317993,130012,88632,98119,43119,177049,65885,0,31477,41468,3307,1149,896,23324,761,147,166,0
97,41100,31862,239,110988,327097,134355,92080,98139,44549,183798,68288,1,32832,43280,3385,1190,896,23223,828,177,177,0
510,41580,32067,242,112013,330712,135262,93216,98130,45663,185607,68769,0,33072,43726,3334,1212,896,23228,798,175,208,1
29,41534,32071,241,111587,329644,134695,92868,98138,45267,185605,68880,0,33136,43805,3318,1154,896,23261,840,174,183,0
312,40662,31312,235,109446,321860,131538,90556,98107,43442,180579,67268,0,32284,42621,3236,1138,896,23419,797,151,147,0
12,40860,31487,236,109773,323600,132341,90959,98095,44180,181113,67428,1,32522,42880,3219,1209,896,23254,801,151,138,1
55,40822,31261,236,109678,324224,132699,90932,98103,44355,181467,67603,14,32595,42900,3379,1155,896,23221,796,152,160,0
281,41786,32527,244,112230,331043,135166,93981,98145,45442,187834,69885,0,33621,44296,3281,1166,896,23279,849,166,148,1
33,40290,30583,232,108276,319533,130712,89370,98092,43233,178025,66211,8,31803,41939,3220,1192,896,23097,763,150,160,2
107,39485,29747,225,106019,313174,128052,86654,98077,42350,172614,64093,1,30832,40746,3037,1146,896,23169,807,179,195,2
151,40304,30992,232,108337,319338,130562,89387,98121,43522,178594,66710,11,31982,42134,3164,1131,896,23177,804,161,166,1
45,40354,31010,233,108383,319399,130721,89766,98137,42824,178814,66447,0,31847,42076,3223,1174,896,23321,832,164,191,1
98,39354,29841,225,105872,312160,127724,86675,98067,41925,172655,64309,0,30860,40616,3127,1139,896,23373,827,167,92,0
48,40495,30874,234,108859,321216,131191,90167,98090,43617,180095,66825,0,32098,42300,3269,1178,896,23144,828,170,204,1
41,40466,30928,233,108742,320488,131113,89795,98176,43548,179444,66655,2,32141,42212,3154,1170,896,23076,786,138,159,1
63,41996,32658,247,113033,333766,136735,95143,98148,45716,189610,70510,0,33727,44414,3323,1179,896,23287,827,181,233,0
4,42232,32734,247,113761,335469,137555,95160,98157,46029,189896,70475,1,33928,44736,3409,1138,896,23284,809,160,189,1
36,41643,32396,243,111674,329018,134381,93641,98151,44553,186736,69499,0,33409,44003,3398,1170,896,23091,808,142,185,1
250,39703,30266,228,106761,315373,129227,87836,98105,42704,175570,65228,1,31445,41544,3287,1156,896,23178,833,176,245,3
266,41822,32769,244,112218,330400,134754,94010,98150,45211,187617,69982,1,33555,44183,3443,1163,896,23318,834,172,191,1
318,41526,32054,242,111855,331327,135674,93245,98156,45475,185927,69102,11,33283,43938,3279,1140,896,23143,856,165,248,5
1,41665,32279,244,112634,331990,136224,94013,98152,45594,187171,69546,0,33369,44144,3388,1178,896,23233,844,166,126,1
340,40140,30785,231,108001,318864,130442,89003,98122,43319,177897,66233,0,31910,42051,3200,1172,896,23172,845,172,170,1
243,40844,31495,237,109632,323918,132323,91324,98107,44051,181795,67463,0,32577,43011,3230,1186,896,23393,775,152,202,3
20,41868,32501,245,112775,332728,136372,94378,98161,45769,188504,70160,2,33804,44611,3359,1143,896,23427,797,167,198,6
77,44180,35082,263,118592,349815,143017,101282,98229,48186,202143,75152,1,36123,47561,3563,1218,896,23387,872,181,189,1
19,41009,31302,238,110917,327616,134696,91679,98166,45038,182661,67767,1,32614,43167,3340,1180,896,23308,847,169,186,1
98,41554,31929,242,111927,330092,135103,93215,98151,45241,185924,69066,2,33199,43539,3295,1178,896,23186,869,164,168,0
193,41354,31917,241,111148,328226,134255,92809,98121,44804,184942,68729,0,32989,43605,3442,1196,896,23242,814,152,159,0
213,40271,30820,232,108468,319442,130746,89367,98100,43244,178545,66135,1,31998,42296,3191,1171,896,23504,840,190,219,4
70,40815,31426,236,109798,323842,132667,90948,98121,44199,181231,67477,0,32378,42797,3293,1171,896,23282,796,175,166,1
130,41215,31837,238,110301,325380,132500,91677,98133,44292,182585,68169,0,32694,43133,3292,1179,896,23214,808,167,231,2
338,41511,32095,242,111960,330435,135453,93243,98160,45521,186278,69180,3,33178,44020,3284,1164,896,23197,799,153,215,1
202,40812,31286,236,109864,324644,132845,90886,98136,44123,181172,67225,0,32185,42475,3360,1220,896,23128,804,143,104,1
28,39876,30557,230,107262,316704,129528,88613,98099,42911,176756,65957,1,31538,41503,3314,1210,896,23206,812,155,220,1
327,40809,31172,236,109657,323917,132376,90935,98125,44261,181138,67362,2,32215,42399,3268,1141,896,23362,849,157,135,1
92,41213,31866,239,110628,325966,132893,92089,98169,44569,183342,68508,0,32719,43124,3300,1182,896,23150,756,169,202,0
14,42721,33445,251,115015,339269,138988,96738,98190,47026,192639,71718,2,34412,45547,3492,1161,896,23247,797,135,116,0
56,41562,32097,242,111684,329249,134592,93266,98138,44921,186005,69117,2,33182,43813,3324,1190,896,23201,816,157,243,3
283,42065,32497,247,113039,333893,136675,95125,98129,45996,189612,70386,2,33708,44542,3419,1202,896,23099,828,158,112,1
118,41770,32456,245,112288,331519,135598,94374,98145,45155,187902,69957,5,33464,44157,3374,1189,896,23161,841,161,141,2
18,42352,33167,249,113794,335417,137135,95903,98179,45806,191485,71341,0,34064,44992,3446,1181,896,23051,848,159,137,2
1,41071,31549,240,110885,327106,134472,92478,98145,44358,184229,68421,2,32833,43300,3279,1144,896,23574,853,156,141,0
29,40326,30889,232,108724,320181,131185,89433,98124,43627,178455,66289,0,31937,42138,3232,1195,896,23126,765,159,184,0
36,40522,31034,234,109252,322002,132174,90159,98101,43760,180182,66957,0,32232,42698,3319,1172,896,23168,799,172,165,1
82,41505,32197,242,111298,328956,134385,93269,98103,44741,185939,69274,0,33032,43607,3298,1173,896,23279,821,165,240,4
32,42006,32750,246,112899,332761,136068,94756,98194,45089,188728,70458,3,33810,44548,3320,1162,896,23005,853,163,135,1
168,42575,33184,251,114506,338772,138540,96700,98197,46890,192946,71907,2,34627,45833,3440,1151,896,23396,801,160,197,1
98,40112,30631,230,107919,318585,130345,88627,98111,43300,176895,65816,0,31527,41541,3172,1147,896,23093,814,151,197,2
45,41837,32488,244,112366,332067,135925,94030,98175,45846,187547,69810,1,33651,44432,3322,1161,896,23119,792,176,162,3
276,42039,32734,246,113120,332710,136335,94762,98195,45338,189298,70628,3,33825,44418,3397,1155,896,23448,824,162,199,1
89,41805,32457,246,112610,332818,136483,94790,98152,45440,189506,70231,0,33920,44687,3318,1170,896,23401,795,155,197,0
42,41026,31507,238,110547,325660,133628,91666,98074,44333,182520,67913,0,32681,43130,3320,1220,896,23032,790,150,167,1
165,43163,33828,255,116350,343152,140641,98234,98196,47154,196039,72782,0,35169,46305,3479,1207,896,23405,852,170,134,1
427,40195,30797,231,107981,318172,130185,88989,98119,43147,177513,66244,14,31683,41935,3235,1187,896,23313,813,138,177,3
95,42454,33280,249,113953,335921,137203,95936,98187,46395,191437,71180,2,34238,45174,3436,1185,896,23268,803,160,204,1
4,39800,30318,229,106726,314718,128503,88265,98081,42041,175844,65420,0,31367,41409,3217,1156,896,23391,781,160,145,0
30,40238,30849,233,108382,318875,130303,89767,98129,42896,178993,66414,2,31987,42270,3227,1166,896,23296,785,141,178,3
39,41339,31820,241,111210,328764,134592,92866,98129,45165,185389,68770,0,33202,43868,3407,1160,896,23150,831,168,197,0
151,39971,30497,230,107572,317547,129884,88591,98102,42843,176531,65621,1,31733,41986,3226,1148,896,23105,792,168,143,2
2,41512,31958,241,111714,330075,135122,92889,98170,45595,185105,68874,4,33167,43799,3328,1178,896,23241,843,180,209,3
40,41002,31603,238,110283,325618,133045,91700,98132,44093,183207,67869,1,32418,42759,3176,1201,896,23391,812,173,215,3
1,41609,32098,244,112009,331102,135538,93984,98164,45086,187374,69574,0,33332,43950,3379,1225,896,23391,847,168,159,2
163,39465,30002,225,106006,312520,127477,86667,98063,42051,172579,64371,0,31071,40896,3165,1165,896,23257,811,161,162,1
41,40990,31529,238,110479,325546,133353,91691,98135,44216,182944,67769,0,32442,42826,3285,1213,896,23073,772,151,173,3
213,42969,33673,254,115400,341311,139630,97832,98164,47108,195544,72443,5,34753,45927,3412,1146,896,23282,832,187,202,3
250,39899,30484,229,107504,316976,129866,88235,98081,42751,176182,65476,5,31461,41533,3263,1208,896,23215,774,177,175,2
15,42345,33004,247,113822,336229,137353,95201,98175,46063,189703,70906,1,33747,44595,3342,1150,896,23204,824,149,148,1
237,40695,31165,236,110011,324708,133391,90929,98158,44296,181352,67438,0,32626,42916,3277,1202,896,23282,798,164,219,2
144,41320,31932,241,111071,327802,134399,92889,98109,44407,185012,68832,0,33045,43501,3441,1183,896,23233,815,145,132,2
286,40829,31290,236,109674,324379,132636,90925,98137,44274,181366,67557,4,32337,42577,3242,1164,896,23413,818,168,207,0
27,40187,30865,232,108102,318805,130641,89371,98076,43136,178616,66375,1,31844,42071,3190,1189,896,23185,812,175,164,2
408,40351,30853,233,108993,321704,131768,89780,98101,43966,179199,66672,0,31988,42139,3341,1175,896,23296,758,146,188,0
55,41701,32402,244,112249,331297,135792,94026,98169,45356,187361,69753,1,33503,44200,3354,1184,896,23140,809,165,128,0
102,38767,29251,220,104289,307974,126035,84716,98089,41328,169041,63174,1,30308,39940,3190,1175,896,23336,805,168,172,0
687,41656,32332,243,111914,329943,135148,93621,98170,45076,186534,69529,1,33202,43702,3345,1202,896,23264,790,163,213,1
467,43348,33815,256,116672,344268,140963,98668,98190,47542,196745,73100,13,34909,45945,3421,1179,896,23290,807,155,206,0
79,39727,30059,227,107249,316391,129714,87488,98094,42871,174139,64534,0,31144,41331,3230,1186,896,23391,824,180,241,3
35,40307,30720,232,108418,320157,131108,89353,98102,43672,178552,66401,3,31836,42132,3212,1185,896,23109,770,157,157,0
14,41036,31487,238,110432,326708,133812,91691,98139,44630,183208,68104,0,32665,43059,3325,1156,896,23142,834,157,168,0
141,43025,34127,254,115515,340926,139499,97840,98191,46798,195560,73139,1,35058,46079,3492,1188,896,23329,834,148,160,1
128,37890,28256,214,102056,301632,123483,82432,98006,40211,164241,61137,9,29202,38579,2992,1125,896,23141,819,168,180,2
54,43291,33981,255,116675,343855,140903,98242,98161,47890,196026,72729,1,34854,46126,3462,1186,896,23334,829,166,212,3
700,40211,30625,232,108232,319688,130992,89371,98103,43320,178007,66201,0,31859,42017,3207,1207,896,23425,867,188,187,3
416,40268,30799,232,108171,319821,130870,89372,98126,43609,177946,66127,0,31928,42124,3157,1174,896,23242,815,139,169,1
10,42155,32836,247,113196,334209,136726,95175,98165,45725,190057,70744,3,33922,44698,3238,1200,896,23076,805,169,223,3
215,41697,32311,243,112075,330596,135381,93623,98149,45419,186935,69485,3,33254,43823,3371,1168,896,23361,777,166,162,2
243,38962,29424,223,104918,310523,127396,85935,98046,41680,171429,63520,0,30559,40286,3207,1197,896,23133,824,147,118,0
5,42273,32969,247,113488,334927,136870,95154,98171,46322,190008,70769,3,33930,44698,3378,1200,896,23416,839,160,206,2
175,39591,30200,226,106521,314730,128908,87044,98095,42565,173508,64770,0,31057,40918,3264,1157,896,23213,879,173,205,2
151,43332,34326,257,116455,343513,140454,98983,98151,47323,197391,73727,1,35432,46573,3485,1167,896,23283,818,170,203,1
85,42164,32932,248,113602,335350,137316,95585,98125,46251,190387,70665,0,33929,44876,3529,1198,896,23204,782,163,141,1
55,40786,31358,236,109572,322849,131903,90909,98111,43753,181022,67381,0,32380,42542,3247,1204,896,23126,800,164,195,1
154,40743,31196,236,109451,323253,132208,90924,98112,44032,181345,67333,8,32265,42568,3334,1202,896,23311,817,165,210,2
78,42018,32438,246,113059,333831,136758,94771,98166,45900,189082,70119,0,33867,44879,3449,1189,896,23263,867,183,197,0
241,41804,32562,245,112416,332313,136005,94388,98144,45477,188254,70184,0,33743,44388,3329,1148,896,23013,760,136,195,0
226,40347,30925,233,108716,320828,131354,89748,98103,43415,179096,66610,2,31870,42166,3302,1182,896,23035,769,149,176,1
66,43643,34465,260,117511,346436,142169,100177,98201,47764,199917,74206,0,35625,47083,3521,1198,896,23262,829,163,173,2
114,41106,31607,239,110598,326629,133612,92075,98127,44394,183611,68084,0,32701,43353,3397,1184,896,23405,890,205,219,5
127,39974,30537,229,107296,316101,129102,88236,98090,42740,175874,65584,1,31330,41258,3264,1154,896,23162,818,185,223,3
50,41574,32154,242,111918,330251,135258,93227,98126,45348,186075,69320,0,33306,43920,3344,1172,896,23331,800,153,167,3
175,43540,34407,257,117029,344615,140983,99074,98204,47658,197553,73647,3,35343,46597,3591,1169,896,23437,816,168,202,1
12,40860,31328,237,110021,324437,133005,91328,98157,44261,182283,67849,3,32659,42988,3263,1161,896,23143,778,169,192,3
99,41686,32249,244,112060,330880,135596,93994,98130,45305,187261,69566,0,33304,43864,3409,1187,896,23100,821,157,171,1
146,39948,30470,230,107653,317981,130368,88612,98113,42670,176694,65468,1,31578,41706,3232,1144,896,23250,827,162,164,4
299,42077,32838,246,113041,333298,136018,94793,98164,45810,189486,70584,14,33808,44526,3432,1160,896,23307,812,158,173,3
85,40478,30925,234,109131,321864,131949,90132,98101,44008,179786,66768,0,32112,42345,3339,1145,896,23382,780,163,166,2
161,40924,31391,237,109966,325245,133063,91291,98115,44640,182385,67815,1,32760,43296,3328,1152,896,23156,801,174,170,0
93,40900,31352,238,110031,325076,133142,91703,98136,44154,182791,67839,0,32461,42903,3273,1152,896,23206,767,167,201,1
2,40336,30756,232,108624,320185,131100,89406,98111,43678,178099,66263,0,31898,42030,3218,1191,896,23391,823,163,138,1
26,42402,33221,249,114027,336871,137910,95926,98186,46376,191240,70999,3,34227,45155,3453,1179,896,23156,784,143,180,2
76,41553,32081,244,112016,330107,135566,94015,98141,44898,187218,69281,0,33383,44208,3337,1154,896,23166,803,162,206,1
65,39895,30561,230,107124,316127,129346,88621,98085,42427,176967,65876,0,31698,41920,3285,1146,896,23303,808,153,198,1
302,41019,31372,237,110367,325434,133352,91337,98139,44483,181908,67794,1,32372,42646,3210,1157,896,23285,794,155,157,0
99,42121,32747,246,113341,333856,136755,94755,98189,46084,188983,70473,0,33895,44712,3463,1146,896,23249,836,156,154,2
209,38862,29146,221,104896,309525,126863,85123,98042,41888,169935,62958,3,30227,39905,3178,1177,896,23024,833,164,159,0
45,40286,30741,232,108166,318405,130226,89351,98098,43089,178162,66200,2,32078,42294,3160,1151,896,23278,793,161,168,0
138,40954,31434,238,110436,326377,134084,91733,98140,44495,183246,67964,1,32555,43003,3245,1183,896,23172,859,183,209,1
37,41240,31865,240,111002,328146,134457,92469,98123,44876,184713,68463,4,33040,43600,3324,1191,896,23277,791,161,185,2
385,40492,30930,234,109275,322367,132407,90154,98123,43823,180082,66852,2,32075,42495,3279,1182,896,23274,759,150,152,1
359,39910,30346,230,107392,316851,129598,88600,98062,42608,177100,65668,0,31848,41965,3271,1146,896,23356,793,147,141,0
49,40612,31364,235,109098,321907,131766,90539,98091,43713,180806,67232,0,32625,43112,3280,1205,896,23143,810,158,194,0
154,40438,31202,233,109051,321100,131404,89727,98115,43873,179210,66903,0,32260,42468,3168,1144,896,23200,827,175,201,0
132,39670,30231,228,106779,314715,128728,87848,98104,42356,175226,65068,0,31262,41079,3162,1152,896,23297,823,170,222,2
171,41644,32321,244,112238,330956,135815,94013,98172,45545,187191,69806,0,33482,44064,3341,1143,896,23460,832,183,213,1
181,40196,30724,231,108168,319215,130573,88977,98059,43525,177307,65917,5,31508,41533,3282,1184,896,23485,848,149,126,4
169,41355,31706,240,111510,328450,134721,92465,98141,44767,184190,68456,5,32961,43593,3360,1183,896,23405,847,187,221,2
46,40723,31166,235,109119,322148,131596,90562,98072,43933,180529,66969,1,32263,42565,3324,1198,896,23272,792,169,145,1
189,40760,31308,237,109775,324160,132819,91314,98129,44412,182132,67900,0,32675,43055,3254,1170,896,23007,828,170,131,3
264,41268,32090,240,111051,327154,134061,92472,98140,44507,184534,68654,0,33049,43582,3370,1220,896,23148,811,165,175,0
129,39546,29940,227,106972,316431,130163,87445,98089,43094,174301,64730,1,31256,41155,3270,1171,896,23182,827,163,162,4
18,38755,29024,221,104649,308680,126687,85135,98056,41504,169780,62983,1,30290,40015,3137,1193,896,23042,785,169,204,1
20,41674,32368,243,112088,330532,135292,93583,98153,45237,186848,69329,0,33370,44031,3438,1178,896,22978,822,160,223,1
60,41605,32248,243,112089,330603,135630,93622,98117,45501,186851,69480,0,33473,44154,3335,1202,896,23285,767,136,163,2
163,41103,31615,238,110595,325546,133425,91694,98172,44406,183068,68050,2,32937,43458,3326,1177,896,23343,837,152,156,1
89,39842,30367,228,107115,315524,129007,87847,98081,42721,175025,65352,2,31347,41329,3221,1131,896,23241,807,173,151,0
1,41232,31868,240,110971,328288,134410,92485,98142,44942,184550,68678,1,32990,43510,3358,1145,896,23163,814,177,219,0
225,39182,29696,224,105061,310637,126991,86286,98058,41810,171969,64052,0,30524,40407,3190,1191,896,23291,835,166,127,0
42,42246,33024,248,113733,335282,136974,95552,98184,46047,190843,71195,2,34026,44928,3470,1198,896,23108,800,180,180,3
30,40329,30951,232,108216,319446,130426,89414,98116,43145,178737,66606,2,31967,42267,3271,1188,896,23436,815,166,196,2
77,40282,30844,231,107880,318432,129726,88962,98101,42865,177589,65954,1,31673,41695,3226,1161,896,23114,818,160,209,0
36,42055,32768,245,113014,333896,136504,94391,98179,45904,188645,70471,1,33593,44276,3279,1179,896,23129,756,149,164,2
35,39857,30294,229,107019,316127,129155,88201,98057,42745,176036,65429,0,31375,41547,3249,1132,896,23147,786,173,188,0
108,39627,30289,227,106466,313873,128557,87460,98114,42161,174733,65286,2,31317,41301,3212,1190,896,23218,781,156,169,0
190,40132,30378,231,108117,319194,130718,88984,98093,43598,177141,65604,1,31582,41746,3314,1190,896,23152,827,161,205,3
19,39694,30324,228,106741,314793,128865,87805,98086,42500,175456,65267,0,31298,41321,3187,1169,896,23220,809,140,175,1
96,41433,32301,241,111094,327990,133777,92864,98155,44622,185593,68895,1,33368,43961,3362,1153,896,23496,820,159,206,1
393,40531,31074,234,109383,321524,131903,90117,98117,43500,180029,66891,0,32147,42484,3284,1204,896,23158,824,169,182,1
179,39487,30055,226,106075,312907,128133,87059,98058,42031,173798,64659,1,31209,41189,3160,1169,896,23239,850,181,228,7
235,38943,29567,223,104758,309263,126574,85870,98056,41362,171645,63822,0,30667,40427,3142,1174,896,23144,826,148,162,1
36,40662,31200,235,109228,321848,131648,90502,98112,43633,180654,67191,1,32398,42770,3295,1180,896,23235,817,148,142,0
121,39735,30046,228,106938,316252,129654,87841,98097,42793,175045,65123,5,31231,41008,3259,1139,896,23122,791,158,222,1
147,41875,32241,244,112257,330869,134867,93985,98129,45410,187586,69651,1,33552,44240,3424,1208,896,23213,797,165,177,2
65,41626,32108,245,112439,331621,136181,94392,98165,45652,188324,69946,0,33321,44059,3316,1170,896,23206,773,149,175,1
32,39754,30373,229,106920,315228,129044,88209,98075,42338,176291,65545,0,31266,41274,3345,1186,896,23389,826,161,152,3
31,41136,31871,240,110769,327582,134277,92465,98143,44463,184601,68652,4,33012,43536,3442,1154,896,23432,810,160,190,0
6,40391,30908,234,108852,321178,131672,90159,98098,43585,179950,67015,3,32191,42446,3311,1131,896,23275,765,163,153,0
18,41338,31867,241,111303,327345,134005,92892,98118,44587,185226,68809,1,33078,43616,3350,1172,896,23258,771,155,141,4
1,41502,32353,243,111708,330155,135530,93645,98164,44785,187018,69612,0,33625,44262,3364,1181,896,23226,833,161,181,1
119,42181,33064,248,113506,335415,137418,95570,98154,45933,190538,71025,0,34046,44805,3262,1211,896,23323,806,163,205,5
74,41767,32377,244,112118,330245,134708,93976,98153,45123,187606,69897,2,33291,43912,3335,1165,896,23165,810,158,150,2
13,40954,31622,238,109779,324088,132141,91652,98138,44056,182812,67871,1,32489,43028,3288,1185,896,23311,795,150,211,4
28,42142,32862,247,112946,332449,135619,95175,98174,45407,189861,70681,23,34230,45251,3400,1141,896,23231,817,165,237,3
20,41667,32161,243,111930,331505,135788,93606,98188,45440,186658,69359,4,33495,44180,3374,1200,896,23081,816,175,216,2
94,42321,32697,248,113994,336992,138243,95545,98161,46434,190505,70948,2,33960,44820,3411,1180,896,23305,816,169,201,1
306,41859,32720,245,112602,332203,135910,94379,98144,45397,188576,70146,2,33361,44001,3396,1167,896,23266,838,168,221,1
178,40456,30811,234,108930,321520,131573,90134,98126,43577,179839,66717,2,32116,42245,3261,1144,896,23078,820,177,147,1
24,40744,31203,236,109473,323252,131960,90940,98133,43654,181530,67664,4,32509,42978,3328,1165,896,23188,802,149,123,0
66,45963,37012,277,123390,364808,149349,106697,98239,51064,212919,79421,0,38003,49920,3612,1200,896,23164,827,167,177,1
39,40998,31474,237,110310,326030,133742,91309,98155,44478,182121,67711,0,32493,43037,3353,1201,896,23187,791,170,163,1
53,40356,30926,232,108497,319945,130795,89353,98083,43495,177902,66440,0,31628,41729,3236,1181,896,23188,847,164,159,2
275,42384,33335,249,113979,335727,137394,95892,98187,45979,191485,71467,1,34476,45327,3442,1189,896,23339,812,165,164,1
117,40408,30836,232,108705,320258,130918,89408,98118,43517,177976,66356,1,31960,42006,3351,1178,896,23442,823,177,210,2
80,41991,32656,246,112950,333437,136573,94774,98154,45621,189400,70632,2,34168,44822,3434,1160,896,23258,857,186,179,1
57,41012,31605,238,110176,324683,132766,91671,98155,44111,183039,68085,0,32656,43139,3280,1159,896,23181,794,146,197,1
16,42807,33556,253,115160,339939,138995,97462,98171,46921,194164,72326,0,34659,45648,3459,1162,896,23508,784,139,147,0
13,41290,31973,240,111083,327656,134156,92447,98140,44973,184523,68899,0,33068,43742,3253,1144,896,23193,826,179,195,1
69,41263,31620,239,110934,327684,134016,92076,98169,44773,183462,68258,1,32627,43235,3268,1166,896,23309,911,190,182,1
32,40338,30916,234,108722,321226,131664,90164,98133,43278,179998,66960,0,31900,42022,3216,1187,896,23221,816,170,204,1
321,39774,30252,229,106941,315559,129255,88229,98103,42308,176074,65357,1,31353,41511,3199,1174,896,23321,852,188,184,2
44,40502,30989,234,109239,322126,132044,90172,98096,43617,179681,66987,4,31981,42261,3234,1202,896,23346,834,177,223,1
117,40370,30933,233,108604,320921,131531,89733,98131,43717,179302,66745,0,31846,42062,3362,1146,896,23246,828,180,127,0
95,40291,30706,233,108354,319729,130707,89797,98103,43355,178816,66488,0,31671,41823,3256,1194,896,23263,789,154,130,0
26,42033,32632,247,113255,334373,137306,95185,98180,45684,189878,70646,1,33789,44609,3336,1174,896,23227,850,175,197,1
37,41435,31880,242,111516,328714,134471,93239,98145,44989,186051,68980,0,33095,43563,3316,1130,896,23287,754,159,230,1
7,41589,32235,242,111791,329760,135087,93229,98147,45028,186025,69390,3,33007,43463,3403,1149,896,23429,788,171,159,2
249,41117,31768,240,110479,326604,133710,92485,98113,44418,184740,68608,0,33052,43602,3437,1222,896,23216,780,163,194,1
60,40676,31375,235,108785,321583,130875,90532,98132,43626,180594,67244,1,32271,42665,3382,1181,896,23240,790,153,186,1
1,41661,32441,244,111585,329491,134242,94010,98141,44664,187781,69857,12,33282,43912,3322,1196,896,23237,845,169,182,2
116,39438,29856,225,106144,313508,128418,86662,98109,42688,172774,64284,0,30890,40681,3077,1202,896,23218,819,155,137,4
2,41223,31734,239,110897,326706,133636,92076,98134,44604,183893,68432,1,32957,43525,3274,1185,896,23259,847,176,192,2
28,41297,31836,240,111128,328121,134274,92460,98146,44778,184609,68805,2,33048,43750,3332,1170,896,23069,828,159,128,1
52,39454,30004,225,106032,312512,127618,86702,98047,42211,173204,64495,1,31033,40808,3208,1192,896,23014,814,163,112,2
24,41824,32392,244,112855,333272,136717,94027,98173,45767,187477,69664,1,33670,44476,3484,1153,896,23272,815,180,200,1
108,39665,29926,227,106769,315495,129226,87475,98104,42412,174334,64836,1,31158,41084,3201,1164,896,23304,775,174,179,2
95,42584,33626,251,114537,338205,138573,96710,98180,46232,193224,72173,0,34305,45318,3481,1181,896,23185,776,158,196,3
509,40254,30762,231,108504,319859,131021,88999,98069,43480,177805,66221,1,31679,41818,3269,1163,896,23241,819,163,173,1
130,42668,33324,250,114582,338209,138482,96312,98160,46759,192079,71749,5,34202,45075,3505,1204,896,23221,847,174,210,0
4,41243,31917,239,110638,325157,132429,92056,98105,44250,183355,68384,1,32679,43122,3407,1191,896,23295,832,205,294,2
211,40301,30904,232,108324,319791,130877,89353,98096,43741,178361,66808,2,32070,42261,3234,1179,896,23220,817,170,176,2
211,41152,31694,240,110981,327728,134393,92480,98136,44633,184515,68651,0,32900,43317,3258,1229,896,23238,802,154,196,0
62,41288,32248,240,110930,327339,133962,92445,98125,44617,184763,68915,3,32769,43197,3227,1179,896,23225,798,174,217,0
145,41359,31859,241,111431,328288,134457,92843,98155,44772,185282,68814,1,32984,43661,3365,1152,896,23160,769,166,222,4
177,42098,33075,246,112828,331737,135498,94821,98152,45185,189261,70634,1,33904,44564,3367,1154,896,23139,796,167,191,2
8,42092,32827,247,113274,333919,136844,95151,98130,46045,189568,70644,0,33732,44549,3350,1158,896,23230,783,164,205,2
95,41700,32146,243,112037,331022,135393,93611,98154,45491,186987,69398,0,33406,44048,3421,1177,896,23261,830,178,162,1
325,40800,31264,235,109466,322907,132154,90572,98130,44012,180595,67311,1,32399,42870,3426,1179,896,23373,849,178,236,4
199,40814,31567,236,109623,322878,132029,90928,98113,43776,181013,67779,0,32533,42731,3408,1157,896,23246,837,174,205,0
75,40508,30947,233,108976,320952,131601,89766,98117,43552,178986,66647,7,31844,42017,3173,1196,896,23232,782,177,149,0
136,40972,31571,238,110317,325833,133765,91692,98133,44469,182889,68054,1,32842,43357,3256,1138,896,23205,808,161,174,1
84,41860,32581,245,112841,332384,136263,94359,98119,45783,188152,69951,1,33570,44270,3407,1164,896,23303,783,158,238,4
182,40199,30780,232,107917,318584,130176,89416,98140,43025,178676,66388,1,31898,42152,3300,1173,896,23164,814,176,211,3
89,40794,31251,235,109472,322869,131873,90579,98115,43987,180409,67181,3,32333,42429,3293,1195,896,23306,832,150,151,0
81,39768,30520,228,106988,315888,129217,87846,98110,42721,175523,65464,0,31370,41445,3264,1214,896,23462,819,137,132,1
95,41635,31959,242,112138,331255,135538,93223,98119,45829,185860,69121,1,33093,43703,3309,1171,896,23202,842,163,248,6
104,42437,33365,250,114108,335910,137283,96325,98170,45990,192555,71911,0,34408,45316,3476,1170,896,23284,806,172,225,3
1,40238,30912,232,108019,319326,130759,89345,98097,43195,178403,66537,0,31951,42025,3211,1155,896,23368,784,136,107,0
44,42152,32550,246,113572,335068,137186,94755,98173,46264,188788,70131,1,33778,44518,3445,1199,896,23116,754,147,170,4
4,39943,30449,229,107710,317525,130131,88214,98085,43224,175860,65574,0,31719,41914,3305,1142,896,23296,815,154,145,0
7,40619,31421,235,109078,321109,131105,90539,98059,43132,180383,67180,3,32342,42722,3334,1174,896,23486,821,175,201,0
232,40590,31038,234,109019,321342,131347,90178,98101,43683,179603,66672,0,32037,42199,3220,1169,896,23327,814,169,156,1
47,40362,30902,233,108844,320641,131567,89752,98094,43656,179342,66652,1,32261,42544,3248,1152,896,23091,809,178,179,1
28,42141,32679,247,113282,334735,136853,95196,98179,46499,189547,70357,2,33911,44729,3459,1156,896,23508,792,160,147,1
44,39691,30066,228,106628,314977,128775,87831,98089,42544,175063,65104,1,31195,41131,3234,1150,896,23140,779,150,149,0
153,39992,30256,230,107841,318764,130781,88603,98095,43568,176696,65501,0,31546,41653,3299,1181,896,23080,805,165,214,1
306,40549,30981,234,109213,321951,131861,90154,98131,43911,179547,66804,1,31843,42085,3103,1161,896,23100,783,176,147,2
45,40529,31063,234,109028,321552,131489,90149,98117,43789,180195,67070,0,32428,42797,3252,1203,896,23228,863,188,193,2
138,40581,30884,234,109098,322374,131819,90123,98124,43960,179544,66879,1,32288,42628,3193,1172,896,23374,766,161,212,0
7,40339,30816,232,108595,321291,131501,89430,98124,43897,178754,66512,0,31990,42256,3307,1197,896,23229,809,156,164,2
71,40419,31075,233,108712,321119,131351,89751,98107,43510,178924,66710,1,32198,42509,3314,1150,896,23317,797,154,146,3
283,40584,31112,235,109033,321905,131613,90554,98110,43483,180282,67066,5,32110,42325,3242,1206,896,23208,801,166,182,3
534,40556,30999,234,109000,322672,132172,90150,98118,44141,179898,66754,0,32279,42575,3254,1152,896,23218,844,174,175,0
260,40352,30873,233,108537,320362,131182,89751,98115,43588,178918,66502,3,32080,42306,3242,1167,896,23020,802,141,158,1
310,41183,31695,239,110928,328006,134595,92072,98123,44994,183311,68105,1,32986,43476,3248,1125,896,23377,810,164,210,0
8,41617,32033,242,111743,330402,135120,93200,98125,45383,185566,68853,0,33255,43871,3374,1184,896,23385,806,152,163,1
6,42588,33164,250,114512,337780,138149,96363,98165,46694,192011,71609,1,34429,45378,3393,1195,896,23259,817,160,195,1
12,41275,32062,241,111180,327688,134253,92851,98142,44476,185037,68830,3,32859,43251,3356,1167,896,23334,833,181,211,1
138,42604,33466,250,114606,338489,138535,96346,98190,46905,192491,71880,1,34714,45760,3470,1170,896,23214,809,171,154,0
207,41170,31812,239,111001,327480,134072,92101,98154,44645,183967,68620,5,33049,43687,3331,1164,896,23237,841,174,187,1
91,42195,33008,248,113660,335954,137833,95531,98172,46251,190944,70870,0,33944,44932,3375,1164,896,23286,794,160,178,4
327,40130,30568,231,108148,319162,130827,89013,98112,43470,177820,66043,6,32116,42321,3312,1169,896,23385,831,179,154,2
94,40722,31416,236,109631,322557,131956,90907,98075,43771,181466,67412,0,32328,42560,3297,1167,896,23300,782,133,148,0
16,41951,32716,246,112864,333120,136617,94767,98157,45703,188931,70449,0,33610,44268,3295,1205,896,23271,841,171,181,1
30,39882,30290,229,107300,316238,129644,88209,98102,42750,175626,65241,0,31548,41730,3226,1142,896,23146,798,168,162,1
99,40459,30772,233,108668,322034,131772,89770,98131,43819,179108,66404,1,32042,42400,3360,1156,896,23181,831,142,219,0
56,40819,31634,237,110034,325040,133258,91339,98144,44384,182182,67776,0,32539,42849,3334,1198,896,23399,823,164,229,5
276,40281,30849,232,108474,319326,130779,89401,98084,43355,178246,66404,4,32057,42398,3286,1162,896,23233,813,162,133,1
32,38885,29124,221,104189,307648,125254,85107,98049,41519,169644,63032,1,30253,40120,3128,1183,896,23273,803,167,144,1
145,40084,30590,231,107858,318721,130754,88985,98143,43070,177266,66021,0,31726,41776,3099,1194,896,23152,787,148,204,2
162,42753,33423,250,114905,339498,138912,96293,98190,47250,192026,71415,0,34256,45137,3487,1144,896,23106,812,152,164,0
14,40933,31426,237,110085,324912,133140,91252,98135,44285,181671,67840,0,32619,42939,3314,1180,896,23224,838,159,146,0
30,41149,31651,239,110526,326454,133389,92056,98150,44431,183522,68103,0,32713,43076,3219,1137,896,23213,836,164,179,0
63,41426,32099,241,111766,328738,134886,92870,98129,44979,185323,68817,0,32949,43445,3303,1169,896,23154,833,153,190,2
4,42120,32688,247,113220,334507,136525,95168,98166,45963,189593,70430,0,33823,44734,3328,1147,896,23248,819,156,159,2
71,43039,34164,254,115189,339271,138586,97842,98174,46394,195111,72917,0,35230,46338,3498,1155,896,23348,804,158,224,1
11,39655,30353,227,106393,313727,128055,87460,98070,42324,174743,65200,0,31314,41272,3230,1176,896,23154,820,172,224,3
607,39099,29252,223,105059,310448,127207,85893,98055,41977,170974,63452,4,30373,40153,3205,1132,896,23389,803,166,194,0
81,39888,30423,229,107003,316231,129202,88221,98115,42611,175641,65413,5,31547,41548,3227,1173,896,23309,869,176,191,1
15,40952,31535,237,110087,324016,132147,91338,98113,43938,182524,67950,4,32472,42859,3257,1145,896,23232,842,183,217,2
73,43139,33753,254,115604,341253,139401,97908,98200,47271,195228,72743,0,34872,46041,3455,1216,896,23336,759,170,189,0
29,41403,32054,241,111200,327898,134131,92890,98106,44685,185172,68936,1,32914,43346,3216,1152,896,23281,798,152,161,0
122,41105,32022,239,110304,324856,132624,92085,98126,44215,183923,68388,13,32870,43464,3333,1170,896,23415,841,159,195,0
12,42457,33144,250,114195,337128,137831,96326,98165,46744,191831,71422,0,34176,44901,3386,1182,896,23164,828,181,174,2
55,39957,30383,230,107260,316679,129365,88623,98116,42887,176670,65574,2,31477,41563,3180,1180,896,23298,782,144,169,0
86,39984,30275,230,107631,317225,129917,88600,98076,42943,176640,65674,1,31716,41825,3296,1169,896,23412,779,145,153,3
43,40711,31450,236,109436,322897,132122,90900,98107,43750,181684,67654,1,32354,42510,3339,1174,896,23337,809,159,194,1
34,41564,32226,241,111709,329512,134692,92875,98139,45056,185172,68899,0,33242,43743,3350,1173,896,23024,802,142,126,0
196,42566,33242,249,114361,336600,137456,95916,98173,46531,191544,71328,0,34210,45271,3327,1183,896,23151,843,156,155,1
4,40618,31555,235,109142,321539,131389,90529,98122,43642,180928,67634,6,32481,42768,3309,1204,896,23298,813,156,146,0
56,41857,32523,244,112258,331523,135374,94030,98134,45467,187387,69692,0,33474,44273,3355,1200,896,23438,839,159,175,0
63,39788,30397,228,107052,315287,128810,87852,98098,42494,175570,65357,0,31303,41229,3215,1165,896,23158,776,150,198,1
24,43075,33966,253,115618,340915,139386,97494,98171,47384,194597,72709,4,34760,45774,3443,1203,896,23254,811,135,129,0
4,39371,29910,226,105981,312794,128125,87074,98073,41869,173645,64491,0,30805,40804,3247,1159,896,22973,780,196,256,5
229,41336,32041,240,111172,327788,134106,92426,98124,44713,184485,68723,0,32976,43363,3303,1180,896,23114,768,155,141,1
125,41115,31604,239,110538,325818,133136,92084,98127,44404,183496,68436,2,32674,43086,3371,1160,896,23370,799,153,141,1
58,40425,31003,234,109046,321963,131911,90163,98120,43549,180011,67061,1,32378,42726,3442,1174,896,23416,825,167,170,0
30,40036,30481,231,107843,318674,130579,89020,98103,43283,177303,65777,7,31499,41441,3151,1159,896,23121,841,154,191,1
113,39125,29583,224,105086,311076,127281,86256,98095,41894,172264,64090,2,30792,40722,3148,1155,896,23302,852,171,226,1
66,40902,31196,238,110417,326577,133998,91669,98130,44815,182532,67704,0,32413,42808,3410,1143,896,23158,819,171,191,4
202,39996,30508,230,107347,317969,129823,88620,98098,42994,177060,65698,2,31714,41857,3325,1202,896,23087,835,164,159,1
101,41433,32159,243,111836,330092,135537,93634,98171,45110,186610,69473,10,33331,43848,3346,1140,896,23496,859,149,153,2
31,41351,31851,241,111264,329053,134913,92869,98128,44730,185072,68715,0,33098,43735,3382,1208,896,23403,778,167,170,1
144,40246,30754,232,108192,319088,130375,89371,98119,43354,178289,66380,0,31829,41996,3202,1145,896,23258,874,152,158,0
194,41506,32093,242,111317,328058,134176,93218,98141,44584,186183,69207,0,33109,43815,3303,1191,896,23370,795,161,190,2
3,38918,29423,221,104750,309697,126892,85131,98086,41583,169834,63247,0,30287,39877,3078,1183,896,23131,814,166,190,2
12,39747,30132,227,106544,313974,128062,87451,98074,42319,174150,64896,0,31090,40864,3199,1213,896,23164,794,155,164,1
25,41011,31673,238,110201,325548,133393,91704,98136,44419,183135,68153,4,32806,43132,3277,1158,896,23268,891,179,205,5
23,42301,33194,249,114095,337088,138065,95963,98183,46495,191224,71144,0,34324,45170,3473,1183,896,23129,841,158,124,2
196,41857,32472,244,112597,331679,135576,93997,98127,45304,187412,69672,1,33568,44281,3452,1185,896,23235,848,183,185,0
103,41007,31762,238,110373,324853,132998,91723,98137,44321,183006,68250,0,32480,42890,3328,1181,896,23375,758,155,199,0
46,39935,30402,229,107275,317246,129642,88198,98100,42839,175715,65426,1,31587,41657,3190,1147,896,23236,852,149,130,0
127,41880,32420,246,112559,333051,135931,94799,98177,45530,189120,69991,0,33761,44371,3356,1190,896,23127,796,168,234,2
461,40582,31322,234,109119,321129,131135,90157,98112,43388,179910,67047,1,32038,42263,3341,1191,896,23086,811,168,179,1
151,41037,31653,238,110140,324705,132494,91684,98101,44176,182655,68113,0,32683,43034,3393,1158,896,23280,811,173,212,3
188,40207,30803,232,107977,318362,130152,89394,98119,42728,178647,66313,0,31899,41963,3311,1143,896,23465,778,173,157,0
121,39712,29940,226,106900,315457,129082,87067,98098,42682,173506,64592,0,30875,40642,3252,1159,896,23120,800,171,193,5
68,40177,30789,232,108375,320001,131064,89358,98116,43197,178316,66395,4,31773,41942,3184,1138,896,23200,820,150,171,1
146,40452,30994,234,108933,321554,131661,90172,98114,43668,180000,67042,3,32237,42568,3178,1170,896,23088,860,178,221,3
52,41207,31837,240,110589,326582,133349,92463,98154,44554,184678,68760,1,32753,43045,3349,1186,896,23393,809,175,163,0
112,40640,31362,233,108796,321040,130823,89800,98106,43597,178931,66754,14,31970,42135,3143,1157,896,23193,815,173,186,0
133,38502,28819,218,103460,306117,125155,84000,98056,41053,167826,62417,1,29747,39347,3006,1145,896,23420,813,152,153,0
58,40026,30579,230,107630,318647,130332,88624,98129,43310,176982,65775,0,31523,41555,3228,1181,896,23408,809,145,140,2
37,40447,30803,232,108581,320340,130651,89417,98097,43651,178207,66371,0,31790,41830,3207,1177,896,23206,793,150,134,0
40,40739,31264,236,109550,323786,132692,90947,98153,44327,181222,67353,0,32360,42669,3287,1151,896,23369,799,156,169,0
12,41655,32340,243,112037,330252,135023,93602,98163,45096,186766,69536,0,33355,43981,3417,1145,896,23154,835,191,187,0
141,42067,32704,246,112931,332347,136068,94780,98147,45407,189177,70358,0,33802,44733,3397,1178,896,23369,818,176,194,3
350,41458,32201,243,111640,329795,134902,93617,98143,44894,186390,69435,10,33437,43974,3375,1176,896,23063,805,160,196,3
6,41960,32541,246,113167,333859,136847,94784,98130,45891,189115,70091,0,33572,44200,3456,1191,896,23370,817,180,183,4
33,40337,31061,232,108205,319635,130643,89346,98120,43410,178265,66521,6,31880,41977,3252,1172,896,23001,840,161,208,0
174,42986,33689,254,115695,341361,139992,97832,98174,47134,195025,72551,2,34804,46008,3557,1160,896,23191,759,157,173,2
64,41448,32166,241,111534,328585,134478,92843,98150,45064,185189,69014,3,33322,43958,3315,1157,896,23122,832,177,263,2
87,40109,30573,231,107846,318576,130017,88954,98098,43150,177524,66064,1,31706,41866,3243,1196,896,23259,774,148,165,1
288,41723,32164,243,112067,331431,135688,93628,98154,45615,186710,69507,0,33254,43968,3363,1158,896,23129,754,160,152,3
3,40507,30986,233,109151,322123,132127,89778,98125,43741,178954,66735,0,31863,42198,3419,1198,896,23137,894,186,225,4
78,44311,34945,264,119324,351613,143885,101740,98193,48786,202912,75486,3,36269,47981,3594,1188,896,23398,798,149,132,1
35,41084,31583,238,110214,324905,132619,91693,98124,44406,183029,67893,0,32672,43199,3281,1238,896,23307,822,153,132,1
277,39887,30446,229,107225,316888,129686,88234,98127,42925,176347,65561,1,31516,41608,3244,1126,896,23313,786,179,159,0
190,39153,29584,224,105404,311418,127394,86290,98076,41334,172475,64185,3,30783,40658,3256,1134,896,23273,826,134,132,1
107,41170,31780,239,110755,326114,133376,92101,98125,44466,183895,68336,4,32938,43286,3315,1124,896,23213,785,149,115,1
12,40291,30699,232,108240,320253,131090,89399,98129,43432,178507,66383,2,31780,41970,3242,1175,896,23330,803,175,217,1
217,38569,28947,220,103810,306734,125790,84758,98077,40995,169289,62802,0,30330,40169,3075,1179,896,23109,759,123,162,4
72,40226,30612,232,108377,320457,131461,89354,98128,43479,178117,66197,5,31995,42293,3312,1163,896,23409,815,165,120,0
179,39330,29605,223,105875,311961,127870,85904,98065,42561,171619,63958,1,30696,40495,3218,1166,896,23271,822,156,176,1
165,39116,29598,222,104940,309553,126500,85548,98039,41833,170319,63337,0,30340,40166,3126,1143,896,23111,814,157,198,4
234,38853,29200,221,104502,308120,125788,85129,98056,41174,169621,63107,0,30338,40007,3136,1153,896,23274,874,189,203,0
70,40956,31667,238,110379,325211,133235,91715,98130,44331,182979,68147,1,32705,42999,3259,1147,896,23369,785,162,219,4
10,42281,32944,249,114144,336618,138226,95971,98185,46562,191635,71500,5,34141,45140,3441,1216,896,23288,825,157,188,0
89,42574,33192,250,114331,337250,137969,96354,98172,46369,192321,71514,2,34211,44982,3395,1169,896,23176,768,139,208,0
163,41836,32640,246,112628,333093,136714,94765,98156,45633,189318,70057,0,33609,44330,3618,1170,896,23284,815,187,162,0
12,41231,31600,240,110966,327599,134192,92468,98121,44694,184096,68296,6,32932,43444,3347,1176,896,23193,815,167,197,0
3,42842,33836,253,114976,339200,138644,97486,98156,46384,194601,72515,0,34697,45556,3419,1153,896,23317,821,181,181,0
525,39439,29861,225,105790,312265,127462,86701,98090,42103,172961,64536,0,30993,40917,3249,1144,896,23240,767,159,181,3
116,40320,30775,232,108112,318983,130400,89361,98071,43171,177941,66303,2,31852,42164,3236,1158,896,23379,895,195,209,0
103,41501,32021,242,111958,329413,135129,93210,98146,45168,185914,69160,5,33247,43823,3338,1173,896,23368,816,168,188,0
275,42557,33253,250,114413,337167,137835,96367,98193,46399,191963,71346,0,34373,45237,3427,1210,896,23267,802,158,172,0
34,41409,31798,241,111562,329495,135166,92872,98136,45436,184893,68614,4,32920,43566,3360,1200,896,23217,825,167,250,0
34,39229,29591,224,105350,310899,127097,86301,98088,41726,172048,63911,2,30649,40447,3228,1177,896,23253,803,161,205,3
66,40865,31301,236,109674,323526,132068,90882,98134,44208,181142,67380,0,32353,42786,3303,1177,896,23351,741,126,164,4
28,40372,30848,233,108593,320493,131382,89764,98121,43340,178788,66553,1,32027,42284,3152,1181,896,23065,827,186,250,1
14,41595,32079,242,111913,330406,135309,93201,98135,45785,185618,69188,5,33139,43787,3262,1164,896,23194,798,151,130,1
194,40529,30935,234,109520,322990,132770,90123,98113,44125,179547,66982,3,32021,42300,3130,1133,896,23002,793,152,174,2
67,38484,28780,218,103479,305134,124574,83967,98074,40703,167658,62496,0,29728,39326,3069,1132,896,23252,816,151,147,0
51,41024,31455,237,110357,325523,133339,91316,98093,44810,182133,68011,2,32407,42617,3258,1144,896,23013,788,159,166,1
294,42104,32903,247,113007,333610,136087,95172,98161,45601,190117,70790,4,33945,44824,3432,1196,896,23028,839,183,220,1
144,41686,32507,243,112030,330620,135194,93645,98177,45190,186491,69534,1,33375,43881,3210,1177,896,23163,833,162,191,0
349,40394,31139,233,108208,319878,130644,89771,98138,43651,179200,66844,0,32030,42228,3245,1184,896,23223,847,186,197,1
295,42492,33231,250,114273,337002,137958,96318,98173,46194,192100,71646,1,34261,45194,3405,1203,896,23175,780,163,167,1
225,40077,30393,230,107655,318853,130464,88598,98107,43167,176653,65730,4,31528,41710,3190,1143,896,23152,761,165,187,1
29,41237,32104,242,111388,328882,134956,93244,98148,44696,185885,68980,0,33122,43773,3263,1145,896,23164,764,153,164,1
204,41107,32087,239,110119,324357,132184,92045,98141,43903,183326,68344,1,32882,43392,3411,1173,896,23352,764,153,194,1
41,39502,29897,227,106390,313820,128621,87469,98078,42072,174748,64833,7,31140,41164,3294,1162,896,23350,799,158,171,4
150,40588,31081,233,109026,321553,131271,89753,98105,43813,179323,66850,1,32128,42484,3288,1199,896,23219,846,171,226,1
32,40946,31497,237,110304,324744,133066,91306,98122,44072,181895,67737,0,32401,42742,3296,1202,896,23354,774,161,149,0
108,42020,32678,246,113068,333071,136318,94764,98158,45523,188876,70301,1,33601,44349,3382,1149,896,23330,859,171,172,1
63,41194,31778,240,110916,327659,134208,92482,98134,44878,184557,68627,0,33176,43957,3360,1175,896,23366,793,154,183,1
123,42362,32792,248,113931,336752,137732,95529,98183,46382,190456,70681,2,33975,44832,3379,1169,896,23140,815,152,201,2
743,42495,33049,249,114000,336672,137764,95925,98152,46656,191109,71183,3,34162,45075,3363,1190,896,23425,814,169,144,1
7,40783,31503,236,109454,323384,132129,90911,98133,43959,181240,67469,0,32390,42468,3228,1168,896,23320,811,161,180,0
221,41572,32337,242,111768,329289,134588,93203,98127,45354,185925,69284,0,33317,43953,3337,1183,896,23146,777,153,134,0
22,41416,32019,241,111255,328582,134202,92829,98136,45085,185440,69014,3,33357,43950,3422,1176,896,23192,861,165,162,3
62,40428,30836,235,109054,322073,131922,90511,98094,43909,180214,66863,0,32218,42381,3255,1172,896,23103,784,156,163,2
123,41567,32080,242,111884,329765,135099,93253,98126,45311,185771,69089,0,32991,43524,3241,1183,896,23318,852,166,170,2
87,39406,29772,226,106549,315378,129820,87048,98098,42739,173763,64504,4,31086,40986,3312,1160,896,23304,826,158,218,5
42,41085,31471,238,110632,326837,133846,91693,98144,44659,182931,67907,0,32738,43131,3365,1168,896,23247,788,160,167,0
89,42450,33077,249,114002,336642,137742,95903,98162,46156,191372,71274,12,34003,44867,3388,1173,896,23252,805,183,199,0
97,40450,30978,233,108621,321054,131204,89736,98118,43535,179210,66942,0,32179,42341,3247,1148,896,23305,842,172,169,0
54,42552,33418,251,114441,337941,138316,96706,98193,46361,193157,71839,2,34475,45196,3347,1182,896,23271,807,181,197,5
218,40521,31144,234,108855,321300,131314,90201,98157,43657,179982,66814,1,32054,42372,3317,1133,896,23204,827,158,174,0
19,40296,30853,234,108863,321482,132168,90153,98100,43526,179464,66708,0,32127,42242,3394,1194,896,22951,826,166,139,0
114,40954,31711,238,110074,324966,132837,91689,98132,44038,183114,68036,0,32883,43325,3310,1123,896,23276,828,181,178,3
80,39038,29463,222,104816,309419,126639,85546,98084,41608,170681,63312,1,30718,40345,3147,1150,896,23020,797,163,185,1
123,40549,31098,233,108717,320046,130573,89756,98114,43436,179290,66662,0,32083,42274,3271,1135,896,23116,805,156,190,1
627,40396,30932,233,108676,320557,131310,89772,98125,43726,179040,66675,7,31993,42128,3281,1186,896,23433,805,146,131,0
46,40248,30960,232,108241,319110,130474,89375,98092,43217,178452,66502,0,32013,42278,3251,1190,896,23097,827,165,159,3
23,41173,31969,242,110723,328523,134630,93211,98145,44791,186247,69205,2,33170,43832,3332,1170,896,23159,829,180,260,4
296,39676,30192,227,106616,314132,128127,87437,98044,41954,174028,65022,0,31219,41062,3235,1205,896,23231,802,169,202,1
255,40756,31319,235,109574,323538,132257,90541,98132,44545,180406,67340,0,32542,42857,3201,1127,896,23262,821,166,166,1
1,42713,33551,253,114980,339221,139045,97455,98172,46824,194287,72167,0,34795,45996,3520,1182,896,23360,765,159,169,2
37,42053,32702,246,113073,333550,136567,94805,98150,45718,188914,70450,10,33730,44481,3343,1185,896,23174,830,158,176,1
43,40186,30624,232,108630,320813,131871,89379,98109,43887,178539,66327,4,32070,42240,3235,1176,896,23230,844,147,134,2
106,41921,32629,246,112865,332917,136175,94808,98175,45535,189442,70619,1,33896,44686,3444,1182,896,23383,820,175,266,4
197,40511,31091,234,108784,321562,131587,90161,98115,43584,179700,66902,1,32219,42409,3197,1147,896,22936,815,159,188,3
151,41990,32505,245,112638,333078,135964,94430,98175,45663,188702,70286,1,33864,44690,3392,1190,896,23329,793,158,129,1
93,40130,30839,232,107955,319341,130833,89350,98105,43034,178164,66268,0,31727,41883,3295,1154,896,23335,839,163,220,1
8,43483,34045,257,116955,344681,141005,99013,98194,47834,197205,73145,0,35077,46298,3537,1179,896,23211,813,160,187,1
25,39205,29715,223,105198,309699,126412,85906,98012,41368,171527,63854,6,30957,40727,3194,1165,896,23151,801,160,163,1
77,40386,30906,234,108866,321998,132092,90201,98128,43833,179572,66732,1,31973,42115,3254,1178,896,23100,802,153,150,2
41,41069,31739,238,110302,325570,133027,91685,98126,44115,182957,68043,0,32847,43281,3340,1150,896,23108,807,173,187,2
289,42429,32858,250,114373,337352,138541,96304,98191,46437,191826,71290,3,34197,45080,3335,1188,896,23219,812,162,191,2
18,41351,32147,241,111187,327922,134018,92887,98147,44206,185235,68890,4,33059,43459,3320,1176,896,23188,848,186,168,3
15,41068,31680,238,110408,325180,133026,91670,98115,44206,182522,68080,2,32773,43238,3273,1168,896,23212,794,153,146,0
31,41056,31628,239,110461,325889,133562,92077,98138,44509,183900,68078,0,32853,43486,3336,1160,896,23320,832,181,216,6
93,42004,32704,247,113418,334587,137425,95166,98145,46033,189700,70592,3,33839,44560,3399,1144,896,23324,810,151,130,2
56,42258,33090,248,113614,334793,136775,95577,98145,46142,190491,71095,1,34211,44787,3388,1156,896,23410,791,145,163,0
493,43786,34427,261,118067,348092,142707,100559,98201,48211,200540,74543,10,35819,47315,3442,1181,896,23109,784,160,238,2
35,40011,30119,229,107475,317270,129733,88224,98103,42974,175761,65322,3,31704,41905,3209,1158,896,23265,817,174,163,1
158,40070,30564,231,107742,318218,130132,89043,98115,43026,177482,66072,2,31784,41890,3232,1166,896,23290,850,169,182,1
35,42299,32639,248,114014,335963,137598,95531,98187,46446,190341,70841,2,33854,44826,3406,1137,896,23550,848,170,168,2
51,42998,33739,253,115350,341257,139385,97471,98218,47190,194720,72463,5,34944,46004,3585,1162,896,23162,803,171,218,0
3,41795,32332,244,112637,332477,136118,94007,98171,45674,187582,69806,2,33288,43984,3408,1185,896,23135,826,157,185,1
120,39546,29986,226,106478,313163,128068,87085,98066,42273,173823,64634,1,31013,41026,3143,1155,896,23301,828,172,197,2
10,41641,32467,244,111785,329732,134801,93985,98149,44922,187356,69779,9,33519,44165,3472,1194,896,23276,814,173,171,1
170,40094,30271,230,107694,317270,129785,88623,98116,42784,176543,65334,0,31306,41501,3162,1131,896,23303,817,171,191,0
141,41525,32145,242,111391,328793,134296,93230,98140,44779,186069,69351,0,33494,44112,3498,1238,896,23026,838,166,186,1
415,39208,29508,224,105310,311514,127746,86306,98067,41815,172347,63994,0,30728,40586,3275,1142,896,23146,852,163,166,1
157,40188,30812,231,107704,316933,129117,88932,98086,42596,177171,66016,0,31657,41735,3260,1159,896,23352,818,154,191,2
37,39925,30323,229,107325,317480,129944,88220,98110,43178,175923,65707,5,31384,41394,3150,1131,896,23385,875,175,200,3
20,40467,30861,235,108999,322355,132343,90555,98122,43943,180589,66824,0,32131,42455,3264,1190,896,23260,833,192,254,2
145,41383,32219,241,111111,327453,133637,92822,98142,44458,185412,68847,1,33174,43694,3390,1234,896,23327,864,163,235,1
59,39999,30406,229,107555,316599,129593,88216,98095,42793,176328,65532,1,31425,41404,3166,1144,896,23391,848,189,260,2
88,39816,30131,228,106930,315946,129245,87817,98088,42732,175251,65137,6,31009,40798,3174,1144,896,23276,784,154,169,0
453,38860,29160,221,104605,309436,126930,85144,98083,41760,169694,63199,1,30534,40284,3183,1155,896,23257,818,176,222,0
94,39967,30364,229,107300,317385,129591,88187,98065,43192,176073,65463,6,31686,41807,3258,1155,896,23246,855,179,204,1
307,40429,30944,233,108525,320196,130828,89768,98111,43295,179185,66355,1,31977,42263,3283,1170,896,23262,838,172,197,1
33,40783,31204,236,109469,322958,132046,90941,98114,43802,181044,67326,3,32293,42568,3333,1179,896,23309,832,163,191,1
37,42029,32534,246,113198,333414,136771,94777,98162,45706,189078,70087,4,33567,44305,3362,1208,896,23181,778,160,133,0
157,39832,30311,228,106757,314466,128041,87839,98109,42030,175098,65236,4,31255,41316,3142,1220,896,23257,804,140,194,3
57,42131,32783,247,113376,334459,137269,95154,98153,45983,189539,70437,3,34008,44876,3507,1182,896,23143,753,166,188,2
5,40277,30760,232,108495,319791,131046,89355,98116,43999,177984,66468,7,31859,42071,3277,1125,896,23050,799,176,243,0
184,39301,29801,226,105777,313101,128249,87051,98084,42035,173511,64441,0,30727,40601,3161,1186,896,23412,789,157,122,0
443,41299,31866,240,110792,326252,133119,92431,98150,44321,184143,68517,2,32956,43459,3264,1153,896,23333,804,169,186,1
6,40202,30606,232,108155,318641,130425,89377,98087,42927,178317,66250,5,31736,41781,3279,1197,896,23230,828,153,158,1
160,41074,31789,238,110485,325187,133051,91717,98146,44033,183052,68174,0,32849,43227,3254,1160,896,23321,807,170,249,3
106,42983,33487,253,115687,341816,140186,97454,98193,47380,194195,72310,1,34511,45507,3378,1202,896,23299,809,142,132,1
35,41034,31553,240,110573,326875,134291,92442,98143,44232,184328,68540,1,32774,43298,3297,1149,896,23209,809,176,140,0
155,40730,31280,236,109692,323923,132779,90907,98121,44081,181091,67201,10,32090,42344,3334,1167,896,23194,851,187,231,2
102,41134,31958,239,110389,325988,133092,92112,98133,44454,183793,68401,5,33000,43650,3357,1175,896,23225,786,169,178,3
160,39852,30256,228,107108,315702,129179,87850,98077,42895,175096,65209,0,31294,41150,3232,1157,896,23210,864,174,230,1
119,39019,29414,222,104896,309721,126745,85529,98052,41744,170540,63340,0,30481,40066,3191,1162,896,23350,881,177,200,1
82,41372,32007,241,111503,329817,135247,92836,98125,45278,185372,68954,5,33143,43866,3401,1201,896,23130,834,161,227,2
6,42497,33303,250,114280,336675,137701,96327,98160,46375,191866,71445,1,34333,45209,3524,1153,896,23291,795,173,217,2
176,39060,29351,223,105294,310689,127279,85955,98085,41949,171365,63568,0,30703,40619,3206,1160,896,23241,809,179,172,4
260,42441,33084,250,113887,337349,137869,96301,98171,46208,192254,71227,2,34341,45314,3463,1183,896,22998,810,152,197,0
116,42791,33480,252,115204,339681,139097,97059,98169,46789,193637,72319,6,34694,45578,3481,1184,896,23252,781,156,172,1
83,41210,31924,240,110919,327197,134069,92452,98130,44662,184493,68669,0,32959,43596,3281,1169,896,23413,818,171,253,2
88,39275,29796,225,105758,311669,127758,86650,98075,41782,172487,64324,0,30748,40570,3145,1151,896,23204,793,160,155,0
37,39157,29562,223,105535,311182,127413,85939,98092,41914,171264,63848,0,30471,40218,3176,1135,896,23467,811,163,217,1
128,39428,29993,226,106011,313528,128295,87088,98066,42270,173901,64669,1,31028,40853,3089,1154,896,23179,835,179,268,1
471,44306,35461,266,118984,352115,144024,102475,98206,48896,204821,76236,0,36635,48201,3587,1195,896,23285,811,158,177,2
347,39761,30307,227,107103,315274,129181,87457,98064,42699,174406,64872,0,31173,40851,3213,1131,896,23087,816,150,151,3
61,39902,30583,230,107414,316690,129660,88603,98059,42510,177075,65844,5,31738,41966,3239,1196,896,23275,801,159,174,1
44,41079,31604,237,110488,326148,133503,91331,98142,44689,182220,67830,2,32541,42950,3207,1139,896,23481,793,166,210,1
74,42188,33061,246,112979,333104,135919,94775,98164,45757,189415,70709,3,33858,44656,3316,1172,896,23151,801,158,217,0
15,39735,30040,229,107069,315963,129685,88204,98074,42957,175969,65322,5,31598,41725,3214,1194,896,23045,777,160,159,3
255,40623,31002,234,109422,322369,131870,90129,98144,44126,179427,66680,0,31948,42108,3225,1174,896,23189,861,167,207,1
142,41311,31694,241,111145,328330,134549,92836,98131,44910,185533,68771,4,33064,43852,3257,1183,896,23189,785,138,128,0
34,41410,32152,241,111640,329529,135271,92825,98132,45037,184948,68898,0,33164,43935,3381,1158,896,23296,768,164,163,3
306,39066,29559,224,105516,311641,128091,86303,98061,41951,172360,64043,1,30440,40348,3137,1141,896,23137,785,156,184,0
38,40308,30768,231,108286,318786,130321,89005,98115,42760,177203,66012,8,31688,41809,3116,1170,896,23284,790,171,148,2
137,43915,34623,262,118205,349794,143394,100960,98201,48797,201684,74972,3,35897,47238,3607,1195,896,23407,783,163,177,0
287,43793,34732,261,117634,347207,142125,100570,98199,47847,200710,74752,6,35854,47215,3581,1170,896,23216,800,165,203,1
61,39478,29820,225,106036,313065,128246,86695,98069,42207,172680,64293,0,30964,40820,3288,1168,896,23243,844,166,247,2
45,40478,30755,235,109081,322098,131747,90532,98136,43760,180317,67015,0,31951,42209,3303,1141,896,23156,835,154,223,3
107,41229,31870,242,111218,328806,134866,93242,98159,44907,186371,69456,0,33257,43890,3377,1203,896,23442,816,176,196,2
37,39638,30169,227,107009,315864,129805,87433,98112,42992,174301,64768,2,31306,41140,3181,1152,896,23232,792,160,154,0
202,39926,30402,229,107332,317272,129799,88244,98108,42945,175913,65501,0,31339,41191,3317,1186,896,23466,823,150,117,1
136,41915,32466,245,112498,331652,135236,94370,98157,45451,187934,69788,0,33488,44305,3414,1165,896,23244,733,156,204,2
41,40668,31251,235,109149,322305,131410,90524,98109,43608,180857,67469,5,32286,42411,3331,1214,896,23155,763,142,180,3
120,41905,32783,247,112911,332440,136078,95184,98163,45219,190043,70822,0,33932,44736,3412,1218,896,23338,795,159,139,1
58,40019,30481,230,107529,317190,129958,88622,98091,42625,176428,65623,1,31622,41778,3237,1138,896,23070,771,166,167,1
53,41345,32096,242,111687,329464,135483,93217,98153,44914,186201,69076,1,33212,44055,3306,1192,896,23102,768,159,179,1
26,40680,31278,236,109642,323456,132524,90906,98128,43888,181321,67463,12,32206,42643,3263,1149,896,23099,812,176,282,1
9,41027,31472,238,110343,325443,133290,91696,98142,44377,182567,67920,4,32427,42834,3301,1151,896,23175,843,154,158,3
185,41139,31694,238,110779,325955,133481,91700,98153,44414,183185,68169,2,32679,43031,3249,1152,896,23318,803,172,147,2
227,40584,31135,233,108885,320434,130840,89770,98059,43622,179004,66736,2,31925,42121,3311,1206,896,23299,791,157,195,1
216,41940,32626,247,113049,333408,136736,95159,98166,45292,190229,70618,2,33930,45004,3355,1137,896,23026,796,152,153,0
139,39974,30416,230,107375,316406,129345,88629,98053,42742,177088,65829,2,31474,41447,3184,1174,896,23328,798,162,165,0
69,39805,30515,229,107117,315713,129369,88215,98118,42222,175892,65480,1,31602,41575,3234,1186,896,23269,882,179,184,3
382,41884,32537,245,112419,331039,135000,94402,98158,44999,188102,70146,2,33683,44377,3378,1186,896,23303,783,156,143,0
333,42930,33791,254,115436,341277,139515,97879,98193,47009,195527,72768,1,34807,46064,3429,1162,896,23062,826,171,160,2
3,39039,29264,222,105055,310402,127042,85541,98079,41835,170435,63518,0,30342,40195,3090,1132,896,23343,807,154,237,1
22,40140,30617,231,107894,318081,129907,89012,98102,43103,177195,65919,2,31593,41576,3232,1181,896,23318,818,151,148,0
197,40157,30382,230,108354,319980,131374,88586,98116,43897,176424,65455,0,31663,41860,3099,1155,896,23503,867,168,150,3
58,40676,31126,236,109651,322972,132405,90957,98099,43629,181789,67524,0,32174,42447,3274,1162,896,23082,814,174,207,0
32,41464,32294,242,111381,328470,134330,93241,98156,44872,185874,69292,0,33235,43870,3340,1166,896,23289,824,153,185,1
508,41909,32598,245,112522,331947,135857,94374,98152,45582,188072,70271,1,33595,44204,3320,1213,896,23249,881,167,111,0
90,42406,33409,250,114428,337097,138203,96348,98182,46192,192094,71452,0,34449,45274,3440,1168,896,23137,763,159,159,1
13,40834,31571,237,109762,324244,132496,91341,98077,44009,182119,67830,1,32560,42855,3323,1167,896,23417,844,171,203,4
226,41103,31693,239,110575,326482,133594,92090,98161,44202,184079,68388,1,32614,43048,3374,1179,896,23035,788,142,161,1
133,43038,33997,254,115433,340312,138857,97876,98180,46816,195367,72928,1,35124,46366,3405,1182,896,23299,813,161,182,2
9,41247,31812,240,110897,326993,133687,92480,98109,44253,184449,68245,2,32871,43560,3280,1145,896,23389,859,180,217,2
55,40451,30846,233,108998,320850,131612,89769,98134,43528,179113,66614,7,32183,42416,3413,1141,896,23269,807,154,156,1
82,41208,31821,240,110810,327031,133876,92482,98156,44413,184651,68663,0,32853,43228,3352,1208,896,23418,882,157,220,1
143,42138,32640,247,113253,333727,136605,95157,98181,45756,189921,70638,1,33613,44298,3397,1182,896,23218,826,172,280,3
215,42217,33049,247,112977,333116,135659,95140,98139,45657,189943,71002,1,34069,44913,3415,1223,896,23102,849,165,208,2
119,40517,31172,235,108969,321253,131725,90529,98102,43398,180383,67015,1,32035,42322,3327,1182,896,23144,823,148,189,1
74,42176,32980,248,113733,336097,137843,95504,98183,46306,190373,70650,0,34063,44903,3395,1162,896,23263,786,152,182,3
19,41321,32079,240,110928,326310,133113,92446,98157,44246,184271,68661,1,32796,43132,3303,1180,896,23413,767,155,133,0
147,41091,31914,239,110176,325130,132760,92042,98114,44040,183409,68451,1,32776,43221,3366,1125,896,23152,839,160,174,1
468,42712,33565,252,114779,338030,138281,97115,98161,46300,193470,72213,3,34442,45366,3467,1153,896,23203,777,152,176,2
162,41447,32010,241,111021,327024,133416,92842,98166,44412,185098,68925,0,32767,43251,3277,1209,896,23254,812,166,171,0
5,42648,33453,251,114846,338526,138778,96682,98187,46235,193272,71933,1,34498,45607,3503,1158,896,23329,821,171,166,1
37,40829,31492,236,109968,324692,132992,90901,98135,44160,181655,67957,0,32630,43085,3267,1129,896,23236,775,154,153,2
247,41965,32736,246,112712,332432,136028,94758,98108,45342,189278,70516,3,33637,44536,3416,1141,896,23346,810,160,175,1
1,41211,31833,239,110695,326881,133513,92055,98142,44907,183753,68369,5,32800,43461,3428,1163,896,23438,788,169,184,0
128,40062,30579,230,107783,317191,129817,88608,98118,42959,176937,65863,4,31854,42028,3310,1185,896,23396,830,177,198,3
145,41432,31918,241,111600,328796,134621,92854,98164,44939,184894,68939,2,32925,43476,3368,1175,896,23282,807,157,170,0
104,41706,32474,244,112000,330479,134863,93993,98137,45130,187629,69900,0,33245,43849,3269,1222,896,23136,818,157,156,1
196,42659,33401,253,115049,339562,139249,97464,98173,46509,194230,72140,1,34454,45415,3591,1167,896,23449,818,166,131,0
6,40955,31691,238,110176,325512,133248,91690,98158,44422,182966,68184,0,32871,43394,3355,1180,896,23166,763,161,190,1
44,41336,31901,241,111437,329877,135153,92832,98167,45243,185010,68815,0,33153,43685,3301,1191,896,23182,786,169,171,0
4,42989,33834,256,115557,341344,139800,98630,98141,46625,196564,73009,0,35299,46658,3501,1191,896,23191,807,157,211,1
82,42570,33371,251,114171,337007,137516,96671,98167,46097,192722,71733,4,34489,45355,3356,1159,896,23206,804,166,197,1
31,41181,31682,239,110577,327606,133951,92085,98120,45108,183748,68225,0,32909,43249,3404,1193,896,22985,815,172,221,2
36,42507,32935,250,114159,337879,138183,96314,98165,46631,191783,71387,6,34107,45189,3436,1153,896,23295,810,159,171,1
78,41997,32620,246,112982,333761,136730,94775,98144,45851,189032,70328,5,33834,44684,3429,1182,896,23207,785,162,200,1
9,39692,30207,227,106455,314615,128735,87449,98119,42561,174586,64746,0,31118,41027,3206,1174,896,23144,826,167,223,1
481,39694,30337,228,106890,314828,128962,87839,98078,42278,174966,65229,5,31278,41037,3265,1161,896,23059,860,161,168,3
322,42974,33789,254,115744,342641,140655,97876,98180,47225,195158,72865,5,34789,45691,3512,1156,896,23383,831,185,197,1
15,41725,32306,243,112270,331029,135633,93615,98169,45181,186729,69457,6,33347,43983,3396,1160,896,23532,781,140,182,0
19,40587,31120,235,108933,322340,131839,90516,98130,43724,180450,67443,8,32211,42525,3354,1145,896,23222,854,179,214,1
217,40258,30650,232,108373,320124,131099,89408,98104,43686,178465,66381,0,31917,42259,3284,1172,896,23636,850,169,199,2
154,42015,32642,246,112962,333853,136649,94762,98153,45962,188949,70410,0,33816,44633,3431,1206,896,23282,831,184,247,1
206,40576,31066,235,109198,322481,132337,90544,98124,43766,180501,67015,0,32380,42725,3243,1142,896,23398,801,160,192,2
132,39501,29957,227,106009,313014,128048,87473,98045,42152,174769,64729,1,31048,41029,3232,1174,896,23408,787,136,150,1
84,40474,30866,234,109006,322169,132229,90135,98114,43741,179653,66841,4,32205,42471,3372,1137,896,23343,877,154,161,1
26,41312,31835,240,110888,326891,133565,92459,98162,44516,184616,68468,0,33097,43799,3529,1179,896,23525,828,167,161,1
47,40843,31327,238,109864,324315,133059,91708,98140,44041,182650,67800,2,32383,42782,3324,1215,896,23085,827,165,172,1
2,40996,31543,238,110293,325416,133163,91711,98130,44390,183172,68215,0,32521,42930,3299,1177,896,23252,755,133,179,2
14,39401,29815,225,105980,312925,128190,86701,98098,42163,172955,64325,0,30862,40626,3151,1163,896,23390,821,153,139,1
316,40545,31053,234,109224,321994,131922,90148,98125,44021,179940,66879,5,32189,42453,3334,1219,896,23325,836,160,199,1
5,40285,30782,232,108020,318848,130383,89363,98084,43064,178590,66342,0,31709,41903,3296,1168,896,23273,802,162,175,0
84,41686,32188,244,111963,330851,135414,93983,98164,44814,187329,69670,5,33233,43837,3231,1210,896,23475,804,167,184,0
103,40293,30985,233,108295,319191,130734,89817,98108,42887,178901,66508,3,31736,41851,3246,1211,896,23284,840,161,173,3
137,41593,32194,243,111649,329573,134613,93589,98169,44947,186449,69199,4,33279,43882,3402,1152,896,23240,816,157,172,0
130,41733,32426,244,112199,331057,135510,94006,98163,45298,187826,69955,1,33560,44130,3353,1219,896,23360,833,168,175,1
171,41294,31804,239,110940,327280,133915,92048,98110,44965,183993,68404,1,32862,43334,3236,1148,896,23229,790,165,150,1
88,40542,31213,233,108762,320484,130800,89759,98127,43441,179285,66947,0,32332,42386,3232,1157,896,23318,791,151,223,1
7,41497,32322,242,111347,328727,134284,93240,98156,44538,186095,69276,1,33340,43733,3351,1185,896,23224,798,158,174,4
145,39648,30228,228,106520,313921,128200,87809,98084,42377,175295,65365,3,31204,41202,3265,1206,896,23065,785,158,182,5
107,39984,30467,231,108138,318699,130918,89022,98112,43133,177627,66190,3,31638,41669,3319,1217,896,23064,843,151,182,3
28,44732,35656,267,120391,354946,145205,102859,98228,49553,205453,76403,1,36769,48461,3534,1165,896,23334,835,167,151,0
47,41546,31985,241,111872,329430,134569,92837,98137,45403,184936,69055,0,32959,43616,3333,1161,896,23284,839,171,182,0
6,42664,33357,252,114738,338200,138637,97057,98161,46246,193802,72084,2,34287,45184,3438,1175,896,23010,799,155,141,0
16,41771,32378,245,112553,332607,136431,94450,98147,45301,188258,69948,1,33594,44354,3280,1185,896,23406,857,160,184,1
27,39270,29639,223,105171,310434,126518,85936,98073,41551,171293,63611,3,30418,40081,3244,1188,896,23288,846,161,207,0
82,40555,30881,234,109426,322670,132163,90165,98130,44433,179591,66637,1,31784,41823,3275,1210,896,23494,812,174,212,2
1,39695,30055,228,106721,314655,128768,87824,98070,42359,175208,65028,0,31243,41491,3158,1154,896,23175,845,172,166,0
121,40938,31501,237,109979,324658,132807,91298,98127,44637,182423,67875,0,32851,43257,3308,1182,896,23247,826,162,245,3
7,40189,30750,232,108294,319123,130670,89345,98099,43101,177922,66009,2,31719,41950,3235,1143,896,23076,838,169,220,1
365,41095,31506,240,110650,326310,133856,92456,98137,44251,184690,68466,4,32842,43342,3373,1236,896,23176,781,169,161,0
254,41246,31720,239,110640,326675,133540,92085,98151,44780,183475,68225,5,32621,43114,3281,1155,896,23309,831,181,132,0
610,42524,33305,250,114642,338272,138680,96343,98171,46694,191848,71449,0,34312,45211,3412,1149,896,23319,786,156,162,2
15,40773,31498,236,109342,322699,131688,90903,98118,43717,181715,67652,0,32571,42824,3343,1150,896,23291,828,161,175,2
113,41917,32621,246,112752,332674,135994,94760,98143,45263,189144,70384,2,33358,43986,3257,1187,896,23353,866,191,205,2
118,42223,33132,248,113405,335007,136889,95556,98170,46122,190263,71058,0,34084,44759,3439,1162,896,23240,806,148,165,3
36,42187,33120,247,113376,334216,136705,95173,98147,46016,190179,70785,0,34027,44836,3397,1179,896,23172,794,186,180,0
65,42215,32926,248,113449,335450,137018,95541,98185,46176,190877,71077,1,33961,45016,3415,1192,896,22980,824,159,190,1
72,41719,32459,243,112162,330656,135193,93644,98154,45153,186572,69557,0,33239,43838,3278,1192,896,23319,891,194,229,0
145,42465,33306,251,114526,338003,138391,96707,98172,46347,192628,72017,4,34259,44992,3340,1174,896,23194,791,171,181,0
71,40189,30777,231,108007,318971,130502,88989,98094,43100,177208,66023,2,31824,41941,3238,1157,896,23354,770,149,168,1
67,40697,31237,235,109246,322624,131709,90535,98101,44048,180233,67121,0,32426,42728,3280,1185,896,23143,791,165,175,0
25,39888,30076,229,107363,316582,129445,88228,98085,42710,176195,64940,2,31272,41375,3232,1184,896,23265,835,156,189,6
47,41246,31934,240,110899,327012,133749,92451,98180,44516,184576,68634,0,32613,43162,3340,1175,896,23320,763,170,138,0
1,40359,30890,232,108491,320244,130938,89404,98122,43724,178533,66316,0,31991,42298,3241,1157,896,23412,791,169,200,2
103,40615,31457,235,108810,321629,131514,90568,98142,43397,180549,67220,0,32565,42805,3358,1162,896,23168,813,177,165,1
381,40656,31441,235,109147,322303,131886,90534,98144,43542,180538,67312,0,32060,42389,3277,1178,896,23392,799,171,187,2
95,41393,31704,240,111001,327776,133968,92417,98141,45132,184348,68630,1,33117,43664,3255,1110,896,23422,834,157,210,2
224,38924,29208,221,105017,309237,126997,85156,98075,41722,170160,63171,0,30229,39983,3103,1185,896,23218,827,175,176,3
97,39367,29610,224,105953,311659,127556,86314,98061,41899,172257,64050,0,30777,40523,3110,1168,896,23222,833,174,250,2
202,42856,33582,253,115231,339826,138819,97461,98186,46664,194168,72195,0,34804,45940,3368,1169,896,23073,846,166,164,0
160,41623,32398,243,111762,329630,134591,93638,98133,44909,186893,69619,0,33192,43818,3434,1146,896,23323,833,165,175,2
63,40651,31273,237,109500,323594,132519,91314,98075,43936,182412,67632,0,32357,42778,3385,1180,896,23052,834,167,191,0
34,41125,31751,238,110308,324900,132540,91701,98120,44017,182625,68089,0,32779,43404,3332,1217,896,23316,806,166,211,0
90,42566,33318,251,114541,337996,138671,96706,98195,46182,192985,71702,0,34240,45292,3489,1181,896,23187,875,199,232,1
58,41571,32202,243,111575,330535,135345,93638,98146,45075,186527,69453,0,33304,43939,3376,1200,896,23127,785,149,158,2
20,41199,31830,240,110778,327334,133956,92464,98113,45033,184474,68587,3,32811,43323,3350,1173,896,23183,849,169,218,1
296,40288,30914,233,108339,319349,130679,89796,98091,43212,178806,66554,0,31737,41960,3270,1179,896,23066,811,153,127,0
10,41717,32232,243,112089,330826,135327,93615,98160,45566,186828,69444,0,33423,44124,3229,1147,896,23176,772,147,163,2
184,38615,28936,219,104158,307661,126336,84395,98072,41259,168148,62563,0,30114,39865,3174,1154,896,23013,808,162,238,2
23,40952,31516,238,110173,325551,133493,91722,98118,44459,182963,68199,1,32749,43319,3200,1165,896,23223,786,168,246,2
209,41294,31992,240,111020,327300,133882,92472,98121,44712,184608,68520,1,33093,43680,3297,1141,896,23068,780,157,181,2
4,39700,29930,228,106716,315829,129351,87818,98071,42424,175048,65025,0,31339,41523,3309,1163,896,23052,829,176,251,0
421,41247,32109,241,111239,327888,134378,92866,98136,44626,185428,68817,0,33275,43952,3293,1216,896,23274,813,165,193,1
25,42528,33247,251,114311,336608,137587,96720,98175,45980,192901,71612,2,34453,45516,3373,1186,896,23135,755,149,166,1
241,41044,31619,238,110222,325787,133054,91677,98157,44397,183135,68015,0,32532,43127,3335,1227,896,23209,728,152,205,3
11,43007,33776,253,115753,340362,139199,97512,98187,46817,194225,72406,0,34547,45627,3415,1207,896,23246,799,160,183,2
49,42675,33129,251,115075,339490,139208,96714,98208,46856,192810,71544,0,34367,45342,3446,1152,896,23069,849,180,152,1
127,41639,32334,245,112047,330851,135436,94360,98154,45163,188618,70013,0,33640,44330,3406,1149,896,23294,811,174,144,0
10,39836,30377,228,107080,316440,129403,87820,98087,43018,174952,65190,0,31246,41016,3153,1178,896,23239,775,143,175,1
80,41993,32907,246,112899,331861,135619,94780,98157,45030,189164,70544,0,33950,44680,3427,1176,896,23338,809,161,184,1
132,42263,32842,248,113479,336113,137637,95557,98168,46518,190334,70550,2,33973,44842,3408,1153,896,23171,827,182,184,1
577,39649,30213,227,106637,314929,129080,87466,98075,42683,174329,64888,2,31139,41140,3271,1202,896,23180,802,168,177,1
206,40447,31018,233,108651,320299,130991,89784,98102,43334,179406,66954,4,31915,42119,3290,1173,896,23283,778,141,140,0
120,43495,34227,257,117260,345904,141882,99017,98198,47887,197424,73807,0,35366,46579,3434,1189,896,23286,845,166,138,2
70,39701,30085,228,106706,314611,128525,87837,98089,42258,174887,65065,0,31287,41335,3239,1160,896,22930,787,134,149,0
72,42916,33750,253,115250,340010,138821,97494,98166,46710,194218,72545,0,34727,45707,3482,1225,896,23541,846,168,186,0
68,41099,31900,239,110474,325796,133217,92067,98137,44282,184032,68681,1,33059,43523,3236,1155,896,23245,814,172,177,3
834,40652,31121,234,109096,321639,131385,90139,98088,43955,179718,66879,0,32002,42217,3301,1183,896,23564,827,161,223,2
95,41078,31608,238,110189,325188,132468,91745,98121,44155,182690,68063,2,32590,42812,3354,1176,896,23338,842,168,212,2
19,40255,30745,231,108000,318441,130334,88991,98116,43281,177550,66118,5,31657,41820,3129,1152,896,23198,842,169,153,0
134,42161,32991,248,113258,334751,137031,95543,98188,45715,190385,71006,0,34148,44974,3236,1214,896,23113,831,153,161,3
123,41494,32036,241,111526,329122,134668,92837,98141,45339,185286,69022,0,33218,43807,3170,1159,896,23592,841,173,256,5
182,40341,30947,234,108589,320903,131636,90143,98110,43513,179681,66999,0,32034,42297,3233,1184,896,23051,840,169,206,1
148,40700,31237,235,109556,322842,132108,90613,98103,43916,180523,67265,0,32441,42726,3369,1204,896,23493,795,143,142,0
168,41863,32639,245,113010,332833,136196,94390,98136,45449,188428,70053,0,33758,44560,3298,1178,896,23332,822,161,195,1
116,41364,32222,241,111283,327755,134309,92869,98110,44944,185519,69130,5,33275,43874,3378,1180,896,23201,839,189,236,1
89,41237,31885,239,110796,326365,133582,92093,98117,44222,183526,68638,4,32881,43350,3317,1161,896,23359,833,158,167,4
41,40794,31431,236,109406,322957,131778,90904,98151,43849,181714,67715,3,32305,42509,3350,1165,896,23145,811,160,153,2
356,41769,32466,244,112451,331595,135378,93990,98140,45415,187524,69685,0,33229,44009,3466,1148,896,23259,779,167,207,0
234,40913,31436,236,109885,323654,132369,90893,98099,44663,181672,67619,0,32477,42768,3421,1163,896,23060,763,151,153,2
334,40872,31518,237,109881,323445,132194,91315,98124,43994,182132,67955,3,32703,43149,3298,1151,896,23303,864,167,243,0
14,38994,29366,222,104890,309784,126735,85537,98092,41694,170852,63386,2,30719,40546,3147,1165,896,23269,806,154,170,1
91,40582,31074,233,109039,322134,131746,89734,98125,43893,179216,66702,2,32130,42349,3281,1198,896,23275,792,132,143,3
59,41237,31666,240,110854,327544,134055,92484,98146,44983,184474,68448,1,32895,43359,3237,1184,896,23380,823,162,201,1
66,39695,30211,227,106763,314367,128501,87458,98063,42683,174274,64831,1,31031,40905,3137,1128,896,23125,824,167,154,0
120,40950,31394,237,109863,323997,132340,91304,98158,43746,181839,67535,7,32388,42799,3273,1178,896,23391,827,154,129,1
81,38353,28818,217,103145,304448,124711,83624,98005,40549,166609,62073,1,29863,39468,3145,1151,896,23234,782,128,162,2
202,41469,32177,241,111484,328367,134291,92862,98169,44841,184955,68973,3,33311,43735,3331,1138,896,23243,831,183,188,1
117,40898,31415,237,109709,324009,132188,91286,98132,44067,181998,67633,7,32527,43023,3361,1179,896,23116,827,162,220,2
35,42137,32741,248,113640,335376,137792,95546,98165,46336,190840,70868,0,33961,44868,3390,1153,896,23018,777,146,157,1
79,40359,30905,234,109126,322361,132353,90176,98125,43920,179987,66710,1,32240,42506,3216,1158,896,23262,805,162,181,1
478,42341,33227,249,113577,334605,136449,95935,98151,45678,191031,71181,3,34138,45055,3389,1191,896,23084,800,142,162,1
31,41449,31915,242,111786,329513,135212,93243,98154,44943,185822,69221,1,33162,43698,3314,1161,896,23413,804,168,176,1
251,40303,30774,233,108440,320381,131004,89770,98109,43140,179390,66635,0,31877,42054,3187,1185,896,23457,848,169,213,3
8,39532,29878,226,106431,313872,128339,87109,98085,42331,173610,64446,0,31018,41049,3240,1126,896,23303,804,167,151,2
117,40528,31178,235,109110,322708,132224,90564,98120,43638,180539,67199,4,32296,42449,3250,1156,896,23559,818,167,166,0
221,39791,30217,228,106885,315153,128969,87845,98081,42516,174873,65008,6,31412,41530,3168,1179,896,23078,806,168,161,1
51,40801,31408,237,110044,324842,133242,91332,98103,44008,182371,67830,0,32590,43104,3238,1203,896,23344,772,157,160,4
4,41637,32382,243,112245,331424,135920,93609,98162,45484,186655,69580,2,33430,44128,3428,1173,896,23206,811,150,192,1
26,40632,31244,236,109661,324047,133067,90893,98137,44153,181333,67540,2,32251,42546,3170,1162,896,23324,769,147,185,2
52,40390,30994,233,108418,319580,130812,89740,98109,43060,178684,66668,0,31888,42022,3173,1204,896,23490,805,150,106,0
142,41488,31962,242,111440,329351,134661,93224,98149,44825,185906,69114,0,33164,43923,3315,1168,896,23242,786,150,154,0
51,41415,31873,241,111658,328956,135158,92878,98144,45121,185270,68815,0,32914,43535,3331,1191,896,23273,822,176,201,2
54,39917,30601,229,107355,316981,129620,88223,98115,42663,176050,65795,0,31487,41503,3277,1153,896,23149,802,154,190,0
127,39904,30624,230,107252,316919,129458,88633,98114,42774,176844,65899,0,31673,41753,3174,1156,896,23608,808,179,185,0
61,39232,29723,223,105158,310544,126733,85965,98067,41709,171155,63598,0,30851,40751,3158,1165,896,23195,847,160,158,1
49,41368,32110,241,111395,328669,134605,92827,98163,45061,185454,69135,3,33234,43856,3374,1166,896,23283,793,146,166,0
79,41510,32231,242,111601,330354,135153,93265,98120,44941,186130,69240,0,33303,43955,3366,1195,896,23488,853,176,206,4
73,41663,32271,243,111962,330395,135156,93622,98124,45038,186406,69414,0,33358,44021,3392,1161,896,23315,818,173,217,4
95,40650,31197,235,109138,321151,130895,90568,98119,43519,180665,67293,0,32447,42667,3335,1197,896,23077,832,149,147,0
64,42528,33362,250,114312,337268,138011,96312,98182,46516,192394,71863,0,34215,45080,3375,1217,896,23056,801,158,237,0
57,39264,29722,224,105951,313050,128191,86288,98085,42253,172376,63963,6,30725,40599,3170,1153,896,23491,824,163,154,2
1,40348,30857,233,108387,318870,130453,89742,98097,42935,179138,66615,0,31908,41970,3246,1149,896,23117,813,155,153,0
107,42289,33064,250,113537,336299,137440,96320,98156,46015,192100,71521,3,34360,45245,3363,1187,896,23422,826,157,153,0
43,40793,31222,237,109961,324643,133189,91347,98122,44327,182416,67720,3,32477,42937,3237,1187,896,23372,864,169,175,1
341,42057,32594,246,113421,335619,137630,94766,98154,46559,188746,70182,1,33732,44424,3304,1151,896,23347,871,156,150,1
32,42885,33467,252,115201,340148,138994,97101,98188,47006,193729,72166,1,34589,45751,3384,1157,896,22996,827,141,117,0
25,41191,31884,239,110952,327702,134257,92074,98164,44607,183337,68388,0,33016,43402,3387,1139,896,23204,824,147,184,3
7,38880,29369,221,104474,308629,126279,85158,98076,41699,170012,63302,9,30499,40445,3214,1178,896,23256,841,164,223,1
26,40090,30645,233,108222,319604,130986,89808,98119,42960,179182,66657,0,31747,41903,3211,1155,896,23245,801,166,205,3
49,41677,32305,243,112026,330127,135125,93636,98148,44872,186737,69512,1,33360,44041,3321,1193,896,23332,789,165,167,1
406,41260,31744,239,111185,328340,134554,92123,98140,45094,183973,68434,0,32960,43449,3370,1138,896,23239,752,162,198,0
1,40491,31160,234,108566,320428,131118,90185,98097,43261,179736,66966,2,31922,41995,3280,1159,896,23224,861,156,170,0
47,39858,30429,229,107000,315464,128808,88232,98081,42629,175757,65342,3,31260,41280,3225,1183,896,23254,797,164,150,0
35,39793,30485,229,106858,314095,128224,88243,98064,42125,175931,65500,0,31346,41299,3331,1163,896,23451,793,162,148,2
288,40410,30837,232,109004,321344,131798,89373,98130,44010,178263,66212,7,31799,41988,3223,1187,896,22941,828,155,195,1
18,42782,33633,252,115041,339353,138753,97088,98164,46739,193688,72217,0,34666,45860,3394,1190,896,23201,821,155,186,0
43,42117,32728,248,113159,334955,137444,95531,98173,46055,190552,71016,1,33960,44855,3364,1207,896,23206,786,161,164,0
195,42170,32818,246,113262,333848,136176,94808,98157,46092,189226,70425,0,33757,44533,3265,1161,896,23265,805,168,195,1
229,41404,32367,241,111197,327780,134189,92840,98146,44570,185552,69301,0,33374,43920,3230,1177,896,23389,767,147,193,0
34,39970,30311,229,107613,317313,130032,88220,98135,43144,175814,65396,1,31477,41544,3320,1197,896,23139,793,151,168,0
139,42491,32945,248,114110,335795,137182,95481,98143,46296,190565,70865,3,34165,45038,3417,1165,896,23233,816,183,187,0
159,42520,33262,250,114508,337315,138214,96302,98171,46390,192030,71492,0,34404,45367,3536,1207,896,23144,754,164,221,3
106,39152,29494,223,105523,312011,127677,85885,98063,42360,171132,63614,0,30538,40352,3185,1162,896,23323,823,163,156,1
29,39906,30227,229,107394,317065,129961,88223,98078,43042,176293,65553,0,31289,41233,3184,1185,896,23169,834,156,144,0
15,39530,29914,226,106189,312751,127932,87037,98070,42022,173417,64543,10,31171,41172,3277,1168,896,23347,824,169,174,1
28,41552,32137,242,111661,330156,135150,93214,98158,45528,186338,69203,2,33180,43778,3291,1156,896,23168,839,186,199,1
33,40695,31309,235,109079,322233,131770,90548,98110,43926,180901,67472,2,32387,42740,3299,1212,896,23379,764,147,181,0
438,41190,32053,239,110579,326496,133543,92070,98119,44367,183960,68677,1,33119,43557,3385,1158,896,23255,792,164,231,1
917,40739,31149,236,109630,323612,132519,90900,98134,44432,181274,67378,0,32530,42781,3435,1193,896,23233,792,160,191,0
3,40487,30883,234,109197,322899,132470,90150,98123,44286,179458,66886,1,32183,42504,3269,1203,896,23245,816,166,192,1
6,41319,31905,239,110799,326825,133374,92080,98129,44721,183815,68506,0,32829,43245,3354,1169,896,23277,813,165,197,2
154,40253,30707,231,108286,318922,130522,88992,98102,43301,177391,66019,4,31591,41564,3274,1158,896,23213,812,161,185,0
74,41002,31613,237,110153,324472,132545,91350,98113,44198,181990,67730,0,32609,43018,3259,1181,896,23261,803,157,160,2
286,41333,32010,242,111029,328115,134305,93250,98159,44735,186337,69102,0,33250,43951,3346,1133,896,23044,848,179,217,4
142,39735,30224,228,106782,315534,129103,87834,98103,42437,175478,65111,3,31581,41547,3202,1175,896,23168,784,168,170,0
57,41534,32326,242,111884,329608,135083,93246,98147,44671,185842,69340,1,33166,43836,3371,1188,896,23309,795,127,121,1
126,39603,30182,227,106294,312998,128140,87440,98111,42075,174530,65027,1,31012,40892,3204,1194,896,23280,829,171,152,0
91,41319,31803,242,111251,329534,135172,93207,98141,45046,186154,68812,0,33041,43837,3270,1157,896,23092,888,195,239,0
30,41296,31955,240,111226,327763,134273,92484,98131,44677,184865,68870,10,32946,43423,3392,1177,896,23063,816,153,148,1
136,41090,31572,238,110436,326601,133461,91696,98135,44616,183287,68069,1,32686,43154,3285,1197,896,23190,782,157,189,3
118,40260,30762,232,108477,319899,131080,89371,98108,43349,178065,66194,8,31894,42026,3244,1173,896,23316,817,161,207,2
208,40198,30743,232,108012,318835,130362,89398,98102,43041,178484,66245,0,31790,41945,3275,1160,896,23176,824,154,178,1
251,41533,31970,242,112377,331199,135974,93251,98161,45470,185793,68990,1,32997,43485,3332,1180,896,23131,801,164,174,3
28,41062,31757,240,110612,326858,133903,92466,98116,44352,184643,68663,3,33093,43676,3493,1225,896,23212,791,158,171,2
265,41987,32481,245,112825,332609,135995,94414,98157,45793,187981,69994,0,33795,44709,3477,1172,896,23222,797,145,139,0
141,43603,34541,259,117445,347026,142097,99780,98195,48062,199231,74190,0,35531,46857,3460,1189,896,23103,794,164,214,2
7,42135,32811,247,113637,335555,137800,95203,98173,46069,190175,70784,6,33826,44691,3415,1140,896,23292,780,149,186,4
53,40941,31300,236,109929,324633,132601,90941,98122,44558,181592,67423,2,32505,42888,3272,1199,896,23443,804,174,190,4
173,39699,30187,227,106853,314599,128818,87447,98091,42433,174604,64907,2,31225,41207,3263,1182,896,23373,815,174,222,2
76,40708,31324,237,109743,323955,132736,91319,98149,43715,182242,67806,0,32606,42993,3389,1219,896,23088,811,166,183,1
317,39081,29543,223,105283,311005,127532,85905,98071,41725,171468,63834,0,30542,40560,3141,1179,896,23068,778,161,170,0
68,39512,30192,226,106374,313851,128608,87095,98075,42411,173916,64781,2,30947,40811,3138,1136,896,23456,831,173,154,0
124,41658,32438,242,111681,328887,134424,93241,98131,44855,186318,69466,2,33458,44006,3363,1157,896,23167,841,195,258,2
95,40447,30707,233,108928,320871,131477,89749,98139,43595,179026,66624,1,31985,42019,3160,1182,896,23267,799,167,191,1
57,40734,31188,234,109465,322833,132017,90187,98117,44520,179730,67052,0,32230,42617,3280,1175,896,23219,770,159,141,2
49,41286,31981,239,110503,326509,133059,92042,98130,44870,183822,68465,1,33036,43614,3413,1197,896,23426,800,157,125,1
150,41036,31651,239,110598,326528,133681,92099,98138,44290,183978,68283,0,32891,43408,3254,1171,896,23232,797,154,157,0
210,40447,31125,235,108370,320528,130884,90536,98099,43012,180724,67173,2,32173,42457,3308,1158,896,23223,804,173,228,4
96,42413,33341,250,114048,335881,137487,96330,98180,46032,192315,71613,0,34496,45426,3397,1202,896,23355,814,165,147,1
89,39994,30369,230,107609,318562,130497,88613,98114,43368,176376,65441,2,31814,41982,3369,1176,896,23226,780,143,180,5
71,39142,29481,223,105419,311161,127542,85893,98057,41974,171185,63683,3,30784,40623,3183,1170,896,23244,773,165,152,0
44,42136,32510,246,113260,334185,136814,94757,98159,45690,188673,70341,2,33772,44497,3306,1173,896,23471,814,161,196,0
5,41274,31791,241,111019,328593,134832,92875,98156,44965,185002,68532,1,33056,43543,3282,1192,896,23267,834,176,176,2
183,41636,32293,242,111781,329681,134589,93212,98158,45191,185756,69031,2,33172,43783,3388,1186,896,23192,809,169,177,0
60,40213,30877,232,108350,319427,130894,89357,98088,43362,178524,66451,2,32018,41948,3302,1169,896,23261,818,165,210,3
261,42521,33262,249,114589,337476,138370,95917,98203,46584,191568,71343,1,34349,45271,3332,1150,896,23069,822,154,130,1
77,39959,30388,229,107430,316992,129675,88255,98084,43217,176213,65695,0,31617,41756,3237,1167,896,23329,813,167,143,1
19,41657,32158,243,112324,331286,135944,93619,98171,45312,187043,69510,0,33211,43963,3393,1190,896,23150,795,171,227,1
48,43228,34127,256,116314,343999,141004,98629,98199,47842,197053,73349,2,35176,46336,3544,1179,896,23265,816,165,148,0
184,41288,31919,240,110935,326377,133219,92484,98141,44580,184535,68534,0,32842,43331,3360,1205,896,23333,778,154,183,0
133,41287,31814,241,111079,328467,134708,92866,98146,44797,185060,68831,4,32945,43602,3301,1150,896,23309,833,162,208,2
183,42441,32999,250,114087,336239,137335,96305,98177,45903,191949,71314,0,34154,45065,3571,1191,896,23150,815,161,177,2
217,41670,32415,244,111953,330367,135087,93986,98130,44888,187191,69703,0,33529,44308,3281,1179,896,23326,817,146,148,2
17,40736,31481,236,109500,323222,132130,90952,98147,43797,181589,67498,0,32462,42889,3283,1157,896,22928,803,174,164,1
73,41638,32208,244,112401,332002,136230,94014,98157,45759,187259,69543,0,33379,44075,3372,1189,896,23322,810,163,132,1
36,40532,31418,235,108838,320898,131014,90540,98106,43022,180477,67427,15,32154,42359,3261,1173,896,23490,811,153,136,0
69,41474,31953,242,111988,330730,135711,93294,98169,45722,185885,68994,1,33326,44029,3422,1185,896,23341,803,167,133,1
94,42423,33098,249,113966,335648,137381,95919,98152,45860,191444,71099,3,34285,45052,3416,1192,896,23204,777,146,146,1
86,41452,31939,241,111552,329004,134770,92841,98145,45025,185370,68563,1,32982,43492,3264,1160,896,23358,787,164,161,0
57,40819,31251,236,109813,323961,132545,90926,98144,44105,181038,67197,0,32223,42388,3221,1160,896,23212,825,172,170,1
54,40435,30970,233,108721,320894,131303,89777,98144,43419,179202,66709,2,32271,42718,3302,1183,896,23257,854,173,221,4
436,41017,31820,238,110228,325476,133445,91706,98133,44316,183063,68057,1,32603,43166,3289,1156,896,23254,834,144,186,0
142,39355,29735,225,105976,312576,128048,86681,98091,42262,173192,64343,0,30818,40662,3137,1182,896,23177,824,150,161,3
77,39405,30084,225,106113,313144,128004,86679,98091,42363,173263,64678,0,31062,40876,3206,1174,896,23127,805,152,130,0
173,40309,30867,232,108082,318392,129623,89389,98110,43024,178251,66340,0,32195,42536,3257,1189,896,23392,846,164,176,3
309,40789,31300,237,109768,323675,132610,91295,98136,43763,182328,67697,2,32481,43016,3317,1203,896,23119,842,163,181,1
52,41693,32656,243,111867,330036,134890,93652,98129,45232,187136,69796,1,33552,44370,3418,1242,896,23313,836,184,176,1
197,42651,33443,251,114887,338837,138788,96709,98193,46725,192967,71773,1,34224,44983,3258,1187,896,23263,821,184,190,3
178,40855,31462,237,109999,325033,133262,91303,98142,44021,182519,67860,3,32726,43149,3393,1185,896,23277,788,161,151,1
8,41141,31892,240,110524,325888,133300,92497,98131,44011,184711,68622,5,32941,43351,3273,1176,896,23450,816,180,264,4
140,39804,30386,229,106951,315807,129274,88196,98084,42578,176053,65532,1,31656,41768,3212,1145,896,23264,787,151,164,4
100,40752,31329,236,109672,323262,132431,90951,98095,43963,181752,67499,0,32621,43025,3322,1184,896,23171,788,153,246,3
43,41323,31834,241,111158,328468,134499,92834,98147,45072,185149,68639,0,33131,43570,3278,1157,896,22958,799,144,166,0
98,42968,33647,253,115520,340638,139255,97457,98156,46928,194366,72456,0,34662,45652,3513,1166,896,23302,788,170,180,1
53,40981,31748,238,110099,324525,132706,91681,98136,43812,182920,67997,3,32942,43165,3343,1213,896,23185,802,158,179,2
50,42095,32775,246,113204,333693,136435,94799,98174,45888,189095,70492,0,33909,44612,3364,1203,896,23304,801,169,194,2
154,43181,33910,256,116022,342664,140498,98602,98180,47463,196635,73012,2,35145,46446,3580,1180,896,23376,812,167,183,1
68,40625,31196,235,109578,323837,132917,90521,98148,44350,180836,67262,6,32401,42746,3264,1144,896,23295,817,149,140,3
14,38919,29274,222,104653,308861,126488,85543,98026,41617,170642,63218,5,30527,40272,3254,1171,896,23223,823,168,192,3
261,41494,32074,242,112009,330082,135435,93239,98149,45076,186081,69100,1,33231,43859,3323,1155,896,23097,811,165,179,3
58,41135,31600,240,110810,326930,133754,92466,98122,44451,184370,68387,0,32848,43218,3355,1160,896,23337,814,163,164,2
49,41305,31910,240,110887,326969,133371,92468,98162,44435,184229,68649,3,32984,43391,3226,1169,896,23313,804,172,214,4
106,42691,33476,251,114706,338473,138559,96702,98178,46419,193232,71749,1,34498,45667,3550,1201,896,23107,845,168,138,0
156,40701,31282,236,109686,324538,133221,90935,98117,44017,181149,67456,2,32355,42687,3282,1151,896,23202,796,160,126,0
129,41703,32308,243,112057,330580,135034,93606,98146,45524,186465,69690,0,33287,43829,3340,1141,896,23290,791,150,143,1
169,41818,32538,244,112289,330973,135506,93981,98152,45277,187473,69745,1,33375,44027,3344,1143,896,23256,790,153,187,7
158,42090,32766,246,113328,333958,136638,94783,98173,46057,188830,70194,4,34186,45083,3433,1157,896,22961,807,158,212,2
292,41087,31544,239,110446,326608,133792,92074,98157,44777,183720,68189,0,32658,43202,3330,1148,896,22965,852,183,180,0
71,41616,32225,243,112079,331051,135647,93673,98136,45136,186908,69630,7,33377,43940,3402,1151,896,23311,838,164,179,3
74,39706,30256,227,106706,314043,128481,87473,98079,42324,174246,64849,0,31299,41166,3217,1197,896,23388,810,147,156,1
317,37535,27738,211,101155,298417,122158,81302,97989,39686,161858,60097,1,28914,38289,2993,1166,896,23172,812,159,197,2
4,40523,30978,234,109193,321649,131589,90149,98139,43513,179491,66913,4,31997,42243,3192,1127,896,23365,838,170,155,1
240,42564,33207,251,114776,338679,138882,96715,98196,46731,192712,71678,2,34100,44878,3370,1169,896,23112,810,177,177,3
295,42690,33277,252,114910,339491,139185,97092,98156,46544,194069,72104,2,34675,45764,3450,1191,896,23355,835,158,143,1
157,40046,30579,230,107602,317667,129764,88596,98088,42767,176726,65670,0,31620,41730,3322,1162,896,23089,795,173,201,2
131,39972,30400,230,108016,318458,130620,88631,98081,43068,177160,65881,1,31557,41748,3148,1159,896,23421,809,182,210,1
250,40099,30640,231,108061,319069,130528,88984,98143,43187,177157,66018,2,31767,41829,3236,1167,896,22999,833,156,156,2
40,42238,33035,249,113624,335287,137226,95935,98146,45849,191148,71091,0,33966,44774,3430,1170,896,23370,840,159,184,2
296,41951,32428,246,112884,333261,136579,94771,98161,45824,188819,70248,0,33542,44162,3377,1213,896,23191,806,160,194,2
170,41301,32143,240,110958,327047,133979,92505,98164,44754,184231,68880,0,33023,43437,3372,1174,896,23133,806,142,126,1
5,40747,31452,235,109438,323005,131932,90547,98145,43919,180909,67272,0,32448,42572,3253,1140,896,23164,722,161,194,0
53,42026,32689,247,113170,334511,137298,95162,98156,45647,189560,70542,0,33542,44223,3265,1152,896,23487,792,174,163,1
82,42594,33447,251,114482,338074,138313,96688,98178,46454,193083,72023,4,34342,45218,3504,1158,896,23104,796,167,224,2
123,42027,32625,246,113220,333974,136927,94773,98166,45915,189143,70372,1,33751,44433,3353,1136,896,23451,811,169,161,4
87,39974,30610,231,107632,317617,130122,89000,98140,42843,177296,66068,1,31584,41626,3244,1157,896,23319,786,134,197,0
434,41712,32504,244,112186,330833,135215,93995,98157,45253,187872,69986,7,33726,44555,3506,1191,896,23193,835,156,183,1
17,38805,29127,220,104425,308343,126190,84752,98078,41314,169052,62930,14,30223,39837,3138,1179,896,23341,831,190,248,2
295,39591,30133,226,106353,313212,128114,87094,98112,41804,173800,64771,0,31151,40986,3247,1178,896,22883,792,156,163,0
315,37399,27675,210,100799,297704,122024,80860,97986,39167,160994,59862,0,28926,38167,3089,1159,896,23272,781,154,220,5
47,39928,30531,231,107456,317785,130255,89035,98124,42806,177768,65923,1,31768,41891,3275,1198,896,23108,816,154,197,1
9,40078,30623,231,107711,318096,129909,88995,98119,43003,177471,66007,0,31796,42064,3189,1167,896,23382,800,160,203,3
56,41271,31915,240,111284,327597,134241,92442,98136,44674,184172,68403,0,33082,43600,3312,1166,896,23442,845,171,190,2
23,40752,31345,235,109561,322899,132116,90497,98135,44023,180311,67358,1,32285,42479,3304,1149,896,23391,768,161,195,2
51,40563,30856,234,109001,321570,131491,90155,98119,43847,179708,66686,1,31861,42084,3227,1159,896,23161,839,182,199,2
199,41392,32084,242,111133,328223,134052,93235,98131,44437,185881,69086,1,33119,43813,3380,1207,896,23075,826,165,164,2
7,42226,32975,247,113782,335899,137685,95175,98170,46301,190120,70827,0,33862,44810,3435,1175,896,23325,838,141,150,0
223,40504,30967,234,109154,322195,132109,90144,98087,43856,180016,66598,1,32099,42295,3279,1129,896,23110,777,142,195,0
49,40157,30643,230,107942,317888,129827,88608,98151,42795,177066,65951,0,31673,41799,3326,1151,896,23102,814,155,170,0
105,40227,30641,231,108177,319727,130730,88969,98115,43633,177248,66091,0,31687,41646,3132,1167,896,23148,810,166,148,3
108,38560,29120,219,103549,305693,124820,84374,98017,40703,168601,62811,0,30195,39932,3128,1167,896,23226,813,166,140,1
118,40549,30838,235,109088,322588,132041,90527,98103,43651,180274,66528,3,31883,42282,3242,1187,896,23174,834,177,208,4
14,41359,32034,240,110989,326878,133248,92460,98126,44683,184532,68732,7,32987,43550,3316,1175,896,22999,812,155,161,0
249,41804,32328,244,112920,333841,137165,93997,98172,46011,187715,69937,0,33567,44359,3365,1168,896,23338,760,157,150,0
55,40506,31185,234,108694,319657,130573,90151,98087,42991,179545,66986,1,32139,42161,3321,1167,896,23255,869,173,140,0
275,40119,30793,231,107743,317971,129934,89006,98095,42946,177805,66257,3,31853,42079,3244,1157,896,23146,789,156,192,1
30,40227,30759,232,108265,319667,131074,89378,98126,43287,178047,66083,2,31955,42071,3267,1144,896,23238,820,178,186,0
12,40438,30774,233,109102,322399,132294,89776,98136,43796,179170,66664,1,32069,42518,3248,1182,896,23152,842,163,150,0
227,38140,28325,216,102917,304573,124890,83219,98034,40857,166088,61694,0,29572,38929,3109,1172,896,23500,854,167,204,2
88,41889,32320,244,112588,332000,135696,94012,98139,45541,187361,69681,0,33422,44073,3399,1186,896,23150,821,168,202,1
34,39065,29435,222,104993,309349,126218,85512,98080,41467,170523,63464,0,30456,40263,3254,1164,896,22956,813,162,171,3
183,39167,29694,222,105282,310265,126996,85551,98075,41821,170249,63507,2,30336,39986,3195,1160,896,23429,802,172,172,1
100,40114,30666,230,107935,318256,130388,88607,98091,43108,176926,65872,0,31812,41899,3215,1130,896,23477,791,169,201,3
291,42123,32403,246,113265,333649,136654,94775,98171,45825,188770,70120,5,33644,44292,3388,1191,896,23438,867,187,250,3
126,40867,31206,237,110229,325092,133516,91332,98087,44306,181830,67602,2,32392,42743,3229,1165,896,23216,784,161,154,3
284,40780,31387,236,109628,323786,132584,90937,98119,44022,181237,67085,0,32503,42830,3242,1143,896,23160,765,182,192,0
192,42028,32415,245,112752,332125,135724,94424,98157,45623,188144,69950,3,33598,44386,3314,1205,896,23153,721,152,141,0
41,41765,32265,245,112476,332410,136217,94400,98173,45462,188277,70290,0,33666,44467,3459,1165,896,23204,832,171,236,0
40,41531,32095,242,112120,331517,136085,93252,98141,45775,186000,69380,1,33171,43921,3403,1198,896,23013,778,150,131,0
106,42154,32723,247,113830,335213,137551,95128,98153,46178,189667,70566,3,33661,44497,3358,1171,896,23354,815,171,161,0
216,40985,31592,237,110087,324704,132718,91299,98134,44319,182355,67782,1,32729,43140,3287,1120,896,23279,808,158,192,5
174,40934,31603,237,110031,324495,132550,91287,98111,44140,182069,67892,1,32628,43027,3398,1209,896,23304,782,140,180,2
186,39414,29984,226,106056,313126,128475,87059,98093,42386,173354,64268,1,30981,40879,3258,1183,896,23307,829,182,175,1
78,41397,31925,241,111350,329059,134679,92835,98148,45252,185441,69036,0,33377,43976,3283,1133,896,23297,786,166,146,0
124,41630,32243,244,112049,331085,135464,94003,98152,45127,187838,70028,0,33252,43849,3450,1155,896,23379,818,170,188,0
85,42334,32873,250,114111,337489,138398,96299,98161,46897,192479,71260,1,34142,45108,3380,1201,896,22958,825,166,161,1
49,40018,30476,229,107455,316175,128994,88197,98106,43042,176290,65908,2,31514,41566,3186,1171,896,22938,861,172,238,1
14,41160,31889,241,110671,327320,133931,92831,98125,44601,185346,68803,0,33000,43681,3339,1151,896,23246,822,177,203,2
75,40419,30978,232,108283,319485,130306,89394,98129,43170,177956,66285,0,31891,42015,3291,1205,896,23172,745,146,182,0
217,40853,31652,236,109789,324439,132461,90932,98148,44281,181383,67549,0,32434,42771,3322,1217,896,23223,859,170,181,0
55,41225,31755,239,110857,326903,133848,92096,98141,44847,183583,68288,3,32819,43198,3323,1184,896,23428,810,164,128,1
74,42692,33388,251,114646,338396,138432,96655,98166,46491,193028,71859,0,34464,45518,3383,1173,896,23313,798,143,155,0
107,40026,30487,230,107636,317901,130108,88617,98111,43144,177010,65864,0,31541,41605,3181,1160,896,23292,797,149,181,1
67,41544,32409,243,111513,329637,134647,93614,98157,44622,186883,69561,0,33608,44044,3366,1160,896,23270,812,168,153,1
32,41436,32096,241,110936,327999,133825,92843,98139,44765,185431,69019,5,33149,43684,3340,1184,896,23477,803,162,182,2
124,39793,30231,228,106858,314593,128368,87851,98077,42545,175357,65178,1,31241,41201,3236,1151,896,23157,773,146,178,3
31,38929,29357,222,104980,309541,126798,85500,98026,41679,170302,63200,0,30514,40178,3110,1171,896,23247,810,166,169,0
54,41379,32151,241,111367,328267,134207,92818,98156,45012,185000,68790,2,33273,43874,3393,1213,896,23194,792,152,164,1
390,40817,31217,237,110083,325696,133924,91288,98118,44497,182128,67718,0,32410,42888,3257,1154,896,23368,829,165,200,2
137,40347,30855,234,108756,320598,131446,90166,98101,43396,179772,66753,2,31867,42050,3195,1173,896,23295,801,170,199,2
21,41971,32894,247,113336,334581,137299,95133,98170,45383,190145,70660,5,33991,45010,3372,1172,896,23201,809,164,152,0
42,39405,29982,226,105915,311608,127417,87079,98061,41513,173513,64657,0,30642,40396,3192,1192,896,23221,800,164,129,2
95,39026,29388,222,104821,309645,126745,85525,98083,41299,170827,63404,3,30535,40199,3205,1163,896,23299,774,156,155,0
250,41235,31756,240,110693,326776,133501,92462,98139,44449,184212,68402,3,32811,43385,3407,1159,896,23211,821,172,170,3
212,40146,30703,231,107984,319206,130468,88988,98090,43459,177396,65918,1,31541,41624,3301,1134,896,23347,802,180,149,1
108,41539,32197,243,111103,328231,133703,93616,98134,44240,186649,69453,1,33126,43701,3369,1160,896,23336,800,172,184,0
101,41094,31651,238,110465,325794,133177,91671,98116,44711,183154,68055,5,32724,43322,3383,1211,896,23466,856,146,148,1
83,42447,33207,249,114195,335942,137409,95956,98188,46138,191643,71291,6,34313,45337,3421,1161,896,23089,793,161,138,1
25,42409,32959,250,114098,337522,138408,96321,98158,46390,191983,71199,1,34405,45400,3419,1170,896,23200,812,171,176,1
286,41242,31897,240,110642,326703,133555,92461,98126,44682,184430,68600,0,32935,43420,3358,1190,896,23100,824,162,204,2
30,42141,32895,247,113121,333363,136202,95145,98147,45478,189911,70732,3,33928,44750,3382,1172,896,23210,812,154,133,1
54,42593,33318,250,114495,337291,138056,96336,98154,46437,192145,71589,3,34351,45193,3318,1182,896,23396,832,170,156,1
171,41394,31944,241,111629,329438,135306,92839,98160,45133,185388,69069,8,33092,43695,3290,1197,896,23142,789,163,206,1
102,42993,33872,254,115251,340867,139157,97865,98200,46993,195346,72726,5,34993,46115,3423,1177,896,23278,818,166,132,0
248,41945,32759,246,112937,333887,136787,94776,98149,45773,189279,70512,0,33801,44539,3279,1163,896,23342,805,165,198,3
107,40215,30938,232,107747,318135,129825,89377,98070,42731,178656,66657,3,31655,41759,3217,1174,896,23189,798,162,148,0
150,41990,32458,247,113125,334147,136974,95123,98181,45911,189739,70248,4,33598,44476,3364,1154,896,23036,821,161,157,1
155,40780,30977,235,109813,323812,132394,90544,98094,44095,180294,66796,0,32170,42532,3217,1177,896,23409,810,157,192,3
478,39824,30252,229,107135,315864,129350,88214,98136,42527,176108,65306,2,31551,41627,3145,1143,896,23139,806,169,202,4
302,43527,34383,257,116546,343635,139766,99017,98186,47392,197941,73924,1,35283,46430,3586,1223,896,23265,819,195,200,0
528,41159,31834,240,110452,325510,133048,92447,98134,43935,184766,68974,3,32932,43510,3335,1150,896,23285,815,184,216,0
81,40010,30450,231,107976,319184,131219,89020,98099,43281,177349,65952,0,31824,42161,3239,1186,896,23302,802,157,212,1
37,40268,30826,233,108566,321550,132137,89761,98149,43623,179210,66726,2,32115,42378,3289,1164,896,23243,839,177,174,2
53,40255,30808,232,108212,318485,129994,89385,98090,42874,178616,66323,0,31839,42043,3185,1155,896,23651,779,160,209,0
143,42528,33288,250,114115,337158,137910,96305,98161,46209,191932,71515,6,34517,45522,3452,1139,896,23346,779,153,98,0
275,38755,29168,220,104155,307643,125758,84795,98053,41210,169426,62868,0,30115,39805,3215,1165,896,23447,825,168,235,3
89,40227,30817,232,108064,319239,130591,89375,98074,43312,178444,66589,0,31983,41936,3132,1149,896,23300,791,154,166,2
142,40517,31084,234,108743,320822,131153,90103,98093,43583,179563,67020,0,32145,42364,3308,1167,896,23134,763,167,184,1
132,42177,32612,248,113467,335707,137550,95579,98171,45928,190377,70680,4,33602,44442,3534,1151,896,23270,809,156,191,0
72,39815,30259,228,106910,316590,129347,87853,98096,42939,175560,65316,0,31579,41596,3188,1140,896,23064,817,147,161,2
5,39457,30107,225,105755,311667,127296,86681,98115,41940,173047,64644,11,31038,40777,3258,1183,896,23376,799,154,218,2
435,40035,30632,230,107584,316867,129625,88601,98134,42827,176405,65430,0,31276,41058,3130,1175,896,23205,838,176,191,0
309,39651,30071,227,106675,314786,128914,87480,98062,42360,174688,65013,0,31453,41439,3260,1172,896,23103,800,166,127,0
226,41257,32066,241,110985,327718,134039,92828,98154,44486,185359,68979,1,33036,43596,3332,1136,896,23175,807,160,175,0
320,41853,32387,244,112688,332530,136075,93983,98179,45829,187777,69795,4,33718,44496,3298,1206,896,23313,814,155,178,0
61,42035,32669,246,113120,334343,137219,94738,98194,45893,188745,70111,0,33856,44534,3425,1187,896,23187,825,177,194,0
6,41536,32123,241,111666,329903,135138,92859,98168,45386,185090,69137,4,33068,43723,3275,1171,896,23386,839,159,137,0
137,40646,31190,235,108890,321709,131363,90565,98133,43463,180872,67236,0,32227,42586,3191,1169,896,23194,775,176,183,1
69,40068,30562,231,107765,318394,130522,89020,98101,42834,177893,66123,3,31706,41823,3255,1132,896,23287,791,168,204,1
69,41814,32409,244,112891,332575,136614,94012,98122,45729,187186,69491,2,33554,44141,3355,1140,896,23136,809,171,193,2
32,40841,31412,237,109911,323662,132497,91321,98090,44077,181980,67690,1,32412,42916,3328,1172,896,23302,811,150,153,1
22,38062,28397,216,102645,302406,123867,83214,98003,40067,166119,61737,1,29618,39292,3104,1201,896,23160,757,155,136,1
204,41663,32420,243,112095,329149,134657,93631,98133,44687,187117,69662,5,33325,44066,3455,1182,896,23210,861,184,232,2
44,41336,32066,240,111367,327970,134485,92462,98154,44740,184261,68637,1,33139,43707,3358,1178,896,23315,815,156,252,2
282,40758,31397,236,109483,323338,132110,90899,98131,43745,181322,67557,2,32312,42618,3250,1196,896,23515,818,177,146,1
191,42562,33156,250,114313,338090,138234,96307,98176,46505,192052,71569,5,34325,45281,3388,1199,896,23313,780,168,151,0
21,41571,32092,242,111995,330345,135334,93222,98164,45375,185937,69001,0,33156,43771,3234,1210,896,23261,882,153,149,1
67,40657,31274,236,109468,323857,132807,90932,98139,44141,181525,67429,4,32456,42737,3257,1180,896,23233,843,169,208,3
559,39714,30095,228,106856,315515,129106,87858,98104,42620,174927,64994,3,31078,40910,3235,1197,896,23404,766,163,190,4
```

---

## Appendix E.2: Independent 8,192-Window x 8-Claw `F8` Entry Sums (`8,300,001..8,308,192`)

Exact generator specification (`8` evenly spaced claw indices `[0, 112, 224, 336, 448, 560, 672, 784]` per window under frozen `EV_MAX`):
```python
CLAW_IDXS = [112 * j for j in range(8)]
for sd in range(8300001, 8308193):
    # Run Attack(win=WIN, oracle=_o(sd), screen=1, wmax=EV_MAX, dm=Mach())
    # Capture (a0, a1, u, hi) at each ke() index in CLAW_IDXS; sum exact F8 entries across the 8 claws.
```
Sixteen windows per line in sequential seed order `8,300,001..8,308,192` (`sum8_f8_entries`). Block SHA-256: `b420e6bd9bc9ee9aee2605f5f022e52fcfc4bca97999d74e513e35118e03ee4a`:

```text en-8192x8
29069519 31421765 48607137 27345789 32832618 44974624 21961284 30013672 22009811 26981955 35338921 37796494 44614897 26751161 34947025 29854040
32029873 30288390 43083928 33415913 35610877 31704804 40345462 36392995 28296306 36443904 38576037 37282933 29687362 49482874 33357550 27811803
42370628 32881414 33286557 35057423 41534181 26516693 28382773 27197356 42977871 34990065 26475337 42879112 40921821 23981382 25932329 42562558
34733213 34503319 26687649 45337169 38152242 28636203 31923849 34683287 39837846 40910603 32268604 22041076 24452760 33581352 40265442 34054962
39678716 36912486 32269504 39301180 29499718 26755966 40001517 34957923 32156153 27324778 27749440 29599671 37610126 38856592 32422080 36520477
27459602 35587868 39464401 39091689 40612387 40611091 37312934 36233806 38665037 31177646 25123497 31998784 22751611 42512318 37567772 31904047
27302607 41493031 44141945 29404238 38482673 33986324 36224688 28353099 40604867 39164496 39274615 22533931 50045027 29770462 36901657 24370800
23122920 38222095 36292661 36626524 40780284 36524475 35262616 33045564 38551718 30610312 40232722 32320272 37258152 28605403 27365461 35829411
50381405 33421854 43510113 22975860 33434522 35827042 26224481 43419404 36844472 41831944 43171270 36568270 39007563 28034071 22957713 32469393
26883569 29220511 31664509 22367678 36365523 41859685 39853175 41059172 26232036 44818044 26063072 39731573 28125738 21455744 38041449 27015831
42212559 34618334 52006862 31706322 33390016 39868168 41713720 47957418 33726882 31663321 41606465 27779685 31891316 44330744 29007914 37458853
39757032 41564219 35531754 27413473 28284777 33320061 30495149 25051001 43347309 39082176 30211702 25566492 47031526 22364312 38464716 22696718
31231153 21640027 22803236 38838355 41670865 38441508 39577236 29837315 31439643 42266508 38466184 32714932 29433832 44484874 32854666 30170803
32119031 23793500 39026523 46807036 37448873 43121306 39098363 43849269 41073235 42552316 31342299 43567645 32477900 33780764 24062132 36969783
46610427 34071805 28725220 26720308 30832252 24350353 32120988 29021948 29985984 30663568 34439461 34436605 42928222 26722197 39755885 39725328
46926715 37308514 27593296 25909660 25772486 37656529 38206037 44001360 28128997 32485797 39029989 26977801 53303360 29496887 44676488 40814482
34222288 35135205 40132204 34490418 36800582 31926288 39067761 25041467 36241220 36421932 36585667 35850610 33911025 40538255 41616114 45915368
21853721 28569116 27804338 31854091 27900597 37859432 33455238 34144314 46698073 40281004 30897261 29377787 42869086 44419129 37387322 36139316
30485920 32004609 33329218 31236827 43861927 36054037 44703346 24166017 38397424 39479273 35794244 35818717 31627751 34503315 29198075 42267098
33417493 47806462 43311565 23526694 30013097 22271163 38219183 29691203 28468808 23752972 51505270 36823716 47405866 32582269 38733011 32773873
29326552 32340417 33638609 43970750 38470671 36266976 50006534 44257359 34271809 44941099 37337725 41772911 32060859 40247344 33449565 32918428
35417174 27350644 39769134 18581499 37141701 27822463 28353983 38693832 31615893 53171451 38509707 26271025 35646070 37028068 39820300 30661837
33798991 33652894 38001712 31203155 39248418 44144889 26054369 41148519 34440855 27464928 39942341 43343621 29659691 21634421 28264320 34061512
33606796 41381852 38977965 34652173 29442917 23085115 22167852 24250580 35341051 45374231 24671038 33587844 37619501 38149586 23084915 39861217
41670916 32828741 35407207 28963032 35046273 32950612 35612865 32752038 38209584 29534789 38052098 32988688 41993585 22925363 28661613 27998914
30192622 23428970 28442043 43999012 27647583 27942479 26862453 46287437 46200115 31790250 31936749 46937087 39537366 38557631 32328776 39396776
53025562 23808497 22619906 32049889 40286035 38941064 34761873 45898704 39568145 29792936 42883316 41851960 28471006 37246868 26084497 41395321
33273840 24626839 43429555 36987611 23366378 41498396 28294686 38171434 37981603 18922396 27045251 41251313 32928790 36596923 28548631 33720452
32218003 32910012 29264313 44101153 29022413 37316875 40160044 33560200 41305740 38920756 34334952 36241473 32515484 24319510 38526718 39060793
27176915 28253277 41977081 46278127 42434734 34037865 37145151 34969379 39482274 31933463 28843738 38425507 26715339 37628785 43261218 43404938
35719961 49482096 26287707 36164481 27556598 38187899 38685535 36146930 28016467 41674286 38921341 37953544 28216850 46797921 40221739 39604234
31733666 31098510 24229336 39005889 41632696 38792179 20423963 46440461 39086801 26900830 35694534 34080527 19432557 41444884 39881516 38500578
42755413 46480963 56489525 34832599 43391500 23699370 40180226 34054452 33489492 42548571 32595857 40769754 37369618 33745635 39677740 35420332
34009228 24546915 27908038 37972002 34132495 26562565 31889757 28272172 55087829 26685779 41543986 25976125 34197518 44370526 26860308 37129740
40629895 32545417 33654211 35518543 37746904 35434480 33006637 45476925 33867110 32538606 36162999 34514083 46252551 28444581 35349165 34921739
37239145 36495285 25083827 22915359 37876709 39630706 27593250 32748089 25116940 34579283 40613540 33581101 34483076 32405040 33500558 23977716
30107989 43522505 31295155 31091177 41663668 32966506 24829811 26477784 28917605 27940493 33613925 50937628 32884584 41107630 41869183 38678208
27857414 40321419 40952007 38314349 43036189 42907967 24722919 40740108 43101933 33010500 36466205 39608574 23125917 24367721 41959409 40417486
34468239 34419110 41132235 34592055 48573081 30310924 33738886 35378574 56087418 19340837 26550964 22708045 31156682 29357346 42044843 33619543
26289023 27515903 51349065 38204678 42209136 33547491 31317964 29695138 34429592 31872853 41537845 37843453 44110218 41818452 28861321 34412456
22395344 33590553 29099479 36602522 22783756 38653719 45625332 40405285 38330443 35150888 26846051 28250250 45965393 32236179 20415527 29988903
34557521 31041872 34738120 38301521 51423061 33353268 18917387 42820913 37868576 31393794 27644058 19404213 36686105 39578580 25408066 32000271
34655071 30390801 29172799 34566404 22709902 27895280 21448370 45586406 47121963 36831720 31678131 30797420 38906620 28020246 38723146 35783572
38342934 18793515 36345161 23608353 33493822 23211880 31693981 33276340 35043355 34983096 33276673 32118354 34476908 41232307 37833846 50097031
33507682 31414396 33877331 33254834 31564643 28550270 38174637 38248312 23134661 41123803 32998612 46581633 42284357 19421138 30109687 29963881
27002827 27045871 41187209 36190500 22881776 57445116 32917877 34317874 38823179 37750238 37498819 22585876 30507954 42549787 31432024 47616358
38158510 40300003 41840200 34750959 33012678 35876606 31457189 39342580 36937863 36035213 39543160 32678616 31992562 35620451 26511683 44965421
28839594 44271930 44918687 34063887 37400242 31410520 33329698 33369206 31880922 29851648 32326605 30460239 29070481 33450045 43270112 33868301
34517507 32005495 32398284 32802428 40240932 30725836 32073609 24608200 34434125 32095415 40908497 36057995 23706308 37774477 37417067 28629811
38859111 30817335 44812093 38074503 52900026 34114160 37029870 43051020 34021016 37450344 36495862 39128437 31967544 29142980 30982858 28619200
39602809 35815870 28782121 23570851 39325249 33422133 34450990 37864145 38636761 27603138 22884281 38369569 33791411 39795632 29430815 44120496
44302513 30576608 43055207 37738092 34174505 36000524 27530895 37002372 32399002 38045130 33766996 33834179 30021277 40543757 27210910 30399715
38040774 29462631 32145964 42168403 30282634 37412016 28675316 23228391 22784357 36852074 31665871 30302724 33158667 30817295 33977934 35540283
35387690 38129762 38840691 34356057 36523660 27312810 36749048 30721377 41716564 27224577 34040528 34166695 44010762 38469702 25541726 47992119
26915438 34579069 21478196 49106200 34133607 32365856 33212116 40797845 33311053 43494489 45995773 51307840 37880625 33381518 32515004 32671438
32607260 28921876 30996390 18318552 29103364 42352159 19923810 35248309 35472400 25105449 28849988 32105897 32061325 23286213 45174749 37031071
42180667 46028832 25002562 40793093 53010816 28262131 34679530 23260311 36933761 35522355 32116787 26965436 32569231 37714162 40417662 35944019
27333798 31588205 39746898 22480544 57045295 27574885 33056733 34658989 46197823 38684468 32850538 19486155 31334835 35000879 28759678 41464397
29417028 26557365 39275463 39040730 42687748 36336819 31659757 43249618 33564901 34067913 30742711 17790251 34525945 28852869 39201556 24177902
33659454 32354436 28391639 27932803 29844133 51372035 34598971 34765426 27857642 27227272 43633263 35514037 22521461 17742860 29806419 22276045
40165158 40711005 33452372 32876139 41911044 22257048 41913981 35520506 29729820 27105703 30980641 38704843 31432552 41189540 33640403 25328946
32929866 29105864 32227222 28148548 23779653 29147347 38928840 43154884 31022320 44721549 45623825 43015842 28647646 49172747 41685610 50645558
32308412 41173197 47817835 48550090 39118643 38505192 34655328 50878060 31649307 40144914 40201241 26275563 37469752 38270590 23722431 31028327
48419447 26788947 28518608 39060038 22740897 37625824 43258591 32888309 34083626 38254618 31016839 34596035 38493688 47660745 31595234 27958956
42822382 38718259 26632466 30692630 31878335 36506432 38272303 34468322 32463646 35333012 40664891 26826064 45048038 29096618 39802184 32363216
33036135 31779526 33741326 43117883 43179958 28182298 42486974 23618657 32060907 24354525 24056906 31055243 34598080 24616291 26581392 32464491
23602784 40205792 45314892 27088433 45799228 32416822 26712380 33119468 36174827 38309605 29196887 31727684 40102284 29127767 43067453 41289397
31243592 36105272 35933681 32151996 28642259 34051201 36154056 38270349 37181383 48030351 25146117 26676887 42405207 37131376 47674223 30411209
27130811 31723685 41668309 33813170 43211779 31481102 35059259 25408754 30479671 35502713 33036435 33405663 32689713 29032171 32888534 46091278
23488229 35207677 34281534 38256300 23314160 39894290 36733130 21920429 31386392 18841019 38096331 36963833 34810104 21672024 39025849 38457268
22658549 41683679 40755662 28590714 27907590 49359964 42219711 24579557 48267855 36068111 38488587 32501930 21985725 29813815 35059819 33539814
40956886 44041020 36740546 21151012 27924903 21567562 31654547 39775891 29921534 46182063 33657719 48590854 36596830 21321258 31971622 50654164
34351109 34566230 42145231 24056448 32230691 44686968 29064397 40086658 30088348 33272784 43422412 35459842 48075164 34871509 35080020 46585514
33470025 39866911 29988587 33995770 38473493 36256825 31044621 38047341 23054547 34562484 30516635 36439471 37196422 37195945 42851059 29103893
32531764 33074499 48786092 34330811 30529045 42238099 28373217 34476582 29732436 28904030 27744328 39003113 46038782 28508562 34542833 33243712
27766598 46293462 37630225 33938727 32322859 24480780 44746355 42744778 36139026 39683510 39135817 38389965 42030948 37351357 41941377 25543833
24591313 27806620 44473229 47251138 29164035 31424497 34044655 43041331 31755297 28124019 32438017 41302748 29986891 37053029 37477406 40335542
30953304 36021721 37906273 29965471 34563666 31219810 32259138 31157050 45223656 31151086 31688907 35736975 24558684 42434376 28206774 49782244
32244704 41252648 40538794 46196721 34599010 41062182 35212554 28425099 32770180 40631662 35795685 39515253 32478450 38884017 40650310 32673524
37221280 30305797 21380580 43033845 25905132 29644748 30320780 39920365 23397451 23237407 39444050 39242083 28502346 38076554 19705215 24299131
33269619 35220967 41334913 29448107 49257761 34933177 33703107 29140950 38707706 45372927 30938752 24631743 37328347 32338741 35550376 34377623
24085932 28218085 22342007 31218754 29471182 30257557 42837347 31784965 27393935 37487378 28837649 33171968 36151703 27826579 45281774 33740911
31998521 27610097 36766292 27333081 18473460 34855253 39561923 28672052 29407923 34366420 28171504 32757114 33610529 35702521 39151676 33708181
43514356 39006599 36368804 35914912 33416980 31730056 39664439 41502062 38333273 31768520 36658341 44774826 17650860 42423879 29554612 28493922
35751268 36388504 28584492 32314468 20913768 26079258 26776879 36465770 22741819 26130542 24589722 42067606 27511179 33142806 36955189 30753682
32009805 41584042 38009234 29394592 32702902 35657790 22520742 38908208 29194274 41105060 29703663 29403788 31962825 34283608 27723347 29970161
53860034 39847891 34223639 32513709 37162140 40565372 32823598 28512252 23011814 38965124 30667346 37982344 40524926 35270375 27915470 35151546
38327623 23316475 38196579 27823880 25240316 27448491 42820231 26986515 35612596 32594475 32640799 39958482 35444969 38207955 39035195 38217580
45370415 31259502 28642190 43070670 41921977 45101575 43042764 36345579 31877329 24494933 34383315 30297155 25195029 35672147 32965521 29935721
36188292 29274358 36766758 34485657 25320860 42395144 27215891 26476678 46345334 40619899 30407647 44813644 38910021 27697144 37532109 36757373
40970043 41460955 35985331 30074199 34351716 50512555 27158669 46389528 36328859 28183738 29866296 33053210 30497790 38737638 41176753 32524883
34500102 29754877 29350632 26732180 38375217 41092113 34156445 37344432 32271608 28077671 40965366 27818242 26056800 33463279 35866232 22901471
34454138 18525447 41205106 31191264 31328760 38070481 25565288 24723893 34324001 27215224 35741423 48527997 24314215 31272629 33828087 41987930
30197259 46921538 30960575 41383410 34886828 29953226 29942249 40707066 30708907 36409205 34117061 27905222 37913851 31677555 38835569 22515889
24712984 25815157 49315744 31371079 31219352 35381934 38010623 33606890 22928618 16436610 48263908 40461109 40763979 48466675 31041830 38445553
32262701 36121946 23313545 52032899 33338166 34386087 37018700 24726404 27719537 44718601 28013308 44515243 37245706 30704835 33696618 42843743
33748887 24248350 30238276 37247002 33677821 33967377 47542037 32233061 26572972 37958349 30014115 41906947 30164802 27908640 27688645 44128253
25093945 43000803 29000052 28349795 35313566 40704948 30035015 45052192 35545604 28618518 33991636 37681501 23127632 44970528 26638323 53483107
25778149 32619220 42680182 45553068 28423527 27681387 25154345 33221233 36698115 38595808 26128859 22427534 32812770 39265828 28118527 27871176
32822067 25937616 33448379 37056842 45788824 29448176 23809437 38223230 27822055 36644069 32428407 34720284 39269397 31361693 32339366 32289099
24021496 24692572 36279870 31760711 25730474 25872872 43646689 52073147 27590709 22377954 29853747 27565950 25545759 38246511 38887497 45753507
39132441 36035978 30915132 29188581 42066833 29458298 32013080 40248109 30795133 29618593 39776438 24956675 31935168 37028137 27788122 42164849
30465706 23364796 30953987 32656366 33248803 34819904 49643398 32384347 30144195 33616170 28074265 32113530 37527385 33251305 25813917 39510483
28382251 33977153 35444582 38335887 33822302 38092978 32060964 32926576 31680050 37255447 31806514 43068150 28513738 36544005 50448128 33461145
42558723 37766377 23147194 39070335 29134912 41471790 42151612 29600950 42488368 20112214 41543822 40814074 27616863 33857610 37438263 31801886
36835440 38556961 28251039 26961290 30592622 39281243 33896145 33855220 24615536 48536992 30958547 28276315 37446489 27617515 45781699 29367157
37698193 39410826 34170637 23013971 32184600 33479234 32435357 36202854 32033519 32351163 31249614 41906215 29789287 28771478 35062595 44558424
29723141 40251623 22960769 38210837 34154467 34843885 36477058 33365468 33829055 36029058 34924996 32460378 40036159 30528119 38787320 30203866
25691801 27487766 40266204 49362685 41670236 35874290 23368844 30180866 38720140 37547430 38158534 40743173 38072398 30810017 37008956 49667047
36569856 38741741 28307281 33683614 34501798 30205426 30326438 28118599 41415114 30257261 30462101 35394274 28974695 19947615 34891439 24853953
40375247 24133158 36454196 44534247 25996494 36961137 43692027 42726988 37538323 21751587 33836310 35673594 29866378 25615743 32163188 35179517
35618189 40694110 39081070 35450573 33801254 28507483 32883738 29575449 23098267 39565790 28843147 38642654 33597315 57301482 49997164 37063164
28565708 31377457 44362712 40470715 29938587 25307883 41072525 35186062 37011366 39735712 37981286 31706885 39261899 44731170 32889644 36146323
35959800 23416051 30798554 39142113 22294261 23110625 35715859 28134067 28972381 26102529 37228165 35966716 40031359 26776915 33476277 30941348
29861335 47257760 34605101 35809101 40035433 32866518 42005739 36374169 29238060 27729335 32111743 26940566 27910795 32229101 23770917 28808561
23748197 35336888 44125047 39700947 35749667 35607135 30452367 30772711 28228891 42367860 29965445 55287535 30013956 23670776 39069964 36141954
24902705 30583657 35583512 27766541 39938401 30464523 38278802 38941076 37672242 43930484 34883245 23599888 29519798 27011118 35791010 40585486
39269669 26599206 40494076 29795086 22025693 31948950 40820265 43372198 46083935 23616613 41042567 55620655 29730277 31128216 42781992 34143571
38359792 39081248 34800687 48485154 39922544 18671084 31868047 38060391 27058519 25605896 31100838 26606557 41777402 41989993 43670974 42923987
40687033 30426487 23348693 51652978 42614086 27573976 30177773 33478235 33337522 34064179 26535366 52174284 48892041 47709490 18255904 28938477
42943919 33703024 37690011 27446823 37318501 36377866 28402573 27108007 29385887 34237750 22428311 23935748 42771263 36224302 44958894 39921763
29414231 35263152 34180768 47424423 28847036 23050739 34180362 29517971 43126753 22095493 41285007 45413350 30838263 43845675 41538548 40650589
29390951 29562251 39189175 38112126 39527896 39720391 20270964 46233021 43821139 49491056 23236426 37045194 30597639 35821507 45319028 23813799
33771524 33625704 45728902 21876850 31591090 48358934 29858694 34538818 23060473 26838804 40209763 35733832 31829608 17279264 38086871 23061466
31697048 27998602 29127398 39179230 40857717 39879303 48012213 47344925 26823689 29765622 39227678 31346952 32053179 29662115 44186494 25250810
32037551 24821973 38781520 32109863 42257454 35367303 30496741 20553856 37294410 22050478 27410076 21399254 40420321 25119814 30201633 29265632
38910443 35049654 28110760 58432456 27763219 27743859 42072360 36102077 47210410 40640208 23487149 40829610 27184488 24442661 38676658 33187723
34426792 25754597 37778228 37566925 33040941 32190439 38488509 34137059 33051435 45423193 44392699 32675322 44135394 33559841 43877956 44597428
31170541 42360855 43309462 41374538 50633638 43305699 32184684 28521400 28480019 31978526 41431300 31634760 44780832 32464021 27512638 23066420
29346486 39712980 33702458 34388596 38787280 27277582 37873681 36799701 26891923 34584796 23227912 30693627 23859194 20927230 26683484 38691590
40644238 34533951 30236708 37316006 36124164 17554385 37961843 43687001 20959795 29434979 21780890 38464590 30759568 29517040 38572668 33318942
36135561 22694351 36445228 25083095 35205101 29162243 26361778 40278302 43884317 45677843 33578374 26586596 42857361 34089853 38253300 27442767
39961349 19237530 33237312 36279785 39946039 38101085 23320785 24604553 27499231 34881292 19969896 44489316 27470715 30707361 41389158 22134865
39543127 42740493 46390373 31050230 42249814 48168760 34646350 44186483 29647350 39118866 26566248 44096316 36458402 27706973 42934043 43759412
41025469 34329377 23425102 26551283 33513396 32312050 42707437 41072627 30311790 36806940 40726515 15834341 40163192 33403042 46462513 29394456
33863007 35067947 33396967 36792641 35039218 40032670 38085494 38054921 22535588 41553579 39629818 31575874 25114398 22931321 40045015 38407599
28268310 30273827 46598020 30853952 30931744 38755323 34962031 32814854 29763106 33951011 47323446 30770366 41692803 36646164 27839249 33386931
46486543 57808850 24036150 41588698 27953647 40511854 25534706 33900143 34215280 30667611 35263061 32988031 33480449 46344998 36308265 31834850
40844621 24343391 34640705 29131664 44841884 36195621 35224020 26876102 41166449 44001912 34088976 30916256 42072211 35030825 30109759 27603362
23864719 46323631 31288012 33516308 43230675 30651810 28659305 38304795 39713782 28590823 29162389 29624900 44390390 26429271 42937776 32144791
36986507 31018034 29314682 39329911 19021714 24652105 29437750 40112825 45630868 32339398 35808230 42919212 45470761 34613706 50427496 34647028
38574542 39655029 35463771 36658399 33468370 45872042 42334420 37946097 38085971 44684801 37062214 42594325 36914288 45905725 35551474 26821048
40382645 32344204 29223246 31550254 48787512 36105472 34639374 38650312 33319003 49907976 37638098 42964579 32556809 34576825 27237794 34842560
33439930 42098398 34681772 42164552 24314123 28656013 30643439 26199154 45981609 40046798 35372000 22046474 35018199 36824590 40659731 27910499
25716083 38095911 27720069 23338899 53079246 41082495 38650324 32796281 35234142 39478823 37401203 43827932 43680655 27820049 42846778 26066932
33462717 37142552 42149913 50278935 36735343 38194253 22909717 29217056 37767200 18310633 30038138 35351405 31673459 36584539 35412211 48217885
27466859 22184250 34115392 29888138 44842239 33753566 27386565 34247966 43785503 41455211 39121958 45266709 31600322 29149500 45395038 39572471
36877198 26697553 27877879 49511086 39624629 29568256 41510194 28448496 20670100 35949696 30236153 42214253 28444694 31223414 19173482 28459814
28353118 50495072 34993319 27733743 31168060 30662081 21896062 32456030 25251322 42464554 33848736 33818126 29368422 43304455 39903627 35102914
38868015 37354464 42649809 34523964 42767860 28155089 26026007 46477959 35900503 35151413 31685170 40506791 37120593 46730854 24314555 47009764
34804928 37921101 36943406 37774739 30855060 37901604 30525398 34326951 31469327 30194452 39026155 39378568 27356675 34264382 36991039 22062848
33301997 37488280 27587651 50287473 45543187 23264467 35372386 44795951 41093158 29996134 38320193 35700613 46517794 41041180 32355974 29356965
35173797 41545116 30599011 29777143 26709030 37603133 31398891 28164264 39742484 23445885 46045174 38707095 33539717 35806048 36425124 30416050
35882536 39017512 31773145 39174841 42252007 37649875 37110293 31032403 32463138 49430767 35442966 32721180 33880172 24916323 37418790 27902979
17831555 32403600 34901644 29693133 23461663 49993982 31183252 30239994 34386361 25154079 49736111 37552878 40387686 33340261 33357328 40030667
31142450 33993862 37916934 29877063 35872924 25491310 23886479 23135537 38469194 44305773 38547546 25131645 22709682 20175833 38927959 37932837
35007499 38145623 34073616 38163985 26657318 39989096 46508019 24202175 22510027 32586698 35148128 33543283 36767299 41548355 31492203 41596332
46812921 38838634 42450975 29796704 33592664 26532974 25220160 38816321 42894981 34251138 31894430 34995525 40662305 35235468 41380463 25635560
43281402 21044701 33086893 31247537 27287559 31976982 36230802 36436058 31969956 29405905 45003880 28550189 22100592 19621871 47059774 38034857
33096478 23342314 36535549 44946073 34185384 37127038 18499816 25357360 34644732 30365342 41666869 39452877 35878371 26128527 37776872 38774461
37450928 30745885 35388472 45399379 33743033 41513224 35913850 28558419 28884228 39880229 30039683 36130376 31372409 35807565 35096543 28686392
51539374 32880445 27160199 42499743 42689047 32212342 45410466 37524819 44365953 30212449 39454540 37591704 19585578 28609268 32614174 42623743
32871374 31238571 39850161 34166303 32116368 47540972 33113921 34847664 25081032 38496549 31482592 27535687 43276055 23173249 34118389 30934810
38636001 38813404 28855750 45324942 44745933 20808387 40845883 28550137 33849713 39925310 41030221 37509226 27563922 33245860 33646006 29449578
28733820 34890178 39602757 37126173 27740451 36212235 39234922 47164553 38163472 28329098 30899980 27370704 27303696 33852616 28229814 27544466
39366143 41749974 37482263 27004307 36096336 37187951 43262368 33470323 29980785 35077660 35362679 39663926 23940512 30640325 34965899 33891699
37536925 30685562 28807659 29737166 29936729 36669434 37590534 30982410 38624422 40838557 38910237 30361772 27934572 28723321 36395472 31377910
38711358 23584306 39081276 34738175 40128566 33507692 38393947 28022399 47478079 36985946 41968320 40976357 32004868 31992682 44499772 53575848
31452139 26334085 27457554 38227762 30061755 43409702 29573657 32978180 37200970 37630554 26874909 38469614 34181544 28762148 37641355 38555898
35681480 35890311 39024159 25399296 38421717 27930593 26040518 33238970 44899933 23331208 31556774 40916320 26950364 32452443 33976118 29481757
34111938 33675333 43235279 33923949 32782209 45814135 31044144 38094864 38784203 46575812 28079082 40422971 38767032 38168460 33766711 41582796
40788800 28590541 24618211 35191434 44504725 27881367 43633262 46612107 29088023 39715847 23450305 38658961 32765894 38614711 29243145 33056195
39201192 42387843 42132049 35949653 37634779 35977683 33178749 19603642 44981946 38190431 29867971 37799237 34903481 33814544 30249017 34072301
41204720 40289571 41363835 23883816 44243097 41402174 36767434 37995442 26644560 35754716 39007949 39144224 28795454 40481939 35866189 40199082
22629788 30433831 40538426 27216529 28942478 38688012 24773304 36831289 28008301 30563523 47600760 39020152 48697452 36130739 41465010 28370333
28965107 38442833 32406598 37685804 28185653 43861294 39658381 38172859 34616018 30350250 46690158 39163942 33328947 35043182 26831739 33784600
35296209 26030159 48511839 24125429 43955468 38520352 38393965 30208455 44403804 32792334 24682603 46719281 23248266 35111713 31158686 33686023
35328015 22507911 33268139 30954916 26085243 25645557 35002212 36685223 26194009 30941633 32270940 30876710 46742883 34904734 27434450 38806875
48874602 42630479 41666642 41871977 28036910 23541892 29923426 33996519 25963003 31491505 23681519 36777974 27473169 39255329 34263557 37935849
25808818 28636478 27592850 29080084 33720234 36812352 47298247 33191137 33951796 34323211 24522315 36513015 34216241 33676314 34684273 29563999
39400792 47810732 23040215 32035463 30988107 50470473 34182695 24010244 34447217 41886217 35979144 23234514 34490014 39195153 44067948 24831065
37626530 39763242 32375695 43456154 28723916 38901158 30528903 38808817 39957753 30289035 38341257 32256022 34127287 38790848 46886343 47834163
31193824 26995826 42726808 27293410 38525402 32090166 40715123 41864496 34274024 27188375 44659705 26749474 45790517 41027659 38098392 41848321
48893522 38400951 24957036 52335647 35463433 43913333 39818667 35798362 33119063 37863941 41050395 26603280 34572074 32403329 30180948 39856376
40897561 40697385 34939827 36171448 49085851 34317967 37933326 32418977 31990676 46946524 24144709 31684162 45997579 34259188 29429832 39869399
25298131 42889126 31035786 35136090 38072143 51586846 27840576 31358619 39897293 38702156 36150085 37247488 28838456 23074161 33481730 30365271
33432800 48007749 29294423 26975287 32435627 38879919 27725676 37137940 35172439 43205375 31676286 24805254 22363750 36895677 35794988 29395864
35750272 36012614 34597396 38783248 38304374 28076392 21430052 25332803 38419686 27766885 32460922 24500726 44240964 37042474 38897711 29236689
37911109 26751766 29207293 37718558 29057588 30703691 41507317 37298332 22175563 27411782 48670978 48997940 38741400 35871212 27105219 32510576
28766967 40289830 29788626 28252542 38463448 39912038 34940257 41874546 37351661 25297269 23474947 35970112 32585904 35507142 38558412 37729438
38085966 32640117 27079416 34138259 29754246 40440330 35270974 45160530 32904419 30159851 25240777 38629202 34386593 39808744 35598662 46684009
31899889 34070025 33589933 33128791 39410907 19255867 25843408 40382484 34537970 31523399 27021254 23663691 22732466 44121860 39083534 21498022
40021187 29029336 32577734 29970764 34751883 26233257 28183843 39242129 29089293 28209882 38442252 24737261 18596594 27176425 28422171 42439455
32714308 32981059 22130845 38543191 23112952 36176477 44309019 28084802 28074252 43340096 31486588 23012778 43831209 19493672 21840749 27395365
31771212 27708505 47969529 35111997 38786865 40001764 29275115 33468344 38842567 40932104 37508038 39792631 32513083 38182354 34953282 27284944
30683839 42672790 37126153 29457610 30801629 46533717 37755529 36875881 30455934 27226768 17083642 40708958 30727386 54863353 33058447 43712775
27977984 28866726 28082259 39009173 38082430 37980127 31688315 31945296 42804182 32469422 23462711 38547380 36565762 48635946 39824741 45388819
45925775 38822892 30167507 41108366 34298683 31731392 31472560 33117367 39105667 29106101 38996819 21735276 36328253 44104716 28790687 43534878
40243549 36735578 41483689 34512492 37966001 42371240 28294812 33305447 37451692 23595136 30052679 33523697 49516754 34168979 25186521 31239290
27971554 45176746 49706918 39577049 34757469 39770222 35278577 21550413 37906600 40423872 32726095 37993711 43412512 33477682 37946741 38143478
28428527 39059848 39335671 24955648 43838324 33433568 37044401 50351293 39909014 36794287 28267875 40790046 46665137 31501494 32149211 23819174
28810505 32718310 39681936 41252538 27137852 27861504 38757750 34804556 31728665 28198737 45830046 38821128 28747382 40290322 31258053 22944102
38306257 21838158 46073440 48025796 35733857 38471682 35871130 36749814 28589064 37747236 30813724 46068203 51085910 27063133 29985475 31491530
36982255 31546703 36885663 32287566 30154839 38480435 38744125 31066445 33042967 22347251 25967986 32989461 28357048 41321320 41967408 48542149
36828535 38390567 32819632 31094776 32269129 31519544 46512248 28741530 26886237 34609321 27180631 39501112 33831133 29455559 35815120 47525644
29386368 36856464 36725842 36206834 43068236 29955040 22999042 36569406 42371196 34309012 23668795 16675084 33354923 33432496 32816109 24718482
36148842 29363905 33409742 36690232 36965149 34625252 48161683 32581433 40512095 39110791 26284038 29950104 40300313 31540649 41091048 32705297
37500046 38979930 40138507 22029781 30380080 37315316 44806807 36873611 42631313 43213908 48191270 39441847 41937591 23245592 34914957 39626173
37222116 45820978 32058284 21820489 41571599 26775162 42350141 32666124 41220495 37866575 41185822 43103802 35494008 41481341 41228759 29564143
34817356 45261836 33887580 36152767 26285634 35338294 26773235 49571194 30068009 36325354 39469158 29134984 34580781 30492064 22492389 32378678
37046731 37859926 37901954 30018058 31575362 35668454 42551700 21819178 33405620 29407924 29825743 45719449 35124366 40616215 34860090 22327561
30916141 33157970 48404827 32623146 22821168 29847261 27279461 29890755 27805004 24199064 53093610 41675970 44474671 29219593 33228817 42544593
33564013 27338156 40436260 35471748 37156921 45044642 25670190 27693298 41553428 32200626 37936372 28210845 26295003 32428148 44062292 38103316
31682283 35260601 34230397 36620328 39162702 30464354 31602678 30743858 28273635 39043701 31908361 37250894 31783145 17446753 40943091 35893956
33003324 41547242 24546132 31082773 22891364 33815732 46926269 33956760 38592050 36583706 36098565 38952603 25465298 40396347 44498258 25091972
35369897 34078242 37242555 37671236 30379474 41444799 39818556 34531556 33065646 30574695 37164813 21165197 44558050 20730869 31922462 32853299
31934853 32156615 28245213 30997750 32827452 27560979 38540754 23893032 21660638 36984237 50312969 36573237 29063403 29517561 36686114 32569304
30337407 43538463 40185545 46416972 44865358 17852337 47854143 25569058 21971214 23732643 27651506 46142489 31579543 25085265 42039677 37817959
26472281 38558566 26327435 38160453 24795981 18476182 37724368 22213391 32188720 27226226 37242449 33284283 32422422 24069939 40351803 39407710
33988416 35713590 40407697 18118229 38010818 37458627 40329270 23439272 32711247 28446374 36230554 27924747 22390777 31082542 23461577 31518478
23591212 31080331 42283699 32289877 33741631 49517835 30977329 36793723 36200439 44478235 36868014 32177375 32383241 34026927 33094127 26903512
35335683 37619555 40933169 41192815 39948967 41296349 35715041 32276130 28204561 36811740 38655845 36173235 43583286 32731382 37922279 47361224
43286151 29386832 38150262 37078013 27705041 24925005 40646974 34757894 44713603 31753066 37747354 31494396 28176892 39047880 29812536 34597336
47154995 35738580 34341818 37953591 33145454 41467289 30351932 19517894 31627364 35771552 34273054 36620618 29869134 29104301 27441055 26920314
27528101 51253451 36640816 36334441 43423531 19472583 17273424 28181472 39127011 34378875 32493305 25522830 38313938 29378687 27962390 33556580
29327259 30781785 35779861 40515705 30411144 41522715 40006945 39536899 39923790 22819586 40003813 34212686 40117664 27879444 33209998 24214007
35536731 33881305 36447518 27118840 28685454 36901505 27703532 41350049 43191596 32513569 35907900 39092568 18071376 33557405 40046561 33690424
35521946 19590319 34225487 23661667 33770425 33693440 33283964 44153033 55775758 35084165 27302402 50435424 28891342 36403499 38524718 33508095
34092395 32354674 44898409 32047685 39198986 22594328 32705582 38899692 29543629 29964515 28521340 31479330 35225321 33963031 41322390 36966243
29119309 33927925 29499555 24809507 32933195 22293783 34095006 31182176 40143112 41823768 23984557 31821552 28823882 33928345 22491369 46725769
26769022 48112401 43434597 44411695 25559370 27493578 36465944 25734196 33735296 30587109 26338784 39813758 33726504 31026295 35697961 31810677
35311807 38388141 32631806 38834074 35060051 34485507 21187201 27238823 33104987 42556873 22980310 34370517 34262751 30234466 42801099 23471177
35384134 27920378 32320314 39911383 32926539 42141700 24444138 33926973 21094599 34708385 42637070 35268746 29233257 24345140 50663529 34770873
24293926 29115864 21715416 33169858 28651988 36305066 31107442 24434361 36631333 31178977 50551109 35955610 29088299 36219536 43458844 35237901
32234731 35759336 40228790 41260884 27512198 44929531 30556674 31966705 35979203 26630958 36646723 46673082 45962735 34562110 44855942 38452093
25230773 23976328 30132843 31715802 30240608 41655974 45088559 38560276 41616649 26731030 33593606 33001528 38677837 38677019 55524404 38365983
36333714 42146423 23417469 25023963 38932847 28412318 27659535 49682287 28333710 26562379 33474137 36494007 43784767 37155693 44858767 46321817
39489023 39101644 34820956 45856301 37271937 30353108 30936055 32909501 39910055 29769027 19699641 22683321 34719599 45898745 42037229 25028444
38441283 37254185 22857990 28722730 30782225 50701763 48310950 47404050 48869813 29627267 32945988 25584059 45377526 31502691 27418904 23504125
23848114 27945445 33234084 35861661 27472271 23122936 25688568 41827656 38072007 32997655 34403802 41199715 35194726 29912641 31680722 29691113
17688794 43357786 41242201 37537209 32536758 36475076 44438424 27032145 41511055 38397537 43048054 23663451 40274120 32220723 26313262 36285004
45379583 31981242 38276239 27370910 29832004 32713957 33792948 38427415 39553621 30170207 47823628 23815929 26714461 38378872 34921310 39867838
27829920 43967005 42480449 40064245 38146043 33827629 43620100 30751783 26686186 42887193 37365142 16483925 38901924 28121670 36976913 35764300
31747343 44551349 26182742 40134341 27876770 44675526 37074571 41602236 24968308 24052881 38876636 42230110 36796298 38486154 33310951 18800974
27376114 25092166 23900249 27839179 23883694 37264893 35038952 37788822 33460553 36833272 19104272 34623900 26276545 30436923 35907739 30788598
21889715 29343614 31946639 30640998 34961457 23270728 34399060 28282409 49240221 33071026 33136584 28572303 35690537 33445394 37072131 27064332
26553812 31965031 18201563 34232565 29813103 36635510 54163968 33358557 49001592 24310141 31109847 47011431 27010351 38763014 37809635 31751675
23915255 44365082 45946335 25297411 23984777 29191421 37156227 40689382 36846590 38415294 39078068 28917450 34872647 42282942 34078699 37271458
41909832 20513150 35996855 27052703 48000717 23922428 36700579 31210488 23661718 25453699 38680621 28589600 42005251 37589200 44763268 28338496
49863423 27981507 28205515 27035117 34604255 39924867 38625879 32116151 23416430 28300626 50549165 25646266 32812436 34204881 42218989 39328910
33480018 38428747 25863122 33829356 45318175 47014483 34269371 41885054 39121500 22576025 38068287 28572018 29573674 31881248 40585052 33903043
34638735 38701818 43560610 33630353 32499815 39957560 44605923 43308494 28124214 28416625 34627283 36544165 30639695 17457309 39314765 42724399
25193988 28816223 41073484 42702073 37791961 29385074 27590414 36326447 27067569 37566829 46247721 17658431 23324494 31347683 36790583 48075239
41800706 25337233 33648414 29369225 28262217 36516655 27578010 21035410 35017978 34933908 38246745 36599270 38680831 40152797 34711268 45442250
31944994 29367475 34610883 38741737 49393206 34439021 18956874 48349930 23353944 29547260 31427118 35399851 19889825 42356970 38039113 39938942
34520429 19743203 33768146 48895754 29647977 28273640 41157839 50767729 44040809 32361308 33655619 32990623 44695529 43269315 38023474 29906200
38067665 32727110 37159809 37957094 33280441 24839140 39321809 29335759 37517400 43255741 37384082 29860633 27203806 32206943 43244375 41252014
29636402 39063025 34200311 40956893 26341316 26236615 34284253 45303733 28397248 43392393 40928264 49636961 34339672 46200203 18156806 28789107
33017328 32752084 22054500 30577630 24086982 19228951 21778334 39451248 42669789 31132191 31770037 36745075 28345003 27937525 17234242 46417062
33064644 41780835 28023482 33132626 27532797 30106911 20524834 39886515 29775413 32208284 20646871 41553498 34949725 24994424 38280653 36913083
23487277 39899437 50970387 50437614 34251007 39244355 30301812 32512146 37122249 39866102 34106543 39406402 40114275 35395418 39273889 27872370
38884321 22013891 31549970 33790405 47125520 32076476 27164421 27192981 33544380 24548094 49014629 25610256 27404264 35669708 42924074 36941779
34898081 37371912 21171353 49837852 39113797 41417336 29232052 28033499 36948304 48018228 37540405 29739031 26463364 23844334 39211546 41229308
37416128 30418754 33653037 23164779 43630926 26276728 23311036 30516816 33385976 30425334 32282714 35769851 27357907 34642699 33578603 32737161
47527675 31911033 33509397 28916433 31247517 30087823 23659685 42452919 32953483 36673663 27481546 46284012 45041341 30696541 40998630 38407318
26405108 30281172 28642108 41109470 26539865 32135017 38404363 38753784 52214793 35464498 33154125 34063636 33501919 29926570 35279204 34390092
31053103 37332041 43759724 29543527 32670978 18784342 28281386 33588847 22999596 32480637 38167091 37100820 42344112 36514781 39567880 31933196
35223720 34834291 26213053 36082484 39935063 40341370 30541843 31784407 42161582 42022876 40884453 34300133 35254380 33558983 34771602 38935810
29149410 32833762 29380214 28127335 29348691 44402683 42603230 37621458 41569937 42988753 35532950 36988376 38667813 39246033 29911193 40089366
42398495 41842860 41997775 39315732 34278112 48006768 38033659 42422400 41126071 34278599 32385283 39898573 30506000 34285787 28878765 29605553
41511265 39926463 44898897 45286728 23261472 40502690 30673988 36799692 41490521 38273134 37780340 55109882 18601211 29091920 33997994 48100723
32381460 23263215 35855469 26842448 30660562 39734879 24335866 29842412 27190300 18719806 28849740 24297897 28973924 38553464 39838276 28782973
41489544 34667164 28365054 59446608 36938852 27239125 51113761 40539649 28972938 39040842 27583484 22093876 30668528 31397890 21935981 36614111
45426775 33805481 33593804 33560430 49879230 45339397 32334985 32371522 29727010 44215926 40484847 19343734 23507991 43447760 43299574 37371445
30914570 40826000 35834239 30637160 43943943 30328454 36784371 22303180 31580692 27503671 27800873 27132832 33553894 36071544 39166909 24245827
26706991 29407893 33314097 33042934 42933848 31308191 32399407 28512053 31026519 27390039 38692757 34896565 32464541 29225042 25174102 18080731
32385747 42005601 31742530 35934134 31531474 26848199 33227881 39857204 36924927 22839768 35184471 28995727 31249909 38198728 27647681 31693157
34141432 38485131 26191156 20082769 29989506 41530523 27132085 30216014 31084470 33023733 24690905 23624593 29434814 35404734 26110701 23266338
30355698 25343792 29650278 33322774 33204712 35767281 27266991 19777282 36497662 31086144 30131387 43015977 24883030 32394786 22867976 31147797
47224292 28958224 23945557 19209368 22004131 24885417 25625229 33863151 36912017 30620645 38604460 35242550 33715619 30958072 30426874 22275396
39208964 24541248 52135090 39862594 38343659 38804881 29242250 33720039 36003739 22377310 32330811 26897476 38261108 28498988 42423127 24672205
23517532 46343084 30472914 35463353 34871480 43634126 29285286 43813491 22956590 30796316 25572350 27851494 41487134 41084166 36434785 32750854
26024514 38707632 32704601 35512876 36635464 38002223 38367100 43683116 38021591 24048685 24733630 42596914 33877255 32101134 37952689 25973777
26100436 20119287 22508749 39116452 38887669 33221475 39315095 34716533 30255403 31318781 36116091 33185998 30147881 38198777 42038067 32934319
39729747 28909324 36725545 35423564 33196143 52133267 32258484 33971753 29691489 44632776 30514543 27207644 30986024 44855605 22963757 40101011
38949339 37793475 29536977 39296892 29031837 26965030 34962062 31655237 27078140 39943273 35662351 45343884 30216756 31345209 24508216 26863859
44671589 44929157 30795844 38687373 23108198 24483331 33968407 28766450 39377414 39323361 33537993 36468451 28842651 17046861 41955097 27446734
40330903 26690434 33064910 27737178 30706175 33780109 44645480 41870293 28568543 23170429 18370287 41614875 32977652 34136571 34618171 37114455
40861535 38399356 38862413 37202726 23527972 24373714 32485484 32073639 40614350 42702275 39766545 40647631 38548682 30763466 34759347 38609609
35410915 47394090 38953965 18209299 30315863 34491684 23040703 40301388 34533436 39543054 29883479 40687610 28816977 37007589 42892617 26861061
29108091 40508712 31577865 32969549 28859255 42821089 28998773 49327578 30761730 36854464 33245129 33465240 33293068 37489229 31507275 26457456
27667728 33909308 34586306 50677959 34723648 29532813 50479552 40047066 36417019 42844240 29867440 37070789 41547295 23493406 29854797 35311415
46125366 41024642 37631955 43177020 33191270 38206506 35594367 30072455 28662383 41635032 36781116 41665008 27558952 28675796 40160381 43935038
30138985 34575405 26132101 36449958 41076900 29777387 27166419 35134358 29830483 39290397 32781347 28933008 29335904 48293721 34659292 30471708
27999150 23126311 32077315 27338295 31974899 43028621 27742596 27711659 24919461 35827586 44538707 46915399 34309607 30188756 36795613 37381523
30760690 37939590 29021035 23457510 37383606 45930880 24746555 45484785 24810885 38048228 33430718 35330182 31451545 33306291 34298189 19776893
48717468 33349794 30197252 38179535 26564403 30576972 32554818 28727525 27034855 27826354 32137018 31784484 30501794 23560897 39275370 37236953
32129999 36594874 41838021 34517312 26718405 47726698 33350945 35223973 34196486 30950182 37708554 34138424 29982169 48836084 29773923 41879575
29647033 37951085 35526405 42201392 24479390 43640291 38590752 16008167 36572154 23673229 36885161 29050432 23939942 32619695 45670758 43070817
23989394 30654460 27727565 36001631 24569112 34233828 41875560 41675244 40629079 31153784 34558806 29451051 33180968 35336812 29503855 43245732
35061638 34171159 33603989 32039690 35678020 39095362 48150429 40936440 24459898 39483548 44854109 34779761 29512744 36663679 40036279 33007576
32356170 27186848 24964891 19535428 22474350 50408766 41109203 34788995 24660698 36663422 25751973 37791774 34246186 33879751 32611661 34552624
48613853 37972477 22126171 34075928 23433879 49061292 32086166 46483241 34387458 20497747 32104243 32499341 46491094 37467221 33060278 32214369
35559913 26818570 25761425 31500309 38538093 44503261 43949966 34942254 19878613 30822121 37871870 36352572 35086577 28797817 29952819 29781420
55611384 31502242 27912571 23136316 26906844 28833962 25381830 34827036 35669134 29998753 36864823 24434737 32663672 34280632 32292477 39340784
28190625 29694066 28309007 39409796 32891299 27525537 32790442 30731173 32062180 29187032 20993784 34488114 39207155 32402357 38925443 32368022
46236904 35911222 37542452 23539826 35767599 34055441 21854863 32597635 45589063 38882799 30401913 21080986 34456444 34092017 43834209 40294475
32847858 30431758 31637256 31417373 35288749 41980902 32078418 28215410 25105967 28640487 33020261 30209326 28201139 29825541 28746150 42205707
38833617 28624921 31326950 30617952 38430474 33562355 39100163 37989842 33314684 34336055 37972502 23392461 34231975 38230770 26852426 36212159
38253963 38531322 34866994 29496130 31789858 31475595 35499674 39106763 17323981 29289105 44782678 33839886 34915684 35669612 25809346 53792836
28693387 28961745 36101332 38197667 32654479 39497269 28227300 39275321 51082833 43672408 23693681 44412963 29395343 38913581 43125084 33334615
37926562 28550966 28330735 26479968 41671144 33072068 48536973 30124886 28816819 37552827 34356874 44556475 32301101 44593449 27948150 38806351
33207571 36074008 40934049 39655359 41469832 39242430 25114184 17989656 17224173 27125055 33587223 48736569 23174177 33845927 27890358 36275214
24181011 24172162 27529485 39341376 39967934 23906811 32414840 41805211 48079293 28725094 33783664 27950252 21668263 28474273 36264335 31202094
26557484 24768004 28804464 28638976 22699777 37385074 25577869 37524001 34705450 39594747 24961018 34406152 40104238 29305888 35833460 44676858
40733845 30477723 35713372 23662291 42522353 32767521 40156065 26941533 34948278 54655571 43193526 33254123 32948681 29074903 43084366 30126964
30001025 39261803 33708486 45044541 33726204 44028019 30632530 29180293 23106286 32327180 31217373 35722700 32167974 34035905 41205940 27615709
37988774 29162021 34408652 27006388 35946704 35632514 31002319 33854982 25556645 37820965 34079683 37041863 25355100 46161911 36912283 26080091
39547820 44795093 32563961 28223179 37772969 33256965 38410316 41148217 44038935 29576941 38679242 39433403 43525146 27626157 33850692 29716823
35649615 32716121 38832377 51923925 36099770 33097653 28356441 29943983 46322558 23720032 22441257 45851900 46560734 33947773 48269567 45726326
31968107 30844875 37641825 37289135 38896669 30283059 28154125 32591009 37139146 31232368 21177923 36363699 24059729 35682664 31826667 46094219
30584588 34594350 31553672 26304073 38197117 36861695 46005721 37397800 30221892 41834628 46960175 38112412 31158989 32519217 27555999 26302583
31177468 43118168 23470583 28872888 32664994 31973022 28488950 38942040 27824641 37933667 34397943 32646449 23698224 43888409 31551659 30841404
38812859 39489559 39852948 32736270 28441229 22735133 24593173 30935182 31405956 24866916 37968249 33376479 35751796 35916201 44730567 38719984
26029389 41044507 40079850 30239436 27051453 23327278 26727641 33777903 46199656 37556466 27277075 36253405 29808078 44552405 35524649 28564356
35475153 33455779 34575443 28862044 47422698 50094360 50694650 29364942 32165107 38507901 45521870 38683383 34021553 34297049 39101403 34006670
36315018 28438185 35257212 33330869 35005398 45797008 28997734 33931344 32037396 37011448 25511461 35437198 43685179 48236649 30144900 30627502
34306318 27721760 34191353 39493385 27339455 41043049 31192571 26472591 34405958 37480610 24733171 25227245 27473036 44871645 19356372 25235855
28401821 37888294 39578649 36102252 30245900 33289846 32223383 40861185 37949230 33330575 39108098 23373810 33868912 31923255 21725991 31471847
33650644 34263374 31565540 33731228 39806747 47320428 19652929 33830074 25889144 42293225 39231818 40846096 40487080 48839997 44044507 35029675
42405712 43311366 45356740 33701649 29936914 32988628 35515820 31693153 39093059 29346819 44778845 40495476 40374192 50197289 30790042 44132632
44100233 25173412 32864891 31108582 38284275 44206253 29695788 40402509 37406831 49725070 23898797 26248229 32455694 27764521 35127888 40235461
22925841 52022174 39421398 39303715 27284838 33447602 22967933 42725356 26574115 34854187 33366515 32687029 30775569 39197902 29883520 33228529
40927148 35341395 37449257 35859595 23996888 35133074 39662717 27775220 35478145 22902181 38612793 28607530 29004697 45169923 40586968 32534317
27813905 37458296 37424990 44003276 38659810 36307046 37304590 28676896 21591142 43693866 41474361 52305189 39851029 34167561 40819977 28785538
37202295 31604233 28373790 40883468 28304723 28829070 42521889 22895508 34981397 45878212 35105575 29166453 30778700 28949944 25423824 35632497
44072187 35304684 42098349 26099597 33983264 39090089 22738436 37836119 33970285 29326673 33360167 29883132 30443003 21520722 47337795 42757430
33133297 44023774 42124247 46327526 44004108 33312935 22054589 24654739 27204890 35731289 30948933 38223507 39203691 37764228 38157898 25623006
19160920 33718322 27240520 33093909 38382475 27018754 28465521 37080073 33503143 25997528 43279623 28165427 23840292 31044262 36103232 24000096
36397558 32742438 17803846 38647887 29897612 36792230 44242666 25394145 35944390 41183328 36871301 24613060 23885555 22513875 43783979 36477438
30346794 31390905 26857506 40651069 27605056 31471537 34736030 32137105 49963402 27443899 21976312 28643649 36160416 22575986 40036353 28018161
29174246 30205822 27522978 33238929 33137340 47751936 40566099 29696429 45056823 30522625 32330397 41489546 43714591 34197908 23242681 28114949
33057352 38024348 35167933 33525423 22311483 28689273 35065689 37360636 29316465 35456262 38234298 46315899 37082456 32793310 32929549 22690558
27001507 39241866 43764812 33693651 33465775 23203831 32488541 49695423 29761291 23363065 39233780 40632951 39040524 38099865 26343370 36334792
32278998 46290808 17225047 30083568 38392614 30416350 31439077 38243075 27058985 38877555 39677777 29761658 29853326 34323149 37805638 25990519
22670999 32723837 26982780 31476949 33844716 29098800 29286825 26250035 29270867 31180514 43266765 34674724 38354652 40263665 30135565 25204112
35642322 33325958 28305112 36727535 32009136 36271333 34363911 30345246 24237223 23347787 37062196 28074349 38657325 34991769 32511059 34918882
25277455 33422732 36584856 29559676 38414623 28230380 31411743 36509885 26199912 39280554 31930381 34394396 45746706 30815987 34560150 28815438
32066680 43462198 31834967 39002568 41840444 29238839 26926603 32817374 23782876 53909532 34700753 33661697 43367716 45295633 39435970 46010455
38142780 42020653 28373725 49255486 37281949 23067211 37974940 23728042 37734907 44325046 41576022 22103313 20350325 35203836 40364462 32825920
37901498 36641997 36519816 37434490 35149830 26500022 22767994 27316801 49306993 33516295 30326961 23970448 50261192 32476606 24794451 28925209
27404988 40155498 38982676 33165396 33487765 34292616 36521364 25094254 24206486 29672200 37177362 44068585 28229283 32647923 37840654 31223058
36164269 40094007 29228637 32302012 23922355 30045547 31495639 37646816 53315520 42123476 23418776 30713821 27841880 37209789 35129369 27800057
27156958 35707814 29146543 31869598 32287746 34390918 38335566 27393034 32379712 29166573 25989093 48299958 32289913 43650849 28976526 33678172
22393086 45020432 41620741 19696856 36352454 33263878 20900200 33191445 39068921 36989087 30489682 19920745 29651918 42008346 31063783 37125033
50937525 24479865 35787352 35329981 24693904 28733348 42825952 34855873 24102116 30642212 33520208 42654403 40514832 50162276 20472209 28991164
27619351 41088642 41898848 44983935 32253515 30669849 31518229 28899473 40268167 38084061 39712611 34808802 26924570 33150310 37579854 44697979
42278891 33115066 41387556 32532743 33210365 22481593 26850584 34392263 39399242 37562064 33838865 31410559 36727380 28914988 22206571 38585664
35590929 35123551 29813365 23459403 34833209 21826114 31218544 40336226 43678959 34335077 28000963 33025536 33013493 34643441 27112339 34133624
28548043 44015829 45516352 39731915 33882366 26664344 22647464 27014760 39362941 36785843 37667314 33205002 41981002 34961540 32919921 26146123
44554271 29553858 26319071 28979399 43209054 34704297 43016991 41331660 49979718 34584318 24048468 27862075 42458383 43210773 34317948 41033212
31893247 43312970 37590632 33566857 50303740 20908550 31978402 43690514 41911273 43316280 40648962 33981721 37547549 37742950 18105018 36262348
35932605 50374585 41705506 33635965 34260333 24000786 39189435 32425729 37472193 39497905 29218677 46908378 29509063 32767089 32830854 36010656
28819279 35593215 33251654 29755905 33741747 36397861 31654558 55125664 34353250 37866118 44786609 43550432 34125506 40351983 39223120 41553321
34092322 49673999 30154656 38878649 28645355 42037137 36798882 26170182 36458539 31933839 33877748 48643576 45284972 25130805 38520002 33378250
52382650 32587838 36384219 39451365 41640271 37106154 34946114 31625367 32790615 30307465 28964358 34978926 30811763 17947232 22643462 35312473
41278540 38151933 18537458 39571704 22832586 26171531 43865980 36693507 33473451 27190725 32800126 39809594 42430210 42276517 33434502 33672400
31460790 36146626 46726937 24359679 32817135 41054482 23778886 28740387 31994810 30087203 31700492 48406718 37908331 31528446 43321425 19478392
41576929 31440957 28490881 51058057 41364468 42808026 41632269 27194169 29719406 35474334 24700623 27125521 39847683 25335597 27867432 34539125
18621619 42767916 39890957 37964399 39360146 31090473 27168956 30516416 35349578 24477241 26003478 37370077 32127573 27612099 37033896 39109580
31658139 35979177 43229802 24026430 24522889 31147827 33041887 36773446 26929502 26131741 31937063 37469674 31954388 29805309 40102612 23299975
42753535 28250933 30263538 23040305 35599832 36412783 36235534 34953538 32289831 27180506 36314193 28405580 43277817 34743596 58252024 26774408
30430813 30364782 27308056 27474740 31715157 41629350 30414150 27919298 35429146 26582721 26907813 41588046 29495846 32402466 50335583 38300799
37972999 39615498 30441583 35380674 38468796 39423293 33139563 28356815 34775968 37215278 40632079 45966247 37297601 32629626 30624882 45301076
21400561 31833892 43246482 28444538 33295270 31890601 36067196 46164580 27315289 34540538 35095404 28258458 20898374 28953187 27209417 44322763
32978821 37313352 34213164 41204691 38505958 32479891 34489788 21529978 30006259 20932203 30257415 31571606 31721165 37303147 27858272 31703057
40040405 34775044 26234260 41609153 38508130 34582920 47017822 32194070 29773144 43869200 33154361 44293815 34128100 27783452 36966310 23537267
25478167 44104670 34054190 18376865 29443814 41735703 46586366 33365002 26539275 32163503 28634408 26646376 27920883 37067189 30575758 27616619
34473473 35221491 25848220 31015196 46381305 34258960 39449978 50487228 40310890 30187390 38610450 27102277 40304803 37086796 40673710 36814952
33791487 22217041 40987563 31044022 34873905 27183587 27656963 28002520 33079781 32235639 37876178 51311995 38153843 39168845 29767622 35902149
48731143 27154213 23780436 18961791 27820727 29353211 35307587 26967044 48124414 21793167 42972046 29680553 22164140 35604147 30001735 33291584
33778615 37985544 36921999 39678007 28045673 26483229 36086225 34923777 31230775 25815800 29114730 17304494 28351752 33395679 34566389 33401192
35230513 26648239 31077221 30852749 33431905 22460603 37731785 28923772 18319109 39294264 41839263 34785541 37778793 35763780 43716589 45601231
31335261 50875395 46280961 22121395 27634979 39731666 36225277 31031955 26484706 29716951 36033665 41280258 42343756 28479254 26703007 27060640
44827530 34596475 39377812 35323533 35413505 35853496 31642085 28163314 26800252 27962275 41329739 24078587 33708844 46224307 38328195 34504161
21327040 40377695 22779985 23713699 28126878 40320601 41032262 33351268 49397175 31010536 30992008 29063003 30056033 32706993 39872300 36367144
33621644 29876669 36983345 49950543 37517502 40050271 33519641 36940045 31507106 21483313 29546528 28628849 50677240 39055633 29273325 28984366
37849889 29036870 21421408 25883155 43190385 30625352 51038986 28408284 31410631 28311587 27252647 29931877 27341150 29559012 43036513 37149420
31965706 36389671 36092053 34882745 24437503 46385952 31905568 22566659 34231224 32814578 36523419 30724905 27840211 52208940 25283042 31148408
45568278 25404969 30184788 43357378 32657855 38296368 37372167 30406760 29666114 39519028 36451685 32660320 29515738 36004468 38044485 31859214
33041315 48024813 41441549 35314371 39415637 39243354 27858026 25003644 37084004 31761590 32996019 39789461 31911688 36484603 36933695 32121115
28264868 31292241 41475154 38305760 34029127 41319777 37549702 22368273 36328640 35227973 39237204 26597283 36370165 35363408 33660841 21143027
35038885 37981892 53688310 38932862 22192620 35763363 42325628 34681752 29280500 35243703 37016595 23124359 33864026 23094676 24949344 40268517
40850824 33327702 32225197 41545476 32614909 45535230 33158116 24716542 24367841 40543167 28816752 34832117 40120508 28192767 37469783 36547386
33032989 44512014 35971010 26560675 25063667 39259309 28805055 40680017 25983366 31153744 29848892 28774140 41545565 28268590 34947246 42531372
43851432 40389192 36756417 38573987 49824640 41599458 36069247 30696489 30080777 42883866 35244154 30799891 33497567 34711184 32238995 40376731
25354481 30767529 46767816 31075529 35074053 29873003 38264229 46099826 38995313 54050341 29378320 33272840 38430523 37430002 17901213 24152051
29695511 33470676 26078865 38637904 23989581 42875918 42083700 28540553 36167714 27768214 34410751 25626264 46512568 19546276 20858232 48313838
42654998 25445590 40462564 30053092 29138857 34375303 44173629 35941756 27928671 53123073 33138146 20491554 37597338 32577203 35563219 39089685
33580958 22431344 36001249 33775315 30613818 39166732 40395935 24159447 21665304 27733939 31153533 31516651 33338813 28477264 29277239 49224470
39816989 32457177 38876291 30283586 30987975 25243442 33534369 18060757 47612244 19476983 36452500 27688886 36720152 33733550 31776622 30078731
32710892 35891584 28651467 41316839 35994359 27302214 42503635 42810105 26961838 22969644 34655522 45814751 39921790 35540281 28831638 35185952
35944799 42319552 33590858 44866443 21953699 39970171 41237499 38033152 17814504 39942818 32884558 28240031 32884358 37519066 33432302 39323040
28988697 25535939 18287446 38136380 41640227 33166206 38332643 49609114 54159359 47581961 49022064 30978282 25539776 28642993 26906297 32810547
34949593 37458616 33071963 37123499 21029102 25927363 21843172 48830962 33102684 35434595 30043394 29303453 40048699 30820154 30244712 35457987
38641791 23123375 23622130 32130074 44524508 30984246 31679182 30379218 30543585 39290943 31475563 27580665 33500959 38020230 43634668 34256797
45777272 38567807 27274701 40204895 30205174 36632226 33767414 35026134 29131596 23414215 41043349 27570950 39928784 36020826 18800915 37666993
32423518 35173490 33716420 36499840 28446542 38438320 31632439 39209272 27830671 35642439 26902535 22753524 35492646 46100248 26972812 33038465
28115296 44954057 32949504 44184908 28000885 40096510 37244046 28613244 44640349 41632690 45688950 44604125 23784780 39529476 28326379 41042329
30151142 30539608 39964200 29911277 39934774 44182591 30008223 33670592 27983854 34601675 38777487 17110766 44965421 37473572 28089353 28553378
18622230 38169164 37779673 33814637 44252203 26948172 53757507 28712171 34611436 28204973 36859651 29799695 45100893 36550334 45582135 22882492
21769762 36677014 36169050 40496241 19660013 35388284 41977035 26665100 37678119 42918091 36425849 34185673 33651678 49659989 30578150 41814222
42622885 32263697 30486260 42509478 31761889 35407955 28579108 28734396 27742919 36599785 38380959 29308313 33712976 44244128 29991789 28033092
41621036 33071284 31102404 30807511 33652351 24085488 27617507 34950347 45951871 37783423 35879917 38557468 33052679 33051112 43733468 41112359
43059011 49698153 33226693 31585646 34079512 37784292 36600225 36852665 39315516 42918826 37270567 47710634 31971963 36896370 38076557 46079214
29455458 24394293 40492238 50471138 32817152 41293876 28812076 33386899 27987078 35398185 38191529 37057524 29576167 34416019 37974709 34924274
32637662 30228681 44048299 32773098 24283583 49460819 24116123 27399675 32065940 24920510 30028744 38934881 45069279 44131113 28523447 48739659
45620148 36988860 35340002 29067524 37818951 35864030 33916509 36116124 36010221 37132930 32898247 38097861 39839158 40466011 33058983 30226342
28628595 33272699 43634328 19861524 32545687 38243160 24721713 32595765 38959247 28694261 37568425 36798211 17964606 38774151 34042868 36328689
29736197 24858845 28386580 32934771 31321094 28489040 37201217 17801022 28097468 40801420 30373668 43737621 48041531 38620430 46636888 29205887
37216866 41901716 32856686 34031134 34398490 33470740 33466524 32294567 32744861 38911033 23389916 28355070 38209719 42373910 29215828 44638876
18060320 30226088 33135039 32519731 43373119 33491882 44386571 38804580 29863045 22071915 39442240 36387166 25875341 29628050 38228971 32255693
26665980 44163937 34821027 37613817 35406171 37180974 35044774 27437905 40555006 31416696 40418717 31961850 43504165 41880983 35924022 27548600
33850873 43995333 36125347 31561530 21106433 37254733 48381472 27853280 33525826 26494042 27085464 37571624 41484619 23519001 23685467 40803443
37704739 25272321 28414121 39783177 37383628 25387345 31768122 49352091 43785277 31602222 33751703 39489257 37704825 38961966 44142181 33160828
34900061 38306472 37355372 32939499 48691513 36884150 22281228 42462366 39012402 24600786 43102580 36727700 29686611 35721889 27095273 30138404
41586800 28211484 42306122 34106301 31053435 32099933 42491889 26733551 24117507 28745981 33219807 31184902 35325987 33291543 24362898 32818633
29098696 19531556 40718213 25085222 37658472 44077451 38527306 33951929 37024328 28258107 21882881 31078956 28855083 17446749 36518428 32463510
39088465 25820405 33701201 23959357 34392703 28390667 40617632 25264338 26217164 35931159 40978592 37289483 46444466 27742459 25101044 43736127
35481223 37214888 50399587 33625056 39229478 21099273 42663265 29120611 39408952 46984354 31632964 30428951 31612091 43594004 38589531 31398375
48029161 33035549 29207038 40545696 34578769 31508517 37364243 44235244 38650836 36861933 27176713 45069434 29384222 30121383 22068940 31978888
22462105 30662883 45491048 34637293 39232064 48374558 46060556 34648005 44643279 28891244 43114144 36233577 32921216 48746943 38566147 38653261
31497887 29121779 33924552 39827112 26981962 23737668 38158999 28656645 33834978 33804720 27085355 36088619 39707305 31862727 28027225 38702373
29118619 34223755 39840288 31876164 27867333 38475170 36178146 33617802 44249548 29595871 33488510 23242459 28177665 41837581 31428231 36485236
29588436 36455410 35182586 51810605 33216551 30574591 26645692 39812187 33502066 33966721 27802711 48996606 33855281 25679027 31470285 32106751
33676153 41974702 24705230 27039877 29727433 34176152 33315389 26605621 23132489 30796170 38217919 40012407 35694624 36063867 35242124 23090233
33785237 25181457 51942827 23223017 23451755 29823395 31896533 28416403 26677339 25592883 29476678 31529992 37090491 31419153 35479674 45148480
22368094 22657480 44784225 38425807 37571630 26895853 42097154 41956159 33488484 43987291 40366002 27103551 28193829 32978711 43996756 30377805
25574150 24376922 29590411 50234089 44446162 29581733 38418537 31064943 29721295 27477333 39000886 34483263 44748886 27958629 34930548 37382075
45197666 46990230 51434285 29781924 35160274 33917571 29843571 22849227 29391503 26923621 32780125 33675399 34489905 29211878 46774516 40048917
35901433 35975355 33931058 23670890 44081347 28079469 31224387 40057892 32400598 29994289 31302919 38462748 28763216 33386983 28299867 28663198
29396273 28552774 36616777 32718843 30815330 37035718 39426833 26788505 44655120 23749101 32691900 28346413 33805385 25029298 18898658 41367577
34969309 26380963 37039665 29525574 26838251 29493287 31107473 44277048 48451984 32634903 44569185 40226337 39591560 28493981 37056754 33462458
29207007 23911092 29236678 38351575 33067268 44461635 37137468 23510580 38429538 40562162 27018803 41323055 45519913 41074570 18675556 47075099
37577745 43437650 33523155 32993162 29615201 38163149 36510683 17754044 23287157 36846049 34098277 31927244 17037965 33313227 30813320 30158149
42903232 21123222 18715455 30532428 33932409 28846001 41996051 38276669 36999605 28817042 42460198 32084119 35697677 32703309 29629434 37035498
31360322 36500278 35354834 39399424 36332370 32910213 38953058 38290310 33391412 43899867 26995584 31641607 23105824 24190317 28852436 24706152
34777204 45259054 32867914 40606097 31595016 33958187 37902945 32363226 41712354 25782253 31734785 37350891 27629900 32093117 20907836 32628329
34258572 30368979 37932559 25716433 17459192 43542879 33019129 28947505 33505421 31323896 30265774 44328200 35432345 40817282 24562190 37565888
22581298 38563658 34073662 24008544 39733641 38078820 25235486 35348093 31470929 28154904 40609825 41023309 18209101 28959316 35967250 36675965
31405739 32069347 45546368 40056441 28239209 38830279 28208579 25681477 35569690 36311578 30862654 36006767 37015153 22344176 27174487 39753486
28158428 37211601 25415359 36028240 35204542 30109526 21578518 31827520 35572488 33880831 23372787 34598848 42077316 37405676 43383694 32067677
42448572 46190430 27382290 39553031 50539699 51855818 34020369 38661908 42463234 29547441 48947012 42122783 21922964 31907091 45037282 28754342
26361771 28528302 36708338 31213767 30005803 39184266 37350948 38669135 42439980 30373243 40877665 32616777 34307129 39871984 28099651 38126523
37235729 39962652 44118672 48525218 36877638 50625712 54315616 24566206 34591220 40059921 29036867 26932689 35960901 35574901 38004155 29945409
30877503 35340259 34862455 29715546 46739009 38318367 32722713 27883710 53101932 33981288 40082333 39612964 38837547 18800888 34625661 32331699
32826434 21694090 30713035 27764660 33882212 49728815 42403485 38863450 33429449 46870819 46216161 45371312 30248681 34089912 35651696 26957278
37775425 28740563 31888226 36290956 25923855 30457617 27998128 30331570 38382741 32312863 43127993 30305647 38836388 33589127 29327369 33041140
32987166 38708396 27035832 34529773 40680467 40123988 35962396 43659942 32433092 31406078 28577804 34465311 32272877 39802035 32633329 38867087
32895435 31664874 37578383 42584468 33748101 34587218 29637517 27140150 38168835 29227077 39598552 34351668 45166349 38161934 44233860 39065903
42956761 26236376 40676856 27201017 38272997 28616343 36534413 29640696 28818856 36774544 38212438 37829642 45007814 24758130 26518235 36183061
34766690 35275537 22467559 42594327 39907822 37371421 26240614 44705371 36610853 28573092 23796860 29240488 44995316 51379198 26871907 24753792
38300400 38662026 43379010 25401567 35105453 29926597 34359271 37129886 36342107 35277564 38413851 37406054 37184389 44593357 32883127 33711605
37496256 35834357 43102478 25687452 31522952 34787084 23001407 31087966 34204255 52418516 28464168 34437904 28579693 40175550 38143256 21656749
30214359 22068610 32687636 28325289 38558345 28034400 35305707 33307622 37730446 39160198 37611949 38269844 30029050 28171746 39701042 32719905
35537284 28476583 40359134 31866543 42382764 39835879 44175006 36587046 43766731 24964246 35205884 29221785 33096183 34155201 26369522 32946616
35286989 42324528 31332656 43889553 33506624 43466960 36233965 30943970 22370745 39182807 28917413 26448258 35059563 33545605 29799169 30398351
37554092 22824675 30122383 26624998 24056121 35137966 32908490 24631525 36525209 25803438 43510891 32069465 43939467 34577212 36351387 32523776
42866145 48516898 27378973 46292870 40895606 33005553 28885135 35976011 25397757 30968415 41846811 34886336 40100671 33654720 26392805 49530253
39376013 36468099 34977759 37070407 18919251 33186834 48972743 44914012 27325220 28675604 35133963 46940602 33540198 33398627 43406600 24194294
44000263 40695915 32937408 34272787 55173454 31866439 40670936 38397414 31373229 35108626 42443976 33345814 30700599 39324168 37565814 28135915
26488827 33971050 26393590 33779777 37169909 30830935 37503642 53439023 40644958 39208096 29771616 27279339 32560516 39969533 23862058 28869865
35731723 36957594 28348680 29274099 27495863 33688319 32326291 43422506 44510600 38291776 38389709 46837281 36524678 34555123 43776122 24317472
31755369 29955763 21485087 38030410 33186485 32074246 30499982 40799174 29561752 27400823 34242553 50119579 27479344 31447791 43669043 36546117
25713187 35838516 43144834 49735917 41349358 33987694 31595776 41441480 34258245 35415122 28347823 44451890 33062838 36668238 39476888 21070003
32081289 35610423 31934800 30134631 38878279 30944781 33771201 26108824 37464157 43486033 35325184 19404719 38027902 27349339 40709223 31105113
33106833 25411520 37391948 45112394 44042494 38587047 29388105 29761124 33068162 39995620 28824938 43291958 27634553 40084849 18665873 34087138
23815767 41410522 52213796 45019095 33462415 32314867 27202890 33203366 36654194 25153416 30608484 34993174 37752286 36475884 42688231 29565052
39682124 38757903 23970082 40504287 33331446 32586456 35638403 33707097 31602051 36105680 33091153 32040058 39366615 41433384 33383114 37325196
40519011 30212479 40732572 33757799 29369356 26951044 26330127 28451930 35097910 33199976 53285508 37421168 32132797 38883878 28667012 31497177
50521798 38227341 34500486 39581613 35871701 32717984 21376016 34257809 39615404 47037489 23617441 48951362 28286434 43240794 34898186 38534942
33384264 50595868 32451144 39996993 34832204 26046026 28639304 45333056 27918961 38859555 41353414 31356485 35779433 29441393 33359224 34390733
37281391 37608681 35485500 45105472 28521225 37842959 32435665 30184494 40340996 32839036 31096634 36084474 35658111 23827302 17134911 45456737
37343973 35490210 20858090 36344255 38343685 36955676 42052710 33814872 39036249 22381282 35094621 28203284 41896105 41613433 32102827 42828573
34850274 17089954 29784412 33395374 33209967 29031742 40012623 21490403 23723810 37582883 31716950 38367308 48561108 41034528 37181700 30966312
42646718 37111308 38178969 37320703 33994851 20167142 35260400 41684410 44100323 40800555 38747583 42490249 30775163 27420248 28279583 45361253
38202020 34762053 27745122 32734665 36083970 41312392 42238879 36619927 39244601 25404614 31165767 39926508 34718512 21674677 43322223 24423267
37572272 34257839 31939676 33365797 24464793 39954876 37726798 44398397 31954229 30298832 42258065 42841223 34549265 37732777 25940277 35541717
33084510 31682127 34261482 37319967 33007652 35992141 35562929 34492251 45501569 46592960 39944770 39378179 40184289 44536539 39459445 31946460
34358040 29424757 30430126 30884787 34233405 33326459 28394354 42820545 31035743 31381119 27091312 34655263 50349186 35367454 35445986 38586181
28416203 25169723 32808915 31991358 45479568 34494371 29127155 39168763 34874509 27998029 34937623 28941336 45525174 22790229 51381468 40949948
30753820 30294669 31021296 33543979 33483184 42485905 29776818 32682792 41590371 39089446 36086322 36309377 28609905 29237039 31021996 28692993
43075547 32194955 41795615 38581263 26281150 30188546 42095025 32794091 25144577 39417363 32286296 34040001 48514407 23497067 41312608 22426317
26191607 38740409 38578161 52551769 47232630 42540298 18694449 35927916 34057417 20978870 30929818 19299020 27596921 46898711 28906486 43496178
41316598 18382405 28644092 36509649 48013130 32855845 34095583 20887216 40385857 37060404 32189263 47308197 33298412 19171252 30078986 39799003
26877169 26167722 23671808 41721036 34973220 17510044 31308294 39638331 29212582 20129531 36354626 43692204 29129166 38649968 35412862 34012589
26766629 30497586 33130248 28339585 34300853 38809768 36576834 26031737 23583527 25501672 40798265 46570906 26680910 30361100 23294562 39728256
23260116 27614617 37475987 34197832 55321280 49810175 42219422 32892357 37917149 20957553 43157219 27928113 40374981 41381250 37128044 48341424
23263421 34957737 35558346 37879680 27211203 20541207 22904986 45137576 39961147 31214269 26503142 34727434 28077415 37556447 47847352 35072641
26866042 28738826 36844856 34409211 34237925 32156815 27538233 44781564 45325290 37556582 30641446 33410049 34385374 44649584 25087440 36192014
38463677 38200169 25536724 24555262 35362813 38273717 26714072 40238649 30878575 36847547 44069428 35780014 31990966 32636469 43019267 25330805
24678257 30197902 33178538 37872325 39714112 32229438 51154013 32180642 31286591 39753714 23295480 25735738 37489109 38745283 36619702 40266442
22056609 34190278 35375411 36732465 40334038 24634140 24718181 43964967 47807373 40991968 38457157 33391105 23328262 40439182 40245620 45436498
45605780 34131247 36116066 34748451 31523927 37164044 25924087 23444491 29559068 36038336 26656699 37489604 37174807 28963211 29097803 18327729
35557437 41330666 27618429 32373687 28969625 28524582 20325853 38752955 25400407 19262418 34560861 29032740 43679094 42234222 54773880 45007782
43478875 29015135 49258304 46641979 48288482 34030062 46715358 44742365 33788669 34374481 34947418 21973524 34916012 43413958 29901731 46478647
38511466 28662507 22717582 30060721 39084262 33153008 27629541 34204836 33509883 38140243 27217095 40007362 36482168 34956032 35505897 36685843
48222215 34263257 37345098 24842593 29860559 46495155 34303961 34816566 40106916 37362047 30312801 31933440 28533277 22568434 36553860 42175643
31408638 38952564 32602648 37392033 34649033 27595050 43450288 24182347 33304323 25871624 28688084 18495099 30051648 34148838 38322329 27764182
37576459 24145147 22754000 39246331 31227074 48521065 32817789 39439064 30957678 20120441 37425714 38550402 35109851 29086657 38468073 35451220
33060462 26188327 37635664 31087079 28365575 41204227 43059599 31617977 32570607 26907854 32402794 33758780 40875015 28360494 43784343 45078713
37624167 39924235 38635406 45656668 29643891 23743778 43702260 44585792 32350454 34539549 31057626 27735325 42334200 44267083 31868010 33121962
```

---

## Appendix E.3: Standalone External Evidence-Analysis & Ledger Verification Script (`agg_v17.py`, Uncharged External Analysis)

**Accounting scope:** This standalone verification script is **NOT** part of the charged attack or its offline preprocessing — no constant of `r39joint_k8_f9syn_k4.py` (`EV_MAX`, `stage3_sel` inputs) is derived by this script or by the four external validation panels (`HOLD 1024`, `EN 8192`, `equal-G`, `mate-112`), with one exception: the `K4_BW` multiplier. `K4_BW = 55 << 68` is the smallest `n << 68 >= BW_REQ` for the `BW_REQ` this script computes from those panels (Appendix F). Run `python3 agg_v17.py proof.md` to verify all four attached block SHA-256 digests, check the analytical success-probability inequalities `K4_BW >= BW_REQ` and `GB_E[b] >= HB_E[b] + EV_MAX[b]` (`b = 0..22`), and verify every exact integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes all 33 Bonferroni bounds,the Theorem 4.1 23x18 matrix,and every ledger integer from proof.md!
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
def tq_bonf33(df):
    lo,hi = 2.0,12.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df,0.5,df / (df + mid * mid)) > 1.0 / 1650.0: lo = mid
        else: hi = mid
    return D(str(hi))
ln2a = D(6600).ln()
EV_MAX = [1256,50572,40545,336,140017,404705,168018,121159,114634,60032,236417,89992,316,42114,56151,5277,2371,1041,26775,1055,268,393,43]
EV_SEL_CAP = [2000,100000,100000,2000,300000,800000,600000,300000,400000,200000,500000,300000,50000,200000,200000,50000,50000,1000,100000,20000,20000,50000,500]
CAPS = [74,61,48,154,32,63,125,314,1163,256,1274,511,1021,768,1526,6144,1532,67133]
V_init = [34748,34752,17452,76,347,23,72,0,0,1152,0,256,0,161,0,0,17582,0]
V_cs = [0,1,0,24,22,6,24,1,0,3,0,1,0,0,0,0,8,0]
CAP_V = [0,0,0,23,22,2,23,0,0,0,0,0,0,0,0,0,2,0]
Vs = [[105,100,77,39,55,6,29,0,3,0,0,0,0,0,0,16,35,1],[0,1,0,2,3,6,1,1,0,1144,0,1,0,0,0,0,9,0],[4,5,3,2,4,7,0,0,0,1193,0,9,0,0,0,0,18,0],[1536,1538,896,70,66,15,69,0,0,0,0,0,0,0,0,0,657,0],[0,0,0,1,0,2,1,0,0,86,0,0,0,0,0,0,3,0],[5,5,5,2,8,0,1,2,2,14,1,5,0,6,1,0,6,0],[0,0,0,1,0,0,0,0,0,3,0,3,0,0,0,0,3,0],[23,15,13,2,7,2,0,1,0,7,0,3,0,6,2,0,7,0],[2,2,2,1,0,0,0,0,0,2,0,0,0,3,1,0,0,0],[1,1,1,1,7,0,6,0,0,9,0,0,0,3,0,0,6,0],[1,1,1,1,1,0,0,0,1,5,0,2,0,3,0,0,2,0],[0,0,0,1,0,1,0,0,0,68,0,0,0,0,0,0,1,0],[4,4,4,2,1,0,1,0,1,2,0,1,1,3,1,0,3,0],[0,0,0,24,22,4,23,0,0,55,0,0,0,0,0,0,4,0],[2,1,1,7,40,4,0,0,2,7,0,3,0,6,0,0,7,0],[1,1,1,33,36,7,23,0,0,1,0,0,0,0,0,1,7,0],[6,6,5,1,4,1,0,0,0,3,0,1,0,0,0,3,2,0],[2996,2738,2554,239,59,6,46,0,0,35490,0,260,0,772,0,0,450,0],[0,0,0,0,0,0,0,0,0,46,0,1,0,0,0,0,1,0],[44,37,4,28,50,31,23,0,16,52,0,4,0,0,0,0,68,0],[52,62,11,67,144,42,23,0,32,1,0,0,0,0,1,32,93,0],[295,208,178,105,138,6,23,0,0,0,0,0,0,0,0,0,36,0],[214,213,184,40,26,11,23,0,0,96,48,0,54,0,0,48,94,2]]
# 1. Held-out 1,024 windows directly under EV_MAX -> Clopper-Pearson R_LB + 23 Maurer-Pontil EB MU_E
h_raw = block("holdout-1024-23e","af6497a4ecf74930c540026418885e6adb4ab93f470320c04a2ab4bacfa7e21c")
h_rows = [[int(x) for x in tok.split(",")] for tok in h_raw.split()]
assert len(h_rows) == 1024 and all(len(r) == 23 for r in h_rows)
assert all(0 <= r[b] <= EV_MAX[b] for r in h_rows for b in range(23))
R_lb = (((D(1) / D(3300)) ** (D(1) / D(1024))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU_E = []
for b in range(23):
    xs = [D(r[b]) for r in h_rows]
    mc = sum(xs) / D(1024); vc = sum((x - mc)**2 for x in xs) / D(1023)
    eb = mc + (D(2) * vc * ln2a / D(1024)).sqrt() + D(7) * D(EV_MAX[b]) * ln2a / (D(3) * D(1023))
    MU_E.append(int(eb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99211942" and MU_E == [164,42175,32574,246,113512,334794,137074,94601,100434,45755,188610,70216,9,33690,44452,3432,1224,917,23801,837,171,193,3]
# 2. Independent 8,192 windows x 8 claws -> Waudby-Smith-Ramdas betting LCB EN_LB (range [0,102942520], one-sided 1/3300)
M_EN = 102942520
e_raw = block("en-8192x8","b420e6bd9bc9ee9aee2605f5f022e52fcfc4bca97999d74e513e35118e03ee4a")
e_vals = [int(tok) for tok in e_raw.split()]; assert len(e_vals) == 8192
y = [D(v) / D(8 * M_EN) for v in e_vals]; assert all(D(0) <= x <= D(1) for x in y); la = D(3300).ln(); lam = []; sx = sx2 = D(0)
for i in range(8192): mh = (D("0.5") + sx) / D(i + 1); sh = (D("0.25") + sx2) / D(i + 1); lam.append((D(2) * la / (sh * D(8192))).sqrt()); sx += y[i]; sx2 += (y[i] - mh) ** 2
lnK = lambda m: sum((D(1) + min(l, D("0.5") / m) * (x - m)).ln() for l, x in zip(lam, y))
EN_LB = D("4245955.50")
assert lnK(EN_LB / D(M_EN)) >= la and lnK((EN_LB + D("0.01")) / D(M_EN)) < la
assert str(EN_LB) == "4245955.50"
# 3. 6,144-w (6 FIBs x 1,024 w) exact entry-level equal-G panel -> 6 Student-t UCBs
q_raw = block("equal-g-6fib","6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 6 and all(int(r[5]) == 1024 for r in q_rows)
t1023 = tq_bonf33(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.024907"
# 4. 112-run entry-weighted 4-carrier disjoint SMC tail -> Student-t LCB (df=111) + Clopper-Pearson EPS_KEY
m_raw = block("mate-112-v16","a6ecb0797cb2407ecca9df8ab8da09d24f54882b6683738e3c013992d8489a63")
m_rows = [ln.split() for ln in m_raw.strip().splitlines() if ln.strip()]
assert len(m_rows) == 112
tot_xc = sum(int(r[13]) for r in m_rows)
tot_xa20 = sum(int(r[16]) for r in m_rows)
lo,hi = 0.0,1.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    tail = (1.0 - mid) ** tot_xc if tot_xa20 == 0 else ibeta(tot_xc - tot_xa20,tot_xa20 + 1,1.0 - mid)
    if tail > 1.0 / 3300.0: lo = mid
    else: hi = mid
eps_key_cp = D(str(hi))
assert eps_key_cp < D(2) ** -11
p_c01 = [D(2) ** D(r[4]) for r in m_rows]
mt_d = sum(p_c01) / D(112); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(111)
lcb_t = mt_d - tq_bonf33(111) * (vt_d / D(112)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.559205"
# 5. External verification of K4_BW = 55 << 68 (smallest n << 68 >= BW_REQ) and Stage-3 pure-Mach (EV_MAX,GB_E)
BW = 55 << 68
SEL_SUM = [519713,168382442,129850720,978185,452873948,1336394290,546982210,376862107,401946804,182208676,751819000,279732059,6905,134320394,177162598,13604777,4806119,3670016,95216123,3325666,667108,730561,5439]
GB_E = [((55 * (SEL_SUM[b] + (EV_MAX[b] << 7) + 65536)) << 56) + EV_MAX[b] for b in range(23)]
r_eq_num = int(R_EQ_UB * D(10**6))
r_lb_num = int(R_lb * D(10**8))
DIV_F = (F(881664,2**33) + F(r_eq_num,2 * 10**6) + F(895 * M_EN,2**43)) / F(r_lb_num,10**8)
assert (DIV_F.numerator,DIV_F.denominator) == (9891529481839225,426112046262648832)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -45
lam = (-(D("0.608") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(896) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW_REQ = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert BW >= BW_REQ
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.392")
HB_E = [int((D(BW) * D(MU_E[b]) + D(EV_MAX[b]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for b in range(23)]
assert all(GB_E[b] >= HB_E[b] + EV_MAX[b] for b in range(23))
N_online = [
    BW * V_init[k] + sum(GB_E[b] * Vs[b][k] for b in range(23))
    + (GB_E[1] // 16) * CAP_V[k] + (GB_E[1] // 128) * V_cs[k] + (GB_E[2] // 8) * CAP_V[k]
    for k in range(18)
]
assert N_online[17] == GB_E[0] + 2 * GB_E[22]
sel_bnd = [
    V_init[k] + sum(EV_SEL_CAP[b] * Vs[b][k] for b in range(23))
    + (EV_SEL_CAP[1] // 16) * CAP_V[k] + (EV_SEL_CAP[1] // 128) * V_cs[k] + (EV_SEL_CAP[2] // 8) * CAP_V[k]
    for k in range(18)
]
H_SEL = 4096 * sel_bnd[17]
AUX_SEL = 4096 * (sum(sel_bnd[:17]) + 480) + 4096 + 150000
DRV_OPS = (BW + 1) * 480 + 150000
K4_SETUP_PRICED = 40000000
OFFLINE_AUX = 4096 * (2**80) + (2**51) + AUX_SEL
H_TOTAL = N_online[17] + (2**81) + H_SEL
B_gates = sum(CAPS[k] * N_online[k] for k in range(17)) + 6375 * (DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * ((2**81) + H_SEL)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW,N_online,DRV_OPS,H_SEL,AUX_SEL,H_TOTAL,B_gates,str(claim),str(preproc_log2)) == (
    16233134784864405422080,
    [129475924826305240421178162013,113215333758081424570510685217,101653998483506803933684292727,55366154165874591522707512597,116553812825447332463958823605,22474785973554301422966288561,30858195272492202791620870550,13257778303970359005802330656,15895528843277534280476139349,2389752005263549780173894440119,5516464097173457996706362609,57303833802873721980016714637,16814749456581391705705038,75081268301874501620665180499,10267376050725176375824327041,277504163007266598986754166,103932776303579653676358639613,3562788658013544644609342],
    7791904696734914602748880,
    12288000,
    2360635099632,
    5980640297242803006309694,
    975928470876017130460178555968112,
    "93.738263187929",
    "88.795397592366",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim},preproc_log2={preproc_log2},BW={BW},B_gates={B_gates}")
````

---

## Appendix E.4: 112-Run Entry-Weighted 4-Carrier Disjoint SMC Tail Panel (`mate-112-v16`, `36,700,160` K4 Trials)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._rm` across `C0..C3` on identical RNG streams):
```python
for idx in range(1, 113):
    eid = f"r39-mate-{idx:03d}"
    s0_ = hashlib.sha256(f"v16-mate-panel:{eid}:trial:0".encode()).hexdigest()
    rows = _rm({"experiment_id": eid, "trials": [{"trial": 0, "seed": s0_}, {"trial": 1, "seed": s0_}]})
    # Emit: eid hi group log2_p_all log2_p_c01 hits_C0 hits_C123 cls01 pub_hits pub_cls01 mates mates_f8 through19 xc_n xa18 xu18 xa20 xu20 digest48
```
Block SHA-256: `a6ecb0797cb2407ecca9df8ab8da09d24f54882b6683738e3c013992d8489a63`:

```text mate-112-v16
r39-mate-001 770 21 -74.644715 -73.596520 15 28 16 11 2 49 3 0 360 185 180 0 0 60684212410007
r39-mate-002 770 21 -74.045241 -73.749173 23 26 14 12 4 55 8 0 552 275 262 0 0 265098102793463
r39-mate-003 2 14 -75.340269 -74.610708 14 24 13 9 3 54 6 0 336 178 154 0 0 167239129865558
r39-mate-004 514 8 -73.459313 -75.234765 17 30 6 5 2 55 6 0 408 197 207 0 0 213066283048881
r39-mate-005 514 12 -74.331264 -74.886705 18 18 7 12 3 42 5 0 432 222 219 0 0 1559774158704
r39-mate-006 2 40 -73.570319 -73.327118 30 21 12 10 2 99 2 0 720 344 347 0 0 264609843438672
r39-mate-007 770 21 -74.380775 -74.160807 26 24 12 12 1 70 7 0 624 324 315 0 0 53950307639862
r39-mate-008 2 42 -74.000565 -73.271315 20 16 13 5 0 46 5 0 480 237 244 0 0 110701085542211
r39-mate-009 770 61 -74.222142 -75.368383 18 17 5 6 2 72 7 0 432 213 208 0 0 30358372408234
r39-mate-010 770 65 -74.835136 -75.158278 18 24 9 8 2 80 10 0 432 225 205 0 0 75828582676495
r39-mate-011 770 1 -74.472740 -73.618001 18 24 18 13 3 33 6 0 432 230 205 0 0 183093359725264
r39-mate-012 2 14 -74.332582 -74.687629 25 9 5 9 1 75 10 0 600 303 290 0 0 195106080285925
r39-mate-013 1 42 -73.619906 -72.910841 33 21 19 5 2 69 6 0 792 400 380 0 0 134264539914011
r39-mate-014 514 92 -74.789951 -74.096648 17 17 12 13 2 67 5 0 408 212 209 0 0 156939676068824
r39-mate-015 2 42 -74.442121 -75.141748 25 18 6 8 3 84 7 0 600 301 322 0 0 40642484106546
r39-mate-016 2 12 -74.793389 -74.392442 18 15 9 7 2 47 11 0 432 224 210 0 0 254206821566656
r39-mate-017 770 15 -74.827349 -74.768120 20 17 11 10 2 43 4 0 480 249 242 0 0 269424916041114
r39-mate-018 770 65 -74.778091 -76.053519 11 18 5 10 1 35 2 0 264 139 119 0 0 195684852328209
r39-mate-019 770 15 -73.598017 -74.879421 25 15 5 5 3 55 5 0 600 297 299 0 0 186283377041646
r39-mate-020 2 54 -73.826055 -73.654042 25 17 13 9 4 75 4 0 600 291 271 0 0 15838951277262
r39-mate-021 2 34 -75.500789 -75.271752 10 21 8 11 3 50 2 0 240 113 112 0 0 165478618325796
r39-mate-022 2 40 -74.675058 -74.947030 14 22 3 9 0 34 2 0 336 171 182 0 0 186203217164062
r39-mate-023 514 12 -74.808347 -75.429480 19 17 8 6 1 55 7 0 456 233 226 0 0 263445629612542
r39-mate-024 2 12 -74.743230 -74.917067 16 19 8 8 0 46 7 0 384 202 190 0 0 25861045429710
r39-mate-025 2 14 -74.493403 -74.835862 25 16 10 11 3 62 5 0 600 292 296 0 0 254213276556549
r39-mate-026 2 14 -75.966302 -76.145368 22 15 8 9 4 56 2 0 528 254 255 0 0 74421014862951
r39-mate-027 514 12 -75.354121 -74.482218 12 25 14 6 1 36 3 0 288 131 148 0 0 108643757634435
r39-mate-028 2 70 -74.724770 -74.457128 18 25 6 21 7 54 4 0 432 203 227 0 0 171658235707117
r39-mate-029 258 55 -74.433881 -74.300414 14 15 6 5 1 54 4 0 336 159 181 0 0 264064256614314
r39-mate-030 2 78 -73.042125 -72.308217 24 14 12 7 1 84 6 0 576 283 296 0 0 233224216654025
r39-mate-031 258 83 -73.557007 -74.323530 27 19 7 9 2 105 5 0 648 337 320 0 0 33210038707891
r39-mate-032 770 13 -74.823648 -75.263329 16 20 7 6 2 50 4 0 384 186 182 0 0 108170089346295
r39-mate-033 769 11 -74.500563 -73.927795 16 15 11 4 2 22 0 0 384 200 188 0 0 131615680694779
r39-mate-034 2 22 -75.217589 -75.516558 20 18 8 7 0 64 5 0 480 242 246 0 0 197423019224809
r39-mate-035 770 53 -74.786004 -77.895662 17 22 3 12 0 53 6 0 408 183 210 0 0 236478708215850
r39-mate-036 770 65 -74.101538 -74.593720 17 14 7 12 1 54 5 0 408 209 205 0 0 226340998644707
r39-mate-037 2 0 -74.586216 -73.820836 16 18 13 6 0 45 4 0 384 197 190 0 0 207351410120375
r39-mate-038 2 12 -74.838910 -73.782515 17 18 13 5 3 57 3 0 408 212 200 0 0 171680018563289
r39-mate-039 2 2 -74.830118 -75.187011 15 22 8 10 1 31 3 0 360 189 178 0 0 59064324833231
r39-mate-040 2 16 -74.026309 -73.573393 26 17 15 6 0 67 5 0 624 319 317 0 0 118132643185242
r39-mate-041 2 22 -74.606231 -76.048984 16 17 7 7 0 46 8 0 384 201 185 0 0 45953307831204
r39-mate-042 770 15 -73.856757 -74.146177 20 23 12 7 2 54 7 0 480 229 251 0 0 226641625536804
r39-mate-043 770 13 -74.165772 -80.088032 15 19 2 10 3 40 2 0 360 183 158 0 0 95655577834936
r39-mate-044 514 20 -74.871698 -74.983328 17 11 7 6 0 65 4 0 408 220 202 0 0 124077330430435
r39-mate-045 514 0 -74.272234 -74.399915 16 25 9 10 3 58 4 0 384 200 185 0 0 255434777780150
r39-mate-046 1 12 -75.065155 -75.061904 20 19 9 13 4 30 6 0 480 238 237 0 0 11518130212069
r39-mate-047 2 22 -73.053389 -73.280366 23 24 7 6 3 75 6 0 552 286 282 0 0 8764296785201
r39-mate-048 258 15 -74.853660 -76.516448 13 9 3 4 2 28 1 0 312 151 157 0 0 199616910690354
r39-mate-049 769 23 -74.489638 -73.602876 19 9 10 6 3 32 6 0 456 215 224 0 0 65825554077592
r39-mate-050 2 14 -74.241715 -73.373576 15 18 12 18 7 63 9 0 360 186 177 0 0 187817820999114
r39-mate-051 514 20 -74.303868 -74.544604 19 17 8 13 2 63 4 0 456 229 241 0 0 77256221281884
r39-mate-052 2 12 -74.148241 -73.563185 17 27 12 8 4 49 3 0 408 209 202 0 0 205354417245537
r39-mate-053 770 53 -74.261622 -74.774585 18 19 9 14 5 42 1 0 432 224 192 0 0 134080526821801
r39-mate-054 514 12 -73.903302 -74.698246 20 14 5 8 1 80 5 0 480 261 251 0 0 124505469186550
r39-mate-055 2 2 -74.562136 -74.410393 9 25 8 4 0 27 2 0 216 103 106 0 0 140584409294952
r39-mate-056 770 9 -74.033639 -73.048700 15 26 16 13 3 35 4 0 360 184 190 0 0 14228109216493
r39-mate-057 514 12 -74.651597 -73.903321 14 17 11 10 2 47 6 0 336 157 162 0 0 202872053766359
r39-mate-058 2 54 -73.411870 -73.076755 25 13 10 10 2 77 4 0 600 315 302 0 0 9375034785478
r39-mate-059 770 53 -73.557492 -73.301017 25 17 14 9 2 75 8 0 600 314 286 0 0 269594359258914
r39-mate-060 770 73 -73.659283 -74.152243 23 15 8 12 2 79 10 0 552 272 299 0 0 222557494183770
r39-mate-061 514 12 -74.405928 -75.336029 16 16 6 14 3 37 5 0 384 196 179 0 0 193542363013207
r39-mate-062 2 6 -74.188697 -75.007224 21 23 7 10 2 66 5 0 504 259 258 0 0 166664882232853
r39-mate-063 770 13 -74.121113 -74.874998 20 25 8 12 5 64 7 0 480 249 248 0 0 66103776566253
r39-mate-064 770 15 -73.597662 -74.370641 21 24 9 13 2 73 6 0 504 265 266 0 0 84164544712744
r39-mate-065 2 54 -74.363916 -75.434495 15 14 3 12 2 40 4 0 360 182 166 0 0 188827873533703
r39-mate-066 770 73 -74.360982 -73.947008 19 13 9 9 1 60 7 0 456 238 236 0 0 224590158152860
r39-mate-067 770 13 -75.359729 -74.936920 11 21 11 6 1 39 2 0 264 123 144 0 0 260819815194850
r39-mate-068 1 78 -74.898342 -76.084717 18 16 3 5 1 40 2 0 432 204 204 0 0 36447093290106
r39-mate-069 770 15 -74.052766 -74.405723 26 20 12 6 2 80 8 0 624 306 325 0 0 233171409725388
r39-mate-070 2 2 -73.882380 -74.155773 29 21 11 12 5 96 8 0 696 350 347 0 0 84642104779578
r39-mate-071 258 23 -74.099212 -73.417078 19 18 12 14 3 63 3 0 456 239 230 0 0 121533543783371
r39-mate-072 258 15 -74.260819 -74.337375 17 13 9 7 2 60 3 0 408 189 216 0 0 8088066080692
r39-mate-073 770 49 -75.072937 -75.161616 17 22 11 12 4 73 7 0 408 209 196 0 0 239305826171509
r39-mate-074 2 14 -74.652567 -74.536192 11 26 7 6 1 22 2 0 264 139 121 0 0 156803408473136
r39-mate-075 2 14 -74.461590 -73.503684 13 17 15 10 2 51 4 0 312 158 149 0 0 234336881270417
r39-mate-076 770 73 -74.714931 -74.267138 14 20 12 10 4 68 2 0 336 163 163 0 0 90411185108388
r39-mate-077 514 4 -73.852332 -74.229046 21 13 8 5 0 76 8 0 504 240 253 0 0 127589776751366
r39-mate-078 2 48 -74.986443 -74.681197 21 19 10 13 1 42 4 0 504 257 265 0 0 167269350991753
r39-mate-079 2 36 -73.452310 -73.548897 17 30 10 11 5 63 8 0 408 202 208 0 0 107103448177911
r39-mate-080 2 14 -73.892472 -73.800580 21 19 8 17 3 63 6 0 504 235 274 0 0 210003630082160
r39-mate-081 770 13 -73.764802 -73.887302 19 24 15 9 1 65 5 0 456 232 235 0 0 267673329267438
r39-mate-082 770 21 -74.286932 -74.642035 16 21 7 14 3 40 4 0 384 185 194 0 0 67603937311109
r39-mate-083 2 52 -73.534476 -74.157589 26 31 15 9 0 84 4 0 624 292 303 0 0 255680762974273
r39-mate-084 769 53 -74.181975 -74.351741 18 13 7 6 1 28 5 0 432 215 225 0 0 90671719266366
r39-mate-085 2 54 -73.599377 -73.140347 29 27 20 8 4 81 6 0 696 338 345 0 0 116106867783480
r39-mate-086 770 43 -75.067136 -75.432184 15 19 6 12 2 48 1 0 360 180 182 0 0 94734363610482
r39-mate-087 769 13 -75.393903 -75.282267 17 18 8 7 0 24 1 0 408 211 203 0 0 259106009231529
r39-mate-088 2 14 -74.584211 -74.184352 15 17 8 13 5 43 5 0 360 177 179 0 0 50181628291034
r39-mate-089 769 13 -74.944162 -74.370664 19 17 12 11 1 22 4 0 456 221 219 0 0 218358467769142
r39-mate-090 2 22 -74.594093 -74.329263 18 23 11 8 1 60 5 0 432 221 219 0 0 95105049715993
r39-mate-091 770 1 -74.514097 -75.376919 19 24 6 12 2 47 3 0 456 256 226 0 0 245440164025721
r39-mate-092 770 57 -75.067051 -74.239043 13 21 11 8 1 47 2 0 312 169 142 0 0 38221595995105
r39-mate-093 769 53 -74.026162 -73.931340 20 22 14 17 4 33 4 0 480 237 248 0 0 78084694245383
r39-mate-094 2 12 -73.847998 -73.847963 24 26 12 8 2 82 8 0 576 292 288 0 0 221830603300687
r39-mate-095 2 12 -74.230062 -74.608867 25 18 10 14 4 71 7 0 600 301 308 1 0 265786272645408
r39-mate-096 770 13 -73.966295 -74.630128 24 19 6 12 2 76 7 0 576 300 306 0 0 6876058151961
r39-mate-097 770 33 -74.672233 -74.487232 14 12 7 8 2 66 7 0 336 157 185 0 0 56505221616778
r39-mate-098 1 76 -73.859500 -74.078751 18 24 8 5 1 26 5 0 432 226 221 0 0 231003351282573
r39-mate-099 770 23 -75.210479 -74.872555 22 16 13 7 2 80 12 0 528 278 262 0 0 215576047372940
r39-mate-100 770 13 -74.738451 -75.250912 22 26 9 7 1 82 6 0 528 271 266 0 0 94890735275686
r39-mate-101 2 0 -74.181443 -74.307183 22 19 10 8 0 68 6 0 528 253 267 0 0 180402705996453
r39-mate-102 258 3 -74.571251 -74.906132 17 23 12 8 5 53 5 0 408 215 205 0 0 153130455235499
r39-mate-103 770 17 -73.849012 -74.052429 24 11 10 10 2 58 3 0 576 296 265 0 0 255989053163341
r39-mate-104 258 15 -74.734221 -75.597499 15 10 5 10 0 57 2 0 360 187 170 0 0 112955132499410
r39-mate-105 770 7 -74.761185 -74.481243 19 22 11 5 0 53 5 0 456 230 248 0 0 242543321935060
r39-mate-106 770 15 -73.585513 -74.179685 23 23 5 10 0 61 7 0 552 270 280 0 0 37007045693890
r39-mate-107 1 0 -73.904164 -74.516908 24 21 9 10 5 37 10 0 576 289 271 0 0 52170150885340
r39-mate-108 769 15 -73.551548 -73.186989 18 18 10 4 2 21 2 0 432 204 190 0 0 168410354086720
r39-mate-109 514 12 -73.726734 -73.661259 19 17 8 9 2 80 8 0 456 248 216 0 0 12839253820379
r39-mate-110 770 13 -73.928720 -74.854983 23 17 8 14 2 85 10 0 552 283 257 0 0 99876214610576
r39-mate-111 258 75 -74.080487 -74.622644 16 15 7 8 3 52 7 0 384 202 174 0 0 34270279843258
r39-mate-112 514 16 -74.349818 -73.882699 23 21 15 8 4 101 3 0 552 297 276 0 0 277829704687093
```

---

## Appendix E.5: 6,144-`w` (6 `FIB`s x 1,024 `w`) Exact Entry-Level `equal-G` Panel Summary

Exact PRNG & draw specification (`splitmix64` seed `0x3510000015`, 1,024 i.i.d. uniform `w` draws per EACH of the 6 kept `FIB`s `hi in {2, 770, 258, 514, 1, 769}`):
```python
def splitmix64(x):
    x = (x + 0x9e3779b97f4a7c15) & 0xFFFFFFFFFFFFFFFF
    z = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & 0xFFFFFFFFFFFFFFFF
    return x, z ^ (z >> 31)
# For each fi in 0..5, draw 1,024 i.i.d. w = r >> 32; map every distinct key k=(gi,a2) with exact multiplicity m(k)
# to bucket G(k) = (s0((a2 + w) & M) - a2 - KAP[gi]) & M; compute R_eq(fi, w) = (sum_g S(g)^2 - sum_k m(k)^2) / EN[fi].
```
Block SHA-256: `6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770` (`fi hi fib en keys ndraw mean_req sd_req max_req max_S` across all 6 kept `FIB`s; verified by Appendix E.3):

```text equal-g-6fib
# fi hi fib en keys ndraw mean_req sd_req max_req max_S
0 2 0x008d17b4 102942520 32182636 1024 2.4825605291e-02 7.4893346077e-04 2.8515058695e-02 24
1 770 0xc08d17b4 102761816 32106422 1024 2.4814638146e-02 7.9037670015e-04 2.8622966336e-02 28
2 258 0x408d17b4 34374408 10752950 1024 9.1703691236e-03 6.5384113804e-04 1.2942244707e-02 24
3 514 0x808d17b4 34193704 10676736 1024 9.1471566803e-03 6.6384438887e-04 1.2689646024e-02 24
4 1 0x004d17b4 30920328 13799136 1024 7.6566742405e-03 3.7102519441e-04 9.2601216908e-03 12
5 769 0xc04d17b4 30868248 13766862 1024 7.6321047805e-03 3.5871764400e-04 9.4093451627e-03 12
```


---

## Appendix F: Changes from 7178e6ba (Waudby-Smith-Ramdas `EN_LB`)

This is soispoke's `7178e6ba-c29b-46fd-9232-5cf9c6d4fc7d` (`93.836362980234`) with one estimator changed. Everything else is 7178e6ba's, unchanged and credited; no line above moved.

- **`EN_LB`: `3999325.77` (Maurer-Pontil) -> `4245955.50`.** Waudby-Smith & Ramdas (2024, JRSS-B), on 7178e6ba's own published panel `en-8192x8` (Appendix E.2), with its unit `we_w`, range `[0, M_EN]`, i.i.d.-window premise (`H-EN-transfer`) and Bonferroni slot (one-sided, `alpha = 1/3300`). No premise is added. With `y_w = we_w / M_EN` in seed order, bets `lam_w = min(sqrt(2 ln(3300) / (8192 s_{w-1})), 1/(2m))` use only earlier windows (`m_{w-1} = (1/2 + sum y)/w`, `s_{w-1} = (1/4 + sum (y - m)^2)/w`). `K(m) = prod_w (1 + lam_w (y_w - m))` is a non-negative martingale at the true mean and non-increasing in `m`, so by Ville `K(EN_LB / M_EN) >= 3300` gives `P(EN < EN_LB) <= 1/3300`. Here `ln K = 8.1016779326 >= ln 3300 = 8.1016777474`, and `EN_LB + 0.01` is not rejected (Appendix E.3 section 2 asserts both).
- **`K4_BW = 55 << 68`.** `BW_REQ` falls from `17128599992067587793917` to `16133671526302548259385`; `55 << 68` is the smallest multiple of `2^68` above it (margin `+0.616%`, was `+1.665%`). It is the one constant set from the external bounds; the window count does not change the per-window law they bound. It holds for any `EN_LB >= 4,219,940` (the same rule at `alpha = 1/9900` gives `4,242,811.31`).
- **Recomputed.** `GB_E` by the same `stage3_sel` formula with multiplier `55` (`55` and `59` have equal bit length and popcount, so `_m`, `AUX_SEL` and `preprocessing_log2` are unchanged; min slack over `HB_E + EV_MAX` `+1.23%`), `N_online`, driver, compressions, `B`, `time_log2 = 93.738263187929` (`-0.098100` bits; `+0.0863` from `EN_LB`). Program: `L876`, `L900`, `L1110` only.