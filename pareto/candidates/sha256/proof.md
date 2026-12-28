# SHA-256 R = 42 v19x (`R42-05FE-C0137-V19X-B21-T02088100` + Dynamic `dw11_k` in Phase 1 & Phase 2 + charged-spill `lo10/hi8/hi14` + `16x W7/F67` + compact `solve_rch_s0_exact` DP + `2^45` B21_16 BitSlice DFS + RFC 9861 `TurboSHAKE128` + `M_max = 24` Class-84) — `124.257866010980` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`, `target_config_sha256 = 4b23667e7a7a27c102fbc66e16e7ae806d13c69766389902198ae0bf09548f6f`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 1649206117852773320938676463038420388157700` gates, **`time_log2 = 124.257866010980`**, `preprocessing_log2 = 122.726086488737`, `online_log2 = 123.645558288383`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Self-Contained Architectural Summary (`robustness_log2 paid: +0.000000 b`):** Combines (a) dynamic per-candidate `dW11` consistency across BOTH Phase 1 (`g_p1_dw11 = B31_DK - ds1_add(sv.w16, R42_DW16)`, used inside `extract_lsbeq_fiber` `fmode==12u` and `phase1_close_f14_survivor`) and Phase 2 (`u32 dw11_k = B31_DK - ds1_add(w16_core, R42_DW16); mr.w[11] = ml.w[11] + dw11_k;` inside `confirm_candidate_r42()`, directly from retained `g_c_W16[ci].v`, 0 extra `.bss` banks); (b) Phase-1 `B21_16` (`2,097,152` `W[16]` words, `64` `dW11` classes, `2^45` triples/outer, `26` outer nodes + `9` `F_13` nodes @ `52 g/bit`); (c) exact zero-FN `F_6` `lin12 + 8x2bit` filter (`772 g/core`, `3x 6,176 = 18,528 g/draw`, `p_pass = 335,872/2^32`, `R42_CAP_W7_MACRO = 1,280,000,000 (16x, charged spill)`, `M_max = 24`, `ab = 5`, `lam = 24.0`); (d) zero-ordinal compiled `preprocess_derive_attack_params()` inside Appendix A (0 pointer params, 10 dedicated 1-to-1 fixed `.bss` banks, 20 `p0_mem_{r,w}_*` rows, Round-99 packed-lane rows `P0_pack_{u32,u16}{r,w}`, verified live under `gcc -O0`); (e) exact `2^32`-verified `F_6 = 38,912` and `F_7 >= 68,173,824` (`4x` partners, `SUM = 272,696,576`); (f) RFC 9861 `TurboSHAKE128` (`74,624 g -> 9` disjoint 148b outers, `256b` counter, `0` rekeys), pure-Boolean `bool_eval_outer_r42` (`15,590 g`), whole-block `9*B_det` at every cap, and `M_max = 24` Class-84 triple live-slot guard (`3x bool_pack8_any` `48 g` + `lv0` + `ci < g_ncores` + `0xFFFFFFFFu` unused sentinel). *(No un-reconciled historical bit-delta claims vs prior submissions are asserted.)*
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 51255428867` (`P1_N_SUB = 17179869184` x `P1_SUB_BLKS = 70368744177664` blocks -> `SUB_P1_OUT = 633318697598976`, `WIN_P1_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 11128163106405074387099908122827` g/win = `1,022,777.86` g/outer; plus Phase-0 `offline_preprocessing_path_const_gen = 71845394991276` g + Phase-0 fixed-bank memory `62763487125992904` g -> `B_PRE = 570378772520719042335843026047127318431189` g); `R42_G_MACRO = 912671246643822525729996800` (`K_MACRO = 262144` x `65,536` draws, `B_MACRO_P2_TOT = 1182054709512587` g/macro = `68,804.64` g/draw, `B_ONLINE = 1078827345332054278602833436991293069721600` g, `target_compressions = 6 * 912671246643822525729996800` @ `N_42 = 72913`); `top_level_dispatcher = 4655` g; `top_turboshake_init = 256` g; `0` rekeys. Total `TurboSHAKE128` calls = `62203875835851640226039975858833408 = 2^115.58 << 2^256`.
- **Exhibited C99 Binary & Memory Envelope:** `r42_05fe_0137_v16.c` (`277,395` B, SHA-256 `f800fd77de4db426b11085d6112f714d0f813e517993049cfdf3c29342f0cf4c`), `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`x86_64-linux-gnu`), `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror`, `nm -u` EMPTY; unified peak **`703,763 B <= 1,048,576 B`** (`344,813 B` spare; `.text = 174,963`, `.bss = 520,832`, `.note.gnu.property = 32`, `.rodata/.data/.eh_frame = 0`, peak stack `7,424`, regs `512`).
- **Probability Space & Campbell Composition (`M_max = 24`, `lam = 24.0`):** Strictly over the 256-bit uniform seed `coins0..coins7` under declared PRF heuristic `H1` (`H11` heuristic consequence: `Pois(N > 24) = 4.460e-01`), 99.0% LCBs after `-8e-5` cap deduction: `p_os99_288 = 0.431600`, `p_os99_strat = 0.415000`, `p_eb99_bg1 = 0.434893`, `coh_min_p_os99 = 0.418013`, cohorts `[0.419418, 0.421901, 0.418013]` (all `> 0.410 >> 0.39`).

## 2. Exact Direct Gate Components & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `71845394991276` ALU/ctrl/frame/packed-lane gates + `62763487125992904` dedicated 1-to-1 fixed-bank memory gates (Tables 2.3 & 2.3B).
- `p1_ctrl_wb_frame_direct` = `51255428867` * `2471615277739217057084635361427` = `3 * 213466949189963509555196227600 (dc) + 3 * 581570760897741326519303014400 (wb) + 86502147476102548861137635427 (frames)` g/win.
- `p1_bool_turboshake128` = `51255428867` * `90215773123522136831014731776` = `1208937783066066370484224 * 74624` g/win; unit `74624 = 4224 + 11 * 6400` (RFC 9861 `TurboSHAKE128` Keccak-p[1600,12]: rd0 17-const folded `4224` + 11 rounds `6400`; 1 call -> 9 disjoint 148-bit outers).
- `p1_bool_eval_outer` = `51255428867` * `169624381750128619503023554560` = `10880332376531662572355584 * 15590` g/win; unit `15590 = 22*64 + 79*154 + 63*32`.
- `p1_bool_v6_quad` = `51255428867` * `1033019452316727388966253232128` = `6979861164302212087609819136 * 148` g/win; unit `148 = 54 + 1 + 3 + 2*3 + 28 + 6 + 2*25` (`slice1_carry + lfsr4 + eq4_1 + 2*snap0 + pre16_chk_dual + post15_qctx + 2*post15_chk_dual_q`).
- `p1_bool_v6_pair17` = `51255428867` * `599115963012558530352758390784` = `5255403184320688862743494656 * 114` g/win; unit `114 = 54 + 1 + 3 + 3 + 22 + 31` (`slice1_carry + lfsr4 + eq4_1 + snap0 + pre16_chk + post15_chk_dual_pack`).
- `p1_bool_v6_pair18` = `51255428867` * `2086241810468172927239962230784` = `15568968734837111397313150976 * 134` g/win; unit `134 = 54 + 1 + 3 + 3 + 28 + 5 + 2*20` (`slice1_carry + lfsr4 + eq4_1 + snap0 + pre16_chk_dual + post15_p16ctx + 2*post15_chk1_p16`).
- `p1_bool_v6_ex1` = `51255428867` * `1432840340789424394907135508480` = `13646098483708803761020338176 * 105` g/win; unit `105 = 54 + 1 + 3 + 22 + 25` (`slice1_carry + lfsr4 + eq4_1 + pre16_chk + post15_chk1`).
- `p1_bool_v6_inc_hi` = `51255428867` * `183226339967054190370860564480` = `465324077620147456472776704 * 53 + (350360212288045908148355072 + 909739898913920234700144640 + 1037931248989140743786332160) * 69` g/win (`inc28 = 2*28-3 = 53`, `inc36 = 2*36-3 = 69`).
- `p1_bool_v6_eq17_leaf` = `51255428867` * `44896936315064896817043865600` = `175378657480722253191577600 * 256` g/win; unit `256 = 4 * 64` (`4x S0/S1_64`).
- `p1_bool_f13_pair` = `51255428867` * `78029679559814781263780249600` = `729249341680511974427852800 * 107` g/win; unit `107 = 2*52 + 3` (`2*bool_f13_step + bool_snap0`).
- `p1_bool_f13_ex1` = `51255428867` * `20952664158109915310156939264` = `402935849194421448272248832 * 52` g/win; unit `52 = 1 * 52` (`bool_f13_step`).
- `p2_ctrl_wb_frame_direct` = `912671246643822525729996800` * `144954590238210` = `3 * 1914771275818 (dc) + 3 * 46360760789280 (wb) + 127994042916 (frames)` g/macro.
  - **Table 2.4 — Recovery-Output Conditional Store Itemization (Class 94):** `g_r42_out_m0[128]` (`128` B) and `g_r42_out_m1[128]` (`128` B) are written ONLY under `(diff == 0u)` (`dc = 1` = `3` g) inside `A4c_confirm_bridge` (`262144` max calls/macro, `wb = 9792` b = `2048` b output + `7744` b bridge state). `OUT_W(0..15)` executes `64` fixed-offset `store_u32_be` calls (`256` byte stores, `w=8, ab=0`, no address decoder): `g_r42_out_m0[0..63]` = `b0` (`512` b, `write-enable = 1536` g), `g_r42_out_m1[0..63]` = `b0` (`512` b, `write-enable = 1536` g), `g_r42_out_m0[64..127]` = `ml` (`512` b, `write-enable = 1536` g), `g_r42_out_m1[64..127]` = `mr` (`512` b, `write-enable = 1536` g). Per-call total: `write-enable = 3 g/bit x 2048 b = 6144` g + `dc = 3` g = `6147` g/call (`1611399168` g/macro, strictly inside `A4c_confirm_bridge`).
- `p2_bool_turboshake128` = `912671246643822525729996800` * `19562233856` = `262144 * 74624` g/macro; unit `74624 = 4224 + 11 * 6400` (RFC 9861 `TurboSHAKE128` Keccak-p[1600,12]: rd0 `4224` + 11 * `6400`).
- `p2_bool_a3_sweep` = `912671246643822525729996800` * `243238147139840` g/macro = `17179869184 * 12635 + 108000000000 * 196 [A3_chk10_hi8] + 14500000000 * 345 [A3_chk18_hi14]`; per-draw unit `12635 = 26*64 [bool_S0_64] + 26*64 [bool_S1_64] + 1306 [22x K42] + 4*108 [bool_add_u32_u16] + 24*235 [bool_chk1_w6_lo10] + 2*96 [bool_popcnt24] + 9*61 [bool_s0_61] + 22*54 [bool_s1_54]` (`0/10M` mism vs monolithic `772 g`, `+4 g` carry-pack wires). **Shared `B_0->CV_1` Block-0 Charge:** `A2_s15_hoist_preload` charges rounds `0..14` from `SHA256_IV` (`1`x per `run_window_r42`), `A3_sweep_r15_41` charges rounds `15..41` per draw (forming `CV_1`), and `A4c_confirm_bridge` charges `ml != mr` (`neq_m != 0`) + dual `compress42_reg(cv1, ml/mr)`.
- `p2_spill_rerun_reserve` = `912671246643822525729996800 * 1893447849` = `912671246643822525729996800 * (8382967 + 17010021 + 11526060 + 1856528801)` g/macro (charged expected spill/rerun reserve: variance-only `Cantelli_M * max_uncapped_work`, 0 drop-on-cap).
- `top_level_dispatcher` = `4655` gates (Table 2.2). **256-Bit Counter Non-Wrap:** `TurboSHAKE128` uses a 256-bit counter `g_rng_ctr_0..3`; total calls = `62203875835851640226039975858833408 = 2^115.58 << 2^256`.

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`4,655` Gates) & One-Time `turboshake128_init_coins`
| Lowered Operation | Circuit Basis | Gates |
|---|---|---:|
| `turboshake128_init_coins(coins0..7)` | `K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512` | `1539` |
| `preprocess_derive_attack_params()` + `g_ncores=0u; g_r42_found=0u;` + Phase-1/2 dispatch | `96+96+99+162+198` | `651` |
| `phase1_collect_routeB_cores` (128b) & `phase2_online_r42` (128b) loop init/exit/return | `384+639+320+384+639+99` | `2565` |
| **Total `top_level_dispatcher`** | `1539 + 651 + 2565 = 4655` | **`4655`** |
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.

### Table 2.3: Zero-Ordinal Target-Independent Preprocessing (`offline_preprocessing_path_const_gen` = `71845394991276` ALU/ctrl/frame/packed-lane gates + 20 Dedicated 1-to-1 Fixed-Bank Memory Rows)
As its very first runtime instruction, the attack entrypoint invokes `preprocess_derive_attack_params()` (compiled inside Appendix A, Appendix A `preprocess_derive_attack_params()`, verified live under single-core `gcc -O0 -std=c99` and `gcc -Os -ffreestanding -Werror` with `nm -u` EMPTY). Zero target/path/CORE/K6/sign-class inputs, zero magic ordinals, zero `NAF` caps on `d4`/`T`, zero pointer parameters, and zero hardcoded path hex literals: Pass 1 inserts `popcnt(s0(w+d3)^s0(w)) <= 8` `F_14` draws into an exact 32,768-slot linear-probing hash table (0 sketch noise), Pass 2 evaluates ALL `26` unique nonzero `T = -(img[a]+img[b])` via `2,097,152` `pp_s0inv_ch` calls each, and Pass 3 sweeps ALL `62` signed `t = +-2^k` shifts (`k = 0..30`, `524,288` draws/shift), naturally selecting the TRUE global public argmax (`dw_m1=0xeeffe000, dw_m2=0x05fe0000, dw_m3=0x80cbc580, dw_m4=0x0137be70, dw_m5=0xffdfd000, dw_m6=0xec0449a8, dw_m7=0xbffe7cc1, t=-2^11, dw_front=0x7f344280, dw_next=0x50232d70`). Zero target-dependent advice is retained (`nonuniform_advice_log2_bytes = 0`).
[LEDGER-CITE:OFFLINE_GEN] Every program-enforced `u32` `for`-loop bills `N + 1` compares and `96 g` write-backs: `int32_ucompare = 125 g (Table 8.1A compare)`, `dc = 3 g (Table 4.2A control mux)`, `add32 = 154 g (Table 8.1A adder)`, `wb = 96 g (Table 4.2B write-enable mux)`, `pp_xs32 = 96 g (3x32 XOR counted)`, `sub32 = 250 g (154 adder + 96 mux counted)`, `ds0_add = 560 g (4x32 XOR + 154 adder + 154 sub + 96 mux = 532 counted)`, `ds1_add = 560 g (4x32 XOR + 154 adder + 154 sub + 96 mux = 532 counted)`, `pp_umul32 = 23,552 g (32x 32 AND + 31 eq + 154 adder + 125 compare + 6 dc + 384 mux + 128 exit counted)`, `probe_alu = 600 g (154 adder + 32 AND + 31 compare + 125 compare + 3 dc + 96 mux = 441 counted)`, `ctrl_step = 400 g (154 adder + 125 compare + 3 dc + 96 mux = 378 counted)`, `loop_step = 1,200 g (2x 154 adder + 125 compare + 3 dc + 96 mux = 756 counted)`, `wit_step = 1,600 g (96 XOR + 32 OR + 532 adder + 31 compare + 154 adder + 125 compare + 6 dc + 288 mux = 1264 counted)`, `m1_step = 1,500 g (96 OR + 128 AND + 124 compare + 154 adder + 125 compare + 12 dc + 480 mux = 1119 counted)`, `ht_add_alu = 20,000 g (96 XOR + 128 s0 + 128 popcnt XOR+AND+adder + 404 hash + 32x 441 probe compare+AND+mux = 14868 counted)`, `s0inv_step_alu = 200,000 g (96 XOR + 64 s0 + 26929 s0inv + 14868 hash+probe + 256x 441 tally compare+AND+mux = 154853 counted)`, `frame_call = 195 g (3x 1 + 64 mux counted)`, `pp_naf_wt32 = 59,300 g (32x 2x 679 AND+compare+adder+mux + 378 loop + 349 select = 57341 counted)`, `pp_signed_from_mask = 32,752 g (32x 1008 AND+compare+adder+mux + 128 exit = 32384 counted)`, `pp_s0inv_ch = 26,929 g (31x 828 XOR+AND+compare+adder+mux + 256 XOR+exit = 25924 counted)`, `pack_rd_u32 = 704 g (7x96 lane mux + 32 AND counted)`, `pack_wr_u32 = 1,216 g (7x96 lane mux + 8x 64 AND+OR mask-merge + 32 AND counted)`, `pack_rd_u16 = 752 g (15x48 lane mux + 32 AND counted)`, `pack_wr_u16 = 1,264 g (15x48 lane mux + 16x 32 AND+OR mask-merge + 32 AND counted)`. Every row below charges a single homogeneous loop/stage:
| Stage (`preprocess_derive_attack_params`) | Exact 32-Bit Primitive Lowering From C Body (enforced loop bound) | `count * gates_per_iter + fixed` | ALU/Ctrl/Frame/Lane Gates |
|---|---|---|---:|
| `P0_1a` Closed-form `CORE_*`/`CG25_*` + `img[8], x3[256], y3[128]` | `392*(pp_signed_from_mask(32,752))` | `392 * 32,752 + 4,308` | `12843092` |
| `P0_1b` Public table init loops | `200,000*(loop_step(1,200))` | `200,000 * 1,200` | `240000000` |
| `P0_2a` Complete `x2[8]` `k6`-feasible `min-NAF` selector (`0x05fe0000`) | `8*(4,096*wit_step(1,600)+pp_signed_from_mask(32,752)+pp_naf_wt32(59,300))` | `8 * 6,645,652` | `53165216` |
| `P0_2b` Complete `x3[256] x y3[128]` joint peak (`0x80cbc580`) | `16,777,216*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+2*sub32(250)+2*pp_umul32(23,552)+64*probe_alu(600)+ctrl_step(400))` | `16,777,216 * 88,000 + 49,152,000` | `1476444160000` |
| `P0_2c1` Pass 1: `popcnt(s0_xor)<=8` exact 32,768-slot `F_14` table (ZERO `NAF` cap) | `4,194,304*ht_add_alu(20,000)` | `4,194,304 * 20,000` | `83886080000` |
| `P0_2c2` Pass 2: ALL `26` nonzero `T` x `2,097,152` `pp_s0inv_ch` calls | `54,525,952*s0inv_step_alu(200,000)+1,296*wit_step(1,600)` | `54,525,952 * 200,000 + 2,073,600` | `10905192473600` |
| `P0_2c3` Pass 3: ALL `62` `t=+-2^k` shifts x `524,288` draws x `<=512` survivors | `32,505,856*(wit_step(1,600)+512*probe_alu(600))+31,744*(2*pp_umul32(23,552)+loop_step(1,200))` | `32,505,856 * 308,800 + 1,533,362,176` | `10954381541376` |
| `P0_3a` Public `IV0` `w_ref` witness scan | `4,096*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+ctrl_step(400))` | `4,096 * 1,664` | `6815744` |
| `P0_3b` Public `IV1` `w_m1 (dw_m6), k6, CG25` scan | `65,536*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+m1_step(1,500))` | `65,536 * 2,800 + 80,000` | `183580800` |
| `P0_3c1` Public `IV4` `F_11` peak check (`dw_m7=0xbffe7cc1`) | `128*262,144*(pp_xs32(96)+ds0_add(560)+ctrl_step(400))` | `33,554,432 * 1,600` | `53687091200` |
| `P0_3c2` Public `IV4` `w_m2` witness scan | `524,288*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+ctrl_step(400))` | `524,288 * 2,400` | `1258291200` |
| `P0_3d` Front-word `R42-05FE-C0137-V16-T02088100` witness scan | `4,194,304*(pp_xs32(96)+ds0_add(560)+ctrl_step(400))` | `4,194,304 * 1,600 + 1,000` | `6710887400` |
| `P0_4` Precomputes + helper call frames (`K_f<=2, W_a+W_r<=64`) | `120,000,000*(frame_call(195))` | `120,000,000 * 195 + 10,000` | `23400010000` |
| `P0_pack_u32r` Packed `u32` lane-select on reads (`8` elems/256b word) | `50,197,524,544*(pack_rd_u32(704))` | `50,197,524,544 * 704` | `35339057278976` |
| `P0_pack_u32w` Packed `u32` lane mask/merge on writes (`RMW` incl. Table 2.3B) | `115,400*(pack_wr_u32(1,216))` | `115,400 * 1,216` | `140326400` |
| `P0_pack_u16r` Packed `u16` lane-select on reads (`16` elems/256b word) | `17,106,568,936*(pack_rd_u16(752))` | `17,106,568,936 * 752` | `12864139839872` |
| `P0_pack_u16w` Packed `u16` lane mask/merge on writes (`RMW` incl. Table 2.3B) | `108,070,100*(pack_wr_u16(1,264))` | `108,070,100 * 1,264` | `136600606400` |
| **Total `offline_preprocessing_path_const_gen` (ALU + Ctrl + Frames + Packed Lane/Merge)** | **Exact sum of `P0_1a..P0_pack_u16w`** | **17 homogeneous rows** | **`71845394991276`** |

### Table 2.3B: Dedicated 1-to-1 Fixed-Bank Phase-0 Memory Rows & Packed-Element-to-256-Bit-Word Mapping (Class 88 + Class 90)
All 10 Phase-0 static `.bss` arrays pack elements into 256-bit (32-byte) aligned words (`u32`: 8 elems/word, `index>>3`, `lane=idx&7`, `aligned_ab=max(0,ab-3)`; `u16`: 16 elems/word, `index>>4`, `lane=idx&15`, `aligned_ab=max(0,ab-4)`). Every write performs a full 256-bit word read-modify-write whose read is included in `p0_mem_r_*`, and lane select, alignment, and write mask/merge are charged outside the primitive in `P0_pack_{u32,u16}{r,w}`.
| Fixed Static `.bss` Bank | `(w, cap_ab)` | 256b Mapping (`word_idx, lane`) | Max Reads incl. RMW (`p0_mem_r_*`) | Max Writes (`p0_mem_w_*`) |
|---|---|---|---:|---:|
| `g_pp_ht_k[32768]` | `w=32, ab=15` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `18522048000` (`p0_mem_r_ht_k`) | `65536` (`p0_mem_w_ht_k`) |
| `g_pp_ht_c[32768]` | `w=16, ab=15` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `1954612000` (`p0_mem_r_ht_c`) | `21004500` (`p0_mem_w_ht_c`) |
| `g_pp_ht_ab[32768]` | `w=32, ab=15` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `46000` (`p0_mem_r_ht_ab`) | `40000` (`p0_mem_w_ht_ab`) |
| `g_pp_x3_k[512]` | `w=32, ab=9` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `17179876000` (`p0_mem_r_x3_k`) | `2048` (`p0_mem_w_x3_k`) |
| `g_pp_x3_v[512]` | `w=16, ab=9` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `536871936` (`p0_mem_r_x3_v`) | `1024` (`p0_mem_w_x3_v`) |
| `g_pp_y3_k[256]` | `w=32, ab=8` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `536871424` (`p0_mem_r_y3_k`) | `512` (`p0_mem_w_y3_k`) |
| `g_pp_y3_v[256]` | `w=16, ab=8` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `14615085000` (`p0_mem_r_y3_v`) | `87064576` (`p0_mem_w_y3_v`) |
| `g_pp_x3[256]` | `w=32, ab=8` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `13958644480` (`p0_mem_r_x3`) | `7168` (`p0_mem_w_x3`) |
| `g_pp_y3[128]` | `w=32, ab=7` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `640` (`p0_mem_r_y3`) | `128` (`p0_mem_w_y3`) |
| `g_pp_img[8]` | `w=32, ab=3` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `38000` (`p0_mem_r_img`) | `8` (`p0_mem_w_img`) |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting
### Table 3.1: Phase-1 Per-`9 * 2^80`-Outer Window (`B_WIN_P1 = 11128163106405074387099908122827` g/win = `1,022,777.86` g/out)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `16` | `2048` | `0` | `14440` |
| `D0_p1_sub_loop` | `17179869184` | `7` | `1024` | `0` | `64476049047552` |
| `D0a_p1_turboshake128` | `1208937783066066370484224` | `2` | `1600` | `74624` | `98159703296049258951466567680` |
| `D1_blk_loop` | `1208925819614629174706176` | `12` | `1024` | `0` | `8214650944281405242128465920` |
| `D1_eval_outer` | `10880332376531662572355584` | `0` | `800` | `15590` | `195737179453804609676676956160` |
| `D2_v6_quad` | `6979861164302212087609819136` | `11` | `10` | `148` | `1472750705667766750485671837696` |
| `D2_v6_pair17` | `5255403184320688862743494656` | `5` | `6` | `114` | `772544268095141262823293714432` |
| `D2_v6_pair18` | `15568968734837111397313150976` | `5` | `6` | `134` | `2600017778717797603351296212992` |
| `D2_v6_ex1` | `13646098483708803761020338176` | `2` | `4` | `105` | `1678470113496182862605501595648` |
| `D2_v6_inc_hi19` | `465324077620147456472776704` | `0` | `28` | `53` | `63749398633960201536770408448` |
| `D2_v6_inc_hi29` | `1260100111201966142848499712` | `0` | `36` | `69` | `223037719682748007284184449024` |
| `D2_v6_inc_hi28` | `1037931248989140743786332160` | `0` | `36` | `69` | `183713831071077911650180792320` |
| `D3a_eq17_leaf` | `175378657480722253191577600` | `4` | `864` | `256` | `1501592065349943931826287411200` |
| `D3c_f13_pair` | `729249341680511974427852800` | `5` | `64` | `107` | `457968586575361519940691558400` |
| `D3d_f13_ex1` | `402935849194421448272248832` | `2` | `64` | `52` | `227255818945653696825548341248` |
| `D3b_f13_leaf` | `11963451437195778048` | `8` | `1024` | `0` | `48260563097647768645632` |
| `D5_close_eq13` | `11963451437195778048` | `4194368` | `8389632` | `0` | `1389688437726528571986083721216` |
| `D6_ext12_r12` | `1173187702930014208` | `4194368` | `8388608` | `0` | `127567494269181042143625478144` |
| `D7_rch_exact_r11_10` | `468374361246531584` | `101188608` | `1082134528` | `0` | `35504966266348875612105474048` |
| `D8_s3_r8_f7_ver` | `17095664185498402816` | `80000` | `160000` | `0` | `5688192476581164173439795200` |

