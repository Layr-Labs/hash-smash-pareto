# SHA-256 `R=42` (`dW[7]==0`, `d16=0x05fe0000`, `M#5` + `v3.5.1` `b10:K16:t21`, `adv=0`, `4,608 x DEN=2^43/core`) Proof & Gate Ledger

- **Exact claim (`collision-gates-v3`, `mem=20`, `nonuniform_advice_log2_bytes=0`):** `B_TOT = 7621337967314318870163663959406325789426` | `D_42 = 64853` | `N_42 = 72913` | **`time_log2 = 116.500354301095`** | `preprocessing_log2 = 115.140075527265` | `onl_log2 = 115.788400917517` | `success_probability = 0.39`.
- **Standalone C99 (`r42_dw7z_05fe_1f38115e_b64_m127_min.c`):** `236308` B, SHA-256 `54a39f2ff39b89165c9a3852dbc56880f5a6a398cd6aeaf8b21e86e00a7a36e5`, freestanding `-Os`: `dec=780111` (spare `268465` B), `-O2`: `dec=822927` (spare `225649` B), `nm -u` empty.
- **Verified `v3.5.1` complete accounting (all P0-1..4, P1-1..6, P2-1..2 + `turboshake128_block_1344=84142 g/call` + non-circular `H4` framing):** `_d3_run_f13_flat` strictly capped by 15th `LFSR-7` (`P1_SUB_CAP_D3_STEP=350e12`, `70.19` steps/o) + `f13_leaf_v13` sets `g_p1_dfs_go=0`; `DC-2` bills `lfsr7` 7-bit wb (`38 g`), `q_cap` `4*dc` (`75`), `aex_g`/`adv_lo` `+4` XOR, `b10_cache_ins` `wb16` (`819`), `q_hi_inc54` `ucmp64` (`832`), `b16_lfsr4` `dc` (`19`), `_alm27` (`4`); `DC-3` `b4_dl_7d00=340`; `DC-8` `O=62` enforced cap, `sg_pre=772`, `hit_nz=319`, `s0=70`, `s4a=147`, `s4b=107`, `s4c=1593`; `DC-9` real `CAP_S3+126`/`S4A`/`S4B` & `37/34/31`-bit inc+ucmp+wb; `DC-10` `dw7z_pack_vsh64`; `DC-11` `ucmp64=253` & `11*STOP`; `DC-13` all 31 P0 + all 9 P2 lane/mask-merge rows (incl. `p2_mem_r32_ab2`/`g_pp_d13` & `p2_mem_w8_ab6` init) + P1 contiguous write deficits & P0 extras; `aligned(32)` on `st8`/`hit`/`S6`/`WL`/`WR`/`L`/`R`/`ML`/`MR`.

## 1. 4,608-Core `DEN=2^43/core` Panel (`M#5` `adv=0` Independent Ring) & Global Cap Composition

- **Independence from ring selection (`F-PANEL-SELECTION-DEPENDENCE`):** Ring `(RING_CA=0xfd249417, RING_CE=0x0bfe833a) -> (A_TOP=0xcf46aefd, E_TOP=0xde209e20)` was derived uniformly (`nonuniform_advice_log2_bytes=0`) from SHA-256 `IV`/`K` via coupled-move `pp_optimize_ring()` without touching any panel; all `4,608` cores (`i=0..4607`, `DEN=2^43/core`, `D1=3*2^41`, `D0=2^41`, `OUT_PC=8388608`, `e1=115217080`, `e0=17889276`, `tot_hits=133106356`, `bad0=0`, `mean_R2=19.7670`, `CV=2.69%`, `Fano=20.85`, `min=26298` at `i=3824`, `min/mean=0.9104`, `max=31640`) are strictly independent of ring selection (`ANOVA_F=0.2321`, `TOST90=0.00329b`).
- **Canonical H3 bounds (`M=127`, `lam=123.38`, `R42_G_MACRO=3338434490161432826478592`):** `min5=0.395000` | `p_os99_4608=0.395790` | `p_os99_strat=0.395869` | `bonf10_os_1f=0.395593` | `bonf10_beta16_1f=0.421882` | `Beta99=0.422237` | `DKW=0.413174` | `EmpBern=0.422358` | `Hoeff=0.398078` | `CS=0.425129` | `cohorts=[0.395462, 0.397996, 0.395]` (ALL 11 bounds `>= 0.395 > 0.39`).
- **Phase-1 `2CELL` yield & branching (`H4`, `lam=123.38`, `M=127`):** Phase-1 flattened `2CELL` `dfs_dw7z_05fe_1f38115e_flat` enforces `b13f == b12f, b16f = 0, b17f = 1` and collects `K = min(N, 127)` cores across `P1_G_WIN=356480054` windows with declared Poisson mean `lam = 123.38` (`P(K = 127) = 0.384122`, `E[K] = 120.5078`) under `H1`. Execution caps (`P1_SUB_CAP_*`, `P1_CAP_F14..F7`) are program-enforced upper-bound loop limits, NOT event probabilities. `experiments/verify_r42_05fe_consistency.py` verifies `p=6` `IV->S6` back-solve, non-tautological `2CELL` parity + negative control, and calibrates intermediate `eq17/b16/q` DFS behavior across `128` seed-derived outers (zero preset Poisson draw; enters no gate bound).
- **Phase-2 cap & overflow composition (`H7`, assumption-free union bound):** `B=64 C=4 O=62 slots=318 M=127 ab=7`. All 10 macro caps (`S1..W16`) reset per macro; by the **assumption-free union bound** `P(col and no cap-abort) >= P(col uncapped) - sum_{i=1}^{GM} sum_{j=1}^{10} P(cap_j at macro i)` (**zero independence assumption** between cap-abort events and collision events), exact per-core Poisson/Chernoff KL tails yield `worst ln(GM * P_j) = -2680.45` (even under worst-case 127-core correlation), so `10 * exp(-2680.45) << 8e-5`. Bucket overflow (`OVF_MULT=3.910317e-21` per draw) drops only the single overflowing `w15` draw.
- **Uniform constant derivation (`F-cost-001`):** `preprocess_derive_05fe_constants()` discovers `d16/d15/d14/d12/w17/fv6/ring/s0inv/witnesses` at startup from SHA-256 `IV`/`K` with exact billed `M#5` `P0` rows (`DC-0`, `P0-MEM`).
- **Panel SHA-256 reconciliation:** Source CSV SHA-256 = `f55f457a5983783288e7ed42734604e6f4927542f6bb2e55fedf964dc3f9a437`; decoded lossless `(s1,s0,e1,e0)` columnar binary SHA-256 (verified at runtime by `experiments/verify_r42_05fe_h6_panel.py`) = `a82f2c81ef55bf56d87fa595e63378833303b8d01a7bdbbe3aeb649fce24e83e`.

## 2. Exhibited 2-Input Circuit Basis (`collision-gates-v3`) & Alignment
- `AND2=XOR2=OR2=1`, `NOT=const=shift=wire=fanout=0`; `MUX2(s,t,f)=f^(s&(t^f))=3` g/bit; `dc=3` g/bit; `wb=3` g/bit; `frame(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` (all 33 `LOCAL_NOINLINE` functions audited in `Table UF-1` with 64-bit pointer `W_a`; `compress42_reg K_f=3` billed at `6921` g/call).

### Table AB-1: Addressed-Memory Domain, Base `32B` Alignment & Packed-Word Lane-Select/Mask-Merge (`DC-13`)
| Category (`id`) | Phase | Array(s) | `(op, w, ab)` | M=`2^ab` | Cap Formula (`g`) | Unit Cap | Index-to-Word / Lane Circuit |
|---|---|---|---|---:|---|---:|---|
| `p0_mem_r_ht_k` | P0 | `g_pp_ht_k[32768]` | `(read,32,ab=15)` | 32768 | `3*32*(32768-1)=3145632` | 3145632 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_ht_k` | P0 | `g_pp_ht_k[32768]` | `(write,32,ab=15)` | 32768 | `2*(32768-1)+3*32*32768=3211262` | 3211262 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_ht_c` | P0 | `g_pp_ht_c[32768]` | `(read,16,ab=15)` | 32768 | `3*16*(32768-1)=1572816` | 1572816 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_ht_c` | P0 | `g_pp_ht_c[32768]` | `(write,16,ab=15)` | 32768 | `2*(32768-1)+3*16*32768=1638398` | 1638398 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_ht_ab` | P0 | `g_pp_ht_ab[32768]` | `(read,32,ab=15)` | 32768 | `3*32*(32768-1)=3145632` | 3145632 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_ht_ab` | P0 | `g_pp_ht_ab[32768]` | `(write,32,ab=15)` | 32768 | `2*(32768-1)+3*32*32768=3211262` | 3211262 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_x3_k` | P0 | `g_pp_x3_k[512]` | `(read,32,ab=9)` | 512 | `3*32*(512-1)=49056` | 49056 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_x3_k` | P0 | `g_pp_x3_k[512]` | `(write,32,ab=9)` | 512 | `2*(512-1)+3*32*512=50174` | 50174 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_x3_v` | P0 | `g_pp_x3_v[512]` | `(read,16,ab=9)` | 512 | `3*16*(512-1)=24528` | 24528 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_x3_v` | P0 | `g_pp_x3_v[512]` | `(write,16,ab=9)` | 512 | `2*(512-1)+3*16*512=25598` | 25598 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_y3_k` | P0 | `g_pp_y3_k[256]` | `(read,32,ab=8)` | 256 | `3*32*(256-1)=24480` | 24480 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_y3_k` | P0 | `g_pp_y3_k[256]` | `(write,32,ab=8)` | 256 | `2*(256-1)+3*32*256=25086` | 25086 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_y3_v` | P0 | `g_pp_y3_v[256]` | `(read,16,ab=8)` | 256 | `3*16*(256-1)=12240` | 12240 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_y3_v` | P0 | `g_pp_y3_v[256]` | `(write,16,ab=8)` | 256 | `2*(256-1)+3*16*256=12798` | 12798 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_x3` | P0 | `g_pp_x3[256]` | `(read,32,ab=8)` | 256 | `3*32*(256-1)=24480` | 24480 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_x3` | P0 | `g_pp_x3[256]` | `(write,32,ab=8)` | 256 | `2*(256-1)+3*32*256=25086` | 25086 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_y3` | P0 | `g_pp_y3[128]` | `(read,32,ab=7)` | 128 | `3*32*(128-1)=12192` | 12192 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_y3` | P0 | `g_pp_y3[128]` | `(write,32,ab=7)` | 128 | `2*(128-1)+3*32*128=12542` | 12542 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r_img` | P0 | `g_pp_img[8]` | `(read,32,ab=3)` | 8 | `3*32*(8-1)=672` | 672 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w_img` | P0 | `g_pp_img[8]` | `(write,32,ab=3)` | 8 | `2*(8-1)+3*32*8=782` | 782 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r32_ab5` | P0 | `piv[32],d0/d1[32],aug[32]` | `(read,32,ab=5)` | 32 | `3*32*(32-1)=2976` | 2976 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w32_ab5` | P0 | `piv[32],d0/d1[32],aug[32],s0inv` | `(write,32,ab=5)` | 32 | `2*(32-1)+3*32*32=3134` | 3134 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r8_ab5` | P0 | `rhs[32]` | `(read,8,ab=5)` | 32 | `3*8*(32-1)=744` | 744 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w8_ab5` | P0 | `rhs[32]` | `(write,8,ab=5)` | 32 | `2*(32-1)+3*8*32=830` | 830 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r32_ab4` | P0 | `t_*[16]` | `(read,32,ab=4)` | 16 | `3*32*(16-1)=1440` | 1440 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w32_ab4` | P0 | `t_*[16]` | `(write,32,ab=4)` | 16 | `2*(16-1)+3*32*16=1566` | 1566 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r32_ab2` | P0 | `g_pp_d13/w18[4]` | `(read,32,ab=2)` | 4 | `3*32*(4-1)=288` | 288 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w32_ab2` | P0 | `g_pp_d13/w18[4]` | `(write,32,ab=2)` | 4 | `2*(4-1)+3*32*4=390` | 390 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_r32_ab6` | P0 | `stk_zv/zm/uv/um[64]` | `(read,32,ab=6)` | 64 | `3*32*(64-1)=6048` | 6048 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w32_ab6` | P0 | `stk_zv/zm/uv/um[64]` | `(write,32,ab=6)` | 64 | `2*(64-1)+3*32*64=6270` | 6270 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p0_mem_w32_ab3` | P0 | `g_pp_w14_t[8]` | `(write,32,ab=3)` | 8 | `2*(8-1)+3*32*8=782` | 782 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |
| `p2_mem_r8_ab7` | P2 | `cnt=48066382` | `(read,8,ab=7)` | 128 | `3*8*(128-1)=3048` | 3048 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w8_ab9` | P2 | `cnt=127` | `(write,8,ab=9)` | 512 | `2*(512-1)+3*8*512=13310` | 13310 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w32_ab9` | P2 | `cnt=635` | `(write,32,ab=9)` | 512 | `2*(512-1)+3*32*512=50174` | 50174 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_r8_ab6` | P2 | `cnt=127` | `(read,8,ab=6)` | 64 | `3*8*(64-1)=1512` | 1512 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w8_ab6` | P2 | `cnt=191` (`127+64 cnt init`) | `(write,8,ab=6)` | 64 | `2*(64-1)+3*8*64=1662` | 1662 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_r64_ab3` | P2 | `cnt=240329340` (`5*W7(hit[hw])+5*127(BKT_LV..FAM[kw])`) | `(read,64,ab=3)` | 8 | `3*64*(8-1)=1344` | 1344 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w64_ab3` | P2 | `cnt=660` | `(write,64,ab=3)` | 8 | `2*(8-1)+3*64*8=1550` | 1550 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w8_ab7` | P2 | `cnt=768` | `(write,8,ab=7)` | 128 | `2*(128-1)+3*8*128=3326` | 3326 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_r32_ab2` | P2 | `g_pp_d13[4]` (`confirm_full_r42`) | `(read,32,ab=2)` | 4 | `3*32*(4-1)=288` | 288 | base-32B; word-idx+lane_sel+mask_merge in DC-13 |



### Table AB-1b: Phase-1 Array Domains (18/18 Exact 1-to-1 Match to `DC-6` Hard-Capped Rows; Zero Double-Count; `w256_u1_t` billed at `w=8,ab=7`)
| `DC-6` Array Row | Stage | Array(s) | `(op, w, ab)` | M=`2^ab` | `r_g`/`w_g` |
|---|---|---|---|---:|---:|
| `d5_g_r13_buf` | D5 | `g_r13_buf[4096]` | `(r/w,32,ab=12)` | 4096 | 393120/401406 |
| `d6_g_r12_buf` | D6 | `g_r12_buf[32]` | `(r/w,32,ab=5)` | 32 | 2976/3134 |
| `d56_g_ext_reach` | D5/D6 | `g_ext_reach[32]` | `(r/w,64,ab=5)` | 32 | 5952/6206 |
| `d56_g_ext_valid` | D5/D6 | `g_ext_valid[32]` | `(r/w,64,ab=5)` | 32 | 5952/6206 |
| `d56_g_ext_stk_su` | D5/D6 | `g_ext_stk_su[32]` | `(r/w,8,ab=5)` | 32 | 744/830 |
| `d7_rch_dp_val_stk_u8` | D7 | `dp/val/stk_s/stk_w[33]` | `(r/w,8,ab=6)` | 64 | 1512/1662 |
| `d7_rch_stk_a_u32` | D7 | `stk_a[33]` | `(r/w,32,ab=6)` | 64 | 6048/6270 |
| `d8_g_s3_dp_u8` | D8 | `g_s3_dp[128]` (`w256_u1_t`) | `(r/w,8,ab=7)` | 128 | 3048/3326 |
| `d8_g_s3_valid_u8` | D8 | `g_s3_valid[128]` (`w256_u1_t`) | `(r/w,8,ab=7)` | 128 | 3048/3326 |
| `d8_g_s3_aux5_u8` | D8 | `g_s3_dw_hi/k_lo/chd/s0L_b/s0R_b[16]` | `(r/w,8,ab=4)` | 16 | 360/414 |
| `d8_g_s3_stk_st_u_u8` | D8 | `g_s3_stk_st/u[64]` | `(r/w,8,ab=6)` | 64 | 1512/1662 |
| `d8_g_s3_stk_acc_u32` | D8 | `g_s3_stk_acc[64]` | `(r/w,32,ab=6)` | 64 | 6048/6270 |
| `d8_g_s3_w9_w8_u32` | D8 | `g_s3_w9/w8/union[16]` | `(r/w,32,ab=4)` | 16 | 1440/1566 |
| `d58_g_pp_d13_imj_u32` | D5/D8 | `g_pp_d13/w18/imj0/imj1[4],w14_t[8]` | `(read,32,ab=4)` | 16 | 1440/1566 |
| `d5_g_pp_wf_wit_u32` | D5 | `g_pp_wf_wit[32]` | `(read,32,ab=5)` | 32 | 2976/3134 |
| `d8_g_c_KEY_u64` | D8 | `g_c_KEY[128]` | `(r/w,64,ab=7)` | 128 | 24384/24830 |
| `d8_g_c_36x_u32` | D8 | `g_c_*[128]` (36 arrays) | `(write,32,ab=7)` | 128 | 12192/12542 |
| `d8_g_c_B01_D13_u8` | D8 | `g_c_B01/D13_ID[128]` | `(write,8,ab=7)` | 128 | 3048/3326 |

## 3. Direct Gate Component Decompositions (Check #12 Exhibited Primitive Tables)
### DC-0: `offline_preprocessing_path_const_gen` (`1` call, zero-ordinal uniform bounded search & derivation `preprocess_derive_05fe_constants`, exact formula-verified primitive rows incl. `pp_optimize_ring` 64-bit compares/selects, `varshift`, `pp_popcnt32`, and `P0` frames)
| Row | Exhibited Primitive / Loop-Cap Lowering (`xor32/and32/or32=32, eq32=63, ucmp32=125, add32/sub32=154, mux32=96, vsh32=489, eq64=127, ucmp64=253, add64=314, mux64=192, vsh64=1163, mul64=24256, popcnt_swar=930, dc=3, frame_1=3`) | Gates |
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
| `P0_frames_misc` | `258*2700+3+4*294+32*294+16*1024+(388+560)*mul64(24256)+388*u32_urem(12063)` | 28398703 |
| `P0_pp_sm64` | `146808*(3*add64(314)+3*xor64(64)+2*mul64(24256))` | 7288429968 |
| `P0_v35_local_closure` | `ring_score_alu+2*unpack0+36*mul32(4170218000)+best_w17(65536*262144*512)+w_ref(4096*1024)+prop0_32x32(31*258*16384*1024*505)+f14_vsh32(6*2048*31*32*32*489)` | 76754019449360 |
| **DC-0 Total** | `sum(DC-0 primitive rows)` | 108740872481074 |

- **Eliminated hardcoded constants (`F-cost-001` audit):** `0x05fe0000`, `0x1f38115e`, `0x03c180`, `0x7eabc180`, `0x7eac3e80`, `0x7d00`, `0x00084090`, `0x40080000`, `0x415c4090`, `0x8aa3ab20`, `0x8482c386`, `0xffe05000`, `0xffdfd000`, `0x12244cb6`, `0x80000200`, `0x42110048`, `0x00105415`, `rows[32]` (`r42_v10_s0_inv`), and dead `bool_pack_mid/cx/shr12_keep_x/adv_q` are all removed/derived at startup. `(RING_CA,RING_CE,A_TOP,E_TOP)` are derived by `pp_optimize_ring()` with zero target ring literals; the 5 `F_14` affine free-bit masks in `_d3_run_f13_flat` and 4 `r=17..18` state-pack fixed-1 bits in `bool_unpack_r42_outer_0..9` are structural basis/packing masks. Diagnostic/KAT scripts under `experiments/` enter no bound.

### DC-1: `p1_d01_ts128_eval_outer` (`WIN_OUT=10880332376531731291832320` * `D01_GO=28107` g/outer, exact C primitives incl. `turboshake128_block_1344` 4-limb ctr+wb64+`K_f=3, uf=9`)
| Sub-term | Primitive Formula | Gates/o | Total/`P1_G_WIN` |
|---|---|---:|---:|
| `ts128_12r_div10` | `ceil((12*(50*xor64(64)+25*(and64(64)+xor64(64))+xor64(64))+4*add64(314)+3*eq64(127)+2*and64(64)+4*wb64(192)+21*wb64(192))/10)` | 8414 | 91547116616137987089477140480 |
| `eval_outer_S0_S1_CH` | `15*S0(96)+7*S1(96)+4*CH(96)` | 2496 | 27157309611823201304413470720 |
| `eval_outer_add_sub` | `(64*sub32+15*add32)*154` | 12166 | 132370123692885042896432005120 |
| `eval_outer_bitwise` | `(41*xor32+20*and32+10*or32)*32` | 2272 | 24720115159480093495043031040 |
| `unpack_0..9_1b_ops` | `42*and1+40*or1 (bool_unpack_r42_outer_0..9)` | 82 | 892187254875601965930250240 |
| `unpack_10way_add_mux` | `15*add32(154)+10*mux(36)+2*frame_1(3)+ceil(uframe(3,0,0)(9)/10)(1)` | 2677 | 29126649771975444668235120640 |
| **DC-1 Total** (`P1_G_WIN`) | `WIN_OUT * sum(6 prim rows above)` | 28107 | 305813502107177371419531018240 |

### DC-2: `p1_bool_dfsl_flat_2cell` (100% hard-capped `v3.5` `b10:K16:t21` scalar cache + 14 `LFSR-7` w/ 7-bit wb + `ucmp64=253` + 54-bit `q_hi` + ALL `go`/`dc`/XOR/`_alm27` terms)
| Hard-Capped Counter / Term | Hard Cap / Window (`P1_N_SUB*127*CAP` or `P1_N_SUB*CAP`) | Formula | Gates/unit | Total / Win |
|---|---:|---|---:|---:|
| `q_cap` | 3220578383453392582641451008 | `P1_N_SUB*127*P1_SUB_CAP_Q (+4*dc)` | 75 | 241543378759004443698108825600 |
| `p15_cap` | 859546257746008816459186176 | `P1_N_SUB*127*P1_SUB_CAP_P15` | 52 | 44696405402792458455877681152 |
| `p16_cap` | 10075187780668385100382076928 | `P1_N_SUB*127*P1_SUB_CAP_P16` | 60 | 604511266840103106022924615680 |
| `ex1_cap` | 6027704136598579994668564480 | `P1_N_SUB*127*P1_SUB_CAP_EX1` | 47 | 283302094420133259749422530560 |
| `adv_hi_cap` | 8508419918447815382041362432 | `P1_N_SUB*127*P1_SUB_CAP_AHI (max a01=57,a11=59)` | 59 | 501996775188421107540440383488 |
| `aex_g_cap` | 3492586692866687754722869248 | `P1_N_SUB*127*P1_SUB_CAP_AEXG (+4 XOR)` | 53 | 185107094721934451000312070144 |
| `adv_lo_cap` | 9183000525792782172379152384 | `P1_N_SUB*127*P1_SUB_CAP_ALO (+4 XOR)` | 45 | 413235023660675197757061857280 |
| `b16_lfsr4` | 1305639885183807995538046976 | `15*P1_N_SUB*P1_SUB_CAP_Q_HI+14*P1_N_SUB (+dc)` | 19 | 24807157818492351915222892544 |
| `q_hi_inc54` | 87042659012253850334658560 | `P1_N_SUB*P1_SUB_CAP_Q_HI (inc54+ucmp64+wb54+go)` | 832 | 72419492298195203478435921920 |
| `lfsr7_14x` | 45849720634704735729868603392 | `sum(14 LFSR-7 caps)*(1+6+3+21_wb7+ceil(732/127)+1=38)` | 38 | 1742289384118779957735006928896 |
| `go_chk_4x` | 20183016558466366494151278592 | `if(g_p1_dfs_go) dc on node entry` | 3 | 60549049675399099482453835776 |
| `go_chk_5x_elrh` | 2752724091262534923140988928 | `if(g_p1_dfs_go) dc on b4/b19/b20/b23/b24` | 3 | 8258172273787604769422966784 |
| `b10_cache_chk` | 1457964538455253831351533568 | `16*32 scalar eq+15 or+3 dc (0 arrays)` | 530 | 772721205381284530616312791040 |
| `b10_cache_ins` | 272008309413295172081418240 | `16*48 scalar FIFO MUX2+48 _dc_vm wb16+3 dc` | 819 | 222774805409488745934681538560 |
| `go_chk_adv_b10_b16` | 24219619870159642308114382848 | `if(g_p1_dfs_go) dc on adv_hi/aex_g/adv_lo/b10c/b10i/R42_P4_B16_HOOK` | 3 | 72658859610478926924343148544 |
| `alm27_mux` | 6887250394344588811127750656 | `(P15+EX1)*(_b13f?3:(1<<_gb27_v) 2b mux/OR)` | 4 | 27549001577378355244511002624 |
| **DC-2 Total** | - | `sum(hard-capped rows)` | - | 5278419167156348800324538990592 |
- **DC-2 prims:** q:`2*12+2*12+15+4*3=75`; p15:`52`; p16:`60`; ex1:`47`; ahi:`59`; aexg:`49+4=53`; alo:`41+4=45`; b16:`4*1+4*3+3=19`; qhi:`314+253+162+103=832`; lfsr7:`1+6+3+21+6+1=38`; go:`3`; b10c:`530`; b10i:`16*48+48+3=819`; alm27:`4`.

