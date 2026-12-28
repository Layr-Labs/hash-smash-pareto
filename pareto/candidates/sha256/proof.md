# SHA-256 R=40 `S7 64x512=32,768` (`k_p=7`, `M=57,344`): `107.485393770574` @ `mem=20`

## 1. Executive Summary, Probability Space & Exact Ledger Result
- **Target & Class:** `sha256-r40` (`sha256-r40-prefix-v1`, ordinary collision, unmodified 40-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + FIPS `PAD3`, `len=1024b`), `D_40=60998`, `N_40=69058`, `collision-gates-v3` (`hashsmash-gate-ledger-v3`).
- **Probability Space (`H-PRG`):** Uniform over fresh 256-bit coins `(coin0..coin7)` latched at startup (`768 g`, `g_coin0..g_coin7` `32 B` `.bss`). Under `H-PRG`, Phase 1 derives each `65,536`-outer stream from keyed ChaCha20-CTR (`c3 MSB=0`) driving `B=1` 148-bit FSE-2016 Kreyvium (own keyed PRF output per outer, ZERO block-of-outers), and Phase 2 keys each `65,536`-draw sub-window with a unique 128-bit counter (`c3 MSB=1`, XOR `g_coin0..g_coin3`, zero wrap).
- **Result:** `absolute_gate_work_bound = 13856170423967028566280632989468963054` gates, **`time_log2 = 107.485393770574`**, **`memory_log2_bytes = 20`** (`PEAK_RAM = 1,044,854 B <= 1,048,576 B`, **`3,722 B` spare**), `preprocessing_log2 = 104.438071565720`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`bonf10_beta16_1f >= 0.427500 >> 0.39` via exact MVT concavity).
- **Gain vs Accepted Predecessor `f88b8365-4678-4d4a-850b-99437f467fbc` (`108.962170648134`):** **`-1.476777 b`** (`2^1.4768x` fewer canonical complete-hash equivalents).
- **Standalone Freestanding C99:** `r40_s7_32768_kp7_m14.c` (`151,828 B`, `2,622 lines`, `sha256 = f35039b3683595f9788d2aa122f6db1f8a131a75024ab0e52bda1e2a8061e1a4`, `nm -u` EMPTY, `0` `-Werror -Wshadow` warnings, `0` local arrays).
- **Architecture:** (1) Zero-trie `S7 64x512=32,768` algebraic GF(2) super-cube (`6`-bit `(d9,d13,w14,rx)` cube + `9`-bit `dW[12]` cube + **`d4_p=-d13_p`** fixing `dW[20]=0`, `0 B` trie, `0 B` advice; `F_13: 18.790547 -> 4.000000 b`); (2) Full `m2<32u` `extract_f12_bitslice` (`u21` free, **`32,768` `img[6]` + `32,768` `img[7]` = `65,536 = 2^16`**, matching `f88b8365-4678-4d4a-850b-99437f467fbc`, `EQ12_MAX_STEPS=395,392`, `EQ12_MAX_CHUNKS=90,384`); (3) Zero-array streaming 1-bit `lazy_step_bit_eq13` (`71 g/bit`, `c11`, `0` `ab=5` DFS stack arrays) + exact `stg=3` `c_rhs=(brhs>>2u)&1u`; (4) Shared `k_p=7` (`A38[31:25]==0`) + zero-FN `r=38` `t=8` MSB-slice (`CAP_R38_SUB=384`), `1` batch x `65,536` draws/sw (`8` subs x `8,192`, `ab=7 cap=128`, `S=1,024`, `W_d=896`), **`M=57,344=14x4,096`** @ `16.000 B/core`.

## 2. `collision-gates-v3` Basis, `S7 64x512=32,768` Cube, `d4=-d13`, & Streaming `lazy_step_bit_eq13`
### 2.1 Boolean Circuit Gate Basis & Disjoint Partition Rules
2-input `AND/XOR/OR = 1 g`; `NOT (~)`, constants, fixed wire shifts/rotates, fanout = `0 g`. Primitives: `HA=2 g` (1X+1A), `HA1=2 g` (1X+1O), `FA=5 g` (3X+1A+1X), `POP5=12 g` (2 FA+1 HA), `ADD_W/SUB_W(w)=5w-6 g` (ripple; `ADD_W(32)=154 g`), `ADD_W_c0(32)=149 g`, `ADD_W_c00(32)=144 g`, `CSA_3to2(32)=157 g`, `CSA_C(32)=63 g`, `ADD_CONST_W(w,z)=2(w-z)-3 g`, `CH(32)=96 g`, `MAJ+xn(32)=96 g`, `S0/S1(32)=64 g`, `s1(32)=54 g`, `MUX2=3 g`, `dc=3 g/site`, `wb=3w g`, `uframe(K_f,W_a,W_r)=3(K_f-1)W_a+3K_f W_r+3K_f g`, `bool_lfsr4=4 g`, `bool_lfsr8=10 g`, `bool_lfsr12=14 g`. All `u8/u16` C99-promoted ops billed at `int32_*` (`0` `int8_*/int16_*` categories). Disjoint rules: Class-77 callee-disjoint call-frames; Class-78 `compress40_reg` charged strictly once in `target_compressions` (`N_40=69,058 g`); Class-94 257 conditional recovery output stores (`g_r40_out_m0/m1[128]`, `g_r40_found`) billed separately in `p2_out_w_stores_direct`; Class-97 zero-hardcode constructive preprocessing billed in `preprocessing_path_witness_generation`.

### 2.2 Differential Mechanism, 6-Bit `(d9,d13,w14,rx)` Cube, `9`-Bit `dW[12]` Twins & `m2<32u` `F_12=65,536`
- Core differential trail (identical `S_17->r=17` `CORE_b31(2q-SG,0x200c2000)+25b-CG` conditions as predecessor `f88b8365-4678-4d4a-850b-99437f467fbc`): `S_4^L==S_4^R -> S_17 -> r=17 (P=1) -> r=18..24 -> r=25 (dW[25]=2^31, P=1) -> r=26..39 -> CV_2^L==CV_2^R -> PAD3`. Exact `2^32` cardinalities: `|F_4|=8,192 (19.00 b)`, `|F_16_only|=2^26 (6.00 b)`, `|1q-SG|=202,752 (14.370643 b)`, `|k6|=64`, `|F_25|=2^29 (3.00 b)`; Phase-1 `|F_13_eff|=2^28 (4.000000 b)`, `|F_12|=65,536 (16.00 b = 32,768 img[6] + 32,768 img[7])`, `|F_11|=2,500,480 (10.746226 b)`, `|F_10|=138,496 (14.920515 b)`. Base `R40-SUPER-7` `d4 = 0x8303c180`, `d11 = img[6] = 0xffe03000`, `img[7] = 0xffdfb000`, `d14 = 0x0a020000`, `d15 = 0xeeffe000`, `d10 = 0x0c03b998`, `f12_vm = 0x0e0ba674` (`pop=14`), `f13_vm0 = 0x05045e80`, `w16_ref = 0xd758a53a`.
- **6-bit `(d9,d13,w14,rx)` GF(2) affine cube (`p=0..63`, `0 B` table; `0x3ffd843f` present, `0x4001843f` absent):**
  - `d9(p)  = 0x3ffd7bbf ^ (p3*0x00000780) ^ (p4*0x0000f800) ^ (p5*0x80000000)` (`8` distinct `d9`s, `F_10=[131,072..140,161]`, mean `135,264.5`).
  - `d13(p) = 0x7cfbbd80 ^ (p0*0x00007c00) ^ (p1*0x01ff8000) ^ (p2*0xfe000300) ^ (p5*0x00000300)` (`16` distinct `d13`s, `F_13_x=2^22`, `F_13_u=4.46M..4.52M`).
  - `d4(p)  = (-d13(p)) mod 2^32` (**`dW[20]==0` exact** across all 40 rounds; `gf_ds0(d4,x13,-d12)` `dim=13` on `8,192/8,192` pairs).
  - `w14(p) = 0x2a9c75ea ^ (p0*0x1000) ^ (p1*0x61f11000) ^ (p2*0x80004800) ^ (p3*0x11000) ^ (p4*0x40100200) ^ (p5*0xc000)` (`w14[8:0]=0x1ea`, `F_14_01=128` across `64/64`).
  - `rx(p)  = 0x4080 ^ (p0*0x1e28) ^ (p1*0x44008) ^ (p2*0xa0) ^ (p5*0x80)` (`g13.pv` invariant across `8,192/8,192`).
- **Full `m2<32u` `extract_f12_bitslice` (`L{L_EXT12}-L{L_EXT12_E}`):** Leaving `u21` free (`m2<32u`, `ub2=fb2|((m2&1u)<<2u)|((m2&30u)<<3u)`) recovers BOTH `img[6]=0xffe03000` (`u21^u17^u0=0`) and `img[7]=0xffdfb000` (`u21^u17^u0=1`) across ALL `512/512` `dW[12]` twins (`KAT2B`: `tot=65,536, img6=32,768, img7=32,768, bad=0`; `KAT2C`: `hit6=4, hit7=5, mism=0`), matching `f88b8365` (`F_12=65,536=2^16`). Algebraic bound for `bw_ext_fwd1(f12_vv)`: `popcount(0x0e0ba674)=14` -> `18` free bits -> `Pr[bw_ext_fwd1 != 0] <= 2^18/2^32 = 2^-14 = 6.1035e-5` exact.
- **Powered Real `B=1` 148b Kreyvium C Census (`N=134,217,728 = 1024 pairs x 2 x 65,536` outers, `bad_ds0=0`, `m2<32u`, `SHA-256 = 710069870b6db6f670b3994008152690f54dc5717475849d0e9418b17a37292a`):** `nb1=0.747907, nb2=0.584554, nb3=nb4=0.473562, nb6=0.399700, nb12=0.337891, nlo2=2.999996, nlo1_45=7.999822, nlo1_611=59.994636 (nlo1_tot=67.994458), hi20=274.061600 (max_outer=86,280), f13=0.06237763 (ratio=0.998042 vs 2^-4, Fano=6.8631, max_outer=216, tot=8,372,184), eq12_bw=55 (6.569373e-06 | f13), f12_bw=123 (1.469151e-05 | f13, 9.164214e-07/outer)`. (Compare `H4` `F_12|F_13 = 16.2217 b -> 1.307e-5`.)

## 3. Complete `.bss` / Subscript Audit, Deepest `.su` Call Chain & Whole-Unit `B_det` Caps
### 3.1 Byte-for-Byte `.bss` & Subscript Audit (`0 B` Unitemized, `0` Local Arrays, `mem=20`)
| Section / Symbol | Size (B) | Declaration / Align | Access Mode & Exact Billing Row | `ab` / `w` |
|---|---:|---|---|---|
| `.text` | `90,726` | `AX` | Freestanding C99 code (`-fno-jump-tables -fno-unwind-tables`) | code |
| `.data` | `4` | `WA`, 4B | Initialized `u32` (`g_r40_found` init) | scalar |
| `.rodata` + `.rodata.cst16` | `304` | `A` / `AM` | `0` B `.rodata` + `304` B 16B consts | const |
| `.note.gnu.property` + `.eh_frame` | `32` | `A` / none | `32` B note + `0` B `.eh_frame` | ELF |
| `g_pay0..3[7168]` | `917,504` | `blk8_u32_t` (32B) | `16.000 B/core` (`M=57,344=14x4,096`); `p1_sort_mem_*`, `p2_mem_r256_ab13`, `p1s/p2s_mem_*256_ab13` (`sel8=768g`/`upd8=1,272g`) | `ab=13, w=256` |
| `g_buf[4992]` | `19,968` | `u32` (32B) | Sort/merge/COPY_CORE8/adj_m8 fixed wire (`p2_bool_ce_w_4b`, `p2_bool_adj_a32`); **single** runtime `g_buf[r.q]>>1u` billed in `p2_mem_r32_ab13` (`786,336 g`) | fixed + `ab=13,w=32` |
| `g_draw_k[896]` + `g_draw_bi[1024]` | `5,632` | `u32`+`u16` (32B) | Fixed-wire `oddeven_sort(1024)` (`CE_DRAW_32B_BI16=317g`) & `a32_find_draws` (`200,704g`, full 16b `bi`) | fixed wire |
| `g_sub_k[128]` + `g_sub_bi[128]` | `768` | `u32`+`u16` (32B) | Runtime-indexed writes `g_sub_k/bi[sub_cnt]` -> `p2_mem_w32_ab7` & `p2_mem_w16_ab7` (`batch_cnt<896`); `copy_sub_128` fixed wire | `ab=7, w=32/16` |
| `g_r11_r10_union[32]` + `g_s3_union[16]` | `1,536` | `blk8_u32_t` (32B) | `p1_mem_r256_ab5`, `p1s/p2s_mem_*256_ab5/4` (`sel8`/`upd8`) | `ab=5/4, w=256` |
| `g_ext_reach/valid[32]`, `g_ext_stk_su[32]` | `544` | `u64`/`u8` (32B) | Native `p1s/p2s_mem_*64/8_ab5` (1 elem/aligned slot, ZERO `ab=5` eq13 stack!) | `ab=5, w=64/8` |
| `g_f6_vnext[32]`, `g_f6_stk_su[32]` | `160` | `u32`/`u8` (32B) | Native `p1s/p2s_mem_*32/8_ab5` (1 elem/aligned slot) | `ab=5, w=32/8` |
| `g_r40_out_m0/m1[128]` | `256` | `u8` (32B) | Class-94 fixed-dest output writes billed in `p2_out_w_stores_direct` (`256*3,326+96=851,552 g/call`) | `ab=7, w=8` |
| `g_coin0..7` + structs/scalars + align pad | `1,732` | `WA` | `32` B coins + `1544` B structs/scalars + `156` B 32B align pad | scalar/pad |
| **Total `ALLOC` (`readelf -SW` `A`-flag)** | **`1,039,166`** | **exact** | `.bss` total = `948,100 B`, `0` unitemized, `0` local arrays | **exact** |
| Deepest `.su` call-chain + regs (`1,024 B`) | **`5,688`** | `fstack-usage` | `r40_s7_32768_attack:16 + phase2_online_p2:48 + run_subwindow_p2:464 + run_sw_batch_p2:272 + run_chunk_ch0:176 + a32_verify_pair:128 + a32_check_draw_vs_2cores:240 + reconstruct_and_confirm_core:16 + phase1_run_window:896 + eq13_s7_hi20_dfs:624 + on_f13_root:320 + close_f12_inner:704 + confirm_full_collision:608 + compress40_reg:152 + 1024` | stack+regs |
| **`PEAK_RAM` (`<= 1,048,576 B`)** | **`1,044,854`** | **`mem=20`** | **`3,722 B` spare headroom!** | **`mem=20`** |

