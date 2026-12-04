# 39-Round SHA-256 Ordinary Collision at `2^93.717833985959` Canonical Complete-Hash Equivalents via 18-Counter Narrow-Width `v7` Gate Metering, 4-Carrier Pairwise-Disjoint Tail (`C0..C3`), `id=351` 6-`FIB` `F9`-Biased Synergy, and 130-Block 29-Bit `K4` Sweep

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7.json`, exploratory lane).
**Claimed resources:** `time_log2 = 93.717833985959` `canonical-complete-hash-equivalents` (`B = 962206276142226981053585055541767` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-0.344766` full bits (`1.27x` faster) below live `r = 39` frontier `ed3c6548` at `94.062600225259`**, **`-2.152995` bits (`4.45x` faster) below `af429d1e` at `95.870829123984`**, and **`-5.354622` bits (`40.92x` faster) below `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` billing the **ENTIRE allocated `23,600`-word static array `RM = [0]*23600` (`755,200 B`, zero omitted words)** + `250,000 B` instruction/runtime envelope + `1,000` stack/register words (`32,000 B`, covering all `646` `step_syn_fixed` locals + `245` fixed register-tuple words `P/S/T/K` + `109` outer frame/scalar registers incl. `k4_drive`'s 18 scalar accumulators) = **`K4_MEM = 1,037,200 B <= 1,048,576 B`**, `11.1 KiB` headroom across ALL phases: Phase S peak `m.p = 22,338 <= 23,500`, Phase W peak `m.p = 23,259 <= 23,500`, `Mach.h` output at `RM[23584..23599]`, zero memory penalty: `normalizedTimeMemoryLog2 = 93.717833985959 + max(0, 20.0 - 20) = 93.717833985959`), `preprocessing_log2 = 88.795397592366` (unconditionally charging `2^81` literal `sha256-r39` compressions plus `4,096 * 2^80 + 2^51` offline auxiliary word-RAM ops plus `40,000,000` startup ops -> `G_preproc = 31729788635887930034766010594816` divided by `59,073`, covering full from-scratch Stage-1 SFS + Stage-2 `id=351` construction without assuming precomputed `CV_PUB` or `M_PUB`), `nonuniform_advice_log2_bytes = 10.0` (`1,024 B` conservative upper bound covering the `224 B` core advice plus all embedded algorithm/ledger/guard/parameter constants even under uncompressed 32-bit encoding), `success_probability = 0.39` (online collision bound `>= 0.392` minus exploratory heuristic offline construction failure allowance `eps_prep <= 0.001` under `H3-advice-construction` -> `>= 0.391 > 0.39`, `+0.001` strict slack).
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65527 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `a39e82c96039fc204c8f0efc1bf9d05695cd56fd0622a9285439e4415c0cfb0b`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]`), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen pure-primitive **18-counter narrow-width `Mach`** model (charging exact `hashsmash-operation-gate-caps-v7.json` caps on every statically bit-masked 16/32/64/256-bit primitive and `c0+=1; c1+=1; c2+=1` = `183` gates on every branchless clamped 16-bit `m.d`/`m.t` load/store, verified **100.000% 0-op bit-for-bit identical** between the C panel mirror `walk_engine_v16.c` and shipped Python `Attack` across 3 full `win = 2^24` windows on ALL 18 counters `(c0..cH)`, all `2,688` 3-tuple claws `(a0, a1, u)`, `f9`, `f9k`, and `guard_fail == 0`, `DIFF = (0,)*18`), applying a **28-way Bonferroni simultaneous adjustment (`alpha_i = 0.01 / 28 = 1/2800`)** across all 28 statistically estimated ledger parameters:
  - **21 finite-sample distribution-free bounds (zero Gaussianity assumption):** exact Clopper-Pearson on binary retention `R_LB` (`1,024/1,024`), exact Clopper-Pearson on cross-claw survival `EPS_KEY` (`1 / 51,336 <= 2.02e-04 << 2^-11 = 4.88e-4`, `2.4x` conservative margin), and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** on all 19 deterministically bounded means (`MU[0..17]` in `[0, WMAX_CAP[k]]` on `n = 1,024`; `EN_LB` in `[0, 102,942,520]` on `n = 8,192` windows x `8` claws = `65,536` real claws). The cross-claw entry factor in `DIV` uses the **100% deterministic pointwise ceiling `M_EN = 102,942,520`** (requiring zero second-moment estimation and zero claw-index exchangeability).
  - **7 heuristic Student-t normal-approximation bounds (computed with exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`n = 1,024`, `df = 1,023`, CLT average over `> 10^7` keys) and direct parity-01 4-carrier `p_tail` on `112` runs of shipped `_rm` (`mate-112-v16`, `n = 112`, `df = 111`, sample skew `+1.521`, diagnostic `100,000`-resample bootstrap lower `1/2800` quantile `2^-74.516378 > 2^-74.554460`; normality-based coverage is explicitly disclosed under `H2-entries` and `H-equal-G-transfer`).
  Every participant panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, this finite-sample and public-seed limitation is explicitly disclosed in `claim.json` and in each empirical heuristic.
- **ORGANIZER-EXECUTABLE (EXECUTABLE CONSISTENCY ONLY):** 16 deterministic KATs declared in `experiments/manifest.json` executing `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container under fresh organizer-injected seeds (`r39-transplant-claw`, `r39k4-window-small` under production `screen = 1` and `WMAX_CAP`, and `r39-mate-01..14`). As recorded by the trusted organizer runner, these bounded KATs return `0` message pairs (`0` trusted full collisions) and participant numeric observations are untrusted; they establish deterministic executable consistency only. In `r39-transplant-claw` Trial 0, `sfs_collision = 1` verifies the `id=351` Table-21-path 39-round SFS collision witness via literal compressions, `stage1_sfs_search(m1, _o(7), 1, 2)` + `_V` live-meter the exact per-iteration worst-case cost of the Stage-1 Phase-1A + Phase-1B word-RAM solver from pure random coins and public Table-21 masks with **zero `CV_PUB`/`M_PUB`/`mx` inputs**, and `stage2_id351_search` runs directly on the verified Stage-1 SFS collision state `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], mx[12:16])` + `_o(9)` with **zero Stage-2 advice inputs (`TA`/`TE`/`TW`/`EB1`/`K4C`/`R2`/`F2`)** and `m2.cH == 0`.

---

## 1. Exact Target, Cost Model, Ordinary-Collision Output, and Summary of Breakthroughs

### 1.1 Exact target contract (`sha256-r39-prefix-v1`)
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds (`t = 0..38`) in every compression call:
- Standard fixed `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`.
- Standard SHA-256 message expansion `W[t] = (W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2])) mod 2^32` (`16 <= t < 39`), where `s0(x) = ROTR^7(x) ^ ROTR^18(x) ^ (x >> 3)` and `s1(x) = ROTR^17(x) ^ ROTR^19(x) ^ (x >> 10)`.
- Standard round constants `K[0..38]`, `S0(x) = ROTR^2(x) ^ ROTR^13(x) ^ ROTR^22(x)`, `S1(x) = ROTR^6(x) ^ ROTR^11(x) ^ ROTR^25(x)`, `CH(e, f, g) = (e & f) ^ (~e & g)`, `MAJ(a, b, c) = (a & b) ^ (a & c) ^ (b & c)`, round update `T1 = (E[t] + S1(E[t+3]) + CH(E[t+3], E[t+2], E[t+1]) + K[t] + W[t]) mod 2^32`, `T2 = (S0(A[t+3]) + MAJ(A[t+3], A[t+2], A[t+1])) mod 2^32`, `A[t+4] = (T1 + T2) mod 2^32`, `E[t+4] = (A[t] + T1) mod 2^32` (with `A[0..3] = cv[3..0]`, `E[0..3] = cv[7..4]`), Davies-Meyer feed-forward `CV_out[i] = (CV_in[i] + state[i]) mod 2^32`, and standard FIPS 180-4 big-endian bit-length padding (`0x80`, zero bytes, 64-bit bit length) requiring all 256 digest bits to agree.
- **Cost model (`collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7.json`):** Two-input Boolean AND or XOR = `1` gate; NOT, constants, wiring, fanout, `move256`, `load-immediate256`, compile-time fixed bit shifts/rotations (`fixed-shift256`, `fixed-rotate256`), `local_global_access`, `independent-uniform-random256`, and `one-word-load/store256` = `0` gates. Total charged Boolean-gate work is `B = N * H + sum_i (cap_i * W_i)` where `H` counts literal 39-round SHA-256 compressions at `N(sha256-r39) = 67,133` gates/compression and `W_i` counts operations priced at exact published `hashsmash-operation-gate-caps-v7.json` caps across `integer_caps_by_width[16, 32, 64, 256]`, `old_word_ram_primitive_caps`, and `neutral_caps` (`K = 6,375`). Normalized time is `time_log2 = ceil_12(log2(B / D(sha256-r39)))` in `canonical-complete-hash-equivalents` where `D(sha256-r39) = 59,073`.

### 1.2 Full ordinary-collision output (`Msg_A = M0 || M1` vs `Msg_B = M0 || M1'`)
Every window draws a uniform 512-bit first message block `M0` via two 256-bit oracle draws (`m.Q(s.O)`), computes `cv = Compress_39(IV, M0)` (`+1 cH` in `m.h(39, m0)`), and searches for a second-block 16-word pair `(M1, M1')` with `M1' = (M1 + KD) mod 2^32 != M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` (`+2 cH` in `m.h(s.V, wm)` and `m.h(s.V, w2)`). On equality, `kf` (`L640`) explicitly packs both 128-byte (four 256-bit word) two-block messages `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` via metered `_p` (`RM[s.ma..s.ma+3]`, `RM[s.mb..s.mb+3]`) and sets `s.u = 1`, halting `k4_drive` cleanly with both colliding 128-byte messages stored in `RM`. Identical 128-byte lengths yield identical FIPS 180-4 third padding blocks `P_1024`, so `SHA256_39(Msg_A) == SHA256_39(Msg_B)` with `Msg_A != Msg_B`.

### 1.3 Summary of breakthroughs (`-0.344766` full bits below live frontier `ed3c6548`, `-2.152995` below `af429d1e`, `-5.354622` below `34f315ca`)
1. **18-Counter Narrow-Width `v7` Gate Metering & 183-Gate Branchless Clamped 16-Bit Addressing (Section 4.2, building on `ed3c6548`):** Replacing coarse 256-bit arithmetic/addressing (`3,827`-gate `ld/st`, `6,144`-gate variable shifts) with statically bit-masked 16/32/64-bit `integer_caps_by_width` primitives (`183`-gate branchless clamped 16-bit `m.d`/`m.t` = `add[16]+unsigned_compare[16]+select[16]`, 32-bit `a3`/`s3`/`S0`/`S1`/`s0`/`s1`/`CH`/`MJ`, 64-bit `a6`/`s6`/`u6`/`v6`, and 256-bit `select`-based shifts `L6`/`R6`/`Sl`/`Sr` plus 0-gate `r(L(HL, 9), o3(l, 256))` lane packing) cuts mean per-window gate cost **`1.72x` (`-0.79` full bits)** from `91.57B` to **`53.08B` gates/window** (`59.2M` gates/claw).
2. **4-Carrier Pairwise-Disjoint XOR-State Tail `C0..C3` + Exhaustive `2^32` 4-Carrier Mate-Row-19 Proof (Sections 5.3–5.4, inspired by `ed3c6548`):** Summing 4 pairwise-disjoint rounds `18..22` XOR-state carriers (`C0..C3`, verified disjoint on `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])`) lifts the direct parity-01 Bonferroni-28 Student-t tail LCB to **`p_tail = 2^-74.554460`** (`+0.10` full bits above single-carrier `C0`), while our fresh exhaustive `2^32` 4-carrier mate-row-19 census (`mate_row19_4c_v16.c`, `|P_4c| = 73,216`, `|D_4c| = 11,428,043`) proves the exact same tight bound **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** across ALL same-carrier and cross-carrier mate pairs in `C0 U C1 U C2 U C3`.
3. **`id=351` Multi-`FIB` Arbitrary Bit-Drop Synergy (`DROP = {22, 25, 30, 31}`, `NB = 28`, 6 kept `FIB`s, Section 2.4) + Zero-False-Merge `F9`-Biased Bijection (Section 3):** Adopting `af429d1e`'s high-density `id=351` witness with `k = 4` bit-drop (`WIN = 2^24`, `GATE = 896`, 100% lossless 16,384-word DP table) and our exact GF(2) RREF `F9`-biased bijection + 7-bit `C_w9` screen delivers `4,297,893.79` mean `F8`-valid entries/claw (`8,192 x 8 = 65,536` real claws -> distribution-free Maurer-Pontil **`EN_LB = 4004525.53`**).
4. **Register-Resident `step_syn_fixed` (`290.56k` gates/step, `0` dynamic loads/stores) + 29-Bit Branch-Free 130-Block `K4` Sweep (`k4`, `L553`, Section 4.1) + Tight `EPS_KEY = 2^-11` Cross-Claw Ceiling (`1 / 51,336` Clopper-Pearson UCB `2.02e-04 << 2^-11`)**: Cuts `DIV` from `0.097` to **`0.023209`** (`-0.11` bits).
5. **Complete `< 1 MiB` RAM Billing (`K4_MEM = 1,037,200 B <= 2^20`), Full `2^81`-Compression Offline Advice Construction Budget, and 28-Way Bonferroni Simultaneous Bounds (Sections 2.6, 4.3, 5–6).**

---

## 2. Complete Algebraic Specification of `id=351`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Full From-Scratch Offline Advice Construction

### 2.1 Verified `id=351` SFS anchor, `s0` filters, and bounded `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`)
Following ePrint 2026/1120 Table 21's exact 39-round differential path and adopting `af429d1e`'s verified `id=351` 39-round semi-free-start (SFS) collision witness (`160 B`), the embedded SFS collision pair `(CV_PUB, mx, M_PUB)` is:
- `CV_PUB`: `39270038 48b1db34 2a52ee53 3ccebf95 0c46e14c 1be67ece c419180a d107377e`
- `M_PUB`:  `e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 f7793b56 004ff0c8 00476f09 1ceed33c e80e8582 aa6e62c3 43768778 4890b65c`
- `mx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (mx[i] + KD[i]) mod 2^32`, where `KD[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]`.
- Inside `_init_setup()` (`L432-L449`), `D8..D11`, `T8..T10`, `T11A = 0x2000be60`, `T11B = 0xe000be60`, `G16 = (M_PUB[0] + s0(M_PUB[1]) + (M_PUB[9] - D9) + s1(M_PUB[14])) mod 2^32`, `W7 = (M_PUB[1] + s0(M_PUB[2]) + (M_PUB[10] - D10) + s1(M_PUB[15])) mod 2^32`, and `R2 = (TE[1] ^ (TE[1] - S1(TE[0]) + S1(TE[0] ^ D8) + D9)) & M` (8 active bits) are computed directly via `Mach`-metered ops. The four modular-difference `s0` filters `iF(w, D, T) := ((s0((w + D) mod 2^32) - s0(w)) mod 2^32 == T)` have exact densities/cardinalities (exhaustively verified over `2^32`):
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`M8 = 0xCC19E60C`, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`M9 = 0xF9983C0F`, `2,080` active 17-bit patterns, `2,048` = `98.46%` on the 4-bit dominant branch).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11` (dual-target for `id=351`): `D11 = 0x0601dcd4`, `T11 in {0x2000be60, 0xe000be60}`, each target has exact cardinality `16,777,216 = 2^24` (`|F11| = 2^25` combined, exact density `2^-7`).

Our `id=351` `k = 8` transplant adds **64 bytes** (16 32-bit words) of core advice (adopted from `af429d1e`):
- `TA = A[8..11] = (0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9)` (`16 B`)
- `TE = E[12..15] = (0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4)` (`16 B`)
- `TW = W[12..15] = (0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c)` (`16 B`)
- `FC = 0x008d17b4` (`F2 = 0x0d17b4`), `EB1 = 0x16082201`, `K4C = 0xe044c9da`, `MV = 0x1a400000` (`16 B`).
Combined with `KD` (`20 B` nonzero words) and all embedded program/budget/guard/screen parameters (`<= 680 B` even under uncompressed 32-bit encoding), total hardcoded nonuniform advice and configuration constants are strictly `< 1,024 B`; we declare **`nonuniform_advice_log2_bytes = 10.0` (`1,024 B`)** in `claim.json`. All resident runtime tables (`KQ`, `KT`, `KF`, `KL`, `KB`, `KP`, `KM`, `FM`, `RI`, `FS`, `WC`) are computed deterministically at startup by `Mach`-metered `_init_setup()` (`L432-L449`), freeing every temporary array upon return.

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

Given any chaining value `cv = (c0..c7)` and `(a0, a1, a2, a3)`, `kw_m(m, cv, a0, a1, a2, a3, A_, E_, W_)` (`L569`) fixes `A[0..3] = (c3, c2, c1, c0)`, `E[0..3] = (c7, c6, c5, c4)`, `A[4..7] = (a0..a3)`, `A[8..11] = TA`, `E[12..15] = TE`, `W[12..15] = TW`, and uniquely recovers `E[4..11]` and `W[0..11]` via rounds `r = 0..11`:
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

### 2.6 Full From-Scratch Offline Advice Construction (`H3-advice-construction`, `preprocessing_log2 = 88.795397592366`)
Under `collision-gates-v2`, every bit of nonuniform advice (`<= 1,024 B`, `nonuniform_advice_log2_bytes = 10.0`) must have its full from-scratch construction cost charged in `gate-ledger.json` and `claim.json` without assuming the advice it claims to construct. We exhibit **zero-circularity, zero-advice-input** static-RAM Stage-1 and Stage-2 routines directly inside `experiments/r39joint_k8_f9syn_k4.py` and unconditionally charge **`2^81` literal `sha256-r39` compressions + `4,096 * 2^80 + 2^51` aux word-RAM ops + `40,000,000` startup ops** (`preprocessing_log2 = 88.795397592366`, `< 1 MiB` RAM):

- **Stage 1 — Complete Exhibited Static-RAM Capped Word-RAM 39-Round SFS Solver (`stage1_sfs_search(m, orc, na, nb)` at `L470-L495` calling `_V` at `L458`, `_f` at `L455`, `_N` at `L456`, `_mk` at `L457`, `_j` at `L450`, and public Table-21 ROM; ZERO `CV_PUB`/`M_PUB` input):**
  Starting exclusively from public SHA-256 constants `K[0..38]`, public `KD`, and public ePrint 2026/1120 Table-21 rounds `12..23` signed differential masks (`_T1` loaded into static ROM; **ZERO `CV_PUB`, ZERO `M_PUB`, ZERO `mx` input**), `stage1_sfs_search` carves `144` scratch words (`A1[12], E1[12], A2[12], E2[12], w1[24], w2[24], oa[20], oe[20], cv[8]`) via `m.Z` (`s1_init = 913` one-time ops, `m.p = 4205 <= 23,500`) and executes:
  1. **Exhibited Phase 1A (`na <= 2^40`):** Draws random rounds-`12..15` state `(A1[0..3], E1[0..3])` and `w1[12..15]` via 2 `m.Q(orc)` calls, sets `(A2, E2) = (A1 ^ _D1[0..3], E1 ^ _D1[4..7])` and `w2[12..15] = w1[12..15] + KD[12..15]`, deterministically pins `E1[16..17]` via `_N`, steps rounds `16..17` via `_f`, and breaks once rounds-`16..17` XOR differences match `_D1[8..11]`. Exact live-metered cost: `551 <= 1,024` ops/iter (`0` compressions) -> `<= 2^50` ops worst-case.
  2. **Exhibited Phase 1B (`nb <= 2^80`):** Draws `w1[8..11]` and 6 masked round-`18..23` `E` words via 2 `m.Q(orc)` calls, checks `m.iF(w1[8..10])` and `m.iF11(w1[11])`, pins/steps rounds `18..23` via `_N`/`_f` checking Table-21 value and difference masks via `_mk`, and when `ok == 1` invokes `_V` (`L458`), which backward-expands `w1[7..0]`, inverts rounds `15..0` via `_j` to recover `cv[0..7]`, forms `w2 = w1 + KD`, and runs **2 literal `m.h` compressions** comparing all 8 output words via `m.nq`. Exact live-metered cost: filter `1442` ops + `_V` verifier `2029` ops + `2` `m.h` compressions -> worst-case **`1442 + 2029 = 3471 <= 4,096` ops/iter** + `<= 2` literal `m.h` compressions/iter -> `<= 4,096 * 2^80` aux ops + `2^81` target compressions. Metered live in `r39-transplant-claw` Trial 0 (`stage1_ops = 8406 <= 65,536`, `m1.cH == 4`).
  - **Exploratory heuristic basis for Stage-1 success (`H3-advice-construction`, `eps_prep <= 0.001`):** ePrint 2026/1120 (Tables 21 & 23) solves this exact 39-round SFS path in `93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` compressions (`< 200 KiB` RAM) — **`> 2^38x` cheaper** than our charged `2^81`-compression budget (`sfs_collision = 1` verifies the `id=351` witness via literal compressions). Under independent-restart scaling at expected cost `<= 2^43` compressions across `2^81` budgeted compressions, `exp(-2^38) << 10^-6`, and we conservatively allocate exploratory heuristic allowance `eps_prep <= 0.001` inside `+0.002` slack (`0.392 - 0.001 = 0.391 > 0.39`).

- **Stage 2 — Non-Circular Round-15..12 Inversion, `popcount(r2)==8` Verification, Golden-Ratio Full-Period `2^24` Submask Bijection, Hard `mx = 10,000` Cap, and Complete 16-Word Output (`stage2_id351_search` at `L496-L539`):**
  Takes **ONLY** a verified Stage-1 round-16 SFS collision state `(ba, be, ca, ce, w0)` + random coins `orc` + loop bounds `(nt, ne, nl, mx=10000)` — receiving **ZERO `TA`, ZERO `TE`, ZERO `TW`, ZERO `EB1`, ZERO `K4C`, ZERO `R2`, ZERO `F2`:**
  1. `_j(..., 4, 12)` inverts rounds `15..12` backward on both messages; checks `(e0 >> 30) & 1 == 0`, `f0 == e0 ^ D8`, and exact round-9 diff `f1`.
  2. Derives `r2 = (e1 ^ f1) & M`, **verifies `popcount(r2) == 8`** via `Mach`-metered 32-bit loop (matching `id=351`'s `2^24` free `nr = ~r2 & M` space), solves the `<= 256`-point `r2` submask loop to derive `er = EB1 & R2`, and enforces a hard `ec < mx = 10,000` cap on qualifying tuples.
  3. Sweeps `nr` via the **PROVED FULL-PERIOD `nr`-BIJECTION** `st = (0x9e3779b9 & nr) | (nr & -nr)`, `qv = ((qv | r2) + st) & nr` (exact additive generator of `Z_{2^24}` on the 24 bits of `nr`), checking dual-target `m.iF11(wc - x)`, running the `< 32 KiB` (`hs[1024]`) chunked `F2` histogram, and writing the complete **16-word Stage-2 advice record `RM[ot:ot+16]`** (`T_A[0..3], T_E[0..3], T_W[0..3], er, r2, l0, best_cnt`).
  - **Live non-circular verification (`r39-transplant-claw` Trial 0):** Invoked directly on the verified Stage-1 SFS collision state `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], mx[12:16])` + `_o(9)` with `(nt=2, ne=9216, nl=512)` and zero Stage-2 advice inputs: derives `r2 == EB1 & R2`, discovers `stage2_cnt = 3 >= 1` dual-target `F11` classes, populates `RM[ot:ot+16]` (`c2 = 2 > 0`), runs in `stage2_ops = 208,759` ops (`m.p = 5145 <= 23,500`), and asserts **`m2.cH == 0`**.
  - **Worst-case Stage-2 budget (`< 2^45 << 2^50` aux ops, `0` compressions, `< 1 MiB` RAM):** Streaming up to `2^32` tuples (`~3e12` ops) + `<= mx = 10,000` qualifying tuples x `2^24` `nr`-bijection steps + `4,096` chunks totals `< 2^45 << 2^50` aux ops with `0` target compressions.
- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^81 = 2417851639229258349412352` target compressions (`N = 67,133`), `4,096 * 2^80 + 2^51 = 4951760157143772899410182144` aux word-RAM ops (`K = 6,375`), and `KS = 40000000` startup word-RAM ops (`K = 6,375`), giving `G_preproc = 31729788635887930034766010594816` gates and `preprocessing_log2 = ceil_12(log2(31729788635887930034766010594816 / 59,073)) = 88.795397592366`.

---

## 3. Zero-False-Merge `F9`-Biased Bijection and 7-Bit `C_w9` Screening

In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns satisfy four linear bit constraints on `w = W[9]`: `bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`. By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (TC - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, `L560`, acceptance `1/128`):** Requires `bit_0(Cw9) == 1` and middle nibbles `(Cw9 >> 8) & 15`, `(Cw9 >> 19) & 15`, `(Cw9 >> 23) & 15` each in `{6, 7, 8, 9}`, suppressing carries into target bits `{1, 12, 23, 27, 29}` and deriving the four `cv`-dependent linear targets `(c3, c9, c6, c0) = _f9t(m, Cw9)` via `t0 = 1 ^ bit_12(Cw9)`, `t1 = bit_23(Cw9)`, `t2 = bit_27(Cw9)`, `t3 = 1 ^ bit_1(Cw9) ^ bit_29(Cw9)`, `c3 = t0 ^ t2 ^ t3`, `c9 = t3`, `c6 = t0 ^ t1 ^ t3`, `c0 = t0 ^ t3`.
2. **Exact GF(2) RREF bijections (`_ma` at `L929`, `_mu` at `L930`, inline `claw` at `L694`):**
   - For 28-bit even `ze`, `_ma(ze) = (ze & 0x077FEFFF) | ((ze & (1<<12))<<16) | ((ze & (1<<23))<<7) | ((ze & (1<<27))<<4) | ((ze & 2)<<28)` injects 28-bit `ze` bijectively onto 32-bit even `a0` forcing `bit_12 = bit_23 = bit_27 = 0` and `bit_1 = bit_29`.
   - For 28-bit odd `zo` with `q = bit_8(zo)`, `_mu(zo, (c3,c9,c6,c0)) = (zo & 0x0BF7DFFF) | ((zo & (1<<13))<<15) | ((zo & (1<<19))<<10) | ((zo & (1<<26))<<5) | ((bit_2(zo)^q^c3)<<13) | ((bit_15(zo)^q^c9)<<19) | ((bit_9(zo)^q^c6)<<26) | ((q^c0)<<30)` solves the exact `4 x 32` GF(2) RREF system (`~4.85x` measured `F9` enrichment, zero false merges).
3. **Round-18..38 decoupling note:** Because `(a0, u)` enter the rounds `18..38` tail exclusively through `W[8..9]` (`F8 x F9_dom`) and recovered `(cv, W[0..7])` after exact 16-step reconvergence to fixed `(BA[16..19], BE[16..19], CA[16..19], CE[16..19])`, `_rm` directly samples `W[9]` from the exact 4-bit dominant-branch set `F9_dom` (`p9d`, `2,048` active patterns) and `W[8]` from `F8` (`p8`, `1,152` active patterns). Residual conditioning on `_ma(ze)` and `scr_cw9_m` is explicitly disclosed as a limitation in `H2-entries`.

---

## 4. Pure-Primitive 18-Counter Narrow-Width Word-RAM Architecture, Complete Online Algorithm, 130-Block 29-Bit `K4` Sweep, and `< 1 MiB` Memory Audit

### 4.1 Complete online algorithm specification (`Attack` `L597-L873`, `k4_drive` `L898-L905`)
Each window of `k4_drive` executes `Attack.run_window()` (`L873`) deterministically from uniform first blocks `M0`:
1. **Window setup (`ws()`, `L602`):** Draws uniform 512-bit `M0` via 2 `m.Q` calls, computes `cv = m.h(39, m0)`, computes `(cw, eb, c0, c1, c4, c5, CA1, Cw9) = _cm(m, cv)`, and retries up to `D_ = 32,768` until `scr_cw9_m(m, Cw9) == 1`. Builds the 161-word broadcast key mask register bundle `s.K` via pure fixed-arity `select`-based bit extractors `b2/b4/b8/b6/b3_/b1_` (using only metered `m.S` and 0-gate `m.R`), clears `tab[16384]`, `qw[640]`, `bmp[16]`, initializes `256` parallel lanes `LA[0..255]`, loads the `28`-word bit-sliced register bundle `s.P` from `RI[0..27]` via 28 explicit `m.d` calls, and resets `s.S`, `s.T` to compile-time zero-register bundle `_Z28` and `s.J = 0`. Zero dynamic list allocations (`[]`), zero `.append()`, and zero `tuple()` conversions occur anywhere in `_init_setup`, `Attack`, or `k4_drive`; fixed-arity Python tuples represent statically named scalar register bundles (all `245` words of `P/S/T/K` + `646` `step_syn_fixed` locals are billed in `K4_MEM`).
2. **Register-resident 256-lane DP claw walk (`i1()` `L53`, `step_syn_fixed` `L540`, `hit()` `L711`):** For up to `lim = WIN / 256 = 65,536` steps (extended `+25%` to `81,920` if `s.J < GATE` and `s.u == 0`), each step evaluates `step_syn_fixed(m, R, km)` (`1,135 c9` ops = `290,560` gates/step, `0` dynamic `d`/`t`, computing `pi(f_even(_ma(z)))` on even lanes and `pi(f_odd(_mu(z, cu)))` on odd lanes via 135 full adders `m.fa` + 27 muxes `m.my` over statically unrolled 28-word tuples and 161-word `km` with **ZERO dynamic indexing on register tuples**). Hit lanes pack up to 28 lane indices in a single 256-bit register via 0-gate `r(L(HL, 9), o3(l, 256))` (`pb`/`hg`/`dr`) and index the **100% lossless** `TABLE_WORDS = 16,384`-word (`2^14`) table via 0-gate `wd = m.R(rv, 9)` with 9-bit tag `rv & 511` (`5 + 14 + 9 = 28 = NB` bits -> zero false DP collisions) across 6 packed 42-bit slots using `select`-based 42-bit slot shifts `Sl`/`Sr` (`L107`) and lane shifts `L6`/`R6` (`L105`), enqueuing matching DP pairs into `qw[640]` and re-seeding hit lanes via `il()`.
3. **Batched deterministic backtracking & claw deduplication (`R()` `L38`, `claw()` `L694`, `kd()` `L629`):** When `qw` reaches `QF = 384` (or at window flush), `R()` aligns pairs in `s.S` up to `256` lanes at once and walks them forward in lockstep via `step_syn_fixed` until they merge (`claw()`). For each distinct even/odd merge `(ze, zo)`, `claw()` maps `(a0, u) = (_ma(ze), _mu(zo, cu))`, computes `W[9] = (TC - CA1 - a0 - s0(u)) mod 2^32`, filters by `F9`, computes `hi = ((FC + f_even(a0) - f_odd(u)) & M) >> 22`, checks the 4-bit kept-fibre mask `FM[hi >> 6]`, deduplicates `(a0, u)` in the `4,096`-slot hash table `kw_[1024]` / `bmp[16]` (`kd()`), and invokes `ke()` (`L639`) stopping immediately upon `s.J == GATE = 896` (`GFS`).
4. **29-bit branch-free 130-block `K4` sweep & collision verification (`kq()` `L683`, `k4()` `L553`, `kf()` `L640`):** Exploiting `id=351`'s low-22 x high-10 Cartesian structure (`q1` `L221` + `q2` `L329`), `KP` packs `130` 256-lane blocks (`2,340` words, `29,788` prefixes across `26` nonzero `FL2`s) with `MV = 0x1a400000` baked into `KL[fi]`. Unrolled `m8`/`m9` and branch-free `k4` evaluate 18-bit `a2 + w2b` addition + 29-bit `s0(y) == y + r0` carry propagation across 256 lanes simultaneously (`15` check bits -> `~900` `kf` calls/window). On any surviving lane, `kf()` checks bits `29..31` for active `d2` offsets, filters all 8 group mates via `WC`, reconstructs `W[0..15]` via `kw_m`, checks `W[9] == w9`, `W[17] == W7`, `F10`, and `F8`, and verifies `m.h(s.V, wm) == m.h(s.V, w2)` (packing `Msg_A = M0 || wm`, `Msg_B = M0 || w2` via `_p` on collision).

