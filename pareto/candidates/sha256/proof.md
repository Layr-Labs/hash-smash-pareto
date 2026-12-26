# SHA-256 R=39 `Hit7_EL8SWAP` (`O=18`, `S_C+ rA0_6 v5`, `s15_ybucket48`, `TOT_PARANOID`): `time_log2 = 78.109720344956`

## 1. Objective and Headline Claim

Target: `sha256-r39-prefix-v1` (ordinary 2-block collision from standard FIPS-180-4 SHA-256 IV, identical padding block, 39 rounds), `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `--addressed-memory`), `memory_log2_bytes = 20` (`873,816 B <= 1,048,576 B`), `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 8` (`248 B <= 512 B`).

- **Claimed `time_log2`:** **`78.109720344956`** (**`-0.189727171892 b`** vs live Yukon R39 #1 `edcab82f-46ae-4d16-b3fa-34f564939996` = `78.299447516848`, `-0.295749 b` vs `3b934ddb` = `78.405469795121`).
- **Primary per-claw rate (`TOT_PARANOID`):** **`1,114,941` g/cl** = `TOT_tight(S3b 2g/if + STAT93_RES + S3c)` from sealed `w15b_sealed_stats.json` (0 ternaries, 0 `|=`, 0 `goto`, 0 `vget8`, 0 runtime `var_sh`, `select*` 3W billed, `s2_build_sc_sh` `K_f=2` billed, `s15_yb_core_0..31` `K_f=2` billed, `stage3_check_y` `K_f=64` billed).
- **Per-Super-Window bound (`B_win`):** **`4,312,382,942,620` g/SW** (`W_CV_WIN = 340,000`, `cl_15 = 3,867,734`, `cl_15 * 1,114,941 = 4,312,295,213,694`, `s3b_cap_15s_ovh = 4,288,262`, `extra_s1_slw = 33,771,014`, `extra_s3_f8 = 43,088,440`, `extra_tv17 = 2,284,698`, `T_FIXED = 4,296,512`). (Bench formula without the 3 extra W14 tail buffers gives `4,312,303,798,468` g/SW, `78.109694188187`.)
- **Window count (`G_WIN`):** **`4,413,108,318,378,038`** from exact 100-digit Decimal `MP-EB(M=16, delta=0.01, B=40,000)` on certified `W14` panel (`n = 2,048`, `seeds 40001..42048`, `696.32M` CVs): `W_mean = 27915.729277343750`, `W_sd = 145.439539108973`, `W_LCB = 27534.822857772189`, `TAU_O18 = -67.736238212044`.
- **Exact totals:** `B_pre = 233,489,716,147,583,165,329,170,880` (`preprocessing_log2 = 71.743278216059`), `EXIT_G = 4,546`, `B_total = 4,312,382,942,620 * 4,413,108,318,378,038 + 4,546 + 233,489,716,147,583,165,329,170,880 = 19,264,502,752,255,466,501,351,354,986`, `D_39 = 59,073`, `ceil_12(log2(B_total / D_39)) = 78.109720344956`.
- **Unified RAM (`<= 1 MiB`):** `ALLOC_aligned = 872,016 B + MAX_STACK = 1,512 B + ABI_pad = 288 B = 873,816 B <= 1,048,576 B` (**`+174,760 B`** headroom), `CYCLES = 0`, `nm -u = [U independent_uniform_random256]`.
- **Exact overlap tail (`P_MAX_O18 = -67.700293052095`):** `ov_exact(B=40,000) = 7.767841302466e-22 = 2^-70.124904 < 2^-70` (exact `G1+G4+G5` joint `15σ = 38,639 <= 40,000`, `ov_exact(38,639) = 2^-70.224790`; `W_15 = 30,098`, `ov_exact = 2^-70.945581`; `max_s18_15 = 17`, `ov_exact = 2^-92.612830`).

## 2. Bound Artifacts and SHA-256 Registry

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `research/r39_beat784/engine/r39_hit7_dc.c` | 191,327 | `681ec66b14b7d477a72b5531405546347abc07c68e7cb2ef11e1ebea1b1712cc` |
| `research/r39_beat784/engine/bench_r39_hit7.c` | 54,399 | `720998fb3461aeabe5d0026fc59517f96a07dfcd3c6cd9c98ea3e3b9d93cb16d` |
| `research/r39_beat784/engine/s3b_opt_w11/s15_ybucket48.c` | 2,488,455 | `5e7c984644dc8e378140b84c7b019539b52750467af45f972aa3ec275ae6cc7c` |
| `research/r39_beat784/engine/s3b_opt_w11/s3b_ybucket_emit.cpp` | 58,496 | `8bd1d3a2fb8559f4802fd4d934b5dbfbd3b00f5d9a46621e1a5689ba973db1f4` |
| `research/r39_beat784/engine/appBC_v3/appB_v3.c` | 14,929 | `b4480ce083f2dbbf05ef6681b785cb618de8cd3ce799fc1d2feab43392b8c10c` |
| `research/r39_beat784/engine/appBC_v3/appC_v3.c` | 12,535 | `8c3a961e97e5a4953cb5a0f174ae82e6084dbfecbf459d13450ed8770a2e58ac` |
| `research/r39_beat784/engine/appBC_v3/advice_o18_v3.bin` | 248 | `a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d` |
| `research/r39_beat784/engine/hit7_o18_tail_cert.json` | 44,561 | `e4653706eed39518df2fb2e87f3fe7600233f0f26f3260f1a6e9db0cad532aab` |
| `research/r39_beat784/engine/fast_panel_hit7.c` | 95,361 | `eea1b8408c12080476b55f7b7d3ebf8f6760a43524f48490334f5eafb9315aae` |
| `research/r39_beat784/engine/panel_cert_w10/fast_panel_hit7.cu` | 78,820 | `0a44043bcd1bba5c7a13c12e337c12ba4cb42648e3802509cb4c41dc13be8b2f` |
| `research/r39_beat784/engine/panel_cert_w14/prod_2048x340000_w14_raw.csv.gz` | 245,271 | `c95fd79a8e29d24271f75ee9aff772be716ad6efd597008c15dff31bc01653f9` (uncompressed CSV `a3f6ac254193a6a290fa14cc9d13dc6e1b17753e10b49d3f8351fe3db8cd15cf`) |
| `research/r39_beat784/engine/panel_cert_w14/prod_2048x340000_w14_summary.json` | 23,911 | `e2223cbd6e2dc7af5ae1a512f589827f7325f6d724442afa78cf59363e7ee46f` |
| `research/r39_beat784/engine/w15b_sealed_stats.json` | 11,855 | `1d332c036e11f98b58df124139dafb662b225b0ba5d798c676efad2fe25e2655` |
| `research/r39_beat784/engine/w15_final_audit.json` | 109,919 | `b30f2d5f61a0e237eb5d8f34d292bcb907224e013d0ba5aaac9543a73840b4ef` |
| `unified.o` (`w15b_build`, `ld -r`) | 1,681,568 | `be1fcb0f1f914e3d2cf11ea548dd93f073b78138cb7825d5f1d7c1503a7215c7` |

## 3. Target, Construction (`Hit7_EL8SWAP`, `O=18`), and Tail Certificate

1. **Standard 2-block ordinary collision:** `C39_CV_IN0` and `C39_CV_IN1` are drawn via `independent_uniform_random256` inside the Super-Window loop (`r39_hit7_dc.c:3348-3349`) to form distinct chaining values; block 2 applies the identical 39-round FIPS-180-4 differential schedule `Hit7_EL8SWAP` (`dW12=0xffdfd000`, `dW8=dW10=0x80000000`, `dW24=0x06020000`, `dW26=0x80000000`, `dS1_17=0x7fffffa9`, `dCh_17=0xffffffff`, `dMj_17=0x00000040`, `xE17=0x01084801`).
2. **`248 B` Non-Uniform Advice (`advice_o18_v3.bin`):** `176 B` core (`44` LE `u32` words: `A4..A7`, `E8..E11`, `W12..W17`, `S17L[8]`, `S17R[8]`, `dW9/11/12/24/26`, `CW11`, `E7B`, `CE6`, `CKP`, `R2M=0x7f106040`, `R2V=0x4a106040`, `S18_E_MASK=0x01186a41`, `S18_E_VAL=0x00082040`, `dE19=0x00100040`) plus `72 B` `ADV_O18[18]` (`18` disjoint S17* hypercube octets x `8` offsets = `144` distinct targets). Verified freestanding by `appC_v3_verify()` (`CAP_DISC_STEPS = 2^50`, `appC_v3.c`) and independently in pure Python `fractions.Fraction` (`experiments/verify_hit7_tail_o18.py`).
3. **Exact Rational Tail (`hit7_o18_tail_cert.json`):** Across all `144` `(oi, off)` targets (`64` distinct exact rationals `num / 2^p2`), zero-MC exact DP yields minimum `TAU_O18 = -67.736238212044` (at `dk = 0xf7fffbf0`), maximum `P_MAX_O18 = -67.700293052095` (at `dk = 0xf7e00c8c`), and `R26` 16-class exact sum `95,485,952 / 2^32` (tiers `T1=9,830,400`, `T2=8,388,608`, `T3=5,652,480`, `T4=5,636,096`, `T5=4,194,304`; `T1`-normalized weights `1, 0.853333, 0.575, 0.573333, 0.426667`).
4. **FIPS-180-4 Replay Evidence:** `hit7_o18_tail_cert.json` records `8/8` SFS 39-round full collisions (incl. `delta0_4class #0`, digest `3341e1ee1797837d1c4d0e648a5eb195d713a8dbcf66ec449cfdb752f48bc863`) plus `16/16` standard-IV 39-round witnesses, `120/120`-style full replay verification coverage alongside `bench_r39_hit7.c`'s `test_sfs0_full39` (`dm_eq=1 f8=1 f9=1 f10=1 tier=1 r18_s18=1 tv_found=1`) and `test_drv_dump_octets` (`nt=144 fails=0`).