[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-wire Phase-2 sort/merge routing & explicit runtime subscripts: `g_buf[4992]`, `g_draw_k[896]`, `g_draw_bi[1024]`, `g_sub_k[128]`, and `g_sub_bi[128]` use compile-time fixed-wire routing (`0 g` decode) inside `COPY_CORE8`, `save_draw_896`, `copy_draw_896`, `copy_sub_128`, `oddeven_sort_1024_draws_asc` (`317 g`), `oddeven_merge_4096_896_asc` (`221 g`), and `adj_m8` (`77x64+63` + `ctz64_c`); the single runtime-indexed `g_buf[r.q]>>1u` read per hit is billed explicitly in `p2_mem_r32_ab13` (`ab=13, w=32`, `786,336 g`); `g_sub_k/bi[sub_cnt]` writes are billed in `p2_mem_w32_ab7`/`p2_mem_w16_ab7`; `g_pay0..3[7168]` reads in `p2_mem_r256_ab13`, global sort in `p1_sort_mem_*`, recovery stores in `p2_out_w_stores_direct`. Zero `LOCAL_ARR`, zero pointer-parameter stores.

### 3.2 Complete Whole-Unit `B_det`, Round-86 Chernoff, `12`-Wise Markov & Chebyshev Table (`H7/H8`)
Generic Lemma: Every cap reserves an entire hitting independent unit's deterministic worst-case `B_det` (`C_rem=C-B_det`), with exact first-hit conditioning `E[Y_j|non-hit]<=E[Y_j]/(1-m)` (`m<=2^-55` P1, `m<=2^-38` P2). `P1_CAP_*`, `g_win_f13`, `g_win_f12`, `g_macro_a32_hit`, `g_macro_a32_pair`, `g_macro_g1`, `r38_cnt`, `sub_cnt`, `batch_cnt`, `g_sup_eq12`, `g_sup_ext11`, `g_sup_cheq2`, and `g_sup_r5` are checked strictly before incrementing/executing (loop-entry `P12_OK_E10` bounds `g_sup_s3_calls`/`g_p2s_s3c` within `<= CAP+2` and `g_sup_eq10`/`g_p2s_e10` within `<= CAP+1`, absorbed with `>10^14x` margin inside `B_det`).
| Counter / Guard | `mu_sib` | `B_det` | Program Cap `C` | Bound |
|---|---:|---:|---:|---|
| `nb1` (blk `2^32`, LFSR4) | `3.212e+09` | `1` | `3,224,371,200` | `exp(-22893.0)` |
| `nb2` (blk `2^32`, LFSR4) | `2.511e+09` | `1` | `2,532,311,040` | `exp(-93258.1)` |
| `nb3`/`nb4` (blk `2^32`, LFSR4) | `2.034e+09` | `1` | `2,044,723,200` | `exp(-28569.4)` |
| `nb6` (blk `2^32`, LFSR4) | `1.717e+09` | `1` | `1,730,150,400` | `exp(-52567.4)` |
| `nb12` (blk `2^32`, LFSR4) | `1.451e+09` | `1` | `1,509,949,440` | `exp(-1172210.5)` |
| `nlo2` (blk `2^32`, LFSR4) | `1.288e+10` | `14` | `13,086,228,480` | `exp(-111786.0)` |
| `nlo1` (blk `2^32`, LFSR8 p=255) | `2.920e+11` | `9,184` | `308,029,685,760` | `exp(-46851.4)` |
| `hi20` (blk `2^32`, LFSR12 p=4095) | `1.177e+12` | `11,296,768` | `1,305,351,290,880` | `exp(-597.2)` |
| `g_win_f13` (win `2^40`) | `6.872e+10` | `2,097,152` | `102,400,000,000` | `exp(-3414.6)` |
| `g_win_f12` (win `2^40`) | `1.008e+06` | `67,108,864` | `1,000,000,000` | `exp(-81.1)` (union `6.12e-17`) |
| `p1_sup` (`2^44` wins, `N=560,731`, `eq12` `10^18`-radix) | `eq12<=7.38e19 (2^-14 ub), ext11<=4.52e16, bw10<=1.07e16, eq10<=1.59e13, s3c=3.66e14, ch2/r5=2.22e13` | `eq12:2.10e6, ext11:6.71e7, eq10:4.29e9, s3c:2.91e14, ch2/r5:1.76e13` | `1.2e20, 8e16, 2.4e16, 1.6e15, 4e16, 2e15, 2e15` | `<=exp(-394.7)` (union `4.47e-166`) |
| `p2_sup` (`2^40` macs, `N=120`, `10^18`-radix) | `e12/f12<=3.31e22 (2^-14 ub), e11<=2.03e19, b10<=4.81e18, e10<=7.11e15, s3c=1.64e17, ch2/r5=9.95e15` | `65536*B_det_outer: s3c_sw=1.90e19, ch2/r5_sw=1.15e18` | `5e22, 5e22, 1.6e20, 8e19, 1.6e19, 4e20, 2.5e19, 2.5e19` | `<=exp(-135.1)` (union `2.66e-57`) |
| `R40_CAP_A32_HIT` (`L2323..2466`, `B_det_hit_sw=909`) | `3.078e+13` | `909` | `33,000,000,000,000` | Pairwise Cheb `6.27e-12` |
| `R40_CAP_A32_PAIR` (`L1960`, `B_det_pair_sw=1,870`) | `3.079e+13` | `1,870` | `33,000,000,000,000` | Pairwise Cheb `6.28e-12` |
| `R40_CAP_G1_MACRO` (`B_det_g1_sw=1,870`) | `7,168` | `1,870` | `32,768` | Cheb `1.273e-05` |

- **Proof of `B_det_g1_sw <= 1,870` & `B_det_a32_sw <= 2,779`:** `save_draw_896()` saves `<=896` draws sorted ascending; chunks `0..13` are globally sorted ascending by `k25`, so distinct `k25` shares across chunks happen at `<=13` boundaries (`sum_k (c_k-1)<=13`). Each `(chunk,k25)` checks `<=D_k=min(n_k,3)` draws x `<=2` cores -> `sum_k c_k*2*D_k <= 2*896+13*6 = 1,870` (`B_det_hit_sw <= 896+13 = 909`, `B_det_pair_sw <= 1,870`, combined `<= 2,779`). **Variance vs `B_det` proof:** Within each subwindow, distinct `(draw_i, core_j)` match indicators on uniform `(A38[24:0], A39[31:0])` are pairwise independent under `H1` (`Cov=0`), so `Var(N_G1)<=mu_g1`, `Var(N_pair)<=mu_pair`, and `Var(N_hit)<=mu_hit` (`B_det` is strictly the first-hit peeling reserve `C_rem=C-B_det`, NOT a variance multiplier). Combined Phase-2 peeled tail (`sub_u8=1.792e-6`, `wd_m12=1.856e-11`, `r38_u8=1.169e-6`, `cheb_hit=6.27e-12`, `cheb_pair=6.28e-12`, `cheb_g1=1.273e-5`, plus `d_TV_H10=3.566e-08`) = **`1.573e-05 << EPS_CAP_TOTAL = 5.00e-5`**.

## 4. Gate-by-Gate 2-Input Boolean Netlists (All 14 Direct Components) & Explicit Category Derivations
### 4.1 Complete Lowering Tables (`P1_G_WIN=9864468110480191488`, `R40_G_MACRO=131430638427204`, `N_P1_SUP=560731`, `N_P2_SUP=120`, `m2<32u`)

**1. `p1_bool_kreyvium`** (`L358-L372`, `2603914117513216 g/win`, `0.266%`):
| Subcircuit | Formula | Gates | Calls/Win | Total/Win |
|---|---|---:|---:|---:|
| `krey32_init_val` (1,152 warmup bits) | `36*32*14` (`3A+11X`) | `16,128` | `16,777,216` | `270,582,939,648` |
| `krey32_step` x4 + `step20` (148b/outer) | `(4*32+20)*16` (`3A+13X`) | `2,368` | `1,099,511,627,776` | `2,603,643,534,573,568` |
| **Total `p1_bool_kreyvium`** | `unpack_outer_148b = 0 g` | — | — | **`2603914117513216`** |

**2. `p1_bool_lazydag4`** (`L1757-L1943`, `9857940739588096 g/win`, `1.008%`, zero-memo Fixed-FA identical to `f88b8365-4678-4d4a-850b-99437f467fbc`):
| Tier | `(wE,wA,wV)` | Exact 2-Input Formula (`XOR+AND/OR`) | Gates | Calls/Win | Total/Win |
|---|---|---|---:|---:|---:|
| `Core` (`S_17..S_14`, 35 ops) | `S_17..S_14` | `2,076X+607A` (`S0/MAJ/SUB/CSA`) | `2,683` | `1,099,511,627,776` | `2,949,989,697,323,008` |
| `T0` (`E[0..25]=1533,A[0..22]=2648,V[0]=112`) | `(26,23,1)` | `3,383X+910A` | `4,293` | `1,099,511,627,776` | `4,720,203,418,042,368` |
| `T1` (`nb1`) / `T2` (`nb2`) | `(27,24,2)/(28,25,3)` | `387 g / 388 g` | `387/388` | `825439027200/648271626240` | `570974294507520` |
| `T3` (`nb3`) / `T4` (`nb4`) | `(29,26,4)/(31,28,6)` | `397 g / 787 g` | `397/787` | `523449139200/523449139200` | `619763780812800` |
| `T6` + `lazy_c11_init_lo6` (`nb6`) | `(32,32,12)+lo6` | `1,825 + 6*71(426)` | `2,251` | `442918502400` | `997009548902400` |
| **Total `p1_bool_lazydag4`** | sum | `Core+T0+T1+T2+T3+T4+T6+lo6` | — | — | **`9857940739588096`** |

**3. `p1_bool_eq13_bs`** (`L1003-L1013`, `L1014-L1045`, `L1536-L1562`, `L1588-L1723`, `7.270%`):
| Subcircuit | Formula | Gates | Calls | Total |
|---|---|---:|---:|---:|
| `b=0` pair | `A0..D0(8)+A1..D1(4)+2*13+1` | `39` | `1099511627776`/win | `42880953483264` |
| `nlo2` (`b=1..3`) | `eq13_step_force_rcb` pair | `94` | `3350074490880`/win | `314907002142720` |
| `nlo1` (`b=4..11`, all conservative) | `47 + lazy_step_bit_eq13(11*5+4+6+6=71)` | `118` | `78855599554560`/win | `9304960747438080` |
| `hi20` (`b=12..31`, incl. scalar ops) | `47 + 71 + 32` | `150` | `334169930465280`/win | `50125489569792000` |
| `on_f13_root` + `bw_ext_fwd1` (no discount) | `lazy_upd_p(2206)+3784+18*4032+14*2208` | `109478` | `102400000000`/win | `11210547200000000` |
| `extract_f12_bitslice` (`m2<32u`, `p1s`) | `395,392*44` | `17397248` | `120000000000000000000`/sup | `2087669760000000000000000000` |
| `extract_f12_bitslice` (`m2<32u`, `p2s`) | `395,392*44` | `17397248` | `50000000000000000000000`/sup | `869862400000000000000000000000` |

**4. `p1_bool_p1_caps_inc`** (`L45-L60`, `L1757-L1943`, `6468321377517568 g/win`, `0.662%`): `idx++`+guard `30*(2^40+16,777,216)`; `nb1` `(4,4,53/15)`; `nb2` `(2,4,53/15)`; `nb3` `(1,4,53/15)`; `nb4` `(3,4,53/15)`; `nb6` `(4 popcnt ANDs,4,51/15)`; `nb12` `(2,4,51/15)`; `nlo2` `(3+4,57/15)`; `nlo1` `(2+10 LFSR8,59/255)`; `hi20` `(2+14 LFSR12,55/4095)`; `stg` `13*(2^40+nb1..nb4)`. Sum = **`6468321377517568`**.

**5. `p2_bool_a3a_q6_32b`** (`L2510-L2576`, `2,107,165 g/64dr = 32924.4531 g/dr`, `72.011%`, honest — zero `const()`/`xef` discounts!):
| Stage / Word (`q=0..63`, 64 lanes) | Exact 2-Input Formula | Gates / 64 Draws |
|---|---|---:|
| `base` + `e16k19` + `q_top6` | `3*74 + ADD2V(154) + 4*186` | `1120` |
| `pre` (`s1` x7 + `ADD_CONST_W` x5) | `64*(7*54 + 5*61)` | `43712` |
| `r=16` (explicit `d_top=[0]*26+[1..6]`) | `184+336+565+565+304+565+424+424+8440+12260` | `24067` |
| `r=17` (`4v`) / `r=18` (`3v`) / `r=19` (`4v`) | `64*(1240 / 1086 / 1240)` | `228224` |
| `r=20` (`K+3v`) / `r=21..25` (`5x K+4v`) | `64*1146 + 5*64*1296` | `488064` |
| `r=26..37` (`12x K+4v`) | `12*64*(64+96+516+160+306+154=1296)` | `995328` |
| `w26..w38` (`13` schedule words) | `64*(306+154+360+208+514+6*360+2*514)` | `302720` |
| `r=38` `t=8` MSB-slice (`kp=7`, `fn=0/262,144`) | `64*320 + 384*(64+96+32+64+64+824+6)/128` | `23930` |
| **Total `p2_bool_a3a_q6_32b`** | x `K_MACRO*1024` = `75918620070465209630720`/macro | **`2107165`** |

**6-9. Sort / Control / Adjacency / Lookup (`5.229%` combined):**
| Direct Component | Formula | Unit g | Total / Macro |
|---|---|---:|---:|
| **6. `p2_bool_ce_w_4b`** (`L2203-L2283`) | `K*(24,063*317[32X+94cmp+93sw+2+96bi] + 14*27,841*221)` | `317/221` | `3299169081634901196800` |
| **7. `p2_bool_oe_ctrl15`** (`L2203-L2576`) | `(K*451576 + CAP_A32*1877)*(ADD15:69+UCMP15:58)` | `127` | `2025695594319072702464` |
| **8. `p2_bool_adj_a32`** (`L2284-L2311`) | `K*14*4991*64 + CAP_A32*(64*63+120[ctz64_c]+64)` | `64/4216` | `157481388181443018752` |
| **9. `p2_bool_a3e_3x2`** (`L1971-L2192`) | `CAP_A32*(896*71+896*51*3[200704] + 4096*54+4096*40*3[712704])` | `913408` | `30142464000000000000` |

**10-12 & 14. Disjoint Control/Write-Enable/Call-Frame, Global Sort & Output Stores:**
| Direct Component | Exact `3*dc + 3*wb + frame` Formula | Total |
|---|---|---:|
| **10. `p1_ctrl_wb_frame_direct`** (`win`) | `3*3514789227758592(3513957608328192+831619430400) + 3*9146971205042176(9141990662864896[88b]+4980542177280) + 41708493040001286` | `79693774338403590`/win |
| **10. `p1_ctrl_wb_frame_direct`** (`p1s`, `m2<32u`) | `3*76441921936000000000000000 + 3*170498243872000000000000000 + 2329810530697200000000000000` (`90,384` `eq12` chunks, `395,392` steps) | `3070631028121200000000000000`/sup |
| **11. `p2_ctrl_wb_frame_direct`** (`mac`) | `3*25648166092405280768(25648166092394008576+11272192) + 3*413433960763535044608(413433960762981396480[sw:4928,b:11712712]+553648128) + 67691268539516178432` | `1384937649107337154560`/mac |
| **11. `p2_ctrl_wb_frame_direct`** (`p2s`, `m2<32u`) | `3*240890812944000000000000000000 + 3*661787710608000000000000000000 + 8713721716107000000000000000000 + 50000000000000000000000*17397248` | `12291619686763000000000000000000`/sup |
| **12. `top_level_dispatcher`** (`count=1`) | `3*5038216 + 3*899678464 + 6098195126` (`SORT_PAD=65,536, M=57,344, ce=3,997,695/3,485,696`) | `8812345166` |
| **14. `p2_out_w_stores_direct`** (`L292`) | `32768*(256*write_gates(128,8=3,326) + 96 = 851,552)` | `27903655936`/mac |

**13. `preprocessing_path_witness_generation`** (`L616-L899`, `count=1`, **`2989880639120` g** — zero-hardcode constructive generator, `21` `LOCAL_NOINLINE` `pp_*` callees identical to `f88b8365-4678-4d4a-850b-99437f467fbc` + `S7 64x512` `bind_preproc_sel()` checks):
- `pp_*` unit prices: `pp_carry_compat=3,618`, `pp_popcnt32=3,174`, `pp_msb32=1,071`, `pp_pow2_dim=23,960`, `pp_scatter=28,835`, `pp_carry_path_ref=42,488`, `pp_gf_get=6,246`, `pp_gf_set=5,121`, `pp_gf_init=3,276`, `pp_gf_add=255,887`, `pp_gf_solve=233,778`, `pp_gf_fixed_u=7,735,390`, `pp_apply_s0_poly=27,305`, `pp_signed_pat=39,026`, `pp_build_sheet=15,928,649`, `pp_build_both=23,867,383`, `pp_sheet_cnt=15,982,263`, `pp_carry_union_e3=402,207,801`, `pp_carry_union_y4=4,135,090,353`, `pp_sheet_union_2c=1,005,061,995`, `pp_try_k6=257,600`.
| Stage | Formula | Gates |
|---|---|---:|
| `S0` (`s0^-1`) / `S1` (`b=31` `CORE`) | `32*8,958,430+832` / `1*34,375` | `286,704,967` |
| `S2a` (`q10<512`) / `S2b` (`2*q9<128`) | `512*426,122,602+832` / `2*8,218,813,585+832` | `234,612,401,058` |
| `S3a` (`m<32768`) / `S3b` (`q13<1024`) | `1,634,042,495,808` / `24,491,679,552` | `1,658,534,175,360` |
| `S3c` (`q12<1024`) / `S3d` (`64` RREF) | `1,061,889,749,824` / `1,561,860,174` | `1,063,451,609,998` |
| `S4` (`k6`, `5,488`) / `S5a` (`w16`) / `S5b` / `bind0` | `1,437,819,475+59,990,756+2,930,627+8,671` | `1,500,749,529` |
| `bind_512` (`512` twins) + `bind_64` (`64` pairs) | `512*(60+40+3*15928649+7735390+3*6246+200) + 64*(300+3*15928649+100)` | `31494998208` |
| **Total `preprocessing_path_witness_generation`** | `S0..bind0 + bind_512 + bind_64` | **`2989880639120`** |

### 4.2 Exact Gate-Ledger Anchor Lines (Explicit `mult*ops/iter` Formulas for All 96 Categories)
[LEDGER-CITE:GLOBAL] sha256-r40 S7_64x512 D_40=60998, N_40=69058, mem=20 (PEAK_RAM=1044854<=1048576, ALLOC=1039166, STACK=4664, REGS=1024, LOCAL_ARR=0), M=57344, CHUNKS=14, K=32768, kp=7, m2<32u (F_12=65536, EQ12_MAX_STEPS=395392), CAP_A32_HIT=CAP_A32_PAIR=33000000000000, CAP_G1=32768, B_det_g1_sw=1870, P1_G_WIN=9864468110480191488, R40_G_MACRO=131430638427204, N_P1_SUP=560731, N_P2_SUP=120, B_total=13856170423967028566280632989468963054, time_log2=107.485393770574, preproc_log2=104.438071565720.
[LEDGER-CITE:p1_bool_kreyvium] p1_bool_kreyvium: 36900554595481693753141105325506560 gates (0.266311%).
[LEDGER-CITE:p1_bool_lazydag4] p1_bool_lazydag4: 139698724321827585925578684220047360 gates (1.008206%).
[LEDGER-CITE:p1_bool_eq13_bs] p1_bool_eq13_bs: 1007412089551452445961174416348938240 gates (7.270494%).
[LEDGER-CITE:p1_bool_p1_caps_inc] p1_bool_p1_caps_inc: 91663793566339441631262441084026880 gates (0.661538%).
[LEDGER-CITE:p2_bool_a3a_q6_32b] p2_bool_a3a_q6_32b: 9978032704373585627152293414442106880 gates (72.011475%).
[LEDGER-CITE:p2_bool_ce_w_4b] p2_bool_ce_w_4b: 433611898678567375713143889277747200 gates (3.129378%).
[LEDGER-CITE:p2_bool_oe_ctrl15] p2_bool_oe_ctrl15: 266238465220530161528712826815430656 gates (1.921443%).
[LEDGER-CITE:p2_bool_adj_a32] p2_bool_adj_a32: 20697879389089394671886507158929408 gates (0.149377%).
[LEDGER-CITE:p2_bool_a3e_3x2] p2_bool_a3e_3x2: 3961643287289013190656000000000000 gates (0.028591%).
[LEDGER-CITE:p1_ctrl_wb_frame_direct] p1_ctrl_wb_frame_direct: 1131077198446550303167608436439654400 gates (8.162986%).
[LEDGER-CITE:p2_ctrl_wb_frame_direct] p2_ctrl_wb_frame_direct: 183498233766459916154176271056650240 gates (1.324307%).
[LEDGER-CITE:top_level_dispatcher] top_level_dispatcher: 8812345166 gates (0.000000%).
[LEDGER-CITE:preprocessing_path_witness_generation] preprocessing_path_witness_generation: 2989880639120 gates (0.000000%).
[LEDGER-CITE:p2_out_w_stores_direct] p2_out_w_stores_direct: 3667395314121520598482944 gates (0.000000%).
[LEDGER-CITE:target_compressions] target_compressions: 13011633755553248477775446016 = 131430638427204*(33000000000000*3+32768*128) compress40_reg @ 69058 g = 898557403890996233378216750972928 gates.
[LEDGER-CITE:p1_int32_add] p1_int32_add: (1*25166104+8388608*349+102400000000*72+1000000000*84)=7459752790296*(9864468110480191488+131430638427204*32768) = 105713553782642119033862918799360 @ 154 g = 16279887282526886331214889495101440 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_and] p1_int32_and: (8388608*6+102400000000*1366+1000000000*1657)=141535450331648*(9864468110480191488+131430638427204*32768) = 2005725372059071743205522727239680 @ 32 g = 64183211905890295782576727271669760 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_equal] p1_int32_equal: (1*272+8388608*4+1000000000*34)=34033554704*(9864468110480191488+131430638427204*32768) = 482295877189924561045036400640 @ 63 g = 30384640262965247345837293240320 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_or] p1_int32_or: (8388608*324+102400000000*520+1000000000*640)=53890717908992*(9864468110480191488+131430638427204*32768) = 763695455628009728491251270942720 @ 32 g = 24438254580096311311720040670167040 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_select] p1_int32_select: (8388608*12+102400000000*416+1000000000*423)=43021500663296*(9864468110480191488+131430638427204*32768) = 609665742555907705090341454479360 @ 96 g = 58527911285367139688672779630018560 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_subtract] p1_int32_subtract: (102400000000*24+1000000000*42)=2499600000000*(9864468110480191488+131430638427204*32768) = 35422299701248845275136000000000 @ 154 g = 5455034153992322172370944000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_ucompare] p1_int32_ucompare: (1*50332224+8388608*15+102400000000*72+1000000000*74)=7446976161344*(9864468110480191488+131430638427204*32768) = 105532493781078110013580125143040 @ 125 g = 13191561722634763751697515642880000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_xor] p1_int32_xor: (8388608*320+102400000000*646+1000000000*798)=66951084354560*(9864468110480191488+131430638427204*32768) = 948776354349022614415676119449600 @ 32 g = 30360843339168723661301635822387200 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_add] p1_int64_add: (1*2)=2*(9864468110480191488+131430638427204*32768) = 28342374540925624320 @ 314 g = 8899505605850646036480 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_and] p1_int64_and: (1*2+102400000000*200+1000000000*256)=20736000000002*(9864468110480191488+131430638427204*32768) = 293853739240345215324300925624320 @ 64 g = 18806639311382093780755259239956480 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_equal] p1_int64_equal: (1*2+102400000000*64+1000000000*32)=6585600000002*(9864468110480191488+131430638427204*32768) = 93325770888388238135436925624320 @ 127 g = 11852372902825306243200489554288640 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_or] p1_int64_or: (102400000000*268+1000000000*352)=27795200000000*(9864468110480191488+131430638427204*32768) = 393890984419967956549632000000000 @ 64 g = 25209023002877949219176448000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_select] p1_int64_select: (102400000000*200+1000000000*256)=20736000000000*(9864468110480191488+131430638427204*32768) = 293853739240316872949760000000000 @ 192 g = 56419917934140839606353920000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_ucompare] p1_int64_ucompare: (1*3)=3*(9864468110480191488+131430638427204*32768) = 42513561811388436480 @ 253 g = 10755931138281274429440 gates (program_enforced_limit).
[LEDGER-CITE:p1_mem_r256_ab5] p1_mem_r256_ab5: (1000000000*1)*(9864468110480191488+131430638427204*32768) = 14171187270462812160000000000 @ 23808 g = 337387626535178631905280000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_add] p1s_int32_add: (120000000000000000000*485776+80000000000000000*75497536+24000000000000000*80+1600000000000000*75498304+40000000000000000*715980808+2000000000000000*1324+2000000000000000*2211231072)=97515419198400000000000000*560731 = 54679918522538030400000000000000 @ 154 g = 8420707452470856681600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_and] p1s_int32_and: (120000000000000000000*320064+80000000000000000*171970240+24000000000000000*1655+1600000000000000*171971584+40000000000000000*1289912388+2000000000000000*2451+2000000000000000*4636576384)=113310146644400000000000000*560731 = 63536511838061056400000000000000 @ 32 g = 2033168378817953804800000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_equal] p1s_int32_equal: (120000000000000000000*361792+80000000000000000*58720768+24000000000000000*34+1600000000000000*58721024+40000000000000000*219496704+2000000000000000*292+2000000000000000*656891735)=58300308108400000000000000*560731 = 32690790065931240400000000000000 @ 63 g = 2059519774153668145200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_or] p1s_int32_or: (120000000000000000000*350000+80000000000000000*50332928+24000000000000000*640+1600000000000000*50332928+40000000000000000*398098432+2000000000000000*516+2000000000000000*1246201964)=64523524524800000000000000*560731 = 36180340430315628800000000000000 @ 32 g = 1157770893770100121600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_select] p1s_int32_select: (120000000000000000000*361792+80000000000000000*25167168+24000000000000000*423+1600000000000000*25167616+40000000000000000*455606528+2000000000000000*1543+2000000000000000*1039610067)=65772176117600000000000000*560731 = 36880498086597965600000000000000 @ 96 g = 3540527816313404697600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_subtract] p1s_int32_subtract: (80000000000000000*50331648+24000000000000000*30+1600000000000000*50333440+40000000000000000*550830080+2000000000000000*786+2000000000000000*1313266244)=28766803324000000000000000*560731 = 16130438394669844000000000000000 @ 154 g = 2484087512779155976000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_ucompare] p1s_int32_ucompare: (120000000000000000000*601009+80000000000000000*25165894+24000000000000000*74+1600000000000000*25166154+40000000000000000*396787724+2000000000000000*40+2000000000000000*830858120)=91707844422400000000000000*560731 = 51423431310816774400000000000000 @ 125 g = 6427928913852096800000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_xor] p1s_int32_xor: (120000000000000000000*65536+80000000000000000*41944448+24000000000000000*792+1600000000000000*41945856+40000000000000000*522158080+2000000000000000*526+2000000000000000*964991128)=34103314725600000000000000*560731 = 19122785769400413600000000000000 @ 32 g = 611929144620813235200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_add] p1s_int64_add: (120000000000000000000*1+80000000000000000*1+24000000000000000*1+1600000000000000*1+40000000000000000*41943041+2000000000000000*1+2000000000000000*1+120000000000000000000*1)=1677961749600000000000000*560731 = 940885169814957600000000000000 @ 314 g = 295437943321896686400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_and] p1s_int64_and: (80000000000000000*800+24000000000000000*256+1600000000000000*800+40000000000000000*41943040+2000000000000000*2)=1677793028000000000000000*560731 = 940790562383468000000000000000 @ 64 g = 60210595992541952000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_equal] p1s_int64_equal: (80000000000000000*4194369+24000000000000000*32+1600000000000000*4194369)=342261278400000000000000*560731 = 191916508898510400000000000000 @ 127 g = 24373396630110820800000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_or] p1s_int64_or: (80000000000000000*896+24000000000000000*352+1600000000000000*896+40000000000000000*43778048)=1751203481600000000000000*560731 = 981954079441049600000000000000 @ 64 g = 62845061084227174400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_select] p1s_int64_select: (80000000000000000*512+24000000000000000*256+1600000000000000*512+120000000000000000000*1)=167923200000000000000*560731 = 94159743859200000000000000 @ 192 g = 18078670820966400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_ucompare] p1s_int64_ucompare: (120000000000000000000*1+80000000000000000*2+24000000000000000*6+1600000000000000*4+40000000000000000*4+2000000000000000*3+2000000000000000*2+120000000000000000000*1)=240480400000000000000*560731 = 134844815172400000000000000 @ 253 g = 34115738238617200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r256_ab11] p1s_mem_r256_ab11: (2000000000000000*1153)=2306000000000000000*560731 = 1293045686000000000000000 @ 1572096 g = 2032791950777856000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r256_ab13] p1s_mem_r256_ab13: (2000000000000000*14340)=28680000000000000000*560731 = 16081765080000000000000000 @ 6290688 g = 101165366607575040000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r256_ab4] p1s_mem_r256_ab4: (40000000000000000*32+2000000000000000*1)=1282000000000000000*560731 = 718857142000000000000000 @ 11520 g = 8281234275840000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r256_ab5] p1s_mem_r256_ab5: (120000000000000000000*32+80000000000000000*64+24000000000000000*1+1600000000000000*128)=3845348800000000000000*560731 = 2156206277972800000000000000 @ 23808 g = 51334959065976422400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r32_ab5] p1s_mem_r32_ab5: (2000000000000000*207692544)=415385088000000000000000*560731 = 232919295779328000000000000000 @ 2976 g = 693167824239280128000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r64_ab5] p1s_mem_r64_ab5: (80000000000000000*4194368+1600000000000000*4194368+2000000000000000*32)=342260492800000000000000*560731 = 191916068388236800000000000000 @ 5952 g = 1142284439046785433600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r8_ab5] p1s_mem_r8_ab5: (80000000000000000*4194304+1600000000000000*4194304+2000000000000000*207692544)=757640294400000000000000*560731 = 424832399919206400000000000000 @ 744 g = 316075305539889561600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w256_ab11] p1s_mem_w256_ab11: (2000000000000000*1)=2000000000000000*560731 = 1121462000000000000000 @ 1576958 g = 1768498472596000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w256_ab13] p1s_mem_w256_ab13: (2000000000000000*4)=8000000000000000*560731 = 4485848000000000000000 @ 6307838 g = 28296002476624000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w256_ab4] p1s_mem_w256_ab4: (40000000000000000*32)=1280000000000000000*560731 = 717735680000000000000000 @ 12318 g = 8841068106240000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w256_ab5] p1s_mem_w256_ab5: (120000000000000000000*32+80000000000000000*64+1600000000000000*64)=3845222400000000000000*560731 = 2156135401574400000000000000 @ 24638 g = 53122864023990067200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w32_ab5] p1s_mem_w32_ab5: (2000000000000000*32)=64000000000000000*560731 = 35886784000000000000000 @ 3134 g = 112469181056000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w64_ab5] p1s_mem_w64_ab5: (80000000000000000*64+1600000000000000*64+2000000000000000*32)=5286400000000000000*560731 = 2964248358400000000000000 @ 6206 g = 18396125312230400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w8_ab5] p1s_mem_w8_ab5: (80000000000000000*8388608+1600000000000000*8388608+2000000000000000*415385089)=1515280590800000000000000*560731 = 849664800959874800000000000000 @ 830 g = 705221784796696084000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_add] p2s_int32_add: (50000000000000000000000*485776+50000000000000000000000*84+160000000000000000000*75497536+80000000000000000000*80+16000000000000000000*75498304+400000000000000000000*715980808+25000000000000000000*1324+25000000000000000000*2211231072)=379253718124000000000000000000*120 = 45510446174880000000000000000000 @ 154 g = 7008608710931520000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_and] p2s_int32_and: (50000000000000000000000*320064+50000000000000000000000*1657+160000000000000000000*171970240+80000000000000000000*1655+16000000000000000000*171971584+400000000000000000000*1289912388+25000000000000000000*2451+25000000000000000000*4636576384)=678232392219000000000000000000*120 = 81387887066280000000000000000000 @ 32 g = 2604412386120960000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_equal] p2s_int32_equal: (50000000000000000000000*361792+50000000000000000000000*34+160000000000000000000*58720768+80000000000000000000*34+16000000000000000000*58721024+400000000000000000000*219496704+25000000000000000000*292+25000000000000000000*656891735)=132647144259000000000000000000*120 = 15917657311080000000000000000000 @ 63 g = 1002812410598040000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_or] p2s_int32_or: (50000000000000000000000*350000+50000000000000000000000*640+160000000000000000000*50332928+80000000000000000000*640+16000000000000000000*50332928+400000000000000000000*398098432+25000000000000000000*516+25000000000000000000*1246201964)=216785081328000000000000000000*120 = 26014209759360000000000000000000 @ 32 g = 832454712299520000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_select] p2s_int32_select: (50000000000000000000000*361792+50000000000000000000000*423+160000000000000000000*25167168+80000000000000000000*423+16000000000000000000*25167616+400000000000000000000*455606528+25000000000000000000*1543+25000000000000000000*1039610067)=230773114026000000000000000000*120 = 27692773683120000000000000000000 @ 96 g = 2658506273579520000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_subtract] p2s_int32_subtract: (50000000000000000000000*42+160000000000000000000*50331648+80000000000000000000*30+16000000000000000000*50333440+400000000000000000000*550830080+25000000000000000000*786+25000000000000000000*1313266244)=262024208870000000000000000000*120 = 31442905064400000000000000000000 @ 154 g = 4842207379917600000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_ucompare] p2s_int32_ucompare: (50000000000000000000000*601009+50000000000000000000000*74+160000000000000000000*25165894+80000000000000000000*74+16000000000000000000*25166154+400000000000000000000*396787724+25000000000000000000*40+25000000000000000000*830858120)=213969901024000000000000000000*120 = 25676388122880000000000000000000 @ 125 g = 3209548515360000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_xor] p2s_int32_xor: (50000000000000000000000*65536+50000000000000000000000*798+160000000000000000000*41944448+80000000000000000000*792+16000000000000000000*41945856+400000000000000000000*522158080+25000000000000000000*526+25000000000000000000*964991128)=243687032086000000000000000000*120 = 29242443850320000000000000000000 @ 32 g = 935758203210240000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_add] p2s_int64_add: (50000000000000000000000*1+50000000000000000000000*1+160000000000000000000*1+80000000000000000000*1+16000000000000000000*1+400000000000000000000*41943041+25000000000000000000*1+25000000000000000000*1+50706000000000000000000*1)=16777367412000000000000000000*120 = 2013284089440000000000000000000 @ 314 g = 632171204084160000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_and] p2s_int64_and: (160000000000000000000*800+80000000000000000000*256+16000000000000000000*800+400000000000000000000*41943040+25000000000000000000*2)=16777377330000000000000000000*120 = 2013285279600000000000000000000 @ 64 g = 128850257894400000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_equal] p2s_int64_equal: (160000000000000000000*4194369+80000000000000000000*32+16000000000000000000*4194369)=738211504000000000000000000*120 = 88585380480000000000000000000 @ 127 g = 11250343320960000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_or] p2s_int64_or: (160000000000000000000*896+80000000000000000000*352+16000000000000000000*896+400000000000000000000*43778048)=17511405056000000000000000000*120 = 2101368606720000000000000000000 @ 64 g = 134487590830080000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_select] p2s_int64_select: (160000000000000000000*512+80000000000000000000*256+16000000000000000000*512+50706000000000000000000*1)=161298000000000000000000*120 = 19355760000000000000000000 @ 192 g = 3716305920000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_ucompare] p2s_int64_ucompare: (50000000000000000000000*1+50000000000000000000000*2+160000000000000000000*2+80000000000000000000*6+16000000000000000000*4+400000000000000000000*4+25000000000000000000*3+25000000000000000000*2+50706000000000000000000*1)=203295000000000000000000*120 = 24395400000000000000000000 @ 253 g = 6172036200000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r256_ab11] p2s_mem_r256_ab11: (25000000000000000000*1153)=28825000000000000000000*120 = 3459000000000000000000000 @ 1572096 g = 5437880064000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r256_ab13] p2s_mem_r256_ab13: (25000000000000000000*14340)=358500000000000000000000*120 = 43020000000000000000000000 @ 6290688 g = 270625397760000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r256_ab4] p2s_mem_r256_ab4: (400000000000000000000*32+25000000000000000000*1)=12825000000000000000000*120 = 1539000000000000000000000 @ 11520 g = 17729280000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r256_ab5] p2s_mem_r256_ab5: (50000000000000000000000*32+50000000000000000000000*1+160000000000000000000*64+80000000000000000000*1+16000000000000000000*128)=1662368000000000000000000*120 = 199484160000000000000000000 @ 23808 g = 4749318881280000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r32_ab5] p2s_mem_r32_ab5: (25000000000000000000*207692544)=5192313600000000000000000000*120 = 623077632000000000000000000000 @ 2976 g = 1854279032832000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r64_ab5] p2s_mem_r64_ab5: (160000000000000000000*4194368+16000000000000000000*4194368+25000000000000000000*32)=738209568000000000000000000*120 = 88585148160000000000000000000 @ 5952 g = 527258801848320000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r8_ab5] p2s_mem_r8_ab5: (160000000000000000000*4194304+16000000000000000000*4194304+25000000000000000000*207692544)=5930511104000000000000000000*120 = 711661332480000000000000000000 @ 744 g = 529476031365120000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w256_ab11] p2s_mem_w256_ab11: (25000000000000000000*1)=25000000000000000000*120 = 3000000000000000000000 @ 1576958 g = 4730874000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w256_ab13] p2s_mem_w256_ab13: (25000000000000000000*4)=100000000000000000000*120 = 12000000000000000000000 @ 6307838 g = 75694056000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w256_ab4] p2s_mem_w256_ab4: (400000000000000000000*32)=12800000000000000000000*120 = 1536000000000000000000000 @ 12318 g = 18920448000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w256_ab5] p2s_mem_w256_ab5: (50000000000000000000000*32+160000000000000000000*64+16000000000000000000*64)=1611264000000000000000000*120 = 193351680000000000000000000 @ 24638 g = 4763798691840000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w32_ab5] p2s_mem_w32_ab5: (25000000000000000000*32)=800000000000000000000*120 = 96000000000000000000000 @ 3134 g = 300864000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w64_ab5] p2s_mem_w64_ab5: (160000000000000000000*64+16000000000000000000*64+25000000000000000000*32)=12064000000000000000000*120 = 1447680000000000000000000 @ 6206 g = 8984302080000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w8_ab5] p2s_mem_w8_ab5: (160000000000000000000*8388608+16000000000000000000*8388608+25000000000000000000*415385089)=11861022233000000000000000000*120 = 1423322667960000000000000000000 @ 830 g = 1181357814406800000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_add] p1_sort_int32_add: (16+131054+120+851987+2*3997695+57344) = 9035911 @ 154 g = 1391530294 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_and] p1_sort_int32_and: (4*3485696+2*57344) = 14057472 @ 32 g = 449839104 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_equal] p1_sort_int32_equal: (4*3485696+2*57344) = 14057472 @ 63 g = 885620736 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_or] p1_sort_int32_or: (2*3485696) = 6971392 @ 32 g = 223084544 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_select] p1_sort_int32_select: (16*3485696) = 55771136 @ 96 g = 5354029056 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_ucompare] p1_sort_int32_ucompare: (2*3997695+57344) = 8052734 @ 125 g = 1006591750 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_mem_r256_ab13] p1_sort_mem_r256_ab13: (18*3485696+4*57344+4) = 62971908 @ 6290688 g = 396136625992704 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_mem_w256_ab13] p1_sort_mem_w256_ab13: (8*3485696+4*57344) = 28114944 @ 6307838 g = 177344512131072 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_add] p2_int32_add: (35184372088832*3392+33000000000000*12+32768*310970)=119741400315183104*131430638427204 = 15737688689591921625787834761216 @ 154 g = 2423604058197155930371326553227264 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_and] p2_int32_and: (35184372088832*90+33000000000000*18+32768*1857504)=3760654354685952*131430638427204 = 494265202740419543936633438208 @ 32 g = 15816486487693425405972270022656 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_equal] p2_int32_equal: (35184372088832*48+33000000000000*18+32768*1500)=2282849909415936*131430638427204 = 300036421028021288549293522944 @ 63 g = 18902294524765341178605491945472 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_or] p2_int32_or: (35184372088832*210+33000000000000*12+32768*797792)=7784744280702976*131430638427204 = 1023153910805317119872122159104 @ 32 g = 32740925145770147835907909091328 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_select] p2_int32_select: (35184372088832*64+32768*828)=2251799840817152*131430638427204 = 295955490688874627899426603008 @ 96 g = 28411727106131964278344953888768 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_subtract] p2_int32_subtract: (35184372088832*916+33000000000000*6+32768*400)=32426884846477312*131430638427204 = 4261886177577940082639549595648 @ 154 g = 656330471347002772726490637729792 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_ucompare] p2_int32_ucompare: (35184372088832*67448+33000000000000*24+32768*65908)=2373907530807214080*131430638427204 = 312004182341139594327948123832320 @ 125 g = 39000522792642449290993515479040000 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_xor] p2_int32_xor: (35184372088832*240+32768*13147008)=8444680102477824*131430638427204 = 1109889697182166907670648324096 @ 32 g = 35516470309829341045460746371072 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_add] p2_int64_add: (35184372088832*1+1*2+33000000000000*2)=101184372088834*131430638427204 = 13298726622491213789930240136 @ 314 g = 4175800159462241130038095402704 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_and] p2_int64_and: (35184372088832*3+1*2+32768*2)=105553116332034*131430638427204 = 13872913467500161967202252936 @ 64 g = 887866461920010365900944187904 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_equal] p2_int64_equal: (1*3)=3*131430638427204 = 394291915281612 @ 127 g = 50075073240764724 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_or] p2_int64_or: (32768*1)=32768*131430638427204 = 4306719159982620672 @ 64 g = 275630026238887723008 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_ucompare] p2_int64_ucompare: (35184372088832*72+1*4+33000000000000*8)=2797274790395908*131430638427204 = 367647611558057440585597481232 @ 253 g = 93014845724188532468156162751696 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w32_ab7] p2_mem_w32_ab7: (35184372088832*1*896)*131430638427204 = 4143376819720756288073433612288 @ 12542 g = 51966232072937725365017004365316096 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w16_ab7] p2_mem_w16_ab7: (35184372088832*1*896)*131430638427204 = 4143376819720756288073433612288 @ 6398 g = 26509324892573398731093828251418624 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r256_ab13] p2_mem_r256_ab13: (33000000000000*2+32768*4)*131430638427204 = 8674422153422340639930482688 @ 6290688 g = 54568083347468077195523008279609344 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r32_ab13] p2_mem_r32_ab13: (33000000000000*1)*131430638427204 = 4337211068097732000000000000 @ 786336 g = 3410505202443698189952000000000000 gates (program_enforced_limit).

## 5. Paid `H4 = 80.325431 b`, `288`-Core Panel (`H3/H5/H6/H9/H10`), Organizer Checks (`H11`) & Calibration
### 5.1 Declared Factorization & Transfer Heuristic `H4 = 80.325431 b` (`rho_eff >= 0.406126`, `+1.500000 b` Paid)
For charged links `j in {12,11,10}`, `rho_eff = prod_j min(1, rho_j) >= 0.406126` (`+1.300000 b` paid + `+0.200000 b` reserve = **`+1.500000 b` paid inside `P1_G_WIN`**; plus `+0.1742 b` fixed-program cushion -> `+1.6742 b` above EB99). Zero-trie `S7 64x512=32,768` replaces `f88b8365-4678-4d4a-850b-99437f467fbc`'s `F_13=18.790547 b` with `2^28/2^32 = 4.000000 b` (`-14.790547 b` exact!), preserving identical `F_12=65,536` (`m2<32u`)..`F_6` links (`p_win_kp7=5.670557e-15`, `lam_new=55937.0275`).
| Link | Charged (b) | Source / Study |
|---|---:|---|
| `1. F_13(32b)` (`S7 64x512`) | `4.000000` | Exact `2^28/2^32` (`64x512x2^13`); Kreyvium `134.2M` census `f13=ratio {CS['f13_ratio']:.6f}`. |
| `2. F_12(32b) \| F_13(32b)` (`CAP_I12=32`, `m2<32u`) | `16.221700` | `1B` harness (`efeee410c49d`): `14,716` (`EB99=16.221700 b`). `S7` `134.2M` census: `eq12_bw=55`, `f12_bw=123` (`1.469151e-05 \| f13`). |
| `3. F_11(32b) \| F_12(32b)` (`CAP_I11=64`) | `10.938600` | `100M` (`86e78e4df005`): `54,678` (`EB99=10.938600 b`). A2-Joint (`2^36`): `full32 1.0652 (LCB99 0.7863)`. A2-FullF13 (`2^42`): `lo4 0.8301`. |
| `4. F_10(32b) \| F_11(32b)` (`CAP_I10=64`) | `15.159200` | `1B` (`86e78e4df005`): `30,474` (`EB99=15.159200 b`). A2-Joint `lo4..lo16`: `0.9595->0.8124 (LCB99 0.6463)`. |
| `5. Stage-3 Multi-Root (cap=32, B_TUP=64)` | `0.501692` | Cohort-B (`N_B=40,000`, `015d4084ce62`/`1b41fb637d7f`): `31,665/40,000`, `EB97.5=0.501692 b`. |
| `6. R5 / 7. F_6(32b)` | `0.000000 / 32.004239` | Exact `Z_{2^32}` partition + Axis-B (`399.9M` `R5` roots, `alpha=0.025` UCL `32.004239 b`). |
| `8. Paid Transfer + Reserve -> Total` | **`1.300000 + 0.200000 -> 80.325431`** | Exact sum = `80.325431 b` (`lam_new=55937.0275`). |

#### 5.1.1 Named Powered `H4` Floor Studies & Disjoint-Shard `F_10|F_11` / Axis-B `R5` Audits
- Four named own-route studies from `f88b8365-4678-4d4a-850b-99437f467fbc` ground `rho_eff>=0.406126`: (1) Stage A (`2^43`, seed `0xcecafb6e2afe21a8`, `32/32` CPU-verified: `304/19,055,263=1.0671x`); (2) Stage A2-Joint (`2^36`, `0x27f88fe942ada8b1`, `F_11|F_12 full32=1.0652 [LCB99=0.7863]`, `F_10|F_11 lo16=0.8124 [0.6463]`); (3) Stage A2-FullF13 (`2^42`, `0x0587ccaffdf00705`, `n_f13=9,531,956, n_f12=952,942, n_f11_c64=104,572`, `F_11|F_12 lo4=0.8301 [0.6735]`); (4) 4-seed 6-disjoint-shard full-32b `F_10|F_11` audit below (overlap `[2^31,2^36)` excluded; Kish `n_eff` descriptive only, NOT binomial `n`).
| Shard (`F_10\|F_11` Full-32b) | Tid Range | `F_11` | `F_10` | `hw` | `Kish n_eff` | Status |
|---|---|---:|---:|---:|---:|---|
| Seed 0A (`0x2f16c3f1b53da671`) | `[0,2^28)` | `83,944` | `16` | `1` | `1.000` | Retained |
| Seed 0B (`0x2f16c3f1b53da671`) | `[2^28,2^31)` | `486,896` | `8` | `1` | `1.000` | Retained |
| Seed 0 Overlap | `[2^31,2^36)` | `12,936,762` | `208` | `10` | `5.349` | **EXCLUDED** |
| Seed 0C (`0x2f16c3f1b53da671`) | `[2^36,2^37)` | `12,750,452` | `406` | `10` | `2.676` | Retained |
| Seed 1 (`0xb82830cfd59dab5f`) | `[0,1.342B)` | `534,758` | `0` | `0` | `0.000` | Retained |
| Seed 2 (`0x92d2723c1689f9f2`) | `[0,1.342B)` | `510,438` | `0` | `0` | `0.000` | Retained |
| Seed 3 (`0x177c15734b078f42`) | `[0,895M)` | `347,214` | `16` | `1` | `1.000` | Retained |
- **Axis-B (`R5`-Subspace `F_6`, `399.9M` roots, `SHA-256 e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e`):** `0->4: 24,998,501/399,900,672 (-0.0003 b)`, `4->8: 1,606,866 (-0.0405 b)`, `8->12: 95,839 (+0.0675 b)`, `12->16: 5,200 (+0.2040 b)`, `16->18: 1,335 (-0.0383 b)`, `18->20: 343 (-0.0394 b)`, `20->22: 143 (-0.7378 b)`.
- **New `S7 64x512` `m2<32u` Conditioned `F_12|F_13` Census (`N=134,217,728` real `B=1` 148b Kreyvium outers, `SHA-256 710069870b6db6f670b3994008152690f54dc5717475849d0e9418b17a37292a`):** `f13_tot=8,372,184` (`ratio=0.998042`), `eq12_bw=55` (`6.569373e-06 | f13`), **`f12_bw=123` (`1.469151e-05 | f13`, `16.0547 b` pt vs `16.2217 b` EB99)**, `bad_ds0=0`, confirming full-`65,536` `m2<32u` `F_12` recovery under `eq13==0`!

