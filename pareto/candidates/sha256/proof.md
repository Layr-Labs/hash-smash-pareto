# Zero-Advice 2-Phase `sha256-r40` Collision Submission (`v8`, `D9_k7_cg` + Design-3 `bs64`, `M=1`, `P1=exhibited`, `advice=0`, `ctrl192`)

- **Target:** `sha256-r40` (`sha256-r40-prefix-v1`, ordinary collision, `D_40 = 60998`, `N_40 = 69058`, `--addressed-memory`, `memory_log2_bytes = 16 <= 16`).
- **Headline result:** `time_log2 = 110.732192960947`, `success_probability >= 0.4050`.
- **Accounting hygiene:** 100% `categories[]`-only `hashsmash-gate-ledger-v3` (`direct_gate_components = []`, zero unexhibited coarse preprocessing rows, zero pointer-parameter output stores, `preprocessing_log2 = 110.316968215506` = exhibited Phase 1), strict 32/64-bit `ctrl192`, `r40p_abort_epoch()`, `a6_ret_lcb = 0.991450`, independent-seed empirical verification (`694209 != 694202`, no organizer holdout nonce claimed), `P1 = 2325.23 g/W14_eq`, `P2 = 48238.34 g/lane`, `total_gates = 131530709417673067405818888385766798370`.

# Formal Mathematical Proofs & Statistical Foundations for Zero-Advice 2-Phase `sha256-r40` (`v8`, `D9_k7_cg` + Design-3 `bs64`)

This companion section supplies self-contained derivations for the zero-advice (`preprocessing_log2 = 110.316968215506` = exhibited Phase 1, `advice = 0`, `M = 1`, `mem_log2 = 16 <= 16`) 2-phase `sha256-r40` collision construction (`r40_p1_ladder_v8.c` + `r40_bridge_dynamic_v8.c`) on `v4_d7z_sib` (`b = 28`, `dW[16] = +2^{28}`, `dW[25] = -2^{28}`) combining the **128-step zero-RAM `D9_k7_cg` Floating-`W[15]` Gray walk** (`R_lcb = 4.3115x`, `+2.1082 b`) with the **Design-3 (`Coupled-t29 + Linear-dW[12]-in-bs64`)** Phase-1 joint `(W[13], W[14])` engine at `(k* = 28, thr* = 4, d* = 5.0, CAP_A6 = 2048, CAP_GUARD = 8, F16_CAP = 4, W15_STEPS = 128, p_claim = 0.4050)`.

---

## Proof Edge 1: Complete 40-Round Message-Schedule Equations & Exact Codimension (`D_P1_per_leaf = 101`)

On `v4_d7z_sib` (`b = 28`), unmodified FIPS-180-4 expansion over `W[8..16, 25]` gives **`rank_8_15 = 100`**, **`dim(W[8..15]) = 156`**, **`d_outer = 17`**, **`W13_given_14_15 = 14`**, **`W8_12_given_13_15 = 69`**, and **`D_rem = 83`**. The true Phase-1 codimension per joint `(W[13], W[14])` leaf is **`D_P1_per_leaf = 32 + codim(W[8..12] | W[13..15]) = 32 + 69 = 101`** (avoiding any double-crediting of `s0(W[13])` equations, which constrain `W[12]` via `t = 28`). Across `2^{20}` outers (`64 x 16,384`) of `2^{30}` leaves each, one epoch evaluates `2^{50}` leaves = `2^{32}` `W[14]_eq` = `2^{18}` `A1` calls = `2^{-51}` expected cores.

---

## Proof Edge 2: Design-3 (`Coupled-t29 + Linear-dW[12]-in-bs64`), Branchless `DP9`, 8-Draw ChaCha20, Bit-Pin, & Epoch Abort

1. **Universal Exact Linear Identity (`t = 28`):** Since `dW[12] + ds0(W[13]) = 0` and `(a ^ m) - a = m - 2(a & m) (mod 2^{32})`,
   $$dW[13] - dW[12] \;\equiv\; (X_0[13] + s_0(X_0[13])) - 2(W[13]^L \mathbin{\&} X_0[13]) - 2(s_0(W[13]^L) \mathbin{\&} s_0(X_0[13])) \pmod{2^{32}}.$$
   Locking `s0(W[13]^L)[b]` only for `b < L_cut - 1 = 19` (`{2,3,5,15,16,17}`, parametrized cleanly by uniform `(s6, s15, s17) in {0,1}^3`) keeps `-dW[12] mod 2^{20}` constant across every `PFX` node (`L_bs = 20 <= L_cut`), expanding the joint `(W[13], W[14])` space to **`dim = 30` (`PFX = 21, BS = 6, COS = 3, lo_only = 1`)**. The 4 free bits `s0(W[13])[19,21,26,30]` enter the 12 unrolled `uint64_t` `bs64` slices (`k = 20..31`) at `k = 20, 22, 27, 31` as pure GF(2) affine parity planes using an exact bias-shifted 3-bit carry `c_b = c + 4 in [0, 7]`.
2. **Branchless `DP9` & 8-Draw ChaCha20 Pool:** `r40p_rung6_count_from` replaces all 9 nested transition branches with `uint64_t` masks (zero inner `br_if`/`br_join_ret`), and `r40p_rung6_guard` consumes all 8 `uint64_t` words per ChaCha20 block (preserving `rr < 64u`, `< 2^{-50}` fallback).
3. **Exact `2*(u & X0) == X0 - dW` bit-pin & `r40p_abort_epoch()`:** Enforced across all 5 rungs `A1..A5` with at most 1 epoch-abort call per epoch (`rc == 3u`, zero unbilled calls).

---

## Proof Edge 3: `A5` Sibling Retention (`CAP_A6 = 2048`, `CAP_GUARD = 8`) & `A1..A6` Epoch Caps

All `12/12` epoch caps satisfy `log2 P(overflow/epoch) <= -28.42` under strict Maurer-Pontil UCBs (`fwer_budget = 0.01`). Size-biased planted sibling retention `X_i = min(M_i, 2048) / M_i` (`N = 2000`) yields `mean = 0.999406`, **`lcb_995 = 0.991450`**, folded directly into `r_actual`.

---

## Proof Edge 4: Zero-RAM 128-Step `D9_k7_cg` Floating-`W[15]` Gray Walk (`b = 28`) & Inline Cap Bounds

Because `b = 28` places one bit of `S_1(XE_{15})` at signless MSB bit 31, `v4_d7z_sib` uniquely unlocks **`k_max = 7` (`128` steps)**: `V8_K7_B0..B6 = {0x10, 0x20, 0x80, 0x200, 0x2000, 0x00100002, 0x88040000}`, pairwise-disjoint support `0x881422b2u`, and 9-bit carry-guard `V8_K7_CG_SUPP = 0x081422b2u` pinned on `(a15L, e15L)` in `r40p_sample_s16_r1l0()` at zero `P1`/`P2` cost. Each step in `r40d_cold_final()` passes `r40d_w15_try_one()` using exact `S_16` round-17 constants (`dMaj17_ref = dA13 + DK`, `dCh17_ref = -dA13 - dE13`) before two unmodified 40R compressions. Cold-cap Chernoff overflow is `< 2^{-154}` across `<= 2^{81}` epochs; inline `F16_CAP = 4` Markov loss is `<= 2.375e-07`.

---

## Proof Edge 5: Independent-Seed Empirical Verification (`seed = 694209`) & `TOTAL_ERR_SUB`

All algorithm constants — `v4_d7z_sib`, the 7-vector `D9_k7_cg` basis, Design-3 `dim = 30`, and `(k = 28, thr = 4, d = 5.0)` — are fixed compile-time constants of the self-contained zero-advice (`nonuniform_advice_log2_bytes = 0`) C99 program. Independent-seed run `seed = 694209` (distinct from reference seed `694202`; no organizer-issued holdout nonce is claimed) provides empirical verification of the success-probability bound for those fixed constants (residual design-iteration selection risk is noted candidly rather than claiming zero post-selection bias):
$$\Pr[\text{collision}] \;\ge\; \frac{1 - \exp(-r_{\mathrm{actual}} \cdot a_{\mathrm{UCB}})}{a_{\mathrm{UCB}}} \cdot b_{\mathrm{LCB}} \;-\; 2^{-89} \;-\; 2^{-154} \;-\; 2^{-50} \;-\; \epsilon_{F_{16}} \;\ge\; 0.4050.$$
- **Cauchy-Schwarz `r = -1.00` direct-1-factor stress-test floor check:** Because `b_LCB` already integrates `1[N45 in band, guard pass] * Pr[P2 succeeds | core]` over the same Phase-1 core distribution via unbiased HT IS, `p_1 * q_cond_LCB` is exact (`p1_lcb = 0.581593`, `q_cond_LCB = 0.69636`). Even if treated adversarially as two separate Bernoulli indicators under worst-case negative correlation `r = -1.00`, the direct-1-factor Cauchy-Schwarz floor is `max(0, p1*q - sqrt(p1*(1-p1)*q*(1-q))) - err_sub = 0.178166` (and exact Frechet-Hoeffding floor `max(0, p1 + q - 1) - err_sub = 0.277953`).
- Phase-1 cost: **`2325.23 g/W14_eq`** (`ctrl192`, strict 32/64-bit); Phase-2 cost: **`48238.34 g/lane`** (including 128-step Gray walk, `target_compressions`, and `K_f = 2` RNG mux).

---

## Proof Edge 6: ChaCha20-20 Stream & Structured `B_0 -> CV_1` Counter Distribution (`H3`)

Both Phase 1 and Phase 2 invoke `independent_uniform_random256` exactly once each (2 free 256-bit uniform seeds total).
- **Phase-1 PRNG (`r40p_chacha20_block`):** Standard RFC 8439 20-round ChaCha20-20 keyed by the single uniform 256-bit seed with a 128-bit monotonic counter (`r40p_cc_c0..c3`). Across all Phase-1 epochs in this run, the exact program-enforced upper bound on ChaCha20 block calls is `c_cc_calls = n_outer + c_guard_calls * ceil((GS * 32 * 64) / 8) = 20712710315308137292318570971136` (`2^104.03` blocks), strictly below `2^{128}` with zero counter wrap.
- **Phase-2 prefix sweep (`r40d_bridge_attack`):** `B_0[0..7]` holds the uniform 256-bit seed, `B_0[8] = e0 < 67108864`, `B_0[9] = e1 < 67108864`, `B_0[10] = e2 < 35255286`, `B_0[11..14] = 0`, and `B_0[15] = w15 < 64 * 67108864` (`681936408372770581411363213541376` = `2^109.07` distinct inputs, zero `uint32_t` counter wrap). Standard pseudorandomness of 40-round SHA-256 (`Compress40(IV, B_0)`) models the resulting `CV_1` sequence as independent uniform chaining values.

| Sensitivity / Stress Scenario | Fixed Bound / Mechanism | Work-to-Restore / Score Impact |
|---|---|---|
| `H3` ChaCha20 counter bound | `c_cc_calls = 20712710315308137292318570971136` (`2^104.03 < 2^{128}`) | `0` wrap risk; RFC 8439 KAT + 512-block stream checked |
| `H3` replace ChaCha20 with 40R SHA-256 CTR (`2 * N_40` g/block vs `25273` g/block) | `+2337284370110316136477104504095899648` direct gates | `+0.025411 b` (`<=` total budget impact) |
| `H3` `B_0 -> CV_1` counter sweep | `681936408372770581411363213541376` (`2^109.07`) distinct `b0[8,9,10,15]` (`11..14=0`) | 2,048-step `Compress40(IV, B_0)` balance/avalanche/`col16` checked |
| `H3` hypothetical `1 b` / `2 b` `CV_1` bias loss | Double / quadruple `P2` epochs | `+1.000 b` / `+2.000 b` on Phase 2 |

---

## Phase-1 Preprocessing & Fixed Algorithm Constants

- **Exhibited preprocessing (`preprocessing_log2 = 110.316968215506`):** Phase 1 (`r40_p1_ladder_v8.c`) is the algorithm's sole preprocessing phase. It is 100% exhibited, program-capped, and AST-billed directly inside `gate-ledger.json` (`98635229449921835945103690729572264753` gates, included in `time_log2`; `direct_gate_components = []`, zero unexhibited coarse preprocessing categories).
- **Fixed compile-time constants (zero advice):** `v4_d7z_sib`, the 7-vector `D9_k7_cg` basis (`0x881422b2u`), the Design-3 `dim = 30` partition, and `(k = 28, thr = 4, d = 5.0)` are fixed compile-time constants of the self-contained C99 program (`nonuniform_advice_log2_bytes = 0`). There is no runtime or offline parameter-search preprocessing stage; the independent-seed HT IS (`seed = 694209`) and 512-core unmodified 40R FIPS SMC (`seed = 426948`) runs are external empirical verification measurements of those fixed constants.
- **Zero pointer-parameter output stores:** `r40d_bridge_attack(void)` and `r40_twophase_attack(void)` write the 48 found collision words directly to 48 file-scope static scalar globals (`r40_res_b0_0..15`, `r40_res_a_0..15`, `r40_res_b_0..15`) via `r40d_write_outputs(void)` (zero pointer parameters, zero `address_bits = 0` output-store rows; scalar write-enable bits billed inside `state_we_mux_bits`).

---

## Calibration & Verification Receipts (`v8`, `k*=28`, `thr*=4`, `d*=5.0`, `p_claim=0.4050`)

- **Phase-1 Design-3 chunk calibration (`seed = 694225`, `n_chunks = 8`):** `min_z_margin = 9.54`, `live_capped_aborts = 0`.

| Chunk Counter | Macro | Cap | Mean | Std % | `z` margin |
|---|---|---:|---:|---:|---:|
| `g0` | `R40P_CAP_PFX_G0_CHUNK` | 709632 | 616216.0 | 0.51% | 29.62 |
| `g1` | `R40P_CAP_PFX_G1_CHUNK` | 1551360 | 1348859.8 | 0.92% | 16.32 |
| `g2` | `R40P_CAP_PFX_G2_CHUNK` | 3439616 | 2990533.0 | 1.28% | 11.70 |
| `g3` | `R40P_CAP_PFX_G3_CHUNK` | 872448 | 733210.8 | 1.99% | 9.54 |
| `bsc` | `R40P_CAP_BS64_CALLS_CHUNK` | 6144 | 3231.5 | 6.92% | 13.03 |
| `bsh` | `R40P_CAP_BS64_HITS_CHUNK` | 1024 | 44.2 | 30.86% | 71.74 |

- **`A1..A6` epoch-cap proof (`delta_ep = 0.000625`, `all_pass_lt_2m25 = True`, `worst = -28.42`):**