### DC-3: `p1_d2_elrh_alg_sub` (100% hard-capped algebraic masked sub, `LFSR-7` ticks & `go` guards billed in `DC-2`)
| Bit Level | Hard Cap / Window | Formula | Half/Full-Sub (g) | Total / Win |
|---|---:|---|---:|---:|
| `b4_dl_7d00` | 369931300802079688556019712 | `P1_N_SUB*127*P1_SUB_CAP_B4 (mux32(32)+2*sub32(154))` | 340 | 125776642272707094109046702080 |
| `b19_u3` | 533136286450056791804870656 | `P1_N_SUB*127*P1_SUB_CAP_B19` | 52 | 27723086895402953173853274112 |
| `b20_u2` | 739862601604159377112039424 | `P1_N_SUB*127*P1_SUB_CAP_B20` | 44 | 32553954470583012592929734656 |
| `b23_u1` | 739862601604159377112039424 | `P1_N_SUB*127*P1_SUB_CAP_B23` | 36 | 26635053657749737576033419264 |
| `b24_u0` | 369931300802079688556019712 | `P1_N_SUB*127*P1_SUB_CAP_B24` | 28 | 10358076422458231279568551936 |

- **DC-3 prims:** b4:`32+2*154=340`; b19:`13*4=52`; b20:`11*4=44`; b23:`9*4=36`; b24:`7*4=28`.

### DC-4: `p1_d2_ctrl_wb_direct` (100% hard-capped `MUX2 = 3 g/bit` across `dfs_dw7z_05fe_1f38115e_flat` `K_f=1`)
| Node Class | Hard Cap / Window | `dc+wb` bits | `3*(dc+wb)` g | Total / Win |
|---|---:|---:|---:|---:|
| `q` | 3220578383453392582641451008 | 17 | 51 | 164249497556123021714714001408 |
| `p15` | 859546257746008816459186176 | 10 | 30 | 25786387732380264493775585280 |
| `p16` | 10075187780668385100382076928 | 13 | 39 | 392932323446067018914901000192 |
| `ex1` | 6027704136598579994668564480 | 6 | 18 | 108498674458774439904034160640 |

- **DC-4 vars:** q:17b(cs14+go+b13f+fam=51); p15:10b(cs6+u0..3=30); p16:13b(cs9+u0..3=39); ex1:6b(cs4+u2+u3=18).

### DC-5: `p1_bool_d3_flat` (100% hard-capped `eq17_leaf_v13` preamble + 15th `LFSR-7` `_d3_run_f13_flat` step cap `P1_SUB_CAP_D3_STEP=350e12` + `f13_leaf_v13` `go=0` guard + `ucmp64=253`)
| Term | Hard Cap / Window | Gates / unit | Total / Win |
|---|---:|---:|---:|
| `eq17_preamble_cap` | 19584598277757116325298176 | 9492 (`cap_chk=766+pre=7676+cw_hdr=1050`) | 185897006852470548159730286592 |
| `d3_f13_steps_capped` | 763645185228800000000000000 | 96 (`52 step+3 dc+3 guard+38 lfsr7_wb7_ucmp54`) | 73309937781964800000000000000 |
| `f13_leaf_v13_capped` | 534875656424060288 | 498 (`CAP_F14+P1_N_SUB; sets g_p1_dfs_go=0 at cap`) | 266368076899182023424 |
| `eq17_cap_plus1` | 17179869184 | 766 (`1` cap+1-th guard call/subwindow w/ `ucmp64=253`) | 13159779794944 |
| **DC-5 Total** (`P1_G_WIN`) | - | `sum(4 hard-capped rows above)` | 259206944900803438218692104960 |
- **DC-5 prims:** cap_chk:`3+253+1+3+314+192=766`; pre:`34*154+4*154+96+2*64+2*64+2*96+2*96+8*32+2*32+24*32=7676`; cw_hdr:`30*(3+32)=1050`; step:`52+3+3+38=96`; f13_kf6:`3*5*32+3*6=498`.


### DC-6: `p1_d5_to_d8_close_ver` (EXACT hard-capped per-array `addressed_memory_caps` + primitive-sum ALU for ALL 18 Table AB-1b domains; `P1_G_WIN` windows)
| Array / ALU Row | Stage | `(M,w,ab)` | `r_cnt` (`loop*acc`) | `w_cnt` (`loop*acc`) | `r_g`/`w_g` | Total / Win |
|---|---|---|---:|---:|---:|---:|
| `d5_g_r13_buf` | D5 | `(4096,32,12)` | `CAP_F14*4096`=2190850618344206761984 | `CAP_F14*4096`=2190850618344206761984 | 393120/401406 | 1740687778390549221772099584 |
| `d6_g_r12_buf` | D6 | `(32,32,5)` | `CAP_EQ12*32`=2478952895590613504 | `CAP_EQ12*32`=2478952895590613504 | 2976/3134 | 15146402192058648509440 |
| `d56_g_ext_reach` | D5/D6 | `(32,64,5)` | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | 5952/6206 | 238235686006378693139456 |
| `d56_g_ext_valid` | D5/D6 | `(32,64,5)` | `(CAP_F14+CAP_EQ12)*(2+DFS)`=2568353571801155080263456 | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | 5952/6206 | 15286962065765093855475221504 |
| `d56_g_ext_stk_su` | D5/D6 | `(32,8,5)` | `(CAP_F14+CAP_EQ12)*DFS`=2568352347115320617467904 | `(CAP_F14+CAP_EQ12)*(1+2*DFS)`=5136705306573558466333584 | 744/830 | 6174319550709852066452995296 |
| `d7_rch_dp_val_stk_u8` | D7 | `(64,8,6)` | `(R11+R10)*544+516508834063867445248*3`=1640711638837336298496 | `(R11+R10)*544+516508834063867445248*3`=1640711638837336298496 | 1512/1662 | 5207618741669705411426304 |
| `d7_rch_stk_a_u32` | D7 | `(64,32,6)` | `516508834063867445248*1`=516508834063867445248 | `516508834063867445248*1`=516508834063867445248 | 6048/6270 | 6362355817998719190564864 |
| `d8_g_s3_dp_u8` | D8 | `(128,8,7)` | `(S3+R8)*LO18*184`=36382740789690233631277056 | `(S3+R8)*LO18*273`=53980914323833879246405632 | 3048/3326 | 290435114968047314481677598720 |
| `d8_g_s3_valid_u8` | D8 | `(128,8,7)` | `(S3+R8)*(LO18*177+ITERS)`=60308347504649572051845120 | `(S3+R8)*LO18*280`=55365040332137312047595520 | 3048/3326 | 367963967338860595484326625280 |
| `d8_g_s3_aux5_u8` | D8 | `(16,8,4)` | `(S3+R8)*(LO18*121+ITERS*5)`=150474270331273194529357824 | `(S3+R8)*(22+LO18*33)`=6525182062070094837341664 | 360/414 | 56872162692955369293228265536 |
| `d8_g_s3_stk_st_u_u8` | D8 | `(64,8,6)` | `(S3+R8)*ITERS*3`=75929198169788313665273856 | `(S3+R8)*(2+ITERS*3)`=75929199678365941995431328 | 1512/1662 | 240999277498164125858300937408 |
| `d8_g_s3_stk_acc_u32` | D8 | `(64,32,6)` | `(S3+R8)*ITERS*2`=50619465446525542443515904 | `(S3+R8)*(1+ITERS)`=25309733477551585386836688 | 6048/6270 | 464838555924834921073850221152 |
| `d8_g_s3_w9_w8_u32` | D8 | `(16,32,4)` | `(S3+R8)*2*8`=12068621026641259776 | `(S3+R8)*2*8`=12068621026641259776 | 1440/1566 | 36278274806083626886656 |
| `d58_g_pp_d13_imj_u32` | D5/D8 | `(16,32,4)` | `F14+(F14+EQ12)*D_MAX+F7*4`=40152495625585713300864 | `0`=0 | 1440/1566 | 57819593700843427153244160 |
| `d5_g_pp_wf_wit_u32` | D5 | `(32,32,5)` | `CAP_F14*1`=534875639244191104 | `0`=0 | 2976/3134 | 1591789902390712725504 |
| `d8_g_c_KEY_u64` | D8 | `(128,64,7)` | `CAP_F7*127`=681206609059306662912 | `127*1`=127 | 24384/24830 | 16610541955302133671599618 |
| `d8_g_c_36x_u32` | D8 | `(128,32,7)` | `0`=0 | `127*36`=4572 | 12192/12542 | 57342024 |
| `d8_g_c_B01_D13_u8` | D8 | `(128,8,7)` | `0`=0 | `127*2`=254 | `3*8*127/write_gates(128,8)=3326` | 844804 |
| `alu_bw_exists_2x` | ALU | `prims` | 2191385493983450953088 | `CAP_F14*(1+4096)*(32*(6*and64+4*or64+2*cmp32+8*xor32+2*dc)+2*1446)` | 39756/0 | 87120721698806076090966528 |
| `alu_ext_fwd_rev` | ALU | `prims` | 612342917231397776 | `64*(8*and64+6*or64+10*xor32+2*add32)+uframe(2,608,32)=2022` | 99558/0 | 60963636153723499783008 |
| `alu_scan_ch_s0_uframe` | ALU | `prims` | 754288814165078736 | `uframe(2,384,32)=1350` | 1350/0 | 1018289899122856293600 |
| `alu_f13_ts128_block` | ALU | `prims` | 534875639244191104 | `12*(50*xor64+25*(and64+xor64)+xor64)(77568)+4*add64(314)+3*eq64(127)+2*and64(64)+4*wb64(192)+21*wb64(192)+uframe(3,0,0)(9)` | 84142/0 | 45005506037284727872768 |
| `alu_ext_dfs_iter` | ALU | `prims` | 2568352347115320617467904 | `2*cmp32+6*add32+8*xor32+4*and32+eq64+2*dc+2*wb` | 1697/0 | 4358493933054699087843033088 |
| `alu_f14_eq12_body` | ALU | `prims` | 2193329571239797375488 | `(CAP_F14*4096+CAP_EQ12*32)*(8*(add32+sub32)+4*(S0+S1+Ch+Maj)+8*xor32+4*cmp32)` | 4756/0 | 10431475440816476317820928 |
| `alu_rch_dp_fwd_rev` | ALU | `prims` | 167619736481128608 | `64*8*2*(4*and32+2*or32+2*xor32+2*add32+cmp32+dc)+uframe(2,288,96)(1446)+2496*vsh32(489)` | 1930598/0 | 323606328010993928347584 |
| `alu_rch_dfs_loop` | ALU | `prims` | 516508834063867445248 | `ucmp64(253)+add64(314)+2*cmp32+6*add32+4*xor32+9*vsh32(489)+2*dc+2*wb` | 6282/0 | 3244708495589215291047936 |
| `alu_s3_lo18_dp` | ALU | `prims` | 197732286900490400169984 | `22*8*2*(3*add32+2*and32+2*xor32+cmp32+dc)+8*eq32` | 253240/0 | 50073724334680188939046748160 |
| `alu_s3_dfs_iter` | ALU | `prims` | 25309732723262771221757952 | `2*cmp32+4*add32+6*xor32+2*and32+eq32+2*dc+2*wb` | 1197/0 | 30295750069745537152444268544 |
| `alu_s3_leaf_chk` | ALU | `prims` | 25309732723262771221757952 | `2*(s0+Ch+add32)+2*sub32+eq32+dc+wb` | 1005/0 | 25436281386879085077866741760 |
| `alu_f7_ver_core` | ALU | `prims` | 5363831567396115456 | `13*2*(S0+S1+Ch+Maj+7*add32)+26*(s0+s1+3*add32)+867+483(count_f7_v16)` | 54702/0 | 293412314399702307674112 |
| `alu_close_f14_uframe` | ALU | `prims` | 534875639244191104 | `uframe(1,0,32)(99) (phase1_close_f14_survivor)` | 99/0 | 52952688285174919296 |
| **DC-6 Total** | D5..D8 | `sum(18 mem + 13 alu)` | `mem=1444397339180096542232250247310` | `alu=110265770689021911137395517312` | - | 1554663109869118453369645764622 |

| `Exact_array_to_row_map` | D5..D8 | `MUX2 lane-select/update 3*w*(M-1) / 2*(M-1)+3*w*M` | `0` unbilled | `g_r13_buf`, `r13_buf`, `g_r12_buf`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `out_w`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_dp`, `g_s3_valid`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_stk_acc`, `g_s3_w9`, `g_s3_w8`, `g_s3_union`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `K`, `b0`, `tbl`, `KEY`, `C7B`, `C6B`, `CGIV`, `M54X`, `CH54B`, `CH54X`, `S6_0`, `S6_1`, `S6_2`, `S6_3`, `S6_4`, `S6_5`, `S6_6`, `S6_7`, `WL_6`, `WL_7`, `WL_8`, `WL_9`, `WL_10`, `WL_11`, `WL_12`, `WL_13`, `WL_14`, `WL_15`, `W16`, `WR_8`, `WR_9`, `WR_10`, `L17_0`, `L17_1`, `L17_2`, `L17_3`, `L17_4`, `L17_5`, `L17_6`, `L17_7`, `S6`, `WL`, `WR`, `L`, `R`, `ML`, `MR`, `L17`, `B01`, `D13_ID` | `1-hot/MUX2` | `0` (already summed above) |

### DC-7: `p2_bool_r15_41_v10_lazy` (active `r42_v2_*`, `R42_V2_USE_CSA=0`, `C:423-811`; pure `7*add32` `_V2_RND=1398 g/rnd`, zero CSA, exact lazy `r=41` slices)
| Round(s) | Active `r42_v2_*` Primitive Formula (`C:567-811`) | Gates/dr | Total/Macro |
|---|---|---:|---:|
| `r0_15_hoist_batch` | `4*(15*(S0(64)+S1(64)+CH(96)+MJ(96)+5*add32(770))+S0+S1+CH+MJ+3*s0(64)+48*add32(7392)+23*xor32(736)+10)` (`1x` per `2^32` draws) | 0 | 100000 |
| `pre_eval_lane` | `2*add32(154)+2*(xor32+and32+or32)(96)` | 500 | 8589934592000 |
| `r17_inline` | `6*add32(924)+S1(64)+and32(32)+xor32(32)+S0(64)+MJ(96)+and32(32)` | 1244 | 21371757264896 |
| `r18_inline` | `5*add32(770)+S1(64)+CH(96)+S0(64)+MJ(96)` | 1090 | 18726057410560 |
| `r19_inline` | `7*add32(1078)+and32(32)+S1(64)+CH(96)+S0(64)+MJ(96)` | 1430 | 24567212933120 |
| `r20_inline` | `6*add32(924)+S1(64)+CH(96)+S0(64)+MJ(96)` | 1244 | 21371757264896 |
| `r22_inline` | `7*add32(1078)+S1(64)+CH(96)+S0(64)+MJ(96)` | 1398 | 24017457119232 |
| `r21_23_to_40_19x` | `19*(7*add32(1078)+S1(64)+S0(64)+CH(96)+MJ(96))=19*1398` | 26562 | 456331685265408 |
| `sched_r26_to_40_xp` | `15` msg-sched updates (`s1+s0+add32+and32+or32`) + `b^c` (`xor32`) | 6606 | 113490215829504 |
| `lin_hoist_r16_div8` | `ceil((7*s1(448)+5*s0(320)+12*xor32(384)+13*add32(2002)+2*xor32(64)+8*and32(256)+or32(32)+S1(64)+S0(64)+2*and32(64)+3*xor32(96)+5*add32(770)+3*(8*add32+sub32+2*xor32+S1+S0+756)+4*278+84*xor32(2688))/8)` | 1921 | 33002528702464 |
| `r41_slice_xp_lo15` | `s1+s0+S1+S0+CH(352)+15*bit(9*FA(5)+MJ(3)=48)` | 1072 | 18416819765248 |
| `r41_lazy_15_21_s4a` | `CAP_S4A(37828472563)*(2*352+6*48=992)` | 0 | 37525844782496 |
| `r41_lazy_21_25_s4b` | `CAP_S4B(3810025457)*(352+4*48=544)` | 0 | 2072653848608 |
| `r41_lazy_25_32_s4c_w7` | `(CAP_S4C+CAP_W7)(812525877)*(2*352+7*48=1040)` | 0 | 845026912080 |
| **DC-7 Total** | `sum(active r42_v2_* rows above; ledger id kept for continuity)` | 43067 | 780328951790512 |

### DC-8: `p2_bool_f6_dag_b64` (known-parity FA collapse + `S4a b=18` EE + `cin1`-in-`S0`; enforced `O=62`, `sg_pre=772`, `hit_nz=319`, `s0=70`, `s4a=147`, `s4b=107`, `s4c=1593`; `kw` caps `S1/S2a/S2b/S3 <= CAP+126`)
| Stage | Count / Macro | Gates/eval (`+wb8`) | Total / Macro |
|---|---:|---:|---:|
| `sg_pre_2lvl_B64` | 17179869184 | 772 (`90 raw+672 bkt mux+10 ovf_byte_live`) | 13262859010048 |
| `hit_nz_check` | 17179869184 | 319 (`4*or64(64)+63 nz`) | 5480378269696 |
| `s0_bkt_cin1` | 2181843386368 | 70 (`5+10+2+30+16(4*FAC)+1+2+4`) | 152729037045760 |
| `s0_ovf_delta` | 1065151889408 | 27 (`enforced R42_BKT_O=62*2^34; +5 extra FA on ovf S1`) | 28759101014016 |
| `s1_pc_b64_pfa_w7z` | 1112411772807 | 96 | 106791530189472 |
| `s2a_def_32br` | 559143892799 | 80 | 44731511423920 |
| `s2b_def_32br` | 559143892799 | 52 | 29075482425548 |
| `s3_nocls_pfa_w14z` | 102273908862 | 107 | 10943308248234 |
| `s4a_pfa_b18_ee` | 37828472563 | 147 (`3*23+3*21+15 worst-case`) | 5560785466761 |
| `s4b_pfa` | 3810025457 | 107 (`2*23+2*21+12+7 _w0`) | 407672723899 |
| `s4c_pfa_plus_hit` | 764460136 | 1593 (`174 s4c+vsh64(1163)+or64(64)+wb64(192)`) | 1217784996648 |
| **DC-8 Total** | - | `sum(DC-8 rows)` | 398959450814002 |
- **DC-8 prims:** sg:`90+672+10=772`; hit_nz:`4*64+63=319`; s0:`5+10+2+30+16+1+2+4=70`; ovf:`22+5=27`; s1:`96`; s2a:`80`; s2b:`52`; s3:`107`; s4a:`69+63+15=147`; s4b:`46+42+12+7=107`; s4c:`174+1163+64+192=1593`.

### DC-9: `p2_bool_narrow_dadda` (exact `Dadda127/255` + saturating `add_u8_cmp` + real caller-capped `37/34/31`-bit `inc_cmp_s4a/b/c` w/ full wb)
| Term | Primitive Formula | Count/Macro | Gates | Total/Macro |
|---|---|---:|---:|---:|
| `dadda127_n1_n2_n3` | `3*(120*(2*xor+2*and+or))=3*600` | 17179869184 | 1800 | 30923764531200 |
| `add_u8_cmp_s1_s2_s3` | `3*(u8_add(40)+u32_inc(64)+cmp40(125)+mux40(120))=3*349` | 17179869184 | 1047 | 17987323035648 |
| `inc_cmp_s4a` | `(CAP_S3+126)*(inc37(73)+ucmp37(145)+wb37(111))` | 102273908862 | 329 | 33648116015598 |
| `inc_cmp_s4b` | `CAP_S4A*(inc34(67)+ucmp34(133)+wb34(102))` | 37828472563 | 302 | 11424198714026 |
| `inc_cmp_s4c` | `CAP_S4B*(inc31(61)+ucmp31(121)+wb31(93))` | 3810025457 | 275 | 1047757000675 |
| **DC-9 Total** | `sum(DC-9 rows)` | - | - | 95031159297147 |
- **DC-9r2 prim:** s4a_37b:`73+145+111=329`; s4b_34b:`67+133+102=302`; s4c_31b:`61+121+93=275`.

### DC-10: `p2_ctrl_wb_frame_direct` (`M=127`, itemized frames + indexed byte serialization + `ts128` 4-limb ctr/wb64; `turboshake128_init_coins` covered in `DC-11` & `CAT top_turboshake_init_int64_or`)
| Component | Exact Integer Formula | Gates/Macro |
|---|---|---:|
| `dc_wb_base_additive` | `3*36129042499526` (exact net dc+wb bits after cin1-S0 & O=62 skip; zero subtractions) | 108387127498578 |
| `compress42_reg_kf3` | `38643770*6921 (F67_CAP=38643764+3*2 confirm)` | 267453532170 |
| `check_w7_hit_kf1` | `CAP_W7=48065741*99` | 4758508359 |
| `check_w7p_hit_kf1` | `CAP_W7P=48065741*99` | 4758508359 |
| `confirm_candidate_kf1` | `CAP_F67=38643764*99` | 3825732636 |
| `confirm_full_r42_kf1` | `CAP_W16*(32*mux2+3*dc)=256*(3*32+3)` | 25344 |
| `confirm_full_byte_ser` | `256*256_bytes*write_gates(128,8)=3326` (`g_r42_out_m0`/`g_r42_out_m1` double-bill alongside `p2_mem_w8_ab7`) | 217972736 |
| `run_window_r42_kf1` | `4*99` | 396 |
| `phase2_online_ts128` | `12*(50*xor64(64)+25*(and64(64)+xor64(64))+xor64(64))+4*add64(314)+3*eq64(127)+2*and64(64)+4*wb64(192)+21*wb64(192)+uframe(3,0,0)(9)` | 84142 |
| `A1+A2+TS128` | `init_b0(add32/xor32/and32/S0/S1/CH/MJ=2438747+160744)+12*(50*xor64+25*(and64+xor64)+xor64)(77568)+4*add64(314)+3*eq64(127)+2*and64(64)+4*wb64(192)+21*wb64(192)` | 2683624 |
| `dw7z_pack_vsh64` | `5*127*vsh64(1163) (1ULL<<sh in dw7z_pack_bkt_b128)` | 738505 |
| **DC-10 Total** | `sum(DC-10 rows)` | 108668145284849 |

### DC-11: `top_level_dispatcher` (startup + ALL repeated Phase-1/2 window/macro/block loop control, `ucmp64=253`, `11*STOP`, all `uframe`s)
| Loop / Site | Executions | Lowering (`cmp32=125,add32=154,eq64=127,ucmp64=253,add64=314,and32/or32=32,wb32=96,wb64=192,dc=wb=3`) | Total Gates |
|---|---:|---|---:|
| `turboshake128_init_coins` | 1 | `K_f=1,W_a=256,W_r=0(3)+wb=512*3` | 1539 |
| `startup_dispatch` | 1 | `frame(1,256,32)(99)+184*dc(3)(552)+uf(p2_onl=99+pre=3)` | 753 |
| `p1_collect_loop` | 356480054 | `P1_G_WIN*(2*ucmp64+2*eq64+or32+2*add64+dc+wb+uf(phase1_run_window=99)=1525)` | 543632082350 |
| `p1_window_loop` | 6124280694425255936 | `P1_G_WIN*P1_N_SUB*(2*ucmp64+add64+or32+dc+wb+uf(phase1_run_subwindow=3)=861)` | 5273005677900145360896 |
| `p1_subwindow_blk_loop` | 387862147312397990362587519254528 | `P1_G_WIN*P1_N_SUB*P1_SUB_BLKS*(ucmp64(253)+add64(314)+11*STOP(3+3*253+4*32+3)+10*_oi(125+154+12+3+3)+wb64(192)+d3s_rst(3+64)=13652)` | 5282294584247548230748079424727416832 |
| `p2_macro_loop` | 3338434490161432826478592 | `R42_G_MACRO*(2*ucmp64+2*eq64+or32+2*add64+rst+4*(125+154+3+3+3*253+2*32)+uf(dw7z_pack_bkt_b128=3)=7583)` | 25315348738894145123187163136 |
| `p2_w15_lo_loop` | 7169233477540893875113197742063616 | `R42_G_MACRO*4*2^29*(cmp32(125)+add32(154)+8*(dc(3)+wb(3))+wb32(96)+9*dc(3)+and32(32)+or32(32)=514)` | 3684986007456019451808183639420698624 |
| **DC-11 Total** | - | `sum(startup + repeated loops)` | 8967280617018921694456086631112724130 |
### DC-12: `p2_onehot_read_r32_bkt` (1-hot binary-tree decoder + AND-XOR lane-select / read/write circuit replacing `p2_mem_r32_ab7` & `p2_mem_r8_ab9`; `+528`/`+126` conservative overbill)
| Array Bank / Circuit | Count / Macro | Exhibited 2-input Formula | Gates / Macro |
|---|---:|---|---:|
| `r32_ab7` (`KEY/C7B/C6B/CGIV/M54X/CH54B/CH54X/S6_0..7/WL_6..15/W16/WR_8..10/L17_0..7/B01/D13_ID/g_c_*`, `M=128,w=32`) | 588131168 | `2*(128-2)+32*(2*128-1)=8412` | 4947359385216 |
| `BKT_ORIG` (`M=318,w=8`, `g_bkt_orig`) | 48065867 | `2*(318-2)+8*(2*318-1)=5712` | 274552232304 |


