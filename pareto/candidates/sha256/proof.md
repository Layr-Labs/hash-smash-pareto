# Self-Contained Two-Phase `R47-P10 v6` (`p = 10` Zero-Bit `CV_1` Pin + Exhibited Zero-Hardcode Phase-0 + Lazy-`nw19` & Hierarchical-`w21` Phase-1 DFS + 32-Bit `lo10` + Global-CSE 4-Level Guard-Tree S1 + Compact Per-Bucket S2 & Word-Parallel CSA `W[17]` Early-Kill Phase-2 Engine) on 47-Round SHA-256 (`time_log2 = 233.332975753165`, `memory_log2_bytes = 20`)

- **Target Profile & Attack Class:** `sha256-r47-prefix-v1` (unmodified 47-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` (`B_0 || M_L`, `B_0 || M_R`, 1024 bits). Evaluated **`time_log2 = board_score = 233.332975753165`** (`memory_log2_bytes = 20`) references `baseline_improved = sha256-r47-nominal-v2` (nominal-reference-only `128 b`) per profile schema while remaining above the `128`-bit generic birthday bound and inside the `256`-bit digest space.
- **Selected Probability Endpoint & Probability Space:** For fixed target `sha256-r47-prefix-v1`, claimed `success_probability = 0.39` is supplied by the single declared primary endpoint **`p_os99_288 = 0.579897`** (with `p_os99_strat = 0.604713`, `p_eb99_bg1 = 0.697110`, and per-cohort LCBs `[0.656519, 0.561644, 0.616856]` reported as corroborating secondary bounds) over uniform fresh independent 256-bit input coins `(coins0..coins7)` passed to `u32 r47_p10_v6_attack(u32 coins0,...,u32 coins7)` (`g_coin0..7`, `768 g` billed in `top_level_dispatcher`) under `H1..H8, H10..H12`. Phase 1 expands `(coins, 256-bit counter)` via exhibited 64R `sha256_ctr_rng_256()` (`<= 2^220.7422 < 2^256`, zero wrap); Phase 2 places `coins` in `B_0[0..7]` with strictly injective 256-bit counter `B_0[8..15]` (`240` active bits, `<= 2^224.5862 < 2^240 < 2^256`, zero wrap) compressed via `compress47(IV, B_0)` (`H-PRG` under `H1`). Public-seed scripts are diagnostic replication only (`probability_inference: none`) and enter no bound.
- **Setup and Advice Accounting (Zero-Hardcoded-Target Exhibited Preprocessing + Uniform Design):** Generation of the path and witness constants is explicitly exhibited in freestanding C99 inside `preprocess_select_path_and_witness()` (Appendix A, zero hardcoded target literals, taking only public FIPS-180-4 primitives and writing `g_p0_*` consumed live downstream) and charged within `preprocessing_log2 = 230.743646377569` and `B_TOTAL` at `B_P0_TOT = 452,847,700,910,366,496,502` gates (the sum of stock `p0_int32_*` & `p0_mem_*` categories plus the separate direct component `preprocessing_path_witness_generation = 1,218,268,516,546,656` g, Tables 2.3B–2.3C); every runtime `S_24` core is generated online inside `phase1_collect_routeB_cores()` and charged in full inside `preprocessing_log2`. Operating solely on public FIPS-180-4 keeps the design uniform (`nonuniform_advice_log2_bytes = 0`; archival 288-core panel is offline verification evidence only).
- **Freestanding Compilation & Unified Memory (Compiled Object & Stack Receipt, Section 6):** `r47_p10_v6.c` (`237,070 B`, SHA-256 `af6ca9fcbef1297a0ff52f023b7761278a8dd1971a419b85d78552753828f1cf`) compiles cleanly under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`x86_64-linux-gnu`) with `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` (`nm -u` EMPTY, `0` varshifts, `0` multiplies, `0` signed ints, `0` `uint16_t`, `0` local arrays, `0 B` `.rodata*`/`.data`, unified peak **`828,287` B <= `1,048,576` B**, `+220,289` B = `+215.1` KiB headroom, `memory_log2_bytes = 20`, `0` memory surcharge, `0 B` RAM tables across Phase 1 & Phase 2). Cap-loss budget `<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5` (`2x: <= 7.16e-07`). Single unit: `collision-gates-v3 / hashsmash-gate-ledger-v3`, `D_47 = 74,473`, `N_47 = 82,533`.

---

## 1. Unified Two-Phase Architecture (`R47 v6 FORTRESS-4B`, Lazy-`nw19` + Global-CSE Guard-Tree S1 + Per-Bucket S2)

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — `B_pre = 2^230.743646 D_47`):** Runs up to `P1_G_WIN = 2223479865927850255813892016065981318` disjoint `2^100`-outer windows (`2^58` sub-windows x `2^42` outers), stopping on `C_1` (`M_max = 1`). Upgrades `eq19` DFS with (i) **hierarchical 6-level binary `w21` enumeration** (`1,024` XORs vs `22,528`, zero local arrays, zero varshifts) and (ii) **lazy `nw19` deferral** (testing `U19BIT` on `b19` *before* applying upper-bit `XHI(w19,v,BB,MH)` only on surviving branches, explicitly capped by `P1_SUB_XOR_CAP_HI`), cutting Phase-1 work to **`76,335,217.9` g/outer**.
2. **Phase 2 (`phase2_online_r47()`, Appendix A — `B_online = 2^233.070813 D_47`, `0 B` RAM):** Runs up to `R47_G_WIN = 7794909096400347178233480817367494` windows of `2^70` sub-windows x `2^42` keyed `compress47(IV, B_0)` `CV_1`s (`17/64` acc -> `14,680,064` draws/acc `CV_1`, expected `119 * 2^127` draws/win). Combines: (i) **64-lane causal `lo10`** `bool_r47_k6_lo10_step` (`7,618 g / 3,584 draws`) split into **32-bit `eq_lo/eq_hi`** (`bool_ctz32_const 116 g + bool_clr_bit32 80 g + bool_ne32_0 31 g = 227 g`); (ii) **slim 10-bit carry-skip** `bool_r47_r16_lo10_hdr` (`597 g`) + **`ALWAYS_INLINE` joint Paar SLP** `r47v6_minv_w0` (`141 g`, `0` call-frame gates); (iii) **Global-CSE (`K = 240`) + Deterministic 4-Level `same_hi10` Guard-Tree S1** (`sb=(14, 15, 19, 27), ml=12, max_grp=12`, worst-case across all `4^4 = 256` states `s1_bool = 1,669 g`, `s1_dc = 183`, `max_active_bkts = 62`) + **Compact Per-Bucket S2** (`max_s2_bkt = 121 g`, `max_bkt_cls = 21`, ZERO `bool_s0_61`/stock `sub`/`eq`, ZERO `S2C` cap, ZERO `inc_p2` call frames, exact `2^22` census **`715,810 / 4,194,304`**); and (iv) **inline pure Boolean `W[17]` early-kill** `bool_add_hi16` (`74 g`) + `bool_r47_w17_kill` (`2,328 g`), achieving **`41,048.7` g/`W[16]`-match (`6.8413` g/exp-draw)**.

---

## 2. Exact Direct Gate Components & Gate-by-Gate 2-Input Boolean Lowerings (`14/14` Exhibited Derivations)

Every `direct_gate_components` ID in `gate-ledger.json` appears verbatim below (`AND`/`OR`/`XOR` = 1 g; `NOT`/wire/const-shift = 0 g; 1b MUX = `3 g`; `w`-bit write-enable = `3*w g`; 1-hot decode = `3 g/site`; universal `K_f`-site `LOCAL_NOINLINE` call-frame = `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f g/call`):

- `p1_ctrl_wb_frame_direct` = `2223479865927850255813892016065981318` * `47007578786980578633058212818976775641` = `3 * 930359775174663227092063781482659858 (dc) + 3 * 13200140238773330248249016308037847488 (wb) + 4616078745136598207034972550415253603 (call-frame mux)` g/win (Tables 2.4, 3.1, 3.2).
- `p1_bool_u20_dfs` = `2223479865927850255813892016065981318` * `7617818823440974430704672753466736640` = `217651966384027840877276364384763904 * (30 [bool_r47_u20_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 217651966384027840877276364384763904 * 35` g/win (Table 2.1).
- `p1_bool_u19_dfs` = `2223479865927850255813892016065981318` * `27150438930921358779028634700607389696` = `298356471768366579989325656050630656 * (86 [bool_r47_u19_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 298356471768366579989325656050630656 * 91` g/win (Table 2.1).
- `p1_bool_xor_hi` = `2223479865927850255813892016065981318` * `3893516874537202652854811665266376704` = `108153246514922295912633657368510464 * (31 [XHI upper-bit XORs] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 108153246514922295912633657368510464 * 36` g/win (Table 2.1).
- `p1_bool_inc_hi` = `2223479865927850255813892016065981318` * `1107237355624539081843030486966861824` = `20130567616557941165583902403723264 * 55 [bool_inc29] + 951469726310470100268724781056 * 59 [bool_inc31]` g/win (Table 2.1).
- `p1_bool_s01_wire` = `2223479865927850255813892016065981318` * `665222740446890351655231530140172288` = `2596148429267413814265248164610048 * 256 + 951160241300648755200000000000 * 640` g/win (Table 2.1).
- `p2_ctrl_wb_frame_direct` = `7794909096400347178233480817367494` * `22296309769430641225885469847139953714831` = `3 * 4016378703716925912939720746495966707736 (dc) + 3 * 3395908319289141344297486692768026728768 (wb) + 59448700412439454173847529347973405319 (caller-side call-frame mux)` g/win (Tables 2.4, 4.1, 4.2; covers caller-side frames listed in Table 4.2 only and excludes `compress47_reg` internals billed exclusively in `target_compressions`).
- `p2_bool_k6_lo10` = `7794909096400347178233480817367494` * `43577114239593238718791436520652800000000` = `1379285190484151625790259200000000 * 1536 [prep_p2_k6_cv1] + 353097008763942816202306355200000000 * 128 [bool_S0_64+bool_S1_64] + 5649552140223085059236901683200000000 * (7618 [bool_r47_k6_lo10_step] + 62 [2*bool_ne32_0] + 4 [bool_xor4_sh6] + 14 [bool_add4] + 7 [bool_inc5]) = 1379285190484151625790259200000000 * 1536 + 353097008763942816202306355200000000 * 128 + 5649552140223085059236901683200000000 * 7705` g/win (Table 2.2).
- `p2_bool_lo10_hdr` = `7794909096400347178233480817367494` * `19717149202280977569104219143381157150720` = `19816230354051233737793185068724781056 * (116 [bool_ctz32_const] + 80 [bool_clr_bit32] + 31 [bool_ne32_0] + 35 [bool_inc19] + 27 [bool_add6] + 7 [bool_add4_c] + 102 [bool_r47_lo10_rec_m6] + 597 [bool_r47_r16_lo10_hdr]) = 19816230354051233737793185068724781056 * 995` g/win (Table 2.2).
- `p2_bool_mlin_s1` = `7794909096400347178233480817367494` * `33073288460911509108376825879701659582464` = `19816230354051233737793185068724781056 * (141 [r47v6_minv_w0] + 78 [live minterm ANDs] + 240 [global CSE ORs] + 57 [bool_add23_5] + 972 [tree ORs] + 181 [tree ANDs]) = 19816230354051233737793185068724781056 * 1669` g/win (exhaustive worst-case `max(pb0=1669, pb1=1611) = 1669`, Table 2.2).
- `p2_bool_mlin_s2` = `7794909096400347178233480817367494` * `10334614549435337886494484384333252526080` = `78292534465419226412837002911615549440 * (121 [max per-bucket S2 OR+AND] + 1 [bool_lfsr4] + 3 [bool_eq4_1] + 7 [bool_inc5]) = 78292534465419226412837002911615549440 * 132` g/win (Table 2.2).
- `p2_bool_w17_kill` = `7794909096400347178233480817367494` * `8365707642916316507650467694681484427264` = `3388297951768455450648225068724781056 * (32 [w0^K at hit] + 35 [bool_inc19] + 74 [bool_add_hi16] + 469 [sa1] + 632 [se1] + 949 [w2] + 278 [s0+eq]) = 3388297951768455450648225068724781056 * 2469` g/win (Table 2.2).
- `preprocessing_path_witness_generation` = `1218268516546656` g = `3 * 52261543206718 (dc) + 3 * 337191188036608 (wb) + 49910322816678 (49 internal p0_* frames)` (Table 2.3B; combined with stock `p0_*` categories = B_P0_TOT = 452,847,700,910,366,496,502 g (sum of 10-stage p0_* adder/XOR/AND/mux rows) in `preprocessing_log2` & `B_TOTAL`).
- `top_level_dispatcher` = `5009` g = `768 + 768 + 288 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5009` (Table 2.3).

### Table 2.1: Phase-1 2-Input Boolean Gate Lowering (`r47_p10_v6.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `bool_r47_u20_step` (`p1_bool_u20_dfs`) | `4*(2 XOR+2 AND+1 OR)+2 AND+2*(AND+XOR)` | `10 XOR+12 AND+8 OR` | **`30`** |
| `bool_r47_u19_step` (`p1_bool_u19_dfs`) | `2*12+2*12+6+8+10+1+13` | `38 XOR+35 AND+13 OR` | **`86`** |
| `XHI(W,V,BB,MH)` (`p1_bool_xor_hi`) | Constant bit `b` flip (`0 g` NOT) + `<=31` upper-bit XORs + `lfsr5(1)+eq5_1(4)` | `<=31 + 1 + 4 = 36` | **`36`** |
| `bool_lfsr5` / `bool_eq5_1` | `x^5+x^3+1` / `==1` | `1` / `4` (`period=31`) | **`1 / 4`** |
| `bool_inc29` / `bool_inc31` (`p1_bool_inc_hi`) | Non-wrapping `(x+1)` (`2*n-3`) | `55` / `59` | **`55 / 59`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_s01_wire`) | Wire-rotation `ROTR` | `32*2 = 64` XOR | **`64`** |

### Table 2.2: Phase-2 32-Bit `lo10` + Global-CSE Guard-Tree S1 + Per-Bucket S2 + `bool_w17` Lowering (`r47_p10_v6.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `prep_p2_k6_cv1` (`p2_bool_k6_lo10`) | `24` 64-bit bitwise ripple ops | `24*64 = 1,536` | **`1,536`** |
| `bool_r47_k6_lo10_step` (`p2_bool_k6_lo10`) | `119` 64-lane bitwise ops + `2` scalar XORs (`R[0..9]==0`, `L=56`) | `119*64+2 = 7,618` | **`7,618`** |
| `bool_xor4_sh6` / `bool_add4` / `bool_inc5` | `4` XOR / `1 HA+2 FA+1 XOR` / `2*5-3` | `4 / 14 / 7` | **`4 / 14 / 7`** |
| `bool_ctz32_const` / `bool_clr_bit32` / `bool_ne32_0` | `26 OR+90 MUX` / `16 dec+32+32` / 32b OR-tree | `116 / 80 / 31` | **`116 / 80 / 31`** |
| `bool_add6` / `bool_add4_c` / `bool_r47_lo10_rec_m6` | `1 HA+5 FA` / `3 HA+1 XOR` / scalar causal `(m,em,cA10,cB10)` | `27 / 7 / 102` | **`27 / 7 / 102`** |
| `bool_r47_r16_lo10_hdr` (`p2_bool_lo10_hdr`) | `88 [S0/S1 hi22]+64 [mc_hi]+437 [CSA/rip 10..31]+8 [pmask]` | `88+64+437+8 = 597` | **`597`** |
| `r47v6_minv_w0` + `r47v6_mlin_pb0/1` S1 (`p2_bool_mlin_s1`) | `141 XOR [minv_w0]+78 AND [live minterms]+240 OR [global CSE]+57 [add23_5]+972 OR+181 AND` (`pb0=1669/dc=183`, `pb1=1611/dc=182`) | `max(pb0,pb1) = 1669` | **`1,669`** |
| `r47v6_mlin_pb0/1` Per-Bucket S2 (`p2_bool_mlin_s2`) | Worst-case bucket `121` OR+AND (`<= 21` cls) + `lfsr4(1)+eq4_1(3)+inc5(7)` | `121+11 = 132` | **`132`** |
| `bool_add_hi16` / `bool_r47_w17_kill` (`p2_bool_w17_kill`) | `2+70+2=74` / `469 [sa1]+632 [se1]+949 [w2]+278 [s0+eq]` (+`32` w0^K + `35` inc19) | `74 / 2,328` (`2,469` total) | **`74 / 2,328`** |
| `bool_inc19` / `bool_add23_5` | `2*19-3` / `1 HA+4 FA+17 HA+1 XOR` (`> B_det = 1,083,529`) | `35 / 57` | **`35 / 57`** |

### Table 2.3: Exact Lowering of `top_level_dispatcher` (`5,009` g)
| Lowered Operation (`r47_p10_v6_attack` + boundaries) | Basis | Gates |
|---|---|---:|
| `g_coin0..7`, `g_rng_ctr_0..3`, `g_ncores/found` write-enables | `768 + 768 + 288` | `1,824` |
| Calls + checks (`preprocess_select_path_and_witness`, `phase1_collect_routeB_cores`, `phase2_online_r47`) | `99+162+99+162+198` | `720` |
| `phase1_collect_routeB_cores` + `phase2_online_r47` loop boundaries | `1,343 + 1,122` | `2,465` |
| **Total `top_level_dispatcher`** | `768+768+288+99+162+99+162+198+1343+1122` | **`5,009`** |

### Table 2.3B: Phase-0 Generator (`preprocess_select_path_and_witness()`, B_P0_TOT = 452,847,700,910,366,496,502 g (sum of 10-stage p0_* adder/XOR/AND/mux rows), `preprocessing_path_witness_generation = 1,218,268,516,546,656` g)
| Phase-0 Stage | Max Execs | `dc`/ex | `wb`/ex | `mem R/W` | Total Gates |
|---|---:|---:|---:|---:|---:|
| `P0a_prop_iter` | `292,074,553,344` | `36` | `1,024` | `0`/`0` | `5,045,879,983,570,944` |
| `P0b_bt_step` | `4,563,664,896` | `10` | `512` | `16`/`32` | `1,397,382,800,247,619,584` |
| `P0c_leaf_load_eqs` | `4,831,838,209` | `110` | `1,024` | `64`/`128` | `5,918,132,828,914,140,604` |
| `P0d_gauss_rref` | `4,831,838,209` | `8,400` | `6,144` | `10,240`/`4,224` | `442,391,617,715,675,755,028` |
| `P0e_lin_comb_out` | `2,281,701,376` | `66` | `128` | `32`/`1` | `474,066,352,286,466,048` |
| `P0f_ht_probe` | `2,151,677,952` | `200` | `384` | `192`/`4` | `2,654,588,215,310,155,776` |
| `P0g_sched_scan` | `16,777,216` | `48` | `512` | `16`/`8` | `2,551,336,738,488,320` |
| `P0h_sg_dp_and_w22` | `525,280` | `1,040` | `16,640` | `768`/`512` | `4,265,870,887,483,520` |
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
| `p2_ctrl_wb_frame_direct` | `3*4,016,378,703,716,925,912,939,720,746,495,966,707,736 (dc) + 3*3,395,908,319,289,141,344,297,486,692,768,026,728,768 (wb) + 59,448,700,412,439,454,173,847,529,347,973,405,319 (6 Phase-2 caller-side frames in Table 4.2; excl. compress47_reg internals)` | `22,296,309,769,430,641,225,885,469,847,139,953,714,831` |

- **Strictly Disjoint Partition:** All `84` `LOCAL_NOINLINE` call-frame events partition pairwise-disjointly (`3` top-level + `49` Phase-0 + `26` Phase-1 + `6` Phase-2); all `6` calls/win to `compress47_reg` are billed exclusively in `target_compressions` at `N_47 = 82,533` g/call.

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

## 4. Exact Phase-2 Accounting (`B_WIN_P2_TOT = 138,513,997,295,085,540,369,365,541,864,876,865,503,539` g/win = `6.8413` g/exp-draw = `41,048.7` g/`W[16]`-match)

### Table 4.1: Phase-2 Per-`119*2^127`-Draw Window Breakdown (Disjoint From `target_compressions`)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `25,964,653,612,611,103,996,967,813,210,177,554` | `10,141,823,847,403,350,635,225,190,236,288` | `0` | `6,948,102,641,031,797,010,637,624,326,999,771,039` |
| `A2a_b0_raw_cv1` | `5,192,296,858,534,827,628,530,496,329,220,096` | `12` | `4,096` | `0` | `619,773,322,222,151,165,051,914,163,841,027,538,944` |
| `A2b_acc_cv1_prep` | `1,379,285,190,484,151,625,790,259,200,000,000` | `6` | `1,088` | `1,536` | `11,897,714,053,116,291,924,066,775,859,200,000,000` |
| `A2c_jo_prep` | `353,097,008,763,942,816,202,306,355,200,000,000` | `2` | `384` | `128` | `1,035,986,623,713,408,222,737,566,846,156,800,000,000` |
| `A3a_k6_lo10_uh` | `5,649,552,140,223,085,059,236,901,683,200,000,000` | `3` | `13` | `7,705` | `43,800,977,743,149,578,464,263,698,749,849,600,000,000` |
| `A3b_lo10_hit_hdr` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `2` | `52` | `995` | `22,927,378,519,637,277,434,626,715,124,514,571,681,792` |
| `A3b_mlin_s1` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `184` | `61` | `1,669` | `47,638,217,771,139,165,905,654,816,905,214,373,658,624` |
| `A3d_s2_bkt` | `78,292,534,465,419,226,412,837,002,911,615,549,440` | `3` | `9` | `132` | `13,153,145,790,190,430,037,356,616,489,151,412,305,920` |
| `A4a_k1562_w17_kill` | `3,388,297,951,768,455,450,648,225,068,724,781,056` | `23` | `65` | `2,469` | `9,260,218,302,183,188,746,621,599,112,824,826,626,048` |
| `A4b_confirm_full` | `94,447,329,657,392,904,273,920,000,000` | `34` | `3,840` | `0` | `4,705,743,752,849,944,062,543,790,080,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### Table 4.2: Phase-2 `LOCAL_NOINLINE` Caller-Side Call-Frame Accounting (`6` Callees; Excludes `compress47_reg` Internals)
| Callee | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r47v6_mlin_pb0 / r47v6_mlin_pb1` | `1` | `64` | `0` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `3` | `59,448,691,062,153,701,213,379,555,206,174,343,168` | run_subwindow_r47 (mutually exclusive 1 call per lo10 hit, K_f=1, W_r=0 -> 3 g/call) |
| `confirm_candidate_r47` | `1` | `1120` | `32` | `94,447,329,657,392,904,273,920,000,000` | `99` | `9,350,285,636,081,897,523,118,080,000,000` | run_subwindow_r47 (K_f=1, W_r=32 -> 99 g/call) |
| `compress47_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r47 (hl, hr; caller-side frame only; body billed in target_compressions) |
| `run_subwindow_r47` | `1` | `96` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | run_window_r47 (2^70 sub-windows of 2^42 raw B_0) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 |

- **Phase-2 `LOCAL_NOINLINE` callees (`6`):** `r47v6_mlin_pb0`, `r47v6_mlin_pb1`, `confirm_candidate_r47`, `compress47_reg`, `run_subwindow_r47`, `run_window_r47`. (`r47v6_minv_w0` is `ALWAYS_INLINE` with `0` call-frame gates.)

### Table 4.3: Phase-2 Stock Integer & Target-Compression Categories
| Ledger Category ID (`u64` variables/functions named; `compress47_reg` internals excluded) | Per-Win Count | Unit Cap | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `4,523,274,947,557,046,617,617,853,755,357,659,136` | `154` | `696,584,341,923,785,179,113,149,478,325,079,506,944` |
| `p2_int32_and` | `3,892,289,407,339,201,746,495,465,379,103,506,432` | `32` | `124,553,261,034,854,455,887,854,892,131,312,205,824` |
| `p2_int32_equal` | `188,894,659,314,785,808,547,840,000,000` | `63` | `11,900,363,536,831,505,938,513,920,000,000` |
| `p2_int32_not_equal` | `2,077,841,252,462,643,894,026,240,000,003` | `63` | `130,903,998,905,146,565,323,653,120,000,189` |
| `p2_int32_or` | `2,705,201,774,869,395,099,695,555,284,368,883,733` | `32` | `86,566,456,795,820,643,190,257,769,099,804,279,456` |
| `p2_int32_select` | `13,143,164,098,037,958,508,641,511,058,440,192` | `96` | `1,261,743,753,411,644,016,829,585,061,610,258,432` |
| `p2_int32_subtract` | `366,245,461,912,441,588,713,587,205,778,440,192` | `154` | `56,401,801,134,516,004,661,892,429,689,879,789,568` |
| `p2_int32_ucompare` | `737,673,465,341,143,793,362,408,043,437,883,393` | `125` | `92,209,183,167,642,974,170,301,005,429,735,424,125` |
| `p2_int32_xor` | `2,664,027,244,146,434,564,281,845,959,249,362,968` | `32` | `85,248,871,812,685,906,057,019,070,695,979,614,976` |
| `p2_int64_add` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s2v_hi, g_sub_n_k1562 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47] | `5,517,140,761,936,606,503,161,036,800,000,002` | `314` | `1,732,382,199,248,094,441,992,565,555,200,000,628` |
| `p2_int64_equal` [u64: hi, lim_hi, lo in phase2_online_r47] | `2` | `127` | `254` |
| `p2_int64_ucompare` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s2v_hi, g_sub_n_k1562 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47] | `20,771,722,890,086,994,250,080,382,730,895,362` | `253` | `5,255,245,891,192,009,545,270,336,830,916,526,586` |
| `target_compressions` (`compress47_reg`, billed exclusively here) | `6` | `82,533` | `495,198` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`138,513,997,295,085,540,369,365,541,864,876,865,503,539`** (`x R47_G_WIN = 1,079,704,017,494,235,362,686,170,152,692,273,479,141,835,195,771,330,162,267,198,460,922,720,561,266` g = `2^233.070813 D_47`) |

- **Grand Total Reconciliation (`B_TOTAL`):** `B_P0_TOT (452,847,700,910,366,496,502) + P1_G_WIN (2223479865927850255813892016065981318) * B_WIN_P1 (96,766,384,840,817,982,819,245,220,478,360,495,910) + R47_G_WIN (7794909096400347178233480817367494) * B_WIN_P2_TOT (138,513,997,295,085,540,369,365,541,864,876,865,503,539) + top_level_dispatcher (5,009)` = **`1,294,862,125,886,420,092,543,416,322,736,325,967,473,214,302,831,362,583,573,358,632,392,362,472,157` gates** => `time_log2 = 233.332975753165`.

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

### 5.2 Declared `H4_r47_v6 = 217.509570 b` (`H4-phase1-core`, `FORTRESS-4B`) & Fixed-Bound Sensitivity
Charging exact 8-eq S4 (`215.678072 b`) + `96x2,048` (`211.1B`-leaf, `6a32f9135ce51f2d2ad0966a4cfc8b14655e5f48a63765fa8d8eebbb929e1e0a`) full-32b `eq19` assay (`49,863/49,152`, `rat=1.014465`) + `1.6T` `L7 eq12` Wilson99 (`+0.831498 b`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec` -> `H4_BASE_B = 216.509570 b`) + declared floor `rho_chain_eff >= 0.50` (`+1.000000 b`) gives **`H4_r47_v6 = 217.509570 b`** (`lam_LCB = 9.400000`, `P(N >= 1) >= 0.999917275934`). Primary endpoint **`p_os99_288 = 0.579897`** supplies claimed `success_probability = 0.39`.

**Table 5.1A — `H4` Transfer Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`):**
| `H4` Scenario (`Delta_P1` Above `216.5096 b`) | True `H4` | Primary `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`216.2945 b`) | `216.2945 b` | `0.5799` | `0.6048` | `0.6972` | `PASS >= 0.39` | `233.1896 b` |
| `1.6T L7 W99` Baseline (`216.5096 b`) | `216.5096 b` | `0.5799` | `0.6048` | `0.6972` | `PASS >= 0.39` | `233.2078 b` |
| **SUBMITTED FLOOR (`rho_chain_eff=0.50`, `+1.0000 b`, `lam_LCB=9.4000`)** | `217.5096 b` | `0.5799` | `0.6047` | `0.6971` | `PASS >= 0.39` | `233.3330 b` |
| **FORTRESS-4B stress (`+4.0000 b` above baseline)** | `220.5096 b` | `0.4008` | `0.4180` | `0.4819` | `PASS >= 0.39` | `234.4461 b` |
| **Crossing primary `p_os99_288 < 0.39` (`+4.0745 b`, exact `+4.0740 b`)** | `220.5841 b` | `0.3899` | `0.4066` | `0.4687` | `BELOW-0.39` | `234.4923 b` |
| **Crossing `p_os99_strat < 0.39` (`+4.1830 b`, exact `+4.1825 b`)** | `220.6926 b` | `0.3739` | `0.3899` | `0.4495` | `BELOW-0.39` | `234.5613 b` |
| Severe stress `rho_chain_eff=1/32` (`+5.0000 b`) | `221.5096 b` | `0.2576` | `0.2687` | `0.3097` | `BELOW-0.39` | `235.1372 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`, Widened `<= -0.8181 b` Margin):**
| Online Departure | Primary `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.5799` | `0.6047` | `0.6971` | `0.5616` | `PASS >= 0.39` | `233.3330 b` |
| Online `-0.5000 b` (`0.707x`) | `0.4596` | `0.4869` | `0.5722` | `0.4451` | `PASS >= 0.39` | `233.7610 b` |
| Online `-0.7500 b` (`0.595x`) | `0.4043` | `0.4313` | `0.5094` | `0.3916` | `PASS >= 0.39` | `233.9824 b` |
| **Just past primary `p_os99_288 < 0.39` (`-0.8186 b`, exact `-0.8181 b`)** | `0.3899` | `0.4166` | `0.4925` | `0.3776` | `BELOW-0.39` | `234.0439 b` |
| **Just past `p_os99_strat < 0.39` (`-0.9471 b`, exact `-0.9466 b`)** | `0.3638` | `0.3899` | `0.4612` | `0.3523` | `BELOW-0.39` | `234.1598 b` |
| Online `-1.0000 b` (`0.500x`) | `0.3534` | `0.3792` | `0.4486` | `0.3423` | `BELOW-0.39` | `234.2078 b` |
| Drop all 8 public-seed runs (`H12`, `0.0000 b`) | `0.5799` | `0.6047` | `0.6971` | `0.5616` | `PASS >= 0.39` | `233.3330 b` |

### 5.3 Live Compiled-C99 `2.35B`-Draw Guard-Tree Audit (`H1`/`H2`), `288`-Core Panel (`H3`/`H5`/`H6`), Exact `H11`, & `NOT_FEASIBLE_AT_CAP` Scope
- **Exact `2^22` Guard-Tree Census + `2.35B`-Draw (`160` Real Acc `CV_1`s x `14,680,064` Draws = `2,348,810,240` Draws) Live Audit (Participant-Run Receipt `9224f75b6a87428522689a95b3f568127fe091466f19d985973c95462282ffec`):**
  1. **Exact `2^22 = 4,194,304` Census (`R[0..9]==0`) Through `r47v6_mlin_pb0/1`:** **`ex_k1562 = 715,810 (0.17066240 -> 715,810 / 2^32)`**, `ex_bad = 0`, `ex_s2v_hi = 1,090,379 (mean_s2v = 3.899499/lo10)`, `fn = 0 / 9,311` (`50M` planted check).
  2. **2.35B-Draw Census (`610` raw -> `160` acc `CV_1`s, `bad = 0`):** `LO10 = 2,293,242 (p=0.000976342, mean=14332.76, Fano=0.605, max=14,652)`; `S2V_HI = 595,801 (mean_hi=3723.76, mean_s2v/lo10=3.897109, Fano=0.255, max_hi=3,815)`; `K1562 = 391,411 (mean=2446.32, Fano=0.971, max=2,577, p_K|lo10=0.17068020, rat=1.000104)`; `W[17]'` bit uniformity: `max_|z| = 2.8084`.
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

### 5.5 Eight Pure-Python Deterministic Public-Seed Experiments (`H12-public-seed-replication`, `65,334 B <= 65,536 B`, Byte-Identical x2, `probability_inference: none`, `0.0000 b` Sensitivity)
Verbatim Trial-0 observations under `sha256-r47-prefix-v1` (`target_config_sha256=226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`):
1. `r47-p10-v6-consistency` (`24c9ea26f882bd737be4aad6db000fa66111f810b4408ce736177cf932c69bf3`, H11 `168/256`): `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f21_f20_f19_ok":1,"f18_to_f14_ok":1,"f13_f12_cnt":36,"f10_f11_k6_ok":1,"h4_exact_b":215.678072,"g_r16_hdr":597,"g_w17_kill":2328,"bern_xor_e3":28.41,"bern_k1562_e4":9.26,"all_kat_ok":1}`
2. `r47-p10-v6-fips-s33-witness` (`b70d6d041f8544853dda5a880ffa15da161e8cf511dd90c825472ce07348b944`, 8b `22` pairs, `backsolve=22/22`): `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":1449,"p2_prefix_hits":362,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. `r47-p10-v6-h1h2-h3-smc` (`46c7629caab9168556f55d251ab55c71f725cbf1f490b75098157017a615534a`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":1,"smc_f32_47r":0,"smc_pool_b":28.0,"h1_col24":123,"h1_hit16":2,"h1_hit12":24,"h2_m17_cnt":740,"h2_f32_cnt":4057,"h2_joint_cnt":83,"h2_exp_prod":91.62,"h2_cp99_rat_lo":0.4946,"complete":1}`
4. `r47-p10-v6-h4-eq19-live` (`a1c153422be3aec932a065f2ded0fe7416d9ae5f21867b5e8728166e3917a86e`, `4,336` outers/arm, `lo6 rho=0.98746`, `lo8 rho=0.97859`): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":1052,"q_lo6":1053,"rho_lo6":0.99905,"lcb99_lo6":0.90344,"prod_lo8":271,"q_lo8":264,"rho_lo8":1.02652,"lcb99_lo8":0.8398,"n_bridge_fail":0,"complete":1}`
5. `r47-p10-v6-iv-to-s10-binding` (`cec1d9b2585af77b394736b8239f506f72c7aba088702845ccfe3b2328a8a72d`, `8,192/8,192` `lo10+K=1,562` binding): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k1562_rec_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `r47-p10-v6-h6-panel-provenance` (`dd5e4a9a28bfe903e5799115b34331f7875e80e2e9aa4c2dfb7be75495f3778a`, 255-trial two-arm `A:3/510` vs `R:5/504`, `biject_err=0`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.579897,"p_os99_strat":0.604713,"p_eb99_bg1":0.69711,"coh_min_p_os99":0.561644,"anova_F":0.289013,"tost90_b":0.052711,"f32_given_47r":0.123073,"live_cores":6,"live_r47_hits":0,"live_biject_err":0,"live_p_mean_e9":0.0,"complete":1}`
7. `r47-p10-v6-h8-h10-census` (`aca8125cc215bea1f00fbd5ac5109256c1fb35addc8d4000deb09adab207411a`, `4,088` w21, `u20=339,476`, `u19=462,679`, `xor=164,574`, `S2V=67,384/16,384`, `K1562=2,766/16,384`, `trips_det=0/256`): `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":169520,"u19_steps":230936,"xor_steps":82054,"eq19_hits":0,"lo10_samples":64,"mitm_s2v_trigs":230,"mitm_k1562_trigs":15,"eq8_kat_ok":1,"trips_det":0,"complete":1}`
8. `r47-p10-v6-h1-gen-balance` (`e4fcf97c9bdfc42e8bd3607135f358e68d7448ce7fe85af23a7a574aeaeff44f`): `{"n_p1":1024,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":111,"max_bit_dev":0.04883,"max_pair_dev":0.04167,"col16":2,"col24":0,"bal_eps_b":0.1483,"bal_margin_rem_b":2.3517,"bal_bound_ok":1}`

---

## 6. Measured Freestanding Compilation, Compiled Object & Stack Memory Receipt, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Toolchain & Artifacts (Participant-Run):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` | target `x86_64-linux-gnu` | flags `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r47_p10_v6.c -o r47_p10_v6.o` -> `PASS`; `r47_p10_v6.c` SHA-256 `af6ca9fcbef1297a0ff52f023b7761278a8dd1971a419b85d78552753828f1cf` (`237,070` B); `r47_p10_v6.o` SHA-256 `dc40e1e107a5d9f0a35c91578122a530c0406fb9b51db3f10e12a7eec5178605` (`602,392` B); `r47_p10_v6.su` SHA-256 `a289fedf09c3608a70ed9dbd4a8b3489269b583592c96fa6d2b0ef5c3cd8138d`; `nm -u` EMPTY (`0` undefined symbols); `objdump -d`: `0` varshifts; `0 B` `.rodata*`/`.data`/`.eh_frame`; `0` local arrays.
- **Call-Path Stack Derivation (`.su`):** max fn stack `2,224` B; deepest acyclic chains `P0 = 1,656` B, `P1 = 8,856` B, `P2 = 6,160` B (conservatively summing both `r47v6_mlin_pb0` + `r47v6_mlin_pb1` + `confirm_candidate_r47` + `compress47_reg`), plus `512 B` guard + `512 B` live scalar register state = `9,880` B, rounded up to `10,240` B.
- **Live Compiled C KAT:** `P0_DERIVED ca=000d0000 ce=00050000 w22=51c124be w23=ab504340 sg=196608 dt=1.9296 || LIVE_R47_V6_C_KAT_PASS p0_zero_magic=1 p0_dt=1.930s w17_5k_hit_miss=0 lo10_29M_hits=28607 k1562_hits=4896 fn_10k=0`.
```text
r47_p10_v6.o  :
section                size   addr
.text                554591      0
.data                     0      0
.bss                 263392      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                818054
```
| `.bss` Region (`r47_p10_v6.o`) | Exact Bytes |
|---|---:|
| Single fixed Phase-0 union bank (`g_p0_union[65536]`, `256 KiB`, `ab=16`, billed in `p0_mem_read_ab16`/`p0_mem_write_ab16`) | `262,144` B |
| Phase-0 derived runtime scalars (`g_p0_*`) | `536` B |
| Coins `g_coin0..7` (`32 B`) + 256-bit CTR `g_rng_ctr_0..3` (`32 B`) | `64` B |
| Single-core registers `g_c_*` + `g_ncores`, `g_p1_found_core` | `104` B |
| Phase-1 outer/DFS scalars `g_p1_*`, `g_o_*` | `120` B |
| Phase-1/2 cap/status counters + output buffers `g_r47_out_m0/m1[128]` | `408` B |
| ELF alignment padding | `16` B |
| **Total `.bss` (Phase 1/2 `0 B` RAM tables)** | **`263,392` B** |

- **Unified Peak Memory (counts live scalar register working state in the bytes; omits OS/process loader outside freestanding ELF object):** `.text = 554,623` B + `.data = 0` B + `.bss = 263,392` B + `.note.gnu.property = 32` B + stack-and-live-state `10,240` B = **`828,287` B (808.9 KiB) `<= 1,048,576` B** (**`+220,289` B = `+215.1` KiB headroom**) => **`memory_log2_bytes = 20`**. (Full `.su` table & `.c`/`.o`/`.su` preserved in sibling `_extras/R47_V6_COMPILED_MEMORY_RECEIPT.md`.)

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47 v6 (Schedule S4 FORTRESS-4B, Zero-Hardcoded-Target Exhibited Phase-0 + Lazy-nw19/Hierarchical-w21 Phase-1 + Zero-RAM 32b lo10 Global-CSE 4-Level Guard-Tree S1 + Per-Bucket S2 + bool_w17 Phase-2): D_47=74473, N_47=82533, M_proc=1, B_P0_TOT=452847700910366496502 (preprocessing_path_witness_generation=1218268516546656), P1_WIN=2^100, P1_G_WIN=2223479865927850255813892016065981318, B_WIN_P1=96766384840817982819245220478360495910, B_pre=215158108392184729857246170044052488331379107060032421306160171469641905882 (2^230.743646 D_47), R47_G_WIN=7794909096400347178233480817367494, WIN_P2_EXP_DRAWS=119*2^127, CAP_G1=3, target_compressions=46769454578402083069400884904204964, B_WIN_P2_TOT=138513997295085540369365541864876865503539, B_online=1079704017494235362686170152692273479141835195771330162267198460922720561266 (2^233.070813 D_47), top_level_dispatcher=5009, B_TOTAL=1294862125886420092543416322736325967473214302831362583573358632392362472157, time_log2=233.332975753165, memory_log2_bytes=20 (828287 B <= 1048576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean circuit basis (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g, w-bit write-enable=3*w g, 1-hot decode=3g/site, universal K_f-site LOCAL_NOINLINE call frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call; Phase-0 addressed_memory_caps (width=32, address_bits=16, single fixed bank g_p0_union[65536]): read=3*32*65535=6291360g, write=2*65535+3*32*65536=6422526g.
[LEDGER-CITE:PREPROC_PATH_SETUP] Exhibited zero-hardcoded-target preprocess_select_path_and_witness(void) under enforced bounds (P0_CAP_SOLVE_CALLS=1,048,576, P0_CAP_JOINT_CALLS=65,536, P0_CAP_COLLECT_CALLS=64, P0_CAP_D13_HITS=16, P0_CAP_SG_CALLS=16,384, P0_BT_SOLVE_MAX=4,096+1, P0_PROP_MAX=64+1, P0_HT_N=16,384+1, P0_HT_PROBE_MAX=64+1): preprocessing_path_witness_generation = 3*52261543206718 (dc) + 3*337191188036608 (wb) + 49910322816678 (49 internal p0_* frames) = 1218268516546656 g (decode + mux); total B_P0_TOT = 452847700910366496502 g (sum of 10-stage p0_* adder/XOR/AND/mux rows + preprocessing_path_witness_generation) summed into preprocessing_log2 & B_TOTAL.
[LEDGER-CITE:TARGET_COMP] Phase-2 target_compressions = 2 * R47_CAP_G1 (6) * R47_G_WIN (7794909096400347178233480817367494) = 46769454578402083069400884904204964 exact compress47_reg calls billed exclusively at N_47=82533 g/call (0 compress47_reg internals in p2_* or p2_ctrl_wb_frame_direct).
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
[LEDGER-CITE:P2_int32_add] Phase-2 per-window int32_add = 4523274947557046617617853755357659136 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_and] Phase-2 per-window int32_and = 3892289407339201746495465379103506432 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_equal] Phase-2 per-window int32_equal = 188894659314785808547840000000 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 per-window int32_not_equal = 2077841252462643894026240000003 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_or] Phase-2 per-window int32_or = 2705201774869395099695555284368883733 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_select] Phase-2 per-window int32_select = 13143164098037958508641511058440192 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=96 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_subtract] Phase-2 per-window int32_subtract = 366245461912441588713587205778440192 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 per-window int32_ucompare = 737673465341143793362408043437883393 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=125 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_xor] Phase-2 per-window int32_xor = 2664027244146434564281845959249362968 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_add] Phase-2 per-window int64_add = 5517140761936606503161036800000002 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=314 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_equal] Phase-2 per-window int64_equal = 2 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=127 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 per-window int64_ucompare = 20771722890086994250080382730895362 x R47_G_WIN (7794909096400347178233480817367494), unit_cap=253 (excluding compress47_reg internals).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v6.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == af6ca9fcbef1297a0ff52f023b7761278a8dd1971a419b85d78552753828f1cf` (`237,070` bytes).

```c
/* r47_p10_v6.c: freestanding pure-FIPS R=47 v6 attack (single bank g_p0_union[65536], lazy-nw19 DFS, 32b lo10 + zero-stock fused K=1562 + bool_w17) */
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
#define R47_CV_BDET_S2V_HI 1083529u
#define R47_CV_BDET_K1562 262144u
#define R47_CV_BDET_W17 262144u
#ifndef R47_SUB_CAP_ACC
#define R47_SUB_CAP_ACC 1168300000000ULL
#define R47_SUB_CAP_LO10 16785000000000000ULL
#define R47_SUB_CAP_S2V_HI 4420000000000000ULL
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
typedef struct { u64 e_l3, e_l4, e_l5, ce28; u32 e_mid0, e_hi_lo6, e_hi_top4, mode; } r47v6_p2k6_t;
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
ALWAYS_INLINE r47v6_p2k6_t prep_p2_k6_cv1(u32 e_mid0,u32 e_hi_seg,u32 mode){const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL,L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 el=e_hi_seg&63u,et=(e_hi_seg>>6u)&15u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 c1=L0&W64(el>>0u),bp_t1=L1^W64(el>>1u),c2=(L1&W64(el>>1u))|(bp_t1&c1),bp_t2=L2^W64(el>>2u),c3=(L2&W64(el>>2u))|(bp_t2&c2),bp_t3=L3^W64(el>>3u),e3=bp_t3^c3,c4=(L3&W64(el>>3u))|(bp_t3&c3),bp_t4=L4^W64(el>>4u),e4=bp_t4^c4,c5=(L4&W64(el>>4u))|(bp_t4&c4),bp_t5=L5^W64(el>>5u),e5=bp_t5^c5,c6=(L5&W64(el>>5u))|(bp_t5&c5);
#undef W64
r47v6_p2k6_t P;P.e_l3=e3;P.e_l4=e4;P.e_l5=e5;P.ce28=c6;P.e_mid0=e_mid0;P.e_hi_lo6=el;P.e_hi_top4=et;P.mode=mode;return P;}
ALWAYS_INLINE u64 bool_r47_k6_lo10_step(r47v6_p2k6_t P,u32 p0_u,u32 p1_c,u32 K_sc,u32 eu){const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL,L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 de=P.e_mid0;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 e28=P.ce28^W64(eu>>0u),c29=P.ce28&W64(eu>>0u),e29=c29^W64(eu>>1u),c30=c29&W64(eu>>1u),e30=c30^W64(eu>>2u),c31=c30&W64(eu>>2u),e31=c31^W64(eu>>3u);u64 S0_0=L0^W64(p0_u>>0u),S1_0=P.e_l3^W64(p1_c>>0u),x0=S0_0^S1_0,eq64=~(x0^W64(K_sc>>0u)),c1=S0_0|W64(K_sc>>0u);u64 S0_1=L1^W64(p0_u>>1u),S1_1=P.e_l4^W64(p1_c>>1u),x1=S0_1^S1_1,cA2=(S0_1&S1_1)|(x1&W64(K_sc>>1u)),s1v=x1^W64(K_sc>>1u),cB2=s1v;eq64=eq64&(~(s1v^c1));u64 S0_2=L2^W64(p0_u>>2u),S1_2=P.e_l5^W64(p1_c>>2u),x2=S0_2^S1_2,cA3=(S0_2&S1_2)|(x2&W64(K_sc>>2u)),s2v=x2^W64(K_sc>>2u),k6_t2=s2v^cA2;eq64=eq64&(~(k6_t2^cB2));u64 cB3=s2v|cB2;u64 S1_3=e28^W64(p1_c>>3u),s3v=cA3^cB3,cB4=s3v|cB3,x3=s3v^W64(K_sc>>3u),S0_3=x3^S1_3,cA4=(S0_3&S1_3)|(x3&W64(K_sc>>3u)),m0=(S0_3^L3)^W64(p0_u>>3u),em0=m0^W64(de>>0u),ce1=m0&W64(de>>0u);
u64 S1_4=e29^W64(p1_c>>4u),s4v=cA4^cB4,cB5=s4v|cB4,x4=s4v^W64(K_sc>>4u),S0_4=x4^S1_4,cA5=(S0_4&S1_4)|(x4&W64(K_sc>>4u)),m1=(S0_4^L4)^W64(p0_u>>4u),te1=m1^ce1,em1=te1^W64(de>>1u),ce2=(m1&ce1)|(te1&W64(de>>1u));u64 S1_5=(e30^em0)^W64(p1_c>>5u),s5v=cA5^cB5,cB6=s5v|cB5,x5=s5v^W64(K_sc>>5u),S0_5=x5^S1_5,cA6=(S0_5&S1_5)|(x5&W64(K_sc>>5u)),m2=(S0_5^L5)^W64(p0_u>>5u),te2=m2^ce2,em2=te2^W64(de>>2u),ce3=(m2&ce2)|(te2&W64(de>>2u));u64 S1_6=(e31^em1)^W64(p1_c>>6u),s6v=cA6^cB6,cB7=s6v|cB6,x6=s6v^W64(K_sc>>6u),S0_6=x6^S1_6,cA7=(S0_6&S1_6)|(x6&W64(K_sc>>6u)),m3=S0_6^W64(p0_u>>6u),te3=m3^ce3,em3=te3^W64(de>>3u),ce4=(m3&ce3)|(te3&W64(de>>3u));u64 S1_7=em2^W64(p1_c>>7u),s7v=cA7^cB7,cB8=s7v|cB7,x7=s7v^W64(K_sc>>7u),S0_7=x7^S1_7,cA8=(S0_7&S1_7)|(x7&W64(K_sc>>7u)),m4=S0_7^W64(p0_u>>7u),em4=(m4^ce4)^W64(de>>4u);
u64 S1_8=em3^W64(p1_c>>8u),s8v=cA8^cB8,cB9=s8v|cB8,x8=s8v^W64(K_sc>>8u),S0_8=x8^S1_8,cA9=(S0_8&S1_8)|(x8&W64(K_sc>>8u)),m5=S0_8^W64(p0_u>>8u);u64 eq9=~(((L0^em4)^(cA9^cB9))^W64(((p0_u^p1_c^K_sc)>>9u)&1u)),rng_ok=(P.mode!=0u)?((m5|m4)|m3):(~((m5&m4)&m3));
#undef W64
return (eq64&eq9)&rng_ok;}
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
ALWAYS_INLINE u32 r47v6_minv_w0(u32 R){u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,rD=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,rI=(R>>18u)&1u,rJ=(R>>19u)&1u,rK=(R>>20u)&1u,rL=(R>>21u)&1u,rM=(R>>22u)&1u,rN=(R>>23u)&1u,rO=(R>>24u)&1u,rP=(R>>25u)&1u,rQ=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,rT=(R>>29u)&1u,rU=(R>>30u)&1u;u32 x0=rK^rU,x1=rJ^rL,x2=rM^rO,x3=rA^rC,x4=rB^rD,x5=rE^rI,x6=rP^rR,x7=rQ^rS,x8=rF^rN,x9=rT^x5,x10=rG^x0,x11=rH^rP,x12=rC^x6,x13=rN^x1,x14=x2^x3,x15=rA^x9,x16=rH^rL,x17=x0^x8,x18=x2^x4,x19=rB^rG,x20=rO^x1,x21=rR^x7,x22=x0^x3,x23=x6^x15;u32 x24=rA^x10,x25=rB^rQ,x26=rB^x7,x27=rC^x21,x28=rD^rL,x29=rE^rF,x30=rF^rQ,x31=rG^rS,x32=rI^rT,x33=rJ^x17,x34=rJ^x23,x35=rM^x4,x36=rO^x4,x37=rQ^x12,x38=rR^rT,x39=rU^x4,x40=rU^x13,x41=x1^x11,x42=x3^x9,x43=x8^x10,x44=x8^x14,x45=x9^x11,x46=x18^x33;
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
LOCAL_NOINLINE void r47v6_mlin_pb0(u32 R,u32 w0){u32 _gl=g_p2_cv_s2v_lo,_gh=0u,_h=0u,_w=0u,pm=w0&R,qm=(~w0)&R,um=w0&(~R),vm=(~w0)&(~R);u32 rA=(R>>10u)&1u,rD=(R>>13u)&1u,j=(R>>18u)&1u,M=(R>>20u)&1u,T=(R>>21u)&1u,a=(R>>22u)&1u,O=(R>>23u)&1u,c=(R>>24u)&1u,k=(R>>25u)&1u,y=(R>>26u)&1u,A=(R>>29u)&1u;u32 RA=rA^1u,RD=rD^1u,RI=j^1u,X=M^1u,i=T^1u,d=a^1u,S=O^1u,E=c^1u,D=k^1u,C=y^1u,RT=A^1u;
u32 pA=(pm>>10u)&1u,qA=(qm>>10u)&1u,pB=(pm>>11u)&1u,qB=(qm>>11u)&1u,uB=(um>>11u)&1u,vB=(vm>>11u)&1u,pC=(pm>>12u)&1u,qC=(qm>>12u)&1u,uC=(um>>12u)&1u,vC=(vm>>12u)&1u,pD=(pm>>13u)&1u,qD=(qm>>13u)&1u,uD=(um>>13u)&1u,vD=(vm>>13u)&1u,pE=(pm>>14u)&1u,qE=(qm>>14u)&1u,uE=(um>>14u)&1u,vE=(vm>>14u)&1u,pF=(pm>>15u)&1u,qF=(qm>>15u)&1u,uF=(um>>15u)&1u,vF=(vm>>15u)&1u,pG=(pm>>16u)&1u,qG=(qm>>16u)&1u,uG=(um>>16u)&1u,vG=(vm>>16u)&1u,pH=(pm>>17u)&1u,qH=(qm>>17u)&1u,uH=(um>>17u)&1u,vH=(vm>>17u)&1u,pI=(pm>>18u)&1u,qI=(qm>>18u)&1u,uI=(um>>18u)&1u,vI=(vm>>18u)&1u,G=(pm>>19u)&1u,I=(qm>>19u)&1u,m=(um>>19u)&1u,n=(vm>>19u)&1u,pK=(pm>>20u)&1u,qK=(qm>>20u)&1u,uK=(um>>20u)&1u,vK=(vm>>20u)&1u,pL=(pm>>21u)&1u,qL=(qm>>21u)&1u,uL=(um>>21u)&1u,vL=(vm>>21u)&1u,pM=(pm>>22u)&1u,qM=(qm>>22u)&1u,uM=(um>>22u)&1u,vM=(vm>>22u)&1u,pN=(pm>>23u)&1u,qN=(qm>>23u)&1u,uN=(um>>23u)&1u,vN=(vm>>23u)&1u,pO=(pm>>24u)&1u,qO=(qm>>24u)&1u,uO=(um>>24u)&1u,vO=(vm>>24u)&1u,pP=(pm>>25u)&1u,qP=(qm>>25u)&1u,uP=(um>>25u)&1u,vP=(vm>>25u)&1u,pQ=(pm>>26u)&1u,qQ=(qm>>26u)&1u,uQ=(um>>26u)&1u,vQ=(vm>>26u)&1u,B=(pm>>27u)&1u,L=(qm>>27u)&1u,N=(um>>27u)&1u,b=(vm>>27u)&1u,h=(pm>>28u)&1u,F=(qm>>28u)&1u,uS=(um>>28u)&1u,vS=(vm>>28u)&1u,e=(pm>>30u)&1u,t=(qm>>30u)&1u,uU=(um>>30u)&1u,vU=(vm>>30u)&1u;
u32 PA=pA^1u,QA=qA^1u,PB=pB^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=pC^1u,QC=qC^1u,UC=uC^1u,VC=vC^1u,PD=pD^1u,QD=qD^1u,UD=uD^1u,VD=vD^1u,PG=pG^1u,QG=qG^1u,UG=uG^1u,VG=vG^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,PI=pI^1u,QI=qI^1u,UI=uI^1u,VI=vI^1u,PJ=G^1u,QJ=I^1u,UJ=m^1u,VJ=n^1u,PK=pK^1u,QK=qK^1u,UK=uK^1u,VK=vK^1u,PL=pL^1u,QL=qL^1u,UL=uL^1u,VL=vL^1u,PM=pM^1u,QM=qM^1u,UM=uM^1u,VM=vM^1u,PN=pN^1u,QN=qN^1u,UN=uN^1u,VN=vN^1u,PO=pO^1u,QO=qO^1u,UO=uO^1u,VO=vO^1u,PP=pP^1u,QP=qP^1u,UP=uP^1u,VP=vP^1u,PQ=pQ^1u,QQ=qQ^1u,UQ=uQ^1u,VQ=vQ^1u,PR=B^1u,QR=L^1u,UR=N^1u,VR=b^1u,PS=h^1u,QS=F^1u,US=uS^1u,VS=vS^1u,x=e^1u,QU=t^1u,UU=uU^1u,VU=vU^1u;u32 Z0=qA|RT,Z1=pA|RT,Z2=qN|qO,Z3=uQ|vP,Z4=uN|uO,Z5=uP|vQ,Z6=uP|uQ,Z7=pN|pO,Z8=vP|vQ,Z9=pL|pM,ZA=qL|qM,ZB=uL|uM,ZC=vL|vM,ZD=vN|vO,ZE=pM|qL,ZF=pL|qM,ZG=pB|pC,ZH=pO|qN,ZI=pB|qC,ZJ=pD|qA,ZK=pN|qO,ZL=pP|pQ,ZM=qA|qD,ZN=uL|vM,ZO=pQ|qP,ZP=qB|qC,ZQ=uI|vK,ZR=uM|vL,ZS=qP|qQ,ZT=pA|pD,ZU=pA|qD,ZW=pI|pK;
u32 ZX=pC|qB,ZY=pP|qQ,ZZ=qI|qK,Za=uN|vO,Zb=uK|vI,Zc=uO|vN,Zd=uS|vU,Ze=pK|qI,Zf=vI|vK,Zg=uI|uK,Zh=pI|qK,Zi=uS|uU,Zj=uU|vS,Zk=vS|vU,Zl=pG|qH,Zm=qD|Z1,Zn=pD|Z1,Zo=qG|qH,Zp=qD|Z0,Zq=vG|vH,Zr=pH|qG,Zs=pD|Z0,Zt=uG|uH,Zu=uH|vG,Zv=uG|vH,Zw=pG|pH,Zx=pA|vD,Zy=uU|RT,Zz=vB|RA,Y0=uB|RA,Y1=QA|RT,Y2=pA|uD;u32 Y3=qA|uD,Y4=qA|vD,Y5=uD|Z0,Y6=vU|RT,Y7=PA|RT,Y8=qP|PQ,Y9=uQ|QP,YA=vD|Z0,YB=A|ZJ,YC=pP|QQ,YD=vQ|PP,YE=A|ZM,YF=pN|QO,YG=qN|PO,YH=uO|QN,YI=vO|PN,YJ=pO|VN,YK=uD|Z1,YL=N|Zd,YM=vN|UO,YN=N|Zj,YO=b|Zd,YP=A|ZU,YQ=Z2|ZE,YR=Z6|ZC,YS=Z8|ZB,YT=Z9|ZL,YU=ZA|ZS,YV=h|L,YW=pP|PQ,YX=B|h,YY=qM|VL;u32 YZ=qO|UN,Ya=qP|QQ,Yb=uN|VO,Yc=uQ|PP,Yd=vL|UM,Ye=vQ|QP,Yf=Z3|ZB,Yg=Z4|ZN,Yh=Z7|ZF,Yi=pM|UL,Yj=uL|VM,Yk=N|Zi,Yl=vD|Z1,Ym=b|Zk,Yn=A|ZT,Yo=Z2|ZF,Yp=Z7|ZE,Yq=ZD|ZR,Yr=pB|QC,Ys=uC|QB,Yt=b|Zi,Yu=b|Zj,Yv=Z5|ZC,Yw=Z9|ZY,Yx=qK|vI,Yy=qK|UI,Yz=uI|UK,W0=ZA|ZO,W1=ZE|ZH,W2=ZF|ZH,W3=pI|uK,W4=pI|PK;
u32 W5=pK|uI,W6=pK|VI,W7=pL|QM,W8=qB|PC,W9=qI|vK,WA=qI|QK,WB=uK|QI,WC=uM|PL,WD=vC|PB,WE=vI|VK,WF=vK|PI,WG=Z4|ZR,WH=ZF|ZK,WI=pA|QD,WJ=pB|PC,WK=qL|PM,WL=uC|Zz,WM=uD|QA,WN=N|Zk,WO=vC|QB,WP=vM|QL,WQ=ZD|ZN,WR=ZE|ZK,WS=ZR|Za,WT=qA|PD,WU=L|F,WV=uC|Y0,WW=vD|PA,WX=vU|QS,WY=RD|ZG,WZ=ZN|Zc,Wa=pA|PD;u32 Wb=qB|QC,Wc=qK|uI,Wd=qK|VI,We=qQ|UP,Wf=uC|PB,Wg=uP|VQ,Wh=vC|Y0,Wi=vD|QA,Wj=vI|UK,Wk=ZN|Za,Wl=pK|vI,Wm=pK|UI,Wn=pL|PM,Wo=pM|VL,Wp=pN|PO,Wq=qA|QD,Wr=qL|QM,Ws=qM|UL,Wt=uD|PA,Wu=uI|VK,Wv=uL|UM,Ww=uM|QL,Wx=uO|PN,Wy=uU|PS,Wz=vC|Zz,J0=vL|VM,J1=vM|PL,J2=pI|QK,J3=qI|uK,J4=qN|QO,J5=F|ZP,J6=uK|PI;u32 J7=uU|QS,J8=vO|QN,J9=RD|ZX,JA=ZR|Zc,JB=pQ|VP,JC=uD|Y7,JD=vP|UQ,JE=QD|Z0,JF=RD|ZI,JG=ZB|Zg,JH=ZC|Zf,JI=qQ|VP,JJ=vP|VQ,JK=Z3|ZA,JL=Z5|Z9,JM=Z6|Z9,JN=Z8|ZA,JO=ZB|ZO,JP=ZC|Zb,JQ=ZG|Zo,JR=pI|vK,JS=qG|QH,JT=qI|PK,JU=qO|VN,JV=F|QU,JW=vH|QG,JX=vK|QI,JY=vN|VO,JZ=vU|PS,Ja=RD|ZP,Jb=ZC|ZQ,Jc=ZG|Zl;
u32 Jd=ZX|Zl,Je=pG|QH,Jf=pO|UN,Jg=h|Zy,Jh=uN|UO,Ji=vD|Y1,Jj=vD|Y7,Jk=vH|PG,Jl=PD|Z0,Jm=PD|Z1,Jn=j|Zq,Jo=A|Zx,Jp=RI|Zr,Jq=ZA|ZH,Jr=pQ|UP,Js=h|QU;
if(!pE){if(!pF){if(!G){if(!B){{u32 s0=h|e|ZG|Zw,s1=qC|F|UB|RA|Zr|Zy,s2=a|X|ZP|Zw|Jg,s3=F|c|i|Y6|JQ;_BK(4)f0=s0|Z7|ZT|ZW|YT,f1=s0|Z2|ZZ|YE|YU,f2=s1|pD|ZS|Ze|Y1|Yp,f3=s2|ZK|ZO|Zp|J0|J2,f4=s3|ZL|Ze|Zp|J1|JY;_BF(5)_P1(0x0)K1(2,0xf6251c37)K1(3,0x63103f50)K1(4,0x3007269f)}}}}if(!L){{u32 s0=h|t|k|E|ZP|Zo,s1=h|rD|Zr|Y6|WJ,s2=y|X|ZP|Zr|Wy,s3=k|i|Zw|Zy|J5;_BK(4)f0=s0|ZF|ZJ|ZZ|YG|We,f1=s0|ZE|ZW|YF|YP|JB,f2=s2|Z4|ZB|Zn|Wg|JT,f3=s2|ZC|ZD|ZM|J2|JD,f4=s1|VD|Z1|ZO|ZZ|Yp,f5=s3|Za|Zh|Zm|WC|We;_BF(6)_P2(0x4ed71e41,0xcbe51bb9)K1(4,0xaa35009f)K1(5,0x7ed038de)}}}}if(!N){{u32 s0=VC|D|Zi|Zl|Zz,s1=rD|i|Zk|Zo|WV,s2=rD|E|Zj|Zr|WD,s3=O|d|C|ZX|Zd|Zw,s4=QU|US|C|ZP|Zo;_BK(5)f0=s0|pD|Ze|Y7|Yc|Yo,f1=s0|qD|QA|Zh|Ye|Yp,f2=s1|UD|Z8|ZW|Zc|Y7|WP,f3=s1|QA|VD|Z6|ZZ|Za|WC,f4=s2|VD|Z1|ZW|YF|JM,f5=s2|qA|UD|ZZ|YG|JN,f6=s3|Ze|Zs|YJ|YW|W7,f7=s3|ZU|Zh|YZ|Ya|WK,f8=s4|Z7|Z9|ZT|Ze|Y8,f9=s4|Z2|ZA|Zh|YC|YE;_BF(10)_P5(0x5dc60315,0x89233b54,0x4f0101fc,0x18440ff0,0xda071bcf)}}}}if(!b){{u32 s0=uS|VU|X|Jc,s1=UC|E|Zd|Zr|Y0,s2=PB|VC|i|Zi|Zo,s3=rD|D|Zk|Zl|Ys,s4=uH|QG|j|S|ZP|Zj,s5=uS|QU|A|d|ZP|Zl,s6=US|S|ZX|Zr|Y6;_BK(7)f0=s0|Z4|Zn|YS|W4,f1=s0|ZD|ZM|YR|WA,f2=s1|pD|Zh|Y1|YF|JL,f3=s1|qD|PA|Ze|YG|JK,f4=s2|Z3|Zc|Zh|Zp|WP,f5=s2|Z5|ZT|Za|Ze|WC,f6=s3|VD|Z0|ZZ|YD|Yo,f7=s3|pA|UD|ZW|Y9|Yp,f8=s4|Z3|ZE|Zm|Wm|Wx,f9=s4|Z5|ZF|ZJ|Wd|J8,fA=s5|Z3|Zc|Ze|Yn|Wn,fB=s6|Z8|ZE|Zh|Zm|J8;_BF(12)_P5(0x11e20076,0x13111d54,0xd53327fc,0x1d61fbd,0x4527383e)K1(A,0x55061a33)K1(B,0xb0b12b19)}}}}if(B){{u32 s0=k|X|ZI|Zj|Zr;_BK(1)f0=s0|Zp|Yg|J2|JI,f1=s0|ZT|Yq|JT|Jr;_BF(2)_P1(0xc5b135b1)}}}}else if(L){{u32 s0=c|X|Zk|Jd,s1=a|i|ZI|Zi|Zr;_BK(2)f0=s0|Zm|YM|JO|JT,f1=s0|ZC|ZJ|ZY|Yb|J2,f2=s1|QL|UM|Z7|ZL|Zh|Zm,f3=s1|PL|VM|Z2|ZJ|ZS|Ze;_BF(4)_P2(0x8b662bf0,0xd871323f)}}}}else if(N){{u32 s0=F|x|E|ZX|Zw;_BK(1)f0=s0|ZU|Ze|YG|JL,f1=s0|Zh|YB|YF|JK;_BF(2)_P1(0x9a842b86)}}}}else if(b){{u32 s0=D|ZI|Zo|JV;_BK(1)f0=s0|ZM|Zh|Yc|Yh,f1=s0|Ze|YQ|Ye|Yn;_BF(2)_P1(0xd45335c7)}}}}}if(!I){if(!B){{u32 s0=e|F|PG|UH|ZI,s1=F|t|y|E|ZG|Zr,s2=k|X|J7|JQ,s3=y|i|Jc|Jg;_BK(4)f0=s0|ZM|ZS|ZW|Yp,f1=s0|ZL|ZZ|Yn|Yo,f2=s1|ZA|ZU|Zh|YF|Wg,f3=s1|Z9|Ze|YB|YG|JD,f4=s2|Zp|Yq|W4|We,f5=s2|ZT|Yg|WA|JB,f6=s3|ZZ|Zc|Zs|Wg|Ww;_BF(7)_P3(0x962a3704,0xd37922c3,0x564b273b)K1(6,0xe37e045c)}}}}if(!L){{u32 s0=e|y|D|Zl|J5,s1=c|X|ZP|Zw|WX,s2=a|i|Wy|JQ,s3=h|x|O|i|ZI|Zw;_BK(4)f0=s0|PP|UQ|ZM|Ze|YQ,f1=s0|QP|VQ|Zh|Yh|Yn,f2=s1|ZC|ZL|Zm|Yb|WA,f3=s1|ZB|ZJ|ZS|YM|W4,f4=s2|PL|VM|Z2|ZO|ZW|Zm,f5=s2|QL|UM|Z7|ZJ|ZY|ZZ,f6=s3|ZL|ZM|ZW|YZ|WC,f7=s3|ZS|ZZ|YJ|Yn|WP;_BF(8)_P4(0x9dae3c82,0x189c397a,0x4b8b20b5,0x89c8348a)}}}}if(!N){{u32 s0=rD|C|Zd|Zw|WD,s1=T|X|S|ZI|Zd|Zl,s2=O|d|E|ZX|Zj|Zr,s3=x|VS|E|ZP|Zl;_BK(4)f0=s0|UD|Z1|Z7|ZA|Zh|YC,f1=s0|qA|VD|Z2|Z9|Ze|Y8,f2=s1|Z8|Zp|YI|Yi|W4,f3=s1|Z6|ZT|YH|YY|WA,f4=s2|QO|VN|Z5|ZZ|Zp|WK,f5=s2|PO|UN|Z3|ZT|ZW|W7,f6=s3|ZU|ZZ|YF|JN,f7=s3|ZW|YB|YG|JM;_BF(8)_P4(0x9c78233f,0x982a34fc,0xcb3d2d33,0x97e390c)}}}}if(!b){{u32 s0=UC|C|Zj|Zw|Y0,s1=qG|PH|j|S|ZX|Zi,s2=O|d|D|ZI|Zk|Zl,s3=QU|VS|D|ZG|Zr;_BK(4)f0=s0|qD|Z7|ZA|ZW|Y1|YW,f1=s0|pD|PA|Z2|Z9|ZZ|Ya,f2=s1|Zs|Wm|Wx|JL,f3=s1|ZU|Wd|J8|JK,f4=s2|ZW|Zm|YZ|Yc|Wr,f5=s2|ZJ|ZZ|YJ|Ye|Wn,f6=s3|ZM|ZW|Y9|YQ,f7=s3|ZZ|YD|Yh|Yn;_BF(8)_P4(0xc0683f97,0xd30d0f3a,0x85ea3372,0x47a9274d)}}}}if(B){{u32 s0=e|US|ZI|Zl;_BK(1)f0=s0|Z2|ZT|Zh|W0,f1=s0|Z7|Ze|YE|Yw;_BF(2)_P1(0x93fa128a)}}}}else if(L){{u32 s0=y|X|ZX|Zi|Zo;_BK(1)f0=s0|ZC|ZD|Zn|WA|JJ,f1=s0|uP|UQ|Z4|ZB|ZM|W4;_BF(2)_P1(0x581f0933)}}}}else if(N){{u32 s0=C|ZX|Zr|Js;_BK(1)f0=s0|Z2|ZA|ZT|ZZ|YW,f1=s0|Z7|Z9|ZW|YE|Ya;_BF(2)_P1(0x49fd0945)}}}}else if(b){{u32 s0=h|S|ZP|Zo|Y6;_BK(1)f0=s0|Z5|ZF|ZW|Zm|Wx;_BF(1)K1(0,0x234b3993)}}}}}if(!m){{u32 s0=uH|PG|ZX|YN,s1=e|O|ZI|YV|Jp,s2=QU|M|ZX|WU|Jk,s3=c|D|ZI|Ym|JW,s4=qG|PH|c|C|ZP|WN,s5=k|C|ZG|Yu|Je,s6=UR|ZX|Wy|Je,s7=a|C|ZP|YO|Jp,s8=N|US|RI|ZP|Zw|Y6;_BK(9)f0=s0|Z8|Zg|Zm|Wk,f1=s0|Z6|ZJ|Zf|JA,f2=s1|ZC|ZT|ZY|YZ|J6,f3=s1|YE|YJ|JO|JX,f4=s2|ZL|ZU|Yz|WH,f5=s2|ZS|YB|W1|WE,f6=s3|ZB|Zf|Zp|Y9|JY,f7=s3|ZC|ZT|Zg|YD|Jh,f8=s4|ZB|ZQ|Zp|YC|Jh,f9=s4|ZT|Y8|JP|JY,fA=s5|PQ|UP|Zb|Zm|WZ,fB=s5|QQ|VP|ZJ|ZQ|WS,fC=s6|ZQ|Zc|Zs|Yf,fD=s6|ZU|Za|Zb|Yv,fE=s7|Z2|Zs|YC|Yd|WB,fF=s7|Z7|ZU|Y8|Yj|WF,fG=s8|Z3|Zm|WF|WZ;_BF(17)_P8(0x48be2b1a,0xd991324,0x595c2b6c,0x669355b,0xded3edd,0x433a209c,0x4d6e0e94,0x15dd1cd4)K1(G,0xbd28383d)}}}}if(!n){{u32 s0=pG|PH|ZP|Yk,s1=uH|QG|c|C|ZX|YL,s2=k|C|ZI|Yt|Jk,s3=UR|ZP|J7|Jk,s4=QU|M|ZP|YV|Je,s5=c|D|ZG|YO|JS,s6=M|RI|i|YO|JQ,s7=x|T|ZG|YX|Jp,s8=a|RI|E|ZP|Zw|Yu,s9=a|RI|D|WN|JQ,sA=h|UR|RI|Y6|Jd;_BK(11)f0=s0|Za|Zg|Zs|YR,f1=s0|ZU|Zc|Zf|YS,f2=s1|ZQ|ZR|Zn|Y8|Jh,f3=s1|ZM|ZN|Zb|YC|JY,f4=s2|QQ|VP|Zc|Zs|JP,f5=s2|PQ|UP|ZB|ZQ|ZU|Za,f6=s3|Z5|ZQ|Zm|JA,f7=s3|Z3|ZJ|Zb|Wk,f8=s4|ZJ|ZK|YU|Yz,f9=s4|ZH|YP|YT|WE,fA=s5|ZR|Zf|Zn|YD|JY,fB=s5|ZM|ZN|Zg|Y9|Jh,fC=s6|PI|UK|Z3|Z4|Zp|WP,fD=s6|QI|VK|Z5|ZD|ZT|WC,fE=s7|Z7|ZM|ZY|YY|J6,fF=s7|Z2|ZO|Yi|Yn|JX,fG=s8|Z6|Zp|YG|Yj|JX,fH=s8|Z8|ZT|YF|Yd|J6,fI=s9|Z7|Zm|YD|Wv|J6,fJ=s9|Z2|ZJ|Y9|J0|JX,fK=sA|Z6|Zm|WS|J6;_BF(21)_P10(0xde941c1e,0x9bc709d9,0xd5101798,0xdb443990,0xcf761c68,0x9043025f,0x95b327d8,0x845127ae,0xc6a43e17,0x88732056)K1(K,0x2ed22ab7)}}}}if(G){{u32 s0=e|N|vS|A|ZG|Zr,s1=qC|UB|RA|Zw|Yk,s2=rD|Zw|Ym|WJ,s3=M|d|ZP|Zr|YN,s4=T|E|YL|Jc,s5=T|D|ZP|Zr|Yt,s6=QU|a|ZP|Zo|WU,s7=L|O|ZX|Zw|WX;_BK(8)f0=s1|qD|Z8|Y7|WZ|JR,f1=s1|pD|QA|Z6|WS|J3,f2=s2|UD|Z0|Z3|W3|WZ,f3=s2|pA|VD|Z5|W9|WS,f4=s3|qI|UK|Z3|ZD|Zn|Wn,f5=s3|pI|VK|Z4|Z5|ZM|Wr,f6=s4|Z6|Zn|YF|Wo|JR,f7=s4|Z8|ZM|YG|Ws|J3,f8=s5|Z2|Zs|YD|YY|J3,f9=s5|Z7|ZU|Y9|Yi|JR,fA=s6|Z2|ZT|ZY|Wv|J3,fB=s6|Z7|ZO|YE|J0|JR,fC=s7|ZN|ZS|Zs|YZ|J3,fD=s7|ZL|ZR|ZU|YJ|JR,fE=s0|Za|YS|Yn|W3;_BF(15)_P7(0xd9203919,0x853025b1,0x4c151a7e,0x1f0203b1,0x51d51df0,0x5df71a08,0x9fb40e37)K1(E,0x8f1003b)}}}}else if(I){{u32 s0=T|C|YN|JQ,s1=QR|O|ZP|Zk|Zl;_BK(2)f0=s0|Z7|Zm|YC|W3|Ws,f1=s0|Z2|ZJ|Y8|W9|Wo,f2=s1|ZR|ZY|Zs|YJ|W9,f3=s1|ZN|ZO|ZU|YZ|W3;_BF(4)_P2(0xcc7b2172,0xc4e1cbd)}}}}else if(m){{u32 s0=uH|QG|ZX|Zy|YX,s1=B|ZP|WX|Jp;_BK(2)f0=s1|pK|QI|ZO|Zs|Yp,f1=s1|qK|PI|ZU|ZY|Yo,f2=s0|ZS|Zs|YQ|Yx;_BF(3)_P1(0x922d1d13)K1(2,0x67bb0e34)}}}}else if(n){{u32 s0=B|qG|PH|Zy|J5,s1=PR|RI|ZX|Zk|Zo;_BK(2)f0=s1|qK|QI|ZL|Zs|Yo,f1=s1|pK|PI|ZS|ZU|Yp,f2=s0|Z2|Zm|YT|Yx;_BF(3)_P1(0x1d70f99)K1(2,0xf1913930)}}}}}if(!qF){if(!G){if(!B){{u32 s0=e|c|S|Zr|J5,s1=PB|UC|Zw|Wy,s2=h|O|i|ZP|Zl|Y6;_BK(3)f0=s0|PN|UO|ZU|Ze|W0,f1=s0|QN|VO|Zh|YB|Yw,f2=s1|ZH|ZW|Zn|YU,f3=s1|ZK|ZM|ZZ|YT,f4=s2|ZO|ZW|Zs|Ww|JU;_BF(5)_P2(0x1365b8bf,0x46e092c5)K1(4,0x23629e20)}}}}if(!L){{u32 s0=F|t|k|S|Jc,s1=rD|Zw|WX|Wh,s2=y|i|ZX|Zw|Js;_BK(3)f0=s0|ZE|ZM|Zh|YH|JI,f1=s0|ZF|Ze|YI|Yn|Jr,f2=s1|VD|ZH|Zh|Y1|W0,f3=s1|PA|UD|ZK|Ze|Yw,f4=s2|Z4|ZM|ZZ|WC|JJ,f5=s2|uP|UQ|ZD|ZW|Yn|WP;_BF(6)_P3(0x5db2a6fe,0x1af08e6d,0x49d4aef6)}}}}if(!N){{u32 s0=rD|S|Zi|Zw|Ys,s1=PG|UH|d|ZG|Zj,s2=j|D|ZP|Zd|JW,s3=T|X|C|Zi|Jd,s4=c|d|C|ZI|Zk|Zr,s5=VS|D|ZX|Zo|Zy;_BK(6)f0=s0|UD|Z1|Ze|YI|JK,f1=s0|qA|VD|Zh|YH|JL,f2=s1|Z6|ZD|Zh|Zm|Wr,f3=s1|Z4|Z8|ZJ|Ze|Wn,f4=s2|Z9|ZH|Zs|YD|Yy,f5=s2|ZA|ZK|ZU|Y9|W6,f6=s3|Z7|Zp|YW|Yi|WA,f7=s3|Z2|ZT|YY|Ya|W4,f8=s4|ZW|Zp|Y8|YM|WK,f9=s4|ZT|ZZ|YC|Yb|W7,fA=s5|Z9|ZK|ZW|Zs|Yc;_BF(11)_P5(0x5c64b943,0x4e72a288,0x18959ec0,0x5836ae80,0xb21b74f)K1(A,0xed038de7)}}}}if(!b){{u32 s0=e|US|i|ZI|Zo,s1=VC|S|Zk|Zw|Zz,s2=uH|PG|j|E|ZG|Zi,s3=qG|PH|j|C|ZI|Zd,s4=k|d|C|Zj|Jd,s5=VS|E|ZI|Zw|Y6;_BK(6)f0=s0|Z4|Z5|ZM|Zh|WC,f1=s0|Z3|ZD|Ze|Yn|WP,f2=s1|qD|ZZ|Y1|YI|JN,f3=s1|pD|PA|ZW|YH|JM,f4=s2|Z6|ZF|Zn|W6|Wp,f5=s2|Z8|ZE|ZM|Yy|J4,f6=s3|Z9|ZK|Zs|Y8|Wd,f7=s3|ZU|YC|Wm|Jq,f8=s4|QQ|VP|Z4|ZZ|Zm|Wr,f9=s4|PQ|UP|ZD|ZJ|ZW|Wn,fA=s5|Z5|ZF|ZZ|Zn|J4;_BF(11)_P5(0x93d3b539,0x74a5eb,0x56428081,0x13119546,0x45f6a90e)K1(A,0xa3d493a6)}}}}if(L){{u32 s0=O|X|ZI|Zd|Zo;_BK(1)f0=s0|ZC|ZL|Zn|YJ|W4,f1=s0|ZB|ZM|ZS|YZ|WA;_BF(2)_P1(0x9803934f)}}}}else if(N){{u32 s0=d|Wy|Jc,s1=h|x|S|ZI|Zr;_BK(2)f0=s0|Z4|Z5|ZW|Zs|WK,f1=s0|Z3|ZD|ZU|ZZ|W7,f2=s1|ZT|ZW|YH|JN,f3=s1|ZZ|YE|YI|JM;_BF(4)_P2(0x4ba28706,0x89e19339)}}}}else if(b){{u32 s0=C|JQ|Jg;_BK(1)f0=s0|ZZ|Zm|Y8|WH;_BF(1)K1(0,0xe357a3ef)}}}}}if(!I){if(!B){{u32 s0=h|t|y|S|ZP|Zw,s1=h|x|rD|Zo|W8,s2=k|i|ZI|Zl|JV;_BK(3)f0=s0|Z9|ZT|ZZ|YI|JJ,f1=s0|uP|UQ|ZA|ZW|YE|YH,f2=s1|pA|UD|ZH|ZZ|YT,f3=s1|qA|VD|A|ZK|ZW|YU,f4=s2|ZD|ZT|Zh|Ww|JI,f5=s2|Z4|Ze|YE|J1|Jr;_BF(6)_P3(0xc01c9a7c,0x9faa35,0xd47a9274)}}}}if(!L){{u32 s0=h|VU|RT|Jd,s1=qC|VB|RA|Zo|JV,s2=a|X|ZI|Zl|Js,s3=O|X|ZG|Zr|JZ,s4=F|x|c|i|ZX|Zr;_BK(5)f0=s1|qD|QA|ZH|Ze|Yw,f1=s1|pD|PA|A|ZK|Zh|W0,f2=s2|Z2|ZJ|ZL|Yj|J2,f3=s2|Z7|ZS|YP|Yd|JT,f4=s3|Zn|YZ|J2|JO,f5=s3|ZC|ZM|ZY|YJ|JT,f6=s4|ZJ|ZO|Ze|Yb|WP,f7=s4|ZY|Zh|YM|YP|WC,f8=s0|ZO|ZW|Zm|W1;_BF(9)_P4(0x5c8fb69d,0xc9ba95fa,0xbf981c5,0x9aad8c35)K1(8,0xaaaaaaaa)}}}}if(!N){{u32 s0=d|ZI|Zi|Zw,s1=e|uS|A|X|ZX|Zw,s2=qC|VB|RA|X|Zj|Zr,s3=j|D|ZX|Zk|JS,s4=T|X|E|ZX|Zk|Zo,s5=x|US|S|JQ;_BK(6)f0=s0|Z8|ZD|Zh|Zs|W7,f1=s0|Z4|Z6|ZU|Ze|WK,f2=s2|qD|Zc|Y1|Yf|JT,f3=s2|pD|PA|Za|Yv|J2,f4=s3|Zm|Y9|Yy|W1,f5=s3|ZJ|YD|W6|WH,f6=s4|Z5|Zs|YF|YY|JT,f7=s4|Z3|ZU|YG|Yi|J2,f8=s5|ZT|Zh|YI|JL,f9=s5|Ze|YE|YH|JK,fA=s1|Z3|YB|WA|Wk;_BF(11)_P5(0xd858958c,0x4d6db6eb,0x8ebfa9c4,0x8b4f8c43,0x1a1b81b3)K1(A,0x9cbc8fc9)}}}}if(!b){{u32 s0=rD|X|Zd|Zr|W8,s1=uH|QG|j|C|ZG|Zk,s2=pG|PH|j|E|ZI|Zj,s3=T|X|D|ZI|Zj|Zw,s4=c|d|D|ZX|Zd|Zo,s5=US|C|ZI|Zr|Zy;_BK(6)f0=s0|UD|Z1|Zc|YS|WA,f1=s0|qA|VD|Za|YR|W4,f2=s1|Zm|YC|WR|Wd,f3=s1|ZJ|Y8|W2|Wm,f4=s2|Zp|W6|Wp|JN,f5=s2|ZT|Yy|J4|JM,f6=s3|Z2|Zn|Yc|Wo|J2,f7=s3|Z7|ZM|Ye|Ws|JT,f8=s4|Ze|Zn|Y9|Yb|Wn,f9=s4|ZM|Zh|YD|YM|Wr,fA=s5|Ze|Zm|YW|W1;_BF(11)_P5(0x117daa43,0x853ba242,0xc068b785,0xc5989202,0x968f8bcd)K1(A,0x70adb165)}}}}if(B){{u32 s0=PB|VC|Zi|Zl;_BK(1)f0=s0|ZK|Zh|Zn|Yw,f1=s0|ZH|ZM|Ze|W0;_BF(2)_P1(0xd51a804f)}}}}else if(L){{u32 s0=rD|Zk|Zl|WV;_BK(1)f0=s0|VD|ZK|ZW|Y1|YT,f1=s0|PA|UD|ZH|ZZ|YU;_BF(2)_P1(0x890a9ce7)}}}}else if(N){{u32 s0=D|Zr|Zy|J5;_BK(1)f0=s0|Zh|Zs|Y9|Jq;_BF(1)K1(0,0x7ef99f6d)}}}}else if(b){{u32 s0=h|e|i|ZG|Zr,s1=F|E|Y6|Jc;_BK(2)f0=s0|Z8|ZD|ZM|ZW|WP,f1=s0|Z4|Z6|ZZ|Yn|WC,f2=s1|Z8|ZE|Ze|Zn|Wp;_BF(3)_P1(0x29a7b3)K1(2,0x302e812c)}}}}}if(!m){if(!B){{u32 s0=pG|h|e|PH|a|ZX,s1=F|t|k|RI|ZI|Zo,s2=pG|PH|M|ZI|Jg;_BK(3)f0=s0|ZH|ZQ|ZS|ZT|Yd,f1=s0|ZK|ZL|Zb|YE|Yj,f2=s1|ZM|WF|WQ|JB,f3=s1|Yn|WB|WG|We,f4=s2|ZY|Zp|Yo|Yz;_BF(5)_P2(0x6cc8992,0x502bb5da)K1(4,0x65dcb6c2)}}}}if(!L){{u32 s0=e|F|c|RI|ZX|Zw,s1=T|ZP|J7|JW,s2=h|T|RI|ZX|Zo|Y6;_BK(3)f0=s0|ZB|ZS|ZU|Yb|WB,f1=s0|ZC|ZL|YB|YM|WF,f2=s1|ZK|ZO|ZQ|Zs|Ws,f3=s1|ZH|ZU|ZY|Zb|Wo,f4=s2|ZH|ZS|Zs|Ws|J6;_BF(5)_P2(0x1efcab9b,0xdb6d9e23)K1(4,0x2efb8d04)}}}}if(!N){{u32 s0=UC|Zk|Zz|Jp,s1=uH|QG|O|E|ZI|Zi,s2=pG|PH|O|C|ZG|Zd;_BK(3)f0=s0|qD|Z4|Y1|Yf|JX,f1=s0|pD|PA|ZD|Yv|J6,f2=s1|QO|UN|Z5|ZR|Zb|Zn,f3=s1|PO|VN|Z3|ZM|ZN|ZQ,f4=s2|Zs|Ya|JH|Jf,f5=s2|ZU|YW|JG|JU;_BF(6)_P3(0xdedb6cf,0x5bdb93a5,0x1e888662)}}}}if(!b){{u32 s0=rD|Zi|WO|Jp,s1=O|D|ZX|Zd|Jk,s2=uS|QU|A|ZI|Je;_BK(3)f0=s0|UD|Z1|Z4|YS|WB,f1=s0|qA|VD|ZD|YR|WF,f2=s1|Zs|Yc|JU|Jb,f3=s1|ZB|ZU|Zb|Ye|Jf,f4=s2|Z5|Zf|Yn|WG;_BF(5)_P2(0x51fdaa67,0x150c8de4)K1(4,0x53ca93a1)}}}}if(B){{u32 s0=M|RI|Zd|Jc;_BK(1)f0=s0|PI|UK|Z2|Zn|Yw,f1=s0|QI|VK|Z7|ZM|W0;_BF(2)_P1(0x959a806b)}}}}else if(L){{u32 s0=qG|PH|T|ZP|Zi;_BK(1)f0=s0|ZH|ZS|Zg|Zm|Yi,f1=s0|ZJ|ZK|ZL|Zf|YY;_BF(2)_P1(0xdebdbbad)}}}}else if(b){{u32 s0=h|x|RI|ZG|Zw;_BK(1)f0=s0|ZD|ZT|Yf|J6,f1=s0|Z4|YE|Yv|JX;_BF(2)_P1(0x8478801d)}}}}}if(!n){if(!B){{u32 s0=e|uH|PG|a|J5,s1=F|uH|PG|M|ZG|Zy,s2=M|RI|ZI|Zw|JZ;_BK(3)f0=s0|ZH|ZL|ZM|ZQ|Wv,f1=s0|ZK|ZS|Zb|Yn|J0,f2=s2|PI|VK|Z7|Zn|YU,f3=s2|QI|UK|Z2|ZM|YT,f4=s1|Z2|Zn|Yz|W0;_BF(5)_P2(0x90e6be96,0x66092e1)K1(4,0xf3f681c6)}}}}if(!L){{u32 s0=h|t|y|ZX|Jp,s1=T|ZX|Wy|JS;_BK(2)f0=s0|Z4|ZC|ZT|JD|JX,f1=s0|ZB|ZD|YE|Wg|J6,f2=s1|ZK|ZQ|ZY|Zm|YY,f3=s1|ZH|ZJ|ZO|Zb|Yi;_BF(4)_P2(0xcd858958,0x4d47a927)}}}}if(!N){{u32 s0=uH|PG|O|C|ZI|Zk,s1=qG|PH|O|E|ZG|Zj;_BK(2)f0=s0|ZN|Zf|Zm|YW|Jf,f1=s0|ZJ|ZR|Zg|Ya|JU,f2=s1|QO|UN|Zb|Zp|Yf,f3=s1|PO|VN|ZQ|ZT|Yv;_BF(4)_P2(0x88a2b166,0xcdf1a4a1)}}}}if(!b){{u32 s0=vS|QU|A|ZG|Jk,s1=O|D|ZP|Zk|Je,s2=a|S|ZG|Zi|Jp,s3=x|US|RI|ZI|Zl;_BK(4)f0=s1|ZN|ZQ|Zm|Ye|JU,f1=s1|ZJ|ZR|Zb|Yc|Jf,f2=s2|Z3|Zs|YH|Yd|WF,f3=s2|Z5|ZU|YI|Yj|WB,f4=s3|Z4|ZT|YR|WF,f5=s3|ZD|YE|YS|WB,f6=s0|Z4|Zf|YE|Yf;_BF(7)_P3(0x8326bae0,0xd5c186a8,0x17829297)K1(6,0xc5e0a4a5)}}}}if(L){{u32 s0=uH|QG|T|ZX|Zj;_BK(1)f0=s0|ZH|ZL|Zg|Zs|Wo,f1=s0|ZK|ZS|ZU|Zf|Ws;_BF(2)_P1(0x48978ca9)}}}}}if(G){{u32 s0=T|S|ZP|Zo|WN,s1=L|c|ZI|Zr|JZ,s2=B|k|Wy|Jd,s3=QR|y|Zj|Jc;_BK(4)f0=s0|Z3|Zm|YI|W9|Ws,f1=s0|Z5|ZJ|YH|W3|Wo,f2=s1|ZR|ZY|Zp|Yb|W3,f3=s1|ZN|ZO|ZT|YM|W9,f4=s2|ZC|ZD|Zm|W9|Jr,f5=s2|Z4|ZB|ZJ|W3|JI,f6=s3|Zs|Yq|W3|JD,f7=s3|ZU|Yg|W9|Wg;_BF(8)_P4(0xc67bb0e,0x8cd1b688,0xc206a8c9,0xcc5286c1)}}}}else if(I){{u32 s0=B|e|F|M|ZX|Zr,s1=b|vS|VU|ZX|Zo,s2=B|F|a|ZI|Zr|Zy,s3=QR|c|Zd|JQ,s4=PR|k|ZP|Zi|Zw,s5=L|y|ZI|Zw|J7;_BK(6)f0=s0|qI|VK|ZJ|ZY|Yh,f1=s0|pI|UK|ZO|YP|YQ,f2=s1|Z3|Zs|Yg|W9,f3=s1|Z5|ZU|Yq|W3,f4=s3|ZN|ZS|Zp|YM|JR,f5=s3|ZL|ZR|ZT|Yb|J3,f6=s4|Z4|ZB|Zm|J3|JB,f7=s4|ZC|ZD|ZJ|We|JR,f8=s5|uP|UQ|Zs|Yg|JR,f9=s5|ZU|Yq|J3|JJ,fA=s2|ZK|ZS|Zm|Yd|J3;_BF(11)_P5(0x944d8ff2,0x85af8f84,0x1f2ba402,0x51fcba43,0x5fa8944b)K1(A,0xf75db0a2)}}}}else if(m){{u32 s0=qG|PH|X|ZI|YN,s1=QU|ZI|WU|JS,s2=RI|i|Ym|Jd;_BK(3)f0=s0|vI|QK|Z5|Zn|WS,f1=s0|uI|PK|Z3|ZM|WZ,f2=s1|ZO|ZT|Yx|WR,f3=s1|ZY|YE|W2|W5,f4=s2|qK|QI|Z4|Z8|Zm|Ww,f5=s2|pK|PI|Z6|ZD|ZJ|J1;_BF(6)_P3(0x4ad993ec,0x5b3b939a,0x1fea82a)}}}}else if(n){{u32 s0=uH|QG|X|ZG|Yk,s1=QU|ZG|YV|JW;_BK(2)f0=s0|vI|QK|Za|Zp|Yf,f1=s0|uI|PK|ZT|Zc|Yv,f2=s1|ZK|ZM|Yw|Yx,f3=s1|ZH|Yn|W0|W5;_BF(4)_P2(0xdcf3a4e8,0xcd11a49e)}}}}}if(pF){{u32 s0=m|ZI|Zt|Ym,s1=pH|G|t|UG|ZP|YV,s2=I|t|uG|UH|ZX|WU,s3=n|PH|UG|ZG|YO,s4=G|j|S|ZG|Zu|WN,s5=UJ|ZI|Zu|Y6|YV,s6=B|F|m|x|M|ZI|Zv,s7=m|c|D|ZX|Zq|YN,s8=n|c|C|ZI|Zu|Yt,s9=n|k|C|ZX|Zv|YL,sA=n|VR|ZG|Zv|WX;_BK(11)f0=s0|Z5|Zf|Zm|Yg,f1=s0|Z3|ZJ|Zg|Yq,f2=s1|Z9|ZK|ZO|ZT|ZZ,f3=s1|ZW|ZY|YE|Jq,f4=s2|ZM|ZY|ZZ|WR,f5=s2|ZO|ZW|Yn|W2,f6=s3|Z3|Z4|Zs|JH,f7=s3|Z5|ZD|ZU|JG,f8=s4|Z6|ZE|Zm|YI|Wd,f9=s4|Z8|ZF|ZJ|YH|Wm,fA=s6|ZO|ZU|Yh|WE,fB=s6|ZY|YB|YQ|Yz,fC=s7|Zp|YM|Yc|JG,fD=s7|ZT|Yb|Ye|JH,fE=s8|ZR|Zb|Zn|YW|Yb,fF=s8|ZM|ZN|ZQ|YM|Ya,fG=s9|QQ|UP|ZD|Zs|Jb,fH=s9|PQ|VP|Z4|ZB|ZU|Zb,fI=sA|Z8|Zb|Zm|Yq,fJ=sA|Z6|ZJ|ZQ|Yg,fK=s5|ZY|Zs|W1|W5;_BF(21)_P10(0x3ab3098,0x4b151b82,0xdd3f2c86,0x9581079c,0xe3223bc,0x124930ee,0x4d7c2ed9,0xd0d2125b,0x9e050c1a,0x90512212)K1(K,0x2cae15b6)}}}}else if(qF){if(!G){{u32 s0=uG|UH|d|ZP|Ym,s1=j|E|ZP|Zt|YL,s2=D|ZG|Yt|Jn;_BK(3)f0=s0|Z3|Zc|Ze|Zm|Wr,f1=s0|Z5|ZJ|Za|Zh|Wn,f2=s1|Z3|ZF|Zn|YF|Yy,f3=s1|Z5|ZE|ZM|YG|W6,f4=s2|Z2|Z9|Zs|Ye|W6,f5=s2|Z7|ZA|ZU|Yc|Yy;_BF(6)_P3(0x567b90a,0x1d579b03,0x53808542)}}}}if(!I){{u32 s0=pH|UG|d|ZX|YO,s1=j|C|ZP|Zu|YN;_BK(2)f0=s0|Z5|Zc|Ze|Zs|W7,f1=s0|Z3|ZU|Za|Zh|WK,f2=s1|Zm|Ya|Yp|Wm,f3=s1|ZJ|YW|Yo|Wd;_BF(4)_P2(0x934d8e0e,0xce2eb9c0)}}}}if(!m){{u32 s0=B|T|ZG|Zq|WX,s1=O|E|ZX|Zu|YO,s2=O|D|ZI|Zv|Yk;_BK(3)f0=s0|Z7|ZL|Zb|Zs|Ws,f1=s0|Z2|ZQ|ZS|ZU|Wo,f2=s1|PO|UN|Z8|ZQ|ZR|Zn,f3=s1|QO|VN|Z6|ZM|ZN|Zb,f4=s2|Zs|Y9|YJ|JP,f5=s2|ZB|ZQ|ZU|YD|YZ;_BF(6)_P3(0x907885a1,0x10ce8827,0x5e199666)}}}}if(!n){{u32 s0=t|a|ZG|Zt|WU,s1=M|ZP|Zt|Y6|WU,s2=PR|T|ZI|Zk|Zu,s3=O|C|ZX|Zt|Yu,s4=N|vS|x|A|ZP|Zv;_BK(5)f0=s0|Z2|ZM|ZO|Zb|Wv,f1=s0|Z7|ZQ|ZY|Yn|J0,f2=s2|Z2|ZO|Zf|Zs|Wo,f3=s2|Z7|ZU|ZY|Zg|Ws,f4=s3|ZN|Zg|Zm|Y8|YZ,f5=s3|ZJ|ZR|Zf|YC|YJ,f6=s1|ZL|Zn|WE|Jq,f7=s4|Z6|Za|YE|JG;_BF(8)_P3(0xdbf3a514,0x382972b,0xc3b7aae4)K1(6,0xb8e39a44)K1(7,0x8ef5bf27)}}}}if(n){{u32 s0=X|ZP|Zu|YO,s1=x|ZP|Zq|YX;_BK(2)f0=s0|uI|PK|Z4|Z6|ZB|Zp,f1=s0|vI|QK|Z8|ZC|ZD|ZT,f2=s1|Z7|Z9|ZM|ZS|W5,f3=s1|Z2|ZA|ZL|Yn|Yx;_BF(4)_P2(0x97e6bf6a,0x8604bf1c)}}}}}}if(!qE){if(!pF){if(!G){if(!B){{u32 s0=t|O|X|Zl|J5,s1=h|uH|x|QG|j|ZG,s2=F|O|d|Y6|Jc,s3=QS|QU|A|ZI|Zr;_BK(4)f0=s0|ZT|YZ|J2|JO,f1=s0|ZC|ZY|YE|YJ|JT,f2=s1|ZS|ZU|Yy|WR,f3=s1|ZL|YB|W2|W6,f4=s2|ZL|ZW|Zp|Wr|Jf,f5=s3|ZY|ZZ|YB|WH;_BF(6)_P2(0xd3f25b2f,0x87376367)K1(4,0xb0e2647f)K1(5,0x55555555)}}}}if(!L){{u32 s0=y|d|ZI|Zw|JV,s1=y|S|WX|JQ;_BK(2)f0=s0|ZD|ZJ|ZZ|W7|Wg,f1=s0|Z4|ZW|YP|WK|JD,f2=s1|Z9|ZZ|Zn|YI|JJ,f3=s1|uP|UQ|ZA|ZM|ZW|YH;_BF(4)_P2(0xda5454a9,0x18174096)}}}}if(!N){{u32 s0=e|vS|A|C|Jd,s1=qC|VB|RA|C|Zi|Zo,s2=PG|UH|i|ZP|Zi,s3=a|X|C|ZI|Zj|Zl,s4=c|i|C|ZX|Zd|Zr;_BK(5)f0=s1|qD|Z9|ZH|ZW|Y1|Ya,f1=s1|pD|PA|ZA|ZK|ZZ|YW,f2=s2|Z3|Z4|Zh|Zn|Ww,f3=s2|Z5|ZD|ZM|Ze|J1,f4=s3|Z2|Zs|Y8|Yj|WA,f5=s3|Z7|ZU|YC|Yd|W4,f6=s4|ZW|Zs|YW|Yb|WP,f7=s4|ZU|ZZ|YM|Ya|WC,f8=s0|Zh|YB|Ya|WH;_BF(9)_P4(0x5e8377b8,0xddf258d7,0xcbb654df,0x98a14d10)K1(8,0x8f524e9a)}}}}if(!b){{u32 s0=e|VS|d|ZX|Zo,s1=vS|UU|S|ZP|Zw,s2=rD|C|Zk|Zo|W8,s3=j|X|ZG|Zd|JW,s4=VS|X|ZI|Zo|Zy,s5=k|i|C|ZI|Zi|Zl;_BK(6)f0=s0|Z8|ZD|ZJ|Zh|W7,f1=s0|Z4|Z6|Ze|YP|WK,f2=s1|Zh|Zn|YI|JL,f3=s1|ZM|Ze|YH|JK,f4=s2|UD|Z1|Z9|ZH|Zh|Y8,f5=s2|qA|VD|ZA|ZK|Ze|YC,f6=s3|QK|UI|Z6|Zm|WS,f7=s3|PK|VI|Z8|ZJ|WZ,f8=s5|QQ|UP|ZD|ZZ|Zn|Ww,f9=s5|PQ|VP|Z4|ZM|ZW|J1,fA=s4|Z5|Zm|W4|JA;_BF(11)_P5(0x534f66,0xc2105b59,0x2936b10,0x96d56311,0xd6765351)K1(A,0x63437036)}}}}if(B){{u32 s0=k|S|ZX|Zd|Zo;_BK(1)f0=s0|ZF|ZW|Zp|YI|We,f1=s0|ZE|ZT|ZZ|YH|JB;_BF(2)_P1(0x16436e9e)}}}}else if(L){{u32 s0=c|S|ZI|Zi|Zw;_BK(1)f0=s0|QN|VO|ZZ|Zm|YT,f1=s0|PN|UO|ZJ|ZW|YU;_BF(2)_P1(0x589470df)}}}}else if(N){{u32 s0=i|ZP|Zl|J7;_BK(1)f0=s0|Z8|ZD|ZW|Zp|WP,f1=s0|Z4|Z6|ZT|ZZ|WC;_BF(2)_P1(0xd8227d59)}}}}}if(!I){if(!B){{u32 s0=h|t|rD|Zo|WL,s1=F|rD|Zl|Y6|WO,s2=qG|F|PH|x|j|ZI,s3=k|d|Jd|Js,s4=k|S|ZP|Zr|JZ;_BK(5)f0=s0|QA|VD|ZH|Zh|W0,f1=s0|PA|UD|A|ZK|Ze|Yw,f2=s2|ZJ|ZK|YT|Yy,f3=s2|ZH|YP|YU|W6,f4=s3|Z4|ZU|Zh|We|Wr,f5=s3|ZD|Ze|YB|Wn|JB,f6=s4|ZE|Zh|Zp|YH|JI,f7=s4|ZF|ZT|Ze|YI|Jr,f8=s1|VD|Z1|ZY|ZZ|W2;_BF(9)_P4(0xc2fb5487,0x111d5463,0x47fa682b,0x85b97c14)K1(8,0x34de48b0)}}}}if(!L){{u32 s0=e|F|QB|VC|Zo,s1=UC|Zl|Zz|Jg,s2=T|X|JV|Jd,s3=h|x|c|d|ZI|Zr,s4=c|S|Wy|Jc;_BK(5)f0=s0|ZH|ZT|ZW|YU,f1=s0|ZK|ZZ|YE|YT,f2=s2|Z7|ZM|ZO|Yi|J2,f3=s2|Z2|ZY|YY|Yn|JT,f4=s3|ZL|ZM|Ze|YM|WK,f5=s3|ZS|Zh|Yb|Yn|W7,f6=s4|PN|UO|Ze|Zm|W0,f7=s4|QN|VO|ZJ|Zh|Yw,f8=s1|pD|ZL|Ze|Y1|W2;_BF(9)_P4(0x9eeb482f,0x5a3a6fa5,0x92d766a,0xcb6e6255)K1(8,0x68ce5418)}}}}if(!N){{u32 s0=i|ZX|Zj|Zw,s1=t|uS|A|E|ZX|Zo,s2=qC|VB|RA|E|Zk|Zl,s3=rD|D|Zd|Zr|Yr,s4=a|X|E|ZI|Zd|Zo;_BK(5)f0=s0|Z4|Z5|Zh|Zp|WC,f1=s0|Z3|ZD|ZT|Ze|WP,f2=s2|pD|Zh|Y1|J4|JK,f3=s2|qD|PA|Ze|Wp|JL,f4=s3|VD|Z0|ZZ|Y9|WR,f5=s3|pA|UD|ZW|YD|W2,f6=s4|Z8|Zp|YG|Yd|JT,f7=s4|Z6|ZT|YF|Yj|J2,f8=s1|Z3|ZE|ZW|YE|Wp;_BF(9)_P4(0x4bd86fd3,0x8dfa557b,0x9f3d5792,0x18cf761c)K1(8,0x5c2b6c59)}}}}if(!b){{u32 s0=e|uS|A|D|ZI|Zw,s1=pC|UB|RA|D|Zj|Zr,s2=rD|E|Zi|Zl|W8,s3=j|X|ZI|Zk|JS,s4=a|X|D|ZX|Zi|Zw,s5=c|i|D|ZI|Zk|Zo;_BK(6)f0=s1|pD|Ze|Y7|Ye|WR,f1=s1|qD|QA|Zh|Yc|W2,f2=s2|VD|Z1|ZW|J4|JN,f3=s2|qA|UD|ZZ|Wp|JM,f4=s3|QK|UI|Za|Zs|YS,f5=s3|PK|VI|ZU|Zc|YR,f6=s4|Z7|Zm|Y9|J0|J2,f7=s4|Z2|ZJ|YD|Wv|JT,f8=s5|Ze|Zm|YM|Yc|J1,f9=s5|ZJ|Zh|Yb|Ye|Ww,fA=s0|ZZ|YP|Ye|Jq;_BF(11)_P5(0xc32d4b3a,0xd1ea49d3,0xff5415,0x5618685d,0x50f7192)K1(A,0x12fc7218)}}}}if(B){{u32 s0=vS|QU|A|JQ;_BK(1)f0=s0|ZS|Ze|YB|W1;_BF(1)K1(0,0xc6af47df)}}}}else if(L){{u32 s0=y|S|ZI|Zk|Zr;_BK(1)f0=s0|ZA|Ze|Zn|YH|Wg,f1=s0|Z9|ZM|Zh|YI|JD;_BF(2)_P1(0x8bed521c)}}}}else if(b){{u32 s0=e|d|Zr|J5,s1=F|X|ZG|Zr|Zy;_BK(2)f0=s0|Z4|Z5|ZJ|ZW|WK,f1=s0|Z3|ZD|ZZ|YP|W7,f2=s1|Z8|Zm|Wk|J2;_BF(3)_P1(0x93a95dec)K1(2,0xf0b962bc)}}}}}if(!m){if(!B){{u32 s0=pG|e|F|PH|T|ZI,s1=y|ZG|Jg|Jk,s2=h|c|ZI|Y6|JS,s3=y|RI|ZI|Zl|WX;_BK(4)f0=s0|ZK|ZQ|ZU|ZY|YY,f1=s0|ZH|ZO|Zb|YB|Yi,f2=s3|Z4|ZC|Zn|JD|JX,f3=s3|ZB|ZD|ZM|Wg|J6,f4=s1|ZD|Zn|JJ|JP,f5=s2|ZR|ZY|Zf|Zs|YM;_BF(6)_P2(0x954c73cd,0x158e53b2)K1(4,0xe0184095)K1(5,0xa54b5552)}}}}if(!L){{u32 s0=F|t|M|RI|ZX|Zo,s1=a|ZG|Wy|JW,s2=h|uH|PG|x|O|ZI,s3=pG|PH|k|ZX|Jg,s4=F|a|RI|ZI|Zo|Y6;_BK(5)f0=s0|PI|VK|Z7|ZT|YU,f1=s0|QI|UK|Z2|YE|YT,f2=s1|ZH|ZL|ZQ|Zp|Wv,f3=s1|ZK|ZS|ZT|Zb|J0,f4=s2|ZN|ZO|ZQ|ZU|Jf,f5=s2|ZR|ZY|Zb|YB|JU,f6=s3|Z4|ZC|Zg|Zn|Jr,f7=s4|ZK|ZY|Zp|Wv|J6;_BF(8)_P3(0xde6b480b,0x48ed647c,0x8aae7043)K1(6,0xeb9c4b13)K1(7,0xbd7b775b)}}}}if(!N){{u32 s0=vS|UU|ZX|Jp,s1=rD|Zd|Wh|JS,s2=M|S|ZI|Zd|Jk;_BK(3)f0=s0|Z4|Zn|YR|WF,f1=s0|ZD|ZM|YS|WB,f2=s1|VD|ZD|ZQ|Y7|Yf,f3=s1|QA|UD|Z4|Zb|Yv,f4=s2|Z5|ZF|Zm|Wu|Wx,f5=s2|Z3|ZE|ZJ|Wj|J8;_BF(6)_P3(0xcf89487d,0x1c6f4899,0x9b4c7035)}}}}if(!b){{u32 s0=PB|UC|Zj|JS;_BK(1)f0=s0|ZD|Zg|Zs|YS,f1=s0|Z4|ZU|Zf|YR;_BF(2)_P1(0x407f5431)}}}}if(B){{u32 s0=c|ZG|Zi|Jp;_BK(1)f0=s0|ZC|ZY|Zm|YM|JX,f1=s0|ZJ|Yb|J6|JO;_BF(2)_P1(0x550d63fb)}}}}else if(L){{u32 s0=qG|PH|a|ZG|Zj,s1=k|RI|ZP|Zd|Zl;_BK(2)f0=s0|ZK|ZY|Zg|Zn|Yj,f1=s0|ZH|ZM|ZO|Zf|Yd,f2=s1|Zp|WG|J6|Jr,f3=s1|ZT|WQ|JI|JX;_BF(4)_P2(0x4d3d41f2,0x1bda7dba)}}}}}if(!n){if(!B){{u32 s0=h|e|uH|PG|T|ZG,s1=F|c|ZG|Y6|JW,s2=F|y|ZI|Zy|Je,s3=c|RI|ZI|Zo|Wy;_BK(4)f0=s0|ZJ|ZK|ZO|ZQ|Ws,f1=s0|ZH|ZY|Zb|YP|Wo,f2=s3|ZB|ZS|Zm|Yb|WB,f3=s3|ZC|ZJ|ZL|YM|WF,f4=s1|Zf|Zm|YM|JO,f5=s2|uP|UQ|Zb|Zp|WQ;_BF(6)_P2(0x36644c9,0xc6f77171)K1(4,0x33616256)K1(5,0x76327791)}}}}if(!L){{u32 s0=uH|PG|k|Zy|J5,s1=a|ZI|J7|JS,s2=pG|F|PH|x|O|ZG,s3=k|RI|ZX|Zw|JZ;_BK(4)f0=s1|ZH|ZQ|ZS|Zn|Yd,f1=s1|ZK|ZL|ZM|Zb|Yj,f2=s2|ZJ|ZY|Jb|Jf,f3=s2|Zb|YP|JO|JU,f4=s3|Zp|WF|WQ|JB,f5=s3|ZT|WB|WG|We,f6=s0|Zg|Zp|Yg|JI;_BF(7)_P3(0xdec75378,0x1c844747,0x88206f30)K1(6,0x7db67c17)}}}}if(!N){{u32 s0=rD|Zk|WV|JW,s1=M|S|ZG|Zk|Je;_BK(2)f0=s0|UD|Z5|ZQ|Y1|Yq,f1=s0|PA|VD|Z3|Zb|Yg,f2=s1|Zs|Wu|Wx|JK,f3=s1|ZU|Wj|J8|JL;_BF(4)_P2(0x8a457f9d,0xd664731)}}}}if(!b){{u32 s0=PB|VC|Zi|JW,s1=T|S|ZP|Zj|Jp;_BK(2)f0=s0|Z6|Zg|Zm|Yq,f1=s0|Z8|ZJ|Zf|Yg,f2=s1|Z6|Zp|YI|YY|WF,f3=s1|Z8|ZT|YH|Yi|WB;_BF(4)_P2(0xd6556335,0x46417cf7)}}}}if(B){{u32 s0=y|RI|ZG|Zk|Zw;_BK(1)f0=s0|uP|UQ|ZB|ZD|Zn|WB,f1=s0|Z4|ZC|ZM|WF|JJ;_BF(2)_P1(0x86744138)}}}}else if(L){{u32 s0=uH|QG|a|ZI|Zi;_BK(1)f0=s0|ZK|ZO|Zg|Zp|J0,f1=s0|ZH|ZT|ZY|Zf|Wv;_BF(2)_P1(0xdb1776f6)}}}}}if(G){{u32 s0=e|y|ZX|Zo|YX,s1=L|M|ZI|Zl|Wy,s2=a|S|YL|JQ,s3=N|QU|US|ZI|Zw;_BK(4)f0=s0|uP|UQ|ZJ|Yg|JR,f1=s0|YP|Yq|J3|JJ,f2=s1|qI|VK|ZY|Zs|Yh,f3=s1|pI|UK|ZO|ZU|YQ,f4=s2|Z6|Zn|YH|W9|Wv,f5=s2|Z8|ZM|YI|W3|J0,f6=s3|Z3|ZJ|Yg|W9,f7=s3|Z5|YP|Yq|W3;_BF(8)_P4(0x87a34ea1,0x4c465518,0x9fe74151,0x5da4556e)}}}}else if(I){{u32 s0=B|F|t|c|Jd,s1=e|k|ZI|Zr|WU,s2=UC|Zo|Zz|Yu,s3=rD|Zo|YL|WO,s4=QR|M|ZG|Zi|Zw,s5=T|ZX|Zr|Zy|YX,s6=UR|Jc|Js;_BK(7)f0=s0|ZM|ZR|ZY|Yb|W3,f1=s0|ZN|ZO|YM|Yn|W9,f2=s1|ZC|ZD|ZU|W9|Jr,f3=s1|Z4|ZB|YB|W3|JI,f4=s2|qD|Z6|Y7|WG|JR,f5=s2|pD|QA|Z8|WQ|J3,f6=s3|UD|Z0|Z5|W3|WG,f7=s3|pA|VD|Z3|W9|WQ,f8=s4|qI|UK|ZS|Zs|YQ,f9=s4|pI|VK|ZL|ZU|Yh,fA=s6|Z6|ZJ|Yq|J3,fB=s6|Z8|YP|Yg|JR,fC=s5|ZH|ZY|Zn|YY|J3;_BF(13)_P6(0x54da6c62,0x1a0d7223,0x47cb7136,0x1bdb6d9e,0xdfbc4792,0xce5e47e4)K1(C,0x64dd4afd)}}}}else if(m){{u32 s0=C|ZG|YN|JW,s1=E|ZI|WN|Je,s2=qG|PH|D|ZX|Yu,s3=RI|d|ZI|Zl|YO;_BK(4)f0=s0|Z9|ZK|Zp|Ya|Wc,f1=s0|ZT|YW|Wl|Jq,f2=s1|Z5|ZF|Zm|W5|Wp,f3=s1|Z3|ZE|ZJ|Yx|J4,f4=s2|Z9|ZH|Zp|Yc|Yx,f5=s2|ZA|ZK|ZT|Ye|W5,f6=s3|qK|QI|Z5|ZD|Zn|Wr,f7=s3|pK|PI|Z3|Z4|ZM|Wn;_BF(8)_P4(0xcf1d65bb,0x8a4e707c,0xc4996e3d,0x927e5275)}}}}else if(n){{u32 s0=E|ZG|YL|Jk,s1=uH|QG|D|ZP|Yt,s2=C|ZI|Yk|JS;_BK(3)f0=s0|Zs|W5|Wp|JK,f1=s0|ZU|Yx|J4|JL,f2=s1|Zn|Ye|Yx|W1,f3=s1|ZM|Yc|W5|WH,f4=s2|Zn|YW|WR|Wc,f5=s2|ZM|Ya|W2|Wl;_BF(6)_P3(0x1c644778,0x52b35939,0x593752bf)}}}}}if(!qF){if(!G){if(!B){{u32 s0=h|t|c|X|JQ,s1=e|a|i|Zw|J5,s2=UC|Zw|Y0|Js,s3=F|T|X|ZG|Zw|Zy,s4=h|c|d|ZP|Zo|Y6,s5=y|D|ZG|Zr|Wy;_BK(6)f0=s0|ZC|ZL|ZU|Yb|WA,f1=s0|ZB|ZS|YB|YM|W4,f2=s1|PL|VM|Z2|ZO|ZU|ZW,f3=s1|QL|UM|Z7|ZY|ZZ|YB,f4=s2|qD|QA|Z7|Ze|W0,f5=s2|pD|PA|A|Z2|Zh|Yw,f6=s5|PP|UQ|Ze|Zp|YQ,f7=s5|QP|VQ|ZT|Zh|Yh,f8=s3|ZH|ZL|Zs|Wo|J2,f9=s4|ZO|Ze|Zs|Wn|Jh;_BF(10)_P4(0xc097e390,0x9380fa5f,0xc264feb2,0x45a5e668)K1(8,0xf090c50f)K1(9,0xa387dcc0)}}}}if(!L){{u32 s0=h|e|k|X|ZP|Zw,s1=F|x|rD|Zw|WD,s2=QG|VH|ZX|Wy,s3=j|Y6|J5|JS,s4=k|d|ZG|Zw|Jg,s5=y|E|ZP|Zl|JZ;_BK(6)f0=s0|ZM|Yq|W4|We,f1=s0|Yg|Yn|WA|JB,f2=s1|pA|UD|Z7|ZZ|YU,f3=s1|qA|VD|A|Z2|ZW|YT,f4=s2|ZS|ZW|Zp|Yp,f5=s2|ZL|ZT|ZZ|Yo,f6=s5|ZA|Zh|Zm|YF|Wg,f7=s5|Z9|ZJ|Ze|YG|JD,f8=s3|ZO|Zp|YQ|Yy,f9=s4|Zc|Zh|Zn|W7|JI;_BF(10)_P4(0x8e40fdd1,0x9e74e21a,0x4e21edee,0xb72f829)K1(8,0xbbb7fec9)K1(9,0xed50c281)}}}}if(!N){{u32 s0=uS|VU|D|ZP|Zl,s1=rD|d|Zd|Zo|Wz,s2=rD|X|Zk|Zl|WD,s3=O|i|C|ZI|Zk|Zw;_BK(4)f0=s0|ZW|Zp|Y9|YQ,f1=s0|ZT|ZZ|YD|Yh,f2=s1|VD|Z5|ZW|Za|Y7|WK,f3=s1|QA|UD|Z3|ZZ|Zc|W7,f4=s2|UD|Z1|Z4|YR|WA,f5=s2|qA|VD|ZD|YS|W4,f6=s3|Ze|Zp|Y8|YZ|WC,f7=s3|ZT|Zh|YC|YJ|WP;_BF(8)_P4(0x9fa2fda7,0x1aa3c10b,0x8f96e26c,0x8bc4f5af)}}}}if(!b){{u32 s0=uS|UU|E|ZG|Zr,s1=UC|X|Zi|Zl|Y0,s2=QB|UC|d|Zj|Zo,s3=vS|QU|A|i|Jc;_BK(4)f0=s0|ZZ|Zm|YF|JN,f1=s0|ZJ|ZW|YG|JM,f2=s1|qD|Z4|Y1|Yv|JT,f3=s1|pD|PA|ZD|Yf|J2,f4=s2|Z6|Za|Zh|Zs|WK,f5=s2|Z8|ZU|Zc|Ze|W7,f6=s3|Z6|Za|Ze|YP|J1;_BF(7)_P3(0xd175e3e6,0xd386fec4,0x46b3dda3)K1(6,0xc686e06c)}}}}if(B){{u32 s0=k|E|ZI|Zk|Zl;_BK(1)f0=s0|ZE|Ze|Zs|YF|JI,f1=s0|ZF|ZU|Zh|YG|Jr;_BF(2)_P1(0x526d621)}}}}else if(L){{u32 s0=ZX|Zj|Zr;_BK(1)f0=s0|Z2|Zh|Zn|W0,f1=s0|Z7|ZM|Ze|Yw;_BF(2)_P1(0x4bf1c860)}}}}else if(N){{u32 s0=X|ZX|Zo|JV;_BK(1)f0=s0|ZD|ZT|Yv|J2,f1=s0|Z4|YE|Yf|JT;_BF(2)_P1(0x5a13c816)}}}}}if(!I){if(!B){{u32 s0=e|F|y|X|Jc,s1=y|d|Zl|Zy|J5,s2=k|E|ZG|Zw|WX;_BK(3)f0=s0|Z4|ZB|ZT|Wg|JT,f1=s0|ZC|ZD|YE|J2|JD,f2=s2|ZF|ZZ|Zs|YG|We,f3=s2|ZE|ZU|ZW|YF|JB,f4=s1|ZZ|Za|Zp|Wr|JJ;_BF(5)_P2(0x13eec153,0x96dcc4ab)K1(4,0x70fefe03)}}}}if(!L){{u32 s0=ZP|Zo|J7,s1=h|j|ZX|Y6|JW,s2=F|x|O|d|ZX|Zw;_BK(3)f0=s0|Z7|ZW|Zn|YT,f1=s0|Z2|ZM|ZZ|YU,f2=s2|ZJ|ZO|ZW|YJ|W7,f3=s2|ZY|ZZ|YP|YZ|WK,f4=s1|Z2|Zn|Yw|Yy;_BF(5)_P2(0xd80bdaea,0x1a48ced5)K1(4,0x2d9dc9cd)}}}}if(!N){{u32 s0=t|vS|A|S|ZI|Zl,s1=pC|UB|RA|S|Zd|Zo,s2=a|X|S|Zk|Jd,s3=QU|VS|X|ZP|Zr,s4=O|i|E|ZI|Zi|Zr;_BK(5)f0=s1|qD|ZZ|Y1|J8|JM,f1=s1|pD|PA|ZW|Wx|JN,f2=s2|Z5|Zs|YH|Yj|W4,f3=s2|Z3|ZU|YI|Yd|WA,f4=s3|Z4|ZT|YS|W4,f5=s3|ZD|YE|YR|WA,f6=s4|PO|UN|Z8|ZZ|Zs|WP,f7=s4|QO|VN|Z6|ZU|ZW|WC,f8=s0|Z6|ZF|Ze|YB|Wx;_BF(9)_P4(0x9e9fedc4,0xbaacea3,0xc9e9da9c,0x58bdd76c)K1(8,0x4f4ed4e6)}}}}if(!b){{u32 s0=vS|VU|C|ZG|Zw,s1=rD|S|Zj|Zo|Yr,s2=O|i|D|Zd|Jd;_BK(3)f0=s0|Z7|Z9|Ze|Zn|Y8,f1=s0|Z2|ZA|ZM|Zh|YC,f2=s1|UD|Z1|Ze|J8|JL,f3=s1|qA|VD|Zh|Wx|JK,f4=s2|ZW|Zn|Y9|YJ|Ww,f5=s2|ZM|ZZ|YD|YZ|J1;_BF(6)_P3(0x20cc125,0xc28ff16c,0x166ac92d)}}}}if(B){{u32 s0=y|D|ZI|Zi|Zo;_BK(1)f0=s0|QP|UQ|ZZ|Zp|Yh,f1=s0|PP|VQ|ZT|ZW|YQ;_BF(2)_P1(0xd65ff4e2)}}}}else if(L){{u32 s0=QG|UH|ZP|Zi,s1=y|E|ZX|Zd|Zw;_BK(2)f0=s0|ZY|Zh|Zp|Yo,f1=s0|ZO|ZT|Ze|Yp,f2=s1|Z9|ZW|Zm|YG|JJ,f3=s1|uP|UQ|ZA|ZJ|ZZ|YF;_BF(4)_P2(0xdddbff64,0x9888eaa3)}}}}}if(!m){if(!B){{u32 s0=k|ZI|JV|Jk,s1=F|O|ZX|Y6|Je;_BK(2)f0=s0|ZC|ZJ|Zc|Zg|We,f1=s0|ZB|Za|Zf|YP|JB,f2=s1|ZN|ZQ|ZS|Zp|YJ;_BF(3)_P1(0xd71cd6bd)K1(2,0xb62eeded)}}}}if(!L){{u32 s0=F|uH|x|QG|c|ZX,s1=pG|PH|QU|y|J5;_BK(2)f0=s0|ZL|ZR|ZT|Zf|Jh,f1=s0|ZN|ZS|Zg|YE|JY,f2=s1|ZJ|Za|JD|JP,f3=s1|ZB|ZQ|Zc|YP|Wg;_BF(4)_P2(0x99cbc8fc,0xdc98dd3b)}}}}if(!N){{u32 s0=M|E|ZX|Zk|JW,s1=uH|PG|T|d|ZI|Zi,s2=M|C|ZP|Zj|Je;_BK(3)f0=s0|Z8|ZE|Zn|WE|Wp,f1=s0|Z6|ZF|ZM|Yz|J4,f2=s1|PM|UL|Z5|Zc|Zg|Zn,f3=s1|QM|VL|Z3|ZM|Za|Zf,f4=s2|ZA|ZK|Zs|YC|Wj,f5=s2|Z9|ZH|ZU|Y8|Wu;_BF(6)_P3(0x8829c88a,0xdb3ed145,0xcd7add4d)}}}}if(!b){{u32 s0=e|VS|ZG|JS,s1=uH|PG|M|D|ZI|Zj,s2=T|C|ZG|Zk|Jp;_BK(3)f0=s0|ZJ|Za|Zg|YR,f1=s0|Zc|Zf|YP|YS,f2=s1|Zs|Y9|Yz|Jq,f3=s1|Z9|ZK|ZU|YD|WE,f4=s2|Z7|Zp|YY|Ya|WB,f5=s2|Z2|ZT|YW|Yi|WF;_BF(6)_P3(0x69fc6f4,0xc6fed6cb,0x865de68b)}}}}if(B){{u32 s0=O|RI|ZP|Zj|Zw;_BK(1)f0=s0|ZB|ZS|Zn|YJ|WF,f1=s0|ZC|ZL|ZM|YZ|WB;_BF(2)_P1(0x4668db44)}}}}else if(b){{u32 s0=h|e|uH|QG|ZG;_BK(1)f0=s0|Z5|ZQ|ZU|JA,f1=s0|Z3|Zb|YB|Wk;_BF(2)_P1(0x34fe37a)}}}}}if(!n){if(!B){{u32 s0=h|O|ZP|Y6|Jk,s1=k|ZG|Je|Js,s2=x|a|J5|Jp,s3=O|RI|J7|Jd;_BK(4)f0=s1|ZU|Zg|WZ|JB,f1=s1|Zf|YB|WS|We,f2=s2|Z2|ZJ|ZS|Yd|J6,f3=s2|Z7|ZL|YP|Yj|JX,f4=s3|ZC|ZY|Zn|YZ|J6,f5=s3|ZM|YJ|JO|JX,f6=s0|ZL|Zn|YJ|Jb;_BF(7)_P3(0x4136e1b9,0x17d1ddf1,0xd592c9ce)K1(6,0x2004dae9)}}}}if(!L){{u32 s0=uH|PG|y|ZX|Js,s1=h|qG|PH|x|c|ZP;_BK(2)f0=s0|ZU|Zb|Wg|Wk,f1=s0|ZQ|YB|JA|JD,f2=s1|ZB|ZM|ZS|Zf|Jh,f3=s1|ZC|ZL|Zg|Yn|JY;_BF(4)_P2(0x4ab2ea3f,0xfe1fff8)}}}}if(!N){{u32 s0=rD|RI|Zj|Zl|WJ,s1=M|C|ZX|Zi|Jk,s2=M|E|ZP|Zd|JS,s3=pG|PH|T|d|ZG|Zj,s4=T|RI|D|ZP|Zd|Zo;_BK(5)f0=s0|UD|Z1|Zc|YR|WB,f1=s0|qA|VD|Za|YS|WF,f2=s1|Zm|Y8|WH|Wj,f3=s1|ZJ|YC|W1|Wu,f4=s2|Zp|WE|Wp|JM,f5=s2|ZT|Yz|J4|JN,f6=s3|PM|VL|Z3|Zc|Zg|Zp,f7=s3|QM|UL|Z5|ZT|Za|Zf,f8=s4|Z2|Zn|Ye|Ws|J6,f9=s4|Z7|ZM|Yc|Wo|JX;_BF(10)_P5(0xcf16e248,0x5b50ea49,0x1e03ff8e,0x4d14e641,0x1bf3da09)}}}}if(!b){{u32 s0=e|US|ZI|JW,s1=t|vS|A|RI|JQ,s2=qC|UB|RA|RI|Zd|Zl,s3=pG|PH|M|D|ZG|Zi,s4=M|RI|d|ZP|Zk|Zo,s5=T|RI|E|ZG|Zi|Zw;_BK(6)f0=s0|Z8|ZU|Zg|Wk,f1=s0|Z6|Zf|YB|JA,f2=s2|qD|Zc|Y1|Yv|JX,f3=s2|pD|PA|Za|Yf|J6,f4=s3|Zm|YD|Yz|W2,f5=s3|ZJ|Y9|WE|WR,f6=s4|PI|UK|Z6|ZD|Zs|WK,f7=s4|QI|VK|Z4|Z8|ZU|W7,f8=s5|Z3|Zs|YF|Yi|JX,f9=s5|Z5|ZU|YG|YY|J6,fA=s1|Z5|YB|WB|WS;_BF(11)_P5(0x90b5f1f0,0x9306fee0,0x50d4e1cf,0x633dd87,0x5524c448)K1(A,0x42d7c7c2)}}}}if(b){{u32 s0=e|qG|F|PH|ZI;_BK(1)f0=s0|ZJ|ZQ|Zc|Yf,f1=s0|Za|Zb|YP|Yv;_BF(2)_P1(0x9565d47e)}}}}}if(G){{u32 s0=j|ZP|YO|Je,s1=M|i|ZG|Zr|Yk,s2=QU|T|YV|JQ,s3=a|E|ZP|Zl|WN,s4=a|D|ZG|Zr|Yu,s5=VR|ZX|Zw|Jg;_BK(6)f0=s0|uK|VI|Z3|Zn|Wk,f1=s0|vK|UI|Z5|ZM|JA,f2=s1|qI|UK|Z4|Z6|Zm|J1,f3=s1|pI|VK|Z8|ZD|ZJ|Ww,f4=s2|Z7|ZS|ZU|Ws|J3,f5=s2|Z2|ZL|YB|Wo|JR,f6=s3|Z3|Zm|YG|J0|JR,f7=s3|Z5|ZJ|YF|Wv|J3,f8=s4|Z7|Zp|Yd|Ye|J3,f9=s4|Z2|ZT|Yc|Yj|JR,fA=s5|Za|Zp|Yf|J3;_BF(11)_P5(0x94b2dbe7,0xdf95e021,0xce77e057,0x8c82f9ee,0xc255e7af)K1(A,0x64f4ed4e)}}}}else if(I){{u32 s0=t|O|ZI|Zo|YX,s1=j|ZX|Ym|Jk,s2=a|C|ZP|Zo|Yk,s3=b|US|ZP|Zl|Zy;_BK(4)f0=s0|ZJ|ZN|ZS|YZ|J3,f1=s0|ZL|ZR|YJ|YP|JR,f2=s1|uK|VI|Za|Zp|Yv,f3=s1|vK|UI|ZT|Zc|Yf,f4=s2|Z2|Zn|Ya|W3|Wv,f5=s2|Z7|ZM|YW|W9|J0,f6=s3|Zc|Zp|YR|W9;_BF(7)_P3(0x47bfd4dd,0x298ece3,0x5ffbdb2d)K1(6,0xf70effc4)}}}}else if(m){{u32 s0=S|ZX|YL|JS;_BK(1)f0=s0|Z8|ZE|Zn|Wl|Wx,f1=s0|Z6|ZF|ZM|Wc|J8;_BF(2)_P1(0x992bc8c3)}}}}else if(n){{u32 s0=t|RI|YV|Jc,s1=S|ZP|WN|JW;_BK(2)f0=s0|pK|QI|ZJ|ZO|Yp,f1=s0|qK|PI|ZY|YP|Yo,f2=s1|Zp|Wl|Wx|JM,f3=s1|ZT|Wc|J8|JN;_BF(4)_P2(0x4a26c7f9,0xf01ffc7)}}}}}if(pF){if(!G){{u32 s0=uG|UH|i|ZG|YO,s1=X|ZP|Yk|Jn,s2=QU|j|ZP|Zu|YV;_BK(3)f0=s0|Z6|Za|Ze|Zn|Ww,f1=s0|Z8|ZM|Zc|Zh|J1,f2=s1|PK|VI|Z3|Zm|WG,f3=s1|QK|UI|Z5|ZJ|WQ,f4=s2|ZU|ZY|Yp|W6,f5=s2|ZO|YB|Yo|Yy;_BF(6)_P3(0x96e74355,0xddc07893,0xcc2278e5)}}}}if(!I){{u32 s0=pH|UG|i|ZI|Ym;_BK(1)f0=s0|Z8|Za|Ze|Zp|WC,f1=s0|Z6|ZT|Zc|Zh|WP;_BF(2)_P1(0xcd7451)}}}}if(!m){{u32 s0=M|S|ZX|Zv|Yt,s1=B|a|ZP|Zq|JZ,s2=QU|O|ZX|Zt|YX,s3=y|ZP|Zv|Y6|YV;_BK(4)f0=s0|Z8|ZF|Zm|YI|Wj,f1=s0|Z6|ZE|ZJ|YH|Wu,f2=s1|Z2|ZO|Zb|Zp|Wv,f3=s1|Z7|ZQ|ZT|ZY|J0,f4=s2|ZL|ZN|ZU|Zb|YZ,f5=s2|ZQ|ZR|ZS|YB|YJ,f6=s3|Zc|Zn|Wg|Jb;_BF(7)_P3(0xd0596bb7,0x3f87ffe,0xc1bb6bc1)K1(6,0xab0d5b17)}}}}if(!n){{u32 s0=t|T|ZP|Zt|YV,s1=rD|Zq|Yu|Wz,s2=QB|UC|Zq|YL,s3=PR|a|ZX|Zd|Zu,s4=c|ZP|Zq|Zy|WU,s5=B|F|k|ZG|Zt|Y6;_BK(6)f0=s0|Z7|ZJ|ZL|Zb|Ws,f1=s0|Z2|ZQ|ZS|YP|Wo,f2=s1|UD|Z8|Zb|Y1|JA,f3=s1|PA|VD|Z6|ZQ|Wk,f4=s2|Z3|Zf|Zm|JA,f5=s2|Z5|ZJ|Zg|Wk,f6=s3|Z7|ZL|Zf|Zp|J0,f7=s3|Z2|ZS|ZT|Zg|Wv,f8=s4|ZL|Zm|JG|JY,f9=s5|Zf|Zp|We|Wk;_BF(10)_P4(0x48735f4b,0xc150641f,0x9d4078b7,0x90026d74)K1(8,0x787479d4)K1(9,0x36a36795)}}}}if(m){{u32 s0=C|ZP|Zq|Ym;_BK(1)f0=s0|Z7|Z9|Zp|YC|Wl,f1=s0|Z2|ZA|ZT|Y8|Wc;_BF(2)_P1(0x84087e39)}}}}else if(n){{u32 s0=E|ZP|Zv|Yt,s1=D|ZG|Zu|YL;_BK(2)f0=s0|Z6|ZA|Zs|YF|Yx,f1=s0|Z8|Z9|ZU|YG|W5,f2=s1|Zn|YD|YQ|W5,f3=s1|ZM|Y9|Yh|Yx;_BF(4)_P2(0x57715cfa,0x19a642bb)}}}}}else if(qF){if(!G){{u32 s0=pH|PR|VG|ZI|Zk,s1=B|vG|VH|ZI|JZ;_BK(2)f0=s0|ZL|Ze|Zn|Jq,f1=s0|Z9|ZK|ZM|ZS|Zh,f2=s1|ZY|ZZ|Zp|WR,f3=s1|ZO|ZT|ZW|W2;_BF(4)_P2(0xe4d3e2,0x534f66c)}}}}if(!I){{u32 s0=B|qH|VG|ZG|WX,s1=vG|PR|UH|ZG|Zd,s2=ZI|Zy|YX|Jn;_BK(3)f0=s0|Z9|ZK|ZO|ZZ|Zn,f1=s0|ZM|ZW|ZY|Jq,f2=s1|ZS|Ze|Zp|W2,f3=s1|ZL|ZT|Zh|WR,f4=s2|Z9|ZH|ZS|Zn|W6;_BF(5)_P2(0x931ec168,0x96cee4e6)K1(4,0x6688d24f)}}}}if(!m){{u32 s0=h|t|UR|ZP|Zu,s1=M|E|ZI|Zq|Yu,s2=M|D|ZX|Zt|WN,s3=T|d|ZX|Zt|YO,s4=B|c|ZI|Zu|JV,s5=x|k|ZX|Zv|WU;_BK(6)f0=s0|Z8|ZU|Zb|Yq,f1=s0|Z6|ZQ|YB|Yg,f2=s1|Z5|ZE|Zn|YF|Yz,f3=s1|Z3|ZF|ZM|YG|WE,f4=s2|Z2|ZA|Zs|Yc|WE,f5=s2|Z7|Z9|ZU|Ye|Yz,f6=s3|PM|UL|Z8|ZD|Zf|Zn,f7=s3|QM|VL|Z4|Z6|ZM|Zg,f8=s4|ZO|ZR|ZT|Zg|Yb,f9=s4|ZN|ZY|Zf|YE|YM,fA=s5|ZD|ZJ|JH|JI,fB=s5|Z4|YP|JG|Jr;_BF(12)_P6(0x485af8f8,0xc33cd308,0x8debcd49,0x902bcac7,0xd2ded37e,0x9c09cd3f)}}}}if(!n){{u32 s0=t|N|US|ZX|Zq,s1=M|C|ZI|Zv|YO,s2=O|ZG|Zv|Zy|YV,s3=x|y|ZI|Zt|YX;_BK(4)f0=s0|Z5|ZU|Zf|Yg,f1=s0|Z3|Zg|YB|Yq,f2=s1|Zm|YW|Yh|Wu,f3=s1|ZJ|YQ|Ya|Wj,f4=s3|ZQ|ZU|Yg|JJ,f5=s3|uP|UQ|Zb|YB|Yq,f6=s2|ZO|Zn|JP|JU;_BF(7)_P3(0xdba0ea72,0x1045f1cb,0x1a7f1bd)K1(6,0x6b11c16b)}}}}if(I){{u32 s0=j|ZI|Zv|YN;_BK(1)f0=s0|vK|UI|Z4|Z8|ZC|Zp,f1=s0|uK|VI|Z6|ZB|ZD|ZT;_BF(2)_P1(0x498df761)}}}}else if(n){{u32 s0=S|ZG|Zq|Yu;_BK(1)f0=s0|Z3|Z9|Zp|YI|Wc,f1=s0|Z5|ZA|ZT|YH|Wl;_BF(2)_P1(0x4414e445)}}}}}}if(!uE){if(!uF){if(!G){{u32 s0=pH|t|VG|YV|WY,s1=qH|UG|i|Yu|WV,s2=pH|UG|E|Ym|WD,s3=qH|VG|D|YN|Ys,s4=vG|UH|C|Yu|Wf,s5=pH|UG|Zy|YX|WJ,s6=B|j|Zt|Yr|WX,s7=j|S|Zt|WN|Ja;_BK(8)f0=s0|ZL|ZZ|Yh|Wq,f1=s0|A|ZS|ZW|YQ|Wa,f2=s1|Z8|ZZ|Zc|Ww|Ji,f3=s1|Z6|ZW|Za|Wt|J1,f4=s2|Z6|ZF|ZZ|Y5|YF,f5=s2|Z8|ZE|ZW|Zx|YG,f6=s3|Z2|Z9|ZW|YD|YK,f7=s3|Z7|ZA|ZZ|Y4|Y9,f8=s4|Z7|Z9|Ze|Y8|YK,f9=s4|Z2|ZA|Zh|Y4|YC,fA=s6|Z2|Y5|YU|Yy,fB=s6|Z7|Zx|YT|W6,fC=s7|Wd|Wx|JK|Jl,fD=s7|WI|Wm|J8|JL,fE=s5|Z7|ZW|Y5|W0;_BF(15)_P7(0x4854e73c,0xc177dc68,0x755e6c0,0x4982f881,0x4206f307,0x17f7f484,0xd73df02)K1(E,0xe261e7a3)}}}}if(!I){{u32 s0=t|vG|UH|WU|JF,s1=uG|VH|i|Yt|Wh,s2=j|X|Zu|YL|WL,s3=x|YV|WL|Jn,s4=pH|VG|C|Yt|WD,s5=uG|UH|E|YO|Wf,s6=vG|VH|D|Yk|WO,s7=j|d|Zt|WN|Wf,s8=B|F|uG|UH|Zy|Yr,s9=PR|j|Zk|Zv|WJ;_BK(10)f0=s0|Z7|ZZ|YU|Wa,f1=s0|A|Z2|ZW|YT|Wq,f2=s1|Z6|ZZ|Zc|WC|JC,f3=s1|Z8|ZW|Za|WP|Wi,f4=s2|QK|VI|ZD|Yf|Jj,f5=s2|PK|UI|Z4|Yv|WM,f6=s3|Z2|Yw|WW|Wd,f7=s3|A|Z7|W0|WM|Wm,f8=s4|Ze|YA|YC|Yp,f9=s4|Zh|Y2|Y8|Yo,fA=s5|ZZ|YF|Yl|JN,fB=s5|ZW|Y3|YG|JM,fC=s6|ZW|Y9|YA|YQ,fD=s6|ZZ|Y2|YD|Yh,fE=s7|Z8|Zc|YK|W7|Wm,fF=s7|Z6|Za|Y4|WK|Wd,fG=s9|Z7|Y5|Yw|Wm,fH=s9|Z2|Zx|W0|Wd,fI=s8|ZW|ZY|Yh|Yl;_BF(19)_P9(0xde7ed038,0x575deb6c,0x1c7ad0aa,0xd98d0dc,0xd42cc403,0x917fd1c4,0xdfa8cf85,0x894ff3cd,0x840de60e)K1(I,0x744bd0a7)}}}}if(!m){if(!B){{u32 s0=h|e|k|Zq|Wf,s1=F|k|Zv|Zy|Wh,s2=F|x|M|Zq|J9;_BK(3)f0=s0|Zg|Zx|WZ|JB,f1=s0|A|Zf|Y3|WS|We,f2=s2|ZK|YT|WE|WT,f3=s2|A|ZH|YU|Yz|WI,f4=s1|Zc|We|JP|Ji;_BF(5)_P2(0x13cd39b,0x1108cc50)K1(4,0xf719cfac)}}}}if(!L){{u32 s0=h|e|T|Zv|WL,s1=h|t|c|Zt|WO,s2=F|c|Zu|Y6|WL,s3=F|T|Zq|Zy|WO,s4=a|Zv|Yr|JV,s5=O|Zu|WJ|WX;_BK(6)f0=s0|Z2|ZL|Zf|YY|WM,f1=s0|A|Z7|ZS|Zg|Yi|WW,f2=s1|ZB|ZS|Zf|Y4|Jh,f3=s1|A|ZC|ZL|Zg|Y2|JY,f4=s4|Z7|ZL|ZQ|Y2|Yj,f5=s4|A|Z2|ZS|Zb|Y4|Yd,f6=s5|ZQ|Y5|YJ|JO,f7=s5|ZY|Zx|YZ|JP,f8=s2|ZL|ZQ|ZR|Jh|Jj,f9=s3|Z2|ZQ|ZS|YK|Ws;_BF(10)_P4(0x89c9f772,0x4febcdda,0xd82df39f,0x1a6ee7a0)K1(8,0xb9ced1ed)K1(9,0x7feceb45)}}}}if(!N){{u32 s0=e|vS|A|Zt|W8,s1=QC|VB|RA|Zi|Zu,s2=M|d|Zj|Zt|Yr,s3=T|E|Zd|Zq|W8,s4=c|D|Zj|Zv|JF;_BK(5)f0=s1|Za|Zb|Yf|Jj,f1=s1|ZQ|Zc|Yv|WM,f2=s2|Z4|Z8|YK|W7|Wu,f3=s2|Z6|ZD|Y4|WK|Wj,f4=s3|Z5|Zb|YG|YK|YY,f5=s3|Z3|ZQ|Y4|YF|Yi,f6=s4|ZN|Zg|Y9|JY|Jm,f7=s4|ZR|Zf|YD|Wq|Jh,f8=s0|A|Z3|Zf|Y2|WZ;_BF(9)_P4(0x5cfad08e,0xc9cff3e9,0x9ad8ea26,0x4e3dd267)K1(8,0x8d2be9ac)}}}}if(!b){{u32 s0=Zk|Zu|J9,s1=T|D|Zi|Zt|Yr;_BK(2)f0=s0|Za|Zf|YS|Jl,f1=s0|Zc|Zg|YR|WI,f2=s1|Z7|ZQ|Y5|Yc|Wo,f3=s1|Z2|Zb|Zx|Ye|Ws;_BF(4)_P2(0xeacc26,0xd40ff467)}}}}if(B){{u32 s0=a|Zi|Zq|Wz,s1=M|Zj|Zv|WD;_BK(2)f0=s0|Z2|ZL|Zb|Yj|Ji,f1=s0|Z7|ZQ|ZS|Yd|Wt,f2=s1|ZH|Y5|Yw|Wu,f3=s1|ZK|Zx|W0|Wj;_BF(4)_P2(0x51b8c54d,0xc48de62a)}}}}else if(b){{u32 s0=Zt|WD|JV;_BK(1)f0=s0|ZQ|Zc|Y3|Yf,f1=s0|Za|Zb|Yv|Jo;_BF(2)_P1(0xd56fe65c)}}}}}if(!n){if(!B){{u32 s0=a|Zu|WL|Wy,s1=h|x|O|Zv|Wz,s2=M|Zt|Wf|J7;_BK(3)f0=s0|Z7|ZO|Zf|Yd|Ji,f1=s0|Z2|ZY|Zg|Yj|Wt,f2=s1|ZL|YJ|WW|JH,f3=s1|A|ZS|YZ|WM|JG,f4=s2|ZK|Y5|YU|Yz,f5=s2|ZH|Zx|YT|WE;_BF(6)_P3(0xc242d7c7,0x1c3f8,0x5777f4a0)}}}}if(!L){{u32 s0=e|F|y|Zu|WO,s1=y|Zt|WL|Jg;_BK(2)f0=s0|Za|Y3|JD|JP,f1=s0|ZB|ZQ|Zc|Wg|Jo,f2=s1|Zg|Wg|Wk|JC;_BF(3)_P1(0x9c92ef19)K1(2,0x6ab7f32e)}}}}if(!N){{u32 s0=T|C|Zj|Zv|W8,s1=k|C|Zd|Zq|JF;_BK(2)f0=s0|Z2|Zf|YW|Yi|Yl,f1=s0|Z7|Zg|Y3|YY|Ya,f2=s1|QD|QQ|VP|Z1|ZQ|JA,f3=s1|PQ|UP|Zb|WT|Wk;_BF(4)_P2(0x49a1c8e5,0x9d44f0a4)}}}}if(!b){{u32 s0=M|S|Zd|Zt|Wz,s1=a|S|Zk|Zu|WD,s2=QU|VS|Zv|Wf,s3=PH|VG|Zd|Ja,s4=c|C|Zi|Zt|J9;_BK(5)f0=s0|YH|WE|JN|Jj,f1=s0|YI|Yz|WM|JM,f2=s1|Z3|Zg|YK|Yd|J8,f3=s1|Z5|Zf|Y4|Yj|Wx,f4=s2|Za|Zg|Y3|YR,f5=s2|Zc|Zf|YS|Jo,f6=s3|QD|Z1|Z6|Zf|WS,f7=s3|Z8|Zg|WT|WZ,f8=s4|Y8|JE|JP|Jh,f9=s4|ZB|ZQ|YC|Wa|JY;_BF(10)_P5(0x11e3c38e,0x84d6e0e9,0x4695f4d6,0x96c0fb22,0xd393eee5)}}}}if(L){{u32 s0=O|Zk|Zq|Yr;_BK(1)f0=s0|ZC|ZL|Zg|Y5|YZ,f1=s0|ZB|ZS|Zf|Zx|YJ;_BF(2)_P1(0x8994f52a)}}}}else if(b){{u32 s0=Zq|WX|Ja;_BK(1)f0=s0|Zb|Zc|Yv|Jl,f1=s0|ZQ|Za|Yf|WI;_BF(2)_P1(0x9310deac)}}}}}if(G){{u32 s0=pH|VG|YN|WJ;_BK(1)f0=s0|Zc|Yf|Yl|W9,f1=s0|Za|Y3|Yv|W3;_BF(2)_P1(0xcd64c28d)}}}}else if(I){{u32 s0=vG|UH|Yk|Yr;_BK(1)f0=s0|Z5|Y5|W9|JA,f1=s0|Z3|Zx|W3|Wk;_BF(2)_P1(0x5b4ef589)}}}}else if(m){{u32 s0=e|Zu|YX|W8,s1=E|Zt|YO|WL,s2=D|Zq|Yk|Wh,s3=i|Zv|Yt|WO,s4=Zt|Y6|YV|J9;_BK(5)f0=s0|ZY|Y2|Yo|Yx,f1=s0|A|ZO|Y4|Yp|W5,f2=s1|uD|Z6|ZF|Y1|YG|Wl,f3=s1|Z8|ZE|YF|WW|Wc,f4=s2|Z7|Z9|YD|Wc|JC,f5=s2|Z2|ZA|Y9|Wi|Wl,f6=s3|Z8|Za|YA|Wl|Ww,f7=s3|Z6|Zc|Y2|Wc|J1,f8=s4|QD|Z1|Z2|YU|W5;_BF(9)_P4(0x85dae997,0x96cbf4c3,0xd81cea82,0x50e9ce6b)K1(8,0x2fefe908)}}}}else if(n){{u32 s0=C|Zu|Yu|WL;_BK(1)f0=s0|YC|YQ|Yx|Ji,f1=s0|Y8|Yh|W5|Wt;_BF(2)_P1(0x45b2d600)}}}}}if(!vF){if(!G){{u32 s0=B|F|t|j|Zt|WD,s1=pH|B|VG|Wh|J7,s2=vG|PR|VH|Zi|Wh,s3=j|Zu|Y6|YX|WV,s4=pH|VG|S|YO|Ys,s5=uG|UH|X|YN|Wb,s6=uG|QU|VH|WU|Wb,s7=i|Ym|WJ|Jn,s8=vG|UH|d|Ym|WY,s9=j|E|Zu|YL|WY,sA=j|D|Zv|Yt|Ja;_BK(11)f0=s0|ZK|Y3|YT|Yy,f1=s0|ZH|YU|W6|Jo,f2=s1|ZO|Ze|W1|JC,f3=s1|ZY|Zh|WH|Wi,f4=s2|ZK|ZZ|YU|Ji,f5=s2|ZH|ZW|YT|Wt,f6=s4|Z3|ZE|Zh|YA|YI,f7=s4|Z5|ZF|Ze|Y2|YH,f8=s5|Zc|YK|YR|W4,f9=s5|Za|Y4|YS|WA,fA=s6|ZH|ZW|Y2|YU,fB=s6|A|ZK|ZZ|Y4|YT,fC=s7|Z3|ZD|Yl|WP|Wm,fD=s7|Z4|Z5|Y3|WC|Wd,fE=s8|Z6|ZD|Ze|WK|Jl,fF=s8|Z4|Z8|Zh|W7|WI,fG=s9|Yy|Wp|JE|JM,fH=s9|W6|Wa|J4|JN,fI=sA|QD|Z1|YD|W2|W6,fJ=sA|Y9|Yy|WR|WT,fK=s3|ZS|WR|Wd|JC;_BF(21)_P10(0x51176641,0x52a46951,0x57744cdf,0x14305e7f,0xcf037a7b,0xdee17a0d,0x842441bd,0x62645b4,0x1e1667bd,0x50c179fc)K1(K,0xa7327a76)}}}}if(!I){{u32 s0=qH|PR|VG|Zj|WV,s1=B|vG|UH|WV|Wy,s2=vG|UH|S|Ym|WO,s3=pH|UG|X|Yk|W8,s4=qH|QU|UG|YV|W8,s5=pH|VG|d|YO|JF,s6=j|C|Zt|YN|WY;_BK(7)f0=s0|ZL|ZZ|WH|JC,f1=s0|ZS|ZW|W1|Wi,f2=s1|ZH|Ze|Yw|Ji,f3=s1|ZK|Zh|W0|Wt,f4=s2|Zh|YI|YK|JL,f5=s2|Ze|Y4|YH|JK,f6=s3|Z8|YA|W4|WZ,f7=s3|Z6|Y2|WA|WS,f8=s4|ZL|ZW|Y4|W2,f9=s4|A|ZS|ZZ|Y2|WR,fA=s5|QD|Z1|Z8|ZD|Ze|Wn,fB=s5|Z4|Z6|Zh|WT|Wr,fC=s6|ZA|ZK|YC|Wm|Jl,fD=s6|Z9|ZH|Y8|WI|Wd;_BF(14)_P7(0xc15e7bdb,0xc48e5e55,0x821a697b,0x59294d7f,0x48cb4d09,0x900c72b0,0xcd6f457e)}}}}if(!m){if(!B){{u32 s0=y|Zv|WV|Js,s1=k|Zq|WJ|Wy,s2=T|Zv|WX|Ja;_BK(3)f0=s0|ZC|ZD|Zg|WW|JJ,f1=s0|uP|UQ|A|Z4|ZB|Zf|WM,f2=s1|Zg|Yl|WG|We,f3=s1|Zf|Y3|WQ|JB,f4=s2|QD|Z1|ZK|ZO|Zb|Yi,f5=s2|ZH|ZQ|ZY|YY|WT;_BF(6)_P3(0xc01d5984,0x47dc415e,0x9339791f)}}}}if(!L){{u32 s0=F|t|O|Zu|Wf,s1=h|O|Zt|Y6|Wh,s2=c|Zt|Wb|JZ;_BK(3)f0=s0|ZY|Y3|Jb|Jf,f1=s0|Zb|JO|JU|Jo,f2=s2|ZL|YA|YM|JH,f3=s2|ZS|Y2|Yb|JG,f4=s1|ZN|ZO|Zf|JC|Jf;_BF(5)_P2(0x5c8e7565,0x90b5f1f)K1(4,0xaaab6952)}}}}if(!N){{u32 s0=e|US|Zu|Wz,s1=pH|UG|RI|Zd|WO,s2=VS|Zt|Zy|Ys,s3=T|S|Zk|Zv|Yr,s4=O|D|Zi|Zq|J9;_BK(5)f0=s0|ZD|Zb|Yv|WW,f1=s0|A|Z4|ZQ|Yf|WM,f2=s1|Z8|YA|Yg|WF,f3=s1|Z6|Y2|Yq|WB,f4=s3|Z8|Zg|YH|Yi|Yl,f5=s3|Z6|Zf|Y3|YI|YY,f6=s4|QD|Z1|ZR|Zb|Yc|JU,f7=s4|ZN|ZQ|Ye|WT|Jf,f8=s2|Z3|Zg|YA|WQ;_BF(9)_P4(0x1a1a424b,0x19a94d5b,0x89bd5299,0x5d586ad8)K1(8,0xec3f5e7c)}}}}if(!b){{u32 s0=M|C|Zi|Zt|WV,s1=a|C|Zj|Zu|Ys,s2=O|E|Zd|Zt|JF;_BK(3)f0=s0|Z2|ZA|YW|Yz|Jj,f1=s0|Z7|Z9|Ya|WE|WM,f2=s1|ZH|Zf|YC|YK|Yd,f3=s1|ZK|Zg|Y4|Y8|Yj,f4=s2|QO|UN|ZQ|Yv|JE,f5=s2|PO|VN|Zb|Yf|Wa;_BF(6)_P3(0xd1ff59f2,0x44ca7a95,0x138f7499)}}}}if(L){{u32 s0=y|Zj|Zq|W8;_BK(1)f0=s0|Z4|Y5|JH|JJ,f1=s0|uP|UQ|ZD|Zx|JG;_BF(2)_P1(0x49886f56)}}}}}if(!n){if(!B){{u32 s0=e|F|M|Zt|WJ,s1=F|x|c|Zq|WV,s2=T|Zu|WD|JV,s3=F|a|Zt|Zy|Wb;_BK(4)f0=s0|Z2|Y3|YT|Yz,f1=s0|Z7|YU|WE|Jo,f2=s1|ZQ|YM|Wt|JO,f3=s1|A|ZY|Yb|Wi|JP,f4=s2|ZK|ZQ|ZY|Zx|YY,f5=s2|A|ZH|ZO|Zb|Y3|Yi,f6=s3|ZH|ZO|ZQ|Yl|J0;_BF(7)_P3(0x11976665,0x13647b47,0xd54641ef)K1(6,0x72875935)}}}}if(!L){{u32 s0=t|a|RD|Zu|J5,s1=k|Zt|Wz|JV,s2=y|Zu|Wb|J7,s3=F|M|Zu|Y6|WY;_BK(4)f0=s0|ZH|ZL|Zb|Yj|Wa,f1=s0|A|ZK|ZQ|ZS|Yd|Wq,f2=s1|Zb|Yg|WM|JI,f3=s1|A|ZQ|Yq|WW|Jr,f4=s2|ZB|ZD|Zb|Y5|Wg,f5=s2|Z4|Zx|JD|Jb,f6=s3|ZO|YQ|WE|JE;_BF(7)_P3(0xd8b259aa,0x5db36506,0xda727ddc)K1(6,0xbba266fa)}}}}if(!N){{u32 s0=M|D|Zj|Zv|Wz,s1=uG|UH|RI|Zk|Ys,s2=a|D|Zi|Zq|WD,s3=vS|x|A|Zq|WY;_BK(4)f0=s0|uD|Y1|Yc|Yh|Wj,f1=s0|YQ|Ye|WW|Wu,f2=s1|Z4|YK|YR|WF,f3=s1|ZD|Y4|YS|WB,f4=s2|ZK|ZQ|YA|YD|Wv,f5=s2|ZH|Zb|Y2|Y9|J0,f6=s3|A|Z3|Zg|Yg|Wa;_BF(7)_P3(0x4c516570,0x8f837a5f,0xd9644617)K1(6,0x8db44399)}}}}if(!b){{u32 s0=vS|VU|Zv|WJ,s1=M|E|Zk|Zu|WV,s2=T|d|Zi|Zv|Wz,s3=M|i|Zj|Zq|WD,s4=a|E|Zd|Zt|Ys,s5=O|C|Zj|Zu|JF;_BK(6)f0=s0|ZD|Zg|Y5|YS,f1=s0|Z4|Zf|Zx|YR,f2=s1|YG|Wu|JC|JL,f3=s1|YF|Wi|Wj|JK,f4=s2|PM|VL|Z4|Z8|Zb|JC,f5=s2|QM|UL|Z6|ZD|ZQ|Wi,f6=s3|Z3|Za|Yl|WP|Wu,f7=s3|Z5|Zc|Y3|WC|Wj,f8=s4|Z6|Zb|Yj|Yl|J4,f9=s4|Z8|ZQ|Y3|Yd|Wp,fA=s5|YW|JG|Jf|Jl,fB=s5|Ya|WI|JH|JU;_BF(12)_P6(0x756613,0x2867b31,0x519162fe,0xc4a44199,0x97b35856,0xc0f6565a)}}}}if(B){{u32 s0=k|Zi|Zu|Yr,s1=T|Zk|Zt|J9;_BK(2)f0=s0|ZQ|Yl|WQ|JI,f1=s0|Zb|Y3|WG|Jr,f2=s1|QD|Z1|ZH|ZL|Zf|YY,f3=s1|ZK|ZS|Zg|Yi|WT;_BF(4)_P2(0xd42653d4,0xc36b95)}}}}else if(L){{u32 s0=c|Zd|Zv|W8;_BK(1)f0=s0|Zb|YA|Yb|JO,f1=s0|ZY|Y2|YM|Jb;_BF(2)_P1(0x9af14d95)}}}}else if(N){{u32 s0=h|e|Zq|WL,s1=F|Zv|Zy|WO;_BK(2)f0=s0|Z4|Zf|YS|WW,f1=s0|A|ZD|Zg|YR|WM,f2=s1|Z6|ZQ|YA|WG;_BF(3)_P1(0x89e050c1)K1(2,0x7fc54cf6)}}}}}if(G){{u32 s0=j|Zt|WN|WV;_BK(1)f0=s0|uK|UI|Z8|WQ|Ji,f1=s0|vK|VI|Z6|WG|Wt;_BF(2)_P1(0x88375f58)}}}}else if(m){{u32 s0=S|Zu|Ym|Wh,s1=B|Zu|Ys|Wy;_BK(2)f0=s0|Z3|ZE|YH|W5|Ji,f1=s0|Z5|ZF|YI|Yx|Wt,f2=s1|ZO|YK|Yx|WR,f3=s1|ZY|Y4|W2|W5;_BF(4)_P2(0x85ae4c7c,0xc33a7b52)}}}}else if(n){{u32 s0=PR|Zi|Zq|WO,s1=d|Zu|Yk|Wb,s2=X|Zt|YO|WY,s3=x|Zv|YX|WY;_BK(4)f0=s0|ZL|YK|W2|Wl,f1=s0|ZS|Y4|WR|Wc,f2=s1|Z3|Z4|Y5|Wl|Wn,f3=s1|Z5|ZD|Zx|Wc|Wr,f4=s2|uI|PK|Z3|Wk|Jm,f5=s2|vI|QK|Z5|Wq|JA,f6=s3|ZY|W5|WH|Wa,f7=s3|A|ZO|Yx|W1|Wq;_BF(8)_P4(0x50c069d8,0x5d827c1b,0x94a743d4,0x854543a2)}}}}}if(uF){{u32 s0=G|e|Zr|YX|Ja,s1=G|i|Zl|WN|Wz,s2=G|E|Zw|YN|Ys,s3=G|D|Zo|Ym|WD,s4=I|C|Zr|YL|Ys,s5=PJ|Zr|Ym|Wb,s6=G|Zw|Y6|YV|Wb,s7=uH|m|QG|YN|JF,s8=qG|n|PH|Yk|WY;_BK(9)f0=s0|ZO|ZW|WH|Wq,f1=s0|A|ZY|ZZ|W1|Wa,f2=s1|Z5|ZD|ZW|Ww|Ji,f3=s1|Z3|Z4|ZZ|Wt|J1,f4=s2|Z3|ZF|ZW|Y5|Wp,f5=s2|Z5|ZE|ZZ|Zx|J4,f6=s3|Z9|ZH|ZZ|YK|Ye,f7=s3|ZA|ZK|ZW|Y4|Yc,f8=s4|Zh|YA|Ya|WR,f9=s4|Ze|Y2|YW|W2,fA=s5|Z6|ZB|ZD|Yl|W3,fB=s5|Z4|Z8|ZC|Y3|W9,fC=s7|Z4|Z5|JG|Jl,fD=s7|Z3|ZD|WI|JH,fE=s8|QD|Z1|Z3|Zg|WG,fF=s8|Z5|Zf|WQ|WT,fG=s6|ZA|ZK|ZL|ZZ|Y5;_BF(17)_P8(0x341fcbe,0x8a62c7ea,0x4c40fd42,0x297e303,0x9f39df81,0x8671d90f,0x4bffd7a4,0xddd5e0a0)K1(G,0xa974fc21)}}}}else if(vF){{u32 s0=I|QR|Zk|Zo|Wz,s1=G|L|Zr|WL|WX,s2=m|RI|Zw|Yt|Wf,s3=G|S|Zr|Yk|WD,s4=I|X|Zw|YO|Yr,s5=I|x|Zl|YX|Yr,s6=I|d|Zr|Yk|J9;_BK(7)f0=s0|ZO|ZW|Yh|JC,f1=s0|ZY|ZZ|YQ|Wi,f2=s1|ZL|Zh|YQ|JC,f3=s1|ZS|Ze|Yh|Wi,f4=s2|Z5|YA|WB|Wk,f5=s2|Z3|Y2|WF|JA,f6=s3|Z6|ZE|Ze|YA|Wx,f7=s3|Z8|ZF|Zh|Y2|J8,f8=s4|Z5|YA|WA|WQ,f9=s4|Z3|Y2|W4|WG,fA=s5|ZO|ZZ|Y4|Yo,fB=s5|A|ZW|ZY|Y2|Yp,fC=s6|QD|Z1|Z5|Zc|Zh|Wn,fD=s6|Z3|Za|Ze|WT|Wr;_BF(14)_P7(0x8a4b6059,0x19b172d3,0x52bc56d9,0x5f2545fd,0x123c56fd,0x3de568b,0xdb196932)}}}}}if(!vE){if(!uF){if(!G){{u32 s0=e|uG|VH|WU|Wz,s1=vG|VH|Zy|YV|Ys,s2=QR|j|Zd|Zu|WO,s3=qH|UG|C|YN|W8,s4=vG|VH|E|WN|Wb,s5=uG|UH|D|Yu|WJ,s6=d|YO|Wb|Jn,s7=vG|UH|i|YO|Ja,s8=j|X|Zv|Yk|WY,s9=QU|j|Zt|YV|WY;_BK(10)f0=s0|ZH|Ze|Yw|Wi,f1=s0|A|ZK|Zh|W0|Wt,f2=s2|ZH|Y5|W0|Wm,f3=s2|ZK|Zx|Yw|Wd,f4=s3|Ze|Y8|YA|W2,f5=s3|Zh|Y2|YC|WR,f6=s4|ZZ|Yl|J4|JM,f7=s4|ZW|Y3|Wp|JN,f8=s5|ZW|YA|YD|WH,f9=s5|ZZ|Y2|Y9|W1,fA=s6|Z4|Z6|YK|WK|Wm,fB=s6|Z8|ZD|Y4|W7|Wd,fC=s7|Z3|Z4|Ze|WP|JE,fD=s7|Z5|ZD|Zh|WC|Wa,fE=s8|PK|VI|Za|YR|Jl,fF=s8|QK|UI|Zc|YS|WI,fG=s9|ZK|YU|W6|WT,fH=s9|A|ZH|YT|Yy|WI,fI=s1|ZO|ZW|Yl|W1;_BF(19)_P9(0x1c8584bf,0x1ae6ae21,0x4ac78c2c,0xf9499eb,0x414387aa,0x17a4bbe2,0x95a6bfeb,0xde81842d,0xcf63845b)K1(I,0xeaa09888)}}}}if(!I){{u32 s0=e|qH|UG|YV|WL,s1=S|YN|Wh|Jn,s2=qH|VG|Zy|WO|WU,s3=L|Ys|JZ|Jn,s4=qH|VG|E|YL|W8,s5=pH|UG|D|Yr|Yt,s6=uG|VH|C|Yk|Wb,s7=pH|VG|i|Ym|J9;_BK(8)f0=s0|ZO|Ze|W1|Wt,f1=s0|A|ZY|Zh|WH|Wi,f2=s1|YH|W6|JM|Jj,f3=s1|YI|Yy|WM|JN,f4=s3|ZK|Y5|YT|Yy,f5=s3|ZH|Zx|YU|W6,f6=s4|Z8|ZE|ZZ|Y5|J4,f7=s4|Z6|ZF|ZW|Zx|Wp,f8=s5|ZA|ZK|ZW|Y9|YK,f9=s5|Z9|ZH|ZZ|Y4|YD,fA=s6|Ze|YC|YK|Jq,fB=s6|Z9|ZK|Zh|Y4|Y8,fC=s7|Z4|Z5|Ze|J1|Jm,fD=s7|Z3|ZD|Zh|Wq|Ww,fE=s2|ZH|ZW|Y5|Yw;_BF(15)_P7(0x8aafb3bb,0xcf888b85,0x891cbcab,0x99beaeef,0xd769b0ae,0xdcedbb28,0x38c88ef)K1(E,0x7c8aaf8c)}}}}if(!m){if(!B){{u32 s0=h|e|y|Zv|WJ,s1=a|Zv|WY|JZ,s2=O|Zu|JF|Js;_BK(3)f0=s0|ZB|ZD|Zb|Y3|Wg,f1=s0|Z4|JD|Jb|Jo,f2=s1|ZH|ZL|Zb|Yj|Jm,f3=s1|ZK|ZQ|ZS|Yd|Wq,f4=s2|Zb|WT|JO|Jf,f5=s2|A|ZY|WI|JU|Jb;_BF(6)_P3(0x279a736,0xb98340,0xc2fa977f)}}}}if(!L){{u32 s0=M|Zq|Wb|Wy,s1=h|y|Zq|Y6|WY;_BK(2)f0=s0|Z2|Y5|YT|Yz,f1=s0|Z7|Zx|YU|WE,f2=s1|ZQ|Yq|JE|JJ;_BF(3)_P1(0xc99cbc8f)K1(2,0xa84ca7a9)}}}}if(!N){{u32 s0=k|C|Zi|Zt|Wz,s1=a|S|Zd|Zv|W8,s2=QU|US|Zu|Wb;_BK(3)f0=s0|uD|QQ|UP|Zg|Y1|Yg,f1=s0|PQ|VP|Zf|Yq|WW,f2=s1|Z5|Zg|YI|YK|Yj,f3=s1|Z3|Zf|Y4|YH|Yd,f4=s2|ZD|Zg|Y3|YS,f5=s2|Z4|Zf|YR|Jo;_BF(6)_P3(0x5fbfa423,0x1a3da8c6,0xd87ebcf9)}}}}if(!b){{u32 s0=QH|UG|Zi|Wh,s1=c|C|Zd|Zq|WV,s2=T|C|Zi|Zu|WD,s3=M|S|Zi|Zq|JF;_BK(4)f0=s0|uD|Z3|Zb|Y1|WQ,f1=s0|Z5|ZQ|WG|WW,f2=s1|ZB|Zf|YM|YW|JC,f3=s1|ZC|Zg|Ya|Yb|Wi,f4=s2|ZK|Zf|YY|Ya|Yl,f5=s2|ZH|Zg|Y3|YW|Yi,f6=s3|Wj|Wx|JL|Jl,f7=s3|WI|Wu|J8|JK;_BF(8)_P4(0x543bafa5,0x1168ba62,0xd74a80ca,0xd3189709)}}}}if(B){{u32 s0=O|Zd|Zt|Ys;_BK(1)f0=s0|ZS|Y5|JG|JU,f1=s0|ZL|Zx|JH|Jf;_BF(2)_P1(0x177fbd05)}}}}else if(b){{u32 s0=Zt|Wh|J7;_BK(1)f0=s0|Z4|Zf|YS|Jj,f1=s0|ZD|Zg|YR|WM;_BF(2)_P1(0x51eb8a2b)}}}}}if(!n){if(!B){{u32 s0=F|t|c|Zq|WJ,s1=M|Zt|WV|JV,s2=a|Zu|Ys|Js,s3=O|Zv|WO|JZ,s4=T|Zt|WJ|Jg,s5=k|RD|Zu|Y6|J5;_BK(6)f0=s0|ZL|Y4|YM|JH,f1=s0|A|ZS|Y2|Yb|JG,f2=s1|Z2|W0|WW|Wj,f3=s1|A|Z7|Yw|WM|Wu,f4=s2|ZH|ZQ|ZS|Y2|Yd,f5=s2|A|ZK|ZL|Zb|Y4|Yj,f6=s3|ZY|Y5|Jb|Jf,f7=s3|Zb|Zx|JO|JU,f8=s4|ZK|ZL|ZQ|YK|Wo,f9=s5|Z4|ZB|Zf|JI|Jm;_BF(10)_P4(0xd10085f5,0xd3f398d7,0x46c6bbb0,0x8485af8f)K1(8,0xe107a36a)K1(9,0x35e29b2b)}}}}if(!L){{u32 s0=e|F|k|Zt|Wb,s1=h|t|T|Zu|WY,s2=F|c|Zv|Zy|WY;_BK(3)f0=s0|Zg|Zx|WG|We,f1=s0|A|Zf|Y3|WQ|JB,f2=s1|ZK|ZO|Zb|Yi|WI,f3=s1|A|ZH|ZQ|ZY|YY|WT,f4=s2|ZN|ZO|Zg|YM|Jl;_BF(5)_P2(0x9fd79bb4,0x4b32a3f5)K1(4,0x7b35856a)}}}}if(!N){{u32 s0=c|D|Zk|Zu|Wz,s1=PB|VC|RD|Zd|Zv,s2=T|D|Zj|Zq|Ys;_BK(3)f0=s0|ZQ|ZR|Yb|Yc|Ji,f1=s0|ZN|Zb|YM|Ye|Wt,f2=s1|ZD|Zf|YR|Jl,f3=s1|Z4|Zg|YS|WI,f4=s2|ZH|ZQ|Y5|Ye|Ws,f5=s2|ZK|Zb|Zx|Yc|Wo;_BF(6)_P3(0x8cc686e0,0x9e018409,0x4ae4bc48)}}}}if(!b){{u32 s0=Zj|Zv|WV,s1=e|uS|A|Zq|WD,s2=M|d|Zi|Zq|Ys,s3=T|E|Zk|Zt|WD;_BK(4)f0=s0|ZD|Zb|Yv|Jj,f1=s0|Z4|ZQ|Yf|WM,f2=s2|Z6|Zc|YK|WK|Wu,f3=s2|Z8|Za|Y4|W7|Wj,f4=s3|Z3|Zb|YK|Yi|Wp,f5=s3|Z5|ZQ|Y4|YY|J4,f6=s1|A|Z5|Zf|Y2|WG;_BF(7)_P3(0xc21198a1,0x5724bbc6,0x433a209)K1(6,0x13c0a183)}}}}if(B){{u32 s0=a|Zd|Zt|JF;_BK(1)f0=s0|ZK|ZO|Zf|Yd|Jm,f1=s0|ZH|ZY|Zg|Yj|Wq;_BF(2)_P1(0x934391ca)}}}}else if(L){{u32 s0=M|Zi|Zu|W8;_BK(1)f0=s0|Z7|Y5|W0|Wu,f1=s0|Z2|Zx|Yw|Wj;_BF(2)_P1(0x5a66ae05)}}}}else if(N){{u32 s0=Zq|W8|Js;_BK(1)f0=s0|Z4|ZQ|Y3|Yv,f1=s0|ZD|Zb|Yf|Jo;_BF(2)_P1(0x4b84ae73)}}}}}if(G){{u32 s0=uG|VH|Ys|Yu;_BK(1)f0=s0|Z3|Y5|Yg|W9,f1=s0|Z5|Zx|Yq|W3;_BF(2)_P1(0xc5a5bda6)}}}}else if(I){{u32 s0=qH|UG|Yt|WO;_BK(1)f0=s0|Z4|Yl|Yv|W9,f1=s0|ZD|Y3|Yf|W3;_BF(2)_P1(0x538f8aa2)}}}}else if(m){{u32 s0=C|Zv|Ym|WY;_BK(1)f0=s0|Ya|WH|Wl|Jm,f1=s0|YW|W1|Wc|Wq;_BF(2)_P1(0x87498287)}}}}else if(n){{u32 s0=e|Zv|WD|WU,s1=Zq|Zy|YV|WV,s2=i|Zu|YN|WJ,s3=E|Zq|Yt|WY,s4=D|Zt|YL|Ja;_BK(5)f0=s0|ZO|Y2|Yx|WR,f1=s0|A|ZY|Y4|W2|W5,f2=s2|Z6|ZD|YA|Wl|J1,f3=s2|Z4|Z8|Y2|Wc|Ww,f4=s3|QD|Z1|Z3|ZE|Yx|Wp,f5=s3|Z5|ZF|W5|WT|J4,f6=s4|Ye|W5|JE|Jq,f7=s4|Z9|ZK|Yc|Yx|Wa,f8=s1|uD|ZK|Y1|Yw|Wc;_BF(9)_P4(0x1b31a1b8,0xce028644,0x5430a044,0x1ae7be05)K1(8,0xed14bd8f)}}}}}if(!vF){if(!G){{u32 s0=qH|UG|d|Yt|Wz,s1=C|WL|WN|Jn,s2=qH|VG|X|Yu|WD,s3=pH|B|VG|WD|JV,s4=uG|VH|S|YL|WJ,s5=pH|PR|UG|Zk|J9,s6=B|uG|VH|J9|JZ;_BK(7)f0=s0|uD|Z5|ZZ|Za|Y1|Wr,f1=s0|Z3|ZW|Zc|WW|Wn,f2=s1|Z2|Z9|Ya|Yy|Jj,f3=s1|Z7|ZA|YW|W6|WM,f4=s2|Z6|YA|W4|WG,f5=s2|Z8|Y2|WA|WQ,f6=s3|ZS|ZW|Y4|Yp,f7=s3|A|ZL|ZZ|Y2|Yo,f8=s4|Zh|YK|J8|JK,f9=s4|Ze|Y4|Wx|JL,fA=s5|ZO|Ze|YQ|JE,fB=s5|ZY|Zh|Yh|Wa,fC=s6|Z7|ZZ|YU|Jm,fD=s6|Z2|ZW|YT|Wq;_BF(14)_P7(0x52f72637,0xf9411f9,0xc7c20550,0xd6200526,0x1cf12154,0x3a52f5c,0x6750ad2)}}}}if(!I){{u32 s0=t|YV|W8|Jn,s1=uG|VH|d|Yu|WL,s2=j|E|Zv|Yk|WL,s3=j|D|Zu|YO|Wh,s4=vG|VH|X|Yt|Wf,s5=vG|QU|UH|YX|Wf,s6=j|i|Zt|YL|WO,s7=qH|UG|S|Yr|WN,s8=B|qH|UG|WX|Ja,s9=uG|PR|UH|Zd|Ja,sA=j|Zv|Zy|YX|J9;_BK(11)f0=s0|Z2|Y3|YU|Yy,f1=s0|Z7|YT|W6|Jo,f2=s1|Z3|ZZ|Za|W7|Jj,f3=s1|Z5|ZW|Zc|WK|WM,f4=s2|YG|Wm|JC|JK,f5=s2|YF|Wd|Wi|JL,f6=s3|uD|Y1|Ye|Yp|Wd,f7=s3|Yc|Yo|WW|Wm,f8=s4|Z4|YK|YS|W4,f9=s4|ZD|Y4|YR|WA,fA=s5|Z7|ZW|Y2|YT,fB=s5|A|Z2|ZZ|Y4|YU,fC=s6|Z5|Za|Yl|WC|Wm,fD=s6|Z3|Zc|Y3|WP|Wd,fE=s7|Z5|ZF|Zh|YA|J8,fF=s7|Z3|ZE|Ze|Y2|Wx,fG=s8|ZL|ZZ|Yh|JE,fH=s8|ZS|ZW|YQ|Wa,fI=s9|Z2|Ze|Yw|Jm,fJ=s9|Z7|Zh|W0|Wq,fK=sA|ZY|Yo|W6|JE;_BF(21)_P10(0xcffc2e6e,0xc4dd1133,0xdced333a,0x923a2d7b,0x51e83254,0x400a3222,0x1acf0992,0x8adb1650,0x905f3dd6,0x958f1858)K1(K,0x65c92ef1)}}}}if(!m){if(!B){{u32 s0=y|Zv|Wf|Wy,s1=c|Zt|J9|JV;_BK(2)f0=s0|Za|Y5|JD|JP,f1=s0|ZB|ZQ|Zc|Zx|Wg,f2=s1|ZC|ZL|Zg|Wq|Jh,f3=s1|A|ZB|ZS|Zf|Wa|JY;_BF(4)_P2(0x449935f3,0xd19f2fc0)}}}}if(!L){{u32 s0=e|F|a|Zv|Wh,s1=h|e|M|Zq|WO,s2=F|M|Zv|Zy|WL,s3=a|Zq|Wf|Jg,s4=T|Zv|W8|Js,s5=F|x|k|Zq|JF;_BK(6)f0=s0|Z7|ZO|Zf|Yd|Wi,f1=s0|A|Z2|ZY|Zg|Yj|Wt,f2=s1|ZK|Y3|YU|Yz,f3=s1|ZH|YT|WE|Jo,f4=s4|Z2|ZO|ZQ|Zx|Yi,f5=s4|A|Z7|ZY|Zb|Y3|YY,f6=s5|Zf|WI|We|JA,f7=s5|A|Zg|WT|Wk|JB,f8=s2|ZL|WH|Wj|JC,f9=s3|Z7|ZQ|ZY|Yl|Wv;_BF(10)_P4(0x1a490d2d,0x8f7c2e4a,0x4bad09c0,0x9f483181)K1(8,0x7959327d)K1(9,0xec6c111a)}}}}if(!N){{u32 s0=uS|VU|Zu|WO,s1=vS|QU|A|Zt|WL,s2=M|i|Zi|Zt|W8,s3=a|E|Zk|Zq|Yr,s4=M|D|Zk|Zu|JF;_BK(5)f0=s0|Za|Zg|Y5|YR,f1=s0|Zc|Zf|Zx|YS,f2=s2|Z5|ZD|Yl|WC|Wu,f3=s2|Z3|Z4|Y3|WP|Wj,f4=s3|Z8|Zb|YF|Yd|Yl,f5=s3|Z6|ZQ|Y3|YG|Yj,f6=s4|QD|Z1|Y9|W1|WE,f7=s4|YD|Yz|WH|WT,f8=s1|A|Z6|ZQ|Wi|JA;_BF(9)_P4(0x9e9e2e3c,0x5a4f09b6,0x9581079,0x8eaa31f7)K1(8,0x4f4f171e)}}}}if(!b){{u32 s0=O|C|Zk|Zv|Wz,s1=vG|VH|RI|Zd|Yr,s2=a|D|Zj|Zt|W8,s3=M|E|Zj|Zv|J9,s4=T|d|Zd|Zu|JF;_BK(5)f0=s0|Y8|YJ|Jb|Jj,f1=s0|ZB|Zb|YC|YZ|WM,f2=s1|Zc|YK|YS|WF,f3=s1|Za|Y4|YR|WB,f4=s2|Z2|ZQ|Y9|YA|J0,f5=s2|Z7|Zb|Y2|YD|Wv,f6=s3|Yz|Wp|JE|JN,f7=s3|WE|Wa|J4|JM,f8=s4|QM|UL|Z5|Zc|Zf|JE,f9=s4|PM|VL|Z3|Za|Zg|Wa;_BF(10)_P5(0x20d02dd,0x11683270,0x478f0e38,0xc07d2fb6,0x936a3679)}}}}if(B){{u32 s0=T|Zj|Zq|WV,s1=c|Zk|Zu|WD;_BK(2)f0=s0|uD|Z7|ZO|Zb|Y1|Yi,f1=s0|Z2|ZQ|ZY|YY|WW,f2=s1|ZY|YA|JP|JY,f3=s1|ZQ|Y2|JO|Jh;_BF(4)_P2(0xc2383f12,0x41a05ba)}}}}else if(L){{u32 s0=k|Zj|Zv|Ys;_BK(1)f0=s0|ZQ|Yl|WS|Jr,f1=s0|Zb|Y3|WZ|JI;_BF(2)_P1(0x4acd1bfb)}}}}else if(N){{u32 s0=h|t|Zt|WY;_BK(1)f0=s0|Zb|Zc|Yv|WT,f1=s0|A|ZQ|Za|Yf|WI;_BF(2)_P1(0x4b1b0446)}}}}else if(b){{u32 s0=Zu|WJ|Jg;_BK(1)f0=s0|Z8|ZQ|YA|WZ;_BF(1)K1(0,0xe12e04d9)}}}}}if(!n){if(!B){{u32 s0=h|t|O|Zv|Wb,s1=T|Zu|Wh|J7,s2=c|Zq|WX|Wf,s3=h|x|y|Zu|J9;_BK(4)f0=s0|ZQ|Y3|YJ|JO,f1=s0|ZY|YZ|JP|Jo,f2=s1|uD|Z2|ZL|Zf|Y1|YY,f3=s1|Z7|ZS|Zg|Yi|WW,f4=s2|ZB|ZS|Zf|YA|Jh,f5=s2|ZC|ZL|Zg|Y2|JY,f6=s3|ZB|ZQ|Za|WT|Wg,f7=s3|A|Zc|WI|JD|JP;_BF(8)_P4(0xc2653d4a,0x51c22d98,0x97e01730,0x2e60d03)}}}}if(!L){{u32 s0=k|Zt|WO|J7,s1=O|Zq|Ja|Jg;_BK(2)f0=s0|Zg|Yl|WZ|JB,f1=s0|Zf|Y3|WS|We,f2=s1|ZL|ZR|Zb|YJ|JE;_BF(3)_P1(0xd9370971)K1(2,0x68503dd5)}}}}if(!N){{u32 s0=t|US|Zv|JF,s1=O|D|Zd|Zt|WV,s2=a|C|Zi|Zv|Yr;_BK(3)f0=s0|Za|Zf|YS|WT,f1=s0|A|Zc|Zg|YR|WI,f2=s1|uD|ZN|Zf|Y1|Y9|YZ,f3=s1|ZR|Zg|YD|YJ|WW,f4=s2|Z7|Zf|Y8|YK|Yj,f5=s2|Z2|Zg|Y4|YC|Yd;_BF(6)_P3(0xd8e116cc,0x9fa33e5f,0xda2132ba)}}}}if(!b){{u32 s0=O|E|Zi|Zq|Wz,s1=T|S|Zd|Zu|Ys,s2=qH|VG|RI|Zk|WJ,s3=US|Zq|Zy|Yr,s4=M|C|Zd|Zq|J9;_BK(5)f0=s0|QO|VN|Zg|YS|JC,f1=s0|PO|UN|Zf|YR|Wi,f2=s1|Z6|Zg|YY|Yl|Wx,f3=s1|Z8|Zf|Y3|Yi|J8,f4=s2|Z6|YA|WF|JA,f5=s2|Z8|Y2|WB|Wk,f6=s4|Z9|ZK|Y8|Wu|Jl,f7=s4|YC|WI|Wj|Jq,f8=s3|Z5|Zg|YA|WS;_BF(9)_P4(0xd174201e,0x17561ab6,0x87420574,0x13040d75)K1(8,0x72d41653)}}}}if(B){{u32 s0=y|Zi|Zt|WD;_BK(1)f0=s0|uP|UQ|ZB|Zc|Zf|Y5,f1=s0|ZC|Za|Zg|Zx|JJ;_BF(2)_P1(0xd7632779)}}}}}if(I){{u32 s0=YN|J9|Jn;_BK(1)f0=s0|vK|UI|Z5|WS|Jm,f1=s0|uK|VI|Z3|WZ|Wq;_BF(2)_P1(0x4acc0bdf)}}}}else if(m){{u32 s0=X|Zq|Yt|WL,s1=QU|Zu|YX|WL,s2=d|Zv|Yu|Wf,s3=QR|Zj|Zt|WJ;_BK(4)f0=s0|uI|QK|Z6|Yq|Ji,f1=s0|vI|PK|Z8|Yg|Wt,f2=s1|ZS|YQ|Wc|Wi,f3=s1|A|ZL|Yh|Wl|Wt,f4=s2|Z5|Zc|Y5|Wl|Wr,f5=s2|Z3|Za|Zx|Wc|Wn,f6=s3|ZS|YK|Yp|Wl,f7=s3|ZL|Y4|Yo|Wc;_BF(8)_P4(0x565c1753,0x47be1725,0xc3693434,0xce2b21f7)}}}}else if(n){{u32 s0=L|Zv|Yr|J7,s1=S|Zv|Yu|Ja;_BK(2)f0=s0|ZY|YK|Yo|Yx,f1=s0|ZO|Y4|Yp|W5,f2=s1|Z6|ZF|Wc|Wx|Jm,f3=s1|Z8|ZE|Wl|Wq|J8;_BF(4)_P2(0x5dd1337d,0x475518fb)}}}}}if(uF){{u32 s0=I|t|Zl|YX|Wh,s1=n|WN|Wz|Jk,s2=m|YL|WL|Je,s3=QJ|Zl|YL|Wf,s4=B|I|F|Zo|Y6|Wf,s5=I|E|Zo|Yr|Yt,s6=I|D|Zw|YL|W8,s7=G|C|Zl|Ym|Yr,s8=I|i|Zr|YN|JF;_BK(9)f0=s0|ZL|Zh|YQ|Wt,f1=s0|A|ZS|Ze|Yh|Wi,f2=s1|Z8|Zc|Jb|Jj,f3=s1|Z6|ZB|Za|Zb|WM,f4=s2|uD|Z6|ZQ|Y1|WZ,f5=s2|Z8|Zb|WS|WW,f6=s3|Z8|ZC|Za|Yl|W3,f7=s3|Z6|ZB|Zc|Y3|W9,f8=s5|Z5|ZE|ZW|Y5|YG,f9=s5|Z3|ZF|ZZ|Zx|YF,fA=s6|Z7|ZA|ZZ|YK|Yc,fB=s6|Z2|Z9|ZW|Y4|Ye,fC=s7|Zh|YA|YW|Yo,fD=s7|Ze|Y2|Ya|Yp,fE=s8|Z8|Za|Zh|J1|Jm,fF=s8|Z6|Zc|Ze|Wq|Ww,fG=s4|Z2|Z9|ZS|ZZ|Y5;_BF(17)_P8(0xc1baa839,0x89048323,0x1f2eb427,0x189a9120,0xd2abb56d,0x9c7cab2c,0x1d297ae,0x4899936d)K1(G,0x379fb40e)}}}}else if(vF){{u32 s0=G|d|Zl|YL|WV,s1=G|X|Zo|Ys|WN,s2=G|x|Zr|Ys|WU,s3=n|RI|Zo|YN|Wb,s4=I|S|Zl|Yu|W8,s5=G|QR|Zj|Zw|JF,s6=I|L|Zl|WY|J7;_BK(7)f0=s0|uD|Z4|Z8|ZW|Y1|Wr,f1=s0|Z6|ZD|ZZ|WW|Wn,f2=s1|Z3|YA|WA|WS,f3=s1|Z5|Y2|W4|WZ,f4=s2|ZY|ZZ|Y4|WR,f5=s2|A|ZO|ZW|Y2|W2,f6=s3|Z3|YA|Yq|WB,f7=s3|Z5|Y2|Yg|WF,f8=s4|Z8|ZF|Ze|YA|YH,f9=s4|Z6|ZE|Zh|Y2|YI,fA=s5|ZL|Zh|W1|JE,fB=s5|ZS|Ze|WH|Wa,fC=s6|ZO|ZW|WH|JE,fD=s6|ZY|ZZ|W1|Wa;_BF(14)_P7(0x19e23db5,0x8cd71ed2,0x9d351ea4,0xcc571ef6,0xc1ce0dd2,0x48b034de,0xdb4a2654)}}}}}if(pE){if(!uF){{u32 s0=n|ZP|Zv|Ym,s1=qH|I|t|UG|ZI|YV,s2=G|t|uG|VH|ZG|WU,s3=m|QH|UG|ZX|YO,s4=I|S|ZX|WN|Jn,s5=VJ|ZP|Zq|Y6|YV,s6=B|n|x|M|Zt|J5,s7=n|c|D|ZG|Zu|YN,s8=m|c|C|ZP|Zq|Yt,s9=m|k|C|ZG|Zt|YL,sA=m|VR|ZX|Zt|WX;_BK(11)f0=s0|Z8|Zg|Zn|WG,f1=s0|Z6|ZM|Zf|WQ,f2=s1|ZA|ZK|ZL|ZU|ZW,f3=s1|Z9|ZH|ZS|ZZ|YB,f4=s2|ZJ|ZS|ZW|WH,f5=s2|ZL|ZZ|YP|W1,f6=s3|Z4|Z6|Zp|JG,f7=s3|Z8|ZD|ZT|JH,f8=s4|Z3|ZF|Zn|YI|Wm,f9=s4|Z5|ZE|ZM|YH|Wd,fA=s6|ZL|ZT|Yp|Yz,fB=s6|ZS|YE|Yo|WE,fC=s7|Zs|Y9|YM|JH,fD=s7|ZU|YD|Yb|JG,fE=s8|ZN|ZQ|Zm|Y8|Yb,fF=s8|ZJ|ZR|Zb|YC|YM,fG=s9|QQ|VP|ZB|ZD|Zb|Zp,fH=s9|PQ|UP|Z4|ZT|Jb,fI=sA|Z5|ZQ|Zn|WQ,fJ=sA|Z3|ZM|Zb|WG,fK=s5|ZS|Zp|Yx|W2;_BF(21)_P10(0x1d5984c,0x496bb356,0xdf418452,0x97ffaf48,0xc4c8b68,0x1037983a,0x4f02860d,0xd2acba8f,0x9c7ba4ce,0x922f8ac6)K1(K,0x2ed0bd62)}}}}if(!vF){if(!G){{u32 s0=qH|UG|d|ZG|YO,s1=C|ZI|YN|Jn;_BK(2)f0=s0|Z8|Zc|Zh|Zp|WK,f1=s0|Z6|ZT|Za|Ze|W7,f2=s1|Zn|YC|Yh|Wd,f3=s1|ZM|Y8|YQ|Wm;_BF(4)_P2(0x913326da,0xcc501114)}}}}if(!I){{u32 s0=uG|VH|d|ZI|Ym,s1=j|E|ZI|Zv|YL,s2=j|D|ZX|Zu|Yt;_BK(3)f0=s0|Z6|Zc|Zh|Zn|Wn,f1=s0|Z8|ZM|Za|Ze|Wr,f2=s1|Z6|ZE|Zm|YF|W6,f3=s1|Z8|ZF|ZJ|YG|Yy,f4=s2|Z2|ZA|Zp|YD|Yy,f5=s2|Z7|Z9|ZT|Y9|W6;_BF(6)_P3(0x71911de,0x1f2933d7,0x51fe2d96)}}}}if(!m){{u32 s0=t|a|ZX|Zv|WU,s1=M|ZI|Zv|Y6|WU,s2=PR|T|ZP|Zk|Zq,s3=O|C|ZG|Zv|Yu,s4=N|vS|x|A|ZI|Zt;_BK(5)f0=s0|Z2|ZJ|ZL|ZQ|J0,f1=s0|Z7|ZS|Zb|YP|Wv,f2=s2|Z2|ZL|Zg|Zp|Ws,f3=s2|Z7|ZS|ZT|Zf|Wo,f4=s3|ZR|Zf|Zn|YW|YZ,f5=s3|ZM|ZN|Zg|YJ|Ya,f6=s1|Z9|ZH|ZO|Zm|Yz,f7=s4|Z3|Za|YB|JH;_BF(8)_P3(0xd98d0dc0,0x1fc3fff,0xc1c90230)K1(6,0xba9d3290)K1(7,0x8c8b17f3)}}}}if(!n){{u32 s0=B|T|ZX|Zu|WX,s1=O|E|ZG|Zq|YO,s2=O|D|ZP|Zt|Yk;_BK(3)f0=s0|Z7|ZO|ZQ|Zp|Wo,f1=s0|Z2|ZT|ZY|Zb|Ws,f2=s1|PO|UN|Z5|ZN|Zb|Zm,f3=s1|QO|VN|Z3|ZJ|ZQ|ZR,f4=s2|ZB|ZQ|Zp|YJ|Yc,f5=s2|ZT|YZ|Ye|JP;_BF(6)_P3(0x92062d75,0x12b020f3,0x5c673eb2)}}}}if(m){{u32 s0=X|ZI|Zq|YO,s1=x|ZI|Zu|YX;_BK(2)f0=s0|vI|QK|Z3|Z4|ZC|Zs,f1=s0|uI|PK|Z5|ZB|ZD|ZU,f2=s1|Z7|ZA|ZJ|ZY|Yx,f3=s1|Z2|Z9|ZO|YP|W5;_BF(4)_P2(0x959817be,0x847a17c8)}}}}}if(uF){{u32 s0=e|I|YX|Jd,s1=n|ZG|YN|Jk,s2=m|ZI|Yk|Je;_BK(3)f0=s0|Z7|ZU|ZZ|W0,f1=s0|Z2|ZW|YB|Yw,f2=s1|Z5|Zf|Zn|WS,f3=s1|Z3|ZM|Zg|WZ,f4=s2|Za|Zf|Zp|Yf,f5=s2|ZT|Zc|Zg|Yv;_BF(6)_P3(0x27ea8d4,0x4ac083ce,0xdceab4ca)}}}}else if(vF){{u32 s0=G|d|ZP|Zl|Yk;_BK(1)f0=s0|Z5|ZD|Ze|Zp|WK,f1=s0|Z3|Z4|ZT|Zh|W7;_BF(2)_P1(0xda263d58)}}}}}else if(qE){if(!uF){if(!G){{u32 s0=qH|UG|i|ZP|Ym;_BK(1)f0=s0|Z5|Za|Zh|Zs|WP,f1=s0|Z3|ZU|Zc|Ze|WC;_BF(2)_P1(0x2b3dc85)}}}}if(!I){{u32 s0=uG|VH|i|ZX|YO,s1=j|X|ZI|Zu|Yk,s2=QU|ZI|YV|Jn;_BK(3)f0=s0|Z3|Za|Zh|Zm|J1,f1=s0|Z5|ZJ|Zc|Ze|Ww,f2=s1|QK|UI|Z6|Zn|Yg,f3=s1|PK|VI|Z8|ZM|Yq,f4=s2|ZS|ZT|Yh|Yy,f5=s2|ZL|YE|YQ|W6;_BF(6)_P3(0x9499eb81,0xdfbed047,0xce5cd031)}}}}if(!m){{u32 s0=t|T|ZI|Zv|YV,s1=rD|Zu|Yu|Wh,s2=PB|UC|Zu|YL,s3=PR|a|ZG|Zd|Zq,s4=c|ZI|Zu|Zy|WU,s5=B|F|k|ZX|Zv|Y6;_BK(6)f0=s0|Z7|ZM|ZO|ZQ|Wo,f1=s0|Z2|ZY|Zb|Yn|Ws,f2=s1|VD|Z5|ZQ|Y1|WZ,f3=s1|PA|UD|Z3|Zb|WS,f4=s2|Z6|Zg|Zn|WZ,f5=s2|Z8|ZM|Zf|WS,f6=s3|Z7|ZO|Zg|Zs|Wv,f7=s3|Z2|ZU|ZY|Zf|J0,f8=s4|ZO|Zn|JH|JY,f9=s5|Zg|Zs|WS|JI;_BF(10)_P4(0x4a0df79f,0xc32ecccb,0x9f3ed063,0x927cc5a0)K1(8,0x7a0ad100)K1(9,0x34ddcf41)}}}}if(!n){{u32 s0=M|S|ZG|Zt|Yt,s1=B|a|ZI|Zu|JZ,s2=QU|O|ZG|Zv|YX,s3=y|ZI|Zt|Y6|YV;_BK(4)f0=s0|Z5|ZE|Zn|YI|Wu,f1=s0|Z3|ZF|ZM|YH|Wj,f2=s1|Z2|ZL|ZQ|Zs|J0,f3=s1|Z7|ZS|ZU|Zb|Wv,f4=s2|ZO|ZQ|ZR|ZT|YZ,f5=s2|ZN|ZY|Zb|YE|YJ,f6=s3|ZB|Zb|Zc|Zm|JJ;_BF(7)_P3(0xd227c363,0x186d72a,0xc3c5c315)K1(6,0xa973f3c3)}}}}if(m){{u32 s0=E|ZI|Zt|Yt,s1=D|ZX|Zq|YL;_BK(2)f0=s0|Z3|Z9|Zp|YF|W5,f1=s0|Z5|ZA|ZT|YG|Yx,f2=s1|Zm|Ye|Yo|Yx,f3=s1|ZJ|Yc|Yp|W5;_BF(4)_P2(0x550ff42e,0x1bd8ea6f)}}}}else if(n){{u32 s0=C|ZI|Zu|Ym;_BK(1)f0=s0|Z7|ZA|Zs|Ya|Wc,f1=s0|Z2|Z9|ZU|YW|Wl;_BF(2)_P1(0x8676d6ed)}}}}}if(!vF){if(!G){{u32 s0=pH|B|VG|ZX|WX,s1=vG|PR|VH|ZX|Zd,s2=j|ZP|Zu|Zy|YX;_BK(3)f0=s0|ZA|ZK|ZL|ZW|Zm,f1=s0|Z9|ZH|ZJ|ZS|ZZ,f2=s1|ZY|Zh|Zs|W1,f3=s1|ZO|ZU|Ze|WH,f4=s2|ZY|Zm|Yy|Jq;_BF(5)_P2(0x916069bc,0x94b04c32)K1(4,0x64f67a9b)}}}}if(!I){{u32 s0=qH|PR|VG|ZP|Zk,s1=B|vG|UH|ZP|JZ;_BK(2)f0=s0|Z9|ZH|ZO|Zh|Zm,f1=s0|ZA|ZJ|ZK|ZY|Ze,f2=s1|ZS|ZW|Zs|WH,f3=s1|ZL|ZU|ZZ|W1;_BF(4)_P2(0x29a7b36,0x74a5eb8)}}}}if(!m){{u32 s0=t|N|US|ZG|Zu,s1=M|C|ZP|Zt|YO,s2=O|ZX|Zt|Zy|YV,s3=x|y|ZP|Zv|YX;_BK(4)f0=s0|Z8|ZT|Zg|WG,f1=s0|Z6|Zf|YE|WQ,f2=s1|Zn|Y8|Yp|Wj,f3=s1|ZM|YC|Yo|Wu,f4=s3|ZT|Zb|WG|Wg,f5=s3|ZQ|YE|WQ|JD,f6=s2|ZB|ZL|ZQ|Zm|JU;_BF(7)_P3(0xd9de42a6,0x123b591f,0x3d95969)K1(6,0x696f69bf)}}}}if(!n){{u32 s0=h|t|UR|ZI|Zq,s1=M|E|ZP|Zu|Yu,s2=M|D|ZG|Zv|WN,s3=T|d|ZG|Zv|YO,s4=B|QU|c|Zq|J5,s5=x|k|ZG|Zt|WU;_BK(6)f0=s0|Z5|ZQ|ZT|WQ,f1=s0|Z3|Zb|YE|WG,f2=s1|Z8|ZF|Zm|YF|WE,f3=s1|Z6|ZE|ZJ|YG|Yz,f4=s2|Z2|Z9|Zp|Y9|Yz,f5=s2|Z7|ZA|ZT|YD|WE,f6=s3|QM|VL|Z5|ZD|Zg|Zm,f7=s3|PM|UL|Z3|Z4|ZJ|Zf,f8=s4|ZL|ZN|ZU|Zf|Yb,f9=s4|ZR|ZS|Zg|YB|YM,fA=s5|ZD|ZM|We|JG,fB=s5|Z4|Yn|JB|JH;_BF(12)_P6(0x4a24502c,0xc1427bdc,0x8f95659d,0x92556213,0xd0a07baa,0x9e7765eb)}}}}if(G){{u32 s0=j|ZP|Zt|YN;_BK(1)f0=s0|uK|VI|Z4|Z5|ZB|Zs,f1=s0|vK|UI|Z3|ZC|ZD|ZU;_BF(2)_P1(0x4bf35fb5)}}}}else if(m){{u32 s0=S|ZX|Zu|Yu;_BK(1)f0=s0|Z6|ZA|Zs|YI|Wl,f1=s0|Z8|Z9|ZU|YH|Wc;_BF(2)_P1(0x466a4c91)}}}}}if(uF){{u32 s0=G|i|YN|Jc;_BK(1)f0=s0|Z4|Z8|Ze|Zs|WP,f1=s0|Z6|ZD|ZU|Zh|WC;_BF(2)_P1(0x49a6c707)}}}}else if(vF){{u32 s0=I|QR|Zj|JQ,s1=G|L|ZI|Zr|J7;_BK(2)f0=s0|Z2|Ze|Zm|YT,f1=s0|Z7|ZJ|Zh|YU,f2=s1|Z7|ZZ|Zm|W0,f3=s1|Z2|ZJ|ZW|Yw;_BF(4)_P2(0x498f60b4,0xda75723e)}}}}}else if(uE){if(!pF){{u32 s0=e|I|Zo|YX|JF,s1=I|i|Zw|WN|Wh,s2=I|E|Zl|YN|Wf,s3=I|D|Zr|Ym|WO,s4=G|C|Zo|YL|Wf,s5=QJ|Zo|Ym|Yr,s6=I|Zl|Y6|YV|Yr,s7=n|YN|JW|Ja,s8=m|Yk|J9|JS;_BK(9)f0=s0|ZL|ZZ|WR|WT,f1=s0|A|ZS|ZW|W2|WI,f2=s1|uD|Z8|ZD|ZZ|Y1|J1,f3=s1|Z4|Z6|ZW|WW|Ww,f4=s2|Z6|ZE|ZZ|YA|Wp,f5=s2|Z8|ZF|ZW|Y2|J4,f6=s3|ZW|YD|Yl|Jq,f7=s3|Z9|ZK|ZZ|Y3|Y9,f8=s4|Ze|Y5|YC|WH,f9=s4|Zh|Zx|Y8|W1,fA=s5|Z3|ZC|ZD|YK|W9,fB=s5|Z4|Z5|ZB|Y4|W3,fC=s7|Z4|Z8|JE|JH,fD=s7|Z6|ZD|Wa|JG,fE=s8|Z6|Zf|Yg|Jm,fF=s8|Z8|Zg|Yq|Wq,fG=s6|Z9|ZK|ZO|ZW|YA;_BF(17)_P8(0x13f546a,0x881c6f3e,0x4e3e5596,0xe94bd7,0x9d477755,0x840f71db,0x49817f70,0xdfab4874)K1(G,0xab0a54f5)}}}}if(!qF){{u32 s0=G|QR|Zk|Zr|Wh,s1=I|L|Zo|WV|WX,s2=n|RI|Zl|Ys|Yt,s3=I|S|Zo|Yk|WO,s4=G|X|Zl|YO|Wb,s5=G|x|Zw|YX|Wb,s6=G|d|Zo|Yk|WY;_BK(7)f0=s0|ZL|ZZ|Yp|Jj,f1=s0|ZS|ZW|Yo|WM,f2=s1|ZO|Ze|Yo|Jj,f3=s1|ZY|Zh|Yp|WM,f4=s2|Z8|Y5|WF|WS,f5=s2|Z6|Zx|WB|WZ,f6=s3|Z3|ZF|Zh|Y5|Wx,f7=s3|Z5|ZE|Ze|Zx|J8,f8=s4|Z8|Y5|Yq|W4,f9=s4|Z6|Zx|Yg|WA,fA=s5|ZL|ZW|Y3|YQ,fB=s5|ZS|ZZ|Yh|Jo,fC=s6|Z8|Zc|Ze|Wr|Jm,fD=s6|Z6|Za|Zh|Wn|Wq;_BF(14)_P7(0x8835c88d,0x1bcfda07,0x50c2fe0d,0x5d5bed29,0x1042fe29,0x1a0fe5f,0xd967c1e6)}}}}if(pF){{u32 s0=n|Zq|Ym|WY;_BK(1)f0=s0|Za|Zg|Yv|JE,f1=s0|Zc|Zf|Yf|Wa;_BF(2)_P1(0x29464f2)}}}}}else if(vE){if(!pF){{u32 s0=G|t|Zw|YX|Wz,s1=uH|m|PG|WN|Wh,s2=pG|n|PH|YL|WV,s3=PJ|Zw|YL|Ys,s4=G|B|F|Zr|Y6|Ys,s5=G|E|Zr|Yt|Wb,s6=G|D|Zl|YL|WJ,s7=I|C|Zw|Ym|Wb,s8=G|i|Zo|YN|Ja;_BK(9)f0=s0|ZO|Ze|Yo|WW,f1=s0|A|ZY|Zh|Yp|WM,f2=s1|Z5|ZB|Zb|Zc|JC,f3=s1|Z3|Za|Wi|Jb,f4=s2|Z3|Zb|JA|Ji,f5=s2|Z5|ZQ|Wk|Wt,f6=s3|Z5|ZB|Za|YK|W9,f7=s3|Z3|ZC|Zc|Y4|W3,f8=s5|Z8|ZF|ZZ|YA|YG,f9=s5|Z6|ZE|ZW|Y2|YF,fA=s6|Z7|Z9|ZW|Y9|Yl,fB=s6|Z2|ZA|ZZ|Y3|YD,fC=s7|Ze|Y5|Y8|YQ,fD=s7|Zh|Zx|YC|Yh,fE=s8|QD|Z1|Z5|Za|Ze|Ww,fF=s8|Z3|Zc|Zh|WT|J1,fG=s4|Z2|ZA|ZW|ZY|YA;_BF(17)_P8(0xc3c400ed,0x8b7a2bf7,0x1d501cf3,0x1ae439f4,0xd0d51db9,0x9e0203f8,0x3ac3f7a,0x4ae73bb9)K1(G,0x35e11cda)}}}}if(!qF){{u32 s0=I|d|Zw|YL|WL,s1=I|X|Zr|WN|Wf,s2=I|x|Zo|WU|Wf,s3=m|YN|Yr|Jp,s4=G|S|Zw|Yu|WJ,s5=I|QR|Zj|Zl|Ja,s6=G|L|Zw|J7|J9;_BK(7)f0=s0|Z4|Z5|ZZ|Wn|Ji,f1=s0|Z3|ZD|ZW|Wr|Wt,f2=s1|Z6|Y5|W4|Wk,f3=s1|Z8|Zx|WA|JA,f4=s2|ZS|ZW|Y3|WH,f5=s2|ZL|ZZ|W1|Jo,f6=s3|Z6|Y5|WF|WQ,f7=s3|Z8|Zx|WB|WG,f8=s4|Z5|ZE|Zh|Y5|YH,f9=s4|Z3|ZF|Ze|Zx|YI,fA=s5|ZO|Ze|W2|Jl,fB=s5|ZY|Zh|WI|WR,fC=s6|ZL|ZZ|WR|Jl,fD=s6|ZS|ZW|W2|WI;_BF(14)_P7(0x1b9c9561,0x8ea9b606,0x9f4bb670,0xce29b622,0xc3b0a506,0x4ace9c0a,0xd9348e80)}}}}if(pF){{u32 s0=m|Zt|Yu|WL;_BK(1)f0=s0|ZD|ZQ|YS|JC,f1=s0|Z4|Zb|YR|Wi;_BF(2)_P1(0xc06f3075)}}}}}
g_p2_cv_s2v_lo=_gl;g_p2_cv_s2v_hi=bool_add23_5(g_p2_cv_s2v_hi,_gh);g_p2_s2_hit=_h;g_p2_s2_w1=_w;}
LOCAL_NOINLINE void r47v6_mlin_pb1(u32 R,u32 w0){u32 _gl=g_p2_cv_s2v_lo,_gh=0u,_h=0u,_w=0u,pm=w0&R,qm=(~w0)&R,um=w0&(~R),vm=(~w0)&(~R);u32 rA=(R>>10u)&1u,rD=(R>>13u)&1u,rI=(R>>18u)&1u,X=(R>>20u)&1u,M=(R>>21u)&1u,L=(R>>22u)&1u,rN=(R>>23u)&1u,rO=(R>>24u)&1u,rP=(R>>25u)&1u,rQ=(R>>26u)&1u,A=(R>>29u)&1u;u32 RA=rA^1u,RD=rD^1u,O=rI^1u,RK=X^1u,a=M^1u,c=L^1u,m=rN^1u,d=rO^1u,N=rP^1u,E=rQ^1u,RT=A^1u;
u32 pA=(pm>>10u)&1u,qA=(qm>>10u)&1u,pB=(pm>>11u)&1u,qB=(qm>>11u)&1u,uB=(um>>11u)&1u,vB=(vm>>11u)&1u,pC=(pm>>12u)&1u,qC=(qm>>12u)&1u,uC=(um>>12u)&1u,vC=(vm>>12u)&1u,pD=(pm>>13u)&1u,qD=(qm>>13u)&1u,uD=(um>>13u)&1u,vD=(vm>>13u)&1u,pE=(pm>>14u)&1u,qE=(qm>>14u)&1u,uE=(um>>14u)&1u,vE=(vm>>14u)&1u,pF=(pm>>15u)&1u,qF=(qm>>15u)&1u,uF=(um>>15u)&1u,vF=(vm>>15u)&1u,pG=(pm>>16u)&1u,qG=(qm>>16u)&1u,uG=(um>>16u)&1u,vG=(vm>>16u)&1u,pH=(pm>>17u)&1u,qH=(qm>>17u)&1u,uH=(um>>17u)&1u,vH=(vm>>17u)&1u,pI=(pm>>18u)&1u,qI=(qm>>18u)&1u,e=(um>>18u)&1u,h=(vm>>18u)&1u,G=(pm>>19u)&1u,D=(qm>>19u)&1u,uJ=(um>>19u)&1u,vJ=(vm>>19u)&1u,pK=(pm>>20u)&1u,n=(qm>>20u)&1u,x=(um>>20u)&1u,i=(vm>>20u)&1u,pL=(pm>>21u)&1u,qL=(qm>>21u)&1u,uL=(um>>21u)&1u,vL=(vm>>21u)&1u,pM=(pm>>22u)&1u,qM=(qm>>22u)&1u,uM=(um>>22u)&1u,vM=(vm>>22u)&1u,pN=(pm>>23u)&1u,qN=(qm>>23u)&1u,uN=(um>>23u)&1u,vN=(vm>>23u)&1u,pO=(pm>>24u)&1u,qO=(qm>>24u)&1u,uO=(um>>24u)&1u,vO=(vm>>24u)&1u,pP=(pm>>25u)&1u,qP=(qm>>25u)&1u,uP=(um>>25u)&1u,vP=(vm>>25u)&1u,pQ=(pm>>26u)&1u,qQ=(qm>>26u)&1u,uQ=(um>>26u)&1u,vQ=(vm>>26u)&1u,C=(pm>>27u)&1u,B=(qm>>27u)&1u,I=(um>>27u)&1u,S=(vm>>27u)&1u,F=(pm>>28u)&1u,t=(qm>>28u)&1u,uS=(um>>28u)&1u,vS=(vm>>28u)&1u,pU=(pm>>30u)&1u,qU=(qm>>30u)&1u,uU=(um>>30u)&1u,vU=(vm>>30u)&1u;
u32 PA=pA^1u,QA=qA^1u,PB=pB^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=pC^1u,QC=qC^1u,UC=uC^1u,VC=vC^1u,PD=pD^1u,QD=qD^1u,UD=uD^1u,VD=vD^1u,PG=pG^1u,QG=qG^1u,UG=uG^1u,VG=vG^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,PI=pI^1u,QI=qI^1u,UI=e^1u,VI=h^1u,PJ=G^1u,QJ=D^1u,PK=pK^1u,QK=n^1u,j=x^1u,k=i^1u,PL=pL^1u,QL=qL^1u,UL=uL^1u,VL=vL^1u,PM=pM^1u,QM=qM^1u,T=uM^1u,b=vM^1u,PN=pN^1u,QN=qN^1u,UN=uN^1u,VN=vN^1u,PO=pO^1u,QO=qO^1u,UO=uO^1u,VO=vO^1u,PP=pP^1u,QP=qP^1u,UP=uP^1u,VP=vP^1u,PQ=pQ^1u,QQ=qQ^1u,UQ=uQ^1u,VQ=vQ^1u,PR=C^1u,QR=B^1u,UR=I^1u,VR=S^1u,PS=F^1u,QS=t^1u,US=uS^1u,VS=vS^1u,y=pU^1u,QU=qU^1u,UU=uU^1u,VU=vU^1u;u32 Z0=qA|RT,Z1=pA|RT,Z2=uP|vQ,Z3=uQ|vP,Z4=uN|uO,Z5=qN|qO,Z6=vN|vO,Z7=pN|pO,Z8=vP|vQ,Z9=uP|uQ,ZA=uL|i,ZB=x|vL,ZC=i|vL,ZD=pL|pM,ZE=qL|qM,ZF=x|uL,ZG=pB|qC,ZH=pL|qM,ZI=pP|pQ,ZJ=uN|vO,ZK=pD|qA,ZL=pM|qL,ZM=qB|qC,ZN=uO|vN,ZO=pC|qB,ZP=pA|qD,ZQ=pQ|qP,ZR=qP|qQ,ZS=pN|qO,ZT=pO|qN,ZU=pP|qQ,ZW=pA|pD;
u32 ZX=pB|pC,ZY=qA|qD,ZZ=pK|qI,Za=pI|n,Zb=pI|pK,Zc=qI|n,Zd=uS|uU,Ze=vS|vU,Zf=uU|vS,Zg=uS|vU,Zh=uM|h,Zi=e|uM,Zj=h|vM,Zk=e|vM,Zl=qD|Z1,Zm=qG|qH,Zn=pD|Z0,Zo=qD|Z0,Zp=uG|uH,Zq=pD|Z1,Zr=vG|vH,Zs=pH|qG,Zt=uG|vH,Zu=pG|pH,Zv=uH|vG,Zw=pG|qH,Zx=uB|RA,Zy=vB|RA,Zz=PA|RT,Y0=QA|RT,Y1=vU|RT,Y2=pA|vD;u32 Y3=qA|uD,Y4=pA|uD,Y5=uU|RT,Y6=qA|vD,Y7=vD|Z0,Y8=A|ZK,Y9=pI|vM,YA=qI|uM,YB=A|ZY,YC=ZD|ZI,YD=pI|uM,YE=qI|vM,YF=I|Zf,YG=ZE|ZR,YH=Z2|Z4,YI=I|Zd,YJ=Z3|Z6,YK=qM|VL,YL=I|Zg,YM=A|ZP,YN=pM|UL,YO=pO|VN,YP=qP|QQ,YQ=uD|Z1,YR=vN|UO,YS=vQ|QP,YT=Z4|Z8,YU=pA|QD,YV=pL|QM,YW=pP|PQ,YX=C|F,YY=qL|PM;u32 YZ=qO|UN,Ya=uD|QA,Yb=e|Z5,Yc=uN|VO,Yd=uQ|PP,Ye=h|ZS,Yf=S|Ze,Yg=Z2|ZJ,Yh=Z8|ZJ,Yi=pN|QO,Yj=pP|QQ,Yk=qN|PO,Yl=qP|PQ,Ym=uD|Z0,Yn=e|Z7,Yo=e|ZS,Yp=uO|QN,Yq=uQ|QP,Yr=vD|Z1,Ys=h|Z5,Yt=h|ZT,Yu=vO|PN,Yv=vQ|PP,Yw=A|ZW,Yx=Z2|Z6,Yy=Z2|ZN,Yz=Z3|Z4,W0=Z3|ZJ,W1=Z6|Z9,W2=ZB|Zk,W3=e|ZT,W4=vC|Zx;
u32 W5=h|Z7,W6=Z3|ZN,W7=Z9|ZN,W8=ZA|Zh,W9=ZC|Zh,WA=ZD|ZU,WB=ZE|ZQ,WC=F|B,WD=S|Zf,WE=vU|QS,WF=Z4|Z9,WG=Z8|ZN,WH=uC|Zy,WI=S|Zd,WJ=RD|ZM,WK=Z6|Z8,WL=Z9|ZJ,WM=ZA|Zi,WN=ZH|Zb,WO=ZL|Zc,WP=qB|PC,WQ=t|ZG,WR=uC|Zx,WS=I|Ze,WT=vC|PB,WU=S|Zg,WV=ZB|Zj,WW=ZF|Zk,WX=pA|PD,WY=pB|PC,WZ=pK|UI,Wa=pN|PO;u32 Wb=n|UI,Wc=n|VI,Wd=t|ZO,We=uL|PK,Wf=uM|PL,Wg=uO|PN,Wh=vC|QB,Wi=vD|QA,Wj=vL|QK,Wk=vM|QL,Wl=vU|PS,Wm=ZA|Zj,Wn=ZH|Za,Wo=ZH|Zc,Wp=pB|QC,Wq=pL|PM,Wr=qA|PD,Ws=qA|QD,Wt=qM|UL,Wu=qN|QO,Wv=uC|QB,Ww=uD|PA,Wx=uL|QK,Wy=vC|Zy,Wz=vD|PA,J0=vD|Zz,J1=vO|QN,J2=PD|Z0,J3=ZC|Zi,J4=ZF|Zj,J5=ZL|Zb,J6=pK|VI;u32 J7=pM|VL,J8=pQ|VP,J9=qB|QC,JA=qL|QM,JB=qQ|UP,JC=uC|PB,JD=uP|VQ,JE=uU|QS,JF=vL|PK,JG=vP|UQ,JH=RD|ZX,JI=ZB|Zi,JJ=ZF|Zi,JK=ZL|ZZ,JL=ZC|Zj,JM=uD|Zz,JN=uM|QI,JO=uU|PS,JP=vM|PI,JQ=vM|QI,JR=QD|Z0,JS=RD|ZG,JT=RD|ZO,JU=ZD|Zc,JV=ZE|Zb,JW=ZH|ZZ,JX=qQ|VP,JY=t|ZM,JZ=uM|PI,Ja=vP|VQ,Jb=Z5|ZI,Jc=ZA|Zk;
u32 Jd=ZB|Zh,Je=ZC|Zk,Jf=ZF|Zh,Jg=pG|PH,Jh=pQ|UP,Ji=qO|VN,Jj=uH|PG,Jk=uP|UQ,Jl=vD|Y0,Jm=vN|VO,Jn=PD|Z1,Jo=Z7|ZR,Jp=ZL|Za,Jq=pK|ZH,Jr=F|qU,Js=qH|UG;
if(!pE){if(!pF){if(!G){if(!C){{u32 s0=F|y|ZX|Zu,s1=rN|c|ZG|Zm|JO;_BK(2)f0=s0|Z7|ZW|Zb|YC,f1=s0|Z5|Zc|YB|YG,f2=s1|ZQ|Zb|Zn|YO|YV,f3=s1|ZP|ZU|Zc|YY|YZ;_BF(4)_P2(0x0,0xc243143f)}}}}if(!B){{u32 s0=F|rQ|m|ZG|Zw|Y5,s1=F|QU|rP|d|ZM|Zm;_BK(2)f0=s1|ZK|Yk|Wo|JB,f1=s1|YM|Yi|J5|J8,f2=s0|Zl|WO|J1|JD;_BF(3)_P1(0x4ed71e41)K1(2,0x6ab630d6)}}}}if(!I){{u32 s0=qU|US|E|ZM|Zm,s1=rD|c|Zd|Zm|J9,s2=qG|PH|rI|a|ZM|Zd,s3=rO|RK|N|ZM|Zd|Zs,s4=L|a|N|ZX|Ze|Zw;_BK(5)f0=s0|Z7|ZD|ZW|ZZ|Yl,f1=s0|Z5|ZE|Za|YB|Yj,f2=s1|UD|Z0|ZZ|YV|Yh,f3=s1|pA|VD|Za|YY|W7,f4=s2|Zl|Yg|WZ|Wf,f5=s2|ZK|W6|Wc|Wk,f6=s3|Zn|YE|YR|Yq|Wx,f7=s3|ZP|YD|Yc|Yv|JF,f8=s4|QL|b|Z7|Zb|Zn|Yd,f9=s4|PL|T|Z5|ZP|Zc|YS;_BF(10)_P5(0xda071bcf,0xd8c73fb9,0x5ac53bb0,0x5f351e37,0xc2207f8)}}}}if(!S){{u32 s0=RK|ZX|Zg|Zw,s1=qU|uS|A|c|ZM|Zw,s2=pC|VB|RA|c|Ze|Zm,s3=L|a|d|ZM|Zf|Zs;_BK(4)f0=s0|Zq|YD|YT|We,f1=s0|ZY|YE|W1|Wj,f2=s2|qD|Zc|Zz|YV|W0,f3=s2|pD|QA|Zb|YY|Yy,f4=s3|QL|T|Z2|Zc|Zq|Yk,f5=s3|PL|b|Z3|ZY|Zb|Yi,f6=s1|ZZ|Yw|W6|Wq;_BF(7)_P3(0x11e20076,0x84d72311,0x42f519b9)K1(6,0x55061a33)}}}}if(C){{u32 s0=rD|Zd|Zs|Wh;_BK(1)f0=s0|UD|Z1|Z5|ZZ|WA,f1=s0|qA|VD|Z7|Za|WB;_BF(2)_P1(0xd5852a7a)}}}}else if(B){{u32 s0=UC|Ze|Zs|Zy;_BK(1)f0=s0|qD|Z5|Zc|Y0|YC,f1=s0|pD|PA|Z7|Zb|YG;_BF(2)_P1(0x899536d2)}}}}else if(I){{u32 s0=pU|d|Zu|Wd,s1=F|a|ZO|Zm|Y1;_BK(2)f0=s0|Z2|ZD|ZP|ZZ|Yk,f1=s0|Z3|ZE|Za|Y8|Yi,f2=s1|vM|PL|Zb|Zn|Yg;_BF(3)_P1(0x9a842b86)K1(2,0xaa830d19)}}}}else if(S){{u32 s0=qU|N|Zm|WQ;_BK(1)f0=s0|Z7|ZY|Yd|Wn,f1=s0|Z5|YS|Yw|JK;_BF(2)_P1(0xd45335c7)}}}}}if(!D){if(!C){{u32 s0=rD|Zm|Wv|JO,s1=PG|y|UH|WQ,s2=rP|m|Zu|Y5|Wd,s3=t|QU|rQ|d|ZX|Zs;_BK(4)f0=s0|UD|Z1|Z7|Zc|YG,f1=s0|qA|VD|Z5|Zb|YC,f2=s1|ZY|J5|Jo,f3=s1|Yw|Wo|Jb,f4=s3|ZE|ZP|Za|Yi|JD,f5=s3|ZD|ZZ|Y8|Yk|JG,f6=s2|ZD|Za|Zn|Wg|JB;_BF(7)_P3(0x467f38f0,0x962a3704,0xd37922c3)K1(6,0xf7180c54)}}}}if(!B){{u32 s0=F|pU|rN|a|ZG|Zu,s1=VC|Zm|Zy|WE,s2=rO|m|Zm|Y1|WQ,s3=y|rQ|N|Zw|JY;_BK(4)f0=s0|ZI|ZY|Zb|YZ|Wf,f1=s0|ZR|Zc|YO|Yw|Wk,f2=s1|qD|Z7|ZZ|Y0|WB,f3=s1|pD|PA|Z5|Za|WA,f4=s3|PP|UQ|Z5|ZY|JK,f5=s3|QP|VQ|Z7|Yw|Wn,f6=s2|QN|UO|ZI|Zq|JW;_BF(7)_P3(0x89c8348a,0x1a6f2458,0x9dae3c82)K1(6,0xb9cf1215)}}}}if(!I){{u32 s0=pU|VS|d|ZM|Zw,s1=PB|UC|m|Zd|Zm,s2=uH|QG|rI|a|ZO|Zf,s3=rP|RK|E|ZM|Ze|Zu,s4=US|a|ZM|Zs|Y1;_BK(5)f0=s0|Z8|ZE|ZP|Zc|Yi,f1=s0|Z9|ZD|Zb|Y8|Yk,f2=s1|Z3|ZE|Za|Zq|J1,f3=s1|Z2|ZD|ZY|ZZ|Wg,f4=s2|uM|QL|Zn|W0|WZ,f5=s2|vM|PL|ZP|Yy|Wc,f6=s3|QQ|VP|Z6|Zo|YA|JF,f7=s3|PQ|UP|Z4|ZW|Y9|Wx,f8=s4|uM|QL|Za|Zn|WG;_BF(9)_P4(0x97e390c,0x5cfb1376,0xccef0cb4,0x8c4c3cf4)K1(8,0x39791f93)}}}}if(!S){{u32 s0=qU|VS|N|ZX|Zs,s1=rD|m|Ze|Zm|W4,s2=PG|VH|RK|ZG|Ze,s3=rO|RK|E|ZX|Zf|Zm,s4=L|a|E|ZM|Zg|Zu;_BK(5)f0=s0|Z5|ZY|Yq|J5,f1=s0|Z7|Yv|Yw|Wo,f2=s1|VD|Z8|Y0|J1|JV,f3=s1|PA|UD|Z9|Wg|JU,f4=s2|Zo|YD|WF|JF,f5=s2|ZW|YE|WK|Wx,f6=s3|Zl|Y9|Yc|Yl|Wj,f7=s3|ZK|YA|YR|Yj|We,f8=s4|PL|b|Z5|ZZ|Zl|YW,f9=s4|QL|T|Z7|ZK|Za|YP;_BF(10)_P5(0x47a9274d,0xeb0fde,0x87c83772,0xc29b22b5,0x918c3b7a)}}}}if(C){{u32 s0=rN|c|ZX|Zd|Zs,s1=y|US|ZG|Zw;_BK(2)f0=s0|ZI|Za|Zn|YY|YZ,f1=s0|ZP|ZR|ZZ|YO|YV,f2=s1|Z5|ZW|Za|WB,f3=s1|Z7|ZZ|YB|WA;_BF(4)_P2(0x51b906b5,0x93fa128a)}}}}else if(I){{u32 s0=E|ZO|Zs|Jr;_BK(1)f0=s0|Z5|ZE|ZW|Zc|YW,f1=s0|Z7|ZD|Zb|YB|YP;_BF(2)_P1(0x49fd0945)}}}}else if(S){{u32 s0=RK|ZG|Zu|Wl;_BK(1)f0=s0|Zq|Y9|Yx|Wj,f1=s0|ZY|YA|Yz|We;_BF(2)_P1(0x821812fc)}}}}}if(!uJ){if(!C){{u32 s0=vH|QG|rQ|ZG|WE,s1=pG|QH|rO|ZX|JE,s2=F|rQ|O|ZX|Zm|Y5;_BK(3)f0=s0|ZJ|Zl|J4|JD,f1=s0|ZK|ZN|J3|JG,f2=s1|uN|UO|ZR|Zo|W8,f3=s1|ZI|ZW|W2|Jm,f4=s2|ZA|ZN|Zl|JQ|Jk;_BF(5)_P2(0x92b930d5,0xd7ea2512)K1(4,0x672f23f2)}}}}if(!B){{u32 s0=qU|vH|PG|X|Wd,s1=vH|PG|L|Y1|WQ,s2=qG|PH|rP|ZM|WE,s3=L|O|ZX|Zw|JO,s4=F|y|rN|O|ZG|Zs;_BK(5)f0=s0|j|ZH|ZI|ZP|Yo,f1=s0|k|ZL|ZR|Y8|Yt,f2=s2|ZN|Zl|WW|J8,f3=s2|ZJ|ZK|W9|JB,f4=s3|PI|T|Z5|ZB|ZR|Zn,f5=s3|QI|b|Z7|ZA|ZI|ZP,f6=s4|ZB|ZU|ZW|YZ|JP,f7=s4|ZA|ZQ|YB|YO|JN,f8=s1|T|ZC|ZQ|Zn|Yn;_BF(9)_P4(0x595c2b6c,0x993d3b53,0xcfda071b,0xd991324)K1(8,0x3a4c143c)}}}}if(!I){{u32 s0=vS|UU|ZO|Jj,s1=X|O|m|ZG|Zg|Zm;_BK(2)f0=s0|Zl|Yh|WW,f1=s0|ZK|W7|W9,f2=s1|PI|j|Z3|ZE|Zq|Yu,f3=s1|QI|k|Z2|ZD|ZY|Yp;_BF(4)_P2(0x48be2b1a,0x1c7b1352)}}}}if(!S){{u32 s0=M|m|ZO|Zd|Jg;_BK(1)f0=s0|e|x|Z9|Zl|YK|Wg,f1=s0|h|i|Z8|ZK|YN|J1;_BF(2)_P1(0x575c2894)}}}}if(C){{u32 s0=rO|ZX|Zd|Jj,s1=qG|PH|rQ|ZG|Zg;_BK(2)f0=s0|ZQ|Zq|J4|Jm,f1=s0|uN|UO|ZU|ZY|J3,f2=s1|ZN|Zn|W8|Jk,f3=s1|ZJ|ZP|W2|Ja;_BF(4)_P2(0xd23a009c,0x9769155b)}}}}else if(B){{u32 s0=vH|QG|rP|ZM|Zg;_BK(1)f0=s0|ZJ|Zn|WM|JX,f1=s0|ZN|ZP|WV|Jh;_BF(2)_P1(0x9ced1edd)}}}}}if(!vJ){if(!C){{u32 s0=F|pU|M|O|ZX|Zs,s1=vH|PG|rO|ZG|JO,s2=qG|QH|rQ|ZX|Wl,s3=t|rO|O|ZX|Zw|Y1;_BK(4)f0=s0|x|PI|Z7|ZU|ZY|YK,f1=s0|i|QI|Z5|ZQ|YN|Yw,f2=s1|uN|UO|ZI|Zq|W9,f3=s1|ZR|ZY|WW|Jm,f4=s2|ZJ|Zn|WV|JG,f5=s2|ZN|ZP|WM|JD,f6=s3|ZB|ZU|Zq|JN|Jm;_BF(7)_P3(0x845127ae,0x41c01216,0x49307d1)K1(6,0xb4560131)}}}}if(!B){{u32 s0=pG|QH|X|ZM|Jr,s1=uH|QG|rP|ZO|Wl,s2=pG|F|QH|L|ZX|Y1,s3=rP|O|Zs|Y5|JY;_BK(4)f0=s0|j|ZK|YG|Yo,f1=s0|k|YC|YM|Yt,f2=s1|ZN|Zn|W2|JB,f3=s1|ZJ|ZP|W8|J8,f4=s2|T|ZA|ZU|Zl|Yn,f5=s3|ZC|ZJ|Zn|JP|Jh;_BF(6)_P2(0xcf761c68,0xf170c57)K1(4,0xac662338)K1(5,0xfa811f70)}}}}if(!I){{u32 s0=uS|UU|ZM|Jg,s1=rD|O|Ze|Zw|WR;_BK(2)f0=s0|Zn|W2|WL,f1=s0|ZP|W8|WG,f2=s1|VD|ZF|Y0|W6|JZ,f3=s1|PA|UD|ZC|Yg|JQ;_BF(4)_P2(0xde941c1e,0xd721cfa)}}}}if(!S){{u32 s0=PB|VC|O|Zd|Zw,s1=M|m|ZM|Zf|Jj;_BK(2)f0=s0|ZA|Zq|WG|JZ,f1=s0|ZB|ZY|WL|JQ,f2=s1|e|x|Z8|Zn|Wg|Wt,f3=s1|h|i|Z9|ZP|J1|J7;_BF(4)_P2(0x51620052,0xc1761f90)}}}}if(C){{u32 s0=uH|QG|rQ|ZX|Ze,s1=rO|ZG|Zf|Jg;_BK(2)f0=s0|ZN|Zl|W9|Ja,f1=s0|ZJ|ZK|WW|Jk,f2=s1|ZU|Zo|WV|Jm,f3=s1|uN|UO|ZQ|ZW|WM;_BF(4)_P2(0x143225f,0x44103798)}}}}else if(B){{u32 s0=qG|QH|rP|ZO|Ze,s1=L|O|ZG|Zd|Zu;_BK(2)f0=s0|ZJ|Zl|J3|Jh,f1=s0|ZK|ZN|J4|JX,f2=s1|PI|b|Z7|ZA|ZU|Zn,f3=s1|QI|T|Z5|ZB|ZP|ZQ;_BF(4)_P2(0xac729d9,0x5c201591)}}}}}if(G){{u32 s0=B|qU|L|Zm|JY,s1=B|t|X|ZX|Zm|Y1,s2=PR|M|ZO|Ze|Zw,s3=rN|E|ZG|Zm|WD,s4=I|vS|y|A|ZX|Zs;_BK(5)f0=s0|qI|T|Z5|ZF|ZU|ZW,f1=s0|pI|b|Z7|ZC|ZQ|YB,f2=s2|qI|i|Z5|ZU|Zl|J7,f3=s2|pI|x|Z7|ZK|ZQ|Wt,f4=s3|ZF|Zn|Y9|YZ|Yj,f5=s3|ZC|ZP|YA|YO|Yl,f6=s1|qI|k|ZT|Zo|YG,f7=s4|ZF|YD|Yh|Yw;_BF(8)_P3(0x5df71a08,0x85862837,0x45b315f8)K1(6,0x3ee72558)K1(7,0x8f1003b)}}}}else if(D){{u32 s0=C|M|ZM|Zu|WE,s1=rN|d|ZG|Zw|WU,s2=rN|N|ZO|Zs|YI;_BK(3)f0=s0|qI|x|Zl|Wt|Jo,f1=s0|pI|i|ZK|J7|Jb,f2=s1|PO|UN|Z9|ZC|Zo|YD,f3=s1|QO|VN|Z8|ZF|ZW|YE,f4=s2|ZB|Zl|YE|YO|Yv,f5=s2|ZA|ZK|YD|YZ|Yq;_BF(6)_P3(0x167c3abd,0x96ca373b,0xd81d297a)}}}}else if(uJ){{u32 s0=vH|QG|c|ZG|WU,s1=O|E|ZX|Zw|YF;_BK(2)f0=s0|pK|h|Zl|YV|W6,f1=s0|n|e|ZK|YY|Yg,f2=s1|pK|PI|Z7|ZL|Zn|YW,f3=s1|n|QI|Z5|ZH|ZP|YP;_BF(4)_P2(0x15493112,0x482a06dc)}}}}else if(vJ){{u32 s0=qG|QH|c|ZX|Yf,s1=O|d|ZX|Zm|YL,s2=O|N|ZM|Zu|WI;_BK(3)f0=s0|pK|h|Zn|Yy|JA,f1=s0|n|e|ZP|W0|Wq,f2=s1|n|PI|Z2|ZH|Zo|Yi,f3=s1|pK|QI|Z3|ZL|ZW|Yk,f4=s2|pK|QI|Z5|ZD|Zl|Yd,f5=s2|n|PI|Z7|ZE|ZK|YS;_BF(6)_P3(0x83630616,0x9b53241f,0xd5843a5e)}}}}}if(!qF){if(!G){if(!C){{u32 s0=M|RK|ZG|Zs|Wl,s1=rO|c|ZO|Zw|JE,s2=y|rO|m|Zs|JY,s3=rQ|N|Zu|Y1|WQ;_BK(4)f0=s0|pI|QK|Z7|ZQ|Zo|YN,f1=s0|qI|PK|Z5|ZU|ZW|YK,f2=s1|ZI|ZZ|Zo|YR|YY,f3=s1|ZR|ZW|Za|YV|Yc,f4=s2|PN|UO|ZP|ZZ|WB,f5=s2|QN|VO|Za|Y8|WA,f6=s3|QP|UQ|ZD|ZS|ZZ|Zn;_BF(7)_P3(0x8231b54f,0xd126ac80,0x1365b8bf)K1(6,0x37049628)}}}}if(!B){{u32 s0=rQ|a|ZO|Zu|Jr,s1=PG|VH|Y1|JY,s2=pG|QH|rI|ZO|JO,s3=rP|c|ZG|Zs|WE,s4=t|QU|rP|m|ZX|Zw,s5=rQ|d|Zm|Y5|Wd;_BK(6)f0=s0|Z4|ZY|Zc|Wf|Ja,f1=s0|Z6|Zb|Yw|Wk|Jk,f2=s2|ZS|Zn|YC|Wb,f3=s2|ZP|ZT|YG|J6,f4=s3|Z4|Za|Zl|JA|JB,f5=s3|Z6|ZK|ZZ|Wq|J8,f6=s4|ZY|Yp|JX|Jp,f7=s4|Yu|Yw|JW|Jh,f8=s1|ZT|Zb|Zn|WA,f9=s5|Zq|Wn|Wu|Ja;_BF(10)_P4(0x49d4aef6,0xc9168e89,0x9ff1b2c1,0x5db2a6fe)K1(8,0x3c809dae)K1(9,0x79d38869)}}}}if(!I){{u32 s0=QB|VC|E|Zg|Zm,s1=rN|RK|N|ZX|Zf|Zu;_BK(2)f0=s0|ZE|ZT|ZZ|Zq|Yj,f1=s0|ZD|ZS|ZY|Za|Yl,f2=s1|Zo|YD|YO|Yd|Wj,f3=s1|ZW|YE|YS|YZ|We;_BF(4)_P2(0x9ce7890a,0x4c50a688)}}}}if(!S){{u32 s0=rD|E|Zf|Zm|WH,s1=rN|RK|d|ZM|Ze|Zm,s2=L|a|m|ZX|Zd|Zu,s3=y|US|a|ZG|Zm;_BK(4)f0=s0|VD|ZE|ZT|Zc|Y0|YW,f1=s0|PA|UD|ZD|ZS|Zb|YP,f2=s1|PO|UN|Z2|Zl|YE|JF,f3=s1|QO|VN|Z3|ZK|YD|Wx,f4=s2|PL|b|Z8|Za|Zl|Yp,f5=s2|QL|T|Z9|ZK|ZZ|Yu,f6=s3|ZY|Za|YH|Wf,f7=s3|ZZ|YJ|Yw|Wk;_BF(8)_P4(0xc0f795a2,0x287b8c9,0x5190a106,0x93d3b539)}}}}if(C){{u32 s0=rQ|c|ZM|Zg|Zs;_BK(1)f0=s0|Z4|ZZ|Zn|YY|Ja,f1=s0|Z6|ZP|Za|YV|Jk;_BF(2)_P1(0x91a59cc9)}}}}else if(B){{u32 s0=rI|ZO|Zf|Jj,s1=US|ZM|Zu|Y1;_BK(2)f0=s0|ZH|ZT|ZU|Zl|WZ,f1=s0|ZK|ZL|ZQ|ZS|Wc,f2=s1|ZI|ZS|Zl|Wn;_BF(3)_P1(0xccc6ab07)K1(2,0x3950b820)}}}}else if(I){{u32 s0=F|pU|m|ZG|Zs;_BK(1)f0=s0|Z8|ZW|Yp|JV,f1=s0|Z9|YB|Yu|JU;_BF(2)_P1(0x89e19339)}}}}}if(!D){if(!C){{u32 s0=F|pU|rD|Zm|WP,s1=qU|rP|a|Zw|WQ,s2=rQ|c|ZO|Zm|Wl,s3=F|QU|rQ|m|ZM|Zu,s4=F|rP|d|ZG|Zs|Y5;_BK(5)f0=s0|pA|UD|ZT|Zc|YC,f1=s0|qA|VD|A|ZS|Zb|YG,f2=s1|uM|QL|Z6|ZW|Za|JX,f3=s1|vM|PL|Z4|ZZ|YB|Jh,f4=s2|Z6|Zc|Zn|YV|JD,f5=s2|Z4|ZP|Zb|YY|JG,f6=s3|ZW|Yu|JU|Ja,f7=s3|YB|Yp|JV|Jk,f8=s4|ZE|Zc|Zo|Wa|JX;_BF(9)_P4(0x9faa35,0xd47a9274,0x25f8e43,0xc01c9a7c)K1(8,0xe47db4eb)}}}}if(!B){{u32 s0=F|ZO|Zw|Y1,s1=qC|t|qU|VB|RA|Zm,s2=L|RK|ZG|Zw|Jr,s3=pU|rO|a|Zs|Wd,s4=vH|PG|rI|ZM|JE;_BK(5)f0=s1|qD|QA|ZT|ZZ|WA,f1=s1|pD|PA|A|ZS|Za|WB,f2=s2|pI|b|ZK|Wx|Jb,f3=s2|qI|T|YM|JF|Jo,f4=s3|ZK|ZQ|ZZ|Yc|Wk,f5=s3|ZU|Za|YM|YR|Wf,f6=s4|ZL|ZR|ZS|Zl|Wb,f7=s4|ZH|ZI|ZK|ZT|J6,f8=s0|ZQ|ZT|Zl|J5;_BF(9)_P4(0x5c8fb69d,0xc9ba95fa,0x9aad8c35,0x5f3cb98d)K1(8,0xaaaaaaaa)}}}}if(!I){{u32 s0=uS|UU|c|ZG|Zu,s1=pU|US|m|ZX|Zm,s2=UC|a|Ze|Zu|Zy,s3=rD|N|Zd|Zs|W4,s4=QB|VC|d|Zf|Zw,s5=uS|y|A|RK|ZO|Zu;_BK(6)f0=s0|Za|Zn|YV|WK,f1=s0|ZP|ZZ|YY|WF,f2=s1|Z2|ZD|ZW|Za|Yu,f3=s1|Z3|ZE|ZZ|YB|Yp,f4=s2|pD|Zc|Zz|YT|Wk,f5=s2|qD|QA|Zb|W1|Wf,f6=s3|UD|ZS|Zz|Yd|Wn,f7=s3|QA|VD|ZT|YS|JK,f8=s4|Z9|Zl|Wu|JU,f9=s4|Z8|ZK|Wa|JV,fA=s5|Y8|YE|W0|Wx;_BF(11)_P5(0xd858958c,0x1a1b81b3,0x89bc9161,0x5d59a920,0x4f9eabc9)K1(A,0x9cbc8fc9)}}}}if(!S){{u32 s0=rD|d|Zg|Zw|WH,s1=PB|UC|N|Ze|Zs,s2=rD|a|Zd|Zu|Wh,s3=rN|RK|E|ZM|Zd|Zw;_BK(4)f0=s0|UD|Z2|ZD|ZZ|Y0|Wu,f1=s0|PA|VD|Z3|ZE|Za|Wa,f2=s1|ZS|Zo|Yv|WN,f3=s1|ZT|ZW|Yq|WO,f4=s2|VD|Z0|ZZ|Yz|Wk,f5=s2|pA|UD|Za|Yx|Wf,f6=s3|Zq|YA|YW|YZ|Wx,f7=s3|ZY|Y9|YO|YP|JF;_BF(8)_P4(0x138eb761,0x149b588,0xd5ac8dc9,0xd1fe9a0a)}}}}if(C){{u32 s0=M|RK|ZX|Zg|Zm,s1=rO|c|ZM|Zf|Zu;_BK(2)f0=s0|pI|PK|Zo|YK|Jb,f1=s0|qI|QK|ZW|YN|Jo,f2=s1|ZQ|Zc|Zo|YV|Yc,f3=s1|ZU|ZW|Zb|YR|YY;_BF(4)_P2(0x11cba7c5,0x42dcbe0a)}}}}else if(B){{u32 s0=rI|ZM|Zd|Jg,s1=rP|c|ZX|Ze|Zm;_BK(2)f0=s0|ZT|Zn|WB|WZ,f1=s0|ZP|ZS|WA|Wc,f2=s1|Z6|Zb|Zl|Wq|JX,f3=s1|Z4|ZK|Zc|JA|Jh;_BF(4)_P2(0x5aec9c03,0xc0ba04b)}}}}else if(S){{u32 s0=F|y|a|ZX|Zs;_BK(1)f0=s0|ZY|Zb|WK|Wk,f1=s0|Zc|Yw|WF|Wf;_BF(2)_P1(0x29a7b3)}}}}}if(!uJ){if(!C){{u32 s0=F|y|L|ZO|Jg,s1=qG|QH|rN|ZM|JO,s2=QU|rP|O|Zm|WQ;_BK(3)f0=s0|T|ZC|ZR|ZW|W3,f1=s0|b|ZF|ZI|YB|Ye,f2=s1|pO|UN|ZU|Zn|Je,f3=s1|ZP|ZQ|Jf|Ji,f4=s2|Z6|ZA|ZY|J8|JP,f5=s2|Z4|ZB|Yw|JB|JN;_BF(6)_P3(0x6cc8992,0xc48f9dad,0x502bb5da)}}}}if(!B){{u32 s0=y|rO|O|Zu|Wd;_BK(1)f0=s0|ZF|ZP|ZR|Yc|JN,f1=s0|ZC|ZI|Y8|YR|JP;_BF(2)_P1(0x1efcab9b)}}}}if(!I){{u32 s0=qG|QH|rD|Zd|Wp,s1=pG|QH|M|N|ZO|Ze,s2=X|O|d|ZO|Ze|Zw,s3=M|O|c|ZG|Zd|Zs;_BK(4)f0=s0|UD|Z0|W1|JL,f1=s0|pA|VD|YT|JJ,f2=s1|i|Zn|YS|W3|Wt,f3=s1|x|ZP|Yd|Ye|J7,f4=s2|QI|j|Z9|ZD|Zl|Yi,f5=s2|PI|k|Z8|ZE|ZK|Yk,f6=s3|i|PI|PM|VL|Zl|YJ,f7=s3|x|QI|QM|UL|ZK|YH;_BF(8)_P4(0xde0bb62b,0xaee8e6a,0xf1eabed,0x5c09b222)}}}}if(!S){{u32 s0=pG|qU|uS|QH|A|ZG,s1=pC|qG|QH|UB|RA|Ze,s2=M|E|ZX|Ze|Jj,s3=pG|QH|X|c|ZO|Zg,s4=qG|PH|M|d|ZG|Zf,s5=X|O|N|ZG|Zf|Zs;_BK(6)f0=s1|qD|Zz|Yx|WV,f1=s1|pD|QA|Yz|WM,f2=s2|i|Zn|YW|Ye|Wt,f3=s2|x|ZP|YP|W3|J7,f4=s3|e|k|Zq|YY|W7,f5=s3|h|j|ZY|YV|Yh,f6=s4|x|h|Z3|Zq|YN|Wa,f7=s4|e|i|Z2|ZY|YK|Wu,f8=s5|PI|k|Z5|ZH|Zo|Yv,f9=s5|QI|j|Z7|ZL|ZW|Yq,fA=s0|YH|Yw|W9;_BF(11)_P5(0x821baa83,0x16a85ec,0x172e89e4,0x4439902b,0x41c9b5ac)K1(A,0x53ca93a1)}}}}if(C){{u32 s0=uH|QG|rN|ZM|Zf;_BK(1)f0=s0|ZI|Zl|JI|Ji,f1=s0|pO|UN|ZK|ZR|Wm;_BF(2)_P1(0xc15fb823)}}}}else if(S){{u32 s0=F|pU|O|ZX|Zu;_BK(1)f0=s0|ZF|ZW|YJ|JZ,f1=s0|ZC|YB|YH|JQ;_BF(2)_P1(0x8478801d)}}}}}if(!vJ){if(!C){{u32 s0=y|L|JY|Jj,s1=vH|QG|rN|ZO|JE,s2=F|rN|O|ZM|Zm|Y1;_BK(3)f0=s0|T|ZA|ZI|ZY|W3,f1=s0|b|ZB|ZR|Ye|Yw,f2=s1|pO|UN|ZQ|Zl|Jc,f3=s1|ZK|ZU|Jd|Ji,f4=s2|ZF|ZR|Zl|JP|Ji;_BF(5)_P2(0x90e6be96,0x52a5aaa9)K1(4,0xa733b98e)}}}}if(!B){{u32 s0=F|QU|rQ|O|ZO|Zs;_BK(1)f0=s0|Z4|ZC|ZW|JG|JQ,f1=s0|Z6|ZF|YB|JD|JZ;_BF(2)_P1(0xcd858958)}}}}if(!I){{u32 s0=vH|QG|rD|Zf|WY,s1=vH|PG|M|N|ZM|Zg,s2=X|O|E|ZO|Zd|Zm;_BK(3)f0=s0|VD|Z1|WK|Wm,f1=s0|qA|UD|WF|JI,f2=s1|i|Zl|YK|Yd|W3,f3=s1|x|ZK|YN|YS|Ye,f4=s2|QI|k|Z7|ZE|Zq|Yj,f5=s2|PI|j|Z5|ZD|ZY|Yl;_BF(6)_P3(0x4821812f,0x9cc4b96e,0xdc67892e)}}}}if(!S){{u32 s0=qU|vH|vS|PG|A|ZX,s1=pU|US|O|ZG|Zw,s2=qC|vH|QG|UB|RA|Zg,s3=vH|PG|X|c|ZM|Ze,s4=uH|QG|M|d|ZX|Zd,s5=M|E|ZG|Zg|Jg;_BK(6)f0=s1|ZC|ZW|WF|JP,f1=s1|ZF|YB|WK|JN,f2=s2|pD|Y0|YJ|J4,f3=s2|qD|PA|YH|J3,f4=s3|e|k|Zo|WG|Wq,f5=s3|h|j|ZW|WL|JA,f6=s4|x|h|Z2|Zo|Wa|J7,f7=s4|e|i|Z3|ZW|Wt|Wu,f8=s5|i|Zl|YK|YP|Ye,f9=s5|x|ZK|YN|YW|W3,fA=s0|YB|Yz|W8;_BF(11)_P5(0x17829297,0x14319d87,0x8104bee0,0xd213a72f,0x9740b2e8)K1(A,0xc5e0a4a5)}}}}if(C){{u32 s0=qG|PH|rN|ZO|Zd;_BK(1)f0=s0|ZR|Zn|JJ|Ji,f1=s0|pO|UN|ZI|ZP|JL;_BF(2)_P1(0x57758f27)}}}}}if(G){{u32 s0=QG|VH|ZM|WU,s1=rO|E|ZO|Zw|WI,s2=rP|E|ZG|Zs|YL,s3=VR|ZM|Zs|WE;_BK(4)f0=s0|ZC|Zl|YE|YH,f1=s0|ZF|ZK|YD|YJ,f2=s1|ZB|Zo|YA|YP|Yc,f3=s1|ZA|ZW|Y9|YR|YW,f4=s2|PQ|VP|Z6|ZC|Zl|Y9,f5=s2|QQ|UP|Z4|ZF|ZK|YA,f6=s3|ZB|Zn|YA|W1,f7=s3|ZA|ZP|Y9|YT;_BF(8)_P4(0x1385b880,0x56d6ad47,0x1801b306,0x16559d0e)}}}}else if(D){{u32 s0=ZO|Zm|Yf,s1=C|y|X|Zs|Wd,s2=rO|N|ZG|Zu|YF;_BK(3)f0=s0|ZA|Zn|YE|Yz,f1=s0|ZB|ZP|YD|Yx,f2=s1|qI|k|Z7|ZH|ZK|ZU,f3=s1|pI|j|Z5|ZL|ZQ|YM,f4=s2|ZF|Zq|YD|YR|YS,f5=s2|ZC|ZY|YE|Yc|Yd;_BF(6)_P3(0x85af8f84,0x944d8ff2,0xcb7891c5)}}}}else if(uJ){{u32 s0=qG|B|qU|QH|WQ;_BK(1)f0=s0|n|ZL|ZQ|ZW|Ye,f1=s0|ZU|YB|W3|Jq;_BF(2)_P1(0x5b3b939a)}}}}else if(vJ){{u32 s0=qU|vH|QG|ZX|WC,s1=O|m|ZM|Zw|WS;_BK(2)f0=s0|n|ZY|Ye|WA,f1=s0|pK|Yw|W3|WB,f2=s1|n|QI|Z8|ZL|Zn|Yu,f3=s1|PI|Z9|ZP|Yp|Jq;_BF(4)_P2(0xcd11a49e,0x88369ca0)}}}}}if(pF){if(!G){{u32 s0=RK|ZM|YI|Js,s1=pH|QU|UG|ZM|WC;_BK(2)f0=s0|Zq|YA|Yg|Wx,f1=s0|ZY|Y9|W6|JF,f2=s1|ZQ|ZS|ZW|JU,f3=s1|ZT|ZU|YB|JV;_BF(4)_P2(0x5af71bf4,0x4b151b82)}}}}if(!D){{u32 s0=uG|VH|RK|ZO|YF,s1=B|uG|QU|UH|Wd,s2=rI|a|ZG|Zv|Yf;_BK(3)f0=s0|Zo|YA|W0|Wj,f1=s0|ZW|Y9|Yy|We,f2=s1|ZS|ZU|ZY|WO,f3=s1|ZQ|ZT|Yw|WN,f4=s2|uM|QL|Zn|WF|Wc,f5=s2|vM|PL|ZP|WK|WZ;_BF(6)_P3(0xccdd2cf0,0xdd3f2c86,0x87fa1736)}}}}if(!uJ){{u32 s0=C|pU|X|Zt|WQ,s1=S|vS|VU|ZG|Zp,s2=C|L|Zt|Y5|Wd,s3=QR|rO|ZM|Zg|Zp,s4=PR|rP|ZX|Zd|Zr,s5=B|rQ|ZO|Zr|JE;_BK(6)f0=s0|k|ZH|ZP|ZQ|W5,f1=s0|j|ZL|ZU|Y8|Yb,f2=s1|Zl|YH|Wm,f3=s1|ZK|YJ|JI,f4=s3|ZI|Zq|YR|Jc,f5=s3|ZR|ZY|Yc|Jd,f6=s4|Z4|Zn|JB|Jf,f7=s4|Z6|ZP|J8|Je,f8=s5|Z4|Zl|Ja|Jc,f9=s5|Z6|ZK|Jd|Jk,fA=s2|T|ZB|ZI|Zn|Ye;_BF(11)_P5(0x124930ee,0x3ab3098,0x992f1b1e,0xd7f8055f,0xd9ac2b57)K1(A,0x71590fbe)}}}}if(!vJ){{u32 s0=M|m|ZX|Zp|WS,s1=B|rO|ZO|Zt|Wl,s2=C|rP|ZG|Zv|JO,s3=QR|rQ|ZM|Zf|Zv;_BK(4)f0=s0|h|i|Z2|Zn|Yu|Wt,f1=s0|e|x|Z3|ZP|Yp|J7,f2=s1|ZQ|Zq|Yc|JI,f3=s1|ZU|ZY|YR|Wm,f4=s2|Z6|Zn|JL|JX,f5=s2|Z4|ZP|JJ|Jh,f6=s3|Z6|Zl|JD|JI,f7=s3|Z4|ZK|Wm|JG;_BF(8)_P4(0x8a630412,0xad50994,0x440217d5,0x4a5639dd)}}}}if(uJ){{u32 s0=c|ZO|Zr|YI;_BK(1)f0=s0|n|e|Zl|YV|W1,f1=s0|pK|h|ZK|YT|YY;_BF(2)_P1(0x5e5c2a90)}}}}}else if(qF){if(!G){{u32 s0=C|t|uG|VH|ZX|Y5,s1=PR|rI|ZG|Ze|Zp;_BK(2)f0=s1|Z5|ZH|ZR|Zl|Wc,f1=s1|Z7|ZI|ZK|ZL|WZ,f2=s0|Z5|ZR|Zn|JU;_BF(3)_P1(0x87d3b085)K1(2,0x7795862c)}}}}if(!D){{u32 s0=ZG|Y5|YX|Js,s1=C|rI|ZX|Zt|WE;_BK(2)f0=s1|Z7|ZL|ZU|Zl|J6,f1=s1|Z5|ZH|ZK|ZQ|Wb,f2=s0|Zl|WO|Jb;_BF(3)_P1(0x1429a20f)K1(2,0xe1bfb128)}}}}if(!uJ){{u32 s0=M|E|ZM|Zp|YF,s1=QR|rN|ZX|Ze|Zv;_BK(2)f0=s0|x|Zn|Yl|Yn|Wt,f1=s0|i|ZP|Yj|Ys|J7,f2=s1|ZQ|Zl|YO|W9,f3=s1|ZK|ZU|YZ|WW;_BF(4)_P2(0x4a7f9e6e,0x8a4aa3a1)}}}}if(!vJ){{u32 s0=pU|I|vS|A|ZM|Zt,s1=pC|VB|RA|Zr|YI,s2=rD|Zr|Yf|J9,s3=X|c|ZX|Zt|YF,s4=M|d|ZM|Zv|YL,s5=M|N|ZX|Zt|WI,s6=B|t|QU|L|ZX|Zp,s7=B|rN|ZG|Zr|WE;_BK(8)f0=s1|pD|Y0|W7|Jc,f1=s1|qD|PA|Yh|Jd,f2=s2|VD|Z1|Yy|WW,f3=s2|qA|UD|W0|W9,f4=s3|h|j|Zo|Yx|Wq,f5=s3|e|k|ZW|Yz|JA,f6=s4|e|i|Z8|Zo|Yi|J7,f7=s4|x|h|Z9|ZW|Yk|Wt,f8=s5|x|Zl|YK|Yq|Ys,f9=s5|i|ZK|YN|Yn|Yv,fA=s6|T|ZF|ZQ|ZY|Ys,fB=s6|b|ZC|ZU|Yn|Yw,fC=s7|ZI|Zl|YZ|J4,fD=s7|ZK|ZR|YO|J3,fE=s0|YB|WL|JJ;_BF(15)_P7(0x5f248605,0x3349aad,0xca11a562,0x9906bcad,0xd7d1a2ec,0xdbf3a514,0x19b0b12b)K1(E,0x8ef5bf27)}}}}if(G){{u32 s0=vG|VH|ZX|YI;_BK(1)f0=s0|ZB|Zl|Y9|Yh,f1=s0|ZA|ZK|YA|W7;_BF(2)_P1(0x5890a302)}}}}else if(D){{u32 s0=qH|VG|ZG|YF;_BK(1)f0=s0|ZF|Zn|Y9|WL,f1=s0|ZC|ZP|YA|WG;_BF(2)_P1(0xceba9406)}}}}else if(vJ){{u32 s0=pU|ZM|Zr|YX;_BK(1)f0=s0|pK|ZD|ZR|ZY|Yn,f1=s0|n|ZE|ZI|Ys|Yw;_BF(2)_P1(0x8604bf1c)}}}}}}if(!qE){if(!pF){if(!G){if(!C){{u32 s0=F|pU|uH|QG|rI|ZX,s1=qU|QS|A|ZG|Zs,s2=pC|UB|RA|Zu|Wl,s3=L|RK|ZO|Zs|WE,s4=QU|rN|RK|Zw|JY,s5=rO|a|ZG|Zw|JO;_BK(6)f0=s0|ZL|ZP|ZR|ZS|Wb,f1=s0|ZH|ZI|ZT|Y8|J6,f2=s2|qD|ZT|ZZ|Y0|WA,f3=s2|pD|PA|ZS|Za|WB,f4=s3|pI|b|Zn|Wx|Jb,f5=s3|qI|T|ZP|JF|Jo,f6=s4|ZQ|ZW|YD|YZ|Wx,f7=s4|ZU|YB|YE|YO|JF,f8=s5|ZQ|ZZ|Zn|Yc|Wk,f9=s5|ZP|ZU|Za|YR|Wf,fA=s1|ZS|ZU|Y8|Wo;_BF(11)_P5(0x87376367,0x84846c77,0x11b14f10,0xd3f25b2f,0x42a656df)K1(A,0x55555555)}}}}if(!B){{u32 s0=qU|rQ|c|Zu|WQ,s1=rD|Zu|Wp|JE,s2=rQ|RK|Zu|Y1|Wd,s3=rP|a|ZO|Zs|Wl;_BK(4)f0=s0|Z6|ZK|Zc|YV|JD,f1=s0|Z4|Zb|YM|YY|JG,f2=s1|UD|Z1|ZT|Zc|YC,f3=s1|qA|VD|ZS|Zb|YG,f4=s3|uM|QL|Z6|Za|Zq|JX,f5=s3|vM|PL|Z4|ZY|ZZ|Jh,f6=s2|ZN|Zl|YA|JF|Ja;_BF(7)_P3(0xda5454a9,0xd89470df,0xc71489e)K1(6,0xb9446bf9)}}}}if(!I){{u32 s0=rO|m|N|ZX|Ze|Zm,s1=vS|y|A|E|ZO|Zw;_BK(2)f0=s0|QN|VO|Zn|Yd|JW,f1=s0|PN|UO|ZP|YS|Jp,f2=s1|ZS|Y8|YP|Wn;_BF(3)_P1(0x8cc74518)K1(2,0x8f524e9a)}}}}if(!S){{u32 s0=m|ZM|Zf|Zu,s1=y|VS|c|ZO|Zm;_BK(2)f0=s0|Z2|ZD|Za|Zq|Yu,f1=s0|Z3|ZE|ZY|ZZ|Yp,f2=s1|ZK|Za|YV|WK,f3=s1|ZZ|YM|YY|WF;_BF(4)_P2(0xc2105b59,0x534f66)}}}}if(C){{u32 s0=rQ|a|ZX|Ze|Zs;_BK(1)f0=s0|Z6|ZZ|Zo|Wk|JD,f1=s0|Z4|ZW|Za|Wf|JG;_BF(2)_P1(0x2256696)}}}}}if(!D){if(!C){{u32 s0=pU|qG|PH|rI|WQ,s1=rP|c|ZO|Zw|Jr,s2=F|QU|rD|Zm|WH,s3=F|rP|RK|ZG|Zw|Y1,s4=rQ|a|ZG|Zm|WE;_BK(5)f0=s0|ZK|ZS|YC|Wb,f1=s0|ZT|YG|YM|J6,f2=s1|Z4|ZP|Za|JA|JB,f3=s1|Z6|ZZ|Y8|Wq|J8,f4=s2|QA|VD|ZT|Za|WB,f5=s2|PA|UD|A|ZS|ZZ|WA,f6=s4|Z4|Zc|Zo|Wf|Ja,f7=s4|Z6|ZW|Zb|Wk|Jk,f8=s3|ZJ|Zn|YD|We|JX;_BF(9)_P4(0x111d5463,0x47fa682b,0xc2fb5487,0x91df741c)K1(8,0x24ea577b)}}}}if(!B){{u32 s0=qU|M|RK|Zw|Wd,s1=F|pU|rO|c|ZG|Zs,s2=t|y|QB|VC|Zm,s3=F|rO|RK|ZO|Zs|Y5,s4=L|a|Zw|Y1|WQ;_BK(5)f0=s0|pI|QK|Z7|ZQ|ZY|YN,f1=s0|qI|PK|Z5|ZU|YK|Yw,f2=s1|ZI|ZY|ZZ|YR|YY,f3=s1|ZR|Za|YV|Yc|Yw,f4=s2|ZT|ZW|Zb|YG,f5=s2|ZS|Zc|YB|YC,f6=s3|ZQ|Zq|YE|Wx|Jm,f7=s4|QL|b|ZI|ZS|Zb|Zq;_BF(8)_P3(0x5a3a6fa5,0x92d766a,0x9eeb482f)K1(6,0x6a3d493a)K1(7,0x392a50f5)}}}}if(!I){{u32 s0=vS|UU|a|ZO|Zu,s1=VC|c|Zg|Zu|Zx,s2=QB|VC|RK|Ze|Zs,s3=rP|m|E|ZX|Zd|Zw,s4=uS|QU|A|d|ZO|Zm;_BK(5)f0=s0|Za|Zo|YH|Wf,f1=s0|ZW|ZZ|YJ|Wk,f2=s1|qD|Zc|Zz|YY|Yx,f3=s1|pD|QA|Zb|YV|Yz,f4=s2|Zq|Y9|W7|JF,f5=s2|ZY|YA|Yh|Wx,f6=s3|QQ|UP|Zo|Yp|WO,f7=s3|PQ|VP|ZW|Yu|WN,f8=s4|Z3|YB|Wa|J5;_BF(9)_P4(0x4bd86fd3,0x1a3c6b3e,0x8f094859,0x5fbe67db)K1(8,0x5c2b6c59)}}}}if(!S){{u32 s0=rD|RK|Zd|Zs|WH,s1=rD|c|Zf|Zu|JC,s2=PG|UH|m|ZO|Zd,s3=rO|m|E|ZM|Zg|Zs,s4=uS|y|A|N|ZG|Zu;_BK(5)f0=s0|VD|Y0|Y9|Yy|Wj,f1=s0|PA|UD|YA|W0|We,f2=s1|UD|Z0|ZZ|YY|W1,f3=s1|pA|VD|Za|YT|YV,f4=s2|Z3|Zo|Yu|Jp,f5=s2|Z2|ZW|Yp|JW,f6=s3|PN|UO|Zl|YW|JV,f7=s3|QN|VO|ZK|YP|JU,f8=s4|ZE|ZT|Zc|YM|YS;_BF(9)_P4(0xd31954f1,0x462c7796,0x543a6c5d,0x1169799a)K1(8,0x12fc7218)}}}}if(C){{u32 s0=qU|vS|A|ZX|Zm,s1=qC|UB|RA|Zg|Zw,s2=L|RK|ZM|Ze|Zm,s3=rO|a|ZX|Zd|Zu;_BK(4)f0=s1|qD|ZS|Zc|Y0|YG,f1=s1|pD|PA|ZT|Zb|YC,f2=s2|pI|T|Z7|ZQ|Zn|JF,f3=s2|qI|b|Z5|ZP|ZU|Wx,f4=s3|ZI|Zc|Zn|YR|Wf,f5=s3|ZP|ZR|Zb|Yc|Wk,f6=s0|ZR|ZT|Y8|JK;_BF(7)_P3(0x177e7efd,0x824b5d9a,0xd15c4455)K1(6,0xc6af47df)}}}}else if(B){{u32 s0=rD|Zf|Zw|WY,s1=rP|a|ZM|Zg|Zm;_BK(2)f0=s0|UD|Z1|ZS|ZZ|WB,f1=s0|qA|VD|ZT|Za|WA,f2=s1|vM|PL|Z4|Zb|Zq|JB,f3=s1|uM|QL|Z6|ZY|Zc|J8;_BF(4)_P2(0x4b6e6255,0x9f8b5a14)}}}}else if(S){{u32 s0=y|c|Zs|JY,s1=m|ZO|Zw|JE;_BK(2)f0=s0|ZK|Zb|YH|YY,f1=s0|Zc|YJ|YM|YV,f2=s1|Z8|Zq|Yp|JV,f3=s1|Z9|ZY|Yu|JU;_BF(4)_P2(0x93a95dec,0x51ea49d3)}}}}}if(!uJ){{u32 s0=O|ZO|Zs|YF,s1=pU|rN|ZG|WC|Jj,s2=L|E|ZM|WU|Jj,s3=uH|I|QG|US|ZM|Y1,s4=pG|QH|X|a|ZG|Yf,s5=C|y|M|WQ|Jg,s6=qG|PH|L|d|ZO|WI,s7=pG|QH|L|N|ZG|YL,s8=qG|QH|UR|Y1|JY,s9=B|QU|X|O|Zm|Wd,sA=rO|O|N|ZG|Zw|Yf;_BK(11)f0=s0|ZC|Zq|WF|JP,f1=s0|ZF|ZY|WK|JN,f2=s1|pO|UN|ZP|ZQ|Jc,f3=s1|ZU|Y8|Jd|Ji,f4=s2|T|ZA|Zo|Yl|Yt,f5=s2|b|ZB|ZW|Yj|Yo,f6=s4|QL|k|Zk|Zl|W0,f7=s4|PL|j|ZK|Zh|Yy,f8=s5|i|ZP|ZU|YK|Yo,f9=s5|x|ZQ|Y8|YN|Yt,fA=s6|h|b|Z9|ZF|Zl|Wu,fB=s6|e|T|Z8|ZC|ZK|Wa,fC=s7|T|ZA|Zo|Yo|Yv,fD=s7|b|ZB|ZW|Yq|Yt,fE=s9|PI|k|Z7|ZW|YG,fF=s9|QI|j|Z5|YB|YC,fG=sA|ZB|Zn|YR|Yv|JN,fH=sA|ZA|ZP|Yc|Yq|JP,fI=s3|Zq|Yx|W2,fJ=s8|Zo|WF|J3;_BF(20)_P9(0xcf89487d,0x8aae7043,0x92ea7fb3,0x84ae73bb,0x954c73cd,0xd7b96a74,0x996e7435,0xde6b480b,0x815e563c)K1(I,0x3a1f5b5a)K1(J,0x3fcf7ed4)}}}}if(!vJ){if(!C){{u32 s0=F|y|M|ZX|Jj;_BK(1)f0=s0|i|ZK|ZQ|Yo|Wt,f1=s0|x|ZU|YM|Yt|J7;_BF(2)_P1(0x36644c9)}}}}if(!B){{u32 s0=pU|t|rN|ZX|Jg;_BK(1)f0=s0|pO|UN|ZK|ZU|Je,f1=s0|ZQ|YM|Jf|Ji;_BF(2)_P1(0x1c844747)}}}}if(!I){{u32 s0=QG|UH|O|ZM|Zd,s1=vH|PG|L|N|ZX|Ze,s2=qG|PH|VS|ZO|Y1,s3=rO|O|E|ZO|Zg|Zu;_BK(4)f0=s0|ZA|Zo|YT|JP,f1=s0|ZB|ZW|W1|JN,f2=s1|T|ZC|Zq|Yo|Yq,f3=s1|b|ZF|ZY|Yt|Yv,f4=s3|ZF|Zl|Yc|Yj|JZ,f5=s3|ZC|ZK|YR|Yl|JQ,f6=s2|Zo|YJ|WW;_BF(7)_P3(0x59a37f79,0xf444331,0x1cf06abe)K1(6,0xac356c5e)}}}}if(!S){{u32 s0=vH|PG|X|a|ZX|Zg,s1=uH|QG|L|d|ZM|Zf,s2=L|E|ZO|Ze|Jg,s3=rP|O|E|ZG|Zd|Zm;_BK(4)f0=s0|PL|k|Zk|Zn|Yg,f1=s0|QL|j|ZP|Zh|W6,f2=s1|h|b|Z8|ZB|Zn|Wu,f3=s1|e|T|Z9|ZA|ZP|Wa,f4=s2|T|ZC|Zq|Yj|Yt,f5=s2|b|ZF|ZY|Yl|Yo,f6=s3|PQ|UP|Z6|ZA|Zo|JQ,f7=s3|QQ|VP|Z4|ZB|ZW|JZ;_BF(8)_P4(0x128444bf,0x41935d70,0x4c048b7,0x522774ff)}}}}if(I){{u32 s0=F|vH|QG|ZO|Y1,s1=O|ZM|Zm|JE;_BK(2)f0=s1|ZF|Zq|YJ|JZ,f1=s1|ZC|ZY|YH|JQ,f2=s0|Zq|YT|WM;_BF(3)_P1(0x5c735af7)K1(2,0xa9e549d0)}}}}}if(G){{u32 s0=qU|I|US|ZG|Zu,s1=X|E|ZO|Zs|WU,s2=rN|ZM|Zs|Y5|WC,s3=y|rQ|ZO|Zm|YX;_BK(4)f0=s0|ZA|ZK|YE|Yz,f1=s0|ZB|YD|YM|Yx,f2=s1|pI|k|Z7|ZH|Zn|YP,f3=s1|qI|j|Z5|ZL|ZP|YW,f4=s3|Z4|ZA|ZK|Y9|Jk,f5=s3|Z6|ZB|YA|YM|Ja,f6=s2|ZB|ZU|Zo|YE|Ji;_BF(7)_P3(0x5da4556e,0x96414ed7,0x87a34ea1)K1(6,0xed157e77)}}}}else if(D){{u32 s0=UR|ZX|Zw|Jr,s1=X|d|ZO|Zu|WD,s2=X|N|ZG|Zm|WS,s3=M|c|ZG|Zm|WU,s4=C|QU|rO|Zw|Wd,s5=B|y|rP|Zs|WQ;_BK(6)f0=s0|ZB|ZK|YA|W1,f1=s0|ZA|Y9|YM|YT,f2=s1|pI|j|Z3|ZL|Zo|Yi,f3=s1|qI|k|Z2|ZH|ZW|Yk,f4=s2|qI|k|Z5|ZE|Zl|YS,f5=s2|pI|j|Z7|ZD|ZK|Yd,f6=s3|qI|i|PM|UL|Zo|W1,f7=s3|pI|x|QM|VL|ZW|YT,f8=s4|ZB|ZU|ZY|YD|Yc,f9=s4|ZA|ZQ|YE|YR|Yw,fA=s5|Z6|ZC|ZP|YE|Jh,fB=s5|Z4|ZF|Y8|YD|JX;_BF(12)_P6(0xce5e47e4,0x45386c14,0xbef7255,0x162f75db,0x54da6c62,0x1a0d7223)}}}}else if(uJ){{u32 s0=C|ZM|WE|Jj,s1=pG|PR|QH|ZM|Zg,s2=O|ZO|Zu|Y5|YX;_BK(3)f0=s0|n|Zo|Ye|WA,f1=s0|pK|ZW|W3|WB,f2=s1|ZI|Zq|Yt|Jq,f3=s1|n|ZL|ZR|ZY|Yo,f4=s2|pK|QI|ZT|Zo|YC;_BF(5)_P2(0x151a7e74,0x10ca5bfa)K1(4,0xe08c6d53)}}}}else if(vJ){{u32 s0=vH|PG|PR|ZO|Ze,s1=C|ZO|Wl|Jg;_BK(2)f0=s0|pK|Zo|YG|Yt,f1=s0|n|ZW|YC|Yo,f2=s1|n|ZL|ZQ|Zq|Ye,f3=s1|ZU|ZY|W3|Jq;_BF(4)_P2(0x86e06cfe,0x83304970)}}}}}if(!qF){if(!G){if(!C){{u32 s0=UC|Zu|Zx|Jr,s1=t|PB|VC|Zs|Y1,s2=F|QU|rO|RK|ZX|Zm,s3=y|L|a|Zu|JY,s4=rN|a|ZO|Zm|JE;_BK(5)f0=s0|qD|QA|Z7|ZZ|WB,f1=s0|pD|PA|A|Z5|Za|WA,f2=s2|ZI|ZP|YE|Yc|Wj,f3=s2|ZR|Y8|YD|YR|We,f4=s3|PL|b|Z5|ZP|ZQ|Zb,f5=s3|QL|T|Z7|ZU|Zc|Y8,f6=s4|ZI|Zb|Zo|YZ|Wf,f7=s4|ZR|ZW|Zc|YO|Wk,f8=s1|Z7|ZU|Zl|WN;_BF(9)_P4(0xc264feb2,0xc097e390,0x9380fa5f,0x51c3ee60)K1(8,0x3441e285)}}}}if(!B){{u32 s0=pU|t|rD|Zu|WT,s1=F|rD|Zs|Y5|WR,s2=F|y|rP|RK|ZM|Zu;_BK(3)f0=s0|pA|UD|Z7|Zc|YG,f1=s0|qA|VD|A|Z5|Zb|YC,f2=s2|Z6|ZY|YD|JB|JF,f3=s2|Z4|YE|Yw|Wx|J8,f4=s1|UD|Z7|ZI|Y0|Wn;_BF(5)_P2(0x9e74e21a,0x8e40fdd1)K1(4,0x6851fe2d)}}}}if(!I){{u32 s0=N|ZM|Zg|Zw,s1=rD|a|Zf|Zm|WY,s2=qG|PH|rI|c|ZX|Zf;_BK(3)f0=s0|Z5|Zo|Yq|J5,f1=s0|Z7|ZW|Yv|Wo,f2=s1|VD|Z0|ZZ|Yy|Wf,f3=s1|pA|UD|Za|W0|Wk,f4=s2|Zq|YV|WG|WZ,f5=s2|ZY|YY|WL|Wc;_BF(6)_P3(0x9fa2fda7,0x4b47c5e6,0xc945c1ef)}}}}if(!S){{u32 s0=d|ZX|Zd|Zs,s1=qU|vS|A|a|ZX|Zw,s2=qC|UB|RA|a|Zg|Zm,s3=PG|UH|E|ZG|Zg,s4=M|RK|c|ZM|Ze|Zw;_BK(5)f0=s0|Z8|ZE|Zc|Zl|Yi,f1=s0|Z9|ZD|ZK|Zb|Yk,f2=s2|pD|Zc|Zz|W7|Wf,f3=s2|qD|QA|Zb|Yh|Wk,f4=s3|Z7|Zo|Yj|JK,f5=s3|Z5|ZW|Yl|Wn,f6=s4|pI|PK|QM|UL|Zl|Yx,f7=s4|qI|PM|QK|VL|ZK|Yz,f8=s1|vM|PL|ZZ|YM|WL;_BF(9)_P4(0xd175e3e6,0x1757d94e,0x9426f621,0x8262fa29)K1(8,0xc686e06c)}}}}if(B){{u32 s0=vS|UU|ZO|Zs;_BK(1)f0=s0|Z5|Za|Zq|WB,f1=s0|Z7|ZY|ZZ|WA;_BF(2)_P1(0x4bf1c860)}}}}else if(I){{u32 s0=qU|RK|Zm|Wd,s1=c|Zm|Y1|WQ;_BK(2)f0=s0|ZW|Y9|Yx|Wj,f1=s0|YA|YB|Yz|We,f2=s1|Zb|Zo|WG|Wq;_BF(3)_P1(0x5a13c816)K1(2,0x3903f746)}}}}else if(S){{u32 s0=E|ZG|Zw|WE;_BK(1)f0=s0|Z5|ZE|Zc|Zq|YW,f1=s0|Z7|ZD|ZY|Zb|YP;_BF(2)_P1(0x91f6d3af)}}}}}if(!D){if(!C){{u32 s0=t|y|rQ|RK|ZX|Zw;_BK(1)f0=s0|Z4|ZW|YA|We|JD,f1=s0|Z6|Y9|YB|Wj|JG;_BF(2)_P1(0x13eec153)}}}}if(!B){{u32 s0=pU|rN|c|Zu|Wd,s1=QS|UU|ZM|Zm,s2=rN|RK|Zu|Y5|WQ;_BK(3)f0=s0|ZK|ZQ|Zb|YO|YV,f1=s0|ZU|Zc|YM|YY|YZ,f2=s1|Z7|Zb|Zq|YC,f3=s1|Z5|ZY|Zc|YG,f4=s2|ZI|Zl|YD|Wj|Ji;_BF(5)_P2(0x1a48ced5,0xd80bdaea)K1(4,0x7958f185)}}}}if(!I){{u32 s0=qU|VS|RK|ZM|Zs,s1=PG|VH|N|ZO|Ze,s2=uH|QG|rI|c|ZG|Zd,s3=VS|c|ZX|Zs|Y1,s4=vS|QU|A|m|ZG|Zw,s5=rP|d|E|ZM|Zf|Zm;_BK(6)f0=s0|ZW|YD|YT|We,f1=s0|YB|YE|W1|Wj,f2=s1|Z5|ZD|Zb|Zq|Yv,f3=s1|Z7|ZE|ZY|Zc|Yq,f4=s2|Zo|W7|WZ|JA,f5=s2|ZW|Yh|Wc|Wq,f6=s5|QQ|VP|Zn|Yk|Wn,f7=s5|PQ|UP|ZP|Yi|JK,f8=s3|Za|Zo|Yg|JA,f9=s4|Z9|Y8|Wg|JW;_BF(10)_P4(0xc9e9da9c,0x988caa3,0x5f6ff6eb,0x4cdbdf64)K1(8,0xaaf9e5cc)K1(9,0x4f4ed4e6)}}}}if(!S){{u32 s0=E|ZX|Ze|Zu,s1=QG|UH|d|ZG|Zf;_BK(2)f0=s0|Z7|ZD|ZZ|Zq|Yl,f1=s0|Z5|ZE|ZY|Za|Yj,f2=s1|Z9|Zn|Yi|Wo,f3=s1|Z8|ZP|Yk|J5;_BF(4)_P2(0x20cc125,0x475fd4e2)}}}}if(C){{u32 s0=rN|a|ZM|Zf|Zs;_BK(1)f0=s0|ZQ|Za|Zo|YO|Wk,f1=s0|ZU|ZW|ZZ|YZ|Wf;_BF(2)_P1(0xc239fcea)}}}}else if(I){{u32 s0=N|ZO|Zu|Wl;_BK(1)f0=s0|Z7|Zo|Yd|Wn,f1=s0|Z5|ZW|YS|JK;_BF(2)_P1(0xc58ef2d)}}}}else if(S){{u32 s0=d|ZG|Zm|JO;_BK(1)f0=s0|Z2|ZD|ZZ|Zl|Yk,f1=s0|Z3|ZE|ZK|Za|Yi;_BF(2)_P1(0x428ff16c)}}}}}if(!uJ){if(!C){{u32 s0=qU|vH|PG|rP|WQ,s1=qG|PH|X|ZX|WE;_BK(2)f0=s0|ZK|ZN|W2|JB,f1=s0|ZJ|YM|W8|J8,f2=s1|j|Zn|YG|Yo,f3=s1|k|ZP|YC|Yt;_BF(4)_P2(0xd71cd6bd,0x177dc682)}}}}if(!B){{u32 s0=pU|uH|QG|rO|Wd,s1=qU|rQ|JY|Jg,s2=F|vH|PG|M|ZO|Y1,s3=M|O|ZM|Zw|JE;_BK(4)f0=s0|uN|UO|ZI|ZW|W9,f1=s0|ZR|YB|WW|Jm,f2=s1|ZJ|ZK|WV|JG,f3=s1|ZN|YM|WM|JD,f4=s3|x|PI|Z7|ZU|Zo|YK,f5=s3|i|QI|Z5|ZQ|ZW|YN,f6=s2|i|ZI|Zo|YK|Yb;_BF(7)_P3(0x99cbc8fc,0xdc98dd3b,0x5c5afd44)K1(6,0xa9ccee63)}}}}if(!I){{u32 s0=UC|Ze|Zy|Jj,s1=rN|O|d|ZG|Zd|Zu;_BK(2)f0=s0|pD|Y0|Yg|Jd,f1=s0|qD|PA|W6|Jc,f2=s1|PO|UN|Z3|ZA|Zl|JN,f3=s1|QO|VN|Z2|ZB|ZK|JP;_BF(4)_P2(0x8adad5a8,0xdcecf0c2)}}}}if(!S){{u32 s0=rD|Zd|Wh|Jj,s1=L|m|ZG|Zf|Jg,s2=qG|y|QH|VS|ZX,s3=rN|O|N|ZO|Zg|Zm;_BK(4)f0=s0|VD|Z1|W9|WL,f1=s0|qA|UD|WG|WW,f2=s1|e|T|Z3|ZB|Zq|J1,f3=s1|h|b|Z2|ZA|ZY|Wg,f4=s2|ZK|W2|WL,f5=s2|YM|W8|WG,f6=s3|ZF|Zo|YO|YS|JP,f7=s3|ZC|ZW|YZ|Yd|JN;_BF(8)_P4(0xd6cac900,0xc4dcd2cb,0x69fc6f4,0x923bee83)}}}}if(C){{u32 s0=vH|QG|X|ZX|Zg;_BK(1)f0=s0|k|ZL|ZQ|Zl|W3,f1=s0|j|ZH|ZK|ZU|Ye;_BF(2)_P1(0x12ade30c)}}}}else if(S){{u32 s0=F|uH|y|QG|ZX;_BK(1)f0=s0|ZP|Yy|J3,f1=s0|Y8|W0|J4;_BF(2)_P1(0x34fe37a)}}}}}if(!vJ){if(!C){{u32 s0=pG|QH|rP|ZX|Jr,s1=pU|L|O|Zs|JY,s2=uH|QG|X|ZG|Wl,s3=t|X|O|ZX|Zs|Y5;_BK(4)f0=s0|ZN|ZP|WW|J8,f1=s0|ZJ|Y8|W9|JB,f2=s1|PI|T|Z5|ZB|ZK|ZR,f3=s1|QI|b|Z7|ZA|ZI|YM,f4=s2|j|ZH|ZI|Zl|Yo,f5=s2|k|ZK|ZL|ZR|Yt,f6=s3|PI|k|ZH|ZT|ZU|Zl;_BF(7)_P3(0x4136e1b9,0x17d1ddf1,0x8157f186)K1(6,0x74c1e2a1)}}}}if(!B){{u32 s0=rQ|ZO|Jj|Jr,s1=F|pU|qG|PH|rO|ZM,s2=pG|QH|M|Y1|JY;_BK(3)f0=s0|ZJ|ZP|J4|JD,f1=s0|ZN|Y8|J3|JG,f2=s1|uN|UO|ZR|ZY|W8,f3=s1|ZI|Yw|W2|Jm,f4=s2|i|ZR|Zq|Yb|Wt;_BF(5)_P2(0x4ab2ea3f,0xfe1fff8)K1(4,0x3fe6d967)}}}}if(!I){{u32 s0=VC|Zg|Zy|Jg,s1=rN|O|E|ZG|Ze|Zs;_BK(2)f0=s0|qD|Zz|W0|Jf,f1=s0|pD|QA|Yy|Je,f2=s1|ZB|Zq|YP|YZ|JQ,f3=s1|ZA|ZY|YO|YW|JZ;_BF(4)_P2(0x1cf0e2ac,0xf95d201)}}}}if(!S){{u32 s0=rD|Zf|Wv|Jg,s1=L|m|ZX|Zd|Jj,s2=vH|y|QG|US|ZG,s3=vS|QU|A|O|ZX|Zm;_BK(4)f0=s0|UD|Z0|Yh|W8,f1=s0|pA|VD|W2|W7,f2=s1|e|T|Z2|ZF|Zo|J1,f3=s1|h|b|Z3|ZC|ZW|Wg,f4=s2|ZP|Yh|WW,f5=s2|Y8|W7|W9,f6=s3|ZB|Y8|Yg|JN;_BF(7)_P3(0x40e0fe04,0x52f6e5cf,0x90b5f1f0)K1(6,0x42d7c7c2)}}}}if(C){{u32 s0=qG|QH|X|ZG|Ze;_BK(1)f0=s0|k|Zn|W3|WA,f1=s0|j|ZP|Ye|WB;_BF(2)_P1(0x8487d408)}}}}else if(B){{u32 s0=M|O|ZO|Zf|Zu;_BK(1)f0=s0|i|PI|Z5|ZR|Zo|YN,f1=s0|x|QI|Z7|ZI|ZW|YK;_BF(2)_P1(0xcfa0efce)}}}}else if(S){{u32 s0=qG|PH|y|WQ;_BK(1)f0=s0|ZK|W6|WM,f1=s0|YM|Yg|WV;_BF(2)_P1(0x9565d47e)}}}}}if(G){{u32 s0=qU|M|ZX|Zm|WC,s1=rD|Zu|WD|WR,s2=PB|VC|Zu|YL,s3=PR|L|ZG|Zg|Zw,s4=B|t|rO|ZX|Zu|Y5,s5=C|rP|Zm|Y1|JY;_BK(6)f0=s0|qI|x|ZP|Wt|Jo,f1=s0|pI|i|Y8|J7|Jb,f2=s1|VD|ZB|Zz|YA|W7,f3=s1|QA|UD|ZA|Y9|Yh,f4=s2|ZC|Zn|YA|Yy,f5=s2|ZF|ZP|Y9|W0,f6=s3|qI|b|ZC|Zq|Jo,f7=s3|pI|T|ZF|ZY|Jb,f8=s4|ZF|ZR|Zn|YD|Jm,f9=s5|ZA|ZJ|Zq|YE|J8;_BF(10)_P4(0xce77e057,0x4754db03,0x1b44c7ab,0x1606d268)K1(8,0xfe70c6c8)K1(9,0xb0a7d889)}}}}else if(D){{u32 s0=X|m|ZG|Zs|WI,s1=C|L|ZX|Zu|Wl,s2=QU|rN|ZG|Zm|YX,s3=rQ|ZX|Zs|Y1|WC;_BK(4)f0=s0|qI|j|Z9|ZH|Zn|Yu,f1=s0|pI|k|Z8|ZL|ZP|Yp,f2=s1|qI|T|Z5|ZF|ZU|Zq,f3=s1|pI|b|Z7|ZC|ZQ|ZY,f4=s2|ZF|ZK|ZR|YE|YZ,f5=s2|ZC|ZI|YD|YM|YO,f6=s3|ZC|ZN|Zo|Y9|JG;_BF(7)_P3(0x565dd4ab,0x85fcc0e2,0x47bfd4dd)K1(6,0x2d09e40b)}}}}else if(uJ){{u32 s0=vH|QG|a|ZO|Yf;_BK(1)f0=s0|pK|PL|Zh|Zq|WL,f1=s0|n|QL|ZY|Zk|WG;_BF(2)_P1(0x86c9cb4d)}}}}else if(vJ){{u32 s0=qG|QH|a|ZM|WU,s1=O|RK|ZX|Zu|YI,s2=QU|O|ZX|Zw|WC;_BK(3)f0=s0|pK|QL|Zh|Zo|Yh,f1=s0|n|PL|ZW|Zk|W7,f2=s1|Zn|YH|JF|JN,f3=s1|ZP|YJ|Wx|JP,f4=s2|pK|QI|Z7|ZK|ZL|ZQ,f5=s2|n|PI|Z5|ZH|ZU|YM;_BF(6)_P3(0x10e3fc49,0x5bc4c78f,0x4a26c7f9)}}}}}if(pF){if(!G){{u32 s0=qU|rI|ZM|Zv|WC,s1=pH|UG|m|ZX|WS;_BK(2)f0=s0|Z7|ZL|ZP|ZU|J6,f1=s0|Z5|ZH|ZQ|Y8|Wb,f2=s1|Z8|ZD|ZZ|Zq|Wg,f3=s1|Z9|ZE|ZY|Za|J1;_BF(4)_P2(0xcc2278e5,0x890540db)}}}}if(!D){{u32 s0=uG|UH|m|ZG|YL;_BK(1)f0=s0|Z9|Zo|Wg|JK,f1=s0|Z8|ZW|Wn|J1;_BF(2)_P1(0x1f2f77df)}}}}if(!uJ){{u32 s0=qU|rN|ZO|Zp|YX,s1=pH|VG|O|ZG|Yf,s2=L|E|ZX|Zp|YI,s3=S|US|ZX|Zv|Y5;_BK(4)f0=s0|ZI|ZP|YZ|J4,f1=s0|ZR|Y8|YO|J3,f2=s1|ZB|Zq|W0|JQ,f3=s1|ZA|ZY|Yy|JZ,f4=s2|T|ZF|Zo|YW|Yb,f5=s2|b|ZC|ZW|YP|W5,f6=s3|Zq|WG|JL;_BF(7)_P3(0xc1bb6bc1,0x849c53ff,0xd9ff6431)K1(6,0x710a40d8)}}}}if(!vJ){{u32 s0=vG|UH|O|ZX|WU,s1=X|a|ZM|Zt|YI,s2=QU|M|ZM|Zp|WC,s3=L|d|ZX|Zv|WS,s4=L|N|ZM|Zt|WD,s5=F|VR|ZG|Zr|Y5;_BK(6)f0=s0|ZF|Zo|Yg|JQ,f1=s0|ZC|ZW|W6|JZ,f2=s1|PL|j|Zj|Zn|YT,f3=s1|QL|k|ZP|Zi|W1,f4=s2|x|ZI|ZK|W5|Wt,f5=s2|i|ZR|YM|Yb|J7,f6=s3|e|b|Z2|ZC|Zn|Yk,f7=s3|h|T|Z3|ZF|ZP|Yi,f8=s4|T|ZB|Zq|Yd|W5,f9=s4|b|ZA|ZY|YS|Yb,fA=s5|Zq|Yg|Jf;_BF(11)_P5(0x12b664fb,0x59915f3d,0x48735f4b,0xa8646f2,0x445158b3)K1(A,0xe2f05252)}}}}if(uJ){{u32 s0=B|ZX|Zp|JE;_BK(1)f0=s0|pK|ZD|ZR|Zo|Yn,f1=s0|n|ZE|ZI|ZW|Ys;_BF(2)_P1(0x5e0f65f6)}}}}else if(vJ){{u32 s0=QR|ZG|Zf|Zt;_BK(1)f0=s0|n|ZE|ZU|Zo|Yb,f1=s0|pK|ZD|ZQ|ZW|W5;_BF(2)_P1(0xcdf5777c)}}}}}else if(qF){if(!G){{u32 s0=pH|VG|d|ZM|YL,s1=N|ZX|WI|Js,s2=uG|UH|E|ZO|YI;_BK(3)f0=s0|Z2|Zl|Wa|JV,f1=s0|Z3|ZK|Wu|JU,f2=s1|ZT|Zo|Yd|WO,f3=s1|ZS|ZW|YS|WN,f4=s2|ZS|Zo|YP|Jp,f5=s2|ZT|ZW|YW|JW;_BF(6)_P3(0x9a60f864,0xd4b7e625,0xdf33eda3)}}}}if(!D){{u32 s0=pH|UG|E|ZM|YF,s1=vG|UH|d|ZO|WS,s2=uG|VH|N|ZG|WD,s3=rI|c|ZO|Zv|WU;_BK(4)f0=s0|ZD|ZS|Za|Zq|YW,f1=s0|ZE|ZT|ZY|ZZ|YP,f2=s1|Z3|Zn|WN|Wa,f3=s1|Z2|ZP|WO|Wu,f4=s2|ZT|Zq|YS|JU,f5=s2|ZS|ZY|Yd|JV,f6=s3|Zo|YJ|Wc|JA,f7=s3|ZW|YH|WZ|Wq;_BF(8)_P4(0x4919daa7,0xc4acf60,0x429dd121,0x147aed69)}}}}if(!uJ){{u32 s0=C|qU|rO|Zv|WQ,s1=pU|B|rP|Zt|Wd,s2=VC|Zp|Zx|WD,s3=rD|Zp|YL|JC,s4=QR|X|ZM|Zd|Zr,s5=M|ZG|Zt|Y5|YX,s6=F|QU|UR|ZM|Zv;_BK(7)f0=s0|ZQ|ZW|Yc|JI,f1=s0|ZU|YB|YR|Wm,f2=s1|Z6|ZK|JL|JX,f3=s1|Z4|YM|JJ|Jh,f4=s2|pD|Y0|YT|J3,f5=s2|qD|PA|W1|J4,f6=s3|VD|Z1|Yz|JI,f7=s3|qA|UD|Yx|Wm,f8=s4|j|ZI|ZL|Zl|Ys,f9=s4|k|ZH|ZK|ZR|Yn,fA=s6|ZP|WK|Jd,fB=s6|Y8|WF|Jc,fC=s5|x|ZQ|Zo|YK|Yt;_BF(13)_P6(0xd2ded37e,0x9c09cd3f,0xc1cfce2a,0x9ddfd282,0x59b8f88e,0x485af8f8)K1(C,0xe2d9f5e1)}}}}if(!vJ){{u32 s0=pU|rQ|ZG|Zp|YX,s1=B|X|ZO|Zv|JO,s2=L|m|ZM|Zp|YL,s3=I|QU|US|ZO|Zr;_BK(4)f0=s0|Z4|ZP|Ja|Jc,f1=s0|Z6|Y8|Jd|Jk,f2=s1|k|ZH|ZQ|Zl|W5,f3=s1|j|ZK|ZL|ZU|Yb,f4=s2|h|T|Z8|ZA|Zo|Yp,f5=s2|e|b|Z9|ZB|ZW|Yu,f6=s3|ZP|YH|Wm,f7=s3|Y8|YJ|JI;_BF(8)_P4(0x1a7f1bd,0xca42ea04,0x19e3fe4d,0xdba0ea72)}}}}if(uJ){{u32 s0=a|ZG|Zr|YF;_BK(1)f0=s0|n|PL|Zi|Zq|Yz,f1=s0|pK|QL|ZY|Zj|Yx;_BF(2)_P1(0xcddcd0cf)}}}}}}if(!uE){if(!uF){if(!G){{u32 s0=uG|VH|m|YI|WR,s1=pH|QR|UG|Zg|Wh,s2=B|uG|VH|WE|Wh,s3=c|WU|J9|Js,s4=rI|E|Zr|YF|WP,s5=qH|VG|RK|YI|JH,s6=pH|QU|VG|WC|JH;_BK(7)f0=s0|Z9|J1|JU|Jl,f1=s0|Z8|Wg|Ww|JV,f2=s1|Z5|ZU|Y7|Wn,f3=s1|Z7|ZQ|Y4|JK,f4=s2|Z7|Zb|YC|YQ,f5=s2|Z5|Zc|Y6|YG,f6=s3|Za|Yh|Yr|Wq,f7=s3|ZZ|Y3|W7|JA,f8=s4|Z5|ZE|Yj|Ym|Wc,f9=s4|Z7|ZD|Y2|Yl|WZ,fA=s5|YE|YT|Wx|JR,fB=s5|YD|W1|WX|JF,fC=s6|Z7|ZI|Wo|Ws,fD=s6|A|Z5|ZR|WX|J5;_BF(14)_P7(0xde95dfe6,0x9dd1cd46,0x9801e8c8,0x9093d885,0xcdf0ef4b,0x59b6e74a,0x4854e73c)}}}}if(!D){{u32 s0=pU|rI|Zr|WC|WH,s1=m|YF|W4|Js,s2=B|Wl|Wv|Js,s3=uG|QR|UH|Ze|Wv,s4=B|t|rI|Zt|Y5|Wh,s5=uG|VH|c|Yf|WP,s6=rI|d|Zt|YL|WP,s7=rI|N|Zv|WI|Wp,s8=vG|VH|RK|YF|JS,s9=B|vG|QU|UH|RD|WQ,sA=rI|a|Zp|Yf|JT;_BK(11)f0=s0|Z5|WA|Wc|Wz,f1=s0|A|Z7|Ya|WB|WZ,f2=s1|Z8|WO|J1|JM,f3=s1|Z9|WN|Wg|Wi,f4=s2|Y7|J5|Jo,f5=s2|Y4|Wo|Jb,f6=s3|Z5|Za|YQ|WB,f7=s3|Z7|ZZ|Y6|WA,f8=s5|Za|YY|Ym|WL,f9=s5|ZZ|Y2|YV|WG,fA=s6|Z9|ZD|Y7|Yk|J6,fB=s6|Z8|ZE|Y4|Yi|Wb,fC=s7|Z7|ZH|Yr|Yv|Wb,fD=s7|Z5|ZL|Y3|Yq|J6,fE=s8|YE|WF|Wj|Jn,fF=s8|YD|WK|We|Ws,fG=s9|Z7|Zc|YG|WX,fH=s9|A|Z5|Zb|YC|Ws,fI=sA|QD|Z1|W0|Wc|Wk,fJ=sA|Yy|WZ|Wf|Wr,fK=s4|Z5|ZL|ZQ|Y7|Wb;_BF(21)_P10(0xd98d0dc,0x48bfe8e2,0xe2bdfcc,0xbfbfa42,0x6b9ef81,0x1e89cd88,0x505ed3c9,0xcf9cd04e,0xde7ed038,0x84bbeb88)K1(K,0xfbbdcceb)}}}}if(!uJ){if(!C){{u32 s0=pU|X|RD|Zr|Wd,s1=F|y|rP|Zr|JC,s2=L|RD|Zr|Y5|WQ;_BK(3)f0=s0|k|YC|Ye|Wr,f1=s0|j|A|YG|YU|W3,f2=s1|ZN|Y2|WW|J8,f3=s1|A|ZJ|Y3|W9|JB,f4=s2|QD|b|Z1|ZB|ZQ|W5;_BF(5)_P2(0x1108cc50,0x13cd39b)K1(4,0x7218f300)}}}}if(!B){{u32 s0=t|qU|L|Zt|Wp,s1=F|y|M|Zt|WH,s2=F|QU|rO|Zp|Wh,s3=t|X|Zt|Y1|WP,s4=rQ|Zt|JE|JS;_BK(5)f0=s0|b|ZA|ZI|Y4|Yn,f1=s0|T|A|ZB|ZR|Y6|Ys,f2=s1|i|ZI|YK|Ya|Ys,f3=s1|x|A|ZR|YN|Yn|Wz,f4=s2|uN|UO|ZR|Y6|W8,f5=s2|A|ZI|Y4|W2|Jm,f6=s4|ZJ|WM|J2|JD,f7=s4|ZN|YU|WV|JG,f8=s3|j|ZL|ZQ|Y7|Yo;_BF(9)_P4(0xd82df39f,0x89c9f772,0x4febcdda,0xdaedd7e9)K1(8,0xbb3dcccf)}}}}if(!I){{u32 s0=X|a|Zg|Zp|WH,s1=L|d|Zf|Zr|W4,s2=X|d|Zd|Zt|Wh,s3=M|c|Ze|Zv|JC,s4=vS|y|A|Zp|WP;_BK(5)f0=s0|uD|QL|k|Zj|Y0|WK,f1=s0|PL|j|Zi|WF|Wz,f2=s1|uD|e|b|Z2|ZF|Y0|Yi,f3=s1|h|T|Z3|ZC|Yk|Wz,f4=s2|h|k|Z9|ZD|Y7|Wa,f5=s2|e|j|Z8|ZE|Y4|Wu,f6=s3|e|x|PM|VL|Y7|W6,f7=s3|h|i|QM|UL|Y4|Yg,f8=s4|A|Y4|W6|Wm;_BF(9)_P4(0x982bf704,0xcb3ceecb,0x5e09cdac,0xd1ed463)K1(8,0x8d2be9ac)}}}}if(!S){{u32 s0=vS|VU|Zv|JT,s1=vG|VH|O|Zd|W4,s2=L|N|Ze|Zp|WH,s3=X|N|Zg|Zv|JC,s4=rN|E|Zf|Zt|J9;_BK(5)f0=s0|Yh|W8|J2,f1=s0|YU|W2|W7,f2=s1|ZC|Yy|JQ|Jl,f3=s1|ZF|W0|Ww|JZ,f4=s2|T|ZA|Yd|Ys|JM,f5=s2|b|ZB|YS|Yn|Wi,f6=s3|j|ZH|Yr|Yv|W3,f7=s3|k|ZL|Y3|Ye|Yq,f8=s4|YO|YW|Ym|W8,f9=s4|Y2|YP|YZ|W2;_BF(10)_P5(0xeacc26,0xd30cccc2,0x85ebf08a,0x10ded3ed,0xc069fc6f)}}}}if(C){{u32 s0=M|Ze|Zr|WY,s1=rP|Zd|Zt|WJ;_BK(2)f0=s0|x|ZI|YK|Yn|Yr,f1=s0|i|ZR|Y3|YN|Ys,f2=s1|QD|Z1|ZJ|J4|JX,f3=s1|ZN|Wr|J3|Jh;_BF(4)_P2(0x5cc1a0,0xd4b9f9e1)}}}}else if(B){{u32 s0=rO|Zg|Zv|JH;_BK(1)f0=s0|ZQ|WM|JR|Jm,f1=s0|uN|UO|ZU|WV|WX;_BF(2)_P1(0x9a6ee7a0)}}}}else if(S){{u32 s0=t|qU|Zp|WT,s1=F|Zv|Y1|WR;_BK(2)f0=s0|Y3|W6|WM,f1=s0|A|Y2|Yg|WV,f2=s1|Yy|W9|JM;_BF(3)_P1(0xd56fe65c)K1(2,0x234afa6b)}}}}}if(!vJ){if(!C){{u32 s0=F|pU|rN|Zt|Wy,s1=t|rN|Zr|Y5|Wv,s2=M|Zv|WE|Wp,s3=rP|Zp|JO|JT;_BK(4)f0=s0|ZI|YO|Wz|JL,f1=s0|A|ZR|YZ|Ya|JJ,f2=s2|i|ZQ|YN|Yb|Yr,f3=s2|x|ZU|Y3|YK|W5,f4=s3|QD|Z1|ZN|W9|JB,f5=s3|ZJ|WW|Wr|J8,f6=s1|ZR|Y7|YO|Jc;_BF(7)_P3(0x1c3f8,0x93a6d32a,0x4743eb6b)K1(6,0xf624dfcf)}}}}if(!B){{u32 s0=t|y|rQ|Zv|Wh,s1=rO|Zr|Wl|JS;_BK(2)f0=s0|ZJ|Y3|WV|JG,f1=s0|A|ZN|Y2|WM|JD,f2=s1|uN|UO|ZI|W2|JR,f3=s1|ZR|W8|WX|Jm;_BF(4)_P2(0x9c92ef19,0x994f52a)}}}}if(!I){{u32 s0=L|E|Zg|Zt|W4,s1=X|E|Ze|Zr|Wh,s2=rN|N|Zd|Zp|WY,s3=M|m|Ze|Zv|WJ;_BK(4)f0=s0|T|ZC|YW|Yn|Jl,f1=s0|b|ZF|YP|Ys|Ww,f2=s1|j|ZE|Ye|Yj|Ym,f3=s1|k|ZD|Y2|Yl|W3,f4=s2|YZ|Yd|Yr|J3,f5=s2|Y3|YO|YS|J4,f6=s3|h|i|QD|Z1|Z8|YN|Wg,f7=s3|e|x|Z9|YK|Wr|J1;_BF(8)_P4(0x1845cc08,0x8d70ef6f,0x5dc7c0ed,0x8922f8ac)}}}}if(!S){{u32 s0=qU|VS|Zt|JC,s1=qH|VG|O|Zf|WR,s2=US|Zr|Y1|W4,s3=rN|d|Zg|Zr|J9;_BK(4)f0=s0|Y3|W2|WL,f1=s0|A|Y2|W8|WG,f2=s1|ZA|W6|JM|JQ,f3=s1|ZB|Yg|Wi|JZ,f4=s3|QO|VN|Z2|Y7|WV,f5=s3|PO|UN|Z3|Y4|WM,f6=s2|Yh|J4|JM;_BF(7)_P3(0x4695f4d6,0x4526fbc6,0x1310deac)K1(6,0xb0b0e8e1)}}}}if(B){{u32 s0=rQ|Zf|Zp|JH;_BK(1)f0=s0|ZN|W2|J2|Ja,f1=s0|ZJ|YU|W8|Jk;_BF(2)_P1(0x4917c563)}}}}}if(D){{u32 s0=rI|Zr|WI|Wh;_BK(1)f0=s0|vM|VI|ZF|YQ|W0,f1=s0|uM|UI|ZC|Y6|Yy;_BF(2)_P1(0xd4b8e9c5)}}}}else if(uJ){{u32 s0=QR|Ze|Zp|WR,s1=RK|Zr|WP|WU,s2=y|Zv|YX|WP,s3=c|Zt|YI|JS;_BK(4)f0=s0|ZU|Yn|Jl|Jq,f1=s0|n|ZL|ZQ|Ys|Ww,f2=s1|Zj|YJ|YQ|Wx,f3=s1|Zi|Y6|YH|JF,f4=s2|n|ZH|ZU|Y4|Ys,f5=s2|pK|A|ZL|ZQ|Y6|Yn,f6=s3|n|e|W6|Wq|J2,f7=s3|pK|h|YU|Yg|JA;_BF(8)_P4(0xc4fdf45,0x9438e9e1,0x85dae997,0x5d1dd62e)}}}}else if(vJ){{u32 s0=B|Zt|W4|WE,s1=m|Zt|YI|Wv;_BK(2)f0=s0|n|ZL|ZR|Yb|Jl,f1=s0|ZI|W5|Ww|Jq,f2=s1|pK|h|Z8|ZL|YQ|Wg,f3=s1|n|e|Z9|ZH|Y6|J1;_BF(4)_P2(0x9fb5cdcf,0xd921fae1)}}}}}if(!vF){if(!G){{u32 s0=B|t|qU|uG|VH|J9,s1=E|WH|WS|Js,s2=vG|VH|d|YF|Wy,s3=uG|UH|N|Yf|WR,s4=rI|c|Zr|WI|Wy,s5=vG|UH|a|WS|Wv,s6=rI|RK|Zt|WD|WT,s7=C|t|QU|rI|Zp|WT,s8=C|t|vG|VH|Y5|WJ,s9=PR|rI|Ze|Zv|JT;_BK(10)f0=s0|ZT|Zb|Y4|YG,f1=s0|A|ZS|Zc|Y6|YC,f2=s1|ZT|YW|J5|JM,f3=s1|ZS|YP|Wi|Wo,f4=s2|uD|Z3|ZE|Za|Y0|Wu,f5=s2|Z2|ZD|ZZ|Wa|Wz,f6=s3|ZS|YS|JK|JM,f7=s3|ZT|Yd|Wi|Wn,f8=s4|YV|Yz|J6|Jl,f9=s4|YY|Yx|Wb|Ww,fA=s5|Za|Y7|YH|Wf,fB=s5|ZZ|Y4|YJ|Wk,fC=s6|uM|UI|Yh|Ym|Wx,fD=s6|vM|VI|Y2|W7|JF,fE=s7|ZS|Y3|YC|Wb,fF=s7|A|ZT|Y2|YG|J6,fG=s9|ZT|WA|Wc|J2,fH=s9|ZS|YU|WB|WZ,fI=s8|QD|Z1|ZT|ZU|Wo;_BF(19)_P9(0xdee17a0d,0x88a3729e,0xcdf06759,0x83277918,0xd5c04550,0xbd25df1,0x40f56637,0x51176641,0x84924c3b)K1(I,0x74d47a92)}}}}if(!D){{u32 s0=qU|WC|WP|Js,s1=qH|VG|d|YI|WH,s2=pH|UG|N|W4|WU,s3=uG|VH|E|YL|Wy,s4=pH|VG|a|YL|Wh,s5=rI|m|Zr|WS|Wp,s6=qH|VG|Y5|YX|JT,s7=C|rI|Zr|WE|WJ;_BK(8)f0=s0|ZI|ZT|Y6|WN,f1=s0|A|ZR|ZS|Y4|WO,f2=s1|Z2|Wn|Wu|J0,f3=s1|Z3|Ya|Wa|JK,f4=s2|ZD|ZS|ZZ|Yd|Jl,f5=s2|ZE|ZT|Za|YS|Ww,f6=s3|ZD|ZT|Zb|YP|Jl,f7=s3|ZE|ZS|Zc|YW|Ww,f8=s4|uM|QL|Za|YQ|Yz,f9=s4|vM|PL|ZZ|Y6|Yx,fA=s5|Z3|ZE|Ym|Yp|WZ,fB=s5|Z2|ZD|Y2|Yu|Wc,fC=s7|ZS|YG|J2|J6,fD=s7|ZT|YC|YU|Wb,fE=s6|ZT|Zc|WB|J2;_BF(15)_P7(0x48cb4d09,0x5bda505d,0x150d4e1c,0x1e89459a,0x9df86af5,0xdec7537,0x17685eb1)K1(E,0xe2fe4d96)}}}}if(!uJ){if(!C){{u32 s0=rQ|Zt|WR|Jr,s1=t|rQ|Zr|Y1|WT;_BK(2)f0=s0|Z6|W2|Wz|Ja,f1=s0|A|Z4|Ya|W8|Jk,f2=s1|Z6|Y7|J4|Jk;_BF(3)_P1(0xc01d5984)K1(2,0x363845b3)}}}}if(!B){{u32 s0=X|Zr|Wl|Wy,s1=L|Zt|WE|WT,s2=t|QU|rN|Zv|JC;_BK(3)f0=s0|j|Ys|WB|J0,f1=s0|k|Ya|Yn|WA,f2=s1|T|ZC|ZR|YQ|W3,f3=s1|b|ZF|ZI|Y6|Ye,f4=s2|pO|UN|ZU|Y3|Je,f5=s2|A|ZQ|Y2|Jf|Ji;_BF(6)_P3(0xbf8423d,0x9ecd615a,0x5c8e7565)}}}}if(!I){{u32 s0=L|m|Zd|Zt|WH,s1=y|US|Zv|Wy,s2=X|m|Zf|Zr|JC,s3=rP|E|Zg|Zp|J9,s4=M|E|Zf|Zv|JH;_BK(5)f0=s0|h|T|Z8|ZB|Yu|Jl,f1=s0|e|b|Z9|ZA|Yp|Ww,f2=s1|Yx|WV|Wz,f3=s1|A|Ya|Yz|WM,f4=s2|e|k|Z3|ZE|Ym|Wg,f5=s2|h|j|Z2|ZD|Y2|J1,f6=s3|QQ|VP|Z4|Yr|Jd,f7=s3|PQ|UP|Z6|Y3|Jc,f8=s4|x|QD|Z1|YN|YW|Yo,f9=s4|i|YK|YP|Yt|Wr;_BF(10)_P5(0xd8595674,0x1a1a424b,0x4d6c7513,0x9ddb5a91,0x493e62d0)}}}}if(!S){{u32 s0=QH|UG|Zg|Wp,s1=rO|E|Zd|Zr|WY;_BK(2)f0=s0|Yr|W1|JI,f1=s0|Y3|YT|Wm,f2=s1|Y7|YR|Yl|Je,f3=s1|Y4|Yc|Yj|Jf;_BF(4)_P2(0x965f5117,0xd30c44d0)}}}}if(B){{u32 s0=rN|Ze|Zp|WJ;_BK(1)f0=s0|ZI|J2|JL|Ji,f1=s0|pO|UN|ZR|YU|JJ;_BF(2)_P1(0x890b5f1f)}}}}else if(S){{u32 s0=Zp|WE|Wp;_BK(1)f0=s0|YH|Ym|Je,f1=s0|Y2|YJ|Jf;_BF(2)_P1(0x938f7499)}}}}}if(!vJ){if(!C){{u32 s0=pU|t|rO|Zr|WR,s1=t|qU|M|Zv|WT,s2=F|M|Zp|Y1|WR,s3=F|rO|Zt|Y5|WT,s4=t|y|X|Zp|WY;_BK(5)f0=s0|ZQ|YR|WM|Ww,f1=s0|A|ZU|Yc|WV|Wi,f2=s1|i|ZU|Y2|YK|Yo,f3=s1|x|A|ZQ|Y3|YN|Yt,f4=s4|j|Y3|YC|Yb,f5=s4|k|A|Y2|YG|W5,f6=s2|i|ZQ|Ye|Wt|Jl,f7=s3|ZU|YR|Ym|W9;_BF(8)_P3(0x13647b47,0xd54641ef,0x11976665)K1(6,0x23635dd8)K1(7,0xe5416770)}}}}if(!B){{u32 s0=t|qU|rP|Zp|Wy,s1=F|rP|Zv|Y1|Wv,s2=t|QU|L|Zv|WJ,s3=rN|Zt|WE|JT;_BK(4)f0=s0|Z4|Ya|J4|JX,f1=s0|A|Z6|Wz|J3|Jh,f2=s2|b|ZF|ZI|Yt|WX,f3=s2|T|A|ZC|ZR|Yo|Ws,f4=s3|pO|UN|ZQ|J2|Jf,f5=s3|ZU|YU|Je|Ji,f6=s1|Z4|YQ|W2|Jh;_BF(7)_P3(0x5db36506,0xd8b259aa,0x1af14d95)K1(6,0xab967931)}}}}if(!I){{u32 s0=pU|vS|A|Zr|JH,s1=qC|UB|RA|RD|Zd|Zt,s2=rO|N|Zf|Zv|J9,s3=X|c|Zf|Zr|WJ,s4=M|d|Zg|Zp|JH;_BK(5)f0=s1|QD|Zz|YJ|WM,f1=s1|PD|QA|YH|WV,f2=s2|YQ|Yc|Yq|Wm,f3=s2|Y6|YR|Yv|JI,f4=s3|h|j|YV|WG|Jn,f5=s3|e|k|YY|WL|Ws,f6=s4|e|i|Z2|YK|Wa|Jn,f7=s4|x|h|Z3|YN|Ws|Wu,f8=s0|A|Yz|WW|WX;_BF(9)_P4(0x5c657abb,0x4ea27852,0xc95059dc,0x9a474013)K1(8,0x8db44399)}}}}if(!S){{u32 s0=Ze|Zt|WY,s1=M|N|Zd|Zr|WJ;_BK(2)f0=s0|Ym|WK|JJ,f1=s0|Y2|WF|JL,f2=s1|x|Yd|Yt|J2|J7,f3=s1|i|YS|YU|Yo|Wt;_BF(4)_P2(0x756613,0xd4905e52)}}}}if(B){{u32 s0=X|Zg|Zv|WH,s1=L|Ze|Zp|JC;_BK(2)f0=s0|k|YC|W5|J0,f1=s0|j|YG|Ya|Yb,f2=s1|b|ZF|ZU|YQ|Yo,f3=s1|T|ZC|ZQ|Y6|Yt;_BF(4)_P2(0x980250b7,0xd3773d0)}}}}else if(I){{u32 s0=F|y|Zr|WH;_BK(1)f0=s0|YT|W8|Wz,f1=s0|A|Ya|W1|W2;_BF(2)_P1(0x89e050c1)}}}}}if(G){{u32 s0=uG|VH|YI|WJ;_BK(1)f0=s0|ZB|YD|YH|J2,f1=s0|ZA|YE|YJ|YU;_BF(2)_P1(0x5bd15fbc)}}}}else if(D){{u32 s0=YF|JT|Js;_BK(1)f0=s0|QD|Z1|ZF|YD|Yz,f1=s0|ZC|YE|Yx|Wr;_BF(2)_P1(0xcdfb68b8)}}}}else if(uJ){{u32 s0=E|Zt|YL|WT;_BK(1)f0=s0|n|ZL|YQ|YW|Yo,f1=s0|Y6|YP|Yt|Jq;_BF(2)_P1(0x193d609d)}}}}else if(vJ){{u32 s0=pU|Zt|YX|JH,s1=a|Zv|WR|WS,s2=d|Zr|YF|WT,s3=N|Zp|Yf|Wv,s4=Zr|Y1|WC|WY;_BK(5)f0=s0|ZU|Yo|WX|Jq,f1=s0|n|A|ZL|ZQ|Yt|Ws,f2=s1|pK|QL|Zi|YJ|JM,f3=s1|n|PL|Zj|YH|Wi,f4=s2|e|Z2|Yr|Wa|Jq,f5=s2|n|h|Z3|ZL|Y3|Wu,f6=s3|n|ZD|Y7|Yd|Yt,f7=s3|pK|ZE|Y4|YS|Yo,f8=s4|n|YG|Ye|Yr;_BF(9)_P4(0x854543a2,0xc6678f6,0xca44425e,0x84935c1f)K1(8,0x2f70433d)}}}}}if(uF){{u32 s0=vJ|O|Zm|WS|Wy,s1=D|m|Zw|Yf|WH,s2=G|PR|Zd|Zu|JC,s3=C|D|Zw|WT|JO,s4=G|c|Zw|YI|WY,s5=G|RK|Zm|WJ|WU,s6=G|y|Zs|YX|WJ;_BK(7)f0=s0|ZF|W1|JM|JP,f1=s0|ZC|YT|Wi|JN,f2=s1|Z2|Yp|J5|JM,f3=s1|Z3|Yu|Wi|Wo,f4=s2|ZR|ZT|Y7|JW,f5=s2|ZI|ZS|Y4|Jp,f6=s3|ZS|ZU|Y7|WO,f7=s3|ZQ|ZT|Y4|WN,f8=s4|ZZ|YH|Yr|Wq,f9=s4|Za|Y3|YJ|JA,fA=s5|Y9|Yg|We|JR,fB=s5|YA|W6|WX|Wj,fC=s6|ZQ|ZS|WN|Ws,fD=s6|A|ZT|ZU|WO|WX;_BF(14)_P7(0xe33e044,0x3aaf360,0xd6c4d6c4,0x453ec44e,0xdb86c307,0x12a3fcc8,0x341fcbe)}}}}else if(vF){{u32 s0=pU|D|Zw|YX|Wp,s1=D|d|Zm|W4|WU,s2=D|N|Zu|YI|WH,s3=G|E|Zw|W4|WD,s4=D|a|Zs|WI|JC,s5=vH|vJ|PG|YF|J9,s6=pG|uJ|QH|YI|WP,s7=QJ|Zw|Yf|JS,s8=D|Zm|Y1|WC|JS;_BK(9)f0=s0|Z5|ZQ|Y6|Wo,f1=s0|A|Z7|ZU|Y4|J5,f2=s1|Z8|Yk|J0|JW,f3=s1|Z9|Ya|Yi|Jp,f4=s2|Z7|ZD|Za|Yq|Jl,f5=s2|Z5|ZE|ZZ|Yv|Ww,f6=s3|Z5|Yl|WO|JM,f7=s3|Z7|Yj|WN|Wi,f8=s4|uM|QL|ZZ|YQ|WL,f9=s4|vM|PL|Za|Y6|WG,fA=s5|Ym|Yy|W8,fB=s5|Y2|W0|W2,fC=s6|Yr|W6|W9,fD=s6|Y3|Yg|WW,fE=s7|QD|Z1|ZA|YA|WL,fF=s7|ZB|Y9|WG|Wr,fG=s8|J2|JV|Jb;_BF(17)_P8(0x3de568b,0x10cf4bdf,0x5e18559e,0xc3b6691c,0xd6ed7177,0x4b607d91,0xdd4a4a95,0x86ee733a)K1(G,0xa9eb5614)}}}}}if(!vE){if(!uF){if(!G){{u32 s0=qU|rI|Zp|WC|JH,s1=uG|UH|RK|WS|Wy,s2=B|t|uG|y|VH|Wy,s3=rI|a|Zr|WD|WR,s4=vG|UH|c|YL|WT,s5=rI|d|Zv|Yf|WT,s6=rI|N|Zt|YF|Wv,s7=pH|C|VG|WE|Wp,s8=vG|PR|VH|Zg|Wp,s9=rI|Zv|Y5|YX|WY,sA=pH|VG|m|WJ|WS;_BK(11)f0=s0|ZS|YG|Wr|J6,f1=s0|A|ZT|YC|YU|Wb,f2=s1|YA|W6|We|Jl,f3=s1|Y9|Yg|Wj|Ww,f4=s2|ZT|ZZ|WA|Wi,f5=s2|A|ZS|Za|WB|Ww,f6=s3|uD|Y0|W1|Wf|J6,f7=s3|YT|Wb|Wk|Wz,f8=s4|Za|YV|Ym|WK,f9=s4|ZZ|Y2|YY|WF,fA=s5|Z8|ZE|Y7|Wa|J6,fB=s5|Z9|ZD|Y4|Wb|Wu,fC=s6|ZL|ZT|Yq|Yr|Wb,fD=s6|ZH|ZS|Y3|Yv|J6,fE=s7|ZI|ZT|Y7|WN,fF=s7|ZR|ZS|Y4|WO,fG=s8|ZS|Za|YQ|WA,fH=s8|ZT|ZZ|Y6|WB,fI=sA|Z2|Yu|JR|JW,fJ=sA|Z3|Yp|WX|Jp,fK=s9|ZH|ZS|ZU|Y7|Wb;_BF(21)_P10(0xcf63845b,0xd6784c9,0x1c8584bf,0x4640bf0f,0x9852a7ae,0x806285a7,0xceb59be6,0x90c097e3,0x9510b26d,0x8a44bc65)K1(K,0x655684c4)}}}}if(!D){{u32 s0=pH|UG|RK|YL|WH,s1=y|WC|WH|Js,s2=pH|VG|c|WS|JC,s3=rI|E|Zp|WI|WT,s4=qH|PR|VG|Ze|WY,s5=C|vG|UH|WY|Wl,s6=vG|UH|m|YL|JT;_BK(7)f0=s0|YA|Yy|JF|JM,f1=s0|Y9|W0|Wi|Wx,f2=s1|ZQ|ZT|Ww|JK,f3=s1|A|ZS|ZU|Wi|Wn,f4=s2|Za|Yr|W1|JA,f5=s2|ZZ|Y3|YT|Wq,f6=s3|ZD|ZS|Yl|Ym|Wc,f7=s3|ZE|ZT|Y2|Yj|WZ,f8=s4|ZQ|ZS|Y7|Jp,f9=s4|ZT|ZU|Y4|JW,fA=s5|ZT|Zb|YG|YQ,fB=s5|ZS|Zc|Y6|YC,fC=s6|Z3|ZE|ZZ|Yu|Jn,fD=s6|Z2|ZD|Za|Yp|Ws;_BF(14)_P7(0x9b4db3cd,0x8aafb3bb,0xe7890aa,0x531ba764,0x33a8569,0x6eaa0e7,0x1c6e8b61)}}}}if(!uJ){if(!C){{u32 s0=rN|Zv|JS|Jr,s1=rP|Zr|WR|Wl,s2=F|y|rQ|Zt|WY;_BK(3)f0=s0|pO|UN|ZQ|Wr|Jf,f1=s0|A|ZU|YU|Je|Ji,f2=s1|uD|Z4|Y0|J4|JX,f3=s1|Z6|Wz|J3|Jh,f4=s2|Z6|Y3|JD|Jf,f5=s2|A|Z4|Y2|JG|Je;_BF(6)_P3(0xc2fa977f,0x85b8bfec,0x279a736)}}}}if(!B){{u32 s0=rO|Zp|Wy|JO,s1=M|Zt|Wl|Wv,s2=F|rN|Zp|Y5|Wp;_BK(3)f0=s0|ZQ|YR|WM|JM,f1=s0|ZU|Yc|WV|Wi,f2=s1|i|ZU|YK|Yo|Yr,f3=s1|x|ZQ|Y3|YN|Yt,f4=s2|pO|UN|ZI|Y7|J3;_BF(5)_P2(0xcb6fa1ad,0xd4d9b05)K1(4,0x68cf97e0)}}}}if(!I){{u32 s0=qU|US|Zv|J9,s1=M|m|Zf|Zt|W4,s2=rN|d|Ze|Zp|JC,s3=L|E|Zd|Zv|WJ;_BK(4)f0=s0|Y3|WK|JJ,f1=s0|A|Y2|WF|JL,f2=s1|uD|x|h|Z2|Y0|YK|Yp,f3=s1|e|i|Z3|YN|Yu|Wz,f4=s2|QO|UN|Z3|Y7|Jf,f5=s2|PO|VN|Z2|Y4|Je,f6=s3|b|ZF|Yl|W3|Jn,f7=s3|T|ZC|Ye|Yj|Ws;_BF(8)_P4(0xd87ebcf9,0x4bd9ac2b,0x8dfb9683,0xdabe988f)}}}}if(!S){{u32 s0=rN|N|Zf|Zr|Wh,s1=X|E|Zg|Zp|WY,s2=pH|UG|O|Ze|JT,s3=US|Zp|Y5|WJ;_BK(4)f0=s0|YS|Yr|Jc|Ji,f1=s0|pO|UN|Y3|Yd|Jd,f2=s1|j|ZD|Yl|Ym|Ys,f3=s1|k|ZE|Y2|Yj|Yn,f4=s2|ZB|WF|JN|JR,f5=s2|ZA|WK|WX|JP,f6=s3|Yx|W9|JR;_BF(7)_P3(0xc32c88c2,0x139ba740,0x87ddaf41)K1(6,0x724bbc66)}}}}if(B){{u32 s0=rQ|Ze|Zr|WH;_BK(1)f0=s0|Z4|WM|J0|JD,f1=s0|Z6|Ya|WV|JG;_BF(2)_P1(0x8bec91e4)}}}}}if(!vJ){if(!C){{u32 s0=t|qU|X|Zp|WR,s1=L|Zv|Wv|Jr,s2=t|L|Zp|Y1|Wy,s3=F|X|Zv|Y1|WT,s4=t|QU|rO|Zr|WY;_BK(5)f0=s0|j|Ys|WB|Wz,f1=s0|k|A|Ya|Yn|WA,f2=s1|T|ZC|ZR|Y4|W3,f3=s1|b|A|ZF|ZI|Y6|Ye,f4=s4|ZI|Y6|YR|JL,f5=s4|A|ZR|Y4|Yc|JJ,f6=s2|uD|T|ZA|ZI|Y0|Yt,f7=s3|j|ZH|ZU|Y7|Yb;_BF(8)_P3(0xd3f398d7,0x46c6bbb0,0xd10085f5)K1(6,0xb0e3a787)K1(7,0x25d684e0)}}}}if(!B){{u32 s0=rQ|Zv|WE|Wy,s1=t|y|rP|Zp|J9,s2=F|QU|M|Zv|JH;_BK(3)f0=s0|Z6|W2|J0|Ja,f1=s0|Z4|Ya|W8|Jk,f2=s1|Z4|Y2|JB|JI,f3=s1|A|Z6|Y3|Wm|J8,f4=s2|x|ZQ|YN|YU|Ye,f5=s2|i|A|ZU|YK|W3|Wr;_BF(6)_P3(0x1816836e,0x9fd79bb4,0x4b32a3f5)}}}}if(!I){{u32 s0=rN|E|Zd|Zv|JC,s1=X|N|Ze|Zt|J9,s2=X|a|Zd|Zr|JH,s3=L|d|Ze|Zp|WJ;_BK(4)f0=s0|pO|UN|YP|Ym|JL,f1=s0|Y2|YW|JJ|Ji,f2=s1|j|ZL|Yn|Yq|Yr,f3=s1|k|ZH|Y3|Ys|Yv,f4=s2|PL|QD|j|Z1|Zh|Yg,f5=s2|QL|k|Zk|W6|Wr,f6=s3|e|QD|T|Z1|Z8|ZC|Wu,f7=s3|h|b|Z9|ZF|Wa|Wr;_BF(8)_P4(0x5e82b440,0x8e359bc2,0x5ad0a383,0x9c7ba4c)}}}}if(!S){{u32 s0=vS|UU|Zt|WR,s1=uS|y|A|Zr|WT,s2=X|d|Zf|Zv|WY,s3=M|c|Zg|Zt|J9,s4=uG|UH|O|Zg|WJ,s5=L|N|Zf|Zr|JH;_BK(6)f0=s0|Yx|WV|J0,f1=s0|Ya|Yz|WM,f2=s2|h|k|Z8|ZE|Y7|Yk,f3=s2|e|j|Z9|ZD|Y4|Yi,f4=s3|e|x|QM|UL|Y7|YH,f5=s3|h|i|PM|VL|Y4|YJ,f6=s4|ZF|YT|JN|Jn,f7=s4|ZC|W1|Ws|JP,f8=s5|b|ZB|Ye|Yq|JR,f9=s5|T|ZA|Yv|W3|WX,fA=s1|A|Y4|YH|W9;_BF(11)_P5(0xc21198a1,0xc0e28583,0x93f59c4c,0x11f79845,0x4710a40d)K1(A,0x13c0a183)}}}}if(C){{u32 s0=rP|Zg|Zv|W4;_BK(1)f0=s0|uD|Z6|Y0|W9|JB,f1=s0|Z4|WW|Wz|J8;_BF(2)_P1(0x1642ad66)}}}}else if(B){{u32 s0=rO|Zd|Zt|WH,s1=M|Zg|Zp|Wh;_BK(2)f0=s0|ZI|Yc|W2|JM,f1=s0|ZR|YR|W8|Wi,f2=s1|x|ZR|YN|Yr|W3,f3=s1|i|ZI|Y3|YK|Ye;_BF(4)_P2(0x5895b327,0x9eb7898f)}}}}else if(I){{u32 s0=Zr|WP|Jr;_BK(1)f0=s0|Y3|YH|Je,f1=s0|A|Y2|YJ|Jf;_BF(2)_P1(0x4b84ae73)}}}}else if(S){{u32 s0=F|Zt|Y5|JT;_BK(1)f0=s0|YT|J4|JR;_BF(1)K1(0,0xe1b1aeec)}}}}}if(G){{u32 s0=rI|Zp|YF|WY;_BK(1)f0=s0|uM|VI|ZB|YQ|Yx,f1=s0|vM|UI|ZA|Y6|Yz;_BF(2)_P1(0x4a53a1ea)}}}}else if(uJ){{u32 s0=m|Zv|WD|Wp,s1=B|Zv|WJ|JE;_BK(2)f0=s0|h|Z9|YQ|Yp|Jq,f1=s0|n|e|Z8|ZL|Y6|Yu,f2=s1|ZU|Yo|Jn|Jq,f3=s1|n|ZL|ZQ|Yt|Ws;_BF(4)_P2(0x47cab2ce,0x5d4e9948)}}}}else if(vJ){{u32 s0=c|Zv|YL|Wy,s1=RK|Zp|WS|WT,s2=B|t|y|Zt|WT,s3=QR|Zf|Zr|JT;_BK(4)f0=s0|pK|e|WF|J0|JA,f1=s0|n|h|Ya|WK|Wq,f2=s1|Zh|YQ|Yg|Wj,f3=s1|Zk|Y6|W6|We,f4=s2|n|ZL|ZQ|Y4|Ye,f5=s2|A|ZU|Y6|W3|Jq,f6=s3|n|ZL|ZR|W3|Jn,f7=s3|ZI|Ye|Ws|Jq;_BF(8)_P4(0x9fe682a9,0xad3a1ce,0x1b31a1b8,0xceb48bc2)}}}}}if(!vF){if(!G){{u32 s0=pH|C|t|qU|VG|WT,s1=pH|UG|Y1|YX|WR,s2=C|rI|Zp|W4|JE,s3=rI|m|Zp|WU|Wv,s4=a|Yf|WY|Js,s5=pH|UG|d|YL|JH,s6=qH|VG|N|WI|WJ,s7=vG|UH|E|YI|JS;_BK(8)f0=s0|Y6|J5|Jo,f1=s0|A|Y4|Wo|Jb,f2=s2|Z5|WA|Wc|J0,f3=s2|Z7|Ya|WB|WZ,f4=s3|Z2|ZD|Ym|WZ|Wg,f5=s3|Z3|ZE|Y2|Wc|J1,f6=s4|vM|PL|Za|YQ|Yy,f7=s4|uM|QL|ZZ|Y6|W0,f8=s5|Z8|Yi|J2|J5,f9=s5|Z9|YU|Yk|Wo,fA=s6|Z5|ZE|Zc|Yq|Jn,fB=s6|Z7|ZD|Zb|Yv|Ws,fC=s7|Z7|ZE|Za|Yj|Jn,fD=s7|Z5|ZD|ZZ|Yl|Ws,fE=s1|Z7|ZZ|YC|J0;_BF(15)_P7(0xd6200526,0xd5930a36,0x93073d18,0x31322da,0x992104da,0xd7f61a9b,0xdc72111d)K1(E,0x20051911)}}}}if(!D){{u32 s0=qU|vG|UH|YX|JC,s1=C|t|uG|UH|Y1|W4,s2=PR|rI|Zf|Zt|WR,s3=uG|VH|a|WU|Wp,s4=rI|RK|Zv|YI|WP,s5=QU|rI|Zr|WC|WP,s6=pH|VG|E|YF|JH,s7=uG|UH|d|WS|JS,s8=vG|VH|N|WD|JT,s9=rI|c|Zp|WU|JS;_BK(10)f0=s0|Z7|Zb|Y4|YC,f1=s0|A|Z5|Zc|Y6|YG,f2=s2|Z7|YG|J0|J6,f3=s2|Z5|YC|Ya|Wb,f4=s3|Za|Y7|W6|Wk,f5=s3|ZZ|Y4|Yg|Wf,f6=s4|vM|UI|Ym|W1|Wj,f7=s4|uM|VI|Y2|YT|We,f8=s5|Z5|Y3|YG|Wb,f9=s5|A|Z7|Y2|YC|J6,fA=s6|Z7|Yl|Wn|JR,fB=s6|Z5|Yj|WX|JK,fC=s7|QD|Z1|Z9|ZD|Zb|Yi,fD=s7|Z8|ZE|Zc|Yk|Wr,fE=s8|Z5|Yv|Wo|JR,fF=s8|Z7|Yq|WX|J5,fG=s9|YY|W7|Wc|Jn,fH=s9|YV|Yh|WZ|Ws,fI=s1|uD|Y0|JK|Jo;_BF(19)_P9(0x400a3222,0x466918bc,0x953915de,0xde1e2e18,0xcffc2e6e,0x4a582619,0xf0b33de,0x41dc2d9f,0x173b11d7)K1(I,0xb62f2e15)}}}}if(!uJ){if(!C){{u32 s0=qU|rO|RD|Zp|Wd,s1=t|rP|Zt|Y1|Wp,s2=F|M|Zr|Y5|JT;_BK(3)f0=s0|uN|UO|ZI|W2|Ws,f1=s0|A|ZR|W8|WX|Jm,f2=s1|ZN|YQ|JJ|JX,f3=s2|x|ZI|Ys|J7|Jn;_BF(4)_P1(0xd19f2fc0)K1(2,0x357d311e)K1(3,0xe198095f)}}}}if(!B){{u32 s0=M|Zt|WP|Jr,s1=pU|rP|RD|Zr|WQ,s2=t|y|L|Zt|W4,s3=rN|Zv|WR|JE,s4=F|y|X|Zr|Wh,s5=t|rO|Zv|Y5|WP;_BK(6)f0=s0|i|ZQ|Y2|YN|Yb,f1=s0|x|A|ZU|Y3|YK|W5,f2=s1|ZN|YU|W9|JB,f3=s1|A|ZJ|WW|Wr|J8,f4=s2|T|ZC|ZQ|W5|Wi,f5=s2|b|A|ZF|ZU|Yb|Ww,f6=s3|ZI|YO|J0|JL,f7=s3|ZR|YZ|Ya|JJ,f8=s4|j|Y3|YG|Yo,f9=s4|k|A|Y2|YC|Yt,fA=s5|uN|UO|ZQ|Ym|Wm;_BF(11)_P5(0x4bad09c0,0x9f483181,0x1a490d2d,0xd80a1912,0x8f7c2e4a)K1(A,0x7baa2f5f)}}}}if(!I){{u32 s0=Zg|Zv|Wh,s1=qU|vS|A|Zp|WH,s2=X|c|Ze|Zp|W4,s3=M|d|Zd|Zr|WH;_BK(4)f0=s0|Ym|W2|WL,f1=s0|Y2|W8|WG,f2=s2|h|k|YH|YY|Jl,f3=s2|e|j|YJ|YV|Ww,f4=s3|e|x|Z8|YN|Yk|Jl,f5=s3|h|i|Z9|YK|Yi|Ww,f6=s1|A|W7|Wi|J3;_BF(7)_P3(0x9e9e2e3c,0xbab0d5b,0x58bc1494)K1(6,0x4f4f171e)}}}}if(!S){{u32 s0=UC|RD|Zf|Zv|Zy,s1=M|N|Zg|Zp|W4,s2=rO|N|Zd|Zt|JC;_BK(3)f0=s0|QD|Zz|Yg|Je,f1=s0|PD|QA|W6|Jf,f2=s1|i|Yq|W5|Wt|J0,f3=s1|x|Ya|Yb|Yv|J7,f4=s2|YQ|Yv|W9|Jm,f5=s2|uN|UO|Y6|Yq|WW;_BF(6)_P3(0xc28e3294,0x166b0ad5,0xd049307d)}}}}if(C){{u32 s0=L|Zg|Zr|J9;_BK(1)f0=s0|T|ZB|ZQ|YQ|Yb,f1=s0|b|ZA|ZU|Y6|W5;_BF(2)_P1(0x93dc3bff)}}}}else if(B){{u32 s0=X|Zd|Zt|JH;_BK(1)f0=s0|j|Yt|WB|J2,f1=s0|k|YU|Yo|WA;_BF(2)_P1(0x5af90430)}}}}else if(I){{u32 s0=F|QU|Zp|JH;_BK(1)f0=s0|Yy|WV|Wr,f1=s0|A|YU|W0|WM;_BF(2)_P1(0x4b1b0446)}}}}}if(!vJ){if(!C){{u32 s0=F|pU|rQ|Zv|JT,s1=L|Zv|WP|Wl,s2=F|QU|rN|Zt|J9;_BK(3)f0=s0|ZJ|WM|Wr|JD,f1=s0|A|ZN|YU|WV|JG,f2=s1|b|ZA|ZI|YQ|Yn,f3=s1|T|ZB|ZR|Y6|Ys,f4=s2|ZQ|Y3|YO|WM,f5=s2|A|ZU|Y2|YZ|WV;_BF(6)_P3(0x2e60d03,0x262975,0xc2653d4a)}}}}if(!B){{u32 s0=F|rQ|Zp|Y1|WP,s1=X|Zp|JO|JS;_BK(2)f0=s1|k|YC|Ye|J2,f1=s1|j|YG|YU|W3,f2=s0|ZJ|Y7|Ja|Jd;_BF(3)_P1(0xc90316ba)K1(2,0xa8d30d9c)}}}}if(!I){{u32 s0=M|E|Ze|Zt|WH,s1=PH|VG|Ze|Wv,s2=rO|E|Zf|Zp|Wh,s3=L|m|Zg|Zv|JH,s4=QU|US|Zt|JS;_BK(5)f0=s0|uD|i|Y0|YK|Yb|Yl,f1=s0|x|YN|Yj|W5|Wz,f2=s1|Yh|Yr|WW,f3=s1|Y3|W7|W9,f4=s2|uN|UO|Y7|Yj|WM,f5=s2|Y4|Yl|WV|Jm,f6=s3|h|b|Z2|ZA|J1|Jn,f7=s3|e|T|Z3|ZB|Wg|Ws,f8=s4|Yh|W8|Wr,f9=s4|A|YU|W2|W7;_BF(10)_P5(0x8bc53657,0x8b41938,0x4de70cff,0x1aa202f3,0xd8e116cc)}}}}if(!S){{u32 s0=rP|E|Ze|Zr|JC,s1=X|m|Zd|Zp|J9;_BK(2)f0=s0|PQ|UP|ZN|Yr|J4,f1=s0|QQ|VP|ZJ|Y3|J3,f2=s1|e|k|Z2|ZD|Ym|Yp,f3=s1|h|j|Z3|ZE|Y2|Yu;_BF(4)_P2(0x33012be,0xd3873d3c)}}}}if(B){{u32 s0=rN|Zf|Zr|W4;_BK(1)f0=s0|ZQ|YZ|J0|Jf,f1=s0|ZU|YO|Ya|Je;_BF(2)_P1(0x4bf00b98)}}}}else if(I){{u32 s0=Zr|Wl|Wv;_BK(1)f0=s0|Ym|W6|WM,f1=s0|Y2|Yg|WV;_BF(2)_P1(0xd643cb6)}}}}}if(G){{u32 s0=pH|VG|WR|WS;_BK(1)f0=s0|uD|ZC|Y0|Y9|W7,f1=s0|ZF|YA|Yh|Wz;_BF(2)_P1(0xf003c3f)}}}}else if(D){{u32 s0=vG|UH|YL|W4;_BK(1)f0=s0|ZA|Y9|WG|J0,f1=s0|ZB|YA|Ya|WL;_BF(2)_P1(0x992a0b3b)}}}}else if(uJ){{u32 s0=qU|Zv|YX|WH,s1=C|t|Zp|Y1|Wh,s2=d|Zp|WI|WP,s3=N|Zr|YL|Wp,s4=a|Zt|YF|JT;_BK(5)f0=s0|n|ZL|ZR|Yb|Wi,f1=s0|A|ZI|W5|Ww|Jq,f2=s2|pK|e|Z3|ZL|Yk|Yr,f3=s2|n|h|Z2|ZH|Y3|Yi,f4=s3|n|ZE|Y7|YS|W5,f5=s3|pK|ZD|Y4|Yb|Yd,f6=s4|n|PL|Zk|WL|JR,f7=s4|pK|QL|Zh|WG|WX,f8=s1|n|YC|Yr|Ys;_BF(9)_P4(0x47be1725,0x54af0a71,0x1a781430,0xce9d2c71)K1(8,0xb19b0b12)}}}}else if(vJ){{u32 s0=E|Zv|Yf|WP;_BK(1)f0=s0|n|ZH|YP|YQ|Yb,f1=s0|pK|ZL|Y6|YW|W5;_BF(2)_P1(0x87d628b2)}}}}}if(uF){{u32 s0=D|RK|Zu|W4|WI,s1=D|QU|Zw|YX|W4,s2=D|c|Zs|WD|Wh,s3=D|QR|Zf|Zm|J9,s4=G|B|Zs|WP|JE,s5=uJ|O|Zu|YF|JS,s6=G|m|Zs|WD|JH;_BK(7)f0=s0|YD|WK|Wj|JM,f1=s0|YE|WF|We|Wi,f2=s1|Ww|Jb|Jp,f3=s1|A|Wi|JW|Jo,f4=s2|ZZ|Yr|W6|JA,f5=s2|Za|Y3|Yg|Wq,f6=s3|Z7|ZI|Y7|JK,f7=s3|Z5|ZR|Y4|Wn,f8=s4|Z5|ZQ|Y7|Wo,f9=s4|Z7|ZU|Y4|J5,fA=s5|ZC|W0|JR|JZ,fB=s5|ZF|Yy|WX|JQ,fC=s6|Z8|Wg|Wn|JR,fD=s6|Z9|WX|J1|JK;_BF(14)_P7(0xd058a84f,0xc1baa839,0x456d8b28,0x482f9eeb,0xdbd58c61,0xccc8b4c3,0xc151a7e7)}}}}else if(vF){{u32 s0=G|pU|B|t|Zs|Wv,s1=PJ|Zs|WD|Wy,s2=G|Zu|Y5|WC|Wy,s3=uH|uJ|QG|WI|JC,s4=qG|vJ|PH|WD|WT,s5=G|a|Zw|YF|J9,s6=G|d|Zu|WI|WJ,s7=G|N|Zm|YL|JH,s8=D|E|Zs|Yf|WJ;_BK(9)f0=s0|ZS|ZU|Y6|WO,f1=s0|A|ZQ|ZT|Y4|WN,f2=s1|uD|ZB|Y0|YE|YJ,f3=s1|ZA|YD|YH|Wz,f4=s3|Ym|Yz|JL,f5=s3|Y2|Yx|JJ,f6=s4|YH|Yr|Wm,f7=s4|Y3|YJ|JI,f8=s5|vM|PL|ZZ|YQ|WK,f9=s5|uM|QL|Za|Y6|WF,fA=s6|Z2|WO|Wa|J2,fB=s6|Z3|YU|WN|Wu,fC=s7|ZT|Yd|JV|Jn,fD=s7|ZS|YS|Ws|JU,fE=s8|ZS|YW|JR|JW,fF=s8|ZT|YP|WX|Jp,fG=s2|ZD|ZQ|ZS|Za|J0;_BF(17)_P8(0x9d351ea4,0x441527bd,0xd58b35be,0x43a102ba,0x48063958,0xd2341f58,0x9ce30119,0x14d3d9b)K1(G,0x6b100293)}}}}}if(pE){if(!uF){if(!G){{u32 s0=uG|UH|RK|ZX|YF,s1=B|t|uG|QU|VH|ZX,s2=rI|a|ZM|Zr|Yf;_BK(3)f0=s0|Zn|Y9|WL|We,f1=s0|ZP|YA|WG|Wj,f2=s1|ZK|ZR|ZS|WN,f3=s1|ZI|ZT|YM|WO,f4=s2|vM|PL|Zo|Yz|WZ,f5=s2|uM|QL|ZW|Yx|Wc;_BF(6)_P3(0xcea38424,0xdf418452,0x8584bfe2)}}}}if(!D){{u32 s0=pH|UG|RK|ZG|YI,s1=QU|ZG|WC|Js;_BK(2)f0=s0|Zl|Y9|Yh|JF,f1=s0|ZK|YA|W7|Wx,f2=s1|ZI|ZP|ZS|JV,f3=s1|ZR|ZT|Y8|JU;_BF(4)_P2(0x5889b320,0x496bb356)}}}}if(!uJ){{u32 s0=M|m|ZO|Zt|WS,s1=B|rO|ZX|Zp|Wl,s2=C|rP|ZM|Zr|JO,s3=QR|rQ|ZG|Zf|Zr;_BK(4)f0=s0|e|x|Z8|Zo|Yu|J7,f1=s0|h|i|Z9|ZW|Yp|Wt,f2=s1|ZI|Zl|Yc|Wm,f3=s1|ZK|ZR|YR|JI,f4=s2|Z6|Zo|JB|JJ,f5=s2|Z4|ZW|J8|JL,f6=s3|Z6|Zq|Wm|Ja,f7=s3|Z4|ZY|JI|Jk;_BF(8)_P4(0x881dacc6,0x8aba140,0x467cbf01,0x48289109)}}}}if(!vJ){{u32 s0=C|pU|X|Zp|JY,s1=S|vS|VU|ZM|Zt,s2=C|t|L|ZX|Zp|Y5,s3=QR|rO|ZG|Zg|Zt,s4=PR|rP|ZO|Zd|Zv,s5=B|rQ|ZX|Zv|JE;_BK(6)f0=s0|j|ZI|ZL|ZW|Yn,f1=s0|k|ZH|ZR|YB|Ys,f2=s1|Zq|YT|JI,f3=s1|ZY|W1|Wm,f4=s3|ZQ|Zl|YR|Jd,f5=s3|ZK|ZU|Yc|Jc,f6=s4|Z4|Zo|JX|Je,f7=s4|Z6|ZW|Jf|Jh,f8=s5|Z4|Zq|JD|Jd,f9=s5|Z6|ZY|JG|Jc,fA=s2|b|ZA|ZQ|Zo|Yo;_BF(11)_P5(0x1037983a,0x1d5984c,0x9b51b3ca,0xd586ad8b,0xdbd28383)K1(A,0x7327a76a)}}}}if(vJ){{u32 s0=c|ZX|Zv|YI;_BK(1)f0=s0|pK|h|Zq|YJ|YY,f1=s0|n|e|ZY|YH|YV;_BF(2)_P1(0x5c228244)}}}}}if(!vF){if(!G){{u32 s0=pH|UG|ZM|Y5|YX,s1=C|rI|ZO|Zp|WE;_BK(2)f0=s1|ZH|Zq|Wb|Jo,f1=s1|ZL|ZY|J6|Jb,f2=s0|Z5|ZQ|Zq|WN;_BF(3)_P1(0x16570adb)K1(2,0xe3c119fc)}}}}if(!D){{u32 s0=C|uG|UH|Y5|Wd,s1=PR|rI|ZM|Ze|Zt;_BK(2)f0=s1|Z5|ZL|ZU|Zq|WZ,f1=s1|Z7|ZH|ZQ|ZY|Wc,f2=s0|Z5|ZU|Zo|JV;_BF(3)_P1(0x85ad1851)K1(2,0x75eb2ef8)}}}}if(!uJ){{u32 s0=pU|I|vS|A|ZG|Zp,s1=pC|UB|RA|Zv|YI,s2=rD|Zv|Yf|Wp,s3=X|c|ZO|Zp|YF,s4=M|d|ZG|Zr|YL,s5=M|N|ZO|Zp|WI,s6=B|QU|L|Zt|Wd,s7=B|rN|ZM|Zv|WE;_BK(8)f0=s1|qD|Y0|W6|Jd,f1=s1|pD|PA|Yg|Jc,f2=s2|UD|Z1|W9|WG,f3=s2|qA|VD|WL|WW,f4=s3|e|k|Zn|WK|JA,f5=s3|h|j|ZP|WF|Wq,f6=s4|x|h|Z2|Zn|Yi|Wt,f7=s4|e|i|Z3|ZP|Yk|J7,f8=s5|i|Zq|YN|Yb|Yd,f9=s5|x|ZY|YK|YS|W5,fA=s6|b|ZC|ZI|ZK|Yb,fB=s6|T|ZF|ZR|YM|W5,fC=s7|ZQ|Zq|YZ|J3,fD=s7|ZU|ZY|YO|J4,fE=s0|Y8|W0|JL;_BF(15)_P7(0x5d5a2ed1,0x14a3279,0xc86f0db6,0x9b781479,0xd5af0a38,0xd98d0dc0,0x1bce19ff)K1(E,0x8c8b17f3)}}}}if(!vJ){{u32 s0=M|E|ZG|Zt|YF,s1=QR|rN|ZO|Ze|Zr;_BK(2)f0=s0|i|Zo|YW|W5|J7,f1=s0|x|ZW|YP|Yb|Wt,f2=s1|ZI|Zq|YO|WW,f3=s1|ZR|ZY|YZ|W9;_BF(4)_P2(0x480136ba,0x88340b75)}}}}if(G){{u32 s0=pH|VG|ZM|YF;_BK(1)f0=s0|ZC|Zo|YA|W0,f1=s0|ZF|ZW|Y9|Yy;_BF(2)_P1(0xccc43cd2)}}}}else if(D){{u32 s0=vG|UH|ZO|YI;_BK(1)f0=s0|ZA|Zq|YA|Yg,f1=s0|ZB|ZY|Y9|W6;_BF(2)_P1(0x5aee0bd6)}}}}else if(uJ){{u32 s0=pU|ZG|Zv|YX;_BK(1)f0=s0|n|ZE|ZK|ZU|W5,f1=s0|pK|ZD|ZQ|YM|Yb;_BF(2)_P1(0x847a17c8)}}}}}if(uF){{u32 s0=D|RK|ZO|Zu|WU,s1=D|y|ZO|Zw|YX;_BK(2)f0=s0|Zl|YE|YH|Wj,f1=s0|ZK|YD|YJ|We,f2=s1|Z7|ZP|Zc|WB,f3=s1|Z5|Zb|Y8|WA;_BF(4)_P2(0x139ca8a2,0x27ea8d4)}}}}else if(vF){{u32 s0=PJ|ZX|Zs|Yf,s1=G|ZX|Zu|Y1|WC;_BK(2)f0=s0|ZB|Zo|YD|WF,f1=s0|ZA|ZW|YE|WK,f2=s1|ZI|ZT|Zq|Wo;_BF(3)_P1(0x87d12750)K1(2,0xa8d4027e)}}}}}else if(qE){if(!uF){if(!G){{u32 s0=uG|VH|m|ZM|YL;_BK(1)f0=s0|Z3|Zn|Wg|Wn,f1=s0|Z2|ZP|J1|JK;_BF(2)_P1(0x1d51df0b)}}}}if(!D){{u32 s0=qU|rI|ZG|Zr|WC,s1=m|ZO|WS|Js;_BK(2)f0=s0|ZH|ZW|Wb|Jo,f1=s0|ZL|YB|J6|Jb,f2=s1|Z2|ZE|Za|Zl|Wg,f3=s1|Z3|ZD|ZK|ZZ|J1;_BF(4)_P2(0xce5cd031,0x8b7be80f)}}}}if(!uJ){{u32 s0=vG|VH|O|ZO|WU,s1=X|a|ZG|Zp|YI,s2=QU|M|ZG|Zt|WC,s3=L|d|ZO|Zr|WS,s4=L|N|ZG|Zp|WD,s5=F|VR|ZM|Zv|Y5;_BK(6)f0=s0|ZC|Zn|Yh|JZ,f1=s0|ZF|ZP|W7|JQ,f2=s1|QL|k|Zi|Zo|YH,f3=s1|PL|j|ZW|Zj|YJ,f4=s2|i|ZQ|ZY|Yn|J7,f5=s2|x|ZU|Ys|Yw|Wt,f6=s3|h|T|Z8|ZF|Zo|Yk,f7=s3|e|b|Z9|ZC|ZW|Yi,f8=s4|b|ZA|Zl|Yn|Yq,f9=s4|T|ZB|ZK|Ys|Yv,fA=s5|Zl|Yh|Je;_BF(11)_P5(0x10c8cc2f,0x5beff7e9,0x4a0df79f,0x8f8ee26,0x462ff067)K1(A,0xe08efa86)}}}}if(!vJ){{u32 s0=qU|rN|ZX|Zt|YX,s1=qH|VG|O|ZM|Yf,s2=L|E|ZO|Zt|YI,s3=S|US|ZO|Zr|Y5;_BK(4)f0=s0|ZQ|ZW|YZ|J3,f1=s0|ZU|YB|YO|J4,f2=s1|ZA|Zl|WL|JZ,f3=s1|ZB|ZK|WG|JQ,f4=s2|b|ZC|Zn|Yl|Ys,f5=s2|T|ZF|ZP|Yj|Yn,f6=s3|Zl|Yy|JJ;_BF(7)_P3(0xc3c5c315,0x86e2fb2b,0xdb81cce5)K1(6,0x7374e80c)}}}}if(uJ){{u32 s0=QR|ZM|Zf|Zp;_BK(1)f0=s0|pK|ZD|ZR|Zn|Ys,f1=s0|n|ZE|ZI|ZP|Yn;_BF(2)_P1(0xcf8bdfa8)}}}}else if(vJ){{u32 s0=B|ZO|Zt|JE;_BK(1)f0=s0|n|ZE|ZU|Zn|W5,f1=s0|pK|ZD|ZP|ZQ|Yb;_BF(2)_P1(0x5c71cd22)}}}}}if(!vF){if(!G){{u32 s0=E|ZG|YF|Js,s1=vG|VH|d|ZX|WS,s2=uG|UH|N|ZM|WD,s3=rI|c|ZX|Zr|WU;_BK(4)f0=s0|ZE|ZS|ZZ|Zl|Yl,f1=s0|ZD|ZK|ZT|Za|Yj,f2=s1|Z9|Zo|WO|Wa,f3=s1|Z8|ZW|WN|Wu,f4=s2|ZT|Zl|Yv|JV,f5=s2|ZK|ZS|Yq|JU,f6=s3|Zn|W1|WZ|Wq,f7=s3|ZP|YT|Wc|JA;_BF(8)_P4(0x4b677273,0xe3467b4,0x40e379f5,0x160445bd)}}}}if(!D){{u32 s0=qH|VG|d|ZG|YL,s1=pH|UG|N|ZO|WI,s2=uG|VH|E|ZX|YI;_BK(3)f0=s0|Z8|Zq|Wa|JU,f1=s0|Z9|ZY|Wu|JV,f2=s1|ZT|Zn|Yq|WN,f3=s1|ZP|ZS|Yv|WO,f4=s2|ZS|Zn|Yj|JW,f5=s2|ZP|ZT|Yl|Jp;_BF(6)_P3(0x981e50b0,0xd6c94ef1,0xdd4d4577)}}}}if(!uJ){{u32 s0=pU|rQ|ZM|Zt|YX,s1=B|X|ZX|Zr|JO,s2=L|m|ZG|Zt|YL,s3=I|QU|US|ZX|Zv;_BK(4)f0=s0|Z4|ZW|JD|Jd,f1=s0|Z6|YB|JG|Jc,f2=s1|j|ZI|ZL|Zq|Yn,f3=s1|k|ZH|ZR|ZY|Ys,f4=s2|e|b|Z2|ZB|Zn|Yp,f5=s2|h|T|Z3|ZA|ZP|Yu,f6=s3|ZW|YT|JI,f7=s3|YB|W1|Wm;_BF(8)_P4(0x3d95969,0xc83c42d0,0x1b9d5699,0xd9de42a6)}}}}if(!vJ){{u32 s0=C|qU|rO|Zr|JY,s1=pU|B|t|rP|ZX|Zp,s2=VC|Zt|Zy|WD,s3=rD|Zt|YL|Wv,s4=QR|X|ZG|Zd|Zv,s5=M|ZM|Zp|Y5|YX,s6=F|QU|UR|ZG|Zr;_BK(7)f0=s0|ZI|ZP|Yc|Wm,f1=s0|ZR|Y8|YR|JI,f2=s1|Z6|ZY|JB|JJ,f3=s1|Z4|Yw|J8|JL,f4=s2|qD|Y0|YH|J4,f5=s2|pD|PA|YJ|J3,f6=s3|UD|Z1|WF|Wm,f7=s3|qA|VD|WK|JI,f8=s4|k|ZH|ZQ|Zq|Yb,f9=s4|j|ZL|ZU|ZY|W5,fA=s6|ZW|Yx|Jc,fB=s6|YB|Yz|Jd,fC=s5|i|ZI|Zn|YN|W3;_BF(13)_P6(0xd0a07baa,0x9e7765eb,0xc3b166fe,0x9fa17a56,0x5bc6505a,0x4a24502c)K1(C,0xe0a75d35)}}}}if(vJ){{u32 s0=a|ZM|Zv|YF;_BK(1)f0=s0|pK|QL|Zj|Zl|WF,f1=s0|n|PL|ZK|Zi|WK;_BF(2)_P1(0xcfa2781b)}}}}}if(uF){{u32 s0=vJ|O|ZX|Zm|YF,s1=D|m|ZG|Zw|WD;_BK(2)f0=s0|ZF|Zl|Yz|JN,f1=s0|ZC|ZK|Yx|JP,f2=s1|Z8|ZE|ZZ|Zl|Yu,f3=s1|Z9|ZD|ZK|Za|Yp;_BF(4)_P2(0xcdf7e0a9,0xc06ef38d)}}}}else if(vF){{u32 s0=D|d|ZO|Zm|WI,s1=D|N|ZG|Zu|YL,s2=G|E|ZO|Zw|Yf;_BK(3)f0=s0|Z2|ZD|Zb|Zq|Yi,f1=s0|Z3|ZE|ZY|Zc|Yk,f2=s1|Z5|Zn|Yd|Wo,f3=s1|Z7|ZP|YS|J5,f4=s2|Z7|ZE|Za|Zl|YW,f5=s2|Z5|ZD|ZK|ZZ|YP;_BF(6)_P3(0xd30b4b32,0x9ddc5573,0x7269f1)}}}}}else if(uE){if(!pF){{u32 s0=uJ|O|Zs|W4|WS,s1=G|m|Zu|Yf|WR,s2=D|PR|Zd|Zw|Wv,s3=G|C|Zu|Wh|JO,s4=D|c|Zu|YI|WP,s5=D|RK|Zs|WU|JS,s6=D|y|Zm|YX|JS;_BK(7)f0=s0|ZC|YJ|J0|JN,f1=s0|ZF|YH|Ya|JP,f2=s1|Z8|Yp|Wo|J0,f3=s1|Z9|Ya|Yu|J5,f4=s2|ZT|ZU|Ym|Jp,f5=s2|ZQ|ZS|Y2|JW,f6=s3|ZR|ZS|Ym|WN,f7=s3|ZI|ZT|Y2|WO,f8=s4|Za|YQ|YT|JA,f9=s4|ZZ|Y6|W1|Wq,fA=s5|YA|Yh|Wj|J2,fB=s5|Y9|YU|W7|We,fC=s6|ZI|ZS|WO|Wr,fD=s6|A|ZR|ZT|YU|WN;_BF(14)_P7(0xc4d4890,0x1d45bb4,0xd4ba7e10,0x47406c9a,0xd9f86bd3,0x10dd541c,0x13f546a)}}}}if(!qF){{u32 s0=G|pU|Zu|YX|J9,s1=G|d|Zs|WU|Wy,s2=G|N|Zw|YI|WR,s3=D|E|Zu|WD|Wy,s4=G|a|Zm|WI|Wv,s5=uJ|YF|Wp|Jj,s6=vJ|YI|WY|Jg,s7=PJ|Zu|Yf|WJ,s8=G|Zs|Y1|WC|WJ;_BK(9)f0=s0|Y3|J5|Jb,f1=s0|A|Y2|Wo|Jo,f2=s1|Z2|Yk|JM|Jp,f3=s1|Z3|Yi|Wi|JW,f4=s2|uD|Z7|ZE|ZZ|Y0|Yd,f5=s2|Z5|ZD|Za|YS|Wz,f6=s3|Z5|YW|WN|J0,f7=s3|Z7|YP|Ya|WO,f8=s4|vM|PL|Za|Yr|W0,f9=s4|uM|QL|ZZ|Y3|Yy,fA=s5|Y7|W2|WG,fB=s5|Y4|W8|WL,fC=s6|YQ|W7|WW,fD=s6|Y6|Yh|W9,fE=s7|ZB|Y9|W0|Jn,fF=s7|ZA|YA|Yy|Ws,fG=s8|Z5|ZQ|JR|JU;_BF(17)_P8(0x1a0fe5f,0x12b1e30b,0x5c66fd4a,0xc1c8c1c8,0xd493d9a3,0x491ed545,0xdf34e241,0x8490dbee)K1(G,0xab95fec0)}}}}if(qF){{u32 s0=uJ|Zp|Yf|WP;_BK(1)f0=s0|Y7|Yx|JL,f1=s0|Y4|Yz|JJ;_BF(2)_P1(0x20bcec7)}}}}}else if(vE){if(!pF){{u32 s0=G|RK|Zw|WI|Wy,s1=G|QU|Zu|YX|Wy,s2=G|c|Zm|WD|WT,s3=G|QR|Zf|Zs|Wp,s4=D|B|Zm|WY|JE,s5=vJ|O|Zw|YF|WJ,s6=D|m|Zm|WD|JT;_BK(7)f0=s0|YE|Yx|We|J0,f1=s0|YD|Ya|Yz|Wj,f2=s1|Z5|ZQ|Wz|JW,f3=s1|A|Z7|ZU|Ya|Jp,f4=s2|Za|YQ|W7|Wq,f5=s2|ZZ|Y6|Yh|JA,f6=s3|Z7|ZQ|Ym|Wn,f7=s3|Z5|ZU|Y2|JK,f8=s4|Ym|J5|Jb,f9=s4|Y2|Wo|Jo,fA=s5|ZF|WL|J2|JQ,fB=s5|ZC|YU|WG|JZ,fC=s6|Z2|Wg|J2|JK,fD=s6|Z3|YU|Wn|J1;_BF(14)_P7(0xd226009b,0xc3c400ed,0x471323fc,0x4a51363f,0xd9ab24b5,0xceb61c17,0xc32f0f33)}}}}if(!qF){{u32 s0=pU|D|B|t|Zm|JC,s1=QJ|Zm|W4|WD,s2=D|Zw|Y5|W4|WC,s3=vH|vJ|QG|WI|Wv,s4=qG|uJ|QH|WD|Wh,s5=D|a|Zu|YF|Wp,s6=D|d|Zw|WI|JS,s7=D|N|Zs|YL|JT,s8=G|E|Zm|Yf|JS;_BK(9)f0=s0|ZR|ZS|Y3|WN,f1=s0|A|ZI|ZT|Y2|WO,f2=s1|ZA|YD|W1|Jl,f3=s1|ZB|YE|YT|Ww,f4=s3|Y7|WF|JJ,f5=s3|Y4|WK|JL,f6=s4|YQ|YT|JI,f7=s4|Y6|W1|Wm,f8=s5|uM|QL|Za|Yr|Yx,f9=s5|vM|PL|ZZ|Y3|Yz,fA=s6|Z8|WN|Wa|JR,fB=s6|Z9|WO|WX|Wu,fC=s7|QD|Z1|ZT|Yq|JU,fD=s7|ZS|Yv|Wr|JV,fE=s8|ZS|Yl|J2|Jp,fF=s8|ZT|YU|Yj|JW,fG=s2|ZE|ZI|ZS|ZZ|JM;_BF(17)_P8(0x9f4bb670,0x466b8f69,0xd7f59d6a,0x41dfaa6e,0x4a78918c,0xd04ab78c,0x9e9da9cd,0x333954f)K1(G,0x696eaa47)}}}}if(qF){{u32 s0=vJ|Zr|YL|WT;_BK(1)f0=s0|Y7|W0|W8,f1=s0|Y4|Yy|W2;_BF(2)_P1(0x9ce086e8)}}}}}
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
LOCAL_NOINLINE u32 run_subwindow_r47(u32 sh,u32 sl,u32 sc_id){
const u32 c_r_base=g_c_CR_BASE,w17_c=s1(g_p0_w15)+g_p0_w10,w17_tgt=g_c_W17-w17_c;
const u32 w8=(u32)g_p2_win_lo,w9=(u32)(g_p2_win_lo>>32u),w10=(u32)g_p2_win_hi,w11=(u32)(g_p2_win_hi>>32u),w12=sh|((sl&0xffu)<<24u),w13=(sl>>8u)|((sc_id&0xffffu)<<16u),w14_hi=sc_id>>16u;
g_sub_n_acc=0ULL;g_sub_n_lo10=0ULL;g_sub_n_s2v_hi=0ULL;g_sub_n_k1562=0ULL;g_sub_n_w17=0u;
#define SR(W,K) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(W),(K));
#define B0S(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);SR(wt,kv)}while(0)
#define P2_LO10_BODY(LVAL) do{g_p2_cv_lo10=bool_inc19(g_p2_cv_lo10);u32 l=(LVAL),el=bool_add6(P.e_hi_lo6,l),eu_l=bool_add4_c(eu,el>>6u),mem=bool_r47_lo10_rec_m6(l,el,eu_l,P.e_mid0,p0_u,p1_c,K_sc),mv=mem&63u,em_lo6=(mem>>6u)&63u,cA10=(mem>>12u)&1u,cB10=(mem>>13u)&1u,w_hi=(mv<<16u)|(l<<22u)|(uh<<28u),a0=a0_lo|w_hi,e0=e0_lo|(em_lo6<<16u)|((el&63u)<<22u)|(eu_l<<28u);r47_r16_lo10_t ro=bool_r47_r16_lo10_hdr(a0,e0,w_hi,K_sc_32,AB,AxB,Fv,ExF,cA10,cB10);u32 w0_m=r47v6_minv_w0(ro.R);if(ro.par0==0u)r47v6_mlin_pb0(ro.R,w0_m);else r47v6_mlin_pb1(ro.R,w0_m);if(g_p2_s2_hit!=0u){g_p2_cv_k1562=bool_inc19(g_p2_cv_k1562);u32 w0_p=bool_add_hi16(w0_jo,w_hi);if(bool_r47_w17_kill(a0,e0,ro.R,w0_p,g_p2_s2_w1,c_r_base,cv1.w[0],cv1.w[1],cv1.w[2],cv1.w[4],cv_a2_k2_h,w17_tgt)){if(g_sub_n_w17<R47_SUB_CAP_W17){g_sub_n_w17++;if(confirm_candidate_r47(b0,cv1,w0_p,g_p2_s2_w1,w17_c))return 1u;}}}}while(0)
for(u32 st=0u;st<R47_SUB_TOP&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;st++){
for(u32 so=0u;so<R47_SUB_OUT&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;so++){
for(u32 si=0u;si<R47_SUB_IN&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s2v_hi<R47_SUB_CAP_S2V_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;si++){
u32 b0_0=g_coin0,b0_1=g_coin1,b0_2=g_coin2,b0_3=g_coin3,b0_4=g_coin4,b0_5=g_coin5,b0_6=g_coin6,b0_7=g_coin7,b0_8=w8,b0_9=w9,b0_10=w10,b0_11=w11,b0_12=w12,b0_13=w13,b0_14=w14_hi|(st<<6u)|((so&0xfffu)<<20u),b0_15=(so>>12u)|(si<<2u);
blk16_t b0;b0.w[0]=b0_0;b0.w[1]=b0_1;b0.w[2]=b0_2;b0.w[3]=b0_3;b0.w[4]=b0_4;b0.w[5]=b0_5;b0.w[6]=b0_6;b0.w[7]=b0_7;b0.w[8]=b0_8;b0.w[9]=b0_9;b0.w[10]=b0_10;b0.w[11]=b0_11;b0.w[12]=b0_12;b0.w[13]=b0_13;b0.w[14]=b0_14;b0.w[15]=b0_15;
u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
SR(b0_0,SHA256_K_0)SR(b0_1,SHA256_K_1)SR(b0_2,SHA256_K_2)SR(b0_3,SHA256_K_3)SR(b0_4,SHA256_K_4)SR(b0_5,SHA256_K_5)SR(b0_6,SHA256_K_6)SR(b0_7,SHA256_K_7)SR(b0_8,SHA256_K_8)SR(b0_9,SHA256_K_9)SR(b0_10,SHA256_K_10)SR(b0_11,SHA256_K_11)SR(b0_12,SHA256_K_12)SR(b0_13,SHA256_K_13)SR(b0_14,SHA256_K_14)SR(b0_15,SHA256_K_15)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45,w46;
B0S(SHA256_K_16,w16,b0_14,b0_9,b0_1,b0_0);B0S(SHA256_K_17,w17,b0_15,b0_10,b0_2,b0_1);B0S(SHA256_K_18,w18,w16,b0_11,b0_3,b0_2);B0S(SHA256_K_19,w19,w17,b0_12,b0_4,b0_3);B0S(SHA256_K_20,w20,w18,b0_13,b0_5,b0_4);B0S(SHA256_K_21,w21,w19,b0_14,b0_6,b0_5);B0S(SHA256_K_22,w22,w20,b0_15,b0_7,b0_6);B0S(SHA256_K_23,w23,w21,w16,b0_8,b0_7);
B0S(SHA256_K_24,w24,w22,w17,b0_9,b0_8);B0S(SHA256_K_25,w25,w23,w18,b0_10,b0_9);B0S(SHA256_K_26,w26,w24,w19,b0_11,b0_10);B0S(SHA256_K_27,w27,w25,w20,b0_12,b0_11);B0S(SHA256_K_28,w28,w26,w21,b0_13,b0_12);B0S(SHA256_K_29,w29,w27,w22,b0_14,b0_13);B0S(SHA256_K_30,w30,w28,w23,b0_15,b0_14);B0S(SHA256_K_31,w31,w29,w24,w16,b0_15);
B0S(SHA256_K_32,w32,w30,w25,w17,w16);B0S(SHA256_K_33,w33,w31,w26,w18,w17);B0S(SHA256_K_34,w34,w32,w27,w19,w18);B0S(SHA256_K_35,w35,w33,w28,w20,w19);B0S(SHA256_K_36,w36,w34,w29,w21,w20);B0S(SHA256_K_37,w37,w35,w30,w22,w21);B0S(SHA256_K_38,w38,w36,w31,w23,w22);B0S(SHA256_K_39,w39,w37,w32,w24,w23);
B0S(SHA256_K_40,w40,w38,w33,w25,w24);B0S(SHA256_K_41,w41,w39,w34,w26,w25);B0S(SHA256_K_42,w42,w40,w35,w27,w26);B0S(SHA256_K_43,w43,w41,w36,w28,w27);B0S(SHA256_K_44,w44,w42,w37,w29,w28);B0S(SHA256_K_45,w45,w43,w38,w30,w29);B0S(SHA256_K_46,w46,w44,w39,w31,w30);
state8_t cv1;cv1.w[0]=a+SHA256_IV_0;cv1.w[1]=b+SHA256_IV_1;cv1.w[2]=c+SHA256_IV_2;cv1.w[3]=d+SHA256_IV_3;cv1.w[4]=e+SHA256_IV_4;cv1.w[5]=f+SHA256_IV_5;cv1.w[6]=g+SHA256_IV_6;cv1.w[7]=h+SHA256_IV_7;
u32 c_t1_0=cv1.w[7]+S1(cv1.w[4])+CH(cv1.w[4],cv1.w[5],cv1.w[6])+SHA256_K_0,c_a0=c_t1_0+S0(cv1.w[0])+MAJ(cv1.w[0],cv1.w[1],cv1.w[2]),c_e0=cv1.w[3]+c_t1_0,w0_zero=0u-c_a0,E_z=c_e0+w0_zero,j_base=((E_z&0xffffu)<=0xff00u)?0u:256u,w0_0=w0_zero+j_base,E_0=c_e0+w0_0,e_mid0=(E_0>>16u)&63u;
if(e_mid0>8u&&e_mid0<56u)continue;
g_sub_n_acc=g_sub_n_acc+1ULL;
u32 mode=(e_mid0<=8u)?0u:1u,e_hi_seg=((E_0>>22u)+mode)&1023u,C_R=c_r_base+cv1.w[6]+SHA256_K_1,cv_a2_k2_h=g_c_A2-cv1.w[5]-SHA256_K_2,AB=cv1.w[0]&cv1.w[1],AxB=cv1.w[0]^cv1.w[1],Fv=cv1.w[5],ExF=cv1.w[4]^Fv;
r47v6_p2k6_t P=prep_p2_k6_cv1(e_mid0,e_hi_seg,mode);
g_p2_cv_lo10=0u;g_p2_cv_s2v_lo=1u;g_p2_cv_s2v_hi=0u;g_p2_cv_k1562=0u;
for(u32 jo=0u;jo<256u;jo++){
u32 a0_lo=j_base+jo,e0_lo=(E_0+jo)&0xffffu,mj_lo=(AB^(AxB&a0_lo))&0xffffu,ch_lo=(Fv^(ExF&e0_lo))&0xffffu,p0_c=bool_S0_64(a0_lo)&0x3ffu,p1_c=bool_S1_64(e0_lo)&0x3ffu,w0_jo=w0_0+jo,K_sc_32=C_R+mj_lo+ch_lo-w0_jo,K_sc=K_sc_32&0x3ffu;
for(u32 uh=0u;(uh&16u)==0u;uh=bool_inc5(uh)){
u32 p0_u=bool_xor4_sh6(p0_c,uh),eu=bool_add4(P.e_hi_top4,uh);
u64 eq64=bool_r47_k6_lo10_step(P,p0_u,p1_c,K_sc,eu);
u32 eq_lo=(u32)eq64,eq_hi=(u32)(eq64>>32u);
while(bool_ne32_0(eq_lo)){u32 lb=bool_ctz32_const(eq_lo);eq_lo=bool_clr_bit32(eq_lo,lb);P2_LO10_BODY(lb);}
while(bool_ne32_0(eq_hi)){u32 lb=bool_ctz32_const(eq_hi);eq_hi=bool_clr_bit32(eq_hi,lb);P2_LO10_BODY(lb|32u);}
}}
g_sub_n_lo10=g_sub_n_lo10+(u64)g_p2_cv_lo10;g_sub_n_s2v_hi=g_sub_n_s2v_hi+(u64)g_p2_cv_s2v_hi;g_sub_n_k1562=g_sub_n_k1562+(u64)g_p2_cv_k1562;
}}}
#undef P2_LO10_BODY
#undef B0S
#undef SR
return 0u;}
LOCAL_NOINLINE u32 run_window_r47(void){g_win_n_g1=0u;for(u32 sh=0u;sh<R47_P2_SUB_HI;sh++){for(u32 sl=0u;sl<R47_P2_SUB_LO;sl++){for(u32 sc_id=0u;sc_id<R47_P2_SUB_C;sc_id++){if(run_subwindow_r47(sh,sl,sc_id))return 1u;}}}return 0u;}
LOCAL_NOINLINE u32 phase2_online_r47(void){const u64 lim_hi=R47_G_WIN_HI,lim_lo=R47_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){g_p2_win_hi=hi;g_p2_win_lo=lo;if(run_window_r47())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}return 0u;}
u32 r47_p10_v6_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_ncores=0u;g_p1_found_core=0u;g_r47_found=0u;
if(!preprocess_select_path_and_witness())return 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r47();}
```

---

## Appendix F: Phase-1 & Phase-2 Sub-Window Census Audit (`H8-phase1-window-cap-census`, Whole-Unit `B_det` Reserves)

- **1. Phase-1 `131,072`-Outer Census (`r47_v2_p1_tight.log`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`) & `16,384`-Outer Lazy-`nw19` `XHI` Census (`r47_v6_p1_lazy_xor_audit.log`, `614f34e79b08b7bf2c6d8f825078a5b5650ec1acf52d627d568a8a1864e57eea`):** `u20/outer` mean `166,953.30` (`EB99_UCB=167,153.21 <= 170,000`; `v6` `166867.88`); `u19/outer` mean `228,407.41` (`EB99_UCB=228,703.99 <= 233,000`; `v6` `228286.54`); `xor/outer` mean **`81387.35`** (`UCB99=81533.38 <= 82349`, `Fano=793.158`, `max=159,870`); `eq19/outer` mean `0.252586` (`v6` `0.223633`).
- **2. Phase-2 `2.35B`-Draw Guard-Tree + Per-Bucket S2 Census (`r47_v6_p2_guard_tree_2p35b_audit.log`, `9224f75b6a87428522689a95b3f568127fe091466f19d985973c95462282ffec`):** `LO10/CV_1` mean `14332.76 (Fano=0.605, max=14,652)`; `S2V_HI/CV_1` mean `3723.76 (mean_s2v/lo10=3.897109, exact 2^22=3.899499, Fano=0.255, max_hi=3,815)`; `K1562/CV_1` mean `2446.32 (Fano=0.971, max=2,577, rat=1.000104)`.
- **3. Organizer-Run Census (`verify_r47_v6_h8_h10_census.py` — Enters No Bound):** `4,088` w21 calls (`2,143,289,344` leaves, `xor=164,574`, `trips_det=0/256`, `eq8_kat_ok=256/256`) + `16,384` live `lo10+K=1,562` samples (`S2V=67,384`, `K1562=2,766`). Trial 0: `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":169520,"u19_steps":230936,"xor_steps":82054,"eq19_hits":0,"lo10_samples":64,"mitm_s2v_trigs":230,"mitm_k1562_trigs":15,"eq8_kat_ok":1,"trips_det":0,"complete":1}`.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, 100% Whole-Unit `B_det` Reserves)

### G.1 Whole-Unit `B_det` Reserve Lemma & Conditional-Mean First-Hit Qualification (`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1/2 sub-window (`2^42` units) runs with ZERO per-outer / per-`CV_1` caps (`0` structural per-unit loss); every counter width (`bool_inc5/19/29/31`, `bool_add23_5`) strictly exceeds `B_det`. Conditioned on hitting unit `u*` (non-hit sibling mean `mu_cond <= mu/(1-m)`, `m <= 2^-174` under `H-PRG`), reserving `B_det` leaves sibling reserve `C_rem = C - B_det`:
- **Lemma G.1(1) (CP-Chernoff MGF Convexity, `0 <= Y_u <= B_det`):** `Pr[X^(-u*) >= C_rem] <= exp(-(C_rem/B_det)*ln(C_rem/mu_cond) + (C_rem - mu_cond)/B_det)`. All 9 bulk sub-window caps have exponents `>= 1154.1` and are reported as strictly positive log-scale bounds (`< 10^-X`, never `0.00e+00`): `P1_SUB_U20_CAP_HI`: `< 10^-1562`, `P1_SUB_U19_CAP_HI`: `< 10^-2182`, `P1_SUB_XOR_CAP_HI`: `< 10^-9830`, `P1_CAP_EQ19`: `< 10^-576`, `R47_SUB_CAP_ACC`: `< 10^-882`, `R47_SUB_CAP_LO10`: `< 10^-68,537`, `R47_SUB_CAP_S2V_HI`: `< 10^-89,873`, `R47_SUB_CAP_K1562`: `< 10^-40,208`, `R47_SUB_CAP_W17`: `< 10^-501`.
- **Lemma G.1(2) (`H4` Stage-Factor Markov):** `P1_CAP_EQ18=2^31` (`B_det=2^30, mu=256`) -> `<= 2^-22 = 2.39e-07` (`2x: 4.77e-07`); `P1_CAP_EQ17=2^31+1` (`B_det=2^31, mu<2^-23`) -> `<= 1.20e-07` (`2x: 2.39e-07`).

### G.2 Complete Table of All 13 Enforced Static Caps in `r47_p10_v6.c`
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
| `R47_SUB_CAP_S2V_HI` | `4,420,000,000,000,000` | `1,083,529` | `4,419,999,998,916,471` | G.1(1) `exp(-2.07e+05)` | `< 10^-89,873` | `< 10^-89,873` |
| `R47_SUB_CAP_K1562` | `2,870,000,000,000,000` | `262,144` | `2,869,999,999,737,856` | G.1(1) `exp(-9.26e+04)` | `< 10^-40,208` | `< 10^-40,208` |
| `R47_SUB_CAP_W17` | `80,000,000` | `262,144` | `79,737,856` | G.1(1) `exp(-1154)` | `< 10^-501` | `< 10^-501` |
| `R47_CAP_G1` | `3` | `1` | `2` | Pairwise-`H1` Markov `E[G1]/3` | `1.57e-25` | `3.14e-25` |
| `R47_MAX_CORES` | `1` | `1` | — | Deterministic structural zero (`H11`) | `0` | `0` |
| **Grand Fresh-Coin Cap-Loss** | **All 13 Caps** | **Whole-Unit** | — | **Sum (`mu_cond <= mu/(1-m)`)** | **`<= 3.58e-07`** | **`<= 7.16e-07`** |