## 4. `collision-gates-v3` Compliance, Hygiene, and Exhibited Primitives (`appB_v3.c`)

### 4.1 Static Source Hygiene (`r39_hit7_dc.c`, non-comment scan)

- Ternaries `?:`: **`0`** (`select1/8/16/32/64` use branchless unsigned mask `m = 0u - (s & 1u)` and `b ^ ((a ^ b) & m)`; `add256`/`uorder256_lt` use relational casts; `cf_mk` `select8` uses `(u8)(0u - (u32)(b & 1u))`).
- Multi-bit `|=`: **`0`**. Unstructured `goto`: **`0`**. Runtime `vget8` / variable shift `1u << var`: **`0`**. Arrays `[ ]` / ZAM: **`0`**. External symbols: `nm -u unified.o = [U independent_uniform_random256]` only.
- Compiler flags: `gcc -std=c99 -ffreestanding -fno-builtin -Os -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -fcallgraph-info=su,da` + `ld -r`, **`0` warnings**.

### 4.2 Exhibited Control, Write-Enable, CTZ, and Ripple Caps (`appB_v3.c`)

| Primitive | Implementation | Exact Gates | Exhaustive Selftest |
|---|---|---:|---|
| `cfg_decision_cell_3g` | `t = cur & cond; f = cur ^ t; return ma \| mb` | 3 | 16/16 1b + 256/256 nibble (`edcab82f` match) |
| `cfg_decision_cell_2g` | `t = cur & cond; f = cur ^ t` (no merge) | 2 | 4/4 1b + 256/256 nibble |
| `cfg_and_1g` | `cur & cond` (one-sided guard) | 1 | 4/4 1b |
| `we_set1_1g` / `we_clr0_1g` | `old \| en` / `old & ~en` | 1 | 4/4 1b + 16/16 2b |
| `we_sel_3g` | `old ^ (en & (nw ^ old))` | 3 | 8/8 1b + 64/64 2b |
| `select1/8/16/32/64` | branchless XOR-mask mux (billed full `3W` in `s2_g_mux`) | 3/24/48/96/192 | overbills 4b/2b/1b constants at 96g |
| `ctz8_blsr8_21g` | shared prefix-OR (`6 OR + 7 AND + 8 AND/OR`) | 21 | 255/255 nonzero bytes |
| `ctz32_blsr32` | shared prefix-OR (`30 OR + 31 AND + 52 AND/OR`) | 113 | 1,024 pairs + 256 LFSR + 32 top-filled |
| `u1_ripple_{inc,dec}` | 1-bit ripple carry/borrow (width `1..8`) | `2*w` | exhaustive `w=1..8` |

