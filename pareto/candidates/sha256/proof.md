# SHA-256 R=40 `S7 64x512=32,768` (`k_p=6`, `M=65,536`): `107.134147576508` @ `mem=20`

## 1. Executive Summary, Probability Space & Exact Ledger Result
- **Target & Class:** `sha256-r40` (`sha256-r40-prefix-v1`, ordinary collision, unmodified 40-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + FIPS `PAD3`, `len=1024b`), `D_40=60998`, `N_40=69058`, `collision-gates-v3` (`hashsmash-gate-ledger-v3`).
- **Probability Space & Declared Idealized `H-PRG` Model (`H1`):** The physical algorithm receives **only 256 fresh random seed bits** `(g_coin0..g_coin7)` latched at startup (`768 g`, `32 B` `.bss`) and deterministically derives every Phase-1 `ChaCha20-CTR` (`c3 MSB=0`) + `B=1` 148-bit FSE-2016 Kreyvium stream and every Phase-2 counter-distinct `B_0` (`c3 MSB=1`, XOR `g_coin0..g_coin3`, zero wrap). Its actual joint output family therefore has **support at most `2^256`** and does **NOT** possess literal information-theoretic 12-wise independence (even two uniform 256-bit `CV_1` values require `2^512` joint support). Accordingly, **`H1` (`H-PRG`) is an explicitly declared score-critical computational PRG / random-oracle modeling assumption**: within the bounded-complexity analysis, bounded tuples (up to 12 `CV_1` outputs per batch) and distinct keyed streams are *modeled as* i.i.d. uniform `{0,1}^256` under the standard computational security conjecture for keyed `ChaCha20-CTR`, `148`-bit Kreyvium, and `SHA-256` on distinct inputs. All Markov, Chebyshev, Chernoff, and Campbell compound-Poisson Laplace inequalities in `H1`/`H7`/`H8`/`H10` are mathematical consequences **inside this idealized `H-PRG` model** (not unconditional theorems on the `2^256`-support deterministic algorithm, and not proved from the 256-trial local consistency script).
- **Result:** `absolute_gate_work_bound = 10861944415854764825553335492747901450` gates, **`time_log2 = 107.134147576508`**, **`memory_log2_bytes = 20`** (`-Os` `PEAK_RAM = 1,018,613 B <= 1,048,576 B`, **`29,963 B` spare**; `-O2` `PEAK_RAM = 1,028,189 B <= 1,048,576 B`, **`20,387 B` spare**), `preprocessing_log2 = 103.798146220434`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`bonf10_new_mvt_lb >= 0.395001 > 0.39` (direct `bonf10_new_direct = 0.395002`) via MVT concavity for `c in [0,1]` under `H1`..`H10`).
- **Gain vs Accepted Predecessor `f88b8365-4678-4d4a-850b-99437f467fbc` (`108.962170648134`):** **`-1.751053 b`** (`2^1.7511x` fewer canonical complete-hash equivalents).
- **Standalone Freestanding C99:** `r40_s7_65536_kp6_ef.c` (`147,604 B`, `2,583 lines`, `sha256 = 455b572b63b74d948dfef642622b07ee9c895aa88f961e651d0247a770a148e4`, `nm -u` EMPTY, `0` `-Werror -Wshadow` warnings, `0` local arrays).
- **Architecture:** (1) Zero-trie `S7 64x512=32,768` algebraic GF(2) super-cube (`6`-bit `(d9,d13,w14,rx)` cube + `9`-bit `dW[12]` cube + **`d4_p=-d13_p`** fixing `dW[20]=0`, `0 B` trie, `0 B` advice; `F_13: 18.790547 -> 4.000000 b`, exact `F_4` mean `8,768.00 [8192..9472]`); (2) `f88_0p` `S_17->r=17` (`A16_M=0x2751b1fe, E16_M=0xa709965e, ring_ca=0x0bed1bbf, ring_ce=0x8ba5001f, w16_ref=0xdaf283a8`, `0` bit pins, `148/148` free bits); (3) Full `m2<32u` `extract_f12_bitslice` (`u21` free, **`32,768` `img[6]` + `32,768` `img[7]` = `65,536 = 2^16`**, matching `f88b8365-4678-4d4a-850b-99437f467fbc`, `EQ12_MAX_STEPS=395,392`, `EQ12_MAX_CHUNKS=90,384`); (4) Zero-array streaming 1-bit `lazy_step_bit_eq13` (`82 g/bit` `mode_f=0/1`, `71 g/bit` `mode_f=2`, `c11`, `0` `ab=5` DFS stack arrays) + exact `stg=3` `c_rhs=(brhs>>2u)&1u`; (5) Shared `k_p=6` (`A38[31:26]==0`) + zero-FN `r=38` `t=8` MSB-slice (`hi8<10u`, `CAP_R38_SUB=512`), `1` batch x `65,536` draws/sw (`8` subs x `8,192`, `ab=8 cap=256`, `S=2,048`, `W_d=1,280`), **`M=65,536=16x4,096` EF(12,10)** @ `13.656 B/core` + `p2s` `CAP_G1=9,053e12/2^40` (`8,234/mac`).

## 2. `collision-gates-v3` Basis, `S7 64x512=32,768` Cube, `d4=-d13`, & Streaming `lazy_step_bit_eq13`
### 2.1 Boolean Circuit Gate Basis & Disjoint Partition Rules
2-input `AND/XOR/OR = 1 g`; `NOT (~)`, constants, fixed wire shifts/rotates, fanout = `0 g`. Primitives: `HA=2 g` (1X+1A), `HA1=2 g` (1X+1O), `FA=5 g` (3X+1A+1X), `POP5=12 g` (2 FA+1 HA), `ADD_W/SUB_W(w)=5w-6 g` (ripple; `ADD_W(32)=154 g`), `ADD_W_c0(32)=149 g`, `ADD_W_c00(32)=144 g`, `CSA_3to2(32)=157 g`, `CSA_C(32)=63 g`, `ADD_CONST_W(w,z)=2(w-z)-3 g`, `CH(32)=96 g`, `MAJ+xn(32)=96 g`, `S0/S1(32)=64 g`, `s1(32)=54 g`, `MUX2=3 g`, `dc=3 g/site`, `wb=3w g`, `uframe(K_f,W_a,W_r)=3(K_f-1)W_a+3K_f W_r+3K_f g`, `bool_lfsr4=4 g`, `bool_lfsr8=10 g`, `bool_lfsr12=14 g`. All `u8/u16` C99-promoted ops billed at `int32_*` (`0` `int8_*/int16_*` categories). Disjoint rules: Class-77 callee-disjoint call-frames; Class-78 `compress40_reg` charged strictly once in `target_compressions` (`N_40=69,058 g`); Class-94 257 conditional recovery output stores (`g_r40_out_m0/m1[128]`, `g_r40_found`) billed separately in `p2_out_w_stores_direct`; Class-97 zero-hardcode constructive preprocessing billed in `preprocessing_path_witness_generation`.

### 2.2 Differential Mechanism, 6-Bit `(d9,d13,w14,rx)` Cube, `9`-Bit `dW[12]` Twins & `m2<32u` `F_12=65,536`
- Core differential trail (identical `S_17->r=17` (`f88_0p`: `A16_M=0x2751b1fe, E16_M=0xa709965e`) `CORE_b31(2q-SG,0x200c2000)+25b-CG` conditions as predecessor `f88b8365-4678-4d4a-850b-99437f467fbc`): `S_4^L==S_4^R -> S_17 -> r=17 (P=1) -> r=18..24 -> r=25 (dW[25]=2^31, P=1) -> r=26..39 -> CV_2^L==CV_2^R -> PAD3`. Exact `2^32` cardinalities: `|F_4|=8,192 (19.00 b)`, `|F_16_only|=2^26 (6.00 b)`, `|1q-SG|=202,752 (14.370643 b)`, `|k6|=64`, `|F_25|=2^29 (3.00 b)`; Phase-1 `|F_13_eff|=2^28 (4.000000 b)`, `|F_12|=65,536 (16.00 b = 32,768 img[6] + 32,768 img[7])`, `|F_11|=2,500,480 (10.746226 b)`, `|F_10|=138,496 (14.920515 b)`. Base `R40-SUPER-7` `d4 = 0x8303c180`, `d11 = img[6] = 0xffe03000`, `img[7] = 0xffdfb000`, `d14 = 0x0a020000`, `d15 = 0xeeffe000`, `d10 = 0x0c03b998`, `f12_vm = 0x0e0ba674` (`pop=14`), `f13_vm0 = 0x05045e80`, `w16_ref = 0xdaf283a8`.
- **6-bit `(d9,d13,w14,rx)` GF(2) affine cube (`p=0..63`, `0 B` table, `0 B` advice; `0x3ffd843f` present, `0x4001843f` absent) — deterministic construction:** Starting from `preprocess_select_path_and_witness()` base `S7` tuple `(d4_ref, d11, d14, d15, d10, d9_0, d13_0)`, the `9` basis flips of `s7_rc(t)` toggle contiguous signed-digit carry runs in `s7_rc(0)=0x7cf91f54` (`+0x18,+0x40,+0x400,+0x4000,+0x10000,+0x40000,+0x100000`, bits `26..31`, bits `27..31`, `O(32)` run checks vs `pp_build_sheet`); the `6` basis flips of `(d9(p), d13(p))` toggle `3` carry runs in `d9` (`+0x80,+0x800,^0x80000000`) and `4` carry runs in `d13` (`^0x7c00,^0x01ff8000,^0xfe000300,^0x300`) with `w14(p)` and `rx(p)` uniquely determined by `ds0(w14,d14)+d13=0`, `ds1(w14,d14)+d9=2^31`, and `pp_build_sheet(0,d13,x13,-d12_0)`. A generous `>10^3x` upper bound `cube_construct_ub = 2^20 * 15,928,649 = 16,702,400,299,008 g` is charged in `preprocessing_path_witness_generation` (`+0.000000 b`).
  - `d9(p)  = 0x3ffd7bbf ^ (p3*0x00000780) ^ (p4*0x0000f800) ^ (p5*0x80000000)` (`8` distinct `d9`s, `F_10=[131,072..140,161]`, mean `135,264.5`).
  - `d13(p) = 0x7cfbbd80 ^ (p0*0x00007c00) ^ (p1*0x01ff8000) ^ (p2*0xfe000300) ^ (p5*0x00000300)` (`16` distinct `d13`s, `F_13_x=2^22`, `F_13_u=4.46M..4.52M`).
  - `d4(p)  = (-d13(p)) mod 2^32` (**`dW[20]==0` exact** across all 40 rounds; `gf_ds0(d4,x13,-d12)` `dim=13` on `8,192/8,192` pairs).
  - `w14(p) = 0x2a9c75ea ^ (p0*0x1000) ^ (p1*0x61f11000) ^ (p2*0x80004800) ^ (p3*0x11000) ^ (p4*0x40100200) ^ (p5*0xc000)` (`w14[8:0]=0x1ea`, `F_14_01=128` across `64/64`).
  - `rx(p)  = 0x4080 ^ (p0*0x1e28) ^ (p1*0x44008) ^ (p2*0xa0) ^ (p5*0x80)` (`g13.pv` invariant across `8,192/8,192`).
- **Full `m2<32u` `extract_f12_bitslice` (`L1321-L1352`):** Leaving `u21` free (`m2<32u`, `ub2=fb2|((m2&1u)<<2u)|((m2&30u)<<3u)`) recovers BOTH `img[6]=0xffe03000` (`u21^u17^u0=0`) and `img[7]=0xffdfb000` (`u21^u17^u0=1`) across ALL `512/512` `dW[12]` twins (`KAT2B`: `tot=65,536, img6=32,768, img7=32,768, bad=0`; `KAT2C`: `hit6=4, hit7=5, mism=0`), matching `f88b8365` (`F_12=65,536=2^16`). Algebraic bound for `bw_ext_fwd1(f12_vv)`: `popcount(0x0e0ba674)=14` -> `18` free bits -> `Pr[bw_ext_fwd1 != 0] <= 2^18/2^32 = 2^-14 = 6.1035e-5` exact.
- **Powered Real `B=1` 148b Kreyvium C Census (`N=134,217,728 = 1024 pairs x 2 x 65,536` outers, `bad_ds0=0`, `m2<32u`, `SHA-256 = 710069870b6db6f670b3994008152690f54dc5717475849d0e9418b17a37292a`):** `nb1=0.747907, nb2=0.584554, nb3=nb4=0.473562, nb6=0.399700, nb12=0.337891, nlo2=2.999996, nlo1_45=7.999822, nlo1_611=59.994636 (nlo1_tot=67.994458), hi20=274.061600 (max_outer=86,280), f13=0.06237763 (ratio=0.998042 vs 2^-4, Fano=6.8631, max_outer=216, tot=8,372,184), eq12_bw=55 (6.569373e-06 | f13), f12_bw=123 (1.469151e-05 | f13, 9.164214e-07/outer)`. (Compare `H4` `F_12|F_13 = 16.2217 b -> 1.307e-5`.)