### DC-13: `packed_word_lane_merge_overhead` (explicit `lane_sel=3*w*(256/w-1)` + write `mask_merge=3*w` across all 40 contiguous `P0`/`P2` arrays (`31` P0 + `9` P2 incl. `p2_mem_r32_ab2`/`g_pp_d13`) + all 13 `pp_fv6/pp_ring/s0inv/k6w` arrays)
| Group / Array | Rows | Formula (`w=8:744/24, 16:720/48, 32:672/96, 64:576/192`) | Total Gates |
|---|---:|---|---:|
| `p0_lane_merge_31` | 31 | `sum(cnt*(lsel(w)+mmrg_w))` | 66043885133472 |
| `p2_lane_merge_9` | 9 | `R42_G_MACRO*174193183176` | 581532530665766638153404799298568192 |
| `p0_fv6_B_u64_ab5` | 1 | `17449353216*(read_gates(32,64)=5952+mux2_lsel=576)+4734320640*(write_gates(32,64)=6206+mux2_lsel=576+mux2_mmrg=192)` (`ab=5`) | 146926529937408 |
| `p0_fv6_zq_uq_u32_ab6` | 1 | `541065216*(read_gates(64,32)=6048+mux2_lsel=672)+541065216*(write_gates(64,32)=6270+mux2_lsel=672+mux2_mmrg=96)` (`ab=6`) | 7443975241728 |
| `p0_ring_k6_u32_ab3` | 1 | `384*(read_gates(8,32)=672+mux2_lsel=672)+6*(write_gates(8,32)=782+mux2_lsel=672+mux2_mmrg=96)` (`ab=3`) | 525396 |
| `p0_ring_vlo_pm_u32_ab3` | 1 | `24*(read_gates(8,32)=672+mux2_lsel=672)+24*(write_gates(8,32)=782+mux2_lsel=672+mux2_mmrg=96)` (`ab=3`) | 69456 |
| `p0_ring_coh_salt_u64_ab2` | 1 | `388*(read_gates(4,64)=576+mux2_lsel=576)+3*(write_gates(4,64)=774+mux2_lsel=576+mux2_mmrg=192)` (`ab=2`) | 451602 |
| `p0_ring_tA0_twh_u32_ab2` | 1 | `116304384*(read_gates(4,32)=288+mux2_lsel=672)+28*(write_gates(4,32)=390+mux2_lsel=672+mux2_mmrg=96)` (`ab=2`) | 111652241064 |
| `p0_ring_cA_cE_u32_ab3` | 1 | `27648*(read_gates(8,32)=672+mux2_lsel=672)+165888*(write_gates(8,32)=782+mux2_lsel=672+mux2_mmrg=96)` (`ab=3`) | 294285312 |
| `p0_ring_top_u32_ab4` | 1 | `32*(read_gates(16,32)=1440+mux2_lsel=672)+1120*(write_gates(16,32)=1566+mux2_lsel=672+mux2_mmrg=96)` (`ab=4`) | 2681664 |
| `p0_ring_top_sc_u64_ab4` | 1 | `8960*(read_gates(16,64)=2880+mux2_lsel=576)+560*(write_gates(16,64)=3102+mux2_lsel=576+mux2_mmrg=192)` (`ab=4`) | 33132960 |
| `p0_ring_fin_u32_ab3` | 1 | `800*(read_gates(8,32)=672+mux2_lsel=672)+44*(write_gates(8,32)=782+mux2_lsel=672+mux2_mmrg=96)` (`ab=3`) | 1143400 |
| `p0_ring_fin_sc_u64_ab3` | 1 | `96*(read_gates(8,64)=1344+mux2_lsel=576)+16*(write_gates(8,64)=1550+mux2_lsel=576+mux2_mmrg=192)` (`ab=3`) | 221408 |
| `p0_s0inv_rows_u32_ab5` | 1 | `1474560*(read_gates(32,32)=2976+mux2_lsel=672)+1056*(write_gates(32,32)=3134+mux2_lsel=672+mux2_mmrg=96)` (`ab=5`) | 5383315392 |
| `p0_ring_k6w_u32_ab6` | 1 | `261684864*(read_gates(64,32)=6048+mux2_lsel=672)+64*(write_gates(64,32)=6270+mux2_lsel=672+mux2_mmrg=96)` (`ab=6`) | 1758522736512 |
| `p0_w32_ab2_write_deficit` | 1 | `16*(write_gates(1,256)+256*mux2-1158)=16*378` (39/39>=write(nw,256)+768) | 6048 |
| `p1_contig_write_deficits` | 4 | `P1_G_WIN*(d7_rch:1640711638837336298496*644+d8_KEY:127*576+d8_36x:4572*544+d8_B01:254*520)` | 376663347005588419701972041406496 |
| `p0_v35_extra_mem_def` | 1 | `tA0(28*378)+top_sc(8416*2880)+fin_sc(86*1344)+top_fin_w(44*1566)+zq_uq(258*64*(6048+672+6270+672+96))` | 251605248 |
| **DC-13 Total** | 59 | `sum(DC-13 rows)` | 581909194012772226573329061872702758 |

### Table 3.4: Phase-2 Explicit `integer_caps_by_width` & `addressed_memory_caps` Categories (`M=127`, `R42_G_MACRO=3338434490161432826478592`)
| Category (`id`) | Count / Macro | Formula (`mult * ops`) | Unit Cap | Gates / Macro |
|---|---:|---|---:|---:|
| `p2_mem_r8_ab7` | 48066382 | `3338434490161432826478592*48066382` | 3048 | 146506332336 |
| `p2_mem_w8_ab9` | 127 | `3338434490161432826478592*127` | 13310 | 1690370 |
| `p2_mem_w32_ab9` | 635 | `3338434490161432826478592*635` | 50174 | 31860490 |
| `p2_mem_r8_ab6` | 127 | `3338434490161432826478592*127` | 1512 | 192024 |
| `p2_mem_w8_ab6` | 191 | `3338434490161432826478592*191 (127+64 cnt init)` | 1662 | 317442 |
| `p2_mem_r64_ab3` | 240329340 | `3338434490161432826478592*240329340` | 1344 | 323002632960 |
| `p2_mem_w64_ab3` | 660 | `3338434490161432826478592*660` | 1550 | 1023000 |
| `p2_mem_w8_ab7` | 768 | `3338434490161432826478592*768` | 3326 | 2554368 |
| `p2_int32_add` | 2488252272 | `3338434490161432826478592*2488252272` | 154 | 383190849888 |
| `p2_int32_and` | 1215857070 | `3338434490161432826478592*1215857070` | 32 | 38907426240 |
| `p2_int32_equal` | 86709761 | `3338434490161432826478592*86709761` | 63 | 5462714943 |
| `p2_int32_not_equal` | 2560 | `3338434490161432826478592*2560` | 63 | 161280 |
| `p2_int32_or` | 1263923567 | `3338434490161432826478592*1263923567` | 32 | 40445554144 |
| `p2_int32_subtract` | 1476929153 | `3338434490161432826478592*1476929153 (+202629021)` | 154 | 227447089562 |
| `p2_int32_ucompare` | 240328961 | `3338434490161432826478592*240328961` | 125 | 30041120125 |
| `p2_int32_xor` | 3166912776 | `3338434490161432826478592*3166912776` | 32 | 101341208832 |
| `p2_int64_and` | 384526936 | `3338434490161432826478592*384526936` | 64 | 24609723904 |
| `p2_int64_equal` | 336461069 | `3338434490161432826478592*336461069` | 127 | 42730555763 |
| `p2_int64_subtract` | 96131734 | `3338434490161432826478592*96131734` | 314 | 30185364476 |
| `target_compressions` | 38643770 | `38643770*3338434490161432826478592` (`check_w7_hit_r42_dw7z F67_CAP=38643764 + confirm_full_r42 3*2`) @ `N_42=72913` | 72913 | 2817633202010 |
| `p2_mem_r32_ab2` | 256 | `3338434490161432826478592*256 (g_pp_d13 in confirm_full_r42)` | 288 | 73728 |
| `top_turboshake_init_int64_or` | 4 | `1*4` | 64 | 256 |


### Table P0-MEM: Phase-0 `addressed_memory_caps` Hard Loop-Cap Derivations (`B_P0_MEM = 169627949978986500`)
| Category (`id`) | Count | Hard Loop-Cap Access Derivation (matching C `for` bounds) | Unit Cap | Gates |
|---|---:|---|---:|---:|
| `p0_mem_r_ht_k` | 9126838272 | `b_j:256*1048576*32+s14:16777216*32+nd4:1*32768` | 3145632 | 28709674527227904 |
| `p0_mem_w_ht_k` | 293634048 | `b_j:256*(32768+1048576)+s14:1*(32768+16777216)` | 3211262 | 942935860248576 |
| `p0_mem_r_ht_c` | 1174503808 | `d2:8*4194304*2+s15:16777216*2+gm/bj:2*32768+pk:256*1+s14:16777216*64+nd4:1*32768+th11:128*1` | 1572816 | 1847278381283328 |
| `p0_mem_w_ht_c` | 67436672 | `d2:8*(32768+4194304)+s15/s14:2*(32768+16777216)+c11:128*1` | 1638398 | 110488108531456 |
| `p0_mem_r_ht_ab` | 43228753920 | `bj:256*1048576*96+sat:128*2048*33+prop0:8454402*2048+gadd:258*16384*32+w14:6*2048*34` | 3145632 | 135981751650877440 |
| `p0_mem_w_ht_ab` | 545323392 | `bj:256*(32768+2*1048576)+s14:1*32768+2*1024+1*384+enum:2*2048+w14:6*4096` | 3211262 | 1751176286440704 |
| `p0_mem_r_x3_k` | 1610613504 | `(d2:8*4194304+s15:16777216)*32+pad:24*32` | 49056 | 79010256052224 |
| `p0_mem_w_x3_k` | 768 | `init:512*1+ins:256*1` | 50174 | 38533632 |
| `p0_mem_r_x3_v` | 1610620928 | `(d2:8*4194304+s15:16777216)*32+ins:256*32` | 24528 | 39505310121984 |
| `p0_mem_w_x3_v` | 768 | `init:512*1+ins:256*1` | 25598 | 19659264 |
| `p0_mem_r_y3_k` | 1610613120 | `(d2:8*4194304+s15:16777216)*32+pad:12*32` | 24480 | 39427809177600 |
| `p0_mem_w_y3_k` | 384 | `init:256*1+ins:128*1` | 25086 | 9633024 |
| `p0_mem_r_y3_v` | 1610616832 | `(d2:8*4194304+s15:16777216)*32+ins:128*32` | 12240 | 19713950023680 |
| `p0_mem_w_y3_v` | 384 | `init:256*1+ins:128*1` | 12798 | 4914432 |
| `p0_mem_r_x3` | 768 | `lo19:256*1+d_opt:256*1+b_j:256*1` | 24480 | 18800640 |
| `p0_mem_w_x3` | 256 | `init_loop:256*1` | 25086 | 6422016 |
| `p0_mem_r_y3` | 384 | `is_pk:128*1+thr11:128*2` | 12192 | 4681728 |
| `p0_mem_w_y3` | 128 | `init_loop:128*1` | 12542 | 1605376 |
| `p0_mem_r_img` | 269 | `t_vals:8*8*4+d13/imj:4*3+d5:1*1` | 672 | 180768 |
| `p0_mem_w_img` | 8 | `init_loop:8*1` | 782 | 6256 |
| `p0_mem_r32_ab5` | 26222329856 | `dp:4153728*4096+fv6:258*16384*2112+sat:128*2048*1024+gj/wf:32*32*64+piv:6*2048*1024` | 2976 | 78037653651456 |
| `p0_mem_w32_ab5` | 9059983648 | `dp:4153728*2112+fv6:258*16384*64+sat:128*2048*64+gj/wf:32*8+1*32` | 3134 | 28393988752832 |
| `p0_mem_r8_ab5` | 272236544 | `sat:128*2048*992+w14:6*2048*992` | 744 | 202543988736 |
| `p0_mem_w8_ab5` | 17014784 | `sat:128*2048*62+w14:6*2048*62` | 830 | 14122270720 |
| `p0_mem_r32_ab6` | 21062016 | `fv6_stk:258*16384*4+k6w:4153728*1` | 6048 | 127383072768 |
| `p0_mem_w32_ab6` | 33816640 | `fv6_stk:258*16384*8+k6w:1*64` | 6270 | 212030332800 |
| `p0_mem_r32_ab4` | 6704 | `nd4:128*16*3+t_vals:16*3+top/fin:16*32` | 1440 | 9653760 |
| `p0_mem_w32_ab4` | 1792 | `t_vals:16*4+top:16*3+hc:560*3` | 1566 | 2806272 |
| `p0_mem_r32_ab2` | 84 | `d13_w18:4*1+d13_w14:2*3+imj:2*3+w18_ring:17*4` | 288 | 24192 |
| `p0_mem_w32_ab2` | 16 | `d13/imj0/imj1/w18:4*4` | 390 | 6240 |
| `p0_mem_w32_ab3` | 6 | `w14_t_loop:6*1` | 782 | 4692 |


### Table SC-1: Per-Function, Per-Op-Kind Source Census (auto-generated)
| Function | `add` | `sub` | `and` | `or` | `xor` | `eq/ne` | `cmp` | `[idx]` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `check_w7_hit_r42_dw7z` | 10 | 4 | 7 | 0 | 5 | 1 | 17 | 7 |
| `compress42_reg` | 11 | 0 | 136 | 0 | 0 | 0 | 0 | 40 |
| `confirm_full_r42` | 42 | 15 | 25 | 4 | 6 | 9 | 19 | 87 |
| `dfs_dw7z_05fe_1f38115e_flat` | 0 | 10 | 63 | 22 | 38 | 16 | 50 | 0 |
| `dw7z_pack_bkt_b128` | 7 | 1 | 6 | 5 | 0 | 0 | 15 | 29 |
| `phase1_close_f14_survivor` | single-site P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-6 (`alu_close_f14_uframe`) |
| `phase1_eval_outer` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `phase1_run_subwindow` | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| `phase2_online_r42` | 3 | 0 | 0 | 0 | 0 | 2 | 8 | 0 |
| `pp_optimize_ring` | 35 | 4 | 45 | 26 | 19 | 9 | 52 | 117 |
| `pp_solve_fv6_cube` | 15 | 0 | 23 | 10 | 3 | 3 | 31 | 32 |
| `preprocess_derive_05fe_constants` | 107 | 57 | 77 | 37 | 24 | 59 | 182 | 150 |
| `r42_p2_b64_eval_q_slots` | 7 | 0 | 88 | 79 | 6 | 1 | 36 | 44 |
| `run_window_r42` | 7 | 1 | 19 | 0 | 0 | 2 | 5 | 5 |
| `turboshake128_block_1344` | 4 | 0 | 2 | 0 | 0 | 3 | 0 | 0 |
| `verify_phase1_core_r42` | 93 | 31 | 47 | 41 | 28 | 4 | 8 | 341 |

### Table UF-1: ALL 33 `LOCAL_NOINLINE` `uframe(K_f, W_a, W_r) = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` Audit (64-bit pointers, `0` Unbilled)
| Function | Class | `(K_f, W_a, W_r)` | Formula (`g/call`) | `uframe` | Billing Row |
|---|---|---|---:|---:|---|
| `turboshake128_init_coins` | startup P0 | `(1,256,0)` | `3*0*256+3*1*0+3*1` | 3 | DC-11 (`turboshake128_init_coins`) |
| `turboshake128_block_1344` | shared P1/P2 | `(3,0,0)` | `3*2*0+3*3*0+3*3` | 9 | DC-1 (`8414+1=8415 g/o`), DC-6 (`alu_f13_ts128_block=84142`), DC-10 (`phase2_online_ts128=84142`) |
| `extract_lsbeq_fiber` | high-bit P1 | `(2,608,32)` | `3*1*608+3*2*32+3*2` | 2022 | DC-6 (`alu_ext_fwd_rev`, `2022*(CAP_F14+CAP_EQ12)`) |
| `bitwave_lsb_exists_full` | high-bit P1 | `(2,416,32)` | `3*1*416+3*2*32+3*2` | 1446 | DC-6 (`alu_bw_exists_2x`, `1446*(CAP_F14+CAP_EQ12)`) |
| `find_rch_exact` | high-bit P1 | `(2,288,96)` | `3*1*288+3*2*96+3*2` | 1446 | DC-6 (`alu_rch_dp_fwd_rev`, `+1446`) |
| `scan_ch_s0_all` | high-bit P1 | `(2,384,32)` | `3*1*384+3*2*32+3*2` | 1350 | DC-6 (`alu_scan_ch_s0_uframe`, `1350*(CAP_S3+CAP_R8)`) |
| `verify_phase1_core_r42` | >=64b P1 | `(1,288,288)` | `3*0*288+3*1*288+3*1` | 867 | DC-6 (`alu_f7_ver_core`, `867*CAP_F7`) |
| `count_f7_v16` | >=64b P1 | `(1,32,160)` | `3*0*32+3*1*160+3*1` | 483 | DC-6 (`alu_f7_ver_core`, `+483`) |
| `phase1_close_f14_survivor` | single-site P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-6 (`alu_close_f14_uframe`) |
| `f13_leaf_v13` | leaf P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-5 (overbilled at `K_f=6`, `498 g`) |
| `dfs_dw7z_05fe_1f38115e_flat` | single-site P1 | `(1,32,0)` | `3*0*32+3*1*0+3*1` | 3 | DC-1 (`unpack_10way_add_mux`, `uf=3`) |
| `phase1_eval_outer` | single-site P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-1 (`unpack_10way_add_mux`, `uf=3`) |
| `phase1_run_subwindow` | single-site P1 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-11 (`p1_window_loop`) |
| `phase1_run_window` | single-site P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-11 (`p1_collect_loop`) |
| `phase1_collect_routeB_cores` | startup P1 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-11 (`startup_dispatch`) |
| `confirm_full_r42` | >=64b P2 | `(1,1344,32)` | `3*0*1344+3*1*32+3*1` | 99 | DC-10 (`99*CAP_W16`) |
| `confirm_candidate_r42` | >=64b P2 | `(1,800,32)` | `3*0*800+3*1*32+3*1` | 99 | DC-10 (`99*CAP_F67`) |
| `check_w7_hit_r42_dw7z` | >=64b P2 | `(1,640,32)` | `3*0*640+3*1*32+3*1` | 99 | DC-10 (`99*CAP_W7`) |
| `compress42_reg` | shared P2 | `(3,768,256)` | `3*2*768+3*3*256+3*3` | 6921 | DC-10 (`6921*(2*CAP_G1+CAP_F67)`) |
| `dw7z_pack_bkt_b128` | single-site P2 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-11 (`p2_macro_loop`) |
| `run_window_r42` | single-site P2 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-10 (`4*99`) |
| `phase2_online_r42` | startup P2 | `(1,0,32)` | `3*0*0+3*1*32+3*1` | 99 | DC-11 (`startup_dispatch`) |
| `pp_enum_dg` | cold_preproc P0 | `(6,160,32)` | `3*5*160+3*6*32+3*6` | 2994 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_find_w14_wit` | cold_preproc P0 | `(6,64,32)` | `3*5*64+3*6*32+3*6` | 1554 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_signed_from_mask` | cold_preproc P0 | `(4,64,32)` | `3*3*64+3*4*32+3*4` | 972 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_y3_get` | cold_preproc P0 | `(2,32,32)` | `3*1*32+3*2*32+3*2` | 294 | DC-0 (`P0_x3y3_enum_frames`, `50331648*294`) |
| `pp_x3_get` | cold_preproc P0 | `(2,32,32)` | `3*1*32+3*2*32+3*2` | 294 | DC-0 (`P0_x3y3_enum_frames`, `50331648*294`) |
| `pp_f14_exact_sat` | cold_preproc P0 | `(1,128,32)` | `3*0*128+3*1*32+3*1` | 99 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_s0inv_ch` | cold_preproc P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_naf_wt32` | cold_preproc P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 (`P0_x3y3_enum_frames`) |
| `pp_solve_fv6_cube` | cold_preproc P0 | `(4,256,32)` | `3*3*256+3*4*32+3*4` | 2700 | DC-0 (`P0_tvals_sat` + `P0_frames_misc`, `258*2700`) |
| `pp_optimize_ring` | cold_preproc P0 | `(1,128,0)` | `3*0*128+3*1*0+3*1` | 3 | DC-0 (`P0_frames_misc`, `uf=3`) |
| `preprocess_derive_05fe_constants` | startup P0 | `(1,0,0)` | `3*0*0+3*1*0+3*1` | 3 | DC-11 (`startup_dispatch`) |

## 4. Complete Standalone Freestanding C99 Source
```c
/*r42_dw7z_05fe_1f38115e_b64_m127_min.c: SHA-256 R=42 dW7==0 32br pos4 2CELL B=64 C=4 O=62 slots=318 M=127 ab=7 mem=20 v3.5 uniform_p0*/
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit[32] __attribute__((aligned(32)));static u32 g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW15 g_pp_dw_m3
#define R42_DW14 g_pp_dw_m4
#define R42_DW13 g_pp_dw_m5
#define R42_DW12 g_pp_dw_m6
#define R42_DW11 g_pp_dw_m7
#define R42_DW6 g_pp_dw_front
#define R42_T7_WT1 g_pp_t_wt1
#define R42_W6_WIT g_pp_wf_wit[0]
static u32 g_pp_s0inv_rows[32] __attribute__((aligned(32)));
static u32 g_pp_fv_base_0,g_pp_fv_base_1,g_pp_fm6_mask,g_pp_d15_b0,g_pp_d15_b1,g_pp_d15_diff,g_pp_de15_xor,g_pp_s1_de15_xor;
#define R42_P2_DW7Z_FV_BASE_0 g_pp_fv_base_0
#define R42_P2_DW7Z_FV_BASE_1 g_pp_fv_base_1
#define R42_W18_REF g_pp_w_ref
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
#define CORE_ME4_1Q g_pp_core_me4
#define CORE_VE4_1Q g_pp_core_ve4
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
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#ifndef P1_CAP_F14
#define P1_CS_INIT_V3 0x00002000u
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 63331869759898ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 17179869184ULL
#endif
#define P1_SUB_CAP_Q_HI 5066549580791840ULL
#define P1_SUB_CAP_Q 1476081373931481ULL
#define P1_SUB_CAP_P15 393954150474957ULL
#define P1_SUB_CAP_P16 4617741054934296ULL
#define P1_SUB_CAP_EX1 2762665814723110ULL
#define P1_SUB_CAP_AHI 3899647413562224ULL
#define P1_SUB_CAP_AEXG 1600750408891911ULL
#define P1_SUB_CAP_ALO 4208826620264088ULL
#define P1_SUB_CAP_B4 169549887546184ULL
#define P1_SUB_CAP_B19 244351308522442ULL
#define P1_SUB_CAP_B20 339099775092368ULL
#define P1_SUB_CAP_B23 339099775092368ULL
#define P1_SUB_CAP_B24 169549887546184ULL
#define P1_SUB_CAP_B10C 668226027387901ULL
#define P1_SUB_CAP_B10I 124669034960430ULL
#define P1_SUB_CAP_EQ17 1139973655678164ULL
#define P1_SUB_CAP_D3_STEP 350000000000000ULL
#define P1_CAP_F14 534875639244191104ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 77467277987206672ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 83809868240564304ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 83809868240564304ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 83809868240564304ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 670478945924514432ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 5363831567396115456ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#endif
#define R42_K_MACRO 4u
#define R42_MAX_CORES 127u
#define R42_CORE_BANK 128u
#define R42_CAP_W7_MACRO 48065741u
#define R42_CAP_W7P_MACRO 48065741u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_S1_MACRO 1112411772681ULL
#define R42_CAP_S2_MACRO 559143892673ULL
#define R42_CAP_S3_MACRO 102273908736ULL
#define R42_CAP_S4A_MACRO 37828472563ULL
#define R42_CAP_S4B_MACRO 3810025457ULL
#define R42_CAP_S4C_MACRO 764460136ULL
#define R42_CAP_F67_MACRO 38643764u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 0u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 356480054ULL
#define R42_G_MACRO_HI 180976ULL
#define R42_G_MACRO_LO 16534677773013221376ULL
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
#define P1_CAP_RCH_HI 28ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
static union{
struct{
u32 ht_k[32768] __attribute__((aligned(32)));
u16 ht_c[32768] __attribute__((aligned(32)));
u32 ht_ab[32768] __attribute__((aligned(32)));
}p0;
struct{
struct{
u64 KEY[128] __attribute__((aligned(32)));
u32 C7B[128] __attribute__((aligned(32)));
u32 C6B[128] __attribute__((aligned(32)));
u32 CGIV[128] __attribute__((aligned(32)));
u32 M54X[128] __attribute__((aligned(32)));
u32 CH54B[128] __attribute__((aligned(32)));
u32 CH54X[128] __attribute__((aligned(32)));
u32 S6_0[128] __attribute__((aligned(32)));
u32 S6_1[128] __attribute__((aligned(32)));
u32 S6_2[128] __attribute__((aligned(32)));
u32 S6_3[128] __attribute__((aligned(32)));
u32 S6_4[128] __attribute__((aligned(32)));
u32 S6_5[128] __attribute__((aligned(32)));
u32 S6_6[128] __attribute__((aligned(32)));
u32 S6_7[128] __attribute__((aligned(32)));
u32 WL_6[128] __attribute__((aligned(32)));
u32 WL_7[128] __attribute__((aligned(32)));
u32 WL_8[128] __attribute__((aligned(32)));
u32 WL_9[128] __attribute__((aligned(32)));
u32 WL_10[128] __attribute__((aligned(32)));
u32 WL_11[128] __attribute__((aligned(32)));
u32 WL_12[128] __attribute__((aligned(32)));
u32 WL_13[128] __attribute__((aligned(32)));
u32 WL_14[128] __attribute__((aligned(32)));
u32 WL_15[128] __attribute__((aligned(32)));
u32 W16[128] __attribute__((aligned(32)));
u32 WR_8[128] __attribute__((aligned(32)));
u32 WR_9[128] __attribute__((aligned(32)));
u32 WR_10[128] __attribute__((aligned(32)));
u32 L17_0[128] __attribute__((aligned(32)));
u32 L17_1[128] __attribute__((aligned(32)));
u32 L17_2[128] __attribute__((aligned(32)));
u32 L17_3[128] __attribute__((aligned(32)));
u32 L17_4[128] __attribute__((aligned(32)));
u32 L17_5[128] __attribute__((aligned(32)));
u32 L17_6[128] __attribute__((aligned(32)));
u32 L17_7[128] __attribute__((aligned(32)));
u8 B01[128] __attribute__((aligned(32)));
u8 D13_ID[128] __attribute__((aligned(32)));
u32 BKT_C6B[318] __attribute__((aligned(32)));
u32 BKT_CGIV[318] __attribute__((aligned(32)));
u32 BKT_M54X[318] __attribute__((aligned(32)));
u32 BKT_CH54B[318] __attribute__((aligned(32)));
u32 BKT_CH54X[318] __attribute__((aligned(32)));
u8 BKT_ORIG[318] __attribute__((aligned(32)));
u64 BKT_LV[5] __attribute__((aligned(32)));
u64 BKT_U0[5] __attribute__((aligned(32)));
u64 BKT_U1[5] __attribute__((aligned(32)));
u64 BKT_U2[5] __attribute__((aligned(32)));
u64 BKT_FAM[5] __attribute__((aligned(32)));
}c;
w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
}p12;
}g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena.p12)<= sizeof(g_arena.p0),"g_c_*+g_r13_buf fit inside dead g_pp_ht_*");
_Static_assert((sizeof(g_arena.p0.ht_k)% 32u)== 0u &&(sizeof(g_arena.p0.ht_c)% 32u)== 0u,"g_pp_ht_* base-32B aligned (sizes % 32 == 0)");
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
#define g_c_KEY g_arena.p12.c.KEY
#define g_c_C7B g_arena.p12.c.C7B
#define g_c_C6B g_arena.p12.c.C6B
#define g_c_CGIV g_arena.p12.c.CGIV
#define g_c_M54X g_arena.p12.c.M54X
#define g_c_CH54B g_arena.p12.c.CH54B
#define g_c_CH54X g_arena.p12.c.CH54X
#define g_c_S6_0 g_arena.p12.c.S6_0
#define g_c_S6_1 g_arena.p12.c.S6_1
#define g_c_S6_2 g_arena.p12.c.S6_2
#define g_c_S6_3 g_arena.p12.c.S6_3
#define g_c_S6_4 g_arena.p12.c.S6_4
#define g_c_S6_5 g_arena.p12.c.S6_5
#define g_c_S6_6 g_arena.p12.c.S6_6
#define g_c_S6_7 g_arena.p12.c.S6_7
#define g_c_WL_6 g_arena.p12.c.WL_6
#define g_c_WL_7 g_arena.p12.c.WL_7
#define g_c_WL_8 g_arena.p12.c.WL_8
#define g_c_WL_9 g_arena.p12.c.WL_9
#define g_c_WL_10 g_arena.p12.c.WL_10
#define g_c_WL_11 g_arena.p12.c.WL_11
#define g_c_WL_12 g_arena.p12.c.WL_12
#define g_c_WL_13 g_arena.p12.c.WL_13
#define g_c_WL_14 g_arena.p12.c.WL_14
#define g_c_WL_15 g_arena.p12.c.WL_15
#define g_c_W16 g_arena.p12.c.W16
#define g_c_WR_8 g_arena.p12.c.WR_8
#define g_c_WR_9 g_arena.p12.c.WR_9
#define g_c_WR_10 g_arena.p12.c.WR_10
#define g_c_L17_0 g_arena.p12.c.L17_0
#define g_c_L17_1 g_arena.p12.c.L17_1
#define g_c_L17_2 g_arena.p12.c.L17_2
#define g_c_L17_3 g_arena.p12.c.L17_3
#define g_c_L17_4 g_arena.p12.c.L17_4
#define g_c_L17_5 g_arena.p12.c.L17_5
#define g_c_L17_6 g_arena.p12.c.L17_6
#define g_c_L17_7 g_arena.p12.c.L17_7
#define g_c_B01 g_arena.p12.c.B01
#define g_c_D13_ID g_arena.p12.c.D13_ID
#define g_bkt_C6B g_arena.p12.c.BKT_C6B
#define g_bkt_CGIV g_arena.p12.c.BKT_CGIV
#define g_bkt_M54X g_arena.p12.c.BKT_M54X
#define g_bkt_CH54B g_arena.p12.c.BKT_CH54B
#define g_bkt_CH54X g_arena.p12.c.BKT_CH54X
#define g_bkt_orig g_arena.p12.c.BKT_ORIG
#define g_bkt_live g_arena.p12.c.BKT_LV
#define g_bkt_u0 g_arena.p12.c.BKT_U0
#define g_bkt_u1 g_arena.p12.c.BKT_U1
#define g_bkt_u2 g_arena.p12.c.BKT_U2
#define g_bkt_fam g_arena.p12.c.BKT_FAM
#define g_r13_buf g_arena.p12.r13_buf
static u32 g_ncores=0u;static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[32] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[32] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_w7p=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4a=0ULL,g_macro_n_s4b=0ULL,g_macro_n_s4c=0ULL;
static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u;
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
#define R42_V2_P1_QHI_MASK 0x003FFFFFFFFFFFFFULL
R42_V2_P1_AI u64 r42_v2_inc52(u64 x) {
    return (x + 1ULL) & R42_V2_P1_QHI_MASK;
}
static u32 g_p1_dfs_go;
R42_V2_P1_AI void r42_v2_lfsr7_tick(u32 *lf, u64 *hi, u64 cap) {
    u32 x = *lf;
    u32 nx = ((x << 1u) & 0x7Fu) | (((x >> 6u) ^ (x >> 5u)) & 1u);
    *lf = nx;
    if (nx == 1u) {
        u64 h = r42_v2_inc52(*hi);
        *hi = h;
        if (h >= cap) g_p1_dfs_go = 0u;
    }
}
R42_V2_P1_AI u64 r42_v2_onehot_read_u64_32(const u64 tbl[32], u32 idx) {
    u64 acc = 0ULL;
    for (u32 i = 0u; i < 32u; i++) {
        u64 m = 0ULL - (u64)(i == idx);
        acc ^= tbl[i] & m;
    }
    return acc;
}
#define R42_V2_EXT_ARR_LEN 32u
#endif 