| Ledger Category | Count / Win | Cap (g) | Gates / Win |
|---|---:|---:|---:|
| `p1_int32_add` | `1077690485717285656655421456` | `154` | `165964334800461991124934904224` |
| `p1_int32_and` | `5009212948909439245002792960` | `32` | `160294814365102055840089374720` |
| `p1_int32_equal` | `772119654115764520690440208` | `63` | `48643538209293164803497733104` |
| `p1_int32_not_equal` | `122781528554610775556096` | `63` | `7735236298940478860034048` |
| `p1_int32_or` | `1461459658588319487016435712` | `32` | `46766709074826223584525942784` |
| `p1_int32_select` | `398143317584539646955421696` | `96` | `38221758488115806107720482816` |
| `p1_int32_subtract` | `5926022021879913133174386688` | `154` | `912607391369506622508855549952` |
| `p1_int32_ucompare` | `364794105292603578946990096` | `125` | `45599263161575447368373762000` |
| `p1_int32_xor` | `1723052446894106828745035776` | `32` | `55137678300611418519841144832` |
| `p1_int64_add` | `1317284654372828391161587716` | `314` | `413627381473068114824738542824` |
| `p1_int64_and` | `30688708250591462724775936` | `64` | `1964077328037853614385659904` |
| `p1_int64_equal` | `58779695700845672918890500` | `127` | `7465021354007400460699093500` |
| `p1_int64_or` | `25120979633972458330390528` | `64` | `1607742696574237333144993792` |
| `p1_int64_select` | `12554376657016666687275008` | `192` | `2410440318147200003956801536` |
| `p1_int64_ucompare` | `10979023625980125914609668` | `253` | `2777692977372971856396246004` |
| `p1_mem_r1_ab5` | `273530626967974445056000` | `93` | `25438348308021623390208000` |
| `p1_mem_r1_ab7` | `273530626967974445056000` | `381` | `104215168874798263566336000` |
| `p1_mem_r32_ab13` | `49039839093247667339264` | `786336` | `38561790913227997744887496704` |
| `p1_mem_r32_ab4` | `68382656741993611264000` | `1440` | `98471025708470800220160000` |
| `p1_mem_r32_ab5` | `273530626967974445056000` | `2976` | `814027145856691948486656000` |
| `p1_mem_r32_ab6` | `68382656741993611264000` | `6048` | `413578307975577360924672000` |
| `p1_mem_r32_ab7` | `68382656741993611264000` | `12192` | `833721350998386108530688000` |
| `p1_mem_r64_ab6` | `55099925110169419264798720` | `12096` | `666488694132609295427005317120` |
| `p1_mem_r64_ab7` | `4376490031487591120896` | `24384` | `106716332927793421891928064` |
| `p1_mem_r8_ab4` | `273530626967974445056000` | `360` | `98471025708470800220160000` |
| `p1_mem_r8_ab6` | `55099058091986170962509824` | `1512` | `83309775835083090495314853888` |
| `p1_mem_w1_ab5` | `68382656741993611264000` | `158` | `10804459765234990579712000` |
| `p1_mem_w1_ab7` | `273530626967974445056000` | `638` | `174512540005567695945728000` |
| `p1_mem_w32_ab13` | `49039839093247667339264` | `802814` | `39369869381806532807303888896` |
| `p1_mem_w32_ab4` | `68382656741993611264000` | `1566` | `107087240457961995239424000` |
| `p1_mem_w32_ab5` | `68382656741993611264000` | `3134` | `214311246229407977701376000` |
| `p1_mem_w32_ab6` | `68382656741993611264000` | `6270` | `428759257772299942625280000` |
| `p1_mem_w32_ab7` | `68382656741993611264000` | `12542` | `857655280858083872473088000` |
| `p1_mem_w64_ab6` | `867018183248302288896` | `12414` | `10763163726844424614354944` |
| `p1_mem_w64_ab7` | `2188245015743795560448` | `24830` | `54334123740918443765923840` |
| `p1_mem_w8_ab4` | `136765313483987222528000` | `414` | `56620839782370710126592000` |
| `p1_mem_w8_ab6` | `110198129320611482050811904` | `1662` | `183149290930856283168449384448` |

### Table 3.4: Phase-2 Per-Macro-Window (`M_max = 24`, `B_MACRO_P2_TOT = 1182054709512587` g/macro, incl. `p2_spill_rerun_reserve = 1893447849` g)
| Row ID | Max Execs / Macro | `dc` | `wb` | Bool g | Total Gates / Macro |
|---|---:|---:|---:|---:|---:|
| `A1_macro_win_ctrl` | `1` | `1048618` | `33554464` | `0` | `177006040` |
| `A2_s15_hoist_preload` | `262144` | `1` | `3840` | `0` | `123255128064` |
| `A2a_p2_turboshake128` | `262144` | `2` | `1600` | `74624` | `21284782080` |
| `A3_sweep_r15_41` | `17179869184` | `101` | `2528` | `12635` | `1078844245147648` |
| `A3_chk10_hi8` | `108000000000` | `0` | `1` | `196` | `21492000000000` |
| `A3_chk18_hi14` | `14500000000` | `0` | `1` | `345` | `5046000000000` |
| `A4a_w7_loop_scan` | `1280000000` | `126` | `48` | `0` | `28680960000000` |
| `A4b_w7_f67_verify` | `1280000000` | `14` | `2048` | `0` | `43307520000000` |
| `A4c_confirm_bridge` | `12582912` | `32` | `9792` | `0` | `4409379520512` |

| Ledger Category | Count / Macro | Cap (g) | Gates / Macro |
|---|---:|---:|---:|
| `p2_int32_add` | `3558709739540` | `154` | `548041299889160` |
| `p2_int32_and` | `2150660472832` | `32` | `68821135130624` |
| `p2_int32_equal` | `2572582912` | `63` | `162072723456` |
| `p2_int32_not_equal` | `30845829120` | `63` | `1943287234560` |
| `p2_int32_or` | `1237562949640` | `32` | `39602014388480` |
| `p2_int32_select` | `30720000000` | `96` | `2949120000000` |
| `p2_int32_subtract` | `8246231040` | `154` | `1269919580160` |
| `p2_int32_ucompare` | `146473238558` | `125` | `18309154819750` |
| `p2_int32_xor` | `1784124833792` | `32` | `57091994681344` |
| `p2_int64_add` | `34360786946` | `314` | `10789287101044` |
| `p2_int64_and` | `30720524288` | `64` | `1966113554432` |
| `p2_int64_equal` | `786434` | `127` | `99877118` |
| `p2_int64_ucompare` | `34359738370` | `253` | `8693013807610` |
| `p2_mem_r32_ab5` | `10667819008` | `2976` | `31747429367808` |
| `p2_mem_r8_ab7` | `805306368` | `3048` | `2454573809664` |
| `p2_mem_w32_ab5` | `16` | `3134` | `50144` |
| `target_compressions` (`compress42_reg`, disjoint) | `6` (`6 * 912671246643822525729996800`) | `72913` | `437478` |

### Table 3.3B: Complete `.bss` Bank-to-Row Mapping (Class 73 + `BANKCOVER`)
| Static `.bss` Bank(s) | `(w, ab)` | Ledger Row(s) |
|---|---|---|
| `g_c_MF`, `g_c_VF`, `g_c_W16`, `g_c_C6B`, `g_c_C7B`, `g_c_CGIV`, `g_c_CH54B`, `g_c_CH54X`, `g_c_DW7`, `g_c_KEY`, `g_c_M54B`, `g_c_M54X`, `g_c_S6_0`, `g_c_S6_1`, `g_c_S6_2`, `g_c_S6_3`, `g_c_S6_4`, `g_c_S6_5`, `g_c_S6_6`, `g_c_S6_7`, `g_c_L17_0`, `g_c_L17_1`, `g_c_L17_2`, `g_c_L17_3`, `g_c_L17_4`, `g_c_L17_5`, `g_c_L17_6`, `g_c_L17_7`, `g_c_WL_6`, `g_c_WL_7`, `g_c_WL_8`, `g_c_WL_9`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_c_WR_8`, `g_c_WR_9`, `g_c_WR_10` (`[24]`) | `w=32, ab=5/13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13`, `p2_mem_r32_ab5`, `p2_mem_w32_ab5` |
| `g_r12_buf`, `g_r13_buf` (`[P1_OUT_CAP_HOST=4096]`) | `w=32, ab=13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `g_s3_union` (`[16]`), `g_s3_stk_acc` (`[64]`), `g_f7_stk_acc` (`[64]`) | `w=32, ab=4/6` | `p1_mem_r32_ab4`, `p1_mem_w32_ab4`, `p1_mem_r32_ab6`, `p1_mem_w32_ab6` |
| `g_r42_out_m0[128]` (`128` B), `g_r42_out_m1[128]` (`128` B) | fixed offsets `0..127`, zero lane-select/mask-merge (direct byte slot), `write-enable = 3 g/bit x 2048 b = 6144 g` + `dc=3 g` (`Table 2.4`, `A4c_confirm_bridge`) | `p2_ctrl_wb_frame_direct` |

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
| Source Region | Enforced `mult` | `dc`/it | `wb`/it | `mult*dc` | `mult*wb` |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `16` | `2048` | `16` | `2048` |
| `D0_p1_sub_loop` | `17179869184` | `7` | `1024` | `120259084288` | `17592186044416` |
| `D0a_p1_turboshake128` | `1208937783066066370484224` | `2` | `1600` | `2417875566132132740968448` | `1934300452905706192774758400` |
| `D1_blk_loop` | `1208925819614629174706176` | `12` | `1024` | `14507109835375550096474112` | `1237940039285380274899124224` |
| `D1_eval_outer` | `10880332376531662572355584` | `0` | `800` | `0` | `8704265901225330057884467200` |
| `D2_v6_quad` | `6979861164302212087609819136` | `11` | `10` | `76778472807324332963708010496` | `69798611643022120876098191360` |
| `D2_v6_pair17` | `5255403184320688862743494656` | `5` | `6` | `26277015921603444313717473280` | `31532419105924133176460967936` |
| `D2_v6_pair18` | `15568968734837111397313150976` | `5` | `6` | `77844843674185556986565754880` | `93413812409022668383878905856` |
| `D2_v6_ex1` | `13646098483708803761020338176` | `2` | `4` | `27292196967417607522040676352` | `54584393934835215044081352704` |
| `D2_v6_inc_hi19` | `465324077620147456472776704` | `0` | `28` | `0` | `13029074173364128781237747712` |
| `D2_v6_inc_hi29` | `1260100111201966142848499712` | `0` | `36` | `0` | `45363604003270781142545989632` |
| `D2_v6_inc_hi28` | `1037931248989140743786332160` | `0` | `36` | `0` | `37365524963609066776307957760` |
| `D3a_eq17_leaf` | `175378657480722253191577600` | `4` | `864` | `701514629922889012766310400` | `151527160063344026757523046400` |
| `D3c_f13_pair` | `729249341680511974427852800` | `5` | `64` | `3646246708402559872139264000` | `46671957867552766363382579200` |
| `D3d_f13_ex1` | `402935849194421448272248832` | `2` | `64` | `805871698388842896544497664` | `25787894348442972689423925248` |
| `D3b_f13_leaf` | `11963451437195778048` | `8` | `1024` | `95707611497566224384` | `12250574271688476721152` |
| `D5_close_eq13` | `11963451437195778048` | `4194368` | `8389632` | `50179117877727981179633664` | `100368955007943689776398336` |
| `D6_ext12_r12` | `1173187702930014208` | `4194368` | `8388608` | `4920780959163157833580544` | `9841411750300340625342464` |
| `D7_rch_exact_r11_10` | `468374361246531584` | `101188608` | `1082134528` | `47394149637425675812995072` | `506844068334816947288932352` |
| `D8_s3_r8_f7_ver` | `17095664185498402816` | `80000` | `160000` | `1367653134839872225280000` | `2735306269679744450560000` |
| **SUM** | — | `dc=213466949189963509555196227600` | `wb=581570760897741326519303014400` | `3*(dc+wb)=2385113130263114508223497726000` | `+fr=86502147476102548861137635427=2471615277739217057084635361427` |

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
| Function | `K_f` | `W_a` | `W_r` | Calls | g/call | Total |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_L_b* (23 K_f=1 nodes)` | `1` | `128` | `0` | `27804233083460012347666464768` | `3` | `83412699250380037042999394304` |
| `dfs_f13_b* (9 K_f=1 nodes)` | `1` | `64` | `0` | `729249341680511974427852800` | `3` | `2187748025041535923283558400` |
| `eq17_leaf_v13` | `1` | `0` | `0` | `175378657480722253191577600` | `3` | `526135972442166759574732800` |
| `f13_leaf_v13` | `1` | `0` | `0` | `11963451437195778048` | `3` | `35890354311587334144` |
| `phase1_eval_outer` | `9` | `0` | `0` | `10880332376531662572355584` | `27` | `293768974166354889453600768` |
| `phase1_run_subwindow` | `1` | `0` | `0` | `17179869184` | `3` | `51539607552` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `49014260538191102662656` | `1446` | `70874620738224334450200576` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `13136639140125792256` | `1926` | `25301166983882275885056` |
| `find_rch_exact` | `2` | `288` | `96` | `468374361246531584` | `1446` | `677269326362484670464` |
| `verify_phase1_core_r42` | `1` | `128` | `288` | `14987979559889010688` | `867` | `12994578278423772266496` |
| `phase1_close_f14_survivor` | `1` | `0` | `32` | `11963451437195778048` | `99` | `1184381692282382026752` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `1208937783066066370484224` | `9` | `10880440047594597334358016` |
| **SUM_FRAMES** | — | — | — | — | — | **`86502147476102548861137635427`** |

#### C95-p1c: `p1_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
| Category | Sum / Win | Terms (`region:mult*ops=prod`) |
|---|---:|---|
|`p1_int32_add`|`1077690485717285656655421456`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:17179869184*1=17179869184+D1_blk_loop:1208925819614629174706176*1=1208925819614629174706176+D5_close_eq13:11963451437195778048*75661428=905171819546884882682732544+D6_ext12_r12:1173187702930014208*75497536=88572780836716053148991488+D7_rch_exact_r11_10:468374361246531584*169347072=79317826676970393905922048+D8_s3_r8_f7_ver:17095664185498402816*200000=3419132837099680563200000|
|`p1_int32_and`|`5009212948909439245002792960`|D3a_eq17_leaf:175378657480722253191577600*14=2455301204730111544682086400+D5_close_eq13:11963451437195778048*177787412=2126951069606717916480331776+D6_ext12_r12:1173187702930014208*171969664=201752695081806358864986112+D7_rch_exact_r11_10:468374361246531584*471339008=220763106802573840243228672+D8_s3_r8_f7_ver:17095664185498402816*260000=4444872688229584732160000|
|`p1_int32_equal`|`772119654115764520690440208`|D0_p1_win_ctrl:1*16=16+D3b_f13_leaf:11963451437195778048*1=11963451437195778048+D5_close_eq13:11963451437195778048*58724352=702545933332790763004624896+D6_ext12_r12:1173187702930014208*58720256=68889882252102384377397248+D8_s3_r8_f7_ver:17095664185498402816*40000=683826567419936112640000|
|`p1_int32_not_equal`|`122781528554610775556096`|D7_rch_exact_r11_10:468374361246531584*262144=122781528554610775556096|
|`p1_int32_or`|`1461459658588319487016435712`|D3a_eq17_leaf:175378657480722253191577600*4=701514629922889012766310400+D5_close_eq13:11963451437195778048*53217344=636663110560542115728064512+D6_ext12_r12:1173187702930014208*50333056=59050122350087769212059648+D7_rch_exact_r11_10:468374361246531584*134217728=62864142619960717084721152+D8_s3_r8_f7_ver:17095664185498402816*80000=1367653134839872225280000|
|`p1_int32_select`|`398143317584539646955421696`|D5_close_eq13:11963451437195778048*26871008=321469999276499249494032384+D6_ext12_r12:1173187702930014208*25166656=29525211343069859647848448+D7_rch_exact_r11_10:468374361246531584*100663296=47148106964970537813540864|
|`p1_int32_subtract`|`5926022021879913133174386688`|D3a_eq17_leaf:175378657480722253191577600*30=5261359724421667595747328000+D3b_f13_leaf:11963451437195778048*2=23926902874391556096+D5_close_eq13:11963451437195778048*50429992=603316760270171589394415616+D6_ext12_r12:1173187702930014208*50331648=59048470501802043752054784+D7_rch_exact_r11_10:468374361246531584*524288=245563057109221551112192+D8_s3_r8_f7_ver:17095664185498402816*120000=2051479702259808337920000|
|`p1_int32_ucompare`|`364794105292603578946990096`|D0_p1_win_ctrl:1*16=16+D5_close_eq13:11963451437195778048*25301154=302689127184011708542267392+D6_ext12_r12:1173187702930014208*25165952=29524385418926996917846016+D7_rch_exact_r11_10:468374361246531584*67371008=31554852838534969317916672+D8_s3_r8_f7_ver:17095664185498402816*60000=1025739851129904168960000|
|`p1_int32_xor`|`1723052446894106828745035776`|D3a_eq17_leaf:175378657480722253191577600*6=1052271944884333519149465600+D5_close_eq13:11963451437195778048*45156638=540229245780029484441882624+D6_ext12_r12:1173187702930014208*41944576=49208860767813403628535808+D7_rch_exact_r11_10:468374361246531584*168559616=78949002475960645130911744+D8_s3_r8_f7_ver:17095664185498402816*140000=2393392985969776394240000|
|`p1_int64_add`|`1317284654372828391161587716`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208937783066066370484224*4=4835751132264265481936896+D1_blk_loop:1208925819614629174706176*4=4835703278458516698824704+D3a_eq17_leaf:175378657480722253191577600*1=175378657480722253191577600+D3c_f13_pair:729249341680511974427852800*1=729249341680511974427852800+D3d_f13_ex1:402935849194421448272248832*1=402935849194421448272248832+D3b_f13_leaf:11963451437195778048*1=11963451437195778048+D5_close_eq13:11963451437195778048*4098=49026223989628298440704+D6_ext12_r12:1173187702930014208*34=39888381899620483072+D8_s3_r8_f7_ver:17095664185498402816*16=273530626967974445056|
|`p1_int64_and`|`30688708250591462724775936`|D0a_p1_turboshake128:1208937783066066370484224*2=2417875566132132740968448+D5_close_eq13:11963451437195778048*1049376=12554158815358756784898048+D6_ext12_r12:1173187702930014208*544=638214110393927729152+D7_rch_exact_r11_10:468374361246531584*33554432=15716035654990179271180288|
|`p1_int64_equal`|`58779695700845672918890500`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208937783066066370484224*3=3626813349198199111452672+D5_close_eq13:11963451437195778048*4198434=50227761271271619213176832+D6_ext12_r12:1173187702930014208*4194337=4920744590344367003140096+D8_s3_r8_f7_ver:17095664185498402816*256=4376490031487591120896|
|`p1_int64_or`|`25120979633972458330390528`|D5_close_eq13:11963451437195778048*1442880=17261824809701044229898240+D6_ext12_r12:1173187702930014208*736=863466149356490457088+D7_rch_exact_r11_10:468374361246531584*16777216=7858017827495089635590144+D8_s3_r8_f7_ver:17095664185498402816*16=273530626967974445056|
|`p1_int64_select`|`12554376657016666687275008`|D5_close_eq13:11963451437195778048*1049344=12553775984912766520000512+D6_ext12_r12:1173187702930014208*512=600672103900167274496|
|`p1_int64_ucompare`|`10979023625980125914609668`|D0_p1_win_ctrl:1*4=4+D0_p1_sub_loop:17179869184*2=34359738368+D1_blk_loop:1208925819614629174706176*9=10880332376531662572355584+D3b_f13_leaf:11963451437195778048*1=11963451437195778048+D5_close_eq13:11963451437195778048*8196=98052447979256596881408+D6_ext12_r12:1173187702930014208*68=79776763799240966144+D8_s3_r8_f7_ver:17095664185498402816*32=547061253935948890112|
|`p1_mem_r1_ab5`|`273530626967974445056000`|D8_s3_r8_f7_ver:17095664185498402816*16000=273530626967974445056000|
|`p1_mem_r1_ab7`|`273530626967974445056000`|D8_s3_r8_f7_ver:17095664185498402816*16000=273530626967974445056000|
|`p1_mem_r32_ab13`|`49039839093247667339264`|D5_close_eq13:11963451437195778048*4096=49002297086753906884608+D6_ext12_r12:1173187702930014208*32=37542006493760454656|
|`p1_mem_r32_ab4`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_r32_ab5`|`273530626967974445056000`|D8_s3_r8_f7_ver:17095664185498402816*16000=273530626967974445056000|
|`p1_mem_r32_ab6`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_r32_ab7`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_r64_ab6`|`55099925110169419264798720`|D5_close_eq13:11963451437195778048*4194370=50179141804630855571189760+D6_ext12_r12:1173187702930014208*4194370=4920783305538563693608960|
|`p1_mem_r64_ab7`|`4376490031487591120896`|D8_s3_r8_f7_ver:17095664185498402816*256=4376490031487591120896|
|`p1_mem_r8_ab4`|`273530626967974445056000`|D8_s3_r8_f7_ver:17095664185498402816*16000=273530626967974445056000|
|`p1_mem_r8_ab6`|`55099058091986170962509824`|D5_close_eq13:11963451437195778048*4194304=50178352216836000649838592+D6_ext12_r12:1173187702930014208*4194304=4920705875150170312671232|
|`p1_mem_w1_ab5`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_w1_ab7`|`273530626967974445056000`|D8_s3_r8_f7_ver:17095664185498402816*16000=273530626967974445056000|
|`p1_mem_w32_ab13`|`49039839093247667339264`|D5_close_eq13:11963451437195778048*4096=49002297086753906884608+D6_ext12_r12:1173187702930014208*32=37542006493760454656|
|`p1_mem_w32_ab4`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_w32_ab5`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_w32_ab6`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_w32_ab7`|`68382656741993611264000`|D8_s3_r8_f7_ver:17095664185498402816*4000=68382656741993611264000|
|`p1_mem_w64_ab6`|`867018183248302288896`|D5_close_eq13:11963451437195778048*66=789587794854921351168+D6_ext12_r12:1173187702930014208*66=77430388393380937728|
|`p1_mem_w64_ab7`|`2188245015743795560448`|D8_s3_r8_f7_ver:17095664185498402816*128=2188245015743795560448|
|`p1_mem_w8_ab4`|`136765313483987222528000`|D8_s3_r8_f7_ver:17095664185498402816*8000=136765313483987222528000|
|`p1_mem_w8_ab6`|`110198129320611482050811904`|D5_close_eq13:11963451437195778048*8388609=100356716397123438495455232+D6_ext12_r12:1173187702930014208*8388609=9841412923488043555356672|

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
| Source Region | Enforced `mult` | `dc`/it | `wb`/it | `mult*dc` | `mult*wb` |
|---|---:|---:|---:|---:|---:|
| `A1_macro_win_ctrl` | `1` | `1048618` | `33554464` | `1048618` | `33554464` |
| `A2_s15_hoist_preload` | `262144` | `1` | `3840` | `262144` | `1006632960` |
| `A2a_p2_turboshake128` | `262144` | `2` | `1600` | `524288` | `419430400` |
| `A3_sweep_r15_41` | `17179869184` | `101` | `2528` | `1735166787584` | `43430709297152` |
| `A3_chk10_hi8` | `108000000000` | `0` | `1` | `0` | `108000000000` |
| `A3_chk18_hi14` | `14500000000` | `0` | `1` | `0` | `14500000000` |
| `A4a_w7_loop_scan` | `1280000000` | `126` | `48` | `161280000000` | `61440000000` |
| `A4b_w7_f67_verify` | `1280000000` | `14` | `2048` | `17920000000` | `2621440000000` |
| `A4c_confirm_bridge` | `12582912` | `32` | `9792` | `402653184` | `123211874304` |
| **SUM** | — | `dc=1914771275818` | `wb=46360760789280` | `3*(dc+wb)=144826596195294` | `+fr=127994042916=144954590238210` |

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
| Function | `K_f` | `W_a` | `W_r` | Calls | g/call | Total |
|---|---:|---:|---:|---:|---:|---:|
| `compress42_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r42` | `1` | `800` | `32` | `12582912` | `99` | `1245708288` |
| `check_w7_hits_r42` | `1` | `928` | `32` | `1280000000` | `99` | `126720000000` |
| `run_window_r42` | `1` | `0` | `32` | `262144` | `99` | `25952256` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `262144` | `9` | `2359296` |
| **SUM_FRAMES** | — | — | — | — | — | **`127994042916`** |

#### C95-p2c: `p2_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
| Category | Sum / Win | Terms (`region:mult*ops=prod`) |
|---|---:|---|
|`p2_int32_add`|`3558709739540`|A1_macro_win_ctrl:1*262164=262164+A2_s15_hoist_preload:262144*148=38797312+A3_sweep_r15_41:17179869184*204=3504693313536+A4a_w7_loop_scan:1280000000*27=34560000000+A4b_w7_f67_verify:1280000000*14=17920000000+A4c_confirm_bridge:12582912*119=1497366528|
|`p2_int32_and`|`2150660472832`|A2_s15_hoist_preload:262144*49=12845056+A3_sweep_r15_41:17179869184*125=2147483648000+A4b_w7_f67_verify:1280000000*2=2560000000+A4c_confirm_bridge:12582912*48=603979776|
|`p2_int32_equal`|`2572582912`|A4b_w7_f67_verify:1280000000*2=2560000000+A4c_confirm_bridge:12582912*1=12582912|
|`p2_int32_not_equal`|`30845829120`|A4a_w7_loop_scan:1280000000*24=30720000000+A4c_confirm_bridge:12582912*10=125829120|
|`p2_int32_or`|`1237562949640`|A1_macro_win_ctrl:1*8=8+A2_s15_hoist_preload:262144*32=8388608+A3_sweep_r15_41:17179869184*72=1236950581248+A4c_confirm_bridge:12582912*48=603979776|
|`p2_int32_select`|`30720000000`|A4a_w7_loop_scan:1280000000*24=30720000000|
|`p2_int32_subtract`|`8246231040`|A4b_w7_f67_verify:1280000000*6=7680000000+A4c_confirm_bridge:12582912*45=566231040|
|`p2_int32_ucompare`|`146473238558`|A1_macro_win_ctrl:1*262174=262174+A2_s15_hoist_preload:262144*2=524288+A3_sweep_r15_41:17179869184*1=17179869184+A4a_w7_loop_scan:1280000000*99=126720000000+A4b_w7_f67_verify:1280000000*2=2560000000+A4c_confirm_bridge:12582912*1=12582912|
|`p2_int32_xor`|`1784124833792`|A2_s15_hoist_preload:262144*140=36700160+A3_sweep_r15_41:17179869184*103=1769526525952+A4b_w7_f67_verify:1280000000*10=12800000000+A4c_confirm_bridge:12582912*140=1761607680|
|`p2_int64_add`|`34360786946`|A1_macro_win_ctrl:1*2=2+A2a_p2_turboshake128:262144*4=1048576+A3_sweep_r15_41:17179869184*2=34359738368|
|`p2_int64_and`|`30720524288`|A2a_p2_turboshake128:262144*2=524288+A4a_w7_loop_scan:1280000000*24=30720000000|
|`p2_int64_equal`|`786434`|A1_macro_win_ctrl:1*2=2+A2a_p2_turboshake128:262144*3=786432|
|`p2_int64_ucompare`|`34359738370`|A1_macro_win_ctrl:1*2=2+A3_sweep_r15_41:17179869184*2=34359738368|
|`p2_mem_r32_ab5`|`10667819008`|A2_s15_hoist_preload:262144*144=37748736+A4b_w7_f67_verify:1280000000*8=10240000000+A4c_confirm_bridge:12582912*31=390070272|
|`p2_mem_r8_ab7`|`805306368`|A4c_confirm_bridge:12582912*64=805306368|
|`p2_mem_w32_ab5`|`16`|A1_macro_win_ctrl:1*16=16|

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Whole-Block `9*B_det` H8 / H10 / H7
- **Compiled ELF:** `.text = 174963`, `.bss = 520832` (static sum `521184` across `105` globals), `.note.gnu.property = 32`, `.rodata/.data/.eh_frame = 0`, peak stack `7424`, regs `512` -> **total `703763` B `<= 1,048,576` B (`344813` B spare)**; `nm -u` EMPTY; `.o` SHA-256 `197fcf5a0c056ba824ac0dca3c734f7a60110af1f73fc0a4bdf33aec0700b5cb`; `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`x86_64-linux-gnu`).

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^46 = 633,318,697,598,976` Outers) Whole-Block `9*B_det` & `31,457,286`-Outer H8 Census
| Counter | Macro | Stride | `9*B_det` | Mean/Out | SD/Out | `P1_SUB_CAP` | `W_eff` | Block First-Hit Cheb |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `quad` | `P1_SUB_CAP_Q_HI` | `15` | `627743997` | `639.009490` | `832.047066` | `27085426083135932` | `27085426124985531` | `3.000e-09` |
| `pair17` | `P1_SUB_CAP_P17_HI` | `15` | `396361730304` | `480.111547` | `966.445060` | `20393622010317680` | `20393648434433033` | `3.000e-09` |
| `pair18` | `P1_SUB_CAP_P18_HI` | `15` | `220230328320` | `1424.097081` | `2271.174483` | `60415535510629728` | `60415550192651615` | `3.000e-09` |
| `ex1` | `P1_SUB_CAP_EX1_HI` | `15` | `353101676544` | `1248.167520` | `2233.554170` | `52953808015321816` | `52953831555433585` | `4.000e-09` |
| `eq17` | `P1_SUB_CAP_EQ17` | `1` | `618475290624` | `16.030255` | `98.371281` | `10207762950806402` | `10208381426097025` | `5.000e-07` |
| `f13_pair` | `P1_SUB_CAP_F13_P` | `1` | `316040873508864` | `66.154655` | `416.290196` | `42131857528399712` | `42447898401908575` | `5.000e-07` |
| `f13_ex1` | `P1_SUB_CAP_F13_EX` | `1` | `3037950627545088` | `32.053800` | `214.062514` | `20416002652243836` | `23453953279788923` | `8.000e-07` |

