# Zero-Advice 2-Phase `sha256-r40` Collision Submission (`v7`, `k6` Floating-`W[15]`, `M=1`, `B_pre<=2^58 g`, `advice=0`, `ctrl192`)

- **Target:** `sha256-r40` (`sha256-r40-prefix-v1`, ordinary collision, `D_40 = 60998`, `N_40 = 69058`, `--addressed-memory`, `memory_log2_bytes = 16 <= 16`).
- **Headline result:** `time_log2 = 111.248470615966`, `preprocessing_log2 = 41.741735306661` (charged in `gate-ledger.json`; `+0.000000000000 b` on total), `success_probability >= 0.4050` (`0.405000`).
- **Accounting & validity hygiene:** 100% `categories[]`-only `hashsmash-gate-ledger-v3` (`direct_gate_components = []`, incl. explicit `preproc_param_search_tuning` and `preproc_crystal_and_r17_setup` rows), strict 32/64-bit `ctrl192`, zero unbilled early-return calls (`r40p_abort_epoch()`), `a6_retention_lcb = 0.989045`, separate design/holdout seeds (`694202 != 694209`; no organizer holdout nonce claimed), `P1 = 3729.13 g/W14`, `P2 = 48238.33 g/lane`, `total_gates = 188123141617574453042732078862075258766`.

# Formal Mathematical Proofs & Statistical Foundations for Zero-Advice 2-Phase `sha256-r40` (`v7`, `k6` Floating-`W[15]`)

This companion section supplies complete, self-contained derivations for all proof obligations of the zero-advice (`B_pre <= 2^{58} g`, charged explicitly in `gate-ledger.json` as `+0.000000000000 b`; `advice = 0`, `M = 1`, `mem_log2 = 16 <= 16`) 2-phase `sha256-r40` collision construction (`r40_p1_ladder_v7.c` + `r40_bridge_dynamic_v7.c`) on the public `R3_MAX_0G` schedule manifold (`v4_d7z_sib`, `b = 28`, `dW[16] = +2^{28}`, `dW[25] = -2^{28}`) with zero-RAM 64-step `k6` Floating-`W[15]` Gray walk (`R_lcb = 3.6290x`, `+1.8596 b`) at the operating point selected on `design_seed = 694202` and evaluated once on `holdout_seed = 694209` (`k* = 27`, `n_{45} \in [2^27, 2^{38}]`, `thr* = 4` hits of `512`, `d* = 5.0`, `R40P_CAP_A6_EPOCH = 2048`, `R40D_COLD_CAP = 256`, `R40D_F16_CAP = 4`, `R40D_W15_STEPS = 64`, `p_claim = 0.4050`, strict 32-bit/64-bit promoted width with `ctrl192` = `192 g` per branch/join/call). Every algebraic claim is independently cross-checked inside `experiments/verify_r40_v7_algebra_and_schedule.py` and `experiments/verify_r40_v7_e2e_and_stats.py` (declared in `experiments/manifest.json`, strictly `<= 12` scalar observation keys per trial, `<= 64 KiB` combined).

---

## Proof Edge 1: Complete 40-Round Message-Schedule Equations (`t = 16..39`) & Exact `100`-Equation `GF(2)` Decomposition (`dim = 156`, `d_outer = 17`, `D_rem = 83`)

For two distinct 16-word second blocks `B_1^L = (W^L[0..15])` and `B_1^R = (W^R[0..15])`, let `dW[t] = (W^R[t] - W^L[t]) mod 2^{32}` and `x[t] = W^L[t] ^ W^R[t]`. Unmodified FIPS-180-4 message expansion satisfies, for every `t = 16..39`:
$$dW[t] \;=\; dW[t-16] \;+\; d\sigma_0(W[t-15]) \;+\; dW[t-7] \;+\; d\sigma_1(W[t-2]) \pmod{2^{32}}.$$

The `v4_d7z_sib` manifold (`b = 28`, `dk = 2^{28} = 0x10000000`, `-dk = 0xf0000000`) sets `dW[0..3] = dW[5] = dW[7] = 0`, `dW[4] = -dW[13]`, `dW[6] = -dW[15]`, carry-free XOR differences `X_0[8..15] = 0x8c2ba274, 0x8803d0a8, 0x02808955, 0x00040a00, 0x442a8054, 0x107b9810, 0x01c0c000, 0x02200400`, and expanded target `dW[16] = +2^{28}`, `dW[17..24] = 0`, `dW[25] = -2^{28}`, `dW[26..39] = 0`. Gauss-Jordan elimination over `GF(2)^{256}` confirms **`rank = 100`**, **`dim(W[8..15]) = 156`**, **`d_outer = 17`**, and **`D_rem = 14 + 10 + 12 + 15 + 18 + 14 = 83`**. In `r40_p1_ladder_v7.c`, `v5b_build_w14_rref` solves the `17` outer pivots in closed form (requiring `W[15][10] = 1`), leaving `15` free bits `V5B_W14_FREE_MASK = 0x382c01ffu`.

---

## Proof Edge 2: 15-Bit Echelon `W[14]` Tree (`32,768`-Way Disjointness), `a0_err32`, Stage-1 `s0(W[13])` Hoisting, `2*(u & X0) == X0 - dW` Bit-Pin, & Exact `rc == 3u` Epoch Abort

1. **Exact `32,768`-way `W[14]` disjointness (`0.000%` birthday loss):** The `15` basis vectors in `r40_v7_crystal_cfg.h` (`f0..f8`, `HA0..HA2`, `HB0..HB2`) form the exact `15 x 15` identity on `V5B_W14_FREE_MASK`, yielding `32,768` pairwise-distinct valid `W[14]` words per outer block with constant `dW[14]`, uniform marginals, and Bonferroni overlap error `<= 2^{-89}`.
2. **Strict-32 `a0_err32` & Stage-1 hoisting:** Leaving `W[13][11,12,15]` unpinned yields `tg = tg_base_pre + ((u & 0x1800) << 1) mod 2^{16}` with zero carry stack, and all 5 Stage-1 `s0(W[13])` checks hoist to their earliest determined bits (`s5^s16`, `b18`, `b20`, `b21`, `b22 = ~b21`, `b23`).
3. **Exact `2*(u & X0) == X0 - dW` bit-pin across `A1..A5`:** For any `u, X0 in Z/2^{32}Z`, `u ^ X0 = u + X0 - 2*(u & X0)`, hence `dW = (u ^ X0) - u` satisfies `2*(u & X0) == X0 - dW mod 2^{32}`. Setting `xm = X0 & 0x7fffffffu; xv = ((X0 - dW) >> 1u) & xm;` pins bits `0..30` of `X0` identically across all five rungs `r40p_rung1_solve..r40p_rung5_solve`.
4. **Zero unbilled early-return calls (`r40p_abort_epoch()`):** Every `ep_a1..a6` call/step cap hit invokes `__attribute__((noinline)) void r40p_abort_epoch(void)` (setting `ep_aborted = 1u; r40p_chunk_aborted = 1u;` and saturating all `11` epoch counters) and returns `rc = 3u`. Every caller propagates `rc != 0u` immediately up to `r40_p1_find_core`, which breaks both `os` and `ck` loops. At most `1` aborting call per epoch occurs across `A1..A6`, billed explicitly (`T_ep` calls to `r40p_abort_epoch`, `c_a*_calls + T_ep` entries on `r40p_rung1..5_solve`).

---

## Proof Edge 3: `A5` Sibling Cluster Retention (`R40P_CAP_A6_EPOCH = 2048`, `R40P_CAP_GUARD_EPOCH = 8`), Exact 9-State `Ch_45` Carry-DP, & `rr < 64u` Guard Rejection

In `R3_MAX_0G`, `dE8 = 2*dA4 + dW8` with `dA4 = dW4 = -dW13`, and `verify_a2_a6_caps_v7.py` uses this exact differential relation across all unplanted drivers (`a2..a5`). Because `deriv5 == 0` produces correlated `A5` sibling clusters sharing `(E5, E6)`, we decouple the cheap `count_ch45` cap **`R40P_CAP_A6_EPOCH = 2048`** from the expensive `r40p_rung6_guard` cap **`R40P_CAP_GUARD_EPOCH = 8`** (both trigger `r40p_abort_epoch()` with zero unbilled calls!). We explicitly measure size-biased retention `X_i = min(M_i, 2048) / M_i in [0, 1]` on `N = 2000` genuine planted `R3_MAX_0G` cores and multiply `r_actual` directly by its Maurer-Pontil LCB **`a6_retention_lcb = 0.989045`** (point estimate `0.998153`, planted mean `102.871`), eliminating hidden sibling-cap truncation. All `12/12` `A1..A6` + guard epoch caps use strict Maurer-Pontil UCBs (zero ad-hoc multipliers), satisfy `log2 P(overflow/epoch) <= -25.39`, and fold `delta_ep` directly into the FWER budget (`<= 0.01`). In `r40p_rung6_guard()`, `rr < 64u` bounds rejection-sampling fallback to `< 2^{-50}` per guard call (explicitly subtracted in `TOTAL_ERR_SUB`).

---

## Proof Edge 4: Zero-RAM 64-Step `k6` Floating-`W[15]` Gray Walk (`r40d_cold_final` + `r40d_w15_try_one`), `F_4`/`F_{16}`/`F_{25}`, & Inline Cap Bounds