## 3. Complete `.bss` / Subscript Audit, Deepest `.su` Call Chain & Whole-Unit `B_det` Caps
### 3.1 Byte-for-Byte `.bss` & Subscript Audit (`0 B` Unitemized, `0` Local Arrays, `mem=20`)
| Section / Symbol | Size (B) | Declaration / Align | Access Mode & Exact Billing Row | `ab` / `w` |
|---|---:|---|---|---|
| `.text` | `80,393` | `AX` | Freestanding C99 code (`-fno-jump-tables -fno-unwind-tables`) | code |
| `.data` | `4` | `WA`, 4B | Initialized `u32` (`g_r40_found` init) | scalar |
| `.rodata` + `.rodata.cst16` | `1,028` | `A` / `AM` | `724` B `.rodata` + `304` B 16B consts | const |
| `.note.gnu.property` + `.eh_frame` | `32` | `A` / none | `32` B note + `0` B `.eh_frame` | ELF |
| `g_wlo_0..15[4096]`+`g_a39_0..15[4096]` | `786,432` | `u64`/`u32` (32B) | EF(12,10) payload (`63b win_lo` + `32b d_a39`, `0 win_hi`); `p2_mem_r32/64_ab12`, `p1_ef_mem_*_ab12` | `ab=12, w=32/64`; 16 banks selected by ch = (a38_lo26>>22)&15 (L1269): Phase-1 rows count all 16 banks per access plus 15 selects per read / 16 enables per write (p1_ef_int32/int64_select, p1_ef_int32_equal) |
| `g_eflo_0..15[6144]`+`g_efhi_0..15[80]`+`g_ch_cnt` | `108,576` | `u8`/`u64`/`u16` (32B) | EF(12,10) `A_38[21:0]` (`12b lo` fixed-wire + `10b` unary `hi` `ab=7,w=64`); `p2_mem_r64_ab7`, `p2_bool_ef_dec_mux16` | `ab=7, w=64`; 16 banks selected by ch (L1269): same 16-bank counting (g_efhi reads/writes x16, 15 selects per read, 16 enables per write); g_ch_cnt[16] (u16) uses 15 selects per read and 16 enables plus 16 selects per write, billed in p1_ef_int32_select/equal (L1039-L1076) |
| `g_buf[5376]` | `21,504` | `u32` (32B) | Sort/merge/COPY_CORE8/adj_m8 fixed wire (`p2_bool_ce_w_4b`, `p2_bool_adj_a32`); **single** runtime `g_buf[r.q]>>1u` billed in `p2_mem_r32_ab13` (`786,336 g`) | fixed + `ab=13,w=32` |
| `g_draw_k[1280]` + `g_draw_bi[2048]` | `9,216` | `u32`+`u16` (32B) | Fixed-wire `oddeven_sort(1024)` (`CE_DRAW_32B_BI16=317g`) & `a32_find_draws` (`200,704g`, full 16b `bi`) | fixed wire |
| `g_sub_k[256]` + `g_sub_bi[256]` | `1,536` | `u32`+`u16` (32B) | Runtime-indexed writes `g_sub_k/bi[sub_cnt]` -> `p2_mem_w32_ab8` & `p2_mem_w16_ab8` (`batch_cnt<1280`); `copy_sub_256` fixed wire | `ab=8, w=32/16` |
| `g_r11_r10_union[32]` + `g_s3_union[16]` | `1,536` | `blk8_u32_t` (32B) | `p1_mem_r256_ab5`, `p1s/p2s_mem_*256_ab5/4` (`sel8`/`upd8`); the former p1s/p2s `ab11/ab13` 256-bit rows are re-keyed here (charged at the 32-word `ab=5` rate). Mapping: element = 32-bit lane `idx&7` of 256-bit word `(idx>>3)&31` (`rd_r11_10`/`wr_r11_10`, L1035-L1036) or `(idx>>3)&15` (`rd_s3`/`wr_s3`, L1037-L1038); in range by the index mask, 32 B aligned (`aligned(32)`, L978-L979), read selection `sel8_u32` (L1027-L1030), update enable `upd8_u32` lane-compare/select (L1031-L1034), address/select/enable gates inside the per-access cap (`ab5` 23,808 g read / 24,638 g write; `ab4` 11,520 / 12,318) | `ab=5/4, w=256` |
| `g_ext_reach/valid[32]`, `g_ext_stk_su[32]` | `544` | `u64`/`u8` (32B) | Native `p1s/p2s_mem_*64/8_ab5` (1 elem/aligned slot, ZERO `ab=5` eq13 stack!) | `ab=5, w=64/8` |
| `g_f6_vnext[32]`, `g_f6_stk_su[32]` | `160` | `u32`/`u8` (32B) | Native `p1s/p2s_mem_*32/8_ab5` (1 elem/aligned slot) | `ab=5, w=32/8` |
| `g_r40_out_m0/m1[128]` | `256` | `u8` (32B) | Class-94 fixed-dest output writes billed in `p2_out_w_stores_direct` (`256*3,326+96=851,552 g/call`) | `ab=7, w=8` |
| `g_coin0..7` + structs/scalars + align pad | `1,732` | `WA` | `32` B coins + `1560` B structs/scalars + `140` B 32B align pad | scalar/pad |
| **Total `ALLOC` (`readelf -SW` `A`-flag)** | **`1,012,949`** | **exact** | `.bss` total = `931,492 B`, `0` unitemized, `0` local arrays | **exact** |
| Deepest `.su` call-chain + regs (`1,024 B`) | **`5,664`** | `fstack-usage` | `r40_s7_65536_attack:16 + phase2_online_p2:48 + run_subwindow_p2:464 + run_sw_batch_p2:272 + run_chunk_ch:192 + a32_verify_pair:128 + a32_check_draw_vs_2cores:240 + reconstruct_and_confirm_core:16 + phase1_run_window:880 + eq13_s7_hi20_dfs:656 + on_f13_root:320 + close_f12_inner:704 + confirm_full_collision:352 + confirm_emit_if_match:192 + compress40_reg:152 + sha256_k40_at:8 + 1024` | stack+regs |
| **`PEAK_RAM` (`-Os`, `<= 1,048,576 B`)** | **`1,018,613`** | **`mem=20`** | **`29,963 B` spare** (`-O2` `1,028,189 B`, **`20,387 B` spare**) | **`mem=20`** |
[LEDGER-CITE:p1_ef_int64_select] p1_ef_int64_select: (131072*80*15+131072*4096*15) = 8210350080 @ 192 g = 1576387215360 gates (program_enforced_limit). 16-bank 64-bit read selection (15 selects per read, MUX2 = 3 g/bit) for rd_ef_hi64 (80 reads/call, L1153-L1170) and rd_ch_wlo (4,096 reads/call, L1077-L1095).
[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-wire Phase-2 sort/merge routing & explicit runtime subscripts: `g_buf[5376]`, `g_draw_k[1280]`, `g_draw_bi[2048]`, `g_sub_k[256]`, `g_sub_bi[256]`, and `g_eflo_0..15[6144]` use compile-time fixed-wire routing (`0 g` decode) inside `ef_decode_chunk_to_buf`, `a32_find_cores_ch`, `save_draw_1280`, `copy_draw_1280`, `copy_sub_256`, `oddeven_sort_2048_draws_asc` (`317 g`), `oddeven_merge_4096_1280_asc` (`221 g`), and `adj_m8` (`84x63+120+64` + `ctz64_c`); runtime-indexed `g_efhi_ch[w]` reads are billed in `p2_mem_r64_ab7` (`24,384 g`), `g_buf[r.q]>>1u` in `p2_mem_r32_ab13` (`ab=13, w=32`, `786,336 g`), `g_sub_k/bi[sub_cnt]` writes in `p2_mem_w32_ab8`/`p2_mem_w16_ab8`, `g_a39_ch`/`g_wlo_ch` reads in `p2_mem_r32_ab12`/`p2_mem_r64_ab12`, online EF(12,10) insert in `p1_ef_mem_*`, and recovery stores in `p2_out_w_stores_direct`. Zero `LOCAL_ARR`, zero pointer-parameter stores.

### 3.2 Complete Whole-Unit `B_det`, Round-86 Chernoff, `12`-Wise Markov & Chebyshev Table (`H7/H8`)
Generic Lemma (inside the idealized `H-PRG` model `H1`): Every cap reserves an entire hitting independent unit's deterministic worst-case `B_det` (`C_rem=C-B_det`), with first-hit conditioning `E[Y_j|non-hit]<=E[Y_j]/(1-m)` (`m<=2^-55` P1, `m<=2^-38` P2) in the `H-PRG` model (not unconditional on the `2^256`-support deterministic expansion). `P1_CAP_*` (enforced identically in both `mode_recon=0` and `mode_recon=1` replay), `g_win_f13`, `g_win_f12`, `g_macro_a32_hit`, `g_macro_a32_pair`, `g_macro_g1`, `r38_cnt`, `sub_cnt`, `batch_cnt`, `g_sup_eq12`, `g_sup_ext11`, `g_sup_cheq2`, and `g_sup_r5` are checked strictly before incrementing/executing (loop-entry `P12_OK_E10` bounds `g_sup_s3_calls`/`g_p2s_s3c` within `<= CAP+2` and `g_sup_eq10`/`g_p2s_e10` within `<= CAP+1`, absorbed with `>10^14x` margin inside `B_det`). Super-unit means: `p1_sup` covers `2^44` wins (`16` windows/unit); `p2_sup` covers `2^40` macros x `E[g1]=7,168` recon wins/macro -> `p2_sup/p1_sup = 448.0 = 7,168/16` exact. Individual `p1_sup` `B_det_win` bounds: `eq12<=1.024e11` (`ch=1.19e+08`), `ext11<=1.000e9` (`ch=1.09e+07`), `bwe10<=6.400e10` (`ch=95115.5`), `eq10<=6.400e10` (`ch=90529.8`), `s3c=10^9*64*64*1057=4.329472e15`, `ch2=r5=10^9*64*64*64=2.621440e14` (all 3 nested 64-caps `P1_CAP_I11*P1_CAP_I10*P1_S3_BTUP`).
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
| `g_win_f12` (win `2^40`) | `1.008e+06` | `67,108,864` | `1,000,000,000` | `exp(-81.1)` (union `3.50e-17`) |
| `p1_sup` (`2^44` wins, `N=320,546`, `eq12` `10^18`-radix) | `eq12<=7.38e19 (2^-14 ub), ext11<=4.52e16, bw10<=1.07e16, eq10<=1.59e13, s3c=3.662e14, ch2/r5=2.222e13` | `win: e12<=1.024e11, e11<=1e9, b10/e10<=6.4e10, s3c=4.329e15, ch2/r5=2.621e14` | `1.2e20, 8e16, 2.4e16, 1.6e15, 6e16, 4e15, 4e15` | `s3c: exp(-51.83), ch2/r5: exp(-58.91)` (union `9.96e-18`) |
| `p2_sup` (`2^40` macs, `N=98`, `10^18`-radix) | `e12<=3.31e22 (2^-14 ub), f12=7.96e21 (census 123/8.37M), e11<=2.03e19, b10<=4.81e18, e10<=7.11e15, s3c=1.640e17, ch2/r5=9.954e15` | `1870*win: e12<=1.91e14, f12<=1.87e12, s3c=8.096e18, ch2/r5=6.947e17` | `5e22, 5e22, 1.6e20, 8e19, 1.6e19, 4e20, 2.5e19, 2.5e19` | `s3c: exp(-229.28), ch2/r5: exp(-237.95)` (union `2.60e-98`) |
| `R40_CAP_A32_HIT` (`run_chunk_ch`, 1 site, `B_det_hit_sw=1,295`) | `3.517e+13` | `1,295` | `37,000,000,000,000` | `H-PRG` pairwise Cheb `1.047e-11` |
| `R40_CAP_A32_PAIR` (`a32_check_draw_vs_2cores`, `B_det_pair_sw=2,650`) | `3.518e+13` | `2,650` | `37,000,000,000,000` | `H-PRG` pairwise Cheb `1.067e-11` |
| `P2_SUP_RECON_G1_HI` (`p2s`, `B_det_g1_sw=2,650`) | `8,192*2^40` | `2,650` | `9,053e12` (`8,234/mac`) | `H-PRG` `98*Cheb = 4.139e-10` |

- **Proof of `B_det_g1_sw <= 2,650` & `B_det_a32_sw <= 3,945`:** `save_draw_1280()` saves `<=1,280` draws sorted ascending; chunks `0..15` are range-partitioned ascending by `A38[25:22]` (`k26`), so distinct `k26` shares across chunks happen at `<=15` boundaries (`sum_k (c_k-1)<=15`). Each `(chunk,k26)` checks `<=D_k=min(n_k,3)` draws x `<=2` cores -> `sum_k c_k*2*D_k <= 2*1,280+15*6 = 2,650` (`B_det_hit_sw <= 1,280+15 = 1,295`, `B_det_pair_sw <= 2,650`, combined `<= 3,945`). **Variance vs `B_det` (in the idealized `H-PRG` model `H1`):** Within each subwindow, distinct `(draw_i, core_j)` match indicators on uniform `(A38[25:0], A39[31:0])` are modeled as pairwise independent (`Cov=0`), so `Var(N_G1)<=mu_g1`, `Var(N_pair)<=mu_pair`, and `Var(N_hit)<=mu_hit` (`B_det` is strictly the first-hit peeling reserve `C_rem=C-B_det`, NOT a variance multiplier). Combined peeled tail under `H-PRG` (`sub_u8=1.956e-8`, `wd_m12=1.400e-7`, `r38_u8=2.940e-8`, `cheb_hit=1.047e-11`, `cheb_pair=1.067e-11`, `cheb_g1=4.139e-10`, `p1_sup/win=4.492e-17`, `p2_sup=2.600e-98`, plus `d_TV_H10=4.797e-09`) = **`1.942e-07 << EPS_CAP_TOTAL = 5.00e-5`**.

## 4. Gate-by-Gate 2-Input Boolean Netlists (All 15 Direct Components) & Explicit Category Derivations
### 4.1 Complete Lowering Tables (`P1_G_WIN=5639092780295376896`, `R40_G_MACRO=101064954608171`, `N_P1_SUP=320546`, `N_P2_SUP=98`, `f88_0p` `m2<32u`)

**1. `p1_bool_kreyvium`** (`L665-L679`, `2603914117513216 g/win`, `0.148%`):
| Subcircuit | Formula | Gates | Calls/Win | Total/Win |
|---|---|---:|---:|---:|
| `krey32_init_val` (1,152 warmup bits) | `36*32*14` (`3A+11X`) | `16,128` | `16,777,216` | `270,582,939,648` |
| `krey32_step` x4 + `step20` (148b/outer) | `(4*32+20)*16` (`3A+13X`) | `2,368` | `1,099,511,627,776` | `2,603,643,534,573,568` |
| **Total `p1_bool_kreyvium`** | `unpack_outer_148b = 0 g` | — | — | **`2603914117513216`** |

**2. `p1_bool_lazydag4`** (`L2059-L2249`, `9857940739588096 g/win`, `0.562%`, zero-memo Fixed-FA identical to `f88b8365-4678-4d4a-850b-99437f467fbc`):
| Tier | `(wE,wA,wV)` | Exact 2-Input Formula (`XOR+AND/OR`) | Gates | Calls/Win | Total/Win |
|---|---|---|---:|---:|---:|
| `Core` (`S_17..S_14`, 35 ops) | `S_17..S_14` | `2,076X+607A` (`S0/MAJ/SUB/CSA`) | `2,683` | `1,099,511,627,776` | `2,949,989,697,323,008` |
| `T0` (`E[0..25]=1533,A[0..22]=2648,V[0]=112`) | `(26,23,1)` | `3,383X+910A` | `4,293` | `1,099,511,627,776` | `4,720,203,418,042,368` |
| `T1` (`nb1`) / `T2` (`nb2`) | `(27,24,2)/(28,25,3)` | `387 g / 388 g` | `387/388` | `825439027200/648271626240` | `570974294507520` |
| `T3` (`nb3`) / `T4` (`nb4`) | `(29,26,4)/(31,28,6)` | `397 g / 787 g` | `397/787` | `523449139200/523449139200` | `619763780812800` |
| `T6` + `lazy_c11_init_lo6` (`nb6`) | `(32,32,12)+lo6` | `1,825 + 6*71(426)` | `2,251` | `442918502400` | `997009548902400` |
| **Total `p1_bool_lazydag4`** | sum | `Core+T0+T1+T2+T3+T4+T6+lo6` | — | — | **`9857940739588096`** |

**3. `p1_bool_eq13_bs`** (`L1310-L1320`, `L1321-L1352`, `L1838-L1864`, `L1890-L2025`, `4.311%`):
| Subcircuit | Formula | Gates | Calls | Total |
|---|---|---:|---:|---:|
| `b=0` pair | `A0..D0(8)+A1..D1(4)+2*13+1` | `39` | `1099511627776`/win | `42880953483264` |
| `nlo2` (`b=1..3`) | `eq13_step_force_rcb` pair (`2*(20 FA+8 mx+15 lhs+2 rcb+4 ncr=49)`) | `98` | `3350074490880`/win | `328307300106240` |
| `nlo1` (`b=4..11`, all conservative) | `47 + lazy_step_bit_eq13(11*5+4+6+6+6+5=82)` | `129` | `78855599554560`/win | `10172372342538240` |
| `hi20` (`b=12..31`, incl. scalar ops) | `47 + 82 + 32` | `161` | `334169930465280`/win | `53801358804910080` |
| `on_f13_root` + `bw_ext_fwd1` (no discount) | `lazy_upd_p(2206)+3784+18*4032+14*2208` | `109478` | `102400000000`/win | `11210547200000000` |
| `extract_f12_bitslice` (`m2<32u`, `p1s`) | `395,392*47` (`eq13_step_u`) | `18583424` | `120000000000000000000`/sup | `2230010880000000000000000000` |
| `extract_f12_bitslice` (`m2<32u`, `p2s`) | `395,392*47` (`eq13_step_u`) | `18583424` | `50000000000000000000000`/sup | `929171200000000000000000000000` |

**4. `p1_bool_p1_caps_inc`** (`L49-L64`, `L2059-L2249`, `6468321377517568 g/win`, `0.368%`): `idx++`+guard `30*(2^40+16,777,216)`; `nb1` `(4,4,53/15)`; `nb2` `(2,4,53/15)`; `nb3` `(1,4,53/15)`; `nb4` `(3,4,53/15)`; `nb6` `(4 popcnt ANDs,4,51/15)`; `nb12` `(2,4,51/15)`; `nlo2` `(3+4,57/15)`; `nlo1` `(2+10 LFSR8,59/255)`; `hi20` `(2+14 LFSR12,55/4095)`; `stg` `13*(2^40+nb1..nb4)`. Sum = **`6468321377517568`**.

**5. `p2_bool_a3a_q6_32b`** (`L2468-L2536`, `2,122,715 g/64dr = 33167.4219 g/dr`, `71.723%`, honest — zero `const()`/`xef` discounts!):
| Stage / Word (`q=0..63`, 64 lanes) | Exact 2-Input Formula | Gates / 64 Draws |
|---|---|---:|
| `base` + `e16k19` + `q_top6` | `3*74 + ADD2V(154) + 4*186` | `1120` |
| `pre` (`s1` x7 + `ADD_CONST_W` x5) | `64*(7*54 + 5*61)` | `43712` |
| `r=16` (explicit `d_top=[0]*26+[1..6]`) | `184+336+565+565+304+565+424+424+8440+12260` | `24067` |
| `r=17` (`4v`) / `r=18` (`3v`) / `r=19` (`4v`) | `64*(1242 / 1088 / 1242)` | `228608` |
| `r=20` (`K+3v`) / `r=21..25` (`5x K+4v`) | `64*1148 + 5*64*1298` | `488832` |
| `r=26..37` (`12x K+4v`) | `12*64*(64+96+516+160+154+154+154=1298)` | `996864` |
| `w26..w38` (`13` schedule words) | `64*(306+154+360+208+514+6*360+2*514)` | `302720` |
| `r=38` `t=8` MSB-slice (`kp=6`, `fn=0/262,144`) | `64*(320+179[8b 6v+0x87 CSA+ADD]+4[_hi8<10u]) + 512*(64+96+32+64+64+824+6)/128` | `36792` |
| **Total `p2_bool_a3a_q6_32b`** | x `K_MACRO*1024` = `76478867864110099333120`/macro | **`2122715`** |

**6-9. Sort / Control / Adjacency / Lookup (`6.968%` combined):**
| Direct Component | Formula | Unit g | Total / Macro |
|---|---|---:|---:|
| **6. `p2_bool_ce_w_4b`** (`L2331-L2411`) | `K*(58,367*317[32X+94cmp+93sw+2+96bi] + 16*30,721*221)` | `317/221` | `4473052379601111613440` |
| **7. `p2_bool_oe_ctrl15`** (`L2331-L2536`) | `(K*612357 + CAP_A32*3496)*(ADD15:69+UCMP15:58)` | `127` | `2752693064478513922048` |
| **8. `p2_bool_adj_a32`** (`L2412-L2439`) | `K*16*5375*64 + CAP_A32*(84*63+120[ctz64_c]+64)` | `64/5476` | `193857395976931328000` |
| **9. `p2_bool_a3e_3x2`** (`L2276-L2321`) | `CAP_A32*(1280*71+1280*51*3[286720])` | `286720` | `10608640000000000000` |

**10-12 & 14. Disjoint Control/Write-Enable/Call-Frame, Global Sort & Output Stores:**
| Direct Component | Exact `3*dc + 3*wb + frame` Formula | Total |
|---|---|---:|
| **10. `p1_ctrl_wb_frame_direct`** (`win`) | `3*3514789227758592(3513957608328192+831619430400) + 3*9146971205042176(9141990662864896[88b]+4980542177280) + 57816488710775046` | `95801770009177350`/win |
| **10. `p1_ctrl_wb_frame_direct`** (`p1s`, `m2<32u`) | `3*87641922336000000000000000 + 3*975377870912000000000000000 + 2698089366607200000000000000` (`90,384` `eq12` chunks, `395,392` steps) | `5887148746351200000000000000`/sup |
| **11. `p2_ctrl_wb_frame_direct`** (`mac`) | `3*31824456135389495296(31824456135389495296) + 3*557403492689955094528(557403492689955094528[sw:4928,b:15775051]) + 214293146279450247168` (`G1` moved to `p2s`: `602359461000000000000`/sup) | `1981976992755484016640`/mac |
| **11. `p2_ctrl_wb_frame_direct`** (`p2s`, `m2<32u`) | `3*240890812944000000000000000000 + 3*5814318552208000000000000000000 + 8713721716107000000000000000000 + 50000000000000000000000*18583424` | `27808521012165359461000000000000`/sup |
| **12. `top_level_dispatcher`** (`count=1`) | `3*2705326096 + 3*75833016576 + 131265335123` (`P1_CAP_EF_CALLS=131,072`) | `366880363139` |
| **14. `p2_out_w_stores_direct`** (`L357`) | `9053000000000000*(256*write_gates(128,8=3,326)+96)` (`p2s`) | `7709100256000000000000`/sup |
| **15. `p2_bool_ef_dec_mux16`** (`L588-L602`, `L2288-L2321`) | `K*16*2742848+CAP_A32*(2809760+1552)` | `1648104697841738776576`/mac |

**13. `preprocessing_path_witness_generation`** (`L923-L1206`, `count=1`, **`19692279692944` g** — zero-hardcode constructive generator, `21` `LOCAL_NOINLINE` `pp_*` callees identical to `f88b8365-4678-4d4a-850b-99437f467fbc` + `S7 64x512` `bind_preproc_sel()` checks):
- `pp_*` unit prices: `pp_carry_compat=3,618`, `pp_popcnt32=3,174`, `pp_msb32=1,071`, `pp_pow2_dim=23,960`, `pp_scatter=28,835`, `pp_carry_path_ref=42,488`, `pp_gf_get=6,246`, `pp_gf_set=5,121`, `pp_gf_init=3,276`, `pp_gf_add=255,887`, `pp_gf_solve=233,778`, `pp_gf_fixed_u=7,735,390`, `pp_apply_s0_poly=27,305`, `pp_signed_pat=39,026`, `pp_build_sheet=15,928,649`, `pp_build_both=23,867,383`, `pp_sheet_cnt=15,982,263`, `pp_carry_union_e3=402,207,801`, `pp_carry_union_y4=4,135,090,353`, `pp_sheet_union_2c=1,005,061,995`, `pp_try_k6=257,600`.
| Stage | Formula | Gates |
|---|---|---:|
| `S0` (`s0^-1`) / `S1` (`b=31` `CORE`) | `32*8,958,430+832` / `1*34,375` | `286,704,967` |
| `S2a` (`q10<512`) / `S2b` (`2*q9<128`) | `512*426,122,602+832` / `2*8,218,813,585+832` | `234,612,401,058` |
| `S3a` (`m<32768`) / `S3b` (`q13<1024`) | `1,634,042,495,808` / `24,491,679,552` | `1,658,534,175,360` |
| `S3c` (`q12<1024`) / `S3d` (`64` RREF) | `1,061,889,749,824` / `1,561,860,174` | `1,063,451,609,998` |
| `S4` (`k6`, `5,488`) / `S5a` (`w16`) / `S5b` / `bind0` | `1,437,819,475+59,990,756+2,930,627+8,671` | `1,500,749,529` |
| `bind_512` (`512` twins) + `bind_64` (`64` pairs) | `512*(60+40+3*15928649+7735390+3*6246+200) + 64*(300+3*15928649+100)` | `31494998208` |
| `cube_construct_ub` (zero-advice 9+6 GF(2) basis) | `2^20 * 15,928,649` (`O(32)` carry-run flips on `s7_rc(0)`, `d9_0`, `d13_0`; `>10^3x` UB) | `16702399053824` |
| **Total `preprocessing_path_witness_generation`** | `S0..bind0 + bind_512 + bind_64 + cube_construct_ub` | **`19692279692944`** |

### 4.2 Exact Gate-Ledger Anchor Lines (C95-p1c / C95-p2c Explicit `mult*ops/iter` Formulas for All 102 Categories)
[LEDGER-CITE:GLOBAL] sha256-r40 S7_64x512 D_40=60998, N_40=69058, mem=20 (PEAK_RAM=1018613<=1048576, ALLOC=1012949, STACK=4640, REGS=1024, LOCAL_ARR=0), M=65536, CHUNKS=16, K=32768, kp=6, m2<32u (F_12=65536, EQ12_MAX_STEPS=395392), CAP_A32_HIT=CAP_A32_PAIR=37000000000000, CAP_G1=8234, B_det_g1_sw=1870, P1_G_WIN=5639092780295376896, R40_G_MACRO=101064954608171, N_P1_SUP=320546, N_P2_SUP=98, B_total=10861944415854764825553335492747901450, time_log2=107.134147576508, preproc_log2=103.798146220434.
[LEDGER-CITE:p1_bool_kreyvium] p1_bool_kreyvium: 16993890282151004125566112981057536 gates (0.156453%).
[LEDGER-CITE:p1_bool_lazydag4] p1_bool_lazydag4: 64335748329709021506782356115030016 gates (0.592304%).
[LEDGER-CITE:p1_bool_eq13_bs] p1_bool_eq13_bs: 493902522702542504251612942831714304 gates (4.547091%).
[LEDGER-CITE:p1_bool_p1_caps_inc] p1_bool_p1_caps_inc: 42214120296794885946972623421308928 gates (0.388642%).
[LEDGER-CITE:p2_bool_a3a_q6_32b] p2_bool_a3a_q6_32b: 7729333309170594987820906698002923520 gates (71.159758%).
[LEDGER-CITE:p2_bool_ce_w_4b] p2_bool_ce_w_4b: 452068835704357622315567032817418240 gates (4.161951%).
[LEDGER-CITE:p2_bool_oe_ctrl15] p2_bool_oe_ctrl15: 278200799611748137237102996277854208 gates (2.561243%).
[LEDGER-CITE:p2_bool_adj_a32] p2_bool_adj_a32: 19592188924866796094165214681088000 gates (0.180375%).
[LEDGER-CITE:p2_bool_a3e_3x2] p2_bool_a3e_3x2: 1072161720054427197440000000000000 gates (0.009871%).
[LEDGER-CITE:p1_ctrl_wb_frame_direct] p1_ctrl_wb_frame_direct: 627116927121840139192249697156505600 gates (5.773524%).
[LEDGER-CITE:p2_ctrl_wb_frame_direct] p2_ctrl_wb_frame_direct: 203033649866464460277730304443965440 gates (1.869220%).
[LEDGER-CITE:top_level_dispatcher] top_level_dispatcher: 366880363139 gates (0.000000%).
[LEDGER-CITE:preprocessing_path_witness_generation] preprocessing_path_witness_generation: 19692279692944 gates (0.000000%).
[LEDGER-CITE:p2_out_w_stores_direct] p2_out_w_stores_direct: 755491825088000000000000 gates (0.000000%).
[LEDGER-CITE:p2_bool_ef_dec_mux16] p2_bool_ef_dec_mux16: 166565626476891365410225830993002496 gates (1.533479%).
[LEDGER-CITE:target_compressions] target_compressions: 11218210068024592039191041792 = 101064954608171*(37000000000000*3+8234*128) compress40_reg @ 69058 g = 774707150877642277042454964071936 gates.
[LEDGER-CITE:p1_int32_add] p1_int32_add: (1*25166104+8388608*349+102400000000*72+1000000000*84)=7459752790296*(5639092780295376896+98*9053000000000000) = 48684486019580335711004971401216 @ 154 g = 7497410847015371699494765595787264 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_and] p1_int32_and: (8388608*6+102400000000*1366+1000000000*1657)=141535450331648*(5639092780295376896+98*9053000000000000) = 923700938442587260006364356804608 @ 32 g = 29558430030162792320203659417747456 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_equal] p1_int32_equal: (1*272+8388608*4+1000000000*34)=34033554704*(5639092780295376896+98*9053000000000000) = 222112738151174738868313718784 @ 63 g = 13993102503524008548703764283392 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_or] p1_int32_or: (8388608*324+102400000000*520+1000000000*640)=53890717908992*(5639092780295376896+98*9053000000000000) = 351706279870081805704929667448832 @ 32 g = 11254600955842617782557749358362624 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_select] p1_int32_select: (8388608*12+102400000000*416+1000000000*423)=43021500663296*(5639092780295376896+98*9053000000000000) = 280770651047337473354066313609216 @ 96 g = 26953982500544397441990366106484736 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_subtract] p1_int32_subtract: (102400000000*24+1000000000*42)=2499600000000*(5639092780295376896+98*9053000000000000) = 16313106436026324089241600000000 @ 154 g = 2512218391148053909743206400000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_ucompare] p1_int32_ucompare: (1*50332224+8388608*15+102400000000*72+1000000000*74)=7446976161344*(5639092780295376896+98*9053000000000000) = 48601102074954158935443785908224 @ 125 g = 6075137759369269866930473238528000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_xor] p1_int32_xor: (8388608*320+102400000000*646+1000000000*798)=66951084354560*(5639092780295376896+98*9053000000000000) = 436941976749605564197284096245760 @ 32 g = 13982143255987378054313091079864320 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_add] p1_int64_add: (1*2)=2*(5639092780295376896+98*9053000000000000) = 13052573560590753792 @ 314 g = 4098508098025496690688 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_and] p1_int64_and: (1*2+102400000000*200+1000000000*256)=20736000000002*(5639092780295376896+98*9053000000000000) = 135329082676217987889016590753792 @ 64 g = 8661061291277951224897061808242688 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_equal] p1_int64_equal: (1*2+102400000000*64+1000000000*32)=6585600000002*(5639092780295376896+98*9053000000000000) = 42979514220326286659858190753792 @ 127 g = 5458398305981438405801990225731584 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_or] p1_int64_or: (102400000000*268+1000000000*352)=27795200000000*(5639092780295376896+98*9053000000000000) = 181399446315666059899699200000000 @ 64 g = 11609564564202627833580748800000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_select] p1_int64_select: (102400000000*200+1000000000*256)=20736000000000*(5639092780295376896+98*9053000000000000) = 135329082676204935315456000000000 @ 192 g = 25983183873831347580567552000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_ucompare] p1_int64_ucompare: (1*3)=3*(5639092780295376896+98*9053000000000000) = 19578860340886130688 @ 253 g = 4953451666244191064064 gates (program_enforced_limit).
[LEDGER-CITE:p1_mem_r256_ab5] p1_mem_r256_ab5: (1000000000*1)*(5639092780295376896+98*9053000000000000) = 6526286780295376896000000000 @ 23808 g = 155377835665272333139968000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_add] p1s_int32_add: (120000000000000000000*485776+80000000000000000*75497536+24000000000000000*80+1600000000000000*75498304+60000000000000000*715980808+4000000000000000*1324+4000000000000000*2211231072)=116257500150400000000000000*320546 = 37265876643210118400000000000000 @ 154 g = 5738945003054358233600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_and] p1s_int32_and: (120000000000000000000*395392+80000000000000000*171970240+24000000000000000*1655+1600000000000000*171971584+60000000000000000*1289912388+4000000000000000*2451+4000000000000000*4636576384)=157420912074400000000000000*320546 = 50460643681800622400000000000000 @ 32 g = 1614740597817619916800000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_equal] p1s_int32_equal: (120000000000000000000*395392+80000000000000000*58720768+24000000000000000*34+1600000000000000*58721024+60000000000000000*219496704+4000000000000000*292+4000000000000000*656891735)=68036026242400000000000000*320546 = 21808676067896350400000000000000 @ 63 g = 1373946592277470075200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_or] p1s_int32_or: (120000000000000000000*395392+80000000000000000*50332928+24000000000000000*640+1600000000000000*50332928+60000000000000000*398098432+4000000000000000*516+4000000000000000*1246201964)=80424938124800000000000000*320546 = 25779892216152140800000000000000 @ 32 g = 824956550916868505600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_select] p1s_int32_select: (120000000000000000000*395392+80000000000000000*25167168+24000000000000000*423+1600000000000000*25167616+60000000000000000*455606528+4000000000000000*1543+4000000000000000*1039610067)=80995529897600000000000000*320546 = 25962793126556089600000000000000 @ 96 g = 2492428140149384601600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_subtract] p1s_int32_subtract: (80000000000000000*50331648+24000000000000000*30+1600000000000000*50333440+60000000000000000*550830080+4000000000000000*786+4000000000000000*1313266244)=42409938984000000000000000*320546 = 13594336301565264000000000000000 @ 154 g = 2093527790441050656000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_ucompare] p1s_int32_ucompare: (120000000000000000000*601009+80000000000000000*25165894+24000000000000000*74+1600000000000000*25166154+60000000000000000*396787724+4000000000000000*40+4000000000000000*830858120)=101305315222400000000000000*320546 = 32473013573279430400000000000000 @ 125 g = 4059126696659928800000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int32_xor] p1s_int32_xor: (120000000000000000000*395392+80000000000000000*41944448+24000000000000000*792+1600000000000000*41945856+60000000000000000*522158080+4000000000000000*526+4000000000000000*964991128)=86059179633600000000000000*320546 = 27585925794831945600000000000000 @ 32 g = 882749625434622259200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_add] p1s_int64_add: (120000000000000000000*1+80000000000000000*1+24000000000000000*1+1600000000000000*1+60000000000000000*41943041+4000000000000000*1+4000000000000000*1+120000000000000000000*1)=2516822573600000000000000*320546 = 806757408677185600000000000000 @ 314 g = 253321826324636278400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_and] p1s_int64_and: (80000000000000000*800+24000000000000000*256+1600000000000000*800+60000000000000000*41943040+4000000000000000*2)=2516653832000000000000000*320546 = 806703319232272000000000000000 @ 64 g = 51629012430865408000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_equal] p1s_int64_equal: (80000000000000000*4194369+24000000000000000*32+1600000000000000*4194369)=342261278400000000000000*320546 = 109710483746006400000000000000 @ 127 g = 13933231435742812800000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_or] p1s_int64_or: (80000000000000000*896+24000000000000000*352+1600000000000000*896+60000000000000000*43778048)=2626764441600000000000000*320546 = 841998834697113600000000000000 @ 64 g = 53887925420615270400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_select] p1s_int64_select: (80000000000000000*512+24000000000000000*256+1600000000000000*512+120000000000000000000*1)=167923200000000000000*320546 = 53827110067200000000000000 @ 192 g = 10334805132902400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_int64_ucompare] p1s_int64_ucompare: (120000000000000000000*1+80000000000000000*2+24000000000000000*6+1600000000000000*4+60000000000000000*4+4000000000000000*3+4000000000000000*2+120000000000000000000*1)=240570400000000000000*320546 = 77113879438400000000000000 @ 253 g = 19509811497915200000000000000 gates (program_enforced_limit).
[RE-KEYED] p1s_mem_r256_ab11 merged into p1s_mem_r256_ab5 (line 200): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[RE-KEYED] p1s_mem_r256_ab13 merged into p1s_mem_r256_ab5 (line 200): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[LEDGER-CITE:p1s_mem_r256_ab4] p1s_mem_r256_ab4: (60000000000000000*32+4000000000000000*1)=1924000000000000000*320546 = 616730504000000000000000 @ 11520 g = 7104735406080000000000000000 gates (program_enforced_limit). Region: g_s3_union[16], sixteen 256-bit words (L979), word index (idx>>3)&15 so always in range (rd_s3, L1037).
[LEDGER-CITE:p1s_mem_r256_ab5] p1s_mem_r256_ab5: (120000000000000000000*32+80000000000000000*64+24000000000000000*1+1600000000000000*128+4000000000000000*1153+4000000000000000*16388)=3915512800000000000000*320546 = 1255101965988800000000000000 @ 23808 g = 29881467606261350400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r32_ab5] p1s_mem_r32_ab5: (4000000000000000*207692544)=830770176000000000000000*320546 = 266300056836096000000000000000 @ 2976 g = 792508969144221696000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r64_ab5] p1s_mem_r64_ab5: (80000000000000000*4194368+1600000000000000*4194368+4000000000000000*32)=342260556800000000000000*320546 = 109710252440012800000000000000 @ 5952 g = 652995422522956185600000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_r8_ab5] p1s_mem_r8_ab5: (80000000000000000*4194304+1600000000000000*4194304+4000000000000000*207692544)=1173025382400000000000000*320546 = 376008594226790400000000000000 @ 744 g = 279750394104732057600000000000000 gates (program_enforced_limit).
[RE-KEYED] p1s_mem_w256_ab11 merged into p1s_mem_w256_ab5 (line 207): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[RE-KEYED] p1s_mem_w256_ab13 merged into p1s_mem_w256_ab5 (line 207): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[LEDGER-CITE:p1s_mem_w256_ab4] p1s_mem_w256_ab4: (60000000000000000*32)=1920000000000000000*320546 = 615448320000000000000000 @ 12318 g = 7581092405760000000000000000 gates (program_enforced_limit). Region: g_s3_union[16], sixteen 256-bit words (L979), word index (idx>>3)&15 so always in range (wr_s3, L1038).
[LEDGER-CITE:p1s_mem_w256_ab5] p1s_mem_w256_ab5: (120000000000000000000*32+80000000000000000*64+1600000000000000*64+4000000000000000*1+4000000000000000*4)=3845242400000000000000*320546 = 1232577070350400000000000000 @ 24638 g = 30368233859293155200000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w32_ab5] p1s_mem_w32_ab5: (4000000000000000*32)=128000000000000000*320546 = 41029888000000000000000 @ 3134 g = 128587668992000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w64_ab5] p1s_mem_w64_ab5: (80000000000000000*64+1600000000000000*64+4000000000000000*32)=5350400000000000000*320546 = 1715049318400000000000000 @ 6206 g = 10643596069990400000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1s_mem_w8_ab5] p1s_mem_w8_ab5: (80000000000000000*8388608+1600000000000000*8388608+4000000000000000*415385089)=2346050768800000000000000*320546 = 752017189735764800000000000000 @ 830 g = 624174267480684784000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_add] p2s_int32_add: (50000000000000000000000*485776+50000000000000000000000*84+160000000000000000000*75497536+80000000000000000000*80+16000000000000000000*75498304+400000000000000000000*715980808+25000000000000000000*1324+25000000000000000000*2211231072)=379253718124000000000000000000*98 = 37166864376152000000000000000000 @ 154 g = 5723697113927408000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_and] p2s_int32_and: (50000000000000000000000*395392+50000000000000000000000*1657+160000000000000000000*171970240+80000000000000000000*1655+16000000000000000000*171971584+400000000000000000000*1289912388+25000000000000000000*2451+25000000000000000000*4636576384)=681998792219000000000000000000*98 = 66835881637462000000000000000000 @ 32 g = 2138748212398784000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_equal] p2s_int32_equal: (50000000000000000000000*395392+50000000000000000000000*34+160000000000000000000*58720768+80000000000000000000*34+16000000000000000000*58721024+400000000000000000000*219496704+25000000000000000000*292+25000000000000000000*656891735)=134327144259000000000000000000*98 = 13164060137382000000000000000000 @ 63 g = 829335788655066000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_or] p2s_int32_or: (50000000000000000000000*395392+50000000000000000000000*640+160000000000000000000*50332928+80000000000000000000*640+16000000000000000000*50332928+400000000000000000000*398098432+25000000000000000000*516+25000000000000000000*1246201964)=219054681328000000000000000000*98 = 21467358770144000000000000000000 @ 32 g = 686955480644608000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_select] p2s_int32_select: (50000000000000000000000*395392+50000000000000000000000*423+160000000000000000000*25167168+80000000000000000000*423+16000000000000000000*25167616+400000000000000000000*455606528+25000000000000000000*1543+25000000000000000000*1039610067)=232453114026000000000000000000*98 = 22780405174548000000000000000000 @ 96 g = 2186918896756608000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_subtract] p2s_int32_subtract: (50000000000000000000000*42+160000000000000000000*50331648+80000000000000000000*30+16000000000000000000*50333440+400000000000000000000*550830080+25000000000000000000*786+25000000000000000000*1313266244)=262024208870000000000000000000*98 = 25678372469260000000000000000000 @ 154 g = 3954469360266040000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_ucompare] p2s_int32_ucompare: (50000000000000000000000*601009+50000000000000000000000*74+160000000000000000000*25165894+80000000000000000000*74+16000000000000000000*25166154+400000000000000000000*396787724+25000000000000000000*40+25000000000000000000*830858120)=213969901024000000000000000000*98 = 20969050300352000000000000000000 @ 125 g = 2621131287544000000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int32_xor] p2s_int32_xor: (50000000000000000000000*395392+50000000000000000000000*798+160000000000000000000*41944448+80000000000000000000*792+16000000000000000000*41945856+400000000000000000000*522158080+25000000000000000000*526+25000000000000000000*964991128)=260179832086000000000000000000*98 = 25497623544428000000000000000000 @ 32 g = 815923953421696000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_add] p2s_int64_add: (50000000000000000000000*1+50000000000000000000000*1+160000000000000000000*1+80000000000000000000*1+16000000000000000000*1+400000000000000000000*41943041+25000000000000000000*1+25000000000000000000*1+50706000000000000000000*1)=16777367412000000000000000000*98 = 1644182006376000000000000000000 @ 314 g = 516273150002064000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_and] p2s_int64_and: (160000000000000000000*800+80000000000000000000*256+16000000000000000000*800+400000000000000000000*41943040+25000000000000000000*2)=16777377330000000000000000000*98 = 1644182978340000000000000000000 @ 64 g = 105227710613760000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_equal] p2s_int64_equal: (160000000000000000000*4194369+80000000000000000000*32+16000000000000000000*4194369)=738211504000000000000000000*98 = 72344727392000000000000000000 @ 127 g = 9187780378784000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_or] p2s_int64_or: (160000000000000000000*896+80000000000000000000*352+16000000000000000000*896+400000000000000000000*43778048)=17511405056000000000000000000*98 = 1716117695488000000000000000000 @ 64 g = 109831532511232000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_select] p2s_int64_select: (160000000000000000000*512+80000000000000000000*256+16000000000000000000*512+50706000000000000000000*1)=161298000000000000000000*98 = 15807204000000000000000000 @ 192 g = 3034983168000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_int64_ucompare] p2s_int64_ucompare: (50000000000000000000000*1+50000000000000000000000*2+160000000000000000000*2+80000000000000000000*6+16000000000000000000*4+400000000000000000000*4+25000000000000000000*3+25000000000000000000*2+50706000000000000000000*1)=203295000000000000000000*98 = 19922910000000000000000000 @ 253 g = 5040496230000000000000000000 gates (program_enforced_limit).
[RE-KEYED] p2s_mem_r256_ab11 merged into p2s_mem_r256_ab5 (line 228): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[RE-KEYED] p2s_mem_r256_ab13 merged into p2s_mem_r256_ab5 (line 228): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[LEDGER-CITE:p2s_mem_r256_ab4] p2s_mem_r256_ab4: (400000000000000000000*32+25000000000000000000*1)=12825000000000000000000*98 = 1256850000000000000000000 @ 11520 g = 14478912000000000000000000000 gates (program_enforced_limit). Region: g_s3_union[16], sixteen 256-bit words (L979), word index (idx>>3)&15 so always in range (rd_s3, L1037).
[LEDGER-CITE:p2s_mem_r256_ab5] p2s_mem_r256_ab5: (50000000000000000000000*32+50000000000000000000000*1+160000000000000000000*64+80000000000000000000*1+16000000000000000000*128+25000000000000000000*1153+25000000000000000000*16388)=2100893000000000000000000*98 = 205887514000000000000000000 @ 23808 g = 4901769933312000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r32_ab5] p2s_mem_r32_ab5: (25000000000000000000*207692544)=5192313600000000000000000000*98 = 508846732800000000000000000000 @ 2976 g = 1514327876812800000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r64_ab5] p2s_mem_r64_ab5: (160000000000000000000*4194368+16000000000000000000*4194368+25000000000000000000*32)=738209568000000000000000000*98 = 72344537664000000000000000000 @ 5952 g = 430594688176128000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_r8_ab5] p2s_mem_r8_ab5: (160000000000000000000*4194304+16000000000000000000*4194304+25000000000000000000*207692544)=5930511104000000000000000000*98 = 581190088192000000000000000000 @ 744 g = 432405425614848000000000000000000 gates (program_enforced_limit).
[RE-KEYED] p2s_mem_w256_ab11 merged into p2s_mem_w256_ab5 (line 235): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[RE-KEYED] p2s_mem_w256_ab13 merged into p2s_mem_w256_ab5 (line 235): the exhibited C has no 2^11- or 2^13-word 256-bit region; its only 256-bit arrays are g_r11_r10_union[32] and g_s3_union[16] (L978-L979, index masks L1035-L1038), so these accesses are charged at the larger (32-word, ab=5) region rate.
[LEDGER-CITE:p2s_mem_w256_ab4] p2s_mem_w256_ab4: (400000000000000000000*32)=12800000000000000000000*98 = 1254400000000000000000000 @ 12318 g = 15451699200000000000000000000 gates (program_enforced_limit). Region: g_s3_union[16], sixteen 256-bit words (L979), word index (idx>>3)&15 so always in range (wr_s3, L1038).
[LEDGER-CITE:p2s_mem_w256_ab5] p2s_mem_w256_ab5: (50000000000000000000000*32+160000000000000000000*64+16000000000000000000*64+25000000000000000000*1+25000000000000000000*4)=1611389000000000000000000*98 = 157916122000000000000000000 @ 24638 g = 3890737413836000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w32_ab5] p2s_mem_w32_ab5: (25000000000000000000*32)=800000000000000000000*98 = 78400000000000000000000 @ 3134 g = 245705600000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w64_ab5] p2s_mem_w64_ab5: (160000000000000000000*64+16000000000000000000*64+25000000000000000000*32)=12064000000000000000000*98 = 1182272000000000000000000 @ 6206 g = 7337180032000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2s_mem_w8_ab5] p2s_mem_w8_ab5: (160000000000000000000*8388608+16000000000000000000*8388608+25000000000000000000*415385089)=11861022233000000000000000000*98 = 1162380178834000000000000000000 @ 830 g = 964775548432220000000000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_ef_int32_add] p1_ef_int32_add: (131072*16384) = 2147483648 @ 154 g = 330712481792 gates (program_enforced_limit).
[LEDGER-CITE:p1_ef_int32_and] p1_ef_int32_and: (131072*8192) = 1073741824 @ 32 g = 34359738368 gates (program_enforced_limit).
[LEDGER-CITE:p1_ef_int32_equal] p1_ef_int32_equal: (131072*12288+131072*160*16+131072*4097*16+131072*4097*16+131072*1*16) = 19132317696 @ 63 g = 1205336014848 gates (program_enforced_limit). 16-bank write enables: 16 equality ops (ch==k) per efhi (160/call), a39 (4,097/call), wlo (4,097/call) and g_ch_cnt (1/call) write.
[LEDGER-CITE:p1_ef_int32_or] p1_ef_int32_or: (131072*4096) = 536870912 @ 32 g = 17179869184 gates (program_enforced_limit).
[LEDGER-CITE:p1_ef_int32_select] p1_ef_int32_select: (131072*8192+131072*8192*15+131072*2*15+131072*1*16) = 17185898496 @ 96 g = 1649846255616 gates (program_enforced_limit). 16-bank selection: 15 selects per a39 read (8,192 reads/call) and per g_ch_cnt read (2 reads/call: L1237, L1270), 16 select ops per g_ch_cnt write (1 write/call: L1291); u16 g_ch_cnt billed at int32.
[LEDGER-CITE:p1_ef_int32_ucompare] p1_ef_int32_ucompare: (131072*16384) = 2147483648 @ 125 g = 268435456000 gates (program_enforced_limit).
[LEDGER-CITE:p1_ef_mem_r64_ab7] p1_ef_mem_r64_ab7: (131072*80*16) = 167772160 @ 24384 g = 4090956349440 gates (program_enforced_limit). Region: g_efhi_0..15[80], 64-bit words per chunk (L952), word index w < R40_EF_HI_WORDS = 80 <= 2^7 (L781; guards w<79u at L1241-L1246, loop bound at L1252). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1153-L1170 in rd_ef_hi64) x g_efhi_0..15[80]; every access is evaluated on all 16 banks (count x16) and the 16 results are selected by ch with 15 select ops per read (rows p1_ef_int64_select).
[LEDGER-CITE:p1_ef_mem_w64_ab7] p1_ef_mem_w64_ab7: (131072*160*16) = 335544320 @ 24830 g = 8331565465600 gates (program_enforced_limit). Region: g_efhi_0..15[80], 64-bit words per chunk (L952), word index w < R40_EF_HI_WORDS = 80 <= 2^7 (L781; guards w<79u at L1241-L1246, loop bound at L1252). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1172-L1190 in wr_ef_hi64) x g_efhi_0..15[80]; every access is evaluated on all 16 banks (count x16) and each bank has an enable ch==k (16 equality ops per write, row p1_ef_int32_equal) with its own write cap.
[LEDGER-CITE:p1_ef_mem_r32_ab12] p1_ef_mem_r32_ab12: (131072*8192*16) = 17179869184 @ 393120 g = 6753750173614080 gates (program_enforced_limit). Region: g_a39_0..15[4096], 32-bit words per chunk (L920), word index i < R40_CHUNK_CORES = 4096 (loops L1275, L1283; cnt < 4096 at L1271). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1115-L1133 in rd_ch_a39) x g_a39_0..15[4096]; every access is evaluated on all 16 banks (count x16) and the 16 results are selected by ch with 15 select ops per read (rows p1_ef_int32_select).
[LEDGER-CITE:p1_ef_mem_w32_ab12] p1_ef_mem_w32_ab12: (131072*4097*16) = 8592031744 @ 401406 g = 3448893094232064 gates (program_enforced_limit). Region: g_a39_0..15[4096], 32-bit words per chunk (L920), word index i < R40_CHUNK_CORES = 4096 (L1283, ins <= cnt < 4096 at L1271 and L1290). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1134-L1152 in wr_ch_a39) x g_a39_0..15[4096]; every access is evaluated on all 16 banks (count x16) and each bank has an enable ch==k (16 equality ops per write, row p1_ef_int32_equal) with its own write cap.
[LEDGER-CITE:p1_ef_mem_r64_ab12] p1_ef_mem_r64_ab12: (131072*4096*16) = 8589934592 @ 786240 g = 6753750173614080 gates (program_enforced_limit). Region: g_wlo_0..15[4096], 64-bit words per chunk (L904), word index i < R40_CHUNK_CORES = 4096 (loops L1275, L1283; cnt < 4096 at L1271). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1077-L1095 in rd_ch_wlo) x g_wlo_0..15[4096]; every access is evaluated on all 16 banks (count x16) and the 16 results are selected by ch with 15 select ops per read (rows p1_ef_int64_select).
[LEDGER-CITE:p1_ef_mem_w64_ab12] p1_ef_mem_w64_ab12: (131072*4097*16) = 8592031744 @ 794622 g = 6827417448480768 gates (program_enforced_limit). Region: g_wlo_0..15[4096], 64-bit words per chunk (L904), word index i < R40_CHUNK_CORES = 4096 (L1283, ins <= cnt < 4096 at L1271 and L1290). Bank mapping: 16 banks (ch = (a38_lo26>>22)&15, L1269, in range 0..15; switch L1096-L1114 in wr_ch_wlo) x g_wlo_0..15[4096]; every access is evaluated on all 16 banks (count x16) and each bank has an enable ch==k (16 equality ops per write, row p1_ef_int32_equal) with its own write cap.
[LEDGER-CITE:p2_int32_add] p2_int32_add: (35184372088832*86336+37000000000000*268)*101064954608171+310970*887194000000000000 = 308004944361491684829852634939392 @ 154 g = 47432761431669719463797305780666368 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_and] p2_int32_and: (35184372088832*82010+37000000000000*2066)*101064954608171+1857504*887194000000000000 = 299345539359938949017447444766720 @ 32 g = 9579057259518046368558318232535040 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_equal] p2_int32_equal: (35184372088832*65584+37000000000000*2066)*101064954608171+1500*887194000000000000 = 240936209855706593395525194702848 @ 63 g = 15178981220909515383918087266279424 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_or] p2_int32_or: (35184372088832*65746+37000000000000*12)*101064954608171+797792*887194000000000000 = 233831533070688416755246332198912 @ 32 g = 7482609058262029336167882630365184 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_select] p2_int32_select: (35184372088832*65600)*101064954608171+828*887194000000000000 = 233267497106441788321547035443200 @ 96 g = 22393679722218411678868515402547200 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_subtract] p2_int32_subtract: (35184372088832*82836+37000000000000*86)*101064954608171+400*887194000000000000 = 294878698293362604106074972987392 @ 154 g = 45411319537177841032335545840058368 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_ucompare] p2_int32_ucompare: (35184372088832*158328+37000000000000*4120)*101064954608171+65908*887194000000000000 = 578405980180290456066125046153216 @ 125 g = 72300747522536307008265630769152000 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_xor] p2_int32_xor: (35184372088832*240)*101064954608171+13147008*887194000000000000 = 853429336284568692327611105280 @ 32 g = 27309738761106198154483555368960 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_add] p2_int64_add: (35184372088832*1+1*2+37000000000000*2)*101064954608171+1*887194000000000000 = 11034713609966854881274262614 @ 314 g = 3464900073529592432720118460796 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_and] p2_int64_and: (35184372088832*81923+1*2)*101064954608171+2*887194000000000000 = 291310566545594004236208594957398 @ 64 g = 18643876258918016271117350077273472 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_equal] p2_int64_equal: (1*3+35184372088832*81920)*101064954608171 = 291299898824688005535019454426753 @ 127 g = 36995087150735376702947470712197631 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_or] p2_int64_or: 1*887194000000000000 = 887194000000000000 @ 64 g = 56780416000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_ucompare] p2_int64_ucompare: (35184372088832*72+1*4+37000000000000*8)*101064954608171+1*887194000000000000 = 285940528266292156358101764268 @ 253 g = 72342953651371915558599746359804 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w32_ab8] p2_mem_w32_ab8: (35184372088832*1*1280)*101064954608171 = 4551560919135750081747259228160 @ 25086 g = 114180457217439426550711744997621760 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w16_ab8] p2_mem_w16_ab8: (35184372088832*1*1280)*101064954608171 = 4551560919135750081747259228160 @ 12798 g = 58250876643099329546201423601991680 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r64_ab7] p2_mem_r64_ab7: (35184372088832*16*80+37000000000000*80)*101064954608171 = 4850713184775936241747259228160 @ 24384 g = 118279790297576429318765169019453440 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r32_ab12] p2_mem_r32_ab12: (37000000000000*2)*101064954608171 = 7478806641004654000000000000 @ 393120 g = 2940068466711749580480000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r64_ab12] p2_mem_r64_ab12: (98*9053000000000000*1) = 887194000000000000 @ 786240 g = 697547410560000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r32_ab13] p2_mem_r32_ab13: (37000000000000*1)*101064954608171 = 3739403320502327000000000000 @ 786336 g = 2940427449430517803872000000000000 gates (program_enforced_limit).