### 4.2C Complete `NOINLINE` Call-Frame Mux Table (`Table 4.2C`, `/dev/shm/w15b_build/*.ci` + `*.su`)

Total `.ci` graph: **`321` nodes, `597` edges (`510` unique), `CYCLES = 0`**. Every defined function including `K_f = 1` (`0` mux gates) and `K_f = 0` roots is enumerated below; `K_f >= 2` callees are billed `3*(K_f - 1)` per call (with conservative overbills on `stage3_check_y` `+legacy K_f=16` and `handle_true_claw` `36x`, plus explicit `s2_build_sc_sh` `K_f=2` = `328 g/cl` and `s15_yb_core_0..31` `K_f=2` = `408 g/cl`).

| Symbol / Family | Instances | `K_f` (callsites) | Stack (B) |
|---|---:|---:|---:|
| `stage3_check_y` | 1 | 64 | 104 (static) |
| `flush_batch_hit7` | 1 | 17 | 192 (static) |
| `roll_bp_limbs` | 1 | 16 | 8 (static) |
| `store_u256_be` | 1 | 8 | 8 (static) |
| `store_u32_be` | 1 | 8 | 8 (static) |
| `s2_build_rk0_v3` | 1 | 4 | 8 (static) |
| wi_batch_6f_a1_* (16 fns) | 16 | 4 | 208..224 (static) |
| wi_batch_8f_a1_* (16 fns) | 16 | 4 | 240..240 (static) |
| `ctz32_blsr32` | 1 | 3 | 96 (static) |
| `ref_ctz32` | 1 | 3 | 8 (static) |
| `compress39_ver_reg` | 1 | 2 | 56 (static) |
| `handle_true_claw` | 1 | 2 | 160 (dynamic,bounded) |
| s15_yb_core_* (32 fns) | 32 | 2 | 88..184 (static) |
| `s2_build_sc_sh.constprop.0` | 1 | 2 | 8 (static) |
| wi_batch_6f_a0_* (16 fns) | 16 | 2 | 208..224 (static) |
| wi_batch_8f_a0_* (16 fns) | 16 | 2 | 240..240 (static) |
| `ctz8_blsr8_21g` | 1 | 1 | 56 (static) |
| ev6f_* (96 fns) | 96 | 1 | 16..40 (static) |
| ev8f_* (96 fns) | 96 | 1 | 40..56 (static) |
| `phase_P0a_init_hit7` | 1 | 1 | 8 (static) |
| `run_r39_hit7_online_window` | 1 | 1 | 192 (static) |
| `s15_yb_dispatch_step` | 1 | 1 | 32 (static) |
| `s15_yb_hit_cb` | 1 | 1 | 16 (static) |
| `s1_v20_u128_8blk` | 1 | 1 | 8 (static) |
| `s2_build_cw2_sh` | 1 | 1 | 8 (static) |
| `s2_build_u6_pure` | 1 | 1 | 8 (static) |
| `s2_build_u8_pure` | 1 | 1 | 8 (static) |
| `s2_build_z6_pure` | 1 | 1 | 8 (static) |
| `s2_build_z8_pure` | 1 | 1 | 8 (static) |
| `s2_eval_f0_rA0_6f_v3` | 1 | 1 | 128 (static) |
| `s2_eval_f0_rA0_8f_v3` | 1 | 1 | 144 (static) |
| `s2_run_6f_nc.constprop.0` | 1 | 1 | 96 (static) |
| `s2_run_8f_nc.isra.0` | 1 | 1 | 96 (static) |
| `test_verified_good_pair` | 1 | 1 | 96 (static) |
| `u1_ripple_dec` | 1 | 1 | 8 (static) |
| `u1_ripple_inc` | 1 | 1 | 8 (static) |
| `appB_v3_selftest` | 1 | 0 | 88 (static) |
| `appC_v3_verify` | 1 | 0 | 776 (static) |
| `find_sha256_r39_collision` | 1 | 0 | 160 (dynamic,bounded) |