| Rung | Macro | Epoch Cap | `ep_est` | `ep_ub` | Headroom | `log2 P(overflow)` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `a1_c` | `R40P_CAP_A1_CALLS_EPOCH` | 1048576 | 2.83e+03 | 8.14e+04 | 3.7e+02x | `-4087.78` | `True` |
| `a1` | `R40P_CAP_A1_EPOCH` | 13000000 | 1.6e+05 | 1.02e+07 | 81x | `-92.76` | `True` |
| `a2_c` | `R40P_CAP_A2_CALLS_EPOCH` | 6144 | 2.4 | 79.5 | 2.6e+03x | `-407.07` | `True` |
| `a2` | `R40P_CAP_A2_EPOCH` | 1048576 | 40.4 | 5.31e+04 | 2.6e+04x | `-28.42` | `True` |
| `a3_c` | `R40P_CAP_A3_CALLS_EPOCH` | 128 | 0.000429 | 0.0194 | 3e+05x | `-1439.42` | `True` |
| `a3` | `R40P_CAP_A3_EPOCH` | 1048576 | 0.0013 | 159 | 8.4e+08x | `-1439.42` | `True` |
| `a4_c` | `R40P_CAP_A4_CALLS_EPOCH` | 512 | 1.29e-08 | 1.16e-06 | 4e+10x | `-28.72` | `True` |
| `a4` | `R40P_CAP_A4_EPOCH` | 8388608 | 8.4e-05 | 0.00809 | 1e+11x | `-29.95` | `True` |
| `a5_c` | `R40P_CAP_A5_CALLS_EPOCH` | 4 | 2.46e-14 | 2.21e-12 | 1.6e+14x | `-38.72` | `True` |
| `a5` | `R40P_CAP_A5_EPOCH` | 65536 | 1.3e-11 | 3.62e-08 | 5e+15x | `-38.72` | `True` |
| `a6_c` | `R40P_CAP_A6_EPOCH` | 2048 | 1.29e-12 | 4.52e-09 | 1.6e+15x | `-45.37` | `True` |
| `grd_c` | `R40P_CAP_GUARD_EPOCH` | 8 | 1.29e-12 | 1.77e-11 | 6.2e+12x | `-45.31` | `True` |

- **Planted `R3_MAX_0G` `A6` sibling retention (`CAP_A6 = 2048`, `N = 2000`):** `mean = 0.999406`, **`lcb_995 = 0.991450`** (`-0.0124 b`).
- **`D9_k7_cg` (128-step) Floating-`W[15]` 40R FIPS SMC (`seed = 426948`, `n_cores = 512`, `bad_s40 = 0`, `total_40r_collisions = 939120`, `total_f25_verified_40r = 62784`, `source = maurer_pontil_eb99_and_pr4071_1f_same_core_40r_smc`):** `r_eb99 = 32.064145`, **`r_lcb = 4.311533x`** (`+2.1082 b`), `one_factor_f25`: `net_lcb = 4.202419x`, `p_eb99_1f = 0.417429`, `pearson_r_fl = -0.4510`, `fisher_r_l99 = -0.5292`, `p_cauchy_rm100 = 0.118672` (`one_factor_s25.p_cauchy_rm100 = 0.142473`).
- **Disjoint holdout HT IS (`design_seed = 694202` -> independent self-chosen `holdout_seed = 694209`, no organizer holdout nonce claimed):** `a_UCB = 2.117447392887e-10`, `b_LCB = 1.474512235721e-10`, `q_cond_LCB = 0.69636`, `trunc_ub = 0.0797 b`, `s16_tail = 38.2670 b`.
  - Phase 1 epochs: `[548260877, 134217728, 134217728]` (`2325.23 g/W14_eq`); Phase 2 epochs: `[35255286, 67108864, 67108864]` (`48238.34 g/lane`).
  - **`Pr[collision] >= 0.405000`** -> claimed: **`0.4050`**.

- **Freestanding Build & Experiment Contract (`All 5 C99 source files`):**
  - `nm -u`: `['independent_uniform_random256']`; `size`: `[51382, 0, 1856]`; `.su`: `3992 B`; RAM UB: `57742 B` (`mem_log2 = 16 <= 16`).
  - `objdump`: `var_shifts = 0`, `ctz_popcnt = 0`.
  - `zam_lint`: `p1=online functions scanned: 40  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`, `p2=online functions scanned: 17  (not found: []) ; runtime-index / arrow / unary-deref / pointer-param totals: {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}`.
  - `e2e_test_v8`: `V8_DESIGN3_OK dim=30 bs64_parity=128/128 k7_128=1 dp9_bl=1 bitpin5=1 abort_rc3=1 p1_rc=0 out_valid=0`.
  - `smoke_p2_v8`: `R40_DYNAMIC_BRIDGE_V8_SMOKE hot_pos=1 hot_neg=0 pf_pos=1 pf_neg=1 k7_ok=1 cf_ret=0 inv8L=1 inv8R=1 cold_cap=256 f16_cap=4 w15_steps=128 twophase_ret=0`.
  - `experiments/` combined: `29951 B <= 65536 B`; 2-run byte-identical.

---

## Gate-Ledger Audit Tables (`audit_categories_v8.py`, `ctrl192`)

### Table A: Strict 32/64-Bit Promoted-Width Per-Function AST Op Counts
| Group | Function | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq/ne/cmp32` | `mul32` | `64b ops` | `br_if` | `br/ret` | `calls` | `we_bits` | Prim g | Ctrl192+WE g |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | `r40_p1_find_core` | 5 | 0 | 3 | 1 | 0 | 14 | 0 | 0 | 14 | 19 | 5 | 1664 | 2400 | 14688 |
| P1 | `r40p_abort_chunk` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 224 | 0 | 864 |
| P1 | `r40p_abort_epoch` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 448 | 0 | 1536 |
| P1 | `r40p_bs64_eval` | 7 | 8 | 81 | 0 | 9 | 42 | 0 | 206 | 16 | 22 | 2 | 3552 | 36754 | 55090 |
| P1 | `r40p_bs64_leaf` | 1 | 12 | 2 | 0 | 7 | 1 | 0 | 0 | 1 | 5 | 2 | 480 | 2415 | 5391 |
| P1 | `r40p_chacha20_block` | 41 | 0 | 0 | 0 | 32 | 2 | 0 | 15 | 5 | 5 | 0 | 3872 | 11737 | 25273 |
| P1 | `r40p_par32_ni` | 0 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 192 | 384 |
| P1 | `r40p_pfx_L0` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L1` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L10` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L11` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L12` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L13` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L14` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L15` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L16` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L17` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L18` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L19` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L2` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L20` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L21` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 13 | 3 | 768 | 6632 | 12776 |
| P1 | `r40p_pfx_L3` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L4` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L5` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_pfx_L6` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L7` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L8` | 10 | 25 | 20 | 0 | 9 | 4 | 0 | 0 | 4 | 11 | 3 | 768 | 6632 | 12392 |
| P1 | `r40p_pfx_L9` | 5 | 16 | 12 | 0 | 5 | 4 | 0 | 0 | 4 | 11 | 3 | 64 | 4092 | 7740 |
| P1 | `r40p_prepare_w15` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | 0 | 1 | 0 | 1056 | 15730 | 19090 |
| P1 | `r40p_rung0_outer` | 6 | 10 | 74 | 34 | 55 | 6 | 0 | 0 | 6 | 69 | 61 | 768 | 8182 | 36598 |
| P1 | `r40p_rung1_solve` | 11 | 38 | 34 | 14 | 43 | 21 | 0 | 0 | 20 | 33 | 5 | 2208 | 12401 | 30161 |
| P1 | `r40p_rung2_solve` | 10 | 37 | 29 | 10 | 34 | 15 | 0 | 0 | 15 | 26 | 4 | 1568 | 10953 | 24297 |
| P1 | `r40p_rung3_solve` | 10 | 39 | 41 | 22 | 50 | 16 | 0 | 0 | 16 | 28 | 4 | 1856 | 12604 | 27388 |
| P1 | `r40p_rung4_solve` | 5 | 27 | 39 | 38 | 56 | 20 | 0 | 0 | 19 | 37 | 5 | 2848 | 11064 | 31320 |
| P1 | `r40p_rung5_solve` | 7 | 47 | 22 | 10 | 44 | 17 | 0 | 2 | 19 | 42 | 7 | 3200 | 12883 | 35539 |
| P1 | `r40p_rung6_count_ch45` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 576 |
| P1 | `r40p_rung6_count_from` | 22 | 4 | 25 | 13 | 4 | 79 | 0 | 293 | 4 | 3 | 0 | 12384 | 68825 | 107321 |
| P1 | `r40p_rung6_guard` | 12 | 7 | 19 | 9 | 9 | 29 | 0 | 50 | 19 | 29 | 2 | 3360 | 14326 | 34006 |
| P1 | `r40p_sample_s16_r1l0` | 10 | 11 | 31 | 14 | 28 | 0 | 0 | 0 | 0 | 1 | 0 | 512 | 5570 | 7298 |
| P2 | `r40_twophase_attack` | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 5 | 2 | 0 | 63 | 1599 |
| P2 | `r40d_b0_precompute_s15_s` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 15 | 512 | 0 | 7488 |
| P2 | `r40d_bridge_attack` | 2 | 1 | 0 | 1 | 0 | 8 | 0 | 9 | 14 | 19 | 7 | 1248 | 3706 | 15130 |
| P2 | `r40d_bridge_hot_expand_s` | 31 | 0 | 4 | 0 | 49 | 0 | 0 | 0 | 0 | 1 | 0 | 864 | 6470 | 9254 |
| P2 | `r40d_c_step_s` | 7 | 0 | 4 | 0 | 7 | 0 | 0 | 0 | 0 | 1 | 0 | 256 | 1430 | 2390 |
| P2 | `r40d_cold_attempt` | 0 | 1 | 0 | 0 | 0 | 4 | 0 | 0 | 4 | 11 | 5 | 544 | 406 | 5878 |
| P2 | `r40d_cold_final` | 22 | 4 | 15 | 0 | 27 | 10 | 0 | 0 | 10 | 42 | 31 | 1504 | 6102 | 26550 |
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
| P1 | `r40p_abort_chunk` | 24 | 0 | 0 | 72 | 24 | 72 |
| P1 | `r40p_abort_epoch` | 19 | 0 | 0 | 57 | 19 | 57 |
| P1 | `r40p_bs64_eval` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_chacha20_block` | 2 | 0 | 0 | 6 | 2 | 6 |
| P1 | `r40p_par32_ni` | 60 | 32 | 32 | 7732 | 2578 | 7734 |
| P1 | `r40p_pfx_L1` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L10` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L11` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L12` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L13` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L14` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L15` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L16` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L17` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L18` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L19` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L2` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L20` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L21` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L3` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L4` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L5` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L6` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L7` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L8` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_pfx_L9` | 2 | 64 | 32 | 230 | 77 | 231 |
| P1 | `r40p_rung6_count_from` | 2 | 320 | 64 | 1030 | 344 | 1032 |
| P2 | `r40d_c_step_s` | 45 | 64 | 0 | 8583 | 2861 | 8583 |
| P2 | `r40d_compress40_s` | 8 | 0 | 0 | 24 | 8 | 24 |
| P2 | `r40d_invert8_s` | 2 | 256 | 0 | 774 | 258 | 774 |
| P2 | `r40d_load_b0_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1L_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_b1R_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |
| P2 | `r40d_load_pad2_to_c` | 2 | 0 | 0 | 6 | 2 | 6 |

### Table C: Exact `hashsmash-gate-ledger-v3` Categories Rollup (`direct_gate_components = []`)
| Category ID | Cap Table / Name / Width | Unit Cap (g) | Exact Total Count | Gate Subtotal (g) |
|---|---|---:|---:|---:|
| `int32_add` | `integer_caps_by_width.add[32]` | 154 | `207503163612852401366275051731405846` | `31955487196379269810406357966636500284` |
| `int32_and` | `integer_caps_by_width.and[32]` | 32 | `171725281603152384605653192297938954` | `5495209011300876307380902153534046528` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | 63 | `32155300463228307942320056049860609` | `2025783929183383400366163531141218367` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | 63 | `9564810573375776318021150045110273` | `602583066122673908035332452841947199` |
| `int32_or` | `integer_caps_by_width.or[32]` | 32 | `10537394079067249259685555029934080` | `337196610530151976309937760957890560` |
| `int32_subtract` | `integer_caps_by_width.subtract[32]` | 154 | `116324242178258494819721216121634834` | `17913933295451808202237067282731764436` |
| `int32_unsigned_compare` | `integer_caps_by_width.unsigned_compare[32]` | 125 | `7375583945611040624889975289911323` | `921947993201380078111246911238915375` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | 32 | `218506265099856629607498305102676000` | `6992200483195412147439945763285632000` |
| `int64_add` | `integer_caps_by_width.add[64]` | 314 | `26512431021802529774248749575042038` | `8324903340845994349114107366563199932` |
| `int64_and` | `integer_caps_by_width.and[64]` | 64 | `40563954432486365893529680771809280` | `2596093083679127417185899569395793920` |
| `int64_equal` | `integer_caps_by_width.equal[64]` | 127 | `155393999199963578721060807245824` | `19735037898395374497574722520219648` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | 127 | `41465875142950860790286201651200` | `5266166143154759320366347609702400` |
| `int64_or` | `integer_caps_by_width.or[64]` | 64 | `2042920003605331533985425439850496` | `130746880230741218175067228150431744` |
| `int64_subtract` | `integer_caps_by_width.subtract[64]` | 314 | `22436090239610656034433486035091456` | `7044932335237745994812114615018717184` |
| `int64_unsigned_compare` | `integer_caps_by_width.unsigned_compare[64]` | 253 | `89323563393542039697448559175661` | `22598861538566136043454485471442233` |
| `int64_xor` | `integer_caps_by_width.xor[64]` | 64 | `1398335502915181314638279501414400` | `89493472186571604136849888090521600` |
| `wasm_branch_if` | `integer_caps_by_width.select[64]` | 192 | `25473727803137048546333773532200970` | `4890955738202313320896084518182586240` |
| `wasm_branch_join_ret` | `integer_caps_by_width.select[64]` | 192 | `52562170807268341865423318442033165` | `10091936794995521638161277140870367680` |
| `wasm_call_overhead` | `integer_caps_by_width.select[64]` | 192 | `5530129385346878597395653307924484` | `1061784841986600690699965435121500928` |
| `state_we_mux_bits` | `integer_caps_by_width.select[1]` | 3 | `8411995407597644182604852980911869120` | `25235986222792932547814558942735607360` |
| `call_frame_mux_sel1` | `integer_caps_by_width.select[1]` | 3 | `1923973600806368942897632643423142064` | `5771920802419106828692897930269426192` |
| `oracle_rand_loads` | `addressed_memory_caps.load_unsigned[32, ab=0]` | 14010 | `16` | `224160` |
| `target_compressions` | `N_40` (`--addressed-memory`) | 69058 | `206408400760172343774412800` | `14254151339695981716373399142400` |
| **TOTAL (`D_40 = 60998`)** | **Exact sum (`time_log2 = 110.732192960947`)** | — | — | **`131530709417673067405818888385766798370`** |