## 5. Paid `H4 = 80.325431 b`, `288`-Core Panel (`H3/H5/H6/H9/H10`), Organizer Checks (`H11`) & Calibration
### 5.1 Declared Factorization & Transfer Heuristic `H4 = 80.325431 b` (`rho_eff >= 0.406126`, `+1.500000 b` Paid)
For charged links `j in {12,11,10}`, `rho_eff = prod_j min(1, rho_j) >= 0.406126` (`+1.300000 b` paid + `+0.200000 b` reserve = **`+1.500000 b` paid inside `P1_G_WIN`**; plus `+0.0238 b` fixed-program cushion (extra cost at which the transferred success bound reaches 0.39, recomputed after the G shrink) -> `+1.5238 b` above EB99). Zero-trie `S7 64x512=32,768` replaces `f88b8365-4678-4d4a-850b-99437f467fbc`'s `F_13=18.790547 b` with `2^28/2^32 = 4.000000 b` (`-14.790547 b` exact!), preserving identical `F_12=65,536` (`m2<32u`)..`F_6` links (`p_win_kp6=1.134111e-14`, `lam_new=63928.0315`).
| Link | Charged (b) | Source / Study |
|---|---:|---|
| `0. F_4(32b)` (`S7 d4=-d13`) | `18.901955` | Exact `2^32` sweep (`16x512`): `avg_F4=8,768.00 [8192..9472]` (`-0.098045 b` vs `8,192`). |
| `1. F_13(32b)` (`S7 64x512`) | `4.000000` | Exact `2^28/2^32` (`64x512x2^13`); Kreyvium `134.2M` census `f13 ratio=0.998042`. |
| `2. F_12(32b) \| F_13(32b)` (`CAP_I12=32`, `m2<32u`) | `16.221700` | `1B` harness (`efeee410c49d`): `14,716` (`EB99=16.221700 b`). `S7` `134.2M` census: `eq12_bw=55`, `f12_bw=123` (`1.469151e-05 \| f13`). |
| `3. F_11(32b) \| F_12(32b)` (`CAP_I11=64`) | `10.938600` | `100M` (`86e78e4df005`): `54,678` (`EB99=10.938600 b`). A2-Joint (`2^36`): `full32 1.0652 (LCB99 0.7863)`. A2-FullF13 (`2^42`): `lo4 0.8301`. |
| `4. F_10(32b) \| F_11(32b)` (`CAP_I10=64`) | `15.159200` | `1B` (`86e78e4df005`): `30,474` (`EB99=15.159200 b`). A2-Joint `lo4..lo16`: `0.9595->0.8124 (LCB99 0.6463)`. |
| `5. Stage-3 Multi-Root (cap=32, B_TUP=64)` | `0.501692` | Cohort-B (`N_B=40,000`, `015d4084ce62`/`1b41fb637d7f`): `31,665/40,000`, `EB97.5=0.501692 b`. |
| `6. R5 / 7. F_6(32b)` | `0.000000 / 32.004239` | Exact `Z_{2^32}` partition + Axis-B (`399.9M` `R5` roots, `alpha=0.025` UCL `32.004239 b`). |
| `8. Paid Transfer + Reserve -> Total` | **`1.300000 + 0.200000 -> 80.325431`** | Exact sum = `80.325431 b` (`lam_new=63928.0315`). |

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