#ifndef R42_V2_P2_CUTS_C_INC
#define R42_V2_P2_CUTS_C_INC
#ifndef R42_V2_USE_CSA
#define R42_V2_USE_CSA 0
#endif
#ifndef R42_V2_CIN1_IN_S0
#define R42_V2_CIN1_IN_S0 1
#endif
#define R42_V2_M3_W17   0x00387c00u
#define R42_V2_M3_W19   0x3b800e00u
#define R42_V2_M3_W21   0x07cefff3u
#define R42_V2_M3_W23   0xfe0e5000u
#define R42_V2_M3_W24   0x0070f800u
#define R42_V2_M3_S1W24 0x77001c00u
#define R42_V2_M3_S0W15 0x1dc03800u
#define R42_V2_AI static inline __attribute__((always_inline))
R42_V2_AI u32 r42_v2_rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
R42_V2_AI u32 r42_v2_S0(u32 x) { return r42_v2_rr(x, 2u) ^ r42_v2_rr(x, 13u) ^ r42_v2_rr(x, 22u); }
R42_V2_AI u32 r42_v2_S1(u32 x) { return r42_v2_rr(x, 6u) ^ r42_v2_rr(x, 11u) ^ r42_v2_rr(x, 25u); }
R42_V2_AI u32 r42_v2_s0(u32 x) { return r42_v2_rr(x, 7u) ^ r42_v2_rr(x, 18u) ^ (x >> 3u); }
R42_V2_AI u32 r42_v2_s1(u32 x) { return r42_v2_rr(x, 17u) ^ r42_v2_rr(x, 19u) ^ (x >> 10u); }
R42_V2_AI u32 r42_v2_CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
R42_V2_AI void r42_v2_csa32(u32 a, u32 b, u32 c, u32 *s_o, u32 *co_o) {
    u32 t = a ^ b;
    *s_o = t ^ c;
    *co_o = ((a & b) | (t & c)) << 1u;
}
typedef struct {
    u32 w17, w19, w21, w23, w25;
    u32 s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23;
} r42_v2_lin12_t;
typedef struct {
    u32 a15, b15, c15, e15, f15, g15;
    u32 a16_b0, e16_b0, c26, c27, c28, c29;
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
R42_V2_AI void r42_v2_init_b0_z14z15(u32 c0, u32 c1, u32 c2, u32 w[16]) {
    w[14] = 0u; w[15] = 0u;
    w[13] = c2; w[12] = c1; w[11] = c0;
    w[10] = 0u; w[9] = 0u; w[8] = 0u; w[7] = 0u; w[6] = 0u; w[5] = 0u;
    w[4]  = 0u - w[13];
    w[3]  = 0u - (w[12] + r42_v2_s0(w[4]));
    w[2]  = 0u - (w[11] + r42_v2_s0(w[3]));
    w[1]  = 0u - r42_v2_s0(w[2]);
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
    bh->c26 = r42_v2_s0(b0[11]);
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
    u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
    u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
    u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
    u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
    u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
    u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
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
    { u32 _t1 = sh->c_r19_h + q_hi_shifted + (w19 & R42_V2_M3_W19) + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    { u32 _t1 = (h + 0x2de92c6fu) + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    _V2_RND(w21, 0x4a7484aau);
    { u32 _t1 = h + sh->c_r22_h + q_hi_shifted + r42_v2_S1(e) + r42_v2_CH(e, f, g);
      u32 _xn = a ^ b; u32 _t2 = r42_v2_S0(a) + ((_xn & xab) ^ b);
      xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
    _V2_RND(w23, 0x76f988dau);
    _V2_RND(w24, 0x983e5152u);
    _V2_RND(w25, 0xa831c66du);
    u32 w26 = sh->c26_h + (lq->s1w24 & R42_V2_M3_S1W24) + (w19 & R42_V2_M3_W19);
    _V2_RND(w26, 0xb00327c8u);
    u32 w27 = lq->s1w25 + sh->c27;
    _V2_RND(w27, 0xbf597fc7u);
    u32 w28 = r42_v2_s1(w26) + sh->c28_h + (w21 & R42_V2_M3_W21);
    _V2_RND(w28, 0xc6e00bf3u);
    u32 w29 = r42_v2_s1(w27) + sh->c29_h + q_hi_shifted;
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
    u32 w38 = r42_v2_s1(w36) + w31 + lq->s0w23 + sh->w15_0 + q_hi_shifted;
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
typedef struct {
    u32 a3_full;
    u32 c15, c19, c21, c25, c27;
    u32 ok19, ok21, ok25, ok27, ok32;
} r42_v2_lazy_a3_t;
R42_V2_AI void r42_v2_ensure_15_19(const r42_v2_r41_in_t *in, r42_v2_lazy_a3_t *lz) {
    if (!lz->ok19) {
        u32 co = 0u;
        lz->a3_full |= r42_v2_r41_slice_xp(in, 15u, 19u, lz->c15, &co);
        lz->c19 = co; lz->ok19 = 1u;
    }
}
R42_V2_AI void r42_v2_ensure_19_21(const r42_v2_r41_in_t *in, r42_v2_lazy_a3_t *lz) {
    if (!lz->ok21) {
        r42_v2_ensure_15_19(in, lz);
        u32 co = 0u;
        lz->a3_full |= r42_v2_r41_slice_xp(in, 19u, 21u, lz->c19, &co);
        lz->c21 = co; lz->ok21 = 1u;
    }
}
R42_V2_AI void r42_v2_ensure_21_25(const r42_v2_r41_in_t *in, r42_v2_lazy_a3_t *lz) {
    if (!lz->ok25) {
        r42_v2_ensure_19_21(in, lz);
        u32 co = 0u;
        lz->a3_full |= r42_v2_r41_slice_xp(in, 21u, 25u, lz->c21, &co);
        lz->c25 = co; lz->ok25 = 1u;
    }
}
R42_V2_AI void r42_v2_ensure_25_27(const r42_v2_r41_in_t *in, r42_v2_lazy_a3_t *lz) {
    if (!lz->ok27) {
        r42_v2_ensure_21_25(in, lz);
        u32 co = 0u;
        lz->a3_full |= r42_v2_r41_slice_xp(in, 25u, 27u, lz->c25, &co);
        lz->c27 = co; lz->ok27 = 1u;
    }
}
R42_V2_AI void r42_v2_ensure_27_32(const r42_v2_r41_in_t *in, r42_v2_lazy_a3_t *lz) {
    if (!lz->ok32) {
        r42_v2_ensure_25_27(in, lz);
        lz->a3_full |= r42_v2_r41_slice_xp(in, 27u, 32u, lz->c27, 0);
        lz->ok32 = 1u;
    }
}
#define R42_V2_HA(a,b,s,co)      do{u32 _a=(a),_b=(b);(s)=_a^_b;(co)=_a&_b;}while(0)
#define R42_V2_FA(a,b,c,s,co)    do{u32 _a=(a),_b=(b),_c=(c),_t=_a^_b;(s)=_t^_c;(co)=(_a&_b)|(_t&_c);}while(0)
#define R42_V2_FAC(a,b,c)        (((a)&((b)|(c)))|((b)&(c)))
#define R42_V2_FA_C_P0(sa,sb,n,co) do{u32 _sa=(sa),_sb=(sb),_n=(n);(co)=(_sa&_sb)|_n;}while(0)
#define R42_V2_FAC_W0(sa,n) ((sa) | (n))
#define R42_V2_FAC_W1(sa,n) ((sa) & (n))
#define R42_V2_DEF_STEP_STD(BIT, SG_O, SC_IO, CA_IO, CB_IO, CC_IO, W_O) do { \
    u32 _sg_i,_sc_n,_sa_i,_sb_i,_ca_n,_cb_n,_cc_n; \
    R42_V2_FA((a42>>(BIT))&1u,(cg>>(BIT))&1u,(SC_IO),_sg_i,_sc_n); \
    u32 _m_i=((mx>>(BIT))&(a3>>(BIT)))&1u; \
    u32 _n_i=((ncb>>(BIT))^((cx>>(BIT))&_sg_i))&1u; \
    R42_V2_FA((CA_IO),(CB_IO),(CC_IO),_sa_i,_ca_n); \
    R42_V2_FA((c6e>>(BIT))&1u,(nb42>>(BIT))&1u,_m_i,_sb_i,_cb_n); \
    R42_V2_FA(_sa_i,_sb_i,_n_i,(W_O),_cc_n); \
    (SG_O)=_sg_i;(SC_IO)=_sc_n;(CA_IO)=_ca_n;(CB_IO)=_cb_n;(CC_IO)=_cc_n; \
} while(0)
#define R42_V2_DEF_STEP_W0(BIT, SG_O, SC_IO, CA_IO, CB_IO, CC_IO, W_O) do { \
    u32 _sg_i,_sc_n,_sa_i,_sb_i,_ca_n,_cb_n; \
    R42_V2_FA((a42>>(BIT))&1u,(cg>>(BIT))&1u,(SC_IO),_sg_i,_sc_n); \
    u32 _m_i=((mx>>(BIT))&(a3>>(BIT)))&1u; \
    u32 _n_i=((ncb>>(BIT))^((cx>>(BIT))&_sg_i))&1u; \
    R42_V2_FA((CA_IO),(CB_IO),(CC_IO),_sa_i,_ca_n); \
    R42_V2_FA((c6e>>(BIT))&1u,(nb42>>(BIT))&1u,_m_i,_sb_i,_cb_n); \
    (W_O)=_sa_i^_sb_i^_n_i; \
     \
    (CC_IO)=R42_V2_FAC_W0(_sa_i,_n_i); \
    (SG_O)=_sg_i;(SC_IO)=_sc_n;(CA_IO)=_ca_n;(CB_IO)=_cb_n; \
} while(0)
R42_V2_AI u32 r42_v2_s0_bkt_cin1(
    u32 a3, u32 nb42, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 sgp,
    u32 *cin1_o, u32 *mj4_o, u32 *nc4_o) {
    u32 m0=(mx&a3)&1u,m1=((mx>>1u)&(a3>>1u))&1u,m2=((mx>>2u)&(a3>>2u))&1u,m3=((mx>>3u)&(a3>>3u))&1u,m4=((mx>>4u)&(a3>>4u))&1u;
    u32 n0=(ncb^(cx&sgp))&1u,n1=((ncb>>1u)^((cx>>1u)&(sgp>>1u)))&1u,n2=((ncb>>2u)^((cx>>2u)&(sgp>>2u)))&1u;
    u32 n3=((ncb>>3u)^((cx>>3u)&(sgp>>3u)))&1u,n4=((ncb>>4u)^((cx>>4u)&(sgp>>4u)))&1u;
    u32 ab0,ab1,ab2,ab3,ca0,ca1,ca2,ca3;
    R42_V2_HA(c6e&1u,nb42&1u,ab0,ca0);
    R42_V2_FA((c6e>>1u)&1u,(nb42>>1u)&1u,ca0,ab1,ca1);
    R42_V2_FA((c6e>>2u)&1u,(nb42>>2u)&1u,ca1,ab2,ca2);
    R42_V2_FA((c6e>>3u)&1u,(nb42>>3u)&1u,ca2,ab3,ca3);
    u32 k1=R42_V2_FAC(ab0,m0,n0),s31,k2,s32,k3,s33,k4;
    R42_V2_FA(ab1,m1,n1,s31,k2);
    R42_V2_FA(ab2,m2,n2,s32,k3);
    R42_V2_FA(ab3,m3,n3,s33,k4);
    u32 cr=s31&k1;
    cr=R42_V2_FAC(s32,k2,cr);
    cr=R42_V2_FAC(s33,k3,cr);
    u32 o0=ca3^k4^cr;
    u32 w4=((c6e>>4u)&1u)^((nb42>>4u)&1u)^m4^n4^o0;
    *cin1_o = R42_V2_FAC(ca3, k4, cr);
    *mj4_o = m4; *nc4_o = n4;
    return (w4 ^ 1u) & 1u;
}
R42_V2_AI u32 r42_v2_s1_body_pfa(
    u32 a3, u32 nb42, u32 c6e, u32 mx, u32 ncb, u32 cx,
    u32 sg5, u32 sg6, u32 sg7, u32 sc8, u32 cin1, u32 mj4, u32 nc4,
    u32 *cs_out, u32 *w5_out) {
    u32 _t1,_g1,_t2,_g2,_p3,_c5w,_c6w;
    R42_V2_HA((c6e>>4u)&1u,(nb42>>4u)&1u,_t1,_g1);
    R42_V2_HA(mj4&1u,nc4&1u,_t2,_g2);
    _p3=_t1|_t2;
    u32 _g4=_p3^cin1,_g5=_g2^_g4;_c5w=_g1^_g5;
    u32 _g7=_g2^cin1,_g8=(_g1^1u)&_g5,_g9=_g4|_g7;_c6w=_g8^_g9;
    u32 _m5=((mx>>5u)&(a3>>5u))&1u,_m6=((mx>>6u)&(a3>>6u))&1u,_m7=((mx>>7u)&(a3>>7u))&1u;
    u32 _n5=((ncb>>5u)^((cx>>5u)&sg5))&1u,_n6=((ncb>>6u)^((cx>>6u)&sg6))&1u,_n7=((ncb>>7u)^((cx>>7u)&sg7))&1u;
    u32 _s5a,_c6a,_w5,_c6b,_s6a,_c7a,_s6b,_c7b,_c7c,_s7a,_c8a,_s7b,_c8b,_w7,_c8c;
    R42_V2_FA(_c5w,(c6e>>5u)&1u,(nb42>>5u)&1u,_s5a,_c6a);
    R42_V2_FA(_m5,_n5,_s5a,_w5,_c6b);
    R42_V2_FA(_c6w,_c6a,_c6b,_s6a,_c7a);
    R42_V2_FA((c6e>>6u)&1u,(nb42>>6u)&1u,_m6,_s6b,_c7b);
    _c7c=R42_V2_FAC(_s6a,_s6b,_n6);
    R42_V2_FA(_c7a,_c7b,_c7c,_s7a,_c8a);
    R42_V2_FA((c6e>>7u)&1u,(nb42>>7u)&1u,_m7,_s7b,_c8b);
    _w7 = _s7a ^ _s7b ^ _n7;
    _c8c = R42_V2_FAC_W0(_s7a, _n7);
    *cs_out = (sc8 & 1u) | (_c8a << 1u) | (_c8b << 2u) | (_c8c << 3u);
    *w5_out = _w5;
    return (_w7 ^ 1u) & 1u;
}
R42_V2_AI u32 r42_v2_s3_pfa(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 w5, u32 w8, u32 w10, u32 fam, u32 b0, u32 b1, u32 b2,
    u32 *cs_out, u32 *bs_out, u32 *w12_out, u32 *w13_out) {
    u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg,_w12,_w13,_w14;
    R42_V2_DEF_STEP_STD(12u,_sg,_sc,_ca,_cb,_cc,_w12);
    R42_V2_DEF_STEP_STD(13u,_sg,_sc,_ca,_cb,_cc,_w13);
    R42_V2_DEF_STEP_W0(14u,_sg,_sc,_ca,_cb,_cc,_w14);
    (void)_sg;
    u32 f5=w5^fam,f8=w8^fam,t13=(_w13^fam)^(b0^b2);
    u32 pb=(f8^1u)|((t13^f5)^1u);
    u32 ps_sel=((f8^1u)&b1)|(f8&t13);
    u32 ps=f5&ps_sel&((w10^_w12^b2)^1u);
    *cs_out=_sc|(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
    *bs_out=pb|(ps<<1u);
    *w12_out=_w12;*w13_out=_w13;
    return ((_w14^1u)&(pb|ps))&1u;
}
R42_V2_AI u32 r42_v2_s4a_ee_pfa(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 fam, u32 *cs_out, u32 *bs_out, u32 *f16_out) {
    u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
    u32 _w15,_w16,_w17,_w18,_w19,_w20;
    R42_V2_DEF_STEP_STD(15u,_sg,_sc,_ca,_cb,_cc,_w15);
    R42_V2_DEF_STEP_STD(16u,_sg,_sc,_ca,_cb,_cc,_w16);
    R42_V2_DEF_STEP_STD(17u,_sg,_sc,_ca,_cb,_cc,_w17);
    R42_V2_DEF_STEP_W0(18u,_sg,_sc,_ca,_cb,_cc,_w18);
    u32 f15=_w15^fam,f16=_w16^fam,f17=_w17^fam;
    u32 okb=(f15^1u)&(bs&1u);
    u32 oks=f15&((bs>>1u)&1u)&((f16&f17)^1u);
    if ((_w18 | ((okb | oks) ^ 1u)) != 0u) return 0u;
    R42_V2_DEF_STEP_W0(19u,_sg,_sc,_ca,_cb,_cc,_w19);
    R42_V2_DEF_STEP_W0(20u,_sg,_sc,_ca,_cb,_cc,_w20);
    (void)_sg;
    *cs_out=_sc|(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
    *bs_out=okb|(oks<<1u);
    *f16_out=f16;
    return (((_w19|_w20)^1u)&(okb|oks))&1u;
}
R42_V2_AI u32 r42_v2_s4b_pfa(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 w0, u32 w10, u32 w12, u32 f16, u32 fam, u32 b2,
    u32 *cs_out, u32 *bs_out) {
    u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
    u32 _w21,_w22,_w23,_w24;
    R42_V2_DEF_STEP_STD(21u,_sg,_sc,_ca,_cb,_cc,_w21);
    R42_V2_DEF_STEP_W0(22u,_sg,_sc,_ca,_cb,_cc,_w22);
    R42_V2_DEF_STEP_STD(23u,_sg,_sc,_ca,_cb,_cc,_w23);
    R42_V2_DEF_STEP_W0(24u,_sg,_sc,_ca,_cb,_cc,_w24);
    (void)_sg;
    u32 f21=_w21^fam,f23=_w23^fam;
    u32 okb=(bs&1u)&((f23^w12)^1u);
    u32 oks=((bs>>1u)&1u)&((w10^f23^b2)^1u)&((f16&((f21^w0)^1u))^1u);
    *cs_out=_sc|(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
    *bs_out=okb|(oks<<1u);
    return (((_w22|_w24)^1u)&(okb|oks))&1u;
}
R42_V2_AI u32 r42_v2_s4c_pfa(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 w5, u32 w8, u32 w10, u32 w13, u32 f16, u32 fam, u32 b1, u32 b2) {
    u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
    u32 _w25,_w26,_w27,_w28,_w29,_w30;
    R42_V2_DEF_STEP_STD(25u,_sg,_sc,_ca,_cb,_cc,_w25);
    R42_V2_DEF_STEP_STD(26u,_sg,_sc,_ca,_cb,_cc,_w26);
    R42_V2_DEF_STEP_STD(27u,_sg,_sc,_ca,_cb,_cc,_w27);
    R42_V2_DEF_STEP_STD(28u,_sg,_sc,_ca,_cb,_cc,_w28);
    R42_V2_DEF_STEP_STD(29u,_sg,_sc,_ca,_cb,_cc,_w29);
    R42_V2_DEF_STEP_W0(30u,_sg,_sc,_ca,_cb,_cc,_w30);
    (void)_sg;
    u32 _sg31=((a42>>31u)&1u)^((cg>>31u)&1u)^_sc;
    u32 _m31=((mx>>31u)&(a3>>31u))&1u;
    u32 _n31=((ncb>>31u)^((cx>>31u)&_sg31))&1u;
    u32 _w31=(_ca^_cb^_cc)^(((c6e>>31u)&1u)^((nb42>>31u)&1u))^(_m31^_n31);
    u32 f25=_w25^fam,f27=_w27^fam,f31=_w31^fam;
    u32 f5=w5^fam,f8=w8^fam,f13=w13^fam;
    u32 w26_big=f8&(f5^b1);
    u32 okb=(bs&1u)&((_w26^w26_big)^1u)&((f31^f27^w10)^1u);
    u32 oks=((bs>>1u)&1u)&(_w26^b1)&(w10^f27^b2)&(f31^b2)&((f16&(_w28^f13^1u))^1u);
    u32 z=_w30|(f25^w10)|(_w29^w10);
    return ((z^1u)&(okb|oks))&1u;
}
#define R42_V2_OVF_BYTE_LIVE(LV4, B) ((((LV4) >> ((B) * 8u)) & 0xFFULL) != 0ULL)
R42_V2_AI u32 r42_v2_onehot_read_u32_128(const u32 tbl[128], u32 idx) {
    u32 acc = 0u;
    for (u32 i = 0u; i < 128u; i++) {
        u32 m = 0u - (u32)(i == idx);
        acc ^= tbl[i] & m;
    }
    return acc;
}
R42_V2_AI u8 r42_v2_onehot_read_u8_318(const u8 tbl[318], u32 idx) {
    u32 acc = 0u;
    for (u32 i = 0u; i < 318u; i++) {
        u32 m = 0u - (u32)(i == idx);
        acc ^= ((u32)tbl[i]) & m;
    }
    return (u8)acc;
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
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7){f7_res_t res={0u,0u,0u,0u,0u};
if(d7!=0u)return res;
res.ok=1u;res.wit=0u;res.card=0u;res.m_fix=0u;res.v_fix=0u;return res;}LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id){u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=0u-d15_b;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8] __attribute__((aligned(32))),R[8] __attribute__((aligned(32)));L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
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
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=(WR[7]-WL[7])&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=0u-d15_b;u32 w6_b=g_pp_wf_wit[sv.b01];u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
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
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7);
if(!f7.ok)continue;
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8] __attribute__((aligned(32)))={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;for(u32 di=0u;di<g_ncores;di++){if(g_c_KEY[di]==key)dup=1u;}if(!dup){u32 ci=g_ncores++;u32 _fv_k=(_fam?R42_P2_DW7Z_FV_BASE_1:R42_P2_DW7Z_FV_BASE_0)^(_u0<<24u)^(_u1<<22u)^(_u2<<20u)^(_u3<<18u);g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9[ci]=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14[ci]=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16[ci]=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];g_c_L17_4[ci]=vc.L17[4];g_c_L17_5[ci]=vc.L17[5];g_c_L17_6[ci]=vc.L17[6];g_c_L17_7[ci]=vc.L17[7];g_c_B01[ci]=(u8)sv.b01;g_c_D13_ID[ci]=(u8)d13_id;g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo;static u64 g_p1_q_hi;
static u64 g_win_eq17;static u32 g_p1_lf_q,g_p1_lf_p15,g_p1_lf_p16,g_p1_lf_ex1,g_p1_lf_ahi,g_p1_lf_aexg,g_p1_lf_alo;static u32 g_p1_lf_b4,g_p1_lf_b19,g_p1_lf_b20,g_p1_lf_b23,g_p1_lf_b24,g_p1_lf_b10c,g_p1_lf_b10i,g_p1_lf_d3s;static u64 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_ahi,g_p1_hc_aexg,g_p1_hc_alo;static u64 g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24,g_p1_hc_b10c,g_p1_hc_b10i,g_p1_hc_d3s;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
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
u32 t_vals[16] __attribute__((aligned(32))),t_n0[16] __attribute__((aligned(32))),t_n1[16] __attribute__((aligned(32))),t_d5[16] __attribute__((aligned(32))),nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if((g_pp_img[a]&dk)==0u){for(u32 b=a;b<8u;b++)if((g_pp_img[b]&dk)==0u){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;t_d5[nt]=a;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],scnt=0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z]))scnt++;
if(scnt>0u){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=scnt;g_pp_ht_ab[4384u+nd4]=(u32)g_pp_ht_c[sl];nd4++;}}
(void)t_d5;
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
g_pp_dw_next=0u;g_pp_dw7_p0=0u;g_pp_dw7_p1=0u;g_pp_dw7_p2=0u;g_pp_dw7_p3=0u;
g_pp_w7_p0=0u;g_pp_w7_p1=0u;g_pp_w7_p2=0u;g_pp_w7_p3=0u;}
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
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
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
#define _D3_SG() do{if(!g_p1_dfs_go)return;r42_v2_lfsr7_tick(&g_p1_lf_d3s,&g_p1_hc_d3s,P1_SUB_CAP_D3_STEP);}while(0)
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
if(!g_p1_dfs_go || g_win_eq17 >= P1_SUB_CAP_EQ17){g_p1_dfs_go=0u;return;}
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
#define _W1_EX_BASE(b,elr_w,rh_w,u15_e,u16_e) \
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
#define _W1_ADV00() bool_w1_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _W1_ADV10() bool_w1_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _W1_ADV01() bool_w1_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADV11() bool_w1_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADVEX(u15_e,u16_e) bool_w1_adv_ex1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _W1_CNT(pfx) do{g_p1_##pfx##_lo=bool_lfsr4(g_p1_##pfx##_lo);if(bool_eq4_1(g_p1_##pfx##_lo))g_p1_##pfx##_hi=bool_inc36(g_p1_##pfx##_hi);}while(0)
#define _W1_CNTQ() do{g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=r42_v2_inc52(g_p1_q_hi);}while(0)
#define R42_P4_CNT_B16 1
#define R42_P4_B16_HOOK() do { if (g_p1_dfs_go) { g_p1_q_lo = ((g_p1_q_lo << 1u) & 0xEu) | (((g_p1_q_lo >> 3u) ^ (g_p1_q_lo >> 2u)) & 1u); if (g_p1_q_lo == 1u) { g_p1_q_hi = r42_v2_inc52(g_p1_q_hi); if (g_p1_q_hi >= P1_SUB_CAP_Q_HI) g_p1_dfs_go = 0u; } } } while (0)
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
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_q,&g_p1_hc_q,P1_SUB_CAP_Q);u32 cs = _cs_in;(void)cs;_P4_SQ(g_p4_q);_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_db16=((_dmR^_dmL)^_dcR)^_dcL,_b10=_bok00^_db16,_b11=_b01^_db16;\
if(_bok00 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a00);_m##tag|=1u;_pk##tag|=(u64)_P4_ADV00();}\
if(_b01 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_a10);_m##tag|=2u;_pk##tag|=((u64)_P4_ADV10())<<14u;}\
if(_b10 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);_m##tag|=4u;_pk##tag|=((u64)_P4_ADV01(_dmR,_dmL,_dcR,_dcL))<<28u;}\
if(_b11 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a11);_m##tag|=8u;_pk##tag|=((u64)_P4_ADV11(_dmR,_dmL))<<42u;}}\
for(u32 _k##tag=0u;_k##tag<4u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(u32)((_pk##tag>>(_k##tag*14u))&0x3FFFu);\
u32 _v15##tag=_k##tag&1u,_v16##tag=(_k##tag>>1u)&1u;\
u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b)),_nw16##tag=_w16z##tag|(_v16##tag<<(b));
#define _P4_Q_CLOSE() } } }
#define _P4_P16_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_w16z##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_p16,&g_p1_hc_p16,P1_SUB_CAP_P16);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_p16);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,0u);\
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;\
u32 _dcR=_er13|_neR,_dcL=_el13|_neL,_b10=_bok00^(((_dmR^_dmL)^_dcR)^_dcL);\
if(_bok00 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(_v15f##tag);}\
if(_b10 && g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ahi,&g_p1_hc_ahi,P1_SUB_CAP_AHI);_P4_SQ(g_p4_a01);\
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
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v2_lfsr7_tick(&g_p1_lf_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v2_lfsr7_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,_v16f##tag);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_m##tag|=1u;_pk##tag|=_P4_ADVEX(0u,_v16f##tag);}\
if((_almv##tag&2u)&&_b01&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=r42_v2_opt_adv_ex1_gen(cs,_x0,_x1,_x2,_x3,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u,_v16f##tag)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_P15_CLOSE() } } }
#define _P4_P15_U0_OPEN(tag, b, elr_w, rh_w, allow_m, w15_in, w16_in) \
{u32 _m##tag=0u,_pk##tag=0u,_almv##tag=(allow_m);\
u32 _w15z##tag=(w15_in)&~(1u<<(b)),_nw16##tag=(w16_in)&~(1u<<(b));\
if(g_p1_dfs_go){u32 cs=_cs_in;(void)cs;if(_almv##tag==3u){r42_v2_lfsr7_tick(&g_p1_lf_p15,&g_p1_hc_p15,P1_SUB_CAP_P15);_P4_SQ(g_p4_p15);}else{r42_v2_lfsr7_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);_P4_SQ(g_p4_ex1);}_P4_BASE((b),(elr_w),(rh_w),0u,0u);\
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));\
if((_almv##tag&1u)&&_bok00&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_m##tag|=1u;_pk##tag|=_P4_ADVEX_U0(0u);}\
if((_almv##tag&2u)&&_b01&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);\
u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u);\
_m##tag|=2u;_pk##tag|=opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u)<<14u;}}\
for(u32 _k##tag=0u;_k##tag<2u;_k##tag++){if((_m##tag>>_k##tag)&1u){\
u32 _cs_in=(_pk##tag>>(_k##tag*14u))&0x3FFFu;u32 _v15##tag=_k##tag;u32 _nw15##tag=_w15z##tag|(_v15##tag<<(b));
#define _P4_EX1_OPEN(tag, b, elr_w, rh_w, v15_e, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e),_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,_v16f##tag);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX(_v15f##tag,_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U15_OPEN(tag, b, elr_w, rh_w, u15c, v16_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v16f##tag=(v16_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),(u15c)),_nw16##tag=_P4_SET((w16_in),(b),_v16f##tag);\
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),(u15c),_v16f##tag);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_aexg,&g_p1_hc_aexg,P1_SUB_CAP_AEXG);_P4_SQ(g_p4_aex_g);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U15_##u15c(_v16f##tag);}}\
if(_ok##tag){u32 _cs_in=_ncs##tag;
#define _P4_EX1_U1_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
{u32 _ok##tag=0u,_ncs##tag=0u,_v15f##tag=(v15_e);\
u32 _nw15##tag=_P4_SET((w15_in),(b),_v15f##tag),_nw16##tag=(w16_in)|(1u<<(b));\
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_ex1,&g_p1_hc_ex1,P1_SUB_CAP_EX1);u32 cs=_cs_in;(void)cs;_P4_SQ(g_p4_ex1);_P4_BASE((b),(elr_w),(rh_w),_v15f##tag,1u);\
if(_bok00&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_alo,&g_p1_hc_alo,P1_SUB_CAP_ALO);_P4_SQ(g_p4_aex_u);_ok##tag=1u;_ncs##tag=_P4_ADVEX_U1(_v15f##tag);}}\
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
u32 _elf = _el0,_rhf = _rh0;if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b4,&g_p1_hc_b4,P1_SUB_CAP_B4);u32 _dlf = _fam ? g_pp_d15_diff : 0u;_elf = _el0 - _dlf;_rhf = _rh0 - _dlf;}
_P4_Q_OPEN(5,5u,_elf,_rhf,_nw154,_nw164)
u32 _u1 = _v155 ^ 1u;
_P4_Q_OPEN(6,6u,_elf,_rhf,_nw155,_nw165)
_P4_P16_OPEN(7,7u,_elf,_rhf,_fam,_nw156,_nw166)
_P4_P16_OPEN(8,8u,_elf,_rhf,_fam ^ 1u,_nw157,_nw167)
_P4_P16_OPEN(9,9u,_elf,_rhf,_fam,_nw158,_nw168)
{u16 _dk=(u16)(_cs_in|(_fam<<14u)|(_u3<<15u));u32 _dh=0u,_ht21=0u;
if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b10c,&g_p1_hc_b10c,P1_SUB_CAP_B10C);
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
u32 _el3_ = _elf,_rh3_ = _rhf;if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b19,&g_p1_hc_b19,P1_SUB_CAP_B19);_el3_ = _elf -(_u3 ?(1u << 19u): 0u);_rh3_ = _rhf -(_u3 ?(1u << 19u): 0u);}
_P4_EX1_U15_OPEN(19,19u,_el3_,_rh3_,1,((_nw1618 >> 10u)& 1u),_nw1518,_nw1618)
_P4_Q_OPEN(20,20u,_el3_,_rh3_,_nw1519,_nw1619)
u32 _u2 = _v1520 ^ 1u;
u32 _ui2 = _u3 |(_u2 << 1u);
u32 _el32_ = _el3_,_rh32_ = _rh3_;if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b20,&g_p1_hc_b20,P1_SUB_CAP_B20);_el32_ = _el3_ -(_u2 ?(1u << 21u): 0u);_rh32_ = _rh3_ -(_u2 ?(1u << 21u): 0u);}
_ht21=1u;
_P4_P15_OPEN(21,21u,_el32_,_rh32_,((_nw1620 & 1u)^ 1u ^ _fam),3u,_nw1520,_nw1620)
u32 _u0 =(((_nw1521 >> 12u)& 1u)^ _v1521 ^ _u1 ^ _fam ^ 1u);
_P4_P16_OPEN(22,22u,_el32_,_rh32_,(_u1 ^ 1u),_nw1521,_nw1621)
u32 _ui3 = _ui2 |(_u1 << 2u);
u32 _el321_ = _el32_,_rh321_ = _rh32_;if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b23,&g_p1_hc_b23,P1_SUB_CAP_B23);_el321_ = _el32_ -(_u1 ?(1u << 23u): 0u);_rh321_ = _rh32_ -(_u1 ?(1u << 23u): 0u);}
_P4_EX1_OPEN(23,23u,_el321_,_rh321_,(((_nw1522 >> 12u)& 1u)^ 1u ^ _fam),(((_nw1622 >> 6u)& 1u)^ _u2),_nw1522,_nw1622)
_P4_P16_OPEN(24,24u,_el321_,_rh321_,(_u0 ^ 1u),_nw1523,_nw1623)
u32 _ui = _ui3 |(_u0 << 3u);
u32 _elfu = _el321_,_rhfu = _rh321_;if(g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b24,&g_p1_hc_b24,P1_SUB_CAP_B24);_elfu = _el321_ -(_u0 ?(1u << 25u): 0u);_rhfu = _rh321_ -(_u0 ?(1u << 25u): 0u);}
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
if(!_dh&&!_ht21&&g_p1_dfs_go){r42_v2_lfsr7_tick(&g_p1_lf_b10i,&g_p1_hc_b10i,P1_SUB_CAP_B10I);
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
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_dfs_go=1u;g_p1_q_lo=1u;g_p1_q_hi=0ULL;g_win_eq17=0ULL;g_p1_lf_q=1u;g_p1_lf_p15=1u;g_p1_lf_p16=1u;g_p1_lf_ex1=1u;g_p1_lf_ahi=1u;g_p1_lf_aexg=1u;g_p1_lf_alo=1u;g_p1_lf_b4=1u;g_p1_lf_b19=1u;g_p1_lf_b20=1u;g_p1_lf_b23=1u;g_p1_lf_b24=1u;g_p1_lf_b10c=1u;g_p1_lf_b10i=1u;g_p1_lf_d3s=1u;g_p1_hc_q=0ULL;g_p1_hc_p15=0ULL;g_p1_hc_p16=0ULL;g_p1_hc_ex1=0ULL;g_p1_hc_ahi=0ULL;g_p1_hc_aexg=0ULL;g_p1_hc_alo=0ULL;g_p1_hc_b4=0ULL;g_p1_hc_b19=0ULL;g_p1_hc_b20=0ULL;g_p1_hc_b23=0ULL;g_p1_hc_b24=0ULL;g_p1_hc_b10c=0ULL;g_p1_hc_b10i=0ULL;g_p1_hc_d3s=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();for(u32 _oi=0u;_oi<10u;_oi++){if(P1_SUB_STOP())break;switch(_oi){case 0u:bool_unpack_r42_outer_0();break;case 1u:bool_unpack_r42_outer_1();break;case 2u:bool_unpack_r42_outer_2();break;case 3u:bool_unpack_r42_outer_3();break;case 4u:bool_unpack_r42_outer_4();break;case 5u:bool_unpack_r42_outer_5();break;case 6u:bool_unpack_r42_outer_6();break;case 7u:bool_unpack_r42_outer_7();break;case 8u:bool_unpack_r42_outer_8();break;default:bool_unpack_r42_outer_9();break;}phase1_eval_outer();}}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();lo++;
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
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core,u32 ci){
if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
g_macro_n_w16++;
u32 s6_0=g_c_S6_0[ci],s6_1=g_c_S6_1[ci],s6_2=g_c_S6_2[ci],s6_3=g_c_S6_3[ci];
u32 s6_4=g_c_S6_4[ci],s6_5=g_c_S6_5[ci],s6_6=g_c_S6_6[ci],s6_7=g_c_S6_7[ci];
u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
blk16_t mr;for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];
u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
u32 w6p=g_c_WL_6[ci]+d_w6,w7p=g_c_WL_7[ci]+d_w7;
u32 _bi_c=(u32)g_c_B01[ci],_fm_c=(_bi_c>>4u)&1u;
u32 d15_c=(_fm_c?g_pp_d15_b1:g_pp_d15_b0)+(((_bi_c>>3u)&1u)<<25u)+(((_bi_c>>2u)&1u)<<23u)+(((_bi_c>>1u)&1u)<<21u)+((_bi_c&1u)<<19u),d6_c=0u-d15_c;
if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p;
ml.w[8]=g_c_WL_8[ci];mr.w[8]=g_c_WR_8[ci];ml.w[9]=g_c_WL_9[ci];mr.w[9]=g_c_WR_9[ci];
ml.w[10]=g_c_WL_10[ci];mr.w[10]=g_c_WR_10[ci];
u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
ml.w[11]=g_c_WL_11[ci];mr.w[11]=ml.w[11]+dw11_k;
ml.w[12]=g_c_WL_12[ci];mr.w[12]=ml.w[12]+R42_DW12;
u32 d13_id=(u32)g_c_D13_ID[ci],d13_v=g_pp_d13[d13_id];
ml.w[13]=g_c_WL_13[ci];mr.w[13]=ml.w[13]+d13_v;
ml.w[14]=g_c_WL_14[ci];mr.w[14]=ml.w[14]+R42_DW14;
ml.w[15]=g_c_WL_15[ci];mr.w[15]=ml.w[15]+d15_c;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^R42_W17_L;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-R42_W17_L;
u32 a17_v=g_c_L17_0[ci]+dw17_a,e17_v=g_c_L17_4[ci]+dw17_a;
u32 t1_18v=g_c_L17_7[ci]+S1(e17_v)+CH(e17_v,g_c_L17_5[ci],g_c_L17_6[ci])+SHA256_K_18;
u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1[ci],g_c_L17_2[ci]);
u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3[ci]+t1_18v;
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
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1,u32 ci){
u32 a9=g_c_S6_0[ci],a8=g_c_S6_1[ci],a7=g_c_S6_2[ci],a6=g_c_S6_3[ci];
u32 a5=g_c_S6_4[ci]-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5[ci]-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
u32 w16=s1(g_c_WL_14[ci])+g_c_WL_9[ci]+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16[ci];
if(w16!=w16_core)return 0u;
return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
#define R42_BKT_B      64u
#define R42_BKT_C      4u
#define R42_BKT_O      62u
#define R42_BKT_SLOTS  318u
#define R42_BKT_NW     5u
ALWAYS_INLINE u32 bool_add_u8_cmp_s1(u64 *acc,u32 cnt){u64 v = *acc +(u64)cnt;if(v >= R42_CAP_S1_MACRO){*acc = R42_CAP_S1_MACRO;return 0u;}*acc = v;return 1u;}
ALWAYS_INLINE u32 bool_add_u8_cmp_s2(u64 *acc,u32 cnt){u64 v = *acc +(u64)cnt;if(v >= R42_CAP_S2_MACRO){*acc = R42_CAP_S2_MACRO;return 0u;}*acc = v;return 1u;}
ALWAYS_INLINE u32 bool_add_u8_cmp_s3(u64 *acc,u32 cnt){u64 v = *acc +(u64)cnt;if(v >= R42_CAP_S3_MACRO){*acc = R42_CAP_S3_MACRO;return 0u;}*acc = v;return 1u;}
ALWAYS_INLINE u32 bool_inc_cmp_s4a(u64 *acc){u64 v = *acc + 1ULL;if(v >= R42_CAP_S4A_MACRO){*acc = R42_CAP_S4A_MACRO;return 0u;}*acc = v;return 1u;}
ALWAYS_INLINE u32 bool_inc_cmp_s4b(u64 *acc){u64 v = *acc + 1ULL;if(v >= R42_CAP_S4B_MACRO){*acc = R42_CAP_S4B_MACRO;return 0u;}*acc = v;return 1u;}
ALWAYS_INLINE u32 bool_inc_cmp_s4c(u64 *acc){u64 v = *acc + 1ULL;if(v >= R42_CAP_S4C_MACRO){*acc = R42_CAP_S4C_MACRO;return 0u;}*acc = v;return 1u;}
_Static_assert(R42_MAX_CORES <= 255u,"8-bit n1_loc/n2_loc/n3_loc requires M_max <= 255");
_Static_assert(R42_CAP_S1_MACRO <= 0x3ffffffffffULL,"CAP_S1 exceeds 42b mask");
_Static_assert(R42_CAP_S2_MACRO <= 0x1ffffffffffULL,"CAP_S2 exceeds 41b mask");
_Static_assert(R42_CAP_S3_MACRO <= 0x3fffffffffULL,"CAP_S3 exceeds 38b mask");
_Static_assert(R42_CAP_S4A_MACRO <= 0x1fffffffffULL,"CAP_S4A exceeds 37b mask");
_Static_assert(R42_CAP_S4B_MACRO <= 0x3ffffffffULL,"CAP_S4B exceeds 34b mask");
_Static_assert(R42_CAP_S4C_MACRO <= 0x7fffffffULL,"CAP_S4C exceeds 31b mask");
#define R42_P2_BKT_B 64
#define R42_P2_BKT_C 4
#define R42_P2_BKT_O 62
#define R42_P2_S3_TO_S4C_NOINLINE 0
#define R42_P2_ENABLE_LANE_EVAL 1
#ifndef R42_P2_B64_LOWERED_1F38115E_C_INC
#define R42_P2_B64_LOWERED_1F38115E_C_INC
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R42_P2_BKT_B
#define R42_P2_BKT_B 64
#endif
#ifndef R42_P2_BKT_C
#define R42_P2_BKT_C 4
#endif
#ifndef R42_P2_BKT_O
#define R42_P2_BKT_O 62
#endif
#define R42_P2_BKT_SLOTS ((R42_P2_BKT_B) * (R42_P2_BKT_C) + (R42_P2_BKT_O))
#define R42_P2_BKT_NW    (((R42_P2_BKT_SLOTS) + 63) / 64)
#if (R42_P2_BKT_B != 64) && (R42_P2_BKT_B != 128)
#error "R42_P2_BKT_B must be 64 or 128"
#endif
#if (R42_P2_BKT_C < 1) || (R42_P2_BKT_C > 8)
#error "R42_P2_BKT_C must be in 1..8"
#endif
#if (R42_P2_BKT_O < 0) || (R42_P2_BKT_O > 64)
#error "R42_P2_BKT_O must be in 0..64"
#endif
#ifndef R42_P2_BKT_C6B
#define R42_P2_BKT_C6B   g_bkt_C6B
#endif
#ifndef R42_P2_BKT_CGIV
#define R42_P2_BKT_CGIV  g_bkt_CGIV
#endif
#ifndef R42_P2_BKT_M54X
#define R42_P2_BKT_M54X  g_bkt_M54X
#endif
#ifndef R42_P2_BKT_CH54B
#define R42_P2_BKT_CH54B g_bkt_CH54B
#endif
#ifndef R42_P2_BKT_CH54X
#define R42_P2_BKT_CH54X g_bkt_CH54X
#endif
#ifndef R42_P2_BKT_LIVE
#define R42_P2_BKT_LIVE  g_bkt_live
#endif
#ifndef R42_P2_BKT_FAM
#define R42_P2_BKT_FAM   g_bkt_fam
#endif
#ifndef R42_P2_BKT_U0
#define R42_P2_BKT_U0    g_bkt_u0
#endif
#ifndef R42_P2_BKT_U1
#define R42_P2_BKT_U1    g_bkt_u1
#endif
#ifndef R42_P2_BKT_U2
#define R42_P2_BKT_U2    g_bkt_u2
#endif
#ifndef R42_P2_S3_TO_S4C_NOINLINE
#define R42_P2_S3_TO_S4C_NOINLINE 0
#endif
#ifndef R42_P2_S3_ATTR
#if R42_P2_S3_TO_S4C_NOINLINE
#define R42_P2_S3_ATTR static __attribute__((noinline))
#else
#define R42_P2_S3_ATTR ALWAYS_INLINE
#endif
#endif
#define _DW2_HA(a,b,s,co)   do{u32 _a=(a),_b=(b);(s)=_a^_b;(co)=_a&_b;}while(0)
#define _DW2_FA(a,b,c,s,co) do{u32 _a=(a),_b=(b),_c=(c),_t=_a^_b;(s)=_t^_c;(co)=(_a&_b)|(_t&_c);}while(0)
#define _DW2_FAC(a,b,c)     (((a)&((b)|(c)))|((b)&(c)))
#define _DW2_B4_Z3_G7(g1, g2, p3, cin1, c5w_o, c6w_o) do { \
u32 _g4 =(p3)^(cin1);\
u32 _g5 =(g2)^ _g4;\
(c5w_o)=(g1)^ _g5;\
u32 _g7 =(g2)^(cin1);\
u32 _g8 =((g1)^ 1u)& _g5;\
u32 _g9 = _g4 | _g7;\
(c6w_o)= _g8 ^ _g9;\
}while(0)
#define _DW2_DEF_STEP(BIT, SG_O, SC_IO, CA_IO, CB_IO, CC_IO, W_O) do { \
u32 _sg_i,_sc_n,_sa_i,_sb_i,_ca_n,_cb_n,_cc_n;\
_DW2_FA((a42>>(BIT))&1u,(cg>>(BIT))&1u,(SC_IO),_sg_i,_sc_n);\
u32 _m_i =((mx>>(BIT))&(a3>>(BIT)))&1u;\
u32 _n_i =((ncb>>(BIT))^((cx>>(BIT))&_sg_i))&1u;\
_DW2_FA((CA_IO),(CB_IO),(CC_IO),_sa_i,_ca_n);\
_DW2_FA((c6e>>(BIT))&1u,(nb42>>(BIT))&1u,_m_i,_sb_i,_cb_n);\
_DW2_FA(_sa_i,_sb_i,_n_i,(W_O),_cc_n);\
(SG_O)= _sg_i;(SC_IO)= _sc_n;(CA_IO)= _ca_n;(CB_IO)= _cb_n;(CC_IO)= _cc_n;\
}while(0)
ALWAYS_INLINE u32 r42_p2_dw7z_fv6(u32 fam,u32 u0,u32 u1,u32 u2,u32 u3){
return((fam & 1u)? R42_P2_DW7Z_FV_BASE_1 : R42_P2_DW7Z_FV_BASE_0)
^((u0 & 1u)<< 24u)^((u1 & 1u)<< 22u)^((u2 & 1u)<< 20u)^((u3 & 1u)<< 18u);
}
ALWAYS_INLINE u32 r42_p2_dw7z_d15(u32 fam,u32 u0,u32 u1,u32 u2,u32 u3){
return((fam & 1u)? g_pp_d15_b1 : g_pp_d15_b0)
+((u0 & 1u)<< 25u)+((u1 & 1u)<< 23u)+((u2 & 1u)<< 21u)+((u3 & 1u)<< 19u);
}
ALWAYS_INLINE u32 bool_dw7z_v2_s0_bkt(
u32 a3,u32 nb42,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 sgp,
u32 *cab_o,u32 *c34_o,u32 *cr_o,u32 *mj4_o,u32 *nc4_o){
u32 m0=(mx&a3)&1u,m1=((mx>>1u)&(a3>>1u))&1u,m2=((mx>>2u)&(a3>>2u))&1u,m3=((mx>>3u)&(a3>>3u))&1u,m4=((mx>>4u)&(a3>>4u))&1u;
u32 n0=(ncb^(cx&sgp))&1u,n1=((ncb>>1u)^((cx>>1u)&(sgp>>1u)))&1u,n2=((ncb>>2u)^((cx>>2u)&(sgp>>2u)))&1u;
u32 n3=((ncb>>3u)^((cx>>3u)&(sgp>>3u)))&1u,n4=((ncb>>4u)^((cx>>4u)&(sgp>>4u)))&1u;
u32 ab0,ab1,ab2,ab3,ca0,ca1,ca2,ca3;
_DW2_HA(c6e&1u,nb42&1u,ab0,ca0);
_DW2_FA((c6e>>1u)&1u,(nb42>>1u)&1u,ca0,ab1,ca1);
_DW2_FA((c6e>>2u)&1u,(nb42>>2u)&1u,ca1,ab2,ca2);
_DW2_FA((c6e>>3u)&1u,(nb42>>3u)&1u,ca2,ab3,ca3);
u32 k1=_DW2_FAC(ab0,m0,n0),s31,k2,s32,k3,s33,k4;
_DW2_FA(ab1,m1,n1,s31,k2);
_DW2_FA(ab2,m2,n2,s32,k3);
_DW2_FA(ab3,m3,n3,s33,k4);
u32 cr = s31 & k1;
cr = _DW2_FAC(s32,k2,cr);
cr = _DW2_FAC(s33,k3,cr);
u32 o0 = ca3 ^ k4 ^ cr;
u32 w4 =((c6e>>4u)&1u)^((nb42>>4u)&1u)^ m4 ^ n4 ^ o0;
*cab_o=ca3;*c34_o=k4;*cr_o=cr;*mj4_o=m4;*nc4_o=n4;
return(w4 ^ 1u)& 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s0_nobkt(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 *sc5_o,u32 *cab_o,u32 *c34_o,u32 *cr_o,u32 *mj4_o,u32 *nc4_o){
u32 sg0,sc1,sg1,sc2,sg2,sc3,sg3,sc4,sg4,sc5;
_DW2_HA(a42&1u,cg&1u,sg0,sc1);
_DW2_FA((a42>>1u)&1u,(cg>>1u)&1u,sc1,sg1,sc2);
_DW2_FA((a42>>2u)&1u,(cg>>2u)&1u,sc2,sg2,sc3);
_DW2_FA((a42>>3u)&1u,(cg>>3u)&1u,sc3,sg3,sc4);
_DW2_FA((a42>>4u)&1u,(cg>>4u)&1u,sc4,sg4,sc5);
*sc5_o = sc5;
return bool_dw7z_v2_s0_bkt(a3,nb42,mx,ncb,cx,c6e,
sg0|(sg1<<1u)|(sg2<<2u)|(sg3<<3u)|(sg4<<4u),cab_o,c34_o,cr_o,mj4_o,nc4_o);
}
#define _DW2_S1_BODY(sg5, sg6, sg7, sc8, cin1_expr) do { \
u32 _t1,_g1,_t2,_g2,_p3,_c5w,_c6w;\
_DW2_HA((c6e>>4u)&1u,(nb42>>4u)&1u,_t1,_g1);\
_DW2_HA(mj4&1u,nc4&1u,_t2,_g2);\
_p3 = _t1 | _t2;\
u32 _c1 =(cin1_expr);\
_DW2_B4_Z3_G7(_g1,_g2,_p3,_c1,_c5w,_c6w);\
u32 _m5=((mx>>5u)&(a3>>5u))&1u,_m6=((mx>>6u)&(a3>>6u))&1u,_m7=((mx>>7u)&(a3>>7u))&1u;\
u32 _n5=((ncb>>5u)^((cx>>5u)&(sg5)))&1u,_n6=((ncb>>6u)^((cx>>6u)&(sg6)))&1u,_n7=((ncb>>7u)^((cx>>7u)&(sg7)))&1u;\
u32 _s5a,_c6a,_w5,_c6b,_s6a,_c7a,_s6b,_c7b,_c7c,_s7a,_c8a,_s7b,_c8b,_w7,_c8c;\
_DW2_FA(_c5w,(c6e>>5u)&1u,(nb42>>5u)&1u,_s5a,_c6a);\
_DW2_FA(_m5,_n5,_s5a,_w5,_c6b);\
_DW2_FA(_c6w,_c6a,_c6b,_s6a,_c7a);\
_DW2_FA((c6e>>6u)&1u,(nb42>>6u)&1u,_m6,_s6b,_c7b);\
_c7c = _DW2_FAC(_s6a,_s6b,_n6);\
_DW2_FA(_c7a,_c7b,_c7c,_s7a,_c8a);\
_DW2_FA((c6e>>7u)&1u,(nb42>>7u)&1u,_m7,_s7b,_c8b);\
_DW2_FA(_s7a,_s7b,_n7,_w7,_c8c);\
*cs_out =((sc8)&1u)|(_c8a<<1u)|(_c8b<<2u)|(_c8c<<3u);\
*w5_out = _w5;\
return(_w7 ^ 1u)& 1u;\
}while(0)
ALWAYS_INLINE u32 bool_dw7z_v2_s1_pc_b64_defco1(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 sc6,u32 sgp,u32 ca3,u32 k4,u32 cr,u32 mj4,u32 nc4,
u32 *cs_out,u32 *w5_out){
u32 _sg6,_sc7,_sg7,_sc8;
_DW2_FA((a42>>6u)&1u,(cg>>6u)&1u,sc6,_sg6,_sc7);
_DW2_FA((a42>>7u)&1u,(cg>>7u)&1u,_sc7,_sg7,_sc8);
_DW2_S1_BODY((sgp>>5u)&1u,_sg6,_sg7,_sc8,_DW2_FAC(ca3&1u,k4&1u,cr&1u));
}
ALWAYS_INLINE u32 bool_dw7z_v2_s1_pc_b128_defco1(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 sc7,u32 sgp,u32 ca3,u32 k4,u32 cr,u32 mj4,u32 nc4,
u32 *cs_out,u32 *w5_out){
u32 _sg7,_sc8;
_DW2_FA((a42>>7u)&1u,(cg>>7u)&1u,sc7,_sg7,_sc8);
_DW2_S1_BODY((sgp>>5u)&1u,(sgp>>6u)&1u,_sg7,_sc8,_DW2_FAC(ca3&1u,k4&1u,cr&1u));
}
ALWAYS_INLINE u32 bool_dw7z_v2_s1_pc_nobkt_defco1(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 sc5,u32 ca3,u32 k4,u32 cr,u32 mj4,u32 nc4,
u32 *cs_out,u32 *w5_out){
u32 _sg5,_sc6,_sg6,_sc7,_sg7,_sc8;
_DW2_FA((a42>>5u)&1u,(cg>>5u)&1u,sc5,_sg5,_sc6);
_DW2_FA((a42>>6u)&1u,(cg>>6u)&1u,_sc6,_sg6,_sc7);
_DW2_FA((a42>>7u)&1u,(cg>>7u)&1u,_sc7,_sg7,_sc8);
_DW2_S1_BODY(_sg5,_sg6,_sg7,_sc8,_DW2_FAC(ca3&1u,k4&1u,cr&1u));
}
ALWAYS_INLINE u32 bool_dw7z_v2_s2a_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 w5,u32 fam,u32 b1,u32 b2,
u32 *cs_out,u32 *w8_out){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg,_w8,_w9;
_DW2_DEF_STEP(8u,_sg,_sc,_ca,_cb,_cc,_w8);
_DW2_DEF_STEP(9u,_sg,_sc,_ca,_cb,_cc,_w9);
(void)_sg;
u32 f5 = w5 ^ fam,f8 = _w8 ^ fam,f9 = _w9 ^ fam;
u32 ok = f8 ?((f9 ^ f5 ^ b2 ^ 1u)& 1u):(((f5 ^ b1)^ 1u)& f9);
*cs_out = _sc |(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
*w8_out = _w8;
return ok & 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s2b_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 w5,u32 w8,u32 fam,u32 b1,
u32 *cs_out,u32 *w10_out){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg,_w10,_w11;
_DW2_DEF_STEP(10u,_sg,_sc,_ca,_cb,_cc,_w10);
_DW2_DEF_STEP(11u,_sg,_sc,_ca,_cb,_cc,_w11);
(void)_sg;
u32 f5 = w5 ^ fam,f8 = w8 ^ fam,f11 = _w11 ^ fam;
u32 ok = f11 ^(f8 &(f5 ^ b1));
*cs_out = _sc |(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
*w10_out = _w10;
return ok & 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v3_s3_nocls_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 w5,u32 w8,u32 w10,u32 fam,u32 b0,u32 b1,u32 b2,
u32 *cs_out,u32 *bs_out,u32 *w12_out,u32 *w13_out){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg,_w12,_w13,_w14;
_DW2_DEF_STEP(12u,_sg,_sc,_ca,_cb,_cc,_w12);
_DW2_DEF_STEP(13u,_sg,_sc,_ca,_cb,_cc,_w13);
_DW2_DEF_STEP(14u,_sg,_sc,_ca,_cb,_cc,_w14);
(void)_sg;
u32 f5 = w5 ^ fam,f8 = w8 ^ fam,t13 =(_w13 ^ fam)^(b0 ^ b2);
u32 pb =(f8 ^ 1u)|((t13 ^ f5)^ 1u);
u32 ps_sel =((f8 ^ 1u)& b1)|(f8 & t13);
u32 ps = f5 & ps_sel &((w10 ^ _w12 ^ b2)^ 1u);
*cs_out = _sc |(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
*bs_out = pb |(ps << 1u);
*w12_out = _w12;
*w13_out = _w13;
return((_w14 ^ 1u)&(pb | ps))& 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v3_s4a_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 fam,u32 *cs_out,u32 *bs_out,u32 *f16_out){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
u32 _w15,_w16,_w17,_w18,_w19,_w20;
_DW2_DEF_STEP(15u,_sg,_sc,_ca,_cb,_cc,_w15);
_DW2_DEF_STEP(16u,_sg,_sc,_ca,_cb,_cc,_w16);
_DW2_DEF_STEP(17u,_sg,_sc,_ca,_cb,_cc,_w17);
_DW2_DEF_STEP(18u,_sg,_sc,_ca,_cb,_cc,_w18);
_DW2_DEF_STEP(19u,_sg,_sc,_ca,_cb,_cc,_w19);
_DW2_DEF_STEP(20u,_sg,_sc,_ca,_cb,_cc,_w20);
(void)_sg;
u32 f15 = _w15 ^ fam,f16 = _w16 ^ fam,f17 = _w17 ^ fam;
u32 z = _w18 | _w19 | _w20;
u32 okb =(f15 ^ 1u)&(bs & 1u);
u32 oks = f15 &((bs >> 1u)& 1u)&((f16 & f17)^ 1u);
*cs_out = _sc |(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
*bs_out = okb |(oks << 1u);
*f16_out = f16;
return((z ^ 1u)&(okb | oks))& 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v3_s4b_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 w0,u32 w10,u32 w12,u32 f16,u32 fam,u32 b2,
u32 *cs_out,u32 *bs_out){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
u32 _w21,_w22,_w23,_w24;
_DW2_DEF_STEP(21u,_sg,_sc,_ca,_cb,_cc,_w21);
_DW2_DEF_STEP(22u,_sg,_sc,_ca,_cb,_cc,_w22);
_DW2_DEF_STEP(23u,_sg,_sc,_ca,_cb,_cc,_w23);
_DW2_DEF_STEP(24u,_sg,_sc,_ca,_cb,_cc,_w24);
(void)_sg;
u32 f21 = _w21 ^ fam,f23 = _w23 ^ fam;
u32 okb =(bs & 1u)&((f23 ^ w12)^ 1u);
u32 oks =((bs >> 1u)& 1u)&((w10 ^ f23 ^ b2)^ 1u)&((f16 &((f21 ^ w0)^ 1u))^ 1u);
*cs_out = _sc |(_ca<<1u)|(_cb<<2u)|(_cc<<3u);
*bs_out = okb |(oks << 1u);
return(((_w22 | _w24)^ 1u)&(okb | oks))& 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v3_s4c_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 w5,u32 w8,u32 w10,u32 w13,u32 f16,u32 fam,u32 b1,u32 b2){
u32 _sc=cs&1u,_ca=(cs>>1u)&1u,_cb=(cs>>2u)&1u,_cc=(cs>>3u)&1u,_sg;
u32 _w25,_w26,_w27,_w28,_w29,_w30;
_DW2_DEF_STEP(25u,_sg,_sc,_ca,_cb,_cc,_w25);
_DW2_DEF_STEP(26u,_sg,_sc,_ca,_cb,_cc,_w26);
_DW2_DEF_STEP(27u,_sg,_sc,_ca,_cb,_cc,_w27);
_DW2_DEF_STEP(28u,_sg,_sc,_ca,_cb,_cc,_w28);
_DW2_DEF_STEP(29u,_sg,_sc,_ca,_cb,_cc,_w29);
_DW2_DEF_STEP(30u,_sg,_sc,_ca,_cb,_cc,_w30);
(void)_sg;
u32 _sg31 =((a42>>31u)&1u)^((cg>>31u)&1u)^ _sc;
u32 _m31 =((mx>>31u)&(a3>>31u))&1u;
u32 _n31 =((ncb>>31u)^((cx>>31u)&_sg31))&1u;
u32 _w31 =(_ca ^ _cb ^ _cc)^(((c6e>>31u)&1u)^((nb42>>31u)&1u))^(_m31 ^ _n31);
u32 f25 = _w25 ^ fam,f27 = _w27 ^ fam,f31 = _w31 ^ fam;
u32 f5 = w5 ^ fam,f8 = w8 ^ fam,f13 = w13 ^ fam;
u32 w26_big = f8 &(f5 ^ b1);
u32 okb =(bs & 1u)&((_w26 ^ w26_big)^ 1u)&((f31 ^ f27 ^ w10)^ 1u);
u32 oks =((bs >> 1u)& 1u)&(_w26 ^ b1)&(w10 ^ f27 ^ b2)&(f31 ^ b2)&((f16 &(_w28 ^ f13 ^ 1u))^ 1u);
u32 z = _w30 |(f25 ^ w10)|(_w29 ^ w10);
return((z ^ 1u)&(okb | oks))& 1u;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s3_nocls_def(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 w5,u32 w8,u32 w10,u32 fam,u32 b0,u32 b1,u32 b2,
u32 *cs_out,u32 *bs_out,u32 *w12_out,u32 *w13_out){
u32 _cs3,ok = bool_dw7z_v3_s3_nocls_def(a3,nb42,a42,cg,mx,ncb,cx,c6e,cs,w5,w8,w10,fam,b0,b1,b2,&_cs3,bs_out,w12_out,w13_out);
u32 _s15,_co15;_DW2_FA((_cs3>>1u)&1u,(_cs3>>2u)&1u,(_cs3>>3u)&1u,_s15,_co15);
*cs_out =(_cs3 & 1u)|(_s15 << 1u)|(_co15 << 2u);
return ok;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s4a(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 fam,u32 *cs_out,u32 *bs_out,u32 *f16_out){
u32 _cs4,ok = bool_dw7z_v3_s4a_def(a3,nb42,a42,cg,mx,ncb,cx,c6e,cs & 7u,bs,fam,&_cs4,bs_out,f16_out);
u32 _s21,_co21;_DW2_FA((_cs4>>1u)&1u,(_cs4>>2u)&1u,(_cs4>>3u)&1u,_s21,_co21);
*cs_out =(_cs4 & 1u)|(_s21 << 1u)|(_co21 << 2u);
return ok;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s4b(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 w0,u32 w10,u32 w12,u32 f16,u32 fam,u32 b2,
u32 *cs_out,u32 *bs_out){
u32 _cs4,ok = bool_dw7z_v3_s4b_def(a3,nb42,a42,cg,mx,ncb,cx,c6e,cs & 7u,bs,w0,w10,w12,f16,fam,b2,&_cs4,bs_out);
u32 _s25,_co25;_DW2_FA((_cs4>>1u)&1u,(_cs4>>2u)&1u,(_cs4>>3u)&1u,_s25,_co25);
*cs_out =(_cs4 & 1u)|(_s25 << 1u)|(_co25 << 2u);
return ok;
}
ALWAYS_INLINE u32 bool_dw7z_v2_s4c(
u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,
u32 cs,u32 bs,u32 w5,u32 w8,u32 w10,u32 w13,u32 f16,u32 fam,u32 b1,u32 b2){
return bool_dw7z_v3_s4c_def(a3,nb42,a42,cg,mx,ncb,cx,c6e,cs & 7u,bs,w5,w8,w10,w13,f16,fam,b1,b2);
}
#define _DW_SG_PRE_B64(a3_lo15) \
const u32 _xlo =(a3_lo15)& 7u,_xhi =((a3_lo15)>> 3u)& 7u;\
u32 _lo_sg0;{_lo_sg0 =(((_xlo)&7u));}\
u32 _lo_sg1;{u32 _s0=((_xlo>>0u)&1u)^1u,_c1=((_xlo>>0u)&1u);u32 _s1=((_xlo>>1u)&1u)^_c1,_c2=((_xlo>>1u)&1u)&_c1;u32 _s2=((_xlo>>2u)&1u)^_c2;_lo_sg1 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg2;{u32 _s0=((_xlo>>0u)&1u),_c1=0u;u32 _s1=((_xlo>>1u)&1u)^_c1^1u,_c2=((_xlo>>1u)&1u)|_c1;u32 _s2=((_xlo>>2u)&1u)^_c2;_lo_sg2 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg3;{u32 _s0=((_xlo>>0u)&1u)^1u,_c1=((_xlo>>0u)&1u);u32 _s1=((_xlo>>1u)&1u)^_c1^1u,_c2=((_xlo>>1u)&1u)|_c1;u32 _s2=((_xlo>>2u)&1u)^_c2;_lo_sg3 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg4;{u32 _s0=((_xlo>>0u)&1u),_c1=0u;u32 _s1=((_xlo>>1u)&1u)^_c1,_c2=((_xlo>>1u)&1u)&_c1;u32 _s2=((_xlo>>2u)&1u)^_c2^1u;_lo_sg4 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg5;{u32 _s0=((_xlo>>0u)&1u)^1u,_c1=((_xlo>>0u)&1u);u32 _s1=((_xlo>>1u)&1u)^_c1,_c2=((_xlo>>1u)&1u)&_c1;u32 _s2=((_xlo>>2u)&1u)^_c2^1u;_lo_sg5 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg6;{u32 _s0=((_xlo>>0u)&1u),_c1=0u;u32 _s1=((_xlo>>1u)&1u)^_c1^1u,_c2=((_xlo>>1u)&1u)|_c1;u32 _s2=((_xlo>>2u)&1u)^_c2^1u;_lo_sg6 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _lo_sg7;{u32 _s0=((_xlo>>0u)&1u)^1u,_c1=((_xlo>>0u)&1u);u32 _s1=((_xlo>>1u)&1u)^_c1^1u,_c2=((_xlo>>1u)&1u)|_c1;u32 _s2=((_xlo>>2u)&1u)^_c2^1u;_lo_sg7 =(_s0|(_s1<<1u)|(_s2<<2u));}\
u32 _hi_sg0_0,_hi_sc0_0;{_hi_sg0_0 =(((_xhi)&7u))<< 3u;_hi_sc0_0 = 0u;}\
u32 _hi_sg0_1,_hi_sc0_1;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg0_1 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_1 = _c3;}\
u32 _hi_sg0_2,_hi_sc0_2;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg0_2 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_2 = _c3;}\
u32 _hi_sg0_3,_hi_sc0_3;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg0_3 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_3 = _c3;}\
u32 _hi_sg0_4,_hi_sc0_4;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg0_4 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_4 = _c3;}\
u32 _hi_sg0_5,_hi_sc0_5;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg0_5 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_5 = _c3;}\
u32 _hi_sg0_6,_hi_sc0_6;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg0_6 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_6 = _c3;}\
u32 _hi_sg0_7,_hi_sc0_7;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg0_7 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc0_7 = _c3;}\
u32 _hi_sg1_0,_hi_sc1_0;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg1_0 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_0 = _c3;}\
u32 _hi_sg1_1,_hi_sc1_1;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg1_1 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_1 = _c3;}\
u32 _hi_sg1_2,_hi_sc1_2;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2,_c3=((_xhi>>2u)&1u)&_c2;_hi_sg1_2 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_2 = _c3;}\
u32 _hi_sg1_3,_hi_sc1_3;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg1_3 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_3 = _c3;}\
u32 _hi_sg1_4,_hi_sc1_4;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1,_c2=((_xhi>>1u)&1u)&_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg1_4 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_4 = _c3;}\
u32 _hi_sg1_5,_hi_sc1_5;{u32 _s0=((_xhi>>0u)&1u),_c1=0u;u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg1_5 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_5 = _c3;}\
u32 _hi_sg1_6,_hi_sc1_6;{u32 _s0=((_xhi>>0u)&1u)^1u,_c1=((_xhi>>0u)&1u);u32 _s1=((_xhi>>1u)&1u)^_c1^1u,_c2=((_xhi>>1u)&1u)|_c1;u32 _s2=((_xhi>>2u)&1u)^_c2^1u,_c3=((_xhi>>2u)&1u)|_c2;_hi_sg1_6 =(_s0|(_s1<<1u)|(_s2<<2u))<< 3u;_hi_sc1_6 = _c3;}\
u32 _hi_sg1_7,_hi_sc1_7;{_hi_sg1_7 =(_xhi & 7u)<< 3u;_hi_sc1_7 = 1u;}\
const u32 _xl0 = _xlo & 1u,_xl1 =(_xlo >> 1u)& 1u,_xl2 =(_xlo >> 2u)& 1u;\
const u32 _xa12 = _xl2 & _xl1,_xo12 = _xl2 | _xl1;\
const u32 _cl_1 = _xa12 & _xl0,_cl_2 = _xa12,_cl_3 = _xl2 &(_xl1 | _xl0),_cl_4 = _xl2;\
const u32 _cl_5 = _xl2 |(_xl1 & _xl0),_cl_6 = _xo12,_cl_7 = _xo12 | _xl0;
#ifdef R42_P2_ENABLE_LANE_EVAL
ALWAYS_INLINE u32 r42_p2_b64_eval_q_slots(const r42_v2_r41_in_t*in,u64 hit[R42_P2_BKT_NW],r42_v2_lazy_a3_t*lz_out,u32*n1_out,u32*n2_out,u32*n3_out){
u32 c15=0u;
u32 a3_lo15=r42_v2_r41_slice_xp(in,0u,15u,0u,&c15);
u32 nb42=in->nb42;
r42_v2_lazy_a3_t lz={a3_lo15,c15,0u,0u,0u,0u,0u,0u,0u,0u,0u};
u32 n1_loc=0u,n2_loc=0u,n3_loc=0u;
hit[0]=0ULL;hit[1]=0ULL;hit[2]=0ULL;hit[3]=0ULL;hit[4]=0ULL;
_DW_SG_PRE_B64(a3_lo15)
u32 _c6e=0u,_cg=0u,_mx=0u,_ncb=0u,_cx=0u,_sgp=0u,_sc=0u,_kw=0u,_sh=0u,_ov=0u,_ret=0u,_sl_sgp=0u,_sl_sc=0u,_fl=0u;
#define _LV R42_P2_BKT_LIVE
#define _CB R42_P2_BKT_C6B
#define _CG R42_P2_BKT_CGIV
#define _MX R42_P2_BKT_M54X
#define _NB R42_P2_BKT_CH54B
#define _CX R42_P2_BKT_CH54X
#define _FM R42_P2_BKT_FAM
#define _U0 R42_P2_BKT_U0
#define _U1 R42_P2_BKT_U1
#define _U2 R42_P2_BKT_U2
#define _SB(k,h,i) if((_LV[k]>>h##u)&1ULL){_c6e=_CB[i];_cg=_CG[i];_mx=_MX[i];_ncb=_NB[i];_cx=_CX[i];_fl=(u32)(((_FM[k]>>h##u)&1ULL)|(((_U0[k]>>h##u)&1ULL)<<1u)|(((_U1[k]>>h##u)&1ULL)<<2u)|(((_U2[k]>>h##u)&1ULL)<<3u));_sgp=_sl_sgp;_sc=_sl_sc;_kw=k##u;_sh=h##u;_ov=0u;_ret=(i)+1u;goto _de;_dr##i:;}
#define _SO(k,h,i) if((_LV[k]>>h##u)&1ULL){_c6e=_CB[i];_cg=_CG[i];_mx=_MX[i];_ncb=_NB[i];_cx=_CX[i];_fl=(u32)(((_FM[k]>>h##u)&1ULL)|(((_U0[k]>>h##u)&1ULL)<<1u)|(((_U1[k]>>h##u)&1ULL)<<2u)|(((_U2[k]>>h##u)&1ULL)<<3u));_kw=k##u;_sh=h##u;_ov=1u;_ret=(i)+1u;goto _de;_dr##i:;}
_sl_sgp=_lo_sg0|_hi_sg0_0;_sl_sc=_hi_sc0_0;
_SB(0,0,0)_SB(0,1,1)_SB(0,2,2)_SB(0,3,3)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_1?_hi_sc1_0:_hi_sc0_0;
_SB(0,4,4)_SB(0,5,5)_SB(0,6,6)_SB(0,7,7)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_2?_hi_sc1_0:_hi_sc0_0;
_SB(0,8,8)_SB(0,9,9)_SB(0,10,10)_SB(0,11,11)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_3?_hi_sc1_0:_hi_sc0_0;
_SB(0,12,12)_SB(0,13,13)_SB(0,14,14)_SB(0,15,15)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_4?_hi_sc1_0:_hi_sc0_0;
_SB(0,16,16)_SB(0,17,17)_SB(0,18,18)_SB(0,19,19)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_5?_hi_sc1_0:_hi_sc0_0;
_SB(0,20,20)_SB(0,21,21)_SB(0,22,22)_SB(0,23,23)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_6?_hi_sc1_0:_hi_sc0_0;
_SB(0,24,24)_SB(0,25,25)_SB(0,26,26)_SB(0,27,27)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_0:_hi_sg0_0);_sl_sc=_cl_7?_hi_sc1_0:_hi_sc0_0;
_SB(0,28,28)_SB(0,29,29)_SB(0,30,30)_SB(0,31,31)
_sl_sgp=_lo_sg0|_hi_sg0_1;_sl_sc=_hi_sc0_1;
_SB(0,32,32)_SB(0,33,33)_SB(0,34,34)_SB(0,35,35)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_1?_hi_sc1_1:_hi_sc0_1;
_SB(0,36,36)_SB(0,37,37)_SB(0,38,38)_SB(0,39,39)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_2?_hi_sc1_1:_hi_sc0_1;
_SB(0,40,40)_SB(0,41,41)_SB(0,42,42)_SB(0,43,43)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_3?_hi_sc1_1:_hi_sc0_1;
_SB(0,44,44)_SB(0,45,45)_SB(0,46,46)_SB(0,47,47)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_4?_hi_sc1_1:_hi_sc0_1;
_SB(0,48,48)_SB(0,49,49)_SB(0,50,50)_SB(0,51,51)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_5?_hi_sc1_1:_hi_sc0_1;
_SB(0,52,52)_SB(0,53,53)_SB(0,54,54)_SB(0,55,55)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_6?_hi_sc1_1:_hi_sc0_1;
_SB(0,56,56)_SB(0,57,57)_SB(0,58,58)_SB(0,59,59)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_1:_hi_sg0_1);_sl_sc=_cl_7?_hi_sc1_1:_hi_sc0_1;
_SB(0,60,60)_SB(0,61,61)_SB(0,62,62)_SB(0,63,63)
_sl_sgp=_lo_sg0|_hi_sg0_2;_sl_sc=_hi_sc0_2;
_SB(1,0,64)_SB(1,1,65)_SB(1,2,66)_SB(1,3,67)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_1?_hi_sc1_2:_hi_sc0_2;
_SB(1,4,68)_SB(1,5,69)_SB(1,6,70)_SB(1,7,71)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_2?_hi_sc1_2:_hi_sc0_2;
_SB(1,8,72)_SB(1,9,73)_SB(1,10,74)_SB(1,11,75)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_3?_hi_sc1_2:_hi_sc0_2;
_SB(1,12,76)_SB(1,13,77)_SB(1,14,78)_SB(1,15,79)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_4?_hi_sc1_2:_hi_sc0_2;
_SB(1,16,80)_SB(1,17,81)_SB(1,18,82)_SB(1,19,83)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_5?_hi_sc1_2:_hi_sc0_2;
_SB(1,20,84)_SB(1,21,85)_SB(1,22,86)_SB(1,23,87)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_6?_hi_sc1_2:_hi_sc0_2;
_SB(1,24,88)_SB(1,25,89)_SB(1,26,90)_SB(1,27,91)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_2:_hi_sg0_2);_sl_sc=_cl_7?_hi_sc1_2:_hi_sc0_2;
_SB(1,28,92)_SB(1,29,93)_SB(1,30,94)_SB(1,31,95)
_sl_sgp=_lo_sg0|_hi_sg0_3;_sl_sc=_hi_sc0_3;
_SB(1,32,96)_SB(1,33,97)_SB(1,34,98)_SB(1,35,99)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_1?_hi_sc1_3:_hi_sc0_3;
_SB(1,36,100)_SB(1,37,101)_SB(1,38,102)_SB(1,39,103)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_2?_hi_sc1_3:_hi_sc0_3;
_SB(1,40,104)_SB(1,41,105)_SB(1,42,106)_SB(1,43,107)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_3?_hi_sc1_3:_hi_sc0_3;
_SB(1,44,108)_SB(1,45,109)_SB(1,46,110)_SB(1,47,111)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_4?_hi_sc1_3:_hi_sc0_3;
_SB(1,48,112)_SB(1,49,113)_SB(1,50,114)_SB(1,51,115)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_5?_hi_sc1_3:_hi_sc0_3;
_SB(1,52,116)_SB(1,53,117)_SB(1,54,118)_SB(1,55,119)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_6?_hi_sc1_3:_hi_sc0_3;
_SB(1,56,120)_SB(1,57,121)_SB(1,58,122)_SB(1,59,123)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_3:_hi_sg0_3);_sl_sc=_cl_7?_hi_sc1_3:_hi_sc0_3;
_SB(1,60,124)_SB(1,61,125)_SB(1,62,126)_SB(1,63,127)
_sl_sgp=_lo_sg0|_hi_sg0_4;_sl_sc=_hi_sc0_4;
_SB(2,0,128)_SB(2,1,129)_SB(2,2,130)_SB(2,3,131)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_1?_hi_sc1_4:_hi_sc0_4;
_SB(2,4,132)_SB(2,5,133)_SB(2,6,134)_SB(2,7,135)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_2?_hi_sc1_4:_hi_sc0_4;
_SB(2,8,136)_SB(2,9,137)_SB(2,10,138)_SB(2,11,139)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_3?_hi_sc1_4:_hi_sc0_4;
_SB(2,12,140)_SB(2,13,141)_SB(2,14,142)_SB(2,15,143)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_4?_hi_sc1_4:_hi_sc0_4;
_SB(2,16,144)_SB(2,17,145)_SB(2,18,146)_SB(2,19,147)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_5?_hi_sc1_4:_hi_sc0_4;
_SB(2,20,148)_SB(2,21,149)_SB(2,22,150)_SB(2,23,151)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_6?_hi_sc1_4:_hi_sc0_4;
_SB(2,24,152)_SB(2,25,153)_SB(2,26,154)_SB(2,27,155)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_4:_hi_sg0_4);_sl_sc=_cl_7?_hi_sc1_4:_hi_sc0_4;
_SB(2,28,156)_SB(2,29,157)_SB(2,30,158)_SB(2,31,159)
_sl_sgp=_lo_sg0|_hi_sg0_5;_sl_sc=_hi_sc0_5;
_SB(2,32,160)_SB(2,33,161)_SB(2,34,162)_SB(2,35,163)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_1?_hi_sc1_5:_hi_sc0_5;
_SB(2,36,164)_SB(2,37,165)_SB(2,38,166)_SB(2,39,167)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_2?_hi_sc1_5:_hi_sc0_5;
_SB(2,40,168)_SB(2,41,169)_SB(2,42,170)_SB(2,43,171)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_3?_hi_sc1_5:_hi_sc0_5;
_SB(2,44,172)_SB(2,45,173)_SB(2,46,174)_SB(2,47,175)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_4?_hi_sc1_5:_hi_sc0_5;
_SB(2,48,176)_SB(2,49,177)_SB(2,50,178)_SB(2,51,179)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_5?_hi_sc1_5:_hi_sc0_5;
_SB(2,52,180)_SB(2,53,181)_SB(2,54,182)_SB(2,55,183)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_6?_hi_sc1_5:_hi_sc0_5;
_SB(2,56,184)_SB(2,57,185)_SB(2,58,186)_SB(2,59,187)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_5:_hi_sg0_5);_sl_sc=_cl_7?_hi_sc1_5:_hi_sc0_5;
_SB(2,60,188)_SB(2,61,189)_SB(2,62,190)_SB(2,63,191)
_sl_sgp=_lo_sg0|_hi_sg0_6;_sl_sc=_hi_sc0_6;
_SB(3,0,192)_SB(3,1,193)_SB(3,2,194)_SB(3,3,195)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_1?_hi_sc1_6:_hi_sc0_6;
_SB(3,4,196)_SB(3,5,197)_SB(3,6,198)_SB(3,7,199)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_2?_hi_sc1_6:_hi_sc0_6;
_SB(3,8,200)_SB(3,9,201)_SB(3,10,202)_SB(3,11,203)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_3?_hi_sc1_6:_hi_sc0_6;
_SB(3,12,204)_SB(3,13,205)_SB(3,14,206)_SB(3,15,207)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_4?_hi_sc1_6:_hi_sc0_6;
_SB(3,16,208)_SB(3,17,209)_SB(3,18,210)_SB(3,19,211)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_5?_hi_sc1_6:_hi_sc0_6;
_SB(3,20,212)_SB(3,21,213)_SB(3,22,214)_SB(3,23,215)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_6?_hi_sc1_6:_hi_sc0_6;
_SB(3,24,216)_SB(3,25,217)_SB(3,26,218)_SB(3,27,219)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_6:_hi_sg0_6);_sl_sc=_cl_7?_hi_sc1_6:_hi_sc0_6;
_SB(3,28,220)_SB(3,29,221)_SB(3,30,222)_SB(3,31,223)
_sl_sgp=_lo_sg0|_hi_sg0_7;_sl_sc=_hi_sc0_7;
_SB(3,32,224)_SB(3,33,225)_SB(3,34,226)_SB(3,35,227)
_sl_sgp=_lo_sg1|(_cl_1?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_1?_hi_sc1_7:_hi_sc0_7;
_SB(3,36,228)_SB(3,37,229)_SB(3,38,230)_SB(3,39,231)
_sl_sgp=_lo_sg2|(_cl_2?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_2?_hi_sc1_7:_hi_sc0_7;
_SB(3,40,232)_SB(3,41,233)_SB(3,42,234)_SB(3,43,235)
_sl_sgp=_lo_sg3|(_cl_3?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_3?_hi_sc1_7:_hi_sc0_7;
_SB(3,44,236)_SB(3,45,237)_SB(3,46,238)_SB(3,47,239)
_sl_sgp=_lo_sg4|(_cl_4?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_4?_hi_sc1_7:_hi_sc0_7;
_SB(3,48,240)_SB(3,49,241)_SB(3,50,242)_SB(3,51,243)
_sl_sgp=_lo_sg5|(_cl_5?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_5?_hi_sc1_7:_hi_sc0_7;
_SB(3,52,244)_SB(3,53,245)_SB(3,54,246)_SB(3,55,247)
_sl_sgp=_lo_sg6|(_cl_6?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_6?_hi_sc1_7:_hi_sc0_7;
_SB(3,56,248)_SB(3,57,249)_SB(3,58,250)_SB(3,59,251)
_sl_sgp=_lo_sg7|(_cl_7?_hi_sg1_7:_hi_sg0_7);_sl_sc=_cl_7?_hi_sc1_7:_hi_sc0_7;
_SB(3,60,252)_SB(3,61,253)_SB(3,62,254)_SB(3,63,255)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],0u)){_SO(4,0,256)_SO(4,1,257)_SO(4,2,258)_SO(4,3,259)_SO(4,4,260)_SO(4,5,261)_SO(4,6,262)_SO(4,7,263)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],1u)){_SO(4,8,264)_SO(4,9,265)_SO(4,10,266)_SO(4,11,267)_SO(4,12,268)_SO(4,13,269)_SO(4,14,270)_SO(4,15,271)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],2u)){_SO(4,16,272)_SO(4,17,273)_SO(4,18,274)_SO(4,19,275)_SO(4,20,276)_SO(4,21,277)_SO(4,22,278)_SO(4,23,279)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],3u)){_SO(4,24,280)_SO(4,25,281)_SO(4,26,282)_SO(4,27,283)_SO(4,28,284)_SO(4,29,285)_SO(4,30,286)_SO(4,31,287)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],4u)){_SO(4,32,288)_SO(4,33,289)_SO(4,34,290)_SO(4,35,291)_SO(4,36,292)_SO(4,37,293)_SO(4,38,294)_SO(4,39,295)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],5u)){_SO(4,40,296)_SO(4,41,297)_SO(4,42,298)_SO(4,43,299)_SO(4,44,300)_SO(4,45,301)_SO(4,46,302)_SO(4,47,303)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],6u)){_SO(4,48,304)_SO(4,49,305)_SO(4,50,306)_SO(4,51,307)_SO(4,52,308)_SO(4,53,309)_SO(4,54,310)_SO(4,55,311)
if(R42_V2_OVF_BYTE_LIVE(_LV[4],7u)){_SO(4,56,312)_SO(4,57,313)_SO(4,58,314)_SO(4,59,315)_SO(4,60,316)_SO(4,61,317)}}}}}}}}
goto _dd;
_de:{
u32 _ca3=0u,_k4=0u,_cr=0u,_cin1=0u,_m4=0u,_n4=0u,_cs1=0u,_w5=0u,_s0o=0u,_s1o=0u,_sgp0=0u;
if(!_ov){_sgp0=_sgp&1u;
#if R42_V2_CIN1_IN_S0
_s0o=r42_v2_s0_bkt_cin1(a3_lo15,nb42,_mx,_ncb,_cx,_c6e,_sgp,&_cin1,&_m4,&_n4);if(_s0o){n1_loc=(n1_loc+1u)&0xffu;u32 _sg6,_sc7,_sg7,_sc8;R42_V2_FA((a3_lo15>>6u)&1u,(_cg>>6u)&1u,_sc,_sg6,_sc7);R42_V2_FA((a3_lo15>>7u)&1u,(_cg>>7u)&1u,_sc7,_sg7,_sc8);_s1o=r42_v2_s1_body_pfa(a3_lo15,nb42,_c6e,_mx,_ncb,_cx,(_sgp>>5u)&1u,_sg6,_sg7,_sc8,_cin1,_m4,_n4,&_cs1,&_w5);}
#else
_s0o=bool_dw7z_v2_s0_bkt(a3_lo15,nb42,_mx,_ncb,_cx,_c6e,_sgp,&_ca3,&_k4,&_cr,&_m4,&_n4);if(_s0o){n1_loc=(n1_loc+1u)&0xffu;u32 _sg6,_sc7,_sg7,_sc8;R42_V2_FA((a3_lo15>>6u)&1u,(_cg>>6u)&1u,_sc,_sg6,_sc7);R42_V2_FA((a3_lo15>>7u)&1u,(_cg>>7u)&1u,_sc7,_sg7,_sc8);_s1o=r42_v2_s1_body_pfa(a3_lo15,nb42,_c6e,_mx,_ncb,_cx,(_sgp>>5u)&1u,_sg6,_sg7,_sc8,_DW2_FAC(_ca3&1u,_k4&1u,_cr&1u),_m4,_n4,&_cs1,&_w5);}
#endif
}else{u32 _sc5=0u;_sgp0=(a3_lo15^_cg)&1u;_s0o=bool_dw7z_v2_s0_nobkt(a3_lo15,nb42,a3_lo15,_cg,_mx,_ncb,_cx,_c6e,&_sc5,&_ca3,&_k4,&_cr,&_m4,&_n4);if(_s0o){n1_loc=(n1_loc+1u)&0xffu;u32 _sg5,_sc6,_sg6,_sc7,_sg7,_sc8;R42_V2_FA((a3_lo15>>5u)&1u,(_cg>>5u)&1u,_sc5,_sg5,_sc6);R42_V2_FA((a3_lo15>>6u)&1u,(_cg>>6u)&1u,_sc6,_sg6,_sc7);R42_V2_FA((a3_lo15>>7u)&1u,(_cg>>7u)&1u,_sc7,_sg7,_sc8);_s1o=r42_v2_s1_body_pfa(a3_lo15,nb42,_c6e,_mx,_ncb,_cx,_sg5,_sg6,_sg7,_sc8,_DW2_FAC(_ca3&1u,_k4&1u,_cr&1u),_m4,_n4,&_cs1,&_w5);}}
if(_s1o){n2_loc=(n2_loc+1u)&0xffu;u32 _fam=_fl&1u,_u0=(_fl>>1u)&1u,_u1=(_fl>>2u)&1u,_u2=(_fl>>3u)&1u,_b1=_u1^_fam,_cs2a=0u,_w8=0u;
if(bool_dw7z_v2_s2a_def(a3_lo15,nb42,a3_lo15,_cg,_mx,_ncb,_cx,_c6e,_cs1,_w5,_fam,_b1,_u2,&_cs2a,&_w8)){u32 _cs2b=0u,_w10=0u;
if(bool_dw7z_v2_s2b_def(a3_lo15,nb42,a3_lo15,_cg,_mx,_ncb,_cx,_c6e,_cs2a,_w5,_w8,_fam,_b1,&_cs2b,&_w10)){u32 _cs3=0u,_bs3=0u,_w12=0u,_w13=0u;
if(r42_v2_s3_pfa(a3_lo15,nb42,a3_lo15,_cg,_mx,_ncb,_cx,_c6e,_cs2b,_w5,_w8,_w10,_fam,_u0,_b1,_u2,&_cs3,&_bs3,&_w12,&_w13)){n3_loc=(n3_loc+1u)&0xffu;
if(bool_inc_cmp_s4a(&g_macro_n_s4a)){r42_v2_ensure_15_19(in,&lz);r42_v2_ensure_19_21(in,&lz);u32 _cs4a=0u,_bs4a=0u,_f16=0u;
if(r42_v2_s4a_ee_pfa(lz.a3_full,nb42,lz.a3_full,_cg,_mx,_ncb,_cx,_c6e,_cs3,_bs3,_fam,&_cs4a,&_bs4a,&_f16)&&bool_inc_cmp_s4b(&g_macro_n_s4b)){r42_v2_ensure_21_25(in,&lz);u32 _w0=(_c6e^nb42^(_mx&lz.a3_full)^(_ncb^(_cx&_sgp0)))&1u,_cs4b=0u,_bs4b=0u;
if(r42_v2_s4b_pfa(lz.a3_full,nb42,lz.a3_full,_cg,_mx,_ncb,_cx,_c6e,_cs4a,_bs4a,_w0,_w10,_w12,_f16,_fam,_u2,&_cs4b,&_bs4b)&&bool_inc_cmp_s4c(&g_macro_n_s4c)){r42_v2_ensure_25_27(in,&lz);r42_v2_ensure_27_32(in,&lz);
if(r42_v2_s4c_pfa(lz.a3_full,nb42,lz.a3_full,_cg,_mx,_ncb,_cx,_c6e,_cs4b,_bs4b,_w5,_w8,_w10,_w13,_f16,_fam,_b1,_u2)){u64 _hm=1ULL<<_sh;switch(_kw){case 0u:hit[0]|=_hm;break;case 1u:hit[1]|=_hm;break;case 2u:hit[2]|=_hm;break;case 3u:hit[3]|=_hm;break;default:hit[4]|=_hm;break;}}}}}}}}}
switch(_ret){
case 1u:goto _dr0;case 2u:goto _dr1;case 3u:goto _dr2;case 4u:goto _dr3;case 5u:goto _dr4;case 6u:goto _dr5;case 7u:goto _dr6;case 8u:goto _dr7;case 9u:goto _dr8;case 10u:goto _dr9;case 11u:goto _dr10;case 12u:goto _dr11;case 13u:goto _dr12;case 14u:goto _dr13;case 15u:goto _dr14;case 16u:goto _dr15;
case 17u:goto _dr16;case 18u:goto _dr17;case 19u:goto _dr18;case 20u:goto _dr19;case 21u:goto _dr20;case 22u:goto _dr21;case 23u:goto _dr22;case 24u:goto _dr23;case 25u:goto _dr24;case 26u:goto _dr25;case 27u:goto _dr26;case 28u:goto _dr27;case 29u:goto _dr28;case 30u:goto _dr29;case 31u:goto _dr30;case 32u:goto _dr31;
case 33u:goto _dr32;case 34u:goto _dr33;case 35u:goto _dr34;case 36u:goto _dr35;case 37u:goto _dr36;case 38u:goto _dr37;case 39u:goto _dr38;case 40u:goto _dr39;case 41u:goto _dr40;case 42u:goto _dr41;case 43u:goto _dr42;case 44u:goto _dr43;case 45u:goto _dr44;case 46u:goto _dr45;case 47u:goto _dr46;case 48u:goto _dr47;
case 49u:goto _dr48;case 50u:goto _dr49;case 51u:goto _dr50;case 52u:goto _dr51;case 53u:goto _dr52;case 54u:goto _dr53;case 55u:goto _dr54;case 56u:goto _dr55;case 57u:goto _dr56;case 58u:goto _dr57;case 59u:goto _dr58;case 60u:goto _dr59;case 61u:goto _dr60;case 62u:goto _dr61;case 63u:goto _dr62;case 64u:goto _dr63;
case 65u:goto _dr64;case 66u:goto _dr65;case 67u:goto _dr66;case 68u:goto _dr67;case 69u:goto _dr68;case 70u:goto _dr69;case 71u:goto _dr70;case 72u:goto _dr71;case 73u:goto _dr72;case 74u:goto _dr73;case 75u:goto _dr74;case 76u:goto _dr75;case 77u:goto _dr76;case 78u:goto _dr77;case 79u:goto _dr78;case 80u:goto _dr79;
case 81u:goto _dr80;case 82u:goto _dr81;case 83u:goto _dr82;case 84u:goto _dr83;case 85u:goto _dr84;case 86u:goto _dr85;case 87u:goto _dr86;case 88u:goto _dr87;case 89u:goto _dr88;case 90u:goto _dr89;case 91u:goto _dr90;case 92u:goto _dr91;case 93u:goto _dr92;case 94u:goto _dr93;case 95u:goto _dr94;case 96u:goto _dr95;
case 97u:goto _dr96;case 98u:goto _dr97;case 99u:goto _dr98;case 100u:goto _dr99;case 101u:goto _dr100;case 102u:goto _dr101;case 103u:goto _dr102;case 104u:goto _dr103;case 105u:goto _dr104;case 106u:goto _dr105;case 107u:goto _dr106;case 108u:goto _dr107;case 109u:goto _dr108;case 110u:goto _dr109;case 111u:goto _dr110;case 112u:goto _dr111;
case 113u:goto _dr112;case 114u:goto _dr113;case 115u:goto _dr114;case 116u:goto _dr115;case 117u:goto _dr116;case 118u:goto _dr117;case 119u:goto _dr118;case 120u:goto _dr119;case 121u:goto _dr120;case 122u:goto _dr121;case 123u:goto _dr122;case 124u:goto _dr123;case 125u:goto _dr124;case 126u:goto _dr125;case 127u:goto _dr126;case 128u:goto _dr127;
case 129u:goto _dr128;case 130u:goto _dr129;case 131u:goto _dr130;case 132u:goto _dr131;case 133u:goto _dr132;case 134u:goto _dr133;case 135u:goto _dr134;case 136u:goto _dr135;case 137u:goto _dr136;case 138u:goto _dr137;case 139u:goto _dr138;case 140u:goto _dr139;case 141u:goto _dr140;case 142u:goto _dr141;case 143u:goto _dr142;case 144u:goto _dr143;
case 145u:goto _dr144;case 146u:goto _dr145;case 147u:goto _dr146;case 148u:goto _dr147;case 149u:goto _dr148;case 150u:goto _dr149;case 151u:goto _dr150;case 152u:goto _dr151;case 153u:goto _dr152;case 154u:goto _dr153;case 155u:goto _dr154;case 156u:goto _dr155;case 157u:goto _dr156;case 158u:goto _dr157;case 159u:goto _dr158;case 160u:goto _dr159;
case 161u:goto _dr160;case 162u:goto _dr161;case 163u:goto _dr162;case 164u:goto _dr163;case 165u:goto _dr164;case 166u:goto _dr165;case 167u:goto _dr166;case 168u:goto _dr167;case 169u:goto _dr168;case 170u:goto _dr169;case 171u:goto _dr170;case 172u:goto _dr171;case 173u:goto _dr172;case 174u:goto _dr173;case 175u:goto _dr174;case 176u:goto _dr175;
case 177u:goto _dr176;case 178u:goto _dr177;case 179u:goto _dr178;case 180u:goto _dr179;case 181u:goto _dr180;case 182u:goto _dr181;case 183u:goto _dr182;case 184u:goto _dr183;case 185u:goto _dr184;case 186u:goto _dr185;case 187u:goto _dr186;case 188u:goto _dr187;case 189u:goto _dr188;case 190u:goto _dr189;case 191u:goto _dr190;case 192u:goto _dr191;
case 193u:goto _dr192;case 194u:goto _dr193;case 195u:goto _dr194;case 196u:goto _dr195;case 197u:goto _dr196;case 198u:goto _dr197;case 199u:goto _dr198;case 200u:goto _dr199;case 201u:goto _dr200;case 202u:goto _dr201;case 203u:goto _dr202;case 204u:goto _dr203;case 205u:goto _dr204;case 206u:goto _dr205;case 207u:goto _dr206;case 208u:goto _dr207;
case 209u:goto _dr208;case 210u:goto _dr209;case 211u:goto _dr210;case 212u:goto _dr211;case 213u:goto _dr212;case 214u:goto _dr213;case 215u:goto _dr214;case 216u:goto _dr215;case 217u:goto _dr216;case 218u:goto _dr217;case 219u:goto _dr218;case 220u:goto _dr219;case 221u:goto _dr220;case 222u:goto _dr221;case 223u:goto _dr222;case 224u:goto _dr223;
case 225u:goto _dr224;case 226u:goto _dr225;case 227u:goto _dr226;case 228u:goto _dr227;case 229u:goto _dr228;case 230u:goto _dr229;case 231u:goto _dr230;case 232u:goto _dr231;case 233u:goto _dr232;case 234u:goto _dr233;case 235u:goto _dr234;case 236u:goto _dr235;case 237u:goto _dr236;case 238u:goto _dr237;case 239u:goto _dr238;case 240u:goto _dr239;
case 241u:goto _dr240;case 242u:goto _dr241;case 243u:goto _dr242;case 244u:goto _dr243;case 245u:goto _dr244;case 246u:goto _dr245;case 247u:goto _dr246;case 248u:goto _dr247;case 249u:goto _dr248;case 250u:goto _dr249;case 251u:goto _dr250;case 252u:goto _dr251;case 253u:goto _dr252;case 254u:goto _dr253;case 255u:goto _dr254;case 256u:goto _dr255;
case 257u:goto _dr256;case 258u:goto _dr257;case 259u:goto _dr258;case 260u:goto _dr259;case 261u:goto _dr260;case 262u:goto _dr261;case 263u:goto _dr262;case 264u:goto _dr263;case 265u:goto _dr264;case 266u:goto _dr265;case 267u:goto _dr266;case 268u:goto _dr267;case 269u:goto _dr268;case 270u:goto _dr269;case 271u:goto _dr270;case 272u:goto _dr271;
case 273u:goto _dr272;case 274u:goto _dr273;case 275u:goto _dr274;case 276u:goto _dr275;case 277u:goto _dr276;case 278u:goto _dr277;case 279u:goto _dr278;case 280u:goto _dr279;case 281u:goto _dr280;case 282u:goto _dr281;case 283u:goto _dr282;case 284u:goto _dr283;case 285u:goto _dr284;case 286u:goto _dr285;case 287u:goto _dr286;case 288u:goto _dr287;
case 289u:goto _dr288;case 290u:goto _dr289;case 291u:goto _dr290;case 292u:goto _dr291;case 293u:goto _dr292;case 294u:goto _dr293;case 295u:goto _dr294;case 296u:goto _dr295;case 297u:goto _dr296;case 298u:goto _dr297;case 299u:goto _dr298;case 300u:goto _dr299;case 301u:goto _dr300;case 302u:goto _dr301;case 303u:goto _dr302;case 304u:goto _dr303;
case 305u:goto _dr304;case 306u:goto _dr305;case 307u:goto _dr306;case 308u:goto _dr307;case 309u:goto _dr308;case 310u:goto _dr309;case 311u:goto _dr310;case 312u:goto _dr311;case 313u:goto _dr312;case 314u:goto _dr313;case 315u:goto _dr314;case 316u:goto _dr315;case 317u:goto _dr316;case 318u:goto _dr317;
default:break;}}
#undef _SO
#undef _SB
#undef _U2
#undef _U1
#undef _U0
#undef _FM
#undef _CX
#undef _NB
#undef _MX
#undef _CG
#undef _CB
#undef _LV
_dd:*lz_out=lz;*n1_out=n1_loc;*n2_out=n2_loc;*n3_out=n3_loc;return((hit[0]|hit[1]|hit[2]|hit[3]|hit[4])!=0ULL)?1u:0u;}
#endif
#undef _DW2_DEF_STEP
#undef _DW2_S1_BODY
#undef _DW2_B4_Z3_G7
#undef _DW2_FAC
#undef _DW2_FA
#undef _DW2_HA
#endif
LOCAL_NOINLINE u32 check_w7_hit_r42_dw7z(blk16_t b0,const r42_v2_r41_in_t *in,u32 a3,u32 ci){
if(ci < g_ncores && g_macro_n_w7 < R42_CAP_W7_MACRO){
g_macro_n_w7++;g_macro_w7_open =(u32)(g_macro_n_w7 < R42_CAP_W7_MACRO);
if(g_macro_n_w7p < R42_CAP_W7P_MACRO){
g_macro_n_w7p++;
u32 sg_f = a3 + g_c_CGIV[ci];
u32 maj_f = g_c_M54X[ci] & a3;
u32 ch_f =(~g_c_CH54B[ci])^(g_c_CH54X[ci] & sg_f);
u32 bi =(u32)g_c_B01[ci];
u32 fam=(bi>>4u)&1u,u0=(bi>>3u)&1u,u1=(bi>>2u)&1u,u2=(bi>>1u)&1u,u3=bi&1u;
u32 fv_w =(fam ? R42_P2_DW7Z_FV_BASE_1 : R42_P2_DW7Z_FV_BASE_0)^(u0 << 24u)^(u1 << 22u)^(u2 << 20u)^(u3 << 18u);
u32 b42 = in->a;
u32 w6p =(g_c_C6B[ci] - 2u + fv_w)- b42 + maj_f - ch_f;
u32 d15_w =(fam ? g_pp_d15_b1 : g_pp_d15_b0)+(u0 << 25u)+(u1 << 23u)+(u2 << 21u)+(u3 << 19u);
u32 d6_w = 0u - d15_w;
if(ds0_add(w6p,d6_w)== R42_NEG_DW14 && g_macro_n_f67 < R42_CAP_F67_MACRO){
g_macro_n_f67++;
b0.w[15] = in->w15;
state8_t iv ={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
state8_t cv1 = compress42_reg(iv,b0);
if(confirm_candidate_r42(b0,cv1,ci))return 1u;
}
}
}
return 0u;
}
LOCAL_NOINLINE void dw7z_pack_bkt_b128(void){
for(u32 wi = 0u;wi < R42_BKT_NW;wi++){g_bkt_live[wi]=0ULL;g_bkt_u0[wi]=0ULL;g_bkt_u1[wi]=0ULL;g_bkt_u2[wi]=0ULL;g_bkt_fam[wi]=0ULL;}
u8 cnt[R42_BKT_B] __attribute__((aligned(32)));for(u32 bk = 0u;bk < R42_BKT_B;bk++)cnt[bk] = 0u;
u32 ovf = 0u;
for(u32 ci = 0u;ci < g_ncores;ci++){
u32 bk = g_c_CGIV[ci] &(R42_BKT_B - 1u),sl;
if((u32)cnt[bk] < R42_BKT_C){sl = bk * R42_BKT_C +(u32)cnt[bk];cnt[bk] =(u8)(cnt[bk] + 1u);}
else if(ovf < R42_BKT_O){sl = R42_BKT_B * R42_BKT_C + ovf;ovf++;}
else continue;
g_bkt_C6B[sl] = g_c_C6B[ci];
g_bkt_CGIV[sl] = g_c_CGIV[ci];
g_bkt_M54X[sl] = g_c_M54X[ci];
g_bkt_CH54B[sl] = g_c_CH54B[ci];
g_bkt_CH54X[sl] = g_c_CH54X[ci];
g_bkt_orig[sl] =(u8)ci;
u32 kw = sl >> 6u,sh = sl & 63u,bi =(u32)g_c_B01[ci];
g_bkt_live[kw] |=(1ULL << sh);
if((bi >> 4u)& 1u)g_bkt_fam[kw] |=(1ULL << sh);
if((bi >> 3u)& 1u)g_bkt_u0[kw] |=(1ULL << sh);
if((bi >> 2u)& 1u)g_bkt_u1[kw] |=(1ULL << sh);
if((bi >> 1u)& 1u)g_bkt_u2[kw] |=(1ULL << sh);
}
}
LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0 = g_p2_b0_c0 + 1u,_cy0 =(u32)(_c0 == 0u),_c1 = g_p2_b0_c1 + _cy0,_cy1 = _cy0 &(u32)(_c1 == 0u),_c2 = g_p2_b0_c2 + _cy1;
g_p2_b0_c0 = _c0;g_p2_b0_c1 = _c1;g_p2_b0_c2 = _c2;
blk16_t b0;
r42_v2_init_b0_z14z15(_c0,_c1,_c2,b0.w);
r42_v2_bh_t bh;
r42_v2_hoist_batch(b0.w,&bh);
u32 w15_lo = 0u;
do{
r42_v2_lin12_t lin0 = bh.lin_batch;
r42_v2_lin_xor_word(w15_lo,&lin0);
r42_v2_sh_t sh;
r42_v2_hoist_sh(&bh,w15_lo,&lin0,&sh);
r42_v2_r41_in_t st8[8] __attribute__((aligned(32)));
r42_v2_eval_8lanes_t3(&bh,&sh,st8);
for(u32 q = 0u;q < 8u;q++){
const r42_v2_r41_in_t *in = &st8[q];
u64 hit[R42_P2_BKT_NW] __attribute__((aligned(32)));
r42_v2_lazy_a3_t lz;
u32 n1_loc = 0u,n2_loc = 0u,n3_loc = 0u;
u32 any_hit = r42_p2_b64_eval_q_slots(in,hit,&lz,&n1_loc,&n2_loc,&n3_loc);
u32 _s1_ok = bool_add_u8_cmp_s1(&g_macro_n_s1,n1_loc);
u32 _s2_ok = bool_add_u8_cmp_s2(&g_macro_n_s2,n2_loc);
u32 _s3_ok = bool_add_u8_cmp_s3(&g_macro_n_s3,n3_loc);
if(!(_s1_ok & _s2_ok & _s3_ok))return 0u;
if(any_hit && g_macro_w7_open){
r42_v2_ensure_27_32(in,&lz);
for(u32 hw = 0u;hw < R42_P2_BKT_NW && g_macro_w7_open;hw++){
u64 m = hit[hw];
while(m && g_macro_w7_open){
u32 sh_i = bool_ctz64(m);m &= m - 1ULL;
u32 ci =(u32)g_bkt_orig[(hw << 6u)+ sh_i];
if(check_w7_hit_r42_dw7z(b0,in,lz.a3_full,ci))return 1u;
}
}
}
}
w15_lo++;
}while(w15_lo <(1u << 29u));
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r42(void){
turboshake128_block_1344();
g_p2_b0_c0 =(u32)g_ts_0;g_p2_b0_c1 =(u32)(g_ts_0 >> 32u);g_p2_b0_c2 =(u32)g_ts_1;
const u64 lim_hi = R42_G_MACRO_HI,lim_lo = R42_G_MACRO_LO;
u64 hi = 0ULL,lo = 0ULL;
while(hi < lim_hi ||(hi == lim_hi && lo < lim_lo)){
dw7z_pack_bkt_b128();
g_macro_n_w7 = 0u;g_macro_n_w7p = 0u;g_macro_n_f67 = 0u;g_macro_n_w16 = 0u;g_macro_n_g1 = 0u;
g_macro_w7_open =(u32)(g_macro_n_w7 < R42_CAP_W7_MACRO);
g_macro_n_s1 = 0ULL;g_macro_n_s2 = 0ULL;g_macro_n_s3 = 0ULL;
g_macro_n_s4a = 0ULL;g_macro_n_s4b = 0ULL;g_macro_n_s4c = 0ULL;
for(u32 kw = 0u;kw < R42_K_MACRO && g_macro_n_s1 < R42_CAP_S1_MACRO && g_macro_n_s2 < R42_CAP_S2_MACRO && g_macro_n_s3 < R42_CAP_S3_MACRO;kw++){if(run_window_r42())return 1u;}
lo++;if(lo == 0ULL)hi++;
}
return 0u;
}
u32 r42_dw7z_32br_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_05fe_constants();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores = 0u;g_r42_found = 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}
```

## 5. Phase-1 `2CELL` Yield Derivation & Live-Seed Calibration (`H4`) and `H7` Cap-Rate Backing

### 5.1 Live C Execution of `dfs_dw7z_05fe_1f38115e_flat` (`v3.4` `b10:K16:t21`, `N = 2,000` independent random outers)
Direct execution of the submitted standalone C99 `phase1_eval_outer()` (`-O2 -DR42_P4_STATS=1`, `preprocess_derive_05fe_constants()` active, `b10:K16:t21` 16-slot scalar dead-end cache enabled, `2,000` SplitMix64-seeded outers) reproduces every `DC-2`/`DC-5` node rate closely:

| Counter | `DC-2`/`DC-5` Hard Cap / Outer (`127*CAP/SUB_OUT`) | **Live C `v3.4` (`N=2,000`)** | Ratio (Live/Cap) |
|---|---:|---:|---:|
| `q_node` / outer | `295.98` | **`284.44`** | `0.961x` |
| `p15_node` / outer | `79.00` | **`71.87`** | `0.910x` |
| `p16_node` / outer | `925.96` | **`882.59`** | `0.953x` |
| `ex1_node` / outer | `553.97` | **`520.86`** | `0.940x` |
| `adv_00` / `adv_10` / `adv_01` / `adv_11` | `(alo/ahi capped)` | **`146.62 / 144.35 / 603.27 / 144.84`** | `< 0.96x` |
| `adv_ex_u16` / `adv_ex_gen` | `(alo/aexg capped)` | **`514.88 / 297.70`** | `< 0.96x` |
| `b16` / `q_hi` | `120.00 / 8.00` | **`107.91 / 6.83`** | `0.899x / 0.854x` |
| `b10c` / `b10i` | `134.00 / 25.00` | **`130.43 / 23.05`** | `0.973x / 0.922x` |
| `eq17` leaves / outer | `1.8000` | **`1.4030`** (`var=54.2546`, `Fano=38.670`, `235/2,000` non-empty) | `0.779x` |

- **Non-circular `H4` framing under `H1` (execution caps != event probabilities):** Exact algebraic `2CELL` identities (`b13f == b12f, b16f = 0, b17f = 1`) hold deterministically in `dfs_dw7z_05fe_1f38115e_flat`. All `P1_SUB_CAP_*` and `P1_CAP_F14..F7` constants are strictly program-enforced upper-bound loop limits used for `DC-2..DC-6` gate accounting — they are **NOT** event probabilities or yield factors and are never combined into a probability chain. Under `H1` (PRF uniformity across the independent `r=6..18` state and message-schedule conditions verified by `verify_phase1_core_r42`), `phase1_collect_routeB_cores()` collects `K = min(N, 127)` complete 42R cores over its `P1_G_WIN = 356,480,054` windows with declared `N ~ Poisson(123.38)` (`P(N >= 127) = 0.384122`, `E[min(N, 127)] = 120.5078`).
- **Calibration-only replay (`experiments/verify_r42_05fe_consistency.py`, ZERO preset Poisson draw, NOT a full-core yield test):** On all `256` trials, executes a verbatim pure-Python port of `dfs_dw7z_05fe_1f38115e_flat` (`b=0..31`, incl. 16-slot FIFO `b10:K16:t21` cache) on seed-derived 17-word states, enforces non-tautological `2CELL` predicate `b12f == b13f and b16f == 0 and b17f == 1` on DFS-accumulated `w15` leaf bits (`eq17_leaves_checked=144, lbad=0` on `ti == 0`) with negative control (`b13f ^ 1` rejected), verifies `p=6` `IV->S6` back-solve, and on `ti == 0` empirically calibrates intermediate `eq17/b16/q` across `128` live seed-derived outers (`eq17_mean_128=1.125, var=15.3858, Fano=13.676, nonempty=17/128, b16=108.84, q=306.23` (with `0x2000` init carry & non-tautological `b13f`)). Neither `N=2,000` nor `128` estimates or claims to sample complete 42R cores.
- **Separation from gate-ledger bounds:** All `DC-2..DC-5` gate counts are strictly program-enforced `LFSR-7`/54-bit/64-bit hard caps (`P1_SUB_CAP_*`). The `H4` `N=2,000` live-C table and `128`-outer replay calibrate only intermediate `eq17/b16/q` DFS rates and enter NO gate count.

### 5.2 `H7` Per-Stage Cap Rate Backing (`verify_r42_05fe_h7_overflow.py`)
- Clean-random / exact-cube rates backing the 10 macro caps (`GM = 3338434490161432826478592`, `M = 127`, `DR = 2^34`): `S1=0.500`, `S2=0.250`, `S3=1/64`, `S4A=1/64`, `S4B=0.001300` (clean-random `0.001224`, `+6.2%` headroom), `S4C=0.000190` (clean-random `0.000177`, `+7.3%` headroom), `F6 in [16,960, 18,112]` (`F6_MAX=18,112`, mean `17,536`), `F6_PASS_MAX=22,528` (mean `20,480`). Exact per-core multiplicative Poisson Chernoff KL bounds yield `worst ln(GM * P_j) = -2680.45` (`10 * exp(-2680.45) << 8e-5`). Note: `DC-8` conservatively bills `+126` batch overshoot on `S1/S2a/S3` and bills `s2b_def_32br` at the full enforced `CAP_S2 + 126 = 559,143,892,799`; runtime cap abort triggers at `CAPS`.

### 5.3 `P1` `v3.5` `b10:K16:t21` Scalar Dead-End Cache, 15 `LFSR-7` Hard-Cap Backing & `P2` `kw` Guard
- **Exact soundness (`b=10..20`):** Bit levels `b=10..20` read zero `w15[0..9]`/`w16[0..9]`/`u1`/`b13f` bits; reaching `b=21` is a pure function of the 16-bit key `_dk = _cs_in | (_fam << 14) | (_u3 << 15)`. The 16 scalar `u16` FIFO slots (`_dc0.._dc15` + `_dc_vm`, `0` arrays, `0` `.bss`) cache keys proven dead (`_ht21==0 && g_p1_dfs_go`). Verified **10,000/10,000 bit-exact multiset parity** vs unmodified `v2.2` (`cnt=14,170`, `xor=0xfcdd593faf1caad9`, `sum=0x0011d282b5e8a941`), and `ASan+UBSan` `0` errors on `v3.5` (incl. `r42_v2_eval_8lanes_t3` 42-round FIPS-180-4 parity, `kw` cap-abort guard, `P1_SUB_STOP()` inside `_oi=0..9`, and 32B runtime alignment assertions).
- **Hard-cap abort negligibility:** All 15 `LFSR-7` (`x^7+x^6+1`, period `127`, 54-bit mask `0x003FFFFFFFFFFFFF`) caps — incl. `P1_SUB_CAP_D3_STEP = 350,000,000,000,000` (`70.19` `_d3_run_f13_flat` steps/outer, `+50.6%` above live `46.61` across `20,000` outers) — plus `P1_SUB_CAP_Q_HI=8.0/o`, `P1_SUB_CAP_EQ17=1.80/o`, and `f13_leaf_v13`'s `g_p1_n_f14 >= P1_CAP_F14` stop sit well above live means (`P_abort << exp(-10^12)`).
