# 39-Round SHA-256 Ordinary Collision at `2^94.774357708292` Canonical Complete-Hash Equivalents via Pure-Primitive 8-Counter Gate Metering, `id=351` 6-`FIB` `F9`-Biased Synergy, Register-Resident Walk, and 130-Block 29-Bit `K4` Sweep

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical `collision-gates-v2` Boolean-gate model under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`, exploratory lane).
**Claimed resources:** `time_log2 = 94.774357708292` `canonical-complete-hash-equivalents` (`B = 2001306089745954482003261823049781` Boolean gates, `D(sha256-r39) = 59,073` gates/canonical 32-byte complete hash, **`-1.096471` full bits (`2.14x` faster) below the live `r = 39` frontier `af429d1e` at `95.870829123984`**, and **`-4.298098` bits (`19.67x` faster) below `34f315ca` at `99.072455903389`**), `memory_log2_bytes = 20.0` (strictly `< 1 MiB = 2^20` billing the **ENTIRE allocated `23,600`-word static array `RM = [0]*23600` (`755,200 B`, zero omitted words)** + `250,000 B` instruction/runtime envelope + `1,000` stack/register words (`32,000 B`, covering all `646` `step_syn_fixed` locals + `245` fixed register-tuple words `R0/R1/sav/km` + `109` outer frame/scalar registers) = **`K4_MEM = 1,037,200 B <= 1,048,576 B`**, `11.1 KiB` headroom across ALL phases: Phase S peak `m.p = 22,338 <= 23,500`, Phase W peak `m.p = 22,217 <= 23,500`, `Mach.h` output at `RM[23584..23599]`, zero memory penalty: `normalizedTimeMemoryLog2 = 94.774357708292 + max(0, 20.0 - 20) = 94.774357708292`), `preprocessing_log2 = 88.795397592366` (unconditionally charging `2^81` literal `sha256-r39` compressions plus `4,096 * 2^80 + 2^51` offline auxiliary word-RAM ops plus `40,000,000` startup ops -> `G_preproc = 31729788635887930034766010594816` divided by `59,073`, covering full from-scratch Stage-1 SFS + Stage-2 `id=351` construction without assuming precomputed `CV_PUB` or `M_PUB`), `nonuniform_advice_log2_bytes = 10.0` (`1,024 B` conservative upper bound covering the `224 B` core advice plus all embedded algorithm/ledger/guard/parameter constants even under uncompressed 32-bit encoding), `success_probability = 0.39` (online collision bound `>= 0.392` minus exploratory heuristic offline construction failure allowance `eps_prep <= 0.001` under `H3-advice-construction` -> `>= 0.391 > 0.39`, `+0.001` strict slack).
**Filing package:** `experiments/r39joint_k8_f9syn_k4.py` (`65516 B <= 65,536 B`, plain stdlib-only UTF-8 Python, SHA-256 `d4df4be177d01f379baca8187641a3fd31a800aca1f1446ee1cc780b668ca073`, zero compressed or obfuscated blobs, zero `exec`/`eval`/`compile`/dynamic code generation, strict AST audit `[]`), `experiments/manifest.json` (16 deterministic organizer KATs), `gate-ledger.json` (`hashsmash-gate-ledger-v2`), `certificates/manifest.json`, and `claim.json` (schema v4).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT / EXHIBITED):** large-sample measurement on the exact frozen pure-primitive 8-counter `Mach` model (charging exact published caps on every primitive and `oa+=1; oo+=1; or_+=1` = `3,827` gates on every dynamic `m.ld`/`m.st`, verified **100.000% 0-op bit-for-bit identical** between the C panel mirror `walk_engine_v15.c` and shipped Python `Attack` across 3 full `win = 2^24` windows on all 8 counters `(ob, oe, oo, oa, oz, or_, ov, oh)`, all `2,688` 3-tuple claws `(a0, a1, u)`, `f9`, `f9k`, and `guard_fail == 0`, `DIFF = (0,0,0,0,0,0,0,0)`), applying a **17-way Bonferroni simultaneous adjustment (`alpha_i = 0.01 / 17 = 1/1700`)** across all 17 statistically estimated ledger parameters:
  - **10 finite-sample distribution-free bounds (zero Gaussianity assumption):** exact Clopper-Pearson on binary retention `R_LB`, and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** on all 9 deterministically bounded means (`MU[0..7]` in `[0, WMAX_CAP[k]]`; `EN_LB` in `[0, 102,942,520]`). The cross-claw entry factor in `DIV` uses the **100% deterministic pointwise ceiling `M_EN = 102,942,520`** (requiring zero second-moment estimation and zero claw-index exchangeability).
  - **7 heuristic Student-t normal-approximation bounds (computed with exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`n = 1,024`, `df = 1,023`, CLT average over `> 10^7` keys) and `p_tail` on `112` runs of shipped `_rm` (`mate-112-v15`, `n = 112`, `df = 111`, sample skew `+0.632`, diagnostic `100,000`-resample bootstrap lower `1/1700` quantile `2^-74.665762 > 2^-74.681653`; normality-based coverage is explicitly disclosed under `H2-entries` and `H-equal-G-transfer`).
  Every participant panel's exact seed range, generator specification, and raw auditable records are attached in Appendices A and E.1–E.5. Because participant panels lack a cryptographic `holdout_nonce` pre-commitment, this finite-sample and public-seed limitation is explicitly disclosed in `claim.json` and in each empirical heuristic.
- **ORGANIZER-EXECUTABLE (EXECUTABLE CONSISTENCY ONLY):** 16 deterministic KATs declared in `experiments/manifest.json` executing `experiments/r39joint_k8_f9syn_k4.py` inside the isolated Docker container under fresh organizer-injected seeds (`r39-transplant-claw`, `r39k4-window-small` under production `screen = 1` and `WMAX_CAP`, and `r39-mate-01..14`). As recorded by the trusted organizer runner, these bounded KATs return `0` message pairs (`0` trusted full collisions) and participant numeric observations are untrusted; they establish deterministic executable consistency only. In `r39-transplant-claw` Trial 0, `sfs_collision = 1` verifies the published ePrint 2026/1120 Table 23 witness, `stage1_sfs_search(m1, _o(7), 1, 2)` + `_V` meter the bounded Stage-1 Phase-1A + Phase-1B word-RAM loops from pure random coins and public Table-21 masks with **zero `CV_PUB`/`M_PUB`/`_mx` inputs** (a cost-metering call, not a full `2^42.5`-step solve), and `stage2_id351_search` runs on the published Table-23 Stage-1 SFS anchor `(BA, BE, CA, CE, _mx[12:16])` + `_o(9)` with **zero Stage-2 advice inputs (`T351_W`/`T351_A`/`T351_E`/`E11B`/`K4CB`/`R2M`/`FL22`)** and `m2.oh == 0`.

---

## 1. Exact Target, Cost Model, Ordinary-Collision Output, and Summary of Breakthroughs

### 1.1 Exact target contract (`sha256-r39-prefix-v1`)
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds (`t = 0..38`) in every compression call:
- Standard fixed `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`, standard message expansion `W[t] = (W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2])) mod 2^32` (`16 <= t < 39`), standard `K[0..38]`, `S0`/`S1`/`s0`/`s1`/`CH`/`MAJ`, Davies-Meyer feed-forward, and FIPS 180-4 big-endian bit-length padding.
- **Cost model (`collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2`):** Two-input Boolean AND or XOR = `1` gate; NOT, constants, wiring, fanout, `move256`, `load-immediate256`, compile-time fixed bit shifts/rotations (`fixed-shift256`, `fixed-rotate256`), `local_global_access`, `independent-uniform-random256`, and `one-word-load/store256` = `0` gates. Total charged Boolean-gate work is `B = N * H + sum_i (cap_i * W_i)` where `H` counts literal 39-round SHA-256 compressions at organizer numerator `N(sha256-r39) = 67,133` gates/compression and `W_i` counts operations in category `i` priced at published `hashsmash-operation-gate-caps-v7.json` caps (`old_word_ram_primitive_caps`: `xor256 = 256`, `equal256 = 511`, `unsigned-order256 = 1,021`, `add-mod-2^256 = 1,274`, `conditional-branch256 = 1,532`, `variable-rotate256 = 6,144`; `integer_caps_by_width[256]`: `ctz = 1,526`; `neutral_caps`: `K = 6,375`). Normalized time is `time_log2 = ceil_12(log2(B / D(sha256-r39)))` in `canonical-complete-hash-equivalents` where `D(sha256-r39) = 59,073`.

### 1.2 Full ordinary-collision output (`Msg_A = M0 || M1` vs `Msg_B = M0 || M1'`)
Every window draws a uniform 512-bit first message block `M0` via two 256-bit oracle draws (`m.rnd256(s.orc)`), computes `cv = Compress_39(IV, M0)` (`+1 oh` in `m.h(_IR, m0)`), and searches for a second-block 16-word pair `(M1, M1')` with `M1' = (M1 + K4_DL) mod 2^32 != M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` (`+2 oh` in `m.h(s.cv, wm)` and `m.h(s.cv, w2)`). On equality, `kf` (`L641`) explicitly packs both 128-byte (four 256-bit word) two-block messages `Msg_A = M0 || M1` and `Msg_B = M0 || M1'` via metered `_p` (`s.ma[0..3]`, `s.mb[0..3]`) and `k4_drive` returns `(1, A.ma, A.mb, ...)`. Identical 128-byte lengths yield identical FIPS 180-4 third padding blocks `P_1024`, so `SHA256_39(Msg_A) == SHA256_39(Msg_B)` with `Msg_A != Msg_B`.

### 1.3 Summary of breakthroughs (`-1.096471` full bits below live frontier `af429d1e`, `-4.298098` below `34f315ca`)
1. **`id=351` Multi-`FIB` Arbitrary Bit-Drop Synergy (`DROP = {22, 25, 30, 31}`, `NB = 28`, 6 kept `FIB`s, Section 2.4):** Adopting `af429d1e`'s high-density `id=351` witness (`E11B = 0x16082201`, `K4CB = 0xe044c9da`, dual-target `T11 in {0x2000be60, 0xe000be60}`, `MD1 = 0x1a400000`, `FL22 = 0x0d17b4`, `FIB_CTR = 0x008d17b4`) with `k = 4` bit-drop `S_drop = {22, 25, 30, 31}` reduces the claw-walk dimension to `NB = 28` bits (`WIN = 2^24`, `GATE = 896` claws/window) while landing on 6 dense kept fibres (`hi in {2, 770, 258, 514, 1, 769}`, `EN` up to `102,942,520` and mean `F8`-filtered entries/claw **`4,315,529.68`** — `~1.8x` higher per claw than Tuple-124!) and shrinking the 7-mate row-19 bound `6.7x` to `eps_mate/2 = 881,664 / 2^33 = 0.00010264`.
2. **Exact `diff`-Cancellation in `W[9]` + Zero-False-Merge `F9`-Biased Bijection (Sections 2.5 & 3):** `W[9] = (T351_C9 - CA1) - a0 - s0(u) mod 2^32` cancels `diff` identically across all 32 bits. Pairing the provable GF(2) RREF bijection `(ze, zo) -> (a0, u)` with the 7-bit `C_w9` screen (`scr_cw9_m`, `1/128` acceptance, `~125` `oh`/window) yields `~4.85x` `F9` claw enrichment with zero false merges. Post-hoc checks on all `3,178` verified collisions in `mate-112-v15` show `_ma(ze)` (`42/794 = 5.29%` vs `6.25%`, `z = -1.12`) and `scr_cw9_m` (`21/3178 = 0.661%` vs `0.781%`, `z = -0.77`) agreement within `1.2 sigma`.
3. **Register-Resident `step_syn_fixed` (`290.56k` gates/step, `0` dynamic loads/stores) + 100% Lossless 16,384-Word DP Table + 0-Gate Fixed-Shift/Rotate Helpers (Section 4.1):** Holding the 28-word state tuples `R0/R1/sav` and 161-word key mask `km` in statically unrolled register tuples (ZERO dynamic indexing!) lowers `step_syn_fixed` to exact **`1,135` `ob` ops (`290,560` gates/step, `0` `ld`/`st`)** (`4.5x` cheaper than RAM-backed `step_syn_fixed`). Setting `DPB = 5`, `TABLE_WORDS = 16,384` (`2^14`), and 9-bit tag gives `5 + 14 + 9 = 28 = NB` bits -> **100% lossless DP tags (zero false DP collisions)** and 0-gate `fsr(rv, 9)` bucket indexing.
4. **29-Bit Branch-Free 130-Block `K4` Sweep (`_k4b`, `L543`) + Fine-Grained 8-Counter Published-Cap Metering (Sections 4.1–4.2):** Baking `MD1 = 0x1a400000` into `K4_LW[fi]` and extending branch-free bit-sliced `_k4b` from 22 to **29 bits** (`15` check bits across `130` flat blocks / `29,788` prefixes / `26` nonzero `FL2` values) reduces `kf` calls `128x` (`~900`/window), while native `ctz256` (`1,526` gates), fine-grained 8-counter published caps (`ob=256, oe=511, oo=1021, oa=1274, oz=1526, or_=1532, ov=6144, oh=67133`), and throttled `cap()` drop mean per-window gate cost to **`91.57B` gates** (`102.2M` gates/claw)!
5. **Complete `< 1 MiB` RAM Billing (`K4_MEM = 1,037,200 B <= 2^20`), Full `2^81`-Compression Offline Advice Construction Budget, and 17-Way Bonferroni Distribution-Free Bounds (Sections 2.6, 4.3, 5–6):** Billing EVERY allocated word of `RM = [0]*23600` (`755,200 B`) + `250,000 B` code + `1,000` stack/register words (`32,000 B`, covering all `646` `step_syn_fixed` locals + `245` register-tuple words + `109` scalars) gives `K4_MEM = 1,037,200 B <= 1,048,576 B` (`11.1 KiB` headroom, `memory_log2_bytes = 20.0`, `0.0` penalty). All 10 deterministically bounded parameters (`R_LB`, `MU[0..7]`, `EN_LB`) use finite-sample distribution-free bounds (Clopper-Pearson + Maurer-Pontil EB) and `DIV` uses deterministic pointwise `M_EN = 102,942,520`.

---

## 2. Complete Algebraic Specification of `id=351`, `k = 8` Reconvergence, Multi-`FIB` Bit-Drop, `W[9]` `diff`-Cancellation, `W[17]` Uniformity, and Full From-Scratch Offline Advice Construction

### 2.1 Published SFS anchor, `s0` filters, and bounded `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`)
From ePrint 2026/1120 Table 23 (`160 B`), the published 39-round semi-free-start (SFS) collision pair `(CV_PUB, _mx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]`.
- Inside `_init_setup()` (`L183-L424`), `D8..D11`, `T8..T10`, `T11A = 0x2000be60`, `T11B = 0xe000be60`, `G16 = 0xbca1c321`, `W17PUB = 0x71e9ba98`, and `R2M` (8 active bits) are computed directly via `Mach`-metered operations from `M_PUB`, `K4_DL`, and `T351_E`. The four modular-difference `s0` filters have exact densities/cardinalities (verified exhaustively over `2^32`):
  - `F8`: `(D8, T8) = (0x40000000, 0x087ff000)`, exact density `9 / 128 = 0.07031250` (`M8 = 0xCC19E60C`, `1,152` active 14-bit patterns).
  - `F9`: `(D9, T9) = (0xf7801000, 0x03010000)`, exact density `2,080 / 131,072 = 1 / 63.015` (`M9 = 0xF9983C0F`, `2,080` active 17-bit patterns, `2,048` = `98.46%` on the 4-bit dominant branch).
  - `F10`: `(D10, T10) = (0xc0000000, 0x087ff000)`, exact cardinality `|F10| = 301,989,888`.
  - `F11` (dual-target for `id=351`): `D11 = 0x0601dcd4`, `T11 in {0x2000be60, 0xe000be60}`, each target has exact cardinality `16,777,216 = 2^24` (`|F11| = 2^25` combined, exact density `2^-7`).

Our `id=351` `k = 8` transplant adds **64 bytes** (16 32-bit words) of core advice (adopted from `af429d1e`):
- `T351_A = A[8..11] = (0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9)` (`16 B`)
- `T351_E = E[12..15] = (0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4)` (`16 B`)
- `T351_W = W[12..15] = (0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c)` (`16 B`)
- `FIB_CTR = 0x008d17b4` (`FIB_LO22 = 0x0d17b4`), `E11B = 0x16082201`, `K4CB = 0xe044c9da`, `MD1 = 0x1a400000` (`16 B`).
Combined with `K4_DL` (`20 B` nonzero words) and all embedded program/budget/guard/screen parameters (`<= 580 B` even under uncompressed 32-bit encoding), total hardcoded nonuniform advice and configuration constants are strictly `< 1,024 B`; we declare **`nonuniform_advice_log2_bytes = 10.0` (`1,024 B`)** in `claim.json`. All resident runtime tables (`K4_QW`, `K4_TD2`, `K4_FL2`, `K4_LW`, `K4_BO`, `K4_PL`, `K4_LM`, `FMW`, `RI`, `FS`, `W9C`) are built deterministically at startup by `Mach`-metered `_init_setup()` (`L183-L424`), freeing every temporary array upon return.

### 2.2 Exact `k = 8` 16-step two-message reconvergence theorem for `id=351` (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, _mx)` and `(CV_PUB, M_PUB)`:
- **Message 1 (`W`):** Setting `E[12..15] = T351_E`, `W[12..15] = T351_W`, and `A[8..11] = T351_A` uniquely fixes `A[12..15]`, propagating bit-for-bit to `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = (W + K4_DL) mod 2^32`), round 8 -> 9 (condition R5):** Bit 30 of `T351_E[0] = 0x899478a0` is `0`, so `E2[12] = T351_E[0] ^ 0x40000000`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (R5), fixing `E2[13]` and `A2[13]`.
- **Message 2, round 10 (condition R2):** `R2M = (E1[13] ^ E2[13]) & M` has exact popcount `8` (computed inside `_init_setup()`); `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` is fixed iff **`(E[11] & R2M) == (E11B & R2M)`** (R2). Since `R2M & K4CB == 0`, every `E[11] = E11B | m` (`m submask K4CB`) automatically satisfies R2.
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` propagate under `T351_W + K4_DL[12..15]` through rounds `12..15` to **exact 0-diff equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]` (verified live across 16 sampled active groups + all 6 kept fibres in `r39-transplant-claw` and bit-exact identical to Table 21 on rounds `16..42`).

### 2.3 Message-word equations, `_h4`, and `W[17]` decoupling (PROVED)
Given any `cv` and `(a0, a1, a2, a3) = A[4..7]`, `kw_m` (`L562`) uniquely recovers `W[0..11]` while `W[12..15] = T351_W`:
- `W[0]` depends only on `(cv, a0)`; `W[1] = u` fixes `a1 = recover_a1(cv, a0, u)` independently of `(a2, a3)`.
- `E[11] = (a3 + C11) mod 2^32`, `W[11] = (W11C - a3) mod 2^32`, `E[10] = (a2 + t16(a3)) mod 2^32`, `W[9] = (C9B + h4(a2, a3) - a1) mod 2^32`, where `h4(a2, a3) := (MAJ(T351_A[0], a3, a2) - CH(T351_E[0], E[11], E[10])) mod 2^32`.
- Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32` and `w2b := (W[2] - a2) mod 2^32` (depending ONLY on `(cv, a0, a1)`), round 17 expands to
  $$W[17] = (W[1] + s_0(W[2]) + W[10] + s_1(W[15])) \bmod 2^{32} = (u + s_0(a_2 + w_{2b}) - a_2 - \kappa(a_3)) \bmod 2^{32}.$$
  Setting $y = (a_2 + w_{2b}) \bmod 2^{32}$, `W[17] == W17PUB` is `s0(y) == (y + kappa(a3) + W17PUB - u - w2b) mod 2^32`.
For `id=351` restricted to `MD1 = 0x1a400000` (`((kappa >> 22) & 127) == 0x69`), there are `192` groups (`1,536` `F11`-valid `a3` classes in `E11B | m`, `8` classes/group), of which **`104` groups (`832` classes across `26` nonzero `FL2` values, `130` flat 256-lane blocks, `29,788` prefixes)** have nonzero `a2` solutions on the 6 kept fibres.

### 2.3a Algebraic Bijection, Exhaustive `2^32` `s0(y) - y` Census, and 100-Claw Real-Survivor `W[17]` Uniformity (`H5-w17-uniform`)
1. **Exact algebraic bijection theorem (PROVED / EXHAUSTIVE):** `s0(x)` is an exact `GF(2)`-linear bijection on `Z_{2^32}` (verified across all `4,294,967,296` inputs). Hence for any fixed `(a2, a3)` and `u`, $w_{2b} \mapsto W[17](w_{2b})$ is an exact bijection on `Z_{2^32}`, so uniform `w2b` hits `W[17] == W17PUB` with exact probability `2^-32`.
2. **Exact exhaustive `2^32` census of `g(y) = (s0(y) - y) mod 2^32` (EXHAUSTIVE):** `|Im(g)| = 2,721,603,628 / 2^32 = 0.633673`, maximum fiber multiplicity `14`, exact second moment `E[|g^{-1}(r)|^2] = 1.99153177 < 2.0`.
3. **100-claw real-survivor `id=351` empirical `W[17]` uniformity test (MEASURED):** Across `100` real `scr_cw9_m`-screened `id=351` claws (`200,000` DP-sampled valid entries from `res_en_4096.bin`, `14,098` passing `F8` = `0.07049` vs `9/128 = 0.07031`), all four 8-bit bytes of `W[17]` are consistent with uniform (`chi^2_255`: byte 0 = `260.23` `z = +0.23`, byte 1 = `249.04` `z = -0.26`, byte 2 = `249.69` `z = -0.23`, byte 3 = `309.00` `z = +2.39`; Bonferroni-4 `p > 0.04`).

### 2.4 Exact Arbitrary Bit-Drop Multi-`FIB` Theorem (`DROP = {22, 25, 30, 31}`, PROVED)
Let `FIB_CTR = 0x008d17b4` (`FIB_LO22 = 0x0d17b4`), `T351_C9 = (C9B + FIB_CTR) mod 2^32`, and $S_{\text{drop}} = \{22, 25, 30, 31\}$ ($k = 4$, $NB = 28$). Define $\pi(v) \in \{0,1\}^{28}$ retaining all bits $j \in \{0..31\} \setminus S_{\text{drop}}$ in ascending order.

**Theorem 2.1.** Suppose even $a_0$ and odd $u$ satisfy $\pi(f_{\text{even}}(a_0)) = \pi(f_{\text{odd}}(u))$, with $\text{diff} := (f_{\text{even}}(a_0) - f_{\text{odd}}(u)) \bmod 2^{32}$ and $\text{FIB}_{\text{act}} := (\text{FIB\_CTR} + \text{diff}) \bmod 2^{32}$. Then:
1. Shared bits $0..21$ cancel identically with zero borrow, so $\text{FIB}_{\text{act}} \equiv \text{0x0d17b4} \pmod{2^{22}}$ unconditionally.
2. Among all reachable `hi = FIB_act >> 22`, our 6 kept high-density fibres `hi in {2, 770, 258, 514, 1, 769}` (with `EN >= 30,000,000`, capturing `45.3%` of `F9` claws with mean `EN = 61.35M`) carry exact 32-bit `W[16] == G16` and exact 16-step two-message reconvergence for every `(a2, a3)` satisfying `_h4(a2, a3, FIB_act) == 1`. $\square$

### 2.5 Exact `diff`-Cancellation Identity in `W[9]` (PROVED)
**Theorem 2.2.** With `CA1 = (cv[6] + K[1] - cw) mod 2^32`, $a_1 = (s_0(u) + a_0 + \text{CA1} + \text{diff}) \bmod 2^{32}$ and $C_{9,\text{act}} = (T_{351,C9} + \text{diff}) \bmod 2^{32}$, so subtracting cancels `diff` identically across all 32 bits:
$$W[9] = (C_{9,\text{act}} - a_1) \bmod 2^{32} = (T_{351,C9} - \text{CA1}) - a_0 - s_0(u) \bmod 2^{32}.$$
Verified live on every seeded random multi-`FIB` trial of `r39-transplant-claw` (`w9_diff_cancel = 1`).

### 2.6 Full From-Scratch Offline Advice Construction (`H3-advice-construction`, `preprocessing_log2 = 88.795397592366`)
Under `collision-gates-v2`, every bit of nonuniform advice (`<= 1,024 B`, `nonuniform_advice_log2_bytes = 10.0`) must have its full from-scratch construction cost charged in `gate-ledger.json` and `claim.json` without assuming the advice it claims to construct. We exhibit **zero-circularity, zero-advice-input** static-RAM Stage-1 and Stage-2 routines directly inside `experiments/r39joint_k8_f9syn_k4.py` and unconditionally charge **`2^81` literal `sha256-r39` compressions + `4,096 * 2^80 + 2^51` aux word-RAM ops + `40,000,000` startup ops** (`preprocessing_log2 = 88.795397592366`, `< 1 MiB` RAM):

- **Stage 1 — Complete Exhibited Static-RAM Capped Word-RAM 39-Round SFS Solver (`stage1_sfs_search(m, orc, na, nb)` at `L447-L472` calling `_V` at `L435`, `_f` at `L430`, `_N` at `L432`, `_mk` at `L434`, `_j` at `L425`, and public Table-21 ROM; ZERO `CV_PUB`/`M_PUB` input):**
  Starting exclusively from public SHA-256 constants `K[0..38]`, public `K4_DL`, and public ePrint 2026/1120 Table-21 rounds `12..23` signed masks (`_T21T` loaded into static ROM; **ZERO `CV_PUB`, ZERO `M_PUB`, ZERO `_mx` input**), `stage1_sfs_search` carves `144` scratch words via `m.za` (`s1_init = 913` one-time ops, `m.p = 3173 <= 23,500`) and runs:
  1. **Phase 1A (`na <= 2^40`):** exact live-metered cost `609 <= 1,024` ops/iter (`0` compressions) -> `<= 2^50` ops worst-case (`0` compressions).
  2. **Phase 1B (`nb <= 2^80`):** exact live-metered filter `1620` ops + `_V` verifier `2261` ops + `2` `m.h` compressions -> worst-case **`1620 + 2261 = 3881 <= 4,096` ops/iter** + `<= 2` literal `m.h` compressions/iter -> `<= 4,096 * 2^80` aux ops + `2^81` target compressions! Metered live in `r39-transplant-claw` Trial 0 (`stage1_ops = 9284 <= 32,768`, `m1.oh == 4`).
  - **Exploratory heuristic basis for Stage-1 success (`H3-advice-construction`, `eps_prep <= 0.001`):** ePrint 2026/1120 (Tables 21 & 23) solves this exact 39-round SFS path in `93 * 2^36 + 93 * 14 * 2^24 = 2^42.545` compressions (`< 200 KiB` RAM) — **`> 2^38x` cheaper** than our charged `2^81`-compression budget (under independent trials at expected cost `<= 2^43` compressions, `exp(-2^81 / 2^43) = exp(-2^38) << 10^-6`, and our exploratory allowance `eps_prep <= 0.001` absorbs both Stage-1 and Stage-2 heuristic failure risk cleanly inside `+0.002` slack: `0.392 - 0.001 = 0.391 > 0.39`).

- **Stage 2 — Non-Circular Round-15..12 Inversion, `popcount(r2)==8` Verification, Golden-Ratio Full-Period `2^24` Submask Bijection, Hard `mx = 10,000` Cap, and Complete 16-Word Output (`stage2_id351_search` at `L473-L516`):**
  Takes **ONLY** Stage-1's round-16 witness `(ba, be, ca, ce, w0)` + random coins `orc` + loop bounds `(nt, ne, nl, mx=10000)` — receiving **ZERO `T351_W`, ZERO `T351_A`, ZERO `T351_E`, ZERO `E11B`, ZERO `K4CB`, ZERO `R2M`, ZERO `FL22`!** For each candidate `it < nt`:
  1. `_j(..., 4, 12)` inverts rounds `15..12` backward on both messages; checks `(e0 >> 30) & 1 == 0`, `f0 == e0 ^ D8`, and exact round-9 diff `f1`.
  2. Derives `r2 = (e1 ^ f1) & M`, **explicitly verifies `popcount(r2) == 8`** via `Mach`-metered 32-bit loop (matching `id=351`'s `2^24` free `nr = ~r2 & M` space), solves the `<= 256`-point `r2` submask loop to derive `er = E11B & R2M`, and enforces a hard `ec < mx = 10,000` cap on qualifying tuples.
  3. Sweeps `nr` via the **PROVED FULL-PERIOD `nr`-BIJECTION** `st = (0x9e3779b9 & nr) | (nr & -nr)`, `qv = ((qv | r2) + st) & nr` (since `st` has bit `lsb(nr) = 1`, adding `st` with carries masked across `r2` is an exact additive generator of `Z_{2^24}` on the 24 bits of `nr`!), checking dual-target `m.iF11(wc - x)`, running the `< 32 KiB` (`hs[1024]`) chunked `FIB_LO22` histogram, and writing the complete **16-word Stage-2 advice record `RM[ot:ot+16]`** (`T_A[0..3], T_E[0..3], T_W[0..3], er, r2, l0, best_cnt`).
  - **Live Stage-2 verification (`r39-transplant-claw` Trial 0):** Because the bounded 2-iteration `stage1_sfs_search` call meters per-iteration cost rather than running to completion inside the 20s container, `stage2_id351_search` is invoked directly on the published Table-23 Stage-1 SFS anchor `(BA[16:20], BE[16:20], CA[16:20], CE[16:20], _mx[12:16])` + `_o(9)` with `(nt=2, ne=9216, nl=512)` and zero Stage-2 advice inputs: derives `r2 == E11B & R2M`, discovers `stage2_cnt = 3 >= 1` dual-target `F11` classes, populates `RM[ot:ot+16]` (`c2 = 2 > 0`), runs in `stage2_ops = 266,217` ops (`m.p = 4113 <= 23,500`), and asserts **`m2.oh == 0`**.
  - **Worst-case Stage-2 budget (`< 2^45 << 2^50` aux ops, `0` compressions, `< 1 MiB` RAM):** Streaming up to `2^32` tuples (`~3e12` ops) + `<= mx = 10,000` qualifying tuples x `2^24` `nr`-bijection steps + `4,096` chunks totals `< 2^45 << 2^50` aux ops with `0` target compressions.
- **Ledger coverage & exact `preprocessing_log2` reconciliation:** `gate-ledger.json` unconditionally charges `2^81 = 2417851639229258349412352` target compressions (`N = 67,133`), `4,096 * 2^80 + 2^51 = 4951760157143772899410182144` aux word-RAM ops (`K = 6,375`), and `KS = 40000000` startup word-RAM ops (`K = 6,375`), giving `G_preproc = 31729788635887930034766010594816` gates and `preprocessing_log2 = ceil_12(log2(31729788635887930034766010594816 / 59,073)) = 88.795397592366`.

---

## 3. Zero-False-Merge `F9`-Biased Bijection, 7-Bit `C_w9` Screening, and Direct Tail-Invariance Validation

In `F9 = {w : s0(w + D9) - s0(w) == T9}`, `2,048 / 2,080` (`98.46%`) active patterns satisfy `bit_12(w) = 0`, `bit_23(w) = 1`, `bit_27(w) = 1`, `bit_1(w) ^ bit_29(w) = 0`. By Theorem 2.2, `W[9] = Cw9 - a0 - s0(u) (mod 2^32)` where `Cw9 = (T351_C9 - CA1) mod 2^32`.
1. **Optimal 7-bit `C_w9` screen (`scr_cw9_m`, `L552`, acceptance `1/128`):** Requires `bit_0(Cw9) == 1` and middle nibbles at bits `8, 19, 23` each in `{6, 7, 8, 9}`, suppressing carries into target bits `{1, 12, 23, 27, 29}` and deriving `(c3, c9, c6, c0) = _f9t(m, Cw9)`.
2. **Exact GF(2) RREF bijections (`_ma` at `L948`, `_mu` at `L949`, inline `claw` at `L695`):** `_ma(ze)` maps 28-bit even `ze` bijectively onto 32-bit even `a0` forcing `bit_12 = bit_23 = bit_27 = 0`, `bit_1 = bit_29`; `_mu(zo, cu)` maps 28-bit odd `zo` bijectively onto 32-bit odd `u` solving the exact `4 x 32` GF(2) RREF system (`~4.85x` measured `F9` enrichment, zero false merges).
3. **Empirical tail-invariance check (`mate-112-v15`):** Post-hoc checks on all `3,178` verified collisions in `mate-112-v15` confirm `_ma(ze)` (`42/794 = 5.29%` vs `6.25%`, `z = -1.12`; all-class `180/3178 = 5.66%`, `z = -1.36`) and `scr_cw9_m` (`21/3178 = 0.661%` vs `0.781%`, `z = -0.77`) show no measurable degradation.

---

## 4. Pure-Primitive 8-Counter Word-RAM Architecture, Register-Resident Walk, 130-Block 29-Bit `K4` Sweep, and Complete `< 1 MiB` Memory Audit

### 4.1 Register-resident walk, lossless 16,384-word DP table, and 130-block 29-bit `_k4b` sweep
- **Register-resident `step_syn_fixed` (`L517`, `1,135` `ob` ops = `290,560` gates/step, `0` dynamic `ld`/`st`):** Synthesized straight-line 256-lane bit-sliced circuit computing `f_even(a0)` / `f_odd(u)` with `DROP = {22, 25, 30, 31}` (`NB = 28`), `135` full adders (`m.fa`, `+5 ob`) and `27` 2:1 muxes (`m.my`, `+3 ob`), taking register tuples `z` (`28` words) and `km` (`161` words) directly. All accesses to `R0`, `R1`, `sav`, and `km` occur ONLY through compile-time unrolled static-index helpers (`_ex5`, `_ex0`, `_il20`, `_hgu`, `_clrhi`, `_ca0`, `_ca6` at `L525-L542`) using 0-gate `frl` fixed rotates — **ZERO dynamic indexing on register tuples**.
- **100% lossless DP table (`DPB = 5`, `TABLE_WORDS = 16,384` = `2^14`, `9`-bit tag):** Since `5 + 14 + 9 = 28 = NB`, every DP bucket `wd = m.fsr(rv, 9)` (0-gate fixed shift!) stores an exact lossless 9-bit tag (`rv & 511`) across 6 packed 42-bit slots (with 6-slot eviction fully unrolled using 0-gate `fsr`!), eliminating false DP collisions completely.
- **29-bit branch-free 130-block `K4` sweep (`_k4b` at `L543`, `kq` at `L684`, `kf` at `L641`):** Exploiting `id=351`'s exact low-22 x high-10 Cartesian structure in `_init_setup()` (`s1ab` `L197` + `s2ab` `L305`), `K4_PL` packs `130` 256-lane blocks (`2,340` words, `29,788` prefixes across `26` nonzero `FL2`s) and `K4_LW[fi]` bakes in `MD1 = 0x1a400000`. Unrolled `_mkb18`/`_mkb29` and branch-free `_k4b` evaluate 18-bit `a2 + w` addition + 29-bit `s0(y) == y + r0` carry propagation across 256 lanes simultaneously (`15` check bits -> `~900` `kf` calls/window), with `kf` checking the top 3 bits (`i = 29..31`), `W9C`, `kw_m`, `W17PUB`, `F10`, `F8`, and 2 literal `m.h` compressions.

### 4.2 Exact 8-counter pure-primitive `Mach` gate model (`L25-L79`)
Every operation in `_init_setup`, `stage1_sfs_search`, `stage2_id351_search`, `Attack`, and `k4_drive` executes strictly through `Mach` (`L25`):
- **0-gate published primitives (`hashsmash-operation-gate-caps-v7.json`):** `n` (`not256 = 0`), `fsl`/`fsr` (`fixed-shift256 = 0`), `frl` (`fixed-rotate256 = 0`), `rnd256` (`independent-uniform-random256 = 0`), register/local moves (`move256 = load-immediate256 = local_global_access = 0`), and the 256-bit word-RAM oracle load/store itself (`one-word-load256 = one-word-store256 = 0`, while every dynamic address computation + bounds check + branch IS explicitly charged in `ld`/`st` below!).
- **8 metered non-zero published-cap counters:**
  - **`m.ob` (`old_word_ram_primitive_caps: xor256 = 256` gates):** `x` (`xor256`), `a` (`and256`), `r` (`or256`), plus exact 256-bit logic sums in `S0`/`S1`/`s0`/`s1` (`+3 ob`), `CH`/`MJ` (`+4 ob`), `fa` (`+5 ob`), `my` (`+3 ob`), `x3`/`ax` (`+2 ob`), and the 32-bit mask inside `a3`/`s3` (`+1 ob`).
  - **`m.oe` (`old_word_ram_primitive_caps: equal256 = 511` gates):** `ne` (`+1 oe`), plus the equality comparison inside `jz`/`jnz`/`jeq`/`jne` (`+1 oe, +1 or_`).
  - **`m.oo` (`old_word_ram_primitive_caps: unsigned-order256 = 1,021` gates):** unsigned order comparison inside `jlt`/`jge` (`+1 oo, +1 or_`) and the bounds comparison inside every dynamic `ld`/`st` (`+1 oa, +1 oo, +1 or_`).
  - **`m.oa` (`old_word_ram_primitive_caps: add-mod-2^256 = 1,274` gates):** `ad`, `sb`, `ic`, effective-address addition inside every dynamic `ld`/`st` (`+1 oa`), and the addition/subtraction inside `a3`/`s3` (`+1 oa, +1 ob`).
  - **`m.oz` (`integer_caps_by_width[256]: ctz = 1,526` gates):** 256-bit trailing-zero count `ctz` (`+1 oz`).
  - **`m.or_` (`old_word_ram_primitive_caps: conditional-branch256 = 1,532` gates):** conditional branch inside every `jz`/`jnz`/`jeq`/`jne` (`+1 oe, +1 or_` = `2,043` gates), `jlt`/`jge` (`+1 oo, +1 or_` = `2,553` gates), and bounds-check branch inside every dynamic `ld`/`st` (`+1 oa, +1 oo, +1 or_` = `3,827` gates).
  - **`m.ov` (`old_word_ram_primitive_caps: variable-rotate256 = 6,144` gates):** `vrl`/`vrr` (`6,144`) and `vsl`/`vsr` (`variable-logical-shift256 = 6,137 <= 6,144`, conservatively charged at `6,144`).
  - **`m.oh` (`target_compressions`, `sha256-r39` numerator `N = 67,133` gates):** literal 39-round SHA-256 compression in `m.h` (`L54`), which also bills `+2 ob` and `32 x (ld/st)` (`+32 oa, +32 oo, +32 or_`) for all RAM transfers with ZERO slices!
- **Exact gate-decomposition audit of every composite `Mach` helper (`L60-L75`):**

| Helper (`r39joint_k8_f9syn_k4.py`) | Exact Lowering | Counter Charge | Exact Gate Cost |
|---|---|---|---:|
| `ld(a,i)` / `st(a,i,v)` (`L51-L52`) | EA `add` (`1,274`) + bounds `unsigned-order` (`1,021`) + trap `branch` (`1,532`) + 0-gate oracle word read/write | `+1 oa, +1 oo, +1 or_` | `3,827` |
| `jz`/`jnz`/`jeq`/`jne` (`L45-L48`) | `equal256` (`511`) + `conditional-branch256` (`1,532`) | `+1 oe, +1 or_` | `2,043` |
| `jlt`/`jge` (`L49-L50`) | `unsigned-order256` (`1,021`) + `conditional-branch256` (`1,532`) | `+1 oo, +1 or_` | `2,553` |
| `a3(a,b)` / `s3(a,b)` (`L60-L61`) | `add/sub-mod-2^256` (`1,274`) + 32-bit `and256` mask (`256`) | `+1 oa, +1 ob` | `1,530` |
| `S0`/`S1`/`s0`/`s1` (`L62-L65`) | 0-gate fixed shifts + 1 `or256` + 2 `xor256` (mask clean) | `+3 ob` | `768` |
| `CH`/`MJ` (`L66-L67`) | 0-gate `not256` + 4 `and/xor256` | `+4 ob` | `1,024` |
| `iF` / `iF11` (`L68-L69`) | Calls metered `a3`, `s0`, `s3`, `jeq` (1 or 2 targets) | Exact callee sum | Exact callee sum |
| `fa` / `my` / `x3` / `ax` (`L70-L73`) | `fa`: 5 logic; `my`: 3 logic; `x3`/`ax`: 2 logic | `+5`/`+3`/`+2 ob` | `1,280`/`768`/`512` |
| `za(n)` (`L75`) | Static `RM` bump pointer (`ad` + `jlt(23500, s.p)` + `_z`); ZERO dynamic allocation | Exact callee sum | Exact callee sum |
| `h(c,w)` (`L54`) | `+2 ob` + `24 ld` + `8 st` (`+32 oa, +32 oo, +32 or_`) + `1` `_h` compression (`+1 oh`) | `+2 ob, +32 oa/oo/or_, +1 oh` | `122,976 + 67,133` |

- **Deterministic 8-tuple guard table & unconditional per-window caps (`WMAX_CAP = (180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)`):** Every `cap(R)` (`L875`) checks `m.tup()[j] + R[j] <= wmax[j]` for all `j = 0..7` using authentic metered `ad`/`jlt` ops. Across all **`10,243` full `win = 2^24` windows** (`4,096` selection + `2,048` held-out + `4,096` EN + `3` parity = `9,177,728` claws): **`0 / 10,243` guard violations**, global maximum inter-guard deltas `max_d = (41,673, 1,973, 34,832, 34,987, 368, 34,835, 889, 2)` — strictly below every guard reserve:
  - `G_WS` (`L604`): `(128, 128, 256, 256, 0, 512, 32, 2)`
  - `G_WS_FIN` (`L618`): `(4096, 4096, 44000, 44000, 0, 48000, 512, 0)` (covers `_zf` on `tab[16384]/qw/bmp` + `km[161]`; `max_d[3] = 34,987`)
  - `G_G8/G1/G7/G9`: `(80000, 12000, 20000, 28000, 2000, 32000, 8000, 0)` (covers 16 `step_syn_fixed` steps = `18,160 ob` + DP hits / `s2`)
  - `G_G2`: `(100000, 16000, 32000, 48000, 2000, 48000, 8000, 0)`
  - `G_G6/G_GF_CONT`: `(80000, 12000, 32000, 40000, 2000, 44000, 8000, 0)`
  - `G_G11/G13/G14` (`L640`, `L642`): `(120000, 8000, 24000, 32000, 512, 32000, 4000, 0)` (covers `k4q` 130-block `_k4b` sweep = `~41.7k ob`; `max_d[0] = 41,673`)
  - `G_G15` (`L667`): `(120000, 8000, 24000, 32000, 512, 32000, 4000, 4)` (covers mate `kw_m` + `2 oh` + `_p` 128-byte output)
  - `G_G10` / `G_GF_LAST`: `(64, 64, 64, 64, 0, 128, 32, 0)` / `(0, 32, 32, 32, 0, 64, 0, 0)`

### 4.3 Complete Total-Allocated `RM = [0]*23600` Memory Audit (`<= 1 MiB = 2^20` in EVERY Phase, `memory_log2_bytes = 20.0`)
We allocate the **ENTIRE** flat machine memory as **`RM = [0] * 23600` (`L17`, `23,600 * 32 = 755,200 B` total)** and bill **ALL `23,600` allocated words** unconditionally in EVERY phase — plus **`1,000` stack/register words (`32,000 B`)** explicitly covering all `646` `step_syn_fixed` locals (`20,672 B`) + all `245` register-tuple words (`R0[28], R1[28], sav[28], km[161]` = `7,840 B`) + `109` outer frame/scalar registers (`3,488 B`), plus a **`250,000 B` instruction-code/runtime envelope**:
- **Total unconditional machine footprint (ZERO omitted words in `RM`):** `755,200 + 250,000 + 32,000 = 1,037,200 B = K4_MEM <= 1,048,576 B = 2^20` (**`11,376 B` = `11.1 KiB` strict headroom below `1 MiB`**, `memory_log2_bytes = 20.0`, **`0.0` memory penalty**).

| Execution Phase | Live `RM` Bump-Pointer Peak (`m.p <= 23,500` enforced at `L75`) | Unconditional Full `RM[23,600]` + `1,000` Reg/Stack Words | Total RAM incl. `250,000 B` Code | `< 2^20`? |
|---|---:|---:|---:|:---:|
| **Phase S (`_init_setup()`, `L183-L424`)** | **`22,338 <= 23,500`** (`RM[0..299]` ROM + persistent `RM[300..3028]` + `D` + `s1ab`/`s2ab` scratch; reclaimed to `_SP = 3,029` on exit) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Phase W (`k4_drive` + `Attack`, `L593-L922`)** | **`22,217 <= 23,500`** (`_SP = 3,029` + `tab[16384], kw_[1024], qw[640], wh[512], LA[256], ...`; `Mach.h` at `RM[23584..23599]`) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 1 (`stage1_sfs_search`, `L447`)** | **`3,173 <= 23,500`** (`_SP = 3,029` + `144` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |
| **Offline Stage 2 (`stage2_id351_search`, `L473`)** | **`4,113 <= 23,500`** (`_SP = 3,029` + `1,084` scratch words) | `24,600 w` (`787,200 B`) | **`1,037,200 B`** (`K4_MEM`) | **YES** |

### 4.4 Setup and offline preprocessing (`preprocessing_log2 = 88.795397592366`, `<= 1,024 B` advice)
- **One-time runtime setup:** `_init_setup()` (`L183-L424`) executes once deterministically at startup using 100% `Mach`-metered flat-RAM word operations inside `RM[0..23599]` (peak `m.p = 22,338 <= 23,500`, reset to `_SP = 3,029` on exit), measuring exact `K4_SETUP = 30,452,923 <= KS = 40,000,000` with `_BH = 0` (charged at `neutral_caps` `K = 6,375`).
- **Offline preprocessing (`preprocessing_log2 = 88.795397592366`):** Full from-scratch Stage-1 + Stage-2 advice construction (Section 2.6) is unconditionally charged at **`2^81 = 2417851639229258349412352` target compressions** (`N = 67,133`) **plus** `4,096 * 2^80 + 2^51 = 4951760157143772899410182144` auxiliary word-RAM ops (`K = 6,375`) **plus** `KS = 40000000` startup ops (`K = 6,375`), totaling `G_preproc = 31729788635887930034766010594816` Boolean gates = `2^88.795397592366` canonical complete-hash equivalents (`claim.json:/claim/preprocessing_log2 = 88.795397592366`).

---

## 5. Fresh Empirical Panels (17-Way Bonferroni Simultaneous Bounds: Distribution-Free Empirical Bernstein + Clopper-Pearson + Heuristic Student-t) and Exhaustive Proofs

Across the **17** statistically estimated ledger parameters (17-way Bonferroni `alpha_i = 0.01 / 17 = 1/1700`):
- **10 finite-sample distribution-free bounds (ZERO normality assumption):** exact Clopper-Pearson on `R_LB`, and exact **Maurer-Pontil (2009, Theorem 4) Empirical Bernstein** ($\bar{X} \pm \sqrt{2 V_n \ln(2/\alpha_i)/n} \pm \frac{7 M \ln(2/\alpha_i)}{3(n-1)}$ with $\ln(2/\alpha_i) = \ln(3400) \approx 8.131531$) on all 9 deterministically bounded means (`MU[0..7]` in `[0, WMAX_CAP[k]]`, `EN_LB` in `[0, 102,942,520]`).
- **7 heuristic Student-t normal-approximation bounds (exact `ibeta` quantiles; explicitly NOT claimed as finite-sample distribution-free):** 6 individual kept-FIB entry-level `R_eq(fi)` UCBs (`df = 1,023`, `t_{1023} = 3.253687226423`) and `p_tail` on `mate-112-v15` (`df = 111`, `t_{111} = 3.330783276715`).

### 5.1 Fresh 6,144-window 8-counter selection / capped held-out panel (`R_LB` and Maurer-Pontil Empirical Bernstein `MU[0..7]`)
- **0-op C-vs-Python parity (Appendix A):** `walk_engine_v15.c` was verified **100.000000% 0-op identical** to shipped `Attack` across 3 full `win = 2^24` windows (`seeds 8,000,001..8,000,003`, `check=1`, frozen `WMAX_CAP`): exact 8-tuple `(ob, oe, oo, oa, oz, or_, ov, oh)`, exact `cnt = 896`, exact `f9` & `f9k`, and all `2,688` 3-tuple claws `(a0, a1, u)` bit-for-bit identical, **`DIFF = (0,0,0,0,0,0,0,0)`**, `guard_fail = 0`.
- **Selection panel (`8,100,001..8,104,096`, `4,096` windows, uncapped):** `4,096 / 4,096` saturated `GATE = 896` (`0` guard violations, `max_d = (41,673, 1,941, 34,832, 34,987, 368, 34,835, 867, 2)`), selection `max(rmax) = (160,666,247, 5,911,336, 6,784,966, 10,284,507, 664,307, 12,696,302, 2,397,799, 1,100)`. Freezing the 8-tuple cap strictly from the selection panel with `>= 9.0 sigma` headroom above mean (`>= 5.5 sigma` above `max(rmax)`) gives **`WMAX_CAP = (180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)`**.
- **Disjoint held-out pricing directly under frozen `WMAX_CAP` (`8,200,001..8,202,048`, `2,048` windows, Appendix E.1 block SHA-256 `dedb5490210c44c17c3a08c36bad7dcbf4414411a0100ea53da9b822253645dd`):**
  - Executed **directly under `WMAX_CAP`**: **`2,048 / 2,048`** completed all `896` claws uncapped (`0` cap hits, `0` guard violations, `max_d = (41,673, 1,944, 34,832, 34,987, 367, 34,835, 888, 2)`).
  - **Finite-sample distribution-free Clopper-Pearson retention (`R_LB`):** `S_full = 2,048 / 2,048`, `(1/1700)^{1/2048}` rounded down at 8 decimals -> **`R_LB = 0.99637456`**.
  - **Finite-sample distribution-free Maurer-Pontil (2009, Thm 4) Empirical Bernstein UCBs (`n = 2,048`, `X_k in [0, WMAX_CAP[k]]`, `ln(3400)`):**
    - `ob` (`256` gates): mean `148,160,637.88`, s.d. `3,585,714.86`, skew `+0.062`, max `163,637,687 <= 180,000,000` -> **`MU_0 = 150148582`**
    - `oe` (`511` gates): mean `5,358,711.04`, s.d. `157,901.71`, skew `+0.058`, max `6,037,198 <= 6,800,000` -> **`MU_1 = 5435811`**
    - `oo` (`1,021` gates): mean `6,347,740.80`, s.d. `120,455.89`, skew `+0.067`, max `6,853,774 <= 7,500,000` -> **`MU_2 = 6427993`**
    - `oa` (`1,274` gates): mean `9,603,241.25`, s.d. `188,822.44`, skew `+0.066`, max `10,397,298 <= 11,500,000` -> **`MU_3 = 9726661`**
    - `oz` (`1,526` gates): mean `607,699.39`, s.d. `15,993.19`, skew `+0.057`, max `676,292 <= 760,000` -> **`MU_4 = 616169`**
    - `or_` (`1,532` gates): mean `11,706,451.84`, s.d. `277,869.47`, skew `+0.062`, max `12,890,972 <= 14,200,000` -> **`MU_5 = 11862833`**
    - `ov` (`6,144` gates): mean `2,168,169.05`, s.d. `64,807.51`, skew `+0.059`, max `2,444,063 <= 2,750,000` -> **`MU_6 = 2199434`**
    - `oh` (`67,133` gates): mean `125.62`, s.d. `121.06`, skew `+2.005`, max `917 <= 3,000` -> **`MU_7 = 165`**

### 5.2 Independent `F8` entry panel (`EN_LB` via Maurer-Pontil Empirical Bernstein) and Deterministic Pointwise Cross-Claw Ceiling (`M_EN = 102,942,520`)
From `4,096` fresh independent `scr_cw9_m`-screened windows (`seeds 8,300,001..8,304,096`, run directly under frozen `WMAX_CAP`: **`4,096 / 4,096` full windows, `0` guard violations, `max_d = (41,673, 1,973, 34,832, 34,987, 366, 34,835, 889, 2)`**), extracting `8` evenly spaced claws `[0, 112, 224, ..., 784]` per window (`32,768` real claws; exact C counter `en_f8_351.c` self-checked against full `ref_w8`; Appendix E.2 block SHA-256 `eaeea16c208e4564fb9a2d725fa1a89553de54ff2b43489cbe46de532973b6da`):
- **Deterministic pointwise range (PROVED/EXHAUSTIVE):** Every kept claw lies in one of the 6 kept fibres of `id=351`, whose exhaustively proved maximum valid entry count is `M_EN = EN[hi=2] = 102,942,520`. Hence `0 <= X_c <= M_EN` holds **deterministically for EVERY single one of the `896` claws in EVERY window**.
- **Finite-sample distribution-free Maurer-Pontil Empirical Bernstein `EN_LB` (`n = 4,096`, `[0, 102,942,520]`):** per-window 8-claw average `we_w` has mean `4,315,529.68` (s.d. `872,967.67`; exact `F8/TOT` ratio `0.07033963` vs theoretical `9 / 128 = 0.07031250`, agreeing to `0.039%`), giving distribution-free lower bound **`EN_LB = 3783553.69`**.
- **Deterministic pointwise cross-claw bound (PROVED, ZERO exchangeability or stationarity assumption):** Because $0 \le X_{c'} \le M_{\text{EN}} = 102,942,520$ deterministically for EVERY claw $c' \in \{0..895\}$, $X_c X_{c'} \le M_{\text{EN}} \cdot X_c$ pointwise on every outcome, giving $\mathbb{E}[X_c X_{c'} \mid E_{\text{full}}] \le 102,942,520 \cdot \mathbb{E}[X_c \mid E_{\text{full}}]$ for every distinct ordered pair `(c, c')`.

### 5.3 Exhaustive `2^32` 192-group row-19 mate proof, `6,144`-`w` exact entry-level `equal-G` panel, and cross-claw parity
1. **Exhaustive `2^32` 192-group row-19 mate exclusion (EXHAUSTIVE, exact for single-carrier `Z_i := Z_i^(acc)`):**
   - Because `id=351` has 0-diff identical round `16..42` differential state `(dA, dE)` to Table 21, `|P| = 65,536` and `|D = (P - P) mod 2^32| = 9,427,275`.
   - Exhaustive `2^32` enumeration across **all `26` distinct nonzero mate offsets** in all `192` `MD1 = 0x1a400000` groups (`size = 8`, `7` distinct mates per class) proves `0` occurrences of `Delta == 0` and worst single-offset hit count `125,952 / 2^32` (attained at `d = 0x00400000`), yielding exact pointwise 7-mate upper bound **`eps_mate = 7 * 125,952 / 2^32 = 881,664 / 2^32 = 0.00020528`** and **`eps_mate / 2 = 881,664 / 2^33 = 0.00010264`** (`6.7x` tighter than Tuple-124; corroborated by **`0 / 846`** `F8`-passing mates past round 19 across `9,615` mates in `mate-112-v15`).
2. **Exact entry-level `6,144`-`w` 6-`FIB` `equal-G` panel (Appendix E.5 block SHA-256 `6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770`):**
   - Bounding the conditional collision probability of `e' != e` trivially by `<= 1` cancels `2^-32 * p_F8 * p_tail` identically, leaving $R_{\text{eq}}(fi, w) := (\sum_g S(g)^2 - \sum_k m(k)^2) / \text{EN}[fi]$ with zero truncation:

| `hi` | `fib` | `EN` | Distinct Keys | Draws `n` | Mean `R_eq` | s.d. | Bonf-17 UCB | `max S` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0x008d17b4` | `102,942,520` | `32,182,636` | `1024` | `2.4825605291e-02` | `7.4893346077e-04` | `0.024902` | `24` |
| `770` | `0xc08d17b4` | `102,761,816` | `32,106,422` | `1024` | `2.4814638146e-02` | `7.9037670015e-04` | `0.024895` | `28` |
| `258` | `0x408d17b4` | `34,374,408` | `10,752,950` | `1024` | `9.1703691236e-03` | `6.5384113804e-04` | `0.009237` | `24` |
| `514` | `0x808d17b4` | `34,193,704` | `10,676,736` | `1024` | `9.1471566803e-03` | `6.6384438887e-04` | `0.009215` | `24` |
| `1` | `0x004d17b4` | `30,920,328` | `13,799,136` | `1024` | `7.6566742405e-03` | `3.7102519441e-04` | `0.007694` | `12` |
| `769` | `0xc04d17b4` | `30,868,248` | `13,766,862` | `1024` | `7.6321047805e-03` | `3.5871764400e-04` | `0.007669` | `12` |

   - Worst fibre `hi = 2` has mean `2.4825605291e-02` (vs `EN/2^32 = 0.02396817`), s.d. `7.4893346077e-04`, and maximum Bonferroni-17 heuristic Student-t UCB (`df = 1,023`, `t = 3.253687226423`) **`R_EQ_UB = 0.024902`**.
3. **Cross-claw parity (`H-cross-claw`, exact `_xd` at `L960`):** Across `101,696` backward-reconverged `_xd` trials/arm in `mate-112-v15`, `xa18 = 50,745` vs `xu18 = 50,753` (`ratio = 0.99984`), and **`xa20 = 0 / 101,696`**, **`xu20 = 0 / 101,696`**.

### 5.4 Single-carrier `acc` SMC tail panel (`p_tail = 2^-74.681653`, `112`-run `mate-112-v15` panel = `22,937,600` trials/arm + 14 organizer Docker KATs)
We executed **`112` independent runs** (`mate-112-v15`, `sha256("v15-mate-panel:r39-mate-XXX:trial:T")`, `XXX = 001..112`, `NB = 100`, `LF = 2,048` -> `204,800` trials/arm/run, **`22,937,600` trials/arm total**) of the **exact shipped entry-weighted `_rm` routine** (Appendix E.4 block SHA-256 `fea8ab8544ff65a521547a6058c8121695dd342b8e1b07f3e625ad54bf146407`), plus `_ma(ze)` (`cls_ma`, `cls_ma_all`) and `scr_cw9_m` (`cls_scr`) instrumentation. Independently, the 14 organizer Docker KATs `r39-mate-01..14` execute the identical `_rm` function on fresh organizer-injected seeds:

| Run Block (28 runs each) | Trials/Arm | `K4` Hits | `cls01` | `PUB` Hits | Mean `p_c01` | `mates_f8` (`>19`) | `xa18`/`xu18` (`xa20`/`xu20`) | `cls_ma` / `cls_scr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `r39-mate-001..028` | `5,734,400` | `811` | `193` | `758` | `2^-74.4906` | `208` (`0`) | `12980`/`12892` (`0`/`0`) | `8` / `4` |
| `r39-mate-029..056` | `5,734,400` | `797` | `212` | `775` | `2^-74.3546` | `240` (`0`) | `12703`/`12675` (`0`/`0`) | `13` / `5` |
| `r39-mate-057..084` | `5,734,400` | `815` | `209` | `781` | `2^-74.4296` | `225` (`0`) | `12967`/`13063` (`0`/`0`) | `11` / `5` |
| `r39-mate-085..112` | `5,734,400` | `755` | `180` | `837` | `2^-74.5778` | `173` (`0`) | `12095`/`12123` (`0`/`0`) | `10` / `7` |
| **Total (`112` runs)** | **`22,937,600`** | **`3,178`** | **`794`** | **`3,151`** | **`2^-74.460813`** | **`846` (`0`)** | **`50,745`/`50,753` (`0`/`0`)** | **`42` / `21`** |

- **Direct parity-01 Bonferroni-17 heuristic Student-t LCB (`df = 111`, `t = 3.330783276715`):** mean `2^-74.460813` (s.d. `1.7346e-23`, `CV = 0.4510`, sample skew `+0.632`; diagnostic `100,000`-resample bootstrap lower `1/1700` quantile `2^-74.665762 > 2^-74.681653`). Rounded conservatively down at 6 decimals: **`p_tail = 2^-74.681653`** (explicitly disclosed as a heuristic normal-approximation lower bound under `H2-entries`).

---

## 6. Probability Space, Exact `Z_i^(acc)` & `1/R_LB`-Conditioned Second-Order Bonferroni Proof (`>= 0.392 > 0.39`), 8-Budget Gate Ledger, and Termination

### 6.1 Exact probability space, window collision bound, and 8-way Hoeffding budgets
- **Probability space:** For fixed target `sha256-r39-prefix-v1` and fixed `<= 1,024 B` advice (with exploratory heuristic offline construction allowance `eps_prep <= 0.001` under `H3-advice-construction`), the online random coins are `Omega = prod_{i=1}^{K4_BW} Omega_i`, where window `i` independently draws uniform 512-bit first blocks `M0` via `m.rnd256(s.orc)` (until `scr_cw9_m` passes, capped at `DTRY = 32,768`) and walks deterministically from `RI` on `step_syn_fixed`. `E_succ` is the event that `k4_drive` outputs a colliding 128-byte pair `(Msg_A, Msg_B)` before exhausting any of the 8 global budgets `GB_C[0..7]`.
- **Single-window second-order Bonferroni lower bound on `Z_i := Z_i^(acc)` conditioned on $E_{\text{full}} := \{ \text{cnt}_i = 896 \}$:**
  Define $Z_i := Z_i^{(\text{acc})}$ to count evaluated `(claw, a2, a3)` triples in window $i$ hitting `F8 x F9 x F10 x F11`, hitting `W[17] == W17PUB`, and producing a full 39-round collision along the single accepted carrier `acc`. By `H1-stamp-gatefull`, $P(E_{\text{full}}) \ge R_{\text{LB}} = 0.99637456$. Conditional on $E_{\text{full}}$, under `H-EN-transfer`, `H5-w17-uniform`, and `H2-entries`:
  $$\mathbb{E}[Z_i \mid E_{\text{full}}] \ge 896 \cdot 3783553.69 \cdot 2^{-32} \cdot 2^{-74.681653}, \qquad \mu_w := R_{\text{LB}} \cdot 896 \cdot 3783553.69 \cdot 2^{-32} \cdot 2^{-74.681653}.$$
  Decomposing ordered distinct pairs `(e, e')` of evaluated `acc`-colliding triples in window `i` (conditional on $E_{\text{full}}$) into three exhaustive, disjoint classes — **dividing ALL three terms by $R_{\text{LB}}$**:
  1. **Same claw, same key `(a2, kappa)`, distinct mates `b3 != a3`:** bounded by `(eps_mate / 2) / R_LB = (881,664 / 2^33) / R_LB` (`H7-mate-row19`);
  2. **Same claw, distinct keys `k != k'` colliding on the same `W[17]`:** bounded by `(R_EQ_UB / 2) / R_LB = (24902 / 2,000,000) / R_LB` (`H-equal-G-transfer`);
  3. **Distinct claws `c != c'`:** bounded via deterministic pointwise ceiling $X_{c'} \le M_{\text{EN}} = 102,942,520$ by `(895 * 102,942,520 / 2^40) / R_LB` (`H5-w17-uniform`, `H-cross-claw`).
  Applying the second-order Bonferroni inequality in $(\Omega, \mathbb{P}(\cdot \mid E_{\text{full}}))$ and multiplying by $P(E_{\text{full}}) \ge R_{\text{LB}}$ yields:
  $$P(Z_i \ge 1) \ge \mu_w (1 - \text{DIV}), \qquad \text{DIV} = \frac{5172677132296825}{53492451872079872} \approx 0.09669920.$$
- **Independent-window amplification & 8-way Hoeffding union bound (`P(E_succ) >= 0.392 - 0.001 = 0.391 > 0.39`):** Setting `delta = 2^-40` (`delta_k = 2^-43` per counter, 8-way union `8 * 2^-43 = 2^-40`) and targeting strict **`+0.002` slack** above `0.39`:
  $$\lambda = \frac{-\ln(0.608 - 2^{-40}) + 2^{-40}}{1 - \text{DIV}}, \qquad K_{4,\text{BW}} = \lceil \lambda / \mu_w \rceil = 21221587313716257136734,$$
  gives unconstrained collision probability `>= 0.392 + 2^-40`. By Hoeffding's inequality on independent capped counters `X_{i,k} in [0, WMAX_CAP[k]]` with population mean `<= MU[k]` (`H-global-cost-transfer`), `HB_k = ceil(K4_BW * MU[k] + WMAX_CAP[k] * sqrt(K4_BW * ln(2^43) / 2))`, and adding the pre-launch zero-overshoot margin `+ WMAX_CAP[k]` yields `GB_C[k] = HB_k + WMAX_CAP[k]`:
  - **`GB_C[0] (ob)  = 3186391243044911467598596028397 + 180000000 = 3186391243044911467598776028397`**
  - **`GB_C[1] (oe)  = 115356537761183386398021178814 + 6800000 = 115356537761183386398027978814`**
  - **`GB_C[2] (oo)  = 136412214705674667701568103913 + 7500000 = 136412214705674667701575603913`**
  - **`GB_C[3] (oa)  = 206415185688885919713186525718 + 11500000 = 206415185688885919713198025718`**
  - **`GB_C[4] (oz)  = 13076084233932632411515698830 + 760000 = 13076084233932632411516458830`**
  - **`GB_C[5] (or_) = 251748146305520198776036955225 + 14200000 = 251748146305520198776051155225`**
  - **`GB_C[6] (ov)  = 46675480673302715340770775208 + 2750000 = 46675480673302715340773525208`**
  - **`GB_C[7] (oh)  = 3501561908450287563737874 + 3000 = 3501561908450287563740874`**
  Subtracting `2^-40` (8-way Hoeffding budget stops) leaves online collision probability `>= 0.392`, and subtracting `eps_prep <= 0.001` leaves **`P(E_succ) >= 0.391 > 0.39`**. On **every** execution path, `sc[k] <= GB_C[k]` holds unconditionally with zero overshoot.

### 6.2 Gate-ledger accounting (`hashsmash-gate-ledger-v2`, `collision-gates-v2`, `hashsmash-gate-tm-v2`)
Every category in `gate-ledger.json` is an exact, non-overlapping upper bound directly enforced by `k4_drive` and `Attack.cap` or proved deterministically worst-case:

| Ledger Item | Count Basis | Published Cap | Exact Count | Exact Gates | Share |
|---|---|---|---:|---:|---:|
| `online_bit256` (`m.ob`) | `program_enforced_limit` | `xor256 = 256` | `3186391243044911467598776028397` | `815716158219497335705286663269632` | `40.76%` |
| `online_eq256` (`m.oe`) | `program_enforced_limit` | `equal256 = 511` | `115356537761183386398027978814` | `58947190795964710449392297173954` | `2.95%` |
| `online_ord256` (`m.oo`) | `program_enforced_limit` | `unsigned-order256 = 1,021` | `136412214705674667701575603913` | `139276871214493835723308691595173` | `6.96%` |
| `online_add256` (`m.oa`) | `program_enforced_limit` | `add-mod-2^256 = 1,274` | `206415185688885919713198025718` | `262972946567640661714614284764732` | `13.14%` |
| `online_ctz256` (`m.oz`) | `program_enforced_limit` | `ctz[256] = 1,526` | `13076084233932632411516458830` | `19954104540981197059974116174580` | `1.00%` |
| `online_branch256` (`m.or_`) | `program_enforced_limit` | `conditional-branch256 = 1,532` | `251748146305520198776051155225` | `385678160140056944524910369804700` | `19.27%` |
| `online_varrot256` (`m.ov`) | `program_enforced_limit` | `variable-rotate256 = 6,144` | `46675480673302715340773525208` | `286774153256771883053712538877952` | `14.33%` |
| `global_driver_overhead` | `worst_case` | `K = 6,375` | `3395453970194601141997600` | `21646019059990582280234700000` | `0.0011%` |
| `one_time_setup_word_ops` | `worst_case` | `K = 6,375` | `40000000` | `255000000000` | `<0.0001%` |
| `offline_preprocessing_aux_word_ops` | `worst_case` | `K = 6,375` | `4951760157143772899410182144` | `31567471001791552233739911168000` | `1.5773%` |
| `target_compressions` (`GB_C[7] + 2^81`) | `program_enforced_limit` + `worst_case` | `N = 67,133` | `5919413547679545913153226` | `397387989696370955787715521058` | `0.0199%` |
| **Total Boolean-Gate Work Bound `B`** | **Exact sum** | — | — | **`2001306089745954482003261823049781`** | **`100.00%`** |

- `global_driver_overhead = (K4_BW + 1) * 160 + 120000 = (21221587313716257136734 + 1) * 160 + 120000 = 3395453970194601141997600` word-RAM operations (deterministic worst-case `115,213 <= 120,000` one-time `Attack.__init__` zero-fill + `129 <= 160`/window + exit in `k4_drive` `L910-L922`, conservatively charged at `neutral_caps` `K = 6,375`).
- `one_time_setup_word_ops = 40000000` (`K4_SETUP = 30,452,923 <= 40,000,000`, `_BH = 0`, charged at `K = 6,375`).
- `offline_preprocessing_aux_word_ops = 4096 * 2^80 + 2^51 = 4951760157143772899410182144` (charged at `K = 6,375`).
- `target_compressions = GB_C[7] + 2^81 = 3501561908450287563740874 + 2417851639229258349412352 = 5919413547679545913153226` (charged at `N = 67,133`).
- **Normalized canonical complete-hash equivalents:** `time_log2 = ceil_12(log2(2001306089745954482003261823049781 / 59,073)) = 94.774357708292` (`-1.096471` full bits below `af429d1e` at `95.870829123984`); `preprocessing_log2 = ceil_12(log2(31729788635887930034766010594816 / 59,073)) = 88.795397592366`.

### 6.3 Termination and ordinary-collision output proof (PROVED)
Every inner loop in `Attack` is bounded by `cap()`, `DTRY = 32,768`, `GATE = 896`, or fixed finite constants (`26`, `28`, `32`, `128`, `130`, `256`, `512`, `4,096`), and `k4_drive` terminates in at most `K4_BW` iterations with `sc[k] <= GB_C[k]` for all `k = 0..7`. Whenever `k4_drive` returns `1`, `kf` has verified `m.h(s.cv, wm) == m.h(s.cv, w2)` with `w2 = (wm + K4_DL) mod 2^32 != wm` and explicitly packed the full 128-byte messages `Msg_A = M0 || wm` and `Msg_B = M0 || w2` via `_p`, so `Msg_A != Msg_B` and `SHA256_39(Msg_A) == SHA256_39(Msg_B)`.

---

## 7. Heuristic Register, Organizer Experiments, and Limitations

All **9** score-critical heuristics (mirroring `claim.json` verbatim; contiguous public panel seeds without cryptographic `holdout_nonce` are explicitly disclosed in every empirical heuristic and in Appendix E):
1. **`H1-stamp-gatefull` (score-critical):** Selection-frozen 8-tuple cap `WMAX_CAP = (180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)` retains `2,048/2,048` full `896`-claw held-out windows (`0` guard violations across all `10,243` windows), giving finite-sample distribution-free Bonferroni-17 Clopper-Pearson `R_LB = 0.99637456` and Maurer-Pontil Empirical Bernstein UCBs `MU = [150148582, 5435811, 6427993, 9726661, 616169, 11862833, 2199434, 165]`. *Limitation:* finite-sample transfer to unseen windows without cryptographic holdout nonce.
2. **`H2-entries` (score-critical):** Single-carrier `acc` parity-01 tail priced from `112` participant runs of shipped entry-weighted `_rm` (`22,937,600` trials/arm, `3,178` verified collisions, `794` class-01, Bonferroni-17 heuristic Student-t LCB `df = 111` `p_tail = 2^-74.681653`, diagnostic 100k bootstrap `2^-74.665762`); 14 organizer Docker KATs (`r39-mate-01..14`) re-execute the identical `_rm` code on fresh organizer-injected seeds. *Limitation:* Student-t interval relies on normal-approximation sampling stability rather than a finite-sample distribution-free bound, and SMC samples random recovered `cv` and unconstrained `a0` rather than conditioning directly on `scr_cw9_m`-screened walk `cv` and `_ma(ze)`-constrained `a0` (post-hoc checks: `cls_ma = 42/794 = 5.29%`, `cls_scr = 21/3178 = 0.661%`).
3. **`H3-advice-construction` (score-critical):** Offline construction of the `<= 1,024 B` nonuniform advice (`nonuniform_advice_log2_bytes = 10.0`) — combining the published ePrint 2026/1120 Table 21/23 39-round SFS collision solver (`2^42.545` compressions in `< 200 KiB` RAM; published witness verified via literal compressions as `sfs_collision = 1`) and non-circular static-RAM Stage-2 `id=351` search (`stage2_id351_search` at `L473`, `< 2^45 << 2^50` aux ops, `0` compressions, `popcount(r2)==8` check, golden-ratio full-period `2^24` bijection, `< 1 MiB` RAM) — is unconditionally charged at **`2^81` literal `sha256-r39` compressions + `4,096 * 2^80 + 2^51` aux word-RAM ops** (`> 2^38x` above Table 23; exploratory heuristic offline failure allowance `eps_prep <= 0.001`) plus deterministic static-RAM startup `K4_SETUP = 30,452,923 <= 40,000,000` (`_BH = 0`, `preprocessing_log2 = 88.795397592366`). *Limitation:* the full `2^40`-step Phase-1A + `2^80`-step Phase-1B Stage-1 search (`stage1_sfs_search` + `_V`, Section 2.6) is not executed to completion inside the bounded container; `r39-transplant-claw` meters its bounded Phase-1A (`609 <= 1,024` ops/iter) + Phase-1B (`3881 <= 4,096` ops/iter, `2` `m.h` compressions) loops (`stage1_ops = 9284 <= 32,768`, distinct from `sfs_collision = 1`) and meters non-circular Stage 2 with zero `T351_W`/`FL22` input; organizer KATs return `0` pairs with untrusted observations (executable consistency only).
4. **`H5-w17-uniform` (score-critical):** Each listed `(a2, kappa)` key hits `W[17] == W17PUB` with probability `2^-32`, independently of `F8`, rounds `18..38`, and other claws — backed by exact `s0` bijection proof, exhaustive `2^32` `g(y) = s0(y) - y` census (`E[m^2] = 1.99153177`, max mult `14`), and 100-claw real-survivor `id=351` byte-uniformity test (`14,098` `F8`-valid entries, Bonferroni-4 `p > 0.04`, Section 2.3a).
5. **`H7-mate-row19` (score-critical):** Exhaustive `2^32` proof over all 26 nonzero mate offsets across all 192 `MD1=0x1a400000` groups (`0` zero-`Delta` hits, worst single-offset `125,952 / 2^32` at `d = 0x00400000`, exact 7-mate `eps_mate/2 = 881,664 / 2^33` for single-carrier `Z_i := Z_i^(acc)`, divided by `R_LB`) + 112-run `_rm` tracing (`0 / 846` `F8`-passing mates past row 19 across `9,615` mates).
6. **`H-cross-claw` (score-critical):** Declared heuristic ceiling `EPS_KEY = 2^-7` on cross-claw rounds `18..19` survival (`D_cross = (895 * 102,942,520 / 2^40) / R_LB`, using deterministic pointwise `M_EN = 102,942,520`), backed by 112-run `_rm` (`xa18 = 50,745` vs `xu18 = 50,753`, `xa20 = 0 / 101,696`, `xu20 = 0 / 101,696`).
7. **`H-global-cost-transfer` (score-critical):** Population-mean transfer of distribution-free Maurer-Pontil `MU = [150148582, 5435811, 6427993, 9726661, 616169, 11862833, 2199434, 165]` into the 8-way Hoeffding hard-budget ledger (`delta_k = 2^-43`, union `2^-40`), backed by 0-op C-vs-Python parity (Appendix A), Appendix E.1/E.3, and live `r39k4-window-small`.
8. **`H-EN-transfer` (score-critical):** Transfer of the independent 32,768-claw distribution-free Maurer-Pontil lower bound `EN_LB = 3783553.69` (`F8/TOT = 0.07033963` vs `9/128`, deterministic range `[0, 102,942,520]`) to fresh production claws conditioned on `E_full`, backed by `4,096/4,096` full windows under `WMAX_CAP`, live `r39k4-window-small` trial 2, and Appendix E.2/E.3.
9. **`H-equal-G-transfer` (score-critical):** Transfer of the `6,144`-`w` (`6 FIBs x 1,024 w`) exact entry-level `equal-G` ratio panel (heuristic Bonferroni-17 Student-t UCB `R_EQ_UB = 0.024902`, worst FIB `hi = 2`, contributing `(R_EQ_UB / 2) / R_LB`) to the production `w2b` offset distribution, backed by live `r39k4-window-small` trial 3 and Appendix E.5/E.3.

### 7.1 Organizer-executable experiments (`experiments/manifest.json` + `experiments/r39joint_k8_f9syn_k4.py`)
All 16 declared experiments execute `experiments/r39joint_k8_f9syn_k4.py` (`65516 B <= 65,536 B`, SHA-256 `d4df4be177d01f379baca8187641a3fd31a800aca1f1446ee1cc780b668ca073`) inside the organizer's isolated Docker container under fresh organizer-injected seeds (returning `0` message pairs, establishing executable consistency only):
- **`r39-transplant-claw`:** Trial 0 emits 16 keys (`sfs_collision = 1`, `stage1_ops = 9284`, `stage2_ops = 266217`, `stage2_cnt = 3`, `groups = 104`, `classes = 832`, `blocks = 130`, `unique_pref = 29,788`, `kept_fibs = 6`, `k4_mem_bytes = 1037200`, `k4_setup = 30452923`, `sample_valid = 16`, `sample_w9_ok = 16`, `sample_trail = 16`, `planted_16 = 16`, `planted_6fib = 6`) and asserts live Stage-1/Stage-2 non-circular bounds, `RM[o2+12..15]` Stage-2 advice output, `_BH == 0`, `K4_SETUP <= KS`, and `K4_MEM <= 2^20`. Trials `1..11` verify seeded random multi-`FIB` transplant/claw checks (`transplant_ok = w1_ok = w9_diff_cancel = 1`).
- **`r39k4-window-small`:** Bounded replays of packaged `Attack` and `k4_drive` under actual production `screen = 1` and `WMAX_CAP`: Trial 0 (`win = 2^17`, `off_inv_ok = 1`, `drive_ok = 1`, `planted_16 = 16`), Trial 1 (`win = 2^18`, `stamp_ok = 1`), Trial 2 (live `F8` density check), Trial 3 (live distinct-key `equal-G` co-hit check).
- **`r39-mate-01..14`:** 14 independent organizer-seeded paired entry-weighted single-carrier `acc` SMC runs (`204,800` trials/arm/run = `2,867,200` trials/arm total) with mate tracing and cross-claw checks.

---

## 8. Attribution and Lineage

Builds directly on **`af429d1e-d8b3-4005-8e8e-d134dc37fd7e`** (`mooselumph/hashsmash-pareto/sha256`, live `r = 39` frontier `95.870829123984`, adopting its `id=351` witness and pure-primitive register-resident static-walk inspiration) and **`34f315ca-82ec-4ab8-93b9-c74f09dd6502`** (`k = 8` transplant, `K4` prefix table architecture, `S6uv` stamp/gate-full Hoeffding ledger, and 16-KAT organizer harness), as well as ePrint 2026/1120 Tables 21 & 23. Both prior submissions are explicitly declared in `dependencies.json`.

---

## Appendix A: Predeclaration, 0-Op C-vs-Python Parity, Guard Maxima, and Sensitivity

1. **Disjoint contiguous seed-block predeclaration (zero overlap across all panels):**
   - **Parity panel:** `seeds 8,000,001..8,000,003` (`3` full `win = 2^24` windows, `check=1` in Python vs `walk_engine_v15.c` under frozen `WMAX_CAP`).
   - **Selection panel:** `seeds 8,100,001..8,104,096` (`4,096` uncapped windows, used exclusively to freeze `WMAX_CAP = (180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)`).
   - **Capped held-out panel (Appendix E.1):** `seeds 8,200,001..8,202,048` (`2,048` windows run directly under frozen `WMAX_CAP`).
   - **Extended `F8` entry panel (Appendix E.2):** `seeds 8,300,001..8,304,096` (`4,096` independent windows under `WMAX_CAP` x `8` evenly spaced claws `[0, 112, 224, ..., 784]`).
   - **Single-carrier `acc` tail panel (Appendix E.4):** `112` independent participant runs of shipped entry-weighted `_rm` (`sha256("v15-mate-panel:r39-mate-XXX:trial:T")`, `XXX = 001..112`, `22,937,600` trials/arm).
   - **6-`FIB` exact entry-level `equal-G` panel (Appendix E.5):** `6 x 1,024 = 6,144` i.i.d. `w` draws from `splitmix64` seed `0x3510000015`.
2. **Exact 0-op 8-counter C-vs-Python parity (`walk_engine_v15.c` vs shipped `r39joint_k8_f9syn_k4.py` at full `WIN = 2^24, GATE = 896`):**

| Seed | 8-Counter `(ob, oe, oo, oa, oz, or_, ov, oh)` (C == Python) | Delta | `cnt` | Claws `(896 x 3)` | `guard_fail` |
|---:|---|---|---:|---|---:|
| `8000001` | `(147332005, 5340569, 6366519, 9630067, 605958, 11707088, 2165161, 243)` | `(0,0,0,0,0,0,0,0)` | `896` | `2,688 / 2,688` exact | `0` |
| `8000002` | `(150095178, 5456505, 6425470, 9729431, 617103, 11881975, 2207152, 26)` | `(0,0,0,0,0,0,0,0)` | `896` | `2,688 / 2,688` exact | `0` |
| `8000003` | `(147374708, 5291606, 6318272, 9552955, 600521, 11609878, 2140883, 233)` | `(0,0,0,0,0,0,0,0)` | `896` | `2,688 / 2,688` exact | `0` |

3. **Global guard maxima across all `10,243` full `win = 2^24` windows (`9,177,728` claws):**
   - `sel_4096`: `4,096/4,096` full, `guard_fail = 0`, `max_d = (41673, 1941, 34832, 34987, 368, 34835, 867, 2)`.
   - `hold_2048` (capped at `WMAX_CAP`): `2,048/2,048` full, `guard_fail = 0`, `max_d = (41673, 1944, 34832, 34987, 367, 34835, 888, 2)`.
   - `en_4096` (capped at `WMAX_CAP`): `4,096/4,096` full, `guard_fail = 0`, `max_d = (41673, 1973, 34832, 34987, 366, 34835, 889, 2)`.
4. **Sensitivity check:** Even if `p_tail` were degraded by an additional full `-0.50` bits beyond our conservative `df = 111` Bonferroni-17 LCB `2^-74.681653`, `time_log2` would be `95.27` — still **`-0.60` full bits** below the live frontier `af429d1e` (`95.870829`). Similarly, doubling `EPS_KEY` from `2^-7` to `2^-6` shifts `DIV` by `+0.084` (`+0.14` bits -> `94.91`, still `-0.96` bits below `af429d1e`).

---

## Appendix E.1: Held-Out 2,048-Window 8-Counter Records (`8,200,001..8,202,048`, `WMAX_CAP = (180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)`)

Exact generator specification (verified 100.000% 0-op identical between Python and `walk_engine_v15.c`):
```python
for sd in range(8200001, 8202049):
    rng = random.Random(sd)
    A = Attack(win=P.WIN, oracle=lambda: rng.getrandbits(256), check=0, k4=1, screen=1, wmax=WMAX_CAP, dm=Mach())
    A.run_window()
    # record A.m.tup() = (ob, oe, oo, oa, oz, or_, ov, oh) [all 2,048/2,048 reached GATE=896]
```
One held-out window per line in sequential seed order `8,200,001..8,202,048` (`2,048 / 2,048` saturated `cnt = 896`). Block SHA-256: `dedb5490210c44c17c3a08c36bad7dcbf4414411a0100ea53da9b822253645dd`:

```text holdout-2048-8c
143644402,5167083,6194625,9373378,588106,11361708,2089097,28
146540052,5270710,6257078,9461537,598686,11527788,2129000,8
143452097,5152883,6219633,9398531,586765,11372516,2087694,305
149975511,5445064,6406030,9701291,616747,11851094,2204097,44
149182920,5392077,6364439,9628831,611425,11756516,2181938,116
144800961,5201396,6229789,9421729,591651,11431185,2103548,153
150711216,5473889,6432871,9742987,619030,11906760,2215966,143
148563832,5393003,6369655,9641345,611858,11762658,2182760,36
153920897,5632090,6541069,9901960,635679,12173159,2281511,95
147123228,5317063,6323862,9569422,603461,11640925,2151490,82
148832967,5400919,6389487,9669510,612562,11790406,2188573,165
151445032,5483667,6438670,9751109,620237,11922337,2216905,6
147662304,5339128,6340039,9588690,605593,11679167,2160148,152
148979166,5400922,6372507,9650213,612045,11773429,2184354,8
148268149,5380269,6385448,9660699,610164,11765717,2181471,235
150231910,5451869,6401609,9689127,617567,11853478,2205390,11
147804625,5356800,6378722,9644769,607462,11735522,2171325,300
147747225,5348309,6346541,9604491,606506,11694850,2165132,153
148911108,5382326,6356890,9618305,610125,11739216,2177313,97
149766549,5412856,6367580,9635739,612624,11780436,2186501,1
146270293,5255063,6276168,9482453,596739,11531231,2125781,243
147278827,5344395,6324938,9568832,606811,11669333,2164560,17
147499665,5332535,6334224,9586165,604713,11666759,2156504,104
143713399,5145767,6193837,9373652,586166,11339604,2079907,23
147694584,5340958,6314468,9546900,605786,11655426,2157770,19
157318892,5755817,6648775,10079848,647573,12404592,2330435,30
149225298,5387865,6371290,9646177,610403,11759155,2180394,207
147714415,5340318,6323345,9555060,605952,11663663,2161914,195
148694990,5389888,6355773,9618371,610728,11745661,2177589,43
147302153,5317409,6312412,9547751,603363,11629821,2150257,167
150007426,5457719,6422877,9722509,618249,11880596,2212334,188
143590994,5155282,6193499,9369727,587362,11348781,2085284,106
149726590,5412580,6374112,9648220,612973,11786692,2188407,147
145274934,5234709,6264898,9476316,595147,11499607,2118363,157
149399928,5418257,6411103,9705610,614184,11829360,2195210,189
146941124,5303508,6303503,9542822,601629,11607011,2143618,24
146946294,5289972,6309324,9552680,600221,11599296,2140521,103
153072751,5566068,6493698,9837596,628952,12059766,2252496,14
153126016,5576724,6496354,9842412,629639,12073078,2256143,28
145494314,5226746,6246510,9450245,593863,11473256,2112639,92
154566973,5632024,6551668,9922460,634972,12183692,2280754,252
146959052,5299556,6292973,9524774,601712,11592529,2142563,16
143543103,5160621,6187811,9353238,588527,11348432,2086335,9
148017568,5337416,6318052,9561117,605666,11655468,2156532,9
150271827,5448896,6404710,9699215,617032,11853606,2204752,16
144335350,5205511,6212888,9391226,592575,11418399,2103694,21
147289635,5314226,6312754,9549530,603242,11626980,2149365,147
149884018,5436550,6403909,9689340,615291,11840459,2199026,64
141258055,5044203,6098624,9207680,576399,11142827,2037968,61
151986776,5524174,6452071,9775076,624292,11976245,2234263,27
153952172,5613691,6546286,9918605,633041,12159977,2272972,176
144008261,5172183,6195369,9363840,588984,11367552,2089862,24
143845818,5179737,6213310,9397251,589538,11393047,2094929,22
146309829,5274584,6282899,9499709,598827,11557483,2132097,97
141513111,5077107,6142956,9274318,579047,11220063,2055000,214
150902716,5479279,6428335,9722936,620250,11907614,2215684,81
144680926,5218279,6250121,9453673,593754,11468400,2110389,44
146746004,5306467,6312399,9540670,602453,11618866,2146458,125
147137213,5299050,6284955,9506553,601288,11584005,2140307,26
145394301,5231162,6257656,9468806,594541,11488818,2115355,85
143862474,5158373,6200831,9372380,587358,11359204,2087580,216
152207637,5536070,6479541,9809894,625332,12015611,2239355,81
151409151,5492769,6459951,9779336,621462,11952720,2225888,241
145929992,5254492,6255927,9466153,597287,11510419,2123034,27
145636279,5249279,6255600,9459586,596506,11504879,2122879,72
153004473,5579003,6512671,9868441,630600,12091674,2259545,45
155746710,5676891,6591745,9990150,639326,12268636,2297679,128
156445419,5721810,6608224,10022487,644019,12330034,2314136,8
146935099,5297516,6284473,9505120,601408,11581989,2141442,36
152265922,5546657,6522006,9874068,626735,12068663,2250014,351
147199717,5308375,6302922,9537425,602153,11611297,2145440,26
150071119,5448687,6419801,9708404,616627,11868488,2204856,128
148572563,5388741,6360015,9625163,610983,11748756,2181034,50
148679148,5368239,6347544,9604464,608769,11715783,2170531,48
149864197,5434240,6404373,9689131,615399,11838613,2200486,209
145687437,5255866,6267929,9475252,597183,11523795,2124613,59
148213716,5364461,6365178,9628031,608132,11729639,2172427,263
152096471,5527306,6475486,9802548,624866,12002792,2235892,79
148483810,5384934,6346311,9603463,610534,11731245,2177183,8
147328170,5338098,6333148,9577469,605845,11671246,2160738,128
157775118,5791676,6702533,10150845,651798,12494209,2352717,450
145745716,5224770,6250711,9453810,594242,11475481,2113754,163
153563982,5606446,6559986,9933039,632936,12166432,2274192,349
143546071,5158449,6194115,9362026,587383,11352564,2085952,172
149304807,5388702,6357241,9627220,610721,11745943,2178836,54
148752971,5374191,6344568,9599357,609382,11718759,2174784,161
152233474,5544004,6477477,9815188,627069,12021481,2243324,11
152606640,5582051,6503518,9844360,630796,12085569,2259256,61
151506640,5512314,6460301,9784735,622915,11972615,2229280,48
144633074,5201165,6222672,9411464,592154,11423837,2103347,23
143358606,5140616,6173527,9334774,585329,11314143,2076821,44
156491090,5728062,6626528,10045768,645282,12354590,2318713,48
140799034,5031194,6098390,9214215,574449,11129584,2035230,150
149203459,5423985,6389757,9667157,613742,11813742,2192757,89
146761008,5293585,6314850,9556436,601016,11608435,2143062,180
145032098,5215558,6225342,9415630,593193,11440900,2108913,77
149088792,5401827,6383245,9659009,612078,11785072,2186892,129
150626373,5470252,6444071,9754236,618996,11914323,2214883,129
150332610,5445181,6417430,9716864,616400,11862611,2204266,147
149240490,5411039,6389732,9675491,613269,11800771,2190058,67
155179980,5673286,6585377,9972193,639566,12258663,2295622,108
157336826,5768319,6674568,10108918,649252,12442887,2339146,321
144971098,5211853,6250762,9457685,592788,11462615,2109562,189
153554027,5594888,6515828,9864803,631506,12110716,2264184,89
150379447,5464851,6422814,9723017,618991,11887665,2212153,111
143935917,5168380,6200966,9374785,588224,11369346,2089110,71
150224611,5446705,6413794,9707920,617015,11860499,2203863,72
144822577,5207641,6256241,9460982,592122,11463882,2108041,281
143771372,5173735,6228713,9407388,589498,11402448,2094445,295
151800040,5515142,6495775,9838098,623021,12010917,2233029,245
144756884,5219253,6268620,9469492,593009,11487873,2115576,401
150814318,5475717,6430627,9737354,619468,11906344,2214178,6
145478453,5212206,6226999,9419695,592636,11439205,2106246,91
145957527,5270857,6289790,9507153,598584,11560647,2133589,206
151132578,5501005,6453595,9773215,622685,11954600,2225338,20
146651572,5280961,6284839,9515824,599209,11565800,2133420,35
147738361,5334936,6333344,9585357,605044,11668280,2156768,13
142527053,5105732,6165136,9312934,581760,11270868,2065438,271
144407699,5194727,6222941,9402710,590854,11417668,2101049,161
145958802,5282084,6281628,9502212,600148,11563712,2136634,100
143053424,5145096,6184325,9348757,586532,11329421,2079823,19
143831754,5176057,6222450,9399040,588825,11398507,2095550,237
156292011,5694395,6629249,10036885,640829,12323644,2307012,346
155855111,5695132,6614789,10014223,641741,12309921,2307864,299
152289517,5541848,6472715,9799148,625893,12014563,2241102,3
149807246,5427759,6420845,9712472,614725,11848604,2199793,318
147941530,5367427,6355773,9613640,609171,11723200,2172389,126
154763387,5666795,6594236,9987788,639282,12261031,2295642,71
153852766,5613447,6527659,9888602,633336,12141106,2271708,32
152533913,5535605,6491715,9824705,625579,12027320,2242122,251
144604556,5194591,6227053,9410063,591004,11421644,2101943,203
146974928,5310443,6296847,9527882,602931,11607290,2148070,40
148973511,5399240,6367619,9633442,611734,11766859,2185063,164
149252060,5399016,6377129,9655713,611598,11776145,2184269,47
150126554,5425637,6383693,9670158,614329,11809330,2193692,1
141607897,5084209,6135840,9268202,579828,11220049,2054690,18
156922964,5738684,6643048,10073279,645726,12381732,2322410,62
146619625,5284800,6280456,9493035,599998,11565256,2137653,158
147106799,5313390,6302926,9534351,603368,11616316,2148647,23
143702146,5150684,6187322,9356279,586746,11338006,2081614,77
145902207,5265804,6282215,9503183,598489,11548019,2132169,139
149648662,5428239,6427742,9731024,614946,11855981,2199364,194
147795680,5345859,6328280,9574250,606179,11674139,2161276,26
146594944,5283955,6275801,9486919,600121,11559756,2137638,128
144792544,5197986,6221165,9398921,591028,11419151,2101935,163
144542767,5209544,6242860,9429840,592341,11452404,2107373,197
146630452,5292965,6294009,9516559,601464,11586974,2140889,110
143365580,5137757,6171431,9324552,585229,11309188,2075539,135
143844496,5172059,6203544,9377944,588923,11375603,2092964,67
143476887,5134142,6169847,9330597,584765,11303989,2074219,73
144595265,5217921,6249668,9440983,593615,11467589,2113426,242
144876193,5213666,6236046,9426515,592908,11449712,2107583,84
147716918,5347080,6339063,9586896,606267,11686143,2163269,120
153994951,5618846,6535007,9895551,634439,12153853,2274980,54
141792470,5071422,6116537,9242695,578781,11187959,2047904,28
148531983,5380712,6372169,9644896,610037,11752881,2178218,120
143366762,5138044,6163981,9318148,585274,11302025,2074436,40
141320874,5068303,6128322,9253072,578101,11196625,2049548,116
146213541,5269461,6287746,9504833,598464,11557207,2130739,120
151671826,5507338,6456467,9779772,622533,11963805,2227334,27
150340326,5469389,6414213,9711095,619251,11883602,2213035,53
149397295,5418297,6375872,9644256,613516,11794169,2190093,64
147831556,5353816,6351009,9611356,607359,11704825,2166774,117
150975184,5494068,6446291,9750302,621616,11940359,2223831,160
144791421,5213369,6221480,9407447,593339,11434849,2106386,3
148529865,5378166,6359217,9621361,609309,11737383,2174950,97
149589678,5429180,6450960,9744257,614955,11880140,2204041,512
149491512,5420375,6386991,9664269,613545,11807366,2191473,29
146931291,5292633,6306058,9533416,600883,11598691,2142587,312
147486335,5316275,6296765,9522317,603275,11613040,2147875,14
147214574,5323372,6310938,9544265,604077,11634310,2152446,55
150499068,5454956,6431832,9727330,617175,11886788,2210487,283
145392903,5241656,6242990,9440992,596079,11484646,2117671,37
142861476,5127130,6177614,9332362,584311,11304744,2073603,111
145911091,5246570,6265983,9470841,596232,11512553,2122500,153
146004325,5250618,6257097,9469882,596790,11507715,2121535,47
142744835,5116193,6144050,9280555,583315,11260243,2068401,98
146163474,5277040,6286052,9510703,599609,11563092,2134533,50
146102562,5263568,6261729,9469104,598240,11525297,2127331,43
151120706,5496830,6458927,9782655,622097,11955757,2225491,63
151584511,5517252,6456938,9777744,623813,11974190,2230990,6
150047897,5423413,6384345,9671412,614238,11807758,2191553,38
144044538,5179496,6241605,9435862,589195,11421101,2097465,256
150843474,5450350,6434078,9736076,616458,11884428,2206591,268
149601834,5441937,6446393,9747327,615791,11888330,2204778,328
150048003,5455298,6399561,9684079,617831,11854859,2207165,3
145423543,5238091,6276971,9481760,595022,11515062,2122078,342
147552681,5325326,6338748,9586244,604319,11664074,2155540,249
150710847,5477775,6433687,9741239,619607,11911462,2215646,32
157989440,5785171,6667630,10111415,650506,12452801,2342096,79
147703145,5369409,6349208,9601709,608883,11718617,2171740,21
149363719,5423382,6393213,9670453,614504,11816595,2194551,98
148993472,5398146,6379250,9650052,611693,11777396,2185054,193
145703106,5251378,6286197,9506288,596291,11537575,2125759,221
147373963,5319071,6312658,9546785,603619,11631729,2150651,72
148488140,5348527,6352590,9612126,606566,11701117,2163601,134
149584894,5433746,6432668,9725942,615054,11866414,2201582,340
147198906,5323454,6310711,9535353,604305,11634165,2153459,204
144658687,5200978,6226749,9419830,591866,11427727,2102073,30
147026726,5313333,6327526,9556863,603619,11640859,2153751,329
148574831,5358737,6351129,9609238,607981,11709866,2167898,92
153349102,5585237,6494085,9829343,630581,12079322,2257443,14
149596152,5419268,6398760,9689172,613734,11818028,2190973,62
151024865,5498046,6456839,9763853,622033,11954885,2228611,285
150417600,5459294,6414402,9708958,618075,11873696,2209408,122
152293815,5532212,6459446,9784864,625318,11991658,2237882,22
148114287,5375622,6339215,9594946,609918,11714837,2173901,1
145841233,5254305,6259437,9465290,597041,11513742,2123118,29
146427893,5289845,6284497,9507320,600445,11574342,2138652,38
149595478,5414891,6398934,9688372,613376,11813825,2189709,90
151159658,5481520,6420168,9723446,620160,11901688,2216330,34
152889635,5583111,6527515,9883765,630224,12110626,2261597,170
145153457,5223219,6244730,9437459,593853,11467949,2110293,102
150580410,5464525,6420288,9714328,618131,11884813,2210570,51
151201180,5483612,6461037,9780125,620395,11944649,2222060,278
150587142,5483505,6441685,9757628,620581,11925190,2220541,89
147701288,5339589,6320978,9564502,605506,11660567,2158245,44
154659580,5656084,6567940,9946563,637690,12224024,2291652,167
145452654,5226639,6276062,9479438,594107,11502701,2117406,433
152658775,5541183,6489838,9826618,625847,12031021,2241293,97
144128225,5171852,6185217,9359069,589069,11357069,2090051,4
145663770,5243261,6247661,9456584,596328,11490922,2119750,36
148916476,5405488,6382529,9660210,612538,11788017,2187833,39
144757992,5212094,6232188,9421189,592586,11444282,2108302,155
149337669,5419972,6392846,9671540,613780,11812818,2191821,8
147961170,5351923,6340476,9595881,607149,11692399,2163549,46
149723212,5444045,6396866,9686308,617025,11840911,2203907,5
143140641,5124208,6169520,9320806,583614,11293728,2071342,165
147831282,5346030,6327887,9574490,606913,11673917,2161984,47
154137781,5630801,6569797,9949471,635191,12200598,2282444,219
144607464,5201088,6240440,9430423,591476,11441528,2105387,254
152078045,5526301,6452959,9765890,624522,11979260,2232149,17
146970188,5326152,6345120,9594358,604553,11671272,2157977,241
148914519,5392164,6361509,9627010,611364,11753673,2181989,148
147264148,5324850,6344309,9588338,604206,11669159,2156453,286
145613251,5242886,6248258,9451402,595742,11491144,2119097,31
145942837,5274574,6313721,9535254,599250,11588295,2137617,408
150223344,5451703,6402602,9689471,617255,11854305,2205996,55
141011561,5042328,6104647,9221285,575389,11146975,2037467,102
150028142,5432163,6466056,9769502,615110,11898219,2205954,689
154956515,5670002,6622153,10018966,639587,12292155,2300810,467
143763626,5176217,6221038,9403727,589141,11397255,2093357,85
145640464,5254753,6255403,9456749,596965,11510156,2122873,35
147925619,5363787,6338457,9588377,608215,11702244,2168146,14
154786590,5633302,6548660,9920251,634808,12181962,2278022,143
138199968,4926834,6023170,9091285,564288,10950004,1991753,132
155042185,5663167,6580877,9964897,638353,12244044,2291383,60
145374338,5248519,6327758,9549762,596277,11576277,2132840,706
145660235,5249309,6291007,9498575,596348,11540316,2125706,418
151562266,5505642,6457453,9782039,622671,11963095,2227204,16
150110515,5440510,6416114,9703285,615921,11856624,2201905,219
141645190,5085517,6137698,9267580,580287,11223215,2058290,243
151898556,5514068,6461411,9781653,623331,11975479,2229913,9
143649251,5155879,6205749,9375002,586715,11361628,2084535,179
155592822,5674432,6595520,9994856,639431,12269952,2297828,153
151772125,5522145,6460893,9779703,624330,11983038,2234556,87
147194823,5304848,6304404,9538868,602462,11609252,2145142,57
146978822,5310758,6323053,9563925,603051,11633811,2149545,158
150902802,5497052,6455239,9774138,621411,11952291,2225649,78
150635259,5468547,6443374,9750916,619025,11911921,2214569,241
145952786,5264071,6283418,9499265,598300,11547489,2130832,228
156324857,5723969,6616472,10031928,644855,12340441,2318497,70
148207566,5370918,6369141,9640365,608758,11740059,2175223,124
144694602,5189168,6231284,9421326,590469,11420452,2098639,133
149660884,5426956,6390981,9669800,614712,11817937,2195442,56
155969358,5688126,6607579,10010045,640757,12295705,2302861,177
147377895,5332062,6321139,9565601,605158,11653201,2156197,18
149993269,5443449,6407198,9697160,616707,11850647,2202843,101
144676263,5214589,6236123,9428897,593132,11450712,2109369,154
151425696,5493627,6465929,9781373,621085,11959556,2225393,305
146202874,5280850,6284164,9501071,600067,11565014,2136251,89
147589846,5344042,6341455,9589066,605937,11685497,2164064,161
147484497,5339931,6334967,9587364,606370,11674898,2161861,95
145678269,5251485,6247592,9443571,596837,11499077,2121910,4
152503506,5546466,6479131,9811683,626666,12025597,2242406,30
149605754,5434874,6405698,9703395,615948,11840572,2200793,78
144694064,5198477,6222281,9417302,591383,11420758,2101591,67
147656491,5338663,6345280,9585718,605944,11683943,2161959,302
151369142,5495875,6445738,9753898,621369,11941613,2223723,103
141072729,5061121,6129248,9250531,577743,11190369,2048401,209
145532379,5234199,6242145,9443225,595018,11476344,2116006,45
147732736,5359807,6358834,9619163,607971,11718641,2170808,140
148759010,5393435,6366236,9634515,611071,11759671,2181295,41
146281780,5290181,6315835,9541210,600753,11606016,2144351,387
144462846,5203818,6245251,9438759,592127,11449069,2109289,359
147010056,5299711,6297548,9531737,601014,11597259,2141925,49
146488369,5277076,6295274,9515897,598640,11572350,2133527,154
143869942,5166208,6212063,9393236,588366,11378271,2089431,136
150074180,5447414,6430478,9730509,616844,11877892,2206466,173
145373837,5231996,6248453,9435646,594980,11480449,2116268,189
148721433,5394050,6390079,9669002,611257,11784129,2184965,173
146820318,5292424,6285248,9505822,601138,11577672,2140580,48
147249622,5330216,6326462,9563242,604764,11656678,2158153,195
149041076,5386038,6381020,9652912,610122,11767058,2181032,264
143381107,5175560,6207989,9375792,589193,11383549,2093504,137
140782473,5050481,6110406,9234917,576854,11160887,2041484,20
150136666,5440179,6408573,9704241,615774,11848752,2199458,22
149896697,5438749,6397258,9680308,615821,11836007,2199112,64
148141903,5356492,6344042,9595749,607024,11700534,2166914,165
144262955,5175583,6201502,9371997,589057,11377085,2092260,89
148755029,5393794,6373021,9646686,611283,11766815,2181784,1
142285317,5094916,6148286,9284537,581129,11243202,2062136,225
151987076,5525529,6467717,9796214,624541,11993246,2236145,48
146136411,5263035,6268241,9483740,597867,11531276,2126367,34
145637564,5229611,6248850,9451526,594366,11478461,2112537,77
151265589,5489521,6433161,9734010,620860,11922682,2218125,40
144272197,5188450,6213750,9397589,590489,11402200,2097628,35
143817625,5155582,6187174,9356026,586883,11342756,2083625,108
144908979,5229925,6266490,9468408,594922,11496415,2117280,196
144007738,5168851,6190844,9361979,588479,11359695,2088373,21
149580525,5404924,6385404,9668518,611873,11790328,2186160,98
146459304,5284073,6318200,9549073,599862,11602273,2141735,395
143325456,5138991,6199955,9374098,585024,11338946,2079216,193
141800313,5078990,6139726,9276624,579079,11218716,2053968,237
146802003,5291972,6279837,9501105,600856,11571809,2139157,36
143742422,5176524,6218795,9399590,589792,11395319,2094178,123
150274985,5449048,6420746,9717385,616867,11869794,2206299,151
149805316,5454818,6413866,9708925,618410,11868684,2208907,67
144169121,5180168,6196385,9373373,589733,11376553,2094216,38
148619202,5386459,6360764,9631320,610574,11747223,2178724,31
146087447,5278303,6268162,9483387,599497,11546465,2133052,6
148851609,5386875,6350317,9613742,611048,11737192,2179500,26
149889082,5438414,6392587,9684377,615559,11831001,2198895,3
151953375,5525022,6476617,9806200,624486,12001639,2235255,129
150226937,5439721,6398821,9685613,616256,11838542,2201064,78
147866494,5332493,6323826,9573899,605356,11656319,2156328,21
151559425,5490789,6452457,9781827,620837,11943246,2221777,34
149922536,5449991,6414533,9711280,616730,11864524,2203799,24
151734113,5537426,6486423,9818282,626043,12023849,2241891,96
150906588,5471455,6460292,9775207,619103,11931747,2216785,308
146030605,5279546,6287269,9504928,599798,11566815,2137264,180
147012044,5314179,6288752,9517341,603164,11602931,2148222,24
163637687,6037198,6853774,10397298,676292,12890972,2444063,68
147802807,5350237,6329521,9573795,606648,11679758,2162768,41
145881479,5247957,6253110,9450749,596405,11501067,2120210,57
152618202,5541612,6496766,9834803,625633,12038378,2244359,277
145883375,5253491,6275317,9488217,596867,11528808,2124492,121
151092686,5494798,6447872,9765362,621176,11942670,2224364,82
147953297,5341377,6330843,9582715,606099,11672220,2159834,59
153665657,5602280,6512818,9864577,632715,12115098,2265926,16
148972040,5391719,6367998,9636930,610598,11759717,2179927,15
148446463,5381065,6362493,9623235,609768,11743558,2176771,71
145972395,5273864,6279088,9502235,599608,11552952,2133133,34
144105849,5184854,6238161,9429720,590035,11423015,2101355,325
146338269,5286364,6293102,9520925,600336,11579466,2136831,46
145988518,5268733,6270430,9477607,598543,11539163,2131943,117
145544329,5247178,6251009,9450115,597111,11498187,2122710,95
151157568,5503995,6452996,9774451,622768,11956991,2228073,28
149098767,5406332,6386432,9669816,613197,11792764,2187935,39
149743444,5421808,6379756,9655007,614240,11801564,2191701,11
148444993,5378190,6378022,9652822,609649,11756212,2179131,251
147026742,5290636,6289663,9518202,600612,11580299,2138613,62
150154799,5434530,6393098,9685804,615632,11827628,2198072,5
142940211,5131167,6167855,9310821,584740,11299022,2074190,124
148497410,5373989,6350969,9612908,608962,11724958,2173215,6
148801418,5394225,6354723,9615163,611108,11748948,2181650,30
143107383,5125774,6150526,9292404,583937,11276300,2071421,56
150493197,5476785,6432660,9738043,619305,11909445,2215181,26
143477789,5165880,6199350,9370387,588333,11365230,2089033,112
153373635,5578767,6511860,9865953,629785,12090627,2256247,101
145575781,5245572,6300883,9510409,595912,11546455,2126953,511
153047542,5568406,6516589,9864328,628821,12084995,2254370,130
148668095,5353558,6361486,9636355,607125,11715044,2165341,8
145851914,5253723,6278499,9487007,596506,11532222,2125770,215
148421900,5385021,6378943,9649510,610672,11763964,2180666,211
149256475,5388127,6370642,9641330,610387,11758769,2177290,62
148958119,5399697,6390877,9673562,612017,11790574,2186131,153
151650962,5477455,6445160,9760351,619432,11922615,2216838,181
151445268,5498584,6448345,9763759,622070,11946929,2224054,12
149890290,5444189,6410239,9699148,616376,11854428,2204720,97
147170515,5307512,6344111,9592249,601930,11651623,2149856,333
147524444,5310260,6325103,9568401,602520,11635363,2148908,199
146148721,5265623,6267051,9474040,598430,11532674,2129611,75
147918184,5354813,6345183,9597895,607179,11699996,2166782,138
150744890,5469798,6442288,9752492,619016,11912086,2212625,92
145508482,5240249,6271702,9488330,595574,11511951,2121413,188
147010555,5297740,6294245,9516225,601845,11591985,2142681,89
144399118,5184664,6198070,9367174,589660,11382734,2094120,83
149583757,5436600,6422283,9713114,615617,11858883,2199475,107
152752418,5548421,6500798,9852166,626776,12049219,2246245,110
145693156,5242955,6230378,9420731,596026,11473333,2117411,1
151186888,5502115,6447023,9755180,622453,11949138,2225141,52
144648128,5206358,6213995,9393121,591825,11420353,2102826,4
147002443,5285600,6284721,9517111,599995,11570321,2135850,7
146446381,5277144,6293462,9510678,599510,11570606,2136308,234
145994760,5268667,6273978,9490213,598254,11542645,2130565,49
151350445,5505391,6446571,9754932,622964,11951962,2228010,30
143677405,5165159,6185211,9350454,588495,11350370,2087564,44
144550910,5222843,6256516,9454480,593899,11479359,2113044,155
146331298,5281032,6303436,9519311,600104,11584468,2139255,310
146488356,5289515,6294349,9522777,600028,11583864,2139120,49
146321076,5286809,6301994,9529476,600479,11588803,2139053,138
145840106,5268310,6263999,9470539,598295,11532309,2128905,11
146277469,5270678,6268392,9478960,598512,11539070,2130176,77
146597345,5288413,6310146,9539983,600803,11598559,2141460,289
146445821,5295871,6343117,9575997,600979,11638988,2149227,534
145901881,5261456,6280713,9491303,597752,11542169,2129265,262
148472130,5384023,6392601,9662030,609940,11776624,2180163,310
149566740,5425446,6383432,9658402,614580,11808878,2193432,10
152760054,5563270,6494779,9836065,628392,12058049,2250015,8
149036617,5392126,6369309,9644504,611302,11761435,2180678,14
153220105,5580153,6513723,9859121,629364,12093876,2258249,138
148570932,5383239,6378114,9648428,609812,11761353,2179887,209
151945829,5532259,6476397,9804130,625205,12008656,2238599,99
145173642,5240774,6277852,9484277,595300,11518626,2124314,331
147199281,5304795,6293512,9520044,602327,11598307,2143948,94
151073023,5483742,6434055,9740693,620612,11917797,2217930,18
144291301,5188373,6208312,9387996,590452,11396685,2097480,32
145987229,5279218,6290353,9513334,599551,11569571,2134409,99
147732723,5338865,6337893,9589279,605692,11676758,2158978,66
145704170,5246143,6269556,9474230,596016,11515699,2124828,278
141015165,5042343,6093426,9205204,575711,11135769,2037794,34
145066761,5226253,6253274,9453816,594544,11479527,2113976,149
153365682,5583858,6518648,9858204,630066,12102506,2257707,162
147585645,5333983,6311010,9545778,605216,11644993,2156000,14
148263578,5364198,6342670,9597172,608499,11706868,2168972,30
149326234,5404317,6379366,9652149,612474,11783683,2185526,67
151340410,5503845,6442655,9754180,622711,11946500,2226487,8
154775765,5614678,6543595,9923412,632917,12158273,2270033,73
143935705,5155194,6193151,9368787,586718,11348345,2082722,17
141605296,5080769,6190861,9337725,579976,11271630,2063058,607
144459555,5190618,6219995,9405948,590487,11410613,2098935,83
147773417,5333151,6326133,9576407,604832,11659284,2155453,19
154415324,5627068,6549263,9921351,635062,12176331,2278635,73
149164395,5392163,6358983,9623224,611552,11751146,2180242,29
148668790,5358302,6350017,9611906,607120,11708319,2166600,122
152497229,5551924,6486749,9819671,627637,12038673,2247203,16
144537029,5197385,6216585,9399813,591819,11413970,2101028,55
144455629,5203267,6221051,9406391,592285,11424318,2105216,92
147223513,5309105,6304852,9541534,602824,11613957,2146825,45
149713118,5416160,6367537,9631850,613175,11783697,2187649,34
152759379,5550193,6494635,9826255,626534,12044828,2246183,198
147214374,5296484,6278703,9500851,600727,11575187,2138171,4
150584835,5456173,6414735,9709261,617452,11870908,2207168,56
144257520,5176022,6205065,9383113,589086,11381087,2090209,65
154568698,5621632,6524286,9875992,633939,12145918,2271561,24
142940068,5130804,6180088,9352707,584879,11310892,2074520,14
149068061,5389428,6371778,9633680,610657,11761206,2180858,231
148134949,5356357,6338402,9587723,607849,11694759,2167708,127
146233014,5286109,6285367,9511671,600337,11571476,2139138,58
144829367,5222504,6238876,9431880,594526,11461380,2111761,32
142141779,5102380,6164313,9318986,581650,11266693,2063926,115
147364981,5351627,6343816,9593985,607736,11695443,2166538,74
144823858,5219045,6246112,9441121,593302,11465157,2112376,204
149536963,5430606,6393629,9674977,615280,11824235,2197362,105
148953801,5407961,6370941,9644662,612675,11778902,2186597,33
145533734,5241949,6257156,9457910,595793,11499105,2120056,144
149438005,5406821,6393388,9677663,612590,11800209,2189160,198
141488434,5065318,6114236,9237416,577920,11179554,2044941,7
143711945,5147374,6173050,9332084,586651,11320424,2079490,14
148101707,5354743,6344055,9600251,607054,11698798,2165708,35
152371346,5549848,6470687,9794798,626921,12020535,2244297,27
150553247,5459427,6433845,9737168,617611,11893272,2211004,196
148140427,5344157,6337109,9588028,606288,11681266,2160887,103
144522813,5199927,6208289,9383388,591480,11408216,2101135,46
150601727,5480810,6452460,9772285,620674,11933270,2220451,131
146781821,5278537,6321317,9551549,599441,11599854,2139969,463
148050315,5342266,6346511,9603233,605906,11688777,2161991,157
145509182,5234399,6255278,9462321,595289,11489677,2118947,188
143518614,5158801,6199358,9363473,587462,11358159,2084879,131
145490313,5246365,6254646,9458518,596705,11501011,2121731,70
146290497,5284861,6306293,9538571,599939,11591154,2138894,152
148600182,5374517,6350684,9610165,609632,11725201,2174085,52
146871272,5274115,6282054,9496434,598519,11556169,2129934,112
139988295,5006209,6073991,9169142,572158,11080200,2023002,133
144963629,5222924,6228989,9412251,593958,11451913,2110182,62
145837701,5249464,6247671,9441765,597021,11497135,2121812,37
147052883,5313110,6306115,9536548,603572,11619225,2149759,40
150101096,5439590,6401918,9693305,615738,11841508,2200243,12
151189268,5480539,6448265,9765306,619958,11928804,2219793,147
149614774,5428014,6425111,9720560,614843,11853125,2199992,356
150879728,5489781,6439767,9749184,621420,11929548,2222097,14
146048924,5250068,6261926,9470542,596316,11511994,2120355,33
154187461,5628415,6554175,9925649,634962,12182590,2278462,178
149494536,5410043,6399713,9688954,612269,11809756,2187420,68
145076281,5225449,6239139,9433513,594455,11464588,2113255,89
149953207,5446633,6425248,9713096,616646,11871881,2206370,294
146300254,5282685,6289840,9514785,599614,11572525,2134794,11
158108317,5806967,6670660,10111369,653071,12477627,2351089,80
148022527,5345964,6320359,9560975,606315,11666323,2161063,37
144532368,5201186,6241315,9429347,591521,11442501,2106287,277
142146752,5104165,6145975,9289755,582073,11250140,2064742,192
148462944,5365338,6336763,9584376,608357,11702101,2169814,109
145574754,5252652,6265895,9478749,597134,11518547,2123426,14
140347132,5026101,6098429,9212504,574250,11124530,2033127,225
145359244,5252203,6251810,9451497,597087,11504013,2125532,72
142418289,5105661,6164238,9304624,581818,11269899,2064953,181
141987933,5070041,6138952,9270359,578366,11208993,2049235,173
141084761,5048046,6131937,9263060,576222,11179983,2044014,234
147983577,5347122,6343014,9598575,606619,11690136,2162466,78
152024128,5543294,6481398,9815486,626669,12024692,2244028,10
152709028,5554091,6496490,9838652,627995,12050581,2247689,89
150852194,5486903,6448004,9761197,620777,11934907,2223158,163
148391600,5381411,6359216,9625809,610325,11740627,2176878,12
154034422,5600792,6518969,9881116,632240,12119761,2265535,3
142957945,5123212,6210697,9374482,583605,11333909,2077005,531
145650464,5241614,6269002,9481948,595508,11510616,2121002,116
149380385,5416537,6395151,9677194,613812,11811688,2193307,103
152828974,5558224,6512175,9855108,627789,12070399,2251122,275
148958331,5408819,6394282,9676295,613038,11803101,2188482,34
142211597,5095540,6145317,9292141,581393,11240857,2059532,40
147258399,5311977,6301389,9529663,603157,11613366,2146674,74
145891592,5261785,6281083,9505881,597876,11542868,2127588,30
149578437,5425210,6379877,9645977,614623,11805087,2193616,16
146325644,5294099,6302089,9521242,601067,11596188,2140812,198
139829245,4992266,6056482,9147740,571036,11048748,2017614,67
147759024,5340580,6326436,9562445,606079,11667016,2159202,53
151596024,5503826,6485312,9819156,622107,11989138,2231180,296
150258791,5438793,6412227,9701804,615777,11851020,2200643,144
146265243,5262046,6304759,9526415,597490,11566805,2132393,351
152660716,5553822,6509942,9853312,627621,12063764,2251131,297
144790160,5222716,6253704,9450015,593974,11476420,2113578,227
149151728,5413040,6372123,9647580,613292,11785163,2188329,31
148692630,5348586,6348074,9608872,606278,11696660,2162991,206
143167146,5149213,6178709,9346566,586818,11327922,2082696,49
146537123,5281374,6303458,9531456,599166,11584832,2135450,152
147664004,5331418,6310026,9545885,605195,11641444,2154898,32
151116223,5485132,6440840,9749929,620519,11925972,2220163,110
148623300,5389624,6365646,9635013,610630,11755270,2180283,65
151895310,5535100,6485565,9815905,625765,12020665,2240479,127
152457552,5546981,6547731,9887580,626395,12094712,2254269,745
147400822,5313856,6300045,9530564,603128,11613901,2146018,7
149865629,5420436,6395980,9670341,613648,11816416,2194181,221
149246319,5408260,6373950,9646628,612359,11782210,2187375,28
146049974,5285161,6282965,9501878,600859,11568126,2138200,66
149510227,5418478,6394687,9670742,614119,11813165,2193470,127
142958882,5158720,6201436,9372021,587476,11360156,2085924,97
147966042,5362858,6339171,9589247,608218,11702029,2168654,42
152369851,5542961,6489613,9827277,626510,12032574,2244105,89
146181967,5271834,6277156,9492380,598604,11548990,2132265,97
153021533,5572312,6507666,9858545,629520,12079978,2255226,64
146504971,5280840,6296791,9520076,599725,11577631,2136689,218
145851030,5274386,6265787,9478320,599550,11540173,2133271,19
148043352,5348978,6339881,9595386,606438,11688859,2164711,120
141726594,5070007,6127736,9259963,578472,11197743,2049756,82
146416522,5261300,6275816,9491431,597635,11537116,2127217,125
146050976,5265125,6317023,9531298,598043,11582148,2136113,627
145828618,5247274,6251091,9454927,595886,11498365,2119824,52
148896110,5409524,6395229,9689260,613099,11804753,2189991,31
143732094,5151290,6211945,9388564,586715,11363235,2085713,298
147152345,5312421,6325698,9555365,602498,11638119,2150261,257
153549846,5598143,6515794,9874762,632070,12113937,2265417,5
151224048,5490633,6438178,9746646,621048,11928811,2220127,39
145383443,5260804,6256679,9455806,597638,11517483,2126508,47
150984271,5487522,6463764,9793516,620716,11951286,2222010,114
146438242,5280932,6296748,9520503,599769,11577680,2136741,203
150868145,5483097,6434675,9737081,620111,11917772,2220020,153
145489408,5241659,6263935,9476945,595964,11505594,2120225,95
155451992,5681667,6581720,9971284,640569,12263387,2298281,10
142322263,5085137,6123830,9259925,579467,11208967,2052208,27
146012979,5278833,6275791,9487612,600185,11554624,2135375,81
148230700,5354303,6336215,9591424,606956,11690518,2164490,45
152165171,5553220,6514049,9857267,627843,12067269,2251722,293
149224854,5397211,6364350,9637595,611683,11761561,2182993,24
148114097,5346718,6318233,9560392,606293,11664951,2160442,15
148140571,5362482,6354479,9620483,608158,11716961,2170751,43
151208384,5505839,6445114,9752873,622823,11950953,2227731,97
152054780,5517533,6457291,9775537,623826,11974824,2230929,56
156616322,5748344,6691917,10134261,647211,12440261,2334027,497
144288579,5200546,6217307,9400370,591576,11417853,2103015,37
145037125,5225944,6251528,9452212,594208,11477472,2114217,160
151600625,5526594,6466564,9787767,624946,11993158,2236646,39
154235452,5625462,6551284,9926166,634399,12176746,2276255,51
150314835,5463015,6417061,9712095,618523,11880076,2209378,5
143289112,5138125,6187625,9352624,585312,11325750,2078389,124
150184125,5436636,6394851,9687032,615649,11831487,2198925,12
144583554,5203370,6238325,9430675,592372,11441695,2106207,170
149598138,5418154,6395379,9682890,613285,11813533,2192757,143
142165621,5106572,6184511,9337838,582138,11291083,2070040,417
145414104,5211542,6238623,9435884,592612,11450165,2106422,161
144416945,5201257,6227406,9412294,591870,11428663,2103326,43
146191125,5293520,6309348,9548860,601436,11602868,2142356,24
149384847,5396552,6389224,9675091,611202,11785776,2184258,147
144605919,5196612,6239461,9438066,591175,11436073,2102033,63
143963076,5176736,6201171,9369481,589549,11377907,2091432,88
141158919,5064730,6169113,9310387,577605,11233843,2052919,453
144577986,5206895,6237826,9429351,591777,11444721,2105133,96
146083772,5262628,6298524,9521969,597760,11561152,2131817,309
146812137,5295059,6292493,9523535,601240,11587552,2141088,35
150934635,5486556,6424796,9724295,620969,11911352,2219247,37
144137562,5162908,6203435,9381262,588020,11366343,2087684,163
151493041,5506714,6455176,9775022,622621,11961890,2227591,61
145602960,5244601,6269746,9481190,596359,11514347,2121458,5
142692725,5128850,6167198,9316239,585073,11296048,2075810,184
148756181,5371748,6392098,9664543,608996,11763846,2178547,445
145258262,5232572,6235340,9433379,595334,11467912,2115305,8
148307746,5351604,6359670,9626090,606664,11711274,2164861,166
153878969,5622942,6532022,9883275,634616,12154964,2274433,108
148027106,5373014,6340872,9598973,609706,11713886,2175264,35
147063207,5315468,6331371,9575634,603615,11646839,2151765,159
148646920,5367764,6353163,9615194,608223,11720927,2171314,108
144173218,5177974,6228068,9411990,589268,11406042,2094120,162
141661454,5072523,6138570,9272650,578667,11211093,2050893,121
149232727,5418768,6400333,9685919,613544,11819101,2192156,86
152763778,5551378,6490960,9834783,627187,12042338,2245223,10
141707919,5090005,6150922,9291749,580506,11240927,2060652,184
152461827,5558300,6515306,9865184,628020,12073606,2252804,260
153538327,5596535,6524535,9879849,631811,12121070,2264938,118
148781630,5384366,6379483,9658421,610123,11763849,2178455,87
142564781,5109165,6148977,9293547,582715,11258142,2065071,88
142088699,5091279,6146300,9288597,580929,11237579,2057218,39
143166689,5141872,6204368,9381077,585738,11346240,2080351,130
158859357,5830648,6740431,10211189,655286,12571079,2367434,475
144037877,5166175,6218472,9385101,588065,11384647,2090539,353
144747422,5206638,6222635,9415734,591971,11429273,2104447,63
148048577,5351318,6341155,9590075,606806,11692473,2163024,46
151831238,5493737,6451290,9768708,620823,11945027,2220616,74
143788802,5183061,6202839,9379420,590309,11385900,2097170,21
146485108,5286411,6315233,9540194,600440,11601644,2140388,257
148658843,5397846,6367912,9633929,612125,11765758,2186295,142
149410212,5413910,6377174,9650750,613036,11791084,2188634,40
142022902,5103447,6173254,9322277,582253,11276701,2067212,306
145534608,5229432,6232172,9424811,594603,11461604,2112539,42
157082567,5772047,6663373,10095774,649882,12435420,2338994,137
156941308,5741456,6658396,10091909,646421,12399852,2327648,289
142951424,5128871,6181354,9346375,584253,11310225,2072496,65
146014632,5283790,6293643,9522893,601001,11577433,2138363,51
148880929,5412928,6393248,9679756,613488,11806176,2192566,111
143745086,5170552,6191551,9353641,588643,11362103,2089228,37
144502962,5198949,6220213,9393920,591650,11419162,2102660,204
150640933,5460193,6430193,9734806,618223,11890386,2209706,140
146865437,5294676,6287894,9514377,601431,11582570,2139673,47
151080686,5484747,6434816,9747383,620889,11919563,2221985,122
144750835,5203940,6219803,9408194,592199,11423743,2103883,60
149316571,5421273,6386715,9669475,614015,11807988,2192860,55
147030775,5313512,6326376,9578308,603255,11639888,2148812,28
147800565,5344537,6321293,9562674,606640,11665830,2160640,15
148257011,5357709,6347031,9596341,607492,11704740,2168449,189
146499293,5263096,6289856,9506894,597842,11552952,2129441,229
151021260,5497725,6454619,9775481,621921,11952344,2228114,216
144575497,5196819,6225230,9411937,591705,11422049,2103474,139
144445226,5186769,6213622,9400727,590095,11400391,2097386,75
150657928,5457429,6438644,9741049,617726,11896073,2212295,382
154232339,5631476,6573021,9949747,635205,12204497,2284109,337
141524281,5077159,6133685,9270104,579308,11210844,2050196,5
145118635,5218962,6224922,9411187,593853,11443884,2108917,22
144912990,5234593,6259774,9449105,594979,11494367,2119026,203
146805530,5308433,6308885,9549066,603012,11617318,2147706,58
149644482,5410803,6378885,9657389,612879,11789688,2187396,34
150817022,5468641,6457210,9755642,618598,11925851,2218753,508
152806742,5558522,6487264,9825251,627750,12045786,2248056,92
147625391,5330145,6321185,9567572,604805,11651330,2155141,21
148275251,5368674,6356180,9615105,608833,11724854,2172698,228
154623070,5625625,6550747,9925937,634137,12176372,2275912,137
148639675,5380440,6361383,9635107,609909,11741823,2176649,13
145989342,5266238,6266161,9478084,598394,11532399,2129518,57
148613755,5379501,6368007,9640232,610070,11747508,2176825,84
151271125,5495774,6476555,9809241,622118,11972329,2226408,149
151875499,5498350,6470412,9797059,621455,11968762,2226741,219
146538549,5280652,6288601,9515030,600139,11569253,2136351,121
151857532,5528671,6472261,9797309,625043,12000932,2236740,80
148996215,5370953,6334695,9586897,609124,11705648,2169852,19
148476122,5354117,6343492,9600187,607077,11697609,2165748,149
153440000,5576986,6545145,9904962,630111,12122131,2262746,472
149170393,5386415,6369582,9638021,610666,11755997,2179094,162
153252023,5582632,6500380,9851364,630122,12083012,2258120,7
147540595,5332822,6311442,9547098,604631,11644264,2154634,41
151107895,5480834,6451850,9766542,620022,11932684,2220624,249
148597731,5373044,6350094,9609235,609039,11723138,2173097,1
145005730,5215080,6244621,9444164,592483,11459701,2109000,134
149123482,5402924,6379605,9650119,612342,11782529,2185927,145
150263368,5442044,6405169,9693612,616493,11847213,2202851,106
153277032,5597697,6524668,9880610,632398,12122365,2268263,196
148051774,5353044,6334262,9587761,606914,11687306,2163784,8
148996960,5412458,6379909,9651790,613466,11792367,2190277,44
154416269,5641305,6554395,9945088,636478,12195700,2284047,6
152946207,5559466,6499786,9848585,628293,12059252,2250518,84
148433277,5379540,6367758,9633416,609778,11747298,2175841,35
152348226,5557162,6489520,9826087,628330,12046682,2249606,38
151091365,5495022,6450338,9765853,621276,11945360,2222463,80
143819463,5160284,6196281,9369603,587564,11356565,2084926,11
144023409,5168512,6236495,9416547,588307,11405007,2094232,487
154315165,5642291,6588290,9970932,636386,12230581,2287747,324
150103551,5442052,6396415,9683800,616244,11838467,2199444,15
146633488,5295516,6297876,9531688,601324,11593392,2141397,21
145506053,5255525,6285617,9500229,596954,11541142,2127680,221
151118662,5494654,6471968,9798065,621339,11966622,2225723,156
146557873,5297002,6311853,9545431,601478,11608855,2144779,210
143197784,5140535,6176143,9336972,585977,11316678,2079579,134
146131508,5283396,6284536,9504295,600332,11567932,2138194,86
148785599,5382246,6353125,9619677,609896,11735371,2177398,28
147372310,5332216,6319404,9563627,605567,11651620,2157382,49
147836814,5344715,6322327,9567726,606888,11667042,2160802,6
142841456,5125563,6151099,9294404,584270,11276662,2070062,16
146476234,5287385,6320430,9550809,600315,11607815,2142176,318
145595374,5239030,6243123,9446055,595672,11482153,2117196,5
149902665,5441941,6406084,9699780,616746,11848025,2202932,84
145877227,5247600,6259210,9468627,596648,11506810,2121638,109
149758266,5426228,6398245,9683919,614633,11824473,2195956,137
150303763,5453077,6420633,9718232,617231,11873710,2207817,132
148701274,5380047,6363376,9619143,609521,11743423,2176674,173
146576582,5268459,6283344,9505485,598083,11551803,2128955,90
149709233,5412669,6373221,9651935,613243,11785890,2187918,15
143784341,5158269,6198970,9372762,587549,11357239,2086765,155
144794568,5227181,6246652,9445265,594714,11473833,2114685,113
159720211,5866128,6718155,10184484,658820,12584283,2374752,28
149356891,5411456,6383119,9654755,612969,11794575,2188607,47
153123489,5577292,6491318,9835418,630388,12068610,2256749,6
150391513,5472230,6422865,9726865,619418,11895095,2213921,18
142272513,5084541,6136318,9276530,580167,11220859,2053945,27
146240531,5286220,6300692,9520642,600851,11586912,2138040,86
143687126,5166105,6189481,9361967,588246,11355586,2089065,1
147753998,5339919,6350508,9607008,605375,11690427,2160724,127
145424335,5236691,6254017,9463399,595609,11490708,2117391,9
148073105,5370767,6375972,9644565,609337,11746739,2179008,365
148466644,5367472,6363090,9615922,608752,11730562,2174895,254
152878871,5569710,6551008,9900046,628790,12120718,2260314,614
147361661,5309851,6297638,9532744,602659,11607489,2146887,19
150865637,5478272,6445551,9759471,620255,11923823,2218906,117
152069217,5519157,6464150,9783917,623928,11983307,2232103,124
151952055,5510036,6457485,9778294,622723,11967521,2229164,36
151854065,5525707,6473313,9802471,624689,11999020,2236873,67
150273431,5441914,6419129,9716872,615859,11861043,2201431,72
152771690,5566586,6507069,9852484,629285,12073655,2254403,145
145430353,5230607,6239918,9435528,594730,11470525,2113805,73
146904665,5297878,6296578,9522689,601458,11594456,2142233,67
144041682,5190499,6213531,9396760,591066,11404030,2099229,37
148779422,5378889,6345913,9602186,610018,11724802,2174858,47
145919037,5257565,6265521,9475928,597120,11523086,2124651,5
147086217,5294701,6293624,9524078,600710,11588325,2140873,105
147105786,5298170,6327229,9563195,601336,11625399,2146097,385
148759651,5387936,6377191,9646438,610574,11765127,2179729,99
141215827,5061565,6135230,9261967,577643,11196795,2048901,230
142504437,5108300,6171549,9329431,582254,11279849,2064842,101
153781270,5606043,6539242,9902929,632641,12145285,2271107,202
150058064,5430309,6405693,9695491,614935,11836002,2197934,164
147014018,5321246,6317499,9562370,604278,11638745,2154203,63
148286353,5346293,6334410,9591438,606116,11680703,2160859,34
152956717,5574184,6520064,9881365,629500,12094248,2257427,92
149762395,5434868,6391670,9674953,615654,11826538,2197802,62
148634730,5383788,6366439,9634407,610236,11750227,2177506,22
145790098,5247632,6269267,9473530,596712,11516899,2125563,296
150002702,5439837,6395609,9677551,616087,11835446,2199636,14
140413140,5029959,6116369,9238946,574279,11146328,2033803,188
147849091,5351436,6348121,9609701,606957,11699557,2164614,27
148966629,5386122,6377973,9648097,610266,11764095,2180496,213
143585895,5175777,6213435,9403791,589333,11389212,2093399,4
149144906,5402275,6413778,9700537,611695,11816053,2190556,423
152763040,5556020,6482103,9824833,628022,12038123,2247965,27
148055274,5354935,6359997,9619309,607261,11714932,2168055,247
154206293,5610876,6526391,9887047,633253,12137267,2268509,15
152893261,5584776,6509409,9854690,630912,12094185,2261501,51
150114513,5455064,6416196,9715026,617765,11871260,2210479,127
144283453,5181326,6198915,9366322,589882,11380241,2091587,12
151336775,5478057,6430866,9744173,619455,11908923,2215010,82
151804767,5529482,6483918,9811219,625105,12013400,2239300,134
143841056,5165390,6247501,9426286,587717,11412891,2094800,579
146174029,5261628,6271615,9480540,597952,11533243,2128700,206
155738180,5699288,6596410,9987263,641915,12295698,2306897,124
143688478,5160328,6183027,9349755,588025,11343355,2086210,70
154050859,5608078,6532959,9897824,632875,12141037,2269672,72
148527702,5366876,6347989,9608675,608101,11714865,2170246,74
146688048,5284375,6374066,9616094,599967,11658441,2148169,838
148042091,5344467,6341575,9596171,606485,11686042,2161908,99
145471012,5229637,6235126,9425797,594412,11464763,2112872,19
151788897,5516487,6463267,9786022,623748,11979754,2232924,140
149407506,5413789,6408324,9694891,612831,11822113,2189993,133
146027212,5272353,6294905,9520386,599081,11567258,2134913,184
146930548,5301254,6297990,9523094,601883,11599244,2144445,148
150879412,5479782,6446586,9757997,619656,11926368,2217784,170
149411078,5401460,6397495,9684898,611607,11798955,2186895,118
148682948,5368490,6347203,9604894,608421,11715693,2170263,97
147307629,5309306,6298242,9528268,602948,11607548,2146986,45
150419347,5455692,6450518,9757073,617576,11906210,2211739,356
147543720,5321867,6326585,9559251,603547,11648452,2153196,238
147635489,5325923,6359705,9619914,604035,11685628,2158197,334
141591723,5076992,6120097,9249960,578910,11197089,2050613,16
146516170,5282319,6275874,9484732,599651,11558193,2133596,97
148467181,5381608,6367043,9633055,610487,11748651,2178595,61
143778823,5154403,6185773,9345140,587113,11340176,2083449,66
147504024,5323563,6310090,9544693,604456,11633653,2154226,122
139684625,4979971,6048875,9137572,569433,11028846,2010923,85
149476094,5404463,6393530,9672189,611978,11797993,2187649,204
147520517,5327263,6333149,9584345,604509,11660412,2155755,121
151493025,5520589,6457368,9776197,624575,11977957,2234468,37
146072827,5289101,6291694,9514566,600739,11580795,2139558,81
152181790,5513320,6493139,9824899,622916,12006459,2235511,480
149138341,5413393,6380672,9658907,613908,11794065,2191435,33
145727249,5260963,6295679,9520385,598044,11556642,2131711,257
143138029,5142305,6167885,9323958,585956,11310190,2078473,12
146613593,5297334,6297939,9525868,601753,11595273,2143704,117
144018092,5171779,6211451,9386706,588608,11383230,2092882,223
147436138,5337201,6319039,9561817,605535,11656240,2158070,59
150152532,5450079,6405733,9696050,616595,11855812,2201985,6
146927424,5318596,6305098,9536325,603815,11623694,2149005,30
145986633,5248584,6238436,9433647,596833,11487020,2121276,52
149306696,5417367,6386198,9664295,613744,11803565,2192059,142
149078255,5408855,6384357,9660435,612735,11793212,2187219,55
144714834,5198259,6219171,9405843,591412,11417430,2100209,54
144801212,5205876,6234420,9428016,592190,11440296,2106077,127
142372501,5091253,6135581,9271975,580231,11226834,2057078,63
149275157,5406734,6373873,9645891,612455,11780607,2186750,49
149709774,5432559,6404431,9695739,614898,11836990,2198006,87
149971460,5436088,6409044,9704354,615439,11845132,2198820,81
146753494,5284827,6281389,9503069,600241,11566216,2137691,95
152885190,5558275,6505628,9854044,628032,12063903,2249101,64
142550965,5123225,6156905,9300427,583699,11280130,2069591,61
145776861,5243775,6240903,9444237,596356,11484678,2119105,1
152207724,5546719,6480921,9816340,626903,12027640,2245843,107
147198869,5335323,6324259,9567317,605399,11659582,2158397,45
151154005,5509592,6480404,9790525,622992,11989996,2233119,343
153628687,5602221,6508839,9853632,632364,12111060,2265739,32
148669454,5381263,6352497,9612482,609678,11733760,2173952,31
141384764,5058477,6120207,9252076,576960,11178684,2043689,9
145223386,5246614,6258468,9473060,597214,11505082,2123339,32
150018700,5435747,6393711,9680363,615356,11829458,2197406,51
148648116,5390687,6403782,9676812,610669,11794469,2184765,406
146416938,5266623,6263467,9476860,598657,11530090,2128004,1
144372357,5178281,6199411,9372420,589740,11377692,2093482,47
144289847,5166648,6185594,9358667,588452,11352242,2088171,39
145953656,5267045,6298338,9510880,598056,11565383,2131184,290
153704922,5596146,6518265,9875651,631518,12114411,2263681,18
151436418,5516936,6455860,9775894,624011,11972796,2232740,43
151526322,5496819,6464536,9779157,621515,11961355,2225154,197
149628773,5403710,6389559,9669344,611603,11793269,2185360,229
144451026,5198702,6214606,9394020,591647,11413308,2100682,34
152221273,5530399,6485116,9816082,624808,12015515,2239322,139
152788637,5559358,6511041,9861697,627880,12070399,2250298,165
142021383,5100448,6147225,9280434,581607,11247673,2062194,108
144267433,5196772,6208883,9383224,591584,11405655,2100688,29
143165338,5132534,6164895,9323898,584663,11297429,2074107,17
149639348,5429550,6401464,9685909,614800,11831014,2196681,30
146996389,5297123,6292333,9519998,601415,11589456,2141313,33
148894975,5377284,6401787,9681701,608745,11779071,2178526,440
146991610,5317689,6401641,9656849,603358,11719330,2163935,917
146204633,5290409,6289912,9510639,600982,11580321,2139401,5
148809460,5373287,6351842,9612015,609021,11725129,2171598,10
145420737,5230390,6256288,9454846,594798,11486678,2115100,154
147919558,5334658,6319386,9558251,605005,11654044,2155852,78
149152326,5409257,6413074,9706789,612787,11822331,2193832,294
143986502,5178589,6210619,9390641,589303,11389208,2094853,142
149783045,5421102,6369137,9639692,613964,11790239,2190090,59
143604433,5143260,6180051,9341871,585908,11323311,2079910,126
148905873,5418700,6409024,9703304,614074,11827724,2196302,91
148923545,5390533,6354417,9616042,610890,11744950,2179158,32
148088960,5362744,6354449,9610812,608150,11717193,2170382,142
145579853,5247010,6268372,9478917,596497,11515382,2122232,122
145419985,5236818,6263818,9471317,595388,11500636,2119767,210
149410319,5432696,6417940,9700957,615594,11850636,2200890,257
148361452,5378704,6351183,9618724,609844,11729887,2176209,32
150587291,5463074,6432926,9731133,617814,11896000,2212944,265
156406940,5726414,6633915,10051357,644697,12360329,2317969,145
151579229,5518926,6457807,9778284,624095,11976733,2231491,15
147409350,5328215,6325362,9565043,604589,11653577,2156118,61
143866235,5163809,6213228,9392382,587534,11377037,2088035,177
147152805,5325651,6316438,9563309,604627,11642089,2155678,78
142004691,5096245,6163519,9307655,580790,11259764,2062018,317
143528810,5148427,6177927,9334256,586069,11326354,2079719,68
150140548,5424676,6416197,9715973,613528,11840873,2194357,128
145814942,5263049,6275746,9488645,598357,11538795,2129463,97
146901594,5296791,6288821,9502386,601072,11585612,2140727,61
148870832,5373749,6341435,9591892,608667,11715184,2171845,51
148172193,5370024,6350569,9608720,608824,11720593,2172945,150
146374191,5276135,6304494,9543680,599623,11580629,2137220,218
152692898,5549387,6481655,9818040,626631,12031042,2245228,98
144675016,5218846,6238794,9431135,593547,11457640,2110084,99
141966851,5092654,6136654,9271256,580791,11229308,2058741,71
151068807,5491390,6443068,9755292,621517,11934458,2221938,44
148735940,5399637,6369604,9639532,612226,11769241,2185123,9
149908305,5422728,6402372,9684125,614019,11825100,2194607,183
145670279,5246941,6262516,9472722,596219,11509457,2121276,66
152742481,5558229,6501477,9832917,627459,12059706,2250647,263
144561037,5201424,6219148,9398446,591520,11420572,2103188,79
149854944,5445898,6413641,9712004,616686,11859539,2203712,21
155201591,5674747,6573430,9955163,639444,12248177,2295647,48
148808011,5373510,6366085,9631447,609289,11739595,2174420,184
148836049,5402224,6386685,9665208,612202,11788909,2185829,137
152288299,5543078,6493530,9835700,626767,12036608,2245666,187
150192823,5443492,6411450,9703152,616154,11854942,2203412,221
147346090,5317035,6301266,9536613,603215,11618301,2149094,19
149920337,5453994,6408074,9693411,617888,11862068,2208251,75
146829770,5279656,6267602,9485552,599861,11547258,2133796,36
149336569,5432483,6392025,9666945,615223,11824508,2198532,71
152327974,5532441,6466490,9793691,625506,11998931,2238889,96
149187275,5408199,6377495,9646731,612755,11785694,2186689,86
147123329,5313298,6307852,9538242,603639,11621150,2149806,59
146192738,5273814,6286046,9513284,598502,11559860,2131861,62
148267573,5354435,6374973,9634856,606903,11729408,2169526,436
142653742,5122099,6168273,9317678,584015,11290372,2072418,148
143177405,5133098,6162075,9308962,584617,11295173,2074354,77
145762351,5239912,6262621,9472724,595095,11502533,2119938,179
147251580,5325695,6341494,9592287,604363,11667189,2158597,311
150501148,5443638,6406010,9699171,615495,11849648,2201329,54
153209111,5580105,6528739,9879313,630323,12108844,2260612,203
147573738,5342016,6332394,9579476,605813,11674410,2162220,180
148572003,5369242,6362680,9641500,608973,11731922,2171862,16
144326812,5188259,6215116,9397355,590184,11403375,2098083,148
147234328,5317805,6327604,9577807,603251,11645409,2150234,106
148859521,5398229,6367405,9633538,612087,11765634,2183564,43
154019792,5613734,6537464,9901742,633522,12151198,2271647,100
148101570,5343313,6326357,9577751,605886,11669670,2159330,57
151349705,5493012,6446870,9760432,621289,11939882,2222673,54
154784832,5655026,6578167,9966214,637844,12233193,2291808,156
146847605,5313730,6300548,9523908,602998,11614278,2148285,74
141341182,5062830,6118878,9249391,577845,11181708,2046346,20
149486256,5427875,6413188,9700353,614599,11841063,2198751,267
148238987,5374180,6350143,9610657,609787,11724323,2175002,62
148820387,5377331,6362766,9631867,609806,11740097,2175264,57
153306863,5581582,6507174,9855821,630059,12088756,2260166,106
147074206,5324454,6309799,9538872,604247,11634253,2153287,156
150037095,5433445,6399046,9677165,615631,11832491,2198618,131
150537712,5449505,6421006,9716543,616912,11870511,2205141,183
151389441,5498944,6465008,9786320,621403,11963952,2225423,162
148078687,5367770,6376717,9640027,608804,11744487,2176529,292
149861368,5442404,6405800,9696771,616399,11848204,2202778,77
143872556,5152595,6180581,9342447,586777,11333176,2081379,76
136925189,4873198,6004920,9058407,558718,10878118,1972839,321
146293351,5277613,6270617,9484197,599773,11548230,2133225,6
152813567,5574656,6524437,9871381,630039,12099093,2258699,246
153165949,5597795,6536464,9895288,631855,12134259,2269640,297
144935406,5212178,6243625,9442262,592808,11455803,2108806,161
144698047,5223162,6254281,9455841,593846,11477443,2113613,133
145165737,5232753,6258389,9455544,594850,11491142,2117474,254
151989446,5525440,6466510,9795892,625019,11991950,2235976,44
150686578,5479718,6463165,9776383,620682,11942883,2222703,300
149107327,5381006,6356824,9612503,609889,11737830,2176540,172
147647824,5322907,6309396,9546646,603898,11632303,2149466,5
151205912,5502928,6445237,9756665,622699,11948165,2225678,55
153177503,5576253,6516732,9873011,629566,12092985,2255635,86
151094550,5494629,6447887,9756596,621579,11942516,2224197,131
144898187,5212913,6233401,9428673,593456,11446314,2107481,87
150432812,5455294,6452908,9761717,617005,11908202,2212977,436
140914007,5043623,6116382,9245328,575816,11160005,2038337,21
143493373,5138865,6191992,9357513,585390,11330857,2080193,295
136635804,4858530,5993751,9046157,557117,10852281,1965740,325
144813140,5221945,6237628,9438853,593901,11459573,2110952,49
145099513,5223223,6238770,9439665,594029,11461993,2111343,15
148861574,5387888,6366439,9634683,610348,11754327,2178103,60
147147735,5301260,6296831,9524028,601771,11598091,2140853,27
146207390,5278048,6286257,9506408,599797,11564305,2134890,55
149278958,5405801,6386367,9667592,612614,11792168,2189977,203
151904607,5525429,6455254,9770088,624364,11980683,2233297,7
146269480,5283486,6302803,9527779,600358,11586289,2138726,223
145157902,5217040,6229104,9422179,593250,11446144,2108396,49
145332737,5237257,6249717,9440126,595516,11486974,2117381,111
140482009,5013739,6075268,9179947,572465,11089007,2026242,110
146238316,5292183,6304148,9535821,601442,11596331,2141980,126
149138487,5384393,6352109,9613439,609907,11736502,2175478,14
150401462,5479914,6446797,9746541,619945,11926711,2220108,249
146441948,5261484,6257755,9468353,597758,11519239,2126655,55
145336268,5224939,6263308,9469277,593986,11488247,2115273,277
145534378,5245660,6255680,9462391,596291,11501340,2121080,30
145975531,5284810,6274264,9487480,599972,11559074,2135998,12
138833963,4974921,6073994,9166239,568960,11048915,2012806,231
150425344,5459056,6425510,9724827,617915,11884566,2208309,90
141691952,5067176,6116805,9245528,578287,11183981,2047527,40
142163326,5077185,6139094,9268585,579112,11216279,2052188,185
145180861,5222397,6247314,9445891,593501,11469711,2110898,106
150918565,5487440,6481039,9806811,621089,11968479,2225935,297
147205316,5331483,6322822,9560041,605502,11654305,2157938,132
147302891,5319714,6338488,9582749,603555,11658202,2154550,284
150726114,5466403,6427281,9723310,618855,11893684,2213197,192
150244611,5468792,6436975,9751607,619212,11905767,2214645,41
149597105,5439971,6390995,9664817,615978,11830966,2200578,40
151457336,5512666,6460609,9774719,623423,11973275,2231027,106
147899973,5339753,6345706,9596011,605388,11685459,2160713,226
147805310,5332919,6332145,9577856,604982,11665064,2157425,178
143092884,5134287,6187157,9347669,585057,11321444,2078236,188
149125862,5411370,6377966,9648240,612842,11789336,2189745,78
149957287,5449449,6418284,9717006,617247,11867733,2206556,124
152046121,5556070,6494409,9829773,628276,12050479,2251912,87
144674670,5192922,6231067,9421848,590606,11423989,2098859,51
148704184,5390919,6367770,9643868,611035,11758689,2181263,18
146028493,5243572,6253173,9457207,596049,11496745,2117993,75
147749791,5330490,6336190,9577703,604307,11666680,2156725,217
148537759,5372300,6341837,9589200,609022,11714137,2171783,57
153184111,5575321,6500292,9844122,629782,12075613,2256174,74
144824171,5214661,6237597,9428072,593199,11452258,2108358,109
149986711,5432942,6389853,9676343,614938,11822795,2196583,69
149290233,5398966,6370032,9643125,611784,11768998,2183692,36
143994779,5164481,6200779,9373455,588264,11365260,2088322,130
141447718,5067790,6116826,9241631,578305,11184616,2047895,31
149313422,5401852,6369516,9639054,611810,11771368,2183928,56
147242737,5342837,6368660,9623124,606249,11711497,2167161,394
145883292,5266734,6283719,9504355,598840,11550453,2131540,141
151450294,5514180,6444026,9763738,623046,11958206,2229258,21
142986654,5116049,6142508,9287668,583591,11258557,2067559,46
141622342,5072206,6119836,9248931,578749,11192042,2049300,95
148546122,5374715,6372476,9639629,609576,11747191,2177587,256
145313878,5236022,6258764,9454122,595083,11494786,2118129,214
149606144,5410735,6384261,9671199,613402,11794996,2190004,108
148197522,5358947,6340159,9587342,607229,11699106,2166625,103
152546195,5542230,6473291,9802588,625988,12015521,2242251,85
152248045,5557796,6488312,9829026,628081,12046108,2249824,27
148739280,5377319,6384678,9656818,609582,11761997,2179006,290
151572122,5496952,6431349,9740283,621682,11928301,2222585,32
152907547,5560294,6489191,9824739,627945,12049485,2248932,56
149149445,5413119,6398740,9679804,613221,11811859,2191194,173
154374546,5625765,6538752,9903451,634696,12164517,2277690,102
151172348,5496728,6468983,9788009,621531,11965711,2226454,254
145650653,5231995,6242217,9442164,594993,11474212,2115958,107
150889841,5498711,6453016,9765548,622402,11951727,2227281,152
146755131,5306543,6316126,9548013,602674,11622669,2147716,161
144204860,5188434,6259771,9456454,590360,11448205,2104611,486
155905175,5680999,6616733,10022653,639923,12297732,2303317,302
148559262,5369619,6404496,9688729,608592,11774115,2179845,528
144844767,5232662,6254473,9460030,595053,11487135,2117301,83
145794309,5275752,6276615,9493578,599164,11552367,2133525,41
145561578,5234856,6251339,9461184,595340,11486195,2116906,53
152778522,5556827,6480525,9810835,627669,12037352,2249120,143
140924407,5039894,6134970,9266636,575288,11174864,2039547,281
145571974,5241472,6252882,9453600,595983,11494354,2119565,93
146385912,5271017,6285237,9505568,598880,11556254,2132604,144
151341393,5517193,6470513,9797265,624716,11987706,2235491,132
144160133,5188567,6210892,9386984,590390,11399459,2097530,76
143215760,5116927,6159177,9315811,583067,11276104,2065861,9
144918204,5200060,6263226,9456729,591902,11463286,2107392,435
143628870,5164253,6208028,9377909,587751,11372281,2091846,309
149048069,5396036,6383309,9659311,611452,11779345,2184912,226
150518739,5471039,6452701,9756692,618660,11923740,2216695,320
151189233,5498714,6451484,9766201,621737,11950198,2224669,61
149552226,5419886,6372883,9637936,613560,11792769,2189729,6
146756387,5290181,6298754,9530032,600939,11588935,2141540,139
145044016,5228999,6246394,9451071,594548,11475393,2113862,71
150467287,5465319,6426650,9724112,618395,11891969,2210263,73
147427124,5322722,6305409,9540164,604130,11628131,2151618,34
138726091,4951957,6019968,9097256,566753,10971925,2000504,24
150161873,5430588,6423541,9727822,614579,11854129,2199148,208
149162427,5394596,6379871,9659416,610793,11774467,2179264,48
147256178,5314230,6323916,9559644,603124,11638146,2152341,284
152731826,5566176,6506246,9846570,628695,12072422,2253760,191
149583302,5428442,6384145,9656938,614769,11812587,2195058,23
147003950,5319657,6319765,9561048,603779,11639422,2151957,73
143790090,5171423,6251818,9435252,589028,11423241,2097647,567
150760505,5480806,6438230,9750927,620373,11919036,2218652,75
149499362,5407736,6402997,9679524,612487,11810733,2188757,342
148059890,5331198,6329180,9575491,604764,11660378,2155614,56
143404604,5161321,6212503,9378773,587850,11373824,2091603,338
143141576,5138460,6173741,9329558,584875,11312201,2075258,35
147372903,5337586,6346710,9590607,605278,11684296,2162451,274
147732769,5328218,6314497,9556606,604530,11642715,2154235,41
153135648,5576364,6495988,9836711,629899,12072352,2255730,22
143590145,5197225,6245556,9429308,591456,11442781,2106832,402
143257462,5149557,6225163,9398662,586675,11374720,2089307,554
151245043,5502687,6465534,9789043,622101,11968221,2226800,71
150868165,5489669,6461128,9772723,621407,11950797,2224508,264
147847814,5336605,6349615,9612794,605638,11686220,2160824,206
150508240,5460671,6431683,9729216,617787,11892354,2210671,225
146470416,5305433,6321341,9561163,602251,11626774,2147249,133
147668340,5354636,6354550,9613062,607132,11709186,2168334,189
140685958,5025873,6088326,9203384,574510,11114199,2031663,59
147077512,5285423,6280699,9505593,600110,11566122,2135009,9
148656915,5384738,6387119,9668471,610579,11771857,2181240,263
151521193,5512211,6495204,9818495,622955,12007415,2237024,507
151206416,5481655,6438544,9740951,620028,11920199,2216422,123
150154887,5429668,6402761,9698504,614651,11832429,2195758,35
146430502,5304766,6297437,9530454,603066,11602203,2146557,14
154270460,5635764,6561363,9944550,635833,12197127,2281089,22
146749663,5312322,6315106,9556590,603087,11627428,2149553,81
142450165,5102846,6134757,9264895,582193,11237603,2061298,35
150382859,5473068,6423761,9727209,619436,11896829,2213907,26
145909617,5236102,6255478,9466046,595155,11491580,2117229,63
147411345,5324743,6322559,9561841,604115,11647302,2152892,168
145759883,5255091,6268468,9473075,597029,11523559,2125557,189
146837693,5301031,6315744,9545583,601945,11616775,2145835,262
141414500,5065290,6098115,9220352,578440,11163405,2045832,11
150829422,5455858,6423953,9726190,617120,11879811,2206947,100
149279315,5411780,6384273,9663153,612988,11796053,2190008,69
150774858,5485930,6447490,9753876,620614,11933420,2223566,330
153616895,5577814,6520912,9874492,629868,12098726,2260576,301
148948853,5390086,6360658,9628934,611250,11750744,2179346,47
147267629,5334575,6343025,9593807,605855,11677600,2161263,211
150369600,5451637,6402317,9690619,617399,11853954,2204330,14
149037718,5400944,6364424,9640867,611769,11765368,2184454,7
150155208,5438920,6409953,9699892,615845,11848873,2199196,102
148114469,5351649,6348758,9603067,606671,11700407,2165525,142
152227667,5530958,6548600,9891474,624522,12079558,2248990,845
141947124,5059515,6145321,9283258,577137,11204836,2047575,289
146697371,5285158,6288988,9522853,600357,11574146,2136338,15
152620685,5553117,6486613,9829447,627917,12039730,2248563,73
151151928,5500865,6444305,9756820,621715,11945170,2225303,65
142520434,5116718,6177143,9335710,583620,11293861,2070909,192
144801183,5213967,6237714,9434217,592922,11451681,2107723,22
147032344,5306036,6313095,9546404,602266,11619131,2147764,100
148761033,5380443,6377615,9656166,609511,11758058,2177244,156
147089306,5330626,6331565,9571675,605389,11662191,2159563,211
144144831,5171255,6205555,9383956,588383,11376810,2092437,152
147850083,5325569,6327302,9574573,604113,11652871,2154814,177
142166286,5089489,6131829,9266945,580113,11221318,2055735,20
150461952,5450347,6402999,9697467,617307,11853346,2204986,30
146775185,5304746,6297925,9527928,601905,11602671,2143747,37
143248842,5161773,6190842,9362874,587727,11352615,2086308,9
146465509,5273442,6292081,9508179,598618,11565523,2134533,271
147280415,5332041,6349126,9602951,605325,11681167,2160701,259
147270809,5299471,6284724,9505653,601449,11584195,2141033,31
142224964,5099529,6162280,9314373,581239,11261809,2062422,109
146135587,5267315,6272593,9486052,598354,11539908,2128156,43
146004825,5268306,6269102,9480806,598489,11537408,2129045,56
147290748,5335942,6326171,9567761,605535,11662113,2159712,104
145105301,5243356,6250075,9447151,596428,11493431,2121141,87
150181750,5463845,6448049,9751082,618378,11911894,2214581,270
151600064,5506989,6451748,9768166,622669,11958737,2227312,72
141738379,5102059,6141874,9275742,581925,11243933,2062002,28
149574039,5401512,6385321,9665071,611855,11786833,2183059,75
141765396,5062857,6109538,9229074,577761,11172395,2045164,98
148804689,5401979,6369558,9639057,612246,11771537,2185000,63
150156802,5467274,6422749,9719320,619241,11890023,2212997,78
151699965,5514553,6456800,9774886,623446,11971353,2233482,152
153764051,5574933,6515501,9877802,629437,12090434,2255286,69
149309749,5397638,6375724,9649571,611442,11773362,2184788,175
151599973,5517776,6470025,9790497,623499,11987801,2232293,124
150476227,5449077,6411878,9706671,616689,11860955,2204509,90
152408989,5539220,6504177,9846442,625734,12043397,2244229,225
143376655,5140184,6189060,9352029,585588,11329244,2078093,92
150006203,5449696,6394277,9684810,616827,11843973,2204292,41
147357325,5325884,6307869,9536593,604470,11633753,2153217,117
151074367,5481807,6436909,9748585,620416,11918716,2217508,66
151363093,5487342,6428138,9725616,620703,11915480,2219383,50
150949810,5476278,6434784,9743134,619596,11911062,2216923,119
150416074,5472688,6412027,9707410,620071,11884715,2214621,17
153051710,5581774,6538187,9888969,629662,12119961,2262080,343
139428264,4978372,6053004,9139834,569753,11031376,2011938,44
149217955,5412516,6367317,9637594,613411,11779833,2188120,29
152059918,5533524,6474607,9812340,625708,12008131,2239192,10
149340729,5414236,6427956,9716417,612971,11842192,2194855,465
149442919,5428043,6396324,9676848,614825,11824367,2196281,88
153485249,5569479,6503805,9848669,628911,12073284,2253535,150
145743417,5257738,6259217,9470364,597997,11516955,2127617,63
147197785,5324695,6317189,9555119,604349,11641884,2153078,34
141432843,5065745,6119307,9244409,578280,11185052,2048718,89
146491579,5291727,6303716,9538903,601788,11595443,2143639,136
145318309,5238465,6245052,9443713,595968,11483517,2118766,100
148742427,5404515,6378347,9653278,612032,11782862,2185079,8
150560659,5465797,6420561,9715122,618371,11886358,2209592,22
147200038,5327069,6340034,9580330,604304,11667103,2157001,286
154692045,5639373,6567213,9937735,636104,12206586,2284857,280
144062984,5180288,6204061,9375678,589366,11384349,2093700,65
149975878,5442030,6411249,9699564,616136,11853279,2203174,166
154760872,5643590,6569585,9951938,636195,12213175,2283112,82
143894482,5176475,6207798,9390206,589068,11384273,2091929,9
144411200,5195620,6226667,9422810,591002,11422287,2100173,12
149543484,5410732,6382192,9654771,613410,11792924,2189292,116
151990103,5522303,6463861,9791187,623958,11986164,2233526,61
150490246,5480137,6417350,9708924,620406,11897487,2217019,57
149104570,5410467,6385465,9660338,612818,11795932,2190732,132
143642719,5139883,6175464,9334170,585271,11315347,2077237,94
147478129,5334689,6315011,9558736,605335,11649700,2157061,18
144433838,5217489,6246141,9437630,593402,11463630,2111752,182
151301919,5495455,6448036,9756596,621726,11943491,2223483,65
150589263,5481588,6440612,9746121,620258,11922200,2219709,99
143977686,5183082,6211465,9393884,590192,11394547,2096425,95
146378083,5270948,6280143,9499338,599201,11551091,2132781,148
148734132,5394972,6353930,9613596,612223,11748902,2182141,24
151555228,5518118,6470811,9799270,623674,11988929,2232285,44
142990799,5126617,6173003,9327674,583883,11299620,2072538,112
148762887,5408863,6390091,9660170,612670,11798954,2189934,206
148734085,5385543,6354551,9615272,610255,11740094,2178535,84
149875754,5451240,6408294,9693268,617137,11859534,2205287,25
146912219,5297875,6317484,9548688,601557,11615359,2146096,309
150884420,5471872,6438421,9744674,619055,11910293,2214805,105
143080653,5150925,6204488,9383669,586879,11355413,2083941,70
152382139,5510938,6466398,9799970,622433,11977336,2228609,120
151939736,5516883,6466371,9784339,623963,11983254,2232707,146
148386651,5366855,6343702,9600472,608577,11710557,2170626,36
144878838,5210365,6229808,9415544,592671,11440173,2108262,100
144235249,5187080,6208754,9394658,590408,11395834,2096690,42
150846650,5479858,6456515,9767934,620351,11936373,2220379,235
152747814,5558389,6493160,9829233,628034,12051549,2250608,163
144998723,5213433,6226884,9417233,593450,11440317,2107905,37
151238665,5475297,6433912,9731838,619415,11909209,2216151,207
146737363,5302889,6311398,9541010,601684,11614287,2144182,117
148872096,5379328,6371783,9644275,609399,11751111,2175537,136
148773242,5375933,6344825,9604707,609207,11720758,2173471,63
152071279,5526730,6478137,9806449,624743,12004867,2238473,196
147975285,5360893,6329337,9579782,608476,11690230,2171632,90
151987606,5523458,6459629,9781771,624137,11983087,2234610,34
148468431,5392601,6359868,9625940,611212,11752469,2181422,8
149916461,5433542,6391921,9676693,615287,11825463,2198237,34
149022246,5385389,6368292,9644678,610603,11753681,2178782,6
146332133,5286839,6299811,9526749,600286,11586650,2138257,54
151008905,5502547,6466827,9776102,622433,11969374,2230360,262
146827274,5292670,6307676,9550569,600774,11600346,2141003,108
144851991,5222766,6232515,9417477,594112,11455281,2110758,33
149888825,5422854,6417237,9705392,614328,11840091,2198014,369
150161338,5430950,6438031,9741310,614488,11868981,2200871,356
146401555,5287823,6322879,9562281,600877,11610702,2143888,357
148871277,5399231,6404629,9697277,611872,11803860,2186600,149
148484383,5381069,6349311,9601982,609917,11730380,2175415,55
150575937,5462441,6412862,9706098,618598,11875303,2209539,40
152947480,5584501,6514538,9867626,630843,12099039,2260219,33
147144826,5325583,6311768,9547414,604337,11637351,2153129,13
152304990,5546045,6483773,9820041,626724,12029818,2243712,32
151497665,5489995,6450470,9767843,621173,11940465,2222365,187
151429478,5495602,6444122,9754542,621447,11939724,2222604,78
149652854,5420258,6423222,9707706,613853,11843480,2199178,478
148634881,5370113,6356634,9614482,608664,11726747,2172661,154
157092026,5759755,6644727,10072829,648934,12404482,2331736,21
147297836,5315831,6310978,9548835,603538,11626809,2148131,28
146143206,5264576,6270701,9483715,598058,11535277,2129721,153
149351865,5421667,6375113,9650444,614199,11796780,2192888,7
148666800,5383094,6390789,9665890,610432,11773883,2180730,257
143361190,5157564,6194941,9356532,587830,11352505,2087477,189
155896830,5700826,6589699,9991505,643022,12290525,2306843,9
151355799,5484519,6426203,9729488,620060,11910722,2216533,12
152644160,5576429,6516092,9868562,630410,12092521,2259672,87
147702406,5322330,6299076,9530023,604263,11621406,2152050,18
145242650,5230850,6287497,9498774,594916,11518347,2123091,500
151319949,5489504,6431962,9732723,621193,11921466,2221346,103
151906859,5520534,6502892,9833912,623418,12023426,2238641,432
147150673,5326998,6323503,9574422,603886,11650501,2153877,53
154028496,5628177,6556044,9936689,635540,12184221,2281303,125
145758683,5250640,6261630,9471846,596728,11512270,2122984,21
148437020,5363250,6343293,9596567,608199,11706543,2167831,25
147516377,5329559,6313042,9556694,605007,11642601,2153343,11
143846707,5148028,6187913,9351831,586129,11335941,2081738,186
145458466,5232133,6238394,9434466,594755,11470527,2113273,32
147450578,5326339,6319660,9563100,604369,11645999,2154916,87
151205663,5489184,6434666,9742469,621036,11923850,2219925,70
142692505,5098981,6146866,9295435,581533,11245847,2059152,36
153639864,5592604,6505749,9859543,631461,12098353,2263445,63
151942768,5553236,6491069,9829051,627307,12044305,2248353,52
152338843,5542536,6500480,9839225,626558,12043016,2244076,191
149351708,5406387,6375078,9649916,612401,11781465,2186491,34
152611255,5569538,6508816,9859741,628582,12078354,2254484,120
144233467,5172124,6220867,9409370,588426,11392991,2092453,136
146246417,5268918,6276675,9492673,598692,11545593,2132476,149
151843937,5515494,6522478,9870513,623160,12037972,2239520,532
147020496,5322610,6326722,9576097,604263,11649332,2155759,130
151365757,5489023,6451860,9769477,620602,11940883,2221703,146
148250601,5376817,6370749,9636607,609478,11747566,2176192,138
150697796,5481590,6426652,9729966,620800,11908242,2218522,63
149035235,5368209,6339498,9589312,608619,11707707,2167553,80
142970584,5128343,6171760,9326004,584213,11300103,2073611,117
152875259,5570077,6497376,9837283,629577,12067453,2254071,88
148233727,5364676,6360964,9621503,608589,11725640,2170755,128
147880346,5352100,6327409,9573159,606836,11679509,2164068,70
144186719,5174812,6207047,9388260,588808,11381859,2091274,25
145957969,5250930,6245533,9449687,597031,11496463,2121094,16
153187817,5573548,6499849,9839759,629016,12073397,2253927,56
147934919,5359996,6361717,9618503,607627,11721713,2169000,248
148525043,5383815,6375576,9646054,610474,11759391,2181262,216
144103593,5174751,6193424,9364119,589152,11368175,2091537,85
146313814,5283654,6283734,9502435,599981,11567388,2137799,95
144788620,5226451,6263708,9478456,594471,11490159,2116393,98
142147772,5110137,6179619,9335553,582789,11289756,2070477,339
152536591,5529066,6473626,9804182,624920,12002692,2237555,156
148593711,5365575,6373699,9641528,608207,11739274,2172684,251
152974873,5572139,6497621,9835444,629543,12069760,2255219,123
151305234,5500986,6446230,9763857,622064,11947216,2226430,97
149187839,5420672,6386080,9670595,614683,11806752,2195003,27
143464651,5148811,6179793,9344372,585923,11328604,2080846,42
145573960,5230810,6244526,9443154,594795,11475336,2113282,55
151327627,5500903,6436539,9743247,622356,11937442,2226400,80
146897894,5297760,6319297,9555481,601634,11617057,2143630,169
152146847,5527012,6494368,9825634,623945,12021380,2237763,218
149840933,5425849,6385430,9667638,614751,11811279,2194774,42
141763052,5070889,6149588,9283955,578595,11220477,2052835,262
143147864,5143065,6173654,9329101,585720,11316719,2079192,167
151312479,5488989,6421802,9724964,620884,11910791,2218514,18
147791683,5352495,6336897,9585931,607224,11689392,2166633,101
143783048,5162232,6192446,9363518,588075,11354678,2085594,25
147552169,5314707,6314777,9563390,602982,11629484,2149033,75
142759326,5095696,6135683,9268938,580752,11231379,2056938,36
147374468,5309035,6300531,9532367,602363,11609566,2145703,41
145852633,5259944,6293054,9513150,598127,11552998,2132060,422
142931226,5126683,6174256,9337518,583789,11300939,2071124,43
153424133,5588882,6511838,9855365,630691,12100720,2262025,112
149930475,5438695,6438800,9733455,615855,11877495,2204373,348
150404561,5434422,6395002,9685673,614975,11829424,2195632,5
146786701,5302488,6330825,9572396,602218,11633313,2147016,192
147153838,5300737,6302589,9536344,601778,11603326,2145420,174
150708700,5449916,6417227,9716930,616728,11867143,2203976,87
152330690,5520770,6462609,9791131,623882,11983379,2232278,93
142764276,5124291,6196533,9355294,584157,11320824,2076265,359
152387890,5551237,6481008,9816870,627423,12032245,2246809,97
144466437,5208522,6222082,9410878,592213,11430604,2105642,10
148805981,5401485,6363865,9633699,612284,11765350,2184760,29
143584940,5188899,6230092,9421233,591004,11418991,2101899,113
150482419,5480214,6427926,9733471,619776,11908140,2217408,31
153518007,5598909,6519429,9870073,631882,12118338,2266264,149
150221726,5433835,6407534,9695445,614824,11841369,2197298,97
149234150,5397577,6379635,9656949,611511,11777212,2182964,147
147066550,5322561,6339488,9582212,604630,11662049,2158819,291
148237802,5374464,6342697,9594082,610042,11717161,2174363,25
156667271,5708207,6633928,10051342,642915,12342135,2311855,297
147164746,5326666,6340372,9576641,604296,11667038,2157326,382
146922226,5303590,6337477,9584067,601578,11641067,2148970,319
143835463,5165342,6194814,9364495,587604,11360156,2088149,72
147344220,5331980,6331745,9576272,605161,11663725,2158055,136
145667198,5279940,6312634,9544074,600024,11592574,2142041,310
144542601,5195971,6204212,9378542,591256,11400183,2098984,4
151320788,5505330,6455972,9774307,622530,11961302,2229339,83
149616387,5421350,6382223,9657971,613992,11803573,2192066,67
145477813,5253115,6262255,9464977,597023,11515370,2126223,170
146967600,5313490,6304180,9536197,603533,11617670,2149106,24
148211578,5359470,6341296,9591237,607635,11700766,2167203,66
143900538,5162702,6184830,9349485,587708,11347532,2084271,5
146392140,5272910,6312612,9534583,598770,11585522,2136425,388
149315275,5407604,6395345,9684186,612590,11802949,2189483,102
150401769,5459165,6437046,9736084,617852,11896211,2210904,184
149620260,5430657,6399240,9689484,615228,11829897,2198162,82
144560936,5207596,6225756,9410191,592878,11433352,2105900,48
145453508,5243371,6259585,9467274,596106,11502956,2120987,29
139496741,4978495,6045609,9131055,569384,11024104,2011404,18
147875751,5332068,6316649,9557224,604752,11648717,2154643,73
153617503,5587720,6515905,9871354,630638,12103625,2262119,77
147287008,5334970,6327475,9569108,605417,11662445,2159699,159
153999052,5613559,6532425,9900055,633941,12145984,2272794,31
142992381,5136258,6171910,9321815,585078,11308168,2077323,44
151131128,5496692,6440954,9755671,622095,11937646,2225363,25
144653235,5204904,6231532,9416891,591754,11436436,2104142,183
154001025,5607204,6524693,9887770,632220,12131897,2268798,19
150496148,5446299,6394185,9674782,616034,11840484,2201062,48
152552065,5557277,6497737,9844226,627759,12055014,2250617,67
151176561,5508825,6468696,9793853,623774,11977521,2231539,153
154159075,5623810,6550597,9916933,634711,12174407,2278310,209
148389089,5365629,6343618,9601973,608571,11709247,2169011,4
149078439,5422906,6395837,9681231,615155,11818743,2196091,70
147733121,5349094,6354382,9608921,606785,11703476,2166224,269
145754491,5243474,6257543,9463975,595758,11501017,2120088,101
149392249,5424325,6402989,9690780,614464,11827314,2195117,83
151673472,5500002,6437105,9749412,621688,11937107,2221450,24
141665373,5066749,6109995,9243538,578507,11176744,2047424,26
142324229,5097148,6136317,9279585,581234,11233465,2058704,14
147945179,5368564,6342128,9591587,608820,11710692,2171303,18
145590342,5253527,6246004,9452711,597162,11499531,2123135,23
139285767,4951405,6038992,9119585,566202,10990397,1999179,56
149654207,5430919,6397134,9680286,614969,11828053,2195964,22
144141060,5174700,6221665,9400913,588972,11396365,2093352,244
147064470,5306649,6300806,9533677,602763,11607455,2145483,21
145808157,5247622,6252588,9462383,596539,11500210,2121362,23
153176743,5587277,6517019,9874638,631067,12104296,2261564,27
152348308,5535006,6497473,9836478,625303,12032479,2243900,302
148823250,5391871,6382274,9653824,610789,11774145,2182947,208
152022085,5514113,6464373,9788683,622618,11978486,2230717,144
144641861,5212777,6236065,9429391,592918,11448842,2108201,124
143990405,5185014,6250799,9445106,590335,11435813,2103949,425
152126173,5527835,6465103,9788788,624754,11992938,2234672,21
154312449,5613322,6558894,9928837,632924,12172216,2272337,231
143612448,5178858,6232797,9420394,589493,11411655,2098825,294
149046317,5408369,6376629,9650364,612019,11784998,2185670,33
148320334,5360271,6352217,9615783,607793,11712488,2168403,51
153061796,5567413,6534686,9893401,628970,12102099,2257165,285
152092410,5532067,6498551,9824850,625548,12030618,2241972,382
148336858,5380399,6359948,9618440,609976,11740347,2177603,107
157631859,5772028,6661029,10094403,649198,12433057,2337294,121
150794288,5466144,6439795,9746820,618397,11905939,2212235,147
152026901,5535722,6490591,9822646,625656,12026313,2240255,122
149692853,5427499,6378774,9655978,614459,11806273,2194037,27
153979230,5629328,6567458,9935547,634998,12196786,2281250,252
144366903,5187270,6211907,9395159,590397,11399177,2096345,13
149399173,5404567,6414910,9699063,612206,11819477,2189594,328
149512815,5413287,6382592,9665857,613560,11795879,2191343,43
147815083,5337171,6322162,9566529,605937,11659333,2158887,110
151495238,5507299,6469628,9790615,622717,11976927,2229950,179
148976677,5402075,6403212,9691268,612554,11805287,2190039,299
147087090,5311038,6314311,9545350,603118,11625349,2149593,250
143088758,5127842,6186953,9348947,583893,11314795,2074103,206
145785155,5262698,6272441,9489545,598057,11535139,2128699,109
153405929,5580179,6503328,9858109,629934,12083507,2257091,14
151002254,5476906,6432473,9743408,619619,11909379,2214978,10
150792594,5460582,6421117,9719586,617623,11881699,2207799,104
144850777,5223482,6249259,9439846,594093,11472741,2114126,246
151766818,5518864,6459246,9785393,624530,11978110,2234639,100
146150527,5274744,6282295,9501522,598977,11557039,2132502,64
142499082,5110372,6146520,9296764,582629,11256892,2064600,36
150024986,5420902,6383135,9661265,613734,11804037,2190868,20
154773637,5633157,6544321,9910525,635481,12177478,2280767,126
148247847,5340864,6322191,9563791,605562,11663055,2157593,5
151483144,5496795,6459150,9776311,621522,11955945,2225512,218
148177904,5376444,6339905,9596022,609423,11716349,2173495,1
142220051,5092626,6147839,9297568,580692,11240465,2059486,111
149245630,5410254,6385458,9662591,613328,11795712,2189124,129
153381875,5572051,6494031,9840938,629168,12066082,2253746,30
145944701,5261774,6264006,9478943,598241,11525780,2129566,78
150340099,5444898,6405396,9693552,616591,11850294,2202323,148
148213201,5380335,6370960,9635630,610463,11751295,2179875,158
155175912,5661991,6568619,9955756,638209,12230610,2290303,60
144181395,5179179,6206974,9378262,589448,11386153,2093512,135
145494168,5265002,6260399,9461747,598369,11525401,2128789,14
147256534,5324241,6304137,9540490,604335,11628378,2152583,13
143765092,5169806,6200409,9373666,588470,11370215,2090091,83
154908246,5673977,6597511,9982532,639669,12271488,2300673,306
154001602,5591579,6516091,9870551,631133,12107670,2261153,34
145486242,5231557,6232735,9427515,594922,11464292,2115000,61
145372351,5230755,6276767,9475206,594439,11507522,2121291,500
145721412,5260778,6286458,9511217,598384,11547236,2131691,157
144411999,5205550,6237977,9435659,591714,11443527,2104830,66
142110743,5076685,6123912,9254281,579467,11200597,2051011,57
147927737,5337365,6320749,9569389,605565,11658114,2158240,57
143372735,5143754,6175392,9343189,585902,11319146,2078521,25
142665504,5104043,6176710,9330820,581796,11280753,2066325,258
149385347,5423545,6388309,9664337,614534,11811854,2194051,27
146692307,5289364,6286651,9506804,600124,11576015,2137364,50
144192413,5186091,6211086,9383570,589906,11397177,2096562,155
154947685,5665901,6588559,9986406,639290,12254460,2297619,163
147186459,5320770,6311431,9551589,604060,11632201,2153375,71
151213494,5475776,6429685,9729386,619517,11905461,2213540,79
142516897,5090694,6155776,9309463,580235,11246470,2058367,150
147364987,5308565,6300122,9532055,602468,11608687,2145051,49
152883995,5575338,6516737,9853429,629415,12092075,2258230,276
152817253,5552109,6519181,9864884,626979,12071290,2251299,375
151290851,5503440,6451660,9767664,622294,11955100,2224914,8
149639269,5436193,6408880,9688373,615549,11845073,2200147,139
146586938,5289167,6289394,9514806,600833,11578561,2138394,44
155546648,5685604,6590782,9992434,641063,12276386,2300542,15
141917157,5065911,6123820,9254929,577753,11189731,2047396,116
153421529,5601875,6536119,9900391,632316,12137994,2266527,66
154385345,5616661,6529290,9892923,633754,12145951,2272402,46
150782995,5472321,6410297,9708763,618721,11882618,2211535,12
150442716,5458219,6487896,9805170,617258,11946115,2218087,732
151341701,5498628,6445368,9755056,621593,11943996,2223758,111
145175862,5216470,6237776,9430367,593050,11454246,2107370,101
149104810,5397182,6403066,9672878,611664,11800248,2188934,443
150111888,5440678,6398813,9683089,615944,11839491,2200350,79
152146257,5544191,6514001,9850858,626267,12058192,2249785,473
153786885,5600353,6507354,9854348,632085,12107707,2264919,1
152868010,5577691,6527111,9879515,630155,12104802,2259257,213
152154306,5562601,6493125,9828955,628094,12055726,2251282,70
151685896,5501133,6436926,9748209,621869,11938059,2224355,20
150121716,5434380,6389898,9678611,615497,11824278,2198322,56
153389659,5594968,6515169,9867866,631585,12110137,2263039,66
147200763,5285356,6292903,9526741,599863,11578259,2135823,42
147353171,5313732,6374248,9624686,602608,11687980,2157572,720
141722214,5087383,6134370,9273648,580134,11221753,2056301,25
149361562,5408791,6375912,9647300,612794,11784703,2186591,37
155805953,5682697,6603778,10012655,640646,12286475,2300881,87
154622040,5647937,6556087,9934687,637395,12204024,2286887,65
146003119,5263121,6251722,9453017,597952,11514843,2127114,57
142030891,5084405,6128911,9267708,579674,11213316,2053953,9
147228785,5318157,6312873,9549874,603889,11631030,2149078,23
149012299,5397786,6368697,9634346,611814,11766483,2183992,65
145410580,5238497,6267833,9465094,595290,11506330,2121571,373
152513740,5550708,6483144,9825272,627226,12033852,2244705,28
145646352,5267217,6278608,9497717,598540,11545825,2130545,46
149669520,5417618,6397425,9683476,613686,11815043,2191671,60
149135691,5390123,6390643,9674804,610209,11780766,2181823,187
155383444,5666846,6570617,9958388,638678,12237463,2291529,8
147434317,5343351,6343122,9581440,606301,11686473,2164653,253
153024445,5589270,6541302,9902372,631511,12130572,2267528,294
147727048,5346905,6325638,9569799,606489,11672543,2162543,87
150052439,5463541,6426631,9732585,618911,11890172,2212699,35
150120092,5439870,6417573,9721550,615839,11857443,2202698,155
155408592,5688827,6582837,9968783,641024,12271664,2302115,42
151098833,5501388,6467925,9786813,622278,11969313,2228624,231
143846164,5169247,6192264,9364000,588650,11361511,2089768,111
147289553,5327779,6313450,9549501,604682,11641229,2155342,40
147705245,5347785,6354167,9606872,606696,11701952,2165870,300
153023314,5557136,6503615,9845211,627447,12060751,2250114,257
149421601,5427150,6410417,9701979,614395,11837567,2196990,151
150521191,5474123,6427226,9738413,619506,11901349,2215366,18
151105420,5486508,6475620,9794525,620594,11962128,2224015,397
147257710,5310711,6304814,9548167,602648,11615525,2146872,32
145211498,5242874,6264699,9475716,596340,11507573,2121429,70
149362056,5403147,6372258,9645609,611837,11775405,2184247,46
150358941,5450248,6416330,9706563,617185,11866578,2206967,197
144851486,5219097,6226323,9408385,593957,11445420,2108982,38
141581399,5067452,6115559,9243454,578225,11183011,2047836,57
147795519,5343493,6334930,9583288,605863,11678423,2160514,59
147190789,5326334,6320150,9562271,604913,11646484,2154969,87
148777140,5379835,6353288,9618725,609797,11733123,2174771,41
151361640,5506554,6470899,9798386,622314,11977453,2231684,290
150461045,5446862,6418830,9719764,615910,11865692,2202895,44
150203721,5440871,6394022,9680324,615568,11834893,2198425,28
150252519,5430963,6391349,9675980,615018,11822312,2194934,12
150444385,5478480,6437218,9747502,620788,11915698,2217685,79
148665940,5361144,6334887,9585676,607937,11696031,2166079,30
148215765,5384987,6365532,9632508,610826,11750519,2179422,50
145656815,5249862,6273624,9488178,596499,11523486,2124919,180
150654495,5488490,6472508,9795232,621024,11960998,2225952,284
149133930,5396649,6366167,9635083,611641,11762816,2183544,52
143089202,5140588,6175940,9336401,585602,11316528,2078056,99
150112245,5474390,6477464,9789139,619634,11951854,2224165,555
141907822,5073625,6139202,9273591,578484,11212827,2050790,187
146362036,5266043,6299753,9524778,597759,11565796,2131063,312
142942367,5120130,6161545,9313065,583355,11281675,2070351,103
152512031,5561416,6501414,9845204,628956,12062830,2253421,104
149274096,5409828,6378618,9645772,612859,11788446,2189139,147
143469529,5147963,6212091,9378631,586073,11360054,2084783,340
148069237,5345062,6317577,9560679,606396,11662639,2160101,7
148204202,5350334,6324100,9571649,607417,11674434,2163851,22
150006154,5455131,6417069,9713709,617606,11872200,2208550,112
155161711,5665020,6588683,9974132,638754,12253703,2295120,286
158409971,5821855,6699821,10155761,654659,12521676,2359039,161
151609504,5514733,6475926,9798699,623275,11990659,2233392,226
144608175,5190465,6210403,9394503,590254,11400868,2097636,21
154621079,5647978,6572063,9961269,637458,12220041,2288806,136
136891849,4861028,5951902,8986227,557038,10812930,1960767,18
144975911,5214368,6229331,9423037,593327,11443699,2109017,109
147965123,5358113,6333518,9580777,607178,11691631,2166331,11
151515770,5497951,6445288,9766463,621860,11943239,2224092,39
153332852,5602348,6525647,9878584,631998,12127995,2266147,63
141977405,5069110,6113402,9236450,578156,11182512,2047333,51
148152589,5343836,6335979,9585821,606055,11679815,2161756,175
146478384,5274119,6281251,9505026,598989,11555370,2132425,51
147821092,5342956,6329000,9574410,606085,11671956,2160125,24
144062236,5160509,6204765,9375075,587455,11365274,2089345,341
153361060,5598544,6528313,9884764,632256,12126857,2266596,107
144218797,5195182,6235507,9431818,590831,11430689,2102418,145
148000208,5353816,6383189,9645404,607147,11737005,2172667,538
149368230,5410988,6374178,9649804,612786,11785166,2186970,12
149486011,5407940,6371801,9641603,612523,11779741,2185828,57
152876322,5571228,6503305,9846892,628848,12074533,2255157,81
148381594,5385235,6370417,9641088,610756,11755652,2180402,114
148000660,5358535,6349159,9607417,607843,11707694,2170013,157
139448585,4968156,6064872,9157635,568296,11033028,2007411,82
150886153,5461760,6412508,9702690,618488,11874268,2209952,70
143847086,5155323,6207800,9377904,586902,11363123,2086068,322
155594545,5708229,6612711,10010795,643437,12320940,2314987,223
144073972,5185912,6227114,9412537,589896,11413026,2098863,207
146503400,5290625,6313025,9549508,600679,11603650,2143188,275
156333619,5720899,6633730,10050438,644834,12354629,2315767,67
148014069,5364880,6348427,9594887,608982,11713307,2171398,169
146540555,5295123,6296184,9517419,601419,11591307,2140419,83
148641038,5374241,6368752,9636964,609239,11742993,2173919,100
150416970,5471762,6436771,9743223,618625,11908533,2213790,107
145004021,5203371,6225678,9418075,591853,11429049,2103020,88
147914741,5339945,6317506,9561342,605866,11657451,2158879,25
143927500,5178308,6194430,9364079,589194,11372738,2093373,20
143203554,5125600,6171020,9332528,583417,11296620,2070236,65
143258230,5132783,6169906,9331482,584727,11302689,2074573,47
150090084,5454653,6410384,9702535,617762,11865037,2207874,118
148201356,5364066,6350426,9603655,608239,11714492,2171584,208
154175050,5624085,6543233,9915229,634667,12167318,2276263,100
140406023,5036572,6106174,9226338,575351,11142746,2037358,111
141719792,5059752,6113819,9241237,576784,11173571,2042716,47
147222932,5330122,6311613,9542727,604926,11641735,2154559,44
149821261,5430394,6407487,9701938,615606,11837881,2198810,125
149651885,5425199,6415162,9703252,614379,11840361,2197584,251
143788645,5152558,6191541,9362284,586804,11344099,2083297,70
151091226,5501183,6467477,9789700,622317,11968660,2228489,206
147437157,5319010,6305868,9539259,603644,11624878,2149687,10
147264849,5307416,6300509,9532863,602373,11607925,2146196,51
150088785,5450636,6426465,9723748,617080,11877101,2208769,247
151211234,5492850,6478949,9798410,621223,11971799,2227993,423
147967559,5356553,6347363,9606992,607594,11703916,2165248,34
150304207,5445768,6414749,9706801,616540,11860517,2204523,168
148055269,5370625,6348944,9606063,609493,11719569,2173484,38
146909150,5290869,6293342,9519410,600640,11584211,2138377,73
146691858,5298560,6319750,9551274,601662,11618310,2146698,343
146264796,5259442,6272651,9483615,597641,11532093,2127198,190
152672538,5559812,6504160,9843743,627540,12063972,2249673,238
143965699,5159737,6223594,9401116,587235,11383331,2089023,328
149440400,5397226,6379296,9658936,611227,11776522,2182248,61
145010832,5225915,6236038,9422618,594815,11461953,2114031,113
146878158,5306792,6324486,9560871,602132,11631278,2148773,245
143702285,5166541,6224256,9410451,588101,11390797,2089771,113
142666258,5119680,6143236,9285602,584017,11262916,2069281,9
146063168,5268842,6273975,9487430,598327,11542817,2129618,39
140829165,5036799,6108312,9226758,574879,11145111,2037100,154
143464959,5123263,6172517,9330869,583409,11295780,2069542,123
149874248,5429063,6400546,9680676,614668,11829609,2195524,88
143990446,5178048,6201953,9380515,589719,11380001,2092626,24
144609980,5222980,6235043,9420606,594332,11458023,2110787,28
144424040,5195847,6239192,9432102,591114,11435039,2102629,171
139736355,4986702,6065740,9161277,569920,11052442,2016585,147
146451952,5292608,6279942,9501437,601101,11572550,2140728,34
143080147,5124148,6162933,9310149,583719,11287081,2071508,143
147888011,5344453,6317109,9555727,606768,11661562,2160242,3
146987792,5334755,6316972,9553393,605878,11651727,2158252,46
144471640,5189161,6212834,9403546,590727,11401995,2098693,78
148131535,5376792,6356088,9615851,609653,11732880,2176216,123
147539314,5307710,6298028,9526302,602439,11605738,2144049,117
147828383,5333068,6343441,9593330,605396,11676509,2160418,327
153564781,5596079,6514650,9869082,631663,12110729,2264112,62
149827514,5445769,6422292,9720730,616405,11868061,2204130,130
150935762,5477097,6423795,9723391,619395,11900892,2214208,52
154910339,5657108,6583147,9969161,638070,12240255,2293112,198
150449096,5461700,6409411,9696880,618182,11871111,2209319,54
146956368,5312417,6311524,9550564,602831,11623941,2149182,100
152427321,5552896,6508440,9848986,627554,12061336,2248789,146
147842325,5352581,6341810,9590308,607009,11694391,2166428,203
153803416,5619720,6545042,9919124,634470,12164762,2276617,99
145424124,5223791,6244056,9436096,593831,11467847,2112044,237
150677831,5468709,6410706,9709098,618663,11879415,2211537,9
146916969,5316928,6305287,9534700,603887,11622215,2151268,46
147754877,5354403,6343191,9595819,607164,11697594,2165810,65
155040181,5665925,6585411,9978212,638584,12251336,2293402,37
149391424,5425280,6405165,9688828,614580,11830445,2195546,112
154502468,5641834,6575743,9954542,636579,12217577,2286312,229
149826836,5412594,6383491,9652836,612689,11796085,2188153,128
152282797,5530595,6466195,9796224,625235,11996790,2236970,27
149513319,5398956,6363654,9626579,611790,11762610,2182449,72
144996025,5222827,6240490,9438242,593944,11463317,2111388,133
153819772,5601396,6518095,9873442,632344,12119491,2265940,8
151257025,5502917,6443887,9757843,622466,11946804,2225626,27
151078266,5502395,6433423,9735266,622039,11935818,2225148,14
153374893,5581835,6522798,9878273,630063,12104633,2258819,89
155378718,5666589,6572764,9959875,638473,12239353,2291294,18
150667818,5474692,6439511,9739631,619295,11914203,2215313,133
148181502,5358205,6334312,9591261,607835,11692517,2166536,23
152958101,5564420,6499785,9847224,628504,12064205,2252659,127
152119789,5528525,6480041,9803897,624751,12008566,2239114,272
145799526,5267690,6277141,9491882,598737,11544831,2130969,47
153364575,5594388,6506781,9849411,631840,12101169,2264500,63
145022704,5223436,6244095,9452500,594353,11467531,2113312,38
144275438,5203045,6225783,9415629,592238,11428828,2105861,79
149234020,5395956,6376574,9650115,611455,11772530,2183764,117
147848486,5348297,6336911,9585947,606565,11685208,2161842,40
151956097,5539644,6474056,9809329,626017,12013700,2240709,12
144511966,5196544,6242892,9433599,590996,11439436,2104612,297
151017010,5468512,6410616,9704595,618717,11879128,2210702,61
149233979,5410057,6398293,9678571,612784,11808350,2190270,152
148904318,5410302,6371151,9638389,613077,11781453,2188739,8
145588464,5271461,6283079,9504749,599554,11554540,2135456,130
149627308,5415338,6391199,9672326,614314,11806537,2190722,63
143981805,5155866,6173847,9333194,587276,11329713,2082544,73
149433445,5418858,6389929,9666598,614011,11808787,2193063,177
144414117,5185640,6201027,9377381,590164,11386667,2095057,65
143631807,5136914,6163686,9316179,585215,11300600,2075009,84
147758458,5324894,6326034,9580099,603844,11650928,2154408,108
139758524,5002193,6066185,9160109,571865,11068378,2021026,45
146296956,5262610,6271890,9486931,597911,11534500,2126947,68
147548101,5354107,6332135,9579773,607747,11686242,2167429,38
140057994,4993611,6054789,9145685,570316,11048400,2015828,44
148827506,5388061,6373824,9644675,610536,11761885,2180738,159
143735949,5167190,6205135,9384090,588217,11372325,2090280,140
148281291,5343419,6347412,9606327,605219,11690831,2160511,219
152555427,5558708,6495830,9842775,627841,12054538,2249745,25
151067500,5490216,6438660,9749408,621165,11928876,2221065,14
149911318,5465118,6438039,9745085,619270,11903157,2215248,188
153386943,5582235,6500040,9845359,630085,12082275,2257632,10
150630351,5467390,6418860,9716367,618751,11886250,2212097,89
151675103,5508365,6480459,9808971,623280,11988824,2231817,301
151316792,5497690,6440349,9755723,621804,11938039,2224713,33
147655297,5357210,6324509,9565274,607852,11681719,2165875,18
151017180,5479892,6426049,9731451,620031,11905941,2216342,24
150888394,5480373,6425818,9729844,620329,11906191,2216779,36
151519283,5512801,6459447,9775505,623290,11972248,2231301,147
151813673,5518723,6465205,9778897,623836,11983928,2233744,142
144456850,5206939,6241619,9431799,591610,11448558,2108311,291
140774799,5035780,6112150,9228383,575253,11147930,2036018,173
147075434,5297287,6304546,9542013,601004,11601833,2140940,61
147405565,5323298,6336273,9583519,603868,11659571,2154397,258
144178855,5184609,6210284,9390855,589748,11394893,2094723,37
146541193,5300945,6293952,9519349,602104,11594897,2144457,50
151039290,5494721,6450207,9758864,621708,11944928,2222533,67
147682419,5316625,6309597,9538018,603355,11626222,2148647,122
144112478,5174616,6204267,9379284,588644,11378883,2092978,148
144450146,5192744,6216535,9389225,590702,11409279,2097416,42
151194557,5483131,6445627,9758554,620395,11928758,2220240,150
147763391,5346912,6360135,9613090,606628,11707047,2166286,330
149164662,5408917,6377132,9653673,613291,11786049,2188203,53
145920648,5281345,6294550,9514897,600265,11575895,2138577,141
150560294,5470692,6428490,9730076,619053,11899182,2214151,86
152680359,5590221,6548378,9911982,631556,12138599,2266607,215
148559785,5390786,6360885,9626778,611417,11751671,2181785,16
148037040,5358725,6332488,9578872,607668,11691213,2167531,47
150905963,5458086,6435121,9735618,617234,11893207,2209178,276
157724782,5773002,6670846,10114721,649195,12443848,2336869,93
149933851,5421217,6384794,9662447,613938,11806011,2192674,71
147804430,5348562,6356136,9616589,606390,11704698,2166127,252
147908751,5353416,6321541,9564347,606971,11674957,2164511,18
150283279,5450591,6416963,9719087,616770,11867554,2205124,52
151707852,5531990,6467049,9786210,625487,11999039,2240452,128
150102535,5440957,6418818,9710932,615725,11859775,2202933,191
154988455,5654120,6567335,9943010,637347,12221455,2288281,146
153841335,5618046,6546311,9905019,634183,12164357,2274676,188
147972637,5355523,6333862,9577651,607576,11689385,2165467,42
141471710,5057872,6118353,9250153,577167,11176225,2044404,106
152229711,5543448,6466298,9792362,626403,12009746,2242913,65
149829295,5439669,6402564,9689512,616561,11842233,2203485,153
152744769,5566316,6502765,9848677,629213,12069081,2253939,128
141572003,5070086,6141631,9269181,578681,11211717,2052037,333
146213527,5268256,6291996,9514220,598202,11560252,2130934,170
148967582,5384196,6362128,9627057,610157,11746324,2178359,115
151210173,5469317,6427799,9734364,618399,11897116,2211910,117
148383163,5357836,6335586,9585186,607255,11693422,2165863,66
146600045,5270799,6264693,9475262,598977,11535492,2130861,82
143564516,5161767,6189772,9351155,588069,11351539,2085422,13
147013094,5324846,6310084,9549645,604709,11634930,2154956,6
151831295,5524798,6465098,9794126,624563,11989896,2235085,6
147492309,5327390,6318026,9558792,604158,11645416,2152875,34
151761463,5504610,6461957,9785165,622330,11966567,2227053,74
149738250,5433719,6391934,9676177,615585,11825653,2198090,78
146351766,5276349,6269569,9492976,599648,11545918,2133033,16
150766616,5482814,6430863,9737350,620541,11913677,2219514,73
146971728,5306802,6310895,9542760,602686,11617697,2147932,175
147753152,5341980,6334687,9592138,606062,11676667,2161410,74
147792192,5324102,6301017,9528432,603779,11625119,2151417,62
149405486,5420297,6394445,9675324,614183,11814742,2192129,85
146887821,5305595,6293925,9525482,602660,11599520,2146299,4
145833713,5265119,6307502,9526792,597995,11572621,2132337,282
138754541,4932896,6026652,9099789,564236,10959548,1991509,93
148902313,5392346,6355630,9619427,610717,11747976,2179754,57
153745499,5600641,6547636,9916657,632228,12148277,2270132,278
146739969,5292650,6296569,9523314,601539,11589219,2141190,112
150113802,5434480,6414506,9714619,615139,11848986,2198111,113
145509060,5225219,6247274,9450194,593806,11472493,2112848,95
144256669,5197029,6240913,9423713,591584,11437942,2104670,285
148275230,5335680,6312647,9553775,605684,11648327,2156910,16
144966943,5218272,6235129,9427801,593415,11453401,2108321,45
146681030,5293021,6302974,9541243,600767,11595995,2140440,95
150120676,5440142,6412292,9697292,615980,11852434,2202871,216
146925379,5303186,6305296,9534039,601660,11608482,2142980,83
144506039,5195661,6222307,9404366,591271,11417968,2101739,124
152475765,5558719,6495412,9836208,628158,12054131,2250501,98
148511931,5361020,6327100,9570593,608070,11688120,2167481,36
146586654,5284071,6335093,9564047,599361,11619164,2141896,478
150443122,5463847,6415836,9708960,618285,11879683,2209496,34
150873382,5470898,6424827,9726690,619240,11895725,2211960,27
156739643,5723162,6644050,10060551,644012,12367212,2318789,301
149229822,5416927,6387088,9660581,613957,11804015,2193678,196
145163418,5228523,6240276,9440098,594845,11468799,2114228,73
152087014,5511350,6457580,9783390,622931,11968930,2229751,76
153812734,5595883,6519473,9873660,631473,12115356,2262380,106
140461728,5046613,6108553,9222860,576633,11155166,2042210,118
146792996,5322364,6342005,9587607,604015,11664369,2155573,212
150662453,5449010,6433799,9735557,616802,11882809,2206583,209
146116168,5254518,6255748,9464972,597053,11510266,2123731,16
147870262,5368188,6340279,9593011,609077,11708467,2172130,43
148693714,5398318,6364348,9633694,612200,11762666,2182764,15
151609727,5511136,6466403,9794161,622926,11977539,2231257,21
146650467,5273768,6279014,9491619,599080,11552782,2133173,133
143304337,5134775,6184904,9348481,584511,11319679,2075766,156
149968235,5417582,6446985,9740944,613013,11864567,2198850,678
146039517,5260767,6277529,9499757,597687,11538296,2127115,29
147291446,5315715,6304221,9535656,603495,11619936,2148524,51
151469393,5493463,6432231,9741457,621097,11925694,2221220,10
144753793,5208076,6271425,9477533,592179,11479501,2112399,432
152147374,5529746,6491351,9826892,625119,12021097,2240560,213
149870650,5417227,6406775,9701868,613657,11824002,2193940,169
150373966,5439893,6415279,9707120,616050,11855172,2200606,145
150566686,5451235,6406874,9697265,616887,11858109,2203768,56
144773082,5209479,6231460,9420040,592523,11440939,2105555,139
142254272,5094425,6141053,9280290,581408,11235478,2059135,55
144381311,5188985,6242684,9435052,590379,11431669,2101816,299
151889236,5510795,6478882,9799598,622903,11989677,2233106,303
148759197,5380233,6379358,9657329,610408,11759591,2179127,153
144670160,5205487,6219763,9402787,592305,11425250,2104894,100
151981667,5529911,6495535,9828342,625024,12025446,2240767,288
146842557,5309936,6303048,9531556,603523,11612984,2147421,44
146338315,5289267,6286620,9513104,601038,11575887,2140933,62
154696924,5644504,6570100,9948997,636336,12214604,2286627,245
146950645,5311210,6293046,9513916,602604,11604256,2146179,23
146878803,5315517,6322386,9551987,602899,11637903,2152240,276
150377518,5465159,6435313,9735397,618593,11900472,2212019,147
148039503,5354571,6413810,9685959,606727,11768381,2174962,782
141524927,5063049,6119615,9246824,578300,11182664,2046243,34
150266144,5445216,6408499,9694877,616267,11853715,2201672,82
143357396,5164139,6192196,9354496,588203,11356335,2088763,107
149470533,5433524,6403461,9682696,615290,11836985,2198797,101
150468449,5463667,6419641,9716524,617974,11883308,2210688,133
150245050,5461220,6404989,9696892,617806,11866209,2207424,35
152179202,5532479,6471468,9803659,625629,12003947,2238960,31
151189516,5479168,6418422,9720905,619881,11897590,2214783,50
148175282,5353172,6337527,9596028,607181,11690699,2165735,43
149044438,5408342,6378830,9652890,612830,11787172,2186798,8
148730153,5363675,6358489,9619531,608162,11722164,2170914,180
145099744,5240370,6244688,9436913,595893,11485058,2118849,61
141645234,5056195,6117345,9234976,576779,11173540,2043645,173
144895085,5208750,6233229,9422675,592423,11441979,2107210,202
152683375,5565910,6487578,9828649,628830,12053488,2252877,27
144730558,5205644,6250382,9439516,592146,11456026,2108437,353
147875725,5349143,6412264,9683339,606447,11761407,2175757,822
148537096,5377822,6360997,9619564,609585,11738819,2176637,172
153083449,5559542,6517107,9862008,627844,12076649,2251116,253
143758197,5150737,6175393,9336948,586708,11326130,2080981,24
152547090,5548083,6496357,9835542,626435,12044440,2246655,200
148583397,5377676,6359717,9625269,609955,11737393,2176079,20
147502988,5330620,6328058,9577188,604914,11658678,2155820,58
148304818,5358300,6337936,9590103,607405,11696236,2164804,12
149679608,5439655,6419039,9709375,616226,11858694,2203815,303
155605033,5699708,6601483,10011446,642816,12301191,2308256,1
141813823,5063795,6102487,9220844,577185,11166282,2042696,13
152088758,5532071,6474813,9801603,625232,12006884,2237144,70
146461462,5282704,6264224,9467604,600111,11546928,2134098,27
151038285,5483272,6451288,9766826,620531,11934560,2219272,121
147150750,5327588,6347337,9590209,604749,11674925,2157332,296
153299260,5590103,6515172,9873564,631637,12105275,2262794,45
151061638,5469553,6417944,9715175,618786,11887497,2211160,7
144597922,5192298,6223395,9406340,590822,11415693,2099437,141
141732083,5076045,6123840,9255635,579668,11199885,2051305,52
147811699,5352920,6347357,9601615,607153,11700277,2165929,140
141203610,5054261,6104686,9218508,577062,11158947,2043316,141
151776585,5535659,6501034,9833133,625674,12036693,2244053,291
146484874,5275553,6282515,9500534,598981,11558068,2131073,35
145224861,5209473,6223693,9408827,592641,11433166,2104435,50
151554873,5509808,6451290,9770012,622727,11961098,2227335,7
152737395,5551141,6512417,9862411,627175,12063558,2249156,205
145568938,5246983,6286792,9500889,596320,11533775,2124839,248
148267289,5368411,6331501,9574905,609061,11699912,2170588,10
149653243,5432514,6381102,9657245,615310,11813616,2197586,16
146077561,5261983,6324877,9558154,597383,11586860,2134280,569
148603390,5371897,6355350,9610756,608975,11727247,2174063,176
141368019,5052501,6105240,9229769,576321,11157741,2040168,49
142454371,5082060,6125023,9258986,579445,11207083,2051506,59
146470787,5283783,6296468,9516416,599642,11580251,2137735,181
147937794,5370704,6339852,9585151,608666,11710556,2172088,2
149065934,5406190,6376287,9647463,612615,11782477,2188086,89
145903737,5263722,6283279,9496263,598474,11547001,2131255,138
149933677,5439581,6420819,9721170,615772,11860400,2202010,102
155983917,5717993,6621486,10036524,644184,12339479,2314578,49
150086126,5437385,6431055,9732403,615664,11868440,2204644,429
148342628,5363847,6337455,9590487,607835,11701302,2168110,96
147094891,5310372,6316606,9558191,602985,11626978,2148554,106
146311563,5288985,6280800,9504940,601203,11569785,2139981,2
149260746,5415487,6373700,9643708,614184,11789187,2189724,1
147570933,5338788,6330315,9569483,605794,11669103,2159965,108
151261651,5482651,6434191,9744149,620168,11916842,2217964,96
142756776,5134150,6180452,9345738,584795,11314602,2075468,91
147061712,5295261,6289263,9512531,601147,11584524,2138950,73
154705605,5642855,6560987,9936160,636349,12203842,2284364,212
147579817,5341768,6374700,9630344,606071,11716468,2167581,481
147128669,5295375,6293081,9522295,600932,11588456,2139294,14
142867630,5133098,6172542,9327632,584761,11305640,2074555,105
151649887,5513341,6476169,9799752,623272,11989510,2231229,129
154226777,5634244,6543674,9905666,635627,12177918,2280547,154
150802998,5480413,6466134,9779418,620160,11946547,2222405,454
138792820,4958604,6042749,9124435,567273,11001353,2003643,83
148344267,5359535,6330972,9580307,607726,11690507,2167408,25
145632706,5259630,6268553,9484144,597937,11528183,2127508,8
147074124,5296061,6296860,9524954,600981,11592921,2142198,99
149912250,5432828,6412930,9705337,615074,11845758,2199129,206
151776239,5518048,6460116,9785034,623829,11978164,2233922,87
156554955,5728533,6622914,10041985,644585,12351447,2317288,10
146523233,5303899,6300996,9524189,602420,11604895,2145994,79
141667202,5077583,6199246,9347357,578961,11276829,2061775,759
145129577,5235247,6259278,9460014,595282,11494525,2118668,152
149466727,5396299,6356832,9616543,611388,11753131,2180266,67
147423142,5320012,6315443,9553320,603455,11635455,2151854,120
145127452,5237468,6234332,9427179,595764,11471800,2118059,43
147161510,5309690,6337949,9574679,602419,11647639,2152411,508
153178995,5568053,6490096,9830356,629110,12058149,2253028,29
144792984,5199436,6231957,9420740,591610,11431393,2103947,143
151036515,5497484,6449142,9763134,621902,11946626,2225074,102
146618341,5301854,6302451,9531379,602188,11604305,2143424,23
150408208,5458596,6415935,9714483,617762,11874531,2207782,46
144330130,5189388,6228579,9409616,589965,11417967,2098105,209
146598187,5266671,6266806,9476466,598134,11533477,2127676,47
142712668,5123791,6185824,9339958,583721,11309615,2075381,304
143811397,5173966,6211006,9385821,589172,11384972,2093624,160
148445574,5365091,6338668,9592184,608346,11703759,2168424,47
152278478,5538676,6480615,9817620,625861,12019291,2240095,54
146414606,5287757,6323383,9557377,600419,11611140,2144216,369
144370586,5175257,6208743,9386561,588843,11384000,2091676,47
153282638,5569019,6515801,9865411,628704,12084820,2256087,270
147548397,5308424,6301284,9532875,602567,11609708,2146163,62
148575812,5362873,6367475,9630094,607618,11730348,2170250,253
141879599,5092949,6139131,9286253,581149,11232080,2059651,33
151697734,5514369,6452297,9774877,623719,11966666,2231204,38
144903745,5228458,6302861,9518045,593878,11531319,2121048,524
148249552,5376032,6352485,9613281,609948,11728517,2176235,42
144885667,5224050,6266208,9465438,594355,11490258,2117625,345
149386865,5434766,6391582,9671564,616085,11826348,2198711,72
151032325,5502791,6449224,9763063,622283,11952015,2226029,11
146330091,5277645,6294791,9517381,599663,11572436,2136510,243
152966604,5580597,6501244,9841359,630456,12081841,2258273,48
149862737,5427933,6397408,9692640,614352,11825341,2195106,75
155534989,5700866,6609682,10019971,642499,12310548,2307668,13
145929389,5276550,6291783,9514043,600300,11568333,2136478,53
152359475,5534950,6476446,9808391,625479,12011396,2238811,48
153448373,5575902,6514763,9865670,629251,12090665,2256114,156
142533353,5109057,6156254,9298809,583053,11265311,2067572,169
154812592,5662758,6571639,9957768,638708,12234397,2293143,71
142510333,5114593,6157297,9305251,583526,11271890,2068372,54
146836775,5283834,6297018,9525142,599360,11580852,2137183,195
146433180,5294681,6308580,9532495,601132,11603261,2142785,220
146016747,5263998,6274266,9491639,597913,11538264,2128083,42
144471699,5182463,6204714,9386112,589707,11387177,2094817,64
144727948,5193407,6220702,9397173,591213,11414109,2099343,162
146432059,5290645,6275854,9497356,600917,11566499,2138285,3
150374059,5467685,6420350,9721535,619084,11888035,2212349,42
146714194,5297430,6290566,9515258,601672,11587996,2140118,10
152790285,5546361,6476958,9818527,626385,12023319,2241572,39
150912756,5467015,6426623,9724872,618588,11893638,2211003,42
148581473,5383423,6351433,9611392,610239,11734856,2176593,72
154198917,5641064,6570797,9958577,636752,12211861,2285491,97
151154445,5477443,6445733,9757031,619213,11923176,2216228,166
153329417,5571349,6529321,9881833,629497,12100670,2257384,302
146567313,5312994,6305901,9533237,603634,11618895,2150686,146
152609471,5557227,6508108,9853147,627792,12065335,2251198,197
147144851,5295699,6290103,9515153,601499,11585802,2142454,171
147531930,5336778,6320957,9559578,605715,11657735,2158373,86
152269049,5526380,6466692,9794972,624221,11993072,2234370,18
147694247,5333290,6342110,9583249,605069,11675400,2161325,404
152859401,5566281,6502621,9848698,628240,12068902,2253729,107
146302687,5269535,6268881,9480014,598474,11538416,2128236,28
148403804,5373802,6337639,9590075,608963,11711441,2171262,21
144151085,5201460,6269574,9471884,591644,11471034,2109151,338
145725959,5261159,6271762,9476712,598402,11532921,2129226,80
143969516,5167882,6196699,9365515,588096,11364581,2086632,50
148586680,5363308,6339287,9596130,607984,11702595,2167998,31
156869365,5725535,6612367,10026044,645391,12337902,2317085,40
149517270,5420740,6376100,9651562,614048,11796840,2191216,35
152523486,5521302,6454372,9776177,623805,11975674,2232188,4
155788642,5689929,6604751,10012764,641506,12294680,2302571,29
143916157,5161222,6209721,9394309,587365,11370943,2088359,151
147586281,5338532,6320647,9563774,605664,11659179,2157897,11
148482281,5374854,6342675,9596801,610111,11717529,2173346,36
143420303,5163643,6214293,9393799,587952,11377936,2088099,171
145121873,5203282,6221206,9414673,592054,11424488,2102476,29
141742223,5067845,6113879,9240229,578352,11181724,2046118,5
148058782,5356281,6355234,9613217,607272,11711515,2168060,174
145321859,5240670,6265748,9470915,595320,11506418,2121144,237
147302936,5313540,6299057,9528077,602520,11612597,2146462,19
151569534,5529652,6464475,9787642,625350,11994127,2238836,32
150725509,5474445,6430492,9740269,619277,11904937,2213929,65
142908648,5129846,6151667,9295081,584522,11281513,2072604,36
143370897,5143311,6187975,9351881,586176,11331286,2081163,179
145128203,5213595,6222235,9402942,592907,11435830,2106125,3
151310877,5498582,6453020,9762976,621715,11951602,2226932,254
153496769,5596666,6518711,9875664,631326,12115377,2264629,97
147169333,5292821,6306920,9544259,600294,11599741,2141928,232
150467657,5454454,6408251,9700066,617086,11862705,2206310,29
147075829,5295417,6308970,9539139,601154,11604387,2142136,212
154389721,5631497,6556699,9934728,635405,12188196,2280760,129
148188848,5356507,6355981,9614924,607230,11712488,2167765,190
146529800,5256515,6272393,9493859,597095,11528908,2123230,10
151321947,5506191,6465125,9788296,622926,11971316,2229795,107
151112407,5465801,6408207,9694623,618278,11874008,2209263,153
146925122,5290569,6295387,9526523,600608,11585956,2139226,110
148099734,5341393,6322925,9563143,605761,11664318,2158443,43
147993895,5361792,6351475,9615067,607709,11713267,2168257,59
148666725,5365251,6343907,9602928,607988,11709158,2169185,128
149901181,5446631,6414093,9708847,616378,11860724,2204138,117
151396316,5486162,6442182,9753932,620280,11928344,2218058,90
154780797,5638709,6543422,9917299,635971,12182131,2281553,28
143022397,5113962,6177052,9335088,582617,11291014,2069457,247
146577019,5317028,6310023,9539418,603792,11627051,2152269,133
148170847,5370935,6367830,9631617,608995,11738765,2173617,138
143520955,5153052,6198566,9359401,587061,11351618,2085996,296
142880047,5129549,6160787,9309957,584535,11290336,2071810,38
148762794,5402346,6362961,9623365,611815,11765307,2184677,42
152519460,5540545,6486710,9823779,625985,12027255,2241023,62
152081230,5536299,6471139,9792530,625658,12007438,2238996,42
146529123,5270951,6274733,9492042,598870,11545684,2131862,109
145046705,5228500,6257423,9459331,594737,11485923,2114825,74
153413752,5592740,6526627,9886366,631718,12119367,2263985,109
144519545,5218956,6244499,9427203,593900,11463455,2112033,248
144253617,5168471,6255328,9447060,588057,11423799,2095567,566
147898193,5343349,6331170,9579501,606337,11674519,2159895,69
149034996,5380502,6364828,9633092,609780,11745330,2176204,97
145042757,5221106,6239248,9428837,593989,11460354,2112823,118
149634633,5427597,6402888,9689683,614623,11830485,2195017,51
147249485,5338175,6308012,9533523,605625,11646187,2157397,26
149277315,5403565,6372024,9644421,612128,11775589,2183300,15
148990785,5414225,6386869,9665355,613476,11801094,2189955,43
142030333,5080579,6124174,9248871,579443,11204753,2051309,20
148437419,5372349,6342618,9592527,609200,11714967,2172308,59
148508288,5377782,6375200,9642447,609568,11752982,2177046,190
144317745,5202782,6254436,9438947,592176,11457218,2109124,452
153236849,5578918,6534675,9891505,629749,12113593,2261026,274
144466563,5189619,6204017,9380818,590524,11393636,2095624,33
148068858,5363575,6370537,9630450,608211,11734112,2172790,280
148724599,5411059,6403688,9688550,613439,11814747,2191927,151
151735430,5520260,6456949,9770246,623870,11977209,2232737,105
144283845,5199942,6234817,9425379,591695,11434759,2103236,68
150248919,5443443,6403826,9694094,616358,11847269,2203482,121
151410321,5483592,6458526,9786260,620124,11942118,2218965,131
151529855,5510982,6489863,9817557,622872,12000845,2233853,433
150336493,5452414,6412723,9706503,617195,11865137,2205953,101
146056679,5272504,6300189,9520928,599499,11572693,2136097,287
146175354,5260135,6264758,9481237,597987,11524893,2127250,30
149123619,5403058,6415374,9688690,612063,11818432,2190363,406
156454112,5722206,6631573,10042236,644155,12353779,2316669,121
147452293,5318260,6311092,9549779,603779,11629352,2151555,111
150027803,5458675,6438403,9742256,618283,11897078,2212863,256
145128204,5221256,6233375,9421727,593472,11454631,2110696,88
157526493,5748437,6633440,10053149,647019,12381877,2326657,110
144195570,5206244,6232167,9419001,592422,11438411,2106671,128
148387262,5367973,6356734,9616063,608500,11724707,2174289,249
146201383,5276611,6270433,9491306,600117,11547044,2133339,15
142953445,5122319,6183476,9343641,583155,11305795,2070669,195
142994781,5117399,6152454,9303442,582978,11269853,2067105,50
144396657,5193564,6207287,9381385,591018,11400851,2098320,37
149328312,5401870,6367697,9642242,612025,11769567,2183870,4
145294014,5233621,6238543,9434550,595265,11472164,2116176,51
156224547,5717871,6627238,10041184,643925,12345109,2315400,136
148284215,5364864,6357905,9617932,607831,11722769,2170417,150
145072900,5215541,6252170,9451797,593094,11467711,2111525,244
144017725,5162986,6195914,9362184,587581,11358900,2085868,118
149968274,5454308,6405741,9693060,617831,11860049,2207024,48
146506183,5292204,6292823,9517588,600657,11585027,2140054,54
150377035,5434805,6402819,9694164,615108,11837624,2198121,36
148581033,5396869,6355863,9613574,611742,11752732,2183024,43
148419225,5369651,6356574,9618860,608766,11726225,2170832,49
145526427,5243377,6254075,9464313,596387,11497452,2119908,56
145342902,5242650,6250191,9449252,596269,11492841,2120227,38
144673309,5199474,6218333,9402765,591295,11417807,2100260,40
150011672,5443143,6407966,9700768,616222,11851109,2202672,71
147883743,5331620,6324458,9571909,604509,11656078,2155988,44
152713290,5538841,6477467,9813755,626010,12016308,2240460,62
147213132,5337869,6313195,9550060,605706,11651064,2159418,50
153097029,5564328,6499157,9839808,627791,12063485,2252870,169
146688245,5281679,6282107,9501294,599818,11563786,2134818,44
144550534,5189859,6207170,9384200,590766,11397029,2095855,60
151454622,5475490,6429246,9740832,619416,11904736,2213566,27
148589297,5393849,6383605,9659297,611755,11777454,2184701,182
143930691,5174337,6201519,9376116,588975,11375856,2092684,102
153280059,5588779,6518288,9875774,631284,12107067,2262683,70
145206591,5235528,6261188,9468297,595160,11496716,2117952,172
151997711,5537110,6474786,9798209,626513,12011896,2241946,113
153076203,5569886,6517593,9869300,628722,12087479,2255911,140
146513930,5293196,6328022,9565849,600684,11621218,2143471,265
153974636,5614972,6531616,9897126,633796,12146588,2270885,8
143046768,5123713,6162393,9318236,583722,11286106,2069000,11
150434552,5461593,6416596,9711967,617933,11878189,2208545,4
149362401,5398735,6399924,9681276,611354,11798659,2187258,358
144165105,5174842,6218479,9392960,588650,11393321,2094670,297
151843707,5502035,6450167,9763598,622120,11952202,2225903,137
141158978,5057986,6128406,9259070,577226,11186392,2045039,104
151540760,5513876,6458962,9777844,623894,11972838,2232530,90
147758972,5341691,6334610,9578365,605736,11676301,2160924,129
146957350,5327746,6318724,9557787,605012,11646470,2156469,128
148300524,5352989,6337899,9594290,606770,11690888,2162852,63
150660839,5474954,6437394,9748937,619279,11912348,2215784,64
138520548,4937596,6011920,9076652,564998,10949516,1994082,55
144550929,5198237,6229008,9408995,591950,11427245,2104637,260
151691624,5499485,6451364,9771926,621772,11950849,2225023,84
148238901,5356630,6350806,9609718,607958,11707436,2167616,128
149740101,5433977,6398387,9685296,615705,11832364,2198387,33
154336868,5625817,6557727,9922970,635015,12183544,2278957,234
153340288,5573831,6511438,9864636,629375,12085269,2254002,37
149740958,5417336,6396083,9675412,613792,11813419,2192231,186
147876008,5365772,6341124,9586554,608318,11706896,2170166,13
143431795,5163336,6209535,9389714,588286,11372871,2090714,197
151834470,5519794,6536334,9880019,624409,12056128,2246527,773
150652700,5463592,6429777,9732401,618375,11893369,2211432,148
141750340,5079231,6129514,9263879,579487,11208745,2052468,36
142087538,5082984,6147373,9283707,579819,11230357,2056234,224
148749198,5389268,6403983,9684693,610430,11793251,2185394,420
149687197,5430165,6394534,9679751,614615,11824699,2196398,83
150504805,5465922,6443642,9754734,618541,11909564,2213621,125
146683376,5297785,6309194,9543750,601405,11606979,2144256,148
149277979,5431264,6403510,9688925,615655,11834774,2198950,93
154477328,5635365,6551119,9932772,635840,12186484,2280466,86
147890894,5337007,6362965,9617299,605265,11699972,2163999,423
149877827,5439493,6416301,9702743,615454,11855794,2201462,216
152175748,5505432,6451892,9773816,622074,11957324,2225872,51
147579817,5337289,6308266,9545476,605910,11645555,2159802,88
152823001,5545889,6505386,9841986,626107,12051275,2246461,319
150014542,5441332,6393005,9674482,616356,11834337,2200331,42
144880266,5207141,6231467,9427054,591916,11438608,2104578,77
149631639,5425900,6386204,9670557,614691,11812104,2195247,59
145389953,5230315,6240584,9438652,594696,11470899,2112256,12
151631881,5508454,6455791,9766767,622691,11964245,2229976,191
140745315,5038352,6103624,9218996,575161,11141976,2036697,146
148507097,5369320,6344665,9610856,608941,11713985,2170532,8
149747340,5424780,6423416,9715923,613915,11848196,2198348,340
141266681,5064627,6133086,9267404,577743,11197713,2047098,73
155471009,5690698,6590816,9988478,641083,12281514,2302468,7
149473915,5426452,6423970,9721661,614968,11850422,2199337,228
148377701,5364884,6337695,9591551,608371,11702579,2168117,9
143670489,5168146,6199456,9371086,588606,11367602,2092354,185
147671004,5337347,6335856,9577698,605366,11673203,2160189,209
147760887,5338807,6323067,9569515,605397,11661874,2157979,26
147801961,5354710,6345388,9596398,607278,11700098,2166882,85
148479875,5376464,6367693,9638751,609402,11744157,2175050,84
148024807,5334501,6322408,9561784,604918,11656909,2156170,63
148560519,5400704,6416196,9703013,612519,11816900,2190238,281
151584787,5496758,6443721,9754608,621652,11940479,2221078,27
153282207,5607829,6543363,9900297,633059,12151192,2272759,249
150154258,5446172,6432727,9730122,616723,11878899,2207635,355
144490981,5194817,6217942,9399513,590966,11412759,2099400,31
147823883,5351713,6359801,9615478,607255,11711514,2168717,324
151044777,5475464,6443068,9755663,619432,11918532,2214757,40
147406421,5328522,6318406,9561810,604875,11646928,2154980,41
```

---

## Appendix E.2: Independent 4,096-Window x 8-Claw `F8` Entry & Distinct-Key Sums (`8,300,001..8,304,096`)

Exact generator specification (`8` evenly spaced claw indices `[0, 112, 224, 336, 448, 560, 672, 784]` per window under frozen `WMAX_CAP`):
```python
CLAW_IDXS = [112 * j for j in range(8)]
for sd in range(8300001, 8304097):
    # Run Attack(win=P.WIN, oracle=_o(sd), screen=1, wmax=WMAX_CAP, dm=Mach())
    # Capture (a0, a1, u, hi) at each k4_eval index in CLAW_IDXS; sum exact F8 entries & distinct (gi,a2) keys across the 8 claws.
```
Eight windows per line in sequential seed order `8,300,001..8,304,096`, formatted as `sum8_f8_entries,sum8_f8_keys`. Block SHA-256: `eaeea16c208e4564fb9a2d725fa1a89553de54ff2b43489cbe46de532973b6da`:

```text en-4096x8
29069519,24952050 31421765,27834217 48607137,41594718 27345789,23815119 32832618,28396382 45732202,39061106 21961284,19445215 34886940,31049949
22009811,19666671 26981955,23631351 35338921,30994663 37796494,32765816 44614897,38262186 27570502,24144304 33587934,29420840 29854040,25524769
32029873,28703047 30288390,26588422 43083928,37830472 33415913,28944732 35610877,31074969 31704804,28251151 40345462,36014511 36392995,32251240
28296306,24745688 36443904,31216091 38576037,33337505 36913515,32438294 29687362,26147097 49482874,42782453 37880699,33503559 27811803,24393229
42370628,37177679 32881414,28217167 33286557,28955799 35057423,30755695 41534181,36168425 26516693,23356017 28382773,24806044 27197356,24079769
42977871,37484939 34990065,30626891 26475337,23064429 42879112,37031215 40921821,35487666 23981382,21008025 25932329,23061036 42562558,36785259
34733213,30385453 43137949,37184035 26687649,23357335 39778170,34249904 38152242,33111247 29122239,25320496 31923849,27786301 34683287,30247561
39837846,34253214 40910603,36612308 32268604,28449755 22041076,19021945 24452760,21962644 33581352,29595692 40265442,35932270 34054962,29488813
34887110,29534819 36912486,32526843 32269504,28338409 39301180,34120357 29499718,25434549 26755966,23268302 40001517,34862854 34957923,30434240
32156153,28616341 27324778,24368984 27749440,24320571 29599671,25939274 37610126,31922867 38856592,33595111 32422080,28203626 36520477,31010272
27459602,23959548 35587868,30968889 39464401,34517926 39091689,33628513 36337794,31044793 40611091,35233795 37312934,32729480 35780187,31592789
38665037,33403178 31177646,27867361 25123497,21835108 28469816,25105988 22751611,20483368 42512318,36888237 32810706,29281722 31904047,28420405
27302607,24501026 41493031,35048391 44141945,36651474 29404238,25035616 43161552,36574265 33986324,29401138 36224688,30880088 28353099,24858870
40604867,34560982 39164496,34555850 39274615,33334808 22533931,20008007 50045027,43292095 29770462,26480175 36901657,31113887 24370800,21372897
23122920,20078141 40150553,34679960 36292661,32406928 36626524,32699165 40780284,35821077 32094803,28035055 35262616,31147177 35794159,31059267
33852957,29944179 30610312,26909995 40232722,35081072 32320272,27899718 37258152,32436661 28605403,24693119 27365461,23884302 35829411,31134083
50381405,44094232 32825494,28798996 43510113,37361730 22975860,20397626 33434522,29072047 35827042,30597930 26224481,23465471 43419404,38399662
36844472,32166597 41831944,36839509 43171270,37793618 36568270,31993836 39007563,33909025 28034071,24427738 23930661,20855283 32469393,28034296
26883569,23221819 29220511,25319920 31664509,27663680 22367678,19581763 36365523,31671421 41859685,36103380 39853175,34665092 41059172,34845677
26232036,22357039 50086820,44267976 26063072,23006988 31053764,26519040 25285594,22102513 21455744,18500821 38041449,33137236 27015831,23848363
42212559,36790463 34618334,30205574 49275528,43855494 31706322,28208162 33390016,28654664 39868168,35472673 40728338,36207582 47957418,41911520
33726882,29985257 31663321,27961824 41606465,35321149 27779685,24096281 31891316,27532005 44330744,39178669 29007914,25526552 37458853,31668498
39757032,35319181 41564219,36522843 35531754,30876880 27413473,24333227 28284777,24560834 33320061,28856487 30495149,27163999 28605475,25076694
43347309,38111763 39082176,34075037 30211702,26711228 25566492,22526306 47031526,40064260 22364312,19749748 38464716,32663958 22696718,19903854
31231153,27582613 21640027,19017065 22803236,20421262 38838355,33923973 41670865,36308103 38441508,34459837 39577236,34537705 29837315,26364785
31439643,27283314 42266508,37135068 43482734,37924290 32714932,27964018 29433832,26234869 45218396,40602644 32854666,28982214 30170803,26041727
32119031,27986850 23793500,20428891 39026523,34168248 46807036,41239719 37448873,32825415 36491602,32339340 39098363,34268721 43849269,38764414
41073235,36215099 42552316,37164659 31342299,26909077 43567645,38163168 33393236,29303483 39248897,32869362 24062132,21282145 36969783,32204387
46610427,40461183 34071805,29279305 28725220,24589757 26720308,22664514 30832252,27365658 24350353,21228207 32120988,28437878 29021948,25794113
29985984,26079743 30663568,27418311 34439461,29745613 33637076,29288897 47807432,41453517 26721377,24011393 39755885,34405081 39725328,35090785
46926715,41455682 37308514,32206904 27593296,24455267 25909660,22243051 25772486,22366822 37656529,32409737 38652775,34082417 38341585,32825242
28128997,24128481 32485797,28088553 43681870,37696072 26977801,24159239 53303360,45061616 29496887,25376839 44676488,39274383 40814482,34916128
28464699,25107429 34865536,30616023 40132204,35450229 34490418,30008244 36800582,32476007 31926288,27511793 39067761,34198729 25041467,22380985
36241220,31453225 36421932,31516520 37483972,33023956 33633543,29818179 34397594,29640089 35256963,29621564 41616114,35752521 45915368,40280275
21853721,19124924 28569116,25141802 27804338,24197012 31854091,28039906 27900597,24643714 37859432,32918668 33455238,29534419 34144314,29436844
45982266,39824154 40281004,34196399 30897261,27554396 29377787,25182459 42869086,35889755 44419129,38008820 37387322,32725296 36139316,31975225
30485920,27499996 30948194,27341494 33329218,29608591 31236827,27714318 44367687,37767222 36054037,31535269 44703346,40077649 24166017,20844166
38397424,32849218 39479273,34706346 35794244,30802753 35818717,30519438 31627751,27698670 34503315,30704160 29198075,25373024 42267098,36667840
33417493,29785086 47806462,41481478 43311565,37063646 23526694,20578129 30013097,26166041 22271163,19793462 38219183,33427395 30077599,26002062
28468808,25068036 23752972,21130837 51505270,45662759 37620431,33623941 47405866,42436130 32582269,28090746 38733011,33652261 32773873,28657135
29326552,26231928 32434875,27874874 33638609,29640485 43930927,36989668 38470671,33879676 36266976,31789331 50006534,42983256 44257359,38964365
34271809,30150723 44941099,39807724 37337725,32025762 41772911,36991161 32060859,27680963 40247344,35134527 33232662,29188819 26142656,22605201
35417174,30787067 27350644,23989070 42807612,37515807 18581499,16881700 37778586,33099533 27822463,24346188 28353983,24910122 38693832,33804318
35974633,30921733 53171451,46148035 38509707,33569587 26271025,23142776 35646070,31124100 37028068,32481529 39820300,34159685 30661837,26605022
33239143,29290946 33652894,28837655 38001712,33589711 31203155,27185992 39248418,33762931 44144889,38655203 26054369,23133879 41148519,35019345
34440855,30333808 27464928,24005143 35622910,30731731 43343621,37926369 29659691,26058929 21634421,18949922 28066908,25108124 34061512,29444154
33606796,29243084 41381852,36207373 40699260,36140160 34652173,30540392 29442917,26313654 23085115,20467269 22167852,19529022 24250580,20737941
35341051,31112746 45374231,39713602 24671038,21389307 33445448,29247543 37619501,32188074 38149586,33295601 22741971,20380460 39861217,35657108
41670916,36479882 32828741,29056096 35407207,31023984 28963032,25048987 35046273,31483965 32950612,28681115 35612865,30970647 32752038,29353142
38209584,33615223 29158231,25510214 38052098,32879127 32988688,28173147 41993585,36575190 22925363,20654924 28661613,25067946 27998914,24528319
30192622,26766849 23619710,21073992 28442043,24809813 43999012,38136026 29005728,25437026 27942479,24825622 26862453,23634968 46287437,40474142
46200115,39635558 28484963,24342488 31075440,27620989 46937087,40550658 41997557,36383624 38557631,33454324 32328776,27807382 39396776,34452517
53502682,46461995 23808497,20405642 22619906,20111524 32049889,28037969 40286035,35259382 38941064,34170796 34761873,30218466 41026570,36258489
32937247,27864754 29792936,25516458 42883316,38632692 41851960,36012043 28785724,25685779 37246868,32605601 26084497,23234998 35787183,30437656
33273840,29000239 24626839,20932635 43557277,37764085 36987611,32755983 23366378,20180706 41498396,36323385 28294686,25229573 38171434,33981703
37981603,33992412 18922396,16369385 27045251,23613996 41251313,35525881 32928790,29236313 36596923,31033732 28548631,24775466 34144209,30071629
32218003,28433952 32811540,28862182 29264313,25603178 44101153,39388836 29022413,25836068 35752831,30592179 40160044,34738774 33560200,29135960
41305740,35519028 38920756,33832742 34334952,30191673 36241473,31864134 32515484,28454197 24319510,20235778 38526718,33695867 39696557,35082295
27176915,23919425 28253277,24552872 37785694,33786110 46278127,40077573 42434734,37051898 34037865,29519609 37145151,32682947 34969379,30334366
39482274,34631024 31933463,28452812 34086868,29429709 38425507,33856989 26715339,23626429 37628785,32980402 43261218,36666234 43404938,37750492
35719961,30946945 49482096,43631552 26287707,22834423 36164481,30995554 27556598,24122816 33328679,28492195 38685535,33890824 43042322,37109022
28016467,24753800 41674286,36247073 38921341,34525529 37953544,34012971 28216850,24899720 47196136,40801105 40221739,34770058 39604234,34886515
31733666,27463979 34655555,30786013 24229336,21214910 38280653,33666419 41632696,36606303 38792179,33918458 20423963,18006992 46440461,40324622
39086801,34127602 26900830,23177115 35694534,30534660 34080527,29420838 19432557,17231986 40775259,35627994 39881516,33645386 38500578,34055738
42755413,37106005 46480963,41773330 56489525,47565728 34832599,29702156 43391500,38465400 23699370,20267954 40180226,35664361 34054452,30023157
33489492,29222632 42548571,37041308 28038003,24271688 40769754,35689986 33879210,29461312 32919150,29092266 39677740,34096515 35420332,31313668
34009228,29952397 24546915,21707768 27908038,24656243 37972002,33034541 34132495,30397267 26538467,22773993 33207042,28658327 28272172,24928655
55087829,48084587 26685779,23378074 41543986,36817885 25976125,23128021 34197518,29901034 44370526,39578529 34530388,29834751 37129740,32068234
40629895,35547339 32545417,29060846 33654211,28982373 35518543,30341730 37746904,33492471 39875817,34987397 33006637,28621464 45476925,39616449
33867110,29716575 32538606,28412774 36162999,31571759 34514083,30243262 46252551,40424932 28444581,25221237 34962541,30859624 34921739,30367194
37239145,32867321 36495285,32001548 25083827,21527632 22915359,20437791 37876709,33643802 39630706,34729178 27593250,24126576 39032074,34219604
25116940,21659559 34579283,30090259 40613540,35356612 33581101,29355699 29445837,26007053 32694406,28352054 38124210,33984697 23977716,21361953
33640747,29218787 43522505,37488017 31295155,27403547 31091177,26696728 43122116,38383065 32966506,28698553 24829811,21521148 27469798,23756015
28917605,24605949 27940493,24983577 38399613,34271015 50937628,43385409 32884584,28478539 41107630,35984763 41869183,36293071 38678208,33699712
27857414,24029059 40321419,35405473 40952007,35610908 38314349,32908953 43036189,37068692 42907967,36408382 24722919,21240727 40740108,35800567
43101933,36903481 33010500,29381240 36466205,31771105 39608574,34738804 27344490,24573064 19278552,17123947 35721875,31448773 40417486,35792335
34468239,30078292 34419110,29753518 41132235,35900496 34592055,30422761 48573081,42279710 30310924,26144091 38994830,33634809 35378574,30751598
56087418,47239979 19340837,17242151 26550964,23294988 22708045,19703542 31156682,27195471 29357346,25187730 42044843,36468075 32181839,28236498
26289023,22657292 27515903,24342934 51349065,43857986 38683817,33953572 42525918,36935002 30873221,27203826 31317964,27090668 29695138,25891978
34429592,30354076 31872853,28458361 37233028,31758091 37843453,32638520 44239858,38161165 45972813,40182140 28861321,25520489 34412456,29597650
22395344,20119244 32440299,28193476 29099479,25800721 36602522,31483753 22783756,19865119 38653719,34309156 45625332,39385845 40405285,35462313
38330443,32823597 35150888,30343513 26846051,23282643 32612769,28703258 45965393,40097815 32236179,26832236 20415527,18103328 29988903,25847768
34557521,30547540 31041872,27830216 34738120,30438748 38301521,33475137 51423061,44774366 33353268,29318264 18917387,16883291 37927607,33245572
37868576,33322190 26535321,23496978 28513792,24746967 19404213,16847358 36686105,32225376 44392998,38028076 25408066,22346200 32000271,28120755
34655071,29978445 30390801,27260653 29172799,25667239 34566404,29814406 24073082,20830605 33039510,28838083 26343257,23388800 45586406,39057728
50059530,43242515 36831720,31955297 31678131,27439896 30797420,26765668 38906620,33988050 28020246,24840485 38723146,32848157 35783572,31169263
38342934,33378153 18793515,16806853 36345161,32494956 23608353,20680187 34216798,29377984 23211880,20556814 31693981,28030919 33276340,29269083
35043355,30581330 34983096,30429732 33276673,29385978 32118354,27974305 34476908,30067806 41232307,35605542 37833846,33085270 43949999,38232234
33507682,28529291 31414396,27802277 33877331,30210667 33254834,29291879 31564643,27338271 28550270,25173891 38174637,32408531 38248312,33538401
23134661,20499071 41123803,36238725 28305412,24406714 46581633,40158939 42284357,36701072 19421138,17012514 30109687,26265496 29269388,26149467
27002827,23914788 27045871,23471251 41187209,36660515 36190500,32209228 22881776,20157686 57445116,49141068 32917877,28634159 34317874,29524482
38823179,33079348 37750238,34295784 37498819,33094599 22482950,19021513 30507954,26522140 42549787,35586297 31432024,27483927 47616358,41594033
38158510,33336045 40300003,35188328 41840200,36830670 34750959,30766414 33012678,29097565 35876606,31499711 31457189,27745307 39342580,34512125
36937863,32290945 36035213,31337663 39543160,34608558 32678616,28460227 32013632,27432616 36523231,31963818 26511683,23104211 44965421,39449693
28839594,25206921 44271930,38974495 44918687,37973576 34063887,29849711 37400242,31959564 32147923,27921732 33329698,29586729 33369206,28599240
31880922,27363899 29851648,26421353 32326605,28492072 30460239,26810491 29070481,25439325 33450045,29956906 43270112,37547754 33868301,29637390
34517507,30147619 32005495,28856202 31030576,27416720 32802428,28682176 40240932,34944217 30725836,26542328 31427729,27927940 24608200,22033962
34434125,29981872 33924643,29265565 40908497,34564495 36057995,31439623 23706308,20262466 37774477,33344583 33042168,28683347 28629811,25404627
37624256,31907371 30817335,27072010 44812093,39007324 38559415,34284277 52900026,45157467 34114160,30178876 37029870,32488386 43051020,37498567
34021016,30298375 37450344,32379609 36495862,32175096 39128437,33914648 28043637,24723146 29142980,25137739 30982858,27052880 28619200,25452901
39602809,34819778 35815870,31934040 28782121,25222857 23570851,20657352 39325249,34624732 33422133,27995364 34450990,30224721 37864145,32929835
33408970,29478443 27603138,24680277 22884281,20553318 38369569,32551815 33791411,29506622 39795632,34937925 29430815,25028260 43000600,36409662
44302513,39765081 30576608,26749975 43055207,37392493 37738092,32111376 34174505,30318298 36000524,31826495 27530895,24223159 37002372,33152442
32399002,28542528 37864014,33054568 33766996,29517143 33834179,29534530 30021277,26091807 40543757,35231505 27210910,24005657 30399715,26906902
38040774,33461317 33944498,29269923 32145964,28445020 42168403,37426063 30282634,26843618 43546218,37500571 28675316,25308684 23228391,20776694
22784357,20294422 36833980,32319461 31665871,27135486 29948215,25721768 33158667,29123248 30817295,26688903 33977934,29254012 35540283,30907656
35387690,30794172 38129762,33133629 42557082,37262504 34356057,29591330 36523660,31563499 27312810,23494604 36749048,31656515 30721377,27125304
41716564,36305641 27224577,24461975 38801312,33212556 34166695,29291893 38648126,34015603 38469702,34229311 25541726,22110943 44890123,38751121
26915438,23731608 34579069,29648286 21610180,18732548 49106200,42189817 34133607,29483098 32365856,29143727 33212116,28810147 33186842,28956159
33311053,29414916 43494489,38430947 45043589,38322582 50707504,44432820 37880625,33269393 38198592,34113481 32515004,28274782 32671438,28763436
33166138,29245590 28921876,25542397 30996390,26783353 23091547,19983228 33981378,29581431 42217621,36413355 19923810,17390533 30788018,26445194
35472400,30990336 25322439,21811102 28849988,24280254 32105897,28473670 32061325,27549436 18025275,15526780 45174749,38770402 37031071,32031691
42180667,36764612 46028832,40423436 25002562,21596864 40793093,34494368 53010816,44445967 28262131,24249381 29176000,25249186 23260311,20277138
36933761,32248934 35522355,30863594 32116787,27927700 26965436,23614599 31828403,27793495 37714162,32619319 39720532,34306398 35944019,31519789
27333798,24221204 31588205,27209651 39746898,35388376 22480544,19810939 61473396,52077656 32901447,28888741 33056733,28510607 34658989,29966759
46197823,39833038 38684468,33023262 33369088,29462861 19486155,16964316 36354978,31927157 35000879,31030588 28479576,25118428 41464397,36686525
29417028,25312629 32303251,28887624 39275463,33652337 39040730,33128558 42687748,37401891 31945323,26665994 33036183,27997035 43249618,37542992
36656251,31858337 34067913,29741314 30742711,27657181 17790251,15801691 34525945,30079872 28852869,24588291 39201556,33431020 24177902,21095081
33659454,29099192 32354436,28388820 28391639,25298448 27932803,23990178 30469000,25913016 51372035,45054756 34598971,30081168 34765426,30313667
27857642,24449719 27227272,24186360 43633263,37790495 41088907,35364988 22521461,19850943 17742860,15705957 35510301,31163432 22276045,19649038
40165158,35060375 40711005,35498319 33452372,29758586 32876139,29309219 41911044,35380643 22257048,19837669 41913981,36460265 35520506,31278432
29729820,26074493 27105703,24016590 30980641,26517919 38704843,33915398 35308105,30462365 41189540,36261954 33640403,29302606 25328946,21331427
32929866,28927500 29105864,25808843 32227222,27851050 28148548,24322342 23779653,20530977 29147347,24917579 38928840,34088086 43154884,36218548
30775136,25942311 44721549,39938633 45623825,40348373 45311990,39308703 28647646,24949438 49172747,42382599 41685610,36485308 50645558,44556587
32308412,28515809 41173197,35631426 47817835,42055732 48550090,43198053 39118643,34099366 38505192,34013535 34655328,30804171 50878060,43161463
31649307,27774198 40144914,34980168 40201241,34551345 26275563,22873018 37469752,33065024 38270590,33241040 23722431,21322429 28290618,25041399
48419447,40936816 26788947,23602304 29266865,25664274 39060038,33479318 22740897,20435063 40910824,35229845 43258591,37394118 33504721,29720998
37444239,32952260 38254618,33047046 31016839,27505944 34596035,30119533 37449028,32954879 47660745,42213265 31595234,27122312 27958956,24808740
42822382,36823405 38328772,32841764 26632466,23709249 30692630,27407732 31878335,27983789 31127390,27697288 34818242,29311901 34468322,29988047
32898483,28580406 35333012,30649778 40664891,35938877 26826064,22835763 41537144,35606050 29096618,25426147 39802184,35102292 32363216,28773817
33036135,29495256 31779526,27579075 28468715,24530856 43117883,37794439 43179958,37233635 28182298,24696476 42486974,37159342 24485643,21927614
32060907,27581720 24354525,20869255 24016684,20803436 31055243,27841862 34598080,29353973 24616291,21707625 26581392,23432624 32464491,28524325
23602784,20481414 40205792,34949511 44512845,36923184 27088433,23883040 45799228,40062834 32416822,28528632 26712380,23693920 34158548,29216340
31560230,27629165 35330221,30978668 29196887,25334045 31071051,27850992 40102284,35531108 24694214,21387832 43067453,37790370 41289397,36118915
31243592,27100694 35841129,31216197 35933681,30863192 32151996,27987757 27297998,23550297 34051201,29356856 36154056,31496638 38270349,33266270
38430386,33794095 48030351,41012897 29312131,25154816 26676887,23316026 42405207,37345833 37131376,32543013 47674223,41930431 30411209,26768823
22478651,19446715 31807280,27748076 41668309,36052161 33813170,29903968 43211779,37583434 35997534,31564517 35632926,30818588 25408754,22854866
30479671,26640071 35502713,30795505 33036435,29135608 33405663,29214172 32775037,28781297 33972423,29027056 32888534,29239865 46091278,40383320
20666845,18517573 35207677,30158521 35720339,30811169 42137310,37004415 23314160,20685077 39894290,34058901 36733130,31161385 21920429,19353971
31386392,27651007 18841019,16438938 38096331,32389726 36963833,32207659 34810104,29418076 21672024,18988549 39025849,33237416 38457268,33396683
22658549,20424493 41683679,35573408 40755662,35067370 28590714,24506073 27907590,24402180 49359964,41695435 42219711,37029350 24579557,21303665
48267855,42240328 36068111,31164828 38488587,33735298 32501930,28793234 21985725,19650231 29813815,26338897 35059819,31036671 33539814,29311759
40535840,36290847 44041020,37777870 36740546,32477629 16343000,14235589 23466660,20656202 26974259,23705988 28081311,24323514 39133082,33850113
29921534,26380008 46182063,40308075 33657719,29024310 48590854,42192584 36596830,31915508 21321258,18961488 45417636,38984971 50654164,44008534
33951609,29885367 38245815,33997533 42145231,36554277 24056448,20888607 32230691,27833590 43763498,38370324 29064397,25004816 40086658,35535299
30088348,25747156 33272784,29418894 43422412,37948935 35459842,30542122 42601303,36941506 34871509,30232791 35080020,30914771 46585514,40158004
33470025,29935545 39866911,35432355 29988587,26845776 33995770,29607809 38675291,33898236 36256825,31367566 31044621,27157529 38197019,34151062
23054547,20466634 34562484,30204266 30516635,26460498 36439471,31133601 37196422,31767392 37195945,32542030 42851059,37590027 29103893,25274899
32531764,27654740 33074499,28505820 48786092,42647771 34330811,30188844 30529045,26556774 42238099,36695889 28373217,24891221 34476582,29584490
29732436,25867310 28904030,25241105 27744328,23997955 39003113,34453840 50048984,43770705 28508562,24843221 34542833,30857359 33243712,28965004
27766598,24235076 50294670,44865367 37630225,33340957 33938727,29879898 32314137,27541820 24480780,21458818 44746355,38319982 42744778,38018036
37280746,33073943 39683510,35130125 39135817,34221622 38389965,32713158 42030948,37117805 37351357,32844665 41941377,37006332 30742818,26396830
24591313,20973314 27738824,24132510 44473229,37728952 47251138,40518456 29164035,24765454 31424497,28040568 34044655,29731333 43041331,37632598
31755297,28298221 28124019,24570941 32438017,28311469 41302748,35585717 29986891,26185935 37053029,32686853 43899566,38137843 43453136,36811058
30953304,27208306 36021721,31216234 35703966,30640649 29965471,26061792 34473054,30318161 31219810,26645830 32895034,28520342 31157050,26821802
45223656,38773847 31151086,27541131 31688907,27495490 35736975,31511431 24558684,21156009 42434376,36728121 28206774,24450749 49782244,44333256
32244704,27845143 41252648,35945683 40538794,35056690 46196721,40639932 34599010,30418757 41062182,36388611 35212554,29841475 28425099,25404531
29247211,25591059 40631662,35780840 35795685,30640724 32190529,27992015 36180095,32203427 39756314,35162209 40650310,35011486 32673524,28443970
43125025,36439798 30305797,26568933 21380580,19287226 43033845,37778756 25905132,22218545 29728622,25870986 30320780,26753088 39920365,34658472
23397451,20413842 27674724,24183344 39444050,34811668 39242083,34234879 27334626,24185542 38076554,33109281 19705215,17169842 24299131,20983798
33269619,28857256 34433793,30142870 41334913,36196680 29448107,25822511 49257761,43075186 34933177,31326569 33703107,29832555 29140950,25560698
38707706,33907628 45372927,39427700 30938752,26796177 24631743,21717153 37328347,32494421 32338741,28495828 35550376,30708224 34377623,30635134
24085932,21194571 28105492,24853312 22342007,20025303 31218754,27139392 29137986,26111861 30257557,26749717 42837347,38014834 31784965,27620512
27393935,24588934 37487378,33005027 28837649,25387149 33171968,29015400 36151703,31616014 27826579,24412968 45079885,39049399 33740911,29266916
31998521,28488786 27610097,24154290 36766292,31703063 27333081,23340726 35780426,31607373 34855253,30178429 39561923,33543503 28672052,25569348
34293099,30218155 34366420,30332856 28171504,24916442 32757114,28048323 33610529,29277654 35702521,31006930 39151676,33707784 33708181,28764515
43514356,37861437 39006599,34622247 30579647,26472347 35914912,31394566 33416980,28265441 31730056,28386885 39664439,34280023 45701757,39843747
30973830,27551006 31768520,27957492 42078103,36954732 44774826,37585107 17650860,15715340 42423879,36748599 29554612,25892008 28493922,24888640
35751268,31026574 36300473,31792053 28584492,25368527 32314468,28501980 20913768,17927172 26079258,22937418 27892624,24330020 36465770,31982695
22741819,19868906 26130542,22040266 24589722,21695145 42067606,36832063 27511179,24225306 33142806,28755046 36955189,31866924 30753682,27427044
32009805,28017023 41021556,35743610 38009234,33157883 24467936,21947815 32702902,29278401 35657790,30957313 22520742,19708484 38908208,33636827
29194274,25337342 41105060,35764705 28888419,25439982 29403788,26290616 31962825,28375187 34283608,29962461 27723347,24755996 29970161,25491528
49912976,44102361 45166089,38979199 34223639,30314890 32513709,28487885 37667684,32863655 40565372,35670617 33436229,29675513 28512252,24693770
23011814,20803645 38965124,33735356 30667346,26177231 37982344,32782841 40524926,35537884 35270375,30488266 27915470,24588253 35151546,30739079
38327623,33876668 27488261,24281057 38196579,33805980 27823880,24265911 25240316,21164042 27448491,23705627 42820231,37611864 26986515,24196494
35612596,30887478 32594475,29311111 32640799,28903411 39958482,34795618 34495896,29996987 38207955,33913475 39035195,33736471 38217580,32140551
45370415,39898361 31259502,27737826 28642190,24284969 43070670,36677610 41921977,36841373 45101575,38712236 43042764,36749233 36345579,31681672
31877329,27980254 24494933,21610139 34383315,30334471 30297155,27094772 27591845,24199835 35672147,31078252 32965521,28854855 29935721,26650259
36188292,31618960 29274358,26052444 36766758,31576992 34485657,30667330 25320860,21982293 42395144,37272894 30084539,25698182 26476678,23788892
46345334,39712274 40619899,35264735 30407647,26020055 44813644,38937394 38910021,33431792 27697144,24433081 37532109,32136688 36757373,30894856
40970043,34717863 41460955,36361063 35985331,30604019 26434239,22719929 34351716,30094598 50512555,43011596 26245379,22957725 46389528,40952060
36328859,32290880 28183738,25085574 27928525,24685112 33053210,28520527 31439184,27382370 38737638,34152245 41413778,36381063 27296274,23927469
34500102,29302820 29754877,25543044 34982280,30845850 32331477,28152383 38375217,33310581 46005965,40466045 39575481,35132515 37344432,32876325
32271608,28644003 28077671,24838943 40965366,35626406 27818242,24609372 26056800,22872554 28530811,25039855 35866232,32264248 22901471,20043989
34454138,29605749 18525447,16494810 41205106,36188470 31191264,27966549 31328760,27858560 38070481,32496397 23803675,21402973 24723893,21334789
34324001,29451473 27215224,23820144 35741423,31347886 48527997,42289936 36103678,31557770 31272629,27690998 33828087,29584628 41987930,36065693
30630769,25798430 46921538,41165952 30960575,26851708 41383410,35891523 34886828,30337684 29953226,26458140 29942249,25368127 40914994,35620904
30708907,27498719 36409205,31763468 34117061,30470927 27686159,24301853 34376143,29726552 31677555,27633696 38835569,33021653 17546922,15526700
24712984,21684067 22248965,19317622 49315744,43680477 31371079,27155565 27713350,24634657 35381934,31045796 38010623,32134283 33606890,28573437
22928618,20391001 16436610,15156508 48263908,40425910 40461109,35404434 44429360,38052650 52053444,46076042 31041830,26327560 31662770,28221664
27663997,24532166 36121946,32172778 23313545,20040966 52032899,46392778 33338166,28732870 34386087,30112054 37018700,32533009 24726404,21441221
27719537,24366983 44718601,39102540 28188642,24844298 44515243,38486131 41951509,37203367 30704835,25559973 33696618,28458360 42843743,36648055
33748887,29598833 24430981,21406803 30238276,26611262 37247002,32938026 33677821,29983519 33967377,29677139 47360645,41191141 29653825,25736747
26278420,22697644 37958349,32723587 30075608,25859441 41906947,36331483 30164802,26644143 27908640,24485687 27367696,23669600 44128253,38263044
25093945,21930026 43000803,36843673 29000052,25552920 28349795,24940256 35313566,31519110 40704948,35001946 30035015,26161458 45052192,38049538
31530604,26990675 28618518,25387961 33991636,29526923 37681501,34003139 22992564,20244730 44970528,38715177 28558407,24880590 53483107,46148811
25778149,22200657 32619220,28998495 43018905,37447892 45553068,40431077 28423527,25036573 27681387,24620503 25154345,22207604 33221233,29255244
36698115,31363005 38595808,34008058 26128859,22207048 21960595,19766256 32812770,28260126 39265828,33985186 28118527,24713397 27871176,25031771
32822067,28896511 25937616,22758984 34631469,29116953 37056842,32140673 45788824,40619612 29448176,25723389 23809437,20613949 38436492,32977624
27822055,24750118 36644069,31203648 32428407,28775839 34720284,30196978 39269397,34464697 31361693,27601384 32339366,28659320 32289099,27966644
20423108,17657963 25618100,22317631 36279870,31456238 31760711,28152031 25730474,23089321 25872872,23007106 42781426,37446550 47164132,40430747
27590709,24390434 22377954,20160527 29853747,26103972 27565950,23424807 25545759,22231690 38246511,34057892 38887497,34158652 41418075,36068278
39132441,33589084 36035978,31442807 30915132,26924385 29188581,25195122 42066833,37239433 29458298,25144150 32013080,27917690 34080167,29814548
30795133,26437438 29618593,26082808 39776438,34556258 24956675,21754308 31935168,27360058 37028137,33220533 27788122,24864929 42164849,35815544
30465706,25540566 23364796,20760811 30953987,27634559 32656366,28289176 33248803,28947785 34819904,30232889 47146026,40919076 32384347,28305760
30144195,26809494 38182169,33200458 28074265,24645841 32113530,27940420 37408401,33110524 33251305,29496260 25813917,22874574 39510483,34520890
28382251,25133167 33977153,29667520 35444582,30565500 38335887,33399233 33822302,29394808 38011152,33314744 32060964,28428793 28581779,24508882
31680050,27335916 37255447,32779778 31806514,28468164 43319135,38420936 28513738,24745272 36544005,32232080 50448128,43865600 33461145,28400431
42558723,36839071 37766377,33243939 23147194,19699354 39070335,34050721 29134912,25125300 41471790,36612652 42149261,35394189 29600950,26129736
42488368,36960901 20112214,17629390 41543822,36555744 40814074,35761150 27616863,24696684 33857610,29819077 37438263,33243393 31801886,27720742
36835440,31416024 38556961,34039182 23390543,20463673 26961290,23138874 30592622,27114565 39281243,33739377 33896145,28790538 33855220,30033486
24615536,21850302 48536992,41479491 25936017,22517717 28276315,24681394 37446489,33071422 27617515,24458199 45781699,39201093 29367157,25922832
37698193,32497779 39410826,33464952 34170637,29745919 23013971,20146656 32184600,28024842 33479234,28935866 32435357,27692284 36051640,31628816
32033519,28464062 32351163,28292546 38362892,33871954 41906215,35928860 29789287,25548216 28771478,25093697 35062595,30902406 44558424,38845862
34120145,30042129 40251623,34513712 22960769,19975628 38210837,32910404 34154467,29917350 34843885,30265572 36477058,30764071 33365468,29762221
32692671,28564713 36029058,30857739 34924996,30414084 32460378,27940814 40036159,34501045 30528119,26925172 38787320,33863716 30203866,26014005
25691801,23172651 27487766,23823925 40266204,35527550 48664365,42127814 38607098,33515943 35874290,31709439 23368844,20390956 30180866,26334233
38720140,33494370 37547430,32623068 38158534,33294264 40389020,34747911 38072398,33805258 30810017,26208359 37008956,33067367 49667047,43211452
37507673,32441506 38741741,34076926 28307281,24628062 33683614,29384686 34501798,29854006 34556293,29606476 30204626,25940900 28118599,24154643
36452212,32081756 30257261,26517939 30462101,25529089 35394274,30079894 28974695,25205176 19947615,17751415 34891439,31467893 24853953,21363503
40375247,33970169 24133158,20589302 36454196,31687311 44534247,39050664 25996494,22231875 36961137,32108162 49382447,42263669 42726988,36528803
37538323,32186663 21751587,19318870 33836310,29960774 35673594,31063622 29866378,25658884 25615743,22094136 32163188,27348574 35179517,30604147
35618189,31145742 40694110,35155389 39081070,34650642 35450573,31529402 33346092,29142567 28507483,24922322 27676154,24089913 29575449,25874327
27131806,23807377 39565790,35045987 28843147,25263801 36839298,32300071 33597315,29588434 51304894,45028466 49997164,42970152 37063164,32276146
28565708,25056794 36124097,30999272 44362712,38215606 34741987,30529618 29938587,25724346 25877598,22542863 41072525,36354069 35186062,31190715
37011366,32859362 39735712,34336029 37981286,33071197 31706885,28044845 38995467,34022334 44731170,38661829 32889644,29109616 36146323,32323910
35959800,30732330 23416051,20639550 30798554,26846183 39142113,34575720 26783816,23758624 23110625,20319981 35508744,30824882 28134067,24567032
33922300,30340169 26700537,23402778 37228165,33459915 35966716,31369529 40031359,34397927 26776915,23521827 33476277,29150399 30941348,27580844
33986079,29708709 47257760,41752975 35820505,31207027 35809101,30928554 40035433,34473338 32866518,28594526 42005739,36990528 36374169,31385666
29238060,25737791 27729335,23897823 33024830,28561147 26940566,23174211 27910795,24626057 32407749,28920633 26553877,23262539 28808561,25181160
23748197,20695402 35336888,31635085 44125047,38801215 39700947,34257922 33164025,29106035 35607135,30652627 30627072,26254330 30791333,27440924
28228891,25393999 43382068,36365152 29965445,25717891 55287535,47871554 30013956,25487208 23670776,21043067 39069964,33907056 36141954,30858444
29337781,25769074 30583657,25820692 35583512,30855491 27766541,24022789 39938401,35484511 30464523,26159602 38278802,34360106 38941076,33679126
41877524,36268817 43930484,38079686 34883245,30656763 23599888,20268524 29519798,25856692 27011118,23218483 35791010,31560421 40585486,35586710
39805229,34602473 26106141,22229096 41847536,36129533 29795086,25241876 22025693,19734978 31902635,28515308 40820265,35792432 43372198,36744625
46083935,40448069 23616613,20233029 36755513,32175234 51522115,45460893 29730277,26332374 31128216,27881712 43449556,36925160 29379727,25354290
38359792,32153332 39081248,33920767 34800687,30561028 48485154,42037214 39922544,35302295 18671084,16684817 31868047,28930468 43592959,37799348
27058519,23571352 25605896,22078558 31100838,27329534 26606557,23328600 41777402,36759496 41989993,37000510 43670974,38402033 42923987,36970881
43791949,37620532 30426487,26808394 23348693,20375772 45672100,39821989 42614086,37456461 27573976,24154953 30177773,26582724 33478235,29140176
33337522,29014224 34064179,29495963 26535366,23360189 52174284,44444484 48892041,43192431 47709490,41507030 18255904,16151752 28938477,25412458
42943919,35960384 33703024,29698285 37690011,33640681 27446823,23706270 37318501,32313245 36377866,32637721 28402573,25052877 33122150,29010057
29385887,25780513 34754854,29278362 22428311,19989871 23935748,20803520 42771263,38156802 36278130,32194838 44958894,39285651 39921763,34993965
29414231,25973138 35263152,30855992 34180768,29726222 47424423,41627574 28847036,25411359 23050739,20433508 34180362,28891046 34780245,30998557
43126753,37580268 22095493,19543929 41285007,35488679 45413350,39880798 30838263,26321091 42483137,36804812 47468023,41541028 40650589,35861355
29390951,25750658 29562251,25549148 38445194,33407881 38112126,33497159 32942298,29070430 39720391,35104421 20270964,17419467 46233021,40069821
43821139,37934995 49491056,43938610 23236426,20203651 37045194,32773011 30597639,26751267 35821507,31379484 45319028,39565863 23813799,20770062
33771524,29085828 33625704,29023122 45728902,39137207 21876850,19008169 23183801,20264322 48358934,41651301 34702540,30222645 34538818,29698639
23060473,19921496 26838804,24306921 40209763,34165381 35733832,31690049 27282163,24070636 23250304,20318108 38086871,33099007 23061466,19716612
31697048,27872937 27998602,24580462 29127398,25359936 39179230,33968313 45232329,39680498 39879303,35120122 54284164,46427474 42823512,37167276
26823689,23792391 29765622,26232042 43494660,38434639 31346952,27828194 32053179,27935810 29662115,26455014 44186494,38146801 25250810,22252609
32037551,28272303 25889874,22410538 38781520,33148990 32109863,28620624 42691919,37425841 35367303,30874480 26199470,23397360 20553856,17714949
38630208,33763734 22050478,19489370 27674751,24100650 21399254,19293452 40420321,35140771 25119814,22221634 30201633,26110053 29265632,25459226
38910443,33450626 35049654,29941312 28110760,24229051 58432456,50886097 27763219,24480967 27743859,24540149 42072360,37286479 35621220,31772056
47210410,40971421 40640208,36276777 23487149,20886460 40829610,36121086 27184488,23671014 24442661,21653393 38676658,33927826 33187723,27315013
34426792,30682050 25754597,22508717 37778228,32791659 37566925,32870907 27993787,24243445 32190439,28874408 37524630,33023052 34157163,29495045
33051435,29713741 45423193,39279472 48758361,41984202 32675322,28736088 44135394,37775140 33559841,29418874 43877956,37895999 44597428,38118674
31170541,27426078 42360855,37205833 43309462,37564988 40983777,35126825 50633638,44111541 36211589,32210783 32184684,28557603 28521400,25095976
33516935,28243152 31978526,28255562 40214893,34800638 31634760,27865529 44780832,39049715 37621071,32595807 27512638,23976850 23066420,20129282
34742813,30369031 39712980,34353650 33702458,28869637 34388596,30185186 38787280,33845214 27277582,23975654 37873681,32894748 36799701,32306436
26891923,23322382 34584796,29711296 23227912,20575273 30693627,26603761 23859194,21197480 20927230,18713858 26683484,23875952 34135948,30043613
40644238,35643123 34533951,29733004 30236708,26246429 37316006,32733844 36124164,31064854 17554385,15687681 38107024,33149808 43687001,37897408
20959795,18938827 29434979,25354991 23074289,20576779 32290349,28538925 30759568,26420590 29517040,25502614 38572668,33818955 33673680,29675443
35490982,31287064 32943616,28699863 36445228,31459766 24286183,20726873 35205101,31165624 29162243,25648546 26361778,23239224 40278302,35371796
43884317,38097902 39035665,34312537 33578374,28669860 26586596,22974931 42857361,38121974 34089853,29250862 38253300,33282552 27442767,24455426
39961349,33586124 19237530,17047300 33237312,29350805 36279785,32393506 39946039,34668081 38101085,33209528 18853208,16647557 24604553,21246815
27499231,23628156 34881292,30159260 19969896,17789756 44489316,38584801 27470715,23858591 30707361,26833758 46496820,41320186 22331328,20102323
39543127,34655523 42740493,36912590 46390373,40603972 35604244,30425820 42249814,36602005 48168760,42519752 34646350,30385923 44186483,38062315
29647350,26624064 39118866,34562378 26566248,23316943 44096316,37491925 36458402,32116491 27026592,23875949 42934043,38391071 43759412,38878233
41025469,35034308 34329377,30006722 27240172,23727041 26551283,23139587 28569002,24667243 32312050,28046369 42707437,37290282 41038719,36055501
30311790,25336256 36806940,31859260 40726515,35474771 15834341,13894981 39040234,34000587 33403042,29396972 46462513,40766670 29394456,25393845
33863007,30308648 35067947,30519516 33396967,29517234 36792641,32088535 35039218,30373022 40032670,35030330 33511099,28929823 38054921,33947003
22535588,20042547 41553579,36642895 39629818,34780560 31575874,26785709 25114398,22041063 22931321,20150221 40045015,35741648 38407599,33212197
28268310,24392780 30273827,26849843 46598020,40347271 34261549,29212672 30931744,26899368 38755323,33521732 34962031,29614455 32814854,28509699
31011482,27320508 33951011,29509732 29035938,25177522 34683080,29838881 41692803,35748387 36646164,31852495 27839249,24316364 33386931,29427598
46486543,40418848 57808850,50272214 24036150,20981258 41588698,36816270 28877639,25278628 40511854,34310214 25534706,21973587 33900143,30053833
34215280,29988055 30667611,26896281 35263061,30246862 32988031,28309297 33480449,29468324 46344998,40315001 36308265,30681782 31834850,28053115
40844621,35360355 24343391,21179049 34640705,30216723 29131664,25378709 44841884,38864694 35887056,31567796 35224020,30797568 26876102,23936315
41166449,35559778 44001912,37571530 34088976,29802882 30916256,26629050 37429184,32620481 35030825,30378747 30109759,26014740 27603362,24296151
23864719,20983642 46323631,40406133 31288012,27876396 28611739,24711084 36574237,32221863 30651810,26349544 28659305,25318463 38304795,33424128
39713782,35027890 27254990,24397097 29162389,26340952 29470688,25930572 44390390,38813992 26429271,23058537 42937776,37881887 32144791,28464868
36986507,31705733 31018034,26907431 29314682,25765684 37624023,32378876 19021714,16691291 24988801,22494130 29437750,25789584 40112825,34428331
45630868,39680903 31538387,27939477 35808230,31428573 42919212,37653748 45470761,39178605 34613706,29885020 50427496,43892550 34647028,29897049
38574542,33704572 39655029,34348424 35463771,30624621 36658399,31831776 33468370,29428595 45872042,39535902 42334420,36551362 37946097,33826733
38085971,32375122 39525372,34399440 37232510,32864182 36631428,31074732 36914288,31923666 45905725,40111385 35551474,30498774 27275588,23509906
40382645,35112704 32344204,28737719 29223246,24988923 31550254,27812478 48787512,42432349 36105472,31095111 34639374,30738517 38650312,33732863
33319003,29315339 49907976,43760991 37638098,33212185 42964579,36597467 32556809,28076950 34576825,29839774 27237794,24010705 30365629,27067152
33439930,28811185 42098398,35998032 34681772,30141986 42164552,35865993 24314123,20331604 28656013,24833187 30643439,27085489 26199154,23622077
45981609,39383948 40046798,34579098 35372000,31369373 27060825,24014199 35018199,29934699 36824590,32121632 40659731,35403042 27910499,24569936
25716083,22591297 38095911,33067817 27720069,24484351 23338899,20419304 53079246,45916411 36499025,32393313 38413246,33779879 32796281,28755280
35234142,31300697 39478823,34366987 37401203,32911927 43827932,38062521 43680655,37636940 33170514,29455462 42846778,37307195 26066932,22863768
33462717,29611269 37142552,31951574 42149913,35793062 50278935,43057416 36735343,31875621 38194253,34154098 26190038,22885692 24136948,20739002
37767200,33351445 18310633,15898438 30038138,25879676 35351405,30352658 31673459,27914005 36584539,32163616 35412211,30956801 48217885,41763710
27466859,23546306 22184250,19463790 34115392,29665190 29888138,25656979 44842239,39296033 33753566,29337035 27386565,24232758 34247966,29849378
43785503,37007951 41455211,36049295 39121958,33856599 45266709,39408361 31943812,27409065 34614952,30348026 45395038,39452955 45133275,39729622
36877198,32485267 26697553,22791819 28328373,25117317 49511086,42712235 39624629,34844028 29568256,25931943 41510194,36077849 28448496,25264617
20670100,18673612 35949696,31928398 30236153,26447485 42214253,37757408 28444694,24395463 31223414,26791766 19173482,16799772 28459814,24745421
28353118,24735354 56398962,48237872 34993319,30851518 27733743,24789524 31168060,27396445 30662081,26508786 21896062,19420569 32456030,28321214
25251322,21369890 42197051,36901450 33848736,29645169 33818126,30171322 29368422,25761906 38921171,34212720 39903627,34669297 35102914,30746446
38868015,33629288 37354464,33105516 42649809,38177276 34523964,29594898 42767860,35878797 28155089,24841463 26026007,22839826 42840665,37167939
35900503,31518339 35151413,30314017 31685170,28092229 40506791,34510367 33979851,29258085 46730854,40120103 24314555,21237756 47009764,40138581
34804928,30068326 37921101,32618374 36162782,30877920 37966696,33265636 30855060,26962324 37561939,32809485 31170717,27228648 34326951,29983406
31469327,27269230 30194452,26989494 39026155,34149810 39378568,34714310 27356675,24229561 34264382,29909977 36991039,31780548 22062848,19642038
33301997,29238579 37488280,32515679 27587651,23964735 50287473,43884869 45543187,39363749 22102950,19178652 35372386,31000210 45258330,39000783
41093158,34921227 29996134,26127359 38320193,33588335 35700613,31055322 46517794,40956035 41041180,35968428 28334561,24475304 33091615,28386109
35173797,30503219 41545116,36461434 30599011,27031449 24812812,21320670 26709030,23210763 37603133,33538444 31398891,27654834 33360481,29767626
39742484,34750049 23445885,20089864 46045174,39476689 38707095,33390183 33539717,28835049 35806048,31812308 36425124,32028663 30416050,25970059
35882536,31530320 39017512,34326425 31773145,27195142 46180407,39280422 25554997,22719719 37649875,32249184 37110293,32986802 31032403,26785505
32412434,28549113 49430767,42195281 35442966,31058449 32721180,28161099 33880172,29846530 29341685,26210823 37418790,33441648 27902979,24539945
17831555,15778297 32403600,28110825 34901644,29773647 34933974,31087899 23461663,21279407 49993982,43767178 31183252,26897594 30239994,26588039
34386361,30478387 25154079,22093038 44394356,39094883 37552878,33039730 40387686,35411909 33340261,28564783 33357328,29331275 40030667,34882155
31142450,27349561 33993862,29819773 37916934,33436456 29877063,25512384 35872924,31504274 25491310,22436346 23886479,20689309 22356258,19972038
39091372,33604270 45185079,38829028 38547546,34183422 25131645,22085993 22709682,19934814 20175833,17704130 38927959,33886263 37243405,31612243
35007499,30271124 33986751,30081570 34160437,28521585 33356476,29066794 26657318,23086647 39989096,34895776 46508019,40262099 29481189,26575640
27966516,24501788 32586698,28475875 35148128,30725361 33543283,27845185 31642463,27696511 42517116,37316410 31492203,27368915 41596332,36347815
46812921,40955391 38838634,34751343 42450975,37087326 29796704,25368522 33592664,29024871 26532974,23601283 25220160,22510649 38816321,34271487
36735413,31419314 30311670,26177930 32207583,29114301 34995525,30295530 39983903,35333852 41281213,35027204 41380463,36559854 26966906,24016248
38511188,34025268 21044701,18309871 33086893,28972837 31227604,27157267 27287559,24073673 31976982,28162818 36413789,31857223 36436058,31943931
32053694,27611563 29405905,25880131 45003880,39752102 28550189,25227408 22100592,19716628 19621871,17629482 42409075,36904634 38034857,32565301
33096478,28750428 23342314,20543403 36535549,31959109 45098474,39666047 34185384,29141822 37127038,31980268 18499816,16786645 25357360,22651288
34644732,30226443 34954953,29789402 41303441,35708129 38654991,34658684 35878371,31032539 26128527,23160477 37867987,32658639 38774461,34033285
37450928,32805066 30910653,27248706 35935948,31095785 45399379,39544000 33743033,29470042 41513224,35706116 35913850,31039504 28558419,25313085
28884228,25579666 39880229,35139038 30039683,26139423 40859534,35994417 31372409,27346683 35807565,31191596 35096543,30966096 28686392,24542053
51539374,44423882 34026401,29949969 27160199,23806427 42499743,36127208 42689047,36179201 32212342,28486431 45410466,39877717 37524819,32893023
44365953,38392259 30212449,26439695 39454540,33933782 38170323,33376487 19585578,17481735 28609268,24787365 32614174,28207803 42623743,37780937
32871374,28736870 31238571,27158955 39902631,35002168 34166303,29632488 32116368,27990736 47540972,40597268 33113921,28941657 34847664,29986953
25081032,22104726 38496549,33414560 31482592,27740458 27535687,23941069 38959926,34254752 23173249,20128181 34118389,29639874 30934810,26965293
38636001,32703637 38813404,34135374 28855750,25339364 45324942,38901972 44745933,38240073 20808387,18479837 40845883,35110042 28550137,24651582
33849713,29390167 39925310,34594088 40622176,35281130 37509226,33029861 27563922,23852458 33245860,29064322 33646006,29489887 29449578,25926444
23174147,19972640 34890178,30731769 39602757,34489111 37126173,32039036 27630010,23753278 36212235,31602038 39234922,34300446 47164553,40549502
38163472,33268304 28329098,24066954 30899980,27008526 27370704,23963294 27303696,23213115 33852616,29784002 28229814,24979854 32477907,28174164
39366143,33816665 41749974,36590464 37482263,32262065 27004307,23771642 36096336,31511573 37187951,32649158 43262368,37521256 33470323,28534480
29682353,26229732 35077660,30834343 35362679,30617623 39663926,34848959 28438060,25004040 35809446,31325607 34280378,29879778 33891699,29669490
31502521,27933460 30685562,26751374 28807659,24935045 29737166,26197075 31873045,27973285 36669434,32039049 37590534,32838764 30982410,26823495
42576718,36978957 40838557,35126442 38910237,33976882 30361772,26611178 27934572,24598191 29066063,24662119 36395472,32131615 29921080,26245937
38711358,33356022 23584306,20893114 28424688,24975952 40586839,35244836 39685652,34460709 33507692,29852162 38393947,33242416 28022399,24805491
47478079,41953795 36985946,32057394 41968320,35661484 40976357,35049793 32004868,27314737 31992682,27534781 44499772,39324005 53575848,46128840
31452139,27266593 26334085,22605914 27457554,24261679 35126478,30732940 30061755,26416708 48610455,42832208 29573657,25988146 32978180,28269580
36807860,32781581 37630554,32948563 26874909,23746080 38469614,32939912 34181544,30129189 28762148,25237276 38128599,33379272 38498521,33631605
35681480,30776012 35890311,30568026 39024159,33639581 25399296,22487002 37195477,32379336 27930593,24643764 26040518,22328326 33238970,29594420
44899933,38665047 23331208,20353081 31093140,27436283 40916320,35528865 26950364,24002273 32452443,28693829 33976118,29231015 29481757,25453993
39397314,34760582 33675333,29483318 43235279,36480015 33923949,29720301 32782209,29027863 45814135,40451563 31044144,27000675 37075300,32263219
43841938,38128094 46575812,39878289 28079082,24232943 40422971,35076843 38767032,34551634 38168460,33369419 33766711,28582741 41582796,36198924
40788800,35386465 28590541,25473829 24618211,21776939 35191434,30286757 44504725,39280593 27535343,24154844 43633262,37930901 46612107,39430867
29088023,25272231 39715847,34513029 23450305,20569148 38658961,33256768 32765894,29024972 38614711,33794564 29243145,25127045 33056195,28980458
33219264,29050834 42125884,35915921 42132049,36403458 35949653,31261910 37634779,33007359 35977683,31562409 33178749,28697745 19603642,17060269
44981946,39290012 38190431,33503859 29867971,26443680 42436713,37054610 35512458,31181207 33814544,29130014 30249017,26846986 34072301,29444754
41204720,36650170 40016573,34373627 41363835,35481569 23883816,20800741 44243097,38429811 41402174,35981792 36767434,32286711 37995442,32051942
26644560,23756445 35754716,31192087 39007949,33475163 39348420,34904370 33263951,28429681 40481939,34367573 35866189,31127190 40199082,34638204
22629788,19866448 30433831,27072550 32654321,28593389 27216529,23343273 28942478,25732365 38688012,33078510 24773304,20969143 32358972,28369804
28008301,24272113 30563523,26481320 47600760,41179779 39020152,33761619 46475248,39851157 36130739,31670324 36164744,31514153 28370333,24764837
28965107,25289405 39040229,33506910 32406598,28091773 37685804,33114395 28185653,25121441 43861294,37817750 39658381,34368193 38172859,33085169
34616018,30143428 28910211,25761743 46690158,40922265 39163942,34012245 33328947,28521910 35043182,30715747 26831739,23663261 33784600,29355541
35296209,31060992 29974259,26326151 48511839,42765913 24125429,21301515 43955468,39355522 38520352,33283982 38393965,33852837 34864577,30423287
44403804,39578634 32792334,28740620 24617993,21304178 46719281,40700964 28615250,24763481 35111713,30974983 31158686,27025828 33686023,29822091
35328015,29931230 22507911,20174620 33268139,29407838 30954916,27002656 26085243,22985086 25645557,22870187 35002212,30301941 36685223,31490231
26194009,23300370 32435931,27368163 32270940,28361740 36544950,31942852 46742883,41066670 34904734,30456460 27434450,24670830 38806875,33680304
49488166,42727307 47862698,41478529 41666642,36570295 37351337,32429343 23413818,20453596 23541892,20412970 29923426,26779563 33996519,29466739
25963003,22627950 31491505,27727800 23681519,20547246 36777974,32697626 32620311,28448222 44433159,38933368 34263557,30004678 32553689,29015193
25808818,22168205 33436648,29818412 27592850,23357052 29080084,25021325 33720234,29013368 36812352,31925107 41756121,35390572 33191137,29137475
33951796,29935138 34323211,30175739 24522315,21150206 31032715,27772101 28655328,25022407 33676314,29395936 34684273,29876934 29563999,25642213
39400792,34646291 47810732,41164108 23040215,20777775 32035463,28017972 25756247,22522962 50470473,43574974 34182695,29760504 24010244,21556155
34447217,29532564 41886217,35351972 35979144,31517704 23234514,20085121 34490014,29437495 40359467,34437422 44067948,38073712 24831065,22126607
32792951,28850946 39763242,34465598 37189624,32492836 43456154,38439607 28723916,25337521 37706318,33036451 30528903,26608543 38808817,34733016
39957753,34995230 30289035,26470346 38341257,32683824 32256022,28108016 34127287,29691590 38902165,33930266 46886343,41229774 47834163,41989314
31193824,27379354 33557596,28758474 42726808,36894477 27293410,23974760 38525402,33982650 32090166,28024802 40715123,36171834 41864496,36415119
34274024,30138008 27188375,23960183 44659705,38545192 26749474,23469217 39947873,35080041 41027659,35908736 42002868,36650922 41848321,36808363
48893522,43591814 38400951,33696982 24957036,21568390 52335647,45050993 35463433,30739475 43913333,37988386 39818667,34491887 34996414,30135679
33119063,29128791 37863941,32961972 41050395,35745801 26603280,23434970 34572074,28982195 32403329,28582785 30180948,26195502 40725894,34887775
40897561,36536721 39700162,34794438 34939827,30102989 31454229,26976559 49085851,41387607 34317967,29730118 37933326,32367031 32418977,28305646
31990676,28103741 46946524,41338575 24144709,20817414 31684162,27372480 45997579,40077026 34259188,29749649 29429832,25805315 39869399,34827706
25298131,22572279 44252083,38345750 31035786,27066516 35136090,31045380 43156418,37920807 51586846,45418195 28875394,25294336 31358619,26480570
39897293,35070458 38702156,33291408 30486291,27035284 37247488,33216389 28838456,25248930 23074161,20669974 33481730,28633073 30567701,26537397
33432800,28680012 40198183,33999981 29294423,25584358 26975287,24068507 32435627,28038492 38074683,33267670 27725676,24411425 37137940,31662990
35172439,30236737 43205375,37817885 31676286,27984718 24805254,21830022 22363750,19685401 36895677,31523660 35794988,31274644 33909923,30281035
35750272,30329513 36012614,31467202 32989064,28446865 38783248,33709629 38304374,33139782 28076392,24744367 21430052,19420831 25433615,22922111
38419686,34272610 27766885,24499053 32460922,27383752 24500726,21008329 44240964,39092181 37042474,32461518 38897711,34205982 29236689,24758219
37911109,32864895 26751766,24117375 29207293,25856238 37718558,33410711 29057588,24924200 30703691,27223668 41507317,36900573 37298332,32722276
22175563,19904052 27411782,23952854 48670978,42429133 48997940,42566817 38043237,33718065 35871212,31267385 27105219,24272128 32510576,27861695
28766967,25096059 40289830,34510091 29788626,24434140 28252542,25038353 38463448,33235261 39912038,34598833 34940257,29950348 41874546,37321599
37621138,32163526 25297269,22013328 23474947,20897583 35970112,31194120 32585904,28510244 35507142,30900834 38558412,33310208 37729438,33284017
38085966,33679670 30388754,26790704 35242415,30482866 34138259,29811489 29754246,25930210 39939414,34589012 35270974,30221990 45160530,39017567
32904419,28632167 30159851,26929336 25240777,22353404 38629202,34028202 34386593,30001634 39808744,34609437 36306010,32059207 46684009,40498978
28667467,25147540 34070025,29429505 33589933,29697137 33128791,28965431 39410907,34521326 19255867,16867148 25843408,21799082 40877706,35551032
34537970,29593469 31523399,28285687 27021254,23843048 23663691,20243911 22732466,20355096 44121860,38067555 39083534,34171138 21498022,19172389
39713306,34417402 29029336,25002807 32577734,28759710 29970764,26899370 34751883,29717169 26233257,23223316 28183843,24871737 39242129,34378520
29089293,26087011 32303760,28752711 38442252,33383990 24737261,21714121 18596594,16384795 27395251,24244612 28422171,24662041 42439455,36566730
39555415,35430623 32981059,28495969 22130845,18977534 38543191,33579816 26122330,23046304 36176477,31203050 44309019,38745791 27759104,24411900
28074252,24894564 43340096,37412841 30742824,27022016 23012778,20676158 43831209,37835159 19493672,17269486 21840749,19224588 27395365,24150815
31771212,27763641 27708505,24376373 47969529,42539495 35111997,30311634 38786865,33888948 40001764,34172363 29275115,25759496 33468344,29400442
38842567,34489026 40932104,35955811 37508038,32332396 39792631,34055916 32513083,27786302 38182354,32757347 34953282,29976353 27284944,24126218
30683839,26906019 38657849,33485360 37126153,32887560 29457610,25847110 30801629,26995164 46533717,40409081 37755529,32477339 36875881,32088296
30455934,26252081 33337423,29093911 17083642,15011086 40708958,35548528 30727386,27030296 49671746,42983521 33058447,29496200 43712775,38256296
27977984,24263715 28866726,25438652 28082259,25460667 33537940,30012754 38082430,33753312 37980127,32310722 31688315,27575381 31945296,28419426
42804182,37024762 32469422,29325061 23245283,19582983 38547380,33247369 36565762,31559299 48635946,42111803 39824741,34441040 45388819,39516111
42213468,36703513 38822892,34447858 30167507,26383515 36439106,31884816 34298683,29735485 31731392,28163622 35447239,31016507 33117367,28822546
39105667,34219682 29106101,25888877 38996819,33383400 21735276,19539119 36328253,31759175 44104716,39159665 28790687,25016209 43534878,37972138
33897551,29201450 36735578,31582565 41483689,35790820 34512492,28726319 37966001,33083288 42371240,36818915 28294812,25381621 33305447,29785981
37451692,32571271 23595136,20869384 30052679,25838210 33523697,29430567 49516754,42865878 34168979,29523573 25186521,21776614 31457090,26504338
27971554,25047284 38689770,34095231 49706918,43535085 39577049,34984023 34757469,30492923 35544764,30940667 35278577,30715159 21550413,19075346
37906600,33650338 41659898,36124131 32726095,28215194 42800121,37599898 45184071,38955429 33477682,29555108 37946741,32690875 43092030,37981369
34134110,30497087 39260850,34164801 39335671,34199388 24955648,22005649 44576043,38841289 33433568,29085633 37044401,32735814 50351293,42550332
38381220,33839886 36794287,32941538 28267875,24252035 40790046,35974276 46665137,40998750 31501494,27372360 23892116,21432751 22995453,20189306
28810505,25516180 32718310,28849212 39681936,34527951 43871533,38384377 27137852,23475389 27861504,24080049 38757750,34001108 34804556,29666804
31728665,28549550 28593236,25730883 44138165,39211976 38821128,33944946 28747382,24699612 40290322,35496697 31118909,27602615 22944102,20292130
36971737,32285741 21838158,19328472 46073440,39115973 48025796,42308822 35733857,30835265 36034373,31102020 35871130,31178702 36749814,31402097
28589064,25071285 41410322,36631228 30813724,26436893 46068203,40568910 51085910,44225822 27063133,23398193 29985475,25943795 36218438,31361234
36982255,32551872 35947825,31161435 36885663,32489199 32287566,28657990 30154839,25925227 38480435,33439544 34185679,29750443 31066445,27725663
33191947,28434614 22347251,19631966 29627944,25493030 32989461,28584855 34266389,29534467 41321320,36360923 42707253,37217342 48542149,40887738
36828535,32214456 38390567,33166799 32819632,28579661 31094776,27812228 32269129,28409196 31519544,27447859 46512248,40831827 28741530,25541914
26886237,23466432 30325744,26016870 32434919,28587610 39501112,34997928 33831133,29409838 23830205,21177208 35815120,30970012 43523427,37538849
29386368,26141659 36856464,33072597 36725842,31950887 36206834,32228165 43068236,37887985 29955040,25759017 23036908,19775812 36569406,32322193
42371196,36290675 34309012,29218230 23668795,20521164 16675084,14915346 38371325,32611250 33432496,29638065 32816109,28600047 24718482,21677180
30592616,26740242 29363905,25468453 28757363,25152397 36690232,31721262 36965149,32146301 34625252,30291714 48161683,41826634 32581433,27743367
40512095,35269982 39110791,34729563 26493378,22937708 29950104,27142120 40300313,34129854 31540649,26871144 41091048,35678815 32705297,28583463
37592507,32742730 39827220,35087804 40138507,34526595 22029781,19710536 30380080,26571430 37315316,32874157 44806807,38384759 36873611,32033750
42631313,38030965 43213908,37668911 48191270,42325596 39441847,34700051 41937591,36154916 23245592,20305229 47039003,40936319 39626173,34713738
37222116,33115126 45820978,39942758 32058284,28105803 21820489,19117359 38963225,34045340 26775162,23465250 42350141,36140034 32666124,28535702
41220495,36204939 37866575,33072704 41185822,35283912 43103802,37370369 35494008,30427390 41481341,35300500 41228759,35985037 29564143,25633860
30331577,26548255 45261836,39362854 33887580,29662785 36152767,30770486 31039857,26968383 35338294,30893523 26773235,23530770 49571194,42214987
30068009,26132414 36421096,31822532 39469158,34027610 29134984,25830990 34580781,29786003 30492064,26500883 22492389,19632351 32378678,28663814
37046731,32033494 37859926,33356504 38361827,32986537 30018058,26356705 30891411,27514871 35668454,31732312 42551700,37379192 21819178,19009608
33405620,29413687 29407924,25889314 29825743,25701809 45719449,39669955 35124366,30790412 40616215,35225138 34860090,29802103 22163599,19530150
36881934,31704988 33157970,28785542 48404827,42033381 32623146,28176690 22821168,19911689 29847261,25815026 27279461,24001026 29890755,26591535
27805004,23929566 24199064,21256050 53093610,45889446 41675970,36468678 44474671,38768928 28978846,24904312 33228817,28936884 42544593,36671922
33564013,29620375 27338156,23240545 36990788,32295335 35471748,30729150 37156921,32825137 45044642,40059669 25670190,22529558 27693298,24585611
41553428,35847079 32200626,28164428 37936372,32682972 28210845,25201260 26295003,22656683 37587971,32433523 48499378,42657613 38103316,33419529
31682283,27619936 35260601,31152747 34230397,29625492 36620328,31685892 39162702,33114771 30464354,26693175 31602678,28247647 30743858,27386110
28273635,24624097 39043701,34493003 31908361,27209993 37250894,32673476 31783145,27976560 17446753,15427609 40943091,34942272 35893956,30672618
33003324,29049056 41547242,36686014 24546132,21709567 32293077,27957349 22891364,19762952 33815732,29356364 46926269,41402729 33956760,29235584
38592050,34379896 36710654,31428696 36098565,30754965 38952603,33783659 25465298,22467178 38038628,33327972 44498258,39455478 30106179,26647806
35147901,30679107 34078242,28874418 37242555,32552251 37671236,33092478 30379474,25996540 43407606,36304916 39818556,34610614 34531556,30479454
33065646,29202713 30574695,26669240 37164813,32659843 21165197,19069729 37927735,34059281 20730869,17762536 31922462,27607603 32853299,28861990
27285188,24094071 32156615,27538674 28327623,24831463 30997750,26495459 32827452,29310983 27560979,23402129 38540754,33320380 23893032,20634500
21660638,18956027 36984237,32250103 44602285,38121445 36573237,32226409 29829939,26333856 29517561,26159057 36686114,32530606 32569304,28161324
30346851,26223446 43538463,37368260 44347632,39304406 46416972,40270407 44865358,38225867 17852337,15749800 47854143,42047601 25569058,22051205
22467770,19727286 23732643,20757111 27651506,24429594 46142489,40572071 31579543,28190273 25085265,22215711 42039677,35808864 37817959,33419113
21536398,19152079 38558566,33156223 26327435,22818570 38160453,33204535 31639345,27059003 18476182,16409345 37724368,33507838 22213391,19776123
32188720,28356285 27226226,22941375 37739626,31943887 33284283,28641418 32422422,28972629 24069939,20968676 40351803,34553199 39407710,33971904
33988416,29748483 38746675,33317618 40407697,34825056 18118229,15961321 38010818,33228902 37458627,32722548 34003820,29076929 23439272,20595494
32711247,28835355 28165218,25269353 36230554,30657202 22543959,19997713 22390777,19831131 31546717,27774932 23461577,21014313 31518478,27411638
23591212,20406301 30835050,27965893 42283699,36743986 32183263,28059411 33741631,29466412 48605025,41338631 30977329,27208555 36793723,31798835
36200439,31661549 44478235,37944627 36868014,31125761 32177375,28123959 32383241,28267430 34026927,29871621 33094127,29148983 26903512,23708499
35885677,30114186 37619555,32823492 43212632,37918644 41192815,36134963 39948967,35074973 41296349,35163476 37127137,32171391 32276130,28107614
28204561,24294584 36811740,32461972 38655845,33646792 27770928,24449427 43583286,37609063 32731382,28696128 33139696,28851445 36649426,32067593
43286151,38416820 29386832,25726682 38150262,32667139 37078013,32219421 27705041,24322826 25180269,21879428 40646974,35835635 40121546,35400456
44713603,39483801 26511798,23886335 37747354,33737946 31494396,27782808 28176892,24690112 39047880,34478044 29812536,25753961 34597336,30031999
47154995,41062182 35659750,31163736 34369051,29158694 37953591,33646932 33145454,29321440 41556433,35598520 30351932,26663294 19517894,16595519
31618636,27106993 35771552,31273238 34273054,29678899 36620618,31486945 29869134,25640874 29104301,25778429 27441055,24383217 26920314,23426516
27528101,24190848 52165298,45265480 36640816,31872846 36334441,32144710 43423531,38380561 19472583,16757351 17011580,15077845 28989518,25309435
39127011,34331550 33828157,29411615 32493305,27637008 29745384,26730536 38313938,33195348 29378687,26063495 27962390,24619232 33556580,29242158
29327259,25416406 30781785,27418491 35170615,31124282 40515705,35019645 30411144,26552542 41522715,36589705 39231395,34657801 39536899,34387980
39923790,34280587 22819586,20027937 40003813,34446520 34212686,30342332 34096671,29431666 27879444,25010919 33209998,29393743 24214007,20802897
35536731,30522933 33881305,29611451 36447518,32161017 27118840,23639144 33135658,29126044 37327403,31637800 27205294,23125959 41350049,36772167
43191596,37901467 32513569,28382148 35907900,30660693 39092568,34607566 18071376,15705861 33557405,29185476 40046561,34732530 33690424,28784020
35521946,31599172 19590319,17691549 34225487,28311397 23661667,21162522 33770425,29442741 33693440,28809910 33409699,28411720 44153033,37668535
49451911,43426080 39107521,34547361 27302402,24545146 50435424,44648966 28891342,24534562 36403499,31295695 35344211,31191439 33508095,29322026
34092395,29067492 32354674,28435484 44898409,38919501 32047685,28937172 38434889,33325081 22594328,19930741 32705582,28795606 38899692,34144142
29543629,25436318 31700877,27417504 29211998,24700285 31479330,27442118 35225321,30243766 33963031,29880362 41322390,35934407 36966243,31320431
34689912,30424511 33927925,29969043 29499555,25725565 24809507,21864051 32933195,28920115 22293783,19195484 33905930,29258491 31182176,27651321
36613756,31656324 41823768,35935354 23984557,20811018 27257236,24415327 28823882,25046927 33928345,29068136 22491369,20174569 46725769,40842581
26769022,22940683 48112401,42168699 43434597,38000960 44411695,39429181 25559370,21982319 27493578,24179658 36465944,30880704 25734196,22372056
27924227,24141788 30587109,26839439 26338784,23123174 39813758,34896347 33726504,30224377 31026295,26855558 35762599,30968879 31810677,27818503
35311807,30385748 38388141,33243843 32631806,28887490 38834074,34142253 35060051,30379880 35102949,30708891 21187201,18765783 27238823,23659094
33104987,29406816 42556873,37400727 22980310,20309819 34370517,30492928 34262751,29964295 30234466,25788958 41497237,36563825 23471177,21098288
30007988,25673911 27920378,24207465 32320314,28419249 40281336,34445428 32926539,29512264 38395728,33543472 24444138,21731802 33926973,29452356
21094599,18640183 34708385,30282043 42637070,37220716 30732469,26360024 28836965,25019555 29796307,26057900 50663529,43047642 34770873,29742943
24293926,21019501 29115864,25006157 21715416,18826949 33169858,28716502 28651988,25106546 36305066,31575679 31348609,27386491 33609809,30038327
36631333,32933810 31178977,27235383 50551109,43073534 35955610,31516859 29088299,25531810 36219536,30812799 43458844,38092769 35283452,29962868
32234731,28389727 36140278,31210902 34849674,30422754 41260884,35627473 27512198,24233312 44929531,39280089 31414102,27106493 31966705,27992463
35979203,30880768 26630958,23557346 38283987,33449346 46673082,40698506 45962735,40043691 34562110,30633187 44855942,39405520 38452093,32935478
25292421,21902852 23976328,20621321 32991084,28058598 31715802,28277758 30240608,26919724 45928782,40553069 49229570,42064236 38560276,33309055
41616649,36255616 26731030,23274895 33593606,29820489 33179904,28800520 38677837,34021686 38677019,33641030 55524404,48349664 38365983,33126837
36333714,31735918 42146423,37290260 23417469,19880756 25023963,21407845 38932847,33316435 28412318,25406567 27659535,24632691 49682287,42347205
28333710,24584424 26562379,23510461 33474137,29041903 36494007,31126209 43784767,36396698 37155693,32225519 44858767,39113586 46321817,41093869
39489023,34913539 39101644,34013287 34820956,30441543 45856301,39420358 37271937,32492802 35719167,30922059 30936055,27040095 27916444,24703197
39910055,35098862 29769027,26269346 25257976,22377101 22683321,20176278 29609148,26204298 45898745,39565503 41301970,36182179 25028444,21943512
38441283,33454302 37254185,32544942 22857990,20053623 34222094,29201132 30782225,26775273 50701763,45248614 48310950,41745828 47404050,40957773
48869813,43194968 29627267,25872155 32945988,28087050 25584059,22375624 45663219,39462875 31502691,27318750 27418904,23522906 23504125,20560793
23848114,21072595 23161674,20559143 33234084,29294904 35861661,31536435 27472271,23591795 23122936,19971929 25688568,22720841 39998447,35039407
38072007,33684722 32997655,29619131 34403802,30002021 41199715,36517391 35194726,30525686 29912641,26209234 31778388,27930058 29691113,26479605
17688794,16035082 43357786,37838909 41242201,36342620 37537209,32140957 32536758,28964721 36475076,32039099 44438424,39014481 27032145,23510752
41511055,36203822 38397537,33791781 43048054,37307351 23663451,20251030 40274120,35349306 32220723,28086959 26313262,22822787 36285004,31713505
45379583,40318951 31981242,28033410 38276239,33533947 27370910,24388757 29832004,26577810 32713957,29003691 33792948,29348011 38427415,33259935
39553621,34390718 30170207,25701822 47823628,41318189 23815929,21004505 26714461,23790973 38378872,32853356 34921310,30181277 39867838,33838274
32268737,28073795 43967005,38675675 38008715,32989126 40064245,35621073 38146043,33463090 33827629,30094046 43620100,37192779 30751783,26869899
26686186,23719537 42887193,36562607 37365142,32486907 16483925,14856269 34544498,30358354 28121670,24305448 37290209,31683909 35764300,30797085
31747343,27951606 44116583,38854056 26182742,22427036 40134341,34342600 27876770,24550976 44675526,38429205 37074571,32019290 41602236,35619597
24968308,21342577 24052881,20885769 38876636,34655211 37985256,32886905 36796298,31974716 38486154,33044882 33310951,29672631 18800974,16727495
27376114,23524463 25092166,22206787 23900249,21508527 27839179,24147502 23883694,20902503 37264893,32631033 35038952,31267678 28725819,25199041
33460553,28221845 36833272,32256462 19104272,16795281 34623900,30008626 25606081,22173007 30436923,26565584 40930939,36097665 30788598,27003195
21889715,19617922 29343614,25806235 33557388,29984223 34152557,30015840 34961457,30629366 23270728,20725020 34617136,29582182 28282409,25144955
49240221,42031238 33071026,28685386 33136584,28975240 28572303,25331336 35690537,31141275 33445394,29390246 37072131,31241319 27064332,23597677
26553812,23068208 28148996,24460472 18201563,15983132 40474935,34255563 29813103,26389238 36635510,31218722 54163968,46601998 33358557,29617517
44784320,38849954 24310141,20787945 31109847,27314555 47011431,40574243 27010351,23900673 38763014,33792897 39564793,34848415 31751675,28043183
23915255,21067211 44365082,39529781 46295037,40825802 25297411,22372052 29771541,26240592 29191421,26048938 37156227,32498855 40689382,34640460
36846590,31580432 38415294,32754306 39078068,34446279 28548000,24781464 34872647,30477532 46806781,41450437 34078699,29240455 32700116,28642973
41909832,35691758 21561445,19054100 35996855,32114574 22424083,19647418 48000717,41005190 29266130,25431296 40582420,36414662 31210488,27138256
23661718,20486793 25453699,21735403 38942083,34451914 28589600,25178124 42005251,36799620 37589200,32325389 44763268,39384728 28338496,25008317
49863423,42590235 27981507,24590604 27188759,23982448 27035117,23108005 34604255,29773254 39924867,34808369 38625879,33525140 32116151,28558291
23966372,21178540 28300626,25079015 50549165,43514384 25646266,21488853 32812436,27833192 34204881,29328902 47905129,41650879 39328910,34305204
33480018,29390018 38428747,33861219 25863122,22933927 33829356,29703548 45318175,39518893 47014483,41130485 34269371,30111817 41885054,37124039
43597703,38681477 22367184,19567055 38068287,33057657 28302440,25136841 29573674,25851345 31881248,27908676 40585052,35747682 33903043,29399529
34041136,29777974 38701818,34367446 43560610,38963373 33630353,29089368 32499815,28562745 39957560,34859232 44605923,39151444 43144177,38000268
28124214,25032555 28416625,24734859 34627283,30024222 36544165,31076800 30639695,27173659 17457309,15248858 39314765,34788910 42724399,37692456
25193988,22004464 28816223,25353353 41073484,36017490 42702073,36871408 37737229,32610656 29385074,25670707 27590414,24386968 36326447,31291894
27067569,24279434 37566829,34065268 46247721,39609194 22837860,20371048 23298347,19773852 31347683,27738628 36790583,31533537 48075239,41878017
43118120,37133916 25337233,20915648 33648414,29890436 29369225,25612360 28262217,24469061 36516655,32243151 27578010,24483895 21035410,18272950
35017978,29994837 34933908,30202675 38246745,33685394 36599270,32019350 38680831,33313751 40152797,35785401 33907951,29255535 45442250,40187385
31944994,28502725 29367475,25949861 34610883,30505430 38741737,33940171 49393206,43242297 34439021,30305039 18956874,16355753 49278142,42292352
28332498,25000364 29547260,25382912 30727944,27253238 35399851,31442462 19889825,17616229 42356970,36487648 38039113,33061990 39938942,34654352
34520429,29597400 19965197,17509618 33768146,28267878 49332994,42196155 30524340,26674369 24329416,21463676 40379649,36240665 50767729,44370249
44040809,38589297 32361308,28063889 33655619,29432768 32990623,28576065 43131183,37731878 43269315,36774866 38023474,33451969 28424103,24803002
```

---

## Appendix E.3: Standalone Reproducible Ledger Aggregator

Run `python3 agg_v15.py proof.md` to verify all four attached block SHA-256 digests and recompute all 17 Bonferroni bounds and every integer in `gate-ledger.json` and `claim.json`:

````python
# Standalone Appendix E.3 aggregator: recomputes all 17 Bonferroni bounds (Clopper-Pearson, Maurer-Pontil EB, Student-t) and every ledger integer from proof.md!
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

def tq_bonf17(df):
    lo, hi = 2.0, 12.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if ibeta(0.5 * df, 0.5, df / (df + mid * mid)) > 1.0 / 850.0: lo = mid
        else: hi = mid
    return D(str(hi))

ln2a = D(3400).ln()  # alpha = 0.01/17 = 1/1700 -> 2/alpha = 3400 (Maurer-Pontil 2009 Thm 4)
WMAX = [180000000, 6800000, 7500000, 11500000, 760000, 14200000, 2750000, 3000]
CAPS = [256, 511, 1021, 1274, 1526, 1532, 6144, 67133]

# 1. Held-out 2,048 windows directly under WMAX_CAP -> Clopper-Pearson R_LB + 8 Maurer-Pontil EB MU
h_raw = block("holdout-2048-8c", "dedb5490210c44c17c3a08c36bad7dcbf4414411a0100ea53da9b822253645dd")
h_rows = [[int(x) for x in tok.split(",")] for tok in h_raw.split()]
h_rows = [r if len(r) == 9 else r + [896] for r in h_rows]
assert len(h_rows) == 2048 and sum(1 for r in h_rows if r[8] == 896) == 2048
assert all(0 <= r[k] <= WMAX[k] for r in h_rows for k in range(8))
R_lb = (((D(1) / D(1700)) ** (D(1) / D(2048))) * D(10**8)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-8)
MU = []
for k in range(8):
    xs = [D(r[k]) for r in h_rows]
    mc = sum(xs) / D(2048); vc = sum((x - mc)**2 for x in xs) / D(2047)
    eb = mc + (D(2) * vc * ln2a / D(2048)).sqrt() + D(7) * D(WMAX[k]) * ln2a / (D(3) * D(2047))
    MU.append(int(eb.to_integral_value(rounding=ROUND_CEILING)))
assert str(R_lb) == "0.99637456" and MU == [150148582, 5435811, 6427993, 9726661, 616169, 11862833, 2199434, 165]

# 2. Independent 4,096 windows x 8 claws = 32,768 claws -> Maurer-Pontil EB EN_LB (deterministic range [0, 102942520])
M_EN = 102942520
e_raw = block("en-4096x8", "eaeea16c208e4564fb9a2d725fa1a89553de54ff2b43489cbe46de532973b6da")
e_rows = [[int(x) for x in tok.split(",")] for tok in e_raw.split()]
assert len(e_rows) == 4096
we = [D(r[0]) / D(8) for r in e_rows]
assert all(D(0) <= x <= D(M_EN) for x in we)
me = sum(we) / D(4096); ve = sum((x - me)**2 for x in we) / D(4095)
EN_LB = ((me - (D(2) * ve * ln2a / D(4096)).sqrt() - D(7) * D(M_EN) * ln2a / (D(3) * D(4095))) * D(100)).to_integral_value(rounding=ROUND_FLOOR).scaleb(-2)
assert str(EN_LB) == "3783553.69"

# 3. 6,144-w (6 FIBs x 1,024 w) exact entry-level equal-G panel (Appendix E.5) -> 6 Student-t UCBs
q_raw = block("equal-g-6fib", "6d1831aaaae04f61b8010101e56a77808bd2f127beb80660c35fe3a1c74db770")
q_rows = [ln.split() for ln in q_raw.strip().splitlines() if ln.strip() and not ln.startswith("#")]
assert len(q_rows) == 6 and all(int(r[5]) == 1024 for r in q_rows)
t1023 = tq_bonf17(1023)
max_ucb_r = max(D(r[6]) + t1023 * D(r[7]) / D(int(r[5])).sqrt() for r in q_rows)
R_EQ_UB = (max_ucb_r * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(R_EQ_UB) == "0.024902"

# 4. 112-run entry-weighted single-carrier acc SMC tail (Appendix E.4, direct parity-01 4*cls01) -> Student-t LCB (df=111)
m_raw = block("mate-112-v15", "fea8ab8544ff65a521547a6058c8121695dd342b8e1b07f3e625ad54bf146407")
m_rows = [ln.split() for ln in m_raw.strip().splitlines() if ln.strip()]
assert len(m_rows) == 112
p_c01 = [D(4) * (D(2) ** D(r[3])) * D(int(r[5])) / D(204800) for r in m_rows]
mt_d = sum(p_c01) / D(112); vt_d = sum((x - mt_d)**2 for x in p_c01) / D(111)
lcb_t = mt_d - tq_bonf17(111) * (vt_d / D(112)).sqrt()
pt = -((-(lcb_t.ln() / D(2).ln())) * D(10**6)).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
assert str(pt) == "-74.681653"

# 5. Exact entry-level second-order overlap DIV (deterministic M_EN = 102,942,520 + 1/R_LB on ALL 3 terms) and 8-budget Hoeffding ledger
r_eq_num = int(R_EQ_UB * D(10**6))
r_lb_num = int(R_lb * D(10**8))
DIV_F = (F(881664, 2**33) + F(r_eq_num, 2 * 10**6) + F(895 * M_EN, 2**40)) / F(r_lb_num, 10**8)
assert (DIV_F.numerator, DIV_F.denominator) == (5172677132296825, 53492451872079872)
DIV_D = D(DIV_F.numerator) / D(DIV_F.denominator)
d = D(2) ** -40; dk = D(2) ** -43
lam = (-(D("0.608") - d).ln() + d) / (D(1) - DIV_D)
mu_w = D(896) * R_lb * EN_LB * (D(2) ** -32) * (D(2) ** pt)
BW = int((lam / mu_w).to_integral_value(rounding=ROUND_CEILING))
assert D(1) - (-(D(BW) * mu_w * (D(1) - DIV_D))).exp() - d >= D("0.392")
B_hoeff = [int((D(BW) * D(MU[k]) + D(WMAX[k]) * (D(BW) * (D(1) / dk).ln() / D(2)).sqrt()).to_integral_value(rounding=ROUND_CEILING)) for k in range(8)]
B_glob = [B_hoeff[k] + WMAX[k] for k in range(8)]
DRV_OPS = (BW + 1) * 160 + 120000
K4_SETUP_PRICED = 40000000
OFFLINE_AUX = 4096 * (2**80) + (2**51)
H_TOTAL = B_glob[7] + (2**81)
B_gates = sum(CAPS[k] * B_glob[k] for k in range(7)) + 6375 * (DRV_OPS + K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * H_TOTAL
claim = (((D(B_gates) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
G_preproc = 6375 * (K4_SETUP_PRICED + OFFLINE_AUX) + 67133 * (2**81)
preproc_log2 = (((D(G_preproc) / D(59073)).ln() / D(2).ln()) * D(10**12)).to_integral_value(rounding=ROUND_CEILING).scaleb(-12)
assert (BW, B_glob, DRV_OPS, H_TOTAL, B_gates, str(claim), str(preproc_log2)) == (
    21221587313716257136734,
    [3186391243044911467598776028397, 115356537761183386398027978814, 136412214705674667701575603913, 206415185688885919713198025718, 13076084233932632411516458830, 251748146305520198776051155225, 46675480673302715340773525208, 3501561908450287563740874],
    3395453970194601141997600,
    5919413547679545913153226,
    2001306089745954482003261823049781,
    "94.774357708292",
    "88.795397592366",
)
print(f"AGGREGATOR VERIFIED OK: time_log2={claim}, preproc_log2={preproc_log2}, BW={BW}, B_gates={B_gates}")
````

---

## Appendix E.4: 112-Run Entry-Weighted Single-Carrier `acc` SMC Tail Panel (`mate-112-v15`, `22,937,600` Trials/Arm)

Exact participant generator specification (executed directly by shipped `experiments/r39joint_k8_f9syn_k4._rm`, plus post-hoc `cls_ma`, `cls_ma_all`, `cls_scr` predicate counters on every verified collision):
```python
for idx in range(1, 113):
    eid = f"r39-mate-{idx:03d}"
    trials = [{"trial": tr, "seed": hashlib.sha256(f"v15-mate-panel:{eid}:trial:{tr}".encode()).hexdigest()} for tr in range(2)]
    rows = _rm({"experiment_id": eid, "trials": trials})
    # Emit: eid hi group l2 hits cls01 pub_hits pub_cls01 mates mates_f8 through19 xa18 xu18 xa20 xu20 cls_ma cls_ma_all cls_scr digest48
```
Block SHA-256: `fea8ab8544ff65a521547a6058c8121695dd342b8e1b07f3e625ad54bf146407`:

```text mate-112-v15
r39-mate-001 770 3 -61.373391 30 7 31 11 86 7 0 503 494 0 0 1 2 0 51687181309133
r39-mate-002 258 23 -61.529799 28 8 26 8 80 11 0 459 427 0 0 0 2 0 235759425206617
r39-mate-003 770 13 -61.941013 28 6 20 3 88 9 0 454 432 0 0 0 3 0 240645837133420
r39-mate-004 770 33 -61.898921 29 6 17 3 116 5 0 448 470 0 0 0 0 1 221219780316803
r39-mate-005 770 1 -61.880041 34 8 31 8 123 11 0 555 558 0 0 0 3 2 115297547560684
r39-mate-006 514 12 -61.812576 30 7 27 10 94 8 0 472 460 0 0 1 5 0 167116466022866
r39-mate-007 770 13 -61.763673 37 8 25 4 121 8 0 593 558 0 0 0 2 0 7477385723827
r39-mate-008 2 14 -61.528661 35 8 29 7 111 12 0 581 526 0 0 0 1 0 254616942851695
r39-mate-009 2 10 -61.806364 18 4 35 15 48 2 0 296 271 0 0 1 2 0 76143987547629
r39-mate-010 770 19 -61.524434 19 5 28 6 71 11 0 314 279 0 0 1 3 0 249846639869990
r39-mate-011 258 19 -61.997040 30 7 20 6 78 5 0 509 479 0 0 0 1 0 186474465671516
r39-mate-012 1 2 -61.531887 17 6 27 7 19 2 0 276 284 0 0 0 0 1 268148102464154
r39-mate-013 2 12 -62.191301 25 3 23 7 72 7 0 406 409 0 0 0 0 0 45993385988811
r39-mate-014 2 20 -61.693546 22 4 27 9 66 7 0 375 351 0 0 0 0 0 183201368161714
r39-mate-015 770 21 -61.417506 29 10 29 8 84 4 0 458 457 0 0 0 1 0 12426759423016
r39-mate-016 2 62 -61.521178 27 5 27 8 99 10 0 443 447 0 0 0 1 0 4889903063377
r39-mate-017 770 1 -61.691442 38 12 22 6 106 9 0 599 603 0 0 1 2 0 115752832371533
r39-mate-018 770 15 -61.809462 36 9 35 10 122 11 0 563 574 0 0 1 1 0 107733210752216
r39-mate-019 2 12 -61.193003 39 14 27 10 119 8 0 590 652 0 0 0 2 0 175709377797836
r39-mate-020 2 0 -61.614879 25 3 29 7 83 7 0 403 416 0 0 0 2 0 207283005347066
r39-mate-021 514 68 -61.679979 19 6 33 6 66 6 0 298 315 0 0 0 0 0 128608241529282
r39-mate-022 258 15 -61.725986 31 8 30 7 95 5 0 471 517 0 0 0 0 0 70100556073336
r39-mate-023 770 53 -61.914150 38 7 28 12 138 7 0 596 606 0 0 1 4 0 110532960819444
r39-mate-024 770 13 -61.544576 27 2 24 4 89 11 0 413 429 0 0 0 1 0 102025999623795
r39-mate-025 2 14 -61.206983 30 5 30 9 76 4 0 475 481 0 0 0 0 0 83958735396782
r39-mate-026 1 22 -61.812660 25 9 22 6 32 6 0 401 400 0 0 0 1 0 260518904564616
r39-mate-027 514 12 -61.425553 30 10 28 4 76 9 0 472 469 0 0 1 1 0 177600516866259
r39-mate-028 514 12 -61.925969 35 6 28 6 116 6 0 557 528 0 0 0 4 0 192585452944348
r39-mate-029 2 54 -61.715495 24 7 15 4 67 2 0 379 393 0 0 0 0 0 241588364054128
r39-mate-030 2 12 -61.935103 20 4 31 10 56 4 0 340 320 0 0 0 1 0 201721397411282
r39-mate-031 770 53 -61.783709 28 6 26 4 94 7 0 442 443 0 0 0 1 0 30220868295210
r39-mate-032 258 15 -62.153229 29 9 27 4 76 9 0 453 476 0 0 0 1 0 217450859507532
r39-mate-033 770 51 -62.236260 24 7 16 4 76 9 0 390 378 0 0 1 3 1 116856326139250
r39-mate-034 770 13 -61.392315 34 3 27 5 106 7 0 545 544 0 0 1 1 0 97987483098061
r39-mate-035 2 14 -61.841925 32 10 26 4 102 10 0 514 515 0 0 0 2 0 70193257920337
r39-mate-036 258 15 -61.891964 29 12 24 5 94 9 0 477 442 0 0 1 1 0 176127228613412
r39-mate-037 514 20 -61.795798 34 9 22 3 101 10 0 545 556 0 0 2 3 0 114833477053538
r39-mate-038 2 62 -61.514273 34 10 32 12 76 19 0 505 531 0 0 0 3 0 155938669265250
r39-mate-039 514 52 -62.155901 24 7 23 5 86 6 0 377 379 0 0 0 0 0 56109121239193
r39-mate-040 770 53 -61.380418 38 12 35 10 120 9 0 625 614 0 0 0 1 0 32116586153443
r39-mate-041 258 55 -61.284678 26 8 29 8 86 12 0 399 430 0 0 0 0 0 188110425723459
r39-mate-042 2 14 -62.054847 26 5 27 8 84 10 0 404 390 0 0 0 1 1 112759455440786
r39-mate-043 2 52 -61.747544 29 8 35 8 114 10 0 458 469 0 0 0 2 1 81527775361779
r39-mate-044 2 12 -61.804475 34 7 22 4 100 7 0 540 546 0 0 2 3 0 276848808256575
r39-mate-045 770 15 -61.367740 27 10 34 7 71 7 0 425 440 0 0 2 3 0 196433958603673
r39-mate-046 770 13 -61.856989 24 9 30 6 84 6 0 396 397 0 0 0 1 1 72182431040209
r39-mate-047 770 11 -61.602542 31 7 30 7 77 10 0 498 497 0 0 0 3 0 272252806989809
r39-mate-048 2 20 -61.482959 29 11 27 7 79 8 0 476 428 0 0 1 2 0 61998452138895
r39-mate-049 770 13 -61.844124 19 1 31 8 41 1 0 280 282 0 0 0 1 0 193741742673216
r39-mate-050 770 23 -61.402427 35 6 28 10 83 12 0 558 562 0 0 0 2 0 57754005521099
r39-mate-051 514 60 -61.633766 32 6 30 4 116 13 0 513 504 0 0 0 1 0 33975056024357
r39-mate-052 2 12 -61.059108 22 7 44 14 86 5 0 356 357 0 0 2 4 0 237459585225434
r39-mate-053 770 13 -61.915694 21 8 15 3 59 4 0 321 322 0 0 0 3 0 228352039513297
r39-mate-054 770 13 -61.490274 30 6 35 7 92 10 0 477 467 0 0 0 0 0 40874442947837
r39-mate-055 2 14 -60.990140 31 7 27 6 111 7 0 519 493 0 0 1 3 1 126500648214835
r39-mate-056 2 34 -61.526576 31 10 27 8 146 17 0 491 500 0 0 0 0 0 4188377795690
r39-mate-057 2 46 -62.649162 27 9 28 5 67 4 0 417 414 0 0 0 1 0 197559126346953
r39-mate-058 258 3 -61.642078 29 6 29 5 82 11 0 462 449 0 0 0 2 0 237997466025649
r39-mate-059 258 19 -62.594073 28 7 26 7 71 9 0 446 445 0 0 1 4 0 30031530720682
r39-mate-060 770 29 -61.865197 34 6 31 10 126 14 0 531 536 0 0 0 1 1 128297489945624
r39-mate-061 770 81 -62.095576 34 6 34 11 142 12 0 540 549 0 0 0 2 0 211507435067023
r39-mate-062 770 23 -61.768133 41 11 27 11 105 17 0 637 660 0 0 0 0 1 146188984126441
r39-mate-063 770 13 -61.120596 31 9 27 11 118 14 0 539 504 0 0 2 4 0 48720608288981
r39-mate-064 2 18 -61.346400 35 8 31 7 115 11 0 569 520 0 0 1 1 0 150173959969485
r39-mate-065 514 12 -61.364671 32 10 30 5 92 8 0 512 547 0 0 0 3 1 229225716908635
r39-mate-066 2 14 -61.883741 23 3 28 9 75 3 0 404 368 0 0 1 2 0 177268871070810
r39-mate-067 770 1 -61.341349 27 8 22 1 73 4 0 430 431 0 0 1 3 0 183069215523860
r39-mate-068 258 3 -61.885189 30 10 36 8 92 5 0 461 488 0 0 0 0 0 279903370227576
r39-mate-069 770 3 -61.180086 42 7 27 5 129 11 0 681 697 0 0 2 5 1 194456560904292
r39-mate-070 2 52 -61.222969 29 9 25 9 88 5 0 469 489 0 0 0 1 0 90377176258402
r39-mate-071 770 15 -61.561641 25 5 40 12 71 6 0 381 419 0 0 0 2 0 185609504346227
r39-mate-072 514 60 -61.479643 36 11 24 5 102 9 0 579 561 0 0 0 0 0 240659320479072
r39-mate-073 2 12 -62.311100 23 6 30 9 83 8 0 369 360 0 0 0 0 1 186522954765622
r39-mate-074 514 92 -61.539859 37 8 29 9 117 11 0 587 605 0 0 1 1 0 264820357648159
r39-mate-075 770 29 -61.520015 26 8 19 2 98 7 0 384 421 0 0 0 2 0 244208318005168
r39-mate-076 2 72 -62.914577 29 7 27 9 103 12 0 451 470 0 0 0 2 0 70717946716198
r39-mate-077 770 21 -62.232039 21 11 30 8 67 5 0 346 321 0 0 0 0 0 30194619155310
r39-mate-078 1 54 -61.476991 14 5 23 6 31 4 0 235 235 0 0 0 1 0 175665142318738
r39-mate-079 514 52 -62.001673 28 8 21 1 80 3 0 439 478 0 0 0 0 0 173053148440495
r39-mate-080 2 82 -61.311164 25 9 33 8 94 3 0 397 387 0 0 1 1 0 37412332202133
r39-mate-081 514 12 -61.975404 28 5 32 8 85 5 0 445 452 0 0 0 1 0 65111991793883
r39-mate-082 2 42 -61.827462 23 9 21 5 74 7 0 368 334 0 0 1 2 0 252336430996435
r39-mate-083 2 52 -61.744564 33 6 18 6 117 13 0 497 518 0 0 0 3 0 150018521970374
r39-mate-084 2 14 -61.511179 25 2 33 9 69 4 0 391 405 0 0 0 1 0 265160243250679
r39-mate-085 2 16 -61.470377 17 6 26 6 45 3 0 297 265 0 0 0 0 0 103195757779146
r39-mate-086 258 15 -61.628923 27 5 32 5 67 6 0 414 425 0 0 0 0 0 267287173180244
r39-mate-087 770 47 -61.005680 31 8 30 5 84 6 0 515 491 0 0 1 1 0 7571741489061
r39-mate-088 514 12 -61.157431 26 6 36 12 72 6 0 419 431 0 0 1 1 0 176051160353127
r39-mate-089 1 42 -61.987575 22 4 39 5 31 2 0 362 368 0 0 0 1 0 185048747311224
r39-mate-090 258 15 -61.864268 26 7 26 10 74 3 0 416 417 0 0 1 2 1 218946356646636
r39-mate-091 770 9 -62.440258 34 11 16 2 99 14 0 570 551 0 0 0 2 0 232599466558564
r39-mate-092 514 12 -61.508646 33 9 36 11 69 4 0 546 522 0 0 0 3 1 146067092641037
r39-mate-093 770 1 -60.965688 31 7 32 9 99 8 0 492 518 0 0 0 0 0 37060473104477
r39-mate-094 770 9 -61.809614 22 6 22 4 70 6 0 328 370 0 0 1 4 0 166666273976558
r39-mate-095 770 73 -62.020264 28 7 35 10 94 7 0 483 446 0 0 0 1 0 241184058987062
r39-mate-096 258 15 -60.971859 31 7 29 10 86 9 0 512 497 0 0 1 4 1 207886073320051
r39-mate-097 1 68 -61.501567 33 9 30 7 79 5 0 528 520 0 0 1 4 0 35227466395965
r39-mate-098 2 12 -61.780546 24 8 26 5 71 3 0 360 379 0 0 0 0 0 135052295029287
r39-mate-099 770 13 -61.526109 19 4 45 9 49 3 0 300 317 0 0 0 1 0 263195129494925
r39-mate-100 770 13 -61.962715 35 4 22 5 91 8 0 565 527 0 0 0 0 0 238160347501429
r39-mate-101 2 10 -61.814027 22 5 24 1 80 7 0 363 340 0 0 0 1 1 44636699568380
r39-mate-102 2 60 -61.516581 32 7 32 8 103 12 0 532 519 0 0 1 1 0 72750909311386
r39-mate-103 770 55 -61.351525 24 5 21 6 80 5 0 366 398 0 0 2 2 1 57303635114833
r39-mate-104 2 16 -61.727188 39 12 34 9 95 11 0 620 633 0 0 1 4 2 133142629665305
r39-mate-105 514 40 -61.306423 34 4 33 10 100 8 0 520 539 0 0 0 1 0 178514752447543
r39-mate-106 1 20 -62.063588 19 3 35 8 27 2 0 306 297 0 0 0 4 0 261107965738505
r39-mate-107 514 12 -61.720004 25 7 24 4 84 6 0 399 396 0 0 0 1 0 105318725165963
r39-mate-108 258 15 -61.526806 18 2 29 7 50 3 0 270 302 0 0 0 1 0 114523902649571
r39-mate-109 258 15 -61.812871 23 3 31 5 55 3 0 361 378 0 0 0 2 0 135972746463728
r39-mate-110 258 3 -62.561933 33 11 33 10 93 8 0 489 532 0 0 0 3 0 169265492354908
r39-mate-111 514 12 -61.719268 23 5 23 6 77 10 0 358 376 0 0 0 0 0 52904688968706
r39-mate-112 770 13 -61.570113 24 8 36 8 68 5 0 404 369 0 0 0 1 0 61244002756834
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