### 4.2 Exact 18-counter narrow-width `v7` pure-primitive `Mach` gate model (`L26-L102`)
Every operation in `_init_setup`, `stage1_sfs_search`, `stage2_id351_search`, `Attack`, and `k4_drive` executes strictly through `Mach` (`L26`), with **explicit static bit-width masking (`& M16`, `& M`, `& M64`, `& ONES`) on EVERY narrow-width arithmetic/logical/comparison/shift method** so narrow-width semantics are enforced in code on every call:
- **0-gate published primitives (`hashsmash-operation-gate-caps-v7.json`):** `n` (`not256 = 0`), `L`/`R` (`fixed-shift256 = 0`), `F` (`fixed-rotate256 = 0`), `Q` (`independent-uniform-random256 = 0`), register/local moves (`move256 = load-immediate256 = local_global_access = 0`), and the 256-bit word-RAM oracle load/store itself (`one-word-load256 = one-word-store256 = 0`, while every dynamic address computation + bounds check + clamp IS explicitly charged in `d`/`t` below).
- **18 metered non-zero published-cap counters (`hashsmash-operation-gate-caps-v7.json`):**
  - **`m.c0` (`integer_caps_by_width[16]: add = 74` gates):** 16-bit masked add/sub/inc `a1`/`b1`/`i1`, plus 16-bit effective-address addition `(a + i) & M16` inside every dynamic `d`/`t`.
  - **`m.c1` (`integer_caps_by_width[16]: unsigned_compare = 61` gates):** 16-bit unsigned comparisons `l1`/`g1` (`+1 c1, +1 cG`), plus 16-bit bounds comparison `q <= 23599` inside every dynamic `d`/`t`.
  - **`m.c2` (`integer_caps_by_width[16]: select = 48` gates):** 16-bit branchless clamp mux `min(q, 23599)` inside every dynamic `d`/`t` (total dynamic `ld`/`st` = `74 + 61 + 48 = 183` gates, zero branch needed).
  - **`m.c3` (`integer_caps_by_width[32]: add = 154` gates):** 32-bit masked modular add/sub/inc `a3`/`s3`/`i3`.
  - **`m.c4` (`integer_caps_by_width[32]: xor = 32` gates):** 32-bit masked bitwise logic `n3`/`o3`/`k3` (`+1 c4`), `S0`/`S1`/`s0`/`s1` (`+2 c4` via 0-gate fixed rotates/shifts + 2 XORs), `CH` (`+3 c4` via `g ^ (e & (f ^ g))`), `MJ` (`+4 c4` via `(a & b) ^ (c & (a ^ b))`), and `m.h` double-buffer index ops (`+2 c4`).
  - **`m.c5` (`integer_caps_by_width[32]: equal = 63` gates):** 32-bit masked equality comparisons inside `z3`/`j3`/`e3`/`q3` (`+1 c5, +1 cG`).
  - **`m.c6` (`integer_caps_by_width[32]: unsigned_compare = 125` gates):** 32-bit masked unsigned-order comparisons `o_` (`+1 c6`) and `l3`/`g3` (`+1 c6, +1 cG`).
  - **`m.c7` (`integer_caps_by_width[64]: add = 314` gates):** 64-bit masked modular add/sub `a6`/`s6`.
  - **`m.c8` (`integer_caps_by_width[64]: variable_logical_shift = 1,163` gates):** 64-bit masked variable logical shift `u6`/`v6` (`(a & M64) << / >> (k & 63)`).
  - **`m.c9` (`old_word_ram_primitive_caps: xor256 = 256` gates):** 256-bit `x`/`a`/`r` (`+1 c9`), `fa` (`+5 c9`), `my` (`+3 c9`), `x3`/`ax` (`+2 c9`), `mn` (`+3 c9`), `an` (`+1 c9`).
  - **`m.cA` (`old_word_ram_primitive_caps: add-mod-2^256 = 1,274` gates):** 256-bit `A`/`B`/`I`.
  - **`m.cB` (`old_word_ram_primitive_caps: equal256 = 511` gates):** 256-bit equality comparisons inside `z0`/`nz`/`eq`/`nq` (`+1 cB, +1 cG`).
  - **`m.cC` (`old_word_ram_primitive_caps: unsigned-order256 = 1,021` gates):** 256-bit unsigned-order comparisons inside `lt`/`ge` (`+1 cC, +1 cG`).
  - **`m.cD` (`integer_caps_by_width[256]: select = 768` gates):** 256-bit 2:1 bitwise mux `S(c, t, f)` (used in `L6`/`R6`/`Sl`/`Sr` and broadcast unpackers `b2..b31`).
  - **`m.cE` (`integer_caps_by_width[256]: ctz = 1,526` gates):** 256-bit trailing-zero count `C`.
  - **`m.cF` (`old_word_ram_primitive_caps: variable-rotate256 = 6,144` gates):** 256-bit variable rotates/shifts `V`/`W`/`U` (`variable-logical-shift256 = 6,137 <= 6,144`, conservatively charged at `6,144`).
  - **`m.cG` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates):** conditional branch inside every `l1`/`g1`, `z3`/`j3`/`e3`/`q3`, `l3`/`g3`, `z0`/`nz`/`eq`/`nq`, `lt`/`ge` (`1,532` gates, conservatively using the 256-bit branch cap even on 16/32-bit branches).
  - **`m.cH` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates):** literal 39-round SHA-256 compression in `m.h` (`L76`), which also bills `+2 c4` and `32 x (d/t)` (`+32 c0, +32 c1, +32 c2` = `5,856` gates) for all RAM transfers with ZERO slices.
- **Exact gate-decomposition audit of every composite `Mach` helper (`L56-L108`):**

| Helper (`r39joint_k8_f9syn_k4.py`) | Exact Lowering | Counter Charge | Exact Gate Cost |
|---|---|---|---:|
| `d(a,i)` / `t(a,i,v)` (`L56-L57`) | 16-bit EA `add` (`74`) + clamp `unsigned_compare` (`61`) + clamp `select` (`48`) + 0-gate oracle word read/write | `+1 c0, +1 c1, +1 c2` | `183` |
| `l1`/`g1` (`L54-L55`) | 16-bit `unsigned_compare` (`61`) + `conditional-branch256` (`1,532`) | `+1 c1, +1 cG` | `1,593` |
| `z3`/`j3`/`e3`/`q3` (`L64-L67`) | 32-bit `equal` (`63`) + `conditional-branch256` (`1,532`) | `+1 c5, +1 cG` | `1,595` |
| `l3`/`g3` (`L68-L69`) | 32-bit `unsigned_compare` (`125`) + `conditional-branch256` (`1,532`) | `+1 c6, +1 cG` | `1,657` |
| `z0`/`nz`/`eq`/`nq` | `equal256` (`511`) + `conditional-branch256` (`1,532`) | `+1 cB, +1 cG` | `2,043` |
| `lt`/`ge` | `unsigned-order256` (`1,021`) + `conditional-branch256` (`1,532`) | `+1 cC, +1 cG` | `2,553` |
| `S0`/`S1`/`s0`/`s1` (`L83-L86`) | 0-gate fixed rotates/shifts + 2 32-bit XORs | `+2 c4` | `64` |
| `CH` / `MJ` (`L87-L88`) | `CH`: `g^(e&(f^g))` (`+3 c4`); `MJ`: `(a&b)^(c&(a^b))` (`+4 c4`) | `+3 c4` / `+4 c4` | `96` / `128` |
| `iF` / `iF11` (`L89-L90`) | Calls metered `a3`, `s0`, `s3`, `e3` (1 or 2 targets) | Exact callee sum | Exact callee sum |
| `L6`/`R6` (`L105-L106`) | 1 `n3` (`32`) + 1 `u6`/`v6` (`1,163`) + 3 256-bit `select` (`2,304`) + 0-gate `F`/`R` | `+1 c4, +1 c8, +3 cD` | `3,499` |
| `Sl`/`Sr` (`L107-L108`) | 3 256-bit `select` (`2,304`) + 0-gate `L`/`R` | `+3 cD` | `2,304` |
| `fa`/`my`/`x3`/`ax`/`mn`/`an` (`L91-L96`) | 256-bit logic (+5/+3/+2/+2/+3/+1 `c9`) | `+5/+3/+2/+2/+3/+1 c9` | `1,280`..`256` |
| `Z(n)` (`L98`) | Static `RM` bump pointer (`a1` + `l1(23500, s.p)` + `_z`); ZERO dynamic allocation | Exact callee sum | Exact callee sum |
| `h(c,w)` (`L76`) | `+2 c4` + `24 d` + `8 t` (`+32 c0/c1/c2`) + `1` `_h` compression (`+1 cH`) | `+32 c0/c1/c2, +2 c4, +1 cH` | `5,920 + 67,133` |

- **Theorem 4.1 — Static Worst-Case Inter-Guard Reserve Proof & Unconditional Zero-Overshoot Enforcement (`WMAX_CAP`, `GB_C`, PROVED, ZERO reliance on `check=1` assertions or sampled panels):**
  Every `C(q)` (`L44`) snapshots `c = m.T()` and evaluates all 18 comparisons `o_(w[i], a3(c[i], q[i]))` OR-combined via `o3` and branched via `j3`, executing exactly `_EX = (0,0,0, 18,17,1,18, 0,0, 0,0,0,0,0,0,0, 1, 0)` (`55` ops = `5,698` gates). Because `max_i WMAX_CAP[i] = 172,000,000` and `max_i q[i] = 600,000`, `c[i] + q[i] <= 172,600,000 << 2^32` on every call (zero 32-bit wraparound); inside `k4_drive`, `total[k] + WMAX_CAP[k] < 2^102 << 2^256` (zero 256-bit wraparound).
  Every inter-guard code segment from any guard `g_t` to the next guard `g_{t+1}` (or window exit), **including `_EX` for `g_{t+1}` itself**, is bounded statically by exact finite loop counts:

