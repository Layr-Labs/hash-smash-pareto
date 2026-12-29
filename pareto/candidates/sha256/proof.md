# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_m1024` R8: Sign-Flipped Route B `s=26` + `4x-d11` `TW0..TW3` `|W16|=64/64/96/96` + `M_max=1024, B=2048, HT=4096` + 16-Cell Mixture Panjer + Full `1.35x` `H-EXP-SELECTION` Armor + R7k/76ba7977 Audit Closures)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (standard IV `0x6a09e667..0x5be0cd19`, standard message schedule `W[16..40]`, Davies-Meyer feed-forward on every block, FIPS-180-4 length padding `0x80 || 0x00*55 || 1024_be64` as block 3 for 128-byte 2-block messages `B_0 || M_1` and `B_0 || M_1'` with `M_1 != M_1'`). Note: `target_config_sha256` is injected by `export_review_packet.py` and is not a member file of the candidate directory.
- **Cost Model:** `hashsmash-gate-tm-v3` / `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `D_41 = 62,927`, `N_41 = 70,987`, `memory_log2_bytes = 20` cap `1,048,576 B`, `success_probability >= 0.39`, `nonuniform_advice_log2_bytes = 0`).
- **Lineage & Deltas:** Direct upgrade of our audited `R7k` (`320c2a0b`, `114.699664539449`, Opus `PASS B=0` on all 3 hostile targets; built on live scored `R7i` `390ce7d3-defc-4bf7-bb3d-3d8cd57c2e49` at `114.907568999728` and `b7af411c-baf7-48e7-ad2a-70ad710a9bb4` sign-flipped Route B `s=26` path). **`R8` (`time_log2 = 114.075159935008`)** improves **`-0.374044` b** vs `@0xplemonade` `db5f2953-c84e-427d-b356-950bda345312` (`114.449203725224`), **`-0.624505` b** vs `R7k` (`320c2a0b`), **`-0.832409` b** vs `R7i` (`390ce7d3`), and **`-1.588414` b** vs `3c1be76e` (`115.663573594577`).
- **Randomness & Advice Model:** Uses `independent_uniform_random256` (`0` gates). Hardcoded constants in `r41_4br_sf_m1024.c` total `980 B < 1 KiB` (`196 B` `__const` + `272 B` `__literal8` + `512 B` `__literal16` at `-Os`; `1012 B < 1 KiB` at `-O2`), independent of instance size (`nonuniform_advice_log2_bytes = 0`).
- **Headline Resource Summary (`time_log2 = 114.075159935008`, `memory_log2_bytes = 20`, `adv = 0`):**
  - `M_max = 1024` live cores (`ab = 10` core bank, `26` arrays incl. `g_c_dw11` = `106,496 B`; `ab = 12` HT `4,096` slots; 14-stage `ab = 6, w = 32` strictly disjoint `B = 2,048` Bloom cascade; `p_exp = 0.393543`, McDiarmid `t = 0.039`, `p_hi = 0.432543` (`<= 885/2048` bits, 14-stage union `5.430e-05`)).
  - `P1_G_WIN = 2^38 * 58,090,347,107 = 15967753026422605611008` windows of `2^36` outers (`preprocessing_log2 = 112.900849067612`, `P0 + P1 + top-level = 610069246527276550563316283932376536912` g, `44.30%`, **`lam_eff = 895.000`** at conservative `eq14/out = 3.6854` 99% LCB, `H4 = 0.50x`, `H5` `rho_w = 0.635`, `P1_mult = 3.11540x`).
  - `P2_G_MAC = 2^40 * 3,307,243,495,176 = 3636352678832551363608576` macros of `2^32` draws (`online_log2 = 113.230662146493`, `P2 + target_compressions = 766765850699993303365481643346457788730` g, `55.70%`, `2^113.588766` draws total; full **`1.35x` `H-EXP-SELECTION`** reserve).
  - `16`-cell mixture Panjer (`65,536`-core disjoint `SplitMix64` holdout, cross-checked vs `65,536`-core OS-seeded `ChaCha20-RFC8439-CTR`, `cv_mix = 0.5816`, `deduct = 2.0e-3`, `HT drop = 0.11794%` from `1,000,000`-bank C audit): `16`-cell `cBonf` `p_s18 = 0.486249`, `192`-way Bonf + `HT` **`p_s18 = 0.482375`**, `pool_cEB99` `p_s18 = 0.492744`, `4000`-way `0.001/4000` + `2x HT` + `2x ded` **`p_s18 = 0.472944`**; ALL `17/17` stress rows `>= 0.416486 > 0.39`.
  - Unified Peak RAM (`Apple clang version 21.0.0 (clang-2100.4.1.1)`, `-Os -std=c99 -ffreestanding -fno-builtin`, `nm -u = _independent_uniform_random256` only, `0` runtime-variable C shifts, `107` lowered arm64 register-operand shifts, `0` FP arithmetic/conversion ops [`41` SIMD register-spill `fmov`s and one `fneg.2s` bitwise sign-bit constant builder in `_bool_f13_lo7_nz`], `49` `csel/cset/csinc/csinv/csneg`): **`280,956 B <= 1,048,576 B`** (`767,620 B` spare; `-O2`: `284,568 B`).

## 2. Sign-Flipped Route B `s=26` Path + `4x-d11` (`TW0..TW3`, `|W16|=64/64/96/96`)
### 2.1 Complete Modular Difference Schedule `dW[0..40]`
Messages `B_0 || M_1` and `B_0 || M_1'` share `B_0` (`CV_1 = compress41(IV, B_0)`). In block 2 (`M_1, M_1'`), each live core stores its exact `dW[11] = DW11_k` in `g_c_dw11[ci]`:

| Rounds `t` | Modular Difference `dW[t]` | Schedule / Cancellation Constraint |
|---|---|---|
| `0..4` | `0x00000000` | `dS_5 = 0` |
| `5` | `d5(br) = -dW[14](br)` (`0x81544180 - db`) | `ds0(W[5], d5) == -dW[13] = 0xdf37ef5e` (exact `2^32` `|F_5[B0..B3]| = 18,112`, `2^-17.85534` on all 4 branches) |
| `6` | `0x00000000` | `dW[21] = ds1(W[19])(=0) + ds0(W[6],0) + dW[5] + dW[14] = 0` identically (`|F_6| = 2^32`) |
| `7` | `-dW[16] - ds0(W[8], dW[8])` | `ds0(W[7], dW[7]) = -dW[15] = 0xf6020000` and `dE_3 = 0` (`P1_CAP_W7_SOLS = 128`, H5 `kept128 = 0.8047`) |
| `8` | `0x80000000 - ds0(W[9], dW[9])` | `dE_4 = 0` (`E[#sols] = 1`, `Var+1 = 9.60`, `P1_CAP_W8_SOLS = 64`, H5 `kept64 = 0.9951`) |
| `9` | `dW[16] - ds1(W[14], dW[14])` | `dE_5 = 0` (`E[#sols] = 1`, `Var+1 = 8.02`, `P1_CAP_W9_SOLS = 64`, H5 `kept64 = 0.9950`) |
| `10` | `0x80000000 - ds1(W[15], dW[15])` | Iterative `rch_iter_next` (`has_maj=0`) for `dE_6 = d5` + Cycle 2 `ds0(W[10]) = -dW[9]` |
| `11` | `{0x0c03b9a8, 0x0c03c9a8, 0xec03b968, 0xec03c968}` | `4x-d11` twins `TW0..TW3` strictly after `dA5 == 0`; exact `F_11` on `F_15_SUPER`: `2,156,032 / 2,153,472 / 2,153,472 / 2,154,112` (16/16 classes each; `TW4..TW7` dead `|F_11|=0..8`) |
| `12` | `{0xffdfd000, 0xffe05000, 0xffe03000, 0xffdfb000}` | `ds0(W[12]) = -DW11_k`; exact `|F_12|` sums `7,371,392 / 5,117,696 / 5,172,864 / 5,319,808` (`P1_mult = 3.11540x`) |
| `13` | `0x20c810a2` | 96 distinct words in 8 `lo7` cosets (invariant across `TW0..TW3`; `p1_f13_*` stays exact `1.00x`) |
| `14` | `0x7eabbe80 + ((b1<<21)|(b0<<25))` | 4-branch `F_14_sub0` (`8,192`/br), `|F_14| = 18,112`/br, `b1 = W[14][20]^1, b0 = W[14][24]^1` |
| `15` | `0x09fe0000` | Hoisted `F_15_SUPER(c19=0, c26=0)` (`2^19`/br; 16 `ds1` classes, `32,768` each) |
| `16` | `0xeeffe000` | Enumerated affine cosets (subset of `2^17 = 131,072` valid `w16` per twin): `TW0/TW1` `64` (`B6` coset); `TW2/TW3` **`96`** (`B6` + 32 extra coset `B6[:3]+B6[4:]` from `0xbd29a929 / 0xbd09a929`); pairwise disjoint over full `2^32` |
| `17` | `0x80000000` | `ds0(W[17]) = -dW[16]`, `ds1(W[17]) = -dW[12]` (`4/64` combined, `1/64` per `DW12`) |
| `18..25` | `0x00000000` | Local collision `S_18 -> S_26`, opposite-sign `r=19` carry cancellation |
| `26` | `0x80000000` | `dW[26] = dH_26 = 0x80000000` cancels at `r=26` (`dS_27 = 0`); `ds1(W[26])` matches `IMG8` pair (`1/8`) |
| `27..40` | `0x00000000` | Deterministic quiet tail (`S_41' = S_41`, equal 256-bit 3-block padded digest) |

### 2.2 Key Structural & Accounting Properties
1. **Zero-Truncation Iterative `rch_iter_next` (`P1_CAP_RCH_NODES_WIN = 2^34`):** Three static-stack solvers (`g_rch12/11/10`, zero recursion) scaled `4x` for `4x-d11` (`Markov <= 1.880e-4`). `TW0..TW3` loop runs strictly after `if (dA5 != 0u) return cap_sat;`, keeping `p1_f13_lo7_bool` and `p1_f13_int32_*` at exact `1.00x`. Each live core stores `g_c_dw11[ci]` (`+4 B/core`).
2. **Exact `4x-d11` Maximality & Cross-Twin Disjointness:** Exhaustive `2^32` verification confirmed `TW0..TW3` reproduce exact `|F_12|` and `|F_11|` across all 16 `F_15_SUPER` classes (`0.90-1.66s` on `centurion`), while `TW4..TW7` (`1<<17`) have `|F_11| = 0..8` (hard dead). Note `|W16|=64/64/96/96` are the enumerated affine cosets, not the cardinality of `{ds1=-DW11_k, ds0=-DW15}` (`2^17 = 131,072` valid `w16` per twin). `ds1(w16+DW16)-ds1(w16) = -DW11_k` is single-valued, algebraically guaranteeing zero cross-twin `W16`/core overlap across the full `2^32` domain.
3. **All `R7k` Opus (`320c2a0b`) & `76ba7977` Fixes Closed:** `p2_mac_loop_int64 = 2*P2_MAC + 3*2^40 + 1`; `M1` exact ALL-frames `-Os`/`-O2` `PEAK_RAM`; `M2` literal-summed itemizations in Sec.4 & Sec.5; `M3` programmatically verified `C:L` and `proof.md:L` references (offset = exact `c_start_line`); `M4` `eq_ok` + positivity + `n>=64` batch gate in `verify_r41_4br_bitslice.py` (kills `BS_M_prune_all`, `BS_M_prune_invert`, `M_drop_TW2_extra32`); `m1..m9` clean.

## 3. Verification Tiers, Calibration, Disjoint `4x16,384`-Core Holdout & `H1..H12`
### 3.0 Organizer-Executable 5-Script Suite (`r8-chk-0..255`, All `PYTHONHASHSEED=0 == 1`, `exp_bytes = 61,754 B <= 65,536 B`)
- **`verify_r41_fips_chain.py`** (`10,227 B`, `15` obs, `256/256` pairs, `8.67s`): `{"fips_kat_ok":1,"s5_s8_dw6_ok":1,"backsolve_s5_ok":1,"s19_det_ok":1,"s27_cancel_ok":1,"s41_quiet_ok":1,"dw12_sched_ok":4,"w5_match_n":256,"w5_bs_bad":0,"w5_bit_mean":15.9766,"w5_lo8_uniq":156,"w5_indep_frac":0.4766,"mask_bits":8,"draws_used":14,"mask_hit_ok":1}`
- **`verify_r41_4br_bitslice.py`** (`17,316 B`, `16` obs, `256/256` pairs, `14.33s`; adds `eq_ok`, `tw4_ok` covering `TW0..TW3` `64/64/96/96` incl. extra-32 coset, `cal_w15_sum>=1`, and `n>=64` batch gate `w15>=4000n, eq14>=6n, lo7>=1, leaf_bad==0`; kills `BS_M_prune_all`, `BS_M_prune_invert`, `M_drop_TW2_extra32` `0/64`; 256t means `w15/out=1641.50, eq14/out=4.1797, lo7/out=0.2466`): `{"const_pin_ok":1,"ceq_u_ok":1,"f13_96_ok":1,"tw4_ok":1,"cal_w15_sum":4994,"cal_w15_m2":599037.75,"cal_eq14_sum":1,"cal_eq14_br_max":1,"cal_f13_lo7_pass":0,"leaf_bad":0,"f12_hi_sum":1,"f12_lo_sum":0,"c1_hits":2,"rch_bad":0,"rch_sols":64,"all_ok":1}`
- **`verify_r41_w97_closure.py`** (`9,063 B`, `16` obs, `256/256` pairs, `1.49s`; `w7_sb_kept128` mean `0.9473`): `{"fips_s0_kat_ok":1,"w7_32_res_ok":1,"w9_u_mean":0.0,"w9_u_m2":0.0,"w9_u_ge9":0,"w9_sb_kept8":1.0,"w9_sb_kept64":1.0,"w8_u_mean":0.0,"w8_u_m2":0.0,"w8_u_ge9":0,"w8_sb_kept8":0.727273,"w8_sb_kept64":1.0,"w7_sb_m10":16,"w7_sb_kept4":0.25,"w7_sb_kept128":1.0,"all_ok":1}`
- **`verify_r41_bloom_hoist.py`** (`10,855 B`, `16` obs, `256/256` pairs, `7.89s`; `M=1024, B=2048, HT=4096, CAP=885, ECAP=915`, `8x128` extreme; 256t `ncores` mean `1022.84` [`min=973, max=1024`], `max_bl_pop` max `831 <= 885`, `r_max_pop` max `847 <= 885`, `b128_max_pop` mean `680.54` max `823 <= 915`; kills `M_probe_4096`, `M_cap_600` `0/64`): `{"const_pin_ok":1,"hoist_bad":0,"ncores":1024,"dummy_hits":0,"recall_miss":0,"max_bl_pop":735,"r_max_pop":829,"b128_max_pop":665,"b128_s11_pop":665,"w7_eq_bad":0,"b_ham_mean":6.6032,"b_col_s11":0.0,"b_pass0_256":48,"b_pass1_256":7,"a0_seq_ok":1,"all_ok":1}`
- **`verify_r41_stats_bounds.py`** (`10,868 B`, `16` obs, `256/256` pairs, `6.25s`; 16-cell mixture Panjer+S18, `6` fail-closed bounds + `PEAK_RAM = 280,956 B`, exact full-precision `cv_mix = 0.581647856267`): `{"w64_ok":1,"live_w17_hits":32,"live_w17_bad":0,"live_h18_hits":1,"live_h20_hits":64,"live_h21_hits":0,"live_h26_hits":0,"live_f26_hits":0,"lam_eff":895.0,"p_cbonf_fix":0.487968,"p_cbonf_s18":0.486249,"p_b192_s18":0.482375,"p_pool_s18":0.492744,"all_gt_039":1,"peak_ram_B":280956,"all_ok":1}`
- All trusted runner predicates remain 1-bit or 8-bit `digest-xor-mask` checks (zero full 256-bit collisions observed); internal `observations` are participant-reported and unverified by the runner. Generic 1-bit `ctr=1..15` pair-miss rate is `2^-15 = 3.05e-5`/trial.

### 3.1 Exploratory Phase-1 Calibration (`H4`, `4x-d11`, Full `+1.00 b` Reserve)
- **Exact `2^32` Scans:** `|F_5| = 18,112`, `|F_14_sub0| = 8,192`/br, `SUM_4BR(F_11 * F_10 | SUPER, F_14_sub0) = 3.00606162e-10 = 2^-31.63141`. `TW0..TW3` `F_12 * F_11` relative multiplier: **`P1_mult = 3.11540x`**.
- **Phase-1 Yield (sized at `eq14/out = 3.6854` 99% LCB, `0.50x` `H4`, `rho_w = 0.635`):** `p1_eff = 8.156416e-31 = 2^-99.95184/outer` -> **`lam_eff = 895.000`** (`<= M_max = 1,024`). (8.4M-outer C `calib_r41_sf_p1_r7d.c`, Sec.10, gives `eq14/out = 4.001550`.)

### 3.1b Full-`2^32` `W[9]`, `W[8]`, `W[7]` Closure Calibration (`H5`, Sec.9 Verbatim)
Retained verbatim from `calib_h5_large.c` (`N_SB = 512/512/256`, `pt = 0.79670`, `boot99 = 0.74031`, `boot999 = 0.72160`, charged conservative **`rho_w = 0.635`**; `W[9] x W[8]` compounding `~10^-20` negligible; 37-atom `F_NZ` max `128`).

### 3.2 Fresh Disjoint `16`-Cell `4x16,384`-Core Holdout (`SplitMix64` + OS-Seeded `ChaCha20-RFC8439-CTR`, `H6`, `H11`)
- Disjoint seed domain `SEED_TAG = 0x20261229a85b2200ULL` (`ci = 1000000 + 65536*tw + 8192*di + idx`), CSV SHA-256 `ho_r8_4096_sm64.csv`: `e230135d8e2287b785ce90377a19813aaffefe615d0c172bfff29b60e84e5511`. Fixed a-priori `C = 2^-122`. Standalone generator C source (`calib_r41_r8_d11_4096.c`, using `chacha20_prng.h` from Section 11.5) and verbatim output log (`run_4096.log`) are embedded in Sections 12.2 and 12.3.
| `TW` | `DW11` | `DW12` | `n` | `nz` | `clip` | `sum_Y` | `var_Y` | `q_pt` | `c16` | `c192` | `cv` |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TW0 | `0x0c03b9a8` | `0xffdfd000` | 4096 | 76 | 10 | `2.713801e-34` | `1.109921e-75` | `2^-123.50469` | `2^-123.57110` | `2^-123.58407` | 0.5028 |
| TW0 | `0x0c03b9a8` | `0xffe05000` | 4096 | 66 | 8 | `2.689761e-34` | `1.123607e-75` | `2^-123.51718` | `2^-123.58483` | `2^-123.59797` | 0.5105 |
| TW0 | `0x0c03b9a8` | `0xffe03000` | 4096 | 76 | 4 | `2.684877e-34` | `1.108525e-75` | `2^-123.52013` | `2^-123.58725` | `2^-123.60037` | 0.5079 |
| TW0 | `0x0c03b9a8` | `0xffdfb000` | 4096 | 81 | 8 | `2.732711e-34` | `1.148693e-75` | `2^-123.49447` | `2^-123.56143` | `2^-123.57444` | 0.5080 |
| TW1 | `0x0c03c9a8` | `0xffdfd000` | 4096 | 77 | 0 | `2.146431e-34` | `7.071118e-76` | `2^-123.84362` | `2^-123.91513` | `2^-123.92984` | 0.5074 |
| TW1 | `0x0c03c9a8` | `0xffe05000` | 4096 | 58 | 1 | `2.162519e-34` | `6.776621e-76` | `2^-123.83282` | `2^-123.90280` | `2^-123.91725` | 0.4931 |
| TW1 | `0x0c03c9a8` | `0xffe03000` | 4096 | 71 | 0 | `2.162620e-34` | `7.131725e-76` | `2^-123.83277` | `2^-123.90394` | `2^-123.91858` | 0.5058 |
| TW1 | `0x0c03c9a8` | `0xffdfb000` | 4096 | 75 | 0 | `2.166883e-34` | `7.055756e-76` | `2^-123.82993` | `2^-123.90070` | `2^-123.91526` | 0.5021 |
| TW2 | `0xec03b968` | `0xffdfd000` | 4096 | 93 | 2 | `1.957339e-34` | `8.322144e-76` | `2^-123.97646` | `2^-124.05980` | `2^-124.07673` | 0.6037 |
| TW2 | `0xec03b968` | `0xffe05000` | 4096 | 65 | 1 | `1.993894e-34` | `8.944611e-76` | `2^-123.94994` | `2^-124.03362` | `2^-124.05055` | 0.6144 |
| TW2 | `0xec03b968` | `0xffe03000` | 4096 | 72 | 0 | `1.977868e-34` | `8.238324e-76` | `2^-123.96161` | `2^-124.04357` | `2^-124.06027` | 0.5944 |
| TW2 | `0xec03b968` | `0xffdfb000` | 4096 | 87 | 0 | `1.993180e-34` | `8.900568e-76` | `2^-123.95048` | `2^-124.03402` | `2^-124.05094` | 0.6131 |
| TW3 | `0xec03c968` | `0xffdfd000` | 4096 | 64 | 0 | `1.611224e-34` | `5.777965e-76` | `2^-124.25740` | `2^-124.34720` | `2^-124.36618` | 0.6111 |
| TW3 | `0xec03c968` | `0xffe05000` | 4096 | 73 | 1 | `1.597706e-34` | `5.988010e-76` | `2^-124.26952` | `2^-124.36121` | `2^-124.38053` | 0.6273 |
| TW3 | `0xec03c968` | `0xffe03000` | 4096 | 76 | 0 | `1.614663e-34` | `5.822690e-76` | `2^-124.25432` | `2^-124.34415` | `2^-124.36313` | 0.6121 |
| TW3 | `0xec03c968` | `0xffdfb000` | 4096 | 80 | 0 | `1.602007e-34` | `5.667919e-76` | `2^-124.26567` | `2^-124.35544` | `2^-124.37445` | 0.6087 |
- **Mixture Summary (`SM64`, clipped `Y = min(q, 2^-122)`):** `P1_mult = 3.11540x`, `eff_yield = 2.49505x`, `mix_pt = 2^-123.83086`, `mix_16w = 2^-123.90569`, `mix_192w = 2^-123.92089`, `mix_192k = 2^-123.93434`, `cv_mix = 0.5816` (`0.581647856267` full precision in `verify_r41_stats_bounds.py`), `pool_cEB99 = 2^-123.87805` (raw unclipped `run_4096.log` L3963: `mix_pt = 2^-123.83059`, `cv_mix = 0.5821`; substituting `cv = 0.5821` shifts `p_b192_s18` by only `-2e-6` to `0.482373 >> 0.39`).
- **Independent OS-Seeded `ChaCha20-RFC8439-CTR` Cross-Check (`panel=5`, 256-bit key hex `4e6e279ac17292967e54881d241ac1047c02d4545f0a4631f800ec440d367fda`, `sha256sum(os_seed_r8_4096.hex)` `d9064833f0c9ae87bd1c2ef8c8a929d494c7e0f8cd3aabd2d737b0b19e28081b`, CSV SHA-256 `fc64cbbffdaa6705dcf46cf9e2a5026eb121f894c25539c8e2a17d5bfbccd708`, clipped `Y = min(q, 2^-122)`):** `eff_yield = 2.48751x`, `mix_pt = 2^-123.83312`, `mix_16w = 2^-123.90855`, `mix_192w = 2^-123.92385`, `cv_mix = 0.5880` (delta vs `SM64` clipped pt: `-0.00226` b; raw unclipped `run_4096.log` L3987: `mix_pt = 2^-123.83282`, `cv_mix = 0.5884`, delta vs `SM64` unclipped pt: `-0.00223` b).
| `TW` | `DW11` | `|W16|` | `SM64 wmean` | `CC20 wmean` | `SM64 s192` | `CC20 s192` | `SM64 ex_n/q` | `CC20 ex_n/q` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| TW0 | `0x0c03b9a8` | 64 | `2^-123.51024` | `2^-123.50810` | `2^-123.59023` | `2^-123.58882` | `0` | `0` |
| TW1 | `0x0c03c9a8` | 64 | `2^-123.83457` | `2^-123.84731` | `2^-123.91998` | `2^-123.93419` | `0` | `0` |
| TW2 | `0xec03b968` | 96 | `2^-123.96026` | `2^-123.96278` | `2^-124.06022` | `2^-124.06353` | `369/2^-123.85` | `375/2^-123.81` |
| TW3 | `0xec03c968` | 96 | `2^-124.26228` | `2^-124.26082` | `2^-124.37167` | `2^-124.36992` | `373/2^-124.08` | `397/2^-124.13` |
- **Cross-Twin Overlap Audit (ALL 6 pairs of `TW0..TW3`):** `TW0-TW1: w16=0 w17=0 ae=0 tup=0; TW0-TW2: w16=0 w17=4 ae=0 tup=0; TW0-TW3: w16=0 w17=3 ae=0 tup=0; TW1-TW2: w16=0 w17=1 ae=0 tup=0; TW1-TW3: w16=0 w17=3 ae=0 tup=0; TW2-TW3: w16=0 w17=2 ae=0 tup=0; TW0-TW1: w16=0 w17=0 ae=0 tup=0; TW0-TW2: w16=0 w17=7 ae=0 tup=0; TW0-TW3: w16=0 w17=0 ae=0 tup=0; TW1-TW2: w16=0 w17=0 ae=0 tup=0; TW1-TW3: w16=0 w17=10 ae=0 tup=0; TW2-TW3: w16=0 w17=0 ae=0 tup=0` (`0` shared `svW16`, `0` shared `(svA17, svE17)`, `0` shared 4-tuple across both `SM64` and `CC20`).

### 3.3 McDiarmid Bloom Occupancy & Pure-Pairwise Cap Bounds (`H7`, `H12`, `-2.0e-3` Deducted)
- At `M_max = 1024, B = 2048, HT = 4096`: `p_exp = 0.393543` (`805.977/2048`), `t = 0.039`, **`p_hi = 0.432543`** (`<= 885/2048` set bits; `exp(-2*(2048*0.039)^2/1024) = 3.8786e-06`, **14-stage union = `5.430e-05`**).
- **Real `insert_core_r41` `W[7]`-burst `1,000,000`-bank C audit (`M=1024, B=2048, HT=4096`):** `max_bl_pop = 868 <= 885` (**`0 / 1,000,000 > 885`**, 99% UB `< 4.605e-6`), `mean_nc = 1,022.792`, **`HT probe-32 drop = 0.11794%`** (`bdrop = 16.26%`, `max_d = 133`; lower than `R7k`'s `0.1498%` due to load factor `0.25` vs `0.344`). Extreme `8x128` (`200,000` banks): `8/200,000 = 4.0e-5 > 885` (`max = 907`, weighted by `H5` `P(N_128>=8) = 4.6e-6` -> `1.84e-10 << 5.43e-5`).
- **Exact `BL1..BL13` Cantelli Caps:** `[1868169216, 810418176, 352059392, 153288704, 66977792, 29425664, 13041664, 5832704, 2686976, 1245184, 589824, 327680, 196608]` (`SUM_BL_1_13 = 3,304,259,584`, `bl_can = 1.934e-04`). `HT = 131,072` (`3.693e-06`), `HT_PROBES = 262,144` (`1.043e-06`), `MATCH = 3,072` (`2.441e-04`), `F5 = 16` (`7.770e-08`, exact `E[X(X-1)]/240`).
- **Exact Combined Tail Union:** `3.17e-06 + 1.487e-05 + 1.880e-04 + 5.430e-05 + 1.934e-04 + 2.441e-04 + 3.693e-06 + 1.043e-06 + 7.770e-08` = **`7.0265e-04 << 2.000e-3`** (`2.85x` margin).

### 3.4 Exploratory `16`-Cell Mixture Panjer Composition (`H8`)
Compound-Poisson `S = sum B_k` (`E[B] = 11.4270`, `Fano = 37.4260`, `lam_eff = 895.000`, `M_max = 1,024`, `P2_DRAWS = 2^113.588766` = `1.35x` minimum for `16`-cell `cBonf`), exact Panjer + 2nd-cumulant shared-`S_18` penalty (`cv_mix = 0.5816`) minus `2.0e-3`: clears `0.39` across all `17/17` stress scenarios below.
| Stress / Multiplicity Scenario | `q` LCB | `R8` (`P2=1.35x`) | Margin vs `0.390` |
|---|---:|---:|---:|
| Standard 16-cell strat (`delta=0.01/16`), `0%` HT | `2^-123.90569` | **`0.486249`** | **`+0.096249`** |
| 192-way Bonf (`delta=0.01/192`), `0%` HT | `2^-123.92089` | **`0.482695`** | **`+0.092695`** |
| 192-way Bonf (`delta=0.01/192`) + HT `0.11794%` | `2^-123.92089` | **`0.482375`** | **`+0.092375`** |
| 192-way Bonf + 2x HT `0.23588%` | `2^-123.92089` | **`0.482055`** | **`+0.092055`** |
| 192-way Bonf + `1.0%` HT (`8.5x` disclosed) | `2^-123.92089` | **`0.479956`** | **`+0.089956`** |
| 256-way Bonf (`delta=0.01/256`) + HT `0.11794%` | `2^-123.92260` | **`0.481976`** | **`+0.091976`** |
| 400-way Bonf (`delta=0.01/400`) + HT `0.11794%` | `2^-123.92523` | **`0.481362`** | **`+0.091362`** |
| 1600-way Bonf (`delta=0.01/1600`) + HT `0.11794%` | `2^-123.93329` | **`0.479483`** | **`+0.089483`** |
| 192-way at `99.9%` (`delta=0.001/192`) + HT `0.11794%` | `2^-123.93434` | **`0.479239`** | **`+0.089239`** |
| 1000-way at `99.9%` (`delta=0.001/1000`) + HT `0.11794%` | `2^-123.94372` | **`0.477059`** | **`+0.087059`** |
| 4000-way (`0.001/4000`) + `2x HT` + `2x ded (4e-3)` | `2^-123.95146` | **`0.472944`** | **`+0.082944`** |
| `ChaCha20-CTR` `delta=0.01/192` + HT `0.11794%` | `2^-123.92385` | **`0.481647`** | **`+0.091647`** |
| `ChaCha20-CTR` `delta=0.001/192` + HT `0.11794%` | `2^-123.93739` | **`0.478493`** | **`+0.088493`** |
| 192-way + HT + `0.90x lam_eff` | `2^-123.92089` | **`0.452152`** | **`+0.062152`** |
| 192-way + HT + `0.80x lam_eff` | `2^-123.92089` | **`0.416486`** | **`+0.026486`** |
| 192-way + HT + `0.90x lam_eff` + `0.95x q` | `2^-123.99489` | **`0.435642`** | **`+0.045642`** |
| 192-way + HT + `2x cv_q` | `2^-123.92089` | **`0.477290`** | **`+0.087290`** |

## 4. Freestanding C99 Memory & Stack Audit (`PEAK_RAM = 280,956 B <= 1,048,576 B`)
- **Source:** `r41_4br_sf_m1024.c` (`87,620` bytes, `1508` lines, SHA-256 `bae82161a8e3ecba1692c4f758630772d34da0ae05a6c0718ae6f17fd2fa2576`), embedded verbatim in Section 7.
- **Build:** `clang -Os -std=c99 -ffreestanding -fno-builtin -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096 -c r41_4br_sf_m1024.c -o r41_4br_sf_m1024.o` (`0` warnings, `Apple clang version 21.0.0 (clang-2100.4.1.1)`).
- **`nm -u` (`-Os -ffreestanding -fno-builtin`):** `_independent_uniform_random256` ONLY. `otool -tv`: `0` runtime-variable C shifts (`107` lowered arm64 register-operand shifts at `-Os`: {'_phase2_online_r41': 62, '_phase1_close_w13_cand': 42, '_rch_iter_next': 3}; `105` at `-O2`), `0` FP arithmetic/conversion ops (`41` SIMD register-spill `fmov`s and one `fneg.2s` bitwise sign-bit constant builder in `_bool_f13_lo7_nz`), `49` `csel/cset/csinc/csinv/csneg`.
- **Exact Static Sizes (`-Os`, `size -m` + COMMON):** `__text = 128,344` + `__const = 196` + `__literal8 = 272` + `__literal16 = 512` + `__bss = 138,592` + `COMMON = 256` = **`268,172 B`** (`-O2`: `131,956 + 196 + 272 + 544 + 138,592 + 256 = 271,816 B`).
- **ALL Non-Zero `-Os` Stack Frames (`26` symbols, `sub sp` + pre-indexed `stp`):** `_phase2_online_r41` `2,160 B` + `_dfs_b7` `1,088 B` + `_dfs_b18` `640 B` + `_dfs_b4` `640 B` + `_dfs_b11` `624 B` + `_dfs_b14` `512 B` + `_dfs_b22` `512 B` + `_phase1_close_w13_cand` `512 B` + `_dfs_b30` `448 B` + `_dfs_b1` `416 B` + `_dfs_b13` `416 B` + `_dfs_b2` `416 B` + `_dfs_b24` `416 B` + `_dfs_b3` `416 B` + `_r41_4br_sf_m1024_attack` `368 B` + `_dfs_b21` `288 B` + `_dfs_b26` `288 B` + `_dfs_b28` `288 B` + `_phase1_close_eq14_hit` `288 B` + `_dfs_b17` `240 B` + `_dfs_b29` `240 B` + `_dfs_b25` `224 B` + `_rch_iter_next` `192 B` + `_bool_f13_lo7_nz` `64 B` + `_sha256_complete_2blk_r41` `48 B` + `_sha256_compress41` `16 B` = **`11,760 B`**.
- **ALL Non-Zero `-O2` Stack Frames (`25` symbols):** `_phase2_online_r41` `2,160 B` + `_dfs_b7` `1,088 B` + `_dfs_b18` `656 B` + `_dfs_b11` `624 B` + `_dfs_b4` `624 B` + `_dfs_b14` `528 B` + `_dfs_b22` `512 B` + `_phase1_close_w13_cand` `512 B` + `_dfs_b30` `448 B` + `_dfs_b1` `416 B` + `_dfs_b13` `416 B` + `_dfs_b2` `416 B` + `_dfs_b24` `416 B` + `_dfs_b3` `416 B` + `_r41_4br_sf_m1024_attack` `368 B` + `_dfs_b26` `304 B` + `_dfs_b28` `288 B` + `_phase1_close_eq14_hit` `288 B` + `_dfs_b21` `272 B` + `_dfs_b17` `240 B` + `_dfs_b29` `240 B` + `_dfs_b25` `224 B` + `_rch_iter_next` `192 B` + `_bool_f13_lo7_nz` `64 B` + `_sha256_compress41` `16 B` = **`11,728 B`**.
- **Unified Peak RAM (`-Os`):** `268,172 + 11,760 + 1,024` = **`280,956 B <= 1,048,576 B`** (`767,620 B` headroom). **(`-O2`):** `271,816 + 11,728 + 1,024` = **`284,568 B <= 1,048,576 B`** (`764,008 B` headroom).

## 5. Exact Boolean Netlist Gate Derivations (`direct_gate_components`)
Every direct component is exhibited verbatim in `r41_4br_sf_m1024.c` (Section 7); basis: 2-input `AND/OR/XOR = 1` g, `NOT`/constants/fixed-wiring/fanout = `0` g, `bool_mux1(s,a,b) = 3` g (`select[w] = 3*w` g):
1. `bool_get_bit32(w,b5)`: `31 * 3 = 93` g exact; `bool_inc6`: `12` g (`10` g w/ `c=1`); `bool_inc15`: `29` g exact; carry-gated `inc21(u_hi:u_lo, en)`: `41` g exact.
2. `dfs_bB` header: `21` g (`9+9+3`); **`b15` step (`p1_dfs_b15_bool`)**: `1`(act_b15)+`2`(done_w15: hi14|abort_w15)+`1`(we_b15)+`41`(inc21)+`42`(datapath: compile-time `dw15b` `ncw15p=1`, `4x5` FA borrow pairs)+`2`(loop ctrl)+`1`(we_b15_out) = **`90` g/step exact** + `1,089` g x `5,981,077,504` (Table DC-1, Sec. 15) capped-outer unwind frames.
3. **`b14` affine parity step (`p1_dfs_b14_chk_bool`)**: `1`(e11b0)+`1`(t_dw)+`2`(e11pb0)+`2`(a7b0)+`2`(a7pb0)+`8`(ch13/mj9)+`5`(par0)+`2`(lin14)+`1`(par1)+`4`(pass0/pass1 enables) = **`28` g/b15 step exact** (matches ledger row verbatim).
4. **`b14` `par==0` carry (`p1_dfs_b14_carry_bool`)**: `1`(done_pass)+`1`(abort_pass)+`1`(we_carry)+`1`(abort_w15 latch)+`41`(inc21)+`1`(ncw14p)+`4`(ch13/mj9 flip)+`22`(2x11 `bool_sub3_borrow`)+`18`(2x9 `bool_add4_carry`)+`21`(`bool_ceq_next_u`)+`60`(20b push/pop we-mux) = **`171` g/pass exact** + `1,089` g x `2,558,525,440` (Table DC-2, Sec. 15) unwind frames.
5. **`bool_f13_lo7_nz` + `F13_COSET_TRY_4`/`TRY_W13` (`p1_f13_lo7_bool`)**: `3,913` g/leaf + `2,375` g/passing coset + `3,184` g/`TRY_W13` call (exact `1.00x`, invariant across `TW0..TW3`).
6. **`p2_draw_direct_bool`**: `13`(inc8)+`8`(w15_lo)+`215`(r=15 lo8/carry-2)+`1,469`(s1/s0)+`6,773`(msg sched)+`32`(abx seed)+`30,668`(r=16..39) = **`39,178` g/draw exact**. **`p2_hi24_setup_bool`**: `45+24+54+62+42+456+198` = **`881` g/iter**. **`p2_bl_test_1hot_bool`**: `88+48+4,064+63` = **`4,263` g/probe**. **`top_level_call_ctrl_bool`**: `3*(192+314+192)+3*(192+192)+21+96+3` = **`3,366` g exact**.

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`, `103` Rows)
`absolute_gate_work_bound = 1376835097227269853928797927278834325642`, **`time_log2 = 114.075159935008`** (`preprocessing_log2 = 112.900849067612`, `online_log2 = 113.230662146493`).
### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count Expression | Basis | Unit Gate Cap | Citation Anchor |
|---|---|---|---|---|
| `rand_uniform256_draws` | `1097295639898147197255270048727040` (Upper bound (worst_case, NOT exact): P1_OUTERS (1097295632625441839590167321509888) + 2 * P2_MAC (36363526788325513) | `worst_case` | `0` g | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w32_ab6` | `896` (phase0_init_r41 zeroing 14 Bloom arrays g_bl0..g_bl13 (14 * 64 = 896 writes at ab=6, w=32).) | `exact` | `6270` g | `[LEDGER-CITE:p0_mem_w32_ab6]` |
| `p0_mem_w32_ab12` | `4096` (phase0_init_r41 zeroing g_ht_a0[4096] (4,096 writes at ab=12, w=32).) | `exact` | `401406` g | `[LEDGER-CITE:p0_mem_w32_ab12]` |
| `p0_mem_w16_ab12` | `4096` (phase0_init_r41 initializing g_ht_idx[4096] to 0xffff (4,096 writes at ab=12, w=16).) | `exact` | `204798` g | `[LEDGER-CITE:p0_mem_w16_ab12]` |
| `p0_int32_ctrl` | `4160` (phase0_init_r41 loop index increments (64 + 4096 = 4,160 int32 add).) | `exact` | `154` g | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `4162` (phase0_init_r41 loop bound checks (65 + 4097 = 4,162 int32 unsigned_compare).) | `exact` | `125` g | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_mem_r32_ab3` | `7681069428378092877131171250569216` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer reads g_) | `worst_case` | `672` g | `[LEDGER-CITE:p1_outer_mem_r32_ab3]` |
| `p1_outer_int32_add` | `99853902568915207402705226257399808` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer 32-bit a) | `worst_case` | `154` g | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `185442961913699670890738277335171072` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer 32-bit b) | `worst_case` | `32` g | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int32_ucmp` | `2194591265250883679180334643019776` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer early-ex) | `worst_case` | `125` g | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `4389182530517735111387366769557504` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer window a) | `worst_case` | `314` g | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_or` | `2194591265250883679180334643019776` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer combinin) | `worst_case` | `64` g | `[LEDGER-CITE:p1_outer_int64_or]` |
| `p1_outer_int64_ucmp` | `4389182530533702864414064253075457` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1_run_outer 3 per-wi) | `worst_case` | `253` g | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_eq14_int32_add` | `186540257546325112730328444656680960` (dfs_b32 u_eq14++ (1) + phase1_close_eq14_hit reused-invariant preamble (39 adds/subs) = 40/leaf (capped at CAP_EQ14) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_eq14_int32_add]` |
| `p1_eq14_int32_bit` | `345099476460701458551107622614859776` (GL-4: dfs_b32 br pack (5: 2x &1u, 2x ^1u, 1x |) + phase1_close_eq14_hit guard || (1) + preamble (db 3 + 4*s1 8 + 4*) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_eq14_int32_bit]` |
| `p1_eq14_int32_ucmp` | `19751321387257953112623011787177984` (dfs_b32 u_eq14 >= P1_BDET_EQ14 (<= CAP_EQ14 + WIN) + phase1_close_eq14_hit hoisted guards (c_w13, g_ncores, g_p1_in) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_eq14_int32_ucmp]` |
| `p1_f13_int32_add` | `60625583702555661637356744513421312` (phase1_close_w13_cand full-32b dA5 check across 4 DW12s: 13 exact int32 adds/subs per lo7-passing call (incl. dw12-) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_f13_int32_add]` |
| `p1_f13_int32_bit` | `74616103018530045092131377862672384` (phase1_close_w13_cand intra-coset Gray XOR (<=1) + 2*ch32 (6) + 2*maj32 (8) = 15, billed 16/call.) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_f13_int32_bit]` |
| `p1_f13_int32_eq` | `4663506438658127818258211116417024` (phase1_close_w13_cand dA5 != 0 check (1/call at EQ32).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_f13_int32_eq]` |
| `p1_f13_int32_w13cap` | `261615665584907970330755072` (phase1_close_w13_cand c_w13 >= P1_CAP_W13 check (<= CAP_W13 per window).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_f13_int32_w13cap]` |
| `p1_f13_int64_cap` | `13990519315974383454774633349251072` (Hoisted c_f13_lo7 & c_rch_nodes guards at top of phase1_close_eq14_hit (2*CAP_EQ14) + post-inc c_f13_lo7 check in p) | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p1_f13_int64_inc` | `4663506438658127818258211116417024` (phase1_close_w13_cand c_f13_lo7++ increment (1 int64 add per call).) | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_rch_init_w32_ab6` | `22158131519706121354283581440` (rch_iter_init writes across g_rch12/11/10 (<= 4x-d11 66080 calls/win * 21 writes at ab=6, w=32 UB; 7 array + 13 sca) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_init_w32_ab6]` |
| `p1_rch_mem_r32_ab6` | `1920267357094523219282792812642304` (rch_iter_next static-stack reads: nwb, b, w, bw_c, cy_e, bw_ka, c_eq (<= 7 reads/iter at ab=6, w=32; unconditional ) | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p1_rch_mem_r32_ab6]` |
| `p1_rch_mem_w32_ab6` | `2194591265250883679180334643019776` (rch_iter_next static-stack writes: nwb[sp] update (1) + 7 pushed frame fields (7) = <= 8 writes/iter at ab=6, w=32.) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_mem_w32_ab6]` |
| `p1_rch_inc_add64` | `274323908667328556743065209929728` (rch_iter_next unconditional g_p1.c_rch_nodes++ (2^34/win) + g_p1.c_c2_global++ (<= CAP_C1 = 32/win) at int64 add.) | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `411487963846323015483972843995136` (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN (2^34 + 66080 init/cap + 65536 tw-loop) + c_c2_global >= P1_CAP_C2_GLOBAL ) | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `3840534714189046438565585625284608` (rch_iter_next per-iter int32 adds/subs: bitmask32_fixed (5) + 0u-wb (1) + sp/b/wb/nsp/s (8) = 14/iter.) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `17008082305694348513647593483403264` (GL-2: rch_iter_next exact push-path int32 bitwise ops: gb(2)+nbw_c(6)+gpb(2)+ncy_e(5)+c0(3)+c1(3)+ab(2)+nbw_ka(6)+m) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_scmp32` | `411487972532780661857870296383488` (R8 4x-d11 airtight bound: rch_iter_next signed int32 comparison it->sp >= 0 covering all regular iters (2^34) + ret) | `program_enforced_limit` | `127` g | `[LEDGER-CITE:p1_rch_ctrl_scmp32]` |
| `p1_rch_ctrl_ucmp32` | `822971724469081379692625491132416` (rch_iter_next unsigned/equality/LSB checks (b==32u, wb>=2u, (s&1)!=0: 3/iter across 2^34/win) at unsigned_compare[3) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `3291916415992312187810615318806528` (w12/w11/w10 loop bodies (<= 2^33 returned sols/win; UB 24 adds/sol) + setup adds (25/call <= 66080 calls/win) + 4x-) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `5486526647867982675973275562016768` (w12/w11/w10 loop bodies bitwise ops (<= 40/sol across <= 2^33 sols/win) + setup bitwise ops (40/call <= 66080) + 4x) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `548647816312720919795083660754944` (w12/w11/w10 loop bodies equality checks (<= 4/sol across <= 2^33 sols/win; max 3).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `274325216234688384437393484152832` (w12/w11 int32 cap checks (<= 2 ucmp/sol across <= 2^33 sols/win) + 4x-d11 tw < 4u (81920/win).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_w9w8w7_int32_add` | `57035609031768121552435937280` (Explicit W[9..7] global closure loops for (C9=64,C8=64,C7=128) at CAP_C2_GLOBAL=527,765,581,332,480: 10/w9 + 9/w8 +) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_w9w8w7_int32_add]` |
| `p1_w9w8w7_int32_bit` | `103750769437589170292785152000` (Explicit W[9..7] global closure loops: 11 bitwise ops/iter across W9+W8+W7 plus hit setup (5*64*C2 + 9*4096*C2).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_w9w8w7_int32_bit]` |
| `p1_w9w8w7_int32_eq` | `28148326552452122046564925440` (Explicit W[9..7] global closure loops: 2 eq32/w9 + 2 eq32/w8 + 3 eq32/w7 (dE5,dE4,ds0,dch6,w!=0).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_w9w8w7_int32_eq]` |
| `p1_w9w8w7_int32_ucmp` | `9431888128905884992410746880` (Explicit W[9..7] global closure loops: 1 ucmp32/iter (n_w{9,8,7} < P1_CAP_W{9,8,7}_SOLS).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_w9w8w7_int32_ucmp]` |
| `p1_ins_guard_ucmp` | `3072` (insert_core_r41 entry guards (g_ncores >= 1024, g_p1_ins_attempts >= 1536; <= 1,536 entries).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_ins_guard_or` | `1536` (insert_core_r41 logical || guard combine (<= 1,024 entries).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_guard_or]` |
| `p1_ins_inc_add` | `2560` (insert_core_r41 counter increments: g_p1_ins_attempts++ (<= 1,536) + g_ncores++ (<= 1,024).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_inc_add]` |
| `p1_ins_backsolve_add` | `18432` (insert_core_r41 S7->a0 back-solve adds/subs: t1_6(2)+a3(1)+t1_5(2)+a2(1)+a1(3)+a0(3) = 12/attempt (<= 1,024).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_backsolve_add]` |
| `p1_ins_backsolve_bit` | `36864` (insert_core_r41 S7->a0 back-solve bitwise ops: 4*S0(8) + 4*maj32(16) = 24/attempt (<= 1,024).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_backsolve_bit]` |
| `p1_ins_hash_bit` | `4608` (insert_core_r41 HT hash h = (a0 ^ (a0>>11) ^ (a0>>21)) & 2047 (2 XOR + 1 AND = 3/attempt, <= 1,024).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_hash_bit]` |
| `p1_ins_probe_ctrl_add` | `98304` (insert_core_r41 32-probe loop: h + p and p++ (2 adds/probe * 32 probes * 1,024 attempts).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_probe_ctrl_add]` |
| `p1_ins_probe_ctrl_and` | `49152` (insert_core_r41 32-probe loop: (h + p) & R41_HT_MASK (1 AND/probe * 32 * 1,024).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_probe_ctrl_and]` |
| `p1_ins_probe_ucmp` | `50688` (insert_core_r41 32-probe loop bound check p < 32 (<= 33 checks/attempt incl. exit * 1,024).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_probe_ucmp]` |
| `p1_ins_ht_idx_r16` | `49152` (insert_core_r41 g_ht_idx[slot] reads (<= 32 reads/attempt * 1,536 attempts at ab=12, w=16).) | `program_enforced_limit` | `196560` g | `[LEDGER-CITE:p1_ins_ht_idx_r16]` |
| `p1_ins_ht_empty_eq16` | `49152` (insert_core_r41 empty-slot comparison g_ht_idx[slot] == 0xffffu (<= 32 * 1,024 int16 eq).) | `program_enforced_limit` | `31` g | `[LEDGER-CITE:p1_ins_ht_empty_eq16]` |
| `p1_ins_ht_a0_w32` | `1024` (insert_core_r41 g_ht_a0[slot] = a0 writes (<= M_MAX = 1,024 at ab=12, w=32).) | `program_enforced_limit` | `401406` g | `[LEDGER-CITE:p1_ins_ht_a0_w32]` |
| `p1_ins_ht_idx_w16` | `1024` (insert_core_r41 g_ht_idx[slot] = ci writes (<= M_MAX = 1,024 at ab=12, w=16).) | `program_enforced_limit` | `204798` g | `[LEDGER-CITE:p1_ins_ht_idx_w16]` |
| `p1_insert_core_mem_ab10` | `26624` (insert_core_r41 writing all 26 core arrays g_c_*[1024] (incl. g_c_dw11, g_c_dw12; <= 1,024 * 26 = 26,624 writes at ) | `program_enforced_limit` | `100350` g | `[LEDGER-CITE:p1_insert_core_mem_ab10]` |
| `p1_ins_sigmas_bit` | `8192` (insert_core_r41 4 sigma computations S0/S1/s0/s1(a0) (4 * 2 = 8 XOR/insert, <= 704).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_sigmas_bit]` |
| `p1_ins_bl_slice_bit` | `51200` (insert_core_r41 14 disjoint Bloom slice masks/packs (10*1 + 4*3) + 14 (idx11 & 31u) + 14 (bl[...] |= mask) = 50 ops) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_bl_slice_bit]` |
| `p1_ins_bl_mask_add` | `71680` (insert_core_r41 14 bitmask32_fixed calls: 5 (0u - bit) subtractions per call (14 * 5 = 70/insert, <= 704).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_bl_mask_add]` |
| `p1_ins_bl_mask_bit` | `286720` (insert_core_r41 14 bitmask32_fixed calls: 5 * (1 AND + 3 x^(m&(x^(x<<k)))) = 20 bitwise ops/call (14 * 20 = 280/ins) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_bl_mask_bit]` |
| `p1_ins_bl_rmw_r32` | `14336` (insert_core_r41 14 Bloom RMW reads (<= 704 * 14 = 9,856 reads at ab=6, w=32).) | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p1_ins_bl_rmw_r32]` |
| `p1_ins_bl_rmw_w32` | `14336` (insert_core_r41 14 Bloom RMW writes (<= 704 * 14 = 9,856 writes at ab=6, w=32).) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_ins_bl_rmw_w32]` |
| `p2_mac_setup_mem` | `298180919664269211815903232` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase2_online_r41 macro s) | `worst_case` | `1566` g | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_k_ab6` | `54545290182488270454128640` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): Opus 39098 MINOR-7: 15 in) | `worst_case` | `6048` g | `[LEDGER-CITE:p2_mac_setup_k_ab6]` |
| `p2_mac_setup_alu` | `1432722955460025237261778944` (Upper bound (worst_case, NOT exact; Phase-2 early return may skip): phase2_online_r41 macro setup r=0..14 + w16..kw) | `worst_case` | `154` g | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_mac_loop_int64` | `7272705357668401262100481` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase2_online_r41 outer m) | `worst_case` | `314` g | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_draw_int32_eq` | `15618969080344439447283700271677440` (Per-draw do-while loop exit check (ctr != 0u) + HT exact a0 match checks (CAP_HT_PROBES/macro).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_draw_int32_eq]` |
| `p2_bl_mem_r32_ab6` | `994952638242875109740760583372800` (Cold Bloom Stages 4..13 word reads (ab=6, w=32) at McDiarmid p_hi=0.432543: SUM_BL_4_13 = 273,612,800 reads/macro () | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p2_bl_mem_r32_ab6]` |
| `p2_bl_cap_ucmp` | `27635863313111360415774388059635712` (Per-stage Bloom & HT cap/loop checks (cb1..cb13, cht, pr<32, cpr>=CAP, cmatch>=CAP) at M=1024, HT=4096.) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p2_bl_cap_ucmp]` |
| `p2_bl_r40_cnt_add` | `79952022118162916352824476786753536` (Bloom/HT counter increments (sum(BL1..13)+HT+3*HT_PROBES+MATCH+F5) + full round-40 10 adds on Stage 1 (10 * P2_CAP_) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_bl_r40_cnt_add]` |
| `p2_bl_r40_hash_bit` | `121201436554605066332283889766105088` (McDiarmid p_hi=0.432543: round-40 15 bitops (BL1=1,868,169,216) + Stage 1..9 & 2047u masks (3,301,900,288) + S0/S1/) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_bl_r40_hash_bit]` |
| `p2_ht_mem_r16_ab12` | `953248036639880344661806546944` (HT slot index reads g_ht_idx[slot] (CAP_HT_PROBES = 262,144/macro at ab=12, w=16).) | `program_enforced_limit` | `196560` g | `[LEDGER-CITE:p2_ht_mem_r16_ab12]` |
| `p2_ht_int16_eq` | `953248036639880344661806546944` (HT empty-slot check ci16 == 0xffffu (CAP_HT_PROBES = 262,144/macro).) | `program_enforced_limit` | `31` g | `[LEDGER-CITE:p2_ht_int16_eq]` |
| `p2_ht_mem_r32_ab12` | `953248036639880344661806546944` (HT key reads g_ht_a0[slot] (CAP_HT_PROBES = 262,144/macro at ab=12, w=32).) | `program_enforced_limit` | `393120` g | `[LEDGER-CITE:p2_ht_mem_r32_ab12]` |
| `p2_match_core_r32_ab10` | `290442761163713542514144182272` (phase2_verify_match core bank reads g_c_*[ci] (incl. g_c_dw11, g_c_dw12; UB 26 * CAP_MATCH/macro at ab=10, w=32).) | `program_enforced_limit` | `98208` g | `[LEDGER-CITE:p2_match_core_r32_ab10]` |
| `p2_match_compress41_mem_ab6` | `2845431425775756111818256285696` (sha256_compress41 ab=6 accesses across all 3,168 calls/macro (3072 head + 16*6 F5 hits): 247/call UB at ab=6, w=32 ) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p2_match_compress41_mem_ab6]` |
| `p2_match_scratch_ab4` | `290675487735158825801415131136` (phase2_verify_match non-core ab=4 accesses: g_b0_w[15] + g_cv1[0..7] (9*3,072) + F5 buffers (100*16) + 16 blk[i] re) | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_scratch_ab4]` |
| `p2_match_f5_out_w8_ab7` | `14894500572498130385340727296` (phase2_verify_match output byte writes across <= CAP_F5=16 F5 hits (256 * 16 at ab=7, w=8).) | `program_enforced_limit` | `3326` g | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `6672503529907717129345374879744` (phase2_verify_match + sha256_compress41 int32 adds/subs: 552*3,168 compress41 + 27*3,072 back-solve + 204*16 F5 hit) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `6874859283779390947627464916992` (phase2_verify_match + sha256_compress41 int32 bitwise ops: 551*3,168 compress41 + 47*3,072 back-solve + 40*16 F5 hi) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_ucmp32` | `993102461999885107606956539904` (phase2_verify_match + sha256_compress41 int32 ucmp checks: 85*3,168 compress41 + 1*3,072 (cf5>=16) + 47*16 F5 hit.) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p2_match_alu_ucmp32]` |
| `p2_match_alu_eq32` | `22399932501608516399828828160` (phase2_verify_match int32 eq checks: 2*3,072 (a0!=g_c_a0, ds0!=-DW13) + 1*16 (diff_d!=0).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` (r41_4br_sf_m1024_attack prologue/epilogue fixed stack-offset adjustment (sub sp, sp, #0x170; add sp, sp, #0x170).) | `exact` | `314` g | `[LEDGER-CITE:top_level_frame_add64]` |
| `top_level_ret_eq32` | `1` (r41_4br_sf_m1024_attack return-value status check forwarding phase2_online_r41() uint32 result (0/1).) | `exact` | `63` g | `[LEDGER-CITE:top_level_ret_eq32]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gate Expression | Citation Anchor |
|---|---|---|
| `p1_dfs_hdr_bool` | `26568819152759823261996721355718918144` g | `[LEDGER-CITE:p1_dfs_hdr_bool]` |
| `p1_dfs_b15_bool` | `161274786777229664573618359013933580288` g | `[LEDGER-CITE:p1_dfs_b15_bool]` |
| `p1_dfs_b15_inc15_bool` | `811450120326514240376928734256562176` g | `[LEDGER-CITE:p1_dfs_b15_inc15_bool]` |
| `p1_dfs_b14_chk_bool` | `50142021228452190301912285923715842048` g | `[LEDGER-CITE:p1_dfs_b14_chk_bool]` |
| `p1_dfs_b14_carry_bool` | `216203157306569616493306227008703823872` g | `[LEDGER-CITE:p1_dfs_b14_carry_bool]` |
| `p1_dfs_pass_inc15_bool` | `572788320230480640266067341828161536` g | `[LEDGER-CITE:p1_dfs_pass_inc15_bool]` |
| `p1_f13_lo7_bool` | `33789144432182972387638981194130915328` g | `[LEDGER-CITE:p1_f13_lo7_bool]` |
| `p1_rch_mux32_bool` | `306145481502498273245656682701258752` g | `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p2_r40_a0_lo11_bool` | `9573843705204681134533630579124994048` g | `[LEDGER-CITE:p2_r40_a0_lo11_bool]` |
| `p2_bl_mux32_bool` | `92530595356587385205890734253670400` g | `[LEDGER-CITE:p2_bl_mux32_bool]` |
| `top_level_call_ctrl_bool` | `3366` g | `[LEDGER-CITE:top_level_call_ctrl_bool]` |
| `p1_ctrl_we_build_p0` | `12263234324292561109653696` g | `[LEDGER-CITE:p1_ctrl_we_build_p0]` |
| `p1_ctrl_we_outer` | `2113391388436600983050662261228044288` g | `[LEDGER-CITE:p1_ctrl_we_outer]` |
| `p1_ctrl_we_eq14` | `1342266882609071730278672176036970496` g | `[LEDGER-CITE:p1_ctrl_we_eq14]` |
| `p1_ctrl_we_ins` | `3274381670460708156659730481152` g | `[LEDGER-CITE:p1_ctrl_we_ins]` |
| `p1_ctrl_we_rch` | `700901733742320452057635875499016192` g | `[LEDGER-CITE:p1_ctrl_we_rch]` |
| `p1_ctrl_we_w987` | `1914673290167894653459381616640` g | `[LEDGER-CITE:p1_ctrl_we_w987]` |
| `p2_ctrl_we_bl_ht_match` | `4344897795999475125898459558044499968` g | `[LEDGER-CITE:p2_ctrl_we_bl_ht_match]` |
| `p2_draw_direct_bool` | `611882624278154971433537648986882572288` g | `[LEDGER-CITE:p2_draw_direct_bool]` |
| `p2_hi24_setup_bool` | `53747937297903013353411300342890496` g | `[LEDGER-CITE:p2_hi24_setup_bool]` |
| `p2_bl_test_1hot_bool` | `113559995344571907915200746197394391040` g | `[LEDGER-CITE:p2_bl_test_1hot_bool]` |
### 6.3 Target Compressions (`N_41 = 70,987` g/compression)
| Item | Exact Count Expression | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `P2_MAC * 3168 = 11519965286541522719911968768` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Statement-Level Derivation of `r41_4br_sf_m1024_attack()` (Top Level)
- Prologue/epilogue (`sub sp, sp, #0x170; add sp, sp, #0x170`): `top_level_frame_add64` (`2 * 314 = 628` g).
- Three unconditional static calls: `top_level_call_ctrl_bool` (`3,366` g).
- Return status forward: `top_level_ret_eq32` (`63` g). Total: `4,057` g exact.

### 6.5 Complete AST/Line-Audited Conditional-Control & Masked-Update Table (`r41_4br_sf_m1024.c`)
Every runtime conditional-control statement (`if`, `continue`, `break`, conditional `return`, loop `while`, and `for`) in `r41_4br_sf_m1024.c` (`C:L1..L1508`, `proof.md:L298..L1805`, exact offset `297`), excluding the compile-time-folded netlist constructors in `bool_add32_const` (`C:L395-401`) and `bool_inc8` (`C:L414`), the straight-line `return`s of branchless `static inline` word helpers (`C:L268-336`, `C:L406`, `C:L420`, `C:L432-533`, `C:L943-965`), and the `do { } while (0)` macro terminators (`C:L386`, `C:L1278-1292`).

| `proof.md` Lines | C Lines | Statement / Region | Predicate / Lowering | Live State Mutated | Owning Ledger Row(s) |
|---|---|---|---|---|---|
| `L836-851` | `C:L539-554` | sha256_compress41 3 fixed for (16,25,41) | none (fixed bounds) | i (32b) | `p2_ctrl_we_bl_ht_match` |
| `L859-861` | `C:L562-564` | sha256_complete_2blk_r41 fixed for (14) | none (fixed bound) | i (32b) | `p2_ctrl_we_bl_ht_match` |
| `L874-883` | `C:L577-586` | phase0_init_r41 2 fixed for (64,4096) | none (fixed bounds) | i (32b) | `p1_ctrl_we_build_p0` |
| `L902` | `C:L605` | while (it->sp >= 0) (incl. exit sp==-1) | signed sp>=0 (scmp32=127) | alive, it->sp | `p1_rch_ctrl_scmp32 + p1_ctrl_we_rch` |
| `L903` | `C:L606` | if (c_rch_nodes >= CAP) return 0u; | we_iter = alive & ~cap_hit | c_rch_nodes(64b), ret(1b), alive | `p1_ctrl_we_rch` |
| `L908-911` | `C:L611-614` | if (b==32u) { *w_out=...; sp--; return 1u; } | we_found = we_iter & b_eq32 | w_out(32b), sp(32b), ret(1b) | `p1_ctrl_we_rch` |
| `L913-915` | `C:L616-618` | if (wb >= 2u) { sp--; continue; } | we_pop = we_iter & ~b_eq32 & wb_ge2 | sp(32b), alive | `p1_ctrl_we_rch` |
| `L936` | `C:L639` | if (s & 1) continue; | we_push = ~b_eq32 & ~wb_ge2 & ~s0 | nwb[sp], 7x frame(32b), sp(32b) | `p1_ctrl_we_rch` |
| `L947` | `C:L650` | return 0u; (exhausted stack) | ~alive_loop -> ret=0 | ret(1b) | `p1_ctrl_we_rch` |
| `L957` | `C:L660` | if (g_ncores>=1024 || att>=1536) return; | we_ins = ~(ge1024|ge1536) | g_p1_ins_attempts(32b) | `p1_ctrl_we_ins` |
| `L968-997` | `C:L671-700` | for (p<32) { if (ht_idx==0xffff) { ... break; } } | we_slot = we_p & empty, alive'&=~we_slot | ht_a0, ht_idx, 26x core, 14x bl, g_ncores | `p1_ctrl_we_ins` |
| `L1028-1030` | `C:L731-733` | if (dA5!=0) return cap_sat; if (c_w13>=CAP) cap_sat=1; | we_dA5, we_w13 | c_f13_lo7(64b), c_w13(32b), cap_sat(1b) | `p1_f13_lo7_bool` |
| `L1040-1044` | `C:L743-747` | 4x-d11 for (tw<4) + cap break + DW11 XOR | we_tw, cap_sat break, 2x mux | tw(32b), cap_sat(1b), dw11_k(32b) | `p1_ctrl_we_rch + p1_rch_sols_*` |
| `L1048-1061` | `C:L751-764` | while (rch12) + 4 if continue | we_12a..d chained and[1] | c_w12(32b), alive | `p1_ctrl_we_rch` |
| `L1070-1083` | `C:L773-786` | while (rch11) + 4 if continue | we_11a..d chained and[1] | c_c1(32b), alive | `p1_ctrl_we_rch` |
| `L1090-1098` | `C:L793-801` | while (rch10) + 3 if continue | we_10a..c chained and[1] | c_c2_global(64b), alive | `p1_ctrl_we_rch` |
| `L1106-1143` | `C:L809-846` | W[9..7] 3 nested do-while + 4 if + return 1u | we_w9/w8/w7, w!=0 && n_w<CAP, ret=1 | n_w(32b), w(32b), ret(1b), alive | `p1_ctrl_we_w987` |
| `L1148-1149` | `C:L851-852` | if (c_rch_nodes>=CAP) cap_sat=1; return cap_sat; | we_rch_cap | cap_sat(1b), ret(1b) | `p1_f13_lo7_bool` |
| `L1152-1165` | `C:L855-868` | TRY_W13 / F13_COSET_TRY_4 if (!nz) x8 cosets | we_coset=alive&~nz, 8b mask, prio enc, j=0..15 | coset_mask(8b), (w13,dw12)(64b), alive | `p1_f13_lo7_bool` |
| `L1167-1171` | `C:L870-874` | phase1_close_eq14_hit 4 early-return guards | we_eq14 = ~(g0|g1|g2|g3) | alive | `p1_ctrl_we_eq14` |
| `L1220-1223` | `C:L923-926` | dfs_b32 if (u_eq14>=BDET_EQ14) abort_w15=1; return; | abort_eq14 | u_eq14(32b), abort_w15(1b), u_pass(21b) | `p1_ctrl_we_eq14` |
| `L1293-1297` | `C:L996-1000` | dfs_bB for b15 + abort_w15 return + if (c15_hi) | act_b15, we_b15, carry-gated inc21 | u_w15_lo:hi(21b), b15(1b) | `p1_dfs_b15_bool` |
| `L1325-1336` | `C:L1028-1039` | dfs_bB affine par0/lin14/par1 | single-pass affine parity par(b14)=par0^(lin14&b14) | pass0, pass1 enables | `p1_dfs_b14_chk_bool` |
| `L1337-1366` | `C:L1040-1069` | dfs_bB unrolled b14=0/1 abort_pass/inc21/NEXT | abort_pass, abort_w15 latch, we_carry, 20b mux | abort_w15(1b), u_pass(21b), 19b+active | `p1_dfs_b14_carry_bool` |
| `L1411-1414` | `C:L1114-1117` | phase1_run_outer 4 early-return guards | we_outer | c_w15, c_pass, c_eq14 (3x64b) | `p1_ctrl_we_outer` |
| `L1493-1499` | `C:L1196-1202` | phase1_build_cores_r41 3 fixed for (wh,wl,out) | none (fixed bounds) | wh, wl, out (3x64b) | `p1_ctrl_we_build_p0` |
| `L1506-1567` | `C:L1209-1270` | phase2_verify_match 4 if return 0 + for(16) + return 1 | we_a0, we_ds0, we_f5, we_diff | cf5(32b), ret(1b), out_m0/m1(256B), i | `p2_ctrl_we_bl_ht_match` |
| `L1593-1607` | `C:L1296-1310` | phase2_online_r41 mh, ml, r fixed for loops | none (early-ret via alive) | mh, ml, r | `p2_mac_loop_int64 + p2_ctrl_we_bl_ht_match` |
| `L1641-1794` | `C:L1344-1497` | do { hi 24b outer + do { lo 8b inner (r=15..39) | bool_inc8, lo8 split, bool_add32_const, R_STEP_M | hi(24b), lo(8b), a..h, w17..w39 | `p2_hi24_setup_bool + p2_draw_direct_bool` |
| `L1728-1738` | `C:L1431-1441` | Stages 0..3: BL_TEST_1HOT + if (_bh && cb < CAP) | macro-inlined 1-hot AND-XOR (4,263 g, 0 calls) | cb1..cb4(32b), alive | `p2_bl_test_1hot_bool + p2_ctrl_we_bl_ht_match` |
| `L1741-1761` | `C:L1444-1464` | Stages 4..13: if (bl_test && cb < CAP) | we_bl{s} = we_{s-1} & hit & lt | cb5..cb13, cht(32b), alive | `p2_bl_mem_r32_ab6 + p2_bl_mux32_bool + p2_ctrl_we_bl_ht_match` |
| `L1765-1774` | `C:L1468-1477` | for (pr<32) + 3 break + if (eq) + if (match) return 1u | we_cpr, we_nonempty, we_eq, we_match, we_hit | cpr, cmatch, pr, slot, ret(1b) | `p2_ctrl_we_bl_ht_match` |
| `L1791-1797` | `C:L1494-1500` | } while (lo != 0u); hi++; } while (hi < 2^24); return 0u; | we_lo, we_hi, alive | lo(8b), hi(24b), alive | `p2_ctrl_we_bl_ht_match + p2_hi24_setup_bool` |
| `L1804` | `C:L1507` | r41_4br_sf_m1024_attack 3 static calls + return | unconditional PC/lr/FSM circuit | PC(64b), lr(64b), FSM(2b), ret(32b) | `top_level_call_ctrl_bool` |

## 7. Verbatim Freestanding C99 Source (`r41_4br_sf_m1024.c`, SHA-256 `bae82161a8e3ecba1692c4f758630772d34da0ae05a6c0718ae6f17fd2fa2576`)
```c
/* Freestanding C99 implementation of SHA-256 r=41 ordinary 2-block collision
 * algorithm R8: sign-flipped Route B s=26 differential path (|F_5| = 18,112,
 * opposite-sign r=19 carry cancellation, 148-bit outer family) + 4-branch
 * B0..B3 hoisted F_15_SUPER(c19=0,c26=0) x F_14_sub0 + 4-DW12 (8-coset F_13[96])
 * + 4x-d11 twins (TW0..TW3, |W16|=64/64/96/96) post-dA5 + iterative rch_iter_next
 * (P1_CAP_RCH_NODES_WIN = 2^34) + M_max=1024 disjoint 14-stage B=2048 HT=4096 Phase 2
 * (sha256-r41-prefix-v1).
 *
 * Differential path design credit: b7af411c-baf7-48e7-ad2a-70ad710a9bb4.
 *
 * Build verification:
 *   clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables \
 *         -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow \
 *         -Wframe-larger-than=4096 -c r41_4br_sf_m1024.c -o r41_4br_sf_m1024.o
 * External symbol: independent_uniform_random256 (0 gates in collision-gates-v3).
 * Zero stack-local arrays, zero variable shifts, zero floating-point, zero libc.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* ===================== Compile-Time Parameters & Caps ===================== */
#define R41_M_MAX           1024u
#define R41_BL_STAGES       14u
#define R41_BL_WORDS        64u     /* 64 * 32 = 2048 bits (ab = 6 over w=32) */
#define R41_HT_SIZE         4096u   /* ab = 12 open-addressing hash table */
#define R41_HT_MASK         4095u
#define R41_HT_MAX_PROBE    32u

/* Phase-1 window budget: P1_G_WIN_HI * P1_G_WIN_LO windows of 2^36 outers each
 * Locked with +1.00 b H4 reserve (rho >= 0.50), H5 rho_w = 0.635, and eq14/out = 3.6854
 * (131k-outer live bootstrap 99% LCB) for lam_eff = 535.0 */
#define R41_P1_WIN_OUTERS   68719476736ULL          /* 2^36 outers/window */
#define R41_P1_G_WIN_HI     274877906944ULL         /* 2^38 */
#define R41_P1_G_WIN_LO     58090347107ULL          /* P1_G_WIN = 15,967,753,026,422,605,611,008 */

/* Program-enforced Phase-1 per-window caps with whole-unit per-outer B_det */
#define P1_BDET_W15         1048576u                /* 2^20 max b15 steps/outer */
#define P1_BDET_PASS        1048576u                /* 2^20 max par==0 steps/outer */
#define P1_BDET_EQ14        65536u                  /* 2^16 max eq14 leaves/outer */
#define P1_CAP_W15          112150186033152ULL      /* 1632 * 2^36 (mean 1590.8) */
#define P1_CAP_PASS         79164837199872ULL       /* 1152 * 2^36 (mean 1106.5) */
#define P1_CAP_EQ14         292057776128ULL         /* 4.25 * 2^36 (8.4M-outer C mean 4.0016; sized @ 3.6854 LCB) */
#define P1_CAP_F13_LO7      292057776128ULL         /* 4.25 * 2^36 (8.4M-outer C mean 4.0016 (w13,dw12) calls/outer) */
#define P1_CAP_W13          16384u                  /* mean 8,192/win */
#define P1_CAP_W12          512u                    /* 4x R7k; mean ~10.96/win across 4x-d11 */
#define P1_CAP_C1           32u                     /* 4x R7k; mean ~3.4e-4/win across 4x-d11 */
#define P1_CAP_C2_GLOBAL    527765581332480ULL      /* 4x R7k (~2^48.9, >40x unreserved mean @ lam~900) */
#define P1_CAP_RCH_NODES_WIN 17179869184ULL         /* 2^34 (4x R7k; 4.013x rch12 nodes -> Markov <= 1.880e-4) */
#define P1_CAP_W9_SOLS      64u                     /* max W[9] sols per C2 hit (H5 measured kept64=0.9950) */
#define P1_CAP_W8_SOLS      64u                     /* max W[8] sols per W[9] sol (H5 measured kept64=0.9951) */
#define P1_CAP_W7_SOLS      128u                    /* max W[7] sols per W[8] sol (H5 measured kept128=0.8047) */
#define P1_CAP_INS_ATTEMPTS 1536u                   /* max insert_core_r41 attempts (M_max=1024 + 512 spare) */

/* Phase-2 macro budget (K_MACRO = 2^32 draws/macro; locked for Panjer p_s18 >= 0.485 on 48-way Bonf+HT) */
#define R41_P2_G_MAC_HI     1099511627776ULL        /* 2^40 */
#define R41_P2_G_MAC_LO     3307243495176ULL        /* P2_G_MAC = 3,636,352,678,832,551,363,608,576 */

/* Program-enforced Phase-2 per-macro 14-stage Bloom/HT/match caps (McDiarmid p_hi = 0.432543, t=0.039, 14-stage union 5.43e-5) */
#define P2_CAP_BL1          1868169216u
#define P2_CAP_BL2          810418176u
#define P2_CAP_BL3          352059392u
#define P2_CAP_BL4          153288704u
#define P2_CAP_BL5          66977792u
#define P2_CAP_BL6          29425664u
#define P2_CAP_BL7          13041664u
#define P2_CAP_BL8          5832704u
#define P2_CAP_BL9          2686976u
#define P2_CAP_BL10         1245184u
#define P2_CAP_BL11         589824u
#define P2_CAP_BL12         327680u
#define P2_CAP_BL13         196608u
#define P2_CAP_HT           131072u
#define P2_CAP_HT_PROBES    262144u
#define P2_CAP_MATCH        3072u                   /* 3.00x mean (1024) */
#define P2_CAP_F5           16u                     /* mean 0.00432/macro */

/* Fixed FIPS-180-4 SHA-256 constants (target specification) */
static const uint32_t SHA256_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const uint32_t SHA256_K[41] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u,
    0xa2bfe8a1u
};

/* Sign-flipped Route B s=26 differential path constants (credit: b7af411c) */
#define DW17_CONST          0x80000000u
#define DW16_CONST          0xeeffe000u
#define DW15_CONST          0x09fe0000u
#define DW14_B0             0x7eabbe80u
#define DW13_CONST          0x20c810a2u
#define DW12_REF            0xffdfd000u
#define DW12_TWIN_E05       0xffe05000u
#define DW12_TWIN_E03       0xffe03000u
#define DW12_TWIN_DFB       0xffdfb000u
#define DW11_TW0            0x0c03b9a8u     /* |W16|=64 (B6) */
#define DW11_TW1            0x0c03c9a8u     /* |W16|=64 (B6) */
#define DW11_TW2            0xec03b968u     /* |W16|=96 (B6 + 32 extra) */
#define DW11_TW3            0xec03c968u     /* |W16|=96 (B6 + 32 extra) */
#define DW11_XOR_B0         0x00007000u     /* TW0 ^ TW1 */
#define DW11_XOR_B1         0xe00000c0u     /* TW0 ^ TW2 */
#define K40_PLUS_IV0        0x0cc9cf08u     /* (0xa2bfe8a1u + 0x6a09e667u) mod 2^32 */

/* b7 outer 148-bit free family constants */
#define B7_RCA              0x0b4d133cu
#define B7_RCE              0x8aa5001au
#define B7_RW17             0x9f925b84u
#define B7_RW16             0xfd0c39adu
#define B7_A18_CONST        0xaadf6ec0u     /* B7_RCA + B7_RW17 */
#define B7_E18_CONST        0x2a375b9eu     /* B7_RCE + B7_RW17 */
#define B7_CXA              0xa2140240u
#define B7_MA19             0x22140240u
#define B7_A1_19            0x02000040u
#define B7_A2_19            0x20140200u
#define B7_ME20             0x00082200u
#define B7_E1_20            0x00000200u
#define B7_E2_20            0x00082000u
#define B7_ME19             0x20040200u
#define B7_DE18             0x7ffffe00u
#define B7_C0M              0x58a91495u
#define B7_C0V              0x50081084u
#define B7_C2M              0x50a11494u
#define B7_C2V              0x40001084u
#define B7_C4V              0x40000200u

/* F_13[96] 8-coset partition for DW13 = 0x20c810a2 across 4 DW12 values:
 * Group A (lo7 in {0x78,0x79,0x7c,0x7d}) -> targets {0x3f6000, 0x3fe000, 0x406000} (ffdfd/ffe05)
 * Group B (lo7 in {0x70,0x71,0x74,0x75}) -> targets {0x3fa000, 0x402000, 0x40a000} (ffe03/ffdfb)
 * Each target-slice within a coset has 4 words generated by {F13_G1, F13_G2} (0 mod 128). */
#define F13_G1              0x00000080u
#define F13_G2              0x00440000u
/* Group A bases: [coset][0=3f6000, 1=3fe000, 2=406000] */
#define F13_A0_T0 0x8f387c78u
#define F13_A0_T1 0x8f3a7c78u
#define F13_A0_T2 0x8fbc7c78u
#define F13_A1_T0 0x8f3a7479u
#define F13_A1_T1 0x8f387479u
#define F13_A1_T2 0x8fbe7479u
#define F13_A2_T0 0xcfb87e7cu
#define F13_A2_T1 0xcfba7e7cu
#define F13_A2_T2 0xcf3c7e7cu
#define F13_A3_T0 0xcfba767du
#define F13_A3_T1 0xcfb8767du
#define F13_A3_T2 0xcf3e767du
/* Group B bases: [coset][0=3fa000, 1=402000, 2=40a000] */
#define F13_B0_T0 0x0f3a7870u
#define F13_B0_T1 0x0fbc7870u
#define F13_B0_T2 0x0fbe7870u
#define F13_B1_T0 0x0f387071u
#define F13_B1_T1 0x0fbe7071u
#define F13_B1_T2 0x0fbc7071u
#define F13_B2_T0 0x4fba7a74u
#define F13_B2_T1 0x4f3c7a74u
#define F13_B2_T2 0x4f3e7a74u
#define F13_B3_T0 0x4fb87275u
#define F13_B3_T1 0x4f3e7275u
#define F13_B3_T2 0x4f3c7275u

/* ===================== Static .bss Storage (Zero Local Arrays) ============ */
/* Core bank: M_max = 1024 (ab=10) -> 26 * 4 * 1024 = 106,496 B (incl. g_c_dw11, g_c_dw12) */
static uint32_t g_c_a0[R41_M_MAX];
static uint32_t g_c_s7_a7[R41_M_MAX];
static uint32_t g_c_s7_a6[R41_M_MAX];
static uint32_t g_c_s7_a5[R41_M_MAX];
static uint32_t g_c_s7_a4[R41_M_MAX];
static uint32_t g_c_s7_e7[R41_M_MAX];
static uint32_t g_c_s7_e6[R41_M_MAX];
static uint32_t g_c_s7_e5[R41_M_MAX];
static uint32_t g_c_s7_e4[R41_M_MAX];
static uint32_t g_c_w7[R41_M_MAX];
static uint32_t g_c_w8[R41_M_MAX];
static uint32_t g_c_w9[R41_M_MAX];
static uint32_t g_c_w10[R41_M_MAX];
static uint32_t g_c_w11[R41_M_MAX];
static uint32_t g_c_w12[R41_M_MAX];
static uint32_t g_c_w13[R41_M_MAX];
static uint32_t g_c_w14[R41_M_MAX];
static uint32_t g_c_w15[R41_M_MAX];
static uint32_t g_c_dw7[R41_M_MAX];
static uint32_t g_c_dw8[R41_M_MAX];
static uint32_t g_c_dw9[R41_M_MAX];
static uint32_t g_c_dw10[R41_M_MAX];
static uint32_t g_c_dw11[R41_M_MAX];
static uint32_t g_c_dw12[R41_M_MAX];
static uint32_t g_c_br[R41_M_MAX];
static uint32_t g_c_a1[R41_M_MAX];

/* 14-stage disjoint Bloom filter: 14 * 64 * 4 B = 3,584 B (each stage ab=6, w=32) */
static uint32_t g_bl0[R41_BL_WORDS];
static uint32_t g_bl1[R41_BL_WORDS];
static uint32_t g_bl2[R41_BL_WORDS];
static uint32_t g_bl3[R41_BL_WORDS];
static uint32_t g_bl4[R41_BL_WORDS];
static uint32_t g_bl5[R41_BL_WORDS];
static uint32_t g_bl6[R41_BL_WORDS];
static uint32_t g_bl7[R41_BL_WORDS];
static uint32_t g_bl8[R41_BL_WORDS];
static uint32_t g_bl9[R41_BL_WORDS];
static uint32_t g_bl10[R41_BL_WORDS];
static uint32_t g_bl11[R41_BL_WORDS];
static uint32_t g_bl12[R41_BL_WORDS];
static uint32_t g_bl13[R41_BL_WORDS];

/* Open-addressing hash table for exact A0_req lookup (ab=12) */
static uint32_t g_ht_a0[R41_HT_SIZE];                /* ab=12, 16,384 B */
static uint16_t g_ht_idx[R41_HT_SIZE];               /* ab=12, 8,192 B */

/* Three non-aliasing iterative zero-recursion rch_iter_next static stacks (ab=6 each) */
typedef struct {
    uint32_t b[33], w[33], bw_c[33], cy_e[33], bw_ka[33], nwb[33];
    int32_t  c_eq[33];
    int32_t  sp;
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
} rch_iter_t;

static rch_iter_t g_rch12;
static rch_iter_t g_rch11;
static rch_iter_t g_rch10;

/* Scratch & output buffers (static .bss, zero stack-local arrays) */
static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];                            /* ab=3, 32 B */
static uint32_t g_b0_w[16];                          /* ab=4, 64 B */
static uint32_t g_w_sched[64];                       /* ab=6, 256 B */
static uint32_t g_m1_w[16];                          /* ab=4, 64 B */
static uint32_t g_m1p_w[16];                         /* ab=4, 64 B */
static uint32_t g_pad_w[16];                         /* ab=4, 64 B */
static uint32_t g_cv1[8];                            /* ab=3, 32 B */
static uint32_t g_cv2[8];                            /* ab=3, 32 B */
static uint32_t g_dig0[8];                           /* ab=3, 32 B */
static uint32_t g_dig1[8];                           /* ab=3, 32 B */

/* Output colliding 128-byte messages (256 B total) */
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    /* Precomputed outer-invariant bit-planes */
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X, NE13_DA9_XOR;
    /* Per-outer split (6+15)-bit pure-Boolean step counters + 1-bit abort latch */
    uint32_t u_w15_lo, u_w15_hi, u_pass_lo, u_pass_hi, u_eq14, abort_w15;
    /* Per-window & global caps */
    uint64_t c_w15, c_pass, c_eq14, c_f13_lo7, c_c2_global, c_rch_nodes;
    uint32_t c_w13, c_w12, c_c1;
} p1_ctx_t;

static p1_ctx_t g_p1;

/* ===================== Bitwise & Constant-Shift Helpers =================== */
static inline uint32_t ror32_2(uint32_t x)  { return (x >> 2u)  | (x << 30u); }
static inline uint32_t ror32_6(uint32_t x)  { return (x >> 6u)  | (x << 26u); }
static inline uint32_t ror32_7(uint32_t x)  { return (x >> 7u)  | (x << 25u); }
static inline uint32_t ror32_11(uint32_t x) { return (x >> 11u) | (x << 21u); }
static inline uint32_t ror32_13(uint32_t x) { return (x >> 13u) | (x << 19u); }
static inline uint32_t ror32_17(uint32_t x) { return (x >> 17u) | (x << 15u); }
static inline uint32_t ror32_18(uint32_t x) { return (x >> 18u) | (x << 14u); }
static inline uint32_t ror32_19(uint32_t x) { return (x >> 19u) | (x << 13u); }
static inline uint32_t ror32_22(uint32_t x) { return (x >> 22u) | (x << 10u); }
static inline uint32_t ror32_25(uint32_t x) { return (x >> 25u) | (x << 7u);  }

static inline uint32_t S0(uint32_t x) { return ror32_2(x) ^ ror32_13(x) ^ ror32_22(x); }
static inline uint32_t S1(uint32_t x) { return ror32_6(x) ^ ror32_11(x) ^ ror32_25(x); }
static inline uint32_t s0(uint32_t x) { return ror32_7(x) ^ ror32_18(x) ^ (x >> 3u);   }
static inline uint32_t s1(uint32_t x) { return ror32_17(x) ^ ror32_19(x) ^ (x >> 10u); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return g ^ (e & (f ^ g)); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return b ^ ((a ^ b) & (c ^ b)); }

/* ===================== Direct Boolean Netlist Primitives ================== */
static inline uint32_t bool_mux1(uint32_t s, uint32_t a, uint32_t b) {
    return a ^ (s & (b ^ a)); /* 3 gates: 2 XOR + 1 AND */
}

/* Exact 32-to-1 MUX bit extraction (31 1-bit MUXes = 93 gates, 0 var shifts) */
static inline uint32_t bool_get_bit32(uint32_t w, uint32_t b5) {
    uint32_t s0b = b5 & 1u, s1b = (b5 >> 1u) & 1u, s2b = (b5 >> 2u) & 1u;
    uint32_t s3b = (b5 >> 3u) & 1u, s4b = (b5 >> 4u) & 1u;
    uint32_t m0  = bool_mux1(s0b, (w >> 0u)&1u,  (w >> 1u)&1u);
    uint32_t m1  = bool_mux1(s0b, (w >> 2u)&1u,  (w >> 3u)&1u);
    uint32_t m2  = bool_mux1(s0b, (w >> 4u)&1u,  (w >> 5u)&1u);
    uint32_t m3  = bool_mux1(s0b, (w >> 6u)&1u,  (w >> 7u)&1u);
    uint32_t m4  = bool_mux1(s0b, (w >> 8u)&1u,  (w >> 9u)&1u);
    uint32_t m5  = bool_mux1(s0b, (w >> 10u)&1u, (w >> 11u)&1u);
    uint32_t m6  = bool_mux1(s0b, (w >> 12u)&1u, (w >> 13u)&1u);
    uint32_t m7  = bool_mux1(s0b, (w >> 14u)&1u, (w >> 15u)&1u);
    uint32_t m8  = bool_mux1(s0b, (w >> 16u)&1u, (w >> 17u)&1u);
    uint32_t m9  = bool_mux1(s0b, (w >> 18u)&1u, (w >> 19u)&1u);
    uint32_t m10 = bool_mux1(s0b, (w >> 20u)&1u, (w >> 21u)&1u);
    uint32_t m11 = bool_mux1(s0b, (w >> 22u)&1u, (w >> 23u)&1u);
    uint32_t m12 = bool_mux1(s0b, (w >> 24u)&1u, (w >> 25u)&1u);
    uint32_t m13 = bool_mux1(s0b, (w >> 26u)&1u, (w >> 27u)&1u);
    uint32_t m14 = bool_mux1(s0b, (w >> 28u)&1u, (w >> 29u)&1u);
    uint32_t m15 = bool_mux1(s0b, (w >> 30u)&1u, (w >> 31u)&1u);
    uint32_t n0 = bool_mux1(s1b, m0, m1),   n1 = bool_mux1(s1b, m2, m3);
    uint32_t n2 = bool_mux1(s1b, m4, m5),   n3 = bool_mux1(s1b, m6, m7);
    uint32_t n4 = bool_mux1(s1b, m8, m9),   n5 = bool_mux1(s1b, m10, m11);
    uint32_t n6 = bool_mux1(s1b, m12, m13), n7 = bool_mux1(s1b, m14, m15);
    uint32_t p0 = bool_mux1(s2b, n0, n1),   p1 = bool_mux1(s2b, n2, n3);
    uint32_t p2 = bool_mux1(s2b, n4, n5),   p3 = bool_mux1(s2b, n6, n7);
    uint32_t q0 = bool_mux1(s3b, p0, p1),   q1 = bool_mux1(s3b, p2, p3);
    return bool_mux1(s4b, q0, q1);
}

static inline uint32_t bitmask32_fixed(uint32_t b5) {
    uint32_t x = 1u;
    uint32_t m0 = 0u - (b5 & 1u);         x = x ^ (m0 & (x ^ (x << 1u)));
    uint32_t m1 = 0u - ((b5 >> 1u) & 1u); x = x ^ (m1 & (x ^ (x << 2u)));
    uint32_t m2 = 0u - ((b5 >> 2u) & 1u); x = x ^ (m2 & (x ^ (x << 4u)));
    uint32_t m3 = 0u - ((b5 >> 3u) & 1u); x = x ^ (m3 & (x ^ (x << 8u)));
    uint32_t m4 = 0u - ((b5 >> 4u) & 1u); x = x ^ (m4 & (x ^ (x << 16u)));
    return x;
}

static inline void bl_set(uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    bl[(idx11 >> 5u) & 63u] |= bitmask32_fixed(idx11 & 31u);
}

static inline uint32_t bl_test(const uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    return bool_get_bit32(bl[(idx11 >> 5u) & 63u], idx11 & 31u);
}

/* Exact 1-hot AND-XOR 2048->1 Bloom probe (4,263 g vs 6,141 g fallback),
 * macro-inlined at hot Stages 0..3 (98.86% of probes; zero call overhead):
 * 6->64 decoder: two 3->8 (2*12g) + 8x8 AND grid (64g) = 88g.
 * 5->32 decoder: 3->8 (12g) + 2->4 (4g) + 8x4 AND grid (32g) = 48g.
 * Word select: 64*32 AND + 63*32 XOR = 4,064g (1-bit fanout = 0g).
 * Bit select: 32 AND + 31 XOR = 63g. Total = 4,263 g (0 local arrays, 0 var shifts). */
#define BL_TEST_1HOT(bl, idx11, out_v) do { \
    uint32_t _bt_b0 = ((idx11) >> 0u) & 1u, _bt_b1 = ((idx11) >> 1u) & 1u, _bt_b2 = ((idx11) >> 2u) & 1u; \
    uint32_t _bt_b3 = ((idx11) >> 3u) & 1u, _bt_b4 = ((idx11) >> 4u) & 1u; \
    uint32_t _bt_b5 = ((idx11) >> 5u) & 1u, _bt_b6 = ((idx11) >> 6u) & 1u, _bt_b7 = ((idx11) >> 7u) & 1u; \
    uint32_t _bt_b8 = ((idx11) >> 8u) & 1u, _bt_b9 = ((idx11) >> 9u) & 1u, _bt_b10 = ((idx11) >> 10u) & 1u; \
    uint32_t _bt_l20=(_bt_b1^1u)&(_bt_b0^1u), _bt_l21=(_bt_b1^1u)&_bt_b0, _bt_l22=_bt_b1&(_bt_b0^1u), _bt_l23=_bt_b1&_bt_b0; \
    uint32_t _bt_l3a0=(_bt_b3^1u)&(_bt_b2^1u), _bt_l3a1=(_bt_b3^1u)&_bt_b2, _bt_l3a2=_bt_b3&(_bt_b2^1u), _bt_l3a3=_bt_b3&_bt_b2; \
    uint32_t _bt_l30=_bt_l3a0&(_bt_b4^1u), _bt_l31=_bt_l3a1&(_bt_b4^1u), _bt_l32=_bt_l3a2&(_bt_b4^1u), _bt_l33=_bt_l3a3&(_bt_b4^1u); \
    uint32_t _bt_l34=_bt_l3a0&_bt_b4,      _bt_l35=_bt_l3a1&_bt_b4,      _bt_l36=_bt_l3a2&_bt_b4,      _bt_l37=_bt_l3a3&_bt_b4; \
    uint32_t _bt_hlo20=(_bt_b6^1u)&(_bt_b5^1u), _bt_hlo21=(_bt_b6^1u)&_bt_b5, _bt_hlo22=_bt_b6&(_bt_b5^1u), _bt_hlo23=_bt_b6&_bt_b5; \
    uint32_t _bt_hlo0=_bt_hlo20&(_bt_b7^1u), _bt_hlo1=_bt_hlo21&(_bt_b7^1u), _bt_hlo2=_bt_hlo22&(_bt_b7^1u), _bt_hlo3=_bt_hlo23&(_bt_b7^1u); \
    uint32_t _bt_hlo4=_bt_hlo20&_bt_b7,      _bt_hlo5=_bt_hlo21&_bt_b7,      _bt_hlo6=_bt_hlo22&_bt_b7,      _bt_hlo7=_bt_hlo23&_bt_b7; \
    uint32_t _bt_hhi20=(_bt_b9^1u)&(_bt_b8^1u), _bt_hhi21=(_bt_b9^1u)&_bt_b8, _bt_hhi22=_bt_b9&(_bt_b8^1u), _bt_hhi23=_bt_b9&_bt_b8; \
    uint32_t _bt_hhi0=_bt_hhi20&(_bt_b10^1u), _bt_hhi1=_bt_hhi21&(_bt_b10^1u), _bt_hhi2=_bt_hhi22&(_bt_b10^1u), _bt_hhi3=_bt_hhi23&(_bt_b10^1u); \
    uint32_t _bt_hhi4=_bt_hhi20&_bt_b10,      _bt_hhi5=_bt_hhi21&_bt_b10,      _bt_hhi6=_bt_hhi22&_bt_b10,      _bt_hhi7=_bt_hhi23&_bt_b10; \
    uint32_t _bt_acc = 0u, _bt_out = 0u; \
    _bt_acc^=(0u-(_bt_hhi0&_bt_hlo0))&(bl)[0u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo1))&(bl)[1u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo2))&(bl)[2u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo3))&(bl)[3u]; \
    _bt_acc^=(0u-(_bt_hhi0&_bt_hlo4))&(bl)[4u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo5))&(bl)[5u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo6))&(bl)[6u]; _bt_acc^=(0u-(_bt_hhi0&_bt_hlo7))&(bl)[7u]; \
    _bt_acc^=(0u-(_bt_hhi1&_bt_hlo0))&(bl)[8u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo1))&(bl)[9u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo2))&(bl)[10u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo3))&(bl)[11u]; \
    _bt_acc^=(0u-(_bt_hhi1&_bt_hlo4))&(bl)[12u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo5))&(bl)[13u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo6))&(bl)[14u]; _bt_acc^=(0u-(_bt_hhi1&_bt_hlo7))&(bl)[15u]; \
    _bt_acc^=(0u-(_bt_hhi2&_bt_hlo0))&(bl)[16u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo1))&(bl)[17u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo2))&(bl)[18u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo3))&(bl)[19u]; \
    _bt_acc^=(0u-(_bt_hhi2&_bt_hlo4))&(bl)[20u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo5))&(bl)[21u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo6))&(bl)[22u]; _bt_acc^=(0u-(_bt_hhi2&_bt_hlo7))&(bl)[23u]; \
    _bt_acc^=(0u-(_bt_hhi3&_bt_hlo0))&(bl)[24u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo1))&(bl)[25u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo2))&(bl)[26u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo3))&(bl)[27u]; \
    _bt_acc^=(0u-(_bt_hhi3&_bt_hlo4))&(bl)[28u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo5))&(bl)[29u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo6))&(bl)[30u]; _bt_acc^=(0u-(_bt_hhi3&_bt_hlo7))&(bl)[31u]; \
    _bt_acc^=(0u-(_bt_hhi4&_bt_hlo0))&(bl)[32u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo1))&(bl)[33u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo2))&(bl)[34u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo3))&(bl)[35u]; \
    _bt_acc^=(0u-(_bt_hhi4&_bt_hlo4))&(bl)[36u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo5))&(bl)[37u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo6))&(bl)[38u]; _bt_acc^=(0u-(_bt_hhi4&_bt_hlo7))&(bl)[39u]; \
    _bt_acc^=(0u-(_bt_hhi5&_bt_hlo0))&(bl)[40u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo1))&(bl)[41u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo2))&(bl)[42u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo3))&(bl)[43u]; \
    _bt_acc^=(0u-(_bt_hhi5&_bt_hlo4))&(bl)[44u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo5))&(bl)[45u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo6))&(bl)[46u]; _bt_acc^=(0u-(_bt_hhi5&_bt_hlo7))&(bl)[47u]; \
    _bt_acc^=(0u-(_bt_hhi6&_bt_hlo0))&(bl)[48u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo1))&(bl)[49u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo2))&(bl)[50u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo3))&(bl)[51u]; \
    _bt_acc^=(0u-(_bt_hhi6&_bt_hlo4))&(bl)[52u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo5))&(bl)[53u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo6))&(bl)[54u]; _bt_acc^=(0u-(_bt_hhi6&_bt_hlo7))&(bl)[55u]; \
    _bt_acc^=(0u-(_bt_hhi7&_bt_hlo0))&(bl)[56u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo1))&(bl)[57u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo2))&(bl)[58u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo3))&(bl)[59u]; \
    _bt_acc^=(0u-(_bt_hhi7&_bt_hlo4))&(bl)[60u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo5))&(bl)[61u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo6))&(bl)[62u]; _bt_acc^=(0u-(_bt_hhi7&_bt_hlo7))&(bl)[63u]; \
    _bt_out^=(_bt_l30&_bt_l20)&((_bt_acc>>0u)&1u); _bt_out^=(_bt_l30&_bt_l21)&((_bt_acc>>1u)&1u); _bt_out^=(_bt_l30&_bt_l22)&((_bt_acc>>2u)&1u); _bt_out^=(_bt_l30&_bt_l23)&((_bt_acc>>3u)&1u); \
    _bt_out^=(_bt_l31&_bt_l20)&((_bt_acc>>4u)&1u); _bt_out^=(_bt_l31&_bt_l21)&((_bt_acc>>5u)&1u); _bt_out^=(_bt_l31&_bt_l22)&((_bt_acc>>6u)&1u); _bt_out^=(_bt_l31&_bt_l23)&((_bt_acc>>7u)&1u); \
    _bt_out^=(_bt_l32&_bt_l20)&((_bt_acc>>8u)&1u); _bt_out^=(_bt_l32&_bt_l21)&((_bt_acc>>9u)&1u); _bt_out^=(_bt_l32&_bt_l22)&((_bt_acc>>10u)&1u); _bt_out^=(_bt_l32&_bt_l23)&((_bt_acc>>11u)&1u); \
    _bt_out^=(_bt_l33&_bt_l20)&((_bt_acc>>12u)&1u); _bt_out^=(_bt_l33&_bt_l21)&((_bt_acc>>13u)&1u); _bt_out^=(_bt_l33&_bt_l22)&((_bt_acc>>14u)&1u); _bt_out^=(_bt_l33&_bt_l23)&((_bt_acc>>15u)&1u); \
    _bt_out^=(_bt_l34&_bt_l20)&((_bt_acc>>16u)&1u); _bt_out^=(_bt_l34&_bt_l21)&((_bt_acc>>17u)&1u); _bt_out^=(_bt_l34&_bt_l22)&((_bt_acc>>18u)&1u); _bt_out^=(_bt_l34&_bt_l23)&((_bt_acc>>19u)&1u); \
    _bt_out^=(_bt_l35&_bt_l20)&((_bt_acc>>20u)&1u); _bt_out^=(_bt_l35&_bt_l21)&((_bt_acc>>21u)&1u); _bt_out^=(_bt_l35&_bt_l22)&((_bt_acc>>22u)&1u); _bt_out^=(_bt_l35&_bt_l23)&((_bt_acc>>23u)&1u); \
    _bt_out^=(_bt_l36&_bt_l20)&((_bt_acc>>24u)&1u); _bt_out^=(_bt_l36&_bt_l21)&((_bt_acc>>25u)&1u); _bt_out^=(_bt_l36&_bt_l22)&((_bt_acc>>26u)&1u); _bt_out^=(_bt_l36&_bt_l23)&((_bt_acc>>27u)&1u); \
    _bt_out^=(_bt_l37&_bt_l20)&((_bt_acc>>28u)&1u); _bt_out^=(_bt_l37&_bt_l21)&((_bt_acc>>29u)&1u); _bt_out^=(_bt_l37&_bt_l22)&((_bt_acc>>30u)&1u); _bt_out^=(_bt_l37&_bt_l23)&((_bt_acc>>31u)&1u); \
    (out_v) = _bt_out; \
} while (0)

/* Exact compile-time-constant 32-bit addition: 61 - 2*tz(c) 2-input AND/OR/XOR gates */
static inline uint32_t bool_add32_const(uint32_t x, uint32_t c, uint32_t tz) {
    uint32_t out = x & ((1u << tz) - 1u);
    uint32_t xb = (x >> tz) & 1u;
    uint32_t carry = xb;
    uint32_t k;
    out |= (xb ^ 1u) << tz;
    for (k = tz + 1u; k < 31u; k++) {
        uint32_t xi = (x >> k) & 1u;
        if ((c >> k) & 1u) {
            out |= (xi ^ (carry ^ 1u)) << k;
            carry = xi | carry;
        } else {
            out |= (xi ^ carry) << k;
            carry = xi & carry;
        }
    }
    out |= (((x >> 31u) & 1u) ^ ((c >> 31u) & 1u) ^ carry) << 31u;
    return out;
}

/* Exact 8-bit add_const(1) for lo8 counter: 13 gates (bit 0 = NOT, bits 1..6 = 2g, bit 7 = 1g) */
static inline uint32_t bool_inc8(uint32_t x) {
    uint32_t out = (x & 1u) ^ 1u;
    uint32_t c = x & 1u;
    uint32_t k;
    for (k = 1u; k < 7u; k++) {
        uint32_t xi = (x >> k) & 1u;
        out |= (xi ^ c) << k;
        c = xi & c;
    }
    out |= (((x >> 7u) & 1u) ^ c) << 7u;
    return out;
}

static inline uint32_t bool_inc6(uint32_t x, uint32_t *carry_out) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u; r|=(b^c)<<0u; c&=b;
    b=(x>>1u)&1u; r|=(b^c)<<1u; c&=b;
    b=(x>>2u)&1u; r|=(b^c)<<2u; c&=b;
    b=(x>>3u)&1u; r|=(b^c)<<3u; c&=b;
    b=(x>>4u)&1u; r|=(b^c)<<4u; c&=b;
    b=(x>>5u)&1u; r|=(b^c)<<5u; c&=b;
    *carry_out = c;
    return r;
}

static inline uint32_t bool_inc15(uint32_t x) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u;  r|=(b^c)<<0u;  c&=b;
    b=(x>>1u)&1u;  r|=(b^c)<<1u;  c&=b;
    b=(x>>2u)&1u;  r|=(b^c)<<2u;  c&=b;
    b=(x>>3u)&1u;  r|=(b^c)<<3u;  c&=b;
    b=(x>>4u)&1u;  r|=(b^c)<<4u;  c&=b;
    b=(x>>5u)&1u;  r|=(b^c)<<5u;  c&=b;
    b=(x>>6u)&1u;  r|=(b^c)<<6u;  c&=b;
    b=(x>>7u)&1u;  r|=(b^c)<<7u;  c&=b;
    b=(x>>8u)&1u;  r|=(b^c)<<8u;  c&=b;
    b=(x>>9u)&1u;  r|=(b^c)<<9u;  c&=b;
    b=(x>>10u)&1u; r|=(b^c)<<10u; c&=b;
    b=(x>>11u)&1u; r|=(b^c)<<11u; c&=b;
    b=(x>>12u)&1u; r|=(b^c)<<12u; c&=b;
    b=(x>>13u)&1u; r|=(b^c)<<13u; c&=b;
    b=(x>>14u)&1u; r|=(b^c)<<14u;
    return r;
}

static inline uint32_t bool_add7(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s;
}

static inline uint32_t bool_sub7(uint32_t x, uint32_t y) {
    uint32_t ny = (~y) & 127u, s = 0u, c = 1u;
    uint32_t x0=(x>>0u)&1u, y0=(ny>>0u)&1u, t0=x0^y0; s |= (t0^c)<<0u; c = (x0&y0)|(t0&c);
    uint32_t x1=(x>>1u)&1u, y1=(ny>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(ny>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(ny>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(ny>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(ny>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(ny>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s;
}

/* Exact 7-bit Boolean early-reject for dA5 & 127u (identical across all 4 DW12 values!) */
static inline uint32_t bool_f13_lo7_nz(uint32_t w7,
                                       uint32_t c13_7, uint32_t c13p_7,
                                       uint32_t ka6_7, uint32_t ka6p_7,
                                       uint32_t e12_7, uint32_t e11_7, uint32_t e12p_7, uint32_t e11p_7,
                                       uint32_t a8_7,  uint32_t a7_7,  uint32_t a8p_7,  uint32_t a7p_7,
                                       uint32_t dck_7) {
    uint32_t wp7  = bool_add7(w7, DW13_CONST & 127u);
    uint32_t e10  = bool_sub7(c13_7,  w7);
    uint32_t e10p = bool_sub7(c13p_7, wp7);
    uint32_t a6   = bool_sub7(e10,  ka6_7);
    uint32_t a6p  = bool_sub7(e10p, ka6p_7);
    uint32_t ch0  = (e10  ^ (e12_7  & (e11_7  ^ e10)))  & 127u;
    uint32_t ch1  = (e10p ^ (e12p_7 & (e11p_7 ^ e10p))) & 127u;
    uint32_t dch  = bool_sub7(ch1, ch0);
    uint32_t mj0  = (a7_7  ^ ((a8_7  ^ a7_7)  & (a6  ^ a7_7)))  & 127u;
    uint32_t mj1  = (a7p_7 ^ ((a8p_7 ^ a7p_7) & (a6p ^ a7p_7))) & 127u;
    uint32_t dmj  = bool_sub7(mj1, mj0);
    uint32_t da5  = bool_add7(bool_sub7(dck_7, dch), dmj);
    return ((da5>>0u)|(da5>>1u)|(da5>>2u)|(da5>>3u)|(da5>>4u)|(da5>>5u)|(da5>>6u)) & 1u;
}

static inline uint32_t bool_add11(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u, t6=x6^y6; s |= (t6^c)<<6u; c = (x6&y6)|(t6&c);
    uint32_t x7=(x>>7u)&1u, y7=(y>>7u)&1u, t7=x7^y7; s |= (t7^c)<<7u; c = (x7&y7)|(t7&c);
    uint32_t x8=(x>>8u)&1u, y8=(y>>8u)&1u, t8=x8^y8; s |= (t8^c)<<8u; c = (x8&y8)|(t8&c);
    uint32_t x9=(x>>9u)&1u, y9=(y>>9u)&1u, t9=x9^y9; s |= (t9^c)<<9u; c = (x9&y9)|(t9&c);
    uint32_t x10=(x>>10u)&1u, y10=(y>>10u)&1u; s |= (x10^y10^c)<<10u;
    return s;
}

static inline uint32_t bool_r40_a0_lo11(uint32_t a, uint32_t b, uint32_t c,
                                        uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                        uint32_t w38, uint32_t w33, uint32_t w25, uint32_t w24) {
    uint32_t s1_38 = (ror32_17(w38) ^ ror32_19(w38) ^ (w38 >> 10u)) & 2047u;
    uint32_t s0_25 = (ror32_7(w25)  ^ ror32_18(w25) ^ (w25 >> 3u))  & 2047u;
    uint32_t w40_l = bool_add11(bool_add11(s1_38, w33 & 2047u),
                                bool_add11(s0_25, w24 & 2047u));
    uint32_t S1_e  = (ror32_6(e) ^ ror32_11(e) ^ ror32_25(e)) & 2047u;
    uint32_t ch_l  = (g ^ (e & (f ^ g))) & 2047u;
    uint32_t S0_a  = (ror32_2(a) ^ ror32_13(a) ^ ror32_22(a)) & 2047u;
    uint32_t mj_l  = (b ^ ((a ^ b) & (c ^ b))) & 2047u;
    uint32_t t1_a  = bool_add11(h & 2047u, S1_e);
    uint32_t t1_b  = bool_add11(ch_l, K40_PLUS_IV0 & 2047u);
    uint32_t t1_c  = bool_add11(t1_a, t1_b);
    uint32_t t1_d  = bool_add11(t1_c, w40_l);
    uint32_t t2_l  = bool_add11(S0_a, mj_l);
    return bool_add11(t1_d, t2_l);
}

/* ===================== Full FIPS-180-4 41-Round SHA-256 =================== */
static void sha256_compress41(const uint32_t cv_in[8], const uint32_t blk[16], uint32_t cv_out[8]) {
    uint32_t i;
    for (i = 0u; i < 16u; i++) { g_w_sched[i] = blk[i]; }
    for (i = 16u; i < 41u; i++) {
        g_w_sched[i] = s1(g_w_sched[i - 2u]) + g_w_sched[i - 7u] + s0(g_w_sched[i - 15u]) + g_w_sched[i - 16u];
    }
    uint32_t a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    uint32_t e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    for (i = 0u; i < 41u; i++) {
        uint32_t t1 = h + S1(e) + ch32(e, f, g) + SHA256_K[i] + g_w_sched[i];
        uint32_t t2 = S0(a) + maj32(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

static void sha256_complete_2blk_r41(const uint32_t b0[16], const uint32_t b1[16], uint32_t digest_out[8]) {
    uint32_t i;
    sha256_compress41(SHA256_IV, b0, g_cv1);
    sha256_compress41(g_cv1, b1, g_cv2);
    g_pad_w[0] = 0x80000000u;
    for (i = 1u; i < 15u; i++) { g_pad_w[i] = 0u; }
    g_pad_w[15] = 1024u;
    sha256_compress41(g_cv2, g_pad_w, digest_out);
}

static inline void store_be32(uint8_t *dst, uint32_t v) {
    dst[0] = (uint8_t)(v >> 24u);
    dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);
    dst[3] = (uint8_t)(v);
}

/* ===================== Phase 0: Constructive Initialization =============== */
static void phase0_init_r41(void) {
    uint32_t i;
    for (i = 0u; i < R41_BL_WORDS; i++) {
        g_bl0[i] = 0u; g_bl1[i] = 0u; g_bl2[i] = 0u; g_bl3[i] = 0u;
        g_bl4[i] = 0u; g_bl5[i] = 0u; g_bl6[i] = 0u; g_bl7[i] = 0u;
        g_bl8[i] = 0u; g_bl9[i] = 0u; g_bl10[i] = 0u; g_bl11[i] = 0u;
        g_bl12[i] = 0u; g_bl13[i] = 0u;
    }
    for (i = 0u; i < R41_HT_SIZE; i++) {
        g_ht_a0[i] = 0u;
        g_ht_idx[i] = 0xffffu;
    }
    g_ncores = 0u;
    g_p1_ins_attempts = 0u;
    g_p1.c_c2_global = 0ULL;
}

/* ===================== Phase-1 Iterative Zero-Recursion Solver ============ */
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->b[0] = 0u; it->w[0] = 0u; it->bw_c[0] = 0u; it->cy_e[0] = 0u;
    it->bw_ka[0] = 0u; it->c_eq[0] = 0; it->nwb[0] = 0u;
}

static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return 0u;
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint32_t wb = it->nwb[sp];
        uint32_t b = it->b[sp];
        if (b == 32u) {
            *w_out = it->w[sp];
            it->sp--;
            return 1u;
        }
        if (wb >= 2u) {
            it->sp--;
            continue;
        }
        it->nwb[sp] = wb + 1u;
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = it->bw_c[sp], cy_e = it->cy_e[sp], bw_ka = it->bw_ka[sp];
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = it->has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = it->has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + it->c_eq[sp];
        if (s & 1) continue;
        uint32_t nsp = sp + 1u;
        it->b[nsp] = b + 1u;
        it->w[nsp] = it->w[sp] | ((0u - wb) & bitmask32_fixed(b));
        it->bw_c[nsp] = nbw_c;
        it->cy_e[nsp] = ncy_e;
        it->bw_ka[nsp] = nbw_ka;
        it->c_eq[nsp] = s >> 1;
        it->nwb[nsp] = 0u;
        it->sp = (int32_t)nsp;
    }
    return 0u;
}

/* ===================== Phase-1 Core Insertion into Bloom + HT ============= */
static void insert_core_r41(uint32_t br, uint32_t dw11_k, uint32_t dw12,
                            uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
                            uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4,
                            uint32_t w7, uint32_t w8, uint32_t w9, uint32_t w10,
                            uint32_t w11, uint32_t w12, uint32_t w13, uint32_t w14, uint32_t w15,
                            uint32_t dw7, uint32_t dw8, uint32_t dw9, uint32_t dw10) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    g_p1_ins_attempts++;
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
    uint32_t a0   = S0(a3) + maj32(a3, a2, a1) - (a4 - e4);

    uint32_t h = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
    uint32_t p;
    for (p = 0u; p < R41_HT_MAX_PROBE; p++) {
        uint32_t slot = (h + p) & R41_HT_MASK;
        if (g_ht_idx[slot] == 0xffffu) {
            uint32_t ci = g_ncores;
            g_ht_a0[slot] = a0;
            g_ht_idx[slot] = (uint16_t)ci;
            g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br; g_c_dw11[ci] = dw11_k; g_c_dw12[ci] = dw12;
            g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
            g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
            g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
            g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
            g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
            uint32_t x0 = S0(a0), x1 = S1(a0), x2 = s0(a0), x3 = s1(a0);
            /* 14 strictly disjoint 11-bit Bloom slices across (a0, x0, x1, x2, x3) */
            bl_set(g_bl0,  a0 & 2047u);
            bl_set(g_bl1,  (a0 >> 11u) & 2047u);
            bl_set(g_bl2,  x0 & 2047u);
            bl_set(g_bl3,  (x0 >> 11u) & 2047u);
            bl_set(g_bl4,  x1 & 2047u);
            bl_set(g_bl5,  (x1 >> 11u) & 2047u);
            bl_set(g_bl6,  x2 & 2047u);
            bl_set(g_bl7,  (x2 >> 11u) & 2047u);
            bl_set(g_bl8,  x3 & 2047u);
            bl_set(g_bl9,  (x3 >> 11u) & 2047u);
            bl_set(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u));
            bl_set(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u));
            bl_set(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u));
            bl_set(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u));
            g_ncores++;
            break;
        }
    }
}

/* ===================== Phase-1 Rare Closure (eq14 -> W13..W7) ============= */
static void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t w, uint32_t k,
                       uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - k - w;
}

static uint32_t phase1_close_w13_cand(uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    g_p1.c_f13_lo7++;
    uint32_t cap_sat = (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7);
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) return cap_sat;
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) cap_sat = 1u;

    uint32_t t2_8      = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p     = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12       = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p      = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11_base = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11));
    uint32_t dK7       = (S0(a7p) - a8p) - (S0(a7) - a8);
    uint32_t tw;
    /* 4x-d11 twins (TW0..TW3, |W16|=64/64/96/96) placed strictly after dA5 == 0 */
    for (tw = 0u; tw < 4u; tw++) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { cap_sat = 1u; break; }
        uint32_t dw11_k = DW11_TW0 ^ ((tw & 1u) ? DW11_XOR_B0 : 0u) ^ ((tw & 2u) ? DW11_XOR_B1 : 0u);
        uint32_t ds0_w12_tgt = 0u - dw11_k;
        uint32_t dC11 = dC11_base - dw11_k;
        rch_iter_init(&g_rch12, e11, e11p, e10, e10p, c12, dE9,
                      a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
        uint32_t w12;
        while (rch_iter_next(&g_rch12, &w12)) {
            if ((uint32_t)(s0(w12 + dw12) - s0(w12)) != ds0_w12_tgt) continue;
            uint32_t e9  = c12  - w12;
            uint32_t e9p = c12p - (w12 + dw12);
            uint32_t a5v = e9  - (g_p1.A9  - t2_8);
            uint32_t a5p = e9p - (g_p1.A9p - t2_8p);
            if (a5v != a5p) continue;
            uint32_t c11  = g_p1.T1_11  - S1(e11)  - ch32(e11,  e10,  e9)  - SHA256_K[11];
            uint32_t c11p = g_p1.T1_11p - S1(e11p) - ch32(e11p, e10p, e9p) - SHA256_K[11];
            uint32_t dE8  = c11p - c11 - dw11_k;
            uint32_t dA4  = dE8 + dK7 + (maj32(a7p, a6p, a5v) - maj32(a7, a6, a5v));
            if (dA4 != 0u) continue;
            if (g_p1.c_w12 >= P1_CAP_W12) continue;
            g_p1.c_w12++;

            uint32_t dC10 = (t1_10p - S1(e10p)) - (t1_10 - S1(e10)) - d10;
            uint32_t dK6  = (S0(a6p) - a7p) - (S0(a6) - a7);
            uint32_t t2_7  = S0(a7)  + maj32(a7,  a6,  a5v);
            uint32_t t2_7p = S0(a7p) + maj32(a7p, a6p, a5v);
            rch_iter_init(&g_rch11, e10, e10p, e9, e9p, c11, dE8,
                          a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
            uint32_t w11;
            while (rch_iter_next(&g_rch11, &w11)) {
                if ((uint32_t)(s0(w11 + dw11_k) - s0(w11)) != ds1_15) continue;
                uint32_t e8  = c11  - w11;
                uint32_t e8p = c11p - (w11 + dw11_k);
                uint32_t a4v = e8  - (a8  - t2_7);
                uint32_t a4p = e8p - (a8p - t2_7p);
                if (a4v != a4p) continue;
                uint32_t c10  = t1_10  - S1(e10)  - ch32(e10,  e9,  e8)  - SHA256_K[10];
                uint32_t c10p = t1_10p - S1(e10p) - ch32(e10p, e9p, e8p) - SHA256_K[10];
                uint32_t dE7  = c10p - c10 - d10;
                uint32_t dA3  = dE7 + dK6 + (maj32(a6p, a5v, a4v) - maj32(a6, a5v, a4v));
                if (dA3 != 0u) continue;
                if (g_p1.c_c1 >= P1_CAP_C1) continue;
                g_p1.c_c1++;

                uint32_t t1_9  = g_p1.A10  - t2_9;
                uint32_t t1_9p = g_p1.A10p - t2_9p;
                uint32_t dC9   = (t1_9p - S1(e9p)) - (t1_9 - S1(e9)) - d9;
                rch_iter_init(&g_rch10, e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
                uint32_t w10;
                while (rch_iter_next(&g_rch10, &w10)) {
                    if ((uint32_t)(s0(w10 + d10) - s0(w10)) != c2_tgt) continue;
                    uint32_t e7  = c10  - w10;
                    uint32_t e7p = c10p - (w10 + d10);
                    uint32_t c9  = t1_9  - S1(e9)  - ch32(e9,  e8,  e7)  - SHA256_K[9];
                    uint32_t c9p = t1_9p - S1(e9p) - ch32(e9p, e8p, e7p) - SHA256_K[9];
                    if ((uint32_t)(c9p - c9 - d9) != d5) continue;
                    if (g_p1.c_c2_global >= P1_CAP_C2_GLOBAL) continue;
                    g_p1.c_c2_global++;

                    uint32_t t1_8  = g_p1.A9  - t2_8;
                    uint32_t t1_8p = g_p1.A9p - t2_8p;
                    uint32_t dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8));
                    uint32_t t1_7  = a8  - t2_7;
                    uint32_t t1_7p = a8p - t2_7p;
                    uint32_t dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7));
                    uint32_t n_w9 = 0u, w9 = 0u;
                    do {
                        uint32_t e6  = c9 - w9;
                        uint32_t e6p = e6 + d5;
                        uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
                        uint32_t dE5 = dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8;
                        if (dE5 == 0u) {
                            n_w9++;
                            uint32_t c8  = t1_8 - S1(e8) - ch32(e8, e7, e6) - SHA256_K[8];
                            uint32_t n_w8 = 0u, w8 = 0u;
                            do {
                                uint32_t e5  = c8 - w8;
                                uint32_t dw7 = (0u - DW16_CONST) - (s0(w8 + dw8) - s0(w8));
                                uint32_t dE4 = dC7_b - (ch32(e7p, e6p, e5) - ch32(e7, e6, e5)) - dw7;
                                if (dE4 == 0u) {
                                    n_w8++;
                                    uint32_t c7 = t1_7 - S1(e7) - ch32(e7, e6, e5) - SHA256_K[7];
                                    uint32_t tgt_dch6 = (e7p - e7) - (S1(e6p) - S1(e6));
                                    uint32_t n_w7 = 0u, w7 = 0u;
                                    do {
                                        if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == (0u - DW15_CONST)) {
                                            uint32_t e4 = c7 - w7;
                                            if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt_dch6) {
                                                n_w7++;
                                                insert_core_r41(br, dw11_k, dw12, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                                w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                                dw7, dw8, d9, d10);
                                                if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return 1u;
                                            }
                                        }
                                        w7++;
                                    } while (w7 != 0u && n_w7 < P1_CAP_W7_SOLS);
                                }
                                w8++;
                            } while (w8 != 0u && n_w8 < P1_CAP_W8_SOLS);
                        }
                        w9++;
                    } while (w9 != 0u && n_w9 < P1_CAP_W9_SOLS);
                }
            }
        }
    }
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) cap_sat = 1u;
    return cap_sat;
}

#define TRY_W13(WVAL, DW12V) do { \
    if (phase1_close_w13_cand(w15,w14,br,(WVAL),(DW12V), d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_ref,dK8)) return; \
} while (0)

#define F13_COSET_TRY_4(T0, T1, T2, D_T0, D_T1A, D_T1B, D_T2) do { \
    if (!bool_f13_lo7_nz((T0) & 127u, c13_7, c13p_7, ka6_7, ka6p_7, \
                         e12_7, e11_7, e12p_7, e11p_7, a8_7, a7_7, a8p_7, a7p_7, dck_7)) { \
        uint32_t _w; \
        _w = (T0); TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); _w ^= F13_G2; TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); \
        _w = (T1); TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w ^= F13_G2; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w = (T2); TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); _w ^= F13_G2; TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); \
    } \
} while (0)

static void phase1_close_eq14_hit(uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7) return;
    if (g_p1.c_w13 >= P1_CAP_W13) return;
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return;
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t d5  = 0u - d14;
    uint32_t ds1_15 = s1(w15 + DW15_CONST) - s1(w15);
    uint32_t d10 = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9  = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;

    uint32_t e12  = g_p1.C15  - w15;
    uint32_t e12p = g_p1.C15p - (w15 + DW15_CONST);
    uint32_t e11  = g_p1.C14  - ch32(g_p1.E14,  g_p1.E13,  e12)  - w14;
    uint32_t e11p = g_p1.C14p - ch32(g_p1.E14p, g_p1.E13p, e12p) - (w14 + d14);
    uint32_t c13  = g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11);
    uint32_t c13p = g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p);
    uint32_t a8   = e12  - g_p1.T1_11;
    uint32_t a8p  = e12p - g_p1.T1_11p;
    uint32_t t1_10  = g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8));
    uint32_t t1_10p = g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p));
    uint32_t a7   = e11  - t1_10;
    uint32_t a7p  = e11p - t1_10p;
    uint32_t t2_9  = S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7);
    uint32_t t2_9p = S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p);
    uint32_t ka6 = g_p1.A10 - t2_9, ka6p = g_p1.A10p - t2_9p;
    uint32_t dC12_ref = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_7 = (dC12_ref + dK8) & 127u;
    uint32_t c13_7 = c13 & 127u, c13p_7 = c13p & 127u, ka6_7 = ka6 & 127u, ka6p_7 = ka6p & 127u;
    uint32_t e12_7 = e12 & 127u, e11_7 = e11 & 127u, e12p_7 = e12p & 127u, e11p_7 = e11p & 127u;
    uint32_t a8_7  = a8  & 127u, a7_7  = a7  & 127u, a8p_7  = a8p  & 127u, a7p_7  = a7p  & 127u;

    /* 8-coset lo7 early-reject over all 96 F_13 words (128 (w13, dw12) pairs; 0 B memory reads!) */
    F13_COSET_TRY_4(F13_A0_T0, F13_A0_T1, F13_A0_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A1_T0, F13_A1_T1, F13_A1_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A2_T0, F13_A2_T1, F13_A2_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A3_T0, F13_A3_T1, F13_A3_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_B0_T0, F13_B0_T1, F13_B0_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B1_T0, F13_B1_T1, F13_B1_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B2_T0, F13_B2_T1, F13_B2_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B3_T0, F13_B3_T1, F13_B3_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
}

/* ===================== Phase-1 32-Level Pure-Boolean Hoisted DFS ========== */
static void dfs_b32(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)ce12; (void)cw15p; (void)ce12p; (void)ca8; (void)ca8p;
    (void)be11; (void)cw14p; (void)be11p; (void)ca7; (void)ca7p; (void)ceq_u;
    if (g_p1.u_eq14 >= P1_BDET_EQ14) {
        g_p1.u_pass_hi = (1u << 14u); g_p1.u_pass_lo = 0u;
        g_p1.abort_w15 = 1u;
        return;
    }
    g_p1.u_eq14++;
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
    phase1_close_eq14_hit(w15, w14, (b0 << 1u) | b1);
}

static inline uint32_t bool_sub3_borrow(uint32_t c, uint32_t x, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t s0 = x ^ y, c0 = x & y;
    uint32_t s0_b = s0 ^ b0;
    uint32_t c0_b = c0 | (s0 & b0);
    uint32_t c1_b = s0_b & (c ^ 1u);
    uint32_t q    = c0_b ^ b1;
    uint32_t r0   = q ^ c1_b;
    uint32_t r1   = (c0_b & b1) | (q & c1_b);
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_add4_carry(uint32_t e11, uint32_t km_s, uint32_t km_c, uint32_t ca7) {
    uint32_t c0 = ca7 & 1u, c1 = (ca7 >> 1u) & 1u;
    uint32_t ek = e11 ^ km_s;
    uint32_t cy = (e11 & km_s) | (ek & c0);
    uint32_t t  = km_c ^ c1;
    uint32_t r0 = t ^ cy;
    uint32_t r1 = (km_c & c1) | (t & cy);
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_ceq_next_u(uint32_t dcb, uint32_t ch13, uint32_t mj9p,
                                       uint32_t ch13p, uint32_t mj9, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t nch = ch13p ^ 1u, nmj = mj9 ^ 1u;
    uint32_t p1 = dcb ^ ch13, s1 = p1 ^ mj9p, c1 = (dcb & ch13) | (p1 & mj9p);
    uint32_t p2 = nch ^ nmj,                  c2 = (nch & nmj)  | (p2 & u0);
    uint32_t q  = c1 ^ c2,    t0 = q ^ s1,    t1 = (c1 & c2)    | (q & s1);
    uint32_t nu0 = t0 ^ u1,   t2 = t0 & u1;
    uint32_t r  = t1 ^ t2,    nu1 = r ^ u2,   nu2 = (t1 & t2)   | (r & u2);
    return nu0 | (nu1 << 1u) | (nu2 << 2u);
}

#define DEF_DFS_LVL(B, NEXT, R15_LO, R15_HI, R14_LO, R14_HI, DW14_B0_BIT, DW14_B1_BIT, DW14_B2_BIT, DW14_B3_BIT) \
static void dfs_b##B(uint32_t w15, uint32_t w14, \
                     uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p, \
                     uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) { \
    uint32_t b15_lo = (R15_LO), b15_hi = (R15_HI); \
    uint32_t b14_lo = (R14_LO), b14_hi = (R14_HI); \
    uint32_t c15b   = (g_p1.C15    >> (B##u)) & 1u, c15pb  = (g_p1.C15p   >> (B##u)) & 1u; \
    uint32_t t11b   = (g_p1.T1_11  >> (B##u)) & 1u, t11pb  = (g_p1.T1_11p >> (B##u)) & 1u; \
    uint32_t c14b   = (g_p1.C14    >> (B##u)) & 1u, c14pb  = (g_p1.C14p   >> (B##u)) & 1u; \
    uint32_t k10b   = (g_p1.K10    >> (B##u)) & 1u, k10pb  = (g_p1.K10p   >> (B##u)) & 1u; \
    uint32_t ch14_0 = (g_p1.CH14_0 >> (B##u)) & 1u, ch14p0 = (g_p1.CH14p_0>> (B##u)) & 1u; \
    uint32_t ne14b  = (g_p1.NE14   >> (B##u)) & 1u, ne14pb = (g_p1.NE14p  >> (B##u)) & 1u; \
    uint32_t e13b   = (g_p1.E13    >> (B##u)) & 1u, e13pb  = (g_p1.E13p   >> (B##u)) & 1u; \
    uint32_t ne13b  = (g_p1.NE13   >> (B##u)) & 1u, ne13pb = (g_p1.NE13p  >> (B##u)) & 1u; \
    uint32_t mj10_0 = (g_p1.MJ10_0 >> (B##u)) & 1u, mj10_x = (g_p1.MJ10_X >> (B##u)) & 1u; \
    uint32_t mj10p0 = (g_p1.MJ10p_0>> (B##u)) & 1u, mj10px = (g_p1.MJ10p_X>> (B##u)) & 1u; \
    uint32_t a9b    = (g_p1.A9     >> (B##u)) & 1u, a9pb   = (g_p1.A9p    >> (B##u)) & 1u; \
    uint32_t dw15b  = (DW15_CONST  >> (B##u)) & 1u; \
    uint32_t b1_br  = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u; \
    uint32_t b0_br  = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u; \
    uint32_t dc0 = (g_p1.DCONST0 >> (B##u)) & 1u, dc1 = (g_p1.DCONST1 >> (B##u)) & 1u; \
    uint32_t dc2 = (g_p1.DCONST2 >> (B##u)) & 1u, dc3 = (g_p1.DCONST3 >> (B##u)) & 1u; \
    uint32_t dcb   = bool_mux1(b0_br, bool_mux1(b1_br, dc0, dc1), bool_mux1(b1_br, dc2, dc3)); \
    uint32_t dw14b = bool_mux1(b0_br, bool_mux1(b1_br, (DW14_B0_BIT), (DW14_B1_BIT)), \
                                      bool_mux1(b1_br, (DW14_B2_BIT), (DW14_B3_BIT))); \
    uint32_t dw15b_c = ((DW15_CONST >> (B##u)) & 1u); \
    (void)dw15b; \
    uint32_t b15; \
    for (b15 = b15_lo; b15 <= b15_hi; b15++) { \
        if (((g_p1.u_w15_hi >> 14u) & 1u) | g_p1.abort_w15) return; \
        uint32_t c15_hi; \
        g_p1.u_w15_lo = bool_inc6(g_p1.u_w15_lo, &c15_hi); \
        if (c15_hi) g_p1.u_w15_hi = bool_inc15(g_p1.u_w15_hi); \
        uint32_t t15    = b15 ^ dw15b_c; \
        uint32_t w15pb  = t15 ^ cw15p; \
        uint32_t ncw15p = dw15b_c ? (b15 | cw15p) : (b15 & cw15p); \
        uint32_t q12    = b15 ^ ce12; \
        uint32_t e12b   = c15b ^ q12; \
        uint32_t nce12  = (b15 & ce12) | ((c15b ^ 1u) & q12); \
        uint32_t q12p   = w15pb ^ ce12p; \
        uint32_t e12pb  = c15pb ^ q12p; \
        uint32_t nce12p = (w15pb & ce12p) | ((c15pb ^ 1u) & q12p); \
        uint32_t q8     = t11b ^ ca8; \
        uint32_t a8b    = e12b ^ q8; \
        uint32_t nca8   = (t11b & ca8) | ((e12b ^ 1u) & q8); \
        uint32_t q8p    = t11pb ^ ca8p; \
        uint32_t a8pb   = e12pb ^ q8p; \
        uint32_t nca8p  = (t11pb & ca8p) | ((e12pb ^ 1u) & q8p); \
        uint32_t ch14   = ch14_0 ^ (ne14b  & e12b); \
        uint32_t ch14p  = ch14p0 ^ (ne14pb & e12pb); \
        uint32_t mj10   = mj10_0 ^ (mj10_x & a8b); \
        uint32_t mj10p  = mj10p0 ^ (mj10px & a8pb); \
        uint32_t p14    = c14b  ^ ch14; \
        uint32_t p14p   = c14pb ^ ch14p; \
        uint32_t km10_s = k10b  ^ mj10,  km10_c  = k10b  & mj10; \
        uint32_t km10ps = k10pb ^ mj10p, km10pc  = k10pb & mj10p; \
        uint32_t ch13_0 = e13b  & e12b,  ch13p_0 = e13pb & e12pb; \
        uint32_t mj9_0  = a9b   & a8b,   mj9_x   = a9b   ^ a8b; \
        uint32_t mj9p_0 = a9pb  & a8pb,  mj9p_x  = a9pb  ^ a8pb; \
        /* Affine b14 parity factoring: par(b14) = par0 ^ (lin14 & b14) */ \
        uint32_t t_dw   = dw14b ^ cw14p; \
        uint32_t e11b0  = p14  ^ (be11  & 1u); \
        uint32_t e11pb0 = p14p ^ t_dw ^ (be11p & 1u); \
        uint32_t a7b0   = e11b0  ^ km10_s ^ (ca7  & 1u); \
        uint32_t a7pb0  = e11pb0 ^ km10ps ^ (ca7p & 1u); \
        uint32_t ch13_z = ch13_0  ^ (ne13b  & e11b0); \
        uint32_t ch13pz = ch13p_0 ^ (ne13pb & e11pb0); \
        uint32_t mj9_z  = mj9_0   ^ (mj9_x  & a7b0); \
        uint32_t mj9pz  = mj9p_0  ^ (mj9p_x & a7pb0); \
        uint32_t par0   = dcb ^ ch13_z ^ mj9pz ^ ch13pz ^ mj9_z ^ (ceq_u & 1u); \
        uint32_t lin14  = ((g_p1.NE13_DA9_XOR >> (B##u)) & 1u) ^ a8b ^ a8pb; \
        uint32_t par1   = par0 ^ lin14; \
        if (b14_lo == 0u && !par0) { \
            if ((g_p1.u_pass_hi >> 14u) & 1u) { g_p1.abort_w15 = 1u; return; } \
            uint32_t cp_hi; \
            g_p1.u_pass_lo = bool_inc6(g_p1.u_pass_lo, &cp_hi); \
            if (cp_hi) g_p1.u_pass_hi = bool_inc15(g_p1.u_pass_hi); \
            uint32_t ncw14p = dw14b & cw14p; \
            uint32_t nbe11  = bool_sub3_borrow(c14b,  ch14,  0u,   be11); \
            uint32_t nbe11p = bool_sub3_borrow(c14pb, ch14p, t_dw, be11p); \
            uint32_t nca7   = bool_add4_carry(e11b0,  km10_s, km10_c, ca7); \
            uint32_t nca7p  = bool_add4_carry(e11pb0, km10ps, km10pc, ca7p); \
            uint32_t nceq_u = bool_ceq_next_u(dcb, ch13_z, mj9pz, ch13pz, mj9_z, ceq_u); \
            NEXT(w15 | (b15 << (B##u)), w14, \
                 nce12, ncw15p, nce12p, nca8, nca8p, \
                 nbe11, ncw14p, nbe11p, nca7, nca7p, nceq_u); \
        } \
        if (b14_hi == 1u && !par1 && !g_p1.abort_w15) { \
            if ((g_p1.u_pass_hi >> 14u) & 1u) { g_p1.abort_w15 = 1u; return; } \
            uint32_t cp_hi; \
            g_p1.u_pass_lo = bool_inc6(g_p1.u_pass_lo, &cp_hi); \
            if (cp_hi) g_p1.u_pass_hi = bool_inc15(g_p1.u_pass_hi); \
            uint32_t ncw14p = dw14b | cw14p; \
            uint32_t nbe11  = bool_sub3_borrow(c14b,  ch14,  1u,          be11); \
            uint32_t nbe11p = bool_sub3_borrow(c14pb, ch14p, t_dw ^ 1u,   be11p); \
            uint32_t nca7   = bool_add4_carry(e11b0 ^ 1u,  km10_s, km10_c, ca7); \
            uint32_t nca7p  = bool_add4_carry(e11pb0 ^ 1u, km10ps, km10pc, ca7p); \
            uint32_t nceq_u = bool_ceq_next_u(dcb, ch13_z ^ ne13b, mj9pz ^ mj9p_x, ch13pz ^ ne13pb, mj9_z ^ mj9_x, ceq_u); \
            NEXT(w15 | (b15 << (B##u)), w14 | (1u << (B##u)), \
                 nce12, ncw15p, nce12p, nca8, nca8p, \
                 nbe11, ncw14p, nbe11p, nca7, nca7p, nceq_u); \
        } \
    } \
}

/* Sign-flipped DW14 branches: br=0: 0x7eabbe80, br=1: 0x7ecbbe80, br=2: 0x80abbe80, br=3: 0x80cbbe80
 * F15_SUPER(c19=0,c26=0) rules: w4=w0^1, w14=w10^1, w16=w12^1, w17=1, w19=w10, w21=w0^1,
 *   w23=w6^b1_br, w25=0, w26=w16^w23^w24, w27=0, w28=w13^1, w29=w8, w31=w10^b0_br
 * F14_sub0 rules (8,192/br): 4=0,5=0,7=1,8=0,9=1,11=0,14=0,15=1,18=1,19=1,20=b1^1,22=1,
 *   23=w14[12]^1,24=b0^1,25=w14[10],26=0,29=w14[10]^1,30=1,31=w14[10]^w14[27]^1 */
#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)
DEF_DFS_LVL(31, dfs_b32, ((w15>>10u)^((w14>>24u)^1u))&1u, ((w15>>10u)^((w14>>24u)^1u))&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, DW14B(0,31), DW14B(1,31), DW14B(2,31), DW14B(3,31))
DEF_DFS_LVL(30, dfs_b31, 0u, 1u, 1u, 1u, DW14B(0,30), DW14B(1,30), DW14B(2,30), DW14B(3,30))
DEF_DFS_LVL(29, dfs_b30, (w15>>8u)&1u, (w15>>8u)&1u, ((w14>>10u)&1u)^1u, ((w14>>10u)&1u)^1u, DW14B(0,29), DW14B(1,29), DW14B(2,29), DW14B(3,29))
DEF_DFS_LVL(28, dfs_b29, ((w15>>13u)&1u)^1u, ((w15>>13u)&1u)^1u, 0u, 1u, DW14B(0,28), DW14B(1,28), DW14B(2,28), DW14B(3,28))
DEF_DFS_LVL(27, dfs_b28, 0u, 0u, 0u, 1u, DW14B(0,27), DW14B(1,27), DW14B(2,27), DW14B(3,27))
DEF_DFS_LVL(26, dfs_b27, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0u, 0u, DW14B(0,26), DW14B(1,26), DW14B(2,26), DW14B(3,26))
DEF_DFS_LVL(25, dfs_b26, 0u, 0u, (w14>>10u)&1u, (w14>>10u)&1u, DW14B(0,25), DW14B(1,25), DW14B(2,25), DW14B(3,25))
DEF_DFS_LVL(24, dfs_b25, 0u, 1u, 0u, 1u, DW14B(0,24), DW14B(1,24), DW14B(2,24), DW14B(3,24))
DEF_DFS_LVL(23, dfs_b24, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w14>>12u)&1u)^1u, ((w14>>12u)&1u)^1u, DW14B(0,23), DW14B(1,23), DW14B(2,23), DW14B(3,23))
DEF_DFS_LVL(22, dfs_b23, 0u, 1u, 1u, 1u, DW14B(0,22), DW14B(1,22), DW14B(2,22), DW14B(3,22))
DEF_DFS_LVL(21, dfs_b22, ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 1u, DW14B(0,21), DW14B(1,21), DW14B(2,21), DW14B(3,21))
DEF_DFS_LVL(20, dfs_b21, 0u, 1u, 0u, 1u, DW14B(0,20), DW14B(1,20), DW14B(2,20), DW14B(3,20))
DEF_DFS_LVL(19, dfs_b20, (w15>>10u)&1u, (w15>>10u)&1u, 1u, 1u, DW14B(0,19), DW14B(1,19), DW14B(2,19), DW14B(3,19))
DEF_DFS_LVL(18, dfs_b19, 0u, 1u, 1u, 1u, DW14B(0,18), DW14B(1,18), DW14B(2,18), DW14B(3,18))
DEF_DFS_LVL(17, dfs_b18, 1u, 1u, 0u, 1u, DW14B(0,17), DW14B(1,17), DW14B(2,17), DW14B(3,17))
DEF_DFS_LVL(16, dfs_b17, ((w15>>12u)&1u)^1u, ((w15>>12u)&1u)^1u, 0u, 1u, DW14B(0,16), DW14B(1,16), DW14B(2,16), DW14B(3,16))
DEF_DFS_LVL(15, dfs_b16, 0u, 1u, 1u, 1u, DW14B(0,15), DW14B(1,15), DW14B(2,15), DW14B(3,15))
DEF_DFS_LVL(14, dfs_b15, ((w15>>10u)&1u)^1u, ((w15>>10u)&1u)^1u, 0u, 0u, DW14B(0,14), DW14B(1,14), DW14B(2,14), DW14B(3,14))
DEF_DFS_LVL(13, dfs_b14, 0u, 1u, 0u, 1u, DW14B(0,13), DW14B(1,13), DW14B(2,13), DW14B(3,13))
DEF_DFS_LVL(12, dfs_b13, 0u, 1u, 0u, 1u, DW14B(0,12), DW14B(1,12), DW14B(2,12), DW14B(3,12))
DEF_DFS_LVL(11, dfs_b12, 0u, 1u, 0u, 0u, DW14B(0,11), DW14B(1,11), DW14B(2,11), DW14B(3,11))
DEF_DFS_LVL(10, dfs_b11, 0u, 1u, 0u, 1u, DW14B(0,10), DW14B(1,10), DW14B(2,10), DW14B(3,10))
DEF_DFS_LVL(9,  dfs_b10, 0u, 1u, 1u, 1u, DW14B(0,9),  DW14B(1,9),  DW14B(2,9),  DW14B(3,9))
DEF_DFS_LVL(8,  dfs_b9,  0u, 1u, 0u, 0u, DW14B(0,8),  DW14B(1,8),  DW14B(2,8),  DW14B(3,8))
DEF_DFS_LVL(7,  dfs_b8,  0u, 1u, 1u, 1u, DW14B(0,7),  DW14B(1,7),  DW14B(2,7),  DW14B(3,7))
DEF_DFS_LVL(6,  dfs_b7,  0u, 1u, 0u, 1u, DW14B(0,6),  DW14B(1,6),  DW14B(2,6),  DW14B(3,6))
DEF_DFS_LVL(5,  dfs_b6,  0u, 1u, 0u, 0u, DW14B(0,5),  DW14B(1,5),  DW14B(2,5),  DW14B(3,5))
DEF_DFS_LVL(4,  dfs_b5,  ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 0u, DW14B(0,4), DW14B(1,4), DW14B(2,4), DW14B(3,4))
DEF_DFS_LVL(3,  dfs_b4,  0u, 1u, 0u, 1u, DW14B(0,3),  DW14B(1,3),  DW14B(2,3),  DW14B(3,3))
DEF_DFS_LVL(2,  dfs_b3,  0u, 1u, 0u, 1u, DW14B(0,2),  DW14B(1,2),  DW14B(2,2),  DW14B(3,2))
DEF_DFS_LVL(1,  dfs_b2,  0u, 1u, 0u, 1u, DW14B(0,1),  DW14B(1,1),  DW14B(2,1),  DW14B(3,1))
DEF_DFS_LVL(0,  dfs_b1,  0u, 1u, 0u, 1u, DW14B(0,0),  DW14B(1,0),  DW14B(2,0),  DW14B(3,0))

/* ===================== Phase 1: Outer Setup & Main Window Loop ============ */
static void phase1_run_outer(void) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_w15  >= (P1_CAP_W15  - (uint64_t)P1_BDET_W15))  return;
    if (g_p1.c_pass >= (P1_CAP_PASS - (uint64_t)P1_BDET_PASS)) return;
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) return;

    independent_uniform_random256(g_rnd);
    /* b7 148-bit free outer family (A18 = B7_A18_CONST, E18 = B7_E18_CONST fixed) */
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = er14 + B7_DE18;
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    uint32_t d17, h17, d17p, h17p, d16, h16, d16p, h16p;
    step_bwd_s(B7_A18_CONST, a16, al15, al14, B7_E18_CONST, el16, el15, el14, B7_RW17,            SHA256_K[17], &d17,  &h17);
    step_bwd_s(B7_A18_CONST, a16, ar15, ar14, B7_E18_CONST, er16, er15, er14, B7_RW17^DW17_CONST, SHA256_K[17], &d17p, &h17p);
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  B7_RW16,            SHA256_K[16], &d16,  &h16);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, B7_RW16+DW16_CONST, SHA256_K[16], &d16p, &h16p);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17,  E13=h16;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p,E13p=h16p;
    g_p1.E14=E14; g_p1.E13=E13; g_p1.E14p=E14p; g_p1.E13p=E13p;

    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    g_p1.A12 = A12; g_p1.A12p = A12p;
    g_p1.C15  = T1_15  - S1(E15)  - ch32(E15,  E14,  E13)  - SHA256_K[15];
    g_p1.C15p = T1_15p - S1(E15p) - ch32(E15p, E14p, E13p) - SHA256_K[15];

    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C14  = T1_14  - S1(E14)  - SHA256_K[14];
    g_p1.C14p = T1_14p - S1(E14p) - SHA256_K[14];

    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    g_p1.T1_13 = T1_13; g_p1.T1_13p = T1_13p;
    g_p1.C13_base  = T1_13  - S1(E13)  - SHA256_K[13];
    g_p1.C13p_base = T1_13p - S1(E13p) - SHA256_K[13];
    uint32_t dC13 = (T1_13p - S1(E13p)) - (T1_13 - S1(E13)) - DW13_CONST;

    uint32_t T1_12  = A13  - (S0(A12)  + maj32(A12,  A11,  A10));
    uint32_t T1_12p = A13p - (S0(A12p) + maj32(A12p, A11p, A10p));
    uint32_t A9 = E13 - T1_12, A9p = E13p - T1_12p;
    g_p1.T1_12 = T1_12; g_p1.T1_12p = T1_12p;
    g_p1.T1_11  = A12  - (S0(A11)  + maj32(A11,  A10,  A9));
    g_p1.T1_11p = A12p - (S0(A11p) + maj32(A11p, A10p, A9p));
    g_p1.K10  = S0(A10)  - A11;
    g_p1.K10p = S0(A10p) - A11p;
    uint32_t dK9 = (S0(A9p) - A10p) - (S0(A9) - A10);
    uint32_t base_dc = dC13 + dK9;
    g_p1.DCONST0 = base_dc - 0x81544180u;
    g_p1.DCONST1 = base_dc - 0x81344180u;
    g_p1.DCONST2 = base_dc - 0x7f544180u;
    g_p1.DCONST3 = base_dc - 0x7f344180u;
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;
    g_p1.NE13_DA9_XOR = g_p1.NE13 ^ g_p1.NE13p ^ A9 ^ A9p;

    g_p1.u_w15_lo = 0u; g_p1.u_w15_hi = 0u; g_p1.abort_w15 = 0u;
    g_p1.u_pass_lo = 0u; g_p1.u_pass_hi = 0u;
    g_p1.u_eq14 = 0u;
    dfs_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_w15  += g_p1.abort_w15 ? (uint64_t)P1_BDET_W15
                                  : (((uint64_t)g_p1.u_w15_hi << 6u) | (uint64_t)g_p1.u_w15_lo);
    g_p1.c_pass += ((uint64_t)g_p1.u_pass_hi << 6u) | (uint64_t)g_p1.u_pass_lo;
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            g_p1.c_w15 = 0ULL; g_p1.c_pass = 0ULL; g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_lo7 = 0ULL; g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            g_p1.c_rch_nodes = 0ULL;
            for (out = 0ULL; out < R41_P1_WIN_OUTERS; out++) {
                phase1_run_outer();
            }
        }
    }
}

/* ===================== Phase 2: Hoisted r=15..40 + 14-Stage Bloom ========= */
static uint32_t phase2_verify_match(uint32_t ci, uint32_t w15_b0, uint32_t *cf5_io) {
    g_b0_w[15] = w15_b0;
    sha256_compress41(SHA256_IV, g_b0_w, g_cv1);
    uint32_t a0 = g_cv1[0], b0 = g_cv1[1], c0 = g_cv1[2], d0 = g_cv1[3];
    uint32_t e0 = g_cv1[4], f0 = g_cv1[5], g0 = g_cv1[6], h0 = g_cv1[7];
    if (a0 != g_c_a0[ci]) return 0u;

    uint32_t a7 = g_c_s7_a7[ci], a6 = g_c_s7_a6[ci], a5 = g_c_s7_a5[ci], a4 = g_c_s7_a4[ci];
    uint32_t e7 = g_c_s7_e7[ci], e6 = g_c_s7_e6[ci], e5 = g_c_s7_e5[ci], e4 = g_c_s7_e4[ci];
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = g_c_a1[ci];

    uint32_t e3 = a3 + b0 - (S0(a2) + maj32(a2, a1, a0));
    uint32_t e2 = a2 + c0 - (S0(a1) + maj32(a1, a0, b0));
    uint32_t e1 = a1 + d0 - (S0(a0) + maj32(a0, b0, c0));

    uint32_t w6 = t1_6 - S1(e6) - ch32(e6, e5, e4) - SHA256_K[6] - e3;
    uint32_t w5 = t1_5 - S1(e5) - ch32(e5, e4, e3) - SHA256_K[5] - e2;
    uint32_t br = g_c_br[ci];
    uint32_t db = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t d5  = 0u - d14;
    if ((uint32_t)(s0(w5 + d5) - s0(w5)) != (0u - DW13_CONST)) return 0u;
    if (*cf5_io >= P2_CAP_F5) return 0u;
    (*cf5_io)++;

    uint32_t w4 = (e5 - a1) - e1 - S1(e4) - ch32(e4, e3, e2) - SHA256_K[4];
    uint32_t w3 = (e4 - a0) - e0 - S1(e3) - ch32(e3, e2, e1) - SHA256_K[3];
    uint32_t w2 = (e3 - b0) - f0 - S1(e2) - ch32(e2, e1, e0) - SHA256_K[2];
    uint32_t w1 = (e2 - c0) - g0 - S1(e1) - ch32(e1, e0, f0) - SHA256_K[1];
    uint32_t w0 = (e1 - d0) - h0 - S1(e0) - ch32(e0, f0, g0) - SHA256_K[0];

    g_m1_w[0]=w0; g_m1_w[1]=w1; g_m1_w[2]=w2; g_m1_w[3]=w3; g_m1_w[4]=w4; g_m1_w[5]=w5; g_m1_w[6]=w6;
    g_m1_w[7]=g_c_w7[ci]; g_m1_w[8]=g_c_w8[ci]; g_m1_w[9]=g_c_w9[ci]; g_m1_w[10]=g_c_w10[ci];
    g_m1_w[11]=g_c_w11[ci]; g_m1_w[12]=g_c_w12[ci]; g_m1_w[13]=g_c_w13[ci]; g_m1_w[14]=g_c_w14[ci]; g_m1_w[15]=g_c_w15[ci];

    g_m1p_w[0]=w0; g_m1p_w[1]=w1; g_m1p_w[2]=w2; g_m1p_w[3]=w3; g_m1p_w[4]=w4; g_m1p_w[5]=w5+d5; g_m1p_w[6]=w6;
    g_m1p_w[7]=g_m1_w[7]+g_c_dw7[ci]; g_m1p_w[8]=g_m1_w[8]+g_c_dw8[ci];
    g_m1p_w[9]=g_m1_w[9]+g_c_dw9[ci]; g_m1p_w[10]=g_m1_w[10]+g_c_dw10[ci];
    g_m1p_w[11]=g_m1_w[11]+g_c_dw11[ci]; g_m1p_w[12]=g_m1_w[12]+g_c_dw12[ci];
    g_m1p_w[13]=g_m1_w[13]+DW13_CONST; g_m1p_w[14]=g_m1_w[14]+d14;
    g_m1p_w[15]=g_m1_w[15]+DW15_CONST;

    sha256_complete_2blk_r41(g_b0_w, g_m1_w,  g_dig0);
    sha256_complete_2blk_r41(g_b0_w, g_m1p_w, g_dig1);
    uint32_t diff_d = (g_dig0[0]^g_dig1[0]) | (g_dig0[1]^g_dig1[1])
                    | (g_dig0[2]^g_dig1[2]) | (g_dig0[3]^g_dig1[3])
                    | (g_dig0[4]^g_dig1[4]) | (g_dig0[5]^g_dig1[5])
                    | (g_dig0[6]^g_dig1[6]) | (g_dig0[7]^g_dig1[7]);
    if (diff_d != 0u) return 0u;

    uint32_t i;
    for (i = 0u; i < 16u; i++) {
        store_be32(&g_r41_out_m0[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m0[64u + i * 4u], g_m1_w[i]);
        store_be32(&g_r41_out_m1[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m1[64u + i * 4u], g_m1p_w[i]);
    }
    return 1u;
}

#define R_STEP(a,b,c,d,e,f,g,h,kw) do { \
    uint32_t _t1 = (h) + S1(e) + ch32((e),(f),(g)) + (kw); \
    uint32_t _t2 = S0(a) + maj32((a),(b),(c)); \
    (h)=(g); (g)=(f); (f)=(e); (e)=(d)+_t1; \
    (d)=(c); (c)=(b); (b)=(a); (a)=_t1+_t2; \
} while (0)

#define R_STEP_M(a,b,c,d,e,f,g,h,t1,abx,pab) do { \
    uint32_t _mj = (b) ^ ((abx) & (pab)); \
    uint32_t _t2 = S0(a) + _mj; \
    (pab) = (abx); \
    (h)=(g); (g)=(f); (f)=(e); (e)=(d)+(t1); \
    (d)=(c); (c)=(b); (b)=(a); (a)=(t1)+_t2; \
    (abx) = (a) ^ (b); \
} while (0)

#define R_STEP_CK(a,b,c,d,e,f,g,h,w,kv,tz,abx,pab) do { \
    uint32_t _t1 = (h) + S1(e) + ch32((e),(f),(g)) + bool_add32_const((w),(kv),(tz)); \
    R_STEP_M(a,b,c,d,e,f,g,h,_t1,abx,pab); \
} while (0)

static uint32_t phase2_online_r41(void) {
    uint64_t mh, ml;
    for (mh = 0ULL; mh < R41_P2_G_MAC_HI; mh++) {
        for (ml = 0ULL; ml < R41_P2_G_MAC_LO; ml++) {
            independent_uniform_random256(g_rnd);
            g_b0_w[0]=g_rnd[0]; g_b0_w[1]=g_rnd[1]; g_b0_w[2]=g_rnd[2]; g_b0_w[3]=g_rnd[3];
            g_b0_w[4]=g_rnd[4]; g_b0_w[5]=g_rnd[5]; g_b0_w[6]=g_rnd[6]; g_b0_w[7]=g_rnd[7];
            independent_uniform_random256(g_rnd);
            g_b0_w[8]=g_rnd[0]; g_b0_w[9]=g_rnd[1]; g_b0_w[10]=g_rnd[2]; g_b0_w[11]=g_rnd[3];
            g_b0_w[12]=g_rnd[4]; g_b0_w[13]=g_rnd[5]; g_b0_w[14]=g_rnd[6];
            uint32_t w15_mask = g_rnd[7];

            uint32_t ha=SHA256_IV[0], hb=SHA256_IV[1], hc=SHA256_IV[2], hd=SHA256_IV[3];
            uint32_t he=SHA256_IV[4], hf=SHA256_IV[5], hg=SHA256_IV[6], hh=SHA256_IV[7];
            uint32_t r;
            for (r = 0u; r < 15u; r++) {
                R_STEP(ha, hb, hc, hd, he, hf, hg, hh, SHA256_K[r] + g_b0_w[r]);
            }
            uint32_t w16 = s1(g_b0_w[14]) + g_b0_w[9]  + s0(g_b0_w[1])  + g_b0_w[0];
            uint32_t c17 =                  g_b0_w[10] + s0(g_b0_w[2])  + g_b0_w[1];
            uint32_t w18 = s1(w16)        + g_b0_w[11] + s0(g_b0_w[3])  + g_b0_w[2];
            uint32_t c19 =                  g_b0_w[12] + s0(g_b0_w[4])  + g_b0_w[3];
            uint32_t w20 = s1(w18)        + g_b0_w[13] + s0(g_b0_w[5])  + g_b0_w[4];
            uint32_t c21 =                  g_b0_w[14] + s0(g_b0_w[6])  + g_b0_w[5];
            uint32_t c22 = s1(w20)                     + s0(g_b0_w[7])  + g_b0_w[6];
            uint32_t c23 =                  w16        + s0(g_b0_w[8])  + g_b0_w[7];
            uint32_t c24 =                               s0(g_b0_w[9])  + g_b0_w[8];
            uint32_t c25 =                  w18        + s0(g_b0_w[10]) + g_b0_w[9];
            uint32_t c26 =                               s0(g_b0_w[11]) + g_b0_w[10];
            uint32_t c27 =                  w20        + s0(g_b0_w[12]) + g_b0_w[11];
            uint32_t c28 =                               s0(g_b0_w[13]) + g_b0_w[12];
            uint32_t c29 =                               s0(g_b0_w[14]) + g_b0_w[13];
            uint32_t c30 =                                                g_b0_w[14];
            uint32_t c31 =                               s0(w16);
            uint32_t c33 =                               s0(w18);
            uint32_t c35 =                               s0(w20);
            uint32_t c_t1_15 = hh + S1(he) + ch32(he, hf, hg) + SHA256_K[15];
            uint32_t c_t2_15 = S0(ha) + maj32(ha, hb, hc);
            uint32_t hkw16 = hg + SHA256_K[16] + w16;
            uint32_t hK17  = hf + SHA256_K[17];
            uint32_t hkw18 = he + SHA256_K[18] + w18;
            uint32_t kw20  = SHA256_K[20] + w20;
            uint32_t he_xor_hf = he ^ hf;
            uint32_t ha_xor_hb = ha ^ hb;
            uint32_t m_lo = w15_mask & 0xffu;
            uint32_t m_hi = w15_mask & 0xffffff00u;

            uint32_t cb1=0u,cb2=0u,cb3=0u,cb4=0u,cb5=0u,cb6=0u,cb7=0u;
            uint32_t cb8=0u,cb9=0u,cb10=0u,cb11=0u,cb12=0u,cb13=0u,cht=0u,cpr=0u;
            uint32_t cmatch = 0u, cf5 = 0u;
            uint32_t hi = 0u;
            do {
                uint32_t w15_hi = m_hi ^ (hi << 8u);
                uint32_t s1_hi  = s1(w15_hi);
                uint32_t c17_lo13 = (c17 & 0x1fffu) + (s1_hi & 0x1fffu);
                uint32_t w17_c13  = c17_lo13 >> 13u;
                uint32_t w17_lo13 = c17_lo13 & 0x1fffu;
                uint32_t w17_hi9  = (c17 & 0xff800000u) + (s1_hi & 0xff800000u);
                uint32_t t1_15_hi24 = (c_t1_15 & 0xffffff00u) + w15_hi;
                uint32_t a15_hi24   = t1_15_hi24 + (c_t2_15 & 0xffffff00u);
                uint32_t e15_hi24   = t1_15_hi24 + (hd & 0xffffff00u);
                uint32_t w22_hi24   = (c22 & 0xffffff00u) + w15_hi;
                uint32_t c17_mid10  = c17 & 0x007fe000u;
                uint32_t s1_mid10   = s1_hi & 0x007fe000u;
                uint32_t lo = 0u;
                do {
                    uint32_t w15_lo = m_lo ^ lo;
                    uint32_t w15    = w15_hi | w15_lo;
                    uint32_t t1_lo  = (c_t1_15 & 0xffu) + w15_lo;
                    uint32_t c_t1   = t1_lo >> 8u;
                    uint32_t t1_l8  = t1_lo & 0xffu;
                    uint32_t a15_lo = t1_l8 + (c_t2_15 & 0xffu);
                    uint32_t e15_lo = t1_l8 + (hd & 0xffu);
                    uint32_t a = (a15_hi24 + ((c_t1 + (a15_lo >> 8u)) << 8u)) | (a15_lo & 0xffu);
                    uint32_t e = (e15_hi24 + ((c_t1 + (e15_lo >> 8u)) << 8u)) | (e15_lo & 0xffu);
                    uint32_t b = ha, c = hb, d = hc, f = he, g = hf, h = hg;
                    uint32_t s1_lo = (w15_lo << 13u) ^ (w15_lo << 15u);
                    uint32_t w17_mid = c17_mid10 + (s1_mid10 ^ s1_lo) + (w17_c13 << 13u);
                    uint32_t w17 = (w17_hi9 + (w17_mid & 0x00800000u)) | (w17_mid & 0x007fe000u) | w17_lo13;
                    uint32_t w22_lo = w15_lo + (c22 & 0xffu);
                    uint32_t w22 = (w22_hi24 + (w22_lo & 0x100u)) | (w22_lo & 0xffu);
                    uint32_t w19 = s1(w17) + c19;
                    uint32_t w21 = s1(w19) + c21;
                    uint32_t w23 = s1(w21) + c23;
                    uint32_t w24 = s1(w22) + w17 + c24;
                    uint32_t w25 = s1(w23) + c25;
                    uint32_t w26 = s1(w24) + w19 + c26;
                    uint32_t w27 = s1(w25) + c27;
                    uint32_t w28 = s1(w26) + w21 + c28;
                    uint32_t w29 = s1(w27) + w22 + c29;
                    uint32_t w30 = s1(w28) + w23 + s0(w15) + c30;
                    uint32_t w31 = s1(w29) + w24 + c31 + w15;
                    uint32_t w32 = s1(w30) + w25 + s0(w17) + w16;
                    uint32_t w33 = s1(w31) + w26 + c33 + w17;
                    uint32_t w34 = s1(w32) + w27 + s0(w19) + w18;
                    uint32_t w35 = s1(w33) + w28 + c35 + w19;
                    uint32_t w36 = s1(w34) + w29 + s0(w21) + w20;
                    uint32_t w37 = s1(w35) + w30 + s0(w22) + w21;
                    uint32_t w38 = s1(w36) + w31 + s0(w23) + w22;
                    uint32_t w39 = s1(w37) + w32 + s0(w24) + w23;

                    uint32_t abx = a ^ b, pab = ha_xor_hb;
                    uint32_t _t1_16 = hkw16 + S1(e) + (g ^ (e & he_xor_hf));
                    R_STEP_M(a,b,c,d,e,f,g,h, _t1_16, abx, pab);
                    uint32_t _t1_17 = hK17 + S1(e) + ch32(e,f,g) + w17;
                    R_STEP_M(a,b,c,d,e,f,g,h, _t1_17, abx, pab);
                    uint32_t _t1_18 = hkw18 + S1(e) + ch32(e,f,g);
                    R_STEP_M(a,b,c,d,e,f,g,h, _t1_18, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w19, 0x240ca1ccu, 2u, abx, pab);
                    uint32_t _t1_20 = h + S1(e) + ch32(e,f,g) + kw20;
                    R_STEP_M(a,b,c,d,e,f,g,h, _t1_20, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w21, 0x4a7484aau, 1u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w22, 0x5cb0a9dcu, 2u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w23, 0x76f988dau, 1u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w24, 0x983e5152u, 1u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w25, 0xa831c66du, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w26, 0xb00327c8u, 3u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w27, 0xbf597fc7u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w28, 0xc6e00bf3u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w29, 0xd5a79147u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w30, 0x06ca6351u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w31, 0x14292967u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w32, 0x27b70a85u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w33, 0x2e1b2138u, 3u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w34, 0x4d2c6dfcu, 2u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w35, 0x53380d13u, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w36, 0x650a7354u, 2u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w37, 0x766a0abbu, 0u, abx, pab);
                    R_STEP_CK(a,b,c,d,e,f,g,h, w38, 0x81c2c92eu, 1u, abx, pab);
                    {
                        uint32_t _t1_39 = h + S1(e) + ch32(e,f,g) + bool_add32_const(w39, 0x92722c85u, 0u);
                        uint32_t _t2_39 = S0(a) + (b ^ (abx & pab));
                        h=g; g=f; f=e; e=d+_t1_39;
                        d=c; c=b; b=a; a=_t1_39+_t2_39;
                    }

                    uint32_t a0_lo = bool_r40_a0_lo11(a, b, c, e, f, g, h, w38, w33, w25, w24);
                    uint32_t _bh0; BL_TEST_1HOT(g_bl0, a0_lo, _bh0); if (_bh0 && cb1 < P2_CAP_BL1) {
                        cb1++;
                        uint32_t w40 = s1(w38) + w33 + s0(w25) + w24;
                        uint32_t a0  = K40_PLUS_IV0 + h + S1(e) + ch32(e, f, g) + w40
                                     + S0(a) + maj32(a, b, c);
                        uint32_t _bh1; BL_TEST_1HOT(g_bl1, (a0 >> 11u) & 2047u, _bh1); if (_bh1 && cb2 < P2_CAP_BL2) {
                            cb2++;
                            uint32_t x0 = S0(a0);
                            uint32_t _bh2; BL_TEST_1HOT(g_bl2, x0 & 2047u, _bh2); if (_bh2 && cb3 < P2_CAP_BL3) {
                                cb3++;
                                uint32_t _bh3; BL_TEST_1HOT(g_bl3, (x0 >> 11u) & 2047u, _bh3); if (_bh3 && cb4 < P2_CAP_BL4) {
                                    cb4++;
                                    uint32_t x1 = S1(a0);
                                    if (bl_test(g_bl4, x1 & 2047u) && cb5 < P2_CAP_BL5) {
                                        cb5++;
                                        if (bl_test(g_bl5, (x1 >> 11u) & 2047u) && cb6 < P2_CAP_BL6) {
                                            cb6++;
                                            uint32_t x2 = s0(a0);
                                            if (bl_test(g_bl6, x2 & 2047u) && cb7 < P2_CAP_BL7) {
                                                cb7++;
                                                if (bl_test(g_bl7, (x2 >> 11u) & 2047u) && cb8 < P2_CAP_BL8) {
                                                    cb8++;
                                                    uint32_t x3 = s1(a0);
                                                    if (bl_test(g_bl8, x3 & 2047u) && cb9 < P2_CAP_BL9) {
                                                        cb9++;
                                                        if (bl_test(g_bl9, (x3 >> 11u) & 2047u) && cb10 < P2_CAP_BL10) {
                                                            cb10++;
                                                            if (bl_test(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u)) && cb11 < P2_CAP_BL11) {
                                                                cb11++;
                                                                if (bl_test(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u)) && cb12 < P2_CAP_BL12) {
                                                                    cb12++;
                                                                    if (bl_test(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u)) && cb13 < P2_CAP_BL13) {
                                                                        cb13++;
                                                                        if (bl_test(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u)) && cht < P2_CAP_HT) {
                                                                            cht++;
                                                                            uint32_t hidx = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
                                                                            uint32_t pr;
                                                                            for (pr = 0u; pr < R41_HT_MAX_PROBE; pr++) {
                                                                                if (cpr >= P2_CAP_HT_PROBES) break;
                                                                                cpr++;
                                                                                uint32_t slot = (hidx + pr) & R41_HT_MASK;
                                                                                uint16_t ci16 = g_ht_idx[slot];
                                                                                if (ci16 == 0xffffu) break;
                                                                                if (g_ht_a0[slot] == a0) {
                                                                                    if (cmatch >= P2_CAP_MATCH) break;
                                                                                    cmatch++;
                                                                                    if (phase2_verify_match((uint32_t)ci16, w15, &cf5)) return 1u;
                                                                                }
                                                                            }
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                    lo = bool_inc8(lo);
                } while (lo != 0u);
                hi++;
            } while (hi < 0x01000000u);
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================== */
uint32_t r41_4br_sf_m1024_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Verbatim Disjoint `8,192`-Core Holdout C Source (`calib_r41_sf_holdout8192_r7b.c`, SHA-256 `e2c66c3590c1431f081dc87b8d307663451d42ad7bad4fc4aa6df2e5146c24fd`) [Historical R7 Baseline; R8 Primary Holdout in Sections 3.2, 12.2, 12.3]
Offline-run `8,192`-core (`4 * 2,048`) decoupled holdout generator (`14825` bytes, `264` lines; `ci = 100000 + 4096*di + idx`, seed tag `0x20261229b7000000ULL`, fixed a-priori `C = 2^-122`; CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`). NOT organizer-executed; Tier A `verify_r41_stats_bounds.py` runs `r=16..26` staged checks live.
```c
/* Fresh disjoint 8,192-core (2,048 per DW12) decoupled holdout calibrator for
 * SHA-256 r=41 R7b sign-flipped path (DW16=0xeeffe000, DW15=0x09fe0000,
 * DW14_B0=0x7eabbe80, DW13=0x20c810a2, DW12 in {0xffdfd000, 0xffe05000,
 * 0xffe03000, 0xffdfb000}, DW11=0x0c03b9a8, DW6=0, DW5=-DW14).
 *
 * Uses a deterministic, a-priori clipping constant C = 2^-122 fixed BEFORE
 * drawing any sample, and applies Maurer & Pontil (2009, COLT, Theorem 4) to
 * Y_i = min(q_i, C) in [0, C]:
 *   E[q] >= E[Y] >= mean(Y) - sqrt(2 * V_n(Y) * ln(2/delta) / n)
 *                           - 7 * C * ln(2/delta) / (3 * (n - 1))
 * with probability >= 1 - delta. Zero sample-maximum proxy is used.
 *
 * Disjoint index range: ci = 100000 + 4096 * di + idx (idx in 0..2047),
 * seed tag 0x20261229b7000000ULL (zero overlap with R6 and R7 panels).
 *
 * Build & run:
 *   clang -O3 -std=c99 -pthread calib_r41_sf_holdout8192_r7b.c -lm -o calib_r41_sf_holdout8192_r7b
 *   ./calib_r41_sf_holdout8192_r7b calib_r41_sf_holdout8192_r7b.csv
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}

static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u},
    {0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u},
    {0xffdfb000u, 0xffe03000u},
};
static uint32_t g_w64[64];

typedef struct {
    int dw12_i, ci;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
} res_t;
typedef struct { int tid, di, s_idx, e_idx; res_t *res; } job_t;

static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t DW16=0xeeffe000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    uint32_t dw12 = DW12_4[j->di], neg_dw12 = 0u - dw12;
    uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint64_t N17 = 1ULL << 18;      /* ~163 h18 hits/core */
    const uint64_t N18_21 = 1ULL << 21;   /* ~64 h21 hits/core */
    const uint64_t N21_26 = 1ULL << 16;   /* ~510 h26 hits/core */
    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 100000 + 4096 * j->di + idx; /* Fresh disjoint indices vs R6 (10000..18191) and R7 (8192..22527) */
        uint64_t st = 0x20261229b7000000ULL ^ ((uint64_t)(ci + 1) * 0x9e3779b97f4a7c15ULL);
        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = (uint32_t)splitmix64(&st);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ 0x80000000u;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ 0x80000000u, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8]; int have_sv = 0;
        for (uint64_t k = 0; k < N17; k++) {
            uint32_t w16 = g_w64[splitmix64(&st) & 63u];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = (uint32_t)splitmix64(&st);
                if ((uint32_t)(s0(w17 ^ 0x80000000u) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ 0x80000000u) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ 0x80000000u, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (splitmix64(&st) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint64_t r0 = splitmix64(&st), r1 = splitmix64(&st);
                uint32_t W[3] = {(uint32_t)r0, (uint32_t)(r0 >> 32), (uint32_t)r1};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != 0x80000000u || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint64_t q0 = splitmix64(&st), q1 = splitmix64(&st), q2 = splitmix64(&st);
                    uint32_t Wb[6] = {(uint32_t)q0, (uint32_t)(q0 >> 32), (uint32_t)q1, (uint32_t)(q1 >> 32), (uint32_t)q2, (uint32_t)(q2 >> 32)};
                    uint32_t bs[8], bsp[8]; for (int u = 0; u < 8; u++) { bs[u] = ts[u]; bsp[u] = tsp[u]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != 0x80000000u)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==0x80000000u)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ 0x80000000u) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0 / 4294967296.0) * (18112.0 / 4294967296.0) * (1.0 / 4294967296.0) * p18 * p21 * p26 * 0.125;
        j->res[idx] = (res_t){j->di, ci, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q};
    }
    return NULL;
}

static double clipped_mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n;
    double ss = 0.0;
    for (int i = 0; i < n; i++) {
        double d = y[i] - mean;
        ss += d * d;
    }
    double var = ss / (double)(n - 1);
    double lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

int main(int argc, char **argv) {
    FILE *fp = (argc > 1) ? fopen(argv[1], "w") : NULL;
    if (fp) fprintf(fp, "dw12_i,dw12_hex,ci,h18,h20,h21,nB,h26,hf26_0,hf26_1,q\n");
    const uint32_t B6[6] = {0x80u, 0x400u, 0x1000u, 0x10000u, 0x800010u, 0x40200004u};
    for (int m = 0; m < 64; m++) {
        uint32_t w = 0xfd0c39adu;
        for (int k = 0; k < 6; k++) if ((m >> k) & 1) w ^= B6[k];
        g_w64[m] = w;
    }
    const double C_CLIP = ldexp(1.0, -122); /* Fixed a-priori constant C = 2^-122 */
    const int NC = 2048;
    const int NT = 16;
    double *y_all = (double*)calloc((size_t)(4 * NC), sizeof(double));
    double min_ceb99 = 1.0, min_cbonf99 = 1.0, min_t99 = 1.0, min_pt = 1.0;
    double wts[4] = {79538176.0/235884544.0, 38404096.0/235884544.0, 79538176.0/235884544.0, 38404096.0/235884544.0};
    double wmean = 0.0;
    int tot_clip = 0;
    for (int di = 0; di < 4; di++) {
        res_t *res = (res_t*)calloc((size_t)NC, sizeof(res_t));
        double *y = y_all + di * NC;
        pthread_t th[16]; job_t jb[16];
        for (int t = 0; t < NT; t++) {
            jb[t] = (job_t){t, di, t * NC / NT, (t + 1) * NC / NT, res};
            pthread_create(&th[t], NULL, wrk, &jb[t]);
        }
        for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
        uint64_t th18=0, th20=0, th21=0, tnB=0, th26=0, tf0=0, tf1=0;
        int nz = 0, nclip = 0;
        double sall = 0.0, sy = 0.0, sp18 = 0.0, sp21 = 0.0, sp26 = 0.0;
        double coh[4] = {0};
        for (int i = 0; i < NC; i++) {
            th18+=res[i].h18; th20+=res[i].h20; th21+=res[i].h21; tnB+=res[i].nB; th26+=res[i].h26;
            tf0+=res[i].hf26_0; tf1+=res[i].hf26_1;
            sall+=res[i].q; sp18+=res[i].p18; sp21+=res[i].p21; sp26+=res[i].p26;
            double yi = res[i].q < C_CLIP ? res[i].q : C_CLIP;
            if (res[i].q > C_CLIP) nclip++;
            y[i] = yi; sy += yi;
            coh[i / 512] += res[i].q / 512.0;
            if (res[i].h26 == 0) nz++;
            if (fp) fprintf(fp, "%d,%08x,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.12e\n",
                            di, DW12_4[di], res[i].ci,
                            (unsigned long long)res[i].h18, (unsigned long long)res[i].h20,
                            (unsigned long long)res[i].h21, (unsigned long long)res[i].nB,
                            (unsigned long long)res[i].h26, (unsigned long long)res[i].hf26_0,
                            (unsigned long long)res[i].hf26_1, res[i].q);
        }
        tot_clip += nclip;
        double mall = sall / NC, my = sy / NC, s2 = 0.0, s2y = 0.0, ssb = 0.0, ssw = 0.0;
        for (int i = 0; i < NC; i++) {
            s2 += (res[i].q - mall) * (res[i].q - mall);
            s2y += (y[i] - my) * (y[i] - my);
        }
        for (int c = 0; c < 4; c++) ssb += 512.0 * (coh[c] - mall) * (coh[c] - mall);
        for (int i = 0; i < NC; i++) ssw += (res[i].q - coh[i / 512]) * (res[i].q - coh[i / 512]);
        double F = (ssb / 3.0) / (ssw / (double)(NC - 4));
        double var = s2 / (NC - 1.0), vary = s2y / (NC - 1.0), se = sqrt(var / NC);
        double t99 = mall - 2.328 * se;
        double ceb99 = clipped_mp_lcb(y, NC, C_CLIP, 0.01);
        double cbonf99 = clipped_mp_lcb(y, NC, C_CLIP, 0.0025);
        double cmin = coh[0]; for (int c = 1; c < 4; c++) if (coh[c] < cmin) cmin = coh[c];
        printf("DW12=0x%08x (NC=%d, nz=%d, clip=%d): mean_h18=%.2f(2^%.4f) mean_h20=%.2f mean_h21=%.2f(2^%.4f) mean_h26=%.2f(2^%.4f, nB=%llu) f26_0=%.4f f26_1=%.4f\n",
               DW12_4[di], NC, nz, nclip, (double)th18/NC, log2(sp18/NC), (double)th20/NC, (double)th21/NC, log2(sp21/NC),
               (double)th26/NC, log2(sp26/NC), (unsigned long long)tnB, (double)tf0/(double)th26, (double)tf1/(double)th26);
        printf("  q_pt=2^%.5f  Y_mean=2^%.5f  t99=2^%.5f  cEB99(d=.01)=2^%.5f  cBonf99(d=.0025)=2^%.5f  cmin512=2^%.5f\n",
               log2(mall), log2(my), log2(t99), log2(ceb99), log2(cbonf99), log2(cmin));
        printf("  sd/m=%.4f  sdY/mY=%.4f  coh=[2^%.5f,2^%.5f,2^%.5f,2^%.5f]  F=%.4f\n",
               sqrt(var)/mall, sqrt(vary)/my, log2(coh[0]), log2(coh[1]), log2(coh[2]), log2(coh[3]), F);
        if (ceb99 < min_ceb99) min_ceb99 = ceb99;
        if (cbonf99 < min_cbonf99) min_cbonf99 = cbonf99;
        if (t99 < min_t99) min_t99 = t99;
        if (mall < min_pt) min_pt = mall;
        wmean += wts[di] * mall;
        free(res);
    }
    double pool_ceb99 = clipped_mp_lcb(y_all, 4 * NC, C_CLIP, 0.01);
    free(y_all);
    if (fp) fclose(fp);
    printf("SUMMARY (8,192 fresh disjoint cores, C=2^-122, clipped=%d/8192):\n", tot_clip);
    printf("  wmean=2^%.5f  min_pt=2^%.5f  min_t99=2^%.5f  min_cEB99=2^%.5f  min_cBonf99=2^%.5f  pool_cEB99=2^%.5f\n",
           log2(wmean), log2(min_pt), log2(min_t99), log2(min_ceb99), log2(min_cbonf99), log2(pool_ceb99));
    return 0;
}
```

## 9. Verbatim Full-`2^32` H5 `W[9..7]` Closure Calibrator C Source (`calib_h5_large.c`, SHA-256 `2c60a52c6d541c3fd968247adca8c7e334c6880d17fd8f9c6271b2260eccd0d7`) [Historical R7 Baseline Retained for H5]
Offline-run full-`2^32` size-biased calibrator (`5915` bytes, `136` lines; `N_SB=512/512/256`, raw output `h5_large_out.txt` SHA-256 `fa7dbe148514091e179dbecc4bcc9c0def285ff6a9af69fd74b650707fe89117`). `F_NZ` (37 atoms, max `128 = CAP_W7`) reproduces verbatim to `4.97e-11`.
```c
/* Exact full-2^32 size-biased calibration of W[9], W[8], W[7] closure multiplicities
 * across all 4 d5 branches DW5_4 = {0x81544180, 0x81344180, 0x7f544180, 0x7f344180}.
 * Outputs per-trial exact counts to stdout/csv for bootstrap LCB & burst MC. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

static inline uint32_t ror32(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t s0(uint32_t x){ return ror32(x,7)^ror32(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return ror32(x,17)^ror32(x,19)^(x>>10); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g){ return g^(e&(f^g)); }
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}

static uint32_t s0_inv_tab[32];
static void init_s0_inv(void){
    uint32_t A[32], B[32];
    for (int i = 0; i < 32; i++) { A[i] = s0(1u << i); B[i] = 1u << i; }
    for (int col = 0; col < 32; col++) {
        int piv = -1;
        for (int r = col; r < 32; r++) if ((A[r] >> col) & 1u) { piv = r; break; }
        uint32_t t = A[col]; A[col] = A[piv]; A[piv] = t;
        t = B[col]; B[col] = B[piv]; B[piv] = t;
        for (int r = 0; r < 32; r++) if (r != col && ((A[r] >> col) & 1u)) {
            A[r] ^= A[col]; B[r] ^= B[col];
        }
    }
    for (int col = 0; col < 32; col++) s0_inv_tab[col] = B[col];
}
static inline uint32_t s0_inv(uint32_t y){
    uint32_t x = 0;
    while (y) { int b = __builtin_ctz(y); x ^= s0_inv_tab[b]; y &= y - 1u; }
    return x;
}

static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};

#define NT 16
#define NW9 32   /* 512 exact full-2^32 size-biased W9 AND 512 W8! */
#define NW7 16   /* 256 exact full-2^32 size-biased W7! */

typedef struct {
    int tid;
    uint32_t w9_m[NW9], w8_m[NW9], w7_m[NW7], w7_ds0[NW7];
} job_t;

static void *wrk(void *arg){
    job_t *j = (job_t*)arg;
    uint64_t st = 0x20261229c0000000ULL ^ ((uint64_t)(j->tid + 1) * 0x9e3779b97f4a7c15ULL);
    const uint32_t DW16 = 0xeeffe000u, NEG_DW15 = 0xf6020000u;
    for (int t = 0; t < NW9; t++) {
        int br = (j->tid * NW9 + t) & 3;
        uint32_t dw14 = DW14_4[br], d5 = DW5_4[br];
        uint32_t w14 = (uint32_t)splitmix64(&st);
        uint32_t d9 = DW16 - (s1(w14 + dw14) - s1(w14));
        uint32_t e8 = (uint32_t)splitmix64(&st), e8p = (uint32_t)splitmix64(&st);
        uint32_t e7 = (uint32_t)splitmix64(&st), e7p = (uint32_t)splitmix64(&st);
        uint32_t c9 = (uint32_t)splitmix64(&st), w9_0 = (uint32_t)splitmix64(&st);
        uint32_t e6_0 = c9 - w9_0, e6p_0 = e6_0 + d5;
        uint32_t dw8_0 = 0x80000000u - (s0(w9_0 + d9) - s0(w9_0));
        uint32_t dC8_b = (ch32(e8p, e7p, e6p_0) - ch32(e8, e7, e6_0)) + dw8_0;
        /* Optimize inner loop by precomputing xor-diff masks: ch(e,f,g) = g ^ (e&(f^g)) */
        uint32_t d8_fg = e8 ^ e8p, e8_inv = ~e8;
        uint32_t m9 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w9 = (uint32_t)w;
            uint32_t e6 = c9 - w9, e6p = e6 + d5;
            uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
            if ((uint32_t)(dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8) == 0u) m9++;
        }
        (void)d8_fg; (void)e8_inv;
        j->w9_m[t] = m9;

        uint32_t c8 = (uint32_t)splitmix64(&st), w8_0 = (uint32_t)splitmix64(&st);
        uint32_t e5_0 = c8 - w8_0;
        uint32_t dw7_0 = (0u - DW16) - (s0(w8_0 + dw8_0) - s0(w8_0));
        uint32_t dC7_b = (ch32(e7p, e6p_0, e5_0) - ch32(e7, e6_0, e5_0)) + dw7_0;
        uint32_t m8 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w8 = (uint32_t)w;
            uint32_t e5 = c8 - w8;
            uint32_t dw7 = (0u - DW16) - (s0(w8 + dw8_0) - s0(w8));
            if ((uint32_t)(dC7_b - (ch32(e7p, e6p_0, e5) - ch32(e7, e6_0, e5)) - dw7) == 0u) m8++;
        }
        j->w8_m[t] = m8;
    }
    for (int t = 0; t < NW7; t++) {
        int br = (j->tid * NW7 + t) & 3;
        uint32_t d5 = DW5_4[br];
        uint32_t w7_0 = (uint32_t)splitmix64(&st);
        uint32_t w7p_0 = s0_inv(s0(w7_0) + NEG_DW15);
        uint32_t dw7 = w7p_0 - w7_0;
        uint32_t e6 = (uint32_t)splitmix64(&st), e6p = e6 + d5;
        uint32_t e5 = (uint32_t)splitmix64(&st), c7 = (uint32_t)splitmix64(&st);
        uint32_t e4_0 = c7 - w7_0;
        uint32_t tgt = ch32(e6p, e5, e4_0) - ch32(e6, e5, e4_0);
        uint32_t ds0_n = 0, both_n = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w7 = (uint32_t)w;
            if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == NEG_DW15) {
                ds0_n++;
                uint32_t e4 = c7 - w7;
                if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt) both_n++;
            }
        }
        j->w7_ds0[t] = ds0_n;
        j->w7_m[t] = both_n;
    }
    return NULL;
}

int main(int argc, char **argv){
    init_s0_inv();
    pthread_t th[NT]; job_t jb[NT] = {0};
    for (int i=0;i<NT;i++) { jb[i].tid=i; pthread_create(&th[i], NULL, wrk, &jb[i]); }
    for (int i=0;i<NT;i++) pthread_join(th[i], NULL);
    FILE *fp = (argc > 1) ? fopen(argv[1], "w") : stdout;
    fprintf(fp, "W9:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) fprintf(fp, " %u", jb[i].w9_m[t]);
    fprintf(fp, "\nW8:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) fprintf(fp, " %u", jb[i].w8_m[t]);
    fprintf(fp, "\nW7:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) fprintf(fp, " %u", jb[i].w7_m[t]);
    fprintf(fp, "\nW7_DS0:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) fprintf(fp, " %u", jb[i].w7_ds0[t]);
    fprintf(fp, "\n");
    if (fp != stdout) fclose(fp);
    return 0;
}
```

## 10. Verbatim `N=8,388,608` Phase-1 Outer Calibrator C Source (`calib_r41_sf_p1_r7d.c`, SHA-256 `1b2a7d8594ff98483b749794eede68bb0e91f57530d31a20266aabec42b8894d`) [Historical R7 Baseline Retained for H4 eq14/out]
Offline-run `8,388,608`-outer (`2^23`, seed `0x20261229d7000000ULL`) Phase-1 calibrator (`13606` bytes, `227` lines) verifying `w15/out = 1591.2105` (`99% CI [1588.4133, 1594.0078]`), `eq14/out = 4.001550` (`sd=26.1567`, `max=15,212`, `99% CI [3.978288, 4.024812]`), and `lo7/out = 0.249653` (`sd=2.3498`, `max=903`, `99% CI [0.247563, 0.251743]`). `P1_G_WIN` is sized conservatively against `eq14/out = 3.6854`.
```c
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <string.h>

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t rr(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return rr(x,2)^rr(x,13)^rr(x,22);}
static inline uint32_t S1(uint32_t x){return rr(x,6)^rr(x,11)^rr(x,25);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t sm64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd_s(uint32_t a1,uint32_t a0,uint32_t b0,uint32_t c0,
                       uint32_t e1,uint32_t e0,uint32_t f0,uint32_t g0,
                       uint32_t w,uint32_t k,uint32_t *d0,uint32_t *h0){
    uint32_t t1=a1-(S0(a0)+maj32(a0,b0,c0));
    *d0=e1-t1; *h0=t1-S1(e0)-ch32(e0,f0,g0)-k-w;
}
#define DW17_C 0x80000000u
#define DW16_C 0xeeffe000u
#define DW15_C 0x09fe0000u
#define DW13_C 0x20c810a2u
static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};
static const uint32_t F13_REPS[8] = {
    0x8f387c78u,0x8f3a7479u,0xcfb87e7cu,0xcfba767du,
    0x0f3a7870u,0x0f387071u,0x4fba7a74u,0x4fb87275u
};
typedef struct {
    uint32_t C15,C15p,T1_11,T1_11p,C14,C14p,K10,K10p,DC[4];
    uint32_t E14,E14p,E13,E13p,A12,A12p,A11,A11p,A10,A10p,A9,A9p;
    uint32_t T1_13,T1_13p,T1_12,T1_12p,C13_b,C13p_b;
    uint32_t CH14_0,CH14p_0,NE14,NE14p,NE13,NE13p,MJ10_0,MJ10_X,MJ10p_0,MJ10p_X;
    uint64_t n_w15, n_pass, n_eq14[4], n_lo7_a, n_lo7_b;
    uint64_t cur_eq, cur_lo7, cur_w15;
    double eq_sum, eq_sq, lo7_sum, lo7_sq, w15_sum, w15_sq;
    uint64_t max_eq, max_lo7;
} ctx_t;

static void check_eq14(ctx_t *p, uint32_t w15, uint32_t w14, uint32_t br) {
    p->n_eq14[br]++; p->cur_eq++;
    uint32_t d14 = DW14_4[br];
    uint32_t e12 = p->C15 - w15, e12p = p->C15p - (w15 + DW15_C);
    uint32_t e11 = p->C14 - ch32(p->E14,p->E13,e12) - w14;
    uint32_t e11p = p->C14p - ch32(p->E14p,p->E13p,e12p) - (w14 + d14);
    uint32_t c13 = p->C13_b - ch32(p->E13,e12,e11);
    uint32_t c13p = p->C13p_b - ch32(p->E13p,e12p,e11p);
    uint32_t a8 = e12 - p->T1_11, a8p = e12p - p->T1_11p;
    uint32_t t1_10 = p->A11 - (S0(p->A10) + maj32(p->A10,p->A9,a8));
    uint32_t t1_10p = p->A11p - (S0(p->A10p) + maj32(p->A10p,p->A9p,a8p));
    uint32_t a7 = e11 - t1_10, a7p = e11p - t1_10p;
    uint32_t t2_9 = S0(p->A9) + maj32(p->A9,a8,a7), t2_9p = S0(p->A9p) + maj32(p->A9p,a8p,a7p);
    uint32_t ka6 = p->A10 - t2_9, ka6p = p->A10p - t2_9p;
    uint32_t dC12_ref = (p->T1_12p - S1(e12p)) - (p->T1_12 - S1(e12)) - 0xffdfd000u;
    uint32_t dK8 = (S0(a8p) - p->A9p) - (S0(a8) - p->A9);
    uint32_t dck = dC12_ref + dK8;
    for (int c=0;c<8;c++) {
        uint32_t rep = F13_REPS[c];
        uint32_t e10=c13-rep, e10p=c13p-(rep+DW13_C), a6=e10-ka6, a6p=e10p-ka6p;
        if (((dck - (ch32(e12p,e11p,e10p)-ch32(e12,e11,e10)) + (maj32(a8p,a7p,a6p)-maj32(a8,a7,a6))) & 127u) == 0u) {
            if (c<4) p->n_lo7_a++; else p->n_lo7_b++;
            p->cur_lo7++;
        }
    }
}
static void dfs_lvl(ctx_t *p, int B, uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, int ceq) {
    if (B == 32) {
        uint32_t b0 = ((w14>>24u)&1u)^1u, b1 = ((w14>>20u)&1u)^1u;
        check_eq14(p, w15, w14, (b0<<1u)|b1);
        return;
    }
    uint32_t b15_lo=0, b15_hi=1, b14_lo=0, b14_hi=1;
    uint32_t b1_br=(B>20)?(((w14>>20u)&1u)^1u):0u, b0_br=(B>24)?(((w14>>24u)&1u)^1u):0u;
    switch (B) {
        case 4:  b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 14: b15_lo=b15_hi=((w15>>10)&1)^1; break;
        case 16: b15_lo=b15_hi=((w15>>12)&1)^1; break;
        case 17: b15_lo=b15_hi=1; break;
        case 19: b15_lo=b15_hi=(w15>>10)&1; break;
        case 21: b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 23: b15_lo=b15_hi=((w15>>6)&1)^b1_br; break;
        case 25: b15_lo=b15_hi=0; break;
        case 26: b15_lo=b15_hi=((w15>>16)^(w15>>23)^(w15>>24))&1; break;
        case 27: b15_lo=b15_hi=0; break;
        case 28: b15_lo=b15_hi=((w15>>13)&1)^1; break;
        case 29: b15_lo=b15_hi=(w15>>8)&1; break;
        case 31: b15_lo=b15_hi=((w15>>10)&1)^b0_br; break;
    }
    switch (B) {
        case 4: case 5: case 8: case 11: case 14: case 26: b14_lo=b14_hi=0; break;
        case 7: case 9: case 15: case 18: case 19: case 22: case 30: b14_lo=b14_hi=1; break;
        case 23: b14_lo=b14_hi=((w14>>12)&1)^1; break;
        case 25: b14_lo=b14_hi=(w14>>10)&1; break;
        case 29: b14_lo=b14_hi=((w14>>10)&1)^1; break;
        case 31: b14_lo=b14_hi=((w14>>10)^(w14>>27)^1)&1; break;
    }
    uint32_t br_idx=(b0_br<<1u)|b1_br;
    uint32_t dcb=(p->DC[br_idx]>>B)&1u, dw14b=(DW14_4[br_idx]>>B)&1u, dw15b=(DW15_C>>B)&1u;
    uint32_t c15b=(p->C15>>B)&1,c15pb=(p->C15p>>B)&1,t11b=(p->T1_11>>B)&1,t11pb=(p->T1_11p>>B)&1;
    uint32_t c14b=(p->C14>>B)&1,c14pb=(p->C14p>>B)&1,k10b=(p->K10>>B)&1,k10pb=(p->K10p>>B)&1;
    uint32_t ch14_0=(p->CH14_0>>B)&1,ch14p0=(p->CH14p_0>>B)&1,ne14b=(p->NE14>>B)&1,ne14pb=(p->NE14p>>B)&1;
    uint32_t e13b=(p->E13>>B)&1,e13pb=(p->E13p>>B)&1,ne13b=(p->NE13>>B)&1,ne13pb=(p->NE13p>>B)&1;
    uint32_t mj10_0=(p->MJ10_0>>B)&1,mj10_x=(p->MJ10_X>>B)&1,mj10p0=(p->MJ10p_0>>B)&1,mj10px=(p->MJ10p_X>>B)&1;
    uint32_t a9b=(p->A9>>B)&1,a9pb=(p->A9p>>B)&1;
    for (uint32_t b15=b15_lo;b15<=b15_hi;b15++) {
        p->n_w15++; p->cur_w15++;
        uint32_t w15pb=(b15+dw15b+cw15p)&1, ncw15p=(b15+dw15b+cw15p)>>1;
        int e12v=(int)c15b-(int)b15-(int)ce12; uint32_t e12b=e12v&1, nce12=e12v<0;
        int e12pv=(int)c15pb-(int)w15pb-(int)ce12p; uint32_t e12pb=e12pv&1, nce12p=e12pv<0;
        int a8v=(int)e12b-(int)t11b-(int)ca8; uint32_t a8b=a8v&1, nca8=a8v<0;
        int a8pv=(int)e12pb-(int)t11pb-(int)ca8p; uint32_t a8pb=a8pv&1, nca8p=a8pv<0;
        uint32_t ch14=ch14_0^(ne14b&e12b), ch14p=ch14p0^(ne14pb&e12pb);
        uint32_t mj10=mj10_0^(mj10_x&a8b), mj10p=mj10p0^(mj10px&a8pb);
        for (uint32_t b14=b14_lo;b14<=b14_hi;b14++) {
            uint32_t w14pb=(b14+dw14b+cw14p)&1, ncw14p=(b14+dw14b+cw14p)>>1;
            int e11v=(int)c14b-(int)ch14-(int)b14-(int)be11; uint32_t e11b=e11v&1, nbe11=(uint32_t)((-e11v+1)>>1);
            int e11pv=(int)c14pb-(int)ch14p-(int)w14pb-(int)be11p; uint32_t e11pb=e11pv&1, nbe11p=(uint32_t)((-e11pv+1)>>1);
            int a7v=(int)e11b+(int)k10b+(int)mj10+(int)ca7; uint32_t a7b=a7v&1, nca7=a7v>>1;
            int a7pv=(int)e11pb+(int)k10pb+(int)mj10p+(int)ca7p; uint32_t a7pb=a7pv&1, nca7p=a7pv>>1;
            uint32_t ch13=(e13b&e12b)^(ne13b&e11b), ch13p=(e13pb&e12pb)^(ne13pb&e11pb);
            uint32_t mj9=(a9b&a8b)^((a9b^a8b)&a7b), mj9p=(a9pb&a8pb)^((a9pb^a8pb)&a7pb);
            int s=(int)dcb+(int)ch13-(int)ch13p+(int)mj9p-(int)mj9+ceq;
            if (s&1) continue;
            p->n_pass++;
            dfs_lvl(p,B+1,w15|(b15<<B),w14|(b14<<B),nce12,ncw15p,nce12p,nca8,nca8p,nbe11,ncw14p,nbe11p,nca7,nca7p,s>>1);
        }
    }
}
typedef struct { int tid, nout; uint64_t seed; ctx_t acc; } job_t;
static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t RCA=0x0b4d133cu,RCE=0x8aa5001au,RW17=0x9f925b84u,RW16=0xfd0c39adu;
    const uint32_t CXA=0xa2140240u,MA19=0x22140240u,A1_19=0x02000040u,A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u,E1_20=0x00000200u,E2_20=0x00082000u,ME19=0x20040200u,DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u,C0V=0x50081084u,C2M=0x50a11494u,C2V=0x40001084u,C4V=0x40000200u;
    uint64_t rng = j->seed ^ ((uint64_t)(j->tid+1)*0x9e3779b97f4a7c15ULL);
    ctx_t p; memset(&p, 0, sizeof(p));
    for (int i = 0; i < j->nout; i++) {
        uint32_t u[6]; for(int q=0;q<6;q++) u[q]=(uint32_t)sm64(&rng);
        uint32_t A16=(u[0]&~(CXA|C0M))|(CXA|C0V);
        uint32_t db=u[1]&~MA19, AL15=db|A1_19, AR15=db|A2_19;
        uint32_t gb=u[2]&~(ME20|C2M), EL16=gb|(E1_20|C2V), ER16=gb|(E2_20|C2V);
        uint32_t hb=u[3]&~ME19, EL15=hb|ME19, ER15=hb;
        uint32_t ER14=u[4]|C4V, EL14=ER14+DE18, AL14=u[5], AR14=AL14^DW17_C;
        uint32_t A18=RCA+RW17, E18=RCE+RW17;
        uint32_t d17,h17,d17p,h17p,d16,h16,d16p,h16p;
        step_bwd_s(A18,A16,AL15,AL14,E18,EL16,EL15,EL14,RW17,K[17],&d17,&h17);
        step_bwd_s(A18,A16,AR15,AR14,E18,ER16,ER15,ER14,RW17^DW17_C,K[17],&d17p,&h17p);
        step_bwd_s(A16,AL15,AL14,d17,EL16,EL15,EL14,h17,RW16,K[16],&d16,&h16);
        step_bwd_s(A16,AR15,AR14,d17p,ER16,ER15,ER14,h17p,RW16+DW16_C,K[16],&d16p,&h16p);
        uint32_t A16s=AL15,A15=AL14,A14=d17,A13=d16,E16s=EL15,E15=EL14,E14=h17,E13=h16;
        uint32_t A16p=AR15,A15p=AR14,A14p=d17p,A13p=d16p,E16p=ER15,E15p=ER14,E14p=h17p,E13p=h16p;
        p.E14=E14; p.E13=E13; p.E14p=E14p; p.E13p=E13p;
        uint32_t T1_15=A16s-(S0(A15)+maj32(A15,A14,A13)), T1_15p=A16p-(S0(A15p)+maj32(A15p,A14p,A13p));
        uint32_t A12=E16s-T1_15, A12p=E16p-T1_15p; p.A12=A12; p.A12p=A12p;
        p.C15=T1_15-S1(E15)-ch32(E15,E14,E13)-K[15]; p.C15p=T1_15p-S1(E15p)-ch32(E15p,E14p,E13p)-K[15];
        uint32_t T1_14=A15-(S0(A14)+maj32(A14,A13,A12)), T1_14p=A15p-(S0(A14p)+maj32(A14p,A13p,A12p));
        uint32_t A11=E15-T1_14, A11p=E15p-T1_14p; p.A11=A11; p.A11p=A11p;
        p.C14=T1_14-S1(E14)-K[14]; p.C14p=T1_14p-S1(E14p)-K[14];
        uint32_t T1_13=A14-(S0(A13)+maj32(A13,A12,A11)), T1_13p=A14p-(S0(A13p)+maj32(A13p,A12p,A11p));
        uint32_t A10=E14-T1_13, A10p=E14p-T1_13p; p.T1_13=T1_13; p.T1_13p=T1_13p;
        p.C13_b=T1_13-S1(E13)-K[13]; p.C13p_b=T1_13p-S1(E13p)-K[13];
        uint32_t dC13=(T1_13p-S1(E13p))-(T1_13-S1(E13))-DW13_C;
        uint32_t T1_12=A13-(S0(A12)+maj32(A12,A11,A10)), T1_12p=A13p-(S0(A12p)+maj32(A12p,A11p,A10p));
        uint32_t A9=E13-T1_12, A9p=E13p-T1_12p; p.T1_12=T1_12; p.T1_12p=T1_12p;
        p.T1_11=A12-(S0(A11)+maj32(A11,A10,A9)); p.T1_11p=A12p-(S0(A11p)+maj32(A11p,A10p,A9p));
        p.K10=S0(A10)-A11; p.K10p=S0(A10p)-A11p;
        uint32_t base_dc=dC13+((S0(A9p)-A10p)-(S0(A9)-A10));
        for (int br=0;br<4;br++) p.DC[br]=base_dc-DW5_4[br];
        p.A10=A10; p.A10p=A10p; p.A9=A9; p.A9p=A9p;
        p.CH14_0=E14&E13; p.CH14p_0=E14p&E13p;
        p.NE14=~E14; p.NE14p=~E14p; p.NE13=~E13; p.NE13p=~E13p;
        p.MJ10_0=A10&A9; p.MJ10_X=A10^A9; p.MJ10p_0=A10p&A9p; p.MJ10p_X=A10p^A9p;
        p.cur_eq=0; p.cur_lo7=0; p.cur_w15=0;
        dfs_lvl(&p,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
        p.eq_sum += (double)p.cur_eq; p.eq_sq += (double)p.cur_eq*(double)p.cur_eq;
        p.lo7_sum += (double)p.cur_lo7; p.lo7_sq += (double)p.cur_lo7*(double)p.cur_lo7;
        p.w15_sum += (double)p.cur_w15; p.w15_sq += (double)p.cur_w15*(double)p.cur_w15;
        if (p.cur_eq > p.max_eq) p.max_eq = p.cur_eq;
        if (p.cur_lo7 > p.max_lo7) p.max_lo7 = p.cur_lo7;
    }
    j->acc = p; return NULL;
}
int main(void) {
    const int NOUT = 1 << 23, NT = 16; /* 8,388,608 fresh independent outers */
    pthread_t th[16]; job_t jb[16];
    for (int t=0;t<NT;t++){jb[t].tid=t; jb[t].nout=NOUT/NT; jb[t].seed=0x20261229d7000000ULL; pthread_create(&th[t],NULL,wrk,&jb[t]);}
    ctx_t s; memset(&s,0,sizeof(s));
    for (int t=0;t<NT;t++){
        pthread_join(th[t],NULL);
        s.n_w15+=jb[t].acc.n_w15; s.n_pass+=jb[t].acc.n_pass;
        s.n_lo7_a+=jb[t].acc.n_lo7_a; s.n_lo7_b+=jb[t].acc.n_lo7_b;
        s.eq_sum+=jb[t].acc.eq_sum; s.eq_sq+=jb[t].acc.eq_sq;
        s.lo7_sum+=jb[t].acc.lo7_sum; s.lo7_sq+=jb[t].acc.lo7_sq;
        s.w15_sum+=jb[t].acc.w15_sum; s.w15_sq+=jb[t].acc.w15_sq;
        if (jb[t].acc.max_eq>s.max_eq) s.max_eq=jb[t].acc.max_eq;
        if (jb[t].acc.max_lo7>s.max_lo7) s.max_lo7=jb[t].acc.max_lo7;
        for(int k=0;k<4;k++) s.n_eq14[k]+=jb[t].acc.n_eq14[k];
    }
    double N=(double)NOUT;
    double eq_m=s.eq_sum/N, eq_v=(s.eq_sq/N-eq_m*eq_m), eq_se=sqrt(eq_v/N);
    double l7_m=s.lo7_sum/N, l7_v=(s.lo7_sq/N-l7_m*l7_m), l7_se=sqrt(l7_v/N);
    double w_m=s.w15_sum/N, w_v=(s.w15_sq/N-w_m*w_m), w_se=sqrt(w_v/N);
    printf("N=%d fresh outers (seed 0x20261229d7000000):\n", NOUT);
    printf("  w15/out  = %.4f  sd=%.2f  se=%.4f  99%%CI=[%.4f, %.4f]\n", w_m, sqrt(w_v), w_se, w_m-2.5758*w_se, w_m+2.5758*w_se);
    printf("  pass/out = %.4f\n", s.n_pass/N);
    printf("  eq14/out = %.6f  sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", eq_m, sqrt(eq_v), eq_se, eq_m-2.5758*eq_se, eq_m+2.5758*eq_se, (unsigned long long)s.max_eq);
    printf("  eq14 br  = [%.4f, %.4f, %.4f, %.4f]\n", s.n_eq14[0]/N, s.n_eq14[1]/N, s.n_eq14[2]/N, s.n_eq14[3]/N);
    printf("  lo7/out  = %.6f  (A=%.6f B=%.6f) sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", l7_m, s.n_lo7_a/N, s.n_lo7_b/N, sqrt(l7_v), l7_se, l7_m-2.5758*l7_se, l7_m+2.5758*l7_se, (unsigned long long)s.max_lo7);
    return 0;
}
```

## 11. Offline PRNG Justification, Seed-Domain Audit & Independent `ChaCha20` Cross-Check (`H-EXP-PRNG`, `H11`) [Historical R7 Baseline; chacha20_prng.h Reused in Section 12.2]

### 11.1 Published Reference for `SplitMix64`
The three embedded offline C calibrators (`calib_r41_sf_holdout8192_r7b.c` Sec.8, `calib_h5_large.c` Sec.9, and `calib_r41_sf_p1_r7d.c` Sec.10) and the live Python scripts use `SplitMix64` (Steele, Lea & Flood, *Fast Splittable Pseudorandom Number Generators*, OOPSLA 2014, validated against TestU01 including BigCrush and DieHarder; exact Stafford Mix13 constants `gamma=0x9e3779b97f4a7c15`, `m1=0xbf58476d1ce4e5b9`, `m2=0x94d049bb133111eb`, shifts `30/27/31`, also known to pass TestU01 BigCrush and PractRand).

### 11.2 Seed-Domain Disjointness & Honest Weyl-Sequence Audit Across All 3 Embedded C Calibrators
Exact initial 64-bit state formulas (`gamma = 0x9e3779b97f4a7c15ULL`, `st_{n+1} = st_n + gamma mod 2^64`):
- **Holdout (`calib_r41_sf_holdout8192_r7b.c`, Sec.8):** `ci = 100000 + 4096*di + idx` (`di in 0..3`, `idx in 0..2047`; disjoint `ci` vs legacy R6 `10000..18191` and R7 `8192..22527`), `st = 0x20261229b7000000ULL ^ ((uint64_t)(ci + 1) * gamma)` (`8,192` streams, max `< 2^26` draws/stream).
- **H5 (`calib_h5_large.c`, Sec.9):** `tid in 0..15`, `st = 0x20261229c0000000ULL ^ ((uint64_t)(tid + 1) * gamma)` (`16` streams, max `< 2^9` draws/stream).
- **Phase-1 (`calib_r41_sf_p1_r7d.c`, Sec.10):** `tid in 0..15`, `st = 0x20261229d7000000ULL ^ ((uint64_t)(tid + 1) * gamma)` (`16` streams, max `< 2^22` draws/stream).

Exact modular Weyl-sequence audit (`pos = (st * gamma^-1) mod 2^64` across all `8,192 + 16 + 16 = 8,224` streams):
- `8,224 / 8,224` distinct initial 64-bit states; `0` pairwise intersections across panels (`ho & h5 = 0`, `ho & p1 = 0`, `h5 & p1 = 0`).
- Minimum **cross-panel** Weyl-step gap: `19,830,333,881,803` (`~2^44` >> max stream length `2^26`), between `p1:tid=0` and `ho:di=3,idx=1835,ci=114123` -> **provably zero cross-panel overlap**.
- Minimum **intra-panel** Weyl-step gap: `p1` = `117,619,635,859,226,634` (`> 2^56`), `h5` = `113,467,495,452,508,158` (`> 2^56`) -> **provably zero intra-panel overlap**.
- Holdout vs legacy R6/R7 `ci` range (same tag `0x20261229b7000000ULL`): `0` index overlap, min Weyl gap `77,908` (`~2^16`).
- **Honest disclosure -- holdout internal Weyl-sequence shift:** Because `0x20261229b7000000ULL` has 24 zero low bits, XORing it into `(ci+1)*gamma` preserves low-bit increments and produces `769` pairs within the `8,192`-core holdout (`1,475/8,192` cores, `442` cross-`DW12`) with Weyl gap `< 2^25` (min gap `12` between `ci=105674` and `105686`; `gap=91` occurs `218` times; max `< 2^14`). Because each core consumes its first 6 draws as outer state `u[0..5]` before entering independent rounds, empirical Pearson correlation of `q` across those `769` pairs is `r = -0.06991` (`SE = 0.03611`, `z = -1.94`), and the `6,717` non-participating cores have mean `2^-123.52169` vs `2^-123.51484` overall. To verify that neither `SplitMix64` nor these Weyl shifts bias any result, Section 11.3 re-runs all three calibrators under a **cryptographically independent `ChaCha20-RFC8439-CTR` CSPRNG** with strictly disjoint 96-bit nonces and zero stream overlap.

### 11.3 Independent `ChaCha20-RFC8439-CTR` Cross-Check (OS Entropy Seed, Zero Overlap)
- **PRNG:** Self-contained RFC 8439 20-round `ChaCha20-CTR` (`chacha20_prng.h`), completely unrelated algebraically to both `SplitMix64` and `SHA-256`. Startup KAT asserts exact RFC 8439 Section 2.3.2 block-1 keystream words (`out[0]=0xe4e7f110`, `out[1]=0x15593bd1`, `out[15]=0x4e3c50a2`, matching `10 f1 e7 e4 ... a2 50 3c 4e`).
- **Fresh OS Seed (`/dev/urandom`, 256 bits, recorded verbatim):** `57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc` (`os_seed.hex` SHA-256 `1ca922e4c8a18e22a652fabb578bdddff87e1bb4d0ff395438c2f36352d8fd28`).
- **Disjoint 96-bit Nonces:** `(panel_id, stream_hi, stream_lo)` = `(1, di, ci)` for Holdout (`8,192` streams), `(2, tid, 0)` for `P1` (`64` streams), `(3, tid, 0)` for `H5` (`64` streams) -> **provably zero overlap across all `8,320` streams**.
- **Environment & Commands (`centurion`, `gcc -O3 -std=c99 -Wall -Wextra -pthread -lm`, Nomad job `sha256-r41-r7e-cc20-xcheck2-20261229T092211Z-6d89`, 64 threads):**
  - `./xcheck_p1_cc20 <SEED> 8388608 > p1_cc20.log`
  - `./xcheck_h5_cc20 <SEED> > h5_cc20.log`
  - `./xcheck_holdout8192_cc20 <SEED> holdout8192_cc20.csv > ho_cc20.log`
- **Artifact SHA-256 Digests:**
  - `chacha20_prng.h`: `9bd76a7baf21923fb755106302f2b5d99f85ab2590403a2129262a8d1dc1d6b5`
  - `xcheck_p1_cc20.c`: `2b89cd5c18afc803b1a1116952f214fa1a69180badf665b5b98eeea68a6ab177`
  - `xcheck_h5_cc20.c`: `4a541db4cea0ba317ade9c287639c9b8f063b6d13f3fecfcd5083d8c1c7c139d`
  - `xcheck_holdout8192_cc20.c`: `2ebbbe67807915589e664817304bb771b75943d7d5c9df8adf5f9eef97c11f6b`
  - `p1_cc20.log`: `14ffb31e2c1bcf0ec19d5b1b55f7f6366fed4f196af5308a8eeb4b809c363280`
  - `h5_cc20.log`: `1fe31f88ee48a1addae07a6db41aadbbd8143ce05efb939394a72bc2ae3c940b`
  - `ho_cc20.log`: `8c47d993fe0bd70f2e90a5c44830603da7b330f668518d8e01fddfa697e86377`
  - `holdout8192_cc20.csv`: `0d9329ab7cfa30dfd1e5187ada678f427e702900f75f6a26d369f70d63fdae71`

| Panel / Metric | `SplitMix64` (Claimed Sec.Sec.8-10) | `ChaCha20-CTR` (OS Seed, 0 Overlap) | Diff / Welch `z` |
|---|---:|---:|---:|
| `P1` `w15/out` (`N=8,388,608`) | `1591.2105` (`sd=3145.35`) | `1590.0709` (`sd=3137.06`) | `z = -0.743` |
| `P1` `pass/out` (`N=8,388,608`) | `1106.8930` | `1106.1140` | `-0.07%` |
| `P1` `eq14/out` (`N=8,388,608`) | `4.001550` (`99% CI [3.9783, 4.0248]`) | `3.999917` (`99% CI [3.9769, 4.0229]`) | `z = -0.129` |
| `P1` `eq14 br` (`N=8,388,608`) | `[1.0009, 0.9983, 0.9985, 1.0038]` | `[1.0057, 0.9949, 0.9998, 0.9995]` | uniform `~1.00` |
| `P1` `lo7/out` (`N=8,388,608`) | `0.249653` (`99% CI [0.2476, 0.2517]`) | `0.250006` (`99% CI [0.2479, 0.2521]`) | `z = +0.307` |
| `H5` `W9` `E_SB[M]` / `kept(64)` | `8.023` / `0.99496` (`n=512`) | `8.266` / `0.99427` (`n=128`) | consistent |
| `H5` `W8` `E_SB[M]` / `kept(64)` | `9.596` / `0.99510` (`n=512`) | `10.328` / `0.99328` (`n=128`) | consistent |
| `H5` `W7` `E_SB[M]` / `kept(128)` | `8,659.305` / `0.80468` (`n=256`) | `7,126.141` / `0.82348` (`n=64`) | consistent |
| `H5` combined `pt(64,64,128)` | `0.79670` (charged `rho_w=0.635`) | `0.81325` (charged `rho_w=0.635`) | `+0.01655` |
| Holdout `0xffdfd000` `q_pt` (`2048`) | `2^-123.51468` (`nz=35, clip=4`) | `2^-123.47991` (`nz=33, clip=4`) | `+0.03477 b, z=+1.522` |
| Holdout `0xffe05000` `q_pt` (`2048`) | `2^-123.52284` (`nz=34, clip=3`) | `2^-123.50583` (`nz=36, clip=2`) | `+0.01701 b, z=+0.746` |
| Holdout `0xffe03000` `q_pt` (`2048`) | `2^-123.51430` (`nz=41, clip=8`) | `2^-123.51024` (`nz=38, clip=2`) | `+0.00405 b, z=+0.177` |
| Holdout `0xffdfb000` `q_pt` (`2048`) | `2^-123.50757` (`nz=44, clip=5`) | `2^-123.51122` (`nz=38, clip=5`) | `-0.00365 b, z=-0.156` |
| Holdout pooled `q_pt` (`8192`) | `2^-123.51484` (`var=1.133883e-75`, `cv=0.5116`) | `2^-123.50175` (`var=1.140627e-75`, `cv=0.5085`) | `+0.01309 b, z=+1.139, F=v_SM/v_CC=0.9941` |
| Holdout `min_cBonf99` (`C=2^-122`) | `2^-123.61649` (`p_s18=0.396000`) | `2^-123.60772` (`p_s18=0.397794`) | `+0.00877 b` |
| Holdout `min_cEB99` (`C=2^-122`) | `2^-123.60274` (`p_s18=0.398966`) | `2^-123.59370` (`p_s18=0.400720`) | `+0.00904 b` |
| Holdout `pool_cEB99` (`C=2^-122`) | `2^-123.54881` (`p_s18=0.410262`) | `2^-123.53531` (`p_s18=0.413154`) | `+0.01350 b` |

Every single metric agrees within normal sampling error (`|z| <= 1.522`; exact pooled variance ratio `F = v_SM/v_CC = 1.133883e-75 / 1.140627e-75 = 0.9941`, raw SD ratio `0.9970`, CV ratio `cv_CC/cv_SM = 0.5085/0.5116 = 0.9939` and `(cv_CC/cv_SM)^2 = 0.9879`; `f26_0/f26_1` in `[0.1249, 0.1253]` vs exact `0.1250`), and the claimed `SplitMix64` holdout estimators retained in `H6`/`H8` are strictly **more conservative** than the fresh OS-seeded `ChaCha20-CTR` run (`+0.001794` on `p_cbonf_s18` at `eq14=3.6854`, `cv_q=0.5250`).

### 11.4 Live `SplitMix64` Sanity Gate & Honest Scoping Limitations (`H11`)
- `verify_r41_stats_bounds.py` now executes `prng_ok(dig)` per trial on two disjoint seed slices (`dig[:8]`, `dig[8:16]`), drawing 64 `uint32` words each and gating `|z| < 6.0` on bit balance (`|pb-1024|<136`), LSB balance (`8<lb<56`), lag-1 autocorrelation (`|lg-1008|<135`), and cross-stream agreement (`|xr-1024|<136`), failing closed (`all_ok=0, pairs=0`). Across `5 x 256` independent seeds: `0%` FP. Direct `prng_ok(dig)` hostile constant mutants on `r7e-chk-0..63`: `gamma->0`, `m1->0`, `m2->0`, and `shift31->0` are ALL killed directly (`prng_ok=0/64, all_ok=0/64, pairs=0/64`). Both `m1->even` (`0xBF58476D1CE4E5B8`) and `m2->even` (`0x94D049BB133111EA`) **survive** (`prng_ok=64/64, all_ok=64/64, pairs=64/64` on `r7e-chk-0..63`; `prng_ok=256/256` on `r7e-chk-0..255`), because the final step `return (z ^ (z >> 31)) & M` folds `z[31]` into output bit 0, leaving LSB balance unchanged. (R7e previously mis-attributed an accidental `h26` lower-band miss on `r7e-mut-0..63` for `m2->even` to `prng_ok`; corrected here. An exact SplitMix64 reference KAT is omitted to stay within the `65,536 B` `experiments/` cap.)
- **Explicit limitations:** Reported CIs, bootstrap intervals, and Maurer-Pontil LCBs are **model-conditional diagnostic intervals under the reproducible PRNG sampling model**, NOT claims of hardware true-randomness, and finite PRNG cross-checks do **NOT** constitute a proof of cryptographic pseudorandomness or full-scale `2^114` independence.

### 11.5 Verbatim `chacha20_prng.h` (3,376 B, 91 lines, SHA-256 `9bd76a7baf21923fb755106302f2b5d99f85ab2590403a2129262a8d1dc1d6b5`)
```c
/* Self-contained RFC 8439 ChaCha20-CTR CSPRNG for independent PRNG cross-checks.
 * Key = 256-bit OS entropy read from /dev/urandom and recorded verbatim.
 * Nonce (96-bit) = (panel_id, stream_hi, stream_lo), disjoint across all panels & streams.
 * Startup KAT verifies RFC 8439 Section 2.3.2 block 1 keystream words 0, 1, 15. */
#ifndef CHACHA20_PRNG_H
#define CHACHA20_PRNG_H
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static inline uint32_t cc_rotl(uint32_t x, int n){ return (x << n) | (x >> (32 - n)); }
#define CC_QR(a,b,c,d) do { \
    a += b; d ^= a; d = cc_rotl(d, 16); \
    c += d; b ^= c; b = cc_rotl(b, 12); \
    a += b; d ^= a; d = cc_rotl(d, 8);  \
    c += d; b ^= c; b = cc_rotl(b, 7);  \
} while (0)

typedef struct {
    uint32_t st[16];
    uint32_t buf[16];
    int pos;
} cc20_t;

static void cc20_block(const uint32_t st[16], uint32_t out[16]) {
    uint32_t x0=st[0],x1=st[1],x2=st[2],x3=st[3],x4=st[4],x5=st[5],x6=st[6],x7=st[7];
    uint32_t x8=st[8],x9=st[9],x10=st[10],x11=st[11],x12=st[12],x13=st[13],x14=st[14],x15=st[15];
    for (int i = 0; i < 10; i++) {
        CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
        CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    }
    out[0]=x0+st[0]; out[1]=x1+st[1]; out[2]=x2+st[2]; out[3]=x3+st[3];
    out[4]=x4+st[4]; out[5]=x5+st[5]; out[6]=x6+st[6]; out[7]=x7+st[7];
    out[8]=x8+st[8]; out[9]=x9+st[9]; out[10]=x10+st[10]; out[11]=x11+st[11];
    out[12]=x12+st[12]; out[13]=x13+st[13]; out[14]=x14+st[14]; out[15]=x15+st[15];
}

static inline void cc20_kat_or_die(void) {
    uint32_t key[8];
    for (int i = 0; i < 8; i++)
        key[i] = (uint32_t)(4*i) | ((uint32_t)(4*i+1)<<8) | ((uint32_t)(4*i+2)<<16) | ((uint32_t)(4*i+3)<<24);
    uint32_t st[16] = {
        0x61707865u, 0x3320646eu, 0x79622d32u, 0x6b206574u,
        key[0], key[1], key[2], key[3], key[4], key[5], key[6], key[7],
        1u, 0x09000000u, 0x4a000000u, 0x00000000u
    };
    uint32_t out[16];
    cc20_block(st, out);
    /* RFC 8439 Sec 2.3.2: 10 f1 e7 e4 d1 3b 59 15 ... a2 50 3c 4e */
    if (out[0] != 0xe4e7f110u || out[1] != 0x15593bd1u || out[15] != 0x4e3c50a2u) {
        fprintf(stderr, "FATAL ChaCha20 RFC 8439 KAT mismatch: %08x %08x %08x\n", out[0], out[1], out[15]);
        exit(9);
    }
}

static void cc20_init_hex(cc20_t *c, const char *hex64, uint32_t panel, uint32_t s_hi, uint32_t s_lo) {
    c->st[0] = 0x61707865u; c->st[1] = 0x3320646eu; c->st[2] = 0x79622d32u; c->st[3] = 0x6b206574u;
    for (int i = 0; i < 8; i++) {
        uint32_t v = 0;
        for (int b = 0; b < 4; b++) {
            unsigned int byte = 0;
            if (sscanf(hex64 + 2 * (4 * i + b), "%02x", &byte) != 1) {
                fprintf(stderr, "FATAL bad seed hex\n"); exit(9);
            }
            v |= (uint32_t)byte << (8 * b);
        }
        c->st[4 + i] = v;
    }
    c->st[12] = 0u;
    c->st[13] = panel;
    c->st[14] = s_hi;
    c->st[15] = s_lo;
    c->pos = 16;
}

static inline uint32_t cc20_u32(cc20_t *c) {
    if (c->pos >= 16) {
        cc20_block(c->st, c->buf);
        c->st[12]++;
        c->pos = 0;
    }
    return c->buf[c->pos++];
}

static inline uint64_t cc20_u64(cc20_t *c) {
    uint64_t lo = cc20_u32(c);
    uint64_t hi = cc20_u32(c);
    return lo | (hi << 32);
}

#endif
```

### 11.6 Verbatim `xcheck_p1_cc20.c` (13,725 B, 226 lines, SHA-256 `2b89cd5c18afc803b1a1116952f214fa1a69180badf665b5b98eeea68a6ab177`)
```c
/* Independent ChaCha20-CTR cross-check of calib_r41_sf_p1_r7d.c
 * Strictly disjoint 96-bit ChaCha20 nonces (panel=2, tid, 0) keyed from OS entropy. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <string.h>
#include "chacha20_prng.h"

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t rr(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return rr(x,2)^rr(x,13)^rr(x,22);}
static inline uint32_t S1(uint32_t x){return rr(x,6)^rr(x,11)^rr(x,25);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static void step_bwd_s(uint32_t a1,uint32_t a0,uint32_t b0,uint32_t c0,
                       uint32_t e1,uint32_t e0,uint32_t f0,uint32_t g0,
                       uint32_t w,uint32_t k,uint32_t *d0,uint32_t *h0){
    uint32_t t1=a1-(S0(a0)+maj32(a0,b0,c0));
    *d0=e1-t1; *h0=t1-S1(e0)-ch32(e0,f0,g0)-k-w;
}
#define DW17_C 0x80000000u
#define DW16_C 0xeeffe000u
#define DW15_C 0x09fe0000u
#define DW13_C 0x20c810a2u
static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};
static const uint32_t F13_REPS[8] = {
    0x8f387c78u,0x8f3a7479u,0xcfb87e7cu,0xcfba767du,
    0x0f3a7870u,0x0f387071u,0x4fba7a74u,0x4fb87275u
};
typedef struct {
    uint32_t C15,C15p,T1_11,T1_11p,C14,C14p,K10,K10p,DC[4];
    uint32_t E14,E14p,E13,E13p,A12,A12p,A11,A11p,A10,A10p,A9,A9p;
    uint32_t T1_13,T1_13p,T1_12,T1_12p,C13_b,C13p_b;
    uint32_t CH14_0,CH14p_0,NE14,NE14p,NE13,NE13p,MJ10_0,MJ10_X,MJ10p_0,MJ10p_X;
    uint64_t n_w15, n_pass, n_eq14[4], n_lo7_a, n_lo7_b;
    uint64_t cur_eq, cur_lo7, cur_w15;
    double eq_sum, eq_sq, lo7_sum, lo7_sq, w15_sum, w15_sq;
    uint64_t max_eq, max_lo7;
} ctx_t;

static void check_eq14(ctx_t *p, uint32_t w15, uint32_t w14, uint32_t br) {
    p->n_eq14[br]++; p->cur_eq++;
    uint32_t d14 = DW14_4[br];
    uint32_t e12 = p->C15 - w15, e12p = p->C15p - (w15 + DW15_C);
    uint32_t e11 = p->C14 - ch32(p->E14,p->E13,e12) - w14;
    uint32_t e11p = p->C14p - ch32(p->E14p,p->E13p,e12p) - (w14 + d14);
    uint32_t c13 = p->C13_b - ch32(p->E13,e12,e11);
    uint32_t c13p = p->C13p_b - ch32(p->E13p,e12p,e11p);
    uint32_t a8 = e12 - p->T1_11, a8p = e12p - p->T1_11p;
    uint32_t t1_10 = p->A11 - (S0(p->A10) + maj32(p->A10,p->A9,a8));
    uint32_t t1_10p = p->A11p - (S0(p->A10p) + maj32(p->A10p,p->A9p,a8p));
    uint32_t a7 = e11 - t1_10, a7p = e11p - t1_10p;
    uint32_t t2_9 = S0(p->A9) + maj32(p->A9,a8,a7), t2_9p = S0(p->A9p) + maj32(p->A9p,a8p,a7p);
    uint32_t ka6 = p->A10 - t2_9, ka6p = p->A10p - t2_9p;
    uint32_t dC12_ref = (p->T1_12p - S1(e12p)) - (p->T1_12 - S1(e12)) - 0xffdfd000u;
    uint32_t dK8 = (S0(a8p) - p->A9p) - (S0(a8) - p->A9);
    uint32_t dck = dC12_ref + dK8;
    for (int c=0;c<8;c++) {
        uint32_t rep = F13_REPS[c];
        uint32_t e10=c13-rep, e10p=c13p-(rep+DW13_C), a6=e10-ka6, a6p=e10p-ka6p;
        if (((dck - (ch32(e12p,e11p,e10p)-ch32(e12,e11,e10)) + (maj32(a8p,a7p,a6p)-maj32(a8,a7,a6))) & 127u) == 0u) {
            if (c<4) p->n_lo7_a++; else p->n_lo7_b++;
            p->cur_lo7++;
        }
    }
}
static void dfs_lvl(ctx_t *p, int B, uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, int ceq) {
    if (B == 32) {
        uint32_t b0 = ((w14>>24u)&1u)^1u, b1 = ((w14>>20u)&1u)^1u;
        check_eq14(p, w15, w14, (b0<<1u)|b1); return;
    }
    uint32_t b15_lo=0, b15_hi=1, b14_lo=0, b14_hi=1;
    uint32_t b1_br=(B>20)?(((w14>>20u)&1u)^1u):0u, b0_br=(B>24)?(((w14>>24u)&1u)^1u):0u;
    switch (B) {
        case 4:  b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 14: b15_lo=b15_hi=((w15>>10)&1)^1; break;
        case 16: b15_lo=b15_hi=((w15>>12)&1)^1; break;
        case 17: b15_lo=b15_hi=1; break;
        case 19: b15_lo=b15_hi=(w15>>10)&1; break;
        case 21: b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 23: b15_lo=b15_hi=((w15>>6)&1)^b1_br; break;
        case 25: b15_lo=b15_hi=0; break;
        case 26: b15_lo=b15_hi=((w15>>16)^(w15>>23)^(w15>>24))&1; break;
        case 27: b15_lo=b15_hi=0; break;
        case 28: b15_lo=b15_hi=((w15>>13)&1)^1; break;
        case 29: b15_lo=b15_hi=(w15>>8)&1; break;
        case 31: b15_lo=b15_hi=((w15>>10)&1)^b0_br; break;
    }
    switch (B) {
        case 4: case 5: case 8: case 11: case 14: case 26: b14_lo=b14_hi=0; break;
        case 7: case 9: case 15: case 18: case 19: case 22: case 30: b14_lo=b14_hi=1; break;
        case 23: b14_lo=b14_hi=((w14>>12)&1)^1; break;
        case 25: b14_lo=b14_hi=(w14>>10)&1; break;
        case 29: b14_lo=b14_hi=((w14>>10)&1)^1; break;
        case 31: b14_lo=b14_hi=((w14>>10)^(w14>>27)^1)&1; break;
    }
    uint32_t br_idx=(b0_br<<1u)|b1_br;
    uint32_t dcb=(p->DC[br_idx]>>B)&1u, dw14b=(DW14_4[br_idx]>>B)&1u, dw15b=(DW15_C>>B)&1u;
    uint32_t c15b=(p->C15>>B)&1,c15pb=(p->C15p>>B)&1,t11b=(p->T1_11>>B)&1,t11pb=(p->T1_11p>>B)&1;
    uint32_t c14b=(p->C14>>B)&1,c14pb=(p->C14p>>B)&1,k10b=(p->K10>>B)&1,k10pb=(p->K10p>>B)&1;
    uint32_t ch14_0=(p->CH14_0>>B)&1,ch14p0=(p->CH14p_0>>B)&1,ne14b=(p->NE14>>B)&1,ne14pb=(p->NE14p>>B)&1;
    uint32_t e13b=(p->E13>>B)&1,e13pb=(p->E13p>>B)&1,ne13b=(p->NE13>>B)&1,ne13pb=(p->NE13p>>B)&1;
    uint32_t mj10_0=(p->MJ10_0>>B)&1,mj10_x=(p->MJ10_X>>B)&1,mj10p0=(p->MJ10p_0>>B)&1,mj10px=(p->MJ10p_X>>B)&1;
    uint32_t a9b=(p->A9>>B)&1,a9pb=(p->A9p>>B)&1;
    for (uint32_t b15=b15_lo;b15<=b15_hi;b15++) {
        p->n_w15++; p->cur_w15++;
        uint32_t w15pb=(b15+dw15b+cw15p)&1, ncw15p=(b15+dw15b+cw15p)>>1;
        int e12v=(int)c15b-(int)b15-(int)ce12; uint32_t e12b=e12v&1, nce12=e12v<0;
        int e12pv=(int)c15pb-(int)w15pb-(int)ce12p; uint32_t e12pb=e12pv&1, nce12p=e12pv<0;
        int a8v=(int)e12b-(int)t11b-(int)ca8; uint32_t a8b=a8v&1, nca8=a8v<0;
        int a8pv=(int)e12pb-(int)t11pb-(int)ca8p; uint32_t a8pb=a8pv&1, nca8p=a8pv<0;
        uint32_t ch14=ch14_0^(ne14b&e12b), ch14p=ch14p0^(ne14pb&e12pb);
        uint32_t mj10=mj10_0^(mj10_x&a8b), mj10p=mj10p0^(mj10px&a8pb);
        for (uint32_t b14=b14_lo;b14<=b14_hi;b14++) {
            uint32_t w14pb=(b14+dw14b+cw14p)&1, ncw14p=(b14+dw14b+cw14p)>>1;
            int e11v=(int)c14b-(int)ch14-(int)b14-(int)be11; uint32_t e11b=e11v&1, nbe11=(uint32_t)((-e11v+1)>>1);
            int e11pv=(int)c14pb-(int)ch14p-(int)w14pb-(int)be11p; uint32_t e11pb=e11pv&1, nbe11p=(uint32_t)((-e11pv+1)>>1);
            int a7v=(int)e11b+(int)k10b+(int)mj10+(int)ca7; uint32_t a7b=a7v&1, nca7=a7v>>1;
            int a7pv=(int)e11pb+(int)k10pb+(int)mj10p+(int)ca7p; uint32_t a7pb=a7pv&1, nca7p=a7pv>>1;
            uint32_t ch13=(e13b&e12b)^(ne13b&e11b), ch13p=(e13pb&e12pb)^(ne13pb&e11pb);
            uint32_t mj9=(a9b&a8b)^((a9b^a8b)&a7b), mj9p=(a9pb&a8pb)^((a9pb^a8pb)&a7pb);
            int s=(int)dcb+(int)ch13-(int)ch13p+(int)mj9p-(int)mj9+ceq;
            if (s&1) continue;
            p->n_pass++;
            dfs_lvl(p,B+1,w15|(b15<<B),w14|(b14<<B),nce12,ncw15p,nce12p,nca8,nca8p,nbe11,ncw14p,nbe11p,nca7,nca7p,s>>1);
        }
    }
}
typedef struct { int tid, nout; const char *seed_hex; ctx_t acc; } job_t;
static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t RCA=0x0b4d133cu,RCE=0x8aa5001au,RW17=0x9f925b84u,RW16=0xfd0c39adu;
    const uint32_t CXA=0xa2140240u,MA19=0x22140240u,A1_19=0x02000040u,A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u,E1_20=0x00000200u,E2_20=0x00082000u,ME19=0x20040200u,DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u,C0V=0x50081084u,C2M=0x50a11494u,C2V=0x40001084u,C4V=0x40000200u;
    cc20_t rng; cc20_init_hex(&rng, j->seed_hex, 2u, (uint32_t)j->tid, 0u);
    ctx_t p; memset(&p, 0, sizeof(p));
    for (int i = 0; i < j->nout; i++) {
        uint32_t u[6]; for(int q=0;q<6;q++) u[q]=cc20_u32(&rng);
        uint32_t A16=(u[0]&~(CXA|C0M))|(CXA|C0V);
        uint32_t db=u[1]&~MA19, AL15=db|A1_19, AR15=db|A2_19;
        uint32_t gb=u[2]&~(ME20|C2M), EL16=gb|(E1_20|C2V), ER16=gb|(E2_20|C2V);
        uint32_t hb=u[3]&~ME19, EL15=hb|ME19, ER15=hb;
        uint32_t ER14=u[4]|C4V, EL14=ER14+DE18, AL14=u[5], AR14=AL14^DW17_C;
        uint32_t A18=RCA+RW17, E18=RCE+RW17;
        uint32_t d17,h17,d17p,h17p,d16,h16,d16p,h16p;
        step_bwd_s(A18,A16,AL15,AL14,E18,EL16,EL15,EL14,RW17,K[17],&d17,&h17);
        step_bwd_s(A18,A16,AR15,AR14,E18,ER16,ER15,ER14,RW17^DW17_C,K[17],&d17p,&h17p);
        step_bwd_s(A16,AL15,AL14,d17,EL16,EL15,EL14,h17,RW16,K[16],&d16,&h16);
        step_bwd_s(A16,AR15,AR14,d17p,ER16,ER15,ER14,h17p,RW16+DW16_C,K[16],&d16p,&h16p);
        uint32_t A16s=AL15,A15=AL14,A14=d17,A13=d16,E16s=EL15,E15=EL14,E14=h17,E13=h16;
        uint32_t A16p=AR15,A15p=AR14,A14p=d17p,A13p=d16p,E16p=ER15,E15p=ER14,E14p=h17p,E13p=h16p;
        p.E14=E14; p.E13=E13; p.E14p=E14p; p.E13p=E13p;
        uint32_t T1_15=A16s-(S0(A15)+maj32(A15,A14,A13)), T1_15p=A16p-(S0(A15p)+maj32(A15p,A14p,A13p));
        uint32_t A12=E16s-T1_15, A12p=E16p-T1_15p; p.A12=A12; p.A12p=A12p;
        p.C15=T1_15-S1(E15)-ch32(E15,E14,E13)-K[15]; p.C15p=T1_15p-S1(E15p)-ch32(E15p,E14p,E13p)-K[15];
        uint32_t T1_14=A15-(S0(A14)+maj32(A14,A13,A12)), T1_14p=A15p-(S0(A14p)+maj32(A14p,A13p,A12p));
        uint32_t A11=E15-T1_14, A11p=E15p-T1_14p; p.A11=A11; p.A11p=A11p;
        p.C14=T1_14-S1(E14)-K[14]; p.C14p=T1_14p-S1(E14p)-K[14];
        uint32_t T1_13=A14-(S0(A13)+maj32(A13,A12,A11)), T1_13p=A14p-(S0(A13p)+maj32(A13p,A12p,A11p));
        uint32_t A10=E14-T1_13, A10p=E14p-T1_13p; p.T1_13=T1_13; p.T1_13p=T1_13p;
        p.C13_b=T1_13-S1(E13)-K[13]; p.C13p_b=T1_13p-S1(E13p)-K[13];
        uint32_t dC13=(T1_13p-S1(E13p))-(T1_13-S1(E13))-DW13_C;
        uint32_t T1_12=A13-(S0(A12)+maj32(A12,A11,A10)), T1_12p=A13p-(S0(A12p)+maj32(A12p,A11p,A10p));
        uint32_t A9=E13-T1_12, A9p=E13p-T1_12p; p.T1_12=T1_12; p.T1_12p=T1_12p;
        p.T1_11=A12-(S0(A11)+maj32(A11,A10,A9)); p.T1_11p=A12p-(S0(A11p)+maj32(A11p,A10p,A9p));
        p.K10=S0(A10)-A11; p.K10p=S0(A10p)-A11p;
        uint32_t base_dc=dC13+((S0(A9p)-A10p)-(S0(A9)-A10));
        for (int br=0;br<4;br++) p.DC[br]=base_dc-DW5_4[br];
        p.A10=A10; p.A10p=A10p; p.A9=A9; p.A9p=A9p;
        p.CH14_0=E14&E13; p.CH14p_0=E14p&E13p;
        p.NE14=~E14; p.NE14p=~E14p; p.NE13=~E13; p.NE13p=~E13p;
        p.MJ10_0=A10&A9; p.MJ10_X=A10^A9; p.MJ10p_0=A10p&A9p; p.MJ10p_X=A10p^A9p;
        p.cur_eq=0; p.cur_lo7=0; p.cur_w15=0;
        dfs_lvl(&p,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
        p.eq_sum += (double)p.cur_eq; p.eq_sq += (double)p.cur_eq*(double)p.cur_eq;
        p.lo7_sum += (double)p.cur_lo7; p.lo7_sq += (double)p.cur_lo7*(double)p.cur_lo7;
        p.w15_sum += (double)p.cur_w15; p.w15_sq += (double)p.cur_w15*(double)p.cur_w15;
        if (p.cur_eq > p.max_eq) p.max_eq = p.cur_eq;
        if (p.cur_lo7 > p.max_lo7) p.max_lo7 = p.cur_lo7;
    }
    j->acc = p; return NULL;
}
#define NT 64
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed> [NOUT]\n", argv[0]); return 2; }
    cc20_kat_or_die();
    const int NOUT = (argc > 2) ? atoi(argv[2]) : (1 << 23);
    pthread_t th[NT]; job_t jb[NT];
    for (int t=0;t<NT;t++){jb[t].tid=t; jb[t].nout=NOUT/NT; jb[t].seed_hex=argv[1]; pthread_create(&th[t],NULL,wrk,&jb[t]);}
    ctx_t s; memset(&s,0,sizeof(s));
    for (int t=0;t<NT;t++){
        pthread_join(th[t],NULL);
        s.n_w15+=jb[t].acc.n_w15; s.n_pass+=jb[t].acc.n_pass;
        s.n_lo7_a+=jb[t].acc.n_lo7_a; s.n_lo7_b+=jb[t].acc.n_lo7_b;
        s.eq_sum+=jb[t].acc.eq_sum; s.eq_sq+=jb[t].acc.eq_sq;
        s.lo7_sum+=jb[t].acc.lo7_sum; s.lo7_sq+=jb[t].acc.lo7_sq;
        s.w15_sum+=jb[t].acc.w15_sum; s.w15_sq+=jb[t].acc.w15_sq;
        if (jb[t].acc.max_eq>s.max_eq) s.max_eq=jb[t].acc.max_eq;
        if (jb[t].acc.max_lo7>s.max_lo7) s.max_lo7=jb[t].acc.max_lo7;
        for(int k=0;k<4;k++) s.n_eq14[k]+=jb[t].acc.n_eq14[k];
    }
    double N=(double)NOUT;
    double eq_m=s.eq_sum/N, eq_v=(s.eq_sq/N-eq_m*eq_m), eq_se=sqrt(eq_v/N);
    double l7_m=s.lo7_sum/N, l7_v=(s.lo7_sq/N-l7_m*l7_m), l7_se=sqrt(l7_v/N);
    double w_m=s.w15_sum/N, w_v=(s.w15_sq/N-w_m*w_m), w_se=sqrt(w_v/N);
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=2 N=%d\n", argv[1], NOUT);
    printf("  w15/out  = %.4f  sd=%.2f  se=%.4f  99%%CI=[%.4f, %.4f]\n", w_m, sqrt(w_v), w_se, w_m-2.5758*w_se, w_m+2.5758*w_se);
    printf("  pass/out = %.4f\n", s.n_pass/N);
    printf("  eq14/out = %.6f  sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", eq_m, sqrt(eq_v), eq_se, eq_m-2.5758*eq_se, eq_m+2.5758*eq_se, (unsigned long long)s.max_eq);
    printf("  eq14 br  = [%.4f, %.4f, %.4f, %.4f]\n", s.n_eq14[0]/N, s.n_eq14[1]/N, s.n_eq14[2]/N, s.n_eq14[3]/N);
    printf("  lo7/out  = %.6f  (A=%.6f B=%.6f) sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", l7_m, s.n_lo7_a/N, s.n_lo7_b/N, sqrt(l7_v), l7_se, l7_m-2.5758*l7_se, l7_m+2.5758*l7_se, (unsigned long long)s.max_lo7);
    return 0;
}
```

### 11.7 Verbatim `xcheck_h5_cc20.c` (6,162 B, 136 lines, SHA-256 `4a541db4cea0ba317ade9c287639c9b8f063b6d13f3fecfcd5083d8c1c7c139d`)
```c
/* Independent ChaCha20-CTR cross-check of calib_h5_large.c (full-2^32 W9/W8/W7)
 * Strictly disjoint 96-bit ChaCha20 nonces (panel=3, tid, 0) keyed from OS entropy.
 * Runs 128 W9, 128 W8, 64 W7 full-2^32 size-biased sweeps across 64 threads. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include "chacha20_prng.h"

static inline uint32_t ror32(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t s0(uint32_t x){ return ror32(x,7)^ror32(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return ror32(x,17)^ror32(x,19)^(x>>10); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g){ return g^(e&(f^g)); }

static uint32_t s0_inv_tab[32];
static void init_s0_inv(void){
    uint32_t A[32], B[32];
    for (int i = 0; i < 32; i++) { A[i] = s0(1u << i); B[i] = 1u << i; }
    for (int col = 0; col < 32; col++) {
        int piv = -1;
        for (int r = col; r < 32; r++) if ((A[r] >> col) & 1u) { piv = r; break; }
        uint32_t t = A[col]; A[col] = A[piv]; A[piv] = t;
        t = B[col]; B[col] = B[piv]; B[piv] = t;
        for (int r = 0; r < 32; r++) if (r != col && ((A[r] >> col) & 1u)) { A[r] ^= A[col]; B[r] ^= B[col]; }
    }
    for (int col = 0; col < 32; col++) s0_inv_tab[col] = B[col];
}
static inline uint32_t s0_inv(uint32_t y){
    uint32_t x = 0;
    while (y) { int b = __builtin_ctz(y); x ^= s0_inv_tab[b]; y &= y - 1u; }
    return x;
}

static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};

#define NT 64
#define NW9 2  /* 128 W9, 128 W8 */
#define NW7 1  /* 64 W7 */
static const char *g_seed_hex;

typedef struct { int tid; uint32_t w9_m[NW9], w8_m[NW9], w7_m[NW7]; } job_t;

static void *wrk(void *arg){
    job_t *j = (job_t*)arg;
    cc20_t rng; cc20_init_hex(&rng, g_seed_hex, 3u, (uint32_t)j->tid, 0u);
    const uint32_t DW16 = 0xeeffe000u, NEG_DW15 = 0xf6020000u;
    for (int t = 0; t < NW9; t++) {
        int br = (j->tid * NW9 + t) & 3;
        uint32_t dw14 = DW14_4[br], d5 = DW5_4[br];
        uint32_t w14 = cc20_u32(&rng);
        uint32_t d9 = DW16 - (s1(w14 + dw14) - s1(w14));
        uint32_t e8 = cc20_u32(&rng), e8p = cc20_u32(&rng), e7 = cc20_u32(&rng), e7p = cc20_u32(&rng);
        uint32_t c9 = cc20_u32(&rng), w9_0 = cc20_u32(&rng);
        uint32_t e6_0 = c9 - w9_0, e6p_0 = e6_0 + d5;
        uint32_t dw8_0 = 0x80000000u - (s0(w9_0 + d9) - s0(w9_0));
        uint32_t dC8_b = (ch32(e8p, e7p, e6p_0) - ch32(e8, e7, e6_0)) + dw8_0;
        uint32_t m9 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w9 = (uint32_t)w;
            uint32_t e6 = c9 - w9, e6p = e6 + d5;
            uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
            if ((uint32_t)(dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8) == 0u) m9++;
        }
        j->w9_m[t] = m9;
        uint32_t c8 = cc20_u32(&rng), w8_0 = cc20_u32(&rng);
        uint32_t e5_0 = c8 - w8_0;
        uint32_t dw7_0 = (0u - DW16) - (s0(w8_0 + dw8_0) - s0(w8_0));
        uint32_t dC7_b = (ch32(e7p, e6p_0, e5_0) - ch32(e7, e6_0, e5_0)) + dw7_0;
        uint32_t m8 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w8 = (uint32_t)w;
            uint32_t e5 = c8 - w8;
            uint32_t dw7 = (0u - DW16) - (s0(w8 + dw8_0) - s0(w8));
            if ((uint32_t)(dC7_b - (ch32(e7p, e6p_0, e5) - ch32(e7, e6_0, e5)) - dw7) == 0u) m8++;
        }
        j->w8_m[t] = m8;
    }
    for (int t = 0; t < NW7; t++) {
        int br = (j->tid * NW7 + t) & 3;
        uint32_t d5 = DW5_4[br];
        uint32_t w7_0 = cc20_u32(&rng);
        uint32_t w7p_0 = s0_inv(s0(w7_0) + NEG_DW15);
        uint32_t dw7 = w7p_0 - w7_0;
        uint32_t e6 = cc20_u32(&rng), e6p = e6 + d5, e5 = cc20_u32(&rng), c7 = cc20_u32(&rng);
        uint32_t e4_0 = c7 - w7_0;
        uint32_t tgt = ch32(e6p, e5, e4_0) - ch32(e6, e5, e4_0);
        uint32_t both_n = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w7 = (uint32_t)w;
            if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == NEG_DW15) {
                uint32_t e4 = c7 - w7;
                if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt) both_n++;
            }
        }
        j->w7_m[t] = both_n;
    }
    return NULL;
}

static void summarize(const char *name, const uint32_t *a, int n, uint32_t cap_old, uint32_t cap_new) {
    double sum = 0.0, s_inv = 0.0, s_old = 0.0, s_new = 0.0; uint32_t mx = 0;
    for (int i = 0; i < n; i++) {
        double m = (double)a[i];
        sum += m; s_inv += 1.0 / m;
        s_old += (m < cap_old ? m : cap_old) / m;
        s_new += (m < cap_new ? m : cap_new) / m;
        if (a[i] > mx) mx = a[i];
    }
    printf("  %s (n=%d): E_SB[M]=%.3f max=%u E[1/M]=%.5f kept(%u)=%.5f kept(%u)=%.5f\n",
           name, n, sum/n, mx, s_inv/n, cap_old, s_old/n, cap_new, s_new/n);
}

int main(int argc, char **argv){
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed>\n", argv[0]); return 2; }
    cc20_kat_or_die();
    g_seed_hex = argv[1];
    init_s0_inv();
    pthread_t th[NT]; job_t jb[NT] = {0};
    for (int i=0;i<NT;i++) { jb[i].tid=i; pthread_create(&th[i], NULL, wrk, &jb[i]); }
    for (int i=0;i<NT;i++) pthread_join(th[i], NULL);
    uint32_t w9[NT*NW9], w8[NT*NW9], w7[NT*NW7];
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) { w9[i*NW9+t]=jb[i].w9_m[t]; w8[i*NW9+t]=jb[i].w8_m[t]; }
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) { w7[i*NW7+t]=jb[i].w7_m[t]; }
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=3\n", g_seed_hex);
    summarize("W9", w9, NT*NW9, 8, 64);
    summarize("W8", w8, NT*NW9, 8, 64);
    summarize("W7", w7, NT*NW7, 4, 128);
    double k9=0, k8=0, k7=0;
    for (int i=0;i<NT*NW9;i++) { k9 += (w9[i]<64?w9[i]:64)/(double)w9[i]; k8 += (w8[i]<64?w8[i]:64)/(double)w8[i]; }
    for (int i=0;i<NT*NW7;i++) { k7 += (w7[i]<128?w7[i]:128)/(double)w7[i]; }
    k9 /= (NT*NW9); k8 /= (NT*NW9); k7 /= (NT*NW7);
    printf("  combined pt(64,64,128) = %.5f\n", k9*k8*k7);
    return 0;
}
```

### 11.8 Verbatim `xcheck_holdout8192_cc20.c` (12,829 B, 224 lines, SHA-256 `2ebbbe67807915589e664817304bb771b75943d7d5c9df8adf5f9eef97c11f6b`)
```c
/* Independent ChaCha20-CTR cross-check of calib_r41_sf_holdout8192_r7b.c
 * Same 8,192 cores (2,048/DW12), same N17/N18_21/N21_26, same C_CLIP=2^-122,
 * strictly disjoint 96-bit ChaCha20 nonces (panel=1, di, ci) keyed from OS entropy. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include "chacha20_prng.h"

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}
static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u},{0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u},{0xffdfb000u, 0xffe03000u},
};
static uint32_t g_w64[64];
static const char *g_seed_hex;

typedef struct {
    int dw12_i, ci;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
} res_t;
typedef struct { int tid, di, s_idx, e_idx; res_t *res; } job_t;

static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t DW16=0xeeffe000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    uint32_t dw12 = DW12_4[j->di], neg_dw12 = 0u - dw12;
    uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint64_t N17 = 1ULL << 18;
    const uint64_t N18_21 = 1ULL << 21;
    const uint64_t N21_26 = 1ULL << 16;
    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 100000 + 4096 * j->di + idx;
        cc20_t rng;
        cc20_init_hex(&rng, g_seed_hex, 1u, (uint32_t)j->di, (uint32_t)ci);
        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = cc20_u32(&rng);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ 0x80000000u;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ 0x80000000u, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8]; int have_sv = 0;
        for (uint64_t k = 0; k < N17; k++) {
            uint32_t w16 = g_w64[cc20_u32(&rng) & 63u];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = cc20_u32(&rng);
                if ((uint32_t)(s0(w17 ^ 0x80000000u) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ 0x80000000u) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ 0x80000000u, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (cc20_u64(&rng) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint32_t W[3] = {cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng)};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != 0x80000000u || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint32_t Wb[6] = {cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng)};
                    uint32_t bs[8], bsp[8]; for (int u = 0; u < 8; u++) { bs[u] = ts[u]; bsp[u] = tsp[u]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != 0x80000000u)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==0x80000000u)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ 0x80000000u) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0 / 4294967296.0) * (18112.0 / 4294967296.0) * (1.0 / 4294967296.0) * p18 * p21 * p26 * 0.125;
        j->res[idx] = (res_t){j->di, ci, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q};
    }
    return NULL;
}

static double clipped_mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0; for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n, ss = 0.0;
    for (int i = 0; i < n; i++) { double d = y[i] - mean; ss += d * d; }
    double var = ss / (double)(n - 1), lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

#define NT 64
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed> [csv]\n", argv[0]); return 2; }
    cc20_kat_or_die();
    g_seed_hex = argv[1];
    FILE *fp = (argc > 2) ? fopen(argv[2], "w") : NULL;
    if (fp) fprintf(fp, "dw12_i,dw12_hex,ci,h18,h20,h21,nB,h26,hf26_0,hf26_1,q\n");
    const uint32_t B6[6] = {0x80u, 0x400u, 0x1000u, 0x10000u, 0x800010u, 0x40200004u};
    for (int m = 0; m < 64; m++) {
        uint32_t w = 0xfd0c39adu;
        for (int k = 0; k < 6; k++) if ((m >> k) & 1) w ^= B6[k];
        g_w64[m] = w;
    }
    const double C_CLIP = ldexp(1.0, -122);
    const int NC = 2048;
    double *y_all = (double*)calloc((size_t)(4 * NC), sizeof(double));
    double min_ceb99 = 1.0, min_cbonf99 = 1.0, min_t99 = 1.0, min_pt = 1.0;
    double wts[4] = {79538176.0/235884544.0, 38404096.0/235884544.0, 79538176.0/235884544.0, 38404096.0/235884544.0};
    double wmean = 0.0; int tot_clip = 0;
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=1\n", g_seed_hex);
    for (int di = 0; di < 4; di++) {
        res_t *res = (res_t*)calloc((size_t)NC, sizeof(res_t));
        double *y = y_all + di * NC;
        pthread_t th[NT]; job_t jb[NT];
        for (int t = 0; t < NT; t++) {
            jb[t] = (job_t){t, di, t * NC / NT, (t + 1) * NC / NT, res};
            pthread_create(&th[t], NULL, wrk, &jb[t]);
        }
        for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
        uint64_t th18=0, th20=0, th21=0, tnB=0, th26=0, tf0=0, tf1=0;
        int nz = 0, nclip = 0;
        double sall = 0.0, sy = 0.0, sp18 = 0.0, sp21 = 0.0, sp26 = 0.0;
        for (int i = 0; i < NC; i++) {
            th18+=res[i].h18; th20+=res[i].h20; th21+=res[i].h21; tnB+=res[i].nB; th26+=res[i].h26;
            tf0+=res[i].hf26_0; tf1+=res[i].hf26_1;
            sall+=res[i].q; sp18+=res[i].p18; sp21+=res[i].p21; sp26+=res[i].p26;
            double yi = res[i].q < C_CLIP ? res[i].q : C_CLIP;
            if (res[i].q > C_CLIP) nclip++;
            y[i] = yi; sy += yi;
            if (res[i].h26 == 0) nz++;
            if (fp) fprintf(fp, "%d,%08x,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.12e\n",
                            di, DW12_4[di], res[i].ci,
                            (unsigned long long)res[i].h18,(unsigned long long)res[i].h20,(unsigned long long)res[i].h21,
                            (unsigned long long)res[i].nB,(unsigned long long)res[i].h26,
                            (unsigned long long)res[i].hf26_0,(unsigned long long)res[i].hf26_1,res[i].q);
        }
        tot_clip += nclip;
        double mall = sall / NC, my = sy / NC, s2 = 0.0, s2y = 0.0;
        for (int i = 0; i < NC; i++) { s2 += (res[i].q - mall)*(res[i].q - mall); s2y += (y[i] - my)*(y[i] - my); }
        double var = s2 / (NC - 1.0), vary = s2y / (NC - 1.0), se = sqrt(var / NC);
        double t99 = mall - 2.328 * se;
        double ceb99 = clipped_mp_lcb(y, NC, C_CLIP, 0.01);
        double cbonf99 = clipped_mp_lcb(y, NC, C_CLIP, 0.0025);
        printf("DW12=0x%08x (NC=%d, nz=%d, clip=%d): h18=%.2f h20=%.2f h21=%.2f h26=%.2f f26_0=%.4f f26_1=%.4f\n",
               DW12_4[di], NC, nz, nclip, (double)th18/NC, (double)th20/NC, (double)th21/NC, (double)th26/NC,
               (double)tf0/(double)th26, (double)tf1/(double)th26);
        printf("  q_pt=2^%.5f Y_mean=2^%.5f t99=2^%.5f cEB99=2^%.5f cBonf99=2^%.5f sd/m=%.4f sdY/mY=%.4f\n",
               log2(mall), log2(my), log2(t99), log2(ceb99), log2(cbonf99), sqrt(var)/mall, sqrt(vary)/my);
        if (ceb99 < min_ceb99) min_ceb99 = ceb99;
        if (cbonf99 < min_cbonf99) min_cbonf99 = cbonf99;
        if (t99 < min_t99) min_t99 = t99;
        if (mall < min_pt) min_pt = mall;
        wmean += wts[di] * mall;
        free(res);
    }
    double pool_ceb99 = clipped_mp_lcb(y_all, 4 * NC, C_CLIP, 0.01);
    free(y_all); if (fp) fclose(fp);
    printf("SUMMARY_CC20 (8,192 cores, C=2^-122, clipped=%d/8192):\n", tot_clip);
    printf("  wmean=2^%.5f min_pt=2^%.5f min_t99=2^%.5f min_cEB99=2^%.5f min_cBonf99=2^%.5f pool_cEB99=2^%.5f\n",
           log2(wmean), log2(min_pt), log2(min_t99), log2(min_ceb99), log2(min_cbonf99), log2(pool_ceb99));
    return 0;
}
```

### 11.9 Exact Reproduction Recipe & Verbatim Raw Run Logs (`os_seed.hex`, `p1_cc20.log`, `h5_cc20.log`, `ho_cc20.log`)
```bash
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_p1_cc20.c -lm -o xcheck_p1_cc20
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_h5_cc20.c -lm -o xcheck_h5_cc20
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_holdout8192_cc20.c -lm -o xcheck_holdout8192_cc20
SEED=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc
./xcheck_p1_cc20 $SEED 8388608 > p1_cc20.log
./xcheck_h5_cc20 $SEED > h5_cc20.log
./xcheck_holdout8192_cc20 $SEED holdout8192_cc20.csv > ho_cc20.log
```
```text
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=2 N=8388608
  w15/out  = 1590.0709  sd=3137.06  se=1.0831  99%CI=[1587.2810, 1592.8608]
  pass/out = 1106.1140
  eq14/out = 3.999917  sd=25.8476  se=0.008924  99%CI=[3.976930, 4.022904]  max=7738
  eq14 br  = [1.0057, 0.9949, 0.9998, 0.9995]
  lo7/out  = 0.250006  (A=0.125152 B=0.124854) sd=2.3551  se=0.000813  99%CI=[0.247912, 0.252101]  max=512
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=3
  W9 (n=128): E_SB[M]=8.266 max=108 E[1/M]=0.31692 kept(8)=0.89338 kept(64)=0.99427
  W8 (n=128): E_SB[M]=10.328 max=122 E[1/M]=0.30296 kept(8)=0.84626 kept(64)=0.99328
  W7 (n=64): E_SB[M]=7126.141 max=131456 E[1/M]=0.04689 kept(4)=0.18237 kept(128)=0.82348
  combined pt(64,64,128) = 0.81325
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=1
DW12=0xffdfd000 (NC=2048, nz=33, clip=4): h18=162.99 h20=65532.07 h21=63.83 h26=521.65 f26_0=0.1251 f26_1=0.1250
  q_pt=2^-123.47991 Y_mean=2^-123.48058 t99=2^-123.51723 cEB99=2^-123.55828 cBonf99=2^-123.57174 sd/m=0.4963 sdY/mY=0.4947
DW12=0xffe05000 (NC=2048, nz=36, clip=2): h18=161.95 h20=65538.39 h21=63.97 h26=516.70 f26_0=0.1250 f26_1=0.1253
  q_pt=2^-123.50583 Y_mean=2^-123.50631 t99=2^-123.54408 cEB99=2^-123.58588 cBonf99=2^-123.59965 sd/m=0.5087 sdY/mY=0.5075
DW12=0xffe03000 (NC=2048, nz=38, clip=2): h18=164.69 h20=65545.02 h21=64.24 h26=506.14 f26_0=0.1252 f26_1=0.1249
  q_pt=2^-123.51024 Y_mean=2^-123.51086 t99=2^-123.54815 cEB99=2^-123.58996 cBonf99=2^-123.60367 sd/m=0.5041 sdY/mY=0.5024
DW12=0xffdfb000 (NC=2048, nz=38, clip=5): h18=164.44 h20=65547.96 h21=63.76 h26=506.62 f26_0=0.1249 f26_1=0.1251
  q_pt=2^-123.51122 Y_mean=2^-123.51240 t99=2^-123.55072 cEB99=2^-123.59370 cBonf99=2^-123.60772 sd/m=0.5250 sdY/mY=0.5222
SUMMARY_CC20 (8,192 cores, C=2^-122, clipped=13/8192):
  wmean=2^-123.49939 min_pt=2^-123.51122 min_t99=2^-123.55072 min_cEB99=2^-123.59370 min_cBonf99=2^-123.60772 pool_cEB99=2^-123.53531
```

## 12. Self-Contained R8 Calibration Sources & Verbatim Outputs (`M_max=1024, HT=4096` + `4x-d11` `ho4096`)
R7g `M=704, HT=2048` 1M-bank results and `R7` `8,192`-core holdout logs (Sections 8-11) are superseded for R8 by the standalone C sources and verbatim outputs embedded in Sections 12.1-12.3 below. All three artifacts are pure ASCII and contain no host-local absolute paths.

### 12.1 Verbatim `1,000,000`-Bank Real `W[7]`-Burst Bloom/HT Audit (`audit_bloom_m1024_1m.c`, `8,457` B, `176` lines, SHA-256 `c61e02bad5b74d6c3ebd9d444bb8f0153c6bfcbb625e2ee8d1596752f4b61abc`)
Build & run: `cc -O3 -pthread audit_bloom_m1024_1m.c -o audit_bloom_m1024_1m && ./audit_bloom_m1024_1m` (`M_max = 1024, B = 2048, HT = 4096, p_hi = 0.432543`, McDiarmid `885/2048`). Verbatim output:
```text
F_NZ_1M M1024 HT4096   nb=1000000: max_pop=868 (s11=868) >885=0 mean_nc=1022.792 drop=0.11794% bdrop=16.26% max_d=133
8x128_200k M1024 HT4096 nb= 200000: max_pop=907 (s11=907) >885=8 mean_nc=1011.510 drop=1.21970% bdrop=68.85% max_d=246
```
```c
/* 1,000,000-bank real insert_core_r41 W[7]-burst Bloom & HT probe-32 audit
 * at M_max = 1024, B = 2048, HT = 4096 (McDiarmid p_hi = 0.432543 -> 885/2048). */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint64_t sm64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static uint32_t S0I[32];
static void init_s0i(void) {
    uint32_t a[32], b[32];
    for (int i = 0; i < 32; i++) { a[i] = s0(1u << i); b[i] = 1u << i; }
    for (int c = 0; c < 32; c++) {
        int p = c; while (!((a[p] >> c) & 1u)) p++;
        uint32_t t = a[c]; a[c] = a[p]; a[p] = t;
        t = b[c]; b[c] = b[p]; b[p] = t;
        for (int r = 0; r < 32; r++) if (r != c && ((a[r] >> c) & 1u)) { a[r] ^= a[c]; b[r] ^= b[c]; }
    }
    for (int i = 0; i < 32; i++) S0I[i] = b[i];
}
static const uint32_t DW5[4] = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};
static const struct { int b; double p; } F_NZ[37] = {
    {1,0.0554714598},{2,0.1109429196},{3,0.0369809732},{4,0.2218858392},
    {5,0.011094292},{6,0.0462262165},{7,0.0158489885},{8,0.2218858392},
    {12,0.0369809732},{13,0.0085340707},{16,0.1282777508},{18,0.0092452433},
    {22,0.00252143},{24,0.0046226217},{27,0.0020544985},{28,0.0019811236},
    {32,0.0312026961},{35,0.0015848989},{40,0.002773573},{44,0.001260715},
    {46,0.0012059013},{48,0.0092452433},{50,0.0011094292},{52,0.0010667588},
    {56,0.0029716853},{60,0.0009245243},{64,0.0156013481},{72,0.0007704369},
    {76,0.0007298876},{78,0.0007111726},{80,0.0006933932},{88,0.0006303575},
    {96,0.0023113108},{104,0.0005333794},{112,0.0009905618},{120,0.0004622622},
    {128,0.0086662248},
};
static int sample_b(uint64_t *st) {
    double u = (double)(sm64(st) >> 11) * (1.0 / 9007199254740992.0);
    double acc = 0.0;
    for (int i = 0; i < 37; i++) { acc += F_NZ[i].p; if (u <= acc) return F_NZ[i].b; }
    return 128;
}
static void gen_burst(uint64_t *st, int sz, uint32_t out[128]) {
    const uint32_t nd = 0xf6020000u;
    for (;;) {
        uint32_t d5 = DW5[sm64(st) & 3u], w0 = (uint32_t)sm64(st);
        uint32_t y = s0(w0) + nd, xp = 0;
        while (y) { int b = __builtin_ctz(y); xp ^= S0I[b]; y &= y - 1u; }
        uint32_t dw = xp - w0;
        uint32_t e6=(uint32_t)sm64(st), e5=(uint32_t)sm64(st), c7=(uint32_t)sm64(st);
        uint32_t e6p = e6 + d5, e40 = c7 - w0;
        uint32_t tg = ch32(e6p, e5, e40) - ch32(e6, e5, e40);
        uint32_t a7=(uint32_t)sm64(st),a6=(uint32_t)sm64(st),a5=(uint32_t)sm64(st),a4=(uint32_t)sm64(st),e7=(uint32_t)sm64(st);
        uint32_t a3 = e7 - (a7 - (S0(a6) + maj32(a6, a5, a4)));
        uint32_t a2 = e6 - (a6 - (S0(a5) + maj32(a5, a4, a3)));
        uint32_t a1 = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
        uint32_t ab = S0(a3) + maj32(a3, a2, a1) - a4;
        if (sz == 1) { out[0] = ab + e40; return; }
        int need = 32 - __builtin_clz((unsigned)(sz - 1));
        int fb[32], nf = 0;
        for (int b = 0; b < 32; b++) {
            uint32_t wt = w0 ^ (1u << b), et = c7 - wt;
            if ((uint32_t)(ch32(e6p, e5, et) - ch32(e6, e5, et)) == tg &&
                (uint32_t)(s0(wt + dw) - s0(wt)) == nd) fb[nf++] = b;
        }
        if (nf < need) continue;
        uint32_t wb = w0;
        for (int i = nf - 1; i >= 0; i--) {
            int b = fb[i];
            if ((wb >> b) & 1u) {
                uint32_t wt = wb ^ (1u << b), et = c7 - wt;
                if ((uint32_t)(ch32(e6p, e5, et) - ch32(e6, e5, et)) == tg &&
                    (uint32_t)(s0(wt + dw) - s0(wt)) == nd) wb = wt;
            }
        }
        int nsub = (need + 2 < nf) ? (need + 2) : nf, got = 0;
        for (int mk = 0; mk < (1 << nsub); mk++) {
            uint32_t wt = wb;
            for (int i = 0; i < nsub; i++) if ((mk >> i) & 1) wt ^= (1u << fb[i]);
            uint32_t et = c7 - wt;
            if ((uint32_t)(ch32(e6p, e5, et) - ch32(e6, e5, et)) == tg &&
                (uint32_t)(s0(wt + dw) - s0(wt)) == nd) {
                out[got++] = ab + et;
                if (got >= sz) return;
            }
        }
    }
}
static inline void bl_set(uint32_t bl[64], uint32_t idx) { bl[idx >> 5] |= 1u << (idx & 31u); }
static void ins_a0(uint32_t a0, uint32_t bl[14][64], uint16_t ht_idx[4096], uint32_t *nc, uint64_t *drops) {
    uint32_t h = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & 4095u;
    for (uint32_t p = 0; p < 32u; p++) {
        uint32_t slot = (h + p) & 4095u;
        if (ht_idx[slot] == 0xffffu) {
            ht_idx[slot] = (uint16_t)(*nc);
            uint32_t x0 = S0(a0), x1 = S1(a0), x2 = s0(a0), x3 = s1(a0);
            bl_set(bl[0], a0&2047u); bl_set(bl[1], (a0>>11u)&2047u);
            bl_set(bl[2], x0&2047u); bl_set(bl[3], (x0>>11u)&2047u);
            bl_set(bl[4], x1&2047u); bl_set(bl[5], (x1>>11u)&2047u);
            bl_set(bl[6], x2&2047u); bl_set(bl[7], (x2>>11u)&2047u);
            bl_set(bl[8], x3&2047u); bl_set(bl[9], (x3>>11u)&2047u);
            bl_set(bl[10], (a0>>22u)|(((x0>>22u)&1u)<<10u));
            bl_set(bl[11], (x0>>23u)|(((x1>>22u)&3u)<<9u));
            bl_set(bl[12], (x1>>24u)|(((x2>>22u)&7u)<<8u));
            bl_set(bl[13], (x2>>25u)|(((x3>>22u)&15u)<<7u));
            (*nc)++; return;
        }
    }
    (*drops)++;
}
typedef struct {
    int tid, nbanks, extreme;
    int max_pop, max_s11, gt_885, max_drop;
    uint64_t tot_att, tot_drops, tot_nc, banks_drop;
} job_t;
static void *wrk(void *arg) {
    job_t *j = (job_t *)arg;
    uint64_t st = 0x20261229a85b0001ULL ^ ((uint64_t)j->tid * 0x9e3779b97f4a7c15ULL) ^ ((uint64_t)j->extreme * 999983ULL);
    uint16_t ht_idx[4096]; uint32_t bl[14][64], a0s[128];
    for (int bk = 0; bk < j->nbanks; bk++) {
        memset(bl, 0, sizeof(bl));
        memset(ht_idx, 0xff, sizeof(ht_idx));
        uint32_t nc = 0, att = 0; uint64_t dr0 = j->tot_drops;
        while (att < 1024u) {
            int b = j->extreme ? 128 : sample_b(&st);
            if (att + (uint32_t)b > 1024u) b = (int)(1024u - att);
            gen_burst(&st, b, a0s);
            for (int i = 0; i < b; i++) ins_a0(a0s[i], bl, ht_idx, &nc, &j->tot_drops);
            att += (uint32_t)b;
        }
        int mx = 0, s11 = 0;
        for (int s = 0; s < 14; s++) {
            int p = 0; for (int i = 0; i < 64; i++) p += __builtin_popcount(bl[s][i]);
            if (s == 11) s11 = p;
            if (p > mx) mx = p;
        }
        if (mx > j->max_pop) j->max_pop = mx;
        if (s11 > j->max_s11) j->max_s11 = s11;
        if (mx > 885) j->gt_885++;
        j->tot_att += att; j->tot_nc += nc;
        int d = (int)(j->tot_drops - dr0);
        if (d > 0) j->banks_drop++;
        if (d > j->max_drop) j->max_drop = d;
    }
    return NULL;
}
static void run(const char *lbl, int nb, int extreme, int nt) {
    pthread_t th[32]; job_t jb[32]; memset(jb, 0, sizeof(jb));
    for (int i = 0; i < nt; i++) { jb[i].tid = i; jb[i].nbanks = nb / nt; jb[i].extreme = extreme; pthread_create(&th[i], NULL, wrk, &jb[i]); }
    for (int i = 0; i < nt; i++) pthread_join(th[i], NULL);
    int mp=0, ms=0, gt=0, md=0; uint64_t ta=0, td=0, tn=0, bd=0;
    for (int i = 0; i < nt; i++) {
        if (jb[i].max_pop > mp) mp = jb[i].max_pop;
        if (jb[i].max_s11 > ms) ms = jb[i].max_s11;
        if (jb[i].max_drop > md) md = jb[i].max_drop;
        gt += jb[i].gt_885; ta += jb[i].tot_att; td += jb[i].tot_drops; tn += jb[i].tot_nc; bd += jb[i].banks_drop;
    }
    printf("%-22s nb=%7d: max_pop=%3d (s11=%3d) >885=%d mean_nc=%.3f drop=%.5f%% bdrop=%.2f%% max_d=%d\n",
           lbl, nb, mp, ms, gt, (double)tn/nb, 100.0*(double)td/(double)ta, 100.0*(double)bd/nb, md);
}
int main(void) {
    init_s0i();
    run("F_NZ_1M M1024 HT4096", 1000000, 0, 16);
    run("8x128_200k M1024 HT4096", 200000, 1, 16);
    return 0;
}
```

### 12.2 Verbatim R8 `4x-d11` Disjoint `65,536`-Core x2 Holdout C Source (`calib_r41_r8_d11_4096.c`, `31,057` B, `500` lines, SHA-256 `25d6bd16994fc9e0f243b5a9e2d03a9ef8a6b0fac4d713d9279ce49d7127e415`)
Build & run (paired with `chacha20_prng.h` from Section 11.5): `cc -O3 -pthread calib_r41_r8_d11_4096.c -o calib_r41_r8_d11_4096 && ./calib_r41_r8_d11_4096 4096 60 <out_dir>`. Raw 7.6 MB per-core CSVs (`ho_r8_4096_sm64.csv`, `ho_r8_4096_cc20.csv`) exceed the 512 KiB packet cap and are reproducible bit-identically from this source, `chacha20_prng.h` (Section 11.5), and pinned OS seed `4e6e279ac17292967e54881d241ac1047c02d4545f0a4631f800ec440d367fda` (`os_seed_r8_4096.hex`, SHA-256 `d9064833f0c9ae87bd1c2ef8c8a929d494c7e0f8cd3aabd2d737b0b19e28081b`).
```c
/* Fresh disjoint R8 4x-d11 calibration & exact 2^32 F12/F11 verifier:
 *   1) Exact 2^32 |F_12(tw, dw12)| across all 16 (TW0..TW3 x DW12_0..3)
 *   2) Exact 2^32 |F_11(dw11, ds1_15)| across all 4 twins x 16 F_15_SUPER classes
 *   3) Fresh disjoint SplitMix64 holdout: 4 x 4,096 = 16,384 cores (ci=800000..)
 *   4) Fresh single-shot OS-seeded ChaCha20-RFC8439-CTR holdout: 4 x 4,096 = 16,384 cores (panel=4)
 *   5) Exact 6-pair cross-twin overlap check (svW16, svW17, (svA17,svE17), 4-tuple)
 *   6) Exact B6(64) vs extra-32 coset breakdown on TW2/TW3
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <time.h>
#include "chacha20_prng.h"

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}

static const uint32_t DW11_4[4] = {0x0c03b9a8u, 0x0c03c9a8u, 0xec03b968u, 0xec03c968u};
static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u}, {0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u}, {0xffdfb000u, 0xffe03000u},
};
static const uint32_t DS1_15_16[16] = {
    0xbffe843fu,0xc001843fu,0xbffe83bfu,0xc00183bfu,0xbffe7c3fu,0xc0017c3fu,0xbffe7bbfu,0xc0017bbfu,
    0x3ffe843fu,0x4001843fu,0x3ffe83bfu,0x400183bfu,0x3ffe7c3fu,0x40017c3fu,0x3ffe7bbfu,0x40017bbfu
};
static const uint32_t W16_TW0[64] = {
    0xbd2c2929u, 0xbd2c29a9u, 0xbd2c2d29u, 0xbd2c2da9u, 0xbd2c3929u, 0xbd2c39a9u, 0xbd2c3d29u, 0xbd2c3da9u,
    0xbd2d2929u, 0xbd2d29a9u, 0xbd2d2d29u, 0xbd2d2da9u, 0xbd2d3929u, 0xbd2d39a9u, 0xbd2d3d29u, 0xbd2d3da9u,
    0xbdac2939u, 0xbdac29b9u, 0xbdac2d39u, 0xbdac2db9u, 0xbdac3939u, 0xbdac39b9u, 0xbdac3d39u, 0xbdac3db9u,
    0xbdad2939u, 0xbdad29b9u, 0xbdad2d39u, 0xbdad2db9u, 0xbdad3939u, 0xbdad39b9u, 0xbdad3d39u, 0xbdad3db9u,
    0xfd0c292du, 0xfd0c29adu, 0xfd0c2d2du, 0xfd0c2dadu, 0xfd0c392du, 0xfd0c39adu, 0xfd0c3d2du, 0xfd0c3dadu,
    0xfd0d292du, 0xfd0d29adu, 0xfd0d2d2du, 0xfd0d2dadu, 0xfd0d392du, 0xfd0d39adu, 0xfd0d3d2du, 0xfd0d3dadu,
    0xfd8c293du, 0xfd8c29bdu, 0xfd8c2d3du, 0xfd8c2dbdu, 0xfd8c393du, 0xfd8c39bdu, 0xfd8c3d3du, 0xfd8c3dbdu,
    0xfd8d293du, 0xfd8d29bdu, 0xfd8d2d3du, 0xfd8d2dbdu, 0xfd8d393du, 0xfd8d39bdu, 0xfd8d3d3du, 0xfd8d3dbdu,
};
static const uint32_t W16_TW1[64] = {
    0xbd0c2929u, 0xbd0c29a9u, 0xbd0c2d29u, 0xbd0c2da9u, 0xbd0c3929u, 0xbd0c39a9u, 0xbd0c3d29u, 0xbd0c3da9u,
    0xbd0d2929u, 0xbd0d29a9u, 0xbd0d2d29u, 0xbd0d2da9u, 0xbd0d3929u, 0xbd0d39a9u, 0xbd0d3d29u, 0xbd0d3da9u,
    0xbd8c2939u, 0xbd8c29b9u, 0xbd8c2d39u, 0xbd8c2db9u, 0xbd8c3939u, 0xbd8c39b9u, 0xbd8c3d39u, 0xbd8c3db9u,
    0xbd8d2939u, 0xbd8d29b9u, 0xbd8d2d39u, 0xbd8d2db9u, 0xbd8d3939u, 0xbd8d39b9u, 0xbd8d3d39u, 0xbd8d3db9u,
    0xfd2c292du, 0xfd2c29adu, 0xfd2c2d2du, 0xfd2c2dadu, 0xfd2c392du, 0xfd2c39adu, 0xfd2c3d2du, 0xfd2c3dadu,
    0xfd2d292du, 0xfd2d29adu, 0xfd2d2d2du, 0xfd2d2dadu, 0xfd2d392du, 0xfd2d39adu, 0xfd2d3d2du, 0xfd2d3dadu,
    0xfdac293du, 0xfdac29bdu, 0xfdac2d3du, 0xfdac2dbdu, 0xfdac393du, 0xfdac39bdu, 0xfdac3d3du, 0xfdac3dbdu,
    0xfdad293du, 0xfdad29bdu, 0xfdad2d3du, 0xfdad2dbdu, 0xfdad393du, 0xfdad39bdu, 0xfdad3d3du, 0xfdad3dbdu,
};
static const uint32_t W16_TW2[96] = {
    0xbd29a929u, 0xbd29a9a9u, 0xbd29ad29u, 0xbd29ada9u, 0xbd29b929u, 0xbd29b9a9u, 0xbd29bd29u, 0xbd29bda9u,
    0xbd2ca929u, 0xbd2ca9a9u, 0xbd2cad29u, 0xbd2cada9u, 0xbd2cb929u, 0xbd2cb9a9u, 0xbd2cbd29u, 0xbd2cbda9u,
    0xbd2da929u, 0xbd2da9a9u, 0xbd2dad29u, 0xbd2dada9u, 0xbd2db929u, 0xbd2db9a9u, 0xbd2dbd29u, 0xbd2dbda9u,
    0xbda9a939u, 0xbda9a9b9u, 0xbda9ad39u, 0xbda9adb9u, 0xbda9b939u, 0xbda9b9b9u, 0xbda9bd39u, 0xbda9bdb9u,
    0xbdaca939u, 0xbdaca9b9u, 0xbdacad39u, 0xbdacadb9u, 0xbdacb939u, 0xbdacb9b9u, 0xbdacbd39u, 0xbdacbdb9u,
    0xbdada939u, 0xbdada9b9u, 0xbdadad39u, 0xbdadadb9u, 0xbdadb939u, 0xbdadb9b9u, 0xbdadbd39u, 0xbdadbdb9u,
    0xfd09a92du, 0xfd09a9adu, 0xfd09ad2du, 0xfd09adadu, 0xfd09b92du, 0xfd09b9adu, 0xfd09bd2du, 0xfd09bdadu,
    0xfd0ca92du, 0xfd0ca9adu, 0xfd0cad2du, 0xfd0cadadu, 0xfd0cb92du, 0xfd0cb9adu, 0xfd0cbd2du, 0xfd0cbdadu,
    0xfd0da92du, 0xfd0da9adu, 0xfd0dad2du, 0xfd0dadadu, 0xfd0db92du, 0xfd0db9adu, 0xfd0dbd2du, 0xfd0dbdadu,
    0xfd89a93du, 0xfd89a9bdu, 0xfd89ad3du, 0xfd89adbdu, 0xfd89b93du, 0xfd89b9bdu, 0xfd89bd3du, 0xfd89bdbdu,
    0xfd8ca93du, 0xfd8ca9bdu, 0xfd8cad3du, 0xfd8cadbdu, 0xfd8cb93du, 0xfd8cb9bdu, 0xfd8cbd3du, 0xfd8cbdbdu,
    0xfd8da93du, 0xfd8da9bdu, 0xfd8dad3du, 0xfd8dadbdu, 0xfd8db93du, 0xfd8db9bdu, 0xfd8dbd3du, 0xfd8dbdbdu,
};
static const uint32_t W16_TW3[96] = {
    0xbd09a929u, 0xbd09a9a9u, 0xbd09ad29u, 0xbd09ada9u, 0xbd09b929u, 0xbd09b9a9u, 0xbd09bd29u, 0xbd09bda9u,
    0xbd0ca929u, 0xbd0ca9a9u, 0xbd0cad29u, 0xbd0cada9u, 0xbd0cb929u, 0xbd0cb9a9u, 0xbd0cbd29u, 0xbd0cbda9u,
    0xbd0da929u, 0xbd0da9a9u, 0xbd0dad29u, 0xbd0dada9u, 0xbd0db929u, 0xbd0db9a9u, 0xbd0dbd29u, 0xbd0dbda9u,
    0xbd89a939u, 0xbd89a9b9u, 0xbd89ad39u, 0xbd89adb9u, 0xbd89b939u, 0xbd89b9b9u, 0xbd89bd39u, 0xbd89bdb9u,
    0xbd8ca939u, 0xbd8ca9b9u, 0xbd8cad39u, 0xbd8cadb9u, 0xbd8cb939u, 0xbd8cb9b9u, 0xbd8cbd39u, 0xbd8cbdb9u,
    0xbd8da939u, 0xbd8da9b9u, 0xbd8dad39u, 0xbd8dadb9u, 0xbd8db939u, 0xbd8db9b9u, 0xbd8dbd39u, 0xbd8dbdb9u,
    0xfd29a92du, 0xfd29a9adu, 0xfd29ad2du, 0xfd29adadu, 0xfd29b92du, 0xfd29b9adu, 0xfd29bd2du, 0xfd29bdadu,
    0xfd2ca92du, 0xfd2ca9adu, 0xfd2cad2du, 0xfd2cadadu, 0xfd2cb92du, 0xfd2cb9adu, 0xfd2cbd2du, 0xfd2cbdadu,
    0xfd2da92du, 0xfd2da9adu, 0xfd2dad2du, 0xfd2dadadu, 0xfd2db92du, 0xfd2db9adu, 0xfd2dbd2du, 0xfd2dbdadu,
    0xfda9a93du, 0xfda9a9bdu, 0xfda9ad3du, 0xfda9adbdu, 0xfda9b93du, 0xfda9b9bdu, 0xfda9bd3du, 0xfda9bdbdu,
    0xfdaca93du, 0xfdaca9bdu, 0xfdacad3du, 0xfdacadbdu, 0xfdacb93du, 0xfdacb9bdu, 0xfdacbd3du, 0xfdacbdbdu,
    0xfdada93du, 0xfdada9bdu, 0xfdadad3du, 0xfdadadbdu, 0xfdadb93du, 0xfdadb9bdu, 0xfdadbd3du, 0xfdadbdbdu,
};
static const uint32_t W16_EX0[64] = {
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
};
static const uint32_t W16_EX1[64] = {
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
};
static const uint32_t W16_EX2[96] = {
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
};
static const uint32_t W16_EX3[96] = {
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u, 0x00000001u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
    0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u,
};
static const uint32_t *W16_PTR[4] = {W16_TW0, W16_TW1, W16_TW2, W16_TW3};
static const uint32_t *W16_EXP[4] = {W16_EX0, W16_EX1, W16_EX2, W16_EX3};
static const int W16_LEN[4] = {64, 64, 96, 96};

/* ---- Exact 2^32 |F_12| & |F_11| verification (64 threads) ---- */
typedef struct { int tid, nt; uint64_t f12[4][4]; uint64_t f11[4][16]; } fjob_t;
static void *fwrk(void *arg) {
    fjob_t *j = (fjob_t *)arg;
    uint32_t s = (uint32_t)((uint64_t)j->tid * (1ULL << 32) / (uint64_t)j->nt);
    uint32_t e = (uint32_t)(((uint64_t)(j->tid + 1) * (1ULL << 32)) / (uint64_t)j->nt);
    uint32_t ndw11[4]; for (int t = 0; t < 4; t++) ndw11[t] = 0u - DW11_4[t];
    uint32_t x = s;
    for (;;) {
        uint32_t sx = s0(x);
        for (int d = 0; d < 4; d++) {
            uint32_t ds = s0(x + DW12_4[d]) - sx;
            for (int t = 0; t < 4; t++) if (ds == ndw11[t]) j->f12[t][d]++;
        }
        for (int t = 0; t < 4; t++) {
            uint32_t ds = s0(x + DW11_4[t]) - sx;
            /* Fast filter: all DS1_15_16 match (ds & 0x7ffe03ffu) == 0x3ffe003fu or 0x0001003f? Just check exact low bits */
            if ((ds & 0x0000007fu) == 0x3fu) {
                for (int k = 0; k < 16; k++) if (ds == DS1_15_16[k]) j->f11[t][k]++;
            }
        }
        x++;
        if (x == e) break;
    }
    return NULL;
}

typedef struct {
    int tw_i, di, ci, sv_is_ex;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
    uint32_t svA17, svE17, svW16, svW17;
} res_t;

typedef struct {
    int use_cc20, tw_i, di, s_idx, e_idx;
    uint64_t n17, seed_tag;
    char seed_hex[65];
    res_t *res;
} hjob_t;

static inline uint64_t draw_u64(int use_cc20, uint64_t *sm, cc20_t *cc) {
    return use_cc20 ? cc20_u64(cc) : splitmix64(sm);
}
static inline uint32_t draw_u32(int use_cc20, uint64_t *sm, cc20_t *cc) {
    return use_cc20 ? cc20_u32(cc) : (uint32_t)splitmix64(sm);
}

static void *hwrk(void *arg) {
    hjob_t *j = (hjob_t *)arg;
    const uint32_t DW16=0xeeffe000u, DW17=0x80000000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    const uint32_t neg_dw12 = 0u - DW12_4[j->di];
    const uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint32_t *w16_arr = W16_PTR[j->tw_i];
    const uint32_t *ex_arr  = W16_EXP[j->tw_i];
    const int nw16 = W16_LEN[j->tw_i];
    const double w16_scale = (double)nw16 / 64.0;
    const uint64_t N17 = j->n17, N18_21 = 1ULL << 21, N21_26 = 1ULL << 16;

    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 1000000 + 65536 * j->tw_i + 8192 * j->di + idx;
        uint64_t sm = j->seed_tag ^ ((uint64_t)(ci + 1) * 0x9e3779b97f4a7c15ULL);
        cc20_t cc;
        if (j->use_cc20) cc20_init_hex(&cc, j->seed_hex, 5u, (uint32_t)((j->tw_i << 4) | j->di), (uint32_t)idx);

        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = draw_u32(j->use_cc20, &sm, &cc);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ DW17;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ DW17, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8], svW16 = 0, svW17 = 0; int have_sv = 0, sv_ex = 0;
        for (uint64_t k = 0; k < N17; k++) {
            int wi = (int)(draw_u64(j->use_cc20, &sm, &cc) % (uint64_t)nw16);
            uint32_t w16 = w16_arr[wi];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = draw_u32(j->use_cc20, &sm, &cc);
                if ((uint32_t)(s0(w17 ^ DW17) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ DW17) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ DW17, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (draw_u64(j->use_cc20, &sm, &cc) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                svW16 = w16; svW17 = w17; sv_ex = (int)ex_arr[wi]; have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint64_t r0 = draw_u64(j->use_cc20, &sm, &cc), r1 = draw_u64(j->use_cc20, &sm, &cc);
                uint32_t W[3] = {(uint32_t)r0, (uint32_t)(r0 >> 32), (uint32_t)r1};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != DW17 || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint64_t q0 = draw_u64(j->use_cc20, &sm, &cc), q1 = draw_u64(j->use_cc20, &sm, &cc), q2 = draw_u64(j->use_cc20, &sm, &cc);
                    uint32_t Wb[6] = {(uint32_t)q0, (uint32_t)(q0 >> 32), (uint32_t)q1, (uint32_t)(q1 >> 32), (uint32_t)q2, (uint32_t)(q2 >> 32)};
                    uint32_t bs[8], bsp[8]; for (int z = 0; z < 8; z++) { bs[z] = ts[z]; bsp[z] = tsp[z]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != DW17)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==DW17)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ DW17) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0/4294967296.0)*(18112.0/4294967296.0)*(1.0/4294967296.0)*w16_scale*p18*p21*p26*0.125;
        j->res[idx] = (res_t){j->tw_i, j->di, ci, sv_ex, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q,
                              have_sv ? svL[1] : 0u, have_sv ? svL[5] : 0u, svW16, svW17};
    }
    return NULL;
}

static double mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0; for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n;
    double ss = 0.0; for (int i = 0; i < n; i++) { double d = y[i] - mean; ss += d * d; }
    double var = ss / (double)(n - 1);
    double lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

static void run_panel(const char *tag, int use_cc20, const char *seed_hex, int NC, int NT,
                      const uint64_t f12_ex[4][4], const uint64_t f11_sum[4], const char *csv_path) {
    const double C_CLIP = ldexp(1.0, -122);
    const uint64_t SEED_TAG = 0x20261229a85b2200ULL;
    FILE *fp = fopen(csv_path, "w");
    fprintf(fp, "tw_i,dw11_hex,dw12_i,dw12_hex,ci,sv_ex,h18,h20,h21,nB,h26,hf26_0,hf26_1,q,svA17,svE17,svW16,svW17\n");
    struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);

    double f12_tw[4]; for (int t = 0; t < 4; t++) f12_tw[t] = (double)(f12_ex[t][0]+f12_ex[t][1]+f12_ex[t][2]+f12_ex[t][3]);
    double wt[4], wt_sum = 0.0;
    for (int t = 0; t < 4; t++) { wt[t] = f12_tw[t] * ((double)f11_sum[t] / (double)f11_sum[0]); wt_sum += wt[t]; }

    double q_cell_mean[4][4], y_cell_sum[4][4], y_cell_var[4][4];
    int nz_cell[4][4], clip_cell[4][4];
    int hist[4][4][16]; memset(hist, 0, sizeof(hist)); /* bin 0 = zero, bin b = floor(log2(q))+132 for -131..-117 */
    double tw_wmean[4], tw_cv[4], tw_s16[4], tw_s192[4], tw_s192k[4];
    int ex_n[4]={0}, b6_n[4]={0}; double ex_q[4]={0}, b6_q[4]={0};
    double pool_y_sum = 0.0, pool_y_ss = 0.0;
    double *all_y = (double *)calloc((size_t)(16 * NC), sizeof(double));
    int all_p = 0;

    printf("\n=== PANEL %s (NC=%d/cell, 16 cells = %d cores, NT=%d) ===\n", tag, NC, 16 * NC, NT);
    for (int tw_i = 0; tw_i < 4; tw_i++) {
        uint64_t N17 = (tw_i == 0) ? (1ULL << 18) : (1ULL << 19);
        double *yt = (double *)calloc((size_t)(4 * NC), sizeof(double));
        double wmean = 0.0, s16 = 0.0, s192 = 0.0, s192k = 0.0, sy_t = 0.0;
        for (int di = 0; di < 4; di++) {
            res_t *res = (res_t *)calloc((size_t)NC, sizeof(res_t));
            pthread_t th[128]; hjob_t jb[128];
            int nt = NT < NC ? NT : NC;
            for (int t = 0; t < nt; t++) {
                jb[t].use_cc20 = use_cc20; jb[t].tw_i = tw_i; jb[t].di = di;
                jb[t].s_idx = t * NC / nt; jb[t].e_idx = (t + 1) * NC / nt;
                jb[t].n17 = N17; jb[t].seed_tag = SEED_TAG;
                memcpy(jb[t].seed_hex, seed_hex, 65);
                jb[t].res = res;
                pthread_create(&th[t], NULL, hwrk, &jb[t]);
            }
            for (int t = 0; t < nt; t++) pthread_join(th[t], NULL);
            double *y = yt + di * NC;
            double sq = 0.0, sy = 0.0; int nz = 0, cl = 0;
            for (int i = 0; i < NC; i++) {
                double q = res[i].q;
                sq += q;
                if (res[i].h18 > 0) {
                    if (res[i].sv_is_ex) { ex_n[tw_i]++; ex_q[tw_i] += q; }
                    else { b6_n[tw_i]++; b6_q[tw_i] += q; }
                }
                double yi = q < C_CLIP ? q : C_CLIP;
                if (q > C_CLIP) cl++;
                y[i] = yi; all_y[all_p++] = yi; sy += yi;
                if (res[i].h26 == 0) { nz++; hist[tw_i][di][0]++; }
                else {
                    int b = (int)floor(log2(q)) + 132;
                    if (b < 1) b = 1;
                    if (b > 15) b = 15;
                    hist[tw_i][di][b]++;
                }
                fprintf(fp, "%d,%08x,%d,%08x,%d,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.15e,%08x,%08x,%08x,%08x\n",
                        tw_i, DW11_4[tw_i], di, DW12_4[di], res[i].ci, res[i].sv_is_ex,
                        (unsigned long long)res[i].h18, (unsigned long long)res[i].h20,
                        (unsigned long long)res[i].h21, (unsigned long long)res[i].nB,
                        (unsigned long long)res[i].h26, (unsigned long long)res[i].hf26_0,
                        (unsigned long long)res[i].hf26_1, q,
                        res[i].svA17, res[i].svE17, res[i].svW16, res[i].svW17);
            }
            double mc = sq / (double)NC, my = sy / (double)NC, ss = 0.0;
            for (int i = 0; i < NC; i++) { double d = y[i] - my; ss += d * d; }
            double vc = ss / (double)(NC - 1);
            double wf = (double)f12_ex[tw_i][di] / f12_tw[tw_i];
            q_cell_mean[tw_i][di] = mc; y_cell_sum[tw_i][di] = sy; y_cell_var[tw_i][di] = vc;
            nz_cell[tw_i][di] = nz; clip_cell[tw_i][di] = cl;
            wmean += wf * mc;
            s16 += wf * mp_lcb(y, NC, C_CLIP, 0.01 / 16.0);
            s192 += wf * mp_lcb(y, NC, C_CLIP, 0.01 / 192.0);
            s192k += wf * mp_lcb(y, NC, C_CLIP, 0.001 / 192.0);
            sy_t += sy;
            printf("CELL %s tw=%d dw11=%08x di=%d dw12=%08x n=%d nz=%d clip=%d sy=%.15e vy=%.15e q_pt=2^%.5f c16=2^%.5f c192=2^%.5f cv=%.4f\n",
                   tag, tw_i, DW11_4[tw_i], di, DW12_4[di], NC, nz, cl, sy, vc,
                   log2(mc), log2(mp_lcb(y,NC,C_CLIP,0.01/16.0)), log2(mp_lcb(y,NC,C_CLIP,0.01/192.0)), sqrt(vc)/my);
            free(res);
        }
        double mt = sy_t / (double)(4 * NC), sst = 0.0;
        for (int i = 0; i < 4 * NC; i++) { double d = yt[i] - mt; sst += d * d; }
        double vt = sst / (double)(4 * NC - 1);
        tw_wmean[tw_i] = wmean; tw_cv[tw_i] = sqrt(vt) / mt;
        tw_s16[tw_i] = s16; tw_s192[tw_i] = s192; tw_s192k[tw_i] = s192k;
        printf("TW%d_%s %08x: wmean=2^%.5f (%.4fx) s16=2^%.5f s192=2^%.5f s192k=2^%.5f cv=%.4f b6_n=%d b6_q=2^%.5f ex_n=%d ex_q=2^%.5f\n",
               tw_i, tag, DW11_4[tw_i], log2(wmean), wmean/tw_wmean[0], log2(s16), log2(s192), log2(s192k), tw_cv[tw_i],
               b6_n[tw_i], b6_n[tw_i] ? log2(b6_q[tw_i]/b6_n[tw_i]) : -99.0,
               ex_n[tw_i], ex_n[tw_i] ? log2(ex_q[tw_i]/ex_n[tw_i]) : -99.0);
        fflush(stdout);
        free(yt);
    }
    double mix_pt = 0.0, mix_16 = 0.0, mix_192 = 0.0, mix_192k = 0.0, e_var = 0.0;
    for (int t = 0; t < 4; t++) {
        mix_pt += wt[t] * tw_wmean[t];
        mix_16 += wt[t] * tw_s16[t];
        mix_192 += wt[t] * tw_s192[t];
        mix_192k += wt[t] * tw_s192k[t];
        e_var += wt[t] * pow(tw_cv[t] * tw_wmean[t], 2.0);
    }
    mix_pt /= wt_sum; mix_16 /= wt_sum; mix_192 /= wt_sum; mix_192k /= wt_sum; e_var /= wt_sum;
    double var_e = 0.0;
    for (int t = 0; t < 4; t++) var_e += wt[t] * pow(tw_wmean[t] - mix_pt, 2.0);
    var_e /= wt_sum;
    double cv_mix = sqrt(e_var + var_e) / mix_pt;
    double p1_mult = wt_sum / wt[0];
    double eff_yield = (mix_pt * wt_sum) / (tw_wmean[0] * wt[0]);
    for (int i = 0; i < all_p; i++) pool_y_sum += all_y[i];
    double pmu = pool_y_sum / (double)all_p;
    for (int i = 0; i < all_p; i++) { double d = all_y[i] - pmu; pool_y_ss += d * d; }
    double pvar = pool_y_ss / (double)(all_p - 1);
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (double)(t1.tv_sec - t0.tv_sec) + 1e-9 * (double)(t1.tv_nsec - t0.tv_nsec);
    printf("SUMMARY_%s (%.2fs): P1_mult=%.5fx eff_yield=%.5fx mix_pt=2^%.5f mix_16w=2^%.5f mix_192w=2^%.5f mix_192k=2^%.5f cv_mix=%.4f pool_sy=%.15e pool_vy=%.15e\n",
           tag, dt, p1_mult, eff_yield, log2(mix_pt), log2(mix_16), log2(mix_192), log2(mix_192k), cv_mix, pool_y_sum, pvar);
    printf("HIST_%s:", tag);
    for (int t = 0; t < 4; t++) for (int d = 0; d < 4; d++) {
        printf(" [%d,%d:", t, d);
        for (int b = 0; b < 16; b++) if (hist[t][d][b]) printf("%d=%d,", b==0?-999:b-132, hist[t][d][b]);
        printf("]");
    }
    printf("\n");
    (void)q_cell_mean; (void)y_cell_sum; (void)y_cell_var; (void)nz_cell; (void)clip_cell;
    free(all_y);
    fclose(fp);
}

int main(int argc, char **argv) {
    int NC = (argc > 1) ? atoi(argv[1]) : 1024;
    int NT = (argc > 2) ? atoi(argv[2]) : 64;
    const char *outdir = (argc > 3) ? argv[3] : ".";
    cc20_kat_or_die();

    /* Step 1: exact 2^32 |F_12| and |F_11| verification */
    struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);
    pthread_t ft[64]; fjob_t fj[64];
    int nf = 64;
    memset(fj, 0, sizeof(fj));
    for (int i = 0; i < nf; i++) { fj[i].tid = i; fj[i].nt = nf; pthread_create(&ft[i], NULL, fwrk, &fj[i]); }
    for (int i = 0; i < nf; i++) pthread_join(ft[i], NULL);
    uint64_t f12[4][4] = {{0}}, f11[4][16] = {{0}}, f11_sum[4] = {0};
    for (int i = 0; i < nf; i++) for (int t = 0; t < 4; t++) {
        for (int d = 0; d < 4; d++) f12[t][d] += fj[i].f12[t][d];
        for (int k = 0; k < 16; k++) { f11[t][k] += fj[i].f11[t][k]; f11_sum[t] += fj[i].f11[t][k]; }
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    printf("=== EXACT 2^32 |F_12| & |F_11| (%.2fs) ===\n", (double)(t1.tv_sec-t0.tv_sec)+1e-9*(double)(t1.tv_nsec-t0.tv_nsec));
    for (int t = 0; t < 4; t++) {
        uint64_t s = f12[t][0]+f12[t][1]+f12[t][2]+f12[t][3];
        int nz11 = 0; for (int k = 0; k < 16; k++) if (f11[t][k]) nz11++;
        printf("EXACT_TW%d %08x: |W16|=%d F12=[%llu,%llu,%llu,%llu] sum=%llu (%.5fx) F11_sum=%llu (%d/16, %.6fx, E=%.6e)\n",
               t, DW11_4[t], W16_LEN[t],
               (unsigned long long)f12[t][0], (unsigned long long)f12[t][1],
               (unsigned long long)f12[t][2], (unsigned long long)f12[t][3],
               (unsigned long long)s, (double)s / (double)(f12[0][0]+f12[0][1]+f12[0][2]+f12[0][3]),
               (unsigned long long)f11_sum[t], nz11, (double)f11_sum[t]/(double)f11_sum[0],
               (double)f11_sum[t] / (16.0 * 4294967296.0));
    }
    fflush(stdout);

    /* Step 2: fresh OS entropy seed (single-shot) */
    uint8_t key[32]; FILE *ur = fopen("/dev/urandom", "rb");
    if (!ur || fread(key, 1, 32, ur) != 32) { fprintf(stderr, "urandom fail\n"); return 1; }
    fclose(ur);
    char seed_hex[65]; for (int i = 0; i < 32; i++) sprintf(seed_hex + 2*i, "%02x", key[i]);
    seed_hex[64] = '\0';
    printf("CC20_OS_SEED=%s\n", seed_hex);
    fflush(stdout);

    char p_sm[256], p_cc[256], p_sd[256];
    snprintf(p_sm, sizeof(p_sm), "%s/ho_r8_4096_sm64.csv", outdir);
    snprintf(p_cc, sizeof(p_cc), "%s/ho_r8_4096_cc20.csv", outdir);
    snprintf(p_sd, sizeof(p_sd), "%s/os_seed_r8_4096.hex", outdir);
    FILE *sf = fopen(p_sd, "w"); if (sf) { fprintf(sf, "%s\n", seed_hex); fclose(sf); }

    run_panel("SM64", 0, seed_hex, NC, NT, f12, f11_sum, p_sm);
    run_panel("CC20", 1, seed_hex, NC, NT, f12, f11_sum, p_cc);
    return 0;
}
```

### 12.3 Verbatim R8 `4x-d11` `ho4096` Output Log (`run_4096.log`, `11,405` B, `71` lines, SHA-256 `a07aa9f3bbf376c6875cc6a06fc1db7ac27e82e0d9fbde908c77b5f189d631fa`) (sha256sum paths normalized to basenames; original key+LF file digest annotated)
```text
=== EXACT 2^32 |F_12| & |F_11| (1.30s) ===
EXACT_TW0 0c03b9a8: |W16|=64 F12=[2485568,1200128,2485568,1200128] sum=7371392 (1.00000x) F11_sum=2156032 (16/16, 1.000000x, E=3.137439e-05)
EXACT_TW1 0c03c9a8: |W16|=64 F12=[1202176,1356672,1202176,1356672] sum=5117696 (0.69426x) F11_sum=2153472 (16/16, 0.998813x, E=3.133714e-05)
EXACT_TW2 ec03b968: |W16|=96 F12=[1386304,1200128,1386304,1200128] sum=5172864 (0.70175x) F11_sum=2153472 (16/16, 0.998813x, E=3.133714e-05)
EXACT_TW3 ec03c968: |W16|=96 F12=[1202176,1457728,1202176,1457728] sum=5319808 (0.72168x) F11_sum=2154112 (16/16, 0.999109x, E=3.134646e-05)
CC20_OS_SEED=4e6e279ac17292967e54881d241ac1047c02d4545f0a4631f800ec440d367fda

=== PANEL SM64 (NC=4096/cell, 16 cells = 65536 cores, NT=60) ===
CELL SM64 tw=0 dw11=0c03b9a8 di=0 dw12=ffdfd000 n=4096 nz=76 clip=10 sy=2.713801209975378e-34 vy=1.109920931139067e-75 q_pt=2^-123.50469 c16=2^-123.57110 c192=2^-123.58407 cv=0.5028
CELL SM64 tw=0 dw11=0c03b9a8 di=1 dw12=ffe05000 n=4096 nz=66 clip=8 sy=2.689761103121221e-34 vy=1.123607128912974e-75 q_pt=2^-123.51718 c16=2^-123.58483 c192=2^-123.59797 cv=0.5105
CELL SM64 tw=0 dw11=0c03b9a8 di=2 dw12=ffe03000 n=4096 nz=76 clip=4 sy=2.684877183003064e-34 vy=1.108524819187130e-75 q_pt=2^-123.52013 c16=2^-123.58725 c192=2^-123.60037 cv=0.5079
CELL SM64 tw=0 dw11=0c03b9a8 di=3 dw12=ffdfb000 n=4096 nz=81 clip=8 sy=2.732710930031629e-34 vy=1.148692915970841e-75 q_pt=2^-123.49447 c16=2^-123.56143 c192=2^-123.57444 cv=0.5080
TW0_SM64 0c03b9a8: wmean=2^-123.51024 (1.0000x) s16=2^-123.57717 s192=2^-123.59023 s192k=2^-123.60172 cv=0.5073 b6_n=16384 b6_q=2^-123.50909 ex_n=0 ex_q=2^-99.00000
CELL SM64 tw=1 dw11=0c03c9a8 di=0 dw12=ffdfd000 n=4096 nz=77 clip=0 sy=2.146431158092709e-34 vy=7.071117504543138e-76 q_pt=2^-123.84362 c16=2^-123.91513 c192=2^-123.92984 cv=0.5074
CELL SM64 tw=1 dw11=0c03c9a8 di=1 dw12=ffe05000 n=4096 nz=58 clip=1 sy=2.162518807978110e-34 vy=6.776621005863721e-76 q_pt=2^-123.83282 c16=2^-123.90280 c192=2^-123.91725 cv=0.4931
CELL SM64 tw=1 dw11=0c03c9a8 di=2 dw12=ffe03000 n=4096 nz=71 clip=0 sy=2.162620430016626e-34 vy=7.131725074646422e-76 q_pt=2^-123.83277 c16=2^-123.90394 c192=2^-123.91858 cv=0.5058
CELL SM64 tw=1 dw11=0c03c9a8 di=3 dw12=ffdfb000 n=4096 nz=75 clip=0 sy=2.166883141633602e-34 vy=7.055756199999387e-76 q_pt=2^-123.82993 c16=2^-123.90070 c192=2^-123.91526 cv=0.5021
TW1_SM64 0c03c9a8: wmean=2^-123.83457 (0.7987x) s16=2^-123.90540 s192=2^-123.91998 s192k=2^-123.93292 cv=0.5021 b6_n=16384 b6_q=2^-123.83478 ex_n=0 ex_q=2^-99.00000
CELL SM64 tw=2 dw11=ec03b968 di=0 dw12=ffdfd000 n=4096 nz=93 clip=2 sy=1.957338759478756e-34 vy=8.322144147912747e-76 q_pt=2^-123.97646 c16=2^-124.05980 c192=2^-124.07673 cv=0.6037
CELL SM64 tw=2 dw11=ec03b968 di=1 dw12=ffe05000 n=4096 nz=65 clip=1 sy=1.993893981257453e-34 vy=8.944611433970602e-76 q_pt=2^-123.94994 c16=2^-124.03362 c192=2^-124.05055 cv=0.6144
CELL SM64 tw=2 dw11=ec03b968 di=2 dw12=ffe03000 n=4096 nz=72 clip=0 sy=1.977867563371547e-34 vy=8.238324395132171e-76 q_pt=2^-123.96161 c16=2^-124.04357 c192=2^-124.06027 cv=0.5944
CELL SM64 tw=2 dw11=ec03b968 di=3 dw12=ffdfb000 n=4096 nz=87 clip=0 sy=1.993179883848006e-34 vy=8.900568423220677e-76 q_pt=2^-123.95048 c16=2^-124.03402 c192=2^-124.05094 cv=0.6131
TW2_SM64 ec03b968: wmean=2^-123.96026 (0.7320x) s16=2^-124.04336 s192=2^-124.06022 s192k=2^-124.07517 cv=0.6065 b6_n=16015 b6_q=2^-123.96216 ex_n=369 ex_q=2^-123.85195
CELL SM64 tw=3 dw11=ec03c968 di=0 dw12=ffdfd000 n=4096 nz=64 clip=0 sy=1.611224180681695e-34 vy=5.777964847315368e-76 q_pt=2^-124.25740 c16=2^-124.34720 c192=2^-124.36618 cv=0.6111
CELL SM64 tw=3 dw11=ec03c968 di=1 dw12=ffe05000 n=4096 nz=73 clip=1 sy=1.597705553054125e-34 vy=5.988009668756339e-76 q_pt=2^-124.26952 c16=2^-124.36121 c192=2^-124.38053 cv=0.6273
CELL SM64 tw=3 dw11=ec03c968 di=2 dw12=ffe03000 n=4096 nz=76 clip=0 sy=1.614663068994553e-34 vy=5.822689659619423e-76 q_pt=2^-124.25432 c16=2^-124.34415 c192=2^-124.36313 cv=0.6121
CELL SM64 tw=3 dw11=ec03c968 di=3 dw12=ffdfb000 n=4096 nz=80 clip=0 sy=1.602007163616452e-34 vy=5.667919387603287e-76 q_pt=2^-124.26567 c16=2^-124.35544 c192=2^-124.37445 cv=0.6087
TW3_SM64 ec03c968: wmean=2^-124.26228 (0.5938x) s16=2^-124.35259 s192=2^-124.37167 s192k=2^-124.38869 cv=0.6148 b6_n=16011 b6_q=2^-124.26629 ex_n=373 ex_q=2^-124.07799
SUMMARY_SM64 (240.52s): P1_mult=3.11540x eff_yield=2.49505x mix_pt=2^-123.83059 mix_16w=2^-123.90569 mix_192w=2^-123.92089 mix_192k=2^-123.93434 cv_mix=0.5821 pool_sy=3.380748411815493e-33 pool_vy=9.096533720199023e-76
HIST_SM64: [0,0:-999=76,-127=1,-126=282,-125=850,-124=2096,-123=781,-122=10,] [0,1:-999=66,-127=1,-126=310,-125=868,-124=2102,-123=741,-122=8,] [0,2:-999=76,-127=1,-126=288,-125=861,-124=2089,-123=777,-122=4,] [0,3:-999=81,-127=1,-126=301,-125=823,-124=2061,-123=821,-122=8,] [1,0:-999=77,-127=48,-126=318,-125=1424,-124=1937,-123=292,] [1,1:-999=58,-127=56,-126=318,-125=1405,-124=1965,-123=293,-122=1,] [1,2:-999=71,-127=61,-126=325,-125=1397,-124=1941,-123=301,] [1,3:-999=75,-127=55,-126=304,-125=1385,-124=1981,-123=296,] [2,0:-999=93,-128=8,-127=134,-126=571,-125=1486,-124=1510,-123=292,-122=2,] [2,1:-999=65,-128=11,-127=135,-126=591,-125=1500,-124=1444,-123=349,-122=1,] [2,2:-999=72,-128=5,-127=118,-126=591,-125=1482,-124=1525,-123=303,] [2,3:-999=87,-128=6,-127=144,-126=548,-125=1500,-124=1461,-123=350,] [3,0:-999=64,-128=49,-127=227,-126=809,-125=1661,-124=1152,-123=134,] [3,1:-999=73,-128=40,-127=250,-126=837,-125=1632,-124=1133,-123=130,-122=1,] [3,2:-999=76,-128=37,-127=189,-126=857,-125=1632,-124=1176,-123=129,] [3,3:-999=80,-128=40,-127=240,-126=793,-125=1654,-124=1174,-123=115,]

=== PANEL CC20 (NC=4096/cell, 16 cells = 65536 cores, NT=60) ===
CELL CC20 tw=0 dw11=0c03b9a8 di=0 dw12=ffdfd000 n=4096 nz=79 clip=5 sy=2.679135447604310e-34 vy=1.101288590154747e-75 q_pt=2^-123.52338 c16=2^-123.59033 c192=2^-123.60345 cv=0.5074
CELL CC20 tw=0 dw11=0c03b9a8 di=1 dw12=ffe05000 n=4096 nz=62 clip=8 sy=2.704167732906004e-34 vy=1.133474785636555e-75 q_pt=2^-123.50977 c16=2^-123.57697 c192=2^-123.59007 cv=0.5100
CELL CC20 tw=0 dw11=0c03b9a8 di=2 dw12=ffe03000 n=4096 nz=86 clip=8 sy=2.729935814359527e-34 vy=1.186339319255505e-75 q_pt=2^-123.49616 c16=2^-123.56375 c192=2^-123.57689 cv=0.5168
CELL CC20 tw=0 dw11=0c03b9a8 di=3 dw12=ffdfb000 n=4096 nz=92 clip=10 sy=2.721349435455129e-34 vy=1.208695884286963e-75 q_pt=2^-123.49982 c16=2^-123.56897 c192=2^-123.58223 cv=0.5233
TW0_CC20 0c03b9a8: wmean=2^-123.50810 (1.0000x) s16=2^-123.57567 s192=2^-123.58882 s192k=2^-123.60039 cv=0.5145 b6_n=16384 b6_q=2^-123.50724 ex_n=0 ex_q=2^-99.00000
CELL CC20 tw=1 dw11=0c03c9a8 di=0 dw12=ffdfd000 n=4096 nz=78 clip=1 sy=2.133601616007211e-34 vy=6.856150224653561e-76 q_pt=2^-123.85219 c16=2^-123.92347 c192=2^-123.93817 cv=0.5027
CELL CC20 tw=1 dw11=0c03c9a8 di=1 dw12=ffe05000 n=4096 nz=56 clip=1 sy=2.150825865565038e-34 vy=7.171816924347331e-76 q_pt=2^-123.84062 c16=2^-123.91237 c192=2^-123.92711 cv=0.5100
CELL CC20 tw=1 dw11=0c03c9a8 di=2 dw12=ffe03000 n=4096 nz=90 clip=0 sy=2.140357917712431e-34 vy=7.295933706701546e-76 q_pt=2^-123.84770 c16=2^-123.92019 c192=2^-123.93507 cv=0.5169
CELL CC20 tw=1 dw11=0c03c9a8 di=3 dw12=ffdfb000 n=4096 nz=83 clip=0 sy=2.137900615172778e-34 vy=7.338880460158645e-76 q_pt=2^-123.84936 c16=2^-123.92208 c192=2^-123.93700 cv=0.5190
TW1_CC20 0c03c9a8: wmean=2^-123.84731 (0.7905x) s16=2^-123.91938 s192=2^-123.93419 s192k=2^-123.94733 cv=0.5122 b6_n=16384 b6_q=2^-123.84746 ex_n=0 ex_q=2^-99.00000
CELL CC20 tw=2 dw11=ec03b968 di=0 dw12=ffdfd000 n=4096 nz=79 clip=1 sy=1.991656817283520e-34 vy=8.414471905325862e-76 q_pt=2^-123.95133 c16=2^-124.03356 c192=2^-124.05024 cv=0.5966
CELL CC20 tw=2 dw11=ec03b968 di=1 dw12=ffe05000 n=4096 nz=66 clip=2 sy=1.968074348373596e-34 vy=8.959785970197261e-76 q_pt=2^-123.96856 c16=2^-124.05361 c192=2^-124.07078 cv=0.6230
CELL CC20 tw=2 dw11=ec03b968 di=2 dw12=ffe03000 n=4096 nz=78 clip=2 sy=1.981918177542826e-34 vy=8.914075747469992e-76 q_pt=2^-123.95850 c16=2^-124.04273 c192=2^-124.05976 cv=0.6170
CELL CC20 tw=2 dw11=ec03b968 di=3 dw12=ffdfb000 n=4096 nz=81 clip=1 sy=1.959108165821401e-34 vy=8.526594887046742e-76 q_pt=2^-123.97529 c16=2^-124.05912 c192=2^-124.07615 cv=0.6105
TW2_CC20 ec03b968: wmean=2^-123.96278 (0.7297x) s16=2^-124.04657 s192=2^-124.06353 s192k=2^-124.07856 cv=0.6118 b6_n=16009 b6_q=2^-123.96708 ex_n=375 ex_q=2^-123.81405
CELL CC20 tw=3 dw11=ec03c968 di=0 dw12=ffdfd000 n=4096 nz=66 clip=0 sy=1.595935672098697e-34 vy=5.756506608125059e-76 q_pt=2^-124.27115 c16=2^-124.36173 c192=2^-124.38089 cv=0.6158
CELL CC20 tw=3 dw11=ec03c968 di=1 dw12=ffe05000 n=4096 nz=78 clip=0 sy=1.606239018318945e-34 vy=5.712813099749220e-76 q_pt=2^-124.26187 c16=2^-124.35163 c192=2^-124.37061 cv=0.6095
CELL CC20 tw=3 dw11=ec03c968 di=2 dw12=ffe03000 n=4096 nz=82 clip=0 sy=1.618374190958224e-34 vy=5.770218626403513e-76 q_pt=2^-124.25101 c16=2^-124.34036 c192=2^-124.35925 cv=0.6080
CELL CC20 tw=3 dw11=ec03c968 di=3 dw12=ffdfb000 n=4096 nz=68 clip=0 sy=1.608986873943475e-34 vy=5.898541487459212e-76 q_pt=2^-124.25940 c16=2^-124.34995 c192=2^-124.36905 cv=0.6183
TW3_CC20 ec03c968: wmean=2^-124.26082 (0.5935x) s16=2^-124.35089 s192=2^-124.36992 s192k=2^-124.38690 cv=0.6128 b6_n=15987 b6_q=2^-124.26427 ex_n=397 ex_q=2^-124.12905
SUMMARY_CC20 (847.96s): P1_mult=3.11540x eff_yield=2.48751x mix_pt=2^-123.83282 mix_16w=2^-123.90855 mix_192w=2^-123.92385 mix_192k=2^-123.93739 cv_mix=0.5884 pool_sy=3.372756770912311e-33 pool_vy=9.245094459533668e-76
HIST_CC20: [0,0:-999=79,-127=3,-126=275,-125=890,-124=2082,-123=762,-122=5,] [0,1:-999=62,-127=3,-126=316,-125=877,-124=2045,-123=785,-122=8,] [0,2:-999=86,-127=2,-126=282,-125=829,-124=2071,-123=818,-122=8,] [0,3:-999=92,-126=328,-125=785,-124=2067,-123=814,-122=10,] [1,0:-999=78,-127=45,-126=328,-125=1413,-124=1965,-123=266,-122=1,] [1,1:-999=56,-127=58,-126=321,-125=1478,-124=1873,-123=309,-122=1,] [1,2:-999=90,-127=54,-126=328,-125=1414,-124=1904,-123=306,] [1,3:-999=83,-127=62,-126=359,-125=1378,-124=1907,-123=307,] [2,0:-999=79,-128=3,-127=125,-126=531,-125=1533,-124=1499,-123=325,-122=1,] [2,1:-999=66,-128=7,-127=132,-126=618,-125=1526,-124=1388,-123=357,-122=2,] [2,2:-999=78,-128=8,-127=141,-126=620,-125=1450,-124=1461,-123=336,-122=2,] [2,3:-999=81,-128=4,-127=147,-126=607,-125=1459,-124=1474,-123=323,-122=1,] [3,0:-999=66,-128=53,-127=227,-126=855,-125=1624,-124=1155,-123=116,] [3,1:-999=78,-128=41,-127=252,-126=834,-125=1586,-124=1185,-123=120,] [3,2:-999=82,-128=42,-127=226,-126=782,-125=1653,-124=1183,-123=128,] [3,3:-999=68,-128=37,-127=217,-126=880,-125=1576,-124=1194,-123=124,]
OVERLAP ho_r8_4096_sm64.csv (rows=65536):
  TW0-TW1: w16=0 w17=0 ae=0 tup=0
  TW0-TW2: w16=0 w17=4 ae=0 tup=0
  TW0-TW3: w16=0 w17=3 ae=0 tup=0
  TW1-TW2: w16=0 w17=1 ae=0 tup=0
  TW1-TW3: w16=0 w17=3 ae=0 tup=0
  TW2-TW3: w16=0 w17=2 ae=0 tup=0
OVERLAP ho_r8_4096_cc20.csv (rows=65536):
  TW0-TW1: w16=0 w17=0 ae=0 tup=0
  TW0-TW2: w16=0 w17=7 ae=0 tup=0
  TW0-TW3: w16=0 w17=0 ae=0 tup=0
  TW1-TW2: w16=0 w17=0 ae=0 tup=0
  TW1-TW3: w16=0 w17=10 ae=0 tup=0
  TW2-TW3: w16=0 w17=0 ae=0 tup=0
e230135d8e2287b785ce90377a19813aaffefe615d0c172bfff29b60e84e5511  ho_r8_4096_sm64.csv
fc64cbbffdaa6705dcf46cf9e2a5026eb121f894c25539c8e2a17d5bfbccd708  ho_r8_4096_cc20.csv
d9064833f0c9ae87bd1c2ef8c8a929d494c7e0f8cd3aabd2d737b0b19e28081b  os_seed_r8_4096.hex  # sha256(key_hex + LF); 256-bit key hex = 4e6e279ac17292967e54881d241ac1047c02d4545f0a4631f800ec440d367fda
```

## 13. `H-EXP-SELECTION` Multiplicity Reserve (`P2 = 1.35x`, `17/17` Stress Rows `> 0.39`)
`R8` preserves full **`1.35x` `H-EXP-SELECTION`** reserve (`P2_G_MAC_LO = 3,307,243,495,176` = `1.35x` minimum clearing `0.39` on `16`-cell stratified Maurer-Pontil `delta = 0.01/16`, `deduct = 2.0e-3`). ALL `17/17` stress rows of Section 3.4 clear `0.39` (min `0.416486`), including `192`-way Bonf + `HT 0.11794%` (`0.482375`), `4000`-way `0.001/4000` + `2x HT` + `2x ded` (`0.472944`), and single-shot OS-seeded `ChaCha20-RFC8439-CTR` `192`-way + `HT` (`0.481647`).
`holdout_nonce = null` is an organizer runner property outside participant control. Chronological selection history (no restarts or cherry-picking of the OS-seeded `ChaCha20-CTR` panels):
| Rev | Key Change | Armor / Reserve | Outcome |
|---|---|---|---|
| `R7b..R7g` | Sign-flipped Route B `s=26`, `M=704`, `H5` `rho_w=0.635`, `CC20` panels `1..3` | `1.00x` (`+0.006` margin) | `R7g` judge `47/48`, `H-EXP-SELECTION` `not_evaluable` |
| `R7h..R7i` | Added `1.35x` `P2` reserve + `9/9` gate-ledger-v3 fixes (`114.907569`) | `1.35x` (`48w+HT=0.485781`) | Cleared `48/48` judge; live `review` (`390ce7d3`) |
| `R7k` | `BL_TEST_1HOT` + `p2_draw_direct_bool` (`114.699665`) | `1.35x` | Opus `PASS B=0` |
| `R8..R8b` | `4x-d11` (`TW0..TW3`) + `M=1024, HT=4096`, `ho4096` `panel=5` (`114.073248`) | `1.35x` (`17/17>=0.416486`) | `gate-ledger` `0` rej; judge `not_evaluable` |
| `R8c..R8d` | Embedded Sec. `12.1-12.3`, exact `cv=0.581647856267`, `MINOR-1..4`, clipped/raw + seed-hash notes | `1.35x` (`17/17>=0.416486`) | Current self-contained package |

## 14. R8 / R8b / R8c Changelog vs `R7k` (`320c2a0b`) & Audit Closures
- **Core Jump (`4x-d11` + `M_max=1024, B=2048, HT=4096`):** `TW0..TW3` (`0x0c03b9a8, 0x0c03c9a8, 0xec03b968, 0xec03c968`, enumerated affine cosets `64/64/96/96` from `2^17` valid `w16` per twin) looped strictly after `if (dA5 != 0u)` (`p1_f13_*` exact `1.00x`, `P1_CAP_RCH_NODES_WIN = 2^34`, `W12 = 512`, `C1 = 32`, `C2_GLOBAL = 4x`, `INS_ATTEMPTS = 1,536`, `+4 B/core` `g_c_dw11`). `time_log2 = 114.075159935008` (**`-0.374044` b** vs `db5f2953`, **`-0.624505` b** vs `R7k`, **`-0.832409` b** vs `R7i`).
- **R8 Closure Table (`76ba7977` + `R7k` `M1..M4`, `m1..m9`):** `p2_mac_loop_int64 = 2*P2_MAC + 3*2^40 + 1`; `M1` (all `26` `-Os` / `25` `-O2` frames measured directly from `otool -tv`: `280,956` / `284,568` B); `M2` (every itemized list in Sec.4/Sec.5 asserted to sum literally); `M3` (every `proof.md:L` / `C:L` in Sec.6.5 and `claim.json` computed & asserted with offset `297`); `M4` (`eq_ok` + positivity + `n>=64` batch gate in `verify_r41_4br_bitslice.py`, kills `BS_M_prune_all` & `BS_M_prune_invert` & `M_drop_TW2_extra32`); `m1..m9` clean.
- **R8b & R8c Self-Contained Closures:** Closed `F1..F5` from `929231a3` receipt and `MINOR-1..4` from `4782c59f` receipt: full-precision `cv=0.581647856267` in `verify_r41_stats_bounds.py` (exact verbatim `p_b192_s18 = 0.482375` matching L12, L50, L102, L3244, and `claim.json` `H8`), narrowed Sec. 6.5 preamble covering all 182 control tokens (`MINOR-2`), removed unresolvable job-id token from `claim.json` (`MINOR-3`), fixed `805.977/2048` and `7.0265e-04` display rounding (`MINOR-4`), explicitly tagged Sections 8-11 as historical R7 baselines, and embedded `audit_bloom_m1024_1m.c`, `calib_r41_r8_d11_4096.c`, and verbatim `run_4096.log` in Sections 12.1-12.3 for self-contained evaluability.
- **ASan+UBSan Differential Verification:** `BL_TEST_1HOT` `65,536/65,536`, `bool_inc8` `256/256`, `bool_add32_const` `100,100/100,100`, Phase-2 draw `102,400/102,400` vs 41R FIPS-180-4, `insert_core_r41` + `g_c_dw11` `1,024/1,024`, `TW0..TW3` XOR formula & `TW2/TW3` extra-32 coset `4/4`, normal + abort DFS paths, and `20,000` real `dA5==0` tuples through `R8`'s `phase1_close_w13_cand` (`0` ASan/UBSan errors).

## 15. Complete Per-Primitive Direct-Component Gate-Decomposition Tables (`Table DC-1..DC-9`)
Basis (`collision-gates-v3`): 2-input `AND`/`OR`/`XOR` = `1` g; `NOT`/constants/fixed-wiring/fanout = `0` g; `mux1(s,a,b)` = `3` g (`select[w]` = `3*w` g); `add[32]` = `154` g, `add[64]` = `314` g, `unsigned_compare[32]` = `125` g. Shared call/return primitive `CALL_RET`: target-PC `select[64]` (`192`) + `PC+4` `add[64]` (`314`) + `lr` write `select[64]` (`192`) + return-PC `select[64]` (`192`) + `lr` restore `select[64]` (`192`) + active/return `mux1` (`3`) = **`1,085` g exact** (bumped from `899` g). Shared DFS unwind frame primitive `DFS_UNW`: return-PC `select[64]` (`192`) + `lr` restore `select[64]` (`192`) + next-PC/sp `select[64]` (`192`) + `sp-1` `add[32]` (`154`) + `sp>=0` `ucmp[32]` (`125`) + `u_w15`/`u_pass` `2*select[21]` (`126`) + `alive`/`abort`/`skip` `4`x`mux1` (`12`) + `b15`/frame-mask `select[32]` (`96`) = **`1,089` g exact** (bumped from `300` g). DFS depth constant `32` = the 32 `DEF_DFS_LVL` bit levels (`B=31..0`, `C:L1079-1110`).

### Table DC-1: `p1_dfs_b15_bool` (Step `90` g + Unwind `1,089` g x `5,981,077,504` Frames/win)
| Sub-Circuit | Primitive Formula (Mapped to `r41_4br_sf_m1024.c`) | Gates |
|---|---|---:|
| `act_b15`, `done_w15`, `we_b15` | `1` AND + (`1` OR + `1` alive AND) + `1` AND (`b15` range) | `4` |
| Carry-gated `inc21(u_w15, we_b15)` | Bit 0 (`u0^en` + `u0&en` = `2`) + bits `1..19` (`19*2` = `38`) + bit 20 (`u20^c20` = `1`) | `41` |
| `b15` 1-bit datapath (const `dw15b`) | `w15pb`(1)+`ncw15p`(1)+4x5g FA/borrow+`ch14`(4)+`mj10`(4)+`p14`(2)+`km10`(4)+`ch13_0`(2)+`mj9`(4) | `42` |
| Loop ctrl + `we_b15_out` | `b15` toggle + `b15<=b15_hi` (`2`) + `we_b15_out` (`1`) | `3` |
| **Per-step total (`x P1_CAP_W15`)** | `112,150,186,033,152` steps/win | **`90`** |
| Unwind frame count (exact formula) | `32 * (CAP_W15/BDET_W15 + CAP_PASS/BDET_PASS + CAP_EQ14/BDET_EQ14) = 32 * (106,954,752 + 75,497,472 + 4,456,448)` | `5,981,077,504` |
| **Per-unwind-frame (`DFS_UNW`, bumped)** | `192+192+192+154+125+126+12+96` (replaces `300` g) | **`1,089`** |
| **Total `p1_dfs_b15_bool`** | `P1_WIN * (112,150,186,033,152 * 90 + 5,981,077,504 * 1,089)` | **`161274786777229664573618359013933580288`** |

### Table DC-2: `p1_dfs_b14_carry_bool` (Carry `171` g + Unwind `1,089` g x `2,558,525,440` Frames/win)
| Sub-Circuit | Primitive Formula (Mapped to `r41_4br_sf_m1024.c`) | Gates |
|---|---|---:|
| `done_pass`, `abort_pass`, `we_carry`, `abort_w15` | `1` AND + `1` AND + `1` AND + `1` OR | `4` |
| Carry-gated `inc21(u_pass, we_carry)` | Same exact 21-bit ripple circuit as DC-1 | `41` |
| `ncw14p` + `b14=1` parity flips | `1` (`&` or `|` for const `dw14b`) + `4` XOR (`ch13_z, mj9pz, ch13pz, mj9_z`) | `5` |
| `2x bool_sub3_borrow` + `2x bool_add4_carry` | `2*11` (`s0,c0,s0_b,s0&b0,c0_b,c1_b,q,r0,c0_b&b1,q&c1_b,r1`) + `2*9` (`ek,e&k,ek&c0,cy,t,r0,k&c1,t&cy,r1`) | `40` |
| `bool_ceq_next_u` | 3-bit carry/borrow chain (`21` 2-input gates exact, `C:L956-966`) | `21` |
| `20`-bit depth-capped push/pop `we`-mux | `ce12,cw15p,ce12p,ca8,ca8p,be11[2],cw14p,be11p[2],ca7[2],ca7p[2],ceq_u[3],b15,b14,w15_b,w14_b` (`20*3`) | `60` |
| **Per-pass total (`x (CAP_PASS + AB_PASS)`)** | `79,164,837,199,872 + 75,497,472 = 79,164,912,697,344` passes/win | **`171`** |
| Unwind frame count (exact formula) | `32 * (CAP_PASS/BDET_PASS + CAP_EQ14/BDET_EQ14) = 32 * (75,497,472 + 4,456,448)` | `2,558,525,440` |
| **Per-unwind-frame (`DFS_UNW`, bumped)** | `192+192+192+154+125+126+12+96` (replaces `300` g) | **`1,089`** |
| **Total `p1_dfs_b14_carry_bool`** | `P1_WIN * (79,164,912,697,344 * 171 + 2,558,525,440 * 1,089)` | **`216203157306569616493306227008703823872`** |

### Table DC-3: `p1_ctrl_we_outer` (`phase1_run_outer`, `C:L1114-1117, L1185-1188`; Bumped `659 -> 1,926` g/outer)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 4 early-return guards (`5` conds, `g0` is `\|\|`) | 4-OR tree (`we_outer = ~(ge_m|ge_att|g1|g2|g3)`, MINOR-3) | `4` |
| 3x 64-bit accumulator `we`-mux | `c_w15, c_pass, c_eq14` (`3 * select[64]`) | `576` |
| Abort `u_w15` `21`-bit mux | `abort_w15 ? P1_BDET_W15 : u_w15` (`select[21]`) | `63` |
| `3x 21`-bit reset `we`-mux + flags | `u_w15, u_pass, u_eq14` (`3 * select[21]`) + `abort_w15, alive, ret` (`3*mux1`) | `198` |
| `CALL_RET` dispatch (bumped) | `192 + 314 + 192 + 192 + 192 + 3` | `1,085` |
| **Per-outer total (`x P1_OUTERS`)** | `P1_OUTERS = 1,097,295,632,625,441,839,590,167,321,509,888` | **`1,926`** |
| **Total `p1_ctrl_we_outer`** | `P1_OUTERS * 1,926` | **`2113391388436600983050662261228044288`** |

### Table DC-4: `p1_ctrl_we_ins` (`insert_core_r41`, `C:L660-700`; Bumped `4,084 -> 4,135`, `899 -> 1,085`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry guard (`1,536`/win) | `ge1024|ge1536` (`1`) + `g_p1_ins_attempts` `select[32]` (`96`) + `alive`/`ret` (`2`) | `99` |
| Per-probe control + HT WE | `we_p, empty, we_slot, alive', break` (`5`) + `ht_a0, ht_idx` WE (`2`) | `7` |
| Per-probe 26 core-array `we`-mux | `g_c_*[ci]` incl. `g_c_dw11, g_c_dw12` (`26 * select[32]`) | `2,496` |
| Per-probe 14 Bloom + 3 scalar mux | `g_bl0..g_bl13` (`14 * select[32] = 1,344`) + `g_ncores, p, slot` (`3 * select[32] = 288`) | `1,632` |
| **Per-probe total (`x 32`/attempt)** | `7 + 2,496 + 1,632` (replaces `4,084` g) | **`4,135`** |
| `CALL_RET` dispatch (`1,536`/win) | `192 + 314 + 192 + 192 + 192 + 3` (replaces `899` g) | **`1,085`** |
| **Total `p1_ctrl_we_ins`** | `P1_WIN * 1,536 * (99 + 32 * 4,135 + 1,085) = P1_WIN * 205,062,144` | **`3274381670460708156659730481152`** |

### Table DC-5: `p1_ctrl_we_rch` (`rch_iter_next` / `rch_iter_init` / Caller / `tw` / Global; Bumped `1166/899/300/220`)
| Sub-Event (`count`/win) | Primitive Formula | Gates/Event |
|---|---|---:|
| `rch_iter_next` body (`2^34 + 66,080`) | `we_iter,found,pop,push,alive',ret` (`12`) + `c_rch_nodes` `select[64]` (`192`) + `w_out,sp,nwb[sp]` (`3*96`) + `7` frame `select[32]` (`672`) + `ret` `mux1` (`3`) | **`1,167`** |
| `rch_iter_next` `CALL_RET` (`2^34 + 66,080`) | `192 + 314 + 192 + 192 + 192 + 3` (replaces `899` g) | **`1,085`** |
| `rch_iter_init` `CALL_RET` (`66,080`) | `192 + 314 + 192 + 192 + 192 + 3` (replaces `899` g) | **`1,085`** |
| `w12/w11/w10` caller loops (`2^34 + 66,080`) | 4-`if` AND chain (`3`) + `we_inc` (`1`) + `alive` `mux1` (`3`) + `c_w/w/state` `3*select[32]` (`288`) + `2*mux1+2*AND` (`8`) | **`303`** |
| `tw` `4x-d11` loop (`65,536`) | `dw11_k` `2*select[32]` (`192`) + `tw` `select[32]` (`96`) + `cap_sat` `mux1` + `alive/break/tw<4` (`6`) | **`294`** |
| Global `c_c2_global` mux (`527,765,581,332,480`) | `select[64]` (`192`) + 3-`if` AND (`3`) + `cap_ge`/OR/alive (`4`) + `ret` `mux1` (`3`) | **`202`** |
| **Total `p1_ctrl_we_rch`** | Exact weighted sum above (`P1_WIN` * per-win + global) | **`700901733742320452057635875499016192`** |

### Table DC-6: `p1_ctrl_we_w987` (`W[9..7]` Nested `do-while`, `C:L809-846`; Factored AST, Bumped `199 -> 203` g)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `do-while` + `if` hit + `alive` | `(w!=0 & n_w<CAP)` (`1`) + hit AND (`1`) + `alive` `mux1` (`3`) | `5` |
| `n_w`, `w`, `ret` masked updates | `n_w` `select[32]` (`96`) + `w` `select[32]` (`96`) + `return 1u` `2*mux1` (`6`) | `198` |
| **Per-iter total** | `P1_CAP_C2_GLOBAL * (1 + C9 + C9*C8) * 2^32 = 527,765,581,332,480 * 4,161 * 2^32 = 9,431,888,128,905,884,992,410,746,880` iters | **`203`** |
| **Total `p1_ctrl_we_w987`** | `527,765,581,332,480 * 4,161 * 2^32 * 203` | **`1914673290167894653459381616640`** |

### Table DC-7: `p2_ctrl_we_bl_ht_match` (`phase2_online_r41` / `phase2_verify_match`, `C:L1209-1497`; Bumped `195->202`, `1012->1192`)
| Sub-Event (`count`/macro) | Primitive Formula | Gates/Event |
|---|---|---:|
| `BL0 + lo_ctrl + ctr` (`2^32`) | `cb1` `select[32]` (`96`) + `lo, w15_lo` `2*select[8]` (`48`) + `a/e` `lo8` `2*select[8]` (`48`) + `lo!=0` 7-OR (`7`) + `bl_hit` `mux1` (`3`) | **`202`** |
| `BL1..BL13` stage (`3,304,259,584`) | `we_bl{s}=we_{s-1}&hit&lt` (`2`) + `alive` AND (`1`) + `cb{s+1}` `select[32]` (`96`) | **`99`** |
| `HT` entry (`131,072`) | `we_ht=we_bl13&hit&cht_lt` (`2`) + `cht` `select[32]` (`96`) | **`98`** |
| `HT` probe (`262,144`) | `we_cpr,nonempty,eq,match,3*break,alive` (`12`) + `cpr,pr,slot,cmatch` `4*select[32]` (`384`) | **`396`** |
| `phase2_verify_match` (`3,072`) | `CALL_RET` (`1,085`) + 4 early-ret guards (`4`) + `cf5` `select[32]` (`96`) + `alive/ret/we_hit` (`7`) | **`1,192`** |
| `F5` output write (`16`) | `16` iters x (`16` bytes `g_r41_out_m0/m1` x `select[8]=24` [`384`] + `i` `select[32]` [`96`] + cmp [`6`]) | **`7,776`** |
| Fixed loops (`compress41/pad/r`) | `3,168 * 82 * 96` (`24,938,496`) + `16 * 14 * 96` (`21,504`) + `15 * 96` (`1,440`) | **`24,961,440`** |
| **Total `p2_ctrl_we_bl_ht_match`** | `P2_MAC` * exact sum above | **`4344897795999475125898459558044499968`** |

### Table DC-8: `p1_f13_lo7_bool` (`bool_f13_lo7_nz` `C:L480-499` + `F13_COSET_TRY_4`/`TRY_W13` `C:L855-868`)
| Sub-Circuit | Primitive Formula (Exact from `r41_4br_sf_m1024.c`) | Gates |
|---|---|---:|
| `bool_add7` / `bool_sub7` | `2+5*5+2 = 29` g (`C:L455-465`); `6*5+2 = 32` g (`C:L467-477`, `~y` NOT=0) | `29 / 32` |
| `bool_f13_lo7_nz` exact (`billed 435`) | `2*29` (`add7`) + `7*32` (`sub7`) + `2*21` (`ch`) + `2*28` (`mj`) + `6` (OR) = `386` g (`+49` g pad) | **`435`** |
| **Per-`eq14` leaf (`x 292,057,776,128`)** | `8*435` (`3,480`) + `we_coset/not` (`16`) + `any_hit` (`8`) + `alive` (`1`) + `8b` mask (`24`) + `128*3` (`384`) | **`3,913`** |
| **Per-passing coset (`x 18,253,611,009`)** | `7*3*96` (`2,016` 8->1 base) + `3*3*32` (`288` 4->1 `dw12`) + mask (`24`) + prio (`24`) + `j` (`8`) + eq4 (`7`) + guards (`8`) | **`2,375`** |
| **Per-`TRY_W13` call (`x 292,057,776,128`)** | `15*3*64` (`2,880` 16->1 pair) + `c_f13_lo7` (`192`) + `c_w13` (`96`) + flags (`16`) | **`3,184`** |
| **Total `p1_f13_lo7_bool`** | `P1_WIN * (292,057,776,128*3,913 + 18,253,611,009*2,375 + 292,057,776,128*3,184)` | **`33789144432182972387638981194130915328`** |

### Table DC-9: `p2_r40_a0_lo11_bool` (`bool_r40_a0_lo11`, `C:L517-534`; Exact `606` g, Billed `613` g)
| Sub-Circuit | Primitive Formula (Exact from `r41_4br_sf_m1024.c`) | Gates |
|---|---|---:|
| `s1_38`, `s0_25`, `S1_e`, `S0_a` | `4 * (2 * 11)` XOR (`11`-bit low slices, rotations = `0` g wiring) | `88` |
| `ch_l` + `mj_l` | `3*11` (`^,&,^` = `33`) + `4*11` (`^,^,&,^` = `44`) | `77` |
| `9x bool_add11` (`C:L501-515`) | `w40_l` (`3`) + `t1_a..d` (`4`) + `t2_l` (`1`) + return (`1`), each `2+9*5+2 = 49` g | `441` |
| **Exact / billed per-draw (`x 2^32`)** | `88 + 77 + 441 = 606` g exact (`+7` g voluntary pad = `613` g/draw) | **`613`** |
| **Total `p2_r40_a0_lo11_bool`** | `P2_MAC * 2^32 * 613` | **`9573843705204681134533630579124994048`** |

### `p2_draw_direct_bool` Sub-Breakdown (`MINOR-4a`, `39,178` g/draw Exact)
`bool_inc8(lo)` (`13`: `6*2+1`) + `w15_lo` XOR (`8`) + `r=15` split (`215`: `3*37` lo8 + `2*52` hi24) + `s1/s0` (`1,469`: `6` `s1_lo` + `10` merge + `19*54` `s1` + `7*61` `s0`) + msg sched (`6,773`: `67` `w17` + `84` `w22` + `43*154`) + `abx` seed (`32`) + `r=16..39` (`30,668`: `24*128` `S1/S0` + `2,272` `ch` + `2,272` `maj` + `70*154` `t1` + `1,184` `20x add32_const` + `72*154` `t2/e/a`) = **`39,178` g/draw**.

### Remaining 12 Direct Components (Genuinely Itemized Pointers)
The remaining 12 `direct_gate_components` list exact primitive sums in Sections 5 and 6.2: `p1_dfs_hdr_bool` (`9+9+3=21`), `p1_dfs_b15_inc15_bool` / `p1_dfs_pass_inc15_bool` (`1+14*2=29`, reserves), `p1_dfs_b14_chk_bool` (`1+1+2+2+2+8+5+2+1+4=28`), `p1_rch_mux32_bool` (`12*93=1,116`), `p2_bl_mux32_bool` (`31*3=93`), `top_level_call_ctrl_bool` (`3*(192+314+192)+3*(192+192)+21+96+3=3,366`), `p1_ctrl_we_build_p0` (`(64+4096)*96 + P1_WIN*3*(192+64) + 192`), `p1_ctrl_we_eq14` (`8+96+126+3=233`), `p2_draw_direct_bool` (`39,178`, sub-breakdown above), `p2_hi24_setup_bool` (`45+24+54+62+42+456+198=881`), and `p2_bl_test_1hot_bool` (`88+48+4,064+63=4,263`).