### 5.2 Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Back-Solving Summary
Identical standard-IV Block-0 back-solving map as `f88b8365-4678-4d4a-850b-99437f467fbc` (`16,384/16,384` pass on `U2#0`; `verify_h1_gen_balance.py` exercises live 40R `compress40(IV, B_0)` across all `256` trials).

### 5.3 Archival `288`-Core `2q-SG` Panel (`H3/H5/H6/H9/H10`), Exact `Campbell` Laplace, Sensitivity & Verbatim CSV
- **Panel & MVT Concavity (`SHA-256 = d0a1388c7b2c185e38c4411281d740f9bef1dd93a4aecddb58df411cba7681b8`; note `f88b8365-4678-4d4a-850b-99437f467fbc` prose cited `92796e23...` for its pre-CSV internal serialization):** `96 U0 + 96 U1 + 96 U2`, `r40=520,949`, `F_25=65,233 (0.125220)`, `non_apm=bad0=berr=0` (`64/64` `k6` APM preserved), `R_2q=17.277401x +- 0.58437`, `ANOVA F(2,285)=0.0332`, `TOST90<=0.018516 b`, `Pearson r=-0.061215`. Predecessor `q_LCB=1.551271871732e-05` (`bonf10_beta16_1f=0.427500`). Here `R40_G_MACRO=131430638427204` (`c>=9/14`), `fac_new=184.9064290737`, `lam_new=55937.0275`, `q_LCB_new>=9.972462032563e-06`, **`bonf10_beta16_1f >= 0.427500 >> 0.39`** (`beta16_99=0.430619, Strat10=0.409366, U2_10=0.413350, OS1=0.390735, CS=0.440619`).
- **Exact `Campbell` Compound-Poisson Laplace (`H10`):** `57b` dedup (`birthday=1.141e-08`) + full 64b confirm give deterministically disjoint win sets. `M ~ Binomial(P1_G_WIN, p_win_kp7)`, `Le Cam d_TV=3.172e-10`, `P(Pois(55937.0)>57344) <= 2.393e-08` -> **`d_TV_H10 = 3.566e-08`**. Combined peeled loss `1.569e-5 + 3.566e-08 = 1.573e-05 << EPS_CAP_TOTAL = 5.00e-5`.
- **Sensitivity (vs `107.485393770574` @ `0.427500`):** `+0.00 b -> 0.427500 (PASS)`, `+0.10 b -> 0.405711 (PASS)`, `+0.15 b -> 0.395082 (PASS)`, `+0.1742 b -> 0.390002 (cushion)`, `+0.20 b -> 0.384634 (<0.39)`, `+0.50 b -> 0.325896 (<0.39)`, `H7/H8 10x cap loss (5e-4) -> 0.427050 (PASS)`, `H9 pinned R_c=1 -> <0.39`, `H11 drop all scripts -> 0.427500 (0.000000 b shift)`.
```csv
i,c,sh,seed,tid,rng,R2,st3,r40,f25,e1,e0
0,U0,0,2026122640150001,190310,be5d8bdfa9a07c15,17.24975833,113488,1729,214,1535,194
1,U0,0,2026122640150001,421940,5c95059928eaf82a,17.20405224,112297,1753,230,1532,221
2,U0,0,2026122640150001,723492,facc7f52a835743f,16.4766858,110885,1772,209,1535,237
3,U0,0,2026122640150001,741345,9903f90c277ff054,17.08155777,117802,1856,202,1555,301
4,U0,0,2026122640150001,754498,373b72c5a6ca6c69,17.63691604,116718,1910,242,1690,220
5,U0,0,2026122640150001,999730,d572ec7f2614e87e,16.39174953,110659,1646,210,1418,228
6,U0,1,2026122740150001,124922,73aa6638a55f6493,18.14094066,115104,1830,217,1570,260
7,U0,1,2026122740150001,152223,11e1dff224a9e0a8,16.55147175,113878,1733,218,1483,250
8,U0,1,2026122740150001,215135,b01959aba3f45cbd,18.45351957,115862,1765,217,1512,253
9,U0,1,2026122740150001,722071,4e50d365233ed8d2,18.21056266,113404,1809,238,1563,246
10,U0,1,2026122740150001,910782,ec884d1ea28954e7,18.21997317,121340,1880,252,1637,243
11,U0,1,2026122740150001,1443612,8abfc6d821d3d0fc,17.57088463,116612,1816,266,1582,234
12,U0,2,2026122840150001,86550,28f74091a11e4d11,16.68569484,117024,1790,216,1561,229
13,U0,2,2026122840150001,140534,c72eba4b2068c926,16.41660748,114893,1766,226,1513,253
14,U0,2,2026122840150001,148281,656634049fb3453b,16.77615017,118793,1847,253,1630,217
15,U0,2,2026122840150001,526973,039dadbe1efdc150,17.39654356,111925,1737,226,1530,207
16,U0,2,2026122840150001,605567,a1d527779e483d65,17.08911379,122049,1948,240,1696,252
17,U0,2,2026122840150001,1082086,400ca1311d92b97a,17.87886679,114829,1771,241,1557,214
18,U0,3,2026122940150001,22973,de441aea9cdd358f,17.39961135,112918,1795,200,1522,273
19,U0,3,2026122940150001,72775,7c7b94a41c27b1a4,18.37805792,118646,1819,214,1567,252
20,U0,3,2026122940150001,75956,1ab30e5d9b722db9,17.63988518,118516,1870,243,1635,235
21,U0,3,2026122940150001,112426,b8ea88171abca9ce,17.06526199,115988,1782,225,1528,254
22,U0,3,2026122940150001,152701,572201d09a0725e3,16.56535571,116413,1852,214,1638,214
23,U0,3,2026122940150001,197820,f5597b8a1951a1f8,16.57261087,119410,1918,231,1693,225
24,U0,4,2026122a40150001,239597,9390f543989c1e0d,18.37563131,112897,1767,231,1536,231
25,U0,4,2026122a40150001,382919,31c86efd17e69a22,18.54896622,117441,1866,247,1616,250
26,U0,4,2026122a40150001,412845,cfffe8b697311637,16.77325008,119024,1862,222,1633,229
27,U0,4,2026122a40150001,423536,6e376270167b924c,17.19929766,114706,1785,202,1536,249
28,U0,4,2026122a40150001,424286,0c6edc2995c60e61,16.49583728,116799,1821,209,1581,240
29,U0,4,2026122a40150001,650308,aaa655e315108a76,18.45048138,115046,1781,201,1520,261
30,U0,5,2026122b40150001,15954,48ddcf9c945b068b,17.36955492,111854,1831,231,1577,254
31,U0,5,2026122b40150001,107936,e715495613a582a0,16.53404159,112480,1696,238,1435,261
32,U0,5,2026122b40150001,438994,854cc30f92effeb5,17.55494397,113750,1818,215,1596,222
33,U0,5,2026122b40150001,598633,23843cc9123a7aca,18.25745739,117773,1822,246,1572,250
34,U0,5,2026122b40150001,724618,c1bbb6829184f6df,17.45164536,112185,1662,197,1488,174
35,U0,5,2026122b40150001,730768,5ff3303c10cf72f4,17.55062342,115667,1815,210,1595,220
36,U0,6,2026122c40150001,169488,fe2aa9f59019ef09,16.47703598,114274,1823,216,1613,210
37,U0,6,2026122c40150001,189912,9c6223af0f646b1e,17.17518446,113263,1705,217,1485,220
38,U0,6,2026122c40150001,687084,3a999d688eaee733,18.49530461,111173,1768,200,1517,251
39,U0,6,2026122c40150001,856159,d8d117220df96348,16.64462003,113656,1878,233,1621,257
40,U0,6,2026122c40150001,1088228,770890db8d43df5d,17.26850537,116426,1809,218,1496,313
41,U0,6,2026122c40150001,1131253,15400a950c8e5b72,16.88268426,121442,1841,206,1601,240
42,U0,7,2026122d40150001,389867,b377844e8bd8d787,17.15605271,122305,1895,241,1629,266
43,U0,7,2026122d40150001,493255,51aefe080b23539c,17.2150509,117169,1793,228,1511,282
44,U0,7,2026122d40150001,746359,efe677c18a6dcfb1,16.56130642,115591,1820,221,1570,250
45,U0,7,2026122d40150001,808228,8e1df17b09b84bc6,17.97979798,118756,1885,247,1622,263
46,U0,7,2026122d40150001,975623,2c556b348902c7db,17.6509233,115282,1816,212,1585,231
47,U0,7,2026122d40150001,996353,ca8ce4ee084d43f0,18.50201231,113799,1735,215,1461,274
48,U0,8,2026122e40150001,352042,68c45ea78797c005,18.25539575,112171,1796,209,1547,249
49,U0,8,2026122e40150001,508266,06fbd86106e23c1a,17.52600221,115250,1791,234,1551,240
50,U0,8,2026122e40150001,774341,a533521a862cb82f,16.92638297,117605,1848,237,1606,242
51,U0,8,2026122e40150001,844582,436acbd405773444,16.75511955,113853,1778,227,1565,213
52,U0,8,2026122e40150001,1012895,e1a2458d84c1b059,17.55263573,113233,1728,231,1507,221
53,U0,8,2026122e40150001,1653009,7fd9bf47040c2c6e,16.80734099,115608,1837,241,1609,228
54,U0,8,2026122e40150001,1759529,1e1139008356a883,17.42676768,120983,1855,227,1599,256
55,U0,8,2026122e40150001,1891729,bc48b2ba02a12498,16.7905816,114559,1818,220,1605,213
56,U0,9,2026122f40150001,97272,5a802c7381eba0ad,16.78866793,117474,1889,259,1670,219
57,U0,9,2026122f40150001,123663,f8b7a62d01361cc2,17.89575442,112379,1753,220,1529,224
58,U0,9,2026122f40150001,174720,96ef1fe6808098d7,16.77516868,116359,1832,228,1569,263
59,U0,9,2026122f40150001,224482,3526999fffcb14ec,17.1297891,117856,1756,204,1525,231
60,U0,9,2026122f40150001,271407,d35e13597f159101,18.24092487,112011,1753,256,1494,259
61,U0,9,2026122f40150001,535053,71958d12fe600d16,18.03527462,117298,1853,232,1600,253
62,U0,9,2026122f40150001,597182,0fcd06cc7daa892b,16.76907749,118868,1884,211,1676,208
63,U0,9,2026122f40150001,1048769,ae048085fcf50540,17.58250473,120324,1813,205,1595,218
64,U0,10,2026123040150001,49238,4c3bfa3f7c3f8155,17.78665562,114871,1810,199,1581,229
65,U0,10,2026123040150001,239985,ea7373f8fb89fd6a,17.42299953,112032,1713,229,1486,227
66,U0,10,2026123040150001,250801,88aaedb27ad4797f,16.6971078,113336,1745,222,1563,182
67,U0,10,2026123040150001,453251,26e2676bfa1ef594,16.70225694,114344,1724,226,1525,199
68,U0,10,2026123040150001,696767,c519e125796971a9,17.74706045,114514,1803,230,1556,247
69,U0,10,2026123040150001,759608,63515adef8b3edbe,18.56283539,113466,1749,215,1521,228
70,U0,10,2026123040150001,1081166,0188d49877fe69d3,17.55898832,118468,1843,242,1595,248
71,U0,10,2026123040150001,1108464,9fc04e51f748e5e8,17.38379893,114762,1804,219,1536,268
72,U0,11,2026123140150001,136511,3df7c80b769361fd,17.84811001,116327,1832,229,1587,245
73,U0,11,2026123140150001,228756,dc2f41c4f5ddde12,17.85247001,111926,1707,212,1490,217
74,U0,11,2026123140150001,324712,7a66bb7e75285a27,17.31723485,111823,1743,218,1470,273
75,U0,11,2026123140150001,721316,189e3537f472d63c,16.93783539,114560,1694,229,1461,233
76,U0,11,2026123140150001,793711,b6d5aef173bd5251,16.9751815,114988,1758,191,1564,194
77,U0,11,2026123140150001,1042008,550d28aaf307ce66,16.57226562,116664,1839,240,1587,252
78,U0,11,2026123140150001,1112329,f344a26472524a7b,16.70374152,111469,1771,202,1565,206
79,U0,11,2026123140150001,1216343,917c1c1df19cc690,17.08057134,114597,1841,230,1596,245
80,U0,12,2026123240150001,111123,2fb395d770e742a5,17.85511364,114569,1788,218,1511,277
81,U0,12,2026123240150001,248913,cdeb0f90f031beba,17.27943497,116488,1843,218,1583,260
82,U0,12,2026123240150001,271768,6c22894a6f7c3acf,17.6470565,114542,1758,204,1506,252
83,U0,12,2026123240150001,336048,0a5a0303eec6b6e4,16.60683988,117647,1871,245,1631,240
84,U0,12,2026123240150001,422433,a8917cbd6e1132f9,18.03870739,116678,1794,253,1572,222
85,U0,12,2026123240150001,737203,46c8f676ed5baf0e,17.63315775,111802,1723,216,1454,269
86,U0,12,2026123240150001,959178,e50070306ca62b23,16.44156408,111455,1743,203,1531,212
87,U0,12,2026123240150001,1135214,8337e9e9ebf0a738,17.14804293,119011,1908,251,1695,213
88,U0,13,2026123340150001,688261,216f63a36b3b234d,16.90198864,110598,1783,207,1571,212
89,U0,13,2026123340150001,721060,bfa6dd5cea859f62,17.56019176,111982,1790,241,1592,198
90,U0,13,2026123340150001,1083700,5dde571669d01b77,16.96816801,113791,1746,226,1540,206
91,U0,13,2026123340150001,1250938,fc15d0cfe91a978c,16.40928819,117164,1864,209,1575,289
92,U0,13,2026123340150001,1270458,9a4d4a89686513a1,17.65916982,118201,1844,237,1636,208
93,U0,13,2026123340150001,1465476,3884c442e7af8fb6,17.16366793,120384,1896,208,1682,214
94,U0,13,2026123340150001,1483529,d6bc3dfc66fa0bcb,17.52833018,118505,1861,219,1624,237
95,U0,13,2026123340150001,1576894,74f3b7b5e64487e0,17.43607955,118756,1969,245,1689,280
96,U1,0,2026132640150001,1525176,132b316f658f03f5,17.75508996,114274,1742,224,1522,220
97,U1,0,2026132640150001,5232713,b162ab28e4d9800a,17.27722538,115955,1850,229,1615,235
98,U1,0,2026132640150001,6629322,4f9a24e26423fc1f,17.88289141,115868,1799,213,1551,248
99,U1,0,2026132640150001,6684006,edd19e9be36e7834,16.5323548,113613,1787,209,1553,234
100,U1,0,2026132640150001,7625041,8c09185562b8f449,17.44547033,117620,1791,214,1529,262
101,U1,0,2026132640150001,10881582,2a40920ee203705e,18.33447759,112930,1772,219,1543,229
102,U1,1,2026132740150001,2554878,c8780bc8614dec73,18.33309659,112357,1661,230,1468,193
103,U1,1,2026132740150001,10115275,66af8581e0986888,17.54473445,120443,1824,220,1628,196
104,U1,1,2026132740150001,11547439,04e6ff3b5fe2e49d,17.06094145,121886,1965,254,1692,273
105,U1,1,2026132740150001,14652389,a31e78f4df2d60b2,17.55273438,118403,1850,209,1589,261
106,U1,1,2026132740150001,17547844,4155f2ae5e77dcc7,17.18141375,119205,1813,220,1585,228
107,U1,1,2026132740150001,17733147,df8d6c67ddc258dc,17.74996054,111017,1710,200,1458,252
108,U1,2,2026132840150001,745228,7dc4e6215d0cd4f1,16.56826073,116115,1884,254,1617,267
109,U1,2,2026132840150001,5799159,1bfc5fdadc575106,17.71060211,118585,1873,241,1632,241
110,U1,2,2026132840150001,6408036,ba33d9945ba1cd1b,17.17725103,115371,1829,226,1635,194
111,U1,2,2026132840150001,7244300,586b534ddaec4930,16.54710188,116900,1890,212,1674,216
112,U1,2,2026132840150001,7931013,f6a2cd075a36c545,17.43150253,112712,1776,229,1493,283
113,U1,2,2026132840150001,8189023,94da46c0d981415a,16.93001795,115369,1860,227,1590,270
114,U1,3,2026132940150001,5881459,3311c07a58cbbd6f,17.30977746,115102,1802,240,1616,186
115,U1,3,2026132940150001,7121371,d1493a33d8163984,17.66224747,116887,1781,213,1590,191
116,U1,3,2026132940150001,7993705,6f80b3ed5760b599,17.74593592,115794,1822,244,1590,232
117,U1,3,2026132940150001,9294986,0db82da6d6ab31ae,17.45111269,115692,1826,226,1562,264
118,U1,3,2026132940150001,10258220,abefa76055f5adc3,16.85603101,117823,1897,230,1634,263
119,U1,3,2026132940150001,10557132,4a272119d54029d8,17.32307449,113002,1791,216,1552,239
120,U1,4,2026132a40150001,2017439,e85e9ad3548aa5ed,17.57008562,121876,1920,261,1662,258
121,U1,4,2026132a40150001,3291778,8696148cd3d52202,18.00461648,124731,1919,250,1656,263
122,U1,4,2026132a40150001,9088254,24cd8e46531f9e17,16.72837753,112294,1716,248,1492,224
123,U1,4,2026132a40150001,9825883,c30507ffd26a1a2c,17.31987847,114313,1821,219,1614,207
124,U1,4,2026132a40150001,13081240,613c81b951b49641,17.82709912,121364,1941,265,1660,281
125,U1,4,2026132a40150001,13243637,ff73fb72d0ff1256,17.56668245,113228,1699,227,1427,272
126,U1,5,2026132b40150001,158819,9dab752c50498e6b,17.671875,116306,1828,244,1567,261
127,U1,5,2026132b40150001,3320296,3be2eee5cf940a80,18.57357757,113862,1763,237,1530,233
128,U1,5,2026132b40150001,5759665,da1a689f4ede8695,16.52148438,117513,1833,225,1541,292
129,U1,5,2026132b40150001,6758549,7851e258ce2902aa,17.34098801,116635,1859,215,1614,245
130,U1,5,2026132b40150001,6978382,16895c124d737ebf,17.14468908,119390,1863,247,1645,218
131,U1,5,2026132b40150001,7252077,b4c0d5cbccbdfad4,16.75458688,121261,1895,248,1681,214
132,U1,6,2026132c40150001,187376,52f84f854c0876e9,16.38421323,115261,1881,233,1645,236
133,U1,6,2026132c40150001,3057772,f12fc93ecb52f2fe,17.16429924,110652,1763,233,1534,229
134,U1,6,2026132c40150001,3536608,8f6742f84a9d6f13,16.87343158,120364,1874,242,1666,208
135,U1,6,2026132c40150001,6322083,2d9ebcb1c9e7eb28,17.19883898,114190,1772,201,1575,197
136,U1,6,2026132c40150001,9500176,cbd6366b4932673d,17.05255189,113146,1717,217,1501,216
137,U1,6,2026132c40150001,10126984,6a0db024c87ce352,17.16962595,113992,1870,243,1622,248
138,U1,7,2026132d40150001,774752,084529de47c75f67,17.26919586,120029,1885,248,1610,275
139,U1,7,2026132d40150001,1783715,a67ca397c711db7c,17.17936198,112085,1793,251,1570,223
140,U1,7,2026132d40150001,3851069,44b41d51465c5791,17.42576152,115359,1808,234,1562,246
141,U1,7,2026132d40150001,6870340,e2eb970ac5a6d3a6,16.71575126,115949,1779,217,1572,207
142,U1,7,2026132d40150001,8401173,812310c444f14fbb,17.11831203,114477,1797,239,1555,242
143,U1,7,2026132d40150001,9066414,1f5a8a7dc43bcbd0,16.76198509,115047,1747,219,1520,227
144,U1,8,2026132e40150001,388897,bd920437438647e5,16.53040661,114898,1767,218,1564,203
145,U1,8,2026132e40150001,1198719,5bc97df0c2d0c3fa,16.52985421,116884,1833,256,1622,211
146,U1,8,2026132e40150001,1769703,fa00f7aa421b400f,16.42741872,116099,1889,253,1633,256
147,U1,8,2026132e40150001,4137374,98387163c165bc24,16.73812342,115629,1758,217,1539,219
148,U1,8,2026132e40150001,5570685,366feb1d40b03839,16.85521721,115354,1751,201,1533,218
149,U1,8,2026132e40150001,8959105,d4a764d6bffab44e,18.58558239,118108,1849,235,1532,317
150,U1,8,2026132e40150001,9258625,72dede903f453063,17.62819602,116834,1761,227,1544,217
151,U1,8,2026132e40150001,11794060,11165849be8fac78,17.20507812,114230,1767,226,1573,194
152,U1,9,2026132f40150001,705692,af4dd2033dda288d,17.64026989,117442,1742,210,1524,218
153,U1,9,2026132f40150001,995435,4d854bbcbd24a4a2,17.71534683,118571,1843,235,1603,240
154,U1,9,2026132f40150001,1984726,ebbcc5763c6f20b7,16.53553109,116251,1800,231,1580,220
155,U1,9,2026132f40150001,2188629,89f43f2fbbb99ccc,16.85547861,118105,1823,232,1586,237
156,U1,9,2026132f40150001,2998417,282bb8e93b0418e1,17.21279198,118145,1817,226,1587,230
157,U1,9,2026132f40150001,3218052,c66332a2ba4e94f6,16.62721946,111109,1696,215,1425,271
158,U1,9,2026132f40150001,3265234,649aac5c3999110b,16.96217053,112754,1747,214,1542,205
159,U1,9,2026132f40150001,4044284,02d22615b8e38d20,17.97624684,113761,1795,235,1527,268
160,U1,10,2026133040150001,1843799,a1099fcf382e0935,16.59652679,113669,1753,242,1538,215
161,U1,10,2026133040150001,5887138,3f411988b778854a,17.60392992,122581,1921,270,1675,246
162,U1,10,2026133040150001,5952710,dd78934236c3015f,16.38121942,119279,1881,230,1645,236
163,U1,10,2026133040150001,8133203,7bb00cfbb60d7d74,18.4749053,116358,1838,212,1586,252
164,U1,10,2026133040150001,8474575,19e786b53557f989,17.18183791,114208,1756,211,1534,222
165,U1,10,2026133040150001,14122855,b81f006eb4a2759e,16.61886443,114980,1742,204,1536,206
166,U1,10,2026133040150001,14437967,56567a2833ecf1b3,16.76274463,112939,1750,195,1518,232
167,U1,10,2026133040150001,18221994,f48df3e1b3376dc8,16.68862453,116844,1852,232,1644,208
168,U1,11,2026133140150001,1645738,92c56d9b3281e9dd,17.34147629,115737,1842,234,1621,221
169,U1,11,2026133140150001,2066317,30fce754b1cc65f2,16.79545455,114009,1752,203,1488,264
170,U1,11,2026133140150001,2340429,cf34610e3116e207,17.36191998,115455,1737,235,1515,222
171,U1,11,2026133140150001,6074118,6d6bdac7b0615e1c,17.01608862,114814,1798,232,1560,238
172,U1,11,2026133140150001,6744856,0ba354812fabda31,17.54845328,114160,1901,216,1655,246
173,U1,11,2026133140150001,6896483,a9dace3aaef65646,16.50422684,117272,1818,240,1605,213
174,U1,11,2026133140150001,7346917,481247f42e40d25b,17.44191919,115224,1824,204,1547,277
175,U1,11,2026133140150001,7583379,e649c1adad8b4e70,16.98855252,116086,1923,256,1681,242
176,U1,12,2026133240150001,680313,84813b672cd5ca85,17.2823548,110404,1663,199,1434,229
177,U1,12,2026133240150001,5194173,22b8b520ac20469a,17.21154908,115453,1820,223,1552,268
178,U1,12,2026133240150001,5323171,c0f02eda2b6ac2af,17.51008128,111609,1774,211,1536,238
179,U1,12,2026133240150001,6520788,5f27a893aab53ec4,16.39059541,112290,1800,236,1542,258
180,U1,12,2026133240150001,8417420,fd5f224d29ffbad9,17.3049637,118783,1818,219,1602,216
181,U1,12,2026133240150001,15132880,9b969c06a94a36ee,17.02469026,117070,1822,236,1621,201
182,U1,12,2026133240150001,15207507,39ce15c02894b303,17.13681739,113363,1757,248,1542,215
183,U1,12,2026133240150001,15440621,d8058f79a7df2f18,16.49843158,120392,1872,211,1653,219
184,U1,13,2026133340150001,1679336,763d09332729ab2d,17.40447443,120990,1948,255,1676,272
185,U1,13,2026133340150001,4143772,147482eca6742742,17.81640625,120437,1884,231,1679,205
186,U1,13,2026133340150001,6395256,b2abfca625bea357,17.91456558,116794,1852,254,1648,204
187,U1,13,2026133340150001,9743679,50e3765fa5091f6c,17.75003946,113780,1759,208,1491,268
188,U1,13,2026133340150001,9867253,ef1af01924539b81,17.65660511,111067,1706,221,1493,213
189,U1,13,2026133340150001,12301028,8d5269d2a39e1796,17.89356455,117594,1788,238,1581,207
190,U1,13,2026133340150001,14353166,2b89e38c22e893ab,16.76859414,113018,1782,220,1566,216
191,U1,13,2026133340150001,19826217,c9c15d45a2330fc0,17.51519097,113888,1768,227,1489,279
192,U2,0,2026142640150001,13201247,67f8d6ff217d8bd5,16.57813486,121491,1889,242,1624,265
193,U2,0,2026142640150001,233684211,063050b8a0c807ea,17.35243056,113104,1738,219,1486,252
194,U2,0,2026142640150001,821215111,a467ca72201283ff,17.87774227,112924,1742,233,1502,240
195,U2,0,2026142640150001,839441718,429f442b9f5d0014,17.12429964,119664,1860,230,1651,209
196,U2,0,2026142640150001,951928974,e0d6bde51ea77c29,16.4398477,116324,1890,238,1610,280
197,U2,0,2026142640150001,974276219,7f0e379e9df1f83e,17.43260732,119658,1845,226,1654,191
198,U2,1,2026142740150001,16752646,1d45b1581d3c7453,16.73934659,122083,1868,235,1651,217
199,U2,1,2026142740150001,60092664,bb7d2b119c86f068,17.14646465,117224,1856,224,1614,242
200,U2,1,2026142740150001,77744217,59b4a4cb1bd16c7d,18.40494792,119858,1943,255,1679,264
201,U2,1,2026142740150001,246314206,f7ec1e849b1be892,16.46952928,113630,1733,190,1502,231
202,U2,1,2026142740150001,274251833,9623983e1a6664a7,16.9550584,114672,1770,224,1575,195
203,U2,1,2026142740150001,338806964,345b11f799b0e0bc,17.68608941,118472,1822,265,1578,244
204,U2,2,2026142840150001,45001564,d2928bb118fb5cd1,17.81423611,116853,1789,267,1572,217
205,U2,2,2026142840150001,62585668,70ca056a9845d8e6,17.04753591,115725,1732,196,1454,278
206,U2,2,2026142840150001,129703996,0f017f24179054fb,16.37910354,111786,1764,199,1539,225
207,U2,2,2026142840150001,188154171,ad38f8dd96dad110,16.93982797,115535,1751,225,1546,205
208,U2,2,2026142840150001,271776366,4b70729716254d25,18.48626894,121217,1860,224,1593,267
209,U2,2,2026142840150001,319187013,e9a7ec50956fc93a,18.54849274,114099,1797,218,1558,239
210,U2,3,2026142940150001,95850976,87df660a14ba454f,17.06676136,115466,1843,214,1554,289
211,U2,3,2026142940150001,149929734,2616dfc39404c164,17.48281645,120104,1853,238,1619,234
212,U2,3,2026142940150001,246176219,c44e597d134f3d79,17.35795455,109682,1749,220,1529,220
213,U2,3,2026142940150001,252734947,6285d3369299b98e,17.2022964,112619,1789,215,1549,240
214,U2,3,2026142940150001,278752305,00bd4cf011e435a3,17.78156566,118141,1866,212,1610,256
215,U2,3,2026142940150001,390390364,9ef4c6a9912eb1b8,16.57805595,116951,1875,226,1599,276
216,U2,4,2026142a40150001,10781597,3d2c406310792dcd,17.34678819,114569,1755,221,1521,234
217,U2,4,2026142a40150001,96078953,db63ba1c8fc3a9e2,17.25854246,110222,1725,212,1487,238
218,U2,4,2026142a40150001,263326346,799b33d60f0e25f7,17.22595092,117995,1843,218,1594,249
219,U2,4,2026142a40150001,393928281,17d2ad8f8e58a20c,16.44874527,111617,1786,231,1568,218
220,U2,4,2026142a40150001,487297315,b60a27490da31e21,18.16520676,116088,1850,227,1619,231
221,U2,4,2026142a40150001,538621332,5441a1028ced9a36,17.15791706,119270,1823,260,1598,225
222,U2,5,2026142b40150001,48040985,f2791abc0c38164b,17.6899858,119721,1888,222,1637,251
223,U2,5,2026142b40150001,127467369,90b094758b829260,16.43686869,114724,1781,208,1510,271
224,U2,5,2026142b40150001,155884287,2ee80e2f0acd0e75,18.5058791,115758,1775,205,1523,252
225,U2,5,2026142b40150001,177213489,cd1f87e88a178a8a,16.48812835,119088,1770,216,1527,243
226,U2,5,2026142b40150001,291733357,6b5701a20962069f,16.38242779,114575,1809,220,1537,272
227,U2,5,2026142b40150001,314535033,098e7b5b88ac82b4,18.59363163,119916,1935,225,1675,260
228,U2,6,2026142c40150001,85710954,a7c5f51507f6fec9,16.4437934,117619,1908,254,1661,247
229,U2,6,2026142c40150001,131839289,45fd6ece87417ade,17.73745265,108934,1795,220,1568,227
230,U2,6,2026142c40150001,236319912,e434e888068bf6f3,16.50603693,116355,1843,214,1621,222
231,U2,6,2026142c40150001,238047237,826c624185d67308,16.5331834,115432,1790,192,1576,214
232,U2,6,2026142c40150001,260326230,20a3dbfb0520ef1d,16.85318517,114722,1769,215,1547,222
233,U2,6,2026142c40150001,269926657,bedb55b4846b6b32,16.93753946,119292,1852,239,1617,235
234,U2,7,2026142d40150001,97478736,5d12cf6e03b5e747,17.52103062,117595,1836,231,1616,220
235,U2,7,2026142d40150001,135000582,fb4a49278300635c,17.23674242,113506,1772,249,1509,263
236,U2,7,2026142d40150001,193939648,9981c2e1024adf71,16.49240945,115896,1819,251,1602,217
237,U2,7,2026142d40150001,255299122,37b93c9a81955b86,16.50250552,117801,1834,241,1599,235
238,U2,7,2026142d40150001,272221943,d5f0b65400dfd79b,18.17268387,117805,1780,248,1530,250
239,U2,7,2026142d40150001,362115338,7428300d802a53b0,17.17589962,117827,1811,229,1603,208
240,U2,8,2026142e40150001,28264673,125fa9c6ff74cfc5,17.02899108,118403,1871,222,1625,246
241,U2,8,2026142e40150001,133614567,b09723807ebf4bda,17.12649444,117026,1797,211,1609,188
242,U2,8,2026142e40150001,312068216,4ece9d39fe09c7ef,18.45407197,116502,1810,221,1562,248
243,U2,8,2026142e40150001,368759840,ed0616f37d544404,17.80439157,112668,1724,217,1494,230
244,U2,8,2026142e40150001,417275078,8b3d90acfc9ec019,17.9302399,116576,1823,235,1570,253
245,U2,8,2026142e40150001,464789877,29750a667be93c2e,17.730814,117476,1855,216,1647,208
246,U2,8,2026142e40150001,484164485,c7ac841ffb33b843,16.5878709,112134,1760,189,1542,218
247,U2,8,2026142e40150001,842949703,65e3fdd97a7e3458,18.21863163,114949,1787,217,1536,251
248,U2,9,2026142f40150001,127181287,041b7792f9c8b06d,17.94101168,121837,1807,211,1525,282
249,U2,9,2026142f40150001,387284151,a252f14c79132c82,17.00293955,114779,1841,229,1599,242
250,U2,9,2026142f40150001,410659518,408a6b05f85da897,17.90617109,118497,1939,256,1703,236
251,U2,9,2026142f40150001,515837741,dec1e4bf77a824ac,17.53215751,115157,1751,218,1512,239
252,U2,9,2026142f40150001,520986389,7cf95e78f6f2a0c1,17.85316051,110242,1729,203,1446,283
253,U2,9,2026142f40150001,574448727,1b30d832763d1cd6,17.59844539,112338,1820,232,1587,233
254,U2,9,2026142f40150001,725332110,b96851ebf58798eb,17.74571891,116193,1799,217,1573,226
255,U2,9,2026142f40150001,767945211,579fcba574d21500,17.70286853,118334,1838,212,1599,239
256,U2,10,2026143040150001,105117371,f5d7455ef41c9115,17.19295494,113555,1816,229,1534,282
257,U2,10,2026143040150001,122562930,940ebf1873670d2a,16.46621488,116140,1787,219,1552,235
258,U2,10,2026143040150001,420573592,324638d1f2b1893f,17.26080137,111813,1760,229,1561,199
259,U2,10,2026143040150001,430545514,d07db28b71fc0554,17.58218908,118264,1791,245,1535,256
260,U2,10,2026143040150001,434104522,6eb52c44f1468169,17.38754735,118024,1911,236,1633,278
261,U2,10,2026143040150001,519460050,0ceca5fe7090fd7e,16.93477746,114375,1773,220,1558,215
262,U2,10,2026143040150001,596251493,ab241fb7efdb7993,18.05772569,112544,1767,259,1505,262
263,U2,10,2026143040150001,662041190,495b99716f25f5a8,17.0641276,113346,1794,245,1608,186
264,U2,11,2026143140150001,29547671,e793132aee7071bd,17.30808081,113245,1749,207,1502,247
265,U2,11,2026143140150001,51946810,85ca8ce46dbaedd2,17.22378078,117741,1864,218,1599,265
266,U2,11,2026143140150001,99415518,2402069ded0569e7,16.96868095,118798,1846,245,1618,228
267,U2,11,2026143140150001,109834698,c23980576c4fe5fc,17.50844381,116592,1849,237,1619,230
268,U2,11,2026143140150001,117159266,6070fa10eb9a6211,16.70716935,117862,1877,218,1648,229
269,U2,11,2026143140150001,233586528,fea873ca6ae4de26,18.53810567,112889,1755,231,1495,260
270,U2,11,2026143140150001,493259246,9cdfed83ea2f5a3b,17.46277225,117143,1763,226,1506,257
271,U2,11,2026143140150001,632074368,3b17673d6979d650,16.54348169,119084,1914,224,1637,277
272,U2,12,2026143240150001,34909080,d94ee0f6e8c45265,16.77217487,113921,1791,239,1562,229
273,U2,12,2026143240150001,49779445,77865ab0680ece7a,16.68748027,113549,1777,241,1570,207
274,U2,12,2026143240150001,79810569,15bdd469e7594a8f,16.4407848,118192,1887,233,1634,253
275,U2,12,2026143240150001,93601352,b3f54e2366a3c6a4,18.42092803,112292,1655,206,1418,237
276,U2,12,2026143240150001,180843520,522cc7dce5ee42b9,17.20747514,117723,1810,212,1627,183
277,U2,12,2026143240150001,304513767,f06441966538bece,16.56612512,117296,1801,275,1586,215
278,U2,12,2026143240150001,321336538,8e9bbb4fe4833ae3,17.34777462,116344,1726,237,1486,240
279,U2,12,2026143240150001,459143122,2cd3350963cdb6f8,16.7029869,114738,1810,217,1544,266
280,U2,13,2026143340150001,19615419,cb0aaec2e318330d,17.34548611,113242,1750,223,1491,259
281,U2,13,2026143340150001,158324326,6942287c6262af22,17.11699021,117564,1891,245,1590,301
282,U2,13,2026143340150001,220679147,0779a235e1ad2b37,16.47737137,120013,1887,242,1655,232
283,U2,13,2026143340150001,456688274,a5b11bef60f7a74c,16.53236466,113125,1757,231,1565,192
284,U2,13,2026143340150001,498535367,43e895a8e0422361,16.43404751,111890,1768,212,1545,223
285,U2,13,2026143340150001,526690389,e2200f625f8c9f76,17.77400963,112848,1677,213,1473,204
286,U2,13,2026143340150001,569165074,8057891bded71b8b,16.69470585,117840,1911,232,1691,220
287,U2,13,2026143340150001,579283003,1e8f02d55e2197a0,16.87950304,112182,1805,231,1595,210
```