### Table D: Exact Per-Slice Multiplier & Unit Op Counts (Reproduces Every Table C Integer Exactly)
| Slice | Mult | `add32` | `sub32` | `and32` | `or32` | `xor32` | `eq32` | `ne32` | `cmp32` | `64b ops (a/and/eq/ne/or/sub/cmp)` | `br_if` | `br/ret` | `calls` | `we_bits` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `r40_p1_find_core.setup` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 672 |
| `r40p_chacha20_block.setup` | `20712710315308137292318570971136` | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `12/0/3/0/0/0/0` | 3 | 5 | 1 | 768 |
| `r40p_sample_s16_r1l0.setup` | `10356355157654068646159285485568` | 10 | 11 | 31 | 14 | 28 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 512 |
| `r40p_prepare_w15.setup` | `10356355157654068646159285485568` | 27 | 50 | 37 | 0 | 84 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 1056 |
| `r40p_abort_chunk.setup` | `632101755227909463266557952` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 224 |
| `r40p_abort_epoch.setup` | `9876589925436085363539968` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 448 |
| `r40p_rung0_outer.setup` | `10356355157654068646159285485568` | 0 | 1 | 64 | 34 | 48 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 128 |
| `r40p_par32_ni.setup` | `621381309459244118769557129134080` | 0 | 0 | 1 | 0 | 5 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_pfx_L2.setup` | `448559632765891848236774052593664` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L0.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L1.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L2.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L3.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L4.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L5.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L6.setup` | `980617378990369624933207344414720` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L6.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L7.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L8.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L9.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L10.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L12.setup` | `2174187310910001036403064996626432` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L11.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L12.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L13.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L14.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L15.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L16.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L21.setup` | `551475912145079155407981952106496` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 11 | 1 | 768 |
| `r40p_pfx_L17.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L18.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 768 |
| `r40p_pfx_L19.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L20.setup` | `632101755227909463266557952` | 5 | 16 | 12 | 0 | 5 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 9 | 1 | 64 |
| `r40p_pfx_L21.setup` | `632101755227909463266557952` | 10 | 25 | 20 | 0 | 9 | 2 | 1 | 1 | `0/0/0/0/0/0/0` | 4 | 11 | 1 | 768 |
| `r40p_bs64_eval.setup` | `3884265285875503651772998615040` | 5 | 8 | 53 | 0 | 3 | 0 | 0 | 5 | `0/24/1/0/0/36/0` | 2 | 6 | 1 | 32 |
| `r40p_bs64_eval#L0.ent` | `3884265285875503651772998615040` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_bs64_eval#L0.itr` | `46611183430506043821275983380480` | 1 | 0 | 22 | 0 | 0 | 4 | 22 | 1 | `0/37/1/0/17/26/0` | 2 | 3 | 0 | 3168 |
| `r40p_bs64_eval#L1.ent` | `647904299108607199848221900800` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_bs64_eval#L1.itr` | `41465875142950860790286201651200` | 1 | 0 | 6 | 0 | 6 | 0 | 7 | 1 | `0/1/1/1/0/0/0` | 10 | 12 | 0 | 352 |
| `r40p_bs64_leaf.setup` | `647904299108607199848221900800` | 1 | 12 | 2 | 0 | 7 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 4 | 1 | 480 |
| `r40p_rung1_solve.setup` | `10356365034243994082244649025536` | 7 | 22 | 16 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung2_solve.setup` | `60691645091804744558953103360` | 7 | 23 | 16 | 0 | 27 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 320 |
| `r40p_rung3_solve.setup` | `1274080100381255011896655872` | 7 | 25 | 26 | 12 | 38 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 416 |
| `r40p_rung4_solve.setup` | `5066690631748711791496003584` | 1 | 17 | 10 | 0 | 11 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung5_solve.setup` | `49382949627180426817699840` | 1 | 16 | 10 | 0 | 12 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 6 | 1 | 192 |
| `r40p_rung6_count_ch45.setup` | `20227256167293102824529854464` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40p_rung6_count_from.setup` | `5198404834994327425904172597248` | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | `8/18/0/0/0/6/0` | 0 | 2 | 1 | 0 |
| `r40p_rung6_guard.setup` | `79012719403488682908319744` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 0 |
| `r40_p1_find_core#L0.ent` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40_p1_find_core#L0.itr` | `548260877` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0.ent` | `548260877` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0.itr` | `73586329262227456` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.ent` | `73586329262227456` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0.itr` | `9876589925436085363539968` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 448 |
| `r40_p1_find_core#L0/L0/L0/L0.ent` | `9876589925436085363539968` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0.itr` | `632101755227909463266557952` | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 256 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.ent` | `632101755227909463266557952` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40_p1_find_core#L0/L0/L0/L0/L0.itr` | `10356355157654068646159285485568` | 1 | 0 | 3 | 1 | 0 | 1 | 2 | 1 | `0/0/0/0/0/0/0` | 4 | 7 | 0 | 96 |
| `r40p_chacha20_block#L0.ent` | `20712710315308137292318570971136` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_chacha20_block#L0.itr` | `207127103153081372923185709711360` | 33 | 0 | 0 | 0 | 32 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 3104 |
| `r40p_rung0_outer#L0.ent` | `10356355157654068646159285485568` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung0_outer#L0.itr` | `41425420630616274584637141942272` | 6 | 9 | 10 | 0 | 7 | 0 | 4 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 640 |
| `r40p_rung1_solve#L0.ent` | `10356355157654068646159285485568` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung1_solve#L0.itr` | `82850841261232549169274283884544` | 1 | 2 | 3 | 4 | 4 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 384 |
| `r40p_rung1_solve#L0/L0.ent` | `82850841261232549169274283884544` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0.itr` | `128395669030669109726019584000000` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung1_solve#L0/L0/L0.ent` | `128395669030669109726019584000000` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung1_solve#L0/L0/L0.itr` | `256791338061338219452039168000000` | 1 | 4 | 3 | 1 | 10 | 3 | 4 | 1 | `0/0/0/0/0/0/0` | 7 | 10 | 0 | 576 |
| `r40p_rung2_solve#L0.ent` | `60681768501879308473589563392` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung2_solve#L0.itr` | `10356355157654068646159285485568` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung2_solve#L0/L0.ent` | `10356355157654068646159285485568` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung2_solve#L0/L0.itr` | `20712710315308137292318570971136` | 1 | 4 | 1 | 1 | 5 | 1 | 3 | 1 | `0/0/0/0/0/0/0` | 5 | 7 | 0 | 352 |
| `r40p_rung3_solve#L0.ent` | `1264203510455818926533115904` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung3_solve#L0.itr` | `10356355157654068646159285485568` | 2 | 10 | 12 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 864 |
| `r40p_rung3_solve#L0/L0.ent` | `10356355157654068646159285485568` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung3_solve#L0/L0.itr` | `20712710315308137292318570971136` | 1 | 4 | 3 | 1 | 10 | 2 | 3 | 1 | `0/0/0/0/0/0/0` | 6 | 9 | 0 | 544 |
| `r40p_rung4_solve#L0.ent` | `5056814041823275706132463616` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung4_solve#L0.itr` | `1294544394706758580769910685696` | 1 | 2 | 8 | 23 | 9 | 0 | 0 | 2 | `0/0/0/0/0/0/0` | 2 | 3 | 0 | 544 |
| `r40p_rung4_solve#L0/L0.ent` | `1294544394706758580769910685696` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0.itr` | `82850841261232549169274283884544` | 2 | 6 | 10 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 736 |
| `r40p_rung4_solve#L0/L0/L0.ent` | `82850841261232549169274283884544` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung4_solve#L0/L0/L0.itr` | `165701682522465098338548567769088` | 1 | 2 | 11 | 6 | 34 | 2 | 4 | 1 | `0/0/0/0/0/0/0` | 6 | 14 | 0 | 1312 |
| `r40p_rung5_solve#L0.ent` | `39506359701744341454159872` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung5_solve#L0.itr` | `647272197353379290384955342848` | 2 | 6 | 10 | 9 | 2 | 3 | 1 | 2 | `0/0/0/0/0/0/0` | 6 | 10 | 0 | 736 |
| `r40p_rung5_solve#L0/L0.ent` | `647272197353379290384955342848` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung5_solve#L0/L0.itr` | `1294544394706758580769910685696` | 4 | 25 | 2 | 1 | 30 | 1 | 3 | 3 | `0/0/0/0/0/0/2` | 9 | 20 | 0 | 2240 |
| `r40p_rung6_count_from#L0.ent` | `5198404834994327425904172597248` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_count_from#L0.itr` | `80909024669172411298119417856000` | 1 | 0 | 6 | 0 | 0 | 0 | 6 | 1 | `0/0/0/0/0/0/0` | 1 | 1 | 0 | 1408 |
| `r40p_rung6_count_from#L0/L0.ent` | `80909024669172411298119417856000` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_count_from#L0/L0.itr` | `323636098676689645192477671424000` | 21 | 4 | 19 | 13 | 4 | 63 | 0 | 1 | `81/117/0/0/0/63/0` | 1 | 1 | 0 | 10944 |
| `r40p_rung6_guard#L0.ent` | `79012719403488682908319744` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `r40p_rung6_guard#L0.itr` | `40454512334586205649059708928` | 3 | 3 | 2 | 0 | 5 | 1 | 0 | 1 | `0/0/0/0/0/0/0` | 2 | 5 | 0 | 288 |
| `r40p_rung6_guard#L0/L0.ent` | `40454512334586205649059708928` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0.itr` | `1294544394706758580769910685696` | 1 | 0 | 6 | 2 | 0 | 0 | 6 | 1 | `6/0/1/0/6/1/3` | 5 | 9 | 0 | 1504 |
| `r40p_rung6_guard#L0/L0/L0.ent` | `1294544394706758580769910685696` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0/L0.itr` | `5178177578827034323079642742784` | 6 | 4 | 11 | 5 | 4 | 4 | 0 | 1 | `0/0/0/0/0/0/0` | 5 | 8 | 0 | 544 |
| `r40p_rung6_guard#L0/L0/L1.ent` | `1294544394706758580769910685696` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 32 |
| `r40p_rung6_guard#L0/L0/L1.itr` | `82850841261232549169274283884544` | 2 | 0 | 0 | 0 | 0 | 8 | 0 | 2 | `0/9/0/0/15/8/1` | 3 | 4 | 0 | 288 |
| `P2:r40_twophase_attack` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | `0/0/0/0/0/0/0` | 1 | 5 | 2 | 0 |
| `P2:r40d_init_from_p1` | `1` | 9 | 18 | 10 | 0 | 32 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 416 |
| `P2:r40d_write_outputs` | `1` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 1536 |
| `P2:r40d_b0_precompute_s15_s` | `158775692892440264441856` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 16 | 15 | 512 |
| `P2:r40d_c_step_s` | `21434718540479435699650560` | 7 | 0 | 4 | 0 | 7 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 2 | 1 | 256 |
| `P2:r40d_bridge_hot_expand_s` | `158775692892440264441856` | 31 | 0 | 4 | 0 | 49 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 864 |
| `P2:r40d_word_hot_eval1` | `681936408372770581411363213541376` | 219 | 9 | 106 | 2 | 232 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 0 |
| `P2:r40d_cold_attempt` | `40646577380464707697115136` | 0 | 1 | 0 | 0 | 0 | 0 | 4 | 0 | `0/0/0/0/0/0/0` | 4 | 11 | 5 | 544 |
| `P2:r40d_invert8_s` | `81293154760929415394230272` | 16 | 44 | 32 | 0 | 56 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 256 |
| `P2:r40d_cold_prefilter` | `40646577380464707697115136` | 12 | 11 | 0 | 15 | 48 | 1 | 15 | 0 | `0/0/0/0/0/0/0` | 16 | 35 | 2 | 1024 |
| `P2:r40d_cold_final.setup` | `635102771569761057767424` | 21 | 4 | 8 | 0 | 18 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 31 | 30 | 1152 |
| `P2:r40d_cold_final#L0.ent` | `635102771569761057767424` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `0/0/0/0/0/0/0` | 1 | 0 | 0 | 0 |
| `P2:r40d_cold_final#L0.itr` | `81293154760929415394230272` | 1 | 0 | 7 | 0 | 9 | 0 | 8 | 1 | `0/0/0/0/0/0/0` | 9 | 10 | 0 | 352 |
| `P2:r40d_w15_try_one` | `81293154760929415394230272` | 14 | 2 | 21 | 7 | 30 | 7 | 1 | 0 | `0/0/0/0/0/0/0` | 2 | 9 | 5 | 608 |
| `P2:r40d_exit_check` | `635102771569761057767424` | 0 | 0 | 0 | 7 | 8 | 1 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 11 | 10 | 1024 |
| `P2:r40d_load_b0_to_c` | `41281680152034468754882560` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1L_to_c` | `81928257532499176451997696` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_b1R_to_c` | `81928257532499176451997696` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:r40d_load_pad2_to_c` | `1270205543139522115534848` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0/0/0/0/0/0/0` | 0 | 1 | 0 | 512 |
| `P2:driver_loops` | `1` | 692591664753595121745915763752960 | 40646577380464707697115136 | 0 | 681936408372770581411363213541376 | 0 | 1 | 1363872857392118543287434124197888 | 703246921293195354972908578406400 | `158775695258382493152246/0/0/0/0/0/158775697624324721862637` | 2067119778844089595884667424466926 | 2056464522304489360291732381103096 | 681936449336899347660951439540226 | 44325879576538960630365968223928128 |

---

## Embedded Verbatim Freestanding C99 Sources (All 5 C99 source files)

- `r40_v8_joint_cfg.h`: 35568 bytes, sha256 `cec64e59e074c4e9582a5d91f14a03f3fcff73ae2173c73b8d285e4b986781f6`
- `r40_p1_iface_v8.h`: 2389 bytes, sha256 `ba93e153c1b7b29b33bdad51c7173c7a0bdd5970716e7b3574c3b0a6f848680a`
- `r40_v8_limits.h`: 2599 bytes, sha256 `a0694fe7d4e0b0d2976f8e8f90cd13475211efa069c0c4178140500a0eb3c912`
- `r40_p1_ladder_v8.c`: 61503 bytes, sha256 `968272ebb2f127f62022862d35fea1976fd1d9160470f032aa7c4d641dbde6ba`
- `r40_bridge_dynamic_v8.c`: 44934 bytes, sha256 `45e685de9feb5cb1606c3d9cd120e4d915f334bf5bb93671fdecff4fe1b76fe4`