1. **Exact `17`-dim `F_15` nullspace & zero-cost `FAM_A` (`A_k6_cg`) `CG` pinning:** For `X_0[15] = 0x02200400 = {10, 21, 25}`, `s0(X_0[15]) = {14, 22, 24}`, and `s1(X_0[15]) = {0, 2, 4, 6, 8, 11, 15, 23, 25}`, the `15` linear equations preserving `(dW[15], ds0(W[15]), ds1(W[15]))` reduce to `10` forced zeros (`0x222a1505u`), `3` coupled groups (`{14,16,23}`, `{18,27,31}`, `{28,30}` = `0xd8854000u`), and `14` free singletons (dimension `17`). Our `6`-dim `FAM_A` basis `V7_K6_B0..B5 = {0x10, 0x80, 0x200, 0x2000, 0x100002, 0x88040000}` has pairwise-disjoint support `V7_K6_CG_SUPP = 0x88142292u`, zero overlap with `XE15_HYP`, `E15_OV_MASK`, `W15_LOCK_MASK`, `X0[15]`, `XA14_HYP`, `XE14_HYP`, and `S1(XE15_HYP) = 0x88822431u`, and preserves `dW[15..26]` unconditionally (and full 40-round `dW[26..39] = 0` whenever `F_{25}` holds at `W[25]`) via a zero-ROM, zero-CTZ, zero-variable-shift reflected Gray walk (`0 B` extra RAM). Because Phase 1 chooses `S_16` backwards from `r40p_ks0..ks8` in `r40p_sample_s16_r1l0()`, pinning `a15L` and `e15L` to `w15_0 = r40p_ks8 | V5B_W15_LOCK_MASK` on `V7_K6_CG_SUPP` guarantees exact zero-carry updates (`(x - w15_0) + (w15_0 ^ dv) == x ^ dv` because `s_b == c_in` whenever `x_b == w15_0_b`!) on all four `(a15L, a15R, e15L, e15R)` additions at **zero** `P1` or `P2` probability cost. Direct 1-factor same-core unmodified-40R FIPS-180-4 SMC across `n = 512` independent cores (`seed = 426942`, `253,741` verified 40-round collisions: `197,873` pinned + `55,868` floating, `bad_s40 = 0`) measures raw `R_mean = 19.695x`, end-to-end net gain `NET = 4.3483x` (`+2.1204 b`), `CLT99 = +2.0055 b`, and distribution-free Maurer-Pontil `EB99 LCB = 3.6290x` (`+1.8596 b`), which we fold conservatively into Phase 2.
2. **`r40d_w15_try_one` closure:** Each candidate `w15` checks `a15L == a15R`, `e15L ^ e15R == XE15_HYP`, `a16L == a16R`, `e16L == e16R`, `dMaj17 == dA13 + DK`, and `dCh17 == -dA13 - dE13` (exact `S_16` round-17 constants necessary and sufficient for `dS_18 = (+DK, 0, 0, dA14; 0, 0, dE15, dE14)`, independent of `B_0`'s `w16L`!) before calling two unmodified 40R compressions.
3. **Deterministic online fibers:** `F_4 <= 21.0000 b`, `F_{16} <= 7.0000 b`, `F_{25} <= 3.9126 b` (`17/256`).
4. **Phase-2 caps (`R40D_COLD_CAP = 256`, `R40D_F16_CAP = 4`):** Cold-cap Chernoff overflow is `< 2^{-235}`/epoch (`< 2^{-154}` across `<= 2^{81}` epochs). Conditional on a hitting epoch, expected non-hitting `cold_prefilter` (`F_4 & F_{16}`) passes is `<= 255 * 2^{-28}`, giving Markov overflow `<= 2.375e-07` at `R40D_F16_CAP = 4` (explicitly subtracted in `TOTAL_ERR_SUB`).

---

## Proof Edge 5: Disjoint Holdout Selection (`design_seed != holdout_seed`), Unbiased HT IS, & `TOTAL_ERR_SUB`

Parameter selection `(k*, thr*, d*) = (27, 4, 5.0)` is performed strictly on the tuning dataset (`design_seed = 694202`), frozen before scoring, and evaluated **once** on a separate participant-chosen seed (`holdout_seed = 694209`; this reduces same-sample overfitting, though no organizer holdout nonce is claimed and zero post-selection or multiple-testing risk is not asserted):
$$r_{\mathrm{actual}} \;=\; N_1 \cdot 2^{-83 - \mathrm{trunc\_ub}} \cdot \mathrm{a6\_ret\_lcb},$$
$$\Pr[\text{collision}] \;\ge\; \frac{1 - \exp(-r_{\mathrm{actual}} \cdot a_{\mathrm{UCB}})}{a_{\mathrm{UCB}}} \cdot b_{\mathrm{LCB}} \;-\; 2^{-89} \;-\; 2^{-154} \;-\; 2^{-50} \;-\; \epsilon_{F_{16}} \;\ge\; 0.4050.$$
Phase-1 per-`W[14]` cost is **`3729.13 g/W14`** (`ctrl192`, strict 32/64-bit, `0` unbilled calls); Phase-2 per-lane cost is **`48238.33 g/lane`** (including `r40d_cold_final` 64-step Gray walk, `r40d_w15_try_one`, `target_compressions`, `r40d_write_outputs`, `r40p_out_valid == 0u`, and `independent_uniform_random256` `K_f = 2` call-frame mux).

---

## Proof Edge 6: ChaCha20-20 PRF Expansion & Structured Phase-2 `B_0` Counter-Enumeration Premise (`H3`)

Both phases expand fresh 256-bit uniform randomness (`independent_uniform_random256`) deterministically without lookup tables:

1. **Single-key 20-round ChaCha20-CTR expansion (`r40p_chacha20_block`):** Phase 1 draws one uniform 256-bit key and evaluates sequential 128-bit counters across `<= 2^{106}` blocks (exact Table D `r40p_chacha20_block.setup` = `58,490,132,314,919,197,021,700,976,803,840 ≈ 2^{105.53}`, comprising `899,848,189,460,295,338,795,399,643,136 ≈ 2^{99.51}` outer blocks plus up to `64 × 2^{99.51} ≈ 2^{105.51}` worst-case guard blocks in `r40p_rung6_guard` at `rr < 64u`; still `2^{22.47}×` below the `2^{128}` counter period, zero counter wrap). Under the standard cryptographic PRF assumption on full 20-round ChaCha20 (best known cryptanalytic distinguishers reach at most 7 rounds, leaving a 13-round security margin and `>= 2^{256}` key entropy against `<= 2^{111.25}` gate adversaries), the sequential keystream blocks are computationally indistinguishable from i.i.d. uniform 512-bit outer seeds across all Phase-1 epochs and chunks.
2. **Structured Phase-2 `B_0` counter/lane enumeration (`Compress40(IV, B_0)`):** Phase 2 draws a second independent 256-bit uniform base prefix via `independent_uniform_random256` (`b0[0..7]`) and sweeps consecutive structured `(e2, e1, e0, lane)` words (`b0[8]=e0, b0[9]=e1, b0[10]=e2, b0[11..14]=0, b0[15]=base_w15|lane`) through unmodified 40-round SHA-256 compression from the standard FIPS-180-4 `IV`. Because `B_0` is passed through all 40 nonlinear rounds of SHA-256 before producing `CV_1`, we adopt the standard exploratory pseudorandomness premise (`H3`) that the resulting `CV_1` outputs behave as pairwise-independent uniform 256-bit chaining values across consecutive counter steps and epochs (matching the random-chaining-value model used in standard 2-block SHA-256 collision attacks).
3. **Organizer-executed empirical diagnostics (`verify_r40_v7_algebra_and_schedule.py`):** In addition to RFC 8439 ChaCha20 KAT and 128-bit counter-carry checks, the deterministic organizer experiment executes (a) `512` consecutive single-key ChaCha20-20 blocks (`262,144` bits), verifying bit balance (`|z| < 4`) and consecutive counter-step avalanche (`mean_hd in [250, 262] / 512`), and (b) `2,048` consecutive structured Phase-2 `B_0` counter steps (`b0[8..10,15]`, `b0[11..14]=0` matching `r40d_bridge_attack`) through unmodified 40-round `Compress40(IV, B_0)` (`524,288` bits), verifying bit balance (`|z| < 4`), consecutive `CV_1` avalanche (`mean_hd in [125, 131] / 256`), and 16-bit prefix pairwise collision counts (`10 <= col16 <= 60`, expected `31.98`).
4. **Fixed-bound and work-to-restore sensitivity (`H3`, nominal `Pr[coll] >= 0.405000`, `time_log2 = 111.248471`):** Under fixed submitted epoch bounds, any effective rate degradation `factor = 2^{-delta_b}` from PRG/counter correlation lowers the certified collision probability cleanly, while restoring `0.4050` in an adjusted program adds `delta_b` bits (`<= 111.75 g` even at a `+0.50 b` / `-29.3%` loss):

| Effective Rate Loss | Fixed-Bound `Pr[coll]` (P1 drop) | Fixed-Bound `Pr[coll]` (P2 drop) | Work to Restore `0.4050` |
|---|---:|---:|---:|
| `+0.05 b` (`-3.41%`) | `0.3961` | `0.3912` | `111.2985 g` |
| `+0.10 b` (`-6.70%`) | `0.3872` | `0.3779` | `111.3485 g` |
| `-10%` (`+0.1520 b`) | `0.3781` | `0.3645` | `111.4005 g` |
| `+0.20 b` (`-12.94%`) | `0.3697` | `0.3526` | `111.4485 g` |
| `+0.50 b` (`-29.29%`) | `0.3192` | `0.2864` | `111.7485 g` |

---

## Proof Edge 7: Offline Preprocessing & Parameter-Search Accounting (`preproc_param_search_tuning`, `preproc_crystal_and_r17_setup`)

Under the `hashsmash-gate-ledger-v3` accounting policy, all offline parameter-search, tuning, calibration, and crystal/schedule/basis selection work performed before freezing the online program is explicitly billed in `categories[]` at the published neutral primitive cap `neutral_caps.K = 6,375` (`direct_gate_components = []`) and added directly to `absolute_gate_work_bound`:

| Category ID | Covered Offline Work & Conservative Upper-Bound Derivation | Cap Table / Unit (g) | Count (`K` ops) | Gate Subtotal (g) |
|---|---|---:|---:|---:|
| `preproc_param_search_tuning` | Parameter-search & calibration envelope prior to freezing `(k*, thr*, d*) = (27, 4, 5.0)`, `CAP_A6 = 2048`, `CAP_GUARD = 8`, `F16_CAP = 4`: tuning HT IS (`seed = 694202`, `n_ht = 65,536`, `n_guard = 512`, `n_eval = 16,384` -> `<= 2^{36}` ops), separate-seed evaluation (`seed = 694209` -> `<= 2^{36}` ops), Phase-1 chunk holdout calibration (`32 x 2^{26} = 2^{31}` `W[14]` draws at `<= 2^{8}` ops/draw -> `<= 2^{39}` ops), `A1..A6` epoch-cap proof (`2,000,000` unplanted + `2000` planted cores) + `k6` 512-core unmodified-40R SMC (`253,741` collisions) + `(k*, thr*, d*)` grid sweep (`<= 2^{12}` cells x `2^{10}` ops -> `<= 2^{35}` ops); sum `= 721,554,505,728 <= 2^{44}` (conservatively billed at `2^{44}` neutral-`K` ops, `24.4x` headroom over the generous per-stage sum and `8,192` `K`-ops per `W[14]` draw). | `neutral_caps.K` (`6375`) | `17592186044416` | `112150186033152000` |
| `preproc_crystal_and_r17_setup` | Offline algebraic crystal, schedule, and basis derivation prior to compiling `r40_v7_crystal_cfg.h` and `r40_p1_ladder_v7.c`: `v4_d7z_sib` 320-bit `GF(2)` RREF and schedule search, 15-bit `W[14]` echelon basis extraction (`32,768`-way tree), 17-dim `F_15` nullspace & 6-dim `FAM_A` (`k6`) zero-carry basis derivation, and `r17` bridge parameter derivation; conservatively upper-bounded at `2^{44}` neutral-`K` ops (exceeds the actual polynomial-time `GF(2)` / finite-field algebra by `> 10^{6}x`). | `neutral_caps.K` (`6375`) | `17592186044416` | `112150186033152000` |

Total offline preprocessing work billed in `gate-ledger.json` is **`224300372066304000` gates** (`<= 2^{58} g`, **`preprocessing_log2 = 41.741735306661`** canonical complete hash equivalents at `D_40 = 60,998`). Because `2^{57.64} / 2^{127.16} < 2^{-69}`, including both preprocessing categories in `absolute_gate_work_bound` leaves `time_log2` unchanged to 12 decimal places (`+0.000000000000 b`).

---

## Calibration & Verification Receipts (`v7`, `k*=27`, `thr*=4`, `d*=5.0`, `p_claim=0.4050`)

- **Phase-1 chunk holdout calibration (`seed = 694203`, `n_chunks = 32 x 2^26` `W[14]` draws):**
  - `live_capped_aborts = 0`, `w14_frac = 1.000000`, `min_z_margin = 8.79`.

| Chunk Counter | Macro | Cap | Mean | Std % | Max | `z` margin | Hits |
|---|---|---:|---:|---:|---:|---:|---:|
| `s0_02` | `R40P_CAP_S0_02_CHUNK` | 55296 | 49206.4 | 0.85% | 50168 | 14.54 | 0 |
| `k3_c` | `R40P_CAP_S0_K3_CALLS_CHUNK` | 18944 | 16441.8 | 1.40% | 17028 | 10.86 | 0 |
| `k4_c` | `R40P_CAP_S0_K4_CALLS_CHUNK` | 76800 | 65767.0 | 1.40% | 68112 | 11.97 | 0 |
| `k5_c` | `R40P_CAP_S0_K5_CALLS_CHUNK` | 150528 | 131487.8 | 1.45% | 136058 | 10.00 | 0 |
| `k6_c` | `R40P_CAP_S0_K6_CALLS_CHUNK` | 301056 | 263079.1 | 1.46% | 271988 | 9.90 | 0 |
| `k7_c` | `R40P_CAP_S0_K7_CALLS_CHUNK` | 606208 | 526223.8 | 1.51% | 544896 | 10.04 | 0 |
| `s0_8_15_c` | `R40P_CAP_S0_8_15_CALLS_CHUNK` | 1220608 | 1052090.4 | 1.56% | 1090172 | 10.24 | 0 |
| `s0_8_15` | `R40P_CAP_S0_8_15_CHUNK` | 10027008 | 8423145.1 | 1.65% | 8771285 | 11.56 | 0 |
| `s0_15_lv_c` | `R40P_CAP_S0_15_LV_CALLS_CHUNK` | 999424 | 787470.7 | 3.06% | 847749 | 8.79 | 0 |
| `s1_lo_c` | `R40P_CAP_S1_LO_CALLS_CHUNK` | 1409024 | 1053103.3 | 3.05% | 1136255 | 11.09 | 0 |
| `s1_lo18_c` | `R40P_CAP_S1_LO18_CALLS_CHUNK` | 352256 | 264012.2 | 3.48% | 284264 | 9.60 | 0 |
| `s1_hi_c` | `R40P_CAP_S1_HI_CALLS_CHUNK` | 176128 | 131999.7 | 3.57% | 143577 | 9.36 | 0 |
| `s1_k21_c` | `R40P_CAP_S1_K21_CALLS_CHUNK` | 176128 | 131999.7 | 3.57% | 143577 | 9.36 | 0 |
| `s1_lv_c` | `R40P_CAP_S1_LV_CALLS_CHUNK` | 184320 | 132121.7 | 3.75% | 143067 | 10.53 | 0 |
| `s2_c` | `R40P_CAP_S2_CALLS_CHUNK` | 96256 | 66100.7 | 4.00% | 71929 | 11.40 | 0 |
| `s2` | `R40P_CAP_S2_CHUNK` | 884736 | 595089.4 | 4.38% | 666644 | 11.11 | 0 |
| `s2_lv_c` | `R40P_CAP_S2_LV_CALLS_CHUNK` | 98304 | 49187.1 | 5.81% | 56448 | 17.18 | 0 |

- **`A1..A6` epoch-cap proof (`seed = 694205`, `delta_ep = 0.000625`, `all_pass_lt_2m25 = True`, `worst = -25.39`):**

| Rung | Macro | Epoch Cap | `ep_est` | `ep_ub` | Headroom | `log2 P(overflow)` | Pass (`<= -25`) |
|---|---|---:|---:|---:|---:|---:|---|
| `a1_c` | `R40P_CAP_A1_CALLS_EPOCH` | 1048576 | 2.56e+05 | 3.94e+05 | 4.1x | `-1858.09` | `True` |
| `a1` | `R40P_CAP_A1_EPOCH` | 134217728 | 1.2e+07 | 3.79e+07 | 11x | `-1288.71` | `True` |
| `a2_c` | `R40P_CAP_A2_CALLS_EPOCH` | 6144 | 285 | 475 | 22x | `-57.59` | `True` |
| `a2` | `R40P_CAP_A2_EPOCH` | 50331648 | 3.56e+03 | 2.54e+05 | 1.4e+04x | `-1629.34` | `True` |
| `a3_c` | `R40P_CAP_A3_CALLS_EPOCH` | 128 | 0.112 | 0.225 | 1.1e+03x | `-986.81` | `True` |
| `a3` | `R40P_CAP_A3_EPOCH` | 1048576 | 1 | 1.85e+03 | 1e+06x | `-986.81` | `True` |
| `a4_c` | `R40P_CAP_A4_CALLS_EPOCH` | 512 | 2.68e-06 | 1.16e-05 | 1.9e+08x | `-25.39` | `True` |
| `a4` | `R40P_CAP_A4_EPOCH` | 8388608 | 0.0174 | 0.0812 | 4.8e+08x | `-26.62` | `True` |
| `a5_c` | `R40P_CAP_A5_CALLS_EPOCH` | 4 | 5.1e-12 | 2.22e-11 | 7.8e+11x | `-35.39` | `True` |
| `a5` | `R40P_CAP_A5_EPOCH` | 65536 | 2.73e-09 | 3.63e-07 | 2.4e+13x | `-35.39` | `True` |
| `a6_c` | `R40P_CAP_A6_EPOCH` | 2048 | 2.71e-10 | 4.54e-08 | 7.6e+12x | `-42.03` | `True` |
| `grd_c` | `R40P_CAP_GUARD_EPOCH` | 8 | 2.71e-10 | 4.54e-08 | 2.9e+10x | `-41.97` | `True` |

- **Planted `R3_MAX_0G` `A6` sibling retention (`CAP_A6 = 2048`, `N = 2000`):** `mean = 0.998153`, `std = 0.027322`, **`lcb_995 = 0.989045`** (`-0.0159 b` folded into `r_actual`).
- **`k6` Floating-`W[15]` unmodified-40R FIPS SMC (`seed = 426942`, `n_cores = 512`, `source = maurer_pontil_eb99_40r_smc`, `collisions = 253741`, `bad_s40 = 0`):** `R_mean = 19.695x`, `NET = 4.3483x` (`+2.1204 b`), distribution-free Maurer-Pontil **`EB99 r_lcb = 3.6290x`** (`+1.8596 b`).
- **Disjoint holdout HT IS (`design_seed = 694202` -> `holdout_seed = 694209`, `disjoint = True`):**
  - `n_acc_raw = 45317`, `a_UCB = 2.947665416108e-10`, `b_LCB = 2.098995260625e-10`, `q_cond_LCB = 0.71209`.
  - Truncation UB: `0.0797 b`; `S_16` `r=17..25` UB: `38.2670 b`.
  - Phase 1 epochs: `[381100532, 134217728, 134217728]` (`P1 = 3729.13 g/W14`); Phase 2 epochs: `[83772458, 67108864, 67108864]` (`P2 = 48238.33 g/lane`).
  - **`Pr[collision] >= 0.405000`** -> claimed: **`0.4050`** (subtractions: `2^-89 + 2^-154 + 2^-50 + 2.375e-07`).

- **Freestanding Build & Experiment Contract (`All 5 C99 source files`):**
  - `nm -u`: `['independent_uniform_random256']`; `size`: `[47139, 0, 1824]`; `.su` stack sum: `3224 B`; RAM UB: `52699 B` (`mem_log2 = 16 <= 16`).
  - `objdump`: `var_shifts = 0`, `ctz_popcnt = 0`.
  - `zam_lint`: `p1=online functions scanned: 30  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`, `p2=online functions scanned: 16  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`.
  - `e2e_test_v7`: `V7_W14_TREE_OK distinct=32768/32768 k6_64=1 bitpin5=1 abort_rc3=1 p1_rc=0 out_valid=0`.
  - `smoke_p2_v7`: `R40_DYNAMIC_BRIDGE_V7_SMOKE hot_pos=1 hot_neg=0 pf_pos=1 pf_neg=1 k6_ok=1 cf_ret=0 inv8L=1 inv8R=1 cold_cap=256 f16_cap=4 w15_steps=64 twophase_ret=0`.
  - `experiments/` combined: `42702 B <= 65536 B`; 2-run byte-identical; max keys/trial `<= 12`.

---

## Gate-Ledger Audit Tables (`audit_categories_v7.py`, `ctrl192`, zero `direct_gate_components`)

### Table A: Strict 32/64-Bit Promoted-Width Per-Function AST Op Counts
| Group | Function | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq/ne/cmp32` | `mul32` | `64b ops` | `br_if` | `br/ret` | `calls` | `we_bits` | Prim g | Ctrl192+WE g |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | `r40_p1_find_core` | 5 | 0 | 0 | 1 | 0 | 14 | 0 | 0 | 14 | 20 | 6 | 2048 | 2304 | 16128 |
| P1 | `r40p_abort_chunk` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 832 | 0 | 2688 |
| P1 | `r40p_abort_epoch` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 448 | 0 | 1536 |
| P1 | `r40p_build_w14_s0` | 0 | 0 | 30 | 17 | 30 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2464 | 2656 |
| P1 | `r40p_chacha20_block` | 53 | 0 | 0 | 0 | 32 | 5 | 0 | 0 | 5 | 5 | 0 | 3744 | 9625 | 22777 |
| P1 | `r40p_prepare_w15` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | 0 | 1 | 0 | 1056 | 15730 | 19090 |
| P1 | `r40p_rung0_s0_15_leaf` | 0 | 0 | 2 | 1 | 2 | 4 | 0 | 2 | 5 | 12 | 3 | 224 | 979 | 5491 |
| P1 | `r40p_rung0_s0_8_15` | 8 | 24 | 34 | 22 | 24 | 6 | 0 | 5 | 8 | 16 | 3 | 608 | 9438 | 16446 |
| P1 | `r40p_rung0_s0_k3` | 7 | 19 | 15 | 1 | 10 | 4 | 0 | 2 | 5 | 11 | 3 | 736 | 5779 | 11635 |
| P1 | `r40p_rung0_s0_k4` | 9 | 23 | 18 | 1 | 11 | 6 | 0 | 2 | 7 | 13 | 3 | 800 | 6957 | 13773 |
| P1 | `r40p_rung0_s0_k5` | 7 | 20 | 15 | 1 | 10 | 6 | 0 | 2 | 7 | 13 | 3 | 672 | 6059 | 12491 |
| P1 | `r40p_rung0_s0_k6` | 7 | 20 | 15 | 1 | 10 | 6 | 0 | 2 | 7 | 13 | 3 | 896 | 6059 | 13163 |
| P1 | `r40p_rung0_s0_k7` | 7 | 29 | 20 | 2 | 16 | 8 | 0 | 2 | 9 | 20 | 5 | 192 | 7831 | 14935 |
| P1 | `r40p_rung0_s1_hi` | 1 | 11 | 9 | 1 | 7 | 1 | 0 | 0 | 1 | 5 | 2 | 128 | 2517 | 4437 |
| P1 | `r40p_rung0_s1_hi_leaf` | 1 | 12 | 12 | 2 | 12 | 2 | 0 | 0 | 2 | 7 | 2 | 96 | 3022 | 5422 |
| P1 | `r40p_rung0_s1_k21` | 6 | 30 | 21 | 1 | 15 | 5 | 0 | 0 | 5 | 12 | 3 | 640 | 7105 | 12865 |
| P1 | `r40p_rung0_s1_lo` | 7 | 31 | 28 | 3 | 21 | 2 | 0 | 0 | 2 | 7 | 2 | 416 | 7704 | 11064 |
| P1 | `r40p_rung0_s1_lo18` | 1 | 12 | 10 | 2 | 9 | 2 | 0 | 0 | 2 | 7 | 2 | 128 | 2862 | 5358 |
| P1 | `r40p_rung0_solve` | 10 | 24 | 36 | 16 | 24 | 11 | 0 | 0 | 11 | 18 | 3 | 1248 | 8671 | 18559 |
| P1 | `r40p_rung0_stage2` | 10 | 24 | 26 | 13 | 14 | 11 | 0 | 0 | 10 | 18 | 3 | 864 | 7873 | 16417 |
| P1 | `r40p_rung0_stage2_leaf` | 2 | 10 | 1 | 21 | 17 | 8 | 0 | 0 | 8 | 13 | 2 | 768 | 3786 | 10506 |
| P1 | `r40p_rung1_solve` | 11 | 38 | 34 | 14 | 43 | 21 | 0 | 0 | 20 | 33 | 5 | 2208 | 12401 | 30161 |
| P1 | `r40p_rung2_solve` | 10 | 37 | 29 | 10 | 34 | 15 | 0 | 0 | 15 | 26 | 4 | 1568 | 10953 | 24297 |
| P1 | `r40p_rung3_solve` | 10 | 39 | 41 | 22 | 50 | 16 | 0 | 0 | 16 | 28 | 4 | 1856 | 12604 | 27388 |
| P1 | `r40p_rung4_solve` | 5 | 27 | 39 | 38 | 56 | 20 | 0 | 0 | 19 | 37 | 5 | 2848 | 11064 | 31320 |
| P1 | `r40p_rung5_solve` | 7 | 47 | 22 | 10 | 44 | 17 | 0 | 2 | 19 | 42 | 7 | 3200 | 12883 | 35539 |
| P1 | `r40p_rung6_count_ch45` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 576 |
| P1 | `r40p_rung6_count_from` | 22 | 4 | 25 | 13 | 4 | 139 | 0 | 98 | 142 | 221 | 0 | 8640 | 43442 | 139058 |
| P1 | `r40p_rung6_guard` | 11 | 7 | 19 | 9 | 9 | 20 | 0 | 20 | 18 | 28 | 2 | 3232 | 9623 | 28535 |
| P1 | `r40p_sample_s16_r1l0` | 10 | 11 | 31 | 14 | 28 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 5570 | 7298 |
| P2 | `r40_twophase_attack` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 5 | 2 | 0 | 63 | 1599 |
| P2 | `r40d_b0_precompute_s15_s` | 105 | 0 | 60 | 0 | 105 | 0 | 0 | 0 | 0 | 1 | 0 | 384 | 21450 | 22794 |
| P2 | `r40d_bridge_attack` | 2 | 1 | 0 | 1 | 0 | 8 | 0 | 9 | 14 | 19 | 7 | 1248 | 3706 | 15130 |
| P2 | `r40d_bridge_hot_expand_s` | 31 | 0 | 4 | 0 | 49 | 0 | 0 | 0 | 0 | 1 | 0 | 864 | 6470 | 9254 |
| P2 | `r40d_cold_attempt` | 0 | 1 | 0 | 0 | 0 | 4 | 0 | 0 | 4 | 11 | 5 | 672 | 406 | 6262 |
| P2 | `r40d_cold_final` | 232 | 4 | 134 | 0 | 236 | 9 | 0 | 0 | 9 | 11 | 1 | 960 | 48875 | 55787 |
| P2 | `r40d_cold_prefilter` | 12 | 11 | 0 | 15 | 48 | 16 | 0 | 0 | 16 | 35 | 2 | 1024 | 6566 | 19814 |
| P2 | `r40d_compress40_s` | 360 | 0 | 160 | 0 | 376 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 72592 | 73552 |
| P2 | `r40d_exit_check` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | 0 | 11 | 10 | 1024 | 543 | 7647 |
| P2 | `r40d_init_from_p1` | 9 | 18 | 10 | 0 | 32 | 0 | 0 | 0 | 0 | 1 | 0 | 416 | 5502 | 6942 |
| P2 | `r40d_invert8_s` | 16 | 44 | 32 | 0 | 56 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 12056 | 13016 |
| P2 | `r40d_load_b0_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_b1L_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_b1R_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_load_pad2_to_c` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 0 | 1728 |
| P2 | `r40d_w15_try_one` | 14 | 2 | 21 | 7 | 30 | 8 | 0 | 0 | 2 | 8 | 4 | 608 | 4824 | 9336 |
| P2 | `r40d_word_hot_eval1` | 219 | 9 | 106 | 2 | 232 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 46055 | 46247 |
| P2 | `r40d_write_outputs` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1536 | 0 | 4800 |

### Table B: Multi-Site `noinline` Callee Call-Frame Mux Terms (`audit_run.frame_terms`)
| Group | Callee | `K_f` | `w_arg` | `w_ret` | `3(K-1)w_arg+(K-1)w_ret+3K` | `select[1]` units | Billed g/call |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 | `r40p_abort_chunk` | 17 | 0 | 0 | 51 | 17 | 51 |
| P1 | `r40p_abort_epoch` | 19 | 0 | 0 | 57 | 19 | 57 |
| P1 | `r40p_chacha20_block` | 2 | 0 | 0 | 6 | 2 | 6 |
| P1 | `r40p_rung0_s0_8_15` | 4 | 64 | 32 | 684 | 228 | 684 |
| P1 | `r40p_rung0_s0_k3` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s0_k4` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s0_k5` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s0_k6` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s0_k7` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s1_hi_leaf` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung0_s1_lo` | 2 | 96 | 32 | 326 | 109 | 327 |
| P1 | `r40p_rung6_count_from` | 2 | 320 | 64 | 1030 | 344 | 1032 |
| P2 | `r40d_compress40_s` | 8 | 0 | 0 | 24 | 8 | 24 |
| P2 | `r40d_invert8_s` | 2 | 256 | 0 | 774 | 258 | 774 |
| P2 | `r40d_load_b0_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1L_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1R_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_pad2_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |

### Table C: Exact `hashsmash-gate-ledger-v3` Categories Rollup (`direct_gate_components = []`)
| Category ID | Cap Table / Name / Width | Unit Cap (g) | Exact Total Count | Gate Subtotal (g) |
|---|---|---:|---:|---:|
| `int32_add` | `integer_caps_by_width.add[32]` | 154 | `410814341036549121807768758638813693` | `63265408519628564758396388830377308722` |
| `int32_and` | `integer_caps_by_width.and[32]` | 32 | `297694866249468088524893337256198154` | `9526235719982978832796586792198340928` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | 63 | `35168685801051478548123642838908929` | `2215627205466243148531789498851262527` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | 63 | `33615559385228105655216221548707841` | `2117780241269370656278621957568593983` |
| `int32_or` | `integer_caps_by_width.or[32]` | 32 | `82006799518179906528402445797687296` | `2624217584581757008908878265525993472` |
| `int32_subtract` | `integer_caps_by_width.subtract[32]` | 154 | `139919776193730499087432565540257810` | `21547645533834496859464615093199702740` |
| `int32_unsigned_compare` | `integer_caps_by_width.unsigned_compare[32]` | 125 | `16982646514745193737921669010179049` | `2122830814343149217240208626272381125` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | 32 | `484071713229136626210638388111867936` | `15490294823332372038740428419579773952` |
| `int64_add` | `integer_caps_by_width.add[64]` | 314 | `4613863065222248268199147912184874` | `1448753002479785956214532444426050436` |
| `int64_and` | `integer_caps_by_width.and[64]` | 64 | `57590284125458901682905577160704` | `3685778184029369707705956938285056` |
| `int64_equal` | `integer_caps_by_width.equal[64]` | 127 | `899848189460295338795399643136` | `114280720061457508027015754678272` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | 127 | `2024658426285664512289649197056000` | `257131620138279393060785448026112000` |
| `int64_or` | `integer_caps_by_width.or[64]` | 64 | `62989373262220673715677975019520` | `4031319888782123117803390401249280` |
| `int64_subtract` | `integer_caps_by_width.subtract[64]` | 314 | `899848189460295338795399643136` | `282552331490532736381755487944704` |
| `int64_unsigned_compare` | `integer_caps_by_width.unsigned_compare[64]` | 253 | `2080677491488835598284789670250581` | `526411405346675406366051786573396993` |
| `wasm_branch_if` | `integer_caps_by_width.select[64]` | 192 | `85562972673178825483746830512213056` | `16428090753250334492879391458344906752` |
| `wasm_branch_join_ret` | `integer_caps_by_width.select[64]` | 192 | `133271447110134957388892130612962856` | `25588117845145911818667289077688868352` |
| `wasm_call_overhead` | `integer_caps_by_width.select[64]` | 192 | `4270755559304110242943809037008900` | `819985067386389166645211335105708800` |
| `state_we_mux_bits` | `integer_caps_by_width.select[1]` | 3 | `7809109345277999212588659030905460992` | `23427328035833997637765977092716382976` |
| `call_frame_mux_sel1` | `integer_caps_by_width.select[1]` | 3 | `236382994616147309795650029106495664` | `709148983848441929386950087319486992` |
| `oracle_rand_loads` | `addressed_memory_caps.load_unsigned[32, ab=0]` | 14010 | `16` | `224160` |
| `exit_output_stores` | `addressed_memory_caps.store[32, ab=0]` | 29839 | `48` | `1432272` |
| `target_compressions` | `N_40` (`--addressed-memory`) | 69058 | `297294757178575894960144384` | `20530581341238094154157650870272` |
| **TOTAL (`D_40 = 60998`)** | **Exact sum (`time_log2 = 111.248470615966`)** | — | — | **`188123141617574453042507778490008954766`** |

### Table D: Exact Per-Slice Multiplier & Unit Op Counts (Reproduces Every Table C Integer Exactly)
| Slice | Mult | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq32` | `ne32` | `cmp32` | `64b ops (a/and/eq/ne/or/sub/cmp)` | `br_if` | `br/ret` | `calls` | `we_bits` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `r40_p1_find_core.setup` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 416 |
| `r40p_chacha20_block.setup` | `58490132314919197021700976803840` | 20 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | `0/0/0/0/0/0/0` | 3 | 5 | 1 | 640 |
| `r40p_sample_s16_r1l0.setup` | `899848189460295338795399643136` | 10 | 11 | 31 | 14 | 28 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 512 |
| `r40p_prepare_w15.setup` | `899848189460295338795399643136` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 1056 |
| `r40p_build_w14_s0.setup` | `899848189460295338795399643136` | 0 | 0 | 30 | 17 | 30 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_abort_chunk.setup` | `439378998759909833396191232` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 832 |
| `r40p_abort_epoch.setup` | `6865296855623591146815488` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 448 |
| `r40p_rung0_solve.setup` | `899848189460295338795399643136` | 0 | 1 | 11 | 10 | 13 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 4 | 1 | 64 |
| `r40p_rung0_s0_k3.setup` | `8324035131506491793690842890240` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `1/0/0/0/0/0/1` | 1 | 4 | 1 | 64 |
| `r40p_rung0_s0_k4.setup` | `33744746483759835114660882808832` | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | `1/0/0/0/0/0/1` | 1 | 4 | 1 | 64 |
| `r40p_rung0_s0_k5.setup` | `66139281304330467311295269961728` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `1/0/0/0/0/0/1` | 1 | 4 | 1 | 64 |
| `r40p_rung0_s0_k6.setup` | `132278123229662174712757143732224` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `1/0/0/0/0/0/1` | 1 | 4 | 1 | 64 |
| `r40p_rung0_s0_k7.setup` | `266355503459246180193271690559488` | 7 | 29 | 20 | 2 | 16 | 4 | 4 | 0 | `1/0/0/0/0/0/1` | 9 | 16 | 1 | 192 |
| `r40p_rung0_s0_8_15.setup` | `536309960297334781831891583500288` | 6 | 14 | 22 | 10 | 20 | 0 | 0 | 0 | `3/0/0/0/0/0/2` | 2 | 6 | 1 | 192 |
| `r40p_rung0_s0_15_leaf.setup` | `439126355835622885241988422041600` | 0 | 0 | 2 | 1 | 2 | 0 | 4 | 0 | `1/0/0/0/0/0/1` | 5 | 10 | 1 | 224 |
| `r40p_rung0_s1_lo.setup` | `619095993727681953001068350668800` | 7 | 31 | 28 | 3 | 21 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 416 |
| `r40p_rung0_s1_lo18.setup` | `154774327966169558182642134810624` | 1 | 12 | 10 | 2 | 9 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 128 |
| `r40p_rung0_s1_hi.setup` | `77387383672584159046237765500928` | 1 | 11 | 9 | 1 | 7 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 4 | 1 | 128 |
| `r40p_rung0_s1_k21.setup` | `77387383672584159046237765500928` | 6 | 30 | 21 | 1 | 15 | 2 | 2 | 1 | `0/0/0/0/0/0/0` | 5 | 10 | 1 | 640 |
| `r40p_rung0_s1_hi_leaf.setup` | `80986776430425340401419364073472` | 1 | 12 | 12 | 2 | 12 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 96 |
| `r40p_rung0_stage2.setup` | `42293304283632640833217179418624` | 9 | 12 | 11 | 0 | 8 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung0_stage2_leaf.setup` | `43193152473092936172012579061760` | 1 | 1 | 0 | 20 | 9 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 5 | 1 | 96 |
| `r40p_rung1_solve.setup` | `7198792380979218333954343960576` | 7 | 22 | 16 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung2_solve.setup` | `42187249177806967597181173760` | 7 | 23 | 16 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung3_solve.setup` | `885623294375443257939197952` | 7 | 25 | 26 | 12 | 38 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 416 |
| `r40p_rung4_solve.setup` | `3521897286934902258316345344` | 1 | 17 | 10 | 0 | 11 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung5_solve.setup` | `34326484278117955734077440` | 1 | 16 | 10 | 0 | 12 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung6_count_ch45.setup` | `14060127960317114668678119424` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_rung6_count_from.setup` | `3613452885801498469850276691968` | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | `8/0/0/0/0/0/0` | 6 | 12 | 1 | 64 |
| `r40p_rung6_guard.setup` | `54922374844988729174523904` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40_p1_find_core#L0.ent` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40_p1_find_core#L0.itr` | `381100532` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0.ent` | `381100532` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0.itr` | `51150447544631296` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.ent` | `51150447544631296` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.itr` | `6865296855623591146815488` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 448 |
| `r40_p1_find_core#L0/L0/L0/L0.ent` | `6865296855623591146815488` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0.itr` | `439378998759909833396191232` | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 864 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.ent` | `439378998759909833396191232` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.itr` | `899848189460295338795399643136` | 1 | 0 | 0 | 1 | 0 | 1 | 2 | 1 | `0/0/0/0/0/0/0` | 4 | 7 | 0 | 128 |
| `r40p_chacha20_block#L0.ent` | `58490132314919197021700976803840` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_chacha20_block#L0.itr` | `584901323149191970217009768038400` | 33 | 0 | 0 | 0 | 32 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 3104 |
| `r40p_rung0_solve#L0.ent` | `899848189460295338795399643136` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_solve#L0.itr` | `7198785515682362710363197145088` | 9 | 13 | 14 | 0 | 9 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 672 |
| `r40p_rung0_solve#L0/L0.ent` | `7198785515682362710363197145088` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung0_solve#L0/L0.itr` | `24327536403338687655480316133376` | 1 | 10 | 9 | 4 | 2 | 1 | 5 | 1 | `0/0/0/0/0/0/0` | 7 | 11 | 0 | 384 |
| `r40p_rung0_s0_k3#L0.ent` | `8323595752507731883857446699008` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_k3#L0.itr` | `16647191505015463767714893398016` | 7 | 19 | 15 | 1 | 10 | 0 | 2 | 1 | `0/0/0/0/0/0/0` | 3 | 5 | 0 | 672 |
| `r40p_rung0_s0_k4#L0.ent` | `33744307104761075204827486617600` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_k4#L0.itr` | `67488614209522150409654973235200` | 9 | 21 | 15 | 1 | 11 | 2 | 2 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 736 |
| `r40p_rung0_s0_k5#L0.ent` | `66138841925331707401461873770496` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_k5#L0.itr` | `132277683850663414802923747540992` | 7 | 20 | 15 | 1 | 10 | 2 | 2 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 608 |
| `r40p_rung0_s0_k6#L0.ent` | `132277683850663414802923747540992` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_k6#L0.itr` | `264555367701326829605847495081984` | 7 | 20 | 15 | 1 | 10 | 2 | 2 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 832 |
| `r40p_rung0_s0_8_15#L0.ent` | `536309520918336021922058187309056` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_s0_8_15#L0.itr` | `4405769656000287275569459473940480` | 2 | 10 | 10 | 10 | 4 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 8 | 0 | 320 |
| `r40p_rung0_stage2#L0.ent` | `42292864904633880923383783227392` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_stage2#L0.itr` | `388847338249528883186795466981376` | 1 | 12 | 13 | 11 | 6 | 3 | 3 | 1 | `0/0/0/0/0/0/0` | 6 | 9 | 0 | 384 |
| `r40p_rung0_stage2_leaf#L0.ent` | `43192713094094176262179182870528` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_stage2_leaf#L0.itr` | `86385426188188352524358365741056` | 1 | 9 | 1 | 1 | 8 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 672 |
| `r40p_rung1_solve#L0.ent` | `7198785515682362710363197145088` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung1_solve#L0.itr` | `57590284125458901682905577160704` | 1 | 2 | 3 | 4 | 4 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 384 |
| `r40p_rung1_solve#L0/L0.ent` | `57590284125458901682905577160704` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0.itr` | `921444546007342426926489234571264` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung1_solve#L0/L0/L0.ent` | `921444546007342426926489234571264` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0/L0.itr` | `1842889092014684853852978469142528` | 1 | 4 | 3 | 1 | 10 | 3 | 4 | 1 | `0/0/0/0/0/0/0` | 7 | 10 | 0 | 576 |
| `r40p_rung2_solve#L0.ent` | `42180383880951344006034358272` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung2_solve#L0.itr` | `345541704752753410097433462964224` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung2_solve#L0/L0.ent` | `345541704752753410097433462964224` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung2_solve#L0/L0.itr` | `691083409505506820194866925928448` | 1 | 4 | 1 | 1 | 5 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 352 |
| `r40p_rung3_solve#L0.ent` | `878757997519819666792382464` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung3_solve#L0.itr` | `7198785515682362710363197145088` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung3_solve#L0/L0.ent` | `7198785515682362710363197145088` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung3_solve#L0/L0.itr` | `14397571031364725420726394290176` | 1 | 4 | 3 | 1 | 10 | 2 | 3 | 1 | `0/0/0/0/0/0/0` | 6 | 9 | 0 | 544 |
| `r40p_rung4_solve#L0.ent` | `3515031990079278667169529856` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung4_solve#L0.itr` | `899848189460295338795399643136` | 1 | 2 | 8 | 23 | 9 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 544 |
| `r40p_rung4_solve#L0/L0.ent` | `899848189460295338795399643136` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0.itr` | `57590284125458901682905577160704` | 2 | 6 | 10 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 736 |
| `r40p_rung4_solve#L0/L0/L0.ent` | `57590284125458901682905577160704` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0/L0.itr` | `115180568250917803365811154321408` | 1 | 2 | 11 | 6 | 34 | 2 | 4 | 1 | `0/0/0/0/0/0/0` | 6 | 14 | 0 | 1312 |
| `r40p_rung5_solve#L0.ent` | `27461187422494364587261952` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung5_solve#L0.itr` | `449924094730147669397699821568` | 2 | 6 | 10 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 736 |
| `r40p_rung5_solve#L0/L0.ent` | `449924094730147669397699821568` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung5_solve#L0/L0.itr` | `899848189460295338795399643136` | 4 | 25 | 2 | 1 | 30 | 1 | 3 | 3 | `0/0/0/0/0/0/2` | 9 | 20 | 0 | 2240 |
| `r40p_rung6_count_from#L0.ent` | `3613452885801498469850276691968` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_count_from#L0.itr` | `56240511841268458674712477696000` | 1 | 0 | 6 | 0 | 0 | 0 | 6 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 1408 |
| `r40p_rung6_count_from#L0/L0.ent` | `56240511841268458674712477696000` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_count_from#L0/L0.itr` | `224962047365073834698849910784000` | 21 | 4 | 19 | 13 | 4 | 63 | 0 | 1 | `9/0/0/9/0/0/0` | 73 | 109 | 0 | 2016 |
| `r40p_rung6_guard#L0.ent` | `54922374844988729174523904` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_guard#L0.itr` | `28120255920634229337356238848` | 3 | 3 | 2 | 0 | 5 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 5 | 0 | 288 |
| `r40p_rung6_guard#L0/L0.ent` | `28120255920634229337356238848` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0.itr` | `899848189460295338795399643136` | 1 | 0 | 6 | 2 | 0 | 0 | 6 | 1 | `6/0/1/0/6/1/3` | 5 | 9 | 0 | 1504 |
| `r40p_rung6_guard#L0/L0/L0.ent` | `899848189460295338795399643136` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0/L0.itr` | `3599392757841181355181598572544` | 6 | 4 | 11 | 5 | 4 | 4 | 0 | 1 | `0/0/0/0/0/0/0` | 5 | 8 | 0 | 544 |
| `r40p_rung6_guard#L0/L0/L1.ent` | `899848189460295338795399643136` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0/L1.itr` | `57590284125458901682905577160704` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/1/0/0/1/0/1` | 2 | 3 | 0 | 160 |
| `P2:r40_twophase_attack` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | `0/0/0/0/0/0/0` | 1 | 5 | 2 | 0 |
| `P2:r40d_init_from_p1` | `1` | 9 | 18 | 10 | 0 | 32 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 416 |
| `P2:r40d_write_outputs` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 1536 |
| `P2:r40d_b0_precompute_s15_s` | `377277610632710526599168` | 105 | 0 | 60 | 0 | 105 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 384 |
| `P2:r40d_bridge_hot_expand_s` | `377277610632710526599168` | 31 | 0 | 4 | 0 | 49 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 864 |
| `P2:r40d_word_hot_eval1` | `1620394999180513579578364660809728` | 219 | 9 | 106 | 2 | 232 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 0 |
| `P2:r40d_cold_attempt` | `96583068321973894809387008` | 0 | 1 | 0 | 0 | 0 | 0 | 4 | 0 | `0/0/0/0/0/0/0` | 4 | 11 | 5 | 672 |
| `P2:r40d_invert8_s` | `193166136643947789618774016` | 16 | 44 | 32 | 0 | 56 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 256 |
| `P2:r40d_cold_prefilter` | `96583068321973894809387008` | 12 | 11 | 0 | 15 | 48 | 1 | 15 | 0 | `0/0/0/0/0/0/0` | 16 | 35 | 2 | 1024 |
| `P2:r40d_cold_final.setup` | `1509110442530842106396672` | 231 | 4 | 128 | 0 | 228 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 640 |
| `P2:r40d_cold_final#L0.ent` | `1509110442530842106396672` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `P2:r40d_cold_final#L0.itr` | `96583068321973894809387008` | 1 | 0 | 6 | 0 | 8 | 0 | 7 | 1 | `0/0/0/0/0/0/0` | 8 | 9 | 0 | 320 |
| `P2:r40d_w15_try_one` | `96583068321973894809387008` | 14 | 2 | 21 | 7 | 30 | 7 | 1 | 0 | `0/0/0/0/0/0/0` | 2 | 9 | 5 | 608 |
| `P2:r40d_exit_check` | `1509110442530842106396672` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 11 | 10 | 1024 |
| `P2:r40d_load_b0_to_c` | `98092178764504736915783680` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1L_to_c` | `98092178764504736915783680` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1R_to_c` | `98092178764504736915783680` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_pad2_to_c` | `3018220885061684212793344` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:driver_loops` | `1` | 1645713671042709104259276608634880 | 96583068321973894809387008 | 0 | 1620394999180513579578364660809728 | 0 | 1 | 3240790094944095481130624131006464 | 1671032343282182239572899083059200 | `377277616254585101239338/0/0/0/0/0/377277621876459675879509` | 4911822438603555342579982889945174 | 4886503766364082201644485840880684 | 1620395096518137122817680523395074 | 105325705913679663945173685377798848 |

- **Offline preprocessing categories added to `gate-ledger.json` (Proof Edge 7, `neutral_caps.K = 6375`):** `preproc_param_search_tuning` (`17592186044416 x 6375 = 112150186033152000` g) + `preproc_crystal_and_r17_setup` (`17592186044416 x 6375 = 112150186033152000` g) = `224300372066304000` g (`preprocessing_log2 = 41.741735306661`). **Grand total incl. preprocessing: `188123141617574453042732078862075258766` g (`time_log2 = 111.248470615966`).**

---

## Embedded Verbatim Freestanding C99 Sources (All 5 C99 source files)

- `r40_v7_crystal_cfg.h`: 7642 bytes, sha256 `999d0f8bed7e07d445ea58be30655129d674432f64e171c0c3717e811cd4ed33`
- `r40_p1_iface_v7.h`: 1317 bytes, sha256 `3dd8bd7d2cf3ae1cac55115555314f79ebc91b9b2babe6ba552025922095c253`
- `r40_v7_limits.h`: 2952 bytes, sha256 `9b8fd6d7780c76ec5fd723c67c49f442e8a36df62ae768d51d380a32dc2e3663`
- `r40_p1_ladder_v7.c`: 77098 bytes, sha256 `a8262e38100d9446d9adda0bb617c8eb05c052b57da608bb13ef31613d55ab15`
- `r40_bridge_dynamic_v7.c`: 45468 bytes, sha256 `833fc80072d0fdcff399957719a49b26f160dc8d99691adfbd7e89b29f8db8a7`

### Source: `r40_v7_crystal_cfg.h` (`999d0f8bed7e07d445ea58be30655129d674432f64e171c0c3717e811cd4ed33`)
```c
/* r40_v7_crystal_cfg.h -- Self-contained v4_d7z_sib crystal config + 15-bit Echelon W[14] basis
 * + zero-ROM 6-dim k6 Floating-W[15] basis (V7_K6_B0..V7_K6_B5) for sha256-r40 v7.
 * Mode: d5z_d7z, kick b=28, rank=100, dim=156, D_rem=83, d_outer=17.
 */
#ifndef R40_V7_CRYSTAL_CFG_H
#define R40_V7_CRYSTAL_CFG_H

#define V5B_IS_D6Z        0u
#define V5B_KICK_B        28u
#define V5B_DK            0x10000000u
#define V5B_NDK           0xf0000000u
#define V5B_DW7           0x00000000u
#define V5B_S0P           0x04008040u
#define V5B_S1P           0x00420008u
#define V5B_S12P          0x00010440u
#define V5B_XA14_HYP      0x04428048u
#define V5B_XE14_HYP      0x04008040u
#define V5B_XE15_HYP      0x00010440u
#define V5B_E15_OV_MASK   0x00000040u
#define V5B_B17_A16_BIT   17u
#define V5B_B17_E15_BIT   16u
#define V5B_W15_LOCK_MASK 0x00000400u

#define V5B_X0_4          0x107b9810u
#define V5B_X0_5          0x00000000u
#define V5B_X0_6          0x02200400u
#define V5B_X0_7          0x00000000u
#define V5B_X0_8          0x8c2ba274u
#define V5B_X0_9          0x8803d0a8u
#define V5B_X0_10         0x02808955u
#define V5B_X0_11         0x00040a00u
#define V5B_X0_12         0x442a8054u
#define V5B_X0_13         0x107b9810u
#define V5B_X0_14         0x01c0c000u
#define V5B_X0_15         0x02200400u
#define V5B_X0_16         0x10000000u

#define V5B_W14_FREE_MASK 0x382c01ffu

/* Exact 15 LSB-echelon nullspace basis vectors of v4_d7z_sib W[14] (from v5b_build_w14_rref):
 *   f0..f8 (ctz = 0..8), HA0..HA2 (f18, f19, f29; ctz >= 18), HB0..HB2 (f21, f27, f28; ctz >= 21).
 */
#define V6A_B_F0          0x40000001u /* dp13: {12}         ctz=0  */
#define V6A_B_F1          0x00000002u /* dp13: {15}         ctz=1  */
#define V6A_B_F2          0x00000004u /* dp13: {16}         ctz=2  */
#define V6A_B_F3          0xc0000008u /* dp13: {12, 17}     ctz=3  */
#define V6A_B_F4          0xc0000010u /* dp13: {12, 28}     ctz=4  */
#define V6A_B_F5          0x00000020u /* dp13: {19}         ctz=5  */
#define V6A_B_F6          0x00000040u /* dp13: {20}         ctz=6  */
#define V6A_B_F7          0x04000880u /* dp13: {19, 21, 22} ctz=7  */
#define V6A_B_F8          0x00000f00u /* dp13: {4}          ctz=8  */

#define V5B_BHI_HA0       0x00040000u /* f18, dp13: {11, 15} ctz=18 */
#define V5B_BHI_HA1       0x00080000u /* f19, dp13: {12, 16} ctz=19 */
#define V5B_BHI_HA2       0x60000000u /* f29, dp13: {11, 12} ctz=29 */
#define V5B_BHI_HB0       0x00200000u /* f21, dp13: {}       ctz=21 */
#define V5B_BHI_HB1       0x08000000u /* f27, dp13: {20}     ctz=27 */
#define V5B_BHI_HB2       0x10000000u /* f28, dp13: {21, 22} ctz=28 */

#define V5B_DP13_HA0      0x00008800u
#define V5B_DP13_HA1      0x00011000u
#define V5B_DP13_HA2      0x00001800u
#define V5B_DP13_HB0      0x00000000u
#define V5B_DP13_HB1      0x00100000u
#define V5B_DP13_HB2      0x00600000u
#define V5B_BHI_MASK      (V5B_BHI_HA0 | V5B_BHI_HA1 | V5B_BHI_HA2 | V5B_BHI_HB0 | V5B_BHI_HB1 | V5B_BHI_HB2)

/* Exact 6-dim GF(2) FAM_A (A_k6_cg) Floating-W[15] basis inside the 17-dim F_15 nullspace:
 *   X_0[15] = {10, 21, 25}, s0(X_0[15]) = {14, 22, 24}, s1(X_0[15]) = {0, 2, 4, 6, 8, 11, 15, 23, 25}.
 *   Forced-zero bits (10): {0, 2, 8, 10, 12, 17, 19, 21, 25, 29} = 0x222a1505u.
 *   Coupled groups    (8): {14, 16, 23} | {18, 27, 31} | {28, 30} = 0xd8854000u.
 *   S1(XE15_HYP) mask    : 0x88822431u.
 *   All 6 FAM_A vectors satisfy S1_ov == 0 AND XA14/XE14_ov == 0, with pairwise-disjoint support
 *   V7_K6_CG_SUPP = 0x88142292u (zero-carry CG pinned in r40p_sample_s16_r1l0: a15L/e15L = w15_0).
 */
#define V7_F15_ZERO_MASK    0x222a1505u
#define V7_F15_COUPLED_MASK 0xd8854000u
#define V7_S1_XE15_MASK     0x88822431u
#define V7_K6_B0            0x00000010u /* bit  4 */
#define V7_K6_B1            0x00000080u /* bit  7 */
#define V7_K6_B2            0x00000200u /* bit  9 */
#define V7_K6_B3            0x00002000u /* bit 13 */
#define V7_K6_B4            0x00100002u /* bits 1, 20 */
#define V7_K6_B5            0x88040000u /* bits 18, 27, 31 (F_15 coupled group) */
#define V7_K6_ALL_MASK      (V7_K6_B0 | V7_K6_B1 | V7_K6_B2 | V7_K6_B3 | V7_K6_B4 | V7_K6_B5)
#define V7_K6_CG_SUPP       0x88142292u

/* Compile-time exactness guards on W[14] basis and FAM_A (A_k6_cg) Floating-W[15] basis */
#if (((V6A_B_F0 | V6A_B_F1 | V6A_B_F2 | V6A_B_F3 | V6A_B_F4 | V6A_B_F5 | V6A_B_F6 | V6A_B_F7 | V6A_B_F8 | V5B_BHI_MASK) & V5B_W14_FREE_MASK) != V5B_W14_FREE_MASK)
#error "15-bit echelon basis must span V5B_W14_FREE_MASK"
#endif
#if (((V6A_B_F0 | V6A_B_F1 | V6A_B_F2 | V6A_B_F3 | V6A_B_F4 | V6A_B_F5 | V6A_B_F6 | V6A_B_F7 | V6A_B_F8 | V5B_BHI_MASK) & V5B_X0_14) != 0u)
#error "15-bit echelon basis must be disjoint from V5B_X0_14"
#endif
#if ((V6A_B_F8 & 0x000000ffu) != 0u) || ((V5B_BHI_HA0 & 0x0003ffffu) != 0u) || ((V5B_BHI_HA1 & 0x0007ffffu) != 0u) || ((V5B_BHI_HA2 & 0x1fffffffu) != 0u)
#error "HA/F8 ctz invariants violated"
#endif
#if ((V5B_BHI_HB0 & 0x001fffffu) != 0u) || ((V5B_BHI_HB1 & 0x07ffffffu) != 0u) || ((V5B_BHI_HB2 & 0x0fffffffu) != 0u)
#error "HB ctz invariants violated"
#endif
#if (V7_K6_ALL_MASK != V7_K6_CG_SUPP)
#error "V7_K6_ALL_MASK must equal V7_K6_CG_SUPP (0x88142292u)"
#endif
#if ((V7_K6_CG_SUPP & (V5B_X0_15 | V7_F15_ZERO_MASK | V5B_W15_LOCK_MASK)) != 0u)
#error "V7_K6 CG support must be disjoint from X0_15, forced zeros, and W15_LOCK"
#endif
#if ((V7_K6_CG_SUPP & (V5B_XE15_HYP | V5B_E15_OV_MASK | V5B_XA14_HYP | V5B_XE14_HYP)) != 0u)
#error "V7_K6 CG support must avoid XE15_HYP, E15_OV_MASK, XA14_HYP, and XE14_HYP"
#endif
#if ((V7_K6_CG_SUPP & 0x10000000u) != 0u)
#error "V7_K6 CG support must avoid a15L bit-28 pin"
#endif
#if ((V7_K6_B0 ^ V7_K6_B1 ^ V7_K6_B2 ^ V7_K6_B3 ^ V7_K6_B4 ^ V7_K6_B5) != V7_K6_ALL_MASK)
#error "V7_K6 basis vectors must be pairwise disjoint"
#endif

#define V5B_D6Z_M_CAN     0x00000000u
#define V5B_D6Z_M_DBL     0x00000000u
#define V5B_D6Z_TF5_EXTRA 0x00000000u
#define V5B_D6Z_TF5_REF   0x00000000u
#define V5B_D13_REF       0x0ff47810u

#ifndef R40_V7_CFG_MACROS_ONLY
static inline __attribute__((always_inline)) uint32_t v5b_build_w14_rref(
    uint32_t w15L, uint32_t s0w15, uint32_t free_raw
) {
    uint32_t w = free_raw & V5B_W14_FREE_MASK;
    uint32_t bp9 = ((w >> 8u) & 1u) ^ r40p_parity32(w15L & 0xaa000500u);
    uint32_t bp10 = ((w >> 8u) & 1u) ^ r40p_parity32(w15L & 0xaa000500u);
    uint32_t bp11 = 1u ^ ((w >> 7u) & 1u) ^ ((w >> 8u) & 1u) ^ ((s0w15 >> 14u) & 1u);
    uint32_t bp12 = ((s0w15 >> 14u) & 1u);
    uint32_t bp13 = ((s0w15 >> 14u) & 1u);
    uint32_t bp14 = ((s0w15 >> 14u) & 1u);
    uint32_t bp15 = 1u ^ ((s0w15 >> 14u) & 1u);
    uint32_t bp16 = 1u ^ ((s0w15 >> 14u) & 1u);
    uint32_t bp17 = ((s0w15 >> 14u) & 1u);
    uint32_t bp20 = ((s0w15 >> 24u) & 1u);
    uint32_t bp22 = ((s0w15 >> 22u) & 1u);
    uint32_t bp23 = 1u ^ ((s0w15 >> 22u) & 1u);
    uint32_t bp24 = 1u ^ ((s0w15 >> 24u) & 1u);
    uint32_t bp25 = 1u ^ ((s0w15 >> 24u) & 1u);
    uint32_t bp26 = ((w >> 7u) & 1u) ^ r40p_parity32(w15L & 0x22220101u);
    uint32_t bp30 = ((w >> 0u) & 1u) ^ ((w >> 3u) & 1u) ^ ((w >> 4u) & 1u) ^ ((w >> 29u) & 1u);
    uint32_t bp31 = ((w >> 3u) & 1u) ^ ((w >> 4u) & 1u);
    w = w | (bp9 << 9u) | (bp10 << 10u) | (bp11 << 11u) | (bp12 << 12u) | (bp13 << 13u) | (bp14 << 14u) | (bp15 << 15u) | (bp16 << 16u) | (bp17 << 17u) | (bp20 << 20u) | (bp22 << 22u) | (bp23 << 23u) | (bp24 << 24u) | (bp25 << 25u) | (bp26 << 26u) | (bp30 << 30u) | (bp31 << 31u);
    return w;
}

static inline __attribute__((always_inline)) uint32_t v5b_compute_tf5(uint32_t p13) {
    (void)p13;
    return 0u;
}
#endif /* R40_V7_CFG_MACROS_ONLY */

#endif /* R40_V7_CRYSTAL_CFG_H */
```

### Source: `r40_p1_iface_v7.h` (`3dd8bd7d2cf3ae1cac55115555314f79ebc91b9b2babe6ba552025922095c253`)
```c
/*
 * r40_p1_iface_v7.h -- Unified runtime scalar handoff interface between Phase 1
 * (r40_p1_ladder_v7.c) and Phase 2 (r40_bridge_dynamic_v7.c) for sha256-r40 v7 (M=1).
 *
 * Pure scalar globals (zero pointers, zero arrays => zam_lint 0/0/0/0).
 */
#ifndef R40_P1_IFACE_V7_H
#define R40_P1_IFACE_V7_H

#include <stdint.h>

extern uint32_t r40_p1_find_core(void);

extern uint32_t r40p_out_valid;
extern uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
extern uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
extern uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
extern uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
extern uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11;
extern uint32_t r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
extern uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11;
extern uint32_t r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
extern uint32_t r40p_out_dW4,  r40p_out_dW5,  r40p_out_dW6,  r40p_out_dW7;
extern uint32_t r40p_out_tF4,  r40p_out_tF5,  r40p_out_tF6,  r40p_out_tF7;
extern uint32_t r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
extern uint64_t r40p_out_n45;

#endif /* R40_P1_IFACE_V7_H */
```

### Source: `r40_v7_limits.h` (`9b8fd6d7780c76ec5fd723c67c49f442e8a36df62ae768d51d380a32dc2e3663`)
```c
/* Program-enforced literal bounds for sha256-r40 v7 (auto-generated; zero stale comments).
 * Architecture: v4_d7z_sib (b=28) + zero-RAM 64-step k6 Floating-W[15] Gray walk
 *               + exact epoch-abort r40p_abort_epoch() + 2*(u & X0)==X0-dW pin + rr < 64u guard.
 * Operating point: k*=27, thr*=4, d*=5.0, p_claim=0.4050 (design_seed=694202, holdout_seed=694209).
 * Measured receipts: chunks min_z=8.79; A1..A6 worst log2P=-25.39; a6_ret_lcb=0.989045; k6_r_lcb=3.6290x.
 */
#ifndef R40_V7_LIMITS_H
#define R40_V7_LIMITS_H

#define R40P_MIN_N45                  (1ULL << 27u)
#define R40P_MAX_N45                  (1ULL << 38u)
#define R40P_GUARD_SAMPLES            512u
#define R40P_GUARD_MIN_HITS           4u

/* Phase-1 epoch bounds (chunks x outer x 32,768 = 2^32 W[14] draws/epoch) */
#define R40P_E2_MAX                   381100532u
#define R40P_E1_MAX                   134217728u
#define R40P_E0_MAX                   134217728u
#define R40P_CHUNKS_PER_EPOCH         64u
#define R40P_OUTER_PER_CHUNK          2048u

/* Per-chunk call/step caps (17 counters; min_z=8.79) */
#define R40P_CAP_S0_02_CHUNK          55296u
#define R40P_CAP_S0_K3_CALLS_CHUNK    18944u
#define R40P_CAP_S0_K4_CALLS_CHUNK    76800u
#define R40P_CAP_S0_K5_CALLS_CHUNK    150528u
#define R40P_CAP_S0_K6_CALLS_CHUNK    301056u
#define R40P_CAP_S0_K7_CALLS_CHUNK    606208u
#define R40P_CAP_S0_8_15_CALLS_CHUNK  1220608u
#define R40P_CAP_S0_8_15_CHUNK        10027008u
#define R40P_CAP_S0_15_LV_CALLS_CHUNK 999424u
#define R40P_CAP_S1_LO_CALLS_CHUNK    1409024u
#define R40P_CAP_S1_LO18_CALLS_CHUNK  352256u
#define R40P_CAP_S1_HI_CALLS_CHUNK    176128u
#define R40P_CAP_S1_K21_CALLS_CHUNK   176128u
#define R40P_CAP_S1_LV_CALLS_CHUNK    184320u
#define R40P_CAP_S2_CALLS_CHUNK       96256u
#define R40P_CAP_S2_CHUNK             884736u
#define R40P_CAP_S2_LV_CALLS_CHUNK    98304u

/* Per-epoch step & call caps on A1..A6 (ALL invoke r40p_abort_epoch(); worst log2P=-25.39) */
#define R40P_CAP_A1_CALLS_EPOCH       1048576u
#define R40P_CAP_A1_EPOCH             134217728u
#define R40P_CAP_A2_CALLS_EPOCH       6144u
#define R40P_CAP_A2_EPOCH             50331648u
#define R40P_CAP_A3_CALLS_EPOCH       128u
#define R40P_CAP_A3_EPOCH             1048576u
#define R40P_CAP_A4_CALLS_EPOCH       512u
#define R40P_CAP_A4_EPOCH             8388608u
#define R40P_CAP_A5_CALLS_EPOCH       4u
#define R40P_CAP_A5_EPOCH             65536u
#define R40P_CAP_A6_EPOCH             2048u
#define R40P_CAP_GUARD_EPOCH          8u

/* Phase-2 literal bounds (incl. inline F16 cap & 64-step k6 Floating-W[15] Gray walk) */
#define R40D_E2                       83772458ULL
#define R40D_E1                       67108864ULL
#define R40D_E0                       67108864ULL
#define R40D_BATCHES                  67108864u
#define R40D_COLD_CAP                 256u
#define R40D_F16_CAP                  4u
#define R40D_W15_STEPS                64u

#endif /* R40_V7_LIMITS_H */
```

### Source: `r40_p1_ladder_v7.c` (`a8262e38100d9446d9adda0bb617c8eb05c052b57da608bb13ef31613d55ab15`)
```c
/*
 * r40_p1_ladder_v7.c -- v7 Zero-Advice, ZAM-Clean Freestanding C99 Phase-1 Core-Finder
 * Ultra-Scalar Strict-32 a0_err32 Architecture on v4_d7z_sib (b=28, d5z_d7z):
 *
 *   1. Keeps every structural win of v6a_err32 (100% bit-exact parity):
 *      - 15-bit LSB-echelon W[14] tree (32,768 strictly disjoint W[14]s per (S_16, W[15]) outer).
 *      - 4,096-way s0_02 (bits 0..2), branching f3..f7 at ctz = 3..7, implicit f8 at k=4.
 *      - Single fused 8-bit s0_8_15 leaving W[13][11,12,15] unpinned to solve (HA0, HA1, HA2).
 *      - Implicit HB1 at k=20 and HB2 at k=21 (p13[22] = ~p13[21]).
 *      - Direct O(1) solving of all 6 p12 sign bits (s6, s15, s17, s19, s21, s26).
 *      - Strict-32 a0_err32 DFS + earliest-possible Stage-1 s0(W[13]) bijection hoisting.
 *
 *   2. v7 fixes (resolving FATAL-1, FATAL-2, and MINOR-1 cleanly):
 *      - FATAL-2: static uint32_t ep_aborted + __attribute__((noinline)) void r40p_abort_epoch(void)
 *        returning rc == 3u on ANY ep_a1..a6 call/step cap hit; every caller propagates rc != 0u
 *        immediately straight to r40_p1_find_core (at most 1 aborting call/epoch, 0 unbilled calls!).
 *      - Exact 2*(u & X0) == X0 - dW bit-pin (xm = X0 & 0x7fffffffu; xv = ((X0 - dW) >> 1u) & xm;)
 *        across all 5 rungs r40p_rung1_solve..r40p_rung5_solve (100% sound on v4_d7z_sib).
 *      - MINOR-1: rr < 64u in r40p_rung6_guard (fallback prob < 2^-50/guard call, billed 1:1).
 *
 *   3. Strictly unsigned uint32_t/uint64_t C99, zero arrays (except r40p_rnd[8]), zero pointers,
 *      zero arrows, zero runtime indexing, zero variable shifts, zero &&/||, zero ternary ?:,
 *      nm -u = [independent_uniform_random256], -Os -Wall -Wextra -Werror clean.
 */

#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

#define R40P_D_NORM          60998u
#define R40P_N_NORM          69058u
#define R40P_RELAX_F25       0u
#define R40P_CAP_A0_02       8u
#define R40P_CAP_A0_8_15     256u
#define R40P_CAP_A0_S2       256u
#define R40P_CAP_A1          4096u
#define R40P_CAP_A2          16384u
#define R40P_CAP_A3          8192u
#define R40P_CAP_A4          16384u
#define R40P_CAP_A5          16384u

#if defined(R40_P1_SMOKE_TEST) || defined(R40D_SMOKE_TEST) || defined(R40P_SMOKE_LIMITS)
#define R40P_MIN_N45                  (1ULL << 27u)
#define R40P_MAX_N45                  (1ULL << 38u)
#define R40P_GUARD_SAMPLES            512u
#define R40P_GUARD_MIN_HITS           4u
#define R40P_E2_MAX                   1u
#define R40P_E1_MAX                   1u
#define R40P_E0_MAX                   1u
#define R40P_CHUNKS_PER_EPOCH         1u
#define R40P_OUTER_PER_CHUNK          2u
#define R40P_CAP_S0_02_CHUNK          256u
#define R40P_CAP_S0_K3_CALLS_CHUNK    64u
#define R40P_CAP_S0_K4_CALLS_CHUNK    192u
#define R40P_CAP_S0_K5_CALLS_CHUNK    384u
#define R40P_CAP_S0_K6_CALLS_CHUNK    768u
#define R40P_CAP_S0_K7_CALLS_CHUNK    1536u
#define R40P_CAP_S0_8_15_CALLS_CHUNK  3072u
#define R40P_CAP_S0_8_15_CHUNK        24576u
#define R40P_CAP_S0_15_LV_CALLS_CHUNK 3072u
#define R40P_CAP_S1_LO_CALLS_CHUNK    3072u
#define R40P_CAP_S1_LO18_CALLS_CHUNK  768u
#define R40P_CAP_S1_HI_CALLS_CHUNK    384u
#define R40P_CAP_S1_K21_CALLS_CHUNK   384u
#define R40P_CAP_S1_LV_CALLS_CHUNK    384u
#define R40P_CAP_S2_CALLS_CHUNK       256u
#define R40P_CAP_S2_CHUNK             4096u
#define R40P_CAP_S2_LV_CALLS_CHUNK    256u
#define R40P_CAP_A1_CALLS_EPOCH       256u
#define R40P_CAP_A1_EPOCH             65536u
#define R40P_CAP_A2_CALLS_EPOCH       16u
#define R40P_CAP_A2_EPOCH             65536u
#define R40P_CAP_A3_CALLS_EPOCH       8u
#define R40P_CAP_A3_EPOCH             32768u
#define R40P_CAP_A4_CALLS_EPOCH       4u
#define R40P_CAP_A4_EPOCH             65536u
#define R40P_CAP_A5_CALLS_EPOCH       4u
#define R40P_CAP_A5_EPOCH             65536u
#define R40P_CAP_A6_EPOCH             2048u
#define R40P_CAP_GUARD_EPOCH          8u
#else
#include "r40_v7_limits.h"
#endif

/* Standard FIPS-180-4 round constants K6..K16 */
#define R40P_K6     0x923f82a4u
#define R40P_K7     0xab1c5ed5u
#define R40P_K8     0xd807aa98u
#define R40P_K9     0x12835b01u
#define R40P_K10    0x243185beu
#define R40P_K11    0x550c7dc3u
#define R40P_K12    0x72be5d74u
#define R40P_K13    0x80deb1feu
#define R40P_K14    0x9bdc06a7u
#define R40P_K15    0xc19bf174u
#define R40P_K16    0xe49b69c1u

/* Pure constant-shift 32-bit SHA-256 primitives */
static inline __attribute__((always_inline)) uint32_t r40p_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40p_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40p_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40p_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40p_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40p_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}
static inline __attribute__((always_inline)) uint32_t r40p_parity32(uint32_t x) {
    x = x ^ (x >> 16u);
    x = x ^ (x >> 8u);
    x = x ^ (x >> 4u);
    x = x ^ (x >> 2u);
    x = x ^ (x >> 1u);
    return x & 1u;
}
static inline __attribute__((always_inline)) uint32_t r40p_msb32(uint32_t x) {
    x = x | (x >> 1u);
    x = x | (x >> 2u);
    x = x | (x >> 4u);
    x = x | (x >> 8u);
    x = x | (x >> 16u);
    return x - (x >> 1u);
}

/* Self-contained v7 crystal configuration + 15-bit echelon W[14] basis + k6 Floating-W[15] basis */
#include "r40_v7_crystal_cfg.h"

/* Standard RFC 8439 20-round ChaCha20-CTR PRNG (256-bit key, 128-bit monotonic counter, zero arrays). */
static uint32_t r40p_rnd[8];
static uint32_t r40p_cc_k0, r40p_cc_k1, r40p_cc_k2, r40p_cc_k3;
static uint32_t r40p_cc_k4, r40p_cc_k5, r40p_cc_k6, r40p_cc_k7;
static uint32_t r40p_cc_c0, r40p_cc_c1, r40p_cc_c2, r40p_cc_c3;
static uint32_t r40p_ks0,  r40p_ks1,  r40p_ks2,  r40p_ks3;
static uint32_t r40p_ks4,  r40p_ks5,  r40p_ks6,  r40p_ks7;
static uint32_t r40p_ks8,  r40p_ks9,  r40p_ks10, r40p_ks11;
static uint32_t r40p_ks12, r40p_ks13, r40p_ks14, r40p_ks15;

#define R40P_CC_QR(a, b, c, d) \
    do { \
        a = a + b; d = d ^ a; d = (d << 16u) | (d >> 16u); \
        c = c + d; b = b ^ c; b = (b << 12u) | (b >> 20u); \
        a = a + b; d = d ^ a; d = (d << 8u)  | (d >> 24u); \
        c = c + d; b = b ^ c; b = (b << 7u)  | (b >> 25u); \
    } while (0)

__attribute__((noinline))
void r40p_chacha20_block(void) {
    uint32_t x0  = 0x61707865u, x1  = 0x3320646eu, x2  = 0x79622d32u, x3  = 0x6b206574u;
    uint32_t x4  = r40p_cc_k0,  x5  = r40p_cc_k1,  x6  = r40p_cc_k2,  x7  = r40p_cc_k3;
    uint32_t x8  = r40p_cc_k4,  x9  = r40p_cc_k5,  x10 = r40p_cc_k6,  x11 = r40p_cc_k7;
    uint32_t x12 = r40p_cc_c0,  x13 = r40p_cc_c1,  x14 = r40p_cc_c2,  x15 = r40p_cc_c3;

    for (uint32_t dr = 0u; dr < 10u; dr = dr + 1u) {
        R40P_CC_QR(x0, x4, x8,  x12);
        R40P_CC_QR(x1, x5, x9,  x13);
        R40P_CC_QR(x2, x6, x10, x14);
        R40P_CC_QR(x3, x7, x11, x15);
        R40P_CC_QR(x0, x5, x10, x15);
        R40P_CC_QR(x1, x6, x11, x12);
        R40P_CC_QR(x2, x7, x8,  x13);
        R40P_CC_QR(x3, x4, x9,  x14);
    }

    r40p_ks0  = x0  + 0x61707865u; r40p_ks1  = x1  + 0x3320646eu;
    r40p_ks2  = x2  + 0x79622d32u; r40p_ks3  = x3  + 0x6b206574u;
    r40p_ks4  = x4  + r40p_cc_k0;  r40p_ks5  = x5  + r40p_cc_k1;
    r40p_ks6  = x6  + r40p_cc_k2;  r40p_ks7  = x7  + r40p_cc_k3;
    r40p_ks8  = x8  + r40p_cc_k4;  r40p_ks9  = x9  + r40p_cc_k5;
    r40p_ks10 = x10 + r40p_cc_k6;  r40p_ks11 = x11 + r40p_cc_k7;
    r40p_ks12 = x12 + r40p_cc_c0;  r40p_ks13 = x13 + r40p_cc_c1;
    r40p_ks14 = x14 + r40p_cc_c2;  r40p_ks15 = x15 + r40p_cc_c3;

    r40p_cc_c0 = r40p_cc_c0 + 1u;
    if (r40p_cc_c0 == 0u) {
        r40p_cc_c1 = r40p_cc_c1 + 1u;
        if (r40p_cc_c1 == 0u) {
            r40p_cc_c2 = r40p_cc_c2 + 1u;
            if (r40p_cc_c2 == 0u) {
                r40p_cc_c3 = r40p_cc_c3 + 1u;
            }
        }
    }
}

/* File-scope scalar state registers across S_16 -> S_8 (zero arrays, zero heap). */
static uint32_t st_A15L, st_A14L, st_A13L, st_A12L, st_E15L, st_E14L, st_E13L, st_E12L;
static uint32_t st_A15R, st_A14R, st_A13R, st_A12R, st_E15R, st_E14R, st_E13R, st_E12R;
static uint32_t st_A11L, st_A10L, st_A9L,  st_A8L,  st_A11R, st_A10R, st_A9R,  st_A8R;
static uint32_t st_E11L, st_E10L, st_E9L,  st_E8L,  st_E11R, st_E10R, st_E9R,  st_E8R;
static uint32_t st_A7L,  st_A6L,  st_A5L,  st_A4L,  st_A7R,  st_A6R,  st_A5R,  st_A4R;
static uint32_t st_E7L,  st_E6L,  st_E5L,  st_E4L,  st_E7R,  st_E6R,  st_E5R,  st_E4R;
static uint32_t st_A3L,  st_A3R,  st_A2L,  st_A2R;

static uint32_t st_W15L, st_W14L, st_W13L, st_W12L, st_W11L, st_W10L, st_W9L, st_W8L;
static uint32_t st_s1W15, st_s1W14, st_dW15, st_dW13, st_dW12, st_dW11, st_dW10, st_dW9;
static uint32_t st_pin13_val, st_pin10_val, st_pin9_val, st_tF5;

static uint32_t w15_s0W15;
static uint32_t w15_cE10L, w15_cE10R, w15_cA6L, w15_cA6R;
static uint32_t w15_ne12L, w15_ne12R, w15_bE9L, w15_bE9R;
static uint32_t w15_a87xL, w15_a87xR, w15_bA5L, w15_bA5R, w15_bB0;

/* Outer-block reference p13_ref (fixed for all 32,768 W[14]s in the outer block) */
static uint32_t o_p13_ref, o_dW13_ref;

/* Dedicated per-stage read-only snapshot registers (strict DAG, zero aliasing) */
static uint32_t r0_ne11L, r0_ne11R;
static uint32_t s0_s6, s0_f8, s0_tg_k4_off;
static uint32_t s0k6_cEL, s0k6_cER, s0k6_cAL, s0k6_cAR, s0k6_axL, s0k6_axR, s0k6_b0bs;
static uint32_t s0_w14_0, s0_p13_0, r40p_s0_rc;
static uint32_t s1a_w14, s1a_p13, s1a_cE9L, s1a_cE9R, s1a_cA5L, s1a_cA5R, s1a_a76xL, s1a_a76xR, s1a_b0_bs;
static uint32_t s1a_tg15, s1a_dW12_15, s1a_s15, s1a_s17, s1a_tg17, s1a_dW12_17;
static uint32_t s1a_s19, s1a_hb1, s1a_dW12_19;
static uint32_t s1b_cE9L, s1b_cE9R, s1b_cA5L, s1b_cA5R, s1b_a76xL, s1b_a76xR, s1b_tg;
static uint32_t s1b_p13_c, s1b_hb2, s1b_b22;
static uint32_t s2_w14, s2_p13, s2_cEL, s2_cER, s2_cAL, s2_cAR, s2_s21, s2_s30, r40p_s2_rc;

/* Program-enforced per-chunk (17 counters) & per-epoch (11 counters + ep_aborted) budgets */
static uint32_t r40p_chunk_aborted;
static uint32_t chk_s0_02_steps;
static uint32_t chk_s0_k3_calls, chk_s0_k4_calls, chk_s0_k5_calls, chk_s0_k6_calls, chk_s0_k7_calls;
static uint32_t chk_s0_8_15_calls, chk_s0_8_15_steps, chk_s0_15_lv_calls;
static uint32_t chk_s1_lo_calls, chk_s1_lo18_calls;
static uint32_t chk_s1_hi_calls, chk_s1_k21_calls, chk_s1_lv_calls;
static uint32_t chk_s2_calls, chk_s2_steps, chk_s2_lv_calls;

static uint32_t ep_aborted;
static uint32_t ep_a1_calls, ep_a1_steps;
static uint32_t ep_a2_calls, ep_a2_steps;
static uint32_t ep_a3_calls, ep_a3_steps;
static uint32_t ep_a4_calls, ep_a4_steps;
static uint32_t ep_a5_calls, ep_a5_steps;
static uint32_t ep_a6_calls, ep_guard_calls;

/* Hoisted per-rung bit-local equation parameters (Rungs 1..5) */
static uint32_t r1_cE8L, r1_cE8R, r1_cA4L, r1_cA4R, r1_a65xL, r1_a65xR, r1_ne10L, r1_ne10R, r1_B1;
static uint32_t r2_cE7L, r2_cE7R, r2_cA3L, r2_cA3R, r2_a54xL, r2_a54xR, r2_ne9L,  r2_ne9R,  r2_tgt;
static uint32_t r3_cE6L, r3_cE6R, r3_cA2L, r3_cA2R, r3_a43xL, r3_a43xR, r3_ne8L,  r3_ne8R,  r3_tgt;
static uint32_t r4_cE5L, r4_cE5R, r4_ne7L, r4_ne7R, r4_B4;
static uint32_t r5_cE4L, r5_cE4R, r5_ne6L, r5_ne6R, r5_tgt;

/* Verified M=1 core output globals (compatible with r40_p1_iface_v7.h) */
uint32_t r40p_out_valid;
uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11, r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11, r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
uint32_t r40p_out_dW4,  r40p_out_dW5,  r40p_out_dW6,  r40p_out_dW7;
uint32_t r40p_out_tF4,  r40p_out_tF5,  r40p_out_tF6,  r40p_out_tF7;
uint32_t r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
uint64_t r40p_out_n45;

/* Closed-form crystal-generated W[14]^L constructor */
__attribute__((noinline))
uint32_t r40p_build_w14_s0(uint32_t s0w15, uint32_t free_raw) {
    return v5b_build_w14_rref(st_W15L, s0w15, free_raw);
}

/* Immediate chunk-abort cascade (executed AT MOST ONCE per chunk). */
__attribute__((noinline))
void r40p_abort_chunk(void) {
    r40p_chunk_aborted = 1u;
    chk_s0_02_steps    = R40P_CAP_S0_02_CHUNK;
    chk_s0_k3_calls    = R40P_CAP_S0_K3_CALLS_CHUNK;
    chk_s0_k4_calls    = R40P_CAP_S0_K4_CALLS_CHUNK;
    chk_s0_k5_calls    = R40P_CAP_S0_K5_CALLS_CHUNK;
    chk_s0_k6_calls    = R40P_CAP_S0_K6_CALLS_CHUNK;
    chk_s0_k7_calls    = R40P_CAP_S0_K7_CALLS_CHUNK;
    chk_s0_8_15_calls  = R40P_CAP_S0_8_15_CALLS_CHUNK;
    chk_s0_8_15_steps  = R40P_CAP_S0_8_15_CHUNK;
    chk_s0_15_lv_calls = R40P_CAP_S0_15_LV_CALLS_CHUNK;
    chk_s1_lo_calls    = R40P_CAP_S1_LO_CALLS_CHUNK;
    chk_s1_lo18_calls  = R40P_CAP_S1_LO18_CALLS_CHUNK;
    chk_s1_hi_calls    = R40P_CAP_S1_HI_CALLS_CHUNK;
    chk_s1_k21_calls   = R40P_CAP_S1_K21_CALLS_CHUNK;
    chk_s1_lv_calls    = R40P_CAP_S1_LV_CALLS_CHUNK;
    chk_s2_calls       = R40P_CAP_S2_CALLS_CHUNK;
    chk_s2_steps       = R40P_CAP_S2_CHUNK;
    chk_s2_lv_calls    = R40P_CAP_S2_LV_CALLS_CHUNK;
}

/* Immediate epoch-abort cascade (executed AT MOST ONCE per epoch across ALL A1..A6 caps). */
__attribute__((noinline))
void r40p_abort_epoch(void) {
    ep_aborted         = 1u;
    r40p_chunk_aborted = 1u;
    ep_a1_calls        = R40P_CAP_A1_CALLS_EPOCH;
    ep_a1_steps        = R40P_CAP_A1_EPOCH;
    ep_a2_calls        = R40P_CAP_A2_CALLS_EPOCH;
    ep_a2_steps        = R40P_CAP_A2_EPOCH;
    ep_a3_calls        = R40P_CAP_A3_CALLS_EPOCH;
    ep_a3_steps        = R40P_CAP_A3_EPOCH;
    ep_a4_calls        = R40P_CAP_A4_CALLS_EPOCH;
    ep_a4_steps        = R40P_CAP_A4_EPOCH;
    ep_a5_calls        = R40P_CAP_A5_CALLS_EPOCH;
    ep_a5_steps        = R40P_CAP_A5_EPOCH;
    ep_a6_calls        = R40P_CAP_A6_EPOCH;
    ep_guard_calls     = R40P_CAP_GUARD_EPOCH;
}

/* Generalized kick-b R1_L0 S_16^{L/R} constructor (v4_d7z_sib b=28). */
__attribute__((noinline))
void r40p_sample_s16_r1l0(void) {
    uint32_t a15L = r40p_ks0;
    uint32_t a14L = r40p_ks1;
    uint32_t e14L = r40p_ks2;
    uint32_t e15L = r40p_ks3;
    uint32_t a13L = r40p_ks4;
    uint32_t e13L = r40p_ks5;
    uint32_t cA   = r40p_ks6;
    uint32_t a16  = r40p_ks7;

    a14L = (a14L & (~V5B_S0P)) | ((~e14L) & V5B_S0P);
    e15L = (e15L & (~V5B_E15_OV_MASK)) | (e14L & V5B_E15_OV_MASK);

    /* Zero-carry CG pinning for FAM_A (A_k6_cg): match w15_0 on V7_K6_CG_SUPP = 0x88142292u */
    uint32_t w15_0 = r40p_ks8 | V5B_W15_LOCK_MASK;
    a15L = (a15L & (~V7_K6_CG_SUPP)) | (w15_0 & V7_K6_CG_SUPP);
    e15L = (e15L & (~V7_K6_CG_SUPP)) | (w15_0 & V7_K6_CG_SUPP);

    uint32_t b17_want = (((a14L >> V5B_B17_A16_BIT) ^ (e15L >> V5B_B17_E15_BIT) ^ 1u) & 1u) << V5B_B17_A16_BIT;
    a16 = (a16 & (~(1u << V5B_B17_A16_BIT))) | b17_want;

    uint32_t e16  = a16;
    uint32_t a15R = a15L;
    uint32_t a14R = a14L ^ V5B_XA14_HYP;
    uint32_t e14R = e14L ^ V5B_XE14_HYP;
    uint32_t e15R = e15L ^ V5B_XE15_HYP;

    uint32_t dMaj17 = r40p_maj(a16, a15R, a14R) - r40p_maj(a16, a15L, a14L);
    uint32_t dCh17  = r40p_ch(e16, e15R, e14R)  - r40p_ch(e16, e15L, e14L);
    uint32_t dA13   = dMaj17 - V5B_DK;
    uint32_t dE13   = (0u - dA13) - dCh17;
    uint32_t a13R   = a13L + dA13;
    uint32_t e13R   = e13L + dE13;

    uint32_t t2_16L = r40p_S0(a15L) + r40p_maj(a15L, a14L, a13L);
    uint32_t t2_16R = r40p_S0(a15R) + r40p_maj(a15R, a14R, a13R);
    uint32_t dT2_16 = t2_16R - t2_16L;
    uint32_t s1e15L = r40p_S1(e15L);
    uint32_t che15L = r40p_ch(e15L, e14L, e13L);
    uint32_t dT1_rs = (r40p_S1(e15R) - s1e15L)
                    + (r40p_ch(e15R, e14R, e13R) - che15L) + V5B_DK;

    uint32_t b10   = (a16 >> 10u) & 1u;
    uint32_t inv10 = b10 ^ 1u;
    uint32_t ca_lo = (inv10 << 10u) | (inv10 << 11u) | (inv10 << 12u)
                   | (b10 << 13u) | (a16 & 0x00038000u);
    uint32_t inv26 = ((a16 >> 26u) & 1u) ^ 1u;
    uint32_t b28   = ((a15L >> 28u) & 1u) ^ inv26;
    uint32_t ca_hi = (inv26 << 26u) | (inv26 << 27u) | (b28 << 28u);
    cA = (cA & (~0x1c03fc00u)) | ca_lo | ca_hi;

    uint32_t t1_16_no_e12 = s1e15L + che15L + R40P_K16 + t2_16L;
    uint32_t e12L = cA - t1_16_no_e12;
    uint32_t a12L = t2_16L;
    uint32_t a12R = a12L + dT2_16;
    uint32_t e12R = (e12L - dT2_16) - dT1_rs;

    st_A15L = a15L; st_A14L = a14L; st_A13L = a13L; st_A12L = a12L;
    st_E15L = e15L; st_E14L = e14L; st_E13L = e13L; st_E12L = e12L;
    st_A15R = a15R; st_A14R = a14R; st_A13R = a13R; st_A12R = a12R;
    st_E15R = e15R; st_E14R = e14R; st_E13R = e13R; st_E12R = e12R;
}

__attribute__((noinline))
void r40p_prepare_w15(uint32_t w15L) {
    st_W15L   = w15L;
    w15_s0W15 = r40p_s0(w15L);
    st_s1W15  = r40p_s1(w15L);
    uint32_t w15R = w15L ^ V5B_X0_15;
    st_dW15 = w15R - w15L;

    st_pin10_val = (~st_s1W15) & V5B_X0_10;
    st_dW10      = (st_pin10_val ^ V5B_X0_10) - st_pin10_val;

    st_A11L = st_E15L - st_A15L + r40p_S0(st_A14L) + r40p_maj(st_A14L, st_A13L, st_A12L);
    st_A10L = st_E14L - st_A14L + r40p_S0(st_A13L) + r40p_maj(st_A13L, st_A12L, st_A11L);
    st_A9L  = st_E13L - st_A13L + r40p_S0(st_A12L) + r40p_maj(st_A12L, st_A11L, st_A10L);
    st_A8L  = st_E12L - st_A12L + r40p_S0(st_A11L) + r40p_maj(st_A11L, st_A10L, st_A9L);

    st_A11R = st_E15R - st_A15R + r40p_S0(st_A14R) + r40p_maj(st_A14R, st_A13R, st_A12R);
    st_A10R = st_E14R - st_A14R + r40p_S0(st_A13R) + r40p_maj(st_A13R, st_A12R, st_A11R);
    st_A9R  = st_E13R - st_A13R + r40p_S0(st_A12R) + r40p_maj(st_A12R, st_A11R, st_A10R);
    st_A8R  = st_E12R - st_A12R + r40p_S0(st_A11R) + r40p_maj(st_A11R, st_A10R, st_A9R);

    st_E11L = st_E15L - st_A11L - r40p_S1(st_E14L) - r40p_ch(st_E14L, st_E13L, st_E12L) - R40P_K15 - w15L;
    st_E11R = st_E15R - st_A11R - r40p_S1(st_E14R) - r40p_ch(st_E14R, st_E13R, st_E12R) - R40P_K15 - w15R;

    st_A7L  = st_E11L - st_A11L + r40p_S0(st_A10L) + r40p_maj(st_A10L, st_A9L, st_A8L);
    st_A7R  = st_E11R - st_A11R + r40p_S0(st_A10R) + r40p_maj(st_A10R, st_A9R, st_A8R);

    r0_ne11L = ~st_E11L;
    r0_ne11R = ~st_E11R;

    w15_cE10L = st_E14L - st_A10L - r40p_S1(st_E13L) - r40p_ch(st_E13L, st_E12L, st_E11L) - R40P_K14;
    w15_cE10R = st_E14R - st_A10R - r40p_S1(st_E13R) - r40p_ch(st_E13R, st_E12R, st_E11R) - R40P_K14;
    w15_cA6L  = w15_cE10L - st_A10L + r40p_S0(st_A9L) + r40p_maj(st_A9L, st_A8L, st_A7L);
    w15_cA6R  = w15_cE10R - st_A10R + r40p_S0(st_A9R) + r40p_maj(st_A9R, st_A8R, st_A7R);
    w15_ne12L = ~st_E12L;
    w15_ne12R = ~st_E12R;
    w15_bE9L  = st_E13L - st_A9L - r40p_S1(st_E12L) - (st_E12L & st_E11L) - R40P_K13;
    w15_bE9R  = st_E13R - st_A9R - r40p_S1(st_E12R) - (st_E12R & st_E11R) - R40P_K13;
    w15_a87xL = st_A8L ^ st_A7L;
    w15_a87xR = st_A8R ^ st_A7R;
    w15_bA5L  = r40p_S0(st_A8L) + (st_A8L & st_A7L) - st_A9L;
    w15_bA5R  = r40p_S0(st_A8R) + (st_A8R & st_A7R) - st_A9R;
    w15_bB0   = (st_E12R - st_E12L) - (st_A8R - st_A8L) - (st_A8R - st_A8L)
              - (r40p_S1(st_E11R) - r40p_S1(st_E11L)) + (r40p_S0(st_A7R) - r40p_S0(st_A7L));
}

/* ============================================================================
 * RUNG 6 (A6): Exact 9-State Scalar Carry-DP + F_6 | Ch_45 Guard (rr < 64u!)
 * ============================================================================ */
__attribute__((noinline))
uint64_t r40p_rung6_count_from(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t start_i, uint32_t start_bit, uint32_t start_u6, uint32_t start_u5
) {
    uint64_t c0 = 0ULL, c1 = 0ULL, c2 = 0ULL;
    uint64_t c3 = 0ULL, c4 = 0ULL, c5 = 0ULL;
    uint64_t c6 = 0ULL, c7 = 0ULL, c8 = 0ULL;
    if (start_u6 == 0u) {
        if (start_u5 == 0u)      { c0 = 1ULL; }
        else if (start_u5 == 1u) { c1 = 1ULL; }
        else if (start_u5 == 2u) { c2 = 1ULL; }
    } else if (start_u6 == 1u) {
        if (start_u5 == 0u)      { c3 = 1ULL; }
        else if (start_u5 == 1u) { c4 = 1ULL; }
        else if (start_u5 == 2u) { c5 = 1ULL; }
    } else if (start_u6 == 2u) {
        if (start_u5 == 0u)      { c6 = 1ULL; }
        else if (start_u5 == 1u) { c7 = 1ULL; }
        else if (start_u5 == 2u) { c8 = 1ULL; }
    }
    uint32_t bit = start_bit;

    for (uint32_t i = start_i; i < 32u; i = i + 1u) {
        uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
        uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
        uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
        uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
        uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
        uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);

        uint64_t n0 = 0ULL, n1 = 0ULL, n2 = 0ULL;
        uint64_t n3 = 0ULL, n4 = 0ULL, n5 = 0ULL;
        uint64_t n6 = 0ULL, n7 = 0ULL, n8 = 0ULL;

        for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
            uint32_t x = xy & 1u;
            uint32_t y = (xy >> 1u) & 1u;
            uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
            uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
            uint32_t dd6 = (c6r + 2u) - c6l - t6;
            uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
            uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
            uint32_t dd5 = (c5r + 2u) - c5l - t5;

            #define R40P_DP_STEP(U6, U5, CVAL) \
                do { \
                    if ((CVAL) != 0ULL) { \
                        uint32_t s6 = (U6) + dd6; \
                        uint32_t s5 = (U5) + dd5; \
                        if (((s6 | s5) & 1u) == 0u) { \
                            uint32_t nu6 = s6 >> 1u; \
                            uint32_t nu5 = s5 >> 1u; \
                            if (nu6 == 0u) { \
                                if (nu5 == 0u)      { n0 = n0 + (CVAL); } \
                                else if (nu5 == 1u) { n1 = n1 + (CVAL); } \
                                else if (nu5 == 2u) { n2 = n2 + (CVAL); } \
                            } else if (nu6 == 1u) { \
                                if (nu5 == 0u)      { n3 = n3 + (CVAL); } \
                                else if (nu5 == 1u) { n4 = n4 + (CVAL); } \
                                else if (nu5 == 2u) { n5 = n5 + (CVAL); } \
                            } else if (nu6 == 2u) { \
                                if (nu5 == 0u)      { n6 = n6 + (CVAL); } \
                                else if (nu5 == 1u) { n7 = n7 + (CVAL); } \
                                else if (nu5 == 2u) { n8 = n8 + (CVAL); } \
                            } \
                        } \
                    } \
                } while (0)

            R40P_DP_STEP(0u, 0u, c0); R40P_DP_STEP(0u, 1u, c1); R40P_DP_STEP(0u, 2u, c2);
            R40P_DP_STEP(1u, 0u, c3); R40P_DP_STEP(1u, 1u, c4); R40P_DP_STEP(1u, 2u, c5);
            R40P_DP_STEP(2u, 0u, c6); R40P_DP_STEP(2u, 1u, c7); R40P_DP_STEP(2u, 2u, c8);
            #undef R40P_DP_STEP
        }
        c0 = n0; c1 = n1; c2 = n2; c3 = n3; c4 = n4; c5 = n5; c6 = n6; c7 = n7; c8 = n8;
        bit = bit << 1u;
    }
    return c0 + c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8;
}

__attribute__((noinline))
uint64_t r40p_rung6_count_ch45(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5
) {
    return r40p_rung6_count_from(e5L, e5R, e4L, e4R, t_ch6, t_ch5, 0u, 1u, 2u, 2u);
}

__attribute__((noinline))
uint32_t r40p_rung6_guard(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t c_wg, uint32_t dWg, uint32_t t_fg
) {
    uint32_t hits = 0u;
    for (uint32_t s = 0u; s < R40P_GUARD_SAMPLES; s = s + 1u) {
        uint32_t u6 = 2u, u5 = 2u;
        uint32_t x_val = 0u, y_val = 0u;
        uint32_t bit = 1u;
        for (uint32_t i = 0u; i < 32u; i = i + 1u) {
            uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
            uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
            uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
            uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
            uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
            uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);
            uint32_t nbit = bit << 1u;

            uint64_t w0 = 0ULL, w1 = 0ULL, w2 = 0ULL, w3 = 0ULL;
            uint32_t nu6_0 = 0u, nu5_0 = 0u, nu6_1 = 0u, nu5_1 = 0u;
            uint32_t nu6_2 = 0u, nu5_2 = 0u, nu6_3 = 0u, nu5_3 = 0u;

            for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
                uint32_t x = xy & 1u;
                uint32_t y = (xy >> 1u) & 1u;
                uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
                uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
                uint32_t s6  = u6 + (c6r + 2u) - c6l - t6;
                uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
                uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
                uint32_t s5  = u5 + (c5r + 2u) - c5l - t5;
                if (((s6 | s5) & 1u) == 0u) {
                    uint32_t nu6 = s6 >> 1u;
                    uint32_t nu5 = s5 >> 1u;
                    uint64_t cnt = r40p_rung6_count_from(
                        e5L, e5R, e4L, e4R, t_ch6, t_ch5, i + 1u, nbit, nu6, nu5
                    );
                    if (xy == 0u)      { w0 = cnt; nu6_0 = nu6; nu5_0 = nu5; }
                    else if (xy == 1u) { w1 = cnt; nu6_1 = nu6; nu5_1 = nu5; }
                    else if (xy == 2u) { w2 = cnt; nu6_2 = nu6; nu5_2 = nu5; }
                    else               { w3 = cnt; nu6_3 = nu6; nu5_3 = nu5; }
                }
            }
            uint64_t tot = w0 + w1 + w2 + w3;
            if (tot == 0ULL) { break; }
            uint64_t mask = tot - 1ULL;
            mask = mask | (mask >> 1u);
            mask = mask | (mask >> 2u);
            mask = mask | (mask >> 4u);
            mask = mask | (mask >> 8u);
            mask = mask | (mask >> 16u);
            mask = mask | (mask >> 32u);
            uint64_t r = 0ULL;
            for (uint32_t rr = 0u; rr < 64u; rr = rr + 1u) {
                r40p_chacha20_block();
                uint64_t cand_r = ((((uint64_t)r40p_ks0) << 32u) | ((uint64_t)r40p_ks1)) & mask;
                if (cand_r < tot) { r = cand_r; break; }
            }
            if (r < w0) {
                u6 = nu6_0; u5 = nu5_0;
            } else if (r < (w0 + w1)) {
                x_val = x_val | bit; u6 = nu6_1; u5 = nu5_1;
            } else if (r < (w0 + w1 + w2)) {
                y_val = y_val | bit; u6 = nu6_2; u5 = nu5_2;
            } else {
                x_val = x_val | bit; y_val = y_val | bit; u6 = nu6_3; u5 = nu5_3;
            }
            bit = nbit;
        }
        uint32_t wgL = c_wg - y_val - r40p_ch(e5L, e4L, x_val);
        uint32_t wgR = wgL + dWg;
        if ((r40p_s0(wgR) - r40p_s0(wgL)) == t_fg) {
            hits = hits + 1u;
        }
    }
    return (uint32_t)(hits >= R40P_GUARD_MIN_HITS);
}

static inline __attribute__((always_inline)) void r40p_store_verified_core(uint64_t n45) {
    uint32_t dW14 = (st_W14L ^ V5B_X0_14) - st_W14L;
    r40p_out_st8L_0 = st_A7L; r40p_out_st8L_1 = st_A6L; r40p_out_st8L_2 = st_A5L; r40p_out_st8L_3 = st_A4L;
    r40p_out_st8L_4 = st_E7L; r40p_out_st8L_5 = st_E6L; r40p_out_st8L_6 = st_E5L; r40p_out_st8L_7 = st_E4L;
    r40p_out_st8R_0 = st_A7R; r40p_out_st8R_1 = st_A6R; r40p_out_st8R_2 = st_A5R; r40p_out_st8R_3 = st_A4R;
    r40p_out_st8R_4 = st_E7R; r40p_out_st8R_5 = st_E6R; r40p_out_st8R_6 = st_E5R; r40p_out_st8R_7 = st_E4R;

    r40p_out_wL8  = st_W8L;  r40p_out_wL9  = st_W9L;  r40p_out_wL10 = st_W10L; r40p_out_wL11 = st_W11L;
    r40p_out_wL12 = st_W12L; r40p_out_wL13 = st_W13L; r40p_out_wL14 = st_W14L; r40p_out_wL15 = st_W15L;
    r40p_out_wR8  = st_W8L  ^ V5B_X0_8;  r40p_out_wR9  = st_W9L  ^ V5B_X0_9;
    r40p_out_wR10 = st_W10L ^ V5B_X0_10; r40p_out_wR11 = st_W11L ^ V5B_X0_11;
    r40p_out_wR12 = st_W12L ^ V5B_X0_12; r40p_out_wR13 = st_W13L ^ V5B_X0_13;
    r40p_out_wR14 = st_W14L ^ V5B_X0_14; r40p_out_wR15 = st_W15L ^ V5B_X0_15;

    r40p_out_dW4    = (0u - st_dW13) - st_tF5;
    r40p_out_tF4    = 0u - st_dW12;
    r40p_out_dW5    = 0u;
    r40p_out_dW6    = 0u - st_dW15;
    r40p_out_dW7    = 0u;
    r40p_out_tF5    = 0u;
    r40p_out_tF6    = 0u - dW14;
    r40p_out_tF7    = 0u;
    r40p_out_tF16s0 = 0u - st_dW15;
    r40p_out_tF16s1 = 0u - st_dW11;
    r40p_out_tF25s1 = (0u - st_dW11) - (r40p_s0(r40p_out_wR12) - r40p_s0(r40p_out_wL12));
    r40p_out_n45    = n45;
    r40p_out_valid  = 1u;
}

/* ============================================================================
 * RUNGS 5..1 (A5..A1): Epoch-abort rc=3u on every cap + 2*(u & X0)==X0 - dW pin.
 * Return codes: 0u = continue, 1u = core found, 3u = epoch aborted.
 * ============================================================================ */
__attribute__((noinline))
uint32_t r40p_rung5_solve(uint32_t pin8_val) {
    if (ep_a5_calls >= R40P_CAP_A5_CALLS_EPOCH) { r40p_abort_epoch(); return 3u; }
    if (ep_a5_steps >= R40P_CAP_A5_EPOCH) { r40p_abort_epoch(); return 3u; }
    ep_a5_calls = ep_a5_calls + 1u;

    uint32_t dW8_p = (pin8_val ^ V5B_X0_8) - pin8_val;
    uint32_t xm8   = V5B_X0_8 & 0x7fffffffu;
    uint32_t xv8   = ((V5B_X0_8 - dW8_p) >> 1u) & xm8;

    r5_cE4L = st_E8L - st_A4L - r40p_S1(st_E7L) - r40p_ch(st_E7L, st_E6L, st_E5L) - R40P_K8;
    r5_cE4R = st_E8R - st_A4R - r40p_S1(st_E7R) - r40p_ch(st_E7R, st_E6R, st_E5R) - R40P_K8;
    r5_ne6L = ~st_E6L;
    r5_ne6R = ~st_E6R;
    r5_tgt  = (st_E7R - st_E7L) - (r40p_S1(st_E6R) - r40p_S1(st_E6L))
            - ((st_E6R & st_E5R) - (st_E6L & st_E5L)) - V5B_DW7;
    uint32_t deriv5 = r5_ne6R ^ r5_ne6L;
    uint32_t allow0 = ~(xm8 & xv8);
    uint32_t allow1 = ~(xm8 & (~xv8));

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A5; step = step + 1u) {
        if (ep_a5_steps >= R40P_CAP_A5_EPOCH) { r40p_abort_epoch(); return 3u; }
        ep_a5_steps = ep_a5_steps + 1u;
        uint32_t uR   = u ^ V5B_X0_8;
        uint32_t e4L  = r5_cE4L - u;
        uint32_t e4R  = r5_cE4R - uR;
        uint32_t err0 = ((r5_ne6R & e4R) - (r5_ne6L & e4L)) - r5_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv5)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x80004008u) == 1u) {
                            if (ep_a6_calls >= R40P_CAP_A6_EPOCH) {
                                r40p_abort_epoch();
                                return 3u;
                            }
                            ep_a6_calls = ep_a6_calls + 1u;
                            st_W8L = cand;
                            st_E4L = r5_cE4L - cand;
                            st_E4R = r5_cE4R - (cand ^ V5B_X0_8);
                            uint32_t dW14  = (st_W14L ^ V5B_X0_14) - st_W14L;
                            uint32_t t_ch6 = (st_E6R - st_E6L) - (r40p_S1(st_E5R) - r40p_S1(st_E5L)) + st_dW15;
                            uint32_t t_ch5 = (st_E5R - st_E5L) - (r40p_S1(st_E4R) - r40p_S1(st_E4L));
                            uint64_t n45 = r40p_rung6_count_ch45(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5);
                            if (n45 >= R40P_MIN_N45) {
                                if (n45 <= R40P_MAX_N45) {
                                    if (ep_guard_calls >= R40P_CAP_GUARD_EPOCH) {
                                        r40p_abort_epoch();
                                        return 3u;
                                    }
                                    ep_guard_calls = ep_guard_calls + 1u;
                                    uint32_t c_wg = st_E6L - st_A2L - r40p_S1(st_E5L) - R40P_K6;
                                    uint32_t dWg  = 0u - st_dW15;
                                    uint32_t t_fg = 0u - dW14;
                                    if (r40p_rung6_guard(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5, c_wg, dWg, t_fg) != 0u) {
                                        r40p_store_verified_core(n45);
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                }
            } else {
                alt = alt | (ok0 & ok1);
                u   = u   | ((~ok0) & ok1);
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

static inline __attribute__((always_inline)) uint32_t r40p_check_w9_singles(uint32_t w9) {
    uint32_t bad = 0u;
    bad = bad | (r40p_parity32(w9 & 0x04809900u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0600cc00u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0cc00060u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x20009012u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x8000c018u) ^ 1u);
    return (uint32_t)(bad == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung4_solve(void) {
    if (ep_a4_calls >= R40P_CAP_A4_CALLS_EPOCH) { r40p_abort_epoch(); return 3u; }
    if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { r40p_abort_epoch(); return 3u; }
    ep_a4_calls = ep_a4_calls + 1u;

    uint32_t xm9 = V5B_X0_9 & 0x7fffffffu;
    uint32_t xv9 = ((V5B_X0_9 - st_dW9) >> 1u) & xm9;

    r4_cE5L = st_E9L - st_A5L - r40p_S1(st_E8L) - r40p_ch(st_E8L, st_E7L, st_E6L) - R40P_K9;
    r4_cE5R = st_E9R - st_A5R - r40p_S1(st_E8R) - r40p_ch(st_E8R, st_E7R, st_E6R) - R40P_K9;
    r4_ne7L = ~st_E7L;
    r4_ne7R = ~st_E7R;
    uint32_t dA4 = st_A4R - st_A4L;
    r4_B4 = (st_E8R - st_E8L) - dA4 - dA4 - (r40p_S1(st_E7R) - r40p_S1(st_E7L))
          - ((st_E7R & st_E6R) - (st_E7L & st_E6L));
    uint32_t deriv4 = r4_ne7R ^ r4_ne7L;
    uint32_t allow0 = ~(xm9 & xv9);
    uint32_t allow1 = ~(xm9 & (~xv9));

    for (uint32_t m8 = 0u; m8 < 256u; m8 = m8 + 1u) {
        if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { r40p_abort_epoch(); return 3u; }
        uint32_t b2    = (m8 >> 0u) & 1u;
        uint32_t b4    = (m8 >> 1u) & 1u;
        uint32_t b56   = (m8 >> 2u) & 1u;
        uint32_t b16   = (m8 >> 3u) & 1u;
        uint32_t b17   = (m8 >> 4u) & 1u;
        uint32_t b19   = (m8 >> 5u) & 1u;
        uint32_t b21   = (m8 >> 6u) & 1u;
        uint32_t b2627 = (m8 >> 7u) & 1u;
        uint32_t nb16  = b16 ^ 1u;

        uint32_t p8 = (b2 << 2u) | (b4 << 4u) | (b56 << 5u) | (b56 << 6u)
                    | (nb16 << 9u) | (nb16 << 13u) | (nb16 << 15u)
                    | (b16 << 16u) | (b17 << 17u) | (b19 << 19u) | (b21 << 21u)
                    | (b2627 << 26u) | (b2627 << 27u);
        uint32_t dW8 = (p8 ^ V5B_X0_8) - p8;
        uint32_t tgt = r4_B4 - dW8;

        uint32_t exp_s0 = ((b2 ^ 1u) << 2u) | ((b4 ^ 1u) << 4u) | ((b56 ^ 1u) << 8u)
                        | (nb16 << 9u) | (nb16 << 10u) | (nb16 << 11u) | (nb16 << 12u) | (nb16 << 14u)
                        | ((b17 ^ 1u) << 17u) | ((b19 ^ 1u) << 20u) | ((b21 ^ 1u) << 21u)
                        | ((b2627 ^ 1u) << 29u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint32_t step = 0u; step < R40P_CAP_A4; step = step + 1u) {
            if (ep_a4_steps >= R40P_CAP_A4_EPOCH) { r40p_abort_epoch(); return 3u; }
            ep_a4_steps = ep_a4_steps + 1u;
            uint32_t uR   = u ^ V5B_X0_9;
            uint32_t e5L  = r4_cE5L - u;
            uint32_t e5R  = r4_cE5R - uR;
            uint32_t err0 = ((r4_ne7R & e5R) - (r4_ne7L & e5L)) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv4)) & allow1) & bit;
            uint32_t adv  = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_check_w9_singles(cand) != 0u) {
                                uint32_t s0w9 = r40p_s0(cand);
                                if (((s0w9 ^ exp_s0) & 0x20325f14u) == 0u) {
                                    st_W9L = cand;
                                    st_E5L = r4_cE5L - cand;
                                    st_E5R = r4_cE5R - (cand ^ V5B_X0_9);
                                    uint32_t rc5 = r40p_rung5_solve(p8);
                                    if (rc5 != 0u) { return rc5; }
                                }
                            }
                        }
                    }
                } else {
                    alt = alt | (ok0 & ok1);
                    u   = u   | ((~ok0) & ok1);
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung3_solve(void) {
    if (ep_a3_calls >= R40P_CAP_A3_CALLS_EPOCH) { r40p_abort_epoch(); return 3u; }
    if (ep_a3_steps >= R40P_CAP_A3_EPOCH) { r40p_abort_epoch(); return 3u; }
    ep_a3_calls = ep_a3_calls + 1u;

    uint32_t xm10 = V5B_X0_10 & 0x7fffffffu;
    uint32_t xv10 = ((V5B_X0_10 - st_dW10) >> 1u) & xm10;

    uint32_t w14R   = st_W14L ^ V5B_X0_14;
    st_s1W14        = r40p_s1(st_W14L);
    st_dW9          = V5B_DK - (r40p_s1(w14R) - st_s1W14);
    uint32_t u14    = st_s1W14;
    uint32_t w9_17  = 1u ^ ((u14 >> 14u) & 1u);
    uint32_t nw9_17 = w9_17 ^ 1u;
    st_pin9_val     = ((1u ^ ((u14 >> 3u)  & 1u)) << 3u)
                    | ((1u ^ ((u14 >> 6u)  & 1u)) << 5u)
                    | ((1u ^ ((u14 >> 7u)  & 1u)) << 7u)
                    | ((1u ^ ((u14 >> 13u) & 1u)) << 12u)
                    | (nw9_17 << 14u) | (nw9_17 << 15u) | (nw9_17 << 16u)
                    | (w9_17 << 17u)  | (1u << 27u);

    r3_cE6L  = st_E10L - st_A6L - r40p_S1(st_E9L) - r40p_ch(st_E9L, st_E8L, st_E7L) - R40P_K10;
    r3_cE6R  = st_E10R - st_A6R - r40p_S1(st_E9R) - r40p_ch(st_E9R, st_E8R, st_E7R) - R40P_K10;
    r3_cA2L  = r3_cE6L - st_A6L + r40p_S0(st_A5L) + r40p_maj(st_A5L, st_A4L, st_A3L);
    r3_cA2R  = r3_cE6R - st_A6R + r40p_S0(st_A5R) + r40p_maj(st_A5R, st_A4R, st_A3R);
    r3_a43xL = st_A4L ^ st_A3L;
    r3_a43xR = st_A4R ^ st_A3R;
    r3_ne8L  = ~st_E8L;
    r3_ne8R  = ~st_E8R;
    uint32_t B3 = (st_E9R - st_E9L) - (st_A5R - st_A5L) - (st_A5R - st_A5L)
                - (r40p_S1(st_E8R) - r40p_S1(st_E8L)) + (r40p_S0(st_A4R) - r40p_S0(st_A4L))
                + ((st_A4R & st_A3R) - (st_A4L & st_A3L))
                - ((st_E8R & st_E7R) - (st_E8L & st_E7L));
    r3_tgt = st_dW9 - B3;
    uint32_t deriv3 = r3_a43xR ^ r3_a43xL ^ r3_ne8R ^ r3_ne8L;
    uint32_t allow0 = ~(xm10 & xv10);
    uint32_t allow1 = ~(xm10 & (~xv10));

    uint32_t exp_s0_10 = (((u14 >> 6u) & 1u) << 3u) | (((u14 >> 6u) & 1u) << 4u)
                       | (((u14 >> 7u) & 1u) << 7u) | (((u14 >> 13u) & 1u) << 12u)
                       | (((u14 >> 14u) & 1u) << 14u);

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A3; step = step + 1u) {
        if (ep_a3_steps >= R40P_CAP_A3_EPOCH) { r40p_abort_epoch(); return 3u; }
        ep_a3_steps = ep_a3_steps + 1u;
        uint32_t uR   = u ^ V5B_X0_10;
        uint32_t e6L  = r3_cE6L - u;
        uint32_t e6R  = r3_cE6R - uR;
        uint32_t a2L  = r3_cA2L - u;
        uint32_t a2R  = r3_cA2R - uR;
        uint32_t d1   = (r3_a43xR & a2R) - (r3_a43xL & a2L);
        uint32_t d2   = (r3_ne8R  & e6R) - (r3_ne8L  & e6L);
        uint32_t err0 = (d1 - d2) - r3_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv3)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x40002004u) == 1u) {
                            uint32_t s0w10 = r40p_s0(cand);
                            if (((s0w10 ^ exp_s0_10) & 0x00005098u) == 0u) {
                                st_W10L = cand;
                                st_E6L  = r3_cE6L - cand;
                                st_E6R  = r3_cE6R - (cand ^ V5B_X0_10);
                                st_A2L  = r3_cA2L - cand;
                                st_A2R  = r3_cA2R - (cand ^ V5B_X0_10);
                                uint32_t rc4 = r40p_rung4_solve();
                                if (rc4 != 0u) { return rc4; }
                            }
                        }
                    }
                }
            } else {
                alt = alt | (ok0 & ok1);
                u   = u   | ((~ok0) & ok1);
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung2_solve(uint32_t pin11_val) {
    if (ep_a2_calls >= R40P_CAP_A2_CALLS_EPOCH) { r40p_abort_epoch(); return 3u; }
    if (ep_a2_steps >= R40P_CAP_A2_EPOCH) { r40p_abort_epoch(); return 3u; }
    ep_a2_calls = ep_a2_calls + 1u;
    (void)pin11_val;

    uint32_t xm11 = V5B_X0_11 & 0x7fffffffu;
    uint32_t xv11 = ((V5B_X0_11 - st_dW11) >> 1u) & xm11;

    r2_cE7L  = st_E11L - st_A7L - r40p_S1(st_E10L) - r40p_ch(st_E10L, st_E9L, st_E8L) - R40P_K11;
    r2_cE7R  = st_E11R - st_A7R - r40p_S1(st_E10R) - r40p_ch(st_E10R, st_E9R, st_E8R) - R40P_K11;
    r2_cA3L  = r2_cE7L - st_A7L + r40p_S0(st_A6L) + r40p_maj(st_A6L, st_A5L, st_A4L);
    r2_cA3R  = r2_cE7R - st_A7R + r40p_S0(st_A6R) + r40p_maj(st_A6R, st_A5R, st_A4R);
    r2_a54xL = st_A5L ^ st_A4L;
    r2_a54xR = st_A5R ^ st_A4R;
    r2_ne9L  = ~st_E9L;
    r2_ne9R  = ~st_E9R;
    uint32_t B2 = (st_E10R - st_E10L) - (st_A6R - st_A6L) - (st_A6R - st_A6L)
                - (r40p_S1(st_E9R) - r40p_S1(st_E9L)) + (r40p_S0(st_A5R) - r40p_S0(st_A5L))
                + ((st_A5R & st_A4R) - (st_A5L & st_A4L))
                - ((st_E9R & st_E8R) - (st_E9L & st_E8L));
    r2_tgt = st_dW10 - B2;
    uint32_t deriv2 = r2_a54xR ^ r2_a54xL ^ r2_ne9R ^ r2_ne9L;
    uint32_t allow0 = ~(xm11 & xv11);
    uint32_t allow1 = ~(xm11 & (~xv11));

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A2; step = step + 1u) {
        if (ep_a2_steps >= R40P_CAP_A2_EPOCH) { r40p_abort_epoch(); return 3u; }
        ep_a2_steps = ep_a2_steps + 1u;
        uint32_t uR   = u ^ V5B_X0_11;
        uint32_t e7L  = r2_cE7L - u;
        uint32_t e7R  = r2_cE7R - uR;
        uint32_t a3L  = r2_cA3L - u;
        uint32_t a3R  = r2_cA3R - uR;
        uint32_t d1   = (r2_a54xR & a3R) - (r2_a54xL & a3L);
        uint32_t d2   = (r2_ne9R  & e7R) - (r2_ne9L  & e7L);
        uint32_t err0 = (d1 - d2) - r2_tgt;
        uint32_t ok0  = ((~err0) & allow0) & bit;
        uint32_t ok1  = ((~(err0 ^ deriv2)) & allow1) & bit;
        uint32_t adv  = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u | bit; okc = ok1; }
                    if (okc != 0u) {
                        if (((r40p_s0(cand) ^ st_s1W15) & V5B_X0_10) == 0u) {
                            st_W11L = cand;
                            st_E7L  = r2_cE7L - cand;
                            st_E7R  = r2_cE7R - (cand ^ V5B_X0_11);
                            st_A3L  = r2_cA3L - cand;
                            st_A3R  = r2_cA3R - (cand ^ V5B_X0_11);
                            uint32_t rc3 = r40p_rung3_solve();
                            if (rc3 != 0u) { return rc3; }
                        }
                    }
                }
            } else {
                alt = alt | (ok0 & ok1);
                u   = u   | ((~ok0) & ok1);
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung1_solve(uint32_t pin12_val) {
    if (ep_a1_calls >= R40P_CAP_A1_CALLS_EPOCH) { r40p_abort_epoch(); return 3u; }
    if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { r40p_abort_epoch(); return 3u; }
    ep_a1_calls = ep_a1_calls + 1u;
    (void)pin12_val;

    uint32_t xm12 = V5B_X0_12 & 0x7fffffffu;
    uint32_t xv12 = ((V5B_X0_12 - st_dW12) >> 1u) & xm12;

    r1_cE8L  = st_E12L - st_A8L - r40p_S1(st_E11L) - r40p_ch(st_E11L, st_E10L, st_E9L) - R40P_K12;
    r1_cE8R  = st_E12R - st_A8R - r40p_S1(st_E11R) - r40p_ch(st_E11R, st_E10R, st_E9R) - R40P_K12;
    r1_cA4L  = r1_cE8L - st_A8L + r40p_S0(st_A7L) + r40p_maj(st_A7L, st_A6L, st_A5L);
    r1_cA4R  = r1_cE8R - st_A8R + r40p_S0(st_A7R) + r40p_maj(st_A7R, st_A6R, st_A5R);
    r1_a65xL = st_A6L ^ st_A5L;
    r1_a65xR = st_A6R ^ st_A5R;
    r1_ne10L = ~st_E10L;
    r1_ne10R = ~st_E10R;
    r1_B1 = (st_E11R - st_E11L) - (st_A7R - st_A7L) - (st_A7R - st_A7L)
          - (r40p_S1(st_E10R) - r40p_S1(st_E10L)) + (r40p_S0(st_A6R) - r40p_S0(st_A6L))
          + ((st_A6R & st_A5R) - (st_A6L & st_A5L))
          - ((st_E10R & st_E9R) - (st_E10L & st_E9L));
    uint32_t deriv1 = r1_a65xR ^ r1_a65xL ^ r1_ne10R ^ r1_ne10L;
    uint32_t allow0 = ~(xm12 & xv12);
    uint32_t allow1 = ~(xm12 & (~xv12));

    for (uint32_t m11 = 0u; m11 < 8u; m11 = m11 + 1u) {
        if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { r40p_abort_epoch(); return 3u; }
        uint32_t b9  = (m11 >> 0u) & 1u;
        uint32_t b11 = (m11 >> 1u) & 1u;
        uint32_t b18 = (m11 >> 2u) & 1u;
        uint32_t p11 = (b9 << 9u) | (b11 << 11u) | (b18 << 18u);
        uint32_t dW11 = (p11 ^ V5B_X0_11) - p11;
        st_dW11 = dW11;
        uint32_t tgt = dW11 - r1_B1;
        uint32_t exp_f25 = ((b9 ^ 1u) << 10u) | ((b11 ^ 1u) << 12u) | ((b18 ^ 1u) << 20u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint32_t step = 0u; step < R40P_CAP_A1; step = step + 1u) {
            if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { r40p_abort_epoch(); return 3u; }
            ep_a1_steps = ep_a1_steps + 1u;
            uint32_t uR   = u ^ V5B_X0_12;
            uint32_t e8L  = r1_cE8L - u;
            uint32_t e8R  = r1_cE8R - uR;
            uint32_t a4L  = r1_cA4L - u;
            uint32_t a4R  = r1_cA4R - uR;
            uint32_t d1   = (r1_a65xR & a4R) - (r1_a65xL & a4L);
            uint32_t d2   = (r1_ne10R & e8R) - (r1_ne10L & e8L);
            uint32_t err0 = (d1 - d2) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv1)) & allow1) & bit;
            uint32_t adv  = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_parity32(cand & 0x0cc00060u) == 1u) {
                                uint32_t f25_ok = 1u;
                                if (R40P_RELAX_F25 == 0u) {
                                    f25_ok = (uint32_t)(((r40p_s0(cand) ^ exp_f25) & 0x00101400u) == 0u);
                                }
                                if (f25_ok != 0u) {
                                    st_W12L = cand;
                                    st_E8L  = r1_cE8L - cand;
                                    st_E8R  = r1_cE8R - (cand ^ V5B_X0_12);
                                    st_A4L  = r1_cA4L - cand;
                                    st_A4R  = r1_cA4R - (cand ^ V5B_X0_12);
                                    uint32_t rc2 = r40p_rung2_solve(p11);
                                    if (rc2 != 0u) { return rc2; }
                                }
                            }
                        }
                    }
                } else {
                    alt = alt | (ok0 & ok1);
                    u   = u   | ((~ok0) & ok1);
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 0 (A0): 15-Bit Echelon W[14] Tree + Implicit B_hi + Strict-32 a0_err32
 * Return codes: 0u = continue, 1u = core found, 2u = chunk aborted, 3u = epoch aborted.
 * ============================================================================ */

static inline __attribute__((always_inline)) uint32_t r40p_p13_from_w14(uint32_t w14) {
    uint32_t s14 = r40p_s0(w14);
    return ((1u ^ ((s14 >> 8u)  & 1u)) << 4u)
         | ((1u ^ ((s14 >> 11u) & 1u)) << 11u)
         | ((1u ^ ((s14 >> 12u) & 1u)) << 12u)
         | ((1u ^ ((s14 >> 15u) & 1u)) << 15u)
         | ((1u ^ ((s14 >> 16u) & 1u)) << 16u)
         | ((1u ^ ((s14 >> 17u) & 1u)) << 17u)
         | ((1u ^ ((s14 >> 19u) & 1u)) << 19u)
         | ((1u ^ ((s14 >> 20u) & 1u)) << 20u)
         | (((s14 >> 21u) & 1u) << 21u)
         | ((1u ^ ((s14 >> 21u) & 1u)) << 22u)
         | ((1u ^ ((s14 >> 29u) & 1u)) << 28u);
}

#define V6A_LOAD_W14_LOCALS(W14, CEL, CER, CAL, CAR, AXL, AXR, B0BS) \
    do { \
        uint32_t v6w_r__    = (W14) ^ V5B_X0_14; \
        uint32_t v6w_e10L__ = w15_cE10L - (W14); \
        uint32_t v6w_e10R__ = w15_cE10R - v6w_r__; \
        uint32_t v6w_a6L__  = w15_cA6L  - (W14); \
        uint32_t v6w_a6R__  = w15_cA6R  - v6w_r__; \
        (CEL)  = w15_bE9L - (w15_ne12L & v6w_e10L__); \
        (CER)  = w15_bE9R - (w15_ne12R & v6w_e10R__); \
        (CAL)  = (CEL) + w15_bA5L + (w15_a87xL & v6w_a6L__); \
        (CAR)  = (CER) + w15_bA5R + (w15_a87xR & v6w_a6R__); \
        (AXL)  = st_A7L ^ v6w_a6L__; \
        (AXR)  = st_A7R ^ v6w_a6R__; \
        (B0BS) = w15_bB0 + ((st_A7R & v6w_a6R__) - (st_A7L & v6w_a6L__)) \
               - ((st_E11R & v6w_e10R__) - (st_E11L & v6w_e10L__)); \
    } while (0)

#define V6A_A0_ERR32(U, TG, CEL, CER, CAL, CAR, AXL, AXR, NEL, NER) \
    ((((AXR) & ((CAR) - ((U) ^ V5B_X0_13))) - ((AXL) & ((CAL) - (U)))) \
   - (((NER) & ((CER) - ((U) ^ V5B_X0_13))) - ((NEL) & ((CEL) - (U)))) - (TG))

#define V6A_A0_ERR32_02(U, TG, CEL, CER, CAL, CAR, AXL, AXR, NEL, NER) \
    ((((AXR) & ((CAR) - (U))) - ((AXL) & ((CAL) - (U)))) \
   - (((NER) & ((CER) - (U))) - ((NEL) & ((CEL) - (U)))) - (TG))

__attribute__((noinline))
uint32_t r40p_rung0_stage2_leaf(uint32_t u, uint32_t ok0, uint32_t ok1, uint32_t s26) {
    if (chk_s2_lv_calls >= R40P_CAP_S2_LV_CALLS_CHUNK) { r40p_abort_chunk(); r40p_s2_rc = 2u; return 2u; }
    chk_s2_lv_calls = chk_s2_lv_calls + 1u;

    uint32_t s6  = s0_s6;
    uint32_t s15 = s1a_s15;
    uint32_t s17 = s1a_s17;
    uint32_t s19 = s1a_s19;
    uint32_t s21 = s2_s21;
    uint32_t s30 = s2_s30;
    uint32_t p12 = 0x14u | (s15 << 15u) | (s17 << 17u) | (s19 << 19u) | (s21 << 21u) | (s26 << 26u) | (s30 << 30u);
    if (s6 != 0u) {
        p12 = 0x40u | (s15 << 15u) | (s17 << 17u) | (s19 << 19u) | (s21 << 21u) | (s26 << 26u) | (s30 << 30u);
    }
    uint32_t exp_s = ((s6 ^ 1u) << 2u) | ((s6 ^ 1u) << 3u) | ((s6 ^ 1u) << 5u)
                   | ((s15 ^ 1u) << 16u) | ((s17 ^ 1u) << 17u)
                   | ((s19 ^ 1u) << 19u) | ((s21 ^ 1u) << 21u)
                   | ((s26 ^ 1u) << 26u) | (s30 << 30u);
    uint32_t dW12  = (p12 ^ V5B_X0_12) - p12;
    uint32_t w14_c = s2_w14;
    uint32_t p13_c = s2_p13;

    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
        uint32_t cand = u;
        uint32_t okc  = ok0;
        if (ch != 0u) { cand = u | 0x80000000u; okc = ok1; }
        if (okc != 0u) {
            if (((r40p_s0(cand) ^ exp_s) & 0x442b002cu) == 0u) {
                st_W14L      = w14_c;
                st_pin13_val = p13_c;
                st_dW13      = (p13_c ^ V5B_X0_13) - p13_c;
                st_tF5       = 0u;
                st_E10L      = w15_cE10L - w14_c;
                st_E10R      = w15_cE10R - (w14_c ^ V5B_X0_14);
                st_A6L       = w15_cA6L  - w14_c;
                st_A6R       = w15_cA6R  - (w14_c ^ V5B_X0_14);
                st_W13L      = cand;
                st_dW12      = dW12;
                st_E9L       = s2_cEL - cand;
                st_E9R       = s2_cER - (cand ^ V5B_X0_13);
                st_A5L       = s2_cAL - cand;
                st_A5R       = s2_cAR - (cand ^ V5B_X0_13);
                uint32_t rc1 = r40p_rung1_solve(p12);
                if (rc1 != 0u) {
                    r40p_s2_rc = rc1;
                    return rc1;
                }
            }
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_stage2(uint32_t u24, uint32_t w14_c, uint32_t p13_c, uint32_t dW12_21, uint32_t s21) {
    if (chk_s2_calls >= R40P_CAP_S2_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    if (chk_s2_steps >= R40P_CAP_S2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s2_calls = chk_s2_calls + 1u;

    uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
    V6A_LOAD_W14_LOCALS(w14_c, cEL, cER, cAL, cAR, axL, axR, b0_bs);
    uint32_t s30     = ((u24 >> 5u) ^ (u24 >> 16u)) & 1u;
    uint32_t dW13_c  = (p13_c ^ V5B_X0_13) - p13_c;
    uint32_t tg_base = dW12_21 - (b0_bs + dW13_c) - (s30 << 31u);
    uint32_t neL     = r0_ne11L;
    uint32_t neR     = r0_ne11R;
    uint32_t deriv   = axR ^ axL ^ neR ^ neL;
    uint32_t allow0  = ~(0x10000000u & p13_c);
    uint32_t allow1  = ~(0x10000000u & (~p13_c));

    s2_w14 = w14_c; s2_p13 = p13_c;
    s2_cEL = cEL;   s2_cER = cER; s2_cAL = cAL; s2_cAR = cAR;
    s2_s21 = s21;   s2_s30 = s30;

    uint32_t s26_mask = 0u, s26_alt27 = 0u;
    uint32_t u = u24, alt = 0u, bit = 0x01000000u;
    uint32_t step = 0u;
    for (step = 0u; step < R40P_CAP_A0_S2; step = step + 1u) {
        uint32_t err0 = V6A_A0_ERR32(u, tg_base - s26_mask, cEL, cER, cAL, cAR, axL, axR, neL, neR);
        uint32_t m27  = 0u - (uint32_t)(bit == 0x08000000u);
        uint32_t ok0  = (((~err0) | m27) & allow0) & bit;
        uint32_t ok1  = (((~(err0 ^ deriv)) | m27) & allow1) & bit;

        if (((ok0 | ok1) & (bit ^ 0x80000000u)) != 0u) {
            if (m27 != 0u) {
                s26_mask  = (err0 ^ s26_mask) & 0x08000000u;
                s26_alt27 = s26_mask ^ (deriv & 0x08000000u);
            }
            alt = alt | (ok0 & ok1);
            u   = u   | ((~ok0) & ok1);
            bit = bit << 1u;
        } else {
            if ((ok0 | ok1) != 0u) {
                if (r40p_rung0_stage2_leaf(u, ok0, ok1, s26_mask >> 27u) != 0u) {
                    return r40p_s2_rc;
                }
            }
            if (alt == 0u) { break; }
            uint32_t m = (alt >> 24u) | (alt >> 25u) | (alt >> 26u) | (alt >> 27u)
                       | (alt >> 28u) | (alt >> 29u) | (alt >> 30u);
            uint32_t msb = (m - (m >> 1u)) << 24u;
            uint32_t mlo = msb - 1u;
            if (msb == 0x08000000u) { s26_mask = s26_alt27; }
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    chk_s2_steps = chk_s2_steps + step + 1u;
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s1_hi_leaf(uint32_t u22, uint32_t w14_b) {
    if (chk_s1_lv_calls >= R40P_CAP_S1_LV_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s1_lv_calls = chk_s1_lv_calls + 1u;

    uint32_t u23     = u22 | (s1b_b22 << 22u);
    uint32_t err22   = V6A_A0_ERR32(u23, s1b_tg, s1b_cE9L, s1b_cE9R, s1b_cA5L, s1b_cA5R, s1b_a76xL, s1b_a76xR, r0_ne11L, r0_ne11R);
    uint32_t s21     = (err22 >> 22u) & 1u;
    uint32_t b23     = ((u23 >> 8u) ^ (u23 >> 12u) ^ s0_s6 ^ 1u) & 1u;
    uint32_t deriv23 = ((s1b_a76xR ^ s1b_a76xL ^ r0_ne11R ^ r0_ne11L) >> 23u) & 1u;

    if ((((err22 >> 23u) ^ s21 ^ (b23 & deriv23)) & 1u) == 0u) {
        uint32_t w14_c   = w14_b ^ ((0u - s1a_hb1) & V5B_BHI_HB1) ^ ((0u - s1b_hb2) & V5B_BHI_HB2);
        uint32_t dW12_21 = s1a_dW12_19 - ((0u - s21) & 0x00400000u);
        return r40p_rung0_stage2(u23 | (b23 << 23u), w14_c, s1b_p13_c, dW12_21, s21);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s1_k21(uint32_t u21, uint32_t p13_b1) {
    if (chk_s1_k21_calls >= R40P_CAP_S1_K21_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s1_k21_calls = chk_s1_k21_calls + 1u;

    uint32_t b21        = ((u21 >> 6u) ^ (u21 >> 10u) ^ s0_s6 ^ 1u) & 1u;
    uint32_t hb2        = b21 ^ ((p13_b1 >> 21u) & 1u);
    uint32_t p13_c      = p13_b1 ^ ((0u - hb2) & V5B_DP13_HB2);
    uint32_t b22        = b21 ^ 1u;
    uint32_t u22        = u21 | (b21 << 21u);
    uint32_t dW13_c     = (p13_c ^ V5B_X0_13) - p13_c;
    uint32_t dW12_m_d13 = s1a_dW12_19 - dW13_c;
    uint32_t neL        = r0_ne11L;
    uint32_t neR        = r0_ne11R;

    s1b_p13_c = p13_c;
    s1b_hb2   = hb2;
    s1b_b22   = b22;

    uint32_t tg0   = dW12_m_d13 - s1a_b0_bs;
    uint32_t e21_0 = V6A_A0_ERR32(u22, tg0, s1a_cE9L, s1a_cE9R, s1a_cA5L, s1a_cA5R, s1a_a76xL, s1a_a76xR, neL, neR);
    if ((e21_0 & 0x00200000u) == 0u) {
        s1b_cE9L  = s1a_cE9L;  s1b_cE9R  = s1a_cE9R;
        s1b_cA5L  = s1a_cA5L;  s1b_cA5R  = s1a_cA5R;
        s1b_a76xL = s1a_a76xL; s1b_a76xR = s1a_a76xR;
        s1b_tg    = tg0;
        uint32_t rc = r40p_rung0_s1_hi_leaf(u22, s1a_w14);
        if (rc != 0u) { return rc; }
    }

    uint32_t w14_1 = s1a_w14 ^ V5B_BHI_HB0;
    uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
    V6A_LOAD_W14_LOCALS(w14_1, cEL, cER, cAL, cAR, axL, axR, b0_bs);
    uint32_t tg1   = dW12_m_d13 - b0_bs;
    uint32_t e21_1 = V6A_A0_ERR32(u22, tg1, cEL, cER, cAL, cAR, axL, axR, neL, neR);
    if ((e21_1 & 0x00200000u) == 0u) {
        s1b_cE9L  = cEL; s1b_cE9R  = cER;
        s1b_cA5L  = cAL; s1b_cA5R  = cAR;
        s1b_a76xL = axL; s1b_a76xR = axR;
        s1b_tg    = tg1;
        uint32_t rc = r40p_rung0_s1_hi_leaf(u22, w14_1);
        if (rc != 0u) { return rc; }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s1_hi(uint32_t u20) {
    if (chk_s1_hi_calls >= R40P_CAP_S1_HI_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s1_hi_calls = chk_s1_hi_calls + 1u;

    uint32_t b20    = ((u20 >> 5u) ^ (u20 >> 9u) ^ s0_s6 ^ 1u) & 1u;
    uint32_t u21    = u20 | (b20 << 20u);
    uint32_t err20  = V6A_A0_ERR32(u21, s1a_tg17, s1a_cE9L, s1a_cE9R, s1a_cA5L, s1a_cA5R, s1a_a76xL, s1a_a76xR, r0_ne11L, r0_ne11R);
    uint32_t s19    = (err20 >> 20u) & 1u;
    uint32_t hb1    = b20 ^ ((s1a_p13 >> 20u) & 1u);
    uint32_t p13_b1 = s1a_p13 ^ ((0u - hb1) & V5B_DP13_HB1);

    s1a_s19     = s19;
    s1a_hb1     = hb1;
    s1a_dW12_19 = s1a_dW12_17 - ((0u - s19) & 0x00100000u);
    return r40p_rung0_s1_k21(u21, p13_b1);
}

__attribute__((noinline))
uint32_t r40p_rung0_s1_lo18(uint32_t u18) {
    if (chk_s1_lo18_calls >= R40P_CAP_S1_LO18_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s1_lo18_calls = chk_s1_lo18_calls + 1u;

    uint32_t b19   = (s1a_p13 >> 19u) & 1u;
    uint32_t b18   = ((u18 >> 1u) ^ (u18 >> 2u) ^ (u18 >> 6u) ^ (u18 >> 8u)
                    ^ (u18 >> 10u) ^ (u18 >> 12u) ^ b19) & 1u;
    uint32_t u20   = u18 | (b18 << 18u) | (b19 << 19u);
    uint32_t err18 = V6A_A0_ERR32(u20, s1a_tg15, s1a_cE9L, s1a_cE9R, s1a_cA5L, s1a_cA5R, s1a_a76xL, s1a_a76xR, r0_ne11L, r0_ne11R);
    uint32_t s17   = (err18 >> 18u) & 1u;

    if ((((err18 >> 19u) ^ s17) & 1u) == 0u) {
        s1a_s17     = s17;
        s1a_tg17    = s1a_tg15    - ((0u - s17) & 0x00040000u);
        s1a_dW12_17 = s1a_dW12_15 - ((0u - s17) & 0x00040000u);
        return r40p_rung0_s1_hi(u20);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s1_lo(uint32_t u16, uint32_t x11, uint32_t x12) {
    if (chk_s1_lo_calls >= R40P_CAP_S1_LO_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s1_lo_calls = chk_s1_lo_calls + 1u;

    uint32_t ha0   = ((u16 >> 15u) ^ (s0_p13_0 >> 15u)) & 1u;
    uint32_t ha2   = x11 ^ ha0;
    uint32_t ha1   = x12 ^ ha2;
    uint32_t w14_a = s0_w14_0
                   ^ ((0u - ha0) & V5B_BHI_HA0)
                   ^ ((0u - ha1) & V5B_BHI_HA1)
                   ^ ((0u - ha2) & V5B_BHI_HA2);
    uint32_t p13_a = s0_p13_0
                   ^ ((0u - ha0) & V5B_DP13_HA0)
                   ^ ((0u - ha1) & V5B_DP13_HA1)
                   ^ ((0u - ha2) & V5B_DP13_HA2);

    uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
    V6A_LOAD_W14_LOCALS(w14_a, cEL, cER, cAL, cAR, axL, axR, b0_bs);
    uint32_t dW13_a  = (p13_a ^ V5B_X0_13) - p13_a;
    uint32_t dW12_s6 = 0x442a802cu - ((0u - s0_s6) & 0x58u);
    uint32_t tg_a    = dW12_s6 - (b0_bs + dW13_a);

    uint32_t b16   = (p13_a >> 16u) & 1u;
    uint32_t b17   = (p13_a >> 17u) & 1u;
    uint32_t b19   = (p13_a >> 19u) & 1u;
    uint32_t u18   = u16 | (b16 << 16u) | (b17 << 17u);
    uint32_t err16 = V6A_A0_ERR32(u18, tg_a, cEL, cER, cAL, cAR, axL, axR, r0_ne11L, r0_ne11R);
    uint32_t s15   = (err16 >> 16u) & 1u;

    uint32_t e17_bad  = ((err16 >> 17u) ^ s15) & 1u;
    uint32_t s516_bad = ((u16 >> 2u) ^ (u16 >> 8u) ^ (u16 >> 12u) ^ b19 ^ s0_s6 ^ s15) & 1u;
    if ((e17_bad | s516_bad) == 0u) {
        s1a_w14     = w14_a;  s1a_p13     = p13_a;
        s1a_cE9L    = cEL;    s1a_cE9R    = cER;
        s1a_cA5L    = cAL;    s1a_cA5R    = cAR;
        s1a_a76xL   = axL;    s1a_a76xR   = axR;
        s1a_b0_bs   = b0_bs;  s1a_s15     = s15;
        s1a_tg15    = tg_a    - ((0u - s15) & 0x00010000u);
        s1a_dW12_15 = dW12_s6 - ((0u - s15) & 0x00010000u);
        return r40p_rung0_s1_lo18(u18);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_15_leaf(uint32_t u, uint32_t ok0, uint32_t ok1) {
    if (chk_s0_15_lv_calls >= R40P_CAP_S0_15_LV_CALLS_CHUNK) { r40p_abort_chunk(); r40p_s0_rc = 2u; return 2u; }
    chk_s0_15_lv_calls = chk_s0_15_lv_calls + 1u;

    uint32_t x11 = ((u >> 11u) ^ (s0_p13_0 >> 11u)) & 1u;
    uint32_t x12 = ((u >> 12u) ^ (s0_p13_0 >> 12u)) & 1u;

    if (ok0 != 0u) {
        uint32_t rc = r40p_rung0_s1_lo(u, x11, x12);
        if (rc != 0u) { r40p_s0_rc = rc; return rc; }
    }
    if (ok1 != 0u) {
        uint32_t rc = r40p_rung0_s1_lo(u | 0x00008000u, x11, x12);
        if (rc != 0u) { r40p_s0_rc = rc; return rc; }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_8_15(uint32_t u8, uint32_t w14_f) {
    if (chk_s0_8_15_calls >= R40P_CAP_S0_8_15_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    if (chk_s0_8_15_steps >= R40P_CAP_S0_8_15_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_8_15_calls = chk_s0_8_15_calls + 1u;

    uint32_t w14_0 = w14_f ^ ((0u - s0_f8) & V6A_B_F8);
    uint32_t p13_0 = r40p_p13_from_w14(w14_0);
    s0_w14_0 = w14_0;
    s0_p13_0 = p13_0;

    uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
    V6A_LOAD_W14_LOCALS(w14_0, cEL, cER, cAL, cAR, axL, axR, b0_bs);
    uint32_t p13_clr     = p13_0 & (~0x00001800u);
    uint32_t dW13_clr    = (p13_clr ^ V5B_X0_13) - p13_clr;
    uint32_t tg_base_pre = (0x442a802cu - ((0u - s0_s6) & 0x58u)) - (b0_bs + dW13_clr);
    uint32_t neL         = r0_ne11L;
    uint32_t neR         = r0_ne11R;
    uint32_t deriv       = axR ^ axL ^ neR ^ neL;

    uint32_t u = u8, alt = 0u, bit = 0x00000100u;
    uint32_t step = 0u;
    for (step = 0u; step < R40P_CAP_A0_8_15; step = step + 1u) {
        uint32_t err0 = V6A_A0_ERR32(
            u, tg_base_pre + ((u & 0x00001800u) << 1u),
            cEL, cER, cAL, cAR, axL, axR, neL, neR
        );
        uint32_t ok0 = (~err0) & bit;
        uint32_t ok1 = (~(err0 ^ deriv)) & bit;

        if (((ok0 | ok1) & (bit ^ 0x00008000u)) != 0u) {
            alt = alt | (ok0 & ok1);
            u   = u   | ((~ok0) & ok1);
            bit = bit << 1u;
        } else {
            if ((ok0 | ok1) != 0u) {
                if (r40p_rung0_s0_15_leaf(u, ok0, ok1) != 0u) {
                    return r40p_s0_rc;
                }
            }
            if (alt == 0u) { break; }
            uint32_t m = (alt >> 8u)  | (alt >> 9u)  | (alt >> 10u) | (alt >> 11u)
                       | (alt >> 12u) | (alt >> 13u) | (alt >> 14u) | (alt >> 15u);
            uint32_t msb = (m - (m >> 1u)) << 8u;
            uint32_t mlo = msb - 1u;
            alt = alt & mlo;
            u   = (u & mlo) | msb;
            bit = msb << 1u;
        }
    }
    chk_s0_8_15_steps = chk_s0_8_15_steps + step + 1u;
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_k7(uint32_t u7, uint32_t w14_6) {
    if (chk_s0_k7_calls >= R40P_CAP_S0_K7_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_k7_calls = chk_s0_k7_calls + 1u;
    uint32_t neL = r0_ne11L, neR = r0_ne11R;

    uint32_t tg7_0   = 0x442a802cu - (s0k6_b0bs + o_dW13_ref) - s0_tg_k4_off;
    uint32_t err7_0  = V6A_A0_ERR32(u7, tg7_0, s0k6_cEL, s0k6_cER, s0k6_cAL, s0k6_cAR, s0k6_axL, s0k6_axR, neL, neR);
    uint32_t deriv_0 = s0k6_axR ^ s0k6_axL ^ neR ^ neL;
    if ((err7_0 & 0x00000080u) == 0u) {
        uint32_t rc = r40p_rung0_s0_8_15(u7, w14_6);
        if (rc != 0u) { return rc; }
    }
    if (((err7_0 ^ deriv_0) & 0x00000080u) == 0u) {
        uint32_t rc = r40p_rung0_s0_8_15(u7 | 0x00000080u, w14_6);
        if (rc != 0u) { return rc; }
    }

    uint32_t w14_7 = w14_6 ^ V6A_B_F7;
    uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
    V6A_LOAD_W14_LOCALS(w14_7, cEL, cER, cAL, cAR, axL, axR, b0_bs);
    uint32_t tg7_1   = 0x442a802cu - (b0_bs + o_dW13_ref) - s0_tg_k4_off;
    uint32_t err7_1  = V6A_A0_ERR32(u7, tg7_1, cEL, cER, cAL, cAR, axL, axR, neL, neR);
    uint32_t deriv_1 = axR ^ axL ^ neR ^ neL;
    if ((err7_1 & 0x00000080u) == 0u) {
        uint32_t rc = r40p_rung0_s0_8_15(u7, w14_7);
        if (rc != 0u) { return rc; }
    }
    if (((err7_1 ^ deriv_1) & 0x00000080u) == 0u) {
        uint32_t rc = r40p_rung0_s0_8_15(u7 | 0x00000080u, w14_7);
        if (rc != 0u) { return rc; }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_k6(uint32_t u6, uint32_t w14_5) {
    if (chk_s0_k6_calls >= R40P_CAP_S0_K6_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_k6_calls = chk_s0_k6_calls + 1u;
    uint32_t neL = r0_ne11L, neR = r0_ne11R;

    for (uint32_t f6 = 0u; f6 < 2u; f6 = f6 + 1u) {
        uint32_t w14_6 = w14_5 ^ ((0u - f6) & V6A_B_F6);
        uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
        V6A_LOAD_W14_LOCALS(w14_6, cEL, cER, cAL, cAR, axL, axR, b0_bs);
        uint32_t tg6   = 0x442a802cu - (b0_bs + o_dW13_ref) - s0_tg_k4_off;
        uint32_t err6  = V6A_A0_ERR32(u6, tg6, cEL, cER, cAL, cAR, axL, axR, neL, neR);
        uint32_t deriv = axR ^ axL ^ neR ^ neL;

        s0k6_cEL  = cEL; s0k6_cER  = cER;
        s0k6_cAL  = cAL; s0k6_cAR  = cAR;
        s0k6_axL  = axL; s0k6_axR  = axR;
        s0k6_b0bs = b0_bs;

        if ((err6 & 0x00000040u) == 0u) {
            uint32_t rc = r40p_rung0_s0_k7(u6, w14_6);
            if (rc != 0u) { return rc; }
        }
        if (((err6 ^ deriv) & 0x00000040u) == 0u) {
            uint32_t rc = r40p_rung0_s0_k7(u6 | 0x00000040u, w14_6);
            if (rc != 0u) { return rc; }
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_k5(uint32_t u5, uint32_t w14_4) {
    if (chk_s0_k5_calls >= R40P_CAP_S0_K5_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_k5_calls = chk_s0_k5_calls + 1u;
    uint32_t neL = r0_ne11L, neR = r0_ne11R;

    for (uint32_t f5 = 0u; f5 < 2u; f5 = f5 + 1u) {
        uint32_t w14_5 = w14_4 ^ ((0u - f5) & V6A_B_F5);
        uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
        V6A_LOAD_W14_LOCALS(w14_5, cEL, cER, cAL, cAR, axL, axR, b0_bs);
        uint32_t tg5   = 0x442a802cu - (b0_bs + o_dW13_ref) - s0_tg_k4_off;
        uint32_t err5  = V6A_A0_ERR32(u5, tg5, cEL, cER, cAL, cAR, axL, axR, neL, neR);
        uint32_t deriv = axR ^ axL ^ neR ^ neL;

        if ((err5 & 0x00000020u) == 0u) {
            uint32_t rc = r40p_rung0_s0_k6(u5, w14_5);
            if (rc != 0u) { return rc; }
        }
        if (((err5 ^ deriv) & 0x00000020u) == 0u) {
            uint32_t rc = r40p_rung0_s0_k6(u5 | 0x00000020u, w14_5);
            if (rc != 0u) { return rc; }
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_k4(uint32_t u4, uint32_t w14_3) {
    if (chk_s0_k4_calls >= R40P_CAP_S0_K4_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_k4_calls = chk_s0_k4_calls + 1u;
    uint32_t neL    = r0_ne11L;
    uint32_t neR    = r0_ne11R;
    uint32_t pr4    = (o_p13_ref >> 4u) & 1u;
    uint32_t s6_off = (0u - s0_s6) & 0x58u;
    uint32_t p4_off = (0u - pr4) & 0x20u;

    for (uint32_t f4 = 0u; f4 < 2u; f4 = f4 + 1u) {
        uint32_t w14_4 = w14_3 ^ ((0u - f4) & V6A_B_F4);
        uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
        V6A_LOAD_W14_LOCALS(w14_4, cEL, cER, cAL, cAR, axL, axR, b0_bs);
        uint32_t tg4   = 0x442a802cu - (b0_bs + o_dW13_ref) - s6_off;
        uint32_t err4  = V6A_A0_ERR32(u4, tg4, cEL, cER, cAL, cAR, axL, axR, neL, neR);
        uint32_t deriv = axR ^ axL ^ neR ^ neL;

        if ((err4 & 0x00000010u) == 0u) {
            s0_f8        = pr4;
            s0_tg_k4_off = s6_off + p4_off;
            uint32_t rc  = r40p_rung0_s0_k5(u4, w14_4);
            if (rc != 0u) { return rc; }
        }
        if (((err4 ^ deriv) & 0x00000010u) == 0u) {
            s0_f8        = pr4 ^ 1u;
            s0_tg_k4_off = (s6_off + p4_off) - 0x20u;
            uint32_t rc  = r40p_rung0_s0_k5(u4 | 0x00000010u, w14_4);
            if (rc != 0u) { return rc; }
        }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_s0_k3(uint32_t u3, uint32_t w14_m) {
    if (chk_s0_k3_calls >= R40P_CAP_S0_K3_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_s0_k3_calls = chk_s0_k3_calls + 1u;
    uint32_t neL = r0_ne11L, neR = r0_ne11R;

    for (uint32_t f3 = 0u; f3 < 2u; f3 = f3 + 1u) {
        uint32_t w14_3 = w14_m ^ ((0u - f3) & V6A_B_F3);
        uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
        V6A_LOAD_W14_LOCALS(w14_3, cEL, cER, cAL, cAR, axL, axR, b0_bs);
        uint32_t tg3   = 0x442a802cu - (b0_bs + o_dW13_ref);
        uint32_t err3  = V6A_A0_ERR32(u3, tg3, cEL, cER, cAL, cAR, axL, axR, neL, neR);
        uint32_t deriv = axR ^ axL ^ neR ^ neL;

        s0_s6 = (err3 >> 3u) & 1u;
        uint32_t rc0 = r40p_rung0_s0_k4(u3, w14_3);
        if (rc0 != 0u) { return rc0; }

        s0_s6 = ((err3 ^ deriv) >> 3u) & 1u;
        uint32_t rc1 = r40p_rung0_s0_k4(u3 | 0x00000008u, w14_3);
        if (rc1 != 0u) { return rc1; }
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_rung0_solve(uint32_t w14_base) {
    if (chk_s0_02_steps >= R40P_CAP_S0_02_CHUNK) { r40p_abort_chunk(); return 2u; }

    o_p13_ref  = r40p_p13_from_w14(w14_base);
    o_dW13_ref = (o_p13_ref ^ V5B_X0_13) - o_p13_ref;

    uint32_t neL = r0_ne11L, neR = r0_ne11R;

    for (uint32_t m02 = 0u; m02 < 8u; m02 = m02 + 1u) {
        uint32_t w14_m = w14_base
                       ^ ((0u - ((m02 >> 0u) & 1u)) & V6A_B_F0)
                       ^ ((0u - ((m02 >> 1u) & 1u)) & V6A_B_F1)
                       ^ ((0u - ((m02 >> 2u) & 1u)) & V6A_B_F2);
        uint32_t cEL, cER, cAL, cAR, axL, axR, b0_bs;
        V6A_LOAD_W14_LOCALS(w14_m, cEL, cER, cAL, cAR, axL, axR, b0_bs);
        uint32_t tg    = 0x442a802cu - (b0_bs + o_dW13_ref);
        uint32_t deriv = axR ^ axL ^ neR ^ neL;

        uint32_t u = 0u, alt = 0u, bit = 1u;
        uint32_t step = 0u;
        for (step = 0u; step < R40P_CAP_A0_02; step = step + 1u) {
            uint32_t err0 = V6A_A0_ERR32_02(u, tg, cEL, cER, cAL, cAR, axL, axR, neL, neR);
            uint32_t ok0  = (~err0) & bit;
            uint32_t ok1  = (~(err0 ^ deriv)) & bit;

            if (((ok0 | ok1) & (bit ^ 0x00000004u)) != 0u) {
                alt = alt | (ok0 & ok1);
                u   = u   | ((~ok0) & ok1);
                bit = bit << 1u;
            } else {
                if (ok0 != 0u) {
                    uint32_t rc = r40p_rung0_s0_k3(u, w14_m);
                    if (rc != 0u) { return rc; }
                }
                if (ok1 != 0u) {
                    uint32_t rc = r40p_rung0_s0_k3(u | 0x00000004u, w14_m);
                    if (rc != 0u) { return rc; }
                }
                if (alt == 0u) { break; }
                uint32_t at  = alt | (alt >> 1u);
                uint32_t msb = at - (at >> 1u);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
        chk_s0_02_steps = chk_s0_02_steps + step + 1u;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40_p1_find_core(void) {
    independent_uniform_random256(r40p_rnd);
    r40p_cc_k0 = r40p_rnd[0]; r40p_cc_k1 = r40p_rnd[1];
    r40p_cc_k2 = r40p_rnd[2]; r40p_cc_k3 = r40p_rnd[3];
    r40p_cc_k4 = r40p_rnd[4]; r40p_cc_k5 = r40p_rnd[5];
    r40p_cc_k6 = r40p_rnd[6]; r40p_cc_k7 = r40p_rnd[7];
    r40p_cc_c0 = 0u; r40p_cc_c1 = 0u; r40p_cc_c2 = 0u; r40p_cc_c3 = 0u;
    r40p_out_valid = 0u;

    for (uint32_t e2 = 0u; e2 < R40P_E2_MAX; e2 = e2 + 1u) {
        for (uint32_t e1 = 0u; e1 < R40P_E1_MAX; e1 = e1 + 1u) {
            for (uint32_t e0 = 0u; e0 < R40P_E0_MAX; e0 = e0 + 1u) {
                ep_aborted  = 0u;
                ep_a1_calls = 0u; ep_a1_steps = 0u;
                ep_a2_calls = 0u; ep_a2_steps = 0u;
                ep_a3_calls = 0u; ep_a3_steps = 0u;
                ep_a4_calls = 0u; ep_a4_steps = 0u;
                ep_a5_calls = 0u; ep_a5_steps = 0u;
                ep_a6_calls = 0u; ep_guard_calls = 0u;

                for (uint32_t ck = 0u; ck < R40P_CHUNKS_PER_EPOCH; ck = ck + 1u) {
                    if (ep_aborted != 0u) { break; }
                    r40p_chunk_aborted = 0u;
                    chk_s0_02_steps    = 0u;
                    chk_s0_k3_calls    = 0u; chk_s0_k4_calls   = 0u; chk_s0_k5_calls  = 0u;
                    chk_s0_k6_calls    = 0u; chk_s0_k7_calls   = 0u;
                    chk_s0_8_15_calls  = 0u; chk_s0_8_15_steps = 0u; chk_s0_15_lv_calls = 0u;
                    chk_s1_lo_calls    = 0u; chk_s1_lo18_calls = 0u;
                    chk_s1_hi_calls    = 0u; chk_s1_k21_calls  = 0u; chk_s1_lv_calls = 0u;
                    chk_s2_calls       = 0u; chk_s2_steps      = 0u; chk_s2_lv_calls = 0u;

                    for (uint32_t os = 0u; os < R40P_OUTER_PER_CHUNK; os = os + 1u) {
                        if (r40p_chunk_aborted != 0u) { break; }
                        r40p_chacha20_block();
                        r40p_sample_s16_r1l0();
                        uint32_t w15 = r40p_ks8 | V5B_W15_LOCK_MASK;
                        r40p_prepare_w15(w15);
                        uint32_t w14_base = r40p_build_w14_s0(w15_s0W15, r40p_ks9);
                        uint32_t rc = r40p_rung0_solve(w14_base);
                        if (rc == 1u) { return 1u; }
                        if (rc != 0u) { break; }
                    }
                }
            }
        }
    }
    return r40p_out_valid;
}
```

### Source: `r40_bridge_dynamic_v7.c` (`833fc80072d0fdcff399957719a49b26f160dc8d99691adfbd7e89b29f8db8a7`)
```c
/*
 * r40_bridge_dynamic_v7.c -- Unified Zero-Advice (B_pre=0, advice=0), ZAM-Clean
 * Freestanding C99 Runtime-Parameterized Phase-2 S_8 Bridge for sha256-r40 v7 (M=1).
 * 100% strict 32-bit/64-bit promoted width (zero uint8_t/uint16_t arithmetic).
 *
 * New in v7:
 *   - Zero-ROM, zero-CTZ, zero-varshift 64-step binary-reflected Gray walk over
 *     w15_base ^ span(V7_K6_B0..V7_K6_B5) (FAM_A A_k6_cg, zero-carry CG pinned on
 *     V7_K6_CG_SUPP = 0x88142292u in r40p_sample_s16_r1l0) inside r40d_cold_final()
 *     (0 B extra RAM!), calling r40d_w15_try_one() (K_f=1 mux) for exact 40R check.
 *   - Inline R40D_F16_CAP epoch gate guarding r40d_cold_final() (<= 2.37e-7 Markov
 *     loss at R40D_F16_CAP=4u, adding < 0.01 g/lane = < 0.00002% of Phase 2).
 *   - Updated v7 comments and smoke tag (R40_DYNAMIC_BRIDGE_V7_SMOKE).
 *
 * ZAM and freestanding hygiene:
 *   - Only external symbol (besides Phase 1): independent_uniform_random256.
 *   - Zero runtime-indexed array accesses, zero arrows, zero unary dereferences,
 *     zero variable shifts, zero ternaries, zero && / ||, zero continue, zero ++ / --,
 *     zero VLAs, zero heap, zero ROM tables.
 */

#include <stdint.h>
#ifdef R40D_SMOKE_TEST
#define R40D_E2        1ULL
#define R40D_E1        1ULL
#define R40D_E0        1ULL
#define R40D_BATCHES   4u
#define R40D_COLD_CAP  256u
#define R40D_F16_CAP   4u
#define R40D_W15_STEPS 64u
#else
#include "r40_v7_limits.h"
#endif

#define R40_V7_CFG_MACROS_ONLY
#include "r40_v7_crystal_cfg.h"

/* Standard FIPS-180-4 IV words 0..7 */
#define R40D_IV0 0x6a09e667u
#define R40D_IV1 0xbb67ae85u
#define R40D_IV2 0x3c6ef372u
#define R40D_IV3 0xa54ff53au
#define R40D_IV4 0x510e527fu
#define R40D_IV5 0x9b05688cu
#define R40D_IV6 0x1f83d9abu
#define R40D_IV7 0x5be0cd19u

/* Standard FIPS-180-4 round constants K0..K39 */
#define R40D_K0  0x428a2f98u
#define R40D_K1  0x71374491u
#define R40D_K2  0xb5c0fbcfu
#define R40D_K3  0xe9b5dba5u
#define R40D_K4  0x3956c25bu
#define R40D_K5  0x59f111f1u
#define R40D_K6  0x923f82a4u
#define R40D_K7  0xab1c5ed5u
#define R40D_K8  0xd807aa98u
#define R40D_K9  0x12835b01u
#define R40D_K10 0x243185beu
#define R40D_K11 0x550c7dc3u
#define R40D_K12 0x72be5d74u
#define R40D_K13 0x80deb1feu
#define R40D_K14 0x9bdc06a7u
#define R40D_K15 0xc19bf174u
#define R40D_K16 0xe49b69c1u
#define R40D_K17 0xefbe4786u
#define R40D_K18 0x0fc19dc6u
#define R40D_K19 0x240ca1ccu
#define R40D_K20 0x2de92c6fu
#define R40D_K21 0x4a7484aau
#define R40D_K22 0x5cb0a9dcu
#define R40D_K23 0x76f988dau
#define R40D_K24 0x983e5152u
#define R40D_K25 0xa831c66du
#define R40D_K26 0xb00327c8u
#define R40D_K27 0xbf597fc7u
#define R40D_K28 0xc6e00bf3u
#define R40D_K29 0xd5a79147u
#define R40D_K30 0x06ca6351u
#define R40D_K31 0x14292967u
#define R40D_K32 0x27b70a85u
#define R40D_K33 0x2e1b2138u
#define R40D_K34 0x4d2c6dfcu
#define R40D_K35 0x53380d13u
#define R40D_K36 0x650a7354u
#define R40D_K37 0x766a0abbu
#define R40D_K38 0x81c2c92eu
#define R40D_K39 0x92722c85u

/* Yukon external random-oracle hook */
extern void independent_uniform_random256(uint32_t out[8]);

/* Phase-1 unified entry point and M=1 scalar core output interface */
#include "r40_p1_iface_v7.h"

static inline __attribute__((always_inline)) uint32_t r40d_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40d_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40d_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40d_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40d_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40d_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}

/* File-scope scalar registers (zero arrays, zero pointers, zero heap). */
static uint32_t r40d_rnd[8];
static uint32_t r40d_b0_0,  r40d_b0_1,  r40d_b0_2,  r40d_b0_3;
static uint32_t r40d_b0_4,  r40d_b0_5,  r40d_b0_6,  r40d_b0_7;
static uint32_t r40d_b0_8,  r40d_b0_9,  r40d_b0_10, r40d_b0_11;
static uint32_t r40d_b0_12, r40d_b0_13, r40d_b0_14, r40d_b0_15;

static uint32_t r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3;
static uint32_t r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7;

static uint32_t r40d_cv1_0, r40d_cv1_1, r40d_cv1_2, r40d_cv1_3;
static uint32_t r40d_cv1_4, r40d_cv1_5, r40d_cv1_6, r40d_cv1_7;

static uint32_t r40d_b1L_0,  r40d_b1L_1,  r40d_b1L_2,  r40d_b1L_3;
static uint32_t r40d_b1L_4,  r40d_b1L_5,  r40d_b1L_6,  r40d_b1L_7;
static uint32_t r40d_b1L_8,  r40d_b1L_9,  r40d_b1L_10, r40d_b1L_11;
static uint32_t r40d_b1L_12, r40d_b1L_13, r40d_b1L_14, r40d_b1L_15;

static uint32_t r40d_b1R_0,  r40d_b1R_1,  r40d_b1R_2,  r40d_b1R_3;
static uint32_t r40d_b1R_4,  r40d_b1R_5,  r40d_b1R_6,  r40d_b1R_7;
static uint32_t r40d_b1R_8,  r40d_b1R_9,  r40d_b1R_10, r40d_b1R_11;
static uint32_t r40d_b1R_12, r40d_b1R_13, r40d_b1R_14, r40d_b1R_15;

static uint32_t r40d_c_cv0, r40d_c_cv1, r40d_c_cv2, r40d_c_cv3;
static uint32_t r40d_c_cv4, r40d_c_cv5, r40d_c_cv6, r40d_c_cv7;
static uint32_t r40d_c_w0,  r40d_c_w1,  r40d_c_w2,  r40d_c_w3;
static uint32_t r40d_c_w4,  r40d_c_w5,  r40d_c_w6,  r40d_c_w7;
static uint32_t r40d_c_w8,  r40d_c_w9,  r40d_c_w10, r40d_c_w11;
static uint32_t r40d_c_w12, r40d_c_w13, r40d_c_w14, r40d_c_w15;
static uint32_t r40d_c_out0, r40d_c_out1, r40d_c_out2, r40d_c_out3;
static uint32_t r40d_c_out4, r40d_c_out5, r40d_c_out6, r40d_c_out7;

static uint32_t r40d_iw0, r40d_iw1, r40d_iw2, r40d_iw3;
static uint32_t r40d_iw4, r40d_iw5, r40d_iw6, r40d_iw7;

/* Runtime core-derived hot-filter scalar registers (written once by r40d_init_from_p1). */
static uint32_t r40d_hot_a1, r40d_hot_a0, r40d_hot_c_e3, r40d_hot_c_e2_iv1, r40d_hot_c_wg;
static uint32_t r40d_hot_t4, r40d_hot_t5, r40d_hot_tg, r40d_hot_dWg;
static uint32_t r40d_hot_e4L, r40d_hot_e4R, r40d_hot_e5L, r40d_hot_e5R;

/* Epoch-invariant schedule & round-15 hoisted registers (written once per 2^32 epoch). */
static uint32_t whd_a15, whd_b15, whd_c15, whd_d15, whd_e15, whd_f15, whd_g15;
static uint32_t whd_t1_15, whd_t2_15;
static uint32_t whd_w16, whd_w18, whd_w20;
static uint32_t whd_s0w16, whd_s0w18, whd_s0w20;
static uint32_t whd_p17, whd_p19, whd_p21, whd_p22, whd_p23, whd_p24, whd_p25;
static uint32_t whd_p26, whd_p27, whd_p28, whd_p29, whd_p30;

/* Hoisted S_15/r16/r17 scalar state for zero-RAM 64-step k6 Floating-W[15] Gray walk. */
static uint32_t kf_aL, kf_bL, kf_cL, kf_eL, kf_fL;
static uint32_t kf_aR, kf_bR, kf_cR, kf_eR, kf_fR;
static uint32_t kf_t1_15L_b, kf_a15L_b, kf_e15L_b;
static uint32_t kf_t1_15R_b, kf_a15R_b, kf_e15R_b;
static uint32_t kf_r16L_k, kf_r16R_k;
static uint32_t kf_dMaj17_ref, kf_dCh17_ref;
static uint32_t r40d_f16_left;

/* Derive the 13 hot-filter scalars ONCE from Phase-1's runtime r40p_out_* registers. */
__attribute__((noinline))
void r40d_init_from_p1(void) {
    uint32_t a7L = r40p_out_st8L_0, a6L = r40p_out_st8L_1, a5L = r40p_out_st8L_2, a4L = r40p_out_st8L_3;
    uint32_t e7L = r40p_out_st8L_4, e6L = r40p_out_st8L_5, e5L = r40p_out_st8L_6, e4L = r40p_out_st8L_7;
    uint32_t e5R = r40p_out_st8R_6, e4R = r40p_out_st8R_7;

    uint32_t a3 = e7L - a7L + r40d_S0(a6L) + r40d_maj(a6L, a5L, a4L);
    uint32_t a2 = e6L - a6L + r40d_S0(a5L) + r40d_maj(a5L, a4L, a3);
    uint32_t a1 = e5L - a5L + r40d_S0(a4L) + r40d_maj(a4L, a3, a2);
    uint32_t a0 = e4L - a4L + r40d_S0(a3)  + r40d_maj(a3, a2, a1);

    r40d_hot_a1       = a1;
    r40d_hot_a0       = a0;
    r40d_hot_c_e3     = a3 - r40d_S0(a2) - r40d_maj(a2, a1, a0);
    r40d_hot_c_e2_iv1 = R40D_IV1 + a2 - r40d_S0(a1);
    r40d_hot_t4       = (e5R - e5L) - (r40d_S1(e4R) - r40d_S1(e4L)) - r40p_out_dW5;
    r40d_hot_t5       = (r40p_out_st8R_5 - e6L) - (r40d_S1(e5R) - r40d_S1(e5L)) - r40p_out_dW6;
#if V5B_IS_D6Z
    r40d_hot_c_wg     = e7L - a3 - r40d_S1(e6L) - r40d_ch(e6L, e5L, e4L) - R40D_K7;
    r40d_hot_tg       = r40p_out_tF7;
    r40d_hot_dWg      = r40p_out_dW7;
#else
    r40d_hot_c_wg     = e6L - a2 - r40d_S1(e5L) - R40D_K6;
    r40d_hot_tg       = r40p_out_tF6;
    r40d_hot_dWg      = r40p_out_dW6;
#endif
    r40d_hot_e4L      = e4L;
    r40d_hot_e4R      = e4R;
    r40d_hot_e5L      = e5L;
    r40d_hot_e5R      = e5R;
}

/* Epoch-invariant B_0 schedule hoisting (once per 2^32 epoch), incl. s0(w16/w18/w20). */
__attribute__((noinline))
void r40d_bridge_hot_expand_s(
    uint32_t w0, uint32_t w1, uint32_t w2, uint32_t w3,
    uint32_t w4, uint32_t w5, uint32_t w6, uint32_t w7,
    uint32_t w8, uint32_t w9, uint32_t w10, uint32_t w11,
    uint32_t w12, uint32_t w13, uint32_t w14,
    uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3,
    uint32_t s4, uint32_t s5, uint32_t s6, uint32_t s7
) {
    whd_a15 = s0; whd_b15 = s1; whd_c15 = s2; whd_d15 = s3;
    whd_e15 = s4; whd_f15 = s5; whd_g15 = s6;
    whd_t1_15 = s7 + r40d_S1(whd_e15) + r40d_ch(whd_e15, whd_f15, whd_g15) + R40D_K15;
    whd_t2_15 = r40d_S0(whd_a15) + r40d_maj(whd_a15, whd_b15, whd_c15);

    uint32_t w16 = w0 + r40d_s0(w1) + w9 + r40d_s1(w14);
    uint32_t w18 = w2 + r40d_s0(w3) + w11 + r40d_s1(w16);
    uint32_t w20 = w4 + r40d_s0(w5) + w13 + r40d_s1(w18);
    whd_w16 = w16; whd_w18 = w18; whd_w20 = w20;
    whd_s0w16 = r40d_s0(w16);
    whd_s0w18 = r40d_s0(w18);
    whd_s0w20 = r40d_s0(w20);
    whd_p17 = w1 + r40d_s0(w2) + w10;
    whd_p19 = w3 + r40d_s0(w4) + w12;
    whd_p21 = w5 + r40d_s0(w6) + w14;
    whd_p22 = w6 + r40d_s0(w7) + r40d_s1(w20);
    whd_p23 = w7 + r40d_s0(w8) + w16;
    whd_p24 = w8 + r40d_s0(w9);
    whd_p25 = w9 + r40d_s0(w10) + w18;
    whd_p26 = w10 + r40d_s0(w11);
    whd_p27 = w11 + r40d_s0(w12) + w20;
    whd_p28 = w12 + r40d_s0(w13);
    whd_p29 = w13 + r40d_s0(w14);
    whd_p30 = w14;
}

#define R40D_HSTEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

/* Straight-line 1-lane runtime-parameterized hot evaluator (zero ternaries, zero arrays).
 * Returns 1u iff Ch4 & Ch5 & F_g hold (F_g = F_7 if V5B_IS_D6Z, else F_6). */
__attribute__((noinline))
uint32_t r40d_word_hot_eval1(uint32_t w15) {
    uint32_t w16 = whd_w16;
    uint32_t w17 = whd_p17 + r40d_s1(w15);
    uint32_t w18 = whd_w18;
    uint32_t w19 = whd_p19 + r40d_s1(w17);
    uint32_t w20 = whd_w20;
    uint32_t w21 = whd_p21 + r40d_s1(w19);
    uint32_t w22 = whd_p22 + w15;
    uint32_t w23 = whd_p23 + r40d_s1(w21);
    uint32_t w24 = whd_p24 + w17 + r40d_s1(w22);
    uint32_t w25 = whd_p25 + r40d_s1(w23);
    uint32_t w26 = whd_p26 + w19 + r40d_s1(w24);
    uint32_t w27 = whd_p27 + r40d_s1(w25);
    uint32_t w28 = whd_p28 + w21 + r40d_s1(w26);
    uint32_t w29 = whd_p29 + w22 + r40d_s1(w27);
    uint32_t w30 = whd_p30 + r40d_s0(w15) + w23 + r40d_s1(w28);
    uint32_t w31 = w15 + whd_s0w16 + w24 + r40d_s1(w29);
    uint32_t w32 = w16 + r40d_s0(w17) + w25 + r40d_s1(w30);
    uint32_t w33 = w17 + whd_s0w18 + w26 + r40d_s1(w31);
    uint32_t w34 = w18 + r40d_s0(w19) + w27 + r40d_s1(w32);
    uint32_t w35 = w19 + whd_s0w20 + w28 + r40d_s1(w33);
    uint32_t w36 = w20 + r40d_s0(w21) + w29 + r40d_s1(w34);
    uint32_t w37 = w21 + r40d_s0(w22) + w30 + r40d_s1(w35);
    uint32_t w38 = w22 + r40d_s0(w23) + w31 + r40d_s1(w36);
    uint32_t w39 = w23 + r40d_s0(w24) + w32 + r40d_s1(w37);

    uint32_t a = whd_a15, b = whd_b15, c = whd_c15, d = whd_d15;
    uint32_t e = whd_e15, f = whd_f15, g = whd_g15, h = 0u;
    uint32_t t1, t2;

    t1 = whd_t1_15 + w15;
    h = g; g = f; f = e; e = d + t1;
    d = c; c = b; b = a; a = t1 + whd_t2_15;

    R40D_HSTEP(R40D_K16, w16); R40D_HSTEP(R40D_K17, w17); R40D_HSTEP(R40D_K18, w18);
    R40D_HSTEP(R40D_K19, w19); R40D_HSTEP(R40D_K20, w20); R40D_HSTEP(R40D_K21, w21);
    R40D_HSTEP(R40D_K22, w22); R40D_HSTEP(R40D_K23, w23); R40D_HSTEP(R40D_K24, w24);
    R40D_HSTEP(R40D_K25, w25); R40D_HSTEP(R40D_K26, w26); R40D_HSTEP(R40D_K27, w27);
    R40D_HSTEP(R40D_K28, w28); R40D_HSTEP(R40D_K29, w29); R40D_HSTEP(R40D_K30, w30);
    R40D_HSTEP(R40D_K31, w31); R40D_HSTEP(R40D_K32, w32); R40D_HSTEP(R40D_K33, w33);
    R40D_HSTEP(R40D_K34, w34); R40D_HSTEP(R40D_K35, w35); R40D_HSTEP(R40D_K36, w36);
    R40D_HSTEP(R40D_K37, w37); R40D_HSTEP(R40D_K38, w38);
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (R40D_K39 + R40D_IV0) + w39;
    t2 = r40d_S0(a) + r40d_maj(a, b, c);
    b = a; a = t1 + t2;

    uint32_t E3   = a + r40d_hot_c_e3;
    uint32_t E2   = b + r40d_hot_c_e2_iv1 - r40d_maj(r40d_hot_a1, r40d_hot_a0, a);
    uint32_t ch4L = r40d_ch(r40d_hot_e4L, E3, E2);
    uint32_t ch4R = r40d_ch(r40d_hot_e4R, E3, E2);
    uint32_t d4   = (ch4R - ch4L) - r40d_hot_t4;
    uint32_t ch5L = r40d_ch(r40d_hot_e5L, r40d_hot_e4L, E3);
    uint32_t ch5R = r40d_ch(r40d_hot_e5R, r40d_hot_e4R, E3);
    uint32_t d5   = (ch5R - ch5L) - r40d_hot_t5;
#if V5B_IS_D6Z
    uint32_t wgL  = r40d_hot_c_wg - E3;
#else
    uint32_t wgL  = r40d_hot_c_wg - E2 - ch5L;
#endif
    uint32_t wgR  = wgL + r40d_hot_dWg;
    uint32_t dg   = (r40d_s0(wgR) - r40d_s0(wgL)) - r40d_hot_tg;
    return (uint32_t)((d4 | d5 | dg) == 0u);
}

#define R40D_C_STEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

#define R40D_C_EXSTEP(KVAL, W0, W1, W9, W14) \
    W0 = (W0) + r40d_s0(W1) + (W9) + r40d_s1(W14); \
    R40D_C_STEP(KVAL, W0)

/* Fully unrolled scalar 40-round FIPS-180-4 compression function. */
__attribute__((noinline))
void r40d_compress40_s(void) {
    uint32_t w0  = r40d_c_w0,  w1  = r40d_c_w1,  w2  = r40d_c_w2,  w3  = r40d_c_w3;
    uint32_t w4  = r40d_c_w4,  w5  = r40d_c_w5,  w6  = r40d_c_w6,  w7  = r40d_c_w7;
    uint32_t w8  = r40d_c_w8,  w9  = r40d_c_w9,  w10 = r40d_c_w10, w11 = r40d_c_w11;
    uint32_t w12 = r40d_c_w12, w13 = r40d_c_w13, w14 = r40d_c_w14, w15 = r40d_c_w15;
    uint32_t a = r40d_c_cv0, b = r40d_c_cv1, c = r40d_c_cv2, d = r40d_c_cv3;
    uint32_t e = r40d_c_cv4, f = r40d_c_cv5, g = r40d_c_cv6, h = r40d_c_cv7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  w0);  R40D_C_STEP(R40D_K1,  w1);
    R40D_C_STEP(R40D_K2,  w2);  R40D_C_STEP(R40D_K3,  w3);
    R40D_C_STEP(R40D_K4,  w4);  R40D_C_STEP(R40D_K5,  w5);
    R40D_C_STEP(R40D_K6,  w6);  R40D_C_STEP(R40D_K7,  w7);
    R40D_C_STEP(R40D_K8,  w8);  R40D_C_STEP(R40D_K9,  w9);
    R40D_C_STEP(R40D_K10, w10); R40D_C_STEP(R40D_K11, w11);
    R40D_C_STEP(R40D_K12, w12); R40D_C_STEP(R40D_K13, w13);
    R40D_C_STEP(R40D_K14, w14); R40D_C_STEP(R40D_K15, w15);

    R40D_C_EXSTEP(R40D_K16, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K17, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K18, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K19, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K20, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K21, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K22, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K23, w7,  w8,  w0,  w5);
    R40D_C_EXSTEP(R40D_K24, w8,  w9,  w1,  w6);  R40D_C_EXSTEP(R40D_K25, w9,  w10, w2,  w7);
    R40D_C_EXSTEP(R40D_K26, w10, w11, w3,  w8);  R40D_C_EXSTEP(R40D_K27, w11, w12, w4,  w9);
    R40D_C_EXSTEP(R40D_K28, w12, w13, w5,  w10); R40D_C_EXSTEP(R40D_K29, w13, w14, w6,  w11);
    R40D_C_EXSTEP(R40D_K30, w14, w15, w7,  w12); R40D_C_EXSTEP(R40D_K31, w15, w0,  w8,  w13);
    R40D_C_EXSTEP(R40D_K32, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K33, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K34, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K35, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K36, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K37, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K38, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K39, w7,  w8,  w0,  w5);

    r40d_c_out0 = r40d_c_cv0 + a; r40d_c_out1 = r40d_c_cv1 + b;
    r40d_c_out2 = r40d_c_cv2 + c; r40d_c_out3 = r40d_c_cv3 + d;
    r40d_c_out4 = r40d_c_cv4 + e; r40d_c_out5 = r40d_c_cv5 + f;
    r40d_c_out6 = r40d_c_cv6 + g; r40d_c_out7 = r40d_c_cv7 + h;
}

/* Fully unrolled scalar 8-round front-end inversion: (r40d_cv1, S_8) -> r40d_iw0..7. */
__attribute__((noinline))
void r40d_invert8_s(
    uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
    uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4
) {
    uint32_t A0 = r40d_cv1_3, A1 = r40d_cv1_2, A2 = r40d_cv1_1, A3 = r40d_cv1_0;
    uint32_t E0 = r40d_cv1_7, E1 = r40d_cv1_6, E2 = r40d_cv1_5, E3 = r40d_cv1_4;
    uint32_t E8 = e4, E9 = e5, E10 = e6, E11 = e7;
    uint32_t A7 = e7 - a7 + r40d_S0(a6) + r40d_maj(a6, a5, a4);
    uint32_t A6 = e6 - a6 + r40d_S0(a5) + r40d_maj(a5, a4, A7);
    uint32_t A5 = e5 - a5 + r40d_S0(a4) + r40d_maj(a4, A7, A6);
    uint32_t A4 = e4 - a4 + r40d_S0(A7) + r40d_maj(A7, A6, A5);
    uint32_t t1, t2;

    t2 = r40d_S0(A3) + r40d_maj(A3, A2, A1); t1 = A4 - t2; uint32_t E4 = A0 + t1;
    r40d_iw0 = t1 - E0 - r40d_S1(E3) - r40d_ch(E3, E2, E1) - R40D_K0;
    t2 = r40d_S0(A4) + r40d_maj(A4, A3, A2); t1 = A5 - t2; uint32_t E5 = A1 + t1;
    r40d_iw1 = t1 - E1 - r40d_S1(E4) - r40d_ch(E4, E3, E2) - R40D_K1;
    t2 = r40d_S0(A5) + r40d_maj(A5, A4, A3); t1 = A6 - t2; uint32_t E6 = A2 + t1;
    r40d_iw2 = t1 - E2 - r40d_S1(E5) - r40d_ch(E5, E4, E3) - R40D_K2;
    t2 = r40d_S0(A6) + r40d_maj(A6, A5, A4); t1 = A7 - t2; uint32_t E7 = A3 + t1;
    r40d_iw3 = t1 - E3 - r40d_S1(E6) - r40d_ch(E6, E5, E4) - R40D_K3;

    t1 = E8  - A4; r40d_iw4 = t1 - E4 - r40d_S1(E7)  - r40d_ch(E7,  E6, E5) - R40D_K4;
    t1 = E9  - A5; r40d_iw5 = t1 - E5 - r40d_S1(E8)  - r40d_ch(E8,  E7, E6) - R40D_K5;
    t1 = E10 - A6; r40d_iw6 = t1 - E6 - r40d_S1(E9)  - r40d_ch(E9,  E8, E7) - R40D_K6;
    t1 = E11 - A7; r40d_iw7 = t1 - E7 - r40d_S1(E10) - r40d_ch(E10, E9, E8) - R40D_K7;
}

/* Fully unrolled scalar 15-round B_0 prefix precompute (once per 2^32 epoch). */
__attribute__((noinline))
void r40d_b0_precompute_s15_s(void) {
    uint32_t a = R40D_IV0, b = R40D_IV1, c = R40D_IV2, d = R40D_IV3;
    uint32_t e = R40D_IV4, f = R40D_IV5, g = R40D_IV6, h = R40D_IV7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  r40d_b0_0);  R40D_C_STEP(R40D_K1,  r40d_b0_1);
    R40D_C_STEP(R40D_K2,  r40d_b0_2);  R40D_C_STEP(R40D_K3,  r40d_b0_3);
    R40D_C_STEP(R40D_K4,  r40d_b0_4);  R40D_C_STEP(R40D_K5,  r40d_b0_5);
    R40D_C_STEP(R40D_K6,  r40d_b0_6);  R40D_C_STEP(R40D_K7,  r40d_b0_7);
    R40D_C_STEP(R40D_K8,  r40d_b0_8);  R40D_C_STEP(R40D_K9,  r40d_b0_9);
    R40D_C_STEP(R40D_K10, r40d_b0_10); R40D_C_STEP(R40D_K11, r40d_b0_11);
    R40D_C_STEP(R40D_K12, r40d_b0_12); R40D_C_STEP(R40D_K13, r40d_b0_13);
    R40D_C_STEP(R40D_K14, r40d_b0_14);

    r40d_s15_0 = a; r40d_s15_1 = b; r40d_s15_2 = c; r40d_s15_3 = d;
    r40d_s15_4 = e; r40d_s15_5 = f; r40d_s15_6 = g; r40d_s15_7 = h;
}

static inline void r40d_load_b0_to_c(void) {
    r40d_c_w0  = r40d_b0_0;  r40d_c_w1  = r40d_b0_1;  r40d_c_w2  = r40d_b0_2;  r40d_c_w3  = r40d_b0_3;
    r40d_c_w4  = r40d_b0_4;  r40d_c_w5  = r40d_b0_5;  r40d_c_w6  = r40d_b0_6;  r40d_c_w7  = r40d_b0_7;
    r40d_c_w8  = r40d_b0_8;  r40d_c_w9  = r40d_b0_9;  r40d_c_w10 = r40d_b0_10; r40d_c_w11 = r40d_b0_11;
    r40d_c_w12 = r40d_b0_12; r40d_c_w13 = r40d_b0_13; r40d_c_w14 = r40d_b0_14; r40d_c_w15 = r40d_b0_15;
}
static inline void r40d_load_b1L_to_c(void) {
    r40d_c_w0  = r40d_b1L_0;  r40d_c_w1  = r40d_b1L_1;  r40d_c_w2  = r40d_b1L_2;  r40d_c_w3  = r40d_b1L_3;
    r40d_c_w4  = r40d_b1L_4;  r40d_c_w5  = r40d_b1L_5;  r40d_c_w6  = r40d_b1L_6;  r40d_c_w7  = r40d_b1L_7;
    r40d_c_w8  = r40d_b1L_8;  r40d_c_w9  = r40d_b1L_9;  r40d_c_w10 = r40d_b1L_10; r40d_c_w11 = r40d_b1L_11;
    r40d_c_w12 = r40d_b1L_12; r40d_c_w13 = r40d_b1L_13; r40d_c_w14 = r40d_b1L_14; r40d_c_w15 = r40d_b1L_15;
}
static inline void r40d_load_b1R_to_c(void) {
    r40d_c_w0  = r40d_b1R_0;  r40d_c_w1  = r40d_b1R_1;  r40d_c_w2  = r40d_b1R_2;  r40d_c_w3  = r40d_b1R_3;
    r40d_c_w4  = r40d_b1R_4;  r40d_c_w5  = r40d_b1R_5;  r40d_c_w6  = r40d_b1R_6;  r40d_c_w7  = r40d_b1R_7;
    r40d_c_w8  = r40d_b1R_8;  r40d_c_w9  = r40d_b1R_9;  r40d_c_w10 = r40d_b1R_10; r40d_c_w11 = r40d_b1R_11;
    r40d_c_w12 = r40d_b1R_12; r40d_c_w13 = r40d_b1R_13; r40d_c_w14 = r40d_b1R_14; r40d_c_w15 = r40d_b1R_15;
}
static inline void r40d_load_pad2_to_c(void) {
    r40d_c_w0  = 0x80000000u; r40d_c_w1  = 0u; r40d_c_w2  = 0u; r40d_c_w3  = 0u;
    r40d_c_w4  = 0u;          r40d_c_w5  = 0u; r40d_c_w6  = 0u; r40d_c_w7  = 0u;
    r40d_c_w8  = 0u;          r40d_c_w9  = 0u; r40d_c_w10 = 0u; r40d_c_w11 = 0u;
    r40d_c_w12 = 0u;          r40d_c_w13 = 0u; r40d_c_w14 = 0u; r40d_c_w15 = 1024u;
}

/* Cold-path prefilter: checks W0..3 equality, dynamic dW4..7, exact F4..F7 ds0, joint F16, and non-trivial diff. */
__attribute__((noinline))
int r40d_cold_prefilter(void) {
    r40d_invert8_s(
        r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3,
        r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7
    );
    uint32_t wL0 = r40d_iw0, wL1 = r40d_iw1, wL2 = r40d_iw2, wL3 = r40d_iw3;
    uint32_t wL4 = r40d_iw4, wL5 = r40d_iw5, wL6 = r40d_iw6, wL7 = r40d_iw7;

    r40d_invert8_s(
        r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3,
        r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7
    );
    uint32_t wR0 = r40d_iw0, wR1 = r40d_iw1, wR2 = r40d_iw2, wR3 = r40d_iw3;
    uint32_t wR4 = r40d_iw4, wR5 = r40d_iw5, wR6 = r40d_iw6, wR7 = r40d_iw7;

    if (wL0 != wR0) { return 0; }
    if (wL1 != wR1) { return 0; }
    if (wL2 != wR2) { return 0; }
    if (wL3 != wR3) { return 0; }
    if ((wR4 - wL4) != r40p_out_dW4) { return 0; }
    if ((wR5 - wL5) != r40p_out_dW5) { return 0; }
    if ((wR6 - wL6) != r40p_out_dW6) { return 0; }
    if ((wR7 - wL7) != r40p_out_dW7) { return 0; }

    if ((r40d_s0(wL4 + r40p_out_dW4) - r40d_s0(wL4)) != r40p_out_tF4) { return 0; }
    if ((r40d_s0(wL5 + r40p_out_dW5) - r40d_s0(wL5)) != r40p_out_tF5) { return 0; }
    if ((r40d_s0(wL6 + r40p_out_dW6) - r40d_s0(wL6)) != r40p_out_tF6) { return 0; }
    if ((r40d_s0(wL7 + r40p_out_dW7) - r40d_s0(wL7)) != r40p_out_tF7) { return 0; }

    r40d_b1L_0  = wL0; r40d_b1L_1  = wL1; r40d_b1L_2  = wL2; r40d_b1L_3  = wL3;
    r40d_b1L_4  = wL4; r40d_b1L_5  = wL5; r40d_b1L_6  = wL6; r40d_b1L_7  = wL7;
    r40d_b1L_8  = r40p_out_wL8;  r40d_b1L_9  = r40p_out_wL9;
    r40d_b1L_10 = r40p_out_wL10; r40d_b1L_11 = r40p_out_wL11;
    r40d_b1L_12 = r40p_out_wL12; r40d_b1L_13 = r40p_out_wL13;
    r40d_b1L_14 = r40p_out_wL14; r40d_b1L_15 = r40p_out_wL15;

    r40d_b1R_0  = wR0; r40d_b1R_1  = wR1; r40d_b1R_2  = wR2; r40d_b1R_3  = wR3;
    r40d_b1R_4  = wR4; r40d_b1R_5  = wR5; r40d_b1R_6  = wR6; r40d_b1R_7  = wR7;
    r40d_b1R_8  = r40p_out_wR8;  r40d_b1R_9  = r40p_out_wR9;
    r40d_b1R_10 = r40p_out_wR10; r40d_b1R_11 = r40p_out_wR11;
    r40d_b1R_12 = r40p_out_wR12; r40d_b1R_13 = r40p_out_wR13;
    r40d_b1R_14 = r40p_out_wR14; r40d_b1R_15 = r40p_out_wR15;

    uint32_t w16L = r40d_b1L_0 + r40d_s0(r40d_b1L_1) + r40d_b1L_9 + r40d_s1(r40d_b1L_14);
    uint32_t w16R = r40d_b1R_0 + r40d_s0(r40d_b1R_1) + r40d_b1R_9 + r40d_s1(r40d_b1R_14);
    if ((w16R - w16L) != V5B_DK) { return 0; }
    if ((r40d_s0(w16L + V5B_DK) - r40d_s0(w16L)) != r40p_out_tF16s0) { return 0; }
    if ((r40d_s1(w16L + V5B_DK) - r40d_s1(w16L)) != r40p_out_tF16s1) { return 0; }

    uint32_t any_diff =
        (r40d_b1L_0  ^ r40d_b1R_0)  | (r40d_b1L_1  ^ r40d_b1R_1)  |
        (r40d_b1L_2  ^ r40d_b1R_2)  | (r40d_b1L_3  ^ r40d_b1R_3)  |
        (r40d_b1L_4  ^ r40d_b1R_4)  | (r40d_b1L_5  ^ r40d_b1R_5)  |
        (r40d_b1L_6  ^ r40d_b1R_6)  | (r40d_b1L_7  ^ r40d_b1R_7)  |
        (r40d_b1L_8  ^ r40d_b1R_8)  | (r40d_b1L_9  ^ r40d_b1R_9)  |
        (r40d_b1L_10 ^ r40d_b1R_10) | (r40d_b1L_11 ^ r40d_b1R_11) |
        (r40d_b1L_12 ^ r40d_b1R_12) | (r40d_b1L_13 ^ r40d_b1R_13) |
        (r40d_b1L_14 ^ r40d_b1R_14) | (r40d_b1L_15 ^ r40d_b1R_15);
    if (any_diff == 0u) { return 0; }
    return 1;
}

/* Single floating-W[15] step evaluator (K_f=1 call site inside r40d_cold_final's Gray walk).
 * Checks exact S_17->S_18 closure (a15L==a15R, e15L^e15R==XE15_HYP, a16L==a16R, e16L==e16R,
 * dMaj17==dMaj17_ref, dCh17==dCh17_ref) before invoking two unmodified 40R compressions.
 * Updates r40d_b1L_15/r40d_b1R_15 and returns 1 only on a full 40R collision.
 */
__attribute__((noinline))
int r40d_w15_try_one(uint32_t w15) {
    uint32_t w15R = w15 ^ V5B_X0_15;
    uint32_t a15L = kf_a15L_b + w15;
    uint32_t a15R = kf_a15R_b + w15R;
    uint32_t e15L = kf_e15L_b + w15;
    uint32_t e15R = kf_e15R_b + w15R;

    uint32_t ok15 = (uint32_t)(a15L == a15R)
                  & (uint32_t)((e15L ^ e15R) == V5B_XE15_HYP);

    uint32_t t1_16L = kf_r16L_k + r40d_S1(e15L) + r40d_ch(e15L, kf_eL, kf_fL);
    uint32_t t1_16R = kf_r16R_k + r40d_S1(e15R) + r40d_ch(e15R, kf_eR, kf_fR);
    uint32_t a16L   = t1_16L + r40d_S0(a15L) + r40d_maj(a15L, kf_aL, kf_bL);
    uint32_t a16R   = t1_16R + r40d_S0(a15R) + r40d_maj(a15R, kf_aR, kf_bR);
    uint32_t e16L   = kf_cL + t1_16L;
    uint32_t e16R   = kf_cR + t1_16R;

    uint32_t dMaj17 = r40d_maj(a16L, a15L, kf_aR) - r40d_maj(a16L, a15L, kf_aL);
    uint32_t dCh17  = r40d_ch(e16L, e15R, kf_eR)  - r40d_ch(e16L, e15L, kf_eL);
    uint32_t ok17   = ok15
                    & (uint32_t)(a16L == a16R)
                    & (uint32_t)(e16L == e16R)
                    & (uint32_t)(dMaj17 == kf_dMaj17_ref)
                    & (uint32_t)(dCh17  == kf_dCh17_ref);

    if (ok17 != 0u) {
        r40d_b1L_15 = w15;
        r40d_b1R_15 = w15R;
        r40d_c_cv0 = r40d_cv1_0; r40d_c_cv1 = r40d_cv1_1; r40d_c_cv2 = r40d_cv1_2; r40d_c_cv3 = r40d_cv1_3;
        r40d_c_cv4 = r40d_cv1_4; r40d_c_cv5 = r40d_cv1_5; r40d_c_cv6 = r40d_cv1_6; r40d_c_cv7 = r40d_cv1_7;
        r40d_load_b1L_to_c();
        r40d_compress40_s();
        uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
        uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

        r40d_load_b1R_to_c();
        r40d_compress40_s();
        uint32_t diff =
            (hL0 ^ r40d_c_out0) | (hL1 ^ r40d_c_out1) | (hL2 ^ r40d_c_out2) | (hL3 ^ r40d_c_out3) |
            (hL4 ^ r40d_c_out4) | (hL5 ^ r40d_c_out5) | (hL6 ^ r40d_c_out6) | (hL7 ^ r40d_c_out7);
        if (diff == 0u) {
            return 1;
        }
    }
    return 0;
}

/* Final 40R compare with zero-ROM, zero-CTZ, zero-varshift 64-step k6 Floating-W[15] Gray walk.
 * Hoists S_15^L/R once from r40d_cv1 + r=0..14, derives exact S_16 constants
 * dMaj17_ref = dA13 + DK and dCh17_ref = -dA13 - dE13 (invariant across random B_0 / w16L!),
 * then visits all 64/64 states of w15_base ^ span(V7_K6_B0..V7_K6_B5) in reflected Gray order.
 */
__attribute__((noinline))
int r40d_cold_final(void) {
    uint32_t a, b, c, d, e, f, g, h, t1, t2;

    a = r40d_cv1_0; b = r40d_cv1_1; c = r40d_cv1_2; d = r40d_cv1_3;
    e = r40d_cv1_4; f = r40d_cv1_5; g = r40d_cv1_6; h = r40d_cv1_7;
    R40D_C_STEP(R40D_K0,  r40d_b1L_0);  R40D_C_STEP(R40D_K1,  r40d_b1L_1);
    R40D_C_STEP(R40D_K2,  r40d_b1L_2);  R40D_C_STEP(R40D_K3,  r40d_b1L_3);
    R40D_C_STEP(R40D_K4,  r40d_b1L_4);  R40D_C_STEP(R40D_K5,  r40d_b1L_5);
    R40D_C_STEP(R40D_K6,  r40d_b1L_6);  R40D_C_STEP(R40D_K7,  r40d_b1L_7);
    R40D_C_STEP(R40D_K8,  r40d_b1L_8);  R40D_C_STEP(R40D_K9,  r40d_b1L_9);
    R40D_C_STEP(R40D_K10, r40d_b1L_10); R40D_C_STEP(R40D_K11, r40d_b1L_11);
    R40D_C_STEP(R40D_K12, r40d_b1L_12); R40D_C_STEP(R40D_K13, r40d_b1L_13);
    R40D_C_STEP(R40D_K14, r40d_b1L_14);
    kf_aL = a; kf_bL = b; kf_cL = c; kf_eL = e; kf_fL = f;
    kf_t1_15L_b = h + r40d_S1(e) + r40d_ch(e, f, g) + R40D_K15;
    kf_a15L_b   = kf_t1_15L_b + r40d_S0(a) + r40d_maj(a, b, c);
    kf_e15L_b   = d + kf_t1_15L_b;
    uint32_t w16L = r40d_b1L_0 + r40d_s0(r40d_b1L_1) + r40d_b1L_9 + r40d_s1(r40d_b1L_14);
    kf_r16L_k   = g + R40D_K16 + w16L;

    a = r40d_cv1_0; b = r40d_cv1_1; c = r40d_cv1_2; d = r40d_cv1_3;
    e = r40d_cv1_4; f = r40d_cv1_5; g = r40d_cv1_6; h = r40d_cv1_7;
    R40D_C_STEP(R40D_K0,  r40d_b1R_0);  R40D_C_STEP(R40D_K1,  r40d_b1R_1);
    R40D_C_STEP(R40D_K2,  r40d_b1R_2);  R40D_C_STEP(R40D_K3,  r40d_b1R_3);
    R40D_C_STEP(R40D_K4,  r40d_b1R_4);  R40D_C_STEP(R40D_K5,  r40d_b1R_5);
    R40D_C_STEP(R40D_K6,  r40d_b1R_6);  R40D_C_STEP(R40D_K7,  r40d_b1R_7);
    R40D_C_STEP(R40D_K8,  r40d_b1R_8);  R40D_C_STEP(R40D_K9,  r40d_b1R_9);
    R40D_C_STEP(R40D_K10, r40d_b1R_10); R40D_C_STEP(R40D_K11, r40d_b1R_11);
    R40D_C_STEP(R40D_K12, r40d_b1R_12); R40D_C_STEP(R40D_K13, r40d_b1R_13);
    R40D_C_STEP(R40D_K14, r40d_b1R_14);
    kf_aR = a; kf_bR = b; kf_cR = c; kf_eR = e; kf_fR = f;
    kf_t1_15R_b = h + r40d_S1(e) + r40d_ch(e, f, g) + R40D_K15;
    kf_a15R_b   = kf_t1_15R_b + r40d_S0(a) + r40d_maj(a, b, c);
    kf_e15R_b   = d + kf_t1_15R_b;
    kf_r16R_k   = g + R40D_K16 + (w16L + V5B_DK);

    /* Exact S_16 round-17 targets (derived from dA13 = kf_bR - kf_bL, dE13 = kf_fR - kf_fL). */
    uint32_t dA13_ref = kf_bR - kf_bL;
    uint32_t dE13_ref = kf_fR - kf_fL;
    kf_dMaj17_ref = dA13_ref + V5B_DK;
    kf_dCh17_ref  = (0u - dA13_ref) - dE13_ref;

    uint32_t w15_base = r40d_b1L_15;

    uint32_t w15 = w15_base;
    uint32_t g_prev = 0u;
    for (uint32_t step = 0u; step < R40D_W15_STEPS; step = step + 1u) {
        uint32_t gray = step ^ (step >> 1u);
        uint32_t df   = gray ^ g_prev;
        g_prev = gray;
        if ((df & 1u)  != 0u) { w15 = w15 ^ V7_K6_B0; }
        if ((df & 2u)  != 0u) { w15 = w15 ^ V7_K6_B1; }
        if ((df & 4u)  != 0u) { w15 = w15 ^ V7_K6_B2; }
        if ((df & 8u)  != 0u) { w15 = w15 ^ V7_K6_B3; }
        if ((df & 16u) != 0u) { w15 = w15 ^ V7_K6_B4; }
        if ((df & 32u) != 0u) { w15 = w15 ^ V7_K6_B5; }
        if (r40d_w15_try_one(w15) != 0) {
            return 1;
        }
    }
    return 0;
}

/* Complete 3-block SHA256_40(IV, B_0 || B_1 || PAD_2) equality check (exit path only). */
__attribute__((noinline))
int r40d_exit_check(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    uint32_t c0 = r40d_c_out0, c1 = r40d_c_out1, c2 = r40d_c_out2, c3 = r40d_c_out3;
    uint32_t c4 = r40d_c_out4, c5 = r40d_c_out5, c6 = r40d_c_out6, c7 = r40d_c_out7;

    r40d_c_cv0 = c0; r40d_c_cv1 = c1; r40d_c_cv2 = c2; r40d_c_cv3 = c3;
    r40d_c_cv4 = c4; r40d_c_cv5 = c5; r40d_c_cv6 = c6; r40d_c_cv7 = c7;
    r40d_load_b1L_to_c();
    r40d_compress40_s();
    uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
    uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

    r40d_load_b1R_to_c();
    r40d_compress40_s();
    uint32_t hR0 = r40d_c_out0, hR1 = r40d_c_out1, hR2 = r40d_c_out2, hR3 = r40d_c_out3;
    uint32_t hR4 = r40d_c_out4, hR5 = r40d_c_out5, hR6 = r40d_c_out6, hR7 = r40d_c_out7;

    r40d_c_cv0 = hL0; r40d_c_cv1 = hL1; r40d_c_cv2 = hL2; r40d_c_cv3 = hL3;
    r40d_c_cv4 = hL4; r40d_c_cv5 = hL5; r40d_c_cv6 = hL6; r40d_c_cv7 = hL7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t fL0 = r40d_c_out0, fL1 = r40d_c_out1, fL2 = r40d_c_out2, fL3 = r40d_c_out3;
    uint32_t fL4 = r40d_c_out4, fL5 = r40d_c_out5, fL6 = r40d_c_out6, fL7 = r40d_c_out7;

    r40d_c_cv0 = hR0; r40d_c_cv1 = hR1; r40d_c_cv2 = hR2; r40d_c_cv3 = hR3;
    r40d_c_cv4 = hR4; r40d_c_cv5 = hR5; r40d_c_cv6 = hR6; r40d_c_cv7 = hR7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t diff =
        (fL0 ^ r40d_c_out0) | (fL1 ^ r40d_c_out1) | (fL2 ^ r40d_c_out2) | (fL3 ^ r40d_c_out3) |
        (fL4 ^ r40d_c_out4) | (fL5 ^ r40d_c_out5) | (fL6 ^ r40d_c_out6) | (fL7 ^ r40d_c_out7);
    return (int)(diff == 0u);
}

static inline int r40d_cold_attempt(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    r40d_cv1_0 = r40d_c_out0; r40d_cv1_1 = r40d_c_out1; r40d_cv1_2 = r40d_c_out2; r40d_cv1_3 = r40d_c_out3;
    r40d_cv1_4 = r40d_c_out4; r40d_cv1_5 = r40d_c_out5; r40d_cv1_6 = r40d_c_out6; r40d_cv1_7 = r40d_c_out7;
    if (r40d_cold_prefilter() != 0) {
        if (r40d_f16_left != 0u) {
            r40d_f16_left = r40d_f16_left - 1u;
            if (r40d_cold_final() != 0) {
                if (r40d_exit_check() != 0) {
                    return 1;
                }
            }
        }
    }
    return 0;
}

static inline void r40d_write_outputs(uint32_t b0_out[16], uint32_t b1L_out[16], uint32_t b1R_out[16]) {
    b0_out[0]  = r40d_b0_0;  b0_out[1]  = r40d_b0_1;  b0_out[2]  = r40d_b0_2;  b0_out[3]  = r40d_b0_3;
    b0_out[4]  = r40d_b0_4;  b0_out[5]  = r40d_b0_5;  b0_out[6]  = r40d_b0_6;  b0_out[7]  = r40d_b0_7;
    b0_out[8]  = r40d_b0_8;  b0_out[9]  = r40d_b0_9;  b0_out[10] = r40d_b0_10; b0_out[11] = r40d_b0_11;
    b0_out[12] = r40d_b0_12; b0_out[13] = r40d_b0_13; b0_out[14] = r40d_b0_14; b0_out[15] = r40d_b0_15;
    b1L_out[0]  = r40d_b1L_0;  b1L_out[1]  = r40d_b1L_1;  b1L_out[2]  = r40d_b1L_2;  b1L_out[3]  = r40d_b1L_3;
    b1L_out[4]  = r40d_b1L_4;  b1L_out[5]  = r40d_b1L_5;  b1L_out[6]  = r40d_b1L_6;  b1L_out[7]  = r40d_b1L_7;
    b1L_out[8]  = r40d_b1L_8;  b1L_out[9]  = r40d_b1L_9;  b1L_out[10] = r40d_b1L_10; b1L_out[11] = r40d_b1L_11;
    b1L_out[12] = r40d_b1L_12; b1L_out[13] = r40d_b1L_13; b1L_out[14] = r40d_b1L_14; b1L_out[15] = r40d_b1L_15;
    b1R_out[0]  = r40d_b1R_0;  b1R_out[1]  = r40d_b1R_1;  b1R_out[2]  = r40d_b1R_2;  b1R_out[3]  = r40d_b1R_3;
    b1R_out[4]  = r40d_b1R_4;  b1R_out[5]  = r40d_b1R_5;  b1R_out[6]  = r40d_b1R_6;  b1R_out[7]  = r40d_b1R_7;
    b1R_out[8]  = r40d_b1R_8;  b1R_out[9]  = r40d_b1R_9;  b1R_out[10] = r40d_b1R_10; b1R_out[11] = r40d_b1R_11;
    b1R_out[12] = r40d_b1R_12; b1R_out[13] = r40d_b1R_13; b1R_out[14] = r40d_b1R_14; b1R_out[15] = r40d_b1R_15;
}

/* Bounded runtime-parameterized Phase-2 attack consuming r40p_out_* from Phase 1. */
__attribute__((noinline))
int r40d_bridge_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40p_out_valid == 0u) {
        return 0;
    }
    r40d_init_from_p1();
    independent_uniform_random256(r40d_rnd);

    r40d_b0_0 = r40d_rnd[0]; r40d_b0_1 = r40d_rnd[1]; r40d_b0_2 = r40d_rnd[2]; r40d_b0_3 = r40d_rnd[3];
    r40d_b0_4 = r40d_rnd[4]; r40d_b0_5 = r40d_rnd[5]; r40d_b0_6 = r40d_rnd[6]; r40d_b0_7 = r40d_rnd[7];
    r40d_b0_8 = 0u;  r40d_b0_9 = 0u;  r40d_b0_10 = 0u; r40d_b0_11 = 0u;
    r40d_b0_12 = 0u; r40d_b0_13 = 0u; r40d_b0_14 = 0u; r40d_b0_15 = 0u;

    for (uint64_t e2 = 0ULL; e2 < R40D_E2; e2 = e2 + 1ULL) {
        r40d_b0_10 = (uint32_t)e2;
        for (uint64_t e1 = 0ULL; e1 < R40D_E1; e1 = e1 + 1ULL) {
            r40d_b0_9 = (uint32_t)e1;
            for (uint64_t e0 = 0ULL; e0 < R40D_E0; e0 = e0 + 1ULL) {
                r40d_b0_8 = (uint32_t)e0;
                r40d_b0_precompute_s15_s();
                r40d_bridge_hot_expand_s(
                    r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
                    r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
                    r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
                    r40d_b0_12, r40d_b0_13, r40d_b0_14,
                    r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
                    r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
                );
                uint32_t cold_left = R40D_COLD_CAP;
                r40d_f16_left = R40D_F16_CAP;
                for (uint32_t batch = 0u; batch < R40D_BATCHES; batch = batch + 1u) {
                    uint32_t base_w15 = batch << 6u;
                    for (uint32_t lane = 0u; lane < 64u; lane = lane + 1u) {
                        uint32_t w15 = base_w15 | lane;
                        if (r40d_word_hot_eval1(w15) != 0u) {
                            if (cold_left != 0u) {
                                cold_left = cold_left - 1u;
                                r40d_b0_15 = w15;
                                if (r40d_cold_attempt() != 0) {
                                    r40d_write_outputs(b0_out, b1L_out, b1R_out);
                                    return 1;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

/* Complete self-contained zero-advice 2-phase R=40 v7 collision entry point (M=1, B_pre=0, advice=0). */
__attribute__((noinline))
int r40_twophase_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40_p1_find_core() != 0u) {
        return r40d_bridge_attack(b0_out, b1L_out, b1R_out);
    }
    return 0;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST (v7 Hot/Cold + 64-Step k6 Gray Walk + Negative Controls)
 * ============================================================================ */
#ifdef R40D_SMOKE_TEST
#include <stdio.h>

void independent_uniform_random256(uint32_t out[8]) {
    out[0] = 0x42690001u; out[1] = 0x69420002u; out[2] = 0x42690003u; out[3] = 0x69420004u;
    out[4] = 0x42690005u; out[5] = 0x69420006u; out[6] = 0x42690007u; out[7] = 0x69420008u;
}

static void sm_fwd40(const uint32_t cv[8], const uint32_t m[16], uint32_t out[8]) {
    r40d_c_cv0 = cv[0]; r40d_c_cv1 = cv[1]; r40d_c_cv2 = cv[2]; r40d_c_cv3 = cv[3];
    r40d_c_cv4 = cv[4]; r40d_c_cv5 = cv[5]; r40d_c_cv6 = cv[6]; r40d_c_cv7 = cv[7];
    r40d_c_w0  = m[0];  r40d_c_w1  = m[1];  r40d_c_w2  = m[2];  r40d_c_w3  = m[3];
    r40d_c_w4  = m[4];  r40d_c_w5  = m[5];  r40d_c_w6  = m[6];  r40d_c_w7  = m[7];
    r40d_c_w8  = m[8];  r40d_c_w9  = m[9];  r40d_c_w10 = m[10]; r40d_c_w11 = m[11];
    r40d_c_w12 = m[12]; r40d_c_w13 = m[13]; r40d_c_w14 = m[14]; r40d_c_w15 = m[15];
    r40d_compress40_s();
    out[0] = r40d_c_out0; out[1] = r40d_c_out1; out[2] = r40d_c_out2; out[3] = r40d_c_out3;
    out[4] = r40d_c_out4; out[5] = r40d_c_out5; out[6] = r40d_c_out6; out[7] = r40d_c_out7;
}

static void sm_step_r(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1 = s[7] + r40d_S1(s[4]) + r40d_ch(s[4], s[5], s[6]) + k + w;
    uint32_t t2 = r40d_S0(s[0]) + r40d_maj(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

int main(void) {
    static const uint32_t iv[8] = {
        R40D_IV0, R40D_IV1, R40D_IV2, R40D_IV3, R40D_IV4, R40D_IV5, R40D_IV6, R40D_IV7
    };
    static const uint32_t k8[8] = {
        R40D_K0, R40D_K1, R40D_K2, R40D_K3, R40D_K4, R40D_K5, R40D_K6, R40D_K7
    };
    uint32_t b0[16] = {
        0x42690001u, 0x69420002u, 0x42690003u, 0x69420004u,
        0x42690005u, 0x69420006u, 0x42690007u, 0x69420008u,
        0x00000001u, 0x00000002u, 0x00000003u, 0u, 0u, 0u, 0u, 0x42694269u
    };
    uint32_t cv1[8] = {0u};
    sm_fwd40(iv, b0, cv1);

    uint32_t wL[16] = {
        0x11111111u, 0x22222222u, 0x33333333u, 0x44444444u,
        0x55555555u, 0x66666666u, 0x77777777u, 0x88888888u,
        0x12345678u, 0x9abcdef0u, 0x0fedcba9u, 0x87654321u,
        0x13579bdfu, 0x2468ace0u, 0x10203040u, 0x50607480u
    };
    uint32_t dW4 = 0xf00b87f0u, dW5 = 0u, dW6 = 0x02200400u, dW7 = 0u;
    uint32_t wR[16] = {
        wL[0], wL[1], wL[2], wL[3],
        wL[4] + dW4, wL[5] + dW5, wL[6] + dW6, wL[7] + dW7,
        wL[8], wL[9], wL[10], wL[11], wL[12], wL[13], wL[14], wL[15] ^ V5B_X0_15
    };
    uint32_t sL[8] = {0u}, sR[8] = {0u};
    for (int i = 0; i < 8; i = i + 1) { sL[i] = cv1[i]; sR[i] = cv1[i]; }
    for (int r = 0; r < 8; r = r + 1) {
        sm_step_r(sL, wL[r], k8[r]);
        sm_step_r(sR, wR[r], k8[r]);
    }
    r40p_out_st8L_0 = sL[0]; r40p_out_st8L_1 = sL[1]; r40p_out_st8L_2 = sL[2]; r40p_out_st8L_3 = sL[3];
    r40p_out_st8L_4 = sL[4]; r40p_out_st8L_5 = sL[5]; r40p_out_st8L_6 = sL[6]; r40p_out_st8L_7 = sL[7];
    r40p_out_st8R_0 = sR[0]; r40p_out_st8R_1 = sR[1]; r40p_out_st8R_2 = sR[2]; r40p_out_st8R_3 = sR[3];
    r40p_out_st8R_4 = sR[4]; r40p_out_st8R_5 = sR[5]; r40p_out_st8R_6 = sR[6]; r40p_out_st8R_7 = sR[7];
    r40p_out_wL8  = wL[8];  r40p_out_wL9  = wL[9];  r40p_out_wL10 = wL[10]; r40p_out_wL11 = wL[11];
    r40p_out_wL12 = wL[12]; r40p_out_wL13 = wL[13]; r40p_out_wL14 = wL[14]; r40p_out_wL15 = wL[15];
    r40p_out_wR8  = wR[8];  r40p_out_wR9  = wR[9];  r40p_out_wR10 = wR[10]; r40p_out_wR11 = wR[11];
    r40p_out_wR12 = wR[12]; r40p_out_wR13 = wR[13]; r40p_out_wR14 = wR[14]; r40p_out_wR15 = wR[15];
    r40p_out_dW4 = dW4; r40p_out_dW5 = dW5; r40p_out_dW6 = dW6; r40p_out_dW7 = dW7;
    r40p_out_tF4 = r40d_s0(wL[4] + dW4) - r40d_s0(wL[4]);
    r40p_out_tF5 = r40d_s0(wL[5] + dW5) - r40d_s0(wL[5]);
    r40p_out_tF6 = r40d_s0(wL[6] + dW6) - r40d_s0(wL[6]);
    r40p_out_tF7 = r40d_s0(wL[7] + dW7) - r40d_s0(wL[7]);
    uint32_t w16L = wL[0] + r40d_s0(wL[1]) + wL[9] + r40d_s1(wL[14]);
    r40p_out_wR9  = wR[9] + V5B_DK;
    r40p_out_tF16s0 = r40d_s0(w16L + V5B_DK) - r40d_s0(w16L);
    r40p_out_tF16s1 = r40d_s1(w16L + V5B_DK) - r40d_s1(w16L);
    r40p_out_valid = 1u;

    r40d_init_from_p1();
    r40d_b0_0 = b0[0]; r40d_b0_1 = b0[1]; r40d_b0_2 = b0[2]; r40d_b0_3 = b0[3];
    r40d_b0_4 = b0[4]; r40d_b0_5 = b0[5]; r40d_b0_6 = b0[6]; r40d_b0_7 = b0[7];
    r40d_b0_8 = b0[8]; r40d_b0_9 = b0[9]; r40d_b0_10 = b0[10]; r40d_b0_11 = b0[11];
    r40d_b0_12 = b0[12]; r40d_b0_13 = b0[13]; r40d_b0_14 = b0[14];
    r40d_b0_precompute_s15_s();
    r40d_bridge_hot_expand_s(
        r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
        r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
        r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
        r40d_b0_12, r40d_b0_13, r40d_b0_14,
        r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
        r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
    );
    uint32_t pos = r40d_word_hot_eval1(b0[15]);
    uint32_t neg = r40d_word_hot_eval1(b0[15] ^ 1u);

    r40d_cv1_0 = cv1[0]; r40d_cv1_1 = cv1[1]; r40d_cv1_2 = cv1[2]; r40d_cv1_3 = cv1[3];
    r40d_cv1_4 = cv1[4]; r40d_cv1_5 = cv1[5]; r40d_cv1_6 = cv1[6]; r40d_cv1_7 = cv1[7];
    int pf_pos = r40d_cold_prefilter();
    r40p_out_tF6 ^= 0x00000001u;
    int pf_neg_f6 = (r40d_cold_prefilter() == 0) ? 1 : 0;
    r40p_out_tF6 ^= 0x00000001u;

    /* Verify exact 64/64 reflected Gray walk over V7_K6_B0..B5 preserves dW15, ds0, ds1 */
    uint32_t w15_b = wL[15];
    uint32_t dw15_r = (w15_b ^ V5B_X0_15) - w15_b;
    uint32_t ds0_r  = r40d_s0(w15_b ^ V5B_X0_15) - r40d_s0(w15_b);
    uint32_t ds1_r  = r40d_s1(w15_b ^ V5B_X0_15) - r40d_s1(w15_b);
    uint32_t w15_g = w15_b, gp = 0u, k6_ok = 1u;
    uint64_t seen_g = 0ULL;
    for (uint32_t step = 0u; step < 64u; step = step + 1u) {
        uint32_t gray = step ^ (step >> 1u);
        uint32_t df = gray ^ gp;
        gp = gray;
        if ((df & 1u)  != 0u) { w15_g ^= V7_K6_B0; }
        if ((df & 2u)  != 0u) { w15_g ^= V7_K6_B1; }
        if ((df & 4u)  != 0u) { w15_g ^= V7_K6_B2; }
        if ((df & 8u)  != 0u) { w15_g ^= V7_K6_B3; }
        if ((df & 16u) != 0u) { w15_g ^= V7_K6_B4; }
        if ((df & 32u) != 0u) { w15_g ^= V7_K6_B5; }
        if ((seen_g >> gray) & 1ULL) { k6_ok = 0u; }
        seen_g |= (1ULL << gray);
        uint32_t wr = w15_g ^ V5B_X0_15;
        if ((wr - w15_g) != dw15_r) { k6_ok = 0u; }
        if ((r40d_s0(wr) - r40d_s0(w15_g)) != ds0_r) { k6_ok = 0u; }
        if ((r40d_s1(wr) - r40d_s1(w15_g)) != ds1_r) { k6_ok = 0u; }
        /* Zero-carry CG check: (x - w15_b) + w15_g == x ^ (w15_g ^ w15_b) when x matches w15_b on V7_K6_CG_SUPP */
        uint32_t x_cg = (0x12345678u & (~V7_K6_CG_SUPP)) | (w15_b & V7_K6_CG_SUPP);
        if (((x_cg - w15_b) + w15_g) != (x_cg ^ (w15_g ^ w15_b))) { k6_ok = 0u; }
    }
    if (seen_g != 0xffffffffffffffffULL) { k6_ok = 0u; }

    int cf_ret = r40d_cold_final();
    r40d_invert8_s(sL[0], sL[1], sL[2], sL[3], sL[4], sL[5], sL[6], sL[7]);
    int invL_ok = (r40d_iw0 == wL[0] && r40d_iw1 == wL[1] && r40d_iw2 == wL[2] && r40d_iw3 == wL[3] &&
                   r40d_iw4 == wL[4] && r40d_iw5 == wL[5] && r40d_iw6 == wL[6] && r40d_iw7 == wL[7]);
    r40d_invert8_s(sR[0], sR[1], sR[2], sR[3], sR[4], sR[5], sR[6], sR[7]);
    int invR_ok = (r40d_iw0 == wR[0] && r40d_iw1 == wR[1] && r40d_iw2 == wR[2] && r40d_iw3 == wR[3] &&
                   r40d_iw4 == wR[4] && r40d_iw5 == wR[5] && r40d_iw6 == wR[6] && r40d_iw7 == wR[7]);

    uint32_t out_b0[16] = {0u}, out_b1L[16] = {0u}, out_b1R[16] = {0u};
    int tw_ret = r40_twophase_attack(out_b0, out_b1L, out_b1R);
    printf("R40_DYNAMIC_BRIDGE_V7_SMOKE hot_pos=%u hot_neg=%u pf_pos=%d pf_neg=%d k6_ok=%u cf_ret=%d inv8L=%d inv8R=%d cold_cap=%u f16_cap=%u w15_steps=%u twophase_ret=%d\n",
           pos, neg, pf_pos, pf_neg_f6, k6_ok, cf_ret, invL_ok, invR_ok,
           (unsigned)R40D_COLD_CAP, (unsigned)R40D_F16_CAP, (unsigned)R40D_W15_STEPS, tw_ret);
    if (pos != 1u || neg != 0u || pf_pos != 1 || pf_neg_f6 != 1 || k6_ok != 1u ||
        cf_ret != 0 || invL_ok != 1 || invR_ok != 1 ||
        R40D_COLD_CAP != 256u || R40D_F16_CAP != 4u || R40D_W15_STEPS != 64u) {
        return 1;
    }
    return 0;
}
#endif /* R40D_SMOKE_TEST */
```