### Table 4.2: Complete Cap-Loss Budget (`5.409e-06 << 8.000e-05`, `2x` stress `1.082e-05`)
- `P1_SUB_CAP_*` (7 counters): `1.813e-06`
- `P1_CAP_F14`: `11,963,451,437,195,778,048` (`316,659,348,799,488 + 11,963,134,777,846,978,560`); **stopping rule under `M-IND`** (`0.576480` of exact `M-IND` window mean `2.075259e19`, relative sd `2.2e-10`, `P(flow < cap) <= 2.7e-19` Cantelli; window ends at cap or first retained core, full window charged either way; old 44.2-sigma text removed; `rho_chain_eff >= 0.50` holds under `M-IND` as window flow `>= 0.5 x nominal`; final `2^-23` factor is model-declared under `M-IND`).
- `P1_CAP_EQ12`: `1,173,187,702,930,014,208` (`20,266,198,323,167,232 + 2^60`), `expo=83.4`, tail `5.986e-37`
- `P1_CAP_R11` (`R10..F7` non-binding): `234,187,180,623,265,792` (`162,129,586,585,337,856 + 2^56`), Markov `2.885e-06`
- Host/child caps `P1_OUT_CAP_HOST/R12`: `4.806e-07`
- Phase-2 `M_max=24` Charged-Spill Caps (ZERO drop-on-cap; variance-only Cantelli_M & Bernstein_M): `CHK10=108,000,000,000` (`Cant_M=1.022e-07`, `Bern_M=2^-6,949,837`), `CHK18=14,500,000,000` (`Cant_M=1.185e-07`, `Bern_M=2^-5,840,807`), `W7=1,280,000,000` (`16x`, `Cant_M=4.970e-10`, `Bern_M=2^-104,413,666`), `F67=12,582,912` (`16x`, `Cant_M=9.073e-09`, `Bern_M=2^-1,113,420`); `p2_spill_rerun_reserve = 1,893,447,849` g/macro (`chk10=8,382,967, chk18=17,010,021, w7=11,526,060, f67=1,856,528,801`).
- Note: archival census JSON header field `f15_words=524288` is an older header field; measured `B21_16` census spans all `2,097,152` `W[16]` words (`n_outers=31,457,286`, `quad=639.01`, `pairA=480.11`, `f_full32=57`).

## 5. `25b-CG` Floating-`W[17]` 288-Core `DEN = 2^37` Panel & `H4` Transfer Law
- **Archival 288-Core `DEN=2^37` `05FE+0x0137be70+t7=0x02088100` Panel (`jsonl_sha=8dfefa74e4add01ee218f07bd928b7db294f15ac42b1ba2b008da55d38cb99b0`, `raw_sha=40e8c55bce26fe8b8aa676d23314e3d32ea17776cc9092cad4aba02727e2d86d`):** `147,438` floating 42R hits, `R_mean = 11.855590` (`+3.567496` b), `F_27|42R = 18466/147438 = 0.125246`, `anova_F = 3.338102`, `tost90_b = 0.039038`. **99.0% LCBs (`M_max=24`, `lam=24.0`, `BTR=0.025`, `-8e-5`):** `p_os99_288 = 0.431600`, `p_os99_strat = 0.415000`, `p_eb99_bg1 = 0.434893`, `coh_min_p_os99 = 0.418013`, cohorts `[0.419418, 0.421901, 0.418013]`.
- **Phase-1 `2^45` H4 Transfer Bound:** Base `113.161948 b/outer` PLUS FULL `+1.000000 b` (`rho_chain_eff >= 0.50`) = **`114.161948 b/outer`**.

### Table 5.1A: Phase-1 H4 Sensitivity (Single Row Matching `P1_G_WIN`)
|Scenario|`Delta_P1`|`rho_chain_eff`|Fixed `lam`|`p_os99_288`|`p_eb99_bg1`|`time_log2`|
|---|---:|---:|---:|---:|---:|---:|
|Submitted floor rho=0.50 (+1.0000 b)|`+1.0000 b`|`0.5000`|`24.0`|`0.431600`|`0.434893`|`124.257866010980`|
- **Zero-Ordinal Phase-0 Witness Constants:** `W18_REF = 0x2d227d7b`, `RING_CA = 0x915c75f7`, `RING_CE = 0x783557bf`, `W17_L = 0xd5fcfac6`, `W16 = 0x020a1555`, `W15 = 0x4557d4db`, `W14 = 0x78ce0004`, `IMG13=-(ds0+DW13)={0xffdfd000,0xffe05000}` iff `ds0(w14,0x0137be70)={0x00406000,0x003fe000}` (`256+256=512`), `F6_LIN12` (`F7_min=68,173,824`), `F6=38,912`.