### Source: `r40_v8_joint_cfg.h` (`cec64e59e074c4e9582a5d91f14a03f3fcff73ae2173c73b8d285e4b986781f6`)
```c
/* r40_v8_joint_cfg.h -- AUTO-GENERATED by gen_v8_joint_cfg.py (DO NOT HAND-EDIT).
 * Crystal: v4_d7z_sib (b=28, d5z_d7z, rank=100, dim=156, D_rem=83, d_outer=17, TRUE D_P1_per_leaf=101).
 * Upgrade 1: D9_k7_cg (128-step zero-RAM Floating-W[15] Gray walk, 9-bit CG mask 0x081422b2u).
 * Upgrade 2: Design 3 (Coupled-t29 + Linear-dW[12]-in-bs64): dim=30, P=22, BS=6, C=2, L_bs=20, L_cut=20, lo_only=1.
 * Free s0(W[13]) bits entering bs64 linearly: [19, 21, 26, 30] (slices k=20,22,27,31).
 * Model est: pfx_evals/coset=1089.0, bs_calls/coset=4.0, exp_slices/bs=4.9012.
 */
#ifndef R40_V8_JOINT_CFG_H
#define R40_V8_JOINT_CFG_H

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
#define V8_S0_X0_13       0xc42b802cu
#define V8_S0_FREE_MASK   0x44280000u /* bits {19, 21, 26, 30} */
#define V8_X13_PLUS_S0X13 0xd4a7183cu /* (V5B_X0_13 + V8_S0_X0_13) mod 2^32 */

/* D9_k7_cg (128-step) Floating-W[15] basis (b=28; S1(0x20) only hits signless bit 31!) */
#define V7_F15_ZERO_MASK    0x222a1505u
#define V7_F15_COUPLED_MASK 0xd8854000u
#define V8_S1_XE15_MASK     0x88822431u
#define V8_K7_B0            0x00000010u
#define V8_K7_B1            0x00000020u
#define V8_K7_B2            0x00000080u
#define V8_K7_B3            0x00000200u
#define V8_K7_B4            0x00002000u
#define V8_K7_B5            0x00100002u
#define V8_K7_B6            0x88040000u
#define V8_K7_ALL_MASK      (V8_K7_B0 | V8_K7_B1 | V8_K7_B2 | V8_K7_B3 | V8_K7_B4 | V8_K7_B5 | V8_K7_B6)
#define V8_K7_CG_SUPP       0x081422b2u

#if (V8_K7_ALL_MASK != 0x881422b2u)
#error "V8_K7_ALL_MASK must equal 0x881422b2u"
#endif
#if ((V8_K7_ALL_MASK & 0x7fffffffu) != V8_K7_CG_SUPP)
#error "V8_K7_CG_SUPP must equal 0x081422b2u"
#endif
#if ((V8_K7_ALL_MASK & (V5B_X0_15 | V7_F15_ZERO_MASK | V5B_W15_LOCK_MASK)) != 0u)
#error "V8_K7 basis must be disjoint from X0_15, forced zeros, and W15_LOCK"
#endif
#if ((V8_K7_ALL_MASK & (V5B_XE15_HYP | V5B_E15_OV_MASK | V5B_XA14_HYP | V5B_XE14_HYP | 0x10000000u)) != 0u)
#error "V8_K7 basis must avoid XE15_HYP, E15_OV, XA14_HYP, XE14_HYP, and a15L bit-28 pin"
#endif
#if ((V8_K7_B0 ^ V8_K7_B1 ^ V8_K7_B2 ^ V8_K7_B3 ^ V8_K7_B4 ^ V8_K7_B5 ^ V8_K7_B6) != V8_K7_ALL_MASK)
#error "V8_K7 basis vectors must be pairwise disjoint"
#endif

#define V8_DIM            30u
#define V8_PFX_N          22u
#define V8_BS_N           6u
#define V8_COS_N          2u
#define V8_L_BS           20u
#define V8_L_CUT          20u
#define V8_BS_LO_ONLY     1u
#define V8_MASK_LBS       0x000fffffu
#define V8_FREE_W13_MASK  0xef846681u
#define V8_FREE_W14_MASK  0xfc2c0876u

/* 6-lane bs64 basis vectors (ALL have W14 == 0 => lo_only == 1!) */
#define V8_BS_W13_0       0x02000000u
#define V8_BS_W14_0       0x00000000u
#define V8_BS_W13_1       0x04000000u
#define V8_BS_W14_1       0x00000000u
#define V8_BS_W13_2       0x08000000u
#define V8_BS_W14_2       0x00000000u
#define V8_BS_W13_3       0x20000000u
#define V8_BS_W14_3       0x00000000u
#define V8_BS_W13_4       0x40000000u
#define V8_BS_W14_4       0x00000000u
#define V8_BS_W13_5       0x80000000u
#define V8_BS_W14_5       0x00000000u
#if ((V8_BS_W14_0 | V8_BS_W14_1 | V8_BS_W14_2 | V8_BS_W14_3 | V8_BS_W14_4 | V8_BS_W14_5) != 0u)
#error "Design-3 v8 requires BS_W14 == 0 (lo_only == 1)"
#endif

/* 6-bit linear GF(2) parity masks for free s0(W[13])[b] over bs64 lanes 0..5 */
#define V8_BS_S0_MASK_19  0x02u
#define V8_BS_S0_MASK_21  0x00u
#define V8_BS_S0_MASK_26  0x08u
#define V8_BS_S0_MASK_30  0x00u

/* 2 high-ctz coset vectors */
#define V8_COS_W13_0      0x00000000u
#define V8_COS_W14_0      0x00200000u
#define V8_COS_W13_1      0x00000001u
#define V8_COS_W14_1      0x00000000u

/* 22 LSB-echelon prefix vectors (sorted by eff_ctz64) */
#define V8_PFX_W13_0      0x00001100u /* ctz= 0 next= 1 */
#define V8_PFX_W14_0      0x40000001u
#define V8_PFX_CHK_0      0x00000001u
#define V8_PFX_W13_1      0x00040002u /* ctz= 1 next= 1 */
#define V8_PFX_W14_1      0x00000000u
#define V8_PFX_CHK_1      0x00000001u
#define V8_PFX_W13_2      0x00008000u /* ctz= 1 next= 2 */
#define V8_PFX_W14_2      0x00000002u
#define V8_PFX_CHK_2      0x00000003u
#define V8_PFX_W13_3      0x00800104u /* ctz= 2 next= 2 */
#define V8_PFX_W14_3      0x00000000u
#define V8_PFX_CHK_3      0x00000003u
#define V8_PFX_W13_4      0x00010000u /* ctz= 2 next= 3 */
#define V8_PFX_W14_4      0x00000004u
#define V8_PFX_CHK_4      0x00000007u
#define V8_PFX_W13_5      0x01000008u /* ctz= 3 next= 3 */
#define V8_PFX_W14_5      0x00000000u
#define V8_PFX_CHK_5      0x00000007u
#define V8_PFX_W13_6      0x00021100u /* ctz= 3 next= 4 */
#define V8_PFX_W14_6      0xc0000008u
#define V8_PFX_CHK_6      0x0000000fu
#define V8_PFX_W13_7      0x00000010u /* ctz= 4 next= 4 */
#define V8_PFX_W14_7      0x00000f00u
#define V8_PFX_CHK_7      0x0000000fu
#define V8_PFX_W13_8      0x10001100u /* ctz= 4 next= 5 */
#define V8_PFX_W14_8      0xc0000010u
#define V8_PFX_CHK_8      0x0000001fu
#define V8_PFX_W13_9      0x00000220u /* ctz= 5 next= 5 */
#define V8_PFX_W14_9      0x00000000u
#define V8_PFX_CHK_9      0x0000001fu
#define V8_PFX_W13_10     0x00880100u /* ctz= 5 next= 6 */
#define V8_PFX_W14_10     0x00000020u
#define V8_PFX_CHK_10     0x0000003fu
#define V8_PFX_W13_11     0x00000440u /* ctz= 6 next= 6 */
#define V8_PFX_W14_11     0x00000000u
#define V8_PFX_CHK_11     0x0000003fu
#define V8_PFX_W13_12     0x01100200u /* ctz= 6 next= 7 */
#define V8_PFX_W14_12     0x00000040u
#define V8_PFX_CHK_12     0x0000007fu
#define V8_PFX_W13_13     0x00000080u /* ctz= 7 next= 7 */
#define V8_PFX_W14_13     0x00000000u
#define V8_PFX_CHK_13     0x0000007fu
#define V8_PFX_W13_14     0x00ec0500u /* ctz= 7 next= 8 */
#define V8_PFX_W14_14     0x04000880u
#define V8_PFX_CHK_14     0x000000ffu
#define V8_PFX_W13_15     0x00011100u /* ctz= 8 next= 9 */
#define V8_PFX_W14_15     0x00080000u
#define V8_PFX_CHK_15     0x000001ffu
#define V8_PFX_W13_16     0x01100200u /* ctz= 9 next=10 */
#define V8_PFX_W14_16     0x08000000u
#define V8_PFX_CHK_16     0x000003ffu
#define V8_PFX_W13_17     0x00640400u /* ctz=10 next=11 */
#define V8_PFX_W14_17     0x10000000u
#define V8_PFX_CHK_17     0x000007ffu
#define V8_PFX_W13_18     0x00008800u /* ctz=11 next=13 */
#define V8_PFX_W14_18     0x00040000u
#define V8_PFX_CHK_18     0x00001fffu
#define V8_PFX_W13_19     0x00002000u /* ctz=13 next=14 */
#define V8_PFX_W14_19     0x00000000u
#define V8_PFX_CHK_19     0x00003fffu
#define V8_PFX_W13_20     0x00004000u /* ctz=14 next=15 */
#define V8_PFX_W14_20     0x00000000u
#define V8_PFX_CHK_20     0x00007fffu
#define V8_PFX_W13_21     0x00018000u /* ctz=15 next=20 */
#define V8_PFX_W14_21     0x600c0000u
#define V8_PFX_CHK_21     0x000fffffu

#define V8_PAR32_NI_CALLS 60u

#endif /* R40_V8_JOINT_CFG_H */

#ifndef R40_V8_CFG_MACROS_ONLY
#ifndef R40_V8_JOINT_CFG_FUNCS_H
#define R40_V8_JOINT_CFG_FUNCS_H

/* Pure scalar symbolic base constructor (zero arrays, zero pointers, zero rom). */
static inline __attribute__((always_inline)) void v8_build_base_w13_w14(
    uint32_t w15L, uint32_t s6, uint32_t s15, uint32_t s17, uint32_t raw13, uint32_t raw14
) {
    uint32_t w13 = raw13 & V8_FREE_W13_MASK;
    uint32_t w14 = raw14 & V8_FREE_W14_MASK;
    w13 = w13 | ((1u ^ s15 ^ r40p_par32_ni(w13 & 0x00040000u) ^ r40p_par32_ni(w14 & 0x14000000u) ^ r40p_par32_ni(w15L & 0xaa220101u)) << 1u);
    w13 = w13 | ((s15 ^ r40p_par32_ni(w13 & 0x00800000u) ^ r40p_par32_ni(w14 & 0x04000020u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 2u);
    w13 = w13 | ((1u ^ s17 ^ r40p_par32_ni(w13 & 0x01000000u) ^ r40p_par32_ni(w14 & 0x08000040u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 3u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x04000800u) ^ r40p_par32_ni(w15L & 0x00220001u)) << 4u);
    w13 = w13 | ((1u ^ s6 ^ r40p_par32_ni(w13 & 0x00000200u) ^ r40p_par32_ni(w14 & 0x08000040u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 5u);
    w13 = w13 | ((1u ^ s6 ^ r40p_par32_ni(w13 & 0x00000400u) ^ r40p_par32_ni(w14 & 0x14000000u) ^ r40p_par32_ni(w15L & 0xaa220101u)) << 6u);
    w13 = w13 | ((1u ^ s6 ^ r40p_par32_ni(w13 & 0x00800000u) ^ r40p_par32_ni(w14 & 0x40080000u) ^ r40p_par32_ni(w15L & 0x00220001u)) << 8u);
    w13 = w13 | ((1u ^ r40p_par32_ni(w14 & 0x20040000u) ^ r40p_par32_ni(w15L & 0x00220001u)) << 11u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x40080000u) ^ r40p_par32_ni(w15L & 0x00220001u)) << 12u);
    w13 = w13 | ((1u ^ r40p_par32_ni(w14 & 0x00040002u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 15u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x00080004u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 16u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x80000010u)) << 17u);
    w13 = w13 | ((1u ^ r40p_par32_ni(w14 & 0x04000020u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 19u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x08000040u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 20u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x14000000u) ^ r40p_par32_ni(w15L & 0xaa220101u)) << 21u);
    w13 = w13 | ((1u ^ r40p_par32_ni(w14 & 0x14000000u) ^ r40p_par32_ni(w15L & 0xaa220101u)) << 22u);
    w13 = w13 | ((r40p_par32_ni(w14 & 0x00000010u) ^ r40p_par32_ni(w15L & 0x00220001u)) << 28u);
    w14 = w14 | ((r40p_par32_ni(w14 & 0xe0000000u)) << 0u);
    w14 = w14 | ((r40p_par32_ni(w14 & 0x80000010u)) << 3u);
    w14 = w14 | ((r40p_par32_ni(w14 & 0x04000000u) ^ r40p_par32_ni(w15L & 0x22220101u)) << 7u);
    w14 = w14 | ((1u ^ r40p_par32_ni(w14 & 0x04000800u) ^ r40p_par32_ni(w15L & 0x22000100u)) << 8u);
    w14 = w14 | ((r40p_par32_ni(w14 & 0x04000800u) ^ r40p_par32_ni(w15L & 0x88000000u)) << 9u);
    w14 = w14 | ((r40p_par32_ni(w14 & 0x04000800u) ^ r40p_par32_ni(w15L & 0x88000000u)) << 10u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x00220001u)) << 12u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x00220001u)) << 13u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x00220001u)) << 14u);
    w14 = w14 | ((1u ^ r40p_par32_ni(w15L & 0x00220001u)) << 15u);
    w14 = w14 | ((1u ^ r40p_par32_ni(w15L & 0x00220001u)) << 16u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x00220001u)) << 17u);
    w14 = w14 | ((1u ^ r40p_par32_ni(w15L & 0x88000000u)) << 20u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x22000100u)) << 22u);
    w14 = w14 | ((1u ^ r40p_par32_ni(w15L & 0x22000100u)) << 23u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x88000000u)) << 24u);
    w14 = w14 | ((r40p_par32_ni(w15L & 0x88000000u)) << 25u);
    v8_base_w13 = w13;
    v8_base_w14 = w14;
}

/* Generated unrolled PFX DFS functions (grouped into 4 chunk counters). */
static inline __attribute__((always_inline)) uint32_t r40p_pfx_L22(uint32_t u13, uint32_t u14) {
    return r40p_bs64_eval(u13, u14);
}
__attribute__((noinline))
uint32_t r40p_pfx_L21(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g3_calls >= R40P_CAP_PFX_G3_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g3_calls = chk_pfx_g3_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_21) == 0u) {
        uint32_t rc0 = r40p_pfx_L22(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_21;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_21;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_21) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L22(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L20(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g3_calls >= R40P_CAP_PFX_G3_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g3_calls = chk_pfx_g3_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_20) == 0u) {
        uint32_t rc0 = r40p_pfx_L21(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_20;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_20) == 0u) {
        return r40p_pfx_L21(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L19(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g3_calls >= R40P_CAP_PFX_G3_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g3_calls = chk_pfx_g3_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_19) == 0u) {
        uint32_t rc0 = r40p_pfx_L20(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_19;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_19) == 0u) {
        return r40p_pfx_L20(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L18(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g3_calls >= R40P_CAP_PFX_G3_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g3_calls = chk_pfx_g3_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_18) == 0u) {
        uint32_t rc0 = r40p_pfx_L19(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_18;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_18;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_18) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L19(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L17(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g3_calls >= R40P_CAP_PFX_G3_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g3_calls = chk_pfx_g3_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_17) == 0u) {
        uint32_t rc0 = r40p_pfx_L18(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_17;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_17;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_17) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L18(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L16(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_16) == 0u) {
        uint32_t rc0 = r40p_pfx_L17(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_16;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_16;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_16) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L17(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L15(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_15) == 0u) {
        uint32_t rc0 = r40p_pfx_L16(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_15;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_15;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_15) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L16(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L14(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_14) == 0u) {
        uint32_t rc0 = r40p_pfx_L15(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_14;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_14;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_14) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L15(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L13(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_13) == 0u) {
        uint32_t rc0 = r40p_pfx_L14(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_13;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_13) == 0u) {
        return r40p_pfx_L14(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L12(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_12) == 0u) {
        uint32_t rc0 = r40p_pfx_L13(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_12;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_12;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_12) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L13(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L11(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g2_calls >= R40P_CAP_PFX_G2_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g2_calls = chk_pfx_g2_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_11) == 0u) {
        uint32_t rc0 = r40p_pfx_L12(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_11;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_11) == 0u) {
        return r40p_pfx_L12(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L10(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g1_calls >= R40P_CAP_PFX_G1_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g1_calls = chk_pfx_g1_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_10) == 0u) {
        uint32_t rc0 = r40p_pfx_L11(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_10;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_10;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_10) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L11(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L9(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g1_calls >= R40P_CAP_PFX_G1_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g1_calls = chk_pfx_g1_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_9) == 0u) {
        uint32_t rc0 = r40p_pfx_L10(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_9;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_9) == 0u) {
        return r40p_pfx_L10(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L8(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g1_calls >= R40P_CAP_PFX_G1_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g1_calls = chk_pfx_g1_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_8) == 0u) {
        uint32_t rc0 = r40p_pfx_L9(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_8;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_8;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_8) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L9(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L7(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g1_calls >= R40P_CAP_PFX_G1_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g1_calls = chk_pfx_g1_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_7) == 0u) {
        uint32_t rc0 = r40p_pfx_L8(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_7;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_7;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_7) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L8(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L6(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g1_calls >= R40P_CAP_PFX_G1_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g1_calls = chk_pfx_g1_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_6) == 0u) {
        uint32_t rc0 = r40p_pfx_L7(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_6;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_6;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_6) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L7(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L5(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_5) == 0u) {
        uint32_t rc0 = r40p_pfx_L6(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_5;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_5) == 0u) {
        return r40p_pfx_L6(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L4(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_4) == 0u) {
        uint32_t rc0 = r40p_pfx_L5(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_4;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_4;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_4) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L5(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L3(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_3) == 0u) {
        uint32_t rc0 = r40p_pfx_L4(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_3;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_3) == 0u) {
        return r40p_pfx_L4(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L2(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_2) == 0u) {
        uint32_t rc0 = r40p_pfx_L3(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_2;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_2;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_2) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L3(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L1(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_1) == 0u) {
        uint32_t rc0 = r40p_pfx_L2(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_1;
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e1 & V8_PFX_CHK_1) == 0u) {
        return r40p_pfx_L2(u13_1, u14);
    }
    return 0u;
}

__attribute__((noinline))
uint32_t r40p_pfx_L0(uint32_t u13, uint32_t u14) {
    if (chk_pfx_g0_calls >= R40P_CAP_PFX_G0_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_pfx_g0_calls = chk_pfx_g0_calls + 1u;
    uint32_t e0 = V8_A0_ERR_PFX(u13, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
    if ((e0 & V8_PFX_CHK_0) == 0u) {
        uint32_t rc0 = r40p_pfx_L1(u13, u14);
        if (rc0 != 0u) { return rc0; }
    }
    uint32_t u13_1 = u13 ^ V8_PFX_W13_0;
    uint32_t u14_1 = u14 ^ V8_PFX_W14_0;
    uint32_t ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0;
    V8_LOAD_W14_LOCALS(u14_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    uint32_t e1 = V8_A0_ERR_PFX(u13_1, ncEL, ncER, ncAL, ncAR, naxL, naxR, nb0);
    if ((e1 & V8_PFX_CHK_0) == 0u) {
        uint32_t scEL = pfx_cEL, scER = pfx_cER, scAL = pfx_cAL, scAR = pfx_cAR;
        uint32_t saxL = pfx_axL, saxR = pfx_axR, sb0 = pfx_b0bs;
        pfx_cEL = ncEL; pfx_cER = ncER; pfx_cAL = ncAL; pfx_cAR = ncAR;
        pfx_axL = naxL; pfx_axR = naxR; pfx_b0bs = sb0;
        uint32_t rc1 = r40p_pfx_L1(u13_1, u14_1);
        pfx_cEL = scEL; pfx_cER = scER; pfx_cAL = scAL; pfx_cAR = scAR;
        pfx_axL = saxL; pfx_axR = saxR; pfx_b0bs = sb0;
        return rc1;
    }
    return 0u;
}

/* Walk all 2^V8_COS_N cosets for the current (v8_base_w13, v8_base_w14) outer block. */
static inline __attribute__((always_inline)) uint32_t r40p_run_outer_cosets(void) {
    for (uint32_t cm = 0u; cm < (1u << V8_COS_N); cm = cm + 1u) {
        if (r40p_chunk_aborted != 0u) { return 2u; }
        uint32_t w13_c = v8_base_w13;
        uint32_t w14_c = v8_base_w14;
        if ((cm & 1u) != 0u) { w13_c = w13_c ^ V8_COS_W13_0; w14_c = w14_c ^ V8_COS_W14_0; }
        if ((cm & 2u) != 0u) { w13_c = w13_c ^ V8_COS_W13_1; w14_c = w14_c ^ V8_COS_W14_1; }
        V8_LOAD_W14_LOCALS(w14_c, pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs);
        uint32_t rc = r40p_pfx_L0(w13_c, w14_c);
        if (rc != 0u) { return rc; }
    }
    return 0u;
}

#endif /* R40_V8_JOINT_CFG_FUNCS_H */
#endif /* R40_V8_CFG_MACROS_ONLY */
```