### 4.3 Unified Static Memory (`readelf -SW unified.o` + `.ci/.su` Worst-Case Stack)

| Section | Size (B) | Align | Aligned End (B) |
|---|---:|---:|---:|
| `.note.gnu.property` | 32 | 8 | 32 |
| `.text` | 841,502 | 1 | 841,534 |
| `.rodata` | 728 | 32 | 842,264 |
| `.rodata.cst16` | 224 | 16 | 842,496 |
| `.eh_frame` | 22,124 | 8 | 864,620 |
| `.data` | 0 | 1 | 864,620 |
| `.bss` | 7,376 | 32 | 872,016 |

- **Aligned `ALLOC`:** `872,016 B`. **Worst-case stack:** `1,512 B` (`find_sha256_r39_collision(160) -> run_r39_hit7_online_window(192) -> flush_batch_hit7(192) -> s15_yb_hit_cb(16) -> handle_true_claw(160) -> s2_run_8f_nc.isra(96) -> s2_eval_f0_rA0_8f_v3(144) -> ev8f_a0_00000(56) -> wi_batch_8f_a0_0000(240) -> stage3_check_y(104) -> test_verified_good_pair(96) -> compress39_ver_reg(56)`). **Non-static `.su`:** `handle_true_claw = 160 B (dynamic,bounded)`, `find_sha256_r39_collision = 160 B (dynamic,bounded)`. **ABI pad:** `288 B`.
- **Total RAM:** **`873,816 B <= 1,048,576 B`** (`+174,760 B` headroom -> `memory_log2_bytes = 20`, `mib-floor-log2-v1` penalty `0`).

## 5. Stage Architecture, `s15_ybucket48`, and Unit/Differential Parity

- **Stage-1 / Stage-1.5 (`s15_ybucket48.c`):** `F0_48_all` has `48` distinct cosets mod `2^31` (`24` at `lo11=0x183`, `24` at `lo11=0x203`, `(f0 & 0x3f)==3`). `Y0..Y4` are invariant across all `48` cosets (`s3b` circuit: `403 AND, 792 XOR rows, 223 OR = 1,418 ops`, `k=5` branch-kill `32 -> 24` live). `gray24_inl` traverses all `48` cosets with exact `b<2` borrow symmetry (`767 g/lane`, `166` ifs). `s15_yb_core_0..31` (`K_f=2`) and `s15_yb_dispatch_step` (`K_f=1`) are billed under **`TOT_PARANOID`**: `2g/if` across all S3b ifs (`+4,955 g/cl`), `res_9g` including `S15_YB_ABORTED()` (`L3218`/`L59618`), plus full static `31*3g = 93g` dispatch tree per resume (`+2,771 g/cl`).
- **Stage-2 (`S_C+ rA0_6 v5`) & Stage-3 (`stage3_check_y`):** `10` streams (`36,864 chk/cl`, `6` `k0A`/`k0B` cross-twin dedup buckets, `s2_f10_pair_gates` `1,024/1,024` equivalence probes incl. `br27=1`, `4,096` valid `b6=1` leaves / `4,096` excluded `b6=0` leaves, `0` misses). `S3c` (`drain_limb * 8,503 = +377 g/cl`) is included unconditionally in `TOT_PARANOID`.
- **ASan/UBSan unit parity (`w15b_sealed_stats.json`, all `fails = 0`):** `s1 = 262,144/262,144 (4,124 hits)`; `ctz32_blsr32 = 2,080/2,080`; `s2_22_streams = 394,816 chk (98,557 f0, 1,163 j9, dv1=222), f0/wi/f10_fails=0`; `gray48 = 3,072/3,072`; `wit0_e2e: f9=1 y_match=1 kh=0xe5 fib_lo11=0x183 w11_tier=4 e7_in_S3_tree=1`; `s3_all12_k22: b6_1_leaves=4,096 sc_leaves=1,536 misses=0 live_12k22_misses=0`; `sfs0_full39: dm_eq=1 f8=1 f9=1 f10=1 tier=1 r18_s18=1 tv_found=1`; `drv_dump: nt=144 fails=0`.
- **16-SW Differential Parity (`seeds 101..116`, `W_CV = 4,096`, `cv.done=0 && HTC_DONE=0` test harness on `/dev/shm/w15b_par/`):** **`34/37` columns are literally `0/16` diffs** (all of `seed, w_t1, max_s18, s2y, g1..g5, aborts, s0_cv, s1_slw, push_pair, roll_bp, flush, drain_any, d19, f9_ok, claw, s2_pair, s2_dr_fb, wi_s3..wi_s8, f10_chk, f10_twin, s3_kap, s3_node, s3_f8, tv_call, tv_hit`). The sole `3` differing columns (`f10`, `f10_ok`, `fnv64` which hashes `f10_hit`) have mean `dc - fp = +158.125/SW` (ratio `1.000120`, sum `+2,530` vs `fp_g1_sum = 3,827`): `r39_hit7_dc.c:2018-2019` conservatively increments `f10_ok`/`CNT_F10_HIT` for both `_ok10` and `_ok10t` *before* `stage3_check_y()`, whereas `fast_panel_hit7.c:571-576` skips `tw=1` when `tw=0` hits Tier-1 (`s3_done=1`). Thus `r39_hit7_dc.c` is strictly conservative (over-counts `f10_ok`). Real sources retain `cv.done`/`HTC_DONE`.