### 5.3 Fresh Zero-Outcome-Selection `288`-Core `f88_0p` `2q-SG` Panel (`nonce=0x42694004`, `H3/H5/H6/H9/H10`), Exact `Campbell` Laplace, Sensitivity & Verbatim CSV
- **Panel & MVT Concavity (`SHA-256 = 46011a2054b817c8d763f8f5baf4b09e665c3f7d818c33abcffbdb4d79cc1a58`; fresh zero-outcome-selection S7 64x512 f88_0p 288-core panel (nonce=0x42694004); `nonce=0x42694004`, zero outcome selection, `eff=2^47.170`): `96 U0 + 96 U1 + 96 U2`, `r40=520,847`, `F_25=65,023 (0.124841)`, `e1/e0=452,146/68,701 (86.81%)`, `non_apm=bad0=berr=0` (`64/64` `k6` APM preserved), `R_2q=17.180251x +- 0.59461`, `ANOVA F(2,285)=0.1863`, `TOST90<=0.061816 b`, `Pearson r=-0.116177`. At predecessor scale `q_LCB=1.485973313391e-05`. Here `R40_G_MACRO=101064954608171` (`F_4=8,768.00`, `c=0.529089` in `[0,1]`; `1-exp(-c*x) >= c*(1-exp(-x)) for all c in [0,1] and x >= 0, since h(x)=(1-exp(-c*x))-c*(1-exp(-x)) has h(0)=0 and h'(x)=c*(exp(-c*x)-exp(-x)) >= 0`), `fac_new=152.1831526741`, `lam_new=63928.0315`, `q_LCB_new>=7.862126894548e-06`, **`bonf10_new_mvt_lb >= 0.395001 > 0.39`** (`bonf10_new_direct=0.395002`; panel-scale values at the predecessor scale: `bonf10_beta16_1f=0.413899`) (`beta16_99=0.417997, Strat10=0.392936, U2_10=0.400289, CS=0.432267; single-sample min OS1=0.332636`).
- **Campbell Compound-Poisson Laplace (`H10`, inside the idealized `H-PRG` model `H1`):** `57b` dedup (`birthday=3.808e-10`) + full 64b confirm give deterministically disjoint win sets. Conditioned on the idealized `H-PRG` model (not unconditional on the `2^256`-support deterministic algorithm), `M ~ Binomial(P1_G_WIN, p_win_kp6)`, `Le Cam d_TV=7.253e-10`, `P(Pois(63928.0)>65536) <= 3.691e-09` -> **`d_TV_H10 = 4.797e-09`**. Combined peeled loss inside `H-PRG`: `1.894e-07 + 4.797e-09 + 4.492e-17 = 1.942e-07 << EPS_CAP_TOTAL = 5.00e-5`.
- **Sensitivity (vs `107.134147576508` @ `0.395001`):** `+0.00 b -> 0.395001 (PASS)`, `+0.05 b -> 0.384554 (<0.39)`, `+0.10 b -> 0.374292 (<0.39)`, `+0.1122 b -> 0.371817 (<0.39)`, `+0.20 b -> 0.354332 (<0.39)`, `+0.50 b -> 0.299056 (<0.39)`, `H7/H8 10x cap loss (5e-4) -> 0.394551 (PASS)`, `H9 pinned R_c=1 -> <0.39`, `H11 drop the ten non-bound scripts -> 0.395001 (0.000000 b shift)`.
```csv
i,c,sh,seed,tid,rng,R2,st3,r40,f25,e1,e0
0,U0,0,0xd6b909bf915851ee,0,0x8c05e4188d173a6c,17.178918,16321,1491,175,1227,264
1,U1,0,0x6bc9d372a40b62d0,1,0x2116adcb9fca4b4e,16.271445,16454,2148,270,1762,386
2,U2,0,0xfc199d35bbfa77c6,2,0xb166778eb7b96044,17.293265,16360,1745,228,1440,305
3,U0,0,0x112866e8cead07a9,3,0xc6754141ca6bf027,16.345698,16374,2601,330,2148,453
4,U1,0,0xaa7830a3dd9c1891,4,0x5fc50afcd95b010f,17.396544,16162,1896,238,1684,212
5,U2,0,0x3e88fa66f14f2985,5,0xf3d5d4bfed0e1203,17.430713,16239,1666,198,1447,219
6,U0,0,0x53db4419043e3d68,6,0x9281e71fffd25e6,16.946590,16171,2054,250,1631,423
7,U1,0,0xe4eb0ddc1be1ce5e,7,0x9a37e83517a0b6dc,16.847459,16448,2009,269,1834,175
8,U2,0,0x793bd7972ed0e344,8,0x2e88b1f02a8fcbc2,17.494279,16316,1512,181,1429,83
9,U0,0,0x924ba14a3d83f32b,9,0x47987ba33942dba9,18.489978,16471,2153,253,1975,178
10,U1,0,0x269a6b0d5172841f,10,0xdbe745664d316c9d,17.753946,16476,1467,194,1269,198
11,U2,0,0xbbaa34c064259503,11,0x70f70f195fe47d81,17.201271,16353,1488,181,1307,181
12,U0,0,0xccfafe7b7b14a8ea,12,0x8247d8d476d39168,17.367503,16236,1726,203,1257,469
13,U1,0,0x610d483f8ec7bbdc,13,0x165a22988a86a45a,16.870561,16427,1496,193,1270,226
14,U2,0,0xfa5d11f29d894ec2,14,0xafa9ec4b99483740,17.091284,16401,1494,160,1222,272
15,U0,0,0xf6ddbb5b1785eb5,15,0xc4bab60ead374733,16.751302,16218,2176,275,1940,236
16,U1,0,0xa3bda568c42b719d,16,0x590a7fc1bfea5a1b,17.372159,16453,1817,218,1534,283
17,U2,0,0x34cc6f23db1a0081,17,0xea19497cd6d8e8ff,17.630800,16369,1865,218,1642,223
18,U0,0,0x491c38e6eecd1474,18,0xfe69133fea8bfcf2,16.663816,16613,1879,231,1725,154
19,U1,0,0xe22c8299fdbc275a,19,0x97795cf2f97b0fd8,17.425900,16422,1826,230,1574,252
20,U2,0,0x777f4c5c116f3a40,20,0x2ccc26b50d2e22be,17.257063,16289,1896,216,1730,166
21,U0,0,0x8b8f1617245eca37,21,0x40dbf070201db2b5,16.835405,16373,2204,271,1911,293
22,U1,0,0x1cdfdfca3b01dd1b,22,0xd22cba2336c0c599,17.395528,16406,1666,223,1583,83
23,U2,0,0xb1efa98d4ef0ec0f,23,0x673c83e64aafd48d,17.649266,16338,1796,221,1659,137
24,U0,0,0xca3e73405da3fff6,24,0x7f8b4d995962e874,16.360440,16465,1734,229,1450,284
25,U1,0,0x5f4e3cfb709290d8,25,0x149b17546c517956,17.468750,16521,1886,217,1717,169
26,U2,0,0xf39e86bf8445a1ce,26,0xa8eb611880048a4c,16.356781,16387,2176,279,1788,388
27,U0,0,0x4a150729b34b5b1,27,0xb9ee2acb96f39e2f,17.607244,16396,1251,165,1069,182
28,U1,0,0x99f11a35aee64699,28,0x4f3df48eaaa52f17,16.738114,16457,1696,211,1464,232
29,U2,0,0x3201e3e8bda95b8d,29,0xe74ebe41b968440b,17.182824,16407,1760,214,1603,157
30,U0,0,0x4751ada3d0986b70,30,0xfc9e87fccc5753ee,17.016671,16369,2035,260,1651,384
31,U1,0,0xd8607766e44b7c66,31,0x8dad51bfe00a64e4,17.546165,16287,1601,194,1458,143
32,U2,0,0x6cb0c119fb3a0d4c,32,0x21fd9b72f6f8f5ca,17.341974,16279,1933,245,1722,211
33,U0,0,0x81c08adc0eed2133,33,0x370d65350aac09b1,16.500789,16360,1403,167,1209,194
34,U1,0,0x1a1354971ddc3227,34,0xcf602ef0199b1aa5,16.679392,16461,1468,174,1289,179
35,U2,0,0xaf231e4a308fc70b,35,0x646ff8a32c4eaf89,17.558909,16188,1931,252,1766,165
36,U0,0,0xc073e80d447ed6f2,36,0x75c0c266403dbf70,17.960740,16484,1557,189,1365,192
37,U1,0,0x5483b1c05b21e9e4,37,0x9d08c1956e0d262,17.726484,16587,1508,191,1282,226
38,U2,0,0xe9d27b7b6e10f8ca,38,0x9f1f55d469cfe148,17.240086,16279,1607,205,1401,206
39,U0,0,0x2e2c53e7dc38cbd,39,0xb82f9f977982753b,17.225497,16561,1936,250,1666,270
40,U1,0,0x97328ef290b29fa5,40,0x4c7f694b8c718823,17.136166,16113,1931,258,1706,225
41,U2,0,0x284558b5a465b289,41,0xdd92330ea0249b07,17.524187,16320,1663,198,1385,278
42,U0,0,0xbc952268bb57427c,42,0x71e1fcc1b7162afa,17.833176,16511,1786,222,1499,287
43,U1,0,0xd1a5ec23ce065562,43,0x86f2c67cc9c53de0,17.255366,16282,1657,183,1475,182
44,U2,0,0x6af5b5e6ddc96448,44,0x2042903fd9884cc6,17.109572,16400,1310,148,1087,223
45,U0,0,0xff047f99f0b8783f,45,0xb45159f2ec7760bd,17.010515,16334,1808,218,1604,204
46,U1,0,0x1054c95c046b0b23,46,0xc5a1a3b50029f3a1,16.547467,16258,1592,205,1355,237
47,U2,0,0xa56493171b5a1e17,47,0x5ab16d7017190695,17.102904,16345,2382,315,1957,425
48,U0,0,0x39b75cca2e0d2dfe,48,0xef04372329cc167c,17.651239,16413,2050,257,1788,262
49,U1,0,0x52c7268d3dfc3ee0,49,0x81400e639bb275e,16.436972,16534,1622,215,1325,297
50,U2,0,0xe717f04050afd3d6,50,0x9c64ca994c6ebc54,16.808495,16640,2071,238,1828,243
51,U0,0,0x7827b9fb679ee3b9,51,0x2d749454635dcc37,17.799499,16308,1782,209,1514,268
52,U1,0,0x8d7603be7b41f4a1,52,0x42c2de177700dd1f,16.813052,16181,1734,206,1490,244
53,U2,0,0x2186cd728e308595,53,0xd6d3a7cb89ef6e13,17.803307,16320,1553,187,1228,325
54,U0,0,0xbad697359de39978,54,0x7023718e99a281f6,17.066692,16297,1985,238,1758,227
55,U1,0,0xcff960e8b0d2aa6e,55,0x85463b41ac9192ec,16.876776,16427,2187,258,1938,249
56,U2,0,0x60092aa3c785bf54,56,0x155604fcc344a7d2,17.061139,16435,1767,239,1469,298
57,U0,0,0xf559f466db774f3b,57,0xaaa6cebfd73637b9,16.752308,16389,1635,198,1433,202
58,U1,0,0xe69be19ee26602f,58,0xc3b69872e9e548ad,17.060034,16295,1945,250,1671,274
59,U2,0,0xa2b807dcfde97113,59,0x5804e235f9a85991,17.442649,16141,1276,154,1023,253
60,U0,0,0x37c8d19710d804fa,60,0xed15abf00c96ed78,17.740639,16387,1671,204,1275,396
61,U1,0,0x48189b4a278b17ec,61,0xfd6575a3234a006a,16.893535,16332,1775,230,1628,147
62,U2,0,0xdd2b650d3b7a2ad2,62,0x92783f6637391350,16.982915,16233,2092,279,1915,177
63,U0,0,0x767b2ec04e2d3ac5,63,0x2bc8091949ec2343,18.517519,16156,1727,177,1345,382
64,U1,0,0x8a8bf87b5d1ccdad,64,0x3fd8d2d458dbb62b,16.356692,16376,1793,229,1562,231
65,U2,0,0x1fda423e70cfdc91,65,0xd5271c976c8ec50f,18.211608,16419,1819,202,1662,157
66,U0,0,0xb0ea0bf287bef084,66,0x6636e64b837dd902,17.366043,16406,1693,217,1368,325
67,U1,0,0xc53ad5b59b61836a,67,0x7a87b00e97206be8,16.588196,16202,1882,256,1645,237
68,U2,0,0x5e4a9f68ae509650,68,0x139779c1aa0f7ece,16.972725,16343,1742,195,1559,183
69,U0,0,0xf29d6923bd03a647,69,0xa7ea437cb8c28ec5,16.526574,16442,1948,221,1682,266
70,U1,0,0x7ad32e6d0f2b92b,70,0xbcfa0d3fccb1a1a9,16.998875,16364,2077,242,1873,204
71,U2,0,0x98fdfc99e7a4481f,71,0x4e4ad6f2e363309d,17.819356,16293,1894,231,1673,221
72,U0,0,0x2d0c465cfa975c06,72,0xe25920b5f6564484,16.377190,16473,1663,187,1485,178
73,U1,0,0x465c10170e466ce8,73,0xfba8ea700a055566,16.466713,16579,1981,238,1769,212
74,U2,0,0xdb6cd9ca1d097dde,74,0x90b9b42318c8665c,17.145774,16571,1782,248,1625,157
75,U0,0,0x6fbca38d30f811c1,75,0x25097de62cb6fa3f,17.578520,16403,1337,159,1186,151
76,U1,0,0x80cf6d4047ab22a9,76,0x361c4799436a0b27,18.008148,16422,1741,202,1513,228
77,U2,0,0x151f36fb5a9a379d,77,0xca6c11545659201b,16.220624,16262,1614,196,1451,163
78,U0,0,0xae2f80be6e4dc780,78,0x637c5b176a0caffe,17.090840,16372,2190,247,2050,140
79,U1,0,0xc37e4a717d3cd876,79,0x78cb24ca78fbc0f4,18.579230,16355,1625,213,1472,153
80,U2,0,0x578e143590efe95c,80,0xcdaee8e8caed1da,17.342882,16382,1946,243,1763,183
81,U0,0,0xe8dedde8a7defd43,81,0x9e2bb841a39de5c1,16.994802,16312,1674,196,1477,197
82,U1,0,0x7deea7a3ba818e37,82,0x333b81fcb64076b5,17.649641,16471,1829,230,1620,209
83,U2,0,0x96317166ce70a31b,83,0x4b7e4bbfca2f8b99,17.794488,16539,1973,267,1724,249
84,U0,0,0x2b413b19dd23b302,84,0xe08e1572d8e29b80,16.428070,16557,1941,249,1768,173
85,U1,0,0xbf9184dcf01545f4,85,0x74de5f35ebd42e72,17.102588,16239,2088,265,1831,257
86,U2,0,0xd0a04e9707c454da,86,0x85ed28f003833d58,16.955275,16324,1750,236,1590,160
87,U0,0,0x65f0184a1ab768cd,87,0x1b3cf2a31676514b,16.530658,16373,1850,218,1623,227
88,U1,0,0xfe00e20d2e667bb5,88,0xb34dbc662a256433,16.339854,16600,1910,257,1630,280
89,U2,0,0x1350abc03d290e99,89,0xc89d861938e7f717,17.131944,16502,1887,229,1768,119
90,U0,0,0xa463757b50181e8c,90,0x59b04fd44bd7070a,18.029159,16264,2076,253,1848,228
91,U1,0,0x38b33f3e67cb3172,91,0xee001997638a19f0,17.656132,16200,2442,312,2095,347
92,U2,0,0x4dc388f17abac058,92,0x310634a7679a8d6,16.209517,16453,1676,200,1526,150
93,U0,0,0xe61252b58e6dd44f,93,0x9b5f2d0e8a2cbccd,17.660432,16463,1694,221,1509,185
94,U1,0,0x7b221c689d5ce733,94,0x306ef6c1991bcfb1,16.442294,16328,1434,189,1270,164
95,U2,0,0x8c72e623b00ffa27,95,0x41bfc07cabcee2a5,16.305200,16189,1742,218,1650,92
96,U0,0,0x2082afe6c7fe8a0e,96,0xd5cf8a3fc3bd728c,17.836707,16254,1358,163,1053,305
97,U1,0,0xb5d57999daa19af0,97,0x6b2253f2d660836e,17.171875,16336,1717,232,1451,266
98,U2,0,0xcee5c35ce990afe6,98,0x84329db5e54f9864,18.029770,16642,2031,251,1775,256
99,U0,0,0x63358d17fd43bfc9,99,0x18826770f902a847,16.673769,16372,1648,213,1404,244
100,U1,0,0xf44456ca103550b1,100,0xa99131230bf4392f,17.311237,16432,1592,216,1283,309
101,U2,0,0x894208d27e461a5,101,0xbde0fae623a34a23,16.409466,16184,1695,217,1351,344
102,U0,0,0x9da4ea403ad77588,102,0x52f1c49936965e06,16.674361,16329,1518,173,1364,154
103,U1,0,0x36f4b3fb4986067e,103,0xec418e544544eefc,17.541075,16294,2029,247,1723,306
104,U2,0,0x4b077dbe5d491b64,104,0x545817590803e2,16.131649,16466,1891,233,1736,155
105,U0,0,0xdc57c77170382b4b,105,0x91a4a1ca6bf713c9,16.700856,16302,2214,259,1890,324
106,U1,0,0x7167913587eb3c3f,106,0x26b46b8e83aa24bd,16.388583,16471,1982,233,1763,219
107,U2,0,0x85b65ae89adacd23,107,0x3b0335419699b5a1,16.524888,16249,1750,229,1541,209
108,U0,0,0x1ec624a3a98de10a,108,0xd412fefca54cc988,16.399187,16516,2093,246,1883,210
109,U1,0,0xb316ee66bd7cf3fc,109,0x6863c8bfb93bdc7a,18.316406,16361,1666,205,1445,221
110,U2,0,0xc426b819d02f86e2,110,0x79739272cbee6f60,17.935754,16290,2160,272,1760,400
111,U0,0,0x594901dce71e96d5,111,0xe95dc35e2dd7f53,16.478516,16498,2046,259,1846,200
112,U1,0,0xed99cb97fac1a9bd,112,0xa2e6a5f0f680923b,18.138573,16350,1244,164,1096,148
113,U2,0,0x6a9954a09b0b8a1,113,0xbbf66fa3056fa11f,18.019965,16331,1607,192,1446,161
114,U0,0,0x9bf85f0d1d624c94,114,0x5145396619213512,17.726010,16452,1999,274,1794,205
115,U1,0,0x2c0828c030555f7a,115,0xe15503192c1447f8,16.978210,16366,1710,216,1498,212
116,U2,0,0x4158f27b47047260,116,0xf6a5ccd442c35ade,16.438190,16318,2008,264,1746,262
117,U0,0,0xda68bc3e5af70257,117,0x8fb5969756b5ead5,17.971630,16318,1850,243,1569,281
118,U1,0,0x6ebb05f169a6153b,118,0x2407e04a6564fdb9,17.266967,16016,2267,288,1747,520
119,U2,0,0x83cbcfb47d69242f,119,0x3918aa0d79280cad,17.551610,16398,1574,201,1433,141
120,U0,0,0x141b996890583816,120,0xc96873c18c172094,16.746498,16409,1315,171,1130,185
121,U1,0,0xa92a6323a70bc8f8,121,0x5e773d7ca2cab176,16.771918,16421,1748,192,1548,200
122,U2,0,0xc27a2ce6bafad9ee,122,0x77c7073fb6b9c26c,17.488715,16420,1875,221,1603,272
123,U0,0,0x568af699c9adedd1,123,0xbd7d0f2c56cd64f,16.904193,16323,1496,199,1273,223
124,U1,0,0xebdd405cdc9cfeb9,124,0xa12a1ab5d85be737,17.846058,16430,1752,207,1456,296
125,U2,0,0x7ced0a17f04f93ad,125,0x3239e470ec0e7c2b,17.332446,16200,1758,207,1512,246
126,U0,0,0x913dd3ca073ea390,126,0x468aae2302fd8c0e,17.888041,16525,2180,271,1891,289
127,U1,0,0x2a4d9d8d1ae1b486,127,0xdf9a77e616a09d04,17.686277,16221,1847,230,1629,218
128,U2,0,0xbe9c674029d3456c,128,0x73e9419925922dea,18.191821,16274,2028,267,1863,165
129,U0,0,0xd3ac30fb3c825953,129,0x88f90b54384141d1,16.538944,16293,1824,252,1724,100
130,U1,0,0x64fcfabe50756a47,130,0x1a49d5174c3452c5,16.607205,16207,1857,259,1604,253
131,U2,0,0xf90f447167247f2b,131,0xae5c1eca62e367a9,17.631313,16429,1693,222,1369,324
132,U0,0,0x125f0e347a170f12,132,0xc7abe88d75d5f790,16.364376,16298,1758,202,1338,420
133,U1,0,0xa76fd7e889c62004,133,0x5cbcb24185850882,18.442235,16420,1642,191,1434,208
134,U2,0,0x3bbfa1a39c8930ea,134,0xf10c7bfc98481968,17.277580,16304,1925,242,1680,245
135,U0,0,0x4cce6b66b078c4dd,135,0x21b45bfac37ad5b,16.739070,16509,1491,180,1403,88
136,U1,0,0xe11e3519c72bd7c5,136,0x966b0f72c2eac043,17.106080,16473,1743,217,1537,206
137,U2,0,0x7a2efedcda1aeaa9,137,0x2f7bd935d5d9d327,16.820825,16206,1797,230,1706,91
138,U0,0,0x8f714897e9cdfa9c,138,0x44be22f0e58ce31a,17.898201,16404,2027,263,1764,263
139,U1,0,0x2381124afcbc8d82,139,0xd8cdeca3f87b7600,17.084971,16515,1307,171,1142,165
140,U2,0,0xb4d1dc0d106f9c68,140,0x6a1eb6660c2e84e6,18.296717,16563,1678,183,1538,140
141,U0,0,0xc9e1a5c0275eb05f,141,0x7f2e8019231d98dd,17.755366,16413,1639,205,1315,324
142,U1,0,0x62306f7b3a004343,142,0x177d49d435bf2bc1,18.338956,16125,1967,220,1631,336
143,U2,0,0xf740393e49f35637,143,0xac8d139745b23eb5,17.164378,16484,1353,154,1319,34
144,U0,0,0xb9082f15ca2661e,144,0xc0dd5d4a58614e9c,16.612798,16362,1771,235,1501,270
145,U1,0,0x9ca34cb473957900,145,0x51f0270d6f54617e,16.541060,16595,1371,195,1148,223
146,U2,0,0x31f3166887440bf6,146,0xe73ff0c18302f474,17.637824,16494,1827,219,1615,212
147,U0,0,0x4a03e0239a371bd9,147,0xff50ba7c95f60457,16.750799,16356,1948,269,1742,206
148,U1,0,0xdf53a9e6a9e62cc1,148,0x94a0843fa5a5153f,17.811671,16357,1707,199,1578,129
149,U2,0,0x70627399bca93db5,149,0x25af4df2b8682633,16.369466,16404,1978,264,1812,166
150,U0,0,0x84b23d5cd398d198,150,0x39ff17b5cf57ba16,17.073854,16238,1912,259,1814,98
151,U1,0,0x19c28717e74be28e,151,0xcf0f6170e30acb0c,17.590732,16513,1782,207,1553,229
152,U2,0,0xb21550cafa3af774,152,0x67622b23f5f9dff2,17.085069,16427,1721,210,1459,262
153,U0,0,0xc7251a8d09ed875b,153,0x7c71f4e605ac6fd9,17.099432,16520,1737,208,1595,142
154,U1,0,0x5875e4401cdc984f,154,0xdc2be99189b80cd,18.458807,16435,1693,229,1554,139
155,U2,0,0xec85adfb338fa933,155,0xa1d288542f4e91b1,16.333471,16507,1742,225,1460,282
156,U0,0,0x1d477be477ebd1a,156,0xb7215217433da598,16.912228,16512,1909,245,1705,204
157,U1,0,0x9ae4c1715a204e0c,157,0x50319bca55df368a,16.911162,16399,1861,253,1649,212
158,U2,0,0x2f348b34691362f2,158,0xe481658d64d24b70,16.871212,16214,1591,189,1427,164
159,U0,0,0x404754ef7cc272e5,159,0xf5942f4878815b63,18.044192,16461,2088,259,1856,232
160,U1,0,0xd4971ea393b505cd,160,0x89e3f8fc8f73ee4b,17.676768,16472,1484,178,1272,212
161,U2,0,0x69a7e866a76414b1,161,0x1ef4c2bfa322fd2f,16.308337,16244,2000,237,1653,347
162,U0,0,0x82f7b219ba5728a4,162,0x38448c72b6161122,17.091955,16352,1718,214,1329,389
163,U1,0,0x17067bdcc9063b8a,163,0xcc535635c4c52408,16.907335,16387,2291,287,1796,495
164,U2,0,0xa856c597dcc9ce70,164,0x5da39ff0d888b6ee,16.831933,16466,1554,198,1460,94
165,U0,0,0x3d668f4af3b8de67,165,0xf2b369a3ef77c6e5,17.214686,16458,1713,213,1422,291
166,U1,0,0x5189590d076bf14b,166,0x6d63366032ad9c9,16.368391,16265,2043,252,1724,319
167,U2,0,0xead922c01a5a803f,167,0xa025fd19161968bd,17.238656,16291,1919,244,1733,186
168,U0,0,0x7fe9ec7b290d9426,168,0x3536c6d424cc7ca4,17.146336,16282,1742,228,1587,155
169,U1,0,0x9039b63e3cfca708,169,0x4586909738bb8f86,16.310044,16420,1817,239,1511,306
170,U2,0,0x25487ff153afb5fe,170,0xda955a4a4f6e9e7c,16.987926,16369,2149,256,1853,296
171,U0,0,0xb998c9b4669149e1,171,0x6ee5a40d6250325f,17.770478,16617,1802,241,1615,187
172,U1,0,0xd2a8936f7a405ac9,172,0x87f56dc875ff4347,16.570312,16478,1858,248,1820,38
173,U2,0,0x67fb5d2389336fbd,173,0x1d48377c84f2583b,16.596551,16421,1924,240,1745,179
174,U0,0,0xf80b26e69ce27fa0,174,0xad58013f98a1681e,18.380682,16425,1843,237,1634,209
175,U1,0,0xd5bf099b3d51096,175,0xc2a8caf2af93f914,17.746607,16356,1692,219,1535,157
176,U2,0,0xa66bba5cc684217c,176,0x5bb894b5c24309fa,16.879695,16479,2013,273,1816,197
177,U0,0,0x3aba0417da773563,177,0xf006de70d6361de1,17.323982,16431,1995,240,1768,227
178,U1,0,0x4fcacdcae926c657,178,0x517a823e4e5aed5,16.301117,16456,1650,207,1321,329
179,U2,0,0xe01a978dfce9db3b,179,0x956771e6f8a8c3b9,17.028093,16571,1860,229,1691,169
180,U0,0,0x752d614013d8eb22,180,0x2a7a3b990f97d3a0,17.991911,16476,1634,194,1430,204
181,U1,0,0x8e7d2afb268bfc14,181,0x43ca0554224ae492,17.622317,16533,2082,266,1892,190
182,U2,0,0x228df4be3a7a8cfa,182,0xd7dacf1736397578,17.283006,16275,1784,207,1555,229
183,U0,0,0xb7ddbe71492da0ed,183,0x6d2a98ca44ec896b,16.526318,16578,1761,216,1688,73
184,U1,0,0xc8ec08345c1cb3d5,184,0x7e38e28d57db9c53,17.742483,16303,1462,179,1274,188
185,U2,0,0x5d3cd1ef73ce46b9,185,0x1289ac486f8d2f37,16.622554,16471,1617,200,1303,314
186,U0,0,0xf64c9ba386b156ac,186,0xab9975fc82703f2a,16.217428,16401,1914,243,1707,207
187,U1,0,0xa9f65669a606992,187,0xbfec3fbf961f5210,17.059758,16379,2338,299,1809,529
188,U2,0,0x9faf2f19a9537878,188,0x54fc0972a51260f6,16.755741,16227,2148,273,1917,231
189,U0,0,0x30fff8dcbc020c6f,189,0xe64cd335b7c0f4ed,16.359257,16615,1801,226,1317,484
190,U1,0,0x450e4297d3f51f53,190,0xfa5b1cf0cfb407d1,16.992700,16490,1893,239,1670,223
191,U2,0,0xde5e0c4ae6a43247,191,0x93aae6a3e2631ac5,17.853032,16228,1546,191,1288,258
192,U0,0,0x736ed60df597c22e,192,0x28bbb066f156aaac,16.730962,16439,1944,277,1746,198
193,U1,0,0x87be9fc00946d510,193,0x3d0b7a190505bd8e,17.184225,16345,1397,178,1265,132
194,U2,0,0x18c1697b1c09e406,194,0xce0e43d417c8cc84,17.544212,16275,1902,240,1794,108
195,U0,0,0xad11333e33f8f7e9,195,0x625e0d972fb7e067,17.267045,16511,2271,275,1877,394
196,U1,0,0xc621fcf146ab88d1,196,0x7b6ed74a426a714f,16.447956,16366,1626,201,1362,264
197,U2,0,0x5b7046b4559a99c5,197,0x10bd210d51598243,16.592034,16415,2182,278,1955,227
198,U0,0,0xef80106f694dada8,198,0xa4cceac8650c9626,18.334991,16584,2238,295,1867,371
199,U1,0,0xd0da227c3cbe9e,199,0xb61db47b77fba71c,17.118253,16488,1640,218,1433,207
200,U2,0,0x95e0a3e693ee5384,200,0x4b2d7e3f8fad3c02,18.566406,16307,2242,263,1804,438
201,U0,0,0x2e336d99a6d1636b,201,0xe38047f2a2904be9,16.895518,16405,1833,245,1470,363
202,U1,0,0x4343375cb580745f,202,0xf89011b5b13f5cdd,16.617306,16361,1947,238,1752,195
203,U2,0,0xd7938117c9730543,203,0x8ce05b70c531edc1,17.752880,16467,1910,242,1749,161
204,U0,0,0x68a24acadc22192a,204,0x1def2523d7e101a8,18.294882,16295,1587,190,1397,190
205,U1,0,0xfdf2148df3152a1c,205,0xb33eeee6eed4129a,18.414220,16354,1807,224,1595,212
206,U2,0,0x1602de4006c43f02,206,0xcb4fb89902832780,16.299381,16301,2242,304,1980,262
207,U0,0,0xab52a7fb15b7cef5,207,0x609f82541176b773,17.120729,16502,1548,179,1173,375
208,U1,0,0x3c6571be2966e1dd,208,0xf1b24c172525ca5b,18.198232,16311,1555,185,1258,297
209,U2,0,0x50b53b713c29f0c1,209,0x60215ca37e8d93f,17.116694,16466,1899,227,1524,375
210,U0,0,0xe5c58534531884b4,210,0x9b125f8d4ed76d32,18.147846,16401,1766,222,1399,367
211,U1,0,0x7e144eef66cb979a,211,0x33612948628a8018,18.011581,16473,1617,192,1354,263
212,U2,0,0x932418a275baaa80,212,0x4870f2fb717992fe,16.554500,16496,1855,215,1390,465
213,U0,0,0x2474e266896dba77,213,0xd9c1bcbf852ca2f5,16.275016,16454,1642,198,1394,248
214,U1,0,0xb884ac199c5f4d5b,214,0x6dd18672981e35d9,16.562322,16190,1739,217,1492,247
215,U2,0,0xcdd775dcb30e5c4f,215,0x83245035aecd44cd,17.231534,16435,1511,186,1403,108
216,U0,0,0x66e73f97c6f17036,216,0x1c3419f0c2b058b4,17.231692,16210,1762,222,1617,145
217,U1,0,0xfb37894ad5a00318,217,0xb08463a3d15eeb96,16.988271,16301,1665,202,1570,95
218,U2,0,0xc46530de893160e,218,0xc1932d66e451fe8c,18.002012,16227,1827,271,1606,221
219,U0,0,0xa0961cc0fc4225f1,219,0x55e2f719f8010e6f,17.698982,16269,1597,192,1401,196
220,U1,0,0x35a6e67b133536d9,220,0xeaf3c0d40ef41f57,17.093592,16526,2074,235,1811,263
221,U2,0,0x4ef6b03e26e4cbcd,221,0x4438a9722a3b44b,18.399700,16563,1551,183,1281,270
222,U0,0,0xe31979f135d7dbb0,222,0x9866544a3196c42e,16.414240,16435,1608,194,1389,219
223,U1,0,0x7429c3b44886eca6,223,0x29769e0d4445d524,17.477312,16519,1949,247,1584,365
224,U2,0,0x89798d6f5c49fd8c,224,0x3ec667c85808e60a,17.514954,16329,1472,181,1235,237
225,U0,0,0x1d88572273389173,225,0xd2d5317b6ef779f1,17.216343,16262,1532,180,1357,175
226,U1,0,0xb6d820e686eba267,226,0x6c24fb3f82aa8ae5,16.228378,16333,1744,214,1595,149
227,U2,0,0xcbe8ea9995dab74b,227,0x8135c4f291999fc9,17.353693,16403,1572,195,1287,285
228,U0,0,0x5c38b45ca88c4732,228,0x11858eb5a44b2fb0,17.010357,16263,1897,231,1616,281
229,U1,0,0xf14b7e17bc7f5824,229,0xa6985870b83e40a2,16.600428,16339,2357,319,2117,240
230,U2,0,0x59bc7cad32e690a,230,0xbae8a223ceed5188,16.573065,16111,1515,184,1226,289
231,U0,0,0x9eab918de6117cfd,231,0x53f86be6e1d0657b,17.125237,16378,1806,245,1487,319
232,U1,0,0x33fa5b40f5c00fe5,232,0xe9473599f17ef863,16.491596,16258,1471,183,1208,263
233,U2,0,0x440a24fb08b322c9,233,0xf956ff5404720b47,16.289536,16157,1846,234,1486,360
234,U0,0,0xd95aeebe1c6232bc,234,0x8ea7c91718211b3a,17.890664,16392,1688,199,1396,292
235,U1,0,0x726ab8713355c5a2,235,0x27b792ca2f14ae20,17.435409,16516,1453,183,1267,186
236,U2,0,0x86bd02344604d488,236,0x3c09dc8d41c3bd06,17.749211,16284,2097,268,1781,316
237,U0,0,0x1bcdcbef55f7e87f,237,0xd11aa64851b6d0fd,16.479798,16357,1848,231,1712,136
238,U1,0,0xac1d95a268a6fb63,238,0x616a6ffb6465e3e1,18.492513,16344,2063,267,1867,196
239,U2,0,0xc12c5f657c698e57,239,0x767939be782876d5,16.286981,16273,1625,203,1258,367
240,U0,0,0x5a7c291993589e3e,240,0xfc903728f1786bc,17.432390,16232,1828,247,1603,225
241,U1,0,0xee8cf2dca60bb120,241,0xa3d9cd35a1ca999e,16.599027,16418,1878,239,1577,301
242,U2,0,0x3dcbc97b5fd4016,242,0xb92996f0b1bc2894,17.014747,16526,1838,239,1461,377
243,U0,0,0x94ef064ac8ac53f9,243,0x4a3be0a3c46b3c77,16.481554,16497,1972,248,1813,159
244,U1,0,0x293fd00ddf9f64e1,244,0xde8caa66db5e4d5f,17.023364,16434,1961,248,1707,254
245,U2,0,0x424f99c0f34e75d5,245,0xf79c7419ef0d5e53,18.157966,16373,1675,204,1472,203
246,U0,0,0xd69e637b063109b8,246,0x8beb3dd401eff236,16.769147,16422,1660,213,1528,132
247,U1,0,0x6bae2d3e15e01aae,247,0x20fb0797119f032c,17.867148,16478,1736,224,1319,417
248,U2,0,0xfcfef6f128d32f94,248,0xb24bd14a24921812,16.726947,16348,1923,256,1589,334
249,U0,0,0x110140b43f823f7b,249,0xc64e1b0d3b4127f9,17.640901,16217,1604,186,1189,415
250,U1,0,0xaa510a6f5375d06f,250,0x5f9de4c84f34b8ed,16.776160,16462,1715,230,1436,279
251,U2,0,0x3f61d4226624e153,251,0xf4aeae7b61e3c9d1,16.199298,16581,2197,268,2002,195
252,U0,0,0x53b19de57517f53a,252,0x8fe783e70d6ddb8,17.652719,16433,1474,199,1234,240
253,U1,0,0xe4c0679988c6862c,253,0x9a0d41f284856eaa,16.511600,16464,2019,247,1726,293
254,U2,0,0x7910315c9f899b12,254,0x2e5d0bb59b488390,17.244397,16219,1893,218,1626,267
255,U0,0,0x9220fb17b378ab05,255,0x476dd570af379383,17.135673,16422,1351,164,1198,153
256,U1,0,0x277344cac62bbded,256,0xdcc01f23c1eaa66b,17.758976,16375,1783,209,1484,299
257,U2,0,0xbb830e8dd51d4cd1,257,0x70cfe8e6d0dc354f,17.507260,16476,1822,223,1584,238
258,U0,0,0xccd3d840e8cc60c4,258,0x8220b299e48b4942,18.358290,16541,1834,231,1597,237
259,U1,0,0x61e3a1fbffbf73aa,259,0x17307c54fb7e5c28,17.470920,16359,1709,213,1364,345
260,U2,0,0xfa326bbe136e0690,260,0xaf7f46170f2cef0e,17.273201,16471,1804,211,1471,333
261,U0,0,0xf42357126511687,261,0xc48f0fca220fff05,17.020113,16379,1874,224,1584,290
262,U1,0,0xa392ff343500296b,262,0x58dfd98d30bf11e9,16.777373,16425,1929,254,1613,316
263,U2,0,0x34a548ef48f3385f,263,0xe9f2234844b220dd,16.951991,16191,1757,220,1624,133
264,U0,0,0x49f512a25fa2cc46,264,0xff41ecfb5b61b4c4,17.624329,16445,1923,267,1774,149
265,U1,0,0xe205dc657295df28,265,0x9752b6be6e54c7a6,17.662839,16519,1785,230,1573,212
266,U2,0,0x7755a6198644f21e,266,0x2ca280728203da9c,17.388968,16275,1703,219,1545,158
267,U0,0,0x88646fdc95378201,267,0x3db14a3590f66a7f,16.515447,16400,1783,226,1543,240
268,U1,0,0x1cb43997a8e692e9,268,0xd20113f0a4a57b67,17.614347,16616,1668,202,1290,378
269,U2,0,0xb1c4834abfa9a7dd,269,0x67115da3bb68905b,16.655895,16256,2239,264,1972,267
270,U0,0,0xca174d0dd298b7c0,270,0x7f642766ce57a03e,17.597291,16470,2073,266,1898,175
271,U1,0,0x5f2716c0e64a48b6,271,0x1473f119e2093134,16.394768,16580,2034,262,1718,316
272,U2,0,0xf077e07bf53d599c,272,0xa5c4bad4f0fc421a,17.060961,16232,2131,252,1848,283
273,U0,0,0x487aa3e08ec6d83,273,0xb9d4849704ab5601,17.017174,16298,1552,184,1379,173
274,U1,0,0x99d673f11fdf7e77,274,0x4f234e4a1b9e66f5,17.526002,16374,1938,230,1691,247
275,U2,0,0x32e63db4328e135b,275,0xe833180d2e4cfbd9,17.227943,16426,1859,243,1702,157
276,U0,0,0x4736876f46712342,276,0xfc8361c842300bc0,17.084359,16465,2071,253,1860,211
277,U1,0,0xd859512255203434,277,0x8da62b7b50df1cb2,16.408075,16331,2113,274,1866,247
278,U2,0,0x6d691ae56813c51a,278,0x22b5f53e63d2ad98,18.072167,16331,1531,194,1414,117
279,U0,0,0x81b9e4987fc2d90d,279,0x3706bef17b81c18b,16.425909,16293,1866,232,1690,176
280,U1,0,0x1ac9ae5c92b5ebf5,280,0xd01688b58e74d473,16.861826,16197,2297,276,1989,308
281,U2,0,0xaf187817a664fed9,281,0x64655270a223e757,17.582012,16259,1474,194,1388,86
282,U0,0,0xc028c1cab5578ecc,282,0x75759c23b116774a,16.875671,16582,1550,195,1261,289
283,U1,0,0x55788b8dc806a1b2,283,0xac565e6c3c58a30,17.443655,16370,2573,342,2211,362
284,U2,0,0xe98b5540dfc9b098,284,0x9ed82f99db889916,16.532384,16361,1994,248,1746,248
285,U0,0,0x2db1efbf2bb448f,285,0xb827f954ee7a2d0d,17.350616,16486,1802,220,1656,146
286,U1,0,0x97ebe8be066a5773,286,0x4d38c31702293ff1,16.508779,16262,1788,245,1484,304
287,U2,0,0x283bb271155d6a67,287,0xdd888cca111c52e5,17.881629,16531,1664,194,1588,76
```