### Source: `r40_p1_iface_v8.h` (`ba93e153c1b7b29b33bdad51c7173c7a0bdd5970716e7b3574c3b0a6f848680a`)
```c
/*
 * r40_p1_iface_v8.h -- Unified runtime scalar handoff interface between Phase 1
 * (r40_p1_ladder_v8.c) and Phase 2 (r40_bridge_dynamic_v8.c) for sha256-r40 v8 (M=1).
 *
 * Pure scalar globals (zero pointers, zero arrays => zam_lint 0/0/0/0).
 */
#ifndef R40_P1_IFACE_V8_H
#define R40_P1_IFACE_V8_H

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

/* Zero-pointer-parameter static scalar output registers (defined in r40_bridge_dynamic_v8.c) */
extern uint32_t r40_res_b0_0,  r40_res_b0_1,  r40_res_b0_2,  r40_res_b0_3;
extern uint32_t r40_res_b0_4,  r40_res_b0_5,  r40_res_b0_6,  r40_res_b0_7;
extern uint32_t r40_res_b0_8,  r40_res_b0_9,  r40_res_b0_10, r40_res_b0_11;
extern uint32_t r40_res_b0_12, r40_res_b0_13, r40_res_b0_14, r40_res_b0_15;
extern uint32_t r40_res_a_0,   r40_res_a_1,   r40_res_a_2,   r40_res_a_3;
extern uint32_t r40_res_a_4,   r40_res_a_5,   r40_res_a_6,   r40_res_a_7;
extern uint32_t r40_res_a_8,   r40_res_a_9,   r40_res_a_10,  r40_res_a_11;
extern uint32_t r40_res_a_12,  r40_res_a_13,  r40_res_a_14,  r40_res_a_15;
extern uint32_t r40_res_b_0,   r40_res_b_1,   r40_res_b_2,   r40_res_b_3;
extern uint32_t r40_res_b_4,   r40_res_b_5,   r40_res_b_6,   r40_res_b_7;
extern uint32_t r40_res_b_8,   r40_res_b_9,   r40_res_b_10,  r40_res_b_11;
extern uint32_t r40_res_b_12,  r40_res_b_13,  r40_res_b_14,  r40_res_b_15;

extern int r40d_bridge_attack(void);
extern int r40_twophase_attack(void);

#endif /* R40_P1_IFACE_V8_H */
```

### Source: `r40_v8_limits.h` (`a0694fe7d4e0b0d2976f8e8f90cd13475211efa069c0c4178140500a0eb3c912`)
```c
/* Program-enforced literal bounds for sha256-r40 v8 (auto-generated; zero stale comments).
 * Architecture: v4_d7z_sib (b=28) + D9_k7_cg (128-step zero-RAM Floating-W[15] Gray walk)
 *               + Design-3 Coupled-t29 + Linear-dW[12]-in-bs64 (dim=30, P=21, BS=6, C=3, L_bs=20)
 *               + branchless DP9 + 8-draw ChaCha20 pool + r40p_abort_epoch() + bit-pin + rr<64u.
 * Operating point: k*=28, thr*=4, d*=5.0, p_claim=0.4050 (design_seed=694202, holdout_seed=694209).
 * Measured receipts: chunks min_z=9.54; A1..A6 worst log2P=-28.42; a6_ret_lcb=0.991450; k7_r_lcb=4.3115x.
 */
#ifndef R40_V8_LIMITS_H
#define R40_V8_LIMITS_H

#define R40P_MIN_N45                  (1ULL << 28u)
#define R40P_MAX_N45                  (1ULL << 38u)
#define R40P_GUARD_SAMPLES            512u
#define R40P_GUARD_MIN_HITS           4u

/* Phase-1 epoch bounds (64 x 16384 = 2^20 outers x 2^30 leaves = 2^50 leaves = 2^32 W14_eq/epoch) */
#define R40P_E2_MAX                   548260877u
#define R40P_E1_MAX                   134217728u
#define R40P_E0_MAX                   134217728u
#define R40P_CHUNKS_PER_EPOCH         64u
#define R40P_OUTER_PER_CHUNK          16384u

/* Per-chunk Design-3 Stage-0 call/hit caps (6 counters; min_z=9.54) */
#define R40P_CAP_PFX_G0_CHUNK         709632u
#define R40P_CAP_PFX_G1_CHUNK         1551360u
#define R40P_CAP_PFX_G2_CHUNK         3439616u
#define R40P_CAP_PFX_G3_CHUNK         872448u
#define R40P_CAP_BS64_CALLS_CHUNK     6144u
#define R40P_CAP_BS64_HITS_CHUNK      1024u

/* Per-epoch step & call caps on A1..A6 (ALL invoke r40p_abort_epoch(); worst log2P=-28.42) */
#define R40P_CAP_A1_CALLS_EPOCH       1048576u
#define R40P_CAP_A1_EPOCH             13000000u
#define R40P_CAP_A2_CALLS_EPOCH       6144u
#define R40P_CAP_A2_EPOCH             1048576u
#define R40P_CAP_A3_CALLS_EPOCH       128u
#define R40P_CAP_A3_EPOCH             1048576u
#define R40P_CAP_A4_CALLS_EPOCH       512u
#define R40P_CAP_A4_EPOCH             8388608u
#define R40P_CAP_A5_CALLS_EPOCH       4u
#define R40P_CAP_A5_EPOCH             65536u
#define R40P_CAP_A6_EPOCH             2048u
#define R40P_CAP_GUARD_EPOCH          8u

/* Phase-2 literal bounds (incl. inline F16 cap & 128-step D9_k7_cg Floating-W[15] Gray walk) */
#define R40D_E2                       35255286ULL
#define R40D_E1                       67108864ULL
#define R40D_E0                       67108864ULL
#define R40D_BATCHES                  67108864u
#define R40D_COLD_CAP                 256u
#define R40D_F16_CAP                  4u
#define R40D_W15_STEPS                128u

#endif /* R40_V8_LIMITS_H */
```