## 6. Certified `W14` GPU Panel (`2,048 x 340,000 = 696.32M` CVs)

- **Source & Integrity:** `fast_panel_hit7.cu` (RTX 2080 `sm_75`, `0 B` spill on all `16/16` shards, `seeds 40001..42048`, `dupes=0`, `missing_or_nan=0`, `aborts=0`, `g2=0`, `g3=0`, `tv_hit=0`, `max_wt1_exact_vs_csv_diff = 3.33e-7`). Cold `2x` determinism verified on `s00` (`40001..40128`) and `s15` (`41921..42048`) with `H1 == H2`; all 16 shard SHA-256s in manifest `93ab5284387704c07509bbc15bb6a6a24361d43b5fa7e559f854e77117776726`.
- **Exact `T1`-weighted yield:** `W_mean = 27915.729277343750`, `W_sd = 145.439539108973`, `Fano = 0.757732650510`, `min = 27422.92`, `max = 28351.386667`, `Z_WT = 0.00729587 +/- 8.8e-07` (`99% LCB = 0.0072936`, `+0.1474%` vs analytical `0.00728513`, `-1.3998%` vs S_C exact joint `0.00739944`). `cl_per_cv = 11.253645`.
- **Exact `MP-EB(M=16, delta=0.01, B=40,000)` (unrounded 100-digit Decimal from raw CSV):** `ln(2M/delta) = ln(3200) = 8.070906088788`, `var_term = 12.912004189606`, `range_term = 367.994415381956`, **`W_LCB = 27534.822857772189`**, **`G_WIN = 4,413,108,318,378,038`**. *(Note: `w14_summary.json` displays `W_LCB_6dp = 27534.822858` rounded up by `2.28e-7`, yielding `4,413,108,318,341,525`; this package uses the exact unrounded `W_LCB`, which is `+36,513` SWs strictly more conservative.)*
- **Joint `G1+G4+G5` and `max_s18` bounds:** `G1+G4+G5` mean `35,938.6938`, sd `179.9735`, max `36,452`, `15σ` ceil **`38,639 <= 40,000`** (`ov_exact = 2^-70.224790 < 2^-70`). `max_s18` mean `1.0571`, sd `0.9964`, max **`5`**, `15σ` ceil **`17`** (`ov_exact = 2^-92.612830`). `B = 40,000` ceiling has `ov_exact = 7.767841302466e-22 = 2^-70.124904 < 2^-70` (`B_max = 41,769` for `< 2^-70`).

### 6.1 Complete `W14` `15σ` Per-Counter Cap Table (`W_CV_WIN = 340,000`)

| Counter | Mean | SD | `15σ` Ceil | `15σ` Margin |
|---|---:|---:|---:|---:|
| `s0_cv` | 340,000.00 | 0.00 | 340,000 | 0.000% |
| `s1_slw` | 65,449.07 | 223.17 | 68,797 | 5.115% |
| `push_pair` | 5,440,066.82 | 1,516.69 | 5,462,818 | 0.418% |
| `roll_bp` | 127,515.63 | 35.41 | 128,047 | 0.417% |
| `flush` | 42,505.70 | 11.80 | 42,683 | 0.417% |
| `d19` | 8,160,137.63 | 3,654.52 | 8,214,956 | 0.672% |
| `f9_ok` | 4,050,122.79 | 2,304.70 | 4,084,694 | 0.854% |
| `claw` | 3,826,239.24 | 2,479.59 | 3,863,434 | 0.972% |
| `s2_pair` | 1,456,615,271.36 | 971,107.66 | 1,471,181,887 | 1.000% |
| `s2_dr_fb` | 85,680,914.28 | 125,069.44 | 87,556,956 | 2.190% |
| `s2y` | 35,095,456,160.41 | 23,161,406.42 | 35,442,877,257 | 0.990% |
| `wi_s3` | 26,321,595,605.78 | 17,371,492.66 | 26,582,167,996 | 0.990% |
| `wi_s4` | 13,160,796,826.59 | 8,685,015.68 | 13,291,072,062 | 0.990% |
| `wi_s5` | 6,580,400,341.33 | 4,343,311.02 | 6,645,550,007 | 0.990% |
| `wi_s6` | 3,290,197,300.84 | 2,173,229.13 | 3,322,795,738 | 0.991% |
| `wi_s7` | 1,645,092,219.70 | 1,086,318.49 | 1,661,386,998 | 0.991% |
| `wi_s8` | 822,544,875.36 | 543,255.62 | 830,693,710 | 0.991% |
| `f10_ok` | 102,805,115.93 | 68,862.67 | 103,838,056 | 1.005% |
| `s3_kap` | 68,534,454.64 | 45,965.10 | 69,223,932 | 1.006% |
| `s3_node` | 194,757,743.17 | 143,282.89 | 196,906,987 | 1.104% |
| `s3_f8` | 376,799.48 | 1,708.69 | 402,430 | 6.802% |
| `g1` | 18,785.17 | 132.42 | 20,772 | 10.577% |
| `g2` | 0.00 | 0.00 | 0 | exact |
| `g3` | 0.00 | 0.00 | 0 | exact |
| `g4` | 12,352.65 | 110.45 | 14,010 | 13.417% |
| `g5` | 4,800.87 | 67.18 | 5,809 | 20.999% |
| `max_s18` | 1.06 | 1.00 | 17 | 1508.173% |
| `tv_call` | 1.06 | 1.00 | 17 | 1508.173% |
| `tv_hit` | 0.00 | 0.00 | 0 | exact |