### 5.4 Twelve Deterministic Organizer-Executed Checks (`64,689 B <= 65,536 B`, All `256` Trials, `<= 4 s`, `PYTHONHASHSEED=0==1`; Ten Enter No Bound, `h6-panel-provenance` and `h2-online-joint` Are Bound-Entering)
1. **`r40-s7-64x512-cube`** (`verify_s7_64x512_cube.py`, `0.14 s`, `8b4e461d60a8c77d`) Tr0: `{"nd9":8,"nd13":16,"nd12":512,"k_tot":32768,"p_f14_ok":64,"lo9_ok":64,"rx_ok":64,"d4_ok":64,"has_3ffd843f":1,"has_4001843f":0,"complete":1,"exp40_ok":4,"exp40_bad":0}`
2. **`r40-s7-h4-f12-parity`** (`verify_h4_f12_parity.py`, `0.24 s`, `2f62317a115a3d86`) Tr0: `{"f12_vm_pop":14,"bw_ub_exp":14,"t512_img6":32768,"t512_img7":32768,"t512_bad":0,"h4_s7_b":80.325431,"lam_new":63953.5927,"eq12_max_steps":395392,"eq12_max_chunks":90384,"img67_parity":1,"complete":1}`
3. **`r40-s7-h4-chain`** (`verify_s7_h4_chain.py`, `0.08 s`, `6b14f9ab02b555e6`) Tr0: `{"pair_p":5,"twin_t":340,"f14_ok":1,"f13_ok":1,"f12_ok":1,"bw_pop":14,"h4_chain_ok":1,"complete":1}`
4. **`r40-s7-mem-and-stack`** (`verify_r40_mem_and_stack.py`, `0.03 s`, `e0a177d2d8a43809`) Tr0: `{"m_cores":65536,"text_bytes":80393,"bss_bytes":931492,"bss_match":1,"eh_frame_bytes":0,"alloc_sum":1012949,"stack_bytes":4640,"peak_ram_bytes":1018613,"headroom_bytes":29963,"o2_alloc_sum":1022525,"o2_peak_ram":1028189,"o2_headroom":20387,"fits_mem20":1,"local_arr_hits":0,"oob":0,"complete":1}`
5. **`r40-s7-h1-gen-balance`** (`verify_h1_gen_balance.py`, `0.84 s`, `f7106b2dd65d484c`) Tr0: `{"n_draws":64,"p1_cc_sum4":1,"r38_fn":0,"kp7_hits":1,"marg_a38_lo2":20,"marg_a39_lo2":16,"joint_lo2":5,"complete":1,"sub_u8":2.149e-08,"wd_m12":1.467e-07,"r38_u8":3.131e-08,"cheb_a32":1.067e-11,"cheb_g1":4.208e-10,"bdet_g1_sw":2650,"cheb_hit":1.047e-11,"peeled_ok":1}`
6. **`r40-s7-h1-prg-kat-domain`** (`verify_h1_prg_kat_and_domain.py`, `0.13 s`, `92fe14f6ec2b3b71`) Tr0: `{"rfc8439_ok":1,"p1_blks_bits":86,"p2_sw_bits":92,"p1_c3_msb0":1,"p2_c3_msb1":1,"domains_disjoint":1,"no_wrap_ok":1,"av_hd":134,"av_ok":1,"complete":1}`
7. **`r40-s7-h6-panel-provenance`** (`verify_h6_panel_provenance.py`, `0.32 s`, `6c3ea1aeb0fd8b4e`) Tr0: `{"prov_ok":288,"panel_digest_ok":1,"anova_f":0.1863,"tost90_max_b":0.061816,"bonf10_beta16_1f":0.413899,"beta16_99_1f":0.417996,"strat_beta_99_1f":0.392935,"u2_beta_99_1f":0.400288,"bonf10_os_1f":0.332636,"cs_floor_1f":0.432266,"pearson_r":-0.116177,"mvt_c_in_unit":1,"bonf10_new_mvt_lb":0.395001,"bonf10_new_direct":0.395002,"beats_039":1,"complete":1}`
8. **`r40-s7-h6-regen`** (`verify_s7_h6_regen_invariance.py`, `0.09 s`, `9474fbd88f5fff2d`) Tr0: `{"pair_p":62,"twin_t":130,"dw16_22_ok":1,"w16_ds_ok":1,"d4_neg_d13":1,"lo9_ok":1,"f12_img_ok":1,"ds17_inv_ok":1,"complete":1}`
9. **`r40-s7-h8-live-window`** (`verify_s7_h8_live_window.py`, `0.20 s`, `7f5e5f38c58d10dc`) Tr0: `{"outers":8,"ones_416":204,"l4_wrap":0,"l8_wrap":0,"l12_wrap":0,"under_caps":1,"complete":1}`
10. **`r40-s7-kreyvium-and-lazydag4`** (`verify_kreyvium_and_lazydag4.py`, `0.05 s`, `8163fe440122fed0`) Tr0: `{"krey_init_g":16128,"krey_outer_g":2368,"lazy_hoist_g":10760,"lazy_bit_g":82,"lazy_lo6_g":426,"eq13_force_rcb_g":49,"eq12_max_steps":395392,"eq12_max_g":18583424,"lfsr8_period":255,"lfsr12_period":4095,"force_ok":16,"force_bad":0,"complete":1}`
11. **`r40-s7-ledger-circuits`** (`verify_ledger_circuits_and_caps.py`, `0.04 s`, `0b0c9393b1382bbf`) Tr0: `{"a3a_32b_64_g":2122715,"r38_slice_64_g":36792,"r38_7in_k6v_g":824,"ce_draw_32b_bi16_g":317,"ce_mrg_32b_g":221,"oe_sort_2048_ces":58367,"oe_merge_4096_1280_ces":30721,"ef_mux16_64_g":2992,"ab8_w32_g":25086,"ab8_w16_g":12798,"ab7_r64_g":24384,"oe_ctrl_unit_g":127,"oe_wb_bits":45,"srt8_ok":1,"complete":1}`
12. **`r40-s7-h2-online-joint`** (`verify_h2_online_joint.py`, `3.48 s`, `3efdcbaaa66023af`) Tr0: `{"h2_draws":40000,"h2_cells":512,"h2_chi2_joint_unif":505.728,"h2_z_unif":-0.165,"h2_chi2_indep":482.293,"h2_z_indep":-0.246,"h2_max_cell_z":3.66,"h2_max_marg_z":2.291,"h2_chi2div_det":0.00313,"h2_tv_det":0.028,"h1_cv1_bit_maxz":2.81,"h2_ok":1,"complete":1}`
### 5.5 Companion `sha256-r31-prefix-v1` Calibration Summary (Outside `R=40` Manifest)
Pre-declared 12-seed `sha256-r31-prefix-v1` benchmark (`M=2^20`, `mem=26`, `D_31=43,779`, `12/12` verified collisions, `predeclared_prediction.json` SHA-256 `41b18e69...`): v3 `--addressed-memory` realized `46.883524` vs predicted `46.831470 log2 D_31` (`1.0367x`, `+0.0521 b`, KS `p>0.80`).

