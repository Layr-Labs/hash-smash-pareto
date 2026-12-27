# Two-Phase `R41#06` Joint `(W[15] LSB-Echelon) x (Br1 BitWave)` + `25b-CG` Floating-`W[16]` + `M <= 48` Register-Bitmap Ordinary Collision Attack on 41-Round SHA-256

- **Target Profile:** `sha256-r41-prefix-v1` (unmodified 41-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with Block-3 `PAD3` for bit length `1024`).
- **Cost Model:** `collision-gates-v3 / hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_41 = 62,927`, `N_41 = 70,987`, single processor, work summed over both phases).
- **Summary Cost Bounds:** `time_log2 = 119.441963641119` (engine-computed exact value matching `gate-ledger.json` and `claim.json`), `preprocessing_log2 = 118.391926728597`, `online_log2 = 118.490323141263`, **`memory_log2_bytes = 19`** (unified peak `508,767 + 8,192 = 516,959 B <= 524,288 B`, `7,329 B` headroom), `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Upstream Basis:** Builds directly on the published `R41#06` (`b = 31`, `p = 5`, `K = 26`, `dW[6] = 0`) single-sheet `Br1` + `25b-CG` Floating-`W[16]` Route B attack (`a15e0af4`, `123.924736 g`, `memory_log2_bytes = 20`).
- **Fresh-Coin Cap-Loss Budget (ALL Phase-1 + Phase-2 caps):** `A4a` pairwise-`H1` Markov `1.786e-05` + `BM512_FP` worst-case `B=48` pairwise-`H1` Cantelli `2.074e-05` + `CAP_F5_F16` `4.713e-14` + `CAP_G1` `1.701e-22` + `H11` `P(Pois(20.50) > 48) = 6.518e-08` + `H10` cumulative hitting-window loss `4.216e-06` = **`4.289e-05 < EPS_CAP_TOTAL = 5.000e-05`** (zero UCB `alpha` mixed into `EPS_CAP_TOTAL`).

## 1. Algorithmic Advance: Joint `(W[15] LSB-Echelon) x (Br1 BitWave)` Tree Pruning

This submission provides one unified freestanding C99 program `r41_routeb_v6_attack()` (`r41_routeb_v6.c`, `138,707` bytes, SHA-256 `f294997e74a36cb37da5d6eda4e5466d601cb890c25dd9b39d203a6e4065e7e5`) with crystal header `r41_routeb_crystal.h` (`6,058` bytes, SHA-256 `648623495a608fef60dba78072986e168202ca2bd4c48f548ccbab78dedfe257`), compiling cleanly with `gcc -std=c99 -O2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -fstack-usage -c` (`nm -u`: `independent_uniform_random256` only; zero libc; zero dynamic memory; zero recursion; zero variable shifts; zero signed integers; zero pointer-to-RAM parameters).

1. **Algebraic Invariance in `W[15]`:** Inside `phase1_run_window()`, every back-solved state word from `u0..u5` down to `rhs14`, `AL8/AR8`, `EL12/ER12`, `T1_11_L/R`, `c_el10/c_er10`, and `c_t10L/R` is independent of `W[15]`. Moreover, `W[15]` enters `eq14(W[14])` strictly via modular additions/subtractions, `CH`, and `MAJ` with zero right-shifts or rotations, so bits `0..b` of `eq14` depend only on bits `0..b` of `W[15]`.
2. **LSB-Echelon `F_15_full` Affine Sheet & Masked Pivot Lookup:** On `R41#06`, the joint schedule condition `ds0(w15, dW15) == -dW14 && ds1(w15, dW15) == DK - dW10` contains a `dim = 15` (`|S| = 32,768`) `GF(2)` affine sheet (`w0 = 0x10225014`, LSB-echelon pivot bits `[0,1,3,5,6,7,8,9,10,11,13,18,22,24,30]`). A zero-gate rotated 1-bit pivot mask (`R41_F15_PIV_MASK = 0x41442febu`) and multi-bit mask (`R41_F15_MULTI_MASK = 0x01002541u`) dispatch the 9 single-bit pivots directly to `bit_rot` (`rl32(1u, b)`) and `vec_rot = 1u`, evaluating the 6-ternary `R41_F15_MULTI_VEC_AT_BIT(b)` / `R41_F15_MULTI_VEC_ROT_AT_BIT(b)` macros strictly on the 6 multi-bit pivots `{0,6,8,10,13,24}`.
3. **Program-Enforced Phase-1 Block & `g_r14_buf` Caps:** All six Phase-1 block limits (`P1_CAP_W15_STEPS_BLK = 2,600,000,000`, `P1_CAP_W15_OPEN_BLK = 1,150,000,000`, `P1_CAP_W15_POPS_BLK = 420,000,000`, `P1_CAP_EQ14_BLK = 3,300,000`, `P1_CAP_F14_BLK = 2,048,000`, `P1_CAP_DFS_BLK = 500,000,000`) are explicitly enforced in C99 per `2^24`-outer block (`16` blocks per `2^43`-eff-trial window). In `p1_process_eq14_hit()`, `r14_cap = min(P1_OUT_CAP_R14, P1_CAP_F14_BLK - g_p1_f14_blk, P1_CAP_F14_OUTER - g_p1_f14_oi)` returns `0u` immediately when zero and is passed into `extract_f14_affine()`, bounding BOTH writes AND reads of `g_r14_buf` strictly by `P1_CAP_F14_BLK` per block.
4. **Phase-2 `M = 48` + `g_c_WL_15` + 512-Bit Register Bitmap (`mem_log2_bytes = 19`):** Phase 2 adds one dedicated 64-word (`ab = 6`) SoA bank `g_c_WL_15[64]` (`+2 KiB`), retains up to `R41_MAX_CORES = 48` pairwise-distinct `CV_1[0]` targets (`lam_LCB = 20.500000`, `P(Pois > 48) = 6.52e-08`), preloads `ta0..ta47` into scalar registers once per 65,536-draw window (reusing them directly via `bm512_insert` so `g_c_A40` is read only `48` times, zero extra `ab = 6` reads), and gates `CHK_CORE` behind a register-only zero-variable-shift 512-bit `A40` bitmap (`R41_BM_BITS = 512`, `R41_CAP_BM_FP = 22,528`, worst-case `B = 48` pure pairwise-`H1` Cantelli `= 2.074e-05`, zero addressed-memory reads in `A3_sweep_r15_40`). With `R41_CAP_A40 = 41`, `R41_CAP_F5_F16 = 2`, `R41_CAP_G1 = 3`, unified peak memory stays `516,959 B <= 524,288 B` (`memory_log2_bytes = 19`).
5. **Unchanged `25b-CG` `k6` & Fresh `2,880`-Core `F_15_full` Verification:** Because `w15 in F_15_full` satisfies the exact `R41#06` schedule equations entering `S_17` and `W[17..31]`, all `64/64` `k6` `w16` words remain valid on every core (`non_apm = 0`). A fresh `2,880`-core (`3` cohorts x `960`) same-core joint `(R(c), p_fl(c), p_pin(c))` panel varying `w15` uniformly over `F_15_full` and `w13` over the 32 `F_13` constants (with `WL[7..12], WL[14], WL[5]` fixed to the `R41#06` template words; see Section 5.3) confirms `bad_vld = 0`, `non_apm = 0`, `bad0 = 0`, `biject_err = 0`, `bad_s41 = 0`, `bad_w15 = 0`, `p_os99_1f = 0.420000 >> 0.39`, and `p_eb99_1f (B_g = 1.0) = 0.469635 >> 0.39`.

## 2. Exact `R41#06` Differential Path & Exhaustive Schedule Fibers

Verbatim unmodified 41-round FIPS-180-4 `R41#06` cancellation replay (re-verified in `experiments/verify_r41_v6_fips_and_r16.py`):
```text
  ML[0..15]: be888bcd 60df6c7f 725580a5 5c8b7df7 6c0ca3f5 3a09687c ed180f26 a73cbf81 300684ed e3af1660 ce929a26 8df3f981 4a4e6110 8f387479 79ff8282 956a1434
  MR[0..15]: be888bcd 60df6c7f 725580a5 5c8b7df7 6c0ca3f5 bb5da9fc ed180f26 cb8d7ab4 6f071cd0 3b1ef8f0 8e911667 99f7b329 4a2e3110 b000851b f8ab4102 9f681434
  W[16]^L = fd0c39ad (dW[16] = eeffe000), W[17]^L = 9cb2d0c2 (dW[17] = 80000000), dW[18..25] = 0, dW[26] = 80000000, dW[27..40] = 0
  S_18: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=18 dW=0 -> dA_19=80000000 dE_19=0
  S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=26 dW=80000000 -> S_27^L == S_27^R == ... -> S_41^L == S_41^R
```
Exact `2^32`/`2^64` schedule fiber cardinalities (`R41#06`): online `|F_5| = 18,112`, `|F_16^(R41)| = 131,072 = 2^17`, reference `|1q-SG(W[17])| = 190,464`, `|F_26| = 2^29`; Phase-1 `|Br1| = 8,192`, `|(Br1, F_10)| = 92,637,312`, `|F_13| = 32`, `|F_12| = 2,485,568`, `|F_11| = 135,424` (5-fiber sum `90.242642 b`); `F_15_full` LSB-echelon sheet `dim = 15`, `|S| = 32,768` (2 sheets, total `32,896`).

## 3. Phase-1 Per-Window Gate Matrix (`P1_WIN_EFF = 2^43`, `P1_G_WIN = 25293271172042545902719845`)

[LEDGER-CITE:SITE_TABLE_P1] Strict recursive AST Phase-1 worst-case bound (incl. all nested loops, `ds0_add`/`ds1_add`/`bw_step1`/`bw_stream_init`/`rol32_var_free`, loop headers, `D2_p1_eq14_prepost`, `D4_close_f13_glue`, full `D1b` `for_stp` + `w15_advance_bit`): **`123.328` gates/eff_trial (`0.001960 D_41/eff_trial`)**, `P_1 = 118.391927 log2 D_41`, total `1,084,808,843,979,417` gates/win.

| Site ID | Mult / `2^43` Win | Int Gates/Op | Mem Gates/Op | `dc` | `wb` (bits) | `cf`/Oracle | Total Gates / Win |
|---|---:|---:|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `20,742` | `0` | `160` | `4,224` | `3` | `33,897` |
| `D1a_outer_draw` | `268,435,456` | `17,315` | `0` | `12` | `1,024` | `521` | `5,622,112,190,464` |
| `D1b_w15_adv_1bw` | `41,600,000,000` | `11,450` | `0` | `10` | `192` | `0` | `501,529,600,000,000` |
| `D1b_w15_bw_extra` | `18,400,000,000` | `3,222` | `0` | `3` | `64` | `0` | `62,983,200,000,000` |
| `D1b_w15_stk` | `6,720,000,000` | `903` | `11,994` | `4` | `256` | `0` | `91,909,440,000,000` |
| `D1b_w15_align` | `6,720,000,000` | `13,760` | `0` | `5` | `736` | `0` | `107,405,760,000,000` |
| `D2_p1_eq14_prepost` | `52,800,000` | `5,473` | `0` | `8` | `128` | `806` | `353,073,600,000` |
| `D2a_ext14_fb` | `52,800,000` | `587,914` | `1,181,568` | `227` | `512` | `3` | `93,545,865,600,000` |
| `D2b_ext14_dfs` | `8,000,000,000` | `7,713` | `16,932` | `16` | `64` | `0` | `199,080,000,000,000` |
| `D2b_ext14_leaf_wr` | `32,768,000` | `0` | `12,542` | `1` | `32` | `0` | `414,220,288,000` |
| `D3_f13_gray32` | `32,768,000` | `55,295` | `12,192` | `44` | `1,152` | `3` | `2,329,083,904,000` |
| `D4_close_f13_glue` | `1` | `324,457,142` | `35,429,258,496` | `131,332` | `512` | `18` | `35,754,111,188` |
| `D5_close_eq12` | `6` | `25,637,669,746` | `77,528,295,296` | `17,432,834` | `8,389,632` | `5,270,607` | `619,492,218,282` |
| `D6_ext11` | `5` | `24,533,528,246` | `77,528,295,296` | `17,039,522` | `8,388,608` | `3,148` | `510,690,555,400` |
| `D6b_r10_cheq_f10` | `4` | `15,158,388,097` | `100,888,298,864` | `16,777,232` | `33,555,456` | `3` | `464,790,740,112` |
| `D7_stage3_s0_multi` | `9` | `374,628,421,530` | `991,210,799,492` | `319,029,248` | `587,202,560` | `1,190` | `12,317,021,258,724` |
| `D7b_r6_exists` | `64` | `2,972,958` | `9,514,464` | `2,048` | `4,096` | `3` | `800,374,848` |
| `D8_stage3_ch7` | `2` | `376,771,015,733` | `2,463,538,941,248` | `406,621,312` | `813,243,776` | `6` | `5,687,939,104,502` |

## 4. Phase-2 Per-Window Gate Matrix (`R41_G_WIN = 8335336122177781750028293898240`, `M <= 48`, `BM512`, `mem_log2_bytes = 19`)

[LEDGER-CITE:SITE_TABLE_P2] Strict recursive AST Phase-2 worst-case bound (incl. `bm512_insert` reusing `ta0..ta47`, `A3b` `+48x96g` `hit_m` select + `hit && n_a40 < 41`, full `A4a` wrapper + `confirm_candidate_r41` covering `A4b`/`A4c`, and `2 * R41_CAP_G1 * N_41` target compressions): **`53774.38` gates/draw (`0.854552 D_41/draw`)**, `P_2 = 118.490323 log2 D_41`, total `3,524,158,004` gates/win.

| Site ID | Mult / Win | Int Gates/Op | Mem Gates/Op | `dc` | `wb` (bits) | `cf`/Oracle | Total Gates / Win |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `1,958` | `0` | `4` | `128` | `3` | `2,357` |
| `A2_s15_hoist_preload` | `1` | `245,239` | `290,304` | `64` | `1,792` | `5,061,394` | `5,602,505` |
| `A3_sweep_r15_40` | `65,536` | `46,033` | `0` | `5` | `512` | `0` | `3,118,465,024` |
| `A3b_bm_fp_chk` | `22,528` | `17,015` | `0` | `49` | `64` | `0` | `390,950,912` |
| `A4a_confirm_bridge_wc` | `41` | `63,563` | `139,104` | `32` | `3,072` | `3` | `8,691,262` |
| `A5_compress41_disp` | `6` | `0` | `0` | `1` | `256` | `2,566` | `20,022` |

### 4.3 Addressed-Memory Bank Map, Zero Pointer-to-RAM Audit, & Per-Category Reconciliation

Every dynamically indexed array is a dedicated power-of-two 256-bit (32-byte) aligned `w256_u*_t` array (`_Static_assert(sizeof==32u)`): one element per physical word, zero packing, zero subword extraction/masking. Shared buffers `g_r12_r11_union[8192]` (`ab = 13`, `bank_bit` in `{0, 1}`) and `g_s3_w9_w8_union[16]` (`ab = 4`, `bank_bit` in `{0, 1}`) are indexed directly without pointer parameters. `bm512_insert(bm512_t, u32, u32)` passes/returns strictly by value on constant struct fields `w0..w7`.

[LEDGER-CITE:MEM_ALL] Addressed-memory bank domains (all 256-bit aligned, one element per physical word): `g_c_*[64]` (24 SoA banks, `ab=6`, `w=32`, domain `{0..63}`), `g_w15_stk_{w15,cb,cur}[16]` (`ab=4`, `w=32/64`, domain `{0..15}`), `g_r14_buf[128]` (`ab=7`, `w=32`, `{0..127}`, strictly bounded by `r14_cap <= min(P1_OUT_CAP_R14, P1_CAP_F14_BLK - g_p1_f14_blk, P1_CAP_F14_OUTER - g_p1_f14_oi)` for BOTH writes and reads), `g_r12_r11_union[8192]` (`ab=13`, `w=32`, `{0..8191}`), `g_s3_w9_w8_union[16]` (`ab=4`, `w=32`, `{0..15}`), `g_ext_{reach,valid}[64]` (`ab=6`, `w=64`, `{0..63}`), `g_ext_stk_su[64]` (`ab=6`, `w=8`, `{0..63}`), `g_f7_{be1..rm}[32]` (`ab=5`, `w=1`, `{0..31}`), `g_f7_{reach,valid}[1024]` (`ab=10`, `w=1`, `{0..1023}`), `g_f7_stk_{st,u,acc}[64]` (`ab=6`, `w=8/32`, `{0..63}`), `g_s3_{dw_hi..s0R_b}[16]` (`ab=4`, `w=8`, `{0..15}`), `g_s3_{dp,valid}[128]` (`ab=7`, `w=1`, `{0..127}`), `g_s3_stk_{st,u,acc}[64]` (`ab=6`, `w=8/32`, `{0..63}`).
[LEDGER-CITE:PTR_TARGET_AUDIT] Zero pointer-to-RAM parameters exist anywhere in `r41_routeb_v6.c`: `extract_f14_affine` (`K_f=1`), `extract_lsbeq_fiber` (`K_f=2`), `scan_ch_s0_all` (`K_f=2`), and `p1_process_eq14_hit` (`K_f=2`, scalar args, `cf = 806 g/call`) take zero pointer arguments (writing directly to `g_r14_buf`, `g_r12_r11_union[(bank_bit<<12)|cnt]`, `g_s3_w9_w8_union[(bank_bit<<3)|n_found]`, and static scalar `g_w15_o`/`g_p1_*`). `bm512_insert` (`K_f=48`, `W_a=576b`, `W_r=512b`, `cf = 48 * 105,424 = 5,060,352 g/win` billed explicitly in `A2_s15_hoist_preload`) passes/returns `bm512_t` strictly by value on constant fields `w0..w7`. `bitwave_lsb_exists_full` (`K_f=2`, `cf = 1,286 g/call` x `4,097 = 5,268,742 g/D5`) and `phase1_close_f13_survivor` (`K_f=1`, `cf = 18 g/win`) are billed explicitly in `D5_close_eq12` and `D4_close_f13_glue`. `verify_phase1_core_r41` (`K_f=1`) reads local scalars `S5[8], WL[16], WR[16]` and writes scalar `*out_CV1_0`. All `ALWAYS_INLINE` helpers (`sha256_round`, `store_u32_be`, `w15_outer_rot1`, `w15_outer_align`, `w15_advance_bit`, `rol32_var_free`, `ror32_var_free`) operate on scalar registers or constant byte offsets in `g_r41_out_m0/m1`.
[LEDGER-CITE:CIRCUIT_SPEC] Boolean circuits under `collision-gates-v3`: 2:1 MUX = 3g; w-bit conditional write-enable = `3*w` g; 1-hot branch/guard decode = 3g/site; call-frame mux `(K_f-1)*(3*W_a+W_r)+3*K_f`; `independent_uniform_random256` = 521g/call. Zero signed integer types (`0 int8/16/32/64_t`) and zero variable shifts (`objdump -d` verified empty).
[LEDGER-CITE:P1_DIRECT_SUM] Phase-1 per-window direct sum: `3 * 680725457434 (dc) + 3 * 16697645299072 (wb) + 182700026905 (cf+oracle) = 52317812296423` gates/win across `P1_G_WIN = 25293271172042545902719845` windows.
[LEDGER-CITE:P2_DIRECT_SUM] Phase-2 per-window direct sum: `3 * 1432938 (dc) + 3 * 35125632 (wb) + 5076916 (cf+oracle) = 114752626` gates/win across `R41_G_WIN = 8335336122177781750028293898240` windows.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] One-time entry/exit `r41_routeb_v6_attack()` (`459` g) + outer loop entry/exit boundaries (`1,343 + 1,122 = 2,465` g) = `2924` gates.
[LEDGER-CITE:WIDTH_PROMOTION_32] Every narrow `u8`/`u16` arithmetic/bitwise operation and every 1-bit `A40` comparison OR is conservatively billed at full 32-bit C-promoted width (`int32_*` rows in `gate-ledger.json`; zero narrow `int8`/`int16` rows).
[LEDGER-CITE:TARGET_COMP] `target_compressions = 6 * R41_G_WIN = 50012016733066690500169763389440` (`2 * R41_CAP_G1 = 6` calls/win of `compress41_reg` at `N_41 = 70,987` gates/compression).

**Exact Per-Category Counts (reconciling every `gate-ledger.json` row directly to Sections 3 and 4):**
[LEDGER-CITE:CAT_INT32_ADD] `int32_add` (unit=154g): P1/win=`310217714038` (D2b_ext14_dfs:128,000,000,000, D1b_w15_adv_1bw:124,800,000,000 ...); P2/win=`14451377` (A3_sweep_r15_40:14,417,920, A3b_bm_fp_chk:22,528 ...).
[LEDGER-CITE:CAT_INT32_AND] `int32_and` (unit=32g): P1/win=`5549939296095` (D1b_w15_adv_1bw:4,284,800,000,000, D1b_w15_bw_extra:441,600,000,000 ...); P2/win=`5370763` (A3_sweep_r15_40:4,259,840, A3b_bm_fp_chk:1,103,872 ...).
[LEDGER-CITE:CAT_INT32_EQUAL] `int32_equal` (unit=63g): P1/win=`499763099620` (D1b_w15_adv_1bw:416,000,000,000, D2b_ext14_dfs:48,000,000,000 ...); P2/win=`1147264` (A3b_bm_fp_chk:1,081,344, A3_sweep_r15_40:65,536 ...).
[LEDGER-CITE:CAT_INT32_NOT_EQUAL] `int32_not_equal` (unit=63g): P1/win=`86108` (D4_close_f13_glue:86,104, D8_stage3_ch7:4); P2/win=`615` (A4a_confirm_bridge_wc:615).
[LEDGER-CITE:CAT_INT32_OR] `int32_or` (unit=32g): P1/win=`2311264216820` (D1b_w15_adv_1bw:1,955,200,000,000, D1b_w15_bw_extra:202,400,000,000 ...); P2/win=`1150809` (A3b_bm_fp_chk:1,081,344, A3_sweep_r15_40:65,536 ...).
[LEDGER-CITE:CAT_INT32_SELECT] `int32_select` (unit=96g): P1/win=`1880986161064` (D1b_w15_align:907,200,000,000, D1b_w15_adv_1bw:832,000,000,000 ...); P2/win=`1736751` (A3b_bm_fp_chk:1,081,344, A3_sweep_r15_40:655,360 ...).
[LEDGER-CITE:CAT_INT32_SUBTRACT] `int32_subtract` (unit=154g): P1/win=`84526724000` (D2b_ext14_dfs:48,000,000,000, D1a_outer_draw:16,374,562,816 ...); P2/win=`1640` (A4a_confirm_bridge_wc:1,640).
[LEDGER-CITE:CAT_INT32_UNSIGNED_COMPARE] `int32_unsigned_compare` (unit=125g): P1/win=`223406348993` (D1b_w15_adv_1bw:124,800,000,000, D2b_ext14_dfs:56,000,000,000 ...); P2/win=`1235203` (A3b_bm_fp_chk:1,103,872, A3_sweep_r15_40:131,072 ...).
[LEDGER-CITE:CAT_INT32_XOR] `int32_xor` (unit=32g): P1/win=`2395241229716` (D1b_w15_adv_1bw:1,996,800,000,000, D1b_w15_bw_extra:202,400,000,000 ...); P2/win=`16786646` (A3_sweep_r15_40:16,777,216, A4a_confirm_bridge_wc:9,307 ...).
[LEDGER-CITE:CAT_INT64_ADD] `int64_add` (unit=314g): P1/win=`2` (D0_p1_win_ctrl:2); P2/win=`2` (A1_win_ctrl:2).
[LEDGER-CITE:CAT_INT64_AND] `int64_and` (unit=64g): P1/win=`455460649707` (D1b_w15_adv_1bw:332,800,000,000, D1b_w15_bw_extra:73,600,000,000 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_INT64_EQUAL] `int64_equal` (unit=127g): P1/win=`1742400365` (D2a_ext14_fb:1,742,400,000, D5_close_eq12:198 ...); P2/win=`2` (A1_win_ctrl:2).
[LEDGER-CITE:CAT_INT64_NOT_EQUAL] `int64_not_equal` (unit=127g): P1/win=`41600024582` (D1b_w15_adv_1bw:41,600,000,000, D5_close_eq12:24,582); P2/win=`0` (—).
[LEDGER-CITE:CAT_INT64_OR] `int64_or` (unit=64g): P1/win=`362338262016` (D1b_w15_adv_1bw:208,000,000,000, D1b_w15_bw_extra:110,400,000,000 ...); P2/win=`384` (A2_s15_hoist_preload:384).
[LEDGER-CITE:CAT_INT64_SELECT] `int64_select` (unit=192g): P1/win=`267039898624` (D1b_w15_adv_1bw:166,400,000,000, D1b_w15_bw_extra:73,600,000,000 ...); P2/win=`197328` (A3_sweep_r15_40:196,608, A2_s15_hoist_preload:720).
[LEDGER-CITE:CAT_INT64_UNSIGNED_COMPARE] `int64_unsigned_compare` (unit=253g): P1/win=`4` (D0_p1_win_ctrl:4); P2/win=`4` (A1_win_ctrl:4).
[LEDGER-CITE:CAT_MEM_READ_W8_AB4] `mem_read_w8_ab4` (unit=360g): P1/win=`4105175040` (D7_stage3_s0_multi:4,105,175,040); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W8_AB4] `mem_write_w8_ab4` (unit=414g): P1/win=`77856966` (D7_stage3_s0_multi:77,856,966); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W32_AB4] `mem_read_w32_ab4` (unit=1440g): P1/win=`13440000144` (D1b_w15_stk:13,440,000,000, D7_stage3_s0_multi:72 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W32_AB4] `mem_write_w32_ab4` (unit=1566g): P1/win=`13440000072` (D1b_w15_stk:13,440,000,000, D7_stage3_s0_multi:72); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W64_AB4] `mem_read_w64_ab4` (unit=2880g): P1/win=`6720000000` (D1b_w15_stk:6,720,000,000); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W64_AB4] `mem_write_w64_ab4` (unit=3102g): P1/win=`6720000000` (D1b_w15_stk:6,720,000,000); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W1_AB5] `mem_read_w1_ab5` (unit=93g): P1/win=`1947330048` (D8_stage3_ch7:1,829,832,192, D6b_r10_cheq_f10:117,497,856); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W1_AB5] `mem_write_w1_ab5` (unit=158g): P1/win=`1536` (D6b_r10_cheq_f10:1,024, D8_stage3_ch7:512); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W8_AB6] `mem_read_w8_ab6` (unit=1512g): P1/win=`9090292736` (D2b_ext14_dfs:8,000,000,000, D7_stage3_s0_multi:603,979,776 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W8_AB6] `mem_write_w8_ab6` (unit=1662g): P1/win=`17658507776` (D2b_ext14_dfs:16,000,000,000, D7_stage3_s0_multi:905,969,664 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W32_AB6] `mem_read_w32_ab6` (unit=6048g): P1/win=`522077792` (D7_stage3_s0_multi:301,989,888, D8_stage3_ch7:203,310,688 ...); P2/win=`991` (A4a_confirm_bridge_wc:943, A2_s15_hoist_preload:48).
[LEDGER-CITE:CAT_MEM_WRITE_W32_AB6] `mem_write_w32_ab6` (unit=6270g): P1/win=`522077744` (D7_stage3_s0_multi:301,989,888, D8_stage3_ch7:203,310,640 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W64_AB6] `mem_read_w64_ab6` (unit=12096g): P1/win=`9735737696` (D2b_ext14_dfs:8,000,000,000, D2a_ext14_fb:1,689,600,000 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W64_AB6] `mem_write_w64_ab6` (unit=12414g): P1/win=`3379200704` (D2a_ext14_fb:3,379,200,000, D5_close_eq12:384 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W1_AB7] `mem_read_w1_ab7` (unit=381g): P1/win=`1153695744` (D7_stage3_s0_multi:1,153,695,744); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W1_AB7] `mem_write_w1_ab7` (unit=638g): P1/win=`1304690688` (D7_stage3_s0_multi:1,304,690,688); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W32_AB7] `mem_read_w32_ab7` (unit=12192g): P1/win=`32768000` (D3_f13_gray32:32,768,000); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W32_AB7] `mem_write_w32_ab7` (unit=12542g): P1/win=`32768000` (D2b_ext14_leaf_wr:32,768,000); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W1_AB10] `mem_read_w1_ab10` (unit=3069g): P1/win=`220132960` (D8_stage3_ch7:203,314,720, D6b_r10_cheq_f10:16,785,472 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W1_AB10] `mem_write_w1_ab10` (unit=5118g): P1/win=`118048` (D7b_r6_exists:99,328, D6b_r10_cheq_f10:12,480 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_READ_W32_AB13] `mem_read_w32_ab13` (unit=786336g): P1/win=`90112` (D4_close_f13_glue:45,056, D5_close_eq12:24,576 ...); P2/win=`0` (—).
[LEDGER-CITE:CAT_MEM_WRITE_W32_AB13] `mem_write_w32_ab13` (unit=802814g): P1/win=`45056` (D5_close_eq12:24,576, D6_ext11:20,480); P2/win=`0` (—).

## 5. Empirical Measurements, Declared `H4` Factorization/Transfer Heuristic, & `2,880`-Core `F_15_full` Panel

### 5.1 Declared `H4` (`123.029404 b`) & Fresh `F_15_full` Sibling-Correlation Census (Both `same_w15` and `diff_w15`)

`H4-phase1-core` is declared as a factorization/transfer heuristic (`123.029404 b`, identical to upstream `a15e0af4` `R41#06`: exact `Br1` 5-fiber sum `90.242642 b` + `d65k` clip `0.012424 b` + genuine `25b-CG` Cohort-B `N = 10,016` Stage-3 `EB97.5 = 0.597020 b` + exhaustive `2^24` `R6` `0.000000 b` + Axis-B `F_7` WLS `UCL97.5 = 32.157319 b` + `+0.020000 b` reserve). Fresh `131,072`-outer (`4.29B` eff trials) `v6` census across `F_15_full` (`bad_eq = 0`, `bad_f14 = 0`): `eq14/outer = 0.1520` (`4.64e-6/eff_tr`), `f14/outer = 0.0663` (`2.02e-6/eff_tr`), `F_13` max-over-32-constants residual (`tot = 8,692`): `k=4: 1,545 (0.17775)` (single-const `~0.0625`), `k=8: 125 (0.01438)`, `k=12: 9 (0.001035)`. Sibling pair correlation (baseline independent `k=8`: `0.01438^2 = 0.000207`):
- `sw_pairs` (**same `w15`**, `19,798` pairs): `k=4: 0.09051`, **`k=8: 0.00288` (`13.9x` independent)** — this within-`w15` sibling correlation was already present in upstream fixed-`W[15]` `a15e0af4` and is not resolved by `k=8` alone.
- `dw_pairs` (**distinct `w15`**, `148,004` pairs): `k=4: 0.04172`, **`k=8: 0.00020` (`0.97x` independent)** — `v6`'s new `diff_w15` axis decorrelates to near-independence by `k=8`.
- **`P1_CAP_F13 = 6` Clump Sensitivity:** At `mu = 512 * 2.44e-4 = 0.124928`, independent `P(Pois(mu) >= 6) = 4.744e-09`; under `2x` rate (`mu = 0.25`) `2.729e-07`, `4x` rate (`mu = 0.50`) `1.412e-05`, compound-Poisson clump size `1.5` (`Pois(0.0833) >= 4`) `1.876e-06`, clump size `2.0` (`Pois(0.0625) >= 3`) `3.876e-05`. Residual `k=32` sibling clumping beyond size `2` cannot be ruled out purely from `k=8` census counts and remains part of declared `H10`.

### 5.2 Complete `H10` / `H7` / `H11` / Phase-2 Cap-Loss Table (`EPS_CAP_TOTAL = 5.000e-05`)

| Cap Constant | Scope | Limit | Bound / Basis | Crossing | Sigma | Per-Block / Hit-Win Tail |
|---|---|---:|---|---:|---:|---:|
| `P1_CAP_W15_STEPS_BLK` | `2^24` outer blk | `2,600,000,000` | `mu=2.171e9` (`sd=6.70e5`, `B'=8192`) | `1.20x` | `+639.4` | `0.00e+00` |
| `P1_CAP_W15_OPEN_BLK` | `2^24` outer blk | `1,150,000,000` | `mu=9.220e8` (`sd=2.77e5`, `B'=8192`) | `1.25x` | `+823.1` | `0.00e+00` |
| `P1_CAP_W15_POPS_BLK` | `2^24` outer blk | `420,000,000` | `mu=3.364e8` (`sd=1.07e5`, `B'=4096`) | `1.25x` | `+784.4` | `0.00e+00` |
| `P1_CAP_EQ14_BLK` | `2^24` outer blk | `3,300,000` | `mu=2.550e6` (`sd=5.89e3`, `Fano=13.62`) | `1.29x` | `+127.2` | `0.00e+00` |
| `P1_CAP_F14_BLK` | `2^24` outer blk | `2,048,000` | `mu=1.113e6` (`sd=6.68e3`, `Fano=40.14`) | `1.84x` | `+140.0` | `0.00e+00` |
| `P1_CAP_DFS_BLK` | `2^24` outer blk | `500,000,000` | `mu=3.425e8` (`sd=9.51e5`, `B'=65536`) | `1.46x` | `+165.6` | `0.00e+00` |
| `P1_CAP_F13` | `2^43` eff win | `6` | `Pois(512 * 2.44e-4) >= 6` | `48.0x` | — | `4.744e-09` |
| `P1_CAP_EQ11` | `2^43` eff win | `5` | `Pois(512 * 1.41e-7) >= 5` | `69,252x` | — | `0.000e+00` |
| `P1_CAP_R10` | `2^43` eff win | `4` | `Pois(512 * 4.45e-12) >= 4` | — | — | `0.000e+00` |
| `P1_CAP_S3` | `2^43` eff win | `1` | sibling bound | — | — | `3.170e-16` |
| `P1_CAP_R6` | `2^43` eff win | `2` | sibling bound | — | — | `2.100e-07` |
| `P1_R10_DFS_CAP` | `r10` call | `1,048,576` | `E[leaves]=1` | — | — | `4.000e-06` |
| `P1_OUT_CAP_R14` | `eq14` call | `128` | `|Br1|=8,192` | — | — | `1.000e-09` |
| `R41_CAP_A40` (`A4a`) | Phase-2 win | `41` | `M=48` pairwise-`H1` Markov | — | — | `1.786e-05` |
| `R41_CAP_BM_FP` (`BM512`) | Phase-2 win | `22,528` | `B=48` pairwise-`H1` Cantelli (`n=65,536`, `mu=6,144`) | `3.67x` | — | `2.074e-05` |
| `R41_CAP_F5_F16` (`A4b`) | Phase-2 win | `2` | `M=48` pairwise-`H1` Markov | — | — | `4.713e-14` |
| `R41_CAP_G1` (`A4c`) | Phase-2 win | `3` | `M=48` pairwise-`H1` Markov | — | — | `1.701e-22` |
| `R41_MAX_CORES` (`H11`) | per attack | `48` | `Pois(20.50) > 48` | `2.34x` | — | `6.518e-08` |
| **Grand Fresh-Coin Sum** | **all caps** | — | **`EPS_CAP_TOTAL = 5.000e-05`** | — | — | **`4.289e-05`** |

Per-outer limits enforced in C99 (`trips = 0 / 131,072` fresh outer draws): `P1_CAP_W15_STEPS_OUTER = 8,192` (max `3,426`), `P1_CAP_EQ14_OUTER = 512` (max `142`), `P1_CAP_F14_OUTER = 1,024` (max `264`), `P1_CAP_DFS_OUTER = 65,536` (max `21,591`), `P1_DFS_ITERS_CALL = 2,048` (root loss `+0.000582 b` pt / `+0.000842 b` u99 absorbed in `+0.0200 b` `H4` reserve), `P1_W7_DFS_CAP = 2^24` / `P1_W7_DFS_ITERS = 101,655,296` (structurally exhaustive `R6`). Notice `R41_BM_BITS = 512` with `R41_CAP_BM_FP = 22,528` keeps even worst-case `B = 48` pure pairwise-`H1` Cantelli at `2.074e-05` (`grand total = 4.289e-05 < 5.000e-05`, zero strengthening of `H1`); under `2x` rare Phase-1 arrival rates, `H10` rises to `~9.1e-6` and grand sum remains `~4.76e-5 < 5.000e-5`.

### 5.3 Fresh `2,880`-Core (`3` Cohorts x `960`) `F_15_full` Same-Core Joint `(R(c), p_fl(c), p_pin(c))` Panel

Minted `2,880` fresh `25b-CG` `R41#06` cores (`3 x 960`, deterministic SplitMix64 seed `0x6942426942690042`, `2740/2,880` distinct `w15` drawn uniformly from `F_15_full` + fresh `F_13` constant draw per core), evaluated with exact 64-word `k6` Carry-DP `R(c_i)` and unmodified 41-round FIPS-180-4 `s0_inv` bijection + `expand41` Tower-Law SMC (`N_0 = 131,072`, `BF = (1, 2048, 32, 16)`, `denom = 2^37`) in both Floating-`W[16]` and Pinned-`W[16]` modes. **Template-word disclosure:** `WL[7..12]`, `WL[14]`, and `WL[5]` are fixed to the `R41#06` template words in this panel (in Phase-2 / `expand41` they enter `W[22..40]` only as additive offsets masked by uniform independent `W[18..21]` via the exact `s0_inv` bijection `(W[0..4], W[6]) <-> (W[16..21])`). CSV SHA-256: **`4068b3eddfa208a9ec8a76d6e2c7273f4d1e00ef92d96a4542798f4326c9f047`** (`108,386` bytes).

- **Integrity:** `bad_vld = 0`, `non_apm = 0`, `bad0 = 0`, `biject_err = 0`, `bad_s41 = 0`, `bad_w15 = 0`.
- **Carry-DP `R(c)`:** `mean = 13.96632462`, `sd = 0.44822075`, `min = 13.110184`, `max = 15.077810`.
- **Floating-`W[16]` vs Pinned-`W[16]`:** `fl_r41 = 1,475,158` (`fl_f26 = 184,143`, `P(F_26|41R) = 0.124829`), `mean_p_fl = 3.726801070217e-09` (`2^-27.999415`); `pin_r41 = 1,475,760` (`pin_f26 = 184,713`, `P(F_26|41R) = 0.125165`), `mean_p_pin = 3.728321947468e-09` (`2^-27.998826`); paired `fl - pin = -0.000638 +- 0.002471 b` (`t = -0.2581`).
- **3-Cohort Stationarity (`960` cores/cohort):** `fl` cohort means `[28.0024, 28.0003, 28.0046]`, `ANOVA F(2,2877) = 0.5113`, `TOST90 = 0.011277 b < 0.050 b`; `pin` cohort means `[28.0017, 28.0034, 28.0001]`, `F = 0.3054`, `TOST90 = 0.010362 b < 0.050 b`.
- **Direct 1-Factor Same-Core `99.0%` LCBs (`lam_LCB = 20.500000`, `fac_R41 = 692234.0`, `-5.0e-5` cap deduction):** `E[R*p_fl] = 5.205083717782e-08` (`2^-24.195503`), `mean_g1 = 0.035387`, `min_g1 = 0.026619`, **`p_os99_1f = 0.420000 >> 0.39`**, **`p_eb99_1f (B_g = 1.0) = 0.469635 >> 0.39`**, minimum single-cohort (`n = 960`) `p_os99_1f = 0.418990 >> 0.39`, `pearson_r_fl = +0.010489`, `spearman_rho_fl = -0.003335`, `Fisher r_L99 = -0.032870`, Cauchy-Schwarz `r = -1.00` floor `-0.2059%` (`p = 0.515147 >> 0.39`).

**Fixed-Bound `H4` Sensitivity (fixed submitted `P1_G_WIN`, `R41_G_WIN`):**
| Shift (`H4`) | `lam` | Fixed `p_os99_1f` | Fixed `p_eb99_1f` (`B_g=1.0`) |
|---|---:|---:|---:|
| `+0.00 b` (`123.0294 b`) | `20.5000` | `0.420000` | `0.469635` |
| `+0.05 b` (`123.0794 b`) | `19.8017` | `0.409137` | `0.458053` |
| `+0.10 b` (`123.1294 b`) | `19.1272` | `0.398450` | `0.446624` |
| `+0.14 b` (`123.1694 b`) | `18.6041` | `0.390031` | `0.437597` |
| `+0.15 b` (`123.1794 b`) | `18.4756` | `0.387944` | `0.435357` |
| `+0.25 b` (`123.2794 b`) | `17.2384` | `0.367486` | `0.413324` |

**Fixed-Bound Online-Rate (`H1/H2/H5`) Sensitivity:**
| Online Multiplier | Fixed `p_os99_1f` | Fixed `p_eb99_1f` (`B_g=1.0`) |
|---:|---:|---:|
| `1.00x` | `0.420000` | `0.469635` |
| `0.95x` | `0.404192` | `0.450471` |
| `0.90x` | `0.387930` | `0.430577` |
| `0.88x` | `0.381296` | `0.422409` |
| `0.85x` | `0.371202` | `0.409925` |
| `0.80x` | `0.353994` | `0.388485` |

### 5.4 Four Deterministic Isolated Experiments (`31,748 B <= 65,536 B`)

- `experiments/verify_r41_v6_f15_panel_and_tail.py` (`7,360 B`, SHA-256 `173758d4ae5b053878a418c4aa7882190f96944a705cbf141454e44f01ff11cb`)
- `experiments/verify_r41_v6_fips_and_r16.py` (`6,119 B`, SHA-256 `4faa1f86ee75e8fe5caf11432efffba5b024eabeb0bd0c19badd7d54ffd8f316`)
- `experiments/verify_r41_v6_h4_and_caps.py` (`6,883 B`, SHA-256 `dc5dda003cf392960e629e99108ba21d4d08334857767a4bb0b4a4272c5e2524`)
- `experiments/verify_r41_v6_w15_echelon.py` (`11,386 B`, SHA-256 `fa1ac5c3f7337cd34b73856b196f50b9be393edf126c2234c45ba7738e11ac9f`)

These scripts check component consistency, bit-exact `W[15]` tree parity, `r=16` ordinary collision positive control (shared `B_0` and `PAD3`, unmodified Davies-Meyer), `R41#06` `S_26 -> S_41` cancellation replay, uniform-budget 256-trial 8-bit `digest-xor-mask` online check (`mw = 256` identical across all trials), shared-prefix `W[0..14]` + consecutive `W[15]` 41-round `CV_1` uniformity / `bm512` bucket / consecutive-pair Hamming-weight diagnostic (`256 x 64 = 16,384` evaluations), `25b-CG` `k6` 64-word distinct validity, `s0_inv` round-trip + `expand41` bijection, and exact cap-loss sums including `R41_CAP_BM_FP = 22,528`, `R41_CAP_F5_F16 = 2`, and `R41_CAP_G1 = 3`; none executes a full-scale 41-round collision search.

## 6. Freestanding Build, Unified Peak Memory (`memory_log2_bytes = 19`), & Verbatim `2,880`-Core CSV Panel

```text
nm -u: U independent_uniform_random256
r41_routeb_v6.o  :
section                size   addr
.text                 85161      0
.data                     0      0
.bss                 421744      0
.rodata                 216      0
.rodata.cst16            32      0
.rodata.cst8             24      0
.comment                 46      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              1512      0
Total                508767
--- stack usage (.su, all 18 functions) ---
r41_routeb_v6.c:3201:5:r41_routeb_v6_attack	16	static
r41_routeb_v6.c:1864:20:phase1_collect_routeB_cores	32	static
r41_routeb_v6.c:2010:24:bm512_insert	32	static
r41_routeb_v6.c:3190:20:phase2_online_r41	48	static
r41_routeb_v6.c:1008:24:solve_cheq2_f7	56	static
r41_routeb_v6.c:1100:20:scan_ch_s0_all.constprop	56	static
r41_routeb_v6.c:214:25:compress41_reg	56	static
r41_routeb_v6.c:754:20:bitwave_lsb_exists_full	56	static
r41_routeb_v6.c:761:20:extract_lsbeq_fiber.constprop	56	static
r41_routeb_v6.c:886:24:solve_r10_cheq_f10	56	static
r41_routeb_v6.c:974:20:count_cheq2_exists	56	static
r41_routeb_v6.c:1219:20:verify_phase1_core_r41.constprop	96	static
r41_routeb_v6.c:605:20:extract_f14_affine	96	static
r41_routeb_v6.c:1561:20:p1_process_eq14_hit.isra	360	dynamic,bounded
r41_routeb_v6.c:1885:20:confirm_candidate_r41	592	dynamic,bounded
r41_routeb_v6.c:1667:20:phase1_run_window.isra	768	dynamic,bounded
r41_routeb_v6.c:1299:20:phase1_close_f13_survivor	872	dynamic,bounded
r41_routeb_v6.c:2025:20:run_window_r41	1040	dynamic,bounded
Unified peak = 508,767 B (size -A total) + 8,192 B (stack envelope; deepest P1 chain 16+32+768+872+96 = 1,784 B, P2 chain 16+48+1040+592+56 = 1,752 B) = 516,959 B <= 524,288 B (7,329 B headroom) => memory_log2_bytes = 19.
```

### Appendix A: Verbatim `2,880`-Core `F_15_full` CSV Panel (`SHA-256: 4068b3eddfa208a9ec8a76d6e2c7273f4d1e00ef92d96a4542798f4326c9f047`)
```csv
core,cohort,w15,sum_sg_64,fl_r41,fl_f26,pin_r41,pin_f26
0,0,c5cf2661,2695956,479,57,487,79
1,0,c5af2cde,2612944,500,48,469,61
2,0,e53a3d94,2729008,537,65,478,71
3,0,35565329,2663908,559,70,546,73
4,0,b05e1da1,2664960,430,53,528,59
5,0,b57a1516,2694248,527,65,523,64
6,0,802e3414,2619360,546,67,512,78
7,0,506652b4,2694416,478,48,507,52
8,0,800a3409,2548191,551,54,555,58
9,0,d0ab0654,2722402,463,54,468,52
10,0,15a348f6,2608104,522,67,511,55
11,0,a05a3da1,2524468,440,44,524,62
12,0,e03e371e,2615872,501,64,567,60
13,0,3536591e,2637964,491,62,482,63
14,0,c0ef2c76,2621319,568,59,496,66
15,0,50c74ac3,2821940,536,78,547,77
16,0,15025223,2607904,547,84,556,66
17,0,80cf2463,2591184,544,67,501,63
18,0,f5bb0dde,2613015,464,42,546,64
19,0,95ab047e,2629152,486,56,530,73
20,0,45876849,2722822,564,74,473,50
21,0,e07e3596,2610252,527,64,524,78
22,0,b01e1da1,2659504,595,72,525,74
23,0,e5bb2fd6,2595496,508,60,561,72
24,0,c06a3cbe,2769788,488,55,500,77
25,0,a03e353c,2530050,478,48,490,71
26,0,351251a9,2646026,461,48,500,73
27,0,c5ef2edc,2666752,497,68,486,67
28,0,65167923,2779600,561,84,559,62
29,0,20167b8b,2753200,496,56,521,66
30,0,e59f27cb,2747104,507,57,539,65
31,0,40267234,2585440,517,58,511,80
32,0,7593414b,2673288,449,56,552,73
33,0,95ab0e7e,2691196,583,66,554,66
34,0,85eb2474,2778352,458,45,566,93
35,0,45a368f6,2652884,502,65,522,68
36,0,6072799c,2726888,527,77,515,70
37,0,75f743d4,2624456,523,62,455,65
38,0,b0bf0f74,2606692,471,61,507,64
39,0,802e3cbc,2636492,504,67,531,63
40,0,a03e3d96,2720180,545,65,516,77
41,0,e01e3f21,2612194,492,59,531,58
42,0,25d36bc3,2624854,523,70,530,62
43,0,808b2ec3,2610688,570,61,536,75
44,0,5502522b,2641264,519,61,496,57
45,0,15c7426b,2688472,473,69,549,64
46,0,a55a3f29,2818700,475,56,491,57
47,0,35b741de,2530720,538,57,523,52
48,0,852a36b4,2663588,555,71,463,57
49,0,651679a9,2643872,540,61,500,66
50,0,f03e1f1c,2694532,543,73,529,55
51,0,806a3416,2773648,492,75,513,64
52,0,30725b9e,2629384,543,65,560,66
53,0,d02e16b4,2688552,466,70,548,81
54,0,00067889,2503136,508,59,555,60
55,0,a5fb2dde,2714500,475,57,544,65
56,0,35165b89,2633520,484,51,543,80
57,0,c52e3c1c,2630000,494,63,489,64
58,0,b5fb05f4,2610939,562,56,480,53
59,0,a55a3d83,2629056,537,65,500,63
60,0,e5bb275e,2755352,503,59,533,67
61,0,d04a1ea9,2646948,521,72,474,53
62,0,00267096,2653208,518,68,547,75
63,0,954e1ea1,2715520,539,61,508,59
64,0,10834ae3,2542172,559,63,471,58
65,0,a09b25e1,2550800,459,50,556,63
66,0,556650be,2672224,565,64,523,53
67,0,15265a16,2733616,468,49,512,60
68,0,5026509e,2784244,531,56,475,49
69,0,90cb0ec9,2541144,523,66,527,73
70,0,856e34b6,2531590,516,54,538,53
71,0,00267294,2581954,474,61,497,60
72,0,a53e379e,2686976,514,62,470,50
73,0,f5ff0d5e,2509568,526,65,515,70
74,0,f5bf0fdc,2648556,490,58,508,66
75,0,904a1e89,2638544,450,55,523,72
76,0,158340e9,2627822,510,65,528,59
77,0,20d369eb,2519310,454,61,499,68
78,0,10a740f6,2770552,506,46,497,55
79,0,c0ef2c54,2613305,532,76,540,71
80,0,e5ff2df6,2538912,465,56,510,68
81,0,b01e1581,2626550,539,68,491,52
82,0,5542520b,2627728,518,66,541,76
83,0,e5ff25f4,2754636,487,58,446,60
84,0,15a748dc,2525620,542,73,501,58
85,0,f57e1736,2648548,533,53,537,59
86,0,d58f04c3,2730536,459,70,560,58
87,0,e0fb27dc,2631352,507,71,557,69
88,0,f0fb0f7c,2646804,512,67,547,58
89,0,00c76a49,2535746,497,54,513,59
90,0,55874241,2664924,487,66,486,52
91,0,a5bf2d54,2799720,549,60,514,55
92,0,e03a3594,2627912,433,55,521,53
93,0,806e3eb6,2764096,570,62,532,67
94,0,a5db2d43,2634444,457,42,520,55
95,0,108748cb,2635740,532,69,503,61
96,0,20167b21,2591864,543,69,517,67
97,0,d0af04de,2644936,475,61,525,73
98,0,50e348de,2760752,522,52,498,56
99,0,808b24cb,2723984,489,72,535,73
100,0,55065aa3,2527452,521,63,570,66
101,0,c0cf2e63,2633639,528,67,528,76
102,0,10a74a56,2735292,480,53,475,67
103,0,950e1c09,2665392,484,56,542,61
104,0,35725936,2607868,527,69,483,61
105,0,55c34863,2613768,505,59,500,84
106,0,c0af26fe,2713736,525,82,513,51
107,0,35125b89,2753604,449,50,457,57
108,0,05627836,2615640,504,76,491,64
109,0,d56e1ebc,2660426,512,67,506,47
110,0,85ef24f4,2664964,526,59,566,84
111,0,25127981,2729060,500,77,545,68
112,0,c56a3e34,2766640,534,68,574,68
113,0,a57a3534,2680580,511,55,509,44
114,0,65b763d6,2718872,485,54,474,76
115,0,00a76874,2774552,536,84,483,64
116,0,75b349de,2779616,565,70,503,69
117,0,902e1c9c,2722568,525,61,529,70
118,0,900a148b,2715596,529,71,531,68
119,0,f5bb0d7c,2691408,503,62,494,60
120,0,c54e3e89,2615700,530,62,453,67
121,0,f0bf0df4,2635488,527,56,504,54
122,0,d5ef0e7e,2767552,450,52,527,55
123,0,2536731c,2637776,548,79,540,63
124,0,00876043,2665656,530,78,501,51
125,0,f57a1714,2777640,507,65,494,58
126,0,d06a1e9e,2603328,462,62,501,53
127,0,35d749c9,2775888,524,64,499,70
128,0,95ab065c,2514732,507,58,522,56
129,0,f5bf0df4,2640920,515,49,517,72
130,0,60b361d4,2614452,504,59,531,60
131,0,d08b06cb,2740848,550,71,503,63
132,0,7576513e,2720148,486,63,570,68
133,0,d5cb0649,2646072,606,90,516,62
134,0,a0bb27fe,2611036,526,74,504,65
135,0,f0fb0756,2687472,467,70,490,60
136,0,10065a29,2692087,532,72,529,59
137,0,25f763fc,2641000,450,41,572,81
138,0,15065881,2633780,512,70,514,53
139,0,d52e149c,2775168,461,56,550,82
140,0,f59f0d6b,2623400,541,62,456,58
141,0,55a74ade,2673056,509,70,558,85
142,0,757251bc,2753796,492,63,547,71
143,0,70f341dc,2529984,539,61,485,56
144,0,e03a3d96,2623178,532,59,551,74
145,0,b53e1d16,2666194,501,76,500,57
146,0,90cf0eeb,2694064,523,47,483,67
147,0,10c74849,2634888,504,61,501,62
148,0,b53a1716,2702160,524,69,532,50
149,0,20936343,2695592,531,74,516,67
150,0,40a368fe,2686460,546,69,558,68
151,0,d5cb0663,2818128,569,85,603,83
152,0,7072539e,2695976,612,70,524,65
153,0,f07e1d9c,2544456,507,66,437,45
154,0,d5cb0663,2694864,442,66,483,55
155,0,20f761de,2745968,480,63,453,50
156,0,75125109,2666614,511,45,499,62
157,0,30d743e3,2711568,538,69,521,64
158,0,d0cb0641,2624238,519,65,552,71
159,0,c58f2ce9,2777384,509,74,469,63
160,0,4522789c,2630150,519,66,520,61
161,0,35d349eb,2657184,506,73,527,75
162,0,e59b25e3,2793392,554,72,537,65
163,0,a55a3d81,2771096,500,52,494,60
164,0,50e348d6,2807272,459,68,479,49
165,0,10025aa9,2644408,521,68,498,84
166,0,05627094,2634932,507,70,498,48
167,0,05027889,2612448,551,85,545,80
168,0,954a1e0b,2632346,551,76,495,57
169,0,d56a1e14,2580192,472,47,539,66
170,0,45467881,2592608,522,54,548,81
171,0,00067a83,2612616,448,52,496,67
172,0,f0fb075c,2643284,524,60,496,79
173,0,806e3c94,2585084,556,60,517,60
174,0,f0ff0f54,2510951,478,54,490,56
175,0,d56a169c,2521768,455,54,505,54
176,0,554658a9,2624420,521,62,557,74
177,0,e5ff25d6,2720184,551,79,488,58
178,0,20b761d6,2643856,477,62,543,48
179,0,e5df25c3,2545528,527,56,485,62
180,0,305253a9,2669816,543,83,574,92
181,0,05667216,2540048,523,69,488,67
182,0,05467a03,2667286,526,71,509,77
183,0,601279a1,2603720,488,71,468,55
184,0,85cb2ee1,2623240,516,73,483,64
185,0,458760e3,2510145,546,64,518,68
186,0,a59f2769,2673272,512,70,559,81
187,0,40067229,2641172,553,71,537,57
188,0,65d369c1,2607348,497,48,463,65
189,0,75325136,2748918,514,53,514,75
190,0,a03e3f9e,2661476,482,59,538,67
191,0,f53a1516,2595752,520,57,499,62
192,0,45e76adc,2615298,514,64,531,60
193,0,c0ab2676,2842286,517,56,568,76
194,0,f0df0f69,2617144,579,76,556,64
195,0,309749e3,2639860,513,51,528,51
196,0,50834841,2686856,505,68,562,63
197,0,15065203,2665496,518,67,464,45
198,0,954a1421,2643560,561,68,540,75
199,0,d0cb0441,2702080,507,55,596,73
200,0,c0af2654,2599920,505,73,525,53
201,0,c56e3e1c,2659837,464,67,556,63
202,0,25127309,2643760,532,81,503,62
203,0,759341cb,2534250,545,74,535,68
204,0,e0bf2ddc,2504764,503,67,486,62
205,0,45a360d4,2720444,520,80,516,57
206,0,85af2454,2518040,537,75,492,73
207,0,e0ff27f6,2634172,438,46,566,78
208,0,60727b3e,2660451,534,71,586,75
209,0,10834ae3,2661676,535,65,553,80
210,0,359341c1,2755332,523,70,547,55
211,0,7097496b,2540087,500,46,495,54
212,0,75f741dc,2545220,499,69,454,63
213,0,3056590b,2628680,479,68,496,64
214,0,008360cb,2512438,469,58,517,67
215,0,c54a3ca9,2697806,474,58,506,68
216,0,55a3427c,2716416,461,49,510,70
217,0,0022701c,2640428,482,63,486,60
218,0,0042720b,2701808,502,63,506,70
219,0,85ef267e,2611838,476,63,481,58
220,0,a09f276b,2755058,496,48,574,76
221,0,c5ef2e7e,2619696,484,53,553,69
222,0,856e349c,2537570,496,59,517,66
223,0,90ab06fc,2621156,556,75,541,57
224,0,25936943,2692416,498,60,534,61
225,0,a09f25e3,2519992,567,69,451,47
226,0,65167109,2616032,513,60,510,68
227,0,e55e3f8b,2776360,522,57,574,67
228,0,353253b4,2738012,514,77,536,74
229,0,d00a1421,2507412,554,65,572,86
230,0,f5db0749,2658996,525,63,536,63
231,0,759341c3,2712432,513,53,533,61
232,0,80ab24f6,2633240,449,65,518,61
233,0,70525903,2609600,460,64,509,59
234,0,f03a1794,2616162,458,59,540,62
235,0,b55a178b,2660064,508,71,527,67
236,0,50e740fe,2529960,487,60,463,54
237,0,65d36beb,2730944,500,66,528,66
238,0,55a3485e,2641571,565,65,526,59
239,0,008760e3,2827272,453,45,541,60
240,0,854a34a1,2817138,515,57,482,70
241,0,a0bb2f7e,2717666,597,85,509,65
242,0,a09b2dc9,2829924,482,60,522,66
243,0,b01a1781,2856448,566,80,450,59
244,0,956a1416,2617346,517,67,460,52
245,0,058760cb,2632798,511,67,538,64
246,0,854e3e01,2690728,530,63,541,75
247,0,d0ef067c,2539032,476,62,551,72
248,0,0587624b,2650690,502,72,487,54
249,0,f09f07e3,2633844,456,62,538,59
250,0,30b743dc,2632816,499,67,515,45
251,0,00467003,2529244,472,62,539,62
252,0,10c342c3,2606648,556,76,501,63
253,0,65367114,2637358,491,65,486,68
254,0,65f761fe,2761456,515,70,520,67
255,0,c06e3c3c,2824788,512,69,431,46
256,0,e05e3723,2635552,469,56,543,60
257,0,800e36ab,2789744,477,47,452,53
258,0,900e1601,2550496,554,79,477,75
259,0,65d763c1,2638248,573,75,479,65
260,0,10e34af6,2580460,539,75,475,69
261,0,85eb26d4,2659226,521,73,458,57
262,0,b0bf0d76,2613096,515,51,484,44
263,0,7072539e,2658976,513,78,546,71
264,0,60527101,2664714,464,54,563,66
265,0,25167923,2620880,472,55,464,60
266,0,c06e3616,2697952,557,76,532,84
267,0,d0af0454,2604668,541,75,512,76
268,0,60d36b4b,2521068,506,67,531,74
269,0,a01e3dab,2761536,502,62,542,76
270,0,e55e3d0b,2668024,505,69,566,88
271,0,b05e170b,2590136,469,70,476,42
272,0,40e368de,2643308,492,62,563,71
273,0,75f3437e,2662408,524,64,471,61
274,0,60b36354,2544090,536,63,479,59
275,0,402678bc,2678660,512,66,454,51
276,0,f01e1d29,2778608,500,61,498,58
277,0,00876841,2598024,500,57,497,55
278,0,50265a96,2689200,523,58,504,69
279,0,00a36256,2779008,478,48,537,75
280,0,804a3c21,2693264,518,75,473,73
281,0,c0cb24c1,2743452,518,62,487,71
282,0,55665a9e,2652844,519,66,531,75
283,0,c02e343c,2683192,562,60,509,54
284,0,60b36bf4,2687584,464,48,564,70
285,0,f5bb0554,2572630,502,58,497,63
286,0,40e7687e,2512592,495,66,472,74
287,0,20f76bf6,2591318,537,59,513,72
288,0,e03a371e,2627010,495,66,533,55
289,0,207279b6,2652112,546,68,492,81
290,0,25527381,2658168,513,67,510,76
291,0,65b3637c,2660234,531,63,550,66
292,0,45027a23,2682494,526,62,498,63
293,0,05a76adc,2739832,528,82,522,52
294,0,95af0cfc,2601192,461,48,481,64
295,0,05227836,2611996,572,71,507,64
296,0,a03a3596,2812272,494,53,573,59
297,0,852e34bc,2827840,533,61,478,54
298,0,85af2cdc,2679766,526,60,543,67
299,0,c54e348b,2524524,539,57,505,65
300,0,e01e3d21,2602888,506,59,545,60
301,0,f03e1d36,2538380,519,78,506,62
302,0,70974b61,2725920,576,72,476,67
303,0,458362e3,2852600,506,53,526,72
304,0,40c768c9,2695928,500,67,512,67
305,0,25f76bf4,2641240,533,69,512,66
306,0,e0db2549,2778256,468,54,549,47
307,0,50425203,2840040,498,71,494,52
308,0,65d76163,2648216,494,67,526,55
309,0,f5fb05fc,2512208,529,55,550,81
310,0,90ef0e76,2737488,488,55,541,79
311,0,b5bb0574,2613305,484,60,495,64
312,0,f0db0deb,2537972,512,57,474,61
313,0,e53a3d3e,2681315,499,56,487,56
314,0,30b343dc,2634062,570,63,464,62
315,0,e07a3736,2709192,494,53,507,68
316,0,c04a3ea1,2627412,496,59,493,60
317,0,25567903,2613316,534,69,464,57
318,0,30934b43,2728104,510,72,455,67
319,0,056672b4,2627652,517,64,515,70
320,0,80cf264b,2813328,593,67,445,36
321,0,90af0cf4,2831376,477,56,522,66
322,0,30365196,2700336,544,65,463,58
323,0,c06a34b4,2664436,546,57,500,59
324,0,70365b96,2578648,567,80,532,68
325,0,75d74343,2615468,554,69,508,51
326,0,856a3636,2695214,529,66,513,64
327,0,70f3437c,2687856,433,56,518,67
328,0,c5cb2463,2660336,510,59,456,55
329,0,f01a17a1,2770952,536,62,558,79
330,0,50c348c9,2510732,456,64,466,64
331,0,552652be,2574616,555,73,492,58
332,0,f09f0569,2601800,448,42,499,63
333,0,b0fb077c,2812208,558,61,477,69
334,0,808f2443,2764328,513,67,531,70
335,0,806e3e14,2754976,489,59,553,68
336,0,808b26c1,2619776,549,61,456,52
337,0,c0ef2e56,2630792,501,55,474,59
338,0,852e3c1c,2745488,499,66,522,64
339,0,00c762e3,2570212,518,63,532,62
340,0,904a1e03,2634559,574,71,525,61
341,0,40e368f4,2763392,511,66,553,63
342,0,d5cf0e43,2587544,506,61,503,65
343,0,f07a1d94,2728264,509,83,542,76
344,0,55225014,2516576,493,65,521,69
345,0,10e740dc,2651614,484,64,513,67
346,0,952a1cb4,2618170,541,75,527,71
347,0,804e3e09,2588968,524,68,486,72
348,0,20d36943,2762160,525,58,491,63
349,0,c5eb2efc,2599370,486,63,510,72
350,0,e07a3736,2728368,488,56,499,57
351,0,25d763e9,2573294,484,62,518,67
352,0,b55e1789,2622278,522,52,534,75
353,0,20976b6b,2705340,452,64,492,71
354,0,f01e1723,2748624,522,52,498,62
355,0,f55e178b,2622284,417,49,547,64
356,0,3076539e,2590943,494,59,564,70
357,0,b5db05e9,2654352,465,56,502,58
358,0,a0bf2ff6,2661020,525,64,492,57
359,0,80ef247e,2511968,551,72,529,50
360,0,7052538b,2629912,554,84,518,70
361,0,c08f266b,2627132,497,76,470,52
362,0,80ef267c,2572108,419,38,551,68
363,0,709749e9,2528970,472,50,522,56
364,0,108742e9,2595632,531,75,523,62
365,0,3036599c,2660136,503,50,480,59
366,0,15874861,2795352,495,67,511,53
367,0,854a3483,2501328,458,58,497,73
368,0,a5bf2776,2737352,484,55,508,74
369,0,30f7495c,2769264,460,55,489,58
370,0,55c34841,2597872,521,56,526,69
371,0,f09f0dc1,2645724,453,55,459,62
372,0,40427821,2641140,498,56,477,62
373,0,25b7617c,2672006,525,57,517,55
374,0,108748e1,2710160,546,91,483,63
375,0,65527923,2571818,507,62,478,64
376,0,806a3e36,2822456,544,72,516,64
377,0,802a3ebc,2828016,573,76,508,59
378,0,603279bc,2521384,542,55,470,45
379,0,55465029,2781816,521,51,504,68
380,0,601271a9,2645008,480,69,510,52
381,0,15c740eb,2778176,501,67,529,67
382,0,50425201,2630856,484,56,465,47
383,0,15e7485e,2694120,507,73,471,73
384,0,a09f2de3,2717104,497,55,487,63
385,0,20d761c1,2533236,561,67,476,64
386,0,b05e1f03,2624462,491,66,514,56
387,0,058768e3,2709856,483,50,510,58
388,0,b5fb077e,2637082,488,53,522,59
389,0,65b36bf4,2771288,503,71,470,51
390,0,50e74076,2696724,497,64,503,69
391,0,00a36af6,2687075,500,69,539,83
392,0,d52a141c,2628028,539,61,495,77
393,0,d00a1eab,2635376,515,56,461,67
394,0,60b763f4,2641468,504,59,477,67
395,0,60127b29,2653212,527,59,487,64
396,0,6516790b,2610536,519,58,481,61
397,0,90ef0cd4,2559866,449,65,531,71
398,0,d02e1eb6,2606999,504,68,471,65
399,0,d0cb06c1,2515216,545,77,521,69
400,0,a0ff2ddc,2610092,473,53,513,69
401,0,25127ba3,2661504,538,56,481,64
402,0,1526523e,2636040,475,57,587,73
403,0,f53a15b4,2518334,566,70,509,78
404,0,00836a63,2518048,570,71,518,72
405,0,357259b4,2679984,546,73,609,67
406,0,40467829,2613240,489,54,501,60
407,0,10625096,2651806,513,68,503,60
408,0,e0bf2f76,2636822,479,54,461,70
409,0,80af2e7e,2748744,453,52,454,65
410,0,f0df0deb,2635220,579,67,500,61
411,0,40e7605e,2631744,511,68,519,70
412,0,00c3686b,2665400,501,64,459,60
413,0,70565901,2641064,486,57,515,53
414,0,60767994,2794204,563,71,499,64
415,0,55a3425c,2806590,505,72,477,50
416,0,30974be1,2736024,532,69,469,52
417,0,40a362f6,2635004,489,67,490,54
418,0,b53a1fbe,2621634,496,65,501,56
419,0,c56a369e,2589248,500,64,535,85
420,0,408362e3,2624676,536,62,539,56
421,0,15834249,2777164,523,63,525,63
422,0,15e34054,2630432,508,59,473,64
423,0,b5fb0556,2779752,498,74,473,59
424,0,804a3e0b,2531260,489,49,480,57
425,0,906e1496,2690528,516,68,540,69
426,0,b53e1f3e,2682488,530,83,526,73
427,0,55625034,2728784,522,71,523,72
428,0,a01a3da1,2631942,481,58,525,57
429,0,c58f2e63,2590528,476,49,563,71
430,0,902e1e9c,2705664,502,60,485,70
431,0,806a3616,2649492,521,63,502,51
432,0,b07e1d94,2682356,486,69,532,68
433,0,806a3614,2640322,519,60,459,52
434,0,40467883,2767544,456,74,548,81
435,0,e5bf275e,2811404,517,78,463,58
436,0,50c348eb,2777328,498,62,552,52
437,0,e53a3594,2526146,525,47,482,66
438,0,2576713c,2643891,527,72,524,78
439,0,b5fb0ff4,2703276,536,70,490,76
440,0,20d36bc3,2708944,522,50,516,62
441,0,a0db25e1,2834192,471,60,520,73
442,0,15c740c1,2848272,510,54,549,78
443,0,508742c9,2582358,538,82,519,66
444,0,657273be,2631832,466,49,474,60
445,0,a59f25e9,2711064,505,73,524,56
446,0,20127129,2664918,540,78,505,59
447,0,7076531e,2751696,518,68,475,66
448,0,05627814,2654162,524,77,470,68
449,0,a05e3501,2524224,513,60,544,75
450,0,50225a3c,2643678,504,64,505,53
451,0,7012512b,2655704,523,55,501,66
452,0,80ab2cf6,2627454,496,61,519,75
453,0,85af26fe,2643204,529,71,510,60
454,0,30725916,2633796,518,58,504,64
455,0,60d36149,2536692,478,60,488,61
456,0,50665a3e,2688280,526,55,473,58
457,0,f0df0fcb,2703504,559,67,497,59
458,0,90ef065c,2618248,537,64,535,64
459,0,30b74154,2610430,474,60,478,56
460,0,f55e1501,2691298,431,56,532,74
461,0,60f763f4,2657840,546,75,515,56
462,0,e5df27c9,2621430,515,61,512,68
463,0,75525323,2615368,564,79,489,64
464,0,75b74174,2718824,464,59,524,66
465,0,65727996,2700000,499,48,543,66
466,0,7516518b,2678720,552,59,530,62
467,0,55834869,2625904,497,54,530,73
468,0,30b74b76,2621891,526,73,523,65
469,0,a01a3f29,2622688,505,54,557,69
470,0,f09b0761,2510617,441,65,482,52
471,0,3532539c,2654384,566,81,467,58
472,0,10e7485e,2508720,523,70,543,72
473,0,60f769f4,2694344,469,52,495,45
474,0,454670ab,2736864,481,58,535,70
475,0,50465203,2558530,544,72,514,61
476,0,35325b3e,2651945,538,69,560,73
477,0,a53e371e,2731492,508,60,466,59
478,0,f07a1fb6,2668004,491,58,501,74
479,0,10874069,2618848,480,72,496,71
480,0,25527181,2714208,490,55,473,65
481,0,25567901,2665658,531,67,506,61
482,0,15025a8b,2688556,495,56,575,77
483,0,c56e3e1c,2533952,519,70,504,54
484,0,c0cb246b,2691720,551,77,520,64
485,0,d50a1629,2693600,560,74,516,71
486,0,35d741c1,2638592,506,57,532,62
487,0,301253a1,2549028,551,67,451,55
488,0,55a3427c,2820448,482,52,583,73
489,0,80cb2eeb,2740576,493,65,542,77
490,0,d00e1c29,2769540,531,68,516,72
491,0,504250a1,2538416,493,73,508,56
492,0,b03e1736,2513264,504,56,532,60
493,0,a05a3723,2635266,535,63,477,51
494,0,3076593e,2623806,441,60,543,63
495,0,85af2ef4,2632960,518,52,505,60
496,0,50065aab,2504724,523,70,503,53
497,0,15c34049,2629852,444,58,553,77
498,0,b01e1d0b,2542974,464,53,497,69
499,0,90cb04e9,2661846,562,65,527,59
500,0,50e34ad6,2612520,508,68,553,72
501,0,f53a1db4,2637616,496,54,478,54
502,0,65d3616b,2652656,505,67,492,56
503,0,b01e17a1,2636396,565,54,535,62
504,0,05227a94,2640776,511,68,549,59
505,0,b0db0563,2752016,489,50,542,74
506,0,65527903,2683404,471,59,565,82
507,0,008360cb,2693088,527,83,467,57
508,0,1083406b,2538368,462,57,539,56
509,0,85cf2e49,2622668,542,77,516,52
510,0,50665a9c,2535044,496,51,478,77
511,0,55465a0b,2636410,513,68,499,54
512,0,900a1e0b,2665538,520,65,518,66
513,0,f0db0d41,2657248,512,65,530,69
514,0,65976969,2764144,526,62,522,59
515,0,a01a3781,2765296,562,59,527,56
516,0,f05e152b,2763708,474,70,525,61
517,0,d5ef045e,2654440,523,59,522,64
518,0,3052592b,2750112,496,51,474,51
519,0,05a36ade,2600712,472,58,476,58
520,0,b07a1db6,2621504,507,71,557,55
521,0,d04a1401,2791848,461,52,488,69
522,0,952a1e94,2497584,491,57,508,81
523,0,10a34ad6,2526640,497,76,531,65
524,0,40876849,2612928,537,52,532,63
525,0,f5ff0dd6,2604080,529,74,553,58
526,0,d04a1eab,2621800,472,72,565,75
527,0,55665816,2778584,500,70,523,69
528,0,2576733e,2601808,533,75,503,68
529,0,852a3e3c,2646078,495,61,502,67
530,0,05a76ad6,2547092,528,51,469,59
531,0,558748e1,2677308,475,60,591,78
532,0,b0db05c3,2523756,508,54,551,87
533,0,10e348de,2520040,521,72,479,55
534,0,c56e34bc,2791020,517,70,536,72
535,0,d04a1c29,2808072,553,67,555,63
536,0,25b36bd6,2629056,472,51,547,68
537,0,f09f0d41,2663432,497,64,542,61
538,0,d5af045e,2552640,501,65,538,59
539,0,10665836,2604856,478,61,555,78
540,0,35f749f4,2707812,513,60,473,54
541,0,60d76b4b,2654524,477,66,560,71
542,0,00876ac1,2576121,451,59,511,58
543,0,c0cf2669,2664096,570,69,523,54
544,0,85cb2e4b,2635108,481,65,543,64
545,0,05876269,2685872,531,70,546,70
546,0,40067089,2611045,535,64,543,70
547,0,60f761de,2849820,547,68,527,59
548,0,70765936,2800278,541,55,490,66
549,0,f03e1f94,2656407,527,69,544,81
550,0,a0bb2d74,2692858,562,82,513,54
551,0,05a76274,2753868,501,58,571,76
552,0,60f763d4,2515176,537,64,535,60
553,0,e03a3db6,2612856,508,71,461,56
554,0,808f2443,2608955,490,65,522,72
555,0,50e7407c,2609888,506,62,522,69
556,0,50e748fe,2614960,548,67,511,66
557,0,f01a150b,2825328,501,56,567,74
558,0,65727b36,2621652,490,58,594,71
559,0,90ef0e7e,2644372,454,54,494,61
560,0,c58f2e63,2628492,504,64,565,60
561,0,0042702b,2662902,539,66,551,75
562,0,f53a1f3c,2636206,472,56,534,65
563,0,50a340dc,2683316,497,73,477,63
564,0,35934be3,2747980,525,67,492,72
565,0,6052792b,2823944,534,61,492,63
566,0,15265a9e,2608920,497,55,499,67
567,0,10065003,2634616,550,56,512,80
568,0,f5bf075c,2774724,492,66,500,64
569,0,956a169e,2725792,533,74,519,61
570,0,c54a3ea3,2535568,516,62,496,68
571,0,950a1603,2689960,512,64,516,62
572,0,15225a1c,2535336,526,76,492,62
573,0,954a1e29,2684632,590,80,537,74
574,0,4542708b,2819648,490,73,464,59
575,0,75365116,2828224,474,55,498,59
576,0,d0cf0ccb,2662320,492,63,595,71
577,0,e53e373c,2576611,482,67,518,69
578,0,95cb0e61,2629736,542,77,524,64
579,0,e5bb2ff6,2634440,490,65,546,73
580,0,10425221,2747816,516,56,505,75
581,0,60b761dc,2637444,498,64,463,69
582,0,309349eb,2620808,464,66,544,88
583,0,f55e1723,2636230,564,70,496,64
584,0,b55e15a3,2850828,522,70,549,52
585,0,c52a3e1e,2620987,477,55,478,56
586,0,25327134,2622600,476,53,494,56
587,0,b0bf0576,2742560,482,55,497,66
588,0,f0bf05d6,2806608,524,60,494,66
589,0,00c7606b,2650880,557,59,539,68
590,0,05a360fc,2683272,484,64,533,65
591,0,6576719e,2759008,579,82,464,61
592,0,1062501c,2673544,495,47,481,56
593,0,65127b23,2615424,512,80,566,73
594,0,e01a3d0b,2685220,521,55,483,73
595,0,a51e3521,2702256,540,77,480,66
596,0,35725336,2769316,572,79,510,75
597,0,e07e3516,2697096,509,60,504,69
598,0,c5cf2ec3,2767456,475,65,495,54
599,0,b53a173c,2776304,505,54,524,62
600,0,60527903,2705152,537,79,565,76
601,0,d06a143e,2614488,517,73,513,66
602,0,e0bf25fc,2849978,482,59,467,51
603,0,05a36076,2804552,450,52,482,62
604,0,95cb0663,2519944,540,65,524,83
605,0,70b74376,2740032,556,61,455,60
606,0,d58f0c41,2648248,513,57,491,76
607,0,a07a3796,2559967,467,60,516,62
608,0,15e348fe,2811264,566,57,495,74
609,0,d06e1c36,2528952,500,75,513,68
610,0,50465089,2608448,531,53,509,62
611,0,904a1ca1,2828544,513,68,537,79
612,0,d5cb0669,2663344,487,54,525,72
613,0,95af0454,2693820,513,64,533,57
614,0,40c762c9,2667376,551,66,471,51
615,0,25327194,2679781,549,71,553,71
616,0,f51a1d8b,2690048,422,45,516,65
617,0,60767bb4,2754200,496,68,521,62
618,0,75d743c9,2512668,521,73,518,65
619,0,850a3689,2784656,448,60,466,65
620,0,351659a3,2768000,488,66,516,71
621,0,958b0c49,2772336,483,58,552,65
622,0,e5bf2fde,2763312,540,81,500,55
623,0,20327bbc,2596307,452,56,482,68
624,0,80eb2ed4,2534078,547,72,514,62
625,0,a53e351e,2585368,547,73,483,58
626,0,201273a1,2678504,558,72,497,62
627,0,e53a3d36,2691316,544,83,459,49
628,0,902a1cb6,2689632,502,69,508,54
629,0,c56a3614,2762668,544,60,513,62
630,0,906e1cbe,2680152,575,78,505,57
631,0,e05a358b,2817608,521,62,488,70
632,0,20527b8b,2665796,529,74,566,70
633,0,30325134,2640464,579,65,488,63
634,0,55665096,2865908,541,66,518,79
635,0,0066701c,2664992,513,65,481,63
636,0,d50a1e0b,2632392,493,64,551,57
637,0,e5df2f49,2678580,534,69,522,72
638,0,359749e9,2654348,500,66,498,58
639,0,7076533e,2852864,517,64,542,69
640,0,20327b96,2864832,484,57,469,51
641,0,30d3434b,2783032,521,56,550,79
642,0,5546582b,2738248,447,59,510,61
643,0,e07a371e,2697016,471,66,478,57
644,0,c54a3e29,2652652,572,71,500,53
645,0,b51e150b,2742552,577,76,529,58
646,0,f5bb05f4,2534648,530,58,555,66
647,0,00427883,2656130,494,68,472,62
648,0,f07e1594,2530724,565,64,521,70
649,0,653279bc,2778520,477,66,556,75
650,0,75d341c3,2727064,518,71,550,79
651,0,0066783e,2771344,510,64,445,60
652,0,15a742d6,2639524,515,71,509,77
653,0,e53e3d96,2600092,509,70,555,80
654,0,404672ab,2723256,516,61,488,62
655,0,a01e3d2b,2601590,473,67,481,58
656,0,a0ff25fe,2630016,549,56,525,63
657,0,00e360f4,2559557,510,66,524,61
658,0,00667016,2757832,524,54,534,74
659,0,70b3495e,2825456,545,82,513,72
660,0,15c74841,2726156,486,53,490,57
661,0,a03a3d94,2615480,464,58,536,48
662,0,e53e3f36,2723890,455,56,510,64
663,0,4566789c,2619614,522,68,472,55
664,0,25527b03,2752160,454,56,565,75
665,0,d54e16a3,2602110,550,66,481,60
666,0,10a34afe,2738360,538,69,504,63
667,0,705253ab,2816480,525,66,515,70
668,0,70d74149,2522324,554,69,570,59
669,0,a0bf2d76,2671320,586,67,477,62
670,0,30165b89,2622264,442,57,539,69
671,0,854e3e01,2707704,544,86,527,61
672,0,60327bbe,2769152,548,74,531,70
673,0,e57a3f94,2588832,479,46,476,60
674,0,854e3e03,2866664,522,57,472,55
675,0,f55e1d03,2692050,481,68,546,62
676,0,a0fb2ff6,2639734,497,60,520,70
677,0,50665294,2512368,451,52,565,79
678,0,a07e3716,2641560,507,62,562,72
679,0,a03a3f96,2685640,552,62,461,54
680,0,c04a3c23,2635324,543,78,545,63
681,0,056272b4,2628292,487,58,465,57
682,0,c50a368b,2680115,507,65,487,63
683,0,e55e3729,2593800,535,60,494,71
684,0,355251a3,2533016,538,68,518,63
685,0,b09b0de3,2752368,597,70,510,56
686,0,100258a3,2837232,498,57,517,64
687,0,5062501c,2776080,484,63,487,59
688,0,85af267c,2695516,501,69,515,67
689,0,35125929,2531884,495,60,502,61
690,0,25567103,2611928,522,76,470,61
691,0,a53e3d1c,2663908,525,67,555,55
692,0,75765bbc,2759256,503,63,480,44
693,0,15465223,2723552,504,67,544,72
694,0,056278bc,2575880,503,62,495,56
695,0,4562783c,2628396,463,64,523,48
696,0,d50e1629,2723316,492,62,481,55
697,0,c0cb2c41,2606332,485,47,485,63
698,0,85eb2474,2548832,534,61,464,59
699,0,30d34141,2815648,498,67,473,51
700,0,75725b1c,2798304,490,59,546,74
701,0,50065209,2746856,521,55,514,75
702,0,006678b4,2562336,553,55,535,73
703,0,b0fb0f7e,2700608,526,57,492,58
704,0,f57e1f9c,2777240,550,60,481,64
705,0,d54a1eab,2696556,514,68,508,67
706,0,10a3405e,2547108,547,63,500,45
707,0,e05a370b,2855640,463,43,497,54
708,0,75725b9c,2641600,587,77,545,74
709,0,15465a09,2519360,458,62,563,57
710,0,10025229,2668068,547,76,495,74
711,0,e55a3fa3,2645648,495,64,517,66
712,0,e59f2563,2680938,522,63,499,69
713,0,05267214,2619444,489,54,539,83
714,0,10465803,2693722,549,67,485,66
715,0,45e760d6,2611602,523,74,558,72
716,0,c58b24c9,2671528,508,63,558,73
717,0,c02a369e,2660756,518,55,530,62
718,0,6532791e,2536826,532,80,544,77
719,0,20b76b5c,2606072,564,65,473,67
720,0,85cf2c63,2663860,510,65,522,63
721,0,b57a1536,2631168,509,63,488,81
722,0,1087406b,2605208,577,82,557,74
723,0,e5bb255c,2582688,519,59,473,57
724,0,e5df276b,2508237,521,66,487,65
725,0,45027aa1,2689656,522,71,511,59
726,0,75765196,2768112,516,54,485,64
727,0,f53a1db4,2741072,564,63,506,58
728,0,e07a3d9c,2626987,556,65,531,70
729,0,30b74376,2769528,533,71,507,80
730,0,808f26e3,2643512,455,64,554,77
731,0,458362c1,2690354,523,58,441,47
732,0,f59b0dc3,2684228,537,64,471,61
733,0,b0bf0576,2836496,535,68,487,61
734,0,45a76a5e,2617624,484,54,462,55
735,0,25367914,2658352,502,59,538,68
736,0,b07a173e,2608892,464,55,501,55
737,0,25727bb4,2663664,476,63,511,67
738,0,958f06eb,2784048,502,60,513,74
739,0,40e76074,2584836,533,68,506,58
740,0,25f36376,2608180,536,65,462,60
741,0,90eb0674,2829568,484,62,444,59
742,0,00c36ae1,2663654,517,55,493,53
743,0,954a16a1,2703752,512,53,542,77
744,0,f03e1dbe,2766472,551,73,535,64
745,0,50465a29,2732892,498,59,511,72
746,0,15e3407e,2650780,511,60,463,62
747,0,30765b14,2632820,437,57,474,62
748,0,c54e3c8b,2536780,463,50,553,66
749,0,c0eb2656,2736492,552,55,482,47
750,0,a59f2769,2832256,481,75,528,66
751,0,65d763eb,2729772,538,66,526,78
752,0,c0ef2cdc,2645392,458,57,501,70
753,0,30f3417c,2647976,525,63,506,56
754,0,f09f0549,2551832,505,59,526,56
755,0,90eb0cf6,2609012,546,80,504,56
756,0,a0fb25f6,2775040,478,52,497,68
757,0,15065a21,2771816,505,65,505,76
758,0,e59b2f41,2632913,513,66,488,59
759,0,d5ab0656,2695444,532,69,511,50
760,0,353259bc,2597800,563,79,489,64
761,0,f51a1dab,2512460,486,53,522,58
762,0,10e34a7e,2661992,557,77,473,51
763,0,10425a2b,2703456,521,72,493,49
764,0,b05a1781,2638956,478,65,504,54
765,0,75365916,2579335,570,68,483,65
766,0,50834a69,2697200,558,67,467,55
767,0,40836ae3,2609519,528,52,480,59
768,0,10a748dc,2758920,541,74,530,60
769,0,10465a0b,2561484,525,69,468,52
770,0,05467823,2713280,478,60,522,70
771,0,b55e150b,2582084,444,49,519,70
772,0,40227216,2634816,459,51,490,67
773,0,154258a3,2798640,532,82,554,55
774,0,655271a3,2593792,552,74,506,68
775,0,35765396,2696044,505,50,537,60
776,0,054672a9,2664620,502,74,467,56
777,0,c04a3403,2871780,516,76,558,67
778,0,75125383,2688934,498,53,530,59
779,0,d04e1621,2692476,541,66,427,56
780,0,c0cb2e43,2785056,517,69,502,60
781,0,80ab26fe,2577567,555,69,501,58
782,0,a07e3f36,2637456,508,60,498,66
783,0,40427a83,2690064,554,67,489,59
784,0,40027829,2664392,475,60,480,58
785,0,952a1436,2764864,479,61,472,53
786,0,806a3616,2761488,527,55,518,73
787,0,1066501e,2764808,572,76,540,87
788,0,65d76149,2740352,522,71,557,78
789,0,75b74154,2532906,523,70,456,55
790,0,60767bb6,2698654,528,62,529,67
791,0,70325134,2613024,486,56,509,59
792,0,20167b09,2522092,485,67,521,60
793,0,55e3405e,2630696,507,62,557,53
794,0,65527983,2522022,560,68,523,67
795,0,20d36149,2780872,565,79,493,51
796,0,10a7487e,2603080,482,60,565,69
797,0,456272be,2603208,484,54,451,45
798,0,a5bf2754,2841756,519,52,504,68
799,0,45667836,2747520,502,52,506,62
800,0,e07e35be,2663716,489,49,492,69
801,0,b01a1521,2759960,507,57,540,65
802,0,908b06cb,2859120,518,57,431,52
803,0,800e34ab,2674378,535,63,515,71
804,0,35565301,2634816,520,62,563,72
805,0,2512790b,2525156,502,59,467,64
806,0,f5bf057c,2729132,512,54,537,70
807,0,355251a1,2661168,559,73,489,64
808,0,a59f276b,2615400,495,63,516,71
809,0,f5ff0f74,2591540,548,75,494,58
810,0,65327916,2607128,519,72,479,63
811,0,e0df2761,2776096,505,54,494,57
812,0,759341c3,2591120,536,65,528,65
813,0,f5fb0756,2519272,528,75,478,66
814,0,d0cf06cb,2605392,493,59,582,73
815,0,f55e1509,2613064,479,65,477,58
816,0,50625a3e,2679824,513,58,517,58
817,0,35f74b7c,2725368,453,56,489,58
818,0,a55e3723,2642560,563,59,531,79
819,0,f09f0d41,2722208,490,58,480,65
820,0,15a74adc,2583334,556,64,461,60
821,0,05a76ade,2611340,521,52,501,71
822,0,30525103,2521664,544,62,492,66
823,0,5587424b,2640688,481,72,572,51
824,0,e0bb2df6,2851420,574,76,531,63
825,0,956e1e9e,2723128,472,66,512,64
826,0,70b74bf4,2625634,531,65,492,67
827,0,d58f0e43,2644388,534,67,472,61
828,0,65767bb4,2692984,548,74,503,60
829,0,90ef06dc,2639596,507,78,525,75
830,0,f59f07e9,2709728,492,74,468,63
831,0,70f749de,2693292,531,66,542,70
832,0,c0cf2c63,2701808,509,73,520,59
833,0,d5eb0cf4,2826496,518,54,512,58
834,0,55a74056,2644228,544,62,483,53
835,0,f51e1f09,2631780,465,56,511,57
836,0,55465221,2635812,492,64,522,65
837,0,902a1414,2599500,443,72,472,61
838,0,950e1c23,2850484,547,76,548,57
839,0,a0df2fc3,2733540,522,63,491,69
840,0,95eb04d6,2625228,543,65,486,62
841,0,15e340f6,2789640,470,50,510,78
842,0,058760e3,2514062,481,63,487,68
843,0,e5bf25de,2519313,469,54,554,60
844,0,b0df0fe3,2676410,516,63,492,52
845,0,35565b2b,2663909,531,68,504,66
846,0,b01a1d81,2688312,472,64,527,54
847,0,75365936,2570684,503,60,522,49
848,0,856a349e,2659260,517,63,561,68
849,0,554252ab,2622072,497,54,512,74
850,0,d0ef0e7c,2632422,492,61,527,65
851,0,80ef2e7e,2762288,541,61,491,60
852,0,55e340d6,2584668,517,63,507,62
853,0,75165381,2530018,561,64,477,60
854,0,b01a1da3,2618624,509,77,574,77
855,0,75b34bdc,2653488,550,73,566,72
856,0,50465089,2630776,468,65,521,62
857,0,e59b2d41,2635160,524,68,537,68
858,0,c0cb2c41,2820224,533,67,532,65
859,0,85eb2e76,2644320,511,67,579,79
860,0,956a1e9e,2760864,492,57,450,62
861,0,b59f0741,2521676,518,69,532,70
862,0,c06a34bc,2642008,507,74,430,54
863,0,30f341fc,2668168,476,66,513,81
864,0,05227814,2662666,525,67,539,50
865,0,95cb06c9,2621088,523,61,516,72
866,0,55e740fc,2718502,471,69,506,53
867,0,e5bb2dde,2648590,450,52,469,58
868,0,5522581e,2771136,493,60,544,61
869,0,60976b63,2513008,537,63,531,55
870,0,00836249,2516484,540,62,515,67
871,0,30f341d4,2692564,469,54,504,63
872,0,15e3407e,2611134,446,59,539,71
873,0,d0cf0ee3,2577756,508,63,480,57
874,0,50625a94,2575102,493,58,496,73
875,0,7516532b,2532060,534,66,433,48
876,0,858b24cb,2649168,536,65,511,68
877,0,95eb0c74,2715232,460,58,573,80
878,0,45a76adc,2728592,550,67,516,73
879,0,50e34a7c,2631980,558,69,461,62
880,0,b0bf0f5e,2794000,536,79,513,52
881,0,20d3614b,2720832,567,72,549,71
882,0,10c3406b,2728032,567,73,499,60
883,0,b55e1783,2715720,550,63,533,83
884,0,45e36a54,2814816,498,67,531,71
885,0,00027a09,2532108,487,62,499,52
886,0,60b361fe,2823536,549,61,510,78
887,0,65f76bd4,2607600,517,66,571,67
888,0,f0bb0fdc,2692160,462,74,568,69
889,0,25727b3e,2661104,559,81,535,55
890,0,95cf0e49,2652246,502,60,529,62
891,0,c50a3e09,2776432,520,74,520,64
892,0,c52e3616,2693398,508,65,518,59
893,0,95af04d4,2517434,518,66,497,69
894,0,357653b6,2659464,593,85,547,65
895,0,45427881,2524480,483,71,584,60
896,0,f57e179e,2625508,539,71,509,60
897,0,70125909,2597148,519,62,527,67
898,0,75d749e1,2616936,516,66,493,59
899,0,a57a3d96,2640016,529,71,556,79
900,0,a51e3703,2578204,493,65,507,66
901,0,952e1e9e,2642578,522,70,505,62
902,0,25b763d6,2631988,524,68,548,60
903,0,e59f2dc1,2547064,483,61,480,57
904,0,c52e3c14,2623312,522,61,502,63
905,0,900a1e03,2605176,495,71,565,75
906,0,900a1401,2633056,536,63,506,60
907,0,30525b2b,2614376,467,37,504,62
908,0,c0cf2c69,2814928,513,61,507,62
909,0,65327b34,2633480,515,72,481,54
910,0,a01e3f83,2634776,518,65,512,63
911,0,20b76bfc,2550777,552,80,541,76
912,0,e59f2dc3,2725372,539,68,500,54
913,0,852e3614,2712148,553,66,501,52
914,0,20f76bde,2522744,537,57,490,56
915,0,00627a16,2518292,545,65,534,59
916,0,05a76afe,2681990,500,70,517,69
917,0,850a3421,2519648,509,77,544,64
918,0,550252a3,2854672,478,59,512,61
919,0,0562789c,2642534,558,64,518,68
920,0,05876841,2638928,518,62,507,58
921,0,50834243,2539780,549,66,467,52
922,0,15874849,2644236,512,62,520,56
923,0,60f76b7e,2662720,469,59,533,66
924,0,20976361,2583504,525,68,526,71
925,0,950a1481,2523748,512,58,564,86
926,0,c5ab2e7c,2510140,529,81,528,66
927,0,3036539e,2651320,484,58,562,75
928,0,c56e3494,2637848,552,78,497,57
929,0,f57a153c,2524304,517,57,560,69
930,0,a5bb2df4,2527744,460,56,450,46
931,0,908b0e63,2684658,505,61,524,65
932,0,e0ff27d6,2705540,557,61,468,56
933,0,35165123,2593336,520,75,484,60
934,0,e5bb2d56,2533064,523,60,549,87
935,0,e01e3589,2639402,568,72,454,54
936,0,30125ba1,2650464,482,81,511,65
937,0,b07e15b6,2585936,525,78,486,61
938,0,e57a35b6,2709796,466,57,505,62
939,0,b51a1529,2588760,509,80,548,63
940,0,f53e17b4,2799416,508,70,518,61
941,0,d5cb0649,2607856,517,74,515,68
942,0,45e76856,2597868,536,69,513,70
943,0,65327b3c,2649908,524,62,529,62
944,0,856e36b4,2819824,513,52,532,65
945,0,75365bb4,2624168,570,76,477,72
946,0,45e36a56,2636232,515,65,497,66
947,0,10c34841,2766160,540,77,505,69
948,0,25f76954,2516820,563,57,565,76
949,0,85af26fe,2583836,449,64,498,56
950,0,c58b24c9,2600084,501,67,513,55
951,0,0046702b,2618432,508,67,508,63
952,0,d56e14bc,2717072,561,64,560,72
953,0,b09f0feb,2583204,455,74,498,68
954,0,35125301,2638720,465,49,451,61
955,0,e5df2d4b,2781528,504,73,557,73
956,0,b59f0d63,2582320,544,70,558,69
957,0,05a76af4,2665010,489,57,516,67
958,0,55025281,2779440,571,71,568,70
959,0,60f36b5e,2746728,520,62,509,57
960,1,95cf04e9,2706676,544,71,501,63
961,1,80cb2ce3,2599648,553,64,561,73
962,1,50e348de,2663080,526,57,505,68
963,1,c5ab2efe,2618480,521,77,522,53
964,1,00067223,2643814,527,61,539,60
965,1,d02e1cb6,2719872,514,61,490,62
966,1,759743e1,2521080,552,64,537,69
967,1,80cf2e63,2654354,545,61,505,61
968,1,657679be,2610032,428,52,499,58
969,1,c5ef2cfe,2677548,525,78,571,82
970,1,655273a3,2650832,542,62,527,74
971,1,45876841,2750912,538,64,578,76
972,1,30325b96,2666736,566,67,480,59
973,1,55265a1e,2828388,522,60,533,60
974,1,30725994,2699440,484,66,489,65
975,1,958b0cc9,2786274,524,79,534,67
976,1,908b0ec9,2649047,521,81,567,81
977,1,a5bf2f5e,2608320,481,58,523,77
978,1,70365bbe,2556992,499,66,477,60
979,1,b53a15bc,2638856,528,59,552,70
980,1,90ef0cdc,2602044,512,67,542,71
981,1,0526709e,2781728,490,52,531,67
982,1,2576733e,2630168,548,71,455,58
983,1,c0cb24cb,2654080,517,83,503,72
984,1,2036793e,2776208,527,74,576,72
985,1,f07a1516,2703358,471,51,500,71
986,1,45876041,2690990,565,72,504,69
987,1,55a742fe,2614513,554,81,508,67
988,1,353253bc,2605756,529,73,559,77
989,1,f09f0fc1,2733536,458,65,462,68
990,1,f05a15a9,2726528,470,61,540,57
991,1,e09f2f4b,2575324,527,74,452,73
992,1,65f76b76,2631912,502,67,533,59
993,1,20b76bd6,2732540,526,68,492,61
994,1,05a76afe,2665044,532,71,501,72
995,1,850a3c8b,2636960,522,56,527,59
996,1,35d74b43,2649992,470,70,543,66
997,1,25f361f6,2688004,545,79,527,63
998,1,15665016,2629296,490,60,504,55
999,1,2572733e,2636568,558,69,476,53
1000,1,65936343,2518952,552,69,416,56
1001,1,85eb2c74,2644480,492,74,467,60
1002,1,f55e172b,2605864,596,80,485,61
1003,1,75125ba3,2654936,541,66,539,54
1004,1,d0eb0c76,2558214,519,61,495,58
1005,1,6012712b,2723032,522,66,535,56
1006,1,a53e3d3e,2587936,517,71,509,62
1007,1,40427823,2648652,524,66,487,54
1008,1,008362c1,2807104,497,63,530,59
1009,1,60b3637c,2569880,550,73,514,48
1010,1,657271b6,2525056,513,50,517,56
1011,1,40227014,2653448,521,64,529,65
1012,1,10625094,2744752,506,79,466,64
1013,1,f51a1789,2765942,492,62,489,59
1014,1,35165183,2639070,486,68,493,59
1015,1,609761c3,2635052,510,60,515,77
1016,1,954e1689,2638690,527,70,508,47
1017,1,653679b6,2645920,481,59,522,73
1018,1,10225abc,2771112,494,57,519,65
1019,1,a59b274b,2803164,522,78,556,71
1020,1,659763e1,2692264,506,72,501,55
1021,1,35974161,2598828,542,62,509,72
1022,1,65567321,2639401,488,54,512,52
1023,1,c06e3434,2589432,559,52,549,73
1024,1,40067203,2597482,480,56,478,66
1025,1,201671ab,2663308,505,60,472,71
1026,1,f05a15a9,2830908,543,69,498,61
1027,1,10625816,2578645,495,59,417,49
1028,1,e0ff2754,2763484,579,68,507,58
1029,1,75b741d6,2515090,518,69,471,53
1030,1,906a1e94,2538400,489,61,435,48
1031,1,f03a173c,2747456,529,62,512,55
1032,1,15065203,2571948,506,56,560,70
1033,1,f5df0543,2509900,551,67,522,68
1034,1,10a340de,2674828,560,76,486,63
1035,1,852a3e1c,2653896,526,74,514,64
1036,1,7036531c,2633776,612,83,498,58
1037,1,05c36269,2756808,479,71,506,61
1038,1,5502502b,2636360,497,67,492,61
1039,1,c04a3c2b,2662162,546,75,468,56
1040,1,6576733c,2657244,497,50,555,64
1041,1,40227a14,2766112,553,73,498,59
1042,1,c56a3c3c,2661382,516,71,511,67
1043,1,c58b2ec3,2598212,596,83,506,62
1044,1,806a341c,2771264,537,63,447,64
1045,1,c5ab2e76,2740292,562,62,485,64
1046,1,b0bf07f6,2634688,548,60,511,67
1047,1,c0ab265c,2662328,486,58,500,60
1048,1,e05e3f03,2627088,501,70,500,83
1049,1,d08b06eb,2661450,559,72,545,71
1050,1,70d343cb,2801214,452,53,535,66
1051,1,50225a14,2847176,525,50,466,56
1052,1,c5cf2641,2533260,507,63,487,57
1053,1,65d3614b,2786568,499,53,555,72
1054,1,a59f2f61,2870304,514,64,564,65
1055,1,f5bf0fd6,2765936,497,64,511,64
1056,1,c0ef2cf6,2604584,510,66,603,82
1057,1,f01e1f89,2595408,480,56,516,59
1058,1,b59b0549,2871144,573,88,435,47
1059,1,25b7617c,2649688,497,59,556,75
1060,1,d08f0e4b,2637253,506,54,559,69
1061,1,70934bcb,2532640,512,59,488,56
1062,1,10a34856,2807444,513,61,489,73
1063,1,5066523c,2614432,527,66,434,55
1064,1,a5fb275e,2777980,490,73,485,54
1065,1,1566523c,2608788,487,72,549,71
1066,1,d5cb0661,2819624,501,67,560,62
1067,1,10a740d4,2630984,497,60,487,49
1068,1,a59b274b,2618888,488,58,511,60
1069,1,55465a81,2719728,557,77,512,61
1070,1,05667214,2685204,509,64,521,59
1071,1,808f2cc3,2789136,473,53,531,69
1072,1,10c34ae3,2771448,507,61,527,71
1073,1,10265a16,2730128,559,79,524,69
1074,1,d08f0ecb,2758792,503,57,494,60
1075,1,c5ab2c5c,2658604,479,53,484,68
1076,1,70d74b43,2543554,518,51,512,67
1077,1,75f74bde,2642332,517,56,519,58
1078,1,60b36174,2694128,553,68,476,58
1079,1,30325194,2765772,521,60,505,75
1080,1,a05e3d0b,2828312,527,73,471,55
1081,1,d00a1c03,2665929,504,68,478,50
1082,1,852a3c94,2612832,561,70,583,71
1083,1,45876043,2527456,455,54,561,81
1084,1,6572713e,2702080,544,53,517,65
1085,1,55c748e3,2715036,576,86,538,69
1086,1,85eb2676,2637057,493,62,490,61
1087,1,20d761c3,2608068,478,59,484,67
1088,1,456672b4,2786048,517,67,494,60
1089,1,006270b4,2617516,501,62,515,66
1090,1,e59b2dcb,2521576,506,56,539,70
1091,1,d04a1c03,2572516,536,67,530,74
1092,1,e5fb2d5c,2708340,492,61,522,56
1093,1,5087486b,2624466,531,64,532,60
1094,1,150658a3,2804656,450,71,488,56
1095,1,d08f06c9,2775248,515,67,507,69
1096,1,1562501e,2514836,522,65,544,69
1097,1,30b74956,2710464,519,56,546,74
1098,1,30725b9e,2593270,539,68,541,81
1099,1,458760e3,2615896,516,64,514,73
1100,1,a5bb2f5c,2660872,524,50,497,66
1101,1,25b76b76,2766376,592,77,507,73
1102,1,65d76bc1,2657948,534,72,525,74
1103,1,15a3427e,2626874,521,73,532,71
1104,1,65f763dc,2662400,560,65,519,78
1105,1,b5bb05d4,2760798,519,68,525,68
1106,1,55e340f6,2666248,527,67,530,70
1107,1,70765136,2645295,570,60,582,68
1108,1,15425003,2647952,503,83,509,58
1109,1,c08b2ee9,2807552,453,57,505,68
1110,1,400672a3,2725576,487,61,511,54
1111,1,c08f266b,2766652,528,67,476,74
1112,1,70d74beb,2630444,583,96,524,62
1113,1,20d3616b,2707636,545,78,571,64
1114,1,75b3415c,2783128,516,51,525,65
1115,1,c52a3616,2512916,481,61,508,60
1116,1,856a343c,2620108,508,58,464,63
1117,1,35b3415e,2730176,421,49,514,51
1118,1,05c36263,2615408,509,61,507,66
1119,1,4066789c,2688448,452,65,474,53
1120,1,85eb2ede,2683544,525,68,526,54
1121,1,90ef0e56,2623121,550,64,503,57
1122,1,902a1ebe,2612200,578,61,533,68
1123,1,0522721c,2611104,543,69,572,75
1124,1,d5ef067e,2715460,487,55,535,70
1125,1,55c74aeb,2599360,509,61,438,58
1126,1,65527ba1,2767548,509,57,491,61
1127,1,55625034,2623228,545,73,475,56
1128,1,b5bf07f4,2683399,457,57,501,68
1129,1,10a7407e,2662252,505,65,545,70
1130,1,95eb06f6,2543840,497,73,580,78
1131,1,e51a3701,2529284,438,55,522,67
1132,1,80ef26de,2715776,468,57,497,74
1133,1,854e3eab,2693168,514,60,523,75
1134,1,a0ff2d56,2640784,578,71,485,69
1135,1,f5ff07dc,2559420,546,70,499,71
1136,1,10625034,2656104,500,74,574,68
1137,1,d0cf0663,2642219,549,61,531,66
1138,1,40a7687e,2765544,477,51,512,78
1139,1,85cf244b,2752992,497,58,528,68
1140,1,804a3421,2693436,561,75,523,78
1141,1,7572599e,2602048,488,76,535,71
1142,1,65b7637e,2787088,524,55,465,69
1143,1,c52a341c,2628216,524,60,510,80
1144,1,50665a3e,2506016,544,73,491,61
1145,1,902e1694,2609217,542,72,459,49
1146,1,95cb0c61,2661782,467,66,518,53
1147,1,65b769f6,2642086,468,69,532,68
1148,1,90af0cd4,2613916,495,70,514,63
1149,1,2072731e,2544488,521,63,525,73
1150,1,45a768f6,2516880,569,64,509,78
1151,1,4002708b,2513360,505,72,454,58
1152,1,30565ba3,2533056,500,72,558,66
1153,1,b03e1514,2592200,505,76,491,72
1154,1,25b761f6,2539352,492,62,517,65
1155,1,f01e150b,2521893,519,68,505,56
1156,1,504258a1,2707984,511,62,474,53
1157,1,850a3e03,2648456,499,61,492,70
1158,1,30525983,2546676,532,74,495,55
1159,1,f09f0541,2837000,579,82,549,74
1160,1,e57e3594,2732808,526,62,476,54
1161,1,50834069,2630216,591,74,520,56
1162,1,456678be,2685144,486,53,526,71
1163,1,c5af2e74,2761720,491,68,512,75
1164,1,f05a1dab,2541998,498,72,528,67
1165,1,659769c3,2752076,536,55,524,85
1166,1,45667a9e,2632088,561,91,513,61
1167,1,d0af045e,2640760,501,61,527,66
1168,1,80cf2c61,2664330,530,59,515,69
1169,1,85ab2e7e,2727536,440,58,450,68
1170,1,20767994,2623520,481,59,537,69
1171,1,80cb26c3,2754292,559,69,474,58
1172,1,b0df05e9,2673040,551,68,544,74
1173,1,95af045e,2519564,481,57,481,53
1174,1,703651b6,2780352,517,60,493,63
1175,1,f01e1729,2515968,496,66,584,69
1176,1,e0db25cb,2512142,510,73,493,62
1177,1,50425289,2654360,520,57,520,69
1178,1,90ef0474,2503504,508,49,511,76
1179,1,65527183,2659610,496,65,588,95
1180,1,c5eb24d4,2662928,570,82,446,57
1181,1,f07a1f96,2650310,521,72,515,63
1182,1,c50e3eab,2755616,508,66,552,66
1183,1,85af265c,2613392,491,58,583,72
1184,1,15a348de,2581869,480,50,568,78
1185,1,f0fb07d4,2659244,500,84,541,64
1186,1,b53e1f1e,2687268,462,67,503,67
1187,1,d58f0eeb,2786592,498,62,490,59
1188,1,00427009,2637700,520,55,540,62
1189,1,b03a1536,2730048,521,63,524,53
1190,1,20527901,2756460,524,74,550,60
1191,1,55834041,2666432,538,77,507,68
1192,1,40a762d4,2667664,510,60,540,60
1193,1,00467081,2649929,517,64,506,68
1194,1,75565301,2597800,545,64,548,92
1195,1,d5cf0441,2735080,483,51,562,67
1196,1,30d743e9,2657024,486,63,497,60
1197,1,40876861,2646964,490,58,506,58
1198,1,c58b2663,2821216,511,66,559,59
1199,1,804e340b,2643576,535,69,498,60
1200,1,e07e3796,2718824,511,52,499,66
1201,1,954e1e8b,2643198,523,69,509,76
1202,1,b53a1f1e,2733432,505,65,531,72
1203,1,e5db2f6b,2732358,429,57,561,79
1204,1,55465a03,2613008,541,69,547,65
1205,1,60f36356,2591950,508,49,503,60
1206,1,a5db2761,2818880,524,70,511,49
1207,1,c0af2cdc,2514948,489,64,450,54
1208,1,00227894,2601584,476,57,526,67
1209,1,45876ae9,2660816,488,61,457,48
1210,1,058362c9,2667916,505,63,510,67
1211,1,1587426b,2530608,539,74,511,72
1212,1,500650a1,2762136,531,67,505,67
1213,1,85eb265c,2642440,507,55,543,69
1214,1,858f2ee3,2737696,475,47,523,64
1215,1,f05e1523,2677440,500,72,423,51
1216,1,d0ab04dc,2763702,483,59,519,75
1217,1,75b343f6,2651832,504,64,491,60
1218,1,c5cf24c9,2765440,517,57,451,52
1219,1,3532519e,2666320,527,59,532,82
1220,1,a57e3736,2633084,567,76,552,59
1221,1,05e360fc,2695582,519,47,506,62
1222,1,b09f0749,2715056,488,58,551,73
1223,1,70725b9e,2782672,518,53,497,71
1224,1,158740c3,2770260,485,53,516,51
1225,1,906e1cb6,2624088,513,67,508,65
1226,1,65567301,2603680,505,69,494,68
1227,1,5042522b,2682916,515,60,486,74
1228,1,802e3e14,2534514,509,60,492,49
1229,1,05427029,2820624,558,61,550,84
1230,1,2532711c,2653166,561,70,502,60
1231,1,f53a1f1e,2781472,478,62,450,41
1232,1,55a342f6,2731664,488,60,532,72
1233,1,00c36043,2655464,531,69,487,59
1234,1,e01e372b,2755784,511,60,511,57
1235,1,40267a3c,2693835,494,53,473,59
1236,1,6597636b,2848464,526,62,482,67
1237,1,20567923,2772720,503,55,473,53
1238,1,b5db05e3,2661672,493,62,492,66
1239,1,e59f2deb,2637024,437,51,485,61
1240,1,20127301,2528296,479,58,466,63
1241,1,c06e363e,2646182,511,57,504,63
1242,1,80cb26c1,2627788,560,75,516,63
1243,1,00667294,2600362,456,65,562,65
1244,1,65f3697c,2667176,506,62,517,66
1245,1,b5bf0f76,2668347,507,77,437,59
1246,1,e07e3f3e,2578088,499,56,504,75
1247,1,15e34afe,2694360,566,61,481,62
1248,1,00c36243,2584404,463,62,503,68
1249,1,f57a1516,2511796,488,53,486,61
1250,1,40067003,2625622,560,78,482,60
1251,1,65167389,2784080,481,58,492,70
1252,1,d58f06e3,2643882,552,91,515,67
1253,1,5566523e,2608816,498,66,550,76
1254,1,55625094,2740496,560,67,514,66
1255,1,65167301,2637716,504,68,525,60
1256,1,00a36876,2609952,519,50,477,53
1257,1,a5bf2ffe,2638525,525,62,580,75
1258,1,e53e371c,2645720,485,61,485,48
1259,1,95eb0476,2660312,504,62,616,78
1260,1,40667094,2521744,492,63,527,63
1261,1,b5fb0f56,2612486,568,73,454,64
1262,1,65367bbe,2610052,517,49,569,67
1263,1,20f361f6,2686258,544,77,546,70
1264,1,e59b254b,2808488,484,60,497,58
1265,1,45c36249,2653802,555,68,538,70
1266,1,e09f2743,2668916,541,62,440,56
1267,1,a0bf2574,2726672,474,63,532,70
1268,1,20367936,2541952,540,75,514,54
1269,1,20b369de,2858200,495,50,564,77
1270,1,45027a83,2644664,527,82,573,79
1271,1,b59b07c3,2777960,487,70,515,77
1272,1,e09b27c3,2755232,528,63,459,58
1273,1,10265a3e,2520444,561,73,559,76
1274,1,35565323,2663032,502,64,529,65
1275,1,d5af045e,2662996,530,76,562,70
1276,1,b59b0541,2638904,547,77,488,54
1277,1,c52a363e,2755944,547,54,520,71
1278,1,d00e1e23,2764936,519,71,496,62
1279,1,a5db2de9,2601392,561,66,429,57
1280,1,108742c9,2530753,523,77,545,71
1281,1,55a342f4,2528056,546,79,484,57
1282,1,954a148b,2622728,520,68,546,62
1283,1,50265814,2716644,487,57,483,72
1284,1,e05a3d21,2668516,512,62,521,61
1285,1,35d34961,2787312,504,54,577,63
1286,1,1087406b,2836804,514,57,533,56
1287,1,f05e1789,2513352,536,54,492,60
1288,1,40a368de,2710336,513,68,531,54
1289,1,f55e17ab,2614868,525,60,514,60
1290,1,c04e3421,2608494,471,53,478,53
1291,1,80cf2449,2506568,523,55,536,59
1292,1,00c76063,2584191,562,64,495,56
1293,1,309341e1,2646936,525,70,459,51
1294,1,05267894,2528928,502,55,529,67
1295,1,60167bab,2623744,513,53,446,43
1296,1,10665a1c,2710832,512,58,499,68
1297,1,c08f2e69,2620976,506,54,474,46
1298,1,55c74261,2730032,483,57,516,70
1299,1,40267a9e,2609058,492,58,523,67
1300,1,70325396,2630518,503,49,537,73
1301,1,50625a96,2660768,472,52,535,69
1302,1,f57a1d36,2540984,457,61,530,74
1303,1,5022583c,2754220,472,47,536,71
1304,1,15c740c1,2664084,508,57,502,53
1305,1,25567903,2812344,492,48,524,68
1306,1,c04e3e23,2516168,537,78,527,66
1307,1,a59f27c3,2529404,547,71,536,57
1308,1,95cf0ee1,2722696,569,64,459,60
1309,1,7597436b,2518310,505,65,472,68
1310,1,60167903,2612586,474,62,488,61
1311,1,a55a3509,2613612,496,71,540,66
1312,1,55a340d6,2506166,461,60,495,62
1313,1,e5ff277e,2608816,559,89,537,76
1314,1,35365b3e,2697488,478,46,487,68
1315,1,f53a15bc,2589432,584,81,553,81
1316,1,10025021,2634972,555,72,542,54
1317,1,d0ef0cde,2699920,529,61,470,60
1318,1,b5ff075e,2766312,558,75,497,69
1319,1,808b26cb,2612496,509,57,499,49
1320,1,908f04e9,2706000,506,62,571,63
1321,1,f5df0de1,2609776,533,58,506,69
1322,1,f5ff07d6,2686879,474,65,544,63
1323,1,65936b49,2522456,490,57,507,63
1324,1,353253bc,2668896,500,72,463,64
1325,1,a05a370b,2582240,543,59,558,82
1326,1,d58f0cc3,2515812,546,60,561,61
1327,1,a01e35a3,2648256,577,73,542,66
1328,1,90eb067c,2608282,508,58,543,66
1329,1,75d749c3,2522204,491,77,542,64
1330,1,15a34a54,2816416,522,51,538,74
1331,1,506258b4,2650808,484,58,521,54
1332,1,4066721e,2766616,512,78,521,80
1333,1,35165b23,2640580,516,62,563,66
1334,1,85cf2e61,2581172,525,71,556,67
1335,1,800a3689,2623120,540,62,437,68
1336,1,355253a1,2680562,477,59,453,42
1337,1,70365196,2587616,548,85,506,63
1338,1,50c34a6b,2783476,504,74,495,55
1339,1,05a368f4,2766928,518,57,552,75
1340,1,80eb26dc,2624688,542,70,523,73
1341,1,f03e17bc,2525960,542,64,508,65
1342,1,b0ff07fc,2801648,530,53,446,51
1343,1,e05e3f21,2527792,534,63,553,61
1344,1,950a16a9,2661779,530,60,509,60
1345,1,95cf06c9,2723576,458,47,540,68
1346,1,25327b36,2770772,566,79,533,72
1347,1,f07a171e,2687944,478,68,436,62
1348,1,d50e16a3,2507836,559,76,504,51
1349,1,d52e1c36,2635852,415,41,498,57
1350,1,70525189,2661888,524,67,513,67
1351,1,70d74163,2683264,510,67,506,61
1352,1,a55a37a1,2521721,466,69,502,74
1353,1,c04e3e89,2804040,492,73,505,66
1354,1,b07e1d34,2589871,537,63,566,81
1355,1,15c748eb,2659045,517,70,503,63
1356,1,f55a1fa9,2651668,484,63,557,68
1357,1,800a3689,2608524,489,67,498,45
1358,1,a05a3d81,2691436,534,88,513,63
1359,1,55c74a49,2611220,494,66,454,45
1360,1,908f046b,2619736,515,64,548,70
1361,1,b5bf07de,2652510,467,58,496,54
1362,1,a05e35a3,2697456,573,69,491,60
1363,1,207671be,2713408,501,74,496,59
1364,1,10265216,2679200,546,66,558,84
1365,1,6552792b,2708576,522,77,529,61
1366,1,40627014,2517324,467,59,559,59
1367,1,15c740e3,2617414,524,68,517,42
1368,1,a09f2d6b,2669488,505,62,527,72
1369,1,b01a1781,2687792,498,59,529,59
1370,1,3516518b,2623613,474,52,485,59
1371,1,4062789e,2616088,479,62,441,56
1372,1,a5df25e1,2638854,528,50,546,48
1373,1,85ef24dc,2688400,468,57,481,50
1374,1,802a3c3e,2703132,496,69,533,72
1375,1,50e7487e,2663712,537,61,549,71
1376,1,b59b0dcb,2702752,490,54,537,66
1377,1,55e348d4,2639280,500,42,484,71
1378,1,25b3615c,2538380,567,85,492,61
1379,1,20936bc1,2761960,444,47,488,57
1380,1,858f24c3,2754636,560,73,561,77
1381,1,00c76a41,2660236,462,57,531,69
1382,1,c5ab267e,2659104,541,65,436,54
1383,1,4562729c,2626880,534,74,563,69
1384,1,75f7437e,2584576,476,59,522,58
1385,1,008768cb,2653808,455,54,546,76
1386,1,00427801,2757720,498,55,516,65
1387,1,20167b0b,2566824,476,66,526,60
1388,1,70725b1e,2666616,546,58,563,72
1389,1,75d74341,2762432,515,60,496,63
1390,1,0062723e,2630648,564,69,512,65
1391,1,3532593e,2583478,505,61,492,66
1392,1,60d369e1,2616496,487,48,548,81
1393,1,954a1ca9,2664592,562,81,489,63
1394,1,20f7637c,2720256,485,64,494,61
1395,1,e53e3f1e,2732400,422,57,532,73
1396,1,0546720b,2510768,522,68,493,56
1397,1,e0db2f49,2764380,567,67,479,46
1398,1,e01a3d89,2721920,461,68,467,58
1399,1,25976beb,2608440,554,70,463,53
1400,1,55834049,2625404,535,65,515,60
1401,1,10225a9c,2734384,498,59,504,68
1402,1,1502528b,2692296,470,61,564,67
1403,1,2032713c,2857928,532,59,493,59
1404,1,d5af0ef6,2620836,510,65,537,70
1405,1,50874843,2610876,469,59,489,51
1406,1,100658a9,2644660,496,68,458,61
1407,1,30765bbc,2618696,512,57,518,60
1408,1,80ef24f4,2685744,518,66,547,66
1409,1,25127ba3,2528659,487,61,534,45
1410,1,55c34ac9,2507498,474,65,596,80
1411,1,b09b0541,2725744,522,78,517,79
1412,1,854e3c01,2653764,477,67,524,56
1413,1,c50e3421,2746184,515,63,510,65
1414,1,707251b6,2641710,458,62,572,65
1415,1,95af04d6,2784488,527,66,445,51
1416,1,a0bf2df4,2517372,466,55,508,56
1417,1,e59f2f43,2677616,478,52,538,67
1418,1,1002520b,2663424,452,58,442,69
1419,1,05c36843,2747272,440,50,473,67
1420,1,c08b2c61,2610856,480,52,528,86
1421,1,3076511e,2695951,528,67,496,68
1422,1,00c36063,2690224,511,66,530,85
1423,1,10425081,2614575,434,45,494,67
1424,1,60f36bd4,2513628,541,65,552,50
1425,1,7016512b,2857564,513,69,478,53
1426,1,10e742fe,2516195,516,68,531,73
1427,1,45a760f6,2673552,525,66,524,55
1428,1,70365194,2630400,519,70,466,66
1429,1,15625016,2859984,562,72,494,48
1430,1,65d763e1,2633912,509,73,533,66
1431,1,b03a179c,2773888,494,54,552,60
1432,1,d5ab0edc,2706088,524,68,543,64
1433,1,20767394,2635584,503,58,469,68
1434,1,45e36af4,2520664,488,72,451,48
1435,1,f09b0f41,2617605,501,63,428,55
1436,1,900a1609,2622456,513,66,517,50
1437,1,e51a3da3,2538132,473,60,483,65
1438,1,50e74074,2521361,496,64,566,67
1439,1,40e76afe,2781354,508,62,511,57
1440,1,35934143,2531992,506,78,543,58
1441,1,4062721e,2676064,468,60,533,77
1442,1,f0ff0ff6,2527884,482,63,601,79
1443,1,15065a01,2629656,510,73,556,59
1444,1,f09f0d41,2733264,517,61,507,73
1445,1,50425a01,2614392,486,55,483,57
1446,1,90cb04e1,2535570,519,74,535,52
1447,1,10a34a5e,2773576,492,61,431,57
1448,1,95ef0efc,2638600,469,53,474,51
1449,1,a5df27c9,2696464,517,68,525,62
1450,1,5062509e,2774776,501,57,502,62
1451,1,30725b34,2852680,566,73,492,67
1452,1,a51a3d83,2550672,530,72,531,85
1453,1,7097494b,2647036,500,56,474,70
1454,1,85ab247c,2522696,500,48,500,56
1455,1,55a34af6,2631444,546,63,549,77
1456,1,40c76049,2663652,477,57,495,53
1457,1,f0db0549,2644808,532,54,545,57
1458,1,95ef0cf6,2517036,496,58,511,76
1459,1,45876241,2769648,512,56,489,44
1460,1,e09b2f4b,2849792,526,56,527,89
1461,1,f57e15bc,2647168,479,72,450,51
1462,1,a5db2de9,2781000,482,63,481,59
1463,1,b05e1da1,2665648,538,72,521,66
1464,1,900e168b,2609440,502,64,465,62
1465,1,90cb0ecb,2759840,475,48,504,68
1466,1,b5df0dc9,2646704,465,48,523,74
1467,1,80ab24d6,2631016,482,55,493,61
1468,1,904a160b,2670324,494,60,538,83
1469,1,050672a9,2641193,525,66,483,60
1470,1,65d36bc1,2528940,489,56,522,57
1471,1,002678b4,2622155,499,52,552,74
1472,1,201279ab,2746320,556,63,536,70
1473,1,b53a1716,2615578,501,59,480,58
1474,1,2076793c,2652872,492,73,541,63
1475,1,95ab04de,2530171,529,64,519,67
1476,1,0002702b,2620708,535,54,474,56
1477,1,b51a1f21,2683920,415,52,467,59
1478,1,d06e1636,2581706,501,52,536,66
1479,1,35d743e1,2518587,503,68,527,69
1480,1,f05a1523,2608200,522,62,517,58
1481,1,a01a3d83,2716928,528,71,481,65
1482,1,a57e35b6,2607384,529,70,478,60
1483,1,20767394,2645864,530,69,522,81
1484,1,10834069,2637688,498,62,455,71
1485,1,40027089,2632614,492,71,570,67
1486,1,75934141,2729784,472,67,480,62
1487,1,15065803,2563832,542,69,498,62
1488,1,65d36349,2578336,523,79,458,64
1489,1,b59b0f41,2688988,496,67,549,79
1490,1,35f74bde,2849416,521,61,536,62
1491,1,05267a14,2764460,502,64,555,51
1492,1,35325134,2508088,527,82,531,76
1493,1,50e74afc,2665858,449,63,481,56
1494,1,902e1c14,2635280,441,67,496,60
1495,1,25167909,2675664,450,62,515,62
1496,1,00876a63,2800248,467,53,564,74
1497,1,40667016,2637004,476,59,572,73
1498,1,050270a3,2842732,517,71,485,62
1499,1,c0cf2ceb,2585420,524,72,513,68
1500,1,30974169,2528816,514,65,471,67
1501,1,45a7627e,2624332,503,56,504,57
1502,1,10a7407e,2615968,529,59,500,60
1503,1,902e1414,2756656,505,65,538,77
1504,1,100258a3,2643608,490,72,538,62
1505,1,d08f0ceb,2515984,566,64,480,71
1506,1,408368e9,2520157,541,66,520,63
1507,1,6052710b,2713376,572,71,474,66
1508,1,2032733e,2579468,565,82,456,47
1509,1,b5ff0ffc,2601768,586,79,523,63
1510,1,60b763d6,2505220,530,75,497,69
1511,1,f5bb05fe,2609260,567,60,550,85
1512,1,e01a35a1,2655024,491,78,510,64
1513,1,f09b05c9,2720600,482,57,530,58
1514,1,75934361,2637128,489,64,518,52
1515,1,05267016,2694684,556,63,534,60
1516,1,e07a3fbc,2678912,540,52,554,50
1517,1,b05a1fab,2739372,528,69,538,59
1518,1,b05e1501,2706500,501,69,470,57
1519,1,40627a9c,2653852,494,57,470,56
1520,1,35365b3c,2718860,489,62,485,64
1521,1,70565309,2614556,567,75,513,57
1522,1,c54e3609,2621528,481,64,529,60
1523,1,c06a3cbe,2574560,499,56,461,75
1524,1,e5bb2dde,2845672,530,73,513,70
1525,1,808b2ccb,2515480,514,70,535,72
1526,1,00e3685e,2600598,527,66,476,40
1527,1,0087604b,2616640,476,48,521,75
1528,1,70f343d6,2668008,515,68,490,59
1529,1,f5bb0754,2621136,493,77,536,61
1530,1,d0ab06d4,2828556,491,49,511,63
1531,1,00a36a5c,2530451,480,49,463,47
1532,1,500650a3,2618424,574,74,528,59
1533,1,60727314,2601168,565,63,468,59
1534,1,00e36afe,2650448,522,70,542,68
1535,1,10a748de,2609856,500,66,486,48
1536,1,00067801,2596292,529,67,520,65
1537,1,35f741de,2527536,511,76,529,75
1538,1,7552538b,2665492,507,76,533,63
1539,1,d00a1c83,2714560,529,60,517,55
1540,1,90cf0c43,2681588,495,69,513,59
1541,1,5587404b,2659424,480,59,498,61
1542,1,30f7495c,2511020,536,72,529,66
1543,1,15e74a7c,2673970,515,58,428,49
1544,1,f0bb05f6,2800336,481,58,522,59
1545,1,c00e3423,2738032,488,68,518,63
1546,1,f51e1d0b,2602194,526,76,469,51
1547,1,25d369c1,2713472,499,56,511,68
1548,1,05a76af6,2710224,509,74,490,72
1549,1,c56e343c,2590376,516,77,473,63
1550,1,b09f074b,2510084,543,77,475,56
1551,1,900e1429,2851592,501,64,471,53
1552,1,956e163e,2763672,527,68,530,65
1553,1,a5bb2d56,2517364,484,55,507,69
1554,1,85ef2cdc,2617182,464,67,523,61
1555,1,75165901,2634760,487,54,505,65
1556,1,a59f25c9,2537412,549,62,573,68
1557,1,75125923,2541624,545,70,498,71
1558,1,850a3e21,2735024,485,68,551,78
1559,1,25976b63,2617056,551,62,498,63
1560,1,d58b0ee3,2809576,518,55,528,68
1561,1,e09b2d63,2686448,460,55,534,58
1562,1,15265a16,2615096,505,53,526,63
1563,1,f0ff0fdc,2784756,473,50,508,78
1564,1,a59b2dcb,2642448,528,65,480,70
1565,1,95ef045c,2646088,483,59,519,73
1566,1,30b349dc,2629768,499,48,504,73
1567,1,d5cf0cc9,2518848,545,66,499,74
1568,1,20327b1e,2607016,485,73,483,64
1569,1,b05e1709,2623944,562,67,497,62
1570,1,4522723e,2670815,518,62,475,51
1571,1,d52a1e36,2626320,542,54,523,62
1572,1,d0cf06e1,2805104,536,68,457,49
1573,1,858b2c4b,2826500,487,48,492,59
1574,1,a55a3d23,2565872,484,67,506,76
1575,1,f07a179c,2729624,494,67,475,58
1576,1,c08f2661,2809136,542,50,532,59
1577,1,40427283,2641934,504,66,481,65
1578,1,a5fb2ffc,2611820,448,54,427,51
1579,1,d06e143c,2754620,469,54,498,59
1580,1,c00a3601,2762920,484,50,557,77
1581,1,40c762e3,2602552,530,80,536,59
1582,1,20976be3,2573596,518,71,485,63
1583,1,856a34b4,2723040,490,71,467,52
1584,1,2572731c,2726212,434,58,549,54
1585,1,20367336,2523208,519,51,543,71
1586,1,05a76a54,2623776,530,79,484,57
1587,1,20936349,2728804,532,63,542,66
1588,1,b05e1f29,2595296,531,63,550,64
1589,1,309349e9,2521776,510,63,571,75
1590,1,75b349fe,2516208,502,59,475,62
1591,1,d00a168b,2535453,503,61,528,59
1592,1,00467a01,2695218,495,59,538,71
1593,1,a53e3716,2531353,508,63,603,69
1594,1,15874a43,2597581,483,49,553,77
1595,1,a09f2743,2696752,505,62,470,71
1596,1,d0cb0663,2755686,569,60,513,48
1597,1,b55e15a1,2640632,496,52,557,71
1598,1,55625a94,2753072,500,61,454,53
1599,1,b0bb0d76,2619436,568,70,508,73
1600,1,4026721c,2497018,517,60,473,59
1601,1,40e7605e,2693044,505,58,484,63
1602,1,40836869,2733008,552,66,495,55
1603,1,35d749e9,2780432,574,77,467,59
1604,1,5062521c,2669080,474,63,516,53
1605,1,b01e1729,2832176,543,79,488,62
1606,1,b5db0fc1,2622676,568,75,565,65
1607,1,c58f2e69,2762224,547,52,516,72
1608,1,e03a3f14,2524918,542,61,528,69
1609,1,d0cf0e6b,2667280,545,74,547,60
1610,1,15e3407e,2761992,514,57,521,66
1611,1,952e1e9c,2811896,467,63,530,71
1612,1,a53a3d96,2608542,507,63,517,65
1613,1,a55a3f09,2601731,489,68,550,61
1614,1,65167921,2624928,549,67,502,72
1615,1,e57e3d1c,2639868,491,71,506,51
1616,1,d04a1e21,2622496,617,84,547,71
1617,1,e53e3736,2581225,502,54,487,57
1618,1,4002722b,2704060,481,51,432,51
1619,1,35934343,2650968,450,65,505,65
1620,1,05a36ad6,2578132,519,64,509,57
1621,1,1502520b,2642198,546,80,531,63
1622,1,e0bf2fdc,2753056,442,54,508,59
1623,1,2036793c,2731204,429,46,514,60
1624,1,70765b9e,2578868,564,73,495,63
1625,1,15225294,2747568,527,64,506,53
1626,1,902e1c1c,2654701,536,63,544,84
1627,1,5066509e,2688216,496,74,518,66
1628,1,a5ff2f5e,2693800,548,69,509,58
1629,1,20976b61,2763116,512,63,480,71
1630,1,c58f2ceb,2758376,507,52,502,65
1631,1,802e36bc,2636364,494,75,510,62
1632,1,c04e3689,2639904,501,47,516,61
1633,1,d54e1c03,2522976,464,56,533,63
1634,1,d0cb0463,2666280,543,67,506,64
1635,1,e0df2d43,2508280,484,76,465,61
1636,1,45836269,2754196,489,54,556,86
1637,1,25567121,2654888,598,80,520,58
1638,1,b51e1583,2693359,522,70,520,66
1639,1,e59b25e3,2512838,544,56,530,65
1640,1,40c768e9,2782928,500,53,451,50
1641,1,65167b8b,2610200,539,70,479,60
1642,1,902a1cb4,2620976,472,56,515,65
1643,1,a0bb277c,2641040,512,55,522,72
1644,1,954a1c29,2654040,482,73,500,55
1645,1,a03e3534,2849560,429,55,527,67
1646,1,25d36949,2512324,554,70,518,71
1647,1,60167b01,2646988,455,62,492,56
1648,1,70b343de,2816968,491,51,552,69
1649,1,85cb2461,2519600,490,65,461,55
1650,1,70525b81,2620432,513,68,498,69
1651,1,e0bb2d7e,2521544,516,67,488,74
1652,1,60d36341,2522197,511,62,539,54
1653,1,20727334,2624798,489,44,532,59
1654,1,00e768fc,2599976,487,59,508,64
1655,1,45467aa1,2821968,528,65,502,60
1656,1,406270bc,2640958,561,67,507,60
1657,1,808f2c43,2638924,588,66,528,62
1658,1,35765936,2710688,534,75,507,63
1659,1,65b3637c,2777708,466,51,530,79
1660,1,1022501c,2654098,522,60,468,61
1661,1,45836041,2633080,546,78,547,65
1662,1,f55a1d0b,2613840,553,68,466,72
1663,1,70b741f4,2606657,532,70,462,54
1664,1,c50a3e8b,2581784,590,74,534,68
1665,1,850a3c81,2673572,481,66,451,49
1666,1,508348c1,2855664,489,69,477,63
1667,1,703653be,2690944,504,73,459,53
1668,1,c5eb2c5e,2808288,489,51,510,63
1669,1,30f7497c,2550000,534,58,510,67
1670,1,552252b4,2823856,539,60,463,64
1671,1,55425089,2688446,487,69,540,72
1672,1,d0ef0cd6,2644800,426,52,566,70
1673,1,d50e1e01,2737104,504,64,474,61
1674,1,d5ef04de,2613176,634,76,531,58
1675,1,b0bf07dc,2625280,487,54,492,60
1676,1,7012592b,2664876,579,70,554,70
1677,1,20b36bf6,2647372,454,69,524,71
1678,1,85af2ede,2539703,484,61,513,68
1679,1,a09f2dc1,2531080,494,55,490,64
1680,1,85ab26fe,2711132,487,66,547,76
1681,1,65976943,2683820,536,58,537,63
1682,1,e51a3523,2640136,497,42,519,65
1683,1,b55a17ab,2785660,571,82,488,64
1684,1,f0df05c1,2597800,517,64,480,62
1685,1,50025881,2773080,514,72,538,66
1686,1,a0ff25fc,2633296,514,46,477,63
1687,1,25936bc1,2528324,479,57,521,62
1688,1,b5bb075e,2692246,569,84,506,59
1689,1,70934163,2773120,492,64,539,67
1690,1,e51a370b,2710968,513,66,495,72
1691,1,2016712b,2676194,527,74,523,62
1692,1,20727b1e,2782208,496,57,500,59
1693,1,60f36bfe,2714720,564,85,558,76
1694,1,f0fb0576,2748968,506,72,477,64
1695,1,e09b2f63,2642093,518,61,556,70
1696,1,80ef2454,2689928,503,55,491,65
1697,1,15665a94,2600904,502,55,455,65
1698,1,70b74bf6,2648872,551,62,494,71
1699,1,70f3415e,2535364,538,69,554,65
1700,1,a51e3709,2648424,532,61,555,56
1701,1,5526521e,2628904,541,69,488,68
1702,1,d00a1483,2530500,509,70,490,78
1703,1,4066723e,2665886,510,56,525,58
1704,1,f09f05e1,2518174,508,64,450,55
1705,1,55c3404b,2685988,551,51,520,68
1706,1,7032513c,2828492,518,67,548,64
1707,1,d50e1eab,2622728,455,49,506,68
1708,1,05c76a69,2860524,514,63,482,60
1709,1,f5df05cb,2609494,542,67,511,59
1710,1,f59b0fe3,2533156,516,64,559,74
1711,1,15834acb,2615968,561,73,497,61
1712,1,25976be1,2636688,508,67,527,68
1713,1,d08b0ee3,2664502,482,47,528,64
1714,1,500650a9,2660346,513,69,526,60
1715,1,3036533c,2660226,551,61,522,53
1716,1,0587606b,2618310,492,75,535,63
1717,1,00627834,2520320,535,64,492,53
1718,1,10e74a5c,2865912,501,67,526,77
1719,1,05067229,2633896,543,81,508,56
1720,1,201271a1,2808352,498,68,537,76
1721,1,755659a1,2714798,490,55,509,56
1722,1,15c74ae9,2511036,526,61,562,76
1723,1,c08b2661,2757688,506,58,469,55
1724,1,20976949,2685230,512,65,516,57
1725,1,95cf04c1,2511472,520,75,523,67
1726,1,303253bc,2767356,505,70,540,75
1727,1,65327996,2721600,512,71,515,61
1728,1,15a740fe,2750316,462,67,456,66
1729,1,f5db05e1,2532890,482,63,476,51
1730,1,d08b0e69,2637720,513,72,492,47
1731,1,a0ff277c,2734600,541,75,530,62
1732,1,d08f0e6b,2730104,542,56,456,55
1733,1,25767b1e,2513552,534,68,480,60
1734,1,4522783c,2529378,525,69,566,62
1735,1,a05e370b,2666472,559,70,565,63
1736,1,80cf2ceb,2827792,506,62,505,60
1737,1,c0ef2e56,2650336,445,53,547,61
1738,1,f0fb07de,2746592,474,55,508,66
1739,1,90ef0e7e,2674032,496,64,542,79
1740,1,65d36be3,2611980,504,72,523,65
1741,1,e03a3db4,2650500,460,61,505,65
1742,1,804e3489,2646576,536,58,503,67
1743,1,800a3423,2736112,522,53,504,76
1744,1,958b0cc1,2766368,542,65,526,67
1745,1,40c362e1,2547228,476,61,519,60
1746,1,e5db27e9,2619760,554,62,508,67
1747,1,20d76b6b,2689014,495,60,492,60
1748,1,50874ac9,2525859,541,69,542,64
1749,1,c02e3616,2655532,501,64,553,68
1750,1,45876acb,2617264,535,63,486,65
1751,1,703253be,2727808,509,71,485,60
1752,1,b5fb0dd4,2662910,537,53,538,74
1753,1,70f3435e,2762768,559,75,522,66
1754,1,95eb047e,2699184,513,60,483,70
1755,1,f01e1789,2690824,571,81,534,63
1756,1,f57a1f96,2699264,525,64,469,63
1757,1,856e34bc,2704208,501,61,571,66
1758,1,05427883,2520870,507,59,554,73
1759,1,a0bb27de,2660092,481,70,503,56
1760,1,a01a37a9,2715136,493,57,468,72
1761,1,902e1e96,2636337,497,63,480,59
1762,1,709741eb,2669776,518,64,518,59
1763,1,952a163c,2656664,505,67,538,60
1764,1,60767bbe,2644953,477,54,506,63
1765,1,008368e9,2743104,500,72,479,59
1766,1,35725934,2733240,556,75,508,67
1767,1,50e342d4,2695072,543,65,432,60
1768,1,c56a3c3c,2598396,534,76,477,82
1769,1,2072799e,2797192,532,70,513,61
1770,1,504258a9,2626380,544,57,487,76
1771,1,65b363de,2841168,527,58,508,68
1772,1,858b2ee3,2567232,547,63,520,67
1773,1,e57e3d3e,2602946,433,46,516,57
1774,1,05227a94,2769176,529,54,551,86
1775,1,900e1ea1,2689563,479,64,582,78
1776,1,d06e1c9c,2603792,506,56,493,72
1777,1,4522729c,2686944,465,68,519,61
1778,1,30565b2b,2675540,525,64,468,59
1779,1,10e7487c,2679592,497,57,439,64
1780,1,b0bb0dde,2619616,578,78,493,67
1781,1,20d36bc1,2499970,483,68,516,72
1782,1,90cf0ce3,2531016,555,61,493,74
1783,1,45067201,2528060,492,62,501,74
1784,1,751251a9,2517074,515,70,531,65
1785,1,355259a9,2772364,495,51,460,58
1786,1,154258a1,2620076,477,66,430,53
1787,1,154650a9,2839936,545,69,590,61
1788,1,154252ab,2599368,514,62,490,61
1789,1,154650ab,2606800,513,61,521,73
1790,1,70f34374,2777712,512,61,550,81
1791,1,15265216,2540516,523,78,489,67
1792,1,c5ab2676,2515372,546,62,538,54
1793,1,c56a3e9c,2721888,533,70,474,66
1794,1,5022501c,2596554,532,59,497,63
1795,1,05627236,2665720,526,69,579,62
1796,1,b59b054b,2762580,492,70,518,60
1797,1,c56a3cbc,2566164,532,49,480,70
1798,1,75565909,2844536,500,60,507,69
1799,1,156658b6,2656108,472,74,517,62
1800,1,90cb06cb,2686542,514,62,516,74
1801,1,b5db0fc1,2611940,496,79,565,68
1802,1,65f36bdc,2696432,541,61,507,69
1803,1,257273be,2701808,442,56,517,82
1804,1,556252bc,2530852,582,72,460,56
1805,1,f01e1783,2688618,484,68,509,65
1806,1,05227a34,2635000,507,69,530,58
1807,1,f5bf0754,2510568,530,67,574,62
1808,1,15425a09,2821104,479,54,471,57
1809,1,e07e3f1e,2773472,456,47,518,67
1810,1,00e36afe,2871232,538,75,495,64
1811,1,05027883,2507672,462,54,513,60
1812,1,d08b0c49,2759208,499,59,502,64
1813,1,00067021,2520676,530,62,462,60
1814,1,90cf04c3,2614116,563,77,546,70
1815,1,a5fb2574,2699664,495,51,490,54
1816,1,b09f0d43,2645040,487,63,521,60
1817,1,05836a63,2637440,578,72,551,64
1818,1,00667094,2850328,594,69,523,77
1819,1,002270bc,2515572,497,64,513,57
1820,1,60936143,2690776,552,73,484,60
1821,1,958b04e9,2759840,516,75,531,69
1822,1,90ef047c,2864676,461,49,537,59
1823,1,80af247e,2810608,554,66,531,61
1824,1,4562709c,2763188,508,79,489,72
1825,1,d00e1401,2769952,488,75,523,61
1826,1,a57e3db4,2734390,530,77,556,77
1827,1,e57a3db6,2576082,539,58,509,52
1828,1,e05e3d03,2644828,525,71,516,67
1829,1,80ef2efc,2856216,459,64,490,73
1830,1,e05a3d23,2695574,480,58,463,54
1831,1,75365b1e,2672648,583,57,501,70
1832,1,7076591c,2818166,577,71,468,58
1833,1,75725b96,2673536,474,59,509,56
1834,1,e09f27c1,2640816,522,60,459,55
1835,1,a53e3f96,2674792,530,62,503,64
1836,1,10625a3e,2657020,509,65,533,50
1837,1,30525b8b,2632708,530,71,521,77
1838,1,f59b0fe1,2537276,480,57,551,57
1839,1,60527901,2504349,467,47,516,60
1840,1,50e7407c,2600464,476,59,531,78
1841,1,c52e3494,2689012,567,72,499,57
1842,1,10665a3c,2717074,485,72,496,68
1843,1,a5ff2d56,2814512,446,52,486,69
1844,1,006272be,2664022,535,56,548,91
1845,1,1526583c,2515980,520,64,526,73
1846,1,20f76b7c,2641072,499,64,573,65
1847,1,35325114,2650160,522,59,481,62
1848,1,e0fb25fc,2659904,496,59,502,54
1849,1,15c74ae1,2523280,453,57,515,62
1850,1,c02a369c,2598348,478,60,531,56
1851,1,85ef2676,2653876,521,72,545,64
1852,1,70f3435c,2666280,483,65,525,70
1853,1,a0ff2756,2662384,506,60,480,63
1854,1,b59f0563,2651876,484,48,509,70
1855,1,a07a3d14,2596164,542,80,525,65
1856,1,a0bb2554,2575888,471,52,507,59
1857,1,55a74a74,2664032,509,69,552,68
1858,1,10e74874,2663828,467,49,526,66
1859,1,b5fb0df6,2733492,540,64,508,78
1860,1,b01e1d23,2731576,497,68,510,60
1861,1,10465a09,2653360,520,70,542,63
1862,1,5562503c,2676296,515,72,516,65
1863,1,4522703c,2828128,509,67,511,50
1864,1,60d363cb,2690112,538,70,527,53
1865,1,d5eb0ef6,2745676,486,62,486,66
1866,1,c02e34be,2754184,567,65,475,63
1867,1,d0eb0e54,2727688,535,57,558,58
1868,1,808f2e49,2623472,455,52,522,57
1869,1,f09b0dc1,2669584,497,63,573,71
1870,1,b09b0d49,2526520,481,50,494,72
1871,1,45427a0b,2641656,519,71,526,64
1872,1,408760e9,2642292,510,54,510,63
1873,1,259361e1,2685740,534,63,509,64
1874,1,90cf0ec3,2578484,511,72,490,52
1875,1,75325194,2631836,519,66,543,63
1876,1,70f34b5c,2726520,557,73,480,57
1877,1,c0cb2ec1,2586182,541,69,472,51
1878,1,40c7684b,2812848,494,51,480,60
1879,1,d54a1609,2597532,505,59,532,81
1880,1,00267ab4,2649332,482,64,574,71
1881,1,d5ef0c5e,2595720,485,56,484,66
1882,1,25f36154,2764128,510,64,479,54
1883,1,45a36a56,2693858,536,68,504,71
1884,1,d04a1c83,2528896,534,62,483,61
1885,1,c5eb2e76,2679572,521,69,529,67
1886,1,e0fb25d6,2666868,476,52,554,70
1887,1,c08b2c61,2638396,507,62,488,56
1888,1,1546502b,2592944,521,54,450,66
1889,1,90ab0efc,2688016,472,61,552,67
1890,1,d5cf04c1,2732600,543,72,511,61
1891,1,00027029,2656584,483,56,523,57
1892,1,402678b6,2611904,525,65,500,47
1893,1,c58f26e9,2687098,528,64,507,79
1894,1,50425883,2733222,521,65,533,47
1895,1,d5eb0676,2519160,526,55,493,76
1896,1,a09f27e3,2515912,572,66,550,50
1897,1,b03e17b6,2621200,518,66,503,55
1898,1,c5eb2c5c,2610736,545,63,554,65
1899,1,c5af2c54,2828528,463,49,503,73
1900,1,a5df27eb,2613768,579,70,531,63
1901,1,c0af2cde,2602048,579,83,516,74
1902,1,355259a3,2610644,550,64,522,56
1903,1,f55a170b,2583152,559,58,489,59
1904,1,00a768d6,2637224,592,77,549,75
1905,1,10225294,2642416,548,69,523,62
1906,1,10e742d6,2572152,568,58,519,59
1907,1,e09b2549,2659634,500,56,535,66
1908,1,a5fb2f74,2665342,484,72,547,57
1909,1,c58f2e4b,2593788,441,48,554,82
1910,1,30125309,2694360,452,47,524,70
1911,1,703253bc,2534438,497,69,470,58
1912,1,601271a9,2651403,505,67,476,71
1913,1,40627a34,2616084,539,61,583,68
1914,1,f5bf0d76,2647432,497,85,549,76
1915,1,10834a69,2530080,534,72,543,74
1916,1,7593414b,2696608,531,63,527,55
1917,1,65727114,2616112,563,72,534,70
1918,1,00a368dc,2694368,547,63,563,66
1919,1,5087426b,2692728,531,68,543,71
1920,2,60767b94,2611686,569,79,561,93
1921,2,850a3e0b,2717082,535,72,564,68
1922,2,c5ab2456,2741344,480,54,462,63
1923,2,7076599e,2606404,534,77,515,77
1924,2,00467209,2745264,536,56,515,66
1925,2,45227a96,2601648,491,59,540,68
1926,2,60d76343,2678496,527,59,502,69
1927,2,e55e3d23,2549232,499,62,536,81
1928,2,f5fb057e,2655780,543,63,617,88
1929,2,55874a49,2513114,516,73,498,55
1930,2,20d76163,2516868,537,61,503,78
1931,2,5066581c,2536720,485,51,480,64
1932,2,55e74256,2632864,554,71,475,57
1933,2,d52a1694,2661432,489,69,540,81
1934,2,00a76a5c,2632076,525,62,441,50
1935,2,b0bf0754,2732896,485,57,431,56
1936,2,b0df0de1,2705454,547,72,529,77
1937,2,80cf2ecb,2687036,490,51,544,63
1938,2,d54a14ab,2603020,527,55,526,61
1939,2,806a363c,2713264,527,55,557,72
1940,2,80eb2edc,2740972,494,73,494,63
1941,2,30b34976,2755216,542,71,555,55
1942,2,40667236,2618148,503,63,522,72
1943,2,55c748c1,2616232,510,60,503,56
1944,2,d0cf0ecb,2748208,512,59,500,63
1945,2,b0df0d43,2777392,477,56,563,78
1946,2,65b3617c,2724888,548,74,533,70
1947,2,d54a1609,2641232,478,71,464,55
1948,2,00a768fc,2848272,497,62,499,50
1949,2,956e1c1c,2719676,546,62,572,79
1950,2,30765b34,2717672,472,65,509,61
1951,2,f0fb0dd4,2551612,588,73,490,71
1952,2,2572719e,2596500,513,55,518,63
1953,2,b57a17b6,2696864,523,71,529,71
1954,2,35b7437c,2529356,566,73,526,81
1955,2,b55e1729,2668560,461,46,535,81
1956,2,d5cf0463,2758210,574,72,505,55
1957,2,65767b94,2650052,521,63,518,77
1958,2,c50e3603,2631935,479,53,547,56
1959,2,75d343c9,2621258,519,57,476,61
1960,2,00c360c1,2718272,505,68,503,57
1961,2,7093436b,2761592,533,59,558,78
1962,2,20767994,2547108,482,54,442,60
1963,2,b5ff0d74,2605064,502,54,522,60
1964,2,25367b1e,2776188,496,70,549,57
1965,2,85ef26f4,2813466,463,52,525,66
1966,2,e51e3709,2734448,499,57,549,68
1967,2,00c36241,2738000,515,68,451,67
1968,2,05e76274,2690154,541,67,470,66
1969,2,2593634b,2538500,492,54,485,51
1970,2,b05e1d83,2809376,493,66,587,85
1971,2,05e3605c,2600772,533,70,481,62
1972,2,f0df0d61,2609472,528,65,501,59
1973,2,25327934,2736680,548,63,512,66
1974,2,d56a1414,2725656,531,60,476,53
1975,2,75325196,2842016,527,79,504,53
1976,2,f0bf0556,2684684,496,74,553,73
1977,2,f0bf0756,2545695,497,57,525,84
1978,2,554652a9,2637544,496,75,442,61
1979,2,a0df2de3,2779088,469,49,479,73
1980,2,40267036,2820032,512,84,513,66
1981,2,00667036,2668624,530,71,552,60
1982,2,45467883,2529716,515,63,511,51
1983,2,65127383,2779472,561,79,479,69
1984,2,008760cb,2499225,477,45,543,65
1985,2,d00a1481,2623280,526,67,512,65
1986,2,50465a83,2626212,524,73,552,80
1987,2,70b349dc,2740080,531,63,462,53
1988,2,a5bf2ddc,2649262,483,65,537,63
1989,2,70f749dc,2610100,537,63,501,65
1990,2,05e762d4,2813888,477,58,561,65
1991,2,45e76a54,2612640,584,88,498,62
1992,2,f03e17b6,2734072,540,64,571,72
1993,2,15834ae3,2654752,494,63,452,60
1994,2,209363c9,2516446,499,59,458,72
1995,2,75d34bcb,2621544,472,58,560,63
1996,2,e57a3594,2510800,514,67,483,56
1997,2,a01a3fa1,2644268,528,51,487,59
1998,2,90eb06d6,2745504,458,53,524,69
1999,2,a5bf255e,2650280,497,66,513,73
2000,2,05227016,2686992,487,61,518,65
2001,2,d0cb04e1,2696042,504,51,493,44
2002,2,35974b41,2697144,514,58,558,67
2003,2,852a3c36,2592964,497,73,494,56
2004,2,85ab26f4,2668098,441,54,551,49
2005,2,f0bf0f5e,2705384,478,50,558,82
2006,2,60f7615e,2539720,489,66,508,62
2007,2,e57a3594,2612688,543,67,487,65
2008,2,95ef04f4,2607488,544,53,598,69
2009,2,05e36874,2618700,526,70,575,57
2010,2,e59f27e1,2665856,507,69,528,64
2011,2,20f763f4,2686163,479,54,528,67
2012,2,50a74a7e,2764416,475,61,557,63
2013,2,e05e3d89,2765360,494,69,508,53
2014,2,65567309,2601524,468,67,524,58
2015,2,f0ff07d6,2702208,520,61,502,64
2016,2,408368e9,2635552,519,65,567,79
2017,2,4562703c,2773284,496,65,490,52
2018,2,908b0461,2637772,490,62,524,57
2019,2,c02e3cb6,2686284,441,53,509,49
2020,2,e5ff2d7c,2784572,506,64,475,55
2021,2,0566703c,2653688,496,59,534,76
2022,2,c58f2e6b,2645594,488,55,487,59
2023,2,55625816,2669968,475,56,516,70
2024,2,c52e3c9c,2694120,513,72,525,55
2025,2,e5bf2f7e,2612204,550,73,449,44
2026,2,102658bc,2662218,474,60,473,49
2027,2,705653a1,2756432,591,73,480,59
2028,2,2076711e,2639404,512,59,471,52
2029,2,d04e1c0b,2816176,555,64,571,74
2030,2,757659b4,2650328,529,56,534,79
2031,2,158742cb,2518052,540,83,467,53
2032,2,0062729c,2533976,455,58,517,78
2033,2,605679a9,2641360,502,69,547,72
2034,2,b05e1509,2694288,554,54,582,74
2035,2,40067803,2534254,527,59,497,64
2036,2,65f361fc,2714108,564,89,492,58
2037,2,5006528b,2838888,481,57,494,75
2038,2,50625296,2627776,546,77,473,49
2039,2,75725396,2618440,505,85,568,67
2040,2,950a1c09,2636228,514,55,478,45
2041,2,709743c1,2635472,501,60,528,68
2042,2,958f0ccb,2784496,592,82,538,77
2043,2,e0df25e9,2685872,490,50,516,69
2044,2,f0db0de3,2827600,493,59,511,53
2045,2,05067029,2597392,566,68,500,66
2046,2,10e34ad4,2643288,535,75,523,71
2047,2,e01e3d03,2684000,507,59,510,58
2048,2,45467881,2590982,491,67,521,56
2049,2,00a36256,2536240,512,68,496,75
2050,2,902e169e,2672440,585,79,548,62
2051,2,45e36a7e,2519992,472,55,484,58
2052,2,d00a1eab,2521820,424,43,535,56
2053,2,a0fb2d5e,2777632,515,69,519,66
2054,2,85eb2e76,2659236,517,57,488,64
2055,2,950e1629,2628360,528,60,547,54
2056,2,808f24e1,2602272,453,59,521,67
2057,2,6036791c,2724576,507,58,490,59
2058,2,45267a9c,2633048,588,81,484,69
2059,2,a5ff2776,2607348,510,63,525,76
2060,2,e55e3fa9,2806776,511,66,437,51
2061,2,4002700b,2624256,539,69,479,68
2062,2,40a76ad6,2638592,526,64,528,56
2063,2,f51a172b,2602660,392,49,531,75
2064,2,20d763cb,2845168,528,69,506,62
2065,2,d04e1623,2730016,571,71,546,79
2066,2,75765bb6,2619297,480,67,497,44
2067,2,40a36ad4,2630792,496,63,583,86
2068,2,85ab245e,2586451,504,73,518,66
2069,2,75f74174,2629232,571,71,542,71
2070,2,a01a370b,2732008,445,55,525,75
2071,2,c52e3c3c,2592704,570,71,469,66
2072,2,85ef2676,2590716,486,68,492,67
2073,2,f5df0d69,2608362,516,54,520,68
2074,2,80cb2c69,2628376,431,59,425,67
2075,2,60b36154,2690310,502,55,528,64
2076,2,15465003,2768288,528,58,472,63
2077,2,50c34ac9,2740412,486,58,495,68
2078,2,a0ff257c,2811296,471,48,486,44
2079,2,006670b4,2661768,540,73,474,51
2080,2,55e7405e,2667536,488,41,524,56
2081,2,c06e3c9c,2625304,516,66,522,72
2082,2,80cf2443,2789504,499,53,480,73
2083,2,d58f06c3,2724032,517,64,475,53
2084,2,5066581e,2659970,480,50,523,71
2085,2,60d36b6b,2707040,533,69,508,61
2086,2,65127929,2536116,463,63,513,61
2087,2,d0af0c56,2695728,553,66,486,58
2088,2,30b34154,2667124,474,63,517,63
2089,2,f05e1721,2715672,525,62,411,45
2090,2,a5db2f4b,2690156,490,57,507,57
2091,2,30165903,2539592,496,62,452,61
2092,2,504658ab,2721560,510,68,526,63
2093,2,50425881,2656688,555,75,589,65
2094,2,f09f0d63,2706440,488,57,506,54
2095,2,d0af0476,2613278,554,77,532,59
2096,2,a55e3d01,2538288,503,65,525,80
2097,2,00267016,2607030,510,58,458,59
2098,2,a57a3d36,2562616,528,70,560,77
2099,2,45c762eb,2579705,488,62,446,56
2100,2,05027809,2680436,490,50,518,64
2101,2,50a7427e,2555016,515,70,490,49
2102,2,75365196,2690996,508,44,544,63
2103,2,25567ba3,2726400,518,50,526,68
2104,2,20b7695c,2678456,552,77,536,57
2105,2,751251a3,2529869,496,68,490,64
2106,2,e5bb2dfe,2515022,492,56,496,42
2107,2,b5ff0df6,2642366,465,56,454,52
2108,2,05a7607e,2536648,511,55,597,66
2109,2,e5ff27fc,2719648,506,56,509,69
2110,2,f57e1594,2683722,491,55,508,70
2111,2,d0cb0661,2689497,506,67,520,60
2112,2,5522583c,2515760,520,51,475,66
2113,2,40836a41,2755216,558,64,509,65
2114,2,50a34a74,2754710,528,76,554,68
2115,2,b5bf07f6,2728496,508,66,474,56
2116,2,e51a3701,2518368,486,48,504,64
2117,2,25767314,2768144,498,55,480,48
2118,2,00427209,2624592,500,65,515,66
2119,2,30b7415e,2767088,488,55,510,50
2120,2,5562523c,2708160,517,75,482,59
2121,2,10625a34,2536936,480,61,466,61
2122,2,05467203,2849768,511,73,516,66
2123,2,705659a9,2639740,404,47,552,58
2124,2,6532791e,2596636,527,64,511,73
2125,2,804a3689,2661388,550,77,553,77
2126,2,30f749fe,2649255,559,73,498,60
2127,2,6536733e,2532542,515,50,506,65
2128,2,852a3e34,2664320,474,54,507,59
2129,2,c00e3689,2536392,510,65,535,61
2130,2,f0db0763,2635608,548,69,549,66
2131,2,052672bc,2707888,531,64,533,65
2132,2,15c34841,2544752,494,60,548,61
2133,2,b0fb0d7c,2604720,477,47,484,56
2134,2,a07a3714,2633482,502,63,505,68
2135,2,804a348b,2680876,504,82,494,71
2136,2,d5cb0441,2685888,512,85,528,60
2137,2,303251be,2644448,546,73,513,77
2138,2,b59b0f6b,2765684,542,72,520,67
2139,2,30125309,2661056,504,70,538,75
2140,2,35d74b6b,2709032,505,58,478,55
2141,2,15225a14,2660180,491,52,491,66
2142,2,60d36963,2656690,501,57,496,54
2143,2,25567301,2527436,509,69,485,55
2144,2,45a3605e,2656008,528,60,480,65
2145,2,15465a2b,2709904,534,55,562,65
2146,2,c0eb24fe,2768856,586,64,486,77
2147,2,d58b0ce9,2613376,546,65,523,70
2148,2,e09b27cb,2857208,515,72,439,52
2149,2,e57a371c,2543680,496,69,499,61
2150,2,50065a09,2636704,548,72,535,63
2151,2,70d34be1,2632686,512,64,513,62
2152,2,f5bb07d4,2617896,552,64,542,66
2153,2,908b0c6b,2530502,431,42,543,48
2154,2,05267a9c,2690568,535,69,485,59
2155,2,35b7435e,2533418,533,71,543,68
2156,2,40e760f4,2749920,509,55,490,63
2157,2,808f2649,2595056,513,70,524,60
2158,2,a05e3fa1,2776712,494,60,550,69
2159,2,b5df0f63,2515188,454,48,552,67
2160,2,f5ff05f4,2562608,535,61,479,63
2161,2,e09b25eb,2615023,551,74,496,71
2162,2,e0fb25f4,2747072,484,55,509,63
2163,2,958f0663,2598352,477,66,537,88
2164,2,c0cf264b,2542572,503,59,491,58
2165,2,f5ff0f5c,2769156,482,59,483,75
2166,2,d04e1c29,2632096,536,82,535,59
2167,2,b5fb0dd6,2532460,522,62,517,67
2168,2,655273a3,2756074,518,68,516,65
2169,2,20d36b69,2666152,466,66,478,68
2170,2,d04e1689,2584356,532,61,531,67
2171,2,45227896,2642008,517,65,520,71
2172,2,05e760dc,2656048,481,65,527,67
2173,2,50665214,2611476,466,65,555,69
2174,2,858f2ec9,2653440,465,69,521,60
2175,2,6072793e,2610461,451,47,522,64
2176,2,b05a1f01,2541120,469,58,437,58
2177,2,651279a9,2843672,526,61,500,57
2178,2,e57e3dbc,2649360,455,64,536,64
2179,2,a0bf2574,2674640,554,48,489,71
2180,2,40667a14,2551264,488,52,560,76
2181,2,f05a1d89,2561433,477,69,531,70
2182,2,900a168b,2695940,485,67,537,51
2183,2,c02e3c3e,2694038,579,74,437,60
2184,2,60527b01,2669664,528,61,497,61
2185,2,05e36af6,2547976,476,58,535,58
2186,2,a0db2fe9,2642000,529,49,551,60
2187,2,20d763eb,2707936,432,53,524,62
2188,2,75b349d4,2603472,526,65,514,79
2189,2,85ab26de,2524142,478,82,503,70
2190,2,e57e3594,2722320,501,64,536,69
2191,2,e01e3d0b,2777084,520,57,487,54
2192,2,102252bc,2790336,572,80,570,63
2193,2,3516532b,2516534,460,50,503,59
2194,2,b5fb0dfc,2641816,540,71,526,65
2195,2,95af067e,2785280,499,59,498,54
2196,2,55465281,2658588,501,58,472,71
2197,2,806e3c94,2656676,493,66,498,53
2198,2,e53e351c,2626928,527,64,595,73
2199,2,70d34361,2559932,458,50,469,54
2200,2,c04a3e2b,2628847,554,77,495,40
2201,2,e5df2de3,2592984,487,73,478,77
2202,2,20b361d6,2640784,482,61,491,77
2203,2,95cf0ccb,2604556,503,60,547,78
2204,2,908f06eb,2768528,509,76,518,59
2205,2,e57a3794,2692464,532,73,462,41
2206,2,f5fb0f54,2852938,537,60,554,67
2207,2,65127b23,2649096,488,66,510,82
2208,2,5522503e,2608336,447,54,557,79
2209,2,95cb0443,2603172,544,73,555,74
2210,2,60b3637c,2675540,490,63,557,84
2211,2,65d76149,2653468,544,67,503,57
2212,2,6536711c,2624888,453,53,516,69
2213,2,c08f26e3,2741070,565,64,521,56
2214,2,c0cf24c9,2854320,524,63,420,66
2215,2,b09b05e1,2632016,480,61,535,68
2216,2,1062581c,2760528,529,80,484,57
2217,2,35f34b76,2754916,519,59,518,74
2218,2,15a74ad6,2583380,516,61,537,61
2219,2,755653a1,2526156,493,57,501,50
2220,2,35f74b5c,2783488,516,63,499,67
2221,2,00c360c9,2585892,524,74,552,62
2222,2,60767914,2531092,461,59,498,50
2223,2,15025203,2788528,469,61,508,74
2224,2,30d343eb,2672868,515,64,506,66
2225,2,d54a1c23,2515514,532,72,491,75
2226,2,40427009,2633968,504,54,470,52
2227,2,65b3617e,2760190,479,69,515,62
2228,2,150258a1,2814544,520,50,473,54
2229,2,35b341d6,2680368,507,62,504,61
2230,2,2072739e,2538406,602,75,546,76
2231,2,85cb2ce1,2586862,574,64,495,59
2232,2,25f36b7c,2638020,495,60,515,68
2233,2,e51e3d8b,2792742,559,70,504,52
2234,2,d50e1c23,2718136,502,69,522,63
2235,2,7512532b,2689368,539,52,491,61
2236,2,d54e1e8b,2657944,514,69,463,59
2237,2,b0bb0f76,2532291,523,59,506,74
2238,2,c58f2ee3,2726640,538,68,559,66
2239,2,00e36254,2702672,507,73,500,63
2240,2,850e3e83,2846584,522,80,556,58
2241,2,00427a81,2624878,551,73,489,52
2242,2,40667034,2669414,505,69,529,77
2243,2,70b343de,2577796,512,68,545,69
2244,2,35b74974,2773424,535,70,533,61
2245,2,4002782b,2660004,513,64,482,65
2246,2,c5cf266b,2643624,569,77,471,56
2247,2,954e1cab,2698608,432,64,502,75
2248,2,a01e3f09,2776410,485,47,540,69
2249,2,00467003,2608456,459,58,495,60
2250,2,c02a341e,2742864,509,62,485,57
2251,2,558740c9,2597566,503,53,535,55
2252,2,a57a3594,2808504,527,76,508,53
2253,2,a0fb255c,2667208,569,70,494,38
2254,2,954e1609,2666906,458,71,492,75
2255,2,605673ab,2633772,519,54,527,61
2256,2,55c740eb,2533281,484,66,487,67
2257,2,10a340dc,2711148,487,57,553,97
2258,2,e0bb257c,2618296,518,60,525,66
2259,2,a03e3f1e,2628288,494,54,470,63
2260,2,a53e3fbc,2651396,473,55,564,72
2261,2,a5bb275e,2759922,565,68,496,76
2262,2,40067803,2661898,489,76,502,67
2263,2,f5df07e9,2809840,529,61,466,50
2264,2,f59b076b,2528452,544,72,524,69
2265,2,00c36aeb,2548544,574,73,451,53
2266,2,10625a34,2801344,523,58,457,69
2267,2,90ef06d4,2516668,543,72,546,72
2268,2,e51a352b,2787984,484,61,479,66
2269,2,25936b43,2525750,502,64,478,58
2270,2,50834069,2687600,529,80,529,64
2271,2,45836aeb,2651724,535,58,491,57
2272,2,6012798b,2676712,499,63,532,47
2273,2,70765b96,2621544,521,68,466,43
2274,2,b03e151e,2758528,508,53,522,64
2275,2,b55a1701,2854184,615,63,485,66
2276,2,e5bf277c,2661728,543,68,483,55
2277,2,e53a373c,2524420,565,69,453,59
2278,2,f57a173e,2582588,443,68,523,85
2279,2,b0ff0df4,2522616,498,56,608,85
2280,2,201271a1,2614424,556,70,519,67
2281,2,50a3485e,2806672,552,66,483,56
2282,2,55025a03,2705568,595,90,526,69
2283,2,05e36adc,2644648,538,57,531,76
2284,2,a05e3d23,2711960,494,56,483,55
2285,2,954e14a1,2663200,493,51,561,74
2286,2,5506528b,2644305,456,63,486,59
2287,2,154258a3,2623200,536,67,524,67
2288,2,00c7686b,2667440,458,51,522,70
2289,2,20b361fc,2662930,507,81,527,65
2290,2,a07a3f34,2721620,469,65,521,66
2291,2,253673b4,2743792,502,69,516,74
2292,2,f0ff07de,2714212,490,57,503,50
2293,2,90ab0cd4,2818048,484,69,509,69
2294,2,f01a1523,2750552,468,57,516,60
2295,2,659763e1,2611352,549,71,541,76
2296,2,c5cb2ec3,2652624,565,70,510,69
2297,2,a51a35a9,2680524,495,46,523,60
2298,2,05a76876,2670688,490,68,530,67
2299,2,10a34a56,2622872,536,47,554,82
2300,2,d52e1636,2511332,534,59,554,61
2301,2,f07e1734,2768280,484,53,485,54
2302,2,a09b256b,2768800,532,80,510,64
2303,2,e01e3589,2648656,520,79,502,67
2304,2,852e3c3c,2517703,592,69,467,54
2305,2,1546580b,2660256,560,62,524,68
2306,2,00e3607c,2687710,544,79,504,69
2307,2,05e362fc,2856648,496,69,542,67
2308,2,50c34a6b,2621880,525,61,537,79
2309,2,a09b2fc1,2646572,525,60,485,64
2310,2,10c340c9,2620448,521,68,476,66
2311,2,25d363c3,2640980,531,69,521,52
2312,2,45067a0b,2649128,514,70,511,65
2313,2,90ab0c54,2632472,557,64,577,72
2314,2,c06a341c,2575610,507,64,453,56
2315,2,954e1c09,2566268,492,69,527,66
2316,2,a03a371c,2587178,496,70,535,68
2317,2,60527181,2646480,587,78,572,61
2318,2,45e7607c,2660699,496,68,482,62
2319,2,05a76874,2650268,537,65,553,76
2320,2,802a3e9c,2519896,545,76,556,67
2321,2,800a3c89,2748192,541,68,551,75
2322,2,c5cb2cc3,2651440,506,47,531,59
2323,2,15834ac9,2775960,468,64,526,69
2324,2,85eb2e74,2511486,477,61,510,55
2325,2,00067801,2756140,530,71,479,48
2326,2,00627896,2586112,518,53,532,59
2327,2,15065a89,2612568,565,61,539,61
2328,2,f59b0dc9,2682728,504,56,497,58
2329,2,50c34863,2619368,490,59,472,69
2330,2,b57e1d3e,2679376,508,63,505,57
2331,2,55834261,2720464,540,60,485,63
2332,2,40a3685e,2713464,499,61,534,73
2333,2,2056730b,2652824,487,68,500,61
2334,2,15c74ac3,2653880,480,58,530,71
2335,2,b5ff0fd6,2693324,446,44,489,72
2336,2,75934341,2529024,459,53,491,58
2337,2,05c76041,2626784,507,76,551,79
2338,2,70165929,2829304,491,58,562,78
2339,2,a01a37a3,2585268,521,71,579,68
2340,2,10a7425e,2652592,495,55,559,66
2341,2,00a368f4,2655496,543,60,512,70
2342,2,70b74bf6,2687792,493,59,561,72
2343,2,b0ff05de,2642540,475,68,535,57
2344,2,004272a3,2686638,539,68,553,53
2345,2,c02e3494,2576657,535,55,451,69
2346,2,e03a3d3c,2661800,557,73,522,71
2347,2,a5fb257c,2768992,516,50,539,64
2348,2,40c36269,2651160,503,49,520,64
2349,2,f09b0fe9,2625832,525,63,550,69
2350,2,20b76bd4,2533436,474,58,537,57
2351,2,15425229,2666700,529,76,496,65
2352,2,f05e1701,2607930,467,61,535,72
2353,2,65367114,2696992,481,56,512,56
2354,2,15c34a4b,2520620,557,76,521,59
2355,2,f53e1534,2526704,519,60,469,37
2356,2,906a1c94,2605800,532,51,501,54
2357,2,b51a17a3,2597368,549,58,496,58
2358,2,a03a35b6,2660972,483,62,495,51
2359,2,10465aab,2602688,492,63,505,59
2360,2,2556718b,2846016,562,67,461,65
2361,2,10265a9c,2649984,507,59,541,71
2362,2,854e3689,2571810,533,61,531,64
2363,2,d5ab0c56,2542194,536,59,453,46
2364,2,854e3609,2759232,461,51,506,67
2365,2,808f24c9,2595704,545,74,503,49
2366,2,5562581e,2625992,489,73,500,45
2367,2,b53e171e,2724800,544,84,497,56
2368,2,802e341e,2811524,496,68,534,68
2369,2,65f36376,2651948,490,58,514,58
2370,2,75325936,2706128,487,64,499,67
2371,2,e5bb2df4,2779360,491,58,475,57
2372,2,65767b96,2684244,496,47,512,61
2373,2,50a348f6,2773872,544,77,501,64
2374,2,55e34a76,2521664,579,74,462,55
2375,2,85cf2ee3,2694612,508,61,584,70
2376,2,f55a1f81,2680672,566,72,519,68
2377,2,004678a9,2842864,535,69,553,68
2378,2,806a3cbe,2501976,508,53,522,53
2379,2,a55e3f2b,2757680,467,58,477,67
2380,2,65976b43,2638032,555,66,549,57
2381,2,70525101,2772856,549,64,535,67
2382,2,60327b3c,2652952,542,69,516,60
2383,2,b5df05c3,2794528,500,74,519,64
2384,2,a0bb25f6,2633325,469,56,506,60
2385,2,550652ab,2527812,499,61,520,69
2386,2,60b361dc,2816832,523,70,500,54
2387,2,10a34276,2780864,559,72,443,53
2388,2,a0bb2754,2638676,526,72,522,55
2389,2,b0bb0754,2565150,501,67,541,69
2390,2,c54e3621,2640260,484,61,557,83
2391,2,60167b03,2664160,469,54,511,67
2392,2,45067a83,2638592,571,83,449,56
2393,2,85cf26e3,2745500,579,68,530,65
2394,2,d52a1e9c,2606476,529,58,541,73
2395,2,a57a3714,2618604,507,73,532,75
2396,2,e5ff2d74,2630516,489,63,542,68
2397,2,1002528b,2543647,507,68,451,53
2398,2,65f36956,2795744,525,54,584,77
2399,2,158342cb,2533664,453,65,533,69
2400,2,c08b264b,2757000,469,47,493,63
2401,2,659769eb,2661928,481,73,498,55
2402,2,40427221,2665396,528,80,559,71
2403,2,908b0ee9,2685608,503,58,512,69
2404,2,e57a3fb4,2516888,521,77,519,59
2405,2,d52a1cbe,2803996,557,70,540,80
2406,2,900e1c09,2663912,545,84,511,61
2407,2,705259a1,2774920,519,68,496,52
2408,2,904e16a3,2668256,509,66,511,70
2409,2,850a3689,2785136,510,68,459,63
2410,2,25767b3e,2621144,458,60,422,48
2411,2,75b34154,2613904,548,72,556,57
2412,2,45c76ae1,2638916,552,76,540,75
2413,2,0066723c,2618504,539,83,496,59
2414,2,10a340dc,2563722,510,69,520,66
2415,2,902a1e9c,2860224,496,58,515,76
2416,2,90eb0cd6,2617444,510,55,506,59
2417,2,80eb26dc,2582764,502,55,553,60
2418,2,f0db0f63,2641530,530,70,504,62
2419,2,7052512b,2512732,482,72,497,58
2420,2,a01e3583,2741624,543,69,492,59
2421,2,a0db2d4b,2652446,519,69,491,73
2422,2,954e1601,2618592,579,74,515,78
2423,2,d54e1421,2665392,543,80,498,51
2424,2,d50a140b,2627393,533,75,587,60
2425,2,004678ab,2836488,496,65,549,70
2426,2,40c36841,2611364,488,49,507,71
2427,2,40e362d4,2640184,445,60,502,65
2428,2,00876ac9,2638608,515,47,503,65
2429,2,35d34363,2820096,476,68,518,59
2430,2,506250b4,2845564,547,65,441,57
2431,2,85eb24f6,2624620,557,74,519,69
2432,2,b03e1d3e,2653004,462,58,508,74
2433,2,a0ff2d54,2628758,514,64,449,61
2434,2,e5bf2576,2680088,506,61,506,78
2435,2,a53a3db6,2681030,504,69,508,54
2436,2,954e1e2b,2512956,513,63,515,64
2437,2,f01e1d23,2589528,503,59,521,64
2438,2,20d36343,2541304,576,71,553,71
2439,2,c56a369e,2679648,512,60,516,64
2440,2,450278a1,2648636,526,69,527,64
2441,2,00876249,2754244,513,73,573,68
2442,2,d54e1e09,2698352,451,64,487,68
2443,2,a5df27cb,2530284,552,61,505,61
2444,2,5522589c,2855352,505,68,541,65
2445,2,35525323,2544056,478,64,492,63
2446,2,751253a9,2625146,514,76,544,83
2447,2,404678a9,2629518,500,68,521,56
2448,2,a5bb257c,2648992,540,64,583,90
2449,2,4546720b,2513748,491,79,481,50
2450,2,802a3e14,2504424,483,71,505,52
2451,2,05a7605e,2526228,548,60,497,51
2452,2,30d74bc1,2613706,552,83,486,59
2453,2,10c34ac3,2624836,538,64,502,68
2454,2,a09b2de3,2537910,533,72,558,77
2455,2,35d749c1,2608500,465,55,481,55
2456,2,c02e369e,2522238,494,60,546,71
2457,2,45067829,2677424,514,61,479,55
2458,2,35d3496b,2529100,531,47,552,57
2459,2,856a3cbe,2705316,528,66,473,60
2460,2,80cf2641,2629932,505,76,474,58
2461,2,c06e3c16,2707548,480,62,473,54
2462,2,500252ab,2646849,528,67,453,53
2463,2,00e76056,2681963,487,51,568,62
2464,2,20367934,2795248,463,72,564,69
2465,2,c56a36be,2850388,469,70,559,82
2466,2,e0db2de1,2619128,525,51,426,45
2467,2,854e3621,2648416,513,64,521,72
2468,2,108348c3,2596996,489,58,558,55
2469,2,902a141c,2640968,508,73,536,63
2470,2,80eb26f6,2629736,498,59,558,66
2471,2,75525b23,2504648,524,51,486,53
2472,2,6016798b,2526838,467,54,545,63
2473,2,20976941,2838464,519,71,450,56
2474,2,95cf0c43,2695452,513,61,531,65
2475,2,b53e1f16,2632630,536,74,474,70
2476,2,25936be9,2528759,494,56,499,64
2477,2,5006588b,2619104,561,78,539,75
2478,2,e0bb2df4,2664416,504,53,515,67
2479,2,a0ff2d56,2593104,497,62,514,54
2480,2,00e36a76,2715440,572,75,482,63
2481,2,a5db2761,2827008,534,63,506,63
2482,2,a55e378b,2755500,524,75,534,77
2483,2,e05a3dab,2567043,524,61,497,70
2484,2,4542708b,2516012,493,61,562,64
2485,2,00e362d6,2813392,433,53,471,63
2486,2,40467209,2764672,567,74,527,71
2487,2,45a3687e,2703904,525,64,539,66
2488,2,25767394,2727148,623,90,533,64
2489,2,05627a9e,2536976,499,60,488,56
2490,2,85ab2c5e,2785488,515,68,517,67
2491,2,65b361fe,2694176,519,62,586,78
2492,2,d5eb0cf4,2526948,528,60,554,76
2493,2,558342c3,2626718,569,78,541,63
2494,2,15e74a7c,2517020,486,72,555,63
2495,2,60567ba1,2688648,494,51,560,78
2496,2,15e742d6,2619888,518,69,475,61
2497,2,e03e353c,2705536,523,63,494,56
2498,2,35725b1c,2685296,472,62,525,70
2499,2,a0db274b,2642537,499,74,522,57
2500,2,00876a43,2564858,497,54,550,58
2501,2,90ab065c,2636520,476,54,479,61
2502,2,15225a3e,2592404,483,62,580,61
2503,2,a0ff25f4,2624996,491,63,570,77
2504,2,c08b26e9,2606144,530,64,507,73
2505,2,00a768fe,2597256,542,67,539,64
2506,2,e57a351e,2656840,506,64,507,72
2507,2,856e3eb4,2719436,595,79,496,68
2508,2,d5eb0654,2668838,497,71,516,83
2509,2,b03e15b4,2820664,505,53,539,69
2510,2,60b7697c,2634956,483,66,524,64
2511,2,c04a3489,2587924,520,70,467,52
2512,2,c02e3ebc,2661472,510,62,497,63
2513,2,d5ab0c7e,2610900,527,64,496,70
2514,2,709349c3,2600796,547,71,532,57
2515,2,e05a3f09,2667216,547,90,457,58
2516,2,80ab245e,2770200,516,67,496,62
2517,2,25f369de,2633777,476,61,560,53
2518,2,e5df2749,2526586,532,53,507,63
2519,2,20f361f6,2586480,476,57,552,66
2520,2,65b36956,2670464,516,62,508,68
2521,2,00836263,2614272,521,63,542,72
2522,2,95af0efc,2534230,497,69,496,73
2523,2,35165b01,2625464,496,55,475,71
2524,2,40627a1c,2613409,535,63,518,72
2525,2,2572711c,2718880,470,47,550,69
2526,2,c06a343e,2634440,522,50,540,72
2527,2,25b36b56,2778704,470,66,485,55
2528,2,4002722b,2652428,496,59,495,55
2529,2,c0cf2e6b,2642520,511,65,471,55
2530,2,80ab26dc,2594008,515,69,501,64
2531,2,55065a29,2623432,555,66,568,50
2532,2,a03e3d96,2716496,541,75,528,53
2533,2,30d343e1,2515462,529,76,531,50
2534,2,95af04d4,2685738,531,62,475,62
2535,2,00027a89,2793984,502,55,502,56
2536,2,d08f04e9,2527520,593,65,481,55
2537,2,65f36b7e,2612328,522,79,537,76
2538,2,a59f254b,2638328,535,72,525,65
2539,2,4542780b,2695220,462,50,485,49
2540,2,f05e1d2b,2637536,487,59,527,72
2541,2,359341cb,2630068,522,73,509,68
2542,2,15265096,2655080,540,68,529,55
2543,2,902a1cbe,2808780,509,47,492,66
2544,2,15e74876,2510752,445,49,492,73
2545,2,800a3e83,2645932,577,72,389,45
2546,2,55665a3e,2607260,516,61,484,63
2547,2,55625034,2665510,469,54,482,59
2548,2,55c740e3,2625774,469,54,475,58
2549,2,a0bb25f4,2642330,509,56,438,45
2550,2,25167321,2587916,513,61,419,50
2551,2,f0fb0ff6,2705960,538,60,566,75
2552,2,40e36254,2605460,573,76,502,57
2553,2,d08f0c63,2671400,559,57,557,75
2554,2,65d36369,2546132,510,62,476,56
2555,2,20767994,2771984,531,58,545,75
2556,2,4022789c,2610769,520,68,545,77
2557,2,a05a3781,2700048,552,66,471,50
2558,2,55c34263,2855156,508,62,467,54
2559,2,954e1481,2667431,501,72,575,76
2560,2,85cf2e6b,2827650,538,68,518,73
2561,2,50e34054,2803448,529,54,529,63
2562,2,25127323,2626800,465,56,539,67
2563,2,008762c9,2734160,501,70,555,76
2564,2,c5ef26d6,2603888,536,64,499,68
2565,2,00027223,2635908,552,59,540,83
2566,2,a59b25e1,2593492,454,50,536,52
2567,2,d54a1629,2581912,532,73,530,71
2568,2,c02a361c,2684056,505,59,489,45
2569,2,35525ba1,2673620,485,71,518,60
2570,2,40a7607c,2567791,487,66,480,66
2571,2,b07a1f96,2697564,537,68,553,65
2572,2,d02e1cb4,2524801,520,64,564,66
2573,2,f03a1d3e,2770248,478,56,493,65
2574,2,c5af2edc,2694916,510,63,518,73
2575,2,70974beb,2633530,485,57,540,70
2576,2,60527129,2685638,517,70,477,66
2577,2,90ef06fe,2745424,464,49,482,45
2578,2,40027223,2541996,464,57,519,60
2579,2,e5bb27dc,2543882,488,67,493,71
2580,2,55c74043,2631280,556,73,505,66
2581,2,05267894,2580865,480,68,504,63
2582,2,35365314,2684378,492,64,524,73
2583,2,e0db2f63,2654566,516,65,488,60
2584,2,e0ff2576,2704712,528,64,463,46
2585,2,05c368e1,2698504,512,67,491,59
2586,2,257679b4,2529149,450,61,536,67
2587,2,45c7604b,2650156,467,62,488,59
2588,2,45467223,2745144,486,74,490,47
2589,2,e03a3d1e,2643244,492,64,495,66
2590,2,30d74341,2576120,489,76,494,66
2591,2,d5cb066b,2673960,484,49,475,71
2592,2,70f34354,2602556,474,63,525,63
2593,2,45267896,2662710,518,62,537,71
2594,2,902a169c,2652672,514,53,525,58
2595,2,952a1616,2784370,488,58,467,45
2596,2,05667096,2698880,541,65,510,71
2597,2,d02a1e3c,2648252,510,63,521,69
2598,2,0002720b,2767164,552,62,505,54
2599,2,b0bb0ff4,2566646,515,54,498,54
2600,2,c06a3494,2687458,544,60,481,51
2601,2,b51e1f2b,2676494,542,65,508,69
2602,2,20527b83,2725848,478,47,575,77
2603,2,0502702b,2525516,557,73,499,76
2604,2,c08f2c69,2603814,536,76,485,59
2605,2,a01e3f2b,2559564,507,70,485,51
2606,2,b5bf0f7e,2517532,527,70,488,64
2607,2,b55a1501,2650384,463,59,501,62
2608,2,0062723c,2588368,528,61,559,78
2609,2,10e74256,2508736,523,73,532,73
2610,2,108748c9,2609003,471,76,511,62
2611,2,854a36a9,2767072,457,59,542,56
2612,2,d0af06d6,2645196,513,52,525,56
2613,2,70165b09,2653139,503,50,572,75
2614,2,954a1ca9,2642092,508,60,521,72
2615,2,95eb0ede,2661844,505,72,509,67
2616,2,35b74174,2690143,490,67,523,75
2617,2,10e34074,2724256,542,66,497,63
2618,2,5022501c,2770596,547,68,538,80
2619,2,804e3401,2692182,518,62,450,56
2620,2,1522581c,2638590,509,62,448,62
2621,2,70565109,2728712,502,57,539,65
2622,2,65767bb6,2756448,549,66,478,65
2623,2,f07a173e,2664556,519,71,510,63
2624,2,d0cb0441,2663184,553,68,501,69
2625,2,c0ab26d6,2532916,517,69,541,71
2626,2,158742e9,2642466,468,54,511,67
2627,2,952e1e16,2776440,513,65,515,66
2628,2,55a74276,2533372,486,68,502,77
2629,2,a07a3596,2725648,508,69,532,70
2630,2,40a36256,2576888,498,54,522,65
2631,2,70f34bde,2843480,468,59,565,69
2632,2,f05e1d81,2719012,536,72,550,75
2633,2,50e7405c,2518060,533,53,498,83
2634,2,902e141e,2783168,509,60,531,65
2635,2,85af24de,2659432,488,57,565,79
2636,2,60f363f6,2619156,474,56,557,68
2637,2,c52a3c96,2765016,558,61,487,62
2638,2,908b0ec3,2773912,519,69,524,72
2639,2,35d74961,2634534,524,61,502,79
2640,2,b55e1f01,2851824,531,56,486,61
2641,2,f5ff0f74,2669940,519,80,546,66
2642,2,4026729e,2714714,500,65,530,70
2643,2,15665ab4,2655840,516,53,513,56
2644,2,40876a4b,2631634,540,76,534,65
2645,2,05e760de,2540108,534,67,581,64
2646,2,55e742d4,2815368,567,76,540,70
2647,2,c58b2ccb,2536488,477,48,507,65
2648,2,a57e3d36,2663208,488,64,468,53
2649,2,55465823,2607880,516,66,510,54
2650,2,90ab0c7e,2528824,505,68,542,62
2651,2,a09f27c1,2633412,547,61,484,62
2652,2,d5ef0654,2636461,542,56,467,59
2653,2,30b74bd4,2631064,469,59,504,66
2654,2,c5eb247c,2591245,488,63,585,71
2655,2,00227a1e,2573408,504,67,528,70
2656,2,7576513c,2614872,481,68,555,73
2657,2,20b761d6,2605968,486,65,458,59
2658,2,e0bf2ff6,2771668,594,65,571,70
2659,2,e07e3f34,2542660,465,58,538,58
2660,2,609361e9,2521356,479,59,544,66
2661,2,906a1cb4,2638804,498,59,552,60
2662,2,808f2c63,2844516,538,69,464,59
2663,2,75325bbc,2524680,506,52,583,72
2664,2,40e76ad6,2796064,493,62,496,67
2665,2,705653ab,2690944,537,68,474,63
2666,2,55874ae3,2678608,550,72,577,69
2667,2,10665296,2764168,519,61,522,64
2668,2,60f763dc,2716112,486,69,526,65
2669,2,906e1eb6,2551112,472,56,532,64
2670,2,e5bf255e,2808040,558,60,497,52
2671,2,e59f2d69,2642332,518,70,528,66
2672,2,95cf0661,2600460,494,60,536,60
2673,2,b5fb057c,2659623,574,75,460,54
2674,2,e0ff257e,2735360,443,61,545,62
2675,2,c52a3436,2643894,508,66,459,57
2676,2,30b7497c,2744800,550,87,582,70
2677,2,f57e1d96,2559500,523,60,536,72
2678,2,95ab0474,2746562,557,70,461,69
2679,2,55425a21,2806326,507,65,528,65
2680,2,b05a1da1,2774160,575,71,546,60
2681,2,f0fb057e,2757476,472,69,534,62
2682,2,85af26d6,2757858,516,66,559,69
2683,2,d0cb06e3,2818128,552,73,484,60
2684,2,f5bf075e,2622944,483,62,534,56
2685,2,952e1634,2631792,444,61,567,80
2686,2,60527b2b,2723280,461,53,513,63
2687,2,65936bc9,2599902,574,63,529,73
2688,2,15874a6b,2601344,518,59,489,49
2689,2,a5bb257c,2643725,527,54,529,60
2690,2,35165183,2604532,512,59,518,72
2691,2,95cf0ce9,2787080,455,62,454,57
2692,2,7532519e,2526496,491,59,506,53
2693,2,a05e37a1,2827136,490,64,511,58
2694,2,c5eb2e54,2738584,523,73,480,53
2695,2,152652bc,2569816,513,62,501,56
2696,2,f5fb0f54,2534944,523,74,484,64
2697,2,05c768c9,2656344,542,61,461,50
2698,2,65b76376,2600580,517,79,465,68
2699,2,b03a1f1c,2603608,513,66,549,66
2700,2,2097696b,2688712,523,65,538,78
2701,2,50a34274,2791784,515,74,502,52
2702,2,15c342e3,2646848,442,55,535,78
2703,2,f59f0fc1,2773000,502,63,520,65
2704,2,35325b14,2585036,506,73,446,67
2705,2,500252a9,2601604,528,68,544,59
2706,2,b59f0541,2774480,518,65,559,62
2707,2,50c348e1,2666299,622,72,544,60
2708,2,952a1c96,2752732,501,77,551,72
2709,2,95ab0cfc,2695544,471,60,516,73
2710,2,b5db05eb,2626976,530,72,534,65
2711,2,a0bb2fde,2811504,496,62,496,55
2712,2,d06e1434,2678120,472,70,498,48
2713,2,20727b1e,2656492,508,54,525,69
2714,2,852e3eb4,2783952,459,55,539,63
2715,2,55c34863,2774440,498,55,524,58
2716,2,d5ef0e5e,2726708,467,57,563,70
2717,2,802a34be,2631303,467,64,587,85
2718,2,c04a3c01,2731440,512,57,532,66
2719,2,15e74074,2784662,487,64,524,71
2720,2,d52a1eb4,2537588,500,54,506,76
2721,2,f09f0f49,2668740,524,55,531,74
2722,2,b57a1f9c,2671616,467,58,544,72
2723,2,30b341d4,2702608,529,66,458,69
2724,2,65d76163,2517684,530,72,541,71
2725,2,c02a343e,2614494,519,78,508,55
2726,2,d04a1681,2608332,468,61,516,73
2727,2,a03a3d9c,2645564,513,68,452,51
2728,2,45227294,2588188,526,68,486,54
2729,2,00a368f6,2786168,551,72,502,72
2730,2,e0df25e1,2612640,495,52,486,74
2731,2,40e768d4,2737864,503,68,467,57
2732,2,f55e1d29,2533856,527,55,469,61
2733,2,80af2654,2631560,487,61,535,73
2734,2,90ef06f4,2648281,463,60,546,57
2735,2,85ef2cdc,2694120,453,61,558,57
2736,2,05427203,2635728,574,82,468,55
2737,2,b0fb0576,2741504,511,59,439,51
2738,2,906e1c1e,2574392,529,60,526,68
2739,2,e53a37be,2642912,485,53,589,75
2740,2,55834049,2780946,519,64,452,54
2741,2,30725b34,2702080,564,89,451,58
2742,2,c00e3429,2801680,521,65,499,67
2743,2,75765334,2628360,521,65,475,72
2744,2,e5bb2dd4,2584984,520,54,491,61
2745,2,00267a3c,2533098,472,56,495,65
2746,2,65167321,2758704,503,68,573,70
2747,2,05a76a5e,2585984,421,50,557,78
2748,2,35765914,2717784,503,61,497,70
2749,2,3536513e,2675028,496,57,475,71
2750,2,95ab0ef6,2755224,509,66,566,73
2751,2,d0af0ed6,2592272,526,59,519,64
2752,2,b5ff0dfc,2797312,503,78,535,70
2753,2,70974369,2651044,582,68,487,71
2754,2,854e3c21,2778248,520,63,453,53
2755,2,a0fb27f4,2524792,500,64,497,63
2756,2,050278a3,2581892,448,56,503,63
2757,2,a03e3d1e,2515204,515,64,541,74
2758,2,3516590b,2531344,518,50,546,50
2759,2,554252a3,2640232,503,69,579,73
2760,2,65567909,2623296,543,68,555,59
2761,2,f09b05c9,2663388,478,51,505,59
2762,2,e5bf277e,2660276,535,56,514,65
2763,2,657671be,2660030,530,61,555,71
2764,2,e05a3d29,2619008,492,71,533,79
2765,2,d04a14a1,2696108,556,72,479,50
2766,2,50e34a74,2661728,497,64,475,58
2767,2,b07e1f14,2766992,486,67,510,62
2768,2,30565b8b,2534792,522,72,523,66
2769,2,b09b0f61,2769248,495,67,524,63
2770,2,601271a1,2687768,521,58,596,75
2771,2,75b7417c,2686245,481,60,542,54
2772,2,1526581c,2713296,535,67,520,58
2773,2,e5bb2756,2655368,562,72,492,46
2774,2,45267894,2576080,453,52,489,69
2775,2,f0bf0dfe,2802650,517,72,506,79
2776,2,b01e17a1,2592672,492,59,567,65
2777,2,20b36176,2649252,442,56,507,57
2778,2,b09f0543,2694096,572,78,474,55
2779,2,a07e3714,2515470,462,51,477,61
2780,2,05027023,2654904,508,64,440,55
2781,2,45427a23,2618200,556,68,494,47
2782,2,b03a1d36,2792072,551,64,506,74
2783,2,55225816,2599984,464,55,514,73
2784,2,35765bb6,2633668,572,67,515,68
2785,2,45427a01,2525476,546,81,473,55
2786,2,a05e37ab,2632504,547,62,560,83
2787,2,a5fb275e,2693284,522,78,505,64
2788,2,55a74054,2546216,471,63,516,63
2789,2,20767394,2694096,455,55,474,63
2790,2,40267814,2845232,520,59,555,67
2791,2,00027089,2524328,477,60,429,53
2792,2,95ef0cd6,2520768,501,68,495,56
2793,2,05067289,2766640,489,71,508,63
2794,2,65727b94,2608280,505,85,483,60
2795,2,10665016,2608722,522,79,471,72
2796,2,10e34a54,2619790,490,59,549,73
2797,2,f09b05e3,2679076,535,76,513,50
2798,2,e09b2f43,2659188,467,71,511,66
2799,2,35f34bde,2504088,517,61,543,72
2800,2,c04e3e29,2772560,520,62,496,75
2801,2,1087484b,2631777,550,62,509,62
2802,2,c52a3c1e,2649104,511,64,473,46
2803,2,20f76356,2630632,562,71,554,69
2804,2,50c348c1,2691200,487,73,464,64
2805,2,05a360f6,2544740,495,64,533,70
2806,2,b03e1f1e,2823288,507,68,503,63
2807,2,b01a172b,2624248,421,38,506,69
2808,2,15665a3c,2612616,558,85,514,64
2809,2,15025aab,2537868,516,63,498,56
2810,2,257671b6,2771624,492,53,561,82
2811,2,c5ab265c,2780672,547,76,498,51
2812,2,854e3623,2521908,452,51,582,70
2813,2,f57e1f34,2520129,492,60,540,65
2814,2,954a1c89,2639304,493,52,472,66
2815,2,c50a3681,2537300,535,66,536,67
2816,2,65f36954,2710544,477,63,527,71
2817,2,e0df2f49,2774544,458,59,519,75
2818,2,05c36049,2570732,513,66,482,58
2819,2,f09f074b,2816904,534,52,505,53
2820,2,85cf246b,2657084,468,58,526,72
2821,2,357653b4,2637272,462,45,503,55
2822,2,c00e3683,2609576,566,65,520,49
2823,2,d52a1494,2616420,467,56,572,79
2824,2,25d76163,2665792,578,78,524,53
2825,2,e57a3dbe,2688678,501,56,520,60
2826,2,856e3634,2763182,523,62,451,52
2827,2,108348e9,2853220,468,58,542,73
2828,2,a05e3783,2558344,537,63,515,65
2829,2,60f36bd4,2656520,561,71,518,67
2830,2,45e76056,2633486,589,73,476,52
2831,2,808f2e4b,2525082,546,75,494,69
2832,2,408768e1,2626608,499,50,485,64
2833,2,203679b6,2786568,499,59,472,56
2834,2,15a34a54,2647972,489,59,505,62
2835,2,c0cb24c1,2642860,532,66,477,60
2836,2,85af265e,2505950,524,78,532,76
2837,2,b09b0763,2818784,494,59,504,65
2838,2,30525301,2589360,502,54,490,55
2839,2,e09f2de3,2531000,497,54,606,79
2840,2,c5ef24dc,2696540,506,68,554,68
2841,2,05227a14,2787032,478,57,474,56
2842,2,c58f2443,2649756,527,75,488,53
2843,2,e57a3716,2721416,520,59,562,80
2844,2,25b3617e,2642196,506,73,502,67
2845,2,70d741e3,2626320,582,85,508,68
2846,2,d54a16a9,2721252,535,63,476,53
2847,2,b53e1f14,2615928,494,72,463,51
2848,2,e53e3796,2773440,536,63,506,70
2849,2,e09f2743,2734736,482,56,554,75
2850,2,c54e34a9,2617749,503,64,562,72
2851,2,30565103,2666496,496,71,523,59
2852,2,c5eb2ef4,2720352,489,58,514,67
2853,2,5006502b,2697760,550,82,488,63
2854,2,259363c9,2521286,481,51,487,73
2855,2,35f343d4,2769096,513,68,508,77
2856,2,f53e1714,2683416,539,62,530,63
2857,2,a05a370b,2520224,453,55,495,63
2858,2,20127ba3,2507038,523,64,498,69
2859,2,20767914,2779072,495,63,508,66
2860,2,c54e3403,2786788,573,75,502,63
2861,2,75165301,2681358,505,67,524,59
2862,2,70d743c9,2539968,527,73,511,78
2863,2,00876863,2778148,562,64,490,62
2864,2,15465821,2638372,464,47,534,70
2865,2,d56e1eb6,2866816,545,62,543,67
2866,2,355659a3,2551842,507,72,521,61
2867,2,30325116,2784928,469,66,485,45
2868,2,60b76156,2637592,519,68,516,64
2869,2,40c3626b,2535118,514,76,500,62
2870,2,55a740de,2664418,548,66,523,57
2871,2,35125189,2531832,472,60,525,61
2872,2,6072739e,2691280,487,50,457,56
2873,2,25b36976,2803584,526,64,474,51
2874,2,205271a9,2609584,534,68,509,50
2875,2,b5df07e1,2788120,487,60,487,56
2876,2,20d36b43,2768832,528,71,586,62
2877,2,a5fb2f74,2690120,475,53,493,65
2878,2,55225016,2633992,534,66,561,80
2879,2,850e3623,2842064,525,59,548,71
```

### Appendix B: Verbatim `r41_routeb_crystal.h` (`SHA-256: 648623495a608fef60dba78072986e168202ca2bd4c48f548ccbab78dedfe257`)
```c
/*
 * R=41 Route B crystal header for R41#06 (r41_routeb_v6.c, P1_WIN_EFF=2^43, M=48, mem_log2=19)
 * Verified unmodified 41-round FIPS-180-4 schedule, dW[6]==0, b=31 (DK=0x80000000).
 * F_14 Br1: dim=13 (|8192|/) vm=0x455ccbb0 vv=0x04004930 parity_eqs=4
 * F_13: mode=0 total=32 sheets=2
 */
#ifndef R41_ROUTEB_CRYSTAL_H
#define R41_ROUTEB_CRYSTAL_H

#ifndef R41_CRYSTAL_NAME
#define R41_CRYSTAL_NAME "PUBLIC_PR4082_R41_06"
#endif

#define B31_DK            0x80000000u
#define S0_DK             0x20040200u
#define RING_CA           0x0b4d133cu
#define RING_CE           0x8aa5001au
#define RING_APM          0xa2140240u
#define RING_W17_REF      0x9cb2d0c2u
#define RING_W16_L        0xfd0c39adu
#define RING_W15_L        0x956a1434u
#define RING_DW16         0xeeffe000u
#define RING_DW15         0x09fe0000u
#define RING_DW14         0x7eabbe80u
#define RING_DW13         0x20c810a2u
#define RING_DW12         0xffdfd000u
#define RING_DW11         0x0c03b9a8u
#define RING_DW10         0xbffe7c41u
#define RING_DW5          0x81544180u

#define CORE_XA           0xa2140240u
#define CORE_ME4          0x201c2000u
#define CORE_VE4          0x20140000u
#define CORE_M_A19        0x22140240u
#define CORE_A1_19        0x02000040u
#define CORE_A2_19        0x20140200u
#define CORE_M_E20        0x00082200u
#define CORE_E1_20        0x00000200u
#define CORE_E2_20        0x00082000u
#define CORE_M_E19        0x20040200u
#define CORE_E1_19        0x20040200u
#define CORE_E2_19        0x00000000u
#define CORE_DE18         0x7ffffe00u

#define CG25_MASK_U0      0x58a91495u
#define CG25_VAL_U0       0x50081084u
#define CG25_MASK_U2      0x50a11494u
#define CG25_VAL_U2       0x40001084u
#define CG25_MASK_U3      0x00000000u
#define CG25_MASK_U4      0x40000200u

/* Single-sheet Br1 F_14 affine subspace (u = ~w14 space) */
#define VMASK_BR1         0x455ccbb0u
#define VVAL_BR1          0x04004930u
#define BR1_VF(b)         (((VMASK_BR1) >> (b)) & 1u)
#define BR1_VV(b)         (((VVAL_BR1)  >> (b)) & 1u)

#define R41_F14_PARITY_EXPR(sp, w_acc) ( \
    ((sp) == 23u) ? ((((w_acc) >> 21u) ^ 1u) & 1u) : \
    ((sp) == 25u) ? ((((w_acc) >> 17u)) & 1u) : \
    ((sp) == 29u) ? ((((w_acc) >> 13u) ^ 1u) & 1u) : \
    ((sp) == 31u) ? ((((w_acc) >> 11u) ^ ((w_acc) >> 28u) ^ 1u) & 1u) : \
    2u \
)

/* F_13 solver mode: 0 = unrolled 32-const Gray walk, 1 = single-sheet extract_f13_affine */
#define R41_F13_MODE      0u
#define R41_F13_TGT       0x00000000u
#define VMASK_F13         0x00000000u
#define VVAL_F13          0x00000000u
#define F13_GRAY_BASE     0x8f387479u
#define F13_GRAY_G0       0x00000080u
#define F13_GRAY_G1       0x00020881u
#define F13_GRAY_G2       0x00460881u
#define F13_GRAY_G3       0x00c20080u
#define F13_GRAY_G4       0x40c60a85u

#define R41_F13_PARITY_EXPR(sp, w_acc) (2u)

/* Joint (W[15] LSB-Echelon) x (Br1 BitWave) parameters (dim=15, |S|=32768, sheets=2, tot=32896) */
#ifndef R41_F15_MODE
#define R41_F15_MODE      1u
#endif
#define R41_F15_W0        0x10225014u
#define R41_F15_DIM       15u
#define R41_F15_STK_BANK  16u
#define R41_F15_STK_AB    4u
/* All 15 LSB-echelon pivot bits: {0,1,3,5,6,7,8,9,10,11,13,18,22,24,30}.
 * Single-bit pivots {1,3,5,7,9,11,18,22,30} have vec = (1u<<b), vec_rot = 1u.
 * Multi-bit pivots  {0,6,8,10,13,24} are handled by the 6-ternary macros below. */
#define R41_F15_PIV_MASK   0x41442febu
#define R41_F15_MULTI_MASK 0x01002541u
#define R41_F15_MULTI_VEC_AT_BIT(b) ( \
    ((b) == 0u)  ? 0x00200015u : \
    ((b) == 6u)  ? 0x00811040u : \
    ((b) == 8u)  ? 0x20100100u : \
    ((b) == 10u) ? 0x80084400u : \
    ((b) == 13u) ? 0x10002000u : \
    ((b) == 24u) ? 0x05000000u : \
    0u \
)
#define R41_F15_MULTI_VEC_ROT_AT_BIT(b) ( \
    ((b) == 0u)  ? 0x00200015u : \
    ((b) == 6u)  ? 0x00020441u : \
    ((b) == 8u)  ? 0x00201001u : \
    ((b) == 10u) ? 0x00200211u : \
    ((b) == 13u) ? 0x00008001u : \
    ((b) == 24u) ? 0x00000005u : \
    0u \
)

#define R41_IMG_DS1_INIT  { \
    0x00205000u, 0x001fd000u, 0x00203000u, 0x001fb000u, \
    0xffe05000u, 0xffdfd000u, 0xffe03000u, 0xffdfb000u  \
}

#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS     16u
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13        6u
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11       5u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10        4u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3         1u
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6         2u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST     65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST   4096u
#endif
#ifndef P1_DFS_ITERS_CALL
#define P1_DFS_ITERS_CALL 2048u
#endif
#ifndef P1_WIN_DFS_ITERS
#define P1_WIN_DFS_ITERS  402653184u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14    128u
#endif
#ifndef P1_R10_DFS_CAP
#define P1_R10_DFS_CAP    1048576u
#define P1_R10_DFS_ITERS  4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK     0xFFFFFFFFu
#endif
#ifndef P1_R6_MASK
#define P1_R6_MASK        0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM    262144u
#define P1_S3_TOT_ITERS   33554432u
#define P1_S3_TOT_LEAVES  4194304u
#define P1_S3_ROOT_CAP    8u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP     16777216u
#define P1_W7_DFS_ITERS   101655296u
#endif

#ifndef R41_WIN_DRAWS
#define R41_WIN_DRAWS     65536u
#endif
#ifndef R41_MAX_CORES
#define R41_MAX_CORES     48u
#endif
#ifndef R41_CORE_BANK
#define R41_CORE_BANK     64u
#endif
#ifndef R41_BM_BITS
#define R41_BM_BITS       512u
#endif
#ifndef R41_CAP_BM_FP
#define R41_CAP_BM_FP     22528u
#endif
#ifndef R41_CAP_A40
#define R41_CAP_A40       41u
#endif
#ifndef R41_CAP_F5_F16
#define R41_CAP_F5_F16    2u
#endif
#ifndef R41_CAP_G1
#define R41_CAP_G1        3u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI       0x000000000014EC0EULL
#define P1_G_WIN_LO       0xFA4A86A36BC51365ULL
#endif
#ifndef R41_G_WIN_HI
#define R41_G_WIN_HI      0x0000006934EC707BULL
#define R41_G_WIN_LO      0x1A40AEEE00000000ULL
#endif

#endif /* R41_ROUTEB_CRYSTAL_H */
```

### Appendix C: Verbatim `r41_routeb_v6.c` (`SHA-256: f294997e74a36cb37da5d6eda4e5466d601cb890c25dd9b39d203a6e4065e7e5`)
```c
/*
 * r41_routeb_v6.c -- Parameterized Two-Phase R=41 Route B Freestanding C99 Super-Engine (v6)
 *
 * Joint (W[15] LSB-Echelon) x (Br1 BitWave) iterative tree pruning + 25b-CG Floating-W[16].
 * Zero precomputed advice (nonuniform_advice_log2_bytes = 0), zero ROM, zero Bloom,
 * zero libc, zero dynamic memory, zero recursion, zero variable shifts, zero signed integers.
 * Compiles cleanly with: gcc -std=c99 -O2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 */
#include <stdint.h>
#include "r41_routeb_crystal.h"

#ifndef R41_F15_MODE
#define R41_F15_MODE 1u
#endif
#ifndef P1_OUTER_BLK
#define P1_OUTER_BLK 16777216u
#endif
#ifndef P1_CAP_W15_STEPS_OUTER
#define P1_CAP_W15_STEPS_OUTER 8192u
#endif
#ifndef P1_CAP_W15_STEPS_BLK
#define P1_CAP_W15_STEPS_BLK 2600000000u
#endif
#ifndef P1_CAP_W15_OPEN_BLK
#define P1_CAP_W15_OPEN_BLK 1150000000u
#endif
#ifndef P1_CAP_W15_POPS_BLK
#define P1_CAP_W15_POPS_BLK 420000000u
#endif
#ifndef P1_CAP_EQ14_OUTER
#define P1_CAP_EQ14_OUTER 512u
#endif
#ifndef P1_CAP_EQ14_BLK
#define P1_CAP_EQ14_BLK 3300000u
#endif
#ifndef P1_CAP_F14_OUTER
#define P1_CAP_F14_OUTER 1024u
#endif
#ifndef P1_CAP_F14_BLK
#define P1_CAP_F14_BLK 2048000u
#endif
#ifndef P1_CAP_DFS_OUTER
#define P1_CAP_DFS_OUTER 65536u
#endif
#ifndef P1_CAP_DFS_BLK
#define P1_CAP_DFS_BLK 500000000u
#endif

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

static const u32 SHA256_IV[8] = {
    0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,
    0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u
};
static const u32 SHA256_K41[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};

static const u32 IMG_DS1_B31[8] = R41_IMG_DS1_INIT;

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation) */
typedef struct {
    u32 AL9, AR9, AL8, AR8, AL7, AR7;
    u32 EL12, ER12, EL11, ER11;
    u32 T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R;
    u32 T1_9_Lb, T1_9_Rb, CE9_Lb, CE9_Rb;
    u32 EL10_b, ER10_b;
    u32 w15, w14, w13;
    u32 t4;
} f13_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

static f13_surv_t g_surv_f13;
static f13_surv_t g_surv_f13_0;
static f13_surv_t g_surv_f13_1;
static f13_surv_t g_surv_f13_2;
static f13_surv_t g_surv_f13_3;
static f13_surv_t g_surv_f13_4;
static f13_surv_t g_surv_f13_5;
static u32 g_win_n_eq11 = 0u, g_win_n_r10 = 0u, g_win_n_s3 = 0u, g_win_n_r6 = 0u;
/* Dedicated power-of-two (ab = log2(R41_CORE_BANK)) 256-bit-aligned SoA core-field banks */
_Static_assert((R41_CORE_BANK & (R41_CORE_BANK - 1u)) == 0u, "R41_CORE_BANK must be power of two");
_Static_assert(R41_MAX_CORES <= R41_CORE_BANK, "R41_MAX_CORES must fit in R41_CORE_BANK");
_Static_assert(R41_CORE_BANK <= 256u, "R41_CORE_BANK <= 256 keeps mem_log2 <= 20");
static w256_u32_t g_c_CV1_0[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_A40[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_0[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_1[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_2[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_3[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_4[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_5[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_6[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_5[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[R41_CORE_BANK] __attribute__((aligned(32)));
/* Explicit iterative W[15] LSB-echelon DFS stack (depth <= R41_F15_DIM <= R41_F15_STK_BANK) */
_Static_assert(R41_F15_DIM <= R41_F15_STK_BANK, "R41_F15_DIM must fit in R41_F15_STK_BANK");
static w256_u32_t g_w15_stk_w15[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u32_t g_w15_stk_cb[R41_F15_STK_BANK]  __attribute__((aligned(32)));
static w256_u64_t g_w15_stk_cur[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R41_CORE_BANK] __attribute__((aligned(32)));
static u32 g_ncores = 0u;
static w256_u32_t g_r14_buf[P1_OUT_CAP_R14]  __attribute__((aligned(32)));
static w256_u32_t g_r12_r11_union[2u * P1_OUT_CAP_HOST] __attribute__((aligned(32)));
static w256_u32_t g_s3_w9_w8_union[2u * P1_S3_ROOT_CAP] __attribute__((aligned(32)));
static u32 g_p1_f14_oi = 0u, g_p1_f14_blk = 0u, g_p1_dfs_oi = 0u, g_p1_nf13 = 0u;

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

static w256_u1_t  g_f7_be1[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_be2[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_br[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_rm[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_reach[1024]  __attribute__((aligned(32)));
static w256_u1_t  g_f7_valid[1024]  __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_f7_stk_acc[64]  __attribute__((aligned(32)));

static w256_u8_t  g_s3_dw_hi[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_k_lo[16]     __attribute__((aligned(32)));
static w256_u8_t  g_s3_chd[16]      __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0L_b[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0R_b[16]    __attribute__((aligned(32)));
static w256_u1_t  g_s3_dp[128]      __attribute__((aligned(32)));
static w256_u1_t  g_s3_valid[128]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64]  __attribute__((aligned(32)));

static u32 g_win_it_rem = 0u;
static u32 g_win_n_f5f16 = 0u;
static u32 g_win_n_g1   = 0u;
u8  g_r41_out_m0[128];
u8  g_r41_out_m1[128];
u32 g_r41_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 rl32(u32 x, u32 n) { return (x << n) | (x >> (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

LOCAL_NOINLINE state8_t compress41_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K41[0]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K41[1]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K41[2]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K41[3]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K41[4]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K41[5]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K41[6]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K41[7]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K41[8]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K41[9]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K41[10]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K41[11]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K41[12]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K41[13]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K41[14]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K41[15]);
#define R41_CSTEP(rk, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), SHA256_K41[(rk)]); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;
    R41_CSTEP(16, w16, w14, w9,  w1,  w0);  R41_CSTEP(17, w17, w15, w10, w2,  w1);
    R41_CSTEP(18, w18, w16, w11, w3,  w2);  R41_CSTEP(19, w19, w17, w12, w4,  w3);
    R41_CSTEP(20, w20, w18, w13, w5,  w4);  R41_CSTEP(21, w21, w19, w14, w6,  w5);
    R41_CSTEP(22, w22, w20, w15, w7,  w6);  R41_CSTEP(23, w23, w21, w16, w8,  w7);
    R41_CSTEP(24, w24, w22, w17, w9,  w8);  R41_CSTEP(25, w25, w23, w18, w10, w9);
    R41_CSTEP(26, w26, w24, w19, w11, w10); R41_CSTEP(27, w27, w25, w20, w12, w11);
    R41_CSTEP(28, w28, w26, w21, w13, w12); R41_CSTEP(29, w29, w27, w22, w14, w13);
    R41_CSTEP(30, w30, w28, w23, w15, w14); R41_CSTEP(31, w31, w29, w24, w16, w15);
    R41_CSTEP(32, w32, w30, w25, w17, w16); R41_CSTEP(33, w33, w31, w26, w18, w17);
    R41_CSTEP(34, w34, w32, w27, w19, w18); R41_CSTEP(35, w35, w33, w28, w20, w19);
    R41_CSTEP(36, w36, w34, w29, w21, w20); R41_CSTEP(37, w37, w35, w30, w22, w21);
    R41_CSTEP(38, w38, w36, w31, w23, w22); R41_CSTEP(39, w39, w37, w32, w24, w23);
    R41_CSTEP(40, w40, w38, w33, w25, w24);
#undef R41_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D -- PHASE 1 (v6): 4-STAGE EARLY-SPLIT SWAR + EXACT ADJOINT REVERSE PRUNING
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 a1_mb, a1_mx, a2_mb, a2_mx;
    u32 e1_cb, e1_ce, e2_cb, e2_ce;
    u32 ca1, ca2, ce1, ce2, rhs;
    u64 cur;
} bw_stream_t;

typedef struct { u32 ok, w, cap_hit; } root1_t;

ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu;
    u32 g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu;
    u32 t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u);
    u32 t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32;
    u32 act = (E_lanes & ~p_odd32) | is_O;
    u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
    u32 an2 = act & ~u2, ay2 = act & u2;
    u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
    u32 nxt_lo = (m00 & 0xFFFFu) | (m11 >> 16u) | ((m01 << 16u) | (m00 & 0xFFFF0000u));
    u32 nxt_hi = (m10 & 0xFFFFu) | (m01 >> 16u) | ((m11 << 16u) | (m10 & 0xFFFF0000u));
    u64 nxt = (u64)nxt_lo | ((u64)nxt_hi << 32u);
    if (u == 0u) {
        nxt = ba1 ? nxt : ((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL);
        nxt = ba2 ? nxt : ((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL);
        nxt = be1 ? nxt : ((nxt | (nxt >> 2u)) & 0x3333333333333333ULL);
        nxt = be2 ? nxt : ((nxt | (nxt >> 1u)) & 0x5555555555555555ULL);
    } else {
        nxt = ba1 ? ((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) : nxt;
        nxt = ba2 ? ((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) : nxt;
        nxt = be1 ? ((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) : nxt;
        nxt = be2 ? ((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) : nxt;
    }
    return nxt;
}

/* Exact constant-shift zero-subtract SWAR backward adjoint of bw_lsb_step_u (verified 0/100,000 mismatches) */
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        { u64 t = v & 0x5555555555555555ULL; v = be2 ? v : (t | (t << 1u)); }
        { u64 t = v & 0x3333333333333333ULL; v = be1 ? v : (t | (t << 2u)); }
        { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = ba2 ? v : (t | (t << 4u)); }
        { u64 t = v & 0x00FF00FF00FF00FFULL; v = ba1 ? v : (t | (t << 8u)); }
    } else {
        { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = be2 ? (t | (t >> 1u)) : v; }
        { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = be1 ? (t | (t >> 2u)) : v; }
        { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = ba2 ? (t | (t >> 4u)) : v; }
        { u64 t = v & 0xFF00FF00FF00FF00ULL; v = ba1 ? (t | (t >> 8u)) : v; }
    }
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = (~t2 & ~t1) & 0xFFFFu, m01 = (~t2 & t1) & 0xFFFFu;
    u32 m10 = ( t2 & ~t1) & 0xFFFFu, m11 = ( t2 & t1) & 0xFFFFu;
    u32 c0 = (~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2 = (~p_odd) & mid;
    u32 c1 =   p_odd  & mid;
    u32 c3 =   p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}


ALWAYS_INLINE u64 bit64_from_idx(u32 idx) {
    u64 m = 1ULL;
    m = (idx &  1u) ? (m <<  1u) : m;
    m = (idx &  2u) ? (m <<  2u) : m;
    m = (idx &  4u) ? (m <<  4u) : m;
    m = (idx &  8u) ? (m <<  8u) : m;
    m = (idx & 16u) ? (m << 16u) : m;
    m = (idx & 32u) ? (m << 32u) : m;
    return m;
}

/* Zero-variable-shift right-rotate by dynamic n in {0..31} via 5 constant-shift select stages */
ALWAYS_INLINE u32 ror32_var_free(u32 x, u32 n) {
    x = (n &  1u) ? rr32(x,  1u) : x;
    x = (n &  2u) ? rr32(x,  2u) : x;
    x = (n &  4u) ? rr32(x,  4u) : x;
    x = (n &  8u) ? rr32(x,  8u) : x;
    x = (n & 16u) ? rr32(x, 16u) : x;
    return x;
}

/* Zero-variable-shift left-rotate by dynamic n in {0..31} via 5 constant-shift select stages */
ALWAYS_INLINE u32 rol32_var_free(u32 x, u32 n) {
    x = (n &  1u) ? rl32(x,  1u) : x;
    x = (n &  2u) ? rl32(x,  2u) : x;
    x = (n &  4u) ? rl32(x,  4u) : x;
    x = (n &  8u) ? rl32(x,  8u) : x;
    x = (n & 16u) ? rl32(x, 16u) : x;
    return x;
}

typedef struct {
    u32 EL11_base, ER11_base;
    u32 T1_11_L, T1_11_R;
    u32 c_el10, c_er10;
    u32 c_ch13L, m_ch13L, c_ch13R, m_ch13R;
    u32 c_t10L, c_t10R;
    u32 c_m98L, x_m98L, c_m98R, x_m98R;
    u32 AR8, AL8, ER12, EL12;
    u32 rhs14;
    u32 vm_br1, vv_br1;
} w15_outer_t;
static w15_outer_t g_w15_o;

ALWAYS_INLINE void w15_outer_rot1(w15_outer_t *r) {
    r->EL11_base = rr32(r->EL11_base, 1u); r->ER11_base = rr32(r->ER11_base, 1u);
    r->T1_11_L   = rr32(r->T1_11_L,   1u); r->T1_11_R   = rr32(r->T1_11_R,   1u);
    r->c_el10    = rr32(r->c_el10,    1u); r->c_er10    = rr32(r->c_er10,    1u);
    r->c_ch13L   = rr32(r->c_ch13L,   1u); r->m_ch13L   = rr32(r->m_ch13L,   1u);
    r->c_ch13R   = rr32(r->c_ch13R,   1u); r->m_ch13R   = rr32(r->m_ch13R,   1u);
    r->c_t10L    = rr32(r->c_t10L,    1u); r->c_t10R    = rr32(r->c_t10R,    1u);
    r->c_m98L    = rr32(r->c_m98L,    1u); r->x_m98L    = rr32(r->x_m98L,    1u);
    r->c_m98R    = rr32(r->c_m98R,    1u); r->x_m98R    = rr32(r->x_m98R,    1u);
    r->AR8       = rr32(r->AR8,       1u); r->AL8       = rr32(r->AL8,       1u);
    r->ER12      = rr32(r->ER12,      1u); r->EL12      = rr32(r->EL12,      1u);
    r->rhs14     = rr32(r->rhs14,     1u);
    r->vm_br1    = rr32(r->vm_br1,    1u); r->vv_br1    = rr32(r->vv_br1,    1u);
}

ALWAYS_INLINE w15_outer_t w15_outer_align(const w15_outer_t *o, u32 b) {
    w15_outer_t r = *o;
    if (b & 1u) {
        r.EL11_base = rr32(r.EL11_base, 1u); r.ER11_base = rr32(r.ER11_base, 1u);
        r.T1_11_L   = rr32(r.T1_11_L,   1u); r.T1_11_R   = rr32(r.T1_11_R,   1u);
        r.c_el10    = rr32(r.c_el10,    1u); r.c_er10    = rr32(r.c_er10,    1u);
        r.c_ch13L   = rr32(r.c_ch13L,   1u); r.m_ch13L   = rr32(r.m_ch13L,   1u);
        r.c_ch13R   = rr32(r.c_ch13R,   1u); r.m_ch13R   = rr32(r.m_ch13R,   1u);
        r.c_t10L    = rr32(r.c_t10L,    1u); r.c_t10R    = rr32(r.c_t10R,    1u);
        r.c_m98L    = rr32(r.c_m98L,    1u); r.x_m98L    = rr32(r.x_m98L,    1u);
        r.c_m98R    = rr32(r.c_m98R,    1u); r.x_m98R    = rr32(r.x_m98R,    1u);
        r.AR8       = rr32(r.AR8,       1u); r.AL8       = rr32(r.AL8,       1u);
        r.ER12      = rr32(r.ER12,      1u); r.EL12      = rr32(r.EL12,      1u);
        r.rhs14     = rr32(r.rhs14,     1u);
        r.vm_br1    = rr32(r.vm_br1,    1u); r.vv_br1    = rr32(r.vv_br1,    1u);
    }
    if (b & 2u) {
        r.EL11_base = rr32(r.EL11_base, 2u); r.ER11_base = rr32(r.ER11_base, 2u);
        r.T1_11_L   = rr32(r.T1_11_L,   2u); r.T1_11_R   = rr32(r.T1_11_R,   2u);
        r.c_el10    = rr32(r.c_el10,    2u); r.c_er10    = rr32(r.c_er10,    2u);
        r.c_ch13L   = rr32(r.c_ch13L,   2u); r.m_ch13L   = rr32(r.m_ch13L,   2u);
        r.c_ch13R   = rr32(r.c_ch13R,   2u); r.m_ch13R   = rr32(r.m_ch13R,   2u);
        r.c_t10L    = rr32(r.c_t10L,    2u); r.c_t10R    = rr32(r.c_t10R,    2u);
        r.c_m98L    = rr32(r.c_m98L,    2u); r.x_m98L    = rr32(r.x_m98L,    2u);
        r.c_m98R    = rr32(r.c_m98R,    2u); r.x_m98R    = rr32(r.x_m98R,    2u);
        r.AR8       = rr32(r.AR8,       2u); r.AL8       = rr32(r.AL8,       2u);
        r.ER12      = rr32(r.ER12,      2u); r.EL12      = rr32(r.EL12,      2u);
        r.rhs14     = rr32(r.rhs14,     2u);
        r.vm_br1    = rr32(r.vm_br1,    2u); r.vv_br1    = rr32(r.vv_br1,    2u);
    }
    if (b & 4u) {
        r.EL11_base = rr32(r.EL11_base, 4u); r.ER11_base = rr32(r.ER11_base, 4u);
        r.T1_11_L   = rr32(r.T1_11_L,   4u); r.T1_11_R   = rr32(r.T1_11_R,   4u);
        r.c_el10    = rr32(r.c_el10,    4u); r.c_er10    = rr32(r.c_er10,    4u);
        r.c_ch13L   = rr32(r.c_ch13L,   4u); r.m_ch13L   = rr32(r.m_ch13L,   4u);
        r.c_ch13R   = rr32(r.c_ch13R,   4u); r.m_ch13R   = rr32(r.m_ch13R,   4u);
        r.c_t10L    = rr32(r.c_t10L,    4u); r.c_t10R    = rr32(r.c_t10R,    4u);
        r.c_m98L    = rr32(r.c_m98L,    4u); r.x_m98L    = rr32(r.x_m98L,    4u);
        r.c_m98R    = rr32(r.c_m98R,    4u); r.x_m98R    = rr32(r.x_m98R,    4u);
        r.AR8       = rr32(r.AR8,       4u); r.AL8       = rr32(r.AL8,       4u);
        r.ER12      = rr32(r.ER12,      4u); r.EL12      = rr32(r.EL12,      4u);
        r.rhs14     = rr32(r.rhs14,     4u);
        r.vm_br1    = rr32(r.vm_br1,    4u); r.vv_br1    = rr32(r.vv_br1,    4u);
    }
    if (b & 8u) {
        r.EL11_base = rr32(r.EL11_base, 8u); r.ER11_base = rr32(r.ER11_base, 8u);
        r.T1_11_L   = rr32(r.T1_11_L,   8u); r.T1_11_R   = rr32(r.T1_11_R,   8u);
        r.c_el10    = rr32(r.c_el10,    8u); r.c_er10    = rr32(r.c_er10,    8u);
        r.c_ch13L   = rr32(r.c_ch13L,   8u); r.m_ch13L   = rr32(r.m_ch13L,   8u);
        r.c_ch13R   = rr32(r.c_ch13R,   8u); r.m_ch13R   = rr32(r.m_ch13R,   8u);
        r.c_t10L    = rr32(r.c_t10L,    8u); r.c_t10R    = rr32(r.c_t10R,    8u);
        r.c_m98L    = rr32(r.c_m98L,    8u); r.x_m98L    = rr32(r.x_m98L,    8u);
        r.c_m98R    = rr32(r.c_m98R,    8u); r.x_m98R    = rr32(r.x_m98R,    8u);
        r.AR8       = rr32(r.AR8,       8u); r.AL8       = rr32(r.AL8,       8u);
        r.ER12      = rr32(r.ER12,      8u); r.EL12      = rr32(r.EL12,      8u);
        r.rhs14     = rr32(r.rhs14,     8u);
        r.vm_br1    = rr32(r.vm_br1,    8u); r.vv_br1    = rr32(r.vv_br1,    8u);
    }
    if (b & 16u) {
        r.EL11_base = rr32(r.EL11_base, 16u); r.ER11_base = rr32(r.ER11_base, 16u);
        r.T1_11_L   = rr32(r.T1_11_L,   16u); r.T1_11_R   = rr32(r.T1_11_R,   16u);
        r.c_el10    = rr32(r.c_el10,    16u); r.c_er10    = rr32(r.c_er10,    16u);
        r.c_ch13L   = rr32(r.c_ch13L,   16u); r.m_ch13L   = rr32(r.m_ch13L,   16u);
        r.c_ch13R   = rr32(r.c_ch13R,   16u); r.m_ch13R   = rr32(r.m_ch13R,   16u);
        r.c_t10L    = rr32(r.c_t10L,    16u); r.c_t10R    = rr32(r.c_t10R,    16u);
        r.c_m98L    = rr32(r.c_m98L,    16u); r.x_m98L    = rr32(r.x_m98L,    16u);
        r.c_m98R    = rr32(r.c_m98R,    16u); r.x_m98R    = rr32(r.x_m98R,    16u);
        r.AR8       = rr32(r.AR8,       16u); r.AL8       = rr32(r.AL8,       16u);
        r.ER12      = rr32(r.ER12,      16u); r.EL12      = rr32(r.EL12,      16u);
        r.rhs14     = rr32(r.rhs14,     16u);
        r.vm_br1    = rr32(r.vm_br1,    16u); r.vv_br1    = rr32(r.vv_br1,    16u);
    }
    return r;
}

/* Pure bitwise 1-bit full-subtractor/adder advance (ZERO subtract ops, ZERO variable shifts!) */
ALWAYS_INLINE void w15_advance_bit(const w15_outer_t *r, u32 wb, u32 c, u64 cur,
                                   u32 *out_c, u64 *out_cur) {
    u32 c0 = (c >> 0u) & 1u, c1 = (c >> 1u) & 1u, c2 = (c >> 2u) & 1u, c3 = (c >> 3u) & 1u;
    u32 c4 = (c >> 4u) & 1u, c5 = (c >> 5u) & 1u, c6 = (c >> 6u) & 1u, c7 = (c >> 7u) & 1u;
    u32 c8 = (c >> 8u) & 1u, c9 = (c >> 9u) & 1u;
    u32 c10 = (c >> 10u) & 1u, c11 = (c >> 11u) & 1u, c12 = (c >> 12u) & 1u, c13 = (c >> 13u) & 1u;

    /* 1. EL11 = EL11_base - w15; ER11 = ER11_base - w15 */
    u32 a0 = r->EL11_base & 1u, a1 = r->ER11_base & 1u;
    u32 el11_b = a0 ^ wb ^ c0, nb_el11 = ((~a0) & (wb | c0)) | (wb & c0);
    u32 er11_b = a1 ^ wb ^ c1, nb_er11 = ((~a1) & (wb | c1)) | (wb & c1);

    /* 2. AL7 = EL11 - T1_11_L; AR7 = ER11 - T1_11_R */
    u32 t11l = r->T1_11_L & 1u, t11r = r->T1_11_R & 1u;
    u32 al7_b = el11_b ^ t11l ^ c2, nb_al7 = ((~el11_b) & (t11l | c2)) | (t11l & c2);
    u32 ar7_b = er11_b ^ t11r ^ c3, nb_ar7 = ((~er11_b) & (t11r | c3)) | (t11r & c3);

    /* 3. EL10_b = c_el10 - CH13L; ER10_b = c_er10 - CH13R */
    u32 chL = (r->c_ch13L & 1u) ^ ((r->m_ch13L & 1u) & el11_b);
    u32 chR = (r->c_ch13R & 1u) ^ ((r->m_ch13R & 1u) & er11_b);
    u32 ce10l = r->c_el10 & 1u, ce10r = r->c_er10 & 1u;
    u32 e10L_b = ce10l ^ chL ^ c4, nb_e10L = ((~ce10l) & (chL | c4)) | (chL & c4);
    u32 e10R_b = ce10r ^ chR ^ c5, nb_e10R = ((~ce10r) & (chR | c5)) | (chR & c5);

    /* 4. T1_10_L = c_t10L - MAJ98L; T1_10_R = c_t10R - MAJ98R */
    u32 mL = (r->c_m98L & 1u) ^ ((r->x_m98L & 1u) & al7_b);
    u32 mR = (r->c_m98R & 1u) ^ ((r->x_m98R & 1u) & ar7_b);
    u32 ct10l = r->c_t10L & 1u, ct10r = r->c_t10R & 1u;
    u32 t10L_b = ct10l ^ mL ^ c6, nb_t10L = ((~ct10l) & (mL | c6)) | (mL & c6);
    u32 t10R_b = ct10r ^ mR ^ c7, nb_t10R = ((~ct10r) & (mR | c7)) | (mR & c7);

    /* 5. ca1 = (ER10_b - T1_10_R) + 1; ca2 = (EL10_b - T1_10_L) + 1; ce1 = ER10_b + 1; ce2 = EL10_b + 1 */
    u32 diff_a1 = e10R_b ^ t10R_b ^ c8, nb_ca1 = ((~e10R_b) & (t10R_b | c8)) | (t10R_b & c8);
    u32 ba1 = diff_a1 ^ c10, nc_p1a1 = diff_a1 & c10;

    u32 diff_a2 = e10L_b ^ t10L_b ^ c9, nb_ca2 = ((~e10L_b) & (t10L_b | c9)) | (t10L_b & c9);
    u32 ba2 = diff_a2 ^ c11, nc_p1a2 = diff_a2 & c11;

    u32 be1 = e10R_b ^ c12, nc_p1e1 = e10R_b & c12;
    u32 be2 = e10L_b ^ c13, nc_p1e2 = e10L_b & c13;

    u32 ar8_b = r->AR8 & 1u, al8_b = r->AL8 & 1u;
    u32 er12_b = r->ER12 & 1u, el12_b = r->EL12 & 1u;
    u32 a1_mb = ar8_b & ar7_b, a1_mx = ar8_b ^ ar7_b;
    u32 a2_mb = al8_b & al7_b, a2_mx = al8_b ^ al7_b;
    u32 e1_cb = er12_b & er11_b, e1_ce = (er12_b ^ 1u);
    u32 e2_cb = el12_b & el11_b, e2_ce = (el12_b ^ 1u);

    u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
    u32 br_m = (r->rhs14 & 1u) ? 0xFFFFu : 0u;
    u32 a1x = a1_mx ? 0xFFFFu : 0u, A0 = a1_mb ? 0xFFFFu : (a1x & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2e = e2_ce ? 0xFFFFu : 0u, B0 = e2_cb ? 0xFFFFu : (e2e & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2x = a2_mx ? 0xFFFFu : 0u, C0 = (~(a2_mb ? 0xFFFFu : (a2x & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1e = e1_ce ? 0xFFFFu : 0u, D0 = (~(e1_cb ? 0xFFFFu : (e1e & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    u64 nxt;
    if (r->vm_br1 & 1u) {
        if ((r->vv_br1 & 1u) == 0u) nxt = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
        else nxt = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1x, B0 ^ e2e, C0 ^ a2x, D0 ^ e1e, br_m, ba1, ba2, be1, be2, 1u);
    } else {
        nxt = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1x, B0 ^ e2e, C0 ^ a2x, D0 ^ e1e, br_m, ba1, ba2, be1, be2, 1u);
    }
    *out_cur = nxt;
    *out_c = (nb_el11 << 0u) | (nb_er11 << 1u) | (nb_al7 << 2u) | (nb_ar7 << 3u)
           | (nb_e10L << 4u) | (nb_e10R << 5u) | (nb_t10L << 6u) | (nb_t10R << 7u)
           | (nb_ca1  << 8u) | (nb_ca2  << 9u) | (nc_p1a1 << 10u) | (nc_p1a2 << 11u)
           | (nc_p1e1 << 12u) | (nc_p1e2 << 13u);
}

/* Single zero-subtract BitWave bit-step helper for both open & fixed-bit F_13 affine transitions */
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u32 vfix, u32 vval) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    if (vfix) {
        if (vval == 0u) {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
        } else {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
        }
    } else {
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    }
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    return st;
}




/* Exact zero-variable-shift R41#06 single-sheet Br1 F_14 affine subspace bit oracle:
 *   Br1 subset F_14 = {w14 : ds0_add(w14, 0x7eabbe80) == -0x20c810a2} (|Br1| = 8,192 = 2^13,
 *   carrying 99.1391% of joint j(14,10) mass). 15 constant fixed bits (VMASK_BR1=0x455ccbb0,
 *   VVAL_BR1=0x04004930 in u=~w space) are handled directly by rotated (vmask_w & 1u) -> (vval_w & 1u)^1u;
 *   only 4 non-constant parity equations exist at sp in {23, 25, 29, 31}. */
ALWAYS_INLINE u32 f14_forced_wbit_const(u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    return R41_F14_PARITY_EXPR(sp, w_acc);
}

/* Exact R41#06 Br1 affine-fused SWAR + adjoint + register-rotate DFS extractor (K_f=1 single call site, 8,192/8,192 exact bijection) */
LOCAL_NOINLINE u32 extract_f14_affine(lsbeq_t eq_not, u32 out_cap, u32 max_iters) {
    u32 vmask_w = VMASK_BR1;
    u32 vval_w  = VVAL_BR1;
    u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
    u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
    u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
    u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
    u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                                C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
        vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                rev = bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                        C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, w_acc = 0u, cnt = 0u;
    g_ext_stk_su[0].v = 2u;
    u32 rem_it = max_iters;
    if (g_win_it_rem < rem_it) rem_it = g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (cnt < out_cap) g_r14_buf[cnt++].v = w_acc;
            sp--;
            w_acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 ui = packed >> 6u;
        u32 fw = f14_forced_wbit_const(sp, w_acc, vmask_w & 1u, vval_w & 1u);
        u32 lim_u = (fw < 2u) ? 1u : 2u;
        if (ui >= lim_u) {
            sp--;
            if (sp <= 32u) {
                w_acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((ui + 1u) << 6u) | s);
        u32 wbit = (fw < 2u) ? fw : ui;
        u32 u = wbit ^ 1u; /* v = ~w14 */
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                w_acc = (w_acc >> 1u) | (wbit << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
                vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
            }
        }
    }
    g_win_it_rem = (g_win_it_rem > iter) ? (g_win_it_rem - iter) : 0u;
    if (sp <= 32u) return 0u;
    return cnt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1(st, 0u, 0u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift u64 SWAR + exact adjoint extractor for eq12 (fmode=12u) and eq11 (fmode=11u) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 bank_bit, u32 out_cap, u32 d_max, u32 max_iters) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                            C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 12u) {
                ok = (((ds0_add(w, RING_DW12) + RING_DW11) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) { g_r12_r11_union[(bank_bit << 12u) | cnt].v = w; cnt++; }
            sp--;
            acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Constant-shift 16-state pure-CH + F_10(y10) DFS solver for r=10 (reuses g_f7_* banks; zero ROM!) */
LOCAL_NOINLINE root1_t solve_r10_cheq_f10(u32 er8, u32 er7, u32 el8, u32 el7, u32 ce6r_md10, u32 ce6l, u32 rhs10, u32 y10) {
    u32 ce1_w = ce6l, ce2_w = ce6r_md10, rhs_w = rhs10;
    u32 ec1 = el8 & el7, ee1 = ~el8, ec2 = er8 & er7, ee2 = ~er8;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = 1u;
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;
    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_R10_DFS_ITERS && sp <= 32u && vis < P1_R10_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w10 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w10, RING_DW10) - y10) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w10; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if ((sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Fast 16-state zero-var-shift R6 existence pre-filter (eliminates >99.9999% of Stage-3 pairs before 2^24 DFS!) */
LOCAL_NOINLINE u32 count_cheq2_exists(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) g_f7_reach[(b << 4u) | s].v = 0u;
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 be1 = ce1_w & 1u, be2 = ce2_w & 1u, br = rhs_w & 1u, rm = msk_w & 1u;
        u32 c1b = ec1 & 1u, c1e = ee1 & 1u, c2b = ec2 & 1u, c2e = ee2 & 1u;
        u32 any_nxt = 0u;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if (!rm || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                        any_nxt = 1u;
                    }
                }
            }
        }
        if (!any_nxt) return 0u;
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    return 1u;
}

/* Structurally exhaustive 2^24 (P1_W7_DFS_ITERS = 101,655,296 >= 101,655,293 global max) R6 ChEq(w7) + F_7 DFS */
LOCAL_NOINLINE root1_t solve_cheq2_f7(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7, u32 dW7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = (u8)(msk_w & 1u);
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;

    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_W7_DFS_ITERS && sp <= 32u && vis < P1_W7_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w7 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w7, dW7) + RING_DW15) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w7; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Exact iterative multi-root (cap=8) constant-shift O(2^18) Stage-3 Ch/s0 solver for R9 and R8 */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, u32 bank_bit, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b].v = (u8)(dw_sh & 1u);
        g_s3_k_lo[b].v  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            g_s3_chd[b].v   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            g_s3_s0L_b[b].v = (u8)((wl7 ^ wl3) & 1u);
            g_s3_s0R_b[b].v = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) {
                u32 idx = (b << 3u) | s;
                g_s3_dp[idx].v = 0u; g_s3_valid[idx].v = 0u;
            }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        g_s3_dp[init_s].v = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            g_s3_dp[((b + 1u) << 3u) | ns].v = 1u;
                        }
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) g_s3_valid[(11u << 3u) | s].v = g_s3_dp[(11u << 3u) | s].v;
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            if (g_s3_valid[((b + 1u) << 3u) | ns].v) g_s3_valid[(b << 3u) | s].v = 1u;
                        }
                    }
                }
            }
        }
        if (g_s3_valid[init_s].v) {
            u32 sp = 0u;
            g_s3_stk_st[0].v = (u8)init_s; g_s3_stk_u[0].v = 0u; g_s3_stk_acc[0].v = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; tot_it++) {
                if (sp == 11u) {
                    tot_leaves++;
                    u32 hi11 = g_s3_stk_acc[11].v >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt && n_found < out_cap) {
                            g_s3_w9_w8_union[(bank_bit << 3u) | n_found].v = w; n_found++;
                        }
                    }
                    sp--; continue;
                }
                u32 wb = (u32)g_s3_stk_u[sp].v;
                if (wb >= 2u) { sp--; continue; }
                g_s3_stk_u[sp].v = (u8)(wb + 1u);
                u32 b = sp, s = (u32)g_s3_stk_st[sp].v;
                u32 cw = (s >> 2u) & 1u;
                u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                u32 chb = (u32)g_s3_chd[b].v;
                u32 sum_u = 6u + (s & 3u) + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v
                          + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    if (g_s3_valid[((b + 1u) << 3u) | ns].v) {
                        u32 prev_acc = g_s3_stk_acc[sp].v;
                        sp++;
                        g_s3_stk_st[sp].v = (u8)ns; g_s3_stk_u[sp].v = 0u;
                        g_s3_stk_acc[sp].v = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return n_found;
}

/* Exact R=41 Phase-1 core verifier (r=5..17 -> S_18 in CORE_b31, W[0..27] FIPS-180-4 expansion, CV_1[0] pin) */
LOCAL_NOINLINE u32 verify_phase1_core_r41(const u32 S5[8], const u32 WL[16], const u32 WR[16], u32 *out_CV1_0) {
    u32 L[8], R[8];
    L[0]=S5[0]; L[1]=S5[1]; L[2]=S5[2]; L[3]=S5[3]; L[4]=S5[4]; L[5]=S5[5]; L[6]=S5[6]; L[7]=S5[7];
    R[0]=S5[0]; R[1]=S5[1]; R[2]=S5[2]; R[3]=S5[3]; R[4]=S5[4]; R[5]=S5[5]; R[6]=S5[6]; R[7]=S5[7];
#define V41_STEP(rk, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), SHA256_K41[(rk)]); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), SHA256_K41[(rk)]); \
    } while (0)
    V41_STEP(5,  WL[5],  WR[5]);  V41_STEP(6,  WL[6],  WR[6]);  V41_STEP(7,  WL[7],  WR[7]);
    V41_STEP(8,  WL[8],  WR[8]);  V41_STEP(9,  WL[9],  WR[9]);  V41_STEP(10, WL[10], WR[10]);
    V41_STEP(11, WL[11], WR[11]); V41_STEP(12, WL[12], WR[12]); V41_STEP(13, WL[13], WR[13]);
    V41_STEP(14, WL[14], WR[14]); V41_STEP(15, WL[15], WR[15]);
    V41_STEP(16, RING_W16_L, RING_W16_L + RING_DW16);
    V41_STEP(17, RING_W17_REF, RING_W17_REF + B31_DK);
#undef V41_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - RING_W17_REF) ^ RING_CA) | ((L[4] - RING_W17_REF) ^ RING_CE);
    bad |= ((WL[6] ^ WR[6]) & P1_R6_MASK);
    if (bad != 0u) return 0u;

    /* Compute single 32-bit Phase-2 target CV_1[0] directly from S_5[0..5] */
    u32 a8 = S5[0], a7 = S5[1], a6 = S5[2], a5 = S5[3], e8 = S5[4], e7 = S5[5];
    u32 a4 = e8 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 cv1_0 = e7 - a7 + S0(a6) + MAJ(a6, a5, a4);

    /* Construct exact schedule witness W[0..27] anchored at W[16]=RING_W16_L, W[17]=RING_W17_REF */
    u32 w2 = 0x22222222u;
    u32 w1 = RING_W17_REF - s1(WL[15]) - WL[10] - s0(w2);
    u32 w0 = RING_W16_L   - s1(WL[14]) - WL[9]  - s0(w1);
    u32 ML[28], MR[28];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2;
    ML[3]=0x33333333u; MR[3]=0x33333333u; ML[4]=0x44444444u; MR[4]=0x44444444u;
    ML[5]=WL[5];   MR[5]=WR[5];   ML[6]=WL[6];   MR[6]=WR[6];   ML[7]=WL[7];   MR[7]=WR[7];
    ML[8]=WL[8];   MR[8]=WR[8];   ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10];
    ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
    ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
#define EXP28(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP28(16); EXP28(17); EXP28(18); EXP28(19); EXP28(20); EXP28(21);
    EXP28(22); EXP28(23); EXP28(24); EXP28(25); EXP28(26); EXP28(27);
#undef EXP28
    u32 sbad = 0u;
    u32 m21 = (WL[6] == WR[6]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ RING_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) | (MR[19] - ML[19]) | (MR[20] - ML[20])) & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25])) & m21;
    sbad |= ((MR[26] - ML[26]) ^ B31_DK) & m21;
    sbad |= (MR[27] - ML[27]) & m21;
    u32 y13 = ds0_add(WL[13], RING_DW13) + RING_DW12;
    u32 f13_ok = ((((y13 + IMG_DS1_B31[0]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[1]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[2]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[3]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[4]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[5]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[6]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_B31[7]) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f13_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_L, RING_DW16) + RING_DW15) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W17_REF, B31_DK) + RING_DW16) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;

    *out_CV1_0 = cv1_0;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f13_survivor(void) {
    f13_surv_t sv = g_surv_f13;
    u32 EL10 = sv.EL10_b - sv.w14, ER10 = sv.ER10_b - sv.w14;
    u32 AL6  = EL10 - sv.T1_10_L,  AR6  = ER10 - sv.T1_10_R;
    u32 T1_9_L = sv.T1_9_Lb - MAJ(sv.AL8, sv.AL7, AL6);
    u32 T1_9_R = sv.T1_9_Rb - MAJ(sv.AR8, sv.AR7, AR6);
    u32 CE9_L  = sv.CE9_Lb  - CH(sv.EL12, sv.EL11, EL10);
    u32 CE9_R  = sv.CE9_Rb  - CH(sv.ER12, sv.ER11, ER10);

    u32 EL9 = CE9_L - sv.w13, ER9 = CE9_R - (sv.w13 + RING_DW13);
    u32 AL5 = EL9 - T1_9_L,   AR5 = ER9 - T1_9_R;
    u32 T1_8_L = sv.AL8 - S0(sv.AL7) - MAJ(sv.AL7, AL6, AL5);
    u32 T1_8_R = sv.AR8 - S0(sv.AR7) - MAJ(sv.AR7, AR6, AR5);
    u32 CE8_L  = sv.T1_12_L - S1(sv.EL11) - CH(sv.EL11, EL10, EL9) - SHA256_K41[12];
    u32 CE8_R  = sv.T1_12_R - S1(sv.ER11) - CH(sv.ER11, ER10, ER9) - SHA256_K41[12];

    u32 rhs12 = ((sv.AR7 - sv.AL7) - (S0(AR6) - S0(AL6))) - ((sv.T1_11_R - sv.T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
    lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
    if (!bitwave_lsb_exists_full(eq12)) return 0u;
    u32 n12 = extract_lsbeq_fiber(eq12, 12u, 0u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW9 = RING_DW16 - ds1_add(sv.w14, RING_DW14);
    u32 y10 = 0u - dW9;

    for (u32 i12 = 0u; i12 < n12 && g_win_n_eq11 < P1_CAP_EQ11 && g_win_n_s3 < P1_CAP_S3; i12++) {
        u32 w12 = g_r12_r11_union[i12].v;
        u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + RING_DW12);
        u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
        if (AL4 != AR4) continue;
        u32 T1_7_L = sv.AL7 - S0(AL6) - MAJ(AL6, AL5, AL4);
        u32 T1_7_R = sv.AR7 - S0(AR6) - MAJ(AR6, AR5, AR4);
        u32 CE7_L  = sv.T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K41[11];
        u32 CE7_R  = sv.T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K41[11];
        u32 rhs11  = ((AR6 - AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
        lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
        if (!bitwave_lsb_exists_full(eq11)) continue;
        g_win_n_eq11++;
        u32 n11 = extract_lsbeq_fiber(eq11, 11u, 1u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);

        for (u32 i11 = 0u; i11 < n11 && g_win_n_r10 < P1_CAP_R10 && g_win_n_s3 < P1_CAP_S3; i11++) {
            u32 w11 = g_r12_r11_union[4096u | i11].v;
            u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
            u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
            if (AL3 != AR3) continue;
            u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
            u32 T1_6_R = AR6 - S0(AR5) - MAJ(AR5, AR4, AL3);
            u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K41[10];
            u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K41[10];
            if ((CE6_R - CE6_L - RING_DW10) != (T1_6_R - T1_6_L)) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW5 - dW9;
            root1_t r10 = solve_r10_cheq_f10(ER8, ER7, EL8, EL7, CE6_R - RING_DW10, CE6_L, rhs10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 A2  = EL6 - T1_6_L;
            u32 CE5_L = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K41[9];
            u32 CE5_R = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K41[9];
            if ((CE5_R - CE5_L - dW9) != RING_DW5) continue;
            g_win_n_s3++;

            /* Multi-root Stage-3 (ONLY TWO steps: R9 and R8, cap=8 each!) */
            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - B31_DK;
            u32 nw9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, dW9, K9, sv.t4, 0u, P1_S3_ROOT_CAP);
            for (u32 j9 = 0u; j9 < nw9 && g_win_n_r6 < P1_CAP_R6; j9++) {
                u32 w9 = g_s3_w9_w8_union[j9].v, w9_R = w9 + dW9, dW8 = B31_DK - ds0_add(w9, dW9);
                u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R;
                if ((ER5 - EL5) != RING_DW5) continue;
                u32 rhs7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5));
                if ((rhs7 & 0x7Fu & P1_R6_MASK) != 0u) continue;
                u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, A2);
                u32 A1_s5  = EL5 - T1_5_L;
                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K41[8];
                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K41[8];
                if ((CE4_R - CE4_L) != dW8) continue;

                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) + RING_DW16;
                u32 nw8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u, 1u, P1_S3_ROOT_CAP);
                for (u32 j8 = 0u; j8 < nw8 && g_win_n_r6 < P1_CAP_R6; j8++) {
                    u32 w8 = g_s3_w9_w8_union[8u | j8].v, w8_R = w8 + dW8, dW7 = 0u - RING_DW16 - ds0_add(w8, dW8);
                    u32 E4 = CE4_L - w8;
                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, E4) - SHA256_K41[7];
                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, E4) - SHA256_K41[7];
                    if ((CE3_R - CE3_L) != dW7) continue;
                    if (!count_cheq2_exists(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7)) continue;
                    g_win_n_r6++;

                    root1_t r7 = solve_cheq2_f7(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7, dW7);
                    if (!r7.ok) continue;
                    u32 w7 = r7.w, w7_R = w7 + dW7;
                    u32 w5 = 0x04084610u, w6 = 0x55555555u;
                    u32 E3 = CE3_L - w7;
                    u32 dW6_res = rhs7 - (CH(ER5, E4, E3) - CH(EL5, E4, E3));
                    u32 w6_R = w6 + dW6_res;
                    u32 E2 = T1_6_L - S1(EL5) - CH(EL5, E4, E3) - SHA256_K41[6] - w6;
                    u32 E1 = T1_5_L - S1(E4)  - CH(E4,  E3, E2) - SHA256_K41[5] - w5;

                    u32 S5[8] = {AL4, AL3, A2, A1_s5, E4, E3, E2, E1};
                    u32 WL[16] = {0u, 0u, 0u, 0u, 0u, w5, w6, w7, w8, w9, w10, w11, w12, sv.w13, sv.w14, sv.w15};
                    u32 WR[16] = {0u, 0u, 0u, 0u, 0u, w5 + RING_DW5, w6_R, w7_R, w8_R, w9_R, w10 + RING_DW10,
                                   w11 + RING_DW11, w12 + RING_DW12, sv.w13 + RING_DW13, sv.w14 + RING_DW14, sv.w15 + RING_DW15};
                    u32 cv1_0 = 0u;
                    if (!verify_phase1_core_r41(S5, WL, WR, &cv1_0)) continue;

                    u32 dup = 0u;
                    for (u32 m = 0u; m < g_ncores && m < R41_MAX_CORES; m++) {
                        if (g_c_CV1_0[m].v == cv1_0) dup = 1u;
                    }
                    if (!dup && g_ncores < R41_MAX_CORES) {
                        u32 idx = g_ncores;
                        g_c_CV1_0[idx].v = cv1_0;
                        g_c_A40[idx].v   = cv1_0 - SHA256_IV[0];
                        g_c_S5_0[idx].v  = S5[0]; g_c_S5_1[idx].v = S5[1]; g_c_S5_2[idx].v = S5[2]; g_c_S5_3[idx].v = S5[3];
                        g_c_S5_4[idx].v  = S5[4]; g_c_S5_5[idx].v = S5[5]; g_c_S5_6[idx].v = S5[6]; g_c_S5_7[idx].v = S5[7];
                        g_c_WL_5[idx].v  = WL[5];  g_c_WL_6[idx].v  = WL[6];  g_c_WL_7[idx].v  = WL[7];
                        g_c_WL_8[idx].v  = WL[8];  g_c_WL_9[idx].v  = WL[9];  g_c_WL_10[idx].v = WL[10];
                        g_c_WL_11[idx].v = WL[11]; g_c_WL_12[idx].v = WL[12]; g_c_WL_13[idx].v = WL[13]; g_c_WL_14[idx].v = WL[14]; g_c_WL_15[idx].v = WL[15];
                        g_c_WR_7[idx].v  = WR[7];  g_c_WR_8[idx].v  = WR[8];  g_c_WR_9[idx].v  = WR[9];
                        g_ncores = idx + 1u;
                        return 1u;
                    }
                }
            }
        }
    }
    return 0u;
}


#if R41_F13_MODE == 1
ALWAYS_INLINE u32 f13_forced_wbit_const(u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    return R41_F13_PARITY_EXPR(sp, w_acc);
}

LOCAL_NOINLINE u32 extract_f13_affine(lsbeq_t eq_not, u32 *out_first, u32 max_iters) {
    u32 vmask_w = VMASK_F13;
    u32 vval_w  = VVAL_F13;
    u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
    u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
    u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
    u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
    u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            else cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        } else {
            cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
        vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            else rev = bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        } else {
            rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;
    u32 sp = 0u, w_acc = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            *out_first = w_acc;
            return 1u;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 ui = packed >> 6u;
        u32 fw = f13_forced_wbit_const(sp, w_acc, vmask_w & 1u, vval_w & 1u);
        u32 lim_u = (fw < 2u) ? 1u : 2u;
        if (ui >= lim_u) {
            sp--;
            if (sp <= 32u) {
                w_acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((ui + 1u) << 6u) | s);
        u32 wbit = (fw < 2u) ? fw : ui;
        u32 u = wbit ^ 1u;
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                w_acc = (w_acc >> 1u) | (wbit << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
                vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
            }
        }
    }
    return 0u;
}
#endif


/* Process one surviving (w15, eq14) leaf from the Joint W[15] x Br1 tree */
LOCAL_NOINLINE u32 p1_process_eq14_hit(u32 AL9, u32 AR9,
                                       u32 T1_13_L, u32 T1_13_R, u32 T1_12_L, u32 T1_12_R,
                                       u32 w15, u32 t4) {
    u32 EL11 = g_w15_o.EL11_base - w15;
    u32 ER11 = g_w15_o.ER11_base - w15;
    u32 EL10_b = g_w15_o.c_el10 - (g_w15_o.c_ch13L ^ (g_w15_o.m_ch13L & EL11));
    u32 ER10_b = g_w15_o.c_er10 - (g_w15_o.c_ch13R ^ (g_w15_o.m_ch13R & ER11));
    u32 AL7 = EL11 - g_w15_o.T1_11_L;
    u32 AR7 = ER11 - g_w15_o.T1_11_R;
    u32 T1_10_L = g_w15_o.c_t10L - (g_w15_o.c_m98L ^ (g_w15_o.x_m98L & AL7));
    u32 T1_10_R = g_w15_o.c_t10R - (g_w15_o.c_m98R ^ (g_w15_o.x_m98R & AR7));
    u32 EL10_bm = EL10_b + 1u, ER10_bm = ER10_b + 1u;
    u32 ca1 = ER10_bm - T1_10_R, ca2 = EL10_bm - T1_10_L;

    u32 n_f13 = g_p1_nf13;
    u32 n_f14 = g_p1_f14_blk;
    u32 n_f14_oi = g_p1_f14_oi;
    u32 blk_rem = (n_f14 < P1_CAP_F14_BLK) ? (P1_CAP_F14_BLK - n_f14) : 0u;
    u32 oi_rem = (n_f14_oi < P1_CAP_F14_OUTER) ? (P1_CAP_F14_OUTER - n_f14_oi) : 0u;
    u32 r14_cap = (blk_rem < oi_rem) ? blk_rem : oi_rem;
    if (P1_OUT_CAP_R14 < r14_cap) r14_cap = P1_OUT_CAP_R14;
    if (r14_cap == 0u) return 0u;

    u32 dfs_left = (g_p1_dfs_oi < P1_CAP_DFS_OUTER) ? (P1_CAP_DFS_OUTER - g_p1_dfs_oi) : 0u;
    u32 dfs_call = (dfs_left < P1_DFS_ITERS_CALL) ? dfs_left : P1_DFS_ITERS_CALL;
    if (dfs_call == 0u) return 0u;
    u32 rem_before = g_win_it_rem;

    lsbeq_t eq14_not = {g_w15_o.AR8, AR7, g_w15_o.AL8, AL7, g_w15_o.ER12, ER11, g_w15_o.EL12, EL11,
                        ca1, ca2, ER10_bm, EL10_bm, g_w15_o.rhs14};
    u32 n14 = extract_f14_affine(eq14_not, r14_cap, dfs_call);
    g_p1_dfs_oi += (rem_before - g_win_it_rem);
    if (!n14) return 0u;

    u32 fT1_9_Lb = AL9 - S0(g_w15_o.AL8), fT1_9_Rb = AR9 - S0(g_w15_o.AR8);
    u32 fCE9_Lb  = T1_13_L - S1(g_w15_o.EL12) - SHA256_K41[13];
    u32 fCE9_Rb  = T1_13_R - S1(g_w15_o.ER12) - SHA256_K41[13];

    for (u32 i14 = 0u; i14 < n14; i14++) {
        u32 w14 = g_r14_buf[i14].v;
        if (n_f14 < P1_CAP_F14_BLK && n_f14_oi < P1_CAP_F14_OUTER) {
            n_f14++;
            n_f14_oi++;
            u32 EL10 = EL10_b - w14, ER10 = ER10_b - w14;
            u32 AL6  = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
            u32 T1_9_L = fT1_9_Lb - MAJ(g_w15_o.AL8, AL7, AL6), T1_9_R = fT1_9_Rb - MAJ(g_w15_o.AR8, AR7, AR6);
            u32 CE9_L  = fCE9_Lb  - CH(g_w15_o.EL12, EL11, EL10), CE9_R = fCE9_Rb - CH(g_w15_o.ER12, ER11, ER10);
            u32 rhs13  = ((g_w15_o.AR8 - g_w15_o.AL8) - (S0(AR7) - S0(AL7)))
                       - ((T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - RING_DW12);
            u32 fca1 = CE9_R - T1_9_R - RING_DW13, fca2 = CE9_L - T1_9_L;
            u32 fce1 = CE9_R - RING_DW13,          fce2 = CE9_L;
            u32 hit13 = 0u, win_w13 = 0u;
#if R41_F13_MODE == 0
            u32 mar_b = AR7 & AR6, mar_x = AR7 ^ AR6;
            u32 mal_b = AL7 & AL6, mal_x = AL7 ^ AL6;
            u32 cer_b = ER11 & ER10, cer_e = ~ER11;
            u32 cel_b = EL11 & EL10, cel_e = ~EL11;
            u32 w13 = F13_GRAY_BASE;
#define CHK_F13_STEP(gx) do { \
                w13 ^= (gx); \
                u32 mR = mar_b ^ (mar_x & (fca1 - w13)); \
                u32 mL = mal_b ^ (mal_x & (fca2 - w13)); \
                u32 cR = cer_b ^ (cer_e & (fce1 - w13)); \
                u32 cL = cel_b ^ (cel_e & (fce2 - w13)); \
                u32 eq = (u32)((mR + cL) == (mL + cR + rhs13)); \
                hit13 |= eq; \
                win_w13 = eq ? w13 : win_w13; \
            } while (0)
            CHK_F13_STEP(0x00000000u); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G3); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G4); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G3); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
#undef CHK_F13_STEP
#else
            lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10,
                                fca1 + 1u, fca2 + 1u, fce1 + 1u, fce2 + 1u, rhs13};
            hit13 = extract_f13_affine(eq13_not, &win_w13, P1_DFS_ITERS_CALL);
#endif
            if (hit13 && n_f13 < P1_CAP_F13) {
                f13_surv_t sv;
                sv.AL9 = AL9; sv.AR9 = AR9; sv.AL8 = g_w15_o.AL8; sv.AR8 = g_w15_o.AR8;
                sv.AL7 = AL7; sv.AR7 = AR7; sv.EL12 = g_w15_o.EL12; sv.ER12 = g_w15_o.ER12;
                sv.EL11 = EL11; sv.ER11 = ER11;
                sv.T1_13_L = T1_13_L; sv.T1_13_R = T1_13_R;
                sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
                sv.T1_11_L = g_w15_o.T1_11_L; sv.T1_11_R = g_w15_o.T1_11_R;
                sv.T1_10_L = T1_10_L; sv.T1_10_R = T1_10_R;
                sv.T1_9_Lb = fT1_9_Lb; sv.T1_9_Rb = fT1_9_Rb;
                sv.CE9_Lb  = fCE9_Lb;  sv.CE9_Rb  = fCE9_Rb;
                sv.EL10_b  = EL10_b;   sv.ER10_b  = ER10_b;
                sv.w15 = w15; sv.w14 = w14; sv.w13 = win_w13; sv.t4 = t4;
                if (n_f13 == 0u) g_surv_f13_0 = sv; else if (n_f13 == 1u) g_surv_f13_1 = sv; else if (n_f13 == 2u) g_surv_f13_2 = sv; else if (n_f13 == 3u) g_surv_f13_3 = sv; else if (n_f13 == 4u) g_surv_f13_4 = sv; else g_surv_f13_5 = sv;
                n_f13++;
            }
        }
    }
    g_p1_f14_oi = n_f14_oi;
    g_p1_f14_blk = n_f14;
    g_p1_nf13 = n_f13;
    return n_f13;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A17   = RING_CA + RING_W17_REF, E17 = RING_CE + RING_W17_REF;
    const u32 KW17L = SHA256_K41[17] + RING_W17_REF, KW17R = SHA256_K41[17] + (RING_W17_REF + B31_DK);
    const u32 KW16L = SHA256_K41[16] + RING_W16_L,   KW16R = SHA256_K41[16] + (RING_W16_L + RING_DW16);
    const u32 KW14R = SHA256_K41[14] + RING_DW14;

    u32 n_f13 = 0u;
    g_win_n_eq11 = 0u; g_win_n_r10 = 0u; g_win_n_s3 = 0u; g_win_n_r6 = 0u;

    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f13 < P1_CAP_F13; blk++) {
        u32 blk_w15_steps = 0u;
        u32 blk_w15_open = 0u;
        u32 blk_w15_pushes = 0u;
        u32 blk_eq14 = 0u;
        g_p1_f14_blk = 0u;
        g_win_it_rem = P1_CAP_DFS_BLK;

        for (u32 oi = 0u; oi < P1_OUTER_BLK && n_f13 < P1_CAP_F13 && blk_w15_steps < P1_CAP_W15_STEPS_BLK && blk_w15_open < P1_CAP_W15_OPEN_BLK && blk_w15_pushes < P1_CAP_W15_POPS_BLK; oi++) {
            u256_t rv = independent_uniform_random256();
            u32 u0 = (u32)(rv.w0), u1 = (u32)(rv.w0 >> 32u);
            u32 u2 = (u32)(rv.w1), u3 = (u32)(rv.w1 >> 32u);
            u32 u4 = (u32)(rv.w2), u5 = (u32)(rv.w2 >> 32u);
            u32 t4 = (u32)(rv.w3);

            u32 A16 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
            u32 d_base = u1 & ~CORE_M_A19, AL15 = d_base | CORE_A1_19, AR15 = d_base | CORE_A2_19;
            u32 g_base = u2 & ~(CORE_M_E20 | CG25_MASK_U2);
            u32 EL16 = g_base | (CORE_E1_20 | CG25_VAL_U2), ER16 = g_base | (CORE_E2_20 | CG25_VAL_U2);
            u32 h_base = u3 & ~(CORE_M_E19 | CG25_MASK_U3), EL15 = h_base | CORE_E1_19, ER15 = h_base | CORE_E2_19;
            u32 ER14 = u4 | CG25_MASK_U4, EL14 = ER14 + CORE_DE18;
            u32 AL14 = u5, AR14 = AL14 ^ B31_DK;

            u32 a17s = A17 - S0(A16);
            u32 T1_17_L = a17s - MAJ(A16, AL15, AL14), T1_17_R = a17s - MAJ(A16, AR15, AR14);
            u32 AL13 = E17 - T1_17_L, AR13 = E17 - T1_17_R;
            u32 EL13 = T1_17_L - S1(EL16) - CH(EL16, EL15, EL14) - KW17L;
            u32 ER13 = T1_17_R - S1(ER16) - CH(ER16, ER15, ER14) - KW17R;
            u32 T1_16_L = A16 - (S0(AL15) + MAJ(AL15, AL14, AL13)), T1_16_R = A16 - (S0(AR15) + MAJ(AR15, AR14, AR13));
            u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
            u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - KW16L;
            u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - KW16R;
            u32 T1_15_L = AL15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = AR15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
            u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
            u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
            u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
            u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
            u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
            u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
            u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
            u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
            u32 T1_9_Lb = AL9 - S0(AL8), T1_9_Rb = AR9 - S0(AR8);
            u32 CE9_Lb = T1_13_L - S1(EL12) - SHA256_K41[13], CE9_Rb = T1_13_R - S1(ER12) - SHA256_K41[13];

            w15_outer_t o;
            o.EL11_base = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K41[15];
            o.ER11_base = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - (SHA256_K41[15] + RING_DW15);
            o.T1_11_L = T1_11_L; o.T1_11_R = T1_11_R;
            o.c_el10  = T1_14_L - S1(EL13) - SHA256_K41[14];
            o.c_er10  = T1_14_R - S1(ER13) - KW14R;
            o.c_ch13L = EL13 & EL12; o.m_ch13L = ~EL13;
            o.c_ch13R = ER13 & ER12; o.m_ch13R = ~ER13;
            o.c_t10L  = AL10 - S0(AL9); o.c_t10R = AR10 - S0(AR9);
            o.c_m98L  = AL9 & AL8; o.x_m98L = AL9 ^ AL8;
            o.c_m98R  = AR9 & AR8; o.x_m98R = AR9 ^ AR8;
            o.AR8 = AR8; o.AL8 = AL8; o.ER12 = ER12; o.EL12 = EL12;
            o.rhs14 = RING_DW5 - (CE9_Rb - CE9_Lb - RING_DW13) + (T1_9_Rb - T1_9_Lb);
            o.vm_br1 = VMASK_BR1; o.vv_br1 = VVAL_BR1;

            /* Iterative explicit-stack Joint (W[15] LSB-Echelon) x (Br1 BitWave) DFS */
            u32 sp = 0u;
            u32 b = 0u;
            u32 w15_orig = R41_F15_W0;
            u32 w15_rot  = R41_F15_W0;
            u32 piv_rot  = R41_F15_PIV_MASK;
            u32 mpiv_rot = R41_F15_MULTI_MASK;
            u32 bit_rot  = 1u;
            u32 carries  = (1u<<10u) | (1u<<11u) | (1u<<12u) | (1u<<13u);
            u64 cur      = 1ULL << 32u;
            g_w15_o = o;
            w15_outer_t o_rot = o;
            u32 eq14_oi = 0u;
            g_p1_f14_oi = 0u; g_p1_dfs_oi = 0u; g_p1_nf13 = n_f13;

            for (u32 stp = 0u; stp < P1_CAP_W15_STEPS_OUTER && n_f13 < P1_CAP_F13; stp++) {
                if (blk_w15_steps >= P1_CAP_W15_STEPS_BLK) break;
                u32 is_piv = piv_rot & 1u;
                u32 vec = 0u, vec_rot = 0u;
                if (is_piv) {
                    if (mpiv_rot & 1u) {
                        vec = R41_F15_MULTI_VEC_AT_BIT(b);
                        vec_rot = R41_F15_MULTI_VEC_ROT_AT_BIT(b);
                    } else {
                        vec = bit_rot;
                        vec_rot = 1u;
                    }
                }
                u32 c0 = 0u, c1 = 0u;
                u64 ncur0 = 0ULL, ncur1 = 0ULL;
                u32 wb0 = w15_rot & 1u;
                if ((o_rot.vm_br1 & 1u) == 0u) {
                    if (blk_w15_open >= P1_CAP_W15_OPEN_BLK) break;
                    blk_w15_open++;
                }
                blk_w15_steps++;
                w15_advance_bit(&o_rot, wb0, carries, cur, &c0, &ncur0);
                u32 has1 = 0u;
                if (is_piv) {
                    if (stp + 1u >= P1_CAP_W15_STEPS_OUTER || blk_w15_steps >= P1_CAP_W15_STEPS_BLK) break;
                    if ((o_rot.vm_br1 & 1u) == 0u) {
                        if (blk_w15_open >= P1_CAP_W15_OPEN_BLK) break;
                        blk_w15_open++;
                    }
                    stp++;
                    blk_w15_steps++;
                    w15_advance_bit(&o_rot, wb0 ^ 1u, carries, cur, &c1, &ncur1);
                    has1 = (ncur1 != 0ULL) ? 1u : 0u;
                }
                u32 has0 = (ncur0 != 0ULL) ? 1u : 0u;
                u32 nb = b + 1u;
                if (nb == 32u) {
                    if (has0 && eq14_oi < P1_CAP_EQ14_OUTER && blk_eq14 < P1_CAP_EQ14_BLK) {
                        eq14_oi++; blk_eq14++;
                        p1_process_eq14_hit(AL9, AR9, T1_13_L, T1_13_R, T1_12_L, T1_12_R, w15_orig, t4);
                        n_f13 = g_p1_nf13;
                    }
                    if (has1 && n_f13 < P1_CAP_F13 && eq14_oi < P1_CAP_EQ14_OUTER && blk_eq14 < P1_CAP_EQ14_BLK) {
                        eq14_oi++; blk_eq14++;
                        p1_process_eq14_hit(AL9, AR9, T1_13_L, T1_13_R, T1_12_L, T1_12_R, w15_orig ^ vec, t4);
                        n_f13 = g_p1_nf13;
                    }
                    if (sp == 0u) break;
                    sp--;
                    w15_orig = g_w15_stk_w15[sp].v;
                    u32 cb = g_w15_stk_cb[sp].v;
                    cur = g_w15_stk_cur[sp].v;
                    b = cb & 31u;
                    carries = cb >> 5u;
                    w15_rot = ror32_var_free(w15_orig, b);
                    piv_rot = ror32_var_free(R41_F15_PIV_MASK, b);
                    mpiv_rot = ror32_var_free(R41_F15_MULTI_MASK, b);
                    bit_rot = rol32_var_free(1u, b);
                    o_rot = w15_outer_align(&o, b);
                } else if (has0 && has1) {
                    if (sp < R41_F15_STK_BANK && blk_w15_pushes < P1_CAP_W15_POPS_BLK) {
                        blk_w15_pushes++;
                        g_w15_stk_w15[sp].v = w15_orig ^ vec;
                        g_w15_stk_cb[sp].v  = (c1 << 5u) | nb;
                        g_w15_stk_cur[sp].v = ncur1;
                        sp++;
                    }
                    carries = c0; cur = ncur0; b = nb;
                    w15_rot = rr32(w15_rot, 1u);
                    piv_rot = rr32(piv_rot, 1u);
                    mpiv_rot = rr32(mpiv_rot, 1u);
                    bit_rot = rl32(bit_rot, 1u);
                    w15_outer_rot1(&o_rot);
                } else if (has0) {
                    carries = c0; cur = ncur0; b = nb;
                    w15_rot = rr32(w15_rot, 1u);
                    piv_rot = rr32(piv_rot, 1u);
                    mpiv_rot = rr32(mpiv_rot, 1u);
                    bit_rot = rl32(bit_rot, 1u);
                    w15_outer_rot1(&o_rot);
                } else if (has1) {
                    w15_orig ^= vec;
                    w15_rot ^= vec_rot;
                    carries = c1; cur = ncur1; b = nb;
                    w15_rot = rr32(w15_rot, 1u);
                    piv_rot = rr32(piv_rot, 1u);
                    mpiv_rot = rr32(mpiv_rot, 1u);
                    bit_rot = rl32(bit_rot, 1u);
                    w15_outer_rot1(&o_rot);
                } else {
                    if (sp == 0u) break;
                    sp--;
                    w15_orig = g_w15_stk_w15[sp].v;
                    u32 cb = g_w15_stk_cb[sp].v;
                    cur = g_w15_stk_cur[sp].v;
                    b = cb & 31u;
                    carries = cb >> 5u;
                    w15_rot = ror32_var_free(w15_orig, b);
                    piv_rot = ror32_var_free(R41_F15_PIV_MASK, b);
                    mpiv_rot = ror32_var_free(R41_F15_MULTI_MASK, b);
                    bit_rot = rol32_var_free(1u, b);
                    o_rot = w15_outer_align(&o, b);
                }
            }
        }
    }

    for (u32 si = 0u; si < n_f13; si++) {
        g_surv_f13 = (si == 0u) ? g_surv_f13_0 : ((si == 1u) ? g_surv_f13_1 : ((si == 2u) ? g_surv_f13_2 : ((si == 3u) ? g_surv_f13_3 : ((si == 4u) ? g_surv_f13_4 : g_surv_f13_5))));
        if (phase1_close_f13_survivor()) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        (void)phase1_run_window();
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A -- PHASE 2: REGISTER-ONLY INLINE-CAPPED M<=48 (CAP_A40=41, BM_BITS=512, CAP_BM_FP=22528, CAP_G1=3) ONLINE ENGINE
 *   - ZERO survivor buffers, ZERO Bloom/tag RAM! Inline scalar caps n_bm_fp<22528u, n_a40<41u, g_win_n_f5f16<2u, g_win_n_g1<3u.
 *   - Pins ONLY 1 word CV_1[0] (32 bits, A40 = CV_1[0] - IV[0]), back-solves W[0..4] + W[5]' + W[6]'
 *     (dW[6]' == 0 identically), checks F_5 and F_16^(R41), then gated A4b (CAP_F5_F16=2, 0 B extra RAM)
 *     replays unmodified r=5..16 from (sa..sh) to compute dynamic (caL,ceL) and checks 1q-SG(W[17]).
 *   - The ONLY addressed-memory arrays accessed in Phase 2 are the 24 flat 64-word (ab=6, width=32)
 *     256-bit-aligned SoA banks g_c_*[0..63]: 48 reads in run_window_r41 preload (reused directly for
 *     the register-only 512-bit bitmap) + 23 reads in confirm_candidate_r41.
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate_r41(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R41_MAX_CORES) return 0u;
    u32 tc_cv0 = g_c_CV1_0[core_idx].v;
    if (cv1.w[0] != tc_cv0) return 0u;

    u32 s5_0 = g_c_S5_0[core_idx].v, s5_1 = g_c_S5_1[core_idx].v;
    u32 s5_2 = g_c_S5_2[core_idx].v, s5_3 = g_c_S5_3[core_idx].v;
    u32 s5_4 = g_c_S5_4[core_idx].v, s5_5 = g_c_S5_5[core_idx].v;
    u32 s5_6 = g_c_S5_6[core_idx].v, s5_7 = g_c_S5_7[core_idx].v;
    u32 wl5  = g_c_WL_5[core_idx].v, wl6  = g_c_WL_6[core_idx].v;

    /* Exact p=5 IV -> CV_1 -> S_5 -> S_7 bridge (dW[0..4]==0, dW[6]'==0 identically!) */
    u32 a8 = s5_0, a7 = s5_1, a6 = s5_2, a5 = s5_3;
    u32 a4 = s5_4 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 a3 = cv1.w[0], a2 = cv1.w[1], a1 = cv1.w[2], a0 = cv1.w[3];
    u32 e4 = a0 + a4 - S0(a3) - MAJ(a3, a2, a1);
    u32 e5 = a1 + a5 - S0(a4) - MAJ(a4, a3, a2);
    u32 e6 = a2 + a6 - S0(a5) - MAJ(a5, a4, a3);

    u32 d_w5 = s5_7 + CH(s5_4, s5_5, s5_6) - e5 - CH(s5_4, s5_5, e6);
    u32 d_w6 = s5_6 - e6;
    u32 w5p  = wl5 + d_w5;
    u32 w6p  = wl6 + d_w6;
    if (ds0_add(w5p, RING_DW5) != (0u - RING_DW13)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R41_BACK_STEP(rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K41[(rk)]; \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K41[(rk)]); \
    } while (0)
    R41_BACK_STEP(0, a4);
    R41_BACK_STEP(1, a5);
    R41_BACK_STEP(2, a6);
    R41_BACK_STEP(3, a7);
    R41_BACK_STEP(4, a8);
#undef R41_BACK_STEP
    (void)e4;
    ml.w[5]  = w5p; mr.w[5]  = w5p + RING_DW5;
    ml.w[6]  = w6p; mr.w[6]  = w6p;
    ml.w[7]  = g_c_WL_7[core_idx].v;  mr.w[7]  = g_c_WR_7[core_idx].v;
    ml.w[8]  = g_c_WL_8[core_idx].v;  mr.w[8]  = g_c_WR_8[core_idx].v;
    ml.w[9]  = g_c_WL_9[core_idx].v;  mr.w[9]  = g_c_WR_9[core_idx].v;
    ml.w[10] = g_c_WL_10[core_idx].v; mr.w[10] = ml.w[10] + RING_DW10;
    ml.w[11] = g_c_WL_11[core_idx].v; mr.w[11] = ml.w[11] + RING_DW11;
    ml.w[12] = g_c_WL_12[core_idx].v; mr.w[12] = ml.w[12] + RING_DW12;
    ml.w[13] = g_c_WL_13[core_idx].v; mr.w[13] = ml.w[13] + RING_DW13;
    ml.w[14] = g_c_WL_14[core_idx].v; mr.w[14] = ml.w[14] + RING_DW14;
    ml.w[15] = g_c_WL_15[core_idx].v; mr.w[15] = ml.w[15] + RING_DW15;

    /* Floating-W[16] F_16^(R41) exact check (17-dim affine fiber; ZERO extra core-bank RAM!) */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, RING_DW16) != (0u - RING_DW15) || ds1_add(w16, RING_DW16) != (0u - RING_DW11)) return 0u;

    /* Gated A4b_floatw16_sg_wc (<= R41_CAP_F5_F16=2/win; pairwise-H1 Markov <= 4.713e-14): unrolled r=5..16
     * forward replay directly from bridged S_5 in local registers (sa..sh) -> dynamic (caL, ceL) & 1q-SG(W[17])! */
    if (g_win_n_f5f16 >= R41_CAP_F5_F16) return 0u;
    g_win_n_f5f16++;
    u32 aL=sa, bL=sb, cL=sc, dL=sd, eL=se, fL=sf, gL=sg, hL=sh;
    u32 aR=sa, bR=sb, cR=sc, dR=sd, eR=se, fR=sf, gR=sg, hR=sh;
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[5],  SHA256_K41[5]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[5],  SHA256_K41[5]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[6],  SHA256_K41[6]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[6],  SHA256_K41[6]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[7],  SHA256_K41[7]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[7],  SHA256_K41[7]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[8],  SHA256_K41[8]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[8],  SHA256_K41[8]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[9],  SHA256_K41[9]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[9],  SHA256_K41[9]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[10], SHA256_K41[10]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[10], SHA256_K41[10]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[11], SHA256_K41[11]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[11], SHA256_K41[11]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[12], SHA256_K41[12]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[12], SHA256_K41[12]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[13], SHA256_K41[13]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[13], SHA256_K41[13]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[14], SHA256_K41[14]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[14], SHA256_K41[14]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[15], SHA256_K41[15]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[15], SHA256_K41[15]);
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w16,             SHA256_K41[16]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w16 + RING_DW16, SHA256_K41[16]);
    if (aL != aR || (eL & CORE_M_E20) != CORE_E1_20 || (eR & CORE_M_E20) != CORE_E2_20 || (eL ^ eR) != CORE_M_E20) return 0u;
    u32 t1_17L = hL + S1(eL) + CH(eL, fL, gL) + SHA256_K41[17];
    u32 t1_17R = hR + S1(eR) + CH(eR, fR, gR) + SHA256_K41[17] + B31_DK;
    u32 caL = t1_17L + S0(aL) + MAJ(aL, bL, cL), caR = t1_17R + S0(aR) + MAJ(aR, bR, cR);
    u32 ceL = dL + t1_17L,                       ceR = dR + t1_17R;
    if (caL != caR || ceL != ceR) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (ds0_add(w17, B31_DK) != (0u - RING_DW16) || ds1_add(w17, B31_DK) != (0u - RING_DW12)) return 0u;
    if (((caL + w17) & CORE_XA) != (aL & CORE_XA) || ((ceL + w17) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R41_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress41_reg(cv1, ml);
    state8_t hr = compress41_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r41_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r41_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r41_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r41_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r41_found = 1u;
    return 1u;
}


#if R41_BM_BITS == 512 && R41_MAX_CORES <= 128
typedef struct { u64 w0, w1, w2, w3, w4, w5, w6, w7; } bm512_t;
LOCAL_NOINLINE bm512_t bm512_insert(bm512_t bm, u32 tv, u32 active) {
    u64 bt = active ? bit64_from_idx(tv & 63u) : 0ULL;
    u32 q = (tv >> 6u) & 7u;
    bm.w0 |= (q == 0u) ? bt : 0ULL;
    bm.w1 |= (q == 1u) ? bt : 0ULL;
    bm.w2 |= (q == 2u) ? bt : 0ULL;
    bm.w3 |= (q == 3u) ? bt : 0ULL;
    bm.w4 |= (q == 4u) ? bt : 0ULL;
    bm.w5 |= (q == 5u) ? bt : 0ULL;
    bm.w6 |= (q == 6u) ? bt : 0ULL;
    bm.w7 |= (q == 7u) ? bt : 0ULL;
    return bm;
}
#endif

LOCAL_NOINLINE u32 run_window_r41(void) {
    u256_t r0 = independent_uniform_random256();
    u256_t r1 = independent_uniform_random256();
    blk16_t b0;
    b0.w[0]  = (u32)(r0.w0);       b0.w[1]  = (u32)(r0.w0 >> 32u);
    b0.w[2]  = (u32)(r0.w1);       b0.w[3]  = (u32)(r0.w1 >> 32u);
    b0.w[4]  = (u32)(r0.w2);       b0.w[5]  = (u32)(r0.w2 >> 32u);
    b0.w[6]  = (u32)(r0.w3);       b0.w[7]  = (u32)(r0.w3 >> 32u);
    b0.w[8]  = (u32)(r1.w0);       b0.w[9]  = (u32)(r1.w0 >> 32u);
    b0.w[10] = (u32)(r1.w1);       b0.w[11] = (u32)(r1.w1 >> 32u);
    b0.w[12] = (u32)(r1.w2);       b0.w[13] = (u32)(r1.w2 >> 32u);
    b0.w[14] = (u32)(r1.w3);       u32 w15_base = (u32)(r1.w3 >> 32u); b0.w[15] = w15_base;

    u32 a15 = SHA256_IV[0], b15 = SHA256_IV[1], c15 = SHA256_IV[2], d15 = SHA256_IV[3];
    u32 e15 = SHA256_IV[4], f15 = SHA256_IV[5], g15 = SHA256_IV[6], h15 = SHA256_IV[7];
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K41[0]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K41[1]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K41[2]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K41[3]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K41[4]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K41[5]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6],  SHA256_K41[6]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7],  SHA256_K41[7]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8],  SHA256_K41[8]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9],  SHA256_K41[9]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K41[10]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K41[11]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K41[12]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K41[13]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K41[14]);

    u32 t1_15_base  = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K41[15] + w15_base;
    u32 t2_15       = S0(a15) + MAJ(a15, b15, c15);
    u32 a16_base    = t1_15_base + t2_15;
    u32 e16_base    = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + SHA256_K41[20];
    u32 c21  = b0.w[14] + s0(b0.w[6])  + b0.w[5];
    u32 c22  = s1(hw20) + s0(b0.w[7])  + b0.w[6];
    u32 c23  = hw16     + s0(b0.w[8])  + b0.w[7];
    u32 c24  = s0(b0.w[9])  + b0.w[8];
    u32 c25  = hw18     + s0(b0.w[10]) + b0.w[9];
    u32 c26  = s0(b0.w[11]) + b0.w[10];
    u32 c27  = hw20     + s0(b0.w[12]) + b0.w[11];
    u32 c28  = s0(b0.w[13]) + b0.w[12];
    u32 c29  = s0(b0.w[14]) + b0.w[13];
    u32 s0_w16 = s0(hw16), s0_w18 = s0(hw18), s0_w20 = s0(hw20);
    u32 c_r16 = g15 + SHA256_K41[16] + hw16;
    u32 c_r17 = f15 + SHA256_K41[17] + c17;
    u32 c_r18 = e15 + SHA256_K41[18] + hw18;
    u32 a15_or_b15 = a15 | b15, a15_and_b15 = a15 & b15, e15_xor_f15 = e15 ^ f15;

#if R41_MAX_CORES <= 128
    u32 ta0 = g_c_A40[0].v;
#define P2_LD_OPT(m) u32 ta##m = ((m##u) < g_ncores) ? g_c_A40[m].v : ta0
#if R41_MAX_CORES > 1
    P2_LD_OPT(1);
#endif
#if R41_MAX_CORES > 2
    P2_LD_OPT(2);
#endif
#if R41_MAX_CORES > 3
    P2_LD_OPT(3);
#endif
#if R41_MAX_CORES > 4
    P2_LD_OPT(4);
#endif
#if R41_MAX_CORES > 5
    P2_LD_OPT(5);
#endif
#if R41_MAX_CORES > 6
    P2_LD_OPT(6);
#endif
#if R41_MAX_CORES > 7
    P2_LD_OPT(7);
#endif
#if R41_MAX_CORES > 8
    P2_LD_OPT(8);
#endif
#if R41_MAX_CORES > 9
    P2_LD_OPT(9);
#endif
#if R41_MAX_CORES > 10
    P2_LD_OPT(10);
#endif
#if R41_MAX_CORES > 11
    P2_LD_OPT(11);
#endif
#if R41_MAX_CORES > 12
    P2_LD_OPT(12);
#endif
#if R41_MAX_CORES > 13
    P2_LD_OPT(13);
#endif
#if R41_MAX_CORES > 14
    P2_LD_OPT(14);
#endif
#if R41_MAX_CORES > 15
    P2_LD_OPT(15);
#endif
#if R41_MAX_CORES > 16
    P2_LD_OPT(16);
#endif
#if R41_MAX_CORES > 17
    P2_LD_OPT(17);
#endif
#if R41_MAX_CORES > 18
    P2_LD_OPT(18);
#endif
#if R41_MAX_CORES > 19
    P2_LD_OPT(19);
#endif
#if R41_MAX_CORES > 20
    P2_LD_OPT(20);
#endif
#if R41_MAX_CORES > 21
    P2_LD_OPT(21);
#endif
#if R41_MAX_CORES > 22
    P2_LD_OPT(22);
#endif
#if R41_MAX_CORES > 23
    P2_LD_OPT(23);
#endif
#if R41_MAX_CORES > 24
    P2_LD_OPT(24);
#endif
#if R41_MAX_CORES > 25
    P2_LD_OPT(25);
#endif
#if R41_MAX_CORES > 26
    P2_LD_OPT(26);
#endif
#if R41_MAX_CORES > 27
    P2_LD_OPT(27);
#endif
#if R41_MAX_CORES > 28
    P2_LD_OPT(28);
#endif
#if R41_MAX_CORES > 29
    P2_LD_OPT(29);
#endif
#if R41_MAX_CORES > 30
    P2_LD_OPT(30);
#endif
#if R41_MAX_CORES > 31
    P2_LD_OPT(31);
#endif
#if R41_MAX_CORES > 32
    P2_LD_OPT(32);
#endif
#if R41_MAX_CORES > 33
    P2_LD_OPT(33);
#endif
#if R41_MAX_CORES > 34
    P2_LD_OPT(34);
#endif
#if R41_MAX_CORES > 35
    P2_LD_OPT(35);
#endif
#if R41_MAX_CORES > 36
    P2_LD_OPT(36);
#endif
#if R41_MAX_CORES > 37
    P2_LD_OPT(37);
#endif
#if R41_MAX_CORES > 38
    P2_LD_OPT(38);
#endif
#if R41_MAX_CORES > 39
    P2_LD_OPT(39);
#endif
#if R41_MAX_CORES > 40
    P2_LD_OPT(40);
#endif
#if R41_MAX_CORES > 41
    P2_LD_OPT(41);
#endif
#if R41_MAX_CORES > 42
    P2_LD_OPT(42);
#endif
#if R41_MAX_CORES > 43
    P2_LD_OPT(43);
#endif
#if R41_MAX_CORES > 44
    P2_LD_OPT(44);
#endif
#if R41_MAX_CORES > 45
    P2_LD_OPT(45);
#endif
#if R41_MAX_CORES > 46
    P2_LD_OPT(46);
#endif
#if R41_MAX_CORES > 47
    P2_LD_OPT(47);
#endif
#if R41_MAX_CORES > 48
    P2_LD_OPT(48);
#endif
#if R41_MAX_CORES > 49
    P2_LD_OPT(49);
#endif
#if R41_MAX_CORES > 50
    P2_LD_OPT(50);
#endif
#if R41_MAX_CORES > 51
    P2_LD_OPT(51);
#endif
#if R41_MAX_CORES > 52
    P2_LD_OPT(52);
#endif
#if R41_MAX_CORES > 53
    P2_LD_OPT(53);
#endif
#if R41_MAX_CORES > 54
    P2_LD_OPT(54);
#endif
#if R41_MAX_CORES > 55
    P2_LD_OPT(55);
#endif
#if R41_MAX_CORES > 56
    P2_LD_OPT(56);
#endif
#if R41_MAX_CORES > 57
    P2_LD_OPT(57);
#endif
#if R41_MAX_CORES > 58
    P2_LD_OPT(58);
#endif
#if R41_MAX_CORES > 59
    P2_LD_OPT(59);
#endif
#if R41_MAX_CORES > 60
    P2_LD_OPT(60);
#endif
#if R41_MAX_CORES > 61
    P2_LD_OPT(61);
#endif
#if R41_MAX_CORES > 62
    P2_LD_OPT(62);
#endif
#if R41_MAX_CORES > 63
    P2_LD_OPT(63);
#endif
#if R41_MAX_CORES > 64
    P2_LD_OPT(64);
#endif
#if R41_MAX_CORES > 65
    P2_LD_OPT(65);
#endif
#if R41_MAX_CORES > 66
    P2_LD_OPT(66);
#endif
#if R41_MAX_CORES > 67
    P2_LD_OPT(67);
#endif
#if R41_MAX_CORES > 68
    P2_LD_OPT(68);
#endif
#if R41_MAX_CORES > 69
    P2_LD_OPT(69);
#endif
#if R41_MAX_CORES > 70
    P2_LD_OPT(70);
#endif
#if R41_MAX_CORES > 71
    P2_LD_OPT(71);
#endif
#if R41_MAX_CORES > 72
    P2_LD_OPT(72);
#endif
#if R41_MAX_CORES > 73
    P2_LD_OPT(73);
#endif
#if R41_MAX_CORES > 74
    P2_LD_OPT(74);
#endif
#if R41_MAX_CORES > 75
    P2_LD_OPT(75);
#endif
#if R41_MAX_CORES > 76
    P2_LD_OPT(76);
#endif
#if R41_MAX_CORES > 77
    P2_LD_OPT(77);
#endif
#if R41_MAX_CORES > 78
    P2_LD_OPT(78);
#endif
#if R41_MAX_CORES > 79
    P2_LD_OPT(79);
#endif
#if R41_MAX_CORES > 80
    P2_LD_OPT(80);
#endif
#if R41_MAX_CORES > 81
    P2_LD_OPT(81);
#endif
#if R41_MAX_CORES > 82
    P2_LD_OPT(82);
#endif
#if R41_MAX_CORES > 83
    P2_LD_OPT(83);
#endif
#if R41_MAX_CORES > 84
    P2_LD_OPT(84);
#endif
#if R41_MAX_CORES > 85
    P2_LD_OPT(85);
#endif
#if R41_MAX_CORES > 86
    P2_LD_OPT(86);
#endif
#if R41_MAX_CORES > 87
    P2_LD_OPT(87);
#endif
#if R41_MAX_CORES > 88
    P2_LD_OPT(88);
#endif
#if R41_MAX_CORES > 89
    P2_LD_OPT(89);
#endif
#if R41_MAX_CORES > 90
    P2_LD_OPT(90);
#endif
#if R41_MAX_CORES > 91
    P2_LD_OPT(91);
#endif
#if R41_MAX_CORES > 92
    P2_LD_OPT(92);
#endif
#if R41_MAX_CORES > 93
    P2_LD_OPT(93);
#endif
#if R41_MAX_CORES > 94
    P2_LD_OPT(94);
#endif
#if R41_MAX_CORES > 95
    P2_LD_OPT(95);
#endif
#if R41_MAX_CORES > 96
    P2_LD_OPT(96);
#endif
#if R41_MAX_CORES > 97
    P2_LD_OPT(97);
#endif
#if R41_MAX_CORES > 98
    P2_LD_OPT(98);
#endif
#if R41_MAX_CORES > 99
    P2_LD_OPT(99);
#endif
#if R41_MAX_CORES > 100
    P2_LD_OPT(100);
#endif
#if R41_MAX_CORES > 101
    P2_LD_OPT(101);
#endif
#if R41_MAX_CORES > 102
    P2_LD_OPT(102);
#endif
#if R41_MAX_CORES > 103
    P2_LD_OPT(103);
#endif
#if R41_MAX_CORES > 104
    P2_LD_OPT(104);
#endif
#if R41_MAX_CORES > 105
    P2_LD_OPT(105);
#endif
#if R41_MAX_CORES > 106
    P2_LD_OPT(106);
#endif
#if R41_MAX_CORES > 107
    P2_LD_OPT(107);
#endif
#if R41_MAX_CORES > 108
    P2_LD_OPT(108);
#endif
#if R41_MAX_CORES > 109
    P2_LD_OPT(109);
#endif
#if R41_MAX_CORES > 110
    P2_LD_OPT(110);
#endif
#if R41_MAX_CORES > 111
    P2_LD_OPT(111);
#endif
#if R41_MAX_CORES > 112
    P2_LD_OPT(112);
#endif
#if R41_MAX_CORES > 113
    P2_LD_OPT(113);
#endif
#if R41_MAX_CORES > 114
    P2_LD_OPT(114);
#endif
#if R41_MAX_CORES > 115
    P2_LD_OPT(115);
#endif
#if R41_MAX_CORES > 116
    P2_LD_OPT(116);
#endif
#if R41_MAX_CORES > 117
    P2_LD_OPT(117);
#endif
#if R41_MAX_CORES > 118
    P2_LD_OPT(118);
#endif
#if R41_MAX_CORES > 119
    P2_LD_OPT(119);
#endif
#if R41_MAX_CORES > 120
    P2_LD_OPT(120);
#endif
#if R41_MAX_CORES > 121
    P2_LD_OPT(121);
#endif
#if R41_MAX_CORES > 122
    P2_LD_OPT(122);
#endif
#if R41_MAX_CORES > 123
    P2_LD_OPT(123);
#endif
#if R41_MAX_CORES > 124
    P2_LD_OPT(124);
#endif
#if R41_MAX_CORES > 125
    P2_LD_OPT(125);
#endif
#if R41_MAX_CORES > 126
    P2_LD_OPT(126);
#endif
#if R41_MAX_CORES > 127
    P2_LD_OPT(127);
#endif
#undef P2_LD_OPT
#endif

#if R41_BM_BITS == 64
    u64 bm0 = 0ULL;
#if R41_MAX_CORES <= 128
#define P2_BM_ADD(idx_m, tav) do { if ((idx_m) < g_ncores) bm0 |= bit64_from_idx((tav) & 63u); } while (0)
#else
    for (u32 m = 0u; m < R41_MAX_CORES; m++) {
        if (m < g_ncores) bm0 |= bit64_from_idx(g_c_A40[m].v & 63u);
    }
#endif
#elif R41_BM_BITS == 256
    u64 bm0 = 0ULL, bm1 = 0ULL, bm2 = 0ULL, bm3 = 0ULL;
#if R41_MAX_CORES <= 128
#define P2_BM_ADD(idx_m, tav) do { \
        if ((idx_m) < g_ncores) { \
            u32 _tv = (tav) & 255u; \
            u64 _bt = bit64_from_idx(_tv & 63u); \
            u32 _q = _tv >> 6u; \
            bm0 |= (_q == 0u) ? _bt : 0ULL; \
            bm1 |= (_q == 1u) ? _bt : 0ULL; \
            bm2 |= (_q == 2u) ? _bt : 0ULL; \
            bm3 |= (_q == 3u) ? _bt : 0ULL; \
        } \
    } while (0)
#else
    for (u32 m = 0u; m < R41_MAX_CORES; m++) {
        if (m < g_ncores) {
            u32 tv = g_c_A40[m].v & 255u;
            u64 bt = bit64_from_idx(tv & 63u);
            u32 q = tv >> 6u;
            if (q == 0u) bm0 |= bt; else if (q == 1u) bm1 |= bt; else if (q == 2u) bm2 |= bt; else bm3 |= bt;
        }
    }
#endif
#elif R41_BM_BITS == 512
#if R41_MAX_CORES <= 128
    bm512_t bm = {0ULL, 0ULL, 0ULL, 0ULL, 0ULL, 0ULL, 0ULL, 0ULL};
#define P2_BM_ADD(idx_m, tav) do { bm = bm512_insert(bm, (tav), (u32)((idx_m) < g_ncores)); } while (0)
#else
    u64 bm0 = 0ULL, bm1 = 0ULL, bm2 = 0ULL, bm3 = 0ULL;
    u64 bm4 = 0ULL, bm5 = 0ULL, bm6 = 0ULL, bm7 = 0ULL;
    for (u32 m = 0u; m < R41_MAX_CORES; m++) {
        if (m < g_ncores) {
            u32 tv = g_c_A40[m].v & 511u;
            u64 bt = bit64_from_idx(tv & 63u);
            u32 q = tv >> 6u;
            if (q == 0u) bm0 |= bt; else if (q == 1u) bm1 |= bt; else if (q == 2u) bm2 |= bt; else if (q == 3u) bm3 |= bt;
            else if (q == 4u) bm4 |= bt; else if (q == 5u) bm5 |= bt; else if (q == 6u) bm6 |= bt; else bm7 |= bt;
        }
    }
#endif
#endif
#ifdef P2_BM_ADD
    /* Reuse preloaded scalar registers ta0..ta(M-1) with ZERO extra ab=6 memory reads! */
    P2_BM_ADD(0u, ta0);
#if R41_MAX_CORES > 1
    P2_BM_ADD(1u, ta1);
#endif
#if R41_MAX_CORES > 2
    P2_BM_ADD(2u, ta2);
#endif
#if R41_MAX_CORES > 3
    P2_BM_ADD(3u, ta3);
#endif
#if R41_MAX_CORES > 4
    P2_BM_ADD(4u, ta4);
#endif
#if R41_MAX_CORES > 5
    P2_BM_ADD(5u, ta5);
#endif
#if R41_MAX_CORES > 6
    P2_BM_ADD(6u, ta6);
#endif
#if R41_MAX_CORES > 7
    P2_BM_ADD(7u, ta7);
#endif
#if R41_MAX_CORES > 8
    P2_BM_ADD(8u, ta8);
#endif
#if R41_MAX_CORES > 9
    P2_BM_ADD(9u, ta9);
#endif
#if R41_MAX_CORES > 10
    P2_BM_ADD(10u, ta10);
#endif
#if R41_MAX_CORES > 11
    P2_BM_ADD(11u, ta11);
#endif
#if R41_MAX_CORES > 12
    P2_BM_ADD(12u, ta12);
#endif
#if R41_MAX_CORES > 13
    P2_BM_ADD(13u, ta13);
#endif
#if R41_MAX_CORES > 14
    P2_BM_ADD(14u, ta14);
#endif
#if R41_MAX_CORES > 15
    P2_BM_ADD(15u, ta15);
#endif
#if R41_MAX_CORES > 16
    P2_BM_ADD(16u, ta16);
#endif
#if R41_MAX_CORES > 17
    P2_BM_ADD(17u, ta17);
#endif
#if R41_MAX_CORES > 18
    P2_BM_ADD(18u, ta18);
#endif
#if R41_MAX_CORES > 19
    P2_BM_ADD(19u, ta19);
#endif
#if R41_MAX_CORES > 20
    P2_BM_ADD(20u, ta20);
#endif
#if R41_MAX_CORES > 21
    P2_BM_ADD(21u, ta21);
#endif
#if R41_MAX_CORES > 22
    P2_BM_ADD(22u, ta22);
#endif
#if R41_MAX_CORES > 23
    P2_BM_ADD(23u, ta23);
#endif
#if R41_MAX_CORES > 24
    P2_BM_ADD(24u, ta24);
#endif
#if R41_MAX_CORES > 25
    P2_BM_ADD(25u, ta25);
#endif
#if R41_MAX_CORES > 26
    P2_BM_ADD(26u, ta26);
#endif
#if R41_MAX_CORES > 27
    P2_BM_ADD(27u, ta27);
#endif
#if R41_MAX_CORES > 28
    P2_BM_ADD(28u, ta28);
#endif
#if R41_MAX_CORES > 29
    P2_BM_ADD(29u, ta29);
#endif
#if R41_MAX_CORES > 30
    P2_BM_ADD(30u, ta30);
#endif
#if R41_MAX_CORES > 31
    P2_BM_ADD(31u, ta31);
#endif
#if R41_MAX_CORES > 32
    P2_BM_ADD(32u, ta32);
#endif
#if R41_MAX_CORES > 33
    P2_BM_ADD(33u, ta33);
#endif
#if R41_MAX_CORES > 34
    P2_BM_ADD(34u, ta34);
#endif
#if R41_MAX_CORES > 35
    P2_BM_ADD(35u, ta35);
#endif
#if R41_MAX_CORES > 36
    P2_BM_ADD(36u, ta36);
#endif
#if R41_MAX_CORES > 37
    P2_BM_ADD(37u, ta37);
#endif
#if R41_MAX_CORES > 38
    P2_BM_ADD(38u, ta38);
#endif
#if R41_MAX_CORES > 39
    P2_BM_ADD(39u, ta39);
#endif
#if R41_MAX_CORES > 40
    P2_BM_ADD(40u, ta40);
#endif
#if R41_MAX_CORES > 41
    P2_BM_ADD(41u, ta41);
#endif
#if R41_MAX_CORES > 42
    P2_BM_ADD(42u, ta42);
#endif
#if R41_MAX_CORES > 43
    P2_BM_ADD(43u, ta43);
#endif
#if R41_MAX_CORES > 44
    P2_BM_ADD(44u, ta44);
#endif
#if R41_MAX_CORES > 45
    P2_BM_ADD(45u, ta45);
#endif
#if R41_MAX_CORES > 46
    P2_BM_ADD(46u, ta46);
#endif
#if R41_MAX_CORES > 47
    P2_BM_ADD(47u, ta47);
#endif
#if R41_MAX_CORES > 48
    for (u32 m = 48u; m < R41_MAX_CORES; m++) {
        if (m < g_ncores) {
            u32 tv = g_c_A40[m].v;
#if R41_BM_BITS == 64
            bm0 |= bit64_from_idx(tv & 63u);
#elif R41_BM_BITS == 256
            tv &= 255u; u64 bt = bit64_from_idx(tv & 63u); u32 q = tv >> 6u;
            bm0 |= (q==0u)?bt:0ULL; bm1 |= (q==1u)?bt:0ULL; bm2 |= (q==2u)?bt:0ULL; bm3 |= (q==3u)?bt:0ULL;
#elif R41_BM_BITS == 512
            bm = bm512_insert(bm, tv, 1u);
#endif
        }
    }
#endif
#undef P2_BM_ADD
#if R41_BM_BITS == 512 && R41_MAX_CORES <= 128
    u64 bm0 = bm.w0, bm1 = bm.w1, bm2 = bm.w2, bm3 = bm.w3;
    u64 bm4 = bm.w4, bm5 = bm.w5, bm6 = bm.w6, bm7 = bm.w7;
#endif
#endif

    u32 n_a40 = 0u;
#if R41_BM_BITS > 0
    u32 n_bm_fp = 0u;
#endif
    g_win_n_f5f16 = 0u;
    g_win_n_g1 = 0u;

#define R41_ROUND_MX(wk, kv) do { \
        u32 _x = a ^ b; \
        u32 _t1 = h + S1(e) + (g ^ (e & (f ^ g))) + (kv) + (wk); \
        u32 _t2 = S0(a) + (b ^ (_x & x_prev)); \
        x_prev = _x; \
        h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; \
    } while (0)

    for (u32 cvi = 0u; cvi < R41_WIN_DRAWS; cvi++) {
        u32 w15 = w15_base + cvi;
        u32 a = a16_base + cvi, b = a15, c = b15, d = c15;
        u32 e = e16_base + cvi, f = e15, g = f15, h = g15;
        u32 x_prev = a ^ b;
        { u32 t1 = c_r16 + S1(e) + (f15 ^ (e & e15_xor_f15));
          u32 t2 = S0(a) + ((a & a15_or_b15) | a15_and_b15);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 s1_w15 = s1(w15), w17 = s1_w15 + c17;
        { u32 _x = a ^ b;
          u32 t1 = c_r17 + s1_w15 + S1(e) + (g ^ (e & (f ^ g)));
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        { u32 _x = a ^ b;
          u32 t1 = c_r18 + S1(e) + (g ^ (e & (f ^ g)));
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w19 = s1(w17) + c19;       R41_ROUND_MX(w19, SHA256_K41[19]);
        { u32 _x = a ^ b;
          u32 t1 = h + S1(e) + (g ^ (e & (f ^ g))) + hw20_k20;
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w21 = s1(w19) + c21;       R41_ROUND_MX(w21, SHA256_K41[21]);
        u32 w22 = w15     + c22;       R41_ROUND_MX(w22, SHA256_K41[22]);
        u32 w23 = s1(w21) + c23;       R41_ROUND_MX(w23, SHA256_K41[23]);
        u32 w24 = s1(w22) + w17 + c24; R41_ROUND_MX(w24, SHA256_K41[24]);
        u32 w25 = s1(w23) + c25;       R41_ROUND_MX(w25, SHA256_K41[25]);
        u32 w26 = s1(w24) + w19 + c26; R41_ROUND_MX(w26, SHA256_K41[26]);
        u32 w27 = s1(w25) + c27;       R41_ROUND_MX(w27, SHA256_K41[27]);
        u32 w28 = s1(w26) + w21 + c28; R41_ROUND_MX(w28, SHA256_K41[28]);
        u32 w29 = s1(w27) + w22 + c29; R41_ROUND_MX(w29, SHA256_K41[29]);
        u32 w30 = s1(w28) + w23 + s0(w15)  + b0.w[14]; R41_ROUND_MX(w30, SHA256_K41[30]);
        u32 w31 = s1(w29) + w24 + s0_w16   + w15;      R41_ROUND_MX(w31, SHA256_K41[31]);
        u32 w32 = s1(w30) + w25 + s0(w17)  + hw16;     R41_ROUND_MX(w32, SHA256_K41[32]);
        u32 w33 = s1(w31) + w26 + s0_w18   + w17;      R41_ROUND_MX(w33, SHA256_K41[33]);
        u32 w34 = s1(w32) + w27 + s0(w19)  + hw18;     R41_ROUND_MX(w34, SHA256_K41[34]);
        u32 w35 = s1(w33) + w28 + s0_w20   + w19;      R41_ROUND_MX(w35, SHA256_K41[35]);
        u32 w36 = s1(w34) + w29 + s0(w21)  + hw20;     R41_ROUND_MX(w36, SHA256_K41[36]);
        u32 w37 = s1(w35) + w30 + s0(w22)  + w21;      R41_ROUND_MX(w37, SHA256_K41[37]);
        u32 w38 = s1(w36) + w31 + s0(w23)  + w22;      R41_ROUND_MX(w38, SHA256_K41[38]);
        u32 w39 = s1(w37) + w32 + s0(w24)  + w23;      R41_ROUND_MX(w39, SHA256_K41[39]);
        u32 w40 = s1(w38) + w33 + s0(w25)  + w24;
        u32 t1_40 = h + S1(e) + (g ^ (e & (f ^ g))) + SHA256_K41[40] + w40;
        u32 t2_40 = S0(a) + (b ^ ((a ^ b) & x_prev));
        u32 a40_val = t1_40 + t2_40;

#if R41_BM_BITS == 64
        if (!bit_u64_const(bm0, a40_val & 63u)) continue;
        if (n_bm_fp >= R41_CAP_BM_FP) continue;
        n_bm_fp++;
#elif R41_BM_BITS == 256
        {
            u64 bml = (a40_val & 64u)  ? bm1 : bm0;
            u64 bmh = (a40_val & 64u)  ? bm3 : bm2;
            u64 bmw = (a40_val & 128u) ? bmh : bml;
            if (!bit_u64_const(bmw, a40_val & 63u)) continue;
            if (n_bm_fp >= R41_CAP_BM_FP) continue;
            n_bm_fp++;
        }
#elif R41_BM_BITS == 512
        {
            u64 l0 = (a40_val & 64u)  ? bm1 : bm0;
            u64 l1 = (a40_val & 64u)  ? bm3 : bm2;
            u64 l2 = (a40_val & 64u)  ? bm5 : bm4;
            u64 l3 = (a40_val & 64u)  ? bm7 : bm6;
            u64 lo = (a40_val & 128u) ? l1 : l0;
            u64 hi = (a40_val & 128u) ? l3 : l2;
            u64 bmw = (a40_val & 256u) ? hi : lo;
            if (!bit_u64_const(bmw, a40_val & 63u)) continue;
            if (n_bm_fp >= R41_CAP_BM_FP) continue;
            n_bm_fp++;
        }
#endif

        u32 hit = 0u, hit_m = 0u;
#if R41_MAX_CORES <= 128
#define CHK_CORE(idx_m, tav) do { \
            u32 eq = (u32)((idx_m) < g_ncores) & (u32)(a40_val == (tav)); \
            hit |= eq; \
            if (eq) hit_m = (idx_m); \
        } while (0)
        CHK_CORE(0u, ta0);
#if R41_MAX_CORES > 1
        CHK_CORE(1u, ta1);
#endif
#if R41_MAX_CORES > 2
        CHK_CORE(2u, ta2);
#endif
#if R41_MAX_CORES > 3
        CHK_CORE(3u, ta3);
#endif
#if R41_MAX_CORES > 4
        CHK_CORE(4u, ta4);
#endif
#if R41_MAX_CORES > 5
        CHK_CORE(5u, ta5);
#endif
#if R41_MAX_CORES > 6
        CHK_CORE(6u, ta6);
#endif
#if R41_MAX_CORES > 7
        CHK_CORE(7u, ta7);
#endif
#if R41_MAX_CORES > 8
        CHK_CORE(8u, ta8);
#endif
#if R41_MAX_CORES > 9
        CHK_CORE(9u, ta9);
#endif
#if R41_MAX_CORES > 10
        CHK_CORE(10u, ta10);
#endif
#if R41_MAX_CORES > 11
        CHK_CORE(11u, ta11);
#endif
#if R41_MAX_CORES > 12
        CHK_CORE(12u, ta12);
#endif
#if R41_MAX_CORES > 13
        CHK_CORE(13u, ta13);
#endif
#if R41_MAX_CORES > 14
        CHK_CORE(14u, ta14);
#endif
#if R41_MAX_CORES > 15
        CHK_CORE(15u, ta15);
#endif
#if R41_MAX_CORES > 16
        CHK_CORE(16u, ta16);
#endif
#if R41_MAX_CORES > 17
        CHK_CORE(17u, ta17);
#endif
#if R41_MAX_CORES > 18
        CHK_CORE(18u, ta18);
#endif
#if R41_MAX_CORES > 19
        CHK_CORE(19u, ta19);
#endif
#if R41_MAX_CORES > 20
        CHK_CORE(20u, ta20);
#endif
#if R41_MAX_CORES > 21
        CHK_CORE(21u, ta21);
#endif
#if R41_MAX_CORES > 22
        CHK_CORE(22u, ta22);
#endif
#if R41_MAX_CORES > 23
        CHK_CORE(23u, ta23);
#endif
#if R41_MAX_CORES > 24
        CHK_CORE(24u, ta24);
#endif
#if R41_MAX_CORES > 25
        CHK_CORE(25u, ta25);
#endif
#if R41_MAX_CORES > 26
        CHK_CORE(26u, ta26);
#endif
#if R41_MAX_CORES > 27
        CHK_CORE(27u, ta27);
#endif
#if R41_MAX_CORES > 28
        CHK_CORE(28u, ta28);
#endif
#if R41_MAX_CORES > 29
        CHK_CORE(29u, ta29);
#endif
#if R41_MAX_CORES > 30
        CHK_CORE(30u, ta30);
#endif
#if R41_MAX_CORES > 31
        CHK_CORE(31u, ta31);
#endif
#if R41_MAX_CORES > 32
        CHK_CORE(32u, ta32);
#endif
#if R41_MAX_CORES > 33
        CHK_CORE(33u, ta33);
#endif
#if R41_MAX_CORES > 34
        CHK_CORE(34u, ta34);
#endif
#if R41_MAX_CORES > 35
        CHK_CORE(35u, ta35);
#endif
#if R41_MAX_CORES > 36
        CHK_CORE(36u, ta36);
#endif
#if R41_MAX_CORES > 37
        CHK_CORE(37u, ta37);
#endif
#if R41_MAX_CORES > 38
        CHK_CORE(38u, ta38);
#endif
#if R41_MAX_CORES > 39
        CHK_CORE(39u, ta39);
#endif
#if R41_MAX_CORES > 40
        CHK_CORE(40u, ta40);
#endif
#if R41_MAX_CORES > 41
        CHK_CORE(41u, ta41);
#endif
#if R41_MAX_CORES > 42
        CHK_CORE(42u, ta42);
#endif
#if R41_MAX_CORES > 43
        CHK_CORE(43u, ta43);
#endif
#if R41_MAX_CORES > 44
        CHK_CORE(44u, ta44);
#endif
#if R41_MAX_CORES > 45
        CHK_CORE(45u, ta45);
#endif
#if R41_MAX_CORES > 46
        CHK_CORE(46u, ta46);
#endif
#if R41_MAX_CORES > 47
        CHK_CORE(47u, ta47);
#endif
#if R41_MAX_CORES > 48
        CHK_CORE(48u, ta48);
#endif
#if R41_MAX_CORES > 49
        CHK_CORE(49u, ta49);
#endif
#if R41_MAX_CORES > 50
        CHK_CORE(50u, ta50);
#endif
#if R41_MAX_CORES > 51
        CHK_CORE(51u, ta51);
#endif
#if R41_MAX_CORES > 52
        CHK_CORE(52u, ta52);
#endif
#if R41_MAX_CORES > 53
        CHK_CORE(53u, ta53);
#endif
#if R41_MAX_CORES > 54
        CHK_CORE(54u, ta54);
#endif
#if R41_MAX_CORES > 55
        CHK_CORE(55u, ta55);
#endif
#if R41_MAX_CORES > 56
        CHK_CORE(56u, ta56);
#endif
#if R41_MAX_CORES > 57
        CHK_CORE(57u, ta57);
#endif
#if R41_MAX_CORES > 58
        CHK_CORE(58u, ta58);
#endif
#if R41_MAX_CORES > 59
        CHK_CORE(59u, ta59);
#endif
#if R41_MAX_CORES > 60
        CHK_CORE(60u, ta60);
#endif
#if R41_MAX_CORES > 61
        CHK_CORE(61u, ta61);
#endif
#if R41_MAX_CORES > 62
        CHK_CORE(62u, ta62);
#endif
#if R41_MAX_CORES > 63
        CHK_CORE(63u, ta63);
#endif
#if R41_MAX_CORES > 64
        CHK_CORE(64u, ta64);
#endif
#if R41_MAX_CORES > 65
        CHK_CORE(65u, ta65);
#endif
#if R41_MAX_CORES > 66
        CHK_CORE(66u, ta66);
#endif
#if R41_MAX_CORES > 67
        CHK_CORE(67u, ta67);
#endif
#if R41_MAX_CORES > 68
        CHK_CORE(68u, ta68);
#endif
#if R41_MAX_CORES > 69
        CHK_CORE(69u, ta69);
#endif
#if R41_MAX_CORES > 70
        CHK_CORE(70u, ta70);
#endif
#if R41_MAX_CORES > 71
        CHK_CORE(71u, ta71);
#endif
#if R41_MAX_CORES > 72
        CHK_CORE(72u, ta72);
#endif
#if R41_MAX_CORES > 73
        CHK_CORE(73u, ta73);
#endif
#if R41_MAX_CORES > 74
        CHK_CORE(74u, ta74);
#endif
#if R41_MAX_CORES > 75
        CHK_CORE(75u, ta75);
#endif
#if R41_MAX_CORES > 76
        CHK_CORE(76u, ta76);
#endif
#if R41_MAX_CORES > 77
        CHK_CORE(77u, ta77);
#endif
#if R41_MAX_CORES > 78
        CHK_CORE(78u, ta78);
#endif
#if R41_MAX_CORES > 79
        CHK_CORE(79u, ta79);
#endif
#if R41_MAX_CORES > 80
        CHK_CORE(80u, ta80);
#endif
#if R41_MAX_CORES > 81
        CHK_CORE(81u, ta81);
#endif
#if R41_MAX_CORES > 82
        CHK_CORE(82u, ta82);
#endif
#if R41_MAX_CORES > 83
        CHK_CORE(83u, ta83);
#endif
#if R41_MAX_CORES > 84
        CHK_CORE(84u, ta84);
#endif
#if R41_MAX_CORES > 85
        CHK_CORE(85u, ta85);
#endif
#if R41_MAX_CORES > 86
        CHK_CORE(86u, ta86);
#endif
#if R41_MAX_CORES > 87
        CHK_CORE(87u, ta87);
#endif
#if R41_MAX_CORES > 88
        CHK_CORE(88u, ta88);
#endif
#if R41_MAX_CORES > 89
        CHK_CORE(89u, ta89);
#endif
#if R41_MAX_CORES > 90
        CHK_CORE(90u, ta90);
#endif
#if R41_MAX_CORES > 91
        CHK_CORE(91u, ta91);
#endif
#if R41_MAX_CORES > 92
        CHK_CORE(92u, ta92);
#endif
#if R41_MAX_CORES > 93
        CHK_CORE(93u, ta93);
#endif
#if R41_MAX_CORES > 94
        CHK_CORE(94u, ta94);
#endif
#if R41_MAX_CORES > 95
        CHK_CORE(95u, ta95);
#endif
#if R41_MAX_CORES > 96
        CHK_CORE(96u, ta96);
#endif
#if R41_MAX_CORES > 97
        CHK_CORE(97u, ta97);
#endif
#if R41_MAX_CORES > 98
        CHK_CORE(98u, ta98);
#endif
#if R41_MAX_CORES > 99
        CHK_CORE(99u, ta99);
#endif
#if R41_MAX_CORES > 100
        CHK_CORE(100u, ta100);
#endif
#if R41_MAX_CORES > 101
        CHK_CORE(101u, ta101);
#endif
#if R41_MAX_CORES > 102
        CHK_CORE(102u, ta102);
#endif
#if R41_MAX_CORES > 103
        CHK_CORE(103u, ta103);
#endif
#if R41_MAX_CORES > 104
        CHK_CORE(104u, ta104);
#endif
#if R41_MAX_CORES > 105
        CHK_CORE(105u, ta105);
#endif
#if R41_MAX_CORES > 106
        CHK_CORE(106u, ta106);
#endif
#if R41_MAX_CORES > 107
        CHK_CORE(107u, ta107);
#endif
#if R41_MAX_CORES > 108
        CHK_CORE(108u, ta108);
#endif
#if R41_MAX_CORES > 109
        CHK_CORE(109u, ta109);
#endif
#if R41_MAX_CORES > 110
        CHK_CORE(110u, ta110);
#endif
#if R41_MAX_CORES > 111
        CHK_CORE(111u, ta111);
#endif
#if R41_MAX_CORES > 112
        CHK_CORE(112u, ta112);
#endif
#if R41_MAX_CORES > 113
        CHK_CORE(113u, ta113);
#endif
#if R41_MAX_CORES > 114
        CHK_CORE(114u, ta114);
#endif
#if R41_MAX_CORES > 115
        CHK_CORE(115u, ta115);
#endif
#if R41_MAX_CORES > 116
        CHK_CORE(116u, ta116);
#endif
#if R41_MAX_CORES > 117
        CHK_CORE(117u, ta117);
#endif
#if R41_MAX_CORES > 118
        CHK_CORE(118u, ta118);
#endif
#if R41_MAX_CORES > 119
        CHK_CORE(119u, ta119);
#endif
#if R41_MAX_CORES > 120
        CHK_CORE(120u, ta120);
#endif
#if R41_MAX_CORES > 121
        CHK_CORE(121u, ta121);
#endif
#if R41_MAX_CORES > 122
        CHK_CORE(122u, ta122);
#endif
#if R41_MAX_CORES > 123
        CHK_CORE(123u, ta123);
#endif
#if R41_MAX_CORES > 124
        CHK_CORE(124u, ta124);
#endif
#if R41_MAX_CORES > 125
        CHK_CORE(125u, ta125);
#endif
#if R41_MAX_CORES > 126
        CHK_CORE(126u, ta126);
#endif
#if R41_MAX_CORES > 127
        CHK_CORE(127u, ta127);
#endif
#undef CHK_CORE
#else
        for (u32 m = 0u; m < R41_MAX_CORES; m++) {
            u32 eq = (u32)(m < g_ncores) & (u32)(a40_val == g_c_A40[m].v);
            hit |= eq;
            if (eq) hit_m = m;
        }
#endif
        if (hit && n_a40 < R41_CAP_A40) {
            n_a40++;
            h=g; g=f; f=e; e=d+t1_40; d=c; c=b; b=a; a=a40_val;
            state8_t cv1;
            cv1.w[0] = a + SHA256_IV[0]; cv1.w[1] = b + SHA256_IV[1];
            cv1.w[2] = c + SHA256_IV[2]; cv1.w[3] = d + SHA256_IV[3];
            cv1.w[4] = e + SHA256_IV[4]; cv1.w[5] = f + SHA256_IV[5];
            cv1.w[6] = g + SHA256_IV[6]; cv1.w[7] = h + SHA256_IV[7];
            b0.w[15] = w15_base + cvi;
            if (confirm_candidate_r41(b0, cv1, hit_m)) return 1u;
        }
    }
#undef R41_ROUND_MX
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r41(void) {
    const u64 lim_hi = R41_G_WIN_HI, lim_lo = R41_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r41()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r41_routeb_v6_attack(void) {
    g_ncores    = 0u;
    g_r41_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r41();
}
```