### 5.4 Seven Deterministic Organizer-Executed Checks (`41,621 B <= 65,536 B`, All `256` Trials, `<= 4 s`, `PYTHONHASHSEED=0==1`, Enters No Bound)
1. **`r40-s7-64x512-cube`** (`verify_s7_64x512_cube.py`, `0.11 s`, `ac7cf8f8fd4539b2`) Tr0: `{"nd9":8,"nd13":16,"nd12":512,"k_tot":32768,"p_f14_ok":64,"lo9_ok":64,"rx_ok":64,"d4_ok":64,"has_3ffd843f":1,"has_4001843f":0,"complete":1,"exp40_ok":4,"exp40_bad":0}`
2. **`r40-s7-h4-f12-parity`** (`verify_h4_f12_parity.py`, `0.15 s`, `140a6b2d76bb1131`) Tr0: `{"f12_vm_pop":14,"bw_ub_exp":14,"t512_img6":32768,"t512_img7":32768,"t512_bad":0,"h4_s7_b":80.325431,"lam_new":55937.0275,"eq12_max_steps":395392,"eq12_max_chunks":90384,"img67_parity":1,"complete":1}`
3. **`r40-s7-mem-and-stack`** (`verify_r40_mem_and_stack.py`, `0.03 s`, `cf694d3348819cf1`) Tr0: `{"m_cores":57344,"text_bytes":90726,"bss_bytes":948100,"bss_match":1,"eh_frame_bytes":0,"alloc_sum":1039166,"stack_bytes":4664,"peak_ram_bytes":1044854,"headroom_bytes":3722,"fits_mem20":1,"local_arr_hits":0,"oob":0,"advice_bytes":0,"complete":1}`
4. **`r40-s7-h1-gen-balance`** (`verify_h1_gen_balance.py`, `0.59 s`, `b8d38170de88a82b`) Tr0: `{"n_draws":64,"p1_cc_sum4":1,"r38_fn":0,"kp7_hits":1,"marg_a38_lo2":20,"marg_a39_lo2":16,"joint_lo2":5,"complete":1,"sub_u8":1.792e-06,"wd_m12":1.856e-11,"r38_u8":1.169e-06,"cheb_a32":6.282e-12,"cheb_g1":1.273e-05,"bdet_g1_sw":1870,"cheb_hit":6.27e-12,"peeled_ok":1}`
5. **`r40-s7-h6-panel-provenance`** (`verify_h6_panel_provenance.py`, `0.22 s`, `182a228c4d3585f0`) Tr0: `{"prov_ok":288,"panel_digest_ok":1,"anova_f":0.0332,"tost90_max_b":0.018516,"bonf10_beta16_1f":0.4275,"beta16_99_1f":0.430619,"strat_beta_99_1f":0.409366,"u2_beta_99_1f":0.41335,"bonf10_os_1f":0.390735,"cs_floor_1f":0.440619,"pearson_r":-0.061215,"mvt_c_ge_9_14":1,"bonf10_new_mvt_lb":0.4275,"bonf10_new_direct":0.427501,"beats_039":1,"complete":1}`
6. **`r40-s7-kreyvium-and-lazydag4`** (`verify_kreyvium_and_lazydag4.py`, `0.04 s`, `31f2f3af556c5c81`) Tr0: `{"krey_init_g":16128,"krey_outer_g":2368,"lazy_hoist_g":10760,"lazy_bit_g":71,"lazy_lo6_g":426,"eq13_force_rcb_g":47,"eq12_max_steps":395392,"eq12_max_g":17397248,"lfsr8_period":255,"lfsr12_period":4095,"force_ok":16,"force_bad":0,"complete":1}`
7. **`r40-s7-ledger-circuits`** (`verify_ledger_circuits_and_caps.py`, `0.04 s`, `9645262a914d708b`) Tr0: `{"a3a_32b_64_g":2107165,"r38_slice_64_g":23930,"r38_7in_k6v_g":824,"ce_draw_32b_bi16_g":317,"ce_mrg_32b_g":221,"oe_sort_1024_ces":24063,"oe_merge_4096_896_ces":27841,"ab7_w32_g":12542,"ab7_w16_g":6398,"ab13_r256_g":6290688,"oe_ctrl_unit_g":127,"oe_wb_bits":45,"srt8_ok":1,"adj_ok":1,"complete":1}`

### 5.5 Companion `sha256-r31-prefix-v1` Calibration Summary (Outside `R=40` Manifest)
Pre-declared 12-seed `sha256-r31-prefix-v1` benchmark (`M=2^20`, `mem=26`, `D_31=43,779`, `12/12` verified collisions, `predeclared_prediction.json` SHA-256 `41b18e69...`): v3 `--addressed-memory` realized `46.883524` vs predicted `46.831470 log2 D_31` (`1.0367x`, `+0.0521 b`, KS `p>0.80`).