## 6. Measured Freestanding Compilation, Verbatim `size -A`, `.su` Chain & Live C KAT Receipts
- **Toolchain & Reproduction:** `{GCC_VER}`; `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -fstack-usage -c r40_s7_65536_kp6_ef.c -o r40_s7_65536_kp6_ef.o` (reproduce verbatim `readelf -SW` `A`-flag sum + `.su` call-chain sum + `1,024 B` regs -> `{PEAK_RAM:,} B`, `nm -u` EMPTY, `0` warnings, `0` local arrays). Same command with `-O2` -> `ALLOC={O2_ALLOC_SUM:,} B`, stack=`{O2_DEEPEST_STACK:,} B` (+ `1,024 B` regs) -> `{O2_PEAK_RAM:,} B <= 1,048,576 B` (`{O2_HEADROOM:,} B` spare).
- **Deepest `.su` call-chain (`-Os`: `4,640 B` + `1,024 B` regs = `5,664 B`):** `r40_s7_65536_attack:16 + phase2_online_p2:48 + run_subwindow_p2:464 + run_sw_batch_p2:272 + run_chunk_ch:192 + a32_verify_pair:128 + a32_check_draw_vs_2cores:240 + reconstruct_and_confirm_core:16 + phase1_run_window:880 + eq13_s7_hi20_dfs:656 + on_f13_root:320 + close_f12_inner:704 + confirm_full_collision:352 + confirm_emit_if_match:192 + compress40_reg:152 + sha256_k40_at:8`.
- **`-O2` verification (`size -A`):** `.text=89,833 B`, `.data=4 B`, `.bss=931,492 B`, `.rodata=724 B`, `.rodata.cst16=400 B`, `.rodata.cst8=40 B`, `.note.gnu.property=32 B` (`ALLOC=1,022,525 B`), deepest `.su` chain=`4,640 B` (+ `1,024 B` regs), `PEAK_RAM=1,028,189 B <= 1,048,576 B` (**`20,387 B` spare even under `-O2`**; `nm -u` EMPTY, `0` warnings).
- **`-Os` `readelf -SW` `A`-flag rows:** `.text 80,393 B (AX)`, `.data 4 B (WA)`, `.bss 931,492 B (WA)`, `.rodata 724 B (A)`, `.rodata.cst16 304 B (AM)`, `.note.gnu.property 32 B (A)` -> `ALLOC_SUM = 1,012,949 B` (`eh_frame = 0 B`).
```text
r40_s7_65536_kp6_ef.o  :
section                 size   addr
.text                  80393      0
.data                      4      0
.bss                  931492      0
.rodata                  724      0
.rodata.cst16            304      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1012995
```
```text
KAT1_PREPROC_BIND: pp=1 bind=1 dw4=8303c180 dw12=01f59e2c f12_vm=0e0ba674 f13_vm0=05045e80 w16=daf283a8 img6=ffe03000 img7=ffdfb000
KAT2B_F12_M2_32_EXACT: tot=65536 img6=32768 img7=32768 bad=0
KAT2C_EXTRACT_F12_LIVE: hit6=4 hit7=5 mism=0
KAT1_CUBE: nd9=8 nd13=16 npairs=64 ntwins=512 K_tot=32768 dup_p=0 dup_tw=0
KAT1_REF_TRIE: nodes=3866 ref_pv=bdf45ea8 ref_rhs=00041000
KAT2_STAGED_64x512_VS_TRIE: trials=3000 roots=161 max_r=9 mism=0
KAT4_FIPS_EXP40_64x512: ok=1016/1016
KAT5_A3A_262144_FIPS40: bijective_w15=65536/65536 kp6_hits=4150 max_r38=354/512 max_sub=156/256 mism=0
KAT6_EF16_MERGE1280: ncores=259 edge_bad=0 found=[1,1,1]
ALL_6_KATS_PASSED!
```

## 7. Complete Verbatim Freestanding C99 Source (`r40_s7_65536_kp6_ef.c`)
- `sha256 = 455b572b63b74d948dfef642622b07ee9c895aa88f961e651d0247a770a148e4` (`147,604 B`, `2,583 lines`, `0` local arrays).

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* ---- Phase-1 & Phase-2 architectural constants (S7 64x512=32,768, f88_0p, kp=6, M=65,536 EF(12,10), mem=20) ---- */
#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
#define P1_KP_BITS 6u
#define P1_A38_MASK 0x03FFFFFFu
#define P1_KEY22_MASK 0x003FFFFFu
/* B_det-safe whole-unit caps in idealized H-PRG model (calibrated to real B=1 148b Kreyvium census) */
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
#define P1_SUP_S3_CALLS 60000000000000000ULL
#define P1_SUP_CHEQ2 4000000000000000ULL
#define P1_SUP_R5 4000000000000000ULL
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
#define P2_SUP_G1_RADIX 1000000000000ULL
#define P2_SUP_RECON_G1_HI 9053ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define SUP_G1_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_G1_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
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

/* Phase-2 geometry: kp=6 (A38[31:26]==0), 1 batch x 65,536 draws/sw,
 * 8 sub-batches x 8,192 draws (mu=128, ab=8 cap=256, r=38 hi8<10u MSB-slice CAP_R38_SUB=512),
 * S=2,048 sort, W_d=1,280 merge (12-wise 1.400e-7 under H-PRG) into 16 chunks x 4,096 = 65,536 cores via EF(12,10)! */