## Exact exhibited C99 source
File: `r42_05fe_0137_v16.c` (`277,395` B, SHA-256 `f800fd77de4db426b11085d6112f714d0f813e517993049cfdf3c29342f0cf4c`).
```c
/*r42_05fe_0137_v19x.c:Freestanding SHA-256 R=42 v19x(05FE+0x0137be70+t7=0x02088100+dynamic dw11_k P1+P2+B21_16 2^45+compact reg-only solve_rch_s0_exact DP+carry-packed lo10/hi8/hi14+charged-spill 16x W7/F67 caps [0 drop-on-cap]+M_max=24+Zero-Ordinal Preproc+RFC 9861 TurboSHAKE128)*/
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint16_t u16;
static u32 g_pp_ht_k[32768];
static u16 g_pp_ht_c[32768];
static u32 g_pp_ht_ab[32768];
static u32 g_pp_x3_k[512];
static u16 g_pp_x3_v[512];
static u32 g_pp_y3_k[256];
static u16 g_pp_y3_v[256];
static u32 g_pp_x3[256];
static u32 g_pp_y3[128];
static u32 g_pp_img[8];
static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;
static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;
static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;
static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;
static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;
static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;
static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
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
#define R42_W6_WIT g_pp_wf_wit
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
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;
static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;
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
#define P1_CS_INIT_V3 0x00003000u
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 70368744177664ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 17179869184ULL
#endif
#define P1_SUB_CAP_Q_HI 27085426083135932ULL
#define P1_SUB_CAP_P17_HI 20393622010317680ULL
#define P1_SUB_CAP_P18_HI 60415535510629728ULL
#define P1_SUB_CAP_EX1_HI 52953808015321816ULL
#define P1_SUB_CAP_EQ17 10207762950806402ULL
#define P1_SUB_CAP_F13_P 42131857528399712ULL
#define P1_SUB_CAP_F13_EX 20416002652243836ULL
#define P1_CAP_F14 11963451437195778048ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 1173187702930014208ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 234187180623265792ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 234187180623265792ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 234187180623265792ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 1873497444986126336ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 14987979559889010688ULL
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
#define R42_WIN_DRAWS 65536u
#define R42_K_MACRO 262144u
#define R42_MAX_CORES 24u
#define R42_CORE_BANK 24u
#ifndef R42_CAP_CHK10_MACRO
#define R42_CAP_CHK10_MACRO 108000000000ULL
#endif
#ifndef R42_CAP_CHK18_MACRO
#define R42_CAP_CHK18_MACRO 14500000000ULL
#endif
#define R42_CAP_W7_MACRO 1280000000u
#define R42_CAP_F67_MACRO 12582912u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 32768u
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0000000bef0fc703ULL
#define R42_G_MACRO_HI 0x0000000002f2f1a7ULL
#define R42_G_MACRO_LO 0x6b376a0000000000ULL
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
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
typedef struct{
u32 AL10,AR10,AL9,AR9,AL8,AR8;
u32 EL13,ER13,EL12,ER12;
u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;
u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;
u32 EL11_b,ER11_b;
u32 w15,w16,w14;
u32 t4;
}f14_surv_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;
typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");
static f14_surv_t g_surv_f14;
static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;
static u32 g_p1_win_done=0u;
static u32 g_p1_dw11=0u;
static w256_u64_t g_c_KEY[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_C7B[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_MF[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_VF[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_DW7[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_C6B[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_CGIV[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_M54B[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_M54X[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_CH54B[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_CH54X[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_0[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_1[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_2[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_3[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_4[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_5[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_6[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S6_7[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_W16[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_10[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_0[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_1[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_2[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_3[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_4[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_5[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_6[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L17_7[R42_CORE_BANK] __attribute__((aligned(32)));
static u32 g_ncores=0u;
static u32 g_p2_live_0,g_p2_live_1,g_p2_live_2,g_p2_live_3;
static w256_u32_t g_r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));
static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));
static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));
static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));
static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));
static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));
static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));
static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));
static u32 g_macro_n_w7=0u,g_macro_n_f67=0u,g_macro_n_g1=0u,g_macro_spill_any=0u;
static u64 g_macro_n_chk10=0ULL,g_macro_n_chk18=0ULL;
static u32 g_macro_w7_open=0u;
u8 g_r42_out_m0[128];
u8 g_r42_out_m1[128];
u32 g_r42_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 rr32_1(u32 x){return(x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rl32_1(u32 x){return(x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return g^(e&(f^g));}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;
x32=((idx>>4u)&1u)?(x32>>16u):x32;
x32=((idx>>3u)&1u)?(x32>>8u):x32;
x32=((idx>>2u)&1u)?(x32>>4u):x32;
x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;
u32 t2=S0(*a)+MAJ(*a,*b,*c);
*h=*g;*g=*f;*f=*e;*e=*d+t1;
*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
typedef struct{u32 w[8];}state8_t;
typedef struct{u32 w[16];}blk16_t;
static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;
static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;
static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;
static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20;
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
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){
u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;
u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;
u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;
u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;
u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;
_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;
_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;
TS_RHO_PI_CHI(0x000000008000808BULL);
TS_RND(0x800000000000008BULL);
TS_RND(0x8000000000008089ULL);
TS_RND(0x8000000000008003ULL);
TS_RND(0x8000000000008002ULL);
TS_RND(0x8000000000000080ULL);
TS_RND(0x000000000000800AULL);
TS_RND(0x800000008000000AULL);
TS_RND(0x8000000080008081ULL);
TS_RND(0x8000000000008080ULL);
TS_RND(0x0000000080000001ULL);
TS_RND(0x8000000080008008ULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;
g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;
g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;
}
LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);
g_rng_root_2=(u64)c4|((u64)c5<<32u);
g_rng_root_3=(u64)c6|((u64)c7<<32u);
}
LOCAL_NOINLINE void turboshake128_block_1344(void){
u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;
u64 n0=c0+1ULL;
u64 z0=(u64)(n0==0ULL);
u64 n1=c1+z0;
u64 z1=z0&(u64)(n1==0ULL);
u64 n2=c2+z1;
u64 z2=z1&(u64)(n2==0ULL);
u64 n3=c3+z2;
g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);
}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv,blk16_t blk){
u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];
u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];
u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];
u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];
u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R42_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;
R42_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R42_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);
R42_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R42_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);
R42_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R42_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);
R42_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R42_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R42_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R42_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);
R42_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R42_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);
R42_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R42_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);
R42_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R42_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);
R42_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R42_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R42_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R42_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);
R42_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R42_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);
R42_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R42_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);
R42_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R42_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
#undef R42_CSTEP
state8_t out;
out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);
dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);
}
typedef struct{
u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;
u32 bA7L,bA7R,a109xL,a109xR;
u32 AL9,AR9,EL13,ER13,rhs15;
}r42v5g_outer_t;
typedef struct{
u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;
u32 CA1,CA2,CE1,CE2;
u32 rhs;
}lsbeq_t;
typedef struct{
u32 a1_mb,a1_mx,a2_mb,a2_mx;
u32 e1_cb,e1_ce,e2_cb,e2_ce;
u32 ca1,ca2,ce1,ce2,rhs;
u64 cur;
}bw_stream_t;
typedef struct{u32 ok,w,cap_hit;}root1_t;
typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;
typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;
typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}
ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}
ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}
ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}
ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w,u32 br){return(w^(br<<0u));}
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w,u32 br){return((((w^(br<<0u))^(br<<2u))^(br<<4u))^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w,u32 br){return(w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w,u32 br){return(w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w,u32 br){return(w^(br<<2u));}
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w,u32 br){return(w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w,u32 br){return(w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w,u32 br){return(w^(br<<5u));}
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w,u32 br){return(w^(br<<6u));}
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w,u32 br){return((((w^(br<<6u))^(br<<12u))^(br<<16u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w,u32 br){return(w^(br<<7u));}
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w,u32 br){return(((w^(br<<8u))^(br<<20u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w,u32 br){return(w^(br<<9u));}
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w,u32 br){return((((w^(br<<10u))^(br<<25u))^(br<<27u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w,u32 br){return((((w^(br<<10u))^(br<<14u))^(br<<19u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w,u32 br){return(w^(br<<11u));}
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w,u32 br){return((w^(br<<12u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w,u32 br){return(w^(br<<13u));}
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w,u32 br){return((w^(br<<13u))^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w,u32 br){return(w^(br<<16u));}
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w,u32 br){return(w^(br<<17u));}
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w,u32 br){return(w^(br<<18u));}
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w,u32 br){return(w^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w,u32 br){return(w^(br<<22u));}
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w,u32 br){return((w^(br<<24u))^(br<<26u));}
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w,u32 br){return((w^(br<<27u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w,u32 br){return(w^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w,u32 br){return(w^(br<<30u));}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;
static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;
static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;
static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;
static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^0x80000200u;}
ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^0x42110048u;}
ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q){return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd){return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}
ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}
ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}
ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
ALWAYS_INLINE u32 bool_snap0_0_00200015(u32 w){return((w>>0u)&1u)?(w^0x00200015u):w;}
ALWAYS_INLINE u32 bool_snap0_0_10020001(u32 w){return((w>>0u)&1u)?(w^0x10020001u):w;}
ALWAYS_INLINE u32 bool_snap0_0_10200001(u32 w){return((w>>0u)&1u)?(w^0x10200001u):w;}
ALWAYS_INLINE u32 bool_snap0_1_00000002(u32 w){return((w>>1u)&1u)?(w^0x00000002u):w;}
ALWAYS_INLINE u32 bool_snap0_1_20200102(u32 w){return((w>>1u)&1u)?(w^0x20200102u):w;}
ALWAYS_INLINE u32 bool_snap0_2_00000004(u32 w){return((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 bool_snap0_2_44000004(u32 w){return((w>>2u)&1u)?(w^0x44000004u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00000008(u32 w){return((w>>3u)&1u)?(w^0x00000008u):w;}
ALWAYS_INLINE u32 bool_snap0_4_00000010(u32 w){return((w>>4u)&1u)?(w^0x00000010u):w;}
ALWAYS_INLINE u32 bool_snap0_5_00000020(u32 w){return((w>>5u)&1u)?(w^0x00000020u):w;}
ALWAYS_INLINE u32 bool_snap0_5_44008020(u32 w){return((w>>5u)&1u)?(w^0x44008020u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00000040(u32 w){return((w>>6u)&1u)?(w^0x00000040u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00811040(u32 w){return((w>>6u)&1u)?(w^0x00811040u):w;}
ALWAYS_INLINE u32 bool_snap0_7_00000080(u32 w){return((w>>7u)&1u)?(w^0x00000080u):w;}
ALWAYS_INLINE u32 bool_snap0_8_20000100(u32 w){return((w>>8u)&1u)?(w^0x20000100u):w;}
ALWAYS_INLINE u32 bool_snap0_8_20100100(u32 w){return((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 bool_snap0_9_00000200(u32 w){return((w>>9u)&1u)?(w^0x00000200u):w;}
ALWAYS_INLINE u32 bool_snap0_10_80084400(u32 w){return((w>>10u)&1u)?(w^0x80084400u):w;}
ALWAYS_INLINE u32 bool_snap0_11_00000800(u32 w){return((w>>11u)&1u)?(w^0x00000800u):w;}
ALWAYS_INLINE u32 bool_snap0_12_00001000(u32 w){return((w>>12u)&1u)?(w^0x00001000u):w;}
ALWAYS_INLINE u32 bool_snap0_12_00011000(u32 w){return((w>>12u)&1u)?(w^0x00011000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_00002000(u32 w){return((w>>13u)&1u)?(w^0x00002000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_10002000(u32 w){return((w>>13u)&1u)?(w^0x10002000u):w;}
ALWAYS_INLINE u32 bool_snap0_14_00004000(u32 w){return((w>>14u)&1u)?(w^0x00004000u):w;}
ALWAYS_INLINE u32 bool_snap0_15_00008000(u32 w){return((w>>15u)&1u)?(w^0x00008000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_00010000(u32 w){return((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00040000(u32 w){return((w>>18u)&1u)?(w^0x00040000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00240000(u32 w){return((w>>18u)&1u)?(w^0x00240000u):w;}
ALWAYS_INLINE u32 bool_snap0_19_00080000(u32 w){return((w>>19u)&1u)?(w^0x00080000u):w;}
ALWAYS_INLINE u32 bool_snap0_20_00100000(u32 w){return((w>>20u)&1u)?(w^0x00100000u):w;}
ALWAYS_INLINE u32 bool_snap0_20_88100000(u32 w){return((w>>20u)&1u)?(w^0x88100000u):w;}
ALWAYS_INLINE u32 bool_snap0_22_00400000(u32 w){return((w>>22u)&1u)?(w^0x00400000u):w;}
ALWAYS_INLINE u32 bool_snap0_23_00800000(u32 w){return((w>>23u)&1u)?(w^0x00800000u):w;}
ALWAYS_INLINE u32 bool_snap0_24_01000000(u32 w){return((w>>24u)&1u)?(w^0x01000000u):w;}
ALWAYS_INLINE u32 bool_snap0_26_04000000(u32 w){return((w>>26u)&1u)?(w^0x04000000u):w;}
ALWAYS_INLINE u32 bool_snap0_27_08000000(u32 w){return((w>>27u)&1u)?(w^0x08000000u):w;}
ALWAYS_INLINE u32 bool_snap0_30_40000000(u32 w){return((w>>30u)&1u)?(w^0x40000000u):w;}
ALWAYS_INLINE u32 bool_snap0_31_80000000(u32 w){return((w>>31u)&1u)?(w^0x80000000u):w;}
ALWAYS_INLINE u32 bool_tog_00000002(u32 w){return w^0x00000002u;}
ALWAYS_INLINE u32 bool_tog_00000004(u32 w){return w^0x00000004u;}
ALWAYS_INLINE u32 bool_tog_00000008(u32 w){return w^0x00000008u;}
ALWAYS_INLINE u32 bool_tog_00000010(u32 w){return w^0x00000010u;}
ALWAYS_INLINE u32 bool_tog_00000020(u32 w){return w^0x00000020u;}
ALWAYS_INLINE u32 bool_tog_00000040(u32 w){return w^0x00000040u;}
ALWAYS_INLINE u32 bool_tog_00000080(u32 w){return w^0x00000080u;}
ALWAYS_INLINE u32 bool_tog_00000200(u32 w){return w^0x00000200u;}
ALWAYS_INLINE u32 bool_tog_00000800(u32 w){return w^0x00000800u;}
ALWAYS_INLINE u32 bool_tog_00001000(u32 w){return w^0x00001000u;}
ALWAYS_INLINE u32 bool_tog_00002000(u32 w){return w^0x00002000u;}
ALWAYS_INLINE u32 bool_tog_00004000(u32 w){return w^0x00004000u;}
ALWAYS_INLINE u32 bool_tog_00008000(u32 w){return w^0x00008000u;}
ALWAYS_INLINE u32 bool_tog_00010000(u32 w){return w^0x00010000u;}
ALWAYS_INLINE u32 bool_tog_00011000(u32 w){return w^0x00011000u;}
ALWAYS_INLINE u32 bool_tog_00040000(u32 w){return w^0x00040000u;}
ALWAYS_INLINE u32 bool_tog_00080000(u32 w){return w^0x00080000u;}
ALWAYS_INLINE u32 bool_tog_00100000(u32 w){return w^0x00100000u;}
ALWAYS_INLINE u32 bool_tog_00200015(u32 w){return w^0x00200015u;}
ALWAYS_INLINE u32 bool_tog_00240000(u32 w){return w^0x00240000u;}
ALWAYS_INLINE u32 bool_tog_00400000(u32 w){return w^0x00400000u;}
ALWAYS_INLINE u32 bool_tog_00800000(u32 w){return w^0x00800000u;}
ALWAYS_INLINE u32 bool_tog_00811040(u32 w){return w^0x00811040u;}
ALWAYS_INLINE u32 bool_tog_01000000(u32 w){return w^0x01000000u;}
ALWAYS_INLINE u32 bool_tog_04000000(u32 w){return w^0x04000000u;}
ALWAYS_INLINE u32 bool_tog_08000000(u32 w){return w^0x08000000u;}
ALWAYS_INLINE u32 bool_tog_10002000(u32 w){return w^0x10002000u;}
ALWAYS_INLINE u32 bool_tog_10020001(u32 w){return w^0x10020001u;}
ALWAYS_INLINE u32 bool_tog_10200001(u32 w){return w^0x10200001u;}
ALWAYS_INLINE u32 bool_tog_20000100(u32 w){return w^0x20000100u;}
ALWAYS_INLINE u32 bool_tog_20100100(u32 w){return w^0x20100100u;}
ALWAYS_INLINE u32 bool_tog_20200102(u32 w){return w^0x20200102u;}
ALWAYS_INLINE u32 bool_tog_40000000(u32 w){return w^0x40000000u;}
ALWAYS_INLINE u32 bool_tog_44000004(u32 w){return w^0x44000004u;}
ALWAYS_INLINE u32 bool_tog_44008020(u32 w){return w^0x44008020u;}
ALWAYS_INLINE u32 bool_tog_80000000(u32 w){return w^0x80000000u;}
ALWAYS_INLINE u32 bool_tog_80084400(u32 w){return w^0x80084400u;}
ALWAYS_INLINE u32 bool_tog_88100000(u32 w){return w^0x88100000u;}
ALWAYS_INLINE u32 bool_pre16_chk_4(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>4u)&1u,x0=((o.cEL12>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>4u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>4u)&1u)&eL,aeR=((o.ne14R>>4u)&1u)&eR;
u32 x4=((o.EL11_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>4u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>4u)&1u)&aL,xaR=((o.a109xR>>4u)&1u)&aR;
u32 ar9=(o.AR9>>4u)&1u,al9=(o.AL9>>4u)&1u,er13=(o.ER13>>4u)&1u,el13=(o.EL13>>4u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_14(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>14u)&1u,x0=((o.cEL12>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>14u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>14u)&1u)&eL,aeR=((o.ne14R>>14u)&1u)&eR;
u32 x4=((o.EL11_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>14u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>14u)&1u)&aL,xaR=((o.a109xR>>14u)&1u)&aR;
u32 ar9=(o.AR9>>14u)&1u,al9=(o.AL9>>14u)&1u,er13=(o.ER13>>14u)&1u,el13=(o.EL13>>14u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_16(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>16u)&1u,x0=((o.cEL12>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>16u)&1u)&eL,aeR=((o.ne14R>>16u)&1u)&eR;
u32 x4=((o.EL11_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>16u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>16u)&1u)&aL,xaR=((o.a109xR>>16u)&1u)&aR;
u32 ar9=(o.AR9>>16u)&1u,al9=(o.AL9>>16u)&1u,er13=(o.ER13>>16u)&1u,el13=(o.EL13>>16u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_17(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>17u)&1u,x0=((o.cEL12>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>17u)&1u)&eL,aeR=((o.ne14R>>17u)&1u)&eR;
u32 x4=((o.EL11_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>17u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>17u)&1u)&aL,xaR=((o.a109xR>>17u)&1u)&aR;
u32 ar9=(o.AR9>>17u)&1u,al9=(o.AL9>>17u)&1u,er13=(o.ER13>>17u)&1u,el13=(o.EL13>>17u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_21(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>21u)&1u,x0=((o.cEL12>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>21u)&1u)&eL,aeR=((o.ne14R>>21u)&1u)&eR;
u32 x4=((o.EL11_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>21u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>21u)&1u)&aL,xaR=((o.a109xR>>21u)&1u)&aR;
u32 ar9=(o.AR9>>21u)&1u,al9=(o.AL9>>21u)&1u,er13=(o.ER13>>21u)&1u,el13=(o.EL13>>21u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_23(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>23u)&1u,x0=((o.cEL12>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>23u)&1u)&eL,aeR=((o.ne14R>>23u)&1u)&eR;
u32 x4=((o.EL11_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>23u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>23u)&1u)&aL,xaR=((o.a109xR>>23u)&1u)&aR;
u32 ar9=(o.AR9>>23u)&1u,al9=(o.AL9>>23u)&1u,er13=(o.ER13>>23u)&1u,el13=(o.EL13>>23u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_25(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>25u)&1u,x0=((o.cEL12>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>25u)&1u)&eL,aeR=((o.ne14R>>25u)&1u)&eR;
u32 x4=((o.EL11_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>25u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>25u)&1u)&aL,xaR=((o.a109xR>>25u)&1u)&aR;
u32 ar9=(o.AR9>>25u)&1u,al9=(o.AL9>>25u)&1u,er13=(o.ER13>>25u)&1u,el13=(o.EL13>>25u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_27(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>27u)&1u,x0=((o.cEL12>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>27u)&1u)&eL,aeR=((o.ne14R>>27u)&1u)&eR;
u32 x4=((o.EL11_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>27u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>27u)&1u)&aL,xaR=((o.a109xR>>27u)&1u)&aR;
u32 ar9=(o.AR9>>27u)&1u,al9=(o.AL9>>27u)&1u,er13=(o.ER13>>27u)&1u,el13=(o.EL13>>27u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_28(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>28u)&1u,x0=((o.cEL12>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>28u)&1u)&eL,aeR=((o.ne14R>>28u)&1u)&eR;
u32 x4=((o.EL11_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>28u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>28u)&1u)&aL,xaR=((o.a109xR>>28u)&1u)&aR;
u32 ar9=(o.AR9>>28u)&1u,al9=(o.AL9>>28u)&1u,er13=(o.ER13>>28u)&1u,el13=(o.EL13>>28u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_29(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>29u)&1u,x0=((o.cEL12>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>29u)&1u)&eL,aeR=((o.ne14R>>29u)&1u)&eR;
u32 x4=((o.EL11_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>29u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>29u)&1u)&aL,xaR=((o.a109xR>>29u)&1u)&aR;
u32 ar9=(o.AR9>>29u)&1u,al9=(o.AL9>>29u)&1u,er13=(o.ER13>>29u)&1u,el13=(o.EL13>>29u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_31(r42v5g_outer_t o,u32 cs,u32 w16){
u32 u=(w16>>31u)&1u,x0=((o.cEL12>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne14L>>31u)&1u)&eL,aeR=((o.ne14R>>31u)&1u)&eR;
u32 x4=((o.EL11_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>31u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a109xL>>31u)&1u)&aL,xaR=((o.a109xR>>31u)&1u)&aR;
u32 ar9=(o.AR9>>31u)&1u,al9=(o.AL9>>31u)&1u,er13=(o.ER13>>31u)&1u,el13=(o.EL13>>31u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&aR)<<6u)|((ar9^aR)<<7u)|((al9&aL)<<8u)|((al9^aL)<<9u)|((er13&eR)<<10u)|((el13&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_0(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>0u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>0u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>0u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>0u)&1u,nR=(o.ne14R>>0u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>0u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>0u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>0u)&1u,axR=(o.a109xR>>0u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>0u)&1u,al9=(o.AL9>>0u)&1u,er13=(o.ER13>>0u)&1u,el13=(o.EL13>>0u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_1(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>1u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>1u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>1u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>1u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>1u)&1u,nR=(o.ne14R>>1u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>1u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>1u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>1u)&1u,axR=(o.a109xR>>1u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>1u)&1u,al9=(o.AL9>>1u)&1u,er13=(o.ER13>>1u)&1u,el13=(o.EL13>>1u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_2(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>2u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>2u)&1u,nR=(o.ne14R>>2u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>2u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>2u)&1u,axR=(o.a109xR>>2u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>2u)&1u,al9=(o.AL9>>2u)&1u,er13=(o.ER13>>2u)&1u,el13=(o.EL13>>2u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_3(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>3u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>3u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>3u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>3u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>3u)&1u,nR=(o.ne14R>>3u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>3u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>3u)&1u,axR=(o.a109xR>>3u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>3u)&1u,al9=(o.AL9>>3u)&1u,er13=(o.ER13>>3u)&1u,el13=(o.EL13>>3u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_5(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>5u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>5u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>5u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>5u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>5u)&1u,nR=(o.ne14R>>5u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>5u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>5u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>5u)&1u,axR=(o.a109xR>>5u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>5u)&1u,al9=(o.AL9>>5u)&1u,er13=(o.ER13>>5u)&1u,el13=(o.EL13>>5u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_6(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>6u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>6u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>6u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>6u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>6u)&1u,nR=(o.ne14R>>6u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>6u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>6u)&1u,axR=(o.a109xR>>6u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>6u)&1u,al9=(o.AL9>>6u)&1u,er13=(o.ER13>>6u)&1u,el13=(o.EL13>>6u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_7(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>7u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>7u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>7u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>7u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>7u)&1u,nR=(o.ne14R>>7u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>7u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>7u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>7u)&1u,axR=(o.a109xR>>7u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>7u)&1u,al9=(o.AL9>>7u)&1u,er13=(o.ER13>>7u)&1u,el13=(o.EL13>>7u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_8(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>8u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>8u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>8u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>8u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>8u)&1u,nR=(o.ne14R>>8u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>8u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>8u)&1u,axR=(o.a109xR>>8u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>8u)&1u,al9=(o.AL9>>8u)&1u,er13=(o.ER13>>8u)&1u,el13=(o.EL13>>8u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_9(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>9u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>9u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>9u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>9u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>9u)&1u,nR=(o.ne14R>>9u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>9u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>9u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>9u)&1u,axR=(o.a109xR>>9u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>9u)&1u,al9=(o.AL9>>9u)&1u,er13=(o.ER13>>9u)&1u,el13=(o.EL13>>9u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_10(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>10u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>10u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>10u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>10u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>10u)&1u,nR=(o.ne14R>>10u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>10u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>10u)&1u,axR=(o.a109xR>>10u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>10u)&1u,al9=(o.AL9>>10u)&1u,er13=(o.ER13>>10u)&1u,el13=(o.EL13>>10u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_11(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>11u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>11u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>11u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>11u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>11u)&1u,nR=(o.ne14R>>11u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>11u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>11u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>11u)&1u,axR=(o.a109xR>>11u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>11u)&1u,al9=(o.AL9>>11u)&1u,er13=(o.ER13>>11u)&1u,el13=(o.EL13>>11u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_12(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>12u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>12u)&1u,nR=(o.ne14R>>12u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>12u)&1u,axR=(o.a109xR>>12u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>12u)&1u,al9=(o.AL9>>12u)&1u,er13=(o.ER13>>12u)&1u,el13=(o.EL13>>12u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_13(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>13u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>13u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>13u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>13u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>13u)&1u,nR=(o.ne14R>>13u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>13u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>13u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>13u)&1u,axR=(o.a109xR>>13u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>13u)&1u,al9=(o.AL9>>13u)&1u,er13=(o.ER13>>13u)&1u,el13=(o.EL13>>13u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_15(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>15u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>15u)&1u,nR=(o.ne14R>>15u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>15u)&1u,axR=(o.a109xR>>15u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>15u)&1u,al9=(o.AL9>>15u)&1u,er13=(o.ER13>>15u)&1u,el13=(o.EL13>>15u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_18(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>18u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>18u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>18u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>18u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>18u)&1u,nR=(o.ne14R>>18u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>18u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>18u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>18u)&1u,axR=(o.a109xR>>18u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>18u)&1u,al9=(o.AL9>>18u)&1u,er13=(o.ER13>>18u)&1u,el13=(o.EL13>>18u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_19(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>19u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>19u)&1u,nR=(o.ne14R>>19u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>19u)&1u,axR=(o.a109xR>>19u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>19u)&1u,al9=(o.AL9>>19u)&1u,er13=(o.ER13>>19u)&1u,el13=(o.EL13>>19u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_20(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>20u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>20u)&1u,nR=(o.ne14R>>20u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>20u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>20u)&1u,axR=(o.a109xR>>20u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>20u)&1u,al9=(o.AL9>>20u)&1u,er13=(o.ER13>>20u)&1u,el13=(o.EL13>>20u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_22(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>22u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>22u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>22u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>22u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>22u)&1u,nR=(o.ne14R>>22u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>22u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>22u)&1u,axR=(o.a109xR>>22u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>22u)&1u,al9=(o.AL9>>22u)&1u,er13=(o.ER13>>22u)&1u,el13=(o.EL13>>22u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_24(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>24u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>24u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>24u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>24u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>24u)&1u,nR=(o.ne14R>>24u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>24u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>24u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>24u)&1u,axR=(o.a109xR>>24u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>24u)&1u,al9=(o.AL9>>24u)&1u,er13=(o.ER13>>24u)&1u,el13=(o.EL13>>24u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_26(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>26u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>26u)&1u,nR=(o.ne14R>>26u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>26u)&1u,axR=(o.a109xR>>26u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>26u)&1u,al9=(o.AL9>>26u)&1u,er13=(o.ER13>>26u)&1u,el13=(o.EL13>>26u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre16_chk_dual_30(r42v5g_outer_t o,u32 cs){
u32 x0=((o.cEL12>>30u)&1u)^((cs>>0u)&1u),x1=((o.cER12>>30u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>30u)&1u)^((cs>>2u)&1u),x3=((o.cAR8>>30u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>30u)&1u,nR=(o.ne14R>>30u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>30u)&1u)^((cs>>4u)&1u),x5=((o.EL11_cR>>30u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a109xL>>30u)&1u,axR=(o.a109xR>>30u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar9=(o.AR9>>30u)&1u,al9=(o.AL9>>30u)&1u,er13=(o.ER13>>30u)&1u,el13=(o.EL13>>30u)&1u;
u32 mRx0=ar9^x3,mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_0(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>0u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>0u)&1u)^((o.EL13>>0u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_0(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>0u)&1u,el13=(o.EL13>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_1(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>1u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>1u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>1u)&1u)^((o.EL13>>1u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_1(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>1u)&1u,el13=(o.EL13>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_2(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>2u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>2u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>2u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>2u)&1u)^((o.EL13>>2u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_2(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>2u)&1u,el13=(o.EL13>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_3(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>3u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>3u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>3u)&1u)^((o.EL13>>3u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_3(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>3u)&1u,el13=(o.EL13>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_5(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>5u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>5u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>5u)&1u)^((o.EL13>>5u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_5(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>5u)&1u,el13=(o.EL13>>5u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_6(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>6u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>6u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>6u)&1u)^((o.EL13>>6u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_6(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>6u)&1u,el13=(o.EL13>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_8(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>8u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>8u)&1u)^((o.EL13>>8u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_8(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>8u)&1u,el13=(o.EL13>>8u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_12(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>12u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>12u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>12u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>12u)&1u)^((o.EL13>>12u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_12(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>12u)&1u,el13=(o.EL13>>12u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_13(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>13u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>13u)&1u)^((o.EL13>>13u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_13(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>13u)&1u,el13=(o.EL13>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_qctx_19(r42v5g_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA7L>>19u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>19u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>19u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER13>>19u)&1u)^((o.EL13>>19u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_q_19(r42v5g_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>19u)&1u,el13=(o.EL13>>19u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_7(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>7u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>7u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_7(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_9(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>9u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>9u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_9(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_10(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>10u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>10u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>10u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_10(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>10u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>10u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_11(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>11u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>11u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_11(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_15(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>15u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>15u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>15u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_15(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>15u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_18(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>18u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>18u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_18(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_20(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>20u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>20u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>20u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_20(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>20u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_22(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>22u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>22u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_22(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_24(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>24u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>24u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_24(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_26(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>26u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>26u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>26u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_26(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>26u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_p16ctx_30(r42v5g_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA7L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA7R>>30u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>30u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post15_chk1_p16_30(r42v5g_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_14(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>14u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_17(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>17u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>17u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>17u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>17u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>17u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_21(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>21u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>21u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>21u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>21u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>21u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_25(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>25u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>25u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>25u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>25u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>25u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_28(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>28u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>28u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>28u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>28u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>28u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk1_29(r42v5g_outer_t o,u32 cs,u32 p,u32 w15){
u32 u=(w15>>29u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>29u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>29u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>29u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL13>>29u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs15>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_4(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>4u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>4u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>4u)&1u,el13=(o.EL13>>4u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_16(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>16u)&1u,el13=(o.EL13>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_23(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>23u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>23u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>23u)&1u,el13=(o.EL13>>23u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_27(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>27u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>27u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>27u)&1u,el13=(o.EL13>>27u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_31(r42v5g_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA7L>>31u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA7R>>31u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er13=(o.ER13>>31u)&1u,el13=(o.EL13>>31u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er13^1u)&x7),chL=((p>>11u)&1u)^((el13^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs15>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er13^el13));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_slice1_carry_0(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>0u)&1u,u15=(w15>>0u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>0u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>0u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_1(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>1u)&1u,u15=(w15>>1u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>1u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>1u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>2u)&1u,u15=(w15>>2u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>2u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>2u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_3(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>3u)&1u,u15=(w15>>3u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>3u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>3u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_4(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>4u)&1u,u15=(w15>>4u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>4u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>4u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>5u)&1u,u15=(w15>>5u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>5u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>5u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_6(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>6u)&1u,u15=(w15>>6u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>6u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>6u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_7(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>7u)&1u,u15=(w15>>7u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>7u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>7u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>8u)&1u,u15=(w15>>8u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>8u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>8u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_9(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>9u)&1u,u15=(w15>>9u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>9u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>9u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_10(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>10u)&1u,u15=(w15>>10u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>10u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>10u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>11u)&1u,u15=(w15>>11u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>11u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>11u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_12(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>12u)&1u,u15=(w15>>12u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>12u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>12u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_13(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>13u)&1u,u15=(w15>>13u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>13u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>13u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>14u)&1u,u15=(w15>>14u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>14u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>14u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_15(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>15u)&1u,u15=(w15>>15u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>15u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>15u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_16(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>16u)&1u,u15=(w15>>16u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>16u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>16u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>17u)&1u,u15=(w15>>17u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>17u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>17u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_18(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>18u)&1u,u15=(w15>>18u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>18u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>18u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_19(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>19u)&1u,u15=(w15>>19u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>19u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>19u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>20u)&1u,u15=(w15>>20u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>20u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>20u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_21(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>21u)&1u,u15=(w15>>21u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>21u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>21u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_22(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>22u)&1u,u15=(w15>>22u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>22u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>22u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>23u)&1u,u15=(w15>>23u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>23u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>23u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_24(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>24u)&1u,u15=(w15>>24u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>24u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>24u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_25(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>25u)&1u,u15=(w15>>25u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>25u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>25u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>26u)&1u,u15=(w15>>26u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>26u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>26u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_27(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>27u)&1u,u15=(w15>>27u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>27u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>27u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_28(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>28u)&1u,u15=(w15>>28u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>28u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>28u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>29u)&1u,u15=(w15>>29u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>29u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>29u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_30(r42v5g_outer_t o,u32 cm,u32 cx,u32 w15,u32 w16){
u32 u16=(w16>>30u)&1u,u15=(w15>>30u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>30u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>30u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>0u)&1u)^b0,x1=((g_f14_ca2>>0u)&1u)^b1,x2=((g_f14_ce1>>0u)&1u)^b2,x3=((g_f14_ce2>>0u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>0u)&1u)^(((g_f14_mar_x>>0u)&1u)&d0),mL=((g_f14_mal_b>>0u)&1u)^(((g_f14_mal_x>>0u)&1u)&d1);
u32 cR=((g_f14_cer_b>>0u)&1u)^(((g_f14_cer_e>>0u)&1u)&d2),cL=((g_f14_cel_b>>0u)&1u)^(((g_f14_cel_e>>0u)&1u)&d3);
u32 rh=((g_f14_rhs14>>0u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){return bool_f13_step_0(st,(cw>>0u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>1u)&1u)^b0,x1=((g_f14_ca2>>1u)&1u)^b1,x2=((g_f14_ce1>>1u)&1u)^b2,x3=((g_f14_ce2>>1u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>1u)&1u)^(((g_f14_mar_x>>1u)&1u)&d0),mL=((g_f14_mal_b>>1u)&1u)^(((g_f14_mal_x>>1u)&1u)&d1);
u32 cR=((g_f14_cer_b>>1u)&1u)^(((g_f14_cer_e>>1u)&1u)&d2),cL=((g_f14_cel_b>>1u)&1u)^(((g_f14_cel_e>>1u)&1u)&d3);
u32 rh=((g_f14_rhs14>>1u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){return bool_f13_step_1(st,(cw>>1u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>2u)&1u)^b0,x1=((g_f14_ca2>>2u)&1u)^b1,x2=((g_f14_ce1>>2u)&1u)^b2,x3=((g_f14_ce2>>2u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>2u)&1u)^(((g_f14_mar_x>>2u)&1u)&d0),mL=((g_f14_mal_b>>2u)&1u)^(((g_f14_mal_x>>2u)&1u)&d1);
u32 cR=((g_f14_cer_b>>2u)&1u)^(((g_f14_cer_e>>2u)&1u)&d2),cL=((g_f14_cel_b>>2u)&1u)^(((g_f14_cel_e>>2u)&1u)&d3);
u32 rh=((g_f14_rhs14>>2u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){return bool_f13_step_2(st,(cw>>2u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>3u)&1u)^b0,x1=((g_f14_ca2>>3u)&1u)^b1,x2=((g_f14_ce1>>3u)&1u)^b2,x3=((g_f14_ce2>>3u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>3u)&1u)^(((g_f14_mar_x>>3u)&1u)&d0),mL=((g_f14_mal_b>>3u)&1u)^(((g_f14_mal_x>>3u)&1u)&d1);
u32 cR=((g_f14_cer_b>>3u)&1u)^(((g_f14_cer_e>>3u)&1u)&d2),cL=((g_f14_cel_b>>3u)&1u)^(((g_f14_cel_e>>3u)&1u)&d3);
u32 rh=((g_f14_rhs14>>3u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){return bool_f13_step_3(st,(cw>>3u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>4u)&1u)^b0,x1=((g_f14_ca2>>4u)&1u)^b1,x2=((g_f14_ce1>>4u)&1u)^b2,x3=((g_f14_ce2>>4u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>4u)&1u)^(((g_f14_mar_x>>4u)&1u)&d0),mL=((g_f14_mal_b>>4u)&1u)^(((g_f14_mal_x>>4u)&1u)&d1);
u32 cR=((g_f14_cer_b>>4u)&1u)^(((g_f14_cer_e>>4u)&1u)&d2),cL=((g_f14_cel_b>>4u)&1u)^(((g_f14_cel_e>>4u)&1u)&d3);
u32 rh=((g_f14_rhs14>>4u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){return bool_f13_step_4(st,(cw>>4u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>5u)&1u)^b0,x1=((g_f14_ca2>>5u)&1u)^b1,x2=((g_f14_ce1>>5u)&1u)^b2,x3=((g_f14_ce2>>5u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>5u)&1u)^(((g_f14_mar_x>>5u)&1u)&d0),mL=((g_f14_mal_b>>5u)&1u)^(((g_f14_mal_x>>5u)&1u)&d1);
u32 cR=((g_f14_cer_b>>5u)&1u)^(((g_f14_cer_e>>5u)&1u)&d2),cL=((g_f14_cel_b>>5u)&1u)^(((g_f14_cel_e>>5u)&1u)&d3);
u32 rh=((g_f14_rhs14>>5u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){return bool_f13_step_5(st,(cw>>5u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>6u)&1u)^b0,x1=((g_f14_ca2>>6u)&1u)^b1,x2=((g_f14_ce1>>6u)&1u)^b2,x3=((g_f14_ce2>>6u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>6u)&1u)^(((g_f14_mar_x>>6u)&1u)&d0),mL=((g_f14_mal_b>>6u)&1u)^(((g_f14_mal_x>>6u)&1u)&d1);
u32 cR=((g_f14_cer_b>>6u)&1u)^(((g_f14_cer_e>>6u)&1u)&d2),cL=((g_f14_cel_b>>6u)&1u)^(((g_f14_cel_e>>6u)&1u)&d3);
u32 rh=((g_f14_rhs14>>6u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){return bool_f13_step_6(st,(cw>>6u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>7u)&1u)^b0,x1=((g_f14_ca2>>7u)&1u)^b1,x2=((g_f14_ce1>>7u)&1u)^b2,x3=((g_f14_ce2>>7u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>7u)&1u)^(((g_f14_mar_x>>7u)&1u)&d0),mL=((g_f14_mal_b>>7u)&1u)^(((g_f14_mal_x>>7u)&1u)&d1);
u32 cR=((g_f14_cer_b>>7u)&1u)^(((g_f14_cer_e>>7u)&1u)&d2),cL=((g_f14_cel_b>>7u)&1u)^(((g_f14_cel_e>>7u)&1u)&d3);
u32 rh=((g_f14_rhs14>>7u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){return bool_f13_step_7(st,(cw>>7u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>8u)&1u)^b0,x1=((g_f14_ca2>>8u)&1u)^b1,x2=((g_f14_ce1>>8u)&1u)^b2,x3=((g_f14_ce2>>8u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>8u)&1u)^(((g_f14_mar_x>>8u)&1u)&d0),mL=((g_f14_mal_b>>8u)&1u)^(((g_f14_mal_x>>8u)&1u)&d1);
u32 cR=((g_f14_cer_b>>8u)&1u)^(((g_f14_cer_e>>8u)&1u)&d2),cL=((g_f14_cel_b>>8u)&1u)^(((g_f14_cel_e>>8u)&1u)&d3);
u32 rh=((g_f14_rhs14>>8u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){return bool_f13_step_8(st,(cw>>8u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>9u)&1u)^b0,x1=((g_f14_ca2>>9u)&1u)^b1,x2=((g_f14_ce1>>9u)&1u)^b2,x3=((g_f14_ce2>>9u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>9u)&1u)^(((g_f14_mar_x>>9u)&1u)&d0),mL=((g_f14_mal_b>>9u)&1u)^(((g_f14_mal_x>>9u)&1u)&d1);
u32 cR=((g_f14_cer_b>>9u)&1u)^(((g_f14_cer_e>>9u)&1u)&d2),cL=((g_f14_cel_b>>9u)&1u)^(((g_f14_cel_e>>9u)&1u)&d3);
u32 rh=((g_f14_rhs14>>9u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){return bool_f13_step_9(st,(cw>>9u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>10u)&1u)^b0,x1=((g_f14_ca2>>10u)&1u)^b1,x2=((g_f14_ce1>>10u)&1u)^b2,x3=((g_f14_ce2>>10u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>10u)&1u)^(((g_f14_mar_x>>10u)&1u)&d0),mL=((g_f14_mal_b>>10u)&1u)^(((g_f14_mal_x>>10u)&1u)&d1);
u32 cR=((g_f14_cer_b>>10u)&1u)^(((g_f14_cer_e>>10u)&1u)&d2),cL=((g_f14_cel_b>>10u)&1u)^(((g_f14_cel_e>>10u)&1u)&d3);
u32 rh=((g_f14_rhs14>>10u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){return bool_f13_step_10(st,(cw>>10u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>11u)&1u)^b0,x1=((g_f14_ca2>>11u)&1u)^b1,x2=((g_f14_ce1>>11u)&1u)^b2,x3=((g_f14_ce2>>11u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>11u)&1u)^(((g_f14_mar_x>>11u)&1u)&d0),mL=((g_f14_mal_b>>11u)&1u)^(((g_f14_mal_x>>11u)&1u)&d1);
u32 cR=((g_f14_cer_b>>11u)&1u)^(((g_f14_cer_e>>11u)&1u)&d2),cL=((g_f14_cel_b>>11u)&1u)^(((g_f14_cel_e>>11u)&1u)&d3);
u32 rh=((g_f14_rhs14>>11u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){return bool_f13_step_11(st,(cw>>11u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>12u)&1u)^b0,x1=((g_f14_ca2>>12u)&1u)^b1,x2=((g_f14_ce1>>12u)&1u)^b2,x3=((g_f14_ce2>>12u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>12u)&1u)^(((g_f14_mar_x>>12u)&1u)&d0),mL=((g_f14_mal_b>>12u)&1u)^(((g_f14_mal_x>>12u)&1u)&d1);
u32 cR=((g_f14_cer_b>>12u)&1u)^(((g_f14_cer_e>>12u)&1u)&d2),cL=((g_f14_cel_b>>12u)&1u)^(((g_f14_cel_e>>12u)&1u)&d3);
u32 rh=((g_f14_rhs14>>12u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){return bool_f13_step_12(st,(cw>>12u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>13u)&1u)^b0,x1=((g_f14_ca2>>13u)&1u)^b1,x2=((g_f14_ce1>>13u)&1u)^b2,x3=((g_f14_ce2>>13u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>13u)&1u)^(((g_f14_mar_x>>13u)&1u)&d0),mL=((g_f14_mal_b>>13u)&1u)^(((g_f14_mal_x>>13u)&1u)&d1);
u32 cR=((g_f14_cer_b>>13u)&1u)^(((g_f14_cer_e>>13u)&1u)&d2),cL=((g_f14_cel_b>>13u)&1u)^(((g_f14_cel_e>>13u)&1u)&d3);
u32 rh=((g_f14_rhs14>>13u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){return bool_f13_step_13(st,(cw>>13u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>14u)&1u)^b0,x1=((g_f14_ca2>>14u)&1u)^b1,x2=((g_f14_ce1>>14u)&1u)^b2,x3=((g_f14_ce2>>14u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>14u)&1u)^(((g_f14_mar_x>>14u)&1u)&d0),mL=((g_f14_mal_b>>14u)&1u)^(((g_f14_mal_x>>14u)&1u)&d1);
u32 cR=((g_f14_cer_b>>14u)&1u)^(((g_f14_cer_e>>14u)&1u)&d2),cL=((g_f14_cel_b>>14u)&1u)^(((g_f14_cel_e>>14u)&1u)&d3);
u32 rh=((g_f14_rhs14>>14u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){return bool_f13_step_14(st,(cw>>14u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>15u)&1u)^b0,x1=((g_f14_ca2>>15u)&1u)^b1,x2=((g_f14_ce1>>15u)&1u)^b2,x3=((g_f14_ce2>>15u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>15u)&1u)^(((g_f14_mar_x>>15u)&1u)&d0),mL=((g_f14_mal_b>>15u)&1u)^(((g_f14_mal_x>>15u)&1u)&d1);
u32 cR=((g_f14_cer_b>>15u)&1u)^(((g_f14_cer_e>>15u)&1u)&d2),cL=((g_f14_cel_b>>15u)&1u)^(((g_f14_cel_e>>15u)&1u)&d3);
u32 rh=((g_f14_rhs14>>15u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){return bool_f13_step_15(st,(cw>>15u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>16u)&1u)^b0,x1=((g_f14_ca2>>16u)&1u)^b1,x2=((g_f14_ce1>>16u)&1u)^b2,x3=((g_f14_ce2>>16u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>16u)&1u)^(((g_f14_mar_x>>16u)&1u)&d0),mL=((g_f14_mal_b>>16u)&1u)^(((g_f14_mal_x>>16u)&1u)&d1);
u32 cR=((g_f14_cer_b>>16u)&1u)^(((g_f14_cer_e>>16u)&1u)&d2),cL=((g_f14_cel_b>>16u)&1u)^(((g_f14_cel_e>>16u)&1u)&d3);
u32 rh=((g_f14_rhs14>>16u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){return bool_f13_step_16(st,(cw>>16u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>17u)&1u)^b0,x1=((g_f14_ca2>>17u)&1u)^b1,x2=((g_f14_ce1>>17u)&1u)^b2,x3=((g_f14_ce2>>17u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>17u)&1u)^(((g_f14_mar_x>>17u)&1u)&d0),mL=((g_f14_mal_b>>17u)&1u)^(((g_f14_mal_x>>17u)&1u)&d1);
u32 cR=((g_f14_cer_b>>17u)&1u)^(((g_f14_cer_e>>17u)&1u)&d2),cL=((g_f14_cel_b>>17u)&1u)^(((g_f14_cel_e>>17u)&1u)&d3);
u32 rh=((g_f14_rhs14>>17u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){return bool_f13_step_17(st,(cw>>17u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>18u)&1u)^b0,x1=((g_f14_ca2>>18u)&1u)^b1,x2=((g_f14_ce1>>18u)&1u)^b2,x3=((g_f14_ce2>>18u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>18u)&1u)^(((g_f14_mar_x>>18u)&1u)&d0),mL=((g_f14_mal_b>>18u)&1u)^(((g_f14_mal_x>>18u)&1u)&d1);
u32 cR=((g_f14_cer_b>>18u)&1u)^(((g_f14_cer_e>>18u)&1u)&d2),cL=((g_f14_cel_b>>18u)&1u)^(((g_f14_cel_e>>18u)&1u)&d3);
u32 rh=((g_f14_rhs14>>18u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){return bool_f13_step_18(st,(cw>>18u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>19u)&1u)^b0,x1=((g_f14_ca2>>19u)&1u)^b1,x2=((g_f14_ce1>>19u)&1u)^b2,x3=((g_f14_ce2>>19u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>19u)&1u)^(((g_f14_mar_x>>19u)&1u)&d0),mL=((g_f14_mal_b>>19u)&1u)^(((g_f14_mal_x>>19u)&1u)&d1);
u32 cR=((g_f14_cer_b>>19u)&1u)^(((g_f14_cer_e>>19u)&1u)&d2),cL=((g_f14_cel_b>>19u)&1u)^(((g_f14_cel_e>>19u)&1u)&d3);
u32 rh=((g_f14_rhs14>>19u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){return bool_f13_step_19(st,(cw>>19u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>20u)&1u)^b0,x1=((g_f14_ca2>>20u)&1u)^b1,x2=((g_f14_ce1>>20u)&1u)^b2,x3=((g_f14_ce2>>20u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>20u)&1u)^(((g_f14_mar_x>>20u)&1u)&d0),mL=((g_f14_mal_b>>20u)&1u)^(((g_f14_mal_x>>20u)&1u)&d1);
u32 cR=((g_f14_cer_b>>20u)&1u)^(((g_f14_cer_e>>20u)&1u)&d2),cL=((g_f14_cel_b>>20u)&1u)^(((g_f14_cel_e>>20u)&1u)&d3);
u32 rh=((g_f14_rhs14>>20u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){return bool_f13_step_20(st,(cw>>20u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>21u)&1u)^b0,x1=((g_f14_ca2>>21u)&1u)^b1,x2=((g_f14_ce1>>21u)&1u)^b2,x3=((g_f14_ce2>>21u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>21u)&1u)^(((g_f14_mar_x>>21u)&1u)&d0),mL=((g_f14_mal_b>>21u)&1u)^(((g_f14_mal_x>>21u)&1u)&d1);
u32 cR=((g_f14_cer_b>>21u)&1u)^(((g_f14_cer_e>>21u)&1u)&d2),cL=((g_f14_cel_b>>21u)&1u)^(((g_f14_cel_e>>21u)&1u)&d3);
u32 rh=((g_f14_rhs14>>21u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){return bool_f13_step_21(st,(cw>>21u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>22u)&1u)^b0,x1=((g_f14_ca2>>22u)&1u)^b1,x2=((g_f14_ce1>>22u)&1u)^b2,x3=((g_f14_ce2>>22u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>22u)&1u)^(((g_f14_mar_x>>22u)&1u)&d0),mL=((g_f14_mal_b>>22u)&1u)^(((g_f14_mal_x>>22u)&1u)&d1);
u32 cR=((g_f14_cer_b>>22u)&1u)^(((g_f14_cer_e>>22u)&1u)&d2),cL=((g_f14_cel_b>>22u)&1u)^(((g_f14_cel_e>>22u)&1u)&d3);
u32 rh=((g_f14_rhs14>>22u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){return bool_f13_step_22(st,(cw>>22u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>23u)&1u)^b0,x1=((g_f14_ca2>>23u)&1u)^b1,x2=((g_f14_ce1>>23u)&1u)^b2,x3=((g_f14_ce2>>23u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>23u)&1u)^(((g_f14_mar_x>>23u)&1u)&d0),mL=((g_f14_mal_b>>23u)&1u)^(((g_f14_mal_x>>23u)&1u)&d1);
u32 cR=((g_f14_cer_b>>23u)&1u)^(((g_f14_cer_e>>23u)&1u)&d2),cL=((g_f14_cel_b>>23u)&1u)^(((g_f14_cel_e>>23u)&1u)&d3);
u32 rh=((g_f14_rhs14>>23u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){return bool_f13_step_23(st,(cw>>23u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>24u)&1u)^b0,x1=((g_f14_ca2>>24u)&1u)^b1,x2=((g_f14_ce1>>24u)&1u)^b2,x3=((g_f14_ce2>>24u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>24u)&1u)^(((g_f14_mar_x>>24u)&1u)&d0),mL=((g_f14_mal_b>>24u)&1u)^(((g_f14_mal_x>>24u)&1u)&d1);
u32 cR=((g_f14_cer_b>>24u)&1u)^(((g_f14_cer_e>>24u)&1u)&d2),cL=((g_f14_cel_b>>24u)&1u)^(((g_f14_cel_e>>24u)&1u)&d3);
u32 rh=((g_f14_rhs14>>24u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){return bool_f13_step_24(st,(cw>>24u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>25u)&1u)^b0,x1=((g_f14_ca2>>25u)&1u)^b1,x2=((g_f14_ce1>>25u)&1u)^b2,x3=((g_f14_ce2>>25u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>25u)&1u)^(((g_f14_mar_x>>25u)&1u)&d0),mL=((g_f14_mal_b>>25u)&1u)^(((g_f14_mal_x>>25u)&1u)&d1);
u32 cR=((g_f14_cer_b>>25u)&1u)^(((g_f14_cer_e>>25u)&1u)&d2),cL=((g_f14_cel_b>>25u)&1u)^(((g_f14_cel_e>>25u)&1u)&d3);
u32 rh=((g_f14_rhs14>>25u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){return bool_f13_step_25(st,(cw>>25u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>26u)&1u)^b0,x1=((g_f14_ca2>>26u)&1u)^b1,x2=((g_f14_ce1>>26u)&1u)^b2,x3=((g_f14_ce2>>26u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>26u)&1u)^(((g_f14_mar_x>>26u)&1u)&d0),mL=((g_f14_mal_b>>26u)&1u)^(((g_f14_mal_x>>26u)&1u)&d1);
u32 cR=((g_f14_cer_b>>26u)&1u)^(((g_f14_cer_e>>26u)&1u)&d2),cL=((g_f14_cel_b>>26u)&1u)^(((g_f14_cel_e>>26u)&1u)&d3);
u32 rh=((g_f14_rhs14>>26u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){return bool_f13_step_26(st,(cw>>26u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>27u)&1u)^b0,x1=((g_f14_ca2>>27u)&1u)^b1,x2=((g_f14_ce1>>27u)&1u)^b2,x3=((g_f14_ce2>>27u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>27u)&1u)^(((g_f14_mar_x>>27u)&1u)&d0),mL=((g_f14_mal_b>>27u)&1u)^(((g_f14_mal_x>>27u)&1u)&d1);
u32 cR=((g_f14_cer_b>>27u)&1u)^(((g_f14_cer_e>>27u)&1u)&d2),cL=((g_f14_cel_b>>27u)&1u)^(((g_f14_cel_e>>27u)&1u)&d3);
u32 rh=((g_f14_rhs14>>27u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){return bool_f13_step_27(st,(cw>>27u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>28u)&1u)^b0,x1=((g_f14_ca2>>28u)&1u)^b1,x2=((g_f14_ce1>>28u)&1u)^b2,x3=((g_f14_ce2>>28u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>28u)&1u)^(((g_f14_mar_x>>28u)&1u)&d0),mL=((g_f14_mal_b>>28u)&1u)^(((g_f14_mal_x>>28u)&1u)&d1);
u32 cR=((g_f14_cer_b>>28u)&1u)^(((g_f14_cer_e>>28u)&1u)&d2),cL=((g_f14_cel_b>>28u)&1u)^(((g_f14_cel_e>>28u)&1u)&d3);
u32 rh=((g_f14_rhs14>>28u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){return bool_f13_step_28(st,(cw>>28u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>29u)&1u)^b0,x1=((g_f14_ca2>>29u)&1u)^b1,x2=((g_f14_ce1>>29u)&1u)^b2,x3=((g_f14_ce2>>29u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>29u)&1u)^(((g_f14_mar_x>>29u)&1u)&d0),mL=((g_f14_mal_b>>29u)&1u)^(((g_f14_mal_x>>29u)&1u)&d1);
u32 cR=((g_f14_cer_b>>29u)&1u)^(((g_f14_cer_e>>29u)&1u)&d2),cL=((g_f14_cel_b>>29u)&1u)^(((g_f14_cel_e>>29u)&1u)&d3);
u32 rh=((g_f14_rhs14>>29u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){return bool_f13_step_29(st,(cw>>29u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>30u)&1u)^b0,x1=((g_f14_ca2>>30u)&1u)^b1,x2=((g_f14_ce1>>30u)&1u)^b2,x3=((g_f14_ce2>>30u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>30u)&1u)^(((g_f14_mar_x>>30u)&1u)&d0),mL=((g_f14_mal_b>>30u)&1u)^(((g_f14_mal_x>>30u)&1u)&d1);
u32 cR=((g_f14_cer_b>>30u)&1u)^(((g_f14_cer_e>>30u)&1u)&d2),cL=((g_f14_cel_b>>30u)&1u)^(((g_f14_cel_e>>30u)&1u)&d3);
u32 rh=((g_f14_rhs14>>30u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){return bool_f13_step_30(st,(cw>>30u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>31u)&1u)^b0,x1=((g_f14_ca2>>31u)&1u)^b1,x2=((g_f14_ce1>>31u)&1u)^b2,x3=((g_f14_ce2>>31u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f14_mar_b>>31u)&1u)^(((g_f14_mar_x>>31u)&1u)&d0),mL=((g_f14_mal_b>>31u)&1u)^(((g_f14_mal_x>>31u)&1u)&d1);
u32 cR=((g_f14_cer_b>>31u)&1u)^(((g_f14_cer_e>>31u)&1u)&d2),cL=((g_f14_cel_b>>31u)&1u)^(((g_f14_cel_e>>31u)&1u)&d3);
u32 rh=((g_f14_rhs14>>31u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){return bool_f13_step_31(st,(cw>>31u)&1u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2;
u32 gx=g1^g2;
u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);
u32 p_odd=(s0_^br_m)&0xFFFFu;
u32 g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu;
u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 p_odd32=p_odd|(p_odd<<16u);
u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);
u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;
u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);
u32 an2=act&~u2,ay2=act&u2;
u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));
u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));
u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);
nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);
nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
}else{
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;
nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;
nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}
{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}
{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}
{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
}else{
{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}
{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}
{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}
{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);
u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);
u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);
u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;
u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;
u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);
u32 c2=((~p_odd)&0xFFFFu)&mid;
u32 c1=p_odd&mid;
u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));
return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;
u32 br_m=br?0xFFFFu:0u;
u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;
u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));
u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;
u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));
u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;
u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;
st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)
|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);
st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;
st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;
st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL<<32u;
return st;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL<<32u;
g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;
u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;
u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
g_ext_reach[b+1u].v=cur;
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
u64 vnext=g_ext_reach[32].v;
g_ext_valid[32].v=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;
u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;
u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
vnext=g_ext_reach[b].v&rev;
g_ext_valid[b].v=vnext;
}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;
g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
vis++;
u32 w=0u-acc;
u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,R42_DW13)+R42_DW12)&P1_FIBER_MASK)==0u)?1u:0u;
}else if(fmode==12u){
ok=(((ds0_add(w,R42_DW12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
continue;
}
u32 packed=(u32)g_ext_stk_su[sp].v;
u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
}
continue;
}
u32 s=packed&63u;
g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);
u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;
u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)
+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;
u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);
u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp+1u].v,sw)){
sp++;
g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);
acc=(acc>>1u)|(u<<31u);
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
}
}
if(high_deg||sp<=32u)return 0u;
return cnt;
}
#ifndef P1_RCH_STEPS_CAP
#define P1_RCH_STEPS_CAP 16777216u
#endif
ALWAYS_INLINE u32 rch_m32(u32 b){
u32 lo=(b<16u)?((b<8u)?((b<4u)?((b<2u)?(b?2u:1u):((b==2u)?4u:8u)):((b<6u)?((b==4u)?16u:32u):((b==6u)?64u:128u))):((b<12u)?((b<10u)?((b==8u)?256u:512u):((b==10u)?1024u:2048u)):((b<14u)?((b==12u)?4096u:8192u):((b==14u)?16384u:32768u)))):0u;
u32 hi=(b>=16u)?((b<24u)?((b<20u)?((b<18u)?((b==16u)?65536u:131072u):((b==18u)?262144u:524288u)):((b<22u)?((b==20u)?1048576u:2097152u):((b==22u)?4194304u:8388608u))):((b<28u)?((b<26u)?((b==24u)?16777216u:33554432u):((b==26u)?67108864u:134217728u)):((b<30u)?((b==28u)?268435456u:536870912u):((b==30u)?1073741824u:2147483648u)))):0u;
return lo|hi;}
LOCAL_NOINLINE u32 rch_s5(u32 is_w,u32 i,u32 v,u64*p){
u64 x=*p;
u32 r=(i==0u)?(u32)(x&31ULL):(i==1u)?(u32)((x>>5u)&31ULL):(i==2u)?(u32)((x>>10u)&31ULL):(i==3u)?(u32)((x>>15u)&31ULL):(i==4u)?(u32)((x>>20u)&31ULL):(i==5u)?(u32)((x>>25u)&31ULL):(i==6u)?(u32)((x>>30u)&31ULL):(i==7u)?(u32)((x>>35u)&31ULL):(i==8u)?(u32)((x>>40u)&31ULL):(i==9u)?(u32)((x>>45u)&31ULL):(i==10u)?(u32)((x>>50u)&31ULL):(u32)((x>>55u)&31ULL);
if(is_w){u64 vv=(u64)(v&31u);
x=(i==0u)?((x&~31ULL)|vv):(i==1u)?((x&~(31ULL<<5u))|(vv<<5u)):(i==2u)?((x&~(31ULL<<10u))|(vv<<10u)):(i==3u)?((x&~(31ULL<<15u))|(vv<<15u)):(i==4u)?((x&~(31ULL<<20u))|(vv<<20u)):(i==5u)?((x&~(31ULL<<25u))|(vv<<25u)):(i==6u)?((x&~(31ULL<<30u))|(vv<<30u)):(i==7u)?((x&~(31ULL<<35u))|(vv<<35u)):(i==8u)?((x&~(31ULL<<40u))|(vv<<40u)):(i==9u)?((x&~(31ULL<<45u))|(vv<<45u)):(i==10u)?((x&~(31ULL<<50u))|(vv<<50u)):((x&~(31ULL<<55u))|(vv<<55u));*p=x;}
return r;}
LOCAL_NOINLINE u32 rch_s2(u32 is_w,u32 i,u32 v,u32*p){
u32 x=*p;
u32 r=(i==0u)?(x&3u):(i==1u)?((x>>2u)&3u):(i==2u)?((x>>4u)&3u):(i==3u)?((x>>6u)&3u):(i==4u)?((x>>8u)&3u):(i==5u)?((x>>10u)&3u):(i==6u)?((x>>12u)&3u):(i==7u)?((x>>14u)&3u):(i==8u)?((x>>16u)&3u):(i==9u)?((x>>18u)&3u):(i==10u)?((x>>20u)&3u):((x>>22u)&3u);
if(is_w){u32 vv=v&3u;
x=(i==0u)?((x&~3u)|vv):(i==1u)?((x&~(3u<<2u))|(vv<<2u)):(i==2u)?((x&~(3u<<4u))|(vv<<4u)):(i==3u)?((x&~(3u<<6u))|(vv<<6u)):(i==4u)?((x&~(3u<<8u))|(vv<<8u)):(i==5u)?((x&~(3u<<10u))|(vv<<10u)):(i==6u)?((x&~(3u<<12u))|(vv<<12u)):(i==7u)?((x&~(3u<<14u))|(vv<<14u)):(i==8u)?((x&~(3u<<16u))|(vv<<16u)):(i==9u)?((x&~(3u<<18u))|(vv<<18u)):(i==10u)?((x&~(3u<<20u))|(vv<<20u)):((x&~(3u<<22u))|(vv<<22u));*p=x;}
return r;}
LOCAL_NOINLINE u32 rch_step_dp(u32 dp,u32 rv,u32 cR,u32 cL,u32 rh,u32 ec2,u32 ee2,u32 ec1,u32 ee1,u32 dwh,u32 sl,u32 sr,u32 yb){
u32 om=0u,sb=1u;
for(u32 s=0u;s<32u;s++){u32 cur_sb=sb;sb<<=1u;if(!(dp&cur_sb))continue;
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u,cw=(s>>3u)&1u,bD=(s>>4u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sR=cR+(wb^1u)+(bR^1u),sL=cL+(wb^1u)+(bL^1u);
u32 sS=(ec2^(ee2&(sR&1u)))+((ec1^(ee1&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=rh)continue;
u32 sm=wb+dwh+cw,sD=(sr^(sm&1u))+((sl^wb)^1u)+(bD^1u);
if((sD&1u)!=yb)continue;
u32 ns=((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u)|((sm>>1u)<<3u)|((sD<2u)?16u:0u);
u32 nb=rch_m32(ns);
if(!rv)om|=nb;else if(rv&nb){om|=cur_sb;break;}}}
return om;}
LOCAL_NOINLINE u32 rch_rw(u32 is_w,u32 idx,u32 val,u32*r0,u32*r1,u32*r2,u32*r3,u32*r4,u32*r5,u32*r6,u32*r7,u32*r8,u32*r9,u32*r10,u32*r11){
u32*p=(idx==0u)?r0:(idx==1u)?r1:(idx==2u)?r2:(idx==3u)?r3:(idx==4u)?r4:(idx==5u)?r5:(idx==6u)?r6:(idx==7u)?r7:(idx==8u)?r8:(idx==9u)?r9:(idx==10u)?r10:r11;
if(is_w){*p=val;}return*p;}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a,rm=1u;
u32 qR=cer_md,qL=cel,qrh=rhs,qe2c=ec2,qe2e=ee2,qe1c=ec1,qe1e=ee1;
for(u32 i=0u;i<32u;i++){u32 nm=0u,sb=1u;
u32 cR=qR&1u,cL=qL&1u,rh=qrh&1u,e2c=qe2c&1u,e2e=qe2e&1u,e1c=qe1c&1u,e1e=qe1e&1u;
qR>>=1u;qL>>=1u;qrh>>=1u;qe2c>>=1u;qe2e>>=1u;qe1c>>=1u;qe1e>>=1u;
for(u32 s=0u;s<8u;s++){u32 cur_sb=sb;sb<<=1u;if(!(rm&cur_sb))continue;
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u;
for(u32 wi=0u;wi<2u;wi++){u32 sR=cR+(wi^1u)+(bR^1u),sL=cL+(wi^1u)+(bL^1u);
u32 sS=(e2c^(e2e&(sR&1u)))+((e1c^(e1e&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=rh)continue;
nm|=rch_m32(((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u));}}
rm=nm;if(!rm)return res;}
u32 dW_lo=dW&0x3FFFFu,steps=0u;
for(u32 lo=0u;lo<262144u;lo++){
u32 chR=ec2^(ee2&(cer_md-lo)),chL=ec1^(ee1&(cel-lo));
if(((chR-chL)^rhs)&0x3FFFFu)continue;
u32 r_sum=lo+dW_lo,r_lo=r_sum&0x3FFFFu,cw18=r_sum>>18u;
u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo>>7u,wr3=r_lo>>3u;
u32 init_s=(((cer_md&0x3FFFFu)<lo)?1u:0u)|((((cel&0x3FFFFu)<lo)?1u:0u)<<1u)|((((chR&0x3FFFFu)<(chL&0x3FFFFu))?1u:0u)<<2u)|(cw18<<3u);
u32 d0=rch_m32(init_s),d1=0u,d2=0u,d3=0u,d4=0u,d5=0u,d6=0u,d7=0u,d8=0u,d9=0u,d10=0u,d11=0u;
u32 ok_d=1u,tR=cer_md>>18u,tL=cel>>18u,trh=rhs>>18u,te2c=ec2>>18u,te2e=ee2>>18u,te1c=ec1>>18u,te1e=ee1>>18u,tdw=dW>>18u;
u32 slx=wl7^wl3,srx=wr7^wr3,ty=ytgt;
for(u32 b=0u;b<11u;b++){u32 pv=rch_rw(0u,b,0u,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);
u32 nx=pv?rch_step_dp(pv,0u,tR&1u,tL&1u,trh&1u,te2c&1u,te2e&1u,te1c&1u,te1e&1u,tdw&1u,slx&1u,srx&1u,ty&1u):0u;
tR>>=1u;tL>>=1u;trh>>=1u;te2c>>=1u;te2e>>=1u;te1c>>=1u;te1e>>=1u;tdw>>=1u;slx>>=1u;srx>>=1u;ty>>=1u;
rch_rw(1u,b+1u,nx,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);if(!nx){ok_d=0u;break;}}
if(!ok_d)continue;
u32 r0=0u,r1=0u,r2=0u,r3=0u,r4=0u,r5=0u,r6=0u,r7=0u,r8=0u,r9=0u,r10=0u,r11=d11;
for(u32 bb=0u;bb<11u;bb++){u32 b=10u-bb,im=rch_m32(18u+b),bm=rch_m32(b);
u32 pv=rch_rw(0u,b,0u,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);
u32 rn=rch_rw(0u,b+1u,0u,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11);
u32 okm=rch_step_dp(pv,rn,(cer_md&im)?1u:0u,(cel&im)?1u:0u,(rhs&im)?1u:0u,(ec2&im)?1u:0u,(ee2&im)?1u:0u,(ec1&im)?1u:0u,(ee1&im)?1u:0u,(dW&im)?1u:0u,(((wl7^wl3)&bm)?1u:0u),(((wr7^wr3)&bm)?1u:0u),(ytgt&bm)?1u:0u);
rch_rw(1u,b,okm,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11);}
if(!r0)continue;
u64 stk_s=(u64)init_s;u32 stk_u=0u,w_acc=0u,sp=0u;
while(steps<P1_RCH_STEPS_CAP&&sp<=11u){steps++;
if(sp==11u){for(u32 top=0u;top<8u;top++){u32 w=lo|(w_acc<<18u)|(top<<29u);
if(((ec2^(ee2&(cer_md-w)))-(ec1^(ee1&(cel-w))))==rhs&&((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w;return res;}}
sp--;w_acc&=(rch_m32(sp)-1u);continue;}
u32 wb=rch_s2(0u,sp,0u,&stk_u);
if(wb>=2u){if(!sp)break;sp--;w_acc&=(rch_m32(sp)-1u);continue;}
rch_s2(1u,sp,wb+1u,&stk_u);
u32 s=rch_s5(0u,sp,0u,&stk_s),im=rch_m32(18u+sp),bm=rch_m32(sp);
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u,cw=(s>>3u)&1u,bD=(s>>4u)&1u;
u32 sR=((cer_md&im)?1u:0u)+(wb^1u)+(bR^1u),sL=((cel&im)?1u:0u)+(wb^1u)+(bL^1u);
u32 sS=(((ec2&im)?1u:0u)^(((ee2&im)?1u:0u)&(sR&1u)))+((((ec1&im)?1u:0u)^(((ee1&im)?1u:0u)&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=((rhs&im)?1u:0u))continue;
u32 sm=wb+((dW&im)?1u:0u)+cw,sD=((((wr7^wr3)&bm)?1u:0u)^(sm&1u))+(((((wl7^wl3)&bm)?1u:0u)^wb)^1u)+(bD^1u);
if((sD&1u)!=((ytgt&bm)?1u:0u))continue;
u32 ns=((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u)|((sm>>1u)<<3u)|((sD<2u)?16u:0u);
if(rch_rw(0u,sp+1u,0u,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11)&rch_m32(ns)){
u32 spm=rch_m32(sp);w_acc=wb?(w_acc|spm):(w_acc&~spm);sp++;
rch_s5(1u,sp,ns,&stk_s);rch_s2(1u,sp,0u,&stk_u);}}
if(steps>=P1_RCH_STEPS_CAP){res.cap_hit=1u;return res;}}
return res;}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;
u32 dW_lo18=dW&0x3FFFFu;
u32 dw_sh=dW>>18u,k_sh=K_tgt;
for(u32 b=0u;b<11u;b++){
g_s3_dw_hi[b].v=(u8)(dw_sh&1u);
g_s3_k_lo[b].v=(u8)(k_sh&1u);
dw_sh>>=1u;k_sh>>=1u;
}
u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){
u32 lo=(step+start_lo)&0x3FFFFu;
u32 r_sum=lo+dW_lo18;
u32 r_lo18=r_sum&0x3FFFFu;
u32 cw18=r_sum>>18u;
u32 chR=cR^(mR&(CER-r_lo18));
u32 chL=cL^(mL&(CEL-lo));
u32 cr_t=chR,cl_t=chL;
u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;
for(u32 b=0u;b<11u;b++){
g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));
g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);
g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);
cr_t>>=1u;cl_t>>=1u;
wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;
}
for(u32 b=0u;b<12u;b++){
for(u32 s=0u;s<8u;s++){
u32 idx=(b<<3u)|s;
g_s3_dp[idx].v=0u;g_s3_valid[idx].v=0u;
}
}
u32 init_s=(cw18<<2u)|2u;
g_s3_dp[init_s].v=1u;
for(u32 b=0u;b<11u;b++){
u32 chb=(u32)g_s3_chd[b].v;
u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;
u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
g_s3_dp[((b+1u)<<3u)|ns].v=1u;
}
}
}
}
}
for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;
for(u32 bk=0u;bk<11u;bk++){
u32 b=10u-bk;
u32 chb=(u32)g_s3_chd[b].v;
u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;
u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;
}
}
}
}
}
if(g_s3_valid[init_s].v){
u32 sp=0u;
g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){
if(sp==11u){
tot_leaves++;
u32 hi11=g_s3_stk_acc[11].v>>21u;
u32 base=lo|(hi11<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);
u32 r=w+dW;
u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt&&n_found<out_cap){
out_w[n_found++].v=w;
}
}
sp--;continue;
}
u32 wb=(u32)g_s3_stk_u[sp].v;
if(wb>=2u){sp--;continue;}
g_s3_stk_u[sp].v=(u8)(wb+1u);
u32 b=sp,s=(u32)g_s3_stk_st[sp].v;
u32 cw=(s>>2u)&1u;
u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 chb=(u32)g_s3_chd[b].v;
u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v
+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v){
u32 prev_acc=g_s3_stk_acc[sp].v;
sp++;
g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;
g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);
}
}
}
}
}
return n_found;
}
LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7){
f7_res_t res;res.ok=0u;res.card=0u;res.wit=0u;res.m_fix=0u;res.v_fix=0u;
if(d7==g_pp_dw7_p0){res.wit=g_pp_w7_p0;}
else if(d7==g_pp_dw7_p1){res.wit=g_pp_w7_p1;}
else if(d7==g_pp_dw7_p2){res.wit=g_pp_w7_p2;}
else if(d7==g_pp_dw7_p3){res.wit=g_pp_w7_p3;}
else return res;
if(ds0_add(res.wit,d7)!=R42_T7_WT1)return res;
res.ok=1u;res.card=68173824u;res.m_fix=0u;res.v_fix=0u;
return res;
}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core){
v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};
u32 L[8],R[8];
L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];
R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);
V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);
V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);
V42_STEP(SHA256_K_15,WL[15],WR[15]);
V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);
V42_STEP(SHA256_K_17,R42_W17_L,R42_W17_L+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];
out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];
u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);
V42_STEP(SHA256_K_18,R42_W18_REF,R42_W18_REF+B31_DK);
#undef V42_STEP
u32 bad=0u;
bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);
bad|=((L[0]&CORE_XA)^RING_APM)|((L[1]&CORE_XA)^RING_APM);
bad|=((L[4]&CORE_ME4_1Q)^CORE_VE4_1Q);
bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);
bad|=((L[3]^R[3])^B31_DK);
bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);
bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);
bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-R42_W18_REF)^RING_CA)|((L[4]-R42_W18_REF)^RING_CE);
bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;
u32 w2=R42_W18_REF-s1(w16_core)-WL[11]-s0(w3);
u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);
u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);
u32 ML[29],MR[29];
ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;
ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;
ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];
ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];
ML[15]=WL[15];MR[15]=WR[15];
ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];
MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];
ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];
MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];
ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];
MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];
ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];
MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];
ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];
ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];
MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];
ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];
MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];
ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];
MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];
ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];
MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];
ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];
MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];
MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];
ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];
MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];
ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];
MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];
u32 sbad=0u;
sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;
sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;
sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;
sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;
sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;
sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;
u32 y14=ds0_add(WL[14],R42_DW14)+R42_DW13;
u32 f14_ok=((((y14+IMG_DS1_4)&P1_FIBER_MASK)==0u)||
(((y14+IMG_DS1_5)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],R42_DW6)-R42_NEG_DW14)&P1_FIBER_MASK;
sbad|=(ds0_add(WL[7],WR[7]-WL[7])-R42_T7_WT1)&P1_FIBER_MASK;
sbad|=(ds0_add(WL[15],R42_DW15)+R42_DW14)&P1_FIBER_MASK;
sbad|=(ds0_add(w16_core,R42_DW16)+R42_DW15)&P1_FIBER_MASK;
u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);
sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;
sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;
sbad|=(ds0_add(R42_W18_REF,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;
return out_chk;
}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;
u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;
u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;
u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);
u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);
u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);
u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);
u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);
u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);
u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);
u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;
u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;
u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);
lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-R42_DW13,CE9_L-T1_9_L,CE9_R-R42_DW13,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW10=R42_DW17-ds1_add(sv.w15,R42_DW15);
u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);
u32 y11=0u-dW10;
u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;
u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+R42_DW13);
u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);
u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);
u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;
u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;
u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);
g_p1_dw11=dW11;
u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);
lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-R42_DW12,CE8_L-T1_8_L,CE8_R-R42_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;
u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;
u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+R42_DW12);
u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);
u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);
u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;
u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
g_win_n_r11++;
u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-R42_DW6-dW10;
root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;
u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);
u32 A3=EL7-T1_7_L;
u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);
u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;
u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=R42_DW6)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;
u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;
root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;
u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=R42_DW6)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));
u32 A2=EL6-T1_6_L;
u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;
u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;
u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;
u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);
u32 E5=CE5_L-w9;
u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;
u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;
u32 K8=rhs8+R42_DW16;
u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;
u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;
u32 E4=CE4_L-w8;
u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);
f7_res_t f7=count_f7_v16(dW7);
if(!f7.ok)continue;
u32 w6=R42_W6_WIT,w7=f7.wit,w7_R=w7+dW7;
u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;
u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;
u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};
u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};
u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+R42_DW6,w7_R,w8_R,w9_R,w10+dW10,
w11+dW11,w12+R42_DW12,w13+R42_DW13,sv.w14+R42_DW14,sv.w15+R42_DW15};
v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];
u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);
u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);
u32 cg_iv=SHA256_IV_0+a7-(S0(a6)+MAJ(a6,a5,a4));
u32 c7_base=w7+S6[6]-cg_iv;
u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));
u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;
u32 dup=0u;
for(u32 di=0u;di<g_ncores;di++){
if(g_c_KEY[di].v==key)dup=1u;
}
if(!dup){
u32 ci=g_ncores++;
g_c_KEY[ci].v=key;
g_c_C7B[ci].v=c7_base;
g_c_MF[ci].v=f7.m_fix;
g_c_VF[ci].v=f7.v_fix;
g_c_DW7[ci].v=dW7;
g_c_C6B[ci].v=c6_base;
g_c_CGIV[ci].v=cg_iv;
g_c_M54B[ci].v=a5&a4;
g_c_M54X[ci].v=a5^a4;
g_c_CH54B[ci].v=S6[4]&S6[5];
g_c_CH54X[ci].v=~S6[4];
g_c_S6_0[ci].v=S6[0];g_c_S6_1[ci].v=S6[1];g_c_S6_2[ci].v=S6[2];g_c_S6_3[ci].v=S6[3];
g_c_S6_4[ci].v=S6[4];g_c_S6_5[ci].v=S6[5];g_c_S6_6[ci].v=S6[6];g_c_S6_7[ci].v=S6[7];
g_c_WL_6[ci].v=WL[6];g_c_WL_7[ci].v=WL[7];g_c_WL_8[ci].v=WL[8];g_c_WL_9[ci].v=WL[9];
g_c_WL_10[ci].v=WL[10];g_c_WL_11[ci].v=WL[11];g_c_WL_12[ci].v=WL[12];g_c_WL_13[ci].v=WL[13];
g_c_WL_14[ci].v=WL[14];g_c_WL_15[ci].v=WL[15];
g_c_W16[ci].v=sv.w16;
g_c_WR_8[ci].v=WR[8];g_c_WR_9[ci].v=WR[9];g_c_WR_10[ci].v=WR[10];
g_c_L17_0[ci].v=vc.L17[0];g_c_L17_1[ci].v=vc.L17[1];g_c_L17_2[ci].v=vc.L17[2];g_c_L17_3[ci].v=vc.L17[3];
g_c_L17_4[ci].v=vc.L17[4];g_c_L17_5[ci].v=vc.L17[5];g_c_L17_6[ci].v=vc.L17[6];g_c_L17_7[ci].v=vc.L17[7];
g_p1_win_done=1u;
return(g_ncores>=R42_MAX_CORES)?1u:0u;
}
}
}
}
}
}
return 0u;
}
static r42v5g_outer_t g_p1_o;
static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;
static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;
static u64 g_p1_n_f14;
static u32 g_p1_q_lo,g_p1_p15_lo,g_p1_p16_lo,g_p1_ex1_lo;
static u32 g_p1_q_hi;
static u64 g_p1_p15_hi,g_p1_p16_hi,g_p1_ex1_hi;
static u64 g_win_q_hi,g_win_p15_hi,g_win_p16_hi,g_win_ex1_hi,g_win_eq17,g_win_f13_p,g_win_f13_ex;
static u32 g_leaf_w15,g_leaf_w16;
static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;
ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}
ALWAYS_INLINE u32 pp_popcnt32(u32 x){
x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);
x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;
}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){
u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}
return(ca<cb)?ca:cb;
}
LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){
u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;
}
return v;
}
LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){
u32 cur=y,acc=0u,pm=0x00105415u>>1u;
for(u32 k=0u;k<31u;k++){if(pm&1u)acc^=cur;pm>>=1u;cur=s0(cur);}
return acc^cur;
}
ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}
LOCAL_NOINLINE u32 pp_umul32(u32 a,u32 b){
u32 r=0u,x=a,y=b;
for(u32 i=0u;i<32u;i++){if(y&1u)r+=x;x<<=1u;y>>=1u;}
return r;
}
LOCAL_NOINLINE u32 pp_x3_get(u32 key){
u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;
}
LOCAL_NOINLINE u32 pp_y3_get(u32 key){
u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;
}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;
u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;
g_pp_dw_m1=0u-x1;
g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk-g_pp_core_e1_20;
g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_a2_19&~g_pp_core_e1_20;g_pp_core_me4=g_pp_core_ve4|g_pp_core_e2_20;
g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;
g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){
u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;
u32 idx=pp_hash(d)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}
}
for(u32 k=0u;k<128u;k++){
u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;
u32 idx=pp_hash(d)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}
}
u32 best_d2=~0u,best_n2=33u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=0xbb67ae85u,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm|x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(ok){u32 nw=pp_naf_wt32(d2);if(nw<best_n2||(nw==best_n2&&d2<best_d2)){best_n2=nw;best_d2=d2;}}
}
g_pp_dw_m2=best_d2;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=0x510e527fu;
for(u32 it=0u;it<16777216u;it++){
s15=pp_xs32(s15);
u32 t3=0u-ds0_add(s15,best_d2);
if((t3&0x7Fu)==0u){
u32 j1=pp_x3_get(t3);
if(j1){
u32 t7=(0u-ds1_add(s15,best_d2))-dk;
u32 k1=pp_y3_get(t7);
if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}
}
}
}
u32 gmax=0u;
for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),best_d3=0u,b_j=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;
for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj>=thr&&g_pp_x3[j]>best_d3){best_d3=g_pp_x3[j];b_j=j;}
}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;
}
g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=0x1f83d9abu;
for(u32 it=0u;it<4194304u;it++){
s14=pp_xs32(s14);
u32 sa=s0(s14+best_d3),sb=s0(s14);
if(pp_popcnt32(sa^sb)<=8u){
u32 d4=sb-sa;
if(!d4)continue;
u32 idx=pp_hash(d4)&32767u;
for(u32 p=0u;p<32u;p++){
u32 sl=(idx+p)&32767u;
if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}
if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}
}
}
}
u32 ns=0u;
for(u32 a=0u;a<8u;a++){
for(u32 b=a;b<8u;b++){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]);
if(!T)continue;
u32 dup=0u;
for(u32 aa=0u;aa<=a&&!dup;aa++)for(u32 bb=aa;bb<8u;bb++){
if(aa==a&&bb>=b)break;
if((0u-(g_pp_img[aa]+g_pp_img[bb]))==T){dup=1u;break;}
}
if(dup)continue;
u32 nt=0u,sw=0x5be0cd19u^T^(T>>11u)^(T<<7u);
for(u32 it=0u;it<2097152u;it++){
sw=pp_xs32(sw);
u32 d4=pp_s0inv_ch(s0(sw)+T)-sw;
if(!d4)continue;
u32 idx=pp_hash(d4)&32767u,sl=32768u;
for(u32 p=0u;p<32u;p++){
u32 s2=(idx+p)&32767u;
if(!g_pp_ht_c[s2])break;
if(g_pp_ht_k[s2]==d4){sl=s2;break;}
}
if(sl<32768u&&g_pp_ht_c[sl]>=3u){
u32 f=0u;
for(u32 q=0u;q<nt;q++)if(g_pp_x3[q]==sl){if(g_pp_y3_v[q]<1023u)g_pp_y3_v[q]++;f=1u;break;}
if(!f&&nt<256u){g_pp_x3[nt]=sl;g_pp_y3_v[nt]=1u;nt++;}
}
}
u32 d5_idx=(g_pp_img[a]<g_pp_img[b])?a:b;
for(u32 q=0u;q<nt;q++){
u32 sl=g_pp_x3[q],c13=(u32)g_pp_y3_v[q];
if((g_pp_ht_ab[sl]&1023u)==0u&&ns<512u){g_pp_x3_k[ns]=sl;ns++;}
if(c13>(g_pp_ht_ab[sl]&1023u))g_pp_ht_ab[sl]=(g_pp_ht_ab[sl]&0xFFFFE000u)|(d5_idx<<10u)|c13;
}
}
}
u32 best_d4=0u,best_t=0u,best_dwf=0u,best_sc=0u,best_d5=g_pp_img[2];
for(u32 sgn=0u;sgn<2u;sgn++){
u32 p2=1u;
for(u32 k=0u;k<31u;k++,p2<<=1u){
u32 t=sgn?(0u-p2):p2;
u32 dwf=(0u-best_d3)-t;
u32 sf=0xa54ff53au^t^(sgn<<31u);
for(u32 q=0u;q<ns;q++)g_pp_y3_v[q]=0u;
for(u32 it=0u;it<524288u;it++){
sf=pp_xs32(sf);
u32 d4=0u-ds0_add(sf,dwf);
for(u32 q=0u;q<ns;q++){
if(g_pp_ht_k[g_pp_x3_k[q]]==d4){if(g_pp_y3_v[q]<1023u)g_pp_y3_v[q]++;break;}
}
}
for(u32 q=0u;q<ns;q++){
u32 sl=g_pp_x3_k[q],cf=(u32)g_pp_y3_v[q];
if(!cf)continue;
u32 c14=(u32)g_pp_ht_c[sl],c13=g_pp_ht_ab[sl]&1023u,d5i=(g_pp_ht_ab[sl]>>10u)&7u;
u32 sc=pp_umul32(pp_umul32(c14,c13),cf);
if(sc>best_sc||(sc==best_sc&&g_pp_ht_k[sl]<best_d4)){
best_sc=sc;best_d4=g_pp_ht_k[sl];best_t=t;best_dwf=dwf;best_d5=g_pp_img[d5i];
}
}
}
}
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=best_t;g_pp_dw_front=best_dwf;
{
u32 best_sc2=0u,bt2=best_t,bdwf2=best_dwf,bp0=0u,bp1=0u,bp2=0u,bp3=0u;
u32 neg4_b=0u-best_d4;
u32 pa=1u,a5=0u;
for(u32 a=0u;a<31u;a++,pa<<=1u,a5+=32u){
u32 pb=pa<<1u;
for(u32 b=a+1u;b<31u;b++,pb<<=1u){
u32 dw0=pa|pb,t=s0(dw0);
if(!t)continue;
u32 p0=pa+pb,p1=pb-pa,p2=pa-pb,p3=0u-pa-pb;
u32 f7_sum=0u,np=0u;
{u32 s7=0x510e527fu^p0^0u,c7=0u;for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p0)==t)c7++;}if(c7>=16u){f7_sum+=c7;np++;}}
{u32 s7=0x510e527fu^p1^8192u,c7=0u;for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p1)==t)c7++;}if(c7>=16u){f7_sum+=c7;np++;}}
{u32 s7=0x510e527fu^p2^16384u,c7=0u;for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p2)==t)c7++;}if(c7>=16u){f7_sum+=c7;np++;}}
{u32 s7=0x510e527fu^p3^24576u,c7=0u;for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p3)==t)c7++;}if(c7>=16u){f7_sum+=c7;np++;}}
if(np<4u)continue;
u32 dwf=(0u-best_d3)-t;
u32 sf=0xa54ff53au^t^(a5|b),cf=0u;
for(u32 it=0u;it<131072u;it++){sf=pp_xs32(sf);if(ds0_add(sf,dwf)==neg4_b)cf++;}
if(cf==0u)continue;
u32 cf2=cf;
for(u32 it=131072u;it<2097152u;it++){sf=pp_xs32(sf);if(ds0_add(sf,dwf)==neg4_b)cf2++;}
u32 sc2=pp_umul32(cf2,f7_sum);
if(sc2>best_sc2||(sc2==best_sc2&&t<bt2)){
best_sc2=sc2;bt2=t;bdwf2=dwf;bp0=p0;bp1=p1;bp2=p2;bp3=p3;
}
}
}
if(best_sc2>0u){
g_pp_t_wt1=bt2;g_pp_dw_front=bdwf2;
g_pp_dw_next=bp0;g_pp_dw7_p0=bp0;g_pp_dw7_p1=bp1;g_pp_dw7_p2=bp2;g_pp_dw7_p3=bp3;
u32 ww0=0u,ww1=0u,ww2=0u,ww3=0u;
{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp0)==bt2){ww0=cand;break;}s7=pp_xs32(s7);}}
{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp1)==bt2){ww1=cand;break;}s7=pp_xs32(s7);}}
{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp2)==bt2){ww2=cand;break;}s7=pp_xs32(s7);}}
{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp3)==bt2){ww3=cand;break;}s7=pp_xs32(s7);}}
g_pp_w7_p0=ww0;g_pp_w7_p1=ww1;g_pp_w7_p2=ww2;g_pp_w7_p3=ww3;
}else{
g_pp_dw_next=0u-pp_s0inv_ch(0u-best_t);
}
}
}
{u32 sr=0x6a09e667u,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;
g_pp_A_top=(0x3c6ef372u&~g_pp_core_xa)|g_pp_ring_apm;
g_pp_E_top=(0xa54ff53au&~g_pp_core_me4)|g_pp_core_ve4;
g_pp_ring_ca=g_pp_A_top-wr;g_pp_ring_ce=g_pp_E_top-wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0_m1=0u-g_pp_dw_m2;
for(u32 i=0u;i<65536u;i++){
sm=pp_xs32(sm);u32 w=sm|x1;
if(wm==0u&&ds0_add(w,g_pp_dw_m1)==t0_m1){
u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2=((w>>2u)^(w>>30u))&1u;
if(p0==1u&&p1==0u&&p2==0u)wm=w;
}
}
g_pp_dw_m6=0u-ds1_add(wm,g_pp_dw_m1);
u32 t1_m1=0u-g_pp_dw_m6;
u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;
bit<<=1u;
}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)==0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)==0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;
g_pp_cg25_mask_u2=ks|(r2_dk>>1u);
g_pp_cg25_val_u2=wm&ks;
g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));
g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){
u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);
kbit=(kbit<<1u)|(kbit>>31u);
u32 c11=0u;
if(is_pk){
u32 d7=g_pp_y3[k],t11=0u-d7,s11=0x510e527fu^k^(k<<13u);
for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}
}
g_pp_ht_c[k]=(u16)c11;
if(c11>max_c11)max_c11=c11;
}
u32 thr11=max_c11>>1u;
for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;
u32 s2=0x510e527fu,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);
for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}
g_pp_w_m2_wit=w2;}
{u32 sf=0xa54ff53au,wff=0u,neg4=0u-g_pp_dw_m4;
for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,g_pp_dw_front)==neg4)wff=sf;}
g_pp_wf_wit=wff;}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);
g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);
g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;
g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);
g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);
}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void){g_in_A17=(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)(g_ts_0>>1u)&0x1u)<<3u)|(((u32)(g_ts_0>>2u)&0x1u)<<5u)|(((u32)(g_ts_0>>3u)&0x1u)<<8u)|(((u32)(g_ts_0>>4u)&0x1u)<<11u)|(((u32)(g_ts_0>>5u)&0x7u)<<13u)|(((u32)(g_ts_0>>8u)&0x1u)<<17u)|(((u32)(g_ts_0>>9u)&0x1u)<<22u)|(((u32)(g_ts_0>>10u)&0x1u)<<24u)|(((u32)(g_ts_0>>11u)&0x1u)<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)(g_ts_0>>18u)&0x3u)<<7u)|(((u32)(g_ts_0>>20u)&0xffu)<<10u)|(((u32)(g_ts_0>>28u)&0x1u)<<19u)|(((u32)(g_ts_0>>29u)&0xfu)<<21u)|(((u32)(g_ts_0>>33u)&0x7u)<<26u)|(((u32)(g_ts_0>>36u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)(g_ts_0>>40u)&0x1u)<<3u)|(((u32)(g_ts_0>>41u)&0x3u)<<5u)|(((u32)(g_ts_0>>43u)&0x1u)<<8u)|(((u32)(g_ts_0>>44u)&0x1u)<<11u)|(((u32)(g_ts_0>>45u)&0x3u)<<14u)|(((u32)(g_ts_0>>47u)&0x3u)<<17u)|(((u32)(g_ts_0>>49u)&0x1u)<<20u)|(((u32)(g_ts_0>>50u)&0x1u)<<22u)|(((u32)(g_ts_0>>51u)&0xfu)<<24u)|(((u32)(g_ts_0>>55u)&0x1u)<<29u)|(((u32)(g_ts_0>>56u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)(g_ts_1>>2u)&0xffu)<<10u)|(((u32)(g_ts_1>>10u)&0x3ffu)<<19u)|(((u32)(g_ts_1>>20u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)(g_ts_1>>31u)&0xfffffu)<<10u)|(((u32)(g_ts_1>>51u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void){g_in_A17=(((u32)(g_ts_2>>20u)&0x1u)<<1u)|(((u32)(g_ts_2>>21u)&0x1u)<<3u)|(((u32)(g_ts_2>>22u)&0x1u)<<5u)|(((u32)(g_ts_2>>23u)&0x1u)<<8u)|(((u32)(g_ts_2>>24u)&0x1u)<<11u)|(((u32)(g_ts_2>>25u)&0x7u)<<13u)|(((u32)(g_ts_2>>28u)&0x1u)<<17u)|(((u32)(g_ts_2>>29u)&0x1u)<<22u)|(((u32)(g_ts_2>>30u)&0x1u)<<24u)|(((u32)(g_ts_2>>31u)&0x1u)<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)(g_ts_2>>38u)&0x3u)<<7u)|(((u32)(g_ts_2>>40u)&0xffu)<<10u)|(((u32)(g_ts_2>>48u)&0x1u)<<19u)|(((u32)(g_ts_2>>49u)&0xfu)<<21u)|(((u32)(g_ts_2>>53u)&0x7u)<<26u)|(((u32)(g_ts_2>>56u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)(g_ts_2>>60u)&0x1u)<<3u)|(((u32)(g_ts_2>>61u)&0x3u)<<5u)|(((u32)(g_ts_2>>63u)&0x1u)<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)(g_ts_3>>1u)&0x3u)<<14u)|(((u32)(g_ts_3>>3u)&0x3u)<<17u)|(((u32)(g_ts_3>>5u)&0x1u)<<20u)|(((u32)(g_ts_3>>6u)&0x1u)<<22u)|(((u32)(g_ts_3>>7u)&0xfu)<<24u)|(((u32)(g_ts_3>>11u)&0x1u)<<29u)|(((u32)(g_ts_3>>12u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)(g_ts_3>>22u)&0xffu)<<10u)|(((u32)(g_ts_3>>30u)&0x3ffu)<<19u)|(((u32)(g_ts_3>>40u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)(g_ts_3>>51u)&0x1fffu)<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)(g_ts_4>>7u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void){g_in_A17=(((u32)(g_ts_4>>40u)&0x1u)<<1u)|(((u32)(g_ts_4>>41u)&0x1u)<<3u)|(((u32)(g_ts_4>>42u)&0x1u)<<5u)|(((u32)(g_ts_4>>43u)&0x1u)<<8u)|(((u32)(g_ts_4>>44u)&0x1u)<<11u)|(((u32)(g_ts_4>>45u)&0x7u)<<13u)|(((u32)(g_ts_4>>48u)&0x1u)<<17u)|(((u32)(g_ts_4>>49u)&0x1u)<<22u)|(((u32)(g_ts_4>>50u)&0x1u)<<24u)|(((u32)(g_ts_4>>51u)&0x1u)<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)(g_ts_4>>58u)&0x3u)<<7u)|(((u32)(g_ts_4>>60u)&0xfu)<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)(g_ts_5>>4u)&0x1u)<<19u)|(((u32)(g_ts_5>>5u)&0xfu)<<21u)|(((u32)(g_ts_5>>9u)&0x7u)<<26u)|(((u32)(g_ts_5>>12u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)(g_ts_5>>16u)&0x1u)<<3u)|(((u32)(g_ts_5>>17u)&0x3u)<<5u)|(((u32)(g_ts_5>>19u)&0x1u)<<8u)|(((u32)(g_ts_5>>20u)&0x1u)<<11u)|(((u32)(g_ts_5>>21u)&0x3u)<<14u)|(((u32)(g_ts_5>>23u)&0x3u)<<17u)|(((u32)(g_ts_5>>25u)&0x1u)<<20u)|(((u32)(g_ts_5>>26u)&0x1u)<<22u)|(((u32)(g_ts_5>>27u)&0xfu)<<24u)|(((u32)(g_ts_5>>31u)&0x1u)<<29u)|(((u32)(g_ts_5>>32u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)(g_ts_5>>42u)&0xffu)<<10u)|(((u32)(g_ts_5>>50u)&0x3ffu)<<19u)|(((u32)(g_ts_5>>60u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)(g_ts_6>>7u)&0xfffffu)<<10u)|(((u32)(g_ts_6>>27u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void){g_in_A17=(((u32)(g_ts_6>>60u)&0x1u)<<1u)|(((u32)(g_ts_6>>61u)&0x1u)<<3u)|(((u32)(g_ts_6>>62u)&0x1u)<<5u)|(((u32)(g_ts_6>>63u)&0x1u)<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)(g_ts_7>>1u)&0x7u)<<13u)|(((u32)(g_ts_7>>4u)&0x1u)<<17u)|(((u32)(g_ts_7>>5u)&0x1u)<<22u)|(((u32)(g_ts_7>>6u)&0x1u)<<24u)|(((u32)(g_ts_7>>7u)&0x1u)<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)(g_ts_7>>14u)&0x3u)<<7u)|(((u32)(g_ts_7>>16u)&0xffu)<<10u)|(((u32)(g_ts_7>>24u)&0x1u)<<19u)|(((u32)(g_ts_7>>25u)&0xfu)<<21u)|(((u32)(g_ts_7>>29u)&0x7u)<<26u)|(((u32)(g_ts_7>>32u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)(g_ts_7>>36u)&0x1u)<<3u)|(((u32)(g_ts_7>>37u)&0x3u)<<5u)|(((u32)(g_ts_7>>39u)&0x1u)<<8u)|(((u32)(g_ts_7>>40u)&0x1u)<<11u)|(((u32)(g_ts_7>>41u)&0x3u)<<14u)|(((u32)(g_ts_7>>43u)&0x3u)<<17u)|(((u32)(g_ts_7>>45u)&0x1u)<<20u)|(((u32)(g_ts_7>>46u)&0x1u)<<22u)|(((u32)(g_ts_7>>47u)&0xfu)<<24u)|(((u32)(g_ts_7>>51u)&0x1u)<<29u)|(((u32)(g_ts_7>>52u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)(g_ts_7>>62u)&0x3u)<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)(g_ts_8>>6u)&0x3ffu)<<19u)|(((u32)(g_ts_8>>16u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)(g_ts_8>>27u)&0xfffffu)<<10u)|(((u32)(g_ts_8>>47u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void){g_in_A17=(((u32)(g_ts_9>>16u)&0x1u)<<1u)|(((u32)(g_ts_9>>17u)&0x1u)<<3u)|(((u32)(g_ts_9>>18u)&0x1u)<<5u)|(((u32)(g_ts_9>>19u)&0x1u)<<8u)|(((u32)(g_ts_9>>20u)&0x1u)<<11u)|(((u32)(g_ts_9>>21u)&0x7u)<<13u)|(((u32)(g_ts_9>>24u)&0x1u)<<17u)|(((u32)(g_ts_9>>25u)&0x1u)<<22u)|(((u32)(g_ts_9>>26u)&0x1u)<<24u)|(((u32)(g_ts_9>>27u)&0x1u)<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)(g_ts_9>>34u)&0x3u)<<7u)|(((u32)(g_ts_9>>36u)&0xffu)<<10u)|(((u32)(g_ts_9>>44u)&0x1u)<<19u)|(((u32)(g_ts_9>>45u)&0xfu)<<21u)|(((u32)(g_ts_9>>49u)&0x7u)<<26u)|(((u32)(g_ts_9>>52u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)(g_ts_9>>56u)&0x1u)<<3u)|(((u32)(g_ts_9>>57u)&0x3u)<<5u)|(((u32)(g_ts_9>>59u)&0x1u)<<8u)|(((u32)(g_ts_9>>60u)&0x1u)<<11u)|(((u32)(g_ts_9>>61u)&0x3u)<<14u)|(((u32)(g_ts_9>>63u)&0x1u)<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)(g_ts_10>>1u)&0x1u)<<20u)|(((u32)(g_ts_10>>2u)&0x1u)<<22u)|(((u32)(g_ts_10>>3u)&0xfu)<<24u)|(((u32)(g_ts_10>>7u)&0x1u)<<29u)|(((u32)(g_ts_10>>8u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)(g_ts_10>>18u)&0xffu)<<10u)|(((u32)(g_ts_10>>26u)&0x3ffu)<<19u)|(((u32)(g_ts_10>>36u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)(g_ts_10>>47u)&0x1ffffu)<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)(g_ts_11>>3u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void){g_in_A17=(((u32)(g_ts_11>>36u)&0x1u)<<1u)|(((u32)(g_ts_11>>37u)&0x1u)<<3u)|(((u32)(g_ts_11>>38u)&0x1u)<<5u)|(((u32)(g_ts_11>>39u)&0x1u)<<8u)|(((u32)(g_ts_11>>40u)&0x1u)<<11u)|(((u32)(g_ts_11>>41u)&0x7u)<<13u)|(((u32)(g_ts_11>>44u)&0x1u)<<17u)|(((u32)(g_ts_11>>45u)&0x1u)<<22u)|(((u32)(g_ts_11>>46u)&0x1u)<<24u)|(((u32)(g_ts_11>>47u)&0x1u)<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)(g_ts_11>>54u)&0x3u)<<7u)|(((u32)(g_ts_11>>56u)&0xffu)<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)(g_ts_12>>1u)&0xfu)<<21u)|(((u32)(g_ts_12>>5u)&0x7u)<<26u)|(((u32)(g_ts_12>>8u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)(g_ts_12>>12u)&0x1u)<<3u)|(((u32)(g_ts_12>>13u)&0x3u)<<5u)|(((u32)(g_ts_12>>15u)&0x1u)<<8u)|(((u32)(g_ts_12>>16u)&0x1u)<<11u)|(((u32)(g_ts_12>>17u)&0x3u)<<14u)|(((u32)(g_ts_12>>19u)&0x3u)<<17u)|(((u32)(g_ts_12>>21u)&0x1u)<<20u)|(((u32)(g_ts_12>>22u)&0x1u)<<22u)|(((u32)(g_ts_12>>23u)&0xfu)<<24u)|(((u32)(g_ts_12>>27u)&0x1u)<<29u)|(((u32)(g_ts_12>>28u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)(g_ts_12>>38u)&0xffu)<<10u)|(((u32)(g_ts_12>>46u)&0x3ffu)<<19u)|(((u32)(g_ts_12>>56u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)(g_ts_13>>3u)&0xfffffu)<<10u)|(((u32)(g_ts_13>>23u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void){g_in_A17=(((u32)(g_ts_13>>56u)&0x1u)<<1u)|(((u32)(g_ts_13>>57u)&0x1u)<<3u)|(((u32)(g_ts_13>>58u)&0x1u)<<5u)|(((u32)(g_ts_13>>59u)&0x1u)<<8u)|(((u32)(g_ts_13>>60u)&0x1u)<<11u)|(((u32)(g_ts_13>>61u)&0x7u)<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)(g_ts_14>>1u)&0x1u)<<22u)|(((u32)(g_ts_14>>2u)&0x1u)<<24u)|(((u32)(g_ts_14>>3u)&0x1u)<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)(g_ts_14>>10u)&0x3u)<<7u)|(((u32)(g_ts_14>>12u)&0xffu)<<10u)|(((u32)(g_ts_14>>20u)&0x1u)<<19u)|(((u32)(g_ts_14>>21u)&0xfu)<<21u)|(((u32)(g_ts_14>>25u)&0x7u)<<26u)|(((u32)(g_ts_14>>28u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)(g_ts_14>>32u)&0x1u)<<3u)|(((u32)(g_ts_14>>33u)&0x3u)<<5u)|(((u32)(g_ts_14>>35u)&0x1u)<<8u)|(((u32)(g_ts_14>>36u)&0x1u)<<11u)|(((u32)(g_ts_14>>37u)&0x3u)<<14u)|(((u32)(g_ts_14>>39u)&0x3u)<<17u)|(((u32)(g_ts_14>>41u)&0x1u)<<20u)|(((u32)(g_ts_14>>42u)&0x1u)<<22u)|(((u32)(g_ts_14>>43u)&0xfu)<<24u)|(((u32)(g_ts_14>>47u)&0x1u)<<29u)|(((u32)(g_ts_14>>48u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)(g_ts_14>>58u)&0x3fu)<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)(g_ts_15>>2u)&0x3ffu)<<19u)|(((u32)(g_ts_15>>12u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)(g_ts_15>>23u)&0xfffffu)<<10u)|(((u32)(g_ts_15>>43u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void){g_in_A17=(((u32)(g_ts_16>>12u)&0x1u)<<1u)|(((u32)(g_ts_16>>13u)&0x1u)<<3u)|(((u32)(g_ts_16>>14u)&0x1u)<<5u)|(((u32)(g_ts_16>>15u)&0x1u)<<8u)|(((u32)(g_ts_16>>16u)&0x1u)<<11u)|(((u32)(g_ts_16>>17u)&0x7u)<<13u)|(((u32)(g_ts_16>>20u)&0x1u)<<17u)|(((u32)(g_ts_16>>21u)&0x1u)<<22u)|(((u32)(g_ts_16>>22u)&0x1u)<<24u)|(((u32)(g_ts_16>>23u)&0x1u)<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)(g_ts_16>>30u)&0x3u)<<7u)|(((u32)(g_ts_16>>32u)&0xffu)<<10u)|(((u32)(g_ts_16>>40u)&0x1u)<<19u)|(((u32)(g_ts_16>>41u)&0xfu)<<21u)|(((u32)(g_ts_16>>45u)&0x7u)<<26u)|(((u32)(g_ts_16>>48u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)(g_ts_16>>52u)&0x1u)<<3u)|(((u32)(g_ts_16>>53u)&0x3u)<<5u)|(((u32)(g_ts_16>>55u)&0x1u)<<8u)|(((u32)(g_ts_16>>56u)&0x1u)<<11u)|(((u32)(g_ts_16>>57u)&0x3u)<<14u)|(((u32)(g_ts_16>>59u)&0x3u)<<17u)|(((u32)(g_ts_16>>61u)&0x1u)<<20u)|(((u32)(g_ts_16>>62u)&0x1u)<<22u)|(((u32)(g_ts_16>>63u)&0x1u)<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)(g_ts_17>>3u)&0x1u)<<29u)|(((u32)(g_ts_17>>4u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)(g_ts_17>>14u)&0xffu)<<10u)|(((u32)(g_ts_17>>22u)&0x3ffu)<<19u)|(((u32)(g_ts_17>>32u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)(g_ts_17>>43u)&0xfffffu)<<10u)|(((u32)(g_ts_17>>63u)&0x1u)<<31u);g_in_AL15=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void){g_in_A17=(((u32)(g_ts_18>>32u)&0x1u)<<1u)|(((u32)(g_ts_18>>33u)&0x1u)<<3u)|(((u32)(g_ts_18>>34u)&0x1u)<<5u)|(((u32)(g_ts_18>>35u)&0x1u)<<8u)|(((u32)(g_ts_18>>36u)&0x1u)<<11u)|(((u32)(g_ts_18>>37u)&0x7u)<<13u)|(((u32)(g_ts_18>>40u)&0x1u)<<17u)|(((u32)(g_ts_18>>41u)&0x1u)<<22u)|(((u32)(g_ts_18>>42u)&0x1u)<<24u)|(((u32)(g_ts_18>>43u)&0x1u)<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)(g_ts_18>>50u)&0x3u)<<7u)|(((u32)(g_ts_18>>52u)&0xffu)<<10u)|(((u32)(g_ts_18>>60u)&0x1u)<<19u)|(((u32)(g_ts_18>>61u)&0x7u)<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)(g_ts_19>>1u)&0x7u)<<26u)|(((u32)(g_ts_19>>4u)&0x3u)<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)(g_ts_19>>8u)&0x1u)<<3u)|(((u32)(g_ts_19>>9u)&0x3u)<<5u)|(((u32)(g_ts_19>>11u)&0x1u)<<8u)|(((u32)(g_ts_19>>12u)&0x1u)<<11u)|(((u32)(g_ts_19>>13u)&0x3u)<<14u)|(((u32)(g_ts_19>>15u)&0x3u)<<17u)|(((u32)(g_ts_19>>17u)&0x1u)<<20u)|(((u32)(g_ts_19>>18u)&0x1u)<<22u)|(((u32)(g_ts_19>>19u)&0xfu)<<24u)|(((u32)(g_ts_19>>23u)&0x1u)<<29u)|(((u32)(g_ts_19>>24u)&0x1u)<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)(g_ts_19>>34u)&0xffu)<<10u)|(((u32)(g_ts_19>>42u)&0x3ffu)<<19u)|(((u32)(g_ts_19>>52u)&0x3u)<<30u);g_in_ER15=((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)(g_ts_19>>63u)&0x1u)<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)(g_ts_20>>19u)&0x1u)<<31u);g_in_AL15=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(g_p1_n_f14<P1_CAP_F14&&!g_p1_win_done){
g_p1_n_f14++;
turboshake128_block_1344();
g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;
g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;
g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;
g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;
g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;
g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;
g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;
g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;
g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;
g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;
g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;
g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);
if(phase1_close_f14_survivor())g_p1_win_done=1u;
}
}
LOCAL_NOINLINE void dfs_f13_b24(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_24_01000000(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_24(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_25(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_26(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_27(rx1,cw);
if(rx2>>7u){
g_win_f13_ex++;
u32 rx3=bool_f13_step_w_28(rx2,cw);
if(rx3>>7u){
g_win_f13_ex++;
u32 rx4=bool_f13_step_w_29(rx3,cw);
if(rx4>>7u){
g_win_f13_ex++;
u32 rx5=bool_f13_step_w_30(rx4,cw);
if(rx5>>7u){
g_win_f13_ex++;
u32 rx6=bool_f13_step_w_31(rx5,cw);
if(rx6>>7u){
g_f14_win_w14=cw;f13_leaf_v13();
}
}
}
}
}
}
}
}
cw=bool_tog_01000000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b20(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_20_88100000(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_20(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_21(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_22(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_23(rx1,cw);
if(rx2>>7u){
dfs_f13_b24(rx2,cw);
}
}
}
}
cw=bool_tog_88100000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b18(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_18_00240000(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_18(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_19(r,cw);
if(rx0>>7u){
dfs_f13_b20(rx0,cw);
}
}
cw=bool_tog_00240000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b14(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_14_00004000(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_14(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_15(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_16(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_17(rx1,cw);
if(rx2>>7u){
dfs_f13_b18(rx2,cw);
}
}
}
}
cw=bool_tog_00004000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b7(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_7_00000080(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_7(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_8(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_9(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_10(rx1,cw);
if(rx2>>7u){
g_win_f13_ex++;
u32 rx3=bool_f13_step_w_11(rx2,cw);
if(rx3>>7u){
g_win_f13_ex++;
u32 rx4=bool_f13_step_w_12(rx3,cw);
if(rx4>>7u){
g_win_f13_ex++;
u32 rx5=bool_f13_step_w_13(rx4,cw);
if(rx5>>7u){
dfs_f13_b14(rx5,cw);
}
}
}
}
}
}
}
cw=bool_tog_00000080(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b3(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_3_00000008(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_3(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_4(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_5(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_6(rx1,cw);
if(rx2>>7u){
dfs_f13_b7(rx2,cw);
}
}
}
}
cw=bool_tog_00000008(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b2(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_2_44000004(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_2(st,br);
if(r>>7u){
dfs_f13_b3(r,cw);
}
cw=bool_tog_44000004(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b1(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_1_20200102(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_1(st,br);
if(r>>7u){
dfs_f13_b2(r,cw);
}
cw=bool_tog_20200102(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w14){
g_win_f13_p++;
u32 cw=bool_snap0_0_10200001(w14);
u32 br=0u;
do{
u32 r=bool_f13_step_0(st,br);
if(r>>7u){
dfs_f13_b1(r,cw);
}
cw=bool_tog_10200001(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void eq17_leaf_v13(void){
u32 cw15=g_leaf_w15,cw16=g_leaf_w16;
g_win_eq17++;
u32 EL12=g_p1_o.cEL12-cw16,ER12=g_p1_o.cER12-cw16;
u32 AL8=g_p1_o.cAL8-cw16,AR8=g_p1_o.cAR8-cw16;
u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&EL12),ER11_b=g_p1_o.EL11_cR-(g_p1_o.ne14R&ER12);
u32 T1_11_cL=0u-g_p1_o.bA7L,T1_11_cR=0u-g_p1_o.bA7R;
u32 T1_11_L=T1_11_cL-(g_p1_o.a109xL&AL8),T1_11_R=T1_11_cR-(g_p1_o.a109xR&AR8);
u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;
u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;
u32 T1_10_L=g_out_T1_10_Lb-MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R=g_out_T1_10_Rb-MAJ(g_p1_o.AR9,AR8,AR7);
u32 CE10_L=g_out_CE10_Lb-CH(g_p1_o.EL13,EL12,EL11),CE10_R=g_out_CE10_Rb-CH(g_p1_o.ER13,ER12,ER11);
g_f14_rhs14=((g_p1_o.AR9-g_p1_o.AL9)-(bool_S0_64(AR8)-bool_S0_64(AL8)))
-((g_out_T1_13_R-g_out_T1_13_L)-(bool_S1_64(ER12)-bool_S1_64(EL12))-R42_DW13);
g_f14_ca1=CE10_R-T1_10_R-R42_DW14;g_f14_ca2=CE10_L-T1_10_L;
g_f14_ce1=CE10_R-R42_DW14;g_f14_ce2=CE10_L;
g_f14_mar_b=AR8&AR7;g_f14_mar_x=AR8^AR7;
g_f14_mal_b=AL8&AL7;g_f14_mal_x=AL8^AL7;
g_f14_cer_b=ER12&ER11;g_f14_cer_e=~ER12;
g_f14_cel_b=EL12&EL11;g_f14_cel_e=~EL12;
g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;
g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;
dfs_f13_b0(0x30u,0x78ce0004u);
}
LOCAL_NOINLINE void dfs_L_b31(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);
if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_30(g_p1_o,cm_in,cx_in,w15,w16);
u32 p0=bool_pre16_chk_31(g_p1_o,cs,w16);
u32 qd=bool_post15_chk_dual_pack_31(g_p1_o,cs,p0);
u32 cw15=bool_snap0_31_80000000(w15);
u32 br=0u;
do{
if((qd>>16u)&1u){
g_leaf_w15=cw15;g_leaf_w16=w16;eq17_leaf_v13();
}
qd=bool_adv_q(qd);
cw15=bool_tog_80000000(cw15);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b30(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_30(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_30(g_p1_o,cs,w15);
u32 cw16=bool_snap0_30_40000000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_30(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b31(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_40000000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b27(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);
if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w15,w16);
u32 p0=bool_pre16_chk_27(g_p1_o,cs,w16);
u32 qd=bool_post15_chk_dual_pack_27(g_p1_o,cs,p0);
u32 cw15=bool_snap0_27_08000000(w15);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_27(g_p1_o,cm,cx,cw15,w16);
u32 px0=bool_pre16_chk_28(g_p1_o,csx0,w16);
u32 qx0=bool_post15_chk1_28(g_p1_o,csx0,px0,cw15);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_28(g_p1_o,mx0,xx0,cw15,w16);
u32 px1=bool_pre16_chk_29(g_p1_o,csx1,w16);
u32 qx1=bool_post15_chk1_29(g_p1_o,csx1,px1,cw15);
if((qx1>>8u)&1u){
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_L_b30(mx1,xx1,cw15,w16);
}
}
}
qd=bool_adv_q(qd);
cw15=bool_tog_08000000(cw15);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b26(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_25(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_26(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_26(g_p1_o,cs,w15);
u32 cw16=bool_snap0_26_04000000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_26(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b27(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_04000000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b24(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_24(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_24(g_p1_o,cs,w15);
u32 cw16=bool_snap0_24_01000000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_24(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w15,cw16);
u32 px0=bool_pre16_chk_25(g_p1_o,csx0,cw16);
u32 qx0=bool_post15_chk1_25(g_p1_o,csx0,px0,w15);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b26(mx0,xx0,w15,cw16);
}
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_01000000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b23(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);
if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_22(g_p1_o,cm_in,cx_in,w15,w16);
u32 p0=bool_pre16_chk_23(g_p1_o,cs,w16);
u32 qd=bool_post15_chk_dual_pack_23(g_p1_o,cs,p0);
u32 cw15=bool_snap0_23_00800000(w15);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b24(cm,cx,cw15,w16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00800000(cw15);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b22(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_22(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_22(g_p1_o,cs,w15);
u32 cw16=bool_snap0_22_00400000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_22(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b23(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00400000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b20(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_19(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_20(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_20(g_p1_o,cs,w15);
u32 cw16=bool_snap0_20_00100000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_20(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_20(g_p1_o,cm,cx,w15,cw16);
u32 px0=bool_pre16_chk_21(g_p1_o,csx0,cw16);
u32 qx0=bool_post15_chk1_21(g_p1_o,csx0,px0,w15);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b22(mx0,xx0,w15,cw16);
}
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00100000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b19(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_18(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_19(g_p1_o,cs);
u32 qctx=bool_post15_qctx_19(g_p1_o,cs,pd);
u32 cw16=bool_snap0_19_00080000(w16);
u32 cw15_0=bool_snap0_19_00080000(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_19(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b20(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00080000(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00080000(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b18(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_18(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_18(g_p1_o,cs,w15);
u32 cw16=bool_snap0_18_00040000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_18(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b19(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00040000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b16(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);
if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w15,w16);
u32 p0=bool_pre16_chk_16(g_p1_o,cs,w16);
u32 qd=bool_post15_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw15=bool_snap0_16_00010000(w15);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_16(g_p1_o,cm,cx,cw15,w16);
u32 px0=bool_pre16_chk_17(g_p1_o,csx0,w16);
u32 qx0=bool_post15_chk1_17(g_p1_o,csx0,px0,cw15);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b18(mx0,xx0,cw15,w16);
}
}
qd=bool_adv_q(qd);
cw15=bool_tog_00010000(cw15);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b15(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_14(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_15(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_15(g_p1_o,cs,w15);
u32 cw16=bool_snap0_15_00008000(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_15(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b16(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00008000(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b13(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_13(g_p1_o,cs);
u32 qctx=bool_post15_qctx_13(g_p1_o,cs,pd);
u32 cw16=bool_snap0_13_10002000(w16);
u32 cw15_0=bool_snap0_13_00002000(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_13(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc36(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw15,cw16);
u32 px0=bool_pre16_chk_14(g_p1_o,csx0,cw16);
u32 qx0=bool_post15_chk1_14(g_p1_o,csx0,px0,cw15);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b15(mx0,xx0,cw15,cw16);
}
}
qd=bool_adv_q(qd);
cw15=bool_tog_00002000(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_10002000(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b12(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_12(g_p1_o,cs);
u32 qctx=bool_post15_qctx_12(g_p1_o,cs,pd);
u32 cw16=bool_snap0_12_00011000(w16);
u32 cw15_0=bool_snap0_12_00001000(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_12(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b13(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00001000(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00011000(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b11(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_11(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_11(g_p1_o,cs,w15);
u32 cw16=bool_snap0_11_00000800(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_11(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b12(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000800(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b10(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_10(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_10(g_p1_o,cs,w15);
u32 cw16=bool_snap0_10_80084400(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_10(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b11(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_80084400(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b9(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_9(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_9(g_p1_o,cs,w15);
u32 cw16=bool_snap0_9_00000200(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_9(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b10(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000200(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b8(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_8(g_p1_o,cs);
u32 qctx=bool_post15_qctx_8(g_p1_o,cs,pd);
u32 cw16=bool_snap0_8_20100100(w16);
u32 cw15_0=bool_snap0_8_20000100(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_8(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b9(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_20000100(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_20100100(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b7(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p16_lo=bool_lfsr4(g_p1_p16_lo);
if(bool_eq4_1(g_p1_p16_lo))g_p1_p16_hi=bool_inc36(g_p1_p16_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_7(g_p1_o,cs);
u32 pctx=bool_post15_p16ctx_7(g_p1_o,cs,w15);
u32 cw16=bool_snap0_7_00000080(w16);
u32 br=0u;
do{
u32 q0=bool_post15_chk1_p16_7(g_p1_o,cs,pd,pctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b8(cm,cx,w15,cw16);
}
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000080(cw16);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b6(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_6(g_p1_o,cs);
u32 qctx=bool_post15_qctx_6(g_p1_o,cs,pd);
u32 cw16=bool_snap0_6_00811040(w16);
u32 cw15_0=bool_snap0_6_00000040(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_6(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b7(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00000040(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00811040(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b5(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_5(g_p1_o,cs);
u32 qctx=bool_post15_qctx_5(g_p1_o,cs,pd);
u32 cw16=bool_snap0_5_00000020(w16);
u32 cw15_0=bool_snap0_5_44008020(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_5(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b6(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_44008020(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000020(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b4(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);
if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc36(g_p1_p15_hi);
u32 cs=bool_slice1_carry_3(g_p1_o,cm_in,cx_in,w15,w16);
u32 p0=bool_pre16_chk_4(g_p1_o,cs,w16);
u32 qd=bool_post15_chk_dual_pack_4(g_p1_o,cs,p0);
u32 cw15=bool_snap0_4_00000010(w15);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b5(cm,cx,cw15,w16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00000010(cw15);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b3(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_3(g_p1_o,cs);
u32 qctx=bool_post15_qctx_3(g_p1_o,cs,pd);
u32 cw16=bool_snap0_3_00000008(w16);
u32 cw15_0=bool_snap0_3_00000008(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_3(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b4(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00000008(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000008(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b2(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_2(g_p1_o,cs);
u32 qctx=bool_post15_qctx_2(g_p1_o,cs,pd);
u32 cw16=bool_snap0_2_00000004(w16);
u32 cw15_0=bool_snap0_2_00000004(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_2(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b3(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00000004(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000004(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b1(u32 cm_in,u32 cx_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w15,w16);
u32 pd=bool_pre16_chk_dual_1(g_p1_o,cs);
u32 qctx=bool_post15_qctx_1(g_p1_o,cs,pd);
u32 cw16=bool_snap0_1_00000002(w16);
u32 cw15_0=bool_snap0_1_00000002(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_1(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b2(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_00000002(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00000002(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b0(u32 cs_in,u32 w15,u32 w16){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);
u32 cs=cs_in;
u32 pd=bool_pre16_chk_dual_0(g_p1_o,cs);
u32 qctx=bool_post15_qctx_0(g_p1_o,cs,pd);
u32 cw16=bool_snap0_0_00200015(w16);
u32 cw15_0=bool_snap0_0_10020001(w15);
u32 b1=0u;
do{
u32 qd=bool_post15_chk_dual_q_0(g_p1_o,cs,pd,qctx);
u32 cw15=cw15_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b1(cm,cx,cw15,cw16);
}
qd=bool_adv_q(qd);
cw15=bool_tog_10020001(cw15);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw16=bool_tog_00200015(cw16);
b1=bool_bit_flip1(b1);
}while(b1);
}
ALWAYS_INLINE void bool_eval_outer_r42(void){
u32 A18=g_pp_A_top,E18=g_pp_E_top;
u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;
u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;
u32 A17=g_in_A17|RING_APM|CG25_C0V;
u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;
u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);
u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;
u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);
u32 AL15=g_in_AL15,AR15=AL15^B31_DK;
u32 a18s=A18-bool_S0_64(A17);
u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;
u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);
u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);
u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;
u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;
u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^0x80000200u);
u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;
u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;
u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;
u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));
u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));
u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;
u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;
u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;
u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;
u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));
u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));
u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));
u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));
u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));
u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;
u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));
u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));
u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;
u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;
u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));
u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));
u32 s1_er15=bool_S1_64(ER15);
u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);
u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);
u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);
u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);
g_out_AL10=AL10;g_out_AR10=AR10;
g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;
g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;
g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;
g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;
g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);
g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);
g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;
g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;
g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;
g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;
g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
g_p1_o.rhs15=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);
}
LOCAL_NOINLINE void phase1_eval_outer(void){
bool_eval_outer_r42();
dfs_L_b0(P1_CS_INIT_V3,0x4557d4dbu,0x020a1555u);
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p15_hi >= P1_SUB_CAP_P17_HI || \
g_win_p16_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_q_lo=1u;g_p1_p15_lo=1u;g_p1_p16_lo=1u;g_p1_ex1_lo=1u;
g_win_q_hi=0ULL;g_win_p15_hi=0ULL;g_win_p16_hi=0ULL;g_win_ex1_hi=0ULL;
g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();
g_p1_q_hi=0u;g_p1_p15_hi=0ULL;g_p1_p16_hi=0ULL;g_p1_ex1_hi=0ULL;
bool_unpack_r42_outer_0();phase1_eval_outer();
bool_unpack_r42_outer_1();phase1_eval_outer();
bool_unpack_r42_outer_2();phase1_eval_outer();
bool_unpack_r42_outer_3();phase1_eval_outer();
bool_unpack_r42_outer_4();phase1_eval_outer();
bool_unpack_r42_outer_5();phase1_eval_outer();
bool_unpack_r42_outer_6();phase1_eval_outer();
bool_unpack_r42_outer_7();phase1_eval_outer();
bool_unpack_r42_outer_8();phase1_eval_outer();
g_win_q_hi+=(u64)g_p1_q_hi;
g_win_p15_hi+=g_p1_p15_hi;
g_win_p16_hi+=g_p1_p16_hi;
g_win_ex1_hi+=g_p1_ex1_hi;
}
}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){
g_p1_n_f14=0ULL;g_p1_win_done=0u;
g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();
}
return g_p1_win_done;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();/*full P1_G_WIN limit charged;no early-stop discount*/
lo++;
if(lo==0ULL)hi++;
}
return(g_ncores>0u)?1u:0u;
}
ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x,u32 y16){return x+y16;}
ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
ALWAYS_INLINE u32 bool_chk1_w6_lo10(u32 a3,u32 b42,u32 a42,u32 cg,u32 mb,u32 mx,u32 cb,u32 cx,u32 c6){
u32 m10=0x3FFu;
u32 sg_s=(a42&m10)+(cg&m10),csg0=(sg_s>>10u)&1u,sg0=sg_s&m10;
u32 mj0=(mb^(mx&a3))&m10,ch0=(cb^(cx&sg0))&m10;
u32 t1_s=(c6&m10)+((~b42)&m10)+1u,ct1_0=(t1_s>>10u)&1u,t1_0=t1_s&m10;
u32 t2_s=t1_0+mj0,ct2_0=(t2_s>>10u)&1u,t2_0=t2_s&m10;
u32 w_s=t2_0+((~ch0)&m10)+1u,ct3_0=(w_s>>10u)&1u,w0=w_s&m10;
u32 pass10=((w0>>7u)&(w0>>9u))&1u;
return(pass10<<14u)|(csg0<<13u)|(ct1_0<<12u)|(ct2_0<<11u)|(ct3_0<<10u)|w0;}
ALWAYS_INLINE u32 bool_chk1_w6_hi8(u32 st10,u32 a3,u32 b42,u32 a42,u32 cg,u32 mb,u32 mx,u32 cb,u32 cx,u32 c6){
u32 m8=0xFFu,w0=st10&0x3FFu;
u32 csg0=(st10>>13u)&1u,ct1_0=(st10>>12u)&1u,ct2_0=(st10>>11u)&1u,ct3_0=(st10>>10u)&1u;
u32 sg_s=((a42>>10u)&m8)+((cg>>10u)&m8)+csg0,csg1=(sg_s>>8u)&1u,sg1=sg_s&m8;
u32 mj1=((mb^(mx&a3))>>10u)&m8,ch1=((cb>>10u)^((cx>>10u)&sg1))&m8;
u32 t1_s=((c6>>10u)&m8)+(((~b42)>>10u)&m8)+ct1_0,ct1_1=(t1_s>>8u)&1u,t1_1=t1_s&m8;
u32 t2_s=t1_1+mj1+ct2_0,ct2_1=(t2_s>>8u)&1u,t2_1=t2_s&m8;
u32 w_s=t2_1+((~ch1)&m8)+ct3_0,ct3_1=(w_s>>8u)&1u,w1=w_s&m8;
u32 fail18=(((~w1)>>4u)|(((w1>>5u)^(w0>>5u))^1u)|(((w1>>7u)^(w0>>0u))^1u))&1u;
return((fail18^1u)<<12u)|(csg1<<11u)|(ct1_1<<10u)|(ct2_1<<9u)|(ct3_1<<8u)|w1;}
ALWAYS_INLINE u32 bool_chk1_w6_hi14(u32 st10,u32 st18,u32 a3,u32 b42,u32 a42,u32 cg,u32 mb,u32 mx,u32 cb,u32 cx,u32 c6){
u32 m14=0x3FFFu,w0=st10&0x3FFu,w1=st18&0xFFu;
u32 csg1=(st18>>11u)&1u,ct1_1=(st18>>10u)&1u,ct2_1=(st18>>9u)&1u,ct3_1=(st18>>8u)&1u;
u32 sg2=(((a42>>18u)&m14)+((cg>>18u)&m14)+csg1)&m14;
u32 mj2=((mb^(mx&a3))>>18u)&m14,ch2=((cb>>18u)^((cx>>18u)&sg2))&m14;
u32 t1_2=(((c6>>18u)&m14)+(((~b42)>>18u)&m14)+ct1_1)&m14;
u32 t2_2=(t1_2+mj2+ct2_1)&m14,w2=(t2_2+((~ch2)&m14)+ct3_1)&m14;
u32 w=w0|(w1<<10u)|(w2<<18u);
u32 b=(w>>20u)|((~w)>>18u)|((~w)>>24u)|((w>>8u)^(w>>29u)^1u)|((w>>10u)^(w>>21u)^1u)|((w>>10u)^(w>>25u)^1u)|((w>>5u)^(w>>10u)^(w>>22u)^(w>>26u));
u32 u_or=((~w)>>27u)|((~w)>>31u);
b|=(((w>>22u)&((w>>1u)|(w>>5u)|((~w)>>10u)|(w>>11u)|u_or))|((w>>10u)&u_or));
return(b&1u)^1u;}
ALWAYS_INLINE u32 bool_popcnt24(u32 x){
u32 c=(x&0x555555u)+((x>>1u)&0x555555u);
c=(c&0x333333u)+((c>>2u)&0x333333u);
c=(c&0x0F0F0Fu)+((c>>4u)&0x0F0F0Fu);
return(c+(c>>8u)+(c>>16u))&0x1Fu;}
ALWAYS_INLINE u32 bool_pack8_any(u32 hm0,u32 lv0,u32 open_bit){
return(hm0&lv0)&(open_bit?0xFFu:0u);}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1,u32 ci){
u32 s6_0=g_c_S6_0[ci].v,s6_1=g_c_S6_1[ci].v,s6_2=g_c_S6_2[ci].v,s6_3=g_c_S6_3[ci].v;
u32 s6_4=g_c_S6_4[ci].v,s6_5=g_c_S6_5[ci].v,s6_6=g_c_S6_6[ci].v,s6_7=g_c_S6_7[ci].v;
u32 wl6=g_c_WL_6[ci].v,wl7=g_c_WL_7[ci].v;
u32 w16_core=g_c_W16[ci].v,dw7_core=g_c_DW7[ci].v;
u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);
u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml,mr;
#define R42_BACK_STEP(rk, kval, tgt) do { \
u32 t2=S0(sa)+MAJ(sa,sb,sc);\
u32 t1=(tgt)-t2;\
u32 wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));\
}while(0)
R42_BACK_STEP(0,SHA256_K_0,a4);
R42_BACK_STEP(1,SHA256_K_1,a5);
R42_BACK_STEP(2,SHA256_K_2,a6);
R42_BACK_STEP(3,SHA256_K_3,a7);
R42_BACK_STEP(4,SHA256_K_4,a8);
R42_BACK_STEP(5,SHA256_K_5,a9);
#undef R42_BACK_STEP
u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg);
u32 d_w7=s6_6-sg;
u32 w6p=wl6+d_w6;
u32 w7p=wl7+d_w7;
if(ds0_add(w6p,R42_DW6)!=R42_NEG_DW14)return 0u;
if(ds0_add(w7p,dw7_core)!=R42_T7_WT1)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+R42_DW6;
ml.w[7]=w7p;mr.w[7]=w7p+dw7_core;
ml.w[8]=g_c_WL_8[ci].v;mr.w[8]=g_c_WR_8[ci].v;
ml.w[9]=g_c_WL_9[ci].v;mr.w[9]=g_c_WR_9[ci].v;
ml.w[10]=g_c_WL_10[ci].v;mr.w[10]=g_c_WR_10[ci].v;
u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
ml.w[11]=g_c_WL_11[ci].v;mr.w[11]=ml.w[11]+dw11_k;
ml.w[12]=g_c_WL_12[ci].v;mr.w[12]=ml.w[12]+R42_DW12;
ml.w[13]=g_c_WL_13[ci].v;mr.w[13]=ml.w[13]+R42_DW13;
ml.w[14]=g_c_WL_14[ci].v;mr.w[14]=ml.w[14]+R42_DW14;
ml.w[15]=g_c_WL_15[ci].v;mr.w[15]=ml.w[15]+R42_DW15;
u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
if(w16!=w16_core)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
u32 dw17_k=w17^R42_W17_L;
if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u;
u32 b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
u32 dw17_a=w17-R42_W17_L;
u32 a17_v=g_c_L17_0[ci].v+dw17_a,e17_v=g_c_L17_4[ci].v+dw17_a;
u32 t1_18v=g_c_L17_7[ci].v+S1(e17_v)+CH(e17_v,g_c_L17_5[ci].v,g_c_L17_6[ci].v)+SHA256_K_18;
u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1[ci].v,g_c_L17_2[ci].v);
u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3[ci].v+t1_18v;
u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-R42_DW13))return 0u;
if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
g_macro_n_g1++;
state8_t hl=compress42_reg(cv1,ml);
state8_t hr=compress42_reg(cv1,mr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
u32 neq_m=(ml.w[6]^mr.w[6])|(ml.w[7]^mr.w[7])|(ml.w[8]^mr.w[8])|(ml.w[9]^mr.w[9])|(ml.w[10]^mr.w[10])|(ml.w[11]^mr.w[11])|(ml.w[12]^mr.w[12])|(ml.w[13]^mr.w[13])|(ml.w[14]^mr.w[14])|(ml.w[15]^mr.w[15]);
if(diff!=0u||neq_m==0u)return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r42_out_m0[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r42_out_m1[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r42_out_m0[64u+4u*(i)],ml.w[(i)]);\
store_u32_be(&g_r42_out_m1[64u+4u*(i)],mr.w[(i)]);\
}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);
OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);
OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r42_found=1u;
return 1u;
}
LOCAL_NOINLINE u32 check_w7_hits_r42(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,
u32 e42,u32 f42,u32 g42,u32 h42,u64 hm_lo,u64 hm_hi){
u64 m_lo=hm_lo,m_hi=hm_hi;
for(u32 ci=0u;ci<R42_MAX_CORES;ci++){
u32 bit=(ci<64u)?(u32)(m_lo&1ULL):(u32)(m_hi&1ULL);
if(ci<64u)m_lo>>=1u;else m_hi>>=1u;
if(ci<g_ncores&&bit!=0u){
if(g_macro_n_w7>=R42_CAP_W7_MACRO){g_macro_spill_any=1u;}else{g_macro_n_w7++;}
g_macro_w7_open=1u;
u32 w7p=g_c_C7B[ci].v-a42;
u32 dw7=g_c_DW7[ci].v;
if(ds0_add(w7p,dw7)==R42_T7_WT1){
u32 a3=a42+SHA256_IV_0;
u32 sg_f=a42+g_c_CGIV[ci].v;
u32 maj_f=g_c_M54B[ci].v^(g_c_M54X[ci].v&a3);
u32 ch_f=g_c_CH54B[ci].v^(g_c_CH54X[ci].v&sg_f);
u32 w6p=g_c_C6B[ci].v-b42+maj_f-ch_f;
if(ds0_add(w6p,R42_DW6)==R42_NEG_DW14){
if(g_macro_n_f67>=R42_CAP_F67_MACRO){g_macro_spill_any=1u;}else{g_macro_n_f67++;}
state8_t cv1;
cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;
cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;
cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
b0.w[15]=w15;
if(confirm_candidate_r42(b0,cv1,ci))return 1u;
}
}
}
}
return 0u;
}
#define R42_RND_MAJ_K(w, k) do { \
u32 _t1=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),(k))+(w);\
u32 _xn=a^b;\
u32 _t2=bool_S0_64(a)+((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
}while(0)
LOCAL_NOINLINE u32 run_window_r42(void){
const u32 lv0=g_p2_live_0;
turboshake128_block_1344();
blk16_t b0;
b0.w[0]=((u32)(g_ts_0));b0.w[1]=((u32)(g_ts_0>>32u));b0.w[2]=((u32)(g_ts_1));b0.w[3]=((u32)(g_ts_1>>32u));
b0.w[4]=((u32)(g_ts_2));b0.w[5]=((u32)(g_ts_2>>32u));b0.w[6]=((u32)(g_ts_3));b0.w[7]=((u32)(g_ts_3>>32u));
b0.w[8]=((u32)(g_ts_4));b0.w[9]=((u32)(g_ts_4>>32u));b0.w[10]=((u32)(g_ts_5));b0.w[11]=((u32)(g_ts_5>>32u));
b0.w[12]=((u32)(g_ts_6));b0.w[13]=((u32)(g_ts_6>>32u));b0.w[14]=((u32)(g_ts_7));
u32 w15_hi=((u32)(g_ts_7>>32u))&0xFFFF0000u;b0.w[15]=w15_hi;
u32 a15=SHA256_IV_0,b15=SHA256_IV_1,c15=SHA256_IV_2,d15=SHA256_IV_3;
u32 e15=SHA256_IV_4,f15=SHA256_IV_5,g15=SHA256_IV_6,h15=SHA256_IV_7;
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[0],SHA256_K_0);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[1],SHA256_K_1);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[2],SHA256_K_2);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[3],SHA256_K_3);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[4],SHA256_K_4);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[5],SHA256_K_5);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[6],SHA256_K_6);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[7],SHA256_K_7);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[8],SHA256_K_8);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[9],SHA256_K_9);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[10],SHA256_K_10);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[11],SHA256_K_11);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[12],SHA256_K_12);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[13],SHA256_K_13);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[14],SHA256_K_14);
u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+SHA256_K_15+w15_hi;
u32 a16_base=t1_15_base+S0(a15)+MAJ(a15,b15,c15);
u32 e16_base=d15+t1_15_base;
u32 hw16=s1(b0.w[14])+b0.w[9]+s0(b0.w[1])+b0.w[0];
u32 c17=b0.w[10]+s0(b0.w[2])+b0.w[1];
u32 hw18=s1(hw16)+b0.w[11]+s0(b0.w[3])+b0.w[2];
u32 c19=b0.w[12]+s0(b0.w[4])+b0.w[3];
u32 hw20=s1(hw18)+b0.w[13]+s0(b0.w[5])+b0.w[4];
u32 hw20_k20=hw20+SHA256_K_20;
u32 c21=b0.w[14]+s0(b0.w[6])+b0.w[5];
u32 c22p=w15_hi+s1(hw20)+s0(b0.w[7])+b0.w[6];
u32 c23=hw16+s0(b0.w[8])+b0.w[7];
u32 c24=s0(b0.w[9])+b0.w[8];
u32 c25=hw18+s0(b0.w[10])+b0.w[9];
u32 c26=s0(b0.w[11])+b0.w[10];
u32 c27=hw20+s0(b0.w[12])+b0.w[11];
u32 c28=s0(b0.w[13])+b0.w[12];
u32 c29=s0(b0.w[14])+b0.w[13];
u32 s0_w16p=s0(hw16)+w15_hi;
u32 s0_w18=s0(hw18),s0_w20=s0(hw20);
u32 c_r16=g15+SHA256_K_16+hw16;
u32 c_r17=f15+SHA256_K_17+c17;
u32 c_r18=e15+SHA256_K_18+hw18;
u32 a15_xor_b15=a15^b15,e15_xor_f15=e15^f15;
u32 cg_0=g_c_CGIV[0u].v,mb_0=g_c_M54B[0u].v,mx_0=g_c_M54X[0u].v,cb_0=g_c_CH54B[0u].v,cx_0=g_c_CH54X[0u].v,c6_0=g_c_C6B[0u].v;
u32 cg_1=g_c_CGIV[1u].v,mb_1=g_c_M54B[1u].v,mx_1=g_c_M54X[1u].v,cb_1=g_c_CH54B[1u].v,cx_1=g_c_CH54X[1u].v,c6_1=g_c_C6B[1u].v;
u32 cg_2=g_c_CGIV[2u].v,mb_2=g_c_M54B[2u].v,mx_2=g_c_M54X[2u].v,cb_2=g_c_CH54B[2u].v,cx_2=g_c_CH54X[2u].v,c6_2=g_c_C6B[2u].v;
u32 cg_3=g_c_CGIV[3u].v,mb_3=g_c_M54B[3u].v,mx_3=g_c_M54X[3u].v,cb_3=g_c_CH54B[3u].v,cx_3=g_c_CH54X[3u].v,c6_3=g_c_C6B[3u].v;
u32 cg_4=g_c_CGIV[4u].v,mb_4=g_c_M54B[4u].v,mx_4=g_c_M54X[4u].v,cb_4=g_c_CH54B[4u].v,cx_4=g_c_CH54X[4u].v,c6_4=g_c_C6B[4u].v;
u32 cg_5=g_c_CGIV[5u].v,mb_5=g_c_M54B[5u].v,mx_5=g_c_M54X[5u].v,cb_5=g_c_CH54B[5u].v,cx_5=g_c_CH54X[5u].v,c6_5=g_c_C6B[5u].v;
u32 cg_6=g_c_CGIV[6u].v,mb_6=g_c_M54B[6u].v,mx_6=g_c_M54X[6u].v,cb_6=g_c_CH54B[6u].v,cx_6=g_c_CH54X[6u].v,c6_6=g_c_C6B[6u].v;
u32 cg_7=g_c_CGIV[7u].v,mb_7=g_c_M54B[7u].v,mx_7=g_c_M54X[7u].v,cb_7=g_c_CH54B[7u].v,cx_7=g_c_CH54X[7u].v,c6_7=g_c_C6B[7u].v;
u32 cg_8=g_c_CGIV[8u].v,mb_8=g_c_M54B[8u].v,mx_8=g_c_M54X[8u].v,cb_8=g_c_CH54B[8u].v,cx_8=g_c_CH54X[8u].v,c6_8=g_c_C6B[8u].v;
u32 cg_9=g_c_CGIV[9u].v,mb_9=g_c_M54B[9u].v,mx_9=g_c_M54X[9u].v,cb_9=g_c_CH54B[9u].v,cx_9=g_c_CH54X[9u].v,c6_9=g_c_C6B[9u].v;
u32 cg_10=g_c_CGIV[10u].v,mb_10=g_c_M54B[10u].v,mx_10=g_c_M54X[10u].v,cb_10=g_c_CH54B[10u].v,cx_10=g_c_CH54X[10u].v,c6_10=g_c_C6B[10u].v;
u32 cg_11=g_c_CGIV[11u].v,mb_11=g_c_M54B[11u].v,mx_11=g_c_M54X[11u].v,cb_11=g_c_CH54B[11u].v,cx_11=g_c_CH54X[11u].v,c6_11=g_c_C6B[11u].v;
u32 cg_12=g_c_CGIV[12u].v,mb_12=g_c_M54B[12u].v,mx_12=g_c_M54X[12u].v,cb_12=g_c_CH54B[12u].v,cx_12=g_c_CH54X[12u].v,c6_12=g_c_C6B[12u].v;
u32 cg_13=g_c_CGIV[13u].v,mb_13=g_c_M54B[13u].v,mx_13=g_c_M54X[13u].v,cb_13=g_c_CH54B[13u].v,cx_13=g_c_CH54X[13u].v,c6_13=g_c_C6B[13u].v;
u32 cg_14=g_c_CGIV[14u].v,mb_14=g_c_M54B[14u].v,mx_14=g_c_M54X[14u].v,cb_14=g_c_CH54B[14u].v,cx_14=g_c_CH54X[14u].v,c6_14=g_c_C6B[14u].v;
u32 cg_15=g_c_CGIV[15u].v,mb_15=g_c_M54B[15u].v,mx_15=g_c_M54X[15u].v,cb_15=g_c_CH54B[15u].v,cx_15=g_c_CH54X[15u].v,c6_15=g_c_C6B[15u].v;
u32 cg_16=g_c_CGIV[16u].v,mb_16=g_c_M54B[16u].v,mx_16=g_c_M54X[16u].v,cb_16=g_c_CH54B[16u].v,cx_16=g_c_CH54X[16u].v,c6_16=g_c_C6B[16u].v;
u32 cg_17=g_c_CGIV[17u].v,mb_17=g_c_M54B[17u].v,mx_17=g_c_M54X[17u].v,cb_17=g_c_CH54B[17u].v,cx_17=g_c_CH54X[17u].v,c6_17=g_c_C6B[17u].v;
u32 cg_18=g_c_CGIV[18u].v,mb_18=g_c_M54B[18u].v,mx_18=g_c_M54X[18u].v,cb_18=g_c_CH54B[18u].v,cx_18=g_c_CH54X[18u].v,c6_18=g_c_C6B[18u].v;
u32 cg_19=g_c_CGIV[19u].v,mb_19=g_c_M54B[19u].v,mx_19=g_c_M54X[19u].v,cb_19=g_c_CH54B[19u].v,cx_19=g_c_CH54X[19u].v,c6_19=g_c_C6B[19u].v;
u32 cg_20=g_c_CGIV[20u].v,mb_20=g_c_M54B[20u].v,mx_20=g_c_M54X[20u].v,cb_20=g_c_CH54B[20u].v,cx_20=g_c_CH54X[20u].v,c6_20=g_c_C6B[20u].v;
u32 cg_21=g_c_CGIV[21u].v,mb_21=g_c_M54B[21u].v,mx_21=g_c_M54X[21u].v,cb_21=g_c_CH54B[21u].v,cx_21=g_c_CH54X[21u].v,c6_21=g_c_C6B[21u].v;
u32 cg_22=g_c_CGIV[22u].v,mb_22=g_c_M54B[22u].v,mx_22=g_c_M54X[22u].v,cb_22=g_c_CH54B[22u].v,cx_22=g_c_CH54X[22u].v,c6_22=g_c_C6B[22u].v;
u32 cg_23=g_c_CGIV[23u].v,mb_23=g_c_M54B[23u].v,mx_23=g_c_M54X[23u].v,cb_23=g_c_CH54B[23u].v,cx_23=g_c_CH54X[23u].v,c6_23=g_c_C6B[23u].v;
for(u32 cvi=0u;cvi<R42_WIN_DRAWS;cvi++){
u32 w15=w15_hi|cvi;
u32 a=bool_add_u32_u16(a16_base,cvi),b=a15,c=b15,d=c15;
u32 e=bool_add_u32_u16(e16_base,cvi),f=e15,g=f15,h=g15;
u32 xab=a^a15;
{u32 t1=c_r16+bool_S1_64(e)+(f15^(e&e15_xor_f15));
u32 t2=bool_S0_64(a)+((xab&a15_xor_b15)^a15);
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 s1_w15=bool_s1_54(w15),w17=s1_w15+c17;
{u32 t1=c_r17+s1_w15+bool_S1_64(e)+CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
{u32 t1=c_r18+bool_S1_64(e)+CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w19=bool_s1_54(w17)+c19;R42_RND_MAJ_K(w19,SHA256_K_19);
{u32 t1=h+bool_S1_64(e)+CH(e,f,g)+hw20_k20;
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w21=bool_s1_54(w19)+c21;R42_RND_MAJ_K(w21,SHA256_K_21);
u32 w22=bool_add_u32_u16(c22p,cvi);R42_RND_MAJ_K(w22,SHA256_K_22);
u32 w23=bool_s1_54(w21)+c23;R42_RND_MAJ_K(w23,SHA256_K_23);
u32 w24=bool_s1_54(w22)+w17+c24;R42_RND_MAJ_K(w24,SHA256_K_24);
u32 w25=bool_s1_54(w23)+c25;R42_RND_MAJ_K(w25,SHA256_K_25);
u32 w26=bool_s1_54(w24)+w19+c26;R42_RND_MAJ_K(w26,SHA256_K_26);
u32 w27=bool_s1_54(w25)+c27;R42_RND_MAJ_K(w27,SHA256_K_27);
u32 w28=bool_s1_54(w26)+w21+c28;R42_RND_MAJ_K(w28,SHA256_K_28);
u32 w29=bool_s1_54(w27)+w22+c29;R42_RND_MAJ_K(w29,SHA256_K_29);
u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+b0.w[14];R42_RND_MAJ_K(w30,SHA256_K_30);
u32 w31=bool_s1_54(w29)+w24+bool_add_u32_u16(s0_w16p,cvi);R42_RND_MAJ_K(w31,SHA256_K_31);
u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17)+hw16;R42_RND_MAJ_K(w32,SHA256_K_32);
u32 w33=bool_s1_54(w31)+w26+s0_w18+w17;R42_RND_MAJ_K(w33,SHA256_K_33);
u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19)+hw18;R42_RND_MAJ_K(w34,SHA256_K_34);
u32 w35=bool_s1_54(w33)+w28+s0_w20+w19;R42_RND_MAJ_K(w35,SHA256_K_35);
u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21)+hw20;R42_RND_MAJ_K(w36,SHA256_K_36);
u32 w37=bool_s1_54(w35)+w30+bool_s0_61(w22)+w21;R42_RND_MAJ_K(w37,SHA256_K_37);
u32 w38=bool_s1_54(w36)+w31+bool_s0_61(w23)+w22;R42_RND_MAJ_K(w38,SHA256_K_38);
u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23;R42_RND_MAJ_K(w39,SHA256_K_39);
u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24;R42_RND_MAJ_K(w40,SHA256_K_40);
u32 w41=bool_s1_54(w39)+w34+bool_s0_61(w26)+w25;
u32 t1_41=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),SHA256_K_41)+w41;
u32 t2_41=bool_S0_64(a)+(((a^b)&xab)^b);
u32 a42=t1_41+t2_41;
u32 a3=a42+SHA256_IV_0;
#define _L10(i) u32 s##i=bool_chk1_w6_lo10(a3,a,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i);
#define _H8(i,m) t##i=0u;if(m10_go&(m)){t##i=bool_chk1_w6_hi8(s##i,a3,a,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i);if(t##i&4096u)m18|=(m);}
#define _H14(i,m) if(m18_go&(m)){if(bool_chk1_w6_hi14(s##i,t##i,a3,a,a42,cg_##i,mb_##i,mx_##i,cb_##i,cx_##i,c6_##i))chk_any|=(m);}
_L10(0)_L10(1)_L10(2)_L10(3)_L10(4)_L10(5)_L10(6)_L10(7)_L10(8)_L10(9)_L10(10)_L10(11)_L10(12)_L10(13)_L10(14)_L10(15)_L10(16)_L10(17)_L10(18)_L10(19)_L10(20)_L10(21)_L10(22)_L10(23)
u32 m10_raw=(((s0>>14u)&1u)<<0u)|(((s1>>14u)&1u)<<1u)|(((s2>>14u)&1u)<<2u)|(((s3>>14u)&1u)<<3u)|(((s4>>14u)&1u)<<4u)|(((s5>>14u)&1u)<<5u)|(((s6>>14u)&1u)<<6u)|(((s7>>14u)&1u)<<7u)|(((s8>>14u)&1u)<<8u)|(((s9>>14u)&1u)<<9u)|(((s10>>14u)&1u)<<10u)|(((s11>>14u)&1u)<<11u)|(((s12>>14u)&1u)<<12u)|(((s13>>14u)&1u)<<13u)|(((s14>>14u)&1u)<<14u)|(((s15>>14u)&1u)<<15u)|(((s16>>14u)&1u)<<16u)|(((s17>>14u)&1u)<<17u)|(((s18>>14u)&1u)<<18u)|(((s19>>14u)&1u)<<19u)|(((s20>>14u)&1u)<<20u)|(((s21>>14u)&1u)<<21u)|(((s22>>14u)&1u)<<22u)|(((s23>>14u)&1u)<<23u);
u32 m10=m10_raw&lv0;if(g_macro_n_chk10>=R42_CAP_CHK10_MACRO){g_macro_spill_any=1u;}g_macro_n_chk10+=(u64)bool_popcnt24(m10);u32 m10_go=m10,m18=0u;
u32 t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15,t16,t17,t18,t19,t20,t21,t22,t23;
_H8(0,1u)_H8(1,2u)_H8(2,4u)_H8(3,8u)_H8(4,16u)_H8(5,32u)_H8(6,64u)_H8(7,128u)_H8(8,256u)_H8(9,512u)_H8(10,1024u)_H8(11,2048u)_H8(12,4096u)_H8(13,8192u)_H8(14,16384u)_H8(15,32768u)_H8(16,65536u)_H8(17,131072u)_H8(18,262144u)_H8(19,524288u)_H8(20,1048576u)_H8(21,2097152u)_H8(22,4194304u)_H8(23,8388608u)
if(g_macro_n_chk18>=R42_CAP_CHK18_MACRO){g_macro_spill_any=1u;}g_macro_n_chk18+=(u64)bool_popcnt24(m18);u32 m18_go=m18,chk_any=0u;
_H14(0,1u)_H14(1,2u)_H14(2,4u)_H14(3,8u)_H14(4,16u)_H14(5,32u)_H14(6,64u)_H14(7,128u)_H14(8,256u)_H14(9,512u)_H14(10,1024u)_H14(11,2048u)_H14(12,4096u)_H14(13,8192u)_H14(14,16384u)_H14(15,32768u)_H14(16,65536u)_H14(17,131072u)_H14(18,262144u)_H14(19,524288u)_H14(20,1048576u)_H14(21,2097152u)_H14(22,4194304u)_H14(23,8388608u)
#undef _L10
#undef _H8
#undef _H14
if(chk_any){
u32 e42=d+t1_41;
if(check_w7_hits_r42(b0,w15,a42,a,b,c,e42,e,f,g,(u64)chk_any,0ULL))return 1u;
}
}
#undef R42_RND_MAJ_K
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r42(void){
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
u32 lv0=0u,lv1=0u,lv2=0u,lv3=0u,lb=1u;
for(u32 ci=0u;ci<24u;ci++){if(ci<g_ncores)lv0|=lb;lb<<=1u;}
for(u32 ci=g_ncores;ci<R42_MAX_CORES;ci++){g_c_MF[ci].v=0xFFFFFFFFu;g_c_VF[ci].v=0u;}
g_p2_live_0=lv0;g_p2_live_1=lv1;g_p2_live_2=lv2;g_p2_live_3=lv3;
g_macro_n_w7=0u;g_macro_n_chk10=0ULL;g_macro_n_chk18=0ULL;g_macro_spill_any=0u;g_macro_n_f67=0u;g_macro_n_g1=0u;g_macro_w7_open=1u;
for(u32 kw=0u;kw<R42_K_MACRO;kw++){
if(run_window_r42())return 1u;
}
lo++;
if(lo==0ULL)hi++;
}
return 0u;
}
u32 r42_05fe_0137_v16_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;
g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}
```


## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (2 Bound-Entering Checks: H6/H7; 9 Consistency/KAT/Replay Incl. H4 Cube/DFS Check)
- `r42-v16-p8-consistency` trial 0: `hoist42_ok=1, complete=1, f15_b19_524288_ok=1, f15_dw11_classes=64, f14_32768_ok=1, f13_512_ok=1, f13_2rhs_256_256=1, f13_ds0_256_256=1, dim_joint=45, w6_w7_4p_ok=1, w18_w17_s1_ok=1, all_kat_ok=1`
- `r42-v16-fips-s27-witness` trial 0: `s28_r27_cancel_eq=1, r31_cal_wit_ok=1, dw29_img_eq_d13=1, complete=1`
- `r42-v16-iv-to-s6-binding` trial 0: `messages=16, back_solve_s6_ok=16, complete=1`
- `r42-v16-h1-h2-live` trial 0: `n_draws=64, h1_par_err=0, marg0_lo2=17, marg1_lo2=16, joint_lo2=6, complete=1`
- `r42-v16-h6-panel` trial 0: `prov_ok=288, panel_digest_ok=1, p_os99_288=0.4316, p_os99_strat=0.415, p_eb99_bg1=0.434893, coh_min_p_os99=0.418013, anova_F=3.338102, tost90_b=0.039038, f27_given_42r=0.125246, R_mean=11.85559, fail_cnt=0, complete=1`
- `r42-v16-h8-h10-live-regen` trial 0: `outers=36, quad_tot=19067, pair17_tot=12909, pair18_tot=38251, ex1_tot=31722, eq17_tot=259, f13_p_tot=800, f13_ex_tot=587, f14_tot=0, bdet_viol=0, trips_h10=0, rch_exact_ok=24, rch_miss=0`
- `r42-v16-kat` trial 0: `kat_bad=0, g_ts128=74624, g_eval_outer=15590, g_chk1_w6_lin11=772, g_chk8_w6_lin11=6176, g_pack8=16, f7_partners_ok=4, w21_w22_ok=1, turboshake128_rfc_ok=1`
- `r42-v16-liveslot-macro` trial 0: `k_retained=19, unused_slots=5, n_draws=128, g_macro_n_w7=0, dummy_slot_hits=0, planted_unused_blocked=1, planted_live_hit=1, old_bug_would_fire=640, live_guard_ok=1`
- `r42-v16c-h4-chain` trial 0: `cube_2p45_tested=512, cube_2p45_valid=512, dw11_dyn_classes=64, dw11_dyn_ok=1, w7_4p_valid=1, b21_dfs_outers=512, b21_eq17_hits=5950, b21_eq17_mean=11.6211, b21_eq17_se=2.686, rho_eq17_emp=0.7263, rho_eq17_se=0.1679, b21_nodes=26, floor_rho_premise=0.5, h4_chain_check_ok=1, complete=1`
- `r42-v16c-h6-regen` trial 0: `holdout_nonce_u32=2033535794, holdout_nonce_derived_from_seed=1, archival_replay=0, cores_per_cohort=4096, regen_cores=12288, bonferroni_m=1, total_r19_fails=0, live_f27_draws=393216, live_f27_hits=49028, live_f27_rate=0.124685, live_f27_lcb99=0.123462, live_anova_F=0.013368, live_tost90_rate=0.002344, h6_live_regen_ok=1, complete=1`
- `r42-v16c-h7-overflow` trial 0: `lin12_p_model=7.82e-05, lin12_p_hat=8.03e-05, lin12_cp99_ub=9.221e-05, pooled_core_draws=3474432, pooled_hits=279, dummy_slot_hits=0, red_spill_events=0, cant_chk10=1.022e-07, cant_chk18=1.185e-07, cant_w7_16x=4.97e-10, cant_f67_16x=9.07e-09, cant_union_4caps=2.303e-07, bern_m_min_log2=1113420, cant_w7_from_cp99=5.92e-10, h7_overflow_ok=1, complete=1`