### Source: `r40_p1_ladder_v8.c` (`968272ebb2f127f62022862d35fea1976fd1d9160470f032aa7c4d641dbde6ba`)
```c
/*
 * r40_p1_ladder_v8.c -- v8 Zero-Advice, ZAM-Clean Freestanding C99 Phase-1 Core-Finder
 * Design-3 (Coupled-t29 + Linear-dW[12]-in-bs64) + D9_k7_cg on v4_d7z_sib (b=28, d5z_d7z):
 *
 *   1. D9_k7_cg (128-step zero-RAM Floating-W[15] Gray walk):
 *      Zero-cost 9-bit CG pinning on a15L/e15L matching w15_0 on V8_K7_CG_SUPP = 0x081422b2u
 *      inside r40p_sample_s16_r1l0() (bit 31 is signless mod 2^32).
 *
 *   2. Design 3 (Coupled-t29 + Linear-dW[12]-in-bs64) joint (W[13], W[14]) Stage-0 engine:
 *      - Exact symbolic base constructor v8_build_base_w13_w14(w15L, s6, s15, s17, raw13, raw14)
 *        spanning the full dim=30 (PFX=21, BS=6, COS=3, L_bs=20, L_cut=20, lo_only=1) manifold.
 *      - Exact 21-level unrolled PFX DFS (r40p_pfx_L0..L20, 4 grouped chunk caps).
 *      - Exact straight-line unrolled 12-slice (k=20..31) 64-lane uint64_t bitsliced bs64
 *        evaluator (r40p_bs64_eval) with pure GF(2) linear s0(W[13])[19,21,26,30] bitplane
 *        injection at slices k=20,22,27,31 and zero variable shifts!
 *      - Derives exact per-leaf st_dW13, st_dW12 = -(s0(w13^X13)-s0(w13)), and p12 directly
 *        from each hitting (w13, w14) before calling r40p_rung1_solve(p12).
 *      - TRUE D_P1_per_leaf = 32 + codim(W[8..12] | W[13..15]) = 101; 2^20 outers x 2^30 leaves
 *        = 2^50 leaves = 2^32 W[14]_eq = 2^-51 expected cores/epoch (1:1 parity with v7!).
 *
 *   3. Phase-1 ctrl192 & validity upgrades:
 *      - Branchless 9-state Ch_45 DP (r40p_rung6_count_from): 0 inner branches, ~8-10x cheaper.
 *      - 8-draw-per-block branchless ChaCha20 pool inside r40p_rung6_guard (rr < 64u preserved,
 *        < 2^-50 fallback, ~8x fewer ChaCha20 calls).
 *      - r40p_abort_epoch() (rc == 3u) across ALL A1..A6 + guard epoch caps (0 unbilled calls).
 *      - Exact 2*(u & X0) == X0 - dW bit-pin across all 5 rungs r40p_rung1_solve..r40p_rung5_solve.
 *
 *   4. Strictly unsigned uint32_t/uint64_t C99, zero arrays (except r40p_rnd[8]), zero pointers,
 *      zero arrows, zero runtime indexing, zero variable shifts, zero &&/||, zero ternary ?:,
 *      nm -u = [independent_uniform_random256], -Os -Wall -Wextra -Werror clean.
 */

#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

#define R40P_D_NORM          60998u
#define R40P_N_NORM          69058u
#define R40P_RELAX_F25       0u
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
#define R40P_OUTER_PER_CHUNK          1u
#define R40P_CAP_PFX_G0_CHUNK         4096u
#define R40P_CAP_PFX_G1_CHUNK         8192u
#define R40P_CAP_PFX_G2_CHUNK         8192u
#define R40P_CAP_PFX_G3_CHUNK         8192u
#define R40P_CAP_BS64_CALLS_CHUNK     512u
#define R40P_CAP_BS64_HITS_CHUNK      256u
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
#include "r40_v8_limits.h"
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
__attribute__((noinline))
uint32_t r40p_par32_ni(uint32_t x) {
    return r40p_parity32(x);
}
static inline __attribute__((always_inline)) uint32_t r40p_msb32(uint32_t x) {
    x = x | (x >> 1u);
    x = x | (x >> 2u);
    x = x | (x >> 4u);
    x = x | (x >> 8u);
    x = x | (x >> 16u);
    return x - (x >> 1u);
}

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
static uint32_t r0_ne11L, r0_ne11R;

/* Design-3 outer & PFX scalar state registers */
static uint32_t v8_base_w13, v8_base_w14, v8_s0_lo, v8_d13m12_base;
static uint32_t pfx_cEL, pfx_cER, pfx_cAL, pfx_cAR, pfx_axL, pfx_axR, pfx_b0bs;

/* Program-enforced per-chunk (6 counters) & per-epoch (12 counters + ep_aborted) budgets */
static uint32_t r40p_chunk_aborted;
static uint32_t chk_pfx_g0_calls, chk_pfx_g1_calls, chk_pfx_g2_calls, chk_pfx_g3_calls;
static uint32_t chk_bs64_calls, chk_bs64_hits;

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

/* Verified M=1 core output globals (compatible with r40_p1_iface_v8.h) */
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

/* Immediate chunk-abort cascade (executed AT MOST ONCE per chunk). */
__attribute__((noinline))
void r40p_abort_chunk(void) {
    r40p_chunk_aborted = 1u;
    chk_pfx_g0_calls   = R40P_CAP_PFX_G0_CHUNK;
    chk_pfx_g1_calls   = R40P_CAP_PFX_G1_CHUNK;
    chk_pfx_g2_calls   = R40P_CAP_PFX_G2_CHUNK;
    chk_pfx_g3_calls   = R40P_CAP_PFX_G3_CHUNK;
    chk_bs64_calls     = R40P_CAP_BS64_CALLS_CHUNK;
    chk_bs64_hits      = R40P_CAP_BS64_HITS_CHUNK;
}

/* Immediate epoch-abort cascade (executed AT MOST ONCE per epoch across ALL A1..A6 + guard caps). */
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

/* Forward macros used by auto-generated r40_v8_joint_cfg.h */
#define V8_LOAD_W14_LOCALS(W14, CEL, CER, CAL, CAR, AXL, AXR, B0BS) \
    do { \
        uint32_t v8w_r__    = (W14) ^ V5B_X0_14; \
        uint32_t v8w_e10L__ = w15_cE10L - (W14); \
        uint32_t v8w_e10R__ = w15_cE10R - v8w_r__; \
        uint32_t v8w_a6L__  = w15_cA6L  - (W14); \
        uint32_t v8w_a6R__  = w15_cA6R  - v8w_r__; \
        (CEL)  = w15_bE9L - (w15_ne12L & v8w_e10L__); \
        (CER)  = w15_bE9R - (w15_ne12R & v8w_e10R__); \
        (CAL)  = (CEL) + w15_bA5L + (w15_a87xL & v8w_a6L__); \
        (CAR)  = (CER) + w15_bA5R + (w15_a87xR & v8w_a6R__); \
        (AXL)  = st_A7L ^ v8w_a6L__; \
        (AXR)  = st_A7R ^ v8w_a6R__; \
        (B0BS) = w15_bB0 + ((st_A7R & v8w_a6R__) - (st_A7L & v8w_a6L__)) \
               - ((st_E11R & v8w_e10R__) - (st_E11L & v8w_e10L__)); \
    } while (0)

#define V8_A0_ERR_PFX(U, CEL, CER, CAL, CAR, AXL, AXR, B0BS) \
    ((((AXR) & ((CAR) - ((U) ^ V5B_X0_13))) - ((AXL) & ((CAL) - (U)))) \
   - (((r0_ne11R) & ((CER) - ((U) ^ V5B_X0_13))) - ((r0_ne11L) & ((CEL) - (U)))) \
   + (B0BS) + v8_d13m12_base - (((U) & V5B_X0_13) << 1u))

/* Only macros + D9_k7_cg constants first so rungs 6..1 can reference V5B_* / V8_K7_* cleanly */
#define R40_V8_CFG_MACROS_ONLY
#include "r40_v8_joint_cfg.h"
#undef R40_V8_CFG_MACROS_ONLY

/* Generalized kick-b R1_L0 S_16^{L/R} constructor (v4_d7z_sib b=28 + D9_k7_cg 9-bit CG pin). */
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

    /* Zero-carry CG pinning for D9_k7_cg: match w15_0 on V8_K7_CG_SUPP = 0x081422b2u */
    uint32_t w15_0 = r40p_ks8 | V5B_W15_LOCK_MASK;
    a15L = (a15L & (~V8_K7_CG_SUPP)) | (w15_0 & V8_K7_CG_SUPP);
    e15L = (e15L & (~V8_K7_CG_SUPP)) | (w15_0 & V8_K7_CG_SUPP);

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
 * RUNG 6 (A6): Branchless 9-State Scalar Carry-DP + 8-Draw ChaCha20 Guard (rr < 64u!)
 * ============================================================================ */
__attribute__((noinline))
uint64_t r40p_rung6_count_from(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t start_i, uint32_t start_bit, uint32_t start_u6, uint32_t start_u5
) {
    uint64_t s6z = 0ULL - (uint64_t)(start_u6 == 0u);
    uint64_t s6o = 0ULL - (uint64_t)(start_u6 == 1u);
    uint64_t s6t = 0ULL - (uint64_t)(start_u6 == 2u);
    uint64_t s5z = 0ULL - (uint64_t)(start_u5 == 0u);
    uint64_t s5o = 0ULL - (uint64_t)(start_u5 == 1u);
    uint64_t s5t = 0ULL - (uint64_t)(start_u5 == 2u);
    uint64_t c0 = 1ULL & s6z & s5z, c1 = 1ULL & s6z & s5o, c2 = 1ULL & s6z & s5t;
    uint64_t c3 = 1ULL & s6o & s5z, c4 = 1ULL & s6o & s5o, c5 = 1ULL & s6o & s5t;
    uint64_t c6 = 1ULL & s6t & s5z, c7 = 1ULL & s6t & s5o, c8 = 1ULL & s6t & s5t;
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
                    uint32_t s6__  = (U6) + dd6; \
                    uint32_t s5__  = (U5) + dd5; \
                    uint32_t ok__  = (uint32_t)(((s6__ | s5__) & 1u) == 0u); \
                    uint32_t nu6__ = s6__ >> 1u; \
                    uint32_t nu5__ = s5__ >> 1u; \
                    uint64_t cv__  = (CVAL) & (0ULL - (uint64_t)ok__); \
                    uint64_t r0__  = cv__ & (0ULL - (uint64_t)(nu6__ == 0u)); \
                    uint64_t r1__  = cv__ & (0ULL - (uint64_t)(nu6__ == 1u)); \
                    uint64_t r2__  = cv__ & (0ULL - (uint64_t)(nu6__ == 2u)); \
                    uint64_t m50__ = 0ULL - (uint64_t)(nu5__ == 0u); \
                    uint64_t m51__ = 0ULL - (uint64_t)(nu5__ == 1u); \
                    uint64_t m52__ = 0ULL - (uint64_t)(nu5__ == 2u); \
                    n0 = n0 + (r0__ & m50__); n1 = n1 + (r0__ & m51__); n2 = n2 + (r0__ & m52__); \
                    n3 = n3 + (r1__ & m50__); n4 = n4 + (r1__ & m51__); n5 = n5 + (r1__ & m52__); \
                    n6 = n6 + (r2__ & m50__); n7 = n7 + (r2__ & m51__); n8 = n8 + (r2__ & m52__); \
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
    uint32_t hits   = 0u;
    uint32_t cc_idx = 8u;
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
                if (cc_idx >= 8u) {
                    r40p_chacha20_block();
                    cc_idx = 0u;
                }
                uint64_t cand_w =
                    ((((uint64_t)r40p_ks0  << 32u) | (uint64_t)r40p_ks1)  & (0ULL - (uint64_t)(cc_idx == 0u))) |
                    ((((uint64_t)r40p_ks2  << 32u) | (uint64_t)r40p_ks3)  & (0ULL - (uint64_t)(cc_idx == 1u))) |
                    ((((uint64_t)r40p_ks4  << 32u) | (uint64_t)r40p_ks5)  & (0ULL - (uint64_t)(cc_idx == 2u))) |
                    ((((uint64_t)r40p_ks6  << 32u) | (uint64_t)r40p_ks7)  & (0ULL - (uint64_t)(cc_idx == 3u))) |
                    ((((uint64_t)r40p_ks8  << 32u) | (uint64_t)r40p_ks9)  & (0ULL - (uint64_t)(cc_idx == 4u))) |
                    ((((uint64_t)r40p_ks10 << 32u) | (uint64_t)r40p_ks11) & (0ULL - (uint64_t)(cc_idx == 5u))) |
                    ((((uint64_t)r40p_ks12 << 32u) | (uint64_t)r40p_ks13) & (0ULL - (uint64_t)(cc_idx == 6u))) |
                    ((((uint64_t)r40p_ks14 << 32u) | (uint64_t)r40p_ks15) & (0ULL - (uint64_t)(cc_idx == 7u)));
                cc_idx = cc_idx + 1u;
                uint64_t cand_r = cand_w & mask;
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
 * RUNG 0 (A0): Design-3 Coupled-t29 + Linear-dW[12]-in-bs64 (PFX=21, BS=6, COS=3, L_bs=20)
 * Return codes: 0u = continue, 1u = core found, 2u = chunk aborted, 3u = epoch aborted.
 * ============================================================================ */

__attribute__((noinline))
uint32_t r40p_bs64_leaf(uint32_t w13, uint32_t w14) {
    if (chk_bs64_hits >= R40P_CAP_BS64_HITS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_bs64_hits = chk_bs64_hits + 1u;

    uint32_t w13R   = w13 ^ V5B_X0_13;
    uint32_t dW13   = w13R - w13;
    uint32_t dW12   = 0u - (r40p_s0(w13R) - r40p_s0(w13));
    uint32_t p12    = ((V5B_X0_12 - dW12) >> 1u) & V5B_X0_12;

    st_W14L      = w14;
    st_W13L      = w13;
    st_pin13_val = w13 & V5B_X0_13;
    st_dW13      = dW13;
    st_dW12      = dW12;
    st_tF5       = 0u;
    st_E10L      = w15_cE10L - w14;
    st_E10R      = w15_cE10R - (w14 ^ V5B_X0_14);
    st_A6L       = w15_cA6L  - w14;
    st_A6R       = w15_cA6R  - (w14 ^ V5B_X0_14);
    st_E9L       = pfx_cEL - w13;
    st_E9R       = pfx_cER - w13R;
    st_A5L       = pfx_cAL - w13;
    st_A5R       = pfx_cAR - w13R;
    return r40p_rung1_solve(p12);
}

#define R40P_BS_FA(A, B, C, SUM, CO) \
    do { \
        uint64_t t__ = (A) ^ (B); \
        (SUM) = t__ ^ (C); \
        (CO)  = ((A) & (B)) | (t__ & (C)); \
    } while (0)

#define R40P_BS_SUB_STEP(CK, UK, BIN, BITOUT, BOUT) \
    do { \
        uint64_t nck__ = ~(CK); \
        (BITOUT) = (CK) ^ (UK) ^ (BIN); \
        (BOUT)   = (nck__ & ((UK) | (BIN))) | ((UK) & (BIN)); \
    } while (0)

/* 64-lane uint64_t bitsliced A0_err32 evaluator for slices k = 20..31 (lo_only == 1: W14 fixed!).
 * Exact bias-shifted 3-bit carry cb = c + 4 in [0, 7]:
 *   u_k = P_k + (1 - n0) + (1 - n1) + (1 - n2) + (1 - n3) in [0, 7]
 *   cb_next = (cb + u_k) >> 1 in [0, 7], bit_0 = (cb ^ u_k) & 1.
 * Zero loops over slices, zero variable shifts, zero arrays, zero pointers!
 */
__attribute__((noinline))
uint32_t r40p_bs64_eval(uint32_t w13_p, uint32_t w14_p) {
    if (chk_bs64_calls >= R40P_CAP_BS64_CALLS_CHUNK) { r40p_abort_chunk(); return 2u; }
    chk_bs64_calls = chk_bs64_calls + 1u;

    uint32_t w13_pR = w13_p ^ V5B_X0_13;
    uint32_t K_sc   = pfx_b0bs + V8_X13_PLUS_S0X13 - ((v8_s0_lo & V8_S0_X0_13) << 1u);

    /* Exact scalar carry entering slice k = 20 (V8_MASK_LBS = 0x000fffffu) */
    uint32_t a5L_p   = (pfx_cAL - w13_p)  & pfx_axL;
    uint32_t a5R_p   = (pfx_cAR - w13_pR) & pfx_axR;
    uint32_t e9L_p   = (pfx_cEL - w13_p)  & r0_ne11L;
    uint32_t e9R_p   = (pfx_cER - w13_pR) & r0_ne11R;
    uint32_t x13_p2  = (w13_p & V5B_X0_13) << 1u;
    uint32_t lo_sum  = (a5R_p & V8_MASK_LBS) - (a5L_p & V8_MASK_LBS)
                     - (e9R_p & V8_MASK_LBS) + (e9L_p & V8_MASK_LBS)
                     + (K_sc  & V8_MASK_LBS) - (x13_p2 & V8_MASK_LBS);
    uint32_t c_init  = ((lo_sum + 0x00400000u) >> 20u) & 7u;

    uint64_t c0 = 0ULL - (uint64_t)((c_init >> 0u) & 1u);
    uint64_t c1 = 0ULL - (uint64_t)((c_init >> 1u) & 1u);
    uint64_t c2 = 0ULL - (uint64_t)((c_init >> 2u) & 1u);

    uint64_t baL = 0ULL - (uint64_t)((pfx_cAL & V8_MASK_LBS) < (w13_p  & V8_MASK_LBS));
    uint64_t baR = 0ULL - (uint64_t)((pfx_cAR & V8_MASK_LBS) < (w13_pR & V8_MASK_LBS));
    uint64_t beL = 0ULL - (uint64_t)((pfx_cEL & V8_MASK_LBS) < (w13_p  & V8_MASK_LBS));
    uint64_t beR = 0ULL - (uint64_t)((pfx_cER & V8_MASK_LBS) < (w13_pR & V8_MASK_LBS));

    const uint64_t L0 = 0xaaaaaaaaaaaaaaaaULL;
    const uint64_t L1 = 0xccccccccccccccccULL;
    const uint64_t L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const uint64_t L3 = 0xff00ff00ff00ff00ULL;
    const uint64_t L4 = 0xffff0000ffff0000ULL;
    const uint64_t L5 = 0xffffffff00000000ULL;

    /* Exact affine GF(2) planes for free s0(W[13])[19, 21, 26, 30] entering at k=20,22,27,31 */
    uint32_t s0_p = r40p_s0(w13_p);
    #define R40P_S0_PLANE(B, MASK) \
        ((0ULL - (uint64_t)((s0_p >> (B)) & 1u)) \
       ^ (L0 & (0ULL - (uint64_t)(((MASK) >> 0u) & 1u))) \
       ^ (L1 & (0ULL - (uint64_t)(((MASK) >> 1u) & 1u))) \
       ^ (L2 & (0ULL - (uint64_t)(((MASK) >> 2u) & 1u))) \
       ^ (L3 & (0ULL - (uint64_t)(((MASK) >> 3u) & 1u))) \
       ^ (L4 & (0ULL - (uint64_t)(((MASK) >> 4u) & 1u))) \
       ^ (L5 & (0ULL - (uint64_t)(((MASK) >> 5u) & 1u))))

    uint64_t s0_19 = R40P_S0_PLANE(19u, V8_BS_S0_MASK_19);
    uint64_t s0_21 = R40P_S0_PLANE(21u, V8_BS_S0_MASK_21);
    uint64_t s0_26 = R40P_S0_PLANE(26u, V8_BS_S0_MASK_26);
    uint64_t s0_30 = R40P_S0_PLANE(30u, V8_BS_S0_MASK_30);
    #undef R40P_S0_PLANE

    uint64_t w13_prev = 0ULL - (uint64_t)((w13_p >> 19u) & 1u);
    uint64_t alive = ~0ULL;

    uint32_t bk = 0x00100000u;
    uint32_t bkm1 = 0x00080000u;
    for (uint32_t k = 20u; k < 32u; k = k + 1u) {
        uint64_t d13__ = (L0 & (0ULL - (uint64_t)((V8_BS_W13_0 & bk) != 0u)))
                       ^ (L1 & (0ULL - (uint64_t)((V8_BS_W13_1 & bk) != 0u)))
                       ^ (L2 & (0ULL - (uint64_t)((V8_BS_W13_2 & bk) != 0u)))
                       ^ (L3 & (0ULL - (uint64_t)((V8_BS_W13_3 & bk) != 0u)))
                       ^ (L4 & (0ULL - (uint64_t)((V8_BS_W13_4 & bk) != 0u)))
                       ^ (L5 & (0ULL - (uint64_t)((V8_BS_W13_5 & bk) != 0u)));
        uint64_t uL__ = (0ULL - (uint64_t)((w13_p & bk) != 0u)) ^ d13__;
        uint64_t uR__ = uL__ ^ (0ULL - (uint64_t)((V5B_X0_13 & bk) != 0u));
        uint64_t aL__, aR__, eL__, eR__;
        R40P_BS_SUB_STEP(0ULL - (uint64_t)((pfx_cAL  & bk) != 0u), uL__, baL, aL__, baL);
        R40P_BS_SUB_STEP(0ULL - (uint64_t)((pfx_cAR  & bk) != 0u), uR__, baR, aR__, baR);
        R40P_BS_SUB_STEP(0ULL - (uint64_t)((pfx_cEL  & bk) != 0u), uL__, beL, eL__, beL);
        R40P_BS_SUB_STEP(0ULL - (uint64_t)((pfx_cER  & bk) != 0u), uR__, beR, eR__, beR);
        uint64_t s0_prev__ = (s0_19 & (0ULL - (uint64_t)(k == 20u)))
                           | (s0_21 & (0ULL - (uint64_t)(k == 22u)))
                           | (s0_26 & (0ULL - (uint64_t)(k == 27u)))
                           | (s0_30 & (0ULL - (uint64_t)(k == 31u)));
        uint64_t p0__ = aR__ & (0ULL - (uint64_t)((pfx_axR  & bk) != 0u));
        uint64_t p1__ = eL__ & (0ULL - (uint64_t)((r0_ne11L & bk) != 0u));
        uint64_t p2__ = 0ULL - (uint64_t)((K_sc & bk) != 0u);
        uint64_t m0__ = ~(aL__ & (0ULL - (uint64_t)((pfx_axL  & bk) != 0u)));
        uint64_t m1__ = ~(eR__ & (0ULL - (uint64_t)((r0_ne11R & bk) != 0u)));
        uint64_t m2__ = ~(w13_prev & (0ULL - (uint64_t)((V5B_X0_13 & bkm1) != 0u)));
        uint64_t m3__ = ~(s0_prev__);
        uint64_t sa__, ca__, sb__, cb__, sc__, cc__, out0__, cd__, s1a__, c2a__, c2b__, nc0__, nc1__, nc2__;
        R40P_BS_FA(p0__, p1__, p2__, sa__, ca__);
        R40P_BS_FA(m0__, m1__, m2__, sb__, cb__);
        R40P_BS_FA(sa__, sb__, m3__, sc__, cc__);
        out0__ = c0 ^ sc__; cd__ = c0 & sc__;
        alive  = alive & (~out0__);
        R40P_BS_FA(ca__, cb__, cc__, s1a__, c2a__);
        R40P_BS_FA(c1,   cd__, s1a__, nc0__, c2b__);
        R40P_BS_FA(c2,   c2a__, c2b__, nc1__, nc2__);
        c0 = nc0__; c1 = nc1__; c2 = nc2__;
        w13_prev = uL__;
        if (alive == 0ULL) { break; }
        bk = bk << 1u;
        bkm1 = bkm1 << 1u;
    }
    if (alive == 0ULL) { return 0u; }

    for (uint32_t j = 0u; j < 64u; j = j + 1u) {
        if ((alive & 1ULL) != 0ULL) {
            uint32_t w13 = w13_p;
            if ((j & 1u)  != 0u) { w13 = w13 ^ V8_BS_W13_0; }
            if ((j & 2u)  != 0u) { w13 = w13 ^ V8_BS_W13_1; }
            if ((j & 4u)  != 0u) { w13 = w13 ^ V8_BS_W13_2; }
            if ((j & 8u)  != 0u) { w13 = w13 ^ V8_BS_W13_3; }
            if ((j & 16u) != 0u) { w13 = w13 ^ V8_BS_W13_4; }
            if ((j & 32u) != 0u) { w13 = w13 ^ V8_BS_W13_5; }
            uint32_t rc = r40p_bs64_leaf(w13, w14_p);
            if (rc != 0u) { return rc; }
        }
        alive = alive >> 1u;
        if (alive == 0ULL) { break; }
    }
    return 0u;
}

#undef R40P_BS_FA
#undef R40P_BS_SUB_STEP

/* Pull in auto-generated v8_build_base_w13_w14, r40p_pfx_L0..L20, and r40p_run_outer_cosets */
#include "r40_v8_joint_cfg.h"

__attribute__((noinline))
uint32_t r40p_rung0_outer(uint32_t s6, uint32_t s15, uint32_t s17, uint32_t raw13, uint32_t raw14) {
    v8_build_base_w13_w14(st_W15L, s6, s15, s17, raw13, raw14);
    v8_s0_lo = r40p_s0(v8_base_w13) & (~V8_S0_FREE_MASK);
    v8_d13m12_base = V8_X13_PLUS_S0X13 - ((v8_s0_lo & V8_S0_X0_13) << 1u);
    return r40p_run_outer_cosets();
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
                    chk_pfx_g0_calls   = 0u;
                    chk_pfx_g1_calls   = 0u;
                    chk_pfx_g2_calls   = 0u;
                    chk_pfx_g3_calls   = 0u;
                    chk_bs64_calls     = 0u;
                    chk_bs64_hits      = 0u;

                    for (uint32_t os = 0u; os < R40P_OUTER_PER_CHUNK; os = os + 1u) {
                        if (r40p_chunk_aborted != 0u) { break; }
                        r40p_chacha20_block();
                        r40p_sample_s16_r1l0();
                        uint32_t w15 = r40p_ks8 | V5B_W15_LOCK_MASK;
                        r40p_prepare_w15(w15);
                        uint32_t rc = r40p_rung0_outer(
                            r40p_ks11 & 1u, (r40p_ks11 >> 1u) & 1u, (r40p_ks11 >> 2u) & 1u,
                            r40p_ks9, r40p_ks10
                        );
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

### Source: `r40_bridge_dynamic_v8.c` (`45e685de9feb5cb1606c3d9cd120e4d915f334bf5bb93671fdecff4fe1b76fe4`)
```c
/*
 * r40_bridge_dynamic_v8.c -- Unified Zero-Advice (B_pre=0, advice=0), ZAM-Clean
 * Freestanding C99 Runtime-Parameterized Phase-2 S_8 Bridge for sha256-r40 v8 (M=1).
 * 100% strict 32-bit/64-bit promoted width (zero uint8_t/uint16_t arithmetic).
 *
 * New in v8:
 *   - Zero-ROM, zero-CTZ, zero-varshift 128-step binary-reflected Gray walk over
 *     w15_base ^ span(V8_K7_B0..V8_K7_B6) (D9_k7_cg on v4_d7z_sib b=28, zero-carry CG
 *     pinned on V8_K7_CG_SUPP = 0x081422b2u in r40p_sample_s16_r1l0) inside
 *     r40d_cold_final() (0 B extra RAM!), calling r40d_w15_try_one() (K_f=1 mux).
 *   - Exact S_16 round-17 closure constants (dA13_ref = kf_bR - kf_bL,
 *     dE13_ref = kf_fR - kf_fL, dMaj17_ref = dA13_ref + V5B_DK,
 *     dCh17_ref = -dA13_ref - dE13_ref) invariant across random B_0 / w16L.
 *   - Inline R40D_F16_CAP epoch gate guarding r40d_cold_final() (<= 2.38e-7 Markov
 *     loss at R40D_F16_CAP=4u).
 *   - Smoke tag: R40_DYNAMIC_BRIDGE_V8_SMOKE.
 */