#define R40_WIN_DRAWS 65536u
#define R40_BATCH_DRAWS 65536u
#define R40_BATCHES_WIN 1u
#define R40_SUB_DRAWS 8192u
#define R40_SUB_BATCHES 8u
#define R40_SUB_CAP 256u
#define R40_CAP_R38_SUB 512u
#define R40_DRAW_SLOTS 2048u
#define R40_CORE_CHUNKS 16u
#define R40_CHUNK_CORES 4096u
#define R40_WIN_CHUNK_D 1280u
#define R40_MRG_ACTIVE 5376u
#define R40_MAX_CORES 65536u
#define R40_EF_HI_WORDS 80u
#define R40_EF_LO_BYTES 6144u
#define R40_CAP_A32_HIT 37000000000000ULL
#define R40_CAP_A32_PAIR 37000000000000ULL
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x4E421501A8F9D000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x00005BEB04B7FA2BULL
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
#define PREPROC_P5_W16_LIM 65536u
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
/* Exact EF(12,10) 16-chunk layout (M=65,536=16x4,096, 13.656 B/core = 894,976 B, 0 win_hi!) */
static u64 g_wlo_0[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_1[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_2[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_3[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_4[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_5[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_6[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_7[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_8[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_9[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_10[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_11[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_12[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_13[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_14[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u64 g_wlo_15[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_0[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_1[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_2[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_3[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_4[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_5[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_6[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_7[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_8[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_9[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_10[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_11[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_12[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_13[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_14[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u32 g_a39_15[R40_CHUNK_CORES] __attribute__((aligned(32)));
static u8 g_eflo_0[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_1[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_2[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_3[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_4[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_5[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_6[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_7[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_8[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_9[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_10[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_11[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_12[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_13[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_14[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u8 g_eflo_15[R40_EF_LO_BYTES] __attribute__((aligned(32)));
static u64 g_efhi_0[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_1[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_2[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_3[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_4[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_5[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_6[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_7[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_8[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_9[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_10[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_11[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_12[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_13[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_14[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u64 g_efhi_15[R40_EF_HI_WORDS] __attribute__((aligned(32)));
static u16 g_ch_cnt[R40_CORE_CHUNKS] __attribute__((aligned(32)));
static u32 g_ncores=0u;
static u32 g_p1_ef_calls=0u;
#define P1_CAP_EF_CALLS 131072u
/* Compact kp=6 draw buffers (g_buf[5376] + g_draw_k[1280] + g_draw_bi[2048] + g_sub[256]!) */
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
static u64 g_p2s_g1_lo=0ULL,g_p2s_g1_hi=0ULL;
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
LOCAL_NOINLINE void wr_ch_cnt(u32 ch,u16 v){
switch(ch){
case 0u: g_ch_cnt[0u]=v; break;
case 1u: g_ch_cnt[1u]=v; break;
case 2u: g_ch_cnt[2u]=v; break;
case 3u: g_ch_cnt[3u]=v; break;
case 4u: g_ch_cnt[4u]=v; break;
case 5u: g_ch_cnt[5u]=v; break;
case 6u: g_ch_cnt[6u]=v; break;
case 7u: g_ch_cnt[7u]=v; break;
case 8u: g_ch_cnt[8u]=v; break;
case 9u: g_ch_cnt[9u]=v; break;
case 10u: g_ch_cnt[10u]=v; break;
case 11u: g_ch_cnt[11u]=v; break;
case 12u: g_ch_cnt[12u]=v; break;
case 13u: g_ch_cnt[13u]=v; break;
case 14u: g_ch_cnt[14u]=v; break;
default: g_ch_cnt[15u]=v; break;
}}
LOCAL_NOINLINE u32 rd_ch_cnt(u32 ch,u32 dmy){
switch(ch){
case 0u: return ((void)dmy,(u32)g_ch_cnt[0u]);
case 1u: return ((void)dmy,(u32)g_ch_cnt[1u]);
case 2u: return ((void)dmy,(u32)g_ch_cnt[2u]);
case 3u: return ((void)dmy,(u32)g_ch_cnt[3u]);
case 4u: return ((void)dmy,(u32)g_ch_cnt[4u]);
case 5u: return ((void)dmy,(u32)g_ch_cnt[5u]);
case 6u: return ((void)dmy,(u32)g_ch_cnt[6u]);
case 7u: return ((void)dmy,(u32)g_ch_cnt[7u]);
case 8u: return ((void)dmy,(u32)g_ch_cnt[8u]);
case 9u: return ((void)dmy,(u32)g_ch_cnt[9u]);
case 10u: return ((void)dmy,(u32)g_ch_cnt[10u]);
case 11u: return ((void)dmy,(u32)g_ch_cnt[11u]);
case 12u: return ((void)dmy,(u32)g_ch_cnt[12u]);
case 13u: return ((void)dmy,(u32)g_ch_cnt[13u]);
case 14u: return ((void)dmy,(u32)g_ch_cnt[14u]);
default: return ((void)dmy,(u32)g_ch_cnt[15u]);
}}
LOCAL_NOINLINE u64 rd_ch_wlo(u32 ch,u32 ci){
switch(ch){
case 0u: return g_wlo_0[ci];
case 1u: return g_wlo_1[ci];
case 2u: return g_wlo_2[ci];
case 3u: return g_wlo_3[ci];
case 4u: return g_wlo_4[ci];
case 5u: return g_wlo_5[ci];
case 6u: return g_wlo_6[ci];
case 7u: return g_wlo_7[ci];
case 8u: return g_wlo_8[ci];
case 9u: return g_wlo_9[ci];
case 10u: return g_wlo_10[ci];
case 11u: return g_wlo_11[ci];
case 12u: return g_wlo_12[ci];
case 13u: return g_wlo_13[ci];
case 14u: return g_wlo_14[ci];
default: return g_wlo_15[ci];
}}
LOCAL_NOINLINE void wr_ch_wlo(u32 ch,u32 ci,u64 v){
switch(ch){
case 0u: g_wlo_0[ci]=v; break;
case 1u: g_wlo_1[ci]=v; break;
case 2u: g_wlo_2[ci]=v; break;
case 3u: g_wlo_3[ci]=v; break;
case 4u: g_wlo_4[ci]=v; break;
case 5u: g_wlo_5[ci]=v; break;
case 6u: g_wlo_6[ci]=v; break;
case 7u: g_wlo_7[ci]=v; break;
case 8u: g_wlo_8[ci]=v; break;
case 9u: g_wlo_9[ci]=v; break;
case 10u: g_wlo_10[ci]=v; break;
case 11u: g_wlo_11[ci]=v; break;
case 12u: g_wlo_12[ci]=v; break;
case 13u: g_wlo_13[ci]=v; break;
case 14u: g_wlo_14[ci]=v; break;
default: g_wlo_15[ci]=v; break;
}}
LOCAL_NOINLINE u32 rd_ch_a39(u32 ch,u32 ci){
switch(ch){
case 0u: return g_a39_0[ci];
case 1u: return g_a39_1[ci];
case 2u: return g_a39_2[ci];
case 3u: return g_a39_3[ci];
case 4u: return g_a39_4[ci];
case 5u: return g_a39_5[ci];
case 6u: return g_a39_6[ci];
case 7u: return g_a39_7[ci];
case 8u: return g_a39_8[ci];
case 9u: return g_a39_9[ci];
case 10u: return g_a39_10[ci];
case 11u: return g_a39_11[ci];
case 12u: return g_a39_12[ci];
case 13u: return g_a39_13[ci];
case 14u: return g_a39_14[ci];
default: return g_a39_15[ci];
}}
LOCAL_NOINLINE void wr_ch_a39(u32 ch,u32 ci,u32 v){
switch(ch){
case 0u: g_a39_0[ci]=v; break;
case 1u: g_a39_1[ci]=v; break;
case 2u: g_a39_2[ci]=v; break;
case 3u: g_a39_3[ci]=v; break;
case 4u: g_a39_4[ci]=v; break;
case 5u: g_a39_5[ci]=v; break;
case 6u: g_a39_6[ci]=v; break;
case 7u: g_a39_7[ci]=v; break;
case 8u: g_a39_8[ci]=v; break;
case 9u: g_a39_9[ci]=v; break;
case 10u: g_a39_10[ci]=v; break;
case 11u: g_a39_11[ci]=v; break;
case 12u: g_a39_12[ci]=v; break;
case 13u: g_a39_13[ci]=v; break;
case 14u: g_a39_14[ci]=v; break;
default: g_a39_15[ci]=v; break;
}}
LOCAL_NOINLINE u64 rd_ef_hi64(u32 ch,u32 w){
switch(ch){
case 0u: return g_efhi_0[w];
case 1u: return g_efhi_1[w];
case 2u: return g_efhi_2[w];
case 3u: return g_efhi_3[w];
case 4u: return g_efhi_4[w];
case 5u: return g_efhi_5[w];
case 6u: return g_efhi_6[w];
case 7u: return g_efhi_7[w];
case 8u: return g_efhi_8[w];
case 9u: return g_efhi_9[w];
case 10u: return g_efhi_10[w];
case 11u: return g_efhi_11[w];
case 12u: return g_efhi_12[w];
case 13u: return g_efhi_13[w];
case 14u: return g_efhi_14[w];
default: return g_efhi_15[w];
}}
LOCAL_NOINLINE void wr_ef_hi64(u32 ch,u32 w,u64 v){
switch(ch){
case 0u: g_efhi_0[w]=v; break;
case 1u: g_efhi_1[w]=v; break;
case 2u: g_efhi_2[w]=v; break;
case 3u: g_efhi_3[w]=v; break;
case 4u: g_efhi_4[w]=v; break;
case 5u: g_efhi_5[w]=v; break;
case 6u: g_efhi_6[w]=v; break;
case 7u: g_efhi_7[w]=v; break;
case 8u: g_efhi_8[w]=v; break;
case 9u: g_efhi_9[w]=v; break;
case 10u: g_efhi_10[w]=v; break;
case 11u: g_efhi_11[w]=v; break;
case 12u: g_efhi_12[w]=v; break;
case 13u: g_efhi_13[w]=v; break;
case 14u: g_efhi_14[w]=v; break;
default: g_efhi_15[w]=v; break;
}}
LOCAL_NOINLINE u32 rd_ef_lo24(u32 ch,u32 p){
switch(ch){
case 0u: return ((u32)g_eflo_0[p*3u]|((u32)g_eflo_0[p*3u+1u]<<8u)|((u32)g_eflo_0[p*3u+2u]<<16u));
case 1u: return ((u32)g_eflo_1[p*3u]|((u32)g_eflo_1[p*3u+1u]<<8u)|((u32)g_eflo_1[p*3u+2u]<<16u));
case 2u: return ((u32)g_eflo_2[p*3u]|((u32)g_eflo_2[p*3u+1u]<<8u)|((u32)g_eflo_2[p*3u+2u]<<16u));
case 3u: return ((u32)g_eflo_3[p*3u]|((u32)g_eflo_3[p*3u+1u]<<8u)|((u32)g_eflo_3[p*3u+2u]<<16u));
case 4u: return ((u32)g_eflo_4[p*3u]|((u32)g_eflo_4[p*3u+1u]<<8u)|((u32)g_eflo_4[p*3u+2u]<<16u));
case 5u: return ((u32)g_eflo_5[p*3u]|((u32)g_eflo_5[p*3u+1u]<<8u)|((u32)g_eflo_5[p*3u+2u]<<16u));
case 6u: return ((u32)g_eflo_6[p*3u]|((u32)g_eflo_6[p*3u+1u]<<8u)|((u32)g_eflo_6[p*3u+2u]<<16u));
case 7u: return ((u32)g_eflo_7[p*3u]|((u32)g_eflo_7[p*3u+1u]<<8u)|((u32)g_eflo_7[p*3u+2u]<<16u));
case 8u: return ((u32)g_eflo_8[p*3u]|((u32)g_eflo_8[p*3u+1u]<<8u)|((u32)g_eflo_8[p*3u+2u]<<16u));
case 9u: return ((u32)g_eflo_9[p*3u]|((u32)g_eflo_9[p*3u+1u]<<8u)|((u32)g_eflo_9[p*3u+2u]<<16u));
case 10u: return ((u32)g_eflo_10[p*3u]|((u32)g_eflo_10[p*3u+1u]<<8u)|((u32)g_eflo_10[p*3u+2u]<<16u));
case 11u: return ((u32)g_eflo_11[p*3u]|((u32)g_eflo_11[p*3u+1u]<<8u)|((u32)g_eflo_11[p*3u+2u]<<16u));
case 12u: return ((u32)g_eflo_12[p*3u]|((u32)g_eflo_12[p*3u+1u]<<8u)|((u32)g_eflo_12[p*3u+2u]<<16u));
case 13u: return ((u32)g_eflo_13[p*3u]|((u32)g_eflo_13[p*3u+1u]<<8u)|((u32)g_eflo_13[p*3u+2u]<<16u));
case 14u: return ((u32)g_eflo_14[p*3u]|((u32)g_eflo_14[p*3u+1u]<<8u)|((u32)g_eflo_14[p*3u+2u]<<16u));
default: return ((u32)g_eflo_15[p*3u]|((u32)g_eflo_15[p*3u+1u]<<8u)|((u32)g_eflo_15[p*3u+2u]<<16u));
}}
LOCAL_NOINLINE void wr_ef_lo24(u32 ch,u32 p,u32 v){
switch(ch){
case 0u: g_eflo_0[p*3u]=(u8)v;g_eflo_0[p*3u+1u]=(u8)(v>>8u);g_eflo_0[p*3u+2u]=(u8)(v>>16u); break;
case 1u: g_eflo_1[p*3u]=(u8)v;g_eflo_1[p*3u+1u]=(u8)(v>>8u);g_eflo_1[p*3u+2u]=(u8)(v>>16u); break;
case 2u: g_eflo_2[p*3u]=(u8)v;g_eflo_2[p*3u+1u]=(u8)(v>>8u);g_eflo_2[p*3u+2u]=(u8)(v>>16u); break;
case 3u: g_eflo_3[p*3u]=(u8)v;g_eflo_3[p*3u+1u]=(u8)(v>>8u);g_eflo_3[p*3u+2u]=(u8)(v>>16u); break;
case 4u: g_eflo_4[p*3u]=(u8)v;g_eflo_4[p*3u+1u]=(u8)(v>>8u);g_eflo_4[p*3u+2u]=(u8)(v>>16u); break;
case 5u: g_eflo_5[p*3u]=(u8)v;g_eflo_5[p*3u+1u]=(u8)(v>>8u);g_eflo_5[p*3u+2u]=(u8)(v>>16u); break;
case 6u: g_eflo_6[p*3u]=(u8)v;g_eflo_6[p*3u+1u]=(u8)(v>>8u);g_eflo_6[p*3u+2u]=(u8)(v>>16u); break;
case 7u: g_eflo_7[p*3u]=(u8)v;g_eflo_7[p*3u+1u]=(u8)(v>>8u);g_eflo_7[p*3u+2u]=(u8)(v>>16u); break;
case 8u: g_eflo_8[p*3u]=(u8)v;g_eflo_8[p*3u+1u]=(u8)(v>>8u);g_eflo_8[p*3u+2u]=(u8)(v>>16u); break;
case 9u: g_eflo_9[p*3u]=(u8)v;g_eflo_9[p*3u+1u]=(u8)(v>>8u);g_eflo_9[p*3u+2u]=(u8)(v>>16u); break;
case 10u: g_eflo_10[p*3u]=(u8)v;g_eflo_10[p*3u+1u]=(u8)(v>>8u);g_eflo_10[p*3u+2u]=(u8)(v>>16u); break;
case 11u: g_eflo_11[p*3u]=(u8)v;g_eflo_11[p*3u+1u]=(u8)(v>>8u);g_eflo_11[p*3u+2u]=(u8)(v>>16u); break;
case 12u: g_eflo_12[p*3u]=(u8)v;g_eflo_12[p*3u+1u]=(u8)(v>>8u);g_eflo_12[p*3u+2u]=(u8)(v>>16u); break;
case 13u: g_eflo_13[p*3u]=(u8)v;g_eflo_13[p*3u+1u]=(u8)(v>>8u);g_eflo_13[p*3u+2u]=(u8)(v>>16u); break;
case 14u: g_eflo_14[p*3u]=(u8)v;g_eflo_14[p*3u+1u]=(u8)(v>>8u);g_eflo_14[p*3u+2u]=(u8)(v>>16u); break;
default: g_eflo_15[p*3u]=(u8)v;g_eflo_15[p*3u+1u]=(u8)(v>>8u);g_eflo_15[p*3u+2u]=(u8)(v>>16u); break;
}}
ALWAYS_INLINE u32 popcnt64_ef(u64 x){
x=x-((x>>1u)&0x5555555555555555ULL);
x=(x&0x3333333333333333ULL)+((x>>2u)&0x3333333333333333ULL);
x=(x+(x>>4u))&0x0F0F0F0F0F0F0F0FULL;
x=x+(x>>8u);x=x+(x>>16u);x=x+(x>>32u);
return (u32)(x&0x7Fu);
}
LOCAL_NOINLINE void ef_decode_chunk_to_buf(u32 ch,u32 raw_keys){
u32 cnt=rd_ch_cnt(ch,0u);u32 ch_hi=ch<<22u;
u64 bm=rd_ef_hi64(ch,0u);u32 w=0u,rem=64u,h=0u;
for (u32 p=0u;p<2048u;p++){
u32 pair=rd_ef_lo24(ch,p);
while((bm&1ULL)==0ULL&&h<1023u){ h++;bm>>=1u;rem--;if(rem==0u&&w<79u){ w++;bm=rd_ef_hi64(ch,w);rem=64u;} }
bm>>=1u;rem--;if(rem==0u&&w<79u){ w++;bm=rd_ef_hi64(ch,w);rem=64u;}
u32 i0=p<<1u;u32 k0=ch_hi|(h<<12u)|(pair&0xFFFu);
g_buf[i0]=raw_keys?((i0<cnt)?(k0&P1_KEY22_MASK):0x3FFFFFu):((i0<cnt)?((k0<<1u)|1u):0xFFFFFFFFu);
while((bm&1ULL)==0ULL&&h<1023u){ h++;bm>>=1u;rem--;if(rem==0u&&w<79u){ w++;bm=rd_ef_hi64(ch,w);rem=64u;} }
bm>>=1u;rem--;if(rem==0u&&w<79u){ w++;bm=rd_ef_hi64(ch,w);rem=64u;}
u32 i1=i0|1u;u32 k1=ch_hi|(h<<12u)|((pair>>12u)&0xFFFu);
g_buf[i1]=raw_keys?((i1<cnt)?(k1&P1_KEY22_MASK):0x3FFFFFu):((i1<cnt)?((k1<<1u)|1u):0xFFFFFFFFu);
}
}
LOCAL_NOINLINE void ef_encode_buf_to_chunk(u32 ch){
for (u32 w=0u;w<R40_EF_HI_WORDS;w++){ wr_ef_hi64(ch,w,0ULL); }
u32 cur_w=0u;u64 acc=0ULL;
for (u32 p=0u;p<2048u;p++){
u32 i0=p<<1u;u32 k0=g_buf[i0]&P1_KEY22_MASK,k1=g_buf[i0|1u]&P1_KEY22_MASK;
wr_ef_lo24(ch,p,(k0&0xFFFu)|((k1&0xFFFu)<<12u));
u32 pos0=i0+(k0>>12u),w0=pos0>>6u;
while(cur_w<w0){ wr_ef_hi64(ch,cur_w,acc);cur_w++;acc=0ULL; }
acc|=1ULL<<(pos0&63u);
u32 pos1=(i0|1u)+(k1>>12u),w1=pos1>>6u;
while(cur_w<w1){ wr_ef_hi64(ch,cur_w,acc);cur_w++;acc=0ULL; }
acc|=1ULL<<(pos1&63u);
}
wr_ef_hi64(ch,cur_w,acc);
}
LOCAL_NOINLINE void phase1_insert_ef_core(u64 win_lo,u32 a39,u32 a38_lo26){
if(g_p1_ef_calls>=P1_CAP_EF_CALLS||g_ncores>=R40_MAX_CORES) return;
g_p1_ef_calls++;
u32 ch=(a38_lo26>>22u)&15u,key22=a38_lo26&P1_KEY22_MASK;
u32 cnt=rd_ch_cnt(ch,0u);
if(cnt>=R40_CHUNK_CORES) return;
if(cnt>0u) ef_decode_chunk_to_buf(ch,1u);
else { for (u32 i=0u;i<R40_CHUNK_CORES;i++){ g_buf[i]=0x3FFFFFu; } }
u32 dup=0u,ins=cnt;
for (u32 i=0u;i<R40_CHUNK_CORES;i++){
u32 ki=g_buf[i];
if(i<cnt){
if(ki==key22&&rd_ch_a39(ch,i)==a39) dup=1u;
if(ins==cnt&&ki>key22) ins=i;
}
}
if(dup) return;
for (u32 i=R40_CHUNK_CORES-1u;i>0u;i--){
if(i<=cnt&&i>ins){
g_buf[i]=g_buf[i-1u];
wr_ch_wlo(ch,i,rd_ch_wlo(ch,i-1u));
wr_ch_a39(ch,i,rd_ch_a39(ch,i-1u));
}
}
g_buf[ins]=key22;wr_ch_wlo(ch,ins,win_lo);wr_ch_a39(ch,ins,a39);
wr_ch_cnt(ch,(u16)(cnt+1u));g_ncores++;
ef_encode_buf_to_chunk(ch);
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
g_pre_sel.w4_ref=pp_gf_solve(0u);g_pre_sel.w5_ref=0x55555555u;u32 ring_ca=SHA256_K40_16+0x2751b1feu;u32 ring_ce=SHA256_K40_16+0xa709965eu;u32 w16_ok=0u,w16_sel=0u;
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

LOCAL_NOINLINE void emit_u32_be(u32 off,u32 v0,u32 v1){
store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);
}
LOCAL_NOINLINE void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]); }
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]); }
}
LOCAL_NOINLINE u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();
g_r40_found=1u;return 1u;
}
LOCAL_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p){
state8_t cv1=g_recon_cv1;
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
n_comp++;if(confirm_emit_if_match(w15)) return 1u;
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
/* kp=6 shared pre-filter: retain only cores with A38[31:26] == 0! */
if((A38_cv>>26u)!=0u) return 1u;
phase1_insert_ef_core(g_surv_f12.win_lo,A39_cv,A38_cv&P1_A38_MASK);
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
if(g_win_f13>=P1_CAP_F13_WIN||g_win_f12>=P1_CAP_F12_BW) return 0u;
if(mode_recon&&(g_p2s_f12_hi>=P2_SUP_RECON_F12_HI||g_p2s_r5_hi>=P2_SUP_RECON_R5_HI)) return 0u;
g_win_f13++;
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
for (u32 i12=0u;i12<n12&&i12<P1_CAP_I12&&g_win_f12<P1_CAP_F12_BW&&(!mode_recon||g_p2s_f12_hi<P2_SUP_RECON_F12_HI);i12++){
g_surv_f12.w12=rd_r11_10(128u+i12);g_surv_f12.i12=i12;
g_win_f12++;if(mode_recon) SUP_HL_INC(g_p2s_f12_lo,g_p2s_f12_hi);
if(close_f12_inner(mode_recon,A0_tgt,B0_tgt)) return 1u;
}
return 0u;
}
/* Zero-memo 1-bit streaming lazy step (exact 82 g/bit mode_f=0/1, 71 g/bit mode_f=2, 11 borrows in c11, ZERO lazy_update_p in eq13!). */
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
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_13=0u,rcbd12=0u,cr13=0u;u32 st13=lazy_step_bit_eq13(12u,st12,(w14_cur>>12u)&1u,(d13_cur>>12u)&1u,c11_12,cr12,t2^1u,wb12,0u,&c11_13,&rcbd12,&cr13);
if(!(st13&0x80u)){
u32 w13=w12|(wb12<<12u);
for (u32 wb13=0u;wb13<2u;wb13++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_14=0u,rcbd13=0u,cr14=0u;u32 st14=lazy_step_bit_eq13(13u,st13,(w14_cur>>13u)&1u,(d13_cur>>13u)&1u,c11_13,cr13,t2,wb13,0u,&c11_14,&rcbd13,&cr14);
if(!(st14&0x80u)){
u32 w14=w13|(wb13<<13u);
for (u32 p1=0u;p1<2u;p1++){
u32 p3=p1^v12_sv,p6=p_b11_sv|(p1<<1u)|(p3<<3u);
u32 rx_p=s7_rx_from_p(p6),w14_p=s7_w14_from_p(p6),d13_p=s7_d13_from_p(p6);
{ u32 wb14=(rx_p>>14u)&1u;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_15=0u,rcb14=0u,cr15=0u;u32 st15=lazy_step_bit_eq13(14u,st14,(w14_p>>14u)&1u,(d13_p>>14u)&1u,c11_14,cr14,0u,wb14,1u,&c11_15,&rcb14,&cr15);
u32 t3=rcb14;
u32 w15=w14|(wb14<<14u);
for (u32 wb15=0u;wb15<2u;wb15++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_16=0u,rcbd15=0u,cr16=0u;u32 st16=lazy_step_bit_eq13(15u,st15,(w14_p>>15u)&1u,(d13_p>>15u)&1u,c11_15,cr15,0u,wb15,0u,&c11_16,&rcbd15,&cr16);
if(!(st16&0x80u)){
u32 w16=w15|(wb15<<15u);
for (u32 wb16=0u;wb16<2u;wb16++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_17=0u,rcb16=0u,cr17=0u;u32 st17=lazy_step_bit_eq13(16u,st16,(w14_p>>16u)&1u,(d13_p>>16u)&1u,c11_16,cr16,0u,wb16,1u,&c11_17,&rcb16,&cr17);
u32 t4=rcb16^1u;
u32 w17=w16|(wb16<<16u);
for (u32 wb17=0u;wb17<2u;wb17++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_18=0u,rcbd17=0u,cr18=0u;u32 st18=lazy_step_bit_eq13(17u,st17,(w14_p>>17u)&1u,(d13_p>>17u)&1u,c11_17,cr17,t4,wb17,0u,&c11_18,&rcbd17,&cr18);
if(!(st18&0x80u)){
u32 w18=w17|(wb17<<17u);
{ u32 wb18=1u^((rx_p>>18u)&1u);
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 t5=((w18>>5u)&1u)^((w18>>3u)&1u)^t0^((rx_p>>5u)&1u);
u32 c11_19=0u,rcbd18=0u,cr19=0u;u32 st19=lazy_step_bit_eq13(18u,st18,(w14_p>>18u)&1u,(d13_p>>18u)&1u,c11_18,cr18,t5,wb18,0u,&c11_19,&rcbd18,&cr19);
if(!(st19&0x80u)){
u32 w19=w18|(wb18<<18u);
for (u32 wb19=0u;wb19<2u;wb19++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_20=0u,rcbd19=0u,cr20=0u;u32 st20=lazy_step_bit_eq13(19u,st19,(w14_p>>19u)&1u,(d13_p>>19u)&1u,c11_19,cr19,1u,wb19,0u,&c11_20,&rcbd19,&cr20);
if(!(st20&0x80u)){
u32 w20=w19|(wb19<<19u);
{ u32 wb20=((w20>>9u)&1u)^((w20>>5u)&1u)^t0;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 t6=((w20>>5u)&1u)^((w20>>1u)&1u)^t4^((rx_p>>3u)&1u)^((rx_p>>5u)&1u);
u32 c11_21=0u,rcbd20=0u,cr21=0u;u32 st21=lazy_step_bit_eq13(20u,st20,(w14_p>>20u)&1u,(d13_p>>20u)&1u,c11_20,cr20,t6^1u,wb20,0u,&c11_21,&rcbd20,&cr21);
if(!(st21&0x80u)){
u32 w21=w20|(wb20<<20u);
{ u32 wb21=((w21>>10u)&1u)^((w21>>6u)&1u)^t0;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_22=0u,rcbd21=0u,cr22=0u;u32 st22=lazy_step_bit_eq13(21u,st21,(w14_p>>21u)&1u,(d13_p>>21u)&1u,c11_21,cr21,t6^1u,wb21,0u,&c11_22,&rcbd21,&cr22);
if(!(st22&0x80u)){
u32 w22=w21|(wb21<<21u);
{ u32 wb22=((w22>>18u)&1u)^((w22>>1u)&1u)^t4;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_23=0u,rcbd22=0u,cr23=0u;u32 st23=lazy_step_bit_eq13(22u,st22,(w14_p>>22u)&1u,(d13_p>>22u)&1u,c11_22,cr22,t6^1u,wb22,0u,&c11_23,&rcbd22,&cr23);
if(!(st23&0x80u)){
u32 w23=w22|(wb22<<22u);
{ u32 wb23=((w23>>12u)&1u)^((w23>>8u)&1u)^t1;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_24=0u,rcbd23=0u,cr24=0u;u32 st24=lazy_step_bit_eq13(23u,st23,(w14_p>>23u)&1u,(d13_p>>23u)&1u,c11_23,cr23,t6^1u,wb23,0u,&c11_24,&rcbd23,&cr24);
if(!(st24&0x80u)){
u32 w24=w23|(wb23<<23u);
{ u32 wb24=((w24>>20u)&1u)^((w24>>3u)&1u)^t5;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_25=0u,rcbd24=0u,cr25=0u;u32 st25=lazy_step_bit_eq13(24u,st24,(w14_p>>24u)&1u,(d13_p>>24u)&1u,c11_24,cr24,t6,wb24,0u,&c11_25,&rcbd24,&cr25);
if(!(st25&0x80u)){
u32 w25=w24|(wb24<<24u);
for (u32 wb25=0u;wb25<2u;wb25++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_26=0u,rcbd25=0u,cr26=0u;u32 st26=lazy_step_bit_eq13(25u,st25,(w14_p>>25u)&1u,(d13_p>>25u)&1u,c11_25,cr25,0u,wb25,0u,&c11_26,&rcbd25,&cr26);
if(!(st26&0x80u)){
u32 w26=w25|(wb25<<25u);
{ u32 wb26=((w26>>22u)&1u)^((w26>>5u)&1u)^t6;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_27=0u,rcb26=0u,cr27=0u;u32 st27=lazy_step_bit_eq13(26u,st26,(w14_p>>26u)&1u,(d13_p>>26u)&1u,c11_26,cr26,0u,wb26,1u,&c11_27,&rcb26,&cr27);
u32 t7=rcb26^1u;
u32 w27=w26|(wb26<<26u);
{ u32 wb27=((w27>>16u)&1u)^((w27>>12u)&1u)^t2;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_28=0u,rcb27=0u,cr28=0u;u32 st28=lazy_step_bit_eq13(27u,st27,(w14_p>>27u)&1u,(d13_p>>27u)&1u,c11_27,cr27,0u,wb27,1u,&c11_28,&rcb27,&cr28);
u32 t8=rcb27^t7^1u;
u32 w28=w27|(wb27<<27u);
{ u32 wb28=((w28>>11u)&1u)^(w28&1u)^t7;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_29=0u,rcbd28=0u,cr29=0u;u32 st29=lazy_step_bit_eq13(28u,st28,(w14_p>>28u)&1u,(d13_p>>28u)&1u,c11_28,cr28,(t7|t8)^1u,wb28,0u,&c11_29,&rcbd28,&cr29);
if(!(st29&0x80u)){
u32 w29=w28|(wb28<<28u);
{ u32 wb29=((w29>>12u)&1u)^((w29>>1u)&1u)^t8;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_30=0u,rcbd29=0u,cr30=0u;u32 st30=lazy_step_bit_eq13(29u,st29,(w14_p>>29u)&1u,(d13_p>>29u)&1u,c11_29,cr29,(t7|t8)^1u,wb29,0u,&c11_30,&rcbd29,&cr30);
if(!(st30&0x80u)){
u32 w30=w29|(wb29<<29u);
for (u32 wb30=0u;wb30<2u;wb30++){
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_31=0u,rcbd30=0u,cr31=0u;u32 st31=lazy_step_bit_eq13(30u,st30,(w14_p>>30u)&1u,(d13_p>>30u)&1u,c11_30,cr30,(t7|t8)^1u,wb30,0u,&c11_31,&rcbd30,&cr31);
if(!(st31&0x80u)){
u32 w31=w30|(wb30<<30u);
{ u32 wb31=((w31>>20u)&1u)^((w31>>16u)&1u)^t3;
if((g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
LFSR12_TICK(g_blk_hi20_l12,g_blk_hi20_hi);
u32 c11_32=0u,rcbd31=0u,cr32=0u;u32 st32=lazy_step_bit_eq13(31u,st31,(w14_p>>31u)&1u,(d13_p>>31u)&1u,c11_31,cr31,t7|t8,wb31,0u,&c11_32,&rcbd31,&cr32);
if(!(st32&0x80u)){
u32 t9=t0|(t1<<1u)|(t2<<2u)|(t3<<3u)|(t4<<4u)|(t5<<5u)|(t6<<6u)|(t7<<7u)|(t8<<8u);
if(on_f13_root(w31|(wb31<<31u),t9,p6,mode_recon,A0_tgt,B0_tgt)) return 1u;
}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}
return 0u;
}

LOCAL_NOINLINE void lazy_hoist_outer_base(void){
u32 A15=g_eq13_ctx.i_A15,AL14=g_eq13_ctx.i_AL14,EL15=g_eq13_ctx.i_EL15;u32 EL14=g_eq13_ctx.i_EL14,ER13=g_eq13_ctx.i_ER13,AL13=g_eq13_ctx.i_AL13;
const u32 A16_M=0x2751b1feu,E16_M=0xa709965eu;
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
g_win_f13=0ULL;g_win_f12=0u;const u32 A16_M=0x2751b1feu,E16_M=0xa709965eu;
u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r;
/* Base pair p=0 supplies exact shared bits b=0..6 (w14=0x2a9c75ea, d13=0x7cfbbd80)! */
u32 KW14L_0=SHA256_K40_14+s7_w14_from_p(0u),KW14R_0=KW14L_0+g_pre_dw14;
u32 KW13RM1_0=(SHA256_K40_13+s7_d13_from_p(0u))-1u;
for (u32 sub=0u;sub<P1_WIN_SUBWINS&&g_win_f12<P1_CAP_F12_BW;sub++){
for (u32 blk=0u;blk<P1_WIN_BLOCKS&&g_win_f12<P1_CAP_F12_BW;blk++){
g_blk_hi20_l12=1u;g_blk_hi20_hi=0u;u32 nb1_l4=1u,nb1_hi=0u,nb2_l4=1u,nb2_hi=0u,nb3_l4=1u,nb3_hi=0u;
u32 nb4_l4=1u,nb4_hi=0u,nb6_l4=1u,nb6_hi=0u,nb12_l4=1u,nb12_hi=0u;u32 nlo2_l4=1u,nlo2_hi=0u,nlo1_l4=1u,nlo1_hi=0u;
for (u32 pair=0u;pair<P1_BLK_PAIRS&&g_win_f12<P1_CAP_F12_BW;pair++){
u32 c0=(pair<<8u)|(sub<<4u)|blk|(((u32)win_lo&0x1FFu)<<23u);u32 c1=(u32)(win_lo>>9u);
u32 c2=(u32)(win_lo>>41u)|((u32)win_hi<<23u);u32 c3=((u32)(win_hi>>9u))&0x7FFFFFFFu;
blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
for (u32 half=0u;half<2u&&g_win_f12<P1_CAP_F12_BW;half++){
krey32_t ks=half?krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
:krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
for (u32 idx=0u;idx<P1_KREY_OUTERS&&g_win_f12<P1_CAP_F12_BW;idx++){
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
if(stg>0u){ if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr; LFSR4_TICK(nlo2_l4,nlo2_hi); }
for (u32 ub=0u;ub<2u;ub++){
u32 rv=eq13_step_u(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brb,ub);
u32 sh=((j<<1u)|ub)<<3u;n_pk=(n_pk&~(0xFFULL<<sh))|((u64)(rv&0xFFu)<<sh);if(!(rv&0x80u)) any=1u;
}
}
s_pk=n_pk;
if(!any) goto p1_next_tr;
if(stg==0u){ if((nb1_hi&P1_CAP_B1_HI)==P1_CAP_B1_HI) goto p1_next_tr;
LFSR4_TICK(nb1_l4,nb1_hi); }
else if(stg==1u){ if((nb2_hi&P1_CAP_B2_HI)==P1_CAP_B2_HI) goto p1_next_tr;
LFSR4_TICK(nb2_l4,nb2_hi); }
else { if((nb3_hi&P1_CAP_B3_HI)==P1_CAP_B3_HI) goto p1_next_tr;
LFSR4_TICK(nb3_l4,nb3_hi); }
} else if(stg==3u){
u32 ba1m=((AR7&AR6)>>3u)&1u,ba1x=(xR7_6>>3u)&1u,ba2m=((AL7&AL6)>>3u)&1u,ba2x=(xL7_6>>3u)&1u;
u32 be1b=((ER11&ER10)>>3u)&1u,be1e=((~ER11)>>3u)&1u,be2b=((EL11&EL10)>>3u)&1u,be2e=((~EL11)>>3u)&1u;
u32 bca1=(ca1>>3u)&1u,bca2=(ca2>>3u)&1u,bce1=(ER9_b1>>3u)&1u,bce2=(EL9_b1>>3u)&1u,brh=(brhs>>3u)&1u;
for (u32 j=0u;j<8u;j++){
u32 ps=(u32)(s_pk>>(j<<3u))&0xFFu;if(ps&0x80u) continue;
if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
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
if((nb4_hi&P1_CAP_B4_HI)==P1_CAP_B4_HI) goto p1_next_tr;
LFSR4_TICK(nb4_l4,nb4_hi);
}
}
/* b=4..6 shared across all 64 pairs; streaming 1-bit lazy_step_bit_eq13 carries exact 11-bit borrow word c11! */
u32 have_t6=0u,have_t12=0u,c11_6_init=0u;
for (u32 k4=0u;k4<16u&&g_win_f12<P1_CAP_F12_BW;k4++){
u32 st4=(k4<8u)?((u32)(s4_lo>>(k4<<3u))&0xFFu):((u32)(s4_hi>>((k4-8u)<<3u))&0xFFu);if(st4&0x80u) continue;
u32 j3=k4>>1u,wb3=k4&1u,t0=(t0_m>>k4)&1u,cr4=(cr4_m>>k4)&1u;
u32 w04=(((j3>>2u)&1u)^1u)|((((j3>>1u)&1u)^1u)<<1u)|(((j3&1u)^1u)<<2u)|(wb3<<3u);
for (u32 wb4=0u;wb4<2u&&g_win_f12<P1_CAP_F12_BW;wb4++){
u32 sr4=((brhs>>4u)&1u)+(t0^1u)+cr4;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st5=eq13_step_u(st4,((AR7&AR6)>>4u)&1u,(xR7_6>>4u)&1u,((AL7&AL6)>>4u)&1u,(xL7_6>>4u)&1u,
((ER11&ER10)>>4u)&1u,((~ER11)>>4u)&1u,((EL11&EL10)>>4u)&1u,((~EL11)>>4u)&1u,
(ca1>>4u)&1u,(ca2>>4u)&1u,(ER9_b1>>4u)&1u,(EL9_b1>>4u)&1u,sr4&1u,wb4^1u);
if(st5&0x80u) continue;
u32 cr5=sr4>>1u;
for (u32 wb5=0u;wb5<2u&&g_win_f12<P1_CAP_F12_BW;wb5++){
u32 sr5=((brhs>>5u)&1u)+t0+cr5;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st6=eq13_step_u(st5,((AR7&AR6)>>5u)&1u,(xR7_6>>5u)&1u,((AL7&AL6)>>5u)&1u,(xL7_6>>5u)&1u,
((ER11&ER10)>>5u)&1u,((~ER11)>>5u)&1u,((EL11&EL10)>>5u)&1u,((~EL11)>>5u)&1u,
(ca1>>5u)&1u,(ca2>>5u)&1u,(ER9_b1>>5u)&1u,(EL9_b1>>5u)&1u,sr5&1u,wb5^1u);
if(st6&0x80u) continue;
u32 cr6=sr5>>1u,w06=w04|(wb4<<4u)|(wb5<<5u);
if(!have_t6){
if((nb6_hi&P1_CAP_B6_HI)==P1_CAP_B6_HI) goto p1_next_tr;
LFSR4_TICK(nb6_l4,nb6_hi);
g_eq13_ctx.i_A15=A15;g_eq13_ctx.i_AL14=AL14;g_eq13_ctx.i_EL15=EL15;g_eq13_ctx.i_EL14=EL14;g_eq13_ctx.i_ER13=ER13;g_eq13_ctx.i_AL13=AL13;
g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=(u32)win_hi;g_eq13_ctx.d_mode=mode_recon;g_eq13_ctx.d_A0=A0_tgt;g_eq13_ctx.d_B0=B0_tgt;
lazy_hoist_outer_base();c11_6_init=lazy_c11_init_lo6();have_t6=1u;
}
for (u32 wb6=0u;wb6<2u&&g_win_f12<P1_CAP_F12_BW;wb6++){
u32 c11_7=0u,rcb6=0u,cr7=0u;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st7=lazy_step_bit_eq13(6u,st6,1u,0u,c11_6_init,cr6,0u,wb6,1u,&c11_7,&rcb6,&cr7);
u32 t1=rcb6^1u,w07=w06|(wb6<<6u);
for (u32 v7=0u;v7<2u&&g_win_f12<P1_CAP_F12_BW;v7++){
u32 c11_8=0u,rcbd7=0u,cr8=0u,wb7=v7^1u;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st8=lazy_step_bit_eq13(7u,st7,1u,1u,c11_7,cr7,t1,wb7,0u,&c11_8,&rcbd7,&cr8);
if(st8&0x80u) continue;
u32 w08=w07|(wb7<<7u);
for (u32 wb8=0u;wb8<2u&&g_win_f12<P1_CAP_F12_BW;wb8++){
u32 c11_9=0u,rcbd8=0u,cr9=0u;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st9=lazy_step_bit_eq13(8u,st8,1u,v7^1u,c11_8,cr8,1u,wb8,0u,&c11_9,&rcbd8,&cr9);
if(st9&0x80u) continue;
u32 w09=w08|(wb8<<8u);
for (u32 p4=0u;p4<2u&&g_win_f12<P1_CAP_F12_BW;p4++){
for (u32 p0=0u;p0<2u&&g_win_f12<P1_CAP_F12_BW;p0++){
u32 c11_10=0u,rcbd9=0u,cr10=0u;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st10=lazy_step_bit_eq13(9u,st9,p4,v7,c11_9,cr9,1u,p0,0u,&c11_10,&rcbd9,&cr10);
if(st10&0x80u) continue;
u32 c11_11=0u,rcb10=0u,cr11=0u;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st11=lazy_step_bit_eq13(10u,st10,1u,p0^1u,c11_10,cr10,0u,p0,1u,&c11_11,&rcb10,&cr11);
u32 t2=rcb10^1u;
for (u32 p2=0u;p2<2u&&g_win_f12<P1_CAP_F12_BW;p2++){
u32 c11_12=0u,rcbd11=0u,cr12=0u,p5=p2^v7,p_b11=p0|(p2<<2u)|(p4<<4u)|(p5<<5u);
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st12=lazy_step_bit_eq13(11u,st11,p2,p0^1u,c11_11,cr11,t2^1u,p0,0u,&c11_12,&rcbd11,&cr12);
if(st12&0x80u) continue;
if(!have_t12){
if((nb12_hi&P1_CAP_B12_HI)==P1_CAP_B12_HI) goto p1_next_tr;
LFSR4_TICK(nb12_l4,nb12_hi);
have_t12=1u;
}
u32 wlo12=w09|(p0<<9u)|(p0<<10u)|(p0<<11u),t12=t0|(t1<<1u)|(t2<<2u);
for (u32 v12=0u;v12<2u&&g_win_f12<P1_CAP_F12_BW;v12++){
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
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0,state8_t cv1,u32 ch,u32 ci){
if(ci>=R40_CHUNK_CORES) return 0u;
u64 win_lo=rd_ch_wlo(ch,ci);
g_recon_b0=b0;g_recon_cv1=cv1;g_recon_tmp.ok=0u;
return phase1_run_window(0ULL,win_lo,1u,cv1.w[0],cv1.w[1]);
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
g_macro_a32_pair++;
if(rd_ch_a39(ch,ci)==d_a39&&g_p2s_g1_hi<P2_SUP_RECON_G1_HI){
SUP_G1_INC(g_p2s_g1_lo,g_p2s_g1_hi);
if(reconstruct_and_confirm_core(b0,cv1,ch,ci)) return 1u;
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
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch(u32 ch,u32 k26){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
if((k26>>22u)!=ch) return c2;
u32 want_h=(k26>>12u)&0x3FFu,want_lo=k26&0xFFFu;
u32 cnt=rd_ch_cnt(ch,0u);
u32 h_cur=0u,i_cur=0u,ci_lo=0u,ci_hi=0u,have_lo=0u;
for (u32 w=0u;w<R40_EF_HI_WORDS;w++){
u64 bm=rd_ef_hi64(ch,w);
u32 ones=popcnt64_ef(bm),zeros=64u-ones;
if(want_h>=h_cur&&want_h<=h_cur+zeros){
u32 hw=h_cur,iw=i_cur;u64 t=bm;
for (u32 b=0u;b<64u;b++){
if(t&1ULL){ if(hw==want_h){ if(!have_lo){ ci_lo=iw;have_lo=1u;} ci_hi=iw+1u; } iw++; }
else { hw++; }
t>>=1u;
}
}
i_cur+=ones;h_cur+=zeros;
}
if(!have_lo) return c2;
for (u32 p=0u;p<2048u;p++){
u32 i0=p<<1u,i1=i0|1u;
if((i0>=ci_lo&&i0<ci_hi)||(i1>=ci_lo&&i1<ci_hi)){
u32 pair=rd_ef_lo24(ch,p);
if(i0<cnt&&i0>=ci_lo&&i0<ci_hi&&(pair&0xFFFu)==want_lo){
if(!c2.fc0){ c2.fc0=1u;c2.ci0=i0; } else if(!c2.fc1){ c2.fc1=1u;c2.ci1=i0; }
}
if(i1<cnt&&i1>=ci_lo&&i1<ci_hi&&((pair>>12u)&0xFFFu)==want_lo){
if(!c2.fc0){ c2.fc0=1u;c2.ci0=i1; } else if(!c2.fc1){ c2.fc1=1u;c2.ci1=i1; }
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
LOCAL_NOINLINE void oddeven_sort_2048_draws_asc(void){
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
LOCAL_NOINLINE void oddeven_merge_4096_1280_asc(void){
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
LOCAL_NOINLINE void save_draw_1280(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_draw_k[i]=g_buf[i];g_draw_k[i+1u]=g_buf[i+1u];g_draw_k[i+2u]=g_buf[i+2u];g_draw_k[i+3u]=g_buf[i+3u];
g_draw_k[i+4u]=g_buf[i+4u];g_draw_k[i+5u]=g_buf[i+5u];g_draw_k[i+6u]=g_buf[i+6u];g_draw_k[i+7u]=g_buf[i+7u];
}
}
LOCAL_NOINLINE void copy_draw_1280(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_buf[4096u+i]=g_draw_k[i];g_buf[4097u+i]=g_draw_k[i+1u];g_buf[4098u+i]=g_draw_k[i+2u];g_buf[4099u+i]=g_draw_k[i+3u];
g_buf[4100u+i]=g_draw_k[i+4u];g_buf[4101u+i]=g_draw_k[i+5u];g_buf[4102u+i]=g_draw_k[i+6u];g_buf[4103u+i]=g_draw_k[i+7u];
}
}
LOCAL_NOINLINE void copy_sub_256(u32 sb){
u32 base=sb<<8u;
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
for (;p<5312u;p+=64u){
u64 hm=adj_m8(p)|(adj_m8(p+8u)<<8u)|(adj_m8(p+16u)<<16u)|(adj_m8(p+24u)<<24u)|(adj_m8(p+32u)<<32u)|(adj_m8(p+40u)<<40u)|(adj_m8(p+48u)<<48u)|(adj_m8(p+56u)<<56u);
if(start_q>p) hm&=(~0ULL<<(start_q-p));
if(hm){ r.q=p+ctz64_c(hm);r.k25=g_buf[r.q]>>1u;return r;}
}
if(start_q<5375u){
u64 hm=adj_m8(5312u)|(adj_m8(5320u)<<8u)|(adj_m8(5328u)<<16u)|(adj_m8(5336u)<<24u)|(adj_m8(5344u)<<32u)|(adj_m8(5352u)<<40u)|(adj_m8(5360u)<<48u)|(ADJ_OR(5368u)<<56u)|(ADJ_OR(5369u)<<57u)|(ADJ_OR(5370u)<<58u)|(ADJ_OR(5371u)<<59u)|(ADJ_OR(5372u)<<60u)|(ADJ_OR(5373u)<<61u)|(ADJ_OR(5374u)<<62u);
if(start_q>5312u) hm&=(~0ULL<<(start_q-5312u));
if(hm){ r.q=5312u+ctz64_c(hm);r.k25=g_buf[r.q]>>1u;return r;}
}
return r;
}
#undef ADJ_OR
LOCAL_NOINLINE void copy_chunk_cores(u32 ch){ ef_decode_chunk_to_buf(ch,0u); }
LOCAL_NOINLINE u32 run_chunk_ch(blk16_t b0,u32 ch){
copy_chunk_cores(ch);
copy_draw_1280();oddeven_merge_4096_1280_asc();u32 q=0u;
while(g_macro_a32_hit<R40_CAP_A32_HIT){
a32_hit_t ht=find_next_a32_hit(q);q=ht.q;if(q>=R40_MRG_ACTIVE) break;
g_macro_a32_hit++;u32 k25=ht.k25;a32_draw3_t d3=a32_find_draws(k25);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch(ch,k25);if(a32_verify_pair(b0,ch,d3,c2)) return 1u; }
q++;
}
return 0u;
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
if(_hi8<10u&&r38_cnt<R40_CAP_R38_SUB){\
r38_cnt++;u32 a38_full=(h+SHA256_K40_38)+w38+_s1e+_che+_s0a+_mja;\
if((a38_full>>26u)==0u&&sub_cnt<R40_SUB_CAP&&batch_cnt<R40_WIN_CHUNK_D){ g_sub_k[sub_cnt]=a38_full<<1u;g_sub_bi[sub_cnt]=(u16)_bi;sub_cnt++;batch_cnt++; }\
}\
} while(0)
for (u32 ql=0u;ql<8u;ql+=2u){ A3A_ONE_LANE(ql);A3A_ONE_LANE(ql|1u); }
#undef A3A_ONE_LANE
}
}
copy_sub_256(sb);
}
#undef R40_RND_MAJ
oddeven_sort_2048_draws_asc();
save_draw_1280();
if(run_chunk_ch(sw.b0,0u)) return 1u;
if(run_chunk_ch(sw.b0,1u)) return 1u;
if(run_chunk_ch(sw.b0,2u)) return 1u;
if(run_chunk_ch(sw.b0,3u)) return 1u;
if(run_chunk_ch(sw.b0,4u)) return 1u;
if(run_chunk_ch(sw.b0,5u)) return 1u;
if(run_chunk_ch(sw.b0,6u)) return 1u;
if(run_chunk_ch(sw.b0,7u)) return 1u;
if(run_chunk_ch(sw.b0,8u)) return 1u;
if(run_chunk_ch(sw.b0,9u)) return 1u;
if(run_chunk_ch(sw.b0,10u)) return 1u;
if(run_chunk_ch(sw.b0,11u)) return 1u;
if(run_chunk_ch(sw.b0,12u)) return 1u;
if(run_chunk_ch(sw.b0,13u)) return 1u;
if(run_chunk_ch(sw.b0,14u)) return 1u;
if(run_chunk_ch(sw.b0,15u)) return 1u;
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
g_p2s_g1_lo=0ULL;g_p2s_g1_hi=0ULL;
}
g_macro_a32_hit=0ULL;g_macro_a32_pair=0ULL;
for (u64 sw=0ULL;sw<R40_K_MACRO;sw++){ if(run_subwindow_p2(mi_hi,mi_lo,sw)) return 1u; }
u64 nlo=mi_lo+1ULL;if(nlo<mi_lo) mi_hi++;mi_lo=nlo;
}
return 0u;
}
u32 r40_s7_65536_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
g_coin0=coin0;g_coin1=coin1;g_coin2=coin2;g_coin3=coin3;
g_coin4=coin4;g_coin5=coin5;g_coin6=coin6;g_coin7=coin7;
g_r40_found=0u;g_ncores=0u;g_p1_ef_calls=0u;for (u32 _c=0u;_c<R40_CORE_CHUNKS;_c++){ g_ch_cnt[_c]=0u; }
if(!preprocess_select_path_and_witness()||!bind_preproc_sel()) return 0u;
phase1_collect_routeB_cores();
if(g_ncores==0u) return 0u;
return phase2_online_p2();
}
```
