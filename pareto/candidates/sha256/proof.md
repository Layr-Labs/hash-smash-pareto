# SHA-256 `R=42` (`0x05fe0000`, `M=1`, `K=17`, `nsh=9`, Honest Route-B `v2`, `adv=0`) Proof & Gate Ledger

- **Exact claim (`collision-gates-v3`, `memory_log2_bytes=20`, `nonuniform_advice_log2_bytes=0`, `success_probability=0.39`):** `B_TOT = 108382014300333364054336829975702036763450944` | `D_42 = 64853` | `N_42 = 72913` | **`time_log2 = 130.296075847869`** | `preprocessing_log2 = log2((one_time_preprocess + Phase-1 core-gen) / D_42) = 129.567063462625` (where `one_time_preprocess` `P0`-only = `2211184569664196549` gates = `44.954639468848` bits, plus `P1_G_WIN * P1_per_window` Phase-1 core-gen) | `online_log2 = 128.962135122896`.
- **Standalone C99 (`r42_honest_05fe_v2.c`):** `189775` B, `2270` lines, SHA-256 `6a3d288e57fe2b50ce781fc8edb7116c4c4e3d81c738b5973e9c661bfab9057a`, freestanding `-Os`: `dec=717879` (`tot_ram=728887` B, spare `319689` B), `-O2`: `dec=753731` (`tot_ram=766283` B, spare `282293` B), `nm -u` empty, `clang -std=c11 -pedantic-errors -Wall -Wextra -Wno-unused-function -Werror` pass, `ASan+UBSan` pass.
- **Key honesty & accounting guarantees:** Full `count_f7_v16` probability (`2^-32` per target) and exact `g_p1_win_done=1` Jensen loss across all `32 x 9` `T_{7,sh}` slots (`17` exact `(d7, sh)` pairs per `b01`, `sum_ph = 2.476167965922e-09 = 2^-28.589244`), exact per-shift `d6_b = -d15_b - sh_b` branching at `r11`, exact `C` `#define` host loop limits (`P1_D_MAX_HOST=65536`, `P1_DFS_ITERS_HOST=4194304`, `P1_S3_TOT_ITERS=33554432`), **full deterministic `DR = K_MACRO * 2^32` charge on all 6 `r42_v2_r41_w6p_step` stages** (`68 g/bit` unfolded, taking zero credit from `r42_v2_p2_lfsr7_cap`'s non-latched `h == cap` return), full 128-bit `(c0,c1,c2,c3)` `b0` counter (30.50 bits headroom, zero wrap), `M=1` (zero bucket table, zero core bank, zero `OVF_MULT`), and asymmetric split `p_1 = 0.57` (exact `0.570574`), `p_2_min7 = 0.685866` (`p_1 * p_2_min7 = 0.390944 > 0.39`).

## 1. Comparison vs Prior `119.5-120.2` `CORE_b31` Claims, `v1 -> v2` Improvements & `h == cap` Conservative Audit

- **Why prior `119.5-120.2` `R=42` claims are understated:** Prior `R=42` `CORE_b31` packages enforced `count_f7_v16` (`dW[7] == 0` or a 2-target `dW[7]` check in Phase 1) without charging the **`~2^-31` to `2^-32`** probability factor for `dW[7]` matching `count_f7_v16`, and without charging the **`-0.68` to `-1.32` bit** `g_p1_win_done = 1` Jensen loss on heavy `F_8` fibers (where `E[n | n >= 1] = 2.46` for `d7 = 0` alone). Pricing those two omitted factors honestly shifts single-target `d7 = 0` from `~116.5-120.2` above `133.4-134.1 g` (and multi-core `M=127` to `~142 g`).
- **What `v2` improves over `v1` (`130.584654467113 -> 130.296075847869`, `-0.2886` b):** (1) Tightened `P1_CAP_*` window caps (`EQ12=2^50, R11=2^40, R10=2^26, S3=256, R8=2048, F7=16384, RCH_HI=1`, saving `~140,490 g/o` even after upgrading `DC-6` to exact `C` `#define` host limits `65536/4194304/33554432`). (2) `P1_SUB_BLKS=2^21` (`20,971,520` outers/sub) with maximal-period `LFSR-5` (`x^5+x^2+1`, period `31`, exact `inc_W` `29-30 g/tick`), `u32` `g_p1_hc_*`/`q_hi`/`eq17`, tightened `b10i(23.2)/eq17(1.65)/d3s(50.0)` (`z >= 56 sigma`), and tight `b4` subtraction (`g_pp_d15_diff=0x7d00`, skipping low 8 zero bits). (3) Inlined `r42_p2_m1_eval_q` (eliminates `st8` `dc/wb` `-1,920 g/dr` and `uframe` `-99 g/dr`), 5x `r42_v2_add_top3` (`-725 g/dr`), 0-gate wire OR `sh->w15_0 | q_hi_shifted` (`-154 g/dr`), `w6p`-first check moving `r41_slice_xp+w7p+ds0_add` behind `CAP_F67=120M`, and `pp_pick_w6_6b()` 6-stage bit-sliced `w6p` early-exit (`max_nc=12, max_dim=13, any_trunc=0`, `496/544` entries `ret=1.0`, `ph`-weighted mean `ret=0.998437`, `min_ret=0.888889`). (4) Rebalanced `p_1=0.55 -> 0.57`.
- **Conservative deterministic `r42_v2_p2_lfsr7_cap` disclosure:** In `r42_honest_05fe_v2.c`, `r42_v2_p2_lfsr7_cap()` checks `if (h == cap) return 1u;` without latching a macro-stop flag. Rather than claim credit from a non-latched equality check, `DC-8` in `gate-ledger.json` charges the **full deterministic `DR = K_MACRO * 2^32` loop ceiling on all 6 stages of `r42_v2_r41_w6p_step`** (`3363 g/dr` unfolded `68 g/bit` + `u64` worst-case `37 g` LFSR-7 tick + `18 g` dynamic band-select mux worst-case). `experiments/verify_r42_honest_h7_caps.py` additionally verifies the probabilistic Chernoff tails of `R42_CAP_F6_S0..S5_HI` (`ln(GM*P) << -4.38e8`), while `DC-8` does not depend on them. Under a latched `>=` cap, the same architecture would price at `~130.2628` (`-0.0297 b`); the `130.296075847869` headline strictly bounds the unmodified `6a3d288e57fe...` source.
- **Independent `4,608`-core `DEN=2^43/core` panel (`M#5`, `adv=0`):** Uniformly derived ring `(RING_CA=0xfd249417, RING_CE=0x0bfe833a) -> (A_TOP=0xcf46aefd, E_TOP=0xde209e20)` matches identically (`d16=0x05fe0000`, `d14=0x1f38115e`, `d12=0x0bfbb998`, `w17=0x0486c3c4`). Source CSV SHA-256 = `f55f457a5983783288e7ed42734604e6f4927542f6bb2e55fedf964dc3f9a437`; decoded lossless columnar binary SHA-256 = `a82f2c81ef55bf56d87fa595e63378833303b8d01a7bdbbe3aeb649fce24e83e` (`4,608` cores, `D1=3*2^41`, `D0=2^41`, `133,106,356` hits, `bad0=0`, `SG_REF=190464.0`).

## 2. Exhibited 2-Input Circuit Basis (`collision-gates-v3`) & Memory/Stack Footprint

- `AND2=XOR2=OR2=1`, `NOT=const=shift=wire=fanout=0`; `MUX2(s,t,f)=3` g/bit; `dc=wb=3` g/bit; `read_gates(M,w)=3*w*(M-1)`; `write_gates(M,w)=2*(M-1)+3*w*M`; `frame(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`.

### Memory & Stack Derivation Table (`mem=20`, limit `1,048,576` B)
| Build | `.text` | `.data` | `.bss` | `dec` | Top-5 `.su` stack | `+512 B` | Total RAM | Spare |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `-Os` freestanding | 353431 | 0 | 364448 | 717879 | 10496 | 512 | 728887 | 319689 |
| `-O2` freestanding | 389283 | 0 | 364448 | 753731 | 12040 | 512 | 766283 | 282293 |
- **Top-5 `-O2` `.su` frames:** `confirm_full_r42`=3264 B, `dfs_dw7z_05fe_1f38115e_flat.constprop`=3216 B, `pp_solve_fv6_cube.constprop`=1864 B, `pp_pick_w6_6b`=1864 B, `pp_optimize_ring.constprop`=1832 B.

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
| `p0_mem_r32_ab9_tsh` | P0 | `g_pp_tsh_sh,g_pp_tsh_d7_0,g_pp_tsh_d7_1,g_pp_tsh_w7_0,g_pp_tsh_w7_1,g_pp_tsh_w6[288]` | `(read,32,ab=9)` | 512 | 49056 | 512 | 25116672 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p0_mem_w32_ab9_tsh` | P0 | `g_pp_tsh_sh,g_pp_tsh_d7_0,g_pp_tsh_d7_1,g_pp_tsh_w7_0,g_pp_tsh_w7_1,g_pp_tsh_w6[288]` | `(write,32,ab=9)` | 512 | 50174 | 1728 | 86700672 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p2_mem_w8_ab7` | P2 | `g_r42_out_m0[128],g_r42_out_m1[128]` | `(write,8,ab=7)` | 128 | 3326 | 1024 | 3405824 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |
| `p2_mem_r32_ab2` | P2 | `g_pp_d13[4]` | `(read,32,ab=2)` | 4 | 288 | 256 | 73728 | base-32B; word-idx+lane_sel+mask_merge in DC-11 |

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
| `deriv:p0_mem_r32_ab9_tsh` | 512 | `tsh_loop3:256*2` | 49056 | 25116672 |
| `deriv:p0_mem_w32_ab9_tsh` | 1728 | `tsh_loop23:32*9*6` | 50174 | 86700672 |
| `deriv:p2_mem_w8_ab7` | 1024 | `CAP_G1*256` (`4*256` bytes serialized via `store_u32_be`) | 3326 | 3405824 |
| `deriv:p2_mem_r32_ab2` | 256 | `CAP_W16*1` (`256*1` `g_pp_d13[4]` reads in `confirm_full_r42`) | 288 | 73728 |

### Table AB-1b: Complete Static `g_*` Array Coverage (43/43 Arrays, Zero Uncovered)
| Stage | Array(s) | `(op, w, ab)` | M=`2^ab` | Billing Row |
|---|---|---|---:|---|
| D5 | `g_r13_buf[4096]` | `(r/w,32,ab=12)` | 4096 | DC-6 (`d5_g_r13_buf`) |
| D6 | `g_r12_buf[32]` | `(r/w,32,ab=5)` | 32 | DC-6 (`d6_g_r12_buf`) |
| D5/D6 | `g_ext_reach[32]`, `g_ext_valid[32]`, `g_ext_stk_su[32]` | `(r/w,64/64/8,ab=5)` | 32 | DC-6 (`d56_g_ext_*`) |
| D8 | `g_s3_dp[128]`, `g_s3_valid[128]` | `(r/w,8,ab=7)` | 128 | DC-6 (`d8_g_s3_dp_u8/valid_u8`) |
| D8 | `g_s3_dw_hi[16]`, `g_s3_k_lo[16]`, `g_s3_chd[16]`, `g_s3_s0L_b[16]`, `g_s3_s0R_b[16]` | `(r/w,8,ab=4)` | 16 | DC-6 (`d8_g_s3_aux5_u8`) |
| D8 | `g_s3_stk_st[64]`, `g_s3_stk_u[64]`, `g_s3_stk_acc[64]` | `(r/w,8/8/32,ab=6)` | 64 | DC-6 (`d8_g_s3_stk_*`) |
| D8 | `g_s3_w9[8]`, `g_s3_w8[8]`, `g_s3_union[16]` | `(r/w,32,ab=4)` | 16 | DC-6 (`d8_g_s3_w9_w8_u32`) |
| D5/D8 | `g_pp_d13[4]`, `g_pp_w18[4]`, `g_pp_d13_imj0[4]`, `g_pp_d13_imj1[4]` | `(read,32,ab=2)` | 4 | DC-6 (`d58_g_pp_d13_imj_u32`) & P2 (`p2_mem_r32_ab2`) |
| D5 | `g_pp_w14_t[8]` | `(read,32,ab=3)` | 8 | DC-6 (`d58_g_pp_d13_imj_u32`) & P0 (`p0_mem_w32_ab3`) |
| D5/D8 | `g_pp_wf_wit[32]` | `(read,32,ab=5)` | 32 | DC-6 (`d5_g_pp_wf_wit_u32`) |
| P0/D6/D8 | `g_pp_tsh_sh[288]`, `g_pp_tsh_d7_0[288]`, `g_pp_tsh_d7_1[288]`, `g_pp_tsh_w7_0[288]`, `g_pp_tsh_w7_1[288]`, `g_pp_tsh_w6[288]` | `(r/w,32,ab=9)` | 512 | Table AB-1 (`p0_mem_*_ab9_tsh`), DC-6 (`d6_r11_tsh`, `d8_f7_tsh`) |
| P0/D8 | `g_pp_ht_k[32768]`, `g_pp_ht_ab[32768]` | `(r/w,32,ab=15)` | 32768 | Table AB-1 (`p0_mem_*_ht_*`), DC-6 (`d8_pp_pick_w6_6b`) |
| P0 | `g_pp_ht_c[32768]`, `g_pp_x3_k[512]`, `g_pp_x3_v[512]`, `g_pp_y3_k[256]`, `g_pp_y3_v[256]`, `g_pp_x3[256]`, `g_pp_y3[128]`, `g_pp_img[8]`, `g_pp_s0inv_rows[32]` | `(r/w,16/32)` | `<=32768` | Table AB-1 (`p0_mem_*`) |
| P2 | `g_r42_out_m0[128]`, `g_r42_out_m1[128]` | `(write,8,ab=7)` | 128 | Table AB-1 (`p2_mem_w8_ab7`) |

## 3. Direct Gate Component Decompositions (`DC-0..DC-11`, `DC-12` Eliminated at `M=1`)

- **Primitive Gate Glossary (`DC-0..DC-11`, `collision-gates-v3` 2-input basis):** `xor32=and32=or32=32`, `xor64=and64=or64=64`, `S0=S1=s0=s1=2*xor32=64`, `CH=MAJ=3*32=96`, `pp_xs32=3*xor32=96`, `eq32=63`, `ucmp32=125`, `add32=sub32=154` (`30*5+4`), `ds0_add=ds1_add=add32+2*s0+sub32=436`, `mux32=96`, `vsh32=5*32*3+9=489`, `eq64=127`, `ucmp64=cmp64=253`, `add64=sub64=314`, `mux64=192`, `vsh64=6*64*3+11=1163`, `popcnt_swar=930`, `mul32<=32*(and32+add32)=5952<=6000`, `mul64<=64*(and64+add64)=24192<=24256`, `u32_urem=32*(sub32+mux32+ucmp32+2)=12064`, `dc=wb=3` g/bit (`wb32=96`, `wb64=192`), `frame_1=3`, `uframe(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` (Table UF-1).

### DC-0: `offline_preprocessing_path_const_gen` (Uniform, `adv=0`; Every Sub-Row Derived from Glossary & C Loop Caps)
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
| `P0_ring_score_alu` | `(560*257*4+16*577*32+6*769*256+6*64*64=2076864)*(14*add32+2*(S0+S1+CH+MAJ)+4*add64+2*eq32+2*dc=4184)` (`pp_ring_score_n`) | 8689598976 |
| `P0_ring_unpack0_hash` | `2*unpack0_cap(2677)+36*mul32_cap(6000)` (`bool_unpack_r42_outer_0`, `pp_hash`) | 221354 |
| `P0_best_w17_loop` | `65536*(262144*(pp_xs32+ds0_add+eq32+add32+dc)+2048)` (`best_w17` loop) | 12919395844096 |
| `P0_w_ref_loop` | `4096*(pp_xs32+2*ds0_add+3*eq32+mux32+3*dc)` (`g_pp_w_ref` loop) | 5169152 |
| `P0_f14_vsh32` | `(128+6)*2048*31*32*(2*vsh32+xor32+and32+or32+eq32+mux32+add32)` (`pp_f14_exact_sat` + `6*pp_find_w14_wit`) | 377592086528 |
| `P0_pp_prop0_fv6_ds0` | `17922*((1+2*16384)*pp_prop0_cap(48915636)+16384*fv6_node_alu(560896))`; `pp_prop0_cap=33*(zl=1435930+ul=46362)`, `zl=32*(32*1358+1326)+2906`, `ul=32*1358+2906`, `1358=2*vsh32+and32+xor32+eq32+mux32+add32+dc`, `1326=2*vsh32+eq32+add32+mux32+xor32+dc`, `2906=4*vsh32+4*eq32+4*mux32+2*add32+2*dc`, `560896=32*32*(2*xor64+and64+eq64+mux64)+64*(3*add32+2*eq32)`; `17922=258(pre)+1024(tsh_l1)+16384(tsh_l2)+256(ds0_l3)` | 28892167247364456 |
| `P0_tsh_derive_loop1_hdr` | `31*4096*(pp_xs32+ds0_add+64*(eq32+dc+mux32))` (`pp_derive_tsh_table` loop 1) | 1384038400 |
| `P0_tsh_derive_loop2_sel` | `32*512*(2*add64+mul64)+32*8*8*(ucmp64+mux64+mux32)` (`pp_derive_tsh_table` loop 2) | 408807424 |
| `P0_tsh_derive_loop3_hdr` | `256*(ds0_add+uframe(1,64,32))+uframe(1,0,0)` (`pp_find_ds0_wit_exact` + `pp_derive_tsh_table` frames) | 136963 |
| **DC-0 Total** | `sum(DC-0 rows)` | 28937461576299451 |

### DC-1..DC-5: Phase-1 `D0..D3` (Per Window, `P1_G_WIN = 10413324785566`, `P1_N_SUB = 518814677073081140`, `P1_SUB_BLKS = 2097152`, `WIN_OUT = 10880332376531662589132800`)
| Component ID | Formula | Gates / Window |
|---|---|---:|
| `p1_d01_ts128_eval_outer` (DC-1) | `WIN_OUT(10880332376531662589132800) * 28107` (`ts128_div10=8414+S0S1CH=2496+addsub=12166+bit=2272+unp1b=82+unp10=2677`) | 305813502107175440392755609600 |
| `p1_bool_dfsl_flat_2cell` (DC-2) | `b10:K16:t21` scalar cache (`b10i=23.2`) + 14 `LFSR-5` (`x^5+x^2+1`, period 31, `inc_W` `29-30 g/tick`) + `b16_lfsr4` (`22 g`) + `u28 q_hi` (`165 g`) + `go`/`dc`/`_alm27` | 4833013187016955797213323843480 |
| `p1_d2_elrh_alg_sub` (DC-3) | `b4(252, >>8u of 0x7d00)+b19(52)+b20(44)+b23(36)+b24(28)` hard-capped (`P1_N_SUB*31*CAP`) | 190492860028613622928451096960 |
| `p1_d2_ctrl_wb_direct` (DC-4) | `q(51)+p15(30)+p16(39)+ex1(18)` `MUX2=3` g/bit (`P1_N_SUB*31*CAP`) | 691466883767668068384468527580 |
| `p1_bool_d3_flat` (DC-5) | `eq17_preamble(9492=766+7676+1050, cap=1.65/o)+d3_step(87=52+3+3+29, cap=50.0/o)+f13_leaf(498)+eq17_cap1(766)` | 217735037412974314388424858932 |

#### DC-1 & DC-6 Per-Unit Primitive Sub-Breakdowns
- **DC-1 (`28107 g/outer`):** `ts128_12r_div10 = ceil((12*(50*xor64+25*(and64+xor64)+xor64)+4*add64+3*eq64+2*and64+25*wb64)/10) = 8414`; `eval_outer_S0_S1_CH = 15*96+7*96+4*96 = 2496` (upper-bounds `S0/S1=64` at `96`); `eval_outer_add_sub = (64+15)*154 = 12166`; `eval_outer_bitwise = (41+20+10)*32 = 2272`; `unpack_0..9_1b_ops = 42+40 = 82`; `unpack_10way_add_mux = 15*154+10*36+2*3+ceil(9/10) = 2677`.
- **DC-6 ALU (`prims`):** `bw(39756) = 32*(6*and64+4*or64+2*125+8*xor32+2*dc)+2*1446`; `ext(99558) = 64*(8*and64+6*or64+10*xor32+2*add32)+2022`; `ext_it(1697) = 2*125+6*add32+8*xor32+4*and32+eq64+2*dc+2*wb`; `ts(84142) = 12*6464+4*add64+3*eq64+2*and64+25*wb64+9`; `f14(4756) = 8*(add32+sub32)+4*(S0+S1+CH+MAJ)+8*xor32+4*125` (with `96` per `S0/S1`); `rch(1930598) = 64*8*2*(4*and32+2*or32+2*xor32+2*add32+125+dc)+1446+2496*vsh32`; `rch_it(6282) = ucmp64+add64+2*125+6*add32+4*xor32+9*vsh32+2*dc+2*wb`; `s3_lo18(253240) = 22*8*2*(3*add32+2*and32+2*xor32+125+dc)+8*eq32`; `s3_it(1197+1005) = (2*125+4*add32+6*xor32+2*and32+eq32+2*dc+2*wb)+(2*(64+96+add32)+2*sub32+eq32+dc+wb)`; `f7(54702) = 13*2*(S0+S1+CH+MAJ+7*add32)+26*(s0+s1+3*add32)+867+483`; `d8_pp_pick_w6_6b`: `54784*r(32768,32)+10752*w(32768,32)+16384*4*(r(64,32)+w(64,32))+512*1024*(r(32,64)+w(32,64))+42*r(8,32)+16384*(64*(32*162+462)+32*32*480)+21*512*500+3`.

#### DC-2 Itemized Sub-Rows (Per Window, `P1_N_SUB*31 = 16083254989265515340`)
| Sub-Row | Formula | Total / Win |
|---|---|---:|
| `q/p15/p16/ex1/ahi/aexg/alo` | `P1_N_SUB*31*(200244191*75+53443551*52+626439598*60+374781358*47+529023505*59+217156708*53+570966545*45)` | 2274392041637447561686047684180 |
| `b16_lfsr4` + `q_hi_u28` | `(15*P1_N_SUB*167772160+14*P1_N_SUB)*22 + P1_N_SUB*167772160*165` | 43086116370860304391474879120 |
| `lfsr5_14x` + `go_chk_14x` | `P1_N_SUB*31*sum(14 caps*(lfsr5_cost(29..30)+3))` | 1508529797491128893447442376640 |
| `b10_cache_chk` + `b10_cache_ins` + `alm27` | `P1_N_SUB*31*(90651087*530 + 15694815*819 + (53443551+374781358)*4)` | 1007005231517519037688358903540 |

### DC-6: `p1_d5_to_d8_close_ver` (Per Window, Tight `P1_CAP_*` + Exact C `#define` Host Limits `65536/4194304/33554432` + `pp_pick_w6_6b`)
| Array / ALU Row | Stage | `(M,w,ab)` | `r_cnt` | `w_cnt` | `r_g`/`w_g` | Total / Win |
|---|---|---|---:|---:|---:|---:|
| `d5_g_r13_buf` | D5 | `(4096,32,12)` | `CAP_F14*4096` | `CAP_F14*4096` | `393120/401406` | 1740687778390549221772099584 |
| `d6_g_r12_buf` | D6 | `(32,32,5)` | `CAP_EQ12*32` | `CAP_EQ12*32` | `2976/3134` | 220135949785869844480 |
| `d56_g_ext_reach` | D5/D6 | `(32,64,5)` | `(F14+EQ12)*32` | `(F14+EQ12)*32` | `5952/6206` | 208534614815944578080768 |
| `d56_g_ext_valid` | D5/D6 | `(32,64,5)` | `(F14+EQ12)*(2+4194304)` | `(F14+EQ12)*32` | `5952/6206` | 13381121860999977159172186112 |
| `d56_g_ext_stk_su` | D5/D6 | `(32,8,5)` | `(F14+EQ12)*4194304` | `(F14+EQ12)*(1+2*4194304)` | `744/830` | 5404561217681556531600684288 |
| `d58_g_pp_d13_imj_u32` | D5/D8 | `(16,32,4)` | `F14+(F14+EQ12)*65536+F7*4` | `0` | `1440/0` | 50584221713435602542981120 |
| `d5_g_pp_wf_wit_u32` | D5 | `(32,32,5)` | `CAP_F14*1` | `0` | `2976/0` | 1591789902390712725504 |
| `d7_rch_dp_val_stk_u8` | D7 | `(64,8,6)` | `(R11+R10)*544+2^64*3` | `(R11+R10)*544+2^64*3` | `1512/1662` | 175651795664085442363392 |
| `d7_rch_stk_a_u32` | D7 | `(64,32,6)` | `2^64*1` | `2^64*1` | `6048/6270` | 227226993499954256805888 |
| `d8_g_s3_dp_u8` | D8 | `(128,8,7)` | `(S3+R8)*2^18*184` | `(S3+R8)*2^18*273` | `3048/3326` | 887143614382080 |
| `d8_g_s3_valid_u8` | D8 | `(128,8,7)` | `(S3+R8)*(2^18*177+2^25)` | `(S3+R8)*2^18*280` | `3048/3326` | 1123958044753920 |
| `d8_g_s3_aux5_u8` | D8 | `(16,8,4)` | `(S3+R8)*(2^18*121+2^25*5)` | `(S3+R8)*(22+2^18*33)` | `360/414` | 173717892117504 |
| `d8_g_s3_stk_st_u_u8` | D8 | `(64,8,6)` | `(S3+R8)*2^25*3` | `(S3+R8)*(2+2^25*3)` | `1512/1662` | 736140222323712 |
| `d8_g_s3_stk_acc_u32` | D8 | `(64,32,6)` | `(S3+R8)*2^25*2` | `(S3+R8)*(1+2^25)` | `6048/6270` | 1419864662896128 |
| `d8_g_s3_w9_w8_u32` | D8 | `(16,32,4)` | `(S3+R8)*16` | `(S3+R8)*16` | `1440/1566` | 110813184 |
| `alu_ext_bw_f13_f14_close` | ALU | `prims` | `F14+EQ12` | `0` | `ext(99558+4M*1697)+bw(65537*39756)+ts(84142)+f14(4756)+uf(99)` | 5375542460384101601020330112 |
| `alu_rch_s3_f7` | ALU | `prims` | `R11+R10+S3+R8+F7` | `0` | `rch(1930598+2^64*6282)+s3(1350+2^18*253240+2^25*2202)+f7(54702)` | 115884569438741264528896 |
| `d8_g_c_scalar_wb` | D8 | `scalar` | `0` | `61 u32 + 6 u64` | `0/61*96+6*192` | 7008 |
| `d6_r11_sh_loop_hdr` | D6 | `(512,32,9)` | `CAP_EQ12*32*9` | `0` | `700+read_gates(512,32)=49056` | 16133839420280140726272 |
| `d8_count_f7_tsh` | D8 | `(512,32,9)` | `CAP_F7*6` | `0` | `6*read_gates(512,32)+2*63+2*3+2*154+96` | 4831182848 |
| `d8_ver_core_ds0_tsh` | D8 | `prims` | `CAP_F7` | `0` | `2*ds0_add(436)+2*sub32(154)+2*eq32(63)` | 21397504 |
| `d8_pp_pick_w6_6b` | D8 | `(32768,32,15)` | `54784` | `10752` | `1 call/win (max_nodes=16384, nc<=512, loc+alu)` | 228018086467 |
| **DC-6 Total** | D5..D8 | `sum(DC-6 rows)` | - | - | - | 25953242782912652355791316771 |

| `Exact_array_to_row_map` | D5..D8 | `MUX2 lane-select/update 3*w*(M-1) / 2*(M-1)+3*w*M` | `0` unbilled | `g_r13_buf`, `r13_buf`, `g_r12_buf`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `out_w`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_dp`, `g_s3_valid`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_stk_acc`, `g_s3_w9`, `g_s3_w8`, `g_s3_union`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `g_pp_tsh_sh`, `g_pp_tsh_d7_0`, `g_pp_tsh_d7_1`, `g_pp_tsh_w7_0`, `g_pp_tsh_w7_1`, `g_pp_tsh_w6`, `g_pp_ht_k`, `g_pp_ht_ab`, `K`, `b0`, `S6`, `WL`, `WR`, `L`, `R`, `ML`, `MR` | `1-hot/MUX2` | `0` (already summed above) |

### DC-7..DC-9: Phase-2 `M=1` Route-B `v2` (Per Macro, `K_MACRO=4096`, `DR=17592186044416`, `R42_G_MACRO=54597558820662926124330203`)
| Component ID | Formula | Gates / Macro |
|---|---|---:|
| `p2_bool_r15_41_v2_m1` (DC-7) | `K_MACRO*(100000+154+64) + DR*(41116 eval_8lanes_t3 [41995-5*145 add_top3-154 w38_w15_or] + 218 c25_s1w25_128b)` | 727155418370383872 |
| `p2_m1_w7p_w6p_eval` (DC-8) | `DR*(352 pre + 32*68 unfolded_w6p_step + 6*37 lfsr7_u64 + 6*19 band_mux_eq + 499 ds0_eq32 = 3363) + CAP_F67*(1821+154+436+63)` (**full DR ceiling, zero `h==cap` reliance!**) | 59162818547371008 |
| `p2_m1_confirm_caps` (DC-9) | `CAP_F67*12266 + CAP_W16*(96+6+64+96+3252+872+3500+99=7985) + CAP_G1*(2*6921+256*63+160=16132) + K_MACRO*(99+2683624)` (`2683624=A1+A2+ts128(84142)`; `6921=uframe(3,768,256)` only; disjoint from `p2_mem_w8_ab7`, `p2_mem_r32_ab2`, `DC-11`, and `target_compressions`) | 1482914694088 |

### DC-10: `top_level_dispatcher` (Startup + All Repeated P1/P2 Loops; Full 128-bit `b0` Counter `g_p2_b0_c0..c3`, Zero Wrap)
| Site | Executions | Formula | Total Gates |
|---|---:|---|---:|
| `turboshake128_init_coins` | 1 | `K_f=1,W_a=256,W_r=0(3)+wb=512*3` | 1539 |
| `startup_dispatch` | 1 | `frame(1,256,32)(99)+184*dc(3)(552)+uf(p2=99+pre=3)` | 753 |
| `p1_all_loops` | `P1_G_WIN=10413324785566` | `P1_G_WIN*(1525 + P1_N_SUB*861 + P1_N_SUB*P1_SUB_BLKS*13652)`; `1525=2*ucmp64+2*eq64+or32+2*add64+dc+wb+99`, `861=2*ucmp64+add64+or32+dc+wb+3`, `13652=ucmp64+add64+11*(3+3*253+4*32+3+3)+10*(125+154+12+3+3)+wb64+(3+64)` | 154677758256604732384586454346415915904750 |
| `p2_all_loops` | `R42_G_MACRO=54597558820662926124330203` | `R42_G_MACRO*(7583 + K_MACRO*(640+2*add64(314)+2*eq64(127)+wb32(96)+6*96+6*192) + K_MACRO*2^29*514 + 84142)`; `7583=2*ucmp64+2*eq64+or32+2*add64+(rst=18*wb32=1728)+4*(125+154+3+3+3*253+2*32)+3`, `514=125+154+8*(3+3)+wb32+9*3+and32+or32` | 61711509746384382580552080103824008355807 |
| **DC-10 Total** | - | `sum(DC-10 rows)` | 216389268002989114965138534450239924262849 |

### DC-11: `packed_word_lane_merge_overhead` (`lsel(w)=3*w*(256/w-1)`: `w8=744, w16=720, w32=672, w64=576`; `mmrg(w)=3*w`: `w8=24, w16=48, w32=96, w64=192`; `lsel+mmrg=768`; `DC-12` Eliminated at `M=1`)
| Group | Formula | Total Gates |
|---|---|---:|
| `p0_lane_merge_33` | `272236544*744+4395741568*720+741054383763*672+17014784*768+67437824*768+30770069182*768` (sum of Table AB-1 33 `p0_mem_*` rows by `(op,w)`) | 525052296541152 |
| `p0_fv6_B_u64_ab5` | `17449353216*(5952+576)+4734320640*(6206+576+192)` (`B[32]` u64 `ab=5`) | 146926529937408 |
| `p0_fv6_zq_uq_u32_ab6` | `541065216*(6048+672)+541065216*(6270+672+96)` (`zq,uq[64]` u32 `ab=6`) | 7443975241728 |
| `p0_ring_k6_u32_ab3` | `384*(672+672)+6*(782+672+96)` (`k6[6]` u32 `ab=3`) | 525396 |
| `p0_ring_vlo_pm_u32_ab3` | `24*(672+672)+24*(782+672+96)` (`vlo,vhi,pm,pv[6]` u32 `ab=3`) | 69456 |
| `p0_ring_coh_salt_u64_ab2` | `388*(576+576)+3*(774+576+192)` (`coh_salt[3]` u64 `ab=2`) | 451602 |
| `p0_ring_tA0_twh_u32_ab2` | `116304384*(288+672)+28*(390+672+96)` (`tA0..twh[4]` u32 `ab=2`) | 111652241064 |
| `p0_ring_cA_cE_u32_ab3` | `27648*(672+672)+165888*(782+672+96)` (`cA,cE[6]` u32 `ab=3`) | 294285312 |
| `p0_ring_top_u32_ab4` | `32*(1440+672)+1120*(1566+672+96)` (`top_ca,top_ce[16]` u32 `ab=4`) | 2681664 |
| `p0_ring_top_sc_u64_ab4` | `8960*(2880+576)+560*(3102+576+192)` (`top_sc[16]` u64 `ab=4`) | 33132960 |
| `p0_ring_fin_u32_ab3` | `800*(672+672)+44*(782+672+96)` (`fin_ca,fin_ce[6]` u32 `ab=3`) | 1143400 |
| `p0_ring_fin_sc_u64_ab3` | `96*(1344+576)+16*(1550+576+192)` (`fin_sc[6]` u64 `ab=3`) | 221408 |
| `p0_s0inv_rows_u32_ab5` | `1474560*(2976+672)+1056*(3134+672+96)` (`g_pp_s0inv_rows[32]` u32 `ab=5`) | 5383315392 |
| `p0_ring_k6w_u32_ab6` | `261684864*(6048+672)+64*(6270+672+96)` (`k6w[64]` u32 `ab=6`) | 1758522736512 |
| `p0_w32_ab2_write_deficit` | `16*(write_gates(1,256)+256*3-(390+672+96))=16*378` | 6048 |
| `p0_v35_extra_mem_def` | `28*378+8416*2880+86*1344+44*1566+258*64*(6048+672+6270+672+96)` (`tA0/top_sc/fin_sc/top_fin_w/zq_uq`) | 251605248 |
| `p0_tsh_local_vs_wp_wn_cp_cn_r` | `31*4096*64*((6048+672)+(3024+720))` (`vs/wp/wn[64]` u32 + `cp/cn[64]` u16 reads in `pp_derive_tsh_table` loop 1) | 85035319296 |
| `p0_tsh_local_vs_wp_wn_cp_cn_w` | `31*4096*2*((6270+672+96)+(3198+720+48))` (`vs/wp/wn` + `cp/cn` writes) | 2794487808 |
| `p0_tsh_local_sel_sc_r` | `32*512*8*((672+672)+(1344+576))` (`sel[8]` u32 + `sc_sel[8]` u64 reads in loop 2) | 427819008 |
| `p0_tsh_local_sel_sc_w` | `32*512*8*((782+672+96)+(1550+576+192))` (`sel[8]` + `sc_sel[8]` writes) | 506986496 |
| `p1_contig_tsh_pickw6_lsel` | `P1_G_WIN*((2^64*3+(CAP_R11+CAP_R10)*544)*644 + (CAP_EQ12*32*9+CAP_F7*6)*672 + 54784*672 + 10752*768)`; `644=write_gates(2,256)+3*256-write_gates(64,8)=1538+768-1662` (`d7_rch` 64B `u8[64]` 2-word packed-write deficit vs DC-6 byte-wise `write_gates(64,8)`); `CAP_R11=2^40, CAP_R10=2^26, CAP_EQ12=2^50, CAP_F7=16384`; `54784/10752` = `pp_pick_w6_6b` `ab=15` `lsel(32)`/`lsel(32)+mmrg(32)` | 373394720267794684305893941237547008 |
| `p2_lane_merge_2` | `R42_G_MACRO*(CAP_G1*256*(lsel(8)+mmrg(8)) + CAP_W16*lsel(32)) = R42_G_MACRO*(1024*768 + 256*672)` (`p2_mem_w8_ab7`, `p2_mem_r32_ab2`; disjoint from category `read_gates`/`write_gates`) | 52329794617487870824830023688192 |
| **DC-11 Total** | `sum(DC-11 rows)` | 373447050062412172177400158969983558 |

- **Target compressions (`target_compressions`):** `(120000000 + 2*4) * 54597558820662926124330203 = 6551707495260021700223033354641624` calls at `N_42 = 72913` (`477704648601893962228362030986984730712` gates). Hard-capped by `g_macro_n_g1>=R42_CAP_G1_MACRO`, `g_macro_n_w16>=R42_CAP_W16_MACRO`, and `g_macro_n_f67>=R42_CAP_F67_MACRO` guards cited directly from the C source below.
- **Top startup OR (`top_turboshake_init_int64_or`):** `4 * 64 = 256` gates.
- **Phase-2 `M=1` gate cost note:** `DC-12` (`p2_onehot_read_r32_bkt`) is absent because `M=1` uses scalar `g_c_*` state with zero bucket table or core bank. Total P2 cost = `44761.85` g/draw.

### Table UF-1: Unique `LOCAL_NOINLINE` Functions + `eq17_leaf_v13` + `r42_dw7z_32br_attack` (`uframe(K_f, W_a, W_r) = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f`, 64-bit pointers)
| Function | Class | `(K_f, W_a, W_r)` | Formula (`g/call`) | `uframe` (g) | Billing Row |
|---|---|---|---|---:|---|
| `turboshake128_init_coins` | P0 | `(1,256,0)` | `3*0*256+3*1*0+3*1` | 3 | DC-10 |
| `turboshake128_block_1344` | P1/P2 | `(3,0,0)` | `3*2*0+3*3*0+3*3` | 9 | DC-1, DC-6, DC-10 |
| `compress42_reg` | P2 | `(3,768,256)` | `3*2*768+3*3*256+3*3` | 6921 | DC-9 |
| `bitwave_lsb_exists_full` | P1 | `(2,416,32)` | `3*1*416+3*2*32+3*2` | 1446 | DC-6 |
| `extract_lsbeq_fiber` | P1 | `(2,608,32)` | `3*1*608+3*2*32+3*2` | 2022 | DC-6 |
| `find_rch_exact` | P1 | `(2,288,96)` | `3*1*288+3*2*96+3*2` | 1446 | DC-6 |
| `scan_ch_s0_all` | P1 | `(2,384,32)` | `3*1*384+3*2*32+3*2` | 1350 | DC-6 |
| `count_f7_v16` | P1 | `(1,96,160)` | `3*0*96+3*1*160+3*1` | 483 | DC-6 |
| `verify_phase1_core_r42` | P1 | `(1,352,288)` | `3*0*352+3*1*288+3*1` | 867 | DC-6 |
| `phase1_close_f14_survivor` | P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-6 |
| `pp_naf_wt32` | P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 |
| `pp_signed_from_mask` | P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 |
| `pp_s0inv_ch` | P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 |
| `pp_x3_get` | P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 |
| `pp_y3_get` | P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 |
| `pp_enum_dg` | P0 | `(1,160,32)` | `3*0*160+3*1*32+3*1` | 99 | DC-0 |
| `pp_f14_exact_sat` | P0 | `(1,128,32)` | `3*0*128+3*1*32+3*1` | 99 | DC-0 |
| `pp_find_w14_wit` | P0 | `(1,64,32)` | `3*0*64+3*1*32+3*1` | 99 | DC-0 |
| `pp_solve_fv6_cube` | P0 | `(2,256,32)` | `3*1*256+3*2*32+3*2` | 972 | DC-0 |
| `pp_optimize_ring` | P0 | `(2,256,32)` | `3*1*256+3*2*32+3*2` | 972 | DC-0 |
| `pp_find_ds0_wit_exact` | P0 | `(1,64,32)` | `3*0*64+3*1*32+3*1` | 99 | DC-0 |
| `pp_pick_w6_6b` | P1/D8 | `(1,64,0)` | `3*0*64+3*1*0+3*1` | 3 | DC-6 (`d8_pp_pick_w6_6b`) |
| `pp_derive_tsh_table` | P0 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-0 |
| `preprocess_derive_05fe_constants` | P0 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-0 |
| `f13_leaf_v13` | P1 | `(6,0,0)` | `3*5*0+3*6*0+3*6` | 498 | DC-5 |
| `eq17_leaf_v13` | P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-5 |
| `dfs_dw7z_05fe_1f38115e_flat` | P1 | `(1,32,0)` | `3*0*32+3*1*0+3*1` | 3 | DC-1 |
| `phase1_eval_outer` | P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-1 |
| `phase1_run_subwindow` | P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-10 |
| `phase1_run_window` | P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-10 |
| `phase1_collect_routeB_cores` | P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-10 |
| `confirm_full_r42` | P2 | `(1,1312,32)` | `3*0*1312+3*1*32+3*1` | 99 | DC-9 |
| `confirm_candidate_r42` | P2 | `(1,768,32)` | `3*0*768+3*1*32+3*1` | 99 | DC-9 |
| `r42_p2_m1_eval_q` | P2 | `always_inline` | `inlined into run_window_r42` | 0 | DC-8 |
| `run_window_r42` | P2 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-9, DC-10 |
| `phase2_online_r42` | P2 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-10 |
| `r42_dw7z_32br_attack` | top | `(1,256,32)` | `3*0*256+3*1*32+3*1` | 99 | DC-10 |

## 4. Explicit Heuristic Analysis (`H1-b0-uniform-cv1`, `H3-state-tail-lcb-4608`, `H4-phase1-2cell-m1-k17`, `H7-p2-caps-m1`)

### H1-b0-uniform-cv1 (`role: score-critical`, `holdout_nonce: null`)
- Under the declared PRF heuristic, RFC 9861 TurboSHAKE128 blocks (`r=1344`, `0x1f`, 12 rounds) and Block-0 `CV_1` outputs behave as pseudorandom for counted events. `experiments/verify_r42_honest_h1_prg.py` verifies balance and 1-bit avalanche over 256 trials (diagnostic only; enters no gate bound).

### H3-state-tail-lcb-4608 (`role: score-critical`, `holdout_nonce: null`)
- At `M=1`, `K_MACRO=4096`, `DR=2^44`, `R42_G_MACRO=54597558820662926124330203`, evaluated over the exact lossless `4,608`-core `M#5` panel (`DEN=2^43/core`, `133,106,356` hits, `bad0=0`, independent of uniformly derived ring) mixed with the exact lossless `544`-entry `T_{7,sh}` table carrying **exact per-entry `pp_pick_w6_6b` `c6_kept` and `c6_tot` (`ret_i = c6_kept / c6_tot`) weights** (`496/544` at `ret=1.0`, `min_ret=0.888889`, `ph`-weighted mean `ret=0.998437`, `44` unique `(c6_kept, c7)` weights, `w_mean_p67 = 2^-22.017299`, `max_p67 = 2^-17.855342`). `p_1 = 0.57` (conservative lower of `0.570574`), `p_2_req = 0.685965`, `p_os99 = 0.687238`, `p_ps = 0.686456`, `p_cn = 0.685866`, `p_b10 = 0.686895`, `p_b10b = 0.710140`, `p_b99 = 0.710661`, `EmpBern = 0.711450`, `CS = 0.708983`, `DKW = 0.694313`, `Hoeff = 0.687121`, `p_2_mean = 0.714579`, `min7 = 0.685866`, so `p_1 * min7 = 0.390944 > 0.39` (`p_1_exact * min7 = 0.391337 > 0.39`). Verified by `experiments/verify_r42_honest_h6_panel.py` (single panel, not 256 iid panels).

### H4-phase1-2cell-m1-k17 (`role: score-critical`, `holdout_nonce: null`)
- **Full analytical Phase-1 base-rate & `count_f7_v16` Jensen derivation (zero bare mean):** Per outer draw (`WIN_OUT = 10880332376531662589132800` outers/window across `P1_G_WIN = 10413324785566` windows; `pp_pick_w6_6b()` executes *after* core acceptance and never rejects any core), the exact stage-by-stage core probability (`N_IS=2,400`, `star_bugs=0`, `21,600` `(EL6, ER6)` states, `20,000` `scan_ch_s0_all` calls) is:
  1. `E[eq17 / outer] = 1.482520 = 2^+0.568052` (conservative lower of `1.482520` and `1.576700`).
  2. `E[f14 / eq17] = 128 / 2^32 = 2^-25.000000` (exact `F_14` affine subspace density).
  3. `E[w13 in F13 / f14] = 2^-11.179348` (`extract_lsbeq_fiber`, `uncap = 2^-11.168875`, `star_bugs=0`).
  4. `E[w12 in F12 / w13] = 2^-15.076947` (`extract_lsbeq_fiber`, `uncap = 2^-14.957223`, `star_bugs=0`).
  5. `avg P(r11.ok / w12) = 2^-16.631638` across `si = 0..8` (`lin = 2^-16.410578`).
  6. `avg P(r10.ok / r11) = 2^-30.534434` across `si = 0..8` (`lin = 2^-30.533808`).
  7. `E[nw9] = 0.86315 = 2^-0.212320` (`scan_ch_s0_all`, `N=20,000`, `cap=8`, `P(nw9>0)=0.3029`).
  8. **`count_f7_v16` (`2^-32` per target) + `g_p1_win_done = 1` Jensen:** Linear sum across `17` `(d7, sh)` pairs per `b01` is `17 * 2^-32 = 2^-27.912540`. With exact per-`d7` Jensen curves and live measured `a6` histogram (`mean_a6 = 12.5367`, matching exact analytical DP `12.5630`), the exact exhibited probability averaged over all `32` `b01`s is `sum_ph = 2^-28.589244` (exact Jensen loss `-0.6767 b`, vs `-1.3237 b` for `d7 = 0` alone).
- **Product:** `p_core/outer = 2^-126.655876` (`7.460745e-39` per outer). Over `P1_G_WIN * WIN_OUT` outers, `lambda_1 = 0.845306`, giving `p_1_exact = 0.570574 >= p_1 = 0.570000`. Note: execution caps (`P1_SUB_CAP_*`, `P1_CAP_F14..F7`) are program-enforced upper-bound loop limits, NOT event probabilities. Live GF(2) `ds0` + `win_done=1` Jensen experiment verified in `experiments/verify_r42_honest_f7_jensen.py`.

### H7-p2-caps-m1 (`role: score-critical`, `holdout_nonce: null`)
- `experiments/verify_r42_honest_h7_caps.py` verifies the assumption-free union bound `P(col and no cap-abort) >= P(col uncapped) - sum_{i,j} P(cap_j at step i)` across **all 33 caps**: `3` P2 macro caps (`CAP_F67=120000000`, `CAP_W16=256`, `CAP_G1=4`), `6` P2 `w6p` `LFSR-7` Chernoff tails (`R42_CAP_F6_S0..S5_HI`, worst `ln(GM*P) = -180241016.2` — note `DC-8` in `gate-ledger.json` charges the full deterministic `DR` ceiling regardless!), `7` P1 window caps (`P1_CAP_F14..F7`, worst `ln(PW*P) = -3135.63`), and `17` P1 subwindow Bernstein/Chernoff tails (`P1_SUB_CAP_*` at `P1_SUB_BLKS=2^21`, worst `ln(PW*NS*P) = -345.4`). Worst P2 macro tail: `ln(GM*P_f67) = -11895431.1`, `ln(GM*P_w16) = -2143.3`, `ln(GM*P_g1) = -47.2` (total cap-abort probability `<< 8e-5`, deducted from all H3 bounds).

## Auto-Generated Source-Level Operation Census (`gcc -E -P`)
- **Source:** `r42_honest_05fe_v2.c` (SHA-256 `6a3d288e57fe2b50ce781fc8edb7116c4c4e3d81c738b5973e9c661bfab9057a`), preprocessed `gcc -E -P -std=c99 -ffreestanding` (SHA-256 `21c6a20274cb0a99de964dc57026f2344acf1264efcd8f48dae5f3f6b02d861a`, `ptr_bits=64`). **Static syntactic upper-bound census per function body** (all macros expanded; `and` includes `&&`, `or` includes `||`, `eq` includes `==`/`!=`, `cmp` includes `<`/`<=`/`>`/`>=`, `sel` counts `?:`, `r`/`w` show `dyn/all` array subscripts where `dyn` excludes compile-time constant indices). `uframe = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (`0` for `always_inline` or `K_f=0`). **Exact anchor lines** map straight into `proof.md`.

### Table SC-1: Per-Function, Per-Op-Kind Source Census
| Function | Kind | C Lines | Proof Anchor | `add` | `sub` | `xor` | `and` | `or` | `eq` | `cmp` | `sel` | `r` (dyn/all) | `w` (dyn/all) | `uframe` (`K_f,W_a,W_r`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r42_v2_opt_adv_ex1_gen` | `always_inline` | `L186-L208` | `proof:899-921` | `0` | `0` | `28` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,1024,32`) |
| `r42_v2_opt_adv_ex1_u15_0_gen16` | `always_inline` | `L209-L230` | `proof:922-943` | `0` | `0` | `28` | `36` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,928,32`) |
| `r42_v2_opt_adv_ex1_u15_1_gen16` | `always_inline` | `L231-L252` | `proof:944-965` | `0` | `0` | `28` | `34` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,928,32`) |
| `r42_v2_lfsr5_tick` | `always_inline` | `L254-L263` | `proof:967-976` | `1` | `0` | `1` | `2` | `1` | `2` | `0` | `0` | `0/0` | `0/0` | `0` (`149,160,0`) |
| `r42_v2_p2_lfsr7_cap` | `always_inline` | `L264-L274` | `proof:977-987` | `1` | `0` | `1` | `2` | `1` | `2` | `0` | `0` | `0/0` | `0/0` | `0` (`6,192,32`) |
| `r42_v2_add_top3` | `always_inline` | `L289-L289` | `proof:1002-1002` | `1` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`5,64,32`) |
| `r42_v2_rr` | `always_inline` | `L290-L290` | `proof:1003-1003` | `0` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,64,32`) |
| `r42_v2_S0` | `always_inline` | `L291-L291` | `proof:1004-1004` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`30,32,32`) |
| `r42_v2_S1` | `always_inline` | `L292-L292` | `proof:1005-1005` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`30,32,32`) |
| `r42_v2_s0` | `always_inline` | `L293-L293` | `proof:1006-1006` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`17,32,32`) |
| `r42_v2_s1` | `always_inline` | `L294-L294` | `proof:1007-1007` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`23,32,32`) |
| `r42_v2_CH` | `always_inline` | `L295-L295` | `proof:1008-1008` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`27,96,32`) |
| `r42_v2_init_b0_z14z15` | `always_inline` | `L321-L330` | `proof:1034-1043` | `3` | `5` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,128,0`) |
| `r42_v2_lin_xor_word` | `always_inline` | `L331-L339` | `proof:1044-1052` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,96,0`) |
| `r42_v2_flip_q5` | `always_inline` | `L340-L345` | `proof:1053-1058` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_flip_q4` | `always_inline` | `L346-L351` | `proof:1059-1064` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`2,64,0`) |
| `r42_v2_flip_q3` | `always_inline` | `L352-L357` | `proof:1065-1070` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`4,64,0`) |
| `r42_v2_sflip_gap` | `always_inline` | `L358-L366` | `proof:1071-1079` | `1` | `0` | `2` | `2` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`9,256,0`) |
| `r42_v2_sflip_hit` | `always_inline` | `L367-L374` | `proof:1080-1087` | `0` | `0` | `9` | `2` | `2` | `1` | `0` | `0` | `0/0` | `0/0` | `0` (`7,288,0`) |
| `r42_v2_r16_k5` | `always_inline` | `L375-L401` | `proof:1088-1114` | `0` | `0` | `9` | `12` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`4,256,0`) |
| `r42_v2_r16_step` | `always_inline` | `L402-L415` | `proof:1115-1128` | `8` | `5` | `10` | `6` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,224,192`) |
| `r42_v2_hoist_batch` | `always_inline` | `L416-L446` | `proof:1129-1159` | `20` | `0` | `6` | `6` | `0` | `0` | `1` | `0` | `1/5` | `0/0` | `0` (`1,64,0`) |
| `r42_v2_hoist_sh` | `always_inline` | `L447-L464` | `proof:1160-1177` | `12` | `0` | `2` | `10` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,224,0`) |
| `r42_v2_r16_init` | `always_inline` | `L465-L476` | `proof:1178-1189` | `5` | `0` | `3` | `2` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,128,192`) |
| `r42_v2_eval_lane` | `always_inline` | `L477-L556` | `proof:1190-1269` | `196` | `0` | `52` | `35` | `5` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`8,352,0`) |
| `r42_v2_eval_8lanes_t3` | `always_inline` | `L557-L585` | `proof:1270-1298` | `0` | `0` | `0` | `2` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,128,0`) |
| `r42_v2_r41_slice_xp` | `always_inline` | `L610-L620` | `proof:1323-1333` | `1` | `0` | `20` | `40` | `18` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,224,32`) |
| `S0` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`39,32,32`) |
| `S1` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`54,32,32`) |
| `rl32_1` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`39,32,32`) |
| `rr32_1` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`26,32,32`) |
| `s0` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`78,32,32`) |
| `s1` | `always_inline` | `L623-L623` | `proof:1336-1336` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`64,32,32`) |
| `CH` | `always_inline` | `L624-L624` | `proof:1337-1337` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`41,96,32`) |
| `MAJ` | `always_inline` | `L624-L624` | `proof:1337-1337` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`34,96,32`) |
| `bit_u64_const` | `always_inline` | `L624-L625` | `proof:1337-1338` | `0` | `0` | `0` | `7` | `0` | `0` | `0` | `6` | `0/0` | `0/0` | `0` (`1,96,32`) |
| `ds0_add` | `always_inline` | `L624-L624` | `proof:1337-1337` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`34,64,32`) |
| `ds1_add` | `always_inline` | `L624-L624` | `proof:1337-1337` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`18,64,32`) |
| `sha256_round` | `always_inline` | `L625-L625` | `proof:1338-1338` | `7` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`80,576,0`) |
| `bool_turboshake128_1344` | `always_inline` | `L649-L652` | `proof:1362-1365` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,512,0`) |
| `turboshake128_init_coins` | `noinline` | `L652-L653` | `proof:1365-1366` | `0` | `0` | `0` | `0` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,256,0`) |
| `turboshake128_block_1344` | `noinline` | `L653-L654` | `proof:1366-1367` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0/0` | `0/0` | `9` (`3,0,0`) |
| `compress42_reg` | `noinline` | `L659-L670` | `proof:1372-1383` | `86` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `6921` (`3,768,256`) |
| `store_u32_be` | `always_inline` | `L670-L670` | `proof:1383-1383` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/4` | `0` (`4,96,0`) |
| `bool_S0_64` | `always_inline` | `L672-L672` | `proof:1385-1385` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`17,32,32`) |
| `bool_bit_flip1` | `always_inline` | `L672-L672` | `proof:1385-1385` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_eq4_1` | `always_inline` | `L672-L672` | `proof:1385-1385` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc14` | `always_inline` | `L672-L672` | `proof:1385-1385` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc15` | `always_inline` | `L672-L672` | `proof:1385-1385` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc16` | `always_inline` | `L672-L672` | `proof:1385-1385` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_lfsr4` | `always_inline` | `L672-L672` | `proof:1385-1385` | `0` | `0` | `1` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_S1_64` | `always_inline` | `L673-L673` | `proof:1386-1386` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,32,32`) |
| `bool_el15_from_er15` | `always_inline` | `L679-L679` | `proof:1392-1392` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_inc19` | `always_inline` | `L679-L679` | `proof:1392-1392` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc28` | `always_inline` | `L679-L679` | `proof:1392-1392` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc29` | `always_inline` | `L679-L679` | `proof:1392-1392` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc36` | `always_inline` | `L679-L679` | `proof:1392-1392` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,64`) |
| `bool_s1_el15_from_er15` | `always_inline` | `L679-L679` | `proof:1392-1392` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_f13_step_k` | `always_inline` | `L680-L682` | `proof:1393-1395` | `0` | `0` | `38` | `38` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`64,96,32`) |
| `bool_f13_step_0` | `always_inline` | `L682-L682` | `proof:1395-1395` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_1` | `always_inline` | `L683-L683` | `proof:1396-1396` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_2` | `always_inline` | `L683-L683` | `proof:1396-1396` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_0` | `always_inline` | `L683-L683` | `proof:1396-1396` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_1` | `always_inline` | `L683-L683` | `proof:1396-1396` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_2` | `always_inline` | `L683-L683` | `proof:1396-1396` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_3` | `always_inline` | `L684-L684` | `proof:1397-1397` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_4` | `always_inline` | `L684-L684` | `proof:1397-1397` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_5` | `always_inline` | `L684-L684` | `proof:1397-1397` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_3` | `always_inline` | `L684-L684` | `proof:1397-1397` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_4` | `always_inline` | `L684-L684` | `proof:1397-1397` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_6` | `always_inline` | `L685-L685` | `proof:1398-1398` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_7` | `always_inline` | `L685-L685` | `proof:1398-1398` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_5` | `always_inline` | `L685-L685` | `proof:1398-1398` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_6` | `always_inline` | `L685-L685` | `proof:1398-1398` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_7` | `always_inline` | `L685-L685` | `proof:1398-1398` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_10` | `always_inline` | `L686-L686` | `proof:1399-1399` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_8` | `always_inline` | `L686-L686` | `proof:1399-1399` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_9` | `always_inline` | `L686-L686` | `proof:1399-1399` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_8` | `always_inline` | `L686-L686` | `proof:1399-1399` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_9` | `always_inline` | `L686-L686` | `proof:1399-1399` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_11` | `always_inline` | `L687-L687` | `proof:1400-1400` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_12` | `always_inline` | `L687-L687` | `proof:1400-1400` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_10` | `always_inline` | `L687-L687` | `proof:1400-1400` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_11` | `always_inline` | `L687-L687` | `proof:1400-1400` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_12` | `always_inline` | `L687-L687` | `proof:1400-1400` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_13` | `always_inline` | `L688-L688` | `proof:1401-1401` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_14` | `always_inline` | `L688-L688` | `proof:1401-1401` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_15` | `always_inline` | `L688-L688` | `proof:1401-1401` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_13` | `always_inline` | `L688-L688` | `proof:1401-1401` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_14` | `always_inline` | `L688-L688` | `proof:1401-1401` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_16` | `always_inline` | `L689-L689` | `proof:1402-1402` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_17` | `always_inline` | `L689-L689` | `proof:1402-1402` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_15` | `always_inline` | `L689-L689` | `proof:1402-1402` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_16` | `always_inline` | `L689-L689` | `proof:1402-1402` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_17` | `always_inline` | `L689-L689` | `proof:1402-1402` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_18` | `always_inline` | `L690-L690` | `proof:1403-1403` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_19` | `always_inline` | `L690-L690` | `proof:1403-1403` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_20` | `always_inline` | `L690-L690` | `proof:1403-1403` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_18` | `always_inline` | `L690-L690` | `proof:1403-1403` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_19` | `always_inline` | `L690-L690` | `proof:1403-1403` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_21` | `always_inline` | `L691-L691` | `proof:1404-1404` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_22` | `always_inline` | `L691-L691` | `proof:1404-1404` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_20` | `always_inline` | `L691-L691` | `proof:1404-1404` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_21` | `always_inline` | `L691-L691` | `proof:1404-1404` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_22` | `always_inline` | `L691-L691` | `proof:1404-1404` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_23` | `always_inline` | `L692-L692` | `proof:1405-1405` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_24` | `always_inline` | `L692-L692` | `proof:1405-1405` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_25` | `always_inline` | `L692-L692` | `proof:1405-1405` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_23` | `always_inline` | `L692-L692` | `proof:1405-1405` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_24` | `always_inline` | `L692-L692` | `proof:1405-1405` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_26` | `always_inline` | `L693-L693` | `proof:1406-1406` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_27` | `always_inline` | `L693-L693` | `proof:1406-1406` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_25` | `always_inline` | `L693-L693` | `proof:1406-1406` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_26` | `always_inline` | `L693-L693` | `proof:1406-1406` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_27` | `always_inline` | `L693-L693` | `proof:1406-1406` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_28` | `always_inline` | `L694-L694` | `proof:1407-1407` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_29` | `always_inline` | `L694-L694` | `proof:1407-1407` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_30` | `always_inline` | `L694-L694` | `proof:1407-1407` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_28` | `always_inline` | `L694-L694` | `proof:1407-1407` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_29` | `always_inline` | `L694-L694` | `proof:1407-1407` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_31` | `always_inline` | `L695-L695` | `proof:1408-1408` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_30` | `always_inline` | `L695-L695` | `proof:1408-1408` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_31` | `always_inline` | `L695-L695` | `proof:1408-1408` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bw_lsb_step_u32` | `always_inline` | `L700-L703` | `proof:1413-1416` | `0` | `0` | `10` | `32` | `20` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`4,384,64`) |
| `bw_lsb_rev_step_u32` | `always_inline` | `L704-L708` | `proof:1417-1421` | `0` | `0` | `8` | `49` | `21` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`2,384,64`) |
| `bw_step1_free_u32` | `always_inline` | `L708-L710` | `proof:1421-1423` | `0` | `0` | `4` | `23` | `3` | `0` | `0` | `13` | `0/0` | `0/0` | `0` (`1,480,480`) |
| `bw_stream_init` | `always_inline` | `L710-L711` | `proof:1423-1424` | `0` | `0` | `2` | `4` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,416,480`) |
| `bitwave_lsb_exists_full` | `noinline` | `L711-L713` | `proof:1424-1426` | `1` | `0` | `0` | `0` | `0` | `1` | `1` | `1` | `0/0` | `0/0` | `1446` (`2,416,32`) |
| `extract_lsbeq_fiber` | `noinline` | `L713-L744` | `proof:1426-1457` | `22` | `9` | `14` | `81` | `12` | `7` | `12` | `29` | `4/5` | `5/7` | `2022` (`2,608,32`) |
| `find_rch_exact` | `noinline` | `L745-L785` | `proof:1458-1498` | `16` | `22` | `6` | `61` | `9` | `14` | `8` | `0` | `7/10` | `6/11` | `1446` (`2,288,96`) |
| `scan_ch_s0_all` | `noinline` | `L785-L830` | `proof:1498-1543` | `40` | `21` | `12` | `43` | `17` | `5` | `22` | `0` | `24/25` | `16/19` | `1350` (`2,384,32`) |
| `count_f7_v16` | `noinline` | `L830-L834` | `proof:1543-1547` | `1` | `0` | `0` | `0` | `0` | `4` | `0` | `0` | `9/9` | `0/0` | `483` (`1,96,160`) |
| `verify_phase1_core_r42` | `noinline` | `L835-L854` | `proof:1548-1567` | `93` | `35` | `30` | `33` | `44` | `4` | `0` | `2` | `4/170` | `0/74` | `867` (`1,160,288`) |
| `phase1_close_f14_survivor` | `noinline` | `L856-L900` | `proof:1569-1613` | `43` | `153` | `2` | `20` | `0` | `7` | `14` | `1` | `3/49` | `0/0` | `99` (`1,0,32`) |
| `pp_popcnt32` | `always_inline` | `L901-L901` | `proof:1614-1614` | `4` | `1` | `0` | `5` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,32,32`) |
| `pp_xs32` | `always_inline` | `L901-L901` | `proof:1614-1614` | `0` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`14,32,32`) |
| `pp_naf_wt32` | `noinline` | `L902-L906` | `proof:1615-1619` | `5` | `3` | `0` | `4` | `0` | `0` | `2` | `1` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_signed_from_mask` | `noinline` | `L906-L909` | `proof:1619-1622` | `2` | `1` | `0` | `2` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `972` (`4,64,32`) |
| `pp_hash` | `always_inline` | `L909-L909` | `proof:1622-1622` | `2` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,32,32`) |
| `pp_s0inv_ch` | `noinline` | `L909-L909` | `proof:1622-1622` | `1` | `0` | `0` | `2` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_x3_get` | `noinline` | `L909-L911` | `proof:1622-1624` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_y3_get` | `noinline` | `L911-L913` | `proof:1624-1626` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_enum_dg` | `noinline/rec` | `L914-L920` | `proof:1627-1633` | `6` | `0` | `1` | `3` | `1` | `5` | `1` | `0` | `0/0` | `0/0` | `2994` (`6,160,32`) |
| `pp_f14_exact_sat` | `noinline` | `L921-L934` | `proof:1634-1647` | `7` | `1` | `4` | `21` | `3` | `4` | `3` | `0` | `3/3` | `4/4` | `99` (`1,128,32`) |
| `pp_find_w14_wit` | `noinline` | `L935-L935` | `proof:1648-1648` | `8` | `1` | `5` | `24` | `4` | `6` | `4` | `0` | `6/6` | `4/4` | `1554` (`6,64,32`) |
| `pp_sm64` | `always_inline` | `L953-L957` | `proof:1666-1670` | `1` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`15,64,64`) |
| `pp_add_c` | `always_inline` | `L958-L964` | `proof:1671-1677` | `2` | `0` | `1` | `4` | `2` | `2` | `1` | `0` | `0/0` | `0/0` | `0` (`6,192,32`) |
| `pp_gadd64` | `always_inline` | `L965-L969` | `proof:1678-1682` | `1` | `1` | `1` | `2` | `0` | `1` | `1` | `1` | `0/0` | `0/0` | `0` (`6,64,32`) |
| `pp_prop0` | `always_inline` | `L970-L990` | `proof:1683-1703` | `16` | `4` | `3` | `27` | `15` | `6` | `18` | `0` | `0/0` | `0/0` | `0` (`6,384,32`) |
| `pp_solve_fv6_cube` | `noinline` | `L991-L1031` | `proof:1704-1744` | `16` | `1` | `3` | `18` | `11` | `3` | `13` | `5` | `12/12` | `6/13` | `5301` (`7,256,32`) |
| `pp_build_dp` | `always_inline` | `L1032-L1059` | `proof:1745-1772` | `11` | `1` | `6` | `16` | `12` | `21` | `7` | `4` | `1/2` | `2/2` | `0` (`2,128,64`) |
| `pp_ring_score_n` | `always_inline` | `L1061-L1075` | `proof:1774-1788` | `18` | `7` | `0` | `0` | `0` | `0` | `2` | `0` | `7/7` | `0/0` | `0` (`7,736,64`) |
| `pp_optimize_ring` | `noinline` | `L1076-L1174` | `proof:1789-1887` | `40` | `6` | `19` | `26` | `26` | `9` | `33` | `0` | `29/61` | `26/32` | `3` (`1,128,0`) |
| `pp_find_ds0_wit_exact` | `noinline` | `L1175-L1208` | `proof:1888-1921` | `12` | `1` | `3` | `14` | `6` | `4` | `10` | `1` | `10/10` | `6/13` | `99` (`1,64,32`) |
| `pp_pick_w6_6b` | `noinline` | `L1210-L1281` | `proof:1923-1994` | `30` | `1` | `3` | `22` | `11` | `9` | `20` | `7` | `15/15` | `6/13` | `3` (`1,64,0`) |
| `pp_derive_tsh_table` | `noinline` | `L1283-L1328` | `proof:1996-2041` | `57` | `9` | `1` | `19` | `3` | `7` | `34` | `2` | `25/25` | `34/34` | `3` (`1,0,0`) |
| `preprocess_derive_05fe_constants` | `noinline` | `L1329-L1469` | `proof:2042-2182` | `107` | `57` | `24` | `107` | `46` | `59` | `110` | `10` | `30/55` | `26/44` | `3` (`1,0,0`) |
| `bool_unpack_r42_outer_0` | `always_inline` | `L1470-L1470` | `proof:2183-2183` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,0,0`) |
| `bool_unpack_r42_outer_1` | `always_inline` | `L1471-L1471` | `proof:2184-2184` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_2` | `always_inline` | `L1472-L1472` | `proof:2185-2185` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_3` | `always_inline` | `L1473-L1473` | `proof:2186-2186` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_4` | `always_inline` | `L1474-L1474` | `proof:2187-2187` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_5` | `always_inline` | `L1475-L1475` | `proof:2188-2188` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_6` | `always_inline` | `L1476-L1476` | `proof:2189-2189` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_7` | `always_inline` | `L1477-L1477` | `proof:2190-2190` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_8` | `always_inline` | `L1478-L1478` | `proof:2191-2191` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_9` | `always_inline` | `L1479-L1479` | `proof:2192-2192` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `f13_leaf_v13` | `noinline` | `L1480-L1486` | `proof:2193-2199` | `1` | `2` | `0` | `0` | `2` | `0` | `1` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `_d3_f13_b0_init` | `always_inline` | `L1501-L1518` | `proof:2214-2231` | `0` | `0` | `26` | `32` | `10` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `_d3_run_f13_flat` | `always_inline` | `L1520-L1646` | `proof:2233-2359` | `5` | `0` | `10` | `5` | `0` | `0` | `5` | `5` | `0/0` | `0/0` | `0` (`6,32,0`) |
| `eq17_leaf_v13` | `always_inline` | `L1651-L1679` | `proof:2364-2392` | `5` | `34` | `2` | `13` | `1` | `1` | `0` | `1` | `0/10` | `0/0` | `0` (`1,0,0`) |
| `bool_add_b21` | `always_inline` | `L1684-L1684` | `proof:2397-2397` | `0` | `0` | `11` | `23` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_add_b25` | `always_inline` | `L1685-L1685` | `proof:2398-2398` | `0` | `0` | `7` | `15` | `7` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_w1_adv_00_r` | `always_inline` | `L1686-L1694` | `proof:2399-2407` | `0` | `0` | `21` | `35` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,896,32`) |
| `bool_w1_adv_10_r` | `always_inline` | `L1695-L1705` | `proof:2408-2418` | `0` | `0` | `33` | `33` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `bool_w1_adv_01_r` | `always_inline` | `L1706-L1719` | `proof:2419-2432` | `0` | `0` | `49` | `39` | `24` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1280,32`) |
| `bool_w1_adv_11_r` | `always_inline` | `L1720-L1733` | `proof:2433-2446` | `0` | `0` | `55` | `37` | `26` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1280,32`) |
| `bool_w1_gm12` | `always_inline` | `L1734-L1737` | `proof:2447-2450` | `0` | `0` | `12` | `11` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_w1_adv_ex1` | `always_inline` | `L1738-L1746` | `proof:2451-2459` | `0` | `0` | `33` | `37` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `opt_adv_00_r` | `always_inline` | `L1762-L1770` | `proof:2475-2483` | `0` | `0` | `20` | `36` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,896,32`) |
| `opt_adv_10_r` | `always_inline` | `L1771-L1781` | `proof:2484-2494` | `0` | `0` | `32` | `34` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1024,32`) |
| `opt_adv_01_r` | `always_inline` | `L1782-L1793` | `proof:2495-2506` | `0` | `0` | `38` | `32` | `24` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1152,32`) |
| `opt_adv_11_r` | `always_inline` | `L1794-L1805` | `proof:2507-2518` | `0` | `0` | `50` | `30` | `28` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1216,32`) |
| `opt_adv_ex1_gen` | `always_inline` | `L1810-L1819` | `proof:2523-2532` | `0` | `0` | `32` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `opt_adv_ex1_u16_0` | `always_inline` | `L1820-L1829` | `proof:2533-2542` | `0` | `0` | `20` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`12,992,32`) |
| `opt_adv_ex1_u16_1` | `always_inline` | `L1830-L1839` | `proof:2543-2552` | `0` | `0` | `20` | `34` | `26` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`12,992,32`) |
| `dfs_dw7z_05fe_1f38115e_flat` | `noinline` | `L1938-L2047` | `proof:2651-2760` | `24` | `10` | `1823` | `1655` | `260` | `21` | `23` | `10` | `0/0` | `0/0` | `3` (`1,32,0`) |
| `bool_eval_outer_r42` | `always_inline` | `L2069-L2077` | `proof:2782-2790` | `15` | `64` | `41` | `20` | `10` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `phase1_eval_outer` | `noinline` | `L2077-L2077` | `proof:2790-2790` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_subwindow` | `noinline` | `L2079-L2082` | `proof:2792-2795` | `2` | `0` | `0` | `0` | `8` | `0` | `8` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_window` | `noinline` | `L2084-L2087` | `proof:2797-2800` | `1` | `0` | `0` | `0` | `1` | `0` | `2` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `phase1_collect_routeB_cores` | `noinline` | `L2087-L2092` | `proof:2800-2805` | `2` | `0` | `0` | `1` | `1` | `2` | `3` | `1` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `bool_add_const32_k` | `always_inline` | `L2093-L2093` | `proof:2806-2806` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_s0_61` | `always_inline` | `L2093-L2093` | `proof:2806-2806` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_s1_54` | `always_inline` | `L2093-L2093` | `proof:2806-2806` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_ctz64` | `always_inline` | `L2094-L2102` | `proof:2807-2815` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `confirm_full_r42` | `noinline` | `L2103-L2152` | `proof:2816-2865` | `48` | `40` | `6` | `13` | `7` | `10` | `6` | `1` | `1/1` | `0/0` | `99` (`1,1312,32`) |
| `confirm_candidate_r42` | `noinline` | `L2153-L2163` | `proof:2866-2876` | `13` | `32` | `0` | `0` | `0` | `1` | `0` | `0` | `0/0` | `0/0` | `99` (`1,768,32`) |
| `r42_v2_r41_w6p_step` | `always_inline` | `L2164-L2194` | `proof:2877-2907` | `1` | `0` | `31` | `46` | `14` | `0` | `1` | `0` | `0/13` | `0/13` | `0` (`7,544,32`) |
| `r42_p2_m1_eval_q` | `always_inline` | `L2195-L2228` | `proof:2908-2941` | `1` | `2` | `0` | `6` | `0` | `8` | `1` | `0` | `0/0` | `0/0` | `0` (`1,576,32`) |
| `run_window_r42` | `noinline` | `L2229-L2249` | `proof:2942-2962` | `6` | `0` | `0` | `2` | `0` | `3` | `2` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `phase2_online_r42` | `noinline` | `L2250-L2260` | `proof:2963-2973` | `3` | `0` | `0` | `2` | `1` | `2` | `4` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `r42_dw7z_32br_attack` | `extern` | `L2261-L2267` | `proof:2974-2980` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,256,32`) |
| **TOTAL (203 fns)** | — | — | — | `1049` | `533` | `3734` | `3985` | `1763` | `244` | `379` | `117` | `197/499` | `141/287` | `27069` |

### Table SC-2: 64-Bit Integer Operation Split (Subset of Table SC-1)
| Function | Proof Anchor | `add64` | `sub64` | `xor64` | `and64` | `or64` | `eq64` | `cmp64` | `sel64` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r42_v2_lfsr5_tick` | `proof:967-976` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_p2_lfsr7_cap` | `proof:977-987` | `1` | `0` | `0` | `0` | `0` | `1` | `0` | `0` |
| `r42_v2_lin_xor_word` | `proof:1044-1052` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q5` | `proof:1053-1058` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q4` | `proof:1059-1064` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_flip_q3` | `proof:1065-1070` | `0` | `0` | `12` | `0` | `0` | `0` | `0` | `0` |
| `r42_v2_sflip_hit` | `proof:1080-1087` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` |
| `r42_v2_r16_step` | `proof:1115-1128` | `4` | `2` | `7` | `1` | `0` | `0` | `0` | `0` |
| `r42_v2_hoist_sh` | `proof:1160-1177` | `11` | `0` | `2` | `7` | `0` | `0` | `0` | `0` |
| `r42_v2_r16_init` | `proof:1178-1189` | `2` | `0` | `3` | `2` | `0` | `0` | `0` | `0` |
| `r42_v2_eval_lane` | `proof:1190-1269` | `26` | `0` | `2` | `2` | `4` | `0` | `0` | `0` |
| `sha256_round` | `proof:1338-1338` | `6` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `bool_turboshake128_1344` | `proof:1362-1365` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` |
| `turboshake128_block_1344` | `proof:1366-1367` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` |
| `bool_inc36` | `proof:1392-1392` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` |
| `bw_lsb_step_u32` | `proof:1413-1416` | `0` | `0` | `0` | `8` | `8` | `0` | `0` | `8` |
| `bw_lsb_rev_step_u32` | `proof:1417-1421` | `0` | `0` | `0` | `12` | `8` | `0` | `0` | `8` |
| `bw_step1_free_u32` | `proof:1421-1423` | `0` | `0` | `0` | `4` | `2` | `0` | `0` | `0` |
| `bitwave_lsb_exists_full` | `proof:1424-1426` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `extract_lsbeq_fiber` | `proof:1426-1457` | `1` | `0` | `1` | `6` | `3` | `1` | `0` | `0` |
| `find_rch_exact` | `proof:1458-1498` | `1` | `0` | `0` | `0` | `0` | `1` | `1` | `0` |
| `scan_ch_s0_all` | `proof:1498-1543` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `phase1_close_f14_survivor` | `proof:1569-1613` | `0` | `0` | `0` | `0` | `0` | `0` | `9` | `0` |
| `pp_sm64` | `proof:1666-1670` | `1` | `0` | `3` | `0` | `0` | `0` | `0` | `0` |
| `pp_add_c` | `proof:1671-1677` | `0` | `0` | `0` | `0` | `2` | `0` | `0` | `0` |
| `pp_gadd64` | `proof:1678-1682` | `0` | `0` | `1` | `2` | `0` | `1` | `0` | `1` |
| `pp_solve_fv6_cube` | `proof:1704-1744` | `0` | `0` | `1` | `3` | `1` | `0` | `0` | `2` |
| `pp_build_dp` | `proof:1745-1772` | `2` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `pp_ring_score_n` | `proof:1774-1788` | `5` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `pp_optimize_ring` | `proof:1789-1887` | `1` | `0` | `3` | `12` | `0` | `0` | `8` | `0` |
| `pp_find_ds0_wit_exact` | `proof:1888-1921` | `0` | `0` | `1` | `2` | `0` | `0` | `0` | `0` |
| `pp_pick_w6_6b` | `proof:1923-1994` | `0` | `0` | `1` | `3` | `1` | `0` | `0` | `0` |
| `pp_derive_tsh_table` | `proof:1996-2041` | `0` | `1` | `0` | `0` | `0` | `0` | `2` | `0` |
| `bool_unpack_r42_outer_0` | `proof:2183-2183` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_1` | `proof:2184-2184` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_2` | `proof:2185-2185` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_3` | `proof:2186-2186` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_4` | `proof:2187-2187` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_5` | `proof:2188-2188` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_6` | `proof:2189-2189` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_7` | `proof:2190-2190` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_8` | `proof:2191-2191` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_9` | `proof:2192-2192` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `f13_leaf_v13` | `proof:2193-2199` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `dfs_dw7z_05fe_1f38115e_flat` | `proof:2651-2760` | `0` | `0` | `0` | `0` | `40` | `0` | `0` | `0` |
| `phase1_run_subwindow` | `proof:2792-2795` | `1` | `0` | `0` | `0` | `0` | `0` | `3` | `0` |
| `phase1_run_window` | `proof:2797-2800` | `1` | `0` | `0` | `0` | `0` | `0` | `2` | `0` |
| `phase1_collect_routeB_cores` | `proof:2800-2805` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |
| `bool_ctz64` | `proof:2807-2815` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` |
| `phase2_online_r42` | `proof:2963-2973` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |

### Table SC-3: Addressed-Memory Array & Dynamic Subscript Domain Map
> *Fill index-to-256b-word mapping and lane-selection/write-mask circuit justification for every row with `ab >= 10` or packed sub-words before submitting.*
| Array | Scope | Type | Len | `ab` | `r` (dyn/const) | `w` (dyn/const) | Decl Anchor | Accessing Functions | Sample Dynamic Indices |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `g_pp_tsh_d7_0[288]` | `global` | `u32` (32b) | `288` | `9` | `2/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_d7_1[288]` | `global` | `u32` (32b) | `288` | `9` | `1/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_sh[288]` | `global` | `u32` (32b) | `288` | `9` | `4/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `phase1_close_f14_survivor`, `pp_derive_tsh_table` | `idx`, `sv.b01*9u+si`, `base` |
| `g_pp_tsh_w6[288]` | `global` | `u32` (32b) | `288` | `9` | `2/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_w7_0[288]` | `global` | `u32` (32b) | `288` | `9` | `1/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_tsh_w7_1[288]` | `global` | `u32` (32b) | `288` | `9` | `1/0` | `3/0` | `proof:751-751` | `count_f7_v16`, `pp_derive_tsh_table` | `idx`, `base`, `base+si` |
| `g_pp_x3_k[512]` | `global` | `u32` (32b) | `512` | `9` | `1/0` | `2/0` | `proof:716-716` | `pp_x3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_x3_v[512]` | `global` | `u16` (16b) | `512` | `9` | `3/0` | `2/0` | `proof:716-716` | `pp_x3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_x3[256]` | `global` | `u32` (32b) | `256` | `8` | `3/0` | `1/0` | `proof:716-716` | `preprocess_derive_05fe_constants` | `j` |
| `g_pp_y3_k[256]` | `global` | `u32` (32b) | `256` | `8` | `1/0` | `2/0` | `proof:716-716` | `pp_y3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_y3_v[256]` | `global` | `u16` (16b) | `256` | `8` | `3/0` | `2/0` | `proof:716-716` | `pp_y3_get`, `preprocess_derive_05fe_constants` | `sl`, `i` |
| `g_pp_y3[128]` | `global` | `u32` (32b) | `128` | `7` | `4/0` | `1/0` | `proof:716-716` | `preprocess_derive_05fe_constants` | `k` |
| `g_s3_dp[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:891-891` | `scan_ch_s0_all` | `idx`, `init_s`, `(b<<3u)|s` |
| `g_s3_valid[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:891-891` | `scan_ch_s0_all` | `idx`, `(11u<<3u)|s`, `((b+1u)<<3u)|ns` |
| `dp[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:1458-1458` | `find_rch_exact` | `i`, `i+1u` |
| `stk_a[33]` | `find_rch_exact` | `u32` (32b) | `33` | `6` | `1/1` | `1/1` | `proof:1458-1458` | `find_rch_exact` | `sp+1u`, `sp` |
| `stk_s[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `1/0` | `1/1` | `proof:1458-1458` | `find_rch_exact` | `sp`, `sp+1u` |
| `stk_w[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `1/0` | `2/1` | `proof:1458-1458` | `find_rch_exact` | `sp`, `sp+1u` |
| `val[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:1458-1458` | `find_rch_exact` | `i+1u`, `i`, `sp+1u` |
| `g_s3_stk_acc[64]` | `global` | `w256_u32_t` (256b) | `64` | `6` | `1/1` | `1/1` | `proof:891-891` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_st[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `1/1` | `proof:891-891` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_u[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `2/1` | `proof:891-891` | `scan_ch_s0_all` | `sp` |
| `cn[64]` | `pp_derive_tsh_table` | `u16` (16b) | `64` | `6` | `4/0` | `2/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `nv`, `j` |
| `cp[64]` | `pp_derive_tsh_table` | `u16` (16b) | `64` | `6` | `3/0` | `2/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `f`, `nv`, `j` |
| `vs[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `5/0` | `1/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `j`, `nv` |
| `wn[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `1/0` | `2/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `nv`, `j` |
| `wp[64]` | `pp_derive_tsh_table` | `u32` (32b) | `64` | `6` | `1/0` | `1/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `nv`, `j` |
| `stk_um[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_uv[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_zm[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | `sp` |
| `stk_zv[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | `sp` |
| `k6w[64]` | `pp_optimize_ring` | `u32` (32b) | `64` | `6` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `m` |
| `stk_um[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1923-1923` | `pp_pick_w6_6b` | `sp` |
| `stk_uv[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1923-1923` | `pp_pick_w6_6b` | `sp` |
| `stk_zm[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1923-1923` | `pp_pick_w6_6b` | `sp` |
| `stk_zv[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1923-1923` | `pp_pick_w6_6b` | `sp` |
| `stk_um[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1704-1704` | `pp_solve_fv6_cube` | `sp` |
| `stk_uv[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1704-1704` | `pp_solve_fv6_cube` | `sp` |
| `stk_zm[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1704-1704` | `pp_solve_fv6_cube` | `sp` |
| `stk_zv[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `1/0` | `1/1` | `proof:1704-1704` | `pp_solve_fv6_cube` | `sp` |
| `g_ext_reach[32]` | `global` | `w256_u64_t` (256b) | `32` | `5` | `1/0` | `1/1` | `proof:890-890` | `extract_lsbeq_fiber` | `b+1u`, `b` |
| `g_ext_stk_su[32]` | `global` | `w256_u8_t` (256b) | `32` | `5` | `1/0` | `2/1` | `proof:890-890` | `extract_lsbeq_fiber` | `sp` |
| `g_ext_valid[32]` | `global` | `w256_u64_t` (256b) | `32` | `5` | `1/1` | `1/0` | `proof:890-890` | `extract_lsbeq_fiber` | `b`, `sp+1u` |
| `g_pp_s0inv_rows[32]` | `global` | `u32` (32b) | `32` | `5` | `0/0` | `1/0` | `proof:724-724` | `preprocess_derive_05fe_constants` | `r` |
| `g_pp_wf_wit[32]` | `global` | `u32` (32b) | `32` | `5` | `3/0` | `1/0` | `proof:717-717` | `count_f7_v16`, `pp_derive_tsh_table`, `preprocess_derive_05fe_constants` | `b01`, `bi` |
| `g_r12_buf[32]` | `global` | `w256_u32_t` (256b) | `32` | `5` | `1/0` | `0/0` | `proof:887-887` | `phase1_close_f14_survivor` | `i12` |
| `d0[32]` | `pp_build_dp` | `u32` (32b) | `32` | `5` | `0/1` | `1/0` | `proof:1745-1745` | `pp_build_dp` | `st` |
| `piv[32]` | `pp_f14_exact_sat` | `u32` (32b) | `32` | `5` | `2/0` | `2/0` | `proof:1634-1634` | `pp_f14_exact_sat` | `b`, `pb` |
| `rhs[32]` | `pp_f14_exact_sat` | `u8` (8b) | `32` | `5` | `1/0` | `2/0` | `proof:1634-1634` | `pp_f14_exact_sat` | `b`, `pb` |
| `B[32]` | `pp_find_ds0_wit_exact` | `u64` (64b) | `32` | `5` | `6/0` | `2/0` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | `i`, `x`, `r` |
| `piv[32]` | `pp_find_w14_wit` | `u32` (32b) | `32` | `5` | `4/0` | `2/0` | `proof:1648-1648` | `pp_find_w14_wit` | `b`, `pb` |
| `rhs[32]` | `pp_find_w14_wit` | `u8` (8b) | `32` | `5` | `2/0` | `2/0` | `proof:1648-1648` | `pp_find_w14_wit` | `b`, `pb` |
| `B[32]` | `pp_pick_w6_6b` | `u64` (64b) | `32` | `5` | `8/0` | `2/0` | `proof:1923-1923` | `pp_pick_w6_6b` | `i`, `x`, `r` |
| `B[32]` | `pp_solve_fv6_cube` | `u64` (64b) | `32` | `5` | `8/0` | `2/0` | `proof:1704-1704` | `pp_solve_fv6_cube` | `i`, `x`, `r` |
| `aug_l[32]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `32` | `5` | `7/0` | `5/0` | `proof:2042-2042` | `preprocess_derive_05fe_constants` | `r`, `pv`, `c` |
| `aug_r[32]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `32` | `5` | `5/0` | `4/0` | `proof:2042-2042` | `preprocess_derive_05fe_constants` | `r`, `c`, `pv` |
| `K[19]` | `r42_v2_hoist_batch` | `u32` (32b) | `19` | `5` | `1/4` | `0/0` | `proof:1129-1129` | `r42_v2_hoist_batch` | `r` |
| `g_s3_chd[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:890-890` | `scan_ch_s0_all` | `b` |
| `g_s3_dw_hi[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:890-890` | `scan_ch_s0_all` | `b` |
| `g_s3_k_lo[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:890-890` | `scan_ch_s0_all` | `b` |
| `g_s3_s0L_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:890-890` | `scan_ch_s0_all` | `b` |
| `g_s3_s0R_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:891-891` | `scan_ch_s0_all` | `b` |
| `top_ca[16]` | `pp_optimize_ring` | `u32` (32b) | `16` | `4` | `1/0` | `2/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi`, `ti` |
| `top_ce[16]` | `pp_optimize_ring` | `u32` (32b) | `16` | `4` | `1/0` | `2/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi`, `ti` |
| `top_sc[16]` | `pp_optimize_ring` | `u64` (64b) | `16` | `4` | `3/0` | `2/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi` |
| `t_n0[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:2042-2042` | `preprocess_derive_05fe_constants` | `nt`, `z` |
| `t_n1[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:2042-2042` | `preprocess_derive_05fe_constants` | `nt`, `z` |
| `t_vals[16]` | `preprocess_derive_05fe_constants` | `u32` (32b) | `16` | `4` | `2/0` | `1/0` | `proof:2042-2042` | `preprocess_derive_05fe_constants` | `z`, `nt` |
| `g_pp_img[8]` | `global` | `u32` (32b) | `8` | `3` | `4/13` | `1/0` | `proof:716-716` | `preprocess_derive_05fe_constants` | `m`, `a`, `b` |
| `sc_sel[8]` | `pp_derive_tsh_table` | `u64` (64b) | `8` | `3` | `3/0` | `4/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `q`, `q-1u`, `pos` |
| `sel[8]` | `pp_derive_tsh_table` | `u32` (32b) | `8` | `3` | `4/0` | `4/0` | `proof:1996-1996` | `pp_derive_tsh_table` | `q`, `q-1u`, `pos` |
| `cA[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `4/0` | `0/0` | `proof:1789-1789` | `pp_optimize_ring` | `q` |
| `cE[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `4/0` | `0/0` | `proof:1789-1789` | `pp_optimize_ring` | `q` |
| `fin_ca[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `3/1` | `3/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi`, `fi` |
| `fin_ce[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `3/1` | `3/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi`, `fi` |
| `fin_sc[6]` | `pp_optimize_ring` | `u64` (64b) | `6` | `3` | `3/0` | `2/0` | `proof:1789-1789` | `pp_optimize_ring` | `i`, `wi` |
| `k6[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/0` | `3/0` | `proof:1789-1789` | `pp_optimize_ring` | `nk++`, `b` |
| `pm[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `0/12` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `i` |
| `vhi[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/0` | `0/0` | `proof:1789-1789` | `pp_optimize_ring` | `i` |
| `vlo[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `1/6` | `0/0` | `proof:1789-1789` | `pp_optimize_ring` | `i` |
| `HI[6]` | `pp_pick_w6_6b` | `u32` (32b) | `6` | `3` | `1/0` | `0/0` | `proof:1923-1923` | `pp_pick_w6_6b` | `s` |
| `LO[6]` | `pp_pick_w6_6b` | `u32` (32b) | `6` | `3` | `2/0` | `0/0` | `proof:1923-1923` | `pp_pick_w6_6b` | `s` |
| `g_pp_d13[4]` | `global` | `u32` (32b) | `4` | `2` | `5/10` | `0/4` | `proof:748-748` | `confirm_full_r42`, `eq17_leaf_v13`, `extract_lsbeq_fiber`, `phase1_close_f14_survivor` (+2) | `g_p1_d13_id`, `d13_id`, `di` |
| `g_pp_d13_imj0[4]` | `global` | `u32` (32b) | `4` | `2` | `1/4` | `0/4` | `proof:748-748` | `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_d13_imj1[4]` | `global` | `u32` (32b) | `4` | `2` | `1/2` | `0/4` | `proof:748-748` | `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_w18[4]` | `global` | `u32` (32b) | `4` | `2` | `3/0` | `1/0` | `proof:748-748` | `pp_optimize_ring`, `preprocess_derive_05fe_constants`, `verify_phase1_core_r42` | `d13_id`, `ci&3u`, `di` |
| `coh_salt[3]` | `pp_optimize_ring` | `u64` (64b) | `3` | `2` | `2/0` | `0/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci%3u` |
| `tA0[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `tAL14[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `tAL15[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `tE0[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `tEL14[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `tEL15[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `twh[4]` | `pp_optimize_ring` | `u32` (32b) | `4` | `2` | `0/0` | `1/0` | `proof:1789-1789` | `pp_optimize_ring` | `ci` |
| `g_r42_out_m0[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:893-893` | — | — |
| `g_r42_out_m1[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:893-893` | — | — |
| `uq[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `0/0` | `0/1` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | — |
| `zq[64]` | `pp_find_ds0_wit_exact` | `u32` (32b) | `64` | `6` | `0/0` | `0/2` | `proof:1888-1888` | `pp_find_ds0_wit_exact` | — |
| `uq[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `0/0` | `0/1` | `proof:1923-1923` | `pp_pick_w6_6b` | — |
| `zq[64]` | `pp_pick_w6_6b` | `u32` (32b) | `64` | `6` | `0/0` | `0/2` | `proof:1923-1923` | `pp_pick_w6_6b` | — |
| `uq[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `0/0` | `0/1` | `proof:1704-1704` | `pp_solve_fv6_cube` | — |
| `zq[64]` | `pp_solve_fv6_cube` | `u32` (32b) | `64` | `6` | `0/0` | `0/2` | `proof:1704-1704` | `pp_solve_fv6_cube` | — |
| `ML[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:1548-1548` | `verify_phase1_core_r42` | — |
| `MR[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:1548-1548` | `verify_phase1_core_r42` | — |
| `g_s3_union[16]` | `global` | `w256_u32_t` (256b) | `16` | `4` | `0/0` | `0/0` | `proof:887-887` | — | — |
| `WL[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/10` | `0/0` | `proof:1569-1569` | `phase1_close_f14_survivor` | — |
| `WR[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/3` | `0/0` | `proof:1569-1569` | `phase1_close_f14_survivor` | — |
| `g_pp_w14_t[8]` | `global` | `u32` (32b) | `8` | `3` | `0/6` | `0/6` | `proof:748-748` | `eq17_leaf_v13`, `preprocess_derive_05fe_constants` | — |
| `S6[8]` | `phase1_close_f14_survivor` | `u32` (32b) | `8` | `3` | `0/21` | `0/0` | `proof:1569-1569` | `phase1_close_f14_survivor` | — |
| `_wb[6]` | `phase1_close_f14_survivor` | `u32` (32b) | `6` | `3` | `0/6` | `0/0` | `proof:1569-1569` | `phase1_close_f14_survivor` | — |
| `_wv[6]` | `phase1_close_f14_survivor` | `u32` (32b) | `6` | `3` | `0/6` | `0/0` | `proof:1569-1569` | `phase1_close_f14_survivor` | — |
| `pv[6]` | `pp_optimize_ring` | `u32` (32b) | `6` | `3` | `0/12` | `0/6` | `proof:1789-1789` | `pp_optimize_ring` | — |
| `L[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/25` | `0/8` | `proof:1548-1548` | `verify_phase1_core_r42` | — |
| `R[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/11` | `0/8` | `proof:1548-1548` | `verify_phase1_core_r42` | — |

### Table SC-4: Target Compression Call-Site & Multiplicity Guard Audit
| Callee | Caller | In Loop? | Guard Before? | Return After? | Anchor | Snippet |
|---|---|---:|---:|---:|---:|---|
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:2859-2859` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:2859-2859` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `r42_p2_m1_eval_q` | `no` | `False` | `True` | `proof:2940-2940` | `state8_t cv1=compress42_reg(iv,b0);` |

## 5. Verbatim Standalone C99 Source (`r42_honest_05fe_v2.c`, SHA-256 `6a3d288e57fe2b50ce781fc8edb7116c4c4e3d81c738b5973e9c661bfab9057a`)

```c
/*r42_honest_05fe_v2.c: SHA-256 R=42 0x05fe0000 M=1 K=17 (nsh=9) honest Route-B v2 (tight DC-6 + LFSR-5 + K=5..21 P2, 128b b0) mem=20 adv=0*/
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
#define R42_NSH 9u
#define R42_TSH_LEN 288u
static u32 g_pp_tsh_sh[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w6[R42_TSH_LEN] __attribute__((aligned(32)));
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x00002000u
#define P1_SUB_BLKS 2097152ULL
#define P1_N_SUB 518814677073081140ULL
#define P1_SUB_CAP_Q_HI 167772160u
#define P1_SUB_CAP_Q 200244191u
#define P1_SUB_CAP_P15 53443551u
#define P1_SUB_CAP_P16 626439598u
#define P1_SUB_CAP_EX1 374781358u
#define P1_SUB_CAP_AHI 529023505u
#define P1_SUB_CAP_AEXG 217156708u
#define P1_SUB_CAP_ALO 570966545u
#define P1_SUB_CAP_B4 23001022u
#define P1_SUB_CAP_B19 33148532u
#define P1_SUB_CAP_B20 46002044u
#define P1_SUB_CAP_B23 46002044u
#define P1_SUB_CAP_B24 23001022u
#define P1_SUB_CAP_B10C 90651087u
#define P1_SUB_CAP_B10I 15694815u
#define P1_SUB_CAP_EQ17 34603008u
#define P1_SUB_CAP_D3_STEP 33825033u
#define P1_CAP_F14 534875639244191104ULL
#define P1_CAP_EQ12 1125899906842624ULL
#define P1_CAP_R11 1099511627776ULL
#define P1_OUT_CAP_R12 32u
#define P1_CAP_R10 67108864ULL
#define P1_CAP_S3 256ULL
#define P1_CAP_R8 2048ULL
#define P1_CAP_F7 16384ULL
#define R42_CAP_F6_S0_HI 69953180728ULL
#define R42_CAP_F6_S1_HI 35326356268ULL
#define R42_CAP_F6_S2_HI 17839809916ULL
#define R42_CAP_F6_S3_HI 9009104008ULL
#define R42_CAP_F6_S4_HI 4549597524ULL
#define R42_CAP_F6_S5_HI 2297546750ULL
#define P1_D_MAX_HOST 65536u
#define P1_OUT_CAP_HOST 4096u
#define P1_DFS_ITERS_HOST 4194304u
#define P1_FIBER_MASK 0xFFFFFFFFu
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#define R42_K_MACRO 4096u
#define R42_MAX_CORES 1u
#define R42_CAP_F67_MACRO 120000000u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_G1_MACRO 4u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 10413324785566ULL
#define R42_G_MACRO_HI 2959739ULL
#define R42_G_MACRO_LO 10962685891533941979ULL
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
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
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
static u32 g_c_W6_B0=0u,g_c_W6_B1=0u,g_c_W6_B2=0u,g_c_W6_B3=0u,g_c_W6_B4=0u,g_c_W6_B5=0u;
static u32 g_c_W6_V0=0u,g_c_W6_V1=0u,g_c_W6_V2=0u,g_c_W6_V3=0u,g_c_W6_V4=0u,g_c_W6_V5=0u;
static u32 g_p2_lf_f6_0=0u,g_p2_lf_f6_1=0u,g_p2_lf_f6_2=0u,g_p2_lf_f6_3=0u,g_p2_lf_f6_4=0u,g_p2_lf_f6_5=0u;
static u64 g_p2_hc_f6_0=0ULL,g_p2_hc_f6_1=0ULL,g_p2_hc_f6_2=0ULL,g_p2_hc_f6_3=0ULL,g_p2_hc_f6_4=0ULL,g_p2_hc_f6_5=0ULL;
#define g_r13_buf g_arena.p12.r13_buf
static u32 g_ncores=0u;static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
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
R42_V2_P1_AI void r42_v2_lfsr5_tick(u32 *lf, u32 *hi, u32 cap) {
    u32 x = *lf;
    u32 nx = ((x << 1u) & 0x1Fu) | (((x >> 4u) ^ (x >> 1u)) & 1u);
    *lf = nx;
    if (nx == 1u) {
        u32 h = (*hi) + 1u;
        *hi = h;
        if (h == cap) g_p1_dfs_go = 0u;
    }
}
R42_V2_P1_AI u32 r42_v2_p2_lfsr7_cap(u32 *lf, u64 *hi, u64 cap) {
    u32 x = *lf;
    u32 nx = ((x << 1u) & 0x7Fu) | (((x >> 6u) ^ (x >> 5u)) & 1u);
    *lf = nx;
    if (nx == 1u) {
        u64 h = (*hi) + 1ULL;
        *hi = h;
        if (h == cap) return 1u;
    }
    return 0u;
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
R42_V2_AI void r42_v2_eval_lane(
    const r42_v2_bh_t *bh, const r42_v2_sh_t *sh, const r42_v2_lin12_t *lq,
    u32 q_hi_shifted, u32 e17, u32 a17, r42_v2_r41_in_t *out) {
    u32 a16 = r42_v2_add_top3(sh->a16_0, q_hi_shifted), e16 = r42_v2_add_top3(sh->e16_0, q_hi_shifted);
    u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
    u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
    u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
    u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
    u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25 + bh->c25;
#if R42_V2_USE_CSA
#define _V2_RND(w_expr, kval) do { \
    u32 _hk = h + (kval), _sc1 = r42_v2_S1(e) + r42_v2_CH(e, f, g), _s, _co; \
    r42_v2_csa32(_hk, (w_expr), _sc1, &_s, &_co); \
    u32 _t1 = _s + _co; \
    u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b); \
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#else
#define _V2_RND(w_expr, kval) do { \
    u32 _t1 = (h + (kval)) + (w_expr) + r42_v2_S1(e) + r42_v2_CH(e, f, g); \
    u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b); \
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#endif
    { u32 _t1 = sh->c_r17_h + (w17 & R42_V2_M3_W17) + r42_v2_S1(e) + (g ^ (e & xef));
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    { u32 _t1 = sh->c_r18_h + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    { u32 _t1 = r42_v2_add_top3(sh->c_r19_h, q_hi_shifted) + (w19 & R42_V2_M3_W19) + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    { u32 _t1 = (h + 0x2de92c6fu) + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    _V2_RND(w21, 0x4a7484aau);
    { u32 _t1 = h + r42_v2_add_top3(sh->c_r22_h, q_hi_shifted) + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    _V2_RND(w23, 0x76f988dau);
    _V2_RND(w24, 0x983e5152u);
    _V2_RND(w25, 0xa831c66du);
    u32 w26 = sh->c26_h + (lq->s1w24 & R42_V2_M3_S1W24) + (w19 & R42_V2_M3_W19);
    _V2_RND(w26, 0xb00327c8u);
    u32 w27 = r42_v2_s1(w25) + sh->c27;
    _V2_RND(w27, 0xbf597fc7u);
    u32 w28 = r42_v2_s1(w26) + sh->c28_h + (w21 & R42_V2_M3_W21);
    _V2_RND(w28, 0xc6e00bf3u);
    u32 w29 = r42_v2_s1(w27) + r42_v2_add_top3(sh->c29_h, q_hi_shifted);
    _V2_RND(w29, 0xd5a79147u);
    u32 w30 = r42_v2_s1(w28) + sh->c30_h + (w23 & R42_V2_M3_W23) + (lq->s0w15 & R42_V2_M3_S0W15);
    _V2_RND(w30, 0x06ca6351u);
    u32 w31 = r42_v2_s1(w29) + sh->c31_h + ((w24 & R42_V2_M3_W24) | q_hi_shifted);
    _V2_RND(w31, 0x14292967u);
    u32 w32 = r42_v2_s1(w30) + w25 + lq->s0w17;
    _V2_RND(w32, 0x27b70a85u);
    u32 w33 = r42_v2_s1(w31) + w26 + w17;
    _V2_RND(w33, 0x2e1b2138u);
    u32 w34 = r42_v2_s1(w32) + w27 + lq->s0w19;
    _V2_RND(w34, 0x4d2c6dfcu);
    u32 w35 = r42_v2_s1(w33) + w28 + w19;
    _V2_RND(w35, 0x53380d13u);
    u32 w36 = r42_v2_s1(w34) + w29 + lq->s0w21;
    _V2_RND(w36, 0x650a7354u);
    u32 w37 = r42_v2_s1(w35) + w30 + lq->s0w15 + w21;
    _V2_RND(w37, 0x766a0abbu);
    u32 w38 = r42_v2_s1(w36) + w31 + lq->s0w23 + (sh->w15_0 | q_hi_shifted);
    _V2_RND(w38, 0x81c2c92eu);
    u32 w39 = r42_v2_s1(w37) + w32 + r42_v2_s0(w24) + w23;
    _V2_RND(w39, 0x92722c85u);
    u32 w40 = r42_v2_s1(w38) + w33 + r42_v2_s0(w25) + w24;
    _V2_RND(w40, 0xa2bfe8a1u);
#undef _V2_RND
    out->a = a; out->b = b; out->c = c; out->e = e; out->f = f; out->g = g; out->h = h;
    out->w39 = w39; out->w34 = w34; out->w26 = w26; out->w25 = w25;
    out->w15 = sh->w15_0 | q_hi_shifted;
    out->nb42 = ~a;
    out->xp = b ^ c; 
}
R42_V2_AI void r42_v2_eval_8lanes_t3(
    const r42_v2_bh_t *bh, const r42_v2_sh_t *sh, r42_v2_r41_in_t out[8]) {
    r42_v2_r16_st_t sq0 = r42_v2_r16_init(bh, sh);
    r42_v2_r16_st_t sq1 = r42_v2_r16_step(&sq0, 3u, bh->f15, bh->a15, bh->ef15_x, bh->ab15_x);
    r42_v2_r16_st_t sq2 = r42_v2_r16_step(&sq0, 4u, bh->f15, bh->a15, bh->ef15_x, bh->ab15_x);
    r42_v2_r16_st_t sq3 = r42_v2_r16_step(&sq2, 3u, bh->f15, bh->a15, bh->ef15_x, bh->ab15_x);
    u32 ef31 = (bh->ef15_x >> 31u) & 1u, ab31 = (bh->ab15_x >> 31u) & 1u;
    u32 e17_h, a17_h;
    r42_v2_lin12_t lq = sh->lin0;
    r42_v2_eval_lane(bh, sh, &lq, 0u << 29u, sq0.e17, sq0.a17, &out[0]);
    r42_v2_flip_q3(&lq);
    r42_v2_eval_lane(bh, sh, &lq, 1u << 29u, sq1.e17, sq1.a17, &out[1]);
    r42_v2_flip_q4(&lq);
    r42_v2_eval_lane(bh, sh, &lq, 3u << 29u, sq3.e17, sq3.a17, &out[3]);
    r42_v2_flip_q3(&lq);
    r42_v2_eval_lane(bh, sh, &lq, 2u << 29u, sq2.e17, sq2.a17, &out[2]);
    r42_v2_flip_q5(&lq);
    r42_v2_r16_k5(&sq2, ef31, ab31, &e17_h, &a17_h);
    r42_v2_eval_lane(bh, sh, &lq, 6u << 29u, e17_h, a17_h, &out[6]);
    r42_v2_flip_q3(&lq);
    r42_v2_r16_k5(&sq3, ef31, ab31, &e17_h, &a17_h);
    r42_v2_eval_lane(bh, sh, &lq, 7u << 29u, e17_h, a17_h, &out[7]);
    r42_v2_flip_q4(&lq);
    r42_v2_r16_k5(&sq1, ef31, ab31, &e17_h, &a17_h);
    r42_v2_eval_lane(bh, sh, &lq, 5u << 29u, e17_h, a17_h, &out[5]);
    r42_v2_flip_q3(&lq);
    r42_v2_r16_k5(&sq0, ef31, ab31, &e17_h, &a17_h);
    r42_v2_eval_lane(bh, sh, &lq, 4u << 29u, e17_h, a17_h, &out[4]);
}
#define _R42_V2_R41_BIT(i, OUT_VAR) do { \
    u32 _s1w = (s1w >> (i)) & 1u, _w34i = (w34 >> (i)) & 1u; \
    u32 _t1a = _s1w ^ _w34i, _w1a = _t1a ^ _cw1a; _cw1a = (_s1w & _w34i) | (_t1a & _cw1a); \
    u32 _s0w = (s0w >> (i)) & 1u, _w25i = (w25 >> (i)) & 1u; \
    u32 _t1b = _s0w ^ _w25i, _w1b = _t1b ^ _cw1b; _cw1b = (_s0w & _w25i) | (_t1b & _cw1b); \
    u32 _t41 = _w1a ^ _w1b, _w41 = _t41 ^ _cw41; _cw41 = (_w1a & _w1b) | (_t41 & _cw41); \
     \
    u32 _hi = (h >> (i)) & 1u, _ki = (0x12244cb2u >> (i)) & 1u; \
    u32 _thk = _hi ^ _ki, _hk = _thk ^ _chk; _chk = (_hi & _ki) | (_thk & _chk); \
    u32 _ta = _hk ^ _w41, _t1a_s = _ta ^ _ct1a; _ct1a = (_hk & _w41) | (_ta & _ct1a); \
    u32 _se = (S1e >> (i)) & 1u, _chi = (ch >> (i)) & 1u; \
    u32 _ts = _se ^ _chi, _sc = _ts ^ _csc; _csc = (_se & _chi) | (_ts & _csc); \
    u32 _t1x = _t1a_s ^ _sc, _t1 = _t1x ^ _ct1; _ct1 = (_t1a_s & _sc) | (_t1x & _ct1); \
    u32 _ai = (a >> (i)) & 1u, _bi = (b >> (i)) & 1u, _xpi = (xp >> (i)) & 1u; \
    u32 _mj = _bi ^ ((_ai ^ _bi) & _xpi); \
    u32 _sa = (S0a >> (i)) & 1u, _t2x = _sa ^ _mj, _t2 = _t2x ^ _ct2; _ct2 = (_sa & _mj) | (_t2x & _ct2); \
    u32 _ax = _t1 ^ _t2, _a42i = _ax ^ _ca; _ca = (_t1 & _t2) | (_ax & _ca); \
    (OUT_VAR) |= _a42i << (i); \
} while (0)
#define _R42_V2_R41_PACK_C() \
    (_cw1a | (_cw1b << 1u) | (_cw41 << 2u) | (_chk << 3u) | (_ct1a << 4u) | (_csc << 5u) | (_ct1 << 6u) | (_ct2 << 7u) | (_ca << 8u))
#define _R42_V2_R41_UNPACK_C(cv) \
    u32 _cw1a = (cv) & 1u, _cw1b = ((cv)>>1u)&1u, _cw41 = ((cv)>>2u)&1u, _chk = ((cv)>>3u)&1u; \
    u32 _ct1a = ((cv)>>4u)&1u, _csc = ((cv)>>5u)&1u, _ct1 = ((cv)>>6u)&1u, _ct2 = ((cv)>>7u)&1u, _ca = ((cv)>>8u)&1u;
R42_V2_AI u32 r42_v2_r41_slice_xp(const r42_v2_r41_in_t *in, u32 lo, u32 hi, u32 cin, u32 *cout) {
    u32 a = in->a, b = in->b, e = in->e, f = in->f, g = in->g, h = in->h, xp = in->xp;
    u32 w34 = in->w34, w25 = in->w25;
    u32 s1w = r42_v2_s1(in->w39), s0w = r42_v2_s0(in->w26);
    u32 S1e = r42_v2_S1(e), S0a = r42_v2_S0(a), ch = r42_v2_CH(e, f, g);
    _R42_V2_R41_UNPACK_C(cin)
    u32 out = 0u;
    for (u32 i = lo; i < hi; i++) { _R42_V2_R41_BIT(i, out); }
    if (cout) *cout = _R42_V2_R41_PACK_C();
    return out;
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
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+R42_DW12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,R42_DW12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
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
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;u8 dp[33] __attribute__((aligned(32))),val[33] __attribute__((aligned(32))),stk_s[33] __attribute__((aligned(32))),stk_w[33] __attribute__((aligned(32)));u32 stk_a[33] __attribute__((aligned(32)));dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}dp[i+1u]=(u8)nxt;
if(nxt==0u)return res;
}val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}
}}}val[i]=(u8)v;}
if(val[0]==0u)return res;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI){res.cap_hit=1u;return res;}
g_win_rch_lo++;
if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w;return res;}
if(sp==0u)return res;
sp--;continue;}u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return res;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){
stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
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
if(d7==g_pp_tsh_d7_0[idx]){res.ok=1u;res.wit=g_pp_tsh_w7_0[idx];res.card=g_pp_tsh_w6[idx];res.m_fix=g_pp_tsh_sh[idx];return res;}
if(d7==g_pp_tsh_d7_1[idx]){res.ok=1u;res.wit=g_pp_tsh_w7_1[idx];res.card=g_pp_tsh_w6[idx];res.m_fix=g_pp_tsh_sh[idx];return res;}
return res;}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 d7_v,u32 sh_v){u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=(0u-d15_b)-sh_v;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8] __attribute__((aligned(32))),R[8] __attribute__((aligned(32)));L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,R42_W17_L,R42_W17_L+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29] __attribute__((aligned(32))),MR[29] __attribute__((aligned(32)));ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=((WR[6]-WL[6])^d6_b)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],d7_v)-sh_v)&P1_FIBER_MASK;sbad|=((WR[7]-WL[7])^d7_v)&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE void pp_pick_w6_6b(u32 d, u32 T, u32 out_b[6], u32 out_v[6]);
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-R42_DW12,CE8_L-T1_8_L,CE8_R-R42_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+R42_DW12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
for(u32 si=0u;si<R42_NSH&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;si++){
u32 sh_b=g_pp_tsh_sh[sv.b01*R42_NSH+si],d6_b=(0u-d15_b)-sh_b;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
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
u32 w6=f7.card,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8] __attribute__((aligned(32)))={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,dW7,sh_b);
if(!vc.ok)continue;
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));
g_c_C7B=c7_base;g_c_C6B=c6_base+(a5&a4);g_c_CGIV=cg_iv;g_c_M54X=a5^a4;g_c_CH54B=~(S6[4]&S6[5]);g_c_CH54X=~S6[4];
g_c_S6_0=S6[0];g_c_S6_1=S6[1];g_c_S6_2=S6[2];g_c_S6_3=S6[3];g_c_S6_4=S6[4];g_c_S6_5=S6[5];g_c_S6_6=S6[6];g_c_S6_7=S6[7];
g_c_WL_6=WL[6];g_c_WL_7=WL[7];g_c_WL_8=WL[8];g_c_WL_9=WL[9];g_c_WL_10=WL[10];g_c_WL_11=WL[11];g_c_WL_12=WL[12];g_c_WL_13=WL[13];g_c_WL_14=WL[14];g_c_WL_15=WL[15];g_c_W16=sv.w16;
g_c_WR_8=WR[8];g_c_WR_9=WR[9];g_c_WR_10=WR[10];
g_c_L17_0=vc.L17[0];g_c_L17_1=vc.L17[1];g_c_L17_2=vc.L17[2];g_c_L17_3=vc.L17[3];g_c_L17_4=vc.L17[4];g_c_L17_5=vc.L17[5];g_c_L17_6=vc.L17[6];g_c_L17_7=vc.L17[7];
g_c_B01=sv.b01;g_c_D13_ID=d13_id;g_c_D7=dW7;g_c_D6=d6_b;g_c_SH=sh_b;{u32 _wb[6],_wv[6];pp_pick_w6_6b(d6_b,R42_NEG_DW14,_wb,_wv);g_c_W6_B0=_wb[0];g_c_W6_B1=_wb[1];g_c_W6_B2=_wb[2];g_c_W6_B3=_wb[3];g_c_W6_B4=_wb[4];g_c_W6_B5=_wb[5];g_c_W6_V0=_wv[0];g_c_W6_V1=_wv[1];g_c_W6_V2=_wv[2];g_c_W6_V3=_wv[3];g_c_W6_V4=_wv[4];g_c_W6_V5=_wv[5];}g_ncores=1u;g_p1_win_done=1u;return 1u;}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo;static u32 g_p1_q_hi;
static u32 g_win_eq17;static u32 g_p1_lf_q,g_p1_lf_p15,g_p1_lf_p16,g_p1_lf_ex1,g_p1_lf_ahi,g_p1_lf_aexg,g_p1_lf_alo;static u32 g_p1_lf_b4,g_p1_lf_b19,g_p1_lf_b20,g_p1_lf_b23,g_p1_lf_b24,g_p1_lf_b10c,g_p1_lf_b10i,g_p1_lf_d3s;static u32 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_ahi,g_p1_hc_aexg,g_p1_hc_alo;static u32 g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24,g_p1_hc_b10c,g_p1_hc_b10i,g_p1_hc_d3s;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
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
ALWAYS_INLINE u64 pp_build_dp(u32 caL,u32 ceL,u32 me,u32 ve){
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
if(b==31u)f=w31;else if(b==24u)f=s0v^w31;else if(b==14u||b==20u||b==29u)f=s1v^w31^1u;else if(b==8u)f=s2v^w31;else if(b==27u)f=s2v^w31^1u;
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
g11+=pp_build_dp(caL,ceL,me11,ve11);
g12+=pp_build_dp(caL,ceL,me12,ve12);}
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

LOCAL_NOINLINE void pp_pick_w6_6b(u32 d, u32 T, u32 out_b[6], u32 out_v[6]) {
    u32 stk_zv[64] __attribute__((aligned(32))), stk_zm[64] __attribute__((aligned(32)));
    u32 stk_uv[64] __attribute__((aligned(32))), stk_um[64] __attribute__((aligned(32)));
    u32 zq[64] __attribute__((aligned(32))), uq[64] __attribute__((aligned(32)));
    u32 dd = d ^ (d << 1u), dt = T ^ (T << 1u);
    u32 iz = d & 1u, im = 1u, iu = T & 1u, inm = 1u;
    zq[0] = 0u; uq[0] = 0u;
    for (u32 s = 0u; s < 6u; s++) { out_b[s] = (s==0u?4u:(s==1u?7u:(s==2u?14u:(s==3u?18u:(s==4u?19u:20u))))); out_v[s] = 0u; }
    if (!pp_prop0(dd, dt, &iz, &im, &iu, &inm, zq, 1u, uq, 1u)) return;
    stk_zv[0] = iz; stk_zm[0] = im; stk_uv[0] = iu; stk_um[0] = inm;
    u32 sp = 1u, nc = 0u;
    /* Store up to 512 cosets in g_pp_ht_k (fm), g_pp_ht_ab (fv), g_pp_ht_ab+512 (sz) — unused during Phase 1! */
    for (u32 node = 0u; node < PP_DS0_MAX_NODES && sp > 0u && nc < 512u; node++) {
        sp--; u32 cz = stk_zv[sp], cm = stk_zm[sp], cu = stk_uv[sp], cum = stk_um[sp];
        if (cm == 0xffffffffu) {
            if (cum != 0xffffffffu) continue;
            u32 mw = 0u, vw = 0u, mg = 0u, vg = 0u;
            if (!pp_add_c(d, cz, &mw, &vw) || !pp_add_c(T, s0(cz), &mg, &vg)) continue;
            u64 B[32] __attribute__((aligned(32))); for (u32 i = 0u; i < 32u; i++) B[i] = 0ULL;
            u32 ok = 1u;
            for (u32 i = 0u; i < 32u && ok; i++) if ((mw >> i) & 1u) ok = pp_gadd64(B, (1ULL << i) | ((u64)((vw >> i) & 1u) << 32u));
            for (u32 i = 0u; i < 32u && ok; i++) if ((mg >> i) & 1u) ok = pp_gadd64(B, (u64)g_pp_ht_ab[4096u + i] | ((u64)((vg >> i) & 1u) << 32u));
            if (!ok) continue;
            for (u32 x = 0u; x < 32u; x++) if (B[x]) for (u32 r = x + 1u; r < 32u; r++) if ((B[r] >> x) & 1ULL) B[r] ^= B[x];
            u32 base = 0u, free_m = 0u, dim = 0u;
            for (u32 x = 0u; x < 32u; x++) {
                if (B[x]) { if ((B[x] >> 32u) & 1ULL) base |= 1u << x; }
                else { u32 v = 1u << x; for (u32 p = 0u; p < 32u; p++) if (B[p] && ((B[p] >> x) & 1ULL)) v |= 1u << p; free_m |= v; dim++; }
            }
            u32 fmi = ~free_m;
            g_pp_ht_k[nc] = fmi;
            g_pp_ht_ab[nc] = base & fmi;
            g_pp_ht_ab[512u + nc] = (dim < 26u) ? (1u << (dim + 6u)) : 0xffffffffu;
            nc++;
            continue;
        }
        u32 pk = 0u, rem = ~cm; while ((rem & 1u) == 0u) { rem >>= 1u; pk++; }
        u32 bt = 1u << pk;
        for (u32 br = 0u; br < 2u; br++) {
            u32 nz = br ? (cz | bt) : cz, nm = cm | bt, nu = cu, num = cum;
            zq[0] = pk;
            if (pp_prop0(dd, dt, &nz, &nm, &nu, &num, zq, 1u, uq, 0u) && sp < 64u) {
                stk_zv[sp] = nz; stk_zm[sp] = nm; stk_uv[sp] = nu; stk_um[sp] = num; sp++;
            }
        }
    }
    static const u32 LO[6] = {0u, 5u, 8u, 15u, 19u, 20u};
    static const u32 HI[6] = {4u, 7u, 14u, 18u, 19u, 20u};
    /* Coset weights are already scaled by 2^6 above (exact integer halving per free bit)! */
    for (u32 s = 0u; s < 6u; s++) {
        u32 best_b = LO[s], best_v = 0u, best_sz = 0u, has = 0u;
        for (u32 b = LO[s]; b <= HI[s]; b++) {
            u32 mk = 1u << b, c0 = 0u, c1 = 0u;
            for (u32 i = 0u; i < nc; i++) {
                u32 sz = g_pp_ht_ab[512u + i];
                if (!sz) continue;
                if (g_pp_ht_k[i] & mk) { if (g_pp_ht_ab[i] & mk) c1 += sz; else c0 += sz; }
                else { c0 += sz >> 1u; c1 += sz >> 1u; }
            }
            if (!has || c0 > best_sz) { best_sz = c0; best_b = b; best_v = 0u; has = 1u; }
            if (c1 > best_sz) { best_sz = c1; best_b = b; best_v = 1u; }
        }
        out_b[s] = best_b; out_v[s] = best_v;
        u32 mk = 1u << best_b;
        for (u32 i = 0u; i < nc; i++) {
            u32 sz = g_pp_ht_ab[512u + i];
            if (!sz) continue;
            if (g_pp_ht_k[i] & mk) { if (((g_pp_ht_ab[i] >> best_b) & 1u) != best_v) g_pp_ht_ab[512u + i] = 0u; }
            else { g_pp_ht_k[i] |= mk; g_pp_ht_ab[i] = (g_pp_ht_ab[i] & ~mk) | (best_v << best_b); g_pp_ht_ab[512u + i] = sz >> 1u; }
        }
    }
}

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
if(cp[j]>=64u&&cn[j]>=64u){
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
u32 sel[8] __attribute__((aligned(32)));u64 sc_sel[8] __attribute__((aligned(32)));
for(u32 q=0u;q<8u;q++){sel[q]=np;sc_sel[q]=0ULL;}
for(u32 i=0u;i<np;i++){
u32 shv=g_pp_ht_k[i],d6=(0u-d15)-shv,fm=0u,fv=0u,c6=0u;
if(!pp_solve_fv6_cube(d6,neg4,&fm,&fv,&c6)||c6==0u)continue;
u64 sc=(u64)c6*(u64)g_pp_ht_ab[1024u+i];
u32 dup=0u;
for(u32 q=0u;q<8u;q++){if(sel[q]<np&&g_pp_ht_k[sel[q]]==shv){dup=1u;if(sc>sc_sel[q]){sel[q]=i;sc_sel[q]=sc;}break;}}
if(dup)continue;
u32 pos=8u;for(u32 q=0u;q<8u;q++){if(sc>sc_sel[q]){pos=q;break;}}
if(pos<8u){for(u32 q=7u;q>pos;q--){sel[q]=sel[q-1u];sc_sel[q]=sc_sel[q-1u];}sel[pos]=i;sc_sel[pos]=sc;}}
for(u32 q=0u;q<8u;q++){
u32 si=q+1u,idx=sel[q];
if(idx<np){g_pp_tsh_sh[base+si]=g_pp_ht_k[idx];g_pp_tsh_d7_0[base+si]=g_pp_ht_ab[idx];g_pp_tsh_d7_1[base+si]=g_pp_ht_ab[512u+idx];g_pp_tsh_w7_0[base+si]=g_pp_ht_ab[1536u+idx];g_pp_tsh_w7_1[base+si]=g_pp_ht_ab[2048u+idx];}
else{g_pp_tsh_sh[base+si]=0u;g_pp_tsh_d7_0[base+si]=0u;g_pp_tsh_d7_1[base+si]=0u;g_pp_tsh_w7_0[base+si]=0u;g_pp_tsh_w7_1[base+si]=0u;}}}
for(u32 bi=0u;bi<32u;bi++){
u32 base=bi*R42_NSH,_fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;
u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);
for(u32 q=0u;q<8u;q++){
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
g_p1_n_f14++;turboshake128_block_1344();g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;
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
#define _D3_SG() do{if(!g_p1_dfs_go)return;r42_v2_lfsr5_tick(&g_p1_lf_d3s,&g_p1_hc_d3s,P1_SUB_CAP_D3_STEP);}while(0)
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
if(!g_p1_dfs_go || g_win_eq17 == P1_SUB_CAP_EQ17){g_p1_dfs_go=0u;return;}
u32 cw15 = g_leaf_w15,cw16 = g_leaf_w16;
g_win_eq17++;
u32 EL12 = g_p1_o.cEL12 - cw16,ER12 = g_p1_o.cER12 - cw16;
u32 AL8 = g_p1_o.cAL8 - cw16,AR8 = g_p1_o.cAR8 - cw16;
u32 _f_l =(g_p1_b01 >> 4u)& 1u;
u32 _db_l =(_f_l ? g_pp_d15_diff : 0u)+(((g_p1_b01 >> 3u)& 1u)<< 25u)+(((g_p1_b01 >> 2u)& 1u)<< 23u)
+(((g_p1_b01 >> 1u)& 1u)<< 21u)+((g_p1_b01 & 1u)<< 19u);
u32 EL11_b = g_p1_o.EL11_cL -(g_p1_o.ne14L & EL12),ER11_b =(g_p1_o.EL11_cR - _db_l)-(g_p1_o.ne14R & ER12);
u32 T1_11_L =(0u - g_p1_o.bA7L)-(g_p1_o.a109xL & AL8),T1_11_R =(0u - g_p1_o.bA7R)-(g_p1_o.a109xR & AR8);
u32 EL11 = EL11_b - cw15,ER11 = ER11_b - cw15;
u32 AL7 = EL11 - T1_11_L,AR7 = ER11 - T1_11_R;
u32 T1_10_L = g_out_T1_10_Lb - MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R = g_out_T1_10_Rb - MAJ(g_p1_o.AR9,AR8,AR7);
u32 CE10_L = g_out_CE10_Lb - CH(g_p1_o.EL13,EL12,EL11),CE10_R = g_out_CE10_Rb - CH(g_p1_o.ER13,ER12,ER11);
u32 _rhs14_base =((g_p1_o.AR9 - g_p1_o.AL9)-(bool_S0_64(AR8)- bool_S0_64(AL8)))
-((g_out_T1_13_R - g_out_T1_13_L)-(bool_S1_64(ER12)- bool_S1_64(EL12)));
g_f14_ca1 = CE10_R - T1_10_R - R42_DW14;g_f14_ca2 = CE10_L - T1_10_L;
g_f14_ce1 = CE10_R - R42_DW14;g_f14_ce2 = CE10_L;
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
ALWAYS_INLINE u32 bool_w1_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_gm12(u32 cw15,u32 b01){
u32 b0=b01&1u,b1=(b01>>1u)&1u,g0=(cw15>>13u)&1u,g1=(cw15>>16u)&1u,g2=(cw15>>17u)&1u,g3=((cw15>>27u)^(cw15>>10u))&1u;
u32 sel=b0^g3,v5c=g1^(g2&(g1^(g0^1u))),f=b0&(b1^1u),valt=((g0^g2)^1u)|(g2&((g1&(f^1u))^1u));
return v5c^(sel&(v5c^valt));}
ALWAYS_INLINE u32 bool_w1_adv_ex1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
#define R42_P4_CNT_B16 1
#define R42_P4_B16_HOOK() do { if (g_p1_dfs_go) { g_p1_q_lo = ((g_p1_q_lo << 1u) & 0xEu) | (((g_p1_q_lo >> 3u) ^ (g_p1_q_lo >> 2u)) & 1u); if (g_p1_q_lo == 1u) { g_p1_q_hi = g_p1_q_hi + 1u; if (g_p1_q_hi == P1_SUB_CAP_Q_HI) g_p1_dfs_go = 0u; } } } while (0)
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
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_q,&g_p1_hc_q,P1_SUB_CAP_Q);u32 cs = _cs_in;(void)cs;_P4_SQ(g_p4_q);_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_db16=((_dmR^_dmL)^_dcR)^_dcL,_b10=_bok00^_db16,_b11=_b01^_db16;\
if(_bok00 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a00);_m##tag|=1u;_pk##tag|=(u64)_P4_ADV00();}\
if(_b01 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a10);_m##tag|=2u;_pk##tag|=((u64)_P4_ADV10())<<14u;}\
if(_b10 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);_m##tag|=4u;_pk##tag|=((u64)_P4_ADV01(_dmR,_dmL,_dcR,_dcL))<<28u;}\
if(_b11 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a11);_m##tag|=8u;_pk##tag|=((u64)_P4_ADV11(_dmR,_dmL))<<42u;}}\
for(u32 _k##tag=0u;_k##tag<4u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(u32)((_pk##tag>>(_k##tag*14u))&0x3FFFu);\
u32 _v15##tag=_k##tag&1u,_v16##tag=(_k##tag>>1u)&1u;\
u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b)),_nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_Q_CLOSE() } } }
#define _P4_P16_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_w16z##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_p16);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,0u);\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_b10=_bok00^(((_dmR^_dmL)^_dcR)^_dcL);\
if(_bok00 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(_v15f##tag);}\
if(_b10 && g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);\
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
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v2_lfsr5_tick(&g_p1_lf_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v2_lfsr5_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,_v16f##tag);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_m##tag|=1u;_pk##tag|=_P4_ADVEX(0u,_v16f##tag);}\
if((_almv##tag&2u)&&_b01&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u,_v16f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_P15_CLOSE() } } }
#define _P4_P15_U0_OPEN(tag, b, elr_w, rh_w, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v2_lfsr5_tick(&g_p1_lf_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v2_lfsr5_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(0u);}\
if((_almv##tag&2u)&&_b01&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_EX1_OPEN(tag, b, elr_w, rh_w, v15_e, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e),_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,_v16f##tag);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX(_v15f##tag,_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U15_OPEN(tag, b, elr_w, rh_w, u15c, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),(u15c)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),(u15c),_v16f##tag);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U15_##u15c(_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U1_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=(w16_in)|(1u<<(b));\
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,1u);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U1(_v15f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_CLOSE() } }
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
u32 _elf = _el0,_rhf = _rh0;if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);u32 _dlf = _fam ? (g_pp_d15_diff >> 8u) : 0u;_elf = (_el0 & 0xFFu) | (((_el0 >> 8u) - _dlf) << 8u);_rhf = (_rh0 & 0xFFu) | (((_rh0 >> 8u) - _dlf) << 8u);}
_P4_Q_OPEN(5,5u,_elf,_rhf,_nw154,_nw164)
u32 _u1 = _v155 ^ 1u;
_P4_Q_OPEN(6,6u,_elf,_rhf,_nw155,_nw165)
_P4_P16_OPEN(7,7u,_elf,_rhf,_fam,_nw156,_nw166)
_P4_P16_OPEN(8,8u,_elf,_rhf,_fam ^ 1u,_nw157,_nw167)
_P4_P16_OPEN(9,9u,_elf,_rhf,_fam,_nw158,_nw168)
{u16 _dk=(u16)(_cs_in|(_fam<<14u)|(_u3<<15u));u32 _dh=0u,_ht21=0u;
if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b10c,&g_p1_hc_b10c,P1_SUB_CAP_B10C);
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
_P4_Q_OPEN(12,12u,_elf,_rhf,_nw1511,_nw1611)
_P4_P16_OPEN(13,13u,_elf,_rhf,_v1512,_nw1512,_nw1612)
u32 _b13f = _v1512 ^ _fam;
_P4_EX1_OPEN(14,14u,_elf,_rhf,_fam,(((_nw1613 >> 10u)& 1u)^ _fam ^ 1u),_nw1513,_nw1613)
_P4_P16_OPEN(15,15u,_elf,_rhf,_fam ^ 1u,_nw1514,_nw1614)
#if R42_P4_CNT_B16
R42_P4_B16_HOOK();
#endif
_P4_SQ(g_p4_b16);
_P4_EX1_OPEN(16,16u,_elf,_rhf,_fam,(((_nw1615 >> 12u)& 1u)^ _fam),_nw1515,_nw1615)
_P4_EX1_U1_OPEN(17,17u,_elf,_rhf,(_fam ^ 1u),_nw1516,_nw1616)
_P4_P16_OPEN(18,18u,_elf,_rhf,(_u3 ^ 1u),_nw1517,_nw1617)
u32 _el3_ = _elf,_rh3_ = _rhf;if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b19,&g_p1_hc_b19,P1_SUB_CAP_B19);_el3_ = _elf -(_u3 ?(1u << 19u): 0u);_rh3_ = _rhf -(_u3 ?(1u << 19u): 0u);}
_P4_EX1_U15_OPEN(19,19u,_el3_,_rh3_,1,((_nw1618 >> 10u)& 1u),_nw1518,_nw1618)
_P4_Q_OPEN(20,20u,_el3_,_rh3_,_nw1519,_nw1619)
u32 _u2 = _v1520 ^ 1u;
u32 _ui2 = _u3 |(_u2 << 1u);
u32 _el32_ = _el3_,_rh32_ = _rh3_;if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b20,&g_p1_hc_b20,P1_SUB_CAP_B20);_el32_ = _el3_ -(_u2 ?(1u << 21u): 0u);_rh32_ = _rh3_ -(_u2 ?(1u << 21u): 0u);}
_ht21=1u;
_P4_P15_OPEN(21,21u,_el32_,_rh32_,((_nw1620 & 1u)^ 1u ^ _fam),3u,_nw1520,_nw1620)
u32 _u0 =(((_nw1521 >> 12u)& 1u)^ _v1521 ^ _u1 ^ _fam ^ 1u);
_P4_P16_OPEN(22,22u,_el32_,_rh32_,(_u1 ^ 1u),_nw1521,_nw1621)
u32 _ui3 = _ui2 |(_u1 << 2u);
u32 _el321_ = _el32_,_rh321_ = _rh32_;if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b23,&g_p1_hc_b23,P1_SUB_CAP_B23);_el321_ = _el32_ -(_u1 ?(1u << 23u): 0u);_rh321_ = _rh32_ -(_u1 ?(1u << 23u): 0u);}
_P4_EX1_OPEN(23,23u,_el321_,_rh321_,(((_nw1522 >> 12u)& 1u)^ 1u ^ _fam),(((_nw1622 >> 6u)& 1u)^ _u2),_nw1522,_nw1622)
_P4_P16_OPEN(24,24u,_el321_,_rh321_,(_u0 ^ 1u),_nw1523,_nw1623)
u32 _ui = _ui3 |(_u0 << 3u);
u32 _elfu = _el321_,_rhfu = _rh321_;if(g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b24,&g_p1_hc_b24,P1_SUB_CAP_B24);_elfu = _el321_ -(_u0 ?(1u << 25u): 0u);_rhfu = _rh321_ -(_u0 ?(1u << 25u): 0u);}
_P4_EX1_U1_OPEN(25,25u,_elfu,_rhfu,(((_nw1524 >> 10u)& 1u)^ 1u ^ _fam),_nw1524,_nw1624)
_P4_EX1_U15_OPEN(26,26u,_elfu,_rhfu,0,((((_nw1625 >> 16u)^(_nw1625 >> 23u)^(_nw1625 >> 24u))& 1u)^ 1u),_nw1525,_nw1625)
u32 _gb27_v =((((_nw1526 >> 17u)^(_nw1526 >> 10u))& 1u)^ _u0 ^ _u3 ^ _fam);
u32 _alm27 = _b13f ? 3u :(1u << _gb27_v);
_P4_P15_U0_OPEN(27,27u,_elfu,_rhfu,_alm27,_nw1526,_nw1626)
_P4_P15_OPEN(28,28u,_elfu,_rhfu,(((_nw1627 >> 13u)& 1u)^ _fam),3u,_nw1527,_nw1627)
_P4_EX1_OPEN(29,29u,_elfu,_rhfu,((_nw1528 >> 10u)& 1u),(((_nw1628 >> 8u)& 1u)^ _u1 ^ 1u),_nw1528,_nw1628)
_P4_P16_OPEN(30,30u,_elfu,_rhfu,(_fam ^ 1u),_nw1529,_nw1629)
_P4_EX1_OPEN(31,31u,_elfu,_rhfu,(((_nw1530 >> 27u)^(_nw1530 >> 10u))& 1u),(((_nw1630 >> 10u)& 1u)^ _u0),_nw1530,_nw1630)
(void)_cs_in;
if(g_p1_dfs_go){_P4_SQ(g_p4_eq17);
g_p1_b01 =(_fam << 4u)| _ui;
g_leaf_w15 = _nw1531;
g_leaf_w16 = _nw1631;
eq17_leaf_v13();}
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
_P4_P15_CLOSE()
_P4_P15_CLOSE()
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
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_EX1_CLOSE()
_P4_P16_CLOSE()
_P4_Q_CLOSE()
_P4_P16_CLOSE()
_P4_Q_CLOSE()
}
if(!_dh&&!_ht21&&g_p1_dfs_go){r42_v2_lfsr5_tick(&g_p1_lf_b10i,&g_p1_hc_b10i,P1_SUB_CAP_B10I);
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
#define P1_SUB_STOP() (!g_p1_dfs_go || g_p1_q_hi >= P1_SUB_CAP_Q_HI || g_win_eq17 >= P1_SUB_CAP_EQ17 || g_p1_n_f14 >= P1_CAP_F14 || g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_dfs_go=1u;g_p1_q_lo=1u;g_p1_q_hi=0u;g_win_eq17=0u;g_p1_lf_q=1u;g_p1_lf_p15=1u;g_p1_lf_p16=1u;g_p1_lf_ex1=1u;g_p1_lf_ahi=1u;g_p1_lf_aexg=1u;g_p1_lf_alo=1u;g_p1_lf_b4=1u;g_p1_lf_b19=1u;g_p1_lf_b20=1u;g_p1_lf_b23=1u;g_p1_lf_b24=1u;g_p1_lf_b10c=1u;g_p1_lf_b10i=1u;g_p1_lf_d3s=1u;g_p1_hc_q=0u;g_p1_hc_p15=0u;g_p1_hc_p16=0u;g_p1_hc_ex1=0u;g_p1_hc_ahi=0u;g_p1_hc_aexg=0u;g_p1_hc_alo=0u;g_p1_hc_b4=0u;g_p1_hc_b19=0u;g_p1_hc_b20=0u;g_p1_hc_b23=0u;g_p1_hc_b24=0u;g_p1_hc_b10c=0u;g_p1_hc_b10i=0u;g_p1_hc_d3s=0u;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();for(u32 _oi=0u;_oi<10u;_oi++){if(P1_SUB_STOP())break;switch(_oi){case 0u:bool_unpack_r42_outer_0();break;case 1u:bool_unpack_r42_outer_1();break;case 2u:bool_unpack_r42_outer_2();break;case 3u:bool_unpack_r42_outer_3();break;case 4u:bool_unpack_r42_outer_4();break;case 5u:bool_unpack_r42_outer_5();break;case 6u:bool_unpack_r42_outer_6();break;case 7u:bool_unpack_r42_outer_7();break;case 8u:bool_unpack_r42_outer_8();break;default:bool_unpack_r42_outer_9();break;}phase1_eval_outer();}}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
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
if(ds0_add(w7p,d7_c)!=sh_c)return 0u;
if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+d7_c;
ml.w[8]=g_c_WL_8;mr.w[8]=g_c_WR_8;ml.w[9]=g_c_WL_9;mr.w[9]=g_c_WR_9;
ml.w[10]=g_c_WL_10;mr.w[10]=g_c_WR_10;
u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11]+dw11_k;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+R42_DW12;
u32 d13_id=g_c_D13_ID,d13_v=g_pp_d13[d13_id];
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+d13_v;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+R42_DW14;
ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15]+d15_c;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^R42_W17_L;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-R42_W17_L;
u32 a17_v=g_c_L17_0+dw17_a,e17_v=g_c_L17_4+dw17_a;
u32 t1_18v=g_c_L17_7+S1(e17_v)+CH(e17_v,g_c_L17_5,g_c_L17_6)+SHA256_K_18;
u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1,g_c_L17_2);
u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3+t1_18v;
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
ALWAYS_INLINE u32 r42_v2_r41_w6p_step(
    u32 lo, u32 hi, u32 s1w, u32 w34, u32 s0w, u32 w25, u32 h, u32 S1e, u32 ch,
    u32 a, u32 b, u32 S0a, u32 xp,
    u32 *cs, u32 *w6p_out) {
    u32 c_w1a=cs[0], c_w1b=cs[1], c_w41=cs[2], c_hk=cs[3], c_t1a=cs[4], c_csc=cs[5];
    u32 c_t1=cs[6], c_t2=cs[7], c_a3=cs[8], c_sg=cs[9], c_ca=cs[10], c_cm=cs[11], c_w6=cs[12];
    u32 cgiv=g_c_CGIV, m54x=g_c_M54X, nchb=~g_c_CH54B, chx=g_c_CH54X, c6b=g_c_C6B;
    u32 out = *w6p_out;
    for (u32 i = lo; i < hi; i++) {
        u32 x0=(s1w>>i)&1u, y0=(w34>>i)&1u, t0=x0^y0, w1a=t0^c_w1a; c_w1a=(x0&y0)|(t0&c_w1a);
        u32 x1=(s0w>>i)&1u, y1=(w25>>i)&1u, t1_=x1^y1, w1b=t1_^c_w1b; c_w1b=(x1&y1)|(t1_&c_w1b);
        u32 t41=w1a^w1b, w41=t41^c_w41; c_w41=(w1a&w1b)|(t41&c_w41);
        u32 hi_=(h>>i)&1u, ki=(0x12244cb2u>>i)&1u, thk=hi_^ki, hk=thk^c_hk; c_hk=(hi_&ki)|(thk&c_hk);
        u32 ta=hk^w41, t1as=ta^c_t1a; c_t1a=(hk&w41)|(ta&c_t1a);
        u32 se=(S1e>>i)&1u, chi=(ch>>i)&1u, ts=se^chi, sc=ts^c_csc; c_csc=(se&chi)|(ts&c_csc);
        u32 t1x=t1as^sc, t1v=t1x^c_t1; c_t1=(t1as&sc)|(t1x&c_t1);
        u32 ai=(a>>i)&1u, bi=(b>>i)&1u, xpi=(xp>>i)&1u, mj=bi^((ai^bi)&xpi);
        u32 sa=(S0a>>i)&1u, t2x=sa^mj, t2v=t2x^c_t2; c_t2=(sa&mj)|(t2x&c_t2);
        u32 ax=t1v^t2v, a3i=ax^c_a3; c_a3=(t1v&t2v)|(ax&c_a3);
        u32 gi=(cgiv>>i)&1u, gx=a3i^gi, sgi=gx^c_sg; c_sg=(a3i&gi)|(gx&c_sg);
        u32 mjf=((m54x>>i)&1u)&a3i, chf=((nchb>>i)&1u)^(((chx>>i)&1u)&sgi);
        u32 c6i=(c6b>>i)&1u, nai=ai^1u, dax=c6i^nai, da=dax^c_ca; c_ca=(c6i&nai)|(dax&c_ca);
        u32 mx=da^mjf, dm=mx^c_cm; c_cm=(da&mjf)|(mx&c_cm);
        u32 ncf=chf^1u, wx=dm^ncf, w6i=wx^c_w6; c_w6=(dm&ncf)|(wx&c_w6);
        out |= w6i << i;
    }
    cs[0]=c_w1a; cs[1]=c_w1b; cs[2]=c_w41; cs[3]=c_hk; cs[4]=c_t1a; cs[5]=c_csc;
    cs[6]=c_t1; cs[7]=c_t2; cs[8]=c_a3; cs[9]=c_sg; cs[10]=c_ca; cs[11]=c_cm; cs[12]=c_w6;
    *w6p_out = out;
    return out;
}
ALWAYS_INLINE u32 r42_p2_m1_eval_q(blk16_t b0,const r42_v2_r41_in_t *in){
    u32 s1w=r42_v2_s1(in->w39), s0w=r42_v2_s0(in->w26);
    u32 S1e=r42_v2_S1(in->e), S0a=r42_v2_S0(in->a), ch=r42_v2_CH(in->e,in->f,in->g);
    u32 cs[13] __attribute__((aligned(32))) = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,1u,0u,1u};
    u32 w6p = 0u;
    r42_v2_r41_w6p_step(0u,5u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B0)&1u)!=g_c_W6_V0)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_0,&g_p2_hc_f6_0,R42_CAP_F6_S0_HI))return 0u;
    r42_v2_r41_w6p_step(5u,8u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B1)&1u)!=g_c_W6_V1)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_1,&g_p2_hc_f6_1,R42_CAP_F6_S1_HI))return 0u;
    r42_v2_r41_w6p_step(8u,15u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B2)&1u)!=g_c_W6_V2)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_2,&g_p2_hc_f6_2,R42_CAP_F6_S2_HI))return 0u;
    r42_v2_r41_w6p_step(15u,19u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B3)&1u)!=g_c_W6_V3)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_3,&g_p2_hc_f6_3,R42_CAP_F6_S3_HI))return 0u;
    r42_v2_r41_w6p_step(19u,20u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B4)&1u)!=g_c_W6_V4)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_4,&g_p2_hc_f6_4,R42_CAP_F6_S4_HI))return 0u;
    r42_v2_r41_w6p_step(20u,21u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(((w6p>>g_c_W6_B5)&1u)!=g_c_W6_V5)return 0u;
    if(r42_v2_p2_lfsr7_cap(&g_p2_lf_f6_5,&g_p2_hc_f6_5,R42_CAP_F6_S5_HI))return 0u;
    r42_v2_r41_w6p_step(21u,32u,s1w,in->w34,s0w,in->w25,in->h,S1e,ch,in->a,in->b,S0a,in->xp,cs,&w6p);
    if(ds0_add(w6p,g_c_D6)!=R42_NEG_DW14)return 0u;
    if(g_macro_n_f67>=R42_CAP_F67_MACRO)return 0u;
    g_macro_n_f67++;
    u32 a3=r42_v2_r41_slice_xp(in,0u,32u,0u,0);
    u32 w7p=g_c_C7B-a3;
    if(ds0_add(w7p,g_c_D7)!=g_c_SH)return 0u;
    b0.w[15]=in->w15;
    state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
    state8_t cv1=compress42_reg(iv,b0);
    return confirm_candidate_r42(b0,cv1);}
LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1,_cy2=_cy1&(u32)(_c2==0u),_c3=g_p2_b0_c3+_cy2;
g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;g_p2_b0_c3=_c3;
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
r42_v2_eval_8lanes_t3(&bh,&sh,st8);
for(u32 q=0u;q<8u;q++){
if(r42_p2_m1_eval_q(b0,&st8[q]))return 1u;
}
w15_lo++;
}while(w15_lo<(1u<<29u));
return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
turboshake128_block_1344();
g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;g_p2_b0_c3=(u32)(g_ts_1>>32u);
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;g_p2_lf_f6_0=g_p2_lf_f6_1=g_p2_lf_f6_2=g_p2_lf_f6_3=g_p2_lf_f6_4=g_p2_lf_f6_5=1u;g_p2_hc_f6_0=g_p2_hc_f6_1=g_p2_hc_f6_2=g_p2_hc_f6_3=g_p2_hc_f6_4=g_p2_hc_f6_5=0ULL;
for(u32 kw=0u;kw<R42_K_MACRO&&g_macro_n_f67<R42_CAP_F67_MACRO;kw++){if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;
}
return 0u;}
u32 r42_dw7z_32br_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_05fe_constants();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores = 0u;g_r42_found = 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}

_Static_assert(R42_V2_USE_CSA == 0 && R42_V2_CIN1_IN_S0 == 1, "locked v2 flags");
_Static_assert(R42_MAX_CORES == 1u && R42_NSH == 9u && R42_TSH_LEN == 288u, "locked M=1 K=17");
```
