# SHA-256 `R=42` (`dW[7]==0`, `d16=0x05fe0000`, `M#5` + `v3.3.1` `b10:K16:t21`, `adv=0`, `4,608 x DEN=2^43/core`) Proof & Gate Ledger

- **Exact claim (`collision-gates-v3`, `mem=20`, `nonuniform_advice_log2_bytes=0`):** `B_TOT = 6523226004522581501941944790396093918759` | `D_42 = 64853` | `N_42 = 72913` | **`time_log2 = 116.275895621369`** | `preprocessing_log2 = 114.897421918352` | `onl_log2 = 115.575432202574` | `success_probability = 0.39`.
- **Standalone C99 (`r42_dw7z_05fe_1f38115e_b64_m127_min.c`):** `290567` B, SHA-256 `e190cab9ae1175938b3ff1aed583b603049497ff114e5f3567d682e9ed85f765`, freestanding `-Os`: `dec=752252` (spare `296324` B), `-O2`: `dec=794375` (spare `254201` B), `nm -u` empty.
- **Verified `v3.1` circuit cuts (zero CSA double-count, zero yield multipliers, zero random-access P1 arrays):** `P1` sound 16-slot scalar register dead-end cache `b10:K16:t21` (`_dk = cs|fam<<14|u3<<15`, 0 arrays, 0 `.bss`, `10,000/10,000` bit-exact multiset parity `14,170 == 14,170`, cutting `q: 541->283, p16: 1570->888, ex1: 1084->529, b16: 260->108`, net `-203,754 g/o` vs `v2.2` with 14 `LFSR-7` + 54-bit `q_hi` + `eq17` hard caps + explicit `go_chk_5x_elrh`/`eq17_cap_plus1`/primitive-sum `DC-11`); `P2` `v2` `37970 g/dr` + `DC-8..12` intact.

## 1. 4,608-Core `DEN=2^43/core` Panel (`M#5` `adv=0` Independent Ring) & Global Cap Composition

- **Independence from ring selection (`F-PANEL-SELECTION-DEPENDENCE`):** Ring `(RING_CA=0xfd249417, RING_CE=0x0bfe833a) -> (A_TOP=0xcf46aefd, E_TOP=0xde209e20)` was derived uniformly (`nonuniform_advice_log2_bytes=0`) from SHA-256 `IV`/`K` via coupled-move `pp_optimize_ring()` without touching any panel; all `4,608` cores (`i=0..4607`, `DEN=2^43/core`, `D1=3*2^41`, `D0=2^41`, `OUT_PC=8388608`, `e1=115217080`, `e0=17889276`, `tot_hits=133106356`, `bad0=0`, `mean_R2=19.7670`, `CV=2.69%`, `Fano=20.85`, `min=26298` at `i=3824`, `min/mean=0.9104`, `max=31640`) are strictly independent of ring selection (`ANOVA_F=0.2321`, `TOST90=0.00329b`).
- **Canonical H3 bounds (`M=127`, `lam=123.38`, `R42_G_MACRO=3338434490161432826478592`):** `min5=0.395000` | `p_os99_4608=0.395790` | `p_os99_strat=0.395869` | `bonf10_os_1f=0.395593` | `bonf10_beta16_1f=0.421882` | `Beta99=0.422237` | `DKW=0.413174` | `EmpBern=0.422358` | `Hoeff=0.398078` | `CS=0.425129` | `cohorts=[0.395462, 0.397996, 0.395]` (ALL 11 bounds `>= 0.395 > 0.39`).
- **Phase-1 `2CELL` yield & branching (`H4`, `lam=123.38`, `M=127`):** Phase-1 flattened `2CELL` `dfs_dw7z_05fe_1f38115e_flat` enforces `b13f == b12f, b16f = 0, b17f = 1` and collects `K = min(N, 127)` cores per macro-window with declared Poisson mean `lam = 123.38` (`P(K = 127) = 0.384122`, `E[K] = 120.5078`). `experiments/verify_r42_05fe_consistency.py` verifies `p=6` `IV->S6` back-solve, non-tautological `2CELL` parity + negative control, and live DFS `eq17/b16/q` empirical yield across 128 seed-derived outers (zero preset Poisson draw; enters no bound).
- **Phase-2 cap & overflow composition (`H7`, assumption-free union bound):** `B=64 C=4 O=62 slots=318 M=127 ab=7`. All 10 macro caps (`S1..W16`) reset per macro; by the **assumption-free union bound** `P(col and no cap-abort) >= P(col uncapped) - sum_{i=1}^{GM} sum_{j=1}^{10} P(cap_j at macro i)` (**zero independence assumption** between cap-abort events and collision events), exact per-core Poisson/Chernoff KL tails yield `worst ln(GM * P_j) = -2680.45` (even under worst-case 127-core correlation), so `10 * exp(-2680.45) << 8e-5`. Bucket overflow (`OVF_MULT=3.910317e-21` per draw) drops only the single overflowing `w15` draw.
- **Uniform constant derivation (`F-cost-001`):** `preprocess_derive_05fe_constants()` discovers `d16/d15/d14/d12/w17/fv6/ring/s0inv/witnesses` at startup from SHA-256 `IV`/`K` with exact billed `M#5` `P0` rows (`DC-0`, `P0-MEM`).
- **Source CSV SHA-256:** `f55f457a5983783288e7ed42734604e6f4927542f6bb2e55fedf964dc3f9a437` (lossless `(s1,s0,e1,e0)` columnar LZMA9+base85 embedded in `experiments/verify_r42_05fe_h6_panel.py`).

## 2. Exhibited 2-Input Circuit Basis (`collision-gates-v3`) & Alignment
- `AND2=XOR2=OR2=1`, `NOT=const=shift=wire=fanout=0`; `MUX2(s,t,f)=f^(s&(t^f))=3` g/bit; `dc=3` g/bit; `wb=3` g/bit; `frame(K_f,W_a,W_r)=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` (`K_f=1` on all 15 hot P1/P2 functions + `ALWAYS_INLINE r42_p2_b64_eval_q_slots`; `compress42_reg K_f=3` billed at `6921` g/call); `read_gates(M,w)=3*w*(M-1)`, `write_gates(M,w)=2*(M-1)+3*w*M`.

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
| `p2_mem_w8_ab6` | P2 | `cnt=127` | `(write,8,ab=6)` | 64 | `2*(64-1)+3*8*64=1662` | 1662 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_r64_ab3` | P2 | `cnt=240329340` | `(read,64,ab=3)` | 8 | `3*64*(8-1)=1344` | 1344 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w64_ab3` | P2 | `cnt=660` | `(write,64,ab=3)` | 8 | `2*(8-1)+3*64*8=1550` | 1550 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |
| `p2_mem_w8_ab7` | P2 | `cnt=768` | `(write,8,ab=7)` | 128 | `2*(128-1)+3*8*128=3326` | 3326 | base-32B; word-idx+lane_sel+mask_merge in DC-13 (`cnt[64]/g_c_*/BKT_*/g_r42_out_*`) |


### Table AB-1b: Phase-1 Array Domains (21/21 Explicitly Counted Per-Array & Hard-Capped Inside `DC-6`, Zero Double-Count; `w256_u1_t` billed at `w=8,ab=7`)
| `DC-6` Billing Row | Phase | Array(s) | `(op, w, ab)` | M=`2^ab` | Unit Cap (`g`) |
|---|---|---|---|---:|---:|
| `P1_buf_ext_s3_mux` (r32_ab12) | P1 | `g_r13_buf[4096]` | `(read,32,ab=12)` | 4096 | 393120 |
| `P1_buf_ext_s3_mux` (w32_ab12) | P1 | `g_r13_buf[4096]` | `(write,32,ab=12)` | 4096 | 401406 |
| `P1_core_bank_mux` (r32_ab7) | P1 | `g_c_*[128]` | `(read,32,ab=7)` | 128 | 12192 |
| `P1_core_bank_mux` (w32_ab7) | P1 | `g_c_*[128]` | `(write,32,ab=7)` | 128 | 12542 |
| `P1_core_bank_mux` (r64_ab7) | P1 | `g_c_KEY[128]` | `(read,64,ab=7)` | 128 | 24384 |
| `P1_core_bank_mux` (w64_ab7) | P1 | `g_c_KEY[128]` | `(write,64,ab=7)` | 128 | 24830 |
| `P1_core_bank_mux` (r8_ab7) | P1 | `g_c_B01/D13_ID[128]` | `(read,8,ab=7)` | 128 | 3048 |
| `P1_core_bank_mux` (w8_ab7) | P1 | `g_c_B01/D13_ID[128]` | `(write,8,ab=7)` | 128 | 3326 |
| `P1_buf_ext_s3_mux` (r32_ab6) | P1 | `g_ext_stk/g_s3_stk_acc[64]` | `(read,32,ab=6)` | 64 | 6048 |
| `P1_buf_ext_s3_mux` (w32_ab6) | P1 | `g_ext_stk/g_s3_stk_acc[64]` | `(write,32,ab=6)` | 64 | 6270 |
| `P1_buf_ext_s3_mux` (r64_ab5) | P1 | `g_ext_reach/valid[32]` | `(read,64,ab=5)` | 32 | 5952 |
| `P1_buf_ext_s3_mux` (w64_ab5) | P1 | `g_ext_reach/valid[32]` | `(write,64,ab=5)` | 32 | 6206 |
| `P1_buf_ext_s3_mux` (r8_ab6) | P1 | `g_s3_stk_st/u[64],dp/val` | `(read,8,ab=6)` | 64 | 1512 |
| `P1_buf_ext_s3_mux` (w8_ab6) | P1 | `g_s3_stk_st/u[64],dp/val` | `(write,8,ab=6)` | 64 | 1662 |
| `P1_buf_ext_s3_mux` (r32_ab5) | P1 | `g_r12_buf[32],g_pp_wf_wit[32]` | `(read,32,ab=5)` | 32 | 2976 |
| `P1_buf_ext_s3_mux` (w32_ab5) | P1 | `g_r12_buf[32]` | `(write,32,ab=5)` | 32 | 3134 |
| `P1_pp_ro_tbl_mux` (r32_ab4) | P1 | `g_pp_w14_t[8],d13/w18[4]` | `(read,32,ab=4)` | 16 | 1440 |
| `P1_buf_ext_s3_mux` (r8_ab4) | P1 | `_dm[6],g_s3_valid[128]` | `(read,8,ab=4)` | 16 | 360 |
| `P1_buf_ext_s3_mux` (w8_ab4) | P1 | `g_s3_valid[128]` | `(write,8,ab=4)` | 16 | 414 |
| `P1_buf_ext_s3_mux` (r1_ab7) | P1 | `g_s3_valid[128]` | `(read,1,ab=7)` | 128 | 381 |
| `P1_buf_ext_s3_mux` (w1_ab7) | P1 | `g_s3_valid[128]` | `(write,1,ab=7)` | 128 | 638 |

## 3. Direct Gate Component Decompositions (Check #12 Exhibited Primitive Tables)
### DC-0: `offline_preprocessing_path_const_gen` (`1` call, zero-ordinal uniform bounded search & derivation `preprocess_derive_05fe_constants`, exact formula-verified primitive rows)
| Row | Exhibited Primitive / Loop-Cap Lowering (`xor32/and32/or32=32, eq32=63, ucmp32=125, add32/sub32=154, eq64=127, add64=314, mux32=96, dc=3, frame_1=3`) | Gates |
|---|---|---:|
| `P0_init_s0inv` | `32*32*(2*and32+2*xor32+or32+eq32+mux32)+16*16*(add32+xor32+ucmp32)+32*frame_1` = `1024*319+256*311+32*3` | 406368 |
| `P0_d15_x3y3` | `8*4096*(4*xor32+2*add32+2*eq32)+512*32*(2*xor32+add32+eq32)+256*32*(2*xor32+add32+eq32)` = `32768*562+24576*281` | 25321472 |
| `P0_best_d2` | `8*4194304*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` = `33554432*9892` | 331920441344 |
| `P0_s15_scan` | `16777216*(18*xor32+12*and32+4*or32+8*add32+6*sub32+2*eq32+2*ucmp32+32*2*(xor32+eq32+dc))` = `16777216*9892` | 165960220672 |
| `P0_bj_scan` | `256*1048576*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` = `268435456*6970` | 1870995128320 |
| `P0_s14_ht` | `16777216*(12*xor32+8*and32+3*add32+2*sub32+2*eq32+2*ucmp32+32*(eq32+dc+mux32))` = `16777216*6970` | 116937195520 |
| `P0_tvals_sat` | `128*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))+256*1836` = `262144*14204+256*1836` | 3723963392 |
| `P0_fv6_cube` | `258*16384*(64*(32*(xor32+and32+or32+eq32+dc)+3*add32)+32*32*(xor32+and32+eq64+add64))` = `4227072*878464` | 3713330577408 |
| `P0_ring_dp` | `4153728*(2*32*32*2*(4*add32+6*xor32+4*and32+2*eq32+2*dc+mux32))` = `4153728*4096*1164` | 19803911749632 |
| `P0_d7_w2_w18` | `(128*262144+524288+4*65536)*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` = `34340864*1568` | 53846474752 |
| `P0_wf_wit_32` | `32*4194304*(10*xor32+6*and32+4*add32+2*sub32+2*eq32+2*dc)` = `134217728*1568` | 210453397504 |
| `P0_w14_wit_6` | `6*2048*(62*(xor32+and32+or32+eq32+dc)+32*(xor32+and32+eq32+dc))` = `12288*14204` | 174538752 |
| `P0_frames_misc` | `258*1836+99+4*256+32*256+16*1024+(388+560)*mul64(24256)+388*u32_urem(12063)` | 28174519 |
| `P0_pp_sm64` | `146808*(3*add64(314)+3*xor64(64)+2*mul64(4096+4032*5=24256))=146808*49646` (C:1476-1539) | 7288429968 |
| **DC-0 Total** | `sum(DC-0 primitive rows)` | 26278596019623 |

- **Eliminated hardcoded constants (`F-cost-001` audit):** `0x05fe0000`, `0x1f38115e`, `0x03c180`, `0x7eabc180`, `0x7eac3e80`, `0x7d00`, `0x00084090`, `0x40080000`, `0x415c4090`, `0x8aa3ab20`, `0x8482c386`, `0xffe05000`, `0xffdfd000`, `0x12244cb6`, `0x80000200`, `0x42110048`, `0x00105415`, `rows[32]` (`r42_v10_s0_inv`), and dead `bool_pack_mid/cx/shr12_keep_x/adv_q` are all removed/derived at startup. `(RING_CA,RING_CE,A_TOP,E_TOP)` are derived by `pp_optimize_ring()` with zero target ring literals; the 5 `F_14` affine free-bit masks in `_d3_run_f13_flat` and 4 `r=17..18` state-pack fixed-1 bits in `bool_unpack_r42_outer_0..9` are structural basis/packing masks. Diagnostic/KAT scripts under `experiments/` enter no bound.

### DC-1: `p1_d01_ts128_eval_outer` (`WIN_OUT=10880332376531731291832320` * `D01_GO=27449` g/outer, exact C primitives)
| Sub-term | Primitive Formula | Gates/o | Total/`P1_G_WIN` |
|---|---|---:|---:|
| `ts128_12r_div10` | `ceil(12*(50*xor64(64)+25*(and64(64)+xor64(64))+xor64(64))/10)` | 7757 | 84398738244756639630743306240 |
| `eval_outer_S0_S1_CH` | `15*S0(96)+7*S1(96)+4*CH(96)` | 2496 | 27157309611823201304413470720 |
| `eval_outer_add_sub` | `(64*sub32+15*add32)*154` | 12166 | 132370123692885042896432005120 |
| `eval_outer_bitwise` | `(41*xor32+20*and32+10*or32)*32` | 2272 | 24720115159480093495043031040 |
| `unpack_0..9_1b_ops` | `42*and1+40*or1 (bool_unpack_r42_outer_0..9)` | 82 | 892187254875601965930250240 |
| `unpack_10way_add_mux` | `15*add32(154)+10*mux(36)+2*frame_1(3)` | 2676 | 29115769439598912936943288320 |
| **DC-1 Total** (`P1_G_WIN`) | `WIN_OUT * sum(6 prim rows above)` | 27449 | 298654243403419492229505351680 |

### DC-2: `p1_bool_dfsl_flat_2cell` (100% hard-capped `v3.1` `b10:K16:t21` scalar dead-end cache + 14 `LFSR-7` `x^7+x^6+1` period `127` + 54-bit `q_hi` + 9 `go` checks)
| Hard-Capped Counter / Term | Hard Cap / Window (`P1_N_SUB*127*CAP` or `P1_N_SUB*CAP`) | Formula | Gates/unit | Total / Win |
|---|---:|---|---:|---:|
| `q_cap` | 3220578383453392582641451008 | `P1_N_SUB*127*P1_SUB_CAP_Q` | 63 | 202896438157563732706411413504 |
| `p15_cap` | 859546257746008816459186176 | `P1_N_SUB*127*P1_SUB_CAP_P15` | 52 | 44696405402792458455877681152 |
| `p16_cap` | 10075187780668385100382076928 | `P1_N_SUB*127*P1_SUB_CAP_P16` | 60 | 604511266840103106022924615680 |
| `ex1_cap` | 6027704136598579994668564480 | `P1_N_SUB*127*P1_SUB_CAP_EX1` | 47 | 283302094420133259749422530560 |
| `adv_hi_cap` | 8508419918447815382041362432 | `P1_N_SUB*127*P1_SUB_CAP_AHI (max a01=57,a11=59)` | 59 | 501996775188421107540440383488 |
| `aex_g_cap` | 3492586692866687754722869248 | `P1_N_SUB*127*P1_SUB_CAP_AEXG` | 49 | 171136747950467699981420593152 |
| `adv_lo_cap` | 9183000525792782172379152384 | `P1_N_SUB*127*P1_SUB_CAP_ALO (max a00=37,a10=41,aex_u=41)` | 41 | 376503021557504069067545247744 |
| `b16_lfsr4` | 1305639885183807995538046976 | `15*P1_N_SUB*P1_SUB_CAP_Q_HI+14*P1_N_SUB` | 16 | 20890238162940927928608751616 |
| `q_hi_inc54` | 87042659012253850334658560 | `P1_N_SUB*P1_SUB_CAP_Q_HI (inc54+cmp54+wb54+go)` | 706 | 61452117262651218336268943360 |
| `lfsr7_14x` | 45849720634704735729868603392 | `sum(14 LFSR-7 caps)*(1+6+3+706/127+1<=17)` | 17 | 779445250789980507407766257664 |
| `go_chk_4x` | 20183016558466366494151278592 | `if(g_p1_dfs_go) dc on node entry` | 3 | 60549049675399099482453835776 |
| `go_chk_5x_elrh` | 2752724091262534923140988928 | `if(g_p1_dfs_go) dc on b4/b19/b20/b23/b24` | 3 | 8258172273787604769422966784 |
| `b10_cache_chk` | 1457964538455253831351533568 | `16*32 scalar eq+15 or+3 dc (0 arrays)` | 530 | 772721205381284530616312791040 |
| `b10_cache_ins` | 272008309413295172081418240 | `16*48 scalar FIFO MUX2+3 vm+3 dc` | 774 | 210534431485890463191017717760 |
| **DC-2 Total** | - | `sum(hard-capped rows)` | - | 4098893214548919785255893729280 |

- **DC-2 prims:** q:`2*12+2*12+15=63`; p15:`2*10+2*10+12=52`; p16:`2*12+2*12+12=60`; ex1:`2*9+2*9+11=47`; ahi:`2*12+2*12+11=59`; aexg:`2*10+2*10+9=49`; alo:`2*8+2*8+9=41`; b16:`4*1+4*3=16`; qhi:`314+127+162+103=706`; lfsr7:`1+6+3+6+1=17`; go:`3=3`; b10c:`16*32+15+3=530`; b10i:`16*48+3+3=774`.