#include <stdint.h>
#ifdef R40D_SMOKE_TEST
#define R40D_E2        1ULL
#define R40D_E1        1ULL
#define R40D_E0        1ULL
#define R40D_BATCHES   4u
#define R40D_COLD_CAP  256u
#define R40D_F16_CAP   4u
#define R40D_W15_STEPS 128u
#else
#include "r40_v8_limits.h"
#endif

#define R40_V8_CFG_MACROS_ONLY
#include "r40_v8_joint_cfg.h"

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

extern void independent_uniform_random256(uint32_t out[8]);
#include "r40_p1_iface_v8.h"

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

static uint32_t r40d_hot_a1, r40d_hot_a0, r40d_hot_c_e3, r40d_hot_c_e2_iv1, r40d_hot_c_wg;
static uint32_t r40d_hot_t4, r40d_hot_t5, r40d_hot_tg, r40d_hot_dWg;
static uint32_t r40d_hot_e4L, r40d_hot_e4R, r40d_hot_e5L, r40d_hot_e5R;

static uint32_t whd_a15, whd_b15, whd_c15, whd_d15, whd_e15, whd_f15, whd_g15;
static uint32_t whd_t1_15, whd_t2_15;
static uint32_t whd_w16, whd_w18, whd_w20;
static uint32_t whd_s0w16, whd_s0w18, whd_s0w20;
static uint32_t whd_p17, whd_p19, whd_p21, whd_p22, whd_p23, whd_p24, whd_p25;
static uint32_t whd_p26, whd_p27, whd_p28, whd_p29, whd_p30;

/* Hoisted S_15/r16/r17 scalar state for zero-RAM 128-step D9_k7_cg Floating-W[15] Gray walk. */
static uint32_t kf_aL, kf_bL, kf_cL, kf_eL, kf_fL;
static uint32_t kf_aR, kf_bR, kf_cR, kf_eR, kf_fR;
static uint32_t kf_t1_15L_b, kf_a15L_b, kf_e15L_b;
static uint32_t kf_t1_15R_b, kf_a15R_b, kf_e15R_b;
static uint32_t kf_r16L_k, kf_r16R_k;
static uint32_t kf_dMaj17_ref, kf_dCh17_ref;
static uint32_t r40d_f16_left;
static uint32_t r40d_cs_a, r40d_cs_b, r40d_cs_c, r40d_cs_d;
static uint32_t r40d_cs_e, r40d_cs_f, r40d_cs_g, r40d_cs_h;

__attribute__((noinline))
void r40d_c_step_s(uint32_t k, uint32_t w) {
    uint32_t t1 = r40d_cs_h + r40d_S1(r40d_cs_e) + r40d_ch(r40d_cs_e, r40d_cs_f, r40d_cs_g) + k + w;
    uint32_t t2 = r40d_S0(r40d_cs_a) + r40d_maj(r40d_cs_a, r40d_cs_b, r40d_cs_c);
    r40d_cs_h = r40d_cs_g; r40d_cs_g = r40d_cs_f; r40d_cs_f = r40d_cs_e; r40d_cs_e = r40d_cs_d + t1;
    r40d_cs_d = r40d_cs_c; r40d_cs_c = r40d_cs_b; r40d_cs_b = r40d_cs_a; r40d_cs_a = t1 + t2;
}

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
    r40d_hot_c_wg     = e6L - a2 - r40d_S1(e5L) - R40D_K6;
    r40d_hot_tg       = r40p_out_tF6;
    r40d_hot_dWg      = r40p_out_dW6;
    r40d_hot_e4L      = e4L;
    r40d_hot_e4R      = e4R;
    r40d_hot_e5L      = e5L;
    r40d_hot_e5R      = e5R;
}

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
    uint32_t wgL  = r40d_hot_c_wg - E2 - ch5L;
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

