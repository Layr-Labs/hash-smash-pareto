# SHA-256 `R=42` (`0x05fe0000`, `M=1`, `K=5`, `nsh=3`, `ctz(sh)>=16`, Honest Route-B `v6-5b`: `b=28` Merge + `b1617_XOR1` + `B_PRE` Surgery + `csa_synth` + `Cut#3 M=4` `PREFER_D7_0` + `eq12c256` + `S3c128`, `MAJ=128`, `adv=0`) Proof & Gate Ledger

- **Exact claim (`collision-gates-v3`, `memory_log2_bytes=20`, `nonuniform_advice_log2_bytes=0`, `success_probability=0.39`):** `B_TOT = 657796882651996509639596286021782242416503801` | `D_42 = 64853` | `N_42 = 72913` | **`time_log2 = 132.897592653773`** (`-0.393925` b vs `v5c` ledger `133.291517464802`, **`~-1.036 b`** below corrected rebalanced `v5b` `~133.934 b`) | `preprocessing_log2 = log2((one_time_preprocess + Phase-1 core-gen) / D_42) = 132.760103696382` (`P0`-only = `2211184674320588581` gates = `44.954639537131` bits) | `online_log2 = 129.438015363448`.
- **Standalone C99 (`r42_v6_5b_05fe_k5.c`):** `184680` B, `2290` lines, SHA-256 `1912f0b0f9e2156907edfc053fd39caaeae330bf01a58a0420571b565cdbe083`, freestanding `-Os`: `dec=706992` (`tot_ram=716056` B, spare `332520` B), `-O2`: `dec=744063` (`tot_ram=755111` B, spare `293465` B), `nm -u` empty, `clang -std=c11 -pedantic-errors -Wall -Wextra -Wno-unused-function -Werror` pass, `PASS [1]..[8] under GCC -O2 -g -fsanitize=address,undefined (0 errors)`.
- **Audit Fixes & Upgrades over `v5c` (`133.291517464802 b`):** (1) **Fixed `v5c` cap under-provision:** raised `P1_OUT_CAP_R12: 32 -> 256` and `P1_S3_ROOT_CAP: 32 -> 128` (eliminating `v5c`'s `-0.0976 b` `eq12 c32` and `-0.0419 b` `scan32` losses). (2) **Fixed `DC-7` margin:** replaced `v5c`'s `37,844` with `csa_synth_patch.h` `r42_v2_eval_8lanes_t3_opt` verified at `36,537.75 g/dr` (`mm=0`, `131,072` lanes) plus `+20 g/dr` margin = **`36558 g/dr`**. (3) **Fixed internal `g_p1_ht21=0u` bug:** prevented branch-2 `b=15` cache wipes (verified `eq17_nocache == eq17_cache` exact `0-FN` on `N=2,000` real TS128 outers). (4) **Zero double-count `p_core`:** built from first principles using `1.4472` single-`shi` factor, conservative `p12*p11*ret64 = 2^-31.46`, live `scan_ch_s0_all(cap=128)` `sum_ph = 0.6290*2^-32`, and `b1617_XOR1` `K16` (`y_rat = 1.6189`). (5) **`K=5 b=28` merge + `B_PRE` surgery + `eq17_leaf_v13 = 9,496 g/eq17` + uniform `17/17` `ring64x64` P1 subwindow caps (`g_win_eq17` dropped).** (6) **`Cut#3 M=4 + PREFER_D7_0`** with hoisted `r42_v2_r41_w6p_full_opt_h` (`*a3_out` drops `slice_xp` `1,821 g` and eliminates all `6x` P2 `f6` `ring64x64` caps and `pp_pick_w6_6b`), **honestly billed at `10667 g/dr`** (`339 + 4*(2,080 + 436 + 63) + 12`, incl. `4x` `ds0_add(w6p,d6)==R42_NEG_DW14`!). (7) Parameterized `Mode-1` `ci in {0,1,4,5}` (`verify_phase1_core_r42` `ci>=4` fix + `confirm_full_r42` `caR_v==ca_v && ceR_v==ce_v` guard) compiled & tested, locked at **`R42_V6_MODE1_K=1`** pending fresh `M#5` panels for `ci={1,4,5}`.

## 1. Audit Reconciliation, `v6-5b` Upgrades & `M#5` Panel

- **Honest `p_core` (`0` double-counting):** `v5c` suffered `eq12 c32` (`2^-31.5324` vs claimed `2^-31.43481`) and `scan32` (`0.62653` vs `0.64500`). `v6-5b` raises `P1_OUT_CAP_R12=256` and `P1_S3_ROOT_CAP=128`, sets `p12*p11*ret64 = 2^-31.46` (conservative below live stratified `32.04/67.96` `c256*c64 = 2^-31.4537`), and uses conservative `sum_ph = 0.6290*2^-32 = 2^-32.668868` (`r_si0=0.055, r_p4=0.143, r_m4=0.144` from live `scan_ch_s0_all(cap=128)`).
- **Cut#3 `M=4` + `PREFER_D7_0` soundness:** `d7=0` has `mean_p67 = 4.082918e-6 (2^-17.9020)` (`max = 2^-17.8553`), which is **`54.71x`** higher than `d7=+/-4` (`mean = 7.462586e-8 = 2^-23.6757`). Replacing slot `M-1` when `dW7==0 && !g_v6_has_d7_0` strictly improves `p_2`, so single-fiber `PMF_0/PMF_NZ` is a **strictly conservative lower bound** on `p_2`. `CAP_F67 = 480000000` covers `4 * MP_MAX_F67 * DR = 296,747,012` (`1.62x` margin even if all `4` siblings hit `d7=0`!).
- **Independent `4,608`-core `DEN=2^43/core` panel (`M#5`, `adv=0`):** Lossless binary SHA-256 `a82f2c81ef55bf56d87fa595e63378833303b8d01a7bdbbe3aeb649fce24e83e` (`4,608` cores, `D1=3*2^41`, `D0=2^41`, `SG_REF=190464.0`), mixed with the lossless `160`-entry `K=5` `T_{7,sh}` table weighted by `r_si0=0.055, r_p4=0.143, r_m4=0.144` (`min_ret=0.977186`, weighted `ret=0.998272`).

## 2. Exhibited 2-Input Circuit Basis (`collision-gates-v3`) & Memory/Stack Footprint

- `AND2=XOR2=OR2=1`, `NOT=const=fixed_rotate=fixed_shift=wire=fanout=0`; `MUX2(s,t,f)=3` g/bit; `dc=wb=3` g/bit; `read_gates(M,w)=3*w*(M-1)`; `write_gates(M,w)=2*(M-1)+3*w*M`; `frame(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`.

### Memory & Stack Derivation Table (`mem=20`, limit `1,048,576` B)
| Build | `.text` | `.data` | `.bss` | `dec` | Top-5 `.su` stack | `+512 B` | Total RAM | Spare |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `-Os` freestanding | 331504 | 0 | 375488 | 706992 | 8552 | 512 | 716056 | 332520 |
| `-O2` freestanding | 368575 | 0 | 375488 | 744063 | 10536 | 512 | 755111 | 293465 |
- **Top-5 `-O2` `.su` frames:** `confirm_full_r42`=3264 B, `pp_solve_fv6_cube.constprop`=1864 B, `pp_optimize_ring.constprop`=1832 B, `pp_find_ds0_wit_exact`=1832 B, `r42_v6_dfs_hi_merged`=1744 B.

### Table AB-1: Addressed-Memory Domains (`33` P0 + `2` P2, Base `32B` Aligned, Zero Straddles, Explicit Word-Index + Lane-Select + Mask-Merge)
| Category (`id`) | Phase | Array(s) | `(op, w, ab)` | M=`2^ab` | Unit Cap | Access Count | Total Gates | Index-to-Word / Lane Circuit |
|---|---|---|---|---:|---:|---:|---:|---|
| `p0_mem_r_ht_k` | P0 | `g_pp_ht_k[32768]` | `(read,32,ab=15)` | 32768 | 3145632 | 9126854656 | 28709726065262592 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_ht_k` | P0 | `g_pp_ht_k[32768]` | `(write,32,ab=15)` | 32768 | 3211262 | 293634560 | 942937504414720 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_ht_c` | P0 | `g_pp_ht_c[32768]` | `(read,16,ab=15)` | 32768 | 1572816 | 1174503808 | 1847278381283328 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_ht_c` | P0 | `g_pp_ht_c[32768]` | `(write,16,ab=15)` | 32768 | 1638398 | 67436672 | 110488108531456 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_ht_ab` | P0 | `g_pp_ht_ab[32768]` | `(read,32,ab=15)` | 32768 | 3145632 | 682783227522 | 2147784769556483904 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_ht_ab` | P0 | `g_pp_ht_ab[32768]` | `(write,32,ab=15)` | 32768 | 3211262 | 545326976 | 1751187795603712 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_x3_k` | P0 | `g_pp_x3_k[512]` | `(read,32,ab=9)` | 512 | 49056 | 1610613504 | 79010256052224 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_x3_k` | P0 | `g_pp_x3_k[512]` | `(write,32,ab=9)` | 512 | 50174 | 768 | 38533632 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_x3_v` | P0 | `g_pp_x3_v[512]` | `(read,16,ab=9)` | 512 | 24528 | 1610620928 | 39505310121984 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_x3_v` | P0 | `g_pp_x3_v[512]` | `(write,16,ab=9)` | 512 | 25598 | 768 | 19659264 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_y3_k` | P0 | `g_pp_y3_k[256]` | `(read,32,ab=8)` | 256 | 24480 | 1610613120 | 39427809177600 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_y3_k` | P0 | `g_pp_y3_k[256]` | `(write,32,ab=8)` | 256 | 25086 | 384 | 9633024 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_y3_v` | P0 | `g_pp_y3_v[256]` | `(read,16,ab=8)` | 256 | 12240 | 1610616832 | 19713950023680 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_y3_v` | P0 | `g_pp_y3_v[256]` | `(write,16,ab=8)` | 256 | 12798 | 384 | 4914432 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_x3` | P0 | `g_pp_x3[256]` | `(read,32,ab=8)` | 256 | 24480 | 768 | 18800640 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_x3` | P0 | `g_pp_x3[256]` | `(write,32,ab=8)` | 256 | 25086 | 256 | 6422016 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_y3` | P0 | `g_pp_y3[128]` | `(read,32,ab=7)` | 128 | 12192 | 384 | 4681728 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_y3` | P0 | `g_pp_y3[128]` | `(write,32,ab=7)` | 128 | 12542 | 128 | 1605376 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r_img` | P0 | `g_pp_img[8]` | `(read,32,ab=3)` | 8 | 672 | 269 | 180768 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w_img` | P0 | `g_pp_img[8]` | `(write,32,ab=3)` | 8 | 782 | 8 | 6256 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r32_ab5` | P0 | `piv[32],d0/d1[32],aug[32],g_pp_s0inv_rows[32]` | `(read,32,ab=5)` | 32 | 2976 | 44744376320 | 133159263928320 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab5` | P0 | `piv[32],d0/d1[32],aug[32],g_pp_s0inv_rows[32]` | `(write,32,ab=5)` | 32 | 3134 | 27582030112 | 86442082371008 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r8_ab5` | P0 | `rhs[32]` | `(read,8,ab=5)` | 32 | 744 | 272236544 | 202543988736 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w8_ab5` | P0 | `rhs[32]` | `(write,8,ab=5)` | 32 | 830 | 17014784 | 14122270720 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r32_ab6` | P0 | `stk_zv/zm/uv/um[64]` | `(read,32,ab=6)` | 64 | 6048 | 1178689920 | 7128716636160 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab6` | P0 | `stk_zv/zm/uv/um[64]` | `(write,32,ab=6)` | 64 | 6270 | 2349072448 | 14728684248960 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r32_ab4` | P0 | `t_vals/t_n0/t_n1[16]` | `(read,32,ab=4)` | 16 | 1440 | 6704 | 9653760 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab4` | P0 | `t_vals/t_n0/t_n1[16]` | `(write,32,ab=4)` | 16 | 1566 | 1792 | 2806272 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r32_ab2` | P0 | `g_pp_d13[4],g_pp_w18[4],g_pp_d13_imj0[4],g_pp_d13_imj1[4]` | `(read,32,ab=2)` | 4 | 288 | 84 | 24192 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab2` | P0 | `g_pp_d13[4],g_pp_w18[4],g_pp_d13_imj0[4],g_pp_d13_imj1[4]` | `(write,32,ab=2)` | 4 | 390 | 16 | 6240 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab3` | P0 | `g_pp_w14_t[8]` | `(write,32,ab=3)` | 8 | 782 | 6 | 4692 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_r32_ab7_tsh` | P0 | `g_pp_tsh_sh,g_pp_tsh_d7_0,g_pp_tsh_d7_1,g_pp_tsh_w7_0,g_pp_tsh_w7_1,g_pp_tsh_w6[96]` | `(read,32,ab=7)` | 128 | 12192 | 128 | 1560576 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab7_tsh` | P0 | `g_pp_tsh_sh,g_pp_tsh_d7_0,g_pp_tsh_d7_1,g_pp_tsh_w7_0,g_pp_tsh_w7_1,g_pp_tsh_w6[96]` | `(write,32,ab=7)` | 128 | 12542 | 576 | 7224192 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p2_mem_w8_ab7` | P2 | `g_r42_out_m0[128],g_r42_out_m1[128]` | `(write,8,ab=7)` | 128 | 3326 | 2048 | 6811648 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p2_mem_r32_ab2` | P2 | `g_pp_d13[4],g_v6_sib[4]` | `(read,32,ab=2)` | 4 | 288 | 158976 | 45785088 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |

### Table P0-MEM: Explicit `loop*access` Hard Loop-Cap Derivations (33 P0 + 2 P2)
| ID | Access Count | Hard Loop-Cap Derivation (`loop*access`) | Unit Cap | Total Gates |
|---|---:|---|---:|---:|
| `deriv:p0_mem_r_ht_k` | 9126854656 | `b_j:256*1048576*32+s14:16777216*32+nd4:1*32768+tsh:32*512` | 3145632 | 28709726065262592 |
| `deriv:p0_mem_w_ht_k` | 293634560 | `b_j:256*(32768+1048576)+s14:1*(32768+16777216)+tsh:512*1` | 3211262 | 942937504414720 |
| `deriv:p0_mem_r_ht_c` | 1174503808 | `d2:8*4194304*2+s15:16777216*2+gm/bj:2*32768+pk:256*1+s14:16777216*64+nd4:1*32768+th11:128*1` | 1572816 | 1847278381283328 |
| `deriv:p0_mem_w_ht_c` | 67436672 | `d2:8*(32768+4194304)+s15/s14:2*(32768+16777216)+c11:128*1` | 1638398 | 110488108531456 |
| `deriv:p0_mem_r_ht_ab` | 682783227522 | `bj:256*1048576*96+sat:128*2048*33+prop0:8454402*2048+gadd:258*16384*32+w14:6*2048*34+pp_prop0:17922*32769*33*33=639554473602` | 3145632 | 2147784769556483904 |
| `deriv:p0_mem_w_ht_ab` | 545326976 | `bj:256*(32768+2*1048576)+s14:1*32768+2*1024+1*384+enum:2*2048+w14:6*4096+tsh:512*5+32*32` | 3211262 | 1751187795603712 |
| `deriv:p0_mem_r_x3_k` | 1610613504 | `(d2:8*4194304+s15:16777216)*32+pad:24*32` | 49056 | 79010256052224 |
| `deriv:p0_mem_w_x3_k` | 768 | `init:512*1+ins:256*1` | 50174 | 38533632 |
| `deriv:p0_mem_r_x3_v` | 1610620928 | `(d2:8*4194304+s15:16777216)*32+ins:256*32` | 24528 | 39505310121984 |
| `deriv:p0_mem_w_x3_v` | 768 | `init:512*1+ins:256*1` | 25598 | 19659264 |
| `deriv:p0_mem_r_y3_k` | 1610613120 | `(d2:8*4194304+s15:16777216)*32+pad:12*32` | 24480 | 39427809177600 |
| `deriv:p0_mem_w_y3_k` | 384 | `init:256*1+ins:128*1` | 25086 | 9633024 |
| `deriv:p0_mem_r_y3_v` | 1610616832 | `(d2:8*4194304+s15:16777216)*32+ins:128*32` | 12240 | 19713950023680 |
| `deriv:p0_mem_w_y3_v` | 384 | `init:256*1+ins:128*1` | 12798 | 4914432 |
| `deriv:p0_mem_r_x3` | 768 | `lo19:256*1+d_opt:256*1+b_j:256*1` | 24480 | 18800640 |
| `deriv:p0_mem_w_x3` | 256 | `init_loop:256*1` | 25086 | 6422016 |
| `deriv:p0_mem_r_y3` | 384 | `is_pk:128*1+thr11:128*2` | 12192 | 4681728 |
| `deriv:p0_mem_w_y3` | 128 | `init_loop:128*1` | 12542 | 1605376 |
| `deriv:p0_mem_r_img` | 269 | `t_vals:8*8*4+d13/imj:4*3+d5:1*1` | 672 | 180768 |
| `deriv:p0_mem_w_img` | 8 | `init_loop:8*1` | 782 | 6256 |
| `deriv:p0_mem_r32_ab5` | 44744376320 | `dp:4153728*4096+fv6:258*16384*2112+sat:128*2048*1024+gj/wf:32*32*64+piv:6*2048*1024+tsh:17664*16384*64` | 2976 | 133159263928320 |
| `deriv:p0_mem_w32_ab5` | 27582030112 | `dp:4153728*2112+fv6:258*16384*64+sat:128*2048*64+gj/wf:32*8+1*32+tsh:17664*16384*64` | 3134 | 86442082371008 |
| `deriv:p0_mem_r8_ab5` | 272236544 | `sat:128*2048*992+w14:6*2048*992` | 744 | 202543988736 |
| `deriv:p0_mem_w8_ab5` | 17014784 | `sat:128*2048*62+w14:6*2048*62` | 830 | 14122270720 |
| `deriv:p0_mem_r32_ab6` | 1178689920 | `fv6_stk:258*16384*4+k6w:4153728*1+tsh:17664*16384*4` | 6048 | 7128716636160 |
| `deriv:p0_mem_w32_ab6` | 2349072448 | `fv6_stk:258*16384*8+k6w:1*64+tsh:17664*16384*8` | 6270 | 14728684248960 |
| `deriv:p0_mem_r32_ab4` | 6704 | `nd4:128*16*3+t_vals:16*3+top/fin:16*32` | 1440 | 9653760 |
| `deriv:p0_mem_w32_ab4` | 1792 | `t_vals:16*4+top:16*3+hc:560*3` | 1566 | 2806272 |
| `deriv:p0_mem_r32_ab2` | 84 | `d13_w18:4*1+d13_w14:2*3+imj:2*3+w18_ring:17*4` | 288 | 24192 |
| `deriv:p0_mem_w32_ab2` | 16 | `d13/imj0/imj1/w18:4*4` | 390 | 6240 |
| `deriv:p0_mem_w32_ab3` | 6 | `w14_t_loop:6*1` | 782 | 4692 |
| `deriv:p0_mem_r32_ab7_tsh` | 128 | `tsh_loop3:64*2` | 12192 | 1560576 |
| `deriv:p0_mem_w32_ab7_tsh` | 576 | `tsh_loop23:32*3*6` | 12542 | 7224192 |
| `deriv:p2_mem_w8_ab7` | 2048 | `CAP_G1*256` (`8*256` bytes serialized via `store_u32_be`) | 3326 | 6811648 |
| `deriv:p2_mem_r32_ab2` | 158976 | `CAP_W16*1 + K_MACRO*4*9 + CAP_W16*44` (`g_pp_d13[4]` + hoisted `g_v6_sib[4]` hot/cold reads) | 288 | 45785088 |

### Table AB-1b: Complete Static `g_*` Array Coverage (46/46 Arrays, Zero Uncovered; Dead `g_c_W6_*`, `g_p2_f6_*`, `g_win_eq17` Removed)
| Stage | Array(s) | `(op, w, ab)` | M=`2^ab` | Billing Row |
|---|---|---|---:|---|
| D5 | `g_r13_buf[4096]` | `(r/w,32,ab=12)` | 4096 | DC-6 (`d5_g_r13_buf`) |
| D6 | `g_r12_buf[256]` | `(r/w,32,ab=8)` | 256 | DC-6 (`d6_g_r12_buf`) |
| D7 | `g_r11_buf[64]`, `g_r10_buf[16]` | `(r/w,32,ab=6/4)` | 64/16 | DC-6 (`d7_g_r11_buf`, `d7_g_r10_buf`) |
| D5/D6 | `g_ext_reach[32]`, `g_ext_valid[32]`, `g_ext_stk_su[32]` | `(r/w,64/64/8,ab=5)` | 32 | DC-6 (`d56_g_ext_*`) |
| D8 | `g_s3_dp[128]`, `g_s3_valid[128]` | `(r/w,8,ab=7)` | 128 | DC-6 (`d8_g_s3_dp_u8/valid_u8`) |
| D8 | `g_s3_dw_hi[16]`, `g_s3_k_lo[16]`, `g_s3_chd[16]`, `g_s3_s0L_b[16]`, `g_s3_s0R_b[16]` | `(r/w,8,ab=4)` | 16 | DC-6 (`d8_g_s3_aux5_u8`) |
| D8 | `g_s3_stk_st[64]`, `g_s3_stk_u[64]`, `g_s3_stk_acc[64]` | `(r/w,8/8/32,ab=6)` | 64 | DC-6 (`d8_g_s3_stk_*`) |
| D8 | `g_s3_w9[128]`, `g_s3_w8[128]`, `g_s3_union[256]` | `(r/w,32,ab=8)` | 256 | DC-6 (`d8_g_s3_w9_w8_u32`) |
| D5/D8 | `g_pp_d13[4]`, `g_pp_w18[4]`, `g_pp_d13_imj0[4]`, `g_pp_d13_imj1[4]` | `(read,32,ab=2)` | 4 | DC-6 (`d58_g_pp_d13_imj_u32`) & P2 (`p2_mem_r32_ab2`) |
| D8/P2 | `g_v6_sib[4]` (`44` `u32` fields/slot, `32B` aligned) | `(r/w,32,ab=2)` | 4 | DC-6 (`d8_g_v6_sib_w`) & P2 (`p2_mem_r32_ab2`) |
| D5 | `g_pp_w14_t[8]` | `(read,32,ab=3)` | 8 | DC-6 (`d58_g_pp_d13_imj_u32`) & P0 (`p0_mem_w32_ab3`) |
| D5/D8 | `g_pp_wf_wit[32]` | `(read,32,ab=5)` | 32 | DC-6 (`d5_g_pp_wf_wit_u32`) |
| P0/D6/D8 | `g_pp_tsh_sh[96]`, `g_pp_tsh_d7_0[96]`, `g_pp_tsh_d7_1[96]`, `g_pp_tsh_w7_0[96]`, `g_pp_tsh_w7_1[96]`, `g_pp_tsh_w6[96]` | `(r/w,32,ab=7)` | 128 | Table AB-1 (`p0_mem_*_ab7_tsh`), DC-6 (`d6_r11_tsh`, `d8_f7_tsh`) |
| P0 | `g_pp_ht_k[32768]`, `g_pp_ht_ab[32768]`, `g_pp_ht_c[32768]`, `g_pp_x3_k[512]`, `g_pp_x3_v[512]`, `g_pp_y3_k[256]`, `g_pp_y3_v[256]`, `g_pp_x3[256]`, `g_pp_y3[128]`, `g_pp_img[8]`, `g_pp_s0inv_rows[32]` | `(r/w,16/32)` | `<=32768` | Table AB-1 (`p0_mem_*`) |
| P2 | `g_r42_out_m0[128]`, `g_r42_out_m1[128]` | `(write,8,ab=7)` | 128 | Table AB-1 (`p2_mem_w8_ab7`) |

## 3. Direct Gate Component Decompositions (`DC-0..DC-11`, `DC-12` Eliminated at `M=1`)

- **Primitive Gate Glossary (`DC-0..DC-11`, `collision-gates-v3` 2-input basis):** `xor32=and32=or32=32`, `xor64=and64=or64=64`, `S0=S1=s0=s1=64` (`fixed_rotate=fixed_shift=0`; CSA-exact `csp_s1=54`, `csp_s0=61`), `CH=96`, **`MAJ=128`**, `eq32=63`, `ucmp32=125`, `add32=sub32=154` (CSA `csp_add32_lsb0=149`, `csp_csa32=157`, `csp_csa_k32=63`), `ds0_add=ds1_add=436`, `mux32=96`, `vsh32=489`, `eq64=127`, `ucmp64=253`, `add64=sub64=314`, `mux64=192`, `mul32<=6000`, `mul64<=24256`, `u32_urem=12064`, `ring64x64(cap4096)=cap4096*(4096*4+64*4+381)`, `dc=wb=3` g/bit (`wb32=96`, `wb64=192`), `uframe(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`.

### DC-0: `offline_preprocessing_path_const_gen` (Uniform, `adv=0`, `MAJ=128`)
| Row | Exhibited Primitive / Loop-Cap Formula | Gates |
|---|---|---:|
| `P0_init_s0inv` | `32*32*(2*and32+2*xor32+or32+eq32+mux32)+16*16*(add32+xor32+ucmp32)+32*frame_1` | 406368 |
| `P0_d15_x3y3` | `8*4096*(4*xor32+2*add32+2*eq32)+512*32*(2*xor32+add32+eq32)+256*32*(2*xor32+add32+eq32)` | 25321472 |
| `P0_best_d2` | `8*4194304*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` | 331920441344 |
| `P0_s15_scan` | `16777216*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` | 165960220672 |
| `P0_bj_scan` | `256*1048576*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` | 1870995128320 |
| `P0_s14_ht` | `16777216*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` | 116937195520 |
| `P0_tvals_sat` | `128*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))+256*2700` | 3724184576 |
| `P0_fv6_cube` | `258*16384*(64*(32*(xor32+and32+or32+eq32+dc)+3*add32)+32*32*(xor32+and32+eq64+add64))` | 3713330577408 |
| `P0_fv6_varshift` | `258*16384*64*32*vsh32(489)+258*512*64*32*vsh64(1163)` | 4547923673088 |
| `P0_ring_dp` | `4153728*(2*32*32*2*(4*add32+6*xor32+4*and32+2*eq32+2*dc+mux32))` | 19803911749632 |
| `P0_ring_dp_vsh` | `4153728*64*5*vsh32(489)` | 649975357440 |
| `P0_ring_cmp64_sel` | `143360*(cmp64+2*mux32+mux64)+8400*(cmp64+mux32)+560*(cmp64+mux64+2*mux32)+9216*(cmp64+3*mux32+mux64)+80*(cmp64+mux32)+16*(cmp64+mux64+2*mux32)+4608*(cmp64+3*mux32+mux64)+6*(cmp64+mux64+2*mux32)+143360*(8*eq32+2*add32+2*sub32+4*xor32+7*mux32)+2304*(2*xor32+3*add32+sub32)+(4153728*5+384)*add64+200000*ucmp32+4153728*2*mul64(24256)` | 208433727758 |
| `P0_ring_varshift` | `(32+1+384+143360+286720+1536+768)*vsh32(489)` | 211639689 |
| `P0_popcnt32_vsh` | `(22*2048*32+6*2048*32+768+256*1048577+16777216+128)*popcnt_swar(930)+22*2048*32*vsh32(489)` | 267660450048 |
| `P0_d7_w2_w18` | `(128*262144+524288+4*65536)*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` | 53846474752 |
| `P0_wf_wit_32` | `32*4194304*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` | 210453397504 |
| `P0_w14_wit_6` | `6*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))` | 174538752 |
| `P0_x3y3_enum_frames` | `2*50331648*294+22*67584*2994+22*2048*99+400*972+2048*99+256*99+6*1554` | 34051718700 |
| `P0_frames_misc` | `258*2700+3+4*294+32*294+16*1024+(388+560)*mul64(24256)+388*u32_urem(12064)` | 28399091 |
| `P0_pp_sm64` | `146808*(3*add64(314)+3*xor64(64)+2*mul64(24256))` | 7288429968 |
| `P0_ring_score_alu` | `2076864*55018` | 114264903552 |
| `P0_ring_unpack0_hash` | `2*2677+36*6000` | 221354 |
| `P0_best_w17_loop` | `65536*(262144*(96+436+63+154+3)+2048)` | 12919395844096 |
| `P0_w_ref_loop` | `4096*(96+2*436+3*63+96+9)` | 5169152 |
| `P0_f14_vsh32` | `134*2048*31*32*(2*489+96+63+96+154)` | 377592086528 |
| `P0_pp_prop0_fv6_ds0` | `17922*((1+2*16384)*48915636+16384*560896)` | 28892167247364456 |
| `P0_tsh_derive_loop1_hdr` | `31*4096*(96+436+64*(63+3+96)+12)` | 1385562112 |
| `P0_tsh_derive_loop2_sel` | `32*512*(2*314+24256)+32*5*(253+192+96)` | 407786016 |
| `P0_tsh_derive_loop3_hdr` | `64*(436+uframe(1,64,32))+uframe(1,0,0)` | 34243 |
| **DC-0 Total** | `sum(DC-0 rows)` | 28937567152003611 |

### DC-1..DC-5: Phase-1 `D0..D3` (Per Window, `P1_G_WIN = 60140247406174`, `P1_N_SUB = 4053239664633446`, `P1_SUB_BLKS = 268435456`, `WIN_OUT = 10880332376531661498613760`)
| Component ID | Formula | Gates / Window |
|---|---|---:|
| `p1_d01_ts128_eval_outer` (DC-1) | `WIN_OUT * 28171` (`ts128=8414+S0S1CH=2496+addsub=12166+bit=2336+unp=82+2677`) | 306509843379273436077448232960 |
| `p1_bool_dfsl_flat_2cell` (DC-2) | `b=28` merge + `b1617_XOR1` + `opt_adv` (`ahi=54,aexg=46,alo=37`) + `14x` `ring64x64` + `b16_ring64x64` + `sparse_sh16(53)` + `b10:K16:t21` + `go_chk(3)` + `alm27` | 6405507376118130267918882133042 |
| `p1_d2_elrh_alg_sub` (DC-3) | `b4(252)+b19(52)+b20(44)+b23(36)+b24(28)` (`P1_N_SUB*4096*CAP4096`) | 477521841850876662284545916928 |
| `p1_d2_ctrl_wb_direct` (DC-4) | `q(51)+p15(30)+p16(39)+ex1(18)` `MUX2=3` g/bit | 1423230987261861796738205638656 |
| `p1_bool_d3_flat` (DC-5) | `eq17(9496, ring64x64 cap4096=6168002)+d3s(58+ring64x64, cap4096=189925282)+f13(498)+cap1(766)` | 1168816958354439432346332101144 |

- **DC-1 (`28171 g/outer`):** `ts128_12r_div10 = 8414`; `eval_outer_S0_S1_CH = 2496`; `eval_outer_add_sub = 12166`; `eval_outer_bitwise = 2336`; `unpack_0..9 = 82 + 2677`.
- **DC-2 `sparse_sh16` (`53 g/br` cons.):** Loop `8` + `if(_shi!=0u)` `1` + `wb2` `6` = `15` on `shi=0`; `shi=1,2` add `16`-bit shared `inc/dec` (`44`) + `4`-bit shared `inc/dec` (`12`) = `71 <= 72`; average `(15+2*72)/3 = 53`. `opt_adv` drops dup `g_p1_dfs_go` (`-3 g`) and uses exact AST counts (`ahi=54, aexg=46, alo=37`).
- **DC-5 (`eq17_leaf_v13 = 9496 g/eq17`):** `33*154 + 15*32 + 1 + 96 + 4*64 + 2*96 + 2*128 + 6 + 31*96 + 151 = 9496` (4-bit `cur_sh` XOR, wire-OR `_db_l`, hoisted `_ce10_r_d`, uniform `ring64x64` replacing `u64 g_win_eq17`).
- **DC-6 ALU (`MAJ=128`, `pp_pick_w6_6b` removed):** `bw(39756)`, `ext(99558)`, `ext_it(1697)`, `ts(84142)`, `f14_hdr(8536)`, `i13_it(5617)`, `i11_it(3629)`, `rch(1930598)`, `rch_it(6282)`, `s3_lo18(253240)`, `s3_it(2202)`, `f7_ver(70246)`, `d8_g_v6_sib_w(44*390)` per `P1_CAP_F7`.

#### DC-2 Itemized Sub-Rows (Per Window, `P1_N_SUB = 4053239664633446`)
| Sub-Row | Formula | Total / Win |
|---|---|---:|
| `q/p15/p16/ex1/ahi/aexg/alo` | `P1_N_SUB*4096*(q*75+p15*52+p16*60+ex1*47+ahi*54+aexg*46+alo*37)` | 4479243770200920432490650697728 |
| `b16_ring64x64` + `sparse_sh16` | `P1_N_SUB*(ring(239634015) + (239634015*4096+2)*53)` | 227388689191588003690963565486 |
| `ring64x64_14x` + `go_chk` | `P1_N_SUB*(sum(14 ring_cost_exact) + 4096*3*(sum(14 caps)+b16))` | 727516228748006393014823803012 |
| `b10_cache_chk` + `b10_cache_ins` + `alm27` | `P1_N_SUB*4096*(85458007*530 + 9423826*819 + (446306046+928051872)*4)` | 971358687977615438722444066816 |

### DC-6: `p1_d5_to_d8_close_ver` (Per Window, `P1_OUT_CAP_R12=256`, `P1_S3_ROOT_CAP=128`, `MAJ=128`)
| Array / ALU Row | Stage | `(M,w,ab)` | `r_cnt` | `w_cnt` | `r_g`/`w_g` | Total / Win |
|---|---|---|---:|---:|---:|---:|
| `d5_g_r13_buf` | D5 | `(4096,32,12)` | `CAP_F14*4096` | `CAP_F14*4096` | `393120/401406` | 9771413160518883127093886976 |
| `d6_g_r12_buf` | D6 | `(256,32,8)` | `CAP_EQ12*256` | `CAP_EQ12*256` | `24480/25086` | 16428354778756342371840 |
| `d7_g_r11_buf` | D7 | `(64,32,6)` | `CAP_R11*64` | `CAP_R11*64` | `6048/6270` | 32044433688828672 |
| `d7_g_r10_buf` | D7 | `(16,32,4)` | `CAP_R10*16` | `CAP_R10*16` | `1440/1566` | 23985715680 |
| `d56_g_ext_reach` | D5/D6 | `(32,64,5)` | `(F14+EQ12)*32` | `(F14+EQ12)*32` | `5952/6206` | 1168661295225323562448576 |
| `d56_g_ext_valid` | D5/D6 | `(32,64,5)` | `(F14+EQ12)*(2+4194304)` | `(F14+EQ12)*32` | `5952/6206` | 74989944568418203550176331584 |
| `d56_g_ext_stk_su` | D5/D6 | `(32,8,5)` | `(F14+EQ12)*4194304` | `(F14+EQ12)*(1+2*4194304)` | `744/830` | 30288024452702755658180814966 |
| `d58_g_pp_d13_imj_u32` | D5/D8 | `(16,32,4)` | `F14+(F14+EQ12)*65536+F7*4` | `0` | `1440/0` | 283482066628240539184005120 |
| `d5_g_pp_wf_wit_u32` | D5 | `(32,32,5)` | `CAP_F14*1` | `0` | `2976/0` | 8935569603058302713856 |
| `d7_rch_dp_val_stk_u8` | D7 | `(64,8,6)` | `(R11+R10)*544+2^64*3` | `(R11+R10)*544+2^64*3` | `1512/1662` | 175649967254744914371648 |
| `d7_rch_stk_a_u32` | D7 | `(64,32,6)` | `2^64*1` | `2^64*1` | `6048/6270` | 227226993499954256805888 |
| `d8_g_s3_dp_u8` | D8 | `(128,8,7)` | `(S3+R8)*2^18*184` | `(S3+R8)*2^18*273` | `3048/3326` | 887143614382080 |
| `d8_g_s3_valid_u8` | D8 | `(128,8,7)` | `(S3+R8)*(2^18*177+2^25)` | `(S3+R8)*2^18*280` | `3048/3326` | 1123958044753920 |
| `d8_g_s3_aux5_u8` | D8 | `(16,8,4)` | `(S3+R8)*(2^18*121+2^25*5)` | `(S3+R8)*(22+2^18*33)` | `360/414` | 173717892117504 |
| `d8_g_s3_stk_st_u_u8` | D8 | `(64,8,6)` | `(S3+R8)*2^25*3` | `(S3+R8)*(2+2^25*3)` | `1512/1662` | 736140222323712 |
| `d8_g_s3_stk_acc_u32` | D8 | `(64,32,6)` | `(S3+R8)*2^25*2` | `(S3+R8)*(1+2^25)` | `6048/6270` | 1419864662896128 |
| `d8_g_s3_w9_w8_u32` | D8 | `(256,32,8)` | `(S3+R8)*256` | `(S3+R8)*256` | `24480/25086` | 29235216384 |
| `alu_ext_bw_f13_f14_close` | ALU | `prims` | `F14+EQ12+R11` | `0` | `ext+bw+ts+f14+i13+i11` | 30309478372296039840615414078 |
| `alu_rch_s3_f7` | ALU | `prims` | `R11+R10+S3+R8+F7` | `0` | `rch+s3+f7_ver(70246)` | 115882525068921471282690 |
| `d8_g_c_scalar_wb` | D8 | `scalar` | `0` | `61 u32 + 6 u64` | `0/61*96+6*192` | 7008 |
| `d6_r11_sh_loop_hdr` | D6 | `(128,32,7)` | `CAP_EQ12*256` | `0` | `700+read_gates(128,32)` | 4272976431580655406080 |
| `d8_count_f7_tsh` | D8 | `(128,32,7)` | `CAP_F7*6` | `0` | `6*read_gates(128,32)+474` | 1207500800 |
| `d8_ver_core_ds0_tsh` | D8 | `prims` | `CAP_F7` | `0` | `2*436+2*154+2*63+12` | 21594112 |
| `d8_g_v6_sib_w` | D8 | `(4,32,2)` | `0` | `CAP_F7*44` | `0/390` | 281149440 |
| **DC-6 Total** | D5..D8 | `sum(DC-6 rows)` | - | - | - | 145644059678282370367612338742 |

| `Exact_array_to_row_map` | D5..D8,P2 | `MUX2 lane-select/update 3*w*(M-1) / 2*(M-1)+3*w*M` | `0` unbilled | `g_r13_buf`, `g_r12_buf`, `g_r11_buf`, `g_r10_buf`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_dp`, `g_s3_valid`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_stk_acc`, `g_s3_w9`, `g_s3_w8`, `g_s3_union`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `g_pp_tsh_sh`, `g_pp_tsh_d7_0`, `g_pp_tsh_d7_1`, `g_pp_tsh_w7_0`, `g_pp_tsh_w7_1`, `g_pp_tsh_w6`, `g_v6_sib`, `hc`, `hm`, `hb`, `hx`, `h6`, `hd6`, `h7`, `hd7`, `hsh`, `m1_cid`, `m1_xor`, `K`, `b0`, `out` | `1-hot/MUX2` | `0` |

### DC-7..DC-9: Phase-2 `M=1` Route-B `v6-5b` (`csa_synth_patch.h` + `Cut#3 M=4` `PREFER_D7_0`, Per Macro, `DR=17592186044416`, `R42_G_MACRO=71540597255072973208318622`)
| Component ID | Formula | Gates / Macro |
|---|---|---:|
| `p2_bool_r15_41_v2_m1` (DC-7) | `K_MACRO*(100000+218) + DR*(36558+218)` (`csa_synth_patch.h` `36,537.75 g/dr` + `+20 g/dr` margin, `mm=0`) | 646970234379935744 |
| `p2_m1_w7p_w6p_eval` (DC-8) | `DR*(339+4*(2080+436+63)+12) + CAP_F67*(125+154+96+154+436+63)` (`10,667.03 g/dr`, `0` f6 ring caps, `*a3_out` drops `slice_xp`) | 187656341975785472 |
| `p2_m1_confirm_caps` (DC-9) | `CAP_F67*18296 + CAP_W16*30158 + CAP_G1*30130 + K_MACRO*(99+2683624)` (`CAP_F67=480000000, W16=256, G1=8`) | 8793080490896 |

### DC-10: `top_level_dispatcher` (Startup + All P1/P2 Loops; `17` Uniform `ring64x64` P1 Caps)
| Site | Executions | Formula | Total Gates |
|---|---:|---|---:|
| `turboshake128_init_coins` | 1 | `frame(1,256,0)+512*3` | 1539 |
| `startup_dispatch` | 1 | `frame(1,256,32)+184*3+99+3` | 753 |
| `p1_all_loops` | `P1_G_WIN=60140247406174` | `P1_G_WIN*(1525 + P1_N_SUB*9021 + P1_N_SUB*P1_SUB_BLKS*14932)` | 977069271687308487547370569899635395010202 |
| `p2_all_loops` | `R42_G_MACRO=71540597255072973208318622` | `R42_G_MACRO*(7583 + K_MACRO*(640+2*314+2*127+96+3) + K_MACRO*2^29*514 + 84142)` | 80862191140676468336388996234469576854918 |
| **DC-10 Total** | - | `sum(DC-10 rows)` | 1057931462827984955883759566134104971867412 |

### DC-11: `packed_word_lane_merge_overhead` (`lsel(8/16/32/64)=744/720/672/576`, `mmrg=24/48/96/192`, `DC-12` Eliminated)
| Group | Formula | Total Gates |
|---|---|---:|
| `p0_lane_merge_33` | `33 P0 domains` | 525052295398368 |
| `p0_extra_dc13_deficits` | `fv6+ring+s0inv+tsh local deficits` | 156334597070438 |
| `p1_contig_tsh_lsel` | `P1_G_WIN*(...)` (`P1_OUT_CAP_R12=256, S3_w9w8=256`, no `pick_w6`) | 2156740902912458930460304553885984000 |
| `p2_lane_merge_2` | `R42_G_MACRO*(2048*768 + 158976*672)` | 7755339558718510321382853221793792 |
| **DC-11 Total** | `sum(DC-11 rows)` | 2164496242471177440782368794000246598 |

- **Target compressions (`target_compressions`):** `(480000000 + 2*8) * 71540597255072973208318622 = 34339487827084583221160509893097952` calls at `N_42 = 72913` (`2503795075936218216404476257835450974176` gates). Hard-capped by `g_macro_n_g1>=R42_CAP_G1_MACRO`, `g_macro_n_w16>=R42_CAP_W16_MACRO`, and `g_macro_n_f67>=R42_CAP_F67_MACRO`.
- **Top startup OR (`top_turboshake_init_int64_or`):** `4 * 64 = 256` gates.

## 4. Explicit Heuristic Analysis (`H1-b0-uniform-cv1`, `H3-state-tail-lcb-4608`, `H4-phase1-2cell-v6-5b`, `H7-p2-caps-v6-5b`)

### H1-b0-uniform-cv1 (`role: score-critical`, `holdout_nonce: null`)
- Under the declared PRF heuristic, RFC 9861 TurboSHAKE128 blocks (`r=1344`, `0x1f`, 12 rounds) and Block-0 `CV_1` outputs behave as pseudorandom for counted events. Verified by `experiments/verify_r42_v6_5b_h1_prg.py`.

### H3-state-tail-lcb-4608 (`role: score-critical`, `holdout_nonce: null`)
- At `M=1`, `Cut#3 M=4` (`PREFER_D7_0`), `K_MACRO=4096`, `R42_G_MACRO=71540597255072973208318622`, evaluated over the lossless `4,608`-core `M#5` panel mixed with the lossless `160`-entry `K=5` `T_{7,sh}` table weighted by `r_si0=0.055, r_p4=0.143, r_m4=0.144` and strictly conservative single-fiber `PMF_0/PMF_NZ`. Single panel, not 256 iid panels; repeated trials over the same single panel add no extra statistical power. `p_1 = 0.416` (exact `0.416400`), `p_2_req = 0.938702`, `p_os99 = 0.957664`, `p_ps = 0.955391`, `p_cn = 0.955752`, `p_b10 = 0.957186`, `p_b10b = 0.962151`, `p_b99 = 0.962765`, `EmpBern = 0.963299`, `CS = 0.960931`, `DKW = 0.939299`, `Hoeff = 0.938702`, `p_2_mean = 0.966160`, `min7 = 0.938702`, `p_1 * min7 = 0.390500 > 0.39`. Verified by `experiments/verify_r42_v6_5b_h6_panel.py`.

### H4-phase1-2cell-v6-5b (`role: score-critical`, `holdout_nonce: null`)
- **Zero-double-count Phase-1 base-rate:** `1.4472` (single-`shi`) `* (128/2^32) * 2^-11.179348 * 2^-31.46 * (2^-30.533808 * 0.993) * 0.86315 * (0.6290*2^-32) * 1.6189 = 2^-129.836197` (`8.230196e-40`). Over `P1_G_WIN * WIN_OUT` outers, `lambda_1 = 0.538539`, `p_1_exact = 0.416400 >= 0.416`. Verified by `experiments/verify_r42_v6_5b_f7_jensen.py` and `experiments/verify_r42_v6_5b_consistency.py`.

### H7-p2-caps-v6-5b (`role: score-critical`, `holdout_nonce: null`)
- `experiments/verify_r42_v6_5b_h7_caps.py` verifies the assumption-free union bound across **all 27 enforced caps** under `1%` mean stress: `3` P2 macro caps using `4x` worst-case `MP_MAX_F67` for `Cut#3 M=4` (`CAP_F67=480000000`, `CAP_W16=256`, `CAP_G1=8`, `ln_gm_p_g1=-147.9`), `7` P1 window caps (`worst_p1w_ln=-30.69`), and `17` uniform `ring64x64` P1 subwindow Bernstein tails (`SB=2^28`, `worst_p1s_ln=-28.02`). Total cap-abort probability `<< 8e-5`.

## Auto-Generated Source-Level Operation Census (`gcc -E -P`)
- **Source:** `r42_v6_5b_05fe_k5.c` (SHA-256 `1912f0b0f9e2156907edfc053fd39caaeae330bf01a58a0420571b565cdbe083`), preprocessed `gcc -E -P -std=c99 -ffreestanding` (SHA-256 `b9bd057fa80d45e380e519022fa8487228b8cf0e55750be4852609e6920a909a`, `ptr_bits=64`). **Static syntactic upper-bound census per function body** (all macros expanded; `and` includes `&&`, `or` includes `||`, `eq` includes `==`/`!=`, `cmp` includes `<`/`<=`/`>`/`>=`, `sel` counts `?:`, `r`/`w` show `dyn/all` array subscripts where `dyn` excludes compile-time constant indices). `uframe = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (`0` for `always_inline` or `K_f=0`). **Exact anchor lines** map straight into `proof.md`.

### Table SC-1: Per-Function, Per-Op-Kind Source Census
| Function | Kind | C Lines | Proof Anchor | `add` | `sub` | `xor` | `and` | `or` | `eq` | `cmp` | `sel` | `r` (dyn/all) | `w` (dyn/all) | `uframe` (`K_f,W_a,W_r`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r42_v2_opt_adv_ex1_gen` | `always_inline` | `L214-L236` | `proof:874-896` | `0` | `0` | `28` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,1024,32`) |
| `r42_v2_opt_adv_ex1_u15_0_gen16` | `always_inline` | `L237-L258` | `proof:897-918` | `0` | `0` | `28` | `36` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,928,32`) |
| `r42_v2_opt_adv_ex1_u15_1_gen16` | `always_inline` | `L259-L280` | `proof:919-940` | `0` | `0` | `28` | `34` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,928,32`) |
| `r42_v5c_ring64x64_tick` | `always_inline` | `L282-L296` | `proof:942-956` | `1` | `0` | `0` | `2` | `2` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`152,224,0`) |
| `r42_v2_add_top3` | `always_inline` | `L311-L311` | `proof:971-971` | `1` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `r42_v2_rr` | `always_inline` | `L312-L312` | `proof:972-972` | `0` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,64,32`) |
| `r42_v2_S0` | `always_inline` | `L313-L313` | `proof:973-973` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`4,32,32`) |
| `r42_v2_S1` | `always_inline` | `L314-L314` | `proof:974-974` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`4,32,32`) |
| `r42_v2_s0` | `always_inline` | `L315-L315` | `proof:975-975` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`13,32,32`) |
| `r42_v2_s1` | `always_inline` | `L316-L316` | `proof:976-976` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`7,32,32`) |
| `r42_v2_CH` | `always_inline` | `L317-L317` | `proof:977-977` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`2,96,32`) |
| `r42_v2_init_b0_z14z15` | `always_inline` | `L343-L352` | `proof:1003-1012` | `3` | `5` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,128,0`) |
| `r42_v2_lin_xor_word` | `always_inline` | `L353-L361` | `proof:1013-1021` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,96,0`) |
| `r42_v2_flip_q5` | `always_inline` | `L362-L367` | `proof:1022-1027` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_flip_q4` | `always_inline` | `L368-L373` | `proof:1028-1033` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_flip_q3` | `always_inline` | `L374-L379` | `proof:1034-1039` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_sflip_gap` | `always_inline` | `L380-L388` | `proof:1040-1048` | `1` | `0` | `2` | `2` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`9,256,0`) |
| `r42_v2_sflip_hit` | `always_inline` | `L389-L396` | `proof:1049-1056` | `0` | `0` | `9` | `2` | `2` | `1` | `0` | `0` | `0/0` | `0/0` | `0` (`7,288,0`) |
| `r42_v2_r16_k5` | `always_inline` | `L397-L423` | `proof:1057-1083` | `0` | `0` | `9` | `12` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,256,0`) |
| `r42_v2_r16_step` | `always_inline` | `L424-L437` | `proof:1084-1097` | `8` | `5` | `10` | `6` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,224,192`) |
| `r42_v2_hoist_batch` | `always_inline` | `L438-L468` | `proof:1098-1128` | `20` | `0` | `6` | `6` | `0` | `0` | `1` | `0` | `1/5` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_hoist_sh` | `always_inline` | `L469-L486` | `proof:1129-1146` | `12` | `0` | `2` | `10` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,224,0`) |
| `r42_v2_r16_init` | `always_inline` | `L487-L498` | `proof:1147-1158` | `5` | `0` | `3` | `2` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,128,192`) |
| `csp_rr` | `always_inline` | `L504-L504` | `proof:1164-1164` | `0` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,64,32`) |
| `csp_S0` | `always_inline` | `L505-L505` | `proof:1165-1165` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`26,32,32`) |
| `csp_S1` | `always_inline` | `L506-L506` | `proof:1166-1166` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`26,32,32`) |
| `csp_s0` | `always_inline` | `L507-L507` | `proof:1167-1167` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,32,32`) |
| `csp_s1` | `always_inline` | `L508-L508` | `proof:1168-1168` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`15,32,32`) |
| `csp_ch` | `always_inline` | `L509-L509` | `proof:1169-1169` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`24,96,32`) |
| `csp_maj_x` | `always_inline` | `L510-L514` | `proof:1170-1174` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`25,160,32`) |
| `csp_csa32` | `always_inline` | `L515-L519` | `proof:1175-1179` | `0` | `0` | `4` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`18,224,0`) |
| `csp_csa_k32` | `always_inline` | `L520-L525` | `proof:1180-1185` | `0` | `0` | `2` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`4,224,0`) |
| `csp_add32_lsb0` | `always_inline` | `L526-L526` | `proof:1186-1186` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,64,32`) |
| `csp_add3v` | `always_inline` | `L527-L531` | `proof:1187-1191` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`35,96,32`) |
| `csp_add4v` | `always_inline` | `L532-L537` | `proof:1192-1197` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`7,128,32`) |
| `csp_add4_k` | `always_inline` | `L538-L544` | `proof:1198-1204` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`19,160,32`) |
| `csp_add3_k` | `always_inline` | `L545-L550` | `proof:1205-1210` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,128,32`) |
| `csp_add_top3` | `always_inline` | `L551-L554` | `proof:1211-1214` | `1` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`5,64,32`) |
| `r42_v2_eval_lane_opt` | `always_inline` | `L580-L668` | `proof:1240-1328` | `28` | `0` | `4` | `13` | `4` | `0` | `0` | `0` | `0/0` | `0/12` | `0` (`1,352,0`) |
| `r42_v2_eval_8lanes_t3_opt` | `always_inline` | `L669-L690` | `proof:1329-1350` | `2` | `1` | `0` | `1` | `5` | `7` | `1` | `0` | `1/14` | `0/0` | `0` (`1,128,0`) |
| `r42_v2_r41_w6p_full_opt_h` | `always_inline` | `L691-L713` | `proof:1351-1373` | `1` | `0` | `1` | `2` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,576,32`) |
| `S0` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`40,32,32`) |
| `S1` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`55,32,32`) |
| `rl32_1` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`39,32,32`) |
| `rr32_1` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`26,32,32`) |
| `s0` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`77,32,32`) |
| `s1` | `always_inline` | `L715-L715` | `proof:1375-1375` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`64,32,32`) |
| `CH` | `always_inline` | `L716-L716` | `proof:1376-1376` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`42,96,32`) |
| `MAJ` | `always_inline` | `L716-L716` | `proof:1376-1376` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`35,96,32`) |
| `bit_u64_const` | `always_inline` | `L716-L717` | `proof:1376-1377` | `0` | `0` | `0` | `7` | `0` | `0` | `0` | `6` | `0/0` | `0/0` | `0` (`1,96,32`) |
| `ds0_add` | `always_inline` | `L716-L716` | `proof:1376-1376` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`36,64,32`) |
| `ds1_add` | `always_inline` | `L716-L716` | `proof:1376-1376` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`20,64,32`) |
| `sha256_round` | `always_inline` | `L717-L717` | `proof:1377-1377` | `7` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`80,576,0`) |
| `bool_turboshake128_1344` | `always_inline` | `L741-L744` | `proof:1401-1404` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,512,0`) |
| `turboshake128_init_coins` | `noinline` | `L744-L745` | `proof:1404-1405` | `0` | `0` | `0` | `0` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,256,0`) |
| `turboshake128_block_1344` | `noinline` | `L745-L746` | `proof:1405-1406` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0/0` | `0/0` | `6` (`2,0,0`) |
| `compress42_reg` | `noinline` | `L751-L762` | `proof:1411-1422` | `86` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `6921` (`3,768,256`) |
| `store_u32_be` | `always_inline` | `L762-L762` | `proof:1422-1422` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/4` | `0` (`4,96,0`) |
| `bool_S0_64` | `always_inline` | `L764-L764` | `proof:1424-1424` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`17,32,32`) |
| `bool_bit_flip1` | `always_inline` | `L764-L764` | `proof:1424-1424` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_eq4_1` | `always_inline` | `L764-L764` | `proof:1424-1424` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc14` | `always_inline` | `L764-L764` | `proof:1424-1424` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc15` | `always_inline` | `L764-L764` | `proof:1424-1424` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc16` | `always_inline` | `L764-L764` | `proof:1424-1424` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_lfsr4` | `always_inline` | `L764-L764` | `proof:1424-1424` | `0` | `0` | `1` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_S1_64` | `always_inline` | `L765-L765` | `proof:1425-1425` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,32,32`) |
| `bool_el15_from_er15` | `always_inline` | `L771-L771` | `proof:1431-1431` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_inc19` | `always_inline` | `L771-L771` | `proof:1431-1431` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc28` | `always_inline` | `L771-L771` | `proof:1431-1431` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc29` | `always_inline` | `L771-L771` | `proof:1431-1431` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc36` | `always_inline` | `L771-L771` | `proof:1431-1431` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,64`) |
| `bool_s1_el15_from_er15` | `always_inline` | `L771-L771` | `proof:1431-1431` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_f13_step_k` | `always_inline` | `L772-L774` | `proof:1432-1434` | `0` | `0` | `38` | `38` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`64,96,32`) |
| `bool_f13_step_0` | `always_inline` | `L774-L774` | `proof:1434-1434` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_1` | `always_inline` | `L775-L775` | `proof:1435-1435` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_2` | `always_inline` | `L775-L775` | `proof:1435-1435` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_0` | `always_inline` | `L775-L775` | `proof:1435-1435` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_1` | `always_inline` | `L775-L775` | `proof:1435-1435` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_2` | `always_inline` | `L775-L775` | `proof:1435-1435` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_3` | `always_inline` | `L776-L776` | `proof:1436-1436` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_4` | `always_inline` | `L776-L776` | `proof:1436-1436` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_5` | `always_inline` | `L776-L776` | `proof:1436-1436` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_3` | `always_inline` | `L776-L776` | `proof:1436-1436` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_4` | `always_inline` | `L776-L776` | `proof:1436-1436` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_6` | `always_inline` | `L777-L777` | `proof:1437-1437` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_7` | `always_inline` | `L777-L777` | `proof:1437-1437` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_5` | `always_inline` | `L777-L777` | `proof:1437-1437` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_6` | `always_inline` | `L777-L777` | `proof:1437-1437` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_7` | `always_inline` | `L777-L777` | `proof:1437-1437` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_10` | `always_inline` | `L778-L778` | `proof:1438-1438` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_8` | `always_inline` | `L778-L778` | `proof:1438-1438` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_9` | `always_inline` | `L778-L778` | `proof:1438-1438` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_8` | `always_inline` | `L778-L778` | `proof:1438-1438` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_9` | `always_inline` | `L778-L778` | `proof:1438-1438` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_11` | `always_inline` | `L779-L779` | `proof:1439-1439` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_12` | `always_inline` | `L779-L779` | `proof:1439-1439` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_10` | `always_inline` | `L779-L779` | `proof:1439-1439` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_11` | `always_inline` | `L779-L779` | `proof:1439-1439` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_12` | `always_inline` | `L779-L779` | `proof:1439-1439` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_13` | `always_inline` | `L780-L780` | `proof:1440-1440` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_14` | `always_inline` | `L780-L780` | `proof:1440-1440` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_15` | `always_inline` | `L780-L780` | `proof:1440-1440` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_13` | `always_inline` | `L780-L780` | `proof:1440-1440` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_14` | `always_inline` | `L780-L780` | `proof:1440-1440` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_16` | `always_inline` | `L781-L781` | `proof:1441-1441` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_17` | `always_inline` | `L781-L781` | `proof:1441-1441` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_15` | `always_inline` | `L781-L781` | `proof:1441-1441` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_16` | `always_inline` | `L781-L781` | `proof:1441-1441` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_17` | `always_inline` | `L781-L781` | `proof:1441-1441` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_18` | `always_inline` | `L782-L782` | `proof:1442-1442` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_19` | `always_inline` | `L782-L782` | `proof:1442-1442` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_20` | `always_inline` | `L782-L782` | `proof:1442-1442` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_18` | `always_inline` | `L782-L782` | `proof:1442-1442` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_19` | `always_inline` | `L782-L782` | `proof:1442-1442` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_21` | `always_inline` | `L783-L783` | `proof:1443-1443` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_22` | `always_inline` | `L783-L783` | `proof:1443-1443` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_20` | `always_inline` | `L783-L783` | `proof:1443-1443` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_21` | `always_inline` | `L783-L783` | `proof:1443-1443` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_22` | `always_inline` | `L783-L783` | `proof:1443-1443` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_23` | `always_inline` | `L784-L784` | `proof:1444-1444` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_24` | `always_inline` | `L784-L784` | `proof:1444-1444` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_25` | `always_inline` | `L784-L784` | `proof:1444-1444` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_23` | `always_inline` | `L784-L784` | `proof:1444-1444` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_24` | `always_inline` | `L784-L784` | `proof:1444-1444` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_26` | `always_inline` | `L785-L785` | `proof:1445-1445` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_27` | `always_inline` | `L785-L785` | `proof:1445-1445` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_25` | `always_inline` | `L785-L785` | `proof:1445-1445` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_26` | `always_inline` | `L785-L785` | `proof:1445-1445` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_27` | `always_inline` | `L785-L785` | `proof:1445-1445` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_28` | `always_inline` | `L786-L786` | `proof:1446-1446` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_29` | `always_inline` | `L786-L786` | `proof:1446-1446` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_30` | `always_inline` | `L786-L786` | `proof:1446-1446` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_28` | `always_inline` | `L786-L786` | `proof:1446-1446` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_29` | `always_inline` | `L786-L786` | `proof:1446-1446` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_31` | `always_inline` | `L787-L787` | `proof:1447-1447` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_30` | `always_inline` | `L787-L787` | `proof:1447-1447` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_31` | `always_inline` | `L787-L787` | `proof:1447-1447` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bw_lsb_step_u32` | `always_inline` | `L792-L795` | `proof:1452-1455` | `0` | `0` | `10` | `32` | `20` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`4,384,64`) |
| `bw_lsb_rev_step_u32` | `always_inline` | `L796-L800` | `proof:1456-1460` | `0` | `0` | `8` | `49` | `21` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`2,384,64`) |
| `bw_step1_free_u32` | `always_inline` | `L800-L802` | `proof:1460-1462` | `0` | `0` | `4` | `23` | `3` | `0` | `0` | `13` | `0/0` | `0/0` | `0` (`1,480,480`) |
| `bw_stream_init` | `always_inline` | `L802-L803` | `proof:1462-1463` | `0` | `0` | `2` | `4` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,416,480`) |
| `bitwave_lsb_exists_full` | `noinline` | `L803-L805` | `proof:1463-1465` | `1` | `0` | `0` | `0` | `0` | `1` | `1` | `1` | `0/0` | `0/0` | `1446` (`2,416,32`) |
| `extract_lsbeq_fiber` | `noinline` | `L805-L836` | `proof:1465-1496` | `22` | `9` | `14` | `81` | `12` | `7` | `12` | `29` | `4/5` | `5/7` | `2022` (`2,608,32`) |
| `find_rch_all` | `noinline` | `L837-L880` | `proof:1497-1540` | `17` | `22` | `6` | `61` | `10` | `14` | `10` | `0` | `7/10` | `7/12` | `1350` (`2,384,32`) |
| `scan_ch_s0_all` | `noinline` | `L880-L925` | `proof:1540-1585` | `40` | `21` | `12` | `43` | `17` | `5` | `22` | `0` | `24/25` | `16/19` | `1350` (`2,384,32`) |
| `count_f7_v16` | `noinline` | `L925-L929` | `proof:1585-1589` | `1` | `0` | `0` | `8` | `4` | `14` | `0` | `0` | `9/9` | `0/0` | `483` (`1,96,160`) |
| `verify_phase1_core_r42` | `noinline` | `L930-L949` | `proof:1590-1609` | `94` | `35` | `30` | `38` | `47` | `9` | `1` | `2` | `4/170` | `0/74` | `867` (`1,256,288`) |
| `phase1_close_f14_survivor` | `noinline` | `L950-L1023` | `proof:1610-1683` | `46` | `155` | `3` | `26` | `1` | `13` | `22` | `3` | `5/60` | `0/0` | `99` (`1,0,32`) |
| `pp_popcnt32` | `always_inline` | `L1024-L1024` | `proof:1684-1684` | `4` | `1` | `0` | `5` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,32,32`) |
| `pp_xs32` | `always_inline` | `L1024-L1024` | `proof:1684-1684` | `0` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`14,32,32`) |
| `pp_naf_wt32` | `noinline` | `L1025-L1029` | `proof:1685-1689` | `5` | `3` | `0` | `4` | `0` | `0` | `2` | `1` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_signed_from_mask` | `noinline` | `L1029-L1032` | `proof:1689-1692` | `2` | `1` | `0` | `2` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `972` (`4,64,32`) |
| `pp_hash` | `always_inline` | `L1032-L1032` | `proof:1692-1692` | `2` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,32,32`) |
| `pp_s0inv_ch` | `noinline` | `L1032-L1032` | `proof:1692-1692` | `1` | `0` | `0` | `2` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_x3_get` | `noinline` | `L1032-L1034` | `proof:1692-1694` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_y3_get` | `noinline` | `L1034-L1036` | `proof:1694-1696` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_enum_dg` | `noinline/rec` | `L1037-L1043` | `proof:1697-1703` | `6` | `0` | `1` | `3` | `1` | `5` | `1` | `0` | `0/0` | `0/0` | `2994` (`6,160,32`) |
| `pp_f14_exact_sat` | `noinline` | `L1044-L1057` | `proof:1704-1717` | `7` | `1` | `4` | `21` | `3` | `4` | `3` | `0` | `3/3` | `4/4` | `99` (`1,128,32`) |
| `pp_find_w14_wit` | `noinline` | `L1058-L1058` | `proof:1718-1718` | `8` | `1` | `5` | `24` | `4` | `6` | `4` | `0` | `6/6` | `4/4` | `1554` (`6,64,32`) |
| `pp_sm64` | `always_inline` | `L1076-L1080` | `proof:1736-1740` | `1` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`15,64,64`) |
| `pp_add_c` | `always_inline` | `L1081-L1087` | `proof:1741-1747` | `2` | `0` | `1` | `4` | `2` | `2` | `1` | `0` | `0/0` | `0/0` | `0` (`4,192,32`) |
| `pp_gadd64` | `always_inline` | `L1088-L1092` | `proof:1748-1752` | `1` | `1` | `1` | `2` | `0` | `1` | `1` | `1` | `0/0` | `0/0` | `0` (`4,64,32`) |
| `pp_prop0` | `always_inline` | `L1093-L1113` | `proof:1753-1773` | `16` | `4` | `3` | `27` | `15` | `6` | `18` | `0` | `0/0` | `0/0` | `0` (`4,384,32`) |
| `pp_solve_fv6_cube` | `noinline` | `L1114-L1154` | `proof:1774-1814` | `16` | `1` | `3` | `18` | `11` | `3` | `13` | `5` | `12/12` | `6/13` | `5301` (`7,256,32`) |
| `pp_build_dp` | `always_inline` | `L1155-L1182` | `proof:1815-1842` | `11` | `1` | `10` | `18` | `12` | `21` | `7` | `4` | `1/2` | `2/2` | `0` (`2,160,64`) |
| `pp_ring_score_n` | `always_inline` | `L1184-L1198` | `proof:1844-1858` | `18` | `7` | `0` | `2` | `0` | `0` | `2` | `0` | `7/7` | `0/0` | `0` (`7,736,64`) |
| `pp_optimize_ring` | `noinline` | `L1199-L1297` | `proof:1859-1957` | `40` | `6` | `19` | `26` | `26` | `9` | `33` | `0` | `29/61` | `26/32` | `3` (`1,128,0`) |
| `pp_find_ds0_wit_exact` | `noinline` | `L1298-L1331` | `proof:1958-1991` | `12` | `1` | `3` | `14` | `6` | `4` | `10` | `1` | `10/10` | `6/13` | `99` (`1,64,32`) |
| `pp_derive_tsh_table` | `noinline` | `L1333-L1380` | `proof:1993-2040` | `57` | `9` | `1` | `28` | `4` | `13` | `37` | `2` | `29/35` | `34/36` | `3` (`1,0,0`) |
| `preprocess_derive_05fe_constants` | `noinline` | `L1381-L1521` | `proof:2041-2181` | `107` | `57` | `24` | `107` | `46` | `59` | `110` | `10` | `30/55` | `26/44` | `3` (`1,0,0`) |
| `bool_unpack_r42_outer_0` | `always_inline` | `L1522-L1522` | `proof:2182-2182` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,0,0`) |
| `bool_unpack_r42_outer_1` | `always_inline` | `L1523-L1523` | `proof:2183-2183` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_2` | `always_inline` | `L1524-L1524` | `proof:2184-2184` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_3` | `always_inline` | `L1525-L1525` | `proof:2185-2185` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_4` | `always_inline` | `L1526-L1526` | `proof:2186-2186` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_5` | `always_inline` | `L1527-L1527` | `proof:2187-2187` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_6` | `always_inline` | `L1528-L1528` | `proof:2188-2188` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_7` | `always_inline` | `L1529-L1529` | `proof:2189-2189` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_8` | `always_inline` | `L1530-L1530` | `proof:2190-2190` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_9` | `always_inline` | `L1531-L1531` | `proof:2191-2191` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `f13_leaf_v13` | `noinline` | `L1532-L1538` | `proof:2192-2198` | `1` | `2` | `1` | `0` | `2` | `0` | `1` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `_d3_f13_b0_init` | `always_inline` | `L1553-L1570` | `proof:2213-2230` | `0` | `0` | `26` | `32` | `10` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `_d3_run_f13_flat` | `always_inline` | `L1572-L1698` | `proof:2232-2358` | `5` | `0` | `10` | `5` | `0` | `0` | `5` | `5` | `0/0` | `0/0` | `0` (`6,32,0`) |
| `eq17_leaf_v13` | `always_inline` | `L1703-L1734` | `proof:2363-2394` | `0` | `33` | `3` | `13` | `4` | `2` | `0` | `4` | `0/10` | `0/0` | `0` (`1,0,0`) |
| `bool_add_b21` | `always_inline` | `L1739-L1739` | `proof:2399-2399` | `0` | `0` | `11` | `23` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_add_b25` | `always_inline` | `L1740-L1740` | `proof:2400-2400` | `0` | `0` | `7` | `15` | `7` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `opt_adv_00_r` | `always_inline` | `L1756-L1764` | `proof:2416-2424` | `0` | `0` | `20` | `36` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,896,32`) |
| `opt_adv_10_r` | `always_inline` | `L1765-L1775` | `proof:2425-2435` | `0` | `0` | `32` | `34` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1024,32`) |
| `opt_adv_01_r` | `always_inline` | `L1776-L1787` | `proof:2436-2447` | `0` | `0` | `38` | `32` | `24` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1152,32`) |
| `opt_adv_11_r` | `always_inline` | `L1788-L1799` | `proof:2448-2459` | `0` | `0` | `50` | `30` | `28` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1216,32`) |
| `opt_adv_ex1_gen` | `always_inline` | `L1804-L1813` | `proof:2464-2473` | `0` | `0` | `32` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `opt_adv_ex1_u16_0` | `always_inline` | `L1814-L1823` | `proof:2474-2483` | `0` | `0` | `20` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`12,992,32`) |
| `opt_adv_ex1_u16_1` | `always_inline` | `L1824-L1833` | `proof:2484-2493` | `0` | `0` | `20` | `34` | `26` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`12,992,32`) |
| `r42_v6_dfs_hi_merged` | `static` | `L1933-L2016` | `proof:2593-2676` | `11` | `8` | `871` | `764` | `85` | `4` | `10` | `12` | `0/0` | `0/0` | `1062` (`2,352,0`) |
| `dfs_dw7z_05fe_1f38115e_flat` | `noinline` | `L2017-L2086` | `proof:2677-2746` | `16` | `3` | `969` | `824` | `179` | `16` | `15` | `2` | `0/0` | `0/0` | `3` (`1,32,0`) |
| `bool_eval_outer_r42` | `always_inline` | `L2108-L2116` | `proof:2768-2776` | `15` | `64` | `41` | `20` | `10` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `phase1_eval_outer` | `noinline` | `L2116-L2116` | `proof:2776-2776` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_subwindow` | `noinline` | `L2118-L2121` | `proof:2778-2781` | `2` | `0` | `0` | `0` | `8` | `0` | `8` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_window` | `noinline` | `L2123-L2126` | `proof:2783-2786` | `1` | `0` | `0` | `0` | `1` | `0` | `2` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `phase1_collect_routeB_cores` | `noinline` | `L2126-L2131` | `proof:2786-2791` | `2` | `0` | `0` | `1` | `1` | `2` | `3` | `1` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `bool_add_const32_k` | `always_inline` | `L2132-L2132` | `proof:2792-2792` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_s0_61` | `always_inline` | `L2132-L2132` | `proof:2792-2792` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_s1_54` | `always_inline` | `L2132-L2132` | `proof:2792-2792` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_ctz64` | `always_inline` | `L2133-L2141` | `proof:2793-2801` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `confirm_full_r42` | `noinline` | `L2142-L2197` | `proof:2802-2857` | `55` | `41` | `12` | `17` | `9` | `16` | `7` | `1` | `1/1` | `0/0` | `99` (`1,1312,32`) |
| `confirm_candidate_r42` | `noinline` | `L2198-L2208` | `proof:2858-2868` | `13` | `32` | `0` | `0` | `0` | `1` | `0` | `0` | `0/0` | `0/0` | `99` (`1,768,32`) |
| `r42_v6_load_sib` | `noinline` | `L2209-L2216` | `proof:2869-2876` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `102` (`2,32,0`) |
| `r42_p2_m1_eval_q_h` | `always_inline` | `L2217-L2234` | `proof:2877-2894` | `1` | `2` | `0` | `1` | `0` | `3` | `2` | `0` | `0/0` | `0/0` | `0` (`4,1056,32`) |
| `run_window_r42` | `noinline` | `L2235-L2269` | `proof:2895-2929` | `7` | `0` | `0` | `6` | `0` | `3` | `8` | `1` | `0/36` | `9/9` | `99` (`1,0,32`) |
| `phase2_online_r42` | `noinline` | `L2270-L2280` | `proof:2930-2940` | `3` | `0` | `0` | `2` | `1` | `2` | `5` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `r42_dw7z_32br_attack` | `extern` | `L2281-L2287` | `proof:2941-2947` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,256,32`) |
| **TOTAL (211 fns)** | — | — | — | `864` | `537` | `3476` | `3637` | `1631` | `266` | `384` | `120` | `189/542` | `145/285` | `28131` |

### Table SC-2: 64-Bit Integer Operation Split (Subset of Table SC-1)
| Function | Proof Anchor | `add64` | `sub64` | `xor64` | `and64` | `or64` | `eq64` | `cmp64` | `sel64` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r42_v5c_ring64x64_tick` | `proof:942-956` | `1` | `0` | `0` | `2` | `2` | `0` | `0` | `0` |
| `r42_v2_lin_xor_word` | `proof:1013-1021` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q5` | `proof:1022-1027` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q4` | `proof:1028-1033` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q3` | `proof:1034-1039` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_sflip_hit` | `proof:1049-1056` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` |
| `r42_v2_r16_step` | `proof:1084-1097` | `4` | `2` | `7` | `1` | `0` | `0` | `0` | `0` |
| `r42_v2_hoist_sh` | `proof:1129-1146` | `11` | `0` | `2` | `7` | `0` | `0` | `0` | `0` |
| `r42_v2_r16_init` | `proof:1147-1158` | `2` | `0` | `3` | `2` | `0` | `0` | `0` | `0` |
| `csp_csa32` | `proof:1175-1179` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` |
| `csp_csa_k32` | `proof:1180-1185` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_eval_lane_opt` | `proof:1240-1328` | `3` | `0` | `3` | `4` | `3` | `0` | `0` | `0` |
| `r42_v2_eval_8lanes_t3_opt` | `proof:1329-1350` | `1` | `1` | `0` | `1` | `1` | `0` | `0` | `0` |
| `sha256_round` | `proof:1377-1377` | `6` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `bool_turboshake128_1344` | `proof:1401-1404` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` |
| `turboshake128_block_1344` | `proof:1405-1406` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` |
| `bool_inc36` | `proof:1431-1431` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` |
| `bw_lsb_step_u32` | `proof:1452-1455` | `0` | `0` | `0` | `8` | `8` | `0` | `0` | `8` |
| `bw_lsb_rev_step_u32` | `proof:1456-1460` | `0` | `0` | `0` | `12` | `8` | `0` | `0` | `8` |
| `bw_step1_free_u32` | `proof:1460-1462` | `0` | `0` | `0` | `4` | `2` | `0` | `0` | `0` |
| `bitwave_lsb_exists_full` | `proof:1463-1465` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `extract_lsbeq_fiber` | `proof:1465-1496` | `1` | `0` | `1` | `6` | `3` | `1` | `0` | `0` |
| `find_rch_all` | `proof:1497-1540` | `2` | `0` | `0` | `0` | `0` | `1` | `2` | `0` |
| `scan_ch_s0_all` | `proof:1540-1585` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `phase1_close_f14_survivor` | `proof:1610-1683` | `0` | `0` | `0` | `0` | `0` | `0` | `9` | `0` |
| `pp_sm64` | `proof:1736-1740` | `1` | `0` | `3` | `0` | `0` | `0` | `0` | `0` |
| `pp_add_c` | `proof:1741-1747` | `0` | `0` | `0` | `0` | `2` | `0` | `0` | `0` |
| `pp_gadd64` | `proof:1748-1752` | `0` | `0` | `1` | `2` | `0` | `1` | `0` | `1` |
| `pp_solve_fv6_cube` | `proof:1774-1814` | `0` | `0` | `1` | `3` | `1` | `0` | `0` | `2` |
| `pp_build_dp` | `proof:1815-1842` | `2` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `pp_ring_score_n` | `proof:1844-1858` | `5` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `pp_optimize_ring` | `proof:1859-1957` | `1` | `0` | `3` | `12` | `0` | `0` | `8` | `0` |
| `pp_find_ds0_wit_exact` | `proof:1958-1991` | `0` | `0` | `1` | `2` | `0` | `0` | `0` | `0` |
| `pp_derive_tsh_table` | `proof:1993-2040` | `0` | `1` | `0` | `0` | `0` | `0` | `2` | `0` |
| `bool_unpack_r42_outer_0` | `proof:2182-2182` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_1` | `proof:2183-2183` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_2` | `proof:2184-2184` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_3` | `proof:2185-2185` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_4` | `proof:2186-2186` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_5` | `proof:2187-2187` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_6` | `proof:2188-2188` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_7` | `proof:2189-2189` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_8` | `proof:2190-2190` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_9` | `proof:2191-2191` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `f13_leaf_v13` | `proof:2192-2198` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `r42_v6_dfs_hi_merged` | `proof:2593-2676` | `0` | `0` | `0` | `0` | `4` | `0` | `0` | `0` |
| `dfs_dw7z_05fe_1f38115e_flat` | `proof:2677-2746` | `0` | `0` | `0` | `0` | `36` | `0` | `0` | `0` |
| `phase1_run_subwindow` | `proof:2778-2781` | `1` | `0` | `0` | `0` | `0` | `0` | `3` | `0` |
| `phase1_run_window` | `proof:2783-2786` | `1` | `0` | `0` | `0` | `0` | `0` | `2` | `0` |
| `phase1_collect_routeB_cores` | `proof:2786-2791` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |
| `bool_ctz64` | `proof:2793-2801` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` |
| `phase2_online_r42` | `proof:2930-2940` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |

### Table SC-3: Addressed-Memory Array & Dynamic Subscript Domain Map
> *Fill index-to-256b-word mapping and lane-selection/write-mask circuit justification for every row with `ab >= 10` or packed sub-words before submitting.*
| Array | Scope | Type | Len | `ab` | `r` (dyn/const) | `w` (dyn/const) | Decl Anchor | Accessing Functions | Sample Dynamic Indices |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `g_pp_x3_k[512]` | `global` | `u32` (32b) | `512` | `9` | `1/0` | `2/0` | `proof:681-681` | `pp_x3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_x3_v[512]` | `global` | `u16` (16b) | `512` | `9` | `3/0` | `2/0` | `proof:681-681` | `pp_x3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_x3[256]` | `global` | `u32` (32b) | `256` | `8` | `3/0` | `1/0` | `proof:681-681` | `preprocess_derive_05fe_constants` | `j` |
| `g_pp_y3_k[256]` | `global` | `u32` (32b) | `256` | `8` | `1/0` | `2/0` | `proof:681-681` | `pp_y3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_y3_v[256]` | `global` | `u16` (16b) | `256` | `8` | `3/0` | `2/0` | `proof:681-681` | `pp_y3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_r12_buf[256]` | `global` | `w256_u32_t` (256b) | `256` | `8` | `1/0` | `0/0` | `proof:862-862` | `phase1_close_f14_survivor` | `i12` |
| `g_pp_tsh_d7_0[96]` | `global` | `u32` (32b) | `96` | `7` | `2/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_d7_1[96]` | `global` | `u32` (32b) | `96` | `7` | `1/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_sh[96]` | `global` | `u32` (32b) | `96` | `7` | `4/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `phase1_close_f14_survivor`, `pp_derive_tsh_table` | `idx`, `sv.b01*3u+si`, `base` |
| `g_pp_tsh_w6[96]` | `global` | `u32` (32b) | `96` | `7` | `2/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_w7_0[96]` | `global` | `u32` (32b) | `96` | `7` | `1/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_w7_1[96]` | `global` | `u32` (32b) | `96` | `7` | `1/0` | `3/0` | `proof:716-716` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_y3[128]` | `global` | `u32` (32b) | `128` | `7` | `4/0` | `1/0` | `proof:681-681` | `preprocess_derive_05fe_constants` | `k` |
| `g_s3_dp[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:866-866` | `scan_ch_s0_all` | `idx`, `init_s`, `(b<<3u)|s` |
| `g_s3_valid[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:866-866` | `scan_ch_s0_all` | `idx`, `(11u<<3u)|s`, `((b+1u)<<3u)|ns` |
| `dp[33]` | `find_rch_all` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:1497-1497` | `find_rch_all` | `i`, `i+1u` |
| `stk_a[33]` | `find_rch_all` | `u32` (32b) | `33` | `6` | `1/1` | `1/1` | `proof:1497-1497` | `find_rch_all` | `sp+1u`, `sp` |
| `stk_s[33]` | `find_rch_all` | `u8` (8b) | `33` | `6` | `1/0` | `1/1` | `proof:1497-1497` | `find_rch_all` | `sp`, `sp+1u` |
| `stk_w[33]` | `find_rch_all` | `u8` (8b) | `33` | `6` | `1/0` | `2/1` | `proof:1497-1497` | `find_rch_all` | `sp`, `sp+1u` |
| `val[33]` | `find_rch_all` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:1497-1497` | `find_rch_all` | `i+1u`, `i`, `sp+1u` |
| `g_s3_stk_acc[64]` | `global` | `w256_u32_t` (256b) | `64` | `6` | `1/1` | `1/1` | `proof:866-866` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_st[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `1/1` | `proof:866-866` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_u[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `2/1` | `proof:866-866` | `scan_ch_s0_all` | `sp` |
| `cn[64]` | `pp_derive_tsh_table` | `u16` (16b) | `64` | `6` | `4/0` | `2/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `nv`, `j` |
| `cp[64]` | `pp_derive_tsh_table` | `u16` (16b) | `64` | `6` | `3/0` | `2/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `f`, `nv`, `j` |
| `vs[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `7/0` | `1/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `j`, `nv` |
| `wn[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `2/0` | `2/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `nv`, `j` |
| `wp[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `2/0` | `1/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `nv`, `j` |
| `stk_um[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_uv[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_zm[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_zv[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | `sp` |
| `k6w[64]` | `pp_optimize_ring` | `u32` (32b) | `64` | `6` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `m` |
| `stk_um[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1774-1774` | `pp_solve_fv6_cube` | `sp` |
| `stk_uv[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1774-1774` | `pp_solve_fv6_cube` | `sp` |
| `stk_zm[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1774-1774` | `pp_solve_fv6_cube` | `sp` |
| `stk_zv[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1774-1774` | `pp_solve_fv6_cube` | `sp` |
| `g_ext_reach[32]` | `global` | `w256_u64_t` (256b) | `32` | `5` | `1/0` | `1/1` | `proof:865-865` | `extract_lsbeq_fiber` | `b+1u`, `b` |
| `g_ext_stk_su[32]` | `global` | `w256_u8_t` (256b) | `32` | `5` | `1/0` | `2/1` | `proof:865-865` | `extract_lsbeq_fiber` | `sp` |
| `g_ext_valid[32]` | `global` | `w256_u64_t` (256b) | `32` | `5` | `1/1` | `1/0` | `proof:865-865` | `extract_lsbeq_fiber` | `b`, `sp+1u` |
| `g_pp_s0inv_rows[32]` | `global` | `u32` (32b) | `32` | `5` | `0/0` | `1/0` | `proof:689-689` | `preprocess_derive_05fe_constants` | `r` |
| `g_pp_wf_wit[32]` | `global` | `u32` (32b) | `32` | `5` | `3/0` | `1/0` | `proof:682-682` | `count_f7_v16`, `pp_derive_tsh_table`, `preprocess_derive_05fe_constants` | `b01`, `bi` |
| `d0[32]` | `pp_build_dp` | `u32` (32b) | `32` | `5` | `0/1` | `1/0` | `proof:1815-1815` | `pp_build_dp` | `st` |
| `piv[32]` | `pp_f14_exact_sat` | `u32` (32b) | `32` | `5` | `2/0` | `2/0` | `proof:1704-1704` | `pp_f14_exact_sat` | `b`, `pb` |
| `rhs[32]` | `pp_f14_exact_sat` | `u8` (8b) | `32` | `5` | `1/0` | `2/0` | `proof:1704-1704` | `pp_f14_exact_sat` | `b`, `pb` |
| `B[32]` | `pp_find_ds0_wit_exact` | `u64` (64b) | `32` | `5` | `6/0` | `2/0` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | `i`, `x`, `r` |
| `piv[32]` | `pp_find_w14_wit` | `u32` (32b) | `32` | `5` | `4/0` | `2/0` | `proof:1718-1718` | `pp_find_w14_wit` | `b`, `pb` |
| `rhs[32]` | `pp_find_w14_wit` | `u8` (8b) | `32` | `5` | `2/0` | `2/0` | `proof:1718-1718` | `pp_find_w14_wit` | `b`, `pb` |
| `B[32]` | `pp_solve_fv6_cube` | `u64` (64b) | `32` | `5` | `8/0` | `2/0` | `proof:1774-1774` | `pp_solve_fv6_cube` | `i`, `x`, `r` |
| `aug_l[32]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `32` | `5` | `7/0` | `5/0` | `proof:2041-2041` | `preprocess_derive_05fe_constants` | `r`, `pv`, `c` |
| `aug_r[32]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `32` | `5` | `5/0` | `4/0` | `proof:2041-2041` | `preprocess_derive_05fe_constants` | `r`, `c`, `pv` |
| `K[19]` | `r42_v2_hoist_batch` | `u32` (32b) | `19` | `5` | `1/4` | `0/0` | `proof:1098-1098` | `r42_v2_hoist_batch` | `r` |
| `g_s3_chd[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:865-865` | `scan_ch_s0_all` | `b` |
| `g_s3_dw_hi[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:865-865` | `scan_ch_s0_all` | `b` |
| `g_s3_k_lo[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:865-865` | `scan_ch_s0_all` | `b` |
| `g_s3_s0L_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:865-865` | `scan_ch_s0_all` | `b` |
| `g_s3_s0R_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:866-866` | `scan_ch_s0_all` | `b` |
| `top_ca[16]` | `pp_optimize_ring` | `u32` (32b) | `16` | `4` | `1/0` | `2/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi`, `ti` |
| `top_ce[16]` | `pp_optimize_ring` | `u32` (32b) | `16` | `4` | `1/0` | `2/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi`, `ti` |
| `top_sc[16]` | `pp_optimize_ring` | `u64` (64b) | `16` | `4` | `3/0` | `2/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi` |
| `t_n0[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:2041-2041` | `preprocess_derive_05fe_constants` | `nt`, `z` |
| `t_n1[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:2041-2041` | `preprocess_derive_05fe_constants` | `nt`, `z` |
| `t_vals[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `2/0` | `1/0` | `proof:2041-2041` | `preprocess_derive_05fe_constants` | `z`, `nt` |
| `g_pp_img[8]` | `global` | `u32` (32b) | `8` | `3` | `4/13` | `1/0` | `proof:681-681` | `preprocess_derive_05fe_constants` | `m`, `a`, `b` |
| `cA[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `4/0` | `0/0` | `proof:1859-1859` | `pp_optimize_ring` | `q` |
| `cE[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `4/0` | `0/0` | `proof:1859-1859` | `pp_optimize_ring` | `q` |
| `fin_ca[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `3/1` | `3/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi`, `fi` |
| `fin_ce[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `3/1` | `3/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi`, `fi` |
| `fin_sc[6]` | `pp_optimize_ring` | `u64` (64b) | `6` | `3` | `3/0` | `2/0` | `proof:1859-1859` | `pp_optimize_ring` | `i`, `wi` |
| `k6[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/0` | `3/0` | `proof:1859-1859` | `pp_optimize_ring` | `nk++`, `b` |
| `pm[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `0/12` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `i` |
| `vhi[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/0` | `0/0` | `proof:1859-1859` | `pp_optimize_ring` | `i` |
| `vlo[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/6` | `0/0` | `proof:1859-1859` | `pp_optimize_ring` | `i` |
| `qseq[8]` | `r42_v2_eval_8lanes_t3_opt` | `csp_u32` (32b) | `8` | `3` | `1/0` | `0/0` | `proof:1329-1329` | `r42_v2_eval_8lanes_t3_opt` | `idx` |
| `g_pp_d13[4]` | `global` | `u32` (32b) | `4` | `2` | `5/10` | `0/4` | `proof:713-713` | `confirm_full_r42`, `eq17_leaf_v13`, `extract_lsbeq_fiber`, `phase1_close_f14_survivor` (+2) | `g_p1_d13_id`, `d13_id`, `di` |
| `g_pp_d13_imj0[4]` | `global` | `u32` (32b) | `4` | `2` | `1/4` | `0/4` | `proof:713-713` | `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_d13_imj1[4]` | `global` | `u32` (32b) | `4` | `2` | `1/2` | `0/4` | `proof:713-713` | `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_w18[4]` | `global` | `u32` (32b) | `4` | `2` | `3/0` | `1/0` | `proof:713-713` | `pp_optimize_ring`, `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id`, `ci&3u`, `di` |
| `m1_cid[4]` | `phase1_close_f14_survivor` | `u32` (32b) | `4` | `2` | `1/0` | `0/0` | `proof:1610-1610` | `phase1_close_f14_survivor` | `m1i` |
| `m1_xor[4]` | `phase1_close_f14_survivor` | `u32` (32b) | `4` | `2` | `1/0` | `0/0` | `proof:1610-1610` | `phase1_close_f14_survivor` | `m1i` |
| `coh_salt[3]` | `pp_optimize_ring` | `u64` (64b) | `3` | `2` | `2/0` | `0/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci%3u` |
| `tA0[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `tAL14[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `tAL15[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `tE0[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `tEL14[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `tEL15[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `twh[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1859-1859` | `pp_optimize_ring` | `ci` |
| `h6[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `h7[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hb[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hc[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hd6[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hd7[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hm[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hsh[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `hx[4]` | `run_window_r42` | `u32` (32b) | `4` | `2` | `0/4` | `1/0` | `proof:2895-2895` | `run_window_r42` | `si_` |
| `sc_sel[2]` | `pp_derive_tsh_table` | `u64` (64b) | `2` | `1` | `3/0` | `4/0` | `proof:1993-1993` | `pp_derive_tsh_table` | `q`, `q-1u`, `pos` |
| `sel[2]` | `pp_derive_tsh_table` | `u32` (32b) | `2` | `1` | `4/6` | `4/2` | `proof:1993-1993` | `pp_derive_tsh_table` | `q`, `q-1u`, `pos` |
| `g_s3_union[256]` | `global` | `w256_u32_t` (256b) | `256` | `8` | `0/0` | `0/0` | `proof:862-862` | — | — |
| `g_r42_out_m0[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:868-868` | — | — |
| `g_r42_out_m1[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:868-868` | — | — |
| `uq[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `0/0` | `0/1` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | — |
| `zq[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `0/0` | `0/2` | `proof:1958-1958` | `pp_find_ds0_wit_exact` | — |
| `uq[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `0/0` | `0/1` | `proof:1774-1774` | `pp_solve_fv6_cube` | — |
| `zq[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `0/0` | `0/2` | `proof:1774-1774` | `pp_solve_fv6_cube` | — |
| `ML[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:1590-1590` | `verify_phase1_core_r42` | — |
| `MR[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:1590-1590` | `verify_phase1_core_r42` | — |
| `WL[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/20` | `0/0` | `proof:1610-1610` | `phase1_close_f14_survivor` | — |
| `WR[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/6` | `0/0` | `proof:1610-1610` | `phase1_close_f14_survivor` | — |
| `o12[12]` | `r42_v2_eval_8lanes_t3_opt` | `csp_u32` (32b) | `12` | `4` | `0/13` | `0/0` | `proof:1329-1329` | `r42_v2_eval_8lanes_t3_opt` | — |
| `g_pp_w14_t[8]` | `global` | `u32` (32b) | `8` | `3` | `0/6` | `0/6` | `proof:713-713` | `eq17_leaf_v13`, `preprocess_derive_05fe_constants` | — |
| `S6[8]` | `phase1_close_f14_survivor` | `u32` (32b) | `8` | `3` | `0/29` | `0/0` | `proof:1610-1610` | `phase1_close_f14_survivor` | — |
| `pv[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `0/12` | `0/6` | `proof:1859-1859` | `pp_optimize_ring` | — |
| `L[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/25` | `0/8` | `proof:1590-1590` | `verify_phase1_core_r42` | — |
| `R[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/11` | `0/8` | `proof:1590-1590` | `verify_phase1_core_r42` | — |
| `g_v6_sib[4]` | `global` | `r42_v6_sib_t` (1408b) | `4` | `2` | `0/0` | `0/0` | `proof:856-856` | — | — |

### Table SC-4: Target Compression Call-Site & Multiplicity Guard Audit
| Callee | Caller | In Loop? | Guard Before? | Return After? | Anchor | Snippet |
|---|---|---:|---:|---:|---:|---|
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:2851-2851` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:2851-2851` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `r42_p2_m1_eval_q_h` | `no` | `False` | `True` | `proof:2893-2893` | `state8_t cv1=compress42_reg(iv,b0);` |

## 5. Verbatim Standalone C99 Source (`r42_v6_5b_05fe_k5.c`, SHA-256 `1912f0b0f9e2156907edfc053fd39caaeae330bf01a58a0420571b565cdbe083`)

```c
/*r42_v6_5b_05fe_k5.c: SHA-256 R=42 0x05fe0000 M=1 K=5 Route-B v6-5b (b28 merge + b1617_XOR1 + B_PRE surgery + csa_synth + Cut#3 M=4 + PREFER_D7_0 + eq12c256 + S3c128 + 22 uniform caps) mem=20 adv=0*/
#ifndef R42_V6_MODE1_K
#define R42_V6_MODE1_K 1u
#endif
#ifndef R42_V6_B1617_XOR1
#define R42_V6_B1617_XOR1 1u
#endif
#ifndef R42_V6_KILL_B13F1
#define R42_V6_KILL_B13F1 0u
#endif
#ifndef R42_V6_CUT3_M
#define R42_V6_CUT3_M 4u
#endif
#if (R42_V6_MODE1_K != 1u) && (R42_V6_MODE1_K != 2u) && (R42_V6_MODE1_K != 4u)
#error "R42_V6_MODE1_K must be 1, 2, or 4"
#endif
#if R42_V6_B1617_XOR1 && R42_V6_KILL_B13F1
#error "Enable at most one of R42_V6_B1617_XOR1 or R42_V6_KILL_B13F1"
#endif
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit[32] __attribute__((aligned(32)));static u32 g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW14 g_pp_dw_m4
#define R42_DW12 g_pp_dw_m6
static u32 g_pp_s0inv_rows[32] __attribute__((aligned(32)));
static u32 g_pp_fv_base_0,g_pp_fv_base_1,g_pp_fm6_mask,g_pp_d15_b0,g_pp_d15_b1,g_pp_d15_diff,g_pp_de15_xor,g_pp_s1_de15_xor;
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
#define CORE_ME4_2Q g_pp_core_me4_2q
#define CORE_VE4_2Q g_pp_core_ve4_2q
#define CORE_M_A19 g_pp_core_m_a19
#define CORE_A1_19 g_pp_core_a1_19
#define CORE_A2_19 g_pp_core_a2_19
#define CORE_M_E20 g_pp_core_m_e20
#define CORE_E1_20 g_pp_core_e1_20
#define CORE_E2_20 g_pp_core_e2_20
#define CORE_M_E19 g_pp_core_m_e19
#define CORE_E1_19 g_pp_core_e1_19
#define CORE_E2_19 g_pp_core_e2_19
#define CORE_DE18 g_pp_core_de18
#define CG25_C0M g_pp_cg25_mask_u0
#define CG25_C0V g_pp_cg25_val_u0
#define CG25_C2M g_pp_cg25_mask_u2
#define CG25_C2V g_pp_cg25_val_u2
#define CG25_C4V g_pp_cg25_mask_u4
static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
#define R42_NSH 3u
#define R42_TSH_LEN 96u
static u32 g_pp_tsh_sh[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w6[R42_TSH_LEN] __attribute__((aligned(32)));
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x00002000u
#define P1_SUB_BLKS 268435456ULL
#define P1_N_SUB 4053239664633446ULL
#define P1_SUB_CAP_B16 239634015u
#define P1_SUB_CAP_Q 295263789u
#define P1_SUB_CAP_P15 446306046u
#define P1_SUB_CAP_P16 1040347434u
#define P1_SUB_CAP_EX1 928051872u
#define P1_SUB_CAP_AHI 848108639u
#define P1_SUB_CAP_AEXG 746244341u
#define P1_SUB_CAP_ALO 1034682025u
#define P1_SUB_CAP_B4 21396051u
#define P1_SUB_CAP_B19 138814858u
#define P1_SUB_CAP_B20 171769598u
#define P1_SUB_CAP_B23 172306994u
#define P1_SUB_CAP_B24 85417798u
#define P1_SUB_CAP_B10C 85458007u
#define P1_SUB_CAP_B10I 9423826u
#define P1_SUB_CAP_EQ17 6168002u
#define P1_SUB_CAP_D3_STEP 189925282u
#define P1_CAP_F14 3002543549414752256ULL
#define P1_CAP_EQ12 1294703241224165ULL
#define P1_CAP_R11 40647367786ULL
#define P1_OUT_CAP_R12 256u
#define P1_OUT_CAP_R11 64u
#define P1_OUT_CAP_R10 16u
#define P1_CAP_R10 498705ULL
#define P1_CAP_S3 256ULL
#define P1_CAP_R8 2048ULL
#define P1_CAP_F7 16384ULL
#define P1_D_MAX_HOST 65536u
#define P1_OUT_CAP_HOST 4096u
#define P1_DFS_ITERS_HOST 4194304u
#define P1_FIBER_MASK 0xFFFFFFFFu
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 128u
#define R42_K_MACRO 4096u
#define R42_MAX_CORES 1u
#define R42_CAP_F67_MACRO 480000000u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_G1_MACRO 8u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 60140247406174ULL
#define R42_G_MACRO_HI 3878223ULL
#define R42_G_MACRO_LO 10113298894811460254ULL
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K_0 0x428a2f98u
#define SHA256_K_1 0x71374491u
#define SHA256_K_2 0xb5c0fbcfu
#define SHA256_K_3 0xe9b5dba5u
#define SHA256_K_4 0x3956c25bu
#define SHA256_K_5 0x59f111f1u
#define SHA256_K_6 0x923f82a4u
#define SHA256_K_7 0xab1c5ed5u
#define SHA256_K_8 0xd807aa98u
#define SHA256_K_9 0x12835b01u
#define SHA256_K_10 0x243185beu
#define SHA256_K_11 0x550c7dc3u
#define SHA256_K_12 0x72be5d74u
#define SHA256_K_13 0x80deb1feu
#define SHA256_K_14 0x9bdc06a7u
#define SHA256_K_15 0xc19bf174u
#define SHA256_K_16 0xe49b69c1u
#define SHA256_K_17 0xefbe4786u
#define SHA256_K_18 0x0fc19dc6u
#define SHA256_K_19 0x240ca1ccu
#define SHA256_K_20 0x2de92c6fu
#define SHA256_K_21 0x4a7484aau
#define SHA256_K_22 0x5cb0a9dcu
#define SHA256_K_23 0x76f988dau
#define SHA256_K_24 0x983e5152u
#define SHA256_K_25 0xa831c66du
#define SHA256_K_26 0xb00327c8u
#define SHA256_K_27 0xbf597fc7u
#define SHA256_K_28 0xc6e00bf3u
#define SHA256_K_29 0xd5a79147u
#define SHA256_K_30 0x06ca6351u
#define SHA256_K_31 0x14292967u
#define SHA256_K_32 0x27b70a85u
#define SHA256_K_33 0x2e1b2138u
#define SHA256_K_34 0x4d2c6dfcu
#define SHA256_K_35 0x53380d13u
#define SHA256_K_36 0x650a7354u
#define SHA256_K_37 0x766a0abbu
#define SHA256_K_38 0x81c2c92eu
#define SHA256_K_39 0x92722c85u
#define SHA256_K_40 0xa2bfe8a1u
#define SHA256_K_41 0xa81a664bu
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id,sh,shi;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;_Static_assert(sizeof(w256_u1_t)== 32u,"w256_u1_t must be one 256-bit word");_Static_assert(sizeof(w256_u8_t)== 32u,"w256_u8_t must be one 256-bit word");_Static_assert(sizeof(w256_u32_t)== 32u,"w256_u32_t must be one 256-bit word");_Static_assert(sizeof(w256_u64_t)== 32u,"w256_u64_t must be one 256-bit word");static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 1ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
static union{
struct{
u32 ht_k[32768] __attribute__((aligned(32)));
u16 ht_c[32768] __attribute__((aligned(32)));
u32 ht_ab[32768] __attribute__((aligned(32)));
}p0;
struct{

w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
w256_u32_t r11_buf[P1_OUT_CAP_R11] __attribute__((aligned(32)));
w256_u32_t r10_buf[P1_OUT_CAP_R10] __attribute__((aligned(32)));
}p12;
}g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena.p12)<= sizeof(g_arena.p0),"g_r13_buf fits inside dead g_pp_ht_*");
_Static_assert((sizeof(g_arena.p0.ht_k)% 32u)== 0u &&(sizeof(g_arena.p0.ht_c)% 32u)== 0u,"g_pp_ht_* base-32B aligned (sizes % 32 == 0)");
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
static u32 g_c_C7B=0u,g_c_C6B=0u,g_c_CGIV=0u,g_c_M54X=0u,g_c_CH54B=0u,g_c_CH54X=0u;
static u32 g_c_S6_0=0u,g_c_S6_1=0u,g_c_S6_2=0u,g_c_S6_3=0u,g_c_S6_4=0u,g_c_S6_5=0u,g_c_S6_6=0u,g_c_S6_7=0u;
static u32 g_c_WL_6=0u,g_c_WL_7=0u,g_c_WL_8=0u,g_c_WL_9=0u,g_c_WL_10=0u,g_c_WL_11=0u,g_c_WL_12=0u,g_c_WL_13=0u,g_c_WL_14=0u,g_c_WL_15=0u,g_c_W16=0u;
static u32 g_c_WR_8=0u,g_c_WR_9=0u,g_c_WR_10=0u;
static u32 g_c_L17_0=0u,g_c_L17_1=0u,g_c_L17_2=0u,g_c_L17_3=0u,g_c_L17_4=0u,g_c_L17_5=0u,g_c_L17_6=0u,g_c_L17_7=0u;
static u32 g_c_B01=0u,g_c_D13_ID=0u,g_c_D7=0u,g_c_D6=0u,g_c_SH=0u;
static u32 g_p1_dw12=0u,g_p1_w17_ref=0u,g_p1_ci=0u;
static u32 g_c_D12=0u,g_c_W17_REF=0u,g_c_CI=0u;
#define R42_V6_NSIB_MAX R42_V6_CUT3_M
typedef struct {
    u32 C7B,C6B,CGIV,M54X,CH54B,CH54X;
    u32 S6_0,S6_1,S6_2,S6_3,S6_4,S6_5,S6_6,S6_7;
    u32 WL_6,WL_7,WL_8,WL_9,WL_10,WL_11,WL_12,WL_13,WL_14,WL_15,W16;
    u32 WR_8,WR_9,WR_10;
    u32 L17_0,L17_1,L17_2,L17_3,L17_4,L17_5,L17_6,L17_7;
    u32 B01,D13_ID,D7,D6,SH,D12,W17_REF,CI;
} r42_v6_sib_t;
static r42_v6_sib_t g_v6_sib[R42_V6_NSIB_MAX] __attribute__((aligned(32)));
static u32 g_v6_nsib=0u,g_v6_has_d7_0=0u,g_v6_cur_sib=0u;

#define g_r13_buf g_arena.p12.r13_buf
#define g_r11_buf g_arena.p12.r11_buf
#define g_r10_buf g_arena.p12.r10_buf
static u32 g_ncores=0u;static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[2u*P1_S3_ROOT_CAP] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[P1_S3_ROOT_CAP])
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[32] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[32] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;
static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u,g_p2_b0_c3=0u;
u8 g_r42_out_m0[128] __attribute__((aligned(32)));u8 g_r42_out_m1[128] __attribute__((aligned(32)));u32 g_r42_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
#ifndef R42_V2_P1_CUTS_C_INC
#define R42_V2_P1_CUTS_C_INC
#define R42_V2_P1_AI static inline __attribute__((always_inline))
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_gen(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k6, u32 k7, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh,
    u32 u15, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_u15_0_gen16(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
R42_V2_P1_AI u32 r42_v2_opt_adv_ex1_u15_1_gen16(
    u32 cs, u32 x0, u32 x1, u32 x2, u32 x3,
    u32 bA7L, u32 bA7R, u32 x4, u32 x5,
    u32 aeL, u32 aeR, u32 ebL, u32 ebR, u32 xaL, u32 xaR,
    u32 el11, u32 er11, u32 k8L, u32 k8R,
    u32 tL, u32 tR, u32 x9, u32 x11,
    u32 majR, u32 majL, u32 chR, u32 chL, u32 rh, u32 u16) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((x0^1u)&(u16^b0)),nb1=b1^((x1^1u)&(u16^b1));
    u32 nb2=b2^((x2^1u)&(u16^b2)),nb3=b3^((x3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9);
    u32 nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)
          |(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
static u32 g_p1_dfs_go;
R42_V2_P1_AI void r42_v5c_ring64x64_tick(u64 *lo, u64 *hi, u32 *cnt, u32 cap4096) {
    u64 x = *lo;
    x = (x >> 1u) | (x << 63u);
    *lo = x;
    if (x & 1ULL) {
        u64 y = *hi;
        y = (y >> 1u) | (y << 63u);
        *hi = y;
        if (y & 1ULL) {
            u32 h = (*cnt) + 1u;
            *cnt = h;
            if (h >= cap4096) { *cnt = cap4096; g_p1_dfs_go = 0u; }
        }
    }
}
#endif 

#ifndef R42_V2_P2_CUTS_C_INC
#define R42_V2_P2_CUTS_C_INC
#define R42_V2_USE_CSA 0
#define R42_V2_CIN1_IN_S0 1
#define R42_V2_M3_W17   0x00387c00u
#define R42_V2_M3_W19   0x3b800e00u
#define R42_V2_M3_W21   0x07cefff3u
#define R42_V2_M3_W23   0xfe0e5000u
#define R42_V2_M3_W24   0x0070f800u
#define R42_V2_M3_S1W24 0x77001c00u
#define R42_V2_M3_S0W15 0x1dc03800u
#define R42_V2_AI static inline __attribute__((always_inline))
R42_V2_AI u32 r42_v2_add_top3(u32 x, u32 q_hi) { u32 hi = ((x >> 29u) + (q_hi >> 29u)) & 7u; return (x & 0x1FFFFFFFu) | (hi << 29u); }
R42_V2_AI u32 r42_v2_rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
R42_V2_AI u32 r42_v2_S0(u32 x) { return r42_v2_rr(x, 2u) ^ r42_v2_rr(x, 13u) ^ r42_v2_rr(x, 22u); }
R42_V2_AI u32 r42_v2_S1(u32 x) { return r42_v2_rr(x, 6u) ^ r42_v2_rr(x, 11u) ^ r42_v2_rr(x, 25u); }
R42_V2_AI u32 r42_v2_s0(u32 x) { return r42_v2_rr(x, 7u) ^ r42_v2_rr(x, 18u) ^ (x >> 3u); }
R42_V2_AI u32 r42_v2_s1(u32 x) { return r42_v2_rr(x, 17u) ^ r42_v2_rr(x, 19u) ^ (x >> 10u); }
R42_V2_AI u32 r42_v2_CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
typedef struct {
    u32 w17, w19, w21, w23, w25;
    u32 s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23;
} r42_v2_lin12_t;
typedef struct {
    u32 a15, b15, c15, e15, f15, g15;
    u32 a16_b0, e16_b0, c25, c26, c27, c28, c29;
    u32 c_r16, c_r17, c_r18, ef15_x, ab15_x;
    r42_v2_lin12_t lin_batch;
} r42_v2_bh_t;
typedef struct {
    u32 e16_top, a16_top, S1v, S0v, e17, a17;
} r42_v2_r16_st_t;
typedef struct {
    u32 w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
    u32 c_r17_h, c_r18_h, c_r19_h, c_r22_h;
    u32 c26_h, c27, c28_h, c29_h, c30_h, c31_h;
    r42_v2_lin12_t lin0;
} r42_v2_sh_t;
typedef struct {
    u32 a, b, c, e, f, g, h;
    u32 w39, w34, w26, w25;
    u32 w15, nb42;
    u32 xp; 
} r42_v2_r41_in_t;
R42_V2_AI void r42_v2_init_b0_z14z15(u32 c0, u32 c1, u32 c2, u32 c3, u32 w[16]) {
    w[14] = 0u; w[15] = 0u;
    w[13] = c2; w[12] = c1; w[11] = c0; w[10] = c3;
    w[9] = 0u; w[8] = 0u; w[7] = 0u; w[6] = 0u; w[5] = 0u;
    w[4]  = 0u - w[13];
    w[3]  = 0u - (w[12] + r42_v2_s0(w[4]));
    w[2]  = 0u - (w[11] + r42_v2_s0(w[3]));
    w[1]  = 0u - (w[10] + r42_v2_s0(w[2]));
    w[0]  = 0u - r42_v2_s0(w[1]);
}
R42_V2_AI void r42_v2_lin_xor_word(u32 w15_p, r42_v2_lin12_t *o) {
    u32 w17 = r42_v2_s1(w15_p), w19 = r42_v2_s1(w17), w21 = r42_v2_s1(w19), w23 = r42_v2_s1(w21);
    u32 w24 = w17 << 1u, w25 = r42_v2_s1(w23);
    o->w17   ^= w17;     o->w19   ^= w19;     o->w21   ^= w21;
    o->w23   ^= w23;     o->w25   ^= w25;
    o->s1w24 ^= r42_v2_s1(w24); o->s1w25 ^= r42_v2_s1(w25);
    o->s0w15 ^= r42_v2_s0(w15_p); o->s0w17 ^= r42_v2_s0(w17); o->s0w19 ^= r42_v2_s0(w19);
    o->s0w21 ^= r42_v2_s0(w21);   o->s0w23 ^= r42_v2_s0(w23);
}
R42_V2_AI void r42_v2_flip_q5(r42_v2_lin12_t *o) {
    o->w17 ^= 0x00205000u; o->w19 ^= 0x22000800u; o->w21 ^= 0x05089542u;
    o->w23 ^= 0x58080000u; o->w25 ^= 0x00162505u; o->s1w24 ^= 0x44001000u;
    o->s1w25 ^= 0xd6222580u; o->s0w15 ^= 0x11002000u; o->s0w17 ^= 0x14044aa8u;
    o->s0w19 ^= 0x06040990u; o->s0w21 ^= 0xa1fb82c0u; o->s0w23 ^= 0x0bb10602u;
}
R42_V2_AI void r42_v2_flip_q4(r42_v2_lin12_t *o) {
    o->w17 ^= 0x00102800u; o->w19 ^= 0x11000400u; o->w21 ^= 0x02844aa1u;
    o->w23 ^= 0xac040000u; o->w25 ^= 0x802b4282u; o->s1w24 ^= 0x22000800u;
    o->s1w25 ^= 0xc9311ac0u; o->s0w15 ^= 0x08801000u; o->s0w17 ^= 0x0a022554u;
    o->s0w19 ^= 0x030204c8u; o->s0w21 ^= 0x50fdc160u; o->s0w23 ^= 0x14d8a301u;
}
R42_V2_AI void r42_v2_flip_q3(r42_v2_lin12_t *o) {
    o->w17 ^= 0x00081400u; o->w19 ^= 0x08800200u; o->w21 ^= 0x01422550u;
    o->w23 ^= 0x56025000u; o->w25 ^= 0x6215a155u; o->s1w24 ^= 0x11000400u;
    o->s1w25 ^= 0x64989820u; o->s0w15 ^= 0x04400800u; o->s0w17 ^= 0x050112aau;
    o->s0w19 ^= 0x01810264u; o->s0w21 ^= 0x297ec0b0u; o->s0w23 ^= 0x9e6c5b20u;
}
R42_V2_AI void r42_v2_sflip_gap(u32 base, u32 *out, u32 *p, u32 s, u32 lo, u32 hi) {
    u32 pv = *p, ov = *out;
    for (u32 i = lo; i < hi; i++) {
        u32 bi = (base >> i) & 1u;
        ov |= (bi ^ pv) << i;
        pv = pv & (bi ^ s);
    }
    *out = ov; *p = pv;
}
R42_V2_AI void r42_v2_sflip_hit(u32 base, u32 *out, u32 *p, u32 *s, u32 s2, u32 i) {
    u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
    if (pv == 0u) { *out |= (bi ^ 1u) << i; *p = bi ^ s2; *s = s2; }
    else {
        u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
        *out |= (bp ^ 1u) << i; *p = bs2 ^ (pv & (eq ^ bs2)); *s = s2;
    }
}
R42_V2_AI void r42_v2_r16_k5(const r42_v2_r16_st_t *st, u32 ef15_x31, u32 ab15_x31, u32 *e17_o, u32 *a17_o) {
    u32 s1_6 = (st->S1v >> 6u) & 1u, s1_20 = (st->S1v >> 20u) & 1u, s1_25 = (st->S1v >> 25u) & 1u;
    u32 s0_9 = (st->S0v >> 9u) & 1u, s0_18 = (st->S0v >> 18u) & 1u, s0_29 = (st->S0v >> 29u) & 1u;
    u32 eb = st->e17, eo = eb & 0x3Fu, p, s;
    { u32 b6 = (eb >> 6u) & 1u; eo |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
    r42_v2_sflip_gap(eb, &eo, &p, s, 7u, 20u);
    r42_v2_sflip_hit(eb, &eo, &p, &s, s1_20, 20u);
    r42_v2_sflip_gap(eb, &eo, &p, s, 21u, 25u);
    r42_v2_sflip_hit(eb, &eo, &p, &s, s1_25, 25u);
    r42_v2_sflip_gap(eb, &eo, &p, s, 26u, 31u);
    eo |= (((eb >> 31u) & 1u) ^ p ^ ef15_x31) << 31u;
    u32 ab = st->a17, ao = ab & 0x3Fu;
    { u32 b6 = (ab >> 6u) & 1u; ao |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
    r42_v2_sflip_gap(ab, &ao, &p, s, 7u, 9u);
    r42_v2_sflip_hit(ab, &ao, &p, &s, s0_9, 9u);
    r42_v2_sflip_gap(ab, &ao, &p, s, 10u, 18u);
    r42_v2_sflip_hit(ab, &ao, &p, &s, s0_18, 18u);
    r42_v2_sflip_gap(ab, &ao, &p, s, 19u, 20u);
    r42_v2_sflip_hit(ab, &ao, &p, &s, s1_20, 20u);
    r42_v2_sflip_gap(ab, &ao, &p, s, 21u, 25u);
    r42_v2_sflip_hit(ab, &ao, &p, &s, s1_25, 25u);
    r42_v2_sflip_gap(ab, &ao, &p, s, 26u, 29u);
    r42_v2_sflip_hit(ab, &ao, &p, &s, s0_29, 29u);
    r42_v2_sflip_gap(ab, &ao, &p, s, 30u, 31u);
    ao |= (((ab >> 31u) & 1u) ^ p ^ ef15_x31 ^ ab15_x31) << 31u;
    *e17_o = eo; *a17_o = ao;
}
R42_V2_AI r42_v2_r16_st_t r42_v2_r16_step(const r42_v2_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x) {
    r42_v2_r16_st_t n;
    u32 bit_add = 1u << (26u + k), m_top = 0u - bit_add;
    u32 ne = p->e16_top + bit_add, na = p->a16_top + bit_add;
    u32 nS1 = p->S1v ^ r42_v2_S1(ne ^ p->e16_top);
    u32 nS0 = p->S0v ^ r42_v2_S0(na ^ p->a16_top);
    u32 dCH = ((f15 ^ (ne & ef15_x)) - (f15 ^ (p->e16_top & ef15_x))) & m_top;
    u32 dMJ = ((a15 ^ ((na ^ a15) & ab15_x)) - (a15 ^ ((p->a16_top ^ a15) & ab15_x))) & m_top;
    u32 dt1 = (nS1 - p->S1v) + dCH;
    n.e16_top = ne; n.a16_top = na; n.S1v = nS1; n.S0v = nS0;
    n.e17 = p->e17 + dt1;
    n.a17 = p->a17 + dt1 + (nS0 - p->S0v) + dMJ;
    return n;
}
R42_V2_AI void r42_v2_hoist_batch(const u32 b0[16], r42_v2_bh_t *bh) {
    static const u32 K[19] = {
        0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
        0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
        0xe49b69c1u,0xefbe4786u,0x0fc19dc6u
    };
    u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
    u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
    for (u32 r = 0u; r < 15u; r++) {
        u32 t1 = h + r42_v2_S1(e) + r42_v2_CH(e, f, g) + K[r] + b0[r];
        u32 t2 = r42_v2_S0(a) + ((a & b) ^ (a & c) ^ (b & c));
        h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    }
    u32 t1_15_b = h + r42_v2_S1(e) + r42_v2_CH(e, f, g) + K[15];
    bh->a16_b0 = t1_15_b + r42_v2_S0(a) + ((a & b) ^ (a & c) ^ (b & c));
    bh->e16_b0 = d + t1_15_b;
    bh->a15 = a; bh->b15 = b; bh->c15 = c; bh->e15 = e; bh->f15 = f; bh->g15 = g;
    bh->c_r16 = g + K[16];
    bh->c_r17 = f + K[17];
    bh->c_r18 = e + K[18];
    bh->ab15_x = a ^ b;
    bh->ef15_x = e ^ f;
    bh->c25 = r42_v2_s0(b0[10]);
    bh->c26 = r42_v2_s0(b0[11]) + b0[10];
    bh->c27 = r42_v2_s0(b0[12]) + b0[11];
    bh->c28 = r42_v2_s0(b0[13]) + b0[12];
    bh->c29 = b0[13];
    bh->lin_batch.w17 = 0u; bh->lin_batch.w19 = 0u; bh->lin_batch.w21 = 0u; bh->lin_batch.w23 = 0u;
    bh->lin_batch.w25 = 0u; bh->lin_batch.s1w24 = 0u; bh->lin_batch.s1w25 = 0u; bh->lin_batch.s0w15 = 0u;
    bh->lin_batch.s0w17 = 0u; bh->lin_batch.s0w19 = 0u; bh->lin_batch.s0w21 = 0u; bh->lin_batch.s0w23 = 0u;
}
R42_V2_AI void r42_v2_hoist_sh(const r42_v2_bh_t *bh, u32 w15_0, const r42_v2_lin12_t *lin0, r42_v2_sh_t *sh) {
    sh->w15_0 = w15_0;
    sh->a16_0 = bh->a16_b0 + w15_0;
    sh->e16_0 = bh->e16_b0 + w15_0;
    sh->xab16_lo = (sh->a16_0 ^ bh->a15) & 0x1FFFFFFFu;
    sh->xef16_lo = (sh->e16_0 ^ bh->e15) & 0x1FFFFFFFu;
    sh->c_r17_h = bh->c_r17 + (lin0->w17 & ~R42_V2_M3_W17);
    sh->c_r18_h = bh->c_r18;
    sh->c_r19_h = sh->e16_0 + 0x240ca1ccu + (lin0->w19 & ~R42_V2_M3_W19);
    sh->c_r22_h = 0x5cb0a9dcu + w15_0;
    sh->c26_h = bh->c26 + (lin0->s1w24 & ~R42_V2_M3_S1W24) + (lin0->w19 & ~R42_V2_M3_W19);
    sh->c27   = bh->c27;
    sh->c28_h = bh->c28 + (lin0->w21 & ~R42_V2_M3_W21);
    sh->c29_h = bh->c29 + w15_0;
    sh->c30_h = (lin0->w23 & ~R42_V2_M3_W23) + (lin0->s0w15 & ~R42_V2_M3_S0W15);
    sh->c31_h = w15_0 + ((lin0->w17 << 1u) & ~R42_V2_M3_W24);
    sh->lin0  = *lin0;
}
R42_V2_AI r42_v2_r16_st_t r42_v2_r16_init(const r42_v2_bh_t *bh, const r42_v2_sh_t *sh) {
    r42_v2_r16_st_t st;
    u32 e16 = sh->e16_0, a16 = sh->a16_0;
    u32 S1v = r42_v2_S1(e16), S0v = r42_v2_S0(a16);
    u32 ch = bh->f15 ^ (e16 & bh->ef15_x);
    u32 mj = bh->a15 ^ ((a16 ^ bh->a15) & bh->ab15_x);
    u32 t1 = bh->c_r16 + S1v + ch;
    st.e16_top = e16; st.a16_top = a16; st.S1v = S1v; st.S0v = S0v;
    st.e17 = bh->c15 + t1;
    st.a17 = t1 + S0v + mj;
    return st;
}
typedef uint8_t  csp_u8;
typedef uint32_t csp_u32;
#ifndef CSP_AI
#define CSP_AI static inline __attribute__((always_inline))
#endif
CSP_AI csp_u32 csp_rr(csp_u32 x, csp_u32 n) { return (x >> n) | (x << (32u - n)); }
CSP_AI csp_u32 csp_S0(csp_u32 x) { return csp_rr(x, 2u) ^ csp_rr(x, 13u) ^ csp_rr(x, 22u); }
CSP_AI csp_u32 csp_S1(csp_u32 x) { return csp_rr(x, 6u) ^ csp_rr(x, 11u) ^ csp_rr(x, 25u); }
CSP_AI csp_u32 csp_s0(csp_u32 x) { return csp_rr(x, 7u) ^ csp_rr(x, 18u) ^ (x >> 3u); }
CSP_AI csp_u32 csp_s1(csp_u32 x) { return csp_rr(x, 17u) ^ csp_rr(x, 19u) ^ (x >> 10u); }
CSP_AI csp_u32 csp_ch(csp_u32 e, csp_u32 f, csp_u32 g) { return g ^ (e & (f ^ g)); }
CSP_AI csp_u32 csp_maj_x(csp_u32 a, csp_u32 b, csp_u32 xbc, csp_u32 *xn) {
    csp_u32 t = a ^ b;
    *xn = t;
    return b ^ (t & xbc);
}
CSP_AI void csp_csa32(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 *s, csp_u32 *co) {
    csp_u32 t = a ^ b;
    *s = t ^ c;
    *co = (a ^ (t & (a ^ c))) << 1u;
}
CSP_AI void csp_csa_k32(csp_u32 a, csp_u32 b, csp_u32 k, csp_u32 *s, csp_u32 *co) {
    csp_u32 t = a ^ b;
    *s = t ^ k;
    
    *co = ((a & b) | (k & t)) << 1u;
}
CSP_AI csp_u32 csp_add32_lsb0(csp_u32 a, csp_u32 b) { return a + b; }
CSP_AI csp_u32 csp_add3v(csp_u32 a, csp_u32 b, csp_u32 c) {
    csp_u32 s, co;
    csp_csa32(a, b, c, &s, &co);
    return csp_add32_lsb0(s, co);
}
CSP_AI csp_u32 csp_add4v(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 d) {
    csp_u32 s0, c0, s1, c1;
    csp_csa32(a, b, c, &s0, &c0);
    csp_csa32(s0, c0, d, &s1, &c1);
    return csp_add32_lsb0(s1, c1);
}
CSP_AI csp_u32 csp_add4_k(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 d, csp_u32 k) {
    csp_u32 s0, c0, s1, c1, s2, c2;
    csp_csa_k32(a, b, k, &s0, &c0);
    csp_csa32(s0, c0, c, &s1, &c1);
    csp_csa32(s1, c1, d, &s2, &c2);
    return csp_add32_lsb0(s2, c2);
}
CSP_AI csp_u32 csp_add3_k(csp_u32 a, csp_u32 b, csp_u32 c, csp_u32 k) {
    csp_u32 s0, c0, s1, c1;
    csp_csa_k32(a, b, k, &s0, &c0);
    csp_csa32(s0, c0, c, &s1, &c1);
    return csp_add32_lsb0(s1, c1);
}
CSP_AI csp_u32 csp_add_top3(csp_u32 x, csp_u32 qs) {
    csp_u32 hi = ((x >> 29u) + (qs >> 29u)) & 7u;
    return (x & 0x1FFFFFFFu) | (hi << 29u);
}
#define CSP_M3_W17   0x00387c00u
#define CSP_M3_W19   0x3b800e00u
#define CSP_M3_W21   0x07cefff3u
#define CSP_M3_W23   0xfe0e5000u
#define CSP_M3_W24   0x0070f800u
#define CSP_M3_S1W24 0x77001c00u
#define CSP_M3_S0W15 0x1dc03800u
#define CSP_R42_RND_K(wk, kv) do { \
    csp_u32 _t1 = csp_add4_k(h, (wk), csp_S1(e), csp_ch(e, f, g), (kv)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)
#define CSP_R42_RND_NOK(w_expr) do { \
    csp_u32 _t1 = csp_add3v((w_expr), csp_S1(e), csp_ch(e, f, g)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)
#define CSP_R42_RND_W_H(h_expr, w_expr) do { \
    csp_u32 _t1 = csp_add4v((h_expr), (w_expr), csp_S1(e), csp_ch(e, f, g)); \
    csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn; \
    csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na; \
} while (0)
CSP_AI void r42_v2_eval_lane_opt(
    const r42_v2_bh_t *bh, csp_u32 c_r16_p, csp_u32 d_r16_p,
    const r42_v2_sh_t *sh, const r42_v2_lin12_t *lq,
    csp_u32 q_hi_shifted, csp_u32 *out12 ) {
    csp_u32 a16 = csp_add_top3(sh->a16_0, q_hi_shifted);
    csp_u32 e16 = csp_add_top3(sh->e16_0, q_hi_shifted);
    csp_u32 xab16 = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
    csp_u32 xef16 = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
    
    csp_u32 t1_16 = csp_add3v(c_r16_p, csp_S1(e16), bh->f15 ^ (e16 & bh->ef15_x));
    csp_u32 e17 = d_r16_p + t1_16;
    csp_u32 a17 = csp_add3v(t1_16, csp_S0(a16), a16 & bh->ab15_x);
    csp_u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
    csp_u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
    csp_u32 xab = xab16;
    csp_u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23;
    csp_u32 w24 = w17 << 1u, w25 = lq->w25 + bh->c25;
    
    {
        csp_u32 _t1 = csp_add4v(sh->c_r17_h, w17 & CSP_M3_W17, csp_S1(e), g ^ (e & xef16));
        csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn;
        csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj);
        h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na;
    }
    
    CSP_R42_RND_NOK(sh->c_r18_h);
    
    CSP_R42_RND_W_H(csp_add_top3(sh->c_r19_h, q_hi_shifted), w19 & CSP_M3_W19);
    
    {
        csp_u32 _t1 = csp_add3_k(h, csp_S1(e), csp_ch(e, f, g), 0x2de92c6fu);
        csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn;
        csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj);
        h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na;
    }
    
    CSP_R42_RND_K(w21, 0x4a7484aau);
    
    CSP_R42_RND_W_H(h, csp_add_top3(sh->c_r22_h, q_hi_shifted));
    
    CSP_R42_RND_K(w23, 0x76f988dau);
    CSP_R42_RND_K(w24, 0x983e5152u);
    CSP_R42_RND_K(w25, 0xa831c66du);
    
    csp_u32 w26 = csp_add3v(sh->c26_h, lq->s1w24 & CSP_M3_S1W24, w19 & CSP_M3_W19);
    CSP_R42_RND_K(w26, 0xb00327c8u);
    csp_u32 w27 = csp_s1(w25) + sh->c27;
    CSP_R42_RND_K(w27, 0xbf597fc7u);
    csp_u32 w28 = csp_add3v(csp_s1(w26), sh->c28_h, w21 & CSP_M3_W21);
    CSP_R42_RND_K(w28, 0xc6e00bf3u);
    csp_u32 w29 = csp_s1(w27) + csp_add_top3(sh->c29_h, q_hi_shifted);
    CSP_R42_RND_K(w29, 0xd5a79147u);
    csp_u32 w30 = csp_add4v(csp_s1(w28), sh->c30_h, w23 & CSP_M3_W23, lq->s0w15 & CSP_M3_S0W15);
    CSP_R42_RND_K(w30, 0x06ca6351u);
    csp_u32 w31 = csp_add3v(csp_s1(w29), sh->c31_h, (w24 & CSP_M3_W24) | q_hi_shifted);
    CSP_R42_RND_K(w31, 0x14292967u);
    csp_u32 w32 = csp_add3v(csp_s1(w30), w25, lq->s0w17);
    CSP_R42_RND_K(w32, 0x27b70a85u);
    csp_u32 w33 = csp_add3v(csp_s1(w31), w26, w17);
    CSP_R42_RND_K(w33, 0x2e1b2138u);
    csp_u32 w34 = csp_add3v(csp_s1(w32), w27, lq->s0w19);
    CSP_R42_RND_K(w34, 0x4d2c6dfcu);
    csp_u32 w35 = csp_add3v(csp_s1(w33), w28, w19);
    CSP_R42_RND_K(w35, 0x53380d13u);
    csp_u32 w36 = csp_add3v(csp_s1(w34), w29, lq->s0w21);
    CSP_R42_RND_K(w36, 0x650a7354u);
    csp_u32 w37 = csp_add4v(csp_s1(w35), w30, lq->s0w15, w21);
    CSP_R42_RND_K(w37, 0x766a0abbu);
    csp_u32 w38 = csp_add4v(csp_s1(w36), w31, lq->s0w23, sh->w15_0 | q_hi_shifted);
    CSP_R42_RND_K(w38, 0x81c2c92eu);
    csp_u32 w39 = csp_add4v(csp_s1(w37), w32, csp_s0(w24), w23);
    CSP_R42_RND_K(w39, 0x92722c85u);
    
    {
        csp_u32 s0, c0, s1, c1, s2, c2, s3, c3, s4, c4, s5, c5;
        csp_csa_k32(h, csp_s1(w38), 0xa2bfe8a1u, &s0, &c0);
        csp_csa32(w33, csp_s0(w25), w24, &s1, &c1);
        csp_csa32(csp_S1(e), csp_ch(e, f, g), s0, &s2, &c2);
        csp_csa32(c0, s1, c1, &s3, &c3);
        csp_csa32(s2, c2, s3, &s4, &c4);
        csp_csa32(c3, s4, c4, &s5, &c5);
        csp_u32 _t1 = csp_add32_lsb0(s5, c5);
        csp_u32 _xn, _mj = csp_maj_x(a, b, xab, &_xn); xab = _xn;
        csp_u32 _na = csp_add3v(_t1, csp_S0(a), _mj);
        h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _na;
    }
    out12[0]=a; out12[1]=b; out12[2]=c; out12[3]=e; out12[4]=f; out12[5]=g; out12[6]=h;
    out12[7]=w39; out12[8]=w34; out12[9]=w26; out12[10]=w25; out12[11]=xab;
}
CSP_AI void r42_v2_eval_8lanes_t3_opt(
    const r42_v2_bh_t *bh, const r42_v2_sh_t *sh, r42_v2_r41_in_t out[8]) {
    csp_u32 ab15 = bh->a15 & bh->b15;
    csp_u32 c_r16_p = bh->c_r16 + ab15;
    csp_u32 d_r16_p = bh->c15 - ab15;
    r42_v2_lin12_t lq = sh->lin0;
    static const csp_u32 qseq[8] = {0u, 1u, 3u, 2u, 6u, 7u, 5u, 4u};
    for (csp_u32 idx = 0u; idx < 8u; idx++) {
        csp_u32 q = qseq[idx];
        csp_u32 o12[12];
        r42_v2_eval_lane_opt(bh, c_r16_p, d_r16_p, sh, &lq, q << 29u, o12);
        out[q].a = o12[0]; out[q].b = o12[1]; out[q].c = o12[2];
        out[q].e = o12[3]; out[q].f = o12[4]; out[q].g = o12[5]; out[q].h = o12[6];
        out[q].w39 = o12[7]; out[q].w34 = o12[8]; out[q].w26 = o12[9]; out[q].w25 = o12[10];
        out[q].w15 = sh->w15_0 | (q << 29u);
        out[q].nb42 = ~o12[0];
        out[q].xp = o12[11];
        if (idx == 0u || idx == 2u || idx == 4u || idx == 6u) r42_v2_flip_q3(&lq);
        else if (idx == 1u || idx == 5u) r42_v2_flip_q4(&lq);
        else if (idx == 3u) r42_v2_flip_q5(&lq);
    }
}
CSP_AI csp_u32 r42_v2_r41_w6p_full_opt_h(
    csp_u32 a, csp_u32 b, csp_u32 h, csp_u32 xp,
    csp_u32 w34, csp_u32 w25,
    csp_u32 s1w, csp_u32 s0w, csp_u32 S1e, csp_u32 S0a, csp_u32 ch,
    csp_u32 cgiv, csp_u32 m54x, csp_u32 chb, csp_u32 chx, csp_u32 c6b, csp_u32 *a3_out) {
    csp_u32 xn, mj = csp_maj_x(a, b, xp, &xn); (void)xn;
    csp_u32 s0, c0, s1, c1, s2, c2, s3, c3, s4, c4, s5, c5, s6, c6, s7, c7;
    csp_csa_k32(s1w, w34, 0x12244cb2u, &s0, &c0);
    csp_csa32(s0w, w25, h, &s1, &c1);
    csp_csa32(S1e, ch, S0a, &s2, &c2);
    csp_csa32(mj, s0, c0, &s3, &c3);
    csp_csa32(s1, c1, s2, &s4, &c4);
    csp_csa32(c2, s3, c3, &s5, &c5);
    csp_csa32(s4, c4, s5, &s6, &c6);
    csp_csa32(c5, s6, c6, &s7, &c7);
    csp_u32 a3 = csp_add32_lsb0(s7, c7);
    *a3_out = a3;
    csp_u32 sg = a3 + cgiv;
    csp_u32 mjf = m54x & a3;
    csp_u32 chf = chb ^ (chx & sg);
    
    return csp_add4_k(c6b, ~a, mjf, ~chf, 2u);
}
#endif
ALWAYS_INLINE u32 rr32_1(u32 x){return(x>>1u)|(x<<31u);}ALWAYS_INLINE u32 rl32_1(u32 x){return(x<<1u)|(x>>31u);}ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return g^(e&(f^g));}ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;return x32&1u;}ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}typedef struct{u32 w[8];}state8_t;typedef struct{u32 w[16];}blk16_t;static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20;
#define TS_RL1(x) (((x) << 1u) | ((x) >> 63u))
#define TS_RHO_PI_CHI(rc) do { \
_b0=_k0;_b10=(((_k1)<<1u)|((_k1)>>63u));_b20=(((_k2)<<62u)|((_k2)>>2u));_b5=(((_k3)<<28u)|((_k3)>>36u));_b15=(((_k4)<<27u)|((_k4)>>37u));\
_b16=(((_k5)<<36u)|((_k5)>>28u));_b1=(((_k6)<<44u)|((_k6)>>20u));_b11=(((_k7)<<6u)|((_k7)>>58u));_b21=(((_k8)<<55u)|((_k8)>>9u));_b6=(((_k9)<<20u)|((_k9)>>44u));\
_b7=(((_k10)<<3u)|((_k10)>>61u));_b17=(((_k11)<<10u)|((_k11)>>54u));_b2=(((_k12)<<43u)|((_k12)>>21u));_b12=(((_k13)<<25u)|((_k13)>>39u));_b22=(((_k14)<<39u)|((_k14)>>25u));\
_b23=(((_k15)<<41u)|((_k15)>>23u));_b8=(((_k16)<<45u)|((_k16)>>19u));_b18=(((_k17)<<15u)|((_k17)>>49u));_b3=(((_k18)<<21u)|((_k18)>>43u));_b13=(((_k19)<<8u)|((_k19)>>56u));\
_b14=(((_k20)<<18u)|((_k20)>>46u));_b24=(((_k21)<<2u)|((_k21)>>62u));_b9=(((_k22)<<61u)|((_k22)>>3u));_b19=(((_k23)<<56u)|((_k23)>>8u));_b4=(((_k24)<<14u)|((_k24)>>50u));\
_k0=_b0^((~_b1)&_b2);_k1=_b1^((~_b2)&_b3);_k2=_b2^((~_b3)&_b4);_k3=_b3^((~_b4)&_b0);_k4=_b4^((~_b0)&_b1);\
_k5=_b5^((~_b6)&_b7);_k6=_b6^((~_b7)&_b8);_k7=_b7^((~_b8)&_b9);_k8=_b8^((~_b9)&_b5);_k9=_b9^((~_b5)&_b6);\
_k10=_b10^((~_b11)&_b12);_k11=_b11^((~_b12)&_b13);_k12=_b12^((~_b13)&_b14);_k13=_b13^((~_b14)&_b10);_k14=_b14^((~_b10)&_b11);\
_k15=_b15^((~_b16)&_b17);_k16=_b16^((~_b17)&_b18);_k17=_b17^((~_b18)&_b19);_k18=_b18^((~_b19)&_b15);_k19=_b19^((~_b15)&_b16);\
_k20=_b20^((~_b21)&_b22);_k21=_b21^((~_b22)&_b23);_k22=_b22^((~_b23)&_b24);_k23=_b23^((~_b24)&_b20);_k24=_b24^((~_b20)&_b21);\
_k0^=(rc);\
}while(0)
#define TS_RND(rc) do { \
_tc0=_k0^_k5^_k10^_k15^_k20;_tc1=_k1^_k6^_k11^_k16^_k21;_tc2=_k2^_k7^_k12^_k17^_k22;_tc3=_k3^_k8^_k13^_k18^_k23;_tc4=_k4^_k9^_k14^_k19^_k24;\
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);\
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8^=_td3;_k9^=_td4;\
_k10^=_td0;_k11^=_td1;_k12^=_td2;_k13^=_td3;_k14^=_td4;_k15^=_td0;_k16^=_td1;_k17^=_td2;_k18^=_td3;_k19^=_td4;\
_k20^=_td0;_k21^=_td1;_k22^=_td2;_k23^=_td3;_k24^=_td4;\
TS_RHO_PI_CHI(rc);\
}while(0)
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;TS_RHO_PI_CHI(0x000000008000808BULL);TS_RND(0x800000000000008BULL);TS_RND(0x8000000000008089ULL);TS_RND(0x8000000000008003ULL);TS_RND(0x8000000000008002ULL);TS_RND(0x8000000000000080ULL);TS_RND(0x000000000000800AULL);TS_RND(0x800000008000000AULL);TS_RND(0x8000000080008081ULL);TS_RND(0x8000000000008080ULL);TS_RND(0x0000000080000001ULL);TS_RND(0x8000000080008008ULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;}LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);g_rng_root_2=(u64)c4|((u64)c5<<32u);g_rng_root_3=(u64)c6|((u64)c7<<32u);}LOCAL_NOINLINE void turboshake128_block_1344(void){u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;u64 n0=c0+1ULL;u64 z0=(u64)(n0==0ULL);u64 n1=c1+z0;u64 z1=z0&(u64)(n1==0ULL);u64 n2=c2+z1;u64 z2=z1&(u64)(n2==0ULL);u64 n3=c3+z2;g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv,blk16_t blk){u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R42_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;R42_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R42_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);R42_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R42_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);R42_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R42_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);R42_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R42_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R42_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R42_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);R42_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R42_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);R42_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R42_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);R42_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R42_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);R42_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R42_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R42_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R42_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);R42_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R42_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);R42_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R42_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);R42_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R42_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
#undef R42_CSTEP
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^g_pp_de15_xor;}ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^g_pp_s1_de15_xor;}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
ALWAYS_INLINE u32 bool_f13_step_k(u32 st,u32 u,u32 b){u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>b)&1u)^b0,x1=((g_f14_ca2>>b)&1u)^b1,x2=((g_f14_ce1>>b)&1u)^b2,x3=((g_f14_ce2>>b)&1u)^b3;u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);u32 mR=((g_f14_mar_b>>b)&1u)^(((g_f14_mar_x>>b)&1u)&d0),mL=((g_f14_mal_b>>b)&1u)^(((g_f14_mal_x>>b)&1u)&d1);u32 cR=((g_f14_cer_b>>b)&1u)^(((g_f14_cer_e>>b)&1u)&d2),cL=((g_f14_cel_b>>b)&1u)^(((g_f14_cel_e>>b)&1u)&d3);
u32 rh=((g_f14_rhs14>>b)&1u)^1u,nmL=mL^1u,ncR=cR^1u;u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);u32 nc0=s2_^c1,u2=s2_&c1;u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u){return bool_f13_step_k(st,u,0u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>0u)&1u,0u);}ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u){return bool_f13_step_k(st,u,1u);}ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>1u)&1u,1u);}ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u){return bool_f13_step_k(st,u,2u);}ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>2u)&1u,2u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u){return bool_f13_step_k(st,u,3u);}ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>3u)&1u,3u);}ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u){return bool_f13_step_k(st,u,4u);}ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>4u)&1u,4u);}ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u){return bool_f13_step_k(st,u,5u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>5u)&1u,5u);}ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u){return bool_f13_step_k(st,u,6u);}ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>6u)&1u,6u);}ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u){return bool_f13_step_k(st,u,7u);}ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>7u)&1u,7u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u){return bool_f13_step_k(st,u,8u);}ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>8u)&1u,8u);}ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u){return bool_f13_step_k(st,u,9u);}ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>9u)&1u,9u);}ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u){return bool_f13_step_k(st,u,10u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>10u)&1u,10u);}ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u){return bool_f13_step_k(st,u,11u);}ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>11u)&1u,11u);}ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u){return bool_f13_step_k(st,u,12u);}ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>12u)&1u,12u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u){return bool_f13_step_k(st,u,13u);}ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>13u)&1u,13u);}ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u){return bool_f13_step_k(st,u,14u);}ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>14u)&1u,14u);}ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u){return bool_f13_step_k(st,u,15u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>15u)&1u,15u);}ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u){return bool_f13_step_k(st,u,16u);}ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>16u)&1u,16u);}ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u){return bool_f13_step_k(st,u,17u);}ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>17u)&1u,17u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u){return bool_f13_step_k(st,u,18u);}ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>18u)&1u,18u);}ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u){return bool_f13_step_k(st,u,19u);}ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>19u)&1u,19u);}ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u){return bool_f13_step_k(st,u,20u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>20u)&1u,20u);}ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u){return bool_f13_step_k(st,u,21u);}ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>21u)&1u,21u);}ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u){return bool_f13_step_k(st,u,22u);}ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>22u)&1u,22u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u){return bool_f13_step_k(st,u,23u);}ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>23u)&1u,23u);}ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u){return bool_f13_step_k(st,u,24u);}ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>24u)&1u,24u);}ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u){return bool_f13_step_k(st,u,25u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>25u)&1u,25u);}ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u){return bool_f13_step_k(st,u,26u);}ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>26u)&1u,26u);}ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u){return bool_f13_step_k(st,u,27u);}ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>27u)&1u,27u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u){return bool_f13_step_k(st,u,28u);}ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>28u)&1u,28u);}ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u){return bool_f13_step_k(st,u,29u);}ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>29u)&1u,29u);}ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u){return bool_f13_step_k(st,u,30u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>30u)&1u,30u);}ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u){return bool_f13_step_k(st,u,31u);}ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>31u)&1u,31u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2;u32 gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu;u32 g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu;u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 p_odd32=p_odd|(p_odd<<16u);u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}return nxt;}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}}u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);u32 c2=((~p_odd)&0xFFFFu)&mid;u32 c1=p_odd&mid;u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);}ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;u32 br_m=br?0xFFFFu:0u;u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;return st;}ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;return st;}LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u,ext_reach_32=0ULL,ext_valid_32=0ULL;g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);if(b<31u){g_ext_reach[b+1u].v=cur;}else{ext_reach_32=cur;}
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}u64 vnext=ext_reach_32;ext_valid_32=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+g_p1_dw12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,g_p1_dw12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
u64 _ev_nxt=(sp<31u)?g_ext_valid[sp+1u].v:ext_valid_32;
if(bit_u64_const(_ev_nxt,sw)){
sp++;if(sp<32u){g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);}acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}}}
if(high_deg||sp<=32u)return 0u;
return cnt;}
LOCAL_NOINLINE u32 find_rch_all(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt,w256_u32_t *out_w,u32 out_cap){
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;
u8 dp[33] __attribute__((aligned(32))),val[33] __attribute__((aligned(32))),stk_s[33] __attribute__((aligned(32))),stk_w[33] __attribute__((aligned(32)));
u32 stk_a[33] __attribute__((aligned(32)));
u32 cnt=0u;
dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}
dp[i+1u]=(u8)nxt;if(nxt==0u)return 0u;}
val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}}}}
val[i]=(u8)v;}
if(val[0]==0u)return 0u;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI||cnt>=out_cap)return cnt;
g_win_rch_lo++;if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){out_w[cnt++].v=w;if(cnt>=out_cap)return cnt;}
if(sp==0u)return cnt;
sp--;continue;}
u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return cnt;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;
u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;
u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
for(u32 b=0u;b<11u;b++){
g_s3_dw_hi[b].v=(u8)(dw_sh&1u);g_s3_k_lo[b].v=(u8)(k_sh&1u);dw_sh>>=1u;k_sh>>=1u;}u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){
u32 lo=(step+start_lo)&0x3FFFFu;u32 r_sum=lo+dW_lo18;u32 r_lo18=r_sum&0x3FFFFu;u32 cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18));u32 chL=cL^(mL&(CEL-lo));u32 cr_t=chR,cl_t=chL;u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;
for(u32 b=0u;b<11u;b++){
g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);cr_t>>=1u;cl_t>>=1u;wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;}
for(u32 b=0u;b<12u;b++){
for(u32 s=0u;s<8u;s++){
u32 idx=(b<<3u)|s;g_s3_dp[idx].v=0u;g_s3_valid[idx].v=0u;}}u32 init_s=(cw18<<2u)|2u;g_s3_dp[init_s].v=1u;
for(u32 b=0u;b<11u;b++){
u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);g_s3_dp[((b+1u)<<3u)|ns].v=1u;}}}}}
for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;
for(u32 bk=0u;bk<11u;bk++){
u32 b=10u-bk;u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;
}}}}}
if(g_s3_valid[init_s].v){
u32 sp=0u;g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){
if(sp==11u){
tot_leaves++;u32 hi11=g_s3_stk_acc[11].v>>21u;u32 base=lo|(hi11<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt&&n_found<out_cap){
out_w[n_found++].v=w;}}sp--;continue;}u32 wb=(u32)g_s3_stk_u[sp].v;
if(wb>=2u){sp--;continue;}
g_s3_stk_u[sp].v=(u8)(wb+1u);u32 b=sp,s=(u32)g_s3_stk_st[sp].v;u32 cw=(s>>2u)&1u;u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 chb=(u32)g_s3_chd[b].v;u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v){
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 b01,u32 si){f7_res_t res={0u,0u,0u,0u,0u};u32 idx=b01*R42_NSH+si;
if(si==0u){if(d7!=0u)return res;res.ok=1u;res.wit=0u;res.card=g_pp_wf_wit[b01];res.m_fix=0u;return res;}
if(d7==g_pp_tsh_d7_0[idx]){u32 w7=g_pp_tsh_w7_0[idx],sh=g_pp_tsh_sh[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
if(d7==g_pp_tsh_d7_1[idx]){u32 w7=g_pp_tsh_w7_1[idx],sh=g_pp_tsh_sh[idx];if((d7==4u&&(w7&4u)!=0u)||(d7==0xFFFFFFFCu&&(w7&4u)!=4u)||ds0_add(w7,d7)!=sh)return res;res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=sh;return res;}
return res;}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 d7_v,u32 sh_v,u32 w17_ref,u32 dw12_c,u32 ci_c){(void)dw12_c;(void)ci_c;u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=(0u-d15_b)-sh_v;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8] __attribute__((aligned(32))),R[8] __attribute__((aligned(32)));L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,w17_ref,w17_ref+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
if(ci_c==0u){bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;}else if(ci_c>=4u){bad=0u;(void)cg_bad;}else{(void)cg_bad;}
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=w17_ref-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29] __attribute__((aligned(32))),MR[29] __attribute__((aligned(32)));ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=((WR[6]-WL[6])^d6_b)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],d7_v)-sh_v)&P1_FIBER_MASK;sbad|=((WR[7]-WL[7])^d7_v)&P1_FIBER_MASK;if((d7_v==4u&&(WL[7]&4u)!=0u)||(d7_v==0xFFFFFFFCu&&(WL[7]&4u)!=4u))sbad|=1u;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(w17_ref,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds1_add(w17_ref,R42_DW17)+dw12_c)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;
u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;
u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);
u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);
u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
static const u32 m1_xor[4] = {0u, 0x40000004u, 0x00008000u, 0x40008004u};
static const u32 m1_cid[4] = {0u, 1u, 4u, 5u};
for(u32 m1i=0u;m1i<R42_V6_MODE1_K&&!g_p1_win_done;m1i++){
u32 w17_ref=R42_W17_L^m1_xor[m1i];
u32 d12_c=(m1i==0u)?R42_DW12:(0u-ds1_add(w17_ref,R42_DW17));
u32 ci_c=m1_cid[m1i];
g_p1_dw12=d12_c;g_p1_w17_ref=w17_ref;g_p1_ci=ci_c;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-d12_c);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))continue;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-d12_c,CE8_L-T1_8_L,CE8_R-d12_c,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+d12_c);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
{u32 si=sv.shi;if(si>=R42_NSH)continue;
u32 sh_b=sv.sh;if(g_pp_tsh_sh[sv.b01*R42_NSH+si]!=sh_b)continue;
u32 d6_b=(0u-d15_b)-sh_b;if((AR6-AL6)!=d6_b)continue;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;
u32 n11=find_rch_all(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11,g_r11_buf,P1_OUT_CAP_R11);
for(u32 i11=0u;i11<n11&&g_win_n_r10<P1_CAP_R10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i11++){
u32 w11=g_r11_buf[i11].v;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;
u32 n10=find_rch_all(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10,g_r10_buf,P1_OUT_CAP_R10);
for(u32 i10=0u;i10<n10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i10++){
u32 w10=g_r10_buf[i10].v;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=d6_b)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7,sv.b01,si);
if(!f7.ok)continue;
u32 w6=f7.card,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8] __attribute__((aligned(32)))={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+d12_c,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,dW7,sh_b,w17_ref,d12_c,ci_c);
if(!vc.ok)continue;
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));
g_c_C7B=c7_base;g_c_C6B=c6_base+(a5&a4);g_c_CGIV=cg_iv;g_c_M54X=a5^a4;g_c_CH54B=~(S6[4]&S6[5]);g_c_CH54X=~S6[4];
g_c_S6_0=S6[0];g_c_S6_1=S6[1];g_c_S6_2=S6[2];g_c_S6_3=S6[3];g_c_S6_4=S6[4];g_c_S6_5=S6[5];g_c_S6_6=S6[6];g_c_S6_7=S6[7];
g_c_WL_6=WL[6];g_c_WL_7=WL[7];g_c_WL_8=WL[8];g_c_WL_9=WL[9];g_c_WL_10=WL[10];g_c_WL_11=WL[11];g_c_WL_12=WL[12];g_c_WL_13=WL[13];g_c_WL_14=WL[14];g_c_WL_15=WL[15];g_c_W16=sv.w16;
g_c_WR_8=WR[8];g_c_WR_9=WR[9];g_c_WR_10=WR[10];
g_c_L17_0=vc.L17[0];g_c_L17_1=vc.L17[1];g_c_L17_2=vc.L17[2];g_c_L17_3=vc.L17[3];g_c_L17_4=vc.L17[4];g_c_L17_5=vc.L17[5];g_c_L17_6=vc.L17[6];g_c_L17_7=vc.L17[7];
g_c_B01=sv.b01;g_c_D13_ID=d13_id;g_c_D7=dW7;g_c_D6=d6_b;g_c_SH=sh_b;g_c_D12=d12_c;g_c_W17_REF=w17_ref;g_c_CI=ci_c;
u32 _slot=g_v6_nsib;
if(_slot<R42_V6_CUT3_M||(dW7==0u&&!g_v6_has_d7_0)){
if(_slot>=R42_V6_CUT3_M)_slot=R42_V6_CUT3_M-1u;
r42_v6_sib_t *sb=&g_v6_sib[_slot];
sb->C7B=g_c_C7B;sb->C6B=g_c_C6B;sb->CGIV=g_c_CGIV;sb->M54X=g_c_M54X;sb->CH54B=g_c_CH54B;sb->CH54X=g_c_CH54X;
sb->S6_0=S6[0];sb->S6_1=S6[1];sb->S6_2=S6[2];sb->S6_3=S6[3];sb->S6_4=S6[4];sb->S6_5=S6[5];sb->S6_6=S6[6];sb->S6_7=S6[7];
sb->WL_6=WL[6];sb->WL_7=WL[7];sb->WL_8=WL[8];sb->WL_9=WL[9];sb->WL_10=WL[10];sb->WL_11=WL[11];sb->WL_12=WL[12];sb->WL_13=WL[13];sb->WL_14=WL[14];sb->WL_15=WL[15];sb->W16=sv.w16;
sb->WR_8=WR[8];sb->WR_9=WR[9];sb->WR_10=WR[10];
sb->L17_0=vc.L17[0];sb->L17_1=vc.L17[1];sb->L17_2=vc.L17[2];sb->L17_3=vc.L17[3];sb->L17_4=vc.L17[4];sb->L17_5=vc.L17[5];sb->L17_6=vc.L17[6];sb->L17_7=vc.L17[7];
sb->B01=sv.b01;sb->D13_ID=d13_id;sb->D7=dW7;sb->D6=d6_b;sb->SH=sh_b;sb->D12=d12_c;sb->W17_REF=w17_ref;sb->CI=ci_c;
if(_slot==g_v6_nsib&&g_v6_nsib<R42_V6_CUT3_M)g_v6_nsib++;
if(dW7==0u)g_v6_has_d7_0=1u;
}
g_ncores=1u;if(g_v6_nsib>=R42_V6_CUT3_M&&g_v6_has_d7_0){g_p1_win_done=1u;return 1u;}}}}}}}}}
return (g_ncores>0u)?1u:0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u64 g_p1_rlo_b16,g_p1_rhi_b16;static u32 g_p1_hc_b16;
static u32 g_p1_cur_sh=0u,g_p1_cur_shi=0u;static u64 g_p1_rlo_q,g_p1_rlo_p15,g_p1_rlo_p16,g_p1_rlo_ex1,g_p1_rlo_ahi,g_p1_rlo_aexg,g_p1_rlo_alo,g_p1_rlo_b4,g_p1_rlo_b19,g_p1_rlo_b20,g_p1_rlo_b23,g_p1_rlo_b24,g_p1_rlo_b10c,g_p1_rlo_b10i,g_p1_rlo_eq17,g_p1_rlo_d3s;static u64 g_p1_rhi_q,g_p1_rhi_p15,g_p1_rhi_p16,g_p1_rhi_ex1,g_p1_rhi_ahi,g_p1_rhi_aexg,g_p1_rhi_alo,g_p1_rhi_b4,g_p1_rhi_b19,g_p1_rhi_b20,g_p1_rhi_b23,g_p1_rhi_b24,g_p1_rhi_b10c,g_p1_rhi_b10i,g_p1_rhi_eq17,g_p1_rhi_d3s;static u32 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_ahi,g_p1_hc_aexg,g_p1_hc_alo,g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24,g_p1_hc_b10c,g_p1_hc_b10i,g_p1_hc_eq17,g_p1_hc_d3s;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){u32 x=0u;for(u32 b=0u;b<32u;b++)x|=(pp_popcnt32(y&g_pp_s0inv_rows[b])&1u)<<b;return x;}ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}LOCAL_NOINLINE u32 pp_x3_get(u32 key){u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;}LOCAL_NOINLINE u32 pp_y3_get(u32 key){u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;}
LOCAL_NOINLINE u32 pp_enum_dg(u32 T,u32 b,u32 c,u32 g,u32 ndx){
if(ndx>=2048u)return ndx;
if(b==32u){g_pp_ht_ab[ndx]=g;g_pp_ht_ab[2048u+ndx]=pp_s0inv_ch(g);return ndx+1u;}
u32 ti=(T>>b)&1u,ng=g|((ti^c)<<b);
if(ti==0u&&c==0u)return pp_enum_dg(T,b+1u,0u,ng,ndx);
if(ti==1u&&c==1u)return pp_enum_dg(T,b+1u,1u,ng,ndx);
ndx=pp_enum_dg(T,b+1u,0u,ng,ndx);return pp_enum_dg(T,b+1u,1u,ng,ndx);}
LOCAL_NOINLINE u32 pp_f14_exact_sat(u32 d,u32 T,u32 n0,u32 n1){
for(u32 i=n0;i<n1;i++){
u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;
if(c&1u)continue;
if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;
u32 cs=g^T;
if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;
u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
#define PP_DS0_MAX_NODES 16384u
#define PP_DS0_MAX_COSETS 512u
#define PP_DS0_CALL_CAP 258u
#define PP_RING_RESTARTS 560u
#define PP_RING_HC_STEPS 256u
#define PP_RING_HC_CORES 1u
#define PP_RING_HC_MSTEP 16u
#define PP_RING_TOP_K 16u
#define PP_RING_POL1_PASSES 3u
#define PP_RING_POL1_CORES 2u
#define PP_RING_POL1_MSTEP 4u
#define PP_RING_FINAL_K 6u
#define PP_RING_POL2_PASSES 4u
#define PP_RING_POL2_CORES 4u
#define PP_RING_POL2_MSTEP 1u
#define PP_RING_VAL_CORES 64u
#define PP_RING_K6_MAX 64u
ALWAYS_INLINE u64 pp_sm64(u64*st){
u64 z=(*st+=0x9e3779b97f4a7c15ULL);
z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;
z=(z^(z>>27u))*0x94d049bb133111ebULL;
return z^(z>>31u);}
ALWAYS_INLINE u32 pp_add_c(u32 d,u32 dx,u32*mw,u32*vw){
u32 c=d^dx;if(c&1u)return 0u;
*mw=0u;*vw=0u;
for(u32 b=0u;b<31u;b++){
u32 db=(d>>b)&1u,cb=(c>>b)&1u,nc=(c>>(b+1u))&1u;
if(db==cb){if(nc!=db)return 0u;}else{*mw|=1u<<b;if(nc)*vw|=1u<<b;}}
return 1u;}
ALWAYS_INLINE u32 pp_gadd64(u64 B[32],u64 row){
for(u32 s=0u;s<32u;s++){
u32 c=31u-s;
if((row>>c)&1ULL){if(B[c])row^=B[c];else{B[c]=row;return 1u;}}}
return((row>>32u)&1ULL)==0ULL?1u:0u;}
ALWAYS_INLINE u32 pp_prop0(u32 dd,u32 dt,u32*zv_p,u32*zm_p,u32*uv_p,u32*um_p,u32 zq[64],u32 zl,u32 uq[64],u32 ul){
u32 zv=*zv_p,zm=*zm_p,uv=*uv_p,um=*um_p;
while(zl>0u||ul>0u){
while(zl>0u){
u32 i=zq[--zl],vi=(zv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dd>>j)&1u;if(zm&b){if(((zv>>j)&1u)!=rq)return 0u;}else{zm|=b;if(rq)zv|=b;if(zl<64u)zq[zl++]=j;}}
if(i>0u&&vi!=((dd>>i)&1u)){u32 j=i-1u,b=1u<<j;if(zm&b){if(!(zv&b))return 0u;}else{zm|=b;zv|=b;if(zl<64u)zq[zl++]=j;}}
for(u32 ui=0u;ui<32u;ui++){
u32 row=g_pp_ht_ab[4096u+ui];if(!((row>>i)&1u))continue;
u32 ub=1u<<ui,a=0u,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(um&ub){a^=(uv>>ui)&1u;if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}
else if(!cnt){um|=ub;if(a)uv|=ub;if(ul<64u)uq[ul++]=ui;}}}
while(ul>0u){
u32 i=uq[--ul],vi=(uv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dt>>j)&1u;if(um&b){if(((uv>>j)&1u)!=rq)return 0u;}else{um|=b;if(rq)uv|=b;if(ul<64u)uq[ul++]=j;}}
if(i>0u&&vi!=((dt>>i)&1u)){u32 j=i-1u,b=1u<<j;if(um&b){if(!(uv&b))return 0u;}else{um|=b;uv|=b;if(ul<64u)uq[ul++]=j;}}
u32 row=g_pp_ht_ab[4096u+i],a=vi,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}}
*zv_p=zv;*zm_p=zm;*uv_p=uv;*um_p=um;return 1u;}
LOCAL_NOINLINE u32 pp_solve_fv6_cube(u32 d,u32 T,u32*out_fm,u32*out_fv1,u32*out_tot){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32)));
u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32)));
u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32)));
u32 dd=d^(d<<1u),dt=T^(T<<1u);
u32 iz=d&1u,im=1u,iu=T&1u,inm=1u;
zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u)){*out_fm=0u;*out_fv1=0u;*out_tot=0u;return 0u;}
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm;
u32 sp=1u,nc=0u,tot=0u,s1_all=0xffffffffu,s0_all=0u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u&&nc<PP_DS0_MAX_COSETS;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL;
u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_ht_ab[4096u+i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u,free_m=0u,dim=0u;
for(u32 x=0u;x<32u;x++){
if(B[x]){if((B[x]>>32u)&1ULL)base|=1u<<x;}
else{u32 v=1u<<x;for(u32 p=0u;p<32u;p++)if(B[p]&&((B[p]>>x)&1ULL))v|=1u<<p;free_m|=v;dim++;}}
u32 fm_i=~free_m;
tot+=(dim<32u)?(1u<<dim):0xffffffffu;nc++;
s1_all&=(base&fm_i);s0_all|=(base|(~fm_i));
continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum;
zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
*out_fm=nc?(s1_all|(~s0_all)):0u;
*out_fv1=nc?s1_all:0u;
*out_tot=tot;
return nc?1u:0u;}
ALWAYS_INLINE u64 pp_build_dp(u32 caL,u32 ceL,u32 me,u32 ve,u32 di){u32 q1_12=(di&1u)^1u,q1_14=((di>>1u)&1u)^1u;
u32 d0[32] __attribute__((aligned(32)));u32 d1[32] __attribute__((aligned(32)));
u64 tot=0ULL;
for(u32 w31=0u;w31<2u;w31++){
for(u32 st=0u;st<32u;st++)d0[st]=1u;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
u32*rp=(step&1u)?d1:d0;u32*wp=(step&1u)?d0:d1;
u32 cab=(caL>>b)&1u,ceb=(ceL>>b)&1u,cx=(g_pp_core_xa>>b)&1u,cm=(me>>b)&1u,rm=(ve>>b)&1u;
for(u32 st=0u;st<32u;st++){
u32 ca_c=st&1u,ce_c=(st>>1u)&1u,s0v=(st>>2u)&1u,s1v=(st>>3u)&1u,s2v=(st>>4u)&1u;
u32 f=2u;
if(b==31u)f=w31;else if(b==24u)f=s0v^w31^q1_14;else if(b==14u||b==20u)f=s1v^w31^1u;else if(b==29u)f=s1v^w31^q1_12;else if(b==8u||b==27u)f=s2v^w31^1u;
u32 acc=0u,lo=(f<2u)?f:0u,hi=(f<2u)?f:1u;
for(u32 wb=lo;wb<=hi;wb++){
u32 sa=cab+wb+ca_c;if(cx&&((sa&1u)!=1u))continue;
u32 se=ceb+wb+ce_c;if(cm&&((se&1u)!=rm))continue;
u32 ns0=s0v,ns1=s1v,ns2=s2v;
if(b==1u)ns0=wb;
if(b==24u)ns0=0u;
if(b==3u||b==16u||b==22u)ns1=wb;
if(b==14u||b==20u||b==29u)ns1=0u;
if(b==6u||b==10u)ns2=wb;
if(b==8u||b==27u)ns2=0u;
acc+=rp[(sa>>1u)|((se>>1u)<<1u)|(ns0<<2u)|(ns1<<3u)|(ns2<<4u)];}
wp[st]=acc;}}
tot+=(u64)d0[0];}
return tot;}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void);
ALWAYS_INLINE u64 pp_ring_score_n(const u32*A0,const u32*AL15,const u32*E0,const u32*EL15,const u32*EL14,const u32*AL14,const u32*whi,u32 nc,u32 mstep,u32 rca,u32 rce,const u32 k6w[64],u32 nm,u32 me11,u32 ve11,u32 me12,u32 ve12){
u64 s1=0ULL,s2=0ULL;
for(u32 ci=0u;ci<nc;ci++){
u32 a16=A0[ci],al15=AL15[ci],e16=E0[ci],el15=EL15[ci],el14=EL14[ci],al14=AL14[ci],wr=whi[ci];
u32 A18=rca+wr,E18=rce+wr;
u32 T1L=A18-S0(a16)-MAJ(a16,al15,al14),AL13=E18-T1L,EL13=T1L-S1(e16)-CH(e16,el15,el14)-(SHA256_K_18+wr);
u64 g11=0ULL,g12=0ULL;
for(u32 m=0u;m<nm;m+=mstep){
u32 dd=k6w[m]-g_pp_w_m1,aL=a16+dd,eL=e16+dd;
u32 t1L=EL13+S1(eL)+CH(eL,el15,el14)+SHA256_K_18;
u32 caL=t1L+S0(aL)+MAJ(aL,al15,al14),ceL=AL13+t1L;
g11+=pp_build_dp(caL,ceL,me11,ve11,ci&3u);
g12+=pp_build_dp(caL,ceL,me12,ve12,ci&3u);}
s1+=g12*(u64)mstep;s2+=g11*(u64)mstep;}
return s1+s2;}
LOCAL_NOINLINE void pp_optimize_ring(u32*out_ca,u32*out_ce){
u32 r11_dk=((g_pp_dk>>11u)|(g_pp_dk<<21u));
u32 me11=g_pp_core_me4_2q,ve11=g_pp_core_ve4_2q;
u32 me12=g_pp_core_me4_2q|r11_dk,ve12=g_pp_core_ve4_2q|r11_dk;
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
u32 single=g_pp_k6_sup&~(v4|v2),k6[6] __attribute__((aligned(32)));u32 nk=0u;
for(u32 b=0u;b<32u&&nk<4u;b++)if((single>>b)&1u)k6[nk++]=1u<<b;
if((g_pp_k6_sup&v4)==v4&&nk<6u)k6[nk++]=v4;
if((g_pp_k6_sup&v2)==v2&&nk<6u)k6[nk++]=v2;
u32 nm=(1u<<nk);if(nm>PP_RING_K6_MAX)nm=PP_RING_K6_MAX;
u32 k6w[64] __attribute__((aligned(32)));
for(u32 m=0u;m<nm;m++){u32 w=g_pp_w_m1;for(u32 b=0u;b<nk;b++)if((m>>b)&1u)w^=k6[b];k6w[m]=w;}
u64 sv0=g_ts_0,sv1=g_ts_1;
u32 sa=g_in_A17,sd=g_in_db,sg=g_in_gb,sh=g_in_hb,se=g_in_ER15,sl=g_in_AL15;
g_ts_0=0ULL;g_ts_1=0ULL;bool_unpack_r42_outer_0();
u32 vlo[6] __attribute__((aligned(32)))={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=~0ULL;g_ts_1=~0ULL;bool_unpack_r42_outer_0();
u32 vhi[6] __attribute__((aligned(32)))={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=sv0;g_ts_1=sv1;g_in_A17=sa;g_in_db=sd;g_in_gb=sg;g_in_hb=sh;g_in_ER15=se;g_in_AL15=sl;
u32 pm[6] __attribute__((aligned(32))),pv[6] __attribute__((aligned(32)));
for(u32 i=0u;i<6u;i++)pm[i]=~(vlo[i]^vhi[i]);
pv[0]=vlo[0]|g_pp_ring_apm|g_pp_cg25_val_u0;
pv[1]=vlo[1]|g_pp_core_a1_19;
pv[2]=vlo[2]|g_pp_core_e1_20|g_pp_cg25_val_u2;
pv[3]=vlo[3]|g_pp_core_e1_19;
pv[4]=vlo[4]|g_pp_cg25_mask_u4;
pv[5]=vlo[5];
u64 coh_salt[3] __attribute__((aligned(32)))={0xC0000001ULL,0xC0000102ULL,0xC0000203ULL};
u32 tA0[4] __attribute__((aligned(32))),tAL15[4] __attribute__((aligned(32))),tE0[4] __attribute__((aligned(32))),tEL15[4] __attribute__((aligned(32))),tEL14[4] __attribute__((aligned(32))),tAL14[4] __attribute__((aligned(32))),twh[4] __attribute__((aligned(32)));
for(u32 ci=0u;ci<4u;ci++){
u64 cr=0x42694269ULL^coh_salt[ci%3u]^((u64)(ci+1u)*0x94d049bb133111ebULL);
tA0[ci]=((u32)pp_sm64(&cr)&~pm[0])|pv[0];tAL15[ci]=((u32)pp_sm64(&cr)&~pm[1])|pv[1];
tE0[ci]=((u32)pp_sm64(&cr)&~pm[2])|pv[2];tEL15[ci]=((u32)pp_sm64(&cr)&~pm[3])|pv[3];
tEL14[ci]=(((u32)pp_sm64(&cr)&~pm[4])|pv[4])^g_pp_de15_xor;tAL14[ci]=((u32)pp_sm64(&cr)&~pm[5])|pv[5];
twh[ci]=g_pp_w18[ci&3u];}
u32 top_ca[PP_RING_TOP_K] __attribute__((aligned(32)));
u32 top_ce[PP_RING_TOP_K] __attribute__((aligned(32)));
u64 top_sc[PP_RING_TOP_K] __attribute__((aligned(32)));
for(u32 i=0u;i<PP_RING_TOP_K;i++){top_ca[i]=0u;top_ce[i]=0u;top_sc[i]=0ULL;}
for(u32 rs=0u;rs<PP_RING_RESTARTS;rs++){
u64 rng=0x69426901ULL^((u64)(rs+1u)*0x9e3779b97f4a7c15ULL);
u32 ca=(u32)pp_sm64(&rng),ce=(u32)pp_sm64(&rng);
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_HC_CORES,PP_RING_HC_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 st=0u;st<PP_RING_HC_STEPS;st++){
u32 mv=(u32)pp_sm64(&rng),bt=1u<<((mv>>4u)&31u),nca=ca,nce=ce;
u32 kind=mv&7u;
if(kind==0u)nca^=bt;else if(kind==1u)nce^=bt;
else if(kind==2u){nca+=bt;nce+=bt;}else if(kind==3u){nca-=bt;nce-=bt;}
else if(kind==4u){nca^=bt;nce^=bt;}else if(kind==5u)nca+=bt;
else if(kind==6u)nce+=bt;else{nca^=1u<<((mv>>9u)&31u);nce^=1u<<((mv>>14u)&31u);}
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_HC_CORES,PP_RING_HC_MSTEP,nca,nce,k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=nca;ce=nce;cur=sc;}}
u32 wi=0u;for(u32 i=1u;i<PP_RING_TOP_K;i++)if(top_sc[i]<top_sc[wi])wi=i;
if(cur>top_sc[wi]){top_sc[wi]=cur;top_ca[wi]=ca;top_ce[wi]=ce;}}
u32 fin_ca[PP_RING_FINAL_K] __attribute__((aligned(32)));
u32 fin_ce[PP_RING_FINAL_K] __attribute__((aligned(32)));
u64 fin_sc[PP_RING_FINAL_K] __attribute__((aligned(32)));
for(u32 i=0u;i<PP_RING_FINAL_K;i++){fin_ca[i]=0u;fin_ce[i]=0u;fin_sc[i]=0ULL;}
for(u32 ti=0u;ti<PP_RING_TOP_K;ti++){
u32 ca=top_ca[ti],ce=top_ce[ti];
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL1_CORES,PP_RING_POL1_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 p=0u;p<PP_RING_POL1_PASSES;p++){
u32 imp=0u;
for(u32 k=0u;k<32u;k++){
u32 bt=1u<<k;
u32 cA[6] __attribute__((aligned(32)))={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6] __attribute__((aligned(32)))={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
for(u32 q=0u;q<6u;q++){
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL1_CORES,PP_RING_POL1_MSTEP,cA[q],cE[q],k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=cA[q];ce=cE[q];cur=sc;imp=1u;}}}
if(!imp)break;}
u32 wi=0u;for(u32 i=1u;i<PP_RING_FINAL_K;i++)if(fin_sc[i]<fin_sc[wi])wi=i;
if(cur>fin_sc[wi]){fin_sc[wi]=cur;fin_ca[wi]=ca;fin_ce[wi]=ce;}}
for(u32 fi=0u;fi<PP_RING_FINAL_K;fi++){
u32 ca=fin_ca[fi],ce=fin_ce[fi];
u64 cur=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL2_CORES,PP_RING_POL2_MSTEP,ca,ce,k6w,nm,me11,ve11,me12,ve12);
for(u32 p=0u;p<PP_RING_POL2_PASSES;p++){
u32 imp=0u;
for(u32 k=0u;k<32u;k++){
u32 bt=1u<<k;
u32 cA[6] __attribute__((aligned(32)))={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6] __attribute__((aligned(32)))={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
for(u32 q=0u;q<6u;q++){
u64 sc=pp_ring_score_n(tA0,tAL15,tE0,tEL15,tEL14,tAL14,twh,PP_RING_POL2_CORES,PP_RING_POL2_MSTEP,cA[q],cE[q],k6w,nm,me11,ve11,me12,ve12);
if(sc>cur){ca=cA[q];ce=cE[q];cur=sc;imp=1u;}}}
if(!imp)break;}
fin_ca[fi]=ca;fin_ce[fi]=ce;}
u32 best_ca=fin_ca[0],best_ce=fin_ce[0];u64 best_val=0ULL;
for(u32 fi=0u;fi<PP_RING_FINAL_K;fi++){
u64 acc=0ULL;
for(u32 ci=0u;ci<PP_RING_VAL_CORES;ci++){
u64 vr=0x69420001ULL^coh_salt[ci%3u]^((u64)(ci+1u)*0x94d049bb133111ebULL);
u32 vA0=((u32)pp_sm64(&vr)&~pm[0])|pv[0],vAL15=((u32)pp_sm64(&vr)&~pm[1])|pv[1];
u32 vE0=((u32)pp_sm64(&vr)&~pm[2])|pv[2],vEL15=((u32)pp_sm64(&vr)&~pm[3])|pv[3];
u32 vEL14=(((u32)pp_sm64(&vr)&~pm[4])|pv[4])^g_pp_de15_xor,vAL14=((u32)pp_sm64(&vr)&~pm[5])|pv[5];
u32 vwh=g_pp_w18[ci&3u];
acc+=pp_ring_score_n(&vA0,&vAL15,&vE0,&vEL15,&vEL14,&vAL14,&vwh,1u,1u,fin_ca[fi],fin_ce[fi],k6w,nm,me11,ve11,me12,ve12);}
if(acc>best_val){best_val=acc;best_ca=fin_ca[fi];best_ce=fin_ce[fi];}}
*out_ca=best_ca;*out_ce=best_ce;}
LOCAL_NOINLINE u32 pp_find_ds0_wit_exact(u32 d,u32 T){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32)));
u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32)));
u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32)));
u32 dd=d^(d<<1u),dt=T^(T<<1u);
u32 iz=d&1u,im=1u,iu=T&1u,inm=1u;
zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u))return 0u;
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm;
u32 sp=1u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL;
u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_ht_ab[4096u+i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u;
for(u32 x=0u;x<32u;x++)if(B[x]&&((B[x]>>32u)&1ULL))base|=1u<<x;
if(ds0_add(base,d)==T)return base;
continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum;
zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
return 0u;}

LOCAL_NOINLINE void pp_derive_tsh_table(void){
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
u32 np=0u,neg4=0u-g_pp_dw_m4;
for(u32 k=0u;k<31u&&np<512u;k++){
u32 dp=1u<<k,dn=0u-dp;u32 vs[64] __attribute__((aligned(32))),wp[64] __attribute__((aligned(32))),wn[64] __attribute__((aligned(32)));u16 cp[64] __attribute__((aligned(32))),cn[64] __attribute__((aligned(32)));u32 nv=0u;
u32 st=SHA256_IV_5^(k*0x9e3779b9u);
for(u32 i=0u;i<2048u;i++){st=pp_xs32(st);u32 sp=ds0_add(st,dp),f=64u;for(u32 j=0u;j<nv;j++)if(vs[j]==sp){f=j;break;}if(f<64u){if(cp[f]<65535u)cp[f]++;}else if(nv<64u){vs[nv]=sp;wp[nv]=st;wn[nv]=0u;cp[nv]=1u;cn[nv]=0u;nv++;}}
for(u32 i=0u;i<2048u;i++){st=pp_xs32(st);u32 sn=ds0_add(st,dn);for(u32 j=0u;j<nv;j++)if(vs[j]==sn){if(cn[j]==0u)wn[j]=st;if(cn[j]<65535u)cn[j]++;break;}}
for(u32 j=0u;j<nv&&np<512u;j++){
if(cp[j]>=64u&&cn[j]>=64u&&(vs[j]&0xFFFFu)==0u&&vs[j]!=0u){
if((dp==4u&&(wp[j]&4u)!=0u)||(dn==0xFFFFFFFCu&&(wn[j]&4u)!=4u))continue;
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
u32 ok0=pp_solve_fv6_cube(dp,vs[j],&fm0,&fv0,&c0);
u32 ok1=pp_solve_fv6_cube(dn,vs[j],&fm1,&fv1,&c1);
if(ok0&&ok1&&c0>0u&&c1>0u&&(c0>>24u)+(c1>>24u)>=1u){
g_pp_ht_k[np]=vs[j];g_pp_ht_ab[np]=dp;g_pp_ht_ab[512u+np]=dn;g_pp_ht_ab[1024u+np]=c0+c1;
g_pp_ht_ab[1536u+np]=wp[j];g_pp_ht_ab[2048u+np]=wn[j];np++;}}}}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH;
g_pp_tsh_sh[base]=0u;g_pp_tsh_d7_0[base]=0u;g_pp_tsh_d7_1[base]=0u;g_pp_tsh_w7_0[base]=0u;g_pp_tsh_w7_1[base]=0u;g_pp_tsh_w6[base]=g_pp_wf_wit[bi];
u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
u32 sel[2] __attribute__((aligned(32)));u64 sc_sel[2] __attribute__((aligned(32)));
for(u32 q=0u;q<2u;q++){sel[q]=np;sc_sel[q]=0ULL;}
for(u32 i=0u;i<np;i++){
u32 shv=g_pp_ht_k[i],d6=(0u-d15)-shv,fm=0u,fv=0u,c6=0u;
if(!pp_solve_fv6_cube(d6,neg4,&fm,&fv,&c6)||c6==0u)continue;
u64 sc=(u64)c6*(u64)g_pp_ht_ab[1024u+i];
u32 dup=0u;
for(u32 q=0u;q<2u;q++){if(sel[q]<np&&g_pp_ht_k[sel[q]]==shv){dup=1u;if(sc>sc_sel[q]){sel[q]=i;sc_sel[q]=sc;}break;}}
if(dup)continue;
u32 pos=2u;for(u32 q=0u;q<2u;q++){if(sc>sc_sel[q]){pos=q;break;}}
if(pos<2u){for(u32 q=1u;q>pos;q--){sel[q]=sel[q-1u];sc_sel[q]=sc_sel[q-1u];}sel[pos]=i;sc_sel[pos]=sc;}}
if(sel[0]<np&&sel[1]<np&&g_pp_ht_k[sel[0]]>g_pp_ht_k[sel[1]]){u32 tmp=sel[0];sel[0]=sel[1];sel[1]=tmp;}
for(u32 q=0u;q<2u;q++){
u32 si=q+1u,idx=sel[q];
if(idx<np){g_pp_tsh_sh[base+si]=g_pp_ht_k[idx];g_pp_tsh_d7_0[base+si]=g_pp_ht_ab[idx];g_pp_tsh_d7_1[base+si]=g_pp_ht_ab[512u+idx];g_pp_tsh_w7_0[base+si]=g_pp_ht_ab[1536u+idx];g_pp_tsh_w7_1[base+si]=g_pp_ht_ab[2048u+idx];}
else{g_pp_tsh_sh[base+si]=0u;g_pp_tsh_d7_0[base+si]=0u;g_pp_tsh_d7_1[base+si]=0u;g_pp_tsh_w7_0[base+si]=0u;g_pp_tsh_w7_1[base+si]=0u;}}}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH,_fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
for(u32 q=0u;q<2u;q++){
u32 si=q+1u,shv=g_pp_tsh_sh[base+si],dp=g_pp_tsh_d7_0[base+si];
if(shv!=0u||dp!=0u){
u32 d6=(0u-d15)-shv;
g_pp_tsh_w6[base+si]=pp_find_ds0_wit_exact(d6,neg4);
}else{g_pp_tsh_w6[base+si]=g_pp_wf_wit[bi];}}}}
LOCAL_NOINLINE void preprocess_derive_05fe_constants(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_m_e19&~g_pp_core_e1_20;g_pp_core_me4=(g_pp_core_ve4|g_pp_core_e2_20)|r11_dk;
g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
g_pp_de15_xor=dk^g_pp_core_e1_20;g_pp_s1_de15_xor=S1(g_pp_de15_xor);
{u32 aug_l[32] __attribute__((aligned(32)));u32 aug_r[32] __attribute__((aligned(32)));
for(u32 r=0u;r<32u;r++){aug_l[r]=0u;aug_r[r]=1u<<r;}
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)aug_l[r]|=((col>>r)&1u)<<j;}
for(u32 c=0u;c<32u;c++){
u32 pv=c;while(pv<32u&&!((aug_l[pv]>>c)&1u))pv++;
if(pv!=c&&pv<32u){u32 tl=aug_l[c];aug_l[c]=aug_l[pv];aug_l[pv]=tl;u32 tr=aug_r[c];aug_r[c]=aug_r[pv];aug_r[pv]=tr;}
for(u32 r=0u;r<32u;r++)if(r!=c&&((aug_l[r]>>c)&1u)){aug_l[r]^=aug_l[c];aug_r[r]^=aug_r[c];}}
for(u32 r=0u;r<32u;r++)g_pp_s0inv_rows[r]=aug_r[r];}
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;u32 idx=pp_hash(d)&511u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}}
for(u32 k=0u;k<128u;k++){u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;u32 idx=pp_hash(d)&255u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}}
u32 best_d2=0u,best_ad2=~0u,best_neg2=1u,best_gm2=0u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=SHA256_IV_1,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm&~x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(!ok)continue;
u32 neg=(d2&dk)?1u:0u,ad=neg?(0u-d2):d2;
if(ad>best_ad2||(ad==best_ad2&&neg>best_neg2))continue;
for(u32 ii=0u;ii<32768u;ii++)g_pp_ht_c[ii]=0u;
u32 sp=SHA256_IV_4,gm=0u;
for(u32 it=0u;it<4194304u;it++){sp=pp_xs32(sp);u32 t3=0u-ds0_add(sp,d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(sp,d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u){g_pp_ht_c[sl]++;if((u32)g_pp_ht_c[sl]>gm)gm=(u32)g_pp_ht_c[sl];}}}}}
if(ad<best_ad2||neg<best_neg2||gm>best_gm2){best_ad2=ad;best_neg2=neg;best_gm2=gm;best_d2=d2;}}
g_pp_dw_m2=best_d2;
u32 b_s01=99u,b_naf=99u,b_pop=99u,lo19_opt=0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue;
u32 sp01=pp_popcnt32(s0(d))+pp_popcnt32(s1(d)),nw=pp_naf_wt32(d),pc=pp_popcnt32(d);
if(sp01<b_s01||(sp01==b_s01&&(nw<b_naf||(nw==b_naf&&pc<b_pop)))){b_s01=sp01;b_naf=nw;b_pop=pc;lo19_opt=d&0x7ffffu;}}
u32 lo19_mir=(0u-lo19_opt)&0x7ffffu;
u32 d_opt=~0u,d_mir=~0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue;
if((d&0x7ffffu)==lo19_opt&&d<d_opt)d_opt=d;
if((d&0x7ffffu)==lo19_mir&&d<d_mir)d_mir=d;}
u32 best_d3=(d_mir<=d_opt)?d_mir:d_opt,alt_d3=(d_mir<=d_opt)?d_opt:d_mir;
g_pp_d15_b0=best_d3;g_pp_d15_b1=alt_d3;g_pp_d15_diff=alt_d3-best_d3;g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=SHA256_IV_4;
for(u32 it=0u;it<16777216u;it++){s15=pp_xs32(s15);u32 t3=0u-ds0_add(s15,best_d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(s15,best_d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}}}}
u32 gmax=0u;for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),b_j=0u,b_pc=33u,b_mc=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj<thr)continue;
u32 cd3=g_pp_x3[j],pc=pp_popcnt32(cd3);if(pc>b_pc)continue;
for(u32 z=0u;z<32768u;z++){g_pp_ht_k[z]=0u;g_pp_ht_ab[z]=0u;}
u32 sq=SHA256_IV_6,mc=0u;
for(u32 it=0u;it<1048576u;it++){sq=pp_xs32(sq);u32 sa=s0(sq+cd3),sb=s0(sq);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(sq,cd3)&0xFu)==0u){u32 d4q=sb-sa;if(!d4q)continue;u32 ix=pp_hash(d4q)&32767u;for(u32 pr=0u;pr<32u;pr++){u32 sl=(ix+pr)&32767u;if(!g_pp_ht_ab[sl]){g_pp_ht_k[sl]=d4q;g_pp_ht_ab[sl]=1u;if(1u>mc)mc=1u;break;}if(g_pp_ht_k[sl]==d4q){g_pp_ht_ab[sl]++;if(g_pp_ht_ab[sl]>mc)mc=g_pp_ht_ab[sl];break;}}}}
if(mc>=100u&&(pc<b_pc||(pc==b_pc&&mc>b_mc))){b_pc=pc;b_mc=mc;b_j=j;}}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;}
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=SHA256_IV_6;
for(u32 it=0u;it<16777216u;it++){s14=pp_xs32(s14);u32 sa=s0(s14+best_d3),sb=s0(s14);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(s14,best_d3)&0xFu)==0u){u32 d4=sb-sa;if(!d4)continue;u32 idx=pp_hash(d4)&32767u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&32767u;if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}}}}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
u32 t_vals[16] __attribute__((aligned(32))),t_n0[16] __attribute__((aligned(32))),t_n1[16] __attribute__((aligned(32))),nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if((g_pp_img[a]&dk)==0u){for(u32 b=a;b<8u;b++)if((g_pp_img[b]&dk)==0u){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],scnt=0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z]))scnt++;
if(scnt>0u){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=scnt;g_pp_ht_ab[4384u+nd4]=(u32)g_pp_ht_c[sl];nd4++;}}
u32 best_d4=~0u,best_sat=0u,best_dist=~0u,fv6_calls=0u;
for(u32 q=0u;q<nd4&&fv6_calls+2u<=PP_DS0_CALL_CAP;q++){
u32 d4c=g_pp_ht_ab[4128u+q],neg4c=0u-d4c,scnt=g_pp_ht_ab[4256u+q];
u32 dist=(d4c>(dk>>2u))?(d4c-(dk>>2u)):((dk>>2u)-d4c);
if(scnt<best_sat||(scnt==best_sat&&(dist>best_dist||(dist==best_dist&&d4c>=best_d4))))continue;
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
u32 ok0=pp_solve_fv6_cube(0u-g_pp_d15_b0,neg4c,&fm0,&fv0,&c0);fv6_calls++;
u32 ok1=pp_solve_fv6_cube(0u-g_pp_d15_b1,neg4c,&fm1,&fv1,&c1);fv6_calls++;
if(ok0&&ok1&&fm0==fm1&&pp_popcnt32(fm0)==9u&&c0>=16384u&&c1>=16384u){
best_sat=scnt;best_dist=dist;best_d4=d4c;}}
u32 best_d5=0u-g_pp_img[6];
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
if(fv6_calls+2u<=PP_DS0_CALL_CAP){
(void)pp_solve_fv6_cube(0u-g_pp_d15_b0,0u-best_d4,&fm0,&fv0,&c0);
(void)pp_solve_fv6_cube(0u-g_pp_d15_b1,0u-best_d4,&fm1,&fv1,&c1);}
g_pp_fm6_mask=fm0;g_pp_fv_base_0=fv0;g_pp_fv_base_1=fv1;
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=0u;g_pp_dw_front=0u-best_d3;
g_pp_dw_next=0u;}
{u32 sr=SHA256_IV_0,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;}
{u32 sm=SHA256_IV_1,wm=0u,t0_m1=0u-g_pp_dw_m2,best_w17=0u,best_abs12=~0u;g_pp_dw_m6=0u;
for(u32 i=0u;i<65536u;i++){sm=pp_xs32(sm);u32 w=sm&~x1;if(ds0_add(w,g_pp_dw_m1)==t0_m1){u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2b=((w>>2u)^(w>>30u))&1u;if(p0==1u&&p1==1u&&p2b==1u){u32 cd=0u-ds1_add(w,g_pp_dw_m1),ab=(cd&dk)?(0u-cd):cd;if(ab>best_abs12||(ab==best_abs12&&cd>=g_pp_dw_m6))continue;u32 c13=0u,s13=SHA256_IV_6;for(u32 it=0u;it<262144u;it++){s13=pp_xs32(s13);if(ds0_add(s13,g_pp_dw_m5)==(0u-cd))c13++;}if(c13>=140u){best_abs12=ab;best_w17=w;g_pp_dw_m6=cd;}}}}
wm=best_w17;u32 t1_m1=0u-g_pp_dw_m6;u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;bit<<=1u;}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)!=0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)==0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=wm&ks;
g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));
g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
pp_optimize_ring(&g_pp_ring_ca,&g_pp_ring_ce);g_pp_A_top=g_pp_ring_ca+g_pp_w_ref;g_pp_E_top=g_pp_ring_ce+g_pp_w_ref;{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=SHA256_IV_4^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;u32 s2=SHA256_IV_4,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
{u32 neg4=0u-g_pp_dw_m4;for(u32 bi=0u;bi<32u;bi++){u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6=0u-d15,sf=SHA256_IV_3^(bi*0x9e3779b9u),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit[bi]=wff;}}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;
g_pp_d13[0]=g_pp_img[7];g_pp_d13[1]=g_pp_img[6];g_pp_d13[2]=g_pp_img[5];g_pp_d13[3]=g_pp_img[4];
g_pp_d13_imj0[0]=g_pp_img[7];g_pp_d13_imj1[0]=g_pp_img[5];g_pp_d13_imj0[1]=g_pp_img[6];g_pp_d13_imj1[1]=g_pp_img[4];
g_pp_d13_imj0[2]=g_pp_img[7];g_pp_d13_imj1[2]=g_pp_img[5];g_pp_d13_imj0[3]=g_pp_img[6];g_pp_d13_imj1[3]=g_pp_img[4];
for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=SHA256_IV_0^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
g_pp_w14_t[0]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);
g_pp_w14_t[1]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);
g_pp_w14_t[2]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);
g_pp_w14_t[3]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[2]-g_pp_d13_imj0[2]);
g_pp_w14_t[4]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj0[3]);
g_pp_w14_t[5]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);pp_derive_tsh_table();}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void){g_in_A17=0x00000800u|(((u32)((g_ts_0)&0x1ULL))<<1u)|(((u32)(((g_ts_0>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_0>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_0>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_0>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_0>>11u))&0x3fULL))|(((u32)(((g_ts_0>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_0>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_0>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_0>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_0>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_0>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_0>>35u))&0x3ULL))|(((u32)(((g_ts_0>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_0>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_0>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_0>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_0>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_0>>46u))&0x1ffULL))|(((u32)(((g_ts_0>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>60u))&0xfULL))<<19u)|(((u32)((g_ts_1)&0x3fULL))<<23u)|(((u32)(((g_ts_1>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_1>>7u))&0x1ffULL))|(((u32)(((g_ts_1>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_1>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_1>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_1>>34u))&0xffffULL))|(((u32)(((g_ts_1>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void){g_in_A17=0x00000800u|(((u32)((g_ts_2)&0x1ULL))<<1u)|(((u32)(((g_ts_2>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_2>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_2>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_2>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_2>>11u))&0x3fULL))|(((u32)(((g_ts_2>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_2>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_2>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_2>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_2>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_2>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_2>>35u))&0x3ULL))|(((u32)(((g_ts_2>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_2>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_2>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_2>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_2>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_2>>46u))&0x1ffULL))|(((u32)(((g_ts_2>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>60u))&0xfULL))<<19u)|(((u32)((g_ts_3)&0x3fULL))<<23u)|(((u32)(((g_ts_3>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_3>>7u))&0x1ffULL))|(((u32)(((g_ts_3>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_3>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_3>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_3>>34u))&0xffffULL))|(((u32)(((g_ts_3>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void){g_in_A17=0x00000800u|(((u32)((g_ts_4)&0x1ULL))<<1u)|(((u32)(((g_ts_4>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_4>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_4>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_4>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_4>>11u))&0x3fULL))|(((u32)(((g_ts_4>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_4>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_4>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_4>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_4>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_4>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_4>>35u))&0x3ULL))|(((u32)(((g_ts_4>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_4>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_4>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_4>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_4>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_4>>46u))&0x1ffULL))|(((u32)(((g_ts_4>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>60u))&0xfULL))<<19u)|(((u32)((g_ts_5)&0x3fULL))<<23u)|(((u32)(((g_ts_5>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_5>>7u))&0x1ffULL))|(((u32)(((g_ts_5>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_5>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_5>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_5>>34u))&0xffffULL))|(((u32)(((g_ts_5>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void){g_in_A17=0x00000800u|(((u32)((g_ts_6)&0x1ULL))<<1u)|(((u32)(((g_ts_6>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_6>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_6>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_6>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_6>>11u))&0x3fULL))|(((u32)(((g_ts_6>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_6>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_6>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_6>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_6>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_6>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_6>>35u))&0x3ULL))|(((u32)(((g_ts_6>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_6>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_6>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_6>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_6>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_6>>46u))&0x1ffULL))|(((u32)(((g_ts_6>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>60u))&0xfULL))<<19u)|(((u32)((g_ts_7)&0x3fULL))<<23u)|(((u32)(((g_ts_7>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_7>>7u))&0x1ffULL))|(((u32)(((g_ts_7>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_7>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_7>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_7>>34u))&0xffffULL))|(((u32)(((g_ts_7>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void){g_in_A17=0x00000800u|(((u32)((g_ts_8)&0x1ULL))<<1u)|(((u32)(((g_ts_8>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_8>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_8>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_8>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_8>>11u))&0x3fULL))|(((u32)(((g_ts_8>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_8>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_8>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_8>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_8>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_8>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_8>>35u))&0x3ULL))|(((u32)(((g_ts_8>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_8>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_8>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_8>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_8>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_8>>46u))&0x1ffULL))|(((u32)(((g_ts_8>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>60u))&0xfULL))<<19u)|(((u32)((g_ts_9)&0x3fULL))<<23u)|(((u32)(((g_ts_9>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_9>>7u))&0x1ffULL))|(((u32)(((g_ts_9>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_9>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_9>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_9>>34u))&0xffffULL))|(((u32)(((g_ts_9>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void){g_in_A17=0x00000800u|(((u32)((g_ts_10)&0x1ULL))<<1u)|(((u32)(((g_ts_10>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_10>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_10>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_10>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_10>>11u))&0x3fULL))|(((u32)(((g_ts_10>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_10>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_10>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_10>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_10>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_10>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_10>>35u))&0x3ULL))|(((u32)(((g_ts_10>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_10>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_10>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_10>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_10>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_10>>46u))&0x1ffULL))|(((u32)(((g_ts_10>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>60u))&0xfULL))<<19u)|(((u32)((g_ts_11)&0x3fULL))<<23u)|(((u32)(((g_ts_11>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_11>>7u))&0x1ffULL))|(((u32)(((g_ts_11>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_11>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_11>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_11>>34u))&0xffffULL))|(((u32)(((g_ts_11>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void){g_in_A17=0x00000800u|(((u32)((g_ts_12)&0x1ULL))<<1u)|(((u32)(((g_ts_12>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_12>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_12>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_12>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_12>>11u))&0x3fULL))|(((u32)(((g_ts_12>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_12>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_12>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_12>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_12>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_12>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_12>>35u))&0x3ULL))|(((u32)(((g_ts_12>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_12>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_12>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_12>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_12>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_12>>46u))&0x1ffULL))|(((u32)(((g_ts_12>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>60u))&0xfULL))<<19u)|(((u32)((g_ts_13)&0x3fULL))<<23u)|(((u32)(((g_ts_13>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_13>>7u))&0x1ffULL))|(((u32)(((g_ts_13>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_13>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_13>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_13>>34u))&0xffffULL))|(((u32)(((g_ts_13>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void){g_in_A17=0x00000800u|(((u32)((g_ts_14)&0x1ULL))<<1u)|(((u32)(((g_ts_14>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_14>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_14>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_14>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_14>>11u))&0x3fULL))|(((u32)(((g_ts_14>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_14>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_14>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_14>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_14>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_14>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_14>>35u))&0x3ULL))|(((u32)(((g_ts_14>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_14>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_14>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_14>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_14>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_14>>46u))&0x1ffULL))|(((u32)(((g_ts_14>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>60u))&0xfULL))<<19u)|(((u32)((g_ts_15)&0x3fULL))<<23u)|(((u32)(((g_ts_15>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_15>>7u))&0x1ffULL))|(((u32)(((g_ts_15>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_15>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_15>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_15>>34u))&0xffffULL))|(((u32)(((g_ts_15>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void){g_in_A17=0x00000800u|(((u32)((g_ts_16)&0x1ULL))<<1u)|(((u32)(((g_ts_16>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_16>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_16>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_16>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_16>>11u))&0x3fULL))|(((u32)(((g_ts_16>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_16>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_16>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_16>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_16>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_16>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_16>>35u))&0x3ULL))|(((u32)(((g_ts_16>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_16>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_16>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_16>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_16>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_16>>46u))&0x1ffULL))|(((u32)(((g_ts_16>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>60u))&0xfULL))<<19u)|(((u32)((g_ts_17)&0x3fULL))<<23u)|(((u32)(((g_ts_17>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_17>>7u))&0x1ffULL))|(((u32)(((g_ts_17>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_17>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_17>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_17>>34u))&0xffffULL))|(((u32)(((g_ts_17>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_9(void){g_in_A17=0x00000800u|(((u32)((g_ts_18)&0x1ULL))<<1u)|(((u32)(((g_ts_18>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_18>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_18>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_18>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_18>>11u))&0x3fULL))|(((u32)(((g_ts_18>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_18>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_18>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_18>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_18>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_18>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_18>>35u))&0x3ULL))|(((u32)(((g_ts_18>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_18>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_18>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_18>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_18>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_18>>46u))&0x1ffULL))|(((u32)(((g_ts_18>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>60u))&0xfULL))<<19u)|(((u32)((g_ts_19)&0x3fULL))<<23u)|(((u32)(((g_ts_19>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_19>>7u))&0x1ffULL))|(((u32)(((g_ts_19>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_19>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_19>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_19>>34u))&0xffffULL))|(((u32)(((g_ts_19>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>63u))&0x1ULL))<<31u);}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(!g_p1_dfs_go||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done){g_p1_dfs_go=0u;return;}
{
g_p1_n_f14++;g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=g_in_AL15^(u32)(g_p1_n_f14*0x9e3779b9u);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;g_surv_f14.sh=g_p1_cur_sh;g_surv_f14.shi=g_p1_cur_shi;
if(phase1_close_f14_survivor()){g_p1_win_done=1u;g_p1_dfs_go=0u;}
}}
#ifndef R42_D3_FLAT_C_INC
#define R42_D3_FLAT_C_INC
#ifndef R42_D3_STATS
#define R42_D3_STATS 0
#endif
#if R42_D3_STATS
#define _D3_SP()  do { g_d3_f13_p++; } while (0)
#define _D3_SE()  do { g_d3_f13_ex++; } while (0)
#define _D3_SL()  do { g_d3_f14_leaf++; } while (0)
#else
#define _D3_SP()  do { } while (0)
#define _D3_SE()  do { } while (0)
#define _D3_SL()  do { } while (0)
#endif
ALWAYS_INLINE u32 _d3_f13_b0_init(u32 u){
u32 d0 =(g_f14_ca1 & 1u)^ u,d1 =(g_f14_ca2 & 1u)^ u;
u32 d2 =(g_f14_ce1 & 1u)^ u,d3 =(g_f14_ce2 & 1u)^ u;
u32 nb0 =((g_f14_ca1 & 1u)^ 1u)& u,nb1 =((g_f14_ca2 & 1u)^ 1u)& u;
u32 nb2 =((g_f14_ce1 & 1u)^ 1u)& u,nb3 =((g_f14_ce2 & 1u)^ 1u)& u;
u32 mR =(g_f14_mar_b & 1u)^((g_f14_mar_x & 1u)& d0);
u32 mL =(g_f14_mal_b & 1u)^((g_f14_mal_x & 1u)& d1);
u32 cR =(g_f14_cer_b & 1u)^((g_f14_cer_e & 1u)& d2);
u32 cL =(g_f14_cel_b & 1u)^((g_f14_cel_e & 1u)& d3);
u32 rh =(g_f14_rhs14 & 1u)^ 1u,nmL = mL ^ 1u,ncR = cR ^ 1u;
u32 fa0 = mR ^ cL,s0_ = fa0 ^ nmL,k0 =(mR & cL)|(fa0 & nmL);
u32 s1_ =(ncR ^ rh)^ 1u,k1 =(ncR & rh)|(ncR ^ rh);
u32 ok =(s0_ ^ s1_)^ 1u,k2 = s0_ & s1_;
u32 fa2 = k0 ^ k1,s2_ = fa2 ^ k2,u1 =(k0 & k1)|(fa2 & k2);
u32 nc0 = s2_ ^ 1u,u2 = s2_;
u32 nc1 = u1 ^ u2,nc2 = u1 & u2;
return(ok << 7u)| nb0 |(nb1 << 1u)|(nb2 << 2u)|(nb3 << 3u)|(nc0 << 4u)|(nc1 << 5u)|(nc2 << 6u);
}
#define _D3_SG() do{if(!g_p1_dfs_go)return;r42_v5c_ring64x64_tick(&g_p1_rlo_d3s,&g_p1_rhi_d3s,&g_p1_hc_d3s,P1_SUB_CAP_D3_STEP);}while(0)
ALWAYS_INLINE void _d3_run_f13_flat(u32 w14_seed){
_D3_SP();
u32 cw0 =(w14_seed & 1u)?(w14_seed ^ 0x00020801u): w14_seed;
for(u32 br0 = 0u;br0 < 2u;br0++){
_D3_SG();u32 r0 = _d3_f13_b0_init(br0);
if(r0 >> 7u){
_D3_SE();
_D3_SG();u32 rx0 = bool_f13_step_w_1(r0,cw0);
if(rx0 >> 7u){
_D3_SP();
u32 cw2 =((cw0 >> 2u)& 1u)?(cw0 ^ 0x40060204u): cw0;
for(u32 br2 = 0u;br2 < 2u;br2++){
_D3_SG();u32 r2 = bool_f13_step_2(rx0,br2);
if(r2 >> 7u){
_D3_SE();_D3_SG();u32 r3 = bool_f13_step_w_3(r2,cw2);
if(r3 >> 7u){
_D3_SE();_D3_SG();u32 r4 = bool_f13_step_w_4(r3,cw2);
if(r4 >> 7u){
_D3_SE();_D3_SG();u32 r5 = bool_f13_step_w_5(r4,cw2);
if(r5 >> 7u){
_D3_SE();_D3_SG();u32 r6 = bool_f13_step_w_6(r5,cw2);
if(r6 >> 7u){
_D3_SP();
u32 cw7 =((cw2 >> 7u)& 1u)?(cw2 ^ 0x00000080u): cw2;
for(u32 br7 = 0u;br7 < 2u;br7++){
_D3_SG();u32 r7 = bool_f13_step_7(r6,br7);
if(r7 >> 7u){
_D3_SE();_D3_SG();u32 r8 = bool_f13_step_w_8(r7,cw7);
if(r8 >> 7u){
_D3_SE();_D3_SG();u32 r9 = bool_f13_step_w_9(r8,cw7);
if(r9 >> 7u){
_D3_SE();_D3_SG();u32 r10 = bool_f13_step_w_10(r9,cw7);
if(r10 >> 7u){
_D3_SE();_D3_SG();u32 r11 = bool_f13_step_w_11(r10,cw7);
if(r11 >> 7u){
_D3_SE();_D3_SG();u32 r12 = bool_f13_step_w_12(r11,cw7);
if(r12 >> 7u){
_D3_SE();_D3_SG();u32 r13 = bool_f13_step_w_13(r12,cw7);
if(r13 >> 7u){
_D3_SE();_D3_SG();u32 r14 = bool_f13_step_w_14(r13,cw7);
if(r14 >> 7u){
_D3_SE();_D3_SG();u32 r15 = bool_f13_step_w_15(r14,cw7);
if(r15 >> 7u){
_D3_SE();_D3_SG();u32 r16 = bool_f13_step_w_16(r15,cw7);
if(r16 >> 7u){
_D3_SP();
u32 cw17 =((cw7 >> 17u)& 1u)?(cw7 ^ 0x00860000u): cw7;
for(u32 br17 = 0u;br17 < 2u;br17++){
_D3_SG();u32 r17 = bool_f13_step_17(r16,br17);
if(r17 >> 7u){
_D3_SP();
u32 cw18 =((cw17 >> 18u)& 1u)?(cw17 ^ 0x00440000u): cw17;
for(u32 br18 = 0u;br18 < 2u;br18++){
_D3_SG();u32 r18 = bool_f13_step_18(r17,br18);
if(r18 >> 7u){
_D3_SE();_D3_SG();u32 r19 = bool_f13_step_w_19(r18,cw18);
if(r19 >> 7u){
_D3_SE();_D3_SG();u32 r20 = bool_f13_step_w_20(r19,cw18);
if(r20 >> 7u){
_D3_SE();_D3_SG();u32 r21 = bool_f13_step_w_21(r20,cw18);
if(r21 >> 7u){
_D3_SE();_D3_SG();u32 r22 = bool_f13_step_w_22(r21,cw18);
if(r22 >> 7u){
_D3_SE();_D3_SG();u32 r23 = bool_f13_step_w_23(r22,cw18);
if(r23 >> 7u){
_D3_SE();_D3_SG();u32 r24 = bool_f13_step_w_24(r23,cw18);
if(r24 >> 7u){
_D3_SE();_D3_SG();u32 r25 = bool_f13_step_w_25(r24,cw18);
if(r25 >> 7u){
_D3_SE();_D3_SG();u32 r26 = bool_f13_step_w_26(r25,cw18);
if(r26 >> 7u){
_D3_SE();_D3_SG();u32 r27 = bool_f13_step_w_27(r26,cw18);
if(r27 >> 7u){
_D3_SE();_D3_SG();u32 r28 = bool_f13_step_w_28(r27,cw18);
if(r28 >> 7u){
_D3_SE();_D3_SG();u32 r29 = bool_f13_step_w_29(r28,cw18);
if(r29 >> 7u){
_D3_SE();_D3_SG();u32 r30 = bool_f13_step_w_30(r29,cw18);
if(r30 >> 7u){
_D3_SE();_D3_SG();u32 r31 = bool_f13_step_w_31(r30,cw18);
if(r31 >> 7u){
_D3_SL();
g_f14_win_w14 = cw18;
f13_leaf_v13();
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
cw18 ^= 0x00440000u;
}
}
cw17 ^= 0x00860000u;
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
cw7 ^= 0x00000080u;
}
}
}
}
}
}
cw2 ^= 0x40060204u;
}
}
}
cw0 ^= 0x00020801u;
}
}
#undef _D3_SG
#ifndef R42_D3_EQ17_ATTR
#define R42_D3_EQ17_ATTR ALWAYS_INLINE
#endif
R42_D3_EQ17_ATTR void eq17_leaf_v13(void){
if(!g_p1_dfs_go){return;}
r42_v5c_ring64x64_tick(&g_p1_rlo_eq17,&g_p1_rhi_eq17,&g_p1_hc_eq17,P1_SUB_CAP_EQ17);
u32 cw15 = g_leaf_w15,cw16 = g_leaf_w16;
u32 EL12 = g_p1_o.cEL12 - cw16,ER12 = g_p1_o.cER12 - cw16;
u32 AL8 = g_p1_o.cAL8 - cw16,AR8 = g_p1_o.cAR8 - cw16;
u32 _f_l =(g_p1_b01 >> 4u)& 1u;
u32 _shi_l = g_p1_cur_shi;
g_p1_cur_sh = (_shi_l==0u)?0u:(((_shi_l==1u)?0x08010000u:0xf8010000u)^(_f_l?0x0ffe0000u:0u));
u32 _db_l =(_f_l ? g_pp_d15_diff : 0u)|(((g_p1_b01 >> 3u)& 1u)<< 25u)|(((g_p1_b01 >> 2u)& 1u)<< 23u)
|(((g_p1_b01 >> 1u)& 1u)<< 21u)|((g_p1_b01 & 1u)<< 19u);
u32 EL11_b = g_p1_o.EL11_cL -(g_p1_o.ne14L & EL12),ER11_b =(g_p1_o.EL11_cR - _db_l)-(g_p1_o.ne14R & ER12);
u32 T1_11_L =(0u - g_p1_o.bA7L)-(g_p1_o.a109xL & AL8),T1_11_R =(0u - g_p1_o.bA7R)-(g_p1_o.a109xR & AR8);
u32 EL11 = EL11_b - cw15,ER11 = ER11_b - cw15;
u32 AL7 = EL11 - T1_11_L,AR7 = ER11 - T1_11_R;
u32 T1_10_L = g_out_T1_10_Lb - MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R = g_out_T1_10_Rb - MAJ(g_p1_o.AR9,AR8,AR7);
u32 CE10_L = g_out_CE10_Lb - CH(g_p1_o.EL13,EL12,EL11),CE10_R = g_out_CE10_Rb - CH(g_p1_o.ER13,ER12,ER11);
u32 _rhs14_base =((g_p1_o.AR9 - g_p1_o.AL9)-(bool_S0_64(AR8)- bool_S0_64(AL8)))
-((g_out_T1_13_R - g_out_T1_13_L)-(bool_S1_64(ER12)- bool_S1_64(EL12)));
u32 _ce10_r_d = CE10_R - R42_DW14;
g_f14_ca1 = _ce10_r_d - T1_10_R;g_f14_ca2 = CE10_L - T1_10_L;
g_f14_ce1 = _ce10_r_d;g_f14_ce2 = CE10_L;
g_f14_mar_b = AR8 & AR7;g_f14_mar_x = AR8 ^ AR7;g_f14_mal_b = AL8 & AL7;g_f14_mal_x = AL8 ^ AL7;
g_f14_cer_b = ER12 & ER11;g_f14_cer_e = ~ER12;g_f14_cel_b = EL12 & EL11;g_f14_cel_e = ~EL12;
g_f14_AL8 = AL8;g_f14_AR8 = AR8;g_f14_EL12 = EL12;g_f14_ER12 = ER12;
g_f14_T1_11_L = T1_11_L;g_f14_T1_11_R = T1_11_R;
g_f14_EL11_b = EL11_b;g_f14_ER11_b = ER11_b;g_f14_cw15 = cw15;g_f14_cw16 = cw16;
g_p1_d13_id = 0u;g_f14_rhs14 = _rhs14_base - g_pp_d13[0];_d3_run_f13_flat(g_pp_w14_t[0]);_d3_run_f13_flat(g_pp_w14_t[1]);
g_p1_d13_id = 1u;g_f14_rhs14 = _rhs14_base - g_pp_d13[1];_d3_run_f13_flat(g_pp_w14_t[2]);
g_p1_d13_id = 2u;g_f14_rhs14 = _rhs14_base - g_pp_d13[2];_d3_run_f13_flat(g_pp_w14_t[3]);
g_p1_d13_id = 3u;g_f14_rhs14 = _rhs14_base - g_pp_d13[3];_d3_run_f13_flat(g_pp_w14_t[4]);_d3_run_f13_flat(g_pp_w14_t[5]);
}
#undef _D3_SL
#undef _D3_SE
#undef _D3_SP
#endif
ALWAYS_INLINE u32 bool_add_b21(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFu;u32 x0=(x>>21u)&1u,x1=(x>>22u)&1u,x2=(x>>23u)&1u,x3=(x>>24u)&1u,x4=(x>>25u)&1u,x5=(x>>26u)&1u,x6=(x>>27u)&1u,x7=(x>>28u)&1u,x8=(x>>29u)&1u,x9=(x>>30u)&1u,x10=(x>>31u)&1u;r|=(x0^c)<<21u;c&=x0;r|=(x1^c)<<22u;c&=x1;r|=(x2^c)<<23u;c&=x2;r|=(x3^c)<<24u;c&=x3;r|=(x4^c)<<25u;c&=x4;r|=(x5^c)<<26u;c&=x5;r|=(x6^c)<<27u;c&=x6;r|=(x7^c)<<28u;c&=x7;r|=(x8^c)<<29u;c&=x8;r|=(x9^c)<<30u;c&=x9;r|=(x10^c)<<31u;return r;}
ALWAYS_INLINE u32 bool_add_b25(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFFu;u32 x0=(x>>25u)&1u,x1=(x>>26u)&1u,x2=(x>>27u)&1u,x3=(x>>28u)&1u,x4=(x>>29u)&1u,x5=(x>>30u)&1u,x6=(x>>31u)&1u;r|=(x0^c)<<25u;c&=x0;r|=(x1^c)<<26u;c&=x1;r|=(x2^c)<<27u;c&=x2;r|=(x3^c)<<28u;c&=x3;r|=(x4^c)<<29u;c&=x4;r|=(x5^c)<<30u;c&=x5;r|=(x6^c)<<31u;return r;}
#define R42_P4_CNT_B16 1
#define R42_P4_B16_HOOK() do { if (g_p1_dfs_go) { r42_v5c_ring64x64_tick(&g_p1_rlo_b16,&g_p1_rhi_b16,&g_p1_hc_b16,P1_SUB_CAP_B16); } } while (0)
#ifndef R42_DW7Z_05FE_1F38115E_DFSL_FLAT_C_INC
#define R42_DW7Z_05FE_1F38115E_DFSL_FLAT_C_INC
#ifndef R42_P4_CNT_B16
#define R42_P4_CNT_B16 0
#endif
#ifdef R42_P4_STATS
#define _P4_SQ(x) do { (x)++; } while (0)
#else
#define _P4_SQ(x) do { } while (0)
#endif
#ifndef R42_W1_OPT_ADV_C_INC
#ifndef R42_W1_OPT_ADV_C_INC
#define R42_W1_OPT_ADV_C_INC
ALWAYS_INLINE u32 opt_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 dcR,u32 dcL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 mR1=majR^dmR,mL1=majL^dmL,cR1=chR^dcR,cL1=chL^dcL;
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 mR1=(majR^dmR)^(mxR^1u),mL1=(majL^dmL)^(mxL^1u),cR1=chR^(er13|(neR^1u)),cL1=chL^(el13|(neL^1u));
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
#endif
#endif
#ifndef R42_DW7Z_EX1_HELPERS
#define R42_DW7Z_EX1_HELPERS
ALWAYS_INLINE u32 opt_adv_ex1_gen(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_0(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
#endif
#define _P4_BASE(b, elr_w, rh_w, u15_e, u16_e) \
u32 _cEL=(g_p1_o.cEL12>>(b))&1u,_cER=(g_p1_o.cER12>>(b))&1u,_cAL=(g_p1_o.cAL8>>(b))&1u,_cAR=(g_p1_o.cAR8>>(b))&1u;\
u32 _e11L=(g_p1_o.EL11_cL>>(b))&1u,_e11R=((elr_w)>>(b))&1u,_neL=(g_p1_o.ne14L>>(b))&1u,_neR=(g_p1_o.ne14R>>(b))&1u;\
u32 _axL=(g_p1_o.a109xL>>(b))&1u,_axR=(g_p1_o.a109xR>>(b))&1u,_bA7L=(g_p1_o.bA7L>>(b))&1u,_bA7R=(g_p1_o.bA7R>>(b))&1u;\
u32 _ar9=(g_p1_o.AR9>>(b))&1u,_al9=(g_p1_o.AL9>>(b))&1u,_er13=(g_p1_o.ER13>>(b))&1u,_el13=(g_p1_o.EL13>>(b))&1u,_rh=((rh_w)>>(b))&1u;\
u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u);\
u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e);\
u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR;\
u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7;\
u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u);\
u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u);\
u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L);\
u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11);\
u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))
#define _P4_ADV00() opt_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _P4_ADV10() opt_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _P4_ADV01(dmR,dmL,dcR,dcL) opt_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),(dcR),(dcL),_rh)
#define _P4_ADV11(dmR,dmL) opt_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),_mxR,_mxL,_er13,_el13,_rh)
#define _P4_ADVEX(u15_e, u16_e) r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _P4_ADVEX_U15_0(u16_e) r42_v2_opt_adv_ex1_u15_0_gen16(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u16_e))
#define _P4_ADVEX_U15_1(u16_e) r42_v2_opt_adv_ex1_u15_1_gen16(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u16_e))
#define _P4_ADVEX_U0(u15_e) opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))
#define _P4_ADVEX_U1(u15_e) opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))
#define _P4_SET(w, b, v) (((w) & ~(1u << (b))) | (((u32)(v)) << (b)))
#define _P4_Q_OPEN(tag, b, elr_w, rh_w, w15_in, w16_in) \
{u32 _m##tag = 0u;u64 _pk##tag = 0ULL;\
u32 _w15z##tag =(w15_in)& ~(1u <<(b)),_w16z##tag =(w16_in)& ~(1u <<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_q,&g_p1_rhi_q,&g_p1_hc_q,P1_SUB_CAP_Q);u32 cs = _cs_in;(void)cs;_P4_SQ(g_p4_q);_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_db16=((_dmR^_dmL)^_dcR)^_dcL,_b10=_bok00^_db16,_b11=_b01^_db16;\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a00);_m##tag|=1u;_pk##tag|=(u64)_P4_ADV00();}\
if(_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a10);_m##tag|=2u;_pk##tag|=((u64)_P4_ADV10())<<14u;}\
if(_b10){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);_m##tag|=4u;_pk##tag|=((u64)_P4_ADV01(_dmR,_dmL,_dcR,_dcL))<<28u;}\
if(_b11){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a11);_m##tag|=8u;_pk##tag|=((u64)_P4_ADV11(_dmR,_dmL))<<42u;}}\
for(u32 _k##tag=0u;_k##tag<4u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(u32)((_pk##tag>>(_k##tag*14u))&0x3FFFu);\
u32 _v15##tag=_k##tag&1u,_v16##tag=(_k##tag>>1u)&1u;\
u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b)),_nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_Q_CLOSE() } } }
#define _P4_P16_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_w16z##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_p16,&g_p1_rhi_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_p16);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,0u);\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_b10=_bok00^(((_dmR^_dmL)^_dcR)^_dcL);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(_v15f##tag);}\
if(_b10){r42_v5c_ring64x64_tick(&g_p1_rlo_ahi,&g_p1_rhi_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);\
u32 _aeL1=_aeL^_neL,_aeR1=_aeR^_neR,_ebL1=_ebL^_neL,_ebR1=_ebR^_neR,_xaL1=_xaL^_axL,_xaR1=_xaR^_axR;\
u32 _el1=_el11^_neL,_er1=_er11^_neR,_tL1=_tL^_neL,_tR1=_tR^_neR,_x91=_x9^_dAL,_x111=_x11^_dAR;\
u32 _mR1=_majR^_dmR,_mL1=_majL^_dmL,_cR1=_chR^_dcR,_cL1=_chL^_dcL;\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL1,_aeR1,_ebL1,_ebR1,_xaL1,_xaR1,_el1,_er1,_k6,_k7,_k8L,_k8R,_tL1,_tR1,_x91,_x111,_mR1,_mL1,_cR1,_cL1,_rh,_v15f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v16##tag=_k##tag;u32 _nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_P16_CLOSE() } } }
#define _P4_P15_OPEN(tag, b, elr_w, rh_w, v16_e, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v16f##tag=(v16_e),_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,_v16f##tag);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_m##tag|=1u;_pk##tag|=_P4_ADVEX(0u,_v16f##tag);}\
if((_almv##tag&2u)&&_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u,_v16f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_P15_CLOSE() } } }
#define _P4_P15_U0_OPEN(tag, b, elr_w, rh_w, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v5c_ring64x64_tick(&g_p1_rlo_p15,&g_p1_rhi_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(0u);}\
if((_almv##tag&2u)&&_b01){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_EX1_OPEN(tag, b, elr_w, rh_w, v15_e, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e),_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,_v16f##tag);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX(_v15f##tag,_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U15_OPEN(tag, b, elr_w, rh_w, u15c, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),(u15c)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),(u15c),_v16f##tag);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_aexg,&g_p1_rhi_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U15_##u15c(_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U1_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=(w16_in)|(1u<<(b));\
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,1u);\
if(_bok00){r42_v5c_ring64x64_tick(&g_p1_rlo_alo,&g_p1_rhi_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U1(_v15f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_CLOSE() } }
static u32 g_p1_ht21=0u;
static void r42_v6_dfs_hi_merged(
    u32 _cs_in, u32 _nw1515, u32 _nw1615, u32 _fam, u32 _u3, u32 _u1, u32 _b13f,
    u32 _elf, u32 _rhf_s, u32 _shi, u32 _is_merged) {
g_p1_cur_shi = _shi;
#if R42_P4_CNT_B16
R42_P4_B16_HOOK();
#endif
_P4_SQ(g_p4_b16);
#if R42_V6_B1617_XOR1
_P4_P15_OPEN(16,16u,_elf,_rhf_s,(((_nw1615 >> 12u)& 1u)^ _fam),3u,_nw1515,_nw1615)
_P4_EX1_U1_OPEN(17,17u,_elf,_rhf_s,(((_nw1516 >> 16u)& 1u)^ 1u),_nw1516,_nw1616)
#else
_P4_EX1_OPEN(16,16u,_elf,_rhf_s,_fam,(((_nw1615 >> 12u)& 1u)^ _fam),_nw1515,_nw1615)
_P4_EX1_U1_OPEN(17,17u,_elf,_rhf_s,(_fam ^ 1u),_nw1516,_nw1616)
#endif
_P4_P16_OPEN(18,18u,_elf,_rhf_s,(_u3 ^ 1u),_nw1517,_nw1617)
u32 _el3_ = _elf,_rh3_ = _rhf_s;if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b19,&g_p1_rhi_b19,&g_p1_hc_b19,P1_SUB_CAP_B19);_el3_ = _elf -(_u3 ?(1u << 19u): 0u);_rh3_ = _rhf_s -(_u3 ?(1u << 19u): 0u);}
_P4_EX1_U15_OPEN(19,19u,_el3_,_rh3_,1,((_nw1618 >> 10u)& 1u),_nw1518,_nw1618)
_P4_Q_OPEN(20,20u,_el3_,_rh3_,_nw1519,_nw1619)
u32 _u2 = _v1520 ^ 1u;
u32 _ui2 = _u3 |(_u2 << 1u);
u32 _el32_ = _el3_,_rh32_ = _rh3_;if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b20,&g_p1_rhi_b20,&g_p1_hc_b20,P1_SUB_CAP_B20);_el32_ = _el3_ -(_u2 ?(1u << 21u): 0u);_rh32_ = _rh3_ -(_u2 ?(1u << 21u): 0u);}
g_p1_ht21 = 1u;
_P4_P15_OPEN(21,21u,_el32_,_rh32_,((_nw1620 & 1u)^ 1u ^ _fam),3u,_nw1520,_nw1620)
u32 _u0 =(((_nw1521 >> 12u)& 1u)^ _v1521 ^ _u1 ^ _fam ^ 1u);
_P4_P16_OPEN(22,22u,_el32_,_rh32_,(_u1 ^ 1u),_nw1521,_nw1621)
u32 _ui3 = _ui2 |(_u1 << 2u);
u32 _el321_ = _el32_,_rh321_ = _rh32_;if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b23,&g_p1_rhi_b23,&g_p1_hc_b23,P1_SUB_CAP_B23);_el321_ = _el32_ -(_u1 ?(1u << 23u): 0u);_rh321_ = _rh32_ -(_u1 ?(1u << 23u): 0u);}
#if R42_V6_KILL_B13F1
_P4_EX1_U15_OPEN(23,23u,_el321_,_rh321_,1,(((_nw1622 >> 6u)& 1u)^ _u2),_nw1522,_nw1622)
#else
_P4_EX1_OPEN(23,23u,_el321_,_rh321_,(((_nw1522 >> 12u)& 1u)^ 1u ^ _fam),(((_nw1622 >> 6u)& 1u)^ _u2),_nw1522,_nw1622)
#endif
_P4_P16_OPEN(24,24u,_el321_,_rh321_,(_u0 ^ 1u),_nw1523,_nw1623)
u32 _ui = _ui3 |(_u0 << 3u);
u32 _elfu = _el321_,_rhfu = _rh321_;if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b24,&g_p1_rhi_b24,&g_p1_hc_b24,P1_SUB_CAP_B24);_elfu = _el321_ -(_u0 ?(1u << 25u): 0u);_rhfu = _rh321_ -(_u0 ?(1u << 25u): 0u);}
_P4_EX1_U1_OPEN(25,25u,_elfu,_rhfu,(((_nw1524 >> 10u)& 1u)^ 1u ^ _fam),_nw1524,_nw1624)
_P4_EX1_U15_OPEN(26,26u,_elfu,_rhfu,0,((((_nw1625 >> 16u)^(_nw1625 >> 23u)^(_nw1625 >> 24u))& 1u)^ 1u),_nw1525,_nw1625)
u32 _gb27_v =((((_nw1526 >> 17u)^(_nw1526 >> 10u))& 1u)^ _u0 ^ _u3 ^ _fam);
#if R42_V6_KILL_B13F1
(void)_b13f;
_P4_EX1_OPEN(27,27u,_elfu,_rhfu,_gb27_v,0u,_nw1526,_nw1626)
#else
u32 _alm27 = _b13f ? 3u :(1u << _gb27_v);
_P4_P15_U0_OPEN(27,27u,_elfu,_rhfu,_alm27,_nw1526,_nw1626)
#endif
for(u32 _fk=0u;_fk<(_is_merged?2u:1u)&&g_p1_dfs_go;_fk++){
u32 _rhf_b=_fk?(_rhfu+0x10000000u):_rhfu;
u32 _shi_b=_fk?2u:_shi;
g_p1_cur_shi=_shi_b;
_P4_P15_OPEN(28,28u,_elfu,_rhf_b,(((_nw1627 >> 13u)& 1u)^ _fam),3u,_nw1527,_nw1627)
_P4_EX1_OPEN(29,29u,_elfu,_rhf_b,((_nw1528 >> 10u)& 1u),(((_nw1628 >> 8u)& 1u)^ _u1 ^ 1u),_nw1528,_nw1628)
_P4_P16_OPEN(30,30u,_elfu,_rhf_b,(_fam ^ 1u),_nw1529,_nw1629)
{u32 _v15f31=(((_nw1530 >> 27u)^(_nw1530 >> 10u))& 1u),_v16f31=(((_nw1630 >> 10u)& 1u)^ _u0);
u32 _nw1531=_P4_SET(_nw1530,31u,_v15f31),_nw1631=_P4_SET(_nw1630,31u,_v16f31);
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_ex1,&g_p1_rhi_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);
u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE(31u,_elfu,_rhf_b,_v15f31,_v16f31);
if(_bok00){_P4_SQ(g_p4_eq17);g_p1_b01=(_fam<<4u)|_ui;g_leaf_w15=_nw1531;g_leaf_w16=_nw1631;eq17_leaf_v13();}}}
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
_P4_P15_CLOSE()
}
#if R42_V6_KILL_B13F1
_P4_EX1_CLOSE()
#else
_P4_P15_CLOSE()
#endif
_P4_EX1_CLOSE()
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_P15_CLOSE()
_P4_Q_CLOSE()
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
#if R42_V6_B1617_XOR1
_P4_P15_CLOSE()
#else
_P4_EX1_CLOSE()
#endif
(void)_cs_in;
}
LOCAL_NOINLINE void dfs_dw7z_05fe_1f38115e_flat(u32 cs0){
u32 _cs_in = cs0;
u32 _el0 = g_p1_o.EL11_cR,_rh0 = g_p1_o.rhs15;
u16 _dc0=0u,_dc1=0u,_dc2=0u,_dc3=0u,_dc4=0u,_dc5=0u,_dc6=0u,_dc7=0u;u16 _dc8=0u,_dc9=0u,_dc10=0u,_dc11=0u,_dc12=0u,_dc13=0u,_dc14=0u,_dc15=0u;u32 _dc_vm=0u;
_P4_Q_OPEN(0,0u,_el0,_rh0,0u,0u)
_P4_Q_OPEN(1,1u,_el0,_rh0,_nw150,_nw160)
_P4_Q_OPEN(2,2u,_el0,_rh0,_nw151,_nw161)
_P4_Q_OPEN(3,3u,_el0,_rh0,_nw152,_nw162)
_P4_Q_OPEN(4,4u,_el0,_rh0,_nw153,_nw163)
u32 _fam = _v154;
u32 _u3 =((_nw164 & 1u)^ _v164 ^ _fam);
u32 _elf = _el0,_rhf = _rh0;if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b4,&g_p1_rhi_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);u32 _dlf = _fam ? (g_pp_d15_diff >> 8u) : 0u;_elf = (_el0 & 0xFFu) | (((_el0 >> 8u) - _dlf) << 8u);_rhf = (_rh0 & 0xFFu) | (((_rh0 >> 8u) - _dlf) << 8u);}
_P4_Q_OPEN(5,5u,_elf,_rhf,_nw154,_nw164)
u32 _u1 = _v155 ^ 1u;
_P4_Q_OPEN(6,6u,_elf,_rhf,_nw155,_nw165)
_P4_P16_OPEN(7,7u,_elf,_rhf,_fam,_nw156,_nw166)
_P4_P16_OPEN(8,8u,_elf,_rhf,_fam ^ 1u,_nw157,_nw167)
_P4_P16_OPEN(9,9u,_elf,_rhf,_fam,_nw158,_nw168)
{u16 _dk=(u16)(_cs_in|(_fam<<14u)|(_u3<<15u));u32 _dh=0u;g_p1_ht21=0u;
if(g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b10c,&g_p1_rhi_b10c,&g_p1_hc_b10c,P1_SUB_CAP_B10C);
_dh=(((_dc_vm>>0u)&1u)&(u32)(_dc0==_dk))|(((_dc_vm>>1u)&1u)&(u32)(_dc1==_dk))
|(((_dc_vm>>2u)&1u)&(u32)(_dc2==_dk))|(((_dc_vm>>3u)&1u)&(u32)(_dc3==_dk))
|(((_dc_vm>>4u)&1u)&(u32)(_dc4==_dk))|(((_dc_vm>>5u)&1u)&(u32)(_dc5==_dk))
|(((_dc_vm>>6u)&1u)&(u32)(_dc6==_dk))|(((_dc_vm>>7u)&1u)&(u32)(_dc7==_dk))
|(((_dc_vm>>8u)&1u)&(u32)(_dc8==_dk))|(((_dc_vm>>9u)&1u)&(u32)(_dc9==_dk))
|(((_dc_vm>>10u)&1u)&(u32)(_dc10==_dk))|(((_dc_vm>>11u)&1u)&(u32)(_dc11==_dk))
|(((_dc_vm>>12u)&1u)&(u32)(_dc12==_dk))|(((_dc_vm>>13u)&1u)&(u32)(_dc13==_dk))
|(((_dc_vm>>14u)&1u)&(u32)(_dc14==_dk))|(((_dc_vm>>15u)&1u)&(u32)(_dc15==_dk));}
if(!_dh&&g_p1_dfs_go){
_P4_Q_OPEN(10,10u,_elf,_rhf,_nw159,_nw169)
_P4_P16_OPEN(11,11u,_elf,_rhf,_fam,_nw1510,_nw1610)
#if R42_V6_KILL_B13F1
_P4_P16_OPEN(12,12u,_elf,_rhf,_fam,_nw1511,_nw1611)
_P4_P16_OPEN(13,13u,_elf,_rhf,_fam,_nw1512,_nw1612)
u32 _b13f = 0u;
#else
_P4_Q_OPEN(12,12u,_elf,_rhf,_nw1511,_nw1611)
_P4_P16_OPEN(13,13u,_elf,_rhf,_v1512,_nw1512,_nw1612)
u32 _b13f = _v1512 ^ _fam;
#endif
_P4_EX1_OPEN(14,14u,_elf,_rhf,_fam,(((_nw1613 >> 10u)& 1u)^ _fam ^ 1u),_nw1513,_nw1613)
_P4_P16_OPEN(15,15u,_elf,_rhf,_fam ^ 1u,_nw1514,_nw1614)
u32 _hi1 = ((_rhf >> 16u) + (_fam ? 1u : 0xFFFFu) - 0x0800u) & 0xFFFFu;
u32 _rhf_1 = (_rhf & 0xFFFFu) | (_hi1 << 16u);
r42_v6_dfs_hi_merged(_cs_in,_nw1515,_nw1615,_fam,_u3,_u1,_b13f,_elf,_rhf,0u,0u);
if(g_p1_dfs_go) r42_v6_dfs_hi_merged(_cs_in,_nw1515,_nw1615,_fam,_u3,_u1,_b13f,_elf,_rhf_1,1u,1u);
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
#if R42_V6_KILL_B13F1
_P4_P16_CLOSE()
#else
_P4_Q_CLOSE()
#endif
_P4_P16_CLOSE()
_P4_Q_CLOSE()
}
if(!_dh&&!g_p1_ht21&&g_p1_dfs_go){r42_v5c_ring64x64_tick(&g_p1_rlo_b10i,&g_p1_rhi_b10i,&g_p1_hc_b10i,P1_SUB_CAP_B10I);
_dc15=_dc14;_dc14=_dc13;_dc13=_dc12;_dc12=_dc11;_dc11=_dc10;_dc10=_dc9;_dc9=_dc8;_dc8=_dc7;_dc7=_dc6;_dc6=_dc5;_dc5=_dc4;_dc4=_dc3;_dc3=_dc2;_dc2=_dc1;_dc1=_dc0;_dc0=_dk;_dc_vm=((_dc_vm<<1u)|1u)&0xFFFFu;}}
_P4_P16_CLOSE()
_P4_P16_CLOSE()
_P4_P16_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
_P4_Q_CLOSE()
}
#undef _P4_EX1_CLOSE
#undef _P4_EX1_U1_OPEN
#undef _P4_EX1_OPEN
#undef _P4_P15_U0_OPEN
#undef _P4_P15_CLOSE
#undef _P4_P15_OPEN
#undef _P4_P16_CLOSE
#undef _P4_P16_OPEN
#undef _P4_Q_CLOSE
#undef _P4_Q_OPEN
#undef _P4_SET
#undef _P4_ADVEX_U1
#undef _P4_ADVEX_U0
#undef _P4_ADVEX
#undef _P4_ADV11
#undef _P4_ADV01
#undef _P4_ADV10
#undef _P4_ADV00
#undef _P4_BASE
#undef _P4_SQ
#endif
ALWAYS_INLINE void bool_eval_outer_r42(void){u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 A17=g_in_A17|RING_APM|CG25_C0V;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^g_pp_de15_xor);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _rh0=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);g_p1_o.rhs15=_rh0;}LOCAL_NOINLINE void phase1_eval_outer(void){g_p1_b01=0u;bool_eval_outer_r42();dfs_dw7z_05fe_1f38115e_flat(P1_CS_INIT_V3);}
#define P1_SUB_STOP() (!g_p1_dfs_go || g_p1_hc_b16 >= P1_SUB_CAP_B16 || g_p1_hc_eq17 >= P1_SUB_CAP_EQ17 || g_p1_n_f14 >= P1_CAP_F14 || g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_dfs_go=1u;g_p1_rlo_b16=1ULL;g_p1_rhi_b16=1ULL;g_p1_hc_b16=0u;g_p1_rlo_q=g_p1_rlo_p15=g_p1_rlo_p16=g_p1_rlo_ex1=g_p1_rlo_ahi=g_p1_rlo_aexg=g_p1_rlo_alo=g_p1_rlo_b4=g_p1_rlo_b19=g_p1_rlo_b20=g_p1_rlo_b23=g_p1_rlo_b24=g_p1_rlo_b10c=g_p1_rlo_b10i=g_p1_rlo_eq17=g_p1_rlo_d3s=1ULL;g_p1_rhi_q=g_p1_rhi_p15=g_p1_rhi_p16=g_p1_rhi_ex1=g_p1_rhi_ahi=g_p1_rhi_aexg=g_p1_rhi_alo=g_p1_rhi_b4=g_p1_rhi_b19=g_p1_rhi_b20=g_p1_rhi_b23=g_p1_rhi_b24=g_p1_rhi_b10c=g_p1_rhi_b10i=g_p1_rhi_eq17=g_p1_rhi_d3s=1ULL;g_p1_hc_q=g_p1_hc_p15=g_p1_hc_p16=g_p1_hc_ex1=g_p1_hc_ahi=g_p1_hc_aexg=g_p1_hc_alo=g_p1_hc_b4=g_p1_hc_b19=g_p1_hc_b20=g_p1_hc_b23=g_p1_hc_b24=g_p1_hc_b10c=g_p1_hc_b10i=g_p1_hc_eq17=g_p1_hc_d3s=0u;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();for(u32 _oi=0u;_oi<10u;_oi++){if(P1_SUB_STOP())break;switch(_oi){case 0u:bool_unpack_r42_outer_0();break;case 1u:bool_unpack_r42_outer_1();break;case 2u:bool_unpack_r42_outer_2();break;case 3u:bool_unpack_r42_outer_3();break;case 4u:bool_unpack_r42_outer_4();break;case 5u:bool_unpack_r42_outer_5();break;case 6u:bool_unpack_r42_outer_6();break;case 7u:bool_unpack_r42_outer_7();break;case 8u:bool_unpack_r42_outer_8();break;default:bool_unpack_r42_outer_9();break;}phase1_eval_outer();}}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_v6_nsib=0u;g_v6_has_d7_0=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if(phase1_run_window())break;
lo++;
if(lo==0ULL)hi++;
}return(g_ncores>0u)?1u:0u;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y);
ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
ALWAYS_INLINE u32 bool_ctz64(u64 x){
u64 lb=x&(0ULL-x);u32 r=0u;
if((lb&0xFFFFFFFF00000000ULL)!=0ULL)r|=32u;
if((lb&0xFFFF0000FFFF0000ULL)!=0ULL)r|=16u;
if((lb&0xFF00FF00FF00FF00ULL)!=0ULL)r|=8u;
if((lb&0xF0F0F0F0F0F0F0F0ULL)!=0ULL)r|=4u;
if((lb&0xCCCCCCCCCCCCCCCCULL)!=0ULL)r|=2u;
if((lb&0xAAAAAAAAAAAAAAAAULL)!=0ULL)r|=1u;
return r;}
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core){
if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
g_macro_n_w16++;
u32 s6_0=g_c_S6_0,s6_1=g_c_S6_1,s6_2=g_c_S6_2,s6_3=g_c_S6_3;
u32 s6_4=g_c_S6_4,s6_5=g_c_S6_5,s6_6=g_c_S6_6,s6_7=g_c_S6_7;
u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
blk16_t mr;for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];
u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
u32 w6p=g_c_WL_6+d_w6,w7p=g_c_WL_7+d_w7;
u32 _bi_c=g_c_B01,_fm_c=(_bi_c>>4u)&1u;
u32 d15_c=(_fm_c?g_pp_d15_b1:g_pp_d15_b0)+(((_bi_c>>3u)&1u)<<25u)+(((_bi_c>>2u)&1u)<<23u)+(((_bi_c>>1u)&1u)<<21u)+((_bi_c&1u)<<19u);
u32 d7_c=g_c_D7,sh_c=g_c_SH,d6_c=g_c_D6;
if((d7_c==4u&&(w7p&4u)!=0u)||(d7_c==0xFFFFFFFCu&&(w7p&4u)!=4u))return 0u;
if(ds0_add(w7p,d7_c)!=sh_c)return 0u;
if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+d7_c;
ml.w[8]=g_c_WL_8;mr.w[8]=g_c_WR_8;ml.w[9]=g_c_WL_9;mr.w[9]=g_c_WR_9;
ml.w[10]=g_c_WL_10;mr.w[10]=g_c_WR_10;
u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11]+dw11_k;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_c_D12;
u32 d13_id=g_c_D13_ID,d13_v=g_pp_d13[d13_id];
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+d13_v;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+R42_DW14;
ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15]+d15_c;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^g_c_W17_REF;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-g_c_W17_REF;
u32 a17_v=g_c_L17_0+dw17_a,e17_v=g_c_L17_4+dw17_a;
u32 t1_18v=g_c_L17_7+S1(e17_v)+CH(e17_v,g_c_L17_5,g_c_L17_6)+SHA256_K_18;
u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1,g_c_L17_2);
u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3+t1_18v;
if(g_c_CI>=4u){u32 e17R_v=e17_v^CORE_M_E20,ar16_v=g_c_L17_1^CORE_M_A19,ar15_v=g_c_L17_2^B31_DK,er16_v=g_c_L17_5^CORE_M_E19,er15_v=g_c_L17_6^g_pp_de15_xor;
u32 t1_18R=(g_c_L17_7-CORE_DE18)+S1(e17R_v)+CH(e17R_v,er16_v,er15_v)+SHA256_K_18+B31_DK;
u32 t2_18R=S0(a17_v)+MAJ(a17_v,ar16_v,ar15_v);
u32 caR_v=t1_18R+t2_18R,ceR_v=(g_c_L17_3^B31_DK)+t1_18R;
if(caR_v!=ca_v||ceR_v!=ce_v)return 0u;}
u32 w18=s1(w16_core)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-d13_v))return 0u;
if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
g_macro_n_g1++;
state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);
u32 diff=0u,neq_m=0u;
for(u32 i=0u;i<8u;i++)diff|=hl.w[i]^hr.w[i];
for(u32 i=6u;i<16u;i++)neq_m|=ml.w[i]^mr.w[i];
if(diff!=0u||neq_m==0u)return 0u;
for(u32 i=0u;i<16u;i++){store_u32_be(&g_r42_out_m0[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m1[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m0[64u+4u*i],ml.w[i]);store_u32_be(&g_r42_out_m1[64u+4u*i],mr.w[i]);}
g_r42_found=1u;return 1u;}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1){
u32 a9=g_c_S6_0,a8=g_c_S6_1,a7=g_c_S6_2,a6=g_c_S6_3;
u32 a5=g_c_S6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
u32 w16=s1(g_c_WL_14)+g_c_WL_9+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16;
if(w16!=w16_core)return 0u;
return confirm_full_r42(b0,cv1,ml,w16_core);}
LOCAL_NOINLINE void r42_v6_load_sib(u32 idx){
const r42_v6_sib_t *sb=&g_v6_sib[idx];
g_c_C7B=sb->C7B;g_c_C6B=sb->C6B;g_c_CGIV=sb->CGIV;g_c_M54X=sb->M54X;g_c_CH54B=sb->CH54B;g_c_CH54X=sb->CH54X;
g_c_S6_0=sb->S6_0;g_c_S6_1=sb->S6_1;g_c_S6_2=sb->S6_2;g_c_S6_3=sb->S6_3;g_c_S6_4=sb->S6_4;g_c_S6_5=sb->S6_5;g_c_S6_6=sb->S6_6;g_c_S6_7=sb->S6_7;
g_c_WL_6=sb->WL_6;g_c_WL_7=sb->WL_7;g_c_WL_8=sb->WL_8;g_c_WL_9=sb->WL_9;g_c_WL_10=sb->WL_10;g_c_WL_11=sb->WL_11;g_c_WL_12=sb->WL_12;g_c_WL_13=sb->WL_13;g_c_WL_14=sb->WL_14;g_c_WL_15=sb->WL_15;g_c_W16=sb->W16;
g_c_WR_8=sb->WR_8;g_c_WR_9=sb->WR_9;g_c_WR_10=sb->WR_10;
g_c_L17_0=sb->L17_0;g_c_L17_1=sb->L17_1;g_c_L17_2=sb->L17_2;g_c_L17_3=sb->L17_3;g_c_L17_4=sb->L17_4;g_c_L17_5=sb->L17_5;g_c_L17_6=sb->L17_6;g_c_L17_7=sb->L17_7;
g_c_B01=sb->B01;g_c_D13_ID=sb->D13_ID;g_c_D7=sb->D7;g_c_D6=sb->D6;g_c_SH=sb->SH;g_c_D12=sb->D12;g_c_W17_REF=sb->W17_REF;g_c_CI=sb->CI;}
ALWAYS_INLINE u32 r42_p2_m1_eval_q_h(
    blk16_t b0,const r42_v2_r41_in_t *in,
    u32 s1w,u32 s0w,u32 S1e,u32 S0a,u32 ch,
    u32 si_,u32 cgiv,u32 m54x,u32 ch54b,u32 ch54x,u32 c6b,u32 d6,u32 c7b,u32 d7,u32 sh){
    u32 a3=0u;
    u32 w6p=r42_v2_r41_w6p_full_opt_h(
        in->a,in->b,in->h,in->xp,in->w34,in->w25,s1w,s0w,S1e,S0a,ch,
        cgiv,m54x,~ch54b,ch54x,c6b,&a3);
    if(ds0_add(w6p,d6)!=R42_NEG_DW14)return 0u;
    if(g_macro_n_f67>=R42_CAP_F67_MACRO)return 0u;
    g_macro_n_f67++;
    u32 w7p=c7b-a3;
    if(ds0_add(w7p,d7)!=sh)return 0u;
    if(g_v6_nsib>1u&&si_!=g_v6_cur_sib){r42_v6_load_sib(si_);g_v6_cur_sib=si_;}
    b0.w[15]=in->w15;
    state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
    state8_t cv1=compress42_reg(iv,b0);
    return confirm_candidate_r42(b0,cv1);}
LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1,_cy2=_cy1&(u32)(_c2==0u),_c3=g_p2_b0_c3+_cy2;
g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;g_p2_b0_c3=_c3;
u32 hc[R42_V6_CUT3_M],hm[R42_V6_CUT3_M],hb[R42_V6_CUT3_M],hx[R42_V6_CUT3_M],h6[R42_V6_CUT3_M],hd6[R42_V6_CUT3_M],h7[R42_V6_CUT3_M],hd7[R42_V6_CUT3_M],hsh[R42_V6_CUT3_M];
for(u32 si_=0u;si_<R42_V6_CUT3_M;si_++){
u32 idx=(si_<g_v6_nsib)?si_:0u;
const r42_v6_sib_t *sb=&g_v6_sib[idx];
hc[si_]=sb->CGIV;hm[si_]=sb->M54X;hb[si_]=sb->CH54B;hx[si_]=sb->CH54X;h6[si_]=sb->C6B;hd6[si_]=sb->D6;h7[si_]=sb->C7B;hd7[si_]=sb->D7;hsh[si_]=sb->SH;}
blk16_t b0;
r42_v2_init_b0_z14z15(_c0,_c1,_c2,_c3,b0.w);
r42_v2_bh_t bh;
r42_v2_hoist_batch(b0.w,&bh);
u32 w15_lo=0u;
do{
r42_v2_lin12_t lin0=bh.lin_batch;
r42_v2_lin_xor_word(w15_lo,&lin0);
r42_v2_sh_t sh;
r42_v2_hoist_sh(&bh,w15_lo,&lin0,&sh);
r42_v2_r41_in_t st8[8] __attribute__((aligned(32)));
r42_v2_eval_8lanes_t3_opt(&bh,&sh,st8);
for(u32 q=0u;q<8u;q++){
const r42_v2_r41_in_t *in=&st8[q];
u32 s1w=csp_s1(in->w39),s0w=csp_s0(in->w26),S1e=csp_S1(in->e),S0a=csp_S0(in->a),ch=csp_ch(in->e,in->f,in->g);
if(g_v6_nsib>0u&&r42_p2_m1_eval_q_h(b0,in,s1w,s0w,S1e,S0a,ch,0u,hc[0],hm[0],hb[0],hx[0],h6[0],hd6[0],h7[0],hd7[0],hsh[0]))return 1u;
#if R42_V6_CUT3_M >= 2u
if(g_v6_nsib>1u&&r42_p2_m1_eval_q_h(b0,in,s1w,s0w,S1e,S0a,ch,1u,hc[1],hm[1],hb[1],hx[1],h6[1],hd6[1],h7[1],hd7[1],hsh[1]))return 1u;
#endif
#if R42_V6_CUT3_M >= 4u
if(g_v6_nsib>2u&&r42_p2_m1_eval_q_h(b0,in,s1w,s0w,S1e,S0a,ch,2u,hc[2],hm[2],hb[2],hx[2],h6[2],hd6[2],h7[2],hd7[2],hsh[2]))return 1u;
if(g_v6_nsib>3u&&r42_p2_m1_eval_q_h(b0,in,s1w,s0w,S1e,S0a,ch,3u,hc[3],hm[3],hb[3],hx[3],h6[3],hd6[3],h7[3],hd7[3],hsh[3]))return 1u;
#endif
}
w15_lo++;
}while(w15_lo<(1u<<29u));
return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
if(g_v6_nsib>0u){r42_v6_load_sib(0u);g_v6_cur_sib=0u;}
turboshake128_block_1344();
g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;g_p2_b0_c3=(u32)(g_ts_1>>32u);
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;
for(u32 kw=0u;kw<R42_K_MACRO&&g_macro_n_f67<R42_CAP_F67_MACRO;kw++){if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}
return 0u;}
u32 r42_dw7z_32br_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_05fe_constants();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores = 0u;g_r42_found = 0u;g_v6_nsib = 0u;g_v6_has_d7_0 = 0u;g_v6_cur_sib = 0u;g_p1_dw12 = R42_DW12;g_p1_w17_ref = R42_W17_L;g_p1_ci = 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}

_Static_assert(R42_V2_USE_CSA == 0 && R42_V2_CIN1_IN_S0 == 1, "locked v2 flags");
_Static_assert(R42_MAX_CORES == 1u && R42_NSH == 3u && R42_TSH_LEN == 96u && R42_V6_CUT3_M <= 4u, "locked v6-5b M=1 K=5");
```