### DC-3: `p1_d2_elrh_alg_sub` (100% hard-capped algebraic masked sub, `LFSR-7` ticks & `go` guards billed in `DC-2`)
| Bit Level | Hard Cap / Window | Formula | Half/Full-Sub (g) | Total / Win |
|---|---:|---|---:|---:|
| `b4_dl_7d00` | 369931300802079688556019712 | `P1_N_SUB*127*P1_SUB_CAP_B4` | 126 | 46611343901062040758058483712 |
| `b19_u3` | 533136286450056791804870656 | `P1_N_SUB*127*P1_SUB_CAP_B19` | 52 | 27723086895402953173853274112 |
| `b20_u2` | 739862601604159377112039424 | `P1_N_SUB*127*P1_SUB_CAP_B20` | 44 | 32553954470583012592929734656 |
| `b23_u1` | 739862601604159377112039424 | `P1_N_SUB*127*P1_SUB_CAP_B23` | 36 | 26635053657749737576033419264 |
| `b24_u0` | 369931300802079688556019712 | `P1_N_SUB*127*P1_SUB_CAP_B24` | 28 | 10358076422458231279568551936 |

- **DC-3 prims:** b4:`14*9=126`; b19:`13*4=52`; b20:`11*4=44`; b23:`9*4=36`; b24:`7*4=28`.

### DC-4: `p1_d2_ctrl_wb_direct` (100% hard-capped `MUX2 = 3 g/bit` across `dfs_dw7z_05fe_1f38115e_flat` `K_f=1`)
| Node Class | Hard Cap / Window | `dc+wb` bits | `3*(dc+wb)` g | Total / Win |
|---|---:|---:|---:|---:|
| `q` | 3220578383453392582641451008 | 17 | 51 | 164249497556123021714714001408 |
| `p15` | 859546257746008816459186176 | 10 | 30 | 25786387732380264493775585280 |
| `p16` | 10075187780668385100382076928 | 13 | 39 | 392932323446067018914901000192 |
| `ex1` | 6027704136598579994668564480 | 6 | 18 | 108498674458774439904034160640 |

- **DC-4 vars:** q:17b(cs14+go+b13f+fam=51); p15:10b(cs6+u0..3=30); p16:13b(cs9+u0..3=39); ex1:6b(cs4+u2+u3=18).

### DC-5: `p1_bool_d3_flat` (100% hard-capped `eq17_leaf_v13` + `f13_leaf_v13` `K_f=6` frame + entry `g_win_eq17` check + `cap+1` guard call)
| Term | Hard Cap / Window | Gates / `eq17` | Total / Win |
|---|---:|---:|---:|
| `D3_flat_mid` | 19584598277757116325298176 | 12806 (`11671+637 cap_chk+498 f13_leaf_v13 K_f=6`) | 250800365544957631661768441856 |
| `eq17_cap_plus1` | 17179869184 | 637 (`1` cap+1-th guard call/subwindow flipping `g_p1_dfs_go=0`) | 10943576670208 |
| `s7f_d3_alu_ref` | 19584598277757116325298176 | 1878 (non-additive ref) | 36779875565627864458909974528 |
- **DC-5 prims:** D3_flat_mid:`12*972+7=11671`; cap_chk:`127+510=637`; f13_kf6:`3*5*32+3*6=498`.

### DC-6: `p1_d5_to_d8_close_ver` (EXACT hard-capped per-array `addressed_memory_caps` + primitive-sum ALU for ALL 21 Table AB-1b domains; `P1_G_WIN` windows)
| Array / ALU Row | Stage | `(M,w,ab)` | `r_cnt` (`loop*acc`) | `w_cnt` (`loop*acc`) | `r_g`/`w_g` | Total / Win |
|---|---|---|---:|---:|---:|---:|
| `d5_g_r13_buf` | D5 | `(4096,32,12)` | `CAP_F14*4096`=2190850618344206761984 | `CAP_F14*4096`=2190850618344206761984 | 393120/401406 | 1740687778390549221772099584 |
| `d6_g_r12_buf` | D6 | `(32,32,5)` | `CAP_EQ12*32`=2478952895590613504 | `CAP_EQ12*32`=2478952895590613504 | 2976/3134 | 15146402192058648509440 |
| `d56_g_ext_reach` | D5/D6 | `(32,64,5)` | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | 5952/6206 | 238235686006378693139456 |
| `d56_g_ext_valid` | D5/D6 | `(32,64,5)` | `(CAP_F14+CAP_EQ12)*(2+DFS)`=2568353571801155080263456 | `(CAP_F14+CAP_EQ12)*32`=19594973351404728832 | 5952/6206 | 15286962065765093855475221504 |
| `d56_g_ext_stk_su` | D5/D6 | `(32,8,5)` | `(CAP_F14+CAP_EQ12)*DFS`=2568352347115320617467904 | `(CAP_F14+CAP_EQ12)*(1+2*DFS)`=5136705306573558466333584 | 744/830 | 6174319550709852066452995296 |
| `d7_rch_dp_val_stk_u8` | D7 | `(64,8,6)` | `(R11+R10)*544+28*2^64*3`=1640711638837336298496 | `(R11+R10)*544+28*2^64*3`=1640711638837336298496 | 1512/1662 | 5207618741669705411426304 |
| `d7_rch_stk_a_u32` | D7 | `(64,32,6)` | `28*2^64*1`=516508834063867445248 | `28*2^64*1`=516508834063867445248 | 6048/6270 | 6362355817998719190564864 |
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
| `alu_bw_exists_2x` | ALU | `prims` | 612342917231397776 | `32*(6*and64+4*or64+2*cmp32+8*xor32+2*dc)+2*1446` | 39756/0 | 24344305017451449982656 |
| `alu_ext_fwd_rev` | ALU | `prims` | 612342917231397776 | `64*(8*and64+6*or64+10*xor32+2*add32)+1926` | 99462/0 | 60904851233669285596512 |
| `alu_ext_dfs_iter` | ALU | `prims` | 2568352347115320617467904 | `2*cmp32+6*add32+8*xor32+4*and32+eq64+2*dc+2*wb` | 1697/0 | 4358493933054699087843033088 |
| `alu_f14_eq12_body` | ALU | `prims` | 612342917231397776 | `8*(add32+sub32)+4*(S0+S1+Ch+Maj)+8*xor32+4*cmp32` | 4756/0 | 2912302914352527822656 |
| `alu_rch_dp_fwd_rev` | ALU | `prims` | 167619736481128608 | `64*8*2*(4*and32+2*or32+2*xor32+2*add32+cmp32+dc)` | 708608/0 | 118776686228419580657664 |
| `alu_rch_dfs_loop` | ALU | `prims` | 516508834063867445248 | `eq64+add64_314+2*cmp32+6*add32+4*xor32+2*dc+2*wb` | 1755/0 | 906473003782087366410240 |
| `alu_s3_lo18_dp` | ALU | `prims` | 197732286900490400169984 | `22*8*2*(3*add32+2*and32+2*xor32+cmp32+dc)+8*eq32` | 253240/0 | 50073724334680188939046748160 |
| `alu_s3_dfs_iter` | ALU | `prims` | 25309732723262771221757952 | `2*cmp32+4*add32+6*xor32+2*and32+eq32+2*dc+2*wb` | 1197/0 | 30295750069745537152444268544 |
| `alu_s3_leaf_chk` | ALU | `prims` | 25309732723262771221757952 | `2*(s0+Ch+add32)+2*sub32+eq32+dc+wb` | 1005/0 | 25436281386879085077866741760 |
| `alu_f7_ver_core` | ALU | `prims` | 5363831567396115456 | `13*2*(S0+S1+Ch+Maj+7*add32)+26*(s0+s1+3*add32)+867` | 54219/0 | 290821583752649983908864 |
| **DC-6 Total** | D5..D8 | `sum(18 mem + 10 alu)` | `mem=1444397339180096542232250247310` | `alu=110165653957092438887395170144` | - | 1554562993137188981119645417454 |