## 7. Sealed `w15b` Pilot (`4 x 4,096 = 16,384` CVs, `TOT_PARANOID`) and `15σ` Margin Reconciliation

Live `-O3` instrumented run (`seeds 101..104`, `dt = 150.99 s`, `aborts=0`, `cap_ok=1`, `z_true = 0.00728513`, `live_z = 0.007269`, `cl/CV = 11.2672`). Per-claw `TOT_PARANOID = 1,114,941` g/cl (`+8,103 g/cl` above `TOT_tight = 1,106,838` g/cl; note `1 g/cl` rounding from integer table display absorbed into `s3b_ybucket_2g_stat93`).

| Component Group | Exact Breakdown (`w15b_sealed_stats.json`) | g/cl | `cl_15 * g/cl` (`cl_15 = 3,867,734`) |
|---|---|---:|---:|
| `fe_s0_s1_hw_push_ru5` | `S0 1,363 + S1 4,122 + Hw 5,958 + Push 10,673 + RU5_F9 10,681` | 32,797 | 126,850,071,998 |
| `s3b_ybucket_2g_stat93` | `s3b_tot_2g 79,122 + stat93_add_2g 2,771` (incl. `res_9g`, `s3b_cap_2g`, `K_f=2`, `2g/if`, `93g/res`) | 81,893 | 316,740,340,462 |
| `s3c_drain_limb` | `drain_limb * 8,503` (unconditionally billed) | 377 | 1,458,135,718 |
| `s2_cf_ev_evmux_pd` | `cf 43,463 + ev 397,944 + ev_mux 72,990 (cnot8) + pd 8,533` | 522,930 | 2,022,554,140,620 |
| `s2_wi_f10_x1s_mux` | `wi 235,785 + f10 22,805 (maj 6,557) + x1s 45,404 + mux 32,017 (3W)` | 336,011 | 1,299,601,169,074 |
| `s2_cap_kf` | `cap 19,297 + kf 11,998 (sc_sh 328, s3b_kf 408, stage3 64+16, htc 2)` | 31,295 | 121,040,735,530 |
| `s2_cfg_we_s3` | `d123 81,010 + we 9 + fe_s3_1g 210 + S3_exact 28,409` | 109,638 | 424,050,620,292 |
| **Subtotal (`TOT_PARANOID`)** | `TOT_tight 1,106,838 + S3c 377 + 2g_delta 4,955 + stat93_add 2,771` | **1,114,941** | **4,312,295,213,694** |

### 7.1 `15σ` `CAP_S3B_C2..C6` Ripple Margin (`2g/inc`, scaled from `w15b` pilot `16,384` -> `340,000` CV)

| Counter | Mean at `W_CV=340,000` | `15σ` Cap | `2g/inc` Ovh vs Mean (g/SW) |
|---|---:|---:|---:|
| `s3b_c2` | 2735166710.21 | 2,735,951,193 | 1,568,966 |
| `s3b_c3` | 1367555163.57 | 1,368,109,871 | 1,109,415 |
| `s3b_c4` | 683763242.19 | 684,155,476 | 784,468 |
| `s3b_c5` | 341864895.02 | 342,142,239 | 554,688 |
| `s3b_c6` | 81435229.49 | 81,570,592 | 270,726 |

- **Sum `s3b_cap_15s_ovh`:** **`4,288,262` g/SW**.
- **Extra `W14` `15σ` tail buffers above `cl_15 / cl_m = +1.084%`:** `extra_s1_slw = 33,771,014` (covers `CAP_S1_SLW = 68,797`, `+5.115%` margin, at `12,801 g/hit`); `extra_s3_f8 = 43,088,440` (covers `CAP_S3_F8 = 402,430`, `+6.802%` margin, at `2,000 g/f8`); `extra_tv17 = 2,284,698` (covers `max_s18 = 17` full 39R double compressions `2*67,133 + 128` each). *(Note: `s2_dr_fb` `+2.190%`, `s3_node` `+1.104%`, `g1/g4/g5` are already dominated by `extra_tv17` / conservative `K_f` overbills: `stage3_check_y` double-bills `K_f=64` + legacy `K_f=16`, `handle_true_claw` bills `36x`, and `select*` overbills 4b/2b/1b constants at `96g`.)*

## 8. Gate Ledger Exact Decomposition (`hashsmash-gate-ledger-v3`)

### 8.1 Online Target Compressions, `F-cost-002` Randomness Oracle, and Per-SW `B_win`

