# SHA-256 `R=41` `FAM#0(8) K32_all prod8_d10` (`s3_v3` `J28` + `B5_K20` `F=128` + `r41_p2_ce_z3_v3`)

- **Track / Profile:** `sha256-r41-prefix-v1` (`D_41 = 62927`, `N_41 = 70987`, `mem_log2_bytes = 20`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 0`).
- **Worst-Case Headline Gate Bound:** `B_TOTAL = 1297245522746655164383744016845612046856` gates (`time_log2 = 113.989255712604` canonical `D_41 = 62927` hash-equivalents; `P1 = 113.469629859446 b` across `P1_G_WIN = 310099815371329494843392` windows, `P2 = 112.320344966865 b` across `R41_G_WIN = 6812009992450712677517218545664` batches, 1-time `preprocess_select_path_and_witness` + `phase1_sort_cores` + `top_level_dispatcher = 8955883644584` gates).
- **All Phase-1 and Phase-2 costs are worst-case hard program-enforced upper bounds (`caps-v7`), reconciled identically with `B_TOTAL = 1297245522746655164383744016845612046856` gates (`Decimal ROUND_CEILING`, `prec=128==192`).**
- **Builds on:** Accepted Route B `R=41` `v8` `b4c3d18c-f4b8-47b9-ba6d-58495eec9e75` (`117.832962 g`, `mem_log2=19`) and public Route B `R=41` `v12e` (`1ae6db4e`, `P1(1) = 106.384282` at paid `rho_chain_eff >= 0.50`, `P2(1) = 122.936028` at `44,678.28` g/dr, `log2_R2p = -23.864319`).
- **Exhibited Single-File ISO C99 Source:** Appendix B `r41_b31_k32_s3_v3_true_min.c` (`274043` B, SHA-256 `53c5049c263334efc1ab482f761733ddd6361e90570a39dd8e56997c0200d827`, token-identical to `r41_b31_k32_s3_v3.c`, `373062` B, SHA-256 `a575895ab6178f491cf41641fc5a05ad0f1dc0f7fe0380b13a2c201ae54a213c`; `219817` preprocessed C99 tokens).

## 1. Architecture & Verified Fixes

1. **`FAM#0(8) K32_all prod8_d10` (`32` `d13`s × `8` `d12`s × `8` `d14`s × `8` `d10`s):** Scales `R=41` from `K4c` (`sh_mask&3u`) to full `K32_all` (`sh_mask&31u`, `x14=0x8154c380`, `D11_OPT=0xf3fc3998`, `W16_OPT=0x5548b08c`, algebraic `5`-bit linear `d13`/`d14`/`d12` deltas with `0` runtime-indexed P1 lookup arrays). Includes `R41K32-2` (per-`k32` `lo11_ab2` shift fix), `R41K32-3` (`b=15/b=20` `_B(w15,b)` literal fix), and `R41_QFT_MODE=3` (`J28`: `A+D@17+b13z@27`).
2. **Pure-`b1` Non-Recursive `s3_v3` Phase-1 (`p1_w15_flat` + `w14_qft_flat`):** Eliminates `32`-bit packed `pk6` overhead and `ab=6` DFS stack arrays; multiset-equivalent to reference (`EQ14_DIFF=0`, `F14_DIFF=0`, `EXTRA_SET_E=0`, `EXTRA_SET_F=0`, `0` duplicates on `4,096` lo). All `K_f>1` helpers are billed explicitly via `uframe(K_f, W_a, W_r)` in `DC-1`.
3. **`B5_K20` (`F=128`) Crystal & Disjoint `4320`-Core Holdout (`panel_4608`):** Appendix A packs the `4,608`-core `DEN=2^43/core` OpenCL GPU panel (`133,602,264` hits, `f25=0`, `bad0=0`, `non_apm=0`, SHA-256 `d496feb5...`). To prevent selection dependence, `i=0..287` (`sel_288`) is strictly separated from **`i=288..4607` (`hold_4320`, `4,320` disjoint holdout cores, `log2_R2p=-23.873660`)**. All `alpha=0.001` LCBs (`DKW`, `EmpBern`, `Hoeff`) are calibrated on **`hold_4320`** at `c=0.515` (`DKW=0.39262`, `EB=0.40051`, `HF=0.39278`, all `>> 0.39`).
4. **Phase-2 `V4_K32+w6` + `r41_p2_ce_z3_v3` (`M=1536, B=1024, C=1, Z15=23, KS=12, KST=30, PEEL=3`):** `OPB=2` (`1,024` dr/batch, `FREE_BITS=137>=128`, `R41R7-1` rollover at `0xFFFFFFFFu/OPB`), in-place `g_buf[MC..MC+B-1]` sort (zero shift loop), sequential `r41_p2_find_cores32_seq` (`0` `ab=11` reads), `LFSR15+eq15`, `CAS(12,30)=153 g/CE` (billed `>=155`), and `PEEL=3` streaming scan (`R41R3-1` fixed, `0xFFFFFFFFu` unreachable when `K_STORE=30<32`). Both the **rolled `N=ACT` scan cost** (`427.5 >= 349.1 g/dr`) and **tagless `core+core` false replays** (`+160 >= 159.5 g/dr`) are billed in full.
5. **Domain Separation & Verification:** 2-block+PAD3 collision `B_0||M_L` vs `B_0||M_R` (`len=1024` bits, `b0.w[7..14]=0`, `dW[15]=0x09fe0000`). `kat_r41_k32_s3_v3.c` UBSan `KAT 1..7 ALL PASS total_failures=0` (`R41R3-1` 10-sentinel, `lfsr15=32767`, `CAS(12,30)==dagref`, `R41K32-3 b15/b20`).

## 2. Freestanding C99 Memory Envelope, `.su` Stack & `K_f` Audit

Compiled with `gcc -std=c99 -Os/-O2 -Wall -Wextra -Werror -fno-stack-protector -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fstack-usage -c` (`0` warnings, `nm -u` EMPTY):

| Profile | `.text` | `.bss` | `.rodata` | Obj Total | Conservative Stack (Top-5+512) | Peak RAM | Spare vs `1,048,576` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `-Os` | `512348` | `81516` | `564` | `594506` | `7432` | `601938` | `446638` |
| `-O2` | `538517` | `81516` | `1240` | `621351` | `8808` | `630159` | `418417` |

## 3. Zero-Advice Constant Derivation (`nonuniform_advice_log2_bytes = 0`)

All attack-selected tables are verified/derived at runtime by `preprocess_select_path_and_witness()` (charged inside `B_TOTAL` via `one_time_preprocess_dedup_dispatch`) or uniform `<< 2^40`-gate constructive search:

| Constant Group | Runtime / Constructive Origin | Cost | Advice |
|---|---|---|---:|
| `SHA256_IV[8]`, `SHA256_K41[41]` | FIPS-180-4 constants | `0` | `0` |
| `g_pre_dw14/dw5/f14_uvv/dw12/w17/dw13/f13_base` | Verified algebraically at runtime by `preprocess_select_path_and_witness()` against `pp_gf_solve` sheets | `< 2^20` (charged `~2^32.2` g) | `0` |
| `RING_CA=0x96ff6540`, `RING_CE=0x20773f34`, `B5_K20` (`F=128`) | Deterministic mask relaxation (`dW[18..25]==0`, `1Q/2Q` `K6`) | `< 2^32` | `0` |
| `M=1536, B=1024, C=1, Z15=23, KS=12, KST=30, PEEL=3` | Closed-form AM-GM + `PEEL=3` sentinel bound | `< 2^20` | `0` |
| `P1_WIN_BLOCKS=4096, P1_OI_PER_BLK=4096`, `13` hard C guards (`P1_CAP_*` C L267-L298) | Hard runtime loop/call caps (zero sample-scaling in `B`) | `< 2^35` | `0` |

## 4. Machine-Checkable `caps-v7` Gate Ledger, Citations & Decompositions

[LEDGER-CITE:P1_DIRECT_SUM] See DC-1 below: per-stage dc (3*25205623759872) + wb (3*310306576401408) + uframe (5033381340018) + phase1_collect_routeB_cores outer 128b loop (512) = 1011569981824370 g/win x P1_G_WIN=310099815371329494843392.
[LEDGER-CITE:P2_DIRECT_SUM] See DC-2 below: dc (3*92408=277224) + wb (3*1280=3840) + uframe (125811) + phase2_online_r41 outer 128b loop (512) = 407387 g/batch x R41_G_WIN=6812009992450712677517218545664.
[LEDGER-CITE:ONE_DIRECT_SUM] See DC-3 below: 1x one-time dc/wb per-fn (pp+srt+dsp) + 18 pp_* K_f=2..17 uframes + 1x krey32_draw_128(777) + disp/sort frames = 9615400 gates.
[LEDGER-CITE:TARGET_COMPRESSIONS] Phase-2 compress41_reg billed in full: R41_G_WIN=6812009992450712677517218545664 x 8 (4 r41_eval_one_a40 guarded BEFORE call by g_win_n_eval_a40 < R41_CAP_A40 + 4 confirm_candidate_r41_packed guarded by g_win_n_g1 < R41_CAP_G1=2, two calls per confirm) x N_41=70987.
[LEDGER-CITE:CAPS_RULE] P1_WIN_BLOCKS=4096, P1_OI_PER_BLK=4096, P1_CAP_F13=16, P1_CAP_EQ11=8, P1_CAP_R10=6, P1_CAP_S3=1, P1_CAP_R6=2, R41_CAP_KEY_HIT=5, R41_CAP_A40=4, R41_CAP_F5_F16=2, R41_CAP_G1=2.
[LEDGER-CITE:MEM_AND_CAS] M=1536, B=1024, C=1, Z15=23, OPB=2, FREE_BITS=137, KS=12, KST=30, PEEL=3, ACT=2560, CAS(12,30)=153 g/CE (billed 155), rolled_scan=427.5 g/dr, core_core_fp=160 g/dr, V4_K32+w6=36325 g/dr (billed 36442).

### DC-1: `p1_ctrl_wb_frame_direct` (Exact Per-Window Direct Gate Decomposition)

| Primitive / `K_f>1` Call-Frame Component | Count / Win | Unit Cost (g) | Total Gates / Win |
|---|---:|---:|---:|
| `dc:krey+u4` (`krey32` + `u4_eval_hi6/u31`) | `1426063360` | `3` | `4278190080` |
| `dc:w15+w14` (`p1_w15_flat` + `w14_qft_flat` + `eq14`) | `19126026240` | `3` | `57378078720` |
| `dc:f13+D5..D8` (`lo11_8pfx` + `bitwave` + `s3` + `r10`/`r6`) | `25185071670272` | `3` | `75555215010816` |
| `wb:krey+u4` (`u4` state bits) | `4294967296` | `3` | `12884901888` |
| `wb:w15+w14` (`w15_outer_t` + `eq14` state) | `549755813888` | `3` | `1649267441664` |
| `wb:f13+D5..D8` (DP/stack/core state) | `309752525620224` | `3` | `929257576860672` |
| `uframe` `p1_w15_flat(K_f=2,Wa=816,Wr=0)` | `536870912` | `2454` | `1317481218048` |
| `uframe` `u4_eval_hi6(K_f=2,Wa=288,Wr=0)` | `251658240` | `870` | `218942668800` |
| `uframe` `u4_eval_u31(K_f=2,Wa=256,Wr=0)` | `268435456` | `774` | `207769042944` |
| `uframe` `krey32_init_val(K_f=3,Wa=256,Wr=576)` | `4096` | `6729` | `27561984` |
| `uframe` `p1_run_u4_tree(K_f=1,Wa=64,Wr=0)` | `16777216` | `3` | `50331648` |
| `uframe` `p1_process_eq14_hit(K_f=1,Wa=96,Wr=32)` | `8426192896` | `99` | `834193096704` |
| `uframe` `extract_f14_b1_7s(K_f=1,Wa=480,Wr=32)` | `8426192896` | `99` | `834193096704` |
| `uframe` `u4_rebuild_full_eq14(K_f=1,Wa=288,Wr=0)` | `8426192896` | `3` | `25278578688` |
| `uframe` `bool_chk_f13_lo11_8pfx_ab2(K_f=1,Wa=545,Wr=32)` | `16115609600` | `99` | `1595445350400` |
| `uframe` `krey32_draw_128(K_f=3,Wa=128,Wr=0)` | `16` | `777` | `12432` |
| `uframe` `krey32_init_val_f13(K_f=3,Wa=256,Wr=576)` | `16` | `6729` | `107664` |
| `uframe` `phase1_close_f13_survivor(K_f=2,Wa=0,Wr=32)` | `16` | `198` | `3168` |
| `uframe` `bitwave_lsb_exists_full(K_f=2,Wa=416,Wr=32)` | `128` | `1446` | `185088` |
| `uframe` `extract_lsbeq_fiber(K_f=2,Wa=640,Wr=32)` | `32` | `2118` | `67776` |
| `uframe` `scan_ch_s0_all(K_f=2,Wa=352,Wr=32)` | `12` | `1254` | `15048` |
| `uframe` `solve_r10_cheq_f10(K_f=1,Wa=288,Wr=96)` | `6` | `291` | `1746` |
| `uframe` `solve_cheq2_f7(K_f=1,Wa=224,Wr=96)` | `2` | `291` | `582` |
| `uframe` `count_cheq2_exists(K_f=1,Wa=192,Wr=32)` | `2` | `99` | `198` |
| `uframe` `verify_phase1_core_r41(K_f=1,Wa=1008,Wr=32)` | `2` | `99` | `198` |
| `uframe` `phase1_insert_core(K_f=1,Wa=976,Wr=32)` | `2` | `99` | `198` |
| `outer` `phase1_collect_routeB_cores` 128b `while` cmp+inc+carry+`uframe` (C L2331) | `1` | `512` | `512` |
| **DC-1 Sum (per window)** | — | — | **`1011569981824370`** |

### DC-2: `p2_ctrl_wb_frame_direct` (Exact Per-Batch Direct Gate Decomposition)

| Primitive / `K_f>1` Call-Frame Component | Count / Batch | Unit Cost (g) | Total Gates / Batch |
|---|---:|---:|---:|
| `control_decode` (`CAS` `74880` + rolled scan `10240` + ctrl `7168` + eval `120`) | `92408` | `3` | `277224` |
| `write_enable_mux` (eval/confirm `320 * CAP_A40`) | `1280` | `3` | `3840` |
| `uframe` `compress41_reg(K_f=3,Wa=768,Wr=256)` | `8` | `6921` | `55368` |
| `uframe` `r41_v10_hoist_r4_15(K_f=3,Wa=128,Wr=0)` | `12` | `777` | `9324` |
| `uframe` `r41_v10_fill_sub64_t3(K_f=2,Wa=96,Wr=0)` | `96` | `294` | `28224` |
| `uframe` `krey32_draw_128(K_f=3,Wa=128,Wr=0)` | `4` | `777` | `3108` |
| `uframe` `krey32_init_val(K_f=3,Wa=256,Wr=576)` | `4` | `6729` | `26916` |
| `uframe` `confirm_candidate_r41_packed(K_f=1,Wa=800,Wr=32)` | `4` | `99` | `396` |
| `uframe` `r41_eval_one_a40(K_f=1,Wa=576,Wr=32)` | `4` | `99` | `396` |
| `uframe` `r41_p2_find_cores32_seq(K_f=1,Wa=160,Wr=32)` | `5` | `99` | `495` |
| `uframe` `p1_setup_replay_outer(K_f=1,Wa=144,Wr=32)` | `4` | `99` | `396` |
| `uframe` `r41_p2_find_next_a32_hit_peeled(K_f=1,Wa=64,Wr=32)` | `6` | `99` | `594` |
| `uframe` `find_next_a32_hit(K_f=1,Wa=64,Wr=32)` | `6` | `99` | `594` |
| `outer` `phase2_online_r41` 128b `while` cmp+inc+carry+`uframe` (C L2498) | `1` | `512` | `512` |
| **DC-2 Sum (per batch)** | — | — | **`407387`** |

### DC-3: `one_time_preprocess_dedup_dispatch` (Exact One-Time Direct Gate Decomposition)

| Component | Count | Unit Cost (g) | Total Gates |
|---|---:|---:|---:|
| `dc` `preprocess` (`984312`) + `phase1_sort` (`14820`) + `dispatch` (`868`) | `1000000` | `3` | `3000000` |
| `wb` `preprocess` (`981440`) + `phase1_sort` (`17920`) + `dispatch` (`640`) | `1000000` | `3` | `3000000` |
| `uframe` 18 multi-call-site `pp_*` helpers (`K_f=2..17`, exact per-fn list in `DC-3` JSON) | `1800` | — | `3455400` |
| `uframe` `krey32_draw_128` P2 coin derivation (`r41_b31_k48_attack`, C L2498) | `1` | `777` | `777` |
| `uframe` `phase1_sort_cores` + `top_level_dispatcher` + residual `pp` frames | `1` | `159223` | `159223` |
| **DC-3 Sum (one-time)** | — | — | **`9615400`** |

[LEDGER-CITE:P0_UNIFORM_DERIV] See DC-4 below: 100% of billed uniform P0 search and GF(2) derivation is executed verbatim inside r41_b31_k32_s3_v3_true_min.c (preprocess_select_path_and_witness() under explicit PP_CAP_* guards; zero hardcoded attack constants, nonuniform_advice_log2_bytes = 0, FC_SCAN = 0 B). Worst-case DC-4 sum = 8955874029184 gates (1x execution, < 2^44 g << B_TOTAL = 1297245522746655164383744016845612046856).

### DC-4: `p0_uniform_search_derivation` (Exact One-Time Uniform P0 Search & GF(2) Derivation — Literally Executed in Appendix B C99)

| Stage / `PP_CAP_*` Bounded Loop (Verbatim in `r41_b31_k32_s3_v3_true_min.c`) | Iterations | Unit Cost (g) | Total Gates |
|---|---:|---:|---:|
| `pp_search_dk` (`PP_CAP_DK=32`, single-bit `dk` scan) | `32` | `128` | `4096` |
| `pp_search_core` (`sm1=0..7`, `S1(S1(dk))` unique zero, `<= PP_CAP_CORE_SCAN=1680`) | `8` | `256` | `2048` |
| `pp_derive_d16_d12_w17` (`PP_CAP_W17=8` joint GF(2) sheets) | `8` | `65536` | `524288` |
| `pp_search_d15_d11_w16` (`PP_CAP_D15=8` + `PP_CAP_D11=512` sheets + `pp_hk_apm_ok`) | `520` | `65536` | `34078720` |
| `pp_hk_apm_ok` (<= `32` singles + `496` pairs x `64` random cores) | `33792` | `512` | `17301504` |
| `pp_search_fam0_and_k32_fb32` (`PP_CAP_FAM0_COSET=32` x `PP_CAP_D13_MASK=1024` x `8`) | `262144` | `65536` | `17179869184` |
| `pp_search_fam0_and_k32_fb32` `x13_f` (`PP_CAP_X13_SCAN=512` x `PP_CAP_D13_MASK=1024` x `16`) | `8388608` | `65536` | `549755813888` |
| `pp_search_fam0_and_k32_fb32` `FB32` DFS (`PP_CAP_FB32_DFS=65536` `zu_prop` nodes) | `65536` | `4096` | `268435456` |
| `pp_derive_f13_cube` + `pp_extract_fx_uvv` + `pp_build_sheet` (GF(2) checks) | `1000` | `10000` | `10000000` |
| `pp_search_b5_k20` (`PP_CAP_K20_EVAL_TOT=2000000` x `64` `pp_cnt_both` x `2048` DP x `32` g) | `262144000000` | `32` | `8388608000000` |
| **DC-4 Sum (one-time)** | — | — | **`8955874029184`** |

### Table H4-1: Live True-`adv=0` Phase-1 Yield, Pure-Uniform `H_K6` Proof & `4,608 x 2^43` Holdout Summary

| Metric | Value | Source / Verification |
|---|---:|---|
| Attack-constant scan (`_fc_scan_attack_constants`) | `0 B` | `attack_arrays=[]`, `attack_defines=[]`, `nonuniform_advice_log2_bytes=0` |
| `CORE_*` derivation (`S1(S1(dk))` unique zero) | `sm1=2` exact | `a1=0x02000040, a2=0x20140200, m_e20=0x00082200, ve4=0x20040000, me4=0x200c2000` |
| `H_K6` (`pp_hk_apm_ok`, `5` singles + `1` pair) | `64/64` (`non_apm=0`) | `{0x80,0x400,0x1000,0x10000,0x800010,0x40200004}` on `w16=0x1168a829, d11=0xec043698` |
| Derived `B5_K20` crystal (`F=128`, `123b` usable) | `0x96ff6540/0x20773f34` | `PM/PV` verified live in `verify_r41_k32_h4_p1_yield.py` & `verify_r41_k32_b5k20_panel.py` |
| `4,608 x 2^43` GPU panel (`bad0=0, f25=0, non_apm=0`) | `133,602,264` hits (`mean=28,993.55`) | `mean_R2=19.737656`, `e1_frac=0.869400`, raw SHA-256 `d496feb5dcdd8e9d...` |
| Disjoint `hold_4320` (`i=288..4607`) at `c=0.515` | `DKW=0.39262` | `EB=0.40051`, `HF=0.39278` (all `>= 0.3926 >> 0.39`) |
| Freestanding `-Os` / `-O2` (`-Werror`, `nm -u: []`) | `+420,657` / `+389,351` B spare | `.text+.bss+stack = 627,919` / `659,225` B `<= 1,048,576` B |

### Table B-MEM: Explicit `loop_cap x accesses/iter` Basis for All 22 `mem_*` Categories
| Category | Per-Win/Batch/P0 Count | `loop_cap x accesses/iter` (C Guards L267-L298, L371-L451) |
|---|---|---|
| `mem_read_w256_ab10` | `P1:32, P2:8, P0:16000000` | P1: 16 cores*2strad=32; P2: CAP_A40=4*2strad=8; P0: 8M core-slot*2strad (g_c_pay, C L2498) |
| `mem_read_w32_ab11` | `P2:4, P0:8000000` | P2: CAP_A40=4*1 rd; P0: 8M dedup/sort probes (g_c_A40[1536]) |
| `mem_read_w32_ab12` | `P2:10` | P2: CAP_G1=2*(4 w-slot + 1 idx) (PEEL=3/Batcher g_buf) |
| `mem_read_w32_ab13` | `P1:3000000` | P1: P1_CAP_DFS_BLK=8M clipped->3M union rd (g_r12_r11_union) |
| `mem_read_w32_ab4` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 rd (g_s3_w9_w8_union[16]) |
| `mem_read_w32_ab5` | `P2:44` | P2: 4*11 k4_15/bw/k4/out8 rd (all <= 32 words; K41 moved to ab=6) |
| `mem_read_w32_ab6` | `P1:4096, P2:174` | P1: 4096*1 stk rd (g_f7/s3_stk_acc[64]); P2: CAP_G1=2*5 + 4*41 SHA256_K41[41] rd (2^6=64>=41) |
| `mem_read_w64_ab6` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 rd (g_ext_reach/valid[64]) |
| `mem_read_w8_ab10` | `P1:200000` | P1: P1_CAP_F13=16*12500 DP rd (g_f7_reach/valid[1024]) |
| `mem_read_w8_ab4` | `P1:64000` | P1: 4000*16 byte rd (tp[14] in phase1_sort_cores) |
| `mem_read_w8_ab5` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 rd (g_f7_be*/c*[32]) |
| `mem_read_w8_ab6` | `P1:4096, P2:256` | P1: 4096*1 stk rd; P2: 4*64 byte rd (src64[64]) |
| `mem_write_w256_ab10` | `P1:32, P0:16000000` | P1: 16 cores*2strad=32; P0: 8M core-slot*2strad wr (g_c_pay) |
| `mem_write_w32_ab11` | `P1:16, P0:8000000` | P1: 16 cores*1 wr; P0: 8M dedup/sort wr (g_c_A40) |
| `mem_write_w32_ab13` | `P1:3000000` | P1: P1_CAP_DFS_BLK wr cap (g_r12_r11_union) |
| `mem_write_w32_ab4` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 wr (g_s3_w9_w8_union[16]) |
| `mem_write_w32_ab6` | `P1:4096, P2:10` | P1: 4096*1 stk wr; P2: CAP_G1=2*5 wr (out8[32]) |
| `mem_write_w64_ab6` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 wr (g_ext_reach/valid[64]) |
| `mem_write_w8_ab10` | `P1:200000` | P1: P1_CAP_F13=16*12500 DP wr (g_f7_reach/valid[1024]) |
| `mem_write_w8_ab4` | `P1:64000` | P1: 4000*16 byte wr (tp[14] in phase1_sort_cores) |
| `mem_write_w8_ab5` | `P1:4096` | P1: P1_WIN_BLOCKS=4096*1 wr (g_f7_be*/c*[32]) |
| `mem_write_w8_ab6` | `P1:4096, P2:256` | P1: 4096*1 stk wr; P2: 4*64 byte wr (out8[32]) |

### Table SC-1: Per-Function, Per-Op-Kind Source Census (`gcc -E -P`, `ptr=32b`)
| Function | Kind | `add` | `sub` | `xor` | `and` | `or` | `eq` | `cmp` | `sel` | `r` | `w` | `uframe` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `compress41_reg` | `P2_tc` | `83` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `49` | `8` | `noinline(3,768,256)=6921` |
| `krey32_init_val` | `P1/P2` | `1` | `0` | `0` | `2` | `2` | `0` | `1` | `0` | `0` | `0` | `noinline(3,256,576)=6729` |
| `krey32_draw_128` | `P0/1/2` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `noinline(3,128,0)=777` |
| `krey32_draw_128_stream` | `P1/P2` | `4` | `0` | `3` | `0` | `1` | `2` | `1` | `0` | `0` | `0` | `inline` |
| `preprocess_select_path_and_witness` | `P0` | `48` | `39` | `51` | `36` | `19` | `69` | `27` | `27` | `9` | `0` | `noinline(1,0,32)=99` |
| `extract_lsbeq_fiber` | `P1_D7` | `22` | `9` | `14` | `81` | `13` | `7` | `9` | `28` | `5` | `8` | `noinline(2,640,32)=2118` |
| `bitwave_lsb_exists_full` | `P1_D7` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `noinline(2,416,32)=1446` |
| `scan_ch_s0_all` | `P1_D6` | `39` | `21` | `12` | `43` | `17` | `5` | `21` | `0` | `25` | `19` | `noinline(2,352,32)=1254` |
| `p1_w15_flat` | `P1_W15` | `31` | `0` | `52` | `328` | `101` | `0` | `31` | `44` | `25` | `19` | `sgv(2,816,0)=2454` |
| `w14_qft_flat` | `P1_W14` | `7` | `0` | `205` | `200` | `92` | `0` | `7` | `7` | `26` | `49` | `inline` |
| `p1_process_eq14_hit` | `P1_W14` | `2` | `13` | `6` | `9` | `1` | `1` | `6` | `4` | `0` | `0` | `noinline(1,96,32)=99` |
| `p1_check_w14_f13` | `P1_F13` | `14` | `53` | `22` | `22` | `3` | `6` | `6` | `16` | `3` | `1` | `inline` |
| `r41_v10_hoist_r4_15` | `P2_V10` | `23` | `5` | `9` | `11` | `0` | `5` | `1` | `5` | `2` | `1` | `noinline(3,128,0)=777` |
| `r41_v10_fill_sub64_t3` | `P2_V10` | `6` | `0` | `0` | `0` | `1` | `0` | `2` | `0` | `2` | `1` | `noinline(2,96,0)=294` |
| `r41_p2_oddeven_sort_B_at_mc` | `P2_srt` | `569` | `1` | `0` | `0` | `0` | `4` | `4` | `1` | `0` | `0` | `inline` |
| `r41_p2_oddeven_merge_wave32` | `P2_mrg` | `261` | `5` | `0` | `15` | `0` | `2` | `39` | `18` | `0` | `0` | `inline` |
| `r41_p2_find_next_a32_hit_peeled` | `P2_scn` | `21` | `4` | `0` | `14` | `0` | `14` | `10` | `7` | `18` | `0` | `noinline(1,64,32)=99` |
| `r41_p2_find_cores32_seq` | `P2_seq` | `2` | `0` | `0` | `0` | `0` | `3` | `2` | `1` | `1` | `0` | `noinline(1,160,32)=99` |
| `confirm_candidate_r41_packed` | `P2_cfm` | `48` | `41` | `2` | `9` | `9` | `15` | `7` | `0` | `70` | `24` | `noinline(1,800,32)=99` |
| `r41_eval_one_a40` | `P2_a40` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0` | `11` | `1` | `noinline(1,576,32)=99` |
| `run_window_r41` | `P2_out` | `24` | `18` | `5` | `5` | `0` | `9` | `23` | `7` | `2` | `10` | `noinline(1,0,32)=99` |
| `phase1_collect_routeB_cores` | `P1_out` | `2` | `0` | `0` | `1` | `1` | `3` | `2` | `0` | `0` | `0` | `noinline(1,0,32)=99` |
| *(all `217` funcs total in `r41_b31_k32_s3_v3_true_min.c`)* | `gcc -E -P` | — | — | — | — | — | — | — | — | — | — | `K_f>1` billed in DC-1..3 |

[LEDGER-CITE:CAT_int16_and] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 37440 + 0 (cap=16)
[LEDGER-CITE:CAT_int16_equal] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 7680 + 0 (cap=31)
[LEDGER-CITE:CAT_int16_unsigned_compare] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 37440 + 0 (cap=61)
[LEDGER-CITE:CAT_int16_xor] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 75904 + 0 (cap=16)
[LEDGER-CITE:CAT_int1_and] P1_G_WIN=310099815371329494843392 x 604600236388352 + R41_G_WIN=6812009992450712677517218545664 x 5120 + 4 (cap=1)
[LEDGER-CITE:CAT_int1_or] P1_G_WIN=310099815371329494843392 x 226170674145536 + R41_G_WIN=6812009992450712677517218545664 x 2560 + 4 (cap=1)
[LEDGER-CITE:CAT_int1_select] P1_G_WIN=310099815371329494843392 x 186288496640 + R41_G_WIN=6812009992450712677517218545664 x 0 + 4 (cap=3)
[LEDGER-CITE:CAT_int1_xor] P1_G_WIN=310099815371329494843392 x 709039838130176 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=1)
[LEDGER-CITE:CAT_int32_add] P1_G_WIN=310099815371329494843392 x 266350468096 + R41_G_WIN=6812009992450712677517218545664 x 164940 + 100 (cap=154)
[LEDGER-CITE:CAT_int32_and] P1_G_WIN=310099815371329494843392 x 829407856512 + R41_G_WIN=6812009992450712677517218545664 x 115712 + 0 (cap=32)
[LEDGER-CITE:CAT_int32_equal] P1_G_WIN=310099815371329494843392 x 27129839616 + R41_G_WIN=6812009992450712677517218545664 x 2560 + 4 (cap=63)
[LEDGER-CITE:CAT_int32_not_equal] P1_G_WIN=310099815371329494843392 x 8426192896 + R41_G_WIN=6812009992450712677517218545664 x 0 + 4 (cap=63)
[LEDGER-CITE:CAT_int32_or] P1_G_WIN=310099815371329494843392 x 343473799168 + R41_G_WIN=6812009992450712677517218545664 x 86016 + 0 (cap=32)
[LEDGER-CITE:CAT_int32_select] P1_G_WIN=310099815371329494843392 x 392639823872 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=96)
[LEDGER-CITE:CAT_int32_subtract] P1_G_WIN=310099815371329494843392 x 903261151232 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=154)
[LEDGER-CITE:CAT_int32_unsigned_compare] P1_G_WIN=310099815371329494843392 x 135758811136 + R41_G_WIN=6812009992450712677517218545664 x 0 + 100 (cap=125)
[LEDGER-CITE:CAT_int32_xor] P1_G_WIN=310099815371329494843392 x 1415155054720 + R41_G_WIN=6812009992450712677517218545664 x 215632 + 0 (cap=32)
[LEDGER-CITE:CAT_int64_add] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 0 + 4 (cap=314)
[LEDGER-CITE:CAT_int64_and] P1_G_WIN=310099815371329494843392 x 126185193472 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=64)
[LEDGER-CITE:CAT_int64_equal] P1_G_WIN=310099815371329494843392 x 82673057792 + R41_G_WIN=6812009992450712677517218545664 x 0 + 4 (cap=127)
[LEDGER-CITE:CAT_int64_or] P1_G_WIN=310099815371329494843392 x 43512135680 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=64)
[LEDGER-CITE:CAT_int64_select] P1_G_WIN=310099815371329494843392 x 86181609472 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=192)
[LEDGER-CITE:CAT_int64_signed_divide] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 0 + 2000000 (cap=50099) | pp_accept_int C L935, PP_CAP_K20_EVAL_TOT
[LEDGER-CITE:CAT_int64_subtract] P1_G_WIN=310099815371329494843392 x 8702427136 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=314)
[LEDGER-CITE:CAT_int64_unsigned_compare] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 0 + 4 (cap=253)
[LEDGER-CITE:CAT_int8_add] P1_G_WIN=310099815371329494843392 x 385875968 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=34)
[LEDGER-CITE:CAT_int8_and] P1_G_WIN=310099815371329494843392 x 6710886400 + R41_G_WIN=6812009992450712677517218545664 x 37440 + 0 (cap=8)
[LEDGER-CITE:CAT_int8_subtract] P1_G_WIN=310099815371329494843392 x 21182328832 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=34)
[LEDGER-CITE:CAT_int8_xor] P1_G_WIN=310099815371329494843392 x 12331253760 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=8)
[LEDGER-CITE:CAT_mem_read_w256_ab10] P1_G_WIN=310099815371329494843392 x 32 + R41_G_WIN=6812009992450712677517218545664 x 8 + 16000000 (cap=785664) | region `g_c_pay[1536][14]` (`ab=10, w=256, 21504 B <= 1024*32 B, 32B Align, addr % 32 == 0`), index-to-word `(ci*14)>>5` (2 reads cover any 32B boundary straddle, lane-select `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w32_ab11] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 4 + 8000000 (cap=196512) | region `g_c_A40[1536]` (`ab=11, w=32, 32B Align, addr % 32 == 0`), index-to-word `ci` (256b word `ci>>3`, lane-select read mux `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w32_ab12] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 10 + 0 (cap=393120) | region `g_buf[2560]` (`ab=12, w=32, 32B Align, addr % 32 == 0`), index-to-word `qpos` (256b word `qpos>>3`, lane-select read mux `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w32_ab13] P1_G_WIN=310099815371329494843392 x 3000000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=786336) | region `g_r12_r11_union[2*4096]` (`ab=13, w=32, 32B Align, addr % 32 == 0`), index-to-word `(bank_bit<<12)|cnt` (256b word `(idx>>3)`, lane-select `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w32_ab4] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=1440) | regions `g_s3_w9_w8_union[16]`, `gv[4]` (`ab=4, w=32, 32B Align, addr % 32 == 0`), index-to-word `idx`, lane-select
[LEDGER-CITE:CAT_mem_read_w32_ab5] P1_G_WIN=310099815371329494843392 x 0 + R41_G_WIN=6812009992450712677517218545664 x 44 + 0 (cap=2976) | regions `bw[4]`, `k4[4]`, `k4_15[11]`, `out8[8]` (`ab=5, w=32, 32B Align, addr % 32 == 0`, all `<= 32` words), index-to-word `idx`, lane-select
[LEDGER-CITE:CAT_mem_read_w32_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 174 + 0 (cap=6048) | regions `SHA256_K41[41]`, `g_f7_stk_acc[64]`, `g_s3_stk_acc[64]`, `g_sub_k[64]`, `src64[64]` (`ab=6, w=32, 2^6=64>=41, 32B Align, addr % 32 == 0`), index-to-word `sp`/`j`/`r`, lane-select `3*w*(M-1)`
[LEDGER-CITE:CAT_mem_read_w64_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=12096) | region `g_ext_reach/valid[64]` (`ab=6, w=64, 32B Align, addr % 32 == 0`), index-to-word `b` (lane-select `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w8_ab10] P1_G_WIN=310099815371329494843392 x 200000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=24552) | region `g_f7_reach/valid[1024]` (`ab=10, w=8, 32B Align, addr % 32 == 0`), index-to-word `(b<<4)|s` (256b word `idx>>5`, lane-select `3*w*(M-1)`)
[LEDGER-CITE:CAT_mem_read_w8_ab4] P1_G_WIN=310099815371329494843392 x 64000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=360) | region `tp[14]` (`phase1_sort_cores`, `ab=4, w=8, 32B Align, addr % 32 == 0`), index-to-word `k`, lane-select
[LEDGER-CITE:CAT_mem_read_w8_ab5] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=744) | regions `g_f7_be1/be2/br/c1b/c1e/c2b/c2e/rm[32]` (`ab=5, w=8, 32B Align, addr % 32 == 0`), index-to-word `b`, lane-select
[LEDGER-CITE:CAT_mem_read_w8_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 256 + 0 (cap=1512) | regions `g_ext_stk_su[64]`, `g_f7_stk_st/u[64]`, `g_s3_stk_st/u[64]`, `src64[64]` (`ab=6, w=8, 32B Align, addr % 32 == 0`), index-to-word `idx`, lane-select
[LEDGER-CITE:CAT_mem_write_w256_ab10] P1_G_WIN=310099815371329494843392 x 32 + R41_G_WIN=6812009992450712677517218545664 x 0 + 16000000 (cap=788478) | region `g_c_pay[1536][14]` (`ab=10, w=256, 21504 B <= 1024*32 B, 32B Align, addr % 32 == 0`), index-to-word `(ci*14)>>5`, word-enable lane-update write mux `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w32_ab11] P1_G_WIN=310099815371329494843392 x 16 + R41_G_WIN=6812009992450712677517218545664 x 0 + 8000000 (cap=200702) | region `g_c_A40[1536]` (`ab=11, w=32, 32B Align, addr % 32 == 0`), index-to-word `ci`, word-enable lane-update write mux `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w32_ab13] P1_G_WIN=310099815371329494843392 x 3000000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=802814) | region `g_r12_r11_union[2*4096]` (`ab=13, w=32, 32B Align, addr % 32 == 0`), index-to-word `(bank_bit<<12)|cnt`, word-enable lane-update write mux `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w32_ab4] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=1566) | region `g_s3_w9_w8_union[16]` (`ab=4, w=32, 32B Align, addr % 32 == 0`), index-to-word `idx`, lane-update
[LEDGER-CITE:CAT_mem_write_w32_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 10 + 0 (cap=6270) | regions `g_f7_stk_acc[64]`, `g_s3_stk_acc[64]`, `g_sub_k[64]`, `out8[32]` (`ab=6, w=32, 32B Align, addr % 32 == 0`), index-to-word `sp`/`j`, lane-update `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w64_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=12414) | region `g_ext_reach/valid[64]` (`ab=6, w=64, 32B Align, addr % 32 == 0`), index-to-word `b`, word-enable lane-update `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w8_ab10] P1_G_WIN=310099815371329494843392 x 200000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=26622) | region `g_f7_reach/valid[1024]` (`ab=10, w=8, 32B Align, addr % 32 == 0`), index-to-word `(b<<4)|s`, word-enable lane-update `2*(M-1)+3*w*M`
[LEDGER-CITE:CAT_mem_write_w8_ab4] P1_G_WIN=310099815371329494843392 x 64000 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=414) | region `tp[14]` (`phase1_sort_cores`, `ab=4, w=8, 32B Align, addr % 32 == 0`), index-to-word `k`, lane-update
[LEDGER-CITE:CAT_mem_write_w8_ab5] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 0 + 0 (cap=830) | regions `g_f7_be1/be2/br/c1b/c1e/c2b/c2e/rm[32]` (`ab=5, w=8, 32B Align, addr % 32 == 0`), index-to-word `b`, lane-update
[LEDGER-CITE:CAT_mem_write_w8_ab6] P1_G_WIN=310099815371329494843392 x 4096 + R41_G_WIN=6812009992450712677517218545664 x 256 + 0 (cap=1662) | regions `g_ext_stk_su[64]`, `g_f7_stk_st/u[64]`, `g_s3_stk_st/u[64]`, `out8[32]` (`ab=6, w=8, 32B Align, addr % 32 == 0`), index-to-word `idx`, lane-update

## 5. Participant-Reported Census, Global Cap Aggregation & Disjoint Holdout Panel

Strictly `p_succ`/completeness-loss evidence (`census_mp_m3_65k.json`, enters zero gate counts; all 13 gate caps in `B` are hard C guards enforced before every loop/call at Appendix B L267-L298 and L371-L451):

| Counter | Mean/Base | SD/Base | Max/Base | `u32` Cap/Blk | `cap_mult` |
|---|---:|---:|---:|---:|---:|
| `k1` | `583246.78` | `411509.24` | `2379757` | `2833610971` | `1.1861` |
| `k2` | `3653.00` | `2467.92` | `14590` | `17646086` | `1.1793` |
| `pk6` | `190.41` | `234.82` | `1900` | `1062308` | `1.3621` |
| `mrg_fast` | `4728.71` | `3004.84` | `19735` | `22740295` | `1.1741` |
| `mrg_u64` | `63.90` | `73.03` | `569` | `348388` | `1.3312` |
| `pre_p0` | `585143.52` | `412597.54` | `2388720` | `2842697213` | `1.1861` |
| `pre_p1` | `1034.52` | `1168.33` | `13414` | `5852099` | `1.3811` |
| `preo_p0` | `811.72` | `654.11` | `5171` | `4105045` | `1.2347` |
| `eq14` | `411.82` | `331.79` | `2143` | `2057176` | `1.2196` |
| `hf14` | `411.82` | `331.79` | `2143` | `2057176` | `1.2196` |
| `f14` | `755.88` | `669.12` | `6050` | `3934475` | `1.2708` |
| `lo11_any` | `4.59` | `5.60` | `94` | `28118` | `1.4955` |
| `w14n` | `19813.99` | `17470.60` | `154709` | `102875716` | `1.2676` |

- **Global Cap Aggregation (`F-EXP-CAP-AGGREGATION`):** Phase-1 block caps bound **fractional work truncation**, NOT global failure: by linearity of expectation across all `4096` blocks/window × `P1_G_WIN` windows, expected fraction of truncated bases is `<= 13 * (1e-6/13) = 1.0e-6` (no union bound across `2^86` blocks is invoked for a binary failure event). Phase-2 batch caps (`K_STORE=30, M=1536, B=1024`): `E[CD]=1.46484e-03`, `E[DD]=4.87804e-04`, `P(Pois(E[CD]+E[DD]) >= 5) = 2.36e-16`, `P(Pois(E[CD]) >= 4) = 1.92e-13`, `H11` `P(Pois(1350) > 1536) = 3.35e-07`, `PEEL=3` `0xFFFFFFFFu` unreachable (`FN_adj = 0.0` exact). All cap-loss terms sum strictly below `EPS_CAP_TOTAL = 5.0e-5`.
- **Single-Panel & Disjoint-Holdout Note (`F-PANEL-SELECTION-DEPENDENCE`):** Appendix A packs **ONE** `4,608`-core OpenCL GPU panel (`panel_r41_true_adv0_hk6fix_4608_2p43.csv`, raw SHA-256 `d496feb5dcdd8e9d0a351f47ed2e1093534708ba75cdd435883eb649d2e62ea2`, `133,602,264` hits, `DEN=2^43/core`, `f25=0`, `bad0=0`, `non_apm=0`). Rows `i=0..287` (`sel_288`) are strictly separated from **`i=288..4607` (`hold_4320`, `125,257,555` hits, `log2_R2p=-23.873660`).** Headline `R41_G_WIN` is calibrated on **`hold_4320` alone** at `c=0.515`: `mean=0.40240`, `DKW(0.001)=0.39262`, `EmpBern(0.001)=0.40051`, `Hoeff(0.001)=0.39278` (all `>= 0.39262 >> 0.39`).

## Appendix A. Single `4,608`-Core `B5_K20` (`F=128`, `DEN=2^43/core`) GPU Panel (`hits:e1`, LZMA+base85)

Exact reconstruction: `hits:e1` pairs for `i=0..4607` (`st3=8388608`, `f25=0`, `bad0=0`, `non_apm=0`, `tot_hits=133602264`, `mean_hits=28993.55`, `mean_R2=19.737656`, `e1_frac=0.869400`), compressed with `lzma(preset=9)+base85` (`20385` B; raw CSV SHA-256 `d496feb5dcdd8e9d0a351f47ed2e1093534708ba75cdd435883eb649d2e62ea2`). Rows `i=0..287` selection separated from disjoint `i=288..4607` holdout (`c=0.515`: `DKW=0.39262`, `EB=0.40051`, `HF=0.39278`).

```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;Me{?aa{lz4g${eteZZX?^3IGt-h#?TK*P5|0Z7{k8X1yKXzhjb$mvLf&4FkoI>xLN-AOlX)N`-;x`JeC0*y-5+$E=
SyA;zwbMAcWGO+z1-S$=tkY<u38!17IjfmNopoYM-5)RTXnk%X??b~Pt-0sT1C7?}>U2k3?S-~lU~0>==JESH&0bhM4RQ<EF;Eb!q9Q&)%3&NkbzSYzTaL<P
kmz)4-xFYtR!}0F%ytlxM0vNTwc!n)x;Wd9plk8#ckcjC_lG4D1OO7v2?}8`BKnQi^Wa7+Xw{4V6p!ZHy7}^0W;_L%0*X`#TUe5%p0wSD-#(@%?pOBEhoJwk
TjLC}b5~#i#JZ>5S{@@Dp$W*$bwg>({tU~1VIGO|;b`4gvjTv}*h9FQVOjfMJDDH}h>x2X@n|T@;p<k80D;)}f0g^7qtB51j%63qYFtsC{)@-EB|TqUh_;v@
zx!&De}ZlzNewLUa^ou=#ISsoLMkGx)$s+Z{cl^Mi{K+F=`1!e#EF*RQlv%RBJ`=6ya-(`tcby6VTu~|R3)kO)ZL^F=Nyo#GARnKQ&T~({#g_j=2BvT#ho5l
%rTM@0^K=mg>YiYb-sRcG%aJDH<?lY<jS7x2-P~D{(pz8FtX3r0jZ79;i|xwpMc*C9UkB+bCk)9j@T~oQe9ouX5MlQZM^Xk4nB;?i1}+kX7)ep>!Oz`yZGd-
)MI9xJS>CXTX2I^g{jyb_J*RVN0Dmsr$d^UwH>WCCyMzA!;E#1ycuA6$`^}aje!!Uer#gdk4Z!oCRUJd)`=&5_K2ovj6P&eB#euPl6(j)6*CpE(A+db5^DZF
1IJddI@e6tivoJ+Lp(lKL>ckwCWN#J*+ECTHfGsF;Ub-xOT8qJx1<|D`<~Q5GBInj;|1;2!r*Bc+|G8VeibC|Xc!WBmEfpH!u)V$v{IIm55HgCO0M5anC?2&
Z@$nU4>7%|H^h)1a=Iil*b3iB&2Q=<oRnZ=XOdK4qW9kkkp-4Hv)ae)G<b_Ju1K<@q0#3E_{OK~f1iRTs<%Y0<%*q00R@%DhMef}if7kmIeDcXJ<VbEj(M5@
_qpedQC=UI!Q6o|?Wrc2OK*{+@Qh*{4WD6U0h1@?3UUqs#3{#ueAHO|GYrLS)a#mfzwO`<#hV7Op*c4?gtSu0S->Vp@0ECcYA+^i$E&Wo+<f+PQZ>?-03SCr
xQZTEk#)8u2<3&*tn5ekw5DJhEPZ(FaytvWbM>SP2aPKeJ$POahg(XbQg7-$-^(LaZ#@v9(s30U?jqs{vI$?JY^_^=xGF2mbFQX^sivLsLtk!?@E9rA5(^_G
2I#CR2Mh7zqj^Xct}(h6^4VZNI>)ANt$%fTvVYRxkWIBo8$Qvkg+HTry7Jf+v8z8>;iE0HoTyAc?OZLGAk|KuCV~o%SyS~Ftw*5<Gij4z*)op;El++*eb%Rt
BNaFme|sU>G`}V@cDHlieGDZp9j8sq6#Ron&6M(eDBtG?wGC3H8q$4RKv=U@RZB|Ei7E9d^-XrZ13Dp$xC39WIwe4G9ASW*5F&_bpUZ56D+HVqIWV+y(WkPB
vy`GK?^rRxD?y8@sqc{D#;|<~yLh%)WmRm!p{0!95f))ik^RZRsCs{$Toq>`-bCF@OLsttz9F|Xk=M2Xx6ZcGxsm<~hLl=q>KrR1k#=;~&-HC{;AE2+qv#T*
ddhI34rGChu!9EJ4BIWmSYMRnP@Z)pa<VBJ^ke;PGl@@iJo->)mKAS-7Z1uWPklgX%I)PV)-LVJn~m;}fxyv|$Y-L-T>D(6AB_pOgyJ@gUAyq`!ymn-yTRpN
byD8b{K5LYrjhPt7VjS$9&-u+;(@m@sRg#{rR2z%^qpBjB)ikAKgL-^;-kV~pnsC34w5TiwG@~A{|;lzO$nzrLt-mX75%zfGf^!q4ZNA7jJfk3s);0q(xp&N
^2+ZE68<i9Hy~lv<)W-v;z7{77{n3Q;NyBry9~MTxB{pqausWG?Nm5@tPt&$0k_0Y+JBNs`CI%Fm10V&*Z?~Stf=(6hF8-d$)c1LxDQNAZ!BWV9Z8zQGi;nG
x{6~iy9$R5F%AD~TTchoDVAr#H#05-)!u|)r`gvA+V-JTK>wXN+Hj<6DfeYin2Y05>ZLtYEIQ}e+n>rtt9<K(Nt_Vc054o%7aLOE#KHTYuFpEdbI!pv5P^~n
-Cvb}hUv`8sgibWQ;f?J6RUDr>uAI4K9ugW$3+0a`;8a2H&^rr<)r3w%Q&R8V9wd~&XM;AIq5OPqg&5C?|ftUYdAfZM14HBpn!!|Hr(++Z{xfF6w4szf;zx8
x>Mumm`wW86({#hf%KI$XyQLIvzaAvpIyn`EcFW()zfsiCue8xQg-R}EaMz^BDB;VUEgm{0V_)ID(OUw;G(7ce*gAVjp$Kc@6sY=jy@MmjF=-Cyd>hh&prYK
hEDMLN#gB$As~tkJ?w=;dy#SDTv?i(Kiy&Xv8Bi&&(@Ue1VmVjp;+E(j7y2MMB0s}5QvbFz`vPPC=57E^hu6mB}W&$Fsmu2^*^8MN|kNu{|+LYF7XQy2E_SC
3<%=rVWXYr6kx4URl`*d9cpc%FVT|_;_mz>pKL+KH9zW9n`Tmp#;oD71ylOOD)jHza|OFLCJd1&ipbRogi=VzB{JLo9pU5HhzCid>Wz{hb`4D!KV&9@sjv+F
Qs5?(EE$w8PsmZxalU-wVy0I4H|EGy_4W`Y-+$~_T}%_(cdLc+5&YU(Ldrb}IhzZcSU(MqMlp#e*19v*hN@b7xHyY@14i`}r;O>ddXnhxk4|k4)65Kz&9UsW
k6X}kAN_?0Rr12N$Gp2=NWz~?>@TF_?(tNQ`<xe`od7NS1fiFcX&3-LP@cLeINd}dtgxmF8heR^mKZ%o!#hLu#Rzyn8s6g;Y5laX;=3^)7eazQ1E!k{x7vx7
J3*`Nud*;-GB&!*H8Z9R+_lI>my!La%fpC+WMUy{g#8oAqpssU<2FTdzhHht{ms-4LA=E9lPQ$^;8`cTFZyc%JXk#HV}X^EW^Gd7LBGQZIVH-A>ZUtWQuEZN
2QXWp!{Xy=BB~cZYVNoTvPZLs`El+|Pw9024=`Srl&b+2KhPo}OZ1UE$^#A|!$L+MP^NX9hi3F$U<x<{x_0ijY>T{dIcu4m70)|hh1&>f?wl^h^cMQI3}7}D
i4esz1V*2JgkIrV!Vul;8ptI@Kr4jX$~UT4p}n1oAGY6{)Fbr@J(b6S5z=<zw!hKh0LKZP2-Qc?r;*5czw%VWg2H+A<z{(v-5+06p4A!dCFSitOIe!%@q~H=
;e>b^nTSJ<9d@5%^UsTS_Z>6I@2bAaBi_0XH!iT0uY3V=O-ZhBbvke1cZX=6*bKv8v8O(2&A75mey^Nmb{=_{=eu77+Iv@=Hy@Jxq#N7!l<D~!A7iT=sF0Qs
2i7rslU-IBm6x|wTmjwan&Reo`0SKFp~7Zop<4gsKyqCmB?mjIQ_j=lcAqB@qNX-4U+mUwhH7<bo0_tcqBV<N5);Pbiuq!+jh2}$c2j58l6m(nOh0b>2V$i-
a^_n=RL>A5YXvv0o0%5Qn54_A=u<o}zChwbFu+UrsL<6mvzmF&8$Dk0S4A2Im@*DT9OTYDCR3+a(nwl(vWL{e4~$kd*>d%oH9%DkIDwyzeEzhE;@N-*i8AqJ
<=hQ6q*6|sE*zHlr!G?%Rj2&@#T1ZEc(>Cc@w*9mfE|5fm-c{V7vTC{mgbaO+~bc7m&JoBU!*7o!g&?K7|WD4VF`IEF^G}apZ;7hOShH*Y+t+9Jq!lN*~K@E
)~RM_K;!8xjfvaHTF4e#q5BW8Fg}7ZIz-8Mt-+O001NPz{(m9-D-?(#3P{3Zwv$U3eRJuDl&V@*V__s}!7o#kN7WX*t&)JaW$F##fAU9W%mFjXR8;o3tjyO~
X*j4a;Fb%pzZXV*9W>DF|Cn~p7D+{>@}6PW>{F!CNcz0xF$iR$iH0tKw;7(m0Fi9a4lMGM%8Zj(o0)7^B!l7duj8SkDn;4ATbfgN=~Ov`<FjZtu580y!Wf{V
eu9j7#vpb#LN-5fE|5bkr;ZhA7k~LsdQjQR^YSp2wWI<7(_)NSa|23w$uIZ>%($)v`2LQS_eNQbk5FgVmW81&R5{vFMZQ^<Ji_rm!w=?tsK=Cc7N`L$;d*y{
P|uB@Ip%9YdG=#ysVS-LLXvX|ZDQvzt(wXrS6L_Z*&Jsmv8dkO9$}o2eg7JeDQZA<e9Ys_`YravtMCK0b^k0MknDys_d!sNCW9se7`*ifpo}az+C^n7V>Fuu
+g!UTF^RU5tA-|5N+42MtFC8Q(X$wE?F`(-KN+-wrXyqQ$}(=I^}72S7EhEc2W%;vH-=$nSq4T`jtc>8CB|No%%u{b|0t!#1!1T!p=7Jq>6B>WPa^Qlj?dJV
xO5z+OU8EE+1P>USGf`ha7qp$Dqzysd`8cm=OAT%;Lby-1mu6|zlU~f&JQ>#fI|*3W1@7Uv0)UCbGguxspkx6J1|5<88LRs6J^j4>!5v|sJLcl|97M5MYLy#
j+2)rLlfuc0w!5Zhuv4V(bBdzaZ!P=r<vh}TDl$wGr&dpKPL07*hJbmZ>)`vp1I5;_c3sUz5hv|t|6d15}@ptJe>&EY1`deEv|iK_qv?6Sv9`=OtN|@BI$7M
)B5plmZ0z{Ur#e6kX2Y~;rUkq9M%e;Gvgu=;vvqtFyd!GnTzC~8^#ak0+(*q%!Ll9IJk$BRm<~AN(moFg$i2A&X>*RTL`-mBpN?dvhItpD_zmS%wWf{$$OZy
lGUb#k&g7GwU7RatSB;aFF07ewu^3LII3n^{+!xxb^j}b<wQ1;cRK55O7Qouu0t8Jua!j`=p*YM@Pu$J<`{Bx80AVS$uI8DiHjK;L&D4dyVE%6bB@Q8){k1k
H%|H}PP#2t?YRdC*VuLnSPB3@l?%Nywq1?1(%QInUI}@05LJtt)R|c6Vl4=|nIwN0+{TH<Svz*Cp94mF4<ByS`H(>ROx*pW*{`i}iX!w4nBC~3GZU%y+V2gW
jY^AZL-aRm5arqYo_#p0J?XgL?x=OW9eb~jly3`e2<oX?`6`z%K!lsDR^!QsCGk=^-H8AWUAQDbN}i;KCLo5%2sohcUB!>!{=$NjtmM*2T-)?}HhkimR;10J
8bw2XZ(dF<sqyWy<Lc|c0TGIT`p8ukw^7&Qum}qv%>QzMeQyY4wJ%r~&<nQ;hxRELOQ5>eL^jaCCn2JrJ(h!17Ua#P(s;vyn9)e|f7o(4rPplFLzX9YaP2bh
(rK!wku3q@^Ur8u3mVkyN>A#G_rReRy7<5sACEfp)aW1zCz3h@xdxMKELG}{ngI-)I9xX~Ghd}{+;0GoafjY!Fb}BIX1#cXKlmnVnzBE`F4Y*dqfObE8_I1S
v(l2%%Ia`eN*(XG6e%7SU2iy4|JYyl$%t-1?7N2L)T~)=ssED+WqOgM9BF*WdKlpda4~e{_x2z{FPV#g<6FFJNpx%D{YnMH-AhRwDW#tiNL=6?Zt#%>+aR4^
A4&q9VacJH*izlg;^Q!%tSHl*jD+JqY&Nm}CglU4to_o+9p!K=9e%CA`z^Z%XkDj*I2+%(0;Yhr)DK6^%?Y#F06*H?dsX_}qVC^E+f?ME9p}8~OeoYYS%i%G
X^e}#aBQAEhn)<Pc~Cj<!lg6Lk(fDq$vKWy-{WRxSuAgXJ&@jXT@iXsxtMK&vt<9w`bjP$KP{p>jz^(O-iY}#dxI7E?aNRw5<uexeX+hDd^F1oq2k0L%UTEd
V!a&QaVlubBBqAqgu?1s+qFK)J54sGANZos^i)XyN>;>ZOih=v!ZB|A+8YyI_H>-TzJNXS%HvpMw@<`Nvd5Z1#oHHHHKI9{*_GLgA0%!Ucjy_Z&XBmdXskMj
YKeDzPGemor&;jmHZ}JzK0nok8Tix#25W(EBRA@SEfPj(Adgi7iCH|HrJg``HTr4k#&x<&t+3sQX~lf!l<5#6_Ob2tGdbtUXJe6k>@Qmc9U;0FO&)!0kT*P^
Djg$_OK{p1i9mGKSv_Jkl&Mq*#C^g8QRVooruZ20EL#R@mX90^VY3xh>UigSrSVHGXSt<RF8`d^g(`t*bzkw!*7%knUo(cr(U}vi(xE&^H;Lsv(#2h<*nb6t
1EeMOC!8WT10H*{w>!s(mbh+4E2<ZSX_F^%iy(0b$vBDFOcJ<(Rs#i&^n>38kBQyP_Omeie@6hpSRWYjf=)p3heqGq(0MYZ0FO!4T74t45qdm5M18+AX(~p9
41Rt}hU#f<pxUSHi1}+D{ha$G{+M=OhFDHc6N#;d9p6rQXAG|%=y)N6pZGQb0lYLrH2<^LiIV(B0n`aO1Xnr5WY&QHV-m>iAA9>(KjHb2aR3AKnf)sz`QK4%
_48c3#vl9I+X@8_Cx|w<-jL|6llLh#?rJKuKey-LLIuI1PlA-0vwW}uqZ;m)z6D09?y~|j{SV&2(!LsYgwOL4R)6+~ixlAe|2p{&PDn*kr^s|m07ImEEd7><
#w|8Jq!&TTt)eR>w|Fi@fn&hw=-tKxlD04Q>JE}@*f~X)u<e~Pm}fun8Jis3MN;{JSZDRA*P$_RLV2<?C-Z-)*P}V_cAF+^g+hc|t3m}FBjn&zA!0ah+-zv1
of??MZy8)pyG1_Nst{Pafg!Kz<%<Z!cfZFR8Qzcm>o9oka-!JwEUs1x_p{gQPPCMI0i{WC=S*Y=r2x)HiVticpM?ErMbWQ;1$94$gE3+hmE4ozHnGu1XTo*;
WyA$K#<-IG?ZGoFz2NL_T_<GpF-?^NaKw<PC85}Ep|`;cFo6$y!L6+^1D3)UHXncfg^ioyhZm^GNDM8JjhnG)8*Fs{Djhl*OH@k`vxX|+_;Tci06*N-xI1mZ
rT=h6^Qjx&AE1-1+Y>UG^4lb1@q%Z_Sv`E0;kUvi#nQbPmyTY@`-E)tax*d$ib<)3FZ(qXo&T2{$4&fydrT=57UJR=X(uO1aib416VVHY6|fz+fJ#7cU;1w8
>8C5lNa}!xk)O#afeFd0v4~mf1%J{MVbgW2q3chcACiq(paoW=uGeqgQuut9AC5y0kJlfw_qY(V^8#dsXl69Jo)RY{N->gkTNzizE_Rr8ADx{yzi?4bE3C7<
8B{CWjFJF$D>iYEJhUSg$w<p>EKDE&87JR%)G4bM$%O!kX-vMEBpwCpOLv7?rHos`MvL?2em%e8LzfoBDkuMc+%}R*BzW*{g;52Hyq6&ZsN!?UFg5eJ<~2Id
Aa{sbtU1rZD~AMkOC%h>d-w{Zl#w)ry*c*E6PNz@xoA$l(09ncHI#z>%JJZWppuPq@Xz8=dnz+>*w5y%s`{>R4M=`oX=%mzU$Ff*!Qa|rRi_FEo;NQ-f+TK*
TnhDnmvweQB6CypAd#O6os+VemLDuH`f~5C#ZnpqR(2Q!wpgZ)x?J)ve#%#8w1|7NE0&)GgT*(;k$0hFB?l_~9ZEWuUI8eB+%!_NrxwHnvu<;Fhk;fZv1a{d
S+pCHTo2(PkjHNw8rI#2Zgg+fee&-0)v@f&*6BcR7_fuj&a;x#b}$|Qz1~>wl?{uQu_z3lGsC8>Z$#-#GA~!EM<U%Df`H2Yh^&iV2J43DIQ+0F)>BYwPz#>M
{$5%7%VZvgqeP19!CW%fID<RdSB{2hD?gg{q(=Y}J^~emseavvQZ&P1x}+*t>?fTKL!m=Z!Z^e5J}n4tYh758_3ysTO)L+R=9p@GPrQr0uFv}2)FU$ZafadK
bf>vSt5|QFxiI)Pd)~(X(399yg}RSy>kWWFg^A$)w!t$R?Q8BrGZT9stgdC%a+oO=6+{B@7s@GCEbKvWF?lyjc+x2Ajd4}@U11DR11XJNNIfPix(r6D3yg*J
l{_N%kil%)tbG}2=Ct6)w0Ct!Wu^k};p#mR<mHMNM5%X?tr4i$%Qv=elLaUGzy@<C0itIAuqg5-D>F)4(KSgf!sqI?&MJFt#%KuzA>G%iyuP2CUN&^mY^sN9
0)sGl*5M)2APO_Ds(G%i)o?nUdHXN|32$k4jFRo?9s0ag1dF!+IB$iQLkGbuw6FHmgG4V0KZ@DhPuWhxy***8%599jrG-(!Ht={vz|uz<u-#Cd>t4r(N{za<
b)W2Wa-e;NItiJxAc2&kAkpYnDS-_2Xod~MBA7v@>^J+v#-&%6^@qeXe;j!{UTV1Kdg?BJ`4Y%SHN66Z)fsXG?Jgh3VON6-Bb%x&81M4->pb4GTlxeRWd$Z9
k_aGB>$-P{73LdSx@9uMDa?pwkF94(IH*gU+d5dWru4vV$INN04rb}BDM>{T<Ixa|i+I?na{Kvq+GA$8JiYF{6SmmOD!*PgPfheOGm?OG07C4u0=1H69F5%^
9i})o$z1zV^qAD4l~b^`=&P7}l=G`qPJ+M^ZjE=PJ~o*Fp|A`Hc6F$h>yB)eb)!#5jJfr|g79mWwd=36%X2$^anvt~zH$}ByeeD1+8sp!TOh!VUrD88-r+A@
6W>|30%S-M5!_y(V4!rd?~cZ#3U?)2bep!L)Sxl^-pza@&n-xbE;A#fLUW2MVIddI90QfN(4Ai{6>(oIeCXW7WLH&WZX9eRqH>45dww7Ji62dZhj!Q;qAYPx
%`8Vg{0{|!+<36_(4i`PC>=Wo(gRuFl<tluT04qZhhU!tOvc72HrdEsMjJ~R8j7*q1`7wtC?5jS4kX*~WyHHO59j`S!ADYpAkX^V{tAn+BEwUe#j?@UhOVit
3tJEwn}TOlik0gH$9-wf;BnLmRrc*?EW3BRGOCqW0)i$=p3>m~cmq;|Aq@j{(8x@k5>g|kizLN5U1a77D(oY<R`7PQ3|^S)e=CtOpjJV!=Tv9+1cPwj2Mx||
YaFxyT!UmKerHD3DE638+dfUqr9ZJ>n8e8L_FUn{(btebX{<~3E+m=`=dq$Kt$*YkgQyA~-~<&5o}RRmCNB+JONCBZ!tk~yn6a-HQDZL#wJ0^3-bn31_l}Zy
$EqHgRImr53ih`ALRdhNLD4V<x_;_ymhs8Rq>Xmv(n#E0+9uzO3Vk6xA-g;g!wK^nta-0RHKp+Q^8PKCA+tb>Pm#@BVF%WD2_)!L`S#U;7@Ux<3?(=&KaWAh
!#i4l{l}PL^+NO&RNLsCUzmLb@>H=V0C8a-RwEt#B^iKjebzn+-@seNC_zE5))|@r%4tR%eB#sBDnbwxl<Lmlao@DK>#}0XRUfMw&Z6Y}8<%wV0V}G5JYpN{
=)W@}#uW6=;vgp)RptROZ#|VGU;>@>A|XMQ6P3wEkeD9-t+KeN-SNc9V2J+t1?9^zTU-g=<y>~`=Oi!~nO|XHfor+m`E?{V5%|el9rx|Ys?BQ0NulU$?M>?P
)qz9esY)~6eD<QxYozy~K7r+GvQEHs*G1_bln-GUr(xFWYT03upIkDjl~J+}Q6tG5OH>>^=p%!?rCM4`sMnfRXKF6oK?fW0%A$dWqR7sVl+6M;Np=RqP5g6O
27sw-n9NLy)-0d7<0}nMkz8WR$s)TJOtVtqw`ahB@F4|p+mCpOkGFXmaZ~#6-A#gn0cNfL<}v28e~-sR0JJRC&;)MZLN*`LXyb`Pj1FrwIAR{mnCkwEQ?*f9
F~2*{UI-loxs`8ChB`zY$+67H1Ff}&na3C0JGi!o(*oi9HpupcHdguB#=-OxOY-xB&h7G@Uc5&ct3`juKvP8&wkH?yNh~d1|GSrFUf;|zknrcy{I!JxsH}|E
%xIuM&9^%i19aF`C$HPNroalw%qY>ky*lLa&16fB1OU>XA`)?O#(KoQQjagZNy^T4b;zQ&vUi_ce?M(wt!_m9uLKt*D6|tfjr0A2%W0ti!e5XMt(s)+yS<Ze
La+jF3uc^C4G<@$KCETIlA@Bu0$(XIe8y@C)OCGgOyV;Q%}YufM46Fkixhz*H5lVD=<eCcNV_&u9L_>!yZZ|JWxZQx_fEdq!=0?mo^mRgk9l)`M@1frK;+<h
TD!ebf=N;g%y}$z)ieP4rvIQT4LExDVGb--|8z39)Wv+zCF63X(6LaFT5iR*c$?U$CJ6~P+3P?kVFaPoGZ@(y&ho?Eq+DU4+cVQ{vcpl$#guk(3_0;axs=J_
qT0FWlGL|V-iT_3{1#5d*KoU%5Tt55?_!b|%nA0R2;JPR!N<J~W$2H*)<Hr8d@Fmyz8*elJ-v>T5Jrl-)VA6!kB8Fl5v~?4WQ?$*fLL&XYNp0<JGll3*uroM
or&*0S#J?=L8NCtt+HkSeG%l1qI)U;`P9zqhXgnj&@L7?2IGC?x&w<NaHsh%p~H@{AONL2;IDiid^>AANV|Nt91<8XU1_b*TAPvWhb|{=BziC;wo4(sfp0)x
3N+1ner*(nMz$_AxLE=iYt|UVIgd?$4cND(`F8&$W7f$m1uYB`NQQ%1MSV_8N3j7oiivyHkXeQy>@Skg=p~@qDH1o2mN(JUOx=KKeoeSs)?l*E^p&5)mp3>k
`$zl+y6}LvQF#F#bWmz4>im58oVT)k<+&A|QNtxy+nkakSX#El2tKj!7fLt`JvzC->S|p|J_JSf&UuR94__EIcQv3I)P~x5=^?rg35>!_9MJVo3&C;Cj<n*v
bd`Gn^t|rQg#=rzmBPgcf3=eO*U)8%U6q5Dv(%Mn!6qUA6mM}>1Kh|ww;nibY5`)o|A^w*5n7^p7jbE^9J&!Fz?8*hr|Jx=LN8NWdmel5?&!pUrX;>jzuRVK
D6{e7wT>=sY7GmJI0)K|Pg)RR6#VK$6P?kdXI7IJw0pQ~j#$kf#eQ18&V5lP7T4OpO76Hjz=6~09Tqrbx?0TEnzK;(b(u4)#@eNJyv&ONuSiv{CiH()wdGpf
hmJ0~ebS7>m=0asltHP!J8plSTXE+gMgrmD=8A15J}<KaFV{N7OI}m410mYx2G)NY1Hl%<h_9L1_NAK12xBN-%3t{qR5!D)$f3z*DugNXiZyb<o)z6q$#O)_
)x35PJF``eSIXM6G8jS6lV?aRkH$PxkxD=NfXIE~9wi2NHC{akU?t|qGWqnd<EVg$8ahyzGx%L{t7*U#?ZX8w8Aivz0a@9B?WY_b)zPppI!71AaIZa#JPj@u
`rY1|Cz^Bbu}X$^q$_SSi+!~P^ITzH+pk5@^<zy+^)*@@-ZuTkq}6#xoRZ@tW4O7nOTp5KMB;eM^?LuSfUl9|HQdoXSt&|G;u+%xvj+tre6_$pX^^(a>tUK`
FEk783W94C)Xwjb=lg*W-dnn5dEZHsd$jUy)Em7j@&p4R!pigW-2RAkGj0Mys^-{vB+W5Rm=}-V99b1aqiXI;a{Cm`W2SxGAr*7>%cfM%oh<J9aYOwL;i#3N
t4cD`_h?K!`n45WaZo^s8JE%xZUST^L=l!+jeGXcbxPSdfIt)b3<o$Of6dx=vDU#r$$ys`QN-&M`b}QoTo-ww!^3K3VML^eYdt#hG*Q8$Yz=!I)ws0lL$I$;
)QtJ-RAqW60YdUtmxbwjgC3gA*&iQ~^<+O<=@PqT4K||Xk!r{MOk$jz$Lo65D!&65V4@lEsXvn9Ltf=+KE5>(Xqfx1yxB`8Cez}*^qCdn2wyhrMQxZmWr)jz
Y^4uudis%!2kn~&J4UmB8Ka0@v*6H+)Ido3lU=-F(H}h-J(ieX1yEpirzU^ZvR@-gg+@H;6Z~%a#{5!Vlf4b+AcRXJ)}Dz=om(_OOBcu9_LlFA1vtUaEf47~
$ooJR-#E&z;~-OWhjsm&R9x!GeS0i>5WWfkF|P;y!IZ~mDp8x3!&Q&Dcn6Z6fPDo9cLuGsX+_CXOo&DE4?kSrXJ%&Y;|%pF+xo;bP{`L4s~Rqi{Rhz|M=qu#
EU8EA0)f4}CNwsEnw=K(6u*r<#vAmq!9gyZKu5A}+!GjS=tE5rqwu+>drI@0;djES%ShX@Vyo=m*-d&mcV|ZWGZXA`<d0mnB#&>^Bfgow77bP>8PWx$bnxW{
PPd1;C(Sy@BQ7`7Botz0@<*GQvj1MH;yGsZY_toIZ3pBlT6n|}cJfTRj*+-xirN(ijkSvlUkYuQ)_bxYqls(^OJlEE(Ss4&_W6!iy!f2W9yh;3nncE{w1=ij
KN)y1X7Stb))c}MHP;fXcoD_d$Zx_*fLE*ilb1;XBm9)`z!zy!SCW2W!fuuR%`agXf6E*=!qyNfaTq5Y!>{!YNolp{mUC(3&KFj=rce!=cv^6=cCLo>fyw65
V0A8X8S?o7yCH(T>)R<cy?{)6z7N<Kv9O1I#yjy&)j;W#d<-1q{f$LRXxF>Vr7KPOcbkR+F&RcO1VK%u=<&{aOWk)TjPQQMrTA^IMQ{6QMx@<%htfNl%|}>F
h=z^`)AJj-CP`%fW-3N2MlJx9HZ^^9ahzg3oa9AcLzi-|D#?s(YR)hKiHYnwF#~>ok$ABFQ3SPfUTZ)Fd7@@ZIwW~!d|ZAiXPh&KO=GNj>zH*oyPZ>8Q_G$l
Uk}T;Tl`cgD(vaxN*#O=gp>r3^#Y7fO?0+Md?kMA$W-z}b4@EUnRfrKdkIA<i5Pjm=tE<OPF+JENM*TyJbyY<)b2tLap1c%Z-i+sa2MCuBuXY*!~M#0lQ@D{
gQnRX3X`?%Jg=Z*O6#>uR-+I&BbAf6GdtG4smDMMYU);RtzIRPFBrOHaXkk$ZRCO-+cY4|QSH1K6}GY_wWpyWJLp+8ENvS+o&DZ~#ZFQqHEO6c+}A`WJ>SF>
HK?ifN@q!i&sZxUi^lD*0I1QOmKJ4Fu;rzR?~t-z(Lf(dr^SS=eNQ}ET0MCa=N?56C6VTjvd79AsZ)Tdr-B8G_pNt8sLadY2?2gUU#cU_sjls7j*9BmBRNyh
jkzTOvwRIElS0i;lE8bVyen&5esL#;C6m`5X3hX~80OOD_?dt!;5J!9X3sf6!$#&ch_2=Hd*puzBJC7;uvd62^5(7rV>T6;s^${dLD6pQ9p|qpJZ;85RiYfQ
F2KBJnY$X;S>^wA@x&s;EJR(WLaVxjXgu(12Vsbkj~##c1S^aTML_g4cGyrh*>XzjPrl8eq-tm)!zCl~d*GX#Vt9s5L|$!}R0c#rT2ZV+CN~fxU1JRymO`UP
4%H#Mx(eZDlzYk?2ob69T>T}CI=?{<yD+(2#I#y*sOEiN0(#gijf|zU6~*64IFY$wE=aJF-c?5%h4fGxpblHS+qG*>X-BKx4iwfqD;xGY;^Q~OggBje%voAG
UcJBC!e}h{d`BDZDM}y94HVen=DcgYS4X(*wGy^DS}E(Vro5#ye{tQ1Jsl{Rrch}p8^?O<E}`jo0d^fwG7yzMzmmR!vmFA|>4o`1YmIw}o5dVPcV}!-5O}zN
`WI48ma5liSL(mpFMN}LnZz*)_}VHK`lhh+Iiupx%octJIr|2-Ul&uC0Ulvh7QWvA72Bu>B3UdfnOGXeijkLziI#3B*&h<8bn?&}y$}()@XP}#L^s{H-C8eE
24dr(%N*Q+zX)0Da^Kl9!%U0f)4{_&(nKPI=EKx1g+Viy9)l$jPa25M3Jg03Z5fuFVO_X1tGnb(fdX@qH<5I$y(-0!l2K17XSPdL-$BCIt|K<XyY)ip^Mn)R
I@jP0@v7@EI=mbSF3DX!U*mv?fXi1`w!l=BcLJKobQGt|;rQ0r#KtU(-id$j|5Y2wE9Gw+u0!~ZxS+Q{x7B%lzVRHU%KUOcFXgWUD@%_?Avg|4CG%#>$yp;U
+BQ^g^#tAr;dXm!HawKu8{)?YRVCVO>Udadh_PIw0qOJ}H=NJr%pmFlKD!CgRd+k_?dOFfb>G6BMX#_>UX(fdrK*wVxhIJ%3>GLCnAs(E;3VD(kTf%~JRb<B
ebAFs6Jf>yv>y7S-dV#E5?XT6a;lr>fVneL^K9-VcU(UpFwemN$K={y)aPL4ikQ+gWzH7@2oy)moczHMK-BPQwJb3dcdjk2wnn`vMa|!ezrMuT4CT5207rJ<
sXAav50(C98{EJN{D8TN=`#VA>&tPDRC!5Yj9JDTRz18qnb$xbLAzwu5c69zu4(Zzc^yJ<YtaBZS_X%qO2aV(v8em5FgqYTQn8dlAGg=|oe+qovzltMEjXm5
%P0gQGV+ZNzp1ZEcg$O&d`*LR4nK3NQ~5Y&Z&C+lp2zdJT0u#3jX~MVG`c5UGc<&}>#eEfZz?V;Ef(qj+AFK~rLw2gyl8^1zGhcA^63%Rzi<VoXuzMF>6q1#
;qsYx%;-K#@bF*P%huiIm5YZ1ZzHaPcJN1Ld}q%_HioSU4XP1kB>FL++j-X0lF~R;gYw~TE62^1qr6@h?`#bAiL6?9D1kQi#%mQr)d#5Tp_-_kb9R=3SwC=R
BEE{(Y7A`spznL{){;Bi`n>ba62`gir#7f1I39qKma*_4P-H;kG3MUHn!BClyn5qqPZ)&H=a302IWv}XM}Kn)mMrRgz-`GIx>ht&9k00bldK2(Z4|#=QnCCH
MA;R3NIfu-=kQ-$%1a{x^BBhXUfT1H*YbDp_FI2d$mbq$)zfYDMO;q-^;S1&1_70iTj^=Evds0+s@?b(v<Do<Xw2%VVszsp5=jTaPMKwb<tnGwPvDNtKeUXY
s#EpHE^I<byNfwv9XWREr5y`kqgZyVnI8LfyApD8Qn@y2AD|Nn2e)K&tJ?6w8Gi<=V#>eoIQ00*_7BNVokPo$_sl_Q*x)FTuP38RFAdjU=#(Sr1ioNl92vCT
I1ww#@zn|>5~kCgi0v``J`O0g`Z5j>4Of1mK<D-9TDw<I<Pa1CdksE|xm-8HJ)=-xN$W1XwnT>b@|5NscU|&?pz!EaChAjG?IGiha~fC*;MO%Jdf1$6J~iPt
bT2<_iH&^8Cu%sYV)|7x@UNcfvEAmbr8gd1*t<#v0RUo-fXgd9_KbjHaPgPdxx-5`p%rz%QvLZyJLd@Djr$27e63Sr)n_zAkPCY`FdArQow3=a$ku7Nf<h5@
f#aJ0;0d;^@fpo>csDJq86AOZD4YHQw9eSfJ$tpIq?#4lmKq_h<@2IhPXbKjTC?PIA#ZNx3B}oa&B$G26uhvWyOEV@sECDhfoyM{wFx_WJrBiDld#=%YbnZ}
vcQalDSU6TH>4$q{3*Hg*dL(>+&B2B)!ung>CKmiKlG}Y;<1fcj0f23i%XF_-D_Oj@^VWUoaU9;9nXPs4{2aYYuoY6k*LIlCw34YLAPiMG(2Jy@SB0J(?sp<
dYreAX^yCF!LuZCqgj{*L*1|53vc50@6fO7p1F@rEV_wNS~0AahS8E}A4}yF$1k|^z2MBwslD5@i33f38M1MHp~bep$f=7Hz0VQ@%_z2Rc*s<sTrF+MF<8cH
B6ZG-TdQPGB!U}ci&9?k`I4EV{S)}6$x0Ny`jxQlY>KsSnvu9{SZ4!89l@m%LI5tJOf`|xLEKW%<O(OCS)Uc~;`S$bm~+af^e2j?hI|t^(@Vgu8iDAg6ccOt
3Wzmk)q_+@a>8EKHQs@yWiz1}(JE2*Wc~O^-#~dQ-FePqW${*U`Tyf&U9PkaV^Y;#L`5+p0KW~<+Ap{w#m+UOo~JH-tui@eOxDdz$)-UGCuIn#LJ9x4YgD#!
1p04H+=iv?85Q_yBq=TBN1x^On|cWJ4U2<%L=pG;>Gug^van-5_k$!B8Ae;X5V)9AT;xHbH+_GFa3qa#MdRTYHGzU)lvA6cC6ZFd=YzEDv*q8YegnpN{rf}1
2*pd>Y-aEPbOhmA$5hcdnYXK_puP|R6owE85Rrifp~iLuAcVf5o4z9P+V7>KqTkeUoW+V#<$cq+akZyMt5*cp&<=b}wE@M&F|C~L1&++#KZ87C`Tw`9{*jbk
ne2i=e~tKo@x*j=`bJmQY@TKOW+wN|<g#L)@CbTQjAySJ_NXqhJ;7*NFKOdbZyse7IQ~-K=|dNpEnNieJm;sYCQ{_lItZ-4){D#xpKAe6h5a7nK-(*tmT}c!
z6tHWhgrC>5tcBs4?~sC<O_>;JgCW^Nl+`ji%P;t)`?vJJ)CX9nZa1oE(x~pj?MC|GpFjN>KG3L+MCt1Tc+oPF2zLm5H>uUWE+D0qF<#yXsj3FlJr8)7UM6^
PCn>r8<kGN_7Hi>hb_0MJh{bOE8v5iiv(ZlOftm;%ZIR%?<`F!$5~>7jlRp_MqJ)2WFNz2x1#H$X@5C0Xk`qBkHk;E*$qU}Emy<T^yB+7XhQNQ2G3FL@b4|@
MHK&MrSY~pf`85Ubb0T2<@*=|k;O$GygxS5hx>m2iwLgN@wutcRfq&N+MHrFkUDZ%$M@k~t8@x^Y%EKe00<;je3epT2l&JGIznKZ7e>|4yks3!PXus8V!(1Z
q;HNmng~fEl`lN`_^dSiDMCYxqRio8-ESP(P3=HT1x892^(PFjT@#PLLH$hVr9D8sE+8{9!MBm%*7eJ8Mg%yLy78>3>Rzm+|CxHTe9}6^sNHzt32l`_U%4R%
-m)_x)XC>DKPVhVJNeaJ4rs9bo5g~h4o}e^$Bm12Ij$*PkYryyjqv@QzF%Z6_T6}q+_%H;vOAMwRKweMEZ=Czj(+u>f$&U4)7Gj`SKejB%`O~5;VId_+E78A
$h9DRy@RS(e^zz#I~dPN_nd{KELjJ#nsp<NY@*@w`5UK=$Dg+X#gaYj`${_eqr-@cxah5AeGH00LJ8nVRs~!QGZ9n7ngg|OBBA8{f=h259st|{;Irwz!$m%U
P)ZydtrROVIMotr)Y8{a?VKiNsDiQ&%FN~Z5=txxLSX7Rxv@~K+Aw*l#G=SmM#0^c_7vQ()rBym^3JHS)@bfC&c&#eB&du!&Z(kji+IObW9BlaF23&;;>y`~
{Z^~AywB*|+v{oZ>p|v9A9KEkTiy|Zl4fqrUxMBY&jVAR)<jhBTfM`|CAz=iFq?TM;DHqi)4p1yhXPGJN?{~3YN<@Z#5mGU6fLLn5Kn9JLh>uiKm9(OC*wYI
v?2xRda*SXdAQ=O`Su~o779SuGr*0E!M`PdFDj`TfmeHeO4ZFBVtyiT#3(LL7@VG18&+q}L^_LYdO$^03q<hNWa+JM3=yusbY2TyU}s<|fp4~KZiZ~|n}=7r
HnwXWFV1^;8t#APkP)i~(d^u3X2TYIF9~s^vPAT{k+|=6d}&HV9!J@y>b<e#b&qRYAjcRGvk_fP?C$6mXI{>E0y7yaQWS-f*}UYnbGWy?l3pWZp+*7RKAxW+
A$o=n<)>p1uXYu#udf*EP&|8~LK!4n0|rQCuLry|Q-}yEn^ywoBQ&Mcn#|2QG^`A!U_eK|5Jdx!g#NNb3KE(v%IOtiBH`wN?bKqt7U2?4C(_z_O`triv>QwF
u&>8wA}RPy2GcoWXn*!;LkerubE%S7_2bD&;;PhTJs<dq+rJm^Ryx(JG+gO)p_9^AG#}ykp25&$7DZUFTZ^n3+v3Qqj(tQ#{}&qF>`r*1WqcrDA)`~*97y;|
NU)<dA5dvZg}UeqFhi~3J<z+_7CRQ0NwA3t=oNFmhX>q|e?jGX4M9=rs=Yz(XRfc|u5F3leIG>a?YOzZl1s39`g_Xm>6U~cMLQ3PveI$N?Gl&fZIyGjq>%=U
Xc{Ay-PEP~*kBnv4~&+W(HxB0mYd6_wl~YX-$UFOW+fg~YqkeGjZJ3$)w4v6ms^UjIP9MvFiCv2jyq1@3?PHlENkR_7SWhQEx@Y52sufXkqttZny9SrKj9o`
*|Q@N>*j<S90Trvx5q1UFnTZc{tdJ@o>cJCk30P6eAJ4PHOa+FgCp(kcwSqMS&Swjhux7K7mbovKLM>Y3g>&npo=BQQGku3$QoHKt>0Vy);Xe;3%;#4lFp=2
gOjG!!8$_=3;5DNe?+?6H7%zf@=6bH{P{>3R?_8f)m!L2y|8Yad#G~E$hcn4HaQmVTj{CNm=rsA41NPYO|;!Ya^=WQz`rK<WmHbx4)2``C~5-1Wa6aRwT*vQ
Uf0zn^fJ;xOaiUZ4DM6~0LkTR)~9haMf7KjgM^Og3OG7+?b2sPXlqkd6k{ULlh~=7sYCquD~FJmvO5&9C_(B&{Q3Wvi8^3Ul7Qp@rQP!1D8)I$m)?eQ7&Q=H
^cHmTAG7dPMb*=l@QIo+KeZQ9D1l^;^f5MtRMhJ+lV6!9OU_*FuXhHE?QO^;JttEY0qEp<Q~{xX8PbRPh2d3308f!rRoHei?bt62RdL^7&|I<`BpMgGZ@Xth
1*JMSmORgfjF%oXf0jQ9h`Un`nl+S1a4IRFT#aFNnAnu(53;^Z1Q5w<WM%1h;oLE148$c326-ehYL2Q1Vy9zYXfv`Z#mXp~M-f?tReDjwMNRGLg+~PzgFV;=
(9D1<a#+2}*I3EM!tRoUSw3-QDhG1xOh4M}S!)*IsvW}ucbHO$0n($MP>AS5j3BC6!mI+nddA@c6#OHl*y8y;wa_92&j0p{u=(sq66?d2ra*`D?a+!X)mRpd
)^Apl<OJ{kGNmGCf-XXX?=GW$X7uxt+<8;%WqjGj@EcDIhPXj_mczf-HS*C7K<`cjZr^!b&N9VKW1S+b8i7#2p~5_-i3fqsqPr8{H|bW!LYGHMg;T_dUXYhz
7*8YQgDz-|ZkmuU8-8Y#e#W3dAtRTV6|dd63}!ZX0bn9adcXNJ&^9ktJ}L8p<S|5CI3yNlP{qe(n+BM=w>(RHYO2`OTCUcdQ@*_Ir8Q)>an|h=TwADuJQ9J#
uytgV3Jv~e93qftR+-eHY;%KJ%Hr^IXvW0`{)R~NO6lbeEH6frRKGYk4CkW(V4>c%u!{-H!w2K#cq5@3@c&Ns4Q4Y;r~^EcTi~Y15!e~44b@m!KTvg$WQ~Y+
#nI#VXe1*o;b98}1NJNzx2ed!a;_*6cEyg*ZXhoN@UWN+rrM>wxyj3&I<MW+g+~}r8wD&-2!qvMIA0CD1eLg~#hg!t?#s0R#11&(<SZwxFE*PQ@*HnDXIaH&
={-tI&86t{wfm;2r59^TOl^{*-~1fsnb74dOI%RTeXeL0O@(e<6RItnHmdl~jmsWyO@wgxBtK6{f`)>MEO%QD;yJ)EY5Lqti_N%k{0_l-%t*8RD6-xZjtifh
f&TM`c_UBWE%lka92nP8&>>~1GX<~D?ghBera(QTxapDDK@kj0EWkd9OEkitr;-#v)RXd+R>86lG{f3(|8?pBh3}!DiM#wOz1o^C2a=^6bG4>ZGP6n+F2({H
Jzl6S71^iCKxXb}D{Df7*u(Qj582%v)}z(}+XJjTsQ2{8+lj%2?7KcpUbQ@ZmuS(@)K6g(`s=tRBHZ5lL>UwbI-{JsJdoeMt8!bWIY6D32T+R19Vo7nxkm<#
IvwkE_SIO=yT>;B`UnFXhb$m*EB)Llx^okksc;9#92K1GE{&MDq!y(Yi<!UtLoyGqXih3&6JH6j%7i%ZSlierSTIA57rRvl1}P@Uz8VO|wD4*qv^Z%zIn6qn
l>^XgzB&+M_w=w5*n*>~^3qEq9srE`&~RY|t8yD(6%xU-eOSoUa+txG8ZF;XSCS27-HhIfY61yeT!Qp%x0{WPhH45)(dtMNq9w#8oUKHT{$g3m7<tJ5ou;B(
S&|k>5ndtbIlq&>{-RubK)`O$I12}G!~4d1nCiPr^D;`cArhI~u!%-U{bV4At@{!KY{-mWjO=ITawJH9p&D^e$nMqgC`8N;%=HN8O;7>XpL&AEhr430LO6a#
S_KC5k2N;$G=xD=$SmW>*c;*~Y^@$BSehAUmSb#F{UQAYkR5EgwY1>S#<#eVrj-n7xCihTd;H7|O>nj48MPxm2YWr^=d)&w<?|YMC<gh{!CK@ztH%S`9w^R3
6ItIy@DBKbNG7@}#(x|ug>}MN8Ck!{ez)m^Wg2jwZQ3~j*^WDJXX;9M;DR427i%YoV_jR~RRkAtsMXF5>ZT7oKo$9h(td>%mTUT@#V2>?WJ=?;hdCZE=9Z|w
?2(S<Yw{#9ntjJl&BzRa(<6(#hnguftJ_Y1qWM&V?s@ulOaw{dhfE$veENJOUNWu4uf9g<mA%YoojJ}y3T46K`FCp6=k0u9M+QxoWS%VJj*h!nyRc6LtCtLu
FmFe?)5KhhaB%2gyCRlUWly0wPDY`*I?dt&LjJhWDrAYAKf2s445nR1G>swx44k<InUpMtLG*;K(ydZFXsw`JvHQIB1ZF$GM3szaqC6lcCOR7G4o;vDHHKw>
lqB7c=yXd#k@7uN%i#}CALb@WnrO0p-aM(JrB1x*tmYIhmUq24;z>Sq0zj(gu^|#_Q7RJZxdw0#WbNw8&~&0%BzdqjyJ(A|m`xZ1p^mUu)~oti`+_02-LAdv
k}7`z!c&OAq?uTYo_GC5L|~gr;PQwO+Yhv-5s+8&O(77zu2W18FA!%(_`v$l*G^q+%{AL1&b%JMxz&57o`z(UHM~^LwF@scBp=7S_rB^X!_YC-=+D9bLbZUz
w!Bgv`>4Rwqq=`jzn@f_b~XPv1Kf`h)JE~%OY#0)>-#tSsAce_^<rGd<xw>s@R<J-Rh}P0+Y)h9T`;7t1O#tQ`EQ`g_b%In81Wk*m!s0(b?l3Tiy$YXlYi~R
hu(a_&!U4=68}y@z6qWmD#7SPzG=HbdhIedxv{J_8;g>G$&CLkcn$iWs?u|Vp)2l;?YBBCN*gDf@%t@WXDXRF{g)GNP_)YrmX6F2(E;UaF!q~IMuQZ+yl99s
WnFr?^$f|RV9j2lf7f3zfY_Ja;`=(-dcF5%NlDL%ZVo3NYM6!<d0}Su-pVGpurG8NGB*4b>LM|o0P?T{OtKudGm`ab!<q2Ny9E%ObqfVG1A7?^>qyJlpTr7?
ZyGd0Td-zAbzyECz|fOjsMPv$BnOR(wU2AF&Sr5>Wx)$r(I*A5!!Jz-a?ax4dhrzL?W|8O^q3hFPpPi&b?y{Em|m4OM!%C7{sykMHMJ{lA-jPcx{*6`*%fwC
rJO1^$FP+hwLI^^*8m%*bPx&C%XrUl3bt4$B_I}^cdx_xcf_3V`{MAy0KH@Y00000@2?Oq*kYra00E7E|E~i8s_XSVvBYQl0ssI200dcD
```

## Appendix B. Complete Freestanding ISO C99 Source (`r41_b31_k32_s3_v3_true_min.c`, `TRUE adv=0`)

```c
#ifndef R41_D10_4X
#define R41_D10_4X 1
#endif
#ifndef R41_FAM0_4X
#define R41_FAM0_4X 1
#endif
#ifndef R41_USE_D11_OPT
#define R41_USE_D11_OPT 1
#endif
#ifndef R41_D12_4X
#define R41_D12_4X 1
#endif
#ifndef R41_USE_B21_16_PLUG
#define R41_USE_B21_16_PLUG 0
#endif
#include <stdint.h>
#include <stddef.h>
#define _B(x,k) (b1)((x>>_U(k))&1u)
#define _BB(x,k) ((b1)((x>>_U(k))&1u))
#define _W15P(b) g_w15_b1.ab0_##b,g_w15_b1.ab1_##b,g_w15_b1.t11l_##b,g_w15_b1.t11r_##b,g_w15_b1.cchL_##b,g_w15_b1.mchL_##b,g_w15_b1.cchR_##b,g_w15_b1.mchR_##b,g_w15_b1.ce0l_##b,g_w15_b1.ce0r_##b,g_w15_b1.cmL_##b,g_w15_b1.xmL_##b,g_w15_b1.cmR_##b,g_w15_b1.xmR_##b,g_w15_b1.ct0l_##b,g_w15_b1.ct0r_##b,g_w15_b1.ar8_##b,g_w15_b1.al8_##b,g_w15_b1.er12_##b,g_w15_b1.el12_##b,g_w15_b1.r14_##b
#define _W15A(b) _W15P(b),g_w15_b1.dba1_##b,g_w15_b1.dba2_##b,g_w15_b1.uc_##b,g_w15_b1.odw_##b
#define _MP0(b,c) bool_pre15_make_wb0(_W15A(b),c)
#define _MP1(b,c) bool_pre15_make_wb1_c(_W15A(b),c)
#define _MP1W(b,c) bool_pre15_make_wb1(_W15A(b),c)
#define _MPR(b,c) bool_pre15_make_p0_rt(_W15A(b),c)
#define _MRT(b,c,w) bool_pre15_make_rt(_W15A(b),c,w)
#define _MK1(b,c) bool_car15_p1(_W15A(b),c)
#define _MPP(b,c,wb) bool_pre15_make_p1(_W15P(b),c,wb)
#define _OB(f,b) _BB(g_w15_o.f,b)
#define _W15OP(b) _OB(EL11_base,b),_OB(ER11_base,b),_OB(T1_11_L,b),_OB(T1_11_R,b),_OB(c_ch13L,b),_OB(m_ch13L,b),_OB(c_ch13R,b),_OB(m_ch13R,b),_OB(c_el10,b),_OB(c_er10,b),_OB(c_m98L,b),_OB(x_m98L,b),_OB(c_m98R,b),_OB(x_m98R,b),_OB(c_t10L,b),_OB(c_t10R,b),_OB(AR8,b),_OB(AL8,b),_OB(ER12,b),_OB(EL12,b),_OB(rhs14,b)
#define _W15OA(b) _W15OP(b),_OB(dba1,b),_OB(dba2,b),_OB(u_const,b),_OB(outer_dw,b)
#define _OM0(b,c) bool_pre15_make_wb0(_W15OA(b),c)
#define _OM1(b,c) bool_pre15_make_wb1_c(_W15OA(b),c)
#define _OM1W(b,c) bool_pre15_make_wb1(_W15OA(b),c)
#define _OMR(b,c) bool_pre15_make_p0_rt(_W15OA(b),c)
#define _OMT(b,c,w) bool_pre15_make_rt(_W15OA(b),c,w)
#define _OK1(b,c) bool_car15_p1(_W15OA(b),c)
#define _OMP(b,c,wb) bool_pre15_make_p1(_W15OP(b),c,wb)
#define _W14D(b) LOCAL_NOINLINE void w14_b##b##_k1(pk6_t pk);
#define _PDK(b) LOCAL_NOINLINE void p1_w15_b##b##_p0_k1(u32 w15,c10_t c,pk6_t pk,sm7_t sm);
#define _PDM2(b) LOCAL_NOINLINE void p1_w15_b##b##_p0_km2(u32 w15,c10_t c,pk6_t pk0,sm7_t sm0,pk6_t pk1,sm7_t sm1);
#define _PDM3(b) LOCAL_NOINLINE void p1_w15_b##b##_p0_km3(u32 w15,c10_t c,pk6_t pk0,sm7_t sm0,pk6_t pk1,sm7_t sm1,pk6_t pk2,sm7_t sm2);
#define _PDG(b) LOCAL_NOINLINE void p1_w15_b##b##_p0_km_ge4(u32 w15,u8 cnt);
#define _PP1(b) LOCAL_NOINLINE void p1_w15_b##b##_p1(u32 w15,c14_t c,pk6_t pk,sm7_t sm);
#define _PP2(b) LOCAL_NOINLINE void p1_w15_b##b##_p1_km2(u32 w15,c14_t c,pk6_t pk0,sm7_t sm0,pk6_t pk1,sm7_t sm1);
#define _PPG(b) LOCAL_NOINLINE void p1_w15_b##b##_p1_km_ge4(u32 w15,u8 cnt);
#define _PD(b) _PDK(b)_PDM2(b)_PDM3(b)_PDG(b)_PP1(b)_PP2(b)_PPG(b)
#define _U2(x) x##u
#define _U(x) _U2(x)
#define _O0(b) g_p1_out0[_U(b)]
#define _O1(b) g_p1_out1[_U(b)]
#define _V0(b) g_p1_ov0[_U(b)]
#define _V1(b) g_p1_ov1[_U(b)]
#define _PSB(b) g_p1_ps_b[_U(b)]
#define _OFB(b) g_p1_ovf_b[_U(b)]
#define _TOV(b) g_p1_tmp_ov[_U(b)]
#define _IOV(b) g_p1_in_ov[_U(b)]
#define _C10(b) g_p1_c10_b[_U(b)]
#define _C14(b) g_p1_c14_b[_U(b)]
#define _SM(x) ((sm7_t){x})
#define _SMP(x) ((sm7_t){((b1)(x))})
#define _EQ(a) pk6_eq(a,np)
#define _LB(F,E,B) g_w15_b1.F##_##B=(b1)((E>>B##u)&1u)
#define _LBP(F,E,B) g_w15_b1.F##_##B=((b1)((E>>B##u)&1u))
#define _L6H(F,E,D,S) g_w15_b1.F##_##D=(b1)((E>>S##u)&1u)
#define _L6HP(F,E,D,S) g_w15_b1.F##_##D=((b1)((E>>S##u)&1u))
#define _LB6(F,E) _L6H(F,E,26,0);_L6H(F,E,27,1);_L6H(F,E,28,2);_L6H(F,E,29,3);_L6H(F,E,30,4);_L6H(F,E,31,5);
#define _LBP6(F,E) _L6HP(F,E,26,0);_L6HP(F,E,27,1);_L6HP(F,E,28,2);_L6HP(F,E,29,3);_L6HP(F,E,30,4);_L6HP(F,E,31,5);
#define _LB20(F,E) _LB(F,E,6);_LB(F,E,7);_LB(F,E,8);_LB(F,E,9);_LB(F,E,10);_LB(F,E,11);_LB(F,E,12);_LB(F,E,13);_LB(F,E,14);_LB(F,E,15);_LB(F,E,16);_LB(F,E,17);_LB(F,E,18);_LB(F,E,19);_LB(F,E,20);_LB(F,E,21);_LB(F,E,22);_LB(F,E,23);_LB(F,E,24);_LB(F,E,25);
#define _LBP20(F,E) _LBP(F,E,6);_LBP(F,E,7);_LBP(F,E,8);_LBP(F,E,9);_LBP(F,E,10);_LBP(F,E,11);_LBP(F,E,12);_LBP(F,E,13);_LBP(F,E,14);_LBP(F,E,15);_LBP(F,E,16);_LBP(F,E,17);_LBP(F,E,18);_LBP(F,E,19);_LBP(F,E,20);_LBP(F,E,21);_LBP(F,E,22);_LBP(F,E,23);_LBP(F,E,24);_LBP(F,E,25);
#define _LB26(F,E) _LB20(F,E) _LB(F,E,26);_LB(F,E,27);_LB(F,E,28);_LB(F,E,29);_LB(F,E,30);_LB(F,E,31);
#define _LBP26(F,E) _LBP20(F,E) _LBP(F,E,26);_LBP(F,E,27);_LBP(F,E,28);_LBP(F,E,29);_LBP(F,E,30);_LBP(F,E,31);
#define _LV(F,V,B) g_w15_b1.F##_##B=V##_##B
#define _LV26(F,V) _LV(F,V,6);_LV(F,V,7);_LV(F,V,8);_LV(F,V,9);_LV(F,V,10);_LV(F,V,11);_LV(F,V,12);_LV(F,V,13);_LV(F,V,14);_LV(F,V,15);_LV(F,V,16);_LV(F,V,17);_LV(F,V,18);_LV(F,V,19);_LV(F,V,20);_LV(F,V,21);_LV(F,V,22);_LV(F,V,23);_LV(F,V,24);_LV(F,V,25);_LV(F,V,26);_LV(F,V,27);_LV(F,V,28);_LV(F,V,29);_LV(F,V,30);_LV(F,V,31);
#define _P26(F) &g_w15_b1.F##_6,&g_w15_b1.F##_7,&g_w15_b1.F##_8,&g_w15_b1.F##_9,&g_w15_b1.F##_10,&g_w15_b1.F##_11,&g_w15_b1.F##_12,&g_w15_b1.F##_13,&g_w15_b1.F##_14,&g_w15_b1.F##_15,&g_w15_b1.F##_16,&g_w15_b1.F##_17,&g_w15_b1.F##_18,&g_w15_b1.F##_19,&g_w15_b1.F##_20,&g_w15_b1.F##_21,&g_w15_b1.F##_22,&g_w15_b1.F##_23,&g_w15_b1.F##_24,&g_w15_b1.F##_25,&g_w15_b1.F##_26,&g_w15_b1.F##_27,&g_w15_b1.F##_28,&g_w15_b1.F##_29,&g_w15_b1.F##_30,&g_w15_b1.F##_31
#define _K26(F,b) ((u32)g_w15_b1.F##_##b<<b##u)
#define _PK26(F) _K26(F,6)|_K26(F,7)|_K26(F,8)|_K26(F,9)|_K26(F,10)|_K26(F,11)|_K26(F,12)|_K26(F,13)|_K26(F,14)|_K26(F,15)|_K26(F,16)|_K26(F,17)|_K26(F,18)|_K26(F,19)|_K26(F,20)|_K26(F,21)|_K26(F,22)|_K26(F,23)|_K26(F,24)|_K26(F,25)|_K26(F,26)|_K26(F,27)|_K26(F,28)|_K26(F,29)|_K26(F,30)|_K26(F,31)
#define _KW(k) ((u32)g_w14_w.b##k<<k##u)
#define _PKW14 (u32)g_w14_w.b0|_KW(1)|_KW(2)|_KW(3)|_KW(4)|_KW(5)|_KW(6)|_KW(7)|_KW(8)|_KW(9)|_KW(10)|_KW(11)|_KW(12)|_KW(13)|_KW(14)|_KW(15)|_KW(16)|_KW(17)|_KW(18)|_KW(19)|_KW(20)|_KW(21)|_KW(22)|_KW(23)|_KW(24)|_KW(25)|_KW(26)|_KW(27)|_KW(28)|_KW(29)|_KW(30)
#define _Y26D b1*y6,b1*y7,b1*y8,b1*y9,b1*y10,b1*y11,b1*y12,b1*y13,b1*y14,b1*y15,b1*y16,b1*y17,b1*y18,b1*y19,b1*y20,b1*y21,b1*y22,b1*y23,b1*y24,b1*y25,b1*y26,b1*y27,b1*y28,b1*y29,b1*y30,b1*y31
#define _LO10(i,a1,a2,a3,b1s,b2s,b3s,c1,c2,c3,d1,d2,d3) b1 s1w_##i=_B(w38,a1)^_B(w38,a2)^_B(w38,a3);b1 s0w_##i=_B(w25,b1s)^_B(w25,b2s)^_B(w25,b3s);b1 s1e_##i=_B(e,c1)^_B(e,c2)^_B(e,c3);b1 s0a_##i=_B(a,d1)^_B(a,d2)^_B(a,d3);b1 ch_##i=_B(g,i)^(_B(e,i)&(_B(f,i)^_B(g,i)));b1 mj_##i=_B(b,i)^((_B(a,i)^_B(b,i))&_B(x_prev,i));b1 w33_##i=_B(w33,i);b1 w24_##i=_B(w24,i);b1 h_##i=_B(h,i);
#define _W14B(B,BN) LOCAL_NOINLINE void w14_b##B##_k1(pk6_t pk){b1 a1m=_B(g_w14_eq.a1m,B),a1x=_B(g_w14_eq.a1x,B);b1 a2m=_B(g_w14_eq.a2m,B),a2x=_B(g_w14_eq.a2x,B);b1 e1c=_B(g_w14_eq.e1c,B),e1e=_B(g_w14_eq.e1e,B);b1 e2c=_B(g_w14_eq.e2c,B),e2e=_B(g_w14_eq.e2e,B);b1 ba1=_B(g_w14_eq.ba1,B),ba2=_B(g_w14_eq.ba2,B);b1 be1=_B(g_w14_eq.be1,B),be2=_B(g_w14_eq.be2,B);b1 nr=_B(g_w14_eq.nr,B);b1 fx=_B(g_w14_eq.fx,B),uv=_B(g_w14_eq.uvv,B);b1 n0=(b1)(!fx|!uv),n1=(b1)(!fx|uv);b1 s_a1=pk.ca1^ba1,s_a2=pk.ca2^ba2,s_e1=pk.ce1^be1,s_e2=pk.ce2^be2;b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2);b1 nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,s2=t2^nr;b1 ok0=n0&(pk.q0^s2);b1 du=a1x^a2x^e1e^e2e;b1 ok1=n1&((pk.q0^s2)^du);if(ok0){pk6_t p0;b1 nq1,nq0;bool_next_q(pk.q1,A0,B0,nC0,nD0,nr,t1,s1,t2,&nq1,&nq0);p0.q1=nq1;p0.q0=nq0;p0.ca1=pk.ca1&ba1;p0.ca2=pk.ca2&ba2;p0.ce1=pk.ce1&be1;p0.ce2=pk.ce2&be2;g_w14_w.b##B=1;w14_b##BN##_k1(p0);}if(ok1){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,u2=v1^nD1,nq1,nq0;pk6_t p1;bool_next_q(pk.q1,A1,B1,nC1,nD1,nr,u1,v1,u2,&nq1,&nq0);p1.q1=nq1;p1.q0=nq0;p1.ca1=pk.ca1|ba1;p1.ca2=pk.ca2|ba2;p1.ce1=pk.ce1|be1;p1.ce2=pk.ce2|be2;g_w14_w.b##B=0;w14_b##BN##_k1(p1);}}
#define _DP0(BN,BI,OUT,OV,W,NC) if(OUT[BI].cnt==1u)p1_w15_b##BN##_p0_k1(W,NC,OUT[BI].pk[0],OUT[BI].sm[0]);else if(OUT[BI].cnt==2u)p1_w15_b##BN##_p0_km2(W,NC,OUT[BI].pk[0],OUT[BI].sm[0],OUT[BI].pk[1],OUT[BI].sm[1]);else{if(OUT[BI].cnt==6u){for(u32 _s=0u;_s<1u;_s++)g_p1_ovf_b[_U(BN)][_s]=OV[BI][_s];}else g_p1_ps_b[_U(BN)]=OUT[BI];g_p1_c10_b[_U(BN)]=NC;p1_w15_b##BN##_p0_km_ge4(W,OUT[BI].cnt);}
#define _DP1(BN,BI,OUT,OV,W,NC) if(OUT[BI].cnt==1u)p1_w15_b##BN##_p1(W,NC,OUT[BI].pk[0],OUT[BI].sm[0]);else if(OUT[BI].cnt==2u)p1_w15_b##BN##_p1_km2(W,NC,OUT[BI].pk[0],OUT[BI].sm[0],OUT[BI].pk[1],OUT[BI].sm[1]);else{if(OUT[BI].cnt==6u){for(u32 _s=0u;_s<1u;_s++)g_p1_ovf_b[_U(BN)][_s]=OV[BI][_s];}else g_p1_ps_b[_U(BN)]=OUT[BI];g_p1_c14_b[_U(BN)]=NC;p1_w15_b##BN##_p1_km_ge4(W,OUT[BI].cnt);}
#define _PS1(K,BI,SM) g_p1_out##K[BI].pk[0]=np;g_p1_out##K[BI].sm[0]=_SM(SM);o##K##_h1=1;
#define _PS2(K,BI,SM,OR0) if(!o##K##_h1){g_p1_out##K[BI].pk[0]=np;g_p1_out##K[BI].sm[0]=_SM(SM);o##K##_h1=1;}else if(pk6_eq(g_p1_out##K[BI].pk[0],np)){OR0}else{g_p1_out##K[BI].pk[1]=np;g_p1_out##K[BI].sm[1]=_SM(SM);o##K##_h2=1;}
#define _PS4(K,BI,SM,OR0,OR1,OR2) if(!o##K##_h1){g_p1_out##K[BI].pk[0]=np;g_p1_out##K[BI].sm[0]=_SM(SM);o##K##_h1=1;}else if(pk6_eq(g_p1_out##K[BI].pk[0],np)){OR0}else if(!o##K##_h2){g_p1_out##K[BI].pk[1]=np;g_p1_out##K[BI].sm[1]=_SM(SM);o##K##_h2=1;}else if(pk6_eq(g_p1_out##K[BI].pk[1],np)){OR1}else if(!o##K##_h3){g_p1_out##K[BI].pk[2]=np;g_p1_out##K[BI].sm[2]=_SM(SM);o##K##_h3=1;}else if(pk6_eq(g_p1_out##K[BI].pk[2],np)){OR2}else{g_p1_out##K[BI].pk[3]=np;g_p1_out##K[BI].sm[3]=_SM(SM);o##K##_h4=1;}
#define _EKM4(K,CF,P,BN,BI,W) if(o##K##_h1){c10_t nc##K=CF(&P,c);if(o##K##_h4){g_p1_ps_b[_U(BN)]=g_p1_out##K[BI];g_p1_ps_b[_U(BN)].cnt=4u;g_p1_c10_b[_U(BN)]=nc##K;p1_w15_b##BN##_p0_km_ge4(W,4u);}else if(o##K##_h3){g_p1_ps_b[_U(BN)]=g_p1_out##K[BI];g_p1_ps_b[_U(BN)].cnt=3u;g_p1_c10_b[_U(BN)]=nc##K;p1_w15_b##BN##_p0_km_ge4(W,3u);}else if(o##K##_h2)p1_w15_b##BN##_p0_km2(W,nc##K,g_p1_out##K[BI].pk[0],g_p1_out##K[BI].sm[0],g_p1_out##K[BI].pk[1],g_p1_out##K[BI].sm[1]);else p1_w15_b##BN##_p0_k1(W,nc##K,g_p1_out##K[BI].pk[0],g_p1_out##K[BI].sm[0]);}
#define _S0(P) b1 a1m=P.ar8&P.ar7,a1x=P.ar8^P.ar7;b1 a2m=P.al8&P.al7,a2x=P.al8^P.al7;b1 e1c=P.er12&P.er11,e1e=(b1)!P.er12;b1 e2c=P.el12&P.el11,e2e=(b1)!P.el12;
#define _KDW(P) b1 dw_b=P.odw^(P.ba1^P.ba2)^(P.ar7&P.dba1)^(P.al7&P.dba2);b1 du=P.ar7^P.al7^P.uc;b1 ba1_1=P.ba1^P.dba1,ba2_1=P.ba2^P.dba2,be1_1=P.be1^P.mchR,be2_1=P.be2^P.mchL;b1 a1m1=P.ar8&((b1)!P.ar7),a1x1=(b1)!a1x,a2m1=P.al8&((b1)!P.al7),a2x1=(b1)!a2x;b1 e1c1=P.er12&((b1)!P.er11),e2c1=P.el12&((b1)!P.el11);
#define _SA0(P) b1 s_a1=pk.ca1^P.ba1,s_a2=pk.ca2^P.ba2,s_e1=pk.ce1^P.be1,s_e2=pk.ce2^P.be2;
#define _SA1() b1 r_a1=pk.ca1^ba1_1,r_a2=pk.ca2^ba2_1,r_e1=pk.ce1^be1_1,r_e2=pk.ce2^be2_1;
#define _AB0() b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2),nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));
#define _XY0() b1 X0=a1m1^(a1x1&r_a1),Y0=e2c1^(e2e&r_e2),nZ0=(b1)!(a2m1^(a2x1&r_a2)),nW0=(b1)!(e1c1^(e1e&r_e1));
#define _AB1() b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,u2=v1^nD1;
#define _AB1Q() b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,u2=v1^nD1,nq1,nq0;
#define _XY1() b1 X1=X0^a1x1,Y1=Y0^e2e,nZ1=nZ0^a2x1,nW1=nW0^e1e,v1=X1^Y1,z1=v1^nZ1,v2=z1^nW1;
#define _XY1Q() b1 X1=X0^a1x1,Y1=Y0^e2e,nZ1=nZ0^a2x1,nW1=nW0^e1e,v1=X1^Y1,z1=v1^nZ1,v2=z1^nW1,nq1,nq0;
#define _T0(P) b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,s2=t2^P.nr;
#define _T0P(P) b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,s2=t2^P.nr,p00=pk.q0^s2,p10=p00^dw;
#define _T1P(P) b1 w1=X0^Y0,x1=w1^nZ0,w2=x1^nW0,x2=w2^P.nr,p01=pk.q0^x2,p11=p01^dw;
#define _T1() b1 w1=X0^Y0,x1=w1^nZ0,w2=x1^nW0;
#define _NXT(Q,A,B,C,D,NR,T1,S1,T2,OP,BA1,BA2,BE1,BE2) bool_next_q(pk.q1,A,B,C,D,NR,T1,S1,T2,&nq1,&nq0);Q.q1=nq1;Q.q0=nq0;Q.ca1=pk.ca1 OP BA1;Q.ca2=pk.ca2 OP BA2;Q.ce1=pk.ce1 OP BE1;Q.ce2=pk.ce2 OP BE2;
#define _UNP(OV,OUT,TMP) p1_ovf_unpack(OV,&OUT,TMP);
#define _PI(B) c14_t c=g_p1_c14_b[_U(B)];if(!(c.c10|c.c11|c.c12|c.c13)){g_p1_c10_b[_U(B)]=c14_to_c10(c);p1_w15_b##B##_p0_km_ge4(w15,cnt);return;}
#define _PST1(B) if(!(c.c10|c.c11|c.c12|c.c13)){p1_w15_b##B##_p0_k1(w15,c14_to_c10(c),pk,sm);return;}g_p1_ps_b[_U(B)].cnt=1u;g_p1_ps_b[_U(B)].pk[0]=pk;g_p1_ps_b[_U(B)].sm[0]=sm;g_p1_c14_b[_U(B)]=c;p1_w15_b##B##_p1_km_ge4(w15,1u);
#define _PST2(B) if(!(c.c10|c.c11|c.c12|c.c13)){p1_w15_b##B##_p0_km2(w15,c14_to_c10(c),pk0,sm0,pk1,sm1);return;}g_p1_ps_b[_U(B)].cnt=2u;g_p1_ps_b[_U(B)].pk[0]=pk0;g_p1_ps_b[_U(B)].sm[0]=sm0;g_p1_ps_b[_U(B)].pk[1]=pk1;g_p1_ps_b[_U(B)].sm[1]=sm1;g_p1_c14_b[_U(B)]=c;p1_w15_b##B##_p1_km_ge4(w15,2u);
#define _CPIN(B) for(u32 s=0u;s<1u;s++)g_p1_in_ov[_U(B)][s]=g_p1_ovf_b[_U(B)][s];
#define _OVP1(B,FX,UV) if(cnt==6u){p1_ovf_step_b(&p,g_p1_in_ov[_U(B)],g_p1_ov0[_U(B)],FX,UV);u64 uni=0ULL;for(u32 s=0u;s<1u;s++)uni|=g_p1_ov0[_U(B)][s];
#define _OVP0(B,F0,U0,F1,U1) p1_ovf_step_b(&p0,g_p1_ovf_b[_U(B)],g_p1_ov0[_U(B)],F0,U0);p1_ovf_step_b(&p1,g_p1_ovf_b[_U(B)],g_p1_ov1[_U(B)],F1,U1);u64 u0m=0ULL,u1m=0ULL;for(u32 s=0u;s<1u;s++){u0m|=g_p1_ov0[_U(B)][s];u1m|=g_p1_ov1[_U(B)][s];}
#define _FL(B) for(u32 i=0u;i<cnt;i++){pk6_t pk=g_p1_ps_b[_U(B)].pk[i];sm7_t sm=g_p1_ps_b[_U(B)].sm[i];
#define _PP(K,B,SM) ps_push_b1(&g_p1_out##K[_U(B)],np,_SM(SM),g_p1_ov##K[_U(B)]);
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef _Bool b1;
#ifndef LOCAL_NOINLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
static u32 g_pre_dk,g_pre_s0_dk,g_pre_s1_dk;
static u32 g_pre_ring_ca,g_pre_ring_ce,g_pre_ring_apm;
static u32 g_pre_core_xa,g_pre_core_me4,g_pre_core_ve4;
static u32 g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20;
static u32 g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_e2_19;
static u32 g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg_m0,g_pre_cg_m1,g_pre_cg_m2,g_pre_cg_m3,g_pre_cg_m4,g_pre_cg_m5;
static u32 g_pre_cg_v0,g_pre_cg_v1,g_pre_cg_v2,g_pre_cg_v3,g_pre_cg_v4,g_pre_cg_v5;
static u32 g_pre_fm0,g_pre_fm1,g_pre_fm2,g_pre_fm3,g_pre_fm4,g_pre_fm5;
static u32 g_pre_k20_free;
static u32 g_pre_d14_0,g_pre_d14_s0,g_pre_d14_s1,g_pre_d14_s2;
static u32 g_pre_k32_d13_0,g_pre_k32_d13_x0,g_pre_k32_d13_x1,g_pre_k32_d13_x2,g_pre_k32_d13_x3,g_pre_k32_d13_x4;
static u32 g_pre_k32_fb_0,g_pre_k32_fb_x0,g_pre_k32_fb_x1,g_pre_k32_fb_x2,g_pre_k32_fb_x3,g_pre_k32_fb_x4;
static u32 g_pre_uvv0,g_pre_uvv_x0,g_pre_uvv_x1,g_pre_uvv_x2;
static u32 g_pre_d12_mag0,g_pre_d12_b0,g_pre_d12_b1;
static u32 g_pre_w17_hi_base,g_pre_w17_hi_x0,g_pre_w17_hi_x1;
static u32 g_pre_w17_lo0,g_pre_w17_lo1,g_pre_w17_lo2,g_pre_w17_lo3;
static u32 g_pre_x14_c1,g_pre_x13_f;
static u32 g_pre_f13_grp_dx,g_pre_f13_xmid,g_pre_f13_xhi_n,g_pre_f13_xhi_p;
static u32 g_pre_w15_v0,g_pre_w15_v6,g_pre_w15_v8,g_pre_w15_v10,g_pre_w15_v12,g_pre_w15_v13,g_pre_w15_v24b;
static u32 g_pre_dw14_tbl[8],g_pre_dw5_tbl[8],g_pre_f14_uvv_tbl[8];
static u32 g_pre_dw12_tbl[8],g_pre_w17_tbl[8];
static u32 g_pre_dw13_tbl[32],g_pre_f13_base_tbl[32];
static u32 g_pre_d14_off_hi[8];
#define B31_DK        g_pre_dk
#define S0_DK         g_pre_s0_dk
#define RING_CA       g_pre_ring_ca
#define RING_CE       g_pre_ring_ce
#define RING_APM      g_pre_ring_apm
#define CORE_XA       g_pre_core_xa
#define CORE_ME4      g_pre_core_me4
#define CORE_VE4      g_pre_core_ve4
#define CORE_M_A19    g_pre_core_m_a19
#define CORE_A1_19    g_pre_core_a1_19
#define CORE_A2_19    g_pre_core_a2_19
#define CORE_M_E20    g_pre_core_m_e20
#define CORE_E1_20    g_pre_core_e1_20
#define CORE_E2_20    g_pre_core_e2_20
#define CORE_M_E19    g_pre_core_m_e19
#define CORE_E1_19    g_pre_core_e1_19
#define CORE_E2_19    g_pre_core_e2_19
#define CORE_DE18     g_pre_core_de18
#define CORE_DE18_XOR g_pre_core_de18_xor
#define CG_MASK_U0    g_pre_cg_m0
#define CG_VAL_U0     g_pre_cg_v0
#define CG_MASK_U1    g_pre_cg_m1
#define CG_VAL_U1     g_pre_cg_v1
#define CG_MASK_U2    g_pre_cg_m2
#define CG_VAL_U2     g_pre_cg_v2
#define CG_MASK_U3    g_pre_cg_m3
#define CG_VAL_U3     g_pre_cg_v3
#define CG_MASK_U4    g_pre_cg_m4
#define CG_VAL_U4     g_pre_cg_v4
#define CG_MASK_U5    g_pre_cg_m5
#define CG_VAL_U5     g_pre_cg_v5
static u32 g_pre_dw16,g_pre_dw15,g_pre_dw14,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw5;static u32 g_pre_w17_ref,g_pre_w16_l,g_pre_w15_l;static u32 g_pre_dw13_0,g_pre_dw13_1,g_pre_dw13_2,g_pre_dw13_3;static u32 g_pre_f14_c1_fx,g_pre_f14_c1_uvv;static u32 g_pre_f13_b0,g_pre_f13_b1,g_pre_f13_b2,g_pre_f13_b3;static u32 g_pre_f13_g0,g_pre_f13_g1,g_pre_f13_g2,g_pre_f13_g3,g_pre_f13_g4;static u32 g_pre_im0,g_pre_im1,g_pre_im2,g_pre_im3,g_pre_im4,g_pre_im5,g_pre_im6,g_pre_im7;static u32 g_pre_f15_w0;static u32 g_pre_w0x_tbl[8];static u8 g_cur_d14_id=0u;
#define RING_DW16 g_pre_dw16
#define RING_DW15 g_pre_dw15
#define RING_DW14 g_pre_dw14
#define RING_DW12 g_pre_dw12
#define RING_DW11 g_pre_dw11
#define RING_DW10 g_pre_dw10
#define RING_DW5 g_pre_dw5
#define RING_W17_REF g_pre_w17_ref
#define RING_W16_L g_pre_w16_l
#define RING_W15_L g_pre_w15_l
#define RING_DW13 g_pre_dw13_0
#define F14_C0_FX g_pre_f14_c1_fx
#define F14_C0_UVV g_pre_f14_c1_uvv
#define F13_GRAY_G0 g_pre_f13_g0
#define F13_GRAY_G1 g_pre_f13_g1
#define F13_GRAY_G2 g_pre_f13_g2
#define F13_GRAY_G3 g_pre_f13_g3
#define F13_GRAY_G4 g_pre_f13_g4
#define R41_F15_W0 g_pre_f15_w0
#define R41_F14_N_SHEETS 1u
ALWAYS_INLINE u32 mux4_u32(b1 id_b0,b1 id_b1,u32 v0,u32 v1,u32 v2,u32 v3){u32 lo=id_b0?v1:v0;u32 hi=id_b0?v3:v2;return id_b1?hi:lo;}
ALWAYS_INLINE u32 alg_fam0_off_hi(u32 m){
return((m&1u)?g_pre_d14_s0:0u)+((m&2u)?g_pre_d14_s1:0u)+((m&4u)?g_pre_d14_s2:0u);
}
ALWAYS_INLINE u32 alg_fam0_d14(u32 m){
return g_pre_d14_0+(alg_fam0_off_hi(m)<<21u);
}
ALWAYS_INLINE u32 alg_fam0_dw5(u32 m){
return 0u-alg_fam0_d14(m);
}
ALWAYS_INLINE u32 alg_dw13_k(u32 k){
u32 r=g_pre_k32_d13_0;
r^=(k&1u)?g_pre_k32_d13_x0:0u;
r^=(k&2u)?g_pre_k32_d13_x1:0u;
r^=(k&4u)?g_pre_k32_d13_x2:0u;
r^=(k&8u)?g_pre_k32_d13_x3:0u;
r^=(k&16u)?g_pre_k32_d13_x4:0u;
return r;
}
ALWAYS_INLINE u32 alg_f13_base_k(u32 k){
u32 r=g_pre_k32_fb_0;
r^=(k&1u)?g_pre_k32_fb_x0:0u;
r^=(k&2u)?g_pre_k32_fb_x1:0u;
r^=(k&4u)?g_pre_k32_fb_x2:0u;
r^=(k&8u)?g_pre_k32_fb_x3:0u;
r^=(k&16u)?g_pre_k32_fb_x4:0u;
return r;
}
ALWAYS_INLINE u32 alg_f14_uvv(u32 m){
u32 r=g_pre_uvv0;
r^=(m&1u)?g_pre_uvv_x0:0u;
r^=(m&2u)?g_pre_uvv_x1:0u;
r^=(m&4u)?g_pre_uvv_x2:0u;
return r;
}
ALWAYS_INLINE u32 alg_dw12(u32 i){
u32 mag=g_pre_d12_mag0+((i&1u)?g_pre_d12_b0:0u)+((i&2u)?g_pre_d12_b1:0u);
return(i&4u)?mag:(0u-mag);
}
ALWAYS_INLINE u32 alg_w17(u32 i){
if(i&4u){
return g_pre_w17_hi_base^((i&1u)?g_pre_w17_hi_x0:0u)^((i&2u)?g_pre_w17_hi_x1:0u);
}
return mux4_u32((b1)(i&1u),(b1)((i>>1u)&1u),
g_pre_w17_lo0,g_pre_w17_lo1,g_pre_w17_lo2,g_pre_w17_lo3);
}
static u32 g_r14_0=0u;
static u32 g_ce0r_hi_base=0u;
ALWAYS_INLINE u32 alg_r14_k(u32 k){
return g_r14_0+(alg_dw13_k(k)-g_pre_k32_d13_0);
}
ALWAYS_INLINE u16 alg_fam0_ce0r_hi(u32 m){
return(u16)(g_ce0r_hi_base-alg_fam0_off_hi(m));
}
ALWAYS_INLINE u32 alg_fam0_ce0r_w(u32 c_er10_base,u32 m){
return c_er10_base-(alg_fam0_off_hi(m)<<21u);
}
ALWAYS_INLINE u16 alg_fam0_r14_hi(u32 k,u32 m){
return(u16)((alg_r14_k(k)>>21u)-alg_fam0_off_hi(m));
}
ALWAYS_INLINE u32 alg_fam0_r14_w(u32 k,u32 m){
return alg_r14_k(k)-(alg_fam0_off_hi(m)<<21u);
}
ALWAYS_INLINE u32 cur_dw13_k(u32 k){return alg_dw13_k(k);}ALWAYS_INLINE u32 cur_f13_base_k(u32 k){return alg_f13_base_k(k);}ALWAYS_INLINE u32 cur_dw13(b1 b0,b1 b1v){return alg_dw13_k(((u32)b1v<<1u)|(u32)b0);}ALWAYS_INLINE u32 cur_f13_base(b1 b0,b1 b1v){return alg_f13_base_k(((u32)b1v<<1u)|(u32)b0);}
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 4096u
#endif
#ifndef P1_OI_PER_BLK
#define P1_OI_PER_BLK 4096u
#endif
#ifndef P1_CAP_EQ14_OUTER
#define P1_CAP_EQ14_OUTER 4096u
#endif
#ifndef P1_CAP_EQ14_BLK
#define P1_CAP_EQ14_BLK 131072u
#endif
#ifndef P1_CAP_F14_OUTER
#define P1_CAP_F14_OUTER 4096u
#endif
#ifndef P1_CAP_F14_BLK
#define P1_CAP_F14_BLK 65536u
#endif
#ifndef P1_CAP_DFS_OUTER
#define P1_CAP_DFS_OUTER 65536u
#endif
#ifndef P1_CAP_DFS_BLK
#define P1_CAP_DFS_BLK 8000000u
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13 16u
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11 8u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 6u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 1u
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6 2u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u
#endif
#ifndef P1_DFS_ITERS_CALL
#define P1_DFS_ITERS_CALL 4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14 128u
#endif
#ifndef P1_R10_DFS_CAP
#define P1_R10_DFS_CAP 1048576u
#define P1_R10_DFS_ITERS 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R6_MASK
#define P1_R6_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP 16777216u
#define P1_W7_DFS_ITERS 101655296u
#endif
#ifndef P1_FR1_CAP
#define P1_FR1_CAP 4u
#endif
#ifndef P1_FR2_CAP
#define P1_FR2_CAP 16u
#endif
#ifndef P1_FR3_CAP
#define P1_FR3_CAP 32u
#endif
#ifndef P1_FR4_CAP
#define P1_FR4_CAP 64u
#endif
#ifndef P1_FR6_CAP
#define P1_FR6_CAP 128u
#endif
#ifndef R41_FAM0_8X
#define R41_FAM0_8X 1
#endif
#ifndef R41_USE_BATCHER
#define R41_USE_BATCHER 1
#endif
#ifndef R41_USE_QFT_AB
#define R41_USE_QFT_AB 1
#endif
#ifndef R41_FOLD_KM_GE4
#define R41_FOLD_KM_GE4 1
#endif
#ifndef R41_BATCH_B
#define R41_BATCH_B 1024u
#endif
#ifndef R41_CHUNKS_C
#define R41_CHUNKS_C 1u
#endif
#ifndef R41_K_SORT
#define R41_K_SORT 24u
#endif
#ifndef R41_CAP_KEY_HIT
#define R41_CAP_KEY_HIT 5u
#endif
#ifndef R41_P1_W15_EQ14_HOOK
#define R41_P1_W15_EQ14_HOOK(w15_v, sh_v) do { (void)(w15_v); (void)(sh_v); } while (0)
#endif
#ifndef R41_D10_8X
#define R41_D10_8X 1
#endif
#ifndef R41_V10_Z15
#define R41_V10_Z15 23u
#endif
#ifndef R41_V10_K_SORT
#define R41_V10_K_SORT 32u
#endif
#ifndef R41_V10_USE_LOOP
#define R41_V10_USE_LOOP 0u
#endif
#ifndef R41_CE_K_SORT
#define R41_CE_K_SORT 12u
#endif
#ifndef R41_CE_ADJ_M
#define R41_CE_ADJ_M 6u
#endif
#ifndef R41_CE_K_STORE
#define R41_CE_K_STORE 30u
#endif
#ifndef R41_P2_PEEL
#define R41_P2_PEEL 3u
#endif
#ifndef R41_CE_ADJ_EARLY
#define R41_CE_ADJ_EARLY 0u
#endif
#ifndef R41_CE_SORT_COMPACT
#define R41_CE_SORT_COMPACT 1u
#endif
#ifndef R41_KREY_STRIDE
#define R41_KREY_STRIDE 4096u
#endif
#ifndef R41_SEED_PACK_18B
#define R41_SEED_PACK_18B 1
#endif
#ifndef R41_F14_CLOSE_HOOK
#define R41_F14_CLOSE_HOOK(sv_v) do { (void)(sv_v); } while (0)
#endif
#ifndef R41_MAX_CORES
#if R41_USE_BATCHER
#define R41_MAX_CORES 1536u
#else
#define R41_MAX_CORES 256u
#endif
#endif
#ifndef R41_CORE_BANK
#define R41_CORE_BANK 256u
#endif
#ifndef R41_BL_BITS
#define R41_BL_BITS 512u
#endif
#ifndef R41_BL_MASK
#define R41_BL_MASK 511u
#endif
#ifndef R41_BL_STAGES
#define R41_BL_STAGES 20u
#endif
#ifndef R41_HT_BITS
#define R41_HT_BITS 512u
#endif
#ifndef R41_HT_MASK
#define R41_HT_MASK 511u
#endif
#ifndef R41_CAP_BL_SURV
#define R41_CAP_BL_SURV 96u
#endif
#ifndef R41_CAP_A40
#if R41_USE_BATCHER
#define R41_CAP_A40 4u
#else
#define R41_CAP_A40 32u
#endif
#endif
#ifndef R41_CAP_F5_F16
#define R41_CAP_F5_F16 2u
#endif
#ifndef R41_CAP_G1
#define R41_CAP_G1 2u
#endif
#if !R41_USE_BATCHER
_Static_assert(R41_MAX_CORES<R41_HT_BITS,"HT must retain at least 1 empty slot");
#endif
_Static_assert(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x00000000000041aaULL
#define P1_G_WIN_LO 0x8b6fdcfcc8000000ULL
#endif
#ifndef R41_G_WIN_HI
#define R41_G_WIN_HI 0x0000005a668273d1ULL
#define R41_G_WIN_LO 0x5dd0000000000000ULL
#endif
static const u32 SHA256_IV[8]={0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u};static const u32 SHA256_K41[41]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,0xa2bfe8a1u};ALWAYS_INLINE u32 rr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}ALWAYS_INLINE u32 rl32(u32 x,u32 n){return(x<<n)|(x>>(32u-n));}ALWAYS_INLINE u64 rl64(u64 x,u32 n){return(x<<n)|(x>>(64u-n));}ALWAYS_INLINE u32 S0(u32 x){return rr32(x,2u)^rr32(x,13u)^rr32(x,22u);}ALWAYS_INLINE u32 S1(u32 x){return rr32(x,6u)^rr32(x,11u)^rr32(x,25u);}ALWAYS_INLINE u32 s0(u32 x){return rr32(x,7u)^rr32(x,18u)^(x>>3u);}ALWAYS_INLINE u32 s1(u32 x){return rr32(x,17u)^rr32(x,19u)^(x>>10u);}ALWAYS_INLINE u32 CH(u32 x,u32 y,u32 z){return z^(x&(y^z));}ALWAYS_INLINE u32 MAJ(u32 x,u32 y,u32 z){return(x&y)^(x&z)^(y&z);}ALWAYS_INLINE u32 ds0_add(u32 x,u32 d){return s0(x+d)-s0(x);}ALWAYS_INLINE u32 ds1_add(u32 x,u32 d){return s1(x+d)-s1(x);}ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}typedef struct{u32 w[8];}state8_t;typedef struct{u32 w[16];}blk16_t;LOCAL_NOINLINE state8_t compress41_reg(state8_t cv,blk16_t m){u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3];u32 w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11];u32 w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3],e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K41[0]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K41[1]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K41[2]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K41[3]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K41[4]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K41[5]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K41[6]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K41[7]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K41[8]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K41[9]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K41[10]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K41[11]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K41[12]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K41[13]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K41[14]);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K41[15]);
#define R41_CS(rk, wt, wm2, wm7, wm15, wm16) do { \
wt=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wt,SHA256_K41[(rk)]);\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;R41_CS(16,w16,w14,w9,w1,w0);R41_CS(17,w17,w15,w10,w2,w1);R41_CS(18,w18,w16,w11,w3,w2);R41_CS(19,w19,w17,w12,w4,w3);R41_CS(20,w20,w18,w13,w5,w4);R41_CS(21,w21,w19,w14,w6,w5);R41_CS(22,w22,w20,w15,w7,w6);R41_CS(23,w23,w21,w16,w8,w7);R41_CS(24,w24,w22,w17,w9,w8);R41_CS(25,w25,w23,w18,w10,w9);R41_CS(26,w26,w24,w19,w11,w10);R41_CS(27,w27,w25,w20,w12,w11);R41_CS(28,w28,w26,w21,w13,w12);R41_CS(29,w29,w27,w22,w14,w13);R41_CS(30,w30,w28,w23,w15,w14);R41_CS(31,w31,w29,w24,w16,w15);R41_CS(32,w32,w30,w25,w17,w16);R41_CS(33,w33,w31,w26,w18,w17);R41_CS(34,w34,w32,w27,w19,w18);R41_CS(35,w35,w33,w28,w20,w19);R41_CS(36,w36,w34,w29,w21,w20);R41_CS(37,w37,w35,w30,w22,w21);R41_CS(38,w38,w36,w31,w23,w22);R41_CS(39,w39,w37,w32,w24,w23);R41_CS(40,w40,w38,w33,w25,w24);
#undef R41_CS
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}static u32 g_coin0,g_coin1,g_coin2,g_coin3,g_coin4,g_coin5,g_coin6,g_coin7;static u32 g_p1_ctr0,g_p1_ctr1,g_p1_ctr2;static u32 g_f13_ctr0,g_f13_ctr1,g_f13_ctr2;typedef struct{u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3;u32 k0,k1,k2,k3,v0,v1,v2,v3;}krey32_t;ALWAYS_INLINE u32 bitrev32_c(u32 x){x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);return(x<<16u)|(x>>16u);}ALWAYS_INLINE u32 krey32_step(krey32_t*s){u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;return z;}LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;for(u32 r=0u;r<36u;r++)(void)krey32_step(&s);return s;}static u32 g_kz0,g_kz1,g_kz2,g_kz3;static krey32_t g_p1_krey;static u32 g_p1_krey_age;static b1 g_p1_krey_inited;
static u32 g_cur_s_ctr0=0u,g_cur_s_ctr1=0u,g_cur_s_ctr2=0u,g_cur_s_age=0u;
static u32 g_p1_blk_ctr0=0u,g_p1_blk_ctr1=0u,g_p1_blk_ctr2=0u;
LOCAL_NOINLINE void krey32_draw_128(u32 vw0,u32 vw1,u32 vw2,u32 vw3){krey32_t s=krey32_init_val(g_coin0,g_coin1,g_coin2,g_coin3,vw0,vw1,vw2,vw3);g_kz0=krey32_step(&s);g_kz1=krey32_step(&s);g_kz2=krey32_step(&s);g_kz3=krey32_step(&s);}
LOCAL_NOINLINE void krey32_draw_128_stream(void){if(!g_p1_krey_inited||g_p1_krey_age>=R41_KREY_STRIDE){g_p1_blk_ctr0=g_p1_ctr0;g_p1_blk_ctr1=g_p1_ctr1;g_p1_blk_ctr2=g_p1_ctr2;g_p1_krey=krey32_init_val(g_coin0,g_coin1,g_coin2,g_coin3,g_coin4^g_p1_ctr0,g_coin5^g_p1_ctr1,g_coin6^g_p1_ctr2,g_coin7);g_p1_ctr0++;if(g_p1_ctr0==0u){g_p1_ctr1++;if(g_p1_ctr1==0u)g_p1_ctr2++;}g_p1_krey_age=0u;g_p1_krey_inited=1;}g_cur_s_ctr0=g_p1_blk_ctr0;g_cur_s_ctr1=g_p1_blk_ctr1;g_cur_s_ctr2=g_p1_blk_ctr2;g_cur_s_age=g_p1_krey_age;g_kz0=krey32_step(&g_p1_krey);g_kz1=krey32_step(&g_p1_krey);g_kz2=krey32_step(&g_p1_krey);g_kz3=krey32_step(&g_p1_krey);g_p1_krey_age++;}
ALWAYS_INLINE void p1_unpack_outer_kz(u32 kz0,u32 kz1,u32 kz2,u32 kz3,u32*o_u0,u32*o_u1,u32*o_u2,u32*o_u3,u32*o_u4b,u32*o_u5){
u32 kz[4]={kz0,kz1,kz2,kz3};
u32 fm[6]={g_pre_fm0,g_pre_fm1,g_pre_fm2,g_pre_fm3,g_pre_fm4,g_pre_fm5};
u32 out[6]={0u,0u,0u,0u,0u,0u};
u32 src=0u;
for(u32 i=0u;i<6u;i++){
u32 m=fm[i];
while(m){
u32 lsb=m&(0u-m);
if(src<123u&&((kz[src>>5u]>>(src&31u))&1u))out[i]|=lsb;
src++;
m^=lsb;
}
}
*o_u0=out[0];*o_u1=out[1];*o_u2=out[2];*o_u3=out[3];*o_u4b=out[4];
*o_u5=out[5];
}
#define _aa u32 a16_0,u32 e16_0,u32 k19_0,u32 bS1,u32 bS0,u32 bCH,u32 bMJ,
#define _ab u32 f15,u32 exf,u32 axb,u32 e17_0,u32 a17_0,
#define _ac u32*oa16,u32*oe16,u32*ok19,u32*oe17,u32*oa17){
#define _ad else if(b==21u){b1 r=(b1)(b12^m1^m2^id0);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
#define _ae u32 _xn,_mj=r41_v10_maj_x(a,b,xab,&_xn);xab=_xn;
#define _af u32 _na=r41_v10_add3v(_t1,r41_v10_S0(a),_mj);
#define _ag h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_na;}
#define _ah u32 g165=((e16_0>>31u)&1u)^g158;u32 g166=((bS1>>5u)&1u)^g164;u32 g167=((bS1>>19u)&1u)^g164;u32 g168=((bS1>>24u)&1u)^g164;
#define _ai u32 g169=((bS1>>6u)&1u)^g165;u32 g170=((bS1>>20u)&1u)^g165;u32 g171=((bS1>>25u)&1u)^g165;u32 g172=((bS0>>8u)&1u)^g162;
#define _aj u32 g173=((bS0>>17u)&1u)^g162;u32 g174=((bS0>>28u)&1u)^g162;u32 g175=((bS0>>9u)&1u)^g163;u32 g176=((bS0>>18u)&1u)^g163;
#define _ak u32 g181=((f15>>30u)&1u)^g180;u32 g182=((exf>>31u)&1u)&g158;u32 g183=((f15>>31u)&1u)^g182;u32 g184=(((a16_0>>29u)&1u)^1u)&((axb>>29u)&1u);
#define _al u32 g189=(((bS1>>4u)&1u)^1u)&((e17_0>>5u)&1u);u32 g190=g166&g187;u32 g191=g189|g190;u32 g192=(((bS1>>5u)&1u)^1u)^((e17_0>>4u)&1u);
#define _am u32 g193=g188^g192;u32 g194=(((bS1>>5u)&1u)^1u)&((e17_0>>4u)&1u);u32 g195=g188&g192;u32 g196=g194|g195;
#define _an u32 g197=((e17_0>>6u)&1u)^g169;u32 g198=(((bS1>>6u)&1u)^1u)^g197;u32 g199=((e17_0>>6u)&1u)&g169;u32 g200=(((bS1>>6u)&1u)^1u)&g197;
#define _ao u32 g201=g199|g200;u32 g202=g191^g196;u32 g203=g198^g202;u32 g204=g191&g196;
#define _ap u32 g205=g198&g202;u32 g206=g204|g205;u32 g207=((e17_0>>7u)&1u)^g201;u32 g208=((e17_0>>7u)&1u)|g201;
#define _aq u32 g209=g206^(g207^1u);u32 g210=g206&(g207^1u);u32 g211=((e17_0>>8u)&1u)^g208;u32 g212=((e17_0>>8u)&1u)|g208;
#define _ar u32 g213=g210^(g211^1u);u32 g214=g210&(g211^1u);u32 g215=((e17_0>>9u)&1u)^g212;u32 g216=((e17_0>>9u)&1u)|g212;
#define _as u32 g217=g214^(g215^1u);u32 g218=g214&(g215^1u);u32 g219=((e17_0>>10u)&1u)^g216;u32 g220=((e17_0>>10u)&1u)|g216;
#define _at u32 g221=g218^(g219^1u);u32 g222=g218&(g219^1u);u32 g223=((e17_0>>11u)&1u)^g220;u32 g224=((e17_0>>11u)&1u)|g220;
#define _au u32 g225=g222^(g223^1u);u32 g226=g222&(g223^1u);u32 g227=((e17_0>>12u)&1u)^g224;u32 g228=((e17_0>>12u)&1u)|g224;
#define _av u32 g229=g226^(g227^1u);u32 g230=g226&(g227^1u);u32 g231=((e17_0>>13u)&1u)^g228;u32 g232=((e17_0>>13u)&1u)|g228;
#define _aw u32 g233=g230^(g231^1u);u32 g234=g230&(g231^1u);u32 g235=((e17_0>>14u)&1u)^g232;u32 g236=((e17_0>>14u)&1u)|g232;
#define _ax u32 g237=g234^(g235^1u);u32 g238=g234&(g235^1u);u32 g239=((e17_0>>15u)&1u)^g236;u32 g240=((e17_0>>15u)&1u)|g236;
#define _ay u32 g241=g238^(g239^1u);u32 g242=g238&(g239^1u);u32 g243=((e17_0>>16u)&1u)^g240;u32 g244=((e17_0>>16u)&1u)|g240;
#define _az u32 g245=g242^(g243^1u);u32 g246=g242&(g243^1u);u32 g247=((e17_0>>17u)&1u)^g244;u32 g248=((e17_0>>17u)&1u)|g244;
#define _aA u32 g249=g246^(g247^1u);u32 g250=g246&(g247^1u);u32 g251=((e17_0>>18u)&1u)^g248;u32 g252=g250^g251;
#define _aB u32 g253=((e17_0>>18u)&1u)&g248;u32 g254=g250&g251;u32 g255=g253|g254;u32 g256=(((bS1>>18u)&1u)^1u)^((e17_0>>19u)&1u);
#define _aC u32 g257=g167^g256;u32 g258=(((bS1>>18u)&1u)^1u)&((e17_0>>19u)&1u);u32 g259=g167&g256;u32 g260=g258|g259;
#define _aD u32 g261=(((bS1>>19u)&1u)^1u)^g255;u32 g262=g257^g261;u32 g263=(((bS1>>19u)&1u)^1u)&g255;u32 g264=g257&g261;
#define _aE u32 g265=g263|g264;u32 g266=((e17_0>>20u)&1u)^g170;u32 g267=(((bS1>>20u)&1u)^1u)^g266;u32 g268=((e17_0>>20u)&1u)&g170;
#define _aF u32 g269=(((bS1>>20u)&1u)^1u)&g266;u32 g270=g268|g269;u32 g271=g260^g265;u32 g272=g267^g271;
#define _aG u32 g273=g260&g265;u32 g274=g267&g271;u32 g275=g273|g274;u32 g276=((e17_0>>21u)&1u)^g270;
#define _aH u32 g277=((e17_0>>21u)&1u)|g270;u32 g278=g275^(g276^1u);u32 g279=g275&(g276^1u);u32 g280=((e17_0>>22u)&1u)^g277;
#define _aI u32 g281=((e17_0>>22u)&1u)|g277;u32 g282=g279^(g280^1u);u32 g283=g279&(g280^1u);u32 g284=((e17_0>>23u)&1u)^g281;
#define _aJ u32 g285=g283^g284;u32 g286=((e17_0>>23u)&1u)&g281;u32 g287=g283&g284;u32 g288=g286|g287;
#define _aK u32 g289=(((bS1>>23u)&1u)^1u)^((e17_0>>24u)&1u);u32 g290=g168^g289;u32 g291=(((bS1>>23u)&1u)^1u)&((e17_0>>24u)&1u);u32 g292=g168&g289;
#define _aL u32 g293=g291|g292;u32 g294=(((bS1>>24u)&1u)^1u)^g288;u32 g295=g290^g294;u32 g296=(((bS1>>24u)&1u)^1u)&g288;
#define _aM u32 g297=g290&g294;u32 g298=g296|g297;u32 g299=((e17_0>>25u)&1u)^g171;u32 g300=(((bS1>>25u)&1u)^1u)^g299;
#define _aN u32 g301=((e17_0>>25u)&1u)&g171;u32 g302=(((bS1>>25u)&1u)^1u)&g299;u32 g303=g301|g302;u32 g304=g293^g298;
#define _aO u32 g305=g300^g304;u32 g306=g293&g298;u32 g307=g300&g304;u32 g308=g306|g307;
#define _aP u32 g309=((e17_0>>26u)&1u)^g303;u32 g310=((e17_0>>26u)&1u)|g303;u32 g311=g308^(g309^1u);u32 g312=g308&(g309^1u);
#define _aQ u32 g313=((e17_0>>27u)&1u)^g310;u32 g314=((e17_0>>27u)&1u)|g310;u32 g315=g312^(g313^1u);u32 g316=g312&(g313^1u);
#define _aR u32 g317=((e17_0>>28u)&1u)^g314;u32 g318=((e17_0>>28u)&1u)|g314;u32 g319=g316^(g317^1u);u32 g320=g316&(g317^1u);
#define _aS u32 g321=((e17_0>>29u)&1u)^g179;u32 g322=(((bCH>>29u)&1u)^1u)^g321;u32 g323=((e17_0>>29u)&1u)&g179;u32 g324=(((bCH>>29u)&1u)^1u)&g321;
#define _aT u32 g325=g323|g324;u32 g326=g318^g320;u32 g327=g322^g326;u32 g328=g318&g320;
#define _aU u32 g329=g322&g326;u32 g330=g328|g329;u32 g331=((e17_0>>30u)&1u)^g181;u32 g332=(((bCH>>30u)&1u)^1u)^g331;
#define _aV u32 g333=((e17_0>>30u)&1u)&g181;u32 g334=(((bCH>>30u)&1u)^1u)&g331;u32 g335=g333|g334;u32 g336=g325^g330;
#define _aW u32 g337=g332^g336;u32 g338=g325&g330;u32 g339=g332&g336;u32 g340=g338|g339;
#define _aX u32 g341=((e17_0>>31u)&1u)^g183;u32 g342=(((bCH>>31u)&1u)^1u)^g341;u32 g343=g335^g340;u32 g344=g342^g343;
#define _aY u32 g345=(((bS1>>4u)&1u)^1u)^((a17_0>>5u)&1u);u32 g346=g166^g345;u32 g347=(((bS1>>4u)&1u)^1u)&((a17_0>>5u)&1u);u32 g348=g166&g345;
#define _aZ u32 g349=g347|g348;u32 g350=(((bS1>>5u)&1u)^1u)^((a17_0>>4u)&1u);u32 g351=g346^g350;u32 g352=(((bS1>>5u)&1u)^1u)&((a17_0>>4u)&1u);
#define _ba u32 g353=g346&g350;u32 g354=g352|g353;u32 g355=((a17_0>>6u)&1u)^g169;u32 g356=(((bS1>>6u)&1u)^1u)^g355;
#define _bb u32 g357=((a17_0>>6u)&1u)&g169;u32 g358=(((bS1>>6u)&1u)^1u)&g355;u32 g359=g357|g358;u32 g360=g349^g354;
#define _bc u32 g361=g356^g360;u32 g362=g349&g354;u32 g363=g356&g360;u32 g364=g362|g363;
#define _bd u32 g365=((a17_0>>7u)&1u)^g359;u32 g366=g364^g365;u32 g367=((a17_0>>7u)&1u)&g359;u32 g368=g364&g365;
#define _be u32 g369=g367|g368;u32 g370=(((bS0>>7u)&1u)^1u)^((a17_0>>8u)&1u);u32 g371=g172^g370;u32 g372=(((bS0>>7u)&1u)^1u)&((a17_0>>8u)&1u);
#define _bf u32 g373=g172&g370;u32 g374=g372|g373;u32 g375=(((bS0>>8u)&1u)^1u)^g369;u32 g376=g371^g375;
#define _bg u32 g377=(((bS0>>8u)&1u)^1u)&g369;u32 g378=g371&g375;u32 g379=g377|g378;u32 g380=((a17_0>>9u)&1u)^g175;
#define _bh u32 g381=(((bS0>>9u)&1u)^1u)^g380;u32 g382=((a17_0>>9u)&1u)&g175;u32 g383=(((bS0>>9u)&1u)^1u)&g380;u32 g384=g382|g383;
#define _bi u32 g385=g374^g379;u32 g386=g381^g385;u32 g387=g374&g379;u32 g388=g381&g385;
#define _bj u32 g389=g387|g388;u32 g390=((a17_0>>10u)&1u)^g384;u32 g391=((a17_0>>10u)&1u)|g384;u32 g392=g389^(g390^1u);
#define _bk u32 g393=g389&(g390^1u);u32 g394=((a17_0>>11u)&1u)^g391;u32 g395=((a17_0>>11u)&1u)|g391;u32 g396=g393^(g394^1u);
#define _bl u32 g397=g393&(g394^1u);u32 g398=((a17_0>>12u)&1u)^g395;u32 g399=((a17_0>>12u)&1u)|g395;u32 g400=g397^(g398^1u);
#define _bm u32 g401=g397&(g398^1u);u32 g402=((a17_0>>13u)&1u)^g399;u32 g403=((a17_0>>13u)&1u)|g399;u32 g404=g401^(g402^1u);
#define _bn u32 g405=g401&(g402^1u);u32 g406=((a17_0>>14u)&1u)^g403;u32 g407=((a17_0>>14u)&1u)|g403;u32 g408=g405^(g406^1u);
#define _bo u32 g409=g405&(g406^1u);u32 g410=((a17_0>>15u)&1u)^g407;u32 g411=((a17_0>>15u)&1u)|g407;u32 g412=g409^(g410^1u);
#define _bp u32 g413=g409&(g410^1u);u32 g414=((a17_0>>16u)&1u)^g411;u32 g415=g413^g414;u32 g416=((a17_0>>16u)&1u)&g411;
#define _bq u32 g417=g413&g414;u32 g418=g416|g417;u32 g419=(((bS0>>16u)&1u)^1u)^((a17_0>>17u)&1u);u32 g420=g173^g419;
#define _br u32 g421=(((bS0>>16u)&1u)^1u)&((a17_0>>17u)&1u);u32 g422=g173&g419;u32 g423=g421|g422;u32 g424=(((bS0>>17u)&1u)^1u)^g418;
#define _bs u32 g425=g420^g424;u32 g426=(((bS0>>17u)&1u)^1u)&g418;u32 g427=g420&g424;u32 g428=g426|g427;
#define _bt u32 g429=((a17_0>>18u)&1u)^g176;u32 g430=((a17_0>>18u)&1u)|g176;u32 g431=(((bS0>>18u)&1u)^1u)^g423;u32 g432=g428^g431;
#define _bu u32 g433=(((bS0>>18u)&1u)^1u)&g423;u32 g434=g428&g431;u32 g435=g433|g434;u32 g436=(g429^1u)^g432;
#define _bv u32 g437=(g429^1u)&g432;u32 g438=(((bS1>>18u)&1u)^1u)^((a17_0>>19u)&1u);u32 g439=(((bS1>>18u)&1u)^1u)|((a17_0>>19u)&1u);u32 g440=(((bS1>>19u)&1u)^1u)^g167;
#define _bw u32 g441=g430^g440;u32 g442=(((bS1>>19u)&1u)^1u)&g167;u32 g443=g430&g440;u32 g444=g442|g443;
#define _bx u32 g445=g435^g437;u32 g446=(g438^1u)^g445;u32 g447=g435&g437;u32 g448=(g438^1u)&g445;
#define _by u32 g449=g447|g448;u32 g450=g441^g446;u32 g451=g441&g446;u32 g452=((a17_0>>20u)&1u)^g170;
#define _bz u32 g453=((a17_0>>20u)&1u)|g170;u32 g454=(((bS1>>20u)&1u)^1u)^g439;u32 g455=g444^g454;u32 g456=(((bS1>>20u)&1u)^1u)&g439;
#define _bA u32 g457=g444&g454;u32 g458=g456|g457;u32 g459=g449^g451;u32 g460=(g452^1u)^g459;
#define _bB u32 g461=g449&g451;u32 g462=(g452^1u)&g459;u32 g463=g461|g462;u32 g464=g455^g460;
#define _bC u32 g465=g455&g460;u32 g466=((a17_0>>21u)&1u)^g453;u32 g467=g458^g466;u32 g468=((a17_0>>21u)&1u)&g453;
#define _bD u32 g469=g458&g466;u32 g470=g468|g469;u32 g471=g463^g465;u32 g472=g467^g471;
#define _bE u32 g473=g463&g465;u32 g474=g467&g471;u32 g475=g473|g474;u32 g476=((a17_0>>22u)&1u)^g470;
#define _bF u32 g477=((a17_0>>22u)&1u)|g470;u32 g478=g475^(g476^1u);u32 g479=g475&(g476^1u);u32 g480=((a17_0>>23u)&1u)^g477;
#define _bG u32 g481=g479^g480;u32 g482=((a17_0>>23u)&1u)&g477;u32 g483=g479&g480;u32 g484=g482|g483;
#define _bH u32 g485=(((bS1>>23u)&1u)^1u)^((a17_0>>24u)&1u);u32 g486=g168^g485;u32 g487=(((bS1>>23u)&1u)^1u)&((a17_0>>24u)&1u);u32 g488=g168&g485;
#define _bI u32 g489=g487|g488;u32 g490=(((bS1>>24u)&1u)^1u)^g484;u32 g491=g486^g490;u32 g492=(((bS1>>24u)&1u)^1u)&g484;
#define _bJ u32 g493=g486&g490;u32 g494=g492|g493;u32 g495=((a17_0>>25u)&1u)^g171;u32 g496=(((bS1>>25u)&1u)^1u)^g495;
#define _bK u32 g497=((a17_0>>25u)&1u)&g171;u32 g498=(((bS1>>25u)&1u)^1u)&g495;u32 g499=g497|g498;u32 g500=g489^g494;
#define _bL u32 g501=g496^g500;u32 g502=g489&g494;u32 g503=g496&g500;u32 g504=g502|g503;
#define _bM u32 g505=((a17_0>>26u)&1u)^g499;u32 g506=((a17_0>>26u)&1u)|g499;u32 g507=g504^(g505^1u);u32 g508=g504&(g505^1u);
#define _bN u32 g509=((a17_0>>27u)&1u)^g506;u32 g510=g508^g509;u32 g511=((a17_0>>27u)&1u)&g506;u32 g512=g508&g509;
#define _bO u32 g513=g511|g512;u32 g514=(((bS0>>27u)&1u)^1u)^((a17_0>>28u)&1u);u32 g515=g174^g514;u32 g516=(((bS0>>27u)&1u)^1u)&((a17_0>>28u)&1u);
#define _bP u32 g517=g174&g514;u32 g518=g516|g517;u32 g519=(((bS0>>28u)&1u)^1u)^g513;u32 g520=g515^g519;
#define _bQ u32 g521=(((bS0>>28u)&1u)^1u)&g513;u32 g522=g515&g519;u32 g523=g521|g522;u32 g524=((a17_0>>29u)&1u)^g179;
#define _bR u32 g525=(((bCH>>29u)&1u)^1u)^g524;u32 g526=((a17_0>>29u)&1u)&g179;u32 g527=(((bCH>>29u)&1u)^1u)&g524;u32 g528=g526|g527;
#define _bS u32 g529=(((bS0>>29u)&1u)^1u)^g177;u32 g530=g184^g529;u32 g531=(((bS0>>29u)&1u)^1u)&g177;u32 g532=g184&g529;
#define _bT u32 g533=g531|g532;u32 g534=(((bMJ>>29u)&1u)^1u)^g518;u32 g535=g523^g534;u32 g536=(((bMJ>>29u)&1u)^1u)&g518;
#define _bU u32 g537=g523&g534;u32 g538=g536|g537;u32 g539=g525^g530;u32 g540=g535^g539;
#define _bV u32 g541=g525&g530;u32 g542=g535&g539;u32 g543=g541|g542;u32 g544=((a17_0>>30u)&1u)^g181;
#define _bW u32 g545=(((bCH>>30u)&1u)^1u)^g544;u32 g546=((a17_0>>30u)&1u)&g181;u32 g547=(((bCH>>30u)&1u)^1u)&g544;u32 g548=g546|g547;
#define _bX u32 g549=(((bMJ>>30u)&1u)^1u)^g185;u32 g550=g528^g549;u32 g551=(((bMJ>>30u)&1u)^1u)&g185;u32 g552=g528&g549;
#define _bY u32 g553=g551|g552;u32 g554=g533^g538;u32 g555=g543^g554;u32 g556=g533&g538;
#define _bZ u32 g557=g543&g554;u32 g558=g556|g557;u32 g559=g545^g550;u32 g560=g555^g559;
#define _ca u32 g561=g545&g550;u32 g562=g555&g559;u32 g563=g561|g562;u32 g564=((a17_0>>31u)&1u)^g183;
#define _cb u32 g565=(((bCH>>31u)&1u)^1u)^g564;u32 g566=(((bMJ>>31u)&1u)^1u)^g186;u32 g567=g548^g566;u32 g568=g553^g558;
#define _cc u32 g569=g563^g568;u32 g570=g565^g567;u32 g571=g569^g570;
#define _cd *oe17=((e17_0>>0u)&1u)|(((e17_0>>1u)&1u)<<1u)|(((e17_0>>2u)&1u)<<2u)|(((e17_0>>3u)&1u)<<3u)|((((e17_0>>4u)&1u)^1u)<<4u)|(g193<<5u)|(g203<<6u)|(g209<<7u)|(g213<<8u)|(g217<<9u)|(g221<<10u)|(g225<<11u)|(g229<<12u)|(g233<<13u)|(g237<<14u)|(g241<<15u)|(g245<<16u)|(g249<<17u)|(g252<<18u)|(g262<<19u)|(g272<<20u)|(g278<<21u)|(g282<<22u)|(g285<<23u)|(g295<<24u)|(g305<<25u)|(g311<<26u)|(g315<<27u)|(g319<<28u)|(g327<<29u)|(g337<<30u)|(g344<<31u);
#define _ce *oa17=((a17_0>>0u)&1u)|(((a17_0>>1u)&1u)<<1u)|(((a17_0>>2u)&1u)<<2u)|(((a17_0>>3u)&1u)<<3u)|((((a17_0>>4u)&1u)^1u)<<4u)|(g351<<5u)|(g361<<6u)|(g366<<7u)|(g376<<8u)|(g386<<9u)|(g392<<10u)|(g396<<11u)|(g400<<12u)|(g404<<13u)|(g408<<14u)|(g412<<15u)|(g415<<16u)|(g425<<17u)|(g436<<18u)|(g450<<19u)|(g464<<20u)|(g472<<21u)|(g478<<22u)|(g481<<23u)|(g491<<24u)|(g501<<25u)|(g507<<26u)|(g510<<27u)|(g520<<28u)|(g540<<29u)|(g560<<30u)|(g571<<31u);
#define _cf b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,p00=t2^r_q;
#define _cg for(u32 i=0u;i<n_all;i++){
#define _ch if(b==17u){b1 r=(b1)((b12&(b1)!b13)?0u:(b1)!b16);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
#define _ci for(u32 i=0u;i<ps->cnt;i++){
#define _cj b1 r_q=pk.q0^p->nr,q0_nr=pk.q0&p->nr;
#define _ck b1 s_a1=pk.ca1^p->ba1,s_a2=pk.ca2^p->ba2,s_e1=pk.ce1^p->be1,s_e2=pk.ce2^p->be2;
#define _cl b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2),nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));
#define _cm else if(cnt==1u){u32 zb=1u<<unk;zm|=zb;if(acc)zv|=zb;if(zl<64u)zq[zl++]=unk;}
#define _co u32 u4=(((w>>31u)^(w>>27u)^(w>>10u))^sg^c9^1u)&1u;
#define _cq if(!pp_build_sheet(0u,g_pre_dw14_tbl[0],chosen_x14,0u-g_pre_dw13_tbl[0]))return 0u;
#define _cr u32 dx=((m&1u)?g_pre_f13_xmid:0u)^((m&2u)?xh0:0u)^((m&4u)?g_pre_f13_grp_dx:0u);
#define _cs u64 ev=0ULL;(void)pp_eval_core(su,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);
#define _ct u32 g177=((bS0>>29u)&1u)^g163;u32 g178=(((e16_0>>29u)&1u)^1u)&((exf>>29u)&1u);u32 g179=((f15>>29u)&1u)^g178;u32 g180=((exf>>30u)&1u)&g156;
#define _cu u32 g185=((axb>>30u)&1u)&g153;u32 g186=((axb>>31u)&1u)&g155;u32 g187=(((bS1>>4u)&1u)^1u)^((e17_0>>5u)&1u);u32 g188=g166^g187;
#define _cv *oa16=(a16_0&0x1FFFFFFFu)|((((a16_0>>29u)&1u)^1u)<<29u)|(g153<<30u)|(g155<<31u);
#define _cw *oe16=(e16_0&0x1FFFFFFFu)|((((e16_0>>29u)&1u)^1u)<<29u)|(g156<<30u)|(g158<<31u);
#define _cx *ok19=(k19_0&0x1FFFFFFFu)|((((k19_0>>29u)&1u)^1u)<<29u)|(g159<<30u)|(g161<<31u);
#define _cy u32 g157=((e16_0>>31u)&1u)^g154;u32 g158=((bS1>>6u)&1u)^g157;u32 g159=((bS1>>20u)&1u)^g157;u32 g160=((bS1>>25u)&1u)^g157;
#define _cz u32 g161=((bS0>>9u)&1u)^g156;u32 g162=((bS0>>18u)&1u)^g156;u32 g163=((bS0>>29u)&1u)^g156;u32 g164=((e16_0>>29u)&1u)&((exf>>29u)&1u);
#define _cA u32 g165=((f15>>29u)&1u)^g164;u32 g166=(((e16_0>>30u)&1u)^1u)&((exf>>30u)&1u);u32 g167=((f15>>30u)&1u)^g166;u32 g168=((exf>>31u)&1u)&g154;
#define _cB u32 g169=((f15>>31u)&1u)^g168;u32 g170=((a16_0>>29u)&1u)&((axb>>29u)&1u);u32 g171=(((a16_0>>30u)&1u)^1u)&((axb>>30u)&1u);u32 g172=((axb>>31u)&1u)&g153;
#define _cC u32 g173=(((bS1>>5u)&1u)^1u)^((e17_0>>6u)&1u);u32 g174=g158^g173;u32 g175=(((bS1>>5u)&1u)^1u)&((e17_0>>6u)&1u);u32 g176=g158&g173;
#define _cD u32 g177=g175|g176;u32 g178=(((bS1>>6u)&1u)^1u)^((e17_0>>5u)&1u);u32 g179=g174^g178;u32 g180=(((bS1>>6u)&1u)^1u)&((e17_0>>5u)&1u);
#define _cE u32 g181=g174&g178;u32 g182=g180|g181;u32 g183=((e17_0>>7u)&1u)^g177;u32 g184=((e17_0>>7u)&1u)|g177;
#define _cF u32 g185=g182^(g183^1u);u32 g186=g182&(g183^1u);u32 g187=((e17_0>>8u)&1u)^g184;u32 g188=((e17_0>>8u)&1u)|g184;
#define _cG u32 g189=g186^(g187^1u);u32 g190=g186&(g187^1u);u32 g191=((e17_0>>9u)&1u)^g188;u32 g192=((e17_0>>9u)&1u)|g188;
#define _cH u32 g193=g190^(g191^1u);u32 g194=g190&(g191^1u);u32 g195=((e17_0>>10u)&1u)^g192;u32 g196=((e17_0>>10u)&1u)|g192;
#define _cI u32 g197=g194^(g195^1u);u32 g198=g194&(g195^1u);u32 g199=((e17_0>>11u)&1u)^g196;u32 g200=((e17_0>>11u)&1u)|g196;
#define _cJ u32 g201=g198^(g199^1u);u32 g202=g198&(g199^1u);u32 g203=((e17_0>>12u)&1u)^g200;u32 g204=((e17_0>>12u)&1u)|g200;
#define _cK u32 g205=g202^(g203^1u);u32 g206=g202&(g203^1u);u32 g207=((e17_0>>13u)&1u)^g204;u32 g208=((e17_0>>13u)&1u)|g204;
#define _cM u32 g209=g206^(g207^1u);u32 g210=g206&(g207^1u);u32 g211=((e17_0>>14u)&1u)^g208;u32 g212=((e17_0>>14u)&1u)|g208;
#define _cN u32 g213=g210^(g211^1u);u32 g214=g210&(g211^1u);u32 g215=((e17_0>>15u)&1u)^g212;u32 g216=((e17_0>>15u)&1u)|g212;
#define _cO u32 g217=g214^(g215^1u);u32 g218=g214&(g215^1u);u32 g219=((e17_0>>16u)&1u)^g216;u32 g220=((e17_0>>16u)&1u)|g216;
#define _cP u32 g221=g218^(g219^1u);u32 g222=g218&(g219^1u);u32 g223=((e17_0>>17u)&1u)^g220;u32 g224=((e17_0>>17u)&1u)|g220;
#define _cQ u32 g225=g222^(g223^1u);u32 g226=g222&(g223^1u);u32 g227=((e17_0>>18u)&1u)^g224;u32 g228=((e17_0>>18u)&1u)|g224;
#define _cS u32 g229=g226^(g227^1u);u32 g230=g226&(g227^1u);u32 g231=((e17_0>>19u)&1u)^g228;u32 g232=g230^g231;
#define _cT u32 g233=((e17_0>>19u)&1u)&g228;u32 g234=g230&g231;u32 g235=g233|g234;u32 g236=(((bS1>>19u)&1u)^1u)^((e17_0>>20u)&1u);
#define _cU u32 g237=g159^g236;u32 g238=(((bS1>>19u)&1u)^1u)&((e17_0>>20u)&1u);u32 g239=g159&g236;u32 g240=g238|g239;
#define _cV u32 g241=(((bS1>>20u)&1u)^1u)^g235;u32 g242=g237^g241;u32 g243=(((bS1>>20u)&1u)^1u)&g235;u32 g244=g237&g241;
#define _cW u32 g245=g243|g244;u32 g246=((e17_0>>21u)&1u)^g240;u32 g247=((e17_0>>21u)&1u)|g240;u32 g248=g245^(g246^1u);
#define _cX u32 g249=g245&(g246^1u);u32 g250=((e17_0>>22u)&1u)^g247;u32 g251=((e17_0>>22u)&1u)|g247;u32 g252=g249^(g250^1u);
#define _cY u32 g253=g249&(g250^1u);u32 g254=((e17_0>>23u)&1u)^g251;u32 g255=((e17_0>>23u)&1u)|g251;u32 g256=g253^(g254^1u);
#define _cZ u32 g257=g253&(g254^1u);u32 g258=((e17_0>>24u)&1u)^g255;u32 g259=g257^g258;u32 g260=((e17_0>>24u)&1u)&g255;
#define _da u32 g261=g257&g258;u32 g262=g260|g261;u32 g263=(((bS1>>24u)&1u)^1u)^((e17_0>>25u)&1u);u32 g264=g160^g263;
#define _db u32 g265=(((bS1>>24u)&1u)^1u)&((e17_0>>25u)&1u);u32 g266=g160&g263;u32 g267=g265|g266;u32 g268=(((bS1>>25u)&1u)^1u)^g262;
#define _dc u32 g269=g264^g268;u32 g270=(((bS1>>25u)&1u)^1u)&g262;u32 g271=g264&g268;u32 g272=g270|g271;
#define _dd u32 g273=((e17_0>>26u)&1u)^g267;u32 g274=((e17_0>>26u)&1u)|g267;u32 g275=g272^(g273^1u);u32 g276=g272&(g273^1u);
#define _de u32 g277=((e17_0>>27u)&1u)^g274;u32 g278=((e17_0>>27u)&1u)|g274;u32 g279=g276^(g277^1u);u32 g280=g276&(g277^1u);
#define _df u32 g281=((e17_0>>28u)&1u)^g278;u32 g282=((e17_0>>28u)&1u)|g278;u32 g283=g280^(g281^1u);u32 g284=g280&(g281^1u);
#define _dg u32 g285=((e17_0>>29u)&1u)^g165;u32 g286=(((bCH>>29u)&1u)^1u)^g285;u32 g287=((e17_0>>29u)&1u)&g165;u32 g288=(((bCH>>29u)&1u)^1u)&g285;
#define _dh u32 g289=g287|g288;u32 g290=g282^g284;u32 g291=g286^g290;u32 g292=g282&g284;
#define _di u32 g293=g286&g290;u32 g294=g292|g293;u32 g295=((e17_0>>30u)&1u)^g167;u32 g296=(((bCH>>30u)&1u)^1u)^g295;
#define _dj u32 g297=((e17_0>>30u)&1u)&g167;u32 g298=(((bCH>>30u)&1u)^1u)&g295;u32 g299=g297|g298;u32 g300=g289^g294;
#define _dk u32 g301=g296^g300;u32 g302=g289&g294;u32 g303=g296&g300;u32 g304=g302|g303;
#define _dl u32 g305=((e17_0>>31u)&1u)^g169;u32 g306=(((bCH>>31u)&1u)^1u)^g305;u32 g307=g299^g304;u32 g308=g306^g307;
#define _dm u32 g309=(((bS1>>5u)&1u)^1u)^((a17_0>>6u)&1u);u32 g310=g158^g309;u32 g311=(((bS1>>5u)&1u)^1u)&((a17_0>>6u)&1u);u32 g312=g158&g309;
#define _dn u32 g313=g311|g312;u32 g314=(((bS1>>6u)&1u)^1u)^((a17_0>>5u)&1u);u32 g315=g310^g314;u32 g316=(((bS1>>6u)&1u)^1u)&((a17_0>>5u)&1u);
#define _do u32 g317=g310&g314;u32 g318=g316|g317;u32 g319=((a17_0>>7u)&1u)^g313;u32 g320=((a17_0>>7u)&1u)|g313;
#define _dp u32 g321=g318^(g319^1u);u32 g322=g318&(g319^1u);u32 g323=((a17_0>>8u)&1u)^g320;u32 g324=g322^g323;
#define _dq u32 g325=((a17_0>>8u)&1u)&g320;u32 g326=g322&g323;u32 g327=g325|g326;u32 g328=(((bS0>>8u)&1u)^1u)^((a17_0>>9u)&1u);
#define _dr u32 g329=g161^g328;u32 g330=(((bS0>>8u)&1u)^1u)&((a17_0>>9u)&1u);u32 g331=g161&g328;u32 g332=g330|g331;
#define _ds u32 g333=(((bS0>>9u)&1u)^1u)^g327;u32 g334=g329^g333;u32 g335=(((bS0>>9u)&1u)^1u)&g327;u32 g336=g329&g333;
#define _dt u32 g337=g335|g336;u32 g338=((a17_0>>10u)&1u)^g332;u32 g339=((a17_0>>10u)&1u)|g332;u32 g340=g337^(g338^1u);
#define _du u32 g341=g337&(g338^1u);u32 g342=((a17_0>>11u)&1u)^g339;u32 g343=((a17_0>>11u)&1u)|g339;u32 g344=g341^(g342^1u);
#define _dv u32 g345=g341&(g342^1u);u32 g346=((a17_0>>12u)&1u)^g343;u32 g347=((a17_0>>12u)&1u)|g343;u32 g348=g345^(g346^1u);
#define _dw u32 g349=g345&(g346^1u);u32 g350=((a17_0>>13u)&1u)^g347;u32 g351=((a17_0>>13u)&1u)|g347;u32 g352=g349^(g350^1u);
#define _dx u32 g353=g349&(g350^1u);u32 g354=((a17_0>>14u)&1u)^g351;u32 g355=((a17_0>>14u)&1u)|g351;u32 g356=g353^(g354^1u);
#define _dy u32 g357=g353&(g354^1u);u32 g358=((a17_0>>15u)&1u)^g355;u32 g359=((a17_0>>15u)&1u)|g355;u32 g360=g357^(g358^1u);
#define _dz u32 g361=g357&(g358^1u);u32 g362=((a17_0>>16u)&1u)^g359;u32 g363=((a17_0>>16u)&1u)|g359;u32 g364=g361^(g362^1u);
#define _dA u32 g365=g361&(g362^1u);u32 g366=((a17_0>>17u)&1u)^g363;u32 g367=g365^g366;u32 g368=((a17_0>>17u)&1u)&g363;
#define _dB u32 g369=g365&g366;u32 g370=g368|g369;u32 g371=(((bS0>>17u)&1u)^1u)^((a17_0>>18u)&1u);u32 g372=g162^g371;
#define _dC u32 g373=(((bS0>>17u)&1u)^1u)&((a17_0>>18u)&1u);u32 g374=g162&g371;u32 g375=g373|g374;u32 g376=(((bS0>>18u)&1u)^1u)^g370;
#define _dD u32 g377=g372^g376;u32 g378=(((bS0>>18u)&1u)^1u)&g370;u32 g379=g372&g376;u32 g380=g378|g379;
#define _dE u32 g381=((a17_0>>19u)&1u)^g375;u32 g382=g380^g381;u32 g383=((a17_0>>19u)&1u)&g375;u32 g384=g380&g381;
#define _dF u32 g385=g383|g384;u32 g386=(((bS1>>19u)&1u)^1u)^((a17_0>>20u)&1u);u32 g387=g159^g386;u32 g388=(((bS1>>19u)&1u)^1u)&((a17_0>>20u)&1u);
#define _dG u32 g389=g159&g386;u32 g390=g388|g389;u32 g391=(((bS1>>20u)&1u)^1u)^g385;u32 g392=g387^g391;
#define _dH u32 g393=(((bS1>>20u)&1u)^1u)&g385;u32 g394=g387&g391;u32 g395=g393|g394;u32 g396=((a17_0>>21u)&1u)^g390;
#define _dI u32 g397=((a17_0>>21u)&1u)|g390;u32 g398=g395^(g396^1u);u32 g399=g395&(g396^1u);u32 g400=((a17_0>>22u)&1u)^g397;
#define _dJ u32 g401=((a17_0>>22u)&1u)|g397;u32 g402=g399^(g400^1u);u32 g403=g399&(g400^1u);u32 g404=((a17_0>>23u)&1u)^g401;
#define _dK u32 g405=((a17_0>>23u)&1u)|g401;u32 g406=g403^(g404^1u);u32 g407=g403&(g404^1u);u32 g408=((a17_0>>24u)&1u)^g405;
#define _dL u32 g409=g407^g408;u32 g410=((a17_0>>24u)&1u)&g405;u32 g411=g407&g408;u32 g412=g410|g411;
#define _dM u32 g413=(((bS1>>24u)&1u)^1u)^((a17_0>>25u)&1u);u32 g414=g160^g413;u32 g415=(((bS1>>24u)&1u)^1u)&((a17_0>>25u)&1u);u32 g416=g160&g413;
#define _dN u32 g417=g415|g416;u32 g418=(((bS1>>25u)&1u)^1u)^g412;u32 g419=g414^g418;u32 g420=(((bS1>>25u)&1u)^1u)&g412;
#define _dO u32 g421=g414&g418;u32 g422=g420|g421;u32 g423=((a17_0>>26u)&1u)^g417;u32 g424=((a17_0>>26u)&1u)|g417;
#define _dP u32 g425=g422^(g423^1u);u32 g426=g422&(g423^1u);u32 g427=((a17_0>>27u)&1u)^g424;u32 g428=((a17_0>>27u)&1u)|g424;
#define _dQ u32 g429=g426^(g427^1u);u32 g430=g426&(g427^1u);u32 g431=((a17_0>>28u)&1u)^g428;u32 g432=g430^g431;
#define _dR u32 g433=((a17_0>>28u)&1u)&g428;u32 g434=g430&g431;u32 g435=g433|g434;u32 g436=((a17_0>>29u)&1u)^g165;
#define _dS u32 g437=(((bCH>>29u)&1u)^1u)^g436;u32 g438=((a17_0>>29u)&1u)&g165;u32 g439=(((bCH>>29u)&1u)^1u)&g436;u32 g440=g438|g439;
#define _dT u32 g441=(((bS0>>28u)&1u)^1u)^g163;u32 g442=(((bS0>>29u)&1u)^1u)^g441;u32 g443=(((bS0>>28u)&1u)^1u)&g163;u32 g444=(((bS0>>29u)&1u)^1u)&g441;
#define _dU u32 g445=g443|g444;u32 g446=(((bMJ>>29u)&1u)^1u)^g170;u32 g447=g435^g446;u32 g448=(((bMJ>>29u)&1u)^1u)&g170;
#define _dV u32 g449=g435&g446;u32 g450=g448|g449;u32 g451=g437^g442;u32 g452=g447^g451;
#define _dW u32 g453=g437&g442;u32 g454=g447&g451;u32 g455=g453|g454;u32 g456=((a17_0>>30u)&1u)^g167;
#define _dX u32 g457=(((bCH>>30u)&1u)^1u)^g456;u32 g458=((a17_0>>30u)&1u)&g167;u32 g459=(((bCH>>30u)&1u)^1u)&g456;u32 g460=g458|g459;
#define _dY u32 g461=(((bMJ>>30u)&1u)^1u)^g171;u32 g462=g440^g461;u32 g463=(((bMJ>>30u)&1u)^1u)&g171;u32 g464=g440&g461;
#define _dZ u32 g465=g463|g464;u32 g466=g445^g450;u32 g467=g455^g466;u32 g468=g445&g450;
#define _ea u32 g469=g455&g466;u32 g470=g468|g469;u32 g471=g457^g462;u32 g472=g467^g471;
#define _eb u32 g473=g457&g462;u32 g474=g467&g471;u32 g475=g473|g474;u32 g476=((a17_0>>31u)&1u)^g169;
#define _ec u32 g477=(((bCH>>31u)&1u)^1u)^g476;u32 g478=(((bMJ>>31u)&1u)^1u)^g172;u32 g479=g460^g478;u32 g480=g465^g470;
#define _ed u32 g481=g475^g480;u32 g482=g477^g479;u32 g483=g481^g482;
#define _ee *oa16=(a16_0&0x1FFFFFFFu)|(((a16_0>>29u)&1u)<<29u)|((((a16_0>>30u)&1u)^1u)<<30u)|(g153<<31u);
#define _ef *oe16=(e16_0&0x1FFFFFFFu)|(((e16_0>>29u)&1u)<<29u)|((((e16_0>>30u)&1u)^1u)<<30u)|(g154<<31u);
#define _eg *ok19=(k19_0&0x1FFFFFFFu)|(((k19_0>>29u)&1u)<<29u)|((((k19_0>>30u)&1u)^1u)<<30u)|(g155<<31u);
#define _eh *oe17=((e17_0>>0u)&1u)|(((e17_0>>1u)&1u)<<1u)|(((e17_0>>2u)&1u)<<2u)|(((e17_0>>3u)&1u)<<3u)|(((e17_0>>4u)&1u)<<4u)|((((e17_0>>5u)&1u)^1u)<<5u)|(g179<<6u)|(g185<<7u)|(g189<<8u)|(g193<<9u)|(g197<<10u)|(g201<<11u)|(g205<<12u)|(g209<<13u)|(g213<<14u)|(g217<<15u)|(g221<<16u)|(g225<<17u)|(g229<<18u)|(g232<<19u)|(g242<<20u)|(g248<<21u)|(g252<<22u)|(g256<<23u)|(g259<<24u)|(g269<<25u)|(g275<<26u)|(g279<<27u)|(g283<<28u)|(g291<<29u)|(g301<<30u)|(g308<<31u);
#define _ei *oa17=((a17_0>>0u)&1u)|(((a17_0>>1u)&1u)<<1u)|(((a17_0>>2u)&1u)<<2u)|(((a17_0>>3u)&1u)<<3u)|(((a17_0>>4u)&1u)<<4u)|((((a17_0>>5u)&1u)^1u)<<5u)|(g315<<6u)|(g321<<7u)|(g324<<8u)|(g334<<9u)|(g340<<10u)|(g344<<11u)|(g348<<12u)|(g352<<13u)|(g356<<14u)|(g360<<15u)|(g364<<16u)|(g367<<17u)|(g377<<18u)|(g382<<19u)|(g392<<20u)|(g398<<21u)|(g402<<22u)|(g406<<23u)|(g409<<24u)|(g419<<25u)|(g425<<26u)|(g429<<27u)|(g432<<28u)|(g452<<29u)|(g472<<30u)|(g483<<31u);
#define _ej u32 g177=((bS0>>29u)&1u)^g163;u32 g178=(((e16_0>>29u)&1u)^1u)&((exf>>29u)&1u);u32 g179=((f15>>29u)&1u)^g178;u32 g180=((exf>>30u)&1u)&(g156^1u);
#define _ek u32 g185=((axb>>30u)&1u)&(g153^1u);u32 g186=((axb>>31u)&1u)&g155;u32 g187=(((bS1>>4u)&1u)^1u)^((e17_0>>5u)&1u);u32 g188=g166^g187;
#define _el *oa16=(a16_0&0x1FFFFFFFu)|((((a16_0>>29u)&1u)^1u)<<29u)|((g153^1u)<<30u)|(g155<<31u);
#define _em *oe16=(e16_0&0x1FFFFFFFu)|((((e16_0>>29u)&1u)^1u)<<29u)|((g156^1u)<<30u)|(g158<<31u);
#define _en *ok19=(k19_0&0x1FFFFFFFu)|((((k19_0>>29u)&1u)^1u)<<29u)|((g159^1u)<<30u)|(g161<<31u);
#define _eo const r41_v10_hoist_t*ho,u32 w15_lo,u32 a16_0,u32 e16_0,u32 k19_0,u32 out8[8]
#define _ep u32 b_s1=r41_v10_s1(w15_lo),b_s0=r41_v10_s0(w15_lo);
#define _eq u32 b_S1=r41_v10_S1(e16_0),b_S0=r41_v10_S0(a16_0);
#define _er u32 b_CH=ho->ch16_lo|((ho->f15^(e16_0&ho->e15_xor_f15))&~R41_V10_LO_MASK);
#define _es u32 b_MJ=ho->maj16_lo|((a16_0&ho->a15_xor_b15)&~R41_V10_LO_MASK);
#define _et out8[0]=r41_v10_r17_40_from_base(ho,w15_lo,b_s1,b_s0,a16_0,e16_0,k19_0,e17_0,a17_0);
#define _eu uint32_t hit=(k1!=R41_CE_SENTINEL)?(uint32_t)(lo0==(k1&lo_mask)):0u;
#define _ev hit=(k2!=R41_CE_SENTINEL)?(uint32_t)(lo0==(k2&lo_mask)):0u;
#define _ew if(kj!=R41_CE_SENTINEL&&lo0==(kj&lo_mask)){hit=1u;break;}
#define _ex const pre15_t*p,const pk_set_t*ps,pk_set_t*out,u64 ov[1],b1 has_u0,b1 has_u1){
#define _ey b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7,a2m=p->al8&p->al7,a2x=p->al8^p->al7;
#define _ez b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12,e2c=p->el12&p->el11,e2e=(b1)!p->el12;
#define _eA if(has_u0&p00){pk6_t np;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&p->ba1;np.ca2=pk.ca2&p->ba2;np.ce1=pk.ce1&p->be1;np.ce2=pk.ce2&p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _eB if(has_u1&(p00^du)){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|p->ba1;np.ca2=pk.ca2|p->ba2;np.ce1=pk.ce1|p->be1;np.ce2=pk.ce2|p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _eC w15_advance_state(&_p13,_s12,1,1,&_s13_0,&_s13_1);
#define _eD w15_advance_state(&_p16,_s15,1,1,&_s16_0,&_s16_1);
#define _eE w15_advance_state(&_p21,_s20,1,1,&_s21_0,&_s21_1);
#define _eF b1 _u27_r=(b1)(g_fp_u17^g_fp_u10^g_cur_m2^g_cur_id0^g_cur_c9);
#define _eG b0.w[0]=0u-s0(w1);b0.w[1]=w1;b0.w[2]=0u-s0(w3);b0.w[3]=w3;
#define _eH if(a40_v==g_c_A40[ci]&&confirm_candidate_r41_packed(b0,cv1,ci))return 1u;
#define PP_CAP_DK              32u
#define PP_CAP_CORE_SCAN     1680u
#define PP_CAP_CORE_PROBES      4u
#define PP_CAP_D12             16u
#define PP_CAP_W17              8u
#define PP_CAP_D15              8u
#define PP_CAP_D11            512u
#define PP_CAP_FAM0_MASK      256u
#define PP_CAP_FAM0_COSET      32u
#define PP_CAP_X14_POS         32u
#define PP_CAP_D13_MASK      1024u
#define PP_CAP_X13_SCAN       512u
#define PP_CAP_FB32_DFS     65536u
#define PP_CAP_K20_RESTARTS   512u
#define PP_CAP_K20_STEPS     1000u
#define PP_CAP_K20_TOP         12u
#define PP_CAP_K20_POOL        40u
#define PP_CAP_K20_GNC        128u
#define PP_CAP_K20_POP       2048u
#define PP_CAP_K20_EVAL_TOT 2000000u
#define PP_CAP_K20_CB_STEPS  8192u
#define PP_U4_OUTER_BITS    0xbc000000u
typedef struct{u32 r[32],pv,rhs;}pp_gf_t;typedef struct{u32 row[32],u2z[32][4],nu2z[32],z2u[32][4],nz2u[32];}pp_lin_t;typedef struct{u32 zv,zm,uv,um;}pp_zu_t;typedef struct{u32 u[6],ae0,ae1,g1,g0,nz;u64 eff;}pp_sol_t;static pp_gf_t g_pp_gf;static pp_lin_t g_pp_op_s0;static u32 g_pp_eval_used=0u;static u32 g_pp_dfs_nodes=0u;static u32 g_pp_lo_vals[256],g_pp_lo_cnt[256];static u32 g_pp_d13_neg[64],g_pp_d13_pos[64];static u32 g_pp_du[192],g_pp_db[192];static pp_sol_t g_pp_top[PP_CAP_K20_TOP];static u32 g_pp_dp[64],g_pp_nxt[64];static u32 g_pp_s0_inv_rows[32];static u32 g_pp_h_k6[6];LOCAL_NOINLINE u32 pp_parity32(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}LOCAL_NOINLINE u32 pp_popcnt32(u32 x){x=x-((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0F0F0F0Fu;x=x+(x>>8u);x=x+(x>>16u);return x&63u;}LOCAL_NOINLINE u32 pp_ctz32(u32 x){u32 n=0u;
if(x==0u)return 32u;
if((x&0x0000FFFFu)==0u){n+=16u;x>>=16u;}
if((x&0x000000FFu)==0u){n+=8u;x>>=8u;}
if((x&0x0000000Fu)==0u){n+=4u;x>>=4u;}
if((x&0x00000003u)==0u){n+=2u;x>>=2u;}
if((x&0x00000001u)==0u){n+=1u;}
return n;
}LOCAL_NOINLINE u64 pp_sm64(u64*s){u64 z=(*s+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}LOCAL_NOINLINE u32 pp_s0T(u32 m){return((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}LOCAL_NOINLINE u32 pp_s1T(u32 m){return((m<<17u)|(m>>15u))^((m<<19u)|(m>>13u))^(m<<10u);}LOCAL_NOINLINE u32 pp_carry_ok(u32 d,u32 x){u32 c=d^x;return(((c&1u)==0u)&&((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u))?1u:0u;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 x,u32 m){u32 v=0u,sh=m,bm=1u;
for(u32 b=0u;b<32u;b++,bm<<=1u){
if(x&bm){if(sh&1u)v+=bm;else v-=bm;sh>>=1u;}
}
return v;}LOCAL_NOINLINE void pp_gf_init(void){
for(u32 i=0u;i<32u;i++)g_pp_gf.r[i]=0u;
g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){u32 vm=v&1u,bm=1u<<31u;
for(u32 st=0u;st<32u;st++,bm>>=1u){
u32 i=31u-st;
if(m&bm){
if(g_pp_gf.pv&bm){m^=g_pp_gf.r[i];vm^=(g_pp_gf.rhs&bm)?1u:0u;}
else{g_pp_gf.r[i]=m;g_pp_gf.pv|=bm;if(vm)g_pp_gf.rhs|=bm;return 1u;}
}
}return(vm==0u)?1u:0u;}LOCAL_NOINLINE u32 pp_gf_solve_rhs(u32 fb,u32 rhs){u32 x=fb&(~g_pp_gf.pv),bm=1u,rr=rhs;
for(u32 i=0u;i<32u;i++,bm<<=1u,rr>>=1u){
if(g_pp_gf.pv&bm){if((rr&1u)^pp_parity32(g_pp_gf.r[i]&x))x|=bm;}
}
return x;}LOCAL_NOINLINE u32 pp_gf_solve(u32 fb){return pp_gf_solve_rhs(fb,g_pp_gf.rhs);}LOCAL_NOINLINE u32 pp_gf_solve_zero(u32 fb){return pp_gf_solve_rhs(fb,0u);}LOCAL_NOINLINE u32 pp_build_sheet(u32 is_s1,u32 d,u32 x,u32 tgt){u32 y=is_s1?s1(x):s0(x);
if(!pp_carry_ok(d,x)||!pp_carry_ok(tgt,y))return 0u;
pp_gf_init();
u32 cx=(d^x)>>1u,cy=(tgt^y)>>1u,bm=1u;
for(u32 b=0u;b<31u;b++,bm<<=1u,cx>>=1u,cy>>=1u){
if(x&bm){if(!pp_gf_add(bm,cx&1u))return 0u;}
if(y&bm){if(!pp_gf_add(is_s1?pp_s1T(bm):pp_s0T(bm),cy&1u))return 0u;}
}
return 1u;}LOCAL_NOINLINE u32 pp_build_joint_w_sheet(u32 d,u32 x,u32 t0,u32 t1){u32 y0=s0(x),y1=s1(x);
if(!pp_carry_ok(d,x)||!pp_carry_ok(t0,y0)||!pp_carry_ok(t1,y1))return 0u;
pp_gf_init();
u32 cx=(d^x)>>1u,cy0=(t0^y0)>>1u,cy1=(t1^y1)>>1u,bm=1u;
for(u32 b=0u;b<31u;b++,bm<<=1u,cx>>=1u,cy0>>=1u,cy1>>=1u){
if(x&bm){if(!pp_gf_add(bm,cx&1u))return 0u;}
if(y0&bm){if(!pp_gf_add(pp_s0T(bm),cy0&1u))return 0u;}
if(y1&bm){if(!pp_gf_add(pp_s1T(bm),cy1&1u))return 0u;}
}
return 1u;}LOCAL_NOINLINE void pp_extract_fx_uvv(u32*out_fx,u32*out_uvv){u32 fm=~g_pp_gf.pv,rem=32u-pp_popcnt32(g_pp_gf.pv),sz=1u;
if(rem>13u){*out_fx=0u;*out_uvv=0u;return;}
for(u32 k=0u;k<rem;k++)sz<<=1u;
u32 a=0xFFFFFFFFu,o=0u;
for(u32 idx=0u;idx<sz;idx++){
u32 fb=0u,f=fm,m=idx;
for(u32 st=0u;st<32u&&f;st++){
u32 lsb=f&(0u-f);
if(m&1u)fb|=lsb;
m>>=1u;f^=lsb;
}u32 w=pp_gf_solve(fb);a&=w;o|=w;}u32 fx=~(a^o);*out_fx=fx;*out_uvv=(~a)&fx;}LOCAL_NOINLINE void pp_init_s0_lin_and_inv(void){u32 mat[32];
for(u32 i=0u;i<32u;i++){
g_pp_op_s0.nu2z[i]=0u;g_pp_op_s0.nz2u[i]=0u;g_pp_op_s0.row[i]=0u;
mat[i]=0u;g_pp_s0_inv_rows[i]=1u<<i;}
for(u32 r=0u;r<32u;r++){
for(u32 c=0u;c<32u;c++){
if((s0(1u<<c)>>r)&1u){
g_pp_op_s0.row[r]|=1u<<c;mat[r]|=1u<<c;
g_pp_op_s0.u2z[r][g_pp_op_s0.nu2z[r]++]=c;g_pp_op_s0.z2u[c][g_pp_op_s0.nz2u[c]++]=r;}}}
for(u32 col=0u;col<32u;col++){
u32 piv=col;
while(piv<32u&&((mat[piv]>>col)&1u)==0u)piv++;
if(piv<32u&&piv!=col){
u32 t=mat[col];mat[col]=mat[piv];mat[piv]=t;
t=g_pp_s0_inv_rows[col];g_pp_s0_inv_rows[col]=g_pp_s0_inv_rows[piv];g_pp_s0_inv_rows[piv]=t;}
for(u32 r=0u;r<32u;r++){
if(r!=col&&((mat[r]>>col)&1u)){
mat[r]^=mat[col];g_pp_s0_inv_rows[r]^=g_pp_s0_inv_rows[col];
}}}}LOCAL_NOINLINE u32 pp_s0_inv(u32 y){u32 x=0u;
for(u32 r=0u;r<32u;r++)if(pp_parity32(g_pp_s0_inv_rows[r]&y))x|=1u<<r;
return x;
}LOCAL_NOINLINE u32 pp_zu_prop(u32 dd,u32 dt,pp_zu_t*st,u32*zq,u32 zl,u32*uq,u32 ul){u32 zv=st->zv,zm=st->zm,uv=st->uv,um=st->um;
while(zl>0u||ul>0u){
while(zl>0u){
u32 i=zq[--zl],vi=(zv>>i)&1u;
if(i<31u&&!vi){
u32 j=i+1u,b=1u<<j,req=(dd>>j)&1u;
if(zm&b){if(((zv>>j)&1u)!=req)return 0u;}
else{zm|=b;if(req)zv|=b;if(zl<64u)zq[zl++]=j;}
}
if(i>0u&&vi!=((dd>>i)&1u)){
u32 j=i-1u,b=1u<<j;
if(zm&b){if((zv&b)==0u)return 0u;}
else{zm|=b;zv|=b;if(zl<64u)zq[zl++]=j;}
}
for(u32 qi=0u;qi<g_pp_op_s0.nz2u[i];qi++){
u32 ui=g_pp_op_s0.z2u[i][qi],ub=1u<<ui,acc=0u,cnt=0u,unk=0u;
for(u32 qj=0u;qj<g_pp_op_s0.nu2z[ui];qj++){
u32 zj=g_pp_op_s0.u2z[ui][qj],zb=1u<<zj;
if(zm&zb)acc^=(zv>>zj)&1u;else{unk=zj;cnt++;}
}
if(um&ub){
acc^=(uv>>ui)&1u;
if(cnt==0u){if(acc)return 0u;}
_cm
}else if(cnt==0u){um|=ub;if(acc)uv|=ub;if(ul<64u)uq[ul++]=ui;}
}
}
while(ul>0u){
u32 i=uq[--ul],vi=(uv>>i)&1u;
if(i<31u&&!vi){
u32 j=i+1u,b=1u<<j,req=(dt>>j)&1u;
if(um&b){if(((uv>>j)&1u)!=req)return 0u;}
else{um|=b;if(req)uv|=b;if(ul<64u)uq[ul++]=j;}
}
if(i>0u&&vi!=((dt>>i)&1u)){
u32 j=i-1u,b=1u<<j;
if(um&b){if((uv&b)==0u)return 0u;}
else{um|=b;uv|=b;if(ul<64u)uq[ul++]=j;}
}
u32 acc=vi,cnt=0u,unk=0u;
for(u32 qj=0u;qj<g_pp_op_s0.nu2z[i];qj++){
u32 zj=g_pp_op_s0.u2z[i][qj],zb=1u<<zj;
if(zm&zb)acc^=(zv>>zj)&1u;else{unk=zj;cnt++;}
}
if(cnt==0u){if(acc)return 0u;}
_cm
}}st->zv=zv;st->zm=zm;st->uv=uv;st->um=um;return 1u;}LOCAL_NOINLINE u32 pp_derive_f13_cube(u32 d13,u32 dw12,u32 x_f13,u32*out_base,u32*g0,u32*g1,u32*g2,u32*g3,u32*g4){u32 imgs[8];imgs[0]=g_pre_im0;imgs[1]=g_pre_im1;imgs[2]=g_pre_im2;imgs[3]=g_pre_im3;imgs[4]=g_pre_im4;imgs[5]=g_pre_im5;imgs[6]=g_pre_im6;imgs[7]=g_pre_im7;u32 first=1u,base=0u,n_found=0u,nb=0u,b_arr[5]={0u,0u,0u,0u,0u};u32 gb_pv=0u,gb_r[32];
for(u32 i=0u;i<32u;i++)gb_r[i]=0u;
for(u32 ti=0u;ti<8u;ti++){
u32 tgt=0u-imgs[ti]-dw12;
if(!pp_build_sheet(0u,d13,x_f13,tgt))continue;
u32 fm=~g_pp_gf.pv;
if((32u-pp_popcnt32(g_pp_gf.pv))!=4u)continue;
for(u32 idx=0u;idx<16u;idx++){
u32 fb=0u,f=fm,m=idx;
for(u32 st=0u;st<32u&&f;st++){
u32 lsb=f&(0u-f);
if(m&1u)fb|=lsb;
m>>=1u;f^=lsb;
}u32 w=pp_gf_solve(fb);
if(first){base=w;first=0u;}
else{
u32 d=w^base,orig=d,bm=1u<<31u;
for(u32 st=0u;st<32u;st++,bm>>=1u){
u32 k=31u-st;
if(d&bm){
if(gb_pv&bm)d^=gb_r[k];
else{gb_r[k]=d;gb_pv|=bm;if(nb<5u)b_arr[nb++]=orig;break;}
}
}}n_found++;}}
if(n_found!=32u||nb!=5u)return 0u;
*out_base=base;*g0=b_arr[0];*g1=b_arr[1];*g2=b_arr[2];*g3=b_arr[3];*g4=b_arr[4];
return 1u;}LOCAL_NOINLINE void pp_cnt_both(u32 caL,u32 ceL,u32 val_a,u32 c_xa,u32 c_me,u32 c_ve,u32*og1,u32*og0){u32 g1=0u,g0=0u;
for(u32 w31=0u;w31<2u;w31++){
for(u32 i=0u;i<64u;i++)g_pp_dp[i]=0u;
g_pp_dp[0]=1u;
for(u32 b=0u;b<32u;b++){
u32 nl=(b<=20u)?32u:64u,ml=(b<20u)?32u:64u;
for(u32 i=0u;i<ml;i++)g_pp_nxt[i]=0u;
u32 cab=(caL>>b)&1u,ceb=(ceL>>b)&1u,cx=(c_xa>>b)&1u,rx=(val_a>>b)&1u,cm=(c_me>>b)&1u,rm=(c_ve>>b)&1u;
for(u32 st=0u;st<nl;st++){
u32 c=g_pp_dp[st];if(!c)continue;
u32 ca_c=st&1u,ce_c=(st>>1u)&1u,s0v=(st>>2u)&1u,s1v=(st>>3u)&1u,s2v=(st>>4u)&1u,qb=st&32u;
u32 f=2u;
if(b==31u)f=w31;else if(b==24u)f=s0v^w31;else if(b==14u||b==20u)f=s1v^w31;
else if(b==29u)f=s1v^w31^1u;else if(b==8u||b==27u)f=s2v^w31;
u32 lo=(f<2u)?f:0u,hi=(f<2u)?f:1u;
for(u32 wb=lo;wb<=hi;wb++){
u32 sa=cab+wb+ca_c;if(cx&&(sa&1u)!=rx)continue;
u32 se=ceb+wb+ce_c;if(cm&&(se&1u)!=rm)continue;
u32 ns0=s0v,ns1=s1v,ns2=s2v;
if(b==1u){ns0=wb;}
if(b==24u){ns0=0u;}
if(b==3u||b==16u||b==22u){ns1=wb;}
if(b==14u||b==20u||b==29u){ns1=0u;}
if(b==6u||b==10u){ns2=wb;}
if(b==8u||b==27u){ns2=0u;}
u32 nq=(b==20u)?((se&1u)<<5u):qb;
g_pp_nxt[(sa>>1u)|((se>>1u)<<1u)|(ns0<<2u)|(ns1<<3u)|(ns2<<4u)|nq]+=c;}}
for(u32 i=0u;i<ml;i++)g_pp_dp[i]=g_pp_nxt[i];
}
for(u32 st=0u;st<32u;st++){g0+=g_pp_dp[st];g1+=g_pp_dp[st|32u];}
}
*og1=g1;*og0=g0;}LOCAL_NOINLINE u32 pp_accept_int(u64 d_neg,u64 T_q,u64 ur32){u64 q=d_neg/(T_q?T_q:1ULL);
if(q>=16ULL)return 0u;
u64 den=2ULL+2ULL*q+q*q;
return(ur32*den<(2ULL<<32u))?1u:0u;}LOCAL_NOINLINE u32 pp_search_dk(void){u32 best_d=0u,best_sc=0xFFFFFFFFu;
for(u32 b=0u;b<PP_CAP_DK;b++){
u32 d=1u<<b;
if((d&0x7FFFFFFFu)!=0u)continue;
u32 sc=pp_popcnt32(s0(d))+pp_popcnt32(s1(d));
if(sc<best_sc){best_sc=sc;best_d=d;}
}
g_pre_dk=best_d;return(best_d!=0u)?1u:0u;}LOCAL_NOINLINE u32 pp_search_core(void){u32 dk=g_pre_dk;u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),lsb_s0=s0_dk&(0u-s0_dk);u32 e2_20=s1s1_dk&(~lsb_s0);u32 dE16=lsb_s0-e2_20;g_pre_s0_dk=s0_dk;g_pre_s1_dk=s1_dk;g_pre_core_m_a19=s0_dk|s1_dk;g_pre_core_xa=dk|g_pre_core_m_a19;g_pre_ring_apm=g_pre_core_xa;g_pre_core_m_e19=s0_dk;g_pre_core_e1_19=s0_dk;g_pre_core_e2_19=0u;g_pre_core_de18=dk-lsb_s0;g_pre_core_de18_xor=dk|lsb_s0;u32 ve4=s0_dk&(~lsb_s0);u32 me4=ve4|e2_20;u32 best_a1=0u,best_a2=0u,found=0u;
for(u32 sm1=0u;sm1<8u&&sm1<PP_CAP_CORE_SCAN;sm1++){
u32 a1=0u,a2s=0u,sh=sm1,bm=1u;
for(u32 b=0u;b<32u;b++,bm<<=1u){
if(s1_dk&bm){if(sh&1u)a2s|=bm;else a1|=bm;sh>>=1u;}
}
if(((S1(a1)-S1(a2s))+dE16)==0u){
best_a1=a1;best_a2=s0_dk|a2s;found=1u;break;
}}
if(!found)return 0u;
g_pre_core_a1_19=best_a1;g_pre_core_a2_19=best_a2;
g_pre_core_e1_20=lsb_s0;g_pre_core_e2_20=e2_20;g_pre_core_m_e20=lsb_s0|e2_20;g_pre_core_me4=me4;g_pre_core_ve4=ve4;return 1u;}LOCAL_NOINLINE u32 pp_derive_d16_d12_w17(u32 imgs[8]){u32 dk=g_pre_dk,x16=s0(dk),d16=0u-x16,y17=s1(dk);
for(u32 m=0u;m<8u;m++)imgs[m]=pp_signed_from_mask(y17,m);
for(u32 i=0u;i<4u;i++){
g_pre_dw12_tbl[i]=0u-imgs[4u+i];
g_pre_dw12_tbl[4u+i]=imgs[4u+i];}
for(u32 i=0u;i<PP_CAP_W17;i++){
if(!pp_build_joint_w_sheet(dk,dk,0u-d16,0u-g_pre_dw12_tbl[i]))return 0u;
g_pre_w17_tbl[i]=pp_gf_solve(0u);
if(ds0_add(g_pre_w17_tbl[i],dk)!=(0u-d16)||
ds1_add(g_pre_w17_tbl[i],dk)!=(0u-g_pre_dw12_tbl[i]))return 0u;
}g_pre_dw16=d16;g_pre_dw12=g_pre_dw12_tbl[2];g_pre_w17_ref=g_pre_w17_tbl[2];g_pre_d12_mag0=g_pre_dw12_tbl[4];g_pre_d12_b0=g_pre_dw12_tbl[5]-g_pre_dw12_tbl[4];g_pre_d12_b1=g_pre_dw12_tbl[6]-g_pre_dw12_tbl[4];g_pre_w17_hi_base=g_pre_w17_tbl[4];g_pre_w17_hi_x0=g_pre_w17_tbl[5]^g_pre_w17_tbl[4];g_pre_w17_hi_x1=g_pre_w17_tbl[6]^g_pre_w17_tbl[4];g_pre_w17_lo0=g_pre_w17_tbl[0];g_pre_w17_lo1=g_pre_w17_tbl[1];g_pre_w17_lo2=g_pre_w17_tbl[2];g_pre_w17_lo3=g_pre_w17_tbl[3];return 1u;}LOCAL_NOINLINE u32 pp_hk_apm_ok(u32 w16,u32 h){u32 dk=g_pre_dk,m_a19=g_pre_core_m_a19,m_e20=g_pre_core_m_e20;u32 m_e19=g_pre_core_m_e19,e1_20=g_pre_core_e1_20,de18_x=g_pre_core_de18_xor;u32 dd=(w16^h)-w16;u64 rng=((u64)SHA256_IV[4]<<32u)|(u64)SHA256_IV[5];
for(u32 t=0u;t<64u;t++){
u32 A16=((u32)pp_sm64(&rng)&~h)|(w16&h);
u32 EL16=((u32)pp_sm64(&rng)&~(h|m_e20))|(w16&h)|e1_20;u32 AL15=(u32)pp_sm64(&rng),AR15=AL15^m_a19;u32 AL14=(u32)pp_sm64(&rng),AR14=AL14^dk;u32 EL15=(u32)pp_sm64(&rng),ER15=EL15^m_e19;u32 ER14=(u32)pp_sm64(&rng)|e1_20,EL14=ER14^de18_x;u32 ER16=EL16^m_e20;u32 aL=A16+dd,eL=EL16+dd,eR=ER16+dd;
if((eL^eR)!=m_e20)return 0u;
if((MAJ(aL,AR15,AR14)-MAJ(aL,AL15,AL14))!=(MAJ(A16,AR15,AR14)-MAJ(A16,AL15,AL14)))return 0u;
u32 t1_0=(S1(ER16)+CH(ER16,ER15,ER14)+dk)-(S1(EL16)+CH(EL16,EL15,EL14));
u32 t1_d=(S1(eR)+CH(eR,ER15,ER14)+dk)-(S1(eL)+CH(eL,EL15,EL14));
if(t1_d!=t1_0)return 0u;
}
return 1u;}LOCAL_NOINLINE u32 pp_search_d15_d11_w16(u32 d14_ref){u32 d16=g_pre_dw16,x16=0u-d16,x15=s0(x16),sx16=s1(x16);u32 best_d15=0u,best_w0=0xFFFFFFFFu,found15=0u;
for(u32 m15=0u;m15<PP_CAP_D15;m15++){
u32 cd15=pp_signed_from_mask(x15,m15);
if(!pp_build_sheet(0u,cd15,x15,0u-d14_ref))continue;
u32 w0=pp_gf_solve(0u);
if(!found15||w0<best_w0){best_w0=w0;best_d15=cd15;found15=1u;}
}
if(!found15)return 0u;
u32 best_d11=0u,best_w16=0u,best_ps=99u,best_pd=99u,found11=0u;
for(u32 m11=0u;m11<PP_CAP_D11;m11++){
u32 cd11=0u-pp_signed_from_mask(sx16,m11);
if(!pp_build_joint_w_sheet(d16,x16,0u-best_d15,0u-cd11))continue;
u32 ps=pp_popcnt32(s0(0u-cd11)),pd=pp_popcnt32(cd11);
if(!found11||ps<best_ps||(ps==best_ps&&pd<best_pd)){
best_ps=ps;best_pd=pd;best_d11=cd11;best_w16=pp_gf_solve(0u);found11=1u;
}}
if(!found11)return 0u;
(void)pp_build_joint_w_sheet(d16,x16,0u-best_d15,0u-best_d11);
u32 avoid=g_pre_core_xa|g_pre_core_m_e20;u32 bad_v[32],nb=0u,nh=0u;
for(u32 b=0u;b<32u;b++){
if((g_pp_gf.pv&(1u<<b))!=0u)continue;
u32 v=pp_gf_solve_zero(1u<<b);
if((v&avoid)!=0u)continue;
if(pp_hk_apm_ok(best_w16,v)){
if(nh<6u)g_pp_h_k6[nh++]=v;
}else if(nb<32u){
bad_v[nb++]=v;}}
for(u32 i=0u;i<nb&&nh<6u;i++){
for(u32 j=i+1u;j<nb&&nh<6u;j++){
u32 v=bad_v[i]^bad_v[j];
if(pp_hk_apm_ok(best_w16,v))g_pp_h_k6[nh++]=v;
}
}
if(nh<6u)return 0u;
for(u32 i=0u;i<6u;i++)for(u32 j=i+1u;j<6u;j++){
if(g_pp_h_k6[j]<g_pp_h_k6[i]){u32 t=g_pp_h_k6[i];g_pp_h_k6[i]=g_pp_h_k6[j];g_pp_h_k6[j]=t;}
}
g_pre_dw15=best_d15;g_pre_dw11=best_d11;g_pre_w16_l=best_w16;g_pre_w15_l=best_w0;g_pre_f15_w0=best_w0;return 1u;}LOCAL_NOINLINE u32 pp_search_fam0_and_k32_fb32(u32 imgs[8]){u32 dk=g_pre_dk,x16=0u-g_pre_dw16,x15=s0(x16),sx15=s0(x15);u32 n_lo=0u;
for(u32 m=0u;m<PP_CAP_FAM0_MASK;m++){
u32 dm=0u-pp_signed_from_mask(sx15,m),lo=dm&0x001FFFFFu,fi=n_lo;
for(u32 j=0u;j<n_lo;j++)if(g_pp_lo_vals[j]==lo){fi=j;break;}
if(fi==n_lo){g_pp_lo_vals[n_lo]=lo;g_pp_lo_cnt[n_lo]=1u;n_lo++;}
else g_pp_lo_cnt[fi]++;
}
for(u32 i=0u;i<n_lo;i++)for(u32 j=i+1u;j<n_lo;j++){
if(g_pp_lo_vals[j]<g_pp_lo_vals[i]){
u32 tv=g_pp_lo_vals[i];g_pp_lo_vals[i]=g_pp_lo_vals[j];g_pp_lo_vals[j]=tv;
u32 tc=g_pp_lo_cnt[i];g_pp_lo_cnt[i]=g_pp_lo_cnt[j];g_pp_lo_cnt[j]=tc;}}pp_init_s0_lin_and_inv();u32 ts_n[32],ts_p[32],nt_n=0u,nt_p=0u;
for(u32 i=0u;i<4u;i++)for(u32 j=0u;j<8u;j++){
u32 tn=0u-g_pre_dw12_tbl[i]-imgs[j],tp=0u-g_pre_dw12_tbl[4u+i]-imgs[j];
u32 dup=0u;for(u32 k=0u;k<nt_n;k++)if(ts_n[k]==tn)dup=1u;
if(!dup&&nt_n<32u)ts_n[nt_n++]=tn;
dup=0u;for(u32 k=0u;k<nt_p;k++)if(ts_p[k]==tp)dup=1u;
if(!dup&&nt_p<32u)ts_p[nt_p++]=tp;
}
u32 found_f=0u,chosen_x14=0u,chosen_fx=0u,best_x13=0u;
for(u32 li=0u;li<n_lo&&li<PP_CAP_FAM0_COSET&&!found_f;li++){
if(g_pp_lo_cnt[li]!=8u)continue;
u32 lo=g_pp_lo_vals[li],nc=0u,dms[8];
for(u32 m=0u;m<PP_CAP_FAM0_MASK&&nc<8u;m++){
u32 dm=0u-pp_signed_from_mask(sx15,m);
if((dm&0x001FFFFFu)==lo)dms[nc++]=dm;
}
if(nc!=8u)continue;
for(u32 i=0u;i<8u;i++)for(u32 j=i+1u;j<8u;j++){
if(dms[j]<dms[i]){u32 t=dms[i];dms[i]=dms[j];dms[j]=t;}
}
u32 d5r=dms[7],pos[PP_CAP_X14_POS],np=0u,bm=1u,ds=d5r;
for(u32 b=0u;b<30u&&np<PP_CAP_X14_POS;b++,bm<<=1u,ds>>=1u){
if((ds&3u)==1u)pos[np++]=bm<<1u;
}
for(u32 pi=0u;pi<np&&!found_f;pi++)for(u32 pj=pi+1u;pj<np&&!found_f;pj++){
u32 cx14=d5r+pos[pi]+pos[pj];
if(pp_popcnt32(cx14)!=10u)continue;
u32 cok=1u;for(u32 m=0u;m<8u;m++)if(!pp_carry_ok(dms[m],cx14)){cok=0u;break;}
if(!cok)continue;
u32 sx14=s0(cx14);
if(pp_popcnt32(sx14)!=10u)continue;
u32 all_ok=1u,pv0=0u,fx0=0u;
for(u32 md=0u;md<PP_CAP_D13_MASK&&all_ok;md++){
u32 cd13=pp_signed_from_mask(sx14,md);
for(u32 m=0u;m<8u&&all_ok;m++){
if(!pp_build_sheet(0u,dms[m],cx14,0u-cd13)){all_ok=0u;break;}
if((32u-pp_popcnt32(g_pp_gf.pv))!=13u){all_ok=0u;break;}
if(md==0u&&m==0u){pv0=g_pp_gf.pv;u32 uvv0=0u;pp_extract_fx_uvv(&fx0,&uvv0);}
else if(g_pp_gf.pv!=pv0){all_ok=0u;break;}
}
}
if(!all_ok)continue;
u32 cand_x13=0u,best_nd=0u,best_px=99u;
for(u32 mid=0u;mid<PP_CAP_X13_SCAN;mid++){
u32 y=0xFFC00000u|(mid<<13u),cn=0u,cp=0u;
for(u32 k=0u;k<nt_n;k++)if(pp_carry_ok(ts_n[k],y))cn++;
for(u32 k=0u;k<nt_p;k++)if(pp_carry_ok(ts_p[k],y))cp++;
if(cn<2u||cp<2u)continue;
u32 cx=pp_s0_inv(y),nd=0u,px=pp_popcnt32(cx);
for(u32 md=0u;md<PP_CAP_D13_MASK;md++){
u32 cd=pp_signed_from_mask(sx14,md);
if(!pp_carry_ok(cd,cx))continue;
u32 ok_n=0u,ok_p=0u;
for(u32 j=0u;j<8u&&!(ok_n&ok_p);j++){
if(!ok_n&&pp_build_sheet(0u,cd,cx,0u-g_pre_dw12_tbl[2]-imgs[j])&&(32u-pp_popcnt32(g_pp_gf.pv))==4u)ok_n=1u;
if(!ok_p&&pp_build_sheet(0u,cd,cx,0u-g_pre_dw12_tbl[6]-imgs[j])&&(32u-pp_popcnt32(g_pp_gf.pv))==4u)ok_p=1u;
}
if(ok_n||ok_p)nd++;
}
if(nd>best_nd||(nd==best_nd&&px<best_px)){best_nd=nd;best_px=px;cand_x13=cx;}
}
if(cand_x13!=0u&&best_nd>=32u){
for(u32 m=0u;m<8u;m++){g_pre_dw14_tbl[m]=dms[m];g_pre_dw5_tbl[m]=0u-dms[m];}
chosen_x14=cx14;chosen_fx=fx0;best_x13=cand_x13;found_f=1u;
}}}
if(!found_f)return 0u;
g_pre_dw14=g_pre_dw14_tbl[0];g_pre_dw5=g_pre_dw5_tbl[0];
g_pre_d14_0=g_pre_dw14_tbl[0];g_pre_d14_s0=(g_pre_dw14_tbl[1]-g_pre_dw14_tbl[0])>>21u;g_pre_d14_s1=(g_pre_dw14_tbl[2]-g_pre_dw14_tbl[0])>>21u;g_pre_d14_s2=(g_pre_dw14_tbl[4]-g_pre_dw14_tbl[0])>>21u;g_pre_x14_c1=chosen_x14;g_pre_f14_c1_fx=chosen_fx;g_pre_x13_f=best_x13;
for(u32 m=0u;m<8u;m++)g_pre_d14_off_hi[m]=(g_pre_dw14_tbl[0]-g_pre_dw14_tbl[m])>>21u;
if(!pp_search_d15_d11_w16(g_pre_dw14_tbl[0]))return 0u;
if(!pp_build_sheet(0u,g_pre_dw15,x15,0u-g_pre_dw14_tbl[0]))return 0u;
u32 nv0=pp_gf_solve_zero(1u<<0u),nv2=pp_gf_solve_zero(1u<<2u);
u32 nv6=pp_gf_solve_zero(1u<<6u),nv8=pp_gf_solve_zero(1u<<8u);u32 nv10=pp_gf_solve_zero(1u<<10u),nv12=pp_gf_solve_zero(1u<<12u);u32 nv13=pp_gf_solve_zero(1u<<13u),nv19=pp_gf_solve_zero(1u<<19u);u32 nv20=pp_gf_solve_zero(1u<<20u),nv24=pp_gf_solve_zero(1u<<24u);u32 nv26=pp_gf_solve_zero(1u<<26u);g_pre_w15_v0=nv0^nv2;g_pre_w15_v6=nv6^nv12;g_pre_w15_v8=nv8^nv20;g_pre_w15_v10=nv10^nv19;g_pre_w15_v12=nv12^nv26;g_pre_w15_v13=nv13;g_pre_w15_v24b=nv24^nv26;u32 f15_w0=g_pre_f15_w0;
for(u32 m=0u;m<8u;m++){
if(!pp_build_sheet(0u,g_pre_dw15,x15,0u-g_pre_dw14_tbl[m]))return 0u;
u32 wm=pp_gf_solve(0u),d10m=dk-ds1_add(wm,g_pre_dw15);
g_pre_w0x_tbl[m]=(wm^f15_w0)^((((d10m>>8u)^(d10m>>7u))&1u)?nv26:0u);}g_pre_dw10=dk-ds1_add(f15_w0^g_pre_w0x_tbl[0],g_pre_dw15);u32 sx14=s0(chosen_x14),nn=0u,np_d=0u;
for(u32 md=0u;md<PP_CAP_D13_MASK;md++){
u32 cd=pp_signed_from_mask(sx14,md);
if(!pp_carry_ok(cd,best_x13))continue;
u32 cn4=0u,cp4=0u;
for(u32 i=0u;i<4u;i++)for(u32 j=0u;j<8u;j++){
if(pp_build_sheet(0u,cd,best_x13,0u-g_pre_dw12_tbl[i]-imgs[j])&&(32u-pp_popcnt32(g_pp_gf.pv))==4u)cn4++;
if(pp_build_sheet(0u,cd,best_x13,0u-g_pre_dw12_tbl[4u+i]-imgs[j])&&(32u-pp_popcnt32(g_pp_gf.pv))==4u)cp4++;
}
if(cn4==8u&&nn<64u)g_pp_d13_neg[nn++]=cd;
if(cp4==8u&&np_d<64u)g_pp_d13_pos[np_d++]=cd;
}
if(nn<16u||np_d<16u)return 0u;
u32 uvv_all[64],all_cd[64],n_all=0u,u_or=0u,u_and=0xFFFFFFFFu;
for(u32 i=0u;i<nn&&n_all<32u;i++)all_cd[n_all++]=g_pp_d13_neg[i];
for(u32 i=0u;i<np_d&&n_all<64u;i++)all_cd[n_all++]=g_pp_d13_pos[i];
_cg
if(!pp_build_sheet(0u,g_pre_dw14_tbl[0],chosen_x14,0u-all_cd[i]))return 0u;
uvv_all[i]=(~pp_gf_solve(0u))&chosen_fx;
u_or|=uvv_all[i];u_and&=uvv_all[i];}u32 u_var=u_or^u_and,split_mask=0u,d5r=g_pre_dw14_tbl[7];
for(u32 b=0u;b<32u&&!split_mask;b++){
u32 bm=1u<<b;if((u_var&bm)==0u)continue;
u32 c1=0u;for(u32 i=0u;i<n_all;i++)if(uvv_all[i]&bm)c1++;
if(c1!=32u)continue;
u32 c1n=0u,c0n=0u,h0[32],nh0=0u;
_cg
if(uvv_all[i]&bm){if(i<32u)c1n++;}
else{if(i<32u)c0n++;if(nh0<32u)h0[nh0++]=d5r+all_cd[i];}
}
if(c1n!=16u||c0n!=16u||nh0!=32u)continue;
u32 hor=0u,hand=0xFFFFFFFFu;
_cg
if((uvv_all[i]&bm)==0u){hor|=uvv_all[i];hand&=uvv_all[i];}
}
u32 hvar=hor^hand;
if(pp_popcnt32(hvar)!=5u)continue;
u32 all_ok_uv=1u;
for(u32 tb=0u;tb<32u;tb++){
if((hvar&(1u<<tb))==0u)continue;
u32 tc=0u;for(u32 i=0u;i<n_all;i++)if((uvv_all[i]&bm)==0u&&(uvv_all[i]&(1u<<tb)))tc++;
if(tc!=16u){all_ok_uv=0u;break;}
}
u32 closed=all_ok_uv;
if(closed){
u32 match_u4=1u;
for(u32 i=0u;i<n_all&&match_u4;i++){
if((uvv_all[i]&bm)!=0u)continue;
u32 sg=(i>=32u)?1u:0u;
if(!pp_build_sheet(0u,g_pre_dw14_tbl[0],chosen_x14,0u-all_cd[i])){match_u4=0u;break;}
u32 w=pp_gf_solve(0u);
u32 id0=((w>>23u)^(w>>12u))&1u;u32 c9=(((w>>29u)^(w>>10u))^id0^sg^1u)&1u;_co
if(((uvv_all[i]>>4u)&1u)!=u4)match_u4=0u;
}
if(match_u4){
for(u32 i=0u;i<32u&&closed;i++){
for(u32 j=i+1u;j<32u&&closed;j++){
u32 v=h0[0]^h0[i]^h0[j],hit=0u;
for(u32 q=0u;q<32u;q++)if(h0[q]==v){hit=1u;break;}
if(!hit)closed=0u;
}
}
if(closed)split_mask=bm;
}
}}
if(!split_mask)return 0u;
u32 raw_d13[32],n_raw=0u;
for(u32 i=0u;i<n_all&&n_raw<32u;i++){
if((uvv_all[i]&split_mask)==0u)raw_d13[n_raw++]=all_cd[i];
}
if(n_raw!=32u)return 0u;
u32 placed=0u;
for(u32 i=0u;i<32u;i++){
u32 cd=raw_d13[i],sg=0u;
for(u32 q=0u;q<np_d;q++)if(g_pp_d13_pos[q]==cd){sg=1u;break;}
if(!pp_build_sheet(0u,g_pre_dw14_tbl[0],chosen_x14,0u-cd))return 0u;
u32 w=pp_gf_solve(0u);
u32 id0=((w>>23u)^(w>>12u))&1u;u32 c9=(((w>>29u)^(w>>10u))^id0^sg^1u)&1u;_co u32 b2=((((~w)&chosen_fx)>>19u)^u4)&1u;u32 k=id0|(u4<<1u)|(sg<<2u)|(c9<<3u)|(b2<<4u);g_pre_dw13_tbl[k]=cd;placed|=(1u<<k);}
if(placed!=0xFFFFFFFFu)return 0u;
_cq
u32 uvv00=(~pp_gf_solve(0u))&chosen_fx;
if((uvv00>>4u)&1u){
for(u32 k=0u;k<32u;k++)if(k<(k^2u)){u32 t=g_pre_dw13_tbl[k];g_pre_dw13_tbl[k]=g_pre_dw13_tbl[k^2u];g_pre_dw13_tbl[k^2u]=t;}
}
_cq uvv00=(~pp_gf_solve(0u))&chosen_fx;
if((uvv00>>19u)&1u){
for(u32 k=0u;k<16u;k++){u32 t=g_pre_dw13_tbl[k];g_pre_dw13_tbl[k]=g_pre_dw13_tbl[k^16u];g_pre_dw13_tbl[k^16u]=t;}
}
g_pre_k32_d13_0=g_pre_dw13_tbl[0];g_pre_k32_d13_x0=g_pre_dw13_tbl[1]^g_pre_dw13_tbl[0];g_pre_k32_d13_x1=g_pre_dw13_tbl[2]^g_pre_dw13_tbl[0];g_pre_k32_d13_x2=g_pre_dw13_tbl[4]^g_pre_dw13_tbl[0];g_pre_k32_d13_x3=g_pre_dw13_tbl[8]^g_pre_dw13_tbl[0];g_pre_k32_d13_x4=g_pre_dw13_tbl[16]^g_pre_dw13_tbl[0];g_pre_dw13_0=g_pre_dw13_tbl[0];g_pre_dw13_1=g_pre_dw13_tbl[1];g_pre_dw13_2=g_pre_dw13_tbl[2];g_pre_dw13_3=g_pre_dw13_tbl[3];
for(u32 m=0u;m<8u;m++){
if(!pp_build_sheet(0u,g_pre_dw14_tbl[m],chosen_x14,0u-g_pre_dw13_tbl[0]))return 0u;
u32 fx=0u,uvv=0u;pp_extract_fx_uvv(&fx,&uvv);
g_pre_f14_uvv_tbl[m]=uvv;}g_pre_f14_c1_uvv=g_pre_f14_uvv_tbl[0];g_pre_uvv0=g_pre_f14_uvv_tbl[0];g_pre_uvv_x0=g_pre_f14_uvv_tbl[1]^g_pre_f14_uvv_tbl[0];g_pre_uvv_x1=g_pre_f14_uvv_tbl[2]^g_pre_f14_uvv_tbl[0];g_pre_uvv_x2=g_pre_f14_uvv_tbl[4]^g_pre_f14_uvv_tbl[0];u32 fb0=0u,g0=0u,g1=0u,g2=0u,g3=0u,g4=0u;
if(!pp_derive_f13_cube(g_pre_dw13_tbl[0],g_pre_dw12_tbl[2],best_x13,&fb0,&g0,&g1,&g2,&g3,&g4))return 0u;
g_pre_f13_g0=g0;g_pre_f13_g1=g1;g_pre_f13_g2=g2;g_pre_f13_g3=g3;g_pre_f13_g4=g4;
u32 f13_n0=0u,f13_n1=0u,f13_n2=0u,f13_n3=0u;
for(u32 di=0u;di<4u;di++){
for(u32 j=0u;j<8u;j++){
u32 tgt=0u-imgs[j]-g_pre_dw12_tbl[di];
if(pp_build_sheet(0u,g_pre_dw13_tbl[0],best_x13,tgt)&&(32u-pp_popcnt32(g_pp_gf.pv))==4u){
u32 w=pp_gf_solve(0u);
if(di==0u)f13_n0=w;else if(di==1u)f13_n1=w;
else if(di==2u)f13_n2=w;else f13_n3=w;
break;
}}}g_pre_f13_xmid=f13_n0^f13_n2;g_pre_f13_grp_dx=f13_n1^f13_n2;g_pre_f13_xhi_p=(f13_n1^f13_n3)^g_pre_f13_xmid;g_pre_f13_xhi_n=g_pre_f13_xmid^g_pre_f13_xhi_p;g_pp_dfs_nodes=0u;
for(u32 k=0u;k<32u;k++){
u32 is_p=(k>>2u)&1u,d13=g_pre_dw13_tbl[k],d12_ref=g_pre_dw12_tbl[is_p?6u:2u];
u32 base=0u,found=0u;
for(u32 j=0u;j<8u&&!found;j++){
u32 T=0u-imgs[j]-d12_ref,dd=d13^(d13<<1u),dt=T^(T<<1u);
u32 zq[64],uq[64];zq[0]=0u;uq[0]=0u;pp_zu_t init={d13&1u,1u,T&1u,1u};
if(!pp_zu_prop(dd,dt,&init,zq,1u,uq,1u))continue;
pp_zu_t stk[64];u32 sp=0u;stk[sp++]=init;
while(sp>0u&&!found&&g_pp_dfs_nodes<PP_CAP_FB32_DFS){
g_pp_dfs_nodes++;
pp_zu_t cur=stk[--sp];
if(cur.zm==0xFFFFFFFFu){
if(cur.um==0xFFFFFFFFu&&pp_carry_ok(d13,cur.zv)&&
pp_carry_ok(T,s0(cur.zv))&&pp_build_sheet(0u,d13,cur.zv,T)){
base=pp_gf_solve(0u);found=1u;}continue;}u32 p=pp_ctz32(~cur.zm),b=1u<<p;pp_zu_t r0={cur.zv,cur.zm|b,cur.uv,cur.um};zq[0]=p;
if(pp_zu_prop(dd,dt,&r0,zq,1u,uq,0u)&&sp<64u)stk[sp++]=r0;
pp_zu_t r1={cur.zv|b,cur.zm|b,cur.uv,cur.um};zq[0]=p;
if(pp_zu_prop(dd,dt,&r1,zq,1u,uq,0u)&&sp<64u)stk[sp++]=r1;
}
}
if(!found)return 0u;
u32 d_off=is_p?4u:0u,xh0=is_p?g_pre_f13_xhi_p:g_pre_f13_xhi_n,xh1=is_p?g_pre_f13_xhi_n:g_pre_f13_xhi_p;
u32 d_want[4]={g_pre_dw12_tbl[d_off+2u],g_pre_dw12_tbl[d_off+0u],g_pre_dw12_tbl[d_off+1u],g_pre_dw12_tbl[d_off+3u]};u32 c_base=base,c_ok=0u;
for(u32 m=0u;m<8u&&!c_ok;m++){
_cr
u32 cand=base^dx,cnt=0u;
for(u32 grp=0u;grp<2u;grp++){
u32 wb=cand^(grp?g_pre_f13_grp_dx:0u);
u32 offs[3]={0u,g_pre_f13_xmid,grp?xh1:xh0};u32 dia=is_p?(grp?5u:6u):(grp?1u:2u);u32 dib=is_p?(grp?7u:4u):(grp?3u:0u);
for(u32 s=0u;s<3u;s++){
u32 y=ds0_add(wb^offs[s],d13);
for(u32 j=0u;j<8u;j++){
if((y+g_pre_dw12_tbl[dia]+imgs[j])==0u)cnt++;
if((y+g_pre_dw12_tbl[dib]+imgs[j])==0u)cnt++;
}
}}
if(cnt==8u){c_base=cand;c_ok=1u;}
}
if(!c_ok){
for(u32 m=0u;m<8u&&!c_ok;m++){
_cr
u32 cand=base^dx,hit=0u;
for(u32 grp=0u;grp<2u;grp++){
u32 wb=cand^(grp?g_pre_f13_grp_dx:0u);
u32 offs[3]={0u,g_pre_f13_xmid,grp?xh1:xh0};u32 dia=is_p?(grp?5u:6u):(grp?1u:2u);u32 dib=is_p?(grp?7u:4u):(grp?3u:0u);
for(u32 s=0u;s<3u;s++){
u32 y=ds0_add(wb^offs[s],d13);
for(u32 j=0u;j<8u;j++){
if((y+g_pre_dw12_tbl[dia]+imgs[j])==0u)hit++;
if((y+g_pre_dw12_tbl[dib]+imgs[j])==0u)hit++;
}
}}
if(hit>=6u){c_base=cand;c_ok=1u;}
}
}(void)d_want;u32 cb=c_ok?c_base:base;
if(cb&1u)cb^=g0;
u32 want_b2=((k>>3u)^(k>>4u))&1u;
if(((cb>>2u)&1u)!=want_b2)cb^=g1;
g_pre_f13_base_tbl[k]=cb;
}g_pre_f13_b0=g_pre_f13_base_tbl[0];g_pre_f13_b1=g_pre_f13_base_tbl[1];g_pre_f13_b2=g_pre_f13_base_tbl[2];g_pre_f13_b3=g_pre_f13_base_tbl[3];g_pre_k32_fb_0=g_pre_f13_base_tbl[0];g_pre_k32_fb_x0=g_pre_f13_base_tbl[1]^g_pre_f13_base_tbl[0];g_pre_k32_fb_x1=g_pre_f13_base_tbl[2]^g_pre_f13_base_tbl[0];g_pre_k32_fb_x2=g_pre_f13_base_tbl[4]^g_pre_f13_base_tbl[0];g_pre_k32_fb_x3=g_pre_f13_base_tbl[8]^g_pre_f13_base_tbl[0];g_pre_k32_fb_x4=g_pre_f13_base_tbl[16]^g_pre_f13_base_tbl[0];return 1u;}LOCAL_NOINLINE u32 pp_eval_core(const u32 u[6],u32 ae0,u32 ae1,u32*og1,u32*og0,u64*oeff,u32*onz){
if(g_pp_eval_used>=PP_CAP_K20_EVAL_TOT){*og1=0u;*og0=0u;*oeff=0ULL;*onz=0u;return 0u;}
g_pp_eval_used++;
u32 dk=g_pre_dk,w17=g_pre_w17_ref,w16=g_pre_w16_l,k17=SHA256_K41[17];u32 A16=u[0],AL15=u[1],EL16=u[2],EL15=u[3],ER14=u[4],AL14=u[5];u32 AR15=AL15^g_pre_core_m_a19,AR14=AL14^dk,ER16=EL16^g_pre_core_m_e20;u32 ER15=EL15^g_pre_core_m_e19,EL14=ER14^g_pre_core_de18_xor;u32 A17_0=ae0+w17,E17_0=ae1+w17,a17s=A17_0-S0(A16);u32 T1L=a17s-MAJ(A16,AL15,AL14),T1R=a17s-MAJ(A16,AR15,AR14);u32 AL13=E17_0-T1L,AR13=E17_0-T1R;u32 EL13=T1L-S1(EL16)-CH(EL16,EL15,EL14)-(k17+w17);u32 ER13=T1R-S1(ER16)-CH(ER16,ER15,ER14)-(k17+w17+dk);u32 s1=0u,s0v=0u,nz=0u;
for(u32 m=0u;m<64u;m++){
u32 w=w16;
for(u32 b=0u;b<6u;b++)if((m>>b)&1u)w^=g_pp_h_k6[b];
u32 dd=w-w16,aL=A16+dd,eL=EL16+dd,eR=ER16+dd;
u32 t1L=EL13+S1(eL)+CH(eL,EL15,EL14)+k17,t1R=ER13+S1(eR)+CH(eR,ER15,ER14)+k17+dk;u32 caL=t1L+S0(aL)+MAJ(aL,AL15,AL14),caR=t1R+S0(aL)+MAJ(aL,AR15,AR14);u32 ceL=AL13+t1L,ceR=AR13+t1R;
if(caL!=caR||ceL!=ceR)continue;
u32 g1=0u,g0=0u;
pp_cnt_both(caL,ceL,aL&g_pre_core_xa,g_pre_core_xa,g_pre_core_me4,g_pre_core_ve4,&g1,&g0);
if(g1+g0)nz++;
s1+=g1;s0v+=g0;
}*og1=s1;*og0=s0v;*onz=nz;*oeff=((u64)s1<<16u)+33413ULL*(u64)s0v;return 1u;}LOCAL_NOINLINE void pp_top_insert(const pp_sol_t*s,u32*ntop){
for(u32 i=0u;i<*ntop;i++){
if(g_pp_top[i].ae0==s->ae0&&g_pp_top[i].ae1==s->ae1){
if(s->eff>g_pp_top[i].eff)g_pp_top[i]=*s;
return;
}}
if(*ntop<PP_CAP_K20_TOP){g_pp_top[(*ntop)++]=*s;}
else{
u32 wi=0u;
for(u32 i=1u;i<PP_CAP_K20_TOP;i++)if(g_pp_top[i].eff<g_pp_top[wi].eff)wi=i;
if(s->eff>g_pp_top[wi].eff)g_pp_top[wi]=*s;
}
}LOCAL_NOINLINE u32 pp_search_b5_k20(void){u32 cm[6]={g_pre_core_xa,g_pre_core_m_a19,g_pre_core_m_e20,g_pre_core_m_e19,g_pre_core_e1_20,0u};u32 cv[6]={g_pre_ring_apm,g_pre_core_a1_19,g_pre_core_e1_20,g_pre_core_e1_19,g_pre_core_e1_20,0u};u32 nf=0u;
for(u32 i=0u;i<6u;i++){
for(u32 b=0u;b<32u;b++){
u32 bit=1u<<b;
if((cm[i]&bit)==0u&&!(i==4u&&(bit&PP_U4_OUTER_BITS))){
g_pp_du[nf]=i;g_pp_db[nf]=b;nf++;
}}}
if(nf<=123u)return 0u;
u32 k_need=nf-123u;
u64 seed_iv=((u64)SHA256_IV[2]<<32u)|(u64)SHA256_IV[3];seed_iv^=((u64)g_pre_dk<<32u)^(u64)g_pre_w17_ref^((u64)g_pre_w16_l<<16u);u32 ntop=0u;
for(u32 rid=0u;rid<128u&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;rid++){
u64 rng=seed_iv^((u64)(rid+1u)*0x9e3779b97f4a7c15ULL);
u32 cur_u[6],best_u[6];
for(u32 i=0u;i<6u;i++){cur_u[i]=((u32)pp_sm64(&rng)&~cm[i])|cv[i];best_u[i]=cur_u[i];}
u32 cur_ae0=(u32)pp_sm64(&rng),cur_ae1=(u32)pp_sm64(&rng);
u32 best_ae0=cur_ae0,best_ae1=cur_ae1;u32 bg1=0u,bg0=0u,bnz=0u;u64 cur_eff=0ULL,best_eff=0ULL;(void)pp_eval_core(cur_u,cur_ae0,cur_ae1,&bg1,&bg0,&cur_eff,&bnz);best_eff=cur_eff;u64 T_q=(900000ULL<<16u)>>(rid&3u);
for(u32 step=0u;step<1500u&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;step++){
if(step==1000u){
for(u32 i=0u;i<6u;i++)cur_u[i]=best_u[i];
cur_ae0=best_ae0;cur_ae1=best_ae1;cur_eff=best_eff;
T_q=80000ULL<<16u;}
u32 nu[6];for(u32 i=0u;i<6u;i++)nu[i]=cur_u[i];
u32 na0=cur_ae0,na1=cur_ae1,mv=(u32)(pp_sm64(&rng)%100u);
if(mv<55u){u32 j=(u32)(pp_sm64(&rng)%nf);nu[g_pp_du[j]]^=1u<<g_pp_db[j];}
else if(mv<73u)na0^=1u<<(pp_sm64(&rng)&31u);
else if(mv<91u)na1^=1u<<(pp_sm64(&rng)&31u);
else{u32 b=(u32)(pp_sm64(&rng)&31u);na0^=1u<<b;na1^=1u<<b;}
u32 ng1=0u,ng0=0u,nnz=0u;u64 neff=0ULL;
(void)pp_eval_core(nu,na0,na1,&ng1,&ng0,&neff,&nnz);u64 ur=pp_sm64(&rng)>>32u;
if(neff>=cur_eff||(cur_eff>0ULL&&pp_accept_int(cur_eff-neff,T_q,ur))){
for(u32 i=0u;i<6u;i++)cur_u[i]=nu[i];
cur_ae0=na0;cur_ae1=na1;cur_eff=neff;
if(neff>best_eff){
best_eff=neff;bg1=ng1;bg0=ng0;bnz=nnz;
for(u32 i=0u;i<6u;i++)best_u[i]=nu[i];
best_ae0=na0;best_ae1=na1;
}}T_q=(T_q*64800ULL)>>16u;}
pp_sol_t rec;for(u32 i=0u;i<6u;i++)rec.u[i]=best_u[i];
rec.ae0=best_ae0;rec.ae1=best_ae1;rec.g1=bg1;rec.g0=bg0;rec.nz=bnz;rec.eff=best_eff;
pp_top_insert(&rec,&ntop);}
if(ntop==0u)return 0u;
for(u32 i=0u;i<ntop;i++)for(u32 j=i+1u;j<ntop;j++){
if(g_pp_top[j].eff>g_pp_top[i].eff){pp_sol_t t=g_pp_top[i];g_pp_top[i]=g_pp_top[j];g_pp_top[j]=t;}
}
u64 best_pop_eff=0ULL;u32 best_ae0=g_pp_top[0].ae0,best_ae1=g_pp_top[0].ae1;u32 best_pm[6],best_pv[6],tg1=0u,tg0=0u,tnz=0u;
for(u32 i=0u;i<6u;i++){best_pm[i]=cm[i];best_pv[i]=cv[i];}
u32 n_pk=(ntop<4u)?ntop:4u;
for(u32 pi=0u;pi<n_pk&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;pi++){
pp_sol_t*pk=&g_pp_top[pi];
u32 cu[192],cb[192];u64 cs[192];
for(u32 j=0u;j<nf;j++){
cu[j]=g_pp_du[j];cb[j]=g_pp_db[j];
u32 tmp[6];for(u32 i=0u;i<6u;i++)tmp[i]=pk->u[i];
tmp[cu[j]]^=1u<<cb[j];
u64 ev=0ULL;(void)pp_eval_core(tmp,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);cs[j]=(pk->eff>ev)?(pk->eff-ev):0ULL;}
for(u32 i=0u;i<nf;i++)for(u32 j=i+1u;j<nf;j++){
if(cs[j]>cs[i]){
u64 tv=cs[i];cs[i]=cs[j];cs[j]=tv;
u32 ti=cu[i];cu[i]=cu[j];cu[j]=ti;u32 tb=cb[i];cb[i]=cb[j];cb[j]=tb;}}u32 pool_n=(nf<64u)?nf:64u;u32 cur_pm[6],cur_pv[6],used[64];
for(u32 i=0u;i<6u;i++){cur_pm[i]=cm[i];cur_pv[i]=cv[i];}
for(u32 j=0u;j<64u;j++)used[j]=0u;
for(u32 st=0u;st<k_need&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;st++){
u32 bj=pool_n,bpol=0u;u64 best_sum=0ULL;
for(u32 j=0u;j<pool_n&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;j++){
if(used[j])continue;
u32 bit=1u<<cb[j],pol=(pk->u[cu[j]]&bit)?1u:0u;
u32 tm[6],tv[6];for(u32 i=0u;i<6u;i++){tm[i]=cur_pm[i];tv[i]=cur_pv[i];}
tm[cu[j]]|=bit;if(pol)tv[cu[j]]|=bit;
u64 sum_e=0ULL;
for(u32 ci=0u;ci<96u&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;ci++){
u64 crng=seed_iv^((u64)(ci+1u)*0x94d049bb133111ebULL)^(u64)st;
u32 su[6];for(u32 i=0u;i<6u;i++)su[i]=((u32)pp_sm64(&crng)&~tm[i])|tv[i];
_cs
sum_e+=ev;}
if(bj==pool_n||sum_e>best_sum){best_sum=sum_e;bj=j;bpol=pol;}
}
if(bj==pool_n)break;
used[bj]=1u;
u32 bit=1u<<cb[bj];cur_pm[cu[bj]]|=bit;if(bpol)cur_pv[cu[bj]]|=bit;
}
u64 pe=0ULL;
for(u32 ci=0u;ci<PP_CAP_K20_POP&&g_pp_eval_used<PP_CAP_K20_EVAL_TOT;ci++){
u64 crng=seed_iv^((u64)(ci+1u)*0xbf58476d1ce4e5b9ULL);
u32 su[6];for(u32 i=0u;i<6u;i++)su[i]=((u32)pp_sm64(&crng)&~cur_pm[i])|cur_pv[i];
_cs
pe+=ev;}
if(pe>=best_pop_eff){
best_pop_eff=pe;best_ae0=pk->ae0;best_ae1=pk->ae1;
for(u32 i=0u;i<6u;i++){best_pm[i]=cur_pm[i];best_pv[i]=cur_pv[i];}
}
}u32 km[6],kv[6],free_tot=0u;
for(u32 i=0u;i<6u;i++){
km[i]=best_pm[i]&~cm[i];
kv[i]=best_pv[i]&km[i];free_tot+=32u-pp_popcnt32(cm[i]|km[i]);}
if((km[4]&PP_U4_OUTER_BITS)!=0u||free_tot<128u)return 0u;
g_pre_ring_ca=best_ae0;g_pre_ring_ce=best_ae1;
g_pre_cg_m0=km[0];g_pre_cg_m1=km[1];g_pre_cg_m2=km[2];g_pre_cg_m3=km[3];g_pre_cg_m4=km[4];g_pre_cg_m5=km[5];g_pre_cg_v0=kv[0];g_pre_cg_v1=kv[1];g_pre_cg_v2=kv[2];g_pre_cg_v3=kv[3];g_pre_cg_v4=kv[4];g_pre_cg_v5=kv[5];g_pre_fm0=~(cm[0]|km[0]);g_pre_fm1=~(cm[1]|km[1]);g_pre_fm2=~(cm[2]|km[2]);g_pre_fm3=~(cm[3]|km[3]);g_pre_fm4=~(cm[4]|km[4]|PP_U4_OUTER_BITS);g_pre_fm5=~(cm[5]|km[5]);g_pre_k20_free=free_tot;return 1u;}LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){u32 imgs[8];g_pp_eval_used=0u;
if(!pp_search_dk())return 0u;
if(!pp_search_core())return 0u;
if(!pp_derive_d16_d12_w17(imgs))return 0u;
g_pre_im0=imgs[0];g_pre_im1=imgs[1];g_pre_im2=imgs[2];g_pre_im3=imgs[3];
g_pre_im4=imgs[4];g_pre_im5=imgs[5];g_pre_im6=imgs[6];g_pre_im7=imgs[7];
if(!pp_search_fam0_and_k32_fb32(imgs))return 0u;
if(!pp_search_b5_k20())return 0u;
return 1u;
}
_Static_assert(R41_CORE_BANK>=64u,"R41_CORE_BANK min");
#if !R41_USE_BATCHER
_Static_assert(R41_MAX_CORES<=R41_CORE_BANK,"R41_MAX_CORES fits in R41_CORE_BANK");
#endif
_Static_assert((R41_BL_BITS==512u&&R41_BL_MASK==511u)||(R41_BL_BITS==1024u&&R41_BL_MASK==1023u)||(R41_BL_BITS==2048u&&R41_BL_MASK==2047u),"Bloom ab=9/10/11");
_Static_assert((R41_HT_BITS&(R41_HT_BITS-1u))==0u,"HT power of two");
_Static_assert(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
typedef struct{u8 v;}w_u1_t;typedef struct{u8 v;}w_u8_t;typedef struct{u32 v;}w_u32_t;typedef struct{u64 v;}w_u64_t;typedef struct{u32 AL9,AR9,AL8,AR8,AL7,AR7;u32 EL12,ER12,EL11,ER11;u32 T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R;u32 T1_9_Lb,T1_9_Rb,CE9_Lb,CE9_Rb;u32 EL10_b,ER10_b;u32 w15,w14,w13;u32 t4;u32 kz0,kz1,kz2,kz3,s_ctr0,s_ctr1,s_ctr2;u16 s_age,d13_id;u8 uw;}f13_surv_t;static f13_surv_t g_surv_f13;static f13_surv_t g_surv_f13_arr[P1_CAP_F13]__attribute__((aligned(32)));static u32 g_win_n_eq11=0u,g_win_n_r10=0u,g_win_n_s3=0u,g_win_n_r6=0u;static u32 g_p2_w1_base=0u,g_p2_w3_base=0u,g_p2_w5_base=0u,g_p2_w6_base=0u;static u32 g_p2_ctr0=0u,g_p2_ctr1=0u,g_p2_ctr2=0u,g_p2_ctr3=0u;
#if !R41_USE_BATCHER
static u32 g_c_CV1_0[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_A40[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_0[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_1[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_2[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_3[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_4[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_5[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_6[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_S5_7[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_5[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_6[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_7[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_8[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_9[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_10[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_11[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_12[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_13[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_14[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WL_15[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WR_7[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WR_8[R41_CORE_BANK]__attribute__((aligned(32)));static u32 g_c_WR_9[R41_CORE_BANK]__attribute__((aligned(32)));static u16 g_c_D13_ID[R41_CORE_BANK]__attribute__((aligned(32)));static b1 g_bloom0[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom1[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom2[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom3[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom4[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom5[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom6[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom7[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom8[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom9[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom10[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom11[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom12[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom13[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom14[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom15[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom16[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom17[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom18[R41_BL_BITS]__attribute__((aligned(32)));static b1 g_bloom19[R41_BL_BITS]__attribute__((aligned(32)));static u16 g_ht_idx[R41_HT_BITS]__attribute__((aligned(32)));
#endif
static w_u32_t g_r12_r11_union[2u*P1_OUT_CAP_HOST]__attribute__((aligned(32)));static w_u32_t g_s3_w9_w8_union[2u*P1_S3_ROOT_CAP]__attribute__((aligned(32)));static w_u64_t g_ext_reach[64]__attribute__((aligned(32)));static w_u64_t g_ext_valid[64]__attribute__((aligned(32)));static w_u8_t g_ext_stk_su[64]__attribute__((aligned(32)));static w_u1_t g_f7_be1[32]__attribute__((aligned(32)));static w_u1_t g_f7_be2[32];static w_u1_t g_f7_br[32]__attribute__((aligned(32)));static w_u1_t g_f7_c1b[32];static w_u1_t g_f7_c1e[32]__attribute__((aligned(32)));static w_u1_t g_f7_c2b[32];static w_u1_t g_f7_c2e[32]__attribute__((aligned(32)));static w_u1_t g_f7_rm[32];static w_u1_t g_f7_reach[1024]__attribute__((aligned(32)));static w_u1_t g_f7_valid[1024];static w_u8_t g_f7_stk_st[64]__attribute__((aligned(32)));static w_u8_t g_f7_stk_u[64];static w_u32_t g_f7_stk_acc[64];static w_u8_t g_s3_dw_hi[16]__attribute__((aligned(32)));static w_u8_t g_s3_k_lo[16];static w_u8_t g_s3_chd[16];static w_u8_t g_s3_s0L_b[16]__attribute__((aligned(32)));static w_u8_t g_s3_s0R_b[16];static w_u1_t g_s3_dp[128]__attribute__((aligned(32)));static w_u1_t g_s3_valid[128];static w_u8_t g_s3_stk_st[64]__attribute__((aligned(32)));static w_u8_t g_s3_stk_u[64];static w_u32_t g_s3_stk_acc[64];static u32 g_ncores=0u;
#if R41_USE_BATCHER
#define R41_CHUNK_CORES (R41_MAX_CORES / R41_CHUNKS_C)
#define R41_MRG_LEN (R41_CHUNK_CORES + R41_BATCH_B)
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#ifndef R41_V4_A3ALU_V10_C_INC
#define R41_V4_A3ALU_V10_C_INC
#ifndef R41_V10_Z15
#define R41_V10_Z15 12u
#endif
#ifndef R41_V10_K_SORT
#define R41_V10_K_SORT 24u
#endif
#ifndef R41_V10_USE_LOOP
#define R41_V10_USE_LOOP 0u
#endif
_Static_assert(R41_V10_Z15<=26u,"R41_V10_Z15 must leave >=64 draws/outer for Batcher sub64");
_Static_assert(R41_V10_K_SORT==24u||R41_V10_K_SORT==28u||R41_V10_K_SORT==31u||R41_V10_K_SORT==32u,
"R41_V10_K_SORT must be in {24,28,31,32}");
#define R41_V10_DRAWS_PER_OUTER (1u << (32u - R41_V10_Z15))
#define R41_V10_SUBS_PER_OUTER  (R41_V10_DRAWS_PER_OUTER / 64u)
#define R41_V10_LO_MASK         ((R41_V10_Z15 == 0u) ? 0u : ((1u << R41_V10_Z15) - 1u))
ALWAYS_INLINE u32 r41_v10_rotr(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}ALWAYS_INLINE u32 r41_v10_S0(u32 x){return r41_v10_rotr(x,2u)^r41_v10_rotr(x,13u)^r41_v10_rotr(x,22u);}ALWAYS_INLINE u32 r41_v10_S1(u32 x){return r41_v10_rotr(x,6u)^r41_v10_rotr(x,11u)^r41_v10_rotr(x,25u);}ALWAYS_INLINE u32 r41_v10_s0(u32 x){return r41_v10_rotr(x,7u)^r41_v10_rotr(x,18u)^(x>>3u);}ALWAYS_INLINE u32 r41_v10_s1(u32 x){return r41_v10_rotr(x,17u)^r41_v10_rotr(x,19u)^(x>>10u);}ALWAYS_INLINE u32 r41_v10_ch(u32 e,u32 f,u32 g){return g^(e&(f^g));}ALWAYS_INLINE u32 r41_v10_maj_x(u32 a,u32 b,u32 xbc,u32*xn_out){u32 xn=a^b;*xn_out=xn;return b^(xn&xbc);}ALWAYS_INLINE void r41_v10_csa3(u32 a,u32 b,u32 c,u32*s_out,u32*c_out){u32 t=a^b;*s_out=t^c;*c_out=((a&b)|(t&c))<<1u;}ALWAYS_INLINE void r41_v10_csa_k(u32 a,u32 b,u32 k,u32*s_out,u32*c_out){u32 t=a^b;*s_out=t^k;*c_out=((a&b)|(t&k))<<1u;}
ALWAYS_INLINE u32 r41_v10_add3v(u32 a,u32 b,u32 c){u32 s,co;r41_v10_csa3(a,b,c,&s,&co);return s+co;}ALWAYS_INLINE u32 r41_v10_add4v(u32 a,u32 b,u32 c,u32 d){u32 s0,c0,s1,c1;r41_v10_csa3(a,b,c,&s0,&c0);r41_v10_csa3(s0,c0,d,&s1,&c1);return s1+c1;}ALWAYS_INLINE u32 r41_v10_add_k4v(u32 a,u32 b,u32 c,u32 d,u32 k){u32 s0,c0,s1,c1,s2,c2;r41_v10_csa_k(a,b,k,&s0,&c0);r41_v10_csa3(s0,c0,c,&s1,&c1);r41_v10_csa3(s1,c1,d,&s2,&c2);return s2+c2;}ALWAYS_INLINE u32 r41_v10_add9v(u32 x0,u32 x1,u32 x2,u32 x3,u32 x4,u32 x5,u32 x6,u32 x7,u32 x8){u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5,s6,c6;r41_v10_csa3(x0,x1,x2,&s0,&c0);r41_v10_csa3(x3,x4,x5,&s1,&c1);r41_v10_csa3(x6,x7,x8,&s2,&c2);r41_v10_csa3(s0,c0,s1,&s3,&c3);r41_v10_csa3(c1,s2,c2,&s4,&c4);r41_v10_csa3(s3,c3,s4,&s5,&c5);r41_v10_csa3(s5,c5,c4,&s6,&c6);return s6+c6;}ALWAYS_INLINE u32 r41_v10_key(u32 a40_f,u32 is_core){
#if R41_V10_K_SORT == 32u
(void)is_core;return a40_f;
#else
return((a40_f>>(32u-R41_V10_K_SORT))<<1u)|is_core;
#endif
}ALWAYS_INLINE u32 r41_v10_w15_from_bi(u32 sb_base,u32 bi){u32 bi_lo_hit=sb_base+(bi>>6u);u32 idx=bi&63u;u32 q_mid=idx>>3u;u32 q3=idx&7u;return(((bi_lo_hit<<3u)|q_mid)<<R41_V10_Z15)|(q3<<29u);}typedef struct{u32 a4,b4,c4,d4,e4,f4,g4,h4;u32 w1,w3,c17;}r41_v10_r4_t;typedef struct{u32 a15,b15,c15,d15,e15,f15,g15;u32 a16_base,e16_base,e16_0_k19_base;u32 c17,c19,w5;u32 a15_xor_b15,e15_xor_f15;u32 c_r16,d_r16,c_r17,c_r18;u32 ch16_lo,maj16_lo;u32 w6;}r41_v10_hoist_t;ALWAYS_INLINE void r41_v10_hoist_r0_3(u32 w1,u32 w3,r41_v10_r4_t*r4){static const u32 k4[4]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u};u32 w0=0u-r41_v10_s0(w1);u32 w2=0u-r41_v10_s0(w3);u32 bw[4]={w0,w1,w2,w3};u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3;u32 e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
for(u32 r=0u;r<4u;r++){
u32 t1=h+r41_v10_S1(e)+r41_v10_ch(e,f,g)+k4[r]+bw[r];
u32 t2=r41_v10_S0(a)+((a&b)^(a&c)^(b&c));h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}r4->a4=a;r4->b4=b;r4->c4=c;r4->d4=d;r4->e4=e;r4->f4=f;r4->g4=g;r4->h4=h;r4->w1=w1;r4->w3=w3;r4->c17=r41_v10_s0(w2)+w1;}LOCAL_NOINLINE void r41_v10_hoist_r4_15(const r41_v10_r4_t*r4,u32 w5,u32 w6,r41_v10_hoist_t*ho){static const u32 k4_15[12]={0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u};u32 w4=0u-r41_v10_s0(w5);u32 a=r4->a4,b=r4->b4,c=r4->c4,d=r4->d4,e=r4->e4,f=r4->f4,g=r4->g4,h=r4->h4;
for(u32 r=4u;r<15u;r++){
u32 wr=(r==4u)?w4:((r==5u)?w5:((r==6u)?w6:0u));
u32 t1=h+r41_v10_S1(e)+r41_v10_ch(e,f,g)+k4_15[r-4u]+wr;u32 t2=r41_v10_S0(a)+((a&b)^(a&c)^(b&c));h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}u32 t1_15_b=h+r41_v10_S1(e)+r41_v10_ch(e,f,g)+k4_15[11];u32 t2_15=r41_v10_S0(a)+((a&b)^(a&c)^(b&c));u32 a16_b=t1_15_b+t2_15;u32 e16_b=d+t1_15_b;u32 c19=r41_v10_s0(w4)+r4->w3;u32 ab15=a&b;ho->a15=a;ho->b15=b;ho->c15=c;ho->d15=d;ho->e15=e;ho->f15=f;ho->g15=g;ho->a16_base=a16_b;ho->e16_base=e16_b;ho->e16_0_k19_base=e16_b+c19+0x240ca1ccu;ho->c17=r4->c17;ho->c19=c19;ho->w5=w5+r41_v10_s0(w6);ho->w6=w6;ho->a15_xor_b15=a^b;ho->e15_xor_f15=e^f;ho->c_r16=g+0xe49b69c1u+ab15;ho->d_r16=c-ab15;ho->c_r17=f+0xefbe4786u+r4->c17;ho->c_r18=e+0x0fc19dc6u;ho->ch16_lo=(f^(e16_b&(e^f)))&R41_V10_LO_MASK;ho->maj16_lo=(a16_b&(a^b))&R41_V10_LO_MASK;}ALWAYS_INLINE void r41_v10_hoist_full(u32 w1,u32 w3,u32 w5,r41_v10_hoist_t*ho){r41_v10_r4_t r4;r41_v10_hoist_r0_3(w1,w3,&r4);
r41_v10_hoist_r4_15(&r4,w5,0u,ho);}
#define R41_V10_RND_K(wk, kv) do { \
u32 _t1=r41_v10_add_k4v(h,r41_v10_S1(e),r41_v10_ch(e,f,g),(wk),(kv));\
u32 _xn,_mj=r41_v10_maj_x(a,b,xab,&_xn);xab=_xn;\
u32 _na=r41_v10_add3v(_t1,r41_v10_S0(a),_mj);\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_na;\
}while(0)
ALWAYS_INLINE u32 r41_v10_r17_40_from_base(const r41_v10_hoist_t*ho,u32 w15,u32 s1w15,u32 s0w15,u32 a16,u32 e16,u32 e16k19,u32 e17,u32 a17){u32 a=a17,b=a16,c=ho->a15,d=ho->b15;u32 e=e17,f=e16,g=ho->e15,h=ho->f15;u32 xab=a16^ho->a15;u32 w17=s1w15+ho->c17;{u32 _t1=r41_v10_add4v(ho->c_r17,s1w15,r41_v10_S1(e),r41_v10_ch(e,f,g));_ae _af _ag{u32 _t1=r41_v10_add3v(ho->c_r18,r41_v10_S1(e),r41_v10_ch(e,f,g));_ae _af _ag u32 s1w17=r41_v10_s1(w17),w19=s1w17+ho->c19;{u32 _t1=r41_v10_add4v(e16k19,s1w17,r41_v10_S1(e),r41_v10_ch(e,f,g));_ae _af _ag{u32 _t1=r41_v10_add_k4v(h,r41_v10_S1(e),r41_v10_ch(e,f,g),0u,0x2de92c6fu);_ae _af _ag u32 w21=r41_v10_s1(w19)+ho->w5;R41_V10_RND_K(w21,0x4a7484aau);u32 w22=w15+ho->w6;R41_V10_RND_K(w22,0x5cb0a9dcu);u32 w23=r41_v10_s1(w21);R41_V10_RND_K(w23,0x76f988dau);u32 w24=r41_v10_s1(w22)+w17;R41_V10_RND_K(w24,0x983e5152u);
u32 w25=r41_v10_s1(w23);R41_V10_RND_K(w25,0xa831c66du);u32 w26=r41_v10_s1(w24)+w19;R41_V10_RND_K(w26,0xb00327c8u);u32 w27=r41_v10_s1(w25);R41_V10_RND_K(w27,0xbf597fc7u);u32 w28=r41_v10_s1(w26)+w21;R41_V10_RND_K(w28,0xc6e00bf3u);u32 w29=r41_v10_s1(w27)+w22;R41_V10_RND_K(w29,0xd5a79147u);u32 w30=r41_v10_add3v(r41_v10_s1(w28),w23,s0w15);R41_V10_RND_K(w30,0x06ca6351u);u32 w31=r41_v10_add3v(r41_v10_s1(w29),w24,w15);R41_V10_RND_K(w31,0x14292967u);u32 s0w17=r41_v10_s0(w17),s0w19=r41_v10_s0(w19),s0w21=r41_v10_s0(w21);u32 w32=r41_v10_add3v(r41_v10_s1(w30),w25,s0w17);R41_V10_RND_K(w32,0x27b70a85u);u32 w33=r41_v10_add3v(r41_v10_s1(w31),w26,w17);R41_V10_RND_K(w33,0x2e1b2138u);u32 w34=r41_v10_add3v(r41_v10_s1(w32),w27,s0w19);R41_V10_RND_K(w34,0x4d2c6dfcu);u32 w35=r41_v10_add3v(r41_v10_s1(w33),w28,w19);R41_V10_RND_K(w35,0x53380d13u);
u32 w36=r41_v10_add3v(r41_v10_s1(w34),w29,s0w21);R41_V10_RND_K(w36,0x650a7354u);u32 w37=r41_v10_add4v(r41_v10_s1(w35),w30,r41_v10_s0(w22),w21);R41_V10_RND_K(w37,0x766a0abbu);u32 w38=r41_v10_add4v(r41_v10_s1(w36),w31,r41_v10_s0(w23),w22);R41_V10_RND_K(w38,0x81c2c92eu);u32 w39=r41_v10_add4v(r41_v10_s1(w37),w32,r41_v10_s0(w24),w23);R41_V10_RND_K(w39,0x92722c85u);u32 xn_dummy;u32 mj40=r41_v10_maj_x(a,b,xab,&xn_dummy);return r41_v10_add9v(h,r41_v10_S1(e),r41_v10_ch(e,f,g),r41_v10_S0(a),mj40,r41_v10_s1(w38),w33,r41_v10_s0(w25),w24);}
#undef R41_V10_RND_K
ALWAYS_INLINE u32 r41_v10_eval_1lane(const r41_v10_hoist_t*ho,u32 w15){u32 a16=ho->a16_base+w15;u32 e16=ho->e16_base+w15;u32 e16k19=ho->e16_0_k19_base+w15;u32 ch16=ho->ch16_lo|((ho->f15^(e16&ho->e15_xor_f15))&~R41_V10_LO_MASK);u32 maj16=ho->maj16_lo|((a16&ho->a15_xor_b15)&~R41_V10_LO_MASK);u32 t1_16=r41_v10_add3v(ho->c_r16,r41_v10_S1(e16),ch16);u32 e17=ho->d_r16+t1_16;u32 a17=r41_v10_add3v(t1_16,r41_v10_S0(a16),maj16);return r41_v10_r17_40_from_base(ho,w15,r41_v10_s1(w15),r41_v10_s0(w15),a16,e16,e16k19,e17,a17);}ALWAYS_INLINE void r41_v10_r16_diff_q1(_aa _ab _ac u32 g153=((a16_0>>29u)&1u)^((a16_0>>30u)&1u);u32 g154=((a16_0>>29u)&1u)&((a16_0>>30u)&1u);u32 g155=((a16_0>>31u)&1u)^g154;u32 g156=((e16_0>>29u)&1u)^((e16_0>>30u)&1u);
u32 g157=((e16_0>>29u)&1u)&((e16_0>>30u)&1u);u32 g158=((e16_0>>31u)&1u)^g157;u32 g159=((k19_0>>29u)&1u)^((k19_0>>30u)&1u);u32 g160=((k19_0>>29u)&1u)&((k19_0>>30u)&1u);u32 g161=((k19_0>>31u)&1u)^g160;u32 g162=((a16_0>>30u)&1u)^g153;u32 g163=((a16_0>>31u)&1u)^g155;u32 g164=((e16_0>>30u)&1u)^g156;_ah _ai _aj _ct _ak _cu _al _am _an _ao _ap _aq _ar _as _at _au _av _aw _ax _ay _az _aA _aB _aC _aD _aE _aF _aG _aH _aI _aJ _aK _aL _aM _aN _aO _aP _aQ _aR _aS _aT _aU _aV _aW _aX _aY _aZ _ba _bb _bc _bd _be _bf _bg _bh _bi _bj _bk _bl _bm _bn _bo _bp _bq _br _bs _bt _bu _bv _bw _bx _by _bz _bA _bB _bC _bD _bE _bF _bG _bH _bI _bJ _bK _bL _bM _bN _bO _bP _bQ _bR _bS _bT _bU _bV _bW _bX _bY _bZ _ca _cb _cc _cv _cw _cx _cd _ce}ALWAYS_INLINE void r41_v10_r16_diff_q2(_aa _ab _ac
u32 g153=((a16_0>>30u)&1u)^((a16_0>>31u)&1u);u32 g154=((e16_0>>30u)&1u)^((e16_0>>31u)&1u);u32 g155=((k19_0>>30u)&1u)^((k19_0>>31u)&1u);u32 g156=((a16_0>>31u)&1u)^g153;_cy _cz _cA _cB _cC _cD _cE _cF _cG _cH _cI _cJ _cK _cM _cN _cO _cP _cQ _cS _cT _cU _cV _cW _cX _cY _cZ _da _db _dc _dd _de _df _dg _dh _di _dj _dk _dl _dm _dn _do _dp _dq _dr _ds _dt _du _dv _dw _dx _dy _dz _dA _dB _dC _dD _dE _dF _dG _dH _dI _dJ _dK _dL _dM _dN _dO _dP _dQ _dR _dS _dT _dU _dV _dW _dX _dY _dZ _ea _eb _ec _ed _ee _ef _eg _eh _ei}ALWAYS_INLINE void r41_v10_r16_diff_q3(_aa _ab _ac u32 g153=((a16_0>>29u)&1u)^((a16_0>>30u)&1u);u32 g154=((a16_0>>29u)&1u)|((a16_0>>30u)&1u);u32 g155=((a16_0>>31u)&1u)^g154;u32 g156=((e16_0>>29u)&1u)^((e16_0>>30u)&1u);
u32 g157=((e16_0>>29u)&1u)|((e16_0>>30u)&1u);u32 g158=((e16_0>>31u)&1u)^g157;u32 g159=((k19_0>>29u)&1u)^((k19_0>>30u)&1u);u32 g160=((k19_0>>29u)&1u)|((k19_0>>30u)&1u);u32 g161=((k19_0>>31u)&1u)^g160;u32 g162=((a16_0>>30u)&1u)^(g153^1u);u32 g163=((a16_0>>31u)&1u)^g155;u32 g164=((e16_0>>30u)&1u)^(g156^1u);_ah _ai _aj _ej _ak _ek _al _am _an _ao _ap _aq _ar _as _at _au _av _aw _ax _ay _az _aA _aB _aC _aD _aE _aF _aG _aH _aI _aJ _aK _aL _aM _aN _aO _aP _aQ _aR _aS _aT _aU _aV _aW _aX _aY _aZ _ba _bb _bc _bd _be _bf _bg _bh _bi _bj _bk _bl _bm _bn _bo _bp _bq _br _bs _bt _bu _bv _bw _bx _by _bz _bA _bB _bC _bD _bE _bF _bG _bH _bI _bJ _bK _bL _bM _bN _bO _bP _bQ _bR _bS _bT _bU _bV _bW _bX _bY _bZ _ca _cb _cc _el _em _en _cd _ce}ALWAYS_INLINE void r41_v10_r16_diff_q4(_aa _ab _ac
u32 g153=((e16_0>>29u)&1u)&((exf>>29u)&1u);u32 g154=((f15>>29u)&1u)^g153;u32 g155=((e16_0>>30u)&1u)&((exf>>30u)&1u);u32 g156=((f15>>30u)&1u)^g155;u32 g157=(((e16_0>>31u)&1u)^1u)&((exf>>31u)&1u);u32 g158=((f15>>31u)&1u)^g157;u32 g159=((a16_0>>29u)&1u)&((axb>>29u)&1u);u32 g160=((a16_0>>30u)&1u)&((axb>>30u)&1u);u32 g161=(((a16_0>>31u)&1u)^1u)&((axb>>31u)&1u);u32 g162=(((bS1>>6u)&1u)^1u)^((e17_0>>7u)&1u);u32 g163=(((bS1>>6u)&1u)^1u)|((e17_0>>7u)&1u);u32 g164=((e17_0>>6u)&1u)^(g162^1u);u32 g165=((e17_0>>6u)&1u)&(g162^1u);u32 g166=((e17_0>>8u)&1u)^g163;u32 g167=((e17_0>>8u)&1u)|g163;u32 g168=g165^(g166^1u);u32 g169=g165&(g166^1u);u32 g170=((e17_0>>9u)&1u)^g167;u32 g171=((e17_0>>9u)&1u)|g167;u32 g172=g169^(g170^1u);u32 g173=g169&(g170^1u);u32 g174=((e17_0>>10u)&1u)^g171;u32 g175=((e17_0>>10u)&1u)|g171;u32 g176=g173^(g174^1u);
u32 g177=g173&(g174^1u);u32 g178=((e17_0>>11u)&1u)^g175;u32 g179=((e17_0>>11u)&1u)|g175;u32 g180=g177^(g178^1u);u32 g181=g177&(g178^1u);u32 g182=((e17_0>>12u)&1u)^g179;u32 g183=((e17_0>>12u)&1u)|g179;u32 g184=g181^(g182^1u);u32 g185=g181&(g182^1u);u32 g186=((e17_0>>13u)&1u)^g183;u32 g187=((e17_0>>13u)&1u)|g183;u32 g188=g185^(g186^1u);u32 g189=g185&(g186^1u);u32 g190=((e17_0>>14u)&1u)^g187;u32 g191=((e17_0>>14u)&1u)|g187;u32 g192=g189^(g190^1u);u32 g193=g189&(g190^1u);u32 g194=((e17_0>>15u)&1u)^g191;u32 g195=((e17_0>>15u)&1u)|g191;u32 g196=g193^(g194^1u);u32 g197=g193&(g194^1u);u32 g198=((e17_0>>16u)&1u)^g195;u32 g199=((e17_0>>16u)&1u)|g195;u32 g200=g197^(g198^1u);u32 g201=g197&(g198^1u);u32 g202=((e17_0>>17u)&1u)^g199;u32 g203=((e17_0>>17u)&1u)|g199;u32 g204=g201^(g202^1u);u32 g205=g201&(g202^1u);u32 g206=((e17_0>>18u)&1u)^g203;u32 g207=((e17_0>>18u)&1u)|g203;u32 g208=g205^(g206^1u);
u32 g209=g205&(g206^1u);u32 g210=((e17_0>>19u)&1u)^g207;u32 g211=((e17_0>>19u)&1u)|g207;u32 g212=g209^(g210^1u);u32 g213=g209&(g210^1u);u32 g214=((e17_0>>20u)&1u)^g211;u32 g215=g213^g214;u32 g216=((e17_0>>20u)&1u)&g211;u32 g217=g213&g214;u32 g218=g216|g217;u32 g219=(((bS1>>20u)&1u)^1u)^((e17_0>>21u)&1u);u32 g220=(((bS1>>20u)&1u)^1u)|((e17_0>>21u)&1u);u32 g221=g218^(g219^1u);u32 g222=g218&(g219^1u);u32 g223=((e17_0>>22u)&1u)^g220;u32 g224=((e17_0>>22u)&1u)|g220;u32 g225=g222^(g223^1u);u32 g226=g222&(g223^1u);u32 g227=((e17_0>>23u)&1u)^g224;u32 g228=((e17_0>>23u)&1u)|g224;u32 g229=g226^(g227^1u);u32 g230=g226&(g227^1u);u32 g231=((e17_0>>24u)&1u)^g228;u32 g232=((e17_0>>24u)&1u)|g228;u32 g233=g230^(g231^1u);u32 g234=g230&(g231^1u);u32 g235=((e17_0>>25u)&1u)^g232;u32 g236=g234^g235;
u32 g237=((e17_0>>25u)&1u)&g232;u32 g238=g234&g235;u32 g239=g237|g238;u32 g240=(((bS1>>25u)&1u)^1u)^((e17_0>>26u)&1u);u32 g241=(((bS1>>25u)&1u)^1u)|((e17_0>>26u)&1u);u32 g242=g239^(g240^1u);u32 g243=g239&(g240^1u);u32 g244=((e17_0>>27u)&1u)^g241;u32 g245=((e17_0>>27u)&1u)|g241;u32 g246=g243^(g244^1u);u32 g247=g243&(g244^1u);u32 g248=((e17_0>>28u)&1u)^g245;u32 g249=((e17_0>>28u)&1u)|g245;u32 g250=g247^(g248^1u);u32 g251=g247&(g248^1u);u32 g252=((e17_0>>29u)&1u)^g154;u32 g253=(((bCH>>29u)&1u)^1u)^g252;u32 g254=((e17_0>>29u)&1u)&g154;u32 g255=(((bCH>>29u)&1u)^1u)&g252;u32 g256=g254|g255;u32 g257=g249^g251;u32 g258=g253^g257;u32 g259=g249&g251;u32 g260=g253&g257;u32 g261=g259|g260;u32 g262=((e17_0>>30u)&1u)^g156;u32 g263=(((bCH>>30u)&1u)^1u)^g262;u32 g264=((e17_0>>30u)&1u)&g156;u32 g265=(((bCH>>30u)&1u)^1u)&g262;u32 g266=g264|g265;u32 g267=g256^g261;u32 g268=g263^g267;
u32 g269=g256&g261;u32 g270=g263&g267;u32 g271=g269|g270;u32 g272=((e17_0>>31u)&1u)^g158;u32 g273=(((bCH>>31u)&1u)^1u)^g272;u32 g274=g266^g271;u32 g275=g273^g274;u32 g276=(((bS1>>6u)&1u)^1u)^((a17_0>>7u)&1u);u32 g277=(((bS1>>6u)&1u)^1u)|((a17_0>>7u)&1u);u32 g278=((a17_0>>6u)&1u)^(g276^1u);u32 g279=((a17_0>>6u)&1u)&(g276^1u);u32 g280=((a17_0>>8u)&1u)^g277;u32 g281=((a17_0>>8u)&1u)|g277;u32 g282=g279^(g280^1u);u32 g283=g279&(g280^1u);u32 g284=((a17_0>>9u)&1u)^g281;u32 g285=g283^g284;u32 g286=((a17_0>>9u)&1u)&g281;u32 g287=g283&g284;u32 g288=g286|g287;u32 g289=(((bS0>>9u)&1u)^1u)^((a17_0>>10u)&1u);u32 g290=(((bS0>>9u)&1u)^1u)|((a17_0>>10u)&1u);u32 g291=g288^(g289^1u);u32 g292=g288&(g289^1u);u32 g293=((a17_0>>11u)&1u)^g290;u32 g294=((a17_0>>11u)&1u)|g290;u32 g295=g292^(g293^1u);u32 g296=g292&(g293^1u);
u32 g297=((a17_0>>12u)&1u)^g294;u32 g298=((a17_0>>12u)&1u)|g294;u32 g299=g296^(g297^1u);u32 g300=g296&(g297^1u);u32 g301=((a17_0>>13u)&1u)^g298;u32 g302=((a17_0>>13u)&1u)|g298;u32 g303=g300^(g301^1u);u32 g304=g300&(g301^1u);u32 g305=((a17_0>>14u)&1u)^g302;u32 g306=((a17_0>>14u)&1u)|g302;u32 g307=g304^(g305^1u);u32 g308=g304&(g305^1u);u32 g309=((a17_0>>15u)&1u)^g306;u32 g310=((a17_0>>15u)&1u)|g306;u32 g311=g308^(g309^1u);u32 g312=g308&(g309^1u);u32 g313=((a17_0>>16u)&1u)^g310;u32 g314=((a17_0>>16u)&1u)|g310;u32 g315=g312^(g313^1u);u32 g316=g312&(g313^1u);u32 g317=((a17_0>>17u)&1u)^g314;u32 g318=((a17_0>>17u)&1u)|g314;u32 g319=g316^(g317^1u);u32 g320=g316&(g317^1u);u32 g321=((a17_0>>18u)&1u)^g318;u32 g322=g320^g321;u32 g323=((a17_0>>18u)&1u)&g318;u32 g324=g320&g321;
u32 g325=g323|g324;u32 g326=(((bS0>>18u)&1u)^1u)^((a17_0>>19u)&1u);u32 g327=(((bS0>>18u)&1u)^1u)|((a17_0>>19u)&1u);u32 g328=g325^(g326^1u);u32 g329=g325&(g326^1u);u32 g330=((a17_0>>20u)&1u)^g327;u32 g331=g329^g330;u32 g332=((a17_0>>20u)&1u)&g327;u32 g333=g329&g330;u32 g334=g332|g333;u32 g335=(((bS1>>20u)&1u)^1u)^((a17_0>>21u)&1u);u32 g336=(((bS1>>20u)&1u)^1u)|((a17_0>>21u)&1u);u32 g337=g334^(g335^1u);u32 g338=g334&(g335^1u);u32 g339=((a17_0>>22u)&1u)^g336;u32 g340=((a17_0>>22u)&1u)|g336;u32 g341=g338^(g339^1u);u32 g342=g338&(g339^1u);u32 g343=((a17_0>>23u)&1u)^g340;u32 g344=((a17_0>>23u)&1u)|g340;u32 g345=g342^(g343^1u);u32 g346=g342&(g343^1u);u32 g347=((a17_0>>24u)&1u)^g344;u32 g348=((a17_0>>24u)&1u)|g344;u32 g349=g346^(g347^1u);u32 g350=g346&(g347^1u);u32 g351=((a17_0>>25u)&1u)^g348;u32 g352=g350^g351;
u32 g353=((a17_0>>25u)&1u)&g348;u32 g354=g350&g351;u32 g355=g353|g354;u32 g356=(((bS1>>25u)&1u)^1u)^((a17_0>>26u)&1u);u32 g357=(((bS1>>25u)&1u)^1u)|((a17_0>>26u)&1u);u32 g358=g355^(g356^1u);u32 g359=g355&(g356^1u);u32 g360=((a17_0>>27u)&1u)^g357;u32 g361=((a17_0>>27u)&1u)|g357;u32 g362=g359^(g360^1u);u32 g363=g359&(g360^1u);u32 g364=((a17_0>>28u)&1u)^g361;u32 g365=((a17_0>>28u)&1u)|g361;u32 g366=g363^(g364^1u);u32 g367=g363&(g364^1u);u32 g368=((a17_0>>29u)&1u)^g154;u32 g369=(((bCH>>29u)&1u)^1u)^g368;u32 g370=((a17_0>>29u)&1u)&g154;u32 g371=(((bCH>>29u)&1u)^1u)&g368;u32 g372=g370|g371;u32 g373=(((bMJ>>29u)&1u)^1u)^g159;u32 g374=g365^g373;u32 g375=(((bMJ>>29u)&1u)^1u)&g159;u32 g376=g365&g373;u32 g377=g375|g376;u32 g378=g367^g369;u32 g379=g374^g378;u32 g380=g367&g369;u32 g381=g374&g378;u32 g382=g380|g381;u32 g383=((a17_0>>30u)&1u)^g156;u32 g384=(((bCH>>30u)&1u)^1u)^g383;
u32 g385=((a17_0>>30u)&1u)&g156;u32 g386=(((bCH>>30u)&1u)^1u)&g383;u32 g387=g385|g386;u32 g388=(((bS0>>29u)&1u)^1u)^g160;u32 g389=(((bMJ>>30u)&1u)^1u)^g388;u32 g390=(((bS0>>29u)&1u)^1u)&g160;u32 g391=(((bMJ>>30u)&1u)^1u)&g388;u32 g392=g390|g391;u32 g393=g372^g377;u32 g394=g382^g393;u32 g395=g372&g377;u32 g396=g382&g393;u32 g397=g395|g396;u32 g398=g384^g389;u32 g399=g394^g398;u32 g400=g384&g389;u32 g401=g394&g398;u32 g402=g400|g401;u32 g403=((a17_0>>31u)&1u)^g158;u32 g404=(((bCH>>31u)&1u)^1u)^g403;u32 g405=(((bMJ>>31u)&1u)^1u)^g161;u32 g406=g387^g405;u32 g407=g392^g397;u32 g408=g402^g407;u32 g409=g404^g406;u32 g410=g408^g409;*oa16=(a16_0&0x1FFFFFFFu)|(((a16_0>>29u)&1u)<<29u)|(((a16_0>>30u)&1u)<<30u)|((((a16_0>>31u)&1u)^1u)<<31u);*oe16=(e16_0&0x1FFFFFFFu)|(((e16_0>>29u)&1u)<<29u)|(((e16_0>>30u)&1u)<<30u)|((((e16_0>>31u)&1u)^1u)<<31u);
*ok19=(k19_0&0x1FFFFFFFu)|(((k19_0>>29u)&1u)<<29u)|(((k19_0>>30u)&1u)<<30u)|((((k19_0>>31u)&1u)^1u)<<31u);*oe17=((e17_0>>0u)&1u)|(((e17_0>>1u)&1u)<<1u)|(((e17_0>>2u)&1u)<<2u)|(((e17_0>>3u)&1u)<<3u)|(((e17_0>>4u)&1u)<<4u)|(((e17_0>>5u)&1u)<<5u)|((((e17_0>>6u)&1u)^1u)<<6u)|(g164<<7u)|(g168<<8u)|(g172<<9u)|(g176<<10u)|(g180<<11u)|(g184<<12u)|(g188<<13u)|(g192<<14u)|(g196<<15u)|(g200<<16u)|(g204<<17u)|(g208<<18u)|(g212<<19u)|(g215<<20u)|(g221<<21u)|(g225<<22u)|(g229<<23u)|(g233<<24u)|(g236<<25u)|(g242<<26u)|(g246<<27u)|(g250<<28u)|(g258<<29u)|(g268<<30u)|(g275<<31u);
*oa17=((a17_0>>0u)&1u)|(((a17_0>>1u)&1u)<<1u)|(((a17_0>>2u)&1u)<<2u)|(((a17_0>>3u)&1u)<<3u)|(((a17_0>>4u)&1u)<<4u)|(((a17_0>>5u)&1u)<<5u)|((((a17_0>>6u)&1u)^1u)<<6u)|(g278<<7u)|(g282<<8u)|(g285<<9u)|(g291<<10u)|(g295<<11u)|(g299<<12u)|(g303<<13u)|(g307<<14u)|(g311<<15u)|(g315<<16u)|(g319<<17u)|(g322<<18u)|(g328<<19u)|(g331<<20u)|(g337<<21u)|(g341<<22u)|(g345<<23u)|(g349<<24u)|(g352<<25u)|(g358<<26u)|(g362<<27u)|(g366<<28u)|(g379<<29u)|(g399<<30u)|(g410<<31u);}ALWAYS_INLINE void r41_v10_r16_diff_q5(_aa _ab _ac u32 g153=((a16_0>>29u)&1u)^((a16_0>>30u)&1u);u32 g154=((a16_0>>29u)&1u)&((a16_0>>30u)&1u);u32 g155=(((a16_0>>31u)&1u)^1u)^g154;u32 g156=((e16_0>>29u)&1u)^((e16_0>>30u)&1u);u32 g157=((e16_0>>29u)&1u)&((e16_0>>30u)&1u);u32 g158=(((e16_0>>31u)&1u)^1u)^g157;u32 g159=((k19_0>>29u)&1u)^((k19_0>>30u)&1u);u32 g160=((k19_0>>29u)&1u)&((k19_0>>30u)&1u);
u32 g161=(((k19_0>>31u)&1u)^1u)^g160;u32 g162=((a16_0>>30u)&1u)^g153;u32 g163=((a16_0>>31u)&1u)^g155;u32 g164=((e16_0>>30u)&1u)^g156;_ah _ai _aj _ct _ak _cu _al _am _an _ao _ap _aq _ar _as _at _au _av _aw _ax _ay _az _aA _aB _aC _aD _aE _aF _aG _aH _aI _aJ _aK _aL _aM _aN _aO _aP _aQ _aR _aS _aT _aU _aV _aW _aX _aY _aZ _ba _bb _bc _bd _be _bf _bg _bh _bi _bj _bk _bl _bm _bn _bo _bp _bq _br _bs _bt _bu _bv _bw _bx _by _bz _bA _bB _bC _bD _bE _bF _bG _bH _bI _bJ _bK _bL _bM _bN _bO _bP _bQ _bR _bS _bT _bU _bV _bW _bX _bY _bZ _ca _cb _cc _cv _cw _cx _cd _ce}ALWAYS_INLINE void r41_v10_r16_diff_q6(_aa _ab _ac u32 g153=((a16_0>>30u)&1u)^(((a16_0>>31u)&1u)^1u);u32 g154=((e16_0>>30u)&1u)^(((e16_0>>31u)&1u)^1u);u32 g155=((k19_0>>30u)&1u)^(((k19_0>>31u)&1u)^1u);u32 g156=((a16_0>>31u)&1u)^g153;_cy _cz _cA _cB _cC _cD _cE _cF _cG _cH _cI _cJ _cK _cM _cN _cO _cP _cQ _cS _cT _cU _cV _cW _cX _cY _cZ
_da _db _dc _dd _de _df _dg _dh _di _dj _dk _dl _dm _dn _do _dp _dq _dr _ds _dt _du _dv _dw _dx _dy _dz _dA _dB _dC _dD _dE _dF _dG _dH _dI _dJ _dK _dL _dM _dN _dO _dP _dQ _dR _dS _dT _dU _dV _dW _dX _dY _dZ _ea _eb _ec _ed _ee _ef _eg _eh _ei}ALWAYS_INLINE void r41_v10_r16_diff_q7(_aa _ab _ac u32 g153=((a16_0>>29u)&1u)^((a16_0>>30u)&1u);u32 g154=((a16_0>>29u)&1u)|((a16_0>>30u)&1u);u32 g155=(((a16_0>>31u)&1u)^1u)^g154;u32 g156=((e16_0>>29u)&1u)^((e16_0>>30u)&1u);u32 g157=((e16_0>>29u)&1u)|((e16_0>>30u)&1u);u32 g158=(((e16_0>>31u)&1u)^1u)^g157;u32 g159=((k19_0>>29u)&1u)^((k19_0>>30u)&1u);u32 g160=((k19_0>>29u)&1u)|((k19_0>>30u)&1u);u32 g161=(((k19_0>>31u)&1u)^1u)^g160;u32 g162=((a16_0>>30u)&1u)^(g153^1u);u32 g163=((a16_0>>31u)&1u)^g155;u32 g164=((e16_0>>30u)&1u)^(g156^1u);_ah _ai _aj _ej _ak _ek _al _am _an _ao _ap _aq _ar _as _at _au _av _aw _ax _ay _az _aA _aB _aC _aD _aE _aF _aG _aH
_aI _aJ _aK _aL _aM _aN _aO _aP _aQ _aR _aS _aT _aU _aV _aW _aX _aY _aZ _ba _bb _bc _bd _be _bf _bg _bh _bi _bj _bk _bl _bm _bn _bo _bp _bq _br _bs _bt _bu _bv _bw _bx _by _bz _bA _bB _bC _bD _bE _bF _bG _bH _bI _bJ _bK _bL _bM _bN _bO _bP _bQ _bR _bS _bT _bU _bV _bW _bX _bY _bZ _ca _cb _cc _el _em _en _cd _ce}ALWAYS_INLINE void r41_v10_eval_8lanes_t3(_eo){_ep _eq _er _es u32 t1_0=r41_v10_add3v(ho->c_r16,b_S1,b_CH);u32 e17_0=ho->d_r16+t1_0;u32 a17_0=r41_v10_add3v(t1_0,b_S0,b_MJ);_et
#define R41_V10_LANE(Q, DS1, DS0) do { \
u32 _a16,_e16,_k19,_e17,_a17;\
r41_v10_r16_diff_q##Q(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,\
ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,\
&_a16,&_e16,&_k19,&_e17,&_a17);\
out8[Q]=r41_v10_r17_40_from_base(ho,w15_lo|((u32)(Q)<<29u),b_s1^(DS1),b_s0^(DS0),\
_a16,_e16,_k19,_e17,_a17);\
}while(0)
R41_V10_LANE(1,s1(1u<<29u),s0(1u<<29u));R41_V10_LANE(2,s1(2u<<29u),s0(2u<<29u));R41_V10_LANE(3,s1(3u<<29u),s0(3u<<29u));R41_V10_LANE(4,s1(4u<<29u),s0(4u<<29u));R41_V10_LANE(5,s1(5u<<29u),s0(5u<<29u));R41_V10_LANE(6,s1(6u<<29u),s0(6u<<29u));R41_V10_LANE(7,s1(7u<<29u),s0(7u<<29u));
#undef R41_V10_LANE
}ALWAYS_INLINE void r41_v10_eval_8lanes_loop(_eo){_ep _eq _er _es u32 t1_0=r41_v10_add3v(ho->c_r16,b_S1,b_CH);u32 e17_0=ho->d_r16+t1_0;u32 a17_0=r41_v10_add3v(t1_0,b_S0,b_MJ);_et
for(u32 q=1u;q<8u;q++){
u32 dq=q<<29u;
u32 a16=a16_0,e16=e16_0,k19=k19_0,e17=e17_0,a17=a17_0;switch(q){case 1u:r41_v10_r16_diff_q1(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;case 2u:r41_v10_r16_diff_q2(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;case 3u:r41_v10_r16_diff_q3(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;case 4u:r41_v10_r16_diff_q4(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;case 5u:r41_v10_r16_diff_q5(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;
case 6u:r41_v10_r16_diff_q6(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;default:r41_v10_r16_diff_q7(a16_0,e16_0,k19_0,b_S1,b_S0,b_CH,b_MJ,ho->f15,ho->e15_xor_f15,ho->a15_xor_b15,e17_0,a17_0,&a16,&e16,&k19,&e17,&a17);break;}out8[q]=r41_v10_r17_40_from_base(ho,w15_lo|dq,b_s1^r41_v10_s1(dq),b_s0^r41_v10_s0(dq),a16,e16,k19,e17,a17);}}LOCAL_NOINLINE void r41_v10_fill_sub64_t3(const r41_v10_hoist_t*ho,u32 bi_lo,u32 sub_k[64]){
for(u32 q_mid=0u;q_mid<8u;q_mid++){
u32 w15_lo=((bi_lo<<3u)|q_mid)<<R41_V10_Z15;
u32 a16_0=ho->a16_base+w15_lo;u32 e16_0=ho->e16_base+w15_lo;u32 k19_0=ho->e16_0_k19_base+w15_lo;u32 out8[8];
#if R41_V10_USE_LOOP
r41_v10_eval_8lanes_loop(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#else
r41_v10_eval_8lanes_t3(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#endif
u32 base=q_mid<<3u;
for(u32 q3=0u;q3<8u;q3++){
sub_k[base+q3]=r41_v10_key(out8[q3],0u);
}}}
#endif
#define R41_SUBS_PER_BATCH (R41_BATCH_B / 64u)
#define R41_OUTERS_PER_BATCH ((R41_BATCH_B >= R41_V10_DRAWS_PER_OUTER) ? (R41_BATCH_B / R41_V10_DRAWS_PER_OUTER) : 1u)
#define R41_BATCHES_PER_OUTER ((R41_V10_DRAWS_PER_OUTER >= R41_BATCH_B) ? (R41_V10_DRAWS_PER_OUTER / R41_BATCH_B) : 1u)
#define R41_KEY_SHIFT 0u
_Static_assert((R41_MAX_CORES%R41_CHUNKS_C)==0u,"R41_MAX_CORES divisible by R41_CHUNKS_C");
_Static_assert((R41_BATCH_B&(R41_BATCH_B-1u))==0u&&R41_BATCH_B>=64u&&R41_BATCH_B<=4096u,"R41_BATCH_B pow2 64..4096");
_Static_assert(R41_CHUNK_CORES>=64u&&R41_CHUNK_CORES<=8192u,"R41_CHUNK_CORES in 64..8192");
_Static_assert(R41_V10_K_SORT==32u,"r41_p2_ce_z3_v3 stores masked K_STORE a40_f");
_Static_assert(R41_CE_K_SORT>=10u&&R41_CE_K_SORT<=32u,"R41_CE_K_SORT in 10..32");
_Static_assert(R41_CE_ADJ_M>=1u&&R41_CE_ADJ_M<=11u,"R41_CE_ADJ_M in 1..11");
_Static_assert((R41_V10_DRAWS_PER_OUTER%R41_BATCH_B)==0u||(R41_BATCH_B%R41_V10_DRAWS_PER_OUTER)==0u,"Batch aligned to draws/outer");
static u32 g_c_A40[R41_MAX_CORES]__attribute__((aligned(32)));
#if R41_SEED_PACK_18B
#define R41_PAY_BYTES 14u
_Static_assert(R41_KREY_STRIDE<=65536u,"age fits in 16 bits (4096 -> 12 bits <= 14 B)");
#else
#define R41_PAY_BYTES 21u
#endif
static u8 g_c_pay[R41_MAX_CORES][R41_PAY_BYTES]__attribute__((aligned(32)));static u32 g_buf[R41_MRG_LEN]__attribute__((aligned(32)));
#if R41_CHUNKS_C > 1u
static u32 g_draw_sorted[R41_BATCH_B]__attribute__((aligned(32)));
#endif
static u32 g_sub_k[64]__attribute__((aligned(32)));static u32 g_replay_mode=0u,g_replay_got=0u;static u32 g_replay_target_a40=0u;static u32 g_rep_s5[8],g_rep_wl[16],g_rep_wr7,g_rep_wr8,g_rep_wr9;static u16 g_rep_d13_id=0u;static u32 g_win_n_a40_hit=0u,g_win_n_eval_a40=0u;ALWAYS_INLINE void pay_store_u32(u8*dst,u32 v){dst[0]=(u8)(v);dst[1]=(u8)(v>>8u);dst[2]=(u8)(v>>16u);dst[3]=(u8)(v>>24u);}ALWAYS_INLINE u32 pay_load_u32(const u8*src){return(u32)src[0]|((u32)src[1]<<8u)|((u32)src[2]<<16u)|((u32)src[3]<<24u);}ALWAYS_INLINE void pay_pack_18b(u8*dst,u32 ctr0,u32 ctr1,u32 ctr2,u16 age){pay_store_u32(dst+0,ctr0);pay_store_u32(dst+4,ctr1);pay_store_u32(dst+8,ctr2);dst[12]=(u8)(age&0xFFu);dst[13]=(u8)((age>>8u)&0xFFu);}ALWAYS_INLINE void pay_unpack_18b(const u8*src,u32*ctr0,u32*ctr1,u32*ctr2,u16*age){*ctr0=pay_load_u32(src+0);*ctr1=pay_load_u32(src+4);*ctr2=pay_load_u32(src+8);
*age=(u16)((u32)src[12]|((u32)src[13]<<8u));}ALWAYS_INLINE u32 r41_a40_key(u32 a40_f,u32 is_core){return((a40_f>>R41_KEY_SHIFT)<<1u)|is_core;}LOCAL_NOINLINE void phase1_sort_cores(void){u32 n=g_ncores;
for(u32 gap=n>>1u;gap>0u;gap>>=1u){
for(u32 i=gap;i<n;i++){
u32 ak=g_c_A40[i];
u8 tp[R41_PAY_BYTES];
for(u32 k=0u;k<R41_PAY_BYTES;k++)tp[k]=g_c_pay[i][k];
u32 j=i;
while(j>=gap&&g_c_A40[j-gap]>ak){
g_c_A40[j]=g_c_A40[j-gap];
for(u32 k=0u;k<R41_PAY_BYTES;k++)g_c_pay[j][k]=g_c_pay[j-gap][k];
j-=gap;
}g_c_A40[j]=ak;
for(u32 k=0u;k<R41_PAY_BYTES;k++)g_c_pay[j][k]=tp[k];
}
}}
#undef R41_CE_MC
#define R41_CE_MC R41_CHUNK_CORES
#undef R41_CE_B
#define R41_CE_B R41_BATCH_B
#undef R41_CE_BUF_ARR
#define R41_CE_BUF_ARR g_buf
#undef R41_CE_CORES_ARR
#define R41_CE_CORES_ARR g_c_A40
#undef R41_CE_MC
#define R41_CE_MC R41_CHUNK_CORES
#undef R41_CE_B
#define R41_CE_B R41_BATCH_B
#undef R41_CE_BUF_ARR
#define R41_CE_BUF_ARR g_buf
#undef R41_CE_CORES_ARR
#define R41_CE_CORES_ARR g_c_A40
#undef R41_P2_INLINE
#define R41_P2_INLINE ALWAYS_INLINE
#undef R41_P2_LOCAL
#define R41_P2_LOCAL LOCAL_NOINLINE
#ifndef R41_P2_CE_Z3_V3_C_INC
#define R41_P2_CE_Z3_V3_C_INC
#ifndef R41_CE_MC
#define R41_CE_MC 3072u
#endif
#ifndef R41_CE_B
#define R41_CE_B 2048u
#endif
#ifndef R41_CE_K_SORT
#define R41_CE_K_SORT 11u
#endif
#ifndef R41_CE_K_STORE
#define R41_CE_K_STORE 30u
#endif
#ifndef R41_P2_PEEL
#define R41_P2_PEEL 3u
#endif
#ifndef R41_CE_BUF_ARR
#define R41_CE_BUF_ARR g_buf
#endif
#ifndef R41_CE_CORES_ARR
#define R41_CE_CORES_ARR g_c_A40
#endif
#ifndef R41_P2_INLINE
#define R41_P2_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R41_P2_LOCAL
#define R41_P2_LOCAL static __attribute__((noinline))
#endif
#define R41_CE_ACTIVE    (R41_CE_MC + R41_CE_B)
#define R41_CE_KEY_SH    (32u - (R41_CE_K_SORT))
#define R41_CE_STORE_SH  (32u - (R41_CE_K_STORE))
#define R41_CE_STORE_MSK ((R41_CE_K_STORE >= 32u) ? 0xFFFFFFFFu : (0xFFFFFFFFu << R41_CE_STORE_SH))
#define R41_CE_LO_MASK   (((1u << R41_CE_KEY_SH) - 1u) & R41_CE_STORE_MSK)
#define R41_CE_SENTINEL  0xFFFFFFFFu
#define R41_CE_MRG_P     ((R41_CE_MC <= 1024u && R41_CE_B <= 1024u) ? 1024u : \
((R41_CE_MC<=2048u&&R41_CE_B<=2048u)?2048u:\
((R41_CE_MC<=4096u&&R41_CE_B<=4096u)?4096u:8192u)))
_Static_assert((R41_CE_B&31u)==0u&&R41_CE_B>=64u,"B mult of 32 and >= 64");
_Static_assert((R41_CE_MC&31u)==0u&&R41_CE_MC>=64u,"MC mult of 32 and >= 64");
_Static_assert((R41_CE_ACTIVE&31u)==0u&&R41_CE_ACTIVE<=16384u,"ACTIVE fits LFSR15 < 32767");
_Static_assert(R41_CE_K_SORT>=8u&&R41_CE_K_SORT<=32u,"K_SORT in 8..32");
_Static_assert(R41_CE_K_STORE>=R41_CE_K_SORT&&R41_CE_K_STORE<=32u,"K_STORE in K_SORT..32");
_Static_assert(R41_P2_PEEL==2u||R41_P2_PEEL==3u,"PEEL must be 2 or 3");
_Static_assert(R41_CE_MRG_P>=R41_CE_MC&&R41_CE_MRG_P>=R41_CE_B,"MRG_P >= max(MC,B)");
_Static_assert(((R41_CE_MRG_P-R41_CE_MC)%16u)==0u&&((R41_CE_MRG_P+R41_CE_B)%16u)==0u,
"oe_back tail requires mod16 alignment");
R41_P2_INLINE uint16_t r41_lfsr15_step(uint16_t s){uint16_t fb=(uint16_t)((s^(s>>1u))&1u);return(uint16_t)((s>>1u)|(fb<<14u));}R41_P2_INLINE uint32_t r41_lfsr15_eq(uint16_t s,uint16_t target){return(uint32_t)(s==target);}R41_P2_INLINE uint32_t r41_p2_mask_store(uint32_t x){return x&R41_CE_STORE_MSK;}R41_P2_INLINE void r41_p2_cas_k(uint32_t*pa,uint32_t*pb){uint32_t a=*pa,b=*pb,d=a^b;uint32_t sw=(R41_CE_KEY_SH>=32u)?0u:(uint32_t)((a>>R41_CE_KEY_SH)>(b>>R41_CE_KEY_SH));uint32_t m=d&(0u-sw);*pa=a^m;*pb=b^m;}R41_P2_INLINE void r41_p2_cas_dagref(uint32_t*pa,uint32_t*pb){const uint32_t lo_s=R41_CE_STORE_SH;const uint32_t lo_c=R41_CE_KEY_SH;uint32_t a=*pa&R41_CE_STORE_MSK,b=*pb&R41_CE_STORE_MSK;uint32_t d=a^b;uint32_t gt=((a>>lo_c)&1u)&((d>>lo_c)&1u);
for(uint32_t i=lo_c+1u;i<32u;i++){
uint32_t ai=(a>>i)&1u,di=(d>>i)&1u;
gt=gt^(di&(ai^gt));}uint32_t m=d&((0u-gt)&0x7FFFFFFFu);uint32_t lo31=(a&b)&0x80000000u,hi31=lo31^(d&0x80000000u);uint32_t keep_mask=0x7FFFFFFFu&(0xFFFFFFFFu<<lo_s);*pa=((a^m)&keep_mask)|lo31;*pb=((b^m)&keep_mask)|hi31;}
#define R41_V3_BLK8(OP, b, st) do { \
OP((b)+0u,(b)+0u+(st));OP((b)+1u,(b)+1u+(st));OP((b)+2u,(b)+2u+(st));OP((b)+3u,(b)+3u+(st));\
OP((b)+4u,(b)+4u+(st));OP((b)+5u,(b)+5u+(st));OP((b)+6u,(b)+6u+(st));OP((b)+7u,(b)+7u+(st));\
}while(0)
#define R41_V3_BLK16(OP, b, st) do { R41_V3_BLK8(OP,(b),(st)); R41_V3_BLK8(OP,(b)+8u,(st)); } while (0)
#define R41_V3_BLK32(OP, b, st) do { R41_V3_BLK16(OP,(b),(st)); R41_V3_BLK16(OP,(b)+16u,(st)); } while (0)
#define R41_V3_K4(OP, b) do { OP((b)+0u,(b)+4u); OP((b)+1u,(b)+5u); OP((b)+2u,(b)+6u); OP((b)+3u,(b)+7u); } while (0)
#define R41_V3_K2(OP, b) do { OP((b)+0u,(b)+2u); OP((b)+1u,(b)+3u); } while (0)
#define R41_V3_SORT16_GREEN(OP, g) do { \
OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u);\
OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u);\
OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u);\
OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u);\
OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u);\
OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u);\
OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u);\
OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u);\
OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u);\
OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);OP((g)+1u,(g)+4u);\
OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);OP((g)+2u,(g)+4u);\
OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);OP((g)+3u,(g)+8u);\
OP((g)+7u,(g)+12u);OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u);\
OP((g)+7u,(g)+9u);OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u);\
OP((g)+9u,(g)+10u);OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u);\
}while(0)
#define R41_V3_STEP(OP, b) do { \
R41_V3_BLK8(OP,(b)+8u,8u);R41_V3_BLK8(OP,(b)+24u,8u);\
R41_V3_K4(OP,(b)+4u);R41_V3_K4(OP,(b)+12u);R41_V3_K4(OP,(b)+20u);R41_V3_K4(OP,(b)+28u);\
R41_V3_K2(OP,(b)+2u);R41_V3_K2(OP,(b)+6u);R41_V3_K2(OP,(b)+10u);R41_V3_K2(OP,(b)+14u);\
R41_V3_K2(OP,(b)+18u);R41_V3_K2(OP,(b)+22u);R41_V3_K2(OP,(b)+26u);R41_V3_K2(OP,(b)+30u);\
OP((b)+1u,(b)+2u);OP((b)+3u,(b)+4u);OP((b)+5u,(b)+6u);OP((b)+7u,(b)+8u);\
OP((b)+9u,(b)+10u);OP((b)+11u,(b)+12u);OP((b)+13u,(b)+14u);OP((b)+15u,(b)+16u);\
OP((b)+17u,(b)+18u);OP((b)+19u,(b)+20u);OP((b)+21u,(b)+22u);OP((b)+23u,(b)+24u);\
OP((b)+25u,(b)+26u);OP((b)+27u,(b)+28u);OP((b)+29u,(b)+30u);OP((b)+31u,(b)+32u);\
}while(0)
#define R41_V3_EPI(OP, b) do { \
R41_V3_BLK8(OP,(b)+8u,8u);\
R41_V3_K4(OP,(b)+4u);R41_V3_K4(OP,(b)+12u);R41_V3_K4(OP,(b)+20u);\
R41_V3_K2(OP,(b)+2u);R41_V3_K2(OP,(b)+6u);R41_V3_K2(OP,(b)+10u);R41_V3_K2(OP,(b)+14u);\
R41_V3_K2(OP,(b)+18u);R41_V3_K2(OP,(b)+22u);R41_V3_K2(OP,(b)+26u);\
OP((b)+1u,(b)+2u);OP((b)+3u,(b)+4u);OP((b)+5u,(b)+6u);OP((b)+7u,(b)+8u);\
OP((b)+9u,(b)+10u);OP((b)+11u,(b)+12u);OP((b)+13u,(b)+14u);OP((b)+15u,(b)+16u);\
OP((b)+17u,(b)+18u);OP((b)+19u,(b)+20u);OP((b)+21u,(b)+22u);OP((b)+23u,(b)+24u);\
OP((b)+25u,(b)+26u);OP((b)+27u,(b)+28u);OP((b)+29u,(b)+30u);\
}while(0)
#define R41_V3_OP_B(i, j) r41_p2_cas_k(&(R41_CE_BUF_ARR[(i)]), &(R41_CE_BUF_ARR[(j)]))
R41_P2_INLINE void r41_p2_wave32_tail_inline(uint32_t off,uint32_t n){uint32_t end=n-32u,w=0u;
for(;w!=end;w+=32u)R41_V3_STEP(R41_V3_OP_B,off+w);
R41_V3_EPI(R41_V3_OP_B,off+end);
}R41_P2_INLINE void r41_p2_copy_sub64_at_mc(uint32_t sb,const uint32_t src64[64]){uint32_t base=R41_CE_MC+(sb<<6u);
for(uint32_t j=0u;j<64u;j++){
R41_CE_BUF_ARR[base+j]=r41_p2_mask_store(src64[j]);
}}R41_P2_INLINE void r41_p2_copy_cores_0(uint32_t ncores){
for(uint32_t i=0u;i<R41_CE_MC;i++){
uint32_t v=(i<ncores)?r41_p2_mask_store(R41_CE_CORES_ARR[i]):R41_CE_SENTINEL;
R41_CE_BUF_ARR[i]=v;}}R41_P2_LOCAL void r41_p2_oddeven_sort_B_at_mc(void){const uint32_t base_mc=R41_CE_MC;
for(uint32_t g=0u;g!=R41_CE_B;g+=16u){
R41_V3_SORT16_GREEN(R41_V3_OP_B,base_mc+g);
}
for(uint32_t p=16u;p<=(R41_CE_B>>1u);p<<=1u){
uint32_t blk=p<<1u;
for(uint32_t g=0u;g!=R41_CE_B;g+=blk){
for(uint32_t k=p;k>=16u;k>>=1u){
uint32_t lim=blk-k,step=k<<1u;
for(uint32_t s=(k==p)?0u:k;s<lim;s+=step){
uint32_t b=base_mc+g+s,t=0u;
for(;t+32u<=k;t+=32u)R41_V3_BLK32(R41_V3_OP_B,b+t,k);
for(;t!=k;t+=16u)R41_V3_BLK16(R41_V3_OP_B,b+t,k);
}
}r41_p2_wave32_tail_inline(base_mc+g,blk);}}}R41_P2_LOCAL void r41_p2_oddeven_merge_wave32(void){const uint32_t voff=R41_CE_MRG_P-R41_CE_MC;const uint32_t vtot=R41_CE_MRG_P+R41_CE_B;
for(uint32_t k=R41_CE_MRG_P;k>=16u;k>>=1u){
uint32_t lim=(R41_CE_MRG_P<<1u)-k,step=k<<1u;
for(uint32_t s=(k==R41_CE_MRG_P)?0u:k;s<lim;s+=step){
uint32_t v_lo=(s<voff)?voff:s;
uint32_t v_hi=s+k;
if(v_hi+k>vtot)v_hi=(vtot>k)?(vtot-k):0u;
if(v_hi>v_lo){
uint32_t p0=v_lo-voff,p1=v_hi-voff;
for(;p0+32u<=p1;p0+=32u)R41_V3_BLK32(R41_V3_OP_B,p0,k);
for(;p0+16u<=p1;p0+=16u)R41_V3_BLK16(R41_V3_OP_B,p0,k);
for(;p0+8u<=p1;p0+=8u)R41_V3_BLK8(R41_V3_OP_B,p0,k);
for(;p0!=p1;p0++)R41_V3_OP_B(p0,p0+k);
}
}}r41_p2_wave32_tail_inline(0u,R41_CE_ACTIVE);}R41_P2_LOCAL uint32_t r41_p2_find_next_a32_hit_peeled(uint32_t start_q,uint32_t*out_k){const uint32_t n=R41_CE_ACTIVE;const uint32_t sh=R41_CE_KEY_SH;const uint32_t lo_mask=R41_CE_LO_MASK;
if(start_q+1u>=n)return n;
uint32_t q=start_q;
uint32_t k0=R41_CE_BUF_ARR[q];uint32_t top0=k0>>sh;uint32_t k1=R41_CE_BUF_ARR[q+1u];uint32_t top1=k1>>sh;uint32_t t0=(uint32_t)(top0==top1);uint32_t t1=(q+2u<n)?(uint32_t)(top1==(R41_CE_BUF_ARR[q+2u]>>sh)):0u;
#if R41_P2_PEEL == 3u
uint32_t t2=(q+3u<n)?(uint32_t)((R41_CE_BUF_ARR[q+2u]>>sh)==(R41_CE_BUF_ARR[q+3u]>>sh)):0u;
#endif
for(;q+1u<n;q++){
#if R41_P2_PEEL == 3u
uint32_t t_new=(q+4u<n)?(uint32_t)((R41_CE_BUF_ARR[q+3u]>>sh)==(R41_CE_BUF_ARR[q+4u]>>sh)):0u;
if(k0!=R41_CE_SENTINEL&&t0){
uint32_t lo0=k0&lo_mask;
_eu
if(!hit&&t1&&q+2u<n){
uint32_t k2=R41_CE_BUF_ARR[q+2u];
_ev
if(!hit&&t2&&q+3u<n){
uint32_t k3=R41_CE_BUF_ARR[q+3u];
hit=(k3!=R41_CE_SENTINEL)?(uint32_t)(lo0==(k3&lo_mask)):0u;
if(!hit&&t_new){
uint32_t j=q+4u;
do{uint32_t kj=R41_CE_BUF_ARR[j];_ew j++;}while(j<n&&top0==(R41_CE_BUF_ARR[j]>>sh));}}}
if(hit){*out_k=k0;return q;}
}
k0=k1;top0=top1;
if(q+2u<n){k1=R41_CE_BUF_ARR[q+2u];top1=k1>>sh;}
t0=t1;t1=t2;t2=t_new;
#else
uint32_t t_new=(q+3u<n)?(uint32_t)((R41_CE_BUF_ARR[q+2u]>>sh)==(R41_CE_BUF_ARR[q+3u]>>sh)):0u;
if(k0!=R41_CE_SENTINEL&&t0){
uint32_t lo0=k0&lo_mask;
_eu
if(!hit&&t1&&q+2u<n){
uint32_t k2=R41_CE_BUF_ARR[q+2u];
_ev
if(!hit&&t_new){
uint32_t j=q+3u;
do{uint32_t kj=R41_CE_BUF_ARR[j];_ew j++;}while(j<n&&top0==(R41_CE_BUF_ARR[j]>>sh));}}
if(hit){*out_k=k0;return q;}
}
k0=k1;top0=top1;
if(q+2u<n){k1=R41_CE_BUF_ARR[q+2u];top1=k1>>sh;}
t0=t1;t1=t_new;
#endif
}return n;}R41_P2_LOCAL uint32_t r41_p2_find_cores32_seq(uint32_t ch_base,uint32_t ch_end,uint32_t k_masked,uint32_t*ci0,uint32_t*ci1){uint32_t nc=0u,c0=0u,c1=0u;
for(uint32_t i=ch_base;i<ch_end;i++){
if(r41_p2_mask_store(R41_CE_CORES_ARR[i])==k_masked){
if(nc==0u)c0=i;
else if(nc==1u)c1=i;
nc++;
}}*ci0=c0;*ci1=c1;return(nc>2u)?2u:nc;}R41_P2_INLINE void r41_v3_csa3(uint32_t a,uint32_t b,uint32_t c,uint32_t*so,uint32_t*co){uint32_t t=a^b;*so=t^c;*co=(((a&b)^(t&c))<<1u);}R41_P2_INLINE uint32_t r41_v3_r39_40_fuse_w39(uint32_t a,uint32_t b,uint32_t c,uint32_t d,uint32_t e,uint32_t f,uint32_t g,uint32_t h,uint32_t s1w37,uint32_t w32,uint32_t s0w24,uint32_t w23,uint32_t s1w38,uint32_t w33,uint32_t s0w25,uint32_t w24){uint32_t S1e=((e>>6u)|(e<<26u))^((e>>11u)|(e<<21u))^((e>>25u)|(e<<7u));uint32_t che=g^(e&(f^g));uint32_t S0a=((a>>2u)|(a<<30u))^((a>>13u)|(a<<19u))^((a>>22u)|(a<<10u));uint32_t xab=a^b;uint32_t mja=b^(xab&(b^c));uint32_t s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;r41_v3_csa3(h,S1e,che,&s0,&c0);r41_v3_csa3(0x92722c85u,s1w37,w32,&s1,&c1);r41_v3_csa3(s0w24,w23,s0,&s2,&c2);r41_v3_csa3(c0,s1,c1,&s3,&c3);r41_v3_csa3(s2,c2,s3,&s4,&c4);r41_v3_csa3(c3,s4,c4,&s5,&c5);uint32_t t1_39=s5+c5;
uint32_t e40=d+t1_39;uint32_t a40=t1_39+S0a+mja;uint32_t S1e40=((e40>>6u)|(e40<<26u))^((e40>>11u)|(e40<<21u))^((e40>>25u)|(e40<<7u));uint32_t che40=f^(e40&(e^f));uint32_t S0a40=((a40>>2u)|(a40<<30u))^((a40>>13u)|(a40<<19u))^((a40>>22u)|(a40<<10u));uint32_t mja40=a^((a40^a)&xab);return g+S1e40+che40+S0a40+mja40+s1w38+w33+s0w25+w24;}
#undef R41_V3_OP_B
#endif
LOCAL_NOINLINE void copy_sub_64(u32 sb){r41_p2_copy_sub64_at_mc(sb,g_sub_k);}LOCAL_NOINLINE void copy_chunk_cores(u32 ch){
if(ch==0u&&R41_CHUNKS_C==1u){r41_p2_copy_cores_0(g_ncores);return;}
u32 base=ch*R41_CHUNK_CORES;
for(u32 i=0u;i<R41_CHUNK_CORES;i++){
u32 ci=base+i;
g_buf[i]=(ci<g_ncores)?r41_p2_mask_store(g_c_A40[ci]):R41_CE_SENTINEL;}}ALWAYS_INLINE u32 r41_ce_find_cores32(u32 base,u32 end,u32 k_masked,u32*ci0,u32*ci1){return r41_p2_find_cores32_seq(base,end,k_masked,ci0,ci1);}LOCAL_NOINLINE void oddeven_sort_B_draws_asc(void){r41_p2_oddeven_sort_B_at_mc();}LOCAL_NOINLINE void oddeven_merge_asc(void){r41_p2_oddeven_merge_wave32();}LOCAL_NOINLINE u32 find_next_a32_hit(u32 start_q,u32*out_k32){return r41_p2_find_next_a32_hit_peeled(start_q,out_k32);}
#endif
static u32 g_p1_f14_oi=0u,g_p1_f14_blk=0u,g_p1_dfs_oi=0u,g_p1_nf13=0u;static u32 g_win_it_rem=0u;static u32 g_win_n_f5f16=0u,g_win_n_g1=0u;u8 g_r41_out_m0[128];u8 g_r41_out_m1[128];u32 g_r41_found=0u;typedef struct{u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 EL11_base,ER11_base,T1_11_L,T1_11_R,c_el10,c_er10;u32 c_ch13L,m_ch13L,c_ch13R,m_ch13R,c_t10L,c_t10R;u32 c_m98L,x_m98L,c_m98R,x_m98R,AR8,AL8,ER12,EL12,rhs14;u32 dba1,dba2,u_const,outer_dw;}w15_outer_t;static w15_outer_t g_w15_o;ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));u32 p_odd=(s0_^br_m)&0xFFFFu;u32 g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu;u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 p_odd32=p_odd|(p_odd<<16u);u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);if(u==0u){nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}return nxt;}ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u64 v=v_nxt;if(u==0u){{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}}u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);u32 m00=(~t2&~t1)&0xFFFFu,m01=(~t2&t1)&0xFFFFu;u32 m10=(t2&~t1)&0xFFFFu,m11=(t2&t1)&0xFFFFu;u32 c0=(~p_odd)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);u32 c2=(~p_odd)&mid;u32 c1=p_odd&mid;u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);}ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){x=(idx&32u)?(x>>32u):x;x=(idx&16u)?(x>>16u):x;x=(idx&8u)?(x>>8u):x;x=(idx&4u)?(x>>4u):x;x=(idx&2u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;return(u32)(x&1ULL);}ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st){u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;u32 br_m=br?0xFFFFu:0u;u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u,A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u,B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u,C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u,D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;st.cur=bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|bw_lsb_step_u(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;return st;}ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;return st;}LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){bw_stream_t st=bw_stream_init(eq);for(u32 b=0u;b<32u;b++){st=bw_step1(st);if(!st.cur)return 0u;}return 1u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 bank_bit,u32 out_cap,u32 d_max,u32 max_iters,u32 dw10,u32 dw12){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;g_ext_reach[0].v=cur;for(u32 b=0u;b<32u;b++){u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u,A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u,B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u,C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u,D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);g_ext_reach[b+1u].v=cur;if(!cur)return 0u;a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);ce1_w=rr32(ce1_w,1u);ce2_w=rr32(ce2_w,1u);rhs_w=rr32(rhs_w,1u);}u64 vnext=g_ext_reach[32].v;g_ext_valid[32].v=vnext;for(u32 step=0u;step<32u;step++){u32 b=31u-step;a1_mb_w=rl32(a1_mb_w,1u);a1_mx_w=rl32(a1_mx_w,1u);a2_mb_w=rl32(a2_mb_w,1u);a2_mx_w=rl32(a2_mx_w,1u);e1_cb_w=rl32(e1_cb_w,1u);e1_ce_w=rl32(e1_ce_w,1u);e2_cb_w=rl32(e2_cb_w,1u);e2_ce_w=rl32(e2_ce_w,1u);ca1_w=rl32(ca1_w,1u);ca2_w=rl32(ca2_w,1u);ce1_w=rl32(ce1_w,1u);ce2_w=rl32(ce2_w,1u);rhs_w=rl32(rhs_w,1u);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u,A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u,B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u,C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u,D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_rev_step_u(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){if(sp==32u){if(vis>=d_max){high_deg=1u;break;}vis++;u32 w=0u-acc;u32 ok=0u;if(fmode==12u)ok=(((ds0_add(w,dw12)+RING_DW11)&P1_FIBER_MASK)==0u)?1u:0u;else if(fmode==11u)ok=(((ds0_add(w,RING_DW11)+dw10-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;if(ok&&cnt<out_cap){g_r12_r11_union[(bank_bit<<12u)|cnt].v=w;cnt++;}sp--;acc<<=1u;a1_mb_w=rl32(a1_mb_w,1u);a1_mx_w=rl32(a1_mx_w,1u);a2_mb_w=rl32(a2_mb_w,1u);a2_mx_w=rl32(a2_mx_w,1u);e1_cb_w=rl32(e1_cb_w,1u);e1_ce_w=rl32(e1_ce_w,1u);e2_cb_w=rl32(e2_cb_w,1u);e2_ce_w=rl32(e2_ce_w,1u);ca1_w=rl32(ca1_w,1u);ca2_w=rl32(ca2_w,1u);ce1_w=rl32(ce1_w,1u);ce2_w=rl32(ce2_w,1u);rhs_w=rl32(rhs_w,1u);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;if(u>=2u){sp--;if(sp<=32u){acc<<=1u;a1_mb_w=rl32(a1_mb_w,1u);a1_mx_w=rl32(a1_mx_w,1u);a2_mb_w=rl32(a2_mb_w,1u);a2_mx_w=rl32(a2_mx_w,1u);e1_cb_w=rl32(e1_cb_w,1u);e1_ce_w=rl32(e1_ce_w,1u);e2_cb_w=rl32(e2_cb_w,1u);e2_ce_w=rl32(e2_ce_w,1u);ca1_w=rl32(ca1_w,1u);ca2_w=rl32(ca2_w,1u);ce1_w=rl32(ce1_w,1u);ce2_w=rl32(ce2_w,1u);rhs_w=rl32(rhs_w,1u);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);if((sum_u&1u)==0u){u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;if(bit_u64_const(g_ext_valid[sp+1u].v,sw)){sp++;g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);ce1_w=rr32(ce1_w,1u);ce2_w=rr32(ce2_w,1u);rhs_w=rr32(rhs_w,1u);}}}if(high_deg||sp<=32u)return 0u;return cnt;}LOCAL_NOINLINE root1_t solve_r10_cheq_f10(u32 er8,u32 er7,u32 el8,u32 el7,u32 ce6r_md10,u32 ce6l,u32 rhs10,u32 y10,u32 dw10){u32 ce1_w=ce6l,ce2_w=ce6r_md10,rhs_w=rhs10;u32 ec1=el8&el7,ee1=~el8,ec2=er8&er7,ee2=~er8;for(u32 b=0u;b<32u;b++){g_f7_be1[b].v=(u8)(ce1_w&1u);g_f7_be2[b].v=(u8)(ce2_w&1u);g_f7_br[b].v=(u8)(rhs_w&1u);g_f7_rm[b].v=1u;g_f7_c1b[b].v=(u8)(ec1&1u);g_f7_c1e[b].v=(u8)(ee1&1u);g_f7_c2b[b].v=(u8)(ec2&1u);g_f7_c2e[b].v=(u8)(ee2&1u);ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}for(u32 i=0u;i<528u;i++){g_f7_reach[i].v=0u;g_f7_valid[i].v=0u;}g_f7_reach[2u].v=1u;for(u32 b=0u;b<32u;b++){for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;for(u32 u=0u;u<2u;u++){u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);g_f7_reach[((b+1u)<<4u)|ns].v=1u;}}}}}for(u32 s=0u;s<16u;s++)g_f7_valid[(32u<<4u)|s].v=g_f7_reach[(32u<<4u)|s].v;for(u32 step=0u;step<32u;step++){u32 b=31u-step;for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;for(u32 u=0u;u<2u;u++){u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);if(g_f7_valid[((b+1u)<<4u)|ns].v)g_f7_valid[(b<<4u)|s].v=1u;}}}}}root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;if(!g_f7_valid[2u].v)return res;u32 sp=0u,vis=0u;g_f7_stk_st[0].v=2u;g_f7_stk_u[0].v=0u;g_f7_stk_acc[0].v=0u;for(u32 iter=0u;iter<P1_R10_DFS_ITERS&&sp<=32u&&vis<P1_R10_DFS_CAP;iter++){if(sp==32u){vis++;u32 w10=0u-g_f7_stk_acc[32].v;if(((ds0_add(w10,dw10)-y10)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w10;return res;}sp--;continue;}u32 u=(u32)g_f7_stk_u[sp].v;if(u>=2u){sp--;continue;}g_f7_stk_u[sp].v=(u8)(u+1u);u32 b=sp,s=(u32)g_f7_stk_st[sp].v;u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);if(g_f7_valid[((b+1u)<<4u)|ns].v){u32 prev_acc=g_f7_stk_acc[sp].v;sp++;g_f7_stk_st[sp].v=(u8)ns;g_f7_stk_u[sp].v=0u;g_f7_stk_acc[sp].v=(prev_acc>>1u)|(u<<31u);}}}if(sp<=32u)res.cap_hit=1u;return res;}LOCAL_NOINLINE u32 count_cheq2_exists(u32 er5,u32 el5,u32 e4,u32 ce3r_md7,u32 ce3l,u32 rhs7){u32 ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;u32 ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;for(u32 i=0u;i<528u;i++)g_f7_reach[i].v=0u;g_f7_reach[2u].v=1u;for(u32 b=0u;b<32u;b++){u32 be1=ce1_w&1u,be2=ce2_w&1u,br=rhs_w&1u,rm=msk_w&1u;u32 c1b=ec1&1u,c1e=ee1&1u,c2b=ec2&1u,c2e=ee2&1u;u32 any_nxt=0u;for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;for(u32 u=0u;u<2u;u++){u32 se1=be1+u+c_e1,se2=be2+u+c_e2;u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;if(!rm||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);g_f7_reach[((b+1u)<<4u)|ns].v=1u;any_nxt=1u;}}}}if(!any_nxt)return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}return 1u;}LOCAL_NOINLINE root1_t solve_cheq2_f7(u32 er5,u32 el5,u32 e4,u32 ce3r_md7,u32 ce3l,u32 rhs7,u32 dW7){u32 ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;u32 ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;for(u32 b=0u;b<32u;b++){g_f7_be1[b].v=(u8)(ce1_w&1u);g_f7_be2[b].v=(u8)(ce2_w&1u);g_f7_br[b].v=(u8)(rhs_w&1u);g_f7_rm[b].v=(u8)(msk_w&1u);g_f7_c1b[b].v=(u8)(ec1&1u);g_f7_c1e[b].v=(u8)(ee1&1u);g_f7_c2b[b].v=(u8)(ec2&1u);g_f7_c2e[b].v=(u8)(ee2&1u);ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}for(u32 i=0u;i<528u;i++){g_f7_reach[i].v=0u;g_f7_valid[i].v=0u;}g_f7_reach[2u].v=1u;for(u32 b=0u;b<32u;b++){for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;for(u32 u=0u;u<2u;u++){u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if(!g_f7_rm[b].v||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(g_f7_rm[b].v?(((sum_u>>1u)-2u)&3u):2u);g_f7_reach[((b+1u)<<4u)|ns].v=1u;}}}}}for(u32 s=0u;s<16u;s++)g_f7_valid[(32u<<4u)|s].v=g_f7_reach[(32u<<4u)|s].v;for(u32 step=0u;step<32u;step++){u32 b=31u-step;for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;for(u32 u=0u;u<2u;u++){u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if(!g_f7_rm[b].v||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(g_f7_rm[b].v?(((sum_u>>1u)-2u)&3u):2u);if(g_f7_valid[((b+1u)<<4u)|ns].v)g_f7_valid[(b<<4u)|s].v=1u;}}}}}root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;if(!g_f7_valid[2u].v)return res;u32 sp=0u,vis=0u;g_f7_stk_st[0].v=2u;g_f7_stk_u[0].v=0u;g_f7_stk_acc[0].v=0u;for(u32 iter=0u;iter<P1_W7_DFS_ITERS&&sp<=32u&&vis<P1_W7_DFS_CAP;iter++){if(sp==32u){vis++;u32 w7=0u-g_f7_stk_acc[32].v;if(((ds0_add(w7,dW7)+RING_DW15)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w7;return res;}sp--;continue;}u32 u=(u32)g_f7_stk_u[sp].v;if(u>=2u){sp--;continue;}g_f7_stk_u[sp].v=(u8)(u+1u);u32 b=sp,s=(u32)g_f7_stk_st[sp].v;u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 se1=(u32)g_f7_be1[b].v+u+c_e1,se2=(u32)g_f7_be2[b].v+u+c_e2;u32 sum_u=6u+(s&3u)+((u32)g_f7_c2b[b].v^((u32)g_f7_c2e[b].v&(se2&1u)))-((u32)g_f7_c1b[b].v^((u32)g_f7_c1e[b].v&(se1&1u)))-(u32)g_f7_br[b].v;if(!g_f7_rm[b].v||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(g_f7_rm[b].v?(((sum_u>>1u)-2u)&3u):2u);if(g_f7_valid[((b+1u)<<4u)|ns].v){u32 prev_acc=g_f7_stk_acc[sp].v;sp++;g_f7_stk_st[sp].v=(u8)ns;g_f7_stk_u[sp].v=0u;g_f7_stk_acc[sp].v=(prev_acc>>1u)|(u<<31u);}}}if(sp<=32u)res.cap_hit=1u;return res;}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,u32 bank_bit,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;for(u32 b=0u;b<11u;b++){g_s3_dw_hi[b].v=(u8)(dw_sh&1u);g_s3_k_lo[b].v=(u8)(k_sh&1u);dw_sh>>=1u;k_sh>>=1u;}u32 n_found=0u,tot_it=0u,tot_leaves=0u;for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){u32 lo=(step+start_lo)&0x3FFFFu;u32 r_sum=lo+dW_lo18;u32 r_lo18=r_sum&0x3FFFFu;u32 cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18));u32 chL=cL^(mL&(CEL-lo));u32 cr_t=chR,cl_t=chL;u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;for(u32 b=0u;b<11u;b++){g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);cr_t>>=1u;cl_t>>=1u;wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;}for(u32 i=0u;i<96u;i++){g_s3_dp[i].v=0u;g_s3_valid[i].v=0u;}u32 init_s=(cw18<<2u)|2u;g_s3_dp[init_s].v=1u;for(u32 b=0u;b<11u;b++){u32 chb=(u32)g_s3_chd[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;for(u32 s=0u;s<8u;s++){if(g_s3_dp[(b<<3u)|s].v){u32 cw=(s>>2u)&1u;for(u32 wb=0u;wb<2u;wb++){u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);if((sum_u&1u)==0u){u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);g_s3_dp[((b+1u)<<3u)|ns].v=1u;}}}}}for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;for(u32 bk=0u;bk<11u;bk++){u32 b=10u-bk;u32 chb=(u32)g_s3_chd[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;for(u32 s=0u;s<8u;s++){if(g_s3_dp[(b<<3u)|s].v){u32 cw=(s>>2u)&1u;for(u32 wb=0u;wb<2u;wb++){u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);if((sum_u&1u)==0u){u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;}}}}}if(g_s3_valid[init_s].v){u32 sp=0u;g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){if(sp==11u){tot_leaves++;u32 hi11=g_s3_stk_acc[11].v>>21u;u32 base=lo|(hi11<<18u);for(u32 hi3=0u;hi3<8u;hi3++){u32 w=base|(hi3<<29u),r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);if(lhs==K_tgt&&n_found<out_cap){g_s3_w9_w8_union[(bank_bit<<3u)|n_found].v=w;n_found++;}}sp--;continue;}u32 wb=(u32)g_s3_stk_u[sp].v;if(wb>=2u){sp--;continue;}g_s3_stk_u[sp].v=(u8)(wb+1u);u32 b=sp,s=(u32)g_s3_stk_st[sp].v;u32 cw=(s>>2u)&1u;u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 chb=(u32)g_s3_chd[b].v;u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);if((sum_u&1u)==0u){u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);if(g_s3_valid[((b+1u)<<3u)|ns].v){u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE u32 verify_phase1_core_r41(u32 s5_0,u32 s5_1,u32 s5_2,u32 s5_3,u32 s5_4,u32 s5_5,u32 s5_6,u32 s5_7,u32 wl5,u32 wl6,u32 wl7,u32 wl8,u32 wl9,u32 wl10,u32 wl11,u32 wl12,u32 wl13,u32 wl14,u32 wl15,u32 wr5,u32 wr6,u32 wr7,u32 wr8,u32 wr9,u32 wr10,u32 wr11,u32 wr12,u32 wr13,u32 wr14,u32 wr15,u16 d13_id,u32*out_CV1_0){u32 _dw12=alg_dw12((d13_id>>8u)&7u),_w17=alg_w17((d13_id>>8u)&7u);u32 L0=s5_0,L1=s5_1,L2=s5_2,L3=s5_3,L4=s5_4,L5=s5_5,L6=s5_6,L7=s5_7;u32 R0=s5_0,R1=s5_1,R2=s5_2,R3=s5_3,R4=s5_4,R5=s5_5,R6=s5_6,R7=s5_7;
#define V41_STEP(rk, wl, wr) do { \
sha256_round(&L0,&L1,&L2,&L3,&L4,&L5,&L6,&L7,(wl),SHA256_K41[(rk)]);\
sha256_round(&R0,&R1,&R2,&R3,&R4,&R5,&R6,&R7,(wr),SHA256_K41[(rk)]);\
}while(0)
V41_STEP(5,wl5,wr5);V41_STEP(6,wl6,wr6);V41_STEP(7,wl7,wr7);V41_STEP(8,wl8,wr8);V41_STEP(9,wl9,wr9);V41_STEP(10,wl10,wr10);V41_STEP(11,wl11,wr11);V41_STEP(12,wl12,wr12);V41_STEP(13,wl13,wr13);V41_STEP(14,wl14,wr14);V41_STEP(15,wl15,wr15);V41_STEP(16,RING_W16_L,RING_W16_L+RING_DW16);V41_STEP(17,_w17,_w17+B31_DK);
#undef V41_STEP
u32 bad=0u;bad|=(L0^R0)|(L1^R1)|(L4^R4);bad|=((L1&CORE_XA)^RING_APM);bad|=((L4&CORE_ME4)^CORE_VE4);bad|=((L2&CORE_M_A19)^CORE_A1_19)|((R2&CORE_M_A19)^CORE_A2_19)|((L2^R2)^CORE_M_A19);bad|=((L3^R3)^B31_DK);bad|=((L5&CORE_M_E20)^CORE_E1_20)|((R5&CORE_M_E20)^CORE_E2_20)|((L5^R5)^CORE_M_E20);bad|=((L6&CORE_M_E19)^CORE_E1_19)|((R6&CORE_M_E19)^CORE_E2_19)|((L6^R6)^CORE_M_E19);bad|=((L7-R7)^CORE_DE18);bad|=((L0-_w17)^RING_CA)|((L4-_w17)^RING_CE);bad|=((wl6^wr6)&P1_R6_MASK);if(bad!=0u)return 0u;u32 a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3,e8=s5_4,e7=s5_5;u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cv1_0=e7-a7+S0(a6)+MAJ(a6,a5,a4);u32 ML2=0x22222222u,MR2=0x22222222u;u32 ML1=_w17-s1(wl15)-wl10-s0(ML2),MR1=ML1;u32 ML0=RING_W16_L-s1(wl14)-wl9-s0(ML1),MR0=ML0;u32 ML3=0x33333333u,MR3=0x33333333u,ML4=0x44444444u,MR4=0x44444444u;u32 ML5=wl5,ML6=wl6,ML7=wl7,ML8=wl8,ML9=wl9,ML10=wl10,ML11=wl11,ML12=wl12,ML13=wl13,ML14=wl14,ML15=wl15;u32 MR5=wr5,MR6=wr6,MR7=wr7,MR8=wr8,MR9=wr9,MR10=wr10,MR11=wr11,MR12=wr12,MR13=wr13,MR14=wr14,MR15=wr15;u32 ML16=s1(ML14)+ML9+s0(ML1)+ML0;u32 MR16=s1(MR14)+MR9+s0(MR1)+MR0;u32 ML17=s1(ML15)+ML10+s0(ML2)+ML1;u32 MR17=s1(MR15)+MR10+s0(MR2)+MR1;u32 ML18=s1(ML16)+ML11+s0(ML3)+ML2;u32 MR18=s1(MR16)+MR11+s0(MR3)+MR2;u32 ML19=s1(ML17)+ML12+s0(ML4)+ML3;u32 MR19=s1(MR17)+MR12+s0(MR4)+MR3;u32 ML20=s1(ML18)+ML13+s0(ML5)+ML4;u32 MR20=s1(MR18)+MR13+s0(MR5)+MR4;u32 ML21=s1(ML19)+ML14+s0(ML6)+ML5;u32 MR21=s1(MR19)+MR14+s0(MR6)+MR5;u32 ML22=s1(ML20)+ML15+s0(ML7)+ML6;u32 MR22=s1(MR20)+MR15+s0(MR7)+MR6;u32 ML23=s1(ML21)+ML16+s0(ML8)+ML7;u32 MR23=s1(MR21)+MR16+s0(MR8)+MR7;u32 ML24=s1(ML22)+ML17+s0(ML9)+ML8;u32 MR24=s1(MR22)+MR17+s0(MR9)+MR8;u32 ML25=s1(ML23)+ML18+s0(ML10)+ML9;u32 MR25=s1(MR23)+MR18+s0(MR10)+MR9;u32 ML26=s1(ML24)+ML19+s0(ML11)+ML10;u32 MR26=s1(MR24)+MR19+s0(MR11)+MR10;u32 ML27=s1(ML25)+ML20+s0(ML12)+ML11;u32 MR27=s1(MR25)+MR20+s0(MR12)+MR11;u32 sbad=0u;u32 m21=(wl6==wr6)?P1_FIBER_MASK:0u;sbad|=((MR16-ML16)^RING_DW16)&P1_FIBER_MASK;sbad|=((MR17-ML17)^B31_DK)&P1_FIBER_MASK;sbad|=((MR18-ML18)|(MR19-ML19)|(MR20-ML20))&P1_FIBER_MASK;sbad|=((MR21-ML21)|(MR22-ML22)|(MR23-ML23)|(MR24-ML24)|(MR25-ML25))&m21;sbad|=((MR26-ML26)^B31_DK)&m21;sbad|=(MR27-ML27)&m21;u32 _dw13=cur_dw13_k((u32)d13_id&31u);u32 _dw14=alg_fam0_d14((d13_id>>5u)&7u);u32 y13=ds0_add(wl13,_dw13)+_dw12;u32 f13_ok=(((y13+g_pre_im0)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im1)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im2)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im3)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im4)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im5)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im6)&P1_FIBER_MASK)==0u)|(((y13+g_pre_im7)&P1_FIBER_MASK)==0u);if(!f13_ok)sbad|=1u;sbad|=(ds0_add(wl14,_dw14)+_dw13)&P1_FIBER_MASK;sbad|=(ds0_add(wl15,RING_DW15)+_dw14)&P1_FIBER_MASK;sbad|=(ds0_add(RING_W16_L,RING_DW16)+RING_DW15)&P1_FIBER_MASK;sbad|=(ds0_add(_w17,B31_DK)+RING_DW16)&P1_FIBER_MASK;if(sbad!=0u)return 0u;*out_CV1_0=cv1_0;return 1u;}typedef struct{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9;}c10_t;typedef struct{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13;}c14_t;typedef struct{b1 q1,q0,ca1,ca2,ce1,ce2;}pk6_t;typedef struct{b1 m0;}sm7_t;typedef struct{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9;}lo10_t;static const sm7_t SM7_FULL={1};typedef struct{u8 cnt;pk6_t pk[5];sm7_t sm[5];}pk_set_t;typedef struct{b1 is_p1;u32 w15;c14_t c;pk6_t pk;sm7_t sm;u8 is_multi;u8 ps_cnt;pk6_t m_pk[5];sm7_t m_sm[5];u64 m_ovf0;}u4_fr_node_t;typedef struct{u8 c_ch13L,m_ch13L,c_ch13R,m_ch13R;u8 c_m98L,x_m98L,c_m98R,x_m98R;u8 AR8,AL8,ER12,EL12;u8 dba1,dba2,u_const,outer_dw;}w15_hi6_t;typedef struct{b1 ab0_6,ab0_7,ab0_8,ab0_9,ab0_10,ab0_11,ab0_12,ab0_13,ab0_14,ab0_15,ab0_16,ab0_17,ab0_18,ab0_19,ab0_20,ab0_21,ab0_22,ab0_23,ab0_24,ab0_25,ab0_26,ab0_27,ab0_28,ab0_29,ab0_30,ab0_31;b1 ab1_6,ab1_7,ab1_8,ab1_9,ab1_10,ab1_11,ab1_12,ab1_13,ab1_14,ab1_15,ab1_16,ab1_17,ab1_18,ab1_19,ab1_20,ab1_21,ab1_22,ab1_23,ab1_24,ab1_25,ab1_26,ab1_27,ab1_28,ab1_29,ab1_30,ab1_31;b1 t11l_6,t11l_7,t11l_8,t11l_9,t11l_10,t11l_11,t11l_12,t11l_13,t11l_14,t11l_15,t11l_16,t11l_17,t11l_18,t11l_19,t11l_20,t11l_21,t11l_22,t11l_23,t11l_24,t11l_25,t11l_26,t11l_27,t11l_28,t11l_29,t11l_30,t11l_31;b1 t11r_6,t11r_7,t11r_8,t11r_9,t11r_10,t11r_11,t11r_12,t11r_13,t11r_14,t11r_15,t11r_16,t11r_17,t11r_18,t11r_19,t11r_20,t11r_21,t11r_22,t11r_23,t11r_24,t11r_25,t11r_26,t11r_27,t11r_28,t11r_29,t11r_30,t11r_31;b1 ce0l_6,ce0l_7,ce0l_8,ce0l_9,ce0l_10,ce0l_11,ce0l_12,ce0l_13,ce0l_14,ce0l_15,ce0l_16,ce0l_17,ce0l_18,ce0l_19,ce0l_20,ce0l_21,ce0l_22,ce0l_23,ce0l_24,ce0l_25,ce0l_26,ce0l_27,ce0l_28,ce0l_29,ce0l_30,ce0l_31;b1 ce0r_6,ce0r_7,ce0r_8,ce0r_9,ce0r_10,ce0r_11,ce0r_12,ce0r_13,ce0r_14,ce0r_15,ce0r_16,ce0r_17,ce0r_18,ce0r_19,ce0r_20,ce0r_21,ce0r_22,ce0r_23,ce0r_24,ce0r_25,ce0r_26,ce0r_27,ce0r_28,ce0r_29,ce0r_30,ce0r_31;b1 ct0l_6,ct0l_7,ct0l_8,ct0l_9,ct0l_10,ct0l_11,ct0l_12,ct0l_13,ct0l_14,ct0l_15,ct0l_16,ct0l_17,ct0l_18,ct0l_19,ct0l_20,ct0l_21,ct0l_22,ct0l_23,ct0l_24,ct0l_25,ct0l_26,ct0l_27,ct0l_28,ct0l_29,ct0l_30,ct0l_31;b1 ct0r_6,ct0r_7,ct0r_8,ct0r_9,ct0r_10,ct0r_11,ct0r_12,ct0r_13,ct0r_14,ct0r_15,ct0r_16,ct0r_17,ct0r_18,ct0r_19,ct0r_20,ct0r_21,ct0r_22,ct0r_23,ct0r_24,ct0r_25,ct0r_26,ct0r_27,ct0r_28,ct0r_29,ct0r_30,ct0r_31;b1 r14_6,r14_7,r14_8,r14_9,r14_10,r14_11,r14_12,r14_13,r14_14,r14_15,r14_16,r14_17,r14_18,r14_19,r14_20,r14_21,r14_22,r14_23,r14_24,r14_25,r14_26,r14_27,r14_28,r14_29,r14_30,r14_31;b1 cchL_6,cchL_7,cchL_8,cchL_9,cchL_10,cchL_11,cchL_12,cchL_13,cchL_14,cchL_15,cchL_16,cchL_17,cchL_18,cchL_19,cchL_20,cchL_21,cchL_22,cchL_23,cchL_24,cchL_25,cchL_26,cchL_27,cchL_28,cchL_29,cchL_30,cchL_31;b1 mchL_6,mchL_7,mchL_8,mchL_9,mchL_10,mchL_11,mchL_12,mchL_13,mchL_14,mchL_15,mchL_16,mchL_17,mchL_18,mchL_19,mchL_20,mchL_21,mchL_22,mchL_23,mchL_24,mchL_25,mchL_26,mchL_27,mchL_28,mchL_29,mchL_30,mchL_31;b1 cchR_6,cchR_7,cchR_8,cchR_9,cchR_10,cchR_11,cchR_12,cchR_13,cchR_14,cchR_15,cchR_16,cchR_17,cchR_18,cchR_19,cchR_20,cchR_21,cchR_22,cchR_23,cchR_24,cchR_25,cchR_26,cchR_27,cchR_28,cchR_29,cchR_30,cchR_31;b1 mchR_6,mchR_7,mchR_8,mchR_9,mchR_10,mchR_11,mchR_12,mchR_13,mchR_14,mchR_15,mchR_16,mchR_17,mchR_18,mchR_19,mchR_20,mchR_21,mchR_22,mchR_23,mchR_24,mchR_25,mchR_26,mchR_27,mchR_28,mchR_29,mchR_30,mchR_31;b1 cmL_6,cmL_7,cmL_8,cmL_9,cmL_10,cmL_11,cmL_12,cmL_13,cmL_14,cmL_15,cmL_16,cmL_17,cmL_18,cmL_19,cmL_20,cmL_21,cmL_22,cmL_23,cmL_24,cmL_25,cmL_26,cmL_27,cmL_28,cmL_29,cmL_30,cmL_31;b1 xmL_6,xmL_7,xmL_8,xmL_9,xmL_10,xmL_11,xmL_12,xmL_13,xmL_14,xmL_15,xmL_16,xmL_17,xmL_18,xmL_19,xmL_20,xmL_21,xmL_22,xmL_23,xmL_24,xmL_25,xmL_26,xmL_27,xmL_28,xmL_29,xmL_30,xmL_31;b1 cmR_6,cmR_7,cmR_8,cmR_9,cmR_10,cmR_11,cmR_12,cmR_13,cmR_14,cmR_15,cmR_16,cmR_17,cmR_18,cmR_19,cmR_20,cmR_21,cmR_22,cmR_23,cmR_24,cmR_25,cmR_26,cmR_27,cmR_28,cmR_29,cmR_30,cmR_31;b1 xmR_6,xmR_7,xmR_8,xmR_9,xmR_10,xmR_11,xmR_12,xmR_13,xmR_14,xmR_15,xmR_16,xmR_17,xmR_18,xmR_19,xmR_20,xmR_21,xmR_22,xmR_23,xmR_24,xmR_25,xmR_26,xmR_27,xmR_28,xmR_29,xmR_30,xmR_31;b1 ar8_6,ar8_7,ar8_8,ar8_9,ar8_10,ar8_11,ar8_12,ar8_13,ar8_14,ar8_15,ar8_16,ar8_17,ar8_18,ar8_19,ar8_20,ar8_21,ar8_22,ar8_23,ar8_24,ar8_25,ar8_26,ar8_27,ar8_28,ar8_29,ar8_30,ar8_31;b1 al8_6,al8_7,al8_8,al8_9,al8_10,al8_11,al8_12,al8_13,al8_14,al8_15,al8_16,al8_17,al8_18,al8_19,al8_20,al8_21,al8_22,al8_23,al8_24,al8_25,al8_26,al8_27,al8_28,al8_29,al8_30,al8_31;b1 er12_6,er12_7,er12_8,er12_9,er12_10,er12_11,er12_12,er12_13,er12_14,er12_15,er12_16,er12_17,er12_18,er12_19,er12_20,er12_21,er12_22,er12_23,er12_24,er12_25,er12_26,er12_27,er12_28,er12_29,er12_30,er12_31;b1 el12_6,el12_7,el12_8,el12_9,el12_10,el12_11,el12_12,el12_13,el12_14,el12_15,el12_16,el12_17,el12_18,el12_19,el12_20,el12_21,el12_22,el12_23,el12_24,el12_25,el12_26,el12_27,el12_28,el12_29,el12_30,el12_31;b1 dba1_6,dba1_7,dba1_8,dba1_9,dba1_10,dba1_11,dba1_12,dba1_13,dba1_14,dba1_15,dba1_16,dba1_17,dba1_18,dba1_19,dba1_20,dba1_21,dba1_22,dba1_23,dba1_24,dba1_25,dba1_26,dba1_27,dba1_28,dba1_29,dba1_30,dba1_31;b1 dba2_6,dba2_7,dba2_8,dba2_9,dba2_10,dba2_11,dba2_12,dba2_13,dba2_14,dba2_15,dba2_16,dba2_17,dba2_18,dba2_19,dba2_20,dba2_21,dba2_22,dba2_23,dba2_24,dba2_25,dba2_26,dba2_27,dba2_28,dba2_29,dba2_30,dba2_31;b1 uc_6,uc_7,uc_8,uc_9,uc_10,uc_11,uc_12,uc_13,uc_14,uc_15,uc_16,uc_17,uc_18,uc_19,uc_20,uc_21,uc_22,uc_23,uc_24,uc_25,uc_26,uc_27,uc_28,uc_29,uc_30,uc_31;b1 odw_6,odw_7,odw_8,odw_9,odw_10,odw_11,odw_12,odw_13,odw_14,odw_15,odw_16,odw_17,odw_18,odw_19,odw_20,odw_21,odw_22,odw_23,odw_24,odw_25,odw_26,odw_27,odw_28,odw_29,odw_30,odw_31;}w15_b1_t;static b1 g_p1_full=0;static w15_outer_t g_p1_o_lv[5]__attribute__((aligned(32)));static w15_hi6_t g_p1_h_lv[5]__attribute__((aligned(32)));static w15_hi6_t g_w15_h;static w15_b1_t g_w15_b1;ALWAYS_INLINE void set_r14_o_2_5(u32 rv){g_w15_o.rhs14=(g_w15_o.rhs14&0x3u)|(rv&0xFFFFFFFCu);}ALWAYS_INLINE void set_r14_bits_6_31(u32 rv){_LB26(r14,rv)}ALWAYS_INLINE void set_r14_bits_9_31(u32 rv){_LB(r14,rv,9);_LB(r14,rv,10);_LB(r14,rv,11);_LB(r14,rv,12);_LB(r14,rv,13);_LB(r14,rv,14);_LB(r14,rv,15);_LB(r14,rv,16);_LB(r14,rv,17);_LB(r14,rv,18);_LB(r14,rv,19);_LB(r14,rv,20);_LB(r14,rv,21);_LB(r14,rv,22);_LB(r14,rv,23);_LB(r14,rv,24);_LB(r14,rv,25);_LB(r14,rv,26);_LB(r14,rv,27);_LB(r14,rv,28);_LB(r14,rv,29);_LB(r14,rv,30);_LB(r14,rv,31);}ALWAYS_INLINE void set_r14_bits_13_31(u32 rv){_LB(r14,rv,13);_LB(r14,rv,14);_LB(r14,rv,15);_LB(r14,rv,16);_LB(r14,rv,17);_LB(r14,rv,18);_LB(r14,rv,19);_LB(r14,rv,20);_LB(r14,rv,21);_LB(r14,rv,22);_LB(r14,rv,23);_LB(r14,rv,24);_LB(r14,rv,25);_LB(r14,rv,26);_LB(r14,rv,27);_LB(r14,rv,28);_LB(r14,rv,29);_LB(r14,rv,30);_LB(r14,rv,31);}static u32 g_cur_uw=0u;static b1 g_cur_is_u31=0;static u32 g_cur_t4=0u;static u32 g_cur_kz0=0u,g_cur_kz1=0u,g_cur_kz2=0u,g_cur_kz3=0u;static u32 g_p1_eq14_oi=0u,g_p1_eq14_blk=0u;
#define g_p1_fr_stage 0u
static b1 g_cur_b2,g_cur_u4,g_cur_u5,g_cur_id0,g_cur_c9,g_cur_sg,g_cur_m0,g_cur_m1,g_cur_m2;static u8 g_cur_k;static b1 g_fp_u10=0,g_fp_u12=0,g_fp_u21=0,g_fp_u27=0;static b1 g_fp_u13=0,g_fp_u16=0,g_fp_u17=0;
static u32 g_p1_ovf_flag=0u;LOCAL_NOINLINE u32 p1_process_eq14_hit(u32 w15,u32 t4,u32 sh_mask);ALWAYS_INLINE b1 pk6_eq(pk6_t a,pk6_t b){return(b1)!((a.q1^b.q1)|(a.q0^b.q0)|(a.ca1^b.ca1)|(a.ca2^b.ca2)|(a.ce1^b.ce1)|(a.ce2^b.ce2));}ALWAYS_INLINE sm7_t sm7_and(sm7_t a,sm7_t b){sm7_t r={(b1)(a.m0&b.m0)};return r;}ALWAYS_INLINE b1 sm7_any(sm7_t a){return a.m0;}ALWAYS_INLINE sm7_t sm7_from_u8(u8 m){sm7_t r={(b1)(m&1u)};return r;}ALWAYS_INLINE sm7_t sm7_or(sm7_t a,sm7_t b){sm7_t r={(b1)(a.m0|b.m0)};return r;}ALWAYS_INLINE void sm7_or_eq(sm7_t*a,sm7_t b){a->m0=(b1)(a->m0|b.m0);}ALWAYS_INLINE u8 sm7_to_u8(sm7_t s){return(u8)s.m0;}ALWAYS_INLINE u8 pk6_to_u8(pk6_t p){return(u8)(((u32)p.q1<<5u)|((u32)p.q0<<4u)|((u32)p.ca1<<3u)|((u32)p.ca2<<2u)|((u32)p.ce1<<1u)|(u32)p.ce2);}ALWAYS_INLINE pk6_t u8_to_pk6(u8 v){pk6_t p;p.q1=_B(v,5);p.q0=_B(v,4);p.ca1=_B(v,3);p.ca2=_B(v,2);p.ce1=_B(v,1);p.ce2=(b1)(v&1u);return p;}ALWAYS_INLINE c10_t c14_to_c10(c14_t c){c10_t r={c.c0,c.c1,c.c2,c.c3,c.c4,c.c5,c.c6,c.c7,c.c8,c.c9};return r;}ALWAYS_INLINE c14_t c10_to_c14(c10_t c){c14_t r={c.c0,c.c1,c.c2,c.c3,c.c4,c.c5,c.c6,c.c7,c.c8,c.c9,0,0,0,0};return r;}ALWAYS_INLINE u64 bit_mask_u64_const(u32 idx){u64 m=1ULL;m=(idx&1u)?(m<<1u):m;m=(idx&2u)?(m<<2u):m;m=(idx&4u)?(m<<4u):m;m=(idx&8u)?(m<<8u):m;m=(idx&16u)?(m<<16u):m;m=(idx&32u)?(m<<32u):m;return m;}ALWAYS_INLINE u32 ctz64_const(u64 x){u32 n=0u;if((x&0x00000000FFFFFFFFULL)==0ULL){n+=32u;x>>=32u;}if((x&0x000000000000FFFFULL)==0ULL){n+=16u;x>>=16u;}if((x&0x00000000000000FFULL)==0ULL){n+=8u;x>>=8u;}if((x&0x000000000000000FULL)==0ULL){n+=4u;x>>=4u;}if((x&0x0000000000000003ULL)==0ULL){n+=2u;x>>=2u;}if((x&0x0000000000000001ULL)==0ULL){n+=1u;}return n;}ALWAYS_INLINE void ovf_or_sm(u64 ovf[1],u64 bit,sm7_t sm){if(sm.m0)ovf[0]|=bit;if(0)ovf[1]|=bit;if(0)ovf[2]|=bit;if(0)ovf[3]|=bit;if(0)ovf[4]|=bit;if(0)ovf[5]|=bit;if(0)ovf[6]|=bit;}ALWAYS_INLINE sm7_t ovf_sm_at(const u64 ovf[1],u32 id){sm7_t sm={bit_u64_const(ovf[0],id)};return sm;}ALWAYS_INLINE void ps_push_b1_ovf(pk_set_t*ps,pk6_t p,sm7_t sm,u64 ovf[1]){if(ps->cnt==6u){ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(p)),sm);return;}for(u32 s=0u;s<1u;s++)ovf[s]=0ULL;ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(ps->pk[0])),ps->sm[0]);ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(ps->pk[1])),ps->sm[1]);ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(ps->pk[2])),ps->sm[2]);ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(ps->pk[3])),ps->sm[3]);ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(ps->pk[4])),ps->sm[4]);ovf_or_sm(ovf,bit_mask_u64_const((u32)pk6_to_u8(p)),sm);ps->cnt=6u;}ALWAYS_INLINE void ps_push_b1(pk_set_t*ps,pk6_t p,sm7_t sm,u64 ovf[1]){u8 c=ps->cnt;if(c==6u){ps_push_b1_ovf(ps,p,sm,ovf);return;}if(c==0u){ps->pk[0]=p;ps->sm[0]=sm;ps->cnt=1u;return;}if(pk6_eq(ps->pk[0],p)){sm7_or_eq(&ps->sm[0],sm);return;}if(c==1u){ps->pk[1]=p;ps->sm[1]=sm;ps->cnt=2u;return;}if(pk6_eq(ps->pk[1],p)){sm7_or_eq(&ps->sm[1],sm);return;}if(c==2u){ps->pk[2]=p;ps->sm[2]=sm;ps->cnt=3u;return;}if(pk6_eq(ps->pk[2],p)){sm7_or_eq(&ps->sm[2],sm);return;}if(c==3u){ps->pk[3]=p;ps->sm[3]=sm;ps->cnt=4u;return;}if(pk6_eq(ps->pk[3],p)){sm7_or_eq(&ps->sm[3],sm);return;}if(c==4u){ps->pk[4]=p;ps->sm[4]=sm;ps->cnt=5u;return;}if(pk6_eq(ps->pk[4],p)){sm7_or_eq(&ps->sm[4],sm);return;}ps_push_b1_ovf(ps,p,sm,ovf);}ALWAYS_INLINE void p1_ovf_unpack(const u64 ov[1],pk_set_t*out,u64 tmp_ov[1]){u64 uni=0ULL;for(u32 s=0u;s<1u;s++)uni|=ov[s];out->cnt=0u;while(uni){u32 id=ctz64_const(uni);uni&=uni-1ULL;ps_push_b1(out,u8_to_pk6((u8)id),ovf_sm_at(ov,id),tmp_ov);}}ALWAYS_INLINE void bool_next_q(b1 q1,b1 A,b1 B,b1 nC,b1 nD,b1 nr,b1 t1,b1 s1,b1 t2,b1*nq1,b1*nq0){b1 c1=(A&B)|(t1&nC);b1 c2=(s1&nD)|(t2&nr);b1 t3=q1^c1;*nq0=t3^c2;*nq1=(q1&c1)|(t3&c2);}typedef struct{b1 el11,er11,al7,ar7,chL,chR,e10L,e10R,mL,mR,t10L,t10R;b1 t2,t3,t4,t5,t6,t7,t8,t9,da1,da2,ba1,ba2,be1,be2;b1 mchL,mchR,xmL,xmR,ar8,al8,er12,el12,nr;b1 ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r;b1 dba1,dba2,uc,odw;}pre15_t;ALWAYS_INLINE pre15_t bool_pre15_make_wb0(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,b1 dba1,b1 dba2,b1 uc,b1 odw,c10_t c){pre15_t p;p.ab0=ab0;p.ab1=ab1;p.el11=ab0^c.c0;p.er11=ab1^c.c1;p.t11l=t11l;p.t11r=t11r;p.t2=p.el11^t11l;p.al7=p.t2^c.c2;p.t3=p.er11^t11r;p.ar7=p.t3^c.c3;p.mchL=mchL;p.mchR=mchR;p.chL=cchL^(mchL&p.el11);p.chR=cchR^(mchR&p.er11);p.ce0l=ce0l;p.ce0r=ce0r;p.t4=ce0l^p.chL;p.e10L=p.t4^c.c4;p.t5=ce0r^p.chR;p.e10R=p.t5^c.c5;p.xmL=xmL;p.xmR=xmR;p.mL=cmL^(xmL&p.al7);p.mR=cmR^(xmR&p.ar7);p.ct0l=ct0l;p.ct0r=ct0r;p.t6=ct0l^p.mL;p.t10L=p.t6^c.c6;p.t7=ct0r^p.mR;p.t10R=p.t7^c.c7;p.t8=p.e10R^p.t10R;p.ba1=p.t8^c.c8;p.da1=p.ba1;p.t9=p.e10L^p.t10L;p.ba2=p.t9^c.c9;p.da2=p.ba2;p.be1=p.e10R;p.be2=p.e10L;p.ar8=ar8;p.al8=al8;p.er12=er12;p.el12=el12;p.nr=(b1)!r14;p.dba1=dba1;p.dba2=dba2;p.uc=uc;p.odw=odw;return p;}ALWAYS_INLINE pre15_t bool_pre15_make_wb1_c(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,b1 dba1,b1 dba2,b1 uc,b1 odw,c10_t c){pre15_t p;p.ab0=ab0;p.ab1=ab1;p.el11=(b1)!(ab0^c.c0);p.er11=(b1)!(ab1^c.c1);p.t11l=t11l;p.t11r=t11r;p.t2=p.el11^t11l;p.al7=p.t2^c.c2;p.t3=p.er11^t11r;p.ar7=p.t3^c.c3;p.mchL=mchL;p.mchR=mchR;p.chL=cchL^(mchL&p.el11);p.chR=cchR^(mchR&p.er11);p.ce0l=ce0l;p.ce0r=ce0r;p.t4=ce0l^p.chL;p.e10L=p.t4^c.c4;p.t5=ce0r^p.chR;p.e10R=p.t5^c.c5;p.xmL=xmL;p.xmR=xmR;p.mL=cmL^(xmL&p.al7);p.mR=cmR^(xmR&p.ar7);p.ct0l=ct0l;p.ct0r=ct0r;p.t6=ct0l^p.mL;p.t10L=p.t6^c.c6;p.t7=ct0r^p.mR;p.t10R=p.t7^c.c7;p.t8=p.e10R^p.t10R;p.ba1=p.t8^c.c8;p.da1=p.ba1;p.t9=p.e10L^p.t10L;p.ba2=p.t9^c.c9;p.da2=p.ba2;p.be1=p.e10R;p.be2=p.e10L;p.ar8=ar8;p.al8=al8;p.er12=er12;p.el12=el12;p.nr=(b1)!r14;p.dba1=dba1;p.dba2=dba2;p.uc=uc;p.odw=odw;return p;}ALWAYS_INLINE pre15_t bool_pre15_make_rt(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,b1 dba1,b1 dba2,b1 uc,b1 odw,c10_t c,b1 wb){pre15_t p;p.ab0=ab0;p.ab1=ab1;p.el11=(ab0^wb)^c.c0;p.er11=(ab1^wb)^c.c1;p.t11l=t11l;p.t11r=t11r;p.t2=p.el11^t11l;p.al7=p.t2^c.c2;p.t3=p.er11^t11r;p.ar7=p.t3^c.c3;p.mchL=mchL;p.mchR=mchR;p.chL=cchL^(mchL&p.el11);p.chR=cchR^(mchR&p.er11);p.ce0l=ce0l;p.ce0r=ce0r;p.t4=ce0l^p.chL;p.e10L=p.t4^c.c4;p.t5=ce0r^p.chR;p.e10R=p.t5^c.c5;p.xmL=xmL;p.xmR=xmR;p.mL=cmL^(xmL&p.al7);p.mR=cmR^(xmR&p.ar7);p.ct0l=ct0l;p.ct0r=ct0r;p.t6=ct0l^p.mL;p.t10L=p.t6^c.c6;p.t7=ct0r^p.mR;p.t10R=p.t7^c.c7;p.t8=p.e10R^p.t10R;p.ba1=p.t8^c.c8;p.da1=p.ba1;p.t9=p.e10L^p.t10L;p.ba2=p.t9^c.c9;p.da2=p.ba2;p.be1=p.e10R;p.be2=p.e10L;p.ar8=ar8;p.al8=al8;p.er12=er12;p.el12=el12;p.nr=(b1)!r14;p.dba1=dba1;p.dba2=dba2;p.uc=uc;p.odw=odw;return p;}ALWAYS_INLINE c10_t bool_car15_p0_rt(const pre15_t*p,c10_t c,b1 wb){c10_t nc;b1 u0=p->ab0^wb,u1=p->ab1^wb;nc.c0=(b1)((((b1)!p->ab0)&wb)|(((b1)!u0)&c.c0));nc.c1=(b1)((((b1)!p->ab1)&wb)|(((b1)!u1)&c.c1));nc.c2=(b1)((((b1)!p->el11)&p->t11l)|(((b1)!p->t2)&c.c2));nc.c3=(b1)((((b1)!p->er11)&p->t11r)|(((b1)!p->t3)&c.c3));nc.c4=(b1)((((b1)!p->ce0l)&p->chL)|(((b1)!p->t4)&c.c4));nc.c5=(b1)((((b1)!p->ce0r)&p->chR)|(((b1)!p->t5)&c.c5));nc.c6=(b1)((((b1)!p->ct0l)&p->mL)|(((b1)!p->t6)&c.c6));nc.c7=(b1)((((b1)!p->ct0r)&p->mR)|(((b1)!p->t7)&c.c7));nc.c8=(b1)((((b1)!p->e10R)&p->t10R)|(((b1)!p->t8)&c.c8));nc.c9=(b1)((((b1)!p->e10L)&p->t10L)|(((b1)!p->t9)&c.c9));return nc;}ALWAYS_INLINE pre15_t bool_pre15_make_p1(b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,b1 ar8,b1 al8,b1 er12,b1 el12,b1 r14,c14_t c,b1 wb){pre15_t p;p.ab0=ab0;p.ab1=ab1;p.el11=(ab0^wb)^c.c0;p.er11=(ab1^wb)^c.c1;p.t11l=t11l;p.t11r=t11r;p.t2=p.el11^t11l;p.al7=p.t2^c.c2;p.t3=p.er11^t11r;p.ar7=p.t3^c.c3;p.mchL=mchL;p.mchR=mchR;p.chL=cchL^(mchL&p.el11);p.chR=cchR^(mchR&p.er11);p.ce0l=ce0l;p.ce0r=ce0r;p.t4=ce0l^p.chL;p.e10L=p.t4^c.c4;p.t5=ce0r^p.chR;p.e10R=p.t5^c.c5;p.xmL=xmL;p.xmR=xmR;p.mL=cmL^(xmL&p.al7);p.mR=cmR^(xmR&p.ar7);p.ct0l=ct0l;p.ct0r=ct0r;p.t6=ct0l^p.mL;p.t10L=p.t6^c.c6;p.t7=ct0r^p.mR;p.t10R=p.t7^c.c7;p.t8=p.e10R^p.t10R;p.da1=p.t8^c.c8;p.ba1=p.da1^c.c10;p.t9=p.e10L^p.t10L;p.da2=p.t9^c.c9;p.ba2=p.da2^c.c11;p.be1=p.e10R^c.c12;p.be2=p.e10L^c.c13;p.ar8=ar8;p.al8=al8;p.er12=er12;p.el12=el12;p.nr=(b1)!r14;p.dba1=0;p.dba2=0;p.uc=0;p.odw=0;return p;}ALWAYS_INLINE c14_t bool_car15_p1(const pre15_t*p,c14_t c,b1 wb){c14_t nc;b1 u0=p->ab0^wb,u1=p->ab1^wb;nc.c0=(b1)((((b1)!p->ab0)&wb)|(((b1)!u0)&c.c0));nc.c1=(b1)((((b1)!p->ab1)&wb)|(((b1)!u1)&c.c1));nc.c2=(b1)((((b1)!p->el11)&p->t11l)|(((b1)!p->t2)&c.c2));nc.c3=(b1)((((b1)!p->er11)&p->t11r)|(((b1)!p->t3)&c.c3));nc.c4=(b1)((((b1)!p->ce0l)&p->chL)|(((b1)!p->t4)&c.c4));nc.c5=(b1)((((b1)!p->ce0r)&p->chR)|(((b1)!p->t5)&c.c5));nc.c6=(b1)((((b1)!p->ct0l)&p->mL)|(((b1)!p->t6)&c.c6));nc.c7=(b1)((((b1)!p->ct0r)&p->mR)|(((b1)!p->t7)&c.c7));nc.c8=(b1)((((b1)!p->e10R)&p->t10R)|(((b1)!p->t8)&c.c8));nc.c9=(b1)((((b1)!p->e10L)&p->t10L)|(((b1)!p->t9)&c.c9));nc.c10=p->da1&c.c10;nc.c11=p->da2&c.c11;nc.c12=p->e10R&c.c12;nc.c13=p->e10L&c.c13;return nc;}ALWAYS_INLINE void p1_ovf_step_b(const pre15_t*p,const u64 in_ovf[1],u64 out_ovf[1],u8 fx_mask,u8 uvv_mask){u32 br_m=p->nr?0u:0xFFFFu;b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7;b1 a2m=p->al8&p->al7,a2x=p->al8^p->al7;b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12;b1 e2c=p->el12&p->el11,e2e=(b1)!p->el12;u32 a1xv=a1x?0xFFFFu:0u,A0=a1m?0xFFFFu:(a1xv&(p->ba1?0x00FFu:0xFF00u));u32 e2ev=e2e?0xFFFFu:0u,B0=e2c?0xFFFFu:(e2ev&(p->be2?0x5555u:0xAAAAu));u32 a2xv=a2x?0xFFFFu:0u,C0=(~(a2m?0xFFFFu:(a2xv&(p->ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1ev=e1e?0xFFFFu:0u,D0=(~(e1c?0xFFFFu:(e1ev&(p->be1?0x3333u:0xCCCCu))))&0xFFFFu;u8 fx_r=fx_mask,uv_r=uvv_mask;for(u32 s=0u;s<1u;s++,fx_r>>=1u,uv_r>>=1u){u64 cv=in_ovf[s];if(!cv){out_ovf[s]=0ULL;continue;}u32 El=(u32)(cv&0xFFFFULL)|(u32)((cv>>16u)&0xFFFF0000ULL);u32 Ol=(u32)((cv>>16u)&0xFFFFULL)|(u32)((cv>>32u)&0xFFFF0000ULL);b1 fx=(b1)(fx_r&1u),uv=(b1)(uv_r&1u);u64 nxt=0ULL;if(!fx||!uv)nxt|=bw_lsb_step_u(El,Ol,A0,B0,C0,D0,br_m,p->ba1,p->ba2,p->be1,p->be2,0u);if(!fx||uv)nxt|=bw_lsb_step_u(El,Ol,A0^a1xv,B0^e2ev,C0^a2xv,D0^e1ev,br_m,p->ba1,p->ba2,p->be1,p->be2,1u);out_ovf[s]=nxt;}}typedef struct{u32 w15,t4,sh_mask;}eq14_q_t;ALWAYS_INLINE void p1_emit_eq14_leaf(u32 w15,sm7_t sm){u8 su=sm7_to_u8(sm);if(su!=0u&&!g_p1_full&&g_p1_eq14_oi<P1_CAP_EQ14_OUTER&&g_p1_eq14_blk<P1_CAP_EQ14_BLK){g_p1_eq14_oi++;g_p1_eq14_blk++;(void)p1_process_eq14_hit(w15,g_cur_t4,(u32)g_cur_k);}}typedef struct{u32 a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e;u32 ba1,ba2,be1,be2,nr;u32 fx,uvv;}w14_eq_t;typedef struct{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;}w14_wbits_t;typedef struct{u32 AL9,AR9,AL8,AR8,AL7,AR7,EL12,ER12,EL11,ER11;u32 T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R;u32 EL10_b,ER10_b,w15,t4,dw13,f13_base,lo11_sh;u32 fT1_9_Lb,fT1_9_Rb,fCE9_Lb,fCE9_Rb,rhs13;u32 n_f13,n_f14,n_f14_oi,cap_rem;u32 uw;b1 lazy_ok;u16 d13_id;}f14_stream_ctx_t;static f14_stream_ctx_t g_f14_st;LOCAL_NOINLINE void p1_check_w14_f13(u32 w14);static w14_eq_t g_w14_eq;static w14_wbits_t g_w14_w __attribute__((unused));static b1 g_w14_is_c01=0;static u32 g_w14_cnt=0u,g_w14_cap=0u;ALWAYS_INLINE u32 w14_pack_w(b1 b31){return _PKW14|((u32)b31<<31u);}ALWAYS_INLINE void w1_next_q(b1 q1,b1 q0_nr,b1 A,b1 B,b1 nC,b1 nD,b1 t1,b1 s1,b1*nq1,b1*nq0){b1 c1=(b1)((A&B)|(t1&nC));b1 c2=(b1)((s1&nD)^q0_nr);b1 t3=(b1)(q1^c1);*nq0=(b1)(t3^c2);*nq1=(b1)((q1&c1)|(t3&c2));}
#ifndef R41_K32_QFT_J28_FLAT_C_INC
#define R41_K32_QFT_J28_FLAT_C_INC
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
#ifdef R41_QFT_STATS
#define _QF_INC(x) do { (x)++; } while (0)
#else
#define _QF_INC(x) do { } while (0)
#endif
ALWAYS_INLINE void r41_qft_allow_w14_bit(u32 b,b1 b10,b1 b12,b1 b13,b1 b16,b1 b17,b1 m1,b1 m2,b1 id0,b1 c9,b1*allow0,b1*allow1){
#if R41_QFT_MODE == 1
if(b==21u){b1 r=(b1)(b12^m1^m2^id0);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
#elif R41_QFT_MODE == 2
_ch _ad
#elif R41_QFT_MODE == 3
_ch _ad
else if(b==27u&&!b13){b1 r=(b1)(b17^b10^m2^id0^c9^1u);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
#elif R41_QFT_MODE == 4
_ch _ad
else if(b==27u){b1 r=(b1)(b17^b10^m2^id0^c9^1u);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
#elif R41_QFT_MODE == 5
if(b==17u&&!b13){b1 r=(b1)((b12&1u)?0u:(b1)!b16);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
_ad
else if(b==27u){
if(!b13){b1 r=(b1)(b17^b10^m2^id0^c9^1u);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
else if(b17==b16){b1 r=(b1)(b17^b10^m2^id0^c9);*allow0=(b1)(*allow0&(b1)!r);*allow1=(b1)(*allow1&r);}
}
#elif R41_QFT_MODE == 8
if(b==13u){*allow0=0u;}
else if(b==17u&&b16){*allow1=0u;}
_ad
#endif
(void)b;(void)b10;(void)b12;(void)b13;(void)b16;(void)b17;(void)m1;(void)m2;(void)id0;(void)c9;(void)allow0;(void)allow1;}ALWAYS_INLINE b1 _qf_step1(u32 b,pk6_t pk,b1 wb,pk6_t*nxt_pk){b1 a1m=(b1)((g_w14_eq.a1m>>b)&1u),a1x=(b1)((g_w14_eq.a1x>>b)&1u);b1 a2m=(b1)((g_w14_eq.a2m>>b)&1u),a2x=(b1)((g_w14_eq.a2x>>b)&1u);b1 e1c=(b1)((g_w14_eq.e1c>>b)&1u),e1e=(b1)((g_w14_eq.e1e>>b)&1u);b1 e2c=(b1)((g_w14_eq.e2c>>b)&1u),e2e=(b1)((g_w14_eq.e2e>>b)&1u);b1 ba1=(b1)((g_w14_eq.ba1>>b)&1u),ba2=(b1)((g_w14_eq.ba2>>b)&1u);b1 be1=(b1)((g_w14_eq.be1>>b)&1u),be2=(b1)((g_w14_eq.be2>>b)&1u);b1 nr=(b1)((g_w14_eq.nr>>b)&1u);b1 u1=(b1)(wb^1u);b1 ta1=(b1)(pk.ca1^ba1),ta2=(b1)(pk.ca2^ba2),te1=(b1)(pk.ce1^be1),te2=(b1)(pk.ce2^be2);b1 sa1=(b1)(ta1^u1),sa2=(b1)(ta2^u1),se1=(b1)(te1^u1),se2=(b1)(te2^u1);b1 A=(b1)(a1m^(a1x&sa1)),B=(b1)(e2c^(e2e&se2));b1 nC=(b1)((a2m^(a2x&sa2))^1u),nD=(b1)((e1c^(e1e&se1))^1u);
b1 t1=(b1)(A^B),s1=(b1)(t1^nC),t2=(b1)(s1^nD);
if(!(b1)(t2^pk.q0^nr))return 0u;
b1 q0_nr=(b1)(pk.q0&nr);
b1 c1=(b1)((A&B)|(t1&nC)),c2=(b1)((s1&nD)^q0_nr),t3=(b1)(pk.q1^c1);nxt_pk->q0=(b1)(t3^c2);nxt_pk->q1=(b1)((pk.q1&c1)|(t3&c2));nxt_pk->ca1=(b1)((pk.ca1&ba1)|(u1&ta1));nxt_pk->ca2=(b1)((pk.ca2&ba2)|(u1&ta2));nxt_pk->ce1=(b1)((pk.ce1&be1)|(u1&te1));nxt_pk->ce2=(b1)((pk.ce2&be2)|(u1&te2));return 1u;}
#define _QF_F_OPEN(tag, b, pk_in, w_in) \
{u32 _msk##tag=0u;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
{_QF_INC(g_qft_w14_nodes);\
b1 _a1m=(b1)((g_w14_eq.a1m>>(b))&1u),_a1x=(b1)((g_w14_eq.a1x>>(b))&1u);\
b1 _a2m=(b1)((g_w14_eq.a2m>>(b))&1u),_a2x=(b1)((g_w14_eq.a2x>>(b))&1u);\
b1 _e1c=(b1)((g_w14_eq.e1c>>(b))&1u),_e1e=(b1)((g_w14_eq.e1e>>(b))&1u);\
b1 _e2c=(b1)((g_w14_eq.e2c>>(b))&1u),_e2e=(b1)((g_w14_eq.e2e>>(b))&1u);\
b1 _ba1=(b1)((g_w14_eq.ba1>>(b))&1u),_ba2=(b1)((g_w14_eq.ba2>>(b))&1u);\
b1 _be1=(b1)((g_w14_eq.be1>>(b))&1u),_be2=(b1)((g_w14_eq.be2>>(b))&1u);\
b1 _nr=(b1)((g_w14_eq.nr>>(b))&1u);\
pk6_t _pk=(pk_in);\
b1 _sa1=(b1)(_pk.ca1^_ba1),_sa2=(b1)(_pk.ca2^_ba2),_se1=(b1)(_pk.ce1^_be1),_se2=(b1)(_pk.ce2^_be2);\
b1 _A1=(b1)(_a1m^(_a1x&_sa1)),_B1=(b1)(_e2c^(_e2e&_se2));\
b1 _nC1=(b1)((_a2m^(_a2x&_sa2))^1u),_nD1=(b1)((_e1c^(_e1e&_se1))^1u);\
b1 _t1=(b1)(_A1^_B1),_s1=(b1)(_t1^_nC1),_ok1=(b1)(_s1^_nD1^_pk.q0^_nr);\
b1 _ok0=(b1)(_ok1^_a1x^_a2x^_e1e^_e2e);\
b1 _qnr=(b1)(_pk.q0&_nr);\
if(_ok0){\
b1 _A0=(b1)(_A1^_a1x),_B0=(b1)(_B1^_e2e),_nC0=(b1)(_nC1^_a2x),_nD0=(b1)(_nD1^_e1e);\
b1 _u0=(b1)(_A0^_B0),_v0=(b1)(_u0^_nC0);\
b1 _c1=(b1)((_A0&_B0)|(_u0&_nC0)),_c2=(b1)((_v0&_nD0)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p0##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p0##tag.q0=(b1)(_t3^_c2);\
_p0##tag.ca1=(b1)(_pk.ca1|_ba1);_p0##tag.ca2=(b1)(_pk.ca2|_ba2);\
_p0##tag.ce1=(b1)(_pk.ce1|_be1);_p0##tag.ce2=(b1)(_pk.ce2|_be2);\
_msk##tag|=1u;\
}\
if(_ok1){\
b1 _c1=(b1)((_A1&_B1)|(_t1&_nC1)),_c2=(b1)((_s1&_nD1)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p1##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p1##tag.q0=(b1)(_t3^_c2);\
_p1##tag.ca1=(b1)(_pk.ca1&_ba1);_p1##tag.ca2=(b1)(_pk.ca2&_ba2);\
_p1##tag.ce1=(b1)(_pk.ce1&_be1);_p1##tag.ce2=(b1)(_pk.ce2&_be2);\
_msk##tag|=2u;\
}\
}\
for(u32 _wb##tag=0u;_wb##tag<2u;_wb##tag++){\
if((_msk##tag>>_wb##tag)&1u){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
u32 _w##tag=(w_in)|(_wb##tag<<(b));
#define _QF_F_CLOSE() } } }
#define _QF_X_OPEN(tag, b, wb_expr, pk_in, w_in) \
{pk6_t _pk##tag={0,0,0,0,0,0};b1 _wb##tag=(b1)(wb_expr);b1 _ok##tag;\
_QF_INC(g_qft_w14_nodes);\
_ok##tag=_qf_step1((b),(pk_in),_wb##tag,&_pk##tag);\
if(_ok##tag){\
u32 _w##tag=(w_in)|((u32)_wb##tag<<(b));
#define _QF_X_CLOSE() } }
#define _QF_C_OPEN(tag, b, al0_e, al1_e, pk_in, w_in) \
{u32 _msk##tag=0u;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
b1 _al0##tag=(b1)(al0_e),_al1##tag=(b1)(al1_e);\
_QF_INC(g_qft_w14_nodes);\
if(_al0##tag&&_qf_step1((b),(pk_in),0u,&_p0##tag))_msk##tag|=1u;\
if(_al1##tag&&_qf_step1((b),(pk_in),1u,&_p1##tag))_msk##tag|=2u;\
for(u32 _wb##tag=0u;_wb##tag<2u;_wb##tag++){\
if((_msk##tag>>_wb##tag)&1u){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
u32 _w##tag=(w_in)|(_wb##tag<<(b));
#define _QF_C_CLOSE() } } }
LOCAL_NOINLINE void w14_qft_flat(void){b1 _b2=g_cur_b2,_u4=g_cur_u4,_u5=g_cur_u5,_id0=g_cur_id0,_c9=g_cur_c9,_sg=g_cur_sg;b1 _fm0=g_cur_m0,_fm1=g_cur_m1,_fm2=g_cur_m2;b1 _ga=(b1)(_fm1^_fm2^_id0);b1 _x17k=(b1)(_fm2^_id0^_c9^1u);(void)_ga;(void)_x17k;pk6_t _pk_init;_pk_init.q1=1;_pk_init.q0=0;_pk_init.ca1=0;_pk_init.ca2=0;_pk_init.ce1=0;_pk_init.ce2=0;_QF_F_OPEN(0,0u,_pk_init,0u)_QF_F_OPEN(1,1u,_pk0,_w0)_QF_F_OPEN(2,2u,_pk1,_w1)_QF_F_OPEN(3,3u,_pk2,_w2)_QF_X_OPEN(4,4u,(b1)!_u4,_pk3,_w3)_QF_X_OPEN(5,5u,(b1)!_u5,_pk4,_w4)_QF_F_OPEN(6,6u,_pk5,_w5)_QF_X_OPEN(7,7u,0u,_pk6,_w6)_QF_X_OPEN(8,8u,1u,_pk7,_w7)_QF_X_OPEN(9,9u,0u,_pk8,_w8)_QF_X_OPEN(10,10u,(b1)!g_fp_u10,_pk9,_w9)b1 _b10=(b1)_wb10;(void)_b10;_QF_X_OPEN(11,11u,1u,_pk10,_w10)_QF_X_OPEN(12,12u,(b1)!g_fp_u12,_pk11,_w11)b1 _b12=(b1)_wb12;(void)_b12;
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5
_QF_X_OPEN(13,13u,(b1)!g_fp_u13,_pk12,_w12)
#elif R41_QFT_MODE == 8
_QF_X_OPEN(13,13u,1u,_pk12,_w12)
#else
_QF_F_OPEN(13,13u,_pk12,_w12)
#endif
b1 _b13=(b1)_wb13;(void)_b13;_QF_X_OPEN(14,14u,1u,_pk13,_w13)_QF_X_OPEN(15,15u,0u,_pk14,_w14)
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5
_QF_X_OPEN(16,16u,(b1)!g_fp_u16,_pk15,_w15)
#else
_QF_F_OPEN(16,16u,_pk15,_w15)
#endif
b1 _b16=(b1)_wb16;(void)_b16;
#if R41_QFT_MODE == 2 || R41_QFT_MODE == 3 || R41_QFT_MODE == 4
_QF_X_OPEN(17,17u,(b1)((_b12&(b1)!_b13)?0u:(b1)!_b16),_pk16,_w16)
#elif R41_QFT_MODE == 5
_QF_X_OPEN(17,17u,(b1)!g_fp_u17,_pk16,_w16)
#elif R41_QFT_MODE == 8
_QF_C_OPEN(17,17u,1u,(b1)!_b16,_pk16,_w16)
#else
_QF_F_OPEN(17,17u,_pk16,_w16)
#endif
b1 _b17=(b1)_wb17;(void)_b17;_QF_X_OPEN(18,18u,0u,_pk17,_w17)_QF_X_OPEN(19,19u,(b1)!(_u4^_b2),_pk18,_w18)_QF_X_OPEN(20,20u,(b1)!_fm0,_pk19,_w19)
#if R41_QFT_MODE == 0
_QF_F_OPEN(21,21u,_pk20,_w20)
#else
_QF_X_OPEN(21,21u,(b1)(_b12^_ga),_pk20,_w20)
#endif
_QF_X_OPEN(22,22u,(b1)!_fm1,_pk21,_w21)_QF_X_OPEN(23,23u,(b1)(_b12^_id0),_pk22,_w22)_QF_X_OPEN(24,24u,(b1)!_fm2,_pk23,_w23)_QF_X_OPEN(25,25u,(b1)(_b10^_id0^1u),_pk24,_w24)_QF_X_OPEN(26,26u,_c9,_pk25,_w25)_QF_X_OPEN(27,27u,(b1)!g_fp_u27,_pk26,_w26)b1 _b27=(b1)_wb27;_QF_F_OPEN(28,28u,_pk27,_w27)_QF_X_OPEN(29,29u,(b1)(_b10^_id0^_sg^_c9^1u),_pk28,_w28)_QF_X_OPEN(30,30u,_sg,_pk29,_w29){b1 _w31=(b1)(_b27^_b10^_u4^_sg^_c9^1u);pk6_t _pk31={0,0,0,0,0,0};_QF_INC(g_qft_w14_nodes);
#if R41_QFT_MODE == 1
if((_b13||((_b17^_w31)!=(b1)(1u^_fm2^_id0^_u4^_sg)))&&_qf_step1(31u,_pk30,_w31,&_pk31)&&g_w14_cnt<g_w14_cap){
#else
if(_qf_step1(31u,_pk30,_w31,&_pk31)&&g_w14_cnt<g_w14_cap){
#endif
g_w14_cnt++;_QF_INC(g_qft_w14_sols);p1_check_w14_f13(_w30|((u32)_w31<<31u));}(void)_pk31;}_QF_X_CLOSE()_QF_X_CLOSE()_QF_F_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()
#if R41_QFT_MODE == 0
_QF_F_CLOSE()
#else
_QF_X_CLOSE()
#endif
_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()
#if R41_QFT_MODE == 2 || R41_QFT_MODE == 3 || R41_QFT_MODE == 4
_QF_X_CLOSE()
#elif R41_QFT_MODE == 5
_QF_X_CLOSE()
#elif R41_QFT_MODE == 8
_QF_C_CLOSE()
#else
_QF_F_CLOSE()
#endif
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5
_QF_X_CLOSE()
#else
_QF_F_CLOSE()
#endif
_QF_X_CLOSE()_QF_X_CLOSE()
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5 || R41_QFT_MODE == 8
_QF_X_CLOSE()
#else
_QF_F_CLOSE()
#endif
_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_F_CLOSE()_QF_X_CLOSE()_QF_X_CLOSE()_QF_F_CLOSE()_QF_F_CLOSE()_QF_F_CLOSE()_QF_F_CLOSE()}
#undef _QF_C_CLOSE
#undef _QF_C_OPEN
#undef _QF_X_CLOSE
#undef _QF_X_OPEN
#undef _QF_F_CLOSE
#undef _QF_F_OPEN
#undef _QF_INC
#endif
LOCAL_NOINLINE u32 extract_f14_b1_7s(lsbeq_t eq_not,u32 sid,u32 out_cap){(void)sid;g_w14_eq.a1m=eq_not.a1p&eq_not.a1q;g_w14_eq.a1x=eq_not.a1p^eq_not.a1q;g_w14_eq.a2m=eq_not.a2p&eq_not.a2q;g_w14_eq.a2x=eq_not.a2p^eq_not.a2q;g_w14_eq.e1c=eq_not.e1p&eq_not.e1q;g_w14_eq.e1e=~eq_not.e1p;g_w14_eq.e2c=eq_not.e2p&eq_not.e2q;g_w14_eq.e2e=~eq_not.e2p;g_w14_eq.ba1=eq_not.CA1;g_w14_eq.ba2=eq_not.CA2;g_w14_eq.be1=eq_not.CE1;g_w14_eq.be2=eq_not.CE2;g_w14_eq.nr=~eq_not.rhs;g_w14_eq.fx=F14_C0_FX;u32 _uvv_d14=alg_f14_uvv((u32)g_cur_d14_id);g_w14_eq.uvv=_uvv_d14^(g_cur_u4?0x00000010u:0u)^((g_cur_u4^g_cur_b2)?0x00080000u:0u)^(g_cur_sg?0x40000020u:0u)^(g_cur_c9?0x04000000u:0u);g_w14_is_c01=1;g_w14_cnt=0u;g_w14_cap=out_cap;w14_qft_flat();return g_w14_cnt;}
LOCAL_NOINLINE u32 phase1_insert_core(u32 s5_0,u32 s5_1,u32 s5_2,u32 s5_3,u32 s5_4,u32 s5_5,u32 s5_6,u32 s5_7,u32 wl5,u32 wl6,u32 wl7,u32 wl8,u32 wl9,u32 wl10,u32 wl11,u32 wl12,u32 wl13,u32 wl14,u32 wl15,u32 wr5,u32 wr6,u32 wr7,u32 wr8,u32 wr9,u32 wr10,u32 wr11,u32 wr12,u32 wr13,u32 wr14,u32 wr15,u16 d13_id){u32 cv1_0=0u;
if(!verify_phase1_core_r41(s5_0,s5_1,s5_2,s5_3,s5_4,s5_5,s5_6,s5_7,wl5,wl6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,wr5,wr6,wr7,wr8,wr9,wr10,wr11,wr12,wr13,wr14,wr15,d13_id,&cv1_0))return 0u;
u32 a40_f=(cv1_0-SHA256_IV[0])-SHA256_K41[40];
#if R41_USE_BATCHER
if(g_replay_mode){
if(a40_f==g_replay_target_a40){
g_rep_s5[0]=s5_0;g_rep_s5[1]=s5_1;g_rep_s5[2]=s5_2;g_rep_s5[3]=s5_3;
g_rep_s5[4]=s5_4;g_rep_s5[5]=s5_5;g_rep_s5[6]=s5_6;g_rep_s5[7]=s5_7;g_rep_wl[5]=wl5;g_rep_wl[6]=wl6;g_rep_wl[7]=wl7;g_rep_wl[8]=wl8;g_rep_wl[9]=wl9;g_rep_wl[10]=wl10;g_rep_wl[11]=wl11;g_rep_wl[12]=wl12;g_rep_wl[13]=wl13;g_rep_wl[14]=wl14;g_rep_wl[15]=wl15;g_rep_wr7=wr7;g_rep_wr8=wr8;g_rep_wr9=wr9;g_rep_d13_id=d13_id;g_replay_got=1u;return 1u;}return 0u;}
for(u32 m=0u;m<g_ncores&&m<R41_MAX_CORES;m++){if(g_c_A40[m]==a40_f)return 0u;}
if(g_ncores>=R41_MAX_CORES)return 0u;
u32 idx=g_ncores;
g_c_A40[idx]=a40_f;pay_pack_18b(g_c_pay[idx],g_surv_f13.s_ctr0,g_surv_f13.s_ctr1,g_surv_f13.s_ctr2,g_surv_f13.s_age);g_ncores=idx+1u;return 1u;
#else
for(u32 m=0u;m<g_ncores&&m<R41_MAX_CORES;m++){if(g_c_CV1_0[m]==cv1_0)return 0u;}
if(g_ncores>=R41_MAX_CORES)return 0u;
u32 idx=g_ncores;g_c_CV1_0[idx]=cv1_0;g_c_A40[idx]=a40_f;
g_c_S5_0[idx]=s5_0;g_c_S5_1[idx]=s5_1;g_c_S5_2[idx]=s5_2;g_c_S5_3[idx]=s5_3;g_c_S5_4[idx]=s5_4;g_c_S5_5[idx]=s5_5;g_c_S5_6[idx]=s5_6;g_c_S5_7[idx]=s5_7;g_c_WL_5[idx]=wl5;g_c_WL_6[idx]=wl6;g_c_WL_7[idx]=wl7;g_c_WL_8[idx]=wl8;g_c_WL_9[idx]=wl9;g_c_WL_10[idx]=wl10;g_c_WL_11[idx]=wl11;g_c_WL_12[idx]=wl12;g_c_WL_13[idx]=wl13;g_c_WL_14[idx]=wl14;g_c_WL_15[idx]=wl15;g_c_WR_7[idx]=wr7;g_c_WR_8[idx]=wr8;g_c_WR_9[idx]=wr9;g_c_D13_ID[idx]=d13_id;g_ncores=idx+1u;return 1u;
#endif
}LOCAL_NOINLINE u32 phase1_close_f13_survivor(void){f13_surv_t sv=g_surv_f13;u32 _d14_id=(sv.d13_id>>5u)&7u,_d12_id=(sv.d13_id>>8u)&7u;u32 dW14=alg_fam0_d14(_d14_id),dW5=alg_fam0_dw5(_d14_id),dW12=alg_dw12(_d12_id);
#if R41_D10_4X
u32 dW10=B31_DK-ds1_add(sv.w15,RING_DW15);
#else
u32 dW10=RING_DW10;
#endif
u32 EL10=sv.EL10_b-sv.w14,ER10=sv.ER10_b-sv.w14;u32 AL6=EL10-sv.T1_10_L,AR6=ER10-sv.T1_10_R;u32 T1_9_L=sv.T1_9_Lb-MAJ(sv.AL8,sv.AL7,AL6);u32 T1_9_R=sv.T1_9_Rb-MAJ(sv.AR8,sv.AR7,AR6);u32 CE9_L=sv.CE9_Lb-CH(sv.EL12,sv.EL11,EL10);u32 CE9_R=sv.CE9_Rb-CH(sv.ER12,sv.ER11,ER10);u32 EL9=CE9_L-sv.w13,ER9=CE9_R-(sv.w13+cur_dw13_k((u32)sv.d13_id&31u));u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;u32 T1_8_L=sv.AL8-S0(sv.AL7)-MAJ(sv.AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(sv.AR7)-MAJ(sv.AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(sv.EL11)-CH(sv.EL11,EL10,EL9)-SHA256_K41[12];u32 CE8_R=sv.T1_12_R-S1(sv.ER11)-CH(sv.ER11,ER10,ER9)-SHA256_K41[12];u32 rhs12=((sv.AR7-sv.AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-RING_DW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-dW12,CE8_L-T1_8_L,CE8_R-dW12,CE8_L,rhs12};if(!bitwave_lsb_exists_full(eq12))return 0u;u32 n12=extract_lsbeq_fiber(eq12,12u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);u32 dW9=RING_DW16-ds1_add(sv.w14,dW14);u32 y10=0u-dW9;for(u32 i12=0u;i12<n12&&g_win_n_eq11<P1_CAP_EQ11&&g_win_n_s3<P1_CAP_S3;i12++){u32 w12=g_r12_r11_union[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+dW12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)continue;u32 T1_7_L=sv.AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=sv.AR7-S0(AR6)-MAJ(AR6,AR5,AR4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K41[11];u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K41[11];u32 rhs11=((AR6-AL6)-(S0(AR5)-S0(AL5)))-((sv.T1_10_R-sv.T1_10_L)-(S1(ER9)-S1(EL9))-dW10);lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-RING_DW11,CE7_L-T1_7_L,CE7_R-RING_DW11,CE7_L,rhs11};if(!bitwave_lsb_exists_full(eq11))continue;g_win_n_eq11++;u32 n11=extract_lsbeq_fiber(eq11,11u,1u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);for(u32 i11=0u;i11<n11&&g_win_n_r10<P1_CAP_R10&&g_win_n_s3<P1_CAP_S3;i11++){u32 w11=g_r12_r11_union[4096u|i11].v;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+RING_DW11);u32 AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)continue;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3);u32 T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);u32 CE6_L=sv.T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K41[10];u32 CE6_R=sv.T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K41[10];if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))continue;g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW5-dW9;root1_t r10=solve_r10_cheq_f10(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,y10,dW10);if(!r10.ok)continue;u32 w10=r10.w;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K41[9];u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K41[9];if((CE5_R-CE5_L-dW9)!=dW5)continue;g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))-B31_DK;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,0u,P1_S3_ROOT_CAP);for(u32 j9=0u;j9<nw9&&g_win_n_r6<P1_CAP_R6;j9++){u32 w9=g_s3_w9_w8_union[j9].v,w9_R=w9+dW9,dW8=B31_DK-ds0_add(w9,dW9);u32 EL5=CE5_L-w9,ER5=CE5_R-w9_R;if((ER5-EL5)!=dW5)continue;u32 rhs7=(T1_6_R-T1_6_L)-(S1(ER5)-S1(EL5));if((rhs7&0x7Fu&P1_R6_MASK)!=0u)continue;u32 T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2);u32 A1_s5=EL5-T1_5_L;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,EL5)-SHA256_K41[8];u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,ER5)-SHA256_K41[8];if((CE4_R-CE4_L)!=dW8)continue;u32 K8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6))+RING_DW16;u32 nw8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,sv.t4^0x15555u,1u,P1_S3_ROOT_CAP);for(u32 j8=0u;j8<nw8&&g_win_n_r6<P1_CAP_R6;j8++){u32 w8=g_s3_w9_w8_union[8u|j8].v,w8_R=w8+dW8,dW7=0u-RING_DW16-ds0_add(w8,dW8);u32 E4=CE4_L-w8;u32 CE3_L=T1_7_L-S1(EL6)-CH(EL6,EL5,E4)-SHA256_K41[7];u32 CE3_R=T1_7_R-S1(ER6)-CH(ER6,ER5,E4)-SHA256_K41[7];if((CE3_R-CE3_L)!=dW7)continue;if(!count_cheq2_exists(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7))continue;g_win_n_r6++;root1_t r7=solve_cheq2_f7(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7,dW7);if(!r7.ok)continue;u32 w7=r7.w,w7_R=w7+dW7,w5=0x04084610u,w6=0x55555555u;u32 E3=CE3_L-w7,dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;u32 E2=T1_6_L-S1(EL5)-CH(EL5,E4,E3)-SHA256_K41[6]-w6;u32 E1=T1_5_L-S1(E4)-CH(E4,E3,E2)-SHA256_K41[5]-w5;if(phase1_insert_core(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,w7,w8,w9,w10,w11,w12,sv.w13,sv.w14,sv.w15,w5+dW5,w6_R,w7_R,w8_R,w9_R,w10+dW10,w11+RING_DW11,w12+dW12,sv.w13+cur_dw13_k((u32)sv.d13_id&31u),sv.w14+dW14,sv.w15+RING_DW15,sv.d13_id))return 1u;}}}}return 0u;}ALWAYS_INLINE u32 w15_b1_get_ce0r_hi(void){
return((u32)g_w15_b1.ce0r_21)|((u32)g_w15_b1.ce0r_22<<1u)|((u32)g_w15_b1.ce0r_23<<2u)|((u32)g_w15_b1.ce0r_24<<3u)
|((u32)g_w15_b1.ce0r_25<<4u)|((u32)g_w15_b1.ce0r_26<<5u)|((u32)g_w15_b1.ce0r_27<<6u)|((u32)g_w15_b1.ce0r_28<<7u)|((u32)g_w15_b1.ce0r_29<<8u)|((u32)g_w15_b1.ce0r_30<<9u)|((u32)g_w15_b1.ce0r_31<<10u);}ALWAYS_INLINE void w15_b1_set_ce0r_hi(u32 v){g_w15_b1.ce0r_21=_B(v,0);g_w15_b1.ce0r_22=_B(v,1);g_w15_b1.ce0r_23=_B(v,2);g_w15_b1.ce0r_24=_B(v,3);g_w15_b1.ce0r_25=_B(v,4);g_w15_b1.ce0r_26=_B(v,5);g_w15_b1.ce0r_27=_B(v,6);g_w15_b1.ce0r_28=_B(v,7);g_w15_b1.ce0r_29=_B(v,8);g_w15_b1.ce0r_30=_B(v,9);g_w15_b1.ce0r_31=_B(v,10);}ALWAYS_INLINE u32 w15_b1_get_r14_hi(void){return((u32)g_w15_b1.r14_21)|((u32)g_w15_b1.r14_22<<1u)|((u32)g_w15_b1.r14_23<<2u)|((u32)g_w15_b1.r14_24<<3u)|((u32)g_w15_b1.r14_25<<4u)|((u32)g_w15_b1.r14_26<<5u)|((u32)g_w15_b1.r14_27<<6u)|((u32)g_w15_b1.r14_28<<7u)|((u32)g_w15_b1.r14_29<<8u)|((u32)g_w15_b1.r14_30<<9u)|((u32)g_w15_b1.r14_31<<10u);}
ALWAYS_INLINE void w15_b1_set_r14_hi(u32 v){g_w15_b1.r14_21=_B(v,0);g_w15_b1.r14_22=_B(v,1);g_w15_b1.r14_23=_B(v,2);g_w15_b1.r14_24=_B(v,3);g_w15_b1.r14_25=_B(v,4);g_w15_b1.r14_26=_B(v,5);g_w15_b1.r14_27=_B(v,6);g_w15_b1.r14_28=_B(v,7);g_w15_b1.r14_29=_B(v,8);g_w15_b1.r14_30=_B(v,9);g_w15_b1.r14_31=_B(v,10);}ALWAYS_INLINE void w1_push_fast_nosm(pk_set_t*out,u64 ov[1],pk6_t np,b1*h1,b1*h2,u8*oc){
if(!*h1){out->pk[0]=np;out->sm[0].m0=1;*h1=1;*oc=1u;}
else if(!*h2){if(!pk6_eq(out->pk[0],np)){out->pk[1]=np;out->sm[1].m0=1;*h2=1;*oc=2u;}}
else{out->cnt=*oc;ps_push_b1(out,np,SM7_FULL,ov);*oc=out->cnt;}
}
#if R41_FOLD_KM_GE4
ALWAYS_INLINE void w1_p0_km_ge4_np_core(
#else
ALWAYS_INLINE void w1_p0_km_ge4_np_core(
#endif
_ex _ey _ez b1 du=p->ar7^p->al7^p->uc;b1 h1=0,h2=0;u8 oc=0u;_ci pk6_t pk=ps->pk[i];_cj _ck _cl _cf _eA _eB}
if(oc!=6u)out->cnt=oc;
}
#if R41_FOLD_KM_GE4
ALWAYS_INLINE void w1_p0_km_ge4_piv_core(
#else
ALWAYS_INLINE void w1_p0_km_ge4_piv_core(
#endif
const pre15_t*p0,const pk_set_t*ps,pk_set_t*out0,u64 ov0[1],pk_set_t*out1,u64 ov1[1],b1 has_u0,b1 has_u1){b1 a1m=p0->ar8&p0->ar7,a1x=p0->ar8^p0->ar7,a2m=p0->al8&p0->al7,a2x=p0->al8^p0->al7;b1 e1c=p0->er12&p0->er11,e1e=(b1)!p0->er12,e2c=p0->el12&p0->el11,e2e=(b1)!p0->el12;b1 dB=p0->el12|p0->mchL,dnD=p0->er12|p0->mchR;b1 kA=p0->ar8^(p0->dba1&(b1)!a1x),kC=p0->al8^(p0->dba2&(b1)!a2x);b1 kDW=kA^kC^dB^dnD;b1 du=p0->ar7^p0->al7^p0->uc;b1 ba1_1=p0->ba1^p0->dba1,ba2_1=p0->ba2^p0->dba2,be1_1=p0->be1^p0->mchR,be2_1=p0->be2^p0->mchL;b1 a1x1=(b1)!a1x,a2x1=(b1)!a2x;b1 h01=0,h02=0,h11=0,h12=0;u8 oc0=0u,oc1=0u;_ci pk6_t pk=ps->pk[i];b1 r_q=pk.q0^p0->nr,q0_nr=pk.q0&p0->nr;b1 s_a1=pk.ca1^p0->ba1,s_a2=pk.ca2^p0->ba2,s_e1=pk.ce1^p0->be1,s_e2=pk.ce2^p0->be2;_cl _cf b1 p10=p00^(kDW^s_a1^s_a2);
if(has_u0&p00){pk6_t np;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&p0->ba1;np.ca2=pk.ca2&p0->ba2;np.ce1=pk.ce1&p0->be1;np.ce2=pk.ce2&p0->be2;w1_push_fast_nosm(out0,ov0,np,&h01,&h02,&oc0);}
if(has_u1&(p00^du)){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|p0->ba1;np.ca2=pk.ca2|p0->ba2;np.ce1=pk.ce1|p0->be1;np.ce2=pk.ce2|p0->be2;w1_push_fast_nosm(out0,ov0,np,&h01,&h02,&oc0);}
if((has_u0&p10)|(has_u1&(p10^du))){
b1 X0=A0^kA^s_a1,Y0=B0^dB,nZ0=nC0^kC^s_a2,nW0=nD0^dnD;
b1 w1=X0^Y0,x1=w1^nZ0;
if(has_u0&p10){pk6_t np;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,X0,Y0,nZ0,nW0,w1,x1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&ba1_1;np.ca2=pk.ca2&ba2_1;np.ce1=pk.ce1&be1_1;np.ce2=pk.ce2&be2_1;w1_push_fast_nosm(out1,ov1,np,&h11,&h12,&oc1);}
if(has_u1&(p10^du)){b1 X1=X0^a1x1,Y1=Y0^e2e,nZ1=nZ0^a2x1,nW1=nW0^e1e,v1=X1^Y1,z1=v1^nZ1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,X1,Y1,nZ1,nW1,v1,z1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|ba1_1;np.ca2=pk.ca2|ba2_1;np.ce1=pk.ce1|be1_1;np.ce2=pk.ce2|be2_1;w1_push_fast_nosm(out1,ov1,np,&h11,&h12,&oc1);}
}
}
if(oc0!=6u)out0->cnt=oc0;
if(oc1!=6u)out1->cnt=oc1;
}
#if R41_FOLD_KM_GE4
ALWAYS_INLINE void w1_p1_km_ge4_core(
#else
ALWAYS_INLINE void w1_p1_km_ge4_core(
#endif
_ex _ey _ez b1 du=a1x^a2x^e1e^e2e;b1 h1=0,h2=0;u8 oc=0u;_ci pk6_t pk=ps->pk[i];_cj _ck _cl _cf _eA _eB}
if(oc!=6u)out->cnt=oc;
}
#define _W1_DP0(BN,BI,OUT,OV,W,NC) if(OUT[BI].cnt==1u)p1_w15_b##BN##_p0_k1(W,NC,OUT[BI].pk[0],SM7_FULL);else if(OUT[BI].cnt==2u)p1_w15_b##BN##_p0_km2(W,NC,OUT[BI].pk[0],SM7_FULL,OUT[BI].pk[1],SM7_FULL);else if(OUT[BI].cnt==3u)p1_w15_b##BN##_p0_km3(W,NC,OUT[BI].pk[0],SM7_FULL,OUT[BI].pk[1],SM7_FULL,OUT[BI].pk[2],SM7_FULL);else{if(OUT[BI].cnt==6u){_OFB(BN)[0]=OV[BI][0];}else _PSB(BN)=OUT[BI];_C10(BN)=NC;p1_w15_b##BN##_p0_km_ge4(W,OUT[BI].cnt);}
#define _W1_DP1(BN,BI,OUT,OV,W,NC) if(OUT[BI].cnt==1u)p1_w15_b##BN##_p1(W,NC,OUT[BI].pk[0],SM7_FULL);else if(OUT[BI].cnt==2u)p1_w15_b##BN##_p1_km2(W,NC,OUT[BI].pk[0],SM7_FULL,OUT[BI].pk[1],SM7_FULL);else{if(OUT[BI].cnt==6u){_OFB(BN)[0]=OV[BI][0];}else _PSB(BN)=OUT[BI];_C14(BN)=NC;p1_w15_b##BN##_p1_km_ge4(W,OUT[BI].cnt);}
#define _W1_S10(P) b1 a1m=P.ar8&P.ar7,a1x=P.ar8^P.ar7,a2m=P.al8&P.al7,a2x=P.al8^P.al7;b1 e1c=P.er12&P.er11,e1e=(b1)!P.er12,e2c=P.el12&P.el11,e2e=(b1)!P.el12;
#define _W1_KDW(P) b1 dB=P.el12|P.mchL,dnD=P.er12|P.mchR;b1 kA=P.ar8^(P.dba1&(b1)!a1x),kC=P.al8^(P.dba2&(b1)!a2x);b1 kDW=kA^kC^dB^dnD;b1 ba1_1=P.ba1^P.dba1,ba2_1=P.ba2^P.dba2,be1_1=P.be1^P.mchR,be2_1=P.be2^P.mchL;
#define _W1_NXT_U0(Q,P,A,B,C,D,T1,S1,BA1,BA2,BE1,BE2) w1_next_q(pk.q1,q0_nr,A,B,C,D,T1,S1,&nq1,&nq0);Q.q1=nq1;Q.q0=nq0;Q.ca1=pk.ca1&BA1;Q.ca2=pk.ca2&BA2;Q.ce1=pk.ce1&BE1;Q.ce2=pk.ce2&BE2;
#define _W1_NXT_U1(Q,P,A,B,C,D,T1,S1,BA1,BA2,BE1,BE2) w1_next_q(pk.q1,q0_nr,A,B,C,D,T1,S1,&nq1,&nq0);Q.q1=nq1;Q.q0=nq0;Q.ca1=pk.ca1|BA1;Q.ca2=pk.ca2|BA2;Q.ce1=pk.ce1|BE1;Q.ce2=pk.ce2|BE2;
#define _W1_INS2(K,B) if(!o##K##_h1){_O##K(B).pk[0]=np;_O##K(B).sm[0].m0=1;o##K##_h1=1;}else if(!pk6_eq(_O##K(B).pk[0],np)){_O##K(B).pk[1]=np;_O##K(B).sm[1].m0=1;o##K##_h2=1;}
#define _W1_INS3(K,B) if(!o##K##_h1){_O##K(B).pk[0]=np;_O##K(B).sm[0].m0=1;o##K##_h1=1;}else if(!o##K##_h2){if(!pk6_eq(_O##K(B).pk[0],np)){_O##K(B).pk[1]=np;_O##K(B).sm[1].m0=1;o##K##_h2=1;}}else if(!pk6_eq(_O##K(B).pk[0],np)&&!pk6_eq(_O##K(B).pk[1],np)){_O##K(B).pk[2]=np;_O##K(B).sm[2].m0=1;o##K##_h3=1;}
#define _W1_INS4(K,B) if(!o##K##_h1){_O##K(B).pk[0]=np;_O##K(B).sm[0].m0=1;o##K##_h1=1;}else if(!o##K##_h2){if(!pk6_eq(_O##K(B).pk[0],np)){_O##K(B).pk[1]=np;_O##K(B).sm[1].m0=1;o##K##_h2=1;}}else if(!o##K##_h3){if(!pk6_eq(_O##K(B).pk[0],np)&&!pk6_eq(_O##K(B).pk[1],np)){_O##K(B).pk[2]=np;_O##K(B).sm[2].m0=1;o##K##_h3=1;}}else if(!pk6_eq(_O##K(B).pk[0],np)&&!pk6_eq(_O##K(B).pk[1],np)&&!pk6_eq(_O##K(B).pk[2],np)){_O##K(B).pk[3]=np;_O##K(B).sm[3].m0=1;o##K##_h4=1;}
static w15_outer_t g_cur_eo_base;ALWAYS_INLINE void fam0_apply_m(u32 m0,u32 m1,u32 m2){u32 mid=(m2<<2u)|(m1<<1u)|m0;g_cur_d14_id=(u8)mid;w15_b1_set_ce0r_hi((u32)alg_fam0_ce0r_hi(mid));w15_b1_set_r14_hi((u32)alg_fam0_r14_hi((u32)g_cur_k&31u,mid));}
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
typedef struct{b1 k1,k2,km;pk6_t pa,pb;u64 m;}w15_st_t;ALWAYS_INLINE b1 w15_st_live(w15_st_t s){return(b1)(s.k1|s.k2|s.km);}ALWAYS_INLINE w15_st_t w15_st_empty(void){w15_st_t r;r.k1=0;r.k2=0;r.km=0;r.pa.q1=0;r.pa.q0=0;r.pa.ca1=0;r.pa.ca2=0;r.pa.ce1=0;r.pa.ce2=0;r.pb=r.pa;r.m=0ULL;return r;}ALWAYS_INLINE w15_st_t w15_st_one(pk6_t q){w15_st_t r;r.k1=1;r.k2=0;r.km=0;r.pa=q;r.pb.q1=0;r.pb.q0=0;r.pb.ca1=0;r.pb.ca2=0;r.pb.ce1=0;r.pb.ce2=0;r.m=0ULL;return r;}ALWAYS_INLINE w15_st_t w15_st_two(pk6_t a,pk6_t b){w15_st_t r;r.k1=0;r.k2=1;r.km=0;r.pa=a;r.pb=b;r.m=0ULL;return r;}ALWAYS_INLINE u64 w15_st_to_u64(w15_st_t s){
if(s.km)return s.m;
if(s.k1)return bit_mask_u64_const(pk6_to_u8(s.pa));
if(s.k2)return bit_mask_u64_const(pk6_to_u8(s.pa))|bit_mask_u64_const(pk6_to_u8(s.pb));
return 0ULL;
}ALWAYS_INLINE w15_st_t w15_st_from_u64(u64 z){
if(!z)return w15_st_empty();
u64 zr=z&(z-1ULL);
if(!zr)return w15_st_one(u8_to_pk6((u8)ctz64_const(z)));
if((zr&(zr-1ULL))==0ULL)
return w15_st_two(u8_to_pk6((u8)ctz64_const(z)),u8_to_pk6((u8)ctz64_const(zr)));
w15_st_t r=w15_st_empty();r.km=1;r.m=z;return r;}ALWAYS_INLINE u64 w15_step_pk6_u64(const pre15_t*p,u64 cv,b1 u1){
if(!cv)return 0ULL;
u32 br_m=p->nr?0u:0xFFFFu;
b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7;b1 a2m=p->al8&p->al7,a2x=p->al8^p->al7;b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12;b1 e2c=p->el12&p->el11,e2e=(b1)!p->el12;u32 a1xv=a1x?0xFFFFu:0u,A0=a1m?0xFFFFu:(a1xv&(p->ba1?0x00FFu:0xFF00u));u32 e2ev=e2e?0xFFFFu:0u,B0=e2c?0xFFFFu:(e2ev&(p->be2?0x5555u:0xAAAAu));u32 a2xv=a2x?0xFFFFu:0u,C0=(~(a2m?0xFFFFu:(a2xv&(p->ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1ev=e1e?0xFFFFu:0u,D0=(~(e1c?0xFFFFu:(e1ev&(p->be1?0x3333u:0xCCCCu))))&0xFFFFu;u32 El=(u32)(cv&0xFFFFULL)|(u32)((cv>>16u)&0xFFFF0000ULL);u32 Ol=(u32)((cv>>16u)&0xFFFFULL)|(u32)((cv>>32u)&0xFFFF0000ULL);
if(!u1)return bw_lsb_step_u(El,Ol,A0,B0,C0,D0,br_m,p->ba1,p->ba2,p->be1,p->be2,0u);
return bw_lsb_step_u(El,Ol,A0^a1xv,B0^e2ev,C0^a2xv,D0^e1ev,br_m,p->ba1,p->ba2,p->be1,p->be2,1u);
}ALWAYS_INLINE void w15_step_1_pk6(const pre15_t*p,pk6_t pk,b1 has_u0,b1 has_u1,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7;b1 a2m=p->al8&p->al7,a2x=p->al8^p->al7;b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12;b1 e2c=p->el12&p->el11,e2e=(b1)!p->el12;b1 du=a1x^a2x^e1e^e2e;_cj _ck b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2);b1 nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));_cf*ok0=(b1)(has_u0&p00);*ok1=(b1)(has_u1&(p00^du));
if(*ok0){
pk6_t q;b1 nq1,nq0;
w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1&p->ba1;q.ca2=pk.ca2&p->ba2;q.ce1=pk.ce1&p->be1;q.ce2=pk.ce2&p->be2;*np0=q;}else{np0->q1=0;np0->q0=0;np0->ca1=0;np0->ca2=0;np0->ce1=0;np0->ce2=0;}
if(*ok1){
b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1;
pk6_t q;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1|p->ba1;q.ca2=pk.ca2|p->ba2;q.ce1=pk.ce1|p->be1;q.ce2=pk.ce2|p->be2;*np1=q;}else{np1->q1=0;np1->q0=0;np1->ca1=0;np1->ca2=0;np1->ce1=0;np1->ce2=0;}}ALWAYS_INLINE w15_st_t w15_pair_to_st(b1 oa,pk6_t qa,b1 ob,pk6_t qb){
if(!oa)return ob?w15_st_one(qb):w15_st_empty();
if(!ob||pk6_eq(qa,qb))return w15_st_one(qa);
return w15_st_two(qa,qb);
}
#define _WF_PRE_CAR(TAG, B, USE_O, W_VAL, C_IN, PRE_OUT, NC_OUT) do { \
b1 _wbn=_B((W_VAL),B);\
if((C_IN).c10|(C_IN).c11|(C_IN).c12|(C_IN).c13){\
PRE_OUT=bool_pre15_make_p1(_W15_PICK_P(USE_O,B),(C_IN),_wbn);\
NC_OUT=bool_car15_p1(&(PRE_OUT),(C_IN),_wbn);\
}else{\
c10_t _wf_c10=c14_to_c10(C_IN);\
PRE_OUT=bool_pre15_make_rt(_W15_PICK_A(USE_O,B),_wf_c10,_wbn);\
NC_OUT=c10_to_c14(bool_car15_p0_rt(&(PRE_OUT),_wf_c10,_wbn));\
}\
}while(0)
#define _WF_PRE_ONLY(TAG, B, USE_O, W_VAL, C_IN, PRE_OUT) do { \
b1 _wbn=_B((W_VAL),B);\
if((C_IN).c10|(C_IN).c11|(C_IN).c12|(C_IN).c13)\
PRE_OUT=bool_pre15_make_p1(_W15_PICK_P(USE_O,B),(C_IN),_wbn);\
else PRE_OUT=bool_pre15_make_rt(_W15_PICK_A(USE_O,B),c14_to_c10(C_IN),_wbn);\
}while(0)
#define _W15_PICK_P_0(B) _W15P(B)
#define _W15_PICK_P_1(B) _W15OP(B)
#define _W15_PICK_A_0(B) _W15A(B)
#define _W15_PICK_A_1(B) _W15OA(B)
#define _W15_PICK_P(U, B) _W15_PICK_P_##U(B)
#define _W15_PICK_A(U, B) _W15_PICK_A_##U(B)
ALWAYS_INLINE void w15_advance_state(const pre15_t*p,w15_st_t si,b1 has_u0,b1 has_u1,w15_st_t*s0,w15_st_t*s1){
if(si.k1){
b1 o0,o1;pk6_t q0,q1;
w15_step_1_pk6(p,si.pa,has_u0,has_u1,&o0,&q0,&o1,&q1);*s0=o0?w15_st_one(q0):w15_st_empty();*s1=o1?w15_st_one(q1):w15_st_empty();}else if(si.k2){b1 o0a,o1a,o0b,o1b;pk6_t q0a,q1a,q0b,q1b;w15_step_1_pk6(p,si.pa,has_u0,has_u1,&o0a,&q0a,&o1a,&q1a);w15_step_1_pk6(p,si.pb,has_u0,has_u1,&o0b,&q0b,&o1b,&q1b);*s0=w15_pair_to_st(o0a,q0a,o0b,q0b);*s1=w15_pair_to_st(o1a,q1a,o1b,q1b);}else{*s0=has_u0?w15_st_from_u64(w15_step_pk6_u64(p,si.m,0)):w15_st_empty();*s1=has_u1?w15_st_from_u64(w15_step_pk6_u64(p,si.m,1)):w15_st_empty();}}ALWAYS_INLINE w15_st_t w15_merge_state(w15_st_t s0,w15_st_t s1){
if(!w15_st_live(s0))return s1;
if(!w15_st_live(s1))return s0;
if(s0.k1&s1.k1)return pk6_eq(s0.pa,s1.pa)?s0:w15_st_two(s0.pa,s1.pa);
if(s0.k1&s1.k2){
if(pk6_eq(s0.pa,s1.pa)|pk6_eq(s0.pa,s1.pb))return s1;
}else if(s0.k2&s1.k1){
if(pk6_eq(s1.pa,s0.pa)|pk6_eq(s1.pa,s0.pb))return s0;
}else if(s0.k2&s1.k2){
if((pk6_eq(s0.pa,s1.pa)&pk6_eq(s0.pb,s1.pb))|(pk6_eq(s0.pa,s1.pb)&pk6_eq(s0.pb,s1.pa)))return s0;
}
w15_st_t r=w15_st_empty();r.km=1;r.m=w15_st_to_u64(s0)|w15_st_to_u64(s1);return r;}LOCAL_NOINLINE void fam0_hoist_eo_base(void);LOCAL_NOINLINE void p1_w15_flat(void){g_cur_b2=0;g_cur_u4=0;g_cur_u5=0;g_cur_id0=0;g_cur_c9=0;g_cur_sg=0;g_cur_m0=0;g_cur_m1=0;g_cur_m2=0;g_cur_k=0;g_cur_d14_id=0;g_fp_u10=0;g_fp_u12=0;g_fp_u13=0;g_fp_u16=0;g_fp_u17=0;g_fp_u21=0;g_fp_u27=0;g_ce0r_hi_base=w15_b1_get_ce0r_hi();fam0_hoist_eo_base();const u32 _w_base=R41_F15_W0;const u32 _vec0=0x00200015u;b1 ab0=(b1)(g_w15_o.EL11_base&1u),ab1=(b1)(g_w15_o.ER11_base&1u);b1 t11l=(b1)(g_w15_o.T1_11_L&1u),t11r=(b1)(g_w15_o.T1_11_R&1u);b1 cchL=(b1)(g_w15_o.c_ch13L&1u),mchL=(b1)(g_w15_o.m_ch13L&1u);b1 cchR=(b1)(g_w15_o.c_ch13R&1u),mchR=(b1)(g_w15_o.m_ch13R&1u);b1 ce0l=(b1)(g_w15_o.c_el10&1u),ce0r=(b1)(g_w15_o.c_er10&1u);b1 cmL=(b1)(g_w15_o.c_m98L&1u),xmL=(b1)(g_w15_o.x_m98L&1u);
b1 cmR=(b1)(g_w15_o.c_m98R&1u),xmR=(b1)(g_w15_o.x_m98R&1u);b1 ct0l=(b1)(g_w15_o.c_t10L&1u),ct0r=(b1)(g_w15_o.c_t10R&1u);b1 ar8=(b1)(g_w15_o.AR8&1u),al8=(b1)(g_w15_o.AL8&1u);b1 er12=(b1)(g_w15_o.ER12&1u),el12=(b1)(g_w15_o.EL12&1u);b1 nr=(b1)!(g_w15_o.rhs14&1u);
for(u32 _wi0=0u;_wi0<2u&&!g_p1_full;_wi0++){
b1 _wb0=(b1)_wi0;
u32 _w0=_wb0?(_w_base^_vec0):_w_base;b1 el11=ab0^_wb0,nb0=((b1)!ab0)&_wb0;b1 er11=ab1^_wb0,nb1=((b1)!ab1)&_wb0;b1 al7=el11^t11l,nb2=((b1)!el11)&t11l;b1 ar7=er11^t11r,nb3=((b1)!er11)&t11r;b1 chL=cchL^(mchL&el11),chR=cchR^(mchR&er11);b1 e10L=ce0l^chL,nb4=((b1)!ce0l)&chL;b1 e10R=ce0r^chR,nb5=((b1)!ce0r)&chR;b1 mL=cmL^(xmL&al7),mR=cmR^(xmR&ar7);b1 t10L=ct0l^mL,nb6=((b1)!ct0l)&mL;b1 t10R=ct0r^mR,nb7=((b1)!ct0r)&mR;b1 da1=e10R^t10R,nb8=((b1)!e10R)&t10R;b1 da2=e10L^t10L,nb9=((b1)!e10L)&t10L;b1 ba1=(b1)!da1,ba2=(b1)!da2,be1=(b1)!e10R,be2=(b1)!e10L;c14_t _c0={nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,da1,da2,e10R,e10L};pre15_t _p0s;_p0s.ba1=ba1;_p0s.ba2=ba2;_p0s.be1=be1;_p0s.be2=be2;_p0s.ar8=ar8;_p0s.ar7=ar7;_p0s.al8=al8;_p0s.al7=al7;_p0s.er12=er12;_p0s.er11=er11;_p0s.el12=el12;_p0s.el11=el11;_p0s.nr=nr;pk6_t _pi0;_pi0.q1=1;_pi0.q0=0;_pi0.ca1=0;_pi0.ca2=0;_pi0.ce1=0;_pi0.ce2=0;
w15_st_t _s0_0,_s0_1,_s0;w15_advance_state(&_p0s,w15_st_one(_pi0),1,1,&_s0_0,&_s0_1);_s0=w15_merge_state(_s0_0,_s0_1);
if(w15_st_live(_s0)){
for(u32 _wi1=0u;_wi1<2u&&!g_p1_full;_wi1++){
u32 _w1=_wi1?(_w0^0x00000002u):_w0;
pre15_t _p1;c14_t _c1;_WF_PRE_CAR(1,1,1,_w1,_c0,_p1,_c1);w15_st_t _s1_0,_s1_1,_s1;w15_advance_state(&_p1,_s0,1,1,&_s1_0,&_s1_1);_s1=w15_merge_state(_s1_0,_s1_1);
if(w15_st_live(_s1)){
{u32 _or2=g_w15_o.rhs14;
for(u32 _vr2=0u;_vr2<2u&&!g_p1_full;_vr2++){
g_cur_b2=(b1)_vr2;set_r14_o_2_5(alg_r14_k(_vr2<<4u));
{u32 _w2=_w1;pre15_t _p2;c14_t _c2;_WF_PRE_CAR(2,2,1,_w2,_c1,_p2,_c2);w15_st_t _s2_0,_s2_1,_s2;w15_advance_state(&_p2,_s1,1,1,&_s2_0,&_s2_1);_s2=w15_merge_state(_s2_0,_s2_1);
if(w15_st_live(_s2)){
for(u32 _wi3=0u;_wi3<2u&&!g_p1_full;_wi3++){
u32 _w3=_wi3?(_w2^0x00000008u):_w2;
pre15_t _p3;c14_t _c3;_WF_PRE_CAR(3,3,1,_w3,_c2,_p3,_c3);w15_st_t _s3_0,_s3_1,_s3;w15_advance_state(&_p3,_s2,1,1,&_s3_0,&_s3_1);_s3=w15_merge_state(_s3_0,_s3_1);
if(w15_st_live(_s3)){
for(u32 _vr4=0u;_vr4<2u&&!g_p1_full;_vr4++){
g_cur_u4=(b1)_vr4;
{u32 _w4=_w3;pre15_t _p4;c14_t _c4;_WF_PRE_CAR(4,4,1,_w4,_c3,_p4,_c4);b1 _ub4=g_cur_u4;w15_st_t _s4_0,_s4_1,_s4;w15_advance_state(&_p4,_s3,(b1)!_ub4,_ub4,&_s4_0,&_s4_1);_s4=_ub4?_s4_1:_s4_0;
if(w15_st_live(_s4)){
for(u32 _vr5=0u;_vr5<2u&&!g_p1_full;_vr5++){
g_cur_u5=(b1)_vr5;
for(u32 _wi5=0u;_wi5<2u&&!g_p1_full;_wi5++){
u32 _w5=_wi5?(_w4^0x00000020u):_w4;
pre15_t _p5;c14_t _c5;_WF_PRE_CAR(5,5,1,_w5,_c4,_p5,_c5);b1 _ub5=g_cur_u5;w15_st_t _s5_0,_s5_1,_s5;w15_advance_state(&_p5,_s4,(b1)!_ub5,_ub5,&_s5_0,&_s5_1);_s5=_ub5?_s5_1:_s5_0;
if(w15_st_live(_s5)){
{u32 _bk6=((u32)g_cur_b2<<4u);
for(u32 _vr6=0u;_vr6<2u&&!g_p1_full;_vr6++){
g_cur_id0=(b1)_vr6;set_r14_bits_6_31(alg_r14_k(_bk6|_vr6));
for(u32 _wi6=0u;_wi6<2u&&!g_p1_full;_wi6++){
u32 _w6=_wi6?(_w5^0x00811040u):_w5;
pre15_t _p6;c14_t _c6;_WF_PRE_CAR(6,6,0,_w6,_c5,_p6,_c6);w15_st_t _s6_0,_s6_1,_s6;w15_advance_state(&_p6,_s5,1,1,&_s6_0,&_s6_1);_s6=w15_merge_state(_s6_0,_s6_1);
if(w15_st_live(_s6)){
for(u32 _wi7=0u;_wi7<2u&&!g_p1_full;_wi7++){
u32 _w7=_wi7?(_w6^0x00000080u):_w6;
pre15_t _p7;c14_t _c7;_WF_PRE_CAR(7,7,0,_w7,_c6,_p7,_c7);w15_st_t _s7_0,_s7_1;w15_advance_state(&_p7,_s6,0,1,&_s7_0,&_s7_1);
w15_st_t _s7=_s7_1;if(w15_st_live(_s7)){
for(u32 _wi8=0u;_wi8<2u&&!g_p1_full;_wi8++){
u32 _w8=_wi8?(_w7^0x20100100u):_w7;
pre15_t _p8;c14_t _c8;_WF_PRE_CAR(8,8,0,_w8,_c7,_p8,_c8);w15_st_t _s8_0,_s8_1;w15_advance_state(&_p8,_s7,1,0,&_s8_0,&_s8_1);
w15_st_t _s8=_s8_0;if(w15_st_live(_s8)){
{u32 _bk9=((u32)g_cur_b2<<4u)|(u32)g_cur_id0;
for(u32 _vr9=0u;_vr9<2u&&!g_p1_full;_vr9++){
g_cur_c9=(b1)_vr9;set_r14_bits_9_31(alg_r14_k(_bk9|(_vr9<<3u)));
for(u32 _wi9=0u;_wi9<2u&&!g_p1_full;_wi9++){
u32 _w9=_wi9?(_w8^0x00000200u):_w8;
pre15_t _p9;c14_t _c9;_WF_PRE_CAR(9,9,0,_w9,_c8,_p9,_c9);w15_st_t _s9_0,_s9_1;w15_advance_state(&_p9,_s8,0,1,&_s9_0,&_s9_1);
w15_st_t _s9=_s9_1;if(w15_st_live(_s9)){
for(u32 _wi10=0u;_wi10<2u&&!g_p1_full;_wi10++){
u32 _w10=_wi10?(_w9^0x80084400u):_w9;
pre15_t _p10;c14_t _c10;_WF_PRE_CAR(10,10,0,_w10,_c9,_p10,_c10);w15_st_t _s10_0,_s10_1;w15_advance_state(&_p10,_s9,1,1,&_s10_0,&_s10_1);
for(u32 _ui10=0u;_ui10<2u&&!g_p1_full;_ui10++){
w15_st_t _s10=_ui10?_s10_1:_s10_0;if(!w15_st_live(_s10))continue;
g_fp_u10=(b1)_ui10;
for(u32 _wi11=0u;_wi11<2u&&!g_p1_full;_wi11++){
u32 _w11=_wi11?(_w10^0x00000800u):_w10;
pre15_t _p11;c14_t _c11;_WF_PRE_CAR(11,11,0,_w11,_c10,_p11,_c11);w15_st_t _s11_0,_s11_1;w15_advance_state(&_p11,_s10,1,0,&_s11_0,&_s11_1);
w15_st_t _s11=_s11_0;if(w15_st_live(_s11)){
for(u32 _d12=0u;_d12<(R41_D10_8X?2u:1u)&&!g_p1_full;_d12++){
u32 _wi12_base=_d12?(_w11^g_pre_w15_v12):_w11;
{u32 _w12=_wi12_base;pre15_t _p12;c14_t _c12;_WF_PRE_CAR(12,12,0,_w12,_c11,_p12,_c12);w15_st_t _s12_0,_s12_1;w15_advance_state(&_p12,_s11,1,1,&_s12_0,&_s12_1);
for(u32 _ui12=0u;_ui12<2u&&!g_p1_full;_ui12++){
w15_st_t _s12=_ui12?_s12_1:_s12_0;if(!w15_st_live(_s12))continue;
g_fp_u12=(b1)_ui12;
{u32 _bk13=((u32)g_cur_b2<<4u)|((u32)g_cur_c9<<3u)|((u32)g_cur_u4<<1u)|(u32)g_cur_id0;b1 _u5_13=g_cur_u5;
for(u32 _vr13=0u;_vr13<2u&&!g_p1_full;_vr13++){
g_cur_sg=(b1)_vr13;g_cur_m1=_vr13?_u5_13:(b1)!_u5_13;
g_cur_k=(u8)(_bk13|(_vr13<<2u));set_r14_bits_13_31(alg_r14_k((u32)g_cur_k));
for(u32 _wi13=0u;_wi13<2u&&!g_p1_full;_wi13++){
u32 _w13=_wi13?(_w12^0x10002000u):_w12;
pre15_t _p13;c14_t _c13;_WF_PRE_CAR(13,13,0,_w13,_c12,_p13,_c13);
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5
w15_st_t _s13_0,_s13_1;_eC
for(u32 _ui13=0u;_ui13<2u&&!g_p1_full;_ui13++){
w15_st_t _s13=_ui13?_s13_1:_s13_0;if(!w15_st_live(_s13))continue;
g_fp_u13=(b1)_ui13;
#else
w15_st_t _s13_0,_s13_1,_s13;_eC _s13=w15_merge_state(_s13_0,_s13_1);
if(w15_st_live(_s13)){
#endif
{u32 _w14=_w13;pre15_t _p14;c14_t _c14;_WF_PRE_CAR(14,14,0,_w14,_c13,_p14,_c14);w15_st_t _s14_0,_s14_1;w15_advance_state(&_p14,_s13,1,0,&_s14_0,&_s14_1);
w15_st_t _s14=_s14_0;if(w15_st_live(_s14)){
for(u32 _wi15=0u;_wi15<2u&&!g_p1_full;_wi15++){
u32 _w15=_wi15?(_w14^0x00008000u):_w14;
pre15_t _p15;c14_t _c15;_WF_PRE_CAR(15,15,0,_w15,_c14,_p15,_c15);w15_st_t _s15_0,_s15_1;w15_advance_state(&_p15,_s14,0,1,&_s15_0,&_s15_1);
w15_st_t _s15=_s15_1;if(w15_st_live(_s15)){
{u32 _w16=_w15;
pre15_t _p16;c14_t _c16;_WF_PRE_CAR(16,16,0,_w16,_c15,_p16,_c16);
#if R41_QFT_MODE == 3 || R41_QFT_MODE == 5
w15_st_t _s16_0,_s16_1;_eD
for(u32 _ui16=0u;_ui16<2u&&!g_p1_full;_ui16++){
w15_st_t _s16=_ui16?_s16_1:_s16_0;if(!w15_st_live(_s16))continue;
g_fp_u16=(b1)_ui16;
#else
w15_st_t _s16_0,_s16_1,_s16;_eD _s16=w15_merge_state(_s16_0,_s16_1);
if(w15_st_live(_s16)){
#endif
{u32 _w17=_w16;pre15_t _p17;c14_t _c17;_WF_PRE_CAR(17,17,0,_w17,_c16,_p17,_c17);
#if R41_QFT_MODE == 3
b1 _u17=(b1)(((!g_fp_u12)&g_fp_u13)?1u:(b1)!g_fp_u16);g_fp_u17=_u17;w15_st_t _s17_0,_s17_1,_s17;w15_advance_state(&_p17,_s16,(b1)!_u17,_u17,&_s17_0,&_s17_1);_s17=_u17?_s17_1:_s17_0;
if(w15_st_live(_s17)){
#elif R41_QFT_MODE == 5
b1 _u17_r=(b1)((!g_fp_u12)?1u:(b1)!g_fp_u16);b1 _hu0_17=g_fp_u13?(b1)!_u17_r:(b1)1u;b1 _hu1_17=g_fp_u13?_u17_r:(b1)1u;w15_st_t _s17_0,_s17_1;w15_advance_state(&_p17,_s16,_hu0_17,_hu1_17,&_s17_0,&_s17_1);
for(u32 _ui17=0u;_ui17<2u&&!g_p1_full;_ui17++){
w15_st_t _s17=_ui17?_s17_1:_s17_0;if(!w15_st_live(_s17))continue;
g_fp_u17=(b1)_ui17;
#else
w15_st_t _s17_0,_s17_1,_s17;w15_advance_state(&_p17,_s16,1,1,&_s17_0,&_s17_1);_s17=w15_merge_state(_s17_0,_s17_1);
if(w15_st_live(_s17)){
#endif
for(u32 _wi18=0u;_wi18<2u&&!g_p1_full;_wi18++){
u32 _w18=_wi18?(_w17^0x00040000u):_w17;
pre15_t _p18;c14_t _c18;_WF_PRE_CAR(18,18,0,_w18,_c17,_p18,_c18);w15_st_t _s18_0,_s18_1;w15_advance_state(&_p18,_s17,0,1,&_s18_0,&_s18_1);
w15_st_t _s18=_s18_1;if(w15_st_live(_s18)){
{u32 _w19=_w18;
pre15_t _p19;c14_t _c19;_WF_PRE_CAR(19,19,0,_w19,_c18,_p19,_c19);b1 _ub19=(b1)(g_cur_u4^g_cur_b2);w15_st_t _s19_0,_s19_1,_s19;w15_advance_state(&_p19,_s18,(b1)!_ub19,_ub19,&_s19_0,&_s19_1);_s19=_ub19?_s19_1:_s19_0;
if(w15_st_live(_s19)){
{u32 _m1_20=(u32)g_cur_m1;
for(u32 _vr20=0u;_vr20<2u&&!g_p1_full;_vr20++){
g_cur_m0=(b1)_vr20;fam0_apply_m(_vr20,_m1_20,0u);
u32 _wi20_base=_vr20?(_w19^0x04800000u):_w19;
for(u32 _wi20=0u;_wi20<2u&&!g_p1_full;_wi20++){
u32 _w20=_wi20?(_wi20_base^0x00100000u):_wi20_base;
pre15_t _p20;c14_t _c20;_WF_PRE_CAR(20,20,0,_w20,_c19,_p20,_c20);b1 _ub20=g_cur_m0;w15_st_t _s20_0,_s20_1,_s20;w15_advance_state(&_p20,_s19,(b1)!_ub20,_ub20,&_s20_0,&_s20_1);_s20=_ub20?_s20_1:_s20_0;
if(w15_st_live(_s20)){
{u32 _w21=_w20;
pre15_t _p21;c14_t _c21;_WF_PRE_CAR(21,21,0,_w21,_c20,_p21,_c21);
#if R41_QFT_MODE >= 1
w15_st_t _s21_0,_s21_1;_eE
for(u32 _ui21=0u;_ui21<2u&&!g_p1_full;_ui21++){
w15_st_t _s21=_ui21?_s21_1:_s21_0;if(!w15_st_live(_s21))continue;
g_fp_u21=(b1)_ui21;
#else
w15_st_t _s21_0,_s21_1,_s21;_eE _s21=w15_merge_state(_s21_0,_s21_1);
if(w15_st_live(_s21)){
#endif
{u32 _wi22_base=g_cur_m1?(_w21^0x20000000u):_w21;
for(u32 _wi22=0u;_wi22<2u&&!g_p1_full;_wi22++){
u32 _w22=_wi22?(_wi22_base^0x00400000u):_wi22_base;
pre15_t _p22;c14_t _c22;_WF_PRE_CAR(22,22,0,_w22,_c21,_p22,_c22);b1 _ub22=g_cur_m1;w15_st_t _s22_0,_s22_1,_s22;w15_advance_state(&_p22,_s21,(b1)!_ub22,_ub22,&_s22_0,&_s22_1);_s22=_ub22?_s22_1:_s22_0;
if(w15_st_live(_s22)){
{u32 _w23=_w22;
pre15_t _p23;c14_t _c23;_WF_PRE_CAR(23,23,0,_w23,_c22,_p23,_c23);b1 _ub23=(b1)(g_fp_u12^g_cur_id0);w15_st_t _s23_0,_s23_1,_s23;w15_advance_state(&_p23,_s22,(b1)!_ub23,_ub23,&_s23_0,&_s23_1);_s23=_ub23?_s23_1:_s23_0;
if(w15_st_live(_s23)){
{u32 _m0_24=(u32)g_cur_m0,_m1_24=(u32)g_cur_m1;
#if R41_QFT_MODE >= 1
b1 _m2_u=(b1)(g_fp_u12^g_fp_u21^g_cur_id0^g_cur_m1);g_cur_m2=_m2_u;fam0_apply_m(_m0_24,_m1_24,(u32)_m2_u);u32 _wi24_base=_m2_u?(_w23^0x80000000u):_w23;{
#else
for(u32 _vr24=0u;_vr24<2u&&!g_p1_full;_vr24++){
g_cur_m2=(b1)_vr24;fam0_apply_m(_m0_24,_m1_24,_vr24);
u32 _wi24_base=_vr24?(_w23^0x80000000u):_w23;
#endif
for(u32 _wi24=0u;_wi24<2u&&!g_p1_full;_wi24++){
u32 _w24=_wi24?(_wi24_base^0x05000000u):_wi24_base;
pre15_t _p24;c14_t _c24;_WF_PRE_CAR(24,24,0,_w24,_c23,_p24,_c24);b1 _ub24=g_cur_m2;w15_st_t _s24_0,_s24_1,_s24;w15_advance_state(&_p24,_s23,(b1)!_ub24,_ub24,&_s24_0,&_s24_1);_s24=_ub24?_s24_1:_s24_0;
if(w15_st_live(_s24)){
{u32 _w25=_w24;
pre15_t _p25;c14_t _c25;_WF_PRE_CAR(25,25,0,_w25,_c24,_p25,_c25);b1 _ub25=(b1)!(g_fp_u10^g_cur_id0);w15_st_t _s25_0,_s25_1,_s25;w15_advance_state(&_p25,_s24,(b1)!_ub25,_ub25,&_s25_0,&_s25_1);_s25=_ub25?_s25_1:_s25_0;
if(w15_st_live(_s25)){
{u32 _w26=_w25;
pre15_t _p26;c14_t _c26;_WF_PRE_CAR(26,26,0,_w26,_c25,_p26,_c26);b1 _ub26=(b1)!g_cur_c9;w15_st_t _s26_0,_s26_1,_s26;w15_advance_state(&_p26,_s25,(b1)!_ub26,_ub26,&_s26_0,&_s26_1);_s26=_ub26?_s26_1:_s26_0;
if(w15_st_live(_s26)){
{u32 _w27=_w26;
pre15_t _p27;c14_t _c27;_WF_PRE_CAR(27,27,0,_w27,_c26,_p27,_c27);
#if R41_QFT_MODE == 3
_eF b1 _hu0_27=g_fp_u13?(b1)!_u27_r:(b1)1u;b1 _hu1_27=g_fp_u13?_u27_r:(b1)1u;
#elif R41_QFT_MODE == 5
_eF b1 _hu0_27=g_fp_u13?(b1)!_u27_r:((g_fp_u17==g_fp_u16)?_u27_r:(b1)1u);b1 _hu1_27=g_fp_u13?_u27_r:((g_fp_u17==g_fp_u16)?(b1)!_u27_r:(b1)1u);
#else
b1 _hu0_27=1,_hu1_27=1;
#endif
w15_st_t _s27_0,_s27_1;w15_advance_state(&_p27,_s26,_hu0_27,_hu1_27,&_s27_0,&_s27_1);
for(u32 _ui27=0u;_ui27<2u&&!g_p1_full;_ui27++){
w15_st_t _s27=_ui27?_s27_1:_s27_0;if(!w15_st_live(_s27))continue;
g_fp_u27=(b1)_ui27;
{u32 _w28=_w27;pre15_t _p28;c14_t _c28;_WF_PRE_CAR(28,28,0,_w28,_c27,_p28,_c28);w15_st_t _s28_0,_s28_1,_s28;w15_advance_state(&_p28,_s27,1,1,&_s28_0,&_s28_1);_s28=w15_merge_state(_s28_0,_s28_1);
if(w15_st_live(_s28)){
{u32 _w29=_w28;
pre15_t _p29;c14_t _c29;_WF_PRE_CAR(29,29,0,_w29,_c28,_p29,_c29);b1 _ub29=(b1)!(g_fp_u10^g_cur_id0^g_cur_sg^g_cur_c9);w15_st_t _s29_0,_s29_1,_s29;w15_advance_state(&_p29,_s28,(b1)!_ub29,_ub29,&_s29_0,&_s29_1);_s29=_ub29?_s29_1:_s29_0;
if(w15_st_live(_s29)){
for(u32 _wi30=0u;_wi30<2u&&!g_p1_full;_wi30++){
u32 _w30=_wi30?(_w29^0x40000000u):_w29;
pre15_t _p30;c14_t _c30;_WF_PRE_CAR(30,30,0,_w30,_c29,_p30,_c30);b1 _ub30=(b1)!g_cur_sg;w15_st_t _s30_0,_s30_1,_s30;w15_advance_state(&_p30,_s29,(b1)!_ub30,_ub30,&_s30_0,&_s30_1);_s30=_ub30?_s30_1:_s30_0;
if(w15_st_live(_s30)){
{u32 _w31=_w30;
pre15_t _p31;_WF_PRE_ONLY(31,31,0,_w31,_c30,_p31);b1 _u31=(b1)(g_fp_u27^g_fp_u10^g_cur_u4^g_cur_sg^g_cur_c9);w15_st_t _s31_0,_s31_1;w15_advance_state(&_p31,_s30,(b1)!_u31,_u31,&_s31_0,&_s31_1);
if(w15_st_live(_s31_0)|w15_st_live(_s31_1))p1_emit_eq14_leaf(_w31,SM7_FULL);
}
}}}}}}}g_fp_u27=0;}}}}}}}}g_cur_m2=0;fam0_apply_m(_m0_24,_m1_24,0u);}}}}}}}g_fp_u21=0;}}}}g_cur_m0=0;fam0_apply_m(0u,_m1_20,0u);}}}}}}g_fp_u17=0;}}g_fp_u16=0;}}}}}}g_fp_u13=0;}}g_cur_sg=0;g_cur_m1=(b1)!_u5_13;g_cur_k=(u8)_bk13;set_r14_bits_13_31(alg_r14_k(_bk13));}}g_fp_u12=0;}}}}}g_fp_u10=0;}}}}g_cur_c9=0;set_r14_bits_9_31(alg_r14_k(_bk9));}}}}}}}}g_cur_id0=0;set_r14_bits_6_31(alg_r14_k(_bk6));}}}}g_cur_u5=0;}}}g_cur_u4=0;}}}}}g_cur_b2=0;g_w15_o.rhs14=_or2;}}}}}}
ALWAYS_INLINE u32 pack_w15_u31_ab0(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ab0_6<<6u)|((u32)g_w15_b1.ab0_7<<7u)|((u32)g_w15_b1.ab0_8<<8u)|((u32)g_w15_b1.ab0_9<<9u)|((u32)g_w15_b1.ab0_10<<10u)|((u32)g_w15_b1.ab0_11<<11u)|((u32)g_w15_b1.ab0_12<<12u)|((u32)g_w15_b1.ab0_13<<13u)|((u32)g_w15_b1.ab0_14<<14u)|((u32)g_w15_b1.ab0_15<<15u)|((u32)g_w15_b1.ab0_16<<16u)|((u32)g_w15_b1.ab0_17<<17u)|((u32)g_w15_b1.ab0_18<<18u)|((u32)g_w15_b1.ab0_19<<19u)|((u32)g_w15_b1.ab0_20<<20u)|((u32)g_w15_b1.ab0_21<<21u)|((u32)g_w15_b1.ab0_22<<22u)|((u32)g_w15_b1.ab0_23<<23u)|((u32)g_w15_b1.ab0_24<<24u)|((u32)g_w15_b1.ab0_25<<25u)|((u32)g_w15_b1.ab0_26<<26u)|((u32)g_w15_b1.ab0_27<<27u)|((u32)g_w15_b1.ab0_28<<28u)|((u32)g_w15_b1.ab0_29<<29u)|((u32)g_w15_b1.ab0_30<<30u)|((u32)g_w15_b1.ab0_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_ab1(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ab1_6<<6u)|((u32)g_w15_b1.ab1_7<<7u)|((u32)g_w15_b1.ab1_8<<8u)|((u32)g_w15_b1.ab1_9<<9u)|((u32)g_w15_b1.ab1_10<<10u)|((u32)g_w15_b1.ab1_11<<11u)|((u32)g_w15_b1.ab1_12<<12u)|((u32)g_w15_b1.ab1_13<<13u)|((u32)g_w15_b1.ab1_14<<14u)|((u32)g_w15_b1.ab1_15<<15u)|((u32)g_w15_b1.ab1_16<<16u)|((u32)g_w15_b1.ab1_17<<17u)|((u32)g_w15_b1.ab1_18<<18u)|((u32)g_w15_b1.ab1_19<<19u)|((u32)g_w15_b1.ab1_20<<20u)|((u32)g_w15_b1.ab1_21<<21u)|((u32)g_w15_b1.ab1_22<<22u)|((u32)g_w15_b1.ab1_23<<23u)|((u32)g_w15_b1.ab1_24<<24u)|((u32)g_w15_b1.ab1_25<<25u)|((u32)g_w15_b1.ab1_26<<26u)|((u32)g_w15_b1.ab1_27<<27u)|((u32)g_w15_b1.ab1_28<<28u)|((u32)g_w15_b1.ab1_29<<29u)|((u32)g_w15_b1.ab1_30<<30u)|((u32)g_w15_b1.ab1_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_t11l(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.t11l_6<<6u)|((u32)g_w15_b1.t11l_7<<7u)|((u32)g_w15_b1.t11l_8<<8u)|((u32)g_w15_b1.t11l_9<<9u)|((u32)g_w15_b1.t11l_10<<10u)|((u32)g_w15_b1.t11l_11<<11u)|((u32)g_w15_b1.t11l_12<<12u)|((u32)g_w15_b1.t11l_13<<13u)|((u32)g_w15_b1.t11l_14<<14u)|((u32)g_w15_b1.t11l_15<<15u)|((u32)g_w15_b1.t11l_16<<16u)|((u32)g_w15_b1.t11l_17<<17u)|((u32)g_w15_b1.t11l_18<<18u)|((u32)g_w15_b1.t11l_19<<19u)|((u32)g_w15_b1.t11l_20<<20u)|((u32)g_w15_b1.t11l_21<<21u)|((u32)g_w15_b1.t11l_22<<22u)|((u32)g_w15_b1.t11l_23<<23u)|((u32)g_w15_b1.t11l_24<<24u)|((u32)g_w15_b1.t11l_25<<25u)|((u32)g_w15_b1.t11l_26<<26u)|((u32)g_w15_b1.t11l_27<<27u)|((u32)g_w15_b1.t11l_28<<28u)|((u32)g_w15_b1.t11l_29<<29u)|((u32)g_w15_b1.t11l_30<<30u)|((u32)g_w15_b1.t11l_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_t11r(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.t11r_6<<6u)|((u32)g_w15_b1.t11r_7<<7u)|((u32)g_w15_b1.t11r_8<<8u)|((u32)g_w15_b1.t11r_9<<9u)|((u32)g_w15_b1.t11r_10<<10u)|((u32)g_w15_b1.t11r_11<<11u)|((u32)g_w15_b1.t11r_12<<12u)|((u32)g_w15_b1.t11r_13<<13u)|((u32)g_w15_b1.t11r_14<<14u)|((u32)g_w15_b1.t11r_15<<15u)|((u32)g_w15_b1.t11r_16<<16u)|((u32)g_w15_b1.t11r_17<<17u)|((u32)g_w15_b1.t11r_18<<18u)|((u32)g_w15_b1.t11r_19<<19u)|((u32)g_w15_b1.t11r_20<<20u)|((u32)g_w15_b1.t11r_21<<21u)|((u32)g_w15_b1.t11r_22<<22u)|((u32)g_w15_b1.t11r_23<<23u)|((u32)g_w15_b1.t11r_24<<24u)|((u32)g_w15_b1.t11r_25<<25u)|((u32)g_w15_b1.t11r_26<<26u)|((u32)g_w15_b1.t11r_27<<27u)|((u32)g_w15_b1.t11r_28<<28u)|((u32)g_w15_b1.t11r_29<<29u)|((u32)g_w15_b1.t11r_30<<30u)|((u32)g_w15_b1.t11r_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_ce0l(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ce0l_6<<6u)|((u32)g_w15_b1.ce0l_7<<7u)|((u32)g_w15_b1.ce0l_8<<8u)|((u32)g_w15_b1.ce0l_9<<9u)|((u32)g_w15_b1.ce0l_10<<10u)|((u32)g_w15_b1.ce0l_11<<11u)|((u32)g_w15_b1.ce0l_12<<12u)|((u32)g_w15_b1.ce0l_13<<13u)|((u32)g_w15_b1.ce0l_14<<14u)|((u32)g_w15_b1.ce0l_15<<15u)|((u32)g_w15_b1.ce0l_16<<16u)|((u32)g_w15_b1.ce0l_17<<17u)|((u32)g_w15_b1.ce0l_18<<18u)|((u32)g_w15_b1.ce0l_19<<19u)|((u32)g_w15_b1.ce0l_20<<20u)|((u32)g_w15_b1.ce0l_21<<21u)|((u32)g_w15_b1.ce0l_22<<22u)|((u32)g_w15_b1.ce0l_23<<23u)|((u32)g_w15_b1.ce0l_24<<24u)|((u32)g_w15_b1.ce0l_25<<25u)|((u32)g_w15_b1.ce0l_26<<26u)|((u32)g_w15_b1.ce0l_27<<27u)|((u32)g_w15_b1.ce0l_28<<28u)|((u32)g_w15_b1.ce0l_29<<29u)|((u32)g_w15_b1.ce0l_30<<30u)|((u32)g_w15_b1.ce0l_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_ce0r(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ce0r_6<<6u)|((u32)g_w15_b1.ce0r_7<<7u)|((u32)g_w15_b1.ce0r_8<<8u)|((u32)g_w15_b1.ce0r_9<<9u)|((u32)g_w15_b1.ce0r_10<<10u)|((u32)g_w15_b1.ce0r_11<<11u)|((u32)g_w15_b1.ce0r_12<<12u)|((u32)g_w15_b1.ce0r_13<<13u)|((u32)g_w15_b1.ce0r_14<<14u)|((u32)g_w15_b1.ce0r_15<<15u)|((u32)g_w15_b1.ce0r_16<<16u)|((u32)g_w15_b1.ce0r_17<<17u)|((u32)g_w15_b1.ce0r_18<<18u)|((u32)g_w15_b1.ce0r_19<<19u)|((u32)g_w15_b1.ce0r_20<<20u)|((u32)g_w15_b1.ce0r_21<<21u)|((u32)g_w15_b1.ce0r_22<<22u)|((u32)g_w15_b1.ce0r_23<<23u)|((u32)g_w15_b1.ce0r_24<<24u)|((u32)g_w15_b1.ce0r_25<<25u)|((u32)g_w15_b1.ce0r_26<<26u)|((u32)g_w15_b1.ce0r_27<<27u)|((u32)g_w15_b1.ce0r_28<<28u)|((u32)g_w15_b1.ce0r_29<<29u)|((u32)g_w15_b1.ce0r_30<<30u)|((u32)g_w15_b1.ce0r_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_ct0l(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ct0l_6<<6u)|((u32)g_w15_b1.ct0l_7<<7u)|((u32)g_w15_b1.ct0l_8<<8u)|((u32)g_w15_b1.ct0l_9<<9u)|((u32)g_w15_b1.ct0l_10<<10u)|((u32)g_w15_b1.ct0l_11<<11u)|((u32)g_w15_b1.ct0l_12<<12u)|((u32)g_w15_b1.ct0l_13<<13u)|((u32)g_w15_b1.ct0l_14<<14u)|((u32)g_w15_b1.ct0l_15<<15u)|((u32)g_w15_b1.ct0l_16<<16u)|((u32)g_w15_b1.ct0l_17<<17u)|((u32)g_w15_b1.ct0l_18<<18u)|((u32)g_w15_b1.ct0l_19<<19u)|((u32)g_w15_b1.ct0l_20<<20u)|((u32)g_w15_b1.ct0l_21<<21u)|((u32)g_w15_b1.ct0l_22<<22u)|((u32)g_w15_b1.ct0l_23<<23u)|((u32)g_w15_b1.ct0l_24<<24u)|((u32)g_w15_b1.ct0l_25<<25u)|((u32)g_w15_b1.ct0l_26<<26u)|((u32)g_w15_b1.ct0l_27<<27u)|((u32)g_w15_b1.ct0l_28<<28u)|((u32)g_w15_b1.ct0l_29<<29u)|((u32)g_w15_b1.ct0l_30<<30u)|((u32)g_w15_b1.ct0l_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_ct0r(u32 lo){return(lo&0x3Fu)|((u32)g_w15_b1.ct0r_6<<6u)|((u32)g_w15_b1.ct0r_7<<7u)|((u32)g_w15_b1.ct0r_8<<8u)|((u32)g_w15_b1.ct0r_9<<9u)|((u32)g_w15_b1.ct0r_10<<10u)|((u32)g_w15_b1.ct0r_11<<11u)|((u32)g_w15_b1.ct0r_12<<12u)|((u32)g_w15_b1.ct0r_13<<13u)|((u32)g_w15_b1.ct0r_14<<14u)|((u32)g_w15_b1.ct0r_15<<15u)|((u32)g_w15_b1.ct0r_16<<16u)|((u32)g_w15_b1.ct0r_17<<17u)|((u32)g_w15_b1.ct0r_18<<18u)|((u32)g_w15_b1.ct0r_19<<19u)|((u32)g_w15_b1.ct0r_20<<20u)|((u32)g_w15_b1.ct0r_21<<21u)|((u32)g_w15_b1.ct0r_22<<22u)|((u32)g_w15_b1.ct0r_23<<23u)|((u32)g_w15_b1.ct0r_24<<24u)|((u32)g_w15_b1.ct0r_25<<25u)|((u32)g_w15_b1.ct0r_26<<26u)|((u32)g_w15_b1.ct0r_27<<27u)|((u32)g_w15_b1.ct0r_28<<28u)|((u32)g_w15_b1.ct0r_29<<29u)|((u32)g_w15_b1.ct0r_30<<30u)|((u32)g_w15_b1.ct0r_31<<31u);}ALWAYS_INLINE u32 pack_w15_u31_r14(u32 lo){return(lo&0x3Fu)|_PK26(r14);}
#define LO11_NEG0(e) (e)
#define LO11_NEG1(e) ((b1)!(e))
#define LO11_S(b,pid,qid,neg,op) do { \
b1 _d0=neg(c0_##b^p##qid##_b0),_d1=neg(c1_##b^p##qid##_b1),_d2=neg(c2_##b^p##qid##_b2),_d3=neg(c3_##b^p##qid##_b3);\
b1 _mR=(b1)(mb##b^(mx##b&_d0)),_mL=(b1)(lb##b^(lx##b&_d1)),_cR=(b1)(rb##b^(re##b&_d2)),_cL=(b1)(cb##b^(le##b&_d3));\
b1 _x0=(b1)(_mR^_cL),_s0=(b1)(_x0^((b1)!_mL)),_t=(b1)(_s0^((b1)!_cR)),_u=(b1)(_t^((b1)!rh##b));\
b1 _ok=(b1)(p##qid##_ok&((b1)!(p##qid##_c0^_u)));\
b1 _b0=(b1)(((b1)!c0_##b)op p##qid##_b0),_b1=(b1)(((b1)!c1_##b)op p##qid##_b1),_b2=(b1)(((b1)!c2_##b)op p##qid##_b2),_b3=(b1)(((b1)!c3_##b)op p##qid##_b3);\
b1 _g0=(b1)((_mR&_cL)|(_x0&((b1)!_mL))),_g1=(b1)((_s0&((b1)!_cR))|(_t&((b1)!rh##b)));\
b1 _x1=(b1)(_g0^_g1),_sc=(b1)(_x1^p##qid##_c0),_cc2=(b1)((_g0&_g1)|(_x1&p##qid##_c0));\
b1 _c0=(b1)(p##qid##_c1^_sc),_h1=(b1)(p##qid##_c1&_sc),_u2=(b1)(p##qid##_c2|_h1),_c1=(b1)(_u2^_cc2),_c2=(b1)(_u2&_cc2);\
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2;\
}while(0)
#define LO11_E(pid,neg) do { \
b1 _d0=neg(c0_10^p##pid##_b0),_d1=neg(c1_10^p##pid##_b1),_d2=neg(c2_10^p##pid##_b2),_d3=neg(c3_10^p##pid##_b3);\
b1 _mR=(b1)(mb10^(mx10&_d0)),_mL=(b1)(lb10^(lx10&_d1)),_cR=(b1)(rb10^(re10&_d2)),_cL=(b1)(cb10^(le10&_d3));\
b1 _u=(b1)((((_mR^_cL)^((b1)!_mL))^((b1)!_cR))^((b1)!rh10));\
p##pid##_ok=(b1)(p##pid##_ok&((b1)!(p##pid##_c0^_u)));\
}while(0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG0,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG1,|)
#define LO11_E0(pid) LO11_E(pid,LO11_NEG0)
#define LO11_E1(pid) LO11_E(pid,LO11_NEG1)
LOCAL_NOINLINE u32 bool_chk_f13_lo11_8pfx_ab2(u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 ca1b,u32 ca2b,u32 ce1b,u32 ce2b,u32 mar_b,u32 mar_x,u32 mal_b,u32 mal_x,u32 cer_b,u32 cer_e,u32 cel_b,u32 cel_e,u32 rhs13,b1 is_b2){b1 c0_0=_B(ca1,0),c1_0=_B(ca2,0),c2_0=_B(ce1,0),c3_0=_B(ce2,0),mb0=_B(mar_b,0),mx0=_B(mar_x,0),lb0=_B(mal_b,0),lx0=_B(mal_x,0),rb0=_B(cer_b,0),re0=_B(cer_e,0),cb0=_B(cel_b,0),le0=_B(cel_e,0),rh0=_B(rhs13,0);b1 c0_1=_B(ca1,1),c1_1=_B(ca2,1),c2_1=_B(ce1,1),c3_1=_B(ce2,1),mb1=_B(mar_b,1),mx1=_B(mar_x,1),lb1=_B(mal_b,1),lx1=_B(mal_x,1),rb1=_B(cer_b,1),re1=_B(cer_e,1),cb1=_B(cel_b,1),le1=_B(cel_e,1),rh1=_B(rhs13,1);b1 c0_2=_B(ca1,2),c1_2=_B(ca2,2),c2_2=_B(ce1,2),c3_2=_B(ce2,2),mb2=_B(mar_b,2),mx2=_B(mar_x,2),lb2=_B(mal_b,2),lx2=_B(mal_x,2),rb2=_B(cer_b,2),re2=_B(cer_e,2),cb2=_B(cel_b,2),le2=_B(cel_e,2),rh2=_B(rhs13,2);b1 c0_3=_B(ca1,3),c1_3=_B(ca2,3),c2_3=_B(ce1,3),c3_3=_B(ce2,3),mb3=_B(mar_b,3),mx3=_B(mar_x,3),lb3=_B(mal_b,3),lx3=_B(mal_x,3),rb3=_B(cer_b,3),re3=_B(cer_e,3),cb3=_B(cel_b,3),le3=_B(cel_e,3),rh3=_B(rhs13,3);b1 c0_4=_B(ca1,4),c1_4=_B(ca2,4),c2_4=_B(ce1,4),c3_4=_B(ce2,4),mb4=_B(mar_b,4),mx4=_B(mar_x,4),lb4=_B(mal_b,4),lx4=_B(mal_x,4),rb4=_B(cer_b,4),re4=_B(cer_e,4),cb4=_B(cel_b,4),le4=_B(cel_e,4),rh4=_B(rhs13,4);b1 c0_5=_B(ca1,5),c1_5=_B(ca2,5),c2_5=_B(ce1,5),c3_5=_B(ce2,5),mb5=_B(mar_b,5),mx5=_B(mar_x,5),lb5=_B(mal_b,5),lx5=_B(mal_x,5),rb5=_B(cer_b,5),re5=_B(cer_e,5),cb5=_B(cel_b,5),le5=_B(cel_e,5),rh5=_B(rhs13,5);b1 c0_6=_B(ca1,6),c1_6=_B(ca2,6),c2_6=_B(ce1,6),c3_6=_B(ce2,6),mb6=_B(mar_b,6),mx6=_B(mar_x,6),lb6=_B(mal_b,6),lx6=_B(mal_x,6),rb6=_B(cer_b,6),re6=_B(cer_e,6),cb6=_B(cel_b,6),le6=_B(cel_e,6),rh6=_B(rhs13,6);b1 c0_7=_B(ca1,7),c1_7=_B(ca2,7),c2_7=_B(ce1,7),c3_7=_B(ce2,7),mb7=_B(mar_b,7),mx7=_B(mar_x,7),lb7=_B(mal_b,7),lx7=_B(mal_x,7),rb7=_B(cer_b,7),re7=_B(cer_e,7),cb7=_B(cel_b,7),le7=_B(cel_e,7),rh7=_B(rhs13,7);b1 c0_8=_B(ca1,8),c1_8=_B(ca2,8),c2_8=_B(ce1,8),c3_8=_B(ce2,8),mb8=_B(mar_b,8),mx8=_B(mar_x,8),lb8=_B(mal_b,8),lx8=_B(mal_x,8),rb8=_B(cer_b,8),re8=_B(cer_e,8),cb8=_B(cel_b,8),le8=_B(cel_e,8),rh8=_B(rhs13,8);b1 c0_9=_B(ca1,9),c1_9=_B(ca2,9),c2_9=_B(ce1,9),c3_9=_B(ce2,9),mb9=_B(mar_b,9),mx9=_B(mar_x,9),lb9=_B(mal_b,9),lx9=_B(mal_x,9),rb9=_B(cer_b,9),re9=_B(cer_e,9),cb9=_B(cel_b,9),le9=_B(cel_e,9),rh9=_B(rhs13,9);b1 c0_10=_B(ca1,10),c1_10=_B(ca2,10),c2_10=_B(ce1,10),c3_10=_B(ce2,10),mb10=_B(mar_b,10),mx10=_B(mar_x,10),lb10=_B(mal_b,10),lx10=_B(mal_x,10),rb10=_B(cer_b,10),re10=_B(cer_e,10),cb10=_B(cel_b,10),le10=_B(cel_e,10),rh10=_B(rhs13,10);b1 p0_mR=(b1)(mb0^(mx0&((b1)!c0_0))),p0_mL=(b1)(lb0^(lx0&((b1)!c1_0))),p0_cR=(b1)(rb0^(re0&((b1)!c2_0))),p0_cL=(b1)(cb0^(le0&((b1)!c3_0)));b1 p0_x0=(b1)(p0_mR^p0_cL),p0_s0=(b1)(p0_x0^((b1)!p0_mL)),p0_t=(b1)(p0_s0^((b1)!p0_cR)),p0_ok=(b1)(p0_t^((b1)!rh0));b1 p0_g0=(b1)((p0_mR&p0_cL)|(p0_x0&((b1)!p0_mL))),p0_g1=(b1)((p0_s0&((b1)!p0_cR))|(p0_t&((b1)!rh0)));b1 p0_sc=(b1)!(p0_g0^p0_g1),p0_cc2=(b1)(p0_g0|p0_g1);b1 p0_c0=(b1)!p0_sc,p0_c1=(b1)(p0_sc^p0_cc2),p0_c2=(b1)(p0_sc&p0_cc2),p0_b0=((b1)!c0_0),p0_b1=((b1)!c1_0),p0_b2=((b1)!c2_0),p0_b3=((b1)!c3_0);b1 p1_mR=(b1)(mb0^(mx0&c0_0)),p1_mL=(b1)(lb0^(lx0&c1_0)),p1_cR=(b1)(rb0^(re0&c2_0)),p1_cL=(b1)(cb0^(le0&c3_0));b1 p1_x0=(b1)(p1_mR^p1_cL),p1_s0=(b1)(p1_x0^((b1)!p1_mL)),p1_t=(b1)(p1_s0^((b1)!p1_cR)),p1_ok=(b1)(p1_t^((b1)!rh0));b1 p1_g0=(b1)((p1_mR&p1_cL)|(p1_x0&((b1)!p1_mL))),p1_g1=(b1)((p1_s0&((b1)!p1_cR))|(p1_t&((b1)!rh0)));b1 p1_sc=(b1)!(p1_g0^p1_g1),p1_cc2=(b1)(p1_g0|p1_g1);b1 p1_c0=(b1)!p1_sc,p1_c1=(b1)(p1_sc^p1_cc2),p1_c2=(b1)(p1_sc&p1_cc2),p1_b0=0,p1_b1=0,p1_b2=0,p1_b3=0;if(!(p0_ok|p1_ok))return 0u;b1 p2_ok=0,p2_b0=0,p2_b1=0,p2_b2=0,p2_b3=0,p2_c0=0,p2_c1=0,p2_c2=0;b1 p3_ok=0,p3_b0=0,p3_b1=0,p3_b2=0,p3_b3=0,p3_c0=0,p3_c1=0,p3_c2=0;b1 p4_ok=0,p4_b0=0,p4_b1=0,p4_b2=0,p4_b3=0,p4_c0=0,p4_c1=0,p4_c2=0;b1 p5_ok=0,p5_b0=0,p5_b1=0,p5_b2=0,p5_b3=0,p5_c0=0,p5_c1=0,p5_c2=0;b1 p6_ok=0,p6_b0=0,p6_b1=0,p6_b2=0,p6_b3=0,p6_c0=0,p6_c1=0,p6_c2=0;b1 p7_ok=0,p7_b0=0,p7_b1=0,p7_b2=0,p7_b3=0,p7_c0=0,p7_c1=0,p7_c2=0;LO11_S0(1,0,0);LO11_S0(1,1,1);if(!(p0_ok|p1_ok))return 0u;if(is_b2){LO11_S0(2,2,0);LO11_S0(2,3,1);LO11_S1(2,0,0);LO11_S1(2,1,1);}else{LO11_S1(2,2,0);LO11_S1(2,3,1);LO11_S0(2,0,0);LO11_S0(2,1,1);}if(!(p0_ok|p1_ok|p2_ok|p3_ok))return 0u;b1 sa_c0_3=_B(ca1b,3),sa_c1_3=_B(ca2b,3),sa_c2_3=_B(ce1b,3),sa_c3_3=_B(ce2b,3);b1 sa_c0_4=_B(ca1b,4),sa_c1_4=_B(ca2b,4),sa_c2_4=_B(ce1b,4),sa_c3_4=_B(ce2b,4);b1 sa_c0_5=_B(ca1b,5),sa_c1_5=_B(ca2b,5),sa_c2_5=_B(ce1b,5),sa_c3_5=_B(ce2b,5);b1 sa_c0_6=_B(ca1b,6),sa_c1_6=_B(ca2b,6),sa_c2_6=_B(ce1b,6),sa_c3_6=_B(ce2b,6);b1 sa_c0_7=_B(ca1b,7),sa_c1_7=_B(ca2b,7),sa_c2_7=_B(ce1b,7),sa_c3_7=_B(ce2b,7);b1 sa_c0_8=_B(ca1b,8),sa_c1_8=_B(ca2b,8),sa_c2_8=_B(ce1b,8),sa_c3_8=_B(ce2b,8);b1 sa_c0_9=_B(ca1b,9),sa_c1_9=_B(ca2b,9),sa_c2_9=_B(ce1b,9),sa_c3_9=_B(ce2b,9);b1 sa_c0_10=_B(ca1b,10),sa_c1_10=_B(ca2b,10),sa_c2_10=_B(ce1b,10),sa_c3_10=_B(ce2b,10);b1 sv0_ok=p0_ok,sv0_b0=p0_b0,sv0_b1=p0_b1,sv0_b2=p0_b2,sv0_b3=p0_b3,sv0_c0=p0_c0,sv0_c1=p0_c1,sv0_c2=p0_c2;b1 sv1_ok=p1_ok,sv1_b0=p1_b0,sv1_b1=p1_b1,sv1_b2=p1_b2,sv1_b3=p1_b3,sv1_c0=p1_c0,sv1_c1=p1_c1,sv1_c2=p1_c2;b1 sv2_ok=p2_ok,sv2_b0=p2_b0,sv2_b1=p2_b1,sv2_b2=p2_b2,sv2_b3=p2_b3,sv2_c0=p2_c0,sv2_c1=p2_c1,sv2_c2=p2_c2;b1 sv3_ok=p3_ok,sv3_b0=p3_b0,sv3_b1=p3_b1,sv3_b2=p3_b2,sv3_b3=p3_b3,sv3_c0=p3_c0,sv3_c1=p3_c1,sv3_c2=p3_c2;u32 _res=0u;do{LO11_S1(3,0,0);LO11_S1(3,1,1);LO11_S1(3,2,2);LO11_S1(3,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(4,0,0);LO11_S1(4,1,1);LO11_S1(4,2,2);LO11_S1(4,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(5,0,0);LO11_S1(5,1,1);LO11_S1(5,2,2);LO11_S1(5,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(6,0,0);LO11_S1(6,1,1);LO11_S1(6,2,2);LO11_S1(6,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(7,4,0);LO11_S1(7,5,1);LO11_S1(7,6,2);LO11_S1(7,7,3);LO11_S0(7,0,0);LO11_S0(7,1,1);LO11_S0(7,2,2);LO11_S0(7,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_S0(8,0,0);LO11_S0(8,1,1);LO11_S0(8,2,2);LO11_S0(8,3,3);LO11_S0(8,4,4);LO11_S0(8,5,5);LO11_S0(8,6,6);LO11_S0(8,7,7);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_S0(9,0,0);LO11_S0(9,1,1);LO11_S1(9,2,2);LO11_S1(9,3,3);LO11_S0(9,4,4);LO11_S0(9,5,5);LO11_S1(9,6,6);LO11_S1(9,7,7);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_E1(0);LO11_E1(1);LO11_E1(2);LO11_E1(3);LO11_E1(4);LO11_E1(5);LO11_E1(6);LO11_E1(7);if((p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=1u;}while(0);c0_3=sa_c0_3;c1_3=sa_c1_3;c2_3=sa_c2_3;c3_3=sa_c3_3;c0_4=sa_c0_4;c1_4=sa_c1_4;c2_4=sa_c2_4;c3_4=sa_c3_4;c0_5=sa_c0_5;c1_5=sa_c1_5;c2_5=sa_c2_5;c3_5=sa_c3_5;c0_6=sa_c0_6;c1_6=sa_c1_6;c2_6=sa_c2_6;c3_6=sa_c3_6;c0_7=sa_c0_7;c1_7=sa_c1_7;c2_7=sa_c2_7;c3_7=sa_c3_7;c0_8=sa_c0_8;c1_8=sa_c1_8;c2_8=sa_c2_8;c3_8=sa_c3_8;c0_9=sa_c0_9;c1_9=sa_c1_9;c2_9=sa_c2_9;c3_9=sa_c3_9;c0_10=sa_c0_10;c1_10=sa_c1_10;c2_10=sa_c2_10;c3_10=sa_c3_10;p0_ok=sv0_ok;p0_b0=sv0_b0;p0_b1=sv0_b1;p0_b2=sv0_b2;p0_b3=sv0_b3;p0_c0=sv0_c0;p0_c1=sv0_c1;p0_c2=sv0_c2;p1_ok=sv1_ok;p1_b0=sv1_b0;p1_b1=sv1_b1;p1_b2=sv1_b2;p1_b3=sv1_b3;p1_c0=sv1_c0;p1_c1=sv1_c1;p1_c2=sv1_c2;p2_ok=sv2_ok;p2_b0=sv2_b0;p2_b1=sv2_b1;p2_b2=sv2_b2;p2_b3=sv2_b3;p2_c0=sv2_c0;p2_c1=sv2_c1;p2_c2=sv2_c2;p3_ok=sv3_ok;p3_b0=sv3_b0;p3_b1=sv3_b1;p3_b2=sv3_b2;p3_b3=sv3_b3;p3_c0=sv3_c0;p3_c1=sv3_c1;p3_c2=sv3_c2;p4_ok=0;p5_ok=0;p6_ok=0;p7_ok=0;do{LO11_S1(3,0,0);LO11_S1(3,1,1);LO11_S1(3,2,2);LO11_S1(3,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(4,0,0);LO11_S1(4,1,1);LO11_S1(4,2,2);LO11_S1(4,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(5,0,0);LO11_S1(5,1,1);LO11_S1(5,2,2);LO11_S1(5,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(6,0,0);LO11_S1(6,1,1);LO11_S1(6,2,2);LO11_S1(6,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;LO11_S1(7,4,0);LO11_S1(7,5,1);LO11_S1(7,6,2);LO11_S1(7,7,3);LO11_S0(7,0,0);LO11_S0(7,1,1);LO11_S0(7,2,2);LO11_S0(7,3,3);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_S0(8,0,0);LO11_S0(8,1,1);LO11_S0(8,2,2);LO11_S0(8,3,3);LO11_S0(8,4,4);LO11_S0(8,5,5);LO11_S0(8,6,6);LO11_S0(8,7,7);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_S0(9,0,0);LO11_S0(9,1,1);LO11_S1(9,2,2);LO11_S1(9,3,3);LO11_S0(9,4,4);LO11_S0(9,5,5);LO11_S1(9,6,6);LO11_S1(9,7,7);if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;LO11_E1(0);LO11_E1(1);LO11_E1(2);LO11_E1(3);LO11_E1(4);LO11_E1(5);LO11_E1(6);LO11_E1(7);if((p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=2u;}while(0);return _res;}
#undef LO11_NEG0
#undef LO11_NEG1
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
typedef struct{u32 s1_el14,s1_er14,s1_el13,s1_er13,s1_el12,s1_er12;u32 s0_al10,s0_ar10,s0_al9,s0_ar9,s0_al8,s0_ar8;b1 al10_31,ar10_31;}u4_s_t;static u4_s_t g_p1_s_lv[5]__attribute__((aligned(32)));static u16 g_u31_hbits=0u;typedef struct{u32 c_el13,c_er13,c_el12,c_er12,T1_14_L,T1_14_R,c_el11b,c_er11b;u32 EL16,ER16,EL15,ER15,AL13,AR13,AL12,AR12,AL11,AR11,AL14,AR14;u32 u4_clr;u32 el14_0,er14_0,el13_0,er13_0,el12_0,er12_0,al10_0,ar10_0,al9_0,ar9_0,al8_0,ar8_0;u4_s_t s0;u32 base_el11,base_er11,base_t11L,base_t11R,base_ce10L,base_ce10R;u32 base_ct10L,base_ct10R,base_t9L,base_t9R,base_ce9L,base_ce9R,base_rhs;u8 el16_h,er16_h,el15_h,er15_h,al12_h,ar12_h,al11_h,ar11_h;u8 cel13_h,cer13_h,cel12_h,cer12_h,ct14L_hb,ct14R_hb,ct13L_h,ct13R_h,ct12L_h,ct12R_h;u8 b25_al9L,b25_al9R,b25_al8L,b25_al8R;u32 t4;w15_outer_t o0;w15_hi6_t h0;}u4_ctx_t;ALWAYS_INLINE void u4_fill_hoisted(w15_outer_t*o,w15_hi6_t*h){u32 dba1=o->m_ch13R^o->x_m98R;u32 dba2=o->m_ch13L^o->x_m98L;u32 dbe1=o->m_ch13R,dbe2=o->m_ch13L;o->dba1=dba1;o->dba2=dba2;o->u_const=o->AR8^o->AL8^o->ER12^o->EL12;o->outer_dw=o->u_const^dba1^dba2^(o->AR8&dba1)^(o->AL8&dba2)^((~o->ER12)&dbe1)^((~o->EL12)&dbe2);h->c_ch13L=(u8)(o->c_ch13L>>26u);h->m_ch13L=(u8)(o->m_ch13L>>26u);h->c_ch13R=(u8)(o->c_ch13R>>26u);h->m_ch13R=(u8)(o->m_ch13R>>26u);h->c_m98L=(u8)(o->c_m98L>>26u);h->x_m98L=(u8)(o->x_m98L>>26u);h->c_m98R=(u8)(o->c_m98R>>26u);h->x_m98R=(u8)(o->x_m98R>>26u);h->AR8=(u8)(o->AR8>>26u);h->AL8=(u8)(o->AL8>>26u);h->ER12=(u8)(o->ER12>>26u);h->EL12=(u8)(o->EL12>>26u);h->dba1=(u8)(o->dba1>>26u);h->dba2=(u8)(o->dba2>>26u);h->u_const=(u8)(o->u_const>>26u);h->outer_dw=(u8)(o->outer_dw>>26u);}ALWAYS_INLINE void u4_eval_full_0(u4_ctx_t*ctx){const u32 KW14R=SHA256_K41[14]+RING_DW14;u32 ER14=ctx->u4_clr|CG_VAL_U4|CORE_E1_20;u32 EL14=ER14^CORE_DE18_XOR;u32 ch16L_=CH(ctx->EL16,ctx->EL15,EL14),ch16R_=CH(ctx->ER16,ctx->ER15,ER14);u32 EL13=ctx->c_el13-ch16L_,ER13=ctx->c_er13-ch16R_;u32 ch15L_=CH(ctx->EL15,EL14,EL13),ch15R_=CH(ctx->ER15,ER14,ER13);u32 EL12=ctx->c_el12-ch15L_,ER12=ctx->c_er12-ch15R_;u32 AL10=EL14-ctx->T1_14_L,AR10=ER14-ctx->T1_14_R;u32 m12L_=MAJ(ctx->AL12,ctx->AL11,AL10),m12R_=MAJ(ctx->AR12,ctx->AR11,AR10);u32 T1_13_L=ctx->AL13-(S0(ctx->AL12)+m12L_);u32 T1_13_R=ctx->AR13-(S0(ctx->AR12)+m12R_);u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 m11L_=MAJ(ctx->AL11,AL10,AL9),m11R_=MAJ(ctx->AR11,AR10,AR9);u32 T1_12_L=ctx->AL12-(S0(ctx->AL11)+m11L_);u32 T1_12_R=ctx->AR12-(S0(ctx->AR11)+m11R_);u32 AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;u32 s1_el14=S1(EL14),s1_er14=S1(ER14);u32 s1_el13=S1(EL13),s1_er13=S1(ER13);u32 s1_el12=S1(EL12),s1_er12=S1(ER12);u32 s0_al10=S0(AL10),s0_ar10=S0(AR10);u32 s0_al9=S0(AL9),s0_ar9=S0(AR9);u32 s0_al8=S0(AL8),s0_ar8=S0(AR8);u32 ch14L=CH(EL14,EL13,EL12),ch14R=CH(ER14,ER13,ER12);u32 maj10L=MAJ(AL10,AL9,AL8),maj10R=MAJ(AR10,AR9,AR8);u32 T1_11_L=ctx->AL11-s0_al10-maj10L,T1_11_R=ctx->AR11-s0_ar10-maj10R;u32 T1_9_Lb=AL9-s0_al8,T1_9_Rb=AR9-s0_ar8;u32 CE9_Lb=T1_13_L-s1_el12-SHA256_K41[13];u32 CE9_Rb=T1_13_R-s1_er12-SHA256_K41[13];ctx->el14_0=EL14;ctx->er14_0=ER14;ctx->el13_0=EL13;ctx->er13_0=ER13;ctx->el12_0=EL12;ctx->er12_0=ER12;ctx->al10_0=AL10;ctx->ar10_0=AR10;ctx->al9_0=AL9;ctx->ar9_0=AR9;ctx->al8_0=AL8;ctx->ar8_0=AR8;ctx->s0.s1_el14=s1_el14;ctx->s0.s1_er14=s1_er14;ctx->s0.s1_el13=s1_el13;ctx->s0.s1_er13=s1_er13;ctx->s0.s1_el12=s1_el12;ctx->s0.s1_er12=s1_er12;ctx->s0.s0_al10=s0_al10;ctx->s0.s0_ar10=s0_ar10;ctx->s0.s0_al9=s0_al9;ctx->s0.s0_ar9=s0_ar9;ctx->s0.s0_al8=s0_al8;ctx->s0.s0_ar8=s0_ar8;ctx->s0.al10_31=(b1)(AL10>>31u);ctx->s0.ar10_31=(b1)(AR10>>31u);const u32 M26=0x03FFFFFFu;ctx->el16_h=(u8)(ctx->EL16>>26u);ctx->er16_h=(u8)(ctx->ER16>>26u);ctx->el15_h=(u8)(ctx->EL15>>26u);ctx->er15_h=(u8)(ctx->ER15>>26u);ctx->al12_h=(u8)(ctx->AL12>>26u);ctx->ar12_h=(u8)(ctx->AR12>>26u);ctx->al11_h=(u8)(ctx->AL11>>26u);ctx->ar11_h=(u8)(ctx->AR11>>26u);ctx->cel13_h=(u8)(((u8)(EL13>>26u)+(u8)(ch16L_>>26u))&63u);ctx->cer13_h=(u8)(((u8)(ER13>>26u)+(u8)(ch16R_>>26u))&63u);ctx->cel12_h=(u8)(((u8)(EL12>>26u)+(u8)(ch15L_>>26u))&63u);ctx->cer12_h=(u8)(((u8)(ER12>>26u)+(u8)(ch15R_>>26u))&63u);ctx->ct14L_hb=(u8)(((u8)(EL14>>26u)-(u8)(AL10>>26u))&63u);ctx->ct14R_hb=(u8)(((u8)(ER14>>26u)-(u8)(AR10>>26u))&63u);ctx->ct13L_h=(u8)(((u8)(T1_13_L>>26u)+(u8)(m12L_>>26u))&63u);ctx->ct13R_h=(u8)(((u8)(T1_13_R>>26u)+(u8)(m12R_>>26u))&63u);ctx->b25_al9L=(u8)((((EL13&M26)-(T1_13_L&M26))>>26u)&1u);ctx->b25_al9R=(u8)((((ER13&M26)-(T1_13_R&M26))>>26u)&1u);ctx->ct12L_h=(u8)(((u8)(T1_12_L>>26u)+(u8)(m11L_>>26u))&63u);ctx->ct12R_h=(u8)(((u8)(T1_12_R>>26u)+(u8)(m11R_>>26u))&63u);ctx->b25_al8L=(u8)((((EL12&M26)-(T1_12_L&M26))>>26u)&1u);ctx->b25_al8R=(u8)((((ER12&M26)-(T1_12_R&M26))>>26u)&1u);ctx->base_el11=ctx->c_el11b-(ch14L&M26);ctx->base_er11=ctx->c_er11b-(ch14R&M26);ctx->base_t11L=ctx->AL11-(maj10L&M26);ctx->base_t11R=ctx->AR11-(maj10R&M26);ctx->base_ce10L=ctx->T1_14_L-SHA256_K41[14];ctx->base_ce10R=ctx->T1_14_R-KW14R;ctx->base_ct10L=AL10&M26;ctx->base_ct10R=AR10&M26;ctx->base_t9L=AL9&M26;ctx->base_t9R=AR9&M26;ctx->base_ce9L=(T1_13_L&M26)-SHA256_K41[13];ctx->base_ce9R=(T1_13_R&M26)-SHA256_K41[13];ctx->base_rhs=(RING_DW5+RING_DW13)-(ctx->base_ce9R-ctx->base_ce9L)+(ctx->base_t9R-ctx->base_t9L);w15_outer_t*o=&ctx->o0;o->EL11_base=ctx->c_el11b-s1_el14-ch14L;o->ER11_base=ctx->c_er11b-s1_er14-ch14R;o->T1_11_L=T1_11_L;o->T1_11_R=T1_11_R;o->c_el10=ctx->base_ce10L-s1_el13;o->c_er10=ctx->base_ce10R-s1_er13;o->c_ch13L=EL13&EL12;o->m_ch13L=~EL13;o->c_ch13R=ER13&ER12;o->m_ch13R=~ER13;o->c_t10L=AL10-s0_al9;o->c_t10R=AR10-s0_ar9;o->c_m98L=AL9&AL8;o->x_m98L=AL9^AL8;o->c_m98R=AR9&AR8;o->x_m98R=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;o->rhs14=(RING_DW5+RING_DW13)-(CE9_Rb-CE9_Lb)+(T1_9_Rb-T1_9_Lb);u4_fill_hoisted(o,&ctx->h0);}ALWAYS_INLINE u32 bool_S0_top6(u8 d){u32 x=(u32)(d&63u);return(x<<24u)|(x<<13u)|(x<<4u);}ALWAYS_INLINE u32 bool_S1_top6(u8 d){u32 x=(u32)(d&63u);b1 b20=(b1)(x&1u)^_B(x,5);return((x&0x3Eu)<<20u)|((u32)b20<<20u)|((x&0x1Fu)<<15u)|(x<<1u);}LOCAL_NOINLINE void u4_eval_hi6(u4_ctx_t*ctx,u32 uw,w15_outer_t*o,w15_hi6_t*h,u4_s_t*sout){u32 u4_bits=((uw&1u)<<26u)|(((uw>>1u)&1u)<<27u)|(((uw>>2u)&1u)<<28u)|(((uw>>3u)&1u)<<29u)|(((uw>>4u)&1u)<<31u);u32 er14=ctx->er14_0|u4_bits;u32 el14=er14^CORE_DE18_XOR;u8 er14_h=(u8)(er14>>26u),el14_h=(u8)(el14>>26u);u8 el13_h=(u8)((ctx->cel13_h-(u8)(el14_h^(ctx->el16_h&(ctx->el15_h^el14_h))))&63u);u8 er13_h=(u8)((ctx->cer13_h-(u8)(er14_h^(ctx->er16_h&(ctx->er15_h^er14_h))))&63u);u8 el12_h=(u8)((ctx->cel12_h-(u8)(el13_h^(ctx->el15_h&(el14_h^el13_h))))&63u);u8 er12_h=(u8)((ctx->cer12_h-(u8)(er13_h^(ctx->er15_h&(er14_h^er13_h))))&63u);u8 al10_h=(u8)((el14_h-ctx->ct14L_hb)&63u);u8 ar10_h=(u8)((er14_h-ctx->ct14R_hb)&63u);u8 m12L_h=(u8)((ctx->al12_h&ctx->al11_h)^((ctx->al12_h^ctx->al11_h)&al10_h));u8 m12R_h=(u8)((ctx->ar12_h&ctx->ar11_h)^((ctx->ar12_h^ctx->ar11_h)&ar10_h));u8 t13L_h=(u8)((ctx->ct13L_h-m12L_h)&63u);u8 t13R_h=(u8)((ctx->ct13R_h-m12R_h)&63u);u8 al9_h=(u8)((el13_h-t13L_h-ctx->b25_al9L)&63u);u8 ar9_h=(u8)((er13_h-t13R_h-ctx->b25_al9R)&63u);u8 m11L_h=(u8)((ctx->al11_h&al10_h)^((ctx->al11_h^al10_h)&al9_h));u8 m11R_h=(u8)((ctx->ar11_h&ar10_h)^((ctx->ar11_h^ar10_h)&ar9_h));u8 t12L_h=(u8)((ctx->ct12L_h-m11L_h)&63u);u8 t12R_h=(u8)((ctx->ct12R_h-m11R_h)&63u);u8 al8_h=(u8)((el12_h-t12L_h-ctx->b25_al8L)&63u);u8 ar8_h=(u8)((er12_h-t12R_h-ctx->b25_al8R)&63u);u8 d_el14=(u8)(el14_h^(u8)(ctx->el14_0>>26u));u8 d_er14=(u8)(er14_h^(u8)(ctx->er14_0>>26u));u8 d_el13=(u8)(el13_h^(u8)(ctx->el13_0>>26u));u8 d_er13=(u8)(er13_h^(u8)(ctx->er13_0>>26u));u8 d_el12=(u8)(el12_h^(u8)(ctx->el12_0>>26u));u8 d_er12=(u8)(er12_h^(u8)(ctx->er12_0>>26u));u8 d_al10=(u8)(al10_h^(u8)(ctx->al10_0>>26u));u8 d_ar10=(u8)(ar10_h^(u8)(ctx->ar10_0>>26u));u8 d_al9=(u8)(al9_h^(u8)(ctx->al9_0>>26u));u8 d_ar9=(u8)(ar9_h^(u8)(ctx->ar9_0>>26u));u8 d_al8=(u8)(al8_h^(u8)(ctx->al8_0>>26u));u8 d_ar8=(u8)(ar8_h^(u8)(ctx->ar8_0>>26u));u32 s1_el14=ctx->s0.s1_el14^bool_S1_top6(d_el14);u32 s1_er14=ctx->s0.s1_er14^bool_S1_top6(d_er14);u32 s1_el13=ctx->s0.s1_el13^bool_S1_top6(d_el13);u32 s1_er13=ctx->s0.s1_er13^bool_S1_top6(d_er13);u32 s1_el12=ctx->s0.s1_el12^bool_S1_top6(d_el12);u32 s1_er12=ctx->s0.s1_er12^bool_S1_top6(d_er12);u32 s0_al10=ctx->s0.s0_al10^bool_S0_top6(d_al10);u32 s0_ar10=ctx->s0.s0_ar10^bool_S0_top6(d_ar10);u32 s0_al9=ctx->s0.s0_al9^bool_S0_top6(d_al9);u32 s0_ar9=ctx->s0.s0_ar9^bool_S0_top6(d_ar9);u32 s0_al8=ctx->s0.s0_al8^bool_S0_top6(d_al8);u32 s0_ar8=ctx->s0.s0_ar8^bool_S0_top6(d_ar8);sout->s1_el14=s1_el14;sout->s1_er14=s1_er14;sout->s1_el13=s1_el13;sout->s1_er13=s1_er13;sout->s1_el12=s1_el12;sout->s1_er12=s1_er12;sout->s0_al10=s0_al10;sout->s0_ar10=s0_ar10;sout->s0_al9=s0_al9;sout->s0_ar9=s0_ar9;sout->s0_al8=s0_al8;sout->s0_ar8=s0_ar8;sout->al10_31=_B(al10_h,5);sout->ar10_31=_B(ar10_h,5);u8 ch14L_h=(u8)(el12_h^(el14_h&(el13_h^el12_h)));u8 ch14R_h=(u8)(er12_h^(er14_h&(er13_h^er12_h)));u8 mj10L_h=(u8)((al10_h&al9_h)^((al10_h^al9_h)&al8_h));u8 mj10R_h=(u8)((ar10_h&ar9_h)^((ar10_h^ar9_h)&ar8_h));u32 AL10=ctx->base_ct10L|((u32)al10_h<<26u);u32 AR10=ctx->base_ct10R|((u32)ar10_h<<26u);u8 d_rhs_hi=(u8)((u8)(ar9_h-al9_h-t13R_h+t13L_h)&63u);u32 r_tmp=ctx->base_rhs+(s1_er12-s1_el12)-(s0_ar8-s0_al8);u32 e11l_t=ctx->base_el11-s1_el14,e11r_t=ctx->base_er11-s1_er14;u32 t11l_t=ctx->base_t11L-s0_al10,t11r_t=ctx->base_t11R-s0_ar10;o->EL11_base=(e11l_t&0x03FFFFFFu)|((u32)((u8)((e11l_t>>26u)-ch14L_h)&63u)<<26u);o->ER11_base=(e11r_t&0x03FFFFFFu)|((u32)((u8)((e11r_t>>26u)-ch14R_h)&63u)<<26u);o->T1_11_L=(t11l_t&0x03FFFFFFu)|((u32)((u8)((t11l_t>>26u)-mj10L_h)&63u)<<26u);o->T1_11_R=(t11r_t&0x03FFFFFFu)|((u32)((u8)((t11r_t>>26u)-mj10R_h)&63u)<<26u);o->c_el10=ctx->base_ce10L-s1_el13;o->c_er10=ctx->base_ce10R-s1_er13;o->c_t10L=AL10-s0_al9;o->c_t10R=AR10-s0_ar9;o->rhs14=(r_tmp&0x03FFFFFFu)|((u32)((u8)((r_tmp>>26u)+d_rhs_hi)&63u)<<26u);h->c_ch13L=(u8)(el13_h&el12_h);h->m_ch13L=(u8)((u8)(~el13_h)&63u);h->c_ch13R=(u8)(er13_h&er12_h);h->m_ch13R=(u8)((u8)(~er13_h)&63u);h->c_m98L=(u8)(al9_h&al8_h);h->x_m98L=(u8)(al9_h^al8_h);h->c_m98R=(u8)(ar9_h&ar8_h);h->x_m98R=(u8)(ar9_h^ar8_h);h->AR8=ar8_h;h->AL8=al8_h;h->ER12=er12_h;h->EL12=el12_h;h->dba1=(u8)(h->m_ch13R^h->x_m98R);h->dba2=(u8)(h->m_ch13L^h->x_m98L);h->u_const=(u8)(ar8_h^al8_h^er12_h^el12_h);h->outer_dw=(u8)((h->u_const^h->dba1^h->dba2^(ar8_h&h->dba1)^(al8_h&h->dba2)^((u8)(~er12_h)&h->m_ch13R)^((u8)(~el12_h)&h->m_ch13L))&63u);}LOCAL_NOINLINE void u4_rebuild_full_eq14(const u4_ctx_t*ctx,u32 uw,w15_outer_t*o,u32*out_AL9,u32*out_AR9,u32*out_T13L,u32*out_T13R,u32*out_T12L,u32*out_T12R){const u32 KW14R=SHA256_K41[14]+RING_DW14;u32 u4_bits=((uw&1u)<<26u)|(((uw>>1u)&1u)<<27u)|(((uw>>2u)&1u)<<28u)|(((uw>>3u)&1u)<<29u)|(((uw>>4u)&1u)<<31u);u32 ER14=ctx->u4_clr|CG_VAL_U4|u4_bits;u32 EL14=ER14^CORE_DE18_XOR;u32 EL13=ctx->c_el13-CH(ctx->EL16,ctx->EL15,EL14);u32 ER13=ctx->c_er13-CH(ctx->ER16,ctx->ER15,ER14);u32 EL12=ctx->c_el12-CH(ctx->EL15,EL14,EL13);u32 ER12=ctx->c_er12-CH(ctx->ER15,ER14,ER13);u32 AL10=EL14-ctx->T1_14_L,AR10=ER14-ctx->T1_14_R;u32 T1_13_L=ctx->AL13-(S0(ctx->AL12)+MAJ(ctx->AL12,ctx->AL11,AL10));u32 T1_13_R=ctx->AR13-(S0(ctx->AR12)+MAJ(ctx->AR12,ctx->AR11,AR10));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 T1_12_L=ctx->AL12-(S0(ctx->AL11)+MAJ(ctx->AL11,AL10,AL9));u32 T1_12_R=ctx->AR12-(S0(ctx->AR11)+MAJ(ctx->AR11,AR10,AR9));u32 AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;u32 T1_11_L=ctx->AL11-(S0(AL10)+MAJ(AL10,AL9,AL8));u32 T1_11_R=ctx->AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));u32 T1_9_Lb=AL9-S0(AL8),T1_9_Rb=AR9-S0(AR8);u32 CE9_Lb=T1_13_L-S1(EL12)-SHA256_K41[13];u32 CE9_Rb=T1_13_R-S1(ER12)-SHA256_K41[13];o->EL11_base=ctx->c_el11b-S1(EL14)-CH(EL14,EL13,EL12);o->ER11_base=ctx->c_er11b-S1(ER14)-CH(ER14,ER13,ER12);o->T1_11_L=T1_11_L;o->T1_11_R=T1_11_R;o->c_el10=ctx->T1_14_L-S1(EL13)-SHA256_K41[14];o->c_er10=ctx->T1_14_R-S1(ER13)-KW14R;o->c_ch13L=EL13&EL12;o->m_ch13L=~EL13;o->c_ch13R=ER13&ER12;o->m_ch13R=~ER13;o->c_t10L=AL10-S0(AL9);o->c_t10R=AR10-S0(AR9);o->c_m98L=AL9&AL8;o->x_m98L=AL9^AL8;o->c_m98R=AR9&AR8;o->x_m98R=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;o->rhs14=(RING_DW5+RING_DW13)-(CE9_Rb-CE9_Lb)+(T1_9_Rb-T1_9_Lb);*out_AL9=AL9;*out_AR9=AR9;*out_T13L=T1_13_L;*out_T13R=T1_13_R;*out_T12L=T1_12_L;*out_T12R=T1_12_R;}ALWAYS_INLINE void w15_b1_load(const w15_outer_t*o,const w15_hi6_t*h){_LB26(ab0,o->EL11_base)_LB26(ab1,o->ER11_base)_LB26(t11l,o->T1_11_L)_LB26(t11r,o->T1_11_R)_LB26(ce0l,o->c_el10)_LB26(ce0r,o->c_er10)_LB26(ct0l,o->c_t10L)_LB26(ct0r,o->c_t10R)_LB26(r14,o->rhs14)_LB20(cchL,o->c_ch13L)_LB6(cchL,h->c_ch13L)_LB20(mchL,o->m_ch13L)_LB6(mchL,h->m_ch13L)_LB20(cchR,o->c_ch13R)_LB6(cchR,h->c_ch13R)_LB20(mchR,o->m_ch13R)_LB6(mchR,h->m_ch13R)_LB20(cmL,o->c_m98L)_LB6(cmL,h->c_m98L)_LB20(xmL,o->x_m98L)_LB6(xmL,h->x_m98L)_LB20(cmR,o->c_m98R)_LB6(cmR,h->c_m98R)_LB20(xmR,o->x_m98R)_LB6(xmR,h->x_m98R)_LB20(ar8,o->AR8)_LB6(ar8,h->AR8)_LB20(al8,o->AL8)_LB6(al8,h->AL8)_LB20(er12,o->ER12)_LB6(er12,h->ER12)_LB20(el12,o->EL12)_LB6(el12,h->EL12)_LB20(dba1,o->dba1)_LB6(dba1,h->dba1)_LB20(dba2,o->dba2)_LB6(dba2,h->dba2)_LB20(uc,o->u_const)_LB6(uc,h->u_const)_LB20(odw,o->outer_dw)_LB6(odw,h->outer_dw){u32 _r0=o->rhs14;g_r14_0=_r0;}}ALWAYS_INLINE void sub_s1_u31(u32 w,b1 d_x,u32 s_old,b1 flip31,_Y26D){b1 x6=_B(w,6),sp=_B(s_old,6);b1 act=d_x&(b1)!(sp^x6);*y6=x6^d_x;b1 x7=_B(w,7);*y7=x7^act;act=act&(b1)!(x7^sp);b1 x8=_B(w,8);*y8=x8^act;act=act&(b1)!(x8^sp);b1 x9=_B(w,9);*y9=x9^act;act=act&(b1)!(x9^sp);b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 x18=_B(w,18);*y18=x18^act;act=act&(b1)!(x18^sp);b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 cp20=act&sp,cn20=act&(b1)!sp;b1 sp20=_B(s_old,20),x20=_B(w,20);b1 cip20=d_x&sp20,cin20=d_x&(b1)!sp20;b1 p1_20=(cp20^cip20)&(b1)!(cn20|cin20);b1 n1_20=(cn20^cin20)&(b1)!(cp20|cip20);*y20=x20^p1_20^n1_20;b1 ncp20=(cp20&cip20)|(p1_20&x20);b1 ncn20=(cn20&cin20)|(n1_20&(b1)!x20);act=ncp20|ncn20;sp=ncp20;b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 cp25=act&sp,cn25=act&(b1)!sp;b1 sp25=_B(s_old,25),x25=_B(w,25);b1 cip25=d_x&sp25,cin25=d_x&(b1)!sp25;b1 p1_25=(cp25^cip25)&(b1)!(cn25|cin25);b1 n1_25=(cn25^cin25)&(b1)!(cp25|cip25);*y25=x25^p1_25^n1_25;b1 ncp25=(cp25&cip25)|(p1_25&x25);b1 ncn25=(cn25&cin25)|(n1_25&(b1)!x25);act=ncp25|ncn25;sp=ncp25;b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 x29=_B(w,29);*y29=x29^act;act=act&(b1)!(x29^sp);b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}
ALWAYS_INLINE void sub_s0_u31(u32 w,b1 d_x,u32 s_old,b1 flip31,_Y26D){*y6=_B(w,6);*y7=_B(w,7);*y8=_B(w,8);b1 x9=_B(w,9),sp=_B(s_old,9);b1 act=d_x&(b1)!(sp^x9);*y9=x9^d_x;b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 cp18=act&sp,cn18=act&(b1)!sp;b1 sp18=_B(s_old,18),x18=_B(w,18);b1 cip18=d_x&sp18,cin18=d_x&(b1)!sp18;b1 p1_18=(cp18^cip18)&(b1)!(cn18|cin18);b1 n1_18=(cn18^cin18)&(b1)!(cp18|cip18);*y18=x18^p1_18^n1_18;b1 ncp18=(cp18&cip18)|(p1_18&x18);b1 ncn18=(cn18&cin18)|(n1_18&(b1)!x18);act=ncp18|ncn18;sp=ncp18;b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 x20=_B(w,20);*y20=x20^act;act=act&(b1)!(x20^sp);b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 x25=_B(w,25);*y25=x25^act;act=act&(b1)!(x25^sp);b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 cp29=act&sp,cn29=act&(b1)!sp;b1 sp29=_B(s_old,29),x29=_B(w,29);b1 cip29=d_x&sp29,cin29=d_x&(b1)!sp29;b1 p1_29=(cp29^cip29)&(b1)!(cn29|cin29);b1 n1_29=(cn29^cin29)&(b1)!(cp29|cip29);*y29=x29^p1_29^n1_29;b1 ncp29=(cp29&cip29)|(p1_29&x29);b1 ncn29=(cn29&cin29)|(n1_29&(b1)!x29);act=ncp29|ncn29;sp=ncp29;b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}
LOCAL_NOINLINE void u4_eval_u31(const u4_ctx_t*ctx,const w15_outer_t*op,const w15_hi6_t*hp,const u4_s_t*sp){b1 el14_p=(b1)((ctx->el14_0>>31u)&1u);b1 el16=(b1)((ctx->el16_h>>5u)&1u),er16=(b1)((ctx->er16_h>>5u)&1u);b1 el15=(b1)((ctx->el15_h>>5u)&1u),er15=(b1)((ctx->er15_h>>5u)&1u);b1 al12=(b1)((ctx->al12_h>>5u)&1u),ar12=(b1)((ctx->ar12_h>>5u)&1u);b1 al11=(b1)((ctx->al11_h>>5u)&1u),ar11=(b1)((ctx->ar11_h>>5u)&1u);b1 d_el13=(b1)!el16,d_er13=(b1)!er16;b1 d_el12=el15^(((b1)!el15)&d_el13);b1 d_er12=er15^(((b1)!er15)&d_er13);b1 d_t13L=al12^al11,d_t13R=ar12^ar11;b1 d_al9=d_el13^d_t13L,d_ar9=d_er13^d_t13R;b1 er12_p=(b1)((hp->ER12>>5u)&1u),el12_p=(b1)((hp->EL12>>5u)&1u);b1 el13_p=(b1)!((hp->m_ch13L>>5u)&1u),er13_p=(b1)!((hp->m_ch13R>>5u)&1u);b1 al8_p=(b1)((hp->AL8>>5u)&1u),ar8_p=(b1)((hp->AR8>>5u)&1u);b1 al9_p=((b1)((hp->x_m98L>>5u)&1u))^al8_p;b1 ar9_p=((b1)((hp->x_m98R>>5u)&1u))^ar8_p;b1 al10_p=sp->al10_31,ar10_p=sp->ar10_31;b1 m11L_p=(al11&al10_p)^((al11^al10_p)&al9_p);b1 m11R_p=(ar11&ar10_p)^((ar11^ar10_p)&ar9_p);b1 al10_n=(b1)!al10_p,ar10_n=(b1)!ar10_p;b1 al9_n=al9_p^d_al9,ar9_n=ar9_p^d_ar9;b1 m11L_n=(al11&al10_n)^((al11^al10_n)&al9_n);b1 m11R_n=(ar11&ar10_n)^((ar11^ar10_n)&ar9_n);b1 d_t12L=m11L_p^m11L_n,d_t12R=m11R_p^m11R_n;b1 d_al8=d_el12^d_t12L,d_ar8=d_er12^d_t12R;b1 el13_n=el13_p^d_el13,er13_n=er13_p^d_er13;b1 el12_n=el12_p^d_el12,er12_n=er12_p^d_er12;b1 al8_n=al8_p^d_al8,ar8_n=ar8_p^d_ar8;b1 ch14L_p=el12_p^(el14_p&(el13_p^el12_p));b1 ch14L_n=el12_n^(((b1)!el14_p)&(el13_n^el12_n));b1 ch14R_p=er12_p;b1 ch14R_n=er13_n;b1 mj10L_p=(al10_p&al9_p)^((al10_p^al9_p)&al8_p);b1 mj10L_n=(al10_n&al9_n)^((al10_n^al9_n)&al8_n);b1 mj10R_p=(ar10_p&ar9_p)^((ar10_p^ar9_p)&ar8_p);b1 mj10R_n=(ar10_n&ar9_n)^((ar10_n^ar9_n)&ar8_n);sub_s1_u31(op->EL11_base,1,sp->s1_el14,ch14L_p^ch14L_n,_P26(ab0));sub_s1_u31(op->ER11_base,1,sp->s1_er14,ch14R_p^ch14R_n,_P26(ab1));sub_s0_u31(op->T1_11_L,1,sp->s0_al10,mj10L_p^mj10L_n,_P26(t11l));sub_s0_u31(op->T1_11_R,1,sp->s0_ar10,mj10R_p^mj10R_n,_P26(t11r));sub_s1_u31(op->c_el10,d_el13,sp->s1_el13,0,_P26(ce0l));sub_s1_u31(op->c_er10,d_er13,sp->s1_er13,0,_P26(ce0r));sub_s0_u31(op->c_t10L,d_al9,sp->s0_al9,1,_P26(ct0l));sub_s0_u31(op->c_t10R,d_ar9,sp->s0_ar9,1,_P26(ct0r));{b1 r_flip31=d_ar9^d_al9^d_t13R^d_t13L;b1 tr_6,tr_7,tr_8,tr_9,tr_10,tr_11,tr_12,tr_13,tr_14,tr_15,tr_16,tr_17,tr_18,tr_19,tr_20,tr_21,tr_22,tr_23,tr_24,tr_25,tr_26,tr_27,tr_28,tr_29,tr_30,tr_31;b1 c1p=0,c1n=0;{b1 _x=((b1)((op->rhs14>>6u)&1u)),_cp=(d_er12&(b1)!((b1)((sp->s1_er12>>6u)&1u))),_cn=(d_er12&((b1)((sp->s1_er12>>6u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_6=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>7u)&1u));tr_7=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>8u)&1u));tr_8=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>9u)&1u)),_cp=(d_al8&(b1)!((b1)((sp->s0_al8>>9u)&1u))),_cn=(d_al8&((b1)((sp->s0_al8>>9u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_9=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>10u)&1u));tr_10=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>11u)&1u));tr_11=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>12u)&1u));tr_12=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>13u)&1u));tr_13=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>14u)&1u));tr_14=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>15u)&1u));tr_15=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>16u)&1u));tr_16=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>17u)&1u));tr_17=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>18u)&1u)),_cp=(d_al8&(b1)!((b1)((sp->s0_al8>>18u)&1u))),_cn=(d_al8&((b1)((sp->s0_al8>>18u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_18=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>19u)&1u));tr_19=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>20u)&1u)),_cp=(d_er12&(b1)!((b1)((sp->s1_er12>>20u)&1u))),_cn=(d_er12&((b1)((sp->s1_er12>>20u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_20=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>21u)&1u));tr_21=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>22u)&1u));tr_22=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>23u)&1u));tr_23=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>24u)&1u));tr_24=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>25u)&1u)),_cp=(d_er12&(b1)!((b1)((sp->s1_er12>>25u)&1u))),_cn=(d_er12&((b1)((sp->s1_er12>>25u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_25=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>26u)&1u));tr_26=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>27u)&1u));tr_27=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>28u)&1u));tr_28=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}{b1 _x=((b1)((op->rhs14>>29u)&1u)),_cp=(d_al8&(b1)!((b1)((sp->s0_al8>>29u)&1u))),_cn=(d_al8&((b1)((sp->s0_al8>>29u)&1u)));b1 _p=(c1p^_cp)&(b1)!(c1n|_cn);b1 _n=(c1n^_cn)&(b1)!(c1p|_cp);tr_29=_x^_p^_n;b1 _np=(c1p&_cp)|(_p&_x);b1 _nn=(c1n&_cn)|(_n&(b1)!_x);c1p=_np;c1n=_nn;}{b1 _x=((b1)((op->rhs14>>30u)&1u));tr_30=_x^(c1p|c1n);c1p=c1p&_x;c1n=c1n&(b1)!_x;}tr_31=((b1)((op->rhs14>>31u)&1u))^c1p^c1n;b1 c2p=0,c2n=0;{b1 _x=tr_6,_cp=(d_el12&((b1)((sp->s1_el12>>6u)&1u))),_cn=(d_el12&(b1)!((b1)((sp->s1_el12>>6u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_6=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_7;g_w15_b1.r14_7=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_8;g_w15_b1.r14_8=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_9,_cp=(d_ar8&((b1)((sp->s0_ar8>>9u)&1u))),_cn=(d_ar8&(b1)!((b1)((sp->s0_ar8>>9u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_9=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_10;g_w15_b1.r14_10=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_11;g_w15_b1.r14_11=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_12;g_w15_b1.r14_12=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_13;g_w15_b1.r14_13=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_14;g_w15_b1.r14_14=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_15;g_w15_b1.r14_15=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_16;g_w15_b1.r14_16=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_17;g_w15_b1.r14_17=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_18,_cp=(d_ar8&((b1)((sp->s0_ar8>>18u)&1u))),_cn=(d_ar8&(b1)!((b1)((sp->s0_ar8>>18u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_18=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_19;g_w15_b1.r14_19=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_20,_cp=(d_el12&((b1)((sp->s1_el12>>20u)&1u))),_cn=(d_el12&(b1)!((b1)((sp->s1_el12>>20u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_20=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_21;g_w15_b1.r14_21=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_22;g_w15_b1.r14_22=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_23;g_w15_b1.r14_23=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_24;g_w15_b1.r14_24=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_25,_cp=(d_el12&((b1)((sp->s1_el12>>25u)&1u))),_cn=(d_el12&(b1)!((b1)((sp->s1_el12>>25u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_25=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_26;g_w15_b1.r14_26=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_27;g_w15_b1.r14_27=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_28;g_w15_b1.r14_28=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}{b1 _x=tr_29,_cp=(d_ar8&((b1)((sp->s0_ar8>>29u)&1u))),_cn=(d_ar8&(b1)!((b1)((sp->s0_ar8>>29u)&1u)));b1 _p=(c2p^_cp)&(b1)!(c2n|_cn);b1 _n=(c2n^_cn)&(b1)!(c2p|_cp);g_w15_b1.r14_29=_x^_p^_n;b1 _np=(c2p&_cp)|(_p&_x);b1 _nn=(c2n&_cn)|(_n&(b1)!_x);c2p=_np;c2n=_nn;}{b1 _x=tr_30;g_w15_b1.r14_30=_x^(c2p|c2n);c2p=c2p&_x;c2n=c2n&(b1)!_x;}g_w15_b1.r14_31=tr_31^c2p^c2n^r_flip31;}_LB20(cchL,op->c_ch13L)g_w15_b1.cchL_26=(b1)((hp->c_ch13L>>0u)&1u);g_w15_b1.cchL_27=(b1)((hp->c_ch13L>>1u)&1u);g_w15_b1.cchL_28=(b1)((hp->c_ch13L>>2u)&1u);g_w15_b1.cchL_29=(b1)((hp->c_ch13L>>3u)&1u);g_w15_b1.cchL_30=(b1)((hp->c_ch13L>>4u)&1u);_LB20(mchL,op->m_ch13L)g_w15_b1.mchL_26=(b1)((hp->m_ch13L>>0u)&1u);g_w15_b1.mchL_27=(b1)((hp->m_ch13L>>1u)&1u);g_w15_b1.mchL_28=(b1)((hp->m_ch13L>>2u)&1u);g_w15_b1.mchL_29=(b1)((hp->m_ch13L>>3u)&1u);g_w15_b1.mchL_30=(b1)((hp->m_ch13L>>4u)&1u);_LB20(cchR,op->c_ch13R)g_w15_b1.cchR_26=(b1)((hp->c_ch13R>>0u)&1u);g_w15_b1.cchR_27=(b1)((hp->c_ch13R>>1u)&1u);g_w15_b1.cchR_28=(b1)((hp->c_ch13R>>2u)&1u);g_w15_b1.cchR_29=(b1)((hp->c_ch13R>>3u)&1u);g_w15_b1.cchR_30=(b1)((hp->c_ch13R>>4u)&1u);_LB20(mchR,op->m_ch13R)g_w15_b1.mchR_26=(b1)((hp->m_ch13R>>0u)&1u);g_w15_b1.mchR_27=(b1)((hp->m_ch13R>>1u)&1u);g_w15_b1.mchR_28=(b1)((hp->m_ch13R>>2u)&1u);g_w15_b1.mchR_29=(b1)((hp->m_ch13R>>3u)&1u);g_w15_b1.mchR_30=(b1)((hp->m_ch13R>>4u)&1u);_LB20(cmL,op->c_m98L)g_w15_b1.cmL_26=(b1)((hp->c_m98L>>0u)&1u);g_w15_b1.cmL_27=(b1)((hp->c_m98L>>1u)&1u);g_w15_b1.cmL_28=(b1)((hp->c_m98L>>2u)&1u);g_w15_b1.cmL_29=(b1)((hp->c_m98L>>3u)&1u);g_w15_b1.cmL_30=(b1)((hp->c_m98L>>4u)&1u);_LB20(xmL,op->x_m98L)g_w15_b1.xmL_26=(b1)((hp->x_m98L>>0u)&1u);g_w15_b1.xmL_27=(b1)((hp->x_m98L>>1u)&1u);g_w15_b1.xmL_28=(b1)((hp->x_m98L>>2u)&1u);g_w15_b1.xmL_29=(b1)((hp->x_m98L>>3u)&1u);g_w15_b1.xmL_30=(b1)((hp->x_m98L>>4u)&1u);_LB20(cmR,op->c_m98R)g_w15_b1.cmR_26=(b1)((hp->c_m98R>>0u)&1u);g_w15_b1.cmR_27=(b1)((hp->c_m98R>>1u)&1u);g_w15_b1.cmR_28=(b1)((hp->c_m98R>>2u)&1u);g_w15_b1.cmR_29=(b1)((hp->c_m98R>>3u)&1u);g_w15_b1.cmR_30=(b1)((hp->c_m98R>>4u)&1u);_LB20(xmR,op->x_m98R)g_w15_b1.xmR_26=(b1)((hp->x_m98R>>0u)&1u);g_w15_b1.xmR_27=(b1)((hp->x_m98R>>1u)&1u);g_w15_b1.xmR_28=(b1)((hp->x_m98R>>2u)&1u);g_w15_b1.xmR_29=(b1)((hp->x_m98R>>3u)&1u);g_w15_b1.xmR_30=(b1)((hp->x_m98R>>4u)&1u);_LB20(ar8,op->AR8)g_w15_b1.ar8_26=(b1)((hp->AR8>>0u)&1u);g_w15_b1.ar8_27=(b1)((hp->AR8>>1u)&1u);g_w15_b1.ar8_28=(b1)((hp->AR8>>2u)&1u);g_w15_b1.ar8_29=(b1)((hp->AR8>>3u)&1u);g_w15_b1.ar8_30=(b1)((hp->AR8>>4u)&1u);_LB20(al8,op->AL8)g_w15_b1.al8_26=(b1)((hp->AL8>>0u)&1u);g_w15_b1.al8_27=(b1)((hp->AL8>>1u)&1u);g_w15_b1.al8_28=(b1)((hp->AL8>>2u)&1u);g_w15_b1.al8_29=(b1)((hp->AL8>>3u)&1u);g_w15_b1.al8_30=(b1)((hp->AL8>>4u)&1u);_LB20(er12,op->ER12)g_w15_b1.er12_26=(b1)((hp->ER12>>0u)&1u);g_w15_b1.er12_27=(b1)((hp->ER12>>1u)&1u);g_w15_b1.er12_28=(b1)((hp->ER12>>2u)&1u);g_w15_b1.er12_29=(b1)((hp->ER12>>3u)&1u);g_w15_b1.er12_30=(b1)((hp->ER12>>4u)&1u);_LB20(el12,op->EL12)g_w15_b1.el12_26=(b1)((hp->EL12>>0u)&1u);g_w15_b1.el12_27=(b1)((hp->EL12>>1u)&1u);g_w15_b1.el12_28=(b1)((hp->EL12>>2u)&1u);g_w15_b1.el12_29=(b1)((hp->EL12>>3u)&1u);g_w15_b1.el12_30=(b1)((hp->EL12>>4u)&1u);_LB20(dba1,op->dba1)g_w15_b1.dba1_26=(b1)((hp->dba1>>0u)&1u);g_w15_b1.dba1_27=(b1)((hp->dba1>>1u)&1u);g_w15_b1.dba1_28=(b1)((hp->dba1>>2u)&1u);g_w15_b1.dba1_29=(b1)((hp->dba1>>3u)&1u);g_w15_b1.dba1_30=(b1)((hp->dba1>>4u)&1u);_LB20(dba2,op->dba2)g_w15_b1.dba2_26=(b1)((hp->dba2>>0u)&1u);g_w15_b1.dba2_27=(b1)((hp->dba2>>1u)&1u);g_w15_b1.dba2_28=(b1)((hp->dba2>>2u)&1u);g_w15_b1.dba2_29=(b1)((hp->dba2>>3u)&1u);g_w15_b1.dba2_30=(b1)((hp->dba2>>4u)&1u);_LB20(uc,op->u_const)g_w15_b1.uc_26=(b1)((hp->u_const>>0u)&1u);g_w15_b1.uc_27=(b1)((hp->u_const>>1u)&1u);g_w15_b1.uc_28=(b1)((hp->u_const>>2u)&1u);g_w15_b1.uc_29=(b1)((hp->u_const>>3u)&1u);g_w15_b1.uc_30=(b1)((hp->u_const>>4u)&1u);_LB20(odw,op->outer_dw)g_w15_b1.odw_26=(b1)((hp->outer_dw>>0u)&1u);g_w15_b1.odw_27=(b1)((hp->outer_dw>>1u)&1u);g_w15_b1.odw_28=(b1)((hp->outer_dw>>2u)&1u);g_w15_b1.odw_29=(b1)((hp->outer_dw>>3u)&1u);g_w15_b1.odw_30=(b1)((hp->outer_dw>>4u)&1u);g_w15_b1.cchL_31=el13_n&el12_n;g_w15_b1.mchL_31=(b1)!el13_n;g_w15_b1.cchR_31=er13_n&er12_n;g_w15_b1.mchR_31=(b1)!er13_n;g_w15_b1.cmL_31=al9_n&al8_n;g_w15_b1.xmL_31=al9_n^al8_n;g_w15_b1.cmR_31=ar9_n&ar8_n;g_w15_b1.xmR_31=ar9_n^ar8_n;g_w15_b1.ar8_31=ar8_n;g_w15_b1.al8_31=al8_n;g_w15_b1.er12_31=er12_n;g_w15_b1.el12_31=el12_n;b1 dba1_31=g_w15_b1.mchR_31^g_w15_b1.xmR_31;b1 dba2_31=g_w15_b1.mchL_31^g_w15_b1.xmL_31;b1 uc_31=ar8_n^al8_n^er12_n^el12_n;g_w15_b1.dba1_31=dba1_31;g_w15_b1.dba2_31=dba2_31;g_w15_b1.uc_31=uc_31;g_w15_b1.odw_31=uc_31^dba1_31^dba2_31^(ar8_n&dba1_31)^(al8_n&dba2_31)^(((b1)!er12_n)&g_w15_b1.mchR_31)^(((b1)!el12_n)&g_w15_b1.mchL_31);g_u31_hbits=(u16)((u32)g_w15_b1.cchL_31|((u32)g_w15_b1.mchL_31<<1u)|((u32)g_w15_b1.cchR_31<<2u)|((u32)g_w15_b1.mchR_31<<3u)|((u32)g_w15_b1.cmL_31<<4u)|((u32)g_w15_b1.xmL_31<<5u)|((u32)g_w15_b1.cmR_31<<6u)|((u32)g_w15_b1.xmR_31<<7u)|((u32)ar8_n<<8u)|((u32)al8_n<<9u)|((u32)er12_n<<10u)|((u32)el12_n<<11u));{u32 _r0=(op->rhs14&0x3Fu)|_PK26(r14);g_r14_0=_r0;}}static u4_ctx_t g_p1_u4_ctx;LOCAL_NOINLINE void fam0_hoist_eo_base(void){
const u32 M26=0x03FFFFFFu;const w15_outer_t*ol=&g_p1_o_lv[4];const w15_hi6_t*hl=&g_p1_h_lv[4];const w15_outer_t*o0=&g_p1_u4_ctx.o0;
if(!g_cur_is_u31){
g_cur_eo_base.EL11_base=ol->EL11_base;g_cur_eo_base.ER11_base=ol->ER11_base;
g_cur_eo_base.T1_11_L=ol->T1_11_L;g_cur_eo_base.T1_11_R=ol->T1_11_R;g_cur_eo_base.c_el10=ol->c_el10;g_cur_eo_base.c_er10=ol->c_er10;g_cur_eo_base.c_t10L=ol->c_t10L;g_cur_eo_base.c_t10R=ol->c_t10R;g_cur_eo_base.c_ch13L=(o0->c_ch13L&M26)|((u32)hl->c_ch13L<<26u);g_cur_eo_base.m_ch13L=(o0->m_ch13L&M26)|((u32)hl->m_ch13L<<26u);g_cur_eo_base.c_ch13R=(o0->c_ch13R&M26)|((u32)hl->c_ch13R<<26u);g_cur_eo_base.m_ch13R=(o0->m_ch13R&M26)|((u32)hl->m_ch13R<<26u);g_cur_eo_base.c_m98L=(o0->c_m98L&M26)|((u32)hl->c_m98L<<26u);g_cur_eo_base.x_m98L=(o0->x_m98L&M26)|((u32)hl->x_m98L<<26u);g_cur_eo_base.c_m98R=(o0->c_m98R&M26)|((u32)hl->c_m98R<<26u);g_cur_eo_base.x_m98R=(o0->x_m98R&M26)|((u32)hl->x_m98R<<26u);g_cur_eo_base.AR8=(o0->AR8&M26)|((u32)hl->AR8<<26u);g_cur_eo_base.AL8=(o0->AL8&M26)|((u32)hl->AL8<<26u);g_cur_eo_base.ER12=(o0->ER12&M26)|((u32)hl->ER12<<26u);
g_cur_eo_base.EL12=(o0->EL12&M26)|((u32)hl->EL12<<26u);}else{const u32 M5=0x1Fu;u32 hb=(u32)g_u31_hbits;g_cur_eo_base.EL11_base=pack_w15_u31_ab0(ol->EL11_base);g_cur_eo_base.ER11_base=pack_w15_u31_ab1(ol->ER11_base);g_cur_eo_base.T1_11_L=pack_w15_u31_t11l(ol->T1_11_L);g_cur_eo_base.T1_11_R=pack_w15_u31_t11r(ol->T1_11_R);g_cur_eo_base.c_el10=pack_w15_u31_ce0l(ol->c_el10);g_cur_eo_base.c_er10=pack_w15_u31_ce0r(ol->c_er10);g_cur_eo_base.c_t10L=pack_w15_u31_ct0l(ol->c_t10L);g_cur_eo_base.c_t10R=pack_w15_u31_ct0r(ol->c_t10R);g_cur_eo_base.c_ch13L=(o0->c_ch13L&M26)|(((u32)hl->c_ch13L&M5)<<26u)|(((hb>>0u)&1u)<<31u);g_cur_eo_base.m_ch13L=(o0->m_ch13L&M26)|(((u32)hl->m_ch13L&M5)<<26u)|(((hb>>1u)&1u)<<31u);g_cur_eo_base.c_ch13R=(o0->c_ch13R&M26)|(((u32)hl->c_ch13R&M5)<<26u)|(((hb>>2u)&1u)<<31u);g_cur_eo_base.m_ch13R=(o0->m_ch13R&M26)|(((u32)hl->m_ch13R&M5)<<26u)|(((hb>>3u)&1u)<<31u);
g_cur_eo_base.c_m98L=(o0->c_m98L&M26)|(((u32)hl->c_m98L&M5)<<26u)|(((hb>>4u)&1u)<<31u);g_cur_eo_base.x_m98L=(o0->x_m98L&M26)|(((u32)hl->x_m98L&M5)<<26u)|(((hb>>5u)&1u)<<31u);g_cur_eo_base.c_m98R=(o0->c_m98R&M26)|(((u32)hl->c_m98R&M5)<<26u)|(((hb>>6u)&1u)<<31u);g_cur_eo_base.x_m98R=(o0->x_m98R&M26)|(((u32)hl->x_m98R&M5)<<26u)|(((hb>>7u)&1u)<<31u);g_cur_eo_base.AR8=(o0->AR8&M26)|(((u32)hl->AR8&M5)<<26u)|(((hb>>8u)&1u)<<31u);g_cur_eo_base.AL8=(o0->AL8&M26)|(((u32)hl->AL8&M5)<<26u)|(((hb>>9u)&1u)<<31u);g_cur_eo_base.ER12=(o0->ER12&M26)|(((u32)hl->ER12&M5)<<26u)|(((hb>>10u)&1u)<<31u);g_cur_eo_base.EL12=(o0->EL12&M26)|(((u32)hl->EL12&M5)<<26u)|(((hb>>11u)&1u)<<31u);}g_cur_eo_base.dba1=0u;g_cur_eo_base.dba2=0u;g_cur_eo_base.u_const=0u;g_cur_eo_base.outer_dw=0u;}
LOCAL_NOINLINE void p1_run_u4_tree(u4_ctx_t*ctx,u32*blk_eq14){g_p1_o_lv[0]=ctx->o0;g_p1_h_lv[0]=ctx->h0;g_p1_s_lv[0]=ctx->s0;g_cur_t4=ctx->t4;g_p1_eq14_blk=*blk_eq14;g_p1_f14_oi=0u;g_p1_dfs_oi=0u;g_p1_ovf_flag=0u;for(u32 uw=0u;uw<16u&&!g_p1_full;uw++){if(uw==0u){g_p1_o_lv[4]=ctx->o0;g_p1_h_lv[4]=ctx->h0;g_p1_s_lv[4]=ctx->s0;}else u4_eval_hi6(ctx,uw,&g_p1_o_lv[4],&g_p1_h_lv[4],&g_p1_s_lv[4]);g_w15_o=g_p1_o_lv[4];g_w15_h=g_p1_h_lv[4];for(u32 u4=0u;u4<2u&&!g_p1_full;u4++){g_p1_eq14_oi=0u;g_p1_f14_oi=0u;g_p1_dfs_oi=0u;g_cur_uw=uw|(u4<<4u);g_cur_is_u31=(b1)u4;if(u4==0u)w15_b1_load(&g_p1_o_lv[4],&g_p1_h_lv[4]);else u4_eval_u31(ctx,&g_p1_o_lv[4],&g_p1_h_lv[4],&g_p1_s_lv[4]);g_cur_b2=0;g_cur_u4=0;g_cur_u5=0;g_cur_id0=0;g_cur_c9=0;g_cur_sg=0;g_cur_m1=0;g_cur_k=0;set_r14_bits_6_31(g_r14_0);p1_w15_flat();}}*blk_eq14=g_p1_eq14_blk;}LOCAL_NOINLINE u32 phase1_run_window(void){const u32 A17=RING_CA+RING_W17_REF,E17=RING_CE+RING_W17_REF;const u32 KW17L=SHA256_K41[17]+RING_W17_REF,KW17R=SHA256_K41[17]+(RING_W17_REF+B31_DK);const u32 KW16L=SHA256_K41[16]+RING_W16_L,KW16R=SHA256_K41[16]+(RING_W16_L+RING_DW16);g_p1_nf13=0u;g_p1_full=0;g_win_n_eq11=0u;g_win_n_r10=0u;g_win_n_s3=0u;g_win_n_r6=0u;for(u32 blk=0u;blk<P1_WIN_BLOCKS&&!g_p1_full;blk++){u32 blk_eq14=0u;g_p1_f14_blk=0u;g_win_it_rem=P1_CAP_DFS_BLK;for(u32 oi=0u;oi<P1_OI_PER_BLK&&!g_p1_full&&blk_eq14<P1_CAP_EQ14_BLK;oi++){u32 t4=0u;krey32_draw_128_stream();g_cur_kz0=g_kz0;g_cur_kz1=g_kz1;g_cur_kz2=g_kz2;g_cur_kz3=g_kz3;u32 u0,u1,u2,u3,u4_base,u5;p1_unpack_outer_kz(g_kz0,g_kz1,g_kz2,g_kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);u32 A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);u32 d_base=u1&~(CORE_M_A19|CG_MASK_U1);u32 AL15=d_base|CORE_A1_19|CG_VAL_U1,AR15=d_base|CORE_A2_19|CG_VAL_U1;u32 g_base=u2&~(CORE_M_E20|CG_MASK_U2);u32 EL16=g_base|CORE_E1_20|CG_VAL_U2,ER16=g_base|CORE_E2_20|CG_VAL_U2;u32 h_base=u3&~(CORE_M_E19|CG_MASK_U3);u32 EL15=h_base|CORE_E1_19|CG_VAL_U3,ER15=h_base|CORE_E2_19|CG_VAL_U3;u32 AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;u32 a17s=A17-S0(A16);u32 T1_17_L=a17s-MAJ(A16,AL15,AL14),T1_17_R=a17s-MAJ(A16,AR15,AR14);u32 AL13=E17-T1_17_L,AR13=E17-T1_17_R;u32 T1_16_L=A16-(S0(AL15)+MAJ(AL15,AL14,AL13));u32 T1_16_R=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 T1_15_L=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12));u32 T1_15_R=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u4_ctx_t*ctx_p=&g_p1_u4_ctx;ctx_p->c_el13=T1_17_L-S1(EL16)-KW17L;ctx_p->c_er13=T1_17_R-S1(ER16)-KW17R;ctx_p->c_el12=T1_16_L-S1(EL15)-KW16L;ctx_p->c_er12=T1_16_R-S1(ER15)-KW16R;ctx_p->T1_14_L=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11));ctx_p->T1_14_R=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));ctx_p->c_el11b=T1_15_L-SHA256_K41[15];ctx_p->c_er11b=T1_15_R-(SHA256_K41[15]+RING_DW15);ctx_p->EL16=EL16;ctx_p->ER16=ER16;ctx_p->EL15=EL15;ctx_p->ER15=ER15;ctx_p->AL13=AL13;ctx_p->AR13=AR13;ctx_p->AL12=AL12;ctx_p->AR12=AR12;ctx_p->AL11=AL11;ctx_p->AR11=AR11;ctx_p->AL14=AL14;ctx_p->AR14=AR14;ctx_p->u4_clr=u4_base&~(CG_MASK_U4|CORE_E1_20|0xbc000000u);ctx_p->t4=t4;u4_eval_full_0(ctx_p);p1_run_u4_tree(ctx_p,&blk_eq14);}}for(u32 si=0u;si<g_p1_nf13;si++){g_surv_f13=g_surv_f13_arr[si];krey32_draw_128(g_coin4^g_surv_f13.kz0,g_coin5^g_surv_f13.kz1,g_coin6^g_surv_f13.kz2,g_coin7^g_surv_f13.kz3^((u32)g_surv_f13.uw<<20u)^((u32)g_surv_f13.d13_id<<8u)^0x42690001u);g_surv_f13.t4=g_kz0;R41_F14_CLOSE_HOOK(g_surv_f13);if(phase1_close_f13_survivor())return 1u;}return 0u;}ALWAYS_INLINE void p1_push_f13_surv(f14_stream_ctx_t*st,u32 w14,u32 w13,u8 d12_id){u16 _full_id=(u16)(((u32)d12_id<<8u)|(u32)st->d13_id);
#if R41_USE_BATCHER
(void)_full_id;
#endif
(void)_full_id;if(st->n_f13<P1_CAP_F13){f13_surv_t sv;sv.AL9=st->AL9;sv.AR9=st->AR9;sv.AL8=st->AL8;sv.AR8=st->AR8;sv.AL7=st->AL7;sv.AR7=st->AR7;sv.EL12=st->EL12;sv.ER12=st->ER12;sv.EL11=st->EL11;sv.ER11=st->ER11;sv.T1_13_L=st->T1_13_L;sv.T1_13_R=st->T1_13_R;sv.T1_12_L=st->T1_12_L;sv.T1_12_R=st->T1_12_R;sv.T1_11_L=st->T1_11_L;sv.T1_11_R=st->T1_11_R;sv.T1_10_L=st->T1_10_L;sv.T1_10_R=st->T1_10_R;sv.T1_9_Lb=st->fT1_9_Lb;sv.T1_9_Rb=st->fT1_9_Rb;sv.CE9_Lb=st->fCE9_Lb;sv.CE9_Rb=st->fCE9_Rb;sv.EL10_b=st->EL10_b;sv.ER10_b=st->ER10_b;sv.w15=st->w15;sv.w14=w14;sv.w13=w13;sv.t4=st->t4;sv.kz0=g_cur_kz0;sv.kz1=g_cur_kz1;sv.kz2=g_cur_kz2;sv.kz3=g_cur_kz3;sv.s_ctr0=g_cur_s_ctr0;sv.s_ctr1=g_cur_s_ctr1;sv.s_ctr2=g_cur_s_ctr2;sv.s_age=(u16)g_cur_s_age;sv.uw=(u8)st->uw;sv.d13_id=_full_id;g_surv_f13_arr[st->n_f13++]=sv;}}
#if R41_D12_4X
LOCAL_NOINLINE void p1_check_w14_f13(u32 w14){f14_stream_ctx_t*st=&g_f14_st;if(st->n_f13>=P1_CAP_F13||st->n_f14>=P1_CAP_F14_BLK||st->n_f14_oi>=P1_CAP_F14_OUTER)return;u32 is_p=(st->d13_id>>2u)&1u;if(!st->lazy_ok){w15_outer_t eo_tmp;u4_rebuild_full_eq14(&g_p1_u4_ctx,st->uw,&eo_tmp,&st->AL9,&st->AR9,&st->T1_13_L,&st->T1_13_R,&st->T1_12_L,&st->T1_12_R);st->fT1_9_Lb=st->AL9-S0(st->AL8);st->fT1_9_Rb=st->AR9-S0(st->AR8);st->fCE9_Lb=st->T1_13_L-S1(st->EL12)-SHA256_K41[13];st->fCE9_Rb=st->T1_13_R-S1(st->ER12)-SHA256_K41[13];st->rhs13=((st->AR8-st->AL8)-(S0(st->AR7)-S0(st->AL7)))-((st->T1_12_R-st->T1_12_L)-(S1(st->ER11)-S1(st->EL11))-(is_p?alg_dw12(6u):alg_dw12(2u)));st->lazy_ok=1;}st->n_f14++;st->n_f14_oi++;u32 EL10=st->EL10_b-w14,ER10=st->ER10_b-w14;u32 AL6=EL10-st->T1_10_L,AR6=ER10-st->T1_10_R;u32 T1_9_L=st->fT1_9_Lb-MAJ(st->AL8,st->AL7,AL6),T1_9_R=st->fT1_9_Rb-MAJ(st->AR8,st->AR7,AR6);u32 CE9_L=st->fCE9_Lb-CH(st->EL12,st->EL11,EL10),CE9_R=st->fCE9_Rb-CH(st->ER12,st->ER11,ER10);u32 fca1=CE9_R-T1_9_R-st->dw13,fca2=CE9_L-T1_9_L;u32 fce1=CE9_R-st->dw13,fce2=CE9_L;u32 mar_b=st->AR7&AR6,mar_x=st->AR7^AR6;u32 mal_b=st->AL7&AL6,mal_x=st->AL7^AL6;u32 cer_b=st->ER11&ER10,cer_e=~st->ER11;u32 cel_b=st->EL11&EL10,cel_e=~st->EL11;u32 is_b2=((st->d13_id>>3u)^(st->d13_id>>4u))&1u;u32 sh_a=st->lo11_sh;u32 sh_b=(((st->f13_base^g_pre_f13_grp_dx)^(is_b2?4u:0u))-g_pre_f13_b0)&0x7FFu;u32 _lo_ab=bool_chk_f13_lo11_8pfx_ab2(fca1-sh_a,fca2-sh_a,fce1-sh_a,fce2-sh_a,fca1-sh_b,fca2-sh_b,fce1-sh_b,fce2-sh_b,mar_b,mar_x,mal_b,mal_x,cer_b,cer_e,cel_b,cel_e,st->rhs13,(b1)is_b2);b1 ok_a=(b1)(_lo_ab&1u),ok_b=(b1)((_lo_ab>>1u)&1u);if(!(ok_a|ok_b))return;u32 r2=st->rhs13;u32 r_a0=r2,r_b0=r2+(alg_dw12(is_p?6u:2u)-alg_dw12(is_p?4u:0u));u32 r_a1=r2+(alg_dw12(is_p?6u:2u)-alg_dw12(is_p?5u:1u)),r_b1=r2+(alg_dw12(is_p?6u:2u)-alg_dw12(is_p?7u:3u));const u32 gv[4]={F13_GRAY_G0,F13_GRAY_G1,F13_GRAY_G2,F13_GRAY_G3};for(u32 grp=0u;grp<2u;grp++){if(grp==0u?!ok_a:!ok_b)continue;u32 wb=grp?(st->f13_base^g_pre_f13_grp_dx):st->f13_base;u32 ra=grp?r_a1:r_a0,rb=grp?r_b1:r_b0;u8 ida=(u8)(is_p?(grp?5u:6u):(grp?1u:2u)),idb=(u8)(is_p?(grp?7u:4u):(grp?3u:0u));u32 xmid=g_pre_f13_xmid,xhi=(is_p^grp)?g_pre_f13_xhi_p:g_pre_f13_xhi_n;for(u32 idx=0u;idx<16u;idx++){u32 w0=wb;for(u32 b=0u;b<4u;b++)if((idx>>b)&1u)w0^=gv[b];u32 w1=w0^xmid,w2=w0^xhi;u32 mR,mL,cR,cL,lhs;mR=mar_b^(mar_x&(fca1-w0));mL=mal_b^(mal_x&(fca2-w0));cR=cer_b^(cer_e&(fce1-w0));cL=cel_b^(cel_e&(fce2-w0));lhs=(mR+cL)-(mL+cR);if(lhs==ra)p1_push_f13_surv(st,w14,w0,ida);if(lhs==rb)p1_push_f13_surv(st,w14,w0,idb);mR=mar_b^(mar_x&(fca1-w1));mL=mal_b^(mal_x&(fca2-w1));cR=cer_b^(cer_e&(fce1-w1));cL=cel_b^(cel_e&(fce2-w1));lhs=(mR+cL)-(mL+cR);if(lhs==ra)p1_push_f13_surv(st,w14,w1,ida);if(lhs==rb)p1_push_f13_surv(st,w14,w1,idb);mR=mar_b^(mar_x&(fca1-w2));mL=mal_b^(mal_x&(fca2-w2));cR=cer_b^(cer_e&(fce1-w2));cL=cel_b^(cel_e&(fce2-w2));lhs=(mR+cL)-(mL+cR);if(lhs==rb)p1_push_f13_surv(st,w14,w2,idb);}}}
#endif
LOCAL_NOINLINE u32 p1_process_eq14_hit(u32 w15,u32 t4,u32 sh_mask){R41_P1_W15_EQ14_HOOK(w15,sh_mask);u32 _id=sh_mask&31u,_mid=(u32)g_cur_d14_id&7u;u32 _dw13=cur_dw13_k(_id);u32 _f13_base=cur_f13_base_k(_id);u32 _lo11_sh=((_f13_base^(((_id>>3u)^(_id>>4u))&1u?4u:0u))-g_pre_f13_b0)&0x7FFu;const w15_outer_t*eo=&g_cur_eo_base;u32 c_er10=alg_fam0_ce0r_w(eo->c_er10,_mid);u32 rhs14=alg_fam0_r14_w(_id,_mid);u32 EL11=eo->EL11_base-w15,ER11=eo->ER11_base-w15;u32 EL10_b=eo->c_el10-(eo->c_ch13L^(eo->m_ch13L&EL11));u32 ER10_b=c_er10-(eo->c_ch13R^(eo->m_ch13R&ER11));u32 AL7=EL11-eo->T1_11_L,AR7=ER11-eo->T1_11_R;u32 T1_10_L=eo->c_t10L-(eo->c_m98L^(eo->x_m98L&AL7));u32 T1_10_R=eo->c_t10R-(eo->c_m98R^(eo->x_m98R&AR7));u32 EL10_bm=EL10_b+1u,ER10_bm=ER10_b+1u;u32 blk_rem=(g_p1_f14_blk<P1_CAP_F14_BLK)?(P1_CAP_F14_BLK-g_p1_f14_blk):0u;
u32 oi_rem=(g_p1_f14_oi<P1_CAP_F14_OUTER)?(P1_CAP_F14_OUTER-g_p1_f14_oi):0u;u32 r14_cap=(blk_rem<oi_rem)?blk_rem:oi_rem;
if(P1_OUT_CAP_R14<r14_cap)r14_cap=P1_OUT_CAP_R14;
if(r14_cap!=0u&&g_p1_nf13<P1_CAP_F13){
f14_stream_ctx_t*st=&g_f14_st;
st->AL8=eo->AL8;st->AR8=eo->AR8;st->AL7=AL7;st->AR7=AR7;st->EL12=eo->EL12;st->ER12=eo->ER12;st->EL11=EL11;st->ER11=ER11;st->T1_11_L=eo->T1_11_L;st->T1_11_R=eo->T1_11_R;st->T1_10_L=T1_10_L;st->T1_10_R=T1_10_R;st->EL10_b=EL10_b;st->ER10_b=ER10_b;st->w15=w15;st->t4=t4;st->dw13=_dw13;st->f13_base=_f13_base;st->lo11_sh=_lo11_sh;st->n_f13=g_p1_nf13;st->n_f14=g_p1_f14_blk;st->n_f14_oi=g_p1_f14_oi;st->cap_rem=r14_cap;st->uw=g_cur_uw;st->lazy_ok=0;st->d13_id=(u16)((_mid<<5u)|_id);lsbeq_t eq14_not={eo->AR8,AR7,eo->AL8,AL7,eo->ER12,ER11,eo->EL12,EL11,ER10_bm-T1_10_R,EL10_bm-T1_10_L,ER10_bm,EL10_bm,rhs14};(void)extract_f14_b1_7s(eq14_not,0u,r14_cap);g_p1_f14_oi=st->n_f14_oi;g_p1_f14_blk=st->n_f14;g_p1_nf13=st->n_f13;g_p1_full=(b1)(st->n_f13>=P1_CAP_F13);}return g_p1_nf13;}typedef struct{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8;}lo9_t;ALWAYS_INLINE u32 v4_add_top6_q26(u32 base,u32 q){u32 lo=base&0x03FFFFFFu;
b1 a0=_B(base,26),b0=_B(q,0);b1 s0=(b1)(a0^b0),c=(b1)(a0&b0);b1 a1=_B(base,27),b1x=_B(q,1),t1=(b1)(a1^b1x);b1 s1=(b1)(t1^c);c=(b1)((a1&b1x)|(t1&c));b1 a2=_B(base,28),b2x=_B(q,2),t2=(b1)(a2^b2x);b1 s2=(b1)(t2^c);c=(b1)((a2&b2x)|(t2&c));b1 a3=_B(base,29),b3x=_B(q,3),t3=(b1)(a3^b3x);b1 s3=(b1)(t3^c);c=(b1)((a3&b3x)|(t3&c));b1 a4=_B(base,30),b4x=_B(q,4),t4=(b1)(a4^b4x);b1 s4=(b1)(t4^c);c=(b1)((a4&b4x)|(t4&c));b1 s5=(b1)((_B(base,31)^_B(q,5))^c);return lo|((u32)s0<<26u)|((u32)s1<<27u)|((u32)s2<<28u)|((u32)s3<<29u)|((u32)s4<<30u)|((u32)s5<<31u);}ALWAYS_INLINE u32 v4_s1_q26(u32 q26){return(q26>>17u)^(q26>>19u)^(q26>>10u);}ALWAYS_INLINE u32 v4_s0_q26(u32 q26){return((q26>>7u)^(q26>>18u)^(q26>>3u));}ALWAYS_INLINE u32 v4_csa_t1_const(u32 h,u32 s1e,u32 ch,u32 w,u32 kv){u32 s0=ch^w^kv;u32 c0=(((ch&w)&(~kv))|((ch|w)&kv))<<1u;u32 t1x=h^s1e;u32 s1=t1x^s0;u32 c1=((h&s1e)|(t1x&s0))<<1u;u32 t2x=s1^c0;
u32 s2=t2x^c1;u32 c2=((s1&c0)|(t2x&c1))<<1u;return s2+c2;}ALWAYS_INLINE u32 v4_csa_t1_w0_const(u32 h,u32 s1e,u32 ch,u32 kv){u32 s0=h^s1e^kv;u32 c0=(((h&s1e)&(~kv))|((h|s1e)&kv))<<1u;u32 t1x=ch^s0;u32 s1=t1x^c0;u32 c1=((ch&s0)|(t1x&c0))<<1u;return s1+c1;}LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){(void)phase1_run_window();lo++;if(lo==0ULL)hi++;}
if(g_ncores==0u)return 0u;
#if R41_USE_BATCHER
phase1_sort_cores();
#else
bloom_ht_build_from_cores();
#endif
return 1u;}
#if R41_USE_BATCHER
LOCAL_NOINLINE u32 p1_setup_replay_outer(u32 ctr0,u32 ctr1,u32 ctr2,u16 age,u32 target_a40){krey32_t ks=krey32_init_val(g_coin0,g_coin1,g_coin2,g_coin3,g_coin4^ctr0,g_coin5^ctr1,g_coin6^ctr2,g_coin7);u32 kz0=0u,kz1=0u,kz2=0u,kz3=0u;
for(u32 st=0u;st<=(u32)age;st++){
kz0=krey32_step(&ks);kz1=krey32_step(&ks);
kz2=krey32_step(&ks);kz3=krey32_step(&ks);}const u32 A17=RING_CA+RING_W17_REF,E17=RING_CE+RING_W17_REF;const u32 KW17L=SHA256_K41[17]+RING_W17_REF,KW17R=SHA256_K41[17]+(RING_W17_REF+B31_DK);const u32 KW16L=SHA256_K41[16]+RING_W16_L,KW16R=SHA256_K41[16]+(RING_W16_L+RING_DW16);u32 u0,u1,u2,u3,u4_base,u5;p1_unpack_outer_kz(kz0,kz1,kz2,kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);u32 A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);u32 d_base=u1&~(CORE_M_A19|CG_MASK_U1);u32 AL15=d_base|CORE_A1_19|CG_VAL_U1,AR15=d_base|CORE_A2_19|CG_VAL_U1;u32 g_base=u2&~(CORE_M_E20|CG_MASK_U2);u32 EL16=g_base|CORE_E1_20|CG_VAL_U2,ER16=g_base|CORE_E2_20|CG_VAL_U2;u32 h_base=u3&~(CORE_M_E19|CG_MASK_U3);u32 EL15=h_base|CORE_E1_19|CG_VAL_U3,ER15=h_base|CORE_E2_19|CG_VAL_U3;u32 AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;u32 a17s=A17-S0(A16);u32 T1_17_L=a17s-MAJ(A16,AL15,AL14),T1_17_R=a17s-MAJ(A16,AR15,AR14);
u32 AL13=E17-T1_17_L,AR13=E17-T1_17_R;u32 T1_16_L=A16-(S0(AL15)+MAJ(AL15,AL14,AL13)),T1_16_R=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 T1_15_L=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12)),T1_15_R=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u4_ctx_t*cp=&g_p1_u4_ctx;cp->c_el13=T1_17_L-S1(EL16)-KW17L;cp->c_er13=T1_17_R-S1(ER16)-KW17R;cp->c_el12=T1_16_L-S1(EL15)-KW16L;cp->c_er12=T1_16_R-S1(ER15)-KW16R;cp->T1_14_L=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11));cp->T1_14_R=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));cp->c_el11b=T1_15_L-SHA256_K41[15];cp->c_er11b=T1_15_R-(SHA256_K41[15]+RING_DW15);cp->EL16=EL16;cp->ER16=ER16;cp->EL15=EL15;cp->ER15=ER15;cp->AL13=AL13;cp->AR13=AR13;cp->AL12=AL12;cp->AR12=AR12;cp->AL11=AL11;cp->AR11=AR11;cp->AL14=AL14;cp->AR14=AR14;cp->u4_clr=u4_base&~(CG_MASK_U4|CORE_E1_20|0xbc000000u);cp->t4=0u;u4_eval_full_0(cp);
g_p1_o_lv[0]=cp->o0;g_p1_h_lv[0]=cp->h0;g_p1_s_lv[0]=cp->s0;g_cur_kz0=kz0;g_cur_kz1=kz1;g_cur_kz2=kz2;g_cur_kz3=kz3;g_cur_s_ctr0=ctr0;g_cur_s_ctr1=ctr1;g_cur_s_ctr2=ctr2;g_cur_s_age=(u32)age;g_replay_mode=1u;g_replay_got=0u;g_replay_target_a40=target_a40;
for(u32 uw=0u;uw<32u&&!g_replay_got;uw++){
u32 uw_lo=uw&15u,uw_hi=(uw>>4u)&1u;
if(uw_lo==0u){g_p1_o_lv[4]=cp->o0;g_p1_h_lv[4]=cp->h0;g_p1_s_lv[4]=cp->s0;}
else u4_eval_hi6(cp,uw_lo,&g_p1_o_lv[4],&g_p1_h_lv[4],&g_p1_s_lv[4]);
g_w15_o=g_p1_o_lv[4];g_w15_h=g_p1_h_lv[4];
g_cur_uw=uw;g_cur_is_u31=(b1)uw_hi;g_cur_t4=0u;
if(uw_hi==0u)w15_b1_load(&g_p1_o_lv[4],&g_p1_h_lv[4]);
else u4_eval_u31(cp,&g_p1_o_lv[4],&g_p1_h_lv[4],&g_p1_s_lv[4]);
g_cur_b2=0;g_cur_u4=0;g_cur_u5=0;g_cur_id0=0;g_cur_c9=0;g_cur_sg=0;g_cur_m1=0;g_cur_k=0;set_r14_bits_6_31(g_r14_0);
g_p1_nf13=0u;g_p1_full=0;g_p1_eq14_blk=0u;g_p1_eq14_oi=0u;g_p1_f14_blk=0u;g_p1_f14_oi=0u;g_p1_dfs_oi=0u;g_p1_ovf_flag=0u;g_win_it_rem=P1_CAP_DFS_BLK;g_win_n_eq11=0u;g_win_n_r10=0u;g_win_n_s3=0u;g_win_n_r6=0u;p1_w15_flat();
for(u32 si=0u;si<g_p1_nf13&&!g_replay_got;si++){
g_surv_f13=g_surv_f13_arr[si];
krey32_draw_128(g_coin4^g_surv_f13.kz0,g_coin5^g_surv_f13.kz1,g_coin6^g_surv_f13.kz2,g_coin7^g_surv_f13.kz3^((u32)g_surv_f13.uw<<20u)^((u32)g_surv_f13.d13_id<<8u)^0x42690001u);g_surv_f13.t4=g_kz0;(void)phase1_close_f13_survivor();}}g_replay_mode=0u;return g_replay_got;}LOCAL_NOINLINE u32 confirm_candidate_r41_packed(blk16_t b0,state8_t cv1,u32 core_idx){
if(core_idx>=g_ncores||core_idx>=R41_MAX_CORES)return 0u;
u32 a40_f=(cv1.w[0]-SHA256_IV[0])-SHA256_K41[40];
if(a40_f!=g_c_A40[core_idx])return 0u;
u32 ctr0,ctr1,ctr2;u16 age;
pay_unpack_18b(g_c_pay[core_idx],&ctr0,&ctr1,&ctr2,&age);
if(!p1_setup_replay_outer(ctr0,ctr1,ctr2,age,a40_f))return 0u;
u16 d13_id=g_rep_d13_id;
u32 dw13=cur_dw13_k((u32)d13_id&31u);u32 dW14=alg_fam0_d14((d13_id>>5u)&7u),dW5=alg_fam0_dw5((d13_id>>5u)&7u);u32 dW12=alg_dw12((d13_id>>8u)&7u);
#if R41_D10_4X
u32 dW10=B31_DK-ds1_add(g_rep_wl[15],RING_DW15);
#else
u32 dW10=RING_DW10;
#endif
u32 s5_0=g_rep_s5[0],s5_1=g_rep_s5[1],s5_2=g_rep_s5[2],s5_3=g_rep_s5[3];u32 s5_4=g_rep_s5[4],s5_5=g_rep_s5[5],s5_6=g_rep_s5[6],s5_7=g_rep_s5[7];u32 wl5=g_rep_wl[5],wl6=g_rep_wl[6];u32 a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3;u32 a4=s5_4-a8+S0(a7)+MAJ(a7,a6,a5);u32 a3=cv1.w[0],a2=cv1.w[1],a1=cv1.w[2];u32 e5=a1+a5-S0(a4)-MAJ(a4,a3,a2);u32 e6=a2+a6-S0(a5)-MAJ(a5,a4,a3);u32 d_w5=s5_7+CH(s5_4,s5_5,s5_6)-e5-CH(s5_4,s5_5,e6);u32 d_w6=s5_6-e6;u32 w5p=wl5+d_w5,w6p=wl6+d_w6;
if(ds0_add(w5p,dW5)!=(0u-dw13))return 0u;
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];blk16_t ml,mr;
#define R41_BACK_STEP_P(rk, tgt) do { \
u32 t2=S0(sa)+MAJ(sa,sb,sc);u32 t1=(tgt)-t2;\
u32 wr=t1-sh-S1(se)-CH(se,sf,sg)-SHA256_K41[(rk)];\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,SHA256_K41[(rk)]);\
}while(0)
R41_BACK_STEP_P(0,a4);R41_BACK_STEP_P(1,a5);R41_BACK_STEP_P(2,a6);R41_BACK_STEP_P(3,a7);R41_BACK_STEP_P(4,a8);
#undef R41_BACK_STEP_P
ml.w[5]=w5p;mr.w[5]=w5p+dW5;ml.w[6]=w6p;mr.w[6]=w6p;ml.w[7]=g_rep_wl[7];mr.w[7]=g_rep_wr7;ml.w[8]=g_rep_wl[8];mr.w[8]=g_rep_wr8;ml.w[9]=g_rep_wl[9];mr.w[9]=g_rep_wr9;ml.w[10]=g_rep_wl[10];mr.w[10]=ml.w[10]+dW10;ml.w[11]=g_rep_wl[11];mr.w[11]=ml.w[11]+RING_DW11;ml.w[12]=g_rep_wl[12];mr.w[12]=ml.w[12]+dW12;ml.w[13]=g_rep_wl[13];mr.w[13]=ml.w[13]+dw13;ml.w[14]=g_rep_wl[14];mr.w[14]=ml.w[14]+dW14;ml.w[15]=g_rep_wl[15];mr.w[15]=ml.w[15]+RING_DW15;u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
if(ds0_add(w16,RING_DW16)!=(0u-RING_DW15)||ds1_add(w16,RING_DW16)!=(0u-RING_DW11))return 0u;
if(g_win_n_f5f16>=R41_CAP_F5_F16)return 0u;
g_win_n_f5f16++;
u32 aL=sa,bL=sb,cL=sc,dL=sd,eL=se,fL=sf,gL=sg,hL=sh;u32 aR=sa,bR=sb,cR=sc,dR=sd,eR=se,fR=sf,gR=sg,hR=sh;
for(u32 rk=5u;rk<16u;rk++){
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,ml.w[rk],SHA256_K41[rk]);
sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,mr.w[rk],SHA256_K41[rk]);}sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,w16,SHA256_K41[16]);sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,w16+RING_DW16,SHA256_K41[16]);
if(aL!=aR||(eL&CORE_M_E20)!=CORE_E1_20||(eR&CORE_M_E20)!=CORE_E2_20||(eL^eR)!=CORE_M_E20)return 0u;
u32 t1_17L=hL+S1(eL)+CH(eL,fL,gL)+SHA256_K41[17];
u32 t1_17R=hR+S1(eR)+CH(eR,fR,gR)+SHA256_K41[17]+B31_DK;u32 caL=t1_17L+S0(aL)+MAJ(aL,bL,cL),caR=t1_17R+S0(aR)+MAJ(aR,bR,cR);u32 ceL=dL+t1_17L,ceR=dR+t1_17R;
if(caL!=caR||ceL!=ceR)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
if(ds0_add(w17,B31_DK)!=(0u-RING_DW16)||ds1_add(w17,B31_DK)!=(0u-dW12))return 0u;
if(((caL+w17)&CORE_XA)!=(aL&CORE_XA)||((ceL+w17)&CORE_ME4)!=CORE_VE4)return 0u;
if(g_win_n_g1>=R41_CAP_G1)return 0u;
g_win_n_g1++;
state8_t hl=compress41_reg(cv1,ml),hr=compress41_reg(cv1,mr);
u32 diff=0u;for(u32 i=0u;i<8u;i++)diff|=(hl.w[i]^hr.w[i]);
if(diff!=0u)return 0u;
for(u32 i=0u;i<16u;i++){
store_u32_be(&g_r41_out_m0[4u*i],b0.w[i]);
store_u32_be(&g_r41_out_m1[4u*i],b0.w[i]);store_u32_be(&g_r41_out_m0[64u+4u*i],ml.w[i]);store_u32_be(&g_r41_out_m1[64u+4u*i],mr.w[i]);}g_r41_found=1u;return 1u;}LOCAL_NOINLINE u32 r41_eval_one_a40(blk16_t b0,u32 w15,state8_t*out_cv1){state8_t iv={{SHA256_IV[0],SHA256_IV[1],SHA256_IV[2],SHA256_IV[3],SHA256_IV[4],SHA256_IV[5],SHA256_IV[6],SHA256_IV[7]}};b0.w[15]=w15;
state8_t cv1=compress41_reg(iv,b0);
if(out_cv1)*out_cv1=cv1;
return(cv1.w[0]-SHA256_IV[0])-SHA256_K41[40];
}LOCAL_NOINLINE u32 run_window_r41(void){u32 w1=g_p2_w1_base^g_p2_ctr2;u32 w3=g_p2_w3_base^g_p2_ctr1;u32 w6=g_p2_w6_base^g_p2_ctr3;u32 w5_hi=g_p2_ctr0;
if(g_p2_ctr0>=(0xFFFFFFFFu/R41_OUTERS_PER_BATCH)){
g_p2_ctr0=0u;
g_p2_ctr1++;
if(g_p2_ctr1==0u){
g_p2_ctr2++;
if(g_p2_ctr2==0u)g_p2_ctr3++;
}
}else{g_p2_ctr0++;}r41_v10_r4_t r4;r41_v10_hoist_r0_3(w1,w3,&r4);
for(u32 batch=0u;batch<R41_BATCHES_PER_OUTER;batch++){
u32 sb_base=batch*R41_SUBS_PER_BATCH;(void)sb_base;
g_win_n_f5f16=0u;g_win_n_g1=0u;g_win_n_a40_hit=0u;g_win_n_eval_a40=0u;
#if R41_BATCH_B >= R41_V10_DRAWS_PER_OUTER
for(u32 oid=0u;oid<R41_OUTERS_PER_BATCH;oid++){
u32 w5=g_p2_w5_base^(w5_hi*R41_OUTERS_PER_BATCH+oid);
r41_v10_hoist_t ho;r41_v10_hoist_r4_15(&r4,w5,w6,&ho);u32 sb_off=oid*R41_V10_SUBS_PER_OUTER;
for(u32 sb=0u;sb<R41_V10_SUBS_PER_OUTER;sb++){
r41_v10_fill_sub64_t3(&ho,sb,g_sub_k);
copy_sub_64(sb_off+sb);}}
#else
u32 w5=g_p2_w5_base^w5_hi;r41_v10_hoist_t ho;r41_v10_hoist_r4_15(&r4,w5,w6,&ho);
for(u32 sb=0u;sb<R41_SUBS_PER_BATCH;sb++){
r41_v10_fill_sub64_t3(&ho,sb_base+sb,g_sub_k);
copy_sub_64(sb);}
#endif
oddeven_sort_B_draws_asc();
#if R41_CHUNKS_C > 1u
save_draw_sorted_B();
#endif
for(u32 ch=0u;ch<R41_CHUNKS_C;ch++){
#if R41_CHUNKS_C > 1u
copy_draw_sorted_B();
#else
#endif
copy_chunk_cores(ch);oddeven_merge_asc();u32 qpos=0u,key_hits=0u,last_k32=0u,have_last=0u;u32 ch_base=ch*R41_CHUNK_CORES,ch_end=ch_base+R41_CHUNK_CORES;
if(ch_end>g_ncores)ch_end=g_ncores;
while(key_hits<R41_CAP_KEY_HIT){
u32 k32=0u;
qpos=find_next_a32_hit(qpos,&k32);
if(qpos>=R41_MRG_LEN)break;
if(have_last&&k32==last_k32){qpos++;continue;}
have_last=1u;last_k32=k32;
u32 ci0=0u,ci1=0u;u32 nc=r41_ce_find_cores32(ch_base,ch_end,k32,&ci0,&ci1);
if(nc==0u&&k32==0xFFFFFFFFu){qpos++;continue;}
key_hits++;
if(nc>0u){
#if R41_BATCH_B >= R41_V10_DRAWS_PER_OUTER
for(u32 oid=0u;oid<R41_OUTERS_PER_BATCH;oid++){
u32 w5_v=g_p2_w5_base^(w5_hi*R41_OUTERS_PER_BATCH+oid);
r41_v10_hoist_t ho_r;r41_v10_hoist_r4_15(&r4,w5_v,w6,&ho_r);
for(u32 sb=0u;sb<R41_V10_SUBS_PER_OUTER;sb++){
r41_v10_fill_sub64_t3(&ho_r,sb,g_sub_k);
for(u32 j=0u;j<64u;j++){
if(r41_p2_mask_store(g_sub_k[j])==k32&&g_win_n_eval_a40<R41_CAP_A40&&g_win_n_a40_hit<R41_CAP_A40){g_win_n_eval_a40++;
u32 w15_v=r41_v10_w15_from_bi(sb,j);
blk16_t b0;_eG b0.w[4]=0u-s0(w5_v);b0.w[5]=w5_v;b0.w[6]=w6;
for(u32 zi=7u;zi<15u;zi++)b0.w[zi]=0u;
b0.w[15]=w15_v;
state8_t cv1;
u32 a40_v=r41_eval_one_a40(b0,w15_v,&cv1);
if(r41_p2_mask_store(a40_v)==k32){
for(u32 cs=0u;cs<nc;cs++){
u32 ci=(cs==0u)?ci0:ci1;
if(g_win_n_a40_hit<R41_CAP_A40){
g_win_n_a40_hit++;
_eH}}}}}}}
#else
u32 w5_v=g_p2_w5_base^w5_hi;r41_v10_hoist_t ho_r;r41_v10_hoist_r4_15(&r4,w5_v,w6,&ho_r);
for(u32 sb=0u;sb<R41_SUBS_PER_BATCH;sb++){
r41_v10_fill_sub64_t3(&ho_r,sb_base+sb,g_sub_k);
for(u32 j=0u;j<64u;j++){
if(r41_p2_mask_store(g_sub_k[j])==k32&&g_win_n_eval_a40<R41_CAP_A40&&g_win_n_a40_hit<R41_CAP_A40){g_win_n_eval_a40++;
u32 w15_v=r41_v10_w15_from_bi(sb_base+sb,j);
blk16_t b0;_eG b0.w[4]=0u-s0(w5_v);b0.w[5]=w5_v;b0.w[6]=w6;
for(u32 zi=7u;zi<15u;zi++)b0.w[zi]=0u;
b0.w[15]=w15_v;
state8_t cv1;
u32 a40_v=r41_eval_one_a40(b0,w15_v,&cv1);
if(r41_p2_mask_store(a40_v)==k32){
for(u32 cs=0u;cs<nc;cs++){
u32 ci=(cs==0u)?ci0:ci1;
if(g_win_n_a40_hit<R41_CAP_A40){
g_win_n_a40_hit++;
_eH}}}}}}
#endif
}qpos++;}}}return 0u;}
#endif
LOCAL_NOINLINE u32 phase2_online_r41(void){const u64 lim_hi=R41_G_WIN_HI,lim_lo=R41_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){if(run_window_r41())return 1u;lo++;if(lo==0ULL)hi++;}return 0u;}u32 r41_b31_k48_attack(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_coin0=c0;g_coin1=c1;g_coin2=c2;g_coin3=c3;g_coin4=c4;g_coin5=c5;g_coin6=c6;g_coin7=c7;g_p1_ctr0=0u;g_p1_ctr1=0u;g_p1_ctr2=0u;g_p1_krey_age=0u;g_p1_krey_inited=0;g_f13_ctr0=0u;g_f13_ctr1=0u;g_f13_ctr2=0u;g_p2_ctr0=0u;g_p2_ctr1=0u;g_p2_ctr2=0u;g_p2_ctr3=0u;g_ncores=0u;g_r41_found=0u;if(!preprocess_select_path_and_witness())return 0u;krey32_draw_128(g_coin4,g_coin5,g_coin6,g_coin7^0x69420001u);g_p2_w1_base=g_kz0;g_p2_w3_base=g_kz1;g_p2_w5_base=g_kz2;g_p2_w6_base=g_kz3;if(!phase1_collect_routeB_cores())return 0u;return phase2_online_r41();}
```