| `Exact_array_to_row_map` | D5..D8 | `MUX2 lane-select/update 3*w*(M-1) / 2*(M-1)+3*w*M` | `0` unbilled | `g_r13_buf`, `r13_buf`, `g_r12_buf`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `out_w`, `dp`, `val`, `stk_s`, `stk_w`, `stk_a`, `g_s3_dp`, `g_s3_valid`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_stk_acc`, `g_s3_w9`, `g_s3_w8`, `g_s3_union`, `g_pp_d13`, `g_pp_w18`, `g_pp_d13_imj0`, `g_pp_d13_imj1`, `g_pp_w14_t`, `g_pp_wf_wit`, `R42_V10_K`, `K`, `b0`, `tbl`, `KEY`, `C7B`, `C6B`, `CGIV`, `M54X`, `CH54B`, `CH54X`, `S6_0`, `S6_1`, `S6_2`, `S6_3`, `S6_4`, `S6_5`, `S6_6`, `S6_7`, `WL_6`, `WL_7`, `WL_8`, `WL_9`, `WL_10`, `WL_11`, `WL_12`, `WL_13`, `WL_14`, `WL_15`, `W16`, `WR_8`, `WR_9`, `WR_10`, `L17_0`, `L17_1`, `L17_2`, `L17_3`, `L17_4`, `L17_5`, `L17_6`, `L17_7`, `S6`, `WL`, `WR`, `L`, `R`, `ML`, `MR`, `L17`, `B01`, `D13_ID` | `1-hot/MUX2` | `0` (already summed above) |

### DC-7: `p2_bool_r15_41_v10_lazy` (27-round `r=15..41` checkable primitive table; `base=S0(64)+S1(64)+CH(96)+MJ(96)+2*FA32(320)+3*add32(462)=1102`, sum=`40364` g/dr)
| Round(s) | Primitive Formula (`C:4179-4260`, `r=41` slices) | Gates/dr | Total/Macro |
|---|---|---:|---:|
| `r15_hoist_div8` | `(16*(S0(64)+S1(64)+CH(96)+MJ(96)+2*FA(320)+3*add32(462)+add32(154))+10*xor32(32))/8` | 2552 | 43843026157568 |
| `r16_hoist_use` | `S0+S1+CH(64)+MJ(32)+5*add32(770)` | 994 | 17076789968896 |
| `r17` | `s1+add32+base(1102)` | 1320 | 22677427322880 |
| `r18_20_22` | `3*(S0(64)+S1(64)+CH(96)+MJ(96)+2*FA(320)+3*add32(462))` | 3306 | 56796647522304 |
| `r19_21_23_25` | `4*(s1+base(1102))` | 4664 | 80126909874176 |
| `r24_26_27_28_29` | `5*(s1+add32+base(1102))` | 6600 | 113387136614400 |
| `r30_32_34_36` | `4*(s1+s0+2*add32+base(1102))` | 6152 | 105690555219968 |
| `r31_33_35` | `3*(s1+2*add32+base(1102))` | 4422 | 75969381531648 |
| `r37_38_39_40` | `4*(s1+s0+3*add32+base(1102))` | 6768 | 116273354637312 |
| `r41_lazy_xp` | `S0(64)+S1(64)+CH(96)+MJ(96)+2*FA(320)+4*add32(616)+s0(64)+s1(64)+32*(xor32+and32)(2048)` | 3586 | 61607010893824 |
| **DC-7 Total** | `sum(r15..r41)*17179869184` | 40364 | 693448239742976 |

### DC-8: `p2_bool_f6_dag_b64` (known-parity FA collapse + `S4a b=18` early-exit + `cin1`-in-`S0`, pure integer rows)
| Stage | Count / Macro | Gates/eval (`+wb8`) | Total / Macro |
|---|---:|---:|---:|
| `sg_pre_2lvl_B64` | 17179869184 | 26 | 446676598784 |
| `s0_bkt_cin1` | 2181843386368 | 69 | 150547193659392 |
| `s0_ovf_delta` | 80187969427 | 22 | 1764135327394 |
| `s1_pc_b64_pfa_w7z` | 1112411772807 | 96 | 106791530189472 |
| `s2a_def_32br` | 559143892799 | 80 | 44731511423920 |
| `s2b_def_32br` | 279571946399 | 52 | 14537741212748 |
| `s3_nocls_pfa_w14z` | 102273908862 | 107 | 10943308248234 |
| `s4a_pfa_b18_ee` | 37828472563 | 121 | 4577245180123 |
| `s4b_pfa` | 3810025457 | 101 | 384812571157 |
| `s4c_pfa_plus_hit` | 764460136 | 191 | 146011885976 |

- **DC-8 prims:** sg:`2*6+14=26`; s0:`12*5+9=69`; ovf:`4*5+2=22`; s1:`18*5+6=96`; s2a:`15*5+5=80`; s2b:`9*5+7=52`; s3:`20*5+7=107`; s4a:`23*5+6=121`; s4b:`19*5+6=101`; s4c:`37*5+6=191`.

### DC-9: `p2_bool_narrow_dadda` (exact `Dadda127/255` + saturating `add_u8_cmp` + `inc_cmp`)
| Term | Primitive Formula | Count/Macro | Gates | Total/Macro |
|---|---|---:|---:|---:|
| `dadda127_n1_n2_n3` | `3*(120*(2*xor+2*and+or))=3*600` | 17179869184 | 1800 | 30923764531200 |
| `add_u8_cmp_s1_s2_s3` | `3*(u8_add(40)+u32_inc(64)+cmp40(125)+mux40(120))=3*349` | 17179869184 | 1047 | 17987323035648 |
| `inc_s4a_s4b_s4c` | `CAP_S4A*(inc_cmp_s4a+s4b+s4c): 142 g` | 37828472563 | 142 | 5371643103946 |
| **DC-9 Total** | `sum(DC-9 rows)` | - | - | 54282730670794 |

- **DC-9r2 prim:** inc_s4abc:`40+40+62=142`.

### DC-10: `p2_ctrl_wb_frame_direct` (`M=127`, itemized frames + indexed byte serialization, zero opaque remainder)
| Component | Exact Integer Formula | Gates/Macro |
|---|---|---:|
| `dc_wb_base_additive` | `3*36129042499526` (exact net dc+wb bits after cin1-S0 & O=62 skip; zero subtractions) | 108387127498578 |
| `compress42_reg_kf3` | `38643770*6921 (F67_CAP=38643764+3*2 confirm)` | 267453532170 |
| `check_w7_hit_kf1` | `CAP_W7=48065741*99` | 4758508359 |
| `check_w7p_hit_kf1` | `CAP_W7P=48065741*99` | 4758508359 |
| `confirm_candidate_kf1` | `CAP_F67=38643764*99` | 3825732636 |
| `confirm_full_r42_kf1` | `CAP_W16*(32*mux2+3*dc)=256*(3*32+3)` | 25344 |
| `confirm_full_byte_ser` | `256*256_bytes*write_gates(128,8)=3326` | 217972736 |
| `run_window_r42_kf1` | `4*99` | 396 |
| `phase2_online_ts128` | `12*(50*xor64(64)+25*(and64(64)+xor64(64))+xor64(64))` | 77568 |
| `A1+A2+TS128` | `init_b0(add32/xor32/and32/S0/S1/CH/MJ=2438747+160744)+12*(50*xor64+25*(and64+xor64)+xor64)(74624)` | 2674115 |
| **DC-10 Total** | `sum(DC-10 rows)` | 108668144530261 |

### DC-11: `top_level_dispatcher` (startup + ALL repeated Phase-1/2 window/macro/block loop control, explicit primitive sums)
| Loop / Site | Executions | Lowering (`cmp32=125,add32=154,cmp64/eq64=127,add64=314,and32/or32=32,wb32=96,wb64=192,dc=wb=3`) | Total Gates |
|---|---:|---|---:|
| `turboshake128_init_coins` | 1 | `K_f=1,W_a=256,W_r=0(3)+wb=512*3` | 1539 |
| `startup_dispatch` | 1 | `frame(1,256,32)(99)+184*dc(3)(552)` | 651 |
| `p1_collect_loop` | 356480054 | `P1_G_WIN*(cmp64(127)+eq64(127)+cmp64(127)+or32(32)+add64(314)+eq64(127)+add64(314)+dc(3)+wb(3)=1174)` | 418507583396 |
| `p1_window_loop` | 6124280694425255936 | `P1_G_WIN*P1_N_SUB*(cmp64(127)+add64(314)+cap_cmp64(127)+or32(32)+dc(3)+wb(3)=606)` | 3711314100821705097216 |
| `p1_subwindow_blk_loop` | 387862147312397990362587519254528 | `P1_G_WIN*P1_N_SUB*P1_SUB_BLKS*(cmp64(127)+add64(314)+STOP(3+3*127+4*32+3)+10*_oi(125+154+12+3+3)+wb64(192)=4118)` | 1597216322632454924313135404290146304 |
| `p2_macro_loop` | 3338434490161432826478592 | `R42_G_MACRO*(cmp64(127)+eq64(127)+cmp64(127)+or32(32)+add64(314)+eq64(127)+add64(314)+rst(6*96+6*192)+4*(125+154+3+3)=4036)` | 13473921602291542887667597312 |
| `p2_w15_lo_loop` | 7169233477540893875113197742063616 | `R42_G_MACRO*4*2^29*(cmp32(125)+add32(154)+8*(dc(3)+wb(3))+wb32(96)+3*dc(9)+and32(32)+or32(32)=514)` | 3684986007456019451808183639420698624 |
| **DC-11 Total** | - | `sum(startup + repeated loops)` | 5282202343562399689726963171591125042 |
### DC-12: `p2_onehot_read_r32_bkt` (1-hot binary-tree decoder + AND-XOR lane-select / read/write circuit replacing `p2_mem_r32_ab7` & `p2_mem_r8_ab9`)
| Array Bank / Circuit | Count / Macro | Exhibited 2-input Formula | Gates / Macro |
|---|---:|---|---:|
| `r32_ab7` (`KEY/C7B/C6B/CGIV/M54X/CH54B/CH54X/S6_0..7/WL_6..15/W16/WR_8..10/L17_0..7/B01/D13_ID/g_c_*`, `M=128,w=32`) | 588131168 | `2*(128-2)+32*(2*128-1)=8412` | 4947359385216 |
| `BKT_ORIG` (`M=318,w=8`, `g_bkt_orig`) | 48065867 | `2*(318-2)+8*(2*318-1)=5712` | 274552232304 |

### DC-13: `packed_word_lane_merge_overhead` (explicit `lane_sel=3*w*(256/w-1)` + write `mask_merge=3*w` for all 39 contiguous `P0`/`P2` arrays)
| Group | Rows | Formula (`w=8:744/24, 16:720/48, 32:672/96, 64:576/192`) | Total Gates |
|---|---:|---|---:|
| `p0_lane_merge_31` | 31 | `sum(cnt*(lsel(w)+mmrg_w))` | 66035429416608 |
| `p2_lane_merge_8` | 8 | `R42_G_MACRO*174192961992` | 581531792257472366287046507457675264 |
| `p0_ring_s0inv_k6w_extra` | 9 | `top_*/fin_*/cA/cE/coh_salt/t_ring7+s0inv_r(258*16384*32)+k6w(4153728*63)` | 2280004631766 |
| `p0_w32_ab2_write_deficit` | 1 | `16*(write_gates(1,256)+256*mux2-1158)=16*378` (39/39>=write(nw,256)+768; `g_r42_out` C:4336; `g_c_36x` r=0) | 6048 |
| **DC-13 Total** | 49 | `sum(DC-13 rows)` | 581531792257472366287114822891729686 |

### Table 3.4: Phase-2 Explicit `integer_caps_by_width` & `addressed_memory_caps` Categories (`M=127`, `R42_G_MACRO=3338434490161432826478592`)
| Category (`id`) | Count / Macro | Formula (`mult * ops`) | Unit Cap | Gates / Macro |
|---|---:|---|---:|---:|
| `p2_mem_r8_ab7` | 48066382 | `3338434490161432826478592*48066382` | 3048 | 146506332336 |
| `p2_mem_w8_ab9` | 127 | `3338434490161432826478592*127` | 13310 | 1690370 |
| `p2_mem_w32_ab9` | 635 | `3338434490161432826478592*635` | 50174 | 31860490 |
| `p2_mem_r8_ab6` | 127 | `3338434490161432826478592*127` | 1512 | 192024 |
| `p2_mem_w8_ab6` | 127 | `3338434490161432826478592*127` | 1662 | 211074 |
| `p2_mem_r64_ab3` | 240329340 | `3338434490161432826478592*240329340` | 1344 | 323002632960 |
| `p2_mem_w64_ab3` | 660 | `3338434490161432826478592*660` | 1550 | 1023000 |
| `p2_mem_w8_ab7` | 768 | `3338434490161432826478592*768` | 3326 | 2554368 |
| `p2_int32_add` | 2488252272 | `3338434490161432826478592*2488252272` | 154 | 383190849888 |
| `p2_int32_and` | 1215857070 | `3338434490161432826478592*1215857070` | 32 | 38907426240 |
| `p2_int32_equal` | 86709761 | `3338434490161432826478592*86709761` | 63 | 5462714943 |
| `p2_int32_not_equal` | 2560 | `3338434490161432826478592*2560` | 63 | 161280 |
| `p2_int32_or` | 1263923567 | `3338434490161432826478592*1263923567` | 32 | 40445554144 |
| `p2_int32_subtract` | 1274300132 | `3338434490161432826478592*1274300132` | 154 | 196242220328 |
| `p2_int32_ucompare` | 240328961 | `3338434490161432826478592*240328961` | 125 | 30041120125 |
| `p2_int32_xor` | 3166912776 | `3338434490161432826478592*3166912776` | 32 | 101341208832 |
| `p2_int64_and` | 384526936 | `3338434490161432826478592*384526936` | 64 | 24609723904 |
| `p2_int64_equal` | 336461069 | `3338434490161432826478592*336461069` | 127 | 42730555763 |
| `p2_int64_subtract` | 96131734 | `3338434490161432826478592*96131734` | 314 | 30185364476 |
| `target_compressions` | 38643770 | `38643770*3338434490161432826478592` (`check_w7_hit_r42_dw7z F67_CAP=38643764 + confirm_full_r42 3*2`) @ `N_42=72913` | 72913 | 2817633202010 |
| `top_turboshake_init_int64_or` | 4 | `1*4` | 64 | 256 |

### Table P0-MEM: Phase-0 `addressed_memory_caps` Hard Loop-Cap Derivations (`B_P0_MEM = 169627912532240388`)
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
| `p0_mem_r32_ab5` | 26209746944 | `dp:4153728*4096+fv6:258*16384*2112+sat:128*2048*1024+gj/wf:32*32*64` | 2976 | 78000206905344 |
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
| `check_w7_hit_r42_dw7z` | 13 | 6 | 7 | 0 | 5 | 1 | 7 | 7 |
| `compress42_reg` | 11 | 0 | 136 | 0 | 0 | 0 | 0 | 40 |
| `confirm_full_r42` | 48 | 15 | 25 | 4 | 6 | 9 | 6 | 87 |
| `dfs_dw7z_05fe_1f38115e_flat` | 0 | 10 | 16 | 4 | 38 | 0 | 0 | 0 |
| `dw7z_pack_bkt_b128` | 11 | 1 | 6 | 5 | 0 | 0 | 5 | 29 |
| `phase1_close_f14_survivor` | 56 | 152 | 7 | 1 | 6 | 8 | 14 | 92 |
| `phase1_eval_outer` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `phase1_run_subwindow` | 5 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| `phase2_online_r42` | 6 | 0 | 0 | 0 | 0 | 2 | 4 | 0 |
| `pp_optimize_ring` | 64 | 6 | 45 | 26 | 19 | 9 | 33 | 117 |
| `pp_solve_fv6_cube` | 29 | 2 | 24 | 10 | 3 | 3 | 14 | 32 |
| `preprocess_derive_05fe_constants` | 174 | 57 | 77 | 37 | 24 | 59 | 112 | 150 |
| `r42_p2_b64_eval_q_slots` | 7 | 1 | 88 | 79 | 6 | 1 | 1 | 43 |
| `run_window_r42` | 10 | 1 | 20 | 0 | 0 | 2 | 3 | 5 |
| `turboshake128_block_1344` | 4 | 0 | 2 | 0 | 0 | 3 | 0 | 0 |
| `verify_phase1_core_r42` | 93 | 31 | 47 | 41 | 28 | 4 | 0 | 338 |

### Table UF-1: `LOCAL_NOINLINE` `uframe(K_f, W_a, W_r) = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` Audit (`0` Unbilled)
| Function | Class | `(K_f, W_a, W_r)` | Formula (`g/call`) | `uframe` | Billing Row |
|---|---|---|---:|---:|---|
| `extract_lsbeq_fiber` | high-bit P1 | `(2,576,32)` | `3*1*576+3*2*32+3*2` | 1926 | DC-6 (`1926*CAP_F14/CAP_EQ12`) |
| `bitwave_lsb_exists_full` | high-bit P1 | `(2,416,32)` | `3*1*416+3*2*32+3*2` | 1446 | DC-6 (`1446*CAP_F14/CAP_EQ12`) |
| `find_rch_exact` | high-bit P1 | `(2,288,96)` | `3*1*288+3*2*96+3*2` | 1446 | DC-6 (`3030*P1_RCH_CALLS`) |
| `scan_ch_s0_all` | high-bit P1 | `(2,352,32)` | `3*1*352+3*2*32+3*2` | 1254 | DC-6 (`D8_s3_r8_f7_ver`) |
| `verify_phase1_core_r42` | >=64b P1 | `(1,192,288)` | `3*0*192+3*1*288+3*1` | 867 | DC-6 (`867*P1_D8_MULT`) |
| `count_f7_v16` | >=64b P1 | `(1,32,160)` | `3*0*32+3*1*160+3*1` | 483 | DC-6 (`D8_s3_r8_f7_ver`) |
| `confirm_full_r42` | >=64b P2 | `(1,1344,32)` | `3*0*1344+3*1*32+3*1` | 99 | DC-10 (`99*CAP_W16`) |
| `confirm_candidate_r42` | >=64b P2 | `(1,800,32)` | `3*0*800+3*1*32+3*1` | 99 | DC-10 (`99*CAP_F67`) |
| `check_w7_hit_r42_dw7z` | >=64b P2 | `(1,608,32)` | `3*0*608+3*1*32+3*1` | 99 | DC-10 (`99*CAP_W7`) |
| `compress42_reg` | shared P2 | `(3,768,256)` | `3*2*768+3*3*256+3*3` | 6921 | DC-10 (`6921*(2*CAP_G1+CAP_F67)`) |
| `pp_enum_dg` | cold_preproc P0 | `(6,160,32)` | `3*5*160+3*6*32+3*6` | 2994 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_find_w14_wit` | cold_preproc P0 | `(6,64,32)` | `3*5*64+3*6*32+3*6` | 1554 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_signed_from_mask` | cold_preproc P0 | `(4,64,32)` | `3*3*64+3*4*32+3*4` | 972 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_y3_get` | cold_preproc P0 | `(2,32,32)` | `3*1*32+3*2*32+3*2` | 294 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_x3_get` | cold_preproc P0 | `(2,32,32)` | `3*1*32+3*2*32+3*2` | 294 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_f14_exact_sat` | cold_preproc P0 | `(1,128,32)` | `3*0*128+3*1*32+3*1` | 99 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_s0inv_ch` | cold_preproc P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_naf_wt32` | cold_preproc P0 | `(1,32,32)` | `3*0*32+3*1*32+3*1` | 99 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_solve_fv6_cube` | cold_preproc P0 | `(4,160,32)` | `3*3*160+3*4*32+3*4` | 1836 | DC-0 (`preprocess_derive_05fe_constants`) |
| `pp_optimize_ring` | cold_preproc P0 | `(1,64,32)` | `3*0*64+3*1*32+3*1` | 99 | DC-0 (`preprocess_derive_05fe_constants`) |

## 4. Complete Standalone Freestanding C99 Source
```c
/*r42_dw7z_05fe_1f38115e_b64_m127_min.c: SHA-256 R=42 dW7==0 32br pos4 2CELL B=64 C=4 O=62 slots=318 M=127 ab=7 mem=20 panel_1152 uniform_p0*/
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
#ifndef P1_WIN_BLOCKS
#endif
#ifndef P1_WIN_TRIALS
#endif
#ifndef P1_OUT_CAP_PFX15
#endif
#ifndef P1_WIN_CAP_PFX15
#endif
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
#define P1_SUB_CAP_P17_HI 76800365786374224ULL
#define P1_SUB_CAP_P18_HI 96175684048402768ULL
#define P1_SUB_CAP_EX1_HI 129161704264224240ULL
#define P1_SUB_CAP_EQ17 1139973655678164ULL
#define P1_SUB_CAP_F13_P 195608574897364256ULL
#define P1_SUB_CAP_F13_EX 255886287254800384ULL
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
#define R42_WIN_DRAWS 4294967296ULL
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
_Static_assert((sizeof(g_arena.p0.ht_k)% 32u)== 0u &&(sizeof(g_arena.p0.ht_c)% 32u)== 0u,"g_pp_ht_* 32B aligned");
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
u8 g_r42_out_m0[128];u8 g_r42_out_m1[128];u32 g_r42_found=0u;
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
#define R42_V2_USE_CSA 1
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
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;u8 dp[33],val[33],stk_s[33],stk_w[33];u32 stk_a[33];dp[0]=1u;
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
res.ok=1u;res.wit=0u;res.card=0u;res.m_fix=0u;res.v_fix=0u;return res;}LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id){u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=0u-d15_b;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8],R[8];L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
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
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29],MR[29];ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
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
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;for(u32 di=0u;di<g_ncores;di++){if(g_c_KEY[di]==key)dup=1u;}if(!dup){u32 ci=g_ncores++;u32 _fv_k=(_fam?R42_P2_DW7Z_FV_BASE_1:R42_P2_DW7Z_FV_BASE_0)^(_u0<<24u)^(_u1<<22u)^(_u2<<20u)^(_u3<<18u);g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9[ci]=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14[ci]=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16[ci]=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];g_c_L17_4[ci]=vc.L17[4];g_c_L17_5[ci]=vc.L17[5];g_c_L17_6[ci]=vc.L17[6];g_c_L17_7[ci]=vc.L17[7];g_c_B01[ci]=(u8)sv.b01;g_c_D13_ID[ci]=(u8)d13_id;g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo;static u64 g_p1_q_hi;
static u64 g_win_q_hi,g_win_eq17;static u32 g_p1_lf_q,g_p1_lf_p15,g_p1_lf_p16,g_p1_lf_ex1,g_p1_lf_ahi,g_p1_lf_aexg,g_p1_lf_alo;static u32 g_p1_lf_b4,g_p1_lf_b19,g_p1_lf_b20,g_p1_lf_b23,g_p1_lf_b24,g_p1_lf_b10c,g_p1_lf_b10i;static u64 g_p1_hc_q,g_p1_hc_p15,g_p1_hc_p16,g_p1_hc_ex1,g_p1_hc_ahi,g_p1_hc_aexg,g_p1_hc_alo;static u64 g_p1_hc_b4,g_p1_hc_b19,g_p1_hc_b20,g_p1_hc_b23,g_p1_hc_b24,g_p1_hc_b10c,g_p1_hc_b10i;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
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
u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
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
u32 zq[64],uq[64];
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
u64 B[32];for(u32 i=0u;i<32u;i++)B[i]=0ULL;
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
u32 single=g_pp_k6_sup&~(v4|v2),k6[6];u32 nk=0u;
for(u32 b=0u;b<32u&&nk<4u;b++)if((single>>b)&1u)k6[nk++]=1u<<b;
if((g_pp_k6_sup&v4)==v4&&nk<6u)k6[nk++]=v4;
if((g_pp_k6_sup&v2)==v2&&nk<6u)k6[nk++]=v2;
u32 nm=(1u<<nk);if(nm>PP_RING_K6_MAX)nm=PP_RING_K6_MAX;
u32 k6w[64] __attribute__((aligned(32)));
for(u32 m=0u;m<nm;m++){u32 w=g_pp_w_m1;for(u32 b=0u;b<nk;b++)if((m>>b)&1u)w^=k6[b];k6w[m]=w;}
u64 sv0=g_ts_0,sv1=g_ts_1;
u32 sa=g_in_A17,sd=g_in_db,sg=g_in_gb,sh=g_in_hb,se=g_in_ER15,sl=g_in_AL15;
g_ts_0=0ULL;g_ts_1=0ULL;bool_unpack_r42_outer_0();
u32 vlo[6]={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=~0ULL;g_ts_1=~0ULL;bool_unpack_r42_outer_0();
u32 vhi[6]={g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15};
g_ts_0=sv0;g_ts_1=sv1;g_in_A17=sa;g_in_db=sd;g_in_gb=sg;g_in_hb=sh;g_in_ER15=se;g_in_AL15=sl;
u32 pm[6],pv[6];
for(u32 i=0u;i<6u;i++)pm[i]=~(vlo[i]^vhi[i]);
pv[0]=vlo[0]|g_pp_ring_apm|g_pp_cg25_val_u0;
pv[1]=vlo[1]|g_pp_core_a1_19;
pv[2]=vlo[2]|g_pp_core_e1_20|g_pp_cg25_val_u2;
pv[3]=vlo[3]|g_pp_core_e1_19;
pv[4]=vlo[4]|g_pp_cg25_mask_u4;
pv[5]=vlo[5];
u64 coh_salt[3]={0xC0000001ULL,0xC0000102ULL,0xC0000203ULL};
u32 tA0[4],tAL15[4],tE0[4],tEL15[4],tEL14[4],tAL14[4],twh[4];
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
u32 cA[6]={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6]={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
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
u32 cA[6]={ca^bt,ca,ca+bt,ca-bt,ca+bt,ca};
u32 cE[6]={ce,ce^bt,ce+bt,ce-bt,ce,ce+bt};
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
u32 t_vals[16],t_n0[16],t_n1[16],t_d5[16],nt=0u,ndg=0u;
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
if(g_p1_n_f14<P1_CAP_F14&&!g_p1_win_done){
g_p1_n_f14++;turboshake128_block_1344();g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;
if(phase1_close_f14_survivor())g_p1_win_done=1u;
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
ALWAYS_INLINE void _d3_run_f13_flat(u32 w14_seed){
_D3_SP();
u32 cw0 =(w14_seed & 1u)?(w14_seed ^ 0x00020801u): w14_seed;
for(u32 br0 = 0u;br0 < 2u;br0++){
u32 r0 = _d3_f13_b0_init(br0);
if(r0 >> 7u){
_D3_SE();
u32 rx0 = bool_f13_step_w_1(r0,cw0);
if(rx0 >> 7u){
_D3_SP();
u32 cw2 =((cw0 >> 2u)& 1u)?(cw0 ^ 0x40060204u): cw0;
for(u32 br2 = 0u;br2 < 2u;br2++){
u32 r2 = bool_f13_step_2(rx0,br2);
if(r2 >> 7u){
_D3_SE();u32 r3 = bool_f13_step_w_3(r2,cw2);
if(r3 >> 7u){
_D3_SE();u32 r4 = bool_f13_step_w_4(r3,cw2);
if(r4 >> 7u){
_D3_SE();u32 r5 = bool_f13_step_w_5(r4,cw2);
if(r5 >> 7u){
_D3_SE();u32 r6 = bool_f13_step_w_6(r5,cw2);
if(r6 >> 7u){
_D3_SP();
u32 cw7 =((cw2 >> 7u)& 1u)?(cw2 ^ 0x00000080u): cw2;
for(u32 br7 = 0u;br7 < 2u;br7++){
u32 r7 = bool_f13_step_7(r6,br7);
if(r7 >> 7u){
_D3_SE();u32 r8 = bool_f13_step_w_8(r7,cw7);
if(r8 >> 7u){
_D3_SE();u32 r9 = bool_f13_step_w_9(r8,cw7);
if(r9 >> 7u){
_D3_SE();u32 r10 = bool_f13_step_w_10(r9,cw7);
if(r10 >> 7u){
_D3_SE();u32 r11 = bool_f13_step_w_11(r10,cw7);
if(r11 >> 7u){
_D3_SE();u32 r12 = bool_f13_step_w_12(r11,cw7);
if(r12 >> 7u){
_D3_SE();u32 r13 = bool_f13_step_w_13(r12,cw7);
if(r13 >> 7u){
_D3_SE();u32 r14 = bool_f13_step_w_14(r13,cw7);
if(r14 >> 7u){
_D3_SE();u32 r15 = bool_f13_step_w_15(r14,cw7);
if(r15 >> 7u){
_D3_SE();u32 r16 = bool_f13_step_w_16(r15,cw7);
if(r16 >> 7u){
_D3_SP();
u32 cw17 =((cw7 >> 17u)& 1u)?(cw7 ^ 0x00860000u): cw7;
for(u32 br17 = 0u;br17 < 2u;br17++){
u32 r17 = bool_f13_step_17(r16,br17);
if(r17 >> 7u){
_D3_SP();
u32 cw18 =((cw17 >> 18u)& 1u)?(cw17 ^ 0x00440000u): cw17;
for(u32 br18 = 0u;br18 < 2u;br18++){
u32 r18 = bool_f13_step_18(r17,br18);
if(r18 >> 7u){
_D3_SE();u32 r19 = bool_f13_step_w_19(r18,cw18);
if(r19 >> 7u){
_D3_SE();u32 r20 = bool_f13_step_w_20(r19,cw18);
if(r20 >> 7u){
_D3_SE();u32 r21 = bool_f13_step_w_21(r20,cw18);
if(r21 >> 7u){
_D3_SE();u32 r22 = bool_f13_step_w_22(r21,cw18);
if(r22 >> 7u){
_D3_SE();u32 r23 = bool_f13_step_w_23(r22,cw18);
if(r23 >> 7u){
_D3_SE();u32 r24 = bool_f13_step_w_24(r23,cw18);
if(r24 >> 7u){
_D3_SE();u32 r25 = bool_f13_step_w_25(r24,cw18);
if(r25 >> 7u){
_D3_SE();u32 r26 = bool_f13_step_w_26(r25,cw18);
if(r26 >> 7u){
_D3_SE();u32 r27 = bool_f13_step_w_27(r26,cw18);
if(r27 >> 7u){
_D3_SE();u32 r28 = bool_f13_step_w_28(r27,cw18);
if(r28 >> 7u){
_D3_SE();u32 r29 = bool_f13_step_w_29(r28,cw18);
if(r29 >> 7u){
_D3_SE();u32 r30 = bool_f13_step_w_30(r29,cw18);
if(r30 >> 7u){
_D3_SE();u32 r31 = bool_f13_step_w_31(r30,cw18);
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
LOCAL_NOINLINE void phase1_run_subwindow(void){g_p1_dfs_go=1u;g_p1_q_lo=1u;g_p1_q_hi=0ULL;g_win_q_hi=0ULL;g_win_eq17=0ULL;g_p1_lf_q=1u;g_p1_lf_p15=1u;g_p1_lf_p16=1u;g_p1_lf_ex1=1u;g_p1_lf_ahi=1u;g_p1_lf_aexg=1u;g_p1_lf_alo=1u;g_p1_lf_b4=1u;g_p1_lf_b19=1u;g_p1_lf_b20=1u;g_p1_lf_b23=1u;g_p1_lf_b24=1u;g_p1_lf_b10c=1u;g_p1_lf_b10i=1u;g_p1_hc_q=0ULL;g_p1_hc_p15=0ULL;g_p1_hc_p16=0ULL;g_p1_hc_ex1=0ULL;g_p1_hc_ahi=0ULL;g_p1_hc_aexg=0ULL;g_p1_hc_alo=0ULL;g_p1_hc_b4=0ULL;g_p1_hc_b19=0ULL;g_p1_hc_b20=0ULL;g_p1_hc_b23=0ULL;g_p1_hc_b24=0ULL;g_p1_hc_b10c=0ULL;g_p1_hc_b10i=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();for(u32 _oi=0u;_oi<10u;_oi++){switch(_oi){case 0u:bool_unpack_r42_outer_0();break;case 1u:bool_unpack_r42_outer_1();break;case 2u:bool_unpack_r42_outer_2();break;case 3u:bool_unpack_r42_outer_3();break;case 4u:bool_unpack_r42_outer_4();break;case 5u:bool_unpack_r42_outer_5();break;case 6u:bool_unpack_r42_outer_6();break;case 7u:bool_unpack_r42_outer_7();break;case 8u:bool_unpack_r42_outer_8();break;default:bool_unpack_r42_outer_9();break;}phase1_eval_outer();}g_win_q_hi=g_p1_q_hi;}}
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
#define R42_V10_W14_ZERO 0u
#define R42_V10_C27Z 0u
#define R42_V10_UNROLL 0u
#ifndef R42_P2_V10_T3_C_INC
#define R42_P2_V10_T3_C_INC
#ifndef R42_V10_W14_ZERO
#define R42_V10_W14_ZERO 1u
#endif
#ifndef R42_V10_C27Z
#if R42_V10_W14_ZERO
#define R42_V10_C27Z 9u
#else
#define R42_V10_C27Z 0u
#endif
#endif
#ifndef R42_V10_UNROLL
#define R42_V10_UNROLL 0u
#endif
#if R42_V10_W14_ZERO
#define R42_V10_B0_FREE_BITS (96u - (R42_V10_C27Z))
#else
#define R42_V10_B0_FREE_BITS (128u - (R42_V10_C27Z))
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#define R42_V10_IV0 0x6a09e667u
#define R42_V10_IV1 0xbb67ae85u
#define R42_V10_IV2 0x3c6ef372u
#define R42_V10_IV3 0xa54ff53au
#define R42_V10_IV4 0x510e527fu
#define R42_V10_IV5 0x9b05688cu
#define R42_V10_IV6 0x1f83d9abu
#define R42_V10_IV7 0x5be0cd19u
#define R42_V10_RR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define R42_V10_S0(x) (R42_V10_RR((x),2u)^R42_V10_RR((x),13u)^R42_V10_RR((x),22u))
#define R42_V10_S1(x) (R42_V10_RR((x),6u)^R42_V10_RR((x),11u)^R42_V10_RR((x),25u))
#define R42_V10_s0(x) (R42_V10_RR((x),7u)^R42_V10_RR((x),18u)^((x)>>3u))
#define R42_V10_s1(x) (R42_V10_RR((x),17u)^R42_V10_RR((x),19u)^((x)>>10u))
#define R42_V10_CH(e,f,g) ((g)^((e)&((f)^(g))))
#define R42_V10_MJ(a,b,c) (((a)&(b))|((c)&((a)^(b))))
static const u32 R42_V10_K[42] ={
0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
0xa2bfe8a1u,0xa81a664bu
};
ALWAYS_INLINE u32 r42_v10_parity32(u32 x){
x ^= x >> 16u;x ^= x >> 8u;x ^= x >> 4u;x ^= x >> 2u;x ^= x >> 1u;
return x & 1u;
}
ALWAYS_INLINE u32 r42_v10_s0_inv(u32 y){u32 x=0u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[0u])<<0u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[1u])<<1u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[2u])<<2u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[3u])<<3u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[4u])<<4u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[5u])<<5u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[6u])<<6u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[7u])<<7u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[8u])<<8u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[9u])<<9u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[10u])<<10u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[11u])<<11u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[12u])<<12u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[13u])<<13u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[14u])<<14u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[15u])<<15u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[16u])<<16u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[17u])<<17u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[18u])<<18u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[19u])<<19u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[20u])<<20u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[21u])<<21u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[22u])<<22u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[23u])<<23u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[24u])<<24u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[25u])<<25u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[26u])<<26u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[27u])<<27u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[28u])<<28u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[29u])<<29u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[30u])<<30u;x|=r42_v10_parity32(y&g_pp_s0inv_rows[31u])<<31u;return x;}
ALWAYS_INLINE u32 r42_v10_r41_lo15(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 *cout){
u32 g353=((e>>6u)&1u)^((e>>11u)&1u);
u32 g354=((e>>25u)&1u)^g353;
u32 g355=((f>>0u)&1u)^((g>>0u)&1u);
u32 g356=((e>>0u)&1u)&g355;
u32 g357=((g>>0u)&1u)^g356;
u32 g358=((a>>2u)&1u)^((a>>13u)&1u);
u32 g359=((a>>22u)&1u)^g358;
u32 g360=((b>>0u)&1u)^((c>>0u)&1u);
u32 g361=((a>>0u)&1u)^((b>>0u)&1u);
u32 g362=g360&g361;
u32 g363=((b>>0u)&1u)^g362;
u32 g364=((w39>>17u)&1u)^((w39>>19u)&1u);
u32 g365=((w39>>10u)&1u)^g364;
u32 g366=((w26>>7u)&1u)^((w26>>18u)&1u);
u32 g367=((w26>>3u)&1u)^g366;
u32 g368=((e>>7u)&1u)^((e>>12u)&1u);
u32 g369=((e>>26u)&1u)^g368;
u32 g370=((f>>1u)&1u)^((g>>1u)&1u);
u32 g371=((e>>1u)&1u)&g370;
u32 g372=((g>>1u)&1u)^g371;
u32 g373=((a>>3u)&1u)^((a>>14u)&1u);
u32 g374=((a>>23u)&1u)^g373;
u32 g375=((b>>1u)&1u)^((c>>1u)&1u);
u32 g376=((a>>1u)&1u)^((b>>1u)&1u);
u32 g377=g375&g376;
u32 g378=((b>>1u)&1u)^g377;
u32 g379=((w39>>18u)&1u)^((w39>>20u)&1u);
u32 g380=((w39>>11u)&1u)^g379;
u32 g381=((w26>>8u)&1u)^((w26>>19u)&1u);
u32 g382=((w26>>4u)&1u)^g381;
u32 g383=((e>>8u)&1u)^((e>>13u)&1u);
u32 g384=((e>>27u)&1u)^g383;
u32 g385=((f>>2u)&1u)^((g>>2u)&1u);
u32 g386=((e>>2u)&1u)&g385;
u32 g387=((g>>2u)&1u)^g386;
u32 g388=((a>>4u)&1u)^((a>>15u)&1u);
u32 g389=((a>>24u)&1u)^g388;
u32 g390=((b>>2u)&1u)^((c>>2u)&1u);
u32 g391=((a>>2u)&1u)^((b>>2u)&1u);
u32 g392=g390&g391;
u32 g393=((b>>2u)&1u)^g392;
u32 g394=((w39>>19u)&1u)^((w39>>21u)&1u);
u32 g395=((w39>>12u)&1u)^g394;
u32 g396=((w26>>9u)&1u)^((w26>>20u)&1u);
u32 g397=((w26>>5u)&1u)^g396;
u32 g398=((e>>9u)&1u)^((e>>14u)&1u);
u32 g399=((e>>28u)&1u)^g398;
u32 g400=((f>>3u)&1u)^((g>>3u)&1u);
u32 g401=((e>>3u)&1u)&g400;
u32 g402=((g>>3u)&1u)^g401;
u32 g403=((a>>5u)&1u)^((a>>16u)&1u);
u32 g404=((a>>25u)&1u)^g403;
u32 g405=((b>>3u)&1u)^((c>>3u)&1u);
u32 g406=((a>>3u)&1u)^((b>>3u)&1u);
u32 g407=g405&g406;
u32 g408=((b>>3u)&1u)^g407;
u32 g409=((w39>>20u)&1u)^((w39>>22u)&1u);
u32 g410=((w39>>13u)&1u)^g409;
u32 g411=((w26>>10u)&1u)^((w26>>21u)&1u);
u32 g412=((w26>>6u)&1u)^g411;
u32 g413=((e>>10u)&1u)^((e>>15u)&1u);
u32 g414=((e>>29u)&1u)^g413;
u32 g415=((f>>4u)&1u)^((g>>4u)&1u);
u32 g416=((e>>4u)&1u)&g415;
u32 g417=((g>>4u)&1u)^g416;
u32 g418=((a>>6u)&1u)^((a>>17u)&1u);
u32 g419=((a>>26u)&1u)^g418;
u32 g420=((b>>4u)&1u)^((c>>4u)&1u);
u32 g421=((a>>4u)&1u)^((b>>4u)&1u);
u32 g422=g420&g421;
u32 g423=((b>>4u)&1u)^g422;
u32 g424=((w39>>21u)&1u)^((w39>>23u)&1u);
u32 g425=((w39>>14u)&1u)^g424;
u32 g426=((w26>>11u)&1u)^((w26>>22u)&1u);
u32 g427=((w26>>7u)&1u)^g426;
u32 g428=((e>>11u)&1u)^((e>>16u)&1u);
u32 g429=((e>>30u)&1u)^g428;
u32 g430=((f>>5u)&1u)^((g>>5u)&1u);
u32 g431=((e>>5u)&1u)&g430;
u32 g432=((g>>5u)&1u)^g431;
u32 g433=((a>>7u)&1u)^((a>>18u)&1u);
u32 g434=((a>>27u)&1u)^g433;
u32 g435=((b>>5u)&1u)^((c>>5u)&1u);
u32 g436=((a>>5u)&1u)^((b>>5u)&1u);
u32 g437=g435&g436;
u32 g438=((b>>5u)&1u)^g437;
u32 g439=((w39>>22u)&1u)^((w39>>24u)&1u);
u32 g440=((w39>>15u)&1u)^g439;
u32 g441=((w26>>12u)&1u)^((w26>>23u)&1u);
u32 g442=((w26>>8u)&1u)^g441;
u32 g443=((e>>12u)&1u)^((e>>17u)&1u);
u32 g444=((e>>31u)&1u)^g443;
u32 g445=((f>>6u)&1u)^((g>>6u)&1u);
u32 g446=((e>>6u)&1u)&g445;
u32 g447=((g>>6u)&1u)^g446;
u32 g448=((a>>8u)&1u)^((a>>19u)&1u);
u32 g449=((a>>28u)&1u)^g448;
u32 g450=((b>>6u)&1u)^((c>>6u)&1u);
u32 g451=((a>>6u)&1u)^((b>>6u)&1u);
u32 g452=g450&g451;
u32 g453=((b>>6u)&1u)^g452;
u32 g454=((w39>>23u)&1u)^((w39>>25u)&1u);
u32 g455=((w39>>16u)&1u)^g454;
u32 g456=((w26>>13u)&1u)^((w26>>24u)&1u);
u32 g457=((w26>>9u)&1u)^g456;
u32 g458=((e>>13u)&1u)^((e>>18u)&1u);
u32 g459=((e>>0u)&1u)^g458;
u32 g460=((f>>7u)&1u)^((g>>7u)&1u);
u32 g461=((e>>7u)&1u)&g460;
u32 g462=((g>>7u)&1u)^g461;
u32 g463=((a>>9u)&1u)^((a>>20u)&1u);
u32 g464=((a>>29u)&1u)^g463;
u32 g465=((b>>7u)&1u)^((c>>7u)&1u);
u32 g466=((a>>7u)&1u)^((b>>7u)&1u);
u32 g467=g465&g466;
u32 g468=((b>>7u)&1u)^g467;
u32 g469=((w39>>24u)&1u)^((w39>>26u)&1u);
u32 g470=((w39>>17u)&1u)^g469;
u32 g471=((w26>>14u)&1u)^((w26>>25u)&1u);
u32 g472=((w26>>10u)&1u)^g471;
u32 g473=((e>>14u)&1u)^((e>>19u)&1u);
u32 g474=((e>>1u)&1u)^g473;
u32 g475=((f>>8u)&1u)^((g>>8u)&1u);
u32 g476=((e>>8u)&1u)&g475;
u32 g477=((g>>8u)&1u)^g476;
u32 g478=((a>>10u)&1u)^((a>>21u)&1u);
u32 g479=((a>>30u)&1u)^g478;
u32 g480=((b>>8u)&1u)^((c>>8u)&1u);
u32 g481=((a>>8u)&1u)^((b>>8u)&1u);
u32 g482=g480&g481;
u32 g483=((b>>8u)&1u)^g482;
u32 g484=((w39>>25u)&1u)^((w39>>27u)&1u);
u32 g485=((w39>>18u)&1u)^g484;
u32 g486=((w26>>15u)&1u)^((w26>>26u)&1u);
u32 g487=((w26>>11u)&1u)^g486;
u32 g488=((e>>15u)&1u)^((e>>20u)&1u);
u32 g489=((e>>2u)&1u)^g488;
u32 g490=((f>>9u)&1u)^((g>>9u)&1u);
u32 g491=((e>>9u)&1u)&g490;
u32 g492=((g>>9u)&1u)^g491;
u32 g493=((a>>11u)&1u)^((a>>22u)&1u);
u32 g494=((a>>31u)&1u)^g493;
u32 g495=((b>>9u)&1u)^((c>>9u)&1u);
u32 g496=((a>>9u)&1u)^((b>>9u)&1u);
u32 g497=g495&g496;
u32 g498=((b>>9u)&1u)^g497;
u32 g499=((w39>>26u)&1u)^((w39>>28u)&1u);
u32 g500=((w39>>19u)&1u)^g499;
u32 g501=((w26>>16u)&1u)^((w26>>27u)&1u);
u32 g502=((w26>>12u)&1u)^g501;
u32 g503=((e>>16u)&1u)^((e>>21u)&1u);
u32 g504=((e>>3u)&1u)^g503;
u32 g505=((f>>10u)&1u)^((g>>10u)&1u);
u32 g506=((e>>10u)&1u)&g505;
u32 g507=((g>>10u)&1u)^g506;
u32 g508=((a>>12u)&1u)^((a>>23u)&1u);
u32 g509=((a>>0u)&1u)^g508;
u32 g510=((b>>10u)&1u)^((c>>10u)&1u);
u32 g511=((a>>10u)&1u)^((b>>10u)&1u);
u32 g512=g510&g511;
u32 g513=((b>>10u)&1u)^g512;
u32 g514=((w39>>27u)&1u)^((w39>>29u)&1u);
u32 g515=((w39>>20u)&1u)^g514;
u32 g516=((w26>>17u)&1u)^((w26>>28u)&1u);
u32 g517=((w26>>13u)&1u)^g516;
u32 g518=((e>>17u)&1u)^((e>>22u)&1u);
u32 g519=((e>>4u)&1u)^g518;
u32 g520=((f>>11u)&1u)^((g>>11u)&1u);
u32 g521=((e>>11u)&1u)&g520;
u32 g522=((g>>11u)&1u)^g521;
u32 g523=((a>>13u)&1u)^((a>>24u)&1u);
u32 g524=((a>>1u)&1u)^g523;
u32 g525=((b>>11u)&1u)^((c>>11u)&1u);
u32 g526=((a>>11u)&1u)^((b>>11u)&1u);
u32 g527=g525&g526;
u32 g528=((b>>11u)&1u)^g527;
u32 g529=((w39>>28u)&1u)^((w39>>30u)&1u);
u32 g530=((w39>>21u)&1u)^g529;
u32 g531=((w26>>18u)&1u)^((w26>>29u)&1u);
u32 g532=((w26>>14u)&1u)^g531;
u32 g533=((e>>18u)&1u)^((e>>23u)&1u);
u32 g534=((e>>5u)&1u)^g533;
u32 g535=((f>>12u)&1u)^((g>>12u)&1u);
u32 g536=((e>>12u)&1u)&g535;
u32 g537=((g>>12u)&1u)^g536;
u32 g538=((a>>14u)&1u)^((a>>25u)&1u);
u32 g539=((a>>2u)&1u)^g538;
u32 g540=((b>>12u)&1u)^((c>>12u)&1u);
u32 g541=((a>>12u)&1u)^((b>>12u)&1u);
u32 g542=g540&g541;
u32 g543=((b>>12u)&1u)^g542;
u32 g544=((w39>>29u)&1u)^((w39>>31u)&1u);
u32 g545=((w39>>22u)&1u)^g544;
u32 g546=((w26>>19u)&1u)^((w26>>30u)&1u);
u32 g547=((w26>>15u)&1u)^g546;
u32 g548=((e>>19u)&1u)^((e>>24u)&1u);
u32 g549=((e>>6u)&1u)^g548;
u32 g550=((f>>13u)&1u)^((g>>13u)&1u);
u32 g551=((e>>13u)&1u)&g550;
u32 g552=((g>>13u)&1u)^g551;
u32 g553=((a>>15u)&1u)^((a>>26u)&1u);
u32 g554=((a>>3u)&1u)^g553;
u32 g555=((b>>13u)&1u)^((c>>13u)&1u);
u32 g556=((a>>13u)&1u)^((b>>13u)&1u);
u32 g557=g555&g556;
u32 g558=((b>>13u)&1u)^g557;
u32 g559=((w39>>0u)&1u)^((w39>>30u)&1u);
u32 g560=((w39>>23u)&1u)^g559;
u32 g561=((w26>>20u)&1u)^((w26>>31u)&1u);
u32 g562=((w26>>16u)&1u)^g561;
u32 g563=((e>>20u)&1u)^((e>>25u)&1u);
u32 g564=((e>>7u)&1u)^g563;
u32 g565=((f>>14u)&1u)^((g>>14u)&1u);
u32 g566=((e>>14u)&1u)&g565;
u32 g567=((g>>14u)&1u)^g566;
u32 g568=((a>>16u)&1u)^((a>>27u)&1u);
u32 g569=((a>>4u)&1u)^g568;
u32 g570=((b>>14u)&1u)^((c>>14u)&1u);
u32 g571=((a>>14u)&1u)^((b>>14u)&1u);
u32 g572=g570&g571;
u32 g573=((b>>14u)&1u)^g572;
u32 g574=((w39>>1u)&1u)^((w39>>31u)&1u);
u32 g575=((w39>>24u)&1u)^g574;
u32 g576=((w26>>0u)&1u)^((w26>>21u)&1u);
u32 g577=((w26>>17u)&1u)^g576;
u32 g578=((h>>0u)&1u)^g354;
u32 g579=g357^g578;
u32 g580=((h>>0u)&1u)&g354;
u32 g581=g357&g578;
u32 g582=g580|g581;
u32 g583=g359^g363;
u32 g584=g365^g583;
u32 g585=g359&g363;
u32 g586=g365&g583;
u32 g587=g585|g586;
u32 g588=((w34>>0u)&1u)^g367;
u32 g589=((w25>>0u)&1u)^g588;
u32 g590=((w34>>0u)&1u)&g367;
u32 g591=((w25>>0u)&1u)&g588;
u32 g592=g590|g591;
u32 g593=g579^g584;
u32 g594=g589^g593;
u32 g595=g579&g584;
u32 g596=g589&g593;
u32 g597=g595|g596;
u32 g598=((h>>1u)&1u)^g369;
u32 g599=((h>>1u)&1u)|g369;
u32 g600=g372^g374;
u32 g601=g378^g600;
u32 g602=g372&g374;
u32 g603=g378&g600;
u32 g604=g602|g603;
u32 g605=((w34>>1u)&1u)^g380;
u32 g606=g382^g605;
u32 g607=((w34>>1u)&1u)&g380;
u32 g608=g382&g605;
u32 g609=g607|g608;
u32 g610=((w25>>1u)&1u)^g582;
u32 g611=g587^g610;
u32 g612=((w25>>1u)&1u)&g582;
u32 g613=g587&g610;
u32 g614=g612|g613;
u32 g615=g592^g597;
u32 g616=(g598^1u)^g615;
u32 g617=g592&g597;
u32 g618=(g598^1u)&g615;
u32 g619=g617|g618;
u32 g620=g601^g606;
u32 g621=g611^g620;
u32 g622=g601&g606;
u32 g623=g611&g620;
u32 g624=g622|g623;
u32 g625=g616^g621;
u32 g626=g616&g621;
u32 g627=((h>>2u)&1u)^g384;
u32 g628=g387^g627;
u32 g629=((h>>2u)&1u)&g384;
u32 g630=g387&g627;
u32 g631=g629|g630;
u32 g632=g389^g393;
u32 g633=g395^g632;
u32 g634=g389&g393;
u32 g635=g395&g632;
u32 g636=g634|g635;
u32 g637=((w34>>2u)&1u)^g397;
u32 g638=((w25>>2u)&1u)^g637;
u32 g639=((w34>>2u)&1u)&g397;
u32 g640=((w25>>2u)&1u)&g637;
u32 g641=g639|g640;
u32 g642=g599^g604;
u32 g643=g609^g642;
u32 g644=g599&g604;
u32 g645=g609&g642;
u32 g646=g644|g645;
u32 g647=g614^g619;
u32 g648=g624^g647;
u32 g649=g614&g619;
u32 g650=g624&g647;
u32 g651=g649|g650;
u32 g652=g626^g628;
u32 g653=g633^g652;
u32 g654=g626&g628;
u32 g655=g633&g652;
u32 g656=g654|g655;
u32 g657=g638^g643;
u32 g658=g648^g657;
u32 g659=g638&g643;
u32 g660=g648&g657;
u32 g661=g659|g660;
u32 g662=g653^g658;
u32 g663=g653&g658;
u32 g664=((h>>3u)&1u)^g399;
u32 g665=g402^g664;
u32 g666=((h>>3u)&1u)&g399;
u32 g667=g402&g664;
u32 g668=g666|g667;
u32 g669=g404^g408;
u32 g670=g410^g669;
u32 g671=g404&g408;
u32 g672=g410&g669;
u32 g673=g671|g672;
u32 g674=((w34>>3u)&1u)^g412;
u32 g675=((w25>>3u)&1u)^g674;
u32 g676=((w34>>3u)&1u)&g412;
u32 g677=((w25>>3u)&1u)&g674;
u32 g678=g676|g677;
u32 g679=g631^g636;
u32 g680=g641^g679;
u32 g681=g631&g636;
u32 g682=g641&g679;
u32 g683=g681|g682;
u32 g684=g646^g651;
u32 g685=g656^g684;
u32 g686=g646&g651;
u32 g687=g656&g684;
u32 g688=g686|g687;
u32 g689=g661^g663;
u32 g690=g665^g689;
u32 g691=g661&g663;
u32 g692=g665&g689;
u32 g693=g691|g692;
u32 g694=g670^g675;
u32 g695=g680^g694;
u32 g696=g670&g675;
u32 g697=g680&g694;
u32 g698=g696|g697;
u32 g699=g685^g690;
u32 g700=g695^g699;
u32 g701=g685&g690;
u32 g702=g695&g699;
u32 g703=g701|g702;
u32 g704=((h>>4u)&1u)^g414;
u32 g705=((h>>4u)&1u)|g414;
u32 g706=g417^g419;
u32 g707=g423^g706;
u32 g708=g417&g419;
u32 g709=g423&g706;
u32 g710=g708|g709;
u32 g711=((w34>>4u)&1u)^g425;
u32 g712=g427^g711;
u32 g713=((w34>>4u)&1u)&g425;
u32 g714=g427&g711;
u32 g715=g713|g714;
u32 g716=((w25>>4u)&1u)^g668;
u32 g717=g673^g716;
u32 g718=((w25>>4u)&1u)&g668;
u32 g719=g673&g716;
u32 g720=g718|g719;
u32 g721=g678^g683;
u32 g722=g688^g721;
u32 g723=g678&g683;
u32 g724=g688&g721;
u32 g725=g723|g724;
u32 g726=g693^g698;
u32 g727=g703^g726;
u32 g728=g693&g698;
u32 g729=g703&g726;
u32 g730=g728|g729;
u32 g731=(g704^1u)^g707;
u32 g732=g712^g731;
u32 g733=(g704^1u)&g707;
u32 g734=g712&g731;
u32 g735=g733|g734;
u32 g736=g717^g722;
u32 g737=g727^g736;
u32 g738=g717&g722;
u32 g739=g727&g736;
u32 g740=g738|g739;
u32 g741=g732^g737;
u32 g742=g732&g737;
u32 g743=((h>>5u)&1u)^g429;
u32 g744=((h>>5u)&1u)|g429;
u32 g745=g432^g434;
u32 g746=g438^g745;
u32 g747=g432&g434;
u32 g748=g438&g745;
u32 g749=g747|g748;
u32 g750=((w34>>5u)&1u)^g440;
u32 g751=g442^g750;
u32 g752=((w34>>5u)&1u)&g440;
u32 g753=g442&g750;
u32 g754=g752|g753;
u32 g755=((w25>>5u)&1u)^g705;
u32 g756=g710^g755;
u32 g757=((w25>>5u)&1u)&g705;
u32 g758=g710&g755;
u32 g759=g757|g758;
u32 g760=g715^g720;
u32 g761=g725^g760;
u32 g762=g715&g720;
u32 g763=g725&g760;
u32 g764=g762|g763;
u32 g765=g730^g735;
u32 g766=g740^g765;
u32 g767=g730&g735;
u32 g768=g740&g765;
u32 g769=g767|g768;
u32 g770=g742^(g743^1u);
u32 g771=g746^g770;
u32 g772=g742&(g743^1u);
u32 g773=g746&g770;
u32 g774=g772|g773;
u32 g775=g751^g756;
u32 g776=g761^g775;
u32 g777=g751&g756;
u32 g778=g761&g775;
u32 g779=g777|g778;
u32 g780=g766^g771;
u32 g781=g776^g780;
u32 g782=g766&g771;
u32 g783=g776&g780;
u32 g784=g782|g783;
u32 g785=((h>>6u)&1u)^g444;
u32 g786=g447^g785;
u32 g787=((h>>6u)&1u)&g444;
u32 g788=g447&g785;
u32 g789=g787|g788;
u32 g790=g449^g453;
u32 g791=g455^g790;
u32 g792=g449&g453;
u32 g793=g455&g790;
u32 g794=g792|g793;
u32 g795=((w34>>6u)&1u)^g457;
u32 g796=((w25>>6u)&1u)^g795;
u32 g797=((w34>>6u)&1u)&g457;
u32 g798=((w25>>6u)&1u)&g795;
u32 g799=g797|g798;
u32 g800=g744^g749;
u32 g801=g754^g800;
u32 g802=g744&g749;
u32 g803=g754&g800;
u32 g804=g802|g803;
u32 g805=g759^g764;
u32 g806=g769^g805;
u32 g807=g759&g764;
u32 g808=g769&g805;
u32 g809=g807|g808;
u32 g810=g774^g779;
u32 g811=g784^g810;
u32 g812=g774&g779;
u32 g813=g784&g810;
u32 g814=g812|g813;
u32 g815=g786^g791;
u32 g816=g796^g815;
u32 g817=g786&g791;
u32 g818=g796&g815;
u32 g819=g817|g818;
u32 g820=g801^g806;
u32 g821=g811^g820;
u32 g822=g801&g806;
u32 g823=g811&g820;
u32 g824=g822|g823;
u32 g825=g816^g821;
u32 g826=g816&g821;
u32 g827=((h>>7u)&1u)^g459;
u32 g828=((h>>7u)&1u)|g459;
u32 g829=g462^g464;
u32 g830=g468^g829;
u32 g831=g462&g464;
u32 g832=g468&g829;
u32 g833=g831|g832;
u32 g834=((w34>>7u)&1u)^g470;
u32 g835=g472^g834;
u32 g836=((w34>>7u)&1u)&g470;
u32 g837=g472&g834;
u32 g838=g836|g837;
u32 g839=((w25>>7u)&1u)^g789;
u32 g840=g794^g839;
u32 g841=((w25>>7u)&1u)&g789;
u32 g842=g794&g839;
u32 g843=g841|g842;
u32 g844=g799^g804;
u32 g845=g809^g844;
u32 g846=g799&g804;
u32 g847=g809&g844;
u32 g848=g846|g847;
u32 g849=g814^g819;
u32 g850=g824^g849;
u32 g851=g814&g819;
u32 g852=g824&g849;
u32 g853=g851|g852;
u32 g854=g826^(g827^1u);
u32 g855=g830^g854;
u32 g856=g826&(g827^1u);
u32 g857=g830&g854;
u32 g858=g856|g857;
u32 g859=g835^g840;
u32 g860=g845^g859;
u32 g861=g835&g840;
u32 g862=g845&g859;
u32 g863=g861|g862;
u32 g864=g850^g855;
u32 g865=g860^g864;
u32 g866=g850&g855;
u32 g867=g860&g864;
u32 g868=g866|g867;
u32 g869=((h>>8u)&1u)^g474;
u32 g870=g477^g869;
u32 g871=((h>>8u)&1u)&g474;
u32 g872=g477&g869;
u32 g873=g871|g872;
u32 g874=g479^g483;
u32 g875=g485^g874;
u32 g876=g479&g483;
u32 g877=g485&g874;
u32 g878=g876|g877;
u32 g879=((w34>>8u)&1u)^g487;
u32 g880=((w25>>8u)&1u)^g879;
u32 g881=((w34>>8u)&1u)&g487;
u32 g882=((w25>>8u)&1u)&g879;
u32 g883=g881|g882;
u32 g884=g828^g833;
u32 g885=g838^g884;
u32 g886=g828&g833;
u32 g887=g838&g884;
u32 g888=g886|g887;
u32 g889=g843^g848;
u32 g890=g853^g889;
u32 g891=g843&g848;
u32 g892=g853&g889;
u32 g893=g891|g892;
u32 g894=g858^g863;
u32 g895=g868^g894;
u32 g896=g858&g863;
u32 g897=g868&g894;
u32 g898=g896|g897;
u32 g899=g870^g875;
u32 g900=g880^g899;
u32 g901=g870&g875;
u32 g902=g880&g899;
u32 g903=g901|g902;
u32 g904=g885^g890;
u32 g905=g895^g904;
u32 g906=g885&g890;
u32 g907=g895&g904;
u32 g908=g906|g907;
u32 g909=g900^g905;
u32 g910=g900&g905;
u32 g911=((h>>9u)&1u)^g489;
u32 g912=g492^g911;
u32 g913=((h>>9u)&1u)&g489;
u32 g914=g492&g911;
u32 g915=g913|g914;
u32 g916=g494^g498;
u32 g917=g500^g916;
u32 g918=g494&g498;
u32 g919=g500&g916;
u32 g920=g918|g919;
u32 g921=((w34>>9u)&1u)^g502;
u32 g922=((w25>>9u)&1u)^g921;
u32 g923=((w34>>9u)&1u)&g502;
u32 g924=((w25>>9u)&1u)&g921;
u32 g925=g923|g924;
u32 g926=g873^g878;
u32 g927=g883^g926;
u32 g928=g873&g878;
u32 g929=g883&g926;
u32 g930=g928|g929;
u32 g931=g888^g893;
u32 g932=g898^g931;
u32 g933=g888&g893;
u32 g934=g898&g931;
u32 g935=g933|g934;
u32 g936=g903^g908;
u32 g937=g910^g936;
u32 g938=g903&g908;
u32 g939=g910&g936;
u32 g940=g938|g939;
u32 g941=g912^g917;
u32 g942=g922^g941;
u32 g943=g912&g917;
u32 g944=g922&g941;
u32 g945=g943|g944;
u32 g946=g927^g932;
u32 g947=g937^g946;
u32 g948=g927&g932;
u32 g949=g937&g946;
u32 g950=g948|g949;
u32 g951=g942^g947;
u32 g952=g942&g947;
u32 g953=((h>>10u)&1u)^g504;
u32 g954=((h>>10u)&1u)|g504;
u32 g955=g507^g509;
u32 g956=g513^g955;
u32 g957=g507&g509;
u32 g958=g513&g955;
u32 g959=g957|g958;
u32 g960=((w34>>10u)&1u)^g515;
u32 g961=g517^g960;
u32 g962=((w34>>10u)&1u)&g515;
u32 g963=g517&g960;
u32 g964=g962|g963;
u32 g965=((w25>>10u)&1u)^g915;
u32 g966=g920^g965;
u32 g967=((w25>>10u)&1u)&g915;
u32 g968=g920&g965;
u32 g969=g967|g968;
u32 g970=g925^g930;
u32 g971=g935^g970;
u32 g972=g925&g930;
u32 g973=g935&g970;
u32 g974=g972|g973;
u32 g975=g940^g945;
u32 g976=g950^g975;
u32 g977=g940&g945;
u32 g978=g950&g975;
u32 g979=g977|g978;
u32 g980=g952^(g953^1u);
u32 g981=g956^g980;
u32 g982=g952&(g953^1u);
u32 g983=g956&g980;
u32 g984=g982|g983;
u32 g985=g961^g966;
u32 g986=g971^g985;
u32 g987=g961&g966;
u32 g988=g971&g985;
u32 g989=g987|g988;
u32 g990=g976^g981;
u32 g991=g986^g990;
u32 g992=g976&g981;
u32 g993=g986&g990;
u32 g994=g992|g993;
u32 g995=((h>>11u)&1u)^g519;
u32 g996=((h>>11u)&1u)|g519;
u32 g997=g522^g524;
u32 g998=g528^g997;
u32 g999=g522&g524;
u32 g1000=g528&g997;
u32 g1001=g999|g1000;
u32 g1002=((w34>>11u)&1u)^g530;
u32 g1003=g532^g1002;
u32 g1004=((w34>>11u)&1u)&g530;
u32 g1005=g532&g1002;
u32 g1006=g1004|g1005;
u32 g1007=((w25>>11u)&1u)^g954;
u32 g1008=g959^g1007;
u32 g1009=((w25>>11u)&1u)&g954;
u32 g1010=g959&g1007;
u32 g1011=g1009|g1010;
u32 g1012=g964^g969;
u32 g1013=g974^g1012;
u32 g1014=g964&g969;
u32 g1015=g974&g1012;
u32 g1016=g1014|g1015;
u32 g1017=g979^g984;
u32 g1018=g989^g1017;
u32 g1019=g979&g984;
u32 g1020=g989&g1017;
u32 g1021=g1019|g1020;
u32 g1022=g994^(g995^1u);
u32 g1023=g998^g1022;
u32 g1024=g994&(g995^1u);
u32 g1025=g998&g1022;
u32 g1026=g1024|g1025;
u32 g1027=g1003^g1008;
u32 g1028=g1013^g1027;
u32 g1029=g1003&g1008;
u32 g1030=g1013&g1027;
u32 g1031=g1029|g1030;
u32 g1032=g1018^g1023;
u32 g1033=g1028^g1032;
u32 g1034=g1018&g1023;
u32 g1035=g1028&g1032;
u32 g1036=g1034|g1035;
u32 g1037=((h>>12u)&1u)^g534;
u32 g1038=g537^g1037;
u32 g1039=((h>>12u)&1u)&g534;
u32 g1040=g537&g1037;
u32 g1041=g1039|g1040;
u32 g1042=g539^g543;
u32 g1043=g545^g1042;
u32 g1044=g539&g543;
u32 g1045=g545&g1042;
u32 g1046=g1044|g1045;
u32 g1047=((w34>>12u)&1u)^g547;
u32 g1048=((w25>>12u)&1u)^g1047;
u32 g1049=((w34>>12u)&1u)&g547;
u32 g1050=((w25>>12u)&1u)&g1047;
u32 g1051=g1049|g1050;
u32 g1052=g996^g1001;
u32 g1053=g1006^g1052;
u32 g1054=g996&g1001;
u32 g1055=g1006&g1052;
u32 g1056=g1054|g1055;
u32 g1057=g1011^g1016;
u32 g1058=g1021^g1057;
u32 g1059=g1011&g1016;
u32 g1060=g1021&g1057;
u32 g1061=g1059|g1060;
u32 g1062=g1026^g1031;
u32 g1063=g1036^g1062;
u32 g1064=g1026&g1031;
u32 g1065=g1036&g1062;
u32 g1066=g1064|g1065;
u32 g1067=g1038^g1043;
u32 g1068=g1048^g1067;
u32 g1069=g1038&g1043;
u32 g1070=g1048&g1067;
u32 g1071=g1069|g1070;
u32 g1072=g1053^g1058;
u32 g1073=g1063^g1072;
u32 g1074=g1053&g1058;
u32 g1075=g1063&g1072;
u32 g1076=g1074|g1075;
u32 g1077=g1068^g1073;
u32 g1078=g1068&g1073;
u32 g1079=((h>>13u)&1u)^g549;
u32 g1080=g552^g1079;
u32 g1081=((h>>13u)&1u)&g549;
u32 g1082=g552&g1079;
u32 g1083=g1081|g1082;
u32 g1084=g554^g558;
u32 g1085=g560^g1084;
u32 g1086=g554&g558;
u32 g1087=g560&g1084;
u32 g1088=g1086|g1087;
u32 g1089=((w34>>13u)&1u)^g562;
u32 g1090=((w25>>13u)&1u)^g1089;
u32 g1091=((w34>>13u)&1u)&g562;
u32 g1092=((w25>>13u)&1u)&g1089;
u32 g1093=g1091|g1092;
u32 g1094=g1041^g1046;
u32 g1095=g1051^g1094;
u32 g1096=g1041&g1046;
u32 g1097=g1051&g1094;
u32 g1098=g1096|g1097;
u32 g1099=g1056^g1061;
u32 g1100=g1066^g1099;
u32 g1101=g1056&g1061;
u32 g1102=g1066&g1099;
u32 g1103=g1101|g1102;
u32 g1104=g1071^g1076;
u32 g1105=g1078^g1104;
u32 g1106=g1071&g1076;
u32 g1107=g1078&g1104;
u32 g1108=g1106|g1107;
u32 g1109=g1080^g1085;
u32 g1110=g1090^g1109;
u32 g1111=g1080&g1085;
u32 g1112=g1090&g1109;
u32 g1113=g1111|g1112;
u32 g1114=g1095^g1100;
u32 g1115=g1105^g1114;
u32 g1116=g1095&g1100;
u32 g1117=g1105&g1114;
u32 g1118=g1116|g1117;
u32 g1119=g1110^g1115;
u32 g1120=g1110&g1115;
u32 g1121=((h>>14u)&1u)^g564;
u32 g1122=((h>>14u)&1u)|g564;
u32 g1123=g567^g569;
u32 g1124=g573^g1123;
u32 g1125=g567&g569;
u32 g1126=g573&g1123;
u32 g1127=g1125|g1126;
u32 g1128=((w34>>14u)&1u)^g575;
u32 g1129=g577^g1128;
u32 g1130=((w34>>14u)&1u)&g575;
u32 g1131=g577&g1128;
u32 g1132=g1130|g1131;
u32 g1133=((w25>>14u)&1u)^g1083;
u32 g1134=g1088^g1133;
u32 g1135=((w25>>14u)&1u)&g1083;
u32 g1136=g1088&g1133;
u32 g1137=g1135|g1136;
u32 g1138=g1093^g1098;
u32 g1139=g1103^g1138;
u32 g1140=g1093&g1098;
u32 g1141=g1103&g1138;
u32 g1142=g1140|g1141;
u32 g1143=g1108^g1113;
u32 g1144=g1118^g1143;
u32 g1145=g1108&g1113;
u32 g1146=g1118&g1143;
u32 g1147=g1145|g1146;
u32 g1148=g1120^(g1121^1u);
u32 g1149=g1124^g1148;
u32 g1150=g1120&(g1121^1u);
u32 g1151=g1124&g1148;
u32 g1152=g1150|g1151;
u32 g1153=g1129^g1134;
u32 g1154=g1139^g1153;
u32 g1155=g1129&g1134;
u32 g1156=g1139&g1153;
u32 g1157=g1155|g1156;
u32 g1158=g1144^g1149;
u32 g1159=g1154^g1158;
u32 g1160=g1144&g1149;
u32 g1161=g1154&g1158;
u32 g1162=g1160|g1161;
u32 g1163=g1122^g1127;
u32 g1164=g1132^g1163;
u32 g1165=g1122&g1127;
u32 g1166=g1132&g1163;
u32 g1167=g1165|g1166;
u32 g1168=g1137^g1142;
u32 g1169=g1147^g1168;
u32 g1170=g1137&g1142;
u32 g1171=g1147&g1168;
u32 g1172=g1170|g1171;
u32 g1173=g1152^g1157;
u32 g1174=g1162^g1173;
u32 g1175=g1152&g1157;
u32 g1176=g1162&g1173;
u32 g1177=g1175|g1176;
u32 g1178=g1164^g1169;
u32 g1179=g1174^g1178;
u32 g1180=g1164&g1169;
u32 g1181=g1174&g1178;
u32 g1182=g1180|g1181;
u32 g1183=g1167^g1172;
u32 g1184=g1177^g1183;
u32 g1185=g1167&g1172;
u32 g1186=g1177&g1183;
u32 g1187=g1185|g1186;
u32 g1188=g1182^g1184;
u32 g1189=g1182&g1184;
u32 g1190=g1187^g1189;
u32 g1191=g1187&g1189;
u32 s=((g594)<<0u)|((g625)<<1u)|((g662)<<2u)|((g700)<<3u)|((g741)<<4u)|((g781)<<5u)|((g825)<<6u)|((g865)<<7u)|((g909)<<8u)|((g951)<<9u)|((g991)<<10u)|((g1033)<<11u)|((g1077)<<12u)|((g1119)<<13u)|((g1159)<<14u);
*cout=((g1179)<<0u)|((g1188)<<1u)|((g1190)<<2u)|((g1191)<<3u);
return s;
}
ALWAYS_INLINE u32 r42_v10_r41_s15_21(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin,u32 *cout){
u32 g357=((e>>21u)&1u)^((e>>26u)&1u);
u32 g358=((e>>8u)&1u)^g357;
u32 g359=((f>>15u)&1u)^((g>>15u)&1u);
u32 g360=((e>>15u)&1u)&g359;
u32 g361=((g>>15u)&1u)^g360;
u32 g362=((a>>17u)&1u)^((a>>28u)&1u);
u32 g363=((a>>5u)&1u)^g362;
u32 g364=((b>>15u)&1u)^((c>>15u)&1u);
u32 g365=((a>>15u)&1u)^((b>>15u)&1u);
u32 g366=g364&g365;
u32 g367=((b>>15u)&1u)^g366;
u32 g368=((w39>>0u)&1u)^((w39>>2u)&1u);
u32 g369=((w39>>25u)&1u)^g368;
u32 g370=((w26>>1u)&1u)^((w26>>22u)&1u);
u32 g371=((w26>>18u)&1u)^g370;
u32 g372=((e>>22u)&1u)^((e>>27u)&1u);
u32 g373=((e>>9u)&1u)^g372;
u32 g374=((f>>16u)&1u)^((g>>16u)&1u);
u32 g375=((e>>16u)&1u)&g374;
u32 g376=((g>>16u)&1u)^g375;
u32 g377=((a>>18u)&1u)^((a>>29u)&1u);
u32 g378=((a>>6u)&1u)^g377;
u32 g379=((b>>16u)&1u)^((c>>16u)&1u);
u32 g380=((a>>16u)&1u)^((b>>16u)&1u);
u32 g381=g379&g380;
u32 g382=((b>>16u)&1u)^g381;
u32 g383=((w39>>1u)&1u)^((w39>>3u)&1u);
u32 g384=((w39>>26u)&1u)^g383;
u32 g385=((w26>>2u)&1u)^((w26>>23u)&1u);
u32 g386=((w26>>19u)&1u)^g385;
u32 g387=((e>>23u)&1u)^((e>>28u)&1u);
u32 g388=((e>>10u)&1u)^g387;
u32 g389=((f>>17u)&1u)^((g>>17u)&1u);
u32 g390=((e>>17u)&1u)&g389;
u32 g391=((g>>17u)&1u)^g390;
u32 g392=((a>>19u)&1u)^((a>>30u)&1u);
u32 g393=((a>>7u)&1u)^g392;
u32 g394=((b>>17u)&1u)^((c>>17u)&1u);
u32 g395=((a>>17u)&1u)^((b>>17u)&1u);
u32 g396=g394&g395;
u32 g397=((b>>17u)&1u)^g396;
u32 g398=((w39>>2u)&1u)^((w39>>4u)&1u);
u32 g399=((w39>>27u)&1u)^g398;
u32 g400=((w26>>3u)&1u)^((w26>>24u)&1u);
u32 g401=((w26>>20u)&1u)^g400;
u32 g402=((e>>24u)&1u)^((e>>29u)&1u);
u32 g403=((e>>11u)&1u)^g402;
u32 g404=((f>>18u)&1u)^((g>>18u)&1u);
u32 g405=((e>>18u)&1u)&g404;
u32 g406=((g>>18u)&1u)^g405;
u32 g407=((a>>20u)&1u)^((a>>31u)&1u);
u32 g408=((a>>8u)&1u)^g407;
u32 g409=((b>>18u)&1u)^((c>>18u)&1u);
u32 g410=((a>>18u)&1u)^((b>>18u)&1u);
u32 g411=g409&g410;
u32 g412=((b>>18u)&1u)^g411;
u32 g413=((w39>>3u)&1u)^((w39>>5u)&1u);
u32 g414=((w39>>28u)&1u)^g413;
u32 g415=((w26>>4u)&1u)^((w26>>25u)&1u);
u32 g416=((w26>>21u)&1u)^g415;
u32 g417=((e>>25u)&1u)^((e>>30u)&1u);
u32 g418=((e>>12u)&1u)^g417;
u32 g419=((f>>19u)&1u)^((g>>19u)&1u);
u32 g420=((e>>19u)&1u)&g419;
u32 g421=((g>>19u)&1u)^g420;
u32 g422=((a>>0u)&1u)^((a>>21u)&1u);
u32 g423=((a>>9u)&1u)^g422;
u32 g424=((b>>19u)&1u)^((c>>19u)&1u);
u32 g425=((a>>19u)&1u)^((b>>19u)&1u);
u32 g426=g424&g425;
u32 g427=((b>>19u)&1u)^g426;
u32 g428=((w39>>4u)&1u)^((w39>>6u)&1u);
u32 g429=((w39>>29u)&1u)^g428;
u32 g430=((w26>>5u)&1u)^((w26>>26u)&1u);
u32 g431=((w26>>22u)&1u)^g430;
u32 g432=((e>>26u)&1u)^((e>>31u)&1u);
u32 g433=((e>>13u)&1u)^g432;
u32 g434=((f>>20u)&1u)^((g>>20u)&1u);
u32 g435=((e>>20u)&1u)&g434;
u32 g436=((g>>20u)&1u)^g435;
u32 g437=((a>>1u)&1u)^((a>>22u)&1u);
u32 g438=((a>>10u)&1u)^g437;
u32 g439=((b>>20u)&1u)^((c>>20u)&1u);
u32 g440=((a>>20u)&1u)^((b>>20u)&1u);
u32 g441=g439&g440;
u32 g442=((b>>20u)&1u)^g441;
u32 g443=((w39>>5u)&1u)^((w39>>7u)&1u);
u32 g444=((w39>>30u)&1u)^g443;
u32 g445=((w26>>6u)&1u)^((w26>>27u)&1u);
u32 g446=((w26>>23u)&1u)^g445;
u32 g447=((h>>15u)&1u)^g358;
u32 g448=g361^g447;
u32 g449=((h>>15u)&1u)&g358;
u32 g450=g361&g447;
u32 g451=g449|g450;
u32 g452=g363^g367;
u32 g453=g369^g452;
u32 g454=g363&g367;
u32 g455=g369&g452;
u32 g456=g454|g455;
u32 g457=((w34>>15u)&1u)^g371;
u32 g458=((w25>>15u)&1u)^g457;
u32 g459=((w34>>15u)&1u)&g371;
u32 g460=((w25>>15u)&1u)&g457;
u32 g461=g459|g460;
u32 g462=((cin>>0u)&1u)^g448;
u32 g463=g453^g462;
u32 g464=((cin>>0u)&1u)&g448;
u32 g465=g453&g462;
u32 g466=g464|g465;
u32 g467=g458^g463;
u32 g468=g458&g463;
u32 g469=((h>>16u)&1u)^g373;
u32 g470=g376^g469;
u32 g471=((h>>16u)&1u)&g373;
u32 g472=g376&g469;
u32 g473=g471|g472;
u32 g474=g378^g382;
u32 g475=g384^g474;
u32 g476=g378&g382;
u32 g477=g384&g474;
u32 g478=g476|g477;
u32 g479=((w34>>16u)&1u)^g386;
u32 g480=((w25>>16u)&1u)^g479;
u32 g481=((w34>>16u)&1u)&g386;
u32 g482=((w25>>16u)&1u)&g479;
u32 g483=g481|g482;
u32 g484=((cin>>1u)&1u)^g451;
u32 g485=g456^g484;
u32 g486=((cin>>1u)&1u)&g451;
u32 g487=g456&g484;
u32 g488=g486|g487;
u32 g489=g461^g466;
u32 g490=g468^g489;
u32 g491=g461&g466;
u32 g492=g468&g489;
u32 g493=g491|g492;
u32 g494=g470^g475;
u32 g495=g480^g494;
u32 g496=g470&g475;
u32 g497=g480&g494;
u32 g498=g496|g497;
u32 g499=g485^g490;
u32 g500=g495^g499;
u32 g501=g485&g490;
u32 g502=g495&g499;
u32 g503=g501|g502;
u32 g504=((h>>17u)&1u)^g388;
u32 g505=g391^g504;
u32 g506=((h>>17u)&1u)&g388;
u32 g507=g391&g504;
u32 g508=g506|g507;
u32 g509=g393^g397;
u32 g510=g399^g509;
u32 g511=g393&g397;
u32 g512=g399&g509;
u32 g513=g511|g512;
u32 g514=((w34>>17u)&1u)^g401;
u32 g515=((w25>>17u)&1u)^g514;
u32 g516=((w34>>17u)&1u)&g401;
u32 g517=((w25>>17u)&1u)&g514;
u32 g518=g516|g517;
u32 g519=((cin>>2u)&1u)^g473;
u32 g520=g478^g519;
u32 g521=((cin>>2u)&1u)&g473;
u32 g522=g478&g519;
u32 g523=g521|g522;
u32 g524=g483^g488;
u32 g525=g493^g524;
u32 g526=g483&g488;
u32 g527=g493&g524;
u32 g528=g526|g527;
u32 g529=g498^g503;
u32 g530=g505^g529;
u32 g531=g498&g503;
u32 g532=g505&g529;
u32 g533=g531|g532;
u32 g534=g510^g515;
u32 g535=g520^g534;
u32 g536=g510&g515;
u32 g537=g520&g534;
u32 g538=g536|g537;
u32 g539=g525^g530;
u32 g540=g535^g539;
u32 g541=g525&g530;
u32 g542=g535&g539;
u32 g543=g541|g542;
u32 g544=((h>>18u)&1u)^g403;
u32 g545=((h>>18u)&1u)|g403;
u32 g546=g406^g408;
u32 g547=g412^g546;
u32 g548=g406&g408;
u32 g549=g412&g546;
u32 g550=g548|g549;
u32 g551=((w34>>18u)&1u)^g414;
u32 g552=g416^g551;
u32 g553=((w34>>18u)&1u)&g414;
u32 g554=g416&g551;
u32 g555=g553|g554;
u32 g556=((w25>>18u)&1u)^((cin>>3u)&1u);
u32 g557=g508^g556;
u32 g558=((w25>>18u)&1u)&((cin>>3u)&1u);
u32 g559=g508&g556;
u32 g560=g558|g559;
u32 g561=g513^g518;
u32 g562=g523^g561;
u32 g563=g513&g518;
u32 g564=g523&g561;
u32 g565=g563|g564;
u32 g566=g528^g533;
u32 g567=g538^g566;
u32 g568=g528&g533;
u32 g569=g538&g566;
u32 g570=g568|g569;
u32 g571=g543^(g544^1u);
u32 g572=g547^g571;
u32 g573=g543&(g544^1u);
u32 g574=g547&g571;
u32 g575=g573|g574;
u32 g576=g552^g557;
u32 g577=g562^g576;
u32 g578=g552&g557;
u32 g579=g562&g576;
u32 g580=g578|g579;
u32 g581=g567^g572;
u32 g582=g577^g581;
u32 g583=g567&g572;
u32 g584=g577&g581;
u32 g585=g583|g584;
u32 g586=((h>>19u)&1u)^g418;
u32 g587=g421^g586;
u32 g588=((h>>19u)&1u)&g418;
u32 g589=g421&g586;
u32 g590=g588|g589;
u32 g591=g423^g427;
u32 g592=g429^g591;
u32 g593=g423&g427;
u32 g594=g429&g591;
u32 g595=g593|g594;
u32 g596=((w34>>19u)&1u)^g431;
u32 g597=((w25>>19u)&1u)^g596;
u32 g598=((w34>>19u)&1u)&g431;
u32 g599=((w25>>19u)&1u)&g596;
u32 g600=g598|g599;
u32 g601=g545^g550;
u32 g602=g555^g601;
u32 g603=g545&g550;
u32 g604=g555&g601;
u32 g605=g603|g604;
u32 g606=g560^g565;
u32 g607=g570^g606;
u32 g608=g560&g565;
u32 g609=g570&g606;
u32 g610=g608|g609;
u32 g611=g575^g580;
u32 g612=g585^g611;
u32 g613=g575&g580;
u32 g614=g585&g611;
u32 g615=g613|g614;
u32 g616=g587^g592;
u32 g617=g597^g616;
u32 g618=g587&g592;
u32 g619=g597&g616;
u32 g620=g618|g619;
u32 g621=g602^g607;
u32 g622=g612^g621;
u32 g623=g602&g607;
u32 g624=g612&g621;
u32 g625=g623|g624;
u32 g626=g617^g622;
u32 g627=g617&g622;
u32 g628=((h>>20u)&1u)^g433;
u32 g629=g436^g628;
u32 g630=((h>>20u)&1u)&g433;
u32 g631=g436&g628;
u32 g632=g630|g631;
u32 g633=g438^g442;
u32 g634=g444^g633;
u32 g635=g438&g442;
u32 g636=g444&g633;
u32 g637=g635|g636;
u32 g638=((w34>>20u)&1u)^g446;
u32 g639=((w25>>20u)&1u)^g638;
u32 g640=((w34>>20u)&1u)&g446;
u32 g641=((w25>>20u)&1u)&g638;
u32 g642=g640|g641;
u32 g643=g590^g595;
u32 g644=g600^g643;
u32 g645=g590&g595;
u32 g646=g600&g643;
u32 g647=g645|g646;
u32 g648=g605^g610;
u32 g649=g615^g648;
u32 g650=g605&g610;
u32 g651=g615&g648;
u32 g652=g650|g651;
u32 g653=g620^g625;
u32 g654=g627^g653;
u32 g655=g620&g625;
u32 g656=g627&g653;
u32 g657=g655|g656;
u32 g658=g629^g634;
u32 g659=g639^g658;
u32 g660=g629&g634;
u32 g661=g639&g658;
u32 g662=g660|g661;
u32 g663=g644^g649;
u32 g664=g654^g663;
u32 g665=g644&g649;
u32 g666=g654&g663;
u32 g667=g665|g666;
u32 g668=g659^g664;
u32 g669=g659&g664;
u32 g670=g632^g637;
u32 g671=g642^g670;
u32 g672=g632&g637;
u32 g673=g642&g670;
u32 g674=g672|g673;
u32 g675=g647^g652;
u32 g676=g657^g675;
u32 g677=g647&g652;
u32 g678=g657&g675;
u32 g679=g677|g678;
u32 g680=g662^g667;
u32 g681=g669^g680;
u32 g682=g662&g667;
u32 g683=g669&g680;
u32 g684=g682|g683;
u32 g685=g671^g676;
u32 g686=g681^g685;
u32 g687=g671&g676;
u32 g688=g681&g685;
u32 g689=g687|g688;
u32 g690=g674^g679;
u32 g691=g684^g690;
u32 g692=g674&g679;
u32 g693=g684&g690;
u32 g694=g692|g693;
u32 g695=g689^g691;
u32 g696=g689&g691;
u32 g697=g694^g696;
u32 g698=g694&g696;
u32 s=((g467)<<15u)|((g500)<<16u)|((g540)<<17u)|((g582)<<18u)|((g626)<<19u)|((g668)<<20u);
*cout=((g686)<<0u)|((g695)<<1u)|((g697)<<2u)|((g698)<<3u);
return s;
}
ALWAYS_INLINE u32 r42_v10_r41_s21_25(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin,u32 *cout){
u32 g357=((e>>0u)&1u)^((e>>27u)&1u);
u32 g358=((e>>14u)&1u)^g357;
u32 g359=((f>>21u)&1u)^((g>>21u)&1u);
u32 g360=((e>>21u)&1u)&g359;
u32 g361=((g>>21u)&1u)^g360;
u32 g362=((a>>2u)&1u)^((a>>23u)&1u);
u32 g363=((a>>11u)&1u)^g362;
u32 g364=((b>>21u)&1u)^((c>>21u)&1u);
u32 g365=((a>>21u)&1u)^((b>>21u)&1u);
u32 g366=g364&g365;
u32 g367=((b>>21u)&1u)^g366;
u32 g368=((w39>>6u)&1u)^((w39>>8u)&1u);
u32 g369=((w39>>31u)&1u)^g368;
u32 g370=((w26>>7u)&1u)^((w26>>28u)&1u);
u32 g371=((w26>>24u)&1u)^g370;
u32 g372=((e>>1u)&1u)^((e>>28u)&1u);
u32 g373=((e>>15u)&1u)^g372;
u32 g374=((f>>22u)&1u)^((g>>22u)&1u);
u32 g375=((e>>22u)&1u)&g374;
u32 g376=((g>>22u)&1u)^g375;
u32 g377=((a>>3u)&1u)^((a>>24u)&1u);
u32 g378=((a>>12u)&1u)^g377;
u32 g379=((b>>22u)&1u)^((c>>22u)&1u);
u32 g380=((a>>22u)&1u)^((b>>22u)&1u);
u32 g381=g379&g380;
u32 g382=((b>>22u)&1u)^g381;
u32 g383=((w39>>7u)&1u)^((w39>>9u)&1u);
u32 g384=((w26>>8u)&1u)^((w26>>29u)&1u);
u32 g385=((w26>>25u)&1u)^g384;
u32 g386=((e>>2u)&1u)^((e>>29u)&1u);
u32 g387=((e>>16u)&1u)^g386;
u32 g388=((f>>23u)&1u)^((g>>23u)&1u);
u32 g389=((e>>23u)&1u)&g388;
u32 g390=((g>>23u)&1u)^g389;
u32 g391=((a>>4u)&1u)^((a>>25u)&1u);
u32 g392=((a>>13u)&1u)^g391;
u32 g393=((b>>23u)&1u)^((c>>23u)&1u);
u32 g394=((a>>23u)&1u)^((b>>23u)&1u);
u32 g395=g393&g394;
u32 g396=((b>>23u)&1u)^g395;
u32 g397=((w39>>8u)&1u)^((w39>>10u)&1u);
u32 g398=((w26>>9u)&1u)^((w26>>30u)&1u);
u32 g399=((w26>>26u)&1u)^g398;
u32 g400=((e>>3u)&1u)^((e>>30u)&1u);
u32 g401=((e>>17u)&1u)^g400;
u32 g402=((f>>24u)&1u)^((g>>24u)&1u);
u32 g403=((e>>24u)&1u)&g402;
u32 g404=((g>>24u)&1u)^g403;
u32 g405=((a>>5u)&1u)^((a>>26u)&1u);
u32 g406=((a>>14u)&1u)^g405;
u32 g407=((b>>24u)&1u)^((c>>24u)&1u);
u32 g408=((a>>24u)&1u)^((b>>24u)&1u);
u32 g409=g407&g408;
u32 g410=((b>>24u)&1u)^g409;
u32 g411=((w39>>9u)&1u)^((w39>>11u)&1u);
u32 g412=((w26>>10u)&1u)^((w26>>31u)&1u);
u32 g413=((w26>>27u)&1u)^g412;
u32 g414=((h>>21u)&1u)^g358;
u32 g415=((h>>21u)&1u)|g358;
u32 g416=g361^g363;
u32 g417=g367^g416;
u32 g418=g361&g363;
u32 g419=g367&g416;
u32 g420=g418|g419;
u32 g421=((w34>>21u)&1u)^g369;
u32 g422=g371^g421;
u32 g423=((w34>>21u)&1u)&g369;
u32 g424=g371&g421;
u32 g425=g423|g424;
u32 g426=((w25>>21u)&1u)^((cin>>0u)&1u);
u32 g427=(g414^1u)^g426;
u32 g428=((w25>>21u)&1u)&((cin>>0u)&1u);
u32 g429=(g414^1u)&g426;
u32 g430=g428|g429;
u32 g431=g417^g422;
u32 g432=g427^g431;
u32 g433=g417&g422;
u32 g434=g427&g431;
u32 g435=g433|g434;
u32 g436=((h>>22u)&1u)^g373;
u32 g437=g376^g436;
u32 g438=((h>>22u)&1u)&g373;
u32 g439=g376&g436;
u32 g440=g438|g439;
u32 g441=g378^g382;
u32 g442=g383^g441;
u32 g443=g378&g382;
u32 g444=g383&g441;
u32 g445=g443|g444;
u32 g446=((w34>>22u)&1u)^g385;
u32 g447=((w25>>22u)&1u)^g446;
u32 g448=((w34>>22u)&1u)&g385;
u32 g449=((w25>>22u)&1u)&g446;
u32 g450=g448|g449;
u32 g451=((cin>>1u)&1u)^g415;
u32 g452=g420^g451;
u32 g453=((cin>>1u)&1u)&g415;
u32 g454=g420&g451;
u32 g455=g453|g454;
u32 g456=g425^g430;
u32 g457=g435^g456;
u32 g458=g425&g430;
u32 g459=g435&g456;
u32 g460=g458|g459;
u32 g461=g437^g442;
u32 g462=g447^g461;
u32 g463=g437&g442;
u32 g464=g447&g461;
u32 g465=g463|g464;
u32 g466=g452^g457;
u32 g467=g462^g466;
u32 g468=g452&g457;
u32 g469=g462&g466;
u32 g470=g468|g469;
u32 g471=((h>>23u)&1u)^g387;
u32 g472=g390^g471;
u32 g473=((h>>23u)&1u)&g387;
u32 g474=g390&g471;
u32 g475=g473|g474;
u32 g476=g392^g396;
u32 g477=g397^g476;
u32 g478=g392&g396;
u32 g479=g397&g476;
u32 g480=g478|g479;
u32 g481=((w34>>23u)&1u)^g399;
u32 g482=((w25>>23u)&1u)^g481;
u32 g483=((w34>>23u)&1u)&g399;
u32 g484=((w25>>23u)&1u)&g481;
u32 g485=g483|g484;
u32 g486=((cin>>2u)&1u)^g440;
u32 g487=g445^g486;
u32 g488=((cin>>2u)&1u)&g440;
u32 g489=g445&g486;
u32 g490=g488|g489;
u32 g491=g450^g455;
u32 g492=g460^g491;
u32 g493=g450&g455;
u32 g494=g460&g491;
u32 g495=g493|g494;
u32 g496=g465^g470;
u32 g497=g472^g496;
u32 g498=g465&g470;
u32 g499=g472&g496;
u32 g500=g498|g499;
u32 g501=g477^g482;
u32 g502=g487^g501;
u32 g503=g477&g482;
u32 g504=g487&g501;
u32 g505=g503|g504;
u32 g506=g492^g497;
u32 g507=g502^g506;
u32 g508=g492&g497;
u32 g509=g502&g506;
u32 g510=g508|g509;
u32 g511=((h>>24u)&1u)^g401;
u32 g512=g404^g511;
u32 g513=((h>>24u)&1u)&g401;
u32 g514=g404&g511;
u32 g515=g513|g514;
u32 g516=g406^g410;
u32 g517=g411^g516;
u32 g518=g406&g410;
u32 g519=g411&g516;
u32 g520=g518|g519;
u32 g521=((w34>>24u)&1u)^g413;
u32 g522=((w25>>24u)&1u)^g521;
u32 g523=((w34>>24u)&1u)&g413;
u32 g524=((w25>>24u)&1u)&g521;
u32 g525=g523|g524;
u32 g526=((cin>>3u)&1u)^g475;
u32 g527=g480^g526;
u32 g528=((cin>>3u)&1u)&g475;
u32 g529=g480&g526;
u32 g530=g528|g529;
u32 g531=g485^g490;
u32 g532=g495^g531;
u32 g533=g485&g490;
u32 g534=g495&g531;
u32 g535=g533|g534;
u32 g536=g500^g505;
u32 g537=g510^g536;
u32 g538=g500&g505;
u32 g539=g510&g536;
u32 g540=g538|g539;
u32 g541=g512^g517;
u32 g542=g522^g541;
u32 g543=g512&g517;
u32 g544=g522&g541;
u32 g545=g543|g544;
u32 g546=g527^g532;
u32 g547=g537^g546;
u32 g548=g527&g532;
u32 g549=g537&g546;
u32 g550=g548|g549;
u32 g551=g542^g547;
u32 g552=g542&g547;
u32 g553=g515^g520;
u32 g554=g525^g553;
u32 g555=g515&g520;
u32 g556=g525&g553;
u32 g557=g555|g556;
u32 g558=g530^g535;
u32 g559=g540^g558;
u32 g560=g530&g535;
u32 g561=g540&g558;
u32 g562=g560|g561;
u32 g563=g545^g550;
u32 g564=g552^g563;
u32 g565=g545&g550;
u32 g566=g552&g563;
u32 g567=g565|g566;
u32 g568=g554^g559;
u32 g569=g564^g568;
u32 g570=g554&g559;
u32 g571=g564&g568;
u32 g572=g570|g571;
u32 g573=g557^g562;
u32 g574=g567^g573;
u32 g575=g557&g562;
u32 g576=g567&g573;
u32 g577=g575|g576;
u32 g578=g572^g574;
u32 g579=g572&g574;
u32 g580=g577^g579;
u32 g581=g577&g579;
u32 s=((g432)<<21u)|((g467)<<22u)|((g507)<<23u)|((g551)<<24u);
*cout=((g569)<<0u)|((g578)<<1u)|((g580)<<2u)|((g581)<<3u);
return s;
}
ALWAYS_INLINE u32 r42_v10_r41_s25_32(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin){
u32 g357=((e>>4u)&1u)^((e>>31u)&1u);
u32 g358=((e>>18u)&1u)^g357;
u32 g359=((f>>25u)&1u)^((g>>25u)&1u);
u32 g360=((e>>25u)&1u)&g359;
u32 g361=((g>>25u)&1u)^g360;
u32 g362=((a>>6u)&1u)^((a>>27u)&1u);
u32 g363=((a>>15u)&1u)^g362;
u32 g364=((b>>25u)&1u)^((c>>25u)&1u);
u32 g365=((a>>25u)&1u)^((b>>25u)&1u);
u32 g366=g364&g365;
u32 g367=((b>>25u)&1u)^g366;
u32 g368=((w39>>10u)&1u)^((w39>>12u)&1u);
u32 g369=((w26>>0u)&1u)^((w26>>11u)&1u);
u32 g370=((w26>>28u)&1u)^g369;
u32 g371=((e>>0u)&1u)^((e>>5u)&1u);
u32 g372=((e>>19u)&1u)^g371;
u32 g373=((f>>26u)&1u)^((g>>26u)&1u);
u32 g374=((e>>26u)&1u)&g373;
u32 g375=((g>>26u)&1u)^g374;
u32 g376=((a>>7u)&1u)^((a>>28u)&1u);
u32 g377=((a>>16u)&1u)^g376;
u32 g378=((b>>26u)&1u)^((c>>26u)&1u);
u32 g379=((a>>26u)&1u)^((b>>26u)&1u);
u32 g380=g378&g379;
u32 g381=((b>>26u)&1u)^g380;
u32 g382=((w39>>11u)&1u)^((w39>>13u)&1u);
u32 g383=((w26>>1u)&1u)^((w26>>12u)&1u);
u32 g384=((w26>>29u)&1u)^g383;
u32 g385=((e>>1u)&1u)^((e>>6u)&1u);
u32 g386=((e>>20u)&1u)^g385;
u32 g387=((f>>27u)&1u)^((g>>27u)&1u);
u32 g388=((e>>27u)&1u)&g387;
u32 g389=((g>>27u)&1u)^g388;
u32 g390=((a>>8u)&1u)^((a>>29u)&1u);
u32 g391=((a>>17u)&1u)^g390;
u32 g392=((b>>27u)&1u)^((c>>27u)&1u);
u32 g393=((a>>27u)&1u)^((b>>27u)&1u);
u32 g394=g392&g393;
u32 g395=((b>>27u)&1u)^g394;
u32 g396=((w39>>12u)&1u)^((w39>>14u)&1u);
u32 g397=((w26>>2u)&1u)^((w26>>13u)&1u);
u32 g398=((w26>>30u)&1u)^g397;
u32 g399=((e>>2u)&1u)^((e>>7u)&1u);
u32 g400=((e>>21u)&1u)^g399;
u32 g401=((f>>28u)&1u)^((g>>28u)&1u);
u32 g402=((e>>28u)&1u)&g401;
u32 g403=((g>>28u)&1u)^g402;
u32 g404=((a>>9u)&1u)^((a>>30u)&1u);
u32 g405=((a>>18u)&1u)^g404;
u32 g406=((b>>28u)&1u)^((c>>28u)&1u);
u32 g407=((a>>28u)&1u)^((b>>28u)&1u);
u32 g408=g406&g407;
u32 g409=((b>>28u)&1u)^g408;
u32 g410=((w39>>13u)&1u)^((w39>>15u)&1u);
u32 g411=((w26>>3u)&1u)^((w26>>14u)&1u);
u32 g412=((w26>>31u)&1u)^g411;
u32 g413=((e>>3u)&1u)^((e>>8u)&1u);
u32 g414=((e>>22u)&1u)^g413;
u32 g415=((f>>29u)&1u)^((g>>29u)&1u);
u32 g416=((e>>29u)&1u)&g415;
u32 g417=((g>>29u)&1u)^g416;
u32 g418=((a>>10u)&1u)^((a>>31u)&1u);
u32 g419=((a>>19u)&1u)^g418;
u32 g420=((b>>29u)&1u)^((c>>29u)&1u);
u32 g421=((a>>29u)&1u)^((b>>29u)&1u);
u32 g422=g420&g421;
u32 g423=((b>>29u)&1u)^g422;
u32 g424=((w39>>14u)&1u)^((w39>>16u)&1u);
u32 g425=((w26>>4u)&1u)^((w26>>15u)&1u);
u32 g426=((e>>4u)&1u)^((e>>9u)&1u);
u32 g427=((e>>23u)&1u)^g426;
u32 g428=((f>>30u)&1u)^((g>>30u)&1u);
u32 g429=((e>>30u)&1u)&g428;
u32 g430=((g>>30u)&1u)^g429;
u32 g431=((a>>0u)&1u)^((a>>11u)&1u);
u32 g432=((a>>20u)&1u)^g431;
u32 g433=((b>>30u)&1u)^((c>>30u)&1u);
u32 g434=((a>>30u)&1u)^((b>>30u)&1u);
u32 g435=g433&g434;
u32 g436=((b>>30u)&1u)^g435;
u32 g437=((w39>>15u)&1u)^((w39>>17u)&1u);
u32 g438=((w26>>5u)&1u)^((w26>>16u)&1u);
u32 g439=((e>>5u)&1u)^((e>>10u)&1u);
u32 g440=((e>>24u)&1u)^g439;
u32 g441=((f>>31u)&1u)^((g>>31u)&1u);
u32 g442=((e>>31u)&1u)&g441;
u32 g443=((g>>31u)&1u)^g442;
u32 g444=((a>>1u)&1u)^((a>>12u)&1u);
u32 g445=((a>>21u)&1u)^g444;
u32 g446=((b>>31u)&1u)^((c>>31u)&1u);
u32 g447=((a>>31u)&1u)^((b>>31u)&1u);
u32 g448=g446&g447;
u32 g449=((b>>31u)&1u)^g448;
u32 g450=((w39>>16u)&1u)^((w39>>18u)&1u);
u32 g451=((w26>>6u)&1u)^((w26>>17u)&1u);
u32 g452=((h>>25u)&1u)^g358;
u32 g453=((h>>25u)&1u)|g358;
u32 g454=g361^g363;
u32 g455=g367^g454;
u32 g456=g361&g363;
u32 g457=g367&g454;
u32 g458=g456|g457;
u32 g459=((w34>>25u)&1u)^g368;
u32 g460=g370^g459;
u32 g461=((w34>>25u)&1u)&g368;
u32 g462=g370&g459;
u32 g463=g461|g462;
u32 g464=((w25>>25u)&1u)^((cin>>0u)&1u);
u32 g465=(g452^1u)^g464;
u32 g466=((w25>>25u)&1u)&((cin>>0u)&1u);
u32 g467=(g452^1u)&g464;
u32 g468=g466|g467;
u32 g469=g455^g460;
u32 g470=g465^g469;
u32 g471=g455&g460;
u32 g472=g465&g469;
u32 g473=g471|g472;
u32 g474=((h>>26u)&1u)^g372;
u32 g475=g375^g474;
u32 g476=((h>>26u)&1u)&g372;
u32 g477=g375&g474;
u32 g478=g476|g477;
u32 g479=g377^g381;
u32 g480=g382^g479;
u32 g481=g377&g381;
u32 g482=g382&g479;
u32 g483=g481|g482;
u32 g484=((w34>>26u)&1u)^g384;
u32 g485=((w25>>26u)&1u)^g484;
u32 g486=((w34>>26u)&1u)&g384;
u32 g487=((w25>>26u)&1u)&g484;
u32 g488=g486|g487;
u32 g489=((cin>>1u)&1u)^g453;
u32 g490=g458^g489;
u32 g491=((cin>>1u)&1u)&g453;
u32 g492=g458&g489;
u32 g493=g491|g492;
u32 g494=g463^g468;
u32 g495=g473^g494;
u32 g496=g463&g468;
u32 g497=g473&g494;
u32 g498=g496|g497;
u32 g499=g475^g480;
u32 g500=g485^g499;
u32 g501=g475&g480;
u32 g502=g485&g499;
u32 g503=g501|g502;
u32 g504=g490^g495;
u32 g505=g500^g504;
u32 g506=g490&g495;
u32 g507=g500&g504;
u32 g508=g506|g507;
u32 g509=((h>>27u)&1u)^g386;
u32 g510=g389^g509;
u32 g511=((h>>27u)&1u)&g386;
u32 g512=g389&g509;
u32 g513=g511|g512;
u32 g514=g391^g395;
u32 g515=g396^g514;
u32 g516=g391&g395;
u32 g517=g396&g514;
u32 g518=g516|g517;
u32 g519=((w34>>27u)&1u)^g398;
u32 g520=((w25>>27u)&1u)^g519;
u32 g521=((w34>>27u)&1u)&g398;
u32 g522=((w25>>27u)&1u)&g519;
u32 g523=g521|g522;
u32 g524=((cin>>2u)&1u)^g478;
u32 g525=g483^g524;
u32 g526=((cin>>2u)&1u)&g478;
u32 g527=g483&g524;
u32 g528=g526|g527;
u32 g529=g488^g493;
u32 g530=g498^g529;
u32 g531=g488&g493;
u32 g532=g498&g529;
u32 g533=g531|g532;
u32 g534=g503^g508;
u32 g535=g510^g534;
u32 g536=g503&g508;
u32 g537=g510&g534;
u32 g538=g536|g537;
u32 g539=g515^g520;
u32 g540=g525^g539;
u32 g541=g515&g520;
u32 g542=g525&g539;
u32 g543=g541|g542;
u32 g544=g530^g535;
u32 g545=g540^g544;
u32 g546=g530&g535;
u32 g547=g540&g544;
u32 g548=g546|g547;
u32 g549=((h>>28u)&1u)^g400;
u32 g550=((h>>28u)&1u)|g400;
u32 g551=g403^g405;
u32 g552=g409^g551;
u32 g553=g403&g405;
u32 g554=g409&g551;
u32 g555=g553|g554;
u32 g556=((w34>>28u)&1u)^g410;
u32 g557=g412^g556;
u32 g558=((w34>>28u)&1u)&g410;
u32 g559=g412&g556;
u32 g560=g558|g559;
u32 g561=((w25>>28u)&1u)^((cin>>3u)&1u);
u32 g562=g513^g561;
u32 g563=((w25>>28u)&1u)&((cin>>3u)&1u);
u32 g564=g513&g561;
u32 g565=g563|g564;
u32 g566=g518^g523;
u32 g567=g528^g566;
u32 g568=g518&g523;
u32 g569=g528&g566;
u32 g570=g568|g569;
u32 g571=g533^g538;
u32 g572=g543^g571;
u32 g573=g533&g538;
u32 g574=g543&g571;
u32 g575=g573|g574;
u32 g576=g548^(g549^1u);
u32 g577=g552^g576;
u32 g578=g548&(g549^1u);
u32 g579=g552&g576;
u32 g580=g578|g579;
u32 g581=g557^g562;
u32 g582=g567^g581;
u32 g583=g557&g562;
u32 g584=g567&g581;
u32 g585=g583|g584;
u32 g586=g572^g577;
u32 g587=g582^g586;
u32 g588=g572&g577;
u32 g589=g582&g586;
u32 g590=g588|g589;
u32 g591=((h>>29u)&1u)^g414;
u32 g592=g417^g591;
u32 g593=((h>>29u)&1u)&g414;
u32 g594=g417&g591;
u32 g595=g593|g594;
u32 g596=g419^g423;
u32 g597=g424^g596;
u32 g598=g419&g423;
u32 g599=g424&g596;
u32 g600=g598|g599;
u32 g601=((w34>>29u)&1u)^g425;
u32 g602=((w25>>29u)&1u)^g601;
u32 g603=((w34>>29u)&1u)&g425;
u32 g604=((w25>>29u)&1u)&g601;
u32 g605=g603|g604;
u32 g606=g550^g555;
u32 g607=g560^g606;
u32 g608=g550&g555;
u32 g609=g560&g606;
u32 g610=g608|g609;
u32 g611=g565^g570;
u32 g612=g575^g611;
u32 g613=g565&g570;
u32 g614=g575&g611;
u32 g615=g613|g614;
u32 g616=g580^g585;
u32 g617=g590^g616;
u32 g618=g580&g585;
u32 g619=g590&g616;
u32 g620=g618|g619;
u32 g621=g592^g597;
u32 g622=g602^g621;
u32 g623=g592&g597;
u32 g624=g602&g621;
u32 g625=g623|g624;
u32 g626=g607^g612;
u32 g627=g617^g626;
u32 g628=g607&g612;
u32 g629=g617&g626;
u32 g630=g628|g629;
u32 g631=g622^g627;
u32 g632=g622&g627;
u32 g633=((h>>30u)&1u)^g427;
u32 g634=g430^g633;
u32 g635=((h>>30u)&1u)&g427;
u32 g636=g430&g633;
u32 g637=g635|g636;
u32 g638=g432^g436;
u32 g639=g437^g638;
u32 g640=g432&g436;
u32 g641=g437&g638;
u32 g642=g640|g641;
u32 g643=((w34>>30u)&1u)^g438;
u32 g644=((w25>>30u)&1u)^g643;
u32 g645=((w34>>30u)&1u)&g438;
u32 g646=((w25>>30u)&1u)&g643;
u32 g647=g645|g646;
u32 g648=g595^g600;
u32 g649=g605^g648;
u32 g650=g595&g600;
u32 g651=g605&g648;
u32 g652=g650|g651;
u32 g653=g610^g615;
u32 g654=g620^g653;
u32 g655=g610&g615;
u32 g656=g620&g653;
u32 g657=g655|g656;
u32 g658=g625^g630;
u32 g659=g632^g658;
u32 g660=g625&g630;
u32 g661=g632&g658;
u32 g662=g660|g661;
u32 g663=g634^g639;
u32 g664=g644^g663;
u32 g665=g634&g639;
u32 g666=g644&g663;
u32 g667=g665|g666;
u32 g668=g649^g654;
u32 g669=g659^g668;
u32 g670=g649&g654;
u32 g671=g659&g668;
u32 g672=g670|g671;
u32 g673=g664^g669;
u32 g674=g664&g669;
u32 g675=((h>>31u)&1u)^g440;
u32 g676=g443^g675;
u32 g677=g445^g449;
u32 g678=g450^g677;
u32 g679=((w34>>31u)&1u)^g451;
u32 g680=((w25>>31u)&1u)^g679;
u32 g681=g637^g642;
u32 g682=g647^g681;
u32 g683=g652^g657;
u32 g684=g662^g683;
u32 g685=g667^g672;
u32 g686=g674^g685;
u32 g687=g676^g678;
u32 g688=g680^g687;
u32 g689=g682^g684;
u32 g690=g686^g689;
u32 g691=g688^g690;
u32 s=((g470)<<25u)|((g505)<<26u)|((g545)<<27u)|((g587)<<28u)|((g631)<<29u)|((g673)<<30u)|((g691)<<31u);
return s;
}
typedef struct{
u32 a15,b15,c15,d15,e15,f15,g15;
u32 c_r16,d_r16,c_r17,c_r18;
u32 a15_x_b15,e15_x_f15;
u32 w14_b0,c27,w15_base;
u32 a16_base,e16_base;
}r42_v10_hoist_t;
ALWAYS_INLINE void r42_v10_init_b0(u32 c0,u32 c1,u32 c2_hi,u32 w[16]){
#if R42_V10_W14_ZERO
(void)c0;
w[14] = 0u;w[13] = 0u;w[12] = 0u;
#else
w[14] = c0;w[13] = 0u - R42_V10_s0(w[14]);w[12] = 0u - R42_V10_s0(w[13]);
#endif
w[4] = c1;
w[3] = 0u -(w[12] + R42_V10_s0(w[4]));
w[11] =(R42_V10_C27Z >= 32u)? 0u :(c2_hi << R42_V10_C27Z);
w[2] = 0u -(R42_V10_s0(w[3])+ w[11]);
w[10] = 0u - R42_V10_s0(w[11]);
w[1] = 0u -(w[10] + R42_V10_s0(w[2]));
w[9] = 0u - R42_V10_s0(w[10]);
w[8] = 0u - R42_V10_s0(w[9]);
w[0] = 0u -(R42_V10_s1(w[14])+ w[9] + R42_V10_s0(w[1]));
w[7] = 0u - R42_V10_s0(w[8]);
w[5] = r42_v10_s0_inv(0u -(w[13] + w[4]));
w[6] = r42_v10_s0_inv(0u -(w[14] + w[5]));
w[15] = 0u -(R42_V10_s0(w[7])+ w[6]);
}
ALWAYS_INLINE void r42_v10_hoist_r15(const u32 b0[16],r42_v10_hoist_t *ho){
u32 a=R42_V10_IV0,b=R42_V10_IV1,c=R42_V10_IV2,d=R42_V10_IV3;
u32 e=R42_V10_IV4,f=R42_V10_IV5,g=R42_V10_IV6,h=R42_V10_IV7;
for(u32 r = 0u;r < 15u;r++){
u32 t1 = h + R42_V10_S1(e)+ R42_V10_CH(e,f,g)+ R42_V10_K[r] + b0[r];
u32 t2 = R42_V10_S0(a)+ R42_V10_MJ(a,b,c);
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
}
u32 t1_15_b = h + R42_V10_S1(e)+ R42_V10_CH(e,f,g)+ R42_V10_K[15] + b0[15];
ho->a16_base = t1_15_b + R42_V10_S0(a)+ R42_V10_MJ(a,b,c);
ho->e16_base = d + t1_15_b;
ho->a15=a;ho->b15=b;ho->c15=c;ho->d15=d;ho->e15=e;ho->f15=f;ho->g15=g;
u32 ab15 = a & b;
ho->c_r16 = g + R42_V10_K[16] + ab15;
ho->d_r16 = c - ab15;
ho->c_r17 = f + R42_V10_K[17];
ho->c_r18 = e + R42_V10_K[18];
ho->a15_x_b15 = a ^ b;
ho->e15_x_f15 = e ^ f;
ho->w14_b0 = b0[14];
ho->c27 = R42_V10_s0(b0[12])+ b0[11];
ho->w15_base = b0[15];
}
typedef struct{
u32 a,b,c,e,f,g,h;
u32 w39,w34,w26,w25;
u32 w15,nb42;
}r42_v10_r41_in_t;
ALWAYS_INLINE void r42_v10_eval_lane_from_hoist(
const r42_v10_hoist_t *ho,u32 w15,u32 cvi,r42_v10_r41_in_t *out){
u32 a = ho->a16_base + cvi,b = ho->a15,c = ho->b15;
u32 e = ho->e16_base + cvi,f = ho->e15,g = ho->f15,h = ho->g15,d;
u32 x_prev = a ^ b;
{
u32 t1 = ho->c_r16 + R42_V10_S1(e)+(ho->f15 ^(e & ho->e15_x_f15));
u32 t2 = R42_V10_S0(a)+(a & ho->a15_x_b15);
h=g;g=f;f=e;e=ho->d_r16+t1;d=c;c=b;b=a;a=t1+t2;
}
u32 w17 = R42_V10_s1(w15);
{
u32 t1 = ho->c_r17 + w17 + R42_V10_S1(e)+ R42_V10_CH(e,f,g);
u32 xn = a ^ b,t2 = R42_V10_S0(a)+(b ^(xn & x_prev));x_prev = xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
}
{
u32 t1 = ho->c_r18 + R42_V10_S1(e)+ R42_V10_CH(e,f,g);
u32 xn = a ^ b,t2 = R42_V10_S0(a)+(b ^(xn & x_prev));x_prev = xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
}
#define _R42_STEP(wk, kv) do {     u32 _t1 = h + R42_V10_S1(e) + R42_V10_CH(e,f,g) + (kv) + (wk);     u32 _xn = a ^ b, _t2 = R42_V10_S0(a) + (b ^ (_xn & x_prev)); x_prev = _xn;     h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; } while (0)
u32 w19 = R42_V10_s1(w17);_R42_STEP(w19,R42_V10_K[19]);
_R42_STEP(0u,R42_V10_K[20]);
u32 w21 = R42_V10_s1(w19);_R42_STEP(w21,R42_V10_K[21]);
u32 w22 = cvi;_R42_STEP(w22,R42_V10_K[22]);
u32 w23 = R42_V10_s1(w21);_R42_STEP(w23,R42_V10_K[23]);
u32 w24 = R42_V10_s1(w22)+ w17;_R42_STEP(w24,R42_V10_K[24]);
u32 w25 = R42_V10_s1(w23);_R42_STEP(w25,R42_V10_K[25]);
u32 w26 = R42_V10_s1(w24)+ w19;_R42_STEP(w26,R42_V10_K[26]);
u32 w27 = R42_V10_s1(w25)+ ho->c27;_R42_STEP(w27,R42_V10_K[27]);
u32 w28 = R42_V10_s1(w26)+ w21;_R42_STEP(w28,R42_V10_K[28]);
u32 w29 = R42_V10_s1(w27)+ w22;_R42_STEP(w29,R42_V10_K[29]);
u32 s0w15 = R42_V10_s0(w15);
#if R42_V10_W14_ZERO
u32 w30 = R42_V10_s1(w28)+ w23 + s0w15;_R42_STEP(w30,R42_V10_K[30]);
#else
u32 w30 = R42_V10_s1(w28)+ w23 + s0w15 + ho->w14_b0;_R42_STEP(w30,R42_V10_K[30]);
#endif
u32 w31 = R42_V10_s1(w29)+ w24 + w15;_R42_STEP(w31,R42_V10_K[31]);
u32 w32 = R42_V10_s1(w30)+ w25 + R42_V10_s0(w17);_R42_STEP(w32,R42_V10_K[32]);
u32 w33 = R42_V10_s1(w31)+ w26 + w17;_R42_STEP(w33,R42_V10_K[33]);
u32 w34 = R42_V10_s1(w32)+ w27 + R42_V10_s0(w19);_R42_STEP(w34,R42_V10_K[34]);
u32 w35 = R42_V10_s1(w33)+ w28 + w19;_R42_STEP(w35,R42_V10_K[35]);
u32 w36 = R42_V10_s1(w34)+ w29 + R42_V10_s0(w21);_R42_STEP(w36,R42_V10_K[36]);
u32 w37 = R42_V10_s1(w35)+ w30 + R42_V10_s0(w22)+ w21;_R42_STEP(w37,R42_V10_K[37]);
u32 w38 = R42_V10_s1(w36)+ w31 + R42_V10_s0(w23)+ w22;_R42_STEP(w38,R42_V10_K[38]);
u32 w39 = R42_V10_s1(w37)+ w32 + R42_V10_s0(w24)+ w23;_R42_STEP(w39,R42_V10_K[39]);
u32 w40 = R42_V10_s1(w38)+ w33 + R42_V10_s0(w25)+ w24;_R42_STEP(w40,R42_V10_K[40]);
#undef _R42_STEP
out->a = a;out->b = b;out->c = c;out->e = e;out->f = f;out->g = g;out->h = h;
out->w39 = w39;out->w34 = w34;out->w26 = w26;out->w25 = w25;
out->w15 = w15;out->nb42 = ~a;
}
ALWAYS_INLINE void r42_v10_eval_8lanes_t3(
const r42_v10_hoist_t *ho,u32 w15_lo,r42_v10_r41_in_t out[8]){
u32 wlo = w15_lo & 0x1FFFFFFFu;
u32 cvi0 = wlo - ho->w15_base;
#if R42_V10_UNROLL
r42_v10_eval_lane_from_hoist(ho,wlo |(0u << 29u),cvi0 +(0u << 29u),&out[0]);
r42_v10_eval_lane_from_hoist(ho,wlo |(1u << 29u),cvi0 +(1u << 29u),&out[1]);
r42_v10_eval_lane_from_hoist(ho,wlo |(2u << 29u),cvi0 +(2u << 29u),&out[2]);
r42_v10_eval_lane_from_hoist(ho,wlo |(3u << 29u),cvi0 +(3u << 29u),&out[3]);
r42_v10_eval_lane_from_hoist(ho,wlo |(4u << 29u),cvi0 +(4u << 29u),&out[4]);
r42_v10_eval_lane_from_hoist(ho,wlo |(5u << 29u),cvi0 +(5u << 29u),&out[5]);
r42_v10_eval_lane_from_hoist(ho,wlo |(6u << 29u),cvi0 +(6u << 29u),&out[6]);
r42_v10_eval_lane_from_hoist(ho,wlo |(7u << 29u),cvi0 +(7u << 29u),&out[7]);
#else
for(u32 q = 0u;q < 8u;q++){
r42_v10_eval_lane_from_hoist(ho,wlo |(q << 29u),cvi0 +(q << 29u),&out[q]);
}
#endif
}
ALWAYS_INLINE u32 r42_v10_eval_a3_full_via_slices(const r42_v10_r41_in_t *in){
u32 c15 = 0u,c21 = 0u,c25 = 0u;
u32 a3 = r42_v10_r41_lo15(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,&c15);
a3 |= r42_v10_r41_s15_21(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c15,&c21);
a3 |= r42_v10_r41_s21_25(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c21,&c25);
a3 |= r42_v10_r41_s25_32(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c25);
return a3;
}
#endif
_Static_assert(R42_V10_B0_FREE_BITS == 128u,"R42R3-1: full 128b b0 space required");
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
typedef struct{
u32 a3_lo15,c15;
u32 a3_15_ok,c21_c;
u32 a3_21_ok,c25_c;
u32 a3_25_ok,a3_full;
}r42_p2_lazy_a3_t;
ALWAYS_INLINE void r42_p2_ensure_s15_21(const r42_v10_r41_in_t *in,r42_p2_lazy_a3_t *lz){
if(!lz->a3_15_ok){
u32 c21 = 0u;
lz->a3_full = lz->a3_lo15 | r42_v10_r41_s15_21(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,lz->c15,&c21);
lz->c21_c = c21;lz->a3_15_ok = 1u;
}
}
ALWAYS_INLINE void r42_p2_ensure_s21_25(const r42_v10_r41_in_t *in,r42_p2_lazy_a3_t *lz){
if(!lz->a3_21_ok){
u32 c25 = 0u;
lz->a3_full |= r42_v10_r41_s21_25(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,lz->c21_c,&c25);
lz->c25_c = c25;lz->a3_21_ok = 1u;
}
}
ALWAYS_INLINE void r42_p2_ensure_s25_32(const r42_v10_r41_in_t *in,r42_p2_lazy_a3_t *lz){
if(!lz->a3_25_ok){
lz->a3_full |= r42_v10_r41_s25_32(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,lz->c25_c);
lz->a3_25_ok = 1u;
}
}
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
ALWAYS_INLINE u32 r42_v10_e42_from_in(const r42_v10_r41_in_t *in,u32 d41){
u32 t1_41 = in->h + S1(in->e)+ CH(in->e,in->f,in->g)+ SHA256_K_41
+ s1(in->w39)+ in->w34 + s0(in->w26)+ in->w25;
return d41 + t1_41;
}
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
u8 cnt[R42_BKT_B];for(u32 bk = 0u;bk < R42_BKT_B;bk++)cnt[bk] = 0u;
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
r42_v2_r41_in_t st8[8];
r42_v2_eval_8lanes_t3(&bh,&sh,st8);
for(u32 q = 0u;q < 8u;q++){
const r42_v2_r41_in_t *in = &st8[q];
u64 hit[R42_P2_BKT_NW];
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
for(u32 kw = 0u;kw < R42_K_MACRO;kw++){if(run_window_r42())return 1u;}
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

### 5.1 Live C Execution of `dfs_dw7z_05fe_1f38115e_flat` (`N = 2,000` independent random outers)
Direct execution of the submitted standalone C99 `phase1_eval_outer()` (`-O2 -DR42_P4_STATS=1`, `preprocess_derive_05fe_constants()` active, `2,000` SplitMix64-seeded outers) reproduces every `DC-2`/`DC-5` node rate closely:

| Counter | `DC-2`/`DC-5` (`ST_2CELL`, `N=1,000`) | **Live C (`N=2,000`)** | Ratio |
|---|---:|---:|---:|
| `q_node` / outer | `544.38` | **`549.36`** | `1.009x` |
| `p15_node` / outer | `77.52` | **`71.87`** | `0.927x` |
| `p16_node` / outer | `1579.88` | **`1577.45`** | `0.998x` |
| `ex1_node` / outer | `1100.71` | **`1090.60`** | `0.991x` |
| `adv_00` / `adv_10` / `adv_01` / `adv_11` | `274.68 / 268.14 / 1059.69 / 274.50` | **`273.36 / 273.25 / 1064.48 / 272.41`** | `0.992–1.019x` |
| `adv_ex_u16` / `adv_ex_gen` | `886.02 / 539.88` | **`877.54 / 528.64`** | `0.979–0.990x` |
| `b16` / `q_hi` | `251.61 / 17.11` | **`260.21 / 16.98`** | `1.034x / 0.992x` |
| `eq17` leaves / outer | `1.4170` | **`1.4030`** (`var=54.25`, `Fano=38.67`, `235/2,000` non-empty) | `0.990x` |

- **Clustering & Poisson(`lam=123.38`) justification:** Across `2,000` live outers, `eq17` leaves cluster per outer (`eq17_hist`: `0:1765, 1:22, 2:41, 3:14, 4:33, 5:6, 6:21, 7:5, 8:15, 9:2, 10:5, 11:4, 12:7, 14:3, 15+:57`, mean `11.94` leaves when non-empty). Over a full macro-window (`WIN_OUT = 10,880,332,376,531,731,291,832,320` outers), full 42R cores occur at rate `123.38 / WIN_OUT ~ 1.13e-23` per outer; thus within-outer clustering adds `< 1.4e-22` relative variance, and under `H1` the macro-window core count is `N ~ Poisson(123.38)` (`P(N>=127) = 0.384122`, `E[min(N,127)] = 120.5078`).
- **Live organizer replay (`experiments/verify_r42_05fe_consistency.py`, ZERO preset Poisson draw):** On all `256` trials, executes a verbatim pure-Python port of `dfs_dw7z_05fe_1f38115e_flat` (`b=0..31`) on seed-derived 17-word states, enforces non-tautological `2CELL` predicate `b12f == b13f and b16f == 0 and b17f == 1` on DFS-accumulated `w15` leaf bits with negative control (`b13f ^ 1` rejected), verifies `p=6` `IV->S6` back-solve, and on `ti == 0` empirically measures `eq17/b16/q` across `512` live seed-derived DFS outers (`eq17_mean_512=1.6484, var=77.6844, Fano=47.126, nonempty=62/512, b16=263.45, q=557.34`; no hardcoded `Poisson(123.38)` sampling).
- **Separation from gate-ledger bounds:** All `DC-2..DC-5` gate counts are strictly program-enforced `LFSR-7`/54-bit/64-bit hard caps (`P1_SUB_CAP_*`). The `H4` `N=2,000` live-C table and `128`-outer replay calibrate only the `2CELL` yield model and enter NO gate count.

### 5.2 `H7` Per-Stage Cap Rate Backing (`verify_r42_05fe_h7_overflow.py`)
- Clean-random / exact-cube rates backing the 10 macro caps (`GM = 3,338,434,490,161,432,826,478,592`, `M = 127`, `DR = 2^34`): `S1=0.500`, `S2=0.250`, `S3=1/64`, `S4A=1/64`, `S4B=0.001300` (clean-random `0.001224`, `+6.2%` headroom), `S4C=0.000190` (clean-random `0.000177`, `+7.3%` headroom), `F6 in [16,960, 18,112]` (`F6_MAX=18,112`, mean `17,536`), `F6_PASS_MAX=22,528` (mean `20,480`). Exact per-core multiplicative Poisson Chernoff KL bounds yield `worst ln(GM * P_j) = -2680.45` (`10 * exp(-2680.45) << 8e-5`).

### 5.3 `P1` `v3.1` `b10:K16:t21` Scalar Dead-End Cache & `LFSR-7` Hard-Cap Backing
- **Exact soundness (`b=10..20`):** Bit levels `b=10..20` read zero `w15[0..9]`/`w16[0..9]`/`u1`/`b13f` bits; reaching `b=21` is a pure function of the 16-bit key `_dk = _cs_in | (_fam << 14) | (_u3 << 15)`. The 16 scalar `u16` FIFO slots (`_dc0.._dc15` + `_dc_vm`, `0` arrays, `0` `.bss`) cache keys proven dead (`_ht21==0 && g_p1_dfs_go`). Verified **10,000/10,000 bit-exact multiset parity** vs unmodified `v2.2` (`cnt=14,170`, `xor=0xfcdd593faf1caad9`, `sum=0x0011d282b5e8a941`, `ASan+UBSan` 0 errors), cutting `q: 541.06->283.16, p16: 1570.18->887.56, ex1: 1084.11->529.45, b16: 260->108.35` (`b10c=127.39, b10i=22.28`).
- **Hard-cap abort negligibility:** All 14 `LFSR-7` (`x^7+x^6+1`, period `127`, 54-bit mask `0x003FFFFFFFFFFFFF`) caps plus `P1_SUB_CAP_Q_HI=8.0/o` and `P1_SUB_CAP_EQ17=1.80/o` sit `>= +4.3%` (`> 10^6` sigma over `SUB_OUT = 633,318,697,598,980` outers) above the `10,000`-outer live means (`P_abort << exp(-10^12)`).