- **Target compressions (`H`):** `64` complete SHA-256 r39 compressions per SW (`64 * 67,133 = 4,296,512` g/SW, `T_FIXED`), total **`64 * G_WIN = 282,438,932,376,194,432`** compressions = **`18,960,972,847,211,060,803,456` g**.
- **`F-cost-002` (`independent-uniform-random256`):** `r39_hit7_dc.c:3348-3349` calls `independent_uniform_random256` **twice per CV** inside the `do { ... } while (!S1_LASTCV)` window loop — i.e., `<= 2 * W_CV_WIN = 680,000` draws/SW, total **`<= 3,000,913,656,497,065,840,000` draws**. Per `scoring-policies/hashsmash-gate-ledger-scoring-v2.json` line 46 (`old_word_ram_primitive_caps`), independent uniform random words cost **`0` gates/draw**.
- **`B_win` total:** `4,312,382,942,620` g/SW = `T_FIXED (4,296,512) + cl_15 * TOT_PARANOID (4,312,295,213,694) + s3b_cap_15s_ovh (4,288,262) + extra_s1_slw (33,771,014) + extra_s3_f8 (43,088,440) + extra_tv17 (2,284,698)`.
- **Total online work (`G_WIN * B_win`):** `4,413,108,318,378,038 * 4,312,382,942,620 = 19,031,013,036,107,883,336,022,179,560` g.

### 8.2 Offline Preprocessing (`B_pre`), `c2d030e4` 6-Row Check, and `EXIT_G`

- **`b_pre_core_3b934ddb`:** **`233,489,716,147,583,165,325,687,552` g** (inherited unchanged from `3b934ddb` / `edcab82f` offline search, table construction, and `appC_v3` `CAP_DISC_STEPS = 2^50` verifier).
- **`c2d030e4_found_output_serial_6rows`:** **`+3,483,328` g** (regression fix for rejected `c2d030e4-797a-4b31-9aec-b6a3e80dc676`, `"cap [found_output_serial_stores]: 256 caller-output byte dereferences"`), covering all `6` companion rows (`found_output_serial_ea_add`, `found_output_serial_bounds`, `found_output_serial_shift`, `found_output_serial_mask_and`, `found_output_serial_merge_or`, `found_output_serial_ctrl`) inherited verbatim from `edcab82f`.
- **Total `B_pre`:** `233,489,716,147,583,165,325,687,552 + 3,483,328 =` **`233,489,716,147,583,165,329,170,880` g** (`preprocessing_log2 = 71.743278216059`).
- **`exit_output_serial` (`EXIT_G`):** **`4,546` g** (final 256-byte collision output serialization, charged once).

### 8.3 Exact Final Score Verification

- **`B_total`:** `19,031,013,036,107,883,336,022,179,560 + 4,546 + 233,489,716,147,583,165,329,170,880 =` **`19,264,502,752,255,466,501,351,354,986` g**.
- **`D_39`:** **`59,073` g/canonical-complete-hash-equivalent**.
- **`time_log2 = ceil_12(log2(B_total / D_39))`:** **`78.109720344956`** (exact: `78.1097203449555275`).
- **`memory_log2_bytes`:** **`20`** (`873,816 <= 1,048,576 B`, `normalized_time_memory_log2 = 78.109720344956`).
- **Margin vs live R39 #1 (`edcab82f = 78.299447516848`):** **`-0.189727171892 b`** (`2^0.189727x` faster).

## 9. Limitations and Explicit Heuristics (`H1..H7`)

All seven score-critical heuristics match `claim.json` and update sensitivity bounds to `B_win = 4,312,382,942,620` and `W14` (`n=2,048`, `W_CV=340,000`, `O=18`).

### H1 — Stage Factorization & SFS-to-Fixed-IV Transfer
- Statement: Online Stage-1/1.5/2/3 filters preserve the exact `Hit7_EL8SWAP` differential trail from standard IV with `Z_WT` transferring across random chaining values `C39_CV_IN0/1`.
- Evidence: `W14` `696.32M` CV panel (`Z_WT = 0.00729587`, `+0.1474%` vs `0.00728513`, `-1.3998%` vs S_C exact `0.00739944`), `8/8` SFS + `16/16` std-IV witnesses, `0/394,816` Stage-2 fails.
- Sensitivity (`Z_WT`): exact S_C `0.00739944 -> 78.089355803350`, W14 mean `0.00729587 -> 78.109719555905`, W14 99% LCB `0.00729360 -> 78.110169194346`, analytical `0.00728513 -> 78.111848188602`.

### H2 — 4-Plane `W_9` & Stage-2/3 Independence
- Statement: Stage-2 `10`-stream `u_ref`/`z_ref` caching and `4`-plane `W_9` filtering retain all valid Hit7 pairs without correlation loss.
- Evidence: `test_s2_sc_v3_parity` (`394,816` checks, `0` fails), `test_s3_all10_k22_leaves` (`4,096` `b6=1` leaves, `0` misses), `W14` `g1=18,785.17`, `g4=12,352.65`, `g5=4,800.87` (`g2=g3=0`).
- Limitation: Non-exhaustive beyond `696.32M` CVs; residual correlation shifts `Z_WT` (bounded by H1/H4).

### H3 — `R26` 16-Class Tier Weighting
- Statement: `T1`-equivalent yield weights (`9,830,400 / 8,388,608 / 5,652,480 / 5,636,096 / 4,194,304` over `2^32`) transfer from exact Step 26 DP to random online hits.
- Evidence: `verify_hit7_tail_o18.py` verifies `sum = 95,485,952` and `ds0 + ds1 == 0 mod 2^32` across all `16` classes; `W14` observes `T1=52.27%`, `T4=34.37%`, `T5=13.36%`.
- Limitation: `T2`/`T3` did not fire in `W14` (conservative: `T2`/`T3` carry lower weight than `T1`, while `T1/T4/T5` match exact DP).