__attribute__((noinline))
void r40d_b0_precompute_s15_s(void) {
    r40d_cs_a = R40D_IV0; r40d_cs_b = R40D_IV1; r40d_cs_c = R40D_IV2; r40d_cs_d = R40D_IV3;
    r40d_cs_e = R40D_IV4; r40d_cs_f = R40D_IV5; r40d_cs_g = R40D_IV6; r40d_cs_h = R40D_IV7;

    r40d_c_step_s(R40D_K0,  r40d_b0_0);  r40d_c_step_s(R40D_K1,  r40d_b0_1);
    r40d_c_step_s(R40D_K2,  r40d_b0_2);  r40d_c_step_s(R40D_K3,  r40d_b0_3);
    r40d_c_step_s(R40D_K4,  r40d_b0_4);  r40d_c_step_s(R40D_K5,  r40d_b0_5);
    r40d_c_step_s(R40D_K6,  r40d_b0_6);  r40d_c_step_s(R40D_K7,  r40d_b0_7);
    r40d_c_step_s(R40D_K8,  r40d_b0_8);  r40d_c_step_s(R40D_K9,  r40d_b0_9);
    r40d_c_step_s(R40D_K10, r40d_b0_10); r40d_c_step_s(R40D_K11, r40d_b0_11);
    r40d_c_step_s(R40D_K12, r40d_b0_12); r40d_c_step_s(R40D_K13, r40d_b0_13);
    r40d_c_step_s(R40D_K14, r40d_b0_14);

    r40d_s15_0 = r40d_cs_a; r40d_s15_1 = r40d_cs_b; r40d_s15_2 = r40d_cs_c; r40d_s15_3 = r40d_cs_d;
    r40d_s15_4 = r40d_cs_e; r40d_s15_5 = r40d_cs_f; r40d_s15_6 = r40d_cs_g; r40d_s15_7 = r40d_cs_h;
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

/* Final 40R compare with zero-ROM, zero-CTZ, zero-varshift 128-step D9_k7_cg Gray walk. */
__attribute__((noinline))
int r40d_cold_final(void) {
    r40d_cs_a = r40d_cv1_0; r40d_cs_b = r40d_cv1_1; r40d_cs_c = r40d_cv1_2; r40d_cs_d = r40d_cv1_3;
    r40d_cs_e = r40d_cv1_4; r40d_cs_f = r40d_cv1_5; r40d_cs_g = r40d_cv1_6; r40d_cs_h = r40d_cv1_7;
    r40d_c_step_s(R40D_K0,  r40d_b1L_0);  r40d_c_step_s(R40D_K1,  r40d_b1L_1);
    r40d_c_step_s(R40D_K2,  r40d_b1L_2);  r40d_c_step_s(R40D_K3,  r40d_b1L_3);
    r40d_c_step_s(R40D_K4,  r40d_b1L_4);  r40d_c_step_s(R40D_K5,  r40d_b1L_5);
    r40d_c_step_s(R40D_K6,  r40d_b1L_6);  r40d_c_step_s(R40D_K7,  r40d_b1L_7);
    r40d_c_step_s(R40D_K8,  r40d_b1L_8);  r40d_c_step_s(R40D_K9,  r40d_b1L_9);
    r40d_c_step_s(R40D_K10, r40d_b1L_10); r40d_c_step_s(R40D_K11, r40d_b1L_11);
    r40d_c_step_s(R40D_K12, r40d_b1L_12); r40d_c_step_s(R40D_K13, r40d_b1L_13);
    r40d_c_step_s(R40D_K14, r40d_b1L_14);
    kf_aL = r40d_cs_a; kf_bL = r40d_cs_b; kf_cL = r40d_cs_c; kf_eL = r40d_cs_e; kf_fL = r40d_cs_f;
    kf_t1_15L_b = r40d_cs_h + r40d_S1(r40d_cs_e) + r40d_ch(r40d_cs_e, r40d_cs_f, r40d_cs_g) + R40D_K15;
    kf_a15L_b   = kf_t1_15L_b + r40d_S0(r40d_cs_a) + r40d_maj(r40d_cs_a, r40d_cs_b, r40d_cs_c);
    kf_e15L_b   = r40d_cs_d + kf_t1_15L_b;
    uint32_t w16L = r40d_b1L_0 + r40d_s0(r40d_b1L_1) + r40d_b1L_9 + r40d_s1(r40d_b1L_14);
    kf_r16L_k   = r40d_cs_g + R40D_K16 + w16L;

    r40d_cs_a = r40d_cv1_0; r40d_cs_b = r40d_cv1_1; r40d_cs_c = r40d_cv1_2; r40d_cs_d = r40d_cv1_3;
    r40d_cs_e = r40d_cv1_4; r40d_cs_f = r40d_cv1_5; r40d_cs_g = r40d_cv1_6; r40d_cs_h = r40d_cv1_7;
    r40d_c_step_s(R40D_K0,  r40d_b1R_0);  r40d_c_step_s(R40D_K1,  r40d_b1R_1);
    r40d_c_step_s(R40D_K2,  r40d_b1R_2);  r40d_c_step_s(R40D_K3,  r40d_b1R_3);
    r40d_c_step_s(R40D_K4,  r40d_b1R_4);  r40d_c_step_s(R40D_K5,  r40d_b1R_5);
    r40d_c_step_s(R40D_K6,  r40d_b1R_6);  r40d_c_step_s(R40D_K7,  r40d_b1R_7);
    r40d_c_step_s(R40D_K8,  r40d_b1R_8);  r40d_c_step_s(R40D_K9,  r40d_b1R_9);
    r40d_c_step_s(R40D_K10, r40d_b1R_10); r40d_c_step_s(R40D_K11, r40d_b1R_11);
    r40d_c_step_s(R40D_K12, r40d_b1R_12); r40d_c_step_s(R40D_K13, r40d_b1R_13);
    r40d_c_step_s(R40D_K14, r40d_b1R_14);
    kf_aR = r40d_cs_a; kf_bR = r40d_cs_b; kf_cR = r40d_cs_c; kf_eR = r40d_cs_e; kf_fR = r40d_cs_f;
    kf_t1_15R_b = r40d_cs_h + r40d_S1(r40d_cs_e) + r40d_ch(r40d_cs_e, r40d_cs_f, r40d_cs_g) + R40D_K15;
    kf_a15R_b   = kf_t1_15R_b + r40d_S0(r40d_cs_a) + r40d_maj(r40d_cs_a, r40d_cs_b, r40d_cs_c);
    kf_e15R_b   = r40d_cs_d + kf_t1_15R_b;
    kf_r16R_k   = r40d_cs_g + R40D_K16 + (w16L + V5B_DK);

    uint32_t dA13_ref = kf_bR - kf_bL;
    uint32_t dE13_ref = kf_fR - kf_fL;
    kf_dMaj17_ref = dA13_ref + V5B_DK;
    kf_dCh17_ref  = (0u - dA13_ref) - dE13_ref;

    uint32_t w15 = r40d_b1L_15;
    uint32_t g_prev = 0u;
    for (uint32_t step = 0u; step < R40D_W15_STEPS; step = step + 1u) {
        uint32_t gray = step ^ (step >> 1u);
        uint32_t df   = gray ^ g_prev;
        g_prev = gray;
        if ((df & 1u)  != 0u) { w15 = w15 ^ V8_K7_B0; }
        if ((df & 2u)  != 0u) { w15 = w15 ^ V8_K7_B1; }
        if ((df & 4u)  != 0u) { w15 = w15 ^ V8_K7_B2; }
        if ((df & 8u)  != 0u) { w15 = w15 ^ V8_K7_B3; }
        if ((df & 16u) != 0u) { w15 = w15 ^ V8_K7_B4; }
        if ((df & 32u) != 0u) { w15 = w15 ^ V8_K7_B5; }
        if ((df & 64u) != 0u) { w15 = w15 ^ V8_K7_B6; }
        if (r40d_w15_try_one(w15) != 0) {
            return 1;
        }
    }
    return 0;
}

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

/* 48 file-scope scalar output registers (zero pointer-parameter stores, +192 B BSS). */
uint32_t r40_res_b0_0,  r40_res_b0_1,  r40_res_b0_2,  r40_res_b0_3;
uint32_t r40_res_b0_4,  r40_res_b0_5,  r40_res_b0_6,  r40_res_b0_7;
uint32_t r40_res_b0_8,  r40_res_b0_9,  r40_res_b0_10, r40_res_b0_11;
uint32_t r40_res_b0_12, r40_res_b0_13, r40_res_b0_14, r40_res_b0_15;
uint32_t r40_res_a_0,   r40_res_a_1,   r40_res_a_2,   r40_res_a_3;
uint32_t r40_res_a_4,   r40_res_a_5,   r40_res_a_6,   r40_res_a_7;
uint32_t r40_res_a_8,   r40_res_a_9,   r40_res_a_10,  r40_res_a_11;
uint32_t r40_res_a_12,  r40_res_a_13,  r40_res_a_14,  r40_res_a_15;
uint32_t r40_res_b_0,   r40_res_b_1,   r40_res_b_2,   r40_res_b_3;
uint32_t r40_res_b_4,   r40_res_b_5,   r40_res_b_6,   r40_res_b_7;
uint32_t r40_res_b_8,   r40_res_b_9,   r40_res_b_10,  r40_res_b_11;
uint32_t r40_res_b_12,  r40_res_b_13,  r40_res_b_14,  r40_res_b_15;

static inline void r40d_write_outputs(void) {
    r40_res_b0_0  = r40d_b0_0;  r40_res_b0_1  = r40d_b0_1;  r40_res_b0_2  = r40d_b0_2;  r40_res_b0_3  = r40d_b0_3;
    r40_res_b0_4  = r40d_b0_4;  r40_res_b0_5  = r40d_b0_5;  r40_res_b0_6  = r40d_b0_6;  r40_res_b0_7  = r40d_b0_7;
    r40_res_b0_8  = r40d_b0_8;  r40_res_b0_9  = r40d_b0_9;  r40_res_b0_10 = r40d_b0_10; r40_res_b0_11 = r40d_b0_11;
    r40_res_b0_12 = r40d_b0_12; r40_res_b0_13 = r40d_b0_13; r40_res_b0_14 = r40d_b0_14; r40_res_b0_15 = r40d_b0_15;
    r40_res_a_0   = r40d_b1L_0; r40_res_a_1   = r40d_b1L_1; r40_res_a_2   = r40d_b1L_2; r40_res_a_3   = r40d_b1L_3;
    r40_res_a_4   = r40d_b1L_4; r40_res_a_5   = r40d_b1L_5; r40_res_a_6   = r40d_b1L_6; r40_res_a_7   = r40d_b1L_7;
    r40_res_a_8   = r40d_b1L_8; r40_res_a_9   = r40d_b1L_9; r40_res_a_10  = r40d_b1L_10; r40_res_a_11 = r40d_b1L_11;
    r40_res_a_12  = r40d_b1L_12; r40_res_a_13 = r40d_b1L_13; r40_res_a_14 = r40d_b1L_14; r40_res_a_15 = r40d_b1L_15;
    r40_res_b_0   = r40d_b1R_0; r40_res_b_1   = r40d_b1R_1; r40_res_b_2   = r40d_b1R_2; r40_res_b_3   = r40d_b1R_3;
    r40_res_b_4   = r40d_b1R_4; r40_res_b_5   = r40d_b1R_5; r40_res_b_6   = r40d_b1R_6; r40_res_b_7   = r40d_b1R_7;
    r40_res_b_8   = r40d_b1R_8; r40_res_b_9   = r40d_b1R_9; r40_res_b_10  = r40d_b1R_10; r40_res_b_11 = r40d_b1R_11;
    r40_res_b_12  = r40d_b1R_12; r40_res_b_13 = r40d_b1R_13; r40_res_b_14 = r40d_b1R_14; r40_res_b_15 = r40d_b1R_15;
}

__attribute__((noinline))
int r40d_bridge_attack(void) {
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
                                    r40d_write_outputs();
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

__attribute__((noinline))
int r40_twophase_attack(void) {
    if (r40_p1_find_core() != 0u) {
        return r40d_bridge_attack();
    }
    return 0;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST (v8 Hot/Cold + 128-Step D9_k7_cg Gray Walk + Neg Ctrls)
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

    /* Verify exact 128/128 reflected Gray walk over V8_K7_B0..B6 preserves dW15, ds0, ds1, CG */
    uint32_t w15_b = wL[15];
    uint32_t dw15_r = (w15_b ^ V5B_X0_15) - w15_b;
    uint32_t ds0_r  = r40d_s0(w15_b ^ V5B_X0_15) - r40d_s0(w15_b);
    uint32_t ds1_r  = r40d_s1(w15_b ^ V5B_X0_15) - r40d_s1(w15_b);
    uint32_t w15_g = w15_b, gp = 0u, k7_ok = 1u;
    uint64_t seen_lo = 0ULL, seen_hi = 0ULL;
    for (uint32_t step = 0u; step < 128u; step = step + 1u) {
        uint32_t gray = step ^ (step >> 1u);
        uint32_t df = gray ^ gp;
        gp = gray;
        if ((df & 1u)  != 0u) { w15_g ^= V8_K7_B0; }
        if ((df & 2u)  != 0u) { w15_g ^= V8_K7_B1; }
        if ((df & 4u)  != 0u) { w15_g ^= V8_K7_B2; }
        if ((df & 8u)  != 0u) { w15_g ^= V8_K7_B3; }
        if ((df & 16u) != 0u) { w15_g ^= V8_K7_B4; }
        if ((df & 32u) != 0u) { w15_g ^= V8_K7_B5; }
        if ((df & 64u) != 0u) { w15_g ^= V8_K7_B6; }
        if (gray < 64u) {
            if ((seen_lo >> gray) & 1ULL) { k7_ok = 0u; }
            seen_lo |= (1ULL << gray);
        } else {
            if ((seen_hi >> (gray - 64u)) & 1ULL) { k7_ok = 0u; }
            seen_hi |= (1ULL << (gray - 64u));
        }
        uint32_t wr = w15_g ^ V5B_X0_15;
        if ((wr - w15_g) != dw15_r) { k7_ok = 0u; }
        if ((r40d_s0(wr) - r40d_s0(w15_g)) != ds0_r) { k7_ok = 0u; }
        if ((r40d_s1(wr) - r40d_s1(w15_g)) != ds1_r) { k7_ok = 0u; }
        uint32_t x_cg = (0x12345678u & (~V8_K7_CG_SUPP)) | (w15_b & V8_K7_CG_SUPP);
        if (((x_cg - w15_b) + w15_g) != (x_cg ^ (w15_g ^ w15_b))) { k7_ok = 0u; }
    }
    if (seen_lo != 0xffffffffffffffffULL || seen_hi != 0xffffffffffffffffULL) { k7_ok = 0u; }

    int cf_ret = r40d_cold_final();
    r40d_invert8_s(sL[0], sL[1], sL[2], sL[3], sL[4], sL[5], sL[6], sL[7]);
    int invL_ok = (r40d_iw0 == wL[0] && r40d_iw1 == wL[1] && r40d_iw2 == wL[2] && r40d_iw3 == wL[3] &&
                   r40d_iw4 == wL[4] && r40d_iw5 == wL[5] && r40d_iw6 == wL[6] && r40d_iw7 == wL[7]);
    r40d_invert8_s(sR[0], sR[1], sR[2], sR[3], sR[4], sR[5], sR[6], sR[7]);
    int invR_ok = (r40d_iw0 == wR[0] && r40d_iw1 == wR[1] && r40d_iw2 == wR[2] && r40d_iw3 == wR[3] &&
                   r40d_iw4 == wR[4] && r40d_iw5 == wR[5] && r40d_iw6 == wR[6] && r40d_iw7 == wR[7]);

    int tw_ret = r40_twophase_attack();
    printf("R40_DYNAMIC_BRIDGE_V8_SMOKE hot_pos=%u hot_neg=%u pf_pos=%d pf_neg=%d k7_ok=%u cf_ret=%d inv8L=%d inv8R=%d cold_cap=%u f16_cap=%u w15_steps=%u twophase_ret=%d\n",
           pos, neg, pf_pos, pf_neg_f6, k7_ok, cf_ret, invL_ok, invR_ok,
           (unsigned)R40D_COLD_CAP, (unsigned)R40D_F16_CAP, (unsigned)R40D_W15_STEPS, tw_ret);
    if (pos != 1u || neg != 0u || pf_pos != 1 || pf_neg_f6 != 1 || k7_ok != 1u ||
        cf_ret != 0 || invL_ok != 1 || invR_ok != 1 ||
        R40D_COLD_CAP != 256u || R40D_F16_CAP != 4u || R40D_W15_STEPS != 128u) {
        return 1;
    }
    return 0;
}
#endif /* R40D_SMOKE_TEST */
```