| Inter-Guard Segment (source lines) | Finite Loop Invariant | Exact Static Worst-Case Bound (key counters, incl. `_EX`) | Enforced Reserve (`q`) |
|---|---|---|---|
| `ws()` retry iter (`L602`) | Fixed `8`, `8`, `3` iters + `1 m.h` | `c0/c1/c2 <= 100`, `c4 <= 120`, `cG <= 60`, `cH <= 1` | `gw = (256,)*7+(64,64,256,64,128,64,128,0,64,256,2)` |
| `ws()` post-screen init (`L619`) | Fixed `16384 + 640 + 16 + 256 + 28` + `161` `sel` | `c0/c1 <= 35,200`, `c2/cG <= 17,600`, `cD <= 200`, `cH = 0` | `gf = (80000,)*3+(4096,4096,2048,4096,1024,1024,4096,1024,2048,512,4096,0,512,80000,0)` |
| `16 x iter1()` or `cutscan() + 15 x iter1()` (`L53`, `L873`) | `<= 256` lanes/step (`<= 4,096` hits) + `<= 256` `cl()` | `c0 <= 32,768`, `c1/c2 <= 28,688`, `c3 <= 4,146`, `c4 <= 69,713`, `c5 <= 8,241`, `c6 <= 32,786`, `c7 <= 12,304`, `c8 <= 8,192`, `c9 <= 534,384`, `cA <= 4,096`, `cB <= 32,864`, `cC <= 256`, `cD <= 49,152`, `cE <= 8,192`, `cF = 0`, `cG <= 73,921`, `cH = 0` | `g8 = (60000,60000,60000,20000,100000,20000,50000,20000,20000,600000,10000,50000,500,70000,15000,4000,100000,0)` |
| `stage2()` init + `8` iters (`L38`) | `s.qn <= QF-1+256 = 639 < 640` => `<= 767` `wh` + `<= 639` `qw` = `<= 1,406` `qins`; `_dre` calls `C(g8)` | `c0/c1/c2 <= 4,812`, `c4 <= 5,212`, `c8 <= 1,406`, `c9 <= 122,200`, `cD <= 4,218`, `cG <= 9,624`, `cH = 0` | `g8` (all 18 coords `>= 4.9x` above bound) |
| `_dre()` non-`kd` lanes (`L694`) | `<= floor(256/9) = 28` lanes in `EH`; `kd` calls `C(g8)` | `c0/c1/c2 <= 56`, `c4 <= 1,568`, `c9 <= 56`, `cF <= 28`, `cH = 0` | `g8` |
| `kd()` linear probe (`L629`) | `s.J <= GATE-1 = 895` occupied in `4,096`-slot table => `<= 896` probes | `c0 <= 2,696`, `c1/c2 <= 1,797`, `c9 <= 901`, `cB <= 897`, `cF <= 1,796`, `cG <= 1,796`, `cH = 0` | `g8` (all 18 coords `>= 2.2x` above bound) |
| `kq()` 130 blocks + `kf()` non-`h` (`L683`, `L640`) | `26 fi`, `130` `k4` blocks, `4 x 3` bits; `kf` guards entry/`h2`/`k`/`kb` | `c0/c1/c2 <= 2,600`, `c9 <= 32,000`, `cD <= 780`, `cG <= 450`, `cH = 0` | `g8` |
| `kf()` `kb` compression verify (`L666`) | `1 kw_m` + `_ew` + `iF` + `16 w2` + `2 m.h` + `8 cmp` + `2 _p` | `c0/c1/c2 <= 500`, `c3/c4 <= 320`, `cG <= 201`, **`cH <= 2`** | `gF = g8[:17] + (4,)` (`2x` margin on `cH`) |
| Final `run_window` exit (`L873`) | `0` ops after `C(g0)` | `c[k] <= _EX[k]` (`18 c3, 17 c4, 1 c5, 18 c6, 1 cG`, `0` others) | `g0 = (128,)*7+(64,64,128,64,128,64,128,0,64,128,0)` |

  **Proof of unconditional per-window & global zero-overshoot (induction on guard executions, valid identically for production `check = 0`):**
  1. *Base case:* On entry to `ws()`, `c[k] = 0`, and `0 + gw[k] <= 256 < min_k WMAX_CAP[k] = 2,000`.
  2. *Inductive step:* Whenever guard `g_t` with reserve `R_t` passes without raising `CS_`, `c_t[k] + R_t[k] <= WMAX_CAP[k]` holds for all `k = 0..17`. By the table above, every possible execution path from `g_t` to the next guard `g_{t+1}` (including `_EX` for `g_{t+1}` itself) increments counter `k` by at most `R_t[k]`. Hence, whether `g_{t+1}` passes or raises `CS_` (terminating a failed/capped window immediately without executing any further `Mach` ops), `c_{t+1}[k] <= c_t[k] + R_t[k] <= WMAX_CAP[k]` holds unconditionally for all `k = 0..17`.
  3. *Window & global corollary:* Every execution path of `Attack.run_window()` — completed, `GFS`, `s.sk == 1`, or `CS_`-capped — terminates with **`0 <= X_{i,k} <= WMAX_CAP[k]` unconditionally** (zero reliance on `check=1` assertions; corroborated empirically with `0 / 13,315` guard violations and `max_d = (34620, 34624, 17324, 224, 1978, 262, 536, 455, 380, 37224, 190, 1123, 3, 1710, 368, 32, 17305, 2)` across all `13,315` windows). Inside `k4_drive` (`L898-L905`), the pre-launch test `if T(GB_C[k], D(total[k], WMAX_CAP[k])): break` ensures that for every window launched (including failed/capped and amplified windows), `total_after[k] = total_before[k] + X_{i,k} <= total_before[k] + WMAX_CAP[k] <= GB_C[k]` holds **deterministically on every execution path with zero overshoot**. Thus every online category in `gate-ledger.json` is a **proved worst-case `program_enforced_limit`** (NOT sample-scaled; `MU[0..17]` enters ONLY Section 6.1's Hoeffding tail probability bound on how often the hard stop `GB_C` triggers). $\square$

### 4.3 Complete Total-Allocated `RM = [0]*23600` Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase, `memory_log2_bytes = 20.0`)
The fixed hardware word-RAM bank is represented in the Python simulator by the single static flat array **`RM = [0] * 23600` (`L19`, `23,600 * 32 = 755,200 B` total)** — no runtime heap allocation occurs — and **`_init_setup()` (`L432`) explicitly zero-initializes all `23,600` words (`_z(m, 0, 23600)`) and loads all `191` `_ROM` constants via metered `m.t(0, j, _ROM[j])`**, so zero words rely on host pre-zeroing or unmetered slice assignment. We bill **ALL `23,600` words** unconditionally in EVERY phase — plus **`1,000` stack/register words (`32,000 B`)** explicitly covering all `646` `step_syn_fixed` locals (`20,672 B`) + all `245` register-tuple words (`P[28], S[28], T[28], K[161]` = `7,840 B`) + `109` outer frame/scalar registers (`3,488 B`, incl. `k4_drive`'s 18 scalar accumulators `a..t`), plus a **`250,000 B` instruction-code/runtime envelope**:
- **Total unconditional machine footprint (ZERO omitted words in `RM`):** `755,200 + 250,000 + 32,000 = 1,037,200 B = K4_MEM <= 1,048,576 B = 2^20` (**`11,376 B` = `11.1 KiB` strict headroom below `1 MiB`**, `memory_log2_bytes = 20.0`, **`0.0` memory penalty**).

| Execution Phase | Live `RM` Bump-Pointer Peak (`m.p <= 23,500` enforced at `L98`) | Unconditional Full `RM[23,600]` + `1,000` Reg/Stack Words | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|:---:|
| **Phase S (`_init_setup()`, `L432-L449`)** | **`22,338 <= 23,500`** (`RM[0..299]` ROM + persistent `RM[300..4060]` + `D` + `q1`/`q2` scratch; reclaimed to `_SP = 4,061` on exit) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Phase W (`k4_drive` + `Attack`, `L597-L905`)** | **`23,259 <= 23,500`** (`_SP = 4,061` + `tab[16384], kw_[1024], qw[640], wh[512], LA[256], ...`; `Mach.h` at `RM[23584..23599]`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 1 (`stage1_sfs_search`, `L470`)** | **`4,205 <= 23,500`** (`_SP = 4,061` + `144` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 2 (`stage2_id351_search`, `L496`)** | **`5,145 <= 23,500`** (`_SP = 4,061` + `1,084` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 88.795397592366`, `<= 1,024 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L432-L449`) executes once deterministically at startup using 100% `Mach`-metered flat-RAM word operations inside `RM[0..23599]` — starting with explicit metered zero-initialization `_z(m, 0, 23600)` of all `23,600` RAM words and metered `m.t(0, j, _ROM[j])` loading of all `191` ROM constants (peak `m.p = 22,338 <= 23,500`, reset to `_SP = 4,061` on exit), measuring exact `K4_SETUP = 30,478,437 <= KS = 40,000,000` with `_BH = 0` (charged at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 88.795397592366`):** Full from-scratch Stage-1 + Stage-2 advice construction (Section 2.6) is unconditionally charged at **`2^81 = 2417851639229258349412352` target compressions** (`N = 67,133`) **plus** `4,096 * 2^80 + 2^51 = 4951760157143772899410182144` auxiliary word-RAM ops (`K = 6,375`) **plus** `KS = 40000000` startup ops (`K = 6,375`), totaling `G_preproc = 31729788635887930034766010594816` Boolean gates = `2^88.795397592366` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 88.795397592366`).

---

## 5. Fresh Empirical Panels (28-Way Bonferroni Simultaneous Bounds: 21 Distribution-Free + 7 Heuristic Student-t) and Exhaustive Proofs

Across all **28** statistically estimated ledger parameters (28-way Bonferroni `alpha_i = 0.01 / 28 = 1/2800`):
- **21 finite-sample distribution-free bounds (ZERO normality assumption):** exact Clopper-Pearson on `R_LB`, exact Clopper-Pearson on cross-claw `EPS_KEY` (`1 / 51,336 <= 2.02e-04 << 2^-11`), and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** ($\bar{X} \pm \sqrt{2 V_n \ln(2/\alpha_i)/n} \pm \frac{7 M \ln(2/\alpha_i)}{3(n-1)}$ with $\ln(2/\alpha_i) = \ln(5600) \approx 8.630522$) on all 19 deterministically bounded means (`MU[0..17]` in `[0, WMAX_CAP[k]]` on `n = 1,024`; `EN_LB` in `[0, 102,942,520]` on `n = 8,192`).
- **7 heuristic Student-t normal-approximation bounds (exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`df = 1,023`, `t_{1023} = 3.394362081750`) and 4-carrier `p_tail` on `mate-112-v16` (`df = 111`, `t_{111} = 3.481395102779`).

### 5.1 Fresh 5,120-window 18-counter selection / capped held-out panel (`R_LB` and Maurer-Pontil Empirical Bernstein `MU[0..17]`)
- **0-op C-vs-Python parity (Appendix A):** `walk_engine_v16.c` was verified **100.000000% 0-op identical** to shipped `Attack` across 3 full `win = 2^24` windows (`seeds 8,000,001..8,000,003`, `check=1`, frozen `WMAX_CAP`): exact 18-tuple `(c0..cH)`, exact `cnt = 896`, exact `f9` & `f9k`, and all `2,688` 3-tuple claws `(a0, a1, u)` bit-for-bit identical, **`DIFF = (0,)*18`**, `guard_fail = 0`.
- **Selection panel (`8,100,001..8,104,096`, `4,096` windows, uncapped):** `4,096 / 4,096` saturated `GATE = 896` (`0` guard violations, mean `53.200B` gates/window), selection `max(rmax) = (7479461, 6538807, 6039479, 1877528, 7226215, 1248812, 1682414, 881413, 1047345, 151870482, 370986, 3370176, 1023, 4660006, 677307, 36588, 5870471, 1100)`. Freezing the 18-tuple cap strictly from the selection panel with `>= 9.4 sigma` headroom above mean gives **`WMAX_CAP = (8200000,7200000,6600000,2200000,8400000,1500000,1950000,1050000,1250000,172000000,450000,3900000,2000,5300000,800000,60000,6800000,3000)`**.
- **Disjoint held-out pricing directly under frozen `WMAX_CAP` (`8,200,001..8,201,024`, `1,024` windows, Appendix E.1 block SHA-256 `6e8c54011dc3013027d121ea43ffad0143cb0daca366a93db22b572db0e82ff0`):**
  - Executed **directly under `WMAX_CAP`**: **`1,024 / 1,024`** completed all `896` claws uncapped (`0` cap hits, `0` guard violations, mean `53.084B` gates/window).
  - **Finite-sample distribution-free Clopper-Pearson retention (`R_LB`):** `S_full = 1,024 / 1,024`, `(1/2800)^{1/1024}` rounded down at 8 decimals -> **`R_LB = 0.99227862`**.
  - **Finite-sample distribution-free Maurer-Pontil (2009, Thm 4) Empirical Bernstein UCBs (`n = 1,024`, `X_k in [0, WMAX_CAP[k]]`, `ln(5600)`):**
    - `c0 (a16)` (`74` gates): mean `6,957,167.14`, s.d. `132,177.08`, skew `+0.241`, max `7,524,073 <= 8,200,000` -> **`MU_0 = 7135747`**
    - `c1 (o16)` (`61` gates): mean `6,100,131.82`, s.d. `108,761.48`, skew `+0.245`, max `6,566,684 <= 7,200,000` -> **`MU_1 = 6255986`**
    - `c2 (s16)` (`48` gates): mean `5,632,898.19`, s.d. `99,267.07`, skew `+0.241`, max `6,060,126 <= 6,600,000` -> **`MU_2 = 5775709`**
    - `c3 (a32)` (`154` gates): mean `1,672,356.39`, s.d. `52,155.00`, skew `+0.233`, max `1,895,292 <= 2,200,000` -> **`MU_3 = 1722436`**
    - `c4 (b32)` (`32` gates): mean `6,390,284.79`, s.d. `207,734.89`, skew `+0.221`, max `7,288,193 <= 8,400,000` -> **`MU_4 = 6582611`**
    - `c5 (e32)` (`63` gates): mean `1,100,516.37`, s.d. `36,092.67`, skew `+0.219`, max `1,257,549 <= 1,500,000` -> **`MU_5 = 1134731`**
    - `c6 (o32)` (`125` gates): mean `1,459,841.06`, s.d. `49,061.14`, skew `+0.226`, max `1,673,279 <= 1,950,000` -> **`MU_6 = 1504597`**
    - `c7 (a64)` (`314` gates): mean `784,049.98`, s.d. `22,386.13`, skew `+0.215`, max `882,620 <= 1,050,000` -> **`MU_7 = 807626`**
    - `c8 (v64)` (`1,163` gates): mean `930,046.35`, s.d. `27,917.49`, skew `+0.218`, max `1,052,264 <= 1,250,000` -> **`MU_8 = 958278`**
    - `c9 (b256)` (`256` gates): mean `139,160,203.62`, s.d. `3,423,735.92`, skew `+0.208`, max `154,246,074 <= 172,000,000` -> **`MU_9 = 142990558`**
    - `cA (a256)` (`1,274` gates): mean `325,507.62`, s.d. `8,906.94`, skew `+0.215`, max `364,808 <= 450,000` -> **`MU_10 = 335523`**
    - `cB (e256)` (`511` gates): mean `3,025,891.33`, s.d. `84,077.28`, skew `+0.217`, max `3,395,302 <= 3,900,000` -> **`MU_11 = 3113580`**
    - `cC (o256)` (`1,021` gates): mean `1.75`, s.d. `2.59`, skew `+2.655`, max `23 <= 2,000` -> **`MU_12 = 42`**
    - `cD (s256)` (`768` gates): mean `4,237,402.28`, s.d. `100,590.72`, skew `+0.213`, max `4,675,723 <= 5,300,000` -> **`MU_13 = 4354794`**
    - `cE (z256)` (`1,526` gates): mean `606,916.92`, s.d. `15,835.91`, skew `+0.217`, max `676,290 <= 800,000` -> **`MU_14 = 624722`**
    - `cF (v256)` (`6,144` gates): mean `13,747.29`, s.d. `1,968.35`, skew `+1.830`, max `26,509 <= 60,000` -> **`MU_15 = 15184`**
    - `cG (br)` (`1,532` gates): mean `5,238,870.09`, s.d. `151,655.78`, skew `+0.221`, max `5,902,142 <= 6,800,000` -> **`MU_16 = 5392419`**
    - `cH (oh)` (`67,133` gates): mean `125.26`, s.d. `119.69`, skew `+1.960`, max `917 <= 3,000` -> **`MU_17 = 200`**

### 5.2 Independent `F8` entry panel (`EN_LB` via Maurer-Pontil Empirical Bernstein on `8,192 x 8 = 65,536` real claws) and Deterministic Pointwise Cross-Claw Ceiling (`M_EN = 102,942,520`)
From `8,192` fresh independent `scr_cw9_m`-screened windows (`seeds 8,300,001..8,308,192`, run directly under frozen `WMAX_CAP`: **`8,192 / 8,192` full windows, `0` guard violations, mean `53.171B` gates/window**), extracting `8` evenly spaced claws `[0, 112, 224, ..., 784]` per window (`65,536` real claws; exact C counter `en_f8_351_v16.c` self-checked against full `ref_w8`; Appendix E.2 block SHA-256 `b420e6bd9bc9ee9aee2605f5f022e52fcfc4bca97999d74e513e35118e03ee4a`):
- **Deterministic pointwise range (PROVED/EXHAUSTIVE):** Every kept claw lies in one of the 6 kept fibres of `id=351`, whose exhaustively proved maximum valid entry count is `M_EN = EN[hi=2] = 102,942,520`. Hence `0 <= X_c <= M_EN` holds **deterministically for EVERY single one of the `896` claws in EVERY window**.
- **Finite-sample distribution-free Maurer-Pontil Empirical Bernstein `EN_LB` (`n = 8,192`, `[0, 102,942,520]`):** per-window 8-claw average `we_w` has mean `4,297,893.79` (s.d. `877,511.12`; exact `F8/TOT` ratio `0.07028186` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.044%`), giving distribution-free lower bound **`EN_LB = 4004525.53`**.
- **Deterministic pointwise cross-claw bound (PROVED, ZERO exchangeability or stationarity assumption):** Because $0 \le X_{c'} \le M_{\text{EN}} = 102,942,520$ deterministically for EVERY claw $c' \in \{0..895\}$, $X_c X_{c'} \le M_{\text{EN}} \cdot X_c$ pointwise on every outcome, giving $\mathbb{E}[X_c X_{c'} \mid E_{\text{full}}] \le 102,942,520 \cdot \mathbb{E}[X_c \mid E_{\text{full}}]$ for every distinct ordered pair `(c, c')`.

### 5.3 Exhaustive `2^32` 4-Carrier 192-Group Row-19 Mate Proof, `6,144`-`w` Exact Entry-Level `equal-G` Panel, and Cross-Claw Control (`EPS_KEY = 2^-11`)
1. **Exhaustive `2^32` 4-carrier 192-group row-19 mate exclusion (EXHAUSTIVE, exact across the FULL 4-carrier union `C0 U C1 U C2 U C3`):**
   - For any pair `(e, e')` of distinct mates (`b3 = a3 + dd != a3`) colliding along ANY of the 4 carriers `C0..C3` (same-carrier OR cross-carrier), round 18 must keep `E1[22] == E2[22]` and `A1[22] ^ A2[22] in {0x40000000 (C0..C2), 0xc0000000 (C3)}`, and round 19 must admit `dA[23] == 0` and `dE_xor[23] == 0x80020`.
   - Exhaustive `2^32` enumeration (`mate_row19_4c_v16.c`) over ALL `2^32` words `W[18]` finds exact union `|P_4c| = 73,216` (`65,536` from `C0..C2` + `7,680` from `C3`) and exact difference set `|D_4c = (P_4c - P_4c) mod 2^32| = 11,428,043`.
   - Exhaustive `2^32` enumeration of `Delta(W[3], dd) = (s0(W[3] + dd) - s0(W[3]) - dd) mod 2^32` across **all `26` distinct nonzero mate offsets** in all `192` `MV = 0x1a400000` groups (`size = 8`, `7` distinct mates per class) proves `0` occurrences of `Delta == 0` and worst single-offset hit count **`125,952 / 2^32`** (attained at `dd = 0x00400000`), yielding exact pointwise 7-mate upper bound **`eps_mate = 7 * 125,952 / 2^32 = 881,664 / 2^32 = 0.00020528`** and **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** covering ALL same-carrier and cross-carrier mate pairs across `C0..C3` (corroborated live by **`0 / 571`** `F8`-passing mates past round 19 across `6,356` mates in `mate-112-v16`).
2. **Exact entry-level `6,144`-`w` 6-`FIB` `equal-G` panel (Appendix E.5 block SHA-256 `6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770`):**
   - Bounding the conditional collision probability of `e' != e` trivially by `<= 1` cancels `2^-32 * p_F8 * p_tail` identically, leaving $R_{\text{eq}}(fi, w) := (\sum_g S(g)^2 - \sum_k m(k)^2) / \text{EN}[fi]$ with zero truncation:

| `hi` | `fib` | `EN` | Distinct Keys | Draws `n` | Mean `R_eq` | s.d. | Bonf-28 UCB | `max S` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0x008d17b4` | `102,942,520` | `32,182,636` | `1024` | `2.4825605291e-02` | `7.4893346077e-04` | `0.024905` | `24` |
| `770` | `0xc08d17b4` | `102,761,816` | `32,106,422` | `1024` | `2.4814638146e-02` | `7.9037670015e-04` | `0.024898` | `28` |
| `258` | `0x408d17b4` | `34,374,408` | `10,752,950` | `1024` | `9.1703691236e-03` | `6.5384113804e-04` | `0.009240` | `24` |
| `514` | `0x808d17b4` | `34,193,704` | `10,676,736` | `1024` | `9.1471566803e-03` | `6.6384438887e-04` | `0.009218` | `24` |
| `1` | `0x004d17b4` | `30,920,328` | `13,799,136` | `1024` | `7.6566742405e-03` | `3.7102519441e-04` | `0.007696` | `12` |
| `769` | `0xc04d17b4` | `30,868,248` | `13,766,862` | `1024` | `7.6321047805e-03` | `3.5871764400e-04` | `0.007670` | `12` |

   - Worst fibre `hi = 2` has mean `2.4825605291e-02` (vs `EN/2^32 = 0.02396817`), s.d. `7.4893346077e-04`, and maximum Bonferroni-28 heuristic Student-t UCB (`df = 1,023`, `t = 3.394362081750`) **`R_EQ_UB = 0.024906`**.
3. **Cross-claw parity & finite-sample Clopper-Pearson `EPS_KEY = 2^-11` (`H-cross-claw`, exact `xd` at `L944`):** Across `51,336` backward-reconverged `xd` trials/arm in `mate-112-v16`, `xa18 = 25,874` (`50.40%`) vs `xu18 = 25,549` (`49.77%`, `ratio = 1.01272`), and **`xa20 = 1 / 51,336`**, **`xu20 = 0 / 51,336`**. The exact finite-sample distribution-free Bonferroni-28 Clopper-Pearson upper bound on `1 / 51,336` is `2.019489e-04`, giving a **`2.4x` conservative safety margin** below our declared ceiling **`EPS_KEY = 2^-11 = 4.882812e-4`**.

### 5.4 Four-Carrier Pairwise-Disjoint SMC Tail Panel (`C0..C3`, `p_tail = 2^-74.554460`, `112`-run `mate-112-v16` panel + 14 organizer Docker KATs)
Inside `_rc_` (`L1113`), we evaluate **four pairwise-disjoint XOR-state collision carriers** `C0..C3` distinguished by the exact 3-word deterministic differential signature `(A1[22]^A2[22], E1[24]^E2[24], E1[26]^E2[26])`:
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

- **Direct parity-01 4-carrier Bonferroni-28 heuristic Student-t LCB (`df = 111`, `t = 3.481395102779`):** mean `2^-74.249820` (s.d. `2.5763e-23`, `CV = 0.5787`, sample skew `+1.521`; diagnostic `100,000`-resample bootstrap lower `1/2800` quantile `2^-74.516378 > 2^-74.554460`). Rounded conservatively down at 6 decimals: **`p_tail = 2^-74.554460`** (explicitly disclosed as a heuristic normal-approximation lower bound under `H2-entries`).

---

## 6. Probability Space, Exact `Z_i^(4c)` & `1/R_LB`-Conditioned Second-Order Bonferroni Proof (`>= 0.392 > 0.39`), 18-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 18-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed `<= 1,024 B` advice (with exploratory heuristic offline construction allowance `eps_prep <= 0.001` under `H3-advice-construction`), the online random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.Q(s.O)` (until `scr_cw9_m` passes, capped at `D_ = 32,768`) and walks deterministically from `RI` on `step_syn_fixed`. `E_succ` is the event that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` before exhausting any of the 18 global budgets `GB_C[0..17]`.
- **Single-window second-order Bonferroni lower bound on `Z_i := Z_i^(4c)` conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 896 \}$:**
  Define $Z_i := Z_i^{(\text{4c})}$ to count evaluated `(claw, a2, a3)` triples in window $i$ hitting `F8 x F9_dom x F10 x F11`, hitting `W[17] == W7`, and producing a full 39-round collision along ANY of the 4 pairwise-disjoint carriers `C0 U C1 U C2 U C3`. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99227862$. Conditional on $E_{\text{full}}$, under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 896 \cdot 4004525.53 \cdot 2^{-32} \cdot 2^{-74.554460}, \qquad \mu_w := R_{\text{LB}} \cdot 896 \cdot 4004525.53 \cdot 2^{-32} \cdot 2^{-74.554460}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated 4-carrier colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes — **dividing ALL three terms by $R_{\text{LB}}$**:
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded across ALL same-carrier and cross-carrier pairs in `C0..C3` by `(eps_mate / 2) / R_LB = (881,664 / 2^33) / R_LB` (`H7-mate-row19`, exhaustive `2^32` proof on `P_4c`);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by `(R_EQ_UB / 2) / R_LB = (24906 / 2,000,000) / R_LB` (`H-equal-G-transfer`);
  3. **Distinct claws `c != c'`:** bounded via deterministic pointwise ceiling $X_{c'} \le M_{\text{EN}} = 102,942,520$ and `EPS_KEY = 2^-11` (`2.4x` above Clopper-Pearson UCB `2.02e-04` on `1 / 51,336`) by `(895 * 102,942,520 / 2^43) / R_LB` (`H5-w17-uniform`, `H-cross-claw`).
  Applying the second-order Bonferroni inequality in $(\Omega, \mathbb{P}(\cdot \mid E_{\text{full}}))$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ yields:
  $$P(Z_i \ge 1) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{9891314733474425}{426180422142001152} \approx 0.02320922.$$
- **Independent-window amplification & 18-way Hoeffding union bound (`P(E_succ) >= 0.392 - 0.001 = 0.391 > 0.39`):** Setting `delta = 2^-40` (`delta_k = 2^-45` per counter, 18-way union `18 * 2^-45 = (18/32) * 2^-40 < 2^-40`) and targeting strict **`+0.002` slack** above `0.39`:
  $$\lambda = \frac{-\ln(0.608 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 17047379589247431422415,$$
  gives unconstrained collision probability `>= 0.392 + 2^-40`. By Hoeffding's inequality on independent capped counters `X_{i,k} in [0, WMAX_CAP[k]]` with population mean `<= MU[k]` (`H-global-cost-transfer`), `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^45) / 2))`, and adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` yields `GB_C[k] = HB_k + WMAX_CAP[k]`:
  - **`GB_C[0] (c0 (a16)) = 121645787766061704731761284622 + 8200000 = 121645787766061704731769484622`**
  - **`GB_C[1] (c1 (o16)) = 106648168050730171594004856976 + 7200000 = 106648168050730171594012056976`**
  - **`GB_C[2] (c2 (s16)) = 98460703723435808799456937122 + 6600000 = 98460703723435808799463537122`**
  - **`GB_C[3] (c3 (a32)) = 29363020311319360758209409569 + 2200000 = 29363020311319360758211609569`**
  - **`GB_C[4] (c4 (b32)) = 112216268409686862228920578148 + 8400000 = 112216268409686862228928978148`**
  - **`GB_C[5] (c5 (e32)) = 19344190089459762538600172612 + 1500000 = 19344190089459762538601672612`**
  - **`GB_C[6] (c6 (o32)) = 25649436188848383639046652176 + 1950000 = 25649436188848383639048602176`**
  - **`GB_C[7] (c7 (a64)) = 13767906988686950853207580863 + 1050000 = 13767906988686950853208630863`**
  - **`GB_C[8] (c8 (v64)) = 16336128818669379616285482410 + 1250000 = 16336128818669379616286732410`**
  - **`GB_C[9] (c9 (b256)) = 2437614319992988282166138348549 + 172000000 = 2437614319992988282166310348549`**
  - **`GB_C[10] (cA (a256)) = 5719787942155096563106481220 + 450000 = 5719787942155096563106931220`**
  - **`GB_C[11] (cB (e256)) = 53078380143499949654553516542 + 3900000 = 53078380143499949654557416542`**
  - **`GB_C[12] (cC (o256)) = 715989943779639364023800 + 2000 = 715989943779639364025800`**
  - **`GB_C[13] (cD (s256)) = 74237826353709984071092587116 + 5300000 = 74237826353709984071097887116`**
  - **`GB_C[14] (cE (z256)) = 10649873072166332750786891496 + 800000 = 10649873072166332750787691496`**
  - **`GB_C[15] (cF (v256)) = 258847411714070416046420450 + 60000 = 258847411714070416046480450`**
  - **`GB_C[16] (cG (br)) = 91926613600776285533987728738 + 6800000 = 91926613600776285533994528738`**
  - **`GB_C[17] (cH (oh)) = 3409475919396357150906555 + 3000 = 3409475919396357150909555`**
  Subtracting `18 * 2^-45 < 2^-40` (18-way Hoeffding budget stops) leaves online collision probability `>= 0.392`, and subtracting `eps_prep <= 0.001` leaves **`P(E_succ) >= 0.391 > 0.39`**. On **every** execution path, `sc[k] <= GB_C[k]` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`, `hashsmash-operation-gate-caps-v7.json`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.C` or proved deterministically worst-case:

| Ledger Item | Count Basis | Published Cap (`v7`) | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_add16` (`m.c0`) | `program_enforced_limit` | `add[16] = 74` | `121645787766061704731769484622` | `9001788294688566150150941862028` | `0.94%` |
| `online_ord16` (`m.c1`) | `program_enforced_limit` | `unsigned_compare[16] = 61` | `106648168050730171594012056976` | `6505538251094540467234735475536` | `0.68%` |
| `online_sel16` (`m.c2`) | `program_enforced_limit` | `select[16] = 48` | `98460703723435808799463537122` | `4726113778724918822374249781856` | `0.49%` |
| `online_add32` (`m.c3`) | `program_enforced_limit` | `add[32] = 154` | `29363020311319360758211609569` | `4521905127943181556764587873626` | `0.47%` |
| `online_bit32` (`m.c4`) | `program_enforced_limit` | `xor[32] = 32` | `112216268409686862228928978148` | `3590920589109979591325727300736` | `0.37%` |
| `online_eq32` (`m.c5`) | `program_enforced_limit` | `equal[32] = 63` | `19344190089459762538601672612` | `1218683975635965039931905374556` | `0.13%` |
| `online_ord32` (`m.c6`) | `program_enforced_limit` | `unsigned_compare[32] = 125` | `25649436188848383639048602176` | `3206179523606047954881075272000` | `0.33%` |
| `online_add64` (`m.c7`) | `program_enforced_limit` | `add[64] = 314` | `13767906988686950853208630863` | `4323122794447702567907510090982` | `0.45%` |
| `online_varshift64` (`m.c8`) | `program_enforced_limit` | `variable_logical_shift[64] = 1,163` | `16336128818669379616286732410` | `18998917816112488493741469792830` | `1.97%` |
| `online_bit256` (`m.c9`) | `program_enforced_limit` | `xor256 = 256` | `2437614319992988282166310348549` | `624029265918205000234575449228544` | `64.85%` |
| `online_add256` (`m.cA`) | `program_enforced_limit` | `add-mod-2^256 = 1,274` | `5719787942155096563106931220` | `7287009838305593021398230374280` | `0.76%` |
| `online_eq256` (`m.cB`) | `program_enforced_limit` | `equal256 = 511` | `53078380143499949654557416542` | `27123052253328474273478839852962` | `2.82%` |
| `online_ord256` (`m.cC`) | `program_enforced_limit` | `unsigned-order256 = 1,021` | `715989943779639364025800` | `731025732599011790670341800` | `0.00%` |
| `online_sel256` (`m.cD`) | `program_enforced_limit` | `select[256] = 768` | `74237826353709984071097887116` | `57014650639649267766603177305088` | `5.93%` |
| `online_ctz256` (`m.cE`) | `program_enforced_limit` | `ctz[256] = 1,526` | `10649873072166332750787691496` | `16251706308125823777702017222896` | `1.69%` |
| `online_varrot256` (`m.cF`) | `program_enforced_limit` | `variable-rotate256 = 6,144` | `258847411714070416046480450` | `1590358497571248636189575884800` | `0.17%` |
| `online_branch256` (`m.cG`) | `program_enforced_limit` | `conditional-branch256 = 1,532` | `91926613600776285533994528738` | `140831572036389269438079618026616` | `14.64%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `4091371101419383541529840` | `26082490771548570077252730000` | `0.0027%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `40000000` | `255000000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `4951760157143772899410182144` | `31567471001791552233739911168000` | `3.2807%` |
| `target_compressions` (`GB_C[17] + 2^81`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `5827327558625615500321907` | `391205980993213445383110582631` | `0.0407%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`962206276142226981053585055541767`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 240 + 150000 = (17047379589247431422415 + 1) * 240 + 150000 = 4091371101419383541529840` word-RAM operations (deterministic worst-case `115,273 <= 150,000` one-time `Attack.__init__` zero-fill + `77 <= 240`/window + `56 <= 240` exit stores in `k4_drive` `L898-L905` using 18 unrolled scalar registers `a..t` with ZERO list allocation, ZERO `tuple()` construction, and ZERO return-tuple construction, writing final totals to `RM[A.gb..A.gb+17]` via `m.t` and returning `A`; conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 40000000` (`K4_SETUP = 30,478,437 <= 40,000,000`, including explicit metered zeroing of all `23,600` words of `RM` and `191` ROM stores, `_BH = 0`, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 4096 * 2^80 + 2^51 = 4951760157143772899410182144` (charged at `K = 6,375`).
- `target_compressions = GB_C[17] + 2^81 = 3409475919396357150909555 + 2417851639229258349412352 = 5827327558625615500321907` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(962206276142226981053585055541767 / 59,073)) = 93.717833985959` (`-0.344766` full bits below live frontier `ed3c6548` at `94.062600225259`); `preprocessing_log2 = ceil_12(log2(31729788635887930034766010594816 / 59,073)) = 88.795397592366`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `C()`, `D_ = 32,768`, `GATE = 896`, or fixed finite constants (`26`, `28`, `32`, `128`, `130`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with scalar accumulators `a..t <= GB_C[0..17]` (stored to `RM[A.gb..A.gb+17]` on exit). Whenever `k4_drive` terminates with `A.u == 1`, `kf` has verified `m.h(s.V, wm) == m.h(s.V, w2)` with `w2 = (wm + KD) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` (at `RM[A.ma..A.ma+3]`) and `Msg_B = M0 || w2` (at `RM[A.mb..A.mb+3]`) via `_p`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **9** score-critical heuristics (mirroring `claim.json` verbatim; contiguous public panel seeds without cryptographic `holdout_nonce` are explicitly disclosed in every empirical heuristic and in Appendix E):
1. **`H1-stamp-gatefull` (score-critical):** Selection-frozen 18-tuple cap `WMAX_CAP = (8200000,7200000,6600000,2200000,8400000,1500000,1950000,1050000,1250000,172000000,450000,3900000,2000,5300000,800000,60000,6800000,3000)` retains `1,024/1,024` full `896`-claw held-out windows (`0` guard violations across all `13,315` windows), giving finite-sample distribution-free Bonferroni-28 Clopper-Pearson `R_LB = 0.99227862` and Maurer-Pontil Empirical Bernstein UCBs `MU = [7135747, 6255986, 5775709, 1722436, 6582611, 1134731, 1504597, 807626, 958278, 142990558, 335523, 3113580, 42, 4354794, 624722, 15184, 5392419, 200]`. *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Four-carrier pairwise-disjoint (`C0..C3`) parity-01 tail priced from `112` participant runs of shipped entry-weighted `_rm` (`36,700,160` K4 trials across `C0..C3`, `4,299` verified collisions, `1,060` class-01, `disjoint_ok = 1` on all 112/112 runs, Bonferroni-28 heuristic Student-t LCB `df = 111` `p_tail = 2^-74.554460`, diagnostic 100k bootstrap `2^-74.516378`); 14 organizer Docker KATs (`r39-mate-01..14`) re-execute the identical `_rm` code on fresh organizer-injected seeds. *Limitation:* Student-t interval relies on normal-approximation sampling stability rather than a finite-sample distribution-free bound, and SMC samples random recovered `cv` and unconstrained `a0` rather than conditioning directly on `scr_cw9_m`-screened walk `cv` and `_ma(ze)`-constrained `a0`.
3. **`H3-advice-construction` (score-critical):** Offline construction of the `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`) — combining the published ePrint 2026/1120 Table 21/23 39-round SFS collision solver (`2^42.545` compressions in `< 200 KiB` RAM; `id=351` witness verified via literal compressions as `sfs_collision = 1`) and non-circular static-RAM Stage-2 `id=351` search (`stage2_id351_search` at `L496`, `< 2^45 << 2^50` aux ops, `0` compressions, `popcount(r2)==8` check, golden-ratio full-period `2^24` bijection, `< 1 MiB` RAM) — is unconditionally charged at **`2^81` literal `sha256-r39` compressions + `4,096 * 2^80 + 2^51` aux word-RAM ops** (`> 2^38x` above Table 23; exploratory heuristic offline failure allowance `eps_prep <= 0.001`) plus deterministic static-RAM startup `K4_SETUP = 30,478,437 <= 40,000,000` (`_BH = 0`, `preprocessing_log2 = 88.795397592366`). *Limitation:* the full `2^40`-step Phase-1A + `2^80`-step Phase-1B Stage-1 search (`stage1_sfs_search` + `_V`, Section 2.6) is not executed to completion inside the bounded 20s container (`r39-transplant-claw` meters its per-iteration cost separately from verifying the Stage-1 SFS witness `sfs_collision = 1` and running Stage 2 on that verified witness with zero Stage-2 advice inputs); `eps_prep <= 0.001` is an exploratory heuristic rather than a formal proof; organizer KATs return `0` pairs with untrusted observations (executable consistency only).
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W7` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor `id=351` byte-uniformity test (`14,098` `F8`-valid entries, Bonferroni-4 `p > 0.04`, Section 2.3a).
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 26 nonzero mate offsets across all 192 `MV=0x1a400000` groups covering the FULL 4-carrier union `P_4c` (`|P_4c| = 73,216`, `|D_4c| = 11,428,043`, `0` zero-`Delta` hits, worst single-offset `125,952 / 2^32` at `dd = 0x00400000`, exact 7-mate `eps_mate/2 = 881,664 / 2^33` across all same-carrier and cross-carrier mate pairs in `C0..C3`, divided by `R_LB`) + 112-run `_rm` tracing (`0 / 571` `F8`-passing mates past row 19 across `6,356` mates).
6. **`H-cross-claw` (score-critical):** Conservative ceiling `EPS_KEY = 2^-11 = 4.88e-4` on cross-claw rounds `18..19` survival (`D_cross = (895 * 102,942,520 / 2^43) / R_LB`, using deterministic pointwise `M_EN = 102,942,520`), backed by 112-run `mate-112-v16` (`xa18 = 25,874` vs `xu18 = 25,549`, `xa20 = 1 / 51,336`, `xu20 = 0 / 51,336`, exact finite-sample distribution-free Bonferroni-28 Clopper-Pearson UCB `2.019489e-04`, `2.4x` headroom below `2^-11`).
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of distribution-free Maurer-Pontil `MU = [7135747, 6255986, 5775709, 1722436, 6582611, 1134731, 1504597, 807626, 958278, 142990558, 335523, 3113580, 42, 4354794, 624722, 15184, 5392419, 200]` into the 18-way Hoeffding hard-budget ledger (`delta_k = 2^-45`, union `18 * 2^-45 < 2^-40`), backed by 0-op 18-counter C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 65,536-claw distribution-free Maurer-Pontil lower bound `EN_LB = 4004525.53` (`F8/TOT = 0.07028186` vs `9/128`, deterministic range `[0, 102,942,520]`) to fresh production claws conditioned on `E_full`, backed by `8,192/8,192` full windows under `WMAX_CAP`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `6,144`-`w` (`6 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (heuristic Bonferroni-28 Student-t UCB `R_EQ_UB = 0.024906`, worst FIB `hi = 2`, contributing `(R_EQ_UB / 2) / R_LB`) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute `experiments/r39joint_k8_f9syn_k4.py` (`65527 B <= 65,536 B`, SHA-256 `a39e82c96039fc204c8f0efc1bf9d05695cd56fd0622a9285439e4415c0cfb0b`) inside the organizer's isolated Docker container under fresh organizer-injected seeds (returning `0` message pairs, establishing executable consistency only):
- **`r39-transplant-claw`:** Trial 0 emits 16 keys (`sfs_collision = 1`, `stage1_ops = 8406`, `stage2_ops = 208759`, `stage2_cnt = 3`, `groups = 104`, `classes = 832`, `blocks = 130`, `unique_pref = 29,788`, `kept_fibs = 6`, `k4_mem_bytes = 1037200`, `k4_setup = 30478437`, `sample_valid = 16`, `sample_w9_ok = 16`, `sample_trail = 16`, `planted_16 = 16`, `planted_6fib = 6`) and asserts live Stage-1/Stage-2 bounds, `RM[o2+12..15]` Stage-2 advice output, `_BH == 0`, `K4_SETUP <= KS`, and `K4_MEM <= 2^20`. Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive` under actual production `screen = 1` and 18-counter `WMAX_CAP`: Trial 0 (`win = 2^17`, `off_inv_ok = 1`, `drive_ok = 1`, `planted_16 = 16`), Trial 1 (`win = 2^18`, `stamp_ok = 1`), Trial 2 (live `F8` density check), Trial 3 (live distinct-key `equal-G` co-hit check).
- **`r39-mate-01..14`:** 14 independent organizer-seeded paired entry-weighted 4-carrier disjoint SMC runs (`C0..C3`, `327,680` K4 trials + `65,536` PUB trials/run, asserting `disjoint_ok = 1` and emitting `log2_tail = log2(p_c01)`) with mate tracing and cross-claw checks.

---

## 8. Attribution and Lineage

Builds directly on:
1. **`ed3c6548-83fb-49e3-acea-dc684dc45ebe`** (`mooselumph/hashsmash-pareto/sha256`, live `r = 39` frontier `94.062600225259`, adopting its narrow-width `integer_caps_by_width[16/32/64/256]` gate-ledger methodology, `183`-gate branchless clamped 16-bit addressing, `select`-based shift/unpack lowering, and multi-carrier disjoint rounds `18..23` tail-union concept);
2. **`af429d1e-d8b3-4005-8e8e-d134dc37fd7e`** (`95.870829123984`, adopting its `id=351` witness and pure-primitive register-resident static-walk inspiration);
3. **`34f315ca-82ec-4ab8-93b9-c74f09dd6502`** (`99.072455903389`, `k = 8` transplant, `K4` prefix table architecture, `S6uv` stamp/gate-full Hoeffding ledger, and 16-KAT organizer harness);
as well as ePrint 2026/1120 Tables 21 & 23. All three prior Yukon submissions are explicitly declared in `dependencies.json`.

---

## Appendix A: Predeclaration, 0-Op 18-Counter C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 8,000,001..8,000,003` (`3` full `win = 2^24` windows, `check=1` in Python vs `walk_engine_v16.c` under frozen `WMAX_CAP`).
   - **Selection panel:** `seeds 8,100,001..8,104,096` (`4,096` uncapped windows, used exclusively to freeze `WMAX_CAP = (8200000,7200000,6600000,2200000,8400000,1500000,1950000,1050000,1250000,172000000,450000,3900000,2000,5300000,800000,60000,6800000,3000)`).
   - **Capped held-out panel (Appendix E.1):** `seeds 8,200,001..8,201,024` (`1,024` windows run directly under frozen `WMAX_CAP`).
   - **Extended `F8` entry panel (Appendix E.2):** `seeds 8,300,001..8,308,192` (`8,192` independent windows under `WMAX_CAP` x `8` evenly spaced claws `[0, 112, 224, ..., 784]` = `65,536` real claws).
   - **4-carrier disjoint tail panel (Appendix E.4):** `112` independent participant runs of shipped entry-weighted `_rm` (`sha256("v16-mate-panel:r39-mate-XXX:trial:0")`, `XXX = 001..112`, `36,700,160` K4 trials across `C0..C3`).
   - **6-`FIB` exact entry-level `equal-G` panel (Appendix E.5):** `6 x 1,024 = 6,144` i.i.d. `w` draws from `splitmix64` seed `0x3510000015`.
2. **Exact 0-op 18-counter C-vs-Python parity (`walk_engine_v16.c` vs shipped `r39joint_k8_f9syn_k4.py` at full `WIN = 2^24, GATE = 896`):**

| Seed | 18-Counter `(c0..cH)` (C == Python) | Delta | `cnt` | Claws `(896 x 3)` | `guard_fail` |
|---:|---|---|---:|---|---:|
| `8000001` | `(6984200, 6121815, 5648611, 1682051, 6390902, 1098369, 1462621, 782923, 929408, 138507295, 325211, 3019684, 0, 4230523, 605965, 16794, 5235328, 243)` | `(0,)*18` | `896` | `2,688 / 2,688` exact | `0` |
| `8000002` | `(7046661, 6171477, 5698007, 1716026, 6547631, 1124248, 1497725, 798911, 949452, 141147343, 331635, 3081264, 0, 4303996, 617100, 13154, 5340247, 26)` | `(0,)*18` | `896` | `2,688 / 2,688` exact | `0` |
| `8000003` | `(6930683, 6078050, 5610217, 1662464, 6323654, 1091502, 1446707, 774610, 918381, 138564981, 321487, 2993160, 1, 4196920, 600522, 15640, 5190391, 233)` | `(0,)*18` | `896` | `2,688 / 2,688` exact | `0` |

3. **Global guard maxima across all `13,315` full `win = 2^24` windows (`11,930,240` claws):**
   - `sel_4096`: `4,096/4,096` full, `guard_fail = 0`, `max_d = (34620, 34624, 17324, 223, 1934, 262, 529, 448, 378, 37178, 189, 1123, 2, 1662, 368, 32, 17305, 2)`.
   - `hold_1024` (capped at `WMAX_CAP`): `1,024/1,024` full, `guard_fail = 0`, `max_d = (34620, 34624, 17324, 224, 1917, 253, 536, 447, 380, 37132, 190, 1113, 2, 1641, 362, 32, 17305, 2)`.
   - `en_8192` (capped at `WMAX_CAP`): `8,192/8,192` full, `guard_fail = 0`, `max_d = (34620, 34624, 17324, 223, 1978, 260, 533, 455, 378, 37224, 189, 1117, 3, 1710, 366, 32, 17305, 2)`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional `-0.20` bits beyond our conservative `df = 111` Bonferroni-28 LCB `2^-74.554460`, `time_log2` would be `93.92` — still strictly below live `#1` `ed3c6548` (`94.062600`). Similarly, relaxing `EPS_KEY` `16x` from `2^-11` to `2^-7` (to `38x` above our Clopper-Pearson UCB `2.02e-4`) shifts `DIV` to `0.175` (`+0.24` bits -> `93.96`, still strictly below `ed3c6548`).

---

## Appendix E.1: Held-Out 1,024-Window 18-Counter Records (`8,200,001..8,201,024`, `WMAX_CAP = (8200000,7200000,6600000,2200000,8400000,1500000,1950000,1050000,1250000,172000000,450000,3900000,2000,5300000,800000,60000,6800000,3000)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v16.c`):
```python
for sd in range(8200001, 8201025):
    rng = random.Random(sd)
    A = Attack(win=WIN, oracle=lambda: rng.getrandbits(256), check=0, k4=1, screen=1, wmax=WMAX_CAP, dm=Mach())
    A.run_window()
    # record A.m.T() = (c0..cH) [all 1,024/1,024 reached GATE=896, 0 guard failures]
```
One held-out window per line in sequential seed order `8,200,001..8,201,024` (`1,024 / 1,024` saturated `cnt = 896`). Block SHA-256: `6e8c54011dc3013027d121ea43ffad0143cb0daca366a93db22b572db0e82ff0`:

```text holdout-1024-18c
6799167,5967407,5511690,1614719,6154613,1058298,1400598,756662,897359,134916078,314487,2924782,0,4119625,588110,12368,5054883,28
6860281,6020529,5562701,1640595,6282226,1083585,1436534,772213,915175,137805873,320603,2982738,0,4186177,598691,11163,5158875,8
6821217,5989032,5527075,1621150,6144415,1057698,1405235,755113,895077,134772232,313895,2917997,9,4108816,586766,17388,5053848,305
7033866,6161567,5688788,1701754,6507141,1121972,1486345,797313,947244,141063235,330665,3075617,6,4298257,616748,13039,5327027,44
6982302,6121549,5654250,1680867,6439907,1110503,1471165,790298,936945,140350260,327850,3049107,1,4265929,611426,13213,5278913,116
6834300,5999057,5539167,1627726,6194851,1069048,1414205,762019,903016,136117898,316535,2944059,2,4138990,591651,14726,5094286,153
7058373,6183639,5708849,1719759,6566052,1130557,1499536,801105,952217,141788331,332268,3091296,2,4316632,619030,14349,5356049,143
6991138,6126212,5658101,1680617,6440002,1107523,1469058,791043,938265,139715175,328302,3049104,4,4267687,611854,12149,5276834,36
7171925,6278035,5798233,1756118,6763243,1161869,1546680,824802,980926,144856968,341818,3177532,0,4422529,635675,12837,5507607,95
6936622,6081568,5615517,1668177,6360456,1093171,1452072,779448,924462,138306992,323710,3007274,5,4216582,603465,13779,5207385,82
7013648,6145585,5672908,1692234,6457961,1111735,1477096,791183,939298,139937244,328138,3051269,4,4271035,612560,15217,5287553,165
7066544,6187773,5712956,1717720,6565554,1134245,1501958,802759,953238,142527631,332762,3097399,2,4320829,620232,12474,5370719,6
6951362,6096040,5628557,1671246,6379881,1097375,1458064,782861,928007,138843018,325131,3018870,0,4229143,605594,14552,5228336,152
6994991,6128620,5660431,1688864,6461743,1111466,1473326,791234,939365,140111362,328381,3053114,0,4271101,612046,11765,5284575,8
7008061,6141486,5667934,1692176,6442004,1108336,1475046,788124,936243,139454084,327102,3041442,2,4257427,610163,16180,5273168,235
7026747,6156445,5687286,1692958,6506079,1121958,1485259,798918,947791,141383850,331445,3082231,1,4305514,617560,11387,5333974,11
6994318,6131691,5658053,1685184,6411594,1102201,1467477,785054,931862,138963885,326053,3028450,2,4240621,607459,17224,5251706,300
6965393,6106045,5636345,1678952,6392902,1101198,1462121,782869,929841,138965778,325026,3024460,1,4234063,606508,14714,5237940,153
6973532,6114048,5646533,1681988,6430798,1109197,1471052,788496,935380,140103480,327222,3043399,0,4257592,610124,13239,5269949,97
6981288,6120514,5652598,1688529,6461383,1116758,1479345,792165,940483,140917648,328769,3059954,1,4273357,612623,12006,5298494,1
6877435,6037599,5573806,1644498,6265177,1082080,1435264,769966,912539,137544270,319858,2974306,0,4172452,596741,15681,5153111,243
6938181,6083549,5618637,1666079,6377456,1096660,1458744,783393,930087,138452711,325272,3021846,0,4237600,606812,12383,5228418,17
6950116,6092359,5625204,1672550,6378816,1096923,1455579,780851,926720,138672800,324198,3014675,0,4225093,604714,13395,5220768,104
6802893,5968345,5511121,1612454,6125656,1056728,1395462,753726,893368,135036550,313204,2915635,1,4103881,586166,12440,5042806,23
6919468,6070346,5608546,1658943,6364949,1095799,1455511,783179,927915,138886268,325298,3020607,0,4231210,605784,11717,5224869,19
7297447,6377782,5886504,1813856,6940733,1196911,1592126,841253,1002403,148201860,348227,3244002,0,4497589,647574,13218,5635945,30
6993112,6130414,5658584,1692904,6446485,1112903,1472646,788248,936155,140362193,326909,3044793,2,4257832,610404,15376,5274462,207
6930449,6082129,5617414,1658482,6364345,1096745,1454884,782980,928475,138916470,325207,3021222,0,4232629,605952,13929,5227926,195
6976824,6115141,5648776,1674262,6424863,1106353,1464506,789405,936505,139814575,327712,3046578,5,4261276,610730,11355,5269181,43
6925893,6075611,5610301,1659165,6333721,1093057,1447181,778889,923255,138512976,323446,3007586,0,4212745,603365,14640,5204412,167
7050411,6177064,5703017,1706892,6535786,1124329,1492164,799343,949937,141112674,331452,3082319,3,4309489,618256,14607,5339930,188
6800746,5969364,5512517,1610294,6128936,1056795,1396412,755256,894865,134916973,313812,2920048,0,4110544,587363,13720,5047210,106
6994928,6132444,5663518,1687439,6463005,1116055,1473986,792178,940227,140865529,328586,3059664,15,4275367,612975,13256,5294282,147
6876006,6031794,5568326,1640465,6243624,1075556,1425153,766771,909574,136535903,318493,2962114,0,4162102,595147,14389,5127847,157
7039908,6166280,5691422,1704170,6490824,1117044,1484566,793588,942298,140496461,329099,3061401,4,4282051,614183,15033,5307407,189
6918231,6064796,5600889,1663545,6343542,1090741,1446563,776371,921661,138111947,322417,2999283,0,4206271,601627,12112,5190890,24
6925916,6070745,5603145,1671588,6344156,1092735,1449068,773666,919541,138172971,321072,2991314,1,4196842,600223,13970,5186002,103
7127344,6238885,5760187,1743012,6672498,1151430,1527616,814851,968579,144066129,337586,3141354,1,4375519,628951,12646,5446871,14
7130543,6241691,5764456,1746043,6691411,1152295,1530500,815936,969983,144102367,338147,3146584,3,4383451,629634,12350,5452229,28
6852781,6012496,5552882,1638537,6240362,1074730,1424048,764997,907309,136753358,317771,2958364,0,4156102,593864,13134,5118546,92
7187484,6292457,5808338,1768232,6766790,1167540,1549101,823393,979679,145524953,341102,3177349,0,4415620,634968,15639,5511319,252
6906504,6056946,5593533,1653539,6313814,1089641,1440443,776472,921005,138200601,322483,2999409,4,4202140,601714,12584,5188148,16
6790117,5960768,5508092,1597785,6122452,1053975,1394865,757831,896026,134891168,314980,2924798,3,4118452,588536,11407,5052317,9
6933938,6079754,5615161,1660488,6355334,1098114,1450389,781878,926876,139223894,324461,3018806,1,4227187,605670,11935,5223325,9
7030175,6158574,5687805,1703245,6519360,1123152,1489033,798014,947499,141377190,330996,3078496,3,4301740,617033,12421,5331041,16
6815652,5983640,5528009,1609774,6172102,1062761,1407098,763765,904123,135587161,317462,2946072,0,4144483,592573,11775,5089372,21
6925161,6074313,5609959,1659413,6338955,1091747,1446576,778919,922974,138482814,323428,3006051,4,4213084,603242,13914,5201018,147
7021734,6153512,5681693,1699662,6501552,1120499,1487927,796647,945671,141032217,330704,3072853,8,4291222,615296,13148,5324854,64
6684701,5876820,5430578,1559974,5965527,1029105,1361353,741220,874886,132727454,308413,2862995,0,4041292,576397,12268,4942867,61
7083515,6203429,5728693,1724639,6610537,1140348,1508969,808030,960631,143012790,335002,3118774,0,4347208,624294,12327,5399797,27
7184277,6286789,5802544,1769921,6754907,1162692,1546531,820601,976790,144898269,340045,3166266,1,4404415,633042,14993,5492999,176
6792846,5964607,5510766,1606516,6143731,1058245,1401797,758924,897968,135352592,315550,2930865,0,4123204,588984,11869,5064754,24
6812671,5979574,5522124,1621400,6175793,1061430,1409055,759949,900599,135179911,316006,2932990,1,4128331,589538,12842,5073480,22
6887727,6043411,5580745,1647831,6286467,1083434,1437546,772926,916200,137556924,321202,2984689,2,4185343,598830,13809,5166203,97
6730174,5915194,5462684,1583039,6034249,1036946,1377419,744858,881817,132918135,310036,2877982,0,4062055,579051,15062,4975807,214
7049681,6178088,5706040,1699706,6528560,1126345,1494064,803650,952412,141996327,333524,3096984,0,4318930,620251,12763,5361081,81
6860714,6017631,5558064,1627269,6211279,1067399,1414971,765849,906719,135976094,318474,2956329,0,4153546,593754,12403,5111522,44
6916991,6068241,5604101,1656053,6330107,1087808,1448346,778745,922358,137936932,323593,3001475,1,4209457,602453,13864,5196090,125
6893476,6047291,5586357,1647752,6312295,1088981,1439756,775868,919984,138337053,322207,2998352,1,4202179,601288,11675,5185656,26
6868145,6024752,5562347,1640203,6238405,1075601,1423287,766457,908888,136688247,318478,2961138,4,4157950,594539,13573,5125989,85
6802764,5973947,5515255,1610504,6134937,1059080,1398998,755448,895450,135196913,313871,2921553,0,4112146,587353,15173,5054459,216
7107866,6223875,5746215,1730684,6628476,1142345,1515431,810162,962703,143200036,336001,3124720,0,4354618,625337,13500,5416586,81
7089161,6209641,5731289,1725351,6587669,1135942,1506318,804048,955402,142490791,333237,3102171,7,4329307,621469,15864,5380246,241
6867248,6024999,5564451,1636589,6245952,1078414,1425246,770121,912409,137200730,319865,2973420,0,4172128,597290,12458,5140966,27
6858959,6019607,5560695,1637535,6258122,1076943,1428904,769579,912139,136912784,319826,2972033,0,4173706,596507,12593,5138690,72
7153151,6258960,5777584,1746702,6685644,1153163,1529343,816837,971323,144003272,338394,3148337,0,4384783,630602,13089,5458875,45
7234578,6327723,5838392,1791785,6830995,1180583,1568559,829236,987756,146652269,343252,3199230,0,4442302,639325,14953,5558007,128
7256691,6344294,5857662,1797284,6887438,1186777,1575031,836248,995843,147336341,346248,3225242,3,4474150,644023,12095,5593395,8
6891961,6046943,5585062,1647922,6308681,1088537,1440579,776273,920229,138152057,322333,2996160,4,4201762,601406,12713,5184127,36
7159641,6266581,5780599,1750434,6667898,1148215,1526471,810921,965374,143256793,335997,3129950,0,4362439,626727,17646,5435240,351
6912195,6062076,5598069,1662804,6340268,1092086,1449354,777474,922489,138390625,322932,3001939,1,4207804,602151,12666,5196073,26
7033793,6165188,5691668,1705590,6519852,1122660,1495278,798844,948017,141190718,331625,3078871,0,4299739,616625,14152,5337667,128
6978186,6116990,5650144,1681272,6436634,1107402,1470386,789806,937037,139736085,327900,3046520,0,4264492,610986,12664,5271974,50
6968025,6106687,5639968,1672045,6406806,1105613,1462727,785636,932325,139843608,325860,3035311,0,4249135,608775,11924,5255942,48
7024453,6157354,5685561,1699593,6501391,1119512,1486669,795896,944576,140979875,330158,3070351,2,4291813,615394,15036,5318761,209
6874034,6030904,5570560,1635931,6257497,1077175,1428952,770708,913038,136981996,320359,2975623,1,4177282,597190,12177,5147665,59
6979873,6120805,5649372,1684606,6416497,1105061,1467751,785815,932595,139381777,326199,3032403,0,4243774,608131,16552,5254354,263
7104522,6220851,5743652,1725753,6615594,1140333,1511930,809708,961316,143109117,335742,3121462,1,4350325,624867,13034,5411207,79
6959234,6102058,5637978,1674559,6427381,1105328,1466261,789535,936212,139645354,327793,3044678,1,4262191,610536,11543,5264642,8
6944875,6090292,5625712,1664311,6374872,1094499,1454572,783018,927987,138515720,325272,3019945,0,4232101,605844,13527,5225360,128
7356360,6431914,5932570,1824067,6984893,1202920,1600270,846470,1009012,148572367,350163,3261480,1,4521757,651799,19199,5670351,450
6859669,6019418,5557803,1636046,6231415,1076278,1422427,765411,907182,137051082,317685,2958159,1,4156108,594242,14205,5121818,163
7202749,6303194,5815765,1763824,6735308,1159749,1541082,820110,975742,144550408,339816,3163554,1,4401511,632936,17334,5490425,349
6794222,5966866,5511318,1607139,6129108,1055471,1397932,756148,895187,134889899,314435,2922435,5,4112362,587379,14323,5049471,172
6981096,6118131,5650292,1682767,6437367,1112066,1467640,788563,936231,140470161,327018,3046835,0,4260676,610723,12322,5273364,54
6961082,6105456,5638644,1677857,6415175,1107669,1467082,786921,933661,139969686,326477,3039679,3,4252036,609383,14042,5260463,161
7115393,6227819,5750866,1729857,6632814,1143846,1514282,812091,964685,143261756,336531,3130001,4,4363294,627070,11748,5421282,11
7132583,6245959,5768085,1736396,6675586,1147749,1527105,818653,971938,143581900,339562,3149938,0,4387768,630796,12742,5455028,61
7085234,6204363,5729190,1727888,6613909,1136494,1509741,807167,958970,142484508,334788,3111050,0,4341193,622917,12841,5390292,48
6829683,5992731,5536104,1619555,6192223,1065770,1410836,762917,903665,135952421,316978,2946570,5,4144303,592157,11596,5093676,23
6769991,5944973,5492343,1606718,6121330,1053148,1396590,753374,892114,134684649,313249,2911901,1,4101961,585267,12335,5032008,44
7276641,6360598,5871197,1795545,6888301,1186433,1574852,838123,997489,147334263,346939,3227984,0,4479952,645284,12747,5602286,48
6687476,5878866,5429708,1569975,5970116,1028795,1361042,737704,873233,132283870,307032,2855536,1,4030228,574452,14358,4930882,150
7003406,6139124,5669383,1694838,6485249,1114155,1482673,794361,943011,140246858,329913,3062728,1,4281898,613638,13521,5302612,89
6930037,6076721,5608770,1668106,6328694,1090139,1447988,775278,920029,137988628,321942,2995067,1,4198537,601016,15492,5187618,180
6829277,5994425,5537576,1626670,6211870,1070721,1417769,763789,905393,136324662,317224,2952559,5,4151368,593191,12895,5104139,77
7000281,6135854,5665159,1691369,6462852,1112427,1476670,791407,939446,140204082,328425,3052843,4,4270954,612075,14183,5289013,129
7067607,6190149,5714240,1717808,6558816,1128659,1500299,801019,951434,141693948,332264,3089506,0,4314433,618998,14685,5357607,129
7044471,6170887,5696645,1709971,6526044,1125027,1491629,796846,946686,141451127,330373,3076130,0,4297738,616401,14282,5332440,147
7014027,6144898,5672697,1694475,6472734,1115155,1477353,792815,941504,140385143,328892,3057914,0,4276447,613267,13211,5297449,67
7222554,6319170,5834601,1774255,6812303,1172113,1559290,831118,987466,146107230,344438,3200188,0,4445095,639566,13053,5550666,108
7323766,6404046,5908868,1814469,6949457,1197025,1593441,843811,1004649,148170116,349225,3249675,0,4505704,649252,16910,5646533,321
6863883,6021204,5558035,1638115,6217384,1071242,1419318,762886,904906,136210208,316788,2949505,4,4145656,592792,15453,5105568,189
7146363,6257013,5776830,1750080,6708692,1156994,1537443,818909,973366,144523553,339362,3156230,2,4393390,631507,13627,5474340,89
7049566,6176652,5703532,1702660,6523149,1124498,1489008,801027,950317,141479556,332331,3088219,2,4310662,618991,13880,5345983,111
6799815,5970305,5514931,1612631,6150172,1058626,1402770,758101,897530,135290155,315336,2929026,1,4119838,588223,12815,5062473,71
7039977,6166965,5694877,1698153,6504601,1121317,1485536,798129,946636,141331661,331055,3077911,3,4299646,617014,13121,5331105,72
6865423,6024269,5561273,1636739,6216804,1068707,1417414,762758,903916,136091017,316950,2947409,0,4143358,592122,16316,5101934,281
6830507,5997913,5538173,1611707,6146422,1056941,1403005,760032,898568,135106093,316073,2931787,0,4123537,589500,15814,5070039,295
7131061,6241540,5759245,1739823,6626548,1139839,1512600,806838,959167,142791909,334617,3113277,0,4339549,623025,16014,5402551,245
6866257,6029344,5564913,1645198,6245958,1071726,1429519,764688,907036,136008172,317931,2953319,0,4152433,593004,18386,5116321,401
7058225,6181563,5707112,1710607,6540703,1128491,1495533,801685,952100,141870603,332595,3092001,4,4314976,619467,12801,5356810,6
6834222,5997937,5539268,1628507,6206057,1072968,1416921,762793,904293,136766686,316693,2951382,0,4145638,592633,13036,5105258,91
6896623,6051563,5587280,1646961,6283335,1081360,1435853,772233,915681,137192094,320926,2982283,0,4185331,598583,15313,5162311,206
7085806,6203562,5728825,1714984,6573576,1132091,1501069,806484,956707,142217568,334480,3107433,3,4334920,622682,12310,5381843,20
6899858,6049693,5586698,1653898,6302599,1086421,1435668,772485,916815,137849376,320770,2986966,0,4189249,599205,12418,5167198,35
6949544,6090689,5623531,1673664,6375881,1098570,1458603,781167,927084,138934424,324317,3016892,0,4225720,605043,12588,5226039,13
6756760,5937706,5483300,1596011,6075935,1045348,1384904,748724,886098,133876420,311416,2893251,0,4078633,581759,15793,5002649,271
6819701,5988092,5531223,1620567,6193145,1064193,1413242,761423,902234,135693406,316546,2941763,3,4138054,590853,13523,5087904,161
6892925,6046761,5586389,1644454,6296537,1081483,1434244,774470,917734,137218892,321820,2989784,0,4195228,600151,12765,5167097,100
6785770,5956845,5504062,1599499,6110726,1049834,1392820,755557,893410,134430135,314369,2917188,0,4107289,586532,11725,5037779,19
6816767,5987295,5527456,1622688,6168470,1060530,1412437,759081,899473,135149920,315791,2931369,0,4124020,588825,15994,5073327,237
7269830,6359783,5866371,1801190,6862708,1184326,1576838,832134,990752,147165203,344586,3208931,0,4453396,640828,17801,5580373,346
7257862,6349761,5859717,1786872,6842047,1180207,1569179,832733,990649,146752803,344787,3211196,3,4456942,641741,16591,5575667,299
7096120,6214805,5739245,1735057,6646441,1143429,1522686,811768,964512,143290785,336763,3128121,1,4359409,625898,12128,5421331,3
7042932,6172583,5696311,1704771,6500752,1119977,1486888,794749,943773,140888782,329614,3065904,0,4286488,614725,17122,5317747,318
6975154,6114840,5647582,1668842,6397102,1100214,1459280,787610,933101,139154315,327116,3037167,4,4249897,609179,13293,5253923,126
7235040,6327096,5839447,1779239,6812201,1171380,1561877,830458,987520,145696143,344126,3196508,4,4442314,639279,13590,5549224,71
7165266,6270432,5788384,1756811,6729786,1161881,1542029,820837,976982,144840915,340120,3166658,14,4403980,633336,12972,5492230,32
7121249,6236765,5757154,1735050,6640035,1145444,1518373,810189,962354,143586335,335754,3125809,0,4356283,625574,15536,5423129,251
6826118,5994023,5535810,1624229,6191417,1066200,1414774,761538,901990,135948918,316540,2943502,1,4137610,591003,14709,5091788,203
6911241,6060893,5598844,1653382,6333293,1090518,1443808,777785,922782,138189863,322912,3003762,2,4213603,602930,12034,5195143,40
6983825,6123638,5655697,1684293,6454738,1110832,1473419,790547,938488,140096562,328047,3050982,2,4269310,611736,13920,5280720,164
6999521,6132736,5662115,1692872,6459885,1113866,1475960,790142,938635,140395934,327818,3051348,0,4267432,611603,13155,5286495,47
7006501,6138878,5668609,1700031,6493882,1121439,1483355,793894,943301,141252970,329165,3066018,3,4283401,614330,12272,5310546,1
6720711,5905684,5455653,1584730,6041380,1037064,1380393,746941,883545,133004886,311008,2882119,4,4066648,579828,12186,4979877,18
7293576,6373160,5882976,1808767,6925083,1191533,1583663,838667,998806,147780673,347159,3234173,5,4486591,645728,12937,5616712,62
6886794,6044481,5582512,1641175,6289110,1085475,1435356,774139,917970,137869477,321559,2990745,1,4194457,599996,13620,5173446,158
6912766,6062833,5600936,1655008,6338611,1091048,1446970,779297,923572,138335154,323644,3006790,0,4215472,603371,11880,5201187,23
6791079,5961490,5506884,1603688,6121512,1055022,1393656,755061,893938,135037523,313814,2918448,1,4108525,586786,12332,5044367,77
6894251,6047041,5583072,1649297,6284817,1082019,1435772,771141,915156,137132241,320172,2979304,1,4184239,598492,14231,5157023,139
7056356,6179720,5702260,1709754,6505582,1120031,1487284,795099,944371,140759592,329789,3066366,2,4286983,614950,15761,5319705,194
6939806,6085329,5620258,1667606,6379901,1099272,1457660,783394,929458,139018494,325401,3024055,3,4233418,606181,12286,5233649,26
6879286,6038275,5578746,1642274,6297631,1084638,1436947,774557,917940,137871815,321728,2990969,0,4196794,600123,12949,5171515,128
6815776,5986394,5528765,1622193,6191829,1067216,1415707,762022,902785,136091900,316723,2943199,8,4138477,591031,14120,5092389,163
6840208,6005643,5546558,1624400,6204107,1065461,1416879,764056,904882,135810039,317786,2949873,13,4146361,592343,14614,5102587,197
6904699,6057477,5594398,1645030,6296012,1085868,1437864,776459,919576,137901529,322496,2995822,2,4200418,601465,13207,5182337,110
6766097,5944503,5491571,1596679,6094964,1051363,1391392,753524,891016,134735459,313347,2911617,1,4097512,585223,13528,5030227,135
6802090,5972096,5514872,1614142,6154903,1060382,1405803,758243,898912,135173509,315190,2929246,0,4122913,588919,13461,5066901,67
6772351,5946727,5492600,1598001,6092675,1052653,1387018,751972,890401,134841154,312557,2909081,1,4095379,584762,12889,5027116,73
6848689,6013541,5553275,1629751,6217495,1067432,1421705,765328,906647,135871102,318277,2954881,1,4152895,593616,15832,5110449,242
6838715,6002044,5543415,1624814,6202970,1068538,1417178,764103,905322,136175769,317606,2952255,0,4147639,592906,13038,5105896,84
6950993,6095366,5629395,1669405,6387087,1097998,1458517,783538,929439,138897909,325517,3024758,5,4235884,606258,13348,5234963,120
7170173,6275177,5793911,1754203,6736301,1161816,1542923,822653,978104,144971954,340795,3170628,0,4410730,634436,12932,5498789,54
6708798,5895217,5447718,1571946,6005613,1034950,1368115,744561,879783,133224938,309807,2877029,3,4057510,578781,11497,4965008,28
6994284,6128935,5658702,1687292,6438860,1107224,1470526,788256,935555,139680145,327135,3041186,2,4258108,610040,13818,5267903,120
6762902,5939780,5488328,1593656,6092534,1050827,1387765,753480,891121,134707566,313273,2911233,5,4099438,585274,11875,5027192,40
6712064,5900314,5449492,1580399,6015679,1034223,1375827,744036,880333,132742362,309896,2874503,0,4054189,578106,14168,4966739,116
6891076,6046001,5582848,1647455,6287493,1081666,1436930,772763,915543,137427601,321089,2981173,1,4183864,598459,13830,5162229,120
7084767,6203358,5727081,1729661,6604459,1138659,1511966,806112,958169,142741574,334265,3110307,8,4336600,622530,12558,5391541,27
7037213,6166130,5696337,1702699,6541991,1124572,1491358,801730,951419,141423051,332594,3090331,0,4316929,619255,12193,5346668,53
6990642,6129158,5662576,1682613,6464703,1112568,1475395,794179,941524,140536967,329800,3063448,0,4280770,613519,12267,5299227,64
6969682,6108775,5640880,1676134,6399760,1100398,1460558,784544,930937,139005985,325750,3028189,0,4240519,607356,13570,5242018,117
7066338,6192242,5718080,1709437,6567358,1130299,1500822,805255,955761,142004931,334055,3102299,13,4330906,621556,13697,5374555,160
6826656,5991688,5536712,1614584,6187653,1065430,1409424,764922,905085,136075816,317993,2952502,0,4149769,593332,11253,5099332,3
6973150,6113815,5645151,1681452,6422058,1106582,1468431,787678,934845,139682756,327097,3040389,1,4252369,609308,13877,5264419,97
7064971,6194405,5714919,1709986,6513251,1118059,1493392,796530,944536,140681687,330712,3068421,0,4289320,614955,20414,5326966,512
7003388,6137791,5667778,1692448,6479169,1115479,1481241,794002,942641,140592758,329644,3062456,0,4280515,613546,12554,5304537,29
6916533,6069555,5603525,1655182,6315546,1089515,1441993,775242,919108,138200303,321860,2994770,0,4198474,600883,16232,5185440,312
6901591,6054997,5594168,1653790,6338462,1092880,1448392,779321,923509,138711653,323600,3007764,1,4215595,603279,11557,5203034,14
6918827,6068890,5606545,1659682,6352853,1092224,1451364,780503,925064,138421629,324224,3011320,14,4222030,604080,12329,5209049,55
7052648,6181184,5704464,1712469,6537806,1127308,1498592,798157,948830,141610212,331043,3081356,0,4303387,617173,16317,5345572,283
6848186,6010158,5553347,1626829,6231654,1072450,1420438,769025,910109,136639131,319533,2966881,8,4167952,596079,11828,5125902,37
6769944,5946528,5492180,1597894,6094178,1047983,1391177,752774,890565,134204506,313174,2904989,1,4094491,584309,13665,5022446,111
6869133,6028280,5567073,1639219,6256086,1078512,1430668,768670,911228,137199000,319338,2970588,11,4170229,596232,13890,5141786,153
6870023,6026573,5565768,1636957,6249285,1078887,1423218,769215,911647,137258931,319399,2971575,0,4170580,596790,12435,5138579,47
6732576,5918142,5467434,1586931,6064772,1046868,1386180,750645,888147,134161093,312160,2900274,0,4086079,583316,13213,5009130,98
6898643,6049580,5586647,1648892,6291993,1083238,1436803,773399,917192,137375149,321216,2985505,0,4190032,599608,12729,5166237,50
6870617,6028072,5569237,1635096,6262854,1079469,1429437,771540,914054,137367455,320488,2979923,2,4182736,598237,11462,5151400,43
7092053,6208319,5730932,1723049,6581804,1133620,1505136,804983,956195,142174934,333766,3104181,0,4331113,621963,13377,5380534,63
7084663,6204005,5729598,1720768,6601697,1136539,1507663,808638,960100,142634760,335469,3116094,1,4344208,623812,11765,5396858,6
7012742,6143250,5673599,1694080,6481271,1118921,1477192,793633,942078,141149173,329018,3064312,0,4282429,614236,11754,5304740,38
6846028,6007627,5545225,1631203,6187721,1062739,1412527,758576,899663,135306119,315373,2932393,1,4126921,589197,16127,5078080,256
7058677,6184610,5706834,1716380,6534046,1128524,1496747,796947,947044,141927195,330400,3077994,1,4297396,616456,16425,5342458,268
7065529,6191175,5713161,1710678,6522777,1118578,1491738,797736,946945,140635479,331327,3073427,11,4295581,615788,16823,5330060,328
7015906,6149608,5680241,1696711,6518002,1122703,1490122,799973,949514,141179117,331990,3083621,0,4306288,617829,11968,5337723,3
6879869,6039658,5574401,1645485,6255984,1076590,1432469,767171,910095,136690948,318864,2964206,0,4163554,595029,17384,5135470,342
6952410,6096696,5628833,1669233,6367119,1094744,1453758,780300,925036,138709350,323918,3011074,0,4221544,604319,15250,5214847,249
7058033,6181315,5708264,1714873,6564933,1129099,1500100,802018,952914,141786209,332728,3094504,2,4320136,619608,12205,5360836,32
7320665,6398271,5904079,1821035,6967258,1202833,1596903,845415,1007474,148813564,349815,3257817,1,4513792,650505,13919,5658748,79
6957255,6100801,5635311,1671757,6408976,1099703,1464542,788225,934371,138868897,327616,3036273,1,4251385,608884,12308,5253417,21
7011565,6145687,5674589,1692146,6474598,1115558,1483547,795265,943449,140493455,330092,3065006,2,4283932,614504,13363,5308939,98
6996396,6133907,5663766,1686072,6451430,1110482,1472939,790913,938270,140116072,328226,3050462,0,4268347,611696,14682,5283026,193
6893839,6047686,5581666,1653949,6279558,1080487,1436382,768827,912662,136948192,319442,2970805,1,4170556,596291,15917,5147385,221
6918249,6068749,5604811,1660516,6347670,1093551,1450997,779748,924375,138590565,323842,3009239,0,4216156,603624,13251,5208661,72
6968261,6108534,5639578,1678990,6397926,1102813,1462111,783961,929420,139671935,325380,3025237,0,4235254,606568,13970,5241989,134
7053628,6181248,5705016,1703007,6510348,1117863,1486717,795933,944913,140661787,330435,3069842,3,4290463,615052,16812,5323521,340
6914754,6070109,5606894,1649138,6328785,1090427,1445154,781294,924865,138399453,324644,3011407,0,4219159,604307,14504,5207511,204
6836552,5997664,5539781,1622800,6189150,1066275,1410865,762190,902818,135972797,316704,2945457,1,4141021,591866,12038,5093161,30
6933249,6085318,5617804,1657240,6333574,1090758,1450514,779884,923888,138256096,323917,3006397,2,4215289,603618,16702,5207147,329
6967736,6108037,5640495,1676307,6402238,1104174,1463514,785541,930962,139768841,325966,3030873,0,4243648,607983,13440,5250055,92
7117961,6234225,5759390,1733323,6683838,1151705,1526443,818316,971372,144338971,339269,3153158,2,4389223,630581,11254,5461025,14
7026266,6153769,5681907,1695744,6480873,1115984,1477983,793637,941919,140670102,329249,3061138,2,4280485,613732,12520,5303253,62
7078655,6203833,5726893,1716286,6580087,1132742,1506085,805285,956501,142046382,333893,3102995,2,4333801,622032,16303,5380180,285
7037985,6167526,5694739,1703120,6523725,1125239,1490561,799491,949301,141503848,331519,3083088,5,4307002,618073,13688,5339954,122
7090871,6209430,5733680,1725129,6618338,1143801,1511589,809397,962286,143353449,335417,3123445,0,4352983,625319,12080,5411573,22
6956823,6099079,5633968,1669745,6406414,1103395,1461515,788064,934992,139294716,327106,3039769,2,4254676,609917,11471,5255670,1
6865191,6023576,5564933,1636387,6258688,1077522,1428712,770421,912384,137117238,320181,2975036,0,4175533,597042,12070,5144421,29
6891128,6045158,5583743,1650853,6312472,1086089,1440357,774992,919403,137659599,322002,2993110,0,4197316,600445,12639,5177235,38
7025784,6153898,5681210,1693668,6469620,1115218,1475573,792989,941052,140690146,328956,3059422,0,4276861,613376,13132,5299851,90
7044369,6172157,5699728,1711328,6554893,1132148,1497917,802595,953340,142247278,332761,3096257,3,4319614,620161,12268,5361214,34
7159565,6266361,5784622,1753359,6715004,1152596,1534370,817131,971994,143843696,338772,3149169,2,4388830,630224,14446,5463002,170
6847708,6010290,5551608,1622690,6206208,1068736,1415882,766208,906670,136402711,318585,2957311,0,4154050,593836,12762,5113471,102
7036890,6166139,5694150,1709990,6546660,1126558,1499360,800314,950509,141636379,332067,3086208,1,4311292,618136,12892,5348304,51
7092816,6212263,5732803,1724646,6573011,1134311,1504391,802533,953610,142322821,332710,3098059,3,4322398,620393,16203,5374130,278
7075337,6194590,5719957,1718089,6572405,1129666,1500331,802545,954054,141662214,332818,3096876,0,4325533,620580,12938,5363318,89
6940176,6085997,5622198,1665831,6381445,1098598,1456478,784319,929496,139062394,325660,3025535,0,4236892,606728,12128,5233456,44
7202214,6304389,5819443,1774425,6796848,1170601,1558102,828022,985219,145613798,343152,3190252,0,4433812,637689,14869,5533691,167
6881138,6041106,5576042,1636427,6235683,1074262,1422723,765823,907324,136746834,318172,2959418,14,4156666,594107,17753,5126637,433
7120692,6233341,5754445,1738210,6648614,1146240,1520968,810545,963317,143640170,335921,3127419,2,4359214,625846,13342,5425527,97
6790699,5961241,5507484,1608026,6144420,1060507,1398492,757797,897640,135475215,314718,2928676,0,4122946,589070,11609,5058666,4
6863235,6019922,5561437,1632747,6246004,1076688,1420439,768058,910509,136938017,318875,2968227,2,4170610,596329,11447,5130491,36
7000533,6134024,5664434,1692630,6473554,1111900,1479012,792044,940748,140016376,328764,3054757,0,4275196,612538,12623,5290787,39
6829930,5997143,5539084,1628698,6215008,1068811,1418523,763950,905389,136032639,317547,2950256,1,4148335,592589,14210,5101652,155
7006032,6139792,5669801,1696284,6487255,1114929,1485563,794857,943229,140448335,330075,3062807,4,4282249,613789,12372,5306770,8
6961549,6101644,5634355,1667234,6373192,1098934,1454542,784246,929873,139127678,325618,3026097,1,4236001,607148,12650,5236017,46
7022614,6152850,5682526,1696481,6502984,1119834,1484917,798109,947560,140839104,331102,3076775,0,4300318,617025,12117,5324336,5
6761754,5941092,5487171,1600684,6094709,1050142,1392462,751470,889274,134508907,312520,2903551,0,4090498,583615,14151,5020334,165
6945137,6089511,5625260,1660073,6365170,1097263,1451238,784077,928936,139021017,325546,3024689,0,4235935,606911,12095,5230735,47
7210352,6308528,5820901,1771147,6768632,1164901,1550103,823738,980408,145040703,341311,3174778,5,4416667,635188,15992,5512046,219
6840854,6006622,5546100,1628095,6196294,1066609,1415673,762384,902972,135895278,316976,2944994,5,4140202,591481,16239,5095497,254
7075225,6199207,5725990,1713684,6593954,1137782,1505645,810314,960965,143109787,336229,3120920,1,4347559,624521,11546,5402869,17
6955974,6100020,5631793,1672837,6373627,1093364,1457804,781344,926484,138191530,324708,3014079,0,4223458,604554,15617,5219280,241
6981636,6121557,5653342,1680991,6435232,1109720,1469014,790115,937264,140092396,327802,3048749,0,4263970,611369,13647,5275708,148
6955961,6101279,5631763,1667506,6356267,1093256,1454238,780814,925385,138453099,324379,3011450,4,4220332,604207,16418,5217204,286
6854410,6014076,5554700,1634539,6242083,1076430,1424999,767462,910329,136857283,318805,2966939,1,4165867,595654,12496,5130921,31
6919348,6072940,5606620,1650256,6293176,1080484,1438688,773844,916164,137189817,321704,2985894,0,4189156,599249,17787,5170224,408
7020624,6153269,5682984,1699951,6517957,1123457,1490439,798637,948173,141341995,331297,3080504,1,4303753,617256,12778,5333842,55
6690521,5881352,5433242,1571116,5980760,1029516,1364459,739716,874739,132455139,307974,2860026,1,4037674,575383,13444,4938984,102
7090072,6215287,5731512,1716700,6515489,1121908,1493422,795470,943788,141122208,329943,3069020,1,4287277,615084,22853,5331558,689
7264814,6357302,5864626,1781004,6810495,1171920,1560540,830879,987030,145856030,344268,3197627,13,4442461,639583,19107,5554474,467
6816841,5984376,5527095,1618818,6169171,1058410,1406878,760295,899666,135077415,316391,2932506,0,4126315,589138,13522,5071103,85
6857892,6018253,5560417,1631389,6252245,1075633,1426050,770277,912409,136864903,320157,2973500,3,4175227,596962,12062,5140158,35
6951109,6094900,5629963,1666898,6391634,1099664,1459054,786449,932568,139081839,326708,3032694,0,4245784,608219,11781,5245449,14
7187903,6290300,5806698,1765856,6759952,1167381,1547047,823037,979331,145713645,340926,3176608,1,4414678,634807,13756,5510135,143
6602430,5808743,5366121,1528316,5820192,1001424,1325201,723866,854701,129740098,301632,2798259,9,3965224,564287,13562,4827625,132
7217086,6313781,5828602,1770846,6798780,1170959,1556020,829565,986014,145960474,343855,3195099,1,4438072,638359,12906,5544644,60
6928510,6084031,5609926,1662986,6286156,1079625,1443344,769260,912536,136620836,319688,2968836,0,4169362,596273,23733,5153570,706
6891747,6050751,5585806,1642417,6263691,1076170,1431608,769585,911441,136878636,319821,2969813,0,4171618,596352,17505,5143444,418
7091167,6207152,5731177,1723183,6593911,1136363,1506244,806062,957760,142608356,334209,3109278,3,4336972,622670,12102,5387713,16
7035505,6166458,5693239,1699964,6501917,1120490,1488180,796815,945369,141176420,330596,3073541,3,4293382,615922,15355,5326533,219
6728746,5915296,5464148,1579461,6029186,1036693,1375353,746227,882653,133024766,310523,2883174,0,4067470,580284,15089,4978020,243
7089180,6207180,5731668,1724206,6603980,1138306,1511486,807595,959095,142958475,334927,3114452,3,4343020,623336,11874,5399069,9
6799715,5972343,5514108,1612576,6133426,1056141,1402003,756389,895408,134996942,314730,2920964,0,4108321,586721,14810,5054001,179
7239372,6331421,5842958,1788531,6831704,1178032,1565432,829662,987621,146491432,343513,3199389,1,4444471,639432,14571,5555473,153
7085165,6206325,5731682,1723178,6612134,1138508,1511364,808760,960326,142789929,335350,3117378,0,4348093,624336,13397,5401455,87
6918062,6066653,5602732,1657299,6325539,1091251,1445432,777696,921547,138422525,322849,3001275,0,4208383,602464,12679,5194417,57
6938026,6083542,5616782,1661346,6338219,1090822,1447431,778474,922977,138181289,323253,3003733,8,4211761,603058,14378,5201346,158
7078909,6199326,5722562,1727390,6600617,1133897,1509686,804763,957219,141922906,333831,3102120,0,4332229,621409,13827,5379329,78
7071053,6194212,5719110,1712600,6550181,1126479,1496208,801131,950646,141721642,332313,3089944,0,4314403,619029,14729,5353325,241
6892603,6048481,5585738,1641197,6272117,1079341,1429485,772049,914486,137204458,320828,2980108,2,4182109,598297,14946,5155035,228
7267073,6353467,5864981,1794302,6885166,1186686,1573952,837019,996826,147209833,346436,3226490,0,4478485,644853,13085,5598042,70
6986236,6123239,5650626,1689705,6431523,1106756,1470361,786747,934927,139332805,326629,3034437,0,4248751,608763,15045,5260811,124
6835343,5999048,5538701,1625545,6178497,1065989,1412224,760707,900764,136009107,316101,2939183,1,4131622,590466,14420,5087670,133
7008718,6142690,5673686,1692066,6487818,1116844,1482575,795611,943932,140817735,330251,3068490,0,4288165,614714,12280,5312423,56
7249097,6340779,5851823,1790790,6846065,1180712,1568897,832163,989866,146894363,344615,3207745,3,4452196,640758,15001,5570883,177
6935336,6080069,5616071,1666117,6366793,1095466,1454972,781371,926706,138598106,324437,3015935,3,4226656,605155,12081,5218466,18
7032229,6161538,5689838,1697401,6502073,1120278,1485572,797747,946410,141094020,330880,3075912,0,4297504,616706,13287,5326632,101
6839114,6004265,5545255,1625565,6205414,1067705,1414676,764814,906015,135973816,317981,2952420,1,4149331,593132,13936,5103072,154
7092839,6213851,5734671,1723858,6583032,1135019,1507335,803779,955027,142482882,333298,3101897,14,4327429,621084,16488,5381909,305
6889894,6045126,5583970,1645947,6295286,1082647,1438629,774642,917661,137455769,321864,2989531,0,4194181,600071,13101,5171143,89
6949543,6095007,5627952,1675458,6397225,1098402,1463516,783009,929395,138761407,325245,3021416,1,4234588,605940,14672,5233226,161
6955338,6097002,5630744,1665797,6371256,1095912,1452374,783063,928308,138674331,325076,3020389,0,4233100,606399,13305,5225779,95
6846116,6009666,5552204,1631692,6248311,1076560,1429027,770412,912431,136966394,320185,2972991,0,4173550,596837,11744,5140440,4
7107831,6223412,5748166,1730449,6642570,1143545,1516835,812383,964514,143504926,336871,3131626,3,4363243,626667,11699,5424153,30
7036190,6162132,5690121,1700936,6508618,1119210,1482916,796090,945441,140713898,330107,3071012,0,4294831,615950,12941,5317581,78
6832665,5994582,5536767,1625613,6197819,1067223,1409834,761066,902647,135983763,316127,2943188,0,4139320,591384,12409,5088238,67
6953779,6101631,5633781,1663345,6363250,1095726,1455758,783534,927600,138857112,325434,3020333,1,4230628,605942,16212,5230136,302
7066130,6190939,5716472,1718743,6585207,1134911,1507145,804894,956126,142456774,333856,3104808,0,4330471,621371,13227,5382261,103
6715245,5903623,5452666,1573458,6000896,1031592,1370706,743325,878927,132492774,309525,2870657,3,4051981,577741,15020,4960301,209
6849275,6009778,5551242,1636413,6245719,1075877,1425901,766746,909146,136823709,318405,2962730,2,4163371,595019,12230,5124800,45
6976234,6115490,5645386,1676925,6401659,1100981,1463150,785750,932612,138907505,326377,3030863,1,4243642,607976,14571,5248997,140
6984889,6121977,5654310,1684090,6445905,1108359,1472230,790310,937832,139897220,328146,3049019,4,4266022,611178,12346,5276947,41
6922113,6075527,5609188,1651792,6312730,1084562,1440357,775689,919291,137498450,322367,2993689,2,4200088,600752,17499,5182275,387
6849322,6013841,5552580,1632281,6213596,1067838,1418509,762510,904154,135780453,316851,2947305,0,4144021,592130,16907,5098845,359
6909573,6058578,5595485,1662441,6340464,1090966,1446657,775269,920553,138187517,321907,2996928,0,4203328,601016,12426,5187158,49
6898887,6052654,5588173,1655591,6303619,1085600,1443815,772667,916521,137724819,321100,2985667,0,4187065,598642,14416,5171939,154
6819082,5984670,5526004,1615803,6145563,1059024,1402777,757250,896785,135193451,314715,2926276,0,4118086,588367,13914,5061583,136
7054143,6179450,5703514,1712369,6529402,1123943,1496246,797881,947611,141193254,330956,3077487,0,4299751,616842,15115,5337818,173
6845765,6012312,5552864,1622652,6214033,1071858,1420574,767901,908702,136667892,319215,2963104,5,4160791,594974,14210,5125599,189
7006319,6141145,5668610,1696059,6462854,1110888,1478403,791031,938816,139884147,328450,3049333,5,4265800,611257,15310,5285018,173
6892272,6046830,5585368,1650531,6311939,1087562,1442805,775882,919666,138047215,322148,2994732,1,4200685,601138,12760,5181638,48
6932971,6082190,5616034,1667823,6370111,1095783,1459372,780695,926658,138432721,324160,3013497,0,4224466,604761,14954,5218994,195
6998595,6135956,5663603,1692150,6447819,1111713,1474865,788358,935992,140190877,327154,3044637,0,4258096,610121,16210,5277656,264
6799473,5972895,5517541,1610804,6154093,1055780,1406682,760145,899489,134721078,316431,2932576,1,4125640,589194,13788,5067591,137
6702696,5888504,5440727,1570754,5990698,1028911,1364313,741542,876856,132194423,308680,2864433,1,4046215,576852,12115,4944503,20
7033894,6160719,5688774,1702206,6509034,1121334,1485536,796630,945846,141200502,330532,3073560,0,4294342,615774,12130,5324753,22
7017947,6149563,5680858,1693678,6502124,1118774,1484368,796747,945321,141009236,330603,3074138,0,4295398,615822,11947,5321207,64
6956092,6100276,5632740,1676479,6406122,1103196,1464068,784197,930979,139327497,325546,3028038,2,4240252,607019,14048,5244758,165
6796172,5968887,5513296,1613858,6157354,1061893,1407498,759039,898659,135617140,315524,2932394,2,4124137,589054,13339,5071012,89
6991715,6126449,5657715,1687586,6449589,1108867,1473526,790601,938217,139894319,328288,3049170,1,4266124,611284,12224,5279102,1
6739384,5923563,5470202,1585359,6045474,1042339,1379697,747032,884229,133656793,310637,2887204,0,4072246,581050,15380,4991139,225
7098137,6214942,5738218,1731238,6623051,1142132,1514895,808672,961204,143044519,335282,3119992,2,4348789,624541,13194,5408591,48
6869123,6025634,5565231,1640921,6261245,1079049,1427094,768928,911981,137176825,319446,2972266,2,4171420,596432,12335,5140838,34
6857803,6017179,5556842,1630934,6219919,1073231,1418399,766412,907698,136862911,318432,2959538,1,4156696,594370,12796,5119182,77
7054640,6181044,5709817,1705220,6551791,1129509,1497255,804541,953910,142344849,333896,3101784,1,4325191,620854,11877,5369094,40
6816037,5982209,5526019,1617848,6176499,1062625,1407492,760606,901009,135555819,316127,2937867,0,4133959,590491,12505,5078456,35
6789550,5961412,5506447,1609243,6133660,1057735,1398253,755127,894567,135183772,313873,2921025,2,4109824,586883,13208,5048962,108
6867567,6027367,5565705,1633197,6233923,1070127,1423613,767799,909030,136145207,319194,2960135,1,4162429,594921,14782,5123358,196
6795583,5965039,5510935,1605007,6140264,1058708,1397689,757384,897194,135344634,314793,2928407,0,4120960,588475,11205,5059688,21
7008371,6140346,5668863,1697514,6474814,1115982,1478365,790576,939478,140704449,327990,3054179,1,4270666,611881,13188,5292172,98
6927470,6078846,5609841,1660636,6315592,1087636,1444047,774002,918212,137709164,321524,2989737,0,4192891,599859,18284,5181415,395
6800449,5969895,5510949,1617135,6131232,1055234,1400093,752654,892454,134647519,312907,2910775,1,4099297,585024,15050,5038035,193
6737735,5919724,5466871,1584548,6029604,1038418,1374413,743629,880710,133166275,309263,2877495,0,4060483,579080,14882,4972365,237
6888616,6043147,5582532,1649122,6311316,1087912,1439944,775156,919420,138042130,321848,2993905,1,4200208,600853,11863,5178209,36
6821883,5988219,5531096,1613560,6153152,1057067,1404160,760382,899186,135077395,316252,2933368,5,4127449,589793,13425,5069587,123
7043716,6171105,5697531,1708900,6529255,1124434,1493732,797914,947491,141346477,330869,3077494,1,4302064,616858,14368,5335313,151
7044683,6169960,5698796,1695314,6515196,1120818,1485751,799568,948858,140940223,331621,3083236,0,4308154,618413,12360,5337037,67
6803785,5972342,5516574,1610103,6150468,1062075,1400894,758712,899239,135520193,315228,2934141,0,4126822,589734,12277,5070184,38
6981760,6118650,5651007,1683311,6436360,1107451,1467752,789068,936546,139769977,327582,3045782,4,4261018,610571,12262,5269362,31
6877168,6033004,5573837,1642680,6286364,1081988,1434063,773208,916608,137318819,321178,2985842,3,4191268,599498,11781,5161161,6
6971625,6110775,5645120,1678497,6433081,1109390,1468533,789226,936298,140049095,327345,3046138,1,4263367,611038,11838,5270915,26
7019431,6149051,5678860,1702519,6508784,1120636,1485589,795765,945670,140987507,330155,3072302,0,4292854,615555,11790,5317370,3
7108466,6223971,5746167,1730042,6616963,1139791,1513523,808894,960647,142993867,335415,3120037,0,4347874,624489,13700,5406613,129
7024234,6154643,5683454,1694505,6495107,1122186,1483597,796550,945580,141361333,330245,3074156,2,4294945,616257,12801,5324642,78
6945270,6086820,5621964,1662161,6363173,1096656,1448021,781083,926351,139026701,324088,3016038,1,4227724,605350,11562,5218902,21
7087324,6202074,5725444,1732431,6607022,1137971,1507510,802533,955106,142597813,332449,3099899,23,4328713,620835,12306,5376699,34
7035471,6163085,5691194,1707051,6526057,1120642,1491508,798596,948091,140958130,331505,3077676,4,4300435,616729,12590,5330121,24
7113673,6229155,5751505,1731127,6633212,1139934,1517268,812162,964104,142773579,336992,3126646,2,4358494,626039,13579,5418416,96
7091130,6211063,5730926,1716676,6546991,1129543,1496718,800959,951178,141974505,332203,3091084,2,4312033,619106,16898,5362266,308
6893984,6049882,5586245,1649243,6291712,1082974,1439971,773934,917580,137254269,321520,2985925,2,4191364,599796,14957,5167279,180
6900293,6053136,5592518,1652474,6334353,1090978,1443142,778496,923416,138223143,323252,3005272,4,4214356,603164,11706,5194478,24
7524073,6566684,6060126,1895292,7288193,1257549,1673279,882620,1052264,154246074,364808,3395302,0,4675723,676290,13308,5902142,68
6937191,6084798,5620743,1666052,6381644,1097876,1456938,784669,930032,138960946,326030,3026001,0,4236160,606645,12715,5234348,41
6854029,6016640,5557331,1629209,6234838,1076428,1424527,769902,911323,137158284,319945,2971007,0,4169476,596409,12590,5138803,57
7126486,6241274,5759950,1746715,6659192,1148406,1526299,810047,963544,143656936,335727,3127574,1,4357435,625632,16396,5427704,277
6879320,6036537,5574103,1646934,6267730,1079169,1434369,770633,912656,137159774,320258,2973277,1,4173964,596866,14139,5147710,121
7074405,6195732,5719506,1731267,6597731,1135856,1513048,803948,956349,142187960,333437,3102977,2,4328287,621174,13882,5379445,82
6950656,6092336,5626856,1666072,6375688,1098967,1452443,782354,928043,139138029,324683,3021251,0,4232116,606099,12078,5228465,59
7148320,6256791,5779312,1743411,6707965,1156154,1532263,820467,974433,144662184,339939,3161724,0,4401091,632715,11383,5476976,16
6982712,6119641,5650890,1688186,6452590,1111093,1475494,789356,937460,140107622,327656,3046769,0,4263085,610602,12373,5278679,15
6973869,6114980,5645165,1680392,6425043,1106714,1469557,789016,936396,139574991,327684,3040586,1,4255468,609768,13680,5267853,71
6895533,6046984,5584671,1641808,6272634,1080895,1429971,773255,916410,137230492,321226,2985092,0,4188124,599605,12438,5160475,34
6843168,6007638,5544378,1629159,6184895,1064665,1412229,759419,900893,135394384,315559,2934667,1,4129036,590035,17595,5081256,325
6904545,6055416,5591992,1650051,6298496,1084340,1437143,775231,918627,137573545,322126,2990774,4,4194709,600334,12902,5174379,46
6872472,6032651,5571241,1640511,6270648,1080722,1434287,772242,915426,137252919,320921,2981935,0,4183867,598539,14182,5158542,117
6857060,6018453,5559754,1626274,6233735,1074843,1421879,769847,911493,136821803,319729,2970348,0,4172350,597108,12988,5134723,95
7084336,6202745,5726809,1721410,6589254,1134955,1505649,806273,958165,142225376,334373,3108527,1,4336681,622768,12596,5385350,28
7015409,6144290,5674492,1688094,6459892,1111538,1473709,792415,939876,140236154,328714,3056532,0,4276780,613197,12152,5291677,39
6999337,6134862,5666168,1686109,6461878,1115941,1476983,794646,942220,140900699,329760,3065605,3,4281580,614240,12181,5305742,11
7001032,6135656,5663821,1690648,6442135,1107607,1470719,787119,934904,139579233,326604,3039941,0,4254931,609651,15977,5266566,251
6903251,6054139,5591544,1652124,6312187,1088071,1438126,774675,918535,138218102,321583,2992329,1,4198372,600614,12496,5178052,62
7025330,6152774,5681020,1696860,6490551,1121876,1480545,794959,944649,141255957,329491,3069905,12,4289983,615631,12034,5316470,5
6756099,5937337,5485422,1591410,6087213,1047842,1392097,753408,890802,134318290,313508,2908517,0,4096579,584740,13193,5025813,124
6967714,6107051,5639621,1682289,6427283,1107065,1469463,787018,934497,139680500,326706,3037865,1,4252156,608959,12204,5261006,6
6967038,6109114,5643130,1679623,6443638,1109406,1471003,790303,938132,139951708,328121,3049116,2,4266790,611109,12104,5275935,30
6741741,5924342,5473620,1592952,6083633,1049960,1390974,751471,889498,134502454,312512,2905374,1,4092178,583937,12536,5019647,56
7050919,6177260,5704480,1716128,6563643,1127223,1501045,802704,953044,141564009,333272,3093098,1,4318765,619311,12830,5357831,26
6796862,5969083,5513865,1608939,6139271,1055189,1400186,758423,897236,134805737,315495,2926233,1,4118872,588334,13721,5055375,112
7150690,6258186,5777901,1743136,6679919,1152943,1523580,816022,969627,144354977,338205,3148765,0,4381366,629784,13315,5456963,101
6900187,6059477,5591467,1645568,6258747,1076962,1432826,769270,911268,136838439,319859,2969680,1,4168168,595911,19851,5146911,511
7146915,6256675,5774942,1745886,6677147,1151168,1529426,815714,968897,144061718,338209,3143534,5,4376671,628816,14457,5454754,130
6985391,6118128,5646739,1689498,6412748,1107229,1466359,783924,930488,139847004,325157,3026741,1,4237093,607125,13309,5250127,8
6879912,6038205,5574935,1647361,6274756,1079929,1436712,769528,912563,137112045,319791,2972858,2,4173817,596508,15304,5149359,215
7000064,6135673,5665029,1683544,6432600,1106347,1469740,789396,936237,139585040,327728,3044775,0,4259998,610676,14916,5271858,211
6992980,6127792,5657631,1682378,6426405,1110218,1468410,788719,935714,140396336,327339,3046482,3,4256614,610387,13041,5276400,62
7014158,6145562,5674251,1690865,6460535,1111135,1473163,791086,938666,140081946,328288,3052212,1,4270714,612017,14197,5286698,153
7076172,6197141,5719836,1723869,6568091,1135867,1503486,800701,951595,142745670,331737,3094349,1,4316506,619428,14747,5367654,181
7077514,6197005,5722957,1715977,6579746,1133793,1503078,805397,955956,142515071,333919,3106183,0,4334353,622072,11938,5381794,12
7028638,6159596,5687166,1703791,6516594,1121362,1491924,797666,947367,140991746,331022,3075704,0,4299448,616378,13887,5329460,97
6953806,6098700,5627606,1676515,6362769,1093781,1455159,777494,922580,138329462,322907,3001400,1,4207768,601999,17576,5206035,333
6937076,6084084,5615913,1670965,6350334,1095787,1453015,777801,922513,138752462,322878,3004353,0,4209265,602517,15370,5206664,199
6870974,6030668,5570212,1637538,6264226,1080924,1431820,772483,914704,137451781,320952,2981574,7,4183129,598432,13325,5156985,75
6956999,6100486,5633633,1675201,6402961,1100565,1463045,784631,931023,139090861,325833,3027893,1,4240315,607180,13756,5241607,138
7069853,6190578,5715959,1712808,6550479,1127601,1496503,801295,950896,141836605,332384,3091153,1,4314367,619016,13031,5357449,92
6883968,6038300,5574030,1645802,6258152,1077451,1427831,767080,910413,136751102,318584,2964874,1,4164721,595574,15086,5133841,188
6900428,6054744,5592272,1650830,6312995,1088967,1444418,777413,920890,138287075,322869,2999242,3,4203622,601844,12803,5190052,89
6796157,5968854,5514579,1608091,6156992,1061732,1403254,759685,899714,135730554,315888,2937113,0,4128580,589658,12268,5074382,83
7040885,6168395,5695086,1698288,6500899,1116574,1486439,797685,945901,140659619,331255,3071687,1,4293418,615613,13283,5323880,107
7140959,6247896,5766639,1747331,6664747,1149981,1523694,810901,964854,143793009,335910,3131632,0,4363486,626775,13880,5433544,110
6833470,5998835,5543976,1622500,6227002,1074086,1419824,768534,910057,136987875,319326,2969231,0,4168324,596023,10785,5127152,1
7067710,6192101,5720312,1712923,6580300,1131331,1504179,807356,957047,142252611,335068,3108450,1,4336732,622456,12147,5382152,52
6807119,5977346,5523267,1620688,6201790,1066498,1415462,763500,904320,135958875,317525,2948407,0,4144975,591825,11477,5095740,4
6898812,6049265,5586197,1657118,6312877,1089788,1439225,773686,918065,138233902,321109,2990380,3,4193503,599995,12290,5175110,7
6898983,6054848,5590101,1648319,6289747,1084408,1439079,773754,916755,137684051,321342,2985871,0,4189873,599511,15574,5170567,234
6879887,6035388,5574137,1650516,6293920,1082659,1439324,771699,915611,137237509,320641,2981360,1,4184494,598254,12896,5159329,49
7067106,6191034,5718514,1717096,6593520,1133933,1509323,807126,957975,142415567,334735,3109626,2,4340134,622965,12235,5387414,30
6786073,5958803,5506022,1601123,6129715,1055413,1396407,757769,896527,135003569,314977,2925922,1,4119388,588497,11934,5052942,44
6858230,6018846,5558626,1630439,6221982,1067084,1421099,766424,907354,135797183,318764,2955879,0,4155718,593893,14285,5113542,155
6904907,6061554,5596201,1646085,6289465,1083427,1439850,774908,917511,137583239,321951,2988758,1,4192705,600104,16849,5175219,310
6901547,6052738,5588436,1661704,6326317,1088682,1447800,774079,919567,137701668,321552,2990717,0,4196377,600027,13290,5179791,49
6909645,6060844,5597807,1654643,6317421,1083999,1442447,775758,918935,137544559,322374,2991532,1,4197958,600480,13793,5176722,138
6866813,6025986,5567552,1637559,6273431,1078240,1431823,772651,915440,137074534,321291,2981670,0,4184581,598297,11701,5154153,11
6869666,6029497,5570041,1643599,6285609,1081800,1434486,772708,915784,137509322,321119,2983385,1,4185955,598511,12574,5158254,77
6921516,6072641,5605991,1655301,6307156,1086227,1441215,775249,918617,137801673,321905,2991592,5,4196488,600799,16390,5179433,289
6945522,6096756,5624675,1669692,6341768,1088120,1454716,776351,921014,137639032,322672,2995353,0,4200934,600984,20566,5195410,534
6886548,6044208,5581479,1642694,6274821,1079214,1432911,771127,913766,137133462,320362,2977466,3,4179898,597750,15144,5152691,262
7002522,6140502,5668288,1691313,6448460,1105953,1476454,789567,936058,139589111,328006,3043323,1,4258507,609940,16602,5274103,310
6997789,6133983,5666711,1689505,6482690,1114541,1481377,795933,943637,140676550,330402,3067001,0,4286920,614579,11630,5307087,10
7125679,6237291,5759722,1741311,6673878,1148937,1527272,814827,968069,143772633,337780,3139945,1,4374907,628394,11895,5443674,8
6993503,6127615,5657671,1685186,6434414,1110961,1469871,789810,937172,140196843,327688,3048451,3,4262983,611302,12570,5278556,14
7137590,6250326,5770209,1754170,6709030,1154600,1538854,816244,971009,144205518,338489,3148300,1,4382992,629363,14386,5462444,138
6991023,6129394,5658065,1692047,6450944,1109363,1475435,788539,936619,139749510,327480,3043575,5,4257076,609815,15435,5274155,209
7105364,6221803,5744995,1725763,6622887,1139958,1512045,809943,962371,142952757,335954,3123559,0,4353646,625205,13175,5411896,99
6875380,6036309,5571846,1651619,6273276,1076812,1438560,767767,911295,136449210,319162,2965591,6,4166488,595299,17506,5137718,331
6908149,6059353,5597446,1646996,6311908,1089856,1439031,777036,920804,138430114,322557,3001867,0,4206367,602326,12287,5191517,94
7060439,6183825,5709951,1711188,6554721,1131091,1499555,803269,953805,142149271,333120,3098315,0,4321597,620601,12329,5367617,18
6805625,5974907,5519723,1618771,6181984,1063628,1410242,760864,901321,135601790,316238,2938593,0,4134553,590452,12262,5079571,32
6899281,6051872,5589837,1645948,6295383,1079531,1433588,774595,917609,137171870,322034,2986417,1,4192036,599550,12696,5164352,99
6953641,6095638,5629048,1669249,6373365,1096873,1455573,782544,927785,138922900,325040,3020586,0,4229875,605694,12770,5228488,66
6869441,6031254,5568674,1644307,6268929,1079184,1433320,768629,911578,137001536,319326,2969589,4,4170787,596016,16106,5142111,278
6681258,5872506,5425854,1565250,5980047,1029619,1362320,739578,875056,132418830,307648,2857766,1,4040509,575709,12246,4936164,34
6860517,6020386,5560584,1628986,6221597,1069995,1418590,766813,907678,136346988,318721,2959712,0,4159264,594542,13439,5116909,149
7140139,6254300,5775029,1740674,6683028,1150802,1531292,818363,970831,144301043,339498,3150891,0,4384960,630066,14127,5463934,162
6918346,6069025,5606322,1661595,6361479,1095923,1454687,782316,927241,138804133,324912,3017577,0,4227043,605214,11882,5220044,14
6959506,6101178,5634465,1671028,6395990,1102392,1461328,786424,932641,139414515,326454,3032722,0,4245871,608498,12117,5248745,30
6999402,6134240,5664838,1683290,6448564,1112594,1473070,792079,939443,140480349,328738,3056572,0,4272040,612466,12441,5292638,67
7067973,6190696,5717880,1714052,6585305,1133694,1503481,806619,957706,142377835,334507,3107833,0,4338244,622709,11574,5382138,8
7187505,6285911,5802009,1773211,6761722,1167610,1545781,819742,975963,145714351,339271,3166681,0,4403890,632914,12896,5496302,73
6797414,5965186,5509193,1614111,6139939,1058826,1400361,754859,894672,135278096,313727,2920477,0,4110025,586717,12158,5051271,17
6782783,5962226,5501391,1595678,6049892,1038078,1382816,746180,882227,132981945,310448,2880126,4,4064809,579976,21389,4988327,607
6821155,5987769,5529020,1625494,6185177,1065375,1413209,760869,901804,135757032,316231,2938374,5,4133296,590484,13397,5083586,83
6944764,6086944,5619948,1668318,6363440,1098475,1453068,780627,926612,138946400,324016,3014648,4,4223218,604831,12539,5221031,19
7187521,6288683,5806446,1764970,6762751,1164554,1547973,823873,979181,145374285,341253,3174517,0,4417456,635065,13391,5507135,73
6979889,6117917,5650966,1675337,6426289,1109582,1467109,790397,937049,140343831,327898,3049988,1,4264423,611552,11744,5277385,29
6970420,6108961,5639620,1680319,6409157,1106353,1462816,783204,930593,139802649,324856,3027993,13,4239070,607120,13609,5247606,122
7116101,6230277,5752422,1734946,6648266,1146422,1524517,813356,966058,143529140,337128,3133994,0,4368535,627637,12630,5434700,16
6821843,5987310,5531708,1614275,6178695,1063808,1407491,762239,902311,135829927,316679,2943271,2,4141039,591820,11924,5086166,55
6823706,5990183,5534488,1620884,6198401,1065731,1413148,763332,903945,135800506,317225,2947350,1,4146757,592284,12546,5093615,92
6922534,6069598,5605690,1655812,6324925,1091387,1443296,777714,922081,138470584,322897,3004744,1,4210651,602826,12359,5197836,45
6979970,6120875,5654696,1683370,6461205,1114279,1477067,793773,940965,140810094,329512,3061071,0,4278631,613175,11680,5296878,34
7120893,6236856,5756874,1737097,6656312,1148229,1524027,812002,965370,143770618,336600,3131897,0,4363786,626537,14717,5435201,198
6889183,6042867,5581899,1653078,6314793,1090954,1442949,774527,919166,138440550,321539,2995944,6,4198162,600731,11669,5183233,4
7036259,6165040,5692845,1704580,6529829,1125453,1491725,799251,948903,141679154,331523,3082546,0,4305982,617455,12635,5340895,56
6809758,5976969,5521382,1610387,6148135,1060403,1400560,758513,897887,135575529,315287,2931814,0,4122619,589089,12249,5067182,65
7155874,6264675,5785897,1748096,6729084,1162941,1540246,822717,977407,145537219,340915,3172220,4,4409137,633940,11449,5500053,24
6787314,5956027,5500710,1605315,6103050,1050100,1388770,752320,890762,134279692,312794,2906757,0,4095613,584881,12797,5023776,14
6985477,6126579,5657125,1681965,6432967,1109411,1471915,789640,936256,140224402,327788,3046902,0,4260589,610657,15183,5276828,231
6953516,6097942,5631935,1667788,6387890,1101505,1458736,785142,930785,139339645,325818,3029361,2,4242619,607848,13483,5243091,127
6893480,6047162,5585098,1655742,6316461,1085865,1442032,774819,919447,137515965,321963,2991913,1,4196716,600337,12958,5174845,58
6845954,6007442,5549109,1620658,6202264,1068035,1415547,766707,907493,136128365,318674,2957611,7,4156714,594522,11773,5112483,32
6763562,5938440,5483547,1597541,6073610,1043553,1384356,747819,886228,133491542,311076,2891068,2,4077496,581649,13634,4998504,115
6955376,6098833,5632992,1666398,6382853,1095740,1457915,786029,931239,138533037,326577,3027302,0,4240960,607732,13120,5237932,74
6847392,6011470,5550816,1632362,6221814,1069651,1420586,764850,906871,136065418,317969,2953182,2,4151725,593304,15105,5109195,204
7015701,6148538,5677938,1692669,6485607,1117225,1482218,795562,944443,140674371,330092,3069249,10,4289401,615281,12906,5313390,105
6988700,6125711,5658300,1686327,6459614,1110225,1473479,792625,940166,140066608,329053,3055988,0,4273762,612671,12534,5285907,33
6862296,6022645,5561325,1633227,6241472,1076131,1425363,768088,910792,136805910,319088,2966509,0,4166302,595790,13556,5133975,144
7019572,6150397,5677584,1693698,6468696,1115467,1475753,791150,939627,140563951,328058,3055513,0,4273045,612589,14837,5294606,198
6704607,5891970,5444030,1570155,5993851,1032295,1366292,743736,878815,132898144,309697,2872970,0,4052062,577919,11700,4958295,7
6772260,5947279,5494838,1598905,6108079,1054482,1393974,755439,893340,135095729,313974,2917417,0,4106704,586648,11673,5040768,14
6959877,6100592,5632335,1677997,6398880,1102570,1464457,784117,931207,139255153,325548,3027277,4,4238974,607054,12617,5243601,35
7094032,6214252,5739269,1731630,6645924,1144824,1522259,812756,965661,143383201,337088,3132926,0,4364938,626919,12159,5427354,27
7055265,6182220,5705851,1717692,6547137,1128236,1499491,799525,949875,141643200,331679,3084046,1,4305598,617611,15710,5349001,196
6956118,6097924,5631559,1665570,6371571,1099425,1453300,782743,927733,139347510,324853,3023576,0,4232734,606289,13194,5233836,103
6803745,5975539,5520798,1615393,6182914,1064390,1410893,762916,903533,135824350,317246,2944721,1,4140637,591471,11884,5087606,46
7087200,6204631,5727945,1720503,6568302,1128582,1501196,803100,953698,141660952,333051,3095115,0,4323202,620674,14040,5363355,131
6930072,6082095,5611888,1660138,6305579,1088140,1442642,773303,916762,138029824,321129,2987316,1,4188046,599443,19371,5179512,463
6963789,6104726,5635577,1677484,6388159,1101084,1460228,782435,928245,139227666,324705,3020206,0,4231480,605907,14557,5233773,157
6865246,6024623,5562919,1638539,6238476,1076018,1424262,766626,908958,136794209,318362,2963318,0,4161511,595287,15037,5126336,188
6792991,5967114,5511511,1602986,6118525,1053216,1397555,757990,895675,134842359,315457,2922845,0,4112167,587463,13874,5052195,131
6861599,6021457,5562289,1629801,6240037,1074571,1421889,769833,911816,136788050,320001,2971572,4,4171636,596709,12244,5135330,70
6916766,6065599,5599033,1659363,6316401,1086455,1443783,774032,918895,137499309,321554,2988698,3,4193887,599937,14446,5177017,152
6971030,6110491,5642499,1674900,6405948,1106158,1464551,787143,933901,139771164,326582,3038158,1,4251856,609630,13049,5260218,52
6886049,6042838,5579881,1645842,6279564,1084525,1436246,772821,915300,138090345,321040,2983617,14,4182610,598515,13681,5165495,112
6659836,5856581,5411004,1547218,5914142,1017966,1346277,735020,868410,131453066,306117,2840800,1,4014604,572159,13184,4901101,133
6828139,5995436,5539570,1616504,6198478,1067133,1414020,766238,906870,136231610,318647,2957506,0,4155202,593958,12054,5108933,62
6848205,6012051,5554917,1626291,6237056,1075556,1425085,770844,911953,137136781,320340,2973171,0,4173631,597025,11849,5139396,37
6915215,6065406,5603134,1653758,6335280,1089866,1446885,779565,923596,138285089,323786,3007130,0,4217587,603572,12117,5201517,40
7022136,6152259,5680296,1704025,6506587,1122261,1488696,796068,945638,141156259,330252,3071826,0,4292365,615511,12907,5322750,12
7076556,6197128,5720057,1723676,6578870,1134338,1503703,801855,953452,142274706,332347,3095724,0,4321489,619959,14537,5369246,147
7048900,6177403,5701106,1708471,6506843,1118787,1488331,794973,943816,140709477,329795,3066409,10,4286323,614840,17343,5316308,356
7066595,6189211,5715065,1712699,6562024,1130714,1501205,804772,955470,141971410,333859,3102156,0,4327990,621427,12590,5373561,14
6868829,6026082,5565409,1638061,6251155,1078142,1427170,769252,911410,137283027,319635,2971134,6,4169875,596317,12172,5140841,33
7190356,6292838,5809829,1762625,6758440,1163010,1544708,823852,979060,145108712,341361,3174651,2,4415866,634959,14581,5505844,178
7021627,6150088,5677592,1703923,6489126,1116315,1483853,791768,940359,140595250,328585,3056480,3,4274284,612271,13213,5299491,68
6843786,6006742,5549418,1624954,6218719,1069806,1417200,766515,907555,136358990,318576,2959055,1,4159021,594454,12659,5113906,89
7041642,6173510,5699740,1701471,6514697,1119919,1490389,798525,946956,141034005,331431,3077009,0,4299568,616646,16303,5332079,294
6895058,6048381,5585041,1650771,6296711,1084072,1437659,774837,918439,137532403,322123,2988862,0,4190995,599613,12711,5172699,11
7319499,6399039,5908346,1815243,6990049,1203957,1598454,849607,1011525,148930977,351613,3270701,3,4532080,653070,12882,5675544,80
6931643,6078924,5615119,1663622,6377202,1099891,1456529,782893,928849,139196603,324905,3022843,0,4233919,606307,12109,5231412,37
6839775,6006230,5545259,1628668,6199847,1066419,1417435,762190,903338,135825231,316888,2944515,1,4140316,591524,16552,5095937,277
6744934,5926797,5475317,1584136,6052974,1042020,1375217,748567,886029,133554270,311418,2893561,3,4078918,582074,13748,4993483,192
6950256,6095732,5630667,1670762,6399573,1104108,1463596,785801,932028,139639125,326114,3033962,4,4246840,608359,12939,5250291,109
6873537,6029223,5568790,1638236,6255398,1075653,1427163,770497,912795,136813450,320253,2973203,2,4173772,597131,12280,5140872,14
6691738,5881431,5434356,1561920,5964700,1023584,1354106,737082,871804,131775540,306734,2851228,0,4031209,574254,13737,4919453,225
6849818,6013970,5556022,1635863,6261829,1075829,1429750,770798,913472,136653840,320457,2973892,5,4177030,597088,12966,5139898,72
6751508,5932985,5479926,1590340,6066396,1043620,1386660,749451,886480,133814457,311961,2895189,1,4079767,581817,14302,5006851,181
6728672,5912829,5461029,1578318,6017227,1036591,1371260,744062,879576,133362031,309553,2874914,0,4056001,578369,13972,4970357,173
6722570,5907826,5453570,1584604,6003582,1033519,1371969,740510,876757,132513509,308120,2861633,0,4041979,576221,16130,4950455,234
6962144,6102070,5634995,1671958,6384188,1100051,1458225,783400,929051,139189772,325211,3024748,1,4235458,606623,12753,5236644,78
7112645,6225926,5749545,1731111,6644218,1143546,1518079,811805,964963,143087147,336618,3130509,5,4364194,626671,11953,5425022,10
7135156,6244744,5766700,1732801,6647295,1145749,1517786,813738,965806,143740528,337250,3136296,2,4370320,627998,12501,5434721,89
7074241,6197140,5720270,1720415,6569779,1131362,1503448,803102,954536,141886473,333093,3098331,0,4324159,620776,15446,5370239,163
6977035,6114737,5647572,1680787,6431100,1105715,1468171,789209,936112,139534171,327599,3042350,6,4259128,610329,12131,5265415,12
7160130,6264834,5783159,1755267,6713565,1160898,1536809,819049,974293,145016662,339200,3160518,0,4395382,632242,12461,5480598,3
6804834,5979388,5518454,1611509,6110904,1050239,1396085,750963,888936,134297003,312265,2902183,0,4090312,583608,19921,5026279,531
6873192,6030309,5566286,1647398,6262982,1078868,1431742,767943,911245,136908325,318983,2965798,2,4165726,595509,14544,5137489,116
7014731,6146967,5675811,1695994,6483329,1116485,1483159,793849,942350,140555340,329413,3062686,5,4282318,613814,13604,5306499,103
7141933,6254268,5772488,1745303,6670382,1149389,1527946,813580,966582,143802997,337167,3136348,0,4369549,627786,16199,5442479,275
7014012,6144711,5674437,1690218,6468698,1110567,1476866,793579,940937,140083318,329495,3057237,4,4277056,613038,12544,5295390,34
6744974,5923092,5471660,1586264,6048123,1041501,1376663,747618,884462,133608535,310899,2888532,2,4073710,581393,12174,4989566,40
6912258,6063072,5602583,1648175,6328794,1089301,1441040,779102,922297,138476890,323526,3005883,0,4214878,603157,11641,5197243,74
6892501,6043748,5580626,1650745,6283332,1080649,1434510,771414,914634,137130214,320493,2977326,1,4179301,597876,12810,5152826,30
6990087,6128859,5662304,1683477,6475435,1114843,1481724,795921,943474,140727148,330406,3066836,5,4287544,614624,11542,5309073,16
6906523,6061127,5597968,1645223,6301988,1083475,1439340,776941,919714,137566277,322990,2995401,3,4200178,601071,14260,5182232,198
6645282,5843322,5399395,1543040,5898684,1017200,1341089,733005,866191,131365985,305134,2834237,0,4008409,571078,12133,4888985,67
6935119,6082934,5618934,1657868,6357559,1095864,1454552,783691,927901,138971493,325523,3021565,2,4232173,606080,12346,5229493,53
7118055,6232330,5749861,1738580,6614478,1139417,1513530,804809,957410,142606021,333610,3106039,4,4333966,622106,17280,5392759,296
7033601,6163847,5690693,1701706,6503278,1121690,1488385,796880,945440,141391632,330620,3073953,1,4293031,615769,13948,5326609,144
6911295,6064548,5595545,1657957,6292231,1084172,1441870,770220,914129,137493515,319878,2976506,0,4178188,597491,18045,5162631,351
7142250,6254512,5772497,1742929,6664045,1148654,1524685,813129,966177,143696650,337002,3135899,1,4367443,627620,16643,5439962,297
6855828,6018955,5558692,1628669,6219201,1067557,1418360,766678,907228,136050581,318853,2956682,4,4154860,593973,15252,5112540,227
6995805,6130469,5663024,1683289,6458181,1111939,1471389,792550,940462,140262502,328882,3058612,0,4277866,613288,11809,5289881,31
6967494,6107893,5638858,1680008,6399744,1104621,1459828,782166,928146,139848888,324357,3023582,1,4233349,606278,14813,5238643,206
6783298,5954987,5501504,1602802,6120559,1053256,1392417,754900,894313,134533091,313820,2917639,7,4109740,586820,12226,5038806,49
6908852,6060185,5594742,1656778,6309910,1085910,1441709,773744,917666,137750549,321553,2987472,1,4189534,599160,14454,5175233,152
6921204,6071102,5608511,1656830,6348411,1095547,1449334,782051,926249,138907811,324744,3017384,0,4224268,605198,12260,5218186,32
7067644,6191333,5715436,1714646,6561248,1132479,1500334,803237,954109,142194968,333071,3097650,1,4323472,620517,13776,5369631,110
6982613,6119702,5652379,1686745,6455881,1108368,1472592,789298,937249,139748897,327659,3046269,0,4264162,610628,12542,5273248,65
7113897,6229649,5752227,1727862,6627602,1139335,1514191,811707,963262,142899968,336752,3125091,2,4357498,625764,13445,5415441,127
7168575,6283527,5793861,1753791,6674516,1147837,1534844,812078,964963,143425241,336672,3129449,3,4361938,626395,23935,5443001,745
6913082,6062860,5600142,1654268,6324401,1091394,1445775,778765,922621,138609076,323384,3005861,0,4211029,603128,11724,5199546,7
7009977,6146410,5675385,1694449,6486155,1118188,1484509,793661,941802,140993260,329289,3062980,0,4282663,613647,15031,5309368,221
6990189,6126601,5657569,1693647,6475091,1114793,1481423,791721,940821,140370465,328582,3056001,3,4274383,612357,12302,5293810,28
6893377,6046967,5586310,1644791,6296494,1082046,1438036,775385,918531,137289482,322073,2990741,0,4198201,600862,12479,5170750,66
7012435,6146727,5675107,1689348,6469976,1115930,1481011,794662,942592,140676494,329765,3063760,0,4281403,614117,13783,5308713,127
6799095,5969701,5514363,1607001,6133103,1051387,1397962,757499,896438,134283165,315378,2923034,4,4114642,587480,12976,5049855,97
6950979,6095560,5631023,1669848,6397569,1099893,1461476,786755,932367,139130526,326837,3033052,0,4246207,608218,12389,5246204,42
7121475,6234856,5755506,1735196,6639430,1144681,1518454,811953,964585,143394979,336642,3129675,12,4360816,626510,13910,5426028,89
6883355,6039977,5577764,1648242,6287683,1082794,1437568,772597,916129,137439546,321054,2983105,0,4186033,598603,13495,5161746,97
7145847,6253545,5772673,1747319,6678650,1152240,1530175,815451,969508,144053472,337941,3145444,2,4377952,629520,13263,5453859,64
6905827,6058970,5594074,1649854,6297106,1084864,1437378,773616,917237,137721167,321300,2987323,1,4190116,599728,15023,5172130,218
6871718,6029994,5570674,1641956,6279868,1080685,1434590,773707,916848,137105251,321482,2985062,0,4189333,599548,12294,5159107,19
6956093,6098704,5630578,1680174,6400442,1102474,1463699,782882,929969,139212036,324966,3024524,0,4235242,606440,14068,5237645,120
6719625,5903845,5453857,1583524,6025009,1036692,1375612,743710,879943,133119745,309419,2875316,1,4058074,578473,12839,4967209,82
6885319,6040344,5577950,1644707,6274563,1082480,1432450,770703,913551,137653480,320046,2978048,0,4178911,597636,13397,5155164,125
6918288,6075963,5606284,1652215,6286465,1081901,1440647,771584,914274,137292632,320557,2979268,7,4180843,598046,21253,5165696,627
6855326,6015725,5556194,1638549,6255063,1078477,1428260,768146,911157,137069187,319110,2968813,0,4167907,595887,12543,5136007,52
7026496,6151838,5679306,1698856,6479517,1112717,1477432,791738,941207,139989377,328523,3056525,2,4275853,613103,12696,5293152,31
6812201,5982640,5522974,1617845,6138170,1057656,1401911,755674,894380,135113157,314132,2918971,0,4108372,586715,16685,5051010,298
6926423,6078363,5611671,1665804,6353972,1092410,1456916,778675,923291,138371721,323538,3004644,0,4212226,602497,15743,5207332,257
7152755,6258602,5779959,1753017,6725371,1157586,1536105,818926,974049,144518626,339221,3159299,0,4398655,632068,11884,5475553,5
7063091,6186750,5713105,1712750,6566210,1132244,1500347,804273,954820,142278848,333550,3101102,10,4327036,621048,12257,5372220,39
6856293,6018157,5560495,1633928,6263072,1075920,1431424,771490,914341,136660427,320813,2978116,4,4180378,597641,11875,5146914,47
7099671,6213273,5734788,1730351,6590786,1133574,1505794,802878,954672,142048084,332917,3098636,1,4325743,620717,14000,5373892,114
6906422,6059295,5594798,1652482,6301137,1084281,1439846,774095,917526,137645876,321562,2987537,1,4191769,599770,14627,5171112,203
7054759,6182378,5709043,1715026,6569574,1130287,1502569,802880,953826,141929466,333078,3096328,1,4323742,620107,14140,5363936,153
6875625,6031424,5569435,1637088,6243276,1074861,1422194,768462,910762,136743429,319341,2967681,0,4166695,595958,13203,5132475,95
7223234,6318157,5833776,1772874,6815164,1174532,1558682,832186,988989,146333162,344681,3203681,0,4450696,640569,12039,5556880,10
6717919,5901726,5452577,1588143,6043897,1041924,1378709,744801,881895,133703734,309699,2882100,6,4063282,579466,11940,4977816,27
6883227,6040317,5579995,1638011,6277799,1080221,1433392,774884,917403,137280732,321998,2988271,1,4192843,600185,12634,5165329,81
6952110,6094986,5628544,1676523,6398592,1102422,1461401,784199,930629,139388677,325570,3027014,0,4237666,606953,12728,5239737,45
7147641,6258439,5776351,1741399,6661833,1145236,1524755,813758,966528,143169446,337352,3134346,3,4370206,627843,16415,5436882,293
6986052,6123060,5653662,1688364,6443673,1113181,1473399,790391,938420,140395246,327922,3051106,4,4265536,611685,12808,5281590,24
6929702,6077537,5614542,1665526,6379813,1100186,1456634,783400,928799,139323747,325180,3023996,2,4235053,606298,11641,5231293,15
6973965,6110881,5642269,1683039,6421406,1104389,1466313,785216,932880,139283833,325889,3031905,0,4246810,608155,12840,5251589,43
7069062,6193579,5720339,1713487,6580141,1133406,1505157,806658,957503,142299665,334587,3110331,3,4337788,622818,12903,5385479,97
7085704,6205193,5730535,1723495,6604083,1139725,1512163,807735,959041,143132683,334793,3116020,1,4344142,623823,12132,5400167,56
7344653,6420632,5921695,1818948,6942113,1192249,1589789,840852,1001183,147434117,348092,3238031,10,4493452,647211,19708,5631058,497
6813210,5981894,5525979,1624908,6203356,1065155,1416643,763070,904229,135595546,317270,2943910,3,4142488,591575,12549,5089842,37
6856738,6017548,5556206,1635763,6230197,1072203,1423713,765847,907979,136297848,318218,2957397,2,4155739,594209,14396,5117545,160
7091165,6210486,5735075,1723402,6616274,1138737,1513127,810072,962002,142666322,335963,3120259,2,4352476,624944,12576,5407548,39
7188423,6288944,5805937,1768157,6763128,1163410,1547635,823301,979024,145149969,341257,3172850,5,4413616,634401,13093,5504203,51
7039273,6167033,5695757,1698953,6521976,1123354,1489265,801073,950356,141410197,332477,3087006,2,4310737,618522,11746,5344757,5
6785892,5958198,5502168,1605470,6115250,1053766,1395283,753254,892277,134659223,313163,2911640,1,4100500,585313,13773,5036618,124
7020460,6149893,5678908,1703722,6508181,1123051,1487045,795398,945064,141294139,329732,3071467,9,4292119,615649,12452,5320399,12
6842842,6006355,5546154,1622115,6192239,1066225,1411255,763561,904112,135872530,317270,2946312,0,4144033,592374,14512,5096889,170
7017911,6149347,5676765,1705442,6497267,1118887,1485838,792652,942033,140683236,328793,3060175,0,4279351,613284,14438,5304370,143
6778911,5956995,5498261,1600410,6077477,1044383,1387461,748830,886975,133503041,311514,2893038,0,4079683,582139,18311,5005764,417
6847656,6009342,5548931,1628796,6205333,1071753,1414699,763279,904262,136689719,316933,2950083,0,4144951,592606,13914,5105036,161
6827419,5992996,5534900,1620598,6187381,1064569,1413879,763401,904146,135745028,317480,2946177,5,4141849,591874,12500,5094902,43
6924504,6069251,5603988,1659055,6322243,1085308,1443347,776025,920598,137365272,322355,2993675,0,4202167,601435,13004,5181949,24
7017297,6147166,5673479,1697733,6463272,1115002,1475880,789418,938092,140517657,327453,3049683,1,4264870,611199,14290,5287387,147
6848352,6007301,5545958,1629530,6193070,1067421,1414258,761713,902953,135928951,316599,2943383,1,4137538,591181,13342,5095342,63
6802696,5973569,5518624,1600824,6129090,1056438,1397650,759827,898143,135261877,315946,2932142,6,4124734,589554,12694,5064931,88
6756768,5938575,5480991,1596349,6040096,1034588,1381171,743164,879432,132519970,309436,2870191,1,4052710,577607,19269,4968437,453
6835784,5999963,5540327,1632822,6214525,1067513,1421135,763214,905003,135836387,317385,2946696,6,4143058,591777,13696,5099998,96
6906713,6060126,5593018,1653867,6287050,1082214,1436889,770888,914409,137298003,320196,2977079,1,4179499,597762,16935,5157827,309
6914968,6063886,5600497,1654840,6324684,1089934,1443040,777942,921980,138230415,322958,3001394,3,4208737,602622,12331,5192998,35
7049706,6176732,5705114,1704615,6549473,1129708,1496696,803948,953980,142025964,333414,3099718,4,4325527,620974,12386,5366144,37
6809786,5977927,5521112,1609562,6140945,1059369,1396459,756899,896003,135474184,314466,2925097,4,4116913,588025,13470,5056904,163
7081174,6201372,5726990,1725786,6603977,1135813,1509717,806521,957474,142523535,334459,3110031,3,4338970,622625,12991,5388338,61
6874231,6029199,5568476,1641596,6262935,1076669,1431287,769515,911668,136884270,319791,2969944,7,4172365,596358,12135,5142112,5
6763225,5942827,5490231,1588769,6078095,1046304,1384750,752848,890322,134068977,313101,2907317,0,4096462,585067,14397,5019019,184
7009774,6146536,5670931,1693398,6438308,1109493,1473592,786538,933650,139912728,326252,3035780,2,4250134,608996,18962,5267804,445
6845344,6006483,5548701,1625613,6218749,1072972,1417672,767156,909002,136549357,318641,2962358,5,4162435,595336,11561,5119923,8
6980374,6117352,5646874,1683917,6404739,1103456,1463344,783471,929781,139484916,325187,3026213,0,4236457,606664,14470,5243447,166
7162833,6272350,5792810,1744613,6722014,1157893,1538221,824389,978269,144835748,341816,3172409,1,4412479,634619,12918,5496880,108
6960866,6102650,5636627,1673434,6409405,1103557,1462537,787526,934615,139213501,326875,3037770,1,4254151,609714,12683,5253444,35
6945178,6090206,5621738,1664055,6340103,1091537,1449583,779789,924172,138271002,323923,3007300,10,4213144,603613,15028,5208518,159
6968295,6108703,5640741,1683848,6427411,1106695,1467872,785528,932745,139786240,325988,3033726,5,4247839,608222,13643,5254920,108
6828775,5994033,5533711,1622494,6166871,1062049,1410755,759401,899218,135484668,315702,2932488,0,4124404,589266,14570,5077268,162
6728579,5912035,5459189,1584575,6022394,1037016,1376531,744287,880829,133052803,309721,2875561,0,4056859,578665,13979,4971896,121
7019025,6149948,5678764,1696730,6487333,1113877,1481051,794154,942615,140321750,329817,3062337,5,4281226,613548,13163,5304054,86
7125616,6235961,5757464,1742664,6661489,1148431,1524080,812491,965404,143779307,336675,3133698,1,4366267,627187,12358,5434513,10
6741745,5923823,5470914,1592129,6058378,1040119,1383368,746687,884071,133103714,310689,2884545,0,4071754,580512,14966,4986725,184
7150885,6260072,5777826,1745794,6673698,1147004,1524540,813753,967337,143406547,337349,3135901,2,4371850,628021,15749,5438545,260
7158123,6265952,5785532,1752059,6712480,1156496,1536911,819529,973609,144541920,339681,3158930,6,4395679,631809,13593,5476557,118
7003125,6134707,5663608,1689693,6446340,1109136,1470587,788364,936126,139922923,327197,3043664,0,4258531,610121,13315,5273488,87
6745104,5925683,5474226,1587002,6059752,1045065,1380877,749555,886601,133986256,311669,2896604,0,4081753,582715,12871,5002847,88
6740768,5920701,5469782,1582113,6037189,1039286,1374928,747753,883718,133504621,311182,2887799,0,4071541,580929,12150,4987626,39
6809980,5976008,5517139,1612449,6121787,1052676,1397345,753869,892999,134496049,313528,2913248,1,4102021,585731,14069,5039769,130
7398224,6465557,5962734,1845266,7046894,1213172,1616700,851345,1015459,149593801,352115,3282234,0,4544674,655285,19465,5709691,475
6811433,5985217,5525929,1611051,6136512,1058433,1405379,758060,896473,135391329,315274,2927758,0,4116157,588065,16723,5066418,353
6829542,5993163,5535788,1626638,6204541,1068640,1413331,762185,904035,136053574,316690,2948067,5,4143055,591970,12591,5095490,63
6952403,6096038,5630278,1667747,6384055,1098804,1458376,785014,930085,139250575,326148,3027572,2,4237345,606814,12397,5240226,46
7081805,6200515,5724193,1721588,6581639,1136379,1504329,803485,954685,142872005,333104,3102009,3,4325755,620822,12796,5379774,74
6804049,5972422,5518523,1615890,6177395,1060614,1409460,760164,900709,135121486,315963,2936348,5,4134844,590311,11858,5073636,21
6920495,6072314,5605269,1652370,6302865,1085092,1442715,775794,918769,137719031,322369,2991045,0,4196038,600445,15893,5182791,257
6986834,6125047,5657880,1678758,6450381,1108552,1470093,791107,938940,139813067,328330,3052049,4,4271464,612124,13207,5280341,142
6989378,6127442,5660290,1689419,6474378,1113698,1477808,793605,941280,140547419,329529,3061552,0,4277782,613038,12385,5297430,40
6771246,5948777,5493059,1587366,6055668,1041181,1378837,748942,886002,133407583,311641,2893793,1,4079095,582258,16203,5001182,306
6834073,5999884,5542659,1625842,6216493,1073262,1418393,767187,908108,136851254,318786,2961603,8,4157494,594605,12432,5118275,42
7312856,6392718,5901112,1808558,6943093,1194047,1590957,844783,1005419,147905075,349794,3252223,3,4509451,649883,14301,5644874,137
7311431,6391517,5896626,1812306,6921453,1192871,1584946,839098,999474,147774681,347207,3235402,6,4487107,646422,16689,5621310,289
6780866,5952982,5497768,1605186,6103914,1049520,1391878,752590,890582,134307319,313065,2905976,0,4093648,584252,12808,5024844,65
6910723,6059088,5596339,1643976,6292097,1081647,1432502,775507,918709,137249362,322098,2989871,0,4198303,600999,12129,5170719,51
7018183,6148076,5676227,1697856,6481990,1113980,1480920,792386,941810,140015023,328806,3059008,0,4278454,613489,14023,5297829,111
6784000,5959014,5506279,1605992,6142202,1056390,1404085,759097,897875,135098046,315864,2930850,2,4122214,588641,12093,5062700,37
6816437,5988431,5531161,1613623,6169608,1063549,1410356,763015,902713,135824709,317272,2944813,0,4138474,591645,14617,5090270,204
7057971,6181977,5708647,1708158,6538022,1125446,1491396,799898,948900,141698138,331652,3084160,0,4309222,618225,13808,5344028,140
6903709,6054671,5593549,1647086,6302060,1086544,1436578,776102,919254,138115768,322305,2996667,5,4201312,601437,11855,5180366,47
7067078,6189512,5714804,1717903,6571941,1134389,1501405,802280,954045,142225036,332440,3099093,0,4325368,620886,13752,5369067,122
6822443,5988961,5532768,1622656,6196866,1066643,1412111,763322,903798,136044626,317190,2946757,1,4143895,592197,12649,5092369,60
7009096,6141323,5672229,1691456,6483394,1114985,1477420,793800,942602,140423364,329464,3064001,1,4283485,614015,12522,5302289,55
6946978,6087232,5620562,1663808,6344260,1091310,1445076,778796,923492,138221162,323456,3005733,12,4213384,603255,12505,5203067,28
6935067,6081731,5617728,1658014,6362658,1097379,1451360,783915,929019,138996947,325443,3022745,4,4234165,606640,11571,5229397,15
6959006,6104081,5635837,1673180,6393181,1103332,1463666,785053,931081,139475030,325955,3030552,2,4240786,607491,14913,5248866,189
6896305,6051350,5587177,1646345,6276595,1082767,1434248,771520,913701,137759587,320434,2979748,2,4179859,597844,15275,5160802,229
7087505,6207210,5730515,1721136,6592579,1134566,1501882,804230,956586,142079151,333408,3104467,2,4334239,621921,14845,5378254,216
6833190,5997335,5538533,1619450,6181039,1066326,1410577,761706,902530,135915007,316406,2943924,2,4139626,591712,13836,5091663,139
6817985,5984516,5525658,1626089,6180798,1066475,1411728,759741,901190,135781034,315713,2937963,1,4129333,590092,13334,5081531,75
7063471,6190833,5713619,1715406,6542525,1128263,1496931,798682,948518,141767384,331039,3081987,2,4305694,617726,17750,5345417,382
7209520,6310517,5822402,1770046,6770732,1165906,1549775,823680,980463,145155650,341277,3175541,1,4417231,635204,17449,5513736,337
6728348,5909286,5460132,1575237,6019062,1033850,1368133,745677,881114,132923628,310402,2878690,0,4062817,579313,11226,4969435,5
6828069,5993847,5537308,1619114,6198452,1069721,1414866,765614,906255,136428862,318081,2955154,2,4153201,593857,11674,5108386,22
6849108,6015934,5555590,1631176,6238797,1070985,1428839,768998,910608,136222052,319980,2964681,0,4164277,594977,14833,5130275,203
6928738,6074032,5608796,1655209,6322771,1090008,1441598,777879,922611,138031699,322972,3003246,0,4209988,603012,12990,5195866,58
7001279,6134479,5665014,1690242,6468983,1116010,1476273,791954,940265,140776563,328470,3058278,0,4275661,612873,11976,5296526,34
7073644,6203116,5722287,1719197,6553601,1130903,1505868,800492,951050,141895759,331947,3087925,1,4310779,618597,20114,5362208,508
7119785,6234061,5756750,1738704,6659690,1148310,1523258,813272,966091,143821971,337097,3137969,0,4369786,627754,13200,5436906,92
6937062,6081622,5616176,1666901,6361770,1096404,1453173,780968,926430,138831469,324244,3015032,1,4223413,604810,12233,5218040,21
6977650,6118235,5649549,1670562,6395959,1102374,1457580,786458,932482,139425084,326482,3035068,1,4247938,608833,14788,5251837,228
7188716,6289503,5805308,1770032,6769315,1167463,1548323,821859,978539,145544167,340312,3171581,1,4410964,634132,13945,5505169,137
6984217,6119413,5649905,1684978,6434748,1108565,1466981,788020,936056,139793630,326993,3041290,2,4255996,609908,12370,5266248,13
6871147,6029434,5569905,1643117,6280533,1080984,1433761,772219,915227,137284923,320850,2981490,7,4184230,598391,12399,5155725,57
6993875,6127944,5657424,1682545,6423687,1107659,1466346,788060,935494,139781485,327031,3041658,0,4255891,610068,13000,5267615,84
7116565,6227678,5747308,1725974,6584422,1134592,1504089,805063,956130,142334023,333727,3104233,1,4331857,622116,14449,5385133,149
7101361,6217981,5737784,1734553,6607601,1140197,1512427,803910,956197,142924137,333116,3104089,1,4330606,621454,15477,5389147,219
6904869,6055744,5592300,1645688,6289885,1084729,1432537,773853,917194,137770082,321253,2988601,1,4192669,600140,13227,5170256,121
7098534,6216531,5741126,1725965,6620950,1138510,1513340,810189,961778,142891580,336097,3122638,0,4352845,625038,12663,5408609,80
6951890,6095697,5631061,1668386,6394555,1106651,1460164,786693,932278,140205649,326310,3037936,1,4249111,609124,11823,5255446,19
6962544,6104421,5635828,1675562,6395254,1104072,1459630,783706,930111,139631609,325130,3026777,1,4237429,607077,13984,5242467,149
7183654,6289821,5802861,1755123,6698252,1155753,1532708,816206,969785,144459424,338030,3148007,3,4382320,630111,19021,5466667,472
6992151,6128824,5657901,1681085,6424620,1110655,1467792,788641,935588,140300586,327024,3043882,0,4257721,610667,14495,5273766,162
7135737,6245877,5767080,1746566,6693640,1154506,1528802,816703,971500,144259148,338526,3151101,1,4385050,630121,12267,5459989,7
6918901,6069285,5607230,1660300,6360938,1094685,1451557,781418,926475,138758346,324692,3016945,0,4225009,604630,11941,5216358,41
7081307,6202784,5725110,1717665,6566489,1132359,1498689,801901,953010,142177585,332432,3095849,3,4320874,620022,15666,5367484,249
6964004,6104654,5638630,1677458,6423173,1105565,1466035,787339,934109,139761464,326881,3038337,5,4253647,609047,12074,5260350,1
6847587,6009160,5548261,1639023,6229257,1072529,1423908,763353,905668,136287622,317191,2951217,4,4148188,592484,14288,5109771,134
6997428,6134504,5664928,1684410,6449927,1111179,1473657,792189,939045,140262827,328796,3053889,2,4270996,612341,13958,5288421,145
7030953,6160607,5688586,1695333,6496399,1122181,1484362,796964,945962,141391899,330479,3075413,0,4296847,616497,13297,5326877,106
7161171,6269748,5787611,1749531,6704921,1155841,1533839,819569,974225,144263092,339562,3158209,1,4395880,632400,15269,5474901,196
6948797,6091282,5626829,1673795,6399682,1100650,1460366,783976,930142,139206441,325512,3026746,0,4239658,606918,11859,5237193,8
6994638,6131674,5663844,1688361,6469273,1111059,1479394,794224,941771,140138790,329877,3060527,0,4279855,613470,12691,5295724,44
7204565,6298646,5815387,1774578,6793030,1168357,1548777,824624,982171,145339695,341344,3180854,0,4426765,636476,11867,5514313,6
7138207,6246909,5766850,1745336,6671657,1150600,1526026,813569,967225,143967175,337007,3138017,4,4371676,628295,13194,5441308,84
6981547,6118823,5650546,1683250,6430050,1104548,1471185,788783,935550,139522942,327606,3040144,0,4256329,609775,12686,5265226,35
7118699,6232807,5756131,1731765,6656962,1144566,1519575,814892,967622,143344228,337879,3136810,6,4373362,628331,12302,5434603,38
7075886,6196764,5722215,1719920,6583862,1131916,1503874,804609,955558,142112388,333761,3102158,5,4330129,621278,13121,5374746,80
6798373,5966973,5511505,1608244,6132895,1056191,1398308,756666,895814,135121115,314615,2923178,0,4114171,587562,11938,5053169,11
6836009,6005254,5541368,1623549,6154991,1061548,1409283,757478,897079,135355486,314828,2926918,5,4116562,588310,19331,5070180,487
7223310,6322612,5833255,1775808,6776970,1166526,1555211,826449,982347,145266750,342641,3182805,5,4423078,636386,17792,5525908,324
7020176,6151030,5682162,1692783,6497261,1119318,1481131,797708,945846,141236036,331029,3076549,6,4296799,616242,11332,5323038,15
6910866,6059847,5595969,1656664,6319005,1087623,1441864,776084,920456,137847904,322340,2994891,8,4201426,601320,12572,5182818,21
6889394,6045149,5580827,1646787,6276984,1077937,1434029,770214,913528,136754365,320124,2973589,0,4175911,596955,15404,5149183,221
7099262,6215884,5736918,1731621,6599898,1134377,1510543,804799,956223,142167834,333853,3102770,0,4330597,621339,15091,5383050,156
6923236,6072645,5607023,1659066,6329284,1087497,1444874,776384,920716,137788225,322481,2997056,0,4204429,601483,14839,5187443,210
6780987,5953916,5500069,1595536,6103291,1051508,1387913,753291,892155,134549542,313014,2912609,1,4103692,585975,12940,5031806,134
6890544,6046043,5583985,1647600,6301450,1083411,1438257,775247,919216,137381267,322169,2990230,4,4196119,600326,12814,5172096,86
6970589,6109888,5642522,1685417,6442824,1109614,1469975,787860,935976,139929560,326891,3041806,0,4258651,609899,12543,5267169,28
6937354,6082189,5617258,1660713,6354715,1095018,1449761,781491,926772,138538806,324315,3015189,2,4226758,605569,12682,5216629,49
6943119,6086404,5623749,1656936,6364459,1096488,1449033,783843,928593,139070628,325416,3024851,0,4235980,606894,10837,5229237,6
6744340,5925427,5475520,1586291,6071950,1046445,1384647,752239,889642,134211878,312925,2905483,0,4092628,584271,11493,5015344,16
6927431,6077746,5609944,1659817,6320141,1086903,1445803,774985,918979,137707315,321994,2992064,5,4196632,600315,16844,5185169,318
6853029,6012344,5553931,1629464,6230654,1074470,1419594,767642,909643,136852690,318848,2965493,0,4164892,595672,11792,5126150,5
7034985,6163117,5690785,1696515,6497128,1119968,1482262,797680,946548,141027952,330851,3075594,5,4297192,616749,13235,5323565,84
6871016,6028473,5566721,1633691,6238566,1077963,1422039,768793,911078,137148880,319191,2970136,3,4168987,596650,13364,5137265,109
7021384,6152864,5680659,1696266,6487577,1118160,1481545,794641,943349,140841709,329573,3065004,4,4286092,614636,13818,5310160,137
7046120,6172950,5698627,1709102,6527150,1125581,1494352,798170,948315,141431364,331057,3080906,1,4302667,617232,14143,5339891,132
6974562,6116624,5648006,1678531,6424045,1106716,1470665,788205,934982,139849294,327280,3041258,1,4254892,609520,14444,5268294,173
6894171,6046515,5584063,1651420,6288536,1083831,1436975,771562,914563,137836655,320484,2982068,0,4183393,598081,12682,5161086,90
6998277,6132231,5663703,1690855,6464284,1115846,1476528,792497,940537,140845431,328727,3059922,1,4275967,613248,11785,5295273,15
6804465,5973145,5516484,1610445,6137016,1058023,1399145,755592,895026,135137716,313921,2921452,3,4113493,587545,13949,5052842,155
6854740,6015375,5555866,1626924,6217171,1070246,1417886,766701,908251,136115187,318699,2960200,3,4158799,594715,13193,5117914,113
7369981,6440045,5944812,1838975,7070400,1219559,1621965,857812,1022330,150505614,354946,3303326,1,4568221,658844,12552,5737654,28
6996409,6132978,5663468,1687752,6466162,1114024,1479132,793553,941190,140521637,329430,3058435,0,4276636,612968,12775,5299473,47
7131717,6242260,5764618,1733500,6664735,1151902,1521153,816436,970176,144134799,338200,3148604,2,4383769,630389,11740,5453411,6
7050753,6175516,5702749,1707343,6543756,1126479,1493474,801749,952414,141476312,332607,3090950,1,4316338,619415,11922,5351135,18
6733687,5914576,5463495,1580078,6023627,1039482,1371449,746366,882329,133653412,310434,2883026,3,4064824,580172,12100,4980041,27
6906261,6058487,5595141,1644335,6287474,1082113,1439496,776365,918608,137505541,322670,2992103,1,4196413,600851,13471,5179083,86
6789935,5960512,5505943,1609117,6148538,1058570,1400039,757128,897673,134998910,314655,2925389,0,4120567,588247,11882,5055999,1
6966074,6105103,5636293,1679940,6398195,1099271,1463568,781855,928230,138916206,324658,3019438,0,4231264,605376,13688,5233239,127
6863157,6020150,5560154,1634707,6239629,1074492,1421969,768078,910109,136698569,319123,2964982,2,4164877,595617,11937,5127911,9
6998898,6136179,5663411,1686094,6425645,1105289,1468649,786471,933869,139224334,326310,3035652,4,4251301,609343,17989,5259852,365
6970836,6115435,5644980,1677630,6411300,1105461,1468934,786991,933537,139629860,326675,3034941,5,4248133,608751,16343,5260562,254
7176681,6288367,5800663,1754769,6692321,1151023,1535875,815731,968668,143868657,338272,3143336,0,4375327,628788,21358,5460436,614
6913982,6062577,5599032,1660013,6336695,1093341,1447207,777373,922629,138596186,322699,3004290,0,4210054,602654,11931,5198509,19
7078166,6198468,5720436,1714160,6546622,1131066,1497491,802339,953280,141965427,332674,3094433,2,4318012,620267,14447,5364762,117
7092135,6211803,5735702,1725220,6607187,1139522,1512159,808107,959377,143108446,335007,3116437,0,4344367,623931,13283,5401729,124
7083544,6202973,5726678,1729342,6608075,1140428,1513834,806109,958355,143014506,334216,3112078,0,4337935,622726,13179,5396887,36
7102902,6218615,5741744,1727900,6623779,1140058,1512202,808980,961693,142852061,335450,3119205,1,4351732,624688,12823,5406513,67
7041567,6168495,5692896,1708775,6512519,1124238,1491629,796987,946586,141388558,330656,3074424,0,4292755,615859,13918,5331950,72
7142975,6253299,5773043,1740847,6664220,1149199,1525949,815493,968300,143815979,338003,3142538,4,4376920,629289,14376,5447392,145
6842731,6006557,5549687,1628426,6226721,1071663,1419893,767417,908108,136719123,318971,2962734,2,4160728,594727,12352,5119342,73
6902819,6055461,5593091,1656630,6327638,1088826,1446709,776784,920622,138131029,322624,2997287,0,4203961,601462,12898,5187640,67
6819480,5985066,5528949,1612233,6167787,1061000,1403989,761582,901957,135336558,316582,2939175,2,4137145,591067,11888,5078651,37
6962955,6105145,5638932,1669918,6405631,1106276,1461502,788030,934402,139943557,327012,3041301,0,4254304,610016,12778,5262250,47
6869552,6026514,5566685,1640696,6270820,1078621,1430911,770549,913478,137154572,320244,2975272,0,4177750,597125,11875,5147359,5
6902936,6055436,5591339,1663276,6327911,1090719,1447150,774737,919545,138260493,321629,2993866,0,4199011,600710,13890,5182394,105
6939008,6088575,5618747,1661035,6322005,1090250,1444118,776098,919995,138314379,322303,2997105,0,4200505,601337,18097,5193155,385
6992704,6128292,5658743,1687387,6450593,1108610,1475114,789669,937148,139897768,327776,3045504,1,4263334,610587,12915,5276916,99
6723925,5910099,5457632,1577353,6006295,1033830,1371446,742851,878814,132667954,309237,2871138,0,4051270,577641,15553,4963449,230
6771710,5945033,5489785,1598472,6073381,1045615,1385946,749286,886815,133870029,311659,2894707,0,4080487,582254,13462,5006292,101
7174015,6279723,5795753,1760728,6737674,1160792,1542025,820285,975898,144733265,339826,3161680,0,4401445,632640,15146,5486663,202
7029805,6159880,5686409,1698068,6490291,1120504,1481968,794835,943771,141157010,329630,3068101,0,4287040,614931,14462,5316872,164
6937397,6081308,5615668,1661309,6349025,1092814,1447251,779458,925257,138199089,323594,3009607,0,4220002,604277,12993,5207742,63
6950817,6092728,5626788,1676412,6396863,1102225,1458785,782930,928820,139465368,324900,3022877,0,4233598,606118,12518,5233707,34
7159334,6264274,5780278,1753739,6691079,1153559,1529842,815584,970550,143931346,337996,3144824,0,4378561,629500,14555,5456807,92
7013364,6146363,5677406,1692306,6490423,1116887,1480751,796589,944761,140844896,330535,3070771,0,4291666,615648,12368,5312984,62
6986838,6122032,5653024,1681738,6431215,1106990,1469406,788635,935915,139767532,327334,3042724,3,4258900,610235,12320,5270463,22
6875222,6035869,5572712,1635139,6246927,1077913,1426121,769082,911297,137056546,319349,2969957,0,4171297,596706,16156,5140810,296
7014736,6146766,5678456,1692396,6501587,1119081,1484790,797295,945830,141112360,330826,3074721,0,4297264,616084,11283,5322322,14
6705081,5892518,5442455,1571467,5974736,1024611,1359634,738621,873021,131820360,307661,2852731,0,4031113,574282,14506,4927781,188
6967855,6105169,5638043,1675971,6402108,1099929,1459767,784082,930442,138992803,325551,3026162,1,4239925,606956,12170,5238881,27
6995161,6132111,5661685,1688465,6447845,1109911,1473415,788677,936064,140094172,327300,3045261,1,4260781,610271,14843,5275910,213
6818973,5982635,5525721,1620375,6172124,1058440,1403494,759479,899909,134871892,315829,2930806,0,4126930,589333,12227,5065196,4
7034242,6165728,5688789,1705428,6484616,1115397,1483654,790198,939150,140255248,327888,3052674,0,4268944,611694,18637,5295750,423
7121760,6232564,5756192,1735676,6660739,1148413,1518649,812773,966146,143763460,336608,3135858,2,4371265,628022,11809,5432160,27
6978307,6118131,5649244,1672536,6395372,1099587,1456831,784602,930033,139203949,325787,3028023,0,4241110,607263,15405,5242374,247
7163694,6269176,5788807,1750328,6720380,1161091,1535738,821563,975839,145196327,340362,3166248,0,4403488,633253,12021,5489904,15
7136830,6249213,5769922,1744588,6692939,1152229,1533287,818692,972930,143893344,339490,3151618,0,4389442,630914,13190,5463693,51
7043554,6170334,5696680,1708648,6532426,1125306,1493391,798009,949033,141207745,330851,3080841,0,4306555,617761,14200,5337632,127
6796724,5968337,5515139,1603756,6142610,1058462,1402231,760835,899092,135613048,316440,2936036,0,4127914,589880,11141,5071391,12
7063148,6185142,5710472,1720297,6565196,1134130,1500163,800807,951964,142435366,331861,3094100,0,4315759,619456,13107,5362085,82
7106927,6224446,5745887,1732627,6630725,1139777,1518881,810357,962554,142792196,336113,3121070,2,4353271,625105,14546,5412667,134
6840998,6010987,5546232,1625086,6162932,1059335,1410472,757270,896651,135112576,314929,2925416,2,4116025,587722,21179,5069672,579
6880305,6038628,5577366,1635973,6260446,1080078,1427267,771128,913444,137455684,320299,2979093,4,4179886,597952,14340,5152284,206
7230589,6328156,5841986,1782584,6843891,1179793,1569689,834640,992505,146672854,345904,3214354,0,4459972,641916,13940,5576556,124
6785468,5958203,5505373,1601635,6131731,1056075,1394392,757056,895964,135028829,314611,2923470,0,4117411,588031,11863,5049257,70
7170054,6274601,5792025,1759177,6730529,1161781,1540888,820750,975892,145048554,340010,3164515,0,4401298,632870,13356,5489558,72
6965953,6105916,5637939,1682649,6419213,1107005,1467797,785058,932609,139706076,325796,3034053,1,4245841,608105,13034,5254359,74
6980791,6127481,5649045,1673666,6330939,1088527,1451888,774375,917762,137886929,321639,2988738,0,4191976,599797,25059,5193881,838
6959862,6101349,5633215,1672198,6377780,1099930,1457564,783508,928839,139221578,325188,3022046,2,4232839,606485,13498,5233788,99
6836440,6000748,5542333,1625775,6219335,1073604,1420737,766428,908402,136743474,318441,2960115,5,4157623,594413,12041,5120750,19
7092870,6212006,5735214,1727000,6610975,1139463,1511706,807521,959651,142847770,334751,3114974,0,4343614,623750,13600,5397961,140
7028547,6157165,5683504,1700447,6486399,1115337,1484193,792877,941356,140521212,329122,3059308,0,4277236,612834,13888,5304805,133
6907426,6058575,5593300,1650555,6291725,1082610,1436083,772587,916255,137258198,320903,2983190,0,4187827,599083,14817,5164376,184
6904499,6058516,5596139,1653518,6325082,1089363,1444437,777300,921081,138193041,322842,3000375,0,4205998,601882,13617,5191088,148
7071620,6194455,5718342,1718654,6567538,1130916,1501465,802229,953213,141948606,332833,3095454,0,4318975,619654,14390,5365238,170
7018878,6148338,5674431,1704531,6482431,1117088,1484040,790054,939292,140544714,327755,3052524,5,4268953,611604,14538,5295946,118
6962439,6104902,5637463,1676605,6409592,1106215,1463559,786365,932895,139864249,326365,3035099,4,4247011,608418,13015,5254774,97
6911408,6061889,5598958,1651888,6320874,1091657,1442918,777914,922336,138531967,322957,3004330,3,4210798,602949,12352,5197383,45
7075768,6199916,5721513,1711674,6533809,1124928,1492460,799259,948523,141502953,331595,3082038,0,4304293,617574,17698,5346211,356
6933847,6083204,5617479,1662277,6352574,1094299,1454244,779407,923782,138732741,323654,3009887,0,4217944,603547,15219,5214803,238
6977410,6116265,5643093,1683288,6387726,1099672,1460692,779382,925782,138827849,323445,3011549,3,4220233,604033,17184,5225098,334
6712036,5896981,5449068,1579588,6028705,1036164,1373714,744388,881109,132984967,309784,2877808,2,4061530,578912,11525,4967955,16
6877507,6036875,5577787,1639264,6285338,1081909,1434709,774888,917283,137732457,322134,2989712,2,4192486,599654,12253,5168110,97
6986452,6122599,5654006,1680148,6430526,1106083,1469657,789113,936160,139629575,327544,3042943,1,4260556,610490,12629,5269393,61
6779635,5954718,5500185,1601135,6118433,1056219,1398337,756180,894846,135150233,314367,2920887,1,4110664,587109,12689,5050883,66
6921306,6072275,5608109,1656079,6342896,1094559,1446750,780551,925279,138725267,323997,3011254,7,4221625,604456,13373,5209562,122
6634567,5834442,5392438,1542863,5892539,1013875,1338369,731156,863381,131192748,304448,2828138,1,3999325,569431,11735,4875639,85
7009231,6144439,5671453,1701968,6476057,1116210,1485425,791371,939480,140623319,328367,3053900,3,4270342,611977,15591,5295808,204
6950044,6092521,5625122,1669868,6370082,1096144,1452713,780506,926102,138683658,324009,3012139,7,4222507,604510,13671,5217034,121
7087375,6206107,5732715,1717211,6605147,1136339,1507410,808750,960463,142545324,335376,3118396,0,4350115,624576,11824,5399509,37
6899757,6052508,5590375,1649557,6307647,1083238,1440584,775559,919529,137301618,322361,2993024,1,4198804,600738,12876,5176036,81
7133454,6248750,5765173,1738212,6631927,1144172,1516382,807804,959949,143370230,334605,3116922,3,4346914,624267,18859,5411942,480
7002098,6136167,5667303,1689303,6469046,1113870,1478043,794027,941982,140353201,329513,3061894,1,4280641,613910,12404,5299244,33
6909120,6060512,5593817,1647859,6273901,1079938,1431669,771142,914691,136968530,320381,2977067,0,4179847,598041,15877,5154171,257
6761950,5939395,5487807,1597588,6109278,1051503,1392194,754679,893241,134508435,313872,2914381,0,4104571,585957,11860,5033524,12
6908384,6060605,5596960,1653857,6314435,1087216,1442990,776805,920819,137872749,322708,2998276,4,4203217,601751,13674,5185641,117
6808481,5979629,5521697,1619659,6166341,1060997,1408859,758238,898113,135327723,315153,2929040,6,4121569,588610,15334,5067372,223
6931732,6078762,5615445,1662271,6366680,1095236,1451659,782115,927560,138632069,324842,3018971,0,4229221,605538,12380,5219543,59
7025761,6155713,5685691,1699347,6514797,1121112,1487125,798406,947469,141230673,331424,3079245,2,4300339,616595,11534,5330766,6
6919203,6067890,5606055,1648354,6325603,1088393,1441734,779924,923729,138156037,324047,3009209,2,4217311,603816,11510,5200911,30
6843756,6008125,5550580,1627463,6236683,1077904,1423288,769590,911536,137312720,319580,2972587,0,4170892,596830,12109,5137056,52
7006189,6141087,5671381,1688691,6474285,1113838,1475777,793727,941872,140405602,329351,3060639,0,4280995,613744,13619,5297720,142
7002907,6136673,5666588,1688054,6459562,1112170,1476305,792508,940287,140196535,328956,3056594,0,4273555,612703,13057,5293850,55
6822557,5988718,5531993,1619163,6181873,1065539,1408579,762399,902637,136060327,316981,2945351,0,4137352,591414,12271,5090116,54
6838672,6002025,5542357,1630116,6206150,1068614,1417583,762673,904183,136104172,316919,2947563,0,4143106,592183,14142,5098890,127
6723737,5908485,5458369,1588178,6054077,1042270,1380643,746578,883823,133734295,310544,2885302,0,4070833,580230,12480,4985195,63
6992033,6128149,5660439,1686560,6464016,1113051,1475457,791843,939891,140439805,328669,3056946,3,4274857,612456,12058,5291719,49
7026197,6156465,5683521,1703335,6502395,1118925,1485899,795788,945181,140811226,330354,3069345,0,4288510,614901,13548,5316593,87
7032288,6160628,5688075,1704350,6507962,1120480,1486411,796385,945206,141073475,330395,3071219,0,4291204,615434,13314,5320773,81
6893539,6047151,5584876,1651666,6306834,1088222,1440807,773823,918013,138007947,321151,2989493,0,4196059,600239,12913,5174361,95
7144043,6251014,5771057,1740616,6661894,1148725,1522865,813692,966701,143907171,337268,3138672,0,4370518,628034,12785,5442779,64
6746944,5928542,5477425,1588127,6073398,1044809,1385157,751941,889478,133915798,313050,2903753,6,4089994,583699,12500,5013758,61
6853958,6012961,5554388,1630144,6233995,1077434,1421491,768127,910503,137072059,318870,2968668,0,4167703,596354,11416,5132114,1
7116197,6230243,5752326,1735362,6648023,1144500,1519401,811521,965053,143197708,336299,3129296,3,4364488,626907,13369,5422219,107
6937175,6082373,5617166,1663541,6365320,1095089,1454059,781733,927817,138386216,324643,3016937,3,4228018,605404,12603,5220845,45
7095491,6220017,5740929,1722044,6596695,1133560,1513767,808370,959172,142209503,335619,3111608,1,4339681,622992,16950,5397262,343
7137579,6249980,5772589,1741593,6708991,1156504,1533371,820596,975055,144613281,340148,3161237,1,4399786,632365,11618,5477608,32
6966087,6107803,5641827,1678098,6423548,1105647,1466626,788975,935246,139832853,327702,3042954,0,4256437,609677,11665,5264255,31
6712000,5895381,5446168,1580992,6018523,1034114,1370306,741585,878075,132778858,308629,2867991,9,4049710,576957,11826,4955751,9
6876014,6030014,5569805,1633594,6242258,1074458,1420910,769403,911846,136521342,319604,2970487,0,4173469,597211,12145,5133056,32
7015236,6147221,5677136,1697388,6496349,1120162,1483787,795873,944655,141139775,330127,3071034,1,4290391,615360,12667,5316583,51
7016153,6152814,5678991,1693121,6455353,1108001,1477555,790370,937048,139782111,328340,3047719,0,4262653,610669,18222,5283454,406
6876196,6031729,5570923,1636527,6259163,1082078,1427616,771832,914657,137669321,320428,2981211,2,4181581,598655,11502,5155375,1
6799760,5970315,5515330,1609520,6152277,1061802,1403276,759309,898867,135693149,315464,2932915,3,4127878,589741,12487,5070089,47
6792779,5962897,5507914,1609910,6140453,1062102,1399752,756522,896361,135677095,314095,2926947,0,4117864,588448,12297,5059812,39
6898789,6055582,5590735,1643739,6275835,1079177,1435413,772773,914957,137170814,321344,2980701,7,4181629,598056,16061,5162079,290
7153476,6259987,5780266,1751309,6718046,1157898,1534716,818898,973885,144681488,339353,3157648,0,4395058,631519,11918,5475073,18
7086458,6205246,5730680,1721893,6605293,1136542,1509114,807868,959783,142474922,334955,3115029,1,4346020,624013,12514,5394904,43
7089211,6209742,5731853,1721875,6585878,1135218,1508057,804986,955964,142580600,333848,3104456,0,4330468,621517,14979,5385794,197
7012889,6145826,5673984,1696567,6469291,1115373,1478660,790114,938072,140775303,327780,3054419,0,4268044,611607,14848,5291844,229
6812902,5981590,5526813,1616328,6183620,1063654,1410950,763113,902958,135777843,317313,2945490,1,4140340,591645,11986,5089892,34
7109778,6226354,5747274,1738945,6641000,1144342,1522678,809873,962419,143263839,335795,3122518,3,4352569,624807,14723,5418445,139
7145529,6254175,5773704,1748309,6678365,1149057,1527010,813768,966707,143786739,337315,3138036,0,4371100,627884,14638,5442580,165
6732739,5917878,5467451,1582961,6049998,1039495,1381663,749344,885784,133412186,312011,2891627,0,4077667,581607,13317,4994738,108
6809535,5978854,5523873,1608626,6163998,1062298,1406790,762556,902699,135585395,317065,2943666,0,4138837,591584,11906,5085833,29
6761932,5937955,5485412,1603812,6110255,1052255,1393420,752360,891238,134525538,312751,2908195,10,4097182,584662,12157,5025871,17
7019885,6150511,5678655,1697536,6492759,1117766,1486285,795394,944623,140729836,330156,3067999,2,4287304,614798,12899,5316376,30
6904345,6054894,5593618,1652023,6320299,1088389,1441405,776008,919907,138232523,322233,2997667,2,4204447,601412,11851,5185147,33
7021193,6154869,5678460,1701235,6451635,1110080,1476525,786557,933990,140012458,326496,3038471,1,4250173,608746,18853,5272082,440
7008736,6151842,5671751,1690301,6389103,1095066,1467900,779166,924150,138159997,323612,3006432,0,4215814,603359,26509,5225287,917
6893376,6047274,5586749,1649285,6312365,1083347,1442422,776739,920087,137441001,322899,2994299,1,4201321,600984,11931,5178676,5
6968208,6107842,5640964,1677313,6414707,1106366,1465827,787359,933681,139980241,326825,3038496,0,4250776,609022,11964,5261213,10
6858691,6020236,5559696,1629868,6220589,1072625,1421590,767387,908177,136714937,318922,2961751,4,4159039,594793,14102,5124546,154
6929413,6077807,5613648,1663435,6364629,1097482,1454019,781589,926603,139100274,324472,3016893,0,4226041,605005,12725,5221653,78
7040296,6167539,5690634,1706588,6491122,1116236,1483878,791125,940927,140234116,328115,3054886,0,4275658,612784,16812,5299369,294
6811900,5980642,5523644,1620753,6170762,1061211,1408797,758932,899265,135288708,315534,2932268,3,4126087,589302,14096,5069491,142
6987727,6126667,5660401,1680233,6460791,1115304,1471450,794301,941712,140948927,329608,3065340,1,4281322,613965,11619,5300207,59
6780851,5954908,5498840,1603030,6108228,1056032,1394453,753333,892540,134969914,312998,2914058,1,4101721,585907,13976,5039862,126
7033694,6160378,5685761,1700742,6492229,1114689,1481875,793905,943936,139983504,329534,3061413,0,4283218,614072,14176,5305386,91
6972173,6112343,5645831,1676777,6427857,1109136,1467535,789616,936918,140093646,327763,3047979,10,4262080,610891,12018,5274224,32
6969566,6110781,5643257,1673442,6402992,1100989,1461888,786297,932340,139243410,326601,3032737,1,4246102,608147,13775,5249413,142
6874978,6032181,5570961,1640405,6255818,1076011,1428668,769725,911668,136857181,319899,2970629,8,4170880,596497,13526,5138938,122
6874589,6032375,5569804,1635720,6240705,1075072,1422874,767567,909928,136700577,318835,2965037,0,4165588,595652,14747,5130404,210
7032868,6166101,5692890,1693778,6485747,1115662,1484523,797491,945053,140556906,331199,3071477,1,4291171,615592,15852,5320726,257
6972476,6110516,5644143,1682914,6433519,1106387,1467013,787543,935186,139522365,326858,3040860,3,4256611,609840,12343,5260502,32
7059094,6187247,5712604,1716024,6568437,1129648,1502262,801930,952113,141876887,332609,3091447,0,4318867,619235,15597,5360334,265
7280745,6365870,5875873,1796944,6885880,1185389,1576157,837758,996625,147239136,347026,3227116,0,4477255,644701,14238,5601213,145
7086459,6205474,5732014,1716106,6596227,1135275,1503982,808767,959814,142622075,335555,3118129,6,4346623,624092,11471,5396786,15
6932789,6080047,5615250,1665267,6365293,1094535,1456134,781448,926562,138624932,324633,3014266,2,4225333,604588,12982,5218726,61
6815246,5982794,5523944,1617947,6150650,1058907,1403568,756641,896291,135167509,314599,2924369,2,4115242,587530,14859,5060266,177
6936151,6081143,5615982,1667012,6361663,1094683,1451076,780233,925974,138373363,323955,3012242,0,4222111,604626,13251,5211020,78
6754929,5936477,5482039,1589487,6055387,1040493,1378944,747287,884160,133358827,311005,2888150,0,4071166,580791,16619,4991373,317
6772590,5948971,5494838,1599178,6106225,1053773,1394747,754606,893386,134879420,313851,2917022,2,4104226,586075,12930,5041411,68
7041534,6166861,5690595,1714349,6508632,1122682,1490563,792981,942716,141222446,328887,3063649,2,4280893,613533,14797,5316288,128
6884522,6040080,5578357,1640922,6267812,1079213,1432690,772245,914645,137102322,320871,2979957,1,4183090,598356,13284,5154996,97
6886645,6044290,5584187,1647436,6315943,1087059,1444503,776886,920065,138125989,322833,2997210,0,4203982,601078,12526,5186777,61
6950174,6095398,5630109,1677589,6423650,1107259,1469257,786656,933647,140021400,326509,3037376,1,4250401,608668,12511,5259696,51
6969199,6110437,5642877,1675703,6412335,1103450,1463159,786499,933388,139320681,326528,3035925,0,4250059,608825,13820,5253146,150
6925711,6071709,5604257,1658821,6303903,1085567,1436719,772335,916750,137595077,320528,2984576,2,4188877,599625,15416,5167484,218
7114883,6229026,5750459,1740711,6658007,1149476,1523926,810823,964875,143722345,335881,3131101,0,4362997,626628,13513,5429942,98
6837707,6002326,5545715,1627695,6223145,1066748,1418669,766029,906741,135923764,318562,2954687,2,4155001,593540,12617,5106715,99
6724020,5909177,5460079,1585603,6051669,1039908,1380945,747654,884248,133378896,311161,2888028,3,4072768,580790,12835,4986952,71
7068949,6191626,5718042,1715364,6572968,1131289,1501902,805579,955723,142173259,334185,3102929,2,4329505,621518,12404,5373750,44
6986764,6123481,5655462,1685707,6451336,1109203,1475614,791645,939386,139863577,328593,3051845,1,4271434,612221,12274,5281920,9
7019200,6152976,5680021,1698237,6487774,1118410,1484741,794521,942723,140997029,329681,3064149,2,4282396,614019,14992,5312131,183
6873549,6029522,5568482,1641563,6252773,1077197,1429557,768727,911127,136949396,319427,2970464,2,4169995,596218,12776,5139168,66
7124181,6241864,5761970,1738826,6663895,1148538,1527482,813705,966891,143780372,337476,3137764,1,4369465,627452,15632,5442693,263
6814556,5983673,5527302,1622254,6196584,1066379,1416885,762493,903563,135875273,316992,2945232,0,4141459,591522,13043,5093965,79
7040910,6166621,5694534,1701320,6512389,1120488,1485451,798159,947350,140972752,331286,3077675,0,4300354,616689,12445,5329573,21
7209950,6308587,5824899,1773857,6810080,1173196,1560848,830178,987527,146092178,343999,3199371,2,4443991,639440,12846,5549037,48
6986634,6123921,5654132,1680462,6420328,1107657,1466522,786829,933350,139976326,326377,3038323,0,4251472,609343,14538,5264245,184
7007396,6140568,5669202,1687935,6455468,1109941,1472565,791391,939269,139922152,328467,3052014,4,4269136,612091,13809,5285270,137
7129232,6241348,5761164,1737765,6646133,1145633,1517908,811539,964461,143304143,336239,3128479,0,4361587,626766,14929,5424818,187
7034649,6165200,5692025,1702844,6515569,1122692,1487414,796698,946172,141284778,330367,3074837,0,4296472,616146,14679,5326464,221
6913683,6063250,5600094,1659767,6342954,1093499,1447765,778441,923695,138523335,323222,3006680,0,4213642,603211,12333,5201766,19
7024770,6157364,5687109,1698225,6518864,1121264,1491799,799972,949208,141049456,332002,3082571,0,4306795,617885,13030,5336935,75
6880856,6036652,5575950,1642041,6280359,1086482,1431627,773171,916654,138112416,320898,2988375,15,4190596,599867,11975,5166255,36
7002062,6139011,5670449,1694055,6498768,1115992,1487453,796540,945234,140458680,330730,3069582,1,4292410,615218,13136,5314868,71
7099683,6217201,5741731,1728862,6625586,1143081,1514674,809955,961959,143370923,335648,3124445,3,4355188,625506,12872,5412483,96
6993573,6130683,5662208,1683249,6450865,1111056,1474864,792610,939828,140297007,329004,3056535,1,4273627,612756,13104,5290491,86
6916643,6067552,5603815,1653601,6326774,1090582,1446958,779974,923840,138354964,323961,3007153,0,4215181,603638,12853,5202930,59
6894311,6046357,5582997,1656311,6307303,1084255,1438876,772301,916713,137405206,320894,2983098,2,4185883,598505,12964,5163515,62
6990001,6130677,5657416,1678992,6402404,1102466,1461986,783988,930172,139415163,325476,3027592,1,4237258,606905,18081,5248574,436
6764926,5942483,5488979,1591008,6079104,1046948,1386504,751479,889424,134051660,312576,2903793,0,4092046,584015,13469,5018099,148
6753131,5933801,5482415,1594498,6093304,1050480,1391623,752666,890860,134579841,313144,2909912,0,4096927,584615,12546,5026935,77
6868428,6026848,5564191,1648347,6269135,1079758,1432188,766779,910376,137016429,318392,2963882,0,4164835,595096,14547,5133615,179
6958577,6102259,5632179,1671166,6368565,1096119,1453035,779735,925848,138426275,323675,3011203,2,4221232,604354,16779,5216695,311
7026122,6155813,5683043,1710417,6526620,1126117,1493514,795731,946244,141598324,330036,3074573,1,4293166,615492,13518,5330713,54
7161528,6269816,5786053,1746908,6682393,1153432,1532759,817354,971034,144229707,338837,3150139,1,4383766,630321,15568,5466408,203
6945247,6091830,5625638,1671320,6381912,1097600,1457570,782523,928547,138765034,325033,3021156,3,4231366,605816,14659,5227337,180
6994007,6124583,5653948,1687373,6422310,1107433,1465346,785709,933313,139748061,325888,3035826,5,4248208,608972,12409,5257725,16
6818348,5985680,5528507,1620640,6182601,1063697,1409413,759911,900855,135622296,315807,2937551,1,4132879,590180,13470,5078841,148
6946423,6087847,5621665,1668439,6360168,1093317,1449977,778535,923809,138399431,323262,3007438,0,4215328,603254,13082,5206752,106
6985764,6122844,5655982,1680576,6445024,1108530,1472666,791399,938645,139977367,328468,3051437,0,4270843,612089,11784,5280441,43
7173378,6278200,5796098,1757587,6732521,1160871,1541081,822018,976712,144996052,340638,3167421,0,4404478,633520,13749,5493361,100
6944474,6088101,5622607,1674123,6381728,1100870,1458665,782022,927828,139273379,324525,3021399,3,4230901,605882,12569,5228475,57
7072861,6194471,5719827,1721513,6583371,1134431,1507035,804594,955515,142447359,333693,3103280,0,4329682,621295,12874,5378898,54
7219273,6315325,5828914,1778078,6807522,1171419,1557618,827425,984910,145712775,342664,3189186,2,4434178,637853,14644,5536010,156
6904526,6058343,5596790,1651476,6332535,1088703,1446956,779121,923570,138066818,323837,3006708,6,4214293,602995,12304,5199362,74
6712304,5896161,5446838,1579185,6014062,1034388,1370949,742475,878947,132727996,308861,2870379,5,4053511,577846,12092,4958532,20
7033673,6165141,5690676,1700114,6495037,1117727,1485074,795206,944116,140605293,330082,3067182,1,4285924,614594,15985,5315891,267
6970316,6110085,5642903,1675003,6411346,1104357,1464069,787769,934577,139408033,326930,3038298,0,4254514,609786,12715,5257678,62
6983633,6120030,5651083,1683886,6428071,1108135,1468715,788015,934930,140001101,326969,3040650,3,4255264,609807,12748,5265722,57
7137327,6249471,5769151,1748484,6699650,1155467,1531705,816656,971742,144304693,338473,3150476,1,4385299,630056,13920,5462933,106
6915610,6069306,5606115,1654853,6339916,1090520,1447876,781016,925147,138280001,324538,3011768,2,4219396,604245,14096,5206849,156
7015583,6150063,5679882,1691853,6490383,1119003,1484706,796778,944657,141186271,330580,3071966,0,4291876,615632,13382,5320952,131
7047411,6174743,5700650,1702784,6515520,1124066,1488195,798060,947029,141634854,330973,3079342,1,4300291,616914,14126,5336599,183
7088037,6207686,5730817,1732842,6613614,1136228,1513948,805100,956713,142428674,333958,3104911,4,4332295,621406,14227,5386050,162
6990272,6129552,5656754,1684574,6422871,1104382,1470466,786683,933961,139208937,326608,3034038,0,4248820,608802,17050,5260488,292
7029287,6159342,5687589,1700550,6506520,1120432,1486934,797688,946882,141004312,331051,3075984,7,4297654,616403,12984,5326012,77
6777834,5952716,5499465,1604584,6124564,1056591,1397759,755568,894122,135233904,314043,2920636,0,4108987,586780,12395,5047217,76
6580827,5792078,5349075,1520222,5768964,990295,1312949,715949,845206,128490468,298417,2768395,1,3931510,558716,16381,4779559,321
6876114,6033495,5573317,1640425,6279936,1083103,1433886,774269,917358,137569743,321649,2987237,4,4190686,599772,11846,5165154,6
7156180,6266208,5783341,1742434,6671600,1149956,1528994,816953,969815,143813863,338679,3146508,2,4380886,630039,16108,5458097,246
7171723,6279179,5795120,1756759,6723094,1156677,1538494,819082,974641,144149225,339491,3158456,2,4396045,631855,16504,5478080,297
6848890,6011219,5550649,1632772,6214291,1069514,1418064,764278,905449,136214748,317667,2951356,0,4147279,592808,14590,5105758,161
6858819,6018695,5557629,1632610,6223585,1069907,1420628,765818,907710,135997439,318458,2957604,1,4155679,593850,14282,5115838,133
6858322,6022130,5560835,1633817,6232343,1072288,1424778,767523,908931,136440964,319069,2961555,2,4160446,594848,15458,5123904,254
7101931,6217307,5740505,1725091,6611166,1140694,1509432,809061,961223,143038097,335287,3119905,0,4350148,625016,12394,5405873,44
7091250,6212050,5733385,1717175,6562489,1129629,1502004,803551,953606,141792222,333261,3096798,0,4323211,620683,16555,5370600,300
6969682,6113006,5645593,1678578,6425175,1109305,1469893,788209,934574,140293959,327047,3043025,0,4256545,609889,13880,5269934,172
6908946,6058920,5597285,1654237,6322535,1089642,1444043,777609,921192,138480092,323005,3002259,0,4206730,602226,11661,5192421,5
7072807,6195463,5721252,1709951,6563643,1131919,1499375,806521,956861,142265330,334511,3107885,0,4334218,622699,12881,5379828,55
7156443,6261727,5780253,1746808,6681637,1152218,1526752,815745,969513,144137805,338074,3145883,4,4379512,629567,13372,5455705,86
7071897,6195725,5720580,1716419,6573970,1132488,1505122,805063,955899,142186953,333974,3104079,1,4329778,621574,13897,5378719,131
6845302,6006215,5548627,1619897,6196677,1067370,1409477,764507,904899,136208121,317617,2952880,1,4150531,593455,12134,5102390,87
7077498,6201719,5721902,1722892,6557600,1128051,1499822,797682,948738,141500805,330833,3080758,7,4304392,617003,18720,5347513,436
6708177,5892768,5442778,1577297,5988670,1029860,1366011,740531,875734,132348920,308343,2860647,14,4039300,575821,12744,4942224,21
6791787,5966416,5509002,1608532,6114890,1054684,1395307,753405,891821,134870883,313212,2912395,0,4099543,585391,16211,5036962,295
6572049,5784494,5342568,1519593,5752377,986529,1307759,713950,842302,128199656,297704,2761609,0,3920980,557116,16271,4763585,325
6849315,6008489,5550006,1629257,6217677,1069226,1416095,764828,906788,136047307,317785,2954944,1,4154614,593901,12247,5106893,49
6846463,6006372,5548646,1630521,6227053,1070949,1418380,765563,907318,136373415,318096,2956999,0,4156789,594024,11683,5111784,15
6980685,6118969,5650528,1688032,6444380,1109702,1474421,789215,936595,140009477,327597,3045305,0,4259890,610351,12908,5273901,60
6905281,6056797,5595028,1651955,6316349,1088783,1442596,777347,920332,138369263,322899,3000323,1,4204087,601769,12018,5190438,27
6896171,6048921,5585881,1644802,6284646,1082525,1435824,774156,917294,137422226,321570,2986024,1,4190677,599802,13081,5168052,55
7010700,6144578,5672389,1693610,6468049,1114640,1475681,791380,939949,140386185,328223,3054296,1,4273516,612612,15154,5290877,203
7078030,6200260,5727184,1715762,6603236,1137794,1507154,809508,961106,142945392,335899,3121125,0,4349755,624365,11305,5403877,7
6913837,6065392,5601429,1647577,6298446,1082339,1436912,775335,918185,137516734,322195,2991642,1,4196017,600490,14545,5175441,223
6833563,5997998,5540443,1625573,6208925,1070907,1415169,764842,906178,136476724,317888,2954804,0,4150195,593253,12268,5108253,49
6846030,6011316,5552847,1627051,6225380,1071909,1424950,768953,909803,136614538,319727,2965371,0,4164070,595519,13354,5127997,111
6663379,5858330,5411818,1562184,5947128,1025007,1354648,734608,869788,131927619,305693,2843906,0,4018462,572467,13398,4909843,110
6917035,6066528,5601395,1649891,6305333,1083808,1436929,776550,920267,137402850,322588,2992979,3,4200676,601451,14064,5178392,126
6966893,6106997,5640506,1677955,6426675,1109356,1467713,787879,935053,140214818,326878,3041650,7,4256527,609813,11746,5267045,14
7061743,6190403,5716428,1710515,6559503,1125932,1500409,803796,953547,141498313,333841,3096985,0,4322401,619944,15605,5363955,249
6867857,6026301,5564566,1644556,6265888,1084587,1433743,770263,913710,137729725,319657,2977130,1,4176826,597758,12967,5152560,55
6871695,6030328,5567448,1639248,6239735,1073972,1423279,765362,907474,136632695,317971,2958438,3,4156153,594049,15846,5121316,277
6859977,6019401,5559355,1639661,6253972,1076221,1428984,769238,911743,136789820,319667,2969541,2,4169923,596291,12627,5135918,30
6875295,6033808,5574351,1642577,6296305,1081933,1436087,775306,919021,137213521,322399,2990071,1,4195582,599979,11916,5168385,12
6657770,5854824,5406948,1549507,5887916,1010264,1343810,730785,863429,130316572,304573,2822863,0,3995107,568959,15325,4874285,231
7047971,6174562,5701096,1707319,6530632,1124620,1493361,800215,949496,141486586,332000,3083373,0,4306309,617917,13451,5343454,90
6708522,5894816,5446266,1575851,6011845,1036021,1368684,743569,879525,133120321,309349,2873364,0,4054993,578287,12206,4962411,40
6726149,5912934,5461054,1580649,6019168,1038471,1375263,745540,880622,133597696,310265,2880013,2,4059112,579114,14843,4978415,185
6849305,6011066,5551615,1634316,6227246,1071562,1422613,765523,906972,136479555,318256,2957480,0,4153240,593504,13379,5115776,106
7110683,6227035,5744923,1731361,6587482,1133327,1510352,804506,955347,142005861,333649,3099445,5,4326799,621092,17306,5381329,297
6932962,6081785,5617430,1658283,6354254,1093273,1451572,782692,927080,138454600,325092,3017182,2,4226713,605502,13623,5219210,132
6947468,6094313,5625537,1671905,6362393,1093946,1456139,779594,924385,138465592,323786,3008239,0,4216567,603560,16792,5211790,284
7048752,6177297,5704717,1705939,6541616,1126669,1495249,801009,950135,141810347,332125,3087763,3,4313911,618851,14556,5350034,192
7067239,6187346,5712862,1716757,6559056,1126660,1496910,801291,952048,141342538,332410,3089405,0,4316569,619214,12813,5352169,41
7003188,6140335,5673285,1687411,6493850,1116193,1483014,798128,946198,140718746,331517,3075144,1,4297831,615978,12135,5320440,40
7083456,6205542,5729811,1717059,6590204,1135757,1507404,808022,959093,142528373,335213,3113468,3,4341742,623422,13764,5395543,106
6958400,6102000,5633464,1674062,6385429,1099079,1459579,782001,927800,139070726,324704,3019764,1,4228903,605390,14935,5231451,226
6944757,6090631,5624869,1666934,6369646,1096953,1453504,781515,926372,139014390,324495,3017142,1,4226134,604983,13976,5222552,178
6781072,5956463,5499935,1607263,6112672,1051876,1397579,753015,891727,134441297,313126,2909225,1,4097935,585055,15320,5032947,188
6991157,6128758,5660752,1692076,6477160,1113099,1482828,792665,941070,140257884,329059,3058232,0,4278451,612848,13005,5294903,78
7047414,6173402,5699394,1701857,6509858,1121873,1485961,798110,947731,141066188,331085,3078495,0,4301023,617247,14080,5332193,124
7126392,6238810,5760532,1733455,6657089,1144427,1523455,813932,967540,143050706,337489,3136261,1,4373674,628275,13350,5436548,87
6837505,5998582,5538887,1627347,6192869,1067830,1414908,760863,902070,136030476,316175,2940849,2,4136170,590717,12712,5092526,51
6992902,6125993,5656527,1687092,6447937,1109713,1470318,788937,937449,139816468,327320,3045965,0,4263736,611043,12425,5274122,18
6859284,6019443,5561102,1633133,6242137,1075868,1422851,769085,909878,137269189,319485,2968535,0,4167964,596047,12469,5132227,75
6943947,6091877,5623513,1669628,6365218,1096839,1457121,780973,926233,138918111,324439,3013930,0,4221040,604301,15564,5222330,217
6950323,6096218,5630927,1671502,6405980,1104421,1466496,787433,933604,139691796,326903,3037303,3,4251139,609023,12715,5257322,57
7133778,6245423,5767687,1739587,6681869,1151644,1526118,816450,970068,144204353,338396,3148502,0,4383649,629788,12385,5454814,74
6841190,6004440,5546513,1621558,6200423,1067145,1414331,764740,905392,136111540,317901,2953287,0,4150894,593201,12877,5105082,109
7013765,6146147,5675194,1702060,6496798,1120780,1486178,794743,944211,141073867,329637,3068484,0,4287271,614938,13030,5312905,69
6991602,6126851,5658374,1687427,6453671,1112212,1473837,790580,938369,140443489,327999,3051665,5,4269163,611779,12300,5283542,36
6804360,5973429,5517966,1607461,6139033,1058316,1398877,757121,896113,135340243,314593,2926255,1,4118806,588265,13090,5058900,130
6706523,5893486,5445280,1575475,6010487,1034432,1371644,743798,879589,132873348,309541,2874226,0,4056544,578305,12156,4962698,31
6985491,6123196,5655575,1689027,6463092,1112964,1477438,791039,938757,140462945,328267,3053164,2,4269991,611814,12443,5287077,56
6980165,6122490,5650403,1674521,6387914,1095913,1460029,783798,929587,138426848,325696,3021856,0,4233451,606249,17981,5236051,394
6898498,6050504,5586951,1642763,6271274,1080255,1430838,772008,914912,137146800,320598,2980536,2,4184020,598841,14069,5156758,141
7073500,6194963,5721459,1721810,6600398,1136752,1505304,806575,958915,142486215,334581,3113029,5,4339873,623043,12196,5387652,21
6745086,5925063,5473758,1583318,6051772,1047759,1378186,749987,887286,134389602,311608,2900026,0,4085413,583586,12392,5007380,46
6712625,5899106,5450496,1575664,6010240,1034875,1368752,744131,879828,133024744,309645,2876009,3,4056736,578745,12939,4963123,95
6989387,6128270,5656926,1685624,6429759,1107018,1469562,787558,934566,139686835,326776,3037909,3,4253152,609580,16125,5264118,256
6856273,6020531,5559336,1632169,6228576,1072441,1425075,767850,909060,136565600,319206,2963279,1,4161247,595083,15617,5127453,214
7015353,6145818,5673921,1693596,6465405,1116191,1474392,791923,940219,140718815,328231,3056204,1,4275457,613399,13817,5292917,108
6949661,6094764,5628568,1670315,6398745,1102181,1461688,784658,931342,139347695,325794,3029164,5,4241821,607228,12989,5245490,103
7102294,6219647,5743035,1733751,6645473,1146690,1519659,810608,963905,143569608,335942,3128413,6,4359577,625989,13119,5423364,85
7119809,6232722,5755456,1741047,6669670,1146015,1525398,814093,967784,143250894,337522,3136690,1,4371862,628080,12527,5434546,27
7004980,6140152,5666710,1690478,6439143,1108740,1473003,787415,934747,139878088,326703,3039525,0,4254745,609580,16394,5270850,290
7059318,6183561,5710908,1715068,6575842,1135614,1502423,804328,955594,142645721,333363,3104416,3,4330462,621683,12030,5376399,32
7118320,6232891,5754756,1738781,6660744,1149889,1526674,813823,967216,143950196,337291,3138703,3,4370143,627946,12882,5441986,56
7018413,6150844,5679185,1693726,6474666,1113053,1479926,793425,941250,140280825,329438,3060130,8,4277722,613219,14532,5300430,173
7173490,6278915,5796939,1762922,6757215,1164991,1547716,822911,979124,145316541,340867,3173347,5,4414438,634696,13617,5503639,102
7095874,6215450,5736845,1724136,6586760,1133470,1507093,804805,955999,142236258,333887,3104440,0,4330639,621532,15749,5382360,254
6853347,6014119,5554172,1627019,6217411,1074934,1416715,766162,908207,136938786,318135,2962355,3,4159225,594993,13357,5122062,107
7080429,6202093,5726334,1713181,6575232,1131239,1501559,805720,956897,141906543,334147,3104302,4,4334440,622405,14120,5378365,152
6923280,6073664,5609073,1653646,6328354,1087790,1444171,779248,922776,137959693,323812,3002695,0,4211212,602672,13971,5196429,161
6864833,6026854,5560892,1635072,6199421,1065499,1416713,760060,901371,135476214,315864,2936919,2,4132579,590352,19383,5089045,486
7260963,6351233,5858020,1797024,6842993,1182007,1570931,830141,988655,146802746,343635,3201689,1,4446118,639923,18000,5567443,302
7030135,6161728,5682395,1702006,6445416,1110462,1474177,784929,933268,139702162,325510,3033607,3,4246843,608587,20867,5266882,528
6860673,6019339,5559971,1635377,6245588,1070921,1423040,767698,909738,136125546,319184,2963139,0,4164502,595055,12827,5122560,83
6881322,6037546,5576481,1647659,6291335,1080704,1437311,773425,917317,137031754,321550,2985368,2,4188802,599162,12769,5161470,41
6866358,6022168,5561925,1634825,6237757,1075641,1420959,766913,909148,136886625,318485,2964716,0,4162879,595348,12359,5127075,53
7105459,6224979,5748622,1737447,6664687,1148309,1524775,813470,966720,143806212,337158,3137072,6,4369870,627668,13810,5435137,143
6728270,5911633,5457273,1578240,5986194,1029550,1363886,739120,874555,132304076,307643,2857832,0,4035271,575285,16217,4942068,281
6859651,6019562,5560187,1632986,6239093,1075026,1425863,768379,910353,136874528,319239,2968027,0,4167769,595982,12678,5132187,93
6893440,6047631,5584912,1649821,6290899,1083483,1437343,772570,915402,137642985,320822,2983414,0,4186606,598883,14154,5163547,144
7104719,6221451,5744318,1718470,6595073,1134846,1503304,809481,960439,142398538,335707,3116475,4,4347475,624724,13836,5397678,132
6807969,5977727,5523031,1615785,6175980,1060989,1409604,761144,901308,135459703,316590,2938905,0,4134328,590385,12220,5077828,76
6761939,5936205,5483693,1597965,6081699,1049589,1386388,749767,887425,134614495,311667,2900757,11,4084951,583072,11528,5013601,9
6866471,6029499,5563420,1629418,6187055,1068416,1417332,762669,902671,136219322,316867,2945120,0,4137595,591902,18968,5103687,435
6801948,5976254,5518339,1618270,6156880,1058682,1407878,757001,896976,134967187,314786,2925104,0,4117294,587751,16756,5059541,309
7006080,6140871,5668922,1689027,6450265,1111509,1472464,789828,937770,140180290,327718,3049533,1,4265656,611458,15236,5282244,226
7071441,6197117,5720304,1717873,6563081,1127557,1503027,801205,951571,141584511,332530,3090150,4,4314865,618657,16686,5359021,320
7074457,6196846,5721736,1723121,6586925,1133011,1508281,805765,956697,142217354,334343,3104804,0,4332496,621742,13335,5380012,61
6982789,6123011,5656099,1682778,6465488,1114093,1478070,794512,942179,140680404,329903,3063073,4,4280722,613555,11697,5301676,6
6912792,6062757,5598221,1655486,6314204,1087720,1441135,774930,919101,137971751,321709,2993328,0,4199317,600939,14249,5179923,139
6857732,6016175,5556428,1631111,6223392,1071091,1417468,766177,908116,136296643,318394,2959706,3,4157710,594548,12895,5116069,71
7045414,6173324,5700817,1708933,6538798,1125159,1497405,801290,950435,141539910,332575,3088103,2,4311001,618399,13107,5349704,73
6918314,6067223,5604505,1655037,6344744,1094013,1446227,779789,924654,138633064,323662,3010575,1,4219933,604130,11880,5208466,34
6604786,5808474,5368489,1533412,5856444,1008137,1329155,726371,858790,130243875,302406,2811327,1,3982285,566758,11714,4845295,24
7052472,6176643,5698868,1713100,6513390,1124743,1488341,793900,944158,141257763,329149,3067641,5,4285957,614578,15867,5323611,208
7000230,6132991,5663380,1692172,6456938,1111268,1473593,790043,937262,140289665,327970,3049273,1,4263154,610794,12306,5281488,48
6932155,6082895,5615158,1663493,6340978,1093382,1450802,778634,923405,138468024,323338,3006210,2,4212121,603124,16714,5205847,284
7132524,6246832,5767265,1741483,6673034,1148477,1527299,815362,968448,143713676,338090,3141268,5,4375210,628691,15114,5445702,191
7000291,6136361,5667371,1686454,6477276,1116320,1480892,795788,944364,140715515,330345,3068228,0,4287523,614770,11782,5311884,23
6933814,6079491,5614057,1663441,6349534,1091753,1450854,779612,924789,138202367,323857,3008685,4,4217290,603779,12993,5206946,73
6852273,6019168,5554568,1622022,6157386,1058532,1408271,758895,897498,135087611,315515,2928725,3,4121362,589026,20685,5072451,567
```

---

## Appendix E.2: Independent 8,192-Window x 8-Claw `F8` Entry Sums (`8,300,001..8,308,192`)

Exact generator specification (`8` evenly spaced claw indices `[0, 112, 224, 336, 448, 560, 672, 784]` per window under frozen `WMAX_CAP`):
```python
CLAW_IDXS = [112 * j for j in range(8)]
for sd in range(8300001, 8308193):
    # Run Attack(win=WIN, oracle=_o(sd), screen=1, wmax=WMAX_CAP, dm=Mach())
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

## Appendix E.3: Standalone Reproducible Ledger Aggregator

Run `python3 agg_v16.py proof.md` to verify all four attached block SHA-256 digests and recompute all 28 Bonferroni bounds and every integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes all 28 Bonferroni bounds and every ledger integer from proof.md!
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

ln2a = D(5600).ln()
WMAX = [8200000, 7200000, 6600000, 2200000, 8400000, 1500000, 1950000, 1050000, 1250000, 172000000, 450000, 3900000, 2000, 5300000, 800000, 60000, 6800000, 3000]
CAPS = [74, 61, 48, 154, 32, 63, 125, 314, 1163, 256, 1274, 511, 1021, 768, 1526, 6144, 1532, 67133]

# 1. Held-out 1,024 windows directly under WMAX_CAP -> Clopper-Pearson R_LB + 18 Maurer-Pontil EB MU
h_raw = block("holdout-1024-18c", "6e8c54011dc3013027d121ea43ffad0143cb0daca366a93db22b572db0e82ff0")
h_rows = [[int(x) for x in tok.split(",")] for tok in h_raw.split()]
assert len(h_rows) == 1024 and all(len(r) == 18 for r in h_rows)
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(18))
R_lb = (((D(1) / D(2800)) ** (D(1) / D(1024))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU = []
for k in range(18):
    xs = [D(r[k]) for r in h_rows]
    mc = sum(xs) / D(1024); vc = sum((x - mc)**2 for x in xs) / D(1023)
    eb = mc + (D(2) * vc * ln2a / D(1024)).sqrt() + D(7) * D(WMAX[k]) * ln2a / (D(3) * D(1023))
    MU.append(int(eb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99227862" and MU == [7135747, 6255986, 5775709, 1722436, 6582611, 1134731, 1504597, 807626, 958278, 142990558, 335523, 3113580, 42, 4354794, 624722, 15184, 5392419, 200]

# 2. Independent 8,192 windows x 8 claws = 65,536 claws -> Maurer-Pontil EB EN_LB (deterministic range [0, 102942520])
M_EN = 102942520
e_raw = block("en-8192x8", "b420e6bd9bc9ee9aee2605f5f022e52fcfc4bca97999d74e513e35118e03ee4a")
e_vals = [int(tok) for tok in e_raw.split()]
assert len(e_vals) == 8192
we = [D(v) / D(8) for v in e_vals]
assert all(D(0) <= x <= D(M_EN) for x in we)
me = sum(we) / D(8192); ve = sum((x - me)**2 for x in we) / D(8191)
EN_LB = ((me - (D(2) * ve * ln2a / D(8192)).sqrt() - D(7) * D(M_EN) * ln2a / (D(3) * D(8191))) * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
assert str(EN_LB) == "4004525.53"

# 3. 6,144-w (6 FIBs x 1,024 w) exact entry-level equal-G panel -> 6 Student-t UCBs
q_raw = block("equal-g-6fib", "6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 6 and all(int(r[5]) == 1024 for r in q_rows)
def cp_ucb_bonf28(k, n):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        tail = (1.0 - mid) ** n if k == 0 else ibeta(n - k, k + 1, 1.0 - mid)
        if tail > 1.0 / 2800.0: lo = mid
        else: hi = mid
    return D(str(hi))

t1023 = tq_bonf28(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.024906"

# 4. 112-run entry-weighted 4-carrier disjoint SMC tail -> Student-t LCB (df=111) + Clopper-Pearson EPS_KEY
m_raw = block("mate-112-v16", "a6ecb0797cb2407ecca9df8ab8da09d24f54882b6683738e3c013992d8489a63")
m_rows = [ln.split() for ln in m_raw.strip().splitlines() if ln.strip()]
assert len(m_rows) == 112
tot_xc = sum(int(r[13]) for r in m_rows)
tot_xa20 = sum(int(r[16]) for r in m_rows)
lo, hi = 0.0, 1.0
for _ in range(100):
    mid = 0.5 * (lo + hi)
    tail = (1.0 - mid) ** tot_xc if tot_xa20 == 0 else ibeta(tot_xc - tot_xa20, tot_xa20 + 1, 1.0 - mid)
    if tail > 1.0 / 2800.0: lo = mid
    else: hi = mid
eps_key_cp = D(str(hi))
assert eps_key_cp < D(2) ** -11
p_c01 = [D(2) ** D(r[4]) for r in m_rows]
mt_d = sum(p_c01) / D(112); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(111)
lcb_t = mt_d - tq_bonf28(111) * (vt_d / D(112)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.554460"

# 5. Exact entry-level second-order overlap DIV (EPS_KEY=2^-11) and 18-budget Hoeffding ledger (dk=2^-45)
r_eq_num = int(R_EQ_UB * D(10**6))
r_lb_num = int(R_lb * D(10**8))
DIV_F = (F(881664, 2**33) + F(r_eq_num, 2 * 10**6) + F(895 * M_EN, 2**43)) / F(r_lb_num, 10**8)
assert (DIV_F.numerator, DIV_F.denominator) == (9891314733474425, 426180422142001152)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -45
lam = (-(D("0.608") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(896) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.392")
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(18)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(18)]
DRV_OPS = (BW + 1) * 240 + 150000
K4_SETUP_PRICED = 40000000
OFFLINE_AUX = 4096 * (2**80) + (2**51)
H_TOTAL = B_glob[17] + (2**81)
B_gates = sum(CAPS[k] * B_glob[k] for k in range(17)) + 6375 * (DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * (2**81)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim), str(preproc_log2)) == (
    17047379589247431422415,
    [121645787766061704731769484622, 106648168050730171594012056976, 98460703723435808799463537122, 29363020311319360758211609569, 112216268409686862228928978148, 19344190089459762538601672612, 25649436188848383639048602176, 13767906988686950853208630863, 16336128818669379616286732410, 2437614319992988282166310348549, 5719787942155096563106931220, 53078380143499949654557416542, 715989943779639364025800, 74237826353709984071097887116, 10649873072166332750787691496, 258847411714070416046480450, 91926613600776285533994528738, 3409475919396357150909555],
    4091371101419383541529840,
    5827327558625615500321907,
    962206276142226981053585055541767,
    "93.717833985959",
    "88.795397592366",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, preproc_log2={preproc_log2}, BW={BW}, B_gates={B_gates}")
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