## 6. Measured Freestanding Compilation, Verbatim `size -A`, `.su` Chain & Live C KAT Receipts
- **Command:** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -fstack-usage -c r40_s7_32768_kp7_m14.c -o r40_s7_32768_kp7_m14.o` -> PASS (`0` warnings, `nm -u` EMPTY, `0` local arrays).
- **Deepest `.su` call-chain (`4,664 B` + `1,024 B` regs = `5,688 B`):** `r40_s7_32768_attack:16 + phase2_online_p2:48 + run_subwindow_p2:464 + run_sw_batch_p2:272 + run_chunk_ch0:176 + a32_verify_pair:128 + a32_check_draw_vs_2cores:240 + reconstruct_and_confirm_core:16 + phase1_run_window:896 + eq13_s7_hi20_dfs:624 + on_f13_root:320 + close_f12_inner:704 + confirm_full_collision:608 + compress40_reg:152`.
```text
r40_s7_32768_kp7_m14.o  :
section                 size   addr
.text                  90726      0
.data                      4      0
.bss                  948100      0
.rodata.cst16            304      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1039212
```
```text
KAT1_PREPROC_BIND: pp=1 bind=1 dw4=8303c180 dw12=01f59e2c f12_vm=0e0ba674 f13_vm0=05045e80 w16=d758a53a img6=ffe03000 img7=ffdfb000
KAT2B_F12_M2_32_EXACT: tot=65536 img6=32768 img7=32768 bad=0
KAT2C_EXTRACT_F12_LIVE: hit6=4 hit7=5 mism=0
KAT1_CUBE: nd9=8 nd13=16 npairs=64 ntwins=512 K_tot=32768 dup_p=0 dup_tw=0
KAT1_REF_TRIE: nodes=3866 ref_pv=bdf45ea8 ref_rhs=00041000
KAT2_STAGED_64x512_VS_TRIE: trials=3000 roots=300 max_r=32 mism=0
KAT4_FIPS_EXP40_64x512: ok=1016/1016
KAT5_A3A_262144_FIPS40: bijective_w15=65536/65536 kp7_hits=2089 max_r38=292/384 max_sub=88/128 mism=0
KAT6_SORT57K_MERGE14: sort_bad=0 edge_bad=0 found=[1,1,1]
ALL_6_KATS_PASSED!
```

## 7. Complete Verbatim Freestanding C99 Source (`r40_s7_32768_kp7_m14.c`)
- `sha256 = f35039b3683595f9788d2aa122f6db1f8a131a75024ab0e52bda1e2a8061e1a4` (`151,828 B`, `2,622 lines`, `0` local arrays).

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* ---- Phase-1 & Phase-2 architectural constants (S7 64x512=32,768, kp=7, M=57,344, mem=20) ---- */
#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
#define P1_KP_BITS 7u
#define P1_A38_MASK 0x01FFFFFFu
/* Exact B_det-safe whole-unit caps (calibrated to real B=1 148b Kreyvium census, Round-86 Chernoff << 1e-56!) */
#define P1_CAP_B1_HI 0x0CD00000u
#define P1_CAP_B2_HI 0x0A100000u
#define P1_CAP_B3_HI 0x08200000u
#define P1_CAP_B4_HI 0x08200000u
#define P1_CAP_B6_HI 0x06E00000u
#define P1_CAP_B12_HI 0x06000000u
#define P1_CAP_NLO2_HI 0x34000000u
#define P1_CAP_NLO1_HI 0x48000000u
#define P1_CAP_HI20_HI 0x13000000u
#define P1_CAP_F13_WIN 102400000000ULL
#define P1_CAP_F12_BW 1000000000u
/* Phase-1 super-window (2^44 wins = 2^84 outers; N_P1_SUP = 560,731; all >> B_det + mu_sib, eq12 uses 10^18-radix u64 hi/lo!) */
#define SUP_RADIX 1000000000000000000ULL
#define P1_SUP_EQ12_HI 120ULL
#define P1_SUP_EXT11 80000000000000000ULL
#define P1_SUP_BW_EQ10 24000000000000000ULL
#define P1_SUP_EQ10 1600000000000000ULL
#define P1_SUP_S3_CALLS 40000000000000000ULL
#define P1_SUP_CHEQ2 2000000000000000ULL
#define P1_SUP_R5 2000000000000000ULL
/* Phase-2 super-macro (2^40 macros; N_P2_SUP = 120; 10^18-radix u64 hi/lo caps >> 65536*B_det_outer + mu_sib!) */
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 50000ULL
#define P2_SUP_RECON_F12_HI 50000ULL
#define P2_SUP_RECON_E11_HI 160ULL
#define P2_SUP_RECON_B10_HI 80ULL
#define P2_SUP_RECON_E10_HI 16ULL
#define P2_SUP_RECON_S3C_HI 400ULL
#define P2_SUP_RECON_CH2_HI 25ULL
#define P2_SUP_RECON_R5_HI 25ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define LFSR4_TICK(lo4, hi) do { \
(lo4)=((lo4)>>1u)|((((lo4)^((lo4)>>1u))&1u)<<3u);\
if((lo4)==1u) (hi)++;\
} while(0)
/* LFSR8 period 255 (x^8+x^6+x^5+x^4+1): keeps nlo1_hi cleanly in u32! */
#define LFSR8_TICK(lo8, hi) do { \
u32 _fb=((lo8)^((lo8)>>2u)^((lo8)>>3u)^((lo8)>>4u))&1u;\
(lo8)=((lo8)>>1u)|(_fb<<7u);\
if((lo8)==1u) (hi)++;\
} while(0)
/* LFSR12 period 4095 (x^12+x^6+x^4+x+1): keeps hi20_hi (~290M for 273/outer) cleanly in u32! */
#define LFSR12_TICK(lo12, hi) do { \
u32 _fb=((lo12)^((lo12)>>6u)^((lo12)>>8u)^((lo12)>>11u))&1u;\
(lo12)=((lo12)>>1u)|(_fb<<11u);\
if((lo12)==1u) (hi)++;\
} while(0)
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS 16u
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 16u
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS 268435456u
#endif
#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12 1500000u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 256u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 41943040u
#define P1_S3_TOT_LEAVES 6400000u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP 33554432u
#define P1_W6_DFS_ITERS 207692544u
#endif

/* Phase-2 geometry: kp=7 (A38[31:25]==0), 1 batch x 65,536 draws/sw,
 * 8 sub-batches x 8,192 draws (mu=64, ab=7 cap=128, r=38 t=8 MSB-slice CAP_R38_SUB=384),
 * S=1,024 sort, W_d=896 merge (12-wise 1.856e-11) into 14 chunks x 4,096 = 57,344 cores @ 16.000 B/core! */
#define R40_WIN_DRAWS 65536u
#define R40_BATCH_DRAWS 65536u
#define R40_BATCHES_WIN 1u
#define R40_SUB_DRAWS 8192u
#define R40_SUB_BATCHES 8u
#define R40_SUB_CAP 128u
#define R40_CAP_R38_SUB 384u
#define R40_DRAW_SLOTS 1024u
#define R40_CORE_CHUNKS 14u
#define R40_CHUNK_CORES 4096u
#define R40_WIN_CHUNK_D 896u
#define R40_MRG_ACTIVE 4992u
#define R40_MAX_CORES 57344u
#define R40_SORT_PAD 65536u
#define R40_CORE_W256 7168u
#define R40_CHUNK_W256 512u
#define R40_CAP_A32_HIT 33000000000000ULL
#define R40_CAP_A32_PAIR 33000000000000ULL
#define R40_CAP_G1_MACRO 32768u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x88E5A17B77573000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x0000778914841C44ULL
#endif
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K40_0 0x428a2f98u
#define SHA256_K40_1 0x71374491u
#define SHA256_K40_2 0xb5c0fbcfu
#define SHA256_K40_3 0xe9b5dba5u
#define SHA256_K40_4 0x3956c25bu
#define SHA256_K40_5 0x59f111f1u
#define SHA256_K40_6 0x923f82a4u
#define SHA256_K40_7 0xab1c5ed5u
#define SHA256_K40_8 0xd807aa98u
#define SHA256_K40_9 0x12835b01u
#define SHA256_K40_10 0x243185beu
#define SHA256_K40_11 0x550c7dc3u
#define SHA256_K40_12 0x72be5d74u
#define SHA256_K40_13 0x80deb1feu
#define SHA256_K40_14 0x9bdc06a7u
#define SHA256_K40_15 0xc19bf174u
#define SHA256_K40_16 0xe49b69c1u
#define SHA256_K40_17 0xefbe4786u
#define SHA256_K40_18 0x0fc19dc6u
#define SHA256_K40_19 0x240ca1ccu
#define SHA256_K40_20 0x2de92c6fu
#define SHA256_K40_21 0x4a7484aau
#define SHA256_K40_22 0x5cb0a9dcu
#define SHA256_K40_23 0x76f988dau
#define SHA256_K40_24 0x983e5152u
#define SHA256_K40_25 0xa831c66du
#define SHA256_K40_26 0xb00327c8u
#define SHA256_K40_27 0xbf597fc7u
#define SHA256_K40_28 0xc6e00bf3u
#define SHA256_K40_29 0xd5a79147u
#define SHA256_K40_30 0x06ca6351u
#define SHA256_K40_31 0x14292967u
#define SHA256_K40_32 0x27b70a85u
#define SHA256_K40_33 0x2e1b2138u
#define SHA256_K40_34 0x4d2c6dfcu
#define SHA256_K40_35 0x53380d13u
#define SHA256_K40_36 0x650a7354u
#define SHA256_K40_37 0x766a0abbu
#define SHA256_K40_38 0x81c2c92eu
#define SHA256_K40_39 0x92722c85u
#define B31_DK 0x80000000u

typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u64 win_lo;u32 win_hi,w13,w12,i12,d12,p6;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core128_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;
} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_cr12,d_wlo12,d_t12,d_c11,d_mode,d_A0,d_B0;
u32 d_p12,d_v13,d_rx;
u32 h_EL10_b,h_ER10_b,h_T10L_b,h_T10R_b,h_T9L_b,h_T9R_b,h_EL9_b,h_ER9_b,h_EL12,h_ER12;
u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u64 win_lo;u32 win_hi;
} eq13_hi_ctx_t;
#define PREPROC_P0_TR 32u
#define PREPROC_P2_Q10 512u
#define PREPROC_P2_Q9 128u
#define PREPROC_P3_M13 32768u
#define PREPROC_P3_Q13 1024u
#define PREPROC_P3_Q12 1024u
#define PREPROC_P5_W16_LIM 8192u
#define PREPROC_P5_RING 256u
#define PREPROC_E3_CAP 24u
#define PREPROC_REF2_CAP 256u
typedef struct {
u32 ring_ca,ring_ce,ring_apm,w16_ref,w15_l,w14_l,w4_ref,w5_ref;u32 dw15,dw14,dw13,dw12,dw11,dw10,dw9,dw4;u32 f13_vm0,f13_vv0,f13_vm1,f13_vv1,f13_vm2,f13_vv2,f12_vm,f12_vv;u32 core_xa,core_me4_2q,core_ve4_2q,core_m_a19,core_a1_19,core_a2_19;u32 core_m_e20,core_e1_20,core_e2_20,core_m_e19,core_e1_19,core_e2_19,core_de18,core_de18_xor;u32 cg25_mask_u0,cg25_val_u0,cg25_mask_u2,cg25_val_u2,cg25_mask_u4;u32 k6_0,k6_1,k6_2,k6_3,k6_4,k6_5;u32 img0,img1,img2,img3,img4,img5,img6,img7;
} preproc_sel_t;
typedef struct {
u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs;
} pp_gf32_t;
static preproc_sel_t g_pre_sel;
static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_ring_ca,g_pre_ring_ce,g_pre_ring_apm,g_pre_w16_ref,g_pre_w15_l,g_pre_w14_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw13,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw9,g_pre_dw4;
static u32 g_pre_f13_vm0,g_pre_f13_vv0,g_pre_f13_vm1,g_pre_f13_vv1,g_pre_f13_vm2,g_pre_f13_vv2,g_pre_f12_vm,g_pre_f12_vv;
static u32 g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q,g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20,g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_e2_19;
static u32 g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_img0,g_pre_img1,g_pre_img2,g_pre_img3,g_pre_img4,g_pre_img5,g_pre_img6,g_pre_img7;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r,g_pre_kw14l,g_pre_kw14r,g_pre_kw13r_m1,g_pre_rhs_c;

static f12_surv_t g_surv_f12;
static eq13_hi_ctx_t g_eq13_ctx;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u;
static u32 g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;
/* Exact 16.000 B/core layout: 4 x 7168 x 32 B = 917,504 B (M=57,344=14x4,096!) */
static blk8_u32_t g_pay0[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay1[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay2[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay3[R40_CORE_W256] __attribute__((aligned(32)));
static u32 g_ncores=0u;
/* Compact kp=7 draw buffers (aliased g_buf[4992] + g_draw_k[896] + g_draw_bi[1024]!) */
static u32 g_sub_k[R40_SUB_CAP] __attribute__((aligned(32)));
static u16 g_sub_bi[R40_SUB_CAP] __attribute__((aligned(32)));
static u32 g_buf[R40_MRG_ACTIVE] __attribute__((aligned(32)));
static u32 g_draw_k[R40_WIN_CHUNK_D] __attribute__((aligned(32)));
static u16 g_draw_bi[R40_DRAW_SLOTS] __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u32 g_blk_hi20_l12=1u;
static u32 g_blk_hi20_hi=0u;
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u64 g_sup_eq12_lo=0ULL,g_sup_eq12_hi=0ULL;
static u64 g_sup_ext11=0ULL;
static u64 g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL;
static u64 g_sup_s3_calls=0ULL;
static u64 g_sup_cheq2=0ULL;
static u64 g_sup_r5=0ULL;
static u64 g_p2s_e12_lo=0ULL,g_p2s_e12_hi=0ULL,g_p2s_f12_lo=0ULL,g_p2s_f12_hi=0ULL;
static u64 g_p2s_e11_lo=0ULL,g_p2s_e11_hi=0ULL,g_p2s_b10_lo=0ULL,g_p2s_b10_hi=0ULL;
static u64 g_p2s_e10_lo=0ULL,g_p2s_e10_hi=0ULL,g_p2s_s3c_lo=0ULL,g_p2s_s3c_hi=0ULL;
static u64 g_p2s_ch2_lo=0ULL,g_p2s_ch2_hi=0ULL,g_p2s_r5_lo=0ULL,g_p2s_r5_hi=0ULL;
static u32 g_macro_g1=0u;
static u64 g_macro_a32_hit=0ULL;
static u64 g_macro_a32_pair=0ULL;
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=( idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=( idx&1u)?(x>>1u):x;
return x&1u;
}

LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&15u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_c_pay2(u32 idx){ return sel8_u32(g_pay2[idx>>3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay3(u32 idx){ return sel8_u32(g_pay3[idx>>3u],idx&7u);}
LOCAL_NOINLINE core128_t rd_core_pay(u32 idx){
u32 w=idx>>3u,l=idx&7u;core128_t p;p.p0=sel8_u32(g_pay0[w],l);p.p1=sel8_u32(g_pay1[w],l);p.p2=sel8_u32(g_pay2[w],l);p.p3=sel8_u32(g_pay3[w],l);
return p;
}
LOCAL_NOINLINE void wr_core_slot(u32 idx,core128_t p){
u32 w=idx>>3u,l=idx&7u;g_pay0[w]=upd8_u32(g_pay0[w],l,p.p0);g_pay1[w]=upd8_u32(g_pay1[w],l,p.p1);g_pay2[w]=upd8_u32(g_pay2[w],l,p.p2);g_pay3[w]=upd8_u32(g_pay3[w],l,p.p3);
}
ALWAYS_INLINE core128_t pack_core128(u32 win_hi,u64 win_lo,u32 a39,u32 a38_lo25){
core128_t p;p.p0=(u32)win_lo;p.p1=(u32)(win_lo>>32u);p.p2=a39;p.p3=(a38_lo25&P1_A38_MASK)|((win_hi&0x7Fu)<<25u);
return p;
}
#define CHACHA20_QR(a, b, c, d) do { \
(a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);\
(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);\
(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);\
(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u);\
} while(0)
LOCAL_NOINLINE blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
u32 st0=0x61707865u,st1=0x3320646eu,st2=0x79622d32u,st3=0x6b206574u;u32 st4=g_coin0,st5=g_coin1,st6=g_coin2,st7=g_coin3;u32 st8=g_coin4,st9=g_coin5,st10=g_coin6,st11=g_coin7;u32 st12=c0,st13=c1,st14=c2,st15=c3;u32 x0=st0,x1=st1,x2=st2,x3=st3,x4=st4,x5=st5,x6=st6,x7=st7;u32 x8=st8,x9=st9,x10=st10,x11=st11,x12=st12,x13=st13,x14=st14,x15=st15;
for (u32 r=0u;r<10u;r++){
CHACHA20_QR(x0,x4,x8,x12);CHACHA20_QR(x1,x5,x9,x13);CHACHA20_QR(x2,x6,x10,x14);CHACHA20_QR(x3,x7,x11,x15);CHACHA20_QR(x0,x5,x10,x15);CHACHA20_QR(x1,x6,x11,x12);CHACHA20_QR(x2,x7,x8,x13);CHACHA20_QR(x3,x4,x9,x14);
}
blk16_t out;out.w[0]=x0+st0;out.w[1]=x1+st1;out.w[2]=x2+st2;out.w[3]=x3+st3;out.w[4]=x4+st4;out.w[5]=x5+st5;out.w[6]=x6+st6;out.w[7]=x7+st7;out.w[8]=x8+st8;out.w[9]=x9+st9;out.w[10]=x10+st10;out.w[11]=x11+st11;out.w[12]=x12+st12;out.w[13]=x13+st13;out.w[14]=x14+st14;out.w[15]=x15+st15;
return out;
}
#undef CHACHA20_QR
ALWAYS_INLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return (x<<16u)|(x>>16u);
}
ALWAYS_INLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
ALWAYS_INLINE u32 krey32_step20(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=(t1^t2^t3)&0xFFFFFu;u32 n1=(t1^(a90&a91)^b77^vw)&0xFFFFFu;u32 n2=(t2^(b81&b82)^c86)&0xFFFFFu;u32 n3=(t3^(c108&c109)^a68)&0xFFFFFu;s->a2=(s->a2>>20u)|(s->a1<<12u);s->a1=(s->a1>>20u)|(s->a0<<12u);s->a0=(s->a0>>20u)|(n3<<12u);
s->b2=(s->b2>>20u)|(s->b1<<12u);s->b1=(s->b1>>20u)|(s->b0<<12u);s->b0=(s->b0>>20u)|(n1<<12u);s->c3=(s->c3>>20u)|(s->c2<<12u);s->c2=(s->c2>>20u)|(s->c1<<12u);s->c1=(s->c1>>20u)|(s->c0<<12u);s->c0=(s->c0>>20u)|(n2<<12u);u32 rk0=(s->k0>>20u)|(s->k1<<12u),rk1=(s->k1>>20u)|(s->k2<<12u);u32 rk2=(s->k2>>20u)|(s->k3<<12u),rk3=(s->k3>>20u)|(s->k0<<12u);s->k0=rk0;s->k1=rk1;s->k2=rk2;s->k3=rk3;u32 rv0=(s->v0>>20u)|(s->v1<<12u),rv1=(s->v1>>20u)|(s->v2<<12u);u32 rv2=(s->v2>>20u)|(s->v3<<12u),rv3=(s->v3>>20u)|(s->v0<<12u);s->v0=rv0;s->v1=rv1;s->v2=rv2;s->v3=rv3;
return z;
}
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE p1_outer_t unpack_outer_148b(u32 z0,u32 z1,u32 z2,u32 z3,u32 z4){
p1_outer_t o;u32 u0=(((z4>>8u)&0x1u)<<1u)|(((z4>>9u)&0x1u)<<3u)|(((z4>>10u)&0x1u)<<5u)|(((z4>>11u)&0x1u)<<8u)|(((z4>>12u)&0x1u)<<11u)|(((z4>>13u)&0x7u)<<13u)|(((z4>>16u)&0x1u)<<17u)|(((z4>>17u)&0x1u)<<22u)|(((z4>>18u)&0x1u)<<24u)|(((z4>>19u)&0x1u)<<26u);u32 u1=((z2>>27u)&0x1Fu)|((z3&0x1u)<<5u)|(((z3>>1u)&0x3u)<<7u)|(((z3>>3u)&0xFFu)<<10u)|(((z3>>11u)&0x1u)<<19u)|(((z3>>12u)&0xFu)<<21u)|(((z3>>16u)&0x7u)<<26u)|(((z3>>19u)&0x3u)<<30u);u32 u2=((z3>>21u)&0x3u)|(((z3>>23u)&0x1u)<<3u)|(((z3>>24u)&0x3u)<<5u)|(((z3>>26u)&0x1u)<<8u)|(((z3>>27u)&0x1u)<<11u)|(((z3>>28u)&0x3u)<<14u)|(((z3>>30u)&0x3u)<<17u)|((z4&0x1u)<<20u)|(((z4>>1u)&0x1u)<<22u)|(((z4>>2u)&0xFu)<<24u)|(((z4>>6u)&0x1u)<<29u)|(((z4>>7u)&0x1u)<<31u);
u32 u3=((z1>>30u)&0x3u)|((z2&0x7Fu)<<2u)|(((z2>>7u)&0xFFu)<<10u)|(((z2>>15u)&0x3FFu)<<19u)|(((z2>>25u)&0x3u)<<30u);u32 u4=(z1&0x1FFu)|(((z1>>9u)&0xFFFFFu)<<10u)|(((z1>>29u)&0x1u)<<31u);o.A15=(u0&g_pre_u0_keep)|g_pre_u0_set;u32 db=u1&g_pre_m_a19_inv;o.AL14=db|g_pre_core_a1_19;o.AR14=db|g_pre_core_a2_19;u32 gb=(u2&g_pre_u2_keep)|g_pre_cg25_val_u2;o.EL15=gb|g_pre_core_e1_20;o.ER15=gb|g_pre_core_e2_20;u32 hb=u3&g_pre_m_e19_inv;o.EL14=hb|g_pre_core_e1_19;o.ER14=hb;o.ER13=u4|g_pre_cg25_mask_u4;o.EL13=o.ER13^g_pre_core_de18_xor;o.AL13=z0;o.AR13=z0^B31_DK;
return o;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
LOCAL_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
LOCAL_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
LOCAL_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
LOCAL_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
LOCAL_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
ALWAYS_INLINE u32 pp_s1_T(u32 m){ return ((m<<17u)|(m>>15u))^((m<<19u)|(m>>13u))^(m<<10u);}
LOCAL_NOINLINE u32 pp_carry_compat(u32 d,u32 x){
u32 c=d^x;
return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);
}
LOCAL_NOINLINE u32 pp_popcnt32(u32 x){
x=x-((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x=x+(x>>8u);x=x+(x>>16u);
return x&63u;
}
ALWAYS_INLINE u32 pp_parity32(u32 x){
x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;
return x&1u;
}
LOCAL_NOINLINE u32 pp_msb32(u32 x){
x|=x>>1u;x|=x>>2u;x|=x>>4u;x|=x>>8u;x|=x>>16u;
return x^(x>>1u);
}
LOCAL_NOINLINE u32 pp_pow2_dim(void){
u32 dim=32u-pp_popcnt32(g_pp_gf.pv),res=1u;
for (u32 k=0u;k<dim&&k<31u;k++) res <<= 1u;
return res;
}
LOCAL_NOINLINE u32 pp_scatter(u32 free_mask,u32 idx){
u32 res=0u,bit=1u;
for (u32 k=0u;k<32u;k++){
if(free_mask&bit){ if(idx&1u) res|=bit;idx >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_carry_path_ref(u32 d,u32 c_ref,u32 flip_mask){
u32 x=0u,c=0u,bit=1u;
for (u32 b=0u;b<31u;b++){
u32 db=(d&bit)!=0u?1u:0u;u32 xb=db^c;
if(xb){
x|=bit;u32 rn=(c_ref&(bit<<1u))!=0u?1u:0u;c=((flip_mask&bit)!=0u)?(rn^1u):rn;
} else {
c=db;
}
bit <<= 1u;
}
if(((d>>31u)^c)&1u) x|=0x80000000u;
return x;
}
LOCAL_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){
if(i<8u){
if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);
return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);
}
if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);
return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);
}
if(i<24u){
if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);
return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);
}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
LOCAL_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;
else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;
else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;
else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;
else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;
else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;
else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;
else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;
else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
LOCAL_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){
if(g_pp_gf.pv&bm){
m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));
} else {
pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;
return 1u;
}
}
bm >>= 1u;
}
return (u32)(vm==0u);
}
LOCAL_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){
u32 row=pp_gf_get(idx);
if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;
}
bm <<= 1u;
}
return x;
}
LOCAL_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(fm&bit) vary|=(pp_gf_solve(bit)^w0);
bit <<= 1u;
}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
LOCAL_NOINLINE u32 pp_apply_s0_poly(u32 im,u32 y){
u32 a=0u,c=y;
for (u32 k=0u;k<32u;k++){
if(im&1u) a^=c;
im >>= 1u;c=s0(c);
}
return a;
}
LOCAL_NOINLINE u32 pp_signed_pat(u32 mask,u32 pat){
u32 res=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(mask&bit){ res=(pat&1u)?(res-bit):(res+bit);pat >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_build_sheet(u32 is_s1,u32 d,u32 x,u32 tgt){
u32 y=is_s1?s1(x):s0(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(is_s1?pp_s1_T(bit):pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_build_both(u32 d,u32 x,u32 t0,u32 t1){
u32 y0=s0(x),y1=s1(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(t0,y0)||!pp_carry_compat(t1,y1)) return 0u;
pp_gf_init();u32 cx=d^x,c0=t0^y0,c1=t1^y1,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y0&bit){ if(!pp_gf_add(pp_s0_T(bit),((c0>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y1&bit){ if(!pp_gf_add(pp_s1_T(bit),((c1>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_sheet_cnt(u32 d_path,u32 xk,u32 d_other,u32 im_s0){
u32 ok=im_s0?pp_build_sheet(0u,d_other,pp_apply_s0_poly(im_s0,xk),d_path)
: pp_build_sheet(0u,d_path,xk,d_other);
return ok?pp_pow2_dim():0u;
}
LOCAL_NOINLINE u32 pp_carry_union(u32 d_path,u32 c_ref,u32 d_other,u32 im_s0,u32 cap){
u32 tot=0u,ns=0u;u32 x0=pp_carry_path_ref(d_path,c_ref,0u);tot+=pp_sheet_cnt(d_path,x0,d_other,im_s0);u32 bit1=1u;
for (u32 b1=0u;b1<31u&&ns<cap;b1++){
if(x0&bit1){
u32 x1=pp_carry_path_ref(d_path,c_ref,bit1);ns++;tot+=pp_sheet_cnt(d_path,x1,d_other,im_s0);u32 bit2=bit1<<1u;
for (u32 b2=b1+1u;b2<31u&&ns<cap;b2++){
if(x1&bit2){
u32 m12=bit1|bit2;u32 x2=pp_carry_path_ref(d_path,c_ref,m12);ns++;tot+=pp_sheet_cnt(d_path,x2,d_other,im_s0);u32 bit3=bit2<<1u;
for (u32 b3=b2+1u;b3<31u&&ns<cap;b3++){
if(x2&bit3){
u32 m123=m12|bit3;u32 x3=pp_carry_path_ref(d_path,c_ref,m123);ns++;tot+=pp_sheet_cnt(d_path,x3,d_other,im_s0);
if(im_s0){
u32 bit4=bit3<<1u;
for (u32 b4=b3+1u;b4<31u&&ns<cap;b4++){
if(x3&bit4){
u32 x4=pp_carry_path_ref(d_path,c_ref,m123|bit4);ns++;tot+=pp_sheet_cnt(d_path,x4,d_other,im_s0);
}
bit4 <<= 1u;
}
}
}
bit3 <<= 1u;
}
}
bit2 <<= 1u;
}
}
bit1 <<= 1u;
}
return tot;
}
LOCAL_NOINLINE u32 pp_sheet_union_2c(u32 d,u32 x,u32 tgt){
u32 tot=0u;
if(pp_build_sheet(0u,d,x,tgt)) tot+=pp_pow2_dim();
u32 bit=1u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if(x&bit){
if((x&b1)==0u){
u32 x1=x^b1;
if(pp_build_sheet(0u,d,x1,tgt)) tot+=pp_pow2_dim();
if(b<30u){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,d,x2,tgt)) tot+=pp_pow2_dim();
}
} else if(b<30u&&(x&(bit<<2u))==0u){
u32 xc=x^b1^(bit<<2u);
if(pp_build_sheet(0u,d,xc,tgt)) tot+=pp_pow2_dim();
if(b<29u&&(x&(bit<<3u))==0u){
u32 xc3=xc^(bit<<3u);
if(pp_build_sheet(0u,d,xc3,tgt)) tot+=pp_pow2_dim();
}
}
}
bit <<= 1u;
}
return tot;
}
ALWAYS_INLINE u32 pp_try_k6(u32 w15_0,u32 dw15,u32 t15_0,u32 t15_1,u32 v,u32 cg_forbid,u32 s1_e1){
if((v&cg_forbid)!=0u||(S1(v)&s1_e1)!=0u) return 0u;
if(ds0_add(w15_0^v,dw15)!=t15_0||ds1_add(w15_0^v,dw15)!=t15_1) return 0u;
u32 opv=g_pp_gf.pv;(void)pp_gf_add(v,0u);
return (u32)(g_pp_gf.pv!=opv);
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
u32 dk=B31_DK;u32 im_s0=0u,seed=1u;
for (u32 tr=0u;tr<PREPROC_P0_TR;tr++){
pp_gf_init();u32 bit=1u;
for (u32 b=0u;b<32u;b++){
u32 row=0u,cur=s0(seed),kbit=1u;
for (u32 k=0u;k<32u;k++){
if(cur&bit) row|=kbit;
cur=s0(cur);kbit <<= 1u;
}
(void)pp_gf_add(row,(seed&bit)!=0u?1u:0u);bit <<= 1u;
}
if(g_pp_gf.pv==0xFFFFFFFFu){ im_s0=pp_gf_solve(0u);break;}
seed=(seed<<1u)^0x1du;
}
if(im_s0==0u) return 0u;
u32 ms0=s0(dk),ms1=s1(dk);u32 r2_dk=(dk>>2u)|(dk<<30u),r11_dk=(dk>>11u)|(dk<<21u);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk);g_pre_sel.core_m_e19=s0_dk;g_pre_sel.core_e1_19=s0_dk;g_pre_sel.core_e2_19=0u;g_pre_sel.core_m_e20=s1s1_dk;g_pre_sel.core_e1_20=s1s1_dk&s0_dk;g_pre_sel.core_e2_20=s1s1_dk&(~s0_dk);g_pre_sel.core_de18=dk-g_pre_sel.core_e1_20;g_pre_sel.core_de18_xor=dk|g_pre_sel.core_e1_20;g_pre_sel.core_m_a19=s0_dk|s1_dk;g_pre_sel.ring_apm=dk|g_pre_sel.core_m_a19;g_pre_sel.core_xa=g_pre_sel.ring_apm;g_pre_sel.core_a2_19=s0_dk|r11_dk;g_pre_sel.core_a1_19=s1_dk&(~r11_dk);u32 core_ve4_1q=g_pre_sel.core_a2_19&(~g_pre_sel.core_e1_20);u32 core_me4_1q=core_ve4_1q|g_pre_sel.core_e2_20;g_pre_sel.core_ve4_2q=core_ve4_1q&(~r11_dk);
g_pre_sel.core_me4_2q=core_me4_1q&(~r11_dk);g_pre_sel.cg25_mask_u4=(dk>>1u)|g_pre_sel.core_e1_20;u32 b_hi=pp_msb32(ms1),b_lo=ms1&(0u-ms1),b_mid=ms1^b_hi^b_lo;g_pre_sel.img0=b_hi+b_mid+b_lo;g_pre_sel.img1=b_hi-b_mid+b_lo;g_pre_sel.img2=b_hi+b_mid-b_lo;g_pre_sel.img3=b_hi-b_mid-b_lo;g_pre_sel.img4=(0u-b_hi)+b_mid+b_lo;g_pre_sel.img5=(0u-b_hi)-b_mid+b_lo;g_pre_sel.img6=(0u-b_hi)+b_mid-b_lo;g_pre_sel.img7=(0u-b_hi)-b_mid-b_lo;u32 dw15=0u-ms0,dw14=s0(ms0);g_pre_sel.dw15=dw15;g_pre_sel.dw14=dw14;u32 dw11=g_pre_sel.img6;u32 x11=dw11^(0u-(b_hi<<1u));u32 x12=pp_apply_s0_poly(im_s0,x11<<1u);u32 x14_msb=pp_msb32(dw14),x14=dw14^(x14_msb<<1u)^(x14_msb>>1u);g_pre_sel.dw11=dw11;u32 x10=s1(ms0),y10=s0(x10);u32 top0_d10=0u,top0_f11=0u,top0_p10=33u;
u32 top1_d10=0u,top1_f11=0u,top1_p10=33u;
for (u32 q10=0u;q10<PREPROC_P2_Q10;q10++){
u32 d10=pp_signed_pat(x10,q10);
if((d10&dk)!=0u||!pp_carry_compat(d10,x10)) continue;
if(!pp_build_both(dw15,ms0,0u-dw14,0u-d10)) continue;
u32 f11=pp_carry_union(dw11,dw11,0u-d10,0u,PREPROC_E3_CAP);u32 p10=pp_popcnt32(d10);
if(f11>top0_f11||(f11==top0_f11&&(p10<top0_p10||(p10==top0_p10&&d10<top0_d10)))){
top1_f11=top0_f11;top1_p10=top0_p10;top1_d10=top0_d10;top0_f11=f11;top0_p10=p10;top0_d10=d10;
} else if(f11>top1_f11||(f11==top1_f11&&(p10<top1_p10||(p10==top1_p10&&d10<top1_d10)))){
top1_f11=f11;top1_p10=p10;top1_d10=d10;
}
}
if(top0_f11==0u) return 0u;
u32 best_dw10=0u,best_dw9=0u,best_t16=0u,best_prod=0u;
for (u32 c_i=0u;c_i<2u;c_i++){
u32 d10_c=(c_i==0u)?top0_d10:top1_d10;u32 f11_c=(c_i==0u)?top0_f11:top1_f11;
if(f11_c==0u) continue;
u32 c_dw9=0u,c_t16=0u,c_dim10=0u,c_popd9=33u;
for (u32 q9=0u;q9<PREPROC_P2_Q9;q9++){
u32 t16=pp_signed_pat(y10,q9);
if((t16&dk)!=0u) continue;
if(!pp_build_sheet(1u,dw14,x14,t16)) continue;
if(!pp_build_sheet(0u,d10_c,x10,t16)) continue;
u32 dim10=32u-pp_popcnt32(g_pp_gf.pv);u32 d9=dk-t16,popd9=pp_popcnt32(d9);
if(dim10>c_dim10||(dim10==c_dim10&&(popd9<c_popd9||(popd9==c_popd9&&d9<c_dw9)))){
c_dim10=dim10;c_popd9=popd9;c_dw9=d9;c_t16=t16;
}
}
if(c_dim10==0u) continue;
u32 f10_c=pp_carry_union(c_t16,c_t16^y10,d10_c,im_s0,PREPROC_REF2_CAP);u32 ma_c=f11_c>>8u,mb_c=f10_c>>4u,prod_c=0u;
for (u32 mk=0u;mk<16u;mk++){ if(mb_c&1u) prod_c+=ma_c;ma_c <<= 1u;mb_c >>= 1u;}
if(prod_c>best_prod){
best_prod=prod_c;best_dw10=d10_c;best_dw9=c_dw9;best_t16=c_t16;
}
}
if(best_prod==0u) return 0u;
g_pre_sel.dw10=best_dw10;g_pre_sel.dw9=best_dw9;u32 lsb12=x12&(0u-x12),mask_y13=x12|(lsb12<<1u);u32 y13=0u,x13=0u;
for (u32 m=1u;m<PREPROC_P3_M13;m++){
u32 cy=pp_scatter(mask_y13,m);
if(pp_popcnt32(cy)>11u) continue;
u32 cx=pp_apply_s0_poly(im_s0,cy);
if(pp_popcnt32(cx)>11u) continue;
u32 has12=0u,has13=0u;
for (u32 q=0u;q<PREPROC_P3_Q12&&!has12;q++){
u32 d12=pp_signed_pat(cy,q);
if((d12&dk)==0u&&pp_carry_compat(d12,x12)&&pp_carry_compat(0u-d12,cy)){
if(pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) has12=1u;
}
}
if(!has12) continue;
for (u32 q=0u;q<PREPROC_P3_Q13&&!has13;q++){
u32 d13=pp_signed_pat(cx,q);
if((d13&dk)==0u&&pp_carry_compat(d13,cx)){
if(pp_build_both(dw14,x14,0u-d13,best_t16)) has13=1u;
}
}
if(has13){ y13=cy;x13=cx;break;}
}
if(x13==0u||y13==0u) return 0u;
u32 best_dw13=0u,best_dim14=0u,best_pop4=33u;
for (u32 q13=0u;q13<PREPROC_P3_Q13;q13++){
u32 d13=pp_signed_pat(x13,q13);
if((d13&dk)!=0u||!pp_carry_compat(d13,x13)) continue;
if(!pp_build_both(dw14,x14,0u-d13,best_t16)) continue;
u32 dim14=32u-pp_popcnt32(g_pp_gf.pv);u32 dw4_c=0u-d13,pop4=pp_popcnt32(dw4_c);
if(dim14>best_dim14||(dim14==best_dim14&&(pop4<best_pop4||(pop4==best_pop4&&dw4_c<(0u-best_dw13))))){
best_dim14=dim14;best_pop4=pop4;best_dw13=d13;
}
}
if(best_dim14==0u) return 0u;
u32 dw13=best_dw13,dw4=0u-dw13;u32 best_dw12=0u,best_f13=0u,best_dim4=0u,best_f12=0u,best_msb12=0xFFFFFFFFu,best_popn12=33u,best_cw12=99u;
for (u32 q12=0u;q12<PREPROC_P3_Q12;q12++){
u32 d12=pp_signed_pat(y13,q12);
if((d12&dk)!=0u||!pp_carry_compat(d12,x12)||!pp_carry_compat(0u-d12,y13)) continue;
u32 pc12=pp_popcnt32(d12^x12),pc13=pp_popcnt32((0u-d12)^y13);
if(pc12>17u||pc13>17u) continue;
if(!pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) continue;
u32 f12_c=pp_pow2_dim();
if(!pp_build_sheet(0u,dw4,x13,0u-d12)) continue;
u32 dim4=32u-pp_popcnt32(g_pp_gf.pv);u32 f13_c=pp_sheet_union_2c(dw13,x13,0u-d12);u32 msb12=pp_msb32(d12),popn12=pp_popcnt32(0u-d12),cw12=pc12+pc13;u32 better=0u;
if(f13_c!=best_f13) better=(f13_c>best_f13);
else if(dim4!=best_dim4) better=(dim4>best_dim4);
else if(f12_c!=best_f12) better=(f12_c>best_f12);
else if(msb12!=best_msb12) better=(msb12<best_msb12);
else if(popn12!=best_popn12) better=(popn12<best_popn12);
else if(cw12!=best_cw12) better=(cw12<best_cw12);
else better=(d12<best_dw12);
if(better){
best_f13=f13_c;best_dim4=dim4;best_f12=f12_c;best_msb12=msb12;best_popn12=popn12;best_cw12=cw12;best_dw12=d12;
}
}
if(best_f13==0u) return 0u;
u32 dw12=best_dw12;g_pre_sel.dw13=dw13;g_pre_sel.dw4=dw4;g_pre_sel.dw12=dw12;{
if(!pp_build_sheet(0u,dw13,x13,0u-dw12)) return 0u;
pp_gf_fixed_u();g_pre_sel.f13_vm0=g_pp_vm;g_pre_sel.f13_vv0=g_pp_vv;u32 nbr=0u,bit=1u;g_pre_sel.f13_vm1=0u;g_pre_sel.f13_vv1=0u;g_pre_sel.f13_vm2=0u;g_pre_sel.f13_vv2=0u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if((x13&bit)&&((x13&b1)==0u)){
u32 x1=x13^b1;
if(pp_build_sheet(0u,dw13,x1,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
if(b<30u&&(x13&(bit<<2u))){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,dw13,x2,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
}
}
bit <<= 1u;
}
if(nbr!=2u) return 0u;
if(!pp_build_sheet(0u,dw12,x12,0u-dw11-g_pre_sel.img6)) return 0u;
pp_gf_fixed_u();g_pre_sel.f12_vm=g_pp_vm;g_pre_sel.f12_vv=g_pp_vv;
}
{
if(!pp_build_both(dw15,ms0,0u-dw14,0u-g_pre_sel.dw10)) return 0u;
u32 w15_0=pp_gf_solve(0u),t15_0=0u-dw14,t15_1=0u-g_pre_sel.dw10;u32 forbid=g_pre_sel.core_xa|g_pre_sel.core_m_e20|core_me4_1q;u32 cg_forbid=forbid|(r2_dk>>2u)|(g_pre_sel.core_e1_20>>1u)|((g_pre_sel.core_m_e20&(~g_pre_sel.core_e1_20))<<1u);u32 s1_e1=S1(g_pre_sel.core_e1_20),k6_sup=0u,nk6=0u;g_pre_sel.k6_0=0u;g_pre_sel.k6_1=0u;g_pre_sel.k6_2=0u;g_pre_sel.k6_3=0u;g_pre_sel.k6_4=0u;g_pre_sel.k6_5=0u;pp_gf_init();u32 m1=1u;
for (u32 i=0u;i<32u;i++){
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,m1,cg_forbid,s1_e1)){
if(nk6==0u) g_pre_sel.k6_0=m1;else if(nk6==1u) g_pre_sel.k6_1=m1;
else if(nk6==2u) g_pre_sel.k6_2=m1;else if(nk6==3u) g_pre_sel.k6_3=m1;
nk6++;k6_sup|=m1;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 v=m1|m2;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_4=v;nk6++;k6_sup|=v;}
m2 <<= 1u;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 m3=m2<<1u;
for (u32 l=j+1u;l<32u;l++){
u32 v=m1|m2|m3;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_5=v;nk6++;k6_sup|=v;}
m3 <<= 1u;
}
m2 <<= 1u;
}
m1 <<= 1u;
}
if(nk6!=6u) return 0u;
u32 wm=w15_0;
if(wm&pp_msb32(g_pre_sel.k6_5)) wm^=g_pre_sel.k6_5;
if(wm&pp_msb32(g_pre_sel.k6_4)) wm^=g_pre_sel.k6_4;
if(wm&g_pre_sel.k6_3) wm^=g_pre_sel.k6_3;
if(wm&g_pre_sel.k6_2) wm^=g_pre_sel.k6_2;
if(wm&g_pre_sel.k6_1) wm^=g_pre_sel.k6_1;
if(wm&g_pre_sel.k6_0) wm^=g_pre_sel.k6_0;
wm^=g_pre_sel.k6_0^g_pre_sel.k6_1^g_pre_sel.k6_2^g_pre_sel.k6_3;g_pre_sel.w15_l=wm;u32 b0=S1(1u<<6u)&S1(1u<<25u);g_pre_sel.cg25_mask_u2=k6_sup|(r2_dk>>1u);g_pre_sel.cg25_val_u2=(wm&k6_sup)|(r2_dk>>1u);g_pre_sel.cg25_mask_u0=g_pre_sel.cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|b0;g_pre_sel.cg25_val_u0=g_pre_sel.cg25_val_u2|(r11_dk>>1u)|b0;
}
{
if(!pp_build_both(dw14,x14,0u-dw13,best_t16)) return 0u;
g_pre_sel.w14_l=pp_gf_solve(0u);
if(!pp_build_sheet(0u,dw4,x13,0u-dw12)) return 0u;
g_pre_sel.w4_ref=pp_gf_solve(0u);g_pre_sel.w5_ref=0x55555555u;u32 ring_ca=SHA256_K40_16;u32 ring_ce=SHA256_K40_16+SHA256_IV_3;u32 w16_ok=0u,w16_sel=0u;
for (u32 t=0u;t<PREPROC_P5_W16_LIM;t++){
u32 a_c=(s0(t+SHA256_K40_0)&(~g_pre_sel.core_xa))|g_pre_sel.ring_apm;u32 w_c=a_c-ring_ca;u32 e_c=ring_ce+w_c;
if((e_c&g_pre_sel.core_me4_2q)==g_pre_sel.core_ve4_2q &&
ds0_add(w_c,dk)==(0u-dw15)&&ds1_add(w_c,dk)==(0u-dw11)){
w16_sel=w_c;w16_ok=1u;break;
}
}
if(!w16_ok) return 0u;
g_pre_sel.w16_ref=w16_sel;g_pre_sel.ring_ca=ring_ca;g_pre_sel.ring_ce=ring_ce;
}
{
if(ds0_add(g_pre_sel.w14_l,dw14)!=(0u-dw13)||ds1_add(g_pre_sel.w14_l,dw14)!=best_t16) return 0u;
if(ds0_add(g_pre_sel.w4_ref,dw4)!=(0u-dw12)) return 0u;
u32 ring_ok=0u;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3);u32 u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);u32 w17=u0+u1;u32 aL=g_pre_sel.ring_ca+g_pre_sel.w16_ref;u32 bL=(u0&(~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0)))|(g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0);u32 cL=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a1_19;u32 cR=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a2_19;u32 dL=u5,dR=u5^dk;u32 eL=g_pre_sel.ring_ce+g_pre_sel.w16_ref;u32 fB=(u2&(~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2)))|g_pre_sel.cg25_val_u2;u32 fL=fB|g_pre_sel.core_e1_20,fR=fB|g_pre_sel.core_e2_20;u32 gB=u3&(~g_pre_sel.core_m_e19);u32 gL=gB|g_pre_sel.core_e1_19,gR=gB;u32 hR=u4|g_pre_sel.cg25_mask_u4,hL=hR+g_pre_sel.core_de18;
u32 t2L=S0(aL)+MAJ(aL,bL,cL),t2R=S0(aL)+MAJ(aL,bL,cR);u32 t1L=hL+S1(eL)+CH(eL,fL,gL)+SHA256_K40_17+w17;u32 t1R=hR+S1(eL)+CH(eL,fR,gR)+SHA256_K40_17+w17;u32 bad=(t2L^t2R)|((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^dk);u32 kw_g=g_pre_sel.w15_l^((cid&1u)?g_pre_sel.k6_0:0u)^((cid&2u)?g_pre_sel.k6_1:0u)
^ ((cid&4u)?g_pre_sel.k6_2:0u)^((cid&8u)?g_pre_sel.k6_3:0u)
^ ((cid&16u)?g_pre_sel.k6_4:0u)^((cid&32u)?g_pre_sel.k6_5:0u);bad|=(ds0_add(kw_g,dw15)^(0u-dw14))|(ds1_add(kw_g,dw15)^(0u-g_pre_sel.dw10));
if(bad==0u) ring_ok++;
}
if(ring_ok!=PREPROC_P5_RING) return 0u;
}
if((g_pre_sel.cg25_mask_u0&g_pre_sel.core_xa)!=0u||(g_pre_sel.cg25_mask_u2&g_pre_sel.core_m_e20)!=0u) return 0u;
return 1u;
}

/* Zero-trie S7 64x512 = 32,768 algebraic GF(2) super-cube decoders (0 B .bss trie, 0 B advice!) */
ALWAYS_INLINE u32 s7_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u;
u32 t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u,p78=t7|t8;
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t0<<5u)|((t1^1u)<<6u)|(t1<<7u)|(3u<<8u)
| ((t2^1u)*0x1C00u)|(t2<<13u)|(t3<<14u)|((t4^1u)<<16u)|(t4<<17u)|(t5<<18u)|(1u<<19u)
| ((t6^1u)*0xF00000u)|(t6<<24u)|((t7^1u)<<26u)|((t7^t8^1u)<<27u)|((p78^1u)*0x70000000u)|(p78<<31u);
}
ALWAYS_INLINE u32 s7_vv_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u;
u32 t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
return ((t0^1u)<<2u)|(t0<<4u)|((t1^1u)<<5u)|(t1<<6u)|((t2^1u)<<9u)|(t2<<10u)
| (t3<<13u)|((t4^1u)<<15u)|(t4<<16u)|(t5<<17u)|(t6<<19u)|(t7<<25u)|((t8^1u)<<26u)|(t8<<27u);
}
ALWAYS_INLINE u32 s7_d9_from_p(u32 p){
return 0x3ffd7bbfu^(((p>>3u)&1u)*0x00000780u)^(((p>>4u)&1u)*0x0000f800u)^(((p>>5u)&1u)*0x80000000u);
}
ALWAYS_INLINE u32 s7_d13_from_p(u32 p){
return 0x7cfbbd80u^((p&1u)*0x00007c00u)^(((p>>1u)&1u)*0x01ff8000u)^(((p>>2u)&1u)*0xfe000300u)^(((p>>5u)&1u)*0x00000300u);
}
ALWAYS_INLINE u32 s7_w14_from_p(u32 p){
return 0x2a9c75eau^((p&1u)*0x00001000u)^(((p>>1u)&1u)*0x61f11000u)^(((p>>2u)&1u)*0x80004800u)
^(((p>>3u)&1u)*0x00011000u)^(((p>>4u)&1u)*0x40100200u)^(((p>>5u)&1u)*0x0000c000u);
}
ALWAYS_INLINE u32 s7_rx_from_p(u32 p){
return 0x00004080u^((p&1u)*0x00001e28u)^(((p>>1u)&1u)*0x00044008u)^(((p>>2u)&1u)*0x000000a0u)^(((p>>5u)&1u)*0x00000080u);
}
LOCAL_NOINLINE u32 bind_preproc_sel(void){
g_pre_u0_keep=0xFFFFFFFFu;g_pre_u0_set=0u;g_pre_m_a19_inv=0xFFFFFFFFu;g_pre_core_a1_19=0u;g_pre_core_a2_19=0u;g_pre_u2_keep=0xFFFFFFFFu;g_pre_cg25_val_u2=0u;g_pre_core_e1_20=0u;g_pre_core_e2_20=0u;g_pre_m_e19_inv=0xFFFFFFFFu;g_pre_core_e1_19=0u;g_pre_cg25_mask_u4=0u;g_pre_core_de18_xor=0u;p1_outer_t fm=unpack_outer_148b(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu);u32 wbad=((~fm.A15)^(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0))
| ((~fm.AL14)^g_pre_sel.core_m_a19)
| ((~fm.EL15)^(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2))
| ((~fm.ER14)^g_pre_sel.core_m_e19)
| ((~fm.ER13)^g_pre_sel.cg25_mask_u4);
if(wbad!=0u) return 0u;
u32 x12=g_pre_sel.f12_vm,x13=g_pre_sel.f13_vm0|B31_DK;
u32 d4=g_pre_sel.dw4,d13_ref=g_pre_sel.dw13,d14=g_pre_sel.dw14,d11=g_pre_sel.dw11,im6=g_pre_sel.img6;
u32 d12_0=s7_rc_from_t(0u)-d4;
if(!pp_build_sheet(0u,d13_ref,x13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;
/* Constructively verify ALL 512/512 S7 dW[12] twins against g12 (constant pv & 3 affine rows) + g4! */
for (u32 t=0u;t<512u;t++){
u32 vv=s7_vv_from_t(t),d12=s7_rc_from_t(t)-d4;
if(!pp_build_sheet(0u,d12,x12,0u-d11-im6)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=x12||g_pp_vv!=vv||g_pp_gf.pv!=0xAE2BA674u) return 0u;
if(pp_gf_get(21u)!=0x00220001u||((g_pp_gf.rhs>>21u)&1u)!=1u) return 0u;
if(pp_gf_get(29u)!=0x22000100u||((g_pp_gf.rhs>>29u)&1u)!=0u) return 0u;
if(pp_gf_get(31u)!=0x80110000u||((g_pp_gf.rhs>>31u)&1u)!=1u) return 0u;
if(!pp_build_sheet(0u,d4,x13,0u-d12)) return 0u;
}
/* Constructively verify ALL 64/64 (d9, d13, w14, rx) cube pairs against F_14_01, g13, and g4(d4=-d13, so dW[20]=0)! */
for (u32 p=0u;p<64u;p++){
u32 d9=s7_d9_from_p(p),d13=s7_d13_from_p(p),d4_p=0u-d13,w14=s7_w14_from_p(p),rx=s7_rx_from_p(p);
if((cold_ds0(w14,d14)+d13)!=0u) return 0u;
if((ds1_add(w14,d14)+d9)!=B31_DK) return 0u;
if((w14&0x1FFu)!=0x1EAu||(d13&0xFFu)!=0x80u||(d4_p+d13)!=0u) return 0u;
if(!pp_build_sheet(0u,d13,x13,0u-d12_0)) return 0u;
if(g_pp_gf.pv!=ref_pv||(g_pp_gf.rhs^ref_rhs)!=rx) return 0u;
if(!pp_build_sheet(0u,d4_p,x13,0u-d12_0)) return 0u;
if(!pp_build_sheet(0u,d13,x13,0u-(s7_rc_from_t(255u)-d4))) return 0u;
if(g_pp_gf.pv!=ref_pv) return 0u;
}
g_pre_ring_ca=g_pre_sel.ring_ca;g_pre_ring_ce=g_pre_sel.ring_ce;g_pre_ring_apm=g_pre_sel.ring_apm;g_pre_w16_ref=g_pre_sel.w16_ref;g_pre_w15_l=g_pre_sel.w15_l;g_pre_w14_l=g_pre_sel.w14_l;g_pre_w4_ref=g_pre_sel.w4_ref;g_pre_w5_ref=g_pre_sel.w5_ref;g_pre_dw15=g_pre_sel.dw15;g_pre_dw14=g_pre_sel.dw14;g_pre_dw13=g_pre_sel.dw13;g_pre_dw12=g_pre_sel.dw12;g_pre_dw11=g_pre_sel.dw11;g_pre_dw10=g_pre_sel.dw10;g_pre_dw9=g_pre_sel.dw9;g_pre_dw4=g_pre_sel.dw4;g_pre_f13_vm0=g_pre_sel.f13_vm0;g_pre_f13_vv0=g_pre_sel.f13_vv0;g_pre_f13_vm1=g_pre_sel.f13_vm1;g_pre_f13_vv1=g_pre_sel.f13_vv1;g_pre_f13_vm2=g_pre_sel.f13_vm2;g_pre_f13_vv2=g_pre_sel.f13_vv2;g_pre_f12_vm=g_pre_sel.f12_vm;g_pre_f12_vv=g_pre_sel.f12_vv;
g_pre_core_xa=g_pre_sel.core_xa;g_pre_core_me4_2q=g_pre_sel.core_me4_2q;g_pre_core_ve4_2q=g_pre_sel.core_ve4_2q;g_pre_core_m_a19=g_pre_sel.core_m_a19;g_pre_core_a1_19=g_pre_sel.core_a1_19;g_pre_core_a2_19=g_pre_sel.core_a2_19;g_pre_core_m_e20=g_pre_sel.core_m_e20;g_pre_core_e1_20=g_pre_sel.core_e1_20;g_pre_core_e2_20=g_pre_sel.core_e2_20;g_pre_core_m_e19=g_pre_sel.core_m_e19;g_pre_core_e1_19=g_pre_sel.core_e1_19;g_pre_core_e2_19=g_pre_sel.core_e2_19;g_pre_core_de18=g_pre_sel.core_de18;g_pre_core_de18_xor=g_pre_sel.core_de18_xor;g_pre_cg25_mask_u0=g_pre_sel.cg25_mask_u0;g_pre_cg25_val_u0=g_pre_sel.cg25_val_u0;g_pre_cg25_mask_u2=g_pre_sel.cg25_mask_u2;g_pre_cg25_val_u2=g_pre_sel.cg25_val_u2;g_pre_cg25_mask_u4=g_pre_sel.cg25_mask_u4;
g_pre_k6_0=g_pre_sel.k6_0;g_pre_k6_1=g_pre_sel.k6_1;g_pre_k6_2=g_pre_sel.k6_2;g_pre_k6_3=g_pre_sel.k6_3;g_pre_k6_4=g_pre_sel.k6_4;g_pre_k6_5=g_pre_sel.k6_5;g_pre_img0=g_pre_sel.img0;g_pre_img1=g_pre_sel.img1;g_pre_img2=g_pre_sel.img2;g_pre_img3=g_pre_sel.img3;g_pre_img4=g_pre_sel.img4;g_pre_img5=g_pre_sel.img5;g_pre_img6=g_pre_sel.img6;g_pre_img7=g_pre_sel.img7;g_pre_u0_keep=~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0);g_pre_u0_set=g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0;g_pre_m_a19_inv=~g_pre_sel.core_m_a19;g_pre_u2_keep=~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2);g_pre_m_e19_inv=~g_pre_sel.core_m_e19;g_pre_kw15l=SHA256_K40_15+g_pre_sel.w15_l;g_pre_kw15r=g_pre_kw15l+g_pre_sel.dw15;g_pre_kw14l=SHA256_K40_14+g_pre_sel.w14_l;g_pre_kw14r=g_pre_kw14l+g_pre_sel.dw14;
g_pre_kw13r_m1=(SHA256_K40_13+g_pre_sel.dw13)-1u;g_pre_rhs_c=g_pre_sel.dw4+g_pre_sel.dw12;
return 1u;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w0:(s1(w14)+w9+s0(w1)+w0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){
g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){
g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);
}
typedef struct {
u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;
} lsbeq_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;
} bw_stream_t;
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=m00|(m11>>16u)|(m01<<16u);u32 nxt_hi=m10|(m01>>16u)|(m11<<16u);u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
} else {
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}
{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}
{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}
{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}
{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}
{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}
{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL);u16 v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1);u16 m10=(u16)( t2&~t1),m11=(u16)( t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid);u16 c1=(u16)( p_odd&mid);u16 c3=(u16)( p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,
u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,
u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)
| ((rhs&1u)<<4u)|((a1_mb&1u)<<5u)| ((a1_mx&1u)<<6u)| ((a2_mb&1u)<<7u)
| ((a2_mx&1u)<<8u)| ((e1_cb&1u)<<9u)| ((e1_ce&1u)<<10u)| ((e2_cb&1u)<<11u)
| ((e2_ce&1u)<<12u)| ((vfix&1u)<<13u)| ((vval&1u)<<14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));
u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;
u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 bit_u32_const(u32 x,u32 idx){
x=((idx>>4u)&1u)?(x>>16u):x;x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1;u32 se1=be1+ubit+c2,se2=be2+ubit+c3;u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))
- ((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)((u8)st.ca1&1u),ba2=(u8)((u8)st.ca2&1u),be1=(u8)((u8)st.ce1&1u),be2=(u8)((u8)st.ce2&1u),br=(u8)((u8)st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((u8)((u8)st.a1_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 A0=((u8)((u8)st.a1_mb&1u))?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((u8)((u8)st.e2_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 B0=((u8)((u8)st.e2_cb&1u))?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((u8)((u8)st.a2_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~(((u8)((u8)st.a2_mb&1u))?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));
u16 e1_ce=((u8)((u8)st.e1_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~(((u8)((u8)st.e1_cb&1u))?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),
(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,1u):0ULL;st.cur=n0|n1;st.a1_mb >>= 1u;st.a1_mx >>= 1u;st.a2_mb >>= 1u;st.a2_mx >>= 1u;st.e1_cb >>= 1u;st.e1_ce >>= 1u;st.e2_cb >>= 1u;st.e2_ce >>= 1u;st.ca1 >>= 1u;st.ca2 >>= 1u;st.ce1 >>= 1u;st.ce2 >>= 1u;st.rhs >>= 1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((sh_id==3u)?((X)>>24u):((X)>>28u)))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword,u32 nbits){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<nbits;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12

ALWAYS_INLINE u32 eq13_step_force_rcb(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,
u32 brhs_b,u32 c_rhs,u32 ubit,u32 *out_rcb,u32 *out_ncr){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;
u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 lhs=6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u)))
- ((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u))));
u32 rbit=lhs&1u,rcb=rbit^brhs_b^c_rhs;
*out_rcb=rcb;*out_ncr=(brhs_b+rcb+c_rhs)>>1u;
return ((((lhs-rbit)>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
LOCAL_NOINLINE u32 extract_f12_bitslice(lsbeq_t eq_not,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u64 lim_e12_ok=use_eq12_cap?(g_sup_eq12_hi<P1_SUP_EQ12_HI):(g_p2s_e12_hi<P2_SUP_RECON_E12_HI);
if(!lim_e12_ok) return 0u;
if(use_eq12_cap) SUP_HL_INC(g_sup_eq12_lo,g_sup_eq12_hi); else SUP_HL_INC(g_p2s_e12_lo,g_p2s_e12_hi);
g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;u32 cnt=0u;
u32 fb0=f12_vv&0x74u,fb1=(f12_vv>>8u)&0xA6u,fb2=(f12_vv>>16u)&0x0Bu,fb3=(f12_vv>>24u)&0x0Eu;
u32 u16_f=(f12_vv>>16u)&1u,u25_f=(f12_vv>>25u)&1u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 ub0=fb0|(m0&3u)|((m0&4u)<<1u)|((m0&8u)<<4u);u32 s8=eq12_run_chunk(2u,0u,ub0,8u);if(s8&0x80u) continue;
for (u32 m1=0u;m1<16u&&cnt<P1_CAP_I12;m1++){
u32 ub1=fb1|(m1&1u)|((m1&6u)<<2u)|((m1&8u)<<3u);u32 s16=eq12_run_chunk(s8,1u,ub1,8u);if(s16&0x80u) continue;
u32 u29_f=u25_f^(m1&1u)^1u;
for (u32 m2=0u;m2<32u&&cnt<P1_CAP_I12;m2++){
u32 ub2=fb2|((m2&1u)<<2u)|((m2&30u)<<3u);u32 s24=eq12_run_chunk(s16,2u,ub2,8u);if(s24&0x80u) continue;
u32 u31_f=u16_f^((m2>>1u)&1u);
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=fb3|m3;u32 s28=eq12_run_chunk(s24,3u,ub3,4u);if(s28&0x80u) continue;
for (u32 m4=0u;m4<4u&&cnt<P1_CAP_I12;m4++){
u32 ub4=(m4&1u)|(u29_f<<1u)|((m4&2u)<<1u)|(u31_f<<3u);u32 s32=eq12_run_chunk(s28,4u,ub4,4u);if(s32&0x80u) continue;u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u)|(ub4<<28u);wr_r11_10(128u+cnt,~uval);cnt++;
}
}
}
}
}
return cnt;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);u64 rev=bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));vnext=g_ext_reach[b]&rev;
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==11u){
ok=(((ds0_add(w,g_pre_dw11)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
} else if(fmode==10u){
ok=(((ds0_add(w,g_pre_dw10)+g_pre_dw9-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp];u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
}
continue;
}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){
sp++;
if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);
acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u;u32 s2=odd?(src4>>1u):src4;u32 out=(s2&1u)|((s2>>1u)&2u);u32 q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;
return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u;u32 q0=(((delta+odd)>>1u)-2u)&3u;u32 t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);
return odd?(p4<<1u):p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 o00=s3_nib_fwd(lo4,d_00),o01=s3_nib_fwd(lo4,d_01);u32 o10=s3_nib_fwd(hi4,d_10),o11=s3_nib_fwd(hi4,d_11);u32 n_lo=o00|(dw_hi_b?0u:(o01|o10));u32 n_hi=o11|(dw_hi_b?(o01|o10):0u);
return n_lo|(n_hi<<4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 t_mid=dw_hi_b?n_hi:n_lo;u32 p_lo=s3_nib_bwd(n_lo,d_00)|s3_nib_bwd(t_mid,d_01);u32 p_hi=s3_nib_bwd(t_mid,d_10)|s3_nib_bwd(n_hi,d_11);
return p_lo|(p_hi<<4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,
u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_hi_0=dW>>18u,k_lo_0=K_tgt;u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u;u32 dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u;u32 dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){
dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){
v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi >>= 8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));
}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt){
if(n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;}
}
}
sp--;stk_su >>= 5u;hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL);u32 wb=top>>3u;
if(wb>=2u){
sp--;stk_su >>= 5u;
if(sp<=11u){
hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
}
continue;
}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u;u32 sr=wb+(dw_w&1u)+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)
+ ((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns)
: bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);
if(ok_v){
sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
}
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)
| ((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u;u32 c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u;u32 nx=0u;u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 out4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
out4=s3_nib_fwd((src),del);\
} else { \
out4=((src)!=0u)?4u:0u;\
} \
u32 o16=(se2>>1u)?(out4<<4u):out4;\
o16=(se1>>1u)?(o16<<8u):o16;\
nx|=o16;\
} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u;u32 t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 nce1=se1>>1u,nce2=se2>>1u;\
u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);\
u32 p4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
p4=s3_nib_bwd(dst,del);\
} else { \
p4=((dst&4u)!=0u)?0xFu:0u;\
} \
(outv)|=p4;\
} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;
for (u32 b=0u;b<32u;b++){
cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return 0u;
ce1_w >>= 1u;ce2_w >>= 1u;rhs_w >>= 1u;msk_w >>= 1u;ec1 >>= 1u;ee1 >>= 1u;ec2 >>= 1u;ee2 >>= 1u;
}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return res;
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,
ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);
}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){
vis++;u32 w6=0u-acc;
if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){
res.ok=1u;res.w=w6;return res;
}
sp--;acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;
}
u32 packed=(u32)g_f6_stk_su[sp];u32 u=packed>>4u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
}
continue;
}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))
- ((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u);u32 rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){
u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);
if(bit_u16_const(g_f6_vnext[sp],ns)){
sp++;
if(sp<32u) g_f6_stk_su[sp]=(u8)ns;
acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
}
}
if(sp<=32u) res.cap_hit=1u;
return res;
}

LOCAL_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p6){
u32 d9_p=s7_d9_from_p(p6),d13_p=s7_d13_from_p(p6),w14_p=s7_w14_from_p(p6);
ver_res_t vr;vr.ok=0u;vr.A0=0u;vr.B0=0u;state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9];
u32 ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9];
u32 qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,g_pre_w16_ref,SHA256_K40_16);stR=sha256_round_val(stR,g_pre_w16_ref+B31_DK,SHA256_K40_16);
u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad|=((stL.w[0]&g_pre_core_xa)^g_pre_ring_apm)|((stL.w[1]&g_pre_core_xa)^g_pre_ring_apm);
bad|=((stL.w[4]&g_pre_core_me4_2q)^g_pre_core_ve4_2q);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[3]^stR.w[3])^B31_DK);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^g_pre_core_e2_19)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);
bad|=((stL.w[0]-g_pre_w16_ref)^g_pre_ring_ca)|((stL.w[4]-g_pre_w16_ref)^g_pre_ring_ce);
bad|=((stL.w[1]&g_pre_cg25_mask_u0)^g_pre_cg25_val_u0)|((stL.w[5]&g_pre_cg25_mask_u2)^g_pre_cg25_val_u2)|((stR.w[7]&g_pre_cg25_mask_u4)^g_pre_cg25_mask_u4);
bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3];
u32 st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){
u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3);u32 _nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);
st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;
}
u32 A0=st0,B0=st1;u32 a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0);u32 cv2=e2s-a2+T2_1;u32 T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2);u32 cv3=e1s-a1+T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0];u32 ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){
u32 kr=sha256_k40_at(r);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2;
u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;
sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;
}
ml0=g_pre_w16_ref-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11];
u32 ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11];
u32 mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u;u32 m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0;u32 nwr=s1(mr14)+mr9+s0(mr1)+mr0;u32 d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;
else if(t<20u) sbad|=d&P1_FIBER_MASK;
else if(t<25u) sbad|=d&m20;
else if(t==25u) sbad|=(d^B31_DK)&m20;
else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
u32 y12=cold_ds0(g_recon_tmp.wl.w[12],d12_twin)+g_pre_dw11;u32 f12_ok=0u;
if(((y12+g_pre_img0)&P1_FIBER_MASK)==0u||((y12+g_pre_img1)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img2)&P1_FIBER_MASK)==0u||((y12+g_pre_img3)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img4)&P1_FIBER_MASK)==0u||((y12+g_pre_img5)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img6)&P1_FIBER_MASK)==0u||((y12+g_pre_img7)&P1_FIBER_MASK)==0u) f12_ok=1u;
if(!f12_ok) sbad|=1u;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],d13_p)+d12_twin)&P1_FIBER_MASK;
sbad|=(cold_ds0(w14_p,g_pre_dw14)+d13_p)&P1_FIBER_MASK;
sbad|=(ds1_add(w14_p,g_pre_dw14)+d9_p+B31_DK)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_pre_w16_ref,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;
return vr;
}
LOCAL_NOINLINE u32 dedup_check_blk8_60(u32 w,u32 a38_lo25,u32 a39_cv){
u32 dup=0u,base_m=w<<3u;blk8_u32_t p2_blk=g_pay2[w];blk8_u32_t p3_blk=g_pay3[w];
for (u32 l=0u;l<8u;l++){
u32 pv2=sel8_u32(p2_blk,l);u32 pv3=sel8_u32(p3_blk,l)&P1_A38_MASK;
if((base_m+l)<g_ncores&&pv3==a38_lo25&&pv2==a39_cv) dup=1u;
}
return dup;
}
LOCAL_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p){
blk16_t b0=g_recon_b0;state8_t cv1=g_recon_cv1;
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3];
u32 s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt);u32 e2=s4_2-T2_1+cv1.w[2];u32 w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]);u32 e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,d4_p)!=(0u-d12_twin)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0;u32 b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){
u32 kr=sha256_k40_at(rr);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2;
u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;
sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;
}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;
g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;
g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-g_pre_dw11)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){
u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;
}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15;u32 a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL);u32 e15L_b=dL+t1_15L_b;
u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15;u32 a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR);u32 e15R_b=dR+t1_15R_b;
u32 r16L_k=gL+SHA256_K40_16+w16;u32 r16R_k=gR+SHA256_K40_16+w16+B31_DK;u32 w15=g_pre_w15_l;u32 n_comp=0u;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((a15L&g_pre_core_xa)==g_pre_ring_apm)&(u32)((e15L&g_pre_core_m_e20)==g_pre_core_e1_20)&(u32)((e15R&g_pre_core_m_e20)==g_pre_core_e2_20)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR);
u32 e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)((a16L&g_pre_core_xa)==g_pre_core_xa)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){
n_comp++;g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(cv1,g_recon_tmp.wl),hr=compress40_reg(cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff==0u){
for (u32 wi=0u;wi<16u;wi++){ store_out_m0_u32(4u*wi,b0.w[wi]);store_out_m1_u32(4u*wi,b0.w[wi]);store_out_m0_u32(64u+4u*wi,g_recon_tmp.wl.w[wi]);store_out_m1_u32(64u+4u*wi,g_recon_tmp.wr.w[wi]); }
g_r40_found=1u;return 1u;
}
}
u32 s=lo+1u;u32 d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 d12_tw=g_surv_f12.d12,p6=g_surv_f12.p6;
u32 d9_p=s7_d9_from_p(p6),d13_p=s7_d13_from_p(p6),d4_p=0u-d13_p,w14_p=s7_w14_from_p(p6);
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;
u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5);
u32 T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9);
u32 CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+d12_tw);
u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4);
u32 T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-g_pre_dw11,CE7_L-T1_7_L,CE7_R-g_pre_dw11,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
if(mode_recon){ if(g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u; SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi); }
else { if(g_sup_ext11>=P1_SUP_EXT11) return 0u; g_sup_ext11++; }
u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
if(n11==0u) return 0u;
#define P12_OK_ALL() (mode_recon?(g_p2s_b10_hi<P2_SUP_RECON_B10_HI&&g_p2s_e10_hi<P2_SUP_RECON_E10_HI&&g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_bw_eq10<P1_SUP_BW_EQ10&&g_sup_eq10<P1_SUP_EQ10&&g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_E10() (mode_recon?(g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_CH2() (mode_recon?(g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&P12_OK_ALL();i11++){
u32 w11=rd_r11_10(i11);u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+g_pre_dw11);u32 AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3),T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10,CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;
u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-d9_p);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};
if(mode_recon) SUP_HL_INC(g_p2s_b10_lo,g_p2s_b10_hi); else g_sup_bw_eq10++;
if(!bitwave_lsb_exists_full(eq10)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_e10_lo,g_p2s_e10_hi); else g_sup_eq10++;
u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&P12_OK_E10();i10++){
u32 w10=rd_r11_10(64u+i10);u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10);u32 AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2),T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9,CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-d9_p)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u;u32 K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-d4_p;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi); else g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p);u32 EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi); else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8);u32 EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L;u32 CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi); else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7);u32 E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi); else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi); else g_sup_r5++;root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6,E2=CE2_L-w6,dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+g_pre_dw11;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+d13_p;g_recon_tmp.wr.w[14]=w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(d12_tw,p6);if(!vr.ok) continue;
if(mode_recon){
if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ return confirm_full_collision(A0_tgt,B0_tgt,d12_tw,d4_p); }
continue;
}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
/* kp=7 shared pre-filter: retain only cores with A38[31:25] == 0! */
if((A38_cv>>25u)!=0u) return 1u;
u32 a38_lo25=A38_cv&P1_A38_MASK;u32 dup=0u;
for (u32 w=0u;w<R40_CORE_W256;w++){ dup|=dedup_check_blk8_60(w,a38_lo25,A39_cv); }
if(!dup&&g_ncores<R40_MAX_CORES){
core128_t pk=pack_core128(g_surv_f12.win_hi,g_surv_f12.win_lo,A39_cv,a38_lo25);wr_core_slot(g_ncores,pk);g_ncores++;
}
return 1u;
}
}
}
}
}
return 0u;
}
#undef P12_OK_CH2
#undef P12_OK_E10
#undef P12_OK_ALL
LOCAL_NOINLINE void lazy_update_p(u32 p6);
LOCAL_NOINLINE u32 on_f13_root(u32 w13,u32 t9,u32 p6,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
if(!mode_recon){
if(g_win_f13>=P1_CAP_F13_WIN||g_win_f12>=P1_CAP_F12_BW) return 0u;
g_win_f13++;
} else if(g_p2s_f12_hi>=P2_SUP_RECON_F12_HI||g_p2s_r5_hi>=P2_SUP_RECON_R5_HI){
return 0u;
}
/* Reconstruct full 32b p6-specific EL10..ER9_b1 only on actual f13 roots (~0.062/outer)! */
lazy_update_p(p6);
u32 d12_tw=s7_rc_from_t(t9)-g_pre_dw4,f12_vv=s7_vv_from_t(t9);
u32 EL9_b=g_eq13_ctx.EL9_b1-1u,ER9_b=g_eq13_ctx.ER9_b1-1u;
u32 T1_8_Lb=g_eq13_ctx.AL8-g_eq13_ctx.s0_AL7,T1_8_Rb=g_eq13_ctx.AR8-g_eq13_ctx.s0_AR7;
u32 CE8_Lb=g_eq13_ctx.T1_12_L-g_eq13_ctx.s1_EL11-SHA256_K40_12,CE8_Rb=g_eq13_ctx.T1_12_R-g_eq13_ctx.s1_ER11-SHA256_K40_12;
u32 EL9=EL9_b-w13,ER9=ER9_b-w13;u32 AL5=EL9-g_eq13_ctx.T1_9_L,AR5=ER9-g_eq13_ctx.T1_9_R;
u32 T1_8_L=T1_8_Lb-cold_MAJ(g_eq13_ctx.AL7,g_eq13_ctx.AL6,AL5),T1_8_R=T1_8_Rb-cold_MAJ(g_eq13_ctx.AR7,g_eq13_ctx.AR6,AR5);
u32 CE8_L=CE8_Lb-cold_CH(g_eq13_ctx.EL11,g_eq13_ctx.EL10,EL9),CE8_R=CE8_Rb-cold_CH(g_eq13_ctx.ER11,g_eq13_ctx.ER10,ER9);
u32 rhs12=((g_eq13_ctx.AR7-g_eq13_ctx.AL7)-(cold_S0(g_eq13_ctx.AR6)-cold_S0(g_eq13_ctx.AL6)))-((g_eq13_ctx.T1_11_R-g_eq13_ctx.T1_11_L)-(cold_S1(g_eq13_ctx.ER10)-cold_S1(g_eq13_ctx.EL10))-g_pre_dw11);
lsbeq_t eq12_not={g_eq13_ctx.AR6,AR5,g_eq13_ctx.AL6,AL5,g_eq13_ctx.ER10,ER9,g_eq13_ctx.EL10,EL9,(CE8_R-T1_8_R-d12_tw)+1u,(CE8_L-T1_8_L)+1u,(CE8_R-d12_tw)+1u,CE8_L+1u,rhs12};
u32 n12=extract_f12_bitslice(eq12_not,f12_vv,mode_recon?0u:1u);
if(n12==0u) return 0u;
g_surv_f12.AL8=g_eq13_ctx.AL8;g_surv_f12.AR8=g_eq13_ctx.AR8;g_surv_f12.AL7=g_eq13_ctx.AL7;g_surv_f12.AR7=g_eq13_ctx.AR7;g_surv_f12.AL6=g_eq13_ctx.AL6;g_surv_f12.AR6=g_eq13_ctx.AR6;
g_surv_f12.EL11=g_eq13_ctx.EL11;g_surv_f12.ER11=g_eq13_ctx.ER11;g_surv_f12.EL10=g_eq13_ctx.EL10;g_surv_f12.ER10=g_eq13_ctx.ER10;
g_surv_f12.T1_12_L=g_eq13_ctx.T1_12_L;g_surv_f12.T1_12_R=g_eq13_ctx.T1_12_R;g_surv_f12.T1_11_L=g_eq13_ctx.T1_11_L;g_surv_f12.T1_11_R=g_eq13_ctx.T1_11_R;
g_surv_f12.T1_10_L=g_eq13_ctx.T1_10_L;g_surv_f12.T1_10_R=g_eq13_ctx.T1_10_R;g_surv_f12.T1_9_L=g_eq13_ctx.T1_9_L;g_surv_f12.T1_9_R=g_eq13_ctx.T1_9_R;
g_surv_f12.T1_8_Lb=T1_8_Lb;g_surv_f12.T1_8_Rb=T1_8_Rb;g_surv_f12.CE8_Lb=CE8_Lb;g_surv_f12.CE8_Rb=CE8_Rb;g_surv_f12.EL9_b=EL9_b;g_surv_f12.ER9_b=ER9_b;
g_surv_f12.win_lo=g_eq13_ctx.win_lo;g_surv_f12.win_hi=g_eq13_ctx.win_hi;g_surv_f12.w13=w13;g_surv_f12.d12=d12_tw;g_surv_f12.p6=p6;
for (u32 i12=0u;i12<n12&&i12<P1_CAP_I12&&(mode_recon?(g_p2s_f12_hi<P2_SUP_RECON_F12_HI):(g_win_f12<P1_CAP_F12_BW));i12++){
g_surv_f12.w12=rd_r11_10(128u+i12);g_surv_f12.i12=i12;
if(mode_recon) SUP_HL_INC(g_p2s_f12_lo,g_p2s_f12_hi); else g_win_f12++;
if(close_f12_inner(mode_recon,A0_tgt,B0_tgt)) return 1u;
}
return 0u;
}
/* Zero-memo 1-bit streaming lazy step (exact 71 g/bit, 11 borrows packed in c11, ZERO lazy_update_p calls in eq13!). */
ALWAYS_INLINE u32 fs1_b(u32 x,u32 y,u32 bi,u32 *bo){
u32 xy=x^y;*bo=((~x&y)|(~xy&bi))&1u;return (xy^bi)&1u;
}
LOCAL_NOINLINE u32 lazy_step_bit_eq13(u32 b,u32 st,u32 w14_b,u32 d13_b,u32 c11,u32 cr,u32 rf,u32 wb,u32 mode_f,u32 *out_c11,u32 *out_rcb,u32 *out_ncr){
u32 b0=c11&1u,b1=(c11>>1u)&1u,b2=(c11>>2u)&1u,b3=(c11>>3u)&1u,b4=(c11>>4u)&1u,b5=(c11>>5u)&1u;
u32 b6=(c11>>6u)&1u,b7=(c11>>7u)&1u,b8=(c11>>8u)&1u,b9=(c11>>9u)&1u,b10=(c11>>10u)&1u;
u32 bo0,bo1,bo2,bo3,bo4,bo5,bo6,bo7,bo8,bo9,bo10;
u32 el10=fs1_b((g_eq13_ctx.h_EL10_b>>b)&1u,w14_b,b0,&bo0);
u32 er10=fs1_b((g_eq13_ctx.h_ER10_b>>b)&1u,w14_b,b1,&bo1);
u32 al6=fs1_b(el10,(g_eq13_ctx.h_T10L_b>>b)&1u,b2,&bo2);
u32 ar6=fs1_b(er10,(g_eq13_ctx.h_T10R_b>>b)&1u,b3,&bo3);
u32 al8=(g_eq13_ctx.AL8>>b)&1u,al7=(g_eq13_ctx.AL7>>b)&1u,ar8=(g_eq13_ctx.AR8>>b)&1u,ar7=(g_eq13_ctx.AR7>>b)&1u;
u32 el12=(g_eq13_ctx.h_EL12>>b)&1u,el11=(g_eq13_ctx.EL11>>b)&1u,er12=(g_eq13_ctx.h_ER12>>b)&1u,er11=(g_eq13_ctx.ER11>>b)&1u;
u32 t9l=fs1_b((g_eq13_ctx.h_T9L_b>>b)&1u,((al8&al7)|(al8&al6)|(al7&al6)),b4,&bo4);
u32 t9r=fs1_b((g_eq13_ctx.h_T9R_b>>b)&1u,((ar8&ar7)|(ar8&ar6)|(ar7&ar6)),b5,&bo5);
u32 el9=fs1_b((g_eq13_ctx.h_EL9_b>>b)&1u,((el12&el11)|((~el12&1u)&el10)),b6,&bo6);
u32 er9a=fs1_b((g_eq13_ctx.h_ER9_b>>b)&1u,d13_b,b7,&bo7);
u32 er9=fs1_b(er9a,((er12&er11)|((~er12&1u)&er10)),b8,&bo8);
u32 ca1=fs1_b(er9,t9r,b9,&bo9);
u32 ca2=fs1_b(el9,t9l,b10,&bo10);
*out_c11=bo0|(bo1<<1u)|(bo2<<2u)|(bo3<<3u)|(bo4<<4u)|(bo5<<5u)|(bo6<<6u)|(bo7<<7u)|(bo8<<8u)|(bo9<<9u)|(bo10<<10u);
if(mode_f==2u) return 0u;
u32 a1m=ar7&ar6,a1x=ar7^ar6,a2m=al7&al6,a2x=al7^al6,e1b=er11&er10,e1e=er11^1u,e2b=el11&el10,e2e=el11^1u;
u32 brb=(g_eq13_ctx.w.rhs>>b)&1u;
if(mode_f==1u){
return eq13_step_force_rcb(st,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ca1,ca2,er9,el9,brb,cr,wb^1u,out_rcb,out_ncr);
}
u32 sr=brb+rf+cr;*out_ncr=sr>>1u;
return eq13_step_u(st,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ca1,ca2,er9,el9,sr&1u,wb^1u);
}
LOCAL_NOINLINE u32 lazy_c11_init_lo6(void){
u32 c11=0u,d1=0u,d2=0u;
for (u32 b=0u;b<6u;b++){
(void)lazy_step_bit_eq13(b,0u,(0xEAu>>b)&1u,(0x80u>>b)&1u,c11,0u,0u,0u,2u,&c11,&d1,&d2);
}
return c11;
}
LOCAL_NOINLINE void lazy_update_p(u32 p6){
u32 w14=s7_w14_from_p(p6),d13=s7_d13_from_p(p6);
u32 EL10=g_eq13_ctx.h_EL10_b-w14,ER10=g_eq13_ctx.h_ER10_b-w14;
u32 AL6=EL10-g_eq13_ctx.h_T10L_b,AR6=ER10-g_eq13_ctx.h_T10R_b;
u32 T9L=g_eq13_ctx.h_T9L_b-MAJ(g_eq13_ctx.AL8,g_eq13_ctx.AL7,AL6);
u32 T9R=g_eq13_ctx.h_T9R_b-MAJ(g_eq13_ctx.AR8,g_eq13_ctx.AR7,AR6);
u32 EL9_b1=g_eq13_ctx.h_EL9_b-CH(g_eq13_ctx.h_EL12,g_eq13_ctx.EL11,EL10);
u32 ER9_b1=(g_eq13_ctx.h_ER9_b-d13)-CH(g_eq13_ctx.h_ER12,g_eq13_ctx.ER11,ER10);
g_eq13_ctx.w.a1_mb=g_eq13_ctx.AR7&AR6;g_eq13_ctx.w.a1_mx=g_eq13_ctx.AR7^AR6;
g_eq13_ctx.w.a2_mb=g_eq13_ctx.AL7&AL6;g_eq13_ctx.w.a2_mx=g_eq13_ctx.AL7^AL6;
g_eq13_ctx.w.e1_cb=g_eq13_ctx.ER11&ER10;g_eq13_ctx.w.e2_cb=g_eq13_ctx.EL11&EL10;
g_eq13_ctx.w.ca1=ER9_b1-T9R;g_eq13_ctx.w.ca2=EL9_b1-T9L;
g_eq13_ctx.w.ce1=ER9_b1;g_eq13_ctx.w.ce2=EL9_b1;
g_eq13_ctx.EL10=EL10;g_eq13_ctx.ER10=ER10;g_eq13_ctx.AL6=AL6;g_eq13_ctx.AR6=AR6;
g_eq13_ctx.T1_9_L=T9L;g_eq13_ctx.T1_9_R=T9R;g_eq13_ctx.EL9_b1=EL9_b1;g_eq13_ctx.ER9_b1=ER9_b1;
g_eq13_ctx.d_p12=p6;g_eq13_ctx.d_rx=s7_rx_from_p(p6);
}
/* Generalized S7 64x512 parity-forced eq13 b=12..31 pure-scalar nested search (ZERO local arrays, ZERO ab=5!) */
LOCAL_NOINLINE u32 eq13_s7_hi20_dfs(void){
u32 mode_recon=g_eq13_ctx.d_mode,A0_tgt=g_eq13_ctx.d_A0,B0_tgt=g_eq13_ctx.d_B0;
u32 p_b11_sv=g_eq13_ctx.d_p12,v12_sv=g_eq13_ctx.d_v13;
u32 st12=g_eq13_ctx.d_st12,cr12=g_eq13_ctx.d_cr12,w12=g_eq13_ctx.d_wlo12,t12=g_eq13_ctx.d_t12,c11_12=g_eq13_ctx.d_c11;
u32 t0=t12&1u,t1=(t12>>1u)&1u,t2=(t12>>2u)&1u;
u32 p_cur=p_b11_sv|(v12_sv<<3u),rx_cur=s7_rx_from_p(p_cur);
u32 w14_cur=s7_w14_from_p(p_cur),d13_cur=s7_d13_from_p(p_cur);
{ u32 wb12=1u^((rx_cur>>12u)&1u);
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_13=0u,rcbd12=0u,cr13=0u;u32 st13=lazy_step_bit_eq13(12u,st12,(w14_cur>>12u)&1u,(d13_cur>>12u)&1u,c11_12,cr12,t2^1u,wb12,0u,&c11_13,&rcbd12,&cr13);
if(!(st13&0x80u)){
u32 w13=w12|(wb12<<12u);
for (u32 wb13=0u;wb13<2u;wb13++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_14=0u,rcbd13=0u,cr14=0u;u32 st14=lazy_step_bit_eq13(13u,st13,(w14_cur>>13u)&1u,(d13_cur>>13u)&1u,c11_13,cr13,t2,wb13,0u,&c11_14,&rcbd13,&cr14);
if(!(st14&0x80u)){
u32 w14=w13|(wb13<<13u);
for (u32 p1=0u;p1<2u;p1++){
u32 p3=p1^v12_sv,p6=p_b11_sv|(p1<<1u)|(p3<<3u);
u32 rx_p=s7_rx_from_p(p6),w14_p=s7_w14_from_p(p6),d13_p=s7_d13_from_p(p6);
{ u32 wb14=(rx_p>>14u)&1u;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_15=0u,rcb14=0u,cr15=0u;u32 st15=lazy_step_bit_eq13(14u,st14,(w14_p>>14u)&1u,(d13_p>>14u)&1u,c11_14,cr14,0u,wb14,1u,&c11_15,&rcb14,&cr15);
u32 t3=rcb14;
u32 w15=w14|(wb14<<14u);
for (u32 wb15=0u;wb15<2u;wb15++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_16=0u,rcbd15=0u,cr16=0u;u32 st16=lazy_step_bit_eq13(15u,st15,(w14_p>>15u)&1u,(d13_p>>15u)&1u,c11_15,cr15,0u,wb15,0u,&c11_16,&rcbd15,&cr16);
if(!(st16&0x80u)){
u32 w16=w15|(wb15<<15u);
for (u32 wb16=0u;wb16<2u;wb16++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_17=0u,rcb16=0u,cr17=0u;u32 st17=lazy_step_bit_eq13(16u,st16,(w14_p>>16u)&1u,(d13_p>>16u)&1u,c11_16,cr16,0u,wb16,1u,&c11_17,&rcb16,&cr17);
u32 t4=rcb16^1u;
u32 w17=w16|(wb16<<16u);
for (u32 wb17=0u;wb17<2u;wb17++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_18=0u,rcbd17=0u,cr18=0u;u32 st18=lazy_step_bit_eq13(17u,st17,(w14_p>>17u)&1u,(d13_p>>17u)&1u,c11_17,cr17,t4,wb17,0u,&c11_18,&rcbd17,&cr18);
if(!(st18&0x80u)){
u32 w18=w17|(wb17<<17u);
{ u32 wb18=1u^((rx_p>>18u)&1u);
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 t5=((w18>>5u)&1u)^((w18>>3u)&1u)^t0^((rx_p>>5u)&1u);
u32 c11_19=0u,rcbd18=0u,cr19=0u;u32 st19=lazy_step_bit_eq13(18u,st18,(w14_p>>18u)&1u,(d13_p>>18u)&1u,c11_18,cr18,t5,wb18,0u,&c11_19,&rcbd18,&cr19);
if(!(st19&0x80u)){
u32 w19=w18|(wb18<<18u);
for (u32 wb19=0u;wb19<2u;wb19++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_20=0u,rcbd19=0u,cr20=0u;u32 st20=lazy_step_bit_eq13(19u,st19,(w14_p>>19u)&1u,(d13_p>>19u)&1u,c11_19,cr19,1u,wb19,0u,&c11_20,&rcbd19,&cr20);
if(!(st20&0x80u)){
u32 w20=w19|(wb19<<19u);
{ u32 wb20=((w20>>9u)&1u)^((w20>>5u)&1u)^t0;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 t6=((w20>>5u)&1u)^((w20>>1u)&1u)^t4^((rx_p>>3u)&1u)^((rx_p>>5u)&1u);
u32 c11_21=0u,rcbd20=0u,cr21=0u;u32 st21=lazy_step_bit_eq13(20u,st20,(w14_p>>20u)&1u,(d13_p>>20u)&1u,c11_20,cr20,t6^1u,wb20,0u,&c11_21,&rcbd20,&cr21);
if(!(st21&0x80u)){
u32 w21=w20|(wb20<<20u);
{ u32 wb21=((w21>>10u)&1u)^((w21>>6u)&1u)^t0;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_22=0u,rcbd21=0u,cr22=0u;u32 st22=lazy_step_bit_eq13(21u,st21,(w14_p>>21u)&1u,(d13_p>>21u)&1u,c11_21,cr21,t6^1u,wb21,0u,&c11_22,&rcbd21,&cr22);
if(!(st22&0x80u)){
u32 w22=w21|(wb21<<21u);
{ u32 wb22=((w22>>18u)&1u)^((w22>>1u)&1u)^t4;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_23=0u,rcbd22=0u,cr23=0u;u32 st23=lazy_step_bit_eq13(22u,st22,(w14_p>>22u)&1u,(d13_p>>22u)&1u,c11_22,cr22,t6^1u,wb22,0u,&c11_23,&rcbd22,&cr23);
if(!(st23&0x80u)){
u32 w23=w22|(wb22<<22u);
{ u32 wb23=((w23>>12u)&1u)^((w23>>8u)&1u)^t1;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_24=0u,rcbd23=0u,cr24=0u;u32 st24=lazy_step_bit_eq13(23u,st23,(w14_p>>23u)&1u,(d13_p>>23u)&1u,c11_23,cr23,t6^1u,wb23,0u,&c11_24,&rcbd23,&cr24);
if(!(st24&0x80u)){
u32 w24=w23|(wb23<<23u);
{ u32 wb24=((w24>>20u)&1u)^((w24>>3u)&1u)^t5;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_25=0u,rcbd24=0u,cr25=0u;u32 st25=lazy_step_bit_eq13(24u,st24,(w14_p>>24u)&1u,(d13_p>>24u)&1u,c11_24,cr24,t6,wb24,0u,&c11_25,&rcbd24,&cr25);
if(!(st25&0x80u)){
u32 w25=w24|(wb24<<24u);
for (u32 wb25=0u;wb25<2u;wb25++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_26=0u,rcbd25=0u,cr26=0u;u32 st26=lazy_step_bit_eq13(25u,st25,(w14_p>>25u)&1u,(d13_p>>25u)&1u,c11_25,cr25,0u,wb25,0u,&c11_26,&rcbd25,&cr26);
if(!(st26&0x80u)){
u32 w26=w25|(wb25<<25u);
{ u32 wb26=((w26>>22u)&1u)^((w26>>5u)&1u)^t6;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_27=0u,rcb26=0u,cr27=0u;u32 st27=lazy_step_bit_eq13(26u,st26,(w14_p>>26u)&1u,(d13_p>>26u)&1u,c11_26,cr26,0u,wb26,1u,&c11_27,&rcb26,&cr27);
u32 t7=rcb26^1u;
u32 w27=w26|(wb26<<26u);
{ u32 wb27=((w27>>16u)&1u)^((w27>>12u)&1u)^t2;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_28=0u,rcb27=0u,cr28=0u;u32 st28=lazy_step_bit_eq13(27u,st27,(w14_p>>27u)&1u,(d13_p>>27u)&1u,c11_27,cr27,0u,wb27,1u,&c11_28,&rcb27,&cr28);
u32 t8=rcb27^t7^1u;
u32 w28=w27|(wb27<<27u);
{ u32 wb28=((w28>>11u)&1u)^(w28&1u)^t7;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_29=0u,rcbd28=0u,cr29=0u;u32 st29=lazy_step_bit_eq13(28u,st28,(w14_p>>28u)&1u,(d13_p>>28u)&1u,c11_28,cr28,(t7|t8)^1u,wb28,0u,&c11_29,&rcbd28,&cr29);
if(!(st29&0x80u)){
u32 w29=w28|(wb28<<28u);
{ u32 wb29=((w29>>12u)&1u)^((w29>>1u)&1u)^t8;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_30=0u,rcbd29=0u,cr30=0u;u32 st30=lazy_step_bit_eq13(29u,st29,(w14_p>>29u)&1u,(d13_p>>29u)&1u,c11_29,cr29,(t7|t8)^1u,wb29,0u,&c11_30,&rcbd29,&cr30);
if(!(st30&0x80u)){
u32 w30=w29|(wb29<<29u);
for (u32 wb30=0u;wb30<2u;wb30++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_31=0u,rcbd30=0u,cr31=0u;u32 st31=lazy_step_bit_eq13(30u,st30,(w14_p>>30u)&1u,(d13_p>>30u)&1u,c11_30,cr30,(t7|t8)^1u,wb30,0u,&c11_31,&rcbd30,&cr31);
if(!(st31&0x80u)){
u32 w31=w30|(wb30<<30u);
{ u32 wb31=((w31>>20u)&1u)^((w31>>16u)&1u)^t3;
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_32=0u,rcbd31=0u,cr32=0u;u32 st32=lazy_step_bit_eq13(31u,st31,(w14_p>>31u)&1u,(d13_p>>31u)&1u,c11_31,cr31,t7|t8,wb31,0u,&c11_32,&rcbd31,&cr32);
if(!(st32&0x80u)){
u32 t9=t0|(t1<<1u)|(t2<<2u)|(t3<<3u)|(t4<<4u)|(t5<<5u)|(t6<<6u)|(t7<<7u)|(t8<<8u);
if(on_f13_root(w31|(wb31<<31u),t9,p6,mode_recon,A0_tgt,B0_tgt)) return 1u;
}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}
return 0u;
}

LOCAL_NOINLINE void lazy_hoist_outer_base(void){
u32 A15=g_eq13_ctx.i_A15,AL14=g_eq13_ctx.i_AL14,EL15=g_eq13_ctx.i_EL15;u32 EL14=g_eq13_ctx.i_EL14,ER13=g_eq13_ctx.i_ER13,AL13=g_eq13_ctx.i_AL13;
const u32 A16_M=0u,E16_M=SHA256_IV_3;
u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r;
u32 AR14=(AL14&g_pre_m_a19_inv)|g_pre_core_a2_19;u32 ER15=(EL15&(~g_pre_core_m_e20))|g_pre_core_e2_20;u32 ER14=EL14&g_pre_m_e19_inv;
u32 EL13=ER13^g_pre_core_de18_xor,AR13=AL13^B31_DK;
u32 a16s=A16_M-S0(A15);u32 T16aL=a16s-MAJ(A15,AL14,AL13),T16aRp=a16s-MAJ(A15,AR14,AR13),T16aR=T16aRp^B31_DK;
u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 EL12=(T16aL-CH(EL15,EL14,EL13))-S1(EL15),ER12=(T16aR-CH(ER15,ER14,ER13))-S1(ER15);
u32 T15L=A15-(S0(AL14)+MAJ(AL14,AL13,AL12)),T15R=A15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-T15L,AR11=ER15-T15R;
u32 EL11=T15L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12),ER11=T15R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12);
u32 AL10=(EL14-AL14)+S0(AL13)+MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+S0(AR13)+MAJ(AR13,AR12,AR11);
u32 T13L=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),T13R=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));u32 AL9=EL13-T13L,AR9=ER13-T13R;
u32 T12L=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),T12R=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));u32 AL8=EL12-T12L,AR8=ER12-T12R;
u32 T11L=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),T11R=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));u32 AL7=EL11-T11L,AR7=ER11-T11R;
u32 s0_AL7=S0(AL7),s0_AR7=S0(AR7),s1_EL11=S1(EL11),s1_ER11=S1(ER11);
g_eq13_ctx.h_EL10_b=((EL14-AL10)-(SHA256_K40_14+S1(EL13))-CH(EL13,EL12,EL11));
g_eq13_ctx.h_ER10_b=((ER14-AR10)-((SHA256_K40_14+g_pre_dw14)+S1(ER13))-CH(ER13,ER12,ER11));
g_eq13_ctx.h_T10L_b=AL10-(S0(AL9)+MAJ(AL9,AL8,AL7));
g_eq13_ctx.h_T10R_b=AR10-(S0(AR9)+MAJ(AR9,AR8,AR7));
g_eq13_ctx.h_T9L_b=AL9-S0(AL8);g_eq13_ctx.h_T9R_b=AR9-S0(AR8);
g_eq13_ctx.h_EL9_b=T13L-(SHA256_K40_13-1u)-S1(EL12);
g_eq13_ctx.h_ER9_b=T13R-(SHA256_K40_13-1u)-S1(ER12);
g_eq13_ctx.h_EL12=EL12;g_eq13_ctx.h_ER12=ER12;
g_eq13_ctx.w.e1_ce=~ER11;g_eq13_ctx.w.e2_ce=~EL11;
g_eq13_ctx.w.rhs=0u-T12R+s1_ER11+T12L-s1_EL11+AR8-s0_AR7-AL8+s0_AL7;
g_eq13_ctx.AL8=AL8;g_eq13_ctx.AR8=AR8;g_eq13_ctx.AL7=AL7;g_eq13_ctx.AR7=AR7;
g_eq13_ctx.EL11=EL11;g_eq13_ctx.ER11=ER11;
g_eq13_ctx.T1_12_L=T12L;g_eq13_ctx.T1_12_R=T12R;
g_eq13_ctx.T1_11_L=T11L;g_eq13_ctx.T1_11_R=T11R;
g_eq13_ctx.T1_10_L=g_eq13_ctx.h_T10L_b;g_eq13_ctx.T1_10_R=g_eq13_ctx.h_T10R_b;
g_eq13_ctx.s0_AL7=s0_AL7;g_eq13_ctx.s0_AR7=s0_AR7;g_eq13_ctx.s1_EL11=s1_EL11;g_eq13_ctx.s1_ER11=s1_ER11;
}
LOCAL_NOINLINE u32 phase1_run_window(u64 win_hi,u64 win_lo,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
g_win_f13=0ULL;g_win_f12=0u;const u32 A16_M=0u,E16_M=SHA256_IV_3;
u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r;
/* Base pair p=0 supplies exact shared bits b=0..6 (w14=0x2a9c75ea, d13=0x7cfbbd80)! */
u32 KW14L_0=SHA256_K40_14+s7_w14_from_p(0u),KW14R_0=KW14L_0+g_pre_dw14;
u32 KW13RM1_0=(SHA256_K40_13+s7_d13_from_p(0u))-1u;
for (u32 sub=0u;sub<P1_WIN_SUBWINS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);sub++){
for (u32 blk=0u;blk<P1_WIN_BLOCKS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);blk++){
g_blk_hi20_l12=1u;g_blk_hi20_hi=0u;u32 nb1_l4=1u,nb1_hi=0u,nb2_l4=1u,nb2_hi=0u,nb3_l4=1u,nb3_hi=0u;
u32 nb4_l4=1u,nb4_hi=0u,nb6_l4=1u,nb6_hi=0u,nb12_l4=1u,nb12_hi=0u;u32 nlo2_l4=1u,nlo2_hi=0u,nlo1_l4=1u,nlo1_hi=0u;
for (u32 pair=0u;pair<P1_BLK_PAIRS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);pair++){
u32 c0=(pair<<8u)|(sub<<4u)|blk|(((u32)win_lo&0x1FFu)<<23u);u32 c1=(u32)(win_lo>>9u);
u32 c2=(u32)(win_lo>>41u)|((u32)win_hi<<23u);u32 c3=((u32)(win_hi>>9u))&0x7FFFFFFFu;
blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
for (u32 half=0u;half<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);half++){
krey32_t ks=half?krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
:krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
for (u32 idx=0u;idx<P1_KREY_OUTERS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);idx++){
u32 z0=0u,z1=0u,z2=0u,z3=0u;
for (u32 kr=0u;kr<4u;kr++){ z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
u32 z4=krey32_step20(&ks);p1_outer_t o=unpack_outer_148b(z0,z1,z2,z3,z4);
u32 A15=o.A15,AL14=o.AL14,AR14=o.AR14,EL15=o.EL15,ER15=o.ER15;
u32 EL14=o.EL14,ER14=o.ER14,ER13=o.ER13,EL13=o.EL13,AL13=o.AL13,AR13=o.AR13;
u32 a16s=A16_M-S0(A15);u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T16aL=a16s-(((A15^AL14)&xL14_13)^AL14),T16aRp=a16s-(((A15^AR14)&xR14_13)^AR14);u32 T16aR=T16aRp^B31_DK;
u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=A15-(S0(AL14)+((xL14_13&xL13_12)^AL13)),T1_15_R=A15-(S0(AR14)+((xR14_13&xR13_12)^AR13));
u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 AL10=(EL14-AL14)+S0(AL13)+((xL13_12&xL12_11)^AL12),AR10=(ER14-AR14)+S0(AR13)+((xR13_12&xR12_11)^AR12);
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_14_L=EL14-AL10,T1_14_R=ER14-AR10;
u32 EL11=0u,ER11=0u,AL7=0u,AR7=0u,EL10=0u,ER10=0u,AL6=0u,AR6=0u,xL7_6=0u,xR7_6=0u,EL9_b1=0u,ER9_b1=0u,brhs=0u,ca1=0u,ca2=0u;
u64 s_pk=0x8080808080808002ULL,s4_lo=0x8080808080808080ULL,s4_hi=0x8080808080808080ULL;
u32 t0_m=0u,cr4_m=0u;
u32 ME=0x03FFFFFFu,MA=0x007FFFFFu,MV=1u;
for (u32 stg=0u;stg<5u;stg++){
u32 EL12=((T16aL-CH(EL15,EL14,EL13))-S1(EL15))&ME,ER12=((T16aR-CH(ER15,ER14,ER13))-S1(ER15))&ME;
EL11=(T1_15_L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12))&ME;ER11=(T1_15_R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12))&ME;
u32 T1_13_L=(AL13-(S0(AL12)+((xL12_11&xL11_10)^AL11)))&MA,T1_13_R=(AR13-(S0(AR12)+((xR12_11&xR11_10)^AR11)))&MA;
u32 AL9=(EL13-T1_13_L)&MA,AR9=(ER13-T1_13_R)&MA;
u32 T1_12_L=(AL12-(S0(AL11)+((xL11_10&(AL10^AL9))^AL10)))&MA,T1_12_R=(AR12-(S0(AR11)+((xR11_10&(AR10^AR9))^AR10)))&MA;
u32 AL8=(EL12-T1_12_L)&MA,AR8=(ER12-T1_12_R)&MA;
u32 T1_11_L=(AL11-(S0(AL10)+(((AL10^AL9)&(AL9^AL8))^AL9)))&MA,T1_11_R=(AR11-(S0(AR10)+(((AR10^AR9)&(AR9^AR8))^AR9)))&MA;
AL7=(EL11-T1_11_L)&MA;AR7=(ER11-T1_11_R)&MA;
EL10=(T1_14_L-(KW14L_0+S1(EL13))-CH(EL13,EL12,EL11))&MV;ER10=(T1_14_R-(KW14R_0+S1(ER13))-CH(ER13,ER12,ER11))&MV;
EL9_b1=(T1_13_L-(SHA256_K40_13-1u)-S1(EL12)-CH(EL12,EL11,EL10))&MV;ER9_b1=(T1_13_R-KW13RM1_0-S1(ER12)-CH(ER12,ER11,ER10))&MV;
u32 T1_10_L=(AL10-(S0(AL9)+(((AL9^AL8)&(AL8^AL7))^AL8)))&MV,T1_10_R=(AR10-(S0(AR9)+(((AR9^AR8)&(AR8^AR7))^AR8)))&MV;
AL6=(EL10-T1_10_L)&MV;AR6=(ER10-T1_10_R)&MV;xL7_6=(AL7^AL6)&MV;xR7_6=(AR7^AR6)&MV;
u32 T1_9_L=(AL9-(S0(AL8)+(((AL8^AL7)&xL7_6)^AL7)))&MV,T1_9_R=(AR9-(S0(AR8)+(((AR8^AR7)&xR7_6)^AR7)))&MV;
brhs=(0u-T1_12_R+S1(ER11)+T1_12_L-S1(EL11)+AR8-S0(AR7)-AL8+S0(AL7))&MV;
ca1=(ER9_b1-T1_9_R)&MV;ca2=(EL9_b1-T1_9_L)&MV;
ME=(stg==3u)?0x7FFFFFFFu:((ME<<1u)|1u);MA=(stg==3u)?0x0FFFFFFFu:((MA<<1u)|1u);MV=(stg==3u)?0x0000003Fu:((MV<<1u)|1u);
if(stg<=2u){
u32 n_in=(stg==0u)?1u:((stg==1u)?2u:4u);u32 rc_b=(stg==2u)?1u:0u;
u32 ba1m=((AR7&AR6)>>stg)&1u,ba1x=(xR7_6>>stg)&1u,ba2m=((AL7&AL6)>>stg)&1u,ba2x=(xL7_6>>stg)&1u;
u32 be1b=((ER11&ER10)>>stg)&1u,be1e=((~ER11)>>stg)&1u,be2b=((EL11&EL10)>>stg)&1u,be2e=((~EL11)>>stg)&1u;
u32 bca1=(ca1>>stg)&1u,bca2=(ca2>>stg)&1u,bce1=(ER9_b1>>stg)&1u,bce2=(EL9_b1>>stg)&1u,brb=((brhs>>stg)&1u)^rc_b;
u64 n_pk=0x8080808080808080ULL;u32 any=0u;
for (u32 j=0u;j<n_in;j++){
u32 ps=(u32)(s_pk>>(j<<3u))&0xFFu;if(ps&0x80u) continue;
if(stg>0u){ if(!mode_recon&&(nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr; if(!mode_recon) LFSR4_TICK(nlo2_l4,nlo2_hi); }
for (u32 ub=0u;ub<2u;ub++){
u32 rv=eq13_step_u(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brb,ub);
u32 sh=((j<<1u)|ub)<<3u;n_pk=(n_pk&~(0xFFULL<<sh))|((u64)(rv&0xFFu)<<sh);if(!(rv&0x80u)) any=1u;
}
}
s_pk=n_pk;
if(!any) goto p1_next_tr;
if(!mode_recon){
if(stg==0u){ if((nb1_hi&P1_CAP_B1_HI)==P1_CAP_B1_HI) goto p1_next_tr;LFSR4_TICK(nb1_l4,nb1_hi); }
else if(stg==1u){ if((nb2_hi&P1_CAP_B2_HI)==P1_CAP_B2_HI) goto p1_next_tr;LFSR4_TICK(nb2_l4,nb2_hi); }
else { if((nb3_hi&P1_CAP_B3_HI)==P1_CAP_B3_HI) goto p1_next_tr;LFSR4_TICK(nb3_l4,nb3_hi); }
}
} else if(stg==3u){
u32 ba1m=((AR7&AR6)>>3u)&1u,ba1x=(xR7_6>>3u)&1u,ba2m=((AL7&AL6)>>3u)&1u,ba2x=(xL7_6>>3u)&1u;
u32 be1b=((ER11&ER10)>>3u)&1u,be1e=((~ER11)>>3u)&1u,be2b=((EL11&EL10)>>3u)&1u,be2e=((~EL11)>>3u)&1u;
u32 bca1=(ca1>>3u)&1u,bca2=(ca2>>3u)&1u,bce1=(ER9_b1>>3u)&1u,bce2=(EL9_b1>>3u)&1u,brh=(brhs>>3u)&1u;
for (u32 j=0u;j<8u;j++){
u32 ps=(u32)(s_pk>>(j<<3u))&0xFFu;if(ps&0x80u) continue;
if(!mode_recon&&(nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
if(!mode_recon) LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 wb=0u;wb<2u;wb++){
u32 rcb=0u,ncr=0u;
u32 rv=eq13_step_force_rcb(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brh,(brhs>>2u)&1u,wb^1u,&rcb,&ncr);
u32 dst=(j<<1u)|wb;
if(dst<8u){ u32 sh=dst<<3u;s4_lo=(s4_lo&~(0xFFULL<<sh))|((u64)(rv&0xFFu)<<sh); }
else { u32 sh=(dst-8u)<<3u;s4_hi=(s4_hi&~(0xFFULL<<sh))|((u64)(rv&0xFFu)<<sh); }
if(rcb) t0_m|=1u<<dst;
if(ncr) cr4_m|=1u<<dst;
}
}
if(!mode_recon){ if((nb4_hi&P1_CAP_B4_HI)==P1_CAP_B4_HI) goto p1_next_tr;LFSR4_TICK(nb4_l4,nb4_hi); }
}
}
/* b=4..6 shared across all 64 pairs; streaming 1-bit lazy_step_bit_eq13 carries exact 11-bit borrow word c11! */
u32 have_t6=0u,have_t12=0u,c11_6_init=0u;
for (u32 k4=0u;k4<16u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);k4++){
u32 st4=(k4<8u)?((u32)(s4_lo>>(k4<<3u))&0xFFu):((u32)(s4_hi>>((k4-8u)<<3u))&0xFFu);if(st4&0x80u) continue;
u32 j3=k4>>1u,wb3=k4&1u,t0=(t0_m>>k4)&1u,cr4=(cr4_m>>k4)&1u;
u32 w04=(((j3>>2u)&1u)^1u)|((((j3>>1u)&1u)^1u)<<1u)|(((j3&1u)^1u)<<2u)|(wb3<<3u);
for (u32 wb4=0u;wb4<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb4++){
u32 sr4=((brhs>>4u)&1u)+(t0^1u)+cr4;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st5=eq13_step_u(st4,((AR7&AR6)>>4u)&1u,(xR7_6>>4u)&1u,((AL7&AL6)>>4u)&1u,(xL7_6>>4u)&1u,
((ER11&ER10)>>4u)&1u,((~ER11)>>4u)&1u,((EL11&EL10)>>4u)&1u,((~EL11)>>4u)&1u,
(ca1>>4u)&1u,(ca2>>4u)&1u,(ER9_b1>>4u)&1u,(EL9_b1>>4u)&1u,sr4&1u,wb4^1u);
if(st5&0x80u) continue;
u32 cr5=sr4>>1u;
for (u32 wb5=0u;wb5<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb5++){
u32 sr5=((brhs>>5u)&1u)+t0+cr5;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st6=eq13_step_u(st5,((AR7&AR6)>>5u)&1u,(xR7_6>>5u)&1u,((AL7&AL6)>>5u)&1u,(xL7_6>>5u)&1u,
((ER11&ER10)>>5u)&1u,((~ER11)>>5u)&1u,((EL11&EL10)>>5u)&1u,((~EL11)>>5u)&1u,
(ca1>>5u)&1u,(ca2>>5u)&1u,(ER9_b1>>5u)&1u,(EL9_b1>>5u)&1u,sr5&1u,wb5^1u);
if(st6&0x80u) continue;
u32 cr6=sr5>>1u,w06=w04|(wb4<<4u)|(wb5<<5u);
if(!have_t6){
if(!mode_recon){ if((nb6_hi&P1_CAP_B6_HI)==P1_CAP_B6_HI) goto p1_next_tr;LFSR4_TICK(nb6_l4,nb6_hi); }
g_eq13_ctx.i_A15=A15;g_eq13_ctx.i_AL14=AL14;g_eq13_ctx.i_EL15=EL15;g_eq13_ctx.i_EL14=EL14;g_eq13_ctx.i_ER13=ER13;g_eq13_ctx.i_AL13=AL13;
g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=(u32)win_hi;g_eq13_ctx.d_mode=mode_recon;g_eq13_ctx.d_A0=A0_tgt;g_eq13_ctx.d_B0=B0_tgt;
lazy_hoist_outer_base();c11_6_init=lazy_c11_init_lo6();have_t6=1u;
}
for (u32 wb6=0u;wb6<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb6++){
u32 c11_7=0u,rcb6=0u,cr7=0u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st7=lazy_step_bit_eq13(6u,st6,1u,0u,c11_6_init,cr6,0u,wb6,1u,&c11_7,&rcb6,&cr7);
u32 t1=rcb6^1u,w07=w06|(wb6<<6u);
for (u32 v7=0u;v7<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);v7++){
u32 c11_8=0u,rcbd7=0u,cr8=0u,wb7=v7^1u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st8=lazy_step_bit_eq13(7u,st7,1u,1u,c11_7,cr7,t1,wb7,0u,&c11_8,&rcbd7,&cr8);
if(st8&0x80u) continue;
u32 w08=w07|(wb7<<7u);
for (u32 wb8=0u;wb8<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb8++){
u32 c11_9=0u,rcbd8=0u,cr9=0u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st9=lazy_step_bit_eq13(8u,st8,1u,v7^1u,c11_8,cr8,1u,wb8,0u,&c11_9,&rcbd8,&cr9);
if(st9&0x80u) continue;
u32 w09=w08|(wb8<<8u);
for (u32 p4=0u;p4<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);p4++){
for (u32 p0=0u;p0<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);p0++){
u32 c11_10=0u,rcbd9=0u,cr10=0u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st10=lazy_step_bit_eq13(9u,st9,p4,v7,c11_9,cr9,1u,p0,0u,&c11_10,&rcbd9,&cr10);
if(st10&0x80u) continue;
u32 c11_11=0u,rcb10=0u,cr11=0u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st11=lazy_step_bit_eq13(10u,st10,1u,p0^1u,c11_10,cr10,0u,p0,1u,&c11_11,&rcb10,&cr11);
u32 t2=rcb10^1u;
for (u32 p2=0u;p2<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);p2++){
u32 c11_12=0u,rcbd11=0u,cr12=0u,p5=p2^v7,p_b11=p0|(p2<<2u)|(p4<<4u)|(p5<<5u);
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st12=lazy_step_bit_eq13(11u,st11,p2,p0^1u,c11_11,cr11,t2^1u,p0,0u,&c11_12,&rcbd11,&cr12);
if(st12&0x80u) continue;
if(!have_t12){
if(!mode_recon){ if((nb12_hi&P1_CAP_B12_HI)==P1_CAP_B12_HI) goto p1_next_tr;LFSR4_TICK(nb12_l4,nb12_hi); }
have_t12=1u;
}
u32 wlo12=w09|(p0<<9u)|(p0<<10u)|(p0<<11u),t12=t0|(t1<<1u)|(t2<<2u);
for (u32 v12=0u;v12<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);v12++){
g_eq13_ctx.d_p12=p_b11;g_eq13_ctx.d_v13=v12;g_eq13_ctx.d_st12=st12;g_eq13_ctx.d_cr12=cr12;g_eq13_ctx.d_wlo12=wlo12;g_eq13_ctx.d_t12=t12;g_eq13_ctx.d_c11=c11_12;
if(eq13_s7_hi20_dfs()) return 1u;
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
p1_next_tr: ;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0,state8_t cv1,u32 core_idx){
if(core_idx>=R40_MAX_CORES) return 0u;
core128_t pk=rd_core_pay(core_idx);
u64 win_lo=(u64)pk.p0|((u64)pk.p1<<32u);u64 win_hi=(u64)(pk.p3>>25u);
g_recon_b0=b0;g_recon_cv1=cv1;g_recon_tmp.ok=0u;
return phase1_run_window(win_hi,win_lo,1u,cv1.w[0],cv1.w[1]);
}
typedef struct { u32 fc0,ci0,hi0,fc1,ci1,hi1;} a32_core2_t;
typedef struct { u32 fd0,bi0,fd1,bi1,fd2,bi2;} a32_draw3_t;
LOCAL_NOINLINE u32 a32_check_draw_vs_2cores(blk16_t b0,u32 w15_val,u32 ch,a32_core2_t c2){
if(g_macro_a32_pair>=R40_CAP_A32_PAIR) return 0u;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
b0.w[15]=w15_val;state8_t cv1=compress40_reg(iv,b0);
u32 d_a39=cv1.w[0]-SHA256_IV_0;
for (u32 slot=0u;slot<2u;slot++){
u32 fc=slot?c2.fc1:c2.fc0,ci=slot?c2.ci1:c2.ci0;
if(fc){
if(g_macro_a32_pair>=R40_CAP_A32_PAIR) return 0u;
g_macro_a32_pair++;u32 gidx=(ch<<12u)|ci;
if(rd_c_pay2(gidx)==d_a39&&g_macro_g1<R40_CAP_G1_MACRO){
g_macro_g1++;
if(reconstruct_and_confirm_core(b0,cv1,gidx)) return 1u;
}
}
}
return 0u;
}
LOCAL_NOINLINE a32_draw3_t a32_find_draws(u32 k25){
u32 tgt=k25<<1u;a32_draw3_t d3={0u,0u,0u,0u,0u,0u};
for (u32 i=0u;i<R40_WIN_CHUNK_D;i++){
if(g_draw_k[i]==tgt){
u32 bi=(u32)g_draw_bi[i];
if(!d3.fd0){ d3.fd0=1u;d3.bi0=bi; }
else if(!d3.fd1){ d3.fd1=1u;d3.bi1=bi; }
else if(!d3.fd2){ d3.fd2=1u;d3.bi2=bi; }
}
}
return d3;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch0(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[0u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch1(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[512u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch2(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[1024u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch3(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[1536u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch4(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[2048u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch5(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[2560u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch6(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[3072u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch7(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[3584u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch8(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[4096u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch9(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[4608u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch10(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[5120u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch11(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[5632u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch12(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[6144u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch13(u32 k25){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[6656u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k25)|(u32)((bk.v[1]&P1_A38_MASK)==k25)|(u32)((bk.v[2]&P1_A38_MASK)==k25)|(u32)((bk.v[3]&P1_A38_MASK)==k25)|(u32)((bk.v[4]&P1_A38_MASK)==k25)|(u32)((bk.v[5]&P1_A38_MASK)==k25)|(u32)((bk.v[6]&P1_A38_MASK)==k25)|(u32)((bk.v[7]&P1_A38_MASK)==k25);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k25){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>25u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>25u;} }
}
}
}
return c2;
}

LOCAL_NOINLINE u32 a32_verify_pair(blk16_t b0,u32 ch,a32_draw3_t d3,a32_core2_t c2){
if(!d3.fd0||!c2.fc0) return 0u;
for (u32 s=0u;s<3u;s++){
u32 fd=(s==0u)?d3.fd0:((s==1u)?d3.fd1:d3.fd2);u32 bi=(s==0u)?d3.bi0:((s==1u)?d3.bi1:d3.bi2);
/* Full 16-bit bi bijective w15 map for 1 batch x 65,536 draws: ((bi&0xFFC0)<<10)|((bi&0x3F)<<26) */
if(fd&&a32_check_draw_vs_2cores(b0,((bi&0xFFC0u)<<10u)|((bi&0x3Fu)<<26u),ch,c2)) return 1u;
}
return 0u;
}
#define CE_DRAW_ASC(a, b) do { \
u32 _ka=g_buf[(a)],_kb=g_buf[(b)];u16 _ba=g_draw_bi[(a)],_bb=g_draw_bi[(b)];\
u32 _sw=(u32)(_kb<_ka);\
g_buf[(a)]=_sw?_kb:_ka;g_buf[(b)]=_sw?_ka:_kb;\
g_draw_bi[(a)]=_sw?_bb:_ba;g_draw_bi[(b)]=_sw?_ba:_bb;\
} while(0)
#define CE_MRG_ASC(a, b) do { \
u32 _ka=g_buf[(a)],_kb=g_buf[(b)];\
u32 _lo=(_ka<_kb)?_ka:_kb,_hi=(_ka<_kb)?_kb:_ka;\
g_buf[(a)]=_lo;g_buf[(b)]=_hi;\
} while(0)
LOCAL_NOINLINE void oddeven_sort_1024_draws_asc(void){
for (u32 p=1u;p<R40_DRAW_SLOTS;p<<=1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_DRAW_SLOTS;g+=blk){
u32 t=0u;
for (;t+8u<=p;t+=8u){
CE_DRAW_ASC(g+t,g+t+p);CE_DRAW_ASC(g+t+1u,g+t+p+1u);CE_DRAW_ASC(g+t+2u,g+t+p+2u);CE_DRAW_ASC(g+t+3u,g+t+p+3u);
CE_DRAW_ASC(g+t+4u,g+t+p+4u);CE_DRAW_ASC(g+t+5u,g+t+p+5u);CE_DRAW_ASC(g+t+6u,g+t+p+6u);CE_DRAW_ASC(g+t+7u,g+t+p+7u);
}
for (;t<p;t++){ CE_DRAW_ASC(g+t,g+t+p); }
}
for (u32 k=p>>1u;k>0u;k>>=1u){
u32 lim=blk-k,step=k<<1u;
for (u32 g=0u;g<R40_DRAW_SLOTS;g+=blk){
for (u32 s=k;s<lim;s+=step){
u32 t=0u;
for (;t+8u<=k;t+=8u){
CE_DRAW_ASC(g+s+t,g+s+t+k);CE_DRAW_ASC(g+s+t+1u,g+s+t+k+1u);CE_DRAW_ASC(g+s+t+2u,g+s+t+k+2u);CE_DRAW_ASC(g+s+t+3u,g+s+t+k+3u);
CE_DRAW_ASC(g+s+t+4u,g+s+t+k+4u);CE_DRAW_ASC(g+s+t+5u,g+s+t+k+5u);CE_DRAW_ASC(g+s+t+6u,g+s+t+k+6u);CE_DRAW_ASC(g+s+t+7u,g+s+t+k+7u);
}
for (;t<k;t++){ CE_DRAW_ASC(g+s+t,g+s+t+k); }
}
}
}
}
}
LOCAL_NOINLINE void oddeven_merge_4096_896_asc(void){
for (u32 t=0u;t<R40_WIN_CHUNK_D;t+=8u){
CE_MRG_ASC(t,t+4096u);CE_MRG_ASC(t+1u,t+4097u);CE_MRG_ASC(t+2u,t+4098u);CE_MRG_ASC(t+3u,t+4099u);
CE_MRG_ASC(t+4u,t+4100u);CE_MRG_ASC(t+5u,t+4101u);CE_MRG_ASC(t+6u,t+4102u);CE_MRG_ASC(t+7u,t+4103u);
}
for (u32 k=2048u;k>0u;k>>=1u){
u32 lim=R40_MRG_ACTIVE-k,step=k<<1u;
for (u32 s=k;s<lim;s+=step){
u32 max_t=((s+k)<=lim)?k:(lim-s),t=0u;
for (;t+8u<=max_t;t+=8u){
CE_MRG_ASC(s+t,s+t+k);CE_MRG_ASC(s+t+1u,s+t+k+1u);CE_MRG_ASC(s+t+2u,s+t+k+2u);CE_MRG_ASC(s+t+3u,s+t+k+3u);
CE_MRG_ASC(s+t+4u,s+t+k+4u);CE_MRG_ASC(s+t+5u,s+t+k+5u);CE_MRG_ASC(s+t+6u,s+t+k+6u);CE_MRG_ASC(s+t+7u,s+t+k+7u);
}
for (;t<max_t;t++){ CE_MRG_ASC(s+t,s+t+k); }
}
}
}
#undef CE_MRG_ASC
#undef CE_DRAW_ASC
LOCAL_NOINLINE void save_draw_896(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_draw_k[i]=g_buf[i];g_draw_k[i+1u]=g_buf[i+1u];g_draw_k[i+2u]=g_buf[i+2u];g_draw_k[i+3u]=g_buf[i+3u];
g_draw_k[i+4u]=g_buf[i+4u];g_draw_k[i+5u]=g_buf[i+5u];g_draw_k[i+6u]=g_buf[i+6u];g_draw_k[i+7u]=g_buf[i+7u];
}
}
LOCAL_NOINLINE void copy_draw_896(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_buf[4096u+i]=g_draw_k[i];g_buf[4097u+i]=g_draw_k[i+1u];g_buf[4098u+i]=g_draw_k[i+2u];g_buf[4099u+i]=g_draw_k[i+3u];
g_buf[4100u+i]=g_draw_k[i+4u];g_buf[4101u+i]=g_draw_k[i+5u];g_buf[4102u+i]=g_draw_k[i+6u];g_buf[4103u+i]=g_draw_k[i+7u];
}
}
LOCAL_NOINLINE void copy_sub_128(u32 sb){
u32 base=sb<<7u;
for (u32 j=0u;j<R40_SUB_CAP;j+=8u){
g_buf[base+j]=g_sub_k[j];g_draw_bi[base+j]=g_sub_bi[j];
g_buf[base+j+1u]=g_sub_k[j+1u];g_draw_bi[base+j+1u]=g_sub_bi[j+1u];
g_buf[base+j+2u]=g_sub_k[j+2u];g_draw_bi[base+j+2u]=g_sub_bi[j+2u];
g_buf[base+j+3u]=g_sub_k[j+3u];g_draw_bi[base+j+3u]=g_sub_bi[j+3u];
g_buf[base+j+4u]=g_sub_k[j+4u];g_draw_bi[base+j+4u]=g_sub_bi[j+4u];
g_buf[base+j+5u]=g_sub_k[j+5u];g_draw_bi[base+j+5u]=g_sub_bi[j+5u];
g_buf[base+j+6u]=g_sub_k[j+6u];g_draw_bi[base+j+6u]=g_sub_bi[j+6u];
g_buf[base+j+7u]=g_sub_k[j+7u];g_draw_bi[base+j+7u]=g_sub_bi[j+7u];
}
}
typedef struct { u32 q,k25;} a32_hit_t;
ALWAYS_INLINE u32 ctz64_c(u64 x){
u32 n=0u;
if((x&0xFFFFFFFFULL)==0ULL){ n+=32u;x>>=32u;}
if((x&0xFFFFULL)==0ULL){ n+=16u;x>>=16u;}
if((x&0xFFULL)==0ULL){ n+=8u;x>>=8u;}
if((x&0xFULL)==0ULL){ n+=4u;x>>=4u;}
if((x&0x3ULL)==0ULL){ n+=2u;x>>=2u;}
return n+(u32)((x&1ULL)^1ULL);
}
#define ADJ_OR(idx) ((u64)((g_buf[(idx)]^g_buf[(idx)+1u])==1u))
LOCAL_NOINLINE u64 adj_m8(u32 p){
return ADJ_OR(p+0u)|(ADJ_OR(p+1u)<<1u)|(ADJ_OR(p+2u)<<2u)|(ADJ_OR(p+3u)<<3u)|(ADJ_OR(p+4u)<<4u)|(ADJ_OR(p+5u)<<5u)|(ADJ_OR(p+6u)<<6u)|(ADJ_OR(p+7u)<<7u);
}
LOCAL_NOINLINE a32_hit_t find_next_a32_hit(u32 start_q){
a32_hit_t r={R40_MRG_ACTIVE,0u};u32 p=start_q&~63u;
for (;p<4928u;p+=64u){
u64 hm=adj_m8(p)|(adj_m8(p+8u)<<8u)|(adj_m8(p+16u)<<16u)|(adj_m8(p+24u)<<24u)|(adj_m8(p+32u)<<32u)|(adj_m8(p+40u)<<40u)|(adj_m8(p+48u)<<48u)|(adj_m8(p+56u)<<56u);
if(start_q>p) hm&=(~0ULL<<(start_q-p));
if(hm){ r.q=p+ctz64_c(hm);r.k25=g_buf[r.q]>>1u;return r;}
}
if(start_q<4991u){
u64 hm=adj_m8(4928u)|(adj_m8(4936u)<<8u)|(adj_m8(4944u)<<16u)|(adj_m8(4952u)<<24u)|(adj_m8(4960u)<<32u)|(adj_m8(4968u)<<40u)|(adj_m8(4976u)<<48u)|(ADJ_OR(4984u)<<56u)|(ADJ_OR(4985u)<<57u)|(ADJ_OR(4986u)<<58u)|(ADJ_OR(4987u)<<59u)|(ADJ_OR(4988u)<<60u)|(ADJ_OR(4989u)<<61u)|(ADJ_OR(4990u)<<62u);
if(start_q>4928u) hm&=(~0ULL<<(start_q-4928u));
if(hm){ r.q=4928u+ctz64_c(hm);r.k25=g_buf[r.q]>>1u;return r;}
}
return r;
}
#undef ADJ_OR
#define COPY_CORE8(OFF, W_IDX) do { \
blk8_u32_t _ka0=g_pay3[(OFF)|(W_IDX)];u32 _o=(W_IDX)<<3u;\
g_buf[_o+0u]=((_ka0.v[0]&P1_A38_MASK)<<1u)|1u;g_buf[_o+1u]=((_ka0.v[1]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+2u]=((_ka0.v[2]&P1_A38_MASK)<<1u)|1u;g_buf[_o+3u]=((_ka0.v[3]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+4u]=((_ka0.v[4]&P1_A38_MASK)<<1u)|1u;g_buf[_o+5u]=((_ka0.v[5]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+6u]=((_ka0.v[6]&P1_A38_MASK)<<1u)|1u;g_buf[_o+7u]=((_ka0.v[7]&P1_A38_MASK)<<1u)|1u;\
} while(0)
LOCAL_NOINLINE u32 run_chunk_ch0(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(0u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch0(k25);if(a32_verify_pair(b0,0u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch1(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(512u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch1(k25);if(a32_verify_pair(b0,1u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch2(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1024u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch2(k25);if(a32_verify_pair(b0,2u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch3(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1536u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch3(k25);if(a32_verify_pair(b0,3u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch4(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2048u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch4(k25);if(a32_verify_pair(b0,4u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch5(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2560u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch5(k25);if(a32_verify_pair(b0,5u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch6(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3072u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch6(k25);if(a32_verify_pair(b0,6u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch7(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3584u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch7(k25);if(a32_verify_pair(b0,7u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch8(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(4096u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch8(k25);if(a32_verify_pair(b0,8u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch9(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(4608u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch9(k25);if(a32_verify_pair(b0,9u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch10(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(5120u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch10(k25);if(a32_verify_pair(b0,10u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch11(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(5632u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch11(k25);if(a32_verify_pair(b0,11u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch12(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(6144u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch12(k25);if(a32_verify_pair(b0,12u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch13(blk16_t b0){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(6656u,w); }
copy_draw_896();oddeven_merge_4096_896_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch13(k25);if(a32_verify_pair(b0,13u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
#undef COPY_CORE8
LOCAL_NOINLINE void ce_core_asc(u32 ia,u32 ib){
if(ib>=R40_MAX_CORES) return;
u32 ka=rd_c_pay3(ia),kb=rd_c_pay3(ib);
if((ka&P1_A38_MASK)>(kb&P1_A38_MASK)){
core128_t pa=rd_core_pay(ia),pb=rd_core_pay(ib);wr_core_slot(ia,pb);wr_core_slot(ib,pa);
}
}
LOCAL_NOINLINE void phase1_sort_cores_global_asc(void){
if(g_ncores==0u) return;
core128_t p_0=rd_core_pay(0u);
for (u32 m=g_ncores;m<R40_MAX_CORES;m++){ wr_core_slot(m,p_0); }
for (u32 p=1u;p<R40_SORT_PAD;p<<=1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){ for (u32 t=0u;t<p;t++){ ce_core_asc(g+t,g+t+p); } }
for (u32 k=p>>1u;k>0u;k>>=1u){
u32 lim=blk-k,step=k<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){ for (u32 s=k;s<lim;s+=step){ for (u32 t=0u;t<k;t++){ ce_core_asc(g+s+t,g+s+t+k); } } }
}
}
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if((lo&0xFFFFFFFFFFFULL)==0ULL){
g_sup_eq12_lo=0ULL;g_sup_eq12_hi=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
(void)phase1_run_window(hi,lo,0u,0u,0u);lo++;
if(lo==0ULL) hi++;
}
phase1_sort_cores_global_asc();
return (g_ncores>0u)?1u:0u;
}
typedef struct {
blk16_t b0;u32 a15,b15,c15,e15,f15,g15;u32 a16_base,e16_base,c26,c27,c28,c29,w14;u32 c_r16,c_r17,c_r18;
} sw_hoist_t;
LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw){
u32 a15=sw.a15,b15=sw.b15,c15=sw.c15,e15=sw.e15,f15=sw.f15,g15=sw.g15;
u32 c26=sw.c26,c27=sw.c27,c28=sw.c28,c29=sw.c29,w14=sw.w14;
u32 c_r16=sw.c_r16,c_r17=sw.c_r17,c_r18=sw.c_r18;
u32 a16_b=sw.a16_base,e16_b=sw.e16_base;
#define R40_RND_MAJ(w, k) do { \
u32 _t1=(h+(k))+(w)+S1(e)+CH(e,f,g);u32 _xn=a^b;u32 _t2=S0(a)+((_xn&xab)^b);xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
} while(0)
u32 batch_cnt=0u;
for (u32 sb=0u;sb<R40_SUB_BATCHES;sb++){
for (u32 j=0u;j<R40_SUB_CAP;j++){ g_sub_k[j]=0xFFFFFFFFu;g_sub_bi[j]=0u; }
u32 sub_cnt=0u,r38_cnt=0u,bi_base=sb<<7u;
for (u32 bl=0u;bl<128u;bl++){
u32 bi_lo=bi_base|bl;u32 bi16_0=bi_lo<<16u,w15_0=bi16_0;
u32 a16_0=a16_b+bi16_0,e16_0=e16_b+bi16_0,c29_0=c29+w15_0;u32 e16_0_k19=e16_0+SHA256_K40_19;
for (u32 qg=0u;qg<8u;qg++){
#define A3A_ONE_LANE(QL_V) do { \
u32 q=(qg<<3u)|(QL_V);u32 q26=q<<26u,_bi=(bi_lo<<6u)|q;u32 _w15=w15_0|q26,_c29w=c29_0+q26;\
u32 a=a16_0+q26,b=a15,c=b15,d=c15;u32 e=e16_0+q26,f=e15,g=f15,h=g15;\
u32 w17=s1(_w15),w19=s1(w17),w21=s1(w19),w23=s1(w21),w24=w17<<1u,w25=s1(w23);\
u32 s1w24=s1(w24),s1w25=s1(w25);u32 s0w15=s0(_w15),s0w17=s0(w17),s0w19=s0(w19),s0w21=s0(w21),s0w23=s0(w23);\
u32 xab=a^b;\
{ u32 t1=c_r16+S1(e)+CH(e,f,g),t2=S0(a)+((xab&(b^c))^b);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=c_r17+w17+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=c_r18+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=(e16_0_k19+q26)+w19+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=(h+SHA256_K40_20)+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
R40_RND_MAJ(w21,SHA256_K40_21);R40_RND_MAJ(_w15,SHA256_K40_22);R40_RND_MAJ(w23,SHA256_K40_23);R40_RND_MAJ(w24,SHA256_K40_24);R40_RND_MAJ(w25,SHA256_K40_25);\
u32 w26=s1w24+w19+c26;R40_RND_MAJ(w26,SHA256_K40_26);u32 w27=s1w25+c27;R40_RND_MAJ(w27,SHA256_K40_27);\
u32 w28=s1(w26)+w21+c28;R40_RND_MAJ(w28,SHA256_K40_28);u32 w29=s1(w27)+_c29w;R40_RND_MAJ(w29,SHA256_K40_29);\
u32 w30=s1(w28)+w23+s0w15+w14;R40_RND_MAJ(w30,SHA256_K40_30);u32 w31=s1(w29)+w24+_w15;R40_RND_MAJ(w31,SHA256_K40_31);\
u32 w32=s1(w30)+w25+s0w17;R40_RND_MAJ(w32,SHA256_K40_32);u32 w33=s1(w31)+w26+w17;R40_RND_MAJ(w33,SHA256_K40_33);\
u32 w34=s1(w32)+w27+s0w19;R40_RND_MAJ(w34,SHA256_K40_34);u32 w35=s1(w33)+w28+w19;R40_RND_MAJ(w35,SHA256_K40_35);\
u32 w36=s1(w34)+w29+s0w21;R40_RND_MAJ(w36,SHA256_K40_36);u32 w37=s1(w35)+w30+w21+s0w15;R40_RND_MAJ(w37,SHA256_K40_37);\
u32 w38=s1(w36)+w31+s0w23+_w15;u32 _s1e=S1(e),_che=CH(e,f,g),_s0a=S0(a),_xn38=a^b,_mja=(_xn38&xab)^b;\
u32 _hi8=(((h>>24u)+(SHA256_K40_38>>24u)+(w38>>24u)+(_s1e>>24u)+(_che>>24u)+(_s0a>>24u)+(_mja>>24u))+6u)&0xFFu;\
if(_hi8<8u&&r38_cnt<R40_CAP_R38_SUB){\
r38_cnt++;u32 a38_full=(h+SHA256_K40_38)+w38+_s1e+_che+_s0a+_mja;\
if((a38_full>>25u)==0u&&sub_cnt<R40_SUB_CAP&&batch_cnt<R40_WIN_CHUNK_D){ g_sub_k[sub_cnt]=a38_full<<1u;g_sub_bi[sub_cnt]=(u16)_bi;sub_cnt++;batch_cnt++; }\
}\
} while(0)
for (u32 ql=0u;ql<8u;ql+=2u){ A3A_ONE_LANE(ql);A3A_ONE_LANE(ql|1u); }
#undef A3A_ONE_LANE
}
}
copy_sub_128(sb);
}
#undef R40_RND_MAJ
oddeven_sort_1024_draws_asc();
save_draw_896();
if(run_chunk_ch0(sw.b0)) return 1u;
if(run_chunk_ch1(sw.b0)) return 1u;
if(run_chunk_ch2(sw.b0)) return 1u;
if(run_chunk_ch3(sw.b0)) return 1u;
if(run_chunk_ch4(sw.b0)) return 1u;
if(run_chunk_ch5(sw.b0)) return 1u;
if(run_chunk_ch6(sw.b0)) return 1u;
if(run_chunk_ch7(sw.b0)) return 1u;
if(run_chunk_ch8(sw.b0)) return 1u;
if(run_chunk_ch9(sw.b0)) return 1u;
if(run_chunk_ch10(sw.b0)) return 1u;
if(run_chunk_ch11(sw.b0)) return 1u;
if(run_chunk_ch12(sw.b0)) return 1u;
if(run_chunk_ch13(sw.b0)) return 1u;
return 0u;
}
LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi,u64 mi_lo,u64 sw_idx){
u32 p2_c0=(u32)sw_idx;u32 p2_c1=((u32)(sw_idx>>32u)&0x1FFFu)|((u32)(mi_lo&0x0007FFFFULL)<<13u);
u32 p2_c2=(u32)(mi_lo>>19u);u32 p2_c3=0x80000000u|((u32)(mi_lo>>51u))|((u32)(mi_hi&0x0003FFFFULL)<<13u);
blk16_t b0;b0.w[7]=0u;b0.w[8]=0u;b0.w[9]=0u;b0.w[10]=0u;
b0.w[11]=p2_c0^g_coin0;b0.w[12]=p2_c1^g_coin1;b0.w[13]=p2_c2^g_coin2;b0.w[14]=p2_c3^g_coin3;b0.w[15]=0u;
b0.w[6]=0u;b0.w[5]=0u-b0.w[14];b0.w[4]=0u-b0.w[13]-s0(b0.w[5]);b0.w[3]=0u-b0.w[12]-s0(b0.w[4]);
b0.w[2]=0u-b0.w[11]-s0(b0.w[3]);b0.w[1]=0u-s0(b0.w[2]);b0.w[0]=0u-s1(b0.w[14])-s0(b0.w[1]);
state8_t st15={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
for (u32 r=0u;r<15u;r++){
st15=sha256_round_val(st15,qb0,sha256_k40_at(r));
qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14;
}
sw_hoist_t swh;swh.b0=b0;swh.a15=st15.w[0];swh.b15=st15.w[1];swh.c15=st15.w[2];swh.e15=st15.w[4];swh.f15=st15.w[5];swh.g15=st15.w[6];
u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15;
u32 t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
swh.a16_base=t1_15_base+t2_15;swh.e16_base=st15.w[3]+t1_15_base;
swh.c26=s0(b0.w[11]);swh.c27=s0(b0.w[12])+b0.w[11];swh.c28=s0(b0.w[13])+b0.w[12];swh.c29=s0(b0.w[14])+b0.w[13];swh.w14=b0.w[14];
swh.c_r16=st15.w[6]+SHA256_K40_16;swh.c_r17=st15.w[5]+SHA256_K40_17;swh.c_r18=st15.w[4]+SHA256_K40_18;
return run_sw_batch_p2(swh);
}
LOCAL_NOINLINE u32 phase2_online_p2(void){
const u64 lim_hi=R40_G_MACRO_HI,lim_lo=R40_G_MACRO_LO;u64 mi_hi=0ULL,mi_lo=0ULL;
while(mi_hi<lim_hi||(mi_hi==lim_hi&&mi_lo<lim_lo)){
if((mi_lo&0xFFFFFFFFFFULL)==0ULL){
g_p2s_e12_lo=0ULL;g_p2s_e12_hi=0ULL;g_p2s_f12_lo=0ULL;g_p2s_f12_hi=0ULL;
g_p2s_e11_lo=0ULL;g_p2s_e11_hi=0ULL;g_p2s_b10_lo=0ULL;g_p2s_b10_hi=0ULL;
g_p2s_e10_lo=0ULL;g_p2s_e10_hi=0ULL;g_p2s_s3c_lo=0ULL;g_p2s_s3c_hi=0ULL;
g_p2s_ch2_lo=0ULL;g_p2s_ch2_hi=0ULL;g_p2s_r5_lo=0ULL;g_p2s_r5_hi=0ULL;
}
g_macro_g1=0u;g_macro_a32_hit=0ULL;g_macro_a32_pair=0ULL;
for (u64 sw=0ULL;sw<R40_K_MACRO;sw++){ if(run_subwindow_p2(mi_hi,mi_lo,sw)) return 1u; }
u64 nlo=mi_lo+1ULL;if(nlo<mi_lo) mi_hi++;mi_lo=nlo;
}
return 0u;
}
u32 r40_s7_32768_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
g_coin0=coin0;g_coin1=coin1;g_coin2=coin2;g_coin3=coin3;
g_coin4=coin4;g_coin5=coin5;g_coin6=coin6;g_coin7=coin7;
g_r40_found=0u;g_ncores=0u;
if(!preprocess_select_path_and_witness()||!bind_preproc_sel()) return 0u;
phase1_collect_routeB_cores();
if(g_ncores==0u) return 0u;
return phase2_online_p2();
}
```
