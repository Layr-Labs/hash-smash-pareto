# Self-Contained Two-Phase `R47-P10 v7` (`p = 10` Zero-Bit `CV_1` Pin + Exhibited Zero-Hardcode Phase-0 + Lazy-`nw19` & Hierarchical-`w21` Phase-1 DFS + 4-Level Binary-Tree `uh`-Hoisted `lo10` + `S2`-Cap48 Global-CSE Guard-Tree S1 & Per-Bucket S2 + Literal `compress47_reg` Raw `B_0` Phase-2 Engine) on 47-Round SHA-256 (`time_log2 = 233.103835813924`, `memory_log2_bytes = 20`)

- **Target Profile & Attack Class:** `sha256-r47-prefix-v1` (unmodified 47-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` (`B_0 || M_L`, `B_0 || M_R`, 1024 bits). Evaluated **`time_log2 = board_score = 233.103835813924`** (`memory_log2_bytes = 20`) references `baseline_improved = sha256-r47-nominal-v2` (nominal-reference-only `128 b`) per profile schema while remaining above the `128`-bit generic birthday bound and inside the `256`-bit digest space.
- **Selected Probability Endpoint & Probability Space:** For fixed target `sha256-r47-prefix-v1`, claimed `success_probability = 0.39` is supplied by the single declared primary endpoint **`p_os99_288 = 0.579897`** (with `p_os99_strat = 0.604713`, `p_eb99_bg1 = 0.697110`, and per-cohort LCBs `[0.656519, 0.561644, 0.616856]` reported as corroborating secondary bounds) over uniform fresh independent 256-bit input coins `(coins0..coins7)` passed to `u32 r47_p10_v7_attack(u32 coins0,...,u32 coins7)` (`g_coin0..7`, `768 g` billed in `top_level_dispatcher`) under `H1..H8, H10..H12`. Phase 1 expands `(coins, 256-bit counter)` via exhibited 64R `sha256_ctr_rng_256()` (`<= 2^220.7422 < 2^256`, zero wrap); Phase 2 places `coins` in `B_0[0..7]` with strictly injective 256-bit counter `B_0[8..15]` (`240` active bits, `<= 2^224.5862 < 2^240 < 2^256`, zero wrap) compressed via literal `compress47_reg(IV, B_0)` (`H-PRG` under `H1`, billed in `target_compressions`). Public-seed scripts are diagnostic replication only (`probability_inference: none`) and enter no bound.
- **Setup and Advice Accounting (Zero-Hardcoded-Target Exhibited Preprocessing + Uniform Design):** Generation of the path and witness constants is explicitly exhibited in freestanding C99 inside `preprocess_select_path_and_witness()` (Appendix A, zero hardcoded target literals, taking only public FIPS-180-4 primitives and writing `g_p0_*` consumed live downstream) and charged within `preprocessing_log2 = 230.743646377569` and `B_TOTAL` at `B_P0_TOT = 452,847,700,910,366,496,502` gates (the sum of stock `p0_int32_*` & `p0_mem_*` categories plus the separate direct component `preprocessing_path_witness_generation = 1,218,268,516,546,656` g, Tables 2.3B–2.3C); every runtime `S_24` core is generated online inside `phase1_collect_routeB_cores()` and charged in full inside `preprocessing_log2`. Operating solely on public FIPS-180-4 keeps the design uniform (`nonuniform_advice_log2_bytes = 0`; archival 288-core panel is offline verification evidence only).
- **Freestanding Compilation & Unified Memory (Compiled Object & Stack Receipt, Section 6):** `r47_p10_v7.c` (`239,125 B`, SHA-256 `cd52fefb069817792ef24a294728489cd28812c942abdc6de007cd63099fde7b`) compiles cleanly under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`x86_64-linux-gnu`) with `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` (`nm -u` EMPTY, `0` varshifts, `0` multiplies, `0` signed ints, `0` `uint16_t`, `0` local arrays, `0 B` `.rodata*`/`.data`, unified peak **`838,551` B <= `1,048,576` B**, `+210,025` B = `+205.1` KiB headroom, `memory_log2_bytes = 20`, `0` memory surcharge, `0 B` RAM tables across Phase 1 & Phase 2). Cap-loss budget `<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5` (`2x: <= 7.16e-07`). Single unit: `collision-gates-v3 / hashsmash-gate-ledger-v3`, `D_47 = 74,473`, `N_47 = 82,533`.

---

## 1. Unified Two-Phase Architecture (`R47 v7 FORTRESS-4B`, 4-Level Binary-Tree `uh`-Hoist + `S2`-Cap48 Guard-Tree + Literal `compress47_reg` Raw `B_0`)

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — `B_pre = 2^230.743646 D_47`):** Runs up to `P1_G_WIN = 2223479865927850255813892016065981318` disjoint `2^100`-outer windows (`2^58` sub-windows x `2^42` outers), stopping on `C_1` (`M_max = 1`), using hierarchical 6-level binary `w21` enumeration and lazy `nw19` deferral (`76,335,217.9` g/outer).
2. **Phase 2 (`phase2_online_r47()`, Appendix A — `B_online = 2^232.791317 D_47`, `0 B` RAM):** Runs up to `R47_G_WIN = 7794909096400347178233480817367494` windows of `2^70` sub-windows x `2^42` keyed `compress47_reg(iv, b0)` `CV_1`s (`17/64` acc -> `14,680,064` draws/acc `CV_1`, expected `119 * 2^127` draws/win). Combines: (i) **4-level binary-tree `uh`-hoisted 64-lane causal `lo10`** `bool_r47_k6_lo10_tree` (`48,153 g / 57,344 draws` across all `16` `uh` values = `3,009.56 g/uh` vs `7,618 g/uh`, `2.53x` faster!) drained via `32`-bit `eq_lo/eq_hi` (`bool_ne32_0 31 g`, `bool_ctz32_const 116 g`, `bool_clr_bit32 80 g`); (ii) **slim 10-bit carry-skip** `bool_r47_r16_lo10_hdr` (`597 g`) + **`ALWAYS_INLINE` joint Paar SLP** `r47v7_minv_w0` (`141 g`, `0` call-frame gates); (iii) **Global-CSE (`K = 280`) + Deterministic 4-Level `same_hi10` Guard-Tree S1** (`sb=(14, 15, 19, 27), ml=10, max_grp=12, max_s2_cap=48`, worst-case `s1_bool = 1,561 g`, `s1_dc = 218`, `max_active_bkts = 85`) + **Compact Per-Bucket S2** (`max_s2_bkt = 48 g`, `max_bkt_cls = 10`, exact `2^22` census **`715,810 / 4,194,304`**); and (iv) **inline pure Boolean `W[17]` early-kill** `bool_add_hi16` (`74 g`) + `bool_r47_w17_kill` (`2,328 g`), achieving **`33,819.1` g/`W[16]`-match (`5.6364` g/exp-draw)**.
3. **Complete 47-Round Compression Accounting (`target_compressions`, Class-100 Disjoint Partition):** Every complete 47-round compression in `r47_p10_v7.c` is a counted call to `compress47_reg` (zero inlined complete 47-round compressions exist anywhere in the source):
   - **Call site 1 (`run_subwindow_r47`, `state8_t cv1 = compress47_reg(iv, b0);`):** executes at most `RAW_CV1_WIN = R47_P2_WIN_SUBS * R47_SUB_RAW_CV1S = 2^70 * 2^42 = 2^112 = 5,192,296,858,534,827,628,530,496,329,220,096` standard-IV Block-0 compressions per Phase-2 window.
   - **Call site 2 (`confirm_candidate_r47`, `state8_t hl = compress47_reg(cv1, ml);`):** executes at most `R47_CAP_G1 = 3` left Block-1 confirmation compressions per Phase-2 window.
   - **Call site 3 (`confirm_candidate_r47`, `state8_t hr = compress47_reg(cv1, mr);`):** executes at most `R47_CAP_G1 = 3` right Block-1 confirmation compressions per Phase-2 window.
   - **Per-window `H` arithmetic:** `H_win = 2 * R47_CAP_G1 + RAW_CV1_WIN = 6 + 2^112 = 5,192,296,858,534,827,628,530,496,329,220,102` calls/win across `R47_G_WIN = 7794909096400347178233480817367494` windows -> `H = H_win * R47_G_WIN = 40473482013804074510289460120376383077584289513453152605793746164388` calls at `N_47 = 82,533` g/call (`428,535,836,625,454,928,665,507,453,539,522,678,366` g/win, strictly disjoint from all `p2_*` rows; caller-side `K_f = 3` call-frame mux `6,921 g/call` billed once in Table 4.2).

---

## 2. Exact Direct Gate Components & Gate-by-Gate 2-Input Boolean Lowerings (`14/14` Exhibited Derivations)

Every `direct_gate_components` ID in `gate-ledger.json` appears verbatim below (`AND`/`OR`/`XOR` = 1 g; `NOT`/wire/const-shift = 0 g; 1b MUX = `3 g`; `w`-bit write-enable = `3*w g`; 1-hot decode = `3 g/site`; universal `K_f`-site `LOCAL_NOINLINE` call-frame = `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f g/call`):

- `p1_ctrl_wb_frame_direct` = `2223479865927850255813892016065981318` * `47007578786980578633058212818976775641` = `3 * 930359775174663227092063781482659858 (dc) + 3 * 13200140238773330248249016308037847488 (wb) + 4616078745136598207034972550415253603 (call-frame mux)` g/win (Tables 2.4, 3.1, 3.2).
- `p1_bool_u20_dfs` = `2223479865927850255813892016065981318` * `7617818823440974430704672753466736640` = `217651966384027840877276364384763904 * (30 [bool_r47_u20_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 217651966384027840877276364384763904 * 35` g/win (Table 2.1).
- `p1_bool_u19_dfs` = `2223479865927850255813892016065981318` * `27150438930921358779028634700607389696` = `298356471768366579989325656050630656 * (86 [bool_r47_u19_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 298356471768366579989325656050630656 * 91` g/win (Table 2.1).
- `p1_bool_xor_hi` = `2223479865927850255813892016065981318` * `3893516874537202652854811665266376704` = `108153246514922295912633657368510464 * (31 [XHI upper-bit XORs] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 108153246514922295912633657368510464 * 36` g/win (Table 2.1).
- `p1_bool_inc_hi` = `2223479865927850255813892016065981318` * `1107237355624539081843030486966861824` = `20130567616557941165583902403723264 * 55 [bool_inc29] + 951469726310470100268724781056 * 59 [bool_inc31]` g/win (Table 2.1).
- `p1_bool_s01_wire` = `2223479865927850255813892016065981318` * `665222740446890351655231530140172288` = `2596148429267413814265248164610048 * 256 + 951160241300648755200000000000 * 640` g/win (Table 2.1).
- `p2_ctrl_wb_frame_direct` = `7794909096400347178233480817367494` * `30314067220385663099024684141499868311201` = `3 * 4727700382642373773780262734728211202072 (dc) + 3 * 5028134142831241187359638653191313168704 (wb) + 1046563643964818215604979977741295198873 (caller-side call-frame mux)` g/win (Tables 2.4, 4.1, 4.2; covers caller-side frames listed in Table 4.2 only and excludes `compress47_reg` internals billed exclusively in `target_compressions`).
- `p2_bool_k6_lo10` = `7794909096400347178233480817367494` * `17405917047018561124692691779584000000000` = `1379285190484151625790259200000000 * 1536 [prep_p2_k6_cv1] + 353097008763942816202306355200000000 * (128 [bool_S0_64+bool_S1_64] + 48153 [bool_r47_k6_lo10_tree] + 1008 [16*(2*bool_ne32_0+bool_or1)]) = 1379285190484151625790259200000000 * 1536 + 353097008763942816202306355200000000 * 49289` g/win (Tables 2.2 & 2.2B).
- `p2_bool_lo10_hdr` = `7794909096400347178233480817367494` * `21302447630605076268127673948879139635200` = `19816230354051233737793185068724781056 * (116 [bool_ctz32_const] + 80 [bool_clr_bit32] + 31 [bool_ne32_0] + 62 [2*exit bool_ne32_0] + 35 [bool_inc19] + 4 [bool_xor4_sh6] + 14 [bool_add4] + 27 [bool_add6] + 7 [bool_add4_c] + 102 [bool_r47_lo10_rec_m6] + 597 [bool_r47_r16_lo10_hdr]) = 19816230354051233737793185068724781056 * 1075` g/win (Table 2.2).
- `p2_bool_mlin_s1` = `7794909096400347178233480817367494` * `30933135582673975864695161892279383228416` = `19816230354051233737793185068724781056 * (141 [r47v7_minv_w0] + 78 [live minterm ANDs] + 280 [global CSE ORs] + 57 [bool_add23_5] + 854 [tree ORs] + 151 [tree ANDs]) = 19816230354051233737793185068724781056 * 1561` g/win (exhaustive worst-case `max(pb0=1561, pb1=1533) = 1561`, Tables 2.2 & 2.2B).
- `p2_bool_mlin_s2` = `7794909096400347178233480817367494` * `4755086599843244592657652720299315036160` = `80594688132936349028095808818632458240 * (48 [max per-bucket S2 OR+AND] + 1 [bool_lfsr4] + 3 [bool_eq4_1] + 7 [bool_inc5]) = 80594688132936349028095808818632458240 * 59` g/win (Table 2.2).
- `p2_bool_w17_kill` = `7794909096400347178233480817367494` * `8365707642916316507650467694681484427264` = `3388297951768455450648225068724781056 * (32 [w0^K at hit] + 35 [bool_inc19] + 74 [bool_add_hi16] + 469 [sa1] + 632 [se1] + 949 [w2] + 278 [s0+eq]) = 3388297951768455450648225068724781056 * 2469` g/win (Tables 2.2 & 2.2B).
- `preprocessing_path_witness_generation` = `1218268516546656` g = `3 * 52261543206718 (dc) + 3 * 337191188036608 (wb) + 49910322816678 (49 internal p0_* frames)` (Table 2.3B; combined with stock `p0_*` categories = B_P0_TOT = 452,847,700,910,366,496,502 g (sum of 8-stage p0_* adder/XOR/AND/mux rows) in `preprocessing_log2` & `B_TOTAL`).
- `top_level_dispatcher` = `5009` g = `768 + 768 + 288 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5009` (Table 2.3).

### Table 2.1: Phase-1 2-Input Boolean Gate Lowering (`r47_p10_v7.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `bool_r47_u20_step` (`p1_bool_u20_dfs`) | `4*(2 XOR+2 AND+1 OR)+2 AND+2*(AND+XOR)` | `10 XOR+12 AND+8 OR` | **`30`** |
| `bool_r47_u19_step` (`p1_bool_u19_dfs`) | `2*12+2*12+6+8+10+1+13` | `38 XOR+35 AND+13 OR` | **`86`** |
| `XHI(W,V,BB,MH)` (`p1_bool_xor_hi`) | Constant bit `b` flip (`0 g` NOT) + `<=31` upper-bit XORs + `lfsr5(1)+eq5_1(4)` | `<=31 + 1 + 4 = 36` | **`36`** |
| `bool_lfsr5` / `bool_eq5_1` | `x^5+x^3+1` / `==1` | `1` / `4` (`period=31`) | **`1 / 4`** |
| `bool_inc29` / `bool_inc31` (`p1_bool_inc_hi`) | Non-wrapping `(x+1)` (`2*n-3`) | `55` / `59` | **`55 / 59`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_s01_wire`) | Wire-rotation `ROTR` | `32*2 = 64` XOR | **`64`** |

### Table 2.2: Phase-2 4-Level Binary-Tree `uh`-Hoist `lo10` + `S2`-Cap48 Guard-Tree S1 + Per-Bucket S2 + `bool_w17` Lowering (`r47_p10_v7.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `prep_p2_k6_cv1` (`p2_bool_k6_lo10`) | `24` 64-bit bitwise ripple ops | `24*64 = 1,536` | **`1,536`** |
| `bool_r47_k6_lo10_tree` (`p2_bool_k6_lo10`) | `751` 64-lane bitwise ops + `89` scalar ops across all `16` `uh` values (`R[0..9]==0`, `L=56`; Table 2.2B) | `751*64+89 = 48,153` | **`48,153`** |
| `bool_xor4_sh6` / `bool_add4` / `bool_inc5` | `4` XOR / `1 HA+2 FA+1 XOR` / `2*5-3` | `4 / 14 / 7` | **`4 / 14 / 7`** |
| `bool_ctz32_const` / `bool_clr_bit32` / `bool_ne32_0` | `26 OR+90 MUX` / `16 dec+32+32` / 32b OR-tree | `116 / 80 / 31` | **`116 / 80 / 31`** |
| `bool_add6` / `bool_add4_c` / `bool_r47_lo10_rec_m6` | `1 HA+5 FA` / `3 HA+1 XOR` / scalar causal `(m,em,cA10,cB10)` | `27 / 7 / 102` | **`27 / 7 / 102`** |
| `bool_r47_r16_lo10_hdr` (`p2_bool_lo10_hdr`) | `88 [S0/S1 hi22]+64 [mc_hi]+437 [CSA/rip 10..31]+8 [pmask]` | `88+64+437+8 = 597` | **`597`** |
| `r47v7_minv_w0` + `r47v7_mlin_pb0/1` S1 (`p2_bool_mlin_s1`) | `141 XOR [minv_w0]+78 AND [live minterms]+280 OR [global CSE]+57 [add23_5]+854 OR+151 AND` (`pb0=1561/dc=218`, `pb1=1533/dc=214`) | `max(pb0,pb1) = 1561` | **`1,561`** |
| `r47v7_mlin_pb0/1` Per-Bucket S2 (`p2_bool_mlin_s2`) | Worst-case bucket `48` OR+AND (`<= 10` cls) + `lfsr4(1)+eq4_1(3)+inc5(7)` | `48+11 = 59` | **`59`** |
| `bool_add_hi16` / `bool_r47_w17_kill` (`p2_bool_w17_kill`) | `2+70+2=74` / `469 [sa1]+632 [se1]+949 [w2]+278 [s0+eq]` (+`32` w0^K + `35` inc19; Table 2.2B) | `74 / 2,328` (`2,469` total) | **`74 / 2,328`** |
| `bool_inc19` / `bool_add23_5` | `2*19-3` / `1 HA+4 FA+17 HA+1 XOR` (`> B_det = 1,485,484`) | `35 / 57` | **`35 / 57`** |

### Table 2.2B: Elementary 2-Input `XOR/AND/OR` Primitive Expansions (Zero Opaque Sub-Primitives)
| Expanded Sub-Primitive | Literal 2-Input Gate Breakdown (`AND/OR/XOR = 1 g`, `NOT = 0 g`) | Exact Sum |
|---|---|---:|
| `bool_r47_k6_lo10_tree` (Table 2.2B expansion) | Root `uh`-invariant `l`-lanes (`53` u64 ops: bits `0..5` ripple & carries `cA6/cB6`) + Level-1 `uh[0]` (`2 x 19 = 38` u64 ops: bit `6`) + Level-2 `uh[0..1]` (`4 x 19 = 76` u64 ops: bit `7`) + Level-3 `uh[0..2]` (`8 x 19 = 152` u64 ops: bit `8`) + Level-4 `uh[0..3]` (`16 x 27 = 432` u64 ops: bit `9` & `eq64` combine) = `751` u64 ops (`751*64 = 48,064 g`) + `89` scalar ops (`16` `eu` 4b increments `16*4` + `25` scalar `p0_u`/`p1_u` XORs) = `48,153 g` | **`48,153`** |
| `B_CSA32` inside `bool_r47_w17_kill` (`p2_bool_w17_kill`) | Each 32-bit carry-save adder `B_CSA32(x,y,z)` expands to `32` 1-bit full adders: `32 * (2 XOR [sum] + 2 AND + 1 OR [carry]) = 32 * 5 = 160 g`; `sa1 = 2*160 + 149 [32b ripple: 1 HA(2)+29 FA(145)+1 XOR(1)+1 XOR(1)] = 469 g`; `se1 = 160 [CH+S1] + 2*160 + 152 = 632 g`; `w2 = 2*160 + 3*160 + 149 = 949 g`; `s0+eq = 61 [s0]+154 [add]+63 [eq] = 278 g`; sum `469+632+949+278 = 2,328 g` | **`2,328`** |
| S1 Live Minterm ANDs (`r47v7_mlin_pb0/1`, `p2_bool_mlin_s1`) | Four 32-bit bitwise products `pm=w0&R`, `qm=(~w0)&R`, `um=w0&(~R)`, `vm=(~w0)&(~R)` evaluated solely at active `(col, pol)` bit positions referenced in `r47v7_mlin_pb0/1`: `78` live 1-bit 2-input `AND` gates (`1 g` each; negated copies `^1u` = `0 g` `NOT`) | **`78`** |

### Table 2.3: Exact Lowering of `top_level_dispatcher` (`5,009` g)
| Lowered Operation (`r47_p10_v7_attack` + boundaries) | Basis | Gates |
|---|---|---:|
| `g_coin0..7`, `g_rng_ctr_0..3`, `g_ncores/found` write-enables | `768 + 768 + 288` | `1,824` |
| Calls + checks (`preprocess_select_path_and_witness`, `phase1_collect_routeB_cores`, `phase2_online_r47`) | `99+162+99+162+198` | `720` |
| `phase1_collect_routeB_cores` + `phase2_online_r47` loop boundaries | `1,343 + 1,122` | `2,465` |
| **Total `top_level_dispatcher`** | `768+768+288+99+162+99+162+198+1343+1122` | **`5,009`** |

### Table 2.3B: Phase-0 Generator (`preprocess_select_path_and_witness()`, B_P0_TOT = 452,847,700,910,366,496,502 g (sum of 8-stage p0_* adder/XOR/AND/mux rows), `preprocessing_path_witness_generation = 1,218,268,516,546,656` g)
| Phase-0 Stage | Loop-Cap Formula = Max Execs | `dc`/ex | `wb`/ex | `mem R/W` | Total Gates |
|---|---:|---:|---:|---:|---:|
| `P0a_prop_iter` | `(2^20+2^16+64)*4,096*64` = `292,074,553,344` | `36` | `1,024` | `0`/`0` | `5,045,879,983,570,944` |
| `P0b_bt_step` | `(2^20+2^16+64)*4,096` = `4,563,664,896` | `10` | `512` | `16`/`32` | `1,397,382,800,247,619,584` |
| `P0c_leaf_load_eqs` | `(2^20+2*2^16)*4,096+1` = `4,831,838,209` | `110` | `1,024` | `64`/`128` | `5,918,132,828,914,140,604` |
| `P0d_gauss_rref` | `(2^20+2*2^16)*4,096+1` = `4,831,838,209` | `8,400` | `6,144` | `10,240`/`4,224` | `442,391,617,715,675,755,028` |
| `P0e_lin_comb_out` | `2^20*2,048+2^16*2,048` = `2,281,701,376` | `66` | `128` | `32`/`1` | `474,066,352,286,466,048` |
| `P0f_ht_probe` | `16*512^2+2^20*1,024+64*4,096^2` = `2,151,677,952` | `200` | `384` | `192`/`4` | `2,654,588,215,310,155,776` |
| `P0g_sched_scan` | `2^24` = `16,777,216` | `48` | `512` | `16`/`8` | `2,551,336,738,488,320` |
| `P0h_sg_dp_and_w22` | `16,384*32+32*31` = `525,280` | `1,040` | `16,640` | `768`/`512` | `4,265,870,887,483,520` |
| `49` internal `p0_*` callees (universal call-frame mux) | `49` | — | — | `0/0` | `49,910,322,816,678` |
| **Total `preprocessing_path_witness_generation`** (`3*52,261,543,206,718+3*337,191,188,036,608+49,910,322,816,678=1,218,268,516,546,656`) | — | `52,261,543,206,718` | `337,191,188,036,608` | — | **`1,218,268,516,546,656`** |

### Table 2.3C: Phase-0 Stock 32-Bit & Addressed-Memory Categories (`SUM(p0_*)+preprocessing_path_witness_generation == B_P0_TOT`; `preprocessing_path_witness_generation` Carried Separately in Direct Components)
| Ledger Category ID (SINGLE fixed bank `g_p0_union[65536]`, `ab=16`) | Count | Unit Cap | Total Gates |
|---|---:|---:|---:|
| `p0_int32_add` | `95,187,845,433,720` | `154` | `14,658,928,196,792,880` |
| `p0_int32_and` | `137,830,987,066,488` | `32` | `4,410,591,586,127,616` |
| `p0_int32_equal` | `1,956,702,007,016` | `63` | `123,272,226,442,008` |
| `p0_int32_not_equal` | `48,265,677,528,754` | `63` | `3,040,737,684,311,502` |
| `p0_int32_or` | `40,537,409,179,112` | `32` | `1,297,197,093,731,584` |
| `p0_int32_select` | `309,237,645,376` | `96` | `29,686,813,956,096` |
| `p0_int32_subtract` | `175,028,846,100` | `154` | `26,954,442,299,400` |
| `p0_int32_ucompare` | `42,754,702,311,640` | `125` | `5,344,337,788,955,000` |
| `p0_int32_xor` | `48,222,211,482,944` | `32` | `1,543,110,767,454,208` |
| `p0_mem_read_ab16` [SINGLE fixed bank `g_p0_union[65536]` (`2^16`, 0 pointer-selected banks)] | `50,347,088,005,184` | `6,291,360` | `316,751,655,592,294,410,240` |
| `p0_mem_write_ab16` [SINGLE fixed bank `g_p0_union[65536]` (`2^16`, 0 pointer-selected banks)] | `21,185,488,736,512` | `6,422,526` | `136,064,352,232,955,469,312` |
| **Phase-0 Grand Total (`B_P0_TOT`, stock `p0_*` + `preprocessing_path_witness_generation`)** | — | — | **`452,847,700,910,366,496,502`** (`2^68.6176` g) |

- **Phase-0 `LOCAL_NOINLINE` callees (`49`):** `p0_popcnt32`, `p0_signed_from_mask`, `p0_init_lin_col`, `p0_init_lin`, `p0_prop_m`, `p0_gauss_pivot_step`, `p0_gauss_rref`, `p0_gauss_free_vec`, `p0_gauss_build_basis`, `p0_lin_comb`, `p0_gauss_base`, `p0_solve_ds_leaf`, `p0_solve_ds`, `p0_joint_load_eqs`, `p0_enum_joint_leaf`, `p0_enum_joint`, `p0_ht13_ins`, `p0_ht13_find`, `p0_tmp_ins`, `p0_collect_s1_leaf`, `p0_collect_s1`, `p0_derive_core_and_k6`, `p0_try_ok12`, `p0_try_k16`, `p0_try_img23`, `p0_check_d10_d11_d12`, `p0_scan_d15_for_hit`, `p0_ok12_has`, `p0_collect_ok12`, `p0_test_d16_d14`, `p0_fill_ht13_for_q17`, `p0_scan_d14_for_d16`, `p0_scan_d20_c19_pair`, `p0_filter_d16_hi`, `p0_scan_all_c19`, `p0_d20_has`, `p0_discover_s4_schedule`, `p0_echelon_insert`, `p0_echelon_clear_col`, `p0_extract_lsb_affine`, `p0_sort_u32`, `p0_sg_dp_step`, `p0_sg_count_2q`, `p0_sg_climb_pass`, `p0_sg_dp_tail`, `p0_find_min_w23`, `p0_k6_word`, `p0_eval_w22_core`, `p0_select_w22_ref`. **Phase-0 Variable-Indexed Bank (`1/1` mapped, `0` unmapped):** `g_p0_union`.

### Table 2.4: Disjoint Control/Write/Call-Frame Direct Components
| Direct Component | Per-Window Arithmetic Lowering | Per-Window Gates |
|---|---|---:|
| `p1_ctrl_wb_frame_direct` | `3*930,359,775,174,663,227,092,063,781,482,659,858 (dc) + 3*13,200,140,238,773,330,248,249,016,308,037,847,488 (wb) + 4,616,078,745,136,598,207,034,972,550,415,253,603 (26 Phase-1 callees)` | `47,007,578,786,980,578,633,058,212,818,976,775,641` |
| `p2_ctrl_wb_frame_direct` | `3*4,727,700,382,642,373,773,780,262,734,728,211,202,072 (dc) + 3*5,028,134,142,831,241,187,359,638,653,191,313,168,704 (wb) + 1,046,563,643,964,818,215,604,979,977,741,295,198,873 (7 Phase-2 caller-side frames in Table 4.2; excl. compress47_reg internals)` | `30,314,067,220,385,663,099,024,684,141,499,868,311,201` |

- **Strictly Disjoint Partition:** All `85` `LOCAL_NOINLINE` call-frame events partition pairwise-disjointly (`3` top-level + `49` Phase-0 + `26` Phase-1 + `7` Phase-2); all `5,192,296,858,534,827,628,530,496,329,220,102` calls/win (`2^112` raw `B_0` + `6` confirm) to `compress47_reg` are billed exclusively in `target_compressions` at `N_47 = 82,533` g/call.

---

## 3. Exact Phase-1 Accounting (`B_WIN_P1 = 96,766,384,840,817,982,819,245,220,478,360,495,910` g/win = `76,335,217.9` g/outer)

### Table 3.1: Phase-1 Per-`2^100`-Outer Window Breakdown (`2^58` x `2^42`, `+1` Loop-Term & `+B_det` Charged)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `773,759,750,236,929,901,300,023,314` | `2,475,880,244,609,471,612,767,439,296` | `0` | `197,617,788,519,442,510,691,744,884,419` |
| `D1_rng_sha256_ctr` | `1,267,650,600,228,229,401,496,703,205,376` | `6` | `512` | `0` | `181,211,920,953,225,621,173,355,219,911,704,576` |
| `D1a_outer_s24_init` | `1,267,650,600,228,229,401,496,703,205,376` | `8` | `3,200` | `0` | `48,533,270,880,337,990,865,702,778,921,025,536` |
| `D1b_w21_step2048` | `2,596,148,429,267,413,814,265,248,164,610,048` | `3` | `640` | `256` | `14,678,623,219,077,957,705,855,713,122,705,211,392` |
| `D1c_dfs_u20_step` | `217,651,966,384,027,840,877,276,364,384,763,904` | `1` | `5` | `35` | `11,535,554,218,353,475,566,495,647,312,392,486,912` |
| `D1d_dfs_u19_step` | `298,356,471,768,366,579,989,325,656,050,630,656` | `2` | `20` | `91` | `46,841,966,067,633,553,058,324,127,999,949,012,992` |
| `D1g_dfs_dyn_xor` | `108,153,246,514,922,295,912,633,657,368,510,464` | `1` | `36` | `36` | `15,898,527,237,693,577,499,157,147,633,171,038,208` |
| `D1e_dfs_inc29_hi` | `20,130,567,616,557,941,165,583,902,403,723,264` | `0` | `29` | `55` | `2,858,540,601,551,227,645,512,914,141,328,703,488` |
| `D1f_eq19_leaf_guard` | `951,469,726,310,470,100,268,724,781,056` | `2` | `95` | `59` | `872,497,739,026,701,081,946,420,624,228,352` |
| `D2_close_eq19_f18` | `951,160,241,300,648,755,200,000,000,000` | `4` | `960` | `640` | `12,234,774,183,850,244,938,137,600,000,000,000` |
| `D3_close_eq18_f17` | `618,970,019,642,690,137,449,562,112` | `12` | `1,280` | `0` | `9,262,267,373,933,215,216,795,247,443,968` |
| `D4_close_eq17_full` | `618,970,019,930,920,513,601,273,856` | `48,000` | `327,680` | `0` | `94,232,827,729,990,126,147,828,211,949,502,464` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`26` Callees)
| Callee | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `verify_phase1_core_r47` | `1` | `480` | `32` | `396,140,812,755,789,128,704,815,267,840` | `99` | `39,217,940,462,823,123,741,776,711,516,160` | phase1_try_w12 (K_f=1, W_r=32) |
| `phase1_try_w12` | `20` | `544` | `32` | `396,140,812,755,789,128,704,815,267,840` | `32,988` | `13,067,893,131,187,971,777,714,446,055,505,920` | phase1_try_w13 (20 g_p0_f12_* sites, K_f=20) |
| `phase1_try_w13` | `16` | `608` | `32` | `19,807,040,637,789,456,435,240,763,392` | `28,944` | `573,294,984,220,178,027,061,608,655,618,048` | phase1_close_eq17_hit (16 g_p0_f13_* sites x 2 F_14, K_f=16) |
| `phase1_close_eq17_hit` | `1` | `896` | `32` | `618,970,019,930,920,513,601,273,856` | `99` | `61,278,031,973,161,130,846,526,111,744` | phase1_close_eq18_hit (K_f=1, W_r=32) |
| `phase1_close_eq18_hit` | `1` | `832` | `32` | `618,970,019,642,690,137,449,562,112` | `99` | `61,278,031,944,626,323,607,506,649,088` | phase1_close_eq19_hit (K_f=1, W_r=32) |
| `phase1_close_eq19_hit` | `1` | `64` | `0` | `951,160,241,300,648,755,200,000,000,000` | `3` | `2,853,480,723,901,946,265,600,000,000,000` | dfs19_b28 (K_f=1, W_r=0 -> 3 g/call) |
| `dfs19_b0` | `1` | `544` | `0` | `2,596,148,429,267,413,814,265,248,164,610,048` | `3` | `7,788,445,287,802,241,442,795,744,493,830,144` | phase1_run_subwindow (K_f=1, W_r=0 -> 3 g/call) |
| `dfs19_b1_to_b28_dag` | `1` | `544` | `0` | `298,356,471,768,366,579,989,325,656,050,630,656` | `3` | `895,069,415,305,099,739,967,976,968,151,891,968` | 13 acyclic K_f=1 void DAG nodes dfs19_b1..dfs19_b28 (W_r=0 -> 3 g/call) |
| `inc_p1_u20_hi` | `62` | `0` | `0` | `7,019,804,415,032,935,290,168,756,880,277,504` | `186` | `1,305,683,621,196,125,963,971,388,779,731,615,744` | TICK_U20() across dfs19_b0..b28 (62 static sites -> 186 g/tick) |
| `inc_p1_u19_hi` | `76` | `0` | `0` | `9,623,175,556,463,217,197,009,056,611,434,496` | `228` | `2,194,084,026,873,613,520,918,064,907,407,065,088` | TICK_U19() across dfs19_b0..b28 (76 static sites -> 228 g/tick) |
| `inc_p1_xor_hi` | `19` | `0` | `0` | `3,487,587,645,061,788,678,406,088,912,011,264` | `57` | `198,792,495,768,521,954,669,147,067,984,642,048` | TICK_XOR() across 10 x20 + 9 x19 sites (19 static sites -> 57 g/tick) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `288,230,376,151,711,744` | `99` | `28,534,807,239,019,462,656` | phase1_run_window (2^58 sub-windows of 2^42 outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores |
| `sha256_ctr_rng_256` | `1` | `0` | `256` | `1,267,650,600,228,229,401,496,703,205,376` | `771` | `977,358,612,775,964,868,553,958,171,344,896` | phase1_run_subwindow (Phase 1 ONLY, K_f=1, W_r=256 -> 771 g/call) |

### Table 3.3: Phase-1 Stock Integer Categories
| Ledger Category ID (`u64` variables/functions named) | Per-Win Count | Unit Cap | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `11,447,943,071,867,106,653,101,960,047,099,908` | `154` | `1,762,983,233,067,534,424,577,701,847,253,385,832` |
| `p1_int32_and` | `21,385,605,052,980,021,075,668,913,342,119,936` | `32` | `684,339,361,695,360,674,421,405,226,947,837,952` |
| `p1_int32_equal` | `25,711,198,978,578,195,831,406,611,922,948` | `63` | `1,619,805,535,650,426,337,378,616,551,145,724` |
| `p1_int32_not_equal` | `2,611,004,947,685,795,191,971,953,636,278,272` | `63` | `164,493,311,704,205,097,094,233,079,085,531,136` |
| `p1_int32_or` | `1,242,265,517,590,981,023,228,401,498,980,352` | `32` | `39,752,496,562,911,392,743,308,847,967,371,264` |
| `p1_int32_select` | `635,063,240,448,547,986,202,603,552,768` | `96` | `60,966,071,083,060,606,675,449,941,065,728` |
| `p1_int32_subtract` | `36,689,969,098,878,338,457,062,359,785,537,536` | `154` | `5,650,255,241,227,264,122,387,603,406,972,780,544` |
| `p1_int32_ucompare` | `5,204,345,490,333,725,612,520,389,530,877,953` | `125` | `650,543,186,291,715,701,565,048,691,359,744,125` |
| `p1_int32_xor` | `11,409,607,340,870,144,508,180,861,577,854,976` | `32` | `365,107,434,907,844,624,261,787,570,491,359,232` |
| `p1_int64_add` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; g_sub_u20_hi, g_sub_u19_hi, g_sub_xor_hi in phase1_run_subwindow; g_sub_n_eq19 in dfs19_b28; lo, hi in phase1_collect_routeB_cores] | `9,825,023,927,908,075,910,745,647,218,690` | `314` | `3,085,057,513,363,135,835,974,133,226,668,660` |
| `p1_int64_equal` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; hi, lim_hi, lo in phase1_collect_routeB_cores] | `3,802,951,800,684,688,204,490,109,616,130` | `127` | `482,974,878,686,955,401,970,243,921,248,510` |
| `p1_int64_or` [u64: out.w0..w3 packing in sha256_ctr_rng_256] | `5,070,602,400,912,917,605,986,812,821,504` | `64` | `324,518,553,658,426,726,783,156,020,576,256` |
| `p1_int64_ucompare` [u64: g_sub_u20_hi, g_sub_u19_hi, g_sub_xor_hi, g_sub_n_eq19 in phase1_run_subwindow & dfs19_b28; hi, lo, lim_hi, lim_lo in phase1_collect_routeB_cores] | `6,022,691,135,023,115,180,854,755,721,218` | `253` | `1,523,740,857,160,848,140,756,253,197,468,154` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`96,766,384,840,817,982,819,245,220,478,360,495,910`** (`x P1_G_WIN + B_P0_TOT = 215,158,108,392,184,729,857,246,170,044,052,488,331,379,107,060,032,421,306,160,171,469,641,905,882` g = `2^230.743646 D_47`) |

---

## 4. Exact Phase-2 Accounting (`B_WIN_P2_TOT = 114,118,699,801,285,544,412,828,017,828,691,221,973,317` g/win = `5.6364` g/exp-draw = `33,819.1` g/`W[16]`-match)

### Table 4.1: Phase-2 Per-`119*2^127`-Draw Window Breakdown (Disjoint From `target_compressions`)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `25,964,653,612,611,103,996,967,813,210,177,554` | `10,141,823,960,740,146,224,096,675,364,992` | `0` | `6,948,102,641,032,137,021,024,390,941,455,157,151` |
| `A2a_b0_raw_cv1` | `5,192,296,858,534,827,628,530,496,329,220,096` | `6` | `1,280` | `0` | `39,804,147,717,527,988,600,314,784,859,801,255,936` |
| `A2b_acc_cv1_prep` | `1,379,285,190,484,151,625,790,259,200,000,000` | `6` | `2,080` | `1,536` | `16,002,466,779,997,127,162,418,587,238,400,000,000` |
| `A2c_jo_prep` | `353,097,008,763,942,816,202,306,355,200,000,000` | `2` | `608` | `128` | `1,273,267,813,602,777,795,225,516,716,851,200,000,000` |
| `A3a_k6_lo10_jo` | `353,097,008,763,942,816,202,306,355,200,000,000` | `16` | `208` | `49,161` | `17,595,883,237,733,562,359,809,532,598,681,600,000,000` |
| `A3b_lo10_hit_hdr` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `5` | `130` | `1,075` | `29,328,020,923,995,825,931,933,913,901,712,675,962,880` |
| `A3b_mlin_s1` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `219` | `61` | `1,561` | `47,578,769,080,077,012,204,441,437,350,008,199,315,456` |
| `A3d_s2_bkt` | `80,594,688,132,936,349,028,095,808,818,632,458,240` | `3` | `9` | `59` | `7,656,495,372,628,953,157,669,101,837,770,083,532,800` |
| `A4a_k1562_w17_kill` | `3,388,297,951,768,455,450,648,225,068,724,781,056` | `12` | `65` | `2,469` | `9,148,404,469,774,829,716,750,207,685,556,908,851,200` |
| `A4b_confirm_full` | `94,447,329,657,392,904,273,920,000,000` | `34` | `3,840` | `0` | `4,705,743,752,849,944,062,543,790,080,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### Table 4.2: Phase-2 `LOCAL_NOINLINE` Caller-Side Call-Frame Accounting (`7` Callees; Excludes `compress47_reg` Internals)
| Callee | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `drain_p2_lo10_mask` | `16` | `0` | `0` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `48` | `951,179,056,994,459,219,414,072,883,298,789,490,688` | run_subwindow_r47 (16 uh sites, W_a=0, W_r=0 -> 48 g/call) |
| `r47v7_mlin_pb0 / r47v7_mlin_pb1` | `1` | `64` | `0` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `3` | `59,448,691,062,153,701,213,379,555,206,174,343,168` | drain_p2_lo10_mask (mutually exclusive 1 call per lo10 hit, K_f=1, W_r=0 -> 3 g/call) |
| `confirm_candidate_r47` | `1` | `1120` | `32` | `94,447,329,657,392,904,273,920,000,000` | `99` | `9,350,285,636,081,897,523,118,080,000,000` | drain_p2_lo10_mask (K_f=1, W_r=32 -> 99 g/call) |
| `compress47_reg` | `3` | `768` | `256` | `5,192,296,858,534,827,628,530,496,329,220,102` | `6,921` (call-frame mux) | `35,935,886,557,919,542,017,059,565,094,532,325,942` | run_subwindow_r47 (1 site) + confirm_candidate_r47 (2 sites); caller-side frame only; body billed in target_compressions |
| `run_subwindow_r47` | `1` | `96` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | run_window_r47 (2^70 sub-windows of 2^42 raw B_0) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 |

- **Phase-2 `LOCAL_NOINLINE` callees (`7`):** `drain_p2_lo10_mask`, `r47v7_mlin_pb0`, `r47v7_mlin_pb1`, `confirm_candidate_r47`, `compress47_reg`, `run_subwindow_r47`, `run_window_r47`. (`r47v7_minv_w0` is `ALWAYS_INLINE` with `0` call-frame gates.)

### Table 4.3: Phase-2 Stock Integer & Target-Compression Categories
| Ledger Category ID (`u64` variables/functions named; `compress47_reg` internals excluded) | Per-Win Count | Unit Cap | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `2,197,125,954,933,443,840,036,191,399,867,056,128` | `154` | `338,357,397,059,750,351,365,573,475,579,526,643,712` |
| `p2_int32_and` | `2,874,599,223,066,375,531,303,488,098,576,367,616` | `32` | `91,987,175,138,124,017,001,711,619,154,443,763,712` |
| `p2_int32_equal` | `188,894,659,314,785,808,547,840,000,000` | `63` | `11,900,363,536,831,505,938,513,920,000,000` |
| `p2_int32_not_equal` | `2,077,841,252,462,643,894,026,240,000,003` | `63` | `130,903,998,905,146,565,323,653,120,000,189` |
| `p2_int32_or` | `67,514,970,733,702,664,402,063,149,125,074,965` | `32` | `2,160,479,063,478,485,260,866,020,772,002,398,880` |
| `p2_int32_select` | `13,143,164,098,037,958,508,641,511,058,440,192` | `96` | `1,261,743,753,411,644,016,829,585,061,610,258,432` |
| `p2_int32_subtract` | `366,245,461,912,441,588,713,587,205,778,440,192` | `154` | `56,401,801,134,516,004,661,892,429,689,879,789,568` |
| `p2_int32_ucompare` | `737,673,465,341,143,793,362,408,043,437,883,393` | `125` | `92,209,183,167,642,974,170,301,005,429,735,424,125` |
| `p2_int32_xor` | `763,646,593,922,687,652,239,684,302,754,807,832` | `32` | `24,436,691,005,526,004,871,669,897,688,153,850,624` |
| `p2_int64_add` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s2v_hi, g_sub_n_k1562 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47] | `5,517,140,761,936,606,503,161,036,800,000,002` | `314` | `1,732,382,199,248,094,441,992,565,555,200,000,628` |
| `p2_int64_equal` [u64: hi, lim_hi, lo in phase2_online_r47] | `2` | `127` | `254` |
| `p2_int64_ucompare` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s2v_hi, g_sub_n_k1562 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47] | `20,771,722,890,086,994,250,080,382,730,895,362` | `253` | `5,255,245,891,192,009,545,270,336,830,916,526,586` |
| `target_compressions` (`compress47_reg`, billed exclusively here) | `5,192,296,858,534,827,628,530,496,329,220,102` | `82,533` | `428,535,836,625,454,928,665,507,453,539,522,678,366` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`114,118,699,801,285,544,412,828,017,828,691,221,973,317`** (`x R47_G_WIN = 889,544,891,150,421,182,085,983,451,040,904,563,896,784,471,483,402,264,380,421,457,287,851,157,598` g = `2^232.791317 D_47`) |

- **Grand Total Reconciliation (`B_TOTAL`):** `B_P0_TOT (452,847,700,910,366,496,502) + P1_G_WIN (2223479865927850255813892016065981318) * B_WIN_P1 (96,766,384,840,817,982,819,245,220,478,360,495,910) + R47_G_WIN (7794909096400347178233480817367494) * B_WIN_P2_TOT (114,118,699,801,285,544,412,828,017,828,691,221,973,317) + top_level_dispatcher (5,009)` = **`1,104,702,999,542,605,911,943,229,621,084,957,052,228,163,578,543,434,685,686,581,628,757,493,068,489` gates** => `time_log2 = 233.103835813924`.

---

## 5. Differential Mechanism, `H4 = 217.509570 b`, Live `2.35B`-Draw Audit, `288`-Core Panel, `sha256-r31` Calibration, & Replication Scope

### 5.1 Differential Mechanism & Schedule S4 Fiber Cardinalities (`S_32 -> Round 32 -> S_33 -> S_47`)
Schedule `S4` (`p=10`, `K=32`, `Q=14`, `b=31`, `25b-CG` Floating-`W[22]` `k6` + dynamic `2q-SG(W[23]')`) yields deterministic `r=24`, 7-step convergence to `dS_32=(0..0, 80000000_x)`, Round-32 cancel (`dW[32]=2^31`), and 14 quiet rounds (`S_33..S_47`). Online `base_pin_f = (715810 / 2^32) * (190464 * 0.125 / 2^224) = 1.471776232060e-67` (`222.011624 b`, exact `2^22` `lo10` `K=1,562` census) x `prod_i = R(c_i)*p_fl(c_i)` (`mean = 2^-23.995704`); Phase-1 8-eq chain `H4_EXACT_8EQ = 215.678072 b`.
```text
ML[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 280452db 701f973f 5094126f 325c2418 06f39d52 fcd45c93
MR[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 49a3ae25 3d10c222 232e0100 8432247d 90f19e3b 92a3c0e3
dW[0..9]=0, W10=280452db(dW=219f5b4a), W11=701f973f(dW=ccf12ae3), W22=116030aa(k6,dW=eeffe000), W23=2c8a5d18(2q-SG,dW=80000000), dW[24..31]=0, dW[32]=80000000, dW[33..46]=0
S_24 -> r=24 -> dA_24=80000000, dE_24=0 -> r=25..31 -> S_32=(0..0, 80000000) -> r=32 cancel -> S_33^L==S_33^R -> S_47^L==S_47^R
```

### 5.2 Declared `H4_r47_v7 = 217.509570 b` (`H4-phase1-core`, `FORTRESS-4B`) & Fixed-Bound Sensitivity
Charging exact 8-eq S4 (`215.678072 b`) + `96x2,048` (`211.1B`-leaf, `6a32f9135ce51f2d2ad0966a4cfc8b14655e5f48a63765fa8d8eebbb929e1e0a`) full-32b `eq19` assay (`49,863/49,152`, `rat=1.014465`) + `1.6T` `L7 eq12` Wilson99 (`+0.831498 b`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec` -> `H4_BASE_B = 216.509570 b`) + declared floor `rho_chain_eff >= 0.50` (`+1.000000 b`) gives **`H4_r47_v7 = 217.509570 b`** (`lam_LCB = 9.400000`, `P(N >= 1) >= 0.999917275934`). Primary endpoint **`p_os99_288 = 0.579897`** supplies claimed `success_probability = 0.39`.

**Table 5.1A — `H4` Transfer Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`):**
| `H4` Scenario (`Delta_P1` Above `216.5096 b`) | True `H4` | Primary `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`216.2945 b`) | `216.2945 b` | `0.5799` | `0.6048` | `0.6972` | `PASS >= 0.39` | `232.9343 b` |
| `1.6T L7 W99` Baseline (`216.5096 b`) | `216.5096 b` | `0.5799` | `0.6048` | `0.6972` | `PASS >= 0.39` | `232.9560 b` |
| **SUBMITTED FLOOR (`rho_chain_eff=0.50`, `+1.0000 b`, `lam_LCB=9.4000`)** | `217.5096 b` | `0.5799` | `0.6047` | `0.6971` | `PASS >= 0.39` | `233.1038 b` |
| **FORTRESS-4B stress (`+4.0000 b` above baseline)** | `220.5096 b` | `0.4008` | `0.4180` | `0.4819` | `PASS >= 0.39` | `234.3447 b` |
| **Crossing primary `p_os99_288 < 0.39` (`+4.0745 b`, exact `+4.0740 b`)** | `220.5841 b` | `0.3899` | `0.4066` | `0.4687` | `BELOW-0.39` | `234.3942 b` |
| **Crossing `p_os99_strat < 0.39` (`+4.1830 b`, exact `+4.1825 b`)** | `220.6926 b` | `0.3739` | `0.3899` | `0.4495` | `BELOW-0.39` | `234.4679 b` |
| Severe stress `rho_chain_eff=1/32` (`+5.0000 b`) | `221.5096 b` | `0.2576` | `0.2687` | `0.3097` | `BELOW-0.39` | `235.0752 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`, Widened `<= -0.8181 b` Margin):**
| Online Departure | Primary `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.5799` | `0.6047` | `0.6971` | `0.5616` | `PASS >= 0.39` | `233.1038 b` |
| Online `-0.5000 b` (`0.707x`) | `0.4596` | `0.4869` | `0.5722` | `0.4451` | `PASS >= 0.39` | `233.5191 b` |
| Online `-0.7500 b` (`0.595x`) | `0.4043` | `0.4313` | `0.5094` | `0.3916` | `PASS >= 0.39` | `233.7352 b` |
| **Just past primary `p_os99_288 < 0.39` (`-0.8186 b`, exact `-0.8181 b`)** | `0.3899` | `0.4166` | `0.4925` | `0.3776` | `BELOW-0.39` | `233.7953 b` |
| **Just past `p_os99_strat < 0.39` (`-0.9471 b`, exact `-0.9466 b`)** | `0.3638` | `0.3899` | `0.4612` | `0.3523` | `BELOW-0.39` | `233.9089 b` |
| Online `-1.0000 b` (`0.500x`) | `0.3534` | `0.3792` | `0.4486` | `0.3423` | `BELOW-0.39` | `233.9560 b` |
| Drop all 8 public-seed runs (`H12`, `0.0000 b`) | `0.5799` | `0.6047` | `0.6971` | `0.5616` | `PASS >= 0.39` | `233.1038 b` |

### 5.3 Live Compiled-C99 `2.35B`-Draw Guard-Tree Audit (`H1`/`H2`), `288`-Core Panel (`H3`/`H5`/`H6`), Exact `H11`, & `NOT_FEASIBLE_AT_CAP` Scope
- **Exact `2^22` Guard-Tree Census + `2.35B`-Draw (`160` Real Acc `CV_1`s x `14,680,064` Draws = `2,348,810,240` Draws) Live Audit (Participant-Run Receipt `8682c21a8c04b35648f8645c10ed322b42cffcaf212ab581503911d7c5b4c881`):**
  1. **Exact `2^22 = 4,194,304` Census (`R[0..9]==0`) Through `r47v7_mlin_pb0/1`:** **`ex_k1562 = 715,810 (0.17066240 -> 715,810 / 2^32)`**, `ex_bad = 0`, `ex_s2v_hi = 1,106,848 (mean_s2v = 3.958397/lo10)`, `fn = 0 / 9,269` (`50M` planted check).
  2. **2.35B-Draw Census (`571` raw -> `160` acc `CV_1`s, `bad = 0`):** `LO10 = 2,296,026 (p=0.000977527, mean=14350.16, Fano=0.489, max=14,589)`; `S2V_HI = 606,129 (mean_hi=3788.31, mean_s2v/lo10=3.959857, Fano=0.216, max_hi=3,859)`; `K1562 = 392,811 (mean=2455.07, Fano=0.937, max=2,554, p_K|lo10=0.17108299, rat=1.002464)`; `W[17]'` bit uniformity: `max_|z| = 1.9258`.
- **Participant-Run Archival `288`-Core (`3 x 96`) 47R FIPS-180-4 Panel (`H3`/`H5`/`H6`, `r47_v2_panel288.jsonl` `6c7bcea8aade5b4603ebfd087f9cffc302159cff888df13f93e2765b761de921`, canonical SHA-256 `b3c629312ef0abc3633c5ebf8b4436e2f6dc1a0c5bcc8d01ac958059757cd010`):** Consecutive `cid=0..287`, `288/288` retained, `0` dropped; Phase 0 derives zero-magic anchor `(0x000d0000, 0x00050000)` (`|2q-SG|=196,608 > SG_REF=190,464`, conservatively scored at `190,464`, transfer declared under `H6`). `32,363` 47R tail hits (`bad0=0, berr=0`, `p_fl=2^-28.187867`, `R_mean=18.280979`, `prod_mean=2^-23.995704`, Cohorts `2^-23.9949/2^-24.0066/2^-24.0123 b`, `P(F_32|47R)=0.123073`, `ANOVA F=0.2890`, `TOST90=0.052711 b < 0.060 b`). **Selected primary endpoint** `n=288` Order-Stat 99% LCB **`p_os99_288=0.579897`** (corroborating: stratified `p_os99_strat=0.604713`, pooled `B_g=1.0` `p_eb99_bg1=0.697110`, cohort LCBs `[0.656519, 0.561644, 0.616856]`, all `>> 0.39`). **Holdout status:** none is claimed; panel replay is provenance verification only (`probability_inference: none`).
- **Single-Core `M_max=1` `H11` Composition:** `p_win >= 4.227607429257e-36 >= 9.400000/P1_G_WIN`, `P(N>=1) >= 1 - exp(-lam_LCB) = 0.999917275934` (`P(N=0) <= 8.272e-05`), `P(coll) >= (1 - exp(-lam_LCB))*E[g_1(C_1)] - EPS_CAP_TOTAL` (`<= 3.58e-07 << 5e-5`).
- **Explicit 8.5-Second Sandbox Scope (`NOT_FEASIBLE_AT_CAP` Disclosure):** Direct empirical measurement of full-scale H1 PRG joint law (`~2^221..2^224` calls), full-width H2 nine-word joint density (`2^-222.01`), fresh runtime-anchor full-chain H3/H4/H5/H6 core generation (`~2^217.5` work/core), rare `2^42`-window H7/H8/H10 overflow tails, and end-to-end H11 full-47R collisions are **`NOT_FEASIBLE_AT_CAP`** inside the 8.5s pure-Python organizer sandbox; those score-driving laws remain explicitly declared heuristics (`H1..H8, H10..H11`), while the 8 organizer scripts verify deterministic algebra, KATs, witness/panel integrity, and finite bound arithmetic with `probability_inference: none`.

Raw verbatim `288`-core panel receipt (`N_0=131072, BF1=262144, denom=34359738368`, triples `sum_sg_64/fl_r47/fl_f32`, SHA-256 `b3c629312ef0abc3633c5ebf8b4436e2f6dc1a0c5bcc8d01ac958059757cd010`):
```text
c000..015: 3421480/114/17 3394882/112/11 3570148/102/13 3424028/119/10 3451312/105/9 3449148/125/15 3425912/125/18 3327096/101/13 3416434/116/19 3406288/115/14 3420452/117/18 3493224/112/12 3634804/105/13 3509832/100/10 3404252/100/12 3522080/101/16
c016..031: 3725808/106/13 3672032/108/11 3420040/102/11 3428307/118/14 3621416/127/14 3408820/119/16 3411749/122/17 3586588/117/13 3478648/110/14 3316244/135/22 3525784/105/9 3436912/110/12 3398228/119/16 3501472/127/15 3394452/117/18 3493462/113/11
c032..047: 3631172/107/11 3463904/104/13 3329028/99/7 3463944/106/11 3393216/116/9 3300604/101/10 3535204/126/16 3439936/101/13 3385672/112/15 3541928/117/19 3308172/108/17 3534488/103/18 3368404/115/10 3302576/127/16 3528996/118/11 3660672/132/21
c048..063: 3537888/98/17 3644952/104/13 3590588/99/11 3730112/109/13 3365579/122/13 3511064/131/13 3504244/127/12 3700184/110/13 3279664/122/12 3449380/136/17 3313304/100/12 3741488/126/13 3395058/113/12 3459432/112/14 3420504/113/11 3326862/125/15
c064..079: 3487352/109/13 3507832/125/23 3452652/102/7 3337892/115/16 3304900/104/13 3475666/103/15 3385952/136/19 3608680/142/18 3416840/101/13 3558652/115/13 3581236/128/22 3654368/103/15 3318548/104/9 3347912/117/15 3698960/108/12 3495520/116/14
c080..095: 3424896/113/20 3613280/104/14 3499428/117/18 3672920/130/15 3492016/124/18 3716592/100/14 3432864/113/11 3478944/121/20 3290070/103/12 3446244/104/12 3359708/114/18 3560688/121/13 3479080/97/15 3334648/104/11 3419614/115/11 3462798/95/16
c096..111: 3323416/106/8 3528952/115/19 3520736/104/12 3516064/114/15 3708040/102/15 3537704/120/19 3409712/105/20 3731808/138/16 3754464/95/11 3469348/123/15 3371034/121/12 3352172/116/9 3509104/110/16 3294705/106/8 3323032/104/12 3452160/101/8
c112..127: 3363707/92/9 3449096/114/13 3641472/122/13 3565120/120/18 3425716/121/20 3417468/104/9 3650248/150/26 3317688/131/14 3319176/112/14 3462624/109/16 3316752/104/14 3494168/116/13 3451096/114/13 3471044/91/10 3447296/127/10 3466656/131/15
c128..143: 3440470/120/13 3365124/151/16 3292096/102/10 3487576/93/11 3430388/99/16 3481152/126/13 3417214/118/15 3419568/115/16 3331812/107/20 3574448/116/11 3463368/122/14 3363330/138/25 3390799/115/15 3431232/131/15 3446452/114/17 3485528/118/10
c144..159: 3700504/114/9 3553744/97/14 3519560/116/10 3592472/109/9 3344790/97/11 3564064/109/12 3756352/122/15 3744904/113/15 3456272/95/10 3438272/95/14 3680976/124/17 3420832/111/14 3552300/102/17 3674464/129/17 3728832/96/13 3527888/107/14
c160..175: 3563792/127/10 3430664/102/17 3433844/106/14 3319740/120/17 3558912/126/18 3437356/112/10 3427756/109/12 3322864/103/11 3481542/91/9 3616064/106/11 3582164/70/8 3505950/105/8 3598504/101/14 3697784/122/13 3390777/107/15 3304268/130/13
c176..191: 3346676/109/14 3451443/123/9 3400010/89/10 3726928/112/15 3721368/89/13 3593872/105/16 3302204/123/15 3450355/143/19 3299956/125/22 3479372/105/13 3476752/103/14 3388840/119/16 3564984/107/11 3672776/105/17 3339896/102/14 3518406/128/10
c192..207: 3602652/117/10 3568704/111/12 3723312/117/8 3401060/118/10 3449352/123/13 3578348/95/11 3450888/124/12 3415933/118/13 3359504/121/17 3449168/112/11 3448820/116/17 3510214/105/14 3411722/103/14 3510464/115/13 3399264/118/11 3368081/117/13
c208..223: 3412550/115/13 3733504/126/11 3694184/106/8 3577768/113/16 3279348/128/13 3519864/120/11 3450840/127/17 3439324/117/18 3503744/119/17 3455640/115/14 3294556/116/15 3450224/102/15 3451192/114/8 3433898/120/17 3350952/116/20 3718800/118/21
c224..239: 3510864/109/17 3356008/103/13 3543232/117/12 3713088/96/13 3662880/117/19 3595568/99/11 3336593/127/15 3377317/108/12 3628248/115/13 3315512/116/18 3356900/108/5 3410723/103/13 3565192/126/21 3325676/134/19 3426280/93/13 3537284/83/13
c240..255: 3398624/108/7 3585912/109/12 3532544/114/11 3506080/134/17 3639420/101/14 3359528/101/11 3409904/127/12 3364292/93/11 3729584/149/21 3300961/125/18 3542368/105/19 3633604/100/14 3312496/103/15 3319206/96/16 3438680/101/13 3712872/106/14
c256..271: 3738254/101/11 3561696/118/12 3693376/97/14 3459240/104/11 3474720/114/14 3527018/106/8 3484816/95/16 3378711/111/12 3437560/131/16 3638848/100/12 3323748/100/12 3523816/106/12 3500268/119/14 3619956/124/16 3550566/124/9 3551560/103/12
c272..287: 3553350/95/9 3493016/122/13 3729440/111/15 3328032/121/15 3419768/103/18 3416206/120/14 3574552/114/14 3448056/114/16 3478904/87/17 3462992/95/11 3451536/110/18 3446824/103/10 3316912/99/9 3453080/120/18 3367912/125/19 3401364/94/14
```

### 5.4 End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

To validate the identical two-phase standard-IV `B_0 -> CV_1` + constructive `S_p` core-collection + online fiber/tail closure pipeline and `hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_31 = 43,779`) cost model against realized end-to-end work with zero retroactive tuning, we executed a pre-declared 12-seed calibration benchmark against the official `sha256-r31-prefix-v1` profile (`M = 2^20 = 1,048,576` distinct 32-bit `CV_1[0]` targets, direct-mapped 1-probe `2^21`-slot `u64` table, `memory_log2_bytes = 26`, pure-C99 zero-SAT solver).

- **Pre-Declaration Lock (Before Running Any Benchmark Seed):** All stage probabilities (`P(CV_1[0]) = 2^-12`, `P(F_6) = 2^-9`, `P(W[20]_relax64) = 2^-12.661938` via exact `W_5 x 2^26` stratified integration, `P(E_13 & E_15 | W[20]) = 1 - 1.1e-14`), exact `v3 --addressed-memory` gate ledger (`46.831470 log2 D_31`, `norm_tm = 52.831470`), ALU-only prediction (`33.550938 log2 D_31`), and 12 fresh pre-committed seeds (`ca11b20261226001..00c`) were locked and hashed (`predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`) at `2026-12-26T10:12:07Z`, prior to execution (`10:14:21Z..10:20:24Z`, `362 s` total).
- **12/12 Real Verified Ordinary `sha256-r31` Collisions:** All 12 seeds produced strictly distinct 128-byte two-block ordinary collisions `(m0 = B_0 || M_L, m1 = B_0 || M_R)` (3 padded blocks under standard IV) verified bit-exact by `verifier/hash_functions.py:digest(m, "sha256", 31)` with `m0 != m1`, shared `B_0`, and unequal digests at `r in {29, 30, 32, 64}`.
- **Measured vs. Pre-Declared Calibration (`169.17B` Total Sweeps Executed):** Official `hashsmash-gate-ledger-v3 --addressed-memory` realized 12-seed mean **`46.883524 log2 D_31`** vs pre-declared **`46.831470 log2 D_31`** -> **`1.0367x` (`+0.0521 b`)**, 95% CI `[0.436x, 1.637x]`; Phase-2 sweeps to first collision `14,097,276,650` vs `13,591,050,351` (`1.0372x`, KS `D = 0.1682`, `p > 0.80`); pooled stage rates `P(CV_1[0]) = 1.00010x`, `P(F_6 | CV_1[0]) = 1.00062x`, `P(W[20]_relax64 | F_6) = 0.96339x`, `P(E_13 & E_15 | W[20]) = 12/12`, combined `0.96409x`; fixed-budget `8/12` at `lambda = 1` vs `63.2%`, `9/12` at `lambda = 2` vs `86.5%` (`12/12` by `2.60x`).
- **Verified Witness #1 (`seed = ca11b20261226001`):** `m0 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`, `m1 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`, `digest31 = d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`.
*Methodology Scope Note:* `sha256-r31` calibration (`12/12`, `1.0367x`, `r31_cal_wit_ok=1`) is methodology evidence only and NOT declared as a 47R experiment in `experiments/manifest.json`.

### 5.5 Eight Pure-Python Deterministic Public-Seed Experiments (`H12-public-seed-replication`, `65,336 B <= 65,536 B`, Byte-Identical x2, `probability_inference: none`, `0.0000 b` Sensitivity)
Verbatim Trial-0 observations under `sha256-r47-prefix-v1` (`target_config_sha256=226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`):
1. `r47-p10-v7-consistency` (`af30a583f3bfd926b0e5cd413aa42c667b113f03f8cf9cb8e4d1551e87c26d6d`, H11 `162/256`): `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f21_f20_f19_ok":1,"f18_to_f14_ok":1,"f13_f12_cnt":36,"f10_f11_k6_ok":1,"h4_exact_b":215.678072,"g_r16_hdr":597,"g_w17_kill":2328,"bern_xor_e3":28.41,"bern_k1562_e4":9.26,"all_kat_ok":1}`
2. `r47-p10-v7-fips-s33-witness` (`b70d6d041f8544853dda5a880ffa15da161e8cf511dd90c825472ce07348b944`, 8b `18` pairs, `backsolve=18/18`): `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":824,"p2_prefix_hits":194,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. `r47-p10-v7-h1h2-h3-smc` (`46c7629caab9168556f55d251ab55c71f725cbf1f490b75098157017a615534a`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":1,"smc_f32_47r":0,"smc_pool_b":28.0,"h1_col24":110,"h1_hit16":3,"h1_hit12":18,"h2_m17_cnt":677,"h2_f32_cnt":4165,"h2_joint_cnt":80,"h2_exp_prod":86.05,"h2_cp99_rat_lo":0.4741,"complete":1}`
4. `r47-p10-v7-h4-eq19-live` (`a1c153422be3aec932a065f2ded0fe7416d9ae5f21867b5e8728166e3917a86e`, `4,336` outers/arm, `lo6 rho=1.00688`, `lo8 rho=0.99253`): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":1045,"q_lo6":1002,"rho_lo6":1.04291,"lcb99_lo6":0.94173,"prod_lo8":243,"q_lo8":232,"rho_lo8":1.04741,"lcb99_lo8":0.84635,"n_bridge_fail":0,"complete":1}`
5. `r47-p10-v7-iv-to-s10-binding` (`cec1d9b2585af77b394736b8239f506f72c7aba088702845ccfe3b2328a8a72d`, `8,192/8,192` `lo10+K=1,562` binding): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k1562_rec_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `r47-p10-v7-h6-panel-provenance` (`dd5e4a9a28bfe903e5799115b34331f7875e80e2e9aa4c2dfb7be75495f3778a`, 255-trial two-arm `A:2/510` vs `R:1/502`, `biject_err=0`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.579897,"p_os99_strat":0.604713,"p_eb99_bg1":0.69711,"coh_min_p_os99":0.561644,"anova_F":0.289013,"tost90_b":0.052711,"f32_given_47r":0.123073,"live_cores":6,"live_r47_hits":1,"live_biject_err":0,"live_p_mean_e9":2.445319,"complete":1}`
7. `r47-p10-v7-h8-h10-census` (`aca8125cc215bea1f00fbd5ac5109256c1fb35addc8d4000deb09adab207411a`, `4,088` w21, `u20=349,130`, `u19=475,471`, `xor=169,441`, `S2V=66,257/16,384`, `K1562=2,785/16,384`, `trips_det=0/256`): `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":178611,"u19_steps":242769,"xor_steps":86292,"eq19_hits":0,"lo10_samples":64,"mitm_s2v_trigs":300,"mitm_k1562_trigs":10,"eq8_kat_ok":1,"trips_det":0,"complete":1}`
8. `r47-p10-v7-h1-gen-balance` (`e4fcf97c9bdfc42e8bd3607135f358e68d7448ce7fe85af23a7a574aeaeff44f`): `{"n_p1":1024,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":113,"max_bit_dev":0.05078,"max_pair_dev":0.03175,"col16":0,"col24":0,"bal_eps_b":0.1545,"bal_margin_rem_b":2.3455,"bal_bound_ok":1}`

---

## 6. Measured Freestanding Compilation, Compiled Object & Stack Memory Receipt, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Toolchain & Artifacts (Participant-Run):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` | target `x86_64-linux-gnu` | flags `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r47_p10_v7.c -o r47_p10_v7.o` -> `PASS`; `r47_p10_v7.c` SHA-256 `cd52fefb069817792ef24a294728489cd28812c942abdc6de007cd63099fde7b` (`239,125` B); `r47_p10_v7.o` SHA-256 `bb55deea03501d532d7e2f1d9013eab76f65dfac484f3fb7a66e3ef8307bd44a` (`616,632` B); `r47_p10_v7.su` SHA-256 `7deeae18823228cfcc3978f062491555fbef82a35c80b95e7b7411ac98aa006b`; `nm -u` EMPTY (`0` undefined symbols); `objdump -d`: `0` varshifts; `0 B` `.rodata*`/`.data`/`.eh_frame`; `0` local arrays.
- **Call-Path Stack Derivation (`.su`):** max fn stack `2,328` B; deepest acyclic chains `P0 = 1,656` B, `P1 = 8,856` B, `P2 = 7,376` B (conservatively summing both `r47v7_mlin_pb0` + `r47v7_mlin_pb1` + `confirm_candidate_r47` + `compress47_reg`), plus `512 B` guard + `512 B` live scalar register state = `9,880` B, rounded up to `10,240` B.
- **Live Compiled C KAT:** `P0_DERIVED ca=000d0000 ce=00050000 w22=51c124be w23=ab504340 sg=196608 dt=1.8839 || LIVE_R47_V7_C_KAT_PASS p0_zero_magic=1 p0_dt=1.884s w17_5k_hit_miss=0 lo10_29M_hits=28607 k1562_hits=4896 fn_10k=0`.
```text
r47_p10_v7.o  :
section                size   addr
.text                564663      0
.data                     0      0
.bss                 263584      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                828318
```
| `.bss` Region (`r47_p10_v7.o`) | Exact Bytes |
|---|---:|
| Single fixed Phase-0 union bank (`g_p0_union[65536]`, `256 KiB`, `ab=16`, billed in `p0_mem_read_ab16`/`p0_mem_write_ab16`) | `262,144` B |
| Phase-0 derived runtime scalars (`g_p0_*`) | `536` B |
| Coins `g_coin0..7` (`32 B`) + 256-bit CTR `g_rng_ctr_0..3` (`32 B`) | `64` B |
| Single-core registers `g_c_*` + `g_ncores`, `g_p1_found_core` | `104` B |
| Phase-1 outer/DFS scalars `g_p1_*`, `g_o_*` | `120` B |
| Phase-1/2 cap/status counters + output buffers `g_r47_out_m0/m1[128]` | `588` B |
| ELF alignment padding | `28` B |
| **Total `.bss` (Phase 1/2 `0 B` RAM tables)** | **`263,584` B** |

- **Unified Peak Memory (counts live scalar register working state in the bytes; omits OS/process loader outside freestanding ELF object):** `.text = 564,695` B + `.data = 0` B + `.bss = 263,584` B + `.note.gnu.property = 32` B + stack-and-live-state `10,240` B = **`838,551` B (818.9 KiB) `<= 1,048,576` B** (**`+210,025` B = `+205.1` KiB headroom**) => **`memory_log2_bytes = 20`**. (Full `.su` table & `.c`/`.o`/`.su` preserved in sibling `_extras/R47_V7_COMPILED_MEMORY_RECEIPT.md`.)

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47 v7 (Schedule S4 FORTRESS-4B, Zero-Hardcoded-Target Exhibited Phase-0 + Lazy-nw19/Hierarchical-w21 Phase-1 + Zero-RAM 4-Level Binary-Tree uh-Hoist lo10 + S2-Cap48 Global-CSE 4-Level Guard-Tree S1 + Per-Bucket S2 + bool_w17 + Class-100 Literal compress47_reg Raw B_0 Phase-2): D_47=74473, N_47=82533, M_proc=1, B_P0_TOT=452847700910366496502 (preprocessing_path_witness_generation=1218268516546656), P1_WIN=2^100, P1_G_WIN=2223479865927850255813892016065981318, B_WIN_P1=96766384840817982819245220478360495910, B_pre=215158108392184729857246170044052488331379107060032421306160171469641905882 (2^230.743646 D_47), R47_G_WIN=7794909096400347178233480817367494, WIN_P2_EXP_DRAWS=119*2^127, CAP_G1=3, target_compressions=40473482013804074510289460120376383077584289513453152605793746164388, B_WIN_P2_TOT=114118699801285544412828017828691221973317, B_online=889544891150421182085983451040904563896784471483402264380421457287851157598 (2^232.791317 D_47), top_level_dispatcher=5009, B_TOTAL=1104702999542605911943229621084957052228163578543434685686581628757493068489, time_log2=233.103835813924, memory_log2_bytes=20 (838551 B <= 1048576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean circuit basis (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g, w-bit write-enable=3*w g, 1-hot decode=3g/site, universal K_f-site LOCAL_NOINLINE call frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call; Phase-0 addressed_memory_caps (width=32, address_bits=16, single fixed bank g_p0_union[65536]): read=3*32*65535=6291360g, write=2*65535+3*32*65536=6422526g.
[LEDGER-CITE:PREPROC_PATH_SETUP] Exhibited zero-hardcoded-target preprocess_select_path_and_witness(void) under enforced bounds (P0_CAP_SOLVE_CALLS=1,048,576, P0_CAP_JOINT_CALLS=65,536, P0_CAP_COLLECT_CALLS=64, P0_CAP_D13_HITS=16, P0_CAP_SG_CALLS=16,384, P0_BT_SOLVE_MAX=4,096+1, P0_PROP_MAX=64+1, P0_HT_N=16,384+1, P0_HT_PROBE_MAX=64+1): preprocessing_path_witness_generation = 3*52261543206718 (dc) + 3*337191188036608 (wb) + 49910322816678 (49 internal p0_* frames) = 1218268516546656 g (decode + mux); total B_P0_TOT = 452847700910366496502 g (sum of 8-stage p0_* adder/XOR/AND/mux rows + preprocessing_path_witness_generation) summed into preprocessing_log2 & B_TOTAL.
[LEDGER-CITE:TARGET_COMP] Phase-2 target_compressions = (2 * R47_CAP_G1 + RAW_CV1_WIN) (5192296858534827628530496329220102) * R47_G_WIN (7794909096400347178233480817367494) = 40473482013804074510289460120376383077584289513453152605793746164388 exact compress47_reg calls billed exclusively at N_47=82533 g/call (0 compress47_reg internals in p2_* or p2_ctrl_wb_frame_direct).
[LEDGER-CITE:P0_int32_add] Phase-0 int32_add = 95187845433720, unit_cap=154.
[LEDGER-CITE:P0_int32_and] Phase-0 int32_and = 137830987066488, unit_cap=32.
[LEDGER-CITE:P0_int32_equal] Phase-0 int32_equal = 1956702007016, unit_cap=63.
[LEDGER-CITE:P0_int32_not_equal] Phase-0 int32_not_equal = 48265677528754, unit_cap=63.
[LEDGER-CITE:P0_int32_or] Phase-0 int32_or = 40537409179112, unit_cap=32.
[LEDGER-CITE:P0_int32_select] Phase-0 int32_select = 309237645376, unit_cap=96.
[LEDGER-CITE:P0_int32_subtract] Phase-0 int32_subtract = 175028846100, unit_cap=154.
[LEDGER-CITE:P0_int32_ucompare] Phase-0 int32_ucompare = 42754702311640, unit_cap=125.
[LEDGER-CITE:P0_int32_xor] Phase-0 int32_xor = 48222211482944, unit_cap=32.
[LEDGER-CITE:P0_mem_read_ab16] Phase-0 mem_read_ab16 = 50347088005184, unit_cap=6291360. [SINGLE fixed bank g_p0_union[65536] (2^16)]
[LEDGER-CITE:P0_mem_write_ab16] Phase-0 mem_write_ab16 = 21185488736512, unit_cap=6422526. [SINGLE fixed bank g_p0_union[65536] (2^16)]
[LEDGER-CITE:P1_int32_add] Phase-1 per-window int32_add = 11447943071867106653101960047099908 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=154.
[LEDGER-CITE:P1_int32_and] Phase-1 per-window int32_and = 21385605052980021075668913342119936 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=32.
[LEDGER-CITE:P1_int32_equal] Phase-1 per-window int32_equal = 25711198978578195831406611922948 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=63.
[LEDGER-CITE:P1_int32_not_equal] Phase-1 per-window int32_not_equal = 2611004947685795191971953636278272 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=63.
[LEDGER-CITE:P1_int32_or] Phase-1 per-window int32_or = 1242265517590981023228401498980352 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=32.
[LEDGER-CITE:P1_int32_select] Phase-1 per-window int32_select = 635063240448547986202603552768 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=96.
[LEDGER-CITE:P1_int32_subtract] Phase-1 per-window int32_subtract = 36689969098878338457062359785537536 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=154.
[LEDGER-CITE:P1_int32_ucompare] Phase-1 per-window int32_ucompare = 5204345490333725612520389530877953 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=125.
[LEDGER-CITE:P1_int32_xor] Phase-1 per-window int32_xor = 11409607340870144508180861577854976 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=32.
[LEDGER-CITE:P1_int64_add] Phase-1 per-window int64_add = 9825023927908075910745647218690 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=314.
[LEDGER-CITE:P1_int64_equal] Phase-1 per-window int64_equal = 3802951800684688204490109616130 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=127.
[LEDGER-CITE:P1_int64_or] Phase-1 per-window int64_or = 5070602400912917605986812821504 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=64.
[LEDGER-CITE:P1_int64_ucompare] Phase-1 per-window int64_ucompare = 6022691135023115180854755721218 x P1_G_WIN (2223479865927850255813892016065981318), unit_cap=253.
[LEDGER-CITE:P2_int32_add] Phase-2 per-window int32_add = 2197125954933443840036191399867056128 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_and] Phase-2 per-window int32_and = 2874599223066375531303488098576367616 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_equal] Phase-2 per-window int32_equal = 188894659314785808547840000000 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 per-window int32_not_equal = 2077841252462643894026240000003 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_or] Phase-2 per-window int32_or = 67514970733702664402063149125074965 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_select] Phase-2 per-window int32_select = 13143164098037958508641511058440192 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=96 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_subtract] Phase-2 per-window int32_subtract = 366245461912441588713587205778440192 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 per-window int32_ucompare = 737673465341143793362408043437883393 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=125 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_xor] Phase-2 per-window int32_xor = 763646593922687652239684302754807832 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_add] Phase-2 per-window int64_add = 5517140761936606503161036800000002 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=314 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_equal] Phase-2 per-window int64_equal = 2 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=127 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 per-window int64_ucompare = 20771722890086994250080382730895362 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=253 (excluding compress47_reg internals).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v7.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == cd52fefb069817792ef24a294728489cd28812c942abdc6de007cd63099fde7b` (`239,125` bytes).

```c
/* r47_p10_v7.c: freestanding pure-FIPS R=47 v7 attack (single bank g_p0_union[65536], lazy-nw19 DFS, 4-lvl binary-tree uh hoist + 32b lo10 + S2-cap48 Guard-Tree K=1562 + literal compress47_reg B_0 + bool_w17) */
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;
typedef struct{u64 w0,w1,w2,w3;}u256_t;
typedef struct{u32 w[8];}state8_t;
typedef struct{u32 w[16];}blk16_t;
typedef struct{u32 k0,k1,k2,k3,k4,k5,k6,k7,v0,v1,v2,v3,v4,v5,v6,v7;}p0_ms_t;
#define P0_HT_N 16384u
#define P0_HT_M (P0_HT_N - 1u)
#define P0_UNION_N 65536u
#define P0_UNION_M 65535u
#define P0_OFF_HT13_K 0u
#define P0_OFF_HT13_D17 16384u
#define P0_OFF_HT13_U 32768u
#define P0_OFF_TMP_K 0u
#define P0_OFF_TMP_U 16384u
#define P0_OFF_STK 49152u
#define P0_OFF_BUF 50176u
#define P0_OFF_D16 52224u
#define P0_OFF_D14 54272u
#define P0_OFF_D15 56320u
#define P0_OFF_E17 58368u
#define P0_OFF_E14 60416u
#define P0_OFF_E15 61440u
#define P0_OFF_E16 61952u
#define P0_OFF_D17_ALL 62208u
#define P0_OFF_DP0 62720u
#define P0_OFF_DP1 62976u
#define P0_OFF_S0R 63232u
#define P0_OFF_S1R 63264u
#define P0_OFF_BS1R 63296u
#define P0_OFF_A 63328u
#define P0_OFF_RHS 63392u
#define P0_OFF_PBIT 63456u
#define P0_OFF_BAS 63488u
#define P0_OFF_PIV 63520u
#define P0_OFF_D20 63552u
#define P0_OFF_IMG 63616u
#define P0_OFF_C19 63624u
#define P0_OFF_OK12 63628u
#define P0_OFF_PAR 63692u
#define P0_HT_PROBE_MAX 64u
#define P0_PROP_MAX 64u
#define P0_STK_MAX 64u
#define P0_BT_SOLVE_MAX 4096u
#define P0_BT_C14_MAX 80u
#define P0_BT_C18_MAX 1600u
#define P0_D20_HI_MAX 4u
#define P0_D16_MAX 2048u
#define P0_D14_MAX 2048u
#define P0_D15_MAX 2048u
#define P0_BUF_MAX 2048u
#define P0_E14_MAX 1024u
#define P0_E15_MAX 512u
#define P0_E16_MAX 256u
#define P0_E17_MAX 2048u
#define P0_OK12_MAX 64u
#define P0_SG_PASSES 4u
#define P0_CAP_SOLVE_CALLS 1048576u
#define P0_CAP_JOINT_CALLS 65536u
#define P0_CAP_COLLECT_CALLS 64u
#define P0_CAP_D13_HITS 16u
#define P0_CAP_SG_CALLS 16384u
#ifndef P1_WIN_SUB_A
#define P1_WIN_SUB_A 16777216u
#define P1_WIN_SUB_B 16777216u
#define P1_WIN_SUB_C 1024u
#define P1_WIN_SUPER 16384u
#define P1_WIN_BLOCKS 16384u
#define P1_WIN_TRIALS 16384u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 120535085055837668ULL
#define P1_G_WIN_LO 15198683184502909830ULL
#endif
#define P1_OUT_BDET_U20_HI 321369122u
#define P1_OUT_BDET_U19_HI 328292286u
#define P1_OUT_BDET_XOR_HI 324830706u
#define P1_OUT_BDET_EQ19 1073741824u
#define P1_OUT_BDET_EQ18 1073741824u
#define P1_OUT_BDET_EQ17 2147483648u
#ifndef P1_SUB_U20_CAP_HI
#define P1_SUB_U20_CAP_HI 24354838709677419ULL
#define P1_SUB_U19_CAP_HI 33387096774193548ULL
#define P1_SUB_XOR_CAP_HI 12100000000000000ULL
#define P1_CAP_EQ19 3300000000000ULL
#define P1_CAP_EQ18 2147483648u
#define P1_CAP_EQ17 2147483649u
#endif
#ifndef R47_P2_SUB_HI
#define R47_P2_SUB_HI 16777216u
#define R47_P2_SUB_LO 16777216u
#define R47_P2_SUB_C 4194304u
#define R47_SUB_TOP 16384u
#define R47_SUB_OUT 16384u
#define R47_SUB_IN 16384u
#endif
#ifndef R47_G_WIN_HI
#define R47_G_WIN_HI 422562868832213ULL
#define R47_G_WIN_LO 15422568439050361286ULL
#endif
#define R47_CV_BDET_ACC 1u
#define R47_CV_BDET_LO10 262144u
#define R47_CV_BDET_S2V_HI 1485484u
#define R47_CV_BDET_K1562 262144u
#define R47_CV_BDET_W17 262144u
#ifndef R47_SUB_CAP_ACC
#define R47_SUB_CAP_ACC 1168300000000ULL
#define R47_SUB_CAP_LO10 16785000000000000ULL
#define R47_SUB_CAP_S2V_HI 4550000000000000ULL
#define R47_SUB_CAP_K1562 2870000000000000ULL
#define R47_SUB_CAP_W17 80000000u
#define R47_CAP_G1 3u
#endif
#define R47_MAX_CORES 1u
#define B31_DK 0x80000000u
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
#define SHA256_K_42 0xc24b8b70u
#define SHA256_K_43 0xc76c51a3u
#define SHA256_K_44 0xd192e819u
#define SHA256_K_45 0xd6990624u
#define SHA256_K_46 0xf40e3585u
#define SHA256_K_47 0x106aa070u
#define SHA256_K_48 0x19a4c116u
#define SHA256_K_49 0x1e376c08u
#define SHA256_K_50 0x2748774cu
#define SHA256_K_51 0x34b0bcb5u
#define SHA256_K_52 0x391c0cb3u
#define SHA256_K_53 0x4ed8aa4au
#define SHA256_K_54 0x5b9cca4fu
#define SHA256_K_55 0x682e6ff3u
#define SHA256_K_56 0x748f82eeu
#define SHA256_K_57 0x78a5636fu
#define SHA256_K_58 0x84c87814u
#define SHA256_K_59 0x8cc70208u
#define SHA256_K_60 0x90befffau
#define SHA256_K_61 0xa4506cebu
#define SHA256_K_62 0xbef9a3f7u
#define SHA256_K_63 0xc67178f2u
#define ALWAYS_INLINE __attribute__((always_inline)) static inline
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 S0(u32 x){return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w,t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}
ALWAYS_INLINE void store_u32_be(u8 *p,u32 v){p[0]=(u8)(v>>24u);p[1]=(u8)(v>>16u);p[2]=(u8)(v>>8u);p[3]=(u8)v;}
ALWAYS_INLINE u32 bool_lfsr4(u32 s){return ((s>>1u)|(((s^(s>>1u))&1u)<<3u))&15u;}
ALWAYS_INLINE u32 bit_at(u32 x,u32 b){return (x>>b)&1u;}
ALWAYS_INLINE u32 shl_at(u32 x,u32 b){return x<<b;}
ALWAYS_INLINE u32 bool_eq4_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u))&1u));}
ALWAYS_INLINE u32 bool_lfsr5(u32 s){return ((s>>1u)|(((s^(s>>2u))&1u)<<4u))&31u;}
ALWAYS_INLINE u32 bool_eq5_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u)|(s>>4u))&1u));}
ALWAYS_INLINE u32 bool_S0_64(u32 x){return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 bool_s0_61(u32 x){return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 bool_inc5(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;
b=(x>>4u)&1u;o|=(b^c)<<4u;return o;}
ALWAYS_INLINE u32 bool_inc19(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;
b=(x>>18u)&1u;o|=(b^c)<<18u;return o;}
ALWAYS_INLINE u32 bool_inc29(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;b=(x>>19u)&1u;o|=(b^c)<<19u;c&=b;b=(x>>20u)&1u;o|=(b^c)<<20u;c&=b;
b=(x>>21u)&1u;o|=(b^c)<<21u;c&=b;b=(x>>22u)&1u;o|=(b^c)<<22u;c&=b;b=(x>>23u)&1u;o|=(b^c)<<23u;c&=b;b=(x>>24u)&1u;o|=(b^c)<<24u;c&=b;
b=(x>>25u)&1u;o|=(b^c)<<25u;c&=b;b=(x>>26u)&1u;o|=(b^c)<<26u;c&=b;b=(x>>27u)&1u;o|=(b^c)<<27u;c&=b;
b=(x>>28u)&1u;o|=(b^c)<<28u;return o;}
ALWAYS_INLINE u32 bool_inc31(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;b=(x>>19u)&1u;o|=(b^c)<<19u;c&=b;b=(x>>20u)&1u;o|=(b^c)<<20u;c&=b;
b=(x>>21u)&1u;o|=(b^c)<<21u;c&=b;b=(x>>22u)&1u;o|=(b^c)<<22u;c&=b;b=(x>>23u)&1u;o|=(b^c)<<23u;c&=b;b=(x>>24u)&1u;o|=(b^c)<<24u;c&=b;
b=(x>>25u)&1u;o|=(b^c)<<25u;c&=b;b=(x>>26u)&1u;o|=(b^c)<<26u;c&=b;b=(x>>27u)&1u;o|=(b^c)<<27u;c&=b;b=(x>>28u)&1u;o|=(b^c)<<28u;c&=b;
b=(x>>29u)&1u;o|=(b^c)<<29u;c&=b;
b=(x>>30u)&1u;o|=(b^c)<<30u;return o;}
static u32 g_p0_union[P0_UNION_N];
static u32 g_p0_n_solve,g_p0_n_joint,g_p0_n_col,g_p0_n_d13,g_p0_n_sg,g_p0_sg_best,g_p0_n15_cur,g_p0_n16_hi,g_p0_n14_hi;
static u32 g_p0_core_xa,g_p0_core_me4_2q,g_p0_core_ve4_2q,g_p0_core_m_a22,g_p0_core_a1_22,g_p0_core_a2_22,g_p0_core_m_e23,g_p0_core_e1_23,g_p0_core_e2_23,g_p0_core_m_e22,g_p0_core_de21;
static u32 g_p0_k6_sup,g_p0_k6_b0,g_p0_k6_b1,g_p0_k6_b2,g_p0_k6_b3,g_p0_k6_b4,g_p0_k6_b5,g_p0_k6_l0,g_p0_k6_l1,g_p0_k6_l2,g_p0_k6_l3,g_p0_k6_l4,g_p0_k6_l5;
static u32 g_p0_cg25_mask_u0,g_p0_cg25_val_u0,g_p0_cg25_mask_u2,g_p0_cg25_val_u2,g_p0_cg25_mask_u4,g_p0_ring_ca,g_p0_ring_ce,g_p0_w23_ref,g_p0_w22_ref,g_p0_img23,g_p0_img32;
static u32 g_p0_dw22,g_p0_dw21,g_p0_dw20,g_p0_dw19,g_p0_dw18,g_p0_dw17,g_p0_dw16,g_p0_dw15,g_p0_dw14,g_p0_dw13,g_p0_dw12,g_p0_dw11,g_p0_dw10;
static u32 g_p0_f21_base,g_p0_f21_b0,g_p0_f21_b1,g_p0_f21_b2,g_p0_f21_b3,g_p0_f21_b4,g_p0_f21_b5,g_p0_f21_b6,g_p0_f21_b7,g_p0_f21_b8,g_p0_f21_b9,g_p0_f21_b10;
static u32 g_p0_f20_base,g_p0_f20_v0,g_p0_f20_v1,g_p0_f20_v2,g_p0_f20_v3,g_p0_f20_v4,g_p0_f20_v5,g_p0_f20_v6,g_p0_f20_v7,g_p0_f20_v8,g_p0_f20_v9;
static u32 g_p0_f19_base,g_p0_f19_v0,g_p0_f19_v1,g_p0_f19_v2,g_p0_f19_v3,g_p0_f19_v4,g_p0_f19_v5,g_p0_f19_v6,g_p0_f19_v7,g_p0_f19_v8;
static u32 g_p0_w18,g_p0_w17_0,g_p0_w17_1,g_p0_w16,g_p0_w15,g_p0_w14_0,g_p0_w14_1,g_p0_w11,g_p0_w10;
static u32 g_p0_f13_0,g_p0_f13_1,g_p0_f13_2,g_p0_f13_3,g_p0_f13_4,g_p0_f13_5,g_p0_f13_6,g_p0_f13_7,g_p0_f13_8,g_p0_f13_9,g_p0_f13_10,g_p0_f13_11,g_p0_f13_12,g_p0_f13_13,g_p0_f13_14,g_p0_f13_15;
static u32 g_p0_f12_0,g_p0_f12_1,g_p0_f12_2,g_p0_f12_3,g_p0_f12_4,g_p0_f12_5,g_p0_f12_6,g_p0_f12_7,g_p0_f12_8,g_p0_f12_9,g_p0_f12_10,g_p0_f12_11,g_p0_f12_12,g_p0_f12_13,g_p0_f12_14,g_p0_f12_15,g_p0_f12_16,g_p0_f12_17,g_p0_f12_18,g_p0_f12_19;
static u32 g_coin0,g_coin1,g_coin2,g_coin3,g_coin4,g_coin5,g_coin6,g_coin7;
static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;
static u32 g_ncores,g_p1_found_core,g_c_A2,g_c_A3,g_c_A4,g_c_A5,g_c_A6,g_c_A7,g_c_A8,g_c_A9,g_c_CR_BASE,g_c_WL_12,g_c_WL_13,g_c_WL_14,g_c_W17,g_c_W19,g_c_W20,g_c_W21,g_c_L22_0,g_c_L22_1,g_c_L22_2,g_c_L22_3,g_c_L22_4,g_c_L22_5,g_c_L22_6,g_c_L22_7;
static u32 g_p1_AL14,g_p1_AR14,g_p1_AL15,g_p1_AR15,g_p1_T18L,g_p1_T18R,g_p1_T17L,g_p1_T17R,g_p1_T16L,g_p1_T16R,g_p1_w21;
static u32 g_o_c16L,g_o_c16R,g_o_c12L,g_o_c12R,g_o_c15L,g_o_c15R,g_o_ne18L,g_o_ne18R,g_o_aaL,g_o_axL,g_o_aaR,g_o_axR,g_o_ngL,g_o_ngR,g_o_e17L,g_o_e17R,g_o_a13L,g_o_a13R,g_o_bd;
static u64 g_sub_u20_hi,g_sub_u19_hi,g_sub_xor_hi,g_sub_n_eq19;
static u32 g_outer_u20_lo,g_outer_u20_hi,g_outer_u19_lo,g_outer_u19_hi,g_outer_xor_lo,g_outer_xor_hi,g_outer_n_eq19,g_sub_n_eq18,g_sub_n_eq17;
static u64 g_p2_win_hi,g_p2_win_lo,g_sub_n_acc,g_sub_n_lo10,g_sub_n_s2v_hi,g_sub_n_k1562;
static u32 g_sub_n_w17,g_win_n_g1,g_p2_cv_lo10,g_p2_cv_s2v_lo,g_p2_cv_s2v_hi,g_p2_cv_k1562,g_p2_s2_hit,g_p2_s2_w1;
static blk16_t g_p2_cur_b0;static state8_t g_p2_cur_cv1;
static u32 g_p2_c_r_base,g_p2_w17_c,g_p2_w17_tgt,g_p2_cv_a2_k2_h,g_p2_AB,g_p2_AxB,g_p2_Fv,g_p2_ExF,g_p2_e_hi_top4,g_p2_e_hi_lo6,g_p2_e_mid0;
static u32 g_p2_jo_a0_lo,g_p2_jo_e0_lo,g_p2_jo_p0_c,g_p2_jo_p1_c,g_p2_jo_K_sc_32,g_p2_jo_K_sc,g_p2_jo_w0_jo,g_p2_em_lo,g_p2_em_hi,g_p2_uh;
u32 g_r47_found;u8 g_r47_out_m0[128];u8 g_r47_out_m1[128];
ALWAYS_INLINE u32  p0_rd(u32 idx){return g_p0_union[idx&P0_UNION_M];}
ALWAYS_INLINE void p0_wr(u32 idx,u32 val){g_p0_union[idx&P0_UNION_M]=val;}
ALWAYS_INLINE void p0_stk_push(u32 sp,p0_ms_t s){
u32 base=P0_OFF_STK+((sp&63u)<<4u);p0_wr(base+0u,s.k0);p0_wr(base+1u,s.k1);p0_wr(base+2u,s.k2);p0_wr(base+3u,s.k3);p0_wr(base+4u,s.k4);p0_wr(base+5u,s.k5);p0_wr(base+6u,s.k6);p0_wr(base+7u,s.k7);p0_wr(base+8u,s.v0);p0_wr(base+9u,s.v1);p0_wr(base+10u,s.v2);p0_wr(base+11u,s.v3);p0_wr(base+12u,s.v4);p0_wr(base+13u,s.v5);p0_wr(base+14u,s.v6);p0_wr(base+15u,s.v7);
}
ALWAYS_INLINE p0_ms_t p0_stk_pop(u32 sp){
u32 base=P0_OFF_STK+((sp&63u)<<4u);p0_ms_t s;s.k0=p0_rd(base+0u);s.k1=p0_rd(base+1u);s.k2=p0_rd(base+2u);s.k3=p0_rd(base+3u);s.k4=p0_rd(base+4u);s.k5=p0_rd(base+5u);s.k6=p0_rd(base+6u);s.k7=p0_rd(base+7u);s.v0=p0_rd(base+8u);s.v1=p0_rd(base+9u);s.v2=p0_rd(base+10u);s.v3=p0_rd(base+11u);s.v4=p0_rd(base+12u);s.v5=p0_rd(base+13u);s.v6=p0_rd(base+14u);s.v7=p0_rd(base+15u);
return s;
}
ALWAYS_INLINE u32 p0_lsb_mask(u32 x){return x&(0u-x);}
LOCAL_NOINLINE u32 p0_popcnt32(u32 x){u32 c=0u;for(u32 b=0u;b<32u;b++){c+=(x&1u);x>>=1u;}return c;}
LOCAL_NOINLINE u32 p0_signed_from_mask(u32 mask,u32 q){
u32 v=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if((mask&bit)!=0u){if((q&1u)!=0u)v=v-bit;else v=v+bit;q>>=1u;}bit<<=1u;}
return v;
}
LOCAL_NOINLINE void p0_init_lin_col(u32 bbit,u32 c0,u32 c1,u32 C1){
u32 rbit=1u;
for(u32 r=0u;r<32u;r++){
if((c0&rbit)!=0u)p0_wr(P0_OFF_S0R+r,p0_rd(P0_OFF_S0R+r)|bbit);
if((c1&rbit)!=0u)p0_wr(P0_OFF_S1R+r,p0_rd(P0_OFF_S1R+r)|bbit);
if((C1&rbit)!=0u)p0_wr(P0_OFF_BS1R+r,p0_rd(P0_OFF_BS1R+r)|bbit);
rbit<<=1u;
}
}
LOCAL_NOINLINE void p0_init_lin(void){
for(u32 r=0u;r<32u;r++){p0_wr(P0_OFF_S0R+r,0u);p0_wr(P0_OFF_S1R+r,0u);p0_wr(P0_OFF_BS1R+r,0u);}
u32 bbit=1u;
for(u32 b=0u;b<32u;b++){p0_init_lin_col(bbit,s0(bbit),s1(bbit),S1(bbit));bbit<<=1u;}
}
ALWAYS_INLINE u32 p0_sw_m(u32 *kp,u32 *vp,u32 m,u32 val,u32 *ch){
if(((*kp)&m)&((*vp)^val))return 0u;
u32 a=m&(~(*kp));if(a!=0u){*kp|=a;*vp|=(val&a);*ch=1u;}return 1u;
}
ALWAYS_INLINE u32 p0_x3_m(u32 *ka,u32 *va,u32 *kb,u32 *vb,u32 *kc,u32 *vc,u32 *ch){
u32 k0=*ka,k1=*kb,k2=*kc,v0=*va,v1=*vb,v2=*vc;
if(((v0^v1^v2)&(k0&k1&k2))!=0u)return 0u;
u32 dc=k0&k1&(~k2);if(dc){*kc|=dc;*vc|=((v0^v1)&dc);*ch=1u;}
u32 db=k0&k2&(~k1);if(db){*kb|=db;*vb|=((v0^v2)&db);*ch=1u;}
u32 da=k1&k2&(~k0);if(da){*ka|=da;*va|=((v1^v2)&da);*ch=1u;}
return 1u;
}
ALWAYS_INLINE u32 p0_lm0_m(u32 *ks,u32 *vs,u32 *kd,u32 *vd,u32 *ch){
u32 k=*ks,v=*vs,dk=*kd,dv=*vd;u32 k0=(k>>7u)|(k<<25u),v0=(v>>7u)|(v<<25u),k1=(k>>18u)|(k<<14u),v1=(v>>18u)|(v<<14u),k2=(k>>3u)|0xe0000000u,v2=(v>>3u);
if(((v0^v1^v2^dv)&(k0&k1&k2&dk))!=0u)return 0u;
u32 dd=k0&k1&k2&(~dk);if(dd){*kd|=dd;*vd|=((v0^v1^v2)&dd);*ch=1u;}
u32 d0=k1&k2&dk&(~k0);if(d0){u32 tv=(v1^v2^dv)&d0;if(!p0_sw_m(ks,vs,(d0<<7u)|(d0>>25u),(tv<<7u)|(tv>>25u),ch))return 0u;}
u32 d1=k0&k2&dk&(~k1);if(d1){u32 tv=(v0^v2^dv)&d1;if(!p0_sw_m(ks,vs,(d1<<18u)|(d1>>14u),(tv<<18u)|(tv>>14u),ch))return 0u;}
u32 d2=k0&k1&dk&(~k2);if(d2){u32 tv=(v0^v1^dv)&d2;if(!p0_sw_m(ks,vs,d2<<3u,tv<<3u,ch))return 0u;}
return 1u;
}
ALWAYS_INLINE u32 p0_lm1_m(u32 *ks,u32 *vs,u32 *kd,u32 *vd,u32 *ch){
u32 k=*ks,v=*vs,dk=*kd,dv=*vd;u32 k0=(k>>17u)|(k<<15u),v0=(v>>17u)|(v<<15u),k1=(k>>19u)|(k<<13u),v1=(v>>19u)|(v<<13u),k2=(k>>10u)|0xffc00000u,v2=(v>>10u);
if(((v0^v1^v2^dv)&(k0&k1&k2&dk))!=0u)return 0u;
u32 dd=k0&k1&k2&(~dk);if(dd){*kd|=dd;*vd|=((v0^v1^v2)&dd);*ch=1u;}
u32 d0=k1&k2&dk&(~k0);if(d0){u32 tv=(v1^v2^dv)&d0;if(!p0_sw_m(ks,vs,(d0<<17u)|(d0>>15u),(tv<<17u)|(tv>>15u),ch))return 0u;}
u32 d1=k0&k2&dk&(~k1);if(d1){u32 tv=(v0^v2^dv)&d1;if(!p0_sw_m(ks,vs,(d1<<19u)|(d1>>13u),(tv<<19u)|(tv>>13u),ch))return 0u;}
u32 d2=k0&k1&dk&(~k2);if(d2){u32 tv=(v0^v1^dv)&d2;if(!p0_sw_m(ks,vs,d2<<10u,tv<<10u,ch))return 0u;}
return 1u;
}
ALWAYS_INLINE u32 p0_ac_m(u32 *kx,u32 *vx,u32 *ky,u32 *vy,u32 *kdx,u32 *vdx,u32 *kc,u32 *vc,u32 d,u32 *ch){
if(!p0_x3_m(kx,vx,ky,vy,kdx,vdx,ch))return 0u;
u32 kd=*kdx,vd=*vdx,k2=*kc,v2=*vc;
if(((vd^v2^d)&(kd&k2))!=0u)return 0u;
u32 dc=kd&(~k2);if(dc){*kc|=dc;*vc|=((vd^d)&dc);k2=*kc;v2=*vc;*ch=1u;}
u32 ddx=k2&(~kd);if(ddx){*kdx|=ddx;*vdx|=((v2^d)&ddx);kd=*kdx;vd=*vdx;*ch=1u;}
u32 dx0=kd&(~vd)&0x7fffffffu,dx1=kd&vd&0x7fffffffu;
if(dx0&&!p0_sw_m(kc,vc,dx0<<1u,(d&dx0)<<1u,ch))return 0u;
if(dx1){
u32 kx1=(*kx)&dx1;if(kx1&&!p0_sw_m(kc,vc,kx1<<1u,((*vx)&kx1)<<1u,ch))return 0u;
u32 kcp=((*kc)>>1u)&dx1;if(kcp&&!p0_sw_m(kx,vx,kcp,((*vc)>>1u)&kcp,ch))return 0u;
}
u32 cd=((*kc)>>1u)&(((*vc)>>1u)^d)&0x7fffffffu;
if(cd){if(!p0_sw_m(kdx,vdx,cd,cd,ch))return 0u;if(!p0_sw_m(kx,vx,cd,((*vc)>>1u)&cd,ch))return 0u;}
u32 f0=(((*kc)>>1u)&(~(((*vc)>>1u)^d)))&((*kx)&((*vx)^d))&0x7fffffffu;
if(f0&&!p0_sw_m(kdx,vdx,f0,0u,ch))return 0u;
return 1u;
}
LOCAL_NOINLINE u32 p0_prop_m(p0_ms_t *s,u32 is1,u32 d,u32 c){
u32 ch=1u;
for(u32 it=0u;it<P0_PROP_MAX&&ch!=0u;it++){
ch=0u;
if(!p0_ac_m(&s->k0,&s->v0,&s->k1,&s->v1,&s->k2,&s->v2,&s->k3,&s->v3,d,&ch))return 0u;
if(!p0_ac_m(&s->k4,&s->v4,&s->k5,&s->v5,&s->k6,&s->v6,&s->k7,&s->v7,c,&ch))return 0u;
if(is1==0u){
if(!p0_lm0_m(&s->k0,&s->v0,&s->k4,&s->v4,&ch))return 0u;
if(!p0_lm0_m(&s->k1,&s->v1,&s->k5,&s->v5,&ch))return 0u;
if(!p0_lm0_m(&s->k2,&s->v2,&s->k6,&s->v6,&ch))return 0u;
}else{
if(!p0_lm1_m(&s->k0,&s->v0,&s->k4,&s->v4,&ch))return 0u;
if(!p0_lm1_m(&s->k1,&s->v1,&s->k5,&s->v5,&ch))return 0u;
if(!p0_lm1_m(&s->k2,&s->v2,&s->k6,&s->v6,&ch))return 0u;
}
}
return 1u;
}
LOCAL_NOINLINE u32 p0_gauss_pivot_step(u32 nr,u32 pr,u32 cbit){
u32 p=64u;
for(u32 r=pr;r<nr;r++){if((p0_rd(P0_OFF_A+r)&cbit)!=0u){p=r;break;}}
if(p>=64u)return 0u;
u32 tr=p0_rd(P0_OFF_A+pr);p0_wr(P0_OFF_A+pr,p0_rd(P0_OFF_A+p));p0_wr(P0_OFF_A+p,tr);u32 tb=p0_rd(P0_OFF_RHS+pr);p0_wr(P0_OFF_RHS+pr,p0_rd(P0_OFF_RHS+p));p0_wr(P0_OFF_RHS+p,tb);u32 arp=p0_rd(P0_OFF_A+pr),rhp=p0_rd(P0_OFF_RHS+pr);
for(u32 r=0u;r<nr;r++){
u32 ar=p0_rd(P0_OFF_A+r);
if(r!=pr&&(ar&cbit)!=0u){p0_wr(P0_OFF_A+r,ar^arp);p0_wr(P0_OFF_RHS+r,p0_rd(P0_OFF_RHS+r)^rhp);}
}
p0_wr(P0_OFF_PBIT+pr,cbit);return 1u;
}
LOCAL_NOINLINE u32 p0_gauss_rref(u32 nr,u32 *pr_out,u32 *is_piv_out){
u32 is_piv=0u,pr=0u,cbit=1u;
for(u32 col=0u;col<32u;col++){if(p0_gauss_pivot_step(nr,pr,cbit)){is_piv|=cbit;pr++;}cbit<<=1u;}
for(u32 r=pr;r<nr;r++){if(p0_rd(P0_OFF_RHS+r)!=0u)return 0u;}
*pr_out=pr;*is_piv_out=is_piv;return 1u;
}
LOCAL_NOINLINE u32 p0_gauss_free_vec(u32 pr,u32 cbit){
u32 v=cbit;for(u32 r=0u;r<pr;r++){if((p0_rd(P0_OFF_A+r)&cbit)!=0u)v|=p0_rd(P0_OFF_PBIT+r);}return v;
}
LOCAL_NOINLINE u32 p0_gauss_build_basis(u32 pr,u32 is_piv){
u32 nb=0u,cbit=1u;
for(u32 col=0u;col<32u;col++){if((is_piv&cbit)==0u)p0_wr(P0_OFF_BAS+(nb++),p0_gauss_free_vec(pr,cbit));cbit<<=1u;}
return nb;
}
LOCAL_NOINLINE u32 p0_lin_comb(u32 base,u32 nb,u32 mask){
u32 w=base;for(u32 i=0u;i<nb;i++){if((mask&1u)!=0u)w^=p0_rd(P0_OFF_BAS+i);mask>>=1u;}return w;
}
LOCAL_NOINLINE u32 p0_gauss_base(u32 pr){
u32 base=0u;for(u32 r=0u;r<pr;r++){if(p0_rd(P0_OFF_RHS+r)!=0u)base|=p0_rd(P0_OFF_PBIT+r);}return base;
}
typedef struct{u32 is1,d,c,max_nodes,max_out,len,tot,out_off,has_out;}p0_sctx_t;
LOCAL_NOINLINE void p0_solve_ds_leaf(p0_ms_t s,p0_sctx_t *ctx){
u32 nr=0u,bit=1u,srow_off=(ctx->is1!=0u)?P0_OFF_S1R:P0_OFF_S0R;
for(u32 b=0u;b<32u;b++){
if((s.k0&bit)!=0u){p0_wr(P0_OFF_A+nr,bit);p0_wr(P0_OFF_RHS+(nr++),((s.v0&bit)!=0u)?1u:0u);}
if((s.k4&bit)!=0u){u32 rv=p0_rd(srow_off+b);p0_wr(P0_OFF_A+nr,rv);p0_wr(P0_OFF_RHS+(nr++),((s.v4&bit)!=0u)?1u:0u);}
bit<<=1u;
}
u32 pr=0u,is_piv=0u;if(!p0_gauss_rref(nr,&pr,&is_piv))return;u32 nf=32u-pr,cnt=1u;for(u32 i=0u;i<nf&&i<26u;i++)cnt<<=1u;u32 base=p0_gauss_base(pr);ctx->tot=(ctx->tot+cnt>0x0fffffffu)?0x0fffffffu:(ctx->tot+cnt);
if(ctx->has_out!=0u&&ctx->len<ctx->max_out){
u32 nb=p0_gauss_build_basis(pr,is_piv),lim=ctx->max_out-ctx->len;if(lim>cnt)lim=cnt;
for(u32 k=0u;k<lim;k++)p0_wr(ctx->out_off+(ctx->len++),p0_lin_comb(base,nb,k));
}
}
LOCAL_NOINLINE void p0_solve_ds(p0_sctx_t *ctx){
ctx->len=0u;ctx->tot=0u;
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return;
g_p0_n_solve++;p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};u32 sp=0u,nodes=0u;p0_stk_push(sp++,s0_);
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>ctx->max_nodes)break;
if(ctx->has_out!=0u&&ctx->len>=ctx->max_out)break;
p0_ms_t s=p0_stk_pop(--sp);
if(!p0_prop_m(&s,ctx->is1,ctx->d,ctx->c))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;p0_stk_push(sp++,s1_);s.k3|=bm;p0_stk_push(sp++,s);}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;p0_stk_push(sp++,s1_);s.k7|=bm;p0_stk_push(sp++,s);}
continue;
}
p0_solve_ds_leaf(s,ctx);
}
}
LOCAL_NOINLINE u32 p0_joint_load_eqs(p0_ms_t s,u32 s1x,u32 neg){
u32 nr=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((s.k0&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,bit);p0_wr(P0_OFF_RHS+(nr++),((s.v0&bit)!=0u)?1u:0u);}
if((s.k4&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,p0_rd(P0_OFF_S0R+b));p0_wr(P0_OFF_RHS+(nr++),((s.v4&bit)!=0u)?1u:0u);}
if((s1x&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,p0_rd(P0_OFF_S1R+b));p0_wr(P0_OFF_RHS+(nr++),((neg&bit)!=0u)?1u:0u);}
bit<<=1u;
}
return nr;
}
LOCAL_NOINLINE u32 p0_enum_joint_leaf(p0_ms_t s,u32 d,u32 c0,u32 c1,u32 out_off,u32 has_out,u32 max_out,u32 hits){
u32 xsh=s.v2,s1x=s1(xsh),two_neg=s1x-c1;
if((two_neg&1u)!=0u)return hits;
u32 neg0=two_neg>>1u;
for(u32 top=0u;top<2u;top++){
u32 neg=neg0|((top!=0u)?B31_DK:0u);
if((neg&(~s1x))!=0u||(s1x-(neg<<1u))!=c1)continue;
u32 nr=p0_joint_load_eqs(s,s1x,neg),pr=0u,is_piv=0u;
if(!p0_gauss_rref(nr,&pr,&is_piv))continue;
u32 base=p0_gauss_base(pr);
if(ds0_add(base,d)!=c0||ds1_add(base,d)!=c1)continue;
u32 nf=32u-pr,cnt=1u;for(u32 i=0u;i<nf&&i<20u;i++)cnt<<=1u;
if(has_out!=0u&&hits<max_out){
u32 nb=p0_gauss_build_basis(pr,is_piv),take=(cnt>max_out-hits)?(max_out-hits):cnt;
for(u32 m=0u;m<take;m++)p0_wr(out_off+hits+m,p0_lin_comb(base,nb,m));
}
hits+=cnt;
}
return hits;
}
LOCAL_NOINLINE u32 p0_enum_joint(u32 d,u32 c0,u32 c1,u32 out_off,u32 has_out,u32 max_out){
if(g_p0_n_joint>=P0_CAP_JOINT_CALLS)return 0u;
g_p0_n_joint++;p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};u32 sp=0u,nodes=0u,hits=0u;p0_stk_push(sp++,s0_);
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>4000u)break;
p0_ms_t s=p0_stk_pop(--sp);
if(!p0_prop_m(&s,0u,d,c0))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;p0_stk_push(sp++,s1_);s.k3|=bm;p0_stk_push(sp++,s);}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;p0_stk_push(sp++,s1_);s.k7|=bm;p0_stk_push(sp++,s);}
continue;
}
hits=p0_enum_joint_leaf(s,d,c0,c1,out_off,has_out,max_out,hits);
}
return hits;
}
LOCAL_NOINLINE u32 p0_ht13_ins(u32 key,u32 val){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(p0_rd(P0_OFF_HT13_U+h)==0u){p0_wr(P0_OFF_HT13_K+h,key);p0_wr(P0_OFF_HT13_D17+h,val);p0_wr(P0_OFF_HT13_U+h,1u);return 1u;}
if(p0_rd(P0_OFF_HT13_K+h)==key)return 0u;
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_ht13_find(u32 key,u32 *d17_out){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(p0_rd(P0_OFF_HT13_U+h)==0u)return 0u;
if(p0_rd(P0_OFF_HT13_K+h)==key){*d17_out=p0_rd(P0_OFF_HT13_D17+h);return 1u;}
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_tmp_ins(u32 key){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(p0_rd(P0_OFF_TMP_U+h)==0u){p0_wr(P0_OFF_TMP_K+h,key);p0_wr(P0_OFF_TMP_U+h,1u);return 1u;}
if(p0_rd(P0_OFF_TMP_K+h)==key)return 0u;
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_collect_s1_leaf(u32 s1x,u32 offset,u32 max_hw,u32 list_off,u32 max_list,u32 nlist){
u32 hw=p0_popcnt32(s1x);if(hw>max_hw)return nlist;
u32 nq=1u;for(u32 i=0u;i<hw;i++)nq<<=1u;
for(u32 q=0u;q<nq;q++){u32 tgt=offset-p0_signed_from_mask(s1x,q);if(p0_tmp_ins(tgt)&&nlist<max_list)p0_wr(list_off+(nlist++),tgt);}
return nlist;
}
LOCAL_NOINLINE u32 p0_collect_s1(u32 d,u32 c0,u32 offset,u32 max_hw,u32 list_off,u32 max_list){
if(g_p0_n_col>=P0_CAP_COLLECT_CALLS)return 0u;
g_p0_n_col++;
for(u32 i=0u;i<P0_HT_N;i++){p0_wr(P0_OFF_TMP_U+i,0u);}
p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};u32 sp=0u,nodes=0u,nlist=0u;p0_stk_push(sp++,s0_);
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>4000u)break;
p0_ms_t s=p0_stk_pop(--sp);
if(!p0_prop_m(&s,0u,d,c0))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;p0_stk_push(sp++,s1_);s.k3|=bm;p0_stk_push(sp++,s);}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;p0_stk_push(sp++,s1_);s.k7|=bm;p0_stk_push(sp++,s);}
continue;
}
nlist=p0_collect_s1_leaf(s1(s.v2),offset,max_hw,list_off,max_list,nlist);
}
return nlist;
}
LOCAL_NOINLINE u32 p0_derive_core_and_k6(void){
u32 s0_dk=S0(B31_DK),s1_dk=S1(B31_DK),ms0_dk=s0(B31_DK),ms1_dk=s1(B31_DK);u32 m_e22=s0_dk,m_e23=S1(s1_dk),e1_23=m_e22&m_e23,e2_23=m_e23^e1_23,b20=s1_dk&(m_e23<<1u);g_p0_core_xa=B31_DK|s0_dk|s1_dk;g_p0_core_m_a22=s0_dk|s1_dk;g_p0_core_a1_22=s1_dk^b20;g_p0_core_a2_22=s0_dk|b20;g_p0_core_m_e23=m_e23;g_p0_core_e1_23=e1_23;g_p0_core_e2_23=e2_23;g_p0_core_m_e22=m_e22;g_p0_core_me4_2q=(m_e22|m_e23)^e1_23;g_p0_core_ve4_2q=m_e22^e1_23;g_p0_core_de21=B31_DK-e1_23;g_p0_dw22=0u-ms0_dk;g_p0_img32=ms1_dk;u32 forbid=ms0_dk|g_p0_core_xa|m_e23,m_s0=s0(ms0_dk),m_s1=s1(ms0_dk),m_S1=S1(m_e23),nr=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((forbid&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,bit);p0_wr(P0_OFF_RHS+(nr++),0u);}
if((m_s0&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,p0_rd(P0_OFF_S0R+b));p0_wr(P0_OFF_RHS+(nr++),0u);}
if((m_s1&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,p0_rd(P0_OFF_S1R+b));p0_wr(P0_OFF_RHS+(nr++),0u);}
if((m_S1&bit)!=0u&&nr<64u){p0_wr(P0_OFF_A+nr,p0_rd(P0_OFF_BS1R+b));p0_wr(P0_OFF_RHS+(nr++),0u);}
bit<<=1u;
}
u32 pr=0u,is_piv=0u;
if(!p0_gauss_rref(nr,&pr,&is_piv)||p0_gauss_build_basis(pr,is_piv)!=6u)return 0u;
u32 sup=0u;
for(u32 i=0u;i<6u;i++){sup|=p0_rd(P0_OFF_BAS+i);}
g_p0_k6_sup=sup;g_p0_k6_b0=p0_rd(P0_OFF_BAS+0u);g_p0_k6_b1=p0_rd(P0_OFF_BAS+1u);g_p0_k6_b2=p0_rd(P0_OFF_BAS+2u);g_p0_k6_b3=p0_rd(P0_OFF_BAS+3u);g_p0_k6_b4=p0_rd(P0_OFF_BAS+4u);g_p0_k6_b5=p0_rd(P0_OFF_BAS+5u);g_p0_k6_l0=p0_lsb_mask(g_p0_k6_b0);g_p0_k6_l1=p0_lsb_mask(g_p0_k6_b1);g_p0_k6_l2=p0_lsb_mask(g_p0_k6_b2);g_p0_k6_l3=p0_lsb_mask(g_p0_k6_b3);g_p0_k6_l4=p0_lsb_mask(g_p0_k6_b4);g_p0_k6_l5=p0_lsb_mask(g_p0_k6_b5);
return 1u;
}
LOCAL_NOINLINE u32 p0_try_ok12(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D11,u32 D10,u32 img23,u32 n_ok12){
for(u32 j12=0u;j12<n_ok12&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;j12++){
u32 D12=p0_rd(P0_OFF_OK12+j12);p0_sctx_t c12={0u,D12,0u-D20-D11,2000u,0u,0u,0u,0u,0u};p0_solve_ds(&c12);
if(c12.tot==0u)continue;
g_p0_dw20=D20;g_p0_dw18=D18;g_p0_dw17=D17;g_p0_dw16=D16;g_p0_dw15=D15;g_p0_dw14=D14;g_p0_dw13=d13;g_p0_dw12=D12;g_p0_dw11=D11;g_p0_dw10=D10;g_p0_img23=img23;return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_try_k16(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D10,u32 img23,u32 n_ok12,u32 len16){
for(u32 k16=0u;k16<len16&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k16++){
u32 D11=D18-ds1_add(p0_rd(P0_OFF_E16+k16),D16);p0_sctx_t c11={0u,D11,0u-g_p0_dw19-D10,2000u,0u,0u,0u,0u,0u};p0_solve_ds(&c11);
if(c11.tot!=0u&&p0_try_ok12(D20,D18,D17,D16,D15,D14,d13,D11,D10,img23,n_ok12))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_try_img23(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D10,u32 n_ok12,u32 len16){
for(u32 q23=0u;q23<8u&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;q23++){
u32 img23=p0_rd(P0_OFF_IMG+q23);p0_sctx_t c10={0u,D10,0u-D18-img23,2000u,0u,0u,0u,0u,0u};p0_solve_ds(&c10);
if(c10.tot!=0u&&p0_try_k16(D20,D18,D17,D16,D15,D14,d13,D10,img23,n_ok12,len16))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_check_d10_d11_d12(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 n_ok12,u32 len15,u32 len16){
for(u32 k15=0u;k15<len15&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k15++){
u32 D10=D17-ds1_add(p0_rd(P0_OFF_E15+k15),D15);
if(D10!=0u&&p0_try_img23(D20,D18,D17,D16,D15,D14,d13,D10,n_ok12,len16))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_scan_d15_for_hit(u32 D20,u32 D18,u32 D17,u32 D16,u32 D14,u32 d13,u32 n_ok12){
for(u32 j15=0u;j15<g_p0_n15_cur&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;j15++){
u32 D15=p0_rd(P0_OFF_D15+j15);p0_sctx_t c15={0u,D15,B31_DK-D14,2000u,P0_E15_MAX,0u,0u,P0_OFF_E15,1u};p0_solve_ds(&c15);
if(c15.len==0u)continue;
p0_sctx_t c16={0u,D16,0u-D15,2000u,P0_E16_MAX,0u,0u,P0_OFF_E16,1u};p0_solve_ds(&c16);
if(c16.len!=0u&&p0_check_d10_d11_d12(D20,D18,D17,D16,D15,D14,d13,n_ok12,c15.len,c16.len))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_ok12_has(u32 n_ok12,u32 d12){for(u32 z=0u;z<n_ok12;z++)if(p0_rd(P0_OFF_OK12+z)==d12)return 1u;return 0u;}
LOCAL_NOINLINE u32 p0_collect_ok12(u32 D17,u32 D16,u32 d13){
p0_sctx_t c17={0u,D17,B31_DK-D16,2000u,P0_E17_MAX,0u,0u,P0_OFF_E17,1u};p0_solve_ds(&c17);u32 n_ok12=0u;
for(u32 k=0u;k<c17.len&&n_ok12<P0_OK12_MAX&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k++){
u32 d12=g_p0_dw19-ds1_add(p0_rd(P0_OFF_E17+k),D17);
if(p0_ok12_has(n_ok12,d12))continue;
p0_sctx_t c13={0u,d13,0u-g_p0_dw21-d12,2000u,0u,0u,0u,0u,0u};p0_solve_ds(&c13);
if(c13.tot>0u)p0_wr(P0_OFF_OK12+(n_ok12++),d12);
}
return n_ok12;
}
LOCAL_NOINLINE u32 p0_test_d16_d14(u32 D20,u32 D18,u32 D16,u32 D14){
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return 0u;
p0_sctx_t c14={1u,D14,D16,P0_BT_C14_MAX,P0_E14_MAX,0u,0u,P0_OFF_E14,1u};p0_solve_ds(&c14);
if(c14.len==0u)return 0u;
for(u32 m=0u;m<c14.len&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;m++){
u32 d13=0u-g_p0_dw22-ds0_add(p0_rd(P0_OFF_E14+m),D14),D17=0u;
if(!p0_ht13_find(d13,&D17))continue;
if(g_p0_n_d13>=P0_CAP_D13_HITS)return 0u;
g_p0_n_d13++;u32 n_ok12=p0_collect_ok12(D17,D16,d13);
if(n_ok12!=0u&&p0_scan_d15_for_hit(D20,D18,D17,D16,D14,d13,n_ok12))return 1u;
}
return 0u;
}
LOCAL_NOINLINE void p0_fill_ht13_for_q17(u32 D20,u32 D18,u32 D17){
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return;
p0_sctx_t c18={0u,D18,0u-D17,P0_BT_C18_MAX,512u,0u,0u,P0_OFF_BUF,1u};p0_solve_ds(&c18);
if(c18.tot<64u)return;
for(u32 k=0u;k<c18.len;k++){(void)p0_ht13_ins(D20-ds1_add(p0_rd(P0_OFF_BUF+k),D18),D17);}
}
LOCAL_NOINLINE u32 p0_scan_d14_for_d16(u32 D20,u32 D18,u32 D16){
for(u32 i14=0u;i14<g_p0_n14_hi&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;i14++){if(p0_test_d16_d14(D20,D18,D16,p0_rd(P0_OFF_D14+i14)))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_scan_d20_c19_pair(u32 D20,u32 C19){
u32 D18=0u-C19-g_p0_img32,n14=p0_collect_s1(g_p0_dw19,C19,g_p0_dw21,8u,P0_OFF_D14,P0_D14_MAX),n14_hi=0u;
for(u32 i=0u;i<n14;i++){u32 dv=p0_rd(P0_OFF_D14+i);if(p0_enum_joint(g_p0_dw19,C19,g_p0_dw21-dv,0u,0u,0u)>=512u)p0_wr(P0_OFF_D14+(n14_hi++),dv);}
g_p0_n14_hi=n14_hi;
for(u32 i=0u;i<P0_HT_N;i++){p0_wr(P0_OFF_HT13_U+i,0u);}
for(u32 q17=0u;q17<512u;q17++){p0_fill_ht13_for_q17(D20,D18,p0_rd(P0_OFF_D17_ALL+q17));}
for(u32 i16=0u;i16<g_p0_n16_hi;i16++){if(p0_scan_d14_for_d16(D20,D18,p0_rd(P0_OFF_D16+i16)))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_filter_d16_hi(u32 dw21,u32 D20,u32 n16){
u32 n16_hi=0u;
for(u32 i=0u;i<n16;i++){u32 dv=p0_rd(P0_OFF_D16+i);if(p0_enum_joint(dw21,0u-D20,B31_DK-dv,0u,0u,0u)>=2048u)p0_wr(P0_OFF_D16+(n16_hi++),dv);}
return n16_hi;
}
LOCAL_NOINLINE u32 p0_scan_all_c19(u32 D20){
for(u32 i19=0u;i19<4u;i19++){if(p0_scan_d20_c19_pair(D20,p0_rd(P0_OFF_C19+i19)))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_d20_has(u32 nd20,u32 d){for(u32 j=0u;j<nd20;j++){if(p0_rd(P0_OFF_D20+j)==d)return 1u;}return 0u;}
LOCAL_NOINLINE u32 p0_discover_s4_schedule(void){
u32 dw19=0u,br=1u;
for(u32 b=0u;b<28u;b++){u32 c=(br<<4u)-br,sc=s0(c);if((sc&1u)!=0u&&p0_popcnt32(sc^(sc<<1u))==4u)dw19=c;br<<=1u;}
g_p0_dw19=dw19;u32 dw21=0u,best_hw21=0u,m21=s0(s0(B31_DK));
for(u32 q=0u;q<8u;q++){
u32 d=0u-p0_signed_from_mask(m21,q);
if(d<B31_DK){u32 hw=p0_popcnt32(d);if(hw>best_hw21||(hw==best_hw21&&d>dw21)){best_hw21=hw;dw21=d;}}
}
g_p0_dw21=dw21;u32 naf19=s0(dw19)^(s0(dw19)<<1u),lp=0u,hp=0u,bit=1u,k=0u;
for(u32 i=0u;i<32u;i++){
if((naf19&bit)!=0u){if(k==0u)lp=0u-bit;else if(k==1u)lp+=bit;else if(k==2u)hp=0u-bit;else if(k==3u)hp+=bit;k++;}
bit<<=1u;
}
p0_wr(P0_OFF_C19+0u,hp-lp);p0_wr(P0_OFF_C19+1u,hp+lp);p0_wr(P0_OFF_C19+2u,(0u-hp)+lp);p0_wr(P0_OFF_C19+3u,(0u-hp)-lp);u32 nd20=0u,m20=s0(m21);
for(u32 q=0u;q<512u;q++){
u32 d=0u-p0_signed_from_mask(m20,q);
if(d<B31_DK&&p0_popcnt32(0u-d)==8u&&!p0_d20_has(nd20,d)&&nd20<64u)p0_wr(P0_OFF_D20+(nd20++),d);
}
u32 m17=s1(s0(B31_DK));
for(u32 q=0u;q<512u;q++){p0_wr(P0_OFF_D17_ALL+q,0u-p0_signed_from_mask(m17,q));}
for(u32 q=0u;q<8u;q++){p0_wr(P0_OFF_IMG+q,p0_signed_from_mask(g_p0_img32,q));}
u32 n_hi_tested=0u;
for(u32 i20=0u;i20<nd20&&n_hi_tested<P0_D20_HI_MAX;i20++){
u32 D20=p0_rd(P0_OFF_D20+i20),n16=p0_collect_s1(dw21,0u-D20,B31_DK,8u,P0_OFF_D16,P0_D16_MAX);u32 n16_hi=p0_filter_d16_hi(dw21,D20,n16);
if(n16_hi<384u)continue;
n_hi_tested++;g_p0_n16_hi=n16_hi;g_p0_n15_cur=p0_collect_s1(D20,0u-dw19,g_p0_dw22,12u,P0_OFF_D15,P0_D15_MAX);
if(p0_scan_all_c19(D20))return 1u;
}
return 0u;
}
LOCAL_NOINLINE void p0_echelon_insert(u32 x){
u32 bit=1u;
for(u32 b=0u;b<32u&&x!=0u;b++){
if((x&bit)!=0u){u32 pv=p0_rd(P0_OFF_PIV+b);if(pv!=0u)x^=pv;else{p0_wr(P0_OFF_PIV+b,x);break;}}
bit<<=1u;
}
}
LOCAL_NOINLINE void p0_echelon_clear_col(u32 b,u32 bit,u32 pb){
for(u32 b2=0u;b2<b;b2++){u32 p2=p0_rd(P0_OFF_PIV+b2);if(p2!=0u&&(p2&bit)!=0u)p0_wr(P0_OFF_PIV+b2,p2^pb);}
}
LOCAL_NOINLINE u32 p0_extract_lsb_affine(u32 n,u32 *base_out){
u32 base=p0_rd(P0_OFF_BUF+0u);
for(u32 b=0u;b<32u;b++){p0_wr(P0_OFF_PIV+b,0u);}
for(u32 i=1u;i<n;i++){p0_echelon_insert(p0_rd(P0_OFF_BUF+i)^base);}
u32 hbit=B31_DK;
for(u32 bi=0u;bi<32u;bi++){u32 b=31u-bi,pb=p0_rd(P0_OFF_PIV+b);if(pb!=0u)p0_echelon_clear_col(b,hbit,pb);hbit>>=1u;}
u32 k=0u,bit=1u;
for(u32 b=0u;b<32u;b++){u32 pb=p0_rd(P0_OFF_PIV+b);if(pb!=0u){if((base&bit)!=0u)base^=pb;p0_wr(P0_OFF_BAS+(k++),pb);}bit<<=1u;}
*base_out=base;return k;
}
LOCAL_NOINLINE void p0_sort_u32(u32 base_off,u32 n){
for(u32 i=1u;i<n;i++){
u32 v=p0_rd(base_off+i),j=i;
for(u32 st=0u;st<i&&j>0u;st++){
u32 prev=p0_rd(base_off+j-1u);
if(prev<=v)break;
p0_wr(base_off+j,prev);j--;
}
p0_wr(base_off+j,v);
}
}
LOCAL_NOINLINE void p0_sg_dp_step(u32 ca_b,u32 ce_b,u32 xa_b,u32 mb_b,u32 vb_b,u32 pc){
for(u32 s=0u;s<256u;s++){
u32 cA=(s>>7u)&1u,cE=(s>>6u)&1u,par=s&63u,sA0=ca_b+cA,sE0=ce_b+cE,acc=0u;
if((xa_b==0u||(sA0&1u)==1u)&&(mb_b==0u||(sE0&1u)==vb_b))acc+=p0_rd(P0_OFF_DP0+(((sA0>>1u)<<7u)|((sE0>>1u)<<6u)|par));
u32 sA1=sA0+1u,sE1=sE0+1u;
if((xa_b==0u||(sA1&1u)==1u)&&(mb_b==0u||(sE1&1u)==vb_b))acc+=p0_rd(P0_OFF_DP0+(((sA1>>1u)<<7u)|((sE1>>1u)<<6u)|(par^pc)));
p0_wr(P0_OFF_DP1+s,acc);
}
for(u32 s=0u;s<256u;s++){p0_wr(P0_OFF_DP0+s,p0_rd(P0_OFF_DP1+s));}
}
LOCAL_NOINLINE u32 p0_sg_count_2q(u32 ca,u32 ce,u32 par_tgt){
if(g_p0_n_sg>=P0_CAP_SG_CALLS)return 0u;
g_p0_n_sg++;
for(u32 s=0u;s<256u;s++){p0_wr(P0_OFF_DP0+s,0u);}
p0_wr(P0_OFF_DP0+par_tgt,1u);p0_wr(P0_OFF_DP0+(64u|par_tgt),1u);p0_wr(P0_OFF_DP0+(128u|par_tgt),1u);p0_wr(P0_OFF_DP0+(192u|par_tgt),1u);u32 bit=B31_DK;
for(u32 bi=0u;bi<32u;bi++){
u32 b=31u-bi;p0_sg_dp_step((ca&bit)!=0u?1u:0u,(ce&bit)!=0u?1u:0u,(g_p0_core_xa&bit)!=0u?1u:0u,
(g_p0_core_me4_2q&bit)!=0u?1u:0u,(g_p0_core_ve4_2q&bit)!=0u?1u:0u,p0_rd(P0_OFF_PAR+b));bit>>=1u;
}
return p0_rd(P0_OFF_DP0+0u);
}
LOCAL_NOINLINE u32 p0_sg_climb_pass(u32 *ca_p,u32 *ce_p,u32 par_tgt,u32 best){
u32 ca=*ca_p,ce=*ce_p,bit=1u<<16u;
for(u32 b=16u;b<32u;b++){
u32 v1=p0_sg_count_2q(ca^bit,ce,par_tgt);if(v1>best){best=v1;ca^=bit;}
u32 v2=p0_sg_count_2q(ca,ce^bit,par_tgt);if(v2>best){best=v2;ce^=bit;}
u32 v3=p0_sg_count_2q(ca^bit,ce^bit,par_tgt);if(v3>best){best=v3;ca^=bit;ce^=bit;}
bit<<=1u;
}
*ca_p=ca;*ce_p=ce;return best;
}
LOCAL_NOINLINE void p0_sg_dp_tail(u32 ca,u32 ce,u32 par_tgt,u32 b){
for(u32 s=0u;s<256u;s++){p0_wr(P0_OFF_DP0+s,0u);}
p0_wr(P0_OFF_DP0+par_tgt,1u);p0_wr(P0_OFF_DP0+(64u|par_tgt),1u);p0_wr(P0_OFF_DP0+(128u|par_tgt),1u);p0_wr(P0_OFF_DP0+(192u|par_tgt),1u);u32 hbit=B31_DK;
for(u32 k=31u;k>b;k--){
p0_sg_dp_step((ca&hbit)!=0u?1u:0u,(ce&hbit)!=0u?1u:0u,(g_p0_core_xa&hbit)!=0u?1u:0u,
(g_p0_core_me4_2q&hbit)!=0u?1u:0u,(g_p0_core_ve4_2q&hbit)!=0u?1u:0u,p0_rd(P0_OFF_PAR+k));hbit>>=1u;
}
}
LOCAL_NOINLINE u32 p0_find_min_w23(u32 ca,u32 ce,u32 par_tgt){
u32 w=0u,cA=0u,cE=0u,par=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
p0_sg_dp_tail(ca,ce,par_tgt,b);u32 ca_b=(ca&bit)!=0u?1u:0u,ce_b=(ce&bit)!=0u?1u:0u,xa_b=(g_p0_core_xa&bit)!=0u?1u:0u;u32 mb_b=(g_p0_core_me4_2q&bit)!=0u?1u:0u,vb_b=(g_p0_core_ve4_2q&bit)!=0u?1u:0u;u32 sA0=ca_b+cA,sE0=ce_b+cE;u32 ok0=((xa_b==0u||(sA0&1u)==1u)&&(mb_b==0u||(sE0&1u)==vb_b)&&p0_rd(P0_OFF_DP0+(((sA0>>1u)<<7u)|((sE0>>1u)<<6u)|par))>0u)?1u:0u;
if(ok0!=0u){cA=sA0>>1u;cE=sE0>>1u;}else{w|=bit;cA=(sA0+1u)>>1u;cE=(sE0+1u)>>1u;par^=p0_rd(P0_OFF_PAR+b);}
bit<<=1u;
}
if(ds0_add(w,B31_DK)!=(0u-g_p0_dw22)||ds1_add(w,B31_DK)!=g_p0_img23)return 0u;
if(((ca+w)&g_p0_core_xa)!=g_p0_core_xa||((ce+w)&g_p0_core_me4_2q)!=g_p0_core_ve4_2q)return 0u;
return w;
}
LOCAL_NOINLINE u32 p0_k6_word(u32 wbase,u32 m){
u32 w=wbase;
if((m&1u)!=0u)w^=g_p0_k6_b0;
if((m&2u)!=0u)w^=g_p0_k6_b1;
if((m&4u)!=0u)w^=g_p0_k6_b2;
if((m&8u)!=0u)w^=g_p0_k6_b3;
if((m&16u)!=0u)w^=g_p0_k6_b4;
if((m&32u)!=0u)w^=g_p0_k6_b5;
return w;
}
LOCAL_NOINLINE u32 p0_eval_w22_core(u32 w22_c,u32 par_tgt,u32 u0,u32 u1,u32 u2,u32 u3,u32 u4,u32 u5,u32 bit28,u32 bit19){
u32 cv2=w22_c&g_p0_k6_sup,cv0=cv2|bit28|bit19;u32 A22=(u0&~(g_p0_core_xa|g_p0_cg25_mask_u0))|(g_p0_core_xa|cv0);u32 db=u1&~g_p0_core_m_a22,AL21=db|g_p0_core_a1_22;u32 gb=u2&~(g_p0_core_m_e23|g_p0_cg25_mask_u2),EL22=gb|g_p0_core_e1_23|cv2;u32 hb=u3&~g_p0_core_m_e22,EL21=hb|g_p0_core_m_e22;u32 ER20=u4|g_p0_cg25_mask_u4,EL20=ER20+g_p0_core_de21,AL20=u5;u32 T1_23=g_p0_ring_ca-S0(A22)-MAJ(A22,AL21,AL20),AL19=g_p0_ring_ce-T1_23;u32 EL19=T1_23-S1(EL22)-CH(EL22,EL21,EL20)-SHA256_K_23;u32 T1_22=A22-S0(AL21)-MAJ(AL21,AL20,AL19),AL18=EL22-T1_22;u32 EL18=T1_22-S1(EL21)-CH(EL21,EL20,EL19)-SHA256_K_22-w22_c;u32 sum=0u;
for(u32 j=0u;j<64u;j++){
u32 a=AL21,b=AL20,c=AL19,d=AL18,e=EL21,f=EL20,g=EL19,h=EL18;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,p0_k6_word(w22_c,j),SHA256_K_22);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,0u,SHA256_K_23);sum+=p0_sg_count_2q(a,e,par_tgt);
}
return sum;
}
LOCAL_NOINLINE u32 p0_select_w22_ref(u32 w22_base,u32 par_tgt,u32 bit28,u32 bit19){
u32 best_w=w22_base,best_s=0u;
for(u32 m=0u;m<64u;m++){
u32 wc=p0_k6_word(w22_base,m);u32 sc=p0_eval_w22_core(wc,par_tgt,SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,bit28,bit19);sc+=p0_eval_w22_core(wc,par_tgt,SHA256_K_0,SHA256_K_1,SHA256_K_2,SHA256_K_3,SHA256_K_4,SHA256_K_5,bit28,bit19);
if(sc>best_s){best_s=sc;best_w=wc;}
}
return best_w;
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
g_p0_n_solve=0u;g_p0_n_joint=0u;g_p0_n_col=0u;g_p0_n_d13=0u;g_p0_n_sg=0u;p0_init_lin();
if(!p0_derive_core_and_k6())return 0u;
if(!p0_discover_s4_schedule())return 0u;
u32 n21=p0_enum_joint(g_p0_dw21,0u-g_p0_dw20,B31_DK-g_p0_dw16,P0_OFF_BUF,1u,P0_BUF_MAX);
if(p0_extract_lsb_affine(n21,&g_p0_f21_base)!=11u)return 0u;
g_p0_f21_b0=p0_rd(P0_OFF_BAS+0u);g_p0_f21_b1=p0_rd(P0_OFF_BAS+1u);g_p0_f21_b2=p0_rd(P0_OFF_BAS+2u);g_p0_f21_b3=p0_rd(P0_OFF_BAS+3u);g_p0_f21_b4=p0_rd(P0_OFF_BAS+4u);g_p0_f21_b5=p0_rd(P0_OFF_BAS+5u);g_p0_f21_b6=p0_rd(P0_OFF_BAS+6u);g_p0_f21_b7=p0_rd(P0_OFF_BAS+7u);g_p0_f21_b8=p0_rd(P0_OFF_BAS+8u);g_p0_f21_b9=p0_rd(P0_OFF_BAS+9u);g_p0_f21_b10=p0_rd(P0_OFF_BAS+10u);u32 n20=p0_enum_joint(g_p0_dw20,0u-g_p0_dw19,g_p0_dw22-g_p0_dw15,P0_OFF_BUF,1u,P0_BUF_MAX);
if(p0_extract_lsb_affine(n20,&g_p0_f20_base)!=10u)return 0u;
g_p0_f20_v0=p0_rd(P0_OFF_PIV+0u);g_p0_f20_v1=p0_rd(P0_OFF_PIV+1u);g_p0_f20_v2=p0_rd(P0_OFF_PIV+3u);g_p0_f20_v3=p0_rd(P0_OFF_PIV+5u);g_p0_f20_v4=p0_rd(P0_OFF_PIV+6u);g_p0_f20_v5=p0_rd(P0_OFF_PIV+8u);g_p0_f20_v6=p0_rd(P0_OFF_PIV+13u);g_p0_f20_v7=p0_rd(P0_OFF_PIV+15u);g_p0_f20_v8=p0_rd(P0_OFF_PIV+19u);g_p0_f20_v9=p0_rd(P0_OFF_PIV+28u);
if((g_p0_f20_v0==0u)||(g_p0_f20_v1==0u)||(g_p0_f20_v2==0u)||(g_p0_f20_v3==0u)||(g_p0_f20_v4==0u)||
(g_p0_f20_v5==0u)||(g_p0_f20_v6==0u)||(g_p0_f20_v7==0u)||(g_p0_f20_v8==0u)||(g_p0_f20_v9==0u))return 0u;
u32 n19=p0_enum_joint(g_p0_dw19,0u-g_p0_dw18-g_p0_img32,g_p0_dw21-g_p0_dw14,P0_OFF_BUF,1u,P0_BUF_MAX);
if(p0_extract_lsb_affine(n19,&g_p0_f19_base)!=9u)return 0u;
g_p0_f19_v0=p0_rd(P0_OFF_PIV+0u);g_p0_f19_v1=p0_rd(P0_OFF_PIV+1u);g_p0_f19_v2=p0_rd(P0_OFF_PIV+2u);g_p0_f19_v3=p0_rd(P0_OFF_PIV+3u);g_p0_f19_v4=p0_rd(P0_OFF_PIV+5u);g_p0_f19_v5=p0_rd(P0_OFF_PIV+11u);g_p0_f19_v6=p0_rd(P0_OFF_PIV+12u);g_p0_f19_v7=p0_rd(P0_OFF_PIV+15u);g_p0_f19_v8=p0_rd(P0_OFF_PIV+16u);
if((g_p0_f19_v0==0u)||(g_p0_f19_v1==0u)||(g_p0_f19_v2==0u)||(g_p0_f19_v3==0u)||(g_p0_f19_v4==0u)||
(g_p0_f19_v5==0u)||(g_p0_f19_v6==0u)||(g_p0_f19_v7==0u)||(g_p0_f19_v8==0u))return 0u;
if(p0_enum_joint(g_p0_dw18,0u-g_p0_dw17,g_p0_dw20-g_p0_dw13,P0_OFF_BUF,1u,4u)!=1u)return 0u;
g_p0_w18=p0_rd(P0_OFF_BUF+0u);
if(p0_enum_joint(g_p0_dw17,B31_DK-g_p0_dw16,g_p0_dw19-g_p0_dw12,P0_OFF_BUF,1u,4u)!=2u)return 0u;
p0_sort_u32(P0_OFF_BUF,2u);g_p0_w17_0=p0_rd(P0_OFF_BUF+0u);g_p0_w17_1=p0_rd(P0_OFF_BUF+1u);
if(p0_enum_joint(g_p0_dw16,0u-g_p0_dw15,g_p0_dw18-g_p0_dw11,P0_OFF_BUF,1u,4u)!=1u)return 0u;
g_p0_w16=p0_rd(P0_OFF_BUF+0u);
if(p0_enum_joint(g_p0_dw15,B31_DK-g_p0_dw14,g_p0_dw17-g_p0_dw10,P0_OFF_BUF,1u,4u)!=1u)return 0u;
g_p0_w15=p0_rd(P0_OFF_BUF+0u);
if(p0_enum_joint(g_p0_dw14,0u-g_p0_dw22-g_p0_dw13,g_p0_dw16,P0_OFF_BUF,1u,4u)!=2u)return 0u;
p0_sort_u32(P0_OFF_BUF,2u);g_p0_w14_0=p0_rd(P0_OFF_BUF+0u);g_p0_w14_1=p0_rd(P0_OFF_BUF+1u);p0_sctx_t c13={0u,g_p0_dw13,0u-g_p0_dw21-g_p0_dw12,4000u,32u,0u,0u,P0_OFF_BUF,1u};p0_solve_ds(&c13);if(c13.len!=16u)return 0u;p0_sort_u32(P0_OFF_BUF,16u);
g_p0_f13_0=p0_rd(P0_OFF_BUF+0u);g_p0_f13_1=p0_rd(P0_OFF_BUF+1u);g_p0_f13_2=p0_rd(P0_OFF_BUF+2u);g_p0_f13_3=p0_rd(P0_OFF_BUF+3u);g_p0_f13_4=p0_rd(P0_OFF_BUF+4u);g_p0_f13_5=p0_rd(P0_OFF_BUF+5u);g_p0_f13_6=p0_rd(P0_OFF_BUF+6u);g_p0_f13_7=p0_rd(P0_OFF_BUF+7u);g_p0_f13_8=p0_rd(P0_OFF_BUF+8u);g_p0_f13_9=p0_rd(P0_OFF_BUF+9u);g_p0_f13_10=p0_rd(P0_OFF_BUF+10u);g_p0_f13_11=p0_rd(P0_OFF_BUF+11u);g_p0_f13_12=p0_rd(P0_OFF_BUF+12u);g_p0_f13_13=p0_rd(P0_OFF_BUF+13u);g_p0_f13_14=p0_rd(P0_OFF_BUF+14u);g_p0_f13_15=p0_rd(P0_OFF_BUF+15u);p0_sctx_t c12={0u,g_p0_dw12,0u-g_p0_dw20-g_p0_dw11,4000u,32u,0u,0u,P0_OFF_BUF,1u};p0_solve_ds(&c12);if(c12.len!=20u)return 0u;p0_sort_u32(P0_OFF_BUF,20u);
g_p0_f12_0=p0_rd(P0_OFF_BUF+0u);g_p0_f12_1=p0_rd(P0_OFF_BUF+1u);g_p0_f12_2=p0_rd(P0_OFF_BUF+2u);g_p0_f12_3=p0_rd(P0_OFF_BUF+3u);g_p0_f12_4=p0_rd(P0_OFF_BUF+4u);g_p0_f12_5=p0_rd(P0_OFF_BUF+5u);g_p0_f12_6=p0_rd(P0_OFF_BUF+6u);g_p0_f12_7=p0_rd(P0_OFF_BUF+7u);g_p0_f12_8=p0_rd(P0_OFF_BUF+8u);g_p0_f12_9=p0_rd(P0_OFF_BUF+9u);g_p0_f12_10=p0_rd(P0_OFF_BUF+10u);g_p0_f12_11=p0_rd(P0_OFF_BUF+11u);g_p0_f12_12=p0_rd(P0_OFF_BUF+12u);g_p0_f12_13=p0_rd(P0_OFF_BUF+13u);g_p0_f12_14=p0_rd(P0_OFF_BUF+14u);g_p0_f12_15=p0_rd(P0_OFF_BUF+15u);g_p0_f12_16=p0_rd(P0_OFF_BUF+16u);g_p0_f12_17=p0_rd(P0_OFF_BUF+17u);g_p0_f12_18=p0_rd(P0_OFF_BUF+18u);g_p0_f12_19=p0_rd(P0_OFF_BUF+19u);p0_sctx_t c11={0u,g_p0_dw11,0u-g_p0_dw19-g_p0_dw10,4000u,16u,0u,0u,P0_OFF_BUF,1u};p0_solve_ds(&c11);if(c11.len==0u)return 0u;p0_sort_u32(P0_OFF_BUF,c11.len);g_p0_w11=p0_rd(P0_OFF_BUF+0u);
p0_sctx_t c10={0u,g_p0_dw10,0u-g_p0_dw18-g_p0_img23,4000u,16u,0u,0u,P0_OFF_BUF,1u};p0_solve_ds(&c10);if(c10.len==0u)return 0u;p0_sort_u32(P0_OFF_BUF,c10.len);g_p0_w10=p0_rd(P0_OFF_BUF+0u);
if(p0_enum_joint(g_p0_dw22,0u-g_p0_dw21,0u-g_p0_dw17,P0_OFF_BUF,1u,1u)==0u)return 0u;
u32 w22_base=p0_rd(P0_OFF_BUF+0u);u32 bit28=(S0(B31_DK)&(s0(B31_DK)<<1u))>>1u,bit19=g_p0_core_e2_23&(S1(B31_DK)>>1u),bit27=bit28>>1u;g_p0_cg25_mask_u2=g_p0_k6_sup|bit28;g_p0_cg25_mask_u0=g_p0_cg25_mask_u2|bit27|bit19|1u;g_p0_cg25_mask_u4=g_p0_core_e1_23|(B31_DK>>1u);u32 ms0_dk=s0(B31_DK),ms1_dk=s1(B31_DK),neg_s0=(ms0_dk-(0u-g_p0_dw22))>>1u,neg_s1=(ms1_dk-g_p0_img23)>>1u;u32 s0_b0=p0_lsb_mask(ms0_dk),r0=ms0_dk^s0_b0,s0_b1=p0_lsb_mask(r0),s0_b2=r0^s0_b1;u32 s1_b0=p0_lsb_mask(ms1_dk),r1=ms1_dk^s1_b0,s1_b1=p0_lsb_mask(r1),s1_b2=r1^s1_b1;u32 par_tgt=((neg_s0&s0_b0)!=0u?1u:0u)|((neg_s0&s0_b1)!=0u?2u:0u)|((neg_s0&s0_b2)!=0u?4u:0u)|
((neg_s1&s1_b0)!=0u?8u:0u)|((neg_s1&s1_b1)!=0u?16u:0u)|((neg_s1&s1_b2)!=0u?32u:0u);u32 bbit=1u;
for(u32 b=0u;b<32u;b++){
u32 v0=s0(bbit),v1=s1(bbit);p0_wr(P0_OFF_PAR+b,((v0&s0_b0)!=0u?1u:0u)|((v0&s0_b1)!=0u?2u:0u)|((v0&s0_b2)!=0u?4u:0u)|
((v1&s1_b0)!=0u?8u:0u)|((v1&s1_b1)!=0u?16u:0u)|((v1&s1_b2)!=0u?32u:0u));bbit<<=1u;
}
u32 bit18=g_p0_core_ve4_2q&(bit19>>1u),ca=bit18|bit19,ce=bit18,best=p0_sg_count_2q(ca,ce,par_tgt);
for(u32 pass=0u;pass<P0_SG_PASSES;pass++){best=p0_sg_climb_pass(&ca,&ce,par_tgt,best);}
g_p0_ring_ca=ca;g_p0_ring_ce=ce;g_p0_sg_best=best;g_p0_w22_ref=p0_select_w22_ref(w22_base,par_tgt,bit28,bit19);g_p0_cg25_val_u2=g_p0_w22_ref&g_p0_k6_sup;g_p0_cg25_val_u0=g_p0_cg25_val_u2|bit28|bit19;g_p0_w23_ref=p0_find_min_w23(ca,ce,par_tgt);
return (g_p0_w23_ref!=0u&&best>0u)?1u:0u;
}
LOCAL_NOINLINE u256_t sha256_ctr_rng_256(void){
g_rng_ctr_0=g_rng_ctr_0+1ULL;if(g_rng_ctr_0==0ULL){g_rng_ctr_1=g_rng_ctr_1+1ULL;if(g_rng_ctr_1==0ULL){g_rng_ctr_2=g_rng_ctr_2+1ULL;if(g_rng_ctr_2==0ULL)g_rng_ctr_3=g_rng_ctr_3+1ULL;}}
u32 w0=g_coin0,w1=g_coin1,w2=g_coin2,w3=g_coin3,w4=g_coin4,w5=g_coin5,w6=g_coin6,w7=g_coin7,w8=(u32)g_rng_ctr_0,w9=(u32)(g_rng_ctr_0>>32u),w10=(u32)g_rng_ctr_1,w11=(u32)(g_rng_ctr_1>>32u),w12=(u32)g_rng_ctr_2,w13=(u32)(g_rng_ctr_2>>32u),w14=(u32)g_rng_ctr_3,w15=(u32)(g_rng_ctr_3>>32u);
u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R64_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
R64_STEP(SHA256_K_16,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_17,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_18,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_19,w3,w1,w12,w4,w3);R64_STEP(SHA256_K_20,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_21,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_22,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_23,w7,w5,w0,w8,w7);R64_STEP(SHA256_K_24,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_25,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_26,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_27,w11,w9,w4,w12,w11);R64_STEP(SHA256_K_28,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_29,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_30,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_31,w15,w13,w8,w0,w15);R64_STEP(SHA256_K_32,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_33,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_34,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_35,w3,w1,w12,w4,w3);
R64_STEP(SHA256_K_36,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_37,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_38,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_39,w7,w5,w0,w8,w7);R64_STEP(SHA256_K_40,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_41,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_42,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_43,w11,w9,w4,w12,w11);R64_STEP(SHA256_K_44,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_45,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_46,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_47,w15,w13,w8,w0,w15);R64_STEP(SHA256_K_48,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_49,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_50,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_51,w3,w1,w12,w4,w3);R64_STEP(SHA256_K_52,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_53,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_54,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_55,w7,w5,w0,w8,w7);
R64_STEP(SHA256_K_56,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_57,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_58,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_59,w11,w9,w4,w12,w11);R64_STEP(SHA256_K_60,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_61,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_62,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_63,w15,w13,w8,w0,w15);
#undef R64_STEP
u256_t out;out.w0=(u64)(SHA256_IV_0+a)|((u64)(SHA256_IV_1+b)<<32u);out.w1=(u64)(SHA256_IV_2+c)|((u64)(SHA256_IV_3+d)<<32u);out.w2=(u64)(SHA256_IV_4+e)|((u64)(SHA256_IV_5+f)<<32u);out.w3=(u64)(SHA256_IV_6+g)|((u64)(SHA256_IV_7+h)<<32u);return out;}
LOCAL_NOINLINE state8_t compress47_reg(state8_t iv,blk16_t m){
u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7],w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
u32 a=iv.w[0],b=iv.w[1],c=iv.w[2],d=iv.w[3],e=iv.w[4],f=iv.w[5],g=iv.w[6],h=iv.w[7];
#define SR(W,K) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(W),(K));
#define C47(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);SR(wt,kv)}while(0)
SR(w0,SHA256_K_0)SR(w1,SHA256_K_1)SR(w2,SHA256_K_2)SR(w3,SHA256_K_3)SR(w4,SHA256_K_4)SR(w5,SHA256_K_5)SR(w6,SHA256_K_6)SR(w7,SHA256_K_7)SR(w8,SHA256_K_8)SR(w9,SHA256_K_9)SR(w10,SHA256_K_10)SR(w11,SHA256_K_11)SR(w12,SHA256_K_12)SR(w13,SHA256_K_13)SR(w14,SHA256_K_14)SR(w15,SHA256_K_15)
C47(SHA256_K_16,w0,w14,w9,w1,w0);C47(SHA256_K_17,w1,w15,w10,w2,w1);C47(SHA256_K_18,w2,w0,w11,w3,w2);C47(SHA256_K_19,w3,w1,w12,w4,w3);C47(SHA256_K_20,w4,w2,w13,w5,w4);C47(SHA256_K_21,w5,w3,w14,w6,w5);C47(SHA256_K_22,w6,w4,w15,w7,w6);C47(SHA256_K_23,w7,w5,w0,w8,w7);
C47(SHA256_K_24,w8,w6,w1,w9,w8);C47(SHA256_K_25,w9,w7,w2,w10,w9);C47(SHA256_K_26,w10,w8,w3,w11,w10);C47(SHA256_K_27,w11,w9,w4,w12,w11);C47(SHA256_K_28,w12,w10,w5,w13,w12);C47(SHA256_K_29,w13,w11,w6,w14,w13);C47(SHA256_K_30,w14,w12,w7,w15,w14);C47(SHA256_K_31,w15,w13,w8,w0,w15);
C47(SHA256_K_32,w0,w14,w9,w1,w0);C47(SHA256_K_33,w1,w15,w10,w2,w1);C47(SHA256_K_34,w2,w0,w11,w3,w2);C47(SHA256_K_35,w3,w1,w12,w4,w3);C47(SHA256_K_36,w4,w2,w13,w5,w4);C47(SHA256_K_37,w5,w3,w14,w6,w5);C47(SHA256_K_38,w6,w4,w15,w7,w6);C47(SHA256_K_39,w7,w5,w0,w8,w7);
C47(SHA256_K_40,w8,w6,w1,w9,w8);C47(SHA256_K_41,w9,w7,w2,w10,w9);C47(SHA256_K_42,w10,w8,w3,w11,w10);C47(SHA256_K_43,w11,w9,w4,w12,w11);C47(SHA256_K_44,w12,w10,w5,w13,w12);C47(SHA256_K_45,w13,w11,w6,w14,w13);C47(SHA256_K_46,w14,w12,w7,w15,w14);
#undef C47
#undef SR
state8_t out;out.w[0]=iv.w[0]+a;out.w[1]=iv.w[1]+b;out.w[2]=iv.w[2]+c;out.w[3]=iv.w[3]+d;out.w[4]=iv.w[4]+e;out.w[5]=iv.w[5]+f;out.w[6]=iv.w[6]+g;out.w[7]=iv.w[7]+h;return out;}
typedef struct{u32 A9,A8,A7,A6,E9,E8,E7,E6,w21,w20,w19,w17,w14,w13,w12;}core_cand_t;
LOCAL_NOINLINE u32 verify_phase1_core_r47(core_cand_t c){
u32 la=c.A9,lb=c.A8,lc=c.A7,ld=c.A6,le=c.E9,lf=c.E8,lg=c.E7,lh=c.E6,ra=la,rb=lb,rc=lc,rd=ld,re=le,rf=lf,rg=lg,rh=lh;
#define DR(WL,WR,K) sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,(WL),(K));sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,(WR),(K));
DR(g_p0_w10,g_p0_w10+g_p0_dw10,SHA256_K_10)DR(g_p0_w11,g_p0_w11+g_p0_dw11,SHA256_K_11)DR(c.w12,c.w12+g_p0_dw12,SHA256_K_12)DR(c.w13,c.w13+g_p0_dw13,SHA256_K_13)DR(c.w14,c.w14+g_p0_dw14,SHA256_K_14)DR(g_p0_w15,g_p0_w15+g_p0_dw15,SHA256_K_15)DR(g_p0_w16,g_p0_w16+g_p0_dw16,SHA256_K_16)DR(c.w17,c.w17+g_p0_dw17,SHA256_K_17)DR(g_p0_w18,g_p0_w18+g_p0_dw18,SHA256_K_18)DR(c.w19,c.w19+g_p0_dw19,SHA256_K_19)DR(c.w20,c.w20+g_p0_dw20,SHA256_K_20)DR(c.w21,c.w21+g_p0_dw21,SHA256_K_21)
u32 l22_0=la,l22_1=lb,l22_2=lc,l22_3=ld,l22_4=le,l22_5=lf,l22_6=lg,l22_7=lh;
DR(g_p0_w22_ref,g_p0_w22_ref+g_p0_dw22,SHA256_K_22)DR(g_p0_w23_ref,g_p0_w23_ref+B31_DK,SHA256_K_23)
#undef DR
if(la!=ra||lb!=rb||le!=re)return 0u;
if((la&g_p0_core_xa)!=g_p0_core_xa||(lb&(g_p0_core_xa|g_p0_cg25_mask_u0))!=(g_p0_core_xa|g_p0_cg25_val_u0))return 0u;
if((le&g_p0_core_me4_2q)!=g_p0_core_ve4_2q||(lc&g_p0_core_m_a22)!=g_p0_core_a1_22||(rc&g_p0_core_m_a22)!=g_p0_core_a2_22||(lc^rc)!=(g_p0_core_a1_22^g_p0_core_a2_22)||(ld^rd)!=B31_DK)return 0u;
if((lf&(g_p0_core_m_e23|g_p0_cg25_mask_u2))!=(g_p0_core_e1_23|g_p0_cg25_val_u2)||(rf&(g_p0_core_m_e23|g_p0_cg25_mask_u2))!=(g_p0_core_e2_23|g_p0_cg25_val_u2)||(lf^rf)!=(g_p0_core_e1_23^g_p0_core_e2_23))return 0u;
if((lg&g_p0_core_m_e22)!=g_p0_core_m_e22||(rg&g_p0_core_m_e22)!=0u||(lg^rg)!=g_p0_core_m_e22||(rh&g_p0_cg25_mask_u4)!=g_p0_cg25_mask_u4||(lh-rh)!=g_p0_core_de21||g_ncores>=R47_MAX_CORES)return 0u;
u32 T1_9=c.A9-S0(c.A8)-MAJ(c.A8,c.A7,c.A6),A5=c.E9-T1_9,T1_8=c.A8-S0(c.A7)-MAJ(c.A7,c.A6,A5),A4=c.E8-T1_8,T1_7=c.A7-S0(c.A6)-MAJ(c.A6,A5,A4),A3=c.E7-T1_7,T1_6=c.A6-S0(A5)-MAJ(A5,A4,A3),A2=c.E6-T1_6,T1_5=A5-S0(A4)-MAJ(A4,A3,A2),CW9=(T1_9-S1(c.E8)-CH(c.E8,c.E7,c.E6)-SHA256_K_9)-T1_5;
g_c_A2=A2;g_c_A3=A3;g_c_A4=A4;g_c_A5=A5;g_c_A6=c.A6;g_c_A7=c.A7;g_c_A8=c.A8;g_c_A9=c.A9;g_c_CR_BASE=g_p0_w16-s1(c.w14)-CW9;g_c_WL_12=c.w12;g_c_WL_13=c.w13;g_c_WL_14=c.w14;g_c_W17=c.w17;g_c_W19=c.w19;g_c_W20=c.w20;g_c_W21=c.w21;g_c_L22_0=l22_0;g_c_L22_1=l22_1;g_c_L22_2=l22_2;g_c_L22_3=l22_3;g_c_L22_4=l22_4;g_c_L22_5=l22_5;g_c_L22_6=l22_6;g_c_L22_7=l22_7;g_ncores=1u;g_p1_found_core=1u;return 1u;}
typedef struct{u32 A9,A8,A7,A6,E9,EL10,ER10,CE8L,T11L,T11R,T10L,w21,w20,w19,w17,w14,w13;}eq13_ctx_t;
LOCAL_NOINLINE u32 phase1_try_w12(eq13_ctx_t c,u32 w12){u32 E8=c.CE8L-w12,CE7L=c.T11L-S1(c.EL10)-CH(c.EL10,c.E9,E8)-SHA256_K_11,CE7R=c.T11R-S1(c.ER10)-CH(c.ER10,c.E9,E8)-SHA256_K_11;if((CE7R-CE7L)!=g_p0_dw11)return 0u;u32 E7=CE7L-g_p0_w11,E6=c.T10L-S1(c.E9)-CH(c.E9,E8,E7)-SHA256_K_10-g_p0_w10;core_cand_t cc={c.A9,c.A8,c.A7,c.A6,c.E9,E8,E7,E6,c.w21,c.w20,c.w19,c.w17,c.w14,c.w13,w12};return verify_phase1_core_r47(cc);}
typedef struct{u32 A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,T12L,T12R,T11L,T11R,T10L,w21,w20,w19,w17,w14;}eq14_ctx_t;
LOCAL_NOINLINE u32 phase1_try_w13(eq14_ctx_t c,u32 w13){u32 E9=c.CE9L-w13,CE8L=c.T12L-S1(c.EL11)-CH(c.EL11,c.EL10,E9)-SHA256_K_12,CE8R=c.T12R-S1(c.ER11)-CH(c.ER11,c.ER10,E9)-SHA256_K_12;if((CE8R-CE8L)!=g_p0_dw12)return 0u;eq13_ctx_t c13={c.A9,c.A8,c.A7,c.A6,E9,c.EL10,c.ER10,CE8L,c.T11L,c.T11R,c.T10L,c.w21,c.w20,c.w19,c.w17,c.w14,w13};if(phase1_try_w12(c13,g_p0_f12_0))return 1u;if(phase1_try_w12(c13,g_p0_f12_1))return 1u;if(phase1_try_w12(c13,g_p0_f12_2))return 1u;if(phase1_try_w12(c13,g_p0_f12_3))return 1u;if(phase1_try_w12(c13,g_p0_f12_4))return 1u;if(phase1_try_w12(c13,g_p0_f12_5))return 1u;if(phase1_try_w12(c13,g_p0_f12_6))return 1u;if(phase1_try_w12(c13,g_p0_f12_7))return 1u;if(phase1_try_w12(c13,g_p0_f12_8))return 1u;if(phase1_try_w12(c13,g_p0_f12_9))return 1u;if(phase1_try_w12(c13,g_p0_f12_10))return 1u;if(phase1_try_w12(c13,g_p0_f12_11))return 1u;if(phase1_try_w12(c13,g_p0_f12_12))return 1u;if(phase1_try_w12(c13,g_p0_f12_13))return 1u;if(phase1_try_w12(c13,g_p0_f12_14))return 1u;if(phase1_try_w12(c13,g_p0_f12_15))return 1u;if(phase1_try_w12(c13,g_p0_f12_16))return 1u;if(phase1_try_w12(c13,g_p0_f12_17))return 1u;if(phase1_try_w12(c13,g_p0_f12_18))return 1u;if(phase1_try_w12(c13,g_p0_f12_19))return 1u;return 0u;}
typedef struct{u32 AL12,AR12,AL11,AR11,AL10,AR10,A9,EL15,ER15,EL14,ER14,EL13,ER13,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,T12L,T12R,CE12L,CE12R,w21,w20,w19,w17;}eq17_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c){
u32 EL12=c.CE12L-g_p0_w16,ER12=c.CE12R-(g_p0_w16+g_p0_dw16),A8=EL12-c.T12L,T11L=c.AL11-S0(c.AL10)-MAJ(c.AL10,c.A9,A8),T11R=c.AR11-S0(c.AR10)-MAJ(c.AR10,c.A9,A8),CE11L=c.T15L-S1(c.EL14)-CH(c.EL14,c.EL13,EL12)-SHA256_K_15,CE11R=c.T15R-S1(c.ER14)-CH(c.ER14,c.ER13,ER12)-SHA256_K_15;
if((CE11R-g_p0_dw15-T11R)!=(CE11L-T11L))return 0u;
u32 EL11=CE11L-g_p0_w15,ER11=CE11R-(g_p0_w15+g_p0_dw15),A7=EL11-T11L,T10L=c.AL10-S0(c.A9)-MAJ(c.A9,A8,A7),T10R=c.AR10-S0(c.A9)-MAJ(c.A9,A8,A7),CE10L=c.T14L-S1(c.EL13)-CH(c.EL13,EL12,EL11)-SHA256_K_14,CE10R=c.T14R-S1(c.ER13)-CH(c.ER13,ER12,ER11)-SHA256_K_14;
if((CE10R-CE10L-g_p0_dw14)!=(T10R-T10L))return 0u;
for(u32 i14=0u;i14<2u;i14++){u32 w14=(i14!=0u)?g_p0_w14_1:g_p0_w14_0,EL10=CE10L-w14,ER10=CE10R-(w14+g_p0_dw14),A6=EL10-T10L,CE9L=c.T13L-S1(EL12)-CH(EL12,EL11,EL10)-SHA256_K_13,CE9R=c.T13R-S1(ER12)-CH(ER12,ER11,ER10)-SHA256_K_13;if((CE9R-CE9L)!=g_p0_dw13)continue;eq14_ctx_t c14={c.A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,c.T12L,c.T12R,T11L,T11R,T10L,c.w21,c.w20,c.w19,c.w17,w14};if(phase1_try_w13(c14,g_p0_f13_0))return 1u;if(phase1_try_w13(c14,g_p0_f13_1))return 1u;if(phase1_try_w13(c14,g_p0_f13_2))return 1u;if(phase1_try_w13(c14,g_p0_f13_3))return 1u;if(phase1_try_w13(c14,g_p0_f13_4))return 1u;if(phase1_try_w13(c14,g_p0_f13_5))return 1u;if(phase1_try_w13(c14,g_p0_f13_6))return 1u;if(phase1_try_w13(c14,g_p0_f13_7))return 1u;if(phase1_try_w13(c14,g_p0_f13_8))return 1u;if(phase1_try_w13(c14,g_p0_f13_9))return 1u;if(phase1_try_w13(c14,g_p0_f13_10))return 1u;if(phase1_try_w13(c14,g_p0_f13_11))return 1u;if(phase1_try_w13(c14,g_p0_f13_12))return 1u;if(phase1_try_w13(c14,g_p0_f13_13))return 1u;if(phase1_try_w13(c14,g_p0_f13_14))return 1u;if(phase1_try_w13(c14,g_p0_f13_15))return 1u;}return 0u;}
typedef struct{u32 AL13,AR13,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,T17L,T17R,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,w21,w20,w19;}eq18_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c){
for(u32 i17=0u;i17<2u&&g_sub_n_eq17<P1_CAP_EQ17;i17++){u32 w17=(i17!=0u)?g_p0_w17_1:g_p0_w17_0,EL13=c.CE13L-w17,ER13=c.CE13R-(w17+g_p0_dw17),A9=EL13-c.T13L,T12L=c.AL12-S0(c.AL11)-MAJ(c.AL11,c.AL10,A9),T12R=c.AR12-S0(c.AR11)-MAJ(c.AR11,c.AR10,A9),CE12L=c.T16L-S1(c.EL15)-CH(c.EL15,c.EL14,EL13)-SHA256_K_16,CE12R=c.T16R-S1(c.ER15)-CH(c.ER15,c.ER14,ER13)-SHA256_K_16;if((CE12R-g_p0_dw16-T12R)==(CE12L-T12L)&&g_sub_n_eq17<P1_CAP_EQ17){g_sub_n_eq17++;eq17_ctx_t nx={c.AL12,c.AR12,c.AL11,c.AR11,c.AL10,c.AR10,A9,c.EL15,c.ER15,c.EL14,c.ER14,EL13,ER13,c.T16L,c.T16R,c.T15L,c.T15R,c.T14L,c.T14R,c.T13L,c.T13R,T12L,T12R,CE12L,CE12R,c.w21,c.w20,c.w19,w17};if(phase1_close_eq17_hit(nx))return 1u;}}return 0u;}
LOCAL_NOINLINE void phase1_close_eq19_hit(u32 w20,u32 w19){
u32 EL16=g_o_c16L-w20,ER16=g_o_c16R-w20,AL12=g_o_c12L-w20,AR12=g_o_c12R-w20,EL15=g_o_c15L-(g_o_ne18L&EL16)-w19,ER15=g_o_c15R-(g_o_ne18R&ER16)-w19,T15L=g_p1_AL15-bool_S0_64(g_p1_AL14)-MAJ(g_p1_AL14,g_o_a13L,AL12),T15R=g_p1_AR15-bool_S0_64(g_p1_AR14)-MAJ(g_p1_AR14,g_o_a13R,AR12),AL11=EL15-T15L,AR11=ER15-T15R,T14L=g_p1_AL14-bool_S0_64(g_o_a13L)-MAJ(g_o_a13L,AL12,AL11),T14R=g_p1_AR14-bool_S0_64(g_o_a13R)-MAJ(g_o_a13R,AR12,AR11),EL14=g_p1_T18L-bool_S1_64(g_o_e17L)-CH(g_o_e17L,EL16,EL15)-SHA256_K_18-g_p0_w18,ER14=g_p1_T18R-bool_S1_64(g_o_e17R)-CH(g_o_e17R,ER16,ER15)-SHA256_K_18-(g_p0_w18+g_p0_dw18),AL10=EL14-T14L,AR10=ER14-T14R,T13L=g_o_a13L-bool_S0_64(AL12)-MAJ(AL12,AL11,AL10),T13R=g_o_a13R-bool_S0_64(AR12)-MAJ(AR12,AR11,AR10),CE13L=g_p1_T17L-bool_S1_64(EL16)-CH(EL16,EL15,EL14)-SHA256_K_17,CE13R=g_p1_T17R-bool_S1_64(ER16)-CH(ER16,ER15,ER14)-SHA256_K_17;
if((CE13R-g_p0_dw17-T13R)==(CE13L-T13L)&&g_sub_n_eq18<P1_CAP_EQ18){g_sub_n_eq18++;eq18_ctx_t nx={g_o_a13L,g_o_a13R,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,g_p1_T17L,g_p1_T17R,g_p1_T16L,g_p1_T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,g_p1_w21,w20,w19};(void)phase1_close_eq18_hit(nx);}}
typedef struct{u32 b16L,b16R,b12L,b12R,b15L0,b15L1,b15R0,b15R1,cAL0,cAL1,cAR0,cAR1,uc0,uc1,uc2;}ucs19_t;
typedef struct{u32 e16L,e16R,a12L,a12R,mL,mR,m15L,m15R,nb16L,nb16R,nb12L,nb12R;}u20_half_t;
ALWAYS_INLINE u20_half_t bool_r47_u20_step(ucs19_t st,u32 u20,u32 c16L_b,u32 c16R_b,u32 c12L_b,u32 c12R_b,u32 ne18L_b,u32 ne18R_b,u32 aaL_b,u32 axL_b,u32 aaR_b,u32 axR_b){
u20_half_t h;h.e16L=c16L_b^u20^st.b16L;h.nb16L=((~c16L_b)&(u20|st.b16L))|(u20&st.b16L);h.e16R=c16R_b^u20^st.b16R;h.nb16R=((~c16R_b)&(u20|st.b16R))|(u20&st.b16R);h.a12L=c12L_b^u20^st.b12L;h.nb12L=((~c12L_b)&(u20|st.b12L))|(u20&st.b12L);h.a12R=c12R_b^u20^st.b12R;h.nb12R=((~c12R_b)&(u20|st.b12R))|(u20&st.b12R);h.mL=ne18L_b&h.e16L;h.mR=ne18R_b&h.e16R;h.m15L=aaL_b^(axL_b&h.a12L);h.m15R=aaR_b^(axR_b&h.a12R);return h;}
ALWAYS_INLINE u32 bool_r47_u19_step(ucs19_t st,u20_half_t h,u32 u19,u32 c15L_b,u32 c15R_b,u32 ngL_b,u32 ngR_b,u32 e17L_b,u32 e17R_b,u32 a13L_b,u32 a13R_b,u32 bd_b,ucs19_t *out){
u32 ut,us0,uc0_,ubl,uc1_;ut=h.mL^u19;us0=ut^st.b15L0;uc0_=(h.mL&u19)|(ut&st.b15L0);u32 e15L=c15L_b^us0;ubl=(~c15L_b)&us0;ut=uc0_^st.b15L1;out->b15L0=ut^ubl;out->b15L1=(uc0_&st.b15L1)|(ut&ubl);ut=h.mR^u19;us0=ut^st.b15R0;uc0_=(h.mR&u19)|(ut&st.b15R0);u32 e15R=c15R_b^us0;ubl=(~c15R_b)&us0;ut=uc0_^st.b15R1;out->b15R0=ut^ubl;out->b15R1=(uc0_&st.b15R1)|(ut&ubl);ut=e15L^h.m15L;us0=ut^ngL_b;uc0_=(e15L&h.m15L)|(ut&ngL_b);u32 a11L=us0^st.cAL0;uc1_=us0&st.cAL0;ut=uc0_^uc1_;out->cAL0=ut^st.cAL1;out->cAL1=(uc0_&uc1_)|(ut&st.cAL1);ut=e15R^h.m15R;us0=ut^ngR_b;uc0_=(e15R&h.m15R)|(ut&ngR_b);u32 a11R=us0^st.cAR0;uc1_=us0&st.cAR0;ut=uc0_^uc1_;out->cAR0=ut^st.cAR1;out->cAR1=(uc0_&uc1_)|(ut&st.cAR1);u32 chL=e15L^(e17L_b&(h.e16L^e15L)),chR=e15R^(e17R_b&(h.e16R^e15R));u32 mjL=(a13L_b&h.a12L)^((a13L_b^h.a12L)&a11L),mjR=(a13R_b&h.a12R)^((a13R_b^h.a12R)&a11R);u32 t1=bd_b^chL,p0=t1^mjR,q0=(bd_b&chL)|(t1&mjR);u32 t2=chR^mjL,p1=t2^st.uc0,q1=((~(chR|mjL))&1u)|(t2&st.uc0);
if((p0^p1)&1u)return 0u;
u32 r0=p0&p1,t3=q0^q1,u0=t3^r0,v0=(q0&q1)|(t3&r0);out->uc0=u0^st.uc1;u32 v1=u0&st.uc1;u32 t4=v0^v1;out->uc1=t4^st.uc2;out->uc2=(v0&v1)|(t4&st.uc2);out->b16L=h.nb16L;out->b16R=h.nb16R;out->b12L=h.nb12L;out->b12R=h.nb12R;return 1u;}
LOCAL_NOINLINE void inc_p1_u20_hi(void){g_outer_u20_hi=bool_inc29(g_outer_u20_hi);}
LOCAL_NOINLINE void inc_p1_u19_hi(void){g_outer_u19_hi=bool_inc29(g_outer_u19_hi);}
LOCAL_NOINLINE void inc_p1_xor_hi(void){g_outer_xor_hi=bool_inc29(g_outer_xor_hi);}
#define TICK_U20() do{g_outer_u20_lo=bool_lfsr5(g_outer_u20_lo);if(bool_eq5_1(g_outer_u20_lo))inc_p1_u20_hi();}while(0)
#define TICK_U19() do{g_outer_u19_lo=bool_lfsr5(g_outer_u19_lo);if(bool_eq5_1(g_outer_u19_lo))inc_p1_u19_hi();}while(0)
#define TICK_XOR() do{g_outer_xor_lo=bool_lfsr5(g_outer_xor_lo);if(bool_eq5_1(g_outer_xor_lo))inc_p1_xor_hi();}while(0)
#define U20B(K,S,W) bool_r47_u20_step((S),bit_at((W),K),bit_at(g_o_c16L,K),bit_at(g_o_c16R,K),bit_at(g_o_c12L,K),bit_at(g_o_c12R,K),bit_at(g_o_ne18L,K),bit_at(g_o_ne18R,K),bit_at(g_o_aaL,K),bit_at(g_o_axL,K),bit_at(g_o_aaR,K),bit_at(g_o_axR,K))
#define U19BIT(K,S,H,B19,O) bool_r47_u19_step((S),(H),(B19),bit_at(g_o_c15L,K),bit_at(g_o_c15R,K),bit_at(g_o_ngL,K),bit_at(g_o_ngR,K),bit_at(g_o_e17L,K),bit_at(g_o_e17R,K),bit_at(g_o_a13L,K),bit_at(g_o_a13R,K),bit_at(g_o_bd,K),(O))
#define S19(K) if(ok){TICK_U20();TICK_U19();u20_half_t hn=U20B(K,cur,nw20);ucs19_t nx;if(U19BIT(K,cur,hn,bit_at(nw19,K),&nx))cur=nx;else ok=0u;}
#define XHI(W,V,BB,MH) (((W)^(BB))^((V)&(MH)))
LOCAL_NOINLINE void dfs19_b28(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(28u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(28u,st,h0,bit_at(w19,28u),&cur)){u32 nw19=w19;u32 ok=1u;S19(29u)S19(30u)S19(31u)if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v9,0x10000000u,0xe0000000u);TICK_U20();u20_half_t h0=U20B(28u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(28u,st,h0,bit_at(w19,28u),&cur)){u32 nw19=w19;u32 ok=1u;S19(29u)S19(30u)S19(31u)if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}}}}}
LOCAL_NOINLINE void dfs19_b19(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(19u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(19u,st,h0,bit_at(w19,19u),&cur)){u32 nw19=w19;u32 ok=1u;S19(20u)S19(21u)S19(22u)S19(23u)S19(24u)S19(25u)S19(26u)S19(27u)if(ok)dfs19_b28(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v8,0x80000u,0xfff00000u);TICK_U20();u20_half_t h0=U20B(19u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(19u,st,h0,bit_at(w19,19u),&cur)){u32 nw19=w19;u32 ok=1u;S19(20u)S19(21u)S19(22u)S19(23u)S19(24u)S19(25u)S19(26u)S19(27u)if(ok)dfs19_b28(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b16(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(16u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(16u,st,h0,bit_at(w19,16u),&cur)){u32 nw19=w19;u32 ok=1u;S19(17u)S19(18u)if(ok)dfs19_b19(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(16u,st,h0,(bit_at(w19,16u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v8,0x10000u,0xfffe0000u);u32 ok=1u;S19(17u)S19(18u)if(ok)dfs19_b19(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b15(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(15u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(15u,st,h0,bit_at(w19,15u),&cur)){u32 nw19=w19;dfs19_b16(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(15u,st,h0,(bit_at(w19,15u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v7,0x8000u,0xffff0000u);dfs19_b16(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v7,0x8000u,0xffff0000u);TICK_U20();u20_half_t h0=U20B(15u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(15u,st,h0,bit_at(w19,15u),&cur)){u32 nw19=w19;dfs19_b16(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(15u,st,h0,(bit_at(w19,15u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v7,0x8000u,0xffff0000u);dfs19_b16(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b13(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(13u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(13u,st,h0,bit_at(w19,13u),&cur)){u32 nw19=w19;u32 ok=1u;S19(14u)if(ok)dfs19_b15(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v6,0x2000u,0xffffc000u);TICK_U20();u20_half_t h0=U20B(13u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(13u,st,h0,bit_at(w19,13u),&cur)){u32 nw19=w19;u32 ok=1u;S19(14u)if(ok)dfs19_b15(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b12(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(12u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(12u,st,h0,bit_at(w19,12u),&cur)){u32 nw19=w19;dfs19_b13(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(12u,st,h0,(bit_at(w19,12u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v6,0x1000u,0xffffe000u);dfs19_b13(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b11(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(11u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(11u,st,h0,bit_at(w19,11u),&cur)){u32 nw19=w19;dfs19_b12(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(11u,st,h0,(bit_at(w19,11u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v5,0x800u,0xfffff000u);dfs19_b12(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b8(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(8u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(8u,st,h0,bit_at(w19,8u),&cur)){u32 nw19=w19;u32 ok=1u;S19(9u)S19(10u)if(ok)dfs19_b11(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v5,0x100u,0xfffffe00u);TICK_U20();u20_half_t h0=U20B(8u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(8u,st,h0,bit_at(w19,8u),&cur)){u32 nw19=w19;u32 ok=1u;S19(9u)S19(10u)if(ok)dfs19_b11(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b6(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(6u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(6u,st,h0,bit_at(w19,6u),&cur)){u32 nw19=w19;u32 ok=1u;S19(7u)if(ok)dfs19_b8(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v4,0x40u,0xffffff80u);TICK_U20();u20_half_t h0=U20B(6u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(6u,st,h0,bit_at(w19,6u),&cur)){u32 nw19=w19;u32 ok=1u;S19(7u)if(ok)dfs19_b8(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b5(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(5u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(5u,st,h0,bit_at(w19,5u),&cur)){u32 nw19=w19;dfs19_b6(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(5u,st,h0,(bit_at(w19,5u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v4,0x20u,0xffffffc0u);dfs19_b6(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v3,0x20u,0xffffffc0u);TICK_U20();u20_half_t h0=U20B(5u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(5u,st,h0,bit_at(w19,5u),&cur)){u32 nw19=w19;dfs19_b6(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(5u,st,h0,(bit_at(w19,5u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v4,0x20u,0xffffffc0u);dfs19_b6(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b3(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(3u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(3u,st,h0,bit_at(w19,3u),&cur)){u32 nw19=w19;u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(3u,st,h0,(bit_at(w19,3u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v3,0x8u,0xfffffff0u);u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v2,0x8u,0xfffffff0u);TICK_U20();u20_half_t h0=U20B(3u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(3u,st,h0,bit_at(w19,3u),&cur)){u32 nw19=w19;u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(3u,st,h0,(bit_at(w19,3u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v3,0x8u,0xfffffff0u);u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b2(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(2u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(2u,st,h0,bit_at(w19,2u),&cur)){u32 nw19=w19;dfs19_b3(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(2u,st,h0,(bit_at(w19,2u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v2,0x4u,0xfffffff8u);dfs19_b3(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b1(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(1u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(1u,st,h0,bit_at(w19,1u),&cur)){u32 nw19=w19;dfs19_b2(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(1u,st,h0,(bit_at(w19,1u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v1,0x2u,0xfffffffcu);dfs19_b2(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v1,0x2u,0xfffffffcu);TICK_U20();u20_half_t h0=U20B(1u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(1u,st,h0,bit_at(w19,1u),&cur)){u32 nw19=w19;dfs19_b2(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(1u,st,h0,(bit_at(w19,1u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v1,0x2u,0xfffffffcu);dfs19_b2(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b0(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(0u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(0u,st,h0,bit_at(w19,0u),&cur)){u32 nw19=w19;dfs19_b1(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(0u,st,h0,(bit_at(w19,0u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v0,0x1u,0xfffffffeu);dfs19_b1(nw20,nw19,cur);}}}{TICK_XOR();u32 nw20=XHI(w20,g_p0_f20_v0,0x1u,0xfffffffeu);TICK_U20();u20_half_t h0=U20B(0u,st,nw20);{TICK_U19();ucs19_t cur;if(U19BIT(0u,st,h0,bit_at(w19,0u),&cur)){u32 nw19=w19;dfs19_b1(nw20,nw19,cur);}}{TICK_U19();ucs19_t cur;if(U19BIT(0u,st,h0,(bit_at(w19,0u)^1u),&cur)){TICK_XOR();u32 nw19=XHI(w19,g_p0_f19_v0,0x1u,0xfffffffeu);dfs19_b1(nw20,nw19,cur);}}}}
#undef XHI
#undef S19
#undef U19BIT
#undef U20B
#undef TICK_XOR
#undef TICK_U19
#undef TICK_U20
LOCAL_NOINLINE u32 phase1_run_subwindow(void){
const u32 A23=g_p0_ring_ca+g_p0_w23_ref,E23=g_p0_ring_ce+g_p0_w23_ref,KW23L=SHA256_K_23+g_p0_w23_ref,KW23R=SHA256_K_23+(g_p0_w23_ref+B31_DK),KW22L=SHA256_K_22+g_p0_w22_ref,KW22R=SHA256_K_22+(g_p0_w22_ref+g_p0_dw22),K21R=SHA256_K_21+g_p0_dw21,K20R=SHA256_K_20+g_p0_dw20,K19R=SHA256_K_19+g_p0_dw19,u0_clr=~(g_p0_core_xa|g_p0_cg25_mask_u0),u0_set=g_p0_core_xa|g_p0_cg25_val_u0,u1_clr=~g_p0_core_m_a22,u2_clr=~(g_p0_core_m_e23|g_p0_cg25_mask_u2),u3_clr=~g_p0_core_m_e22;
g_sub_u20_hi=0ULL;g_sub_u19_hi=0ULL;g_sub_xor_hi=0ULL;g_sub_n_eq19=0ULL;g_sub_n_eq18=0u;g_sub_n_eq17=0u;
for(u32 sup=0u;sup<P1_WIN_SUPER&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI&&g_sub_xor_hi<P1_SUB_XOR_CAP_HI;sup++){
for(u32 blk=0u;blk<P1_WIN_BLOCKS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI&&g_sub_xor_hi<P1_SUB_XOR_CAP_HI;blk++){
for(u32 tr=0u;tr<P1_WIN_TRIALS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI&&g_sub_xor_hi<P1_SUB_XOR_CAP_HI;tr++){
u256_t rv=sha256_ctr_rng_256();u32 u0=(u32)rv.w0,u1=(u32)(rv.w0>>32u),u2=(u32)rv.w1,u3=(u32)(rv.w1>>32u),u4=(u32)rv.w2,u5=(u32)(rv.w2>>32u),A22=(u0&u0_clr)|u0_set,db=u1&u1_clr,AL21=db|g_p0_core_a1_22,AR21=db|g_p0_core_a2_22,gb=u2&u2_clr,EL22=gb|g_p0_core_e1_23|g_p0_cg25_val_u2,ER22=gb|g_p0_core_e2_23|g_p0_cg25_val_u2,hb=u3&u3_clr,EL21=hb|g_p0_core_m_e22,ER21=hb,ER20=u4|g_p0_cg25_mask_u4,EL20=ER20+g_p0_core_de21,AL20=u5,AR20=AL20^B31_DK;
u32 a23s=A23-S0(A22),T1_23_L=a23s-MAJ(A22,AL21,AL20),T1_23_R=a23s-MAJ(A22,AR21,AR20),AL19=E23-T1_23_L,AR19=E23-T1_23_R,EL19=T1_23_L-S1(EL22)-CH(EL22,EL21,EL20)-KW23L,ER19=T1_23_R-S1(ER22)-CH(ER22,ER21,ER20)-KW23R,T1_22_L=A22-(S0(AL21)+MAJ(AL21,AL20,AL19)),T1_22_R=A22-(S0(AR21)+MAJ(AR21,AR20,AR19)),AL18=EL22-T1_22_L,AR18=ER22-T1_22_R,EL18=T1_22_L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L,ER18=T1_22_R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R,T1_21_L=AL21-(S0(AL20)+MAJ(AL20,AL19,AL18)),T1_21_R=AR21-(S0(AR20)+MAJ(AR20,AR19,AR18)),AL17=EL21-T1_21_L,AR17=ER21-T1_21_R,cEL17=T1_21_L-S1(EL20)-CH(EL20,EL19,EL18)-SHA256_K_21,cER17=T1_21_R-S1(ER20)-CH(ER20,ER19,ER18)-K21R;
u32 T1_20_L=AL20-(S0(AL19)+MAJ(AL19,AL18,AL17)),T1_20_R=AR20-(S0(AR19)+MAJ(AR19,AR18,AR17)),AL16=EL20-T1_20_L,AR16=ER20-T1_20_R,T1_19_L=AL19-(S0(AL18)+MAJ(AL18,AL17,AL16)),T1_19_R=AR19-(S0(AR18)+MAJ(AR18,AR17,AR16)),AL15=EL19-T1_19_L,AR15=ER19-T1_19_R,T1_18_L=AL18-(S0(AL17)+MAJ(AL17,AL16,AL15)),T1_18_R=AR18-(S0(AR17)+MAJ(AR17,AR16,AR15)),AL14=EL18-T1_18_L,AR14=ER18-T1_18_R,T1_17_L=AL17-(S0(AL16)+MAJ(AL16,AL15,AL14)),T1_17_R=AR17-(S0(AR16)+MAJ(AR16,AR15,AR14)),EL16_cL=T1_20_L-S1(EL19)-(EL19&EL18)-SHA256_K_20,ne19L=~EL19,EL16_cR=T1_20_R-S1(ER19)-(ER19&ER18)-K20R,ne19R=~ER19,T1_19_cL=T1_19_L-S1(EL18)-SHA256_K_19,T1_19_cR=T1_19_R-S1(ER18)-K19R,T1_16_cL=AL16-S0(AL15)-(AL15&AL14),a1514xL=AL15^AL14,T1_16_cR=AR16-S0(AR15)-(AR15&AR14),a1514xR=AR15^AR14,rhs_c=(T1_18_R-T1_18_L)-g_p0_dw18-g_p0_dw10-(AR14-AL14);
g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_AL15=AL15;g_p1_AR15=AR15;g_p1_T18L=T1_18_L;g_p1_T18R=T1_18_R;g_p1_T17L=T1_17_L;g_p1_T17R=T1_17_R;g_o_ne18L=~EL18;g_o_ne18R=~ER18;g_o_ngL=S0(AL14)-AL15;g_o_ngR=S0(AR14)-AR15;g_outer_u20_lo=1u;g_outer_u20_hi=0u;g_outer_u19_lo=1u;g_outer_u19_hi=0u;g_outer_xor_lo=1u;g_outer_xor_hi=0u;g_outer_n_eq19=0u;ucs19_t st0={0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,1u,0u};
for(u32 k5=0u;k5<4u;k5++){u32 wa=g_p0_f21_base^((k5&1u)?g_p0_f21_b9:0u)^(((k5>>1u)&1u)?g_p0_f21_b10:0u);
for(u32 k4=0u;k4<4u;k4++){u32 wb=wa^((k4&1u)?g_p0_f21_b7:0u)^(((k4>>1u)&1u)?g_p0_f21_b8:0u);
for(u32 k3=0u;k3<4u;k3++){u32 wc=wb^((k3&1u)?g_p0_f21_b5:0u)^(((k3>>1u)&1u)?g_p0_f21_b6:0u);
for(u32 k2=0u;k2<4u;k2++){u32 wd=wc^((k2&1u)?g_p0_f21_b3:0u)^(((k2>>1u)&1u)?g_p0_f21_b4:0u);
for(u32 k1=0u;k1<4u;k1++){u32 we=wd^((k1&1u)?g_p0_f21_b1:0u)^(((k1>>1u)&1u)?g_p0_f21_b2:0u);
for(u32 k0=0u;k0<2u;k0++){u32 w21=(k0!=0u)?(we^g_p0_f21_b0):we;
u32 EL17=cEL17-w21,ER17=cER17-w21,AL13=EL17-T1_17_L,AR13=ER17-T1_17_R,T1_16_L=T1_16_cL-(a1514xL&AL13),T1_16_R=T1_16_cR-(a1514xR&AR13),c16L=EL16_cL-(ne19L&EL17),c16R=EL16_cR-(ne19R&ER17);
g_p1_w21=w21;g_p1_T16L=T1_16_L;g_p1_T16R=T1_16_R;g_o_c16L=c16L;g_o_c16R=c16R;g_o_c12L=c16L-T1_16_L;g_o_c12R=c16R-T1_16_R;g_o_c15L=T1_19_cL-(EL18&EL17);g_o_c15R=T1_19_cR-(ER18&ER17);g_o_aaL=AL14&AL13;g_o_axL=AL14^AL13;g_o_aaR=AR14&AR13;g_o_axR=AR14^AR13;g_o_e17L=EL17;g_o_e17R=ER17;g_o_a13L=AL13;g_o_a13R=AR13;g_o_bd=rhs_c+(bool_S1_64(EL17)-bool_S1_64(ER17))+(bool_S0_64(AR13)-bool_S0_64(AL13));
dfs19_b0(g_p0_f20_base,g_p0_f19_base,st0);if(g_p1_found_core!=0u)return 1u;}}}}}}
g_sub_u20_hi=g_sub_u20_hi+(u64)g_outer_u20_hi;g_sub_u19_hi=g_sub_u19_hi+(u64)g_outer_u19_hi;g_sub_xor_hi=g_sub_xor_hi+(u64)g_outer_xor_hi;}}}return 0u;}
LOCAL_NOINLINE u32 phase1_run_window(void){for(u32 sa=0u;sa<P1_WIN_SUB_A;sa++){for(u32 sb=0u;sb<P1_WIN_SUB_B;sb++){for(u32 sc=0u;sc<P1_WIN_SUB_C;sc++){if(phase1_run_subwindow())return 1u;}}}return 0u;}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){if(phase1_run_window())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}return (g_ncores>0u)?1u:0u;}
typedef struct { u64 e_l3, e_l4, e_l5, ce28; u32 e_mid0, e_hi_lo6, e_hi_top4, mode; } r47v7_p2k6_t;
typedef struct { u64 e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12,e13,e14,e15; } r47v7_eq16_t;
typedef struct { u32 R, par0; } r47_r16_lo10_t;
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
ALWAYS_INLINE u32 bool_ne32_0(u32 x){u32 a=x|(x>>16u);a|=a>>8u;a|=a>>4u;a|=a>>2u;return (a|(a>>1u))&1u;}
ALWAYS_INLINE u32 bool_add4(u32 a,u32 b){u32 s0,c0,s1,c1,s2,c2,s3;B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);s3=((a>>3u)^(b>>3u)^c2)&1u;return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);}
#define F32(A,B,C,S,K,O,I) B_FA(bit_at(A,I),bit_at(B,I),(C),(S),(K));(O)|=shl_at(S,I);
ALWAYS_INLINE u32 bool_add_hi16(u32 a,u32 b){u32 o=a&0xffffu,s,c;B_HA((a>>16u)&1u,(b>>16u)&1u,s,c);o|=s<<16u;F32(a,b,c,s,c,o,17u)F32(a,b,c,s,c,o,18u)F32(a,b,c,s,c,o,19u)F32(a,b,c,s,c,o,20u)F32(a,b,c,s,c,o,21u)F32(a,b,c,s,c,o,22u)F32(a,b,c,s,c,o,23u)F32(a,b,c,s,c,o,24u)F32(a,b,c,s,c,o,25u)F32(a,b,c,s,c,o,26u)F32(a,b,c,s,c,o,27u)F32(a,b,c,s,c,o,28u)F32(a,b,c,s,c,o,29u)F32(a,b,c,s,c,o,30u)o|=(((a>>31u)^(b>>31u)^c)&1u)<<31u;return o;}
ALWAYS_INLINE u32 bool_add23_5(u32 a,u32 b){u32 s,c,o=0u;B_HA(a&1u,b&1u,s,c);o|=s;F32(a,b,c,s,c,o,1u)F32(a,b,c,s,c,o,2u)F32(a,b,c,s,c,o,3u)F32(a,b,c,s,c,o,4u)B_HA(bit_at(a,5u),c,s,c);o|=shl_at(s,5u);B_HA(bit_at(a,6u),c,s,c);o|=shl_at(s,6u);B_HA(bit_at(a,7u),c,s,c);o|=shl_at(s,7u);B_HA(bit_at(a,8u),c,s,c);o|=shl_at(s,8u);B_HA(bit_at(a,9u),c,s,c);o|=shl_at(s,9u);B_HA(bit_at(a,10u),c,s,c);o|=shl_at(s,10u);B_HA(bit_at(a,11u),c,s,c);o|=shl_at(s,11u);B_HA(bit_at(a,12u),c,s,c);o|=shl_at(s,12u);B_HA(bit_at(a,13u),c,s,c);o|=shl_at(s,13u);B_HA(bit_at(a,14u),c,s,c);o|=shl_at(s,14u);B_HA(bit_at(a,15u),c,s,c);o|=shl_at(s,15u);B_HA(bit_at(a,16u),c,s,c);o|=shl_at(s,16u);B_HA(bit_at(a,17u),c,s,c);o|=shl_at(s,17u);B_HA(bit_at(a,18u),c,s,c);o|=shl_at(s,18u);B_HA(bit_at(a,19u),c,s,c);o|=shl_at(s,19u);B_HA(bit_at(a,20u),c,s,c);o|=shl_at(s,20u);B_HA(bit_at(a,21u),c,s,c);o|=shl_at(s,21u);o|=((bit_at(a,22u)^c)&1u)<<22u;return o;}
#undef F32
ALWAYS_INLINE u32 bool_xor4_sh6(u32 p,u32 u){return (p&0x3fu)|(((p>>6u)^u)<<6u);}
ALWAYS_INLINE u32 bool_add6(u32 a,u32 b){u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);B_FA((a>>3u)&1u,(b>>3u)&1u,c2,s3,c3);B_FA((a>>4u)&1u,(b>>4u)&1u,c3,s4,c4);B_FA((a>>5u)&1u,(b>>5u)&1u,c4,s5,c5);return s0|(s1<<1u)|(s2<<2u)|(s3<<3u)|(s4<<4u)|(s5<<5u)|(c5<<6u);}
ALWAYS_INLINE u32 bool_add4_c(u32 a,u32 c){u32 s0,c0,s1,c1,s2,c2,s3;B_HA(a&1u,c,s0,c0);B_HA((a>>1u)&1u,c0,s1,c1);B_HA((a>>2u)&1u,c1,s2,c2);s3=((a>>3u)&1u)^c2;return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);}
ALWAYS_INLINE u32 bool_ctz32_const(u32 v1){u32 t16=v1&0xffffu;t16|=t16>>8u;t16|=t16>>4u;t16|=t16>>2u;u32 b4=(~(t16|(t16>>1u)))&1u;u32 m4=b4?0xffffu:0u;u32 v2=(m4&((v1>>16u)^(v1&0xffffu)))^(v1&0xffffu);u32 t8=v2&0xffu;t8|=t8>>4u;t8|=t8>>2u;u32 b3=(~(t8|(t8>>1u)))&1u;u32 m3=b3?0xffu:0u;u32 v3=(m3&((v2>>8u)^(v2&0xffu)))^(v2&0xffu);u32 t4=v3&0xfu;t4|=t4>>2u;u32 b2=(~(t4|(t4>>1u)))&1u;u32 m2=b2?0xfu:0u;u32 v4=(m2&((v3>>4u)^(v3&0xfu)))^(v3&0xfu);u32 b1=(~(v4|(v4>>1u)))&1u;u32 m1=b1?3u:0u;u32 v5=(m1&((v4>>2u)^(v4&3u)))^(v4&3u);u32 b0=(~v5)&1u;return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u);}
ALWAYS_INLINE u32 bool_clr_bit32(u32 x,u32 idx){u32 b0=idx&1u,b1=(idx>>1u)&1u,b2=(idx>>2u)&1u,b3=(idx>>3u)&1u,b4=(idx>>4u)&1u;u32 a0=(~b1)&(~b0)&1u,a1=(~b1)&b0,a2=b1&(~b0)&1u,a3=b1&b0;u32 lo8=((~b2)&a0)|(((~b2)&a1)<<1u)|(((~b2)&a2)<<2u)|(((~b2)&a3)<<3u)|((b2&a0)<<4u)|((b2&a1)<<5u)|((b2&a2)<<6u)|((b2&a3)<<7u);u32 h0=(~b4)&(~b3)&1u,h1=(~b4)&b3,h2=b4&(~b3)&1u,h3=b4&b3;u32 m=(h0?lo8:0u)|(h1?(lo8<<8u):0u)|(h2?(lo8<<16u):0u)|(h3?(lo8<<24u):0u);return x&(~m);}
ALWAYS_INLINE r47v7_p2k6_t prep_p2_k6_cv1(u32 e_mid0,u32 e_hi_seg,u32 mode){const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL,L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 el=e_hi_seg&63u,et=(e_hi_seg>>6u)&15u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 c1=L0&W64(el>>0u),bp_t1=L1^W64(el>>1u),c2=(L1&W64(el>>1u))|(bp_t1&c1),bp_t2=L2^W64(el>>2u),c3=(L2&W64(el>>2u))|(bp_t2&c2),bp_t3=L3^W64(el>>3u),e3=bp_t3^c3,c4=(L3&W64(el>>3u))|(bp_t3&c3),bp_t4=L4^W64(el>>4u),e4=bp_t4^c4,c5=(L4&W64(el>>4u))|(bp_t4&c4),bp_t5=L5^W64(el>>5u),e5=bp_t5^c5,c6=(L5&W64(el>>5u))|(bp_t5&c5);
#undef W64
r47v7_p2k6_t P;P.e_l3=e3;P.e_l4=e4;P.e_l5=e5;P.ce28=c6;P.e_mid0=e_mid0;P.e_hi_lo6=el;P.e_hi_top4=et;P.mode=mode;return P;}
ALWAYS_INLINE r47v7_eq16_t bool_r47_k6_lo10_tree(r47v7_p2k6_t P,u32 p0_c,u32 p1_c,u32 K_sc){const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL,L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 de=P.e_mid0,et=P.e_hi_top4,et0=et&1u,et1=(et>>1u)&1u,et2=(et>>2u)&1u,et3=(et>>3u)&1u;u32 p1_3=(p1_c>>3u)&1u,p1_4=(p1_c>>4u)&1u,p1_5=(p1_c>>5u)&1u,p1_6=(p1_c>>6u)&1u,p1_7=(p1_c>>7u)&1u,p1_8=(p1_c>>8u)&1u;u32 d0=de&1u,d1=(de>>1u)&1u,d2=(de>>2u)&1u,d3=(de>>3u)&1u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 S0_0=L0^W64(p0_c>>0u),S1_0=P.e_l3^W64(p1_c>>0u),x0=S0_0^S1_0,eq64=~(x0^W64(K_sc>>0u)),c1=S0_0|W64(K_sc>>0u);u64 S0_1=L1^W64(p0_c>>1u),S1_1=P.e_l4^W64(p1_c>>1u),x1=S0_1^S1_1,cA2=(S0_1&S1_1)|(x1&W64(K_sc>>1u)),s1v=x1^W64(K_sc>>1u),cB2=s1v;eq64&=~(s1v^c1);u64 S0_2=L2^W64(p0_c>>2u),S1_2=P.e_l5^W64(p1_c>>2u),x2=S0_2^S1_2,cA3=(S0_2&S1_2)|(x2&W64(K_sc>>2u)),s2v=x2^W64(K_sc>>2u),k6_t2=s2v^cA2;eq64&=~(k6_t2^cB2);u64 cB3=s2v|cB2;u64 s3v=cA3^cB3,cB4=s3v|cB3,x3=s3v^W64(K_sc>>3u),x3k3=x3&W64(K_sc>>3u);u64 L3p=L3^W64(p0_c>>3u),L4p=L4^W64(p0_c>>4u),L5p=L5^W64(p0_c>>5u),l0_sc9_0=L0^W64(((p0_c^p1_c^K_sc)>>9u)^(de>>4u));u64 k4_w=W64(K_sc>>4u),k5_w=W64(K_sc>>5u),k6_w=W64(K_sc>>6u),k7_w=W64(K_sc>>7u),k8_w=W64(K_sc>>8u);u64 d0_w=W64(d0),d1_w=W64(d1),d2_w=W64(d2),d3_w=W64(d3);r47v7_eq16_t res;
#define _U3(FLD,S16,S06,M3,TE3,S18,LS9) do{u64 cA7=((S06)&(S16))|x6k6,ce4=((M3)&ce3)|((TE3)&d3_w),s7v=cA7^cB7,cB8=s7v|cB7,x7=s7v^k7_w,S0_7=x7^S1_7,cA8=(S0_7&S1_7)|(x7&k7_w),m4=S0_7^p07_w,em4=m4^ce4,s8v=cA8^cB8,cB9=s8v|cB8,x8=s8v^k8_w,S0_8=x8^(S18),cA9=(S0_8&(S18))|(x8&k8_w),m5=S0_8^p08_w,eq9=~((em4^cA9)^(cB9^(LS9))),rok=(P.mode!=0u)?((m5|m4)|(M3)):(~((m5&m4)&(M3)));res.FLD=(eq64&eq9)&rok;}while(0)
#define _U2(U0,U1,U2,F0,F1) do{u32 eu2=(et2^(U2)^ec2)&1u,ec3=((U2)?(et2|ec2):(et2&ec2))&1u,eu3_0=(et3^ec3)&1u;u64 e30_p=c30^W64(eu2^p1_5^d0),c31=c30&W64(eu2),S1_5=e30_p^m0,S0_5=x5^S1_5,cA6=(S0_5&S1_5)|x5k5,m2=S0_5^L5p,te2=m2^ce2,ce3=(m2&ce2)|(te2&d2_w),S1_7=te2^W64(p1_7^d2),s6v=cA6^cB6,cB7=s6v|cB6,x6=s6v^k6_w,x6k6=x6&k6_w,s16_0=(c31^te1)^W64(eu3_0^p1_6^d1),s06_0=x6^s16_0,m3_0=s06_0^p06_w,te3_0=m3_0^ce3,s18_0=te3_0^W64(p1_8^d3),p08_w=W64(((p0_c>>8u)^(U2))&1u);_U3(F0,s16_0,s06_0,m3_0,te3_0,s18_0,l0_sc9_0);_U3(F1,~s16_0,~s06_0,~m3_0,~te3_0,~s18_0,~l0_sc9_0);}while(0)
#define _U1(U0,U1,A0,A1,B0,B1) do{u32 eu1=(et1^(U1)^ec1)&1u,ec2=((U1)?(et1|ec1):(et1&ec1))&1u;u64 S1_4=c29^W64(eu1^p1_4),c30=c29&W64(eu1),S0_4=x4^S1_4,cA5=(S0_4&S1_4)|x4k4,m1=S0_4^L4p,te1=m1^ce1,ce2=(m1&ce1)|(te1&d1_w),s5v=cA5^cB5,cB6=s5v|cB5,x5=s5v^k5_w,x5k5=x5&k5_w,p07_w=W64(((p0_c>>7u)^(U1))&1u);_U2(U0,U1,0u,A0,A1);_U2(U0,U1,1u,B0,B1);}while(0)
#define _U0(U0,A0,A1,B0,B1,C0,C1,D0,D1) do{u32 eu0=(et0^(U0))&1u,ec1=(et0&(U0))&1u;u64 S1_3=P.ce28^W64(eu0^p1_3),c29=P.ce28&W64(eu0),S0_3=x3^S1_3,cA4=(S0_3&S1_3)|x3k3,m0=S0_3^L3p,ce1=m0&d0_w,s4v=cA4^cB4,cB5=s4v|cB4,x4=s4v^k4_w,x4k4=x4&k4_w,p06_w=W64(((p0_c>>6u)^(U0))&1u);_U1(U0,0u,A0,A1,B0,B1);_U1(U0,1u,C0,C1,D0,D1);}while(0)
_U0(0u,e0,e8,e4,e12,e2,e10,e6,e14);_U0(1u,e1,e9,e5,e13,e3,e11,e7,e15);
#undef _U0
#undef _U1
#undef _U2
#undef _U3
#undef W64
return res;}
ALWAYS_INLINE u32 bool_r47_lo10_rec_m6(u32 l,u32 el,u32 eu_l,u32 de,u32 p0_u,u32 p1_c,u32 K_sc){u32 S0_1=((l>>1u)^(p0_u>>1u))&1u,S1_1=((el>>4u)^(p1_c>>1u))&1u,cB2=S0_1^S1_1^((K_sc>>1u)&1u);u32 S0_2=((l>>2u)^(p0_u>>2u))&1u,S1_2=((el>>5u)^(p1_c>>2u))&1u,x2=S0_2^S1_2,k2=(K_sc>>2u)&1u,cA3=(S0_2&S1_2)|(x2&k2),s2v=x2^k2,cB3=s2v|cB2;u32 S1_3=(eu_l^(p1_c>>3u))&1u,s3v=cA3^cB3,cB4=s3v|cB3,k3=(K_sc>>3u)&1u,x3=s3v^k3,S0_3=x3^S1_3,cA4=(S0_3&S1_3)|(x3&k3),m0=S0_3^((l>>3u)&1u)^((p0_u>>3u)&1u),em0=m0^(de&1u),ce1=m0&(de&1u);u32 S1_4=((eu_l>>1u)^(p1_c>>4u))&1u,s4v=cA4^cB4,cB5=s4v|cB4,k4=(K_sc>>4u)&1u,x4=s4v^k4,S0_4=x4^S1_4,cA5=(S0_4&S1_4)|(x4&k4),m1=S0_4^((l>>4u)&1u)^((p0_u>>4u)&1u),d1=(de>>1u)&1u,te1=m1^ce1,em1=te1^d1,ce2=(m1&ce1)|(te1&d1);
u32 S1_5=((eu_l>>2u)^em0^(p1_c>>5u))&1u,s5v=cA5^cB5,cB6=s5v|cB5,k5=(K_sc>>5u)&1u,x5=s5v^k5,S0_5=x5^S1_5,cA6=(S0_5&S1_5)|(x5&k5),m2=S0_5^((l>>5u)&1u)^((p0_u>>5u)&1u),d2=(de>>2u)&1u,te2=m2^ce2,em2=te2^d2,ce3=(m2&ce2)|(te2&d2);u32 S1_6=((eu_l>>3u)^em1^(p1_c>>6u))&1u,s6v=cA6^cB6,cB7=s6v|cB6,k6=(K_sc>>6u)&1u,x6=s6v^k6,S0_6=x6^S1_6,cA7=(S0_6&S1_6)|(x6&k6),m3=S0_6^((p0_u>>6u)&1u),d3=(de>>3u)&1u,te3=m3^ce3,em3=te3^d3,ce4=(m3&ce3)|(te3&d3);u32 S1_7=(em2^(p1_c>>7u))&1u,s7v=cA7^cB7,cB8=s7v|cB7,k7=(K_sc>>7u)&1u,x7=s7v^k7,S0_7=x7^S1_7,cA8=(S0_7&S1_7)|(x7&k7),m4=S0_7^((p0_u>>7u)&1u),d4=(de>>4u)&1u,te4=m4^ce4,em4=te4^d4,ce5=(m4&ce4)|(te4&d4);u32 S1_8=(em3^(p1_c>>8u))&1u,s8v=cA8^cB8,cB9=s8v|cB8,k8=(K_sc>>8u)&1u,x8=s8v^k8,S0_8=x8^S1_8,cA9=(S0_8&S1_8)|(x8&k8),m5=S0_8^((p0_u>>8u)&1u),em5=m5^ce5^((de>>5u)&1u);u32 S0_9=(l^(p0_u>>9u))&1u,S1_9=(em4^(p1_c>>9u))&1u,k9=(K_sc>>9u)&1u,cA10=(S0_9&S1_9)|((S0_9^S1_9)&k9),cB10=cA9|cB9;
return m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u)|(em0<<6u)|(em1<<7u)|(em2<<8u)|(em3<<9u)|(em4<<10u)|(em5<<11u)|(cA10<<12u)|(cB10<<13u);}
ALWAYS_INLINE r47_r16_lo10_t bool_r47_r16_lo10_hdr(u32 a0,u32 e0,u32 w_hi,u32 K_sc_32,u32 AB,u32 AxB,u32 Fv,u32 ExF,u32 cA10,u32 cB10){u32 sa=(((a0>>2u)|(a0<<30u))^((a0>>13u)|(a0<<19u))^((a0>>22u)|(a0<<10u)))&0xfffffc00u,se=(((e0>>6u)|(e0<<26u))^((e0>>11u)|(e0<<21u))^((e0>>25u)|(e0<<7u)))&0xfffffc00u;u32 mj=(AB^(AxB&a0))&0xffff0000u,ch=(Fv^(ExF&e0))&0xffff0000u,nw=(~w_hi)&0xffff0000u;
u32 rs0,rc0;B_FA(cA10,cB10,((K_sc_32>>10u)&1u),rs0,rc0);u32 r10,rc1;B_FA(((sa>>10u)&1u),((se>>10u)&1u),rs0,r10,rc1);u32 rs2,rc2;B_FA(((K_sc_32>>11u)&1u),((sa>>11u)&1u),((se>>11u)&1u),rs2,rc2);u32 r11,rc3;B_FA(rc0,rc1,rs2,r11,rc3);u32 rs4,rc4;B_FA(((K_sc_32>>12u)&1u),((sa>>12u)&1u),((se>>12u)&1u),rs4,rc4);u32 r12,rc5;B_FA(rc2,rc3,rs4,r12,rc5);u32 rs6,rc6;B_FA(((K_sc_32>>13u)&1u),((sa>>13u)&1u),((se>>13u)&1u),rs6,rc6);u32 r13,rc7;B_FA(rc4,rc5,rs6,r13,rc7);u32 rs8,rc8;B_FA(((K_sc_32>>14u)&1u),((sa>>14u)&1u),((se>>14u)&1u),rs8,rc8);u32 r14,rc9;B_FA(rc6,rc7,rs8,r14,rc9);
u32 rs10,rc10;B_FA(((K_sc_32>>15u)&1u),((sa>>15u)&1u),((se>>15u)&1u),rs10,rc10);u32 r15,rc11;B_FA(rc8,rc9,rs10,r15,rc11);u32 rs12,rc12;B_FA(((K_sc_32>>16u)&1u),((sa>>16u)&1u),((se>>16u)&1u),rs12,rc12);u32 rs13,rc13;B_FA(((mj>>16u)&1u),((ch>>16u)&1u),((nw>>16u)&1u),rs13,rc13);u32 rs14,rc14;B_FA(1u,rc10,rc11,rs14,rc14);u32 r16,rc15;B_FA(rs12,rs13,rs14,r16,rc15);u32 rs16,rc16;B_FA(((K_sc_32>>17u)&1u),((sa>>17u)&1u),((se>>17u)&1u),rs16,rc16);u32 rs17,rc17;B_FA(((mj>>17u)&1u),((ch>>17u)&1u),((nw>>17u)&1u),rs17,rc17);u32 rs18,rc18;B_FA(rc12,rc13,rc14,rs18,rc18);u32 rs19,rc19;B_FA(rc15,rs16,rs17,rs19,rc19);
u32 r17,rc20;B_HA(rs18,rs19,r17,rc20);u32 rs21,rc21;B_FA(((K_sc_32>>18u)&1u),((sa>>18u)&1u),((se>>18u)&1u),rs21,rc21);u32 rs22,rc22;B_FA(((mj>>18u)&1u),((ch>>18u)&1u),((nw>>18u)&1u),rs22,rc22);u32 rs23,rc23;B_FA(rc16,rc17,rc18,rs23,rc23);u32 rs24,rc24;B_FA(rc19,rc20,rs21,rs24,rc24);u32 r18,rc25;B_FA(rs22,rs23,rs24,r18,rc25);u32 rs26,rc26;B_FA(((K_sc_32>>19u)&1u),((sa>>19u)&1u),((se>>19u)&1u),rs26,rc26);u32 rs27,rc27;B_FA(((mj>>19u)&1u),((ch>>19u)&1u),((nw>>19u)&1u),rs27,rc27);u32 rs28,rc28;B_FA(rc21,rc22,rc23,rs28,rc28);u32 rs29,rc29;B_FA(rc24,rc25,rs26,rs29,rc29);
u32 r19,rc30;B_FA(rs27,rs28,rs29,r19,rc30);u32 rs31,rc31;B_FA(((K_sc_32>>20u)&1u),((sa>>20u)&1u),((se>>20u)&1u),rs31,rc31);u32 rs32,rc32;B_FA(((mj>>20u)&1u),((ch>>20u)&1u),((nw>>20u)&1u),rs32,rc32);u32 rs33,rc33;B_FA(rc26,rc27,rc28,rs33,rc33);u32 rs34,rc34;B_FA(rc29,rc30,rs31,rs34,rc34);u32 r20,rc35;B_FA(rs32,rs33,rs34,r20,rc35);u32 rs36,rc36;B_FA(((K_sc_32>>21u)&1u),((sa>>21u)&1u),((se>>21u)&1u),rs36,rc36);u32 rs37,rc37;B_FA(((mj>>21u)&1u),((ch>>21u)&1u),((nw>>21u)&1u),rs37,rc37);u32 rs38,rc38;B_FA(rc31,rc32,rc33,rs38,rc38);u32 rs39,rc39;B_FA(rc34,rc35,rs36,rs39,rc39);
u32 r21,rc40;B_FA(rs37,rs38,rs39,r21,rc40);u32 rs41,rc41;B_FA(((K_sc_32>>22u)&1u),((sa>>22u)&1u),((se>>22u)&1u),rs41,rc41);u32 rs42,rc42;B_FA(((mj>>22u)&1u),((ch>>22u)&1u),((nw>>22u)&1u),rs42,rc42);u32 rs43,rc43;B_FA(rc36,rc37,rc38,rs43,rc43);u32 rs44,rc44;B_FA(rc39,rc40,rs41,rs44,rc44);u32 r22,rc45;B_FA(rs42,rs43,rs44,r22,rc45);u32 rs46,rc46;B_FA(((K_sc_32>>23u)&1u),((sa>>23u)&1u),((se>>23u)&1u),rs46,rc46);u32 rs47,rc47;B_FA(((mj>>23u)&1u),((ch>>23u)&1u),((nw>>23u)&1u),rs47,rc47);u32 rs48,rc48;B_FA(rc41,rc42,rc43,rs48,rc48);u32 rs49,rc49;B_FA(rc44,rc45,rs46,rs49,rc49);
u32 r23,rc50;B_FA(rs47,rs48,rs49,r23,rc50);u32 rs51,rc51;B_FA(((K_sc_32>>24u)&1u),((sa>>24u)&1u),((se>>24u)&1u),rs51,rc51);u32 rs52,rc52;B_FA(((mj>>24u)&1u),((ch>>24u)&1u),((nw>>24u)&1u),rs52,rc52);u32 rs53,rc53;B_FA(rc46,rc47,rc48,rs53,rc53);u32 rs54,rc54;B_FA(rc49,rc50,rs51,rs54,rc54);u32 r24,rc55;B_FA(rs52,rs53,rs54,r24,rc55);u32 rs56,rc56;B_FA(((K_sc_32>>25u)&1u),((sa>>25u)&1u),((se>>25u)&1u),rs56,rc56);u32 rs57,rc57;B_FA(((mj>>25u)&1u),((ch>>25u)&1u),((nw>>25u)&1u),rs57,rc57);u32 rs58,rc58;B_FA(rc51,rc52,rc53,rs58,rc58);u32 rs59,rc59;B_FA(rc54,rc55,rs56,rs59,rc59);
u32 r25,rc60;B_FA(rs57,rs58,rs59,r25,rc60);u32 rs61,rc61;B_FA(((K_sc_32>>26u)&1u),((sa>>26u)&1u),((se>>26u)&1u),rs61,rc61);u32 rs62,rc62;B_FA(((mj>>26u)&1u),((ch>>26u)&1u),((nw>>26u)&1u),rs62,rc62);u32 rs63,rc63;B_FA(rc56,rc57,rc58,rs63,rc63);u32 rs64,rc64;B_FA(rc59,rc60,rs61,rs64,rc64);u32 r26,rc65;B_FA(rs62,rs63,rs64,r26,rc65);u32 rs66,rc66;B_FA(((K_sc_32>>27u)&1u),((sa>>27u)&1u),((se>>27u)&1u),rs66,rc66);u32 rs67,rc67;B_FA(((mj>>27u)&1u),((ch>>27u)&1u),((nw>>27u)&1u),rs67,rc67);u32 rs68,rc68;B_FA(rc61,rc62,rc63,rs68,rc68);u32 rs69,rc69;B_FA(rc64,rc65,rs66,rs69,rc69);
u32 r27,rc70;B_FA(rs67,rs68,rs69,r27,rc70);u32 rs71,rc71;B_FA(((K_sc_32>>28u)&1u),((sa>>28u)&1u),((se>>28u)&1u),rs71,rc71);u32 rs72,rc72;B_FA(((mj>>28u)&1u),((ch>>28u)&1u),((nw>>28u)&1u),rs72,rc72);u32 rs73,rc73;B_FA(rc66,rc67,rc68,rs73,rc73);u32 rs74,rc74;B_FA(rc69,rc70,rs71,rs74,rc74);u32 r28,rc75;B_FA(rs72,rs73,rs74,r28,rc75);u32 rs76,rc76;B_FA(((K_sc_32>>29u)&1u),((sa>>29u)&1u),((se>>29u)&1u),rs76,rc76);u32 rs77,rc77;B_FA(((mj>>29u)&1u),((ch>>29u)&1u),((nw>>29u)&1u),rs77,rc77);u32 rs78,rc78;B_FA(rc71,rc72,rc73,rs78,rc78);u32 rs79,rc79;B_FA(rc74,rc75,rs76,rs79,rc79);u32 r29,rc80;B_FA(rs77,rs78,rs79,r29,rc80);u32 rs81,rc81;B_FA(((K_sc_32>>30u)&1u),((sa>>30u)&1u),((se>>30u)&1u),rs81,rc81);u32 rs82,rc82;B_FA(((mj>>30u)&1u),((ch>>30u)&1u),((nw>>30u)&1u),rs82,rc82);u32 rs83,rc83;B_FA(rc76,rc77,rc78,rs83,rc83);u32 rs84,rc84;B_FA(rc79,rc80,rs81,rs84,rc84);u32 r30,rc85;B_FA(rs82,rs83,rs84,r30,rc85);
u32 r31=((K_sc_32>>31u)&1u)^((sa>>31u)&1u)^((se>>31u)&1u)^((mj>>31u)&1u)^((ch>>31u)&1u)^((nw>>31u)&1u)^rc81^rc82^rc83^rc84^rc85;u32 par0=r10^r11^r13^r18^r21^r23^r27^r29^r31;r47_r16_lo10_t o;o.R=(r10<<10u)|(r11<<11u)|(r12<<12u)|(r13<<13u)|(r14<<14u)|(r15<<15u)|(r16<<16u)|(r17<<17u)|(r18<<18u)|(r19<<19u)|(r20<<20u)|(r21<<21u)|(r22<<22u)|(r23<<23u)|(r24<<24u)|(r25<<25u)|(r26<<26u)|(r27<<27u)|(r28<<28u)|(r29<<29u)|(r30<<30u)|(r31<<31u);o.par0=par0;return o;}
ALWAYS_INLINE u32 r47v7_minv_w0(u32 R){u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,rD=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,rI=(R>>18u)&1u,rJ=(R>>19u)&1u,rK=(R>>20u)&1u,rL=(R>>21u)&1u,rM=(R>>22u)&1u,rN=(R>>23u)&1u,rO=(R>>24u)&1u,rP=(R>>25u)&1u,rQ=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,rT=(R>>29u)&1u,rU=(R>>30u)&1u;u32 x0=rK^rU,x1=rJ^rL,x2=rM^rO,x3=rA^rC,x4=rB^rD,x5=rE^rI,x6=rP^rR,x7=rQ^rS,x8=rF^rN,x9=rT^x5,x10=rG^x0,x11=rH^rP,x12=rC^x6,x13=rN^x1,x14=x2^x3,x15=rA^x9,x16=rH^rL,x17=x0^x8,x18=x2^x4,x19=rB^rG,x20=rO^x1,x21=rR^x7,x22=x0^x3,x23=x6^x15;u32 x24=rA^x10,x25=rB^rQ,x26=rB^x7,x27=rC^x21,x28=rD^rL,x29=rE^rF,x30=rF^rQ,x31=rG^rS,x32=rI^rT,x33=rJ^x17,x34=rJ^x23,x35=rM^x4,x36=rO^x4,x37=rQ^x12,x38=rR^rT,x39=rU^x4,x40=rU^x13,x41=x1^x11,x42=x3^x9,x43=x8^x10,x44=x8^x14,x45=x9^x11,x46=x18^x33;
u32 w0=x12^x18^x32^x40,w1=x5^x7^x10^x14,w2=x16^x38^x39^x44,w3=rB^rE^rJ^rS^rU^x14,w4=rT^x46,w5=rD^x5^x20^x22,w6=rK^rM^x8^x34,w7=x20^x26^x43,w8=rH^x1^x24^x38,w9=rS^x11^x13^x24^x35,w10=x0^x13^x25^x45,w11=x2^x28^x37^x43,w12=x2^x7^x19^x45,w13=rA^x16^x18^x30,w14=rM^x13^x42,w15=x46,w16=rG^rK^x6^x36^x42,w17=x3^x7^x29^x39^x41,w18=x10^x30^x34^x36,w19=x4^x5^x16^x17^x27,w20=rF^rU^x23^x28^x31,w21=rH^x20^x27^x29,w22=rO^rS^rT^x12^x17,w23=x7^x12^x35,w24=rG^rU^x2^x15^x21,w25=x31^x41^x44,w26=rT^x11^x22^x25,w27=x19^x37^x40,w28=rK^rN^x14^x16^x26^x32,w30=rT^x1^x6^x19,w31=rH^rM^x7^x22;return w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w9<<9u)|(w10<<10u)|(w11<<11u)|(w12<<12u)|(w13<<13u)|(w14<<14u)|(w15<<15u)|(w16<<16u)|(w17<<17u)|(w18<<18u)|(w19<<19u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w27<<27u)|(w28<<28u)|(w30<<30u)|(w31<<31u);}
#define ZV 0x27f42515u
#define _TK _gl=bool_lfsr4(_gl);if(bool_eq4_1(_gl))_gh=bool_inc5(_gh);
#define K1(F,K) if(!(f##F)){_h=1u;_w=w0^(u32)(K);}
#define K2(a,b,k) K1(a,k)K1(b,((u32)(k))^ZV)
#define _S1 s0
#define _S2 _S1&s1
#define _S3 _S2&s2
#define _S4 _S3&s3
#define _S5 _S4&s4
#define _S6 _S5&s5
#define _S7 _S6&s6
#define _S8 _S7&s7
#define _S9 _S8&s8
#define _S10 _S9&s9
#define _S11 _S10&sA
#define _S12 _S11&sB
#define _S13 _S12&sC
#define _S14 _S13&sD
#define _S15 _S14&sE
#define _S16 _S15&sF
#define _F1 f0
#define _F2 _F1&f1
#define _F3 _F2&f2
#define _F4 _F3&f3
#define _F5 _F4&f4
#define _F6 _F5&f5
#define _F7 _F6&f6
#define _F8 _F7&f7
#define _F9 _F8&f8
#define _F10 _F9&f9
#define _F11 _F10&fA
#define _F12 _F11&fB
#define _F13 _F12&fC
#define _F14 _F13&fD
#define _F15 _F14&fE
#define _F16 _F15&fF
#define _F17 _F16&fG
#define _F18 _F17&fH
#define _F19 _F18&fI
#define _F20 _F19&fJ
#define _F21 _F20&fK
#define _F22 _F21&fL
#define _F23 _F22&fM
#define _F24 _F23&fN
#define _F25 _F24&fO
#define _F26 _F25&fP
#define _F27 _F26&fQ
#define _F28 _F27&fR
#define _F29 _F28&fS
#define _F30 _F29&fT
#define _F31 _F30&fU
#define _F32 _F31&fV
#define _BK(N) if(!(_S##N)){_TK u32
#define _BF(N) if(!_h&&!(_F##N)){
#define _P1(k0) K2(0,1,k0)
#define _P2(k0,k1) _P1(k0)K2(2,3,k1)
#define _P3(k0,k1,k2) _P2(k0,k1)K2(4,5,k2)
#define _P4(k0,k1,k2,k3) _P3(k0,k1,k2)K2(6,7,k3)
#define _P5(k0,k1,k2,k3,k4) _P4(k0,k1,k2,k3)K2(8,9,k4)
#define _P6(k0,k1,k2,k3,k4,k5) _P5(k0,k1,k2,k3,k4)K2(A,B,k5)
#define _P7(k0,k1,k2,k3,k4,k5,k6) _P6(k0,k1,k2,k3,k4,k5)K2(C,D,k6)
#define _P8(k0,k1,k2,k3,k4,k5,k6,k7) _P7(k0,k1,k2,k3,k4,k5,k6)K2(E,F,k7)
#define _P9(k0,k1,k2,k3,k4,k5,k6,k7,k8) _P8(k0,k1,k2,k3,k4,k5,k6,k7)K2(G,H,k8)
#define _P10(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9) _P9(k0,k1,k2,k3,k4,k5,k6,k7,k8)K2(I,J,k9)
#define _P11(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10) _P10(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9)K2(K,L,k10)
#define _P12(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11) _P11(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10)K2(M,N,k11)
#define _P13(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12) _P12(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11)K2(O,P,k12)
#define _P14(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13) _P13(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12)K2(Q,R,k13)
#define _P15(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14) _P14(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13)K2(S,T,k14)
#define _P16(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14,k15) _P15(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14)K2(U,V,k15)
LOCAL_NOINLINE void r47v7_mlin_pb0(u32 R,u32 w0){u32 _gl=g_p2_cv_s2v_lo,_gh=0u,_h=0u,_w=0u,pm=w0&R,qm=(~w0)&R,um=w0&(~R),vm=(~w0)&(~R);u32 rA=(R>>10u)&1u,rD=(R>>13u)&1u,m=(R>>18u)&1u,c=(R>>20u)&1u,S=(R>>21u)&1u,T=(R>>22u)&1u,N=(R>>23u)&1u,X=(R>>24u)&1u,d=(R>>25u)&1u,j=(R>>26u)&1u,C=(R>>29u)&1u;u32 RA=rA^1u,RD=rD^1u,k=m^1u,e=c^1u,b=S^1u,a=T^1u,O=N^1u,G=X^1u,E=d^1u,M=j^1u,RT=C^1u;
u32 pA=(pm>>10u)&1u,qA=(qm>>10u)&1u,pB=(pm>>11u)&1u,qB=(qm>>11u)&1u,uB=(um>>11u)&1u,vB=(vm>>11u)&1u,pC=(pm>>12u)&1u,qC=(qm>>12u)&1u,uC=(um>>12u)&1u,vC=(vm>>12u)&1u,pD=(pm>>13u)&1u,qD=(qm>>13u)&1u,uD=(um>>13u)&1u,vD=(vm>>13u)&1u,pE=(pm>>14u)&1u,qE=(qm>>14u)&1u,uE=(um>>14u)&1u,vE=(vm>>14u)&1u,pF=(pm>>15u)&1u,qF=(qm>>15u)&1u,uF=(um>>15u)&1u,vF=(vm>>15u)&1u,pG=(pm>>16u)&1u,qG=(qm>>16u)&1u,uG=(um>>16u)&1u,vG=(vm>>16u)&1u,pH=(pm>>17u)&1u,qH=(qm>>17u)&1u,uH=(um>>17u)&1u,vH=(vm>>17u)&1u,pI=(pm>>18u)&1u,qI=(qm>>18u)&1u,uI=(um>>18u)&1u,vI=(vm>>18u)&1u,I=(pm>>19u)&1u,L=(qm>>19u)&1u,h=(um>>19u)&1u,i=(vm>>19u)&1u,pK=(pm>>20u)&1u,qK=(qm>>20u)&1u,uK=(um>>20u)&1u,vK=(vm>>20u)&1u,pL=(pm>>21u)&1u,qL=(qm>>21u)&1u,uL=(um>>21u)&1u,vL=(vm>>21u)&1u,pM=(pm>>22u)&1u,qM=(qm>>22u)&1u,uM=(um>>22u)&1u,vM=(vm>>22u)&1u,pN=(pm>>23u)&1u,qN=(qm>>23u)&1u,uN=(um>>23u)&1u,vN=(vm>>23u)&1u,pO=(pm>>24u)&1u,qO=(qm>>24u)&1u,uO=(um>>24u)&1u,vO=(vm>>24u)&1u,pP=(pm>>25u)&1u,qP=(qm>>25u)&1u,uP=(um>>25u)&1u,vP=(vm>>25u)&1u,pQ=(pm>>26u)&1u,qQ=(qm>>26u)&1u,uQ=(um>>26u)&1u,vQ=(vm>>26u)&1u,B=(pm>>27u)&1u,A=(qm>>27u)&1u,D=(um>>27u)&1u,F=(vm>>27u)&1u,n=(pm>>28u)&1u,qS=(qm>>28u)&1u,uS=(um>>28u)&1u,vS=(vm>>28u)&1u,t=(pm>>30u)&1u,x=(qm>>30u)&1u,uU=(um>>30u)&1u,vU=(vm>>30u)&1u;
u32 PA=pA^1u,QA=qA^1u,PB=pB^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=pC^1u,QC=qC^1u,UC=uC^1u,VC=vC^1u,PD=pD^1u,QD=qD^1u,UD=uD^1u,y=vD^1u,PG=pG^1u,QG=qG^1u,UG=uG^1u,VG=vG^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,PI=pI^1u,QI=qI^1u,UI=uI^1u,VI=vI^1u,PJ=I^1u,QJ=L^1u,PK=pK^1u,QK=qK^1u,UK=uK^1u,VK=vK^1u,PL=pL^1u,QL=qL^1u,UL=uL^1u,VL=vL^1u,PM=pM^1u,QM=qM^1u,UM=uM^1u,VM=vM^1u,PN=pN^1u,QN=qN^1u,UN=uN^1u,VN=vN^1u,PO=pO^1u,QO=qO^1u,UO=uO^1u,VO=vO^1u,PP=pP^1u,QP=qP^1u,UP=uP^1u,VP=vP^1u,PQ=pQ^1u,QQ=qQ^1u,UQ=uQ^1u,VQ=vQ^1u,PR=B^1u,QR=A^1u,UR=D^1u,VR=F^1u,PS=n^1u,QS=qS^1u,US=uS^1u,VS=vS^1u,PU=t^1u,QU=x^1u,UU=uU^1u,VU=vU^1u;u32 Z0=qA|RT,Z1=pA|RT,Z2=qN|qO,Z3=uQ|vP,Z4=uN|uO,Z5=uP|vQ,Z6=uP|uQ,Z7=pN|pO,Z8=vP|vQ,Z9=pL|pM,ZA=qL|qM,ZB=uL|uM,ZC=vL|vM,ZD=vN|vO,ZE=pM|qL,ZF=pL|qM,ZG=pB|pC,ZH=pO|qN,ZI=pB|qC,ZJ=pD|qA,ZK=pN|qO,ZL=pP|pQ,ZM=qA|qD,ZN=uL|vM,ZO=pQ|qP,ZP=qB|qC,ZQ=uI|vK,ZR=uM|vL,ZS=qP|qQ,ZT=pA|pD,ZU=pA|qD,ZW=pI|pK;
u32 ZX=pC|qB,ZY=pP|qQ,ZZ=qI|qK,Za=uN|vO,Zb=uK|vI,Zc=uO|vN,Zd=uS|vU,Ze=pK|qI,Zf=vI|vK,Zg=uI|uK,Zh=pI|qK,Zi=uS|uU,Zj=uU|vS,Zk=vS|vU,Zl=pG|qH,Zm=qD|Z1,Zn=pD|Z1,Zo=qG|qH,Zp=qD|Z0,Zq=vG|vH,Zr=pH|qG,Zs=pD|Z0,Zt=uG|uH,Zu=uH|vG,Zv=uG|vH,Zw=pG|pH,Zx=pA|vD,Zy=uU|RT,Zz=vB|RA,Y0=uB|RA,Y1=QA|RT,Y2=pA|uD;u32 Y3=qA|uD,Y4=qA|vD,Y5=uD|Z0,Y6=vU|RT,Y7=PA|RT,Y8=qP|PQ,Y9=uQ|QP,YA=vD|Z0,YB=C|ZJ,YC=pP|QQ,YD=vQ|PP,YE=C|ZM,YF=pN|QO,YG=qN|PO,YH=uO|QN,YI=vO|PN,YJ=pO|VN,YK=uD|Z1,YL=vN|UO,YM=C|ZU,YN=Z2|ZE,YO=Z6|ZC,YP=Z8|ZB,YQ=Z9|ZL,YR=ZA|ZS,YS=pP|PQ,YT=qM|VL,YU=qO|UN,YV=qP|QQ,YW=uN|VO,YX=uQ|PP,YY=D|Zj;u32 YZ=vL|UM,Ya=vQ|QP,Yb=Z3|ZB,Yc=Z4|ZN,Yd=Z7|ZF,Ye=pM|UL,Yf=uL|VM,Yg=D|Zd,Yh=vD|Z1,Yi=C|ZT,Yj=Z2|ZF,Yk=Z7|ZE,Yl=ZD|ZR,Ym=pB|QC,Yn=n|ZG,Yo=uC|QB,Yp=Z5|ZC,Yq=Z9|ZY,Yr=qK|vI,Ys=qK|UI,Yt=uI|UK,Yu=F|Zk,Yv=ZA|ZO,Yw=ZE|ZH,Yx=ZF|ZH,Yy=pI|uK,Yz=pI|PK,W0=pK|uI,W1=pK|VI,W2=pL|QM,W3=qB|PC,W4=qI|vK;
u32 W5=qI|QK,W6=uK|QI,W7=uM|PL,W8=vC|PB,W9=vI|VK,WA=vK|PI,WB=Z4|ZR,WC=ZF|ZK,WD=pA|QD,WE=pB|PC,WF=qL|PM,WG=uC|Zz,WH=uD|QA,WI=D|Zi,WJ=vC|QB,WK=vM|QL,WL=F|Zd,WM=F|Zj,WN=ZD|ZN,WO=ZE|ZK,WP=ZR|Za,WQ=B|n,WR=qA|PD,WS=qS|QU,WT=qS|Zy,WU=uC|Y0,WV=vD|PA,WW=vU|QS,WX=ZN|Zc,WY=pA|PD,WZ=qB|QC,Wa=qK|uI;u32 Wb=qK|VI,Wc=qQ|UP,Wd=uC|PB,We=uP|VQ,Wf=vC|Y0,Wg=vD|QA,Wh=vI|UK,Wi=F|Zi,Wj=ZN|Za,Wk=pK|vI,Wl=pK|UI,Wm=pL|PM,Wn=pM|VL,Wo=pN|PO,Wp=t|qS,Wq=qA|QD,Wr=qL|QM,Ws=qM|UL,Wt=uD|PA,Wu=uI|VK,Wv=uL|UM,Ww=uM|QL,Wx=uO|PN,Wy=uU|PS,Wz=vC|Zz,J0=vL|VM,J1=vM|PL,J2=pI|QK,J3=n|A,J4=qI|uK,J5=qN|QO,J6=uK|PI;u32 J7=D|Zk,J8=uU|QS,J9=vO|QN,JA=RD|ZX,JB=ZR|Zc,JC=pQ|VP,JD=qS|PU,JE=qS|Y6,JF=uD|Y7,JG=vP|UQ,JH=QD|Z0,JI=RD|ZI,JJ=RD|ZP,JK=ZB|Zg,JL=ZC|Zf,JM=qQ|VP,JN=vP|VQ,JO=Z3|ZA,JP=Z5|Z9,JQ=Z6|Z9,JR=Z8|ZA,JS=ZB|ZO,JT=ZC|Zb,JU=pI|vK,JV=qG|QH,JW=qI|PK,JX=qO|VN,JY=qS|x,JZ=vH|QG,Ja=vK|QI,Jb=vN|VO,Jc=vU|PS;
u32 Jd=RD|ZG,Je=ZC|ZQ,Jf=ZX|Zl,Jg=pG|QH,Jh=pO|UN,Ji=uN|UO,Jj=vD|Y1,Jk=vD|Y7,Jl=vH|PG,Jm=PD|Z0,Jn=PD|Z1,Jo=m|Zq,Jp=C|Zx,Jq=k|Zr,Jr=ZA|ZH,Js=ZP|Zl,Jt=pQ|UP,Ju=n|QU,Jv=qG|PH,Jw=uD|Y1,Jx=uH|QG,Jy=uP|UQ,Jz=QD|Z1,D0=M|ZI,D1=Z9|ZH,D2=ZG|Zo,D3=ZL|ZZ,D4=ZO|ZW,D5=ZX|Zo,D6=pG|PH,D7=n|Zy,D8=uH|PG;u32 D9=vS|C,DA=c|Zt,DB=Z2|ZA,DC=Z4|Z8,DD=Z4|ZB,DE=Z6|ZD,DF=Z9|ZK,DG=ZA|ZK,DH=ZG|Zl,DI=ZS|ZW,DJ=ZX|Zw,DK=n|Y6,DL=qH|UG,DM=uG|VH,DN=m|Zu,DO=e|ZI,DP=Z3|Z4,DQ=Z3|ZD,DR=Z5|ZD,DS=Z7|Z9,DT=Z8|ZD,DU=ZB|ZS,DV=ZC|ZL,DW=ZP|Zw;
if(!pE){if(!pF){if(!I){if(!B){{u32 s0=t|Zw|Yn,s1=qC|UB|RA|Zr|WT,s2=T|e|D7|DW,s3=X|b|JE|D2;_BK(4)f0=s0|Z7|ZT|ZW|YQ,f1=s0|Z2|ZZ|YE|YR,f2=s1|pD|ZS|Ze|Y1|Yk,f3=s2|ZK|ZO|Zp|J0|J2,f4=s3|ZL|Ze|Zp|J1|Jb;_BF(5)_P1(0x0)K1(2,0xf6251c37)K1(3,0x63103f50)K1(4,0x3007269f)}}}}if(!A){{u32 s0=n|x|d|G|ZP|Zo,s1=rD|Zr|WE|DK,s2=j|e|ZP|Zr|Wy,s3=d|b|WT|DW;_BK(4)f0=s0|ZF|ZJ|ZZ|YG|Wc,f1=s0|ZE|ZW|YF|YM|JC,f2=s2|Zn|We|JW|DD,f3=s2|ZC|ZD|ZM|J2|JG,f4=s1|y|Z1|ZO|ZZ|Yk,f5=s3|Za|Zh|Zm|W7|Wc;_BF(6)_P2(0x4ed71e41,0xcbe51bb9)K1(4,0xaa35009f)K1(5,0x7ed038de)}}}}if(!D){{u32 s0=VC|E|Zi|Zl|Zz,s1=rD|b|Zk|Zo|WU,s2=rD|G|Zj|Zr|W8;_BK(3)f0=s0|pD|Ze|Y7|YX|Yj,f1=s0|qD|QA|Zh|Ya|Yk,f2=s1|UD|Z8|ZW|Zc|Y7|WK,f3=s1|QA|y|Z6|ZZ|Za|W7,f4=s2|y|Z1|ZW|YF|JQ,f5=s2|qA|UD|ZZ|YG|JR;_BF(6)_P3(0x5dc60315,0x89233b54,0x4f0101fc)}}}{u32 s0=N|a|M|Zd|DJ,s1=QU|US|M|ZP|Zo;_BK(2)f0=s0|Ze|Zs|YJ|YS|W2,f1=s0|ZU|Zh|YU|YV|WF,f2=s1|ZT|Ze|Y8|DS,f3=s1|Zh|YC|YE|DB;_BF(4)_P2(0x18440ff0,0xda071bcf)}}}}if(!F){{u32 s0=uS|VU|e|DH,s1=UC|G|Zd|Zr|Y0,s2=PB|VC|b|Zi|Zo,s3=rD|E|Zk|Zl|Yo;_BK(4)f0=s0|Z4|Zn|YP|Yz,f1=s0|ZD|ZM|YO|W5,f2=s1|pD|Zh|Y1|YF|JP,f3=s1|qD|PA|Ze|YG|JO,f4=s2|Z3|Zc|Zh|Zp|WK,f5=s2|Z5|ZT|Za|Ze|W7,f6=s3|y|Z0|ZZ|YD|Yj,f7=s3|pA|UD|ZW|Y9|Yk;_BF(8)_P4(0x11e20076,0x13111d54,0xd53327fc,0x1d61fbd)}}}{u32 s0=m|O|ZP|Zj|Jx,s1=uS|QU|C|a|Js,s2=US|O|ZX|Zr|Y6;_BK(3)f0=s0|Z3|ZE|Zm|Wl|Wx,f1=s0|Z5|ZF|ZJ|Wb|J9,f2=s1|Z3|Zc|Ze|Yi|Wm,f3=s2|Z8|ZE|Zh|Zm|J9;_BF(4)_P1(0x4527383e)K1(2,0x55061a33)K1(3,0xb0b12b19)}}}}if(B){{u32 s0=d|Zj|Zr|DO;_BK(1)f0=s0|Zp|Yc|J2|JM,f1=s0|ZT|Yl|JW|Jt;_BF(2)_P1(0xc5b135b1)}}}}else if(A){{u32 s0=X|e|Zk|Jf,s1=T|b|ZI|Zi|Zr;_BK(2)f0=s0|Zm|YL|JS|JW,f1=s0|ZC|ZJ|ZY|YW|J2,f2=s1|QL|UM|Z7|ZL|Zh|Zm,f3=s1|PL|VM|Z2|ZJ|ZS|Ze;_BF(4)_P2(0x8b662bf0,0xd871323f)}}}}else if(D){{u32 s0=G|JD|DJ;_BK(1)f0=s0|ZU|Ze|YG|JP,f1=s0|Zh|YB|YF|JO;_BF(2)_P1(0x9a842b86)}}}}else if(F){{u32 s0=E|ZI|Zo|WS;_BK(1)f0=s0|ZM|Zh|YX|Yd,f1=s0|Ze|YN|Ya|Yi;_BF(2)_P1(0xd45335c7)}}}}}if(!L){if(!B){{u32 s0=PG|UH|ZI|Wp,s1=j|G|ZG|Zr|JY,s2=d|e|J8|D2,s3=j|b|Zl|Zy|Yn;_BK(4)f0=s0|ZM|Yk|DI,f1=s0|Yi|Yj|D3,f2=s1|ZA|ZU|Zh|YF|We,f3=s1|Z9|Ze|YB|YG|JG,f4=s2|Zp|Yl|Yz|Wc,f5=s2|ZT|Yc|W5|JC,f6=s3|ZZ|Zc|Zs|We|Ww;_BF(7)_P3(0x962a3704,0xd37922c3,0x564b273b)K1(6,0xe37e045c)}}}}if(!A){{u32 s0=j|E|Wp|Js,s1=X|e|WW|DW,s2=T|b|Wy|D2,s3=n|PU|N|b|ZI|Zw;_BK(4)f0=s0|PP|UQ|ZM|Ze|YN,f1=s0|QP|VQ|Zh|Yd|Yi,f2=s1|Zm|YW|W5|DV,f3=s1|ZJ|YL|Yz|DU,f4=s2|PL|VM|Z2|Zm|D4,f5=s2|QL|UM|Z7|ZJ|ZY|ZZ,f6=s3|ZL|ZM|ZW|YU|W7,f7=s3|ZS|ZZ|YJ|Yi|WK;_BF(8)_P4(0x9dae3c82,0x189c397a,0x4b8b20b5,0x89c8348a)}}}}if(!D){{u32 s0=rD|M|Zd|Zw|W8,s1=S|O|Zd|Zl|DO,s2=N|a|G|ZX|Zj|Zr;_BK(3)f0=s0|UD|Z1|Z7|ZA|Zh|YC,f1=s0|qA|y|Z2|Z9|Ze|Y8,f2=s1|Z8|Zp|YI|Ye|Yz,f3=s1|Z6|ZT|YH|YT|W5,f4=s2|QO|VN|Z5|ZZ|Zp|WF,f5=s2|PO|UN|Z3|ZT|ZW|W2;_BF(6)_P3(0x9c78233f,0x982a34fc,0xcb3d2d33)}}}{u32 s0=PU|VS|G|Js;_BK(1)f0=s0|ZU|ZZ|YF|JR,f1=s0|ZW|YB|YG|JQ;_BF(2)_P1(0x97e390c)}}}}if(!F){{u32 s0=UC|M|Zj|Zw|Y0,s1=m|O|ZX|Zi|Jv,s2=N|a|E|ZI|Zk|Zl,s3=QU|VS|E|ZG|Zr;_BK(4)f0=s0|qD|Z7|ZA|ZW|Y1|YS,f1=s0|pD|PA|Z2|Z9|ZZ|YV,f2=s1|Zs|Wl|Wx|JP,f3=s1|ZU|Wb|J9|JO,f4=s2|ZW|Zm|YU|YX|Wr,f5=s2|ZJ|ZZ|YJ|Ya|Wm,f6=s3|ZM|ZW|Y9|YN,f7=s3|ZZ|YD|Yd|Yi;_BF(8)_P4(0xc0683f97,0xd30d0f3a,0x85ea3372,0x47a9274d)}}}}if(B){{u32 s0=t|US|ZI|Zl;_BK(1)f0=s0|Z2|ZT|Zh|Yv,f1=s0|Z7|Ze|YE|Yq;_BF(2)_P1(0x93fa128a)}}}}else if(A){{u32 s0=j|e|Zi|D5;_BK(1)f0=s0|ZC|ZD|Zn|W5|JN,f1=s0|ZM|Yz|Jy|DD;_BF(2)_P1(0x581f0933)}}}}else if(D){{u32 s0=M|ZX|Zr|Ju;_BK(1)f0=s0|ZT|ZZ|YS|DB,f1=s0|ZW|YE|YV|DS;_BF(2)_P1(0x49fd0945)}}}}else if(F){{u32 s0=O|ZP|Zo|DK;_BK(1)f0=s0|Z5|ZF|ZW|Zm|Wx;_BF(1)K1(0,0x234b3993)}}}}}if(!h){{u32 s0=ZX|YY|D8,s1=t|N|ZI|J3|Jq,s2=A|c|ZX|WS|Jl,s3=X|E|ZI|Yu|JZ;_BK(4)f0=s0|Z8|Zg|Zm|Wj,f1=s0|Z6|ZJ|Zf|JB,f2=s1|ZC|ZT|ZY|YU|J6,f3=s1|YE|YJ|JS|Ja,f4=s2|ZL|ZU|Yt|WC,f5=s2|ZS|YB|Yw|W9,f6=s3|ZB|Zf|Zp|Y9|Jb,f7=s3|ZC|ZT|Zg|YD|Ji;_BF(8)_P4(0x48be2b1a,0xd991324,0x595c2b6c,0x669355b)}}}{u32 s0=X|M|ZP|J7|Jv,s1=d|M|ZG|WM|Jg,s2=UR|ZX|Wy|Jg,s3=T|M|ZP|WL|Jq;_BK(4)f0=s0|ZB|ZQ|Zp|YC|Ji,f1=s0|ZT|Y8|JT|Jb,f2=s1|PQ|UP|Zb|Zm|WX,f3=s1|QQ|VP|ZJ|ZQ|WP,f4=s2|ZQ|Zc|Zs|Yb,f5=s2|ZU|Za|Zb|Yp,f6=s3|Z2|Zs|YC|YZ|W6,f7=s3|Z7|ZU|Y8|Yf|WA;_BF(8)_P4(0xded3edd,0x433a209c,0x4d6e0e94,0x15dd1cd4)}}}{u32 s0=D|US|k|Y6|DW;_BK(1)f0=s0|Z3|Zm|WA|WX;_BF(1)K1(0,0xbd28383d)}}}}if(!i){if(!B){{u32 s0=PU|S|Yn|Jq;_BK(1)f0=s0|Z7|ZM|ZY|YT|J6,f1=s0|Z2|ZO|Ye|Yi|Ja;_BF(2)_P1(0x845127ae)}}}}if(!A){{u32 s0=c|ZP|Jg|Ju;_BK(1)f0=s0|ZJ|ZK|YR|Yt,f1=s0|ZH|YM|YQ|W9;_BF(2)_P1(0xcf761c68)}}}}if(!D){{u32 s0=ZP|Zi|D6,s1=X|M|ZX|Zd|Jx,s2=T|k|E|Zk|D2;_BK(3)f0=s0|Za|Zg|Zs|YO,f1=s0|ZU|Zc|Zf|YP,f2=s1|ZQ|ZR|Zn|Y8|Ji,f3=s1|ZM|ZN|Zb|YC|Jb,f4=s2|Z7|Zm|YD|Wv|J6,f5=s2|Z2|ZJ|Y9|J0|Ja;_BF(6)_P3(0xde941c1e,0x9bc709d9,0x88732056)}}}}if(!F){{u32 s0=d|Zi|Jl|D0,s1=X|E|ZG|Zd|JV,s2=c|k|b|Zd|D2,s3=T|k|G|Zj|DW;_BK(4)f0=s0|QQ|VP|Zc|Zs|JT,f1=s0|PQ|UP|ZB|ZQ|ZU|Za,f2=s1|ZR|Zf|Zn|YD|Jb,f3=s1|ZM|ZN|Zg|Y9|Ji,f4=s2|PI|UK|Zp|WK|DP,f5=s2|QI|VK|ZT|W7|DR,f6=s3|Z6|Zp|YG|Yf|Ja,f7=s3|Z8|ZT|YF|YZ|J6;_BF(8)_P4(0xd5101798,0x9043025f,0x95b327d8,0xc6a43e17)}}}}if(D){{u32 s0=ZP|J8|Jl,s1=k|Jf|DK;_BK(2)f0=s0|Z5|ZQ|Zm|JB,f1=s0|Z3|ZJ|Zb|Wj,f2=s1|Z6|Zm|WP|J6;_BF(3)_P1(0xdb443990)K1(2,0x2ed22ab7)}}}}}if(I){{u32 s0=t|D|ZG|Zr|D9,s1=qC|UB|RA|Zw|WI,s2=rD|Zw|Yu|WE,s3=c|a|ZP|Zr|YY;_BK(4)f0=s1|qD|Z8|Y7|WX|JU,f1=s1|pD|QA|Z6|WP|J4,f2=s2|UD|Z0|Z3|Yy|WX,f3=s2|pA|y|Z5|W4|WP,f4=s3|qI|UK|Zn|Wm|DQ,f5=s3|pI|VK|Z4|Z5|ZM|Wr,f6=s0|Za|YP|Yi|Yy;_BF(7)_P3(0xd9203919,0x853025b1,0x4c151a7e)K1(6,0x8f1003b)}}}{u32 s0=S|G|Yg|DH,s1=S|E|ZP|Zr|Wi,s2=A|T|ZP|Zo|WS,s3=A|N|WW|DJ;_BK(4)f0=s0|Z6|Zn|YF|Wn|JU,f1=s0|Z8|ZM|YG|Ws|J4,f2=s1|Z2|Zs|YD|YT|J4,f3=s1|Z7|ZU|Y9|Ye|JU,f4=s2|Z2|ZT|ZY|Wv|J4,f5=s2|Z7|ZO|YE|J0|JU,f6=s3|ZN|ZS|Zs|YU|J4,f7=s3|ZL|ZR|ZU|YJ|JU;_BF(8)_P4(0x1f0203b1,0x51d51df0,0x5df71a08,0x9fb40e37)}}}}else if(L){{u32 s0=S|M|YY|D2,s1=QR|N|Zk|Js;_BK(2)f0=s0|Z7|Zm|YC|Yy|Ws,f1=s0|Z2|ZJ|Y8|W4|Wn,f2=s1|ZR|ZY|Zs|YJ|W4,f3=s1|ZN|ZO|ZU|YU|Yy;_BF(4)_P2(0xcc7b2172,0xc4e1cbd)}}}}else if(h){{u32 s0=ZX|Zy|WQ|Jx,s1=B|ZP|WW|Jq;_BK(2)f0=s1|pK|QI|ZO|Zs|Yk,f1=s1|qK|PI|ZU|ZY|Yj,f2=s0|ZS|Zs|YN|Yr;_BF(3)_P1(0x922d1d13)K1(2,0x67bb0e34)}}}}else if(i){{u32 s0=B|ZP|WT|Jv,s1=PR|k|Zk|D5;_BK(2)f0=s1|qK|QI|ZL|Zs|Yj,f1=s1|pK|PI|ZS|ZU|Yk,f2=s0|Z2|Zm|YQ|Yr;_BF(3)_P1(0x1d70f99)K1(2,0xf1913930)}}}}}if(!qF){if(!I){if(!B){{u32 s0=X|O|ZP|Zr|Wp,s1=PB|UC|Zw|Wy,s2=N|b|Js|DK;_BK(3)f0=s0|PN|UO|ZU|Ze|Yv,f1=s0|QN|VO|Zh|YB|Yq,f2=s1|ZH|ZW|Zn|YR,f3=s1|ZK|ZM|ZZ|YQ,f4=s2|Zs|Ww|JX|D4;_BF(5)_P2(0x1365b8bf,0x46e092c5)K1(4,0x23629e20)}}}}if(!A){{u32 s0=d|O|JY|DH,s1=rD|Zw|WW|Wf,s2=j|b|Ju|DJ;_BK(3)f0=s0|ZE|ZM|Zh|YH|JM,f1=s0|ZF|Ze|YI|Yi|Jt,f2=s1|y|ZH|Zh|Y1|Yv,f3=s1|PA|UD|ZK|Ze|Yq,f4=s2|Z4|ZM|ZZ|W7|JN,f5=s2|ZD|ZW|Yi|WK|Jy;_BF(6)_P3(0x5db2a6fe,0x1af08e6d,0x49d4aef6)}}}}if(!D){{u32 s0=rD|O|Zi|Zw|Yo,s1=PG|UH|a|ZG|Zj,s2=m|E|ZP|Zd|JZ,s3=S|e|M|Zi|Jf;_BK(4)f0=s0|UD|Z1|Ze|YI|JO,f1=s0|qA|y|Zh|YH|JP,f2=s1|Zh|Zm|Wr|DE,f3=s1|ZJ|Ze|Wm|DC,f4=s2|Zs|YD|Ys|D1,f5=s2|ZU|Y9|W1|DG,f6=s3|Z7|Zp|YS|Ye|W5,f7=s3|Z2|ZT|YT|YV|Yz;_BF(8)_P4(0x5c64b943,0x4e72a288,0x18959ec0,0x5836ae80)}}}{u32 s0=X|a|Zk|Zr|D0,s1=VS|E|Zy|D5;_BK(2)f0=s0|ZW|Zp|Y8|YL|WF,f1=s0|ZT|ZZ|YC|YW|W2,f2=s1|ZW|Zs|YX|DF;_BF(3)_P1(0xb21b74f)K1(2,0xed038de7)}}}}if(!F){{u32 s0=t|US|b|ZI|Zo,s1=VC|O|Zk|Zw|Zz,s2=m|G|ZG|Zi|D8,s3=m|Zd|Jv|D0;_BK(4)f0=s0|Z4|Z5|ZM|Zh|W7,f1=s0|Ze|Yi|WK|DQ,f2=s1|qD|ZZ|Y1|YI|JR,f3=s1|pD|PA|ZW|YH|JQ,f4=s2|Z6|ZF|Zn|W1|Wo,f5=s2|Z8|ZE|ZM|Ys|J5,f6=s3|Zs|Y8|Wb|DF,f7=s3|ZU|YC|Wl|Jr;_BF(8)_P4(0x93d3b539,0x74a5eb,0x56428081,0x13119546)}}}{u32 s0=d|a|M|Zj|Jf,s1=VS|G|ZI|Zw|Y6;_BK(2)f0=s0|QQ|VP|Z4|ZZ|Zm|Wr,f1=s0|PQ|UP|ZD|ZJ|ZW|Wm,f2=s1|Z5|ZF|ZZ|Zn|J5;_BF(3)_P1(0x45f6a90e)K1(2,0xa3d493a6)}}}}if(A){{u32 s0=N|Zd|Zo|DO;_BK(1)f0=s0|Zn|YJ|Yz|DV,f1=s0|ZM|YU|W5|DU;_BF(2)_P1(0x9803934f)}}}}else if(D){{u32 s0=a|Wy|DH,s1=n|PU|O|ZI|Zr;_BK(2)f0=s0|Z4|Z5|ZW|Zs|WF,f1=s0|ZU|ZZ|W2|DQ,f2=s1|ZT|ZW|YH|JR,f3=s1|ZZ|YE|YI|JQ;_BF(4)_P2(0x4ba28706,0x89e19339)}}}}else if(F){{u32 s0=M|Zo|Zy|Yn;_BK(1)f0=s0|ZZ|Zm|Y8|WC;_BF(1)K1(0,0xe357a3ef)}}}}}if(!L){if(!B){{u32 s0=n|x|j|O|DW,s1=n|PU|rD|Zo|W3,s2=d|b|ZI|Zl|WS;_BK(3)f0=s0|Z9|ZT|ZZ|YI|JN,f1=s0|ZA|ZW|YE|YH|Jy,f2=s1|pA|UD|ZH|ZZ|YQ,f3=s1|qA|y|C|ZK|ZW|YR,f4=s2|ZD|ZT|Zh|Ww|JM,f5=s2|Z4|Ze|YE|J1|Jt;_BF(6)_P3(0xc01c9a7c,0x9faa35,0xd47a9274)}}}}if(!A){{u32 s0=n|VU|RT|Jf,s1=qC|VB|RA|Zo|WS,s2=T|Zl|Ju|DO,s3=N|e|ZG|Zr|Jc;_BK(4)f0=s1|qD|QA|ZH|Ze|Yq,f1=s1|pD|PA|C|ZK|Zh|Yv,f2=s2|Z2|ZJ|ZL|Yf|J2,f3=s2|Z7|ZS|YM|YZ|JW,f4=s3|Zn|YU|J2|JS,f5=s3|ZC|ZM|ZY|YJ|JW,f6=s0|Zm|Yw|D4;_BF(7)_P3(0x5c8fb69d,0xc9ba95fa,0xbf981c5)K1(6,0xaaaaaaaa)}}}{u32 s0=X|b|ZX|Zr|JD;_BK(1)f0=s0|ZJ|ZO|Ze|YW|WK,f1=s0|ZY|Zh|YL|YM|W7;_BF(2)_P1(0x9aad8c35)}}}}if(!D){{u32 s0=a|ZI|Zi|Zw,s1=t|uS|C|e|DJ,s2=qC|VB|RA|e|Zj|Zr,s3=m|E|ZX|Zk|JV;_BK(4)f0=s0|Zh|Zs|W2|DT,f1=s0|Z4|Z6|ZU|Ze|WF,f2=s2|qD|Zc|Y1|Yb|JW,f3=s2|pD|PA|Za|Yp|J2,f4=s3|Zm|Y9|Ys|Yw,f5=s3|ZJ|YD|W1|WC,f6=s1|Z3|YB|W5|Wj;_BF(7)_P3(0xd858958c,0x4d6db6eb,0x8ebfa9c4)K1(6,0x9cbc8fc9)}}}{u32 s0=S|e|G|Zk|D5,s1=PU|US|O|D2;_BK(2)f0=s0|Z5|Zs|YF|YT|JW,f1=s0|Z3|ZU|YG|Ye|J2,f2=s1|ZT|Zh|YI|JP,f3=s1|Ze|YE|YH|JO;_BF(4)_P2(0x8b4f8c43,0x1a1b81b3)}}}}if(!F){{u32 s0=rD|e|Zd|Zr|W3,s1=m|M|ZG|Zk|Jx,s2=m|G|ZI|Zj|D6,s3=S|E|Zj|Zw|DO;_BK(4)f0=s0|UD|Z1|Zc|YP|W5,f1=s0|qA|y|Za|YO|Yz,f2=s1|Zm|YC|WO|Wb,f3=s1|ZJ|Y8|Yx|Wl,f4=s2|Zp|W1|Wo|JR,f5=s2|ZT|Ys|J5|JQ,f6=s3|Z2|Zn|YX|Wn|J2,f7=s3|Z7|ZM|Ya|Ws|JW;_BF(8)_P4(0x117daa43,0x853ba242,0xc068b785,0xc5989202)}}}{u32 s0=X|a|E|Zd|D5,s1=US|Zr|Zy|D0;_BK(2)f0=s0|Ze|Zn|Y9|YW|Wm,f1=s0|ZM|Zh|YD|YL|Wr,f2=s1|Ze|Zm|YS|Yw;_BF(3)_P1(0x968f8bcd)K1(2,0x70adb165)}}}}if(B){{u32 s0=PB|VC|Zi|Zl;_BK(1)f0=s0|ZK|Zh|Zn|Yq,f1=s0|ZH|ZM|Ze|Yv;_BF(2)_P1(0xd51a804f)}}}}else if(A){{u32 s0=rD|Zk|Zl|WU;_BK(1)f0=s0|y|ZK|ZW|Y1|YQ,f1=s0|PA|UD|ZH|ZZ|YR;_BF(2)_P1(0x890a9ce7)}}}}else if(D){{u32 s0=E|ZP|Zr|WT;_BK(1)f0=s0|Zh|Zs|Y9|Jr;_BF(1)K1(0,0x7ef99f6d)}}}}else if(F){{u32 s0=t|b|Zr|Yn,s1=G|JE|DH;_BK(2)f0=s0|ZM|ZW|WK|DT,f1=s0|Z4|Z6|ZZ|Yi|W7,f2=s1|Z8|ZE|Ze|Zn|Wo;_BF(3)_P1(0x29a7b3)K1(2,0x302e812c)}}}}}if(!h){if(!B){{u32 s0=n|t|T|ZX|D6,s1=d|k|ZI|Zo|JY,s2=c|ZI|D6|D7;_BK(3)f0=s0|ZH|ZQ|ZS|ZT|YZ,f1=s0|ZK|ZL|Zb|YE|Yf,f2=s1|ZM|WA|WN|JC,f3=s1|Yi|W6|WB|Wc,f4=s2|ZY|Zp|Yj|Yt;_BF(5)_P2(0x6cc8992,0x502bb5da)K1(4,0x65dcb6c2)}}}}if(!A){{u32 s0=X|k|Wp|DJ,s1=S|ZP|J8|JZ,s2=S|k|D5|DK;_BK(3)f0=s0|ZU|YW|W6|DU,f1=s0|YB|YL|WA|DV,f2=s1|ZK|ZO|ZQ|Zs|Ws,f3=s1|ZH|ZU|ZY|Zb|Wn,f4=s2|ZH|ZS|Zs|Ws|J6;_BF(5)_P2(0x1efcab9b,0xdb6d9e23)K1(4,0x2efb8d04)}}}}if(!D){{u32 s0=UC|Zk|Zz|Jq,s1=N|G|ZI|Zi|Jx,s2=N|M|ZG|Zd|D6;_BK(3)f0=s0|qD|Z4|Y1|Yb|Ja,f1=s0|pD|PA|ZD|Yp|J6,f2=s1|QO|UN|Z5|ZR|Zb|Zn,f3=s1|PO|VN|Z3|ZM|ZN|ZQ,f4=s2|Zs|YV|JL|Jh,f5=s2|ZU|YS|JK|JX;_BF(6)_P3(0xdedb6cf,0x5bdb93a5,0x1e888662)}}}}if(!F){{u32 s0=rD|Zi|WJ|Jq,s1=N|E|ZX|Zd|Jl,s2=uS|QU|C|ZI|Jg;_BK(3)f0=s0|UD|Z1|Z4|YP|W6,f1=s0|qA|y|ZD|YO|WA,f2=s1|Zs|YX|JX|Je,f3=s1|ZB|ZU|Zb|Ya|Jh,f4=s2|Z5|Zf|Yi|WB;_BF(5)_P2(0x51fdaa67,0x150c8de4)K1(4,0x53ca93a1)}}}}if(B){{u32 s0=c|k|Zd|DH;_BK(1)f0=s0|PI|UK|Z2|Zn|Yq,f1=s0|QI|VK|Z7|ZM|Yv;_BF(2)_P1(0x959a806b)}}}}else if(A){{u32 s0=S|ZP|Zi|Jv;_BK(1)f0=s0|ZH|ZS|Zg|Zm|Ye,f1=s0|ZJ|ZK|ZL|Zf|YT;_BF(2)_P1(0xdebdbbad)}}}}else if(F){{u32 s0=PU|k|Zw|Yn;_BK(1)f0=s0|ZD|ZT|Yb|J6,f1=s0|Z4|YE|Yp|Ja;_BF(2)_P1(0x8478801d)}}}}}if(!i){if(!B){{u32 s0=T|ZP|Wp|D8,s1=c|ZG|WT|D8,s2=c|k|ZI|Zw|Jc;_BK(3)f0=s0|ZH|ZL|ZM|ZQ|Wv,f1=s0|ZK|ZS|Zb|Yi|J0,f2=s2|PI|VK|Z7|Zn|YR,f3=s2|QI|UK|Z2|ZM|YQ,f4=s1|Z2|Zn|Yt|Yv;_BF(5)_P2(0x90e6be96,0x66092e1)K1(4,0xf3f681c6)}}}}if(!A){{u32 s0=n|x|j|ZX|Jq,s1=S|ZX|Wy|JV;_BK(2)f0=s0|Z4|ZC|ZT|JG|Ja,f1=s0|ZB|ZD|YE|We|J6,f2=s1|ZK|ZQ|ZY|Zm|YT,f3=s1|ZH|ZJ|ZO|Zb|Ye;_BF(4)_P2(0xcd858958,0x4d47a927)}}}}if(!D){{u32 s0=N|Zk|D0|D8,s1=N|G|ZG|Zj|Jv;_BK(2)f0=s0|ZN|Zf|Zm|YS|Jh,f1=s0|ZJ|ZR|Zg|YV|JX,f2=s1|QO|UN|Zb|Zp|Yb,f3=s1|PO|VN|ZQ|ZT|Yp;_BF(4)_P2(0x88a2b166,0xcdf1a4a1)}}}}if(!F){{u32 s0=QU|ZG|Jl|D9,s1=N|E|ZP|Zk|Jg,s2=T|O|ZG|Zi|Jq,s3=PU|US|k|ZI|Zl;_BK(4)f0=s1|ZN|ZQ|Zm|Ya|JX,f1=s1|ZJ|ZR|Zb|YX|Jh,f2=s2|Z3|Zs|YH|YZ|WA,f3=s2|Z5|ZU|YI|Yf|W6,f4=s3|Z4|ZT|YO|WA,f5=s3|ZD|YE|YP|W6,f6=s0|Z4|Zf|YE|Yb;_BF(7)_P3(0x8326bae0,0xd5c186a8,0x17829297)K1(6,0xc5e0a4a5)}}}}if(A){{u32 s0=S|ZX|Zj|Jx;_BK(1)f0=s0|ZH|ZL|Zg|Zs|Wn,f1=s0|ZK|ZS|ZU|Zf|Ws;_BF(2)_P1(0x48978ca9)}}}}}if(I){{u32 s0=S|O|ZP|Zo|J7,s1=A|X|ZI|Zr|Jc,s2=B|d|Wy|Jf,s3=QR|j|Zj|DH;_BK(4)f0=s0|Z3|Zm|YI|W4|Ws,f1=s0|Z5|ZJ|YH|Yy|Wn,f2=s1|ZR|ZY|Zp|YW|Yy,f3=s1|ZN|ZO|ZT|YL|W4,f4=s2|ZC|ZD|Zm|W4|Jt,f5=s2|ZJ|Yy|JM|DD,f6=s3|Zs|Yl|Yy|JG,f7=s3|ZU|Yc|W4|We;_BF(8)_P4(0xc67bb0e,0x8cd1b688,0xc206a8c9,0xcc5286c1)}}}}else if(L){{u32 s0=B|c|ZX|Zr|Wp,s1=F|vS|VU|D5,s2=B|T|ZI|Zr|WT,s3=QR|X|Zd|D2;_BK(4)f0=s0|qI|VK|ZJ|ZY|Yd,f1=s0|pI|UK|ZO|YM|YN,f2=s1|Z3|Zs|Yc|W4,f3=s1|Z5|ZU|Yl|Yy,f4=s3|ZN|ZS|Zp|YL|JU,f5=s3|ZL|ZR|ZT|YW|J4,f6=s2|ZK|ZS|Zm|YZ|J4;_BF(7)_P3(0x944d8ff2,0x85af8f84,0x1f2ba402)K1(6,0xf75db0a2)}}}{u32 s0=PR|d|Zi|DW,s1=A|j|ZI|Zw|J8;_BK(2)f0=s0|Zm|J4|JC|DD,f1=s0|ZC|ZD|ZJ|Wc|JU,f2=s1|Zs|Yc|JU|Jy,f3=s1|ZU|Yl|J4|JN;_BF(4)_P2(0x51fcba43,0x5fa8944b)}}}}else if(h){{u32 s0=YY|Jv|DO,s1=A|ZI|WS|JV,s2=k|b|Yu|Jf;_BK(3)f0=s0|vI|QK|Z5|Zn|WP,f1=s0|uI|PK|Z3|ZM|WX,f2=s1|ZO|ZT|Yr|WO,f3=s1|ZY|YE|Yx|W0,f4=s2|qK|QI|Zm|Ww|DC,f5=s2|pK|PI|ZJ|J1|DE;_BF(6)_P3(0x4ad993ec,0x5b3b939a,0x1fea82a)}}}}else if(i){{u32 s0=e|ZG|WI|Jx,s1=A|QU|Yn|JZ;_BK(2)f0=s0|vI|QK|Za|Zp|Yb,f1=s0|uI|PK|ZT|Zc|Yp,f2=s1|ZK|ZM|Yq|Yr,f3=s1|ZH|Yi|Yv|W0;_BF(4)_P2(0xdcf3a4e8,0xcd11a49e)}}}}}if(pF){if(!I){{u32 s0=pH|x|UG|ZP|J3,s1=O|ZG|J7|DN;_BK(2)f0=s0|ZO|ZT|ZZ|DF,f1=s0|ZW|ZY|YE|Jr,f2=s1|Z6|ZE|Zm|YI|Wb,f3=s1|Z8|ZF|ZJ|YH|Wl;_BF(4)_P2(0x4b151b82,0xe3223bc)}}}}if(!L){{u32 s0=A|uG|UH|ZX|JY;_BK(1)f0=s0|ZM|ZY|ZZ|WO,f1=s0|Yi|Yx|D4;_BF(2)_P1(0xdd3f2c86)}}}}if(!h){{u32 s0=ZI|Zt|Yu,s1=B|c|ZI|Zv|JD,s2=X|E|ZX|Zq|YY;_BK(3)f0=s0|Z5|Zf|Zm|Yc,f1=s0|Z3|ZJ|Zg|Yl,f2=s1|ZO|ZU|Yd|W9,f3=s1|ZY|YB|YN|Yt,f4=s2|Zp|YL|YX|JK,f5=s2|ZT|YW|Ya|JL;_BF(6)_P3(0x3ab3098,0x124930ee,0x4d7c2ed9)}}}}if(!i){{u32 s0=PH|UG|ZG|WL,s1=X|Zu|Wi|D0,s2=d|M|ZX|Zv|Yg,s3=VR|ZG|Zv|WW;_BK(4)f0=s0|Zs|JL|DP,f1=s0|ZU|JK|DR,f2=s1|ZR|Zb|Zn|YS|YW,f3=s1|ZM|ZN|ZQ|YL|YV,f4=s2|QQ|UP|ZD|Zs|Je,f5=s2|PQ|VP|ZU|Zb|DD,f6=s3|Z8|Zb|Zm|Yl,f7=s3|Z6|ZJ|ZQ|Yc;_BF(8)_P4(0x9581079c,0xd0d2125b,0x9e050c1a,0x90512212)}}}}if(h){{u32 s0=ZI|Zu|Y6|J3;_BK(1)f0=s0|ZY|Zs|Yw|W0;_BF(1)K1(0,0x2cae15b6)}}}}}else if(qF){if(!I){{u32 s0=uG|UH|a|ZP|Yu,s1=m|G|ZP|Zt|Yg,s2=E|ZG|Wi|Jo;_BK(3)f0=s0|Z3|Zc|Ze|Zm|Wr,f1=s0|Z5|ZJ|Za|Zh|Wm,f2=s1|Z3|ZF|Zn|YF|Ys,f3=s1|Z5|ZE|ZM|YG|W1,f4=s2|Z2|Z9|Zs|Ya|W1,f5=s2|Z7|ZA|ZU|YX|Ys;_BF(6)_P3(0x567b90a,0x1d579b03,0x53808542)}}}}if(!L){{u32 s0=pH|UG|a|ZX|WL,s1=M|ZP|YY|DN;_BK(2)f0=s0|Z5|Zc|Ze|Zs|W2,f1=s0|Z3|ZU|Za|Zh|WF,f2=s1|Zm|YV|Yk|Wl,f3=s1|ZJ|YS|Yj|Wb;_BF(4)_P2(0x934d8e0e,0xce2eb9c0)}}}}if(!h){{u32 s0=B|S|ZG|Zq|WW,s1=N|G|ZX|Zu|WL,s2=N|E|ZI|Zv|WI;_BK(3)f0=s0|Z7|ZL|Zb|Zs|Ws,f1=s0|Z2|ZQ|ZS|ZU|Wn,f2=s1|PO|UN|Z8|ZQ|ZR|Zn,f3=s1|QO|VN|Z6|ZM|ZN|Zb,f4=s2|Zs|Y9|YJ|JT,f5=s2|ZB|ZQ|ZU|YD|YU;_BF(6)_P3(0x907885a1,0x10ce8827,0x5e199666)}}}}if(!i){{u32 s0=A|T|ZG|Zt|JY,s1=A|ZP|JE|DA,s2=PR|S|ZI|Zk|Zu,s3=N|M|ZX|Zt|WM,s4=D|PU|ZP|Zv|D9;_BK(5)f0=s0|Z2|ZM|ZO|Zb|Wv,f1=s0|Z7|ZQ|ZY|Yi|J0,f2=s2|Z2|ZO|Zf|Zs|Wn,f3=s2|Z7|ZU|ZY|Zg|Ws,f4=s3|ZN|Zg|Zm|Y8|YU,f5=s3|ZJ|ZR|Zf|YC|YJ,f6=s1|ZL|Zn|W9|Jr,f7=s4|Z6|Za|YE|JK;_BF(8)_P3(0xdbf3a514,0x382972b,0xc3b7aae4)K1(6,0xb8e39a44)K1(7,0x8ef5bf27)}}}}if(i){{u32 s0=e|ZP|Zu|WL,s1=PU|ZP|Zq|WQ;_BK(2)f0=s0|uI|PK|Z6|Zp|DD,f1=s0|vI|QK|ZC|ZT|DT,f2=s1|ZM|ZS|W0|DS,f3=s1|ZL|Yi|Yr|DB;_BF(4)_P2(0x97e6bf6a,0x8604bf1c)}}}}}}if(!qE){if(!pF){if(!I){if(!B){{u32 s0=N|e|JY|Js,s1=PU|m|Yn|Jx,s2=N|a|JE|DH,s3=QS|QU|C|ZI|Zr;_BK(4)f0=s0|ZT|YU|J2|JS,f1=s0|ZC|ZY|YE|YJ|JW,f2=s1|ZS|ZU|Ys|WO,f3=s1|ZL|YB|Yx|W1,f4=s2|ZL|ZW|Zp|Wr|Jh,f5=s3|ZY|ZZ|YB|WC;_BF(6)_P2(0xd3f25b2f,0x87376367)K1(4,0xb0e2647f)K1(5,0x55555555)}}}}if(!A){{u32 s0=j|a|ZI|Zw|WS,s1=j|O|WW|D2;_BK(2)f0=s0|ZD|ZJ|ZZ|W2|We,f1=s0|Z4|ZW|YM|WF|JG,f2=s1|Z9|ZZ|Zn|YI|JN,f3=s1|ZA|ZM|ZW|YH|Jy;_BF(4)_P2(0xda5454a9,0x18174096)}}}}if(!D){{u32 s0=t|M|Jf|D9,s1=qC|VB|RA|M|Zi|Zo,s2=PG|UH|b|ZP|Zi,s3=T|e|Zj|Zl|D0;_BK(4)f0=s1|qD|ZW|Y1|YV|D1,f1=s1|pD|PA|ZZ|YS|DG,f2=s2|Zh|Zn|Ww|DP,f3=s2|ZM|Ze|J1|DR,f4=s3|Z2|Zs|Y8|Yf|W5,f5=s3|Z7|ZU|YC|YZ|Yz,f6=s0|Zh|YB|YV|WC;_BF(7)_P3(0x5e8377b8,0xddf258d7,0xcbb654df)K1(6,0x8f524e9a)}}}{u32 s0=X|b|M|ZX|Zd|Zr;_BK(1)f0=s0|ZW|Zs|YS|YW|WK,f1=s0|ZU|ZZ|YL|YV|W7;_BF(2)_P1(0x98a14d10)}}}}if(!F){{u32 s0=t|VS|a|D5,s1=vS|UU|O|DW,s2=rD|M|Zk|Zo|W3,s3=m|e|ZG|Zd|JZ;_BK(4)f0=s0|ZJ|Zh|W2|DT,f1=s0|Z4|Z6|Ze|YM|WF,f2=s1|Zh|Zn|YI|JP,f3=s1|ZM|Ze|YH|JO,f4=s2|UD|Z1|Zh|Y8|D1,f5=s2|qA|y|Ze|YC|DG,f6=s3|QK|UI|Z6|Zm|WP,f7=s3|PK|VI|Z8|ZJ|WX;_BF(8)_P4(0x534f66,0xc2105b59,0x2936b10,0x96d56311)}}}{u32 s0=VS|Zo|Zy|DO,s1=d|b|Zi|Zl|D0;_BK(2)f0=s1|QQ|UP|ZD|ZZ|Zn|Ww,f1=s1|PQ|VP|Z4|ZM|ZW|J1,f2=s0|Z5|Zm|Yz|JB;_BF(3)_P1(0xd6765351)K1(2,0x63437036)}}}}if(B){{u32 s0=d|O|Zd|D5;_BK(1)f0=s0|ZF|ZW|Zp|YI|Wc,f1=s0|ZE|ZT|ZZ|YH|JC;_BF(2)_P1(0x16436e9e)}}}}else if(A){{u32 s0=X|O|ZI|Zi|Zw;_BK(1)f0=s0|QN|VO|ZZ|Zm|YQ,f1=s0|PN|UO|ZJ|ZW|YR;_BF(2)_P1(0x589470df)}}}}else if(D){{u32 s0=b|J8|Js;_BK(1)f0=s0|ZW|Zp|WK|DT,f1=s0|Z4|Z6|ZT|ZZ|W7;_BF(2)_P1(0xd8227d59)}}}}}if(!L){if(!B){{u32 s0=n|x|rD|Zo|WG,s1=rD|Zl|WJ|JE,s2=m|ZI|JD|Jv,s3=d|a|Jf|Ju;_BK(4)f0=s0|QA|y|ZH|Zh|Yv,f1=s0|PA|UD|C|ZK|Ze|Yq,f2=s2|ZJ|ZK|YQ|Ys,f3=s2|ZH|YM|YR|W1,f4=s3|Z4|ZU|Zh|Wc|Wr,f5=s3|ZD|Ze|YB|Wm|JC,f6=s1|y|Z1|ZY|ZZ|Yx;_BF(7)_P3(0xc2fb5487,0x111d5463,0x47fa682b)K1(6,0x34de48b0)}}}{u32 s0=d|O|ZP|Zr|Jc;_BK(1)f0=s0|ZE|Zh|Zp|YH|JM,f1=s0|ZF|ZT|Ze|YI|Jt;_BF(2)_P1(0x85b97c14)}}}}if(!A){{u32 s0=QB|VC|Zo|Wp,s1=UC|Zl|Zz|D7,s2=S|e|WS|Jf,s3=n|PU|X|a|ZI|Zr;_BK(4)f0=s0|ZH|ZT|ZW|YR,f1=s0|ZK|ZZ|YE|YQ,f2=s2|Z7|ZM|ZO|Ye|J2,f3=s2|Z2|ZY|YT|Yi|JW,f4=s3|ZL|ZM|Ze|YL|WF,f5=s3|ZS|Zh|YW|Yi|W2,f6=s1|pD|ZL|Ze|Y1|Yx;_BF(7)_P3(0x9eeb482f,0x5a3a6fa5,0x92d766a)K1(6,0x68ce5418)}}}{u32 s0=X|O|Wy|DH;_BK(1)f0=s0|PN|UO|Ze|Zm|Yv,f1=s0|QN|VO|ZJ|Zh|Yq;_BF(2)_P1(0xcb6e6255)}}}}if(!D){{u32 s0=b|Zj|DJ,s1=x|uS|C|G|D5,s2=qC|VB|RA|G|Zk|Zl,s3=rD|E|Zd|Zr|Ym;_BK(4)f0=s0|Z4|Z5|Zh|Zp|W7,f1=s0|ZT|Ze|WK|DQ,f2=s2|pD|Zh|Y1|J5|JO,f3=s2|qD|PA|Ze|Wo|JP,f4=s3|y|Z0|ZZ|Y9|WO,f5=s3|pA|UD|ZW|YD|Yx,f6=s1|Z3|ZE|ZW|YE|Wo;_BF(7)_P3(0x4bd86fd3,0x8dfa557b,0x9f3d5792)K1(6,0x5c2b6c59)}}}{u32 s0=T|G|Zd|Zo|DO;_BK(1)f0=s0|Z8|Zp|YG|YZ|JW,f1=s0|Z6|ZT|YF|Yf|J2;_BF(2)_P1(0x18cf761c)}}}}if(!F){{u32 s0=t|uS|C|E|ZI|Zw,s1=pC|UB|RA|E|Zj|Zr,s2=rD|G|Zi|Zl|W3,s3=m|Zk|JV|DO;_BK(4)f0=s1|pD|Ze|Y7|Ya|WO,f1=s1|qD|QA|Zh|YX|Yx,f2=s2|y|Z1|ZW|J5|JR,f3=s2|qA|UD|ZZ|Wo|JQ,f4=s3|QK|UI|Za|Zs|YP,f5=s3|PK|VI|ZU|Zc|YO,f6=s0|ZZ|YM|Ya|Jr;_BF(7)_P3(0xc32d4b3a,0xd1ea49d3,0xff5415)K1(6,0x12fc7218)}}}{u32 s0=T|e|E|Zi|DJ,s1=X|b|E|ZI|Zk|Zo;_BK(2)f0=s0|Z7|Zm|Y9|J0|J2,f1=s0|Z2|ZJ|YD|Wv|JW,f2=s1|Ze|Zm|YL|YX|J1,f3=s1|ZJ|Zh|YW|Ya|Ww;_BF(4)_P2(0x5618685d,0x50f7192)}}}}if(B){{u32 s0=QU|D2|D9;_BK(1)f0=s0|ZS|Ze|YB|Yw;_BF(1)K1(0,0xc6af47df)}}}}else if(A){{u32 s0=j|O|ZI|Zk|Zr;_BK(1)f0=s0|ZA|Ze|Zn|YH|We,f1=s0|Z9|ZM|Zh|YI|JG;_BF(2)_P1(0x8bed521c)}}}}else if(F){{u32 s0=a|ZP|Zr|Wp,s1=e|ZG|Zr|WT;_BK(2)f0=s0|Z4|Z5|ZJ|ZW|WF,f1=s0|ZZ|YM|W2|DQ,f2=s1|Z8|Zm|Wj|J2;_BF(3)_P1(0x93a95dec)K1(2,0xf0b962bc)}}}}}if(!h){if(!B){{u32 s0=S|ZI|Wp|D6,s1=j|Zy|Yn|Jl,s2=X|ZI|JV|DK,s3=j|k|ZI|Zl|WW;_BK(4)f0=s0|ZK|ZQ|ZU|ZY|YT,f1=s0|ZH|ZO|Zb|YB|Ye,f2=s3|Z4|ZC|Zn|JG|Ja,f3=s3|ZB|ZD|ZM|We|J6,f4=s1|ZD|Zn|JN|JT,f5=s2|ZR|ZY|Zf|Zs|YL;_BF(6)_P2(0x954c73cd,0x158e53b2)K1(4,0xe0184095)K1(5,0xa54b5552)}}}}if(!A){{u32 s0=c|k|JY|D5,s1=T|ZG|Wy|JZ,s2=n|PU|N|ZI|D8,s3=d|ZX|D6|D7,s4=T|k|ZI|Zo|JE;_BK(5)f0=s0|PI|VK|Z7|ZT|YR,f1=s0|QI|UK|Z2|YE|YQ,f2=s1|ZH|ZL|ZQ|Zp|Wv,f3=s1|ZK|ZS|ZT|Zb|J0,f4=s2|ZN|ZO|ZQ|ZU|Jh,f5=s2|ZR|ZY|Zb|YB|JX,f6=s3|Z4|ZC|Zg|Zn|Jt,f7=s4|ZK|ZY|Zp|Wv|J6;_BF(8)_P3(0xde6b480b,0x48ed647c,0x8aae7043)K1(6,0xeb9c4b13)K1(7,0xbd7b775b)}}}}if(!D){{u32 s0=vS|UU|ZX|Jq,s1=rD|Zd|Wf|JV,s2=c|O|ZI|Zd|Jl;_BK(3)f0=s0|Z4|Zn|YO|WA,f1=s0|ZD|ZM|YP|W6,f2=s1|y|ZD|ZQ|Y7|Yb,f3=s1|QA|UD|Z4|Zb|Yp,f4=s2|Z5|ZF|Zm|Wu|Wx,f5=s2|Z3|ZE|ZJ|Wh|J9;_BF(6)_P3(0xcf89487d,0x1c6f4899,0x9b4c7035)}}}}if(!F){{u32 s0=PB|UC|Zj|JV;_BK(1)f0=s0|ZD|Zg|Zs|YP,f1=s0|Z4|ZU|Zf|YO;_BF(2)_P1(0x407f5431)}}}}if(B){{u32 s0=X|ZG|Zi|Jq;_BK(1)f0=s0|ZC|ZY|Zm|YL|Ja,f1=s0|ZJ|YW|J6|JS;_BF(2)_P1(0x550d63fb)}}}}else if(A){{u32 s0=T|ZG|Zj|Jv,s1=d|k|Zd|Js;_BK(2)f0=s0|ZK|ZY|Zg|Zn|Yf,f1=s0|ZH|ZM|ZO|Zf|YZ,f2=s1|Zp|WB|J6|Jt,f3=s1|ZT|WN|JM|Ja;_BF(4)_P2(0x4d3d41f2,0x1bda7dba)}}}}}if(!i){if(!B){{u32 s0=t|S|Yn|D8,s1=X|ZG|JE|JZ,s2=j|ZI|WT|Jg,s3=X|k|ZI|Zo|Wy;_BK(4)f0=s0|ZJ|ZK|ZO|ZQ|Ws,f1=s0|ZH|ZY|Zb|YM|Wn,f2=s3|Zm|YW|W6|DU,f3=s3|ZJ|YL|WA|DV,f4=s1|Zf|Zm|YL|JS,f5=s2|Zb|Zp|WN|Jy;_BF(6)_P2(0x36644c9,0xc6f77171)K1(4,0x33616256)K1(5,0x76327791)}}}}if(!A){{u32 s0=d|ZP|WT|D8,s1=T|ZI|J8|JV,s2=N|ZG|JD|D6,s3=d|k|Jc|DJ;_BK(4)f0=s1|ZH|ZQ|ZS|Zn|YZ,f1=s1|ZK|ZL|ZM|Zb|Yf,f2=s2|ZJ|ZY|Je|Jh,f3=s2|Zb|YM|JS|JX,f4=s3|Zp|WA|WN|JC,f5=s3|ZT|W6|WB|Wc,f6=s0|Zg|Zp|Yc|JM;_BF(7)_P3(0xdec75378,0x1c844747,0x88206f30)K1(6,0x7db67c17)}}}}if(!D){{u32 s0=rD|Zk|WU|JZ,s1=c|O|ZG|Zk|Jg;_BK(2)f0=s0|UD|Z5|ZQ|Y1|Yl,f1=s0|PA|y|Z3|Zb|Yc,f2=s1|Zs|Wu|Wx|JO,f3=s1|ZU|Wh|J9|JP;_BF(4)_P2(0x8a457f9d,0xd664731)}}}}if(!F){{u32 s0=PB|VC|Zi|JZ,s1=S|O|ZP|Zj|Jq;_BK(2)f0=s0|Z6|Zg|Zm|Yl,f1=s0|Z8|ZJ|Zf|Yc,f2=s1|Z6|Zp|YI|YT|WA,f3=s1|Z8|ZT|YH|Ye|W6;_BF(4)_P2(0xd6556335,0x46417cf7)}}}}if(B){{u32 s0=j|k|ZG|Zk|Zw;_BK(1)f0=s0|ZB|ZD|Zn|W6|Jy,f1=s0|Z4|ZC|ZM|WA|JN;_BF(2)_P1(0x86744138)}}}}else if(A){{u32 s0=T|ZI|Zi|Jx;_BK(1)f0=s0|ZK|ZO|Zg|Zp|J0,f1=s0|ZH|ZT|ZY|Zf|Wv;_BF(2)_P1(0xdb1776f6)}}}}}if(I){{u32 s0=t|j|WQ|D5,s1=A|c|ZI|Zl|Wy,s2=T|O|Yg|D2,s3=D|QU|US|ZI|Zw;_BK(4)f0=s0|ZJ|Yc|JU|Jy,f1=s0|YM|Yl|J4|JN,f2=s1|qI|VK|ZY|Zs|Yd,f3=s1|pI|UK|ZO|ZU|YN,f4=s2|Z6|Zn|YH|W4|Wv,f5=s2|Z8|ZM|YI|Yy|J0,f6=s3|Z3|ZJ|Yc|W4,f7=s3|Z5|YM|Yl|Yy;_BF(8)_P4(0x87a34ea1,0x4c465518,0x9fe74151,0x5da4556e)}}}}else if(L){{u32 s0=B|X|JY|Jf,s1=A|d|ZI|Zr|Wp,s2=UC|Zo|Zz|WM,s3=rD|Zo|Yg|WJ;_BK(4)f0=s0|ZM|ZR|ZY|YW|Yy,f1=s0|ZN|ZO|YL|Yi|W4,f2=s1|ZC|ZD|ZU|W4|Jt,f3=s1|YB|Yy|JM|DD,f4=s2|qD|Z6|Y7|WB|JU,f5=s2|pD|QA|Z8|WN|J4,f6=s3|UD|Z0|Z5|Yy|WB,f7=s3|pA|y|Z3|W4|WN;_BF(8)_P4(0x54da6c62,0x1a0d7223,0x47cb7136,0x1bdb6d9e)}}}{u32 s0=QR|c|ZG|Zi|Zw,s1=S|ZX|Zr|Zy|WQ,s2=QU|UR|Zl|Yn;_BK(3)f0=s0|qI|UK|ZS|Zs|YN,f1=s0|pI|VK|ZL|ZU|Yd,f2=s2|Z6|ZJ|Yl|J4,f3=s2|Z8|YM|Yc|JU,f4=s1|ZH|ZY|Zn|YT|J4;_BF(5)_P2(0xdfbc4792,0xce5e47e4)K1(4,0x64dd4afd)}}}}else if(h){{u32 s0=M|ZG|YY|JZ,s1=G|ZI|J7|Jg,s2=E|ZX|WM|Jv,s3=k|a|ZI|Zl|WL;_BK(4)f0=s0|Zp|YV|Wa|DF,f1=s0|ZT|YS|Wk|Jr,f2=s1|Z5|ZF|Zm|W0|Wo,f3=s1|Z3|ZE|ZJ|Yr|J5,f4=s2|Zp|YX|Yr|D1,f5=s2|ZT|Ya|W0|DG,f6=s3|qK|QI|Zn|Wr|DR,f7=s3|pK|PI|ZM|Wm|DP;_BF(8)_P4(0xcf1d65bb,0x8a4e707c,0xc4996e3d,0x927e5275)}}}}else if(i){{u32 s0=G|ZG|Yg|Jl,s1=E|ZP|Wi|Jx,s2=WI|JV|D0;_BK(3)f0=s0|Zs|W0|Wo|JO,f1=s0|ZU|Yr|J5|JP,f2=s1|Zn|Ya|Yr|Yw,f3=s1|ZM|YX|W0|WC,f4=s2|Zn|YS|WO|Wa,f5=s2|ZM|YV|Yx|Wk;_BF(6)_P3(0x1c644778,0x52b35939,0x593752bf)}}}}}if(!qF){if(!I){if(!B){{u32 s0=x|X|e|Zo|Yn,s1=T|b|Wp|DW,s2=UC|Zw|Y0|Ju,s3=S|e|ZG|Zw|WT,s4=X|a|ZP|Zo|DK;_BK(5)f0=s0|ZU|YW|W5|DV,f1=s0|YB|YL|Yz|DU,f2=s1|PL|VM|Z2|ZU|D4,f3=s1|QL|UM|Z7|ZY|ZZ|YB,f4=s2|qD|QA|Z7|Ze|Yv,f5=s2|pD|PA|C|Z2|Zh|Yq,f6=s3|ZH|ZL|Zs|Wn|J2,f7=s4|ZO|Ze|Zs|Wm|Ji;_BF(8)_P3(0xc097e390,0x9380fa5f,0xc264feb2)K1(6,0xf090c50f)K1(7,0xa387dcc0)}}}{u32 s0=j|E|ZG|Zr|Wy;_BK(1)f0=s0|PP|UQ|Ze|Zp|YN,f1=s0|QP|VQ|ZT|Zh|Yd;_BF(2)_P1(0x45a5e668)}}}}if(!A){{u32 s0=n|t|d|e|DW,s1=rD|Zw|W8|JD,s2=QG|VH|ZX|Wy,s3=m|ZP|JE|JV,s4=d|a|Zw|Zy|Yn;_BK(5)f0=s0|ZM|Yl|Yz|Wc,f1=s0|Yc|Yi|W5|JC,f2=s1|pA|UD|Z7|ZZ|YR,f3=s1|qA|y|C|Z2|ZW|YQ,f4=s2|Zp|Yk|DI,f5=s2|ZT|Yj|D3,f6=s3|ZO|Zp|YN|Ys,f7=s4|Zc|Zh|Zn|W2|JM;_BF(8)_P3(0x8e40fdd1,0x9e74e21a,0x4e21edee)K1(6,0xbbb7fec9)K1(7,0xed50c281)}}}{u32 s0=j|G|Jc|Js;_BK(1)f0=s0|ZA|Zh|Zm|YF|We,f1=s0|Z9|ZJ|Ze|YG|JG;_BF(2)_P1(0xb72f829)}}}}if(!D){{u32 s0=uS|VU|E|Js,s1=rD|a|Zd|Zo|Wz,s2=rD|e|Zk|Zl|W8,s3=N|b|Zk|Zw|D0;_BK(4)f0=s0|ZW|Zp|Y9|YN,f1=s0|ZT|ZZ|YD|Yd,f2=s1|y|Z5|ZW|Za|Y7|WF,f3=s1|QA|UD|Z3|ZZ|Zc|W2,f4=s2|UD|Z1|Z4|YO|W5,f5=s2|qA|y|ZD|YP|Yz,f6=s3|Ze|Zp|Y8|YU|W7,f7=s3|ZT|Zh|YC|YJ|WK;_BF(8)_P4(0x9fa2fda7,0x1aa3c10b,0x8f96e26c,0x8bc4f5af)}}}}if(!F){{u32 s0=uS|UU|G|ZG|Zr,s1=UC|e|Zi|Zl|Y0,s2=QB|UC|a|Zj|Zo,s3=QU|b|D9|DH;_BK(4)f0=s0|ZZ|Zm|YF|JR,f1=s0|ZJ|ZW|YG|JQ,f2=s1|qD|Z4|Y1|Yp|JW,f3=s1|pD|PA|ZD|Yb|J2,f4=s2|Z6|Za|Zh|Zs|WF,f5=s2|Z8|ZU|Zc|Ze|W2,f6=s3|Z6|Za|Ze|YM|J1;_BF(7)_P3(0xd175e3e6,0xd386fec4,0x46b3dda3)K1(6,0xc686e06c)}}}}if(B){{u32 s0=d|G|ZI|Zk|Zl;_BK(1)f0=s0|ZE|Ze|Zs|YF|JM,f1=s0|ZF|ZU|Zh|YG|Jt;_BF(2)_P1(0x526d621)}}}}else if(A){{u32 s0=ZX|Zj|Zr;_BK(1)f0=s0|Z2|Zh|Zn|Yv,f1=s0|Z7|ZM|Ze|Yq;_BF(2)_P1(0x4bf1c860)}}}}else if(D){{u32 s0=e|WS|D5;_BK(1)f0=s0|ZD|ZT|Yp|J2,f1=s0|Z4|YE|Yb|JW;_BF(2)_P1(0x5a13c816)}}}}}if(!L){if(!B){{u32 s0=j|e|Wp|DH,s1=j|a|WT|Js,s2=d|G|ZG|Zw|WW;_BK(3)f0=s0|ZT|We|JW|DD,f1=s0|ZC|ZD|YE|J2|JG,f2=s2|ZF|ZZ|Zs|YG|Wc,f3=s2|ZE|ZU|ZW|YF|JC,f4=s1|ZZ|Za|Zp|Wr|JN;_BF(5)_P2(0x13eec153,0x96dcc4ab)K1(4,0x70fefe03)}}}}if(!A){{u32 s0=ZP|Zo|J8,s1=m|ZX|JZ|DK,s2=N|a|JD|DJ;_BK(3)f0=s0|Z7|ZW|Zn|YQ,f1=s0|Z2|ZM|ZZ|YR,f2=s2|ZJ|YJ|W2|D4,f3=s2|ZY|ZZ|YM|YU|WF,f4=s1|Z2|Zn|Yq|Ys;_BF(5)_P2(0xd80bdaea,0x1a48ced5)K1(4,0x2d9dc9cd)}}}}if(!D){{u32 s0=x|O|ZI|Zl|D9,s1=pC|UB|RA|O|Zd|Zo,s2=T|e|O|Zk|Jf,s3=QU|VS|e|ZP|Zr;_BK(4)f0=s1|qD|ZZ|Y1|J9|JQ,f1=s1|pD|PA|ZW|Wx|JR,f2=s2|Z5|Zs|YH|Yf|Yz,f3=s2|Z3|ZU|YI|YZ|W5,f4=s3|Z4|ZT|YP|Yz,f5=s3|ZD|YE|YO|W5,f6=s0|Z6|ZF|Ze|YB|Wx;_BF(7)_P3(0x9e9fedc4,0xbaacea3,0xc9e9da9c)K1(6,0x4f4ed4e6)}}}{u32 s0=N|b|G|ZI|Zi|Zr;_BK(1)f0=s0|PO|UN|Z8|ZZ|Zs|WK,f1=s0|QO|VN|Z6|ZU|ZW|W7;_BF(2)_P1(0x58bdd76c)}}}}if(!F){{u32 s0=vS|VU|M|ZG|Zw,s1=rD|O|Zj|Zo|Ym,s2=N|b|E|Zd|Jf;_BK(3)f0=s0|Ze|Zn|Y8|DS,f1=s0|ZM|Zh|YC|DB,f2=s1|UD|Z1|Ze|J9|JP,f3=s1|qA|y|Zh|Wx|JO,f4=s2|ZW|Zn|Y9|YJ|Ww,f5=s2|ZM|ZZ|YD|YU|J1;_BF(6)_P3(0x20cc125,0xc28ff16c,0x166ac92d)}}}}if(B){{u32 s0=j|E|ZI|Zi|Zo;_BK(1)f0=s0|QP|UQ|ZZ|Zp|Yd,f1=s0|PP|VQ|ZT|ZW|YN;_BF(2)_P1(0xd65ff4e2)}}}}else if(A){{u32 s0=QG|UH|ZP|Zi,s1=j|G|Zd|DJ;_BK(2)f0=s0|ZY|Zh|Zp|Yj,f1=s0|ZO|ZT|Ze|Yk,f2=s1|Z9|ZW|Zm|YG|JN,f3=s1|ZA|ZJ|ZZ|YF|Jy;_BF(4)_P2(0xdddbff64,0x9888eaa3)}}}}}if(!h){if(!B){{u32 s0=d|ZI|WS|Jl,s1=N|ZX|JE|Jg;_BK(2)f0=s0|ZC|ZJ|Zc|Zg|Wc,f1=s0|ZB|Za|Zf|YM|JC,f2=s1|ZN|ZQ|ZS|Zp|YJ;_BF(3)_P1(0xd71cd6bd)K1(2,0xb62eeded)}}}}if(!A){{u32 s0=X|ZX|JD|Jx,s1=j|ZP|WS|D6;_BK(2)f0=s0|ZL|ZR|ZT|Zf|Ji,f1=s0|ZN|ZS|Zg|YE|Jb,f2=s1|ZJ|Za|JG|JT,f3=s1|ZB|ZQ|Zc|YM|We;_BF(4)_P2(0x99cbc8fc,0xdc98dd3b)}}}}if(!D){{u32 s0=c|G|ZX|Zk|JZ,s1=S|a|ZI|Zi|D8,s2=c|M|ZP|Zj|Jg;_BK(3)f0=s0|Z8|ZE|Zn|W9|Wo,f1=s0|Z6|ZF|ZM|Yt|J5,f2=s1|PM|UL|Z5|Zc|Zg|Zn,f3=s1|QM|VL|Z3|ZM|Za|Zf,f4=s2|Zs|YC|Wh|DG,f5=s2|ZU|Y8|Wu|D1;_BF(6)_P3(0x8829c88a,0xdb3ed145,0xcd7add4d)}}}}if(!F){{u32 s0=t|VS|ZG|JV,s1=c|E|ZI|Zj|D8,s2=S|M|ZG|Zk|Jq;_BK(3)f0=s0|ZJ|Za|Zg|YO,f1=s0|Zc|Zf|YM|YP,f2=s1|Zs|Y9|Yt|Jr,f3=s1|ZU|YD|W9|DF,f4=s2|Z7|Zp|YT|YV|W6,f5=s2|Z2|ZT|YS|Ye|WA;_BF(6)_P3(0x69fc6f4,0xc6fed6cb,0x865de68b)}}}}if(B){{u32 s0=N|k|Zj|DW;_BK(1)f0=s0|Zn|YJ|WA|DU,f1=s0|ZM|YU|W6|DV;_BF(2)_P1(0x4668db44)}}}}else if(F){{u32 s0=t|Yn|Jx;_BK(1)f0=s0|Z5|ZQ|ZU|JB,f1=s0|Z3|Zb|YB|Wj;_BF(2)_P1(0x34fe37a)}}}}}if(!i){if(!B){{u32 s0=N|ZP|Jl|DK,s1=QU|d|Yn|Jg,s2=T|ZP|JD|Jq,s3=N|k|J8|Jf;_BK(4)f0=s1|ZU|Zg|WX|JC,f1=s1|Zf|YB|WP|Wc,f2=s2|Z2|ZJ|ZS|YZ|J6,f3=s2|Z7|ZL|YM|Yf|Ja,f4=s3|ZC|ZY|Zn|YU|J6,f5=s3|ZM|YJ|JS|Ja,f6=s0|ZL|Zn|YJ|Je;_BF(7)_P3(0x4136e1b9,0x17d1ddf1,0xd592c9ce)K1(6,0x2004dae9)}}}}if(!A){{u32 s0=j|ZX|Ju|D8,s1=n|PU|X|ZP|Jv;_BK(2)f0=s0|ZU|Zb|We|Wj,f1=s0|ZQ|YB|JB|JG,f2=s1|ZM|Zf|Ji|DU,f3=s1|Zg|Yi|Jb|DV;_BF(4)_P2(0x4ab2ea3f,0xfe1fff8)}}}}if(!D){{u32 s0=rD|k|Zj|Zl|WE,s1=c|M|ZX|Zi|Jl,s2=c|G|ZP|Zd|JV,s3=S|a|ZG|Zj|D6;_BK(4)f0=s0|UD|Z1|Zc|YO|W6,f1=s0|qA|y|Za|YP|WA,f2=s1|Zm|Y8|WC|Wh,f3=s1|ZJ|YC|Yw|Wu,f4=s2|Zp|W9|Wo|JQ,f5=s2|ZT|Yt|J5|JR,f6=s3|PM|VL|Z3|Zc|Zg|Zp,f7=s3|QM|UL|Z5|ZT|Za|Zf;_BF(8)_P4(0xcf16e248,0x5b50ea49,0x1e03ff8e,0x4d14e641)}}}{u32 s0=S|k|E|ZP|Zd|Zo;_BK(1)f0=s0|Z2|Zn|Ya|Ws|J6,f1=s0|Z7|ZM|YX|Wn|Ja;_BF(2)_P1(0x1bf3da09)}}}}if(!F){{u32 s0=t|US|ZI|JZ,s1=x|k|D2|D9,s2=qC|UB|RA|k|Zd|Zl,s3=c|E|ZG|Zi|D6,s4=c|k|a|ZP|Zk|Zo;_BK(5)f0=s0|Z8|ZU|Zg|Wj,f1=s0|Z6|Zf|YB|JB,f2=s2|qD|Zc|Y1|Yp|Ja,f3=s2|pD|PA|Za|Yb|J6,f4=s3|Zm|YD|Yt|Yx,f5=s3|ZJ|Y9|W9|WO,f6=s4|PI|UK|Zs|WF|DE,f7=s4|QI|VK|ZU|W2|DC,f8=s1|Z5|YB|W6|WP;_BF(9)_P4(0x90b5f1f0,0x9306fee0,0x50d4e1cf,0x633dd87)K1(8,0x42d7c7c2)}}}{u32 s0=S|k|G|ZG|Zi|Zw;_BK(1)f0=s0|Z3|Zs|YF|Ye|Ja,f1=s0|Z5|ZU|YG|YT|J6;_BF(2)_P1(0x5524c448)}}}}if(F){{u32 s0=ZI|Wp|Jv;_BK(1)f0=s0|ZJ|ZQ|Zc|Yb,f1=s0|Za|Zb|YM|Yp;_BF(2)_P1(0x9565d47e)}}}}}if(I){{u32 s0=m|ZP|WL|Jg,s1=c|b|ZG|Zr|WI,s2=A|QU|S|Zo|Yn,s3=T|G|J7|Js;_BK(4)f0=s0|uK|VI|Z3|Zn|Wj,f1=s0|vK|UI|Z5|ZM|JB,f2=s1|qI|UK|Z4|Z6|Zm|J1,f3=s1|pI|VK|ZJ|Ww|DT,f4=s2|Z7|ZS|ZU|Ws|J4,f5=s2|Z2|ZL|YB|Wn|JU,f6=s3|Z3|Zm|YG|J0|JU,f7=s3|Z5|ZJ|YF|Wv|J4;_BF(8)_P4(0x94b2dbe7,0xdf95e021,0xce77e057,0x8c82f9ee)}}}{u32 s0=T|E|ZG|Zr|WM,s1=VR|D7|DJ;_BK(2)f0=s0|Z7|Zp|YZ|Ya|J4,f1=s0|Z2|ZT|YX|Yf|JU,f2=s1|Za|Zp|Yb|J4;_BF(3)_P1(0xc255e7af)K1(2,0x64f4ed4e)}}}}else if(L){{u32 s0=x|N|ZI|Zo|WQ,s1=m|ZX|Yu|Jl,s2=T|M|ZP|Zo|WI,s3=F|US|Zy|Js;_BK(4)f0=s0|ZJ|ZN|ZS|YU|J4,f1=s0|ZL|ZR|YJ|YM|JU,f2=s1|uK|VI|Za|Zp|Yp,f3=s1|vK|UI|ZT|Zc|Yb,f4=s2|Z2|Zn|YV|Yy|Wv,f5=s2|Z7|ZM|YS|W4|J0,f6=s3|Zc|Zp|YO|W4;_BF(7)_P3(0x47bfd4dd,0x298ece3,0x5ffbdb2d)K1(6,0xf70effc4)}}}}else if(h){{u32 s0=O|ZX|Yg|JV;_BK(1)f0=s0|Z8|ZE|Zn|Wk|Wx,f1=s0|Z6|ZF|ZM|Wa|J9;_BF(2)_P1(0x992bc8c3)}}}}else if(i){{u32 s0=A|x|k|Zl|Yn,s1=O|ZP|J7|JZ;_BK(2)f0=s0|pK|QI|ZJ|ZO|Yk,f1=s0|qK|PI|ZY|YM|Yj,f2=s1|Zp|Wk|Wx|JQ,f3=s1|ZT|Wa|J9|JR;_BF(4)_P2(0x4a26c7f9,0xf01ffc7)}}}}}if(pF){if(!I){{u32 s0=uG|UH|b|ZG|WL,s1=e|ZP|WI|Jo,s2=QU|ZP|J3|DN;_BK(3)f0=s0|Z6|Za|Ze|Zn|Ww,f1=s0|Z8|ZM|Zc|Zh|J1,f2=s1|PK|VI|Z3|Zm|WB,f3=s1|QK|UI|Z5|ZJ|WN,f4=s2|ZU|ZY|Yk|W1,f5=s2|ZO|YB|Yj|Ys;_BF(6)_P3(0x96e74355,0xddc07893,0xcc2278e5)}}}}if(!L){{u32 s0=pH|UG|b|ZI|Yu;_BK(1)f0=s0|Z8|Za|Ze|Zp|W7,f1=s0|Z6|ZT|Zc|Zh|WK;_BF(2)_P1(0xcd7451)}}}}if(!h){{u32 s0=c|O|ZX|Zv|Wi,s1=B|T|ZP|Zq|Jc,s2=QU|N|ZX|Zt|WQ,s3=j|ZP|Zv|Y6|J3;_BK(4)f0=s0|Z8|ZF|Zm|YI|Wh,f1=s0|Z6|ZE|ZJ|YH|Wu,f2=s1|Z2|ZO|Zb|Zp|Wv,f3=s1|Z7|ZQ|ZT|ZY|J0,f4=s2|ZL|ZN|ZU|Zb|YU,f5=s2|ZQ|ZR|ZS|YB|YJ,f6=s3|Zc|Zn|We|Je;_BF(7)_P3(0xd0596bb7,0x3f87ffe,0xc1bb6bc1)K1(6,0xab0d5b17)}}}}if(!i){{u32 s0=x|S|ZP|Zt|J3,s1=rD|Zq|WM|Wz,s2=QB|UC|Zq|Yg,s3=PR|T|ZX|Zd|Zu;_BK(4)f0=s0|Z7|ZJ|ZL|Zb|Ws,f1=s0|Z2|ZQ|ZS|YM|Wn,f2=s1|UD|Z8|Zb|Y1|JB,f3=s1|PA|y|Z6|ZQ|Wj,f4=s2|Z3|Zf|Zm|JB,f5=s2|Z5|ZJ|Zg|Wj,f6=s3|Z7|ZL|Zf|Zp|J0,f7=s3|Z2|ZS|ZT|Zg|Wv;_BF(8)_P4(0x48735f4b,0xc150641f,0x9d4078b7,0x90026d74)}}}{u32 s0=A|X|ZP|Zq|WT,s1=B|d|ZG|Zt|JE;_BK(2)f0=s0|ZL|Zm|JK|Jb,f1=s1|Zf|Zp|Wc|Wj;_BF(2)K1(0,0x787479d4)K1(1,0x36a36795)}}}}if(h){{u32 s0=M|ZP|Zq|Yu;_BK(1)f0=s0|Zp|YC|Wk|DS,f1=s0|ZT|Y8|Wa|DB;_BF(2)_P1(0x84087e39)}}}}else if(i){{u32 s0=G|ZP|Zv|Wi,s1=E|ZG|Zu|Yg;_BK(2)f0=s0|Z6|ZA|Zs|YF|Yr,f1=s0|Z8|Z9|ZU|YG|W0,f2=s1|Zn|YD|YN|W0,f3=s1|ZM|Y9|Yd|Yr;_BF(4)_P2(0x57715cfa,0x19a642bb)}}}}}else if(qF){if(!I){{u32 s0=pH|PR|VG|ZI|Zk,s1=B|vG|VH|ZI|Jc;_BK(2)f0=s0|ZL|Ze|Zn|Jr,f1=s0|ZM|ZS|Zh|DF,f2=s1|ZY|ZZ|Zp|WO,f3=s1|ZT|Yx|D4;_BF(4)_P2(0xe4d3e2,0x534f66c)}}}}if(!L){{u32 s0=B|qH|VG|ZG|WW,s1=vG|PR|UH|ZG|Zd,s2=ZI|Zy|WQ|Jo;_BK(3)f0=s0|ZO|ZZ|Zn|DF,f1=s0|ZM|ZW|ZY|Jr,f2=s1|ZS|Ze|Zp|Yx,f3=s1|ZL|ZT|Zh|WO,f4=s2|ZS|Zn|W1|D1;_BF(5)_P2(0x931ec168,0x96cee4e6)K1(4,0x6688d24f)}}}}if(!h){{u32 s0=n|x|UR|ZP|Zu,s1=c|G|ZI|Zq|WM,s2=E|ZX|J7|DA,s3=S|a|ZX|Zt|WL;_BK(4)f0=s0|Z8|ZU|Zb|Yl,f1=s0|Z6|ZQ|YB|Yc,f2=s1|Z5|ZE|Zn|YF|Yt,f3=s1|Z3|ZF|ZM|YG|W9,f4=s2|Zs|YX|W9|DB,f5=s2|ZU|Ya|Yt|DS,f6=s3|PM|UL|Zf|Zn|DT,f7=s3|QM|VL|Z4|Z6|ZM|Zg;_BF(8)_P4(0x485af8f8,0xc33cd308,0x8debcd49,0x902bcac7)}}}{u32 s0=B|X|ZI|Zu|WS,s1=A|d|ZX|Zv|JD;_BK(2)f0=s0|ZO|ZR|ZT|Zg|YW,f1=s0|ZN|ZY|Zf|YE|YL,f2=s1|ZD|ZJ|JL|JM,f3=s1|Z4|YM|JK|Jt;_BF(4)_P2(0xd2ded37e,0x9c09cd3f)}}}}if(!i){{u32 s0=x|D|US|ZX|Zq,s1=c|Zv|WL|D0,s2=A|N|Zv|Zy|Yn,s3=PU|j|ZI|Zt|WQ;_BK(4)f0=s0|Z5|ZU|Zf|Yc,f1=s0|Z3|Zg|YB|Yl,f2=s1|Zm|YS|Yd|Wu,f3=s1|ZJ|YN|YV|Wh,f4=s3|ZQ|ZU|Yc|JN,f5=s3|Zb|YB|Yl|Jy,f6=s2|ZO|Zn|JT|JX;_BF(7)_P3(0xdba0ea72,0x1045f1cb,0x1a7f1bd)K1(6,0x6b11c16b)}}}}if(L){{u32 s0=m|ZI|Zv|YY;_BK(1)f0=s0|vK|UI|ZC|Zp|DC,f1=s0|uK|VI|ZB|ZT|DE;_BF(2)_P1(0x498df761)}}}}else if(i){{u32 s0=O|ZG|Zq|WM;_BK(1)f0=s0|Z3|Z9|Zp|YI|Wa,f1=s0|Z5|ZA|ZT|YH|Wk;_BF(2)_P1(0x4414e445)}}}}}}if(!uE){if(!uF){if(!I){{u32 s0=pH|A|x|VG|RD|Yn,s1=b|WM|WU|DL,s2=pH|UG|G|Yu|W8,s3=qH|VG|E|YY|Yo;_BK(4)f0=s0|Yd|Wq|D3,f1=s0|C|YN|WY|DI,f2=s1|Z8|ZZ|Zc|Ww|Jj,f3=s1|Z6|ZW|Za|Wt|J1,f4=s2|Z6|ZF|ZZ|Y5|YF,f5=s2|Z8|ZE|ZW|Zx|YG,f6=s3|Z2|Z9|ZW|YD|YK,f7=s3|Z7|ZA|ZZ|Y4|Y9;_BF(8)_P4(0x4854e73c,0xc177dc68,0x755e6c0,0x4982f881)}}}{u32 s0=vG|UH|M|WM|Wd,s1=pH|UG|Zy|WE|WQ,s2=B|m|Zt|Ym|WW,s3=m|O|Zt|J7|JJ;_BK(4)f0=s0|Ze|Y8|YK|DS,f1=s0|Zh|Y4|YC|DB,f2=s2|Z2|Y5|YR|Ys,f3=s2|Z7|Zx|YQ|W1,f4=s3|Wb|Wx|JO|Jm,f5=s3|WD|Wl|J9|JP,f6=s1|Z7|ZW|Y5|Yv;_BF(7)_P3(0x4206f307,0x17f7f484,0xd73df02)K1(6,0xe261e7a3)}}}}if(!L){if(!B){{u32 s0=uG|UH|Ym|WT;_BK(1)f0=s0|ZW|ZY|Yd|Yh;_BF(1)K1(0,0x744bd0a7)}}}}if(!A){{u32 s0=vG|UH|JI|JY,s1=n|PU|WG|Jo;_BK(2)f0=s0|Z7|ZZ|YR|WY,f1=s0|C|Z2|ZW|YQ|Wq,f2=s1|Z2|Yq|WV|Wb,f3=s1|C|Z7|Yv|WH|Wl;_BF(4)_P2(0xde7ed038,0xd98d0dc)}}}}if(!D){{u32 s0=e|Zd|WG|DN,s1=vG|VH|E|Zi|WJ,s2=m|a|Zk|Zt|Wd;_BK(3)f0=s0|QK|VI|ZD|Yb|Jk,f1=s0|PK|UI|Z4|Yp|WH,f2=s1|ZW|Y9|YA|YN,f3=s1|ZZ|Y2|YD|Yd,f4=s2|Z8|Zc|YK|W2|Wl,f5=s2|Z6|Za|Y4|WF|Wb;_BF(6)_P3(0x1c7ad0aa,0xdfa8cf85,0x894ff3cd)}}}}if(!F){{u32 s0=b|Zi|Wf|DM,s1=pH|VG|M|Zi|W8,s2=uG|UH|G|Zd|Wd;_BK(3)f0=s0|Z6|ZZ|Zc|W7|JF,f1=s0|Z8|ZW|Za|WK|Wg,f2=s1|Ze|YA|YC|Yk,f3=s1|Zh|Y2|Y8|Yj,f4=s2|ZZ|YF|Yh|JR,f5=s2|ZW|Y3|YG|JQ;_BF(6)_P3(0x575deb6c,0xd42cc403,0x917fd1c4)}}}}if(B){{u32 s0=m|Zk|Zv|WE;_BK(1)f0=s0|Z7|Y5|Yq|Wl,f1=s0|Z2|Zx|Yv|Wb;_BF(2)_P1(0x840de60e)}}}}}if(!h){if(!B){{u32 s0=n|t|d|Zq|Wd,s1=d|Zv|WT|Wf,s2=c|Zq|JA|JD;_BK(3)f0=s0|Zg|Zx|WX|JC,f1=s0|C|Zf|Y3|WP|Wc,f2=s2|ZK|YQ|W9|WR,f3=s2|C|ZH|YR|Yt|WD,f4=s1|Zc|Wc|JT|Jj;_BF(5)_P2(0x13cd39b,0x1108cc50)K1(4,0xf719cfac)}}}}if(!A){{u32 s0=n|t|S|Zv|WG,s1=n|x|X|Zt|WJ,s2=X|Zu|WG|JE,s3=S|Zq|WJ|WT,s4=T|Zv|Ym|WS;_BK(5)f0=s0|Z2|ZL|Zf|YT|WH,f1=s0|C|Z7|ZS|Zg|Ye|WV,f2=s1|Zf|Y4|Ji|DU,f3=s1|C|Zg|Y2|Jb|DV,f4=s4|Z7|ZL|ZQ|Y2|Yf,f5=s4|C|Z2|ZS|Zb|Y4|YZ,f6=s2|ZL|ZQ|ZR|Ji|Jk,f7=s3|Z2|ZQ|ZS|YK|Ws;_BF(8)_P3(0x89c9f772,0x4febcdda,0xd82df39f)K1(6,0xb9ced1ed)K1(7,0x7feceb45)}}}{u32 s0=N|Zu|WE|WW;_BK(1)f0=s0|ZQ|Y5|YJ|JS,f1=s0|ZY|Zx|YU|JT;_BF(2)_P1(0x1a6ee7a0)}}}}if(!D){{u32 s0=t|Zt|W3|D9,s1=QC|VB|RA|Zi|Zu,s2=a|Zj|Ym|DA,s3=S|G|Zd|Zq|W3;_BK(4)f0=s1|Za|Zb|Yb|Jk,f1=s1|ZQ|Zc|Yp|WH,f2=s2|YK|W2|Wu|DC,f3=s2|Y4|WF|Wh|DE,f4=s3|Z5|Zb|YG|YK|YT,f5=s3|Z3|ZQ|Y4|YF|Ye,f6=s0|C|Z3|Zf|Y2|WX;_BF(7)_P3(0x5cfad08e,0xc9cff3e9,0x9ad8ea26)K1(6,0x8d2be9ac)}}}{u32 s0=X|E|Zj|Zv|JI;_BK(1)f0=s0|ZN|Zg|Y9|Jb|Jn,f1=s0|ZR|Zf|YD|Wq|Ji;_BF(2)_P1(0x4e3dd267)}}}}if(!F){{u32 s0=Zk|Zu|JA,s1=S|E|Zi|Zt|Ym;_BK(2)f0=s0|Za|Zf|YP|Jm,f1=s0|Zc|Zg|YO|WD,f2=s1|Z7|ZQ|Y5|YX|Wn,f3=s1|Z2|Zb|Zx|Ya|Ws;_BF(4)_P2(0xeacc26,0xd40ff467)}}}}if(B){{u32 s0=T|Zi|Zq|Wz,s1=c|Zj|Zv|W8;_BK(2)f0=s0|Z2|ZL|Zb|Yf|Jj,f1=s0|Z7|ZQ|ZS|YZ|Wt,f2=s1|ZH|Y5|Yq|Wu,f3=s1|ZK|Zx|Yv|Wh;_BF(4)_P2(0x51b8c54d,0xc48de62a)}}}}else if(F){{u32 s0=Zt|W8|WS;_BK(1)f0=s0|ZQ|Zc|Y3|Yb,f1=s0|Za|Zb|Yp|Jp;_BF(2)_P1(0xd56fe65c)}}}}}if(!i){if(!B){{u32 s0=T|Zu|WG|Wy,s1=n|PU|N|Zv|Wz,s2=Wd|J8|DA;_BK(3)f0=s0|Z7|ZO|Zf|YZ|Jj,f1=s0|Z2|ZY|Zg|Yf|Wt,f2=s1|ZL|YJ|WV|JL,f3=s1|C|ZS|YU|WH|JK,f4=s2|ZK|Y5|YR|Yt,f5=s2|ZH|Zx|YQ|W9;_BF(6)_P3(0xc242d7c7,0x1c3f8,0x5777f4a0)}}}}if(!A){{u32 s0=j|Zu|WJ|Wp,s1=j|Zt|WG|D7;_BK(2)f0=s0|Za|Y3|JG|JT,f1=s0|ZB|ZQ|Zc|We|Jp,f2=s1|Zg|We|Wj|JF;_BF(3)_P1(0x9c92ef19)K1(2,0x6ab7f32e)}}}}if(!D){{u32 s0=S|M|Zj|Zv|W3,s1=d|M|Zd|Zq|JI;_BK(2)f0=s0|Z2|Zf|YS|Ye|Yh,f1=s0|Z7|Zg|Y3|YT|YV,f2=s1|QQ|VP|ZQ|JB|Jz,f3=s1|PQ|UP|Zb|WR|Wj;_BF(4)_P2(0x49a1c8e5,0x9d44f0a4)}}}}if(!F){{u32 s0=O|Zd|Wz|DA,s1=T|O|Zk|Zu|W8,s2=QU|VS|Zv|Wd,s3=PH|VG|Zd|JJ;_BK(4)f0=s0|YH|W9|JR|Jk,f1=s0|YI|Yt|WH|JQ,f2=s1|Z3|Zg|YK|YZ|J9,f3=s1|Z5|Zf|Y4|Yf|Wx,f4=s2|Za|Zg|Y3|YO,f5=s2|Zc|Zf|YP|Jp,f6=s3|Z6|Zf|WP|Jz,f7=s3|Z8|Zg|WR|WX;_BF(8)_P4(0x11e3c38e,0x84d6e0e9,0x4695f4d6,0x96c0fb22)}}}{u32 s0=X|M|Zi|Zt|JA;_BK(1)f0=s0|Y8|JH|JT|Ji,f1=s0|ZB|ZQ|YC|WY|Jb;_BF(2)_P1(0xd393eee5)}}}}if(A){{u32 s0=N|Zk|Zq|Ym;_BK(1)f0=s0|Zg|Y5|YU|DV,f1=s0|Zf|Zx|YJ|DU;_BF(2)_P1(0x8994f52a)}}}}else if(F){{u32 s0=Zq|WW|JJ;_BK(1)f0=s0|Zb|Zc|Yp|Jm,f1=s0|ZQ|Za|Yb|WD;_BF(2)_P1(0x9310deac)}}}}}if(I){{u32 s0=pH|VG|YY|WE;_BK(1)f0=s0|Zc|Yb|Yh|W4,f1=s0|Za|Y3|Yp|Yy;_BF(2)_P1(0xcd64c28d)}}}}else if(L){{u32 s0=vG|UH|Ym|WI;_BK(1)f0=s0|Z5|Y5|W4|JB,f1=s0|Z3|Zx|Yy|Wj;_BF(2)_P1(0x5b4ef589)}}}}else if(h){{u32 s0=t|Zu|W3|WQ,s1=G|Zt|WG|WL,s2=E|Zq|WI|Wf,s3=b|Zv|WJ|Wi;_BK(4)f0=s0|ZY|Y2|Yj|Yr,f1=s0|C|ZO|Y4|Yk|W0,f2=s1|Z6|ZF|YG|Wk|Jw,f3=s1|Z8|ZE|YF|WV|Wa,f4=s2|YD|Wa|JF|DS,f5=s2|Y9|Wg|Wk|DB,f6=s3|Z8|Za|YA|Wk|Ww,f7=s3|Z6|Zc|Y2|Wa|J1;_BF(8)_P4(0x85dae997,0x96cbf4c3,0xd81cea82,0x50e9ce6b)}}}{u32 s0=Zt|Y6|J3|JA;_BK(1)f0=s0|Z2|YR|W0|Jz;_BF(1)K1(0,0x2fefe908)}}}}else if(i){{u32 s0=M|Zu|WG|WM;_BK(1)f0=s0|YC|YN|Yr|Jj,f1=s0|Y8|Yd|W0|Wt;_BF(2)_P1(0x45b2d600)}}}}}if(!vF){if(!I){if(!B){{u32 s0=m|Zt|W8|JY,s1=pH|VG|Wf|J8,s2=WU|DK|DN;_BK(3)f0=s0|ZK|Y3|YQ|Ys,f1=s0|ZH|YR|W1|Jp,f2=s1|ZO|Ze|Yw|JF,f3=s1|ZY|Zh|WC|Wg,f4=s2|ZS|WO|Wb|JF;_BF(5)_P2(0x51176641,0x52a46951)K1(4,0xa7327a76)}}}}if(!A){{u32 s0=WS|WZ|DM;_BK(1)f0=s0|ZH|ZW|Y2|YR,f1=s0|C|ZK|ZZ|Y4|YQ;_BF(2)_P1(0xdee17a0d)}}}}if(!D){{u32 s0=uG|UH|e|Zj|WZ,s1=G|Zd|Jd|DN;_BK(2)f0=s0|Zc|YK|YO|Yz,f1=s0|Za|Y4|YP|W5,f2=s1|Ys|Wo|JH|JQ,f3=s1|W1|WY|J5|JR;_BF(4)_P2(0xcf037a7b,0x1e1667bd)}}}}if(!F){{u32 s0=pH|VG|O|Zd|Yo,s1=b|Zk|WE|Jo,s2=vG|UH|a|Zk|Jd,s3=m|E|Zi|Zv|JJ;_BK(4)f0=s0|Z3|ZE|Zh|YA|YI,f1=s0|Z5|ZF|Ze|Y2|YH,f2=s1|Yh|WK|Wl|DQ,f3=s1|Z4|Z5|Y3|W7|Wb,f4=s2|Ze|WF|Jm|DE,f5=s2|Zh|W2|WD|DC,f6=s3|YD|Yx|W1|Jz,f7=s3|Y9|Ys|WO|WR;_BF(8)_P4(0x14305e7f,0x842441bd,0x62645b4,0x50c179fc)}}}}if(B){{u32 s0=vG|VH|Zi|Wf;_BK(1)f0=s0|ZK|ZZ|YR|Jj,f1=s0|ZH|ZW|YQ|Wt;_BF(2)_P1(0x57744cdf)}}}}}if(!L){{u32 s0=qH|PR|VG|Zj|WU,s1=B|vG|UH|WU|Wy,s2=vG|UH|O|Yu|WJ,s3=pH|UG|e|W3|WI,s4=QU|W3|J3|DL;_BK(5)f0=s0|WC|JF|D3,f1=s0|Yw|Wg|DI,f2=s1|ZH|Ze|Yq|Jj,f3=s1|ZK|Zh|Yv|Wt,f4=s2|Zh|YI|YK|JP,f5=s2|Ze|Y4|YH|JO,f6=s3|Z8|YA|Yz|WX,f7=s3|Z6|Y2|W5|WP,f8=s4|ZL|ZW|Y4|Yx,f9=s4|C|ZS|ZZ|Y2|WO;_BF(10)_P5(0xc15e7bdb,0xc48e5e55,0x821a697b,0x59294d7f,0x48cb4d09)}}}{u32 s0=pH|VG|a|WL|JI,s1=m|M|Zt|YY|Jd;_BK(2)f0=s0|Ze|Wm|Jz|DT,f1=s0|Z4|Z6|Zh|WR|Wr,f2=s1|YC|Wl|Jm|DG,f3=s1|Y8|WD|Wb|D1;_BF(4)_P2(0x900c72b0,0xcd6f457e)}}}}if(!h){if(!B){{u32 s0=j|Zv|WU|Ju,s1=d|Zq|WE|Wy,s2=S|Zv|WW|JJ;_BK(3)f0=s0|ZC|ZD|Zg|WV|JN,f1=s0|C|Zf|WH|Jy|DD,f2=s1|Zg|Yh|WB|Wc,f3=s1|Zf|Y3|WN|JC,f4=s2|ZK|ZO|Zb|Ye|Jz,f5=s2|ZH|ZQ|ZY|YT|WR;_BF(6)_P3(0xc01d5984,0x47dc415e,0x9339791f)}}}}if(!A){{u32 s0=N|Zu|Wd|JY,s1=N|Zt|Wf|DK,s2=X|Zt|WZ|Jc;_BK(3)f0=s0|ZY|Y3|Je|Jh,f1=s0|Zb|JS|JX|Jp,f2=s2|ZL|YA|YL|JL,f3=s2|ZS|Y2|YW|JK,f4=s1|ZN|ZO|Zf|JF|Jh;_BF(5)_P2(0x5c8e7565,0x90b5f1f)K1(4,0xaaab6952)}}}}if(!D){{u32 s0=t|US|Zu|Wz,s1=pH|UG|k|Zd|WJ,s2=VS|Zt|Zy|Yo,s3=S|O|Zk|Zv|Ym;_BK(4)f0=s0|ZD|Zb|Yp|WV,f1=s0|C|Z4|ZQ|Yb|WH,f2=s1|Z8|YA|Yc|WA,f3=s1|Z6|Y2|Yl|W6,f4=s3|Z8|Zg|YH|Ye|Yh,f5=s3|Z6|Zf|Y3|YI|YT,f6=s2|Z3|Zg|YA|WN;_BF(7)_P3(0x1a1a424b,0x19a94d5b,0x89bd5299)K1(6,0xec3f5e7c)}}}{u32 s0=N|E|Zi|Zq|JA;_BK(1)f0=s0|ZR|Zb|YX|JX|Jz,f1=s0|ZN|ZQ|Ya|WR|Jh;_BF(2)_P1(0x5d586ad8)}}}}if(!F){{u32 s0=M|Zi|WU|DA,s1=T|M|Zj|Zu|Yo,s2=N|G|Zd|Zt|JI;_BK(3)f0=s0|YS|Yt|Jk|DB,f1=s0|YV|W9|WH|DS,f2=s1|ZH|Zf|YC|YK|YZ,f3=s1|ZK|Zg|Y4|Y8|Yf,f4=s2|QO|UN|ZQ|Yp|JH,f5=s2|PO|VN|Zb|Yb|WY;_BF(6)_P3(0xd1ff59f2,0x44ca7a95,0x138f7499)}}}}if(A){{u32 s0=j|Zj|Zq|W3;_BK(1)f0=s0|Z4|Y5|JL|JN,f1=s0|ZD|Zx|JK|Jy;_BF(2)_P1(0x49886f56)}}}}}if(!i){if(!B){{u32 s0=WE|Wp|DA,s1=X|Zq|WU|JD,s2=S|Zu|W8|WS,s3=T|Zt|WT|WZ;_BK(4)f0=s0|Z2|Y3|YQ|Yt,f1=s0|Z7|YR|W9|Jp,f2=s1|ZQ|YL|Wt|JS,f3=s1|C|ZY|YW|Wg|JT,f4=s2|ZK|ZQ|ZY|Zx|YT,f5=s2|C|ZH|ZO|Zb|Y3|Ye,f6=s3|ZH|ZO|ZQ|Yh|J0;_BF(7)_P3(0x11976665,0x13647b47,0xd54641ef)K1(6,0x72875935)}}}}if(!A){{u32 s0=T|Zu|JJ|JY,s1=d|Zt|WS|Wz,s2=j|Zu|WZ|J8,s3=c|Zu|JE|Jd;_BK(4)f0=s0|ZH|ZL|Zb|Yf|WY,f1=s0|C|ZK|ZQ|ZS|YZ|Wq,f2=s1|Zb|Yc|WH|JM,f3=s1|C|ZQ|Yl|WV|Jt,f4=s2|ZB|ZD|Zb|Y5|We,f5=s2|Z4|Zx|JG|Je,f6=s3|ZO|YN|W9|JH;_BF(7)_P3(0xd8b259aa,0x5db36506,0xda727ddc)K1(6,0xbba266fa)}}}}if(!D){{u32 s0=c|E|Zj|Zv|Wz,s1=uG|UH|k|Zk|Yo,s2=T|E|Zi|Zq|W8,s3=PU|Zq|Jd|D9;_BK(4)f0=s0|YX|Yd|Wh|Jw,f1=s0|YN|Ya|WV|Wu,f2=s1|Z4|YK|YO|WA,f3=s1|ZD|Y4|YP|W6,f4=s2|ZK|ZQ|YA|YD|Wv,f5=s2|ZH|Zb|Y2|Y9|J0,f6=s3|C|Z3|Zg|Yc|WY;_BF(7)_P3(0x4c516570,0x8f837a5f,0xd9644617)K1(6,0x8db44399)}}}}if(!F){{u32 s0=vS|VU|Zv|WE,s1=c|G|Zk|Zu|WU,s2=S|a|Zi|Zv|Wz,s3=c|b|Zj|Zq|W8;_BK(4)f0=s0|ZD|Zg|Y5|YP,f1=s0|Z4|Zf|Zx|YO,f2=s1|YG|Wu|JF|JP,f3=s1|YF|Wg|Wh|JO,f4=s2|PM|VL|Zb|JF|DC,f5=s2|QM|UL|ZQ|Wg|DE,f6=s3|Z3|Za|Yh|WK|Wu,f7=s3|Z5|Zc|Y3|W7|Wh;_BF(8)_P4(0x756613,0x2867b31,0x519162fe,0xc4a44199)}}}{u32 s0=T|G|Zd|Zt|Yo,s1=N|M|Zj|Zu|JI;_BK(2)f0=s0|Z6|Zb|Yf|Yh|J5,f1=s0|Z8|ZQ|Y3|YZ|Wo,f2=s1|YS|JK|Jh|Jm,f3=s1|YV|WD|JL|JX;_BF(4)_P2(0x97b35856,0xc0f6565a)}}}}if(B){{u32 s0=d|Zi|Zu|Ym,s1=S|Zk|Zt|JA;_BK(2)f0=s0|ZQ|Yh|WN|JM,f1=s0|Zb|Y3|WB|Jt,f2=s1|ZH|ZL|Zf|YT|Jz,f3=s1|ZK|ZS|Zg|Ye|WR;_BF(4)_P2(0xd42653d4,0xc36b95)}}}}else if(A){{u32 s0=X|Zd|Zv|W3;_BK(1)f0=s0|Zb|YA|YW|JS,f1=s0|ZY|Y2|YL|Je;_BF(2)_P1(0x9af14d95)}}}}else if(D){{u32 s0=n|t|Zq|WG,s1=Zv|WJ|WT;_BK(2)f0=s0|Z4|Zf|YP|WV,f1=s0|C|ZD|Zg|YO|WH,f2=s1|Z6|ZQ|YA|WB;_BF(3)_P1(0x89e050c1)K1(2,0x7fc54cf6)}}}}}if(I){{u32 s0=m|Zt|WU|J7;_BK(1)f0=s0|uK|UI|Z8|WN|Jj,f1=s0|vK|VI|Z6|WB|Wt;_BF(2)_P1(0x88375f58)}}}}else if(h){{u32 s0=O|Zu|Yu|Wf,s1=B|Zu|Yo|Wy;_BK(2)f0=s0|Z3|ZE|YH|W0|Jj,f1=s0|Z5|ZF|YI|Yr|Wt,f2=s1|ZO|YK|Yr|WO,f3=s1|ZY|Y4|Yx|W0;_BF(4)_P2(0x85ae4c7c,0xc33a7b52)}}}}else if(i){{u32 s0=PR|Zi|Zq|WJ,s1=a|Zu|WI|WZ,s2=e|Zt|WL|Jd,s3=B|PU|RD|Zv|Yn;_BK(4)f0=s0|ZL|YK|Yx|Wk,f1=s0|ZS|Y4|WO|Wa,f2=s1|Y5|Wk|Wm|DP,f3=s1|Zx|Wa|Wr|DR,f4=s2|uI|PK|Z3|Wj|Jn,f5=s2|vI|QK|Z5|Wq|JB,f6=s3|ZY|W0|WC|WY,f7=s3|C|ZO|Yr|Yw|Wq;_BF(8)_P4(0x50c069d8,0x5d827c1b,0x94a743d4,0x854543a2)}}}}}if(uF){{u32 s0=I|t|Zr|WQ|JJ,s1=I|b|Zl|Wz|J7,s2=I|G|Zw|YY|Yo,s3=I|E|Zo|Yu|W8;_BK(4)f0=s0|WC|Wq|D4,f1=s0|C|ZY|ZZ|Yw|WY,f2=s1|ZW|Ww|Jj|DR,f3=s1|ZZ|Wt|J1|DP,f4=s2|Z3|ZF|ZW|Y5|Wo,f5=s2|Z5|ZE|ZZ|Zx|J5,f6=s3|ZZ|YK|Ya|D1,f7=s3|ZW|Y4|YX|DG;_BF(8)_P4(0x341fcbe,0x8a62c7ea,0x4c40fd42,0x297e303)}}}{u32 s0=L|M|Zr|Yg|Yo,s1=PJ|Zr|Yu|WZ,s2=I|Zw|Y6|WZ|J3,s3=h|YY|JI|Jx,s4=i|WI|Jd|Jv;_BK(5)f0=s0|Zh|YA|YV|WO,f1=s0|Ze|Y2|YS|Yx,f2=s1|ZB|Yh|Yy|DE,f3=s1|ZC|Y3|W4|DC,f4=s3|Z4|Z5|JK|Jm,f5=s3|WD|JL|DQ,f6=s4|Z3|Zg|WB|Jz,f7=s4|Z5|Zf|WN|WR,f8=s2|Y5|D3|DG;_BF(9)_P4(0x9f39df81,0x8671d90f,0x4bffd7a4,0xddd5e0a0)K1(8,0xa974fc21)}}}}else if(vF){{u32 s0=L|QR|Zk|Zo|Wz,s1=I|A|Zr|WG|WW,s2=h|k|Zw|Wd|Wi,s3=I|O|Zr|W8|WI;_BK(4)f0=s0|Yd|JF|D4,f1=s0|ZY|ZZ|YN|Wg,f2=s1|ZL|Zh|YN|JF,f3=s1|ZS|Ze|Yd|Wg,f4=s2|Z5|YA|W6|Wj,f5=s2|Z3|Y2|WA|JB,f6=s3|Z6|ZE|Ze|YA|Wx,f7=s3|Z8|ZF|Zh|Y2|J9;_BF(8)_P4(0x8a4b6059,0x19b172d3,0x52bc56d9,0x5f2545fd)}}}{u32 s0=L|e|Zw|Ym|WL,s1=L|PU|Zl|Ym|WQ,s2=L|a|Zr|WI|JA;_BK(3)f0=s0|Z5|YA|W5|WN,f1=s0|Z3|Y2|Yz|WB,f2=s1|ZO|ZZ|Y4|Yj,f3=s1|C|ZW|ZY|Y2|Yk,f4=s2|Z5|Zc|Zh|Wm|Jz,f5=s2|Z3|Za|Ze|WR|Wr;_BF(6)_P3(0x123c56fd,0x3de568b,0xdb196932)}}}}}if(!vE){if(!uF){if(!I){if(!A){{u32 s0=Wp|Wz|DM,s1=vG|VH|Yo|D7,s2=QU|m|RD|Zt|Yn;_BK(3)f0=s0|ZH|Ze|Yq|Wg,f1=s0|C|ZK|Zh|Yv|Wt,f2=s2|ZK|YR|W1|WR,f3=s2|C|ZH|YQ|Ys|WD,f4=s1|Yh|Yw|D4;_BF(5)_P2(0x1c8584bf,0xcf63845b)K1(4,0xeaa09888)}}}}if(!D){{u32 s0=M|Zj|W3|DL,s1=vG|VH|G|Zk|WZ,s2=m|e|Zi|Zv|Jd;_BK(3)f0=s0|Ze|Y8|YA|Yx,f1=s0|Zh|Y2|YC|WO,f2=s1|ZZ|Yh|J5|JQ,f3=s1|ZW|Y3|Wo|JR,f4=s2|PK|VI|Za|YO|Jm,f5=s2|QK|UI|Zc|YP|WD;_BF(6)_P3(0x4ac78c2c,0xf9499eb,0xde81842d)}}}}if(!F){{u32 s0=uG|UH|E|Zj|WE,s1=a|Zd|WZ|Jo,s2=vG|UH|b|Zd|JJ;_BK(3)f0=s0|ZW|YA|YD|WC,f1=s0|ZZ|Y2|Y9|Yw,f2=s1|Z4|Z6|YK|WF|Wl,f3=s1|Y4|W2|Wb|DT,f4=s2|Ze|WK|JH|DP,f5=s2|Zh|W7|WY|DR;_BF(6)_P3(0x414387aa,0x17a4bbe2,0x95a6bfeb)}}}}if(A){{u32 s0=Zd|WJ|DN;_BK(1)f0=s0|ZH|Y5|Yv|Wl,f1=s0|ZK|Zx|Yq|Wb;_BF(2)_P1(0x1ae6ae21)}}}}}if(!L){{u32 s0=t|WG|J3|DL,s1=O|YY|Wf|Jo,s2=qH|A|VG|WJ|WT,s3=A|Yo|Jc|Jo,s4=qH|VG|G|Yg|W3;_BK(5)f0=s0|ZO|Ze|Yw|Wt,f1=s0|C|ZY|Zh|WC|Wg,f2=s1|YH|W1|JQ|Jk,f3=s1|YI|Ys|WH|JR,f4=s3|ZK|Y5|YQ|Ys,f5=s3|ZH|Zx|YR|W1,f6=s4|Z8|ZE|ZZ|Y5|J5,f7=s4|Z6|ZF|ZW|Zx|Wo,f8=s2|ZH|ZW|Y5|Yq;_BF(9)_P4(0x8aafb3bb,0xcf888b85,0x891cbcab,0x99beaeef)K1(8,0x7c8aaf8c)}}}{u32 s0=pH|UG|E|Ym|Wi,s1=M|WI|WZ|DM,s2=pH|VG|b|Yu|JA;_BK(3)f0=s0|ZW|Y9|YK|DG,f1=s0|ZZ|Y4|YD|D1,f2=s1|Ze|YC|YK|Jr,f3=s1|Zh|Y4|Y8|DF,f4=s2|Z4|Z5|Ze|J1|Jn,f5=s2|Zh|Wq|Ww|DQ;_BF(6)_P3(0xd769b0ae,0xdcedbb28,0x38c88ef)}}}}if(!h){if(!B){{u32 s0=n|t|j|Zv|WE,s1=T|Zv|Jc|Jd,s2=N|Zu|JI|Ju;_BK(3)f0=s0|ZB|ZD|Zb|Y3|We,f1=s0|Z4|JG|Je|Jp,f2=s1|ZH|ZL|Zb|Yf|Jn,f3=s1|ZK|ZQ|ZS|YZ|Wq,f4=s2|Zb|WR|JS|Jh,f5=s2|C|ZY|WD|JX|Je;_BF(6)_P3(0x279a736,0xb98340,0xc2fa977f)}}}}if(!A){{u32 s0=c|Zq|WZ|Wy,s1=j|RD|Zq|Y6|Yn;_BK(2)f0=s0|Z2|Y5|YQ|Yt,f1=s0|Z7|Zx|YR|W9,f2=s1|ZQ|Yl|JH|JN;_BF(3)_P1(0xc99cbc8f)K1(2,0xa84ca7a9)}}}}if(!D){{u32 s0=d|M|Zi|Zt|Wz,s1=T|O|Zd|Zv|W3,s2=QU|US|Zu|WZ;_BK(3)f0=s0|QQ|UP|Zg|Yc|Jw,f1=s0|PQ|VP|Zf|Yl|WV,f2=s1|Z5|Zg|YI|YK|Yf,f3=s1|Z3|Zf|Y4|YH|YZ,f4=s2|ZD|Zg|Y3|YP,f5=s2|Z4|Zf|YO|Jp;_BF(6)_P3(0x5fbfa423,0x1a3da8c6,0xd87ebcf9)}}}}if(!F){{u32 s0=QH|UG|Zi|Wf,s1=X|M|Zd|Zq|WU,s2=S|M|Zi|Zu|W8,s3=c|O|Zi|Zq|JI;_BK(4)f0=s0|Z3|Zb|WN|Jw,f1=s0|Z5|ZQ|WB|WV,f2=s1|ZB|Zf|YL|YS|JF,f3=s1|ZC|Zg|YV|YW|Wg,f4=s2|ZK|Zf|YT|YV|Yh,f5=s2|ZH|Zg|Y3|YS|Ye,f6=s3|Wh|Wx|JP|Jm,f7=s3|WD|Wu|J9|JO;_BF(8)_P4(0x543bafa5,0x1168ba62,0xd74a80ca,0xd3189709)}}}}if(B){{u32 s0=N|Zd|Zt|Yo;_BK(1)f0=s0|ZS|Y5|JK|JX,f1=s0|ZL|Zx|JL|Jh;_BF(2)_P1(0x177fbd05)}}}}else if(F){{u32 s0=Zt|Wf|J8;_BK(1)f0=s0|Z4|Zf|YP|Jk,f1=s0|ZD|Zg|YO|WH;_BF(2)_P1(0x51eb8a2b)}}}}}if(!i){if(!B){{u32 s0=X|Zq|WE|JY,s1=WS|WU|DA,s2=T|Zu|Yo|Ju,s3=N|Zv|WJ|Jc;_BK(4)f0=s0|ZL|Y4|YL|JL,f1=s0|C|ZS|Y2|YW|JK,f2=s1|Z2|Yv|WV|Wh,f3=s1|C|Z7|Yq|WH|Wu,f4=s2|ZH|ZQ|ZS|Y2|YZ,f5=s2|C|ZK|ZL|Zb|Y4|Yf,f6=s3|ZY|Y5|Je|Jh,f7=s3|Zb|Zx|JS|JX;_BF(8)_P4(0xd10085f5,0xd3f398d7,0x46c6bbb0,0x8485af8f)}}}{u32 s0=S|Zt|WE|D7,s1=d|Zu|JE|JJ;_BK(2)f0=s0|ZK|ZL|ZQ|YK|Wn,f1=s1|Zf|JM|Jn|DD;_BF(2)K1(0,0xe107a36a)K1(1,0x35e29b2b)}}}}if(!A){{u32 s0=d|Zt|WZ|Wp,s1=x|S|RD|Zu|Yn,s2=X|Zv|WT|Jd;_BK(3)f0=s0|Zg|Zx|WB|Wc,f1=s0|C|Zf|Y3|WN|JC,f2=s1|ZK|ZO|Zb|Ye|WD,f3=s1|C|ZH|ZQ|ZY|YT|WR,f4=s2|ZN|ZO|Zg|YL|Jm;_BF(5)_P2(0x9fd79bb4,0x4b32a3f5)K1(4,0x7b35856a)}}}}if(!D){{u32 s0=X|E|Zk|Zu|Wz,s1=PB|VC|RD|Zd|Zv,s2=S|E|Zj|Zq|Yo;_BK(3)f0=s0|ZQ|ZR|YW|YX|Jj,f1=s0|ZN|Zb|YL|Ya|Wt,f2=s1|ZD|Zf|YO|Jm,f3=s1|Z4|Zg|YP|WD,f4=s2|ZH|ZQ|Y5|Ya|Ws,f5=s2|ZK|Zb|Zx|YX|Wn;_BF(6)_P3(0x8cc686e0,0x9e018409,0x4ae4bc48)}}}}if(!F){{u32 s0=Zj|Zv|WU,s1=t|uS|C|Zq|W8,s2=c|a|Zi|Zq|Yo,s3=S|G|Zk|Zt|W8;_BK(4)f0=s0|ZD|Zb|Yp|Jk,f1=s0|Z4|ZQ|Yb|WH,f2=s2|Z6|Zc|YK|WF|Wu,f3=s2|Z8|Za|Y4|W2|Wh,f4=s3|Z3|Zb|YK|Ye|Wo,f5=s3|Z5|ZQ|Y4|YT|J5,f6=s1|C|Z5|Zf|Y2|WB;_BF(7)_P3(0xc21198a1,0x5724bbc6,0x433a209)K1(6,0x13c0a183)}}}}if(B){{u32 s0=T|Zd|Zt|JI;_BK(1)f0=s0|ZK|ZO|Zf|YZ|Jn,f1=s0|ZH|ZY|Zg|Yf|Wq;_BF(2)_P1(0x934391ca)}}}}else if(A){{u32 s0=c|Zi|Zu|W3;_BK(1)f0=s0|Z7|Y5|Yv|Wu,f1=s0|Z2|Zx|Yq|Wh;_BF(2)_P1(0x5a66ae05)}}}}else if(D){{u32 s0=Zq|W3|Ju;_BK(1)f0=s0|Z4|ZQ|Y3|Yp,f1=s0|ZD|Zb|Yb|Jp;_BF(2)_P1(0x4b84ae73)}}}}}if(I){{u32 s0=Yo|WM|DM;_BK(1)f0=s0|Z3|Y5|Yc|W4,f1=s0|Z5|Zx|Yl|Yy;_BF(2)_P1(0xc5a5bda6)}}}}else if(L){{u32 s0=WJ|Wi|DL;_BK(1)f0=s0|Z4|Yh|Yp|W4,f1=s0|ZD|Y3|Yb|Yy;_BF(2)_P1(0x538f8aa2)}}}}else if(h){{u32 s0=M|Zv|Yu|Jd;_BK(1)f0=s0|YV|WC|Wk|Jn,f1=s0|YS|Yw|Wa|Wq;_BF(2)_P1(0x87498287)}}}}else if(i){{u32 s0=A|Zv|W8|Wp,s1=Zq|Zy|WU|J3,s2=b|Zu|YY|WE,s3=G|Zq|Wi|Jd,s4=E|Zt|Yg|JJ;_BK(5)f0=s0|ZO|Y2|Yr|WO,f1=s0|C|ZY|Y4|Yx|W0,f2=s2|YA|Wk|J1|DE,f3=s2|Y2|Wa|Ww|DC,f4=s3|Z3|ZE|Yr|Wo|Jz,f5=s3|Z5|ZF|W0|WR|J5,f6=s4|Ya|W0|JH|Jr,f7=s4|YX|Yr|WY|DF,f8=s1|ZK|Yq|Wa|Jw;_BF(9)_P4(0x1b31a1b8,0xce028644,0x5430a044,0x1ae7be05)K1(8,0xed14bd8f)}}}}}if(!vF){if(!I){{u32 s0=a|Wi|Wz|DL,s1=M|WG|J7|Jo,s2=qH|VG|e|W8|WM,s3=pH|B|VG|W8|WS;_BK(4)f0=s0|Z5|ZZ|Za|Wr|Jw,f1=s0|Z3|ZW|Zc|WV|Wm,f2=s1|Z2|Z9|YV|Ys|Jk,f3=s1|Z7|ZA|YS|W1|WH,f4=s2|Z6|YA|Yz|WB,f5=s2|Z8|Y2|W5|WN,f6=s3|Y4|Yk|DI,f7=s3|C|Y2|Yj|D3;_BF(8)_P4(0x52f72637,0xf9411f9,0xc7c20550,0xd6200526)}}}{u32 s0=O|Yg|WE|DM,s1=pH|PR|UG|Zk|JA,s2=B|JA|Jc|DM;_BK(3)f0=s0|Zh|YK|J9|JO,f1=s0|Ze|Y4|Wx|JP,f2=s1|ZO|Ze|YN|JH,f3=s1|ZY|Zh|Yd|WY,f4=s2|Z7|ZZ|YR|Jn,f5=s2|Z2|ZW|YQ|Wq;_BF(6)_P3(0x1cf12154,0x3a52f5c,0x6750ad2)}}}}if(!L){if(!B){{u32 s0=vG|UH|Wd|Ju,s1=WW|JJ|DL,s2=m|Zv|JA|D7;_BK(3)f0=s0|Z7|ZW|Y2|YQ,f1=s0|C|Z2|ZZ|Y4|YR,f2=s1|Yd|JH|D3,f3=s1|YN|WY|DI,f4=s2|ZY|Yj|W1|JH;_BF(5)_P2(0x400a3222,0x905f3dd6)K1(4,0x65c92ef1)}}}}if(!A){{u32 s0=n|x|W3|Jo;_BK(1)f0=s0|Z2|Y3|YR|Ys,f1=s0|Z7|YQ|W1|Jp;_BF(2)_P1(0xcffc2e6e)}}}}if(!D){{u32 s0=m|G|Zi|Zv|WG,s1=m|b|Zd|Zt|WJ,s2=O|Zk|Ym|DL;_BK(3)f0=s0|YG|Wl|JF|JO,f1=s0|YF|Wb|Wg|JP,f2=s1|Z5|Za|Yh|W7|Wl,f3=s1|Z3|Zc|Y3|WK|Wb,f4=s2|Z5|ZF|Zh|YA|J9,f5=s2|Z3|ZE|Ze|Y2|Wx;_BF(6)_P3(0xdced333a,0x1acf0992,0x8adb1650)}}}}if(!F){{u32 s0=a|Zj|WG|DM,s1=E|Zd|Wf|DN,s2=vG|VH|e|Zi|Wd;_BK(3)f0=s0|Z3|ZZ|Za|W2|Jk,f1=s0|Z5|ZW|Zc|WF|WH,f2=s1|Ya|Yk|Wb|Jw,f3=s1|YX|Yj|WV|Wl,f4=s2|Z4|YK|YP|Yz,f5=s2|ZD|Y4|YO|W5;_BF(6)_P3(0xc4dd1133,0x923a2d7b,0x51e83254)}}}}if(B){{u32 s0=uG|UH|Zd|JJ;_BK(1)f0=s0|Z2|Ze|Yq|Jn,f1=s0|Z7|Zh|Yv|Wq;_BF(2)_P1(0x958f1858)}}}}}if(!h){if(!B){{u32 s0=j|Zv|Wd|Wy,s1=X|Zt|WS|JA;_BK(2)f0=s0|Za|Y5|JG|JT,f1=s0|ZB|ZQ|Zc|Zx|We,f2=s1|Zg|Wq|Ji|DV,f3=s1|C|Zf|WY|Jb|DU;_BF(4)_P2(0x449935f3,0xd19f2fc0)}}}}if(!A){{u32 s0=T|Zv|Wf|Wp,s1=n|t|c|Zq|WJ,s2=c|Zv|WG|WT,s3=T|Zq|Wd|D7,s4=S|Zv|W3|Ju;_BK(5)f0=s0|Z7|ZO|Zf|YZ|Wg,f1=s0|C|Z2|ZY|Zg|Yf|Wt,f2=s1|ZK|Y3|YR|Yt,f3=s1|ZH|YQ|W9|Jp,f4=s4|Z2|ZO|ZQ|Zx|Ye,f5=s4|C|Z7|ZY|Zb|Y3|YT,f6=s2|ZL|WC|Wh|JF,f7=s3|Z7|ZQ|ZY|Yh|Wv;_BF(8)_P3(0x1a490d2d,0x8f7c2e4a,0x4bad09c0)K1(6,0x7959327d)K1(7,0xec6c111a)}}}{u32 s0=d|Zq|JD|JI;_BK(1)f0=s0|Zf|WD|Wc|JB,f1=s0|C|Zg|WR|Wj|JC;_BF(2)_P1(0x9f483181)}}}}if(!D){{u32 s0=uS|VU|Zu|WJ,s1=QU|Zt|WG|D9,s2=b|Zi|W3|DA,s3=T|G|Zk|Zq|Ym,s4=c|E|Zk|Zu|JI;_BK(5)f0=s0|Za|Zg|Y5|YO,f1=s0|Zc|Zf|Zx|YP,f2=s2|Yh|W7|Wu|DR,f3=s2|Y3|WK|Wh|DP,f4=s3|Z8|Zb|YF|YZ|Yh,f5=s3|Z6|ZQ|Y3|YG|Yf,f6=s4|Y9|Yw|W9|Jz,f7=s4|YD|Yt|WC|WR,f8=s1|C|Z6|ZQ|Wg|JB;_BF(9)_P4(0x9e9e2e3c,0x5a4f09b6,0x9581079,0x8eaa31f7)K1(8,0x4f4f171e)}}}}if(!F){{u32 s0=N|M|Zk|Zv|Wz,s1=vG|VH|k|Zd|Ym,s2=T|E|Zj|Zt|W3,s3=c|G|Zj|Zv|JA;_BK(4)f0=s0|Y8|YJ|Je|Jk,f1=s0|ZB|Zb|YC|YU|WH,f2=s1|Zc|YK|YP|WA,f3=s1|Za|Y4|YO|W6,f4=s2|Z2|ZQ|Y9|YA|J0,f5=s2|Z7|Zb|Y2|YD|Wv,f6=s3|Yt|Wo|JH|JR,f7=s3|W9|WY|J5|JQ;_BF(8)_P4(0x20d02dd,0x11683270,0x478f0e38,0xc07d2fb6)}}}{u32 s0=S|a|Zd|Zu|JI;_BK(1)f0=s0|QM|UL|Z5|Zc|Zf|JH,f1=s0|PM|VL|Z3|Za|Zg|WY;_BF(2)_P1(0x936a3679)}}}}if(B){{u32 s0=S|Zj|Zq|WU,s1=X|Zk|Zu|W8;_BK(2)f0=s0|Z7|ZO|Zb|Ye|Jw,f1=s0|Z2|ZQ|ZY|YT|WV,f2=s1|ZY|YA|JT|Jb,f3=s1|ZQ|Y2|JS|Ji;_BF(4)_P2(0xc2383f12,0x41a05ba)}}}}else if(A){{u32 s0=d|Zj|Zv|Yo;_BK(1)f0=s0|ZQ|Yh|WP|Jt,f1=s0|Zb|Y3|WX|JM;_BF(2)_P1(0x4acd1bfb)}}}}else if(D){{u32 s0=x|RD|Zt|Yn;_BK(1)f0=s0|Zb|Zc|Yp|WR,f1=s0|C|ZQ|Za|Yb|WD;_BF(2)_P1(0x4b1b0446)}}}}else if(F){{u32 s0=Zu|WE|D7;_BK(1)f0=s0|Z8|ZQ|YA|WX;_BF(1)K1(0,0xe12e04d9)}}}}}if(!i){if(!B){{u32 s0=n|x|N|Zv|WZ,s1=S|Zu|Wf|J8,s2=X|Zq|WW|Wd,s3=n|PU|j|Zu|JA;_BK(4)f0=s0|ZQ|Y3|YJ|JS,f1=s0|ZY|YU|JT|Jp,f2=s1|Z2|ZL|Zf|YT|Jw,f3=s1|Z7|ZS|Zg|Ye|WV,f4=s2|Zf|YA|Ji|DU,f5=s2|Zg|Y2|Jb|DV,f6=s3|ZB|ZQ|Za|WR|We,f7=s3|C|Zc|WD|JG|JT;_BF(8)_P4(0xc2653d4a,0x51c22d98,0x97e01730,0x2e60d03)}}}}if(!A){{u32 s0=d|Zt|WJ|J8,s1=N|Zq|JJ|D7;_BK(2)f0=s0|Zg|Yh|WX|JC,f1=s0|Zf|Y3|WP|Wc,f2=s1|ZL|ZR|Zb|YJ|JH;_BF(3)_P1(0xd9370971)K1(2,0x68503dd5)}}}}if(!D){{u32 s0=x|US|Zv|JI,s1=N|E|Zd|Zt|WU,s2=T|M|Zi|Zv|Ym;_BK(3)f0=s0|Za|Zf|YP|WR,f1=s0|C|Zc|Zg|YO|WD,f2=s1|ZN|Zf|Y9|YU|Jw,f3=s1|ZR|Zg|YD|YJ|WV,f4=s2|Z7|Zf|Y8|YK|Yf,f5=s2|Z2|Zg|Y4|YC|YZ;_BF(6)_P3(0xd8e116cc,0x9fa33e5f,0xda2132ba)}}}}if(!F){{u32 s0=N|G|Zi|Zq|Wz,s1=S|O|Zd|Zu|Yo,s2=qH|VG|k|Zk|WE,s3=US|Zq|Zy|Ym,s4=c|M|Zd|Zq|JA;_BK(5)f0=s0|QO|VN|Zg|YP|JF,f1=s0|PO|UN|Zf|YO|Wg,f2=s1|Z6|Zg|YT|Yh|Wx,f3=s1|Z8|Zf|Y3|Ye|J9,f4=s2|Z6|YA|WA|JB,f5=s2|Z8|Y2|W6|Wj,f6=s4|Y8|Wu|Jm|DF,f7=s4|YC|WD|Wh|Jr,f8=s3|Z5|Zg|YA|WP;_BF(9)_P4(0xd174201e,0x17561ab6,0x87420574,0x13040d75)K1(8,0x72d41653)}}}}if(B){{u32 s0=j|Zi|Zt|W8;_BK(1)f0=s0|ZB|Zc|Zf|Y5|Jy,f1=s0|ZC|Za|Zg|Zx|JN;_BF(2)_P1(0xd7632779)}}}}}if(L){{u32 s0=YY|JA|Jo;_BK(1)f0=s0|vK|UI|Z5|WP|Jn,f1=s0|uK|VI|Z3|WX|Wq;_BF(2)_P1(0x4acc0bdf)}}}}else if(h){{u32 s0=e|Zq|WG|Wi,s1=QU|Zu|WG|WQ,s2=a|Zv|WM|Wd,s3=QR|Zj|Zt|WE;_BK(4)f0=s0|uI|QK|Z6|Yl|Jj,f1=s0|vI|PK|Z8|Yc|Wt,f2=s1|ZS|YN|Wa|Wg,f3=s1|C|ZL|Yd|Wk|Wt,f4=s2|Z5|Zc|Y5|Wk|Wr,f5=s2|Z3|Za|Zx|Wa|Wm,f6=s3|ZS|YK|Yk|Wk,f7=s3|ZL|Y4|Yj|Wa;_BF(8)_P4(0x565c1753,0x47be1725,0xc3693434,0xce2b21f7)}}}}else if(i){{u32 s0=A|Zv|Ym|J8,s1=O|Zv|WM|JJ;_BK(2)f0=s0|ZY|YK|Yj|Yr,f1=s0|ZO|Y4|Yk|W0,f2=s1|Z6|ZF|Wa|Wx|Jn,f3=s1|Z8|ZE|Wk|Wq|J9;_BF(4)_P2(0x5dd1337d,0x475518fb)}}}}}if(uF){{u32 s0=L|x|Zl|WQ|Wf,s1=i|Wz|J7|Jl,s2=h|Yg|WG|Jg,s3=QJ|Zl|Yg|Wd;_BK(4)f0=s0|ZL|Zh|YN|Wt,f1=s0|C|ZS|Ze|Yd|Wg,f2=s1|Z8|Zc|Je|Jk,f3=s1|Z6|ZB|Za|Zb|WH,f4=s2|Z6|ZQ|WX|Jw,f5=s2|Z8|Zb|WP|WV,f6=s3|Z8|ZC|Za|Yh|Yy,f7=s3|Z6|ZB|Zc|Y3|W4;_BF(8)_P4(0xc1baa839,0x89048323,0x1f2eb427,0x189a9120)}}}{u32 s0=B|L|Zo|Wd|JE,s1=L|G|Zo|Ym|Wi,s2=L|E|Zw|Yg|W3,s3=I|M|Zl|Ym|Yu;_BK(4)f0=s1|Z5|ZE|ZW|Y5|YG,f1=s1|Z3|ZF|ZZ|Zx|YF,f2=s2|Z7|ZA|ZZ|YK|YX,f3=s2|Z2|Z9|ZW|Y4|Ya,f4=s3|Zh|YA|YS|Yj,f5=s3|Ze|Y2|YV|Yk,f6=s0|Z2|Z9|ZS|ZZ|Y5;_BF(7)_P3(0xd2abb56d,0x9c7cab2c,0x1d297ae)K1(6,0x379fb40e)}}}{u32 s0=L|b|Zr|YY|JI;_BK(1)f0=s0|Z8|Za|Zh|J1|Jn,f1=s0|Z6|Zc|Ze|Wq|Ww;_BF(2)_P1(0x4899936d)}}}}else if(vF){{u32 s0=I|a|Zl|Yg|WU,s1=I|e|Zo|Yo|J7,s2=I|A|Zr|Yo|JD,s3=i|k|Zo|YY|WZ;_BK(4)f0=s0|ZW|Wr|Jw|DC,f1=s0|ZZ|WV|Wm|DE,f2=s1|Z3|YA|W5|WP,f3=s1|Z5|Y2|Yz|WX,f4=s2|ZY|ZZ|Y4|WO,f5=s2|C|Y2|Yx|D4,f6=s3|Z3|YA|Yl|W6,f7=s3|Z5|Y2|Yc|WA;_BF(8)_P4(0x19e23db5,0x8cd71ed2,0x9d351ea4,0xcc571ef6)}}}{u32 s0=L|O|Zl|W3|WM,s1=I|QR|Zj|Zw|JI,s2=L|A|Zl|J8|Jd;_BK(3)f0=s0|Z8|ZF|Ze|YA|YH,f1=s0|Z6|ZE|Zh|Y2|YI,f2=s1|ZL|Zh|Yw|JH,f3=s1|ZS|Ze|WC|WY,f4=s2|WC|JH|D4,f5=s2|ZY|ZZ|Yw|WY;_BF(6)_P3(0xc1ce0dd2,0x48b034de,0xdb4a2654)}}}}}if(pE){if(!uF){if(!I){{u32 s0=A|ZG|JY|DM;_BK(1)f0=s0|ZJ|WC|DI,f1=s0|YM|Yw|D3;_BF(2)_P1(0xdf418452)}}}}if(!L){{u32 s0=x|ZI|J3|DL,s1=O|ZX|J7|Jo;_BK(2)f0=s0|ZL|ZU|ZW|DG,f1=s0|ZS|ZZ|YB|D1,f2=s1|Z3|ZF|Zn|YI|Wl,f3=s1|Z5|ZE|ZM|YH|Wb;_BF(4)_P2(0x496bb356,0xc4c8b68)}}}}if(!h){{u32 s0=QH|UG|ZX|WL,s1=X|M|ZP|Zq|Wi,s2=d|M|ZG|Zt|Yg,s3=VR|ZX|Zt|WW;_BK(4)f0=s0|Z4|Z6|Zp|JK,f1=s0|ZT|JL|DT,f2=s1|ZN|ZQ|Zm|Y8|YW,f3=s1|ZJ|ZR|Zb|YC|YL,f4=s2|QQ|VP|ZB|ZD|Zb|Zp,f5=s2|PQ|UP|Z4|ZT|Je,f6=s3|Z5|ZQ|Zn|WN,f7=s3|Z3|ZM|Zb|WB;_BF(8)_P4(0x97ffaf48,0xd2acba8f,0x9c7ba4ce,0x922f8ac6)}}}}if(!i){{u32 s0=ZP|Zv|Yu,s1=B|ZP|JD|DA,s2=X|E|ZG|Zu|YY;_BK(3)f0=s0|Z8|Zg|Zn|WB,f1=s0|Z6|ZM|Zf|WN,f2=s1|ZL|ZT|Yk|Yt,f3=s1|ZS|YE|Yj|W9,f4=s2|Zs|Y9|YL|JL,f5=s2|ZU|YD|YW|JK;_BF(6)_P3(0x1d5984c,0x1037983a,0x4f02860d)}}}}if(i){{u32 s0=ZP|Zq|Y6|J3;_BK(1)f0=s0|ZS|Zp|Yr|Yx;_BF(1)K1(0,0x2ed0bd62)}}}}}if(!vF){if(!I){{u32 s0=a|ZG|WL|DL,s1=YY|Jo|D0;_BK(2)f0=s0|Z8|Zc|Zh|Zp|WF,f1=s0|Z6|ZT|Za|Ze|W2,f2=s1|Zn|YC|Yd|Wb,f3=s1|ZM|Y8|YN|Wl;_BF(4)_P2(0x913326da,0xcc501114)}}}}if(!L){{u32 s0=a|ZI|Yu|DM,s1=m|G|ZI|Zv|Yg,s2=E|ZX|Wi|DN;_BK(3)f0=s0|Z6|Zc|Zh|Zn|Wm,f1=s0|Z8|ZM|Za|Ze|Wr,f2=s1|Z6|ZE|Zm|YF|W1,f3=s1|Z8|ZF|ZJ|YG|Ys,f4=s2|Zp|YD|Ys|DB,f5=s2|ZT|Y9|W1|DS;_BF(6)_P3(0x71911de,0x1f2933d7,0x51fe2d96)}}}}if(!h){{u32 s0=A|T|ZX|Zv|JY,s1=A|c|ZI|Zv|JE,s2=PR|S|ZP|Zk|Zq,s3=N|M|ZG|Zv|WM,s4=D|PU|ZI|Zt|D9;_BK(5)f0=s0|Z2|ZJ|ZL|ZQ|J0,f1=s0|Z7|ZS|Zb|YM|Wv,f2=s2|Z2|ZL|Zg|Zp|Ws,f3=s2|Z7|ZS|ZT|Zf|Wn,f4=s3|ZR|Zf|Zn|YS|YU,f5=s3|ZM|ZN|Zg|YJ|YV,f6=s1|ZO|Zm|Yt|D1,f7=s4|Z3|Za|YB|JL;_BF(8)_P3(0xd98d0dc0,0x1fc3fff,0xc1c90230)K1(6,0xba9d3290)K1(7,0x8c8b17f3)}}}}if(!i){{u32 s0=B|S|ZX|Zu|WW,s1=N|G|ZG|Zq|WL,s2=N|E|ZP|Zt|WI;_BK(3)f0=s0|Z7|ZO|ZQ|Zp|Wn,f1=s0|Z2|ZT|ZY|Zb|Ws,f2=s1|PO|UN|Z5|ZN|Zb|Zm,f3=s1|QO|VN|Z3|ZJ|ZQ|ZR,f4=s2|ZB|ZQ|Zp|YJ|YX,f5=s2|ZT|YU|Ya|JT;_BF(6)_P3(0x92062d75,0x12b020f3,0x5c673eb2)}}}}if(h){{u32 s0=Zq|WL|DO,s1=PU|ZI|Zu|WQ;_BK(2)f0=s0|vI|QK|ZC|Zs|DP,f1=s0|uI|PK|ZB|ZU|DR,f2=s1|Z7|ZA|ZJ|ZY|Yr,f3=s1|Z2|Z9|ZO|YM|W0;_BF(4)_P2(0x959817be,0x847a17c8)}}}}}if(uF){{u32 s0=t|L|WQ|Jf,s1=i|ZG|YY|Jl,s2=h|ZI|WI|Jg;_BK(3)f0=s0|Z7|ZU|ZZ|Yv,f1=s0|Z2|ZW|YB|Yq,f2=s1|Z5|Zf|Zn|WP,f3=s1|Z3|ZM|Zg|WX,f4=s2|Za|Zf|Zp|Yb,f5=s2|ZT|Zc|Zg|Yp;_BF(6)_P3(0x27ea8d4,0x4ac083ce,0xdceab4ca)}}}}else if(vF){{u32 s0=I|a|WI|Js;_BK(1)f0=s0|Ze|Zp|WF|DR,f1=s0|ZT|Zh|W2|DP;_BF(2)_P1(0xda263d58)}}}}}else if(qE){if(!uF){if(!I){{u32 s0=b|ZP|Yu|DL;_BK(1)f0=s0|Z5|Za|Zh|Zs|WK,f1=s0|Z3|ZU|Zc|Ze|W7;_BF(2)_P1(0x2b3dc85)}}}}if(!L){{u32 s0=b|ZX|WL|DM,s1=WI|DN|DO,s2=QU|ZI|J3|Jo;_BK(3)f0=s0|Z3|Za|Zh|Zm|J1,f1=s0|Z5|ZJ|Zc|Ze|Ww,f2=s1|QK|UI|Z6|Zn|Yc,f3=s1|PK|VI|Z8|ZM|Yl,f4=s2|ZS|ZT|Yd|Ys,f5=s2|ZL|YE|YN|W1;_BF(6)_P3(0x9499eb81,0xdfbed047,0xce5cd031)}}}}if(!h){{u32 s0=x|S|ZI|Zv|J3,s1=rD|Zu|WM|Wf,s2=PB|UC|Zu|Yg,s3=PR|T|ZG|Zd|Zq;_BK(4)f0=s0|Z7|ZM|ZO|ZQ|Wn,f1=s0|Z2|ZY|Zb|Yi|Ws,f2=s1|y|Z5|ZQ|Y1|WX,f3=s1|PA|UD|Z3|Zb|WP,f4=s2|Z6|Zg|Zn|WX,f5=s2|Z8|ZM|Zf|WP,f6=s3|Z7|ZO|Zg|Zs|Wv,f7=s3|Z2|ZU|ZY|Zf|J0;_BF(8)_P4(0x4a0df79f,0xc32ecccb,0x9f3ed063,0x927cc5a0)}}}{u32 s0=A|X|ZI|Zu|WT,s1=B|d|ZX|Zv|JE;_BK(2)f0=s0|ZO|Zn|JL|Jb,f1=s1|Zg|Zs|WP|JM;_BF(2)K1(0,0x7a0ad100)K1(1,0x34ddcf41)}}}}if(!i){{u32 s0=O|ZG|Wi|DA,s1=B|T|ZI|Zu|Jc,s2=B|QU|N|Zv|Yn,s3=j|ZI|Zt|Y6|J3;_BK(4)f0=s0|Z5|ZE|Zn|YI|Wu,f1=s0|Z3|ZF|ZM|YH|Wh,f2=s1|Z2|ZL|ZQ|Zs|J0,f3=s1|Z7|ZS|ZU|Zb|Wv,f4=s2|ZO|ZQ|ZR|ZT|YU,f5=s2|ZN|ZY|Zb|YE|YJ,f6=s3|ZB|Zb|Zc|Zm|JN;_BF(7)_P3(0xd227c363,0x186d72a,0xc3c5c315)K1(6,0xa973f3c3)}}}}if(h){{u32 s0=G|ZI|Zt|Wi,s1=E|ZX|Zq|Yg;_BK(2)f0=s0|Z3|Z9|Zp|YF|W0,f1=s0|Z5|ZA|ZT|YG|Yr,f2=s1|Zm|Ya|Yj|Yr,f3=s1|ZJ|YX|Yk|W0;_BF(4)_P2(0x550ff42e,0x1bd8ea6f)}}}}else if(i){{u32 s0=Zu|Yu|D0;_BK(1)f0=s0|Z7|ZA|Zs|YV|Wa,f1=s0|Z2|Z9|ZU|YS|Wk;_BF(2)_P1(0x8676d6ed)}}}}}if(!vF){if(!I){{u32 s0=pH|B|VG|ZX|WW,s1=vG|PR|VH|ZX|Zd,s2=ZP|Zy|WQ|DN;_BK(3)f0=s0|ZL|ZW|Zm|DG,f1=s0|ZJ|ZS|ZZ|D1,f2=s1|ZY|Zh|Zs|Yw,f3=s1|ZO|ZU|Ze|WC,f4=s2|ZY|Zm|Ys|Jr;_BF(5)_P2(0x916069bc,0x94b04c32)K1(4,0x64f67a9b)}}}}if(!L){{u32 s0=qH|PR|VG|ZP|Zk,s1=B|vG|UH|ZP|Jc;_BK(2)f0=s0|ZO|Zh|Zm|D1,f1=s0|ZJ|ZY|Ze|DG,f2=s1|Zs|WC|DI,f3=s1|ZU|Yw|D3;_BF(4)_P2(0x29a7b36,0x74a5eb8)}}}}if(!h){{u32 s0=x|D|US|ZG|Zu,s1=M|ZP|WL|DA,s2=N|ZX|Zt|Zy|J3,s3=PU|j|ZP|Zv|WQ;_BK(4)f0=s0|Z8|ZT|Zg|WB,f1=s0|Z6|Zf|YE|WN,f2=s1|Zn|Y8|Yk|Wh,f3=s1|ZM|YC|Yj|Wu,f4=s3|ZT|Zb|WB|We,f5=s3|ZQ|YE|WN|JG,f6=s2|ZB|ZL|ZQ|Zm|JX;_BF(7)_P3(0xd9de42a6,0x123b591f,0x3d95969)K1(6,0x696f69bf)}}}}if(!i){{u32 s0=n|x|UR|ZI|Zq,s1=c|G|ZP|Zu|WM,s2=c|E|ZG|Zv|J7,s3=S|a|ZG|Zv|WL;_BK(4)f0=s0|Z5|ZQ|ZT|WN,f1=s0|Z3|Zb|YE|WB,f2=s1|Z8|ZF|Zm|YF|W9,f3=s1|Z6|ZE|ZJ|YG|Yt,f4=s2|Z2|Z9|Zp|Y9|Yt,f5=s2|Z7|ZA|ZT|YD|W9,f6=s3|QM|VL|Zg|Zm|DR,f7=s3|PM|UL|ZJ|Zf|DP;_BF(8)_P4(0x4a24502c,0xc1427bdc,0x8f95659d,0x92556213)}}}{u32 s0=B|X|ZP|Zq|WS,s1=A|d|ZG|Zt|JD;_BK(2)f0=s0|ZL|ZN|ZU|Zf|YW,f1=s0|ZR|ZS|Zg|YB|YL,f2=s1|ZD|ZM|Wc|JK,f3=s1|Z4|Yi|JC|JL;_BF(4)_P2(0xd0a07baa,0x9e7765eb)}}}}if(I){{u32 s0=m|ZP|Zt|YY;_BK(1)f0=s0|uK|VI|Z5|Zs|DD,f1=s0|vK|UI|ZC|ZU|DQ;_BF(2)_P1(0x4bf35fb5)}}}}else if(h){{u32 s0=O|ZX|Zu|WM;_BK(1)f0=s0|Z6|ZA|Zs|YI|Wk,f1=s0|Z8|Z9|ZU|YH|Wa;_BF(2)_P1(0x466a4c91)}}}}}if(uF){{u32 s0=I|b|YY|DH;_BK(1)f0=s0|Ze|Zs|WK|DC,f1=s0|ZU|Zh|W7|DE;_BF(2)_P1(0x49a6c707)}}}}else if(vF){{u32 s0=L|QR|Zj|D2,s1=I|A|ZI|Zr|J8;_BK(2)f0=s0|Z2|Ze|Zm|YQ,f1=s0|Z7|ZJ|Zh|YR,f2=s1|Z7|ZZ|Zm|Yv,f3=s1|Z2|ZJ|ZW|Yq;_BF(4)_P2(0x498f60b4,0xda75723e)}}}}}else if(uE){if(!pF){{u32 s0=t|L|Zo|WQ|JI,s1=L|b|Zw|Wf|J7,s2=L|G|Zl|YY|Wd,s3=L|E|Zr|Yu|WJ;_BK(4)f0=s0|WO|WR|D3,f1=s0|C|Yx|WD|DI,f2=s1|ZZ|J1|Jw|DT,f3=s1|Z4|Z6|ZW|WV|Ww,f4=s2|Z6|ZE|ZZ|YA|Wo,f5=s2|Z8|ZF|ZW|Y2|J5,f6=s3|ZW|YD|Yh|Jr,f7=s3|ZZ|Y3|Y9|DF;_BF(8)_P4(0x13f546a,0x881c6f3e,0x4e3e5596,0xe94bd7)}}}{u32 s0=I|M|Zo|Yg|Wd,s1=QJ|Zo|Ym|Yu,s2=L|Zl|Y6|Ym|J3,s3=i|YY|JJ|JZ,s4=h|WI|JA|JV;_BK(5)f0=s0|Ze|Y5|YC|WC,f1=s0|Zh|Zx|Y8|Yw,f2=s1|ZC|YK|W4|DQ,f3=s1|Z5|Y4|Yy|DD,f4=s3|JH|JL|DC,f5=s3|WY|JK|DE,f6=s4|Z6|Zf|Yc|Jn,f7=s4|Z8|Zg|Yl|Wq,f8=s2|YA|D4|DF;_BF(9)_P4(0x9d477755,0x840f71db,0x49817f70,0xdfab4874)K1(8,0xab0a54f5)}}}}if(!qF){{u32 s0=I|QR|Zk|Zr|Wf,s1=L|A|Zo|WU|WW,s2=i|k|Zl|Yo|Wi,s3=L|O|Zo|WI|WJ;_BK(4)f0=s0|Yk|Jk|D3,f1=s0|Yj|WH|DI,f2=s1|ZO|Ze|Yj|Jk,f3=s1|ZY|Zh|Yk|WH,f4=s2|Z8|Y5|WA|WP,f5=s2|Z6|Zx|W6|WX,f6=s3|Z3|ZF|Zh|Y5|Wx,f7=s3|Z5|ZE|Ze|Zx|J9;_BF(8)_P4(0x8835c88d,0x1bcfda07,0x50c2fe0d,0x5d5bed29)}}}{u32 s0=I|e|Zl|WL|WZ,s1=I|PU|Zw|WQ|WZ,s2=I|a|Zo|WI|Jd;_BK(3)f0=s0|Z8|Y5|Yl|Yz,f1=s0|Z6|Zx|Yc|W5,f2=s1|ZL|ZW|Y3|YN,f3=s1|ZS|ZZ|Yd|Jp,f4=s2|Z8|Zc|Ze|Wr|Jn,f5=s2|Z6|Za|Zh|Wm|Wq;_BF(6)_P3(0x1042fe29,0x1a0fe5f,0xd967c1e6)}}}}if(pF){{u32 s0=i|Zq|Yu|Jd;_BK(1)f0=s0|Za|Zg|Yp|JH,f1=s0|Zc|Zf|Yb|WY;_BF(2)_P1(0x29464f2)}}}}}else if(vE){if(!pF){{u32 s0=I|x|Zw|WQ|Wz,s1=h|Wf|J7|D8,s2=i|Yg|WU|D6,s3=PJ|Zw|Yg|Yo,s4=I|B|Zr|Yo|JE;_BK(5)f0=s0|ZO|Ze|Yj|WV,f1=s0|C|ZY|Zh|Yk|WH,f2=s1|Z5|ZB|Zb|Zc|JF,f3=s1|Z3|Za|Wg|Je,f4=s2|Z3|Zb|JB|Jj,f5=s2|Z5|ZQ|Wj|Wt,f6=s3|Z5|ZB|Za|YK|W4,f7=s3|Z3|ZC|Zc|Y4|Yy,f8=s4|ZW|ZY|YA|DB;_BF(9)_P4(0xc3c400ed,0x8b7a2bf7,0x1d501cf3,0x1ae439f4)K1(8,0x35e11cda)}}}{u32 s0=I|G|Zr|WZ|Wi,s1=I|E|Zl|Yg|WE,s2=L|M|Zw|Yu|WZ,s3=I|b|Zo|YY|JJ;_BK(4)f0=s0|Z8|ZF|ZZ|YA|YG,f1=s0|Z6|ZE|ZW|Y2|YF,f2=s1|ZW|Y9|Yh|DS,f3=s1|ZZ|Y3|YD|DB,f4=s2|Ze|Y5|Y8|YN,f5=s2|Zh|Zx|YC|Yd,f6=s3|Z5|Za|Ze|Ww|Jz,f7=s3|Z3|Zc|Zh|WR|J1;_BF(8)_P4(0xd0d51db9,0x9e0203f8,0x3ac3f7a,0x4ae73bb9)}}}}if(!qF){{u32 s0=L|a|Zw|Yg|WG,s1=L|e|Zr|Wd|J7,s2=L|A|Zo|Wd|JD,s3=h|YY|Ym|Jq;_BK(4)f0=s0|Z4|Z5|ZZ|Wm|Jj,f1=s0|ZW|Wr|Wt|DQ,f2=s1|Z6|Y5|Yz|Wj,f3=s1|Z8|Zx|W5|JB,f4=s2|Y3|WC|DI,f5=s2|Yw|Jp|D3,f6=s3|Z6|Y5|WA|WN,f7=s3|Z8|Zx|W6|WB;_BF(8)_P4(0x1b9c9561,0x8ea9b606,0x9f4bb670,0xce29b622)}}}{u32 s0=I|O|Zw|WE|WM,s1=L|QR|Zj|Zl|JJ,s2=I|A|Zw|J8|JA;_BK(3)f0=s0|Z5|ZE|Zh|Y5|YH,f1=s0|Z3|ZF|Ze|Zx|YI,f2=s1|ZO|Ze|Yx|Jm,f3=s1|ZY|Zh|WD|WO,f4=s2|WO|Jm|D3,f5=s2|Yx|WD|DI;_BF(6)_P3(0xc3b0a506,0x4ace9c0a,0xd9348e80)}}}}if(pF){{u32 s0=h|Zt|WG|WM;_BK(1)f0=s0|ZD|ZQ|YP|JF,f1=s0|Z4|Zb|YO|Wg;_BF(2)_P1(0xc06f3075)}}}}}
g_p2_cv_s2v_lo=_gl;g_p2_cv_s2v_hi=bool_add23_5(g_p2_cv_s2v_hi,_gh);g_p2_s2_hit=_h;g_p2_s2_w1=_w;}
LOCAL_NOINLINE void r47v7_mlin_pb1(u32 R,u32 w0){u32 _gl=g_p2_cv_s2v_lo,_gh=0u,_h=0u,_w=0u,pm=w0&R,qm=(~w0)&R,um=w0&(~R),vm=(~w0)&(~R);u32 rA=(R>>10u)&1u,rD=(R>>13u)&1u,j=(R>>18u)&1u,O=(R>>20u)&1u,M=(R>>21u)&1u,L=(R>>22u)&1u,e=(R>>23u)&1u,h=(R>>24u)&1u,k=(R>>25u)&1u,x=(R>>26u)&1u,C=(R>>29u)&1u;u32 RA=rA^1u,RD=rD^1u,RI=j^1u,i=O^1u,S=M^1u,T=L^1u,c=e^1u,X=h^1u,N=k^1u,G=x^1u,RT=C^1u;
u32 pA=(pm>>10u)&1u,qA=(qm>>10u)&1u,pB=(pm>>11u)&1u,qB=(qm>>11u)&1u,uB=(um>>11u)&1u,vB=(vm>>11u)&1u,pC=(pm>>12u)&1u,qC=(qm>>12u)&1u,uC=(um>>12u)&1u,vC=(vm>>12u)&1u,pD=(pm>>13u)&1u,qD=(qm>>13u)&1u,uD=(um>>13u)&1u,vD=(vm>>13u)&1u,pE=(pm>>14u)&1u,qE=(qm>>14u)&1u,uE=(um>>14u)&1u,vE=(vm>>14u)&1u,pF=(pm>>15u)&1u,qF=(qm>>15u)&1u,uF=(um>>15u)&1u,vF=(vm>>15u)&1u,pG=(pm>>16u)&1u,qG=(qm>>16u)&1u,uG=(um>>16u)&1u,vG=(vm>>16u)&1u,pH=(pm>>17u)&1u,qH=(qm>>17u)&1u,uH=(um>>17u)&1u,vH=(vm>>17u)&1u,pI=(pm>>18u)&1u,qI=(qm>>18u)&1u,a=(um>>18u)&1u,b=(vm>>18u)&1u,I=(pm>>19u)&1u,F=(qm>>19u)&1u,y=(um>>19u)&1u,t=(vm>>19u)&1u,pK=(pm>>20u)&1u,qK=(qm>>20u)&1u,uK=(um>>20u)&1u,vK=(vm>>20u)&1u,pL=(pm>>21u)&1u,qL=(qm>>21u)&1u,uL=(um>>21u)&1u,vL=(vm>>21u)&1u,pM=(pm>>22u)&1u,qM=(qm>>22u)&1u,uM=(um>>22u)&1u,vM=(vm>>22u)&1u,pN=(pm>>23u)&1u,qN=(qm>>23u)&1u,uN=(um>>23u)&1u,vN=(vm>>23u)&1u,pO=(pm>>24u)&1u,qO=(qm>>24u)&1u,uO=(um>>24u)&1u,vO=(vm>>24u)&1u,pP=(pm>>25u)&1u,qP=(qm>>25u)&1u,uP=(um>>25u)&1u,vP=(vm>>25u)&1u,pQ=(pm>>26u)&1u,qQ=(qm>>26u)&1u,uQ=(um>>26u)&1u,vQ=(vm>>26u)&1u,B=(pm>>27u)&1u,A=(qm>>27u)&1u,D=(um>>27u)&1u,E=(vm>>27u)&1u,pS=(pm>>28u)&1u,d=(qm>>28u)&1u,uS=(um>>28u)&1u,vS=(vm>>28u)&1u,pU=(pm>>30u)&1u,qU=(qm>>30u)&1u,uU=(um>>30u)&1u,vU=(vm>>30u)&1u;
u32 PA=pA^1u,QA=qA^1u,PB=pB^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=pC^1u,QC=qC^1u,UC=uC^1u,VC=vC^1u,PD=pD^1u,QD=qD^1u,UD=uD^1u,VD=vD^1u,PG=pG^1u,QG=qG^1u,UG=uG^1u,VG=vG^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,PI=pI^1u,QI=qI^1u,UI=a^1u,VI=b^1u,PJ=I^1u,QJ=F^1u,PK=pK^1u,QK=qK^1u,m=uK^1u,n=vK^1u,PL=pL^1u,QL=qL^1u,UL=uL^1u,VL=vL^1u,PM=pM^1u,QM=qM^1u,UM=uM^1u,VM=vM^1u,PN=pN^1u,QN=qN^1u,UN=uN^1u,VN=vN^1u,PO=pO^1u,QO=qO^1u,UO=uO^1u,VO=vO^1u,PP=pP^1u,QP=qP^1u,UP=uP^1u,VP=vP^1u,PQ=pQ^1u,QQ=qQ^1u,UQ=uQ^1u,VQ=vQ^1u,PR=B^1u,QR=A^1u,UR=D^1u,VR=E^1u,PS=pS^1u,QS=d^1u,US=uS^1u,VS=vS^1u,PU=pU^1u,QU=qU^1u,UU=uU^1u,VU=vU^1u;u32 Z0=qA|RT,Z1=pA|RT,Z2=uP|vQ,Z3=uQ|vP,Z4=uN|uO,Z5=qN|qO,Z6=vN|vO,Z7=pN|pO,Z8=vP|vQ,Z9=uP|uQ,ZA=uL|vK,ZB=uK|vL,ZC=vK|vL,ZD=pL|pM,ZE=qL|qM,ZF=uK|uL,ZG=pB|qC,ZH=pL|qM,ZI=pP|pQ,ZJ=uN|vO,ZK=pD|qA,ZL=pM|qL,ZM=qB|qC,ZN=uO|vN,ZO=pC|qB,ZP=pA|qD,ZQ=pQ|qP,ZR=qP|qQ,ZS=pN|qO,ZT=pO|qN,ZU=pP|qQ,ZW=pA|pD;
u32 ZX=pB|pC,ZY=qA|qD,ZZ=pK|qI,Za=pI|qK,Zb=pI|pK,Zc=qI|qK,Zd=uS|uU,Ze=vS|vU,Zf=uU|vS,Zg=uS|vU,Zh=uM|b,Zi=a|uM,Zj=b|vM,Zk=a|vM,Zl=qD|Z1,Zm=qG|qH,Zn=pD|Z0,Zo=qD|Z0,Zp=uG|uH,Zq=pD|Z1,Zr=vG|vH,Zs=pH|qG,Zt=uG|vH,Zu=pG|pH,Zv=uH|vG,Zw=pG|qH,Zx=uB|RA,Zy=vB|RA,Zz=PA|RT,Y0=QA|RT,Y1=vU|RT,Y2=pA|vD;u32 Y3=qA|uD,Y4=pA|uD,Y5=uU|RT,Y6=qA|vD,Y7=vD|Z0,Y8=C|ZK,Y9=pI|vM,YA=qI|uM,YB=C|ZY,YC=ZD|ZI,YD=pI|uM,YE=qI|vM,YF=ZE|ZR,YG=Z2|Z4,YH=Z3|Z6,YI=qM|VL,YJ=D|Zd,YK=C|ZP,YL=pM|UL,YM=pO|VN,YN=qP|QQ,YO=uD|Z1,YP=vN|UO,YQ=vQ|QP,YR=Z4|Z8,YS=pA|QD,YT=pL|QM,YU=pP|PQ,YV=qL|PM,YW=qO|UN,YX=uD|QA,YY=a|Z5;u32 YZ=uN|VO,Ya=uQ|PP,Yb=b|ZS,Yc=Z2|ZJ,Yd=Z8|ZJ,Ye=pN|QO,Yf=pP|QQ,Yg=qN|PO,Yh=qP|PQ,Yi=uD|Z0,Yj=a|Z7,Yk=a|ZS,Yl=uO|QN,Ym=uQ|QP,Yn=D|Zf,Yo=D|Zg,Yp=vD|Z1,Yq=b|Z5,Yr=b|ZT,Ys=vO|PN,Yt=vQ|PP,Yu=C|ZW,Yv=Z2|Z6,Yw=Z2|ZN,Yx=Z3|Z4,Yy=Z3|ZJ,Yz=Z6|Z9,W0=ZB|Zk,W1=B|pS,W2=a|ZT,W3=vC|Zx,W4=b|Z7;
u32 W5=Z3|ZN,W6=Z9|ZN,W7=ZA|Zh,W8=ZC|Zh,W9=ZD|ZU,WA=ZE|ZQ,WB=vU|QS,WC=Z4|Z9,WD=Z8|ZN,WE=uC|Zy,WF=RD|ZM,WG=Z6|Z8,WH=Z9|ZJ,WI=ZA|Zi,WJ=ZH|Zb,WK=ZL|Zc,WL=qB|PC,WM=d|ZG,WN=uC|Zx,WO=vC|PB,WP=ZB|Zj,WQ=ZF|Zk,WR=pA|PD,WS=pB|PC,WT=pK|UI,WU=pN|PO,WV=pS|qU,WW=qK|UI,WX=qK|VI,WY=d|ZO,WZ=uL|PK,Wa=uM|PL;u32 Wb=uO|PN,Wc=vC|QB,Wd=vD|QA,We=vL|QK,Wf=vM|QL,Wg=E|Ze,Wh=E|Zf,Wi=vU|PS,Wj=ZA|Zj,Wk=ZH|Za,Wl=ZH|Zc,Wm=pB|QC,Wn=pL|PM,Wo=qA|PD,Wp=qA|QD,Wq=qM|UL,Wr=qN|QO,Ws=uC|QB,Wt=uD|PA,Wu=uL|QK,Wv=vC|Zy,Ww=vD|PA,Wx=vD|Zz,Wy=vO|QN,Wz=E|Zd,J0=PD|Z0,J1=ZC|Zi,J2=ZF|Zj,J3=ZL|Zb,J4=pK|VI,J5=pM|VL,J6=pQ|VP;u32 J7=qB|QC,J8=qL|QM,J9=qQ|UP,JA=uC|PB,JB=uP|VQ,JC=uU|QS,JD=vL|PK,JE=vP|UQ,JF=E|Zg,JG=RD|ZX,JH=ZB|Zi,JI=ZF|Zi,JJ=ZL|ZZ,JK=pS|QU,JL=ZC|Zj,JM=pS|Y1,JN=uD|Zz,JO=uM|QI,JP=D|Ze,JQ=uU|PS,JR=vM|PI,JS=vM|QI,JT=QD|Z0,JU=RD|ZG,JV=RD|ZO,JW=ZD|Zc,JX=ZE|Zb,JY=ZH|ZZ,JZ=qQ|VP,Ja=d|ZM,Jb=uM|PI,Jc=vP|VQ;
u32 Jd=Z5|ZI,Je=ZA|Zk,Jf=ZB|Zh,Jg=ZC|Zk,Jh=ZF|Zh,Ji=pG|PH,Jj=pQ|UP,Jk=pS|Y5,Jl=qO|VN,Jm=uH|PG,Jn=uP|UQ,Jo=vD|Y0,Jp=vN|VO,Jq=PD|Z1,Jr=Z7|ZR,Js=ZL|Za,Jt=pK|ZH,Ju=qH|UG,Jv=qK|ZL,Jw=A|ZX,Jx=uG|VH,Jy=vK|YI,Jz=vM|PL,D0=UM|ZC,D1=C|Y2,D2=Z2|ZD,D3=Z3|ZE,D4=pG|QH,D5=pO|UN,D6=pS|PU,D7=qG|PH,D8=uD|Y0;u32 D9=uH|QG,DA=uK|YL,DB=uM|QL,DC=uN|UO,DD=vH|PG,DE=QD|Z1,DF=VM|ZF,DG=RI|Zm,DH=Z5|ZQ,DI=pH|UG,DJ=pS|pU,DK=qG|QH,DL=uG|UH,DM=uK|YI,DN=vH|QG,DO=vK|YL,DP=vS|C,DQ=m|ZL,DR=UM|ZB,DS=n|ZH,DT=VM|ZA,DU=RI|Zw,DV=ZG|Zs,DW=pH|VG;
if(!pE){if(!pF){if(!I){if(!B){{u32 s0=ZX|Zu|D6,s1=e|T|ZG|Zm|JQ;_BK(2)f0=s0|Z7|ZW|Zb|YC,f1=s0|Z5|Zc|YB|YF,f2=s1|ZQ|Zb|Zn|YM|YT,f3=s1|ZP|ZU|Zc|YV|YW;_BF(4)_P2(0x0,0xc243143f)}}}}if(!A){{u32 s0=x|c|ZG|Zw|Jk,s1=k|X|ZM|Zm|JK;_BK(2)f0=s1|ZK|Yg|Wl|J9,f1=s1|YK|Ye|J3|J6,f2=s0|Zl|WK|Wy|JB;_BF(3)_P1(0x4ed71e41)K1(2,0x6ab630d6)}}}}if(!D){{u32 s0=qU|US|G|ZM|Zm,s1=rD|T|Zd|Zm|J7,s2=j|S|ZM|Zd|D7,s3=h|i|N|ZM|Zd|Zs;_BK(4)f0=s0|Z7|ZD|ZW|ZZ|Yh,f1=s0|Z5|ZE|Za|YB|Yf,f2=s1|UD|Z0|ZZ|YT|Yd,f3=s1|pA|VD|Za|YV|W6,f4=s2|Zl|Yc|WT|Wa,f5=s2|ZK|W5|WX|Wf,f6=s3|Zn|YE|YP|Ym|Wu,f7=s3|ZP|YD|YZ|Yt|JD;_BF(8)_P4(0xda071bcf,0xd8c73fb9,0x5ac53bb0,0x5f351e37)}}}{u32 s0=L|S|N|ZX|Ze|Zw;_BK(1)f0=s0|QL|VM|Z7|Zb|Zn|Ya,f1=s0|PL|UM|Z5|ZP|Zc|YQ;_BF(2)_P1(0xc2207f8)}}}}if(!E){{u32 s0=i|ZX|Zg|Zw,s1=qU|uS|C|T|ZM|Zw,s2=pC|VB|RA|T|Ze|Zm,s3=L|S|X|ZM|Zf|Zs;_BK(4)f0=s0|Zq|YD|YR|WZ,f1=s0|ZY|YE|Yz|We,f2=s2|qD|Zc|Zz|YT|Yy,f3=s2|pD|QA|Zb|YV|Yw,f4=s3|QL|UM|Z2|Zc|Zq|Yg,f5=s3|PL|VM|Z3|ZY|Zb|Ye,f6=s1|ZZ|Yu|W5|Wn;_BF(7)_P3(0x11e20076,0x84d72311,0x42f519b9)K1(6,0x55061a33)}}}}if(B){{u32 s0=rD|Zd|Zs|Wc;_BK(1)f0=s0|UD|Z1|Z5|ZZ|W9,f1=s0|qA|VD|Z7|Za|WA;_BF(2)_P1(0xd5852a7a)}}}}else if(A){{u32 s0=UC|Ze|Zs|Zy;_BK(1)f0=s0|qD|Z5|Zc|Y0|YC,f1=s0|pD|PA|Z7|Zb|YF;_BF(2)_P1(0x899536d2)}}}}else if(D){{u32 s0=pU|X|Zu|WY,s1=S|ZO|Zm|JM;_BK(2)f0=s0|ZP|ZZ|Yg|D2,f1=s0|Za|Y8|Ye|D3,f2=s1|Zb|Zn|Yc|Jz;_BF(3)_P1(0x9a842b86)K1(2,0xaa830d19)}}}}else if(E){{u32 s0=qU|N|Zm|WM;_BK(1)f0=s0|Z7|ZY|Ya|Wk,f1=s0|Z5|YQ|Yu|JJ;_BF(2)_P1(0xd45335c7)}}}}}if(!F){if(!B){{u32 s0=rD|Zm|Ws|JQ,s1=PG|PU|UH|WM,s2=k|c|Zu|Y5|WY,s3=d|QU|x|X|ZX|Zs;_BK(4)f0=s0|UD|Z1|Z7|Zc|YF,f1=s0|qA|VD|Z5|Zb|YC,f2=s1|ZY|J3|Jr,f3=s1|Yu|Wl|Jd,f4=s3|ZE|ZP|Za|Ye|JB,f5=s3|ZD|ZZ|Y8|Yg|JE,f6=s2|ZD|Za|Zn|Wb|J9;_BF(7)_P3(0x467f38f0,0x962a3704,0xd37922c3)K1(6,0xf7180c54)}}}}if(!A){{u32 s0=e|S|ZG|Zu|DJ,s1=VC|Zm|Zy|WB,s2=h|c|Zm|Y1|WM,s3=PU|x|N|Zw|Ja;_BK(4)f0=s0|ZI|ZY|Zb|YW|Wa,f1=s0|ZR|Zc|YM|Yu|Wf,f2=s1|qD|Z7|ZZ|Y0|WA,f3=s1|pD|PA|Z5|Za|W9,f4=s3|PP|UQ|Z5|ZY|JJ,f5=s3|QP|VQ|Z7|Yu|Wk,f6=s2|QN|UO|ZI|Zq|JY;_BF(7)_P3(0x89c8348a,0x1a6f2458,0x9dae3c82)K1(6,0xb9cf1215)}}}}if(!D){{u32 s0=pU|VS|X|ZM|Zw,s1=PB|UC|c|Zd|Zm,s2=j|S|ZO|Zf|D9,s3=k|i|G|ZM|Ze|Zu;_BK(4)f0=s0|Z8|ZE|ZP|Zc|Ye,f1=s0|Z9|ZD|Zb|Y8|Yg,f2=s1|Za|Zq|Wy|D3,f3=s1|ZY|ZZ|Wb|D2,f4=s2|Zn|Yy|WT|DB,f5=s2|ZP|Yw|WX|Jz,f6=s3|QQ|VP|Z6|Zo|YA|JD,f7=s3|PQ|UP|Z4|ZW|Y9|Wu;_BF(8)_P4(0x97e390c,0x5cfb1376,0xccef0cb4,0x8c4c3cf4)}}}{u32 s0=US|S|ZM|Zs|Y1;_BK(1)f0=s0|Za|Zn|WD|DB;_BF(1)K1(0,0x39791f93)}}}}if(!E){{u32 s0=qU|VS|N|ZX|Zs,s1=rD|c|Ze|Zm|W3,s2=PG|VH|i|ZG|Ze,s3=h|i|G|ZX|Zf|Zm;_BK(4)f0=s0|Z5|ZY|Ym|J3,f1=s0|Z7|Yt|Yu|Wl,f2=s1|VD|Z8|Y0|Wy|JX,f3=s1|PA|UD|Z9|Wb|JW,f4=s2|Zo|YD|WC|JD,f5=s2|ZW|YE|WG|Wu,f6=s3|Zl|Y9|YZ|Yh|We,f7=s3|ZK|YA|YP|Yf|WZ;_BF(8)_P4(0x47a9274d,0xeb0fde,0x87c83772,0xc29b22b5)}}}{u32 s0=L|S|G|ZM|Zg|Zu;_BK(1)f0=s0|PL|VM|Z5|ZZ|Zl|YU,f1=s0|QL|UM|Z7|ZK|Za|YN;_BF(2)_P1(0x918c3b7a)}}}}if(B){{u32 s0=e|T|ZX|Zd|Zs,s1=PU|US|ZG|Zw;_BK(2)f0=s0|ZI|Za|Zn|YV|YW,f1=s0|ZP|ZR|ZZ|YM|YT,f2=s1|Z5|ZW|Za|WA,f3=s1|Z7|ZZ|YB|W9;_BF(4)_P2(0x51b906b5,0x93fa128a)}}}}else if(D){{u32 s0=G|ZO|Zs|WV;_BK(1)f0=s0|Z5|ZE|ZW|Zc|YU,f1=s0|Z7|ZD|Zb|YB|YN;_BF(2)_P1(0x49fd0945)}}}}else if(E){{u32 s0=i|ZG|Zu|Wi;_BK(1)f0=s0|Zq|Y9|Yv|We,f1=s0|ZY|YA|Yx|WZ;_BF(2)_P1(0x821812fc)}}}}}if(!y){if(!B){{u32 s0=x|ZG|WB|DN,s1=h|ZX|JC|D4,s2=x|ZX|Jk|DG;_BK(3)f0=s0|ZJ|Zl|J2|JB,f1=s0|ZK|ZN|J1|JE,f2=s1|ZR|Zo|W7|DC,f3=s1|ZI|ZW|W0|Jp,f4=s2|ZA|ZN|Zl|JS|Jn;_BF(5)_P2(0x92b930d5,0xd7ea2512)K1(4,0x672f23f2)}}}}if(!A){{u32 s0=qU|O|WY|DD,s1=L|Y1|WM|DD,s2=k|ZM|WB|D7,s3=L|ZX|JQ|DU;_BK(4)f0=s0|m|ZH|ZI|ZP|Yk,f1=s0|n|ZL|ZR|Y8|Yr,f2=s2|ZN|Zl|WQ|J6,f3=s2|ZJ|ZK|W8|J9,f4=s3|PI|Z5|ZR|Zn|DR,f5=s3|QI|Z7|ZI|ZP|DT,f6=s1|ZQ|Zn|Yj|D0;_BF(7)_P3(0x595c2b6c,0x993d3b53,0xcfda071b)K1(6,0x3a4c143c)}}}{u32 s0=e|RI|D6|DV;_BK(1)f0=s0|ZB|ZU|ZW|YW|JR,f1=s0|ZA|ZQ|YB|YM|JO;_BF(2)_P1(0xd991324)}}}}if(!D){{u32 s0=vS|UU|ZO|Jm,s1=O|c|ZG|Zg|DG;_BK(2)f0=s0|Zl|Yd|WQ,f1=s0|ZK|W6|W8,f2=s1|PI|m|Zq|Ys|D3,f3=s1|QI|n|ZY|Yl|D2;_BF(4)_P2(0x48be2b1a,0x1c7b1352)}}}}if(!E){{u32 s0=M|c|ZO|Zd|Ji;_BK(1)f0=s0|a|Z9|Zl|Wb|DM,f1=s0|b|Z8|ZK|Wy|DO;_BF(2)_P1(0x575c2894)}}}}if(B){{u32 s0=h|ZX|Zd|Jm,s1=x|ZG|Zg|D7;_BK(2)f0=s0|ZQ|Zq|J2|Jp,f1=s0|ZU|ZY|J1|DC,f2=s1|ZN|Zn|W7|Jn,f3=s1|ZJ|ZP|W0|Jc;_BF(4)_P2(0xd23a009c,0x9769155b)}}}}else if(A){{u32 s0=k|ZM|Zg|DN;_BK(1)f0=s0|ZJ|Zn|WI|JZ,f1=s0|ZN|ZP|WP|Jj;_BF(2)_P1(0x9ced1edd)}}}}}if(!t){if(!B){{u32 s0=M|RI|ZX|Zs|DJ,s1=h|ZG|JQ|DD,s2=x|ZX|Wi|DK,s3=d|h|ZX|Y1|DU;_BK(4)f0=s0|PI|Z7|ZU|ZY|DM,f1=s0|QI|Yu|DH|DO,f2=s1|ZI|Zq|W8|DC,f3=s1|ZR|ZY|WQ|Jp,f4=s2|ZJ|Zn|WP|JE,f5=s2|ZN|ZP|WI|JB,f6=s3|ZB|ZU|Zq|JO|Jp;_BF(7)_P3(0x845127ae,0x41c01216,0x49307d1)K1(6,0xb4560131)}}}}if(!A){{u32 s0=O|ZM|WV|D4,s1=k|ZO|Wi|D9,s2=L|ZX|JM|D4,s3=k|RI|Zs|Y5|Ja;_BK(4)f0=s0|m|ZK|YF|Yk,f1=s0|n|YC|YK|Yr,f2=s1|ZN|Zn|W0|J9,f3=s1|ZJ|ZP|W7|J6,f4=s2|UM|ZA|ZU|Zl|Yj,f5=s3|ZC|ZJ|Zn|JR|Jj;_BF(6)_P2(0xcf761c68,0xf170c57)K1(4,0xac662338)K1(5,0xfa811f70)}}}}if(!D){{u32 s0=uS|UU|ZM|Ji,s1=rD|Ze|WN|DU;_BK(2)f0=s0|Zn|W0|WH,f1=s0|ZP|W7|WD,f2=s1|VD|ZF|Y0|W5|Jb,f3=s1|PA|UD|ZC|Yc|JS;_BF(4)_P2(0xde941c1e,0xd721cfa)}}}}if(!E){{u32 s0=PB|VC|Zd|DU,s1=M|c|ZM|Zf|Jm;_BK(2)f0=s0|ZA|Zq|WD|Jb,f1=s0|ZB|ZY|WH|JS,f2=s1|a|uK|Z8|Zn|Wb|Wq,f3=s1|b|vK|Z9|ZP|Wy|J5;_BF(4)_P2(0x51620052,0xc1761f90)}}}}if(B){{u32 s0=x|ZX|Ze|D9,s1=h|ZG|Zf|Ji;_BK(2)f0=s0|ZN|Zl|W8|Jc,f1=s0|ZJ|ZK|WQ|Jn,f2=s1|ZU|Zo|WP|Jp,f3=s1|ZQ|ZW|WI|DC;_BF(4)_P2(0x143225f,0x44103798)}}}}else if(A){{u32 s0=k|ZO|Ze|DK,s1=L|RI|ZG|Zd|Zu;_BK(2)f0=s0|ZJ|Zl|J1|Jj,f1=s0|ZK|ZN|J2|JZ,f2=s1|PI|Z7|ZU|Zn|DT,f3=s1|QI|ZP|DH|DR;_BF(4)_P2(0xac729d9,0x5c201591)}}}}}if(I){{u32 s0=A|qU|L|Zm|Ja,s1=d|O|Zm|Y1|Jw,s2=PR|M|ZO|Ze|Zw,s3=e|G|ZG|Zm|Wh;_BK(4)f0=s0|qI|UM|Z5|ZF|ZU|ZW,f1=s0|pI|VM|Z7|ZC|ZQ|YB,f2=s2|qI|vK|Z5|ZU|Zl|J5,f3=s2|pI|uK|Z7|ZK|ZQ|Wq,f4=s3|ZF|Zn|Y9|YW|Yf,f5=s3|ZC|ZP|YA|YM|Yh,f6=s1|qI|n|ZT|Zo|YF;_BF(7)_P3(0x5df71a08,0x85862837,0x45b315f8)K1(6,0x3ee72558)}}}{u32 s0=D|PU|ZX|Zs|DP;_BK(1)f0=s0|ZF|YD|Yd|Yu;_BF(1)K1(0,0x8f1003b)}}}}else if(F){{u32 s0=B|M|ZM|Zu|WB,s1=e|X|ZG|Zw|JF,s2=e|N|ZO|Zs|YJ;_BK(3)f0=s0|qI|uK|Zl|Wq|Jr,f1=s0|pI|vK|ZK|J5|Jd,f2=s1|PO|UN|Z9|ZC|Zo|YD,f3=s1|QO|VN|Z8|ZF|ZW|YE,f4=s2|ZB|Zl|YE|YM|Yt,f5=s2|ZA|ZK|YD|YW|Ym;_BF(6)_P3(0x167c3abd,0x96ca373b,0xd81d297a)}}}}else if(y){{u32 s0=T|ZG|JF|DN,s1=G|ZX|Yn|DU;_BK(2)f0=s0|pK|b|Zl|YT|W5,f1=s0|qK|a|ZK|YV|Yc,f2=s1|pK|PI|Z7|ZL|Zn|YU,f3=s1|qK|QI|Z5|ZH|ZP|YN;_BF(4)_P2(0x15493112,0x482a06dc)}}}}else if(t){{u32 s0=T|ZX|Wg|DK,s1=X|ZX|Yo|DG,s2=RI|N|ZM|Zu|Wz;_BK(3)f0=s0|pK|b|Zn|Yw|J8,f1=s0|qK|a|ZP|Yy|Wn,f2=s1|qK|PI|Z2|ZH|Zo|Ye,f3=s1|pK|QI|Z3|ZL|ZW|Yg,f4=s2|pK|QI|Z5|ZD|Zl|Ya,f5=s2|qK|PI|Z7|ZE|ZK|YQ;_BF(6)_P3(0x83630616,0x9b53241f,0xd5843a5e)}}}}}if(!qF){if(!I){if(!B){{u32 s0=M|i|Wi|DV,s1=h|T|ZO|Zw|JC,s2=PU|h|c|Zs|Ja,s3=x|N|Zu|Y1|WM;_BK(4)f0=s0|pI|QK|Z7|ZQ|Zo|YL,f1=s0|qI|PK|Z5|ZU|ZW|YI,f2=s1|ZI|ZZ|Zo|YP|YV,f3=s1|ZR|ZW|Za|YT|YZ,f4=s2|PN|UO|ZP|ZZ|WA,f5=s2|QN|VO|Za|Y8|W9,f6=s3|QP|UQ|ZD|ZS|ZZ|Zn;_BF(7)_P3(0x8231b54f,0xd126ac80,0x1365b8bf)K1(6,0x37049628)}}}}if(!A){{u32 s0=x|S|ZO|Zu|WV,s1=PG|VH|Y1|Ja,s2=j|ZO|JQ|D4,s3=k|T|WB|DV,s4=d|QU|k|c|ZX|Zw;_BK(5)f0=s0|Z4|ZY|Zc|Wa|Jc,f1=s0|Z6|Zb|Yu|Wf|Jn,f2=s2|ZS|Zn|YC|WW,f3=s2|ZP|ZT|YF|J4,f4=s3|Z4|Za|Zl|J8|J9,f5=s3|Z6|ZK|ZZ|Wn|J6,f6=s4|ZY|Yl|JZ|Js,f7=s4|Ys|Yu|JY|Jj,f8=s1|ZT|Zb|Zn|W9;_BF(9)_P4(0x49d4aef6,0xc9168e89,0x9ff1b2c1,0x5db2a6fe)K1(8,0x3c809dae)}}}{u32 s0=x|X|Zm|Y5|WY;_BK(1)f0=s0|Zq|Wk|Wr|Jc;_BF(1)K1(0,0x79d38869)}}}}if(!D){{u32 s0=QB|VC|G|Zg|Zm,s1=e|i|N|ZX|Zf|Zu;_BK(2)f0=s0|ZE|ZT|ZZ|Zq|Yf,f1=s0|ZD|ZS|ZY|Za|Yh,f2=s1|Zo|YD|YM|Ya|We,f3=s1|ZW|YE|YQ|YW|WZ;_BF(4)_P2(0x9ce7890a,0x4c50a688)}}}}if(!E){{u32 s0=rD|G|Zf|Zm|WE,s1=e|i|X|ZM|Ze|Zm,s2=L|S|c|ZX|Zd|Zu;_BK(3)f0=s0|VD|ZE|ZT|Zc|Y0|YU,f1=s0|PA|UD|ZD|ZS|Zb|YN,f2=s1|PO|UN|Z2|Zl|YE|JD,f3=s1|QO|VN|Z3|ZK|YD|Wu,f4=s2|PL|VM|Z8|Za|Zl|Yl,f5=s2|QL|UM|Z9|ZK|ZZ|Ys;_BF(6)_P3(0xc0f795a2,0x287b8c9,0x5190a106)}}}{u32 s0=PU|US|S|ZG|Zm;_BK(1)f0=s0|ZY|Za|YG|Wa,f1=s0|ZZ|YH|Yu|Wf;_BF(2)_P1(0x93d3b539)}}}}if(B){{u32 s0=x|T|ZM|Zg|Zs;_BK(1)f0=s0|Z4|ZZ|Zn|YV|Jc,f1=s0|Z6|ZP|Za|YT|Jn;_BF(2)_P1(0x91a59cc9)}}}}else if(A){{u32 s0=j|ZO|Zf|Jm,s1=US|ZM|Zu|Y1;_BK(2)f0=s0|ZH|ZT|ZU|Zl|WT,f1=s0|ZK|ZL|ZQ|ZS|WX,f2=s1|ZI|ZS|Zl|Wk;_BF(3)_P1(0xccc6ab07)K1(2,0x3950b820)}}}}else if(D){{u32 s0=c|DJ|DV;_BK(1)f0=s0|Z8|ZW|Yl|JX,f1=s0|Z9|YB|Ys|JW;_BF(2)_P1(0x89e19339)}}}}}if(!F){if(!B){{u32 s0=rD|Zm|WL|DJ,s1=qU|k|S|Zw|WM,s2=x|T|ZO|Zm|Wi,s3=x|c|ZM|Zu|JK;_BK(4)f0=s0|pA|UD|ZT|Zc|YC,f1=s0|qA|VD|C|ZS|Zb|YF,f2=s1|Z6|ZW|Za|JZ|DB,f3=s1|Z4|ZZ|YB|Jj|Jz,f4=s2|Z6|Zc|Zn|YT|JB,f5=s2|Z4|ZP|Zb|YV|JE,f6=s3|ZW|Ys|JW|Jc,f7=s3|YB|Yl|JX|Jn;_BF(8)_P4(0x9faa35,0xd47a9274,0x25f8e43,0xc01c9a7c)}}}{u32 s0=k|X|Jk|DV;_BK(1)f0=s0|ZE|Zc|Zo|WU|JZ;_BF(1)K1(0,0xe47db4eb)}}}}if(!A){{u32 s0=ZO|Zw|JM,s1=qC|d|qU|VB|RA|Zm,s2=L|i|ZG|Zw|WV,s3=pU|h|S|Zs|WY;_BK(4)f0=s1|qD|QA|ZT|ZZ|W9,f1=s1|pD|PA|C|ZS|Za|WA,f2=s2|pI|VM|ZK|Wu|Jd,f3=s2|qI|UM|YK|JD|Jr,f4=s3|ZK|ZQ|ZZ|YZ|Wf,f5=s3|ZU|Za|YK|YP|Wa,f6=s0|ZQ|ZT|Zl|J3;_BF(7)_P3(0x5c8fb69d,0xc9ba95fa,0x9aad8c35)K1(6,0xaaaaaaaa)}}}{u32 s0=j|ZM|JC|DD;_BK(1)f0=s0|ZL|ZR|ZS|Zl|WW,f1=s0|ZH|ZI|ZK|ZT|J4;_BF(2)_P1(0x5f3cb98d)}}}}if(!D){{u32 s0=uS|UU|T|ZG|Zu,s1=pU|US|c|ZX|Zm,s2=UC|S|Ze|Zu|Zy,s3=rD|N|Zd|Zs|W3;_BK(4)f0=s0|Za|Zn|YT|WG,f1=s0|ZP|ZZ|YV|WC,f2=s1|ZW|Za|Ys|D2,f3=s1|ZZ|YB|Yl|D3,f4=s2|pD|Zc|Zz|YR|Wf,f5=s2|qD|QA|Zb|Yz|Wa,f6=s3|UD|ZS|Zz|Ya|Wk,f7=s3|QA|VD|ZT|YQ|JJ;_BF(8)_P4(0xd858958c,0x1a1b81b3,0x89bc9161,0x5d59a920)}}}{u32 s0=QB|VC|X|Zf|Zw,s1=uS|PU|C|i|ZO|Zu;_BK(2)f0=s0|Z9|Zl|Wr|JW,f1=s0|Z8|ZK|WU|JX,f2=s1|Y8|YE|Yy|Wu;_BF(3)_P1(0x4f9eabc9)K1(2,0x9cbc8fc9)}}}}if(!E){{u32 s0=rD|X|Zg|Zw|WE,s1=PB|UC|N|Ze|Zs,s2=rD|S|Zd|Zu|Wc,s3=e|i|G|ZM|Zd|Zw;_BK(4)f0=s0|UD|ZZ|Y0|Wr|D2,f1=s0|PA|VD|Za|WU|D3,f2=s1|ZS|Zo|Yt|WJ,f3=s1|ZT|ZW|Ym|WK,f4=s2|VD|Z0|ZZ|Yx|Wf,f5=s2|pA|UD|Za|Yv|Wa,f6=s3|Zq|YA|YU|YW|Wu,f7=s3|ZY|Y9|YM|YN|JD;_BF(8)_P4(0x138eb761,0x149b588,0xd5ac8dc9,0xd1fe9a0a)}}}}if(B){{u32 s0=M|i|ZX|Zg|Zm,s1=h|T|ZM|Zf|Zu;_BK(2)f0=s0|pI|PK|Zo|YI|Jd,f1=s0|qI|QK|ZW|YL|Jr,f2=s1|ZQ|Zc|Zo|YT|YZ,f3=s1|ZU|ZW|Zb|YP|YV;_BF(4)_P2(0x11cba7c5,0x42dcbe0a)}}}}else if(A){{u32 s0=j|ZM|Zd|Ji,s1=k|T|ZX|Ze|Zm;_BK(2)f0=s0|ZT|Zn|WA|WT,f1=s0|ZP|ZS|W9|WX,f2=s1|Z6|Zb|Zl|Wn|JZ,f3=s1|Z4|ZK|Zc|J8|Jj;_BF(4)_P2(0x5aec9c03,0xc0ba04b)}}}}else if(E){{u32 s0=S|ZX|Zs|D6;_BK(1)f0=s0|ZY|Zb|WG|Wf,f1=s0|Zc|Yu|WC|Wa;_BF(2)_P1(0x29a7b3)}}}}}if(!y){if(!B){{u32 s0=L|ZO|Ji|D6,s1=e|ZM|JQ|DK,s2=QU|k|WM|DG;_BK(3)f0=s0|ZR|ZW|W2|D0,f1=s0|ZI|YB|Yb|DF,f2=s1|ZU|Zn|Jg|D5,f3=s1|ZP|ZQ|Jh|Jl,f4=s2|Z6|ZA|ZY|J6|JR,f5=s2|Z4|ZB|Yu|J9|JO;_BF(6)_P3(0x6cc8992,0xc48f9dad,0x502bb5da)}}}}if(!A){{u32 s0=PU|h|RI|Zu|WY;_BK(1)f0=s0|ZF|ZP|ZR|YZ|JO,f1=s0|ZC|ZI|Y8|YP|JR;_BF(2)_P1(0x1efcab9b)}}}}if(!D){{u32 s0=rD|Zd|Wm|DK,s1=M|N|ZO|Ze|D4,s2=O|X|ZO|Ze|DU;_BK(3)f0=s0|UD|Z0|Yz|JL,f1=s0|pA|VD|YR|JI,f2=s1|vK|Zn|YQ|W2|Wq,f3=s1|uK|ZP|Ya|Yb|J5,f4=s2|QI|m|Z9|ZD|Zl|Ye,f5=s2|PI|n|Z8|ZE|ZK|Yg;_BF(6)_P3(0xde0bb62b,0xaee8e6a,0xf1eabed)}}}{u32 s0=M|RI|T|Zd|DV;_BK(1)f0=s0|vK|PI|PM|VL|Zl|YH,f1=s0|uK|QI|QM|UL|ZK|YG;_BF(2)_P1(0x5c09b222)}}}}if(!E){{u32 s0=qU|uS|C|ZG|D4,s1=pC|UB|RA|Ze|DK,s2=M|G|ZX|Ze|Jm,s3=O|T|ZO|Zg|D4;_BK(4)f0=s1|qD|Zz|Yv|WP,f1=s1|pD|QA|Yx|WI,f2=s2|vK|Zn|YU|Yb|Wq,f3=s2|uK|ZP|YN|W2|J5,f4=s3|a|n|Zq|YV|W6,f5=s3|b|m|ZY|YT|Yd,f6=s0|YG|Yu|W8;_BF(7)_P3(0x821baa83,0x16a85ec,0x172e89e4)K1(6,0x53ca93a1)}}}{u32 s0=M|X|ZG|Zf|D7,s1=O|RI|N|Zf|DV;_BK(2)f0=s0|b|Z3|Zq|WU|DA,f1=s0|a|Z2|ZY|Wr|Jy,f2=s1|PI|Z5|Zo|Yt|DS,f3=s1|QI|Z7|ZW|Ym|DQ;_BF(4)_P2(0x4439902b,0x41c9b5ac)}}}}if(B){{u32 s0=e|ZM|Zf|D9;_BK(1)f0=s0|ZI|Zl|JH|Jl,f1=s0|ZK|ZR|Wj|D5;_BF(2)_P1(0xc15fb823)}}}}else if(E){{u32 s0=RI|ZX|Zu|DJ;_BK(1)f0=s0|ZF|ZW|YH|Jb,f1=s0|ZC|YB|YG|JS;_BF(2)_P1(0x8478801d)}}}}}if(!t){if(!B){{u32 s0=PU|L|Ja|Jm,s1=e|ZO|JC|DN,s2=e|ZM|JM|DG;_BK(3)f0=s0|UM|ZA|ZI|ZY|W2,f1=s0|VM|ZB|ZR|Yb|Yu,f2=s1|ZQ|Zl|Je|D5,f3=s1|ZK|ZU|Jf|Jl,f4=s2|ZF|ZR|Zl|JR|Jl;_BF(5)_P2(0x90e6be96,0x52a5aaa9)K1(4,0xa733b98e)}}}}if(!A){{u32 s0=x|RI|ZO|Zs|JK;_BK(1)f0=s0|Z4|ZC|ZW|JE|JS,f1=s0|Z6|ZF|YB|JB|Jb;_BF(2)_P1(0xcd858958)}}}}if(!D){{u32 s0=rD|Zf|WS|DN,s1=M|N|ZM|Zg|DD,s2=O|G|ZO|Zd|DG;_BK(3)f0=s0|VD|Z1|WG|Wj,f1=s0|qA|UD|WC|JH,f2=s1|Zl|Ya|W2|Jy,f3=s1|ZK|YQ|Yb|DA,f4=s2|QI|n|Z7|ZE|Zq|Yf,f5=s2|PI|m|Z5|ZD|ZY|Yh;_BF(6)_P3(0x4821812f,0x9cc4b96e,0xdc67892e)}}}}if(!E){{u32 s0=qU|ZX|DD|DP,s1=pU|US|ZG|DU,s2=qC|UB|RA|Zg|DN,s3=O|T|ZM|Ze|DD;_BK(4)f0=s1|ZC|ZW|WC|JR,f1=s1|ZF|YB|WG|JO,f2=s2|pD|Y0|YH|J2,f3=s2|qD|PA|YG|J1,f4=s3|a|n|Zo|WD|Wn,f5=s3|b|m|ZW|WH|J8,f6=s0|YB|Yx|W7;_BF(7)_P3(0x17829297,0x14319d87,0x8104bee0)K1(6,0xc5e0a4a5)}}}{u32 s0=M|X|ZX|Zd|D9,s1=M|G|ZG|Zg|Ji;_BK(2)f0=s0|uK|b|Z2|Zo|WU|J5,f1=s0|a|vK|Z3|ZW|Wq|Wr,f2=s1|Zl|YN|Yb|Jy,f3=s1|ZK|YU|W2|DA;_BF(4)_P2(0xd213a72f,0x9740b2e8)}}}}if(B){{u32 s0=e|ZO|Zd|D7;_BK(1)f0=s0|ZR|Zn|JI|Jl,f1=s0|ZI|ZP|JL|D5;_BF(2)_P1(0x57758f27)}}}}}if(I){{u32 s0=QG|VH|ZM|JF,s1=h|G|ZO|Zw|Wz,s2=k|G|Yo|DV,s3=VR|ZM|Zs|WB;_BK(4)f0=s0|ZC|Zl|YE|YG,f1=s0|ZF|ZK|YD|YH,f2=s1|ZB|Zo|YA|YN|YZ,f3=s1|ZA|ZW|Y9|YP|YU,f4=s2|PQ|VP|Z6|ZC|Zl|Y9,f5=s2|QQ|UP|Z4|ZF|ZK|YA,f6=s3|ZB|Zn|YA|Yz,f7=s3|ZA|ZP|Y9|YR;_BF(8)_P4(0x1385b880,0x56d6ad47,0x1801b306,0x16559d0e)}}}}else if(F){{u32 s0=ZO|Zm|Wg,s1=B|PU|O|Zs|WY,s2=h|N|ZG|Zu|Yn;_BK(3)f0=s0|ZA|Zn|YE|Yx,f1=s0|ZB|ZP|YD|Yv,f2=s1|qI|Z7|ZK|ZU|DS,f3=s1|pI|YK|DH|DQ,f4=s2|ZF|Zq|YD|YP|YQ,f5=s2|ZC|ZY|YE|YZ|Ya;_BF(6)_P3(0x85af8f84,0x944d8ff2,0xcb7891c5)}}}}else if(y){{u32 s0=A|qU|WM|DK;_BK(1)f0=s0|ZQ|ZW|Yb|Jv,f1=s0|ZU|YB|W2|Jt;_BF(2)_P1(0x5b3b939a)}}}}else if(t){{u32 s0=WV|Jw|DN,s1=c|ZM|JP|DU;_BK(2)f0=s0|qK|ZY|Yb|W9,f1=s0|pK|Yu|W2|WA,f2=s1|QI|Z8|Zn|Ys|Jv,f3=s1|PI|Z9|ZP|Yl|Jt;_BF(4)_P2(0xcd11a49e,0x88369ca0)}}}}}if(pF){if(!I){{u32 s0=i|ZM|YJ|Ju,s1=A|ZM|JK|DI;_BK(2)f0=s0|Zq|YA|Yc|Wu,f1=s0|ZY|Y9|W5|JD,f2=s1|ZQ|ZS|ZW|JW,f3=s1|ZT|ZU|YB|JX;_BF(4)_P2(0x5af71bf4,0x4b151b82)}}}}if(!F){{u32 s0=i|ZO|Yn|Jx,s1=A|QU|WY|DL,s2=j|S|ZG|Zv|Wg;_BK(3)f0=s0|Zo|YA|Yy|We,f1=s0|ZW|Y9|Yw|WZ,f2=s1|ZS|ZU|ZY|WK,f3=s1|ZQ|ZT|Yu|WJ,f4=s2|Zn|WC|WX|DB,f5=s2|ZP|WG|WT|Jz;_BF(6)_P3(0xccdd2cf0,0xdd3f2c86,0x87fa1736)}}}}if(!y){{u32 s0=B|pU|O|Zt|WM,s1=E|vS|VU|ZG|Zp,s2=B|L|Zt|Y5|WY,s3=QR|h|ZM|Zg|Zp,s4=PR|k|ZX|Zd|Zr;_BK(5)f0=s0|ZP|ZQ|W4|DS,f1=s0|ZU|Y8|YY|DQ,f2=s1|Zl|YG|Wj,f3=s1|ZK|YH|JH,f4=s3|ZI|Zq|YP|Je,f5=s3|ZR|ZY|YZ|Jf,f6=s4|Z4|Zn|J9|Jh,f7=s4|Z6|ZP|J6|Jg,f8=s2|ZI|Zn|Yb|DR;_BF(9)_P4(0x124930ee,0x3ab3098,0x992f1b1e,0xd7f8055f)K1(8,0x71590fbe)}}}{u32 s0=A|x|ZO|Zr|JC;_BK(1)f0=s0|Z4|Zl|Jc|Je,f1=s0|Z6|ZK|Jf|Jn;_BF(2)_P1(0xd9ac2b57)}}}}if(!t){{u32 s0=M|c|ZX|Zp|JP,s1=A|h|ZO|Zt|Wi,s2=B|k|ZG|Zv|JQ,s3=QR|x|ZM|Zf|Zv;_BK(4)f0=s0|b|vK|Z2|Zn|Ys|Wq,f1=s0|a|uK|Z3|ZP|Yl|J5,f2=s1|ZQ|Zq|YZ|JH,f3=s1|ZU|ZY|YP|Wj,f4=s2|Z6|Zn|JL|JZ,f5=s2|Z4|ZP|JI|Jj,f6=s3|Z6|Zl|JB|JH,f7=s3|Z4|ZK|Wj|JE;_BF(8)_P4(0x8a630412,0xad50994,0x440217d5,0x4a5639dd)}}}}if(y){{u32 s0=T|ZO|Zr|YJ;_BK(1)f0=s0|qK|a|Zl|YT|Yz,f1=s0|pK|b|ZK|YR|YV;_BF(2)_P1(0x5e5c2a90)}}}}}else if(qF){if(!I){{u32 s0=B|d|ZX|Y5|Jx,s1=PR|j|ZG|Ze|Zp;_BK(2)f0=s1|Z5|ZH|ZR|Zl|WX,f1=s1|Z7|ZI|ZK|ZL|WT,f2=s0|Z5|ZR|Zn|JW;_BF(3)_P1(0x87d3b085)K1(2,0x7795862c)}}}}if(!F){{u32 s0=ZG|Y5|W1|Ju,s1=B|j|ZX|Zt|WB;_BK(2)f0=s1|Z7|ZL|ZU|Zl|J4,f1=s1|ZH|ZK|WW|DH,f2=s0|Zl|WK|Jd;_BF(3)_P1(0x1429a20f)K1(2,0xe1bfb128)}}}}if(!y){{u32 s0=M|G|ZM|Zp|Yn,s1=QR|e|ZX|Ze|Zv;_BK(2)f0=s0|uK|Zn|Yh|Yj|Wq,f1=s0|vK|ZP|Yf|Yq|J5,f2=s1|ZQ|Zl|YM|W8,f3=s1|ZK|ZU|YW|WQ;_BF(4)_P2(0x4a7f9e6e,0x8a4aa3a1)}}}}if(!t){{u32 s0=pU|D|ZM|Zt|DP,s1=pC|VB|RA|Zr|YJ,s2=rD|Zr|Wg|J7,s3=O|T|ZX|Zt|Yn;_BK(4)f0=s1|pD|Y0|W6|Je,f1=s1|qD|PA|Yd|Jf,f2=s2|VD|Z1|Yw|WQ,f3=s2|qA|UD|Yy|W8,f4=s3|b|m|Zo|Yv|Wn,f5=s3|a|n|ZW|Yx|J8,f6=s0|YB|WH|JI;_BF(7)_P3(0x5f248605,0x3349aad,0xca11a562)K1(6,0x8ef5bf27)}}}{u32 s0=M|X|ZM|Zv|Yo,s1=M|N|ZX|Zt|Wz,s2=d|QU|L|Zp|Jw,s3=A|e|ZG|Zr|WB;_BK(4)f0=s0|a|vK|Z8|Zo|Ye|J5,f1=s0|uK|b|Z9|ZW|Yg|Wq,f2=s1|Zl|Ym|Yq|DM,f3=s1|ZK|Yj|Yt|DO,f4=s2|UM|ZF|ZQ|ZY|Yq,f5=s2|VM|ZC|ZU|Yj|Yu,f6=s3|ZI|Zl|YW|J2,f7=s3|ZK|ZR|YM|J1;_BF(8)_P4(0x9906bcad,0xd7d1a2ec,0xdbf3a514,0x19b0b12b)}}}}if(I){{u32 s0=vG|VH|ZX|YJ;_BK(1)f0=s0|ZB|Zl|Y9|Yd,f1=s0|ZA|ZK|YA|W6;_BF(2)_P1(0x5890a302)}}}}else if(F){{u32 s0=qH|VG|ZG|Yn;_BK(1)f0=s0|ZF|Zn|Y9|WH,f1=s0|ZC|ZP|YA|WD;_BF(2)_P1(0xceba9406)}}}}else if(t){{u32 s0=pU|ZM|Zr|W1;_BK(1)f0=s0|pK|ZD|ZR|ZY|Yj,f1=s0|qK|ZE|ZI|Yq|Yu;_BF(2)_P1(0x8604bf1c)}}}}}}if(!qE){if(!pF){if(!I){if(!B){{u32 s0=j|ZX|D9|DJ,s1=qU|QS|C|DV,s2=pC|UB|RA|Zu|Wi,s3=L|i|ZO|Zs|WB;_BK(4)f0=s0|ZL|ZP|ZR|ZS|WW,f1=s0|ZH|ZI|ZT|Y8|J4,f2=s2|qD|ZT|ZZ|Y0|W9,f3=s2|pD|PA|ZS|Za|WA,f4=s3|pI|VM|Zn|Wu|Jd,f5=s3|qI|UM|ZP|JD|Jr,f6=s1|ZS|ZU|Y8|Wl;_BF(7)_P3(0x87376367,0x84846c77,0x11b14f10)K1(6,0x55555555)}}}{u32 s0=QU|e|i|Zw|Ja,s1=h|S|ZG|Zw|JQ;_BK(2)f0=s0|ZQ|ZW|YD|YW|Wu,f1=s0|ZU|YB|YE|YM|JD,f2=s1|ZQ|ZZ|Zn|YZ|Wf,f3=s1|ZP|ZU|Za|YP|Wa;_BF(4)_P2(0xd3f25b2f,0x42a656df)}}}}if(!A){{u32 s0=qU|x|T|Zu|WM,s1=rD|Zu|Wm|JC,s2=x|i|Zu|Y1|WY,s3=k|S|ZO|Zs|Wi;_BK(4)f0=s0|Z6|ZK|Zc|YT|JB,f1=s0|Z4|Zb|YK|YV|JE,f2=s1|UD|Z1|ZT|Zc|YC,f3=s1|qA|VD|ZS|Zb|YF,f4=s3|Z6|Za|Zq|JZ|DB,f5=s3|Z4|ZY|ZZ|Jj|Jz,f6=s2|ZN|Zl|YA|JD|Jc;_BF(7)_P3(0xda5454a9,0xd89470df,0xc71489e)K1(6,0xb9446bf9)}}}}if(!D){{u32 s0=h|c|N|ZX|Ze|Zm,s1=PU|G|ZO|Zw|DP;_BK(2)f0=s0|QN|VO|Zn|Ya|JY,f1=s0|PN|UO|ZP|YQ|Js,f2=s1|ZS|Y8|YN|Wk;_BF(3)_P1(0x8cc74518)K1(2,0x8f524e9a)}}}}if(!E){{u32 s0=c|ZM|Zf|Zu,s1=PU|VS|T|ZO|Zm;_BK(2)f0=s0|Za|Zq|Ys|D2,f1=s0|ZY|ZZ|Yl|D3,f2=s1|ZK|Za|YT|WG,f3=s1|ZZ|YK|YV|WC;_BF(4)_P2(0xc2105b59,0x534f66)}}}}if(B){{u32 s0=x|S|ZX|Ze|Zs;_BK(1)f0=s0|Z6|ZZ|Zo|Wf|JB,f1=s0|Z4|ZW|Za|Wa|JE;_BF(2)_P1(0x2256696)}}}}}if(!F){if(!B){{u32 s0=pU|j|WM|D7,s1=k|T|ZO|Zw|WV,s2=rD|Zm|WE|JK,s3=k|i|ZG|Zw|JM;_BK(4)f0=s0|ZK|ZS|YC|WW,f1=s0|ZT|YF|YK|J4,f2=s1|Z4|ZP|Za|J8|J9,f3=s1|Z6|ZZ|Y8|Wn|J6,f4=s2|QA|VD|ZT|Za|WA,f5=s2|PA|UD|C|ZS|ZZ|W9,f6=s3|ZJ|Zn|YD|WZ|JZ;_BF(7)_P3(0x111d5463,0x47fa682b,0xc2fb5487)K1(6,0x24ea577b)}}}{u32 s0=x|S|ZG|Zm|WB;_BK(1)f0=s0|Z4|Zc|Zo|Wa|Jc,f1=s0|Z6|ZW|Zb|Wf|Jn;_BF(2)_P1(0x91df741c)}}}}if(!A){{u32 s0=qU|M|i|Zw|WY,s1=h|T|DJ|DV,s2=d|PU|QB|VC|Zm,s3=h|i|ZO|Zs|Jk,s4=L|S|Zw|Y1|WM;_BK(5)f0=s0|pI|QK|Z7|ZQ|ZY|YL,f1=s0|qI|PK|Z5|ZU|YI|Yu,f2=s1|ZI|ZY|ZZ|YP|YV,f3=s1|ZR|Za|YT|YZ|Yu,f4=s2|ZT|ZW|Zb|YF,f5=s2|ZS|Zc|YB|YC,f6=s3|ZQ|Zq|YE|Wu|Jp,f7=s4|QL|VM|ZI|ZS|Zb|Zq;_BF(8)_P3(0x5a3a6fa5,0x92d766a,0x9eeb482f)K1(6,0x6a3d493a)K1(7,0x392a50f5)}}}}if(!D){{u32 s0=vS|UU|S|ZO|Zu,s1=VC|T|Zg|Zu|Zx,s2=QB|VC|i|Ze|Zs,s3=k|c|G|ZX|Zd|Zw,s4=uS|QU|C|X|ZO|Zm;_BK(5)f0=s0|Za|Zo|YG|Wa,f1=s0|ZW|ZZ|YH|Wf,f2=s1|qD|Zc|Zz|YV|Yv,f3=s1|pD|QA|Zb|YT|Yx,f4=s2|Zq|Y9|W6|JD,f5=s2|ZY|YA|Yd|Wu,f6=s3|QQ|UP|Zo|Yl|WK,f7=s3|PQ|VP|ZW|Ys|WJ,f8=s4|Z3|YB|WU|J3;_BF(9)_P4(0x4bd86fd3,0x1a3c6b3e,0x8f094859,0x5fbe67db)K1(8,0x5c2b6c59)}}}}if(!E){{u32 s0=rD|i|Zd|Zs|WE,s1=rD|T|Zf|Zu|JA,s2=PG|UH|c|ZO|Zd,s3=h|c|G|ZM|Zg|Zs;_BK(4)f0=s0|VD|Y0|Y9|Yw|We,f1=s0|PA|UD|YA|Yy|WZ,f2=s1|UD|Z0|ZZ|YV|Yz,f3=s1|pA|VD|Za|YR|YT,f4=s2|Z3|Zo|Ys|Js,f5=s2|Z2|ZW|Yl|JY,f6=s3|PN|UO|Zl|YU|JX,f7=s3|QN|VO|ZK|YN|JW;_BF(8)_P4(0xd31954f1,0x462c7796,0x543a6c5d,0x1169799a)}}}{u32 s0=uS|PU|C|N|ZG|Zu;_BK(1)f0=s0|ZE|ZT|Zc|YK|YQ;_BF(1)K1(0,0x12fc7218)}}}}if(B){{u32 s0=qU|ZX|Zm|DP,s1=qC|UB|RA|Zg|Zw,s2=L|i|ZM|Ze|Zm,s3=h|S|ZX|Zd|Zu;_BK(4)f0=s1|qD|ZS|Zc|Y0|YF,f1=s1|pD|PA|ZT|Zb|YC,f2=s2|pI|UM|Z7|ZQ|Zn|JD,f3=s2|qI|VM|Z5|ZP|ZU|Wu,f4=s3|ZI|Zc|Zn|YP|Wa,f5=s3|ZP|ZR|Zb|YZ|Wf,f6=s0|ZR|ZT|Y8|JJ;_BF(7)_P3(0x177e7efd,0x824b5d9a,0xd15c4455)K1(6,0xc6af47df)}}}}else if(A){{u32 s0=rD|Zf|Zw|WS,s1=k|S|ZM|Zg|Zm;_BK(2)f0=s0|UD|Z1|ZS|ZZ|WA,f1=s0|qA|VD|ZT|Za|W9,f2=s1|Z4|Zb|Zq|J9|Jz,f3=s1|Z6|ZY|Zc|J6|DB;_BF(4)_P2(0x4b6e6255,0x9f8b5a14)}}}}else if(E){{u32 s0=PU|T|Zs|Ja,s1=c|ZO|Zw|JC;_BK(2)f0=s0|ZK|Zb|YG|YV,f1=s0|Zc|YH|YK|YT,f2=s1|Z8|Zq|Yl|JX,f3=s1|Z9|ZY|Ys|JW;_BF(4)_P2(0x93a95dec,0x51ea49d3)}}}}}if(!y){if(!B){{u32 s0=PU|M|WM|Ji;_BK(1)f0=s0|ZP|ZU|Yk|Jy,f1=s0|ZQ|Y8|Yr|DA;_BF(2)_P1(0x954c73cd)}}}}if(!A){{u32 s0=e|ZG|Jm|DJ,s1=QU|O|WY|DG;_BK(2)f0=s0|ZP|ZQ|Je|D5,f1=s0|ZU|Y8|Jf|Jl,f2=s1|PI|n|Z7|ZW|YF,f3=s1|QI|m|Z5|YB|YC;_BF(4)_P2(0x8aae7043,0xde6b480b)}}}}if(!D){{u32 s0=RI|ZO|Zf|Zs,s1=US|ZM|Y1|D9,s2=L|N|ZG|Zg|D4;_BK(3)f0=s0|ZC|Zq|WC|JR,f1=s0|ZF|ZY|WG|JO,f2=s2|UM|ZA|Zo|Yk|Yt,f3=s2|VM|ZB|ZW|Ym|Yr,f4=s1|Zq|Yv|W0;_BF(5)_P2(0xcf89487d,0x996e7435)K1(4,0x3a1f5b5a)}}}}if(!E){{u32 s0=L|G|ZM|Zg|Jm,s1=O|S|ZG|Ze|D4,s2=L|X|ZO|Zd|D7,s3=h|N|ZG|Ze|DU;_BK(4)f0=s0|UM|ZA|Zo|Yh|Yr,f1=s0|VM|ZB|ZW|Yf|Yk,f2=s1|QL|n|Zk|Zl|Yy,f3=s1|PL|m|ZK|Zh|Yw,f4=s2|b|Z9|Zl|Wr|DF,f5=s2|a|Z8|ZK|WU|D0,f6=s3|ZB|Zn|YP|Yt|JO,f7=s3|ZA|ZP|YZ|Ym|JR;_BF(8)_P4(0x92ea7fb3,0x84ae73bb,0xd7b96a74,0x815e563c)}}}}if(D){{u32 s0=Y1|Ja|DK;_BK(1)f0=s0|Zo|WC|J1;_BF(1)K1(0,0x3fcf7ed4)}}}}}if(!t){if(!B){{u32 s0=M|ZX|Jm|D6;_BK(1)f0=s0|vK|ZK|ZQ|Yk|Wq,f1=s0|uK|ZU|YK|Yr|J5;_BF(2)_P1(0x36644c9)}}}}if(!A){{u32 s0=pU|d|e|ZX|Ji;_BK(1)f0=s0|ZK|ZU|Jg|D5,f1=s0|ZQ|YK|Jh|Jl;_BF(2)_P1(0x1c844747)}}}}if(!D){{u32 s0=QG|UH|RI|ZM|Zd,s1=L|N|ZX|Ze|DD,s2=VS|ZO|Y1|D7,s3=h|RI|G|ZO|Zg|Zu;_BK(4)f0=s0|ZA|Zo|YR|JR,f1=s0|ZB|ZW|Yz|JO,f2=s1|Zq|Yk|Ym|D0,f3=s1|ZY|Yr|Yt|DF,f4=s3|ZF|Zl|YZ|Yf|Jb,f5=s3|ZC|ZK|YP|Yh|JS,f6=s2|Zo|YH|WQ;_BF(7)_P3(0x59a37f79,0xf444331,0x1cf06abe)K1(6,0xac356c5e)}}}}if(!E){{u32 s0=O|S|ZX|Zg|DD,s1=L|X|ZM|Zf|D9,s2=L|G|ZO|Ze|Ji;_BK(3)f0=s0|PL|n|Zk|Zn|Yc,f1=s0|QL|m|ZP|Zh|W5,f2=s1|b|VM|Z8|ZB|Zn|Wr,f3=s1|a|UM|Z9|ZA|ZP|WU,f4=s2|Zq|Yf|Yr|D0,f5=s2|ZY|Yh|Yk|DF;_BF(6)_P3(0x128444bf,0x41935d70,0x4c048b7)}}}{u32 s0=k|G|ZG|Zd|DG;_BK(1)f0=s0|PQ|UP|Z6|ZA|Zo|JS,f1=s0|QQ|VP|Z4|ZB|ZW|Jb;_BF(2)_P1(0x522774ff)}}}}if(D){{u32 s0=ZO|JM|DN,s1=ZM|JC|DG;_BK(2)f0=s1|ZF|Zq|YH|Jb,f1=s1|ZC|ZY|YG|JS,f2=s0|Zq|YR|WI;_BF(3)_P1(0x5c735af7)K1(2,0xa9e549d0)}}}}}if(I){{u32 s0=qU|D|US|ZG|Zu,s1=O|G|ZO|Zs|JF,s2=A|e|ZM|Zs|Jk,s3=PU|x|ZO|Zm|W1;_BK(4)f0=s0|ZA|ZK|YE|Yx,f1=s0|ZB|YD|YK|Yv,f2=s1|pI|Z7|Zn|YN|DS,f3=s1|qI|Z5|ZP|YU|DQ,f4=s3|Z4|ZA|ZK|Y9|Jn,f5=s3|Z6|ZB|YA|YK|Jc,f6=s2|ZB|ZU|Zo|YE|Jl;_BF(7)_P3(0x5da4556e,0x96414ed7,0x87a34ea1)K1(6,0xed157e77)}}}}else if(F){{u32 s0=UR|ZX|Zw|WV,s1=O|X|ZO|Zu|Wh,s2=O|N|ZG|Zm|JP;_BK(3)f0=s0|ZB|ZK|YA|Yz,f1=s0|ZA|Y9|YK|YR,f2=s1|pI|Z3|Zo|Ye|DQ,f3=s1|qI|Z2|ZW|Yg|DS,f4=s2|qI|n|Z5|ZE|Zl|YQ,f5=s2|pI|m|Z7|ZD|ZK|Ya;_BF(6)_P3(0xce5e47e4,0x45386c14,0xbef7255)}}}{u32 s0=M|T|ZG|Zm|JF,s1=B|QU|h|Zw|WY,s2=A|PU|k|Zs|WM;_BK(3)f0=s0|qI|vK|PM|UL|Zo|Yz,f1=s0|pI|uK|QM|VL|ZW|YR,f2=s1|ZB|ZU|ZY|YD|YZ,f3=s1|ZA|ZQ|YE|YP|Yu,f4=s2|Z6|ZC|ZP|YE|Jj,f5=s2|Z4|ZF|Y8|YD|JZ;_BF(6)_P3(0x162f75db,0x54da6c62,0x1a0d7223)}}}}else if(y){{u32 s0=B|ZM|WB|Jm,s1=PR|ZM|Zg|D4,s2=RI|ZO|Zu|Y5|W1;_BK(3)f0=s0|qK|Zo|Yb|W9,f1=s0|pK|ZW|W2|WA,f2=s1|ZI|Zq|Yr|Jt,f3=s1|ZR|ZY|Yk|Jv,f4=s2|pK|QI|ZT|Zo|YC;_BF(5)_P2(0x151a7e74,0x10ca5bfa)K1(4,0xe08c6d53)}}}}else if(t){{u32 s0=PR|ZO|Ze|DD,s1=B|ZO|Wi|Ji;_BK(2)f0=s0|pK|Zo|YF|Yr,f1=s0|qK|ZW|YC|Yk,f2=s1|ZQ|Zq|Yb|Jv,f3=s1|ZU|ZY|W2|Jt;_BF(4)_P2(0x86e06cfe,0x83304970)}}}}}if(!qF){if(!I){if(!B){{u32 s0=UC|Zu|Zx|WV,s1=d|PB|VC|Zs|Y1,s2=h|i|ZX|Zm|JK,s3=PU|L|S|Zu|Ja;_BK(4)f0=s0|qD|QA|Z7|ZZ|WA,f1=s0|pD|PA|C|Z5|Za|W9,f2=s2|ZI|ZP|YE|YZ|We,f3=s2|ZR|Y8|YD|YP|WZ,f4=s3|PL|VM|ZP|Zb|DH,f5=s3|QL|UM|Z7|ZU|Zc|Y8,f6=s1|Z7|ZU|Zl|WJ;_BF(7)_P3(0xc264feb2,0xc097e390,0x9380fa5f)K1(6,0x3441e285)}}}{u32 s0=e|S|ZO|Zm|JC;_BK(1)f0=s0|ZI|Zb|Zo|YW|Wa,f1=s0|ZR|ZW|Zc|YM|Wf;_BF(2)_P1(0x51c3ee60)}}}}if(!A){{u32 s0=pU|d|rD|Zu|WO,s1=rD|Zs|WN|Jk,s2=k|i|ZM|Zu|D6;_BK(3)f0=s0|pA|UD|Z7|Zc|YF,f1=s0|qA|VD|C|Z5|Zb|YC,f2=s2|Z6|ZY|YD|J9|JD,f3=s2|Z4|YE|Yu|Wu|J6,f4=s1|UD|Z7|ZI|Y0|Wk;_BF(5)_P2(0x9e74e21a,0x8e40fdd1)K1(4,0x6851fe2d)}}}}if(!D){{u32 s0=N|ZM|Zg|Zw,s1=rD|S|Zf|Zm|WS,s2=j|T|ZX|Zf|D7;_BK(3)f0=s0|Z5|Zo|Ym|J3,f1=s0|Z7|ZW|Yt|Wl,f2=s1|VD|Z0|ZZ|Yw|Wa,f3=s1|pA|UD|Za|Yy|Wf,f4=s2|Zq|YT|WD|WT,f5=s2|ZY|YV|WH|WX;_BF(6)_P3(0x9fa2fda7,0x4b47c5e6,0xc945c1ef)}}}}if(!E){{u32 s0=X|ZX|Zd|Zs,s1=qU|S|ZX|Zw|DP,s2=qC|UB|RA|S|Zg|Zm,s3=PG|UH|G|ZG|Zg;_BK(4)f0=s0|Z8|ZE|Zc|Zl|Ye,f1=s0|Z9|ZD|ZK|Zb|Yg,f2=s2|pD|Zc|Zz|W6|Wa,f3=s2|qD|QA|Zb|Yd|Wf,f4=s3|Z7|Zo|Yf|JJ,f5=s3|Z5|ZW|Yh|Wk,f6=s1|ZZ|YK|WH|Jz;_BF(7)_P3(0xd175e3e6,0x1757d94e,0x9426f621)K1(6,0xc686e06c)}}}{u32 s0=M|i|T|ZM|Ze|Zw;_BK(1)f0=s0|pI|PK|QM|UL|Zl|Yv,f1=s0|qI|PM|QK|VL|ZK|Yx;_BF(2)_P1(0x8262fa29)}}}}if(A){{u32 s0=vS|UU|ZO|Zs;_BK(1)f0=s0|Z5|Za|Zq|WA,f1=s0|Z7|ZY|ZZ|W9;_BF(2)_P1(0x4bf1c860)}}}}else if(D){{u32 s0=qU|i|Zm|WY,s1=T|Zm|Y1|WM;_BK(2)f0=s0|ZW|Y9|Yv|We,f1=s0|YA|YB|Yx|WZ,f2=s1|Zb|Zo|WD|Wn;_BF(3)_P1(0x5a13c816)K1(2,0x3903f746)}}}}else if(E){{u32 s0=G|ZG|Zw|WB;_BK(1)f0=s0|Z5|ZE|Zc|Zq|YU,f1=s0|Z7|ZD|ZY|Zb|YN;_BF(2)_P1(0x91f6d3af)}}}}}if(!F){if(!B){{u32 s0=d|PU|x|i|ZX|Zw;_BK(1)f0=s0|Z4|ZW|YA|WZ|JB,f1=s0|Z6|Y9|YB|We|JE;_BF(2)_P1(0x13eec153)}}}}if(!A){{u32 s0=pU|e|T|Zu|WY,s1=QS|UU|ZM|Zm,s2=e|i|Zu|Y5|WM;_BK(3)f0=s0|ZK|ZQ|Zb|YM|YT,f1=s0|ZU|Zc|YK|YV|YW,f2=s1|Z7|Zb|Zq|YC,f3=s1|Z5|ZY|Zc|YF,f4=s2|ZI|Zl|YD|We|Jl;_BF(5)_P2(0x1a48ced5,0xd80bdaea)K1(4,0x7958f185)}}}}if(!D){{u32 s0=qU|VS|i|ZM|Zs,s1=PG|VH|N|ZO|Ze,s2=j|T|ZG|Zd|D9,s3=VS|T|ZX|Zs|Y1,s4=QU|c|ZG|Zw|DP;_BK(5)f0=s0|ZW|YD|YR|WZ,f1=s0|YB|YE|Yz|We,f2=s1|Z5|ZD|Zb|Zq|Yt,f3=s1|Z7|ZE|ZY|Zc|Ym,f4=s2|Zo|W6|WT|J8,f5=s2|ZW|Yd|WX|Wn,f6=s3|Za|Zo|Yc|J8,f7=s4|Z9|Y8|Wb|JY;_BF(8)_P3(0xc9e9da9c,0x988caa3,0x5f6ff6eb)K1(6,0xaaf9e5cc)K1(7,0x4f4ed4e6)}}}{u32 s0=k|X|G|ZM|Zf|Zm;_BK(1)f0=s0|QQ|VP|Zn|Yg|Wk,f1=s0|PQ|UP|ZP|Ye|JJ;_BF(2)_P1(0x4cdbdf64)}}}}if(!E){{u32 s0=G|ZX|Ze|Zu,s1=QG|UH|X|ZG|Zf;_BK(2)f0=s0|Z7|ZD|ZZ|Zq|Yh,f1=s0|Z5|ZE|ZY|Za|Yf,f2=s1|Z9|Zn|Ye|Wl,f3=s1|Z8|ZP|Yg|J3;_BF(4)_P2(0x20cc125,0x475fd4e2)}}}}if(B){{u32 s0=e|S|ZM|Zf|Zs;_BK(1)f0=s0|ZQ|Za|Zo|YM|Wf,f1=s0|ZU|ZW|ZZ|YW|Wa;_BF(2)_P1(0xc239fcea)}}}}else if(D){{u32 s0=N|ZO|Zu|Wi;_BK(1)f0=s0|Z7|Zo|Ya|Wk,f1=s0|Z5|ZW|YQ|JJ;_BF(2)_P1(0xc58ef2d)}}}}else if(E){{u32 s0=X|ZG|Zm|JQ;_BK(1)f0=s0|ZZ|Zl|Yg|D2,f1=s0|ZK|Za|Ye|D3;_BF(2)_P1(0x428ff16c)}}}}}if(!y){if(!B){{u32 s0=qU|k|WM|DD,s1=O|ZX|WB|D7;_BK(2)f0=s0|ZK|ZN|W0|J9,f1=s0|ZJ|YK|W7|J6,f2=s1|m|Zn|YF|Yk,f3=s1|n|ZP|YC|Yr;_BF(4)_P2(0xd71cd6bd,0x177dc682)}}}}if(!A){{u32 s0=pU|h|WY|D9,s1=qU|x|Ja|Ji,s2=M|ZO|JM|DD,s3=M|ZM|JC|DU;_BK(4)f0=s0|ZI|ZW|W8|DC,f1=s0|ZR|YB|WQ|Jp,f2=s1|ZJ|ZK|WP|JE,f3=s1|ZN|YK|WI|JB,f4=s3|PI|Z7|ZU|Zo|DM,f5=s3|QI|ZW|DH|DO,f6=s2|ZI|Zo|YY|Jy;_BF(7)_P3(0x99cbc8fc,0xdc98dd3b,0x5c5afd44)K1(6,0xa9ccee63)}}}}if(!D){{u32 s0=UC|Ze|Zy|Jm,s1=e|RI|X|ZG|Zd|Zu;_BK(2)f0=s0|pD|Y0|Yc|Jf,f1=s0|qD|PA|W5|Je,f2=s1|PO|UN|Z3|ZA|Zl|JO,f3=s1|QO|VN|Z2|ZB|ZK|JR;_BF(4)_P2(0x8adad5a8,0xdcecf0c2)}}}}if(!E){{u32 s0=rD|Zd|Wc|Jm,s1=L|c|ZG|Zf|Ji,s2=PU|VS|ZX|DK,s3=e|N|ZO|Zg|DG;_BK(4)f0=s0|VD|Z1|W8|WH,f1=s0|qA|UD|WD|WQ,f2=s1|a|Z3|Zq|Wy|DR,f3=s1|b|Z2|ZY|Wb|DT,f4=s2|ZK|W0|WH,f5=s2|YK|W7|WD,f6=s3|ZF|Zo|YM|YQ|JR,f7=s3|ZC|ZW|YW|Ya|JO;_BF(8)_P4(0xd6cac900,0xc4dcd2cb,0x69fc6f4,0x923bee83)}}}}if(B){{u32 s0=O|ZX|Zg|DN;_BK(1)f0=s0|n|ZL|ZQ|Zl|W2,f1=s0|m|ZH|ZK|ZU|Yb;_BF(2)_P1(0x12ade30c)}}}}else if(E){{u32 s0=ZX|D6|D9;_BK(1)f0=s0|ZP|Yw|J1,f1=s0|Y8|Yy|J2;_BF(2)_P1(0x34fe37a)}}}}}if(!t){if(!B){{u32 s0=k|ZX|WV|D4,s1=pU|L|RI|Zs|Ja,s2=O|ZG|Wi|D9,s3=d|O|RI|ZX|Zs|Y5;_BK(4)f0=s0|ZN|ZP|WQ|J6,f1=s0|ZJ|Y8|W8|J9,f2=s1|PI|Z5|ZK|ZR|DR,f3=s1|QI|Z7|ZI|YK|DT,f4=s2|m|ZH|ZI|Zl|Yk,f5=s2|n|ZK|ZL|ZR|Yr,f6=s3|PI|ZT|ZU|Zl|DS;_BF(7)_P3(0x4136e1b9,0x17d1ddf1,0x8157f186)K1(6,0x74c1e2a1)}}}}if(!A){{u32 s0=x|ZO|WV|Jm,s1=h|ZM|D7|DJ,s2=M|Y1|Ja|D4;_BK(3)f0=s0|ZJ|ZP|J2|JB,f1=s0|ZN|Y8|J1|JE,f2=s1|ZR|ZY|W7|DC,f3=s1|ZI|Yu|W0|Jp,f4=s2|vK|ZR|Zq|YY|Wq;_BF(5)_P2(0x4ab2ea3f,0xfe1fff8)K1(4,0x3fe6d967)}}}}if(!D){{u32 s0=VC|Zg|Zy|Ji,s1=e|RI|G|Ze|DV;_BK(2)f0=s0|qD|Zz|Yy|Jh,f1=s0|pD|QA|Yw|Jg,f2=s1|ZB|Zq|YN|YW|JS,f3=s1|ZA|ZY|YM|YU|Jb;_BF(4)_P2(0x1cf0e2ac,0xf95d201)}}}}if(!E){{u32 s0=rD|Zf|Ws|Ji,s1=L|c|ZX|Zd|Jm,s2=PU|US|ZG|DN,s3=QU|ZX|DG|DP;_BK(4)f0=s0|UD|Z0|Yd|W7,f1=s0|pA|VD|W0|W6,f2=s1|a|UM|Z2|ZF|Zo|Wy,f3=s1|b|VM|Z3|ZC|ZW|Wb,f4=s2|ZP|Yd|WQ,f5=s2|Y8|W6|W8,f6=s3|ZB|Y8|Yc|JO;_BF(7)_P3(0x40e0fe04,0x52f6e5cf,0x90b5f1f0)K1(6,0x42d7c7c2)}}}}if(B){{u32 s0=O|ZG|Ze|DK;_BK(1)f0=s0|n|Zn|W2|W9,f1=s0|m|ZP|Yb|WA;_BF(2)_P1(0x8487d408)}}}}else if(A){{u32 s0=M|RI|ZO|Zf|Zu;_BK(1)f0=s0|PI|Z5|ZR|Zo|DO,f1=s0|QI|Z7|ZI|ZW|DM;_BF(2)_P1(0xcfa0efce)}}}}else if(E){{u32 s0=PU|WM|D7;_BK(1)f0=s0|ZK|W5|WI,f1=s0|YK|Yc|WP;_BF(2)_P1(0x9565d47e)}}}}}if(I){{u32 s0=M|Zm|WV|Jw,s1=rD|Zu|WN|Wh,s2=PB|VC|Zu|Yo,s3=PR|L|ZG|Zg|Zw;_BK(4)f0=s0|qI|uK|ZP|Wq|Jr,f1=s0|pI|vK|Y8|J5|Jd,f2=s1|VD|ZB|Zz|YA|W6,f3=s1|QA|UD|ZA|Y9|Yd,f4=s2|ZC|Zn|YA|Yw,f5=s2|ZF|ZP|Y9|Yy,f6=s3|qI|VM|ZC|Zq|Jr,f7=s3|pI|UM|ZF|ZY|Jd;_BF(8)_P4(0xce77e057,0x4754db03,0x1b44c7ab,0x1606d268)}}}{u32 s0=d|h|Zu|Y5|Jw,s1=B|k|Zm|Y1|Ja;_BK(2)f0=s0|ZF|ZR|Zn|YD|Jp,f1=s1|ZA|ZJ|Zq|YE|J6;_BF(2)K1(0,0xfe70c6c8)K1(1,0xb0a7d889)}}}}else if(F){{u32 s0=O|c|Wz|DV,s1=B|L|ZX|Zu|Wi,s2=QU|e|ZG|Zm|W1,s3=x|Zs|JM|Jw;_BK(4)f0=s0|qI|m|Z9|ZH|Zn|Ys,f1=s0|pI|n|Z8|ZL|ZP|Yl,f2=s1|qI|UM|Z5|ZF|ZU|Zq,f3=s1|pI|VM|Z7|ZC|ZQ|ZY,f4=s2|ZF|ZK|ZR|YE|YW,f5=s2|ZC|ZI|YD|YK|YM,f6=s3|ZC|ZN|Zo|Y9|JE;_BF(7)_P3(0x565dd4ab,0x85fcc0e2,0x47bfd4dd)K1(6,0x2d09e40b)}}}}else if(y){{u32 s0=S|ZO|Wg|DN;_BK(1)f0=s0|pK|PL|Zh|Zq|WH,f1=s0|qK|QL|ZY|Zk|WD;_BF(2)_P1(0x86c9cb4d)}}}}else if(t){{u32 s0=S|ZM|JF|DK,s1=RI|i|ZX|Zu|YJ,s2=JK|Jw|DU;_BK(3)f0=s0|pK|QL|Zh|Zo|Yd,f1=s0|qK|PL|ZW|Zk|W6,f2=s1|Zn|YG|JD|JO,f3=s1|ZP|YH|Wu|JR,f4=s2|pK|QI|Z7|ZK|ZL|ZQ,f5=s2|qK|PI|Z5|ZH|ZU|YK;_BF(6)_P3(0x10e3fc49,0x5bc4c78f,0x4a26c7f9)}}}}}if(pF){if(!I){{u32 s0=A|j|ZM|Zv|WV,s1=c|ZX|JP|DI;_BK(2)f0=s0|Z7|ZL|ZP|ZU|J4,f1=s0|ZH|Y8|WW|DH,f2=s1|Z8|ZD|ZZ|Zq|Wb,f3=s1|Z9|ZE|ZY|Za|Wy;_BF(4)_P2(0xcc2278e5,0x890540db)}}}}if(!F){{u32 s0=c|ZG|Yo|DL;_BK(1)f0=s0|Z9|Zo|Wb|JJ,f1=s0|Z8|ZW|Wk|Wy;_BF(2)_P1(0x1f2f77df)}}}}if(!y){{u32 s0=qU|e|ZO|Zp|W1,s1=RI|ZG|Wg|DW,s2=L|G|ZX|Zp|YJ,s3=E|US|ZX|Zv|Y5;_BK(4)f0=s0|ZI|ZP|YW|J2,f1=s0|ZR|Y8|YM|J1,f2=s1|ZB|Zq|Yy|JS,f3=s1|ZA|ZY|Yw|Jb,f4=s2|UM|ZF|Zo|YU|YY,f5=s2|VM|ZC|ZW|YN|W4,f6=s3|Zq|WD|JL;_BF(7)_P3(0xc1bb6bc1,0x849c53ff,0xd9ff6431)K1(6,0x710a40d8)}}}}if(!t){{u32 s0=vG|UH|RI|ZX|JF,s1=O|S|ZM|Zt|YJ,s2=A|M|ZM|Zp|JK,s3=L|X|ZX|Zv|JP;_BK(4)f0=s0|ZF|Zo|Yc|JS,f1=s0|ZC|ZW|W5|Jb,f2=s1|PL|m|Zj|Zn|YR,f3=s1|QL|n|ZP|Zi|Yz,f4=s2|uK|ZI|ZK|W4|Wq,f5=s2|vK|ZR|YK|YY|J5,f6=s3|a|VM|Z2|ZC|Zn|Yg,f7=s3|b|UM|Z3|ZF|ZP|Ye;_BF(8)_P4(0x12b664fb,0x59915f3d,0x48735f4b,0xa8646f2)}}}{u32 s0=L|N|ZM|Zt|Wh,s1=VR|ZG|Zr|Jk;_BK(2)f0=s0|Zq|Ya|W4|DR,f1=s0|ZY|YQ|YY|DT,f2=s1|Zq|Yc|Jh;_BF(3)_P1(0x445158b3)K1(2,0xe2f05252)}}}}if(y){{u32 s0=Zp|JC|Jw;_BK(1)f0=s0|pK|ZD|ZR|Zo|Yj,f1=s0|qK|ZE|ZI|ZW|Yq;_BF(2)_P1(0x5e0f65f6)}}}}else if(t){{u32 s0=QR|ZG|Zf|Zt;_BK(1)f0=s0|qK|ZE|ZU|Zo|YY,f1=s0|pK|ZD|ZQ|ZW|W4;_BF(2)_P1(0xcdf5777c)}}}}}else if(qF){if(!I){{u32 s0=X|ZM|Yo|DW,s1=N|ZX|Wz|Ju,s2=G|ZO|YJ|DL;_BK(3)f0=s0|Z2|Zl|WU|JX,f1=s0|Z3|ZK|Wr|JW,f2=s1|ZT|Zo|Ya|WK,f3=s1|ZS|ZW|YQ|WJ,f4=s2|ZS|Zo|YN|Js,f5=s2|ZT|ZW|YU|JY;_BF(6)_P3(0x9a60f864,0xd4b7e625,0xdf33eda3)}}}}if(!F){{u32 s0=G|ZM|Yn|DI,s1=vG|UH|X|ZO|JP,s2=N|ZG|Wh|Jx,s3=j|T|ZO|Zv|JF;_BK(4)f0=s0|ZD|ZS|Za|Zq|YU,f1=s0|ZE|ZT|ZY|ZZ|YN,f2=s1|Z3|Zn|WJ|WU,f3=s1|Z2|ZP|WK|Wr,f4=s2|ZT|Zq|YQ|JW,f5=s2|ZS|ZY|Ya|JX,f6=s3|Zo|YH|WX|J8,f7=s3|ZW|YG|WT|Wn;_BF(8)_P4(0x4919daa7,0xc4acf60,0x429dd121,0x147aed69)}}}}if(!y){{u32 s0=B|qU|h|Zv|WM,s1=pU|A|k|Zt|WY,s2=VC|Zp|Zx|Wh,s3=rD|Zp|Yo|JA;_BK(4)f0=s0|ZQ|ZW|YZ|JH,f1=s0|ZU|YB|YP|Wj,f2=s1|Z6|ZK|JL|JZ,f3=s1|Z4|YK|JI|Jj,f4=s2|pD|Y0|YR|J1,f5=s2|qD|PA|Yz|J2,f6=s3|VD|Z1|Yx|JH,f7=s3|qA|UD|Yv|Wj;_BF(8)_P4(0xd2ded37e,0x9c09cd3f,0xc1cfce2a,0x9ddfd282)}}}{u32 s0=QR|O|ZM|Zd|Zr,s1=M|ZG|Zt|Y5|W1,s2=UR|ZM|Zv|JK;_BK(3)f0=s0|ZI|Zl|Yq|DQ,f1=s0|ZK|ZR|Yj|DS,f2=s2|ZP|WG|Jf,f3=s2|Y8|WC|Je,f4=s1|ZQ|Zo|Yr|DM;_BF(5)_P2(0x59b8f88e,0x485af8f8)K1(4,0xe2d9f5e1)}}}}if(!t){{u32 s0=pU|x|ZG|Zp|W1,s1=A|O|ZO|Zv|JQ,s2=L|c|ZM|Zp|Yo,s3=D|QU|US|ZO|Zr;_BK(4)f0=s0|Z4|ZP|Jc|Je,f1=s0|Z6|Y8|Jf|Jn,f2=s1|ZQ|Zl|W4|DS,f3=s1|ZK|ZU|YY|DQ,f4=s2|b|UM|Z8|ZA|Zo|Yl,f5=s2|a|VM|Z9|ZB|ZW|Ys,f6=s3|ZP|YG|Wj,f7=s3|Y8|YH|JH;_BF(8)_P4(0x1a7f1bd,0xca42ea04,0x19e3fe4d,0xdba0ea72)}}}}if(y){{u32 s0=S|ZG|Zr|Yn;_BK(1)f0=s0|qK|PL|Zi|Zq|Yx,f1=s0|pK|QL|ZY|Zj|Yv;_BF(2)_P1(0xcddcd0cf)}}}}}}if(!uE){if(!uF){if(!I){{u32 s0=c|YJ|WN|Jx,s1=QR|Zg|Wc|DI,s2=A|WB|Wc|Jx,s3=T|J7|JF|Ju;_BK(4)f0=s0|Z9|Wy|JW|Jo,f1=s0|Z8|Wb|Wt|JX,f2=s1|Z5|ZU|Y7|Wk,f3=s1|Z7|ZQ|Y4|JJ,f4=s2|Z7|Zb|YC|YO,f5=s2|Z5|Zc|Y6|YF,f6=s3|Za|Yd|Yp|Wn,f7=s3|ZZ|Y3|W6|J8;_BF(8)_P4(0xde95dfe6,0x9dd1cd46,0x9801e8c8,0x9093d885)}}}{u32 s0=j|G|Zr|Yn|WL,s1=qH|VG|i|YJ|JG,s2=A|JG|JK|DW;_BK(3)f0=s0|Z5|ZE|Yf|Yi|WX,f1=s0|Z7|ZD|Y2|Yh|WT,f2=s1|YE|YR|Wu|JT,f3=s1|YD|Yz|WR|JD,f4=s2|Z7|ZI|Wl|Wp,f5=s2|C|Z5|ZR|WR|J3;_BF(6)_P3(0xcdf0ef4b,0x59b6e74a,0x4854e73c)}}}}if(!F){if(!A){{u32 s0=j|Zr|WE|DJ,s1=Wi|Ws|Ju,s2=d|j|Zt|Y5|Wc,s3=vG|QU|UH|RD|WM;_BK(4)f0=s0|Z5|W9|WX|Ww,f1=s0|C|Z7|YX|WA|WT,f2=s1|Y7|J3|Jr,f3=s1|Y4|Wl|Jd,f4=s3|Z7|Zc|YF|WR,f5=s3|C|Z5|Zb|YC|Wp,f6=s2|ZL|Y7|WW|DH;_BF(7)_P3(0xd98d0dc,0xe2bdfcc,0xde7ed038)K1(6,0xfbbdcceb)}}}}if(!D){{u32 s0=c|Zf|W3|Ju,s1=j|X|Zg|Zt|WL,s2=vG|VH|i|Zf|JU;_BK(3)f0=s0|Z8|WK|Wy|JN,f1=s0|Z9|WJ|Wb|Wd,f2=s1|Z9|ZD|Y7|Yg|J4,f3=s1|Z8|ZE|Y4|Ye|WW,f4=s2|YE|WC|We|Jq,f5=s2|YD|WG|WZ|Wp;_BF(6)_P3(0x48bfe8e2,0x1e89cd88,0xcf9cd04e)}}}}if(!E){{u32 s0=T|Ze|WL|Jx,s1=j|N|Zd|Zv|Wm,s2=j|S|Ze|Zp|JV;_BK(3)f0=s0|Za|YV|Yi|WH,f1=s0|ZZ|Y2|YT|WD,f2=s1|Z7|ZH|Yp|Yt|WW,f3=s1|Z5|ZL|Y3|Ym|J4,f4=s2|Yy|WX|Wf|DE,f5=s2|Yw|WT|Wa|Wo;_BF(6)_P3(0x6b9ef81,0x505ed3c9,0x84bbeb88)}}}}if(A){{u32 s0=Ze|Ws|DL;_BK(1)f0=s0|Z5|Za|YO|WA,f1=s0|Z7|ZZ|Y6|W9;_BF(2)_P1(0xbfbfa42)}}}}}if(!y){if(!B){{u32 s0=pU|O|RD|Zr|WY,s1=k|Zr|JA|D6,s2=L|RD|Zr|Y5|WM;_BK(3)f0=s0|n|YC|Yb|Wo,f1=s0|m|C|YF|YS|W2,f2=s1|ZN|Y2|WQ|J6,f3=s1|C|ZJ|Y3|W8|J9,f4=s2|VM|ZB|ZQ|W4|DE;_BF(5)_P2(0x1108cc50,0x13cd39b)K1(4,0x7218f300)}}}}if(!A){{u32 s0=d|qU|L|Zt|Wm,s1=M|Zt|WE|D6,s2=h|Zp|Wc|JK,s3=d|O|Zt|Y1|WL,s4=x|Zt|JC|JU;_BK(5)f0=s0|ZI|Y4|Yj|DT,f1=s0|C|ZR|Y6|Yq|DR,f2=s1|ZI|YX|Yq|Jy,f3=s1|C|ZR|Yj|Ww|DA,f4=s2|ZR|Y6|W7|DC,f5=s2|C|ZI|Y4|W0|Jp,f6=s4|ZJ|WI|J0|JB,f7=s4|ZN|YS|WP|JE,f8=s3|ZQ|Y7|Yk|DQ;_BF(9)_P4(0xd82df39f,0x89c9f772,0x4febcdda,0xdaedd7e9)K1(8,0xbb3dcccf)}}}}if(!D){{u32 s0=O|S|Zg|Zp|WE,s1=L|X|Zf|Zr|W3,s2=O|X|Zd|Zt|Wc;_BK(3)f0=s0|QL|n|Zj|WG|D8,f1=s0|PL|m|Zi|WC|Ww,f2=s1|a|Z2|Ye|D8|DF,f3=s1|b|Z3|Yg|Ww|D0,f4=s2|b|n|Z9|ZD|Y7|WU,f5=s2|a|m|Z8|ZE|Y4|Wr;_BF(6)_P3(0x982bf704,0xcb3ceecb,0x5e09cdac)}}}{u32 s0=M|T|Ze|Zv|JA,s1=PU|Zp|WL|DP;_BK(2)f0=s0|a|uK|PM|VL|Y7|W5,f1=s0|b|vK|QM|UL|Y4|Yc,f2=s1|C|Y4|W5|Wj;_BF(3)_P1(0xd1ed463)K1(2,0x8d2be9ac)}}}}if(!E){{u32 s0=vS|VU|Zv|JV,s1=vG|VH|RI|Zd|W3,s2=L|N|Ze|Zp|WE,s3=O|N|Zg|Zv|JA;_BK(4)f0=s0|Yd|W7|J0,f1=s0|YS|W0|W6,f2=s1|ZC|Yw|JS|Jo,f3=s1|ZF|Yy|Wt|Jb,f4=s2|UM|ZA|Ya|Yq|JN,f5=s2|VM|ZB|YQ|Yj|Wd,f6=s3|m|ZH|Yp|Yt|W2,f7=s3|n|ZL|Y3|Yb|Ym;_BF(8)_P4(0xeacc26,0xd30cccc2,0x85ebf08a,0x10ded3ed)}}}{u32 s0=e|G|Zf|Zt|J7;_BK(1)f0=s0|YM|YU|Yi|W7,f1=s0|Y2|YN|YW|W0;_BF(2)_P1(0xc069fc6f)}}}}if(B){{u32 s0=M|Ze|Zr|WS,s1=k|Zd|Zt|WF;_BK(2)f0=s0|ZI|Yj|Yp|DM,f1=s0|ZR|Y3|Yq|DO,f2=s1|ZJ|J2|JZ|DE,f3=s1|ZN|Wo|J1|Jj;_BF(4)_P2(0x5cc1a0,0xd4b9f9e1)}}}}else if(A){{u32 s0=h|Zg|Zv|JG;_BK(1)f0=s0|ZQ|WI|JT|Jp,f1=s0|ZU|WP|WR|DC;_BF(2)_P1(0x9a6ee7a0)}}}}else if(E){{u32 s0=d|qU|Zp|WO,s1=Zv|WN|JM;_BK(2)f0=s0|Y3|W5|WI,f1=s0|Yc|WP|D1,f2=s1|Yw|W8|JN;_BF(3)_P1(0xd56fe65c)K1(2,0x234afa6b)}}}}}if(!t){if(!B){{u32 s0=e|Zt|Wv|DJ,s1=d|e|Zr|Y5|Ws,s2=M|Zv|WB|Wm,s3=k|Zp|JQ|JV;_BK(4)f0=s0|ZI|YM|Ww|JL,f1=s0|C|ZR|YW|YX|JI,f2=s2|ZQ|YY|Yp|DO,f3=s2|ZU|Y3|W4|DM,f4=s3|ZN|W8|J9|DE,f5=s3|ZJ|WQ|Wo|J6,f6=s1|ZR|Y7|YM|Je;_BF(7)_P3(0x1c3f8,0x93a6d32a,0x4743eb6b)K1(6,0xf624dfcf)}}}}if(!A){{u32 s0=d|PU|x|Zv|Wc,s1=h|Zr|Wi|JU;_BK(2)f0=s0|ZJ|Y3|WP|JE,f1=s0|ZN|WI|JB|D1,f2=s1|ZI|W0|JT|DC,f3=s1|ZR|W7|WR|Jp;_BF(4)_P2(0x9c92ef19,0x994f52a)}}}}if(!D){{u32 s0=L|G|Zg|Zt|W3,s1=O|G|Ze|Zr|Wc,s2=e|N|Zd|Zp|WS,s3=M|c|Ze|Zv|WF;_BK(4)f0=s0|YU|Yj|Jo|D0,f1=s0|YN|Yq|Wt|DF,f2=s1|m|ZE|Yb|Yf|Yi,f3=s1|n|ZD|Y2|Yh|W2,f4=s2|YW|Ya|Yp|J1,f5=s2|Y3|YM|YQ|J2,f6=s3|b|Z8|Wb|DE|DO,f7=s3|a|Z9|Wo|Wy|DM;_BF(8)_P4(0x1845cc08,0x8d70ef6f,0x5dc7c0ed,0x8922f8ac)}}}}if(!E){{u32 s0=qU|VS|Zt|JA,s1=qH|VG|RI|Zf|WN,s2=US|Zr|Y1|W3,s3=e|X|Zg|Zr|J7;_BK(4)f0=s0|Y3|W0|WH,f1=s0|W7|WD|D1,f2=s1|ZA|W5|JN|JS,f3=s1|ZB|Yc|Wd|Jb,f4=s3|QO|VN|Z2|Y7|WP,f5=s3|PO|UN|Z3|Y4|WI,f6=s2|Yd|J2|JN;_BF(7)_P3(0x4695f4d6,0x4526fbc6,0x1310deac)K1(6,0xb0b0e8e1)}}}}if(A){{u32 s0=x|Zf|Zp|JG;_BK(1)f0=s0|ZN|W0|J0|Jc,f1=s0|ZJ|YS|W7|Jn;_BF(2)_P1(0x4917c563)}}}}}if(F){{u32 s0=j|Zr|Wc|Wz;_BK(1)f0=s0|vM|VI|ZF|YO|Yy,f1=s0|uM|UI|ZC|Y6|Yw;_BF(2)_P1(0xd4b8e9c5)}}}}else if(y){{u32 s0=QR|Ze|Zp|WN,s1=i|Zr|WL|JF,s2=PU|Zv|W1|WL,s3=T|Zt|YJ|JU;_BK(4)f0=s0|ZU|Yj|Jo|Jt,f1=s0|ZQ|Yq|Wt|Jv,f2=s1|Zj|YH|YO|Wu,f3=s1|Zi|Y6|YG|JD,f4=s2|qK|ZH|ZU|Y4|Yq,f5=s2|pK|C|ZL|ZQ|Y6|Yj,f6=s3|qK|a|W5|Wn|J0,f7=s3|pK|b|YS|Yc|J8;_BF(8)_P4(0xc4fdf45,0x9438e9e1,0x85dae997,0x5d1dd62e)}}}}else if(t){{u32 s0=A|Zt|W3|WB,s1=c|Zt|YJ|Ws;_BK(2)f0=s0|ZR|YY|Jo|Jv,f1=s0|ZI|W4|Wt|Jt,f2=s1|pK|b|Z8|ZL|YO|Wb,f3=s1|qK|a|Z9|ZH|Y6|Wy;_BF(4)_P2(0x9fb5cdcf,0xd921fae1)}}}}}if(!vF){if(!I){if(!B){{u32 s0=d|QU|j|Zp|WO,s1=d|vG|VH|Y5|WF;_BK(2)f0=s0|ZS|Y3|YC|WW,f1=s0|ZT|YF|J4|D1,f2=s1|ZT|ZU|Wl|DE;_BF(3)_P1(0x51176641)K1(2,0x74d47a92)}}}}if(!A){{u32 s0=d|qU|J7|Jx;_BK(1)f0=s0|ZT|Zb|Y4|YF,f1=s0|C|ZS|Zc|Y6|YC;_BF(2)_P1(0xdee17a0d)}}}}if(!D){{u32 s0=G|Ze|WE|Ju,s1=vG|VH|X|Zf|Wv,s2=vG|UH|S|Ze|Ws;_BK(3)f0=s0|ZT|YU|J3|JN,f1=s0|ZS|YN|Wd|Wl,f2=s1|Za|Wr|D3|D8,f3=s1|ZZ|WU|Ww|D2,f4=s2|Za|Y7|YG|Wa,f5=s2|ZZ|Y4|YH|Wf;_BF(6)_P3(0x88a3729e,0xcdf06759,0xbd25df1)}}}}if(!E){{u32 s0=N|Ze|WN|DL,s1=j|T|Zd|Zr|Wv,s2=j|i|Zf|Zt|WO;_BK(3)f0=s0|ZS|YQ|JJ|JN,f1=s0|ZT|Ya|Wd|Wk,f2=s1|YT|Yx|J4|Jo,f3=s1|YV|Yv|WW|Wt,f4=s2|uM|UI|Yd|Yi|Wu,f5=s2|vM|VI|Y2|W6|JD;_BF(6)_P3(0x83277918,0xd5c04550,0x40f56637)}}}}if(B){{u32 s0=j|Ze|Zv|JV;_BK(1)f0=s0|ZT|W9|WX|J0,f1=s0|ZS|YS|WA|WT;_BF(2)_P1(0x84924c3b)}}}}}if(!F){{u32 s0=A|WL|WV|Ju,s1=qH|VG|X|YJ|WE,s2=N|W3|JF|DI,s3=G|Yo|Wv|Jx;_BK(4)f0=s0|ZI|ZT|Y6|WJ,f1=s0|C|ZR|ZS|Y4|WK,f2=s1|Z2|Wk|Wr|Wx,f3=s1|Z3|YX|WU|JJ,f4=s2|ZD|ZS|ZZ|Ya|Jo,f5=s2|ZE|ZT|Za|YQ|Wt,f6=s3|ZD|ZT|Zb|YN|Jo,f7=s3|ZE|ZS|Zc|YU|Wt;_BF(8)_P4(0x48cb4d09,0x5bda505d,0x150d4e1c,0x1e89459a)}}}{u32 s0=S|Yo|Wc|DW,s1=j|c|Zr|Wm|JP,s2=qH|VG|Y5|W1|JV,s3=B|j|Zr|WB|WF;_BK(4)f0=s0|Za|YO|Yx|DB,f1=s0|ZZ|Y6|Yv|Jz,f2=s1|Yi|Yl|WT|D3,f3=s1|Y2|Ys|WX|D2,f4=s3|ZS|YF|J0|J4,f5=s3|ZT|YC|YS|WW,f6=s2|ZT|Zc|WA|J0;_BF(7)_P3(0x9df86af5,0xdec7537,0x17685eb1)K1(6,0xe2fe4d96)}}}}if(!y){if(!B){{u32 s0=x|Zt|WN|WV,s1=d|x|Zr|Y1|WO;_BK(2)f0=s0|Z6|W0|Ww|Jc,f1=s0|C|Z4|YX|W7|Jn,f2=s1|Z6|Y7|J2|Jn;_BF(3)_P1(0xc01d5984)K1(2,0x363845b3)}}}}if(!A){{u32 s0=O|Zr|Wi|Wv,s1=L|Zt|WB|WO,s2=d|QU|e|Zv|JA;_BK(3)f0=s0|m|Yq|WA|Wx,f1=s0|n|YX|Yj|W9,f2=s1|ZR|YO|W2|D0,f3=s1|ZI|Y6|Yb|DF,f4=s2|ZU|Y3|Jg|D5,f5=s2|ZQ|Jh|Jl|D1;_BF(6)_P3(0xbf8423d,0x9ecd615a,0x5c8e7565)}}}}if(!D){{u32 s0=L|c|Zd|Zt|WE,s1=PU|US|Zv|Wv,s2=O|c|Zf|Zr|JA,s3=k|G|Zg|Zp|J7;_BK(4)f0=s0|b|Z8|Ys|Jo|DR,f1=s0|a|Z9|Yl|Wt|DT,f2=s1|Yv|WP|Ww,f3=s1|C|YX|Yx|WI,f4=s2|a|n|Yi|Wb|D3,f5=s2|b|m|Y2|Wy|D2,f6=s3|QQ|VP|Z4|Yp|Jf,f7=s3|PQ|UP|Z6|Y3|Je;_BF(8)_P4(0xd8595674,0x1a1a424b,0x4d6c7513,0x9ddb5a91)}}}{u32 s0=M|G|Zf|Zv|JG;_BK(1)f0=s0|YU|Yk|DA|DE,f1=s0|YN|Yr|Wo|Jy;_BF(2)_P1(0x493e62d0)}}}}if(!E){{u32 s0=QH|UG|Zg|Wm,s1=h|G|Zd|Zr|WS;_BK(2)f0=s0|Yp|Yz|JH,f1=s0|Y3|YR|Wj,f2=s1|Y7|YP|Yh|Jg,f3=s1|Y4|YZ|Yf|Jh;_BF(4)_P2(0x965f5117,0xd30c44d0)}}}}if(A){{u32 s0=e|Ze|Zp|WF;_BK(1)f0=s0|ZI|J0|JL|Jl,f1=s0|ZR|YS|JI|D5;_BF(2)_P1(0x890b5f1f)}}}}else if(E){{u32 s0=Zp|WB|Wm;_BK(1)f0=s0|YG|Yi|Jg,f1=s0|Y2|YH|Jh;_BF(2)_P1(0x938f7499)}}}}}if(!t){if(!B){{u32 s0=pU|d|h|Zr|WN,s1=d|qU|M|Zv|WO,s2=M|Zp|WN|JM,s3=h|Zt|WO|Jk,s4=d|PU|O|Zp|WS;_BK(5)f0=s0|ZQ|YP|WI|Wt,f1=s0|C|ZU|YZ|WP|Wd,f2=s1|ZU|Y2|Yk|Jy,f3=s1|C|ZQ|Y3|Yr|DA,f4=s4|m|Y3|YC|YY,f5=s4|n|YF|W4|D1,f6=s2|vK|ZQ|Yb|Wq|Jo,f7=s3|ZU|YP|Yi|W8;_BF(8)_P3(0x13647b47,0xd54641ef,0x11976665)K1(6,0x23635dd8)K1(7,0xe5416770)}}}}if(!A){{u32 s0=d|qU|k|Zp|Wv,s1=k|Zv|Ws|JM,s2=d|QU|L|Zv|WF,s3=e|Zt|WB|JV;_BK(4)f0=s0|Z4|YX|J2|JZ,f1=s0|C|Z6|Ww|J1|Jj,f2=s2|ZI|Yr|WR|DF,f3=s2|C|ZR|Yk|Wp|D0,f4=s3|ZQ|J0|Jh|D5,f5=s3|ZU|YS|Jg|Jl,f6=s1|Z4|YO|W0|Jj;_BF(7)_P3(0x5db36506,0xd8b259aa,0x1af14d95)K1(6,0xab967931)}}}}if(!D){{u32 s0=pU|Zr|JG|DP,s1=qC|UB|RA|RD|Zd|Zt,s2=h|N|Zf|Zv|J7,s3=O|T|Zf|Zr|WF,s4=M|X|Zg|Zp|JG;_BK(5)f0=s1|QD|Zz|YH|WI,f1=s1|PD|QA|YG|WP,f2=s2|YO|YZ|Ym|Wj,f3=s2|Y6|YP|Yt|JH,f4=s3|b|m|YT|WD|Jq,f5=s3|a|n|YV|WH|Wp,f6=s4|a|Z2|WU|Jq|Jy,f7=s4|b|Z3|Wp|Wr|DA,f8=s0|C|Yx|WQ|WR;_BF(9)_P4(0x5c657abb,0x4ea27852,0xc95059dc,0x9a474013)K1(8,0x8db44399)}}}}if(!E){{u32 s0=Ze|Zt|WS,s1=M|N|Zd|Zr|WF;_BK(2)f0=s0|Yi|WG|JI,f1=s0|Y2|WC|JL,f2=s1|uK|Ya|Yr|J0|J5,f3=s1|vK|YQ|YS|Yk|Wq;_BF(4)_P2(0x756613,0xd4905e52)}}}}if(A){{u32 s0=O|Zg|Zv|WE,s1=L|Ze|Zp|JA;_BK(2)f0=s0|n|YC|W4|Wx,f1=s0|m|YF|YX|YY,f2=s1|ZU|YO|Yk|DF,f3=s1|ZQ|Y6|Yr|D0;_BF(4)_P2(0x980250b7,0xd3773d0)}}}}else if(D){{u32 s0=Zr|WE|D6;_BK(1)f0=s0|YR|W7|Ww,f1=s0|C|YX|Yz|W0;_BF(2)_P1(0x89e050c1)}}}}}if(I){{u32 s0=YJ|WF|Jx;_BK(1)f0=s0|ZB|YD|YG|J0,f1=s0|ZA|YE|YH|YS;_BF(2)_P1(0x5bd15fbc)}}}}else if(F){{u32 s0=Yn|JV|Ju;_BK(1)f0=s0|ZF|YD|Yx|DE,f1=s0|ZC|YE|Yv|Wo;_BF(2)_P1(0xcdfb68b8)}}}}else if(y){{u32 s0=G|Zt|Yo|WO;_BK(1)f0=s0|YO|YU|Yk|Jv,f1=s0|Y6|YN|Yr|Jt;_BF(2)_P1(0x193d609d)}}}}else if(t){{u32 s0=pU|Zt|W1|JG,s1=S|Zv|WN|JP,s2=X|Zr|Yn|WO,s3=N|Zp|Wg|Ws;_BK(4)f0=s0|ZU|Yk|WR|Jt,f1=s0|C|ZQ|Yr|Wp|Jv,f2=s1|pK|QL|Zi|YH|JN,f3=s1|qK|PL|Zj|YG|Wd,f4=s2|a|Z2|Yp|WU|Jt,f5=s2|b|Z3|Y3|Wr|Jv,f6=s3|qK|ZD|Y7|Ya|Yr,f7=s3|pK|ZE|Y4|YQ|Yk;_BF(8)_P4(0x854543a2,0xc6678f6,0xca44425e,0x84935c1f)}}}{u32 s0=A|Zr|WS|JM;_BK(1)f0=s0|qK|YF|Yb|Yp;_BF(1)K1(0,0x2f70433d)}}}}}if(uF){{u32 s0=t|Wv|JP|DG,s1=F|c|Zw|WE|Wg,s2=I|PR|Zd|Zu|JA,s3=B|F|Zw|WO|JQ;_BK(4)f0=s0|ZF|Yz|JN|JR,f1=s0|ZC|YR|Wd|JO,f2=s1|Z2|Yl|J3|JN,f3=s1|Z3|Ys|Wd|Wl,f4=s2|ZR|ZT|Y7|JY,f5=s2|ZI|ZS|Y4|Js,f6=s3|ZS|ZU|Y7|WK,f7=s3|ZQ|ZT|Y4|WJ;_BF(8)_P4(0xe33e044,0x3aaf360,0xd6c4d6c4,0x453ec44e)}}}{u32 s0=I|T|Zw|YJ|WS,s1=I|i|Zm|WF|JF,s2=I|PU|Zs|W1|WF;_BK(3)f0=s0|ZZ|YG|Yp|Wn,f1=s0|Za|Y3|YH|J8,f2=s1|Y9|Yc|WZ|JT,f3=s1|YA|W5|WR|We,f4=s2|ZQ|ZS|WJ|Wp,f5=s2|C|ZT|ZU|WK|WR;_BF(6)_P3(0xdb86c307,0x12a3fcc8,0x341fcbe)}}}}else if(vF){{u32 s0=pU|F|Zw|W1|Wm,s1=F|X|Zm|W3|JF,s2=F|N|Zu|YJ|WE,s3=I|G|Zw|W3|Wh;_BK(4)f0=s0|Y6|Wl|DH,f1=s0|C|Z7|ZU|Y4|J3,f2=s1|Z8|Yg|Wx|JY,f3=s1|Z9|YX|Ye|Js,f4=s2|Z7|ZD|Za|Ym|Jo,f5=s2|Z5|ZE|ZZ|Yt|Wt,f6=s3|Z5|Yh|WK|JN,f7=s3|Z7|Yf|WJ|Wd;_BF(8)_P4(0x3de568b,0x10cf4bdf,0x5e18559e,0xc3b6691c)}}}{u32 s0=F|S|Zs|Wz|JA,s1=t|Yn|J7|DD,s2=y|YJ|WL|D4,s3=QJ|Zw|Wg|JU,s4=F|A|Zm|JM|JU;_BK(5)f0=s0|ZZ|YO|WH|DB,f1=s0|Za|Y6|WD|Jz,f2=s1|Yi|Yw|W7,f3=s1|Y2|Yy|W0,f4=s2|Yp|W5|W8,f5=s2|Y3|Yc|WQ,f6=s3|ZA|YA|WH|DE,f7=s3|ZB|Y9|WD|Wo,f8=s4|J0|JX|Jd;_BF(9)_P4(0xd6ed7177,0x4b607d91,0xdd4a4a95,0x86ee733a)K1(8,0xa9eb5614)}}}}}if(!vE){if(!uF){if(!I){if(!B){{u32 s0=WB|Wm|DW,s1=j|Zv|WS|Jk;_BK(2)f0=s0|ZI|ZT|Y7|WJ,f1=s0|ZR|ZS|Y4|WK,f2=s1|ZH|ZS|ZU|Y7|WW;_BF(3)_P1(0x90c097e3)K1(2,0x655684c4)}}}}if(!A){{u32 s0=j|Zp|WV|JG,s1=d|PU|Wv|Jx;_BK(2)f0=s0|ZS|YF|Wo|J4,f1=s0|C|ZT|YC|YS|WW,f2=s1|ZT|ZZ|W9|Wd,f3=s1|C|ZS|Za|WA|Wt;_BF(4)_P2(0xcf63845b,0x1c8584bf)}}}}if(!D){{u32 s0=i|Ze|Wv|DL,s1=vG|UH|T|Zg|WO,s2=j|N|Zf|Zt|Ws,s3=c|Ze|WF|DW;_BK(4)f0=s0|YA|W5|WZ|Jo,f1=s0|Y9|Yc|We|Wt,f2=s1|Za|YT|Yi|WG,f3=s1|ZZ|Y2|YV|WC,f4=s2|ZL|ZT|Ym|Yp|WW,f5=s2|ZH|ZS|Y3|Yt|J4,f6=s3|Z2|Ys|JT|JY,f7=s3|Z3|Yl|WR|Js;_BF(8)_P4(0xd6784c9,0x9852a7ae,0xceb59be6,0x8a44bc65)}}}}if(!E){{u32 s0=j|S|Zf|Zr|WN,s1=j|X|Ze|Zv|WO;_BK(2)f0=s0|Yz|Wa|J4|D8,f1=s0|YR|WW|Wf|Ww,f2=s1|Z8|ZE|Y7|WU|J4,f3=s1|Z9|ZD|Y4|WW|Wr;_BF(4)_P2(0x4640bf0f,0x806285a7)}}}}if(B){{u32 s0=vG|VH|Zg|Wm;_BK(1)f0=s0|ZS|Za|YO|W9,f1=s0|ZT|ZZ|Y6|WA;_BF(2)_P1(0x9510b26d)}}}}}if(!F){{u32 s0=i|Yo|WE|DI,s1=A|WE|Ju|D6,s2=T|JA|JP|DW,s3=j|G|Zp|WO|Wz;_BK(4)f0=s0|YA|Yw|JD|JN,f1=s0|Y9|Yy|Wd|Wu,f2=s1|ZQ|ZT|Wt|JJ,f3=s1|C|ZS|ZU|Wd|Wk,f4=s2|Za|Yp|Yz|J8,f5=s2|ZZ|Y3|YR|Wn,f6=s3|ZD|ZS|Yh|Yi|WX,f7=s3|ZE|ZT|Y2|Yf|WT;_BF(8)_P4(0x9b4db3cd,0x8aafb3bb,0xe7890aa,0x531ba764)}}}{u32 s0=qH|PR|VG|Ze|WS,s1=B|vG|UH|WS|Wi,s2=vG|UH|c|Yo|JV;_BK(3)f0=s0|ZQ|ZS|Y7|Js,f1=s0|ZT|ZU|Y4|JY,f2=s1|ZT|Zb|YF|YO,f3=s1|ZS|Zc|Y6|YC,f4=s2|ZZ|Ys|Jq|D3,f5=s2|Za|Yl|Wp|D2;_BF(6)_P3(0x33a8569,0x6eaa0e7,0x1c6e8b61)}}}}if(!y){if(!B){{u32 s0=e|Zv|WV|JU,s1=k|Zr|WN|Wi,s2=x|Zt|WS|D6;_BK(3)f0=s0|ZQ|Wo|Jh|D5,f1=s0|C|ZU|YS|Jg|Jl,f2=s1|Z4|J2|JZ|D8,f3=s1|Z6|Ww|J1|Jj,f4=s2|Z6|Y3|JB|Jh,f5=s2|Z4|JE|Jg|D1;_BF(6)_P3(0xc2fa977f,0x85b8bfec,0x279a736)}}}}if(!A){{u32 s0=h|Zp|Wv|JQ,s1=M|Zt|Wi|Ws,s2=e|Zp|Wm|Jk;_BK(3)f0=s0|ZQ|YP|WI|JN,f1=s0|ZU|YZ|WP|Wd,f2=s1|ZU|Yk|Yp|Jy,f3=s1|ZQ|Y3|Yr|DA,f4=s2|ZI|Y7|J1|D5;_BF(5)_P2(0xcb6fa1ad,0xd4d9b05)K1(4,0x68cf97e0)}}}}if(!D){{u32 s0=qU|US|Zv|J7,s1=M|c|Zf|Zt|W3,s2=e|X|Ze|Zp|JA,s3=L|G|Zd|Zv|WF;_BK(4)f0=s0|Y3|WG|JI,f1=s0|WC|JL|D1,f2=s1|b|Z2|Yl|D8|DM,f3=s1|a|Z3|Ys|Ww|DO,f4=s2|QO|UN|Z3|Y7|Jh,f5=s2|PO|VN|Z2|Y4|Jg,f6=s3|Yh|W2|Jq|DF,f7=s3|Yb|Yf|Wp|D0;_BF(8)_P4(0xd87ebcf9,0x4bd9ac2b,0x8dfb9683,0xdabe988f)}}}}if(!E){{u32 s0=e|N|Zf|Zr|Wc,s1=O|G|Zg|Zp|WS,s2=RI|Ze|JV|DI,s3=US|Zp|Y5|WF;_BK(4)f0=s0|YQ|Yp|Je|Jl,f1=s0|Y3|Ya|Jf|D5,f2=s1|m|ZD|Yh|Yi|Yq,f3=s1|n|ZE|Y2|Yf|Yj,f4=s2|ZB|WC|JO|JT,f5=s2|ZA|WG|WR|JR,f6=s3|Yv|W8|JT;_BF(7)_P3(0xc32c88c2,0x139ba740,0x87ddaf41)K1(6,0x724bbc66)}}}}if(A){{u32 s0=x|Ze|Zr|WE;_BK(1)f0=s0|Z4|WI|Wx|JB,f1=s0|Z6|YX|WP|JE;_BF(2)_P1(0x8bec91e4)}}}}}if(!t){if(!B){{u32 s0=d|qU|O|Zp|WN,s1=L|Zv|WV|Ws,s2=d|L|Zp|Y1|Wv,s3=O|Zv|WO|JM,s4=d|QU|h|Zr|WS;_BK(5)f0=s0|m|Yq|WA|Ww,f1=s0|n|C|YX|Yj|W9,f2=s1|ZR|Y4|W2|D0,f3=s1|C|ZI|Y6|Yb|DF,f4=s4|ZI|Y6|YP|JL,f5=s4|C|ZR|Y4|YZ|JI,f6=s2|UM|ZA|ZI|Yr|D8,f7=s3|m|ZH|ZU|Y7|YY;_BF(8)_P3(0xd3f398d7,0x46c6bbb0,0xd10085f5)K1(6,0xb0e3a787)K1(7,0x25d684e0)}}}}if(!A){{u32 s0=x|Zv|WB|Wv,s1=d|PU|k|Zp|J7,s2=M|Zv|JG|JK;_BK(3)f0=s0|Z6|W0|Wx|Jc,f1=s0|Z4|YX|W7|Jn,f2=s1|Z4|Y2|J9|JH,f3=s1|C|Z6|Y3|Wj|J6,f4=s2|ZQ|YS|Yb|DA,f5=s2|C|ZU|W2|Wo|Jy;_BF(6)_P3(0x1816836e,0x9fd79bb4,0x4b32a3f5)}}}}if(!D){{u32 s0=e|G|Zd|Zv|JA,s1=O|N|Ze|Zt|J7,s2=O|S|Zd|Zr|JG,s3=L|X|Ze|Zp|WF;_BK(4)f0=s0|YN|Yi|JL|D5,f1=s0|Y2|YU|JI|Jl,f2=s1|Yj|Ym|Yp|DQ,f3=s1|Y3|Yq|Yt|DS,f4=s2|PL|m|Zh|Yc|DE,f5=s2|QL|n|Zk|W5|Wo,f6=s3|a|Z8|Wr|D0|DE,f7=s3|b|Z9|WU|Wo|DF;_BF(8)_P4(0x5e82b440,0x8e359bc2,0x5ad0a383,0x9c7ba4c)}}}}if(!E){{u32 s0=vS|UU|Zt|WN,s1=uS|PU|C|Zr|WO,s2=O|X|Zf|Zv|WS,s3=M|T|Zg|Zt|J7;_BK(4)f0=s0|Yv|WP|Wx,f1=s0|YX|Yx|WI,f2=s2|b|n|Z8|ZE|Y7|Yg,f3=s2|a|m|Z9|ZD|Y4|Ye,f4=s3|a|uK|QM|UL|Y7|YG,f5=s3|b|vK|PM|VL|Y4|YH,f6=s1|C|Y4|YG|W8;_BF(7)_P3(0xc21198a1,0xc0e28583,0x93f59c4c)K1(6,0x13c0a183)}}}{u32 s0=RI|Zg|WF|DL,s1=L|N|Zf|Zr|JG;_BK(2)f0=s0|ZF|YR|JO|Jq,f1=s0|ZC|Yz|Wp|JR,f2=s1|VM|ZB|Yb|Ym|JT,f3=s1|UM|ZA|Yt|W2|WR;_BF(4)_P2(0x11f79845,0x4710a40d)}}}}if(B){{u32 s0=k|Zg|Zv|W3;_BK(1)f0=s0|Z6|W8|J9|D8,f1=s0|Z4|WQ|Ww|J6;_BF(2)_P1(0x1642ad66)}}}}else if(A){{u32 s0=h|Zd|Zt|WE,s1=M|Zg|Zp|Wc;_BK(2)f0=s0|ZI|YZ|W0|JN,f1=s0|ZR|YP|W7|Wd,f2=s1|ZR|Yp|W2|DA,f3=s1|ZI|Y3|Yb|Jy;_BF(4)_P2(0x5895b327,0x9eb7898f)}}}}else if(D){{u32 s0=Zr|WL|WV;_BK(1)f0=s0|Y3|YG|Jg,f1=s0|YH|Jh|D1;_BF(2)_P1(0x4b84ae73)}}}}else if(E){{u32 s0=Zt|JV|Jk;_BK(1)f0=s0|YR|J2|JT;_BF(1)K1(0,0xe1b1aeec)}}}}}if(I){{u32 s0=j|Zp|Yn|WS;_BK(1)f0=s0|uM|VI|ZB|YO|Yv,f1=s0|vM|UI|ZA|Y6|Yx;_BF(2)_P1(0x4a53a1ea)}}}}else if(y){{u32 s0=c|Zv|Wh|Wm,s1=A|Zv|WF|JC;_BK(2)f0=s0|b|Z9|YO|Yl|Jt,f1=s0|a|Z8|Y6|Ys|Jv,f2=s1|ZU|Yk|Jq|Jt,f3=s1|ZQ|Yr|Wp|Jv;_BF(4)_P2(0x47cab2ce,0x5d4e9948)}}}}else if(t){{u32 s0=T|Zv|Yo|Wv,s1=i|Zp|WO|JP,s2=A|d|PU|Zt|WO,s3=QR|Zf|Zr|JV;_BK(4)f0=s0|pK|a|WC|Wx|J8,f1=s0|qK|b|YX|WG|Wn,f2=s1|Zh|YO|Yc|We,f3=s1|Zk|Y6|W5|WZ,f4=s2|ZQ|Y4|Yb|Jv,f5=s2|C|ZU|Y6|W2|Jt,f6=s3|ZR|W2|Jq|Jv,f7=s3|ZI|Yb|Wp|Jt;_BF(8)_P4(0x9fe682a9,0xad3a1ce,0x1b31a1b8,0xceb48bc2)}}}}}if(!vF){if(!I){{u32 s0=B|d|qU|WO|DW,s1=Y1|W1|WN|DI,s2=B|j|Zp|W3|JC,s3=j|c|Zp|Ws|JF,s4=S|WS|Wg|Ju;_BK(5)f0=s0|Y6|J3|Jr,f1=s0|C|Y4|Wl|Jd,f2=s2|Z5|W9|WX|Wx,f3=s2|Z7|YX|WA|WT,f4=s3|Yi|WT|Wb|D2,f5=s3|Y2|WX|Wy|D3,f6=s4|Za|YO|Yw|Jz,f7=s4|ZZ|Y6|Yy|DB,f8=s1|Z7|ZZ|YC|Wx;_BF(9)_P4(0xd6200526,0xd5930a36,0x93073d18,0x31322da)K1(8,0x20051911)}}}{u32 s0=X|Yo|JG|DI,s1=qH|VG|N|WF|Wz,s2=vG|UH|G|YJ|JU;_BK(3)f0=s0|Z8|Ye|J0|J3,f1=s0|Z9|YS|Yg|Wl,f2=s1|Z5|ZE|Zc|Ym|Jq,f3=s1|Z7|ZD|Zb|Yt|Wp,f4=s2|Z7|ZE|Za|Yf|Jq,f5=s2|Z5|ZD|ZZ|Yh|Wp;_BF(6)_P3(0x992104da,0xd7f61a9b,0xdc72111d)}}}}if(!F){if(!B){{u32 s0=vG|UH|WV|JA,s1=d|Y1|W3|DL;_BK(2)f0=s0|Z7|Zb|Y4|YC,f1=s0|C|Z5|Zc|Y6|YF,f2=s1|JJ|Jr|D8;_BF(3)_P1(0x400a3222)K1(2,0xb62f2e15)}}}}if(!A){{u32 s0=j|Zr|WL|JK;_BK(1)f0=s0|Z5|Y3|YF|WW,f1=s0|Z7|YC|J4|D1;_BF(2)_P1(0xcffc2e6e)}}}}if(!D){{u32 s0=j|i|Zd|Zv|WL,s1=G|Zf|JG|DW,s2=X|Ze|JU|DL;_BK(3)f0=s0|vM|UI|Yi|Yz|We,f1=s0|uM|VI|Y2|YR|WZ,f2=s1|Z7|Yh|Wk|JT,f3=s1|Z5|Yf|WR|JJ,f4=s2|Z9|ZD|Zb|Ye|DE,f5=s2|Z8|ZE|Zc|Yg|Wo;_BF(6)_P3(0xde1e2e18,0x4a582619,0xf0b33de)}}}}if(!E){{u32 s0=S|Zg|Wm|Jx,s1=vG|VH|N|Zf|JV,s2=j|T|Zg|Zp|JU;_BK(3)f0=s0|Za|Y7|W5|Wf,f1=s0|ZZ|Y4|Yc|Wa,f2=s1|Z5|Yt|Wl|JT,f3=s1|Z7|Ym|WR|J3,f4=s2|YV|W6|WX|Jq,f5=s2|YT|Yd|WT|Wp;_BF(6)_P3(0x953915de,0x41dc2d9f,0x173b11d7)}}}}if(B){{u32 s0=j|Zf|Zt|WN;_BK(1)f0=s0|Z7|YF|Wx|J4,f1=s0|Z5|YC|YX|WW;_BF(2)_P1(0x466918bc)}}}}}if(!y){if(!B){{u32 s0=qU|h|RD|Zp|WY,s1=d|k|Zt|Y1|Wm,s2=M|Zr|JV|Jk;_BK(3)f0=s0|ZI|W0|Wp|DC,f1=s0|C|ZR|W7|WR|Jp,f2=s1|ZN|YO|JI|JZ,f3=s2|uK|ZI|Yq|J5|Jq;_BF(4)_P1(0xd19f2fc0)K1(2,0x357d311e)K1(3,0xe198095f)}}}}if(!A){{u32 s0=M|Zt|WL|WV,s1=pU|k|RD|Zr|WM,s2=d|PU|L|Zt|W3,s3=e|Zv|WN|JC;_BK(4)f0=s0|ZQ|Y2|YY|DO,f1=s0|C|ZU|Y3|W4|DM,f2=s1|ZN|YS|W8|J9,f3=s1|C|ZJ|WQ|Wo|J6,f4=s2|ZQ|W4|Wd|D0,f5=s2|C|ZU|YY|Wt|DF,f6=s3|ZI|YM|Wx|JL,f7=s3|ZR|YW|YX|JI;_BF(8)_P4(0x4bad09c0,0x9f483181,0x1a490d2d,0xd80a1912)}}}{u32 s0=O|Zr|Wc|D6,s1=d|h|Zv|Y5|WL;_BK(2)f0=s0|m|Y3|YF|Yk,f1=s0|n|YC|Yr|D1,f2=s1|ZQ|Yi|Wj|DC;_BF(3)_P1(0x8f7c2e4a)K1(2,0x7baa2f5f)}}}}if(!D){{u32 s0=Zg|Zv|Wc,s1=qU|Zp|WE|DP,s2=O|T|Ze|Zp|W3,s3=M|X|Zd|Zr|WE;_BK(4)f0=s0|Yi|W0|WH,f1=s0|Y2|W7|WD,f2=s2|b|n|YG|YV|Jo,f3=s2|a|m|YH|YT|Wt,f4=s3|a|Z8|Yg|Jo|DA,f5=s3|b|Z9|Ye|Wt|Jy,f6=s1|C|W6|Wd|J1;_BF(7)_P3(0x9e9e2e3c,0xbab0d5b,0x58bc1494)K1(6,0x4f4f171e)}}}}if(!E){{u32 s0=UC|RD|Zf|Zv|Zy,s1=M|N|Zg|Zp|W3,s2=h|N|Zd|Zt|JA;_BK(3)f0=s0|QD|Zz|Yc|Jg,f1=s0|PD|QA|W5|Jh,f2=s1|vK|Ym|W4|Wq|Wx,f3=s1|uK|YX|YY|Yt|J5,f4=s2|YO|Yt|W8|Jp,f5=s2|Y6|Ym|WQ|DC;_BF(6)_P3(0xc28e3294,0x166b0ad5,0xd049307d)}}}}if(B){{u32 s0=L|Zg|Zr|J7;_BK(1)f0=s0|ZQ|YO|YY|DR,f1=s0|ZU|Y6|W4|DT;_BF(2)_P1(0x93dc3bff)}}}}else if(A){{u32 s0=O|Zd|Zt|JG;_BK(1)f0=s0|m|Yr|WA|J0,f1=s0|n|YS|Yk|W9;_BF(2)_P1(0x5af90430)}}}}else if(D){{u32 s0=Zp|JG|JK;_BK(1)f0=s0|Yw|WP|Wo,f1=s0|C|YS|Yy|WI;_BF(2)_P1(0x4b1b0446)}}}}}if(!t){if(!B){{u32 s0=x|Zv|JV|DJ,s1=L|Zv|WL|Wi,s2=e|Zt|J7|JK;_BK(3)f0=s0|ZJ|WI|Wo|JB,f1=s0|C|ZN|YS|WP|JE,f2=s1|ZI|YO|Yj|DT,f3=s1|ZR|Y6|Yq|DR,f4=s2|ZQ|Y3|YM|WI,f5=s2|ZU|YW|WP|D1;_BF(6)_P3(0x2e60d03,0x262975,0xc2653d4a)}}}}if(!A){{u32 s0=x|Zp|WL|JM,s1=O|Zp|JQ|JU;_BK(2)f0=s1|n|YC|Yb|J0,f1=s1|m|YF|YS|W2,f2=s0|ZJ|Y7|Jc|Jf;_BF(3)_P1(0xc90316ba)K1(2,0xa8d30d9c)}}}}if(!D){{u32 s0=M|G|Ze|Zt|WE,s1=PH|VG|Ze|Ws,s2=h|G|Zf|Zp|Wc,s3=L|c|Zg|Zv|JG,s4=QU|US|Zt|JU;_BK(5)f0=s0|YY|Yh|Jy|D8,f1=s0|Yf|W4|Ww|DA,f2=s1|Yd|Yp|WQ,f3=s1|Y3|W6|W8,f4=s2|Y7|Yf|WI|DC,f5=s2|Y4|Yh|WP|Jp,f6=s3|b|Z2|Wy|Jq|DT,f7=s3|a|Z3|Wb|Wp|DR,f8=s4|Yd|W7|Wo,f9=s4|C|YS|W0|W6;_BF(10)_P5(0x8bc53657,0x8b41938,0x4de70cff,0x1aa202f3,0xd8e116cc)}}}}if(!E){{u32 s0=k|G|Ze|Zr|JA,s1=O|c|Zd|Zp|J7;_BK(2)f0=s0|PQ|UP|ZN|Yp|J2,f1=s0|QQ|VP|ZJ|Y3|J1,f2=s1|a|n|Yi|Yl|D2,f3=s1|b|m|Y2|Ys|D3;_BF(4)_P2(0x33012be,0xd3873d3c)}}}}if(A){{u32 s0=e|Zf|Zr|W3;_BK(1)f0=s0|ZQ|YW|Wx|Jh,f1=s0|ZU|YM|YX|Jg;_BF(2)_P1(0x4bf00b98)}}}}else if(D){{u32 s0=Zr|Wi|Ws;_BK(1)f0=s0|Yi|W5|WI,f1=s0|Y2|Yc|WP;_BF(2)_P1(0xd643cb6)}}}}}if(I){{u32 s0=WN|JP|DW;_BK(1)f0=s0|ZC|Y9|W6|D8,f1=s0|ZF|YA|Yd|Ww;_BF(2)_P1(0xf003c3f)}}}}else if(F){{u32 s0=vG|UH|Yo|W3;_BK(1)f0=s0|ZA|Y9|WD|Wx,f1=s0|ZB|YA|YX|WH;_BF(2)_P1(0x992a0b3b)}}}}else if(y){{u32 s0=qU|Zv|W1|WE,s1=B|d|Zp|Y1|Wc,s2=X|Zp|WL|Wz,s3=N|Zr|Yo|Wm;_BK(4)f0=s0|ZR|YY|Wd|Jv,f1=s0|C|ZI|W4|Wt|Jt,f2=s2|pK|a|Z3|ZL|Yg|Yp,f3=s2|qK|b|Z2|ZH|Y3|Ye,f4=s3|qK|ZE|Y7|YQ|W4,f5=s3|pK|ZD|Y4|YY|Ya,f6=s1|qK|YC|Yp|Yq;_BF(7)_P3(0x47be1725,0x54af0a71,0x1a781430)K1(6,0xb19b0b12)}}}{u32 s0=S|Zt|Yn|JV;_BK(1)f0=s0|qK|PL|Zk|WH|JT,f1=s0|pK|QL|Zh|WD|WR;_BF(2)_P1(0xce9d2c71)}}}}else if(t){{u32 s0=G|Zv|WL|Wg;_BK(1)f0=s0|qK|ZH|YN|YO|YY,f1=s0|pK|ZL|Y6|YU|W4;_BF(2)_P1(0x87d628b2)}}}}}if(uF){{u32 s0=F|i|Zu|W3|Wz,s1=F|QU|Zw|W1|W3,s2=F|T|Zs|Wc|Wh,s3=F|QR|Zf|Zm|J7,s4=I|A|Zs|WL|JC;_BK(5)f0=s0|YD|WG|We|JN,f1=s0|YE|WC|WZ|Wd,f2=s1|Wt|Jd|Js,f3=s1|C|Wd|JY|Jr,f4=s2|ZZ|Yp|W5|J8,f5=s2|Za|Y3|Yc|Wn,f6=s3|Z7|ZI|Y7|JJ,f7=s3|Z5|ZR|Y4|Wk,f8=s4|Y7|Wl|DH,f9=s4|Z7|ZU|Y4|J3;_BF(10)_P5(0xd058a84f,0xc1baa839,0x456d8b28,0x482f9eeb,0xdbd58c61)}}}{u32 s0=y|RI|Zu|Yn|JU,s1=I|c|Zs|Wh|JG;_BK(2)f0=s0|ZC|Yy|JT|Jb,f1=s0|ZF|Yw|WR|JS,f2=s1|Z8|Wb|Wk|JT,f3=s1|Z9|WR|Wy|JJ;_BF(4)_P2(0xccc8b4c3,0xc151a7e7)}}}}else if(vF){{u32 s0=I|pU|A|d|Zs|Ws,s1=PJ|Zs|Wh|Wv,s2=I|A|Zu|Wv|Jk,s3=y|Wz|JA|D9,s4=t|WO|Wh|D7;_BK(5)f0=s0|ZS|ZU|Y6|WK,f1=s0|C|ZQ|ZT|Y4|WJ,f2=s1|ZB|YE|YH|D8,f3=s1|ZA|YD|YG|Ww,f4=s3|Yi|Yx|JL,f5=s3|Y2|Yv|JI,f6=s4|YG|Yp|Wj,f7=s4|Y3|YH|JH,f8=s2|ZD|ZQ|ZS|Za|Wx;_BF(9)_P4(0x9d351ea4,0x441527bd,0xd58b35be,0x43a102ba)K1(8,0x6b100293)}}}{u32 s0=I|S|Zw|Yn|J7,s1=I|X|Zu|WF|Wz,s2=I|N|Zm|Yo|JG,s3=F|G|Zs|WF|Wg;_BK(4)f0=s0|ZZ|YO|WG|Jz,f1=s0|Za|Y6|WC|DB,f2=s1|Z2|WK|WU|J0,f3=s1|Z3|YS|WJ|Wr,f4=s2|ZT|Ya|JX|Jq,f5=s2|ZS|YQ|Wp|JW,f6=s3|ZS|YU|JT|JY,f7=s3|ZT|YN|WR|Js;_BF(8)_P4(0x48063958,0xd2341f58,0x9ce30119,0x14d3d9b)}}}}}if(pE){if(!uF){if(!I){{u32 s0=i|ZX|Yn|DL,s1=d|QU|Jw|Jx,s2=j|S|ZM|Zr|Wg;_BK(3)f0=s0|Zn|Y9|WH|WZ,f1=s0|ZP|YA|WD|We,f2=s1|ZK|ZR|ZS|WJ,f3=s1|ZI|ZT|YK|WK,f4=s2|Zo|Yx|WT|Jz,f5=s2|ZW|Yv|WX|DB;_BF(6)_P3(0xcea38424,0xdf418452,0x8584bfe2)}}}}if(!F){{u32 s0=i|ZG|YJ|DI,s1=A|ZG|JK|Ju;_BK(2)f0=s0|Zl|Y9|Yd|JD,f1=s0|ZK|YA|W6|Wu,f2=s1|ZI|ZP|ZS|JX,f3=s1|ZR|ZT|Y8|JW;_BF(4)_P2(0x5889b320,0x496bb356)}}}}if(!y){{u32 s0=M|c|ZO|Zt|JP,s1=h|Zp|Wi|Jw,s2=B|k|ZM|Zr|JQ,s3=QR|x|ZG|Zf|Zr;_BK(4)f0=s0|a|uK|Z8|Zo|Ys|J5,f1=s0|b|vK|Z9|ZW|Yl|Wq,f2=s1|ZI|Zl|YZ|Wj,f3=s1|ZK|ZR|YP|JH,f4=s2|Z6|Zo|J9|JI,f5=s2|Z4|ZW|J6|JL,f6=s3|Z6|Zq|Wj|Jc,f7=s3|Z4|ZY|JH|Jn;_BF(8)_P4(0x881dacc6,0x8aba140,0x467cbf01,0x48289109)}}}}if(!t){{u32 s0=B|pU|O|Zp|Ja,s1=E|vS|VU|ZM|Zt,s2=B|d|L|ZX|Zp|Y5,s3=QR|h|ZG|Zg|Zt,s4=PR|k|ZO|Zd|Zv;_BK(5)f0=s0|ZI|ZW|Yj|DQ,f1=s0|ZR|YB|Yq|DS,f2=s1|Zq|YR|JH,f3=s1|ZY|Yz|Wj,f4=s3|ZQ|Zl|YP|Jf,f5=s3|ZK|ZU|YZ|Je,f6=s4|Z4|Zo|JZ|Jg,f7=s4|Z6|ZW|Jh|Jj,f8=s2|ZQ|Zo|Yk|DT;_BF(9)_P4(0x1037983a,0x1d5984c,0x9b51b3ca,0xd586ad8b)K1(8,0x7327a76a)}}}{u32 s0=x|Zv|JC|Jw;_BK(1)f0=s0|Z4|Zq|JB|Jf,f1=s0|Z6|ZY|JE|Je;_BF(2)_P1(0xdbd28383)}}}}if(t){{u32 s0=T|ZX|Zv|YJ;_BK(1)f0=s0|pK|b|Zq|YH|YV,f1=s0|qK|a|ZY|YG|YT;_BF(2)_P1(0x5c228244)}}}}}if(!vF){if(!I){{u32 s0=ZM|Y5|W1|DI,s1=B|j|ZO|Zp|WB;_BK(2)f0=s1|ZH|Zq|WW|Jr,f1=s1|ZL|ZY|J4|Jd,f2=s0|Zq|WJ|DH;_BF(3)_P1(0x16570adb)K1(2,0xe3c119fc)}}}}if(!F){{u32 s0=B|Y5|WY|DL,s1=PR|j|ZM|Ze|Zt;_BK(2)f0=s1|Z5|ZL|ZU|Zq|WT,f1=s1|Z7|ZH|ZQ|ZY|WX,f2=s0|Z5|ZU|Zo|JX;_BF(3)_P1(0x85ad1851)K1(2,0x75eb2ef8)}}}}if(!y){{u32 s0=pU|D|ZG|Zp|DP,s1=pC|UB|RA|Zv|YJ,s2=rD|Zv|Wg|Wm,s3=O|T|ZO|Zp|Yn;_BK(4)f0=s1|qD|Y0|W5|Jf,f1=s1|pD|PA|Yc|Je,f2=s2|UD|Z1|W8|WD,f3=s2|qA|VD|WH|WQ,f4=s3|a|n|Zn|WG|J8,f5=s3|b|m|ZP|WC|Wn,f6=s0|Y8|Yy|JL;_BF(7)_P3(0x5d5a2ed1,0x14a3279,0xc86f0db6)K1(6,0x8c8b17f3)}}}{u32 s0=M|X|ZG|Zr|Yo,s1=M|N|ZO|Zp|Wz,s2=A|QU|L|Zt|WY,s3=A|e|ZM|Zv|WB;_BK(4)f0=s0|uK|b|Z2|Zn|Ye|Wq,f1=s0|a|vK|Z3|ZP|Yg|J5,f2=s1|Zq|YY|Ya|DO,f3=s1|ZY|YQ|W4|DM,f4=s2|VM|ZC|ZI|ZK|YY,f5=s2|UM|ZF|ZR|YK|W4,f6=s3|ZQ|Zq|YW|J1,f7=s3|ZU|ZY|YM|J2;_BF(8)_P4(0x9b781479,0xd5af0a38,0xd98d0dc0,0x1bce19ff)}}}}if(!t){{u32 s0=M|G|ZG|Zt|Yn,s1=QR|e|ZO|Ze|Zr;_BK(2)f0=s0|vK|Zo|YU|W4|J5,f1=s0|uK|ZW|YN|YY|Wq,f2=s1|ZI|Zq|YM|WQ,f3=s1|ZR|ZY|YW|W8;_BF(4)_P2(0x480136ba,0x88340b75)}}}}if(I){{u32 s0=ZM|Yn|DW;_BK(1)f0=s0|ZC|Zo|YA|Yy,f1=s0|ZF|ZW|Y9|Yw;_BF(2)_P1(0xccc43cd2)}}}}else if(F){{u32 s0=vG|UH|ZO|YJ;_BK(1)f0=s0|ZA|Zq|YA|Yc,f1=s0|ZB|ZY|Y9|W5;_BF(2)_P1(0x5aee0bd6)}}}}else if(y){{u32 s0=pU|ZG|Zv|W1;_BK(1)f0=s0|qK|ZE|ZK|ZU|W4,f1=s0|pK|ZD|ZQ|YK|YY;_BF(2)_P1(0x847a17c8)}}}}}if(uF){{u32 s0=F|i|ZO|Zu|JF,s1=F|PU|ZO|Zw|W1;_BK(2)f0=s0|Zl|YE|YG|We,f1=s0|ZK|YD|YH|WZ,f2=s1|Z7|ZP|Zc|WA,f3=s1|Z5|Zb|Y8|W9;_BF(4)_P2(0x139ca8a2,0x27ea8d4)}}}}else if(vF){{u32 s0=PJ|ZX|Zs|Wg,s1=I|Zu|JM|Jw;_BK(2)f0=s0|ZB|Zo|YD|WC,f1=s0|ZA|ZW|YE|WG,f2=s1|ZI|ZT|Zq|Wl;_BF(3)_P1(0x87d12750)K1(2,0xa8d4027e)}}}}}else if(qE){if(!uF){if(!I){{u32 s0=c|ZM|Yo|Jx;_BK(1)f0=s0|Z3|Zn|Wb|Wk,f1=s0|Z2|ZP|Wy|JJ;_BF(2)_P1(0x1d51df0b)}}}}if(!F){{u32 s0=A|j|ZG|Zr|WV,s1=c|ZO|JP|Ju;_BK(2)f0=s0|ZH|ZW|WW|Jr,f1=s0|ZL|YB|J4|Jd,f2=s1|Z2|ZE|Za|Zl|Wb,f3=s1|Z3|ZD|ZK|ZZ|Wy;_BF(4)_P2(0xce5cd031,0x8b7be80f)}}}}if(!y){{u32 s0=vG|VH|RI|ZO|JF,s1=O|S|ZG|Zp|YJ,s2=A|M|ZG|Zt|JK,s3=L|X|ZO|Zr|JP;_BK(4)f0=s0|ZC|Zn|Yd|Jb,f1=s0|ZF|ZP|W6|JS,f2=s1|QL|n|Zi|Zo|YG,f3=s1|PL|m|ZW|Zj|YH,f4=s2|vK|ZQ|ZY|Yj|J5,f5=s2|uK|ZU|Yq|Yu|Wq,f6=s3|b|UM|Z8|ZF|Zo|Yg,f7=s3|a|VM|Z9|ZC|ZW|Ye;_BF(8)_P4(0x10c8cc2f,0x5beff7e9,0x4a0df79f,0x8f8ee26)}}}{u32 s0=L|N|ZG|Zp|Wh,s1=VR|ZM|Zv|Jk;_BK(2)f0=s0|Zl|Yj|Ym|DT,f1=s0|ZK|Yq|Yt|DR,f2=s1|Zl|Yd|Jg;_BF(3)_P1(0x462ff067)K1(2,0xe08efa86)}}}}if(!t){{u32 s0=qU|e|ZX|Zt|W1,s1=qH|VG|RI|ZM|Wg,s2=L|G|ZO|Zt|YJ,s3=E|US|ZO|Zr|Y5;_BK(4)f0=s0|ZQ|ZW|YW|J1,f1=s0|ZU|YB|YM|J2,f2=s1|ZA|Zl|WH|Jb,f3=s1|ZB|ZK|WD|JS,f4=s2|VM|ZC|Zn|Yh|Yq,f5=s2|UM|ZF|ZP|Yf|Yj,f6=s3|Zl|Yw|JI;_BF(7)_P3(0xc3c5c315,0x86e2fb2b,0xdb81cce5)K1(6,0x7374e80c)}}}}if(y){{u32 s0=QR|ZM|Zf|Zp;_BK(1)f0=s0|pK|ZD|ZR|Zn|Yq,f1=s0|qK|ZE|ZI|ZP|Yj;_BF(2)_P1(0xcf8bdfa8)}}}}else if(t){{u32 s0=A|ZO|Zt|JC;_BK(1)f0=s0|qK|ZE|ZU|Zn|W4,f1=s0|pK|ZD|ZP|ZQ|YY;_BF(2)_P1(0x5c71cd22)}}}}}if(!vF){if(!I){{u32 s0=G|ZG|Yn|Ju,s1=vG|VH|X|ZX|JP,s2=N|ZM|Wh|DL,s3=j|T|ZX|Zr|JF;_BK(4)f0=s0|ZE|ZS|ZZ|Zl|Yh,f1=s0|ZD|ZK|ZT|Za|Yf,f2=s1|Z9|Zo|WK|WU,f3=s1|Z8|ZW|WJ|Wr,f4=s2|ZT|Zl|Yt|JX,f5=s2|ZK|ZS|Ym|JW,f6=s3|Zn|Yz|WT|Wn,f7=s3|ZP|YR|WX|J8;_BF(8)_P4(0x4b677273,0xe3467b4,0x40e379f5,0x160445bd)}}}}if(!F){{u32 s0=qH|VG|X|ZG|Yo,s1=N|ZO|Wz|DI,s2=G|ZX|YJ|Jx;_BK(3)f0=s0|Z8|Zq|WU|JW,f1=s0|Z9|ZY|Wr|JX,f2=s1|ZT|Zn|Ym|WJ,f3=s1|ZP|ZS|Yt|WK,f4=s2|ZS|Zn|Yf|JY,f5=s2|ZP|ZT|Yh|Js;_BF(6)_P3(0x981e50b0,0xd6c94ef1,0xdd4d4577)}}}}if(!y){{u32 s0=pU|x|ZM|Zt|W1,s1=O|Zr|JQ|Jw,s2=L|c|ZG|Zt|Yo,s3=D|QU|US|ZX|Zv;_BK(4)f0=s0|Z4|ZW|JB|Jf,f1=s0|Z6|YB|JE|Je,f2=s1|ZI|Zq|Yj|DQ,f3=s1|ZR|ZY|Yq|DS,f4=s2|a|VM|Z2|ZB|Zn|Yl,f5=s2|b|UM|Z3|ZA|ZP|Ys,f6=s3|ZW|YR|JH,f7=s3|YB|Yz|Wj;_BF(8)_P4(0x3d95969,0xc83c42d0,0x1b9d5699,0xd9de42a6)}}}}if(!t){{u32 s0=B|qU|h|Zr|Ja,s1=pU|d|k|Zp|Jw,s2=VC|Zt|Zy|Wh,s3=rD|Zt|Yo|Ws;_BK(4)f0=s0|ZI|ZP|YZ|Wj,f1=s0|ZR|Y8|YP|JH,f2=s1|Z6|ZY|J9|JI,f3=s1|Z4|Yu|J6|JL,f4=s2|qD|Y0|YG|J2,f5=s2|pD|PA|YH|J1,f6=s3|UD|Z1|WC|Wj,f7=s3|qA|VD|WG|JH;_BF(8)_P4(0xd0a07baa,0x9e7765eb,0xc3b166fe,0x9fa17a56)}}}{u32 s0=QR|O|ZG|Zd|Zv,s1=M|ZM|Zp|Y5|W1,s2=UR|ZG|Zr|JK;_BK(3)f0=s0|ZQ|Zq|YY|DS,f1=s0|ZU|ZY|W4|DQ,f2=s2|ZW|Yv|Je,f3=s2|YB|Yx|Jf,f4=s1|ZI|Zn|W2|DO;_BF(5)_P2(0x5bc6505a,0x4a24502c)K1(4,0xe0a75d35)}}}}if(t){{u32 s0=S|ZM|Zv|Yn;_BK(1)f0=s0|pK|QL|Zj|Zl|WC,f1=s0|qK|PL|ZK|Zi|WG;_BF(2)_P1(0xcfa2781b)}}}}}if(uF){{u32 s0=t|ZX|Yn|DG,s1=F|c|ZG|Zw|Wh;_BK(2)f0=s0|ZF|Zl|Yx|JO,f1=s0|ZC|ZK|Yv|JR,f2=s1|Z8|ZE|ZZ|Zl|Ys,f3=s1|Z9|ZD|ZK|Za|Yl;_BF(4)_P2(0xcdf7e0a9,0xc06ef38d)}}}}else if(vF){{u32 s0=F|X|ZO|Zm|Wz,s1=F|N|ZG|Zu|Yo,s2=I|G|ZO|Zw|Wg;_BK(3)f0=s0|Zb|Zq|Ye|D2,f1=s0|ZY|Zc|Yg|D3,f2=s1|Z5|Zn|Ya|Wl,f3=s1|Z7|ZP|YQ|J3,f4=s2|Z7|ZE|Za|Zl|YU,f5=s2|Z5|ZD|ZK|ZZ|YN;_BF(6)_P3(0xd30b4b32,0x9ddc5573,0x7269f1)}}}}}else if(uE){if(!pF){{u32 s0=y|RI|Zs|W3|JP,s1=I|c|Zu|WN|Wg,s2=F|PR|Zd|Zw|Ws,s3=I|B|Zu|Wc|JQ;_BK(4)f0=s0|ZC|YH|Wx|JO,f1=s0|ZF|YG|YX|JR,f2=s1|Z8|Yl|Wl|Wx,f3=s1|Z9|YX|Ys|J3,f4=s2|ZT|ZU|Yi|Js,f5=s2|ZQ|ZS|Y2|JY,f6=s3|ZR|ZS|Yi|WJ,f7=s3|ZI|ZT|Y2|WK;_BF(8)_P4(0xc4d4890,0x1d45bb4,0xd4ba7e10,0x47406c9a)}}}{u32 s0=F|T|Zu|YJ|WL,s1=F|i|Zs|JF|JU,s2=F|PU|Zm|W1|JU;_BK(3)f0=s0|Za|YO|YR|J8,f1=s0|ZZ|Y6|Yz|Wn,f2=s1|YA|Yd|We|J0,f3=s1|Y9|YS|W6|WZ,f4=s2|ZI|ZS|WK|Wo,f5=s2|C|ZR|ZT|YS|WJ;_BF(6)_P3(0xd9f86bd3,0x10dd541c,0x13f546a)}}}}if(!qF){{u32 s0=I|pU|Zu|W1|J7,s1=I|X|Zs|Wv|JF,s2=I|N|Zw|YJ|WN,s3=F|G|Zu|Wh|Wv;_BK(4)f0=s0|Y3|J3|Jd,f1=s0|Wl|Jr|D1,f2=s1|Z2|Yg|JN|Js,f3=s1|Z3|Ye|Wd|JY,f4=s2|Z7|ZE|ZZ|Ya|D8,f5=s2|Z5|ZD|Za|YQ|Ww,f6=s3|Z5|YU|WJ|Wx,f7=s3|Z7|YN|YX|WK;_BF(8)_P4(0x1a0fe5f,0x12b1e30b,0x5c66fd4a,0xc1c8c1c8)}}}{u32 s0=I|S|Zm|Ws|Wz,s1=y|Yn|Wm|Jm,s2=t|YJ|WS|Ji,s3=PJ|Zu|WF|Wg,s4=I|A|Zs|WF|JM;_BK(5)f0=s0|Za|Yp|Yy|Jz,f1=s0|ZZ|Y3|Yw|DB,f2=s1|Y7|W0|WD,f3=s1|Y4|W7|WH,f4=s2|YO|W6|WQ,f5=s2|Y6|Yd|W8,f6=s3|ZB|Y9|Yy|Jq,f7=s3|ZA|YA|Yw|Wp,f8=s4|JT|JW|DH;_BF(9)_P4(0xd493d9a3,0x491ed545,0xdf34e241,0x8490dbee)K1(8,0xab95fec0)}}}}if(qF){{u32 s0=y|Zp|WL|Wg;_BK(1)f0=s0|Y7|Yv|JL,f1=s0|Y4|Yx|JI;_BF(2)_P1(0x20bcec7)}}}}}else if(vE){if(!pF){{u32 s0=I|i|Zw|Wv|Wz,s1=I|QU|Zu|W1|Wv,s2=I|T|Zm|WO|Wh,s3=I|QR|Zf|Zs|Wm,s4=F|A|Zm|WS|JC;_BK(5)f0=s0|YE|Yv|WZ|Wx,f1=s0|YD|YX|Yx|We,f2=s1|Ww|JY|DH,f3=s1|C|Z7|ZU|YX|Js,f4=s2|Za|YO|W6|Wn,f5=s2|ZZ|Y6|Yd|J8,f6=s3|Z7|ZQ|Yi|Wk,f7=s3|Z5|ZU|Y2|JJ,f8=s4|Yi|J3|Jd,f9=s4|Y2|Wl|Jr;_BF(10)_P5(0xd226009b,0xc3c400ed,0x471323fc,0x4a51363f,0xd9ab24b5)}}}{u32 s0=t|Yn|WF|DU,s1=F|c|Zm|Wh|JV;_BK(2)f0=s0|ZF|WH|J0|JS,f1=s0|ZC|YS|WD|Jb,f2=s1|Z2|Wb|J0|JJ,f3=s1|Z3|YS|Wk|Wy;_BF(4)_P2(0xceb61c17,0xc32f0f33)}}}}if(!qF){{u32 s0=pU|F|A|d|Zm|JA,s1=QJ|Zm|W3|Wh,s2=F|A|Zw|W3|Jk,s3=t|Ws|Wz|DN,s4=y|Wc|Wh|DK;_BK(5)f0=s0|ZR|ZS|Y3|WJ,f1=s0|ZI|ZT|WK|D1,f2=s1|ZA|YD|Yz|Jo,f3=s1|ZB|YE|YR|Wt,f4=s3|Y7|WC|JI,f5=s3|Y4|WG|JL,f6=s4|YO|YR|JH,f7=s4|Y6|Yz|Wj,f8=s2|ZE|ZI|ZS|ZZ|JN;_BF(9)_P4(0x9f4bb670,0x466b8f69,0xd7f59d6a,0x41dfaa6e)K1(8,0x696eaa47)}}}{u32 s0=F|S|Zu|Yn|Wm,s1=F|X|Zw|Wz|JU,s2=F|N|Zs|Yo|JV,s3=I|G|Zm|Wg|JU;_BK(4)f0=s0|Za|Yp|Yv|DB,f1=s0|ZZ|Y3|Yx|Jz,f2=s1|Z8|WJ|WU|JT,f3=s1|Z9|WK|WR|Wr,f4=s2|ZT|Ym|JW|DE,f5=s2|ZS|Yt|Wo|JX,f6=s3|ZS|Yh|J0|Js,f7=s3|ZT|YS|Yf|JY;_BF(8)_P4(0x4a78918c,0xd04ab78c,0x9e9da9cd,0x333954f)}}}}if(qF){{u32 s0=t|Zr|Yo|WO;_BK(1)f0=s0|Y7|Yy|W7,f1=s0|Y4|Yw|W0;_BF(2)_P1(0x9ce086e8)}}}}}
g_p2_cv_s2v_lo=_gl;g_p2_cv_s2v_hi=bool_add23_5(g_p2_cv_s2v_hi,_gh);g_p2_s2_hit=_h;g_p2_s2_w1=_w;}
#undef _P16
#undef _P15
#undef _P14
#undef _P13
#undef _P12
#undef _P11
#undef _P10
#undef _P9
#undef _P8
#undef _P7
#undef _P6
#undef _P5
#undef _P4
#undef _P3
#undef _P2
#undef _P1
#undef _BF
#undef _BK
#undef _F32
#undef _F31
#undef _F30
#undef _F29
#undef _F28
#undef _F27
#undef _F26
#undef _F25
#undef _F24
#undef _F23
#undef _F22
#undef _F21
#undef _F20
#undef _F19
#undef _F18
#undef _F17
#undef _F16
#undef _F15
#undef _F14
#undef _F13
#undef _F12
#undef _F11
#undef _F10
#undef _F9
#undef _F8
#undef _F7
#undef _F6
#undef _F5
#undef _F4
#undef _F3
#undef _F2
#undef _F1
#undef _S16
#undef _S15
#undef _S14
#undef _S13
#undef _S12
#undef _S11
#undef _S10
#undef _S9
#undef _S8
#undef _S7
#undef _S6
#undef _S5
#undef _S4
#undef _S3
#undef _S2
#undef _S1
#undef K2
#undef K1
#undef _TK
#undef ZV
#undef B_FA
#undef B_HA
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define B_CSA32(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=((_a&_b)|(_t&_c))<<1u;}while(0)
#define RF(S,C,B) B_FA(bit_at(S,B),bit_at(C,B),k,t,k);o|=shl_at(t,B);
#define EQF(B) B_FA(bit_at(a,B),bit_at(b,B),c,s,c);d|=shl_at(s^bit_at(t,B),B);
ALWAYS_INLINE u32 bool_maj_96(u32 a,u32 b,u32 c){return (a&b)^((a^b)&c);}
ALWAYS_INLINE u32 bool_ch_96(u32 e,u32 f,u32 g){return g^(e&(f^g));}
ALWAYS_INLINE u32 bool_add32_ev0(u32 s,u32 c){u32 o,k,t;o=s&1u;B_HA((s>>1u)&1u,(c>>1u)&1u,t,k);o|=t<<1u;RF(s,c,2u)RF(s,c,3u)RF(s,c,4u)RF(s,c,5u)RF(s,c,6u)RF(s,c,7u)RF(s,c,8u)RF(s,c,9u)RF(s,c,10u)RF(s,c,11u)RF(s,c,12u)RF(s,c,13u)RF(s,c,14u)RF(s,c,15u)RF(s,c,16u)RF(s,c,17u)RF(s,c,18u)RF(s,c,19u)RF(s,c,20u)RF(s,c,21u)RF(s,c,22u)RF(s,c,23u)RF(s,c,24u)RF(s,c,25u)RF(s,c,26u)RF(s,c,27u)RF(s,c,28u)RF(s,c,29u)RF(s,c,30u)o|=(((s>>31u)^(c>>31u)^k)&1u)<<31u;return o;}
ALWAYS_INLINE u32 bool_add32_ev1(u32 s,u32 c){u32 o,k,t;o=(~s)&1u;k=s&1u;RF(s,c,1u)RF(s,c,2u)RF(s,c,3u)RF(s,c,4u)RF(s,c,5u)RF(s,c,6u)RF(s,c,7u)RF(s,c,8u)RF(s,c,9u)RF(s,c,10u)RF(s,c,11u)RF(s,c,12u)RF(s,c,13u)RF(s,c,14u)RF(s,c,15u)RF(s,c,16u)RF(s,c,17u)RF(s,c,18u)RF(s,c,19u)RF(s,c,20u)RF(s,c,21u)RF(s,c,22u)RF(s,c,23u)RF(s,c,24u)RF(s,c,25u)RF(s,c,26u)RF(s,c,27u)RF(s,c,28u)RF(s,c,29u)RF(s,c,30u)o|=(((s>>31u)^(c>>31u)^k)&1u)<<31u;return o;}
ALWAYS_INLINE u32 bool_add32_ev2(u32 s,u32 c){u32 o,k,t;o=s&1u;t=(s>>1u)&1u;k=(c>>1u)&1u;o|=((~(t^k))&1u)<<1u;k|=t;RF(s,c,2u)RF(s,c,3u)RF(s,c,4u)RF(s,c,5u)RF(s,c,6u)RF(s,c,7u)RF(s,c,8u)RF(s,c,9u)RF(s,c,10u)RF(s,c,11u)RF(s,c,12u)RF(s,c,13u)RF(s,c,14u)RF(s,c,15u)RF(s,c,16u)RF(s,c,17u)RF(s,c,18u)RF(s,c,19u)RF(s,c,20u)RF(s,c,21u)RF(s,c,22u)RF(s,c,23u)RF(s,c,24u)RF(s,c,25u)RF(s,c,26u)RF(s,c,27u)RF(s,c,28u)RF(s,c,29u)RF(s,c,30u)o|=(((s>>31u)^(c>>31u)^k)&1u)<<31u;return o;}
ALWAYS_INLINE u32 bool_add32_eq(u32 a,u32 b,u32 t){u32 s,c,d;B_HA(a&1u,b&1u,s,c);d=s^(t&1u);EQF(1u)EQF(2u)EQF(3u)EQF(4u)EQF(5u)EQF(6u)EQF(7u)EQF(8u)EQF(9u)EQF(10u)EQF(11u)EQF(12u)EQF(13u)EQF(14u)EQF(15u)EQF(16u)EQF(17u)EQF(18u)EQF(19u)EQF(20u)EQF(21u)EQF(22u)EQF(23u)EQF(24u)EQF(25u)EQF(26u)EQF(27u)EQF(28u)EQF(29u)EQF(30u)d|=((((a>>31u)^(b>>31u)^c^(t>>31u))&1u)<<31u);return (~bool_ne32_0(d))&1u;}
ALWAYS_INLINE u32 bool_r47_w17_kill(u32 a0,u32 e0,u32 R,u32 w0_p,u32 w1_p,u32 c_r_base,u32 cv0,u32 cv1,u32 cv2,u32 cv4,u32 cv_a2_k2_h,u32 w17_tgt){
u32 s1,c1,s2,c2,s3,c3;B_CSA32(R,w0_p,w1_p,s1,c1);B_CSA32(s1,c1|1u,~c_r_base,s2,c2);u32 sa1=bool_add32_ev0(s2,c2);
u32 s0a=bool_S0_64(a0),mja=bool_maj_96(a0,cv0,cv1);B_CSA32(cv2,sa1,~s0a,s1,c1);B_CSA32(s1,c1|1u,~mja,s2,c2);u32 se1=bool_add32_ev1(s2,c2);
u32 s0b=bool_S0_64(sa1),mjb=bool_maj_96(sa1,a0,cv0),s1b=bool_S1_64(se1),chb=bool_ch_96(se1,e0,cv4);B_CSA32(cv_a2_k2_h,~s0b,~mjb,s1,c1);B_CSA32(s1,c1|1u,~s1b,s2,c2);B_CSA32(s2,c2|1u,~chb,s3,c3);u32 w2=bool_add32_ev2(s3,c3);
return bool_add32_eq(bool_s0_61(w2),w1_p,w17_tgt);}
#undef EQF
#undef RF
#undef B_CSA32
#undef B_FA
#undef B_HA
LOCAL_NOINLINE u32 confirm_candidate_r47(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w17_c){
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w0_pick,SHA256_K_0);sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w1_pick,SHA256_K_1);
u32 t2_2=S0(sa)+MAJ(sa,sb,sc),t1_2=g_c_A2-t2_2,w2_pick=t1_2-sh-S1(se)-CH(se,sf,sg)-SHA256_K_2;
if((w17_c+s0(w2_pick)+w1_pick)!=g_c_W17)return 0u;
sh=sg;sg=sf;sf=se;se=sd+t1_2;sd=sc;sc=sb;sb=sa;sa=g_c_A2;
blk16_t ml,mr;ml.w[0]=w0_pick;mr.w[0]=w0_pick;ml.w[1]=w1_pick;mr.w[1]=w1_pick;ml.w[2]=w2_pick;mr.w[2]=w2_pick;
#define R47_BACK_STEP(rk,kv,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kv);ml.w[(rk)]=wr;mr.w[(rk)]=wr;sh=sg;sg=sf;sf=se;se=sd+t1;sd=sc;sc=sb;sb=sa;sa=(tgt);}while(0)
R47_BACK_STEP(3,SHA256_K_3,g_c_A3);R47_BACK_STEP(4,SHA256_K_4,g_c_A4);R47_BACK_STEP(5,SHA256_K_5,g_c_A5);R47_BACK_STEP(6,SHA256_K_6,g_c_A6);R47_BACK_STEP(7,SHA256_K_7,g_c_A7);R47_BACK_STEP(8,SHA256_K_8,g_c_A8);R47_BACK_STEP(9,SHA256_K_9,g_c_A9);
#undef R47_BACK_STEP
ml.w[10]=g_p0_w10;mr.w[10]=g_p0_w10+g_p0_dw10;ml.w[11]=g_p0_w11;mr.w[11]=g_p0_w11+g_p0_dw11;ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_p0_dw12;ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+g_p0_dw13;ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+g_p0_dw14;ml.w[15]=g_p0_w15;mr.w[15]=g_p0_w15+g_p0_dw15;
u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];if(w16!=g_p0_w16)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];if(w17!=g_c_W17)return 0u;
u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];if(w18!=g_p0_w18)return 0u;
u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];if(w19!=g_c_W19)return 0u;
u32 w20=s1(w18)+ml.w[13]+s0(ml.w[5])+ml.w[4];if(w20!=g_c_W20)return 0u;
u32 w21=s1(w19)+ml.w[14]+s0(ml.w[6])+ml.w[5];if(w21!=g_c_W21)return 0u;
u32 w22=s1(w20)+ml.w[15]+s0(ml.w[7])+ml.w[6],rem=w22^g_p0_w22_ref;
if((rem&(~g_p0_k6_sup))!=0u)return 0u;
if((rem&g_p0_k6_l0)!=0u){rem^=g_p0_k6_b0;}if((rem&g_p0_k6_l1)!=0u){rem^=g_p0_k6_b1;}if((rem&g_p0_k6_l2)!=0u){rem^=g_p0_k6_b2;}if((rem&g_p0_k6_l3)!=0u){rem^=g_p0_k6_b3;}if((rem&g_p0_k6_l4)!=0u){rem^=g_p0_k6_b4;}if((rem&g_p0_k6_l5)!=0u){rem^=g_p0_k6_b5;}
if(rem!=0u)return 0u;
u32 w23=s1(w21)+w16+s0(ml.w[8])+ml.w[7];if(ds0_add(w23,B31_DK)!=(0u-g_p0_dw22)||ds1_add(w23,B31_DK)!=g_p0_img23)return 0u;
u32 t1_22=g_c_L22_7+S1(g_c_L22_4)+CH(g_c_L22_4,g_c_L22_5,g_c_L22_6)+SHA256_K_22+w22,a22_v=t1_22+S0(g_c_L22_0)+MAJ(g_c_L22_0,g_c_L22_1,g_c_L22_2),e22_v=g_c_L22_3+t1_22,t1_23=g_c_L22_6+S1(e22_v)+CH(e22_v,g_c_L22_4,g_c_L22_5)+SHA256_K_23,ca_v=t1_23+S0(a22_v)+MAJ(a22_v,g_c_L22_0,g_c_L22_1),ce_v=g_c_L22_2+t1_23;
if(((ca_v+w23)&g_p0_core_xa)!=g_p0_core_xa||((ce_v+w23)&g_p0_core_me4_2q)!=g_p0_core_ve4_2q||g_win_n_g1>=R47_CAP_G1)return 0u;
g_win_n_g1++;state8_t hl=compress47_reg(cv1,ml),hr=compress47_reg(cv1,mr);
if(((hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]))!=0u)return 0u;
#define OUT_W(i) do{store_u32_be(&g_r47_out_m0[4u*(i)],b0.w[(i)]);store_u32_be(&g_r47_out_m1[4u*(i)],b0.w[(i)]);store_u32_be(&g_r47_out_m0[64u+4u*(i)],ml.w[(i)]);store_u32_be(&g_r47_out_m1[64u+4u*(i)],mr.w[(i)]);}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r47_found=1u;return 1u;}
ALWAYS_INLINE u32 bool_or1(u32 a,u32 b){return a|b;}
LOCAL_NOINLINE void drain_p2_lo10_mask(void){
u32 uh=g_p2_uh,p0_u=bool_xor4_sh6(g_p2_jo_p0_c,uh),eu=bool_add4(g_p2_e_hi_top4,uh);
#define P2_LO10_BODY(LVAL) do{g_p2_cv_lo10=bool_inc19(g_p2_cv_lo10);u32 l=(LVAL),el=bool_add6(g_p2_e_hi_lo6,l),eu_l=bool_add4_c(eu,el>>6u),mem=bool_r47_lo10_rec_m6(l,el,eu_l,g_p2_e_mid0,p0_u,g_p2_jo_p1_c,g_p2_jo_K_sc),mv=mem&63u,em_lo6=(mem>>6u)&63u,cA10=(mem>>12u)&1u,cB10=(mem>>13u)&1u,w_hi=(mv<<16u)|(l<<22u)|(uh<<28u),a0=g_p2_jo_a0_lo|w_hi,e0=g_p2_jo_e0_lo|(em_lo6<<16u)|((el&63u)<<22u)|(eu_l<<28u);r47_r16_lo10_t ro=bool_r47_r16_lo10_hdr(a0,e0,w_hi,g_p2_jo_K_sc_32,g_p2_AB,g_p2_AxB,g_p2_Fv,g_p2_ExF,cA10,cB10);u32 w0_m=r47v7_minv_w0(ro.R);if(ro.par0==0u)r47v7_mlin_pb0(ro.R,w0_m);else r47v7_mlin_pb1(ro.R,w0_m);if(g_p2_s2_hit!=0u){g_p2_cv_k1562=bool_inc19(g_p2_cv_k1562);u32 w0_p=bool_add_hi16(g_p2_jo_w0_jo,w_hi);if(bool_r47_w17_kill(a0,e0,ro.R,w0_p,g_p2_s2_w1,g_p2_c_r_base,g_p2_cur_cv1.w[0],g_p2_cur_cv1.w[1],g_p2_cur_cv1.w[2],g_p2_cur_cv1.w[4],g_p2_cv_a2_k2_h,g_p2_w17_tgt)){if(g_sub_n_w17<R47_SUB_CAP_W17){g_sub_n_w17++;if(confirm_candidate_r47(g_p2_cur_b0,g_p2_cur_cv1,w0_p,g_p2_s2_w1,g_p2_w17_c))return;}}}}while(0)
u32 em=g_p2_em_lo;while(bool_ne32_0(em)){u32 lb=bool_ctz32_const(em);em=bool_clr_bit32(em,lb);P2_LO10_BODY(lb);}
em=g_p2_em_hi;while(bool_ne32_0(em)){u32 lb=bool_ctz32_const(em);em=bool_clr_bit32(em,lb);P2_LO10_BODY(lb|32u);}
#undef P2_LO10_BODY
}
LOCAL_NOINLINE u32 run_subwindow_r47(u32 sh,u32 sl,u32 sc_id){
state8_t iv;iv.w[0]=SHA256_IV_0;iv.w[1]=SHA256_IV_1;iv.w[2]=SHA256_IV_2;iv.w[3]=SHA256_IV_3;iv.w[4]=SHA256_IV_4;iv.w[5]=SHA256_IV_5;iv.w[6]=SHA256_IV_6;iv.w[7]=SHA256_IV_7;
const u32 c_r_base=g_c_CR_BASE,w17_c=s1(g_p0_w15)+g_p0_w10,w17_tgt=g_c_W17-w17_c;
g_p2_c_r_base=c_r_base;g_p2_w17_c=w17_c;g_p2_w17_tgt=w17_tgt;
const u32 w8=(u32)g_p2_win_lo,w9=(u32)(g_p2_win_lo>>32u),w10=(u32)g_p2_win_hi,w11=(u32)(g_p2_win_hi>>32u),w12=sh|((sl&0xffu)<<24u),w13=(sl>>8u)|((sc_id&0xffffu)<<16u),w14_hi=sc_id>>16u;
g_sub_n_acc=0ULL;g_sub_n_lo10=0ULL;g_sub_n_s2v_hi=0ULL;g_sub_n_k1562=0ULL;g_sub_n_w17=0u;
#define P2_DRAIN(UH,EQ) do{u32 _lo=(u32)(EQ),_hi=(u32)((EQ)>>32u);if(bool_or1(bool_ne32_0(_lo),bool_ne32_0(_hi))!=0u){g_p2_em_lo=_lo;g_p2_em_hi=_hi;g_p2_uh=(UH);drain_p2_lo10_mask();if(g_r47_found!=0u)return 1u;}}while(0)
for(u32 st=0u;st<R47_SUB_TOP&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;st++){
for(u32 so=0u;so<R47_SUB_OUT&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;so++){
for(u32 si=0u;si<R47_SUB_IN&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;si++){
u32 b0_14=w14_hi|(st<<6u)|((so&0xfffu)<<20u),b0_15=(so>>12u)|(si<<2u);
blk16_t b0;b0.w[0]=g_coin0;b0.w[1]=g_coin1;b0.w[2]=g_coin2;b0.w[3]=g_coin3;b0.w[4]=g_coin4;b0.w[5]=g_coin5;b0.w[6]=g_coin6;b0.w[7]=g_coin7;b0.w[8]=w8;b0.w[9]=w9;b0.w[10]=w10;b0.w[11]=w11;b0.w[12]=w12;b0.w[13]=w13;b0.w[14]=b0_14;b0.w[15]=b0_15;
state8_t cv1=compress47_reg(iv,b0);
u32 c_t1_0=cv1.w[7]+S1(cv1.w[4])+CH(cv1.w[4],cv1.w[5],cv1.w[6])+SHA256_K_0,c_a0=c_t1_0+S0(cv1.w[0])+MAJ(cv1.w[0],cv1.w[1],cv1.w[2]),c_e0=cv1.w[3]+c_t1_0,w0_zero=0u-c_a0,E_z=c_e0+w0_zero,j_base=((E_z&0xffffu)<=0xff00u)?0u:256u,w0_0=w0_zero+j_base,E_0=c_e0+w0_0,e_mid0=(E_0>>16u)&63u;
if(e_mid0>8u&&e_mid0<56u)continue;
g_sub_n_acc=g_sub_n_acc+1ULL;
u32 mode=(e_mid0<=8u)?0u:1u,e_hi_seg=((E_0>>22u)+mode)&1023u,C_R=c_r_base+cv1.w[6]+SHA256_K_1,cv_a2_k2_h=g_c_A2-cv1.w[5]-SHA256_K_2,AB=cv1.w[0]&cv1.w[1],AxB=cv1.w[0]^cv1.w[1],Fv=cv1.w[5],ExF=cv1.w[4]^Fv;
r47v7_p2k6_t P=prep_p2_k6_cv1(e_mid0,e_hi_seg,mode);
g_p2_cur_b0=b0;g_p2_cur_cv1=cv1;g_p2_cv_a2_k2_h=cv_a2_k2_h;g_p2_AB=AB;g_p2_AxB=AxB;g_p2_Fv=Fv;g_p2_ExF=ExF;g_p2_e_hi_top4=P.e_hi_top4;g_p2_e_hi_lo6=P.e_hi_lo6;g_p2_e_mid0=P.e_mid0;
g_p2_cv_lo10=0u;g_p2_cv_s2v_lo=1u;g_p2_cv_s2v_hi=0u;g_p2_cv_k1562=0u;
for(u32 jo=0u;jo<256u;jo++){
u32 a0_lo=j_base+jo,e0_lo=(E_0+jo)&0xffffu,mj_lo=(AB^(AxB&a0_lo))&0xffffu,ch_lo=(Fv^(ExF&e0_lo))&0xffffu,p0_c=bool_S0_64(a0_lo)&0x3ffu,p1_c=bool_S1_64(e0_lo)&0x3ffu,w0_jo=w0_0+jo,K_sc_32=C_R+mj_lo+ch_lo-w0_jo,K_sc=K_sc_32&0x3ffu;
g_p2_jo_a0_lo=a0_lo;g_p2_jo_e0_lo=e0_lo;g_p2_jo_p0_c=p0_c;g_p2_jo_p1_c=p1_c;g_p2_jo_K_sc_32=K_sc_32;g_p2_jo_K_sc=K_sc;g_p2_jo_w0_jo=w0_jo;
r47v7_eq16_t eq=bool_r47_k6_lo10_tree(P,p0_c,p1_c,K_sc);
P2_DRAIN(0u,eq.e0);P2_DRAIN(1u,eq.e1);P2_DRAIN(2u,eq.e2);P2_DRAIN(3u,eq.e3);
P2_DRAIN(4u,eq.e4);P2_DRAIN(5u,eq.e5);P2_DRAIN(6u,eq.e6);P2_DRAIN(7u,eq.e7);
P2_DRAIN(8u,eq.e8);P2_DRAIN(9u,eq.e9);P2_DRAIN(10u,eq.e10);P2_DRAIN(11u,eq.e11);
P2_DRAIN(12u,eq.e12);P2_DRAIN(13u,eq.e13);P2_DRAIN(14u,eq.e14);P2_DRAIN(15u,eq.e15);
}
g_sub_n_lo10=g_sub_n_lo10+(u64)g_p2_cv_lo10;g_sub_n_s2v_hi=g_sub_n_s2v_hi+(u64)g_p2_cv_s2v_hi;g_sub_n_k1562=g_sub_n_k1562+(u64)g_p2_cv_k1562;
}}}
#undef P2_DRAIN
return 0u;}
LOCAL_NOINLINE u32 run_window_r47(void){g_win_n_g1=0u;for(u32 sh=0u;sh<R47_P2_SUB_HI;sh++){for(u32 sl=0u;sl<R47_P2_SUB_LO;sl++){for(u32 sc_id=0u;sc_id<R47_P2_SUB_C;sc_id++){if(run_subwindow_r47(sh,sl,sc_id))return 1u;}}}return 0u;}
LOCAL_NOINLINE u32 phase2_online_r47(void){const u64 lim_hi=R47_G_WIN_HI,lim_lo=R47_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){g_p2_win_hi=hi;g_p2_win_lo=lo;if(run_window_r47())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}return 0u;}
u32 r47_p10_v7_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_ncores=0u;g_p1_found_core=0u;g_r47_found=0u;
if(!preprocess_select_path_and_witness())return 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r47();}
```

---

## Appendix F: Phase-1 & Phase-2 Sub-Window Census Audit (`H8-phase1-window-cap-census`, Whole-Unit `B_det` Reserves)

- **1. Phase-1 `131,072`-Outer Census (`r47_v2_p1_tight.log`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`) & `16,384`-Outer Lazy-`nw19` `XHI` Census (`r47_v6_p1_lazy_xor_audit.log`, `614f34e79b08b7bf2c6d8f825078a5b5650ec1acf52d627d568a8a1864e57eea`):** `u20/outer` mean `166,953.30` (`EB99_UCB=167,153.21 <= 170,000`; `166867.88`); `u19/outer` mean `228,407.41` (`EB99_UCB=228,703.99 <= 233,000`; `228286.54`); `xor/outer` mean **`81387.35`** (`UCB99=81533.38 <= 82349`, `Fano=793.158`, `max=159,870`); `eq19/outer` mean `0.252586` (`0.223633`).
- **2. Phase-2 `2.35B`-Draw Guard-Tree + Per-Bucket S2 Census (`r47_v7_p2_guard_tree_2p35b_audit.log`, `8682c21a8c04b35648f8645c10ed322b42cffcaf212ab581503911d7c5b4c881`):** `LO10/CV_1` mean `14350.16 (Fano=0.489, max=14,589)`; `S2V_HI/CV_1` mean `3788.31 (mean_s2v/lo10=3.959857, exact 2^22=3.958397, Fano=0.216, max_hi=3,859)`; `K1562/CV_1` mean `2455.07 (Fano=0.937, max=2,554, rat=1.002464)`.
- **3. Organizer-Run Census (`verify_r47_v7_h8_h10_census.py` — Enters No Bound):** `4,088` w21 calls (`2,143,289,344` leaves, `xor=169,441`, `trips_det=0/256`, `eq8_kat_ok=256/256`) + `16,384` live `lo10+K=1,562` samples (`S2V=66,257`, `K1562=2,785`). Trial 0: `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":178611,"u19_steps":242769,"xor_steps":86292,"eq19_hits":0,"lo10_samples":64,"mitm_s2v_trigs":300,"mitm_k1562_trigs":10,"eq8_kat_ok":1,"trips_det":0,"complete":1}`.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, 100% Whole-Unit `B_det` Reserves)

### G.1 Whole-Unit `B_det` Reserve Lemma & Conditional-Mean First-Hit Qualification (`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1/2 sub-window (`2^42` units) runs with ZERO per-outer / per-`CV_1` caps (`0` structural per-unit loss); every counter width (`bool_inc5/19/29/31`, `bool_add23_5`) strictly exceeds `B_det`. Conditioned on hitting unit `u*` (non-hit sibling mean `mu_cond <= mu/(1-m)`, `m <= 2^-174` under `H-PRG`), reserving `B_det` leaves sibling reserve `C_rem = C - B_det`:
- **Lemma G.1(1) (CP-Chernoff MGF Convexity, `0 <= Y_u <= B_det`):** `Pr[X^(-u*) >= C_rem] <= exp(-(C_rem/B_det)*ln(C_rem/mu_cond) + (C_rem - mu_cond)/B_det)`. All 9 bulk sub-window caps have exponents `>= 1154.1` and are reported as strictly positive log-scale bounds (`< 10^-X`, never `0.00e+00`): `P1_SUB_U20_CAP_HI`: `< 10^-1562`, `P1_SUB_U19_CAP_HI`: `< 10^-2182`, `P1_SUB_XOR_CAP_HI`: `< 10^-9830`, `P1_CAP_EQ19`: `< 10^-576`, `R47_SUB_CAP_ACC`: `< 10^-882`, `R47_SUB_CAP_LO10`: `< 10^-68,537`, `R47_SUB_CAP_S2V_HI`: `< 10^-371,197`, `R47_SUB_CAP_K1562`: `< 10^-40,208`, `R47_SUB_CAP_W17`: `< 10^-501`.
- **Lemma G.1(2) (`H4` Stage-Factor Markov):** `P1_CAP_EQ18=2^31` (`B_det=2^30, mu=256`) -> `<= 2^-22 = 2.39e-07` (`2x: 4.77e-07`); `P1_CAP_EQ17=2^31+1` (`B_det=2^31, mu<2^-23`) -> `<= 1.20e-07` (`2x: 2.39e-07`).

### G.2 Complete Table of All 13 Enforced Static Caps in `r47_p10_v7.c`
| Cap Constant | Limit `C` | `B_det` | `C_rem` | Bound Basis | `1x` | `2x` |
|---|---:|---:|---:|---|---:|---:|
| `P1_SUB_U20_CAP_HI` | `24,354,838,709,677,419` | `321,369,122` | `24,354,838,388,308,297` | G.1(1) `exp(-3597)` | `< 10^-1562` | `< 10^-1562` |
| `P1_SUB_U19_CAP_HI` | `33,387,096,774,193,548` | `328,292,286` | `33,387,096,445,901,262` | G.1(1) `exp(-5025)` | `< 10^-2182` | `< 10^-2182` |
| `P1_SUB_XOR_CAP_HI` | `12,100,000,000,000,000` | `324,830,706` | `12,099,999,675,169,294` | G.1(1) `exp(-22636)` | `< 10^-9830` | `< 10^-9830` |
| `P1_CAP_EQ19` | `3,300,000,000,000` | `1,073,741,824` | `3,298,926,258,176` | G.1(1) `exp(-1327.3)` | `< 10^-576` | `< 10^-576` |
| `P1_CAP_EQ18` | `2,147,483,648` | `1,073,741,824` | `1,073,741,824` | G.1(2) Markov `256/2^30` | `2.39e-07` | `4.77e-07` |
| `P1_CAP_EQ17` | `2,147,483,649` | `2,147,483,648` | `1` | G.1(2) Markov `<= 2^-23` | `1.20e-07` | `2.39e-07` |
| `R47_SUB_CAP_ACC` | `1,168,300,000,000` | `1` | `1,168,299,999,999` | G.1(1) `exp(-2031)` | `< 10^-882` | `< 10^-882` |
| `R47_SUB_CAP_LO10` | `16,785,000,000,000,000` | `262,144` | `16,784,999,999,737,856` | G.1(1) `exp(-1.58e+05)` | `< 10^-68,537` | `< 10^-68,537` |
| `R47_SUB_CAP_S2V_HI` | `4,550,000,000,000,000` | `1,485,484` | `4,549,999,998,514,516` | G.1(1) `exp(-8.55e+05)` | `< 10^-371,197` | `< 10^-371,197` |
| `R47_SUB_CAP_K1562` | `2,870,000,000,000,000` | `262,144` | `2,869,999,999,737,856` | G.1(1) `exp(-9.26e+04)` | `< 10^-40,208` | `< 10^-40,208` |
| `R47_SUB_CAP_W17` | `80,000,000` | `262,144` | `79,737,856` | G.1(1) `exp(-1154)` | `< 10^-501` | `< 10^-501` |
| `R47_CAP_G1` | `3` | `1` | `2` | Pairwise-`H1` Markov `E[G1]/3` | `1.57e-25` | `3.14e-25` |
| `R47_MAX_CORES` | `1` | `1` | — | Deterministic structural zero (`H11`) | `0` | `0` |
| **Grand Fresh-Coin Cap-Loss** | **All 13 Caps** | **Whole-Unit** | — | **Sum (`mu_cond <= mu/(1-m)`)** | **`<= 3.58e-07`** | **`<= 7.16e-07`** |