### H4 — `2,048`-SW `MP-EB(M=16, delta=0.01, B=40,000)` Yield LCB
- Statement: Empirical-Bernstein lower confidence bound over `n=2,048` independent `W_CV=340,000` SWs lower-bounds the per-SW `T1`-equivalent yield `E[W_T1]`.
- Sensitivity to Bonferroni multiplicity `M` (`delta=0.01`, `B=40,000`): `M=16 -> 78.109720344956` (`W_LCB=27534.822858`), `M=256 -> 78.116385789536`, `M=4,096 -> 78.123069878890`, `M=65,536 -> 78.129776591803`.
- Sensitivity to cap ceiling `B` (`M=16`): `B=40,000 -> 78.109720344956` (`ov=2^-70.124904`), `G145_15=38,639 -> 78.109072403459` (`ov=2^-70.224790`), `W_15=30,098 -> 78.105013017790` (`ov=2^-70.945581`), `max_s18_15=17 -> 78.090808537571` (`ov=2^-92.612830`).

### H5 — Offline Advice Construction Cost (`B_pre`)
- Statement: `B_pre = 233,489,716,147,583,165,329,170,880` (`preprocessing_log2 = 71.743278216059`, incl. `+3,483,328` `c2d030e4` 6-row delta) upper-bounds the offline trail/advice generation and verification (`appC_v3` `CAP_DISC_STEPS = 2^50 << 2^71.74`).
- Limitation: Inherited from `edcab82f`/`3b934ddb`; `O=18` adds `2` octets (`+8 B`, `248 B <= 512 B`) derived by the same bounded `S17*` search.

### H6 — Fixed-Horizon `LCB` Validity & `w15b` Sample-to-`15σ` Scaling
- Statement: Scaling `w15b` `4x4,096` per-claw `TOT_PARANOID` (`1,114,941` g/cl) by `cl_15 = 3,867,734` plus `15σ` `CAP_S3B_C2..C6` (`+4,288,262`) and W14 excess-margin buffers (`+79,144,152`) safely upper-bounds `B_win` across `G_WIN = 4,413,108,318,378,038` SWs.
- Evidence: `16/16` SW `34/37`-col zero-diff parity (`f10_ok` `+158.125/SW` strictly conservative), `w14` `2,048`-SW `cap_15s_table`, `TOT_PARANOID` covers `2g/if` + `res_9g` + `STAT93_RES` + `S3c` + `3W` `select*` + `K_f=2` `sc_sh`/`yb_core` + `K_f=64+16` `stage3`.
- Limitation: Per-claw gate rates come from `16,384` CVs (`bench_r39_hit7.c`), while claw/counter distributions come from `696.32M` CVs (`W14`). Full `15σ` union across `G_WIN` carries residual rare-branch risk beyond `15σ` (mitigated by `TOT_PARANOID` and `3` explicit tail buffers; `B_win` headroom vs `TOT_tight` is `+1.9%`).

### H7 — Within-Window Overlap Dependence (`ov_exact < 2^-70`)
- Statement: Distinct-target `P5a_T1` candidate collisions within a `B<=40,000` window overlap with probability `<= C(B,2) * 2^P_MAX_O18 * 2^-32 = 7.767841302466e-22 = 2^-70.124904 < 2^-70` (exact `G1+G4+G5` `15σ = 38,639` gives `2^-70.224790`; `max_s18` `15σ = 17` gives `2^-92.612830`).
- Sensitivity (`k * G_WIN * ov_exact(40,000)` union loss): `100x -> loss 3.431935e-4, tl2=78.111342075200`; `1,000x -> loss 3.467568e-3, tl2=78.126064459840`; `10,000x -> loss 3.884336e-2, tl2=78.287951853319`. Catastrophic `15`-bit tail loss (`G_WIN * 2^15`): `tl2 = 93.092128296395` (generic `2^128 / D_39` = `112.149788739907`).

## 10. Attribution & Lineage (`dependencies.json`, `13` UUIDs)

Builds directly on `edcab82f-46ae-4d16-b3fa-34f564939996` (`R39_E4_H941_3G`, `78.299448`, `geeknik`), `3b934ddb-5219-4cca-82a4-56a586dbb084` (`H942`, `78.405470`, `0xplemonade`), `fb964b9d-e4a9-4baf-abed-45a01c596a20` (`R39_E4_H941`, `Jbenisek`), `84018dea-2af2-4a46-8bac-e3932328cf1c` (`H941`), `4548604a-a97c-4d57-818b-afb1aa68a239` (`R39_E2c`), `ea13f109-dde5-4670-a034-75b934d2f88c` (`R39_E2`), `9ddc04aa-7c1f-463b-8b15-431adbfd1760` (`H940`), `376af958-8c7b-411f-a39b-9c78d01d8edd` (`H939`), `62651474-1604-4484-81e5-bb2e66605a94` (`D24r`), `586ab846-3751-420b-8370-5c3bdcceec5c` (`D16`), `91f76fda-ebd8-47cc-8e31-7b9231d5bc18` (`H932`), `ef0e26f8-c821-488c-9326-8eaf0b223028` (`dariolina`), and `e4d076e9-1cf8-4540-ba4d-7dd6e8f84c2b` (`cfg_decision_cell_3g` origin). `c2d030e4-797a-4b31-9aec-b6a3e80dc676` (`rejected`) is cited strictly as regression rationale, NOT as a dependency.
