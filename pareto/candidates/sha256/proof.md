# Self-Contained Two-Phase `R47-P10 v5` (`p = 10` Zero-Bit `CV_1` Pin + Exhibited Zero-Hardcode Phase-0 + `25b-CG` Floating-`W[22]` `64`-Word `k6` & Dynamic `2q-SG` + Zero-RAM Boolean Wallace/CSA Phase-1 DFS + Zero-RAM Boolean 64-Lane Causal `lo10` (`K = 6, L = 56`) + Canonical `K = 1,562` `M_lin^(-1)` & Word-Parallel CSA `W[17]` Early-Kill Phase-2 Engine) on 47-Round SHA-256 (`time_log2 = 233.679272914497`, `memory_log2_bytes = 20`)

- **Target Profile & Attack Class:** `sha256-r47-prefix-v1` (unmodified 47-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` (`B_0 || M_L`, `B_0 || M_R`, 1024 bits). Evaluated **`time_log2 = board_score = 233.679272914497`** (`memory_log2_bytes = 20`) references `baseline_improved = sha256-r47-nominal-v2` (nominal-reference-only `128 b`) per profile schema, improving by **`-0.3155 b`** on our prior scored `R47 v4c` (`233.994802 b`) while remaining above the `128`-bit generic birthday collision bound and inside the `256`-bit digest space.
- **Probability Space (Fresh 256-Bit Input Coins & Non-Wrapping 256-Bit Counters):** For fixed target `sha256-r47-prefix-v1`, claimed `success_probability = 0.39` is over uniform fresh independent 256-bit input coins `(coins0..coins7)` passed to `u32 r47_p10_v5_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7)` (`g_coin0..7`, `768 g` billed in `top_level_dispatcher`) under `H1..H8, H10..H12`. Phase 1 expands `(coins, 256-bit counter)` via exhibited 64R `sha256_ctr_rng_256()` (`<= 2^221.0703 < 2^256` calls, zero wrap); Phase 2 places `coins` in `B_0[0..7]` with strictly injective 256-bit counter `B_0[8..15]` (`240` active bits, `<= 2^224.3392 < 2^240 < 2^256` calls, zero wrap) compressed via `compress47(IV, B_0)` (PRF heuristic `H-PRG` under `H1`). Public-seed runs are replication only and enter no bound.
- **Setup and Advice Accounting (Zero-Hardcoded-Target Exhibited Preprocessing + Uniform Design):** Generation of the path and witness constants is explicitly exhibited in freestanding C99 inside `preprocess_select_path_and_witness()` (Appendix A, zero hardcoded target literals, taking only public FIPS-180-4 primitives and writing `g_p0_*` consumed live downstream) and charged within the `preprocessing_log2 = 231.399525594324` resource bound and `B_TOTAL` at `B_P0_TOT = 452,847,700,910,366,496,502` gates (`p0_int32_*` + `p0_mem_read_ab16`/`p0_mem_write_ab16` + `preprocessing_path_witness_generation = 1,218,268,516,546,656` g, Tables 2.3B–2.3C); every runtime `S_24` core is generated online inside `phase1_collect_routeB_cores()` and charged in full inside `preprocessing_log2`. Operating solely on public FIPS-180-4 keeps the construction a uniform target-independent algorithm design with zero retained target-specific runtime material (`nonuniform_advice_log2_bytes = 0`; archival 288-core panel is offline verification evidence only).
- **Freestanding Compilation & Zero-RAM Phase 1/2:** `r47_p10_v5.c` (`255,366 B`, SHA-256 `1a42ac9845bc4ae90ec87f61f99846ed24384e608ce2bddba56ae6fd204c7a0d`) compiles cleanly with `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` (`nm -u` EMPTY, `0` varshifts, `0` multiplies, `0` signed ints, `0` `uint16_t`, `0` local arrays, `0 B` `.rodata*`/`.data`, unified peak **`1,043,223` B <= `1,048,576` B**, `memory_log2_bytes = 20`, `0` memory surcharge, `0 B` RAM tables across Phase 1 & Phase 2). Cap-loss budget `<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5` (`2x: <= 7.16e-07`). Single unit: `collision-gates-v3 / hashsmash-gate-ledger-v3`, `D_47 = 74,473`, `N_47 = 82,533`.

---

## 1. Unified Two-Phase Architecture (`R47 v5 FORTRESS-4B`, `lo10 + K = 1,562 + bool_w17`)

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — `B_pre = 2^231.399526 D_47`):** Identical to `R47 v4c`: runs up to `P1_G_WIN = 2791176852973258831766375083997721228` disjoint `2^100`-outer windows (`2^58` sub-windows x `2^42` outers), stopping on `C_1` (`M_max = 1`) via 14-level acyclic Boolean Wallace/CSA `dfs19_b0..dfs19_b28` (`95,809,839.8` g/outer).
2. **Phase 2 (`phase2_online_r47()`, Appendix A — `B_online = 2^233.346604 D_47`, `0 B` RAM):** Runs up to `R47_G_WIN = 6568743620562090318736079340478226` windows of `2^70` sub-windows x `2^42` keyed `compress47(IV, B_0)` `CV_1`s (`17/64` acc -> `14,680,064` draws/acc `CV_1`, expected `119 * 2^127` draws/win). Upgrades `R47 v4c` with: (i) **64-lane causal `lo10` (`R_16[0..9]==0`, `1/1024` density)** `bool_r47_k6_lo10_step` (`119 * 64 + 2 = 7,618 g / 3,584 draws = 2.126 g/dr`) + pure 1-bit Boolean `uh` loop (`bool_inc5/add4/xor4_sh6`, `0` stock ops); (ii) **exact 10-bit carry-skip** `bool_r47_r16_lo10_hdr` (`653 g` vs `795 g`) via `(cA10, cB10)` from `bool_r47_lo10_rec_m6` (`102 g`); (iii) **canonical `K = 1,562`** borrow set (ALL borrow vectors with `b[0..10]=0`, `<= 3` transitions on `[11..31]`, exact `2^22` census **`715,810 / 4,194,304`** = `715,810 / 2^32` per draw) via pure-`u32` `gmask64_t` `bool_r47_s1_lo10_pb0/1` (`<= 3,406 g`) & `r47v5_s2_pb0/1` (`hdr=136 g`, `grp<=209 g`, `bool_s0_61` `61 g` + stock `sub`/`eq`); and (iv) **inline pure Boolean `W[17]` early-kill** `bool_add_hi16` (`74 g`) + word-parallel CSA `bool_r47_w17_kill` (`2,328 g` vs `v4c` `7,968 g`), cutting Phase-2 work per `W[16]` match from `77,128.3 g` (`v4c`) to **`58,972.5` g (`9.8285` g/exp-draw, `-0.34 b` total!)**.

---

## 2. Exact Direct Gate Components & Gate-by-Gate 2-Input Boolean Lowerings (`13/13` Exhibited Derivations)

Every `direct_gate_components` ID in `gate-ledger.json` appears verbatim below (`AND`/`OR`/`XOR` = 1 g; `NOT`/wire/const-shift = 0 g; 1b MUX = `3 g`; `w`-bit write-enable = `3*w g`; 1-hot decode = `3 g/site`; universal `K_f`-site `LOCAL_NOINLINE` call-frame = `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f g/call`):

- `p1_ctrl_wb_frame_direct` = `2791176852973258831766375083997721228` * `59268760833785982513526458858099187161` = `3 * 822206528504988981247561474309619730 (dc) + 3 * 17461618332967646439139316317579905472 (wb) + 4417286249368076252365825482430611555 (call-frame mux)` g/win (Tables 2.4, 3.1, 3.2).
- `p1_bool_u20_dfs` = `2791176852973258831766375083997721228` * `7617818823440974430704672753466736640` = `217651966384027840877276364384763904 * (30 [bool_r47_u20_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 217651966384027840877276364384763904 * 35` g/win (Table 2.1).
- `p1_bool_u19_dfs` = `2791176852973258831766375083997721228` * `27150438930921358779028634700607389696` = `298356471768366579989325656050630656 * (86 [bool_r47_u19_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 298356471768366579989325656050630656 * 91` g/win (Table 2.1).
- `p1_bool_inc_hi` = `2791176852973258831766375083997721228` * `915420035146140704530695596806242304` = `16642979971496152487177813491712000 * 55 [bool_inc29] + 951469726310470100268724781056 * 59 [bool_inc31]` g/win (Table 2.1).
- `p1_bool_s01_wire` = `2791176852973258831766375083997721228` * `665222740446890351655231530140172288` = `2596148429267413814265248164610048 * 256 + 951160241300648755200000000000 * 640` g/win (Table 2.1).
- `p2_ctrl_wb_frame_direct` = `6568743620562090318736079340478226` * `22322282607799586580966457576255188412047` = `3 * 1366862534210331275449816884870972964888 (dc) + 3 * 5367921067775412479170929426993868970304 (wb) + 2117931801842355317104218640660662606471 (caller-side call-frame mux)` g/win (Tables 2.4, 4.1, 4.2; excludes `compress47_reg` internals).
- `p2_bool_k6_lo10` = `6568743620562090318736079340478226` * `43582763791733461803850673422336000000000` = `1379285190484151625790259200000000 * 1536 [prep_p2_k6_cv1] + 353097008763942816202306355200000000 * 128 [bool_S0_64+bool_S1_64] + 5649552140223085059236901683200000000 * (7618 [bool_r47_k6_lo10_step] + 63 [bool_ne64_0] + 4 [bool_xor4_sh6] + 14 [bool_add4] + 7 [bool_inc5]) = 1379285190484151625790259200000000 * 1536 + 353097008763942816202306355200000000 * 128 + 5649552140223085059236901683200000000 * 7706` g/win (Table 2.2).
- `p2_bool_lo10_hdr` = `6568743620562090318736079340478226` * `26652829826198909377331833917434830520320` = `19816230354051233737793185068724781056 * (243 [bool_ctz64_const] + 152 [bool_clr_bit64] + 35 [bool_inc19] + 27 [bool_add6] + 7 [bool_add4_c] + 102 [bool_r47_lo10_rec_m6] + 653 [bool_r47_r16_lo10_hdr] + 63 [gm.lo|gm.hi + bool_ne32_0] + 63 [bool_ne64_0]) = 19816230354051233737793185068724781056 * 1345` g/win (Table 2.2).
- `p2_bool_s1_k1562` = `6568743620562090318736079340478226` * `67494080585898502110923588344076604276736` = `19816230354051233737793185068724781056 * (40 [lits_and] + 2634 [cse_or] + 732 [grp_and]) = 19816230354051233737793185068724781056 * 3406` g/win (worst-case `max(pb0=3406, pb1=3374) = 3406`, Table 2.2).
- `p2_bool_s2_k1562` = `6568743620562090318736079340478226` * `20951875395946362716506700670754506145792` = `19078360591102851673153185068724781056 * (35 [bool_inc19] + 98 [df_xor] + 38 [d_lits_and]) + 70713136256390148981318782040072519680 * (179 [grp_or] + 31 [grp_and] + 1 [lfsr4] + 3 [eq4_1]) + 4712921750914891390570514560751501312 * 37 [bool_inc20] + 34463071010512846505238605998787133440 * (61 [bool_s0_61] + 1 [lfsr4] + 3 [eq4_1] + 1 [_w|=]) + 2296250734523071225498502824665808896 * 47 [bool_inc25] = 19078360591102851673153185068724781056 * 171 + 70713136256390148981318782040072519680 * 214 + 4712921750914891390570514560751501312 * 37 + 34463071010512846505238605998787133440 * 66 + 2296250734523071225498502824665808896 * 47` g/win (Table 2.2; `w0_full^K`, `bool_s0_61(_v)-_v`, and `==R` are billed in stock `p2_int32_xor`/`p2_int32_subtract`/`p2_int32_equal`).
- `p2_bool_w17_kill` = `6568743620562090318736079340478226` * `8257282108459725933229724492482291433472` = `3388297951768455450648225068724781056 * (35 [bool_inc19] + 74 [bool_add_hi16] + 469 [sa1] + 632 [se1] + 949 [w2] + 278 [s0+eq]) = 3388297951768455450648225068724781056 * 2437` g/win (Table 2.2).
- `preprocessing_path_witness_generation` = `1218268516546656` g = `3 * 52261543206718 (dc) + 3 * 337191188036608 (wb) + 49910322816678 (49 internal p0_* frames)` (Table 2.3B; combined with `p0_int32_*` & `p0_mem_*` = B_P0_TOT = 452,847,700,910,366,496,502 g (sum of 10-stage p0_* adder/XOR/AND/mux rows) in `preprocessing_log2` & `B_TOTAL`).
- `top_level_dispatcher` = `5009` g = `768 + 768 + 288 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5009` (Table 2.3).

### Table 2.1: Phase-1 2-Input Boolean Gate Lowering (`r47_p10_v5.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `bool_r47_u20_step` (`p1_bool_u20_dfs`) | `4*(2 XOR+2 AND+1 OR)+2 AND+2*(AND+XOR)` | `10 XOR+12 AND+8 OR` | **`30`** |
| `bool_r47_u19_step` (`p1_bool_u19_dfs`) | `2*12+2*12+6+8+10+1+13` | `38 XOR+35 AND+13 OR` | **`86`** |
| `bool_lfsr5` / `bool_eq5_1` | `x^5+x^3+1` / `==1` | `1` / `4` (`period=31`) | **`1 / 4`** |
| `bool_inc29` / `bool_inc31` (`p1_bool_inc_hi`) | Non-wrapping `(x+1)` (`2*n-3`) | `55` / `59` | **`55 / 59`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_s01_wire`) | Wire-rotation `ROTR` | `32*2 = 64` XOR | **`64`** |

### Table 2.2: Phase-2 `lo10 + K = 1,562 + bool_w17` 2-Input Boolean Gate Lowering (`r47_p10_v5.c`)
| Primitive | Exact Sub-Operations | Formula | Gates |
|---|---|---|---:|
| `prep_p2_k6_cv1` (`p2_bool_k6_lo10`) | `24` 64-bit bitwise ripple ops | `24*64 = 1,536` | **`1,536`** |
| `bool_r47_k6_lo10_step` (`p2_bool_k6_lo10`) | `119` 64-lane bitwise ops + `2` scalar XORs (`R[0..9]==0`, `L=56`) | `119*64+2 = 7,618` | **`7,618`** |
| `bool_xor4_sh6` / `bool_add4` / `bool_inc5` | `4` XOR / `1 HA+2 FA+1 XOR` / `2*5-3` | `4 / 14 / 7` | **`4 / 14 / 7`** |
| `bool_ctz64_const` / `bool_clr_bit64` (`p2_bool_lo10_hdr`) | `57 OR+186 MUX` / `24 dec+64+64` | `243 / 152` | **`243 / 152`** |
| `bool_add6` / `bool_add4_c` / `bool_r47_lo10_rec_m6` | `1 HA+5 FA` / `3 HA+1 XOR` / scalar causal `(m,em,cA10,cB10)` | `27 / 7 / 102` | **`27 / 7 / 102`** |
| `bool_r47_r16_lo10_hdr` (`p2_bool_lo10_hdr`) | `88 [S0/S1 hi22]+64 [mc_hi]+437 [CSA/rip 10..31]+8 [pmask]+56 [same]` | `88+64+437+8+56 = 653` | **`653`** |
| `bool_ne32_0` / `bool_ne64_0` | 32b OR-tree / 64b OR-tree | `31 / 63` (`gm.lo|gm.hi+ne32=63`) | **`31 / 63`** |
| `bool_r47_s1_lo10_pb0` / `pb1` (`p2_bool_s1_k1562`) | `40 AND+2634/2602 OR+732 AND` (`781` vecs, `49` grps) | `40+2634+732 = 3,406` | **`3,406`** |
| `r47v5_s2_pb0/1` header (`p2_bool_s2_k1562`) | `98 XOR [Minv_rem Paar]+38 AND [diff_hi10]` | `98+38 = 136` (`+35 inc19=171`) | **`136`** |
| `r47v5_s2_pb0/1` group (`p2_bool_s2_k1562`) | Worst-case 16-vec group (`179 OR+31 AND=210`)+`lfsr4(1)+eq4_1(3)` | `210+1+3 = 214` | **`214`** |
| `bool_s0_61` + `C(F,K)` tick (`p2_bool_s2_k1562`) | `29*2 + 3 = 61 [s0]` + `1 [lfsr4] + 3 [eq4_1] + 1 [_w|=]` (`^K`/`-`/`==` in stock `p2_int32_*`) | `61+1+3+1 = 66` | **`66`** |
| `bool_add_hi16` / `bool_r47_w17_kill` (`p2_bool_w17_kill`) | `2+70+2=74` / `469 [sa1]+632 [se1]+949 [w2]+278 [s0+eq]` (+`35` inc19) | `74 / 2,328` (`2,437` total) | **`74 / 2,328`** |
| `bool_inc19` / `bool_inc20` / `bool_inc25` | Half-adder ripple `2*n-3` (`> B_det`) | `35 / 37 / 47` | **`35 / 37 / 47`** |

### Table 2.3: Exact Lowering of `top_level_dispatcher` (`5,009` g)
| Lowered Operation (`r47_p10_v5_attack` + boundaries) | Basis | Gates |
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

### Table 2.3C: Phase-0 Stock 32-Bit & Addressed-Memory Categories (`SUM(p0_*)+preprocessing_path_witness_generation == B_P0_TOT`)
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
| **Phase-0 Grand Total (`B_P0_TOT`)** | — | — | **`452,847,700,910,366,496,502`** (`2^68.6176` g) |

- **Phase-0 `LOCAL_NOINLINE` callees (`49`):** `p0_popcnt32`, `p0_signed_from_mask`, `p0_init_lin_col`, `p0_init_lin`, `p0_prop_m`, `p0_gauss_pivot_step`, `p0_gauss_rref`, `p0_gauss_free_vec`, `p0_gauss_build_basis`, `p0_lin_comb`, `p0_gauss_base`, `p0_solve_ds_leaf`, `p0_solve_ds`, `p0_joint_load_eqs`, `p0_enum_joint_leaf`, `p0_enum_joint`, `p0_ht13_ins`, `p0_ht13_find`, `p0_tmp_ins`, `p0_collect_s1_leaf`, `p0_collect_s1`, `p0_derive_core_and_k6`, `p0_try_ok12`, `p0_try_k16`, `p0_try_img23`, `p0_check_d10_d11_d12`, `p0_scan_d15_for_hit`, `p0_ok12_has`, `p0_collect_ok12`, `p0_test_d16_d14`, `p0_fill_ht13_for_q17`, `p0_scan_d14_for_d16`, `p0_scan_d20_c19_pair`, `p0_filter_d16_hi`, `p0_scan_all_c19`, `p0_d20_has`, `p0_discover_s4_schedule`, `p0_echelon_insert`, `p0_echelon_clear_col`, `p0_extract_lsb_affine`, `p0_sort_u32`, `p0_sg_dp_step`, `p0_sg_count_2q`, `p0_sg_climb_pass`, `p0_sg_dp_tail`, `p0_find_min_w23`, `p0_k6_word`, `p0_eval_w22_core`, `p0_select_w22_ref`. **Phase-0 Variable-Indexed Bank (`1/1` mapped, `0` unmapped):** `g_p0_union`.

### Table 2.4: Disjoint Control/Write/Call-Frame Direct Components
| Direct Component | Per-Window Arithmetic Lowering | Per-Window Gates |
|---|---|---:|
| `p1_ctrl_wb_frame_direct` | `3*822,206,528,504,988,981,247,561,474,309,619,730 (dc) + 3*17,461,618,332,967,646,439,139,316,317,579,905,472 (wb) + 4,417,286,249,368,076,252,365,825,482,430,611,555 (25 Phase-1 callees)` | `59,268,760,833,785,982,513,526,458,858,099,187,161` |
| `p2_ctrl_wb_frame_direct` | `3*1,366,862,534,210,331,275,449,816,884,870,972,964,888 (dc) + 3*5,367,921,067,775,412,479,170,929,426,993,868,970,304 (wb) + 2,117,931,801,842,355,317,104,218,640,660,662,606,471 (8 Phase-2 callees, excl. compress47_reg internals)` | `22,322,282,607,799,586,580,966,457,576,255,188,412,047` |

- **Strictly Disjoint Partition:** All `85` `LOCAL_NOINLINE` call-frame events partition pairwise-disjointly (`3` top-level + `49` Phase-0 + `25` Phase-1 + `8` Phase-2); all `6` calls/win to `compress47_reg` are billed exclusively in `target_compressions` at `N_47 = 82,533` g/call.

---

## 3. Exact Phase-1 Accounting (`B_WIN_P1 = 121,453,400,911,073,899,566,560,138,686,806,107,942` g/win = `95,809,839.8` g/outer)

### Table 3.1: Phase-1 Per-`2^100`-Outer Window Breakdown (`2^58` x `2^42`, `+1` Loop-Term & `+B_det` Charged)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `619,007,800,305,061,251,495,493,650` | `2,475,880,226,162,727,539,057,887,680` | `0` | `158,001,289,254,162,018,386,244,019,907` |
| `D1_rng_sha256_ctr` | `1,267,650,600,228,229,401,496,703,205,376` | `6` | `512` | `0` | `181,211,920,953,225,621,173,355,219,911,704,576` |
| `D1a_outer_s24_init` | `1,267,650,600,228,229,401,496,703,205,376` | `8` | `3,200` | `0` | `47,814,512,990,008,584,795,054,148,203,577,344` |
| `D1b_w21_step2048` | `2,596,148,429,267,413,814,265,248,164,610,048` | `3` | `640` | `256` | `22,934,375,224,148,333,635,219,202,286,165,164,032` |
| `D1c_dfs_u20_step` | `217,651,966,384,027,840,877,276,364,384,763,904` | `1` | `5` | `35` | `11,535,554,218,353,475,566,495,647,312,392,486,912` |
| `D1d_dfs_u19_step` | `298,356,471,768,366,579,989,325,656,050,630,656` | `2` | `20` | `91` | `46,841,966,067,633,553,058,324,127,999,949,012,992` |
| `D1g_dfs_dyn_xor` | `258,004,219,076,197,210,433,301,010,217,697,280` | `0` | `32` | `0` | `33,024,540,041,753,242,935,462,529,307,865,251,840` |
| `D1e_dfs_inc29_hi` | `16,642,979,971,496,152,487,177,813,491,712,000` | `0` | `29` | `55` | `2,363,303,155,952,453,653,179,249,515,823,104,000` |
| `D1f_eq19_leaf_guard` | `951,469,726,310,470,100,268,724,781,056` | `2` | `95` | `59` | `872,497,739,026,701,081,946,420,624,228,352` |
| `D2_close_eq19_f18` | `951,160,241,300,648,755,200,000,000,000` | `4` | `960` | `640` | `12,234,774,183,850,244,938,137,600,000,000,000` |
| `D3_close_eq18_f17` | `618,970,019,642,690,137,449,562,112` | `12` | `1,280` | `0` | `9,262,267,373,933,215,216,795,247,443,968` |
| `D4_close_eq17_full` | `618,970,019,930,920,513,601,273,856` | `48,000` | `327,680` | `0` | `94,232,827,729,990,126,147,828,211,949,502,464` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`25` Callees)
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
| `inc_p1_u20_hi` | `62` | `0` | `0` | `7,019,804,415,032,935,290,168,756,880,277,504` | `186` | `1,305,683,621,196,125,963,971,388,779,731,615,744` | TICK_U20() across dfs19_b0..b28 (exact 62 static sites, W_a=0, W_r=0 -> 186 g/tick) |
| `inc_p1_u19_hi` | `76` | `0` | `0` | `9,623,175,556,463,217,197,009,056,611,434,496` | `228` | `2,194,084,026,873,613,520,918,064,907,407,065,088` | TICK_U19() across dfs19_b0..b28 (exact 76 static sites, W_a=0, W_r=0 -> 228 g/tick) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `288,230,376,151,711,744` | `99` | `28,534,807,239,019,462,656` | phase1_run_window (2^58 sub-windows of 2^42 outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores |
| `sha256_ctr_rng_256` | `1` | `0` | `256` | `1,267,650,600,228,229,401,496,703,205,376` | `771` | `977,358,612,775,964,868,553,958,171,344,896` | phase1_run_subwindow (Phase 1 ONLY, K_f=1, W_r=256 -> 771 g/call) |

### Table 3.3: Phase-1 Stock Integer Categories
| Ledger Category ID (`u64` variables/functions named) | Per-Win Count | Unit Cap | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `16,640,239,930,401,934,281,632,456,376,320,004` | `154` | `2,562,596,949,281,897,879,371,398,281,953,280,616` |
| `p1_int32_and` | `78,500,870,496,863,124,989,504,372,963,540,992` | `32` | `2,512,027,855,899,619,999,664,139,934,833,311,744` |
| `p1_int32_equal` | `25,711,198,978,577,907,601,030,460,211,204` | `63` | `1,619,805,535,650,408,178,864,918,993,305,852` |
| `p1_int32_not_equal` | `2,611,004,947,685,795,191,971,953,636,278,272` | `63` | `164,493,311,704,205,097,094,233,079,085,531,136` |
| `p1_int32_or` | `1,242,265,517,590,980,734,998,025,347,268,608` | `32` | `39,752,496,562,911,383,519,936,811,112,595,456` |
| `p1_int32_select` | `635,063,240,448,547,986,202,603,552,768` | `96` | `60,966,071,083,060,606,675,449,941,065,728` |
| `p1_int32_subtract` | `67,843,750,250,087,304,228,245,337,760,858,112` | `154` | `10,447,937,538,513,444,851,149,782,015,172,149,248` |
| `p1_int32_ucompare` | `5,204,345,490,333,725,612,520,389,530,877,953` | `125` | `650,543,186,291,715,701,565,048,691,359,744,125` |
| `p1_int32_xor` | `295,375,310,709,741,493,084,134,353,441,652,736` | `32` | `9,452,009,942,711,727,778,692,299,310,132,887,552` |
| `p1_int64_add` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; g_sub_u20_hi, g_sub_u19_hi in phase1_run_subwindow; g_sub_n_eq19 in dfs19_b28; lo, hi in phase1_collect_routeB_cores] | `8,557,373,327,679,846,509,248,944,013,314` | `314` | `2,687,015,224,891,471,803,904,168,420,180,596` |
| `p1_int64_equal` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; hi, lim_hi, lo in phase1_collect_routeB_cores] | `3,802,951,800,684,688,204,490,109,616,130` | `127` | `482,974,878,686,955,401,970,243,921,248,510` |
| `p1_int64_or` [u64: out.w0..w3 packing in sha256_ctr_rng_256] | `5,070,602,400,912,917,605,986,812,821,504` | `64` | `324,518,553,658,426,726,783,156,020,576,256` |
| `p1_int64_ucompare` [u64: g_sub_u20_hi, g_sub_u19_hi, g_sub_n_eq19 in phase1_run_subwindow & dfs19_b28; hi, lo, lim_hi, lim_lo in phase1_collect_routeB_cores] | `4,754,885,782,844,953,910,708,247,986,178` | `253` | `1,202,986,103,059,773,339,409,186,740,503,034` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`121,453,400,911,073,899,566,560,138,686,806,107,942`** (`x P1_G_WIN + B_P0_TOT = 338,997,921,337,870,774,016,320,471,140,317,785,270,671,706,508,180,327,540,255,407,510,159,289,278` g = `2^231.399526 D_47`) |

---

## 4. Exact Phase-2 Accounting (`B_WIN_P2_TOT = 198,995,726,242,216,986,707,669,661,163,217,033,380,147` g/win = `9.8285` g/exp-draw = `58,972.5` g/`W[16]`-match)

### Table 4.1: Phase-2 Per-`119*2^127`-Draw Window Breakdown (Disjoint From `target_compressions`)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `36,350,515,057,654,601,122,008,004,575,625,234` | `10,141,823,847,403,350,635,225,190,236,288` | `0` | `9,606,883,170,962,932,274,647,913,316,554,377,119` |
| `A2a_b0_raw_cv1` | `5,192,296,858,534,827,628,530,496,329,220,096` | `12` | `4,096` | `0` | `619,773,322,222,151,165,051,914,163,841,027,538,944` |
| `A2b_acc_cv1_prep` | `1,379,285,190,484,151,625,790,259,200,000,000` | `6` | `1,088` | `1,536` | `12,763,905,152,740,339,145,063,058,636,800,000,000` |
| `A2c_jo_prep` | `353,097,008,763,942,816,202,306,355,200,000,000` | `2` | `384` | `128` | `1,035,986,623,713,408,222,737,566,846,156,800,000,000` |
| `A3a_k6_lo10_uh` | `5,649,552,140,223,085,059,236,901,683,200,000,000` | `2` | `13` | `7,706` | `43,789,678,638,869,132,294,145,224,946,483,200,000,000` |
| `A3b_lo10_hit_hdr` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `3` | `83` | `1,345` | `31,765,417,257,544,127,681,682,475,665,165,824,032,768` |
| `A3b_s1_k1562_eval` | `19,816,230,354,051,233,737,793,185,068,724,781,056` | `0` | `0` | `3,406` | `67,494,080,585,898,502,110,923,588,344,076,604,276,736` |
| `A3c_s2_hdr` | `19,078,360,591,102,851,673,153,185,068,724,781,056` | `51` | `84` | `171` | `10,989,135,700,475,242,563,736,234,599,585,473,888,256` |
| `A3d_s2_grp` | `70,713,136,256,390,148,981,318,782,040,072,519,680` | `3` | `5` | `214` | `16,829,726,429,020,855,457,553,870,125,537,259,683,840` |
| `A3d_s2g_hi` | `4,712,921,750,914,891,390,570,514,560,751,501,312` | `0` | `20` | `37` | `457,153,409,838,744,464,885,339,912,392,895,627,264` |
| `A3e_s2_chk` | `34,463,071,010,512,846,505,238,605,998,787,133,440` | `3` | `37` | `66` | `14,991,435,889,573,088,229,778,793,609,472,403,046,400` |
| `A3e_s2c_hi` | `2,296,250,734,523,071,225,498,502,824,665,808,896` | `0` | `25` | `47` | `280,142,589,611,814,689,510,817,344,609,228,685,312` |
| `A4a_k1562_w17_kill` | `3,388,297,951,768,455,450,648,225,068,724,781,056` | `2` | `32` | `2,437` | `8,602,888,499,540,108,389,195,843,449,492,219,101,184` |
| `A4b_confirm_full` | `94,447,329,657,392,904,273,920,000,000` | `34` | `3,840` | `0` | `4,705,743,752,849,944,062,543,790,080,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### Table 4.2: Phase-2 `LOCAL_NOINLINE` Caller-Side Call-Frame Accounting (`8` Callees)
| Callee | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r47v5_s2_pb0 / r47v5_s2_pb1` | `1` | `128` | `0` | `19,078,360,591,102,851,673,153,185,068,724,781,056` | `3` | `57,235,081,773,308,555,019,459,555,206,174,343,168` | run_subwindow_r47 (mutually exclusive 1 call to r47v5_s2_pb0 or r47v5_s2_pb1 per S1 hit, K_f=1, W_r=0 -> 3 g/call) |
| `inc_p2_s2g_hi` | `98` | `0` | `0` | `4,712,921,750,914,891,390,570,514,560,751,501,312` | `294` | `1,385,598,994,768,978,068,827,731,280,860,941,385,728` | r47v5_s2_pb0 (49 sites) + r47v5_s2_pb1 (49 sites) = 98 static sites -> 294 g/tick |
| `inc_p2_s2c_hi` | `98` | `0` | `0` | `2,296,250,734,523,071,225,498,502,824,665,808,896` | `294` | `675,097,715,949,782,940,296,559,830,451,747,815,424` | r47v5_s2_pb0 (49 sites) + r47v5_s2_pb1 (49 sites) = 98 static sites -> 294 g/tick |
| `confirm_candidate_r47` | `1` | `1120` | `32` | `94,447,329,657,392,904,273,920,000,000` | `99` | `9,350,285,636,081,897,523,118,080,000,000` | run_subwindow_r47 (K_f=1, W_r=32 -> 99 g/call) |
| `compress47_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r47 (hl, hr; caller-side frame only; body billed in target_compressions) |
| `run_subwindow_r47` | `1` | `96` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | run_window_r47 (2^70 sub-windows of 2^42 raw B_0) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 |

- **Phase-2 `LOCAL_NOINLINE` callees (`8`):** `r47v5_s2_pb0`, `r47v5_s2_pb1`, `inc_p2_s2g_hi`, `inc_p2_s2c_hi`, `confirm_candidate_r47`, `compress47_reg`, `run_subwindow_r47`, `run_window_r47`.

### Table 4.3: Phase-2 Stock Integer & Target-Compression Categories
| Ledger Category ID (`u64` variables/functions named; `compress47_reg` excluded) | Per-Win Count | Unit Cap | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `4,523,274,947,557,046,617,617,853,755,357,659,136` | `154` | `696,584,341,923,785,179,113,149,478,325,079,506,944` |
| `p2_int32_and` | `3,892,289,407,339,201,746,495,465,379,103,506,432` | `32` | `124,553,261,034,854,455,887,854,892,131,312,205,824` |
| `p2_int32_equal` | `34,463,071,199,407,505,820,024,414,546,627,133,440` | `63` | `2,171,173,485,562,672,866,661,538,116,437,509,406,720` |
| `p2_int32_not_equal` | `2,077,841,252,462,643,894,026,240,000,003` | `63` | `130,903,998,905,146,565,323,653,120,000,189` |
| `p2_int32_or` | `2,705,201,774,869,395,099,695,555,284,368,883,733` | `32` | `86,566,456,795,820,643,190,257,769,099,804,279,456` |
| `p2_int32_select` | `13,143,164,098,037,958,508,641,511,058,440,192` | `96` | `1,261,743,753,411,644,016,829,585,061,610,258,432` |
| `p2_int32_subtract` | `34,829,316,472,425,288,093,952,193,204,565,573,632` | `154` | `5,363,714,736,753,494,366,468,637,753,503,098,339,328` |
| `p2_int32_ucompare` | `737,673,465,341,143,793,362,408,043,437,883,393` | `125` | `92,209,183,167,642,974,170,301,005,429,735,424,125` |
| `p2_int32_xor` | `37,127,098,254,659,281,069,520,451,958,036,496,408` | `32` | `1,188,067,144,149,096,994,224,654,462,657,167,885,056` |
| `p2_int64_add` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k1562 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47] | `8,275,711,142,904,909,754,741,555,200,000,002` | `314` | `2,598,573,298,872,141,662,988,848,332,800,000,628` |
| `p2_int64_equal` [u64: hi, lim_hi, lo in phase2_online_r47] | `2` | `127` | `254` |
| `p2_int64_ucompare` [u64: g_sub_n_acc, g_sub_n_lo10, g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k1562 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47] | `31,157,584,335,130,491,375,120,574,096,343,042` | `253` | `7,882,868,836,788,014,317,905,505,246,374,789,626` |
| `target_compressions` (`compress47_reg`, billed exclusively here) | `6` | `82,533` | `495,198` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`198,995,726,242,216,986,707,669,661,163,217,033,380,147`** (`x R47_G_WIN = 1,307,151,907,272,682,977,282,235,225,847,316,169,463,833,270,920,109,899,703,403,201,868,234,179,222` g = `2^233.346604 D_47`) |

- **Grand Total Reconciliation (`B_TOTAL`):** `B_P0_TOT (452,847,700,910,366,496,502) + P1_G_WIN (2791176852973258831766375083997721228) * B_WIN_P1 (121,453,400,911,073,899,566,560,138,686,806,107,942) + R47_G_WIN (6568743620562090318736079340478226) * B_WIN_P2_TOT (198,995,726,242,216,986,707,669,661,163,217,033,380,147) + top_level_dispatcher (5,009)` = **`1,646,149,828,610,553,751,298,555,696,987,633,954,734,504,977,428,290,227,243,658,609,378,393,473,509` gates** => `time_log2 = 233.679272914497`.

---

## 5. Differential Mechanism, `H4 = 217.509570 b`, Live `2.35B`-Draw `lo10 + K = 1,562` Audit, `288`-Core Panel, `sha256-r31` Calibration, & Replication Checks

### 5.1 Differential Mechanism & Schedule S4 Fiber Cardinalities (`S_32 -> Round 32 -> S_33 -> S_47`)
Schedule `S4` (`p=10`, `K=32`, `Q=14`, `b=31`, `25b-CG` Floating-`W[22]` `k6` + dynamic `2q-SG(W[23]')`) yields deterministic `r=24`, 7-step convergence to `dS_32=(0..0, 80000000_x)`, Round-32 cancel (`dW[32]=2^31`), and 14 quiet rounds (`S_33..S_47`). Online `base_pin_f = (715810 / 2^32) * (190464 * 0.125 / 2^224) = 1.471776232060e-67` (`222.011624 b`, exact `2^22` `lo10` `K=1,562` census) x `prod_i = R(c_i)*p_fl(c_i)` (`mean = 2^-23.995704`); Phase-1 8-eq chain `H4_EXACT_8EQ = 215.678072 b`.
```text
ML[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 280452db 701f973f 5094126f 325c2418 06f39d52 fcd45c93
MR[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 49a3ae25 3d10c222 232e0100 8432247d 90f19e3b 92a3c0e3
dW[0..9]=0, W10=280452db(dW=219f5b4a), W11=701f973f(dW=ccf12ae3), W22=116030aa(k6,dW=eeffe000), W23=2c8a5d18(2q-SG,dW=80000000), dW[24..31]=0, dW[32]=80000000, dW[33..46]=0
S_24 -> r=24 -> dA_24=80000000, dE_24=0 -> r=25..31 -> S_32=(0..0, 80000000) -> r=32 cancel -> S_33^L==S_33^R -> S_47^L==S_47^R
```

### 5.2 Declared `H4_r47_v5 = 217.509570 b` (`H4-phase1-core`, `FORTRESS-4B`) & Fixed-Bound Sensitivity
Charging exact 8-eq S4 (`215.678072 b`) + `96x2,048` (`211.1B`-leaf, `6a32f9135ce51f2d2ad0966a4cfc8b14655e5f48a63765fa8d8eebbb929e1e0a`) full-32b `eq19` assay (`49,863/49,152`, `rat=1.014465`) + `1.6T` `L7 eq12` Wilson99 (`+0.831498 b`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec` -> `H4_BASE_B = 216.509570 b`) + declared floor `rho_chain_eff >= 0.50` (`+1.000000 b`) gives **`H4_r47_v5 = 217.509570 b`** (`lam_LCB = 11.800000`, `P(N >= 1) >= 0.999992495442`).

**Table 5.1A — `H4` Transfer Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`):**
| `H4` Scenario (`Delta_P1` Above `216.5096 b`) | True `H4` | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`216.2945 b`) | `216.2945 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.4994 b` |
| `1.6T L7 W99` Baseline (`216.5096 b`) | `216.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.5225 b` |
| **SUBMITTED FLOOR (`rho_chain_eff=0.50`, `+1.0000 b`, `lam_LCB=11.8000`)** | `217.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.6793 b` |
| **FORTRESS-4B stress (`+4.0000 b` above baseline)** | `220.5096 b` | `0.4004` | `0.4210` | `0.4907` | `PASS >= 0.39` | `234.9671 b` |
| **Crossing `p_os99_288 < 0.39` (`+4.0851 b`, exact `+4.0846 b`)** | `220.5947 b` | `0.3899` | `0.4100` | `0.4779` | `BELOW-0.39` | `235.0250 b` |
| **Crossing `p_os99_strat < 0.39` (`+4.2357 b`, exact `+4.2352 b`)** | `220.7453 b` | `0.3708` | `0.3899` | `0.4544` | `BELOW-0.39` | `235.1302 b` |
| Severe stress `rho_chain_eff=1/32` (`+5.0000 b`) | `221.5096 b` | `0.2708` | `0.2848` | `0.3319` | `BELOW-0.39` | `235.7110 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Sensitivity (FIXED `P1_G_WIN` & `R47_G_WIN`):**
| Online Departure | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `233.6793 b` |
| Online `-0.2500 b` (`0.841x`) | `0.4603` | `0.4877` | `0.5731` | `0.4458` | `PASS >= 0.39` | `233.8812 b` |
| Online `-0.5000 b` (`0.707x`) | `0.4050` | `0.4320` | `0.5102` | `0.3923` | `PASS >= 0.39` | `234.0895 b` |
| **Just past `p_os99_288 < 0.39` (`-0.5718 b`, exact `-0.5713 b`)** | `0.3899` | `0.4166` | `0.4925` | `0.3776` | `BELOW-0.39` | `234.1504 b` |
| **Just past `p_os99_strat < 0.39` (`-0.7003 b`, exact `-0.6998 b`)** | `0.3638` | `0.3899` | `0.4612` | `0.3523` | `BELOW-0.39` | `234.2605 b` |
| Online `-1.0000 b` (`0.500x`) | `0.3077` | `0.3318` | `0.3917` | `0.2980` | `BELOW-0.39` | `234.5225 b` |
| Drop all 8 public-seed runs (`H12`, `0.0000 b`) | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `233.6793 b` |

### 5.3 Live Compiled-C99 `2.35B`-Draw `lo10 + K = 1,562` Audit (`H1`/`H2`), `288`-Core Panel (`H3`/`H5`/`H6`), & Exact `H11` Composition
- **Exact `2^22` Census + `2.35B`-Draw (`160` Real Acc `CV_1`s x `14,680,064` Draws = `2,348,810,240` Draws) Live `lo10 + K = 1,562` Audit (Receipt `72f4f2d77ac2e19b8430209be18bb4599d54dc90acf9721a5f66010f56c83226`):**
  1. **Exact `2^22 = 4,194,304` Census (`R[0..9]==0`):** `ex_s1 = 4,036,811 (0.96245074)`, `ex_s2g = 14,942,625 (3.56259942)`, **`ex_k1562 = 715,810 (0.17066240 -> 715,810 / 2^32 = 1.666625e-4 / draw)`**, `ex_bad = 0`, `fn_miss = 0 / 7,497`.
  2. **58.7M-Draw Brute-Force `lo10` KAT:** `bf_lo10 = kat_lo10 = 57,344`, `fn_lo10 = 0`, `fp_lo10 = 0`, `bad_r16 = 0`.
  3. **2.35B-Draw Census (`582` raw -> `160` acc `CV_1`s):** `LO10 = 2,293,477 (p=0.000976442 vs 1/1024, mean=14,334.2, Fano=0.506, max=14,689)`; `S1 = 2,207,557 (0.962537)`; `S2G = 8,172,122 (e=3.563202)`; `S2C_HI = 262,728 (e=1.718317)`; `K1562 = 391,697 (mean=2,448.1, Fano=0.880, max=2,569, p_K|lo10=0.17078741 vs 0.17066240, rat=1.000732)`; `W[17]'` bit uniformity (`391,697` hits): `max_|z| = 3.3762`.
- **Participant-Run Archival `288`-Core (`3 x 96`) 47R FIPS-180-4 Panel (`H3`/`H5`/`H6`, `r47_v2_panel288.jsonl` `6c7bcea8aade5b4603ebfd087f9cffc302159cff888df13f93e2765b761de921`, canonical SHA-256 `b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`):** Consecutive `cid=0..287`, `288/288` retained, `0` dropped; Phase 0 derives zero-magic anchor `(0x000d0000, 0x00050000)` (`|2q-SG|=196,608 > SG_REF=190,464`, conservatively scored at `190,464`, transfer declared under `H6`). `32,363` 47R tail hits (`bad0=0, berr=0`, `p_fl=2^-28.187867`, `R_mean=18.280979`, `prod_mean=2^-23.995704`, Cohorts `2^-23.9949/2^-24.0066/2^-24.0123 b`, `P(F_32|47R)=0.123073`, `ANOVA F=0.2890`, `TOST90=0.052711 b < 0.060 b`). Pooled `B_g=1.0` **`p_eb99_bg1=0.636267`**, `n=288` Order-Stat 99% LCB **`p_os99_288=0.519210`**, stratified **`p_os99_strat=0.545938`**, cohort LCBs **`[0.596782, 0.502866, 0.557018]`** (`>> 0.39`). **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.
- **Single-Core `M_max=1` `H11` Composition:** `p_win >= 4.227607429257e-36 >= 11.800000/P1_G_WIN`, `P(N>=1) >= 1 - exp(-lam_LCB) = 0.999992495442` (`P(N=0) <= 7.505e-06`), `P(coll) >= (1 - exp(-lam_LCB))*E[g_1(C_1)] - EPS_CAP_TOTAL` (`<= 3.58e-07 << 5e-5`).

Raw verbatim `288`-core panel receipt (`N_0=131072, BF1=262144, denom=34359738368`, triples `sum_sg_64/fl_r47/fl_f32`, SHA-256 `b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`):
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

### 5.5 Eight Pure-Python Deterministic Public-Seed Experiments (`H12-public-seed-replication`, `65,155 B <= 65,536 B`, Byte-Identical x2, `0.0000 b` Sensitivity — Enters No Bound)
Verbatim Trial-0 observations under `sha256-r47-prefix-v1` (`target_config_sha256=226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`):
1. `r47-p10-v5-consistency` (`7d4907742eefabdeded4ee37be2e200a0e2749804fed845044199254c257a83c`, H11 `160/256`): `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":0,"complete":1,"sched7_ok":7,"f21_f20_f19_ok":1,"f18_to_f14_ok":1,"f13_f12_cnt":36,"f10_f11_k6_ok":1,"h4_exact_b":215.678072,"g_k6_lo10":7618,"g_w17_kill":2328,"bern_u20_e3":3.6,"bern_k1562_e4":9.26,"all_kat_ok":1}`
2. `r47-p10-v5-fips-s33-witness` (`b70d6d041f8544853dda5a880ffa15da161e8cf511dd90c825472ce07348b944`, 8b `21` pairs, `backsolve=21/21`): `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":527,"p2_prefix_hits":128,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. `r47-p10-v5-h1h2-h3-smc` (`46c7629caab9168556f55d251ab55c71f725cbf1f490b75098157017a615534a`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":1,"smc_f32_47r":0,"smc_pool_b":28.0,"h1_col24":105,"h1_hit16":2,"h1_hit12":18,"h2_m17_cnt":1169,"h2_f32_cnt":4019,"h2_joint_cnt":159,"h2_exp_prod":143.38,"h2_cp99_rat_lo":1.025,"complete":1}`
4. `r47-p10-v5-h4-eq19-live` (`6f704e8908d1f26d9955a29ef51ee7b313e3aa0594891f275f43f407299fb6b3`, `4,336` outers/arm, `lo6 rho=1.01493`, `lo8 rho=0.99908`): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":988,"q_lo6":1018,"rho_lo6":0.97053,"lcb99_lo6":0.87546,"prod_lo8":244,"q_lo8":236,"rho_lo8":1.0339,"lcb99_lo8":0.83638,"n_bridge_fail":0,"complete":1}`
5. `r47-p10-v5-iv-to-s10-binding` (`b373a47787a3e718b04af098dbeed6a06453f3abac08f9ab1a635e078a02171d`, `8,192/8,192` `lo10+K=1,562` binding): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k1562_rec_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `r47-p10-v5-h6-panel-provenance` (`54bd37fb1ec0e1e4c132fb2558e72dd2f9eb0a9f4814e4e3c65ac5bd70ce35b2`, 255-trial two-arm `A:0/510` vs `R:2/496`, `biject_err=0`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.51921,"p_os99_strat":0.545938,"p_eb99_bg1":0.636267,"coh_min_p_os99":0.502866,"anova_F":0.289013,"tost90_b":0.052711,"f32_given_47r":0.123073,"live_cores":6,"live_r47_hits":3,"live_biject_err":0,"live_p_mean_e9":7.335956,"complete":1}`
7. `r47-p10-v5-h8-h10-census` (`190df1c635f78d424594cd42a42e150be0a9c566fa6c676a35024e289bc54689`, `4,088` w21, `u20=385,008`, `u19=523,160`, `S1=15,807/16,384`, `K1562=2,800/16,384`, `trips_det=0/256`): `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":217168,"u19_steps":293782,"eq19_hits":0,"lo10_samples":64,"mitm_s1_trigs":61,"mitm_k1562_trigs":12,"eq8_kat_ok":1,"trips_det":0,"complete":1}`
8. `r47-p10-v5-h1-gen-balance` (`e4fcf97c9bdfc42e8bd3607135f358e68d7448ce7fe85af23a7a574aeaeff44f`): `{"n_p1":1024,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":112,"max_bit_dev":0.04395,"max_pair_dev":0.03869,"col16":1,"col24":0,"bal_eps_b":0.1327,"bal_margin_rem_b":2.3673,"bal_bound_ok":1}`

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build (Participant-Run):** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r47_p10_v5.c` -> `PASS`; `nm -u` EMPTY; `objdump -d`: `0` varshifts; `0 B` `.rodata*`/`.data`; `0` local arrays; max fn stack `3,840` B, deepest acyclic chain `max(P0=1,656, P1=8,856, P2=5,096)` B.
- **Live Compiled C KAT:** `P0_DERIVED ca=000d0000 ce=00050000 w22=51c124be w23=ab504340 sg=196608 dt=1.9227 || LIVE_R47_V5_C_KAT_PASS p0_zero_magic=1 p0_dt=1.923s w17_5k_hit_miss=0 lo10_29M_hits=28714 k1562_hits=4839 fn_10k=0`.
```text
r47_p10_v5.o  :
section                 size   addr
.text                 769559      0
.data                      0      0
.bss                  263392      0
.comment                  39      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1033022
```
| `.bss` Region (`r47_p10_v5.o`) | Exact Bytes |
|---|---:|
| Single fixed Phase-0 union bank (`g_p0_union[65536]`, `256 KiB`, `ab=16`, billed in `p0_mem_read_ab16`/`p0_mem_write_ab16`) | `262,144` B |
| Phase-0 derived runtime scalars (`g_p0_*`) | `536` B |
| Coins `g_coin0..7` (`32 B`) + 256-bit CTR `g_rng_ctr_0..3` (`32 B`) | `64` B |
| Single-core registers `g_c_*` + `g_ncores`, `g_p1_found_core` | `104` B |
| Phase-1 outer/DFS scalars `g_p1_*`, `g_o_*` | `120` B |
| Phase-1/2 cap/status counters + output buffers `g_r47_out_m0/m1[128]` | `420` B |
| ELF alignment padding | `4` B |
| **Total `.bss` (Phase 1/2 `0 B` RAM tables)** | **`263,392` B** |

- **Unified Peak Memory (which counts the live scalar register working state in the bytes):** `text = 769,591` B + `data = 0` B + `bss = 263,392` B + stack-and-live-state `10,240` B (`9,880 <= 10,240` B) = **`1,043,223` B (1018.8 KiB) `<= 1,048,576` B** (`5,353` B headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47 v5 (Schedule S4 FORTRESS-4B, Zero-Hardcoded-Target Exhibited Phase-0 + Zero-RAM Phase 1/2 lo10+K=1562+bool_w17): D_47=74473, N_47=82533, M_proc=1, B_P0_TOT=452847700910366496502 (preprocessing_path_witness_generation=1218268516546656), P1_WIN=2^100, P1_G_WIN=2791176852973258831766375083997721228, B_WIN_P1=121453400911073899566560138686806107942, B_pre=338997921337870774016320471140317785270671706508180327540255407510159289278 (2^231.399526 D_47), R47_G_WIN=6568743620562090318736079340478226, WIN_P2_EXP_DRAWS=119*2^127, CAP_G1=3, target_compressions=39412461723372541912416476042869356, B_WIN_P2_TOT=198995726242216986707669661163217033380147, B_online=1307151907272682977282235225847316169463833270920109899703403201868234179222 (2^233.346604 D_47), top_level_dispatcher=5009, B_TOTAL=1646149828610553751298555696987633954734504977428290227243658609378393473509, time_log2=233.679272914497, memory_log2_bytes=20 (1043223 B <= 1048576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean circuit basis (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g, w-bit write-enable=3*w g, 1-hot decode=3g/site, universal K_f-site LOCAL_NOINLINE call frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call; Phase-0 addressed_memory_caps (width=32, address_bits=16, single fixed bank g_p0_union[65536]): read=3*32*65535=6291360g, write=2*65535+3*32*65536=6422526g.
[LEDGER-CITE:PREPROC_PATH_SETUP] Exhibited zero-hardcoded-target preprocess_select_path_and_witness(void) under enforced bounds (P0_CAP_SOLVE_CALLS=1,048,576, P0_CAP_JOINT_CALLS=65,536, P0_CAP_COLLECT_CALLS=64, P0_CAP_D13_HITS=16, P0_CAP_SG_CALLS=16,384, P0_BT_SOLVE_MAX=4,096+1, P0_PROP_MAX=64+1, P0_HT_N=16,384+1, P0_HT_PROBE_MAX=64+1): preprocessing_path_witness_generation = 3*52261543206718 (dc) + 3*337191188036608 (wb) + 49910322816678 (49 internal p0_* frames) = 1218268516546656 g (decode + mux); total B_P0_TOT = 452847700910366496502 g (sum of 10-stage p0_* adder/XOR/AND/mux rows) summed into preprocessing_log2 & B_TOTAL.
[LEDGER-CITE:TARGET_COMP] Phase-2 target_compressions = 2 * R47_CAP_G1 (6) * R47_G_WIN (6568743620562090318736079340478226) = 39412461723372541912416476042869356 exact compress47_reg calls billed exclusively at N_47=82533 g/call (0 compress47_reg internals in p2_*).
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
[LEDGER-CITE:P1_int32_add] Phase-1 per-window int32_add = 16640239930401934281632456376320004 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=154.
[LEDGER-CITE:P1_int32_and] Phase-1 per-window int32_and = 78500870496863124989504372963540992 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=32.
[LEDGER-CITE:P1_int32_equal] Phase-1 per-window int32_equal = 25711198978577907601030460211204 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=63.
[LEDGER-CITE:P1_int32_not_equal] Phase-1 per-window int32_not_equal = 2611004947685795191971953636278272 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=63.
[LEDGER-CITE:P1_int32_or] Phase-1 per-window int32_or = 1242265517590980734998025347268608 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=32.
[LEDGER-CITE:P1_int32_select] Phase-1 per-window int32_select = 635063240448547986202603552768 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=96.
[LEDGER-CITE:P1_int32_subtract] Phase-1 per-window int32_subtract = 67843750250087304228245337760858112 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=154.
[LEDGER-CITE:P1_int32_ucompare] Phase-1 per-window int32_ucompare = 5204345490333725612520389530877953 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=125.
[LEDGER-CITE:P1_int32_xor] Phase-1 per-window int32_xor = 295375310709741493084134353441652736 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=32.
[LEDGER-CITE:P1_int64_add] Phase-1 per-window int64_add = 8557373327679846509248944013314 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=314.
[LEDGER-CITE:P1_int64_equal] Phase-1 per-window int64_equal = 3802951800684688204490109616130 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=127.
[LEDGER-CITE:P1_int64_or] Phase-1 per-window int64_or = 5070602400912917605986812821504 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=64.
[LEDGER-CITE:P1_int64_ucompare] Phase-1 per-window int64_ucompare = 4754885782844953910708247986178 x P1_G_WIN (2791176852973258831766375083997721228), unit_cap=253.
[LEDGER-CITE:P2_int32_add] Phase-2 per-window int32_add = 4523274947557046617617853755357659136 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_and] Phase-2 per-window int32_and = 3892289407339201746495465379103506432 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_equal] Phase-2 per-window int32_equal = 34463071199407505820024414546627133440 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 per-window int32_not_equal = 2077841252462643894026240000003 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_or] Phase-2 per-window int32_or = 2705201774869395099695555284368883733 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_select] Phase-2 per-window int32_select = 13143164098037958508641511058440192 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=96 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_subtract] Phase-2 per-window int32_subtract = 34829316472425288093952193204565573632 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 per-window int32_ucompare = 737673465341143793362408043437883393 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=125 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_xor] Phase-2 per-window int32_xor = 37127098254659281069520451958036496408 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_add] Phase-2 per-window int64_add = 8275711142904909754741555200000002 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=314 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_equal] Phase-2 per-window int64_equal = 2 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=127 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 per-window int64_ucompare = 31157584335130491375120574096343042 x R47_G_WIN (6568743620562090318736079340478226), unit_cap=253 (excluding compress47_reg internals).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v5.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 1a42ac9845bc4ae90ec87f61f99846ed24384e608ce2bddba56ae6fd204c7a0d` (`255,366` bytes).

```c
/* r47_p10_v5.c: freestanding pure-FIPS R=47 v5 attack (single bank g_p0_union[65536], lo10+K=1562+bool_w17) */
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
#define P1_G_WIN_HI 151310000389243031ULL
#define P1_G_WIN_LO 1417421799334933132ULL
#endif
#define P1_OUT_BDET_U20_HI 321369122u
#define P1_OUT_BDET_U19_HI 328292286u
#define P1_OUT_BDET_EQ19 1073741824u
#define P1_OUT_BDET_EQ18 1073741824u
#define P1_OUT_BDET_EQ17 2147483648u
#ifndef P1_SUB_U20_CAP_HI
#define P1_SUB_U20_CAP_HI 24354838709677419ULL
#define P1_SUB_U19_CAP_HI 33387096774193548ULL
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
#define R47_G_WIN_HI 356092305195685ULL
#define R47_G_WIN_LO 15069214310852501266ULL
#endif
#define R47_CV_BDET_ACC 1u
#define R47_CV_BDET_LO10 262144u
#define R47_CV_BDET_S1 262144u
#define R47_CV_BDET_S2G_HI 856338u
#define R47_CV_BDET_S2C_HI 27297929u
#define R47_CV_BDET_K1562 262144u
#define R47_CV_BDET_W17 262144u
#ifndef R47_SUB_CAP_ACC
#define R47_SUB_CAP_ACC 1168300000000ULL
#define R47_SUB_CAP_LO10 16785000000000000ULL
#define R47_SUB_CAP_S1 16160000000000000ULL
#define R47_SUB_CAP_S2G_HI 3992000000000000ULL
#define R47_SUB_CAP_S2C_HI 1945000000000000ULL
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
ALWAYS_INLINE u32 bool_inc20(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;
b=(x>>19u)&1u;o|=(b^c)<<19u;return o;}
ALWAYS_INLINE u32 bool_inc25(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;b=(x>>19u)&1u;o|=(b^c)<<19u;c&=b;b=(x>>20u)&1u;o|=(b^c)<<20u;c&=b;
b=(x>>21u)&1u;o|=(b^c)<<21u;c&=b;b=(x>>22u)&1u;o|=(b^c)<<22u;c&=b;b=(x>>23u)&1u;o|=(b^c)<<23u;c&=b;
b=(x>>24u)&1u;o|=(b^c)<<24u;return o;}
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
static u64 g_sub_u20_hi,g_sub_u19_hi,g_sub_n_eq19;
static u32 g_outer_u20_lo,g_outer_u20_hi,g_outer_u19_lo,g_outer_u19_hi,g_outer_n_eq19,g_sub_n_eq18,g_sub_n_eq17;
static u64 g_p2_win_hi,g_p2_win_lo,g_sub_n_acc,g_sub_n_lo10,g_sub_n_s1,g_sub_n_s2g_hi,g_sub_n_s2c_hi,g_sub_n_k1562;
static u32 g_sub_n_w17,g_win_n_g1,g_p2_cv_lo10,g_p2_cv_s1,g_p2_cv_s2g_lo,g_p2_cv_s2g_hi,g_p2_cv_s2c_lo,g_p2_cv_s2c_hi,g_p2_cv_k1562,g_p2_s2_hit,g_p2_s2_w1;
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
#define TICK_U20() do{g_outer_u20_lo=bool_lfsr5(g_outer_u20_lo);if(bool_eq5_1(g_outer_u20_lo))inc_p1_u20_hi();}while(0)
#define TICK_U19() do{g_outer_u19_lo=bool_lfsr5(g_outer_u19_lo);if(bool_eq5_1(g_outer_u19_lo))inc_p1_u19_hi();}while(0)
#define U20B(K,S,W) bool_r47_u20_step((S),bit_at((W),K),bit_at(g_o_c16L,K),bit_at(g_o_c16R,K),bit_at(g_o_c12L,K),bit_at(g_o_c12R,K),bit_at(g_o_ne18L,K),bit_at(g_o_ne18R,K),bit_at(g_o_aaL,K),bit_at(g_o_axL,K),bit_at(g_o_aaR,K),bit_at(g_o_axR,K))
#define U19B(K,S,H,W,O) bool_r47_u19_step((S),(H),bit_at((W),K),bit_at(g_o_c15L,K),bit_at(g_o_c15R,K),bit_at(g_o_ngL,K),bit_at(g_o_ngR,K),bit_at(g_o_e17L,K),bit_at(g_o_e17R,K),bit_at(g_o_a13L,K),bit_at(g_o_a13R,K),bit_at(g_o_bd,K),(O))
#define S19(K) if(ok){TICK_U20();TICK_U19();u20_half_t hn=U20B(K,cur,nw20);ucs19_t nx;if(U19B(K,cur,hn,nw19,&nx))cur=nx;else ok=0u;}
LOCAL_NOINLINE void dfs19_b28(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(28u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(28u,st,h0,nw19,&cur)){u32 ok=1u;S19(29u)S19(30u)S19(31u)if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}}}}{u32 nw20=(w20^g_p0_f20_v9);TICK_U20();u20_half_t h0=U20B(28u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(28u,st,h0,nw19,&cur)){u32 ok=1u;S19(29u)S19(30u)S19(31u)if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}}}}}
LOCAL_NOINLINE void dfs19_b19(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(19u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(19u,st,h0,nw19,&cur)){u32 ok=1u;S19(20u)S19(21u)S19(22u)S19(23u)S19(24u)S19(25u)S19(26u)S19(27u)if(ok)dfs19_b28(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v8);TICK_U20();u20_half_t h0=U20B(19u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(19u,st,h0,nw19,&cur)){u32 ok=1u;S19(20u)S19(21u)S19(22u)S19(23u)S19(24u)S19(25u)S19(26u)S19(27u)if(ok)dfs19_b28(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b16(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(16u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(16u,st,h0,nw19,&cur)){u32 ok=1u;S19(17u)S19(18u)if(ok)dfs19_b19(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v8);TICK_U19();ucs19_t cur;if(U19B(16u,st,h0,nw19,&cur)){u32 ok=1u;S19(17u)S19(18u)if(ok)dfs19_b19(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b15(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(15u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(15u,st,h0,nw19,&cur)){dfs19_b16(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v7);TICK_U19();ucs19_t cur;if(U19B(15u,st,h0,nw19,&cur)){dfs19_b16(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v7);TICK_U20();u20_half_t h0=U20B(15u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(15u,st,h0,nw19,&cur)){dfs19_b16(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v7);TICK_U19();ucs19_t cur;if(U19B(15u,st,h0,nw19,&cur)){dfs19_b16(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b13(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(13u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(13u,st,h0,nw19,&cur)){u32 ok=1u;S19(14u)if(ok)dfs19_b15(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v6);TICK_U20();u20_half_t h0=U20B(13u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(13u,st,h0,nw19,&cur)){u32 ok=1u;S19(14u)if(ok)dfs19_b15(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b12(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(12u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(12u,st,h0,nw19,&cur)){dfs19_b13(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v6);TICK_U19();ucs19_t cur;if(U19B(12u,st,h0,nw19,&cur)){dfs19_b13(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b11(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(11u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(11u,st,h0,nw19,&cur)){dfs19_b12(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v5);TICK_U19();ucs19_t cur;if(U19B(11u,st,h0,nw19,&cur)){dfs19_b12(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b8(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(8u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(8u,st,h0,nw19,&cur)){u32 ok=1u;S19(9u)S19(10u)if(ok)dfs19_b11(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v5);TICK_U20();u20_half_t h0=U20B(8u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(8u,st,h0,nw19,&cur)){u32 ok=1u;S19(9u)S19(10u)if(ok)dfs19_b11(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b6(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(6u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(6u,st,h0,nw19,&cur)){u32 ok=1u;S19(7u)if(ok)dfs19_b8(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v4);TICK_U20();u20_half_t h0=U20B(6u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(6u,st,h0,nw19,&cur)){u32 ok=1u;S19(7u)if(ok)dfs19_b8(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b5(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(5u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(5u,st,h0,nw19,&cur)){dfs19_b6(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v4);TICK_U19();ucs19_t cur;if(U19B(5u,st,h0,nw19,&cur)){dfs19_b6(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v3);TICK_U20();u20_half_t h0=U20B(5u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(5u,st,h0,nw19,&cur)){dfs19_b6(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v4);TICK_U19();ucs19_t cur;if(U19B(5u,st,h0,nw19,&cur)){dfs19_b6(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b3(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(3u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(3u,st,h0,nw19,&cur)){u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v3);TICK_U19();ucs19_t cur;if(U19B(3u,st,h0,nw19,&cur)){u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v2);TICK_U20();u20_half_t h0=U20B(3u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(3u,st,h0,nw19,&cur)){u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v3);TICK_U19();ucs19_t cur;if(U19B(3u,st,h0,nw19,&cur)){u32 ok=1u;S19(4u)if(ok)dfs19_b5(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b2(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(2u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(2u,st,h0,nw19,&cur)){dfs19_b3(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v2);TICK_U19();ucs19_t cur;if(U19B(2u,st,h0,nw19,&cur)){dfs19_b3(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b1(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(1u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(1u,st,h0,nw19,&cur)){dfs19_b2(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v1);TICK_U19();ucs19_t cur;if(U19B(1u,st,h0,nw19,&cur)){dfs19_b2(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v1);TICK_U20();u20_half_t h0=U20B(1u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(1u,st,h0,nw19,&cur)){dfs19_b2(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v1);TICK_U19();ucs19_t cur;if(U19B(1u,st,h0,nw19,&cur)){dfs19_b2(nw20,nw19,cur);}}}}
LOCAL_NOINLINE void dfs19_b0(u32 w20,u32 w19,ucs19_t st){{u32 nw20=w20;TICK_U20();u20_half_t h0=U20B(0u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(0u,st,h0,nw19,&cur)){dfs19_b1(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v0);TICK_U19();ucs19_t cur;if(U19B(0u,st,h0,nw19,&cur)){dfs19_b1(nw20,nw19,cur);}}}{u32 nw20=(w20^g_p0_f20_v0);TICK_U20();u20_half_t h0=U20B(0u,st,nw20);{u32 nw19=w19;TICK_U19();ucs19_t cur;if(U19B(0u,st,h0,nw19,&cur)){dfs19_b1(nw20,nw19,cur);}}{u32 nw19=(w19^g_p0_f19_v0);TICK_U19();ucs19_t cur;if(U19B(0u,st,h0,nw19,&cur)){dfs19_b1(nw20,nw19,cur);}}}}
#undef S19
#undef U19B
#undef U20B
#undef TICK_U19
#undef TICK_U20
LOCAL_NOINLINE u32 phase1_run_subwindow(void){
const u32 A23=g_p0_ring_ca+g_p0_w23_ref,E23=g_p0_ring_ce+g_p0_w23_ref,KW23L=SHA256_K_23+g_p0_w23_ref,KW23R=SHA256_K_23+(g_p0_w23_ref+B31_DK),KW22L=SHA256_K_22+g_p0_w22_ref,KW22R=SHA256_K_22+(g_p0_w22_ref+g_p0_dw22),K21R=SHA256_K_21+g_p0_dw21,K20R=SHA256_K_20+g_p0_dw20,K19R=SHA256_K_19+g_p0_dw19,u0_clr=~(g_p0_core_xa|g_p0_cg25_mask_u0),u0_set=g_p0_core_xa|g_p0_cg25_val_u0,u1_clr=~g_p0_core_m_a22,u2_clr=~(g_p0_core_m_e23|g_p0_cg25_mask_u2),u3_clr=~g_p0_core_m_e22;
g_sub_u20_hi=0ULL;g_sub_u19_hi=0ULL;g_sub_n_eq19=0ULL;g_sub_n_eq18=0u;g_sub_n_eq17=0u;
for(u32 sup=0u;sup<P1_WIN_SUPER&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;sup++){
for(u32 blk=0u;blk<P1_WIN_BLOCKS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;blk++){
for(u32 tr=0u;tr<P1_WIN_TRIALS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;tr++){
u256_t rv=sha256_ctr_rng_256();u32 u0=(u32)rv.w0,u1=(u32)(rv.w0>>32u),u2=(u32)rv.w1,u3=(u32)(rv.w1>>32u),u4=(u32)rv.w2,u5=(u32)(rv.w2>>32u),A22=(u0&u0_clr)|u0_set,db=u1&u1_clr,AL21=db|g_p0_core_a1_22,AR21=db|g_p0_core_a2_22,gb=u2&u2_clr,EL22=gb|g_p0_core_e1_23|g_p0_cg25_val_u2,ER22=gb|g_p0_core_e2_23|g_p0_cg25_val_u2,hb=u3&u3_clr,EL21=hb|g_p0_core_m_e22,ER21=hb,ER20=u4|g_p0_cg25_mask_u4,EL20=ER20+g_p0_core_de21,AL20=u5,AR20=AL20^B31_DK;
u32 a23s=A23-S0(A22),T1_23_L=a23s-MAJ(A22,AL21,AL20),T1_23_R=a23s-MAJ(A22,AR21,AR20),AL19=E23-T1_23_L,AR19=E23-T1_23_R,EL19=T1_23_L-S1(EL22)-CH(EL22,EL21,EL20)-KW23L,ER19=T1_23_R-S1(ER22)-CH(ER22,ER21,ER20)-KW23R,T1_22_L=A22-(S0(AL21)+MAJ(AL21,AL20,AL19)),T1_22_R=A22-(S0(AR21)+MAJ(AR21,AR20,AR19)),AL18=EL22-T1_22_L,AR18=ER22-T1_22_R,EL18=T1_22_L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L,ER18=T1_22_R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R,T1_21_L=AL21-(S0(AL20)+MAJ(AL20,AL19,AL18)),T1_21_R=AR21-(S0(AR20)+MAJ(AR20,AR19,AR18)),AL17=EL21-T1_21_L,AR17=ER21-T1_21_R,cEL17=T1_21_L-S1(EL20)-CH(EL20,EL19,EL18)-SHA256_K_21,cER17=T1_21_R-S1(ER20)-CH(ER20,ER19,ER18)-K21R;
u32 T1_20_L=AL20-(S0(AL19)+MAJ(AL19,AL18,AL17)),T1_20_R=AR20-(S0(AR19)+MAJ(AR19,AR18,AR17)),AL16=EL20-T1_20_L,AR16=ER20-T1_20_R,T1_19_L=AL19-(S0(AL18)+MAJ(AL18,AL17,AL16)),T1_19_R=AR19-(S0(AR18)+MAJ(AR18,AR17,AR16)),AL15=EL19-T1_19_L,AR15=ER19-T1_19_R,T1_18_L=AL18-(S0(AL17)+MAJ(AL17,AL16,AL15)),T1_18_R=AR18-(S0(AR17)+MAJ(AR17,AR16,AR15)),AL14=EL18-T1_18_L,AR14=ER18-T1_18_R,T1_17_L=AL17-(S0(AL16)+MAJ(AL16,AL15,AL14)),T1_17_R=AR17-(S0(AR16)+MAJ(AR16,AR15,AR14)),EL16_cL=T1_20_L-S1(EL19)-(EL19&EL18)-SHA256_K_20,ne19L=~EL19,EL16_cR=T1_20_R-S1(ER19)-(ER19&ER18)-K20R,ne19R=~ER19,T1_19_cL=T1_19_L-S1(EL18)-SHA256_K_19,T1_19_cR=T1_19_R-S1(ER18)-K19R,T1_16_cL=AL16-S0(AL15)-(AL15&AL14),a1514xL=AL15^AL14,T1_16_cR=AR16-S0(AR15)-(AR15&AR14),a1514xR=AR15^AR14,rhs_c=(T1_18_R-T1_18_L)-g_p0_dw18-g_p0_dw10-(AR14-AL14);
g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_AL15=AL15;g_p1_AR15=AR15;g_p1_T18L=T1_18_L;g_p1_T18R=T1_18_R;g_p1_T17L=T1_17_L;g_p1_T17R=T1_17_R;g_o_ne18L=~EL18;g_o_ne18R=~ER18;g_o_ngL=S0(AL14)-AL15;g_o_ngR=S0(AR14)-AR15;g_outer_u20_lo=1u;g_outer_u20_hi=0u;g_outer_u19_lo=1u;g_outer_u19_hi=0u;g_outer_n_eq19=0u;ucs19_t st0={0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,1u,0u};
for(u32 i21=0u;i21<2048u;i21++){
u32 w21=g_p0_f21_base^(((i21>>0u)&1u)?g_p0_f21_b0:0u)^(((i21>>1u)&1u)?g_p0_f21_b1:0u)^(((i21>>2u)&1u)?g_p0_f21_b2:0u)^(((i21>>3u)&1u)?g_p0_f21_b3:0u)^(((i21>>4u)&1u)?g_p0_f21_b4:0u)^(((i21>>5u)&1u)?g_p0_f21_b5:0u)^(((i21>>6u)&1u)?g_p0_f21_b6:0u)^(((i21>>7u)&1u)?g_p0_f21_b7:0u)^(((i21>>8u)&1u)?g_p0_f21_b8:0u)^(((i21>>9u)&1u)?g_p0_f21_b9:0u)^(((i21>>10u)&1u)?g_p0_f21_b10:0u),EL17=cEL17-w21,ER17=cER17-w21,AL13=EL17-T1_17_L,AR13=ER17-T1_17_R,T1_16_L=T1_16_cL-(a1514xL&AL13),T1_16_R=T1_16_cR-(a1514xR&AR13),c16L=EL16_cL-(ne19L&EL17),c16R=EL16_cR-(ne19R&ER17);
g_p1_w21=w21;g_p1_T16L=T1_16_L;g_p1_T16R=T1_16_R;g_o_c16L=c16L;g_o_c16R=c16R;g_o_c12L=c16L-T1_16_L;g_o_c12R=c16R-T1_16_R;g_o_c15L=T1_19_cL-(EL18&EL17);g_o_c15R=T1_19_cR-(ER18&ER17);g_o_aaL=AL14&AL13;g_o_axL=AL14^AL13;g_o_aaR=AR14&AR13;g_o_axR=AR14^AR13;g_o_e17L=EL17;g_o_e17R=ER17;g_o_a13L=AL13;g_o_a13R=AR13;g_o_bd=rhs_c+(bool_S1_64(EL17)-bool_S1_64(ER17))+(bool_S0_64(AR13)-bool_S0_64(AL13));
dfs19_b0(g_p0_f20_base,g_p0_f19_base,st0);if(g_p1_found_core!=0u)return 1u;}
g_sub_u20_hi=g_sub_u20_hi+(u64)g_outer_u20_hi;g_sub_u19_hi=g_sub_u19_hi+(u64)g_outer_u19_hi;}}}return 0u;}
LOCAL_NOINLINE u32 phase1_run_window(void){for(u32 sa=0u;sa<P1_WIN_SUB_A;sa++){for(u32 sb=0u;sb<P1_WIN_SUB_B;sb++){for(u32 sc=0u;sc<P1_WIN_SUB_C;sc++){if(phase1_run_subwindow())return 1u;}}}return 0u;}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){if(phase1_run_window())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}return (g_ncores>0u)?1u:0u;}
typedef struct { u64 e_l3, e_l4, e_l5, ce28; u32 e_mid0, e_hi_lo6, e_hi_top4, mode; } r47v5_p2k6_t;
typedef struct { u32 R, ws, par0; } r47_r16_lo10_t;
typedef struct { u32 lo, hi; } gmask64_t;
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
ALWAYS_INLINE u32 bool_s0_61(u32 x){return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 bool_ne32_0(u32 x){u32 a=x|(x>>16u);a|=a>>8u;a|=a>>4u;a|=a>>2u;return (a|(a>>1u))&1u;}
ALWAYS_INLINE u32 bool_ne64_0(u64 x){return bool_ne32_0((u32)x|(u32)(x>>32u));}
ALWAYS_INLINE u32 bool_add4(u32 a,u32 b){u32 s0,c0,s1,c1,s2,c2,s3;B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);s3=((a>>3u)^(b>>3u)^c2)&1u;return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);}
#define F32(A,B,C,S,K,O,I) B_FA(bit_at(A,I),bit_at(B,I),(C),(S),(K));(O)|=shl_at(S,I);
ALWAYS_INLINE u32 bool_add_hi16(u32 a,u32 b){u32 o=a&0xffffu,s,c;B_HA((a>>16u)&1u,(b>>16u)&1u,s,c);o|=s<<16u;F32(a,b,c,s,c,o,17u)F32(a,b,c,s,c,o,18u)F32(a,b,c,s,c,o,19u)F32(a,b,c,s,c,o,20u)F32(a,b,c,s,c,o,21u)F32(a,b,c,s,c,o,22u)F32(a,b,c,s,c,o,23u)F32(a,b,c,s,c,o,24u)F32(a,b,c,s,c,o,25u)F32(a,b,c,s,c,o,26u)F32(a,b,c,s,c,o,27u)F32(a,b,c,s,c,o,28u)F32(a,b,c,s,c,o,29u)F32(a,b,c,s,c,o,30u)o|=(((a>>31u)^(b>>31u)^c)&1u)<<31u;return o;}
ALWAYS_INLINE u32 bool_xor4_sh6(u32 p,u32 u){return (p&0x3fu)|(((p>>6u)^u)<<6u);}
ALWAYS_INLINE u32 bool_add6(u32 a,u32 b){u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);B_FA((a>>3u)&1u,(b>>3u)&1u,c2,s3,c3);B_FA((a>>4u)&1u,(b>>4u)&1u,c3,s4,c4);B_FA((a>>5u)&1u,(b>>5u)&1u,c4,s5,c5);return s0|(s1<<1u)|(s2<<2u)|(s3<<3u)|(s4<<4u)|(s5<<5u)|(c5<<6u);}
ALWAYS_INLINE u32 bool_add4_c(u32 a,u32 c){u32 s0,c0,s1,c1,s2,c2,s3;B_HA(a&1u,c,s0,c0);B_HA((a>>1u)&1u,c0,s1,c1);B_HA((a>>2u)&1u,c1,s2,c2);s3=((a>>3u)&1u)^c2;return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);}
ALWAYS_INLINE u32 bool_ctz64_const(u64 x){u32 lo=(u32)x,hi=(u32)(x>>32u);u32 b5=(~bool_ne32_0(lo))&1u;u32 m5=b5?~0u:0u;u32 v1=(m5&(hi^lo))^lo;u32 t16=v1&0xffffu;t16|=t16>>8u;t16|=t16>>4u;t16|=t16>>2u;u32 b4=(~(t16|(t16>>1u)))&1u;u32 m4=b4?0xffffu:0u;u32 v2=(m4&((v1>>16u)^(v1&0xffffu)))^(v1&0xffffu);u32 t8=v2&0xffu;t8|=t8>>4u;t8|=t8>>2u;u32 b3=(~(t8|(t8>>1u)))&1u;u32 m3=b3?0xffu:0u;u32 v3=(m3&((v2>>8u)^(v2&0xffu)))^(v2&0xffu);u32 t4=v3&0xfu;t4|=t4>>2u;u32 b2=(~(t4|(t4>>1u)))&1u;u32 m2=b2?0xfu:0u;u32 v4=(m2&((v3>>4u)^(v3&0xfu)))^(v3&0xfu);u32 b1=(~(v4|(v4>>1u)))&1u;u32 m1=b1?3u:0u;u32 v5=(m1&((v4>>2u)^(v4&3u)))^(v4&3u);u32 b0=(~v5)&1u;return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u);}
ALWAYS_INLINE u64 bool_clr_bit64(u64 x,u32 idx){u32 b0=idx&1u,b1=(idx>>1u)&1u,b2=(idx>>2u)&1u,b3=(idx>>3u)&1u,b4=(idx>>4u)&1u,b5=(idx>>5u)&1u;u32 a0=(~b1)&(~b0)&1u,a1=(~b1)&b0,a2=b1&(~b0)&1u,a3=b1&b0;u32 lo8=((~b2)&a0)|(((~b2)&a1)<<1u)|(((~b2)&a2)<<2u)|(((~b2)&a3)<<3u)|((b2&a0)<<4u)|((b2&a1)<<5u)|((b2&a2)<<6u)|((b2&a3)<<7u);u32 c0=(~b4)&(~b3)&1u,c1=(~b4)&b3,c2=b4&(~b3)&1u,c3=b4&b3;u32 h0=(~b5)&c0,h1=(~b5)&c1,h2=(~b5)&c2,h3=(~b5)&c3,h4=b5&c0,h5=b5&c1,h6=b5&c2,h7=b5&c3;u64 m=(h0?(u64)lo8:0ULL)|(h1?((u64)lo8<<8u):0ULL)|(h2?((u64)lo8<<16u):0ULL)|(h3?((u64)lo8<<24u):0ULL)|(h4?((u64)lo8<<32u):0ULL)|(h5?((u64)lo8<<40u):0ULL)|(h6?((u64)lo8<<48u):0ULL)|(h7?((u64)lo8<<56u):0ULL);return x&(~m);}
#undef F32
ALWAYS_INLINE r47v5_p2k6_t prep_p2_k6_cv1(u32 e_mid0,u32 e_hi_seg,u32 mode){const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL,L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 el=e_hi_seg&63u,et=(e_hi_seg>>6u)&15u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 c1=L0&W64(el>>0u),bp_t1=L1^W64(el>>1u),c2=(L1&W64(el>>1u))|(bp_t1&c1),bp_t2=L2^W64(el>>2u),c3=(L2&W64(el>>2u))|(bp_t2&c2),bp_t3=L3^W64(el>>3u),e3=bp_t3^c3,c4=(L3&W64(el>>3u))|(bp_t3&c3),bp_t4=L4^W64(el>>4u),e4=bp_t4^c4,c5=(L4&W64(el>>4u))|(bp_t4&c4),bp_t5=L5^W64(el>>5u),e5=bp_t5^c5,c6=(L5&W64(el>>5u))|(bp_t5&c5);
#undef W64
r47v5_p2k6_t P;P.e_l3=e3;P.e_l4=e4;P.e_l5=e5;P.ce28=c6;P.e_mid0=e_mid0;P.e_hi_lo6=el;P.e_hi_top4=et;P.mode=mode;return P;}
ALWAYS_INLINE u64 bool_r47_k6_lo10_step(r47v5_p2k6_t P,u32 p0_u,u32 p1_c,u32 K_sc,u32 eu){
const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL;
const u64 L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;
u32 de=P.e_mid0;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 e28=P.ce28^W64(eu>>0u),c29=P.ce28&W64(eu>>0u);
u64 e29=c29^W64(eu>>1u),c30=c29&W64(eu>>1u);
u64 e30=c30^W64(eu>>2u),c31=c30&W64(eu>>2u);
u64 e31=c31^W64(eu>>3u);
u64 S0_0=L0^W64(p0_u>>0u),S1_0=P.e_l3^W64(p1_c>>0u),x0=S0_0^S1_0;
u64 eq64=~(x0^W64(K_sc>>0u)),c1=S0_0|W64(K_sc>>0u);
u64 S0_1=L1^W64(p0_u>>1u),S1_1=P.e_l4^W64(p1_c>>1u),x1=S0_1^S1_1;
u64 cA2=(S0_1&S1_1)|(x1&W64(K_sc>>1u)),s1v=x1^W64(K_sc>>1u),cB2=s1v;
eq64=eq64&(~(s1v^c1));
u64 S0_2=L2^W64(p0_u>>2u),S1_2=P.e_l5^W64(p1_c>>2u),x2=S0_2^S1_2;
u64 cA3=(S0_2&S1_2)|(x2&W64(K_sc>>2u)),s2v=x2^W64(K_sc>>2u),k6_t2=s2v^cA2;
eq64=eq64&(~(k6_t2^cB2));u64 cB3=s2v|cB2;
u64 S1_3=e28^W64(p1_c>>3u),s3v=cA3^cB3,cB4=s3v|cB3,x3=s3v^W64(K_sc>>3u),S0_3=x3^S1_3;
u64 cA4=(S0_3&S1_3)|(x3&W64(K_sc>>3u)),m0=(S0_3^L3)^W64(p0_u>>3u);
u64 em0=m0^W64(de>>0u),ce1=m0&W64(de>>0u);
u64 S1_4=e29^W64(p1_c>>4u),s4v=cA4^cB4,cB5=s4v|cB4,x4=s4v^W64(K_sc>>4u),S0_4=x4^S1_4;
u64 cA5=(S0_4&S1_4)|(x4&W64(K_sc>>4u)),m1=(S0_4^L4)^W64(p0_u>>4u);
u64 te1=m1^ce1,em1=te1^W64(de>>1u),ce2=(m1&ce1)|(te1&W64(de>>1u));
u64 S1_5=(e30^em0)^W64(p1_c>>5u),s5v=cA5^cB5,cB6=s5v|cB5,x5=s5v^W64(K_sc>>5u),S0_5=x5^S1_5;
u64 cA6=(S0_5&S1_5)|(x5&W64(K_sc>>5u)),m2=(S0_5^L5)^W64(p0_u>>5u);
u64 te2=m2^ce2,em2=te2^W64(de>>2u),ce3=(m2&ce2)|(te2&W64(de>>2u));
u64 S1_6=(e31^em1)^W64(p1_c>>6u),s6v=cA6^cB6,cB7=s6v|cB6,x6=s6v^W64(K_sc>>6u),S0_6=x6^S1_6;
u64 cA7=(S0_6&S1_6)|(x6&W64(K_sc>>6u)),m3=S0_6^W64(p0_u>>6u);
u64 te3=m3^ce3,em3=te3^W64(de>>3u),ce4=(m3&ce3)|(te3&W64(de>>3u));
u64 S1_7=em2^W64(p1_c>>7u),s7v=cA7^cB7,cB8=s7v|cB7,x7=s7v^W64(K_sc>>7u),S0_7=x7^S1_7;
u64 cA8=(S0_7&S1_7)|(x7&W64(K_sc>>7u)),m4=S0_7^W64(p0_u>>7u);
u64 em4=(m4^ce4)^W64(de>>4u);
u64 S1_8=em3^W64(p1_c>>8u),s8v=cA8^cB8,cB9=s8v|cB8,x8=s8v^W64(K_sc>>8u),S0_8=x8^S1_8;
u64 cA9=(S0_8&S1_8)|(x8&W64(K_sc>>8u)),m5=S0_8^W64(p0_u>>8u);
u64 eq9=~(((L0^em4)^(cA9^cB9))^W64(((p0_u^p1_c^K_sc)>>9u)&1u));
u64 rng_ok=(P.mode!=0u)?((m5|m4)|m3):(~((m5&m4)&m3));
#undef W64
return (eq64&eq9)&rng_ok;
}
ALWAYS_INLINE u32 bool_r47_lo10_rec_m6(u32 l,u32 el,u32 eu_l,u32 de,u32 p0_u,u32 p1_c,u32 K_sc){
u32 S0_1=((l>>1u)^(p0_u>>1u))&1u,S1_1=((el>>4u)^(p1_c>>1u))&1u,cB2=S0_1^S1_1^((K_sc>>1u)&1u);
u32 S0_2=((l>>2u)^(p0_u>>2u))&1u,S1_2=((el>>5u)^(p1_c>>2u))&1u,x2=S0_2^S1_2,k2=(K_sc>>2u)&1u;
u32 cA3=(S0_2&S1_2)|(x2&k2),s2v=x2^k2,cB3=s2v|cB2;
u32 S1_3=(eu_l^(p1_c>>3u))&1u,s3v=cA3^cB3,cB4=s3v|cB3,k3=(K_sc>>3u)&1u,x3=s3v^k3,S0_3=x3^S1_3;
u32 cA4=(S0_3&S1_3)|(x3&k3),m0=S0_3^((l>>3u)&1u)^((p0_u>>3u)&1u);
u32 em0=m0^(de&1u),ce1=m0&(de&1u);
u32 S1_4=((eu_l>>1u)^(p1_c>>4u))&1u,s4v=cA4^cB4,cB5=s4v|cB4,k4=(K_sc>>4u)&1u,x4=s4v^k4,S0_4=x4^S1_4;
u32 cA5=(S0_4&S1_4)|(x4&k4),m1=S0_4^((l>>4u)&1u)^((p0_u>>4u)&1u);
u32 d1=(de>>1u)&1u,te1=m1^ce1,em1=te1^d1,ce2=(m1&ce1)|(te1&d1);
u32 S1_5=((eu_l>>2u)^em0^(p1_c>>5u))&1u,s5v=cA5^cB5,cB6=s5v|cB5,k5=(K_sc>>5u)&1u,x5=s5v^k5,S0_5=x5^S1_5;
u32 cA6=(S0_5&S1_5)|(x5&k5),m2=S0_5^((l>>5u)&1u)^((p0_u>>5u)&1u);
u32 d2=(de>>2u)&1u,te2=m2^ce2,em2=te2^d2,ce3=(m2&ce2)|(te2&d2);
u32 S1_6=((eu_l>>3u)^em1^(p1_c>>6u))&1u,s6v=cA6^cB6,cB7=s6v|cB6,k6=(K_sc>>6u)&1u,x6=s6v^k6,S0_6=x6^S1_6;
u32 cA7=(S0_6&S1_6)|(x6&k6),m3=S0_6^((p0_u>>6u)&1u);
u32 d3=(de>>3u)&1u,te3=m3^ce3,em3=te3^d3,ce4=(m3&ce3)|(te3&d3);
u32 S1_7=(em2^(p1_c>>7u))&1u,s7v=cA7^cB7,cB8=s7v|cB7,k7=(K_sc>>7u)&1u,x7=s7v^k7,S0_7=x7^S1_7;
u32 cA8=(S0_7&S1_7)|(x7&k7),m4=S0_7^((p0_u>>7u)&1u);
u32 d4=(de>>4u)&1u,te4=m4^ce4,em4=te4^d4,ce5=(m4&ce4)|(te4&d4);
u32 S1_8=(em3^(p1_c>>8u))&1u,s8v=cA8^cB8,cB9=s8v|cB8,k8=(K_sc>>8u)&1u,x8=s8v^k8,S0_8=x8^S1_8;
u32 cA9=(S0_8&S1_8)|(x8&k8),m5=S0_8^((p0_u>>8u)&1u);
u32 em5=m5^ce5^((de>>5u)&1u);
u32 S0_9=(l^(p0_u>>9u))&1u,S1_9=(em4^(p1_c>>9u))&1u,k9=(K_sc>>9u)&1u;
u32 cA10=(S0_9&S1_9)|((S0_9^S1_9)&k9),cB10=cA9|cB9;
return m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u)|(em0<<6u)|(em1<<7u)|(em2<<8u)|(em3<<9u)|(em4<<10u)|(em5<<11u)|(cA10<<12u)|(cB10<<13u);
}
ALWAYS_INLINE r47_r16_lo10_t bool_r47_r16_lo10_hdr(u32 a0,u32 e0,u32 w_hi,u32 K_sc_32,u32 AB,u32 AxB,u32 Fv,u32 ExF,u32 cA10,u32 cB10){
u32 sa=(((a0>>2u)|(a0<<30u))^((a0>>13u)|(a0<<19u))^((a0>>22u)|(a0<<10u)))&0xfffffc00u;
u32 se=(((e0>>6u)|(e0<<26u))^((e0>>11u)|(e0<<21u))^((e0>>25u)|(e0<<7u)))&0xfffffc00u;
u32 mj=(AB^(AxB&a0))&0xffff0000u,ch=(Fv^(ExF&e0))&0xffff0000u,nw=(~w_hi)&0xffff0000u;
u32 rs0,rc0;B_FA(cA10,cB10,((K_sc_32>>10u)&1u),rs0,rc0);u32 r10,rc1;B_FA(((sa>>10u)&1u),((se>>10u)&1u),rs0,r10,rc1);u32 rs2,rc2;B_FA(((K_sc_32>>11u)&1u),((sa>>11u)&1u),((se>>11u)&1u),rs2,rc2);u32 r11,rc3;B_FA(rc0,rc1,rs2,r11,rc3);u32 rs4,rc4;B_FA(((K_sc_32>>12u)&1u),((sa>>12u)&1u),((se>>12u)&1u),rs4,rc4);u32 r12,rc5;B_FA(rc2,rc3,rs4,r12,rc5);u32 rs6,rc6;B_FA(((K_sc_32>>13u)&1u),((sa>>13u)&1u),((se>>13u)&1u),rs6,rc6);u32 r13,rc7;B_FA(rc4,rc5,rs6,r13,rc7);u32 rs8,rc8;B_FA(((K_sc_32>>14u)&1u),((sa>>14u)&1u),((se>>14u)&1u),rs8,rc8);u32 r14,rc9;B_FA(rc6,rc7,rs8,r14,rc9);
u32 rs10,rc10;B_FA(((K_sc_32>>15u)&1u),((sa>>15u)&1u),((se>>15u)&1u),rs10,rc10);u32 r15,rc11;B_FA(rc8,rc9,rs10,r15,rc11);u32 rs12,rc12;B_FA(((K_sc_32>>16u)&1u),((sa>>16u)&1u),((se>>16u)&1u),rs12,rc12);u32 rs13,rc13;B_FA(((mj>>16u)&1u),((ch>>16u)&1u),((nw>>16u)&1u),rs13,rc13);u32 rs14,rc14;B_FA(1u,rc10,rc11,rs14,rc14);u32 r16,rc15;B_FA(rs12,rs13,rs14,r16,rc15);u32 rs16,rc16;B_FA(((K_sc_32>>17u)&1u),((sa>>17u)&1u),((se>>17u)&1u),rs16,rc16);u32 rs17,rc17;B_FA(((mj>>17u)&1u),((ch>>17u)&1u),((nw>>17u)&1u),rs17,rc17);u32 rs18,rc18;B_FA(rc12,rc13,rc14,rs18,rc18);u32 rs19,rc19;B_FA(rc15,rs16,rs17,rs19,rc19);
u32 r17,rc20;B_HA(rs18,rs19,r17,rc20);u32 rs21,rc21;B_FA(((K_sc_32>>18u)&1u),((sa>>18u)&1u),((se>>18u)&1u),rs21,rc21);u32 rs22,rc22;B_FA(((mj>>18u)&1u),((ch>>18u)&1u),((nw>>18u)&1u),rs22,rc22);u32 rs23,rc23;B_FA(rc16,rc17,rc18,rs23,rc23);u32 rs24,rc24;B_FA(rc19,rc20,rs21,rs24,rc24);u32 r18,rc25;B_FA(rs22,rs23,rs24,r18,rc25);u32 rs26,rc26;B_FA(((K_sc_32>>19u)&1u),((sa>>19u)&1u),((se>>19u)&1u),rs26,rc26);u32 rs27,rc27;B_FA(((mj>>19u)&1u),((ch>>19u)&1u),((nw>>19u)&1u),rs27,rc27);u32 rs28,rc28;B_FA(rc21,rc22,rc23,rs28,rc28);u32 rs29,rc29;B_FA(rc24,rc25,rs26,rs29,rc29);
u32 r19,rc30;B_FA(rs27,rs28,rs29,r19,rc30);u32 rs31,rc31;B_FA(((K_sc_32>>20u)&1u),((sa>>20u)&1u),((se>>20u)&1u),rs31,rc31);u32 rs32,rc32;B_FA(((mj>>20u)&1u),((ch>>20u)&1u),((nw>>20u)&1u),rs32,rc32);u32 rs33,rc33;B_FA(rc26,rc27,rc28,rs33,rc33);u32 rs34,rc34;B_FA(rc29,rc30,rs31,rs34,rc34);u32 r20,rc35;B_FA(rs32,rs33,rs34,r20,rc35);u32 rs36,rc36;B_FA(((K_sc_32>>21u)&1u),((sa>>21u)&1u),((se>>21u)&1u),rs36,rc36);u32 rs37,rc37;B_FA(((mj>>21u)&1u),((ch>>21u)&1u),((nw>>21u)&1u),rs37,rc37);u32 rs38,rc38;B_FA(rc31,rc32,rc33,rs38,rc38);u32 rs39,rc39;B_FA(rc34,rc35,rs36,rs39,rc39);
u32 r21,rc40;B_FA(rs37,rs38,rs39,r21,rc40);u32 rs41,rc41;B_FA(((K_sc_32>>22u)&1u),((sa>>22u)&1u),((se>>22u)&1u),rs41,rc41);u32 rs42,rc42;B_FA(((mj>>22u)&1u),((ch>>22u)&1u),((nw>>22u)&1u),rs42,rc42);u32 rs43,rc43;B_FA(rc36,rc37,rc38,rs43,rc43);u32 rs44,rc44;B_FA(rc39,rc40,rs41,rs44,rc44);u32 r22,rc45;B_FA(rs42,rs43,rs44,r22,rc45);u32 rs46,rc46;B_FA(((K_sc_32>>23u)&1u),((sa>>23u)&1u),((se>>23u)&1u),rs46,rc46);u32 rs47,rc47;B_FA(((mj>>23u)&1u),((ch>>23u)&1u),((nw>>23u)&1u),rs47,rc47);u32 rs48,rc48;B_FA(rc41,rc42,rc43,rs48,rc48);u32 rs49,rc49;B_FA(rc44,rc45,rs46,rs49,rc49);
u32 r23,rc50;B_FA(rs47,rs48,rs49,r23,rc50);u32 rs51,rc51;B_FA(((K_sc_32>>24u)&1u),((sa>>24u)&1u),((se>>24u)&1u),rs51,rc51);u32 rs52,rc52;B_FA(((mj>>24u)&1u),((ch>>24u)&1u),((nw>>24u)&1u),rs52,rc52);u32 rs53,rc53;B_FA(rc46,rc47,rc48,rs53,rc53);u32 rs54,rc54;B_FA(rc49,rc50,rs51,rs54,rc54);u32 r24,rc55;B_FA(rs52,rs53,rs54,r24,rc55);u32 rs56,rc56;B_FA(((K_sc_32>>25u)&1u),((sa>>25u)&1u),((se>>25u)&1u),rs56,rc56);u32 rs57,rc57;B_FA(((mj>>25u)&1u),((ch>>25u)&1u),((nw>>25u)&1u),rs57,rc57);u32 rs58,rc58;B_FA(rc51,rc52,rc53,rs58,rc58);u32 rs59,rc59;B_FA(rc54,rc55,rs56,rs59,rc59);
u32 r25,rc60;B_FA(rs57,rs58,rs59,r25,rc60);u32 rs61,rc61;B_FA(((K_sc_32>>26u)&1u),((sa>>26u)&1u),((se>>26u)&1u),rs61,rc61);u32 rs62,rc62;B_FA(((mj>>26u)&1u),((ch>>26u)&1u),((nw>>26u)&1u),rs62,rc62);u32 rs63,rc63;B_FA(rc56,rc57,rc58,rs63,rc63);u32 rs64,rc64;B_FA(rc59,rc60,rs61,rs64,rc64);u32 r26,rc65;B_FA(rs62,rs63,rs64,r26,rc65);u32 rs66,rc66;B_FA(((K_sc_32>>27u)&1u),((sa>>27u)&1u),((se>>27u)&1u),rs66,rc66);u32 rs67,rc67;B_FA(((mj>>27u)&1u),((ch>>27u)&1u),((nw>>27u)&1u),rs67,rc67);u32 rs68,rc68;B_FA(rc61,rc62,rc63,rs68,rc68);u32 rs69,rc69;B_FA(rc64,rc65,rs66,rs69,rc69);
u32 r27,rc70;B_FA(rs67,rs68,rs69,r27,rc70);u32 rs71,rc71;B_FA(((K_sc_32>>28u)&1u),((sa>>28u)&1u),((se>>28u)&1u),rs71,rc71);u32 rs72,rc72;B_FA(((mj>>28u)&1u),((ch>>28u)&1u),((nw>>28u)&1u),rs72,rc72);u32 rs73,rc73;B_FA(rc66,rc67,rc68,rs73,rc73);u32 rs74,rc74;B_FA(rc69,rc70,rs71,rs74,rc74);u32 r28,rc75;B_FA(rs72,rs73,rs74,r28,rc75);u32 rs76,rc76;B_FA(((K_sc_32>>29u)&1u),((sa>>29u)&1u),((se>>29u)&1u),rs76,rc76);u32 rs77,rc77;B_FA(((mj>>29u)&1u),((ch>>29u)&1u),((nw>>29u)&1u),rs77,rc77);u32 rs78,rc78;B_FA(rc71,rc72,rc73,rs78,rc78);u32 rs79,rc79;B_FA(rc74,rc75,rs76,rs79,rc79);
u32 r29,rc80;B_FA(rs77,rs78,rs79,r29,rc80);u32 rs81,rc81;B_FA(((K_sc_32>>30u)&1u),((sa>>30u)&1u),((se>>30u)&1u),rs81,rc81);u32 rs82,rc82;B_FA(((mj>>30u)&1u),((ch>>30u)&1u),((nw>>30u)&1u),rs82,rc82);u32 rs83,rc83;B_FA(rc76,rc77,rc78,rs83,rc83);u32 rs84,rc84;B_FA(rc79,rc80,rs81,rs84,rc84);u32 r30,rc85;B_FA(rs82,rs83,rs84,r30,rc85);
u32 r31=((K_sc_32>>31u)&1u)^((sa>>31u)&1u)^((se>>31u)&1u)^((mj>>31u)&1u)^((ch>>31u)&1u)^((nw>>31u)&1u)^rc81^rc82^rc83^rc84^rc85;
u32 par0=r10^r11^r13^r18^r21^r23^r27^r29^r31;
u32 sm0=r12^r21,sm1=r11^r25,sm2=r23^sm0,sm3=r13^r15,sm4=r14^r18,sm5=r16^r27,sm6=r17^r26,sm7=r20^r24,sm8=r28^sm6,sm9=r30^sm3,sm10=r10^r29,sm11=r19^sm1,sm12=r22^sm2,sm13=r11^sm7,sm14=r26^sm5,sm15=sm1^sm4;
u32 sm16=sm8^sm9,sm17=sm10^sm12;
u32 ws0=r25^sm7^sm9^sm12^sm14,ws1=r16^r22^r24^r29^sm8^sm15,ws2=r19^sm4^sm17,ws3=r19^r22^r23^sm9^sm13,ws4=r12^r13^sm5^sm7^sm10^sm15,ws5=r10^r14^sm0^sm11^sm16;
u32 ws6=r11^r20^r27^sm2^sm4^sm16,ws7=r30^sm2^sm11^sm14,ws8=r18^sm8^sm13^sm17,ws9=r21^r29^sm5^sm11;
r47_r16_lo10_t o;o.R=(r10<<10u)|(r11<<11u)|(r12<<12u)|(r13<<13u)|(r14<<14u)|(r15<<15u)|(r16<<16u)|(r17<<17u)|(r18<<18u)|(r19<<19u)|(r20<<20u)|(r21<<21u)|(r22<<22u)|(r23<<23u)|(r24<<24u)|(r25<<25u)|(r26<<26u)|(r27<<27u)|(r28<<28u)|(r29<<29u)|(r30<<30u)|(r31<<31u);o.ws=ws0|(ws1<<1u)|(ws2<<2u)|(ws3<<3u)|(ws4<<4u)|(ws5<<5u)|(ws6<<6u)|(ws7<<7u)|(ws8<<8u)|(ws9<<9u);o.par0=par0;return o;}
#define N16(a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p) (~((a)&(b)&(c)&(d)&(e)&(f)&(g)&(h)&(i)&(j)&(k)&(l)&(m)&(n)&(o)&(p)))&1u
ALWAYS_INLINE gmask64_t bool_r47_s1_lo10_pb0(u32 R,u32 ws){
u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,N=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,t=(R>>18u)&1u,rJ=(R>>19u)&1u,g=(R>>20u)&1u,n=(R>>21u)&1u,h=(R>>22u)&1u,a=(R>>23u)&1u,c=(R>>24u)&1u,i=(R>>25u)&1u,p=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,rT=(R>>29u)&1u,rU=(R>>30u)&1u;
u32 Y=rA^1u,v=N^1u,J=t^1u,b=g^1u,d=n^1u,e=h^1u,j=a^1u,f=c^1u,k=i^1u,l=p^1u,RT=rT^1u;
u32 wB=ws&1u,wC=(ws>>1u)&1u,wE=(ws>>2u)&1u,wF=(ws>>3u)&1u,wG=(ws>>4u)&1u,wH=(ws>>5u)&1u,wJ=(ws>>6u)&1u,wR=(ws>>7u)&1u,wS=(ws>>8u)&1u,wU=(ws>>9u)&1u;
u32 Z=wB&rB,qB=(wB^1u)&rB,uB=wB&(rB^1u),vB=(wB^1u)&(rB^1u),pC=wC&rC,qC=(wC^1u)&rC,uC=wC&(rC^1u),vC=(wC^1u)&(rC^1u),pE=wE&rE,qE=(wE^1u)&rE,uE=wE&(rE^1u),vE=(wE^1u)&(rE^1u),pF=wF&rF,qF=(wF^1u)&rF,uF=wF&(rF^1u),vF=(wF^1u)&(rF^1u),pG=wG&rG,qG=(wG^1u)&rG,P=wG&(rG^1u),T=(wG^1u)&(rG^1u),pH=wH&rH,qH=(wH^1u)&rH,uH=wH&(rH^1u),vH=(wH^1u)&(rH^1u),q=wJ&rJ,x=(wJ^1u)&rJ,m=wJ&(rJ^1u),r=(wJ^1u)&(rJ^1u),K=wR&rR,L=(wR^1u)&rR,z=wR&(rR^1u),y=(wR^1u)&(rR^1u),pS=wS&rS,qS=(wS^1u)&rS,Q=wS&(rS^1u),U=(wS^1u)&(rS^1u),w=wU&rU,E=(wU^1u)&rU,S=wU&(rU^1u),V=(wU^1u)&(rU^1u);
u32 PB=Z^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=pC^1u,QC=qC^1u,UC=uC^1u,VC=vC^1u,PE=pE^1u,QE=qE^1u,UE=uE^1u,VE=vE^1u,PF=pF^1u,QF=qF^1u,UF=uF^1u,VF=vF^1u,PG=pG^1u,QG=qG^1u,UG=P^1u,VG=T^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,I=q^1u,D=x^1u,A=m^1u,s=r^1u,M=K^1u,QR=L^1u,W=z^1u,VR=y^1u,PS=pS^1u,QS=qS^1u,X=Q^1u,VS=U^1u,F=w^1u,u=E^1u,UU=S^1u,VU=V^1u;
u32 A0=Z|pC,A1=Z|qC,A2=qB|qC,A3=pC|qB,A4=Q|V,A5=Q|S,A6=S|U,A7=U|V,A8=pF|qE,A9=pE|qF,AA=pG|qH,AB=qE|qF,AC=pE|pF,AD=qG|qH,AE=T|vH,AF=pH|qG,AG=P|uH,AH=uH|T,AI=P|vH,AJ=pG|pH,AK=uE|vF,AL=vE|vF,AM=uE|uF,AN=uF|vE,AO=K|pS,AP=pS|L,AQ=L|qS,AR=S|RT,AS=z|A4,AT=K|qS,AU=r|y,AV=vB|Y,AW=q|y,AX=uB|Y,AY=z|A6,AZ=z|A5,Aa=z|A7,Ab=x|y,Ac=V|RT,Ad=m|y,Ae=A1|A8,Af=x|AA,Ag=q|A2,Ah=Z|QC,Ai=uC|QB,Aj=m|AI,Ak=r|A0,Al=A1|A9,Am=qB|PC,An=x|AD,Ao=vC|PB,Ap=Z|PC,Aq=uC|AV,Ar=vC|QB,As=r|A2,At=q|A0,Au=uC|AX,Av=m|A3,Aw=V|QS,Ax=qB|QC,Ay=x|t,Az=x|AF,D0=uC|PB,D1=vC|AX,D2=S|PS,D3=vC|AV,D4=S|QS,D5=A3|A9,D6=q|AJ,D7=qE|PF,D8=qE|QF,D9=uF|QE,DA=m|AE,DB=vF|QE,DC=v|A1,DD=q|AF,DE=m|AH,DF=A2|AC,DG=pE|QF,DH=qG|QH,DI=m|AG,DJ=vF|PE,DK=vH|QG,DL=r|AG,DM=V|PS,DN=A0|A9,DO=A0|AB,DP=pG|QH,DQ=vH|PG,DR=r|AH,DS=v|A3,DT=J|AF,DU=A3|A8,DV=A3|AB,DW=qG|PH,DX=x|AJ;
u32 DY=uH|QG,DZ=y|A,Da=k|Ab,Db=A0|A8,Dc=A2|AB,Dd=A3|AC,De=pG|PH,Df=uH|PG,Dg=r|AE,Dh=U|rT,Di=F|AO,Dj=v|AN,Dk=J|AA,Dl=J|AD,Dm=A0|AC,Dn=A4|AU,Do=A5|AU,Dp=AP|Ac,Dq=pE|PF,Dr=K|Aw,Ds=qH|UG,Dt=E|AP,Du=uF|PE,Dv=P|VH,Dw=r|AI,Dx=M|A7,Dy=u|AP,Dz=v|AK,E0=l|Ad,E1=A1|AB,E2=A1|AC,E3=AO|AR,E4=pH|VG,E5=q|AA,E6=q|AD,E7=w|AO,E8=x|UH,E9=L|D4,EA=F|AQ,EB=QR|A6,EC=u|AO,ED=u|AQ,EE=J|AJ,EF=l|AS,EG=A7|AW,EH=AP|AR,EI=AR|AT,EJ=AT|Ac,EK=pF|UE,EL=pF|VE,EM=pH|UG,EN=K|D2,EO=K|DM,EP=pS|W,EQ=w|AQ,ER=E|AQ,ES=uE|UF,ET=z|X,EU=vE|UF,EV=y|s,EW=M|A4,EX=M|A5,EY=j|Aa,EZ=f|AS,Ea=k|AS,Eb=l|AY,Ec=A4|AW,Ed=w|AT,Ee=qH|VG,Ef=L|D2,Eg=z|Dh,Eh=T|VH,Ei=D|AD,Ej=QR|A5,Ek=u|AT,El=N|A8,Em=t|AH,En=a|f,Eo=j|A6,Ep=l|AZ,Eq=A1|D8,Er=A1|D9,Es=A5|AW,Et=A7|AU,Eu=AE|AL,Ev=AE|AN,Ew=AG|AM,Ex=AK|Au,Ey=AQ|AR,Ez=pS|VR,F0=qC|Y,F1=qF|UE,F2=qF|VE,F3=L|Aw,F4=E|AO,F5=uE|VF;
u32 F6=vE|VF,F7=I|AF,F8=QR|A7,F9=j|AS,FA=f|Aa,FB=k|AZ,FC=A1|DJ,FD=A2|A9,FE=A4|Ad,FF=A6|AU,FG=A6|Ad,FH=A7|Ab,FI=AI|AL,FJ=AM|Aq,FK=L|DM,FL=qS|VR,FM=E|AT,FN=P|UH,FO=m|Ae,FP=Q|rT,FQ=I|AJ,FR=F|AT,FS=QR|A4,FT=N|A9,FU=N|AC,FV=g|k,FW=n|b,FX=n|e,FY=h|b,FZ=a|AA,Fa=c|k,Fb=d|Ag,Fc=A2|A8,Fd=A2|DB,Fe=A4|Ab,Ff=A5|Ab,Fg=A5|Ad,Fh=A6|AW,Fi=AK|Ai,Fj=AK|Ax,Fk=AQ|Ac,Fl=q|AN,Fm=K|D4,Fn=w|AP,Fo=x|Ds,Fp=x|Ee,Fq=T|UH,Fr=T|E8,Fs=I|AA,Ft=I|AD,Fu=M|A6,Fv=F|AP,Fw=A|AH,Fx=N|AB,Fy=t|AG,Fz=g|AG,I0=n|Aj,I1=n|DA,I2=h|AL,I3=c|AD,I4=p|Aj,I5=v|A2,I6=b|AZ,I7=b|Az,I8=e|AZ,I9=l|Aa,IA=A0|AE,IB=A8|Ak,IC=AB|Ag,ID=AB|As,IE=AG|Av,IF=AI|Ak,IG=AM|Ah,IH=AM|Ao,II=AM|Ar,IJ=AM|D0,IK=AN|Ap,IL=AO|Ac,IM=q|AL,IN=qS|W,IO=m|DT,IP=z|VS,IQ=r|Ae,IR=y|A7,IS=PB|VC,IT=D|AA,IU=D|AF,IV=UC|AX,IW=VB|F0,IX=g|d,IY=g|e,IZ=g|f,Ia=g|Aj,Ib=g|Av,Ic=n|DR,Id=h|Aj;
u32 Ie=h|DR,If=c|DE,Ig=i|AJ,Ih=i|Aj,Ii=p|Af,Ij=p|DL,Ik=d|AY,Il=e|At,Im=l|AH,In=A0|AI,Io=A1|Dq,Ip=A2|AE,Iq=A7|DZ,Ir=AC|Ag,Is=AE|Ay,It=AK|Am,Iu=AK|Ao,Iv=AK|Ap,Iw=AK|Ar,Ix=AK|D1,Iy=AK|D3,Iz=AL|Aq,J0=AL|Ar,J1=AL|D0,J2=AL|DC,J3=AM|Am,J4=AM|Ap,J5=AN|Ai,J6=AN|Am,J7=AN|Ax,J8=AY|Ak,J9=q|t,JA=q|E4,JB=q|Eh,JC=w|X,JD=w|Eg,JE=w|FP,JF=E|EP,JG=E|ET,JH=P|E8,JI=m|g,JJ=m|i,JK=m|AS,JL=m|AZ,JM=m|DW,JN=m|EE,JO=Q|VU,JP=r|Aa,JQ=r|D5,JR=r|DV,JS=y|A6,JT=U|VU,JU=PB|UC,JV=PE|UF,JW=F|Eg,JX=D|t,JY=u|Dh,JZ=u|EP,Ja=u|ET,Jb=UB|F0,Jc=UC|AV,Jd=X|AR,Je=s|AH,Jf=VR|Aw,Jg=VS|AW,Jh=t|Ag,Ji=t|DY,Jj=t|Ec,Jk=t|Es,Jl=g|j,Jm=g|DL,Jn=n|k,Jo=n|AH,Jp=n|DO,Jq=n|FD,Jr=h|AH,Js=h|DA,Jt=h|DF,Ju=h|Db,Jv=a|DE,Jw=a|Dw,Jx=a|EH,Jy=a|FB,Jz=c|j,K0=c|Dg,K1=i|j,K2=i|f,K3=i|l,K4=i|Ak,K5=i|DA,K6=i|DL,K7=i|EF,K8=p|j,K9=p|f,KA=p|DR,KB=v|AM;
u32 KC=b|A4,KD=b|AA,KE=b|E6,KF=d|Aa,KG=d|Az,KH=e|AS,KI=e|Ae,KJ=j|AZ,KK=f|A5,KL=f|AF,KM=f|AY,KN=k|D5,KO=l|AD,KP=l|AJ,KQ=A0|Dz,KR=A2|AI,KS=A2|DG,KT=A3|D8,KU=A3|D9,KV=A3|DB,KW=A3|DG,KX=A3|DJ,KY=A4|Da,KZ=A4|E0,Ka=A5|AN,Kb=A6|Ab,Kc=A6|E0,Kd=A7|Ad,Ke=A7|Da,Kf=A9|Av,Kg=AB|At,Kh=AC|As,Ki=AE|As,Kj=AH|Ay,Kk=AJ|Al,Kl=AK|DC,Km=AL|Ao,Kn=AL|Ap,Ko=AM|D1,Kp=AM|DC,Kq=AR|Ez,Kr=Aa|FV,Ks=pC|UB,Kt=q|AY,Ku=w|e,Kv=w|DO,Kw=m|p,Kx=m|DK,Ky=m|DY,Kz=z|JO,L0=r|AY,L1=r|Al,L2=r|Dd,L3=y|Dc,L4=U|UU,L5=PG|UH,L6=PH|Dn,L7=I|AY,L8=F|j,L9=F|f,LA=QB|UC,LB=QE|VF,LC=QH|UG,LD=u|VS,LE=u|DI,LF=u|FP,LG=A|AE,LH=A|Al,LI=W|AA,LJ=VC|AV,LK=s|DK,LL=s|Di,LM=t|DH,LN=g|l,LO=g|Ak,LP=g|DA,LQ=g|DP,LR=g|DQ,LS=g|Ej,LT=n|AG,LU=n|DL,LV=n|DT,LW=n|Dl,LX=n|Dm,LY=n|JQ,LZ=h|d,La=h|k,Lb=h|AG,Lc=h|DL,Ld=h|DT,Le=h|Dc,Lf=h|Ed,Lg=h|IQ,Lh=a|d,Li=a|e,Lj=a|DI;
u32 Lk=a|DN,Ll=a|DP,Lm=a|DQ,Ln=a|Df,Lo=a|EC,Lp=a|FF,Lq=c|b,Lr=c|Al,Ls=c|DI,Lt=c|DU,Lu=c|DY,Lv=c|Do,Lw=c|Ek,Lx=c|Ey,Ly=c|FS,Lz=c|Fv,N0=i|b,N1=i|A8,N2=i|Af,N3=p|b,N4=p|k,N5=p|D6,N6=p|DA,N7=Y|Ks,N8=v|A0,N9=v|AD,NA=v|AZ,NB=v|As,NC=b|Ae,ND=b|Fe,NE=d|A2,NF=d|AA,NG=d|AC,NH=d|Al,NI=d|D5,NJ=d|D7,NK=d|Dv,NL=e|AA,NM=e|D0,NN=e|Ds,NO=e|Dv,NP=e|EG,NQ=e|Fe,NR=e|I3,NS=j|AJ,NT=j|Ac,NU=j|Do,NV=f|Ac,NW=f|Aq,NX=f|EE,NY=f|Ff,NZ=k|AA,Na=k|FD,Nb=k|Jk,Nc=l|Al,Nd=l|Iq,Ne=A0|D8,Nf=A0|D9,Ng=A0|Dj,Nh=A0|Ec,Ni=A1|DG,Nj=A2|D7,Nk=A3|D7,Nl=A3|Dq,Nm=A3|Du,Nn=A4|DZ,No=A5|DZ,Np=A5|Da,Nq=A5|E0,Nr=A6|DZ,Ns=A6|Da,Nt=A7|E0,Nu=A8|Af,Nv=A8|At,Nw=A8|FZ,Nx=A8|Fb,Ny=A9|AY,Nz=A9|At,O0=A9|Df,O1=AA|Am,O2=AB|Av,O3=AB|EC,O4=AC|Ak,O5=AC|Av,O6=AC|IV,O7=AC|Jb,O8=AD|Ah,O9=AD|Jg,OA=AE|Av,OB=AE|D7,OC=AE|FC,OD=AF|Ag,OE=AG|Ay,OF=AG|FE,OG=AG|FG,OH=AG|K4;
u32 OI=AH|FE,OJ=AH|IZ,OK=AI|AN,OL=AI|AU,OM=AI|Ay,ON=AI|Eq,OO=AJ|FY,OP=AK|Ah,OQ=AL|Ah,OR=AL|Ai,OS=AL|Am,OT=AL|Au,OU=AL|D1,OV=AL|I5,OW=AM|D3,OX=AN|Ar,OY=AN|D1,OZ=AN|D3,Oa=AN|DC,Ob=AR|IN,Oc=AR|IP,Od=AS|EL,Oe=AW|DF,Of=AW|DO,Og=AY|Fa,Oh=AY|IY,Oi=AY|JX,Oj=AZ|IX,Ok=Aa|Ay,Ol=Ab|Eo,Om=Ae|FY,On=Af|Ah,Oo=Af|E2,Op=Af|FY,Oq=Ag|Em,Or=Ah|Ew,Os=Ah|I2,Ot=Ai|D6,Ou=Ai|DD,Ov=Ai|Do,Ow=Al|De,Ox=Am|FT,Oy=An|D0,Oz=An|Dm,S0=An|F1,S1=Ao|DD,S2=Ao|Fx,S3=Ap|FU,S4=Aq|Eu,S5=Ar|El,S6=As|DG,S7=At|Dj,S8=At|Em,S9=Au|Ev,SA=Ax|D6,SB=Ax|EL,SC=Ay|Ev,SD=Ay|FI,SE=Az|Dd,SF=Az|Fc,SG=D0|EK,SH=D5|FW,SI=D6|Dd,SJ=DD|E2,SK=DF|F7,SL=DK|Db,SM=DN|Ez,SN=DO|F7,SO=DQ|Db,SP=DS|Dx,SQ=DS|Eu,SR=DS|Ew,SS=DV|DX,ST=Df|E1,SU=Dm|Dn,SV=Dn|LN,SW=Du|Ip,SX=Dv|IM,SY=EV|Eo,SZ=EV|Im,Sa=EV|KC,Sb=EV|KK,Sc=Eh|Fl,Sd=FG|IZ,Se=Fg|Jl;
u32 g0=N16(AC|AJ|At|E7,Au|FF|OK,AH|AM|DS|Kd,Du|Et|KR,AG|Io|Kd,AY|Df|O5,AZ|De|Kh,DU|DX|Ik,Al|DX|I8,DD|DV|EB,An|Dc|E9,An|Aq|El|F4,D3|D6|EL|F4,Af|D1|EU|F4,AN|Aq|Fn|Fo,D3|Dv|EQ|Fl),g1=N16(FJ|Fn|I0,Aj|D1|EQ|I2,w|AK|Aq|Dg|EP,w|DE|ET|Iy,QB|VC|A8|An|EQ,q|FM|Fy|Iu,s|Ao|EQ|OK,Fn|J0|LP,AK|D0|ER|Jv,Dt|II|Ls,E7|IJ|K5,EQ|II|KA,AU|Ao|Ev|JE,DE|J0|Kz,Am|Ay|Dt|Eu,E7|Fw|J3),g2=N16(Ed|Iv|Jm,AL|Ax|F4|Jw,FM|IK|K0,EQ|J7|K6,E7|I4|IK,DI|J3|JD,Iv|JT|OL,An|DC|E7|EK,v|E7|ES|OD,At|Dt|E4|KB,ER|Fr|Kp,Ak|Dj|Dt|Jo,As|Dz|ER|Jr,AL|DI|JF|N8,Dw|J2|JG,A3|Af|E7|JV),g3=N16(A1|Dt|Du|Fo,At|Du|Dv|ER,Dt|Er|I0,ER|Id|KX,A1|DB|Dg|JF,A0|DB|DE|JG,Ag|Dq|Dt|EM,ER|JH|Nl,As|D7|Dt|LT,Ak|DG|ER|Lb,A2|D8|DE|JF,Dg|JG|KT,PG|E2|E8|Ed,n|Df|E7|IB,As|Lf|O0,Ez|Kv|Ky),g4=N16(AU|DK|E1|JC,n|De|Ed|FO,h|De|E7|Kf,w|r|DW|E1|FL,VS|Ad|DH|Kv,s|DO|Dk|Dt,A8|Dl|ER|Ib,a|E2|Fn|IO,c|EE|EQ|Kf,Al|Dl|FM|JJ,p|DT|Dt|JQ,E|AU|DO|Dh|Dl,z|A8|Av|DT|L4,g|D5|Ed|IU,a|E1|Ei|F4,FM|IT|Lt),g5=N16(i|Ae|EQ|IU,p|DU|E7|Ft,Dm|F7|JD,y|D5|Ei|JT,b|Ag|FM|Nw,b|F4|I3|Kg,b|Fn|IC|Ig,b|DO|Ed|Ii,z|b|D5|DX|JE,AW|Dm|JO|KD,AB|AJ|Fb|Lf,w|KG|SM,AD|AW|JC|NH,FL|Ku|SF,DU|Ku|O9,A9|Ed|Jz|OD);
u32 g6=N16(AA|ER|K1|Nz,DX|F4|FD|K8,E|j|Af|E1|Eg,AW|Fc|L4|NS,AD|Dt|Ir|K2,Az|Dm|FM|K9,E|z|f|An|DU|FP,Q|UU|KL|Of,k|DF|EQ|Ii,AJ|Ae|Da|JE,IC|Kz|NZ,l|DU|E5|JD,Ab|DO|JT|KP,M|JC|Oo,VU|RT|AP|Af|D5,QC|VB|Y|AM|AZ|DE),g7=N16(AB|Dk|Dn|Jb,AZ|FQ|O7,I7|IW|Ny,AB|An|F9|N7,FA|IW|Nu,A8|AF|N7|Ns,A8|E6|Ep|IW,DD|EI|O7,A9|An|ED|IW,A9|Aa|IO|Jc,A8|Ei|JS|Jc,AB|Es|IV|KD,A9|EG|LJ|NS,Ec|KL|O6,AC|E5|FB|LJ,KP|Kb|O6),g8=N16(EH|Jc|Nu,D6|IV|O3,N|AH|D1|D9|FG,N|D3|FF|OB,Au|DK|El|JP,D1|DH|El|JK,Au|E6|FU|KF,D3|E6|Fx|KH,Af|Au|F8|FT,D1|D6|F3|FT,PF|VE|Aq|OG,m|Aa|D1|Df|EL,r|Au|De|Od,D1|DX|EK|KF,Aq|DX|F2|KH,D1|DD|F1|F8),g9=N16(Au|F3|S0,D3|DQ|EU|JP,Aq|DP|EU|JK,D3|E5|ES|KF,Au|E5|F6|KH,An|D3|F5|F8,Aq|DD|F3|F5,Fg|LC|OY,d|AM|Au|Ds|Fh,AL|D3|Es|NN,Ex|Fp|Fu,Fm|Ix|JA,Ff|Ko|NK,Iz|Kb|NO,EX|Ix|JB,EN|Ex|Fr),gA=N16(I|Aa|Ex|Fy,b|AS|FJ|Kj,j|AY|D1|SC,AZ|NW|SD,Em|KY|OU,I9|J9|S4,q|Em|Ex|IL,FJ|Fv|Is,b|No|S4,j|AH|Iq|Ix,Ew|NW|Nn,FB|Ko|LG,A6|FJ|SZ,s|EH|S9,EC|Fw|Iz,D3|Dn|Ew|Jl),gB=N16(Et|Ex|OJ,AY|Dw|FV|Iy,Ex|Fz|Nq,Ey|Ia|Iz,AN|Au|Ek|Jm,AI|Do|FX|Iy,Fu|I1|OT,Fm|Ic|OU,EX|Js|OW,EN|FJ|Ie,D3|Do|En|Eu,a|DL|Ea|OT,a|D3|FI|Nt,Dp|Ix|Lj,Di|Jw|OW,Aa|DR|Fa|OZ);
u32 gC=N16(c|KZ|S9,FJ|Fk|If,Ex|FR|K0,i|DI|Ep|OZ,EI|Ih|Ko,ED|Iy|K6,EH|FJ|Ij,EC|Ex|I4,VR|D4|DI|OY,Eg|Iz|LE,AS|Dj|Dw|IS,AS|D9|DE|JU,AS|D7|Dg|LA,A8|DK|Do|IS,A8|DH|FG|JU,AD|Es|IS|NG),gD=N16(e|AB|AD|Fh|LA,A9|Af|EX|IS,A9|D6|EN|JU,Ar|DT|FT|Fg,AS|Ei|S5,b|Aa|E5|S2,FT|KJ|Ot,FU|KM|S1,Ai|EG|FU|NZ,Ao|DX|EF|FU,Af|EJ|S5,D6|EA|S2,Dk|F1|Ov,Ai|FQ|Od,Aa|D0|F2|I7,Ar|KJ|S0),gE=N16(Af|KM|SG,AF|Ar|EK|Ke,E6|EF|SG,EJ|EL|Ou,EA|F2|Oy,D0|EE|F5|Fg,AS|D0|EU|IT,Aa|Ai|F6|KE,F5|KJ|S1,ES|KM|Ot,k|AD|Ao|EG|ES,Ai|Az|EF|ES,EJ|EU|Oy,EA|F6|Ou,J|EM|Iw|JK,y|D|Ar|Ds|Ka),gF=N16(b|Ee|Fh|Km,j|E4|Ec|Fi,f|EG|EM|IH,k|AM|Ai|Ee|Kt,l|E4|Ff|IH,Ey|Fp|OX,Ao|E4|Ek|IM,J|FN|Fi|JP,I|Dv|J5|JS,b|Eh|Ff|J1,j|FH|Fq|Iw,f|FN|Fe|IJ,x|Eh|FB|II,l|Fh|Fq|IJ,Ai|EH|Sc,EC|Fr|J1),gG=N16(d|AS|J0|OE,Ew|NM|Ok,Ar|Em|FS|Fl,Ai|FK|SC,d|AI|II|No,FI|NM|Nr,s|AE|EX|Iw,EN|Fi|Fw,AE|FF|IX|Iu,Ev|IY|Ov,Fu|IH|Ia,Fm|IJ|Jm,j|Dn|Jo|OR,f|AN|Ao|Et|LT,AY|Dg|J5|Jn,Ao|E0|Jo|Ka),gH=N16(Ey|I1|II,Ek|Ic|Iu,j|Et|IH|Jr,f|Dn|Fi|Lb,h|Dg|FB|Iu,Fi|Jr|Kc,D0|DA|EH|I2,EC|Ie|J5,EW|J5|Lj,EO|Jw|OX,Dx|If|Km,Dr|J1|K0,EB|Ih|OR,E9|J0|K6,EX|Ij|Km,EN|I4|J1);
u32 gI=N16(Dw|Iw|Ob,FL|IH|LE,DI|Fi|Oc,IJ|LD|OL,Ap|Dk|Fx|L0,FQ|IR|S3,AF|ND|Ox,Fx|O8|Ol,El|NY|O1,Ah|Az|Ea|El,Am|EG|El|KO,DD|Dp|S3,An|Di|Ox,AY|Ah|F2|IO,Ah|EK|Ei|IR,Ax|Ec|F1|KD),gJ=N16(AJ|AW|Ap|Eo|F2,Es|KL|SB,Ap|E5|EL|Ea,FH|KP|SB,Dp|EK|On,Di|F1|SA,Ax|Dl|F6|L0,Ax|ES|F7|IR,AJ|Ah|F5|ND,F6|O1|Ol,EU|NY|O8,Am|DX|EU|Ea,l|AA|Ah|EG|EU,Dp|ES|SA,Di|F5|On,J|Ee|Et|Kn),gK=N16(E4|J4|L7,x|EM|I6|It,EY|Fo|OQ,EZ|Fp|J6,Ah|Da|EM|Ka,Am|Ds|Eb|Fl,q|E3|EM|J4,Dy|Fo|It,J|Eh|FE|OQ,D|AZ|Fq|IG,b|FN|Fj|Kt,Ap|F9|SX,Ax|FA|Sc,k|FN|Fh|IK,x|Dv|Ep|J7,EI|IG|JH),gL=N16(q|Dv|ED|Fj,t|d|AE|EG|Iv,e|Ax|Ev|Jj,Dx|J4|OM,Dr|J9|Or,IK|Ik|Je,Fj|I8|Je,A|AG|EB|Kn,s|Ah|E9|FI,DI|OS|Oj,DI|IG|Oh,DR|J6|LS,Ef|J7|LP,EY|I0|OP,EZ|I1|J3,Fg|Jn|Or),gM=N16(n|Dw|Eb|J3,E3|IK|LU,Dy|I0|OS,F9|Id|J6,DA|FA|Os,k|Am|I2|OG,Dw|Ep|Os,EI|Fj|Lc,ED|IG|Id,a|Dg|F8|IG,F3|J4|Jv,Dw|It|Ly,FK|Fj|Ls,i|DR|EX|OP,EN|Iv|K5,EB|It|N6),gN=N16(E9|Fj|KA,DE|Kn|Kq,Dg|J6|JZ,AU|Ah|Eu|Jd,DE|J7|Ja,PF|UE|v|Et|IA,AY|DK|EK|NB,Av|DH|EK|NA,AY|EL|Fb|N9,At|F1|I8|N9,Af|EB|F2|I5,D6|DS|E9|F2,AY|DC|ES|Ky,Ak|DW|ES|NA,Az|DC|EU|Ik,Az|DS|F5|I8);
u32 gO=N16(D6|DC|EB|F6,Af|E9|F6|N8,VG|AM|I5|L6,d|AN|DS|E4|FH,E4|Kl|NQ,EM|IM|SP,Dr|Fo|OV,Dj|Ec|Fq|NE,Fq|KQ|NP,EW|JH|OV,DS|EO|SX,Oi|SQ,t|AI|I6|S7,v|EY|Ew|Jh,Dz|EZ|S8,Dz|KR|Nb),gP=N16(Eb|KQ|OE,DS|E3|SD,Dy|Fy|S7,AG|KQ|Sa,FI|I5|SY,Dj|IA|Sb,s|A2|AG|Dj|Ea,Dj|In|Nd,A|Dp|SR,Dz|In|LL,DC|Ev|Se,DS|FI|Sd,DE|J2|Kr,SQ|SV,AH|Dz|Fk|LO,AE|FR|Ib|KB),gQ=N16(FX|J2|OI,AK|LU|SP,A2|Dr|Dz|I0,EW|Lc|Oa,EO|Id|Ng,En|Kl|OF,Dz|Jy|OA,Im|Kl|Lp,Eu|Jx|NB,EC|Jv|Oa,Aj|Kp|Og,l|Lv|SR,Dj|IF|Lx,v|AL|IE|Lw,Dg|K7|Kp,i|AH|As|Dj|EJ),gR=N16(EA|J2|K5,Dp|N6|Ng,AL|DS|Di|KA,Jf|KB|Ki,AE|Ak|Dz|JW,DQ|J8|JV,A1|DP|JL|JV,QE|UF|AA|At|Ik,PE|VF|AA|Ag|I8,A0|An|EB|LB,A1|DD|E9|LB,FE|LC|Nm,D9|Ds|EG|NE,DJ|NN|Nh,Dx|Fd|Fp,Dr|JA|KV),gS=N16(Fe|KU|NK,FC|FH|NO,EW|JB|KV,EO|Fd|Fr,Fd|Fy|L7,Er|I6|Kj,EY|Is|Nm,EZ|FC|OM,Em|KX|Np,Eb|J9|OC,DB|E3|Oq,Dy|Er|Is,DZ|KC|OC,AH|DZ|Eo|KV,AG|DZ|Er|KK,Ea|KU|LG),gT=N16(A7|Er|SZ,s|Dp|SW,Di|FC|Fw,Fz|NU|Nf,FF|Fd|OJ,DB|IF|Kr,Fd|Fz|KZ,FC|Fk|Ia,As|Du|FR|Fz,DB|Dn|FX|In,A2|DJ|Dx|I1,Dr|Ic|KX,EW|Js|Nf,EO|Er|Ie,DJ|Dn|En|IA,AG|As|DJ|Jy);
u32 gU=N16(a|DJ|In|Kc,DB|IE|Jx,D9|IF|Lo,AH|Du|Fa|J8,c|Nq|SW,Er|Ey|If,DB|Ki|Lw,A0|DI|Du|K7,EJ|Ih|KU,DB|EA|OH,Dp|Er|Ij,Di|Fd|I4,Du|IE|Jf,DI|FC|JW,UG|A0|Dq|L6,A1|EM|FH|NJ),gV=N16(EM|KW|NQ,Dx|Eq|JA,Dr|Fp|Ne,FN|NJ|Nh,FN|KS|NP,EW|Fr|Ne,EO|Eq|JB,ON|Oi,I6|Jh|OB,Dq|EY|S8,Ag|DG|EZ|Fy,DG|IA|Nb,Eb|KS|Kj,E3|Eq|Is,D7|Dy|Oq,AH|KS|Sa),gW=N16(D8|IA|SY,D7|KR|Sb,A0|D7|Ea|Je,D7|Ip|Nd,Dp|Fw|Io,DG|Ip|LL,AI|Nk|Se,AE|Eq|Sd,D8|IE|Kr,ON|SV,Fk|Fz|S6,FR|Ia|Io,FX|KT|OF,Dx|Ic|Ni,A0|DG|Dr|I1,EW|Ie|Nk),gX=N16(EO|Js|Nj,En|KW|OI,Aj|Jy|Ni,l|AG|KW|Lp,D8|IF|Jx,D7|IE|Lo,Dq|OA|Og,Im|Io|Lv,D7|Ki|Lx,Ek|Eq|If,Dw|K7|Nl,D7|EJ|OH,EA|Ih|KT,Dp|I4|Nj,Di|Eq|Ij,Dq|IF|Jf),gY=N16(AI|JW|S6,AZ|L5|Nx,Il|L5|Ny,QG|Dc|E8|Ej,q|QG|VH|DV|Ef,DQ|DV|IR|JX,b|Jj|SL,Eo|Ji|Oe,f|DN|Df|Jk,A9|DK|Ea|Jh,l|DN|FH|Ji,Ay|DK|DV|Dp,Di|Ji|Nv,s|DN|DY|I6,Dc|EY|LK,s|EZ|SO),gZ=N16(k|A5|DY|EV|Fc,A|Eb|SL,A|DY|Dd|E3,DN|Dy|LK,F9|FO|LR,AB|DK|FA|Ib,FG|FV|ST,Ep|JR|LR,EI|LO|O0,AC|DQ|ED|Ib,FX|JL|ST,DY|EB|LY,E9|Jq|Kx,DY|Ej|Lg,Ef|Ju|Kx,Al|DY|En|JL);
u32 ga=N16(FE|KN|Lm,I9|L1|Ln,ID|IL|Lm,FO|Fv|Ln,DK|E2|Fa|Kd,EF|L2|Lu,c|DK|EJ|IB,EA|Lu|O2,DQ|Do|E2|K3,As|Df|Ey|N1,DQ|E1|Ek|JJ,E3|Kw|SO,p|Df|Dy|JR,W|D4|DQ|Kh,AU|DN|DQ|JY,I|t|A4|DP|L3),gb=N16(FH|LM|NC,t|j|DW|Dd|Ff,t|f|Kb|Ow,DH|KN|Ok,DW|Jj|Nc,Fk|IC|LM,Ae|Ay|DW|FR,b|AY|DW|LH,A|DH|DV|F9,A|Ae|DP|FA,k|DU|DW|Nr,s|Ae|DH|Ep,s|DF|DW|EI,DH|ED|LH,EY|IB|LQ,g|DH|EZ|ID),gc=N16(DO|De|Do|FV,DP|Dc|Eb|JI,E3|JI|Ow,Dy|Kh|LQ,AB|De|FX|J8,Ej|JM|Jq,DH|Ef|LY,EB|JM|Ju,DH|E9|Lg,A9|DW|En|J8,Et|Ll|Na,m|De|EF|Lk,EJ|Ll|O2,a|De|EA|IB,DH|Fa|SU,c|DF|I9|JM),gd=N16(c|DH|FO|IL,DW|ID|Lz,i|DP|Dm|Kc,Av|De|EH|N1,DP|K4|O3,p|DP|EI|IQ,Dc|De|ED|Kw,W|D2|DP|O5,Ad|Al|DP|LF,Dk|Iq|NI,Dk|KI|Nn,s|Dd|Dl|Dx,A|DF|DT|Dr,Dl|IX|SU,Dc|Dl|Et|IY,DN|Dk|EW|JI),ge=N16(g|EE|EO|L1,AU|Eo|Fc|LV,Do|Jp|NX,Ea|ID|LW,DT|Jp|Nt,Dp|Kf|LW,Di|LV|O4,DN|Ld|NU,FF|Jt|NX,Aa|Dl|La|O4,DT|Jt|KZ,h|Dl|FO|Fk,FR|ID|Ld,a|Dc|Fu|JN,a|Dk|Fm|JR,c|Db|EX|IO),gf=N16(c|Dl|EN|IQ,Dk|FS|Fc|JJ,r|i|DU|EE|FK,p|Dx|EE|IB,p|Dk|Dr|FO,Ac|Dk|EP|L2,F|JN|SM,Ac|DF|ET|JN,F|X|AU|Al|Dk,Oj|SN,Oh|SK,D|AJ|Db|LS,g|Ae|Ef|Fs,EY|Ft|Jq,EZ|Fs|LX,y|A5|Jn|SK);
u32 gg=N16(Eb|Ei|LX,n|DU|E3|IU,Dy|Ft|Jp,F9|Ft|Ju,FA|Fs|Le,JS|La|SN,Ei|Ep|Le,h|Al|EI|IU,ED|Ft|Jt,D|DF|F8|FZ,a|Dd|F3|FQ,DN|Ei|Ly,F7|FK|Lr,D|EX|FD|Ig,i|D5|EN|Fs,p|DN|EB|Fs),gh=N16(D|p|E9|Kk,DV|FQ|Kq,Db|IT|JZ,IT|Jd|L3,Ae|FQ|Ja,F9|FW|Oo,An|FA|SH,FW|Kk|Ns,E5|Ep|SH,AJ|EI|FW|Kg,Af|DU|ED|FW,DV|EY|Op,An|EZ|Om,DU|Np|OO,E5|Eb|Om,E3|Ir|OO),gi=N16(Al|Dy|Op,a|Al|FS|KE,FK|I7|Lk,Dd|E5|F8|Lq,DF|DX|F3|Lq,Fu|N0|SJ,Fm|N0|Oz,An|Dd|Ej|N3,AF|Ef|Ir|N3,AR|Db|FL|I7,u|DV|IN|KE,AR|NC|O9,u|Dc|I7|IP,Ej|LZ|SJ,Ef|LZ|Oz,AZ|E1|En|KG),gj=N16(d|DV|FZ|KY,D6|E1|I9|Lh,A9|FZ|Fb|IL,DX|E2|Fv|Lh,d|Ae|I3|Ke,d|DD|EF|Lt,At|EJ|I3|NG,c|D5|EA|KG,Ae|Es|K3|NF,AC|Ey|Fb|Ig,Ek|N2|NH,d|Dm|E3|Ii,Dy|N5|NI,D4|LI|Nx,JY|NF|Of,e|AY|En|SE),gk=N16(e|E2|FZ|Ke,EF|Li|SI,EJ|Il|Nw,EA|Li|SS,D5|KY|NR,e|DD|I9|Lr,IC|IL|NR,Az|KI|Lz,D5|Fh|K3|NL,AB|EH|Ig|Il,e|DU|EC|N2,e|Dc|EI|Ii,ED|KI|N5,A9|D2|Il|LI,LF|NL|Oe,Ae|D6|Ej|Jz),gl=N16(Af|Db|Ef|Jz,DU|E6|EW|K1,EO|K1|SF,Ae|Az|F8|K8,AD|F3|K8|Nv,An|DF|Ez|NT,Al|DD|EP|L8,X|AF|AW|Dd|NT,An|DN|ET|L8,Dx|E1|E5|K2,DO|DX|Dr|K2,FS|K9|SS,AA|FK|IC|K9,Af|DN|FL|NV,IN|L9|SI,Jg|Kk|NV);
u32 gm=(~((Af|DF|IP|L9)&(An|E1|EX|N4)&(AF|EN|Kg|N4)&(Az|Na|Ob)&(u|k|E2|E6|FL)&(E6|KN|Oc)&(AF|Da|Dm|LD)&(KO|Kq|Nz)&(l|JZ|SE)&(AF|Ab|Jd|Nc)&(Ir|Ja|KO)&(M|An|Db|JY)&(K|QS|u|rT|Ae|DD)))&1u;
gmask64_t o;o.lo=g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(gA<<10u)|(gB<<11u)|(gC<<12u)|(gD<<13u)|(gE<<14u)|(gF<<15u)|(gG<<16u)|(gH<<17u)|(gI<<18u)|(gJ<<19u)|(gK<<20u)|(gL<<21u)|(gM<<22u)|(gN<<23u)|(gO<<24u)|(gP<<25u)|(gQ<<26u)|(gR<<27u)|(gS<<28u)|(gT<<29u)|(gU<<30u)|(gV<<31u);o.hi=gW|(gX<<1u)|(gY<<2u)|(gZ<<3u)|(ga<<4u)|(gb<<5u)|(gc<<6u)|(gd<<7u)|(ge<<8u)|(gf<<9u)|(gg<<10u)|(gh<<11u)|(gi<<12u)|(gj<<13u)|(gk<<14u)|(gl<<15u)|(gm<<16u);return o;}
ALWAYS_INLINE gmask64_t bool_r47_s1_lo10_pb1(u32 R,u32 ws){
u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,A=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,M=(R>>18u)&1u,rJ=(R>>19u)&1u,b=(R>>20u)&1u,g=(R>>21u)&1u,d=(R>>22u)&1u,e=(R>>23u)&1u,a=(R>>24u)&1u,f=(R>>25u)&1u,h=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,rT=(R>>29u)&1u,rU=(R>>30u)&1u;
u32 RA=rA^1u,F=A^1u,m=M^1u,r=b^1u,j=g^1u,k=d^1u,n=e^1u,u=a^1u,p=f^1u,v=h^1u,RT=rT^1u;
u32 wB=ws&1u,wC=(ws>>1u)&1u,wE=(ws>>2u)&1u,wF=(ws>>3u)&1u,wG=(ws>>4u)&1u,wH=(ws>>5u)&1u,wJ=(ws>>6u)&1u,wR=(ws>>7u)&1u,wS=(ws>>8u)&1u,wU=(ws>>9u)&1u;
u32 W=wB&rB,qB=(wB^1u)&rB,uB=wB&(rB^1u),vB=(wB^1u)&(rB^1u),X=wC&rC,qC=(wC^1u)&rC,uC=wC&(rC^1u),vC=(wC^1u)&(rC^1u),Y=wE&rE,qE=(wE^1u)&rE,uE=wE&(rE^1u),vE=(wE^1u)&(rE^1u),Z=wF&rF,qF=(wF^1u)&rF,uF=wF&(rF^1u),vF=(wF^1u)&(rF^1u),pG=wG&rG,qG=(wG^1u)&rG,uG=wG&(rG^1u),vG=(wG^1u)&(rG^1u),pH=wH&rH,qH=(wH^1u)&rH,uH=wH&(rH^1u),vH=(wH^1u)&(rH^1u),c=wJ&rJ,i=(wJ^1u)&rJ,q=wJ&(rJ^1u),l=(wJ^1u)&(rJ^1u),I=wR&rR,J=(wR^1u)&rR,x=wR&(rR^1u),y=(wR^1u)&(rR^1u),pS=wS&rS,qS=(wS^1u)&rS,uS=wS&(rS^1u),N=(wS^1u)&(rS^1u),w=wU&rU,s=(wU^1u)&rU,T=wU&(rU^1u),U=(wU^1u)&(rU^1u);
u32 PB=W^1u,QB=qB^1u,UB=uB^1u,VB=vB^1u,PC=X^1u,QC=qC^1u,UC=uC^1u,V=vC^1u,PE=Y^1u,QE=qE^1u,UE=uE^1u,VE=vE^1u,PF=Z^1u,QF=qF^1u,UF=uF^1u,VF=vF^1u,PG=pG^1u,QG=qG^1u,UG=uG^1u,VG=vG^1u,PH=pH^1u,QH=qH^1u,UH=uH^1u,VH=vH^1u,D=c^1u,K=i^1u,E=q^1u,L=l^1u,P=I^1u,Q=J^1u,UR=x^1u,S=y^1u,PS=pS^1u,QS=qS^1u,US=uS^1u,VS=N^1u,t=w^1u,z=s^1u,UU=T^1u,VU=U^1u;
u32 A0=W|qC,A1=qB|qC,A2=X|qB,A3=W|X,A4=uS|T,A5=N|U,A6=T|N,A7=uS|U,A8=Y|qF,A9=Y|Z,AA=Z|qE,AB=qE|qF,AC=qG|qH,AD=uG|uH,AE=vG|vH,AF=pH|qG,AG=uG|vH,AH=pG|pH,AI=uH|vG,AJ=pG|qH,AK=uE|uF,AL=uF|vE,AM=uE|vF,AN=vE|vF,AO=I|pS,AP=J|qS,AQ=uB|RA,AR=x|A4,AS=vB|RA,AT=pS|J,AU=I|qS,AV=x|A6,AW=x|A5,AX=U|RT,AY=x|A7,AZ=y|A5,Aa=y|A6,Ab=y|A4,Ac=y|A7,Ad=i|A0,Ae=T|RT,Af=q|A0,Ag=i|A2,Ah=l|A1,Ai=l|A3,Aj=c|A1,Ak=q|A2,Al=c|A3,Am=vC|AQ,An=q|AD,Ao=U|QS,Ap=uC|AS,Aq=l|A2,Ar=qB|PC,As=i|A1,At=uC|AQ,Au=vC|PB,Av=l|A0,Aw=W|PC,Ax=q|AI,Ay=vC|QB,Az=U|PS,D0=W|QC,D1=uC|QB,D2=vC|AS,D3=c|A2,D4=qB|QC,D5=qE|QF,D6=uC|PB,D7=T|QS,D8=vF|QE,D9=A9|AC,DA=c|A0,DB=q|AG,DC=F|AN,DD=Y|QF,DE=i|A3,DF=q|AE,DG=T|PS,DH=vF|PE,DI=l|AL,DJ=Y|PF,DK=uF|PE,DL=F|AK,DM=F|AM,DN=A8|AF,DO=pG|PH,DP=qE|PF,DQ=uF|QE,DR=uH|PG,DS=F|AL,DT=A8|AC,DU=AA|AC,DV=AB|AH,DW=qH|UG,DX=uG|VH;
u32 DY=A8|AH,DZ=A9|AF,Da=A9|AJ,Db=AA|AF,Dc=AA|AH,Dd=AA|AJ,De=AB|AC,Df=pG|QH,Dg=qG|PH,Dh=uH|QG,Di=vH|PG,Dj=pH|UG,Dk=w|AO,Dl=qG|QH,Dm=J|D7,Dn=uG|UH,Do=vH|QG,Dp=l|AE,Dq=N|rT,Dr=Q|A6,Ds=A8|AJ,Dt=AB|AF,Du=pH|VG,Dv=I|Ao,Dw=s|AT,Dx=vG|UH,Dy=P|A5,Dz=z|AT,E0=M|AE,E1=AO|Ae,E2=I|Az,E3=I|DG,E4=pS|UR,E5=w|AP,E6=i|A,E7=J|Ao,E8=s|AO,E9=s|AP,EA=q|A3,EB=x|US,EC=l|AG,ED=P|A4,EE=P|A7,EF=t|AO,EG=Q|A5,EH=M|AD,EI=v|AV,EJ=A9|AH,EK=AT|AX,EL=c|AL,EM=qF|UE,EN=qF|VE,EO=qH|VG,EP=uE|VF,EQ=q|A1,ER=vE|VF,ES=vG|VH,ET=t|AP,EU=K|A0,EV=z|AP,EW=m|Af,EX=n|AW,EY=p|Ab,EZ=v|AR,Ea=AB|AJ,Eb=AU|AX,Ec=AU|Ae,Ed=c|AM,Ee=i|AK,Ef=J|Az,Eg=s|AU,Eh=x|Dq,Ei=l|AD,Ej=D|A1,Ek=t|AU,El=Q|A7,Em=M|AI,En=g|Ah,Eo=d|Ai,Ep=m|Ah,Eq=r|Ad,Er=k|AR,Es=k|Ac,Et=u|AW,Eu=u|AY,Ev=p|Aa,Ew=v|AZ,Ex=AN|Ar,Ey=AP|AX,Ez=Z|UE,F0=Z|VE,F1=c|A,F2=pS|S,F3=uE|UF,F4=vE|UF,F5=l|AI;
u32 F6=y|US,F7=K|A2,F8=z|AO,F9=UB|RA,FA=L|A3,FB=M|AG,FC=g|Ai,FD=m|Ak,FE=r|Aj,FF=j|AV,FG=n|AY,FH=n|Aa,FI=u|Ab,FJ=p|AY,FK=v|AY,FL=v|Ac,FM=AK|Ay,FN=AN|Am,FO=AT|Ae,FP=c|AH,FQ=w|AU,FR=i|AJ,FS=i|AL,FT=i|AM,FU=J|DG,FV=s|y,FW=uS|rT,FX=D|A3,FY=Q|A4,FZ=z|AU,Fa=b|j,Fb=g|Ak,Fc=d|j,Fd=d|Af,Fe=d|Ah,Ff=F|AC,Fg=F|AF,Fh=n|Ab,Fi=u|Aa,Fj=p|AR,Fk=p|AW,Fl=v|Aa,Fm=AI|DI,Fn=AM|Au,Fo=AP|Ae,Fp=c|AJ,Fq=I|D7,Fr=w|AT,Fs=i|V,Ft=i|AH,Fu=P|A6,Fv=t|AT,Fw=E|A0,Fx=E|AD,Fy=L|A1,Fz=L|AG,I0=b|k,I1=b|DF,I2=g|Af,I3=d|Ak,I4=e|AK,I5=m|Ai,I6=r|Ag,I7=r|Al,I8=j|AZ,I9=u|Ac,IA=p|AZ,IB=v|AW,IC=v|Ab,ID=A3|Ax,IE=AK|Am,IF=AK|Ar,IG=AO|AX,IH=c|AF,II=c|AN,IJ=qC|F9,IK=i|AC,IL=qS|UR,IM=qS|S,IN=x|UU,IO=x|VS,IP=l|m,IQ=y|N,IR=y|t,IS=D|A0,IT=D|A2,IU=UC|AS,IV=E|A2,IW=E|AI,IX=M|A8,IY=b|AB,IZ=g|AK,Ia=d|DB,Ib=e|A8,Ic=a|A9,Id=a|An;
u32 Ie=f|A9,If=f|DF,Ig=h|A9,Ih=m|Aq,Ii=m|Av,Ij=r|As,Ik=j|D3,Il=k|AZ,Im=k|DA,In=n|AR,Io=u|AR,Ip=u|AV,Iq=p|AV,Ir=p|Ac,Is=A1|Ax,It=AA|AX,Iu=AA|DO,Iv=AA|DR,Iw=AB|DO,Ix=AB|DR,Iy=AD|DI,Iz=AE|Av,J0=AG|Aq,J1=AG|DI,J2=AK|At,J3=AM|At,J4=AM|Aw,J5=AN|Ap,J6=AN|Ay,J7=X|F9,J8=w|Eh,J9=i|j,JA=s|E4,JB=s|EB,JC=q|Ab,JD=q|D0,JE=l|D1,JF=PB|V,JG=PG|UH,JH=PG|VH,JI=t|AB,JJ=t|Eh,JK=QB|Fs,JL=QE|VF,JM=K|A3,JN=z|E4,JO=z|EB,JP=VB|RA,JQ=L|A2,JR=L|AI,JS=S|Ao,JT=VU|IQ,JU=M|Dg,JV=M|Dh,JW=b|Ak,JX=b|DB,JY=g|DB,JZ=g|EI,Ja=d|EZ,Jb=e|AL,Jc=e|DV,Jd=e|DZ,Je=e|De,Jf=e|E7,Jg=e|E8,Jh=e|EG,Ji=a|j,Jj=a|k,Jk=a|n,Jl=a|Eg,Jm=f|n,Jn=f|u,Jo=f|AM,Jp=f|E5,Jq=h|AI,Jr=h|DB,Js=h|DY,Jt=F|AH,Ju=F|AJ,Jv=m|EA,Jw=m|FA,Jx=r|AW,Jy=r|Ab,Jz=r|D3,K0=r|DE,K1=j|Ad,K2=j|As,K3=k|AY,K4=k|Aa,K5=k|Ag,K6=k|DE,K7=n|AV,K8=n|AZ,K9=A1|An,KA=A8|Df,KB=A8|Di;
u32 KC=A8|Dl,KD=A8|Do,KE=AA|Df,KF=AA|Di,KG=AD|Af,KH=AD|Ak,KI=AE|Aq,KJ=AE|DI,KK=AE|DM,KL=AE|DS,KM=AG|Ah,KN=AG|Av,KO=AK|An,KP=AK|D6,KQ=AL|Aw,KR=AM|Ap,KS=AM|D6,KT=AN|At,KU=AN|D0,KV=AN|D4,KW=AN|D6,KX=AR|Fa,KY=AV|I0,KZ=Ae|F2,Ka=Ae|F6,Kb=Ap|E6,Kc=X|JP,Kd=c|j,Ke=c|DX,Kf=w|n,Kg=w|u,Kh=i|PB,Ki=i|Ex,Kj=s|DA,Kk=q|AW,Kl=x|FW,Km=uS|IN,Kn=l|AV,Ko=N|IN,Kp=PE|UF,Kq=PE|VF,Kr=D|Aa,Ks=t|j,Kt=QE|UF,Ku=QG|UH,Kv=UC|Kh,Kw=E|A1,Kx=E|AE,Ky=UR|Az,Kz=V|AS,L0=L|AD,L1=L|AE,L2=VS|FV,L3=VS|IR,L4=A|AY,L5=A|AZ,L6=A|At,L7=b|AD,L8=b|AI,L9=b|D9,LA=b|DN,LB=b|DU,LC=b|Dt,LD=b|Ei,LE=b|FL,LF=b|Fi,LG=g|A8,LH=g|DN,LI=g|Ea,LJ=g|Es,LK=g|J5,LL=d|DF,LM=d|E2,LN=e|Ax,LO=e|D9,LP=e|DT,LQ=e|Dt,LR=e|Fr,LS=a|AB,LT=a|DL,LU=a|DY,LV=a|Dd,LW=a|Fo,LX=a|IC,LY=f|AB,LZ=f|AI,La=f|DB,Lb=f|DN,Lc=f|DT,Ld=f|DU,Le=f|Db,Lf=f|Dd,Lg=h|u,Lh=h|AD,Li=h|AE,Lj=h|DF;
u32 Lk=h|DN,Ll=h|DU,Lm=h|Da,Ln=h|Dc,Lo=h|EK,Lp=m|Fy,Lq=r|AR,Lr=j|AW,Ls=j|Al,Lt=j|Ay,Lu=k|AW,Lv=k|Aj,Lw=u|AZ,Lx=A3|An,Ly=A9|Ah,Lz=A9|DR,N0=A9|Di,N1=AB|Ad,N2=AB|Dl,N3=AD|D8,N4=AD|Eo,N5=AD|FC,N6=AD|Fe,N7=AE|DC,N8=AE|DL,N9=AG|Af,NA=AG|Ai,NB=AG|D5,NC=AG|I3,ND=AI|Af,NE=AI|DL,NF=AI|Eo,NG=AL|Au,NH=AL|D2,NI=AL|JY,NJ=AM|D2,NK=AR|DD,NL=AR|DH,NM=AR|DM,NN=AW|IP,NO=AY|Ap,NP=Aa|Au,NQ=Aa|EN,NR=Ab|E0,NS=Ac|IJ,NT=Ad|DC,NU=Ad|DW,NV=Ad|Ey,NW=Ad|Ff,NX=Af|Ig,NY=Ag|D5,NZ=Ag|Dn,Na=Ai|Ig,Nb=Aj|D9,Nc=Aj|Dj,Nd=Aj|Du,Ne=Aj|Ek,Nf=Aj|Fg,Ng=Al|D8,Nh=Al|DX,Ni=Al|Dj,Nj=Al|Fc,Nk=Am|E6,Nl=Am|EP,Nm=Am|F4,Nn=Am|K7,No=An|D0,Np=An|D5,Nq=An|FN,Nr=Ap|DW,Ns=Aq|Dg,Nt=Aq|Do,Nu=Aq|Ie,Nv=Ar|Ee,Nw=As|Db,Nx=As|De,Ny=As|IX,Nz=Au|EH,O0=Au|EL,O1=Av|DO,O2=Av|E3,O3=Av|IY,O4=Av|JI,O5=Aw|Dy,O6=D0|Dv,O7=D1|Dp,O8=D1|Ee,O9=D2|DX,OA=D2|EM,OB=D2|ER,OC=D2|Ed,OD=D2|F0,OE=D3|IX,OF=D4|Dp,OG=D4|J1,OH=D6|Lu;
u32 OI=D8|EC,OJ=DE|DZ,OK=DE|EZ,OL=DR|EA,OM=Db|FO,ON=De|IL,OO=Dh|EQ,OP=Dl|EQ,OQ=Dq|FV,OR=Dt|IO,OS=EA|IY,OT=EQ|Ie,OU=Ez|FP,OV=F3|FR,OW=FV|FW,OX=FW|IR;
u32 g0=N16(AY|Ax|J6,AZ|EC|J4,AV|Db|FD,AZ|DT|F7,Ac|Da|I7,Aj|Dc|FH,Al|Dt|FI,Aj|Ea|FJ,DE|DV|Ew,Ag|Ds|EK,Al|EF|EJ,qC|i|DT|E9|JP,c|UC|AQ|DV|E8,Ap|E0|Ee|Fr,E8|IW|J5,b|At|Eg|Iy),g1=N16(D2|Dk|EC|I4,a|Dp|FQ|J3,D2|E9|Ei|Jo,E8|J3|Jr,s|An|Eh|J5,UU|At|IQ|J1,Au|DV|E5|F1,D6|E5|EN|IK,D1|E5|ER|IH,Au|Du|Eg|II,i|Dx|E8|KW,g|Eg|F5|Fn,d|D1|E8|Fm,s|Au|IM|KO,EC|KP|L2,Ar|DT|Dk|E6),g2=N16(D4|Dk|EM|FP,D0|Dk|EP|FR,Ar|DW|Dw|FT,D4|DX|E9|Ed,Dw|Ex|JY,AK|D0|E9|Ia,Ar|JA|KJ,AL|Ax|D4|JB,Al|DS|Dw|EH,AG|DM|Dk|FA,FQ|JW|N8,DS|Jg|ND,DC|Jl|KH,Af|Jp|N7,Aq|DC|Dk|Jq,Ai|J8|KK),g3=N16(Ak|JT|NE,Ad|DQ|Dw|E0,AI|DH|Dk|Fw,Ah|DK|FQ|L7,DQ|Jg|NA,AE|Ah|D8|Jl,Ai|Jp|N3,A1|D8|Dk|Jr,DH|J8|KG,DK|JT|KM,Aj|DP|Dw|Em,AE|DD|Dk|Fy,b|DJ|FQ|N9,DP|Jg|KH,D5|Jl|ND,Ak|Jp|NB),g4=N16(Av|D5|Dk|Lh,DD|J8|KM,DJ|JT|KG,AA|Al|Dk|JV,Dw|FA|KD,E9|JW|N0,Af|Iv|LR,Ak|Dh|E5|LS,Af|Di|Eg|LY,h|Aq|Dw|Ix,Ai|KB|OQ,Ak|Ko|Lz,AA|Ad|FQ|JU,E9|Fw|KC,b|Df|Dw|Ly,e|Ai|E5|Iu),g5=N16(Ah|Dg|Fr|LS,Ai|Df|E8|LY,h|E9|EQ|Iw,Af|KA|OW,DO|Km|Ly,m|DZ|Dk|FC,d|Dt|Ep|FQ,w|DY|F2|Jv,w|Ds|F6|Ii,g|De|Dw|FX,d|D9|E9|Ej,Dd|JA|JM,Dc|IS|JB,g|Dd|E9|I6,d|Ds|Dw|Eq,s|Jz|ON);
u32 g6=N16(s|Ij|OR,EJ|K1|LR,Ag|DN|E5|Ji,f|Ds|Eg|K1,Dw|Ik|Js,Ea|Ls|OQ,j|Ag|Dc|Ko,E5|Jc|K5,Ad|Db|Fr|Jj,E8|K5|Lf,E9|Im|Ln,Da|Lv|OW,k|Ad|DY|Km,DA|DN|E4|Kf,DE|DT|EB|Kf,D3|EJ|IL|Kg),g7=N16(As|Da|IO|Kg,p|D9|IM|Kj,p|L2|OJ,v|Ag|DZ|JA,v|JB|Nb,s|P|DE|DU|Dq,N|Q|UU|D3|Dt,I|QS|rT|Db|Kj,J|QS|UU|Nx,EC|IJ|NM,Ax|J7|NL,Dp|Kc|NK,l|KD|NS,q|AZ|J7|KC,De|Kd|NS,c|D9|Il|Kc),g8=N16(i|Dd|EE|IJ,c|Dc|E2|J7,Aa|Ax|DC|IU,Aa|Kz|OI,V|AQ|Aa|Np,IU|Ix|Kk,l|AY|Iw|Kz,AW|DY|IU|J9,AQ|Dc|Fs|K3,c|DZ|EG|IU,AS|D9|E7|Fs,Da|L6|NN,DV|Kr|L6,Db|Jy|Kb,D9|K8|Nk,Ds|I9|Kb),g9=N16(DN|Fj|Nk,Ap|DT|F1|Fl,At|Dt|F1|FO,DU|F8|Kb,m|AF|Am|Ez|Kk,K|AC|Am|NQ,Fp|Jy|OD,At|K8|OU,I9|IH|OA,At|EM|Fj|Fp,Fl|Ft|OA,Am|EN|FO|FR,F8|FP|OD,AC|D2|F3|NN,AF|Kr|OB,Ft|Jy|Nm),gA=N16(Ap|K8|OV,I9|IK|Nl,Ap|EP|Fj|Ft,Fl|Fp|Nl,FO|FP|OB,F8|FR|Nm,Aa|EO|IP|J2,D|AW|Du|KT,r|Dj|FS|NO,DW|Ee|Nn,Ap|EO|FT|Io,Am|Dj|FT|Ir,Ed|IB|Nr,At|Dj|IG|II,FS|Fv|Nr,m|ES|IE|JC),gB=N16(K|AY|Dx|FN,D2|Dn|EL|Jx,In|J2|Ke,ES|Ip|OC,At|Dn|Ed|IA,FK|FT|O9,i|Dn|Eb|FN,EL|ET|O9,j|Aa|At|E0|EL,k|NR|OC,i|FB|Fu|KT,c|EH|FN|Fq,J3|JR|Lr,JR|K3|NH,EG|Fx|J2,E7|Fz|IE);
u32 gC=N16(Fa|KO|NO,AW|I0|Nq,b|El|F5|KR,Ef|I1|NJ,NI|Nn,DF|Io|LK,g|Ir|Nq,EC|IB|LK,g|Ei|IG|J3,Ap|DB|Fv|IZ,Ia|In|KR,IE|Ip|LL,d|Ap|IA|KO,d|EC|FK|IE,d|D2|Eb|Iy,ET|FN|Ia),gD=N16(e|Dp|Dr|FN,Dm|KT|LN,a|Ap|FY|J1,FU|Id|NH,f|Am|EE|Fm,AL|At|E2|If,AL|Ap|EG|Lj,h|D2|E7|Fm,AX|Ax|F2|J2,t|Dp|E4|KR,AX|Dp|F6|IE,t|Ax|EB|NJ,Ab|Da|IP|JF,D|AY|DV|JF,Db|JK|Jx,D9|In|Kv),gE=N16(Ds|Ip|JK,DN|IA|Kv,c|QB|V|DT|FK,c|Dt|Eb|JF,DU|ET|JK,D1|L4|OI,D6|L4|Np,A|Ay|Ix|JC,A|Aa|Iw|JE,Ab|DY|E6|Lt,D6|Dc|E6|K4,Ay|DZ|ED|F1,D1|D9|E3|E6,QF|VE|AY|Au|Dp,Ab|Do|EN|JE,q|Ay|Dl|NQ),gF=N16(AC|Ab|D1|EM|Kd,c|AC|Au|F0|K4,D1|ED|Ez|FR,Ay|E3|OU,D6|Dh|ER|JC,l|Dg|ER|NP,AF|Ab|D6|EP|J9,i|AF|Ay|F4|K4,D6|ED|F3|FP,Au|E3|OV,PH|VG|AN|AW|JE,AY|Du|FT|Lt,Du|FS|OH,c|Dj|El|FM,DW|Ef|O8,D1|Dx|Ed|Lr),gG=N16(Dx|K3|O0,Dn|EG|O8,E7|FM|Ke,K|FM|NR,r|Ed|FB|NP,n|Ac|D1|EH|II,Em|Lw|O0,D1|EL|FB|Iq,FS|IC|Nz,Ay|Ee|FB|Fo,Ed|FZ|Nz,Jx|L0|NG,AK|D1|Fz|In,Fn|Ip|L1,AM|D1|IA|L0,E|AG|FK|Fn),gH=N16(Eb|Fx|J6,ET|Fz|NG,I1|K7|KS,FM|Io|JX,b|Ax|Ir|KP,b|Dp|FM|IB,b|Au|Fm|IG,Fv|I1|J6,Ax|IZ|OH,g|Ay|El|Iy,D1|Ef|NI,d|EG|Ei|KS,E7|Fn|Ia,An|D6|Et|Jb,Ay|DF|Ev|Jb,e|D6|EZ|Fm);
u32 gI=N16(Ec|I4|O7,EV|KS|LN,a|DB|EY|KW,a|EI|Ei|J6,a|E1|EC|Fn,Dz|FM|Id,f|Dp|Ew|KW,D1|EK|F5|Jo,EF|If|KP,Eb|Fn|Lj,h|ET|F5|FM,AN|Ky|O7,Au|KJ|OX,Ax|D0|DH|L5,DD|L5|OF,A|Aw|KD|Kn),gJ=N16(A|AR|JD|KC,Aw|De|F1|FF,D4|D9|Er|F1,Aw|Dd|Dr|E6,D0|Dc|Dm|F1,QF|UE|AZ|An|Ar,AV|DR|EM|JD,l|AR|Aw|DO|EM,D0|EN|FF|Ft,Ar|Er|Ez|Ft,D0|Dr|F0|IH,Aw|Dm|F0|IK,D4|Di|EP|Kn,q|AR|Ar|Df|EP,D4|ER|FF|Fp,Aw|Er|F3|Fp),gK=N16(D4|Dr|F4|IK,Ar|Dm|F4|IH,QH|UG|AM|Ac|JD,Aw|DW|I8|II,c|AK|D4|DW|Es,EO|FS|O5,Du|EL|O6,Ac|DX|J9|KU,DX|Il|Nv,D0|EE|EL|ES,Aw|Dx|E2|FS,D|AV|EH|KQ,Em|Ki|Lq,D0|E0|EX|FT,Eu|FB|Nv,D0|EY|Ee|Em),gL=N16(c|E0|EI|IF,Aw|E1|EL|Em,Dz|E0|Ki,r|Ac|IF|Kx,AL|D0|FH|IW,Ex|FI|Fx,FJ|KU|Kx,Ew|Ex|JR,EK|J4|L1,EF|IF|IW,Fh|KV|LD,Aw|Fm|LF,b|Fk|OG,An|KQ|LE,Ey|IF|JX,Ek|J4|LD),gM=N16(LJ|OG,DF|IZ|O5,F5|IZ|O6,EE|KV|LL,Ex|F5|LM,I4|I9|OF,Aw|Ei|Fj|I4,D4|DB|Fl|I4,FO|Jb|No,e|EC|F8|KV,a|AM|D4|F5|Iq,DF|J4|LX,Ax|Ex|LW,a|Aw|FZ|KJ,An|D4|FK|Jo,Eb|KU|La),gN=N16(f|D4|ET|Iy,Ei|Ex|Lo,EF|Jr|KQ,AM|JS|No,An|IF|JJ,AV|Ep|F0|Ju,AZ|EM|Ej|Jt,Ac|Eq|Ez|Fg,Ag|F0|FH|Ff,Ad|EN|FI|Ju,Ag|EN|FJ|Fg,DA|EN|Ew|Ff,EK|EM|Nf,EF|Ez|NW,AV|EW|F4|Jt,AZ|EP|EU|Ju);
u32 gO=N16(Ac|F3|FE|Ff,Al|F4|FH|Fg,Aj|ER|FI|Jt,Al|ER|FJ|Ff,As|ER|Ew|Fg,EK|EP|NW,EF|F3|Nf,AZ|DS|Dj|FD,AV|DM|DW|F7,AR|DL|EO|I7,DS|EX|Nd,DC|Eu|Ni,Aj|DC|EO|EY,DC|DE|Du|EI,Ag|DM|E1|EO,Al|DL|Du|Dz),gP=N16(Ac|DS|Dn|Ep,DX|Ej|NM,AV|DL|ES|Eq,Ag|DS|Dx|FG,Dn|Et|NT,Ag|DC|ES|Ev,DA|DC|Dx|EZ,Aj|DM|ES|Ec,Ad|DL|Dx|EV,Ag|DL|EH|I8,EH|Es|NT,D3|DM|Dy|Em,As|DM|Dv|E0,AG|DC|FF|IV,AG|DL|Er|Fw,Dr|JQ|KL),gQ=N16(A1|DS|Dm|IW,Ai|KL|KX,Ah|KK|KY,A3|DC|FY|JX,Av|DC|FU|L7,EX|En|NE,DM|Eu|N5,EY|En|KK,DM|ID|JZ,E1|Fb|N7,AI|DS|Dz|FC,DC|FG|NF,DS|Et|N6,Eo|Ev|KL,DS|Is|Ja,Ec|Fd|N8),gR=N16(AI|DM|EV|Fe,DM|Jh|K9,DM|J0|Jf,El|ID|LT,Ef|Iz|LT,A1|DL|ED|La,f|AD|Aq|DL|E3,Ai|DL|Dr|Lh,h|DL|Dm|N9,DS|J0|KZ,DC|JN|Lx,DS|K9|Ka,DC|JO|KN,AC|AV|I5|Kt,AF|AZ|FX|Kq,AH|Ac|I6|Kp),gS=N16(AJ|Ad|FH|Kt,AC|Ag|FI|JL,AH|Ad|FJ|JL,AJ|D3|Ew|JL,AH|Al|EK|Kq,AJ|Ag|EF|Kp,AZ|DQ|EO|Ep,AV|DH|Du|Ej,AR|DK|Dj|Eq,Ag|DQ|DW|EX,Ad|D8|EO|Eu,Ag|D8|Dj|EY,D8|DA|DW|EI,DH|E1|Nc,DK|Dz|NU,Ac|DQ|ES|FD),gT=N16(Dx|F7|NL,AV|DK|Dn|I7,Aj|DQ|DX|FG,ES|Et|Ng,Aj|D8|Dn|Ev,D8|DX|OK,DH|Ec|NZ,DK|EV|Nh,Aj|DK|E0|I8,E0|Es|Ng,As|DH|Dy|FB,D3|DH|Dv|EH,AI|D8|FF|Fy,AI|DK|Er|FA,A1|DQ|Dr|Fx,A2|DQ|Dm|Fz);
u32 gU=N16(DQ|KG|KX,DH|KH|KY,Av|D8|FY|L8,A3|D8|FU|I1,AG|DK|EX|Fb,AE|DH|Eu|I2,AD|DH|EY|Fb,DH|JZ|KN,E1|En|N3,AG|DQ|Dz|I2,AG|D8|FG|Fd,AE|DQ|Et|I3,AD|DQ|Ev|Fd,DQ|J0|Ja,DK|Ec|N4,DH|EV|NC),gV=N16(DH|Jh|KI,DH|Is|Jf,a|DK|El|KN,A3|DK|Ef|Id,Aq|DK|ED|LZ,A1|DK|E3|If,Af|DK|Dr|Li,Ai|DK|Dm|Jq,DQ|Is|KZ,D8|Iz|JN,DQ|KI|Ka,D8|ID|JO,AZ|DP|Du|EW,AV|DD|EO|EU,AR|DJ|DW|FE,DP|EX|Ni),gW=N16(D5|Eu|Nd,Al|D5|DW|EY,As|D5|Dj|EI,DD|E1|NU,DJ|Dz|Nc,Ac|DP|Dx|I5,ES|FX|NK,AV|DJ|DX|I6,Ad|DP|Dn|FG,Dx|Et|NY,Ad|D5|DX|Ev,D3|D5|Dn|EZ,DD|Ec|Nh,DJ|EV|NZ,Ad|DJ|Em|I8,Em|Es|NY),gX=N16(DA|DD|Dy|EH,DD|DE|Dv|FB,AE|D5|FF|Fw,AE|DJ|Er|IV,A0|DP|Dr|Fz,A3|DP|Dm|Fx,DP|KM|KX,DD|KY|NA,A1|D5|FY|I1,Aq|D5|FU|L8,DJ|EX|N5,AI|DD|En|Eu,AG|DD|EY|FC,DD|JZ|K9,E1|I2|NB,AD|DP|Dz|En),gY=N16(D5|FG|N6,DP|Et|NF,AG|DP|Ev|Fe,DP|Ja|Lx,DJ|Ec|NC,DD|EV|N4,DD|ID|Jh,DD|Iz|Jf,A1|DJ|El|Id,a|DJ|Ef|J0,A3|DJ|ED|If,DJ|LZ|O2,Ah|DJ|Dr|Jq,Ak|DJ|Dm|Li,DP|Iz|KZ,D5|Is|JN),gZ=N16(DP|ID|Ka,D5|JO|KI,AA|AR|Ep|Ku,QG|VH|A8|Ac|Ej,A9|AZ|Eq|JH,AA|Ag|Fh|JG,Fi|Ku|N1,AB|Ag|Fk|JH,AB|DA|FL|JG,A8|Aj|Ey|JH,A9|Ad|Ek|JG,A9|Ag|FF|JV,Er|JV|N1,DR|Dr|OE,Di|Dm|Ny,AB|Do|I8|IV);
u32 ga=N16(A9|Do|Es|Fw,Dy|JQ|KF,Dv|Iv|Kw,Ac|Ai|Fa|KF,AZ|Ah|I0|KB,Do|EE|OS,Dh|E2|O3,En|FH|Lz,A8|Dh|FC|FI,En|FJ|KB,Ew|LG|OL,AB|Di|EK|Fb,EF|FC|Iv,Eo|Fh|Ix,AA|Dh|Fe|Fi,Eo|Fk|KF),gb=N16(d|EQ|FL|Iv,Ey|Fd|N0,A8|DR|Ek|Fe,Fu|Ib|OO,Fq|Ib|Nt,ED|Ic|OL,Di|Ic|O2,Do|El|OT,Dh|Ef|Nu,Dh|Dy|Na,Do|Dv|NX,E4|It|Nt,Dh|EA|F2|JI,EB|It|OO,Do|F6|O4,j|A9|AR|Aj|JU),gc=N16(k|AB|AV|Al|JU,DO|FY|Ny,Df|FU|OE,j|Ac|Fy|N2,A9|Dl|FA|Il,EE|KE|Kw,E2|Iu|JQ,AZ|Af|Fa|KE,Es|JW|KA,Dl|Dy|O3,Dg|Dv|OS,A9|DO|Fb|Fh,A8|Dg|Fi|I2,Fb|Fk|KA,FL|LG|O1,AB|Df|En|Ey),gd=N16(Ek|I2|Iu,FH|Fd|Iw,AA|Dg|FI|I3,FJ|Fd|KE,d|Aq|Ew|Iu,A9|Df|EK|Eo,A8|DO|EF|I3,ED|Ib|Ns,E3|Ib|OP,Fu|Ic|O1,Df|EA|Fq|Ic,Dl|EG|Nu,Dg|E7|OT,Dg|EE|NX,Dl|E2|Na,IL|It|OP),ge=N16(Dg|IM|O4,IO|It|Ns,EA|L3|N2,DV|Jw|Lq,Ds|EX|Lp,D9|Eu|Jw,EJ|EY|Lp,E|m|A3|Da|EI,m|Dc|E1|IV,Dz|Ea|Jw,EW|FG|L9,b|Ds|Et|FD,EW|Ev|LA,b|DT|EZ|Ih,Ec|I5|LC,EV|FD|LB),gf=N16(EW|Er|LH,g|DV|Dr|Ih,m|Dm|EQ|LI,d|EJ|FY|Ii,d|Da|FU|Jv,EW|Io|Jc,FD|Ir|Je,IB|Ii|LQ,Ep|IG|LP,EW|Fv|Jd,EW|IA|LV,a|Dc|FK|Ih,a|Da|Eb|I5,ET|FD|LU,IC|Ii|Ld,f|DZ|Ep|Fo);
u32 gg=N16(EW|FZ|Lc,h|D9|E1|Jv,Dz|Ih|Lk,UR|D7|DU|Ep,y|z|De|Dq|I5,EU|Fh|LC,Dc|F7|LF,EU|Fk|LB,Db|IT|LE,Ey|FX|L9,Ek|F7|LA,DU|EU|LJ,g|Da|Dy|IT,K|g|A1|Dv|EJ,d|EE|Ea|IS,DV|JM|LM),gh=N16(e|Da|EU|I9,F7|Fj|Jd,Fl|IS|LO,e|Ej|OM,EU|F8|Je,EU|Iq|LU,Ds|IT|LX,DV|FX|LW,F7|FZ|LV,FK|IS|Lb,f|De|Eb|Ej,ET|EU|Le,Dt|JM|Lo,EF|IT|Ll,DN|Ej|JS,DZ|FX|JJ),gi=N16(FE|Il|LI,g|DT|EE|K0,r|DA|E2|LH,d|DU|Dy|Ij,d|Db|Dv|Jz,FE|LP|Lw,e|DY|I7|Iq,e|Ds|IC|Ij,Eq|Fo|Jc,e|Dd|FE|FZ,a|DZ|FE|Fj,a|D9|Fl|K0,a|I6|OM,a|De|F8|I7,f|EJ|IB|Ij,Eq|IG|Lf),gj=N16(f|DV|FE|Fv,Ey|Jz|Ln,h|Ea|Ek|K0,S|Az|EJ|Eq,t|DY|I6|Kl,DY|Fh|Nj,Aj|DZ|Fc|Fi,Da|Fk|Nj,As|EJ|FL|Fc,Dd|Fc|NV,DV|Fc|Ne,Fu|K2|LQ,Fq|Ik|Je,DE|Dc|ED|Ji,DA|Dd|E3|Ji,El|K2|Ld),gk=N16(Ef|Ik|Le,h|Db|Dy|Ls,Dv|K1|Ll,AX|D9|E4|Ik,DE|DN|F2|Ks,AX|DZ|EB|K2,DA|DT|F6|Ks,ED|Jd|K6,E3|Im|LO,As|DY|Fu|Jj,D3|Ds|Fq|Jj,EG|K6|Lc,E7|Im|Lb,EE|Lk|Lv,h|DT|E2|K5,AX|Im|ON),gl=N16(t|k|IM|Nw,AX|K6|OR,k|D3|DU|L3,a|p|Al|DU|EX,FL|Jk|Nw,D9|Jk|NV,DN|Jk|Ne,Dd|Jm|OK,Ag|EJ|Ec|Jm,Al|Ds|EV|Jm,n|DA|FO|Lm,n|As|F8|Js,S|n|Ag|D7|Dd,z|n|Ad|Ea|Eh,EI|Jn|Nx,Ad|DN|E1|Jn);
u32 gm=(~((Dz|Jn|Nb)&(D3|DT|Fo|Lg)&(FZ|Lg|OJ)&(S|u|Ad|DG|De)&(z|u|Ag|DU|Kl)&(p|DA|Eb|Js)&(p|As|ET|Lm)&(p|Ag|DV|Ky)&(p|Ad|Dc|OX)&(v|DA|Ea|JS)&(v|D3|Dd|JJ)&(Q|US|AX|Aj|DY)&(P|t|US|Ad|Da)))&1u;
gmask64_t o;o.lo=g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(gA<<10u)|(gB<<11u)|(gC<<12u)|(gD<<13u)|(gE<<14u)|(gF<<15u)|(gG<<16u)|(gH<<17u)|(gI<<18u)|(gJ<<19u)|(gK<<20u)|(gL<<21u)|(gM<<22u)|(gN<<23u)|(gO<<24u)|(gP<<25u)|(gQ<<26u)|(gR<<27u)|(gS<<28u)|(gT<<29u)|(gU<<30u)|(gV<<31u);o.hi=gW|(gX<<1u)|(gY<<2u)|(gZ<<3u)|(ga<<4u)|(gb<<5u)|(gc<<6u)|(gd<<7u)|(ge<<8u)|(gf<<9u)|(gg<<10u)|(gh<<11u)|(gi<<12u)|(gj<<13u)|(gk<<14u)|(gl<<15u)|(gm<<16u);return o;}
#undef N16
LOCAL_NOINLINE void inc_p2_s2g_hi(void){g_p2_cv_s2g_hi=bool_inc20(g_p2_cv_s2g_hi);}
LOCAL_NOINLINE void inc_p2_s2c_hi(void){g_p2_cv_s2c_hi=bool_inc25(g_p2_cv_s2c_hi);}
#define B(X) ((X)&1u)
#define G0(M) if(gm.lo&(M)){_gl=bool_lfsr4(_gl);if(bool_eq4_1(_gl))inc_p2_s2g_hi();
#define G1(M) if(gm.hi&(M)){_gl=bool_lfsr4(_gl);if(bool_eq4_1(_gl))inc_p2_s2g_hi();
#define Z_VK 0x27f42515u
#define C(F,K) if((F)==0u){_cl=bool_lfsr4(_cl);_w|=bool_eq4_1(_cl);u32 _v=w0_full^((u32)(K));if((bool_s0_61(_v)-_v)==R){_ht=1u;_w1=_v;}}
#define CP(a,b,k) C(a,k)C(b,((u32)(k))^Z_VK)
#define MP16(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,kA,kB,kC,kD,kE,kF) if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS&fT&fU&fV)==0u){u32 _w=0u;CP(f0,f1,k0)CP(f2,f3,k1)CP(f4,f5,k2)CP(f6,f7,k3)CP(f8,f9,k4)CP(fA,fB,k5)CP(fC,fD,k6)CP(fE,fF,k7)CP(fG,fH,k8)CP(fI,fJ,k9)CP(fK,fL,kA)CP(fM,fN,kB)CP(fO,fP,kC)CP(fQ,fR,kD)CP(fS,fT,kE)CP(fU,fV,kF)if(_w)inc_p2_s2c_hi();}}
#define MP15S1(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,kA,kB,kC,kD,kE,s0) if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS&fT&fU)==0u){u32 _w=0u;CP(f0,f1,k0)CP(f2,f3,k1)CP(f4,f5,k2)CP(f6,f7,k3)CP(f8,f9,k4)CP(fA,fB,k5)CP(fC,fD,k6)CP(fE,fF,k7)CP(fG,fH,k8)CP(fI,fJ,k9)CP(fK,fL,kA)CP(fM,fN,kB)CP(fO,fP,kC)CP(fQ,fR,kD)CP(fS,fT,kE)C(fU,s0)if(_w)inc_p2_s2c_hi();}}
#define MP14S2(k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,kA,kB,kC,kD,s0,s1) if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS&fT)==0u){u32 _w=0u;CP(f0,f1,k0)CP(f2,f3,k1)CP(f4,f5,k2)CP(f6,f7,k3)CP(f8,f9,k4)CP(fA,fB,k5)CP(fC,fD,k6)CP(fE,fF,k7)CP(fG,fH,k8)CP(fI,fJ,k9)CP(fK,fL,kA)CP(fM,fN,kB)CP(fO,fP,kC)CP(fQ,fR,kD)C(fS,s0)C(fT,s1)if(_w)inc_p2_s2c_hi();}}
LOCAL_NOINLINE void r47v5_s2_pb0(u32 R,u32 ws,gmask64_t gm){u32 _gl=g_p2_cv_s2g_lo,_cl=g_p2_cv_s2c_lo,_ht=0u,_w1=0u;
u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,rD=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,rI=(R>>18u)&1u,rJ=(R>>19u)&1u,rK=(R>>20u)&1u,rL=(R>>21u)&1u,rM=(R>>22u)&1u,rN=(R>>23u)&1u,rO=(R>>24u)&1u,rP=(R>>25u)&1u,rQ=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,z=(R>>29u)&1u,rU=(R>>30u)&1u;
u32 a=z^1u;
u32 d0=rA^rU,d1=rC^rO,d2=rJ^rK,d3=rR^z,d4=rB^rD,d5=rE^rI,d6=rH^rL,d7=rM^rS,d8=rF^rN,d9=rG^d0,d10=rP^d3,d11=rJ^d1,d12=rM^d4,d13=rO^rQ,d14=d2^d5,d15=rC^rQ,d16=rP^d6,d17=rU^d8,d18=d5^d9,d19=rA^d8,d20=rB^z,d21=rD^rL,d22=rE^d11,d23=rF^rS;
u32 d24=rF^d13,d25=rH^rK,d26=rK^d1,d27=rN^rU,d28=rP^d15,d29=rS^d17,d30=d0^d1,d31=d0^d7,d32=d2^d9,d33=d3^d6,d34=d4^d7,d35=d7^d18,d36=d10^d14;
u32 w0=rI^rL^d10^d11^d12^d27,w1=rQ^d26^d35,w2=d8^d12^d30^d33,w3=rB^d22^d31,w4=rO^z^d2^d12^d17,w5=d14^d21^d30;
u32 w6=rM^d19^d36,w7=rB^rG^rL^d2^d13^d29,w8=d32^d33,w9=rN^d16^d32^d34,wA=rQ^d14^d16^d20^d27,wD=rA^d6^d12^d24;
u32 wI=d4^d9^d24^d36,wK=d10^d18^d21^d23,wL=rQ^rR^d6^d22^d23,wM=d10^d26^d29,wN=rR^d28^d34,wO=d3^d13^d35;
u32 wP=rG^d7^d11^d16^d19,wQ=d0^d20^d25^d28,wV=d15^d25^d31;
u32 w0_full=((ws&1u)<<11u)|(((ws>>1u)&1u)<<12u)|(((ws>>2u)&1u)<<14u)|(((ws>>3u)&1u)<<15u)|(((ws>>4u)&1u)<<16u)|(((ws>>5u)&1u)<<17u)|(((ws>>6u)&1u)<<19u)|(((ws>>7u)&1u)<<27u)|(((ws>>8u)&1u)<<28u)|(((ws>>9u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w9<<9u)|(wA<<10u)|(wD<<13u)|(wI<<18u)|(wK<<20u)|(wL<<21u)|(wM<<22u)|(wN<<23u)|(wO<<24u)|(wP<<25u)|(wQ<<26u)|(wV<<31u);
u32 b=wA&rA,d=(wA^1u)&rA,L=wD&rD,J=(wD^1u)&rD,U=wD&(rD^1u),T=(wD^1u)&(rD^1u),Q=wI&rI,S=(wI^1u)&rI,K=wI&(rI^1u),D=(wI^1u)&(rI^1u),M=wK&rK,I=(wK^1u)&rK,s=wK&(rK^1u),v=(wK^1u)&(rK^1u),N=wL&rL,P=(wL^1u)&rL,y=wL&(rL^1u),w=(wL^1u)&(rL^1u),E=wM&rM,F=(wM^1u)&rM;
u32 t=wM&(rM^1u),n=(wM^1u)&(rM^1u),A=wN&rN,x=(wN^1u)&rN,u=wN&(rN^1u),q=(wN^1u)&(rN^1u),p=wO&rO,r=(wO^1u)&rO,m=wO&(rO^1u),l=(wO^1u)&(rO^1u),e=wP&rP,f=(wP^1u)&rP,g=wP&(rP^1u),c=(wP^1u)&(rP^1u),j=wQ&rQ,k=(wQ^1u)&rQ,h=wQ&(rQ^1u),i=(wQ^1u)&(rQ^1u);
u32 PA=b^1u,QA=d^1u,PD=L^1u,QD=J^1u,UD=U^1u,VD=T^1u,PI=Q^1u,QI=S^1u,UI=K^1u,VI=D^1u,PK=M^1u,QK=I^1u,UK=s^1u,VK=v^1u,PL=N^1u,QL=P^1u,UL=y^1u,VL=w^1u,PM=E^1u,QM=F^1u,UM=t^1u,VM=n^1u,PN=A^1u,QN=x^1u,UN=u^1u,VN=q^1u,Z=p^1u,QO=r^1u,UO=m^1u,VO=l^1u,V=e^1u,W=f^1u;
u32 UP=g^1u,VP=c^1u,Y=j^1u,X=k^1u,UQ=h^1u,VQ=i^1u;
G0(0x1u)u32 A0=Q|I,A1=M|S,A2=E|e,A3=F|f,A4=i|a,A5=N|A,A6=P|x,A7=b|L,A8=p|A2,A9=d|J,AA=r|A3,AB=k|z,AC=K|s,AD=y|v,AE=t|m,AF=u|A4,AG=g|h,AH=n|l,AI=b|J,AJ=L|d,AK=j|PA,AL=D|q,AM=w|AC,AN=j|A7,AO=U|A0,AP=h|c,AQ=T|QA,AR=c|AF,AS=A1|A5,AT=A6|AA,AU=Q|M,AV=N|x,AW=A|P,AX=p|A3,AY=S|I,AZ=r|A2,Aa=k|A8,Ab=t|l,Ac=u|AG,Ad=m|n,Ae=g|AF,Af=D|AD,Ag=w|AL,Ah=q|AJ,Ai=a|AN,Aj=A1|AK,Ak=A5|A8,Al=A9|AT,Am=AB|AQ,An=AD|AE,Ao=AK|AO,Ap=AU|Ak,Aq=AY|Al,f0=AN|Ap,f1=AB|Aq,f2=s|g|T|PA|A4|AH|Ag,f3=U|K|u|QA|AP|An,f4=d|PD|AR|Ab|Af,f5=b|q|QD|AG|AM|Ad,f6=A7|AE|AM|AR,f7=A9|AD|AG|AH|AL,f8=AI|Ad|Ae|Af,f9=AM|AP|Ab|Ah,fA=y|AC|AH|AI|AR,fB=v|AE|AG|AJ|Ag,fC=a|AH|AJ|AM|Ac,fD=c|i|AI|AL|An,fE=PL|A0|A9|AE|Ae,fF=q|QL|A1|A7|AH|AP,fG=N|l|c|QM|A0|A4|Ah,fH=P|m|PM|A1|AI|Ac,fI=A0|AT|Ai,fJ=A9|AS|Aa,fK=Ai|Ap,fL=k|Aq,fM=j|QA|VD|A0|A6|AX,fN=PA|UD|AB|AS|AZ,fO=T|AA|AV|Aj,fP=QA|A8|AB|AO|AW,fQ=A6|AZ|Ao,fR=AS|AX|Am,fS=E|p|f|U|A6|Aj,fT=e|F|r|A0|A5|Am,fU=A1|AQ|AV|Aa,fV=z|AA|AW|Ao;MP16(0x0,0xc21198a1,0xeacc26,0x1d5984c,0x3ab3098,0x48be2b1a,0xde941c1e,0x4bd86fd3,0xd858958c,0x4bf1c860,0xd80bdaea,0xc2fb5487,0xc3c400ed,0xc1baa839,0x8aafb3bb,0x1c8584bf)
G0(0x2u)u32 A0=K|z,A1=b|T,A2=d|U,A3=t|v,A4=N|e,A5=E|A,A6=P|f,A7=F|x,A8=s|n,A9=M|p,AA=j|r,AB=k|A7,AC=y|m,AD=u|D,AE=w|l,AF=b|U,AG=q|A8,AH=z|A1,AI=A3|AC,AJ=d|T,AK=I|A4,AL=k|A2,AM=U|QA,AN=g|AE,AO=T|PA,AP=D|AA,AQ=c|AI,AR=A3|AD,AS=A6|A9,AT=p|j,AU=e|v,AV=e|A0,AW=j|A5,AX=j|AG,AY=I|A6,AZ=r|AB,Aa=f|k,Ab=K|AL,Ac=s|y,Ad=u|h,Ae=D|i,Af=D|AT,Ag=w|AF,Ah=q|A1,Ai=UI|A2,Aj=VI|AH,Ak=z|AR,Al=A0|AJ,Am=A0|AM,An=A2|A8,Ao=A4|A9,Ap=A5|AA,Aq=AB|AS,Ar=AG|AN,As=AK|Ap,f0=VL|A7|AM|AP|AU,f1=p|s|UL|A0|A5|AO|Aa,f2=A|f|T|v|w|QA|UM|Af,f3=x|r|k|U|PA|VM|AV|Ac,f4=i|AD|AO|AQ,f5=h|Am|Ar,f6=AO|Ae|Ar,f7=AQ|Ad|Am,f8=b|L|Q|Aq,f9=d|J|S|z|As,fA=Ai|As,fB=Aj|Aq,fC=A5|AF|AP|AY,fD=AB|Al|Ao,fE=A|F|r|UK|A6|Ab,fF=E|x|VK|A4|AH|Af,fG=p|w|n|UN|AU|Ab,fH=f|t|VN|AH|AP|Ac,fI=y|UO|AJ|AR|Aa,fJ=VO|AV|AX|Ag,fK=K|VP|A1|AC|AX,fL=UP|AE|AL|Ak,fM=c|UQ|AD|AE|An,fN=g|VQ|A0|AI|Ah,fO=K|a|AN|Ad|An,fP=AQ|Ae|Ah,fQ=AY|AZ|Ai,fR=AW|Aj|Ao,fS=D|AF|AK|AZ,fT=AS|AW|Al,fU=m|g|i|Ag|Ak;MP15S1(0x89c9f772,0x1a490d2d,0x89e050c1,0x1a1a424b,0x9eeb482f,0x51176641,0x1b31a1b8,0x8f7c2e4a,0x5c8e7565,0x4febcdda,0x13cd39b,0x9c92ef19,0x9e9e2e3c,0xcffc2e6e,0x85dae997,0x13c0a183)
G0(0x4u)u32 A0=b|z,A1=j|d,A2=E|r,A3=A|f,A4=p|F,A5=e|x,A6=k|A0,A7=U|y,A8=D|n,A9=Q|M,AA=S|I,AB=K|t,AC=m|w,AD=N|QD,AE=P|PD,AF=s|q,AG=u|v,AH=b|j,AI=e|A1,AJ=d|k,AK=d|l,AL=f|A6,AM=g|AC,AN=h|A0,AO=T|A8,AP=v|q,AQ=c|AG,AR=z|A5,AS=A2|A9,AT=A3|A4,AU=A7|AB,AV=AA|AE,AW=b|k,AX=A|AI,AY=p|A5,AZ=P|AT,Aa=x|AL,Ab=r|w,Ac=K|v,Ad=K|n,Ae=s|u,Af=s|D,Ag=y|PD,Ah=t|D,Ai=T|AC,Aj=i|AF,Ak=QD|A3,Al=QD|AN,Am=A1|AD,An=A4|AD,Ao=A7|A8,Ap=AH|Af,Aq=AJ|AR,Ar=AK|Ah,As=AP|Ao,f0=N|U|K|UK|A1|A2|A5,f1=T|D|VK|A6|AZ,f2=p|f|v|VN|A1|AU,f3=e|s|UN|A6|AO|Ab,f4=w|UO|AI|AO|AP,f5=VO|AL|AU|Ae,f6=UP|AB|AW|Ae|Ai,f7=l|VP|z|A1|As,f8=g|VQ|A7|AF|Ar,f9=UQ|A0|AQ|Ad|Ai,fA=c|a|AK|AU|Aj,fB=b|h|AG|AM|AO,fC=A2|AV|AX,fD=A9|Aa|An,fE=F|r|A3|A9|Am,fF=E|A6|AV|AY,fG=AA|AX|An,fH=AE|AS|Aa,fI=AT|AV|AW,fJ=AR|AS|Am,fK=UL|A2|Ak|Ap,fL=PD|VL|A4|Ac|Aq,fM=VM|AY|Ag|Ap,fN=UM|z|AJ|Ab|Ac|Ak,fO=d|PD|A8|AM|Aj,fP=y|l|AB|AQ|Al,fQ=i|AQ|Ag|Ar,fR=AF|AM|Ad|Al,fS=J|AA|AH|AZ,fT=L|N|AS|Aq,fU=m|c|AN|As;MP15S1(0x11976665,0xc2653d4a,0xd10085f5,0x9fd79bb4,0x279a736,0x756613,0x13f546a,0x341fcbe,0x4854e73c,0xde7ed038,0x4b32a3f5,0xd8b259aa,0x4b1b0446,0xd8e116cc,0x27ea8d4,0x8d2be9ac)
G0(0x8u)u32 A0=b|z,A1=K|v,A2=s|D,A3=L|d,A4=d|J,A5=A|f,A6=e|x,A7=p|k,A8=j|r,A9=b|i,AA=L|A0,AB=Q|M,AC=p|j,AD=S|I,AE=r|k,AF=y|n,AG=t|w,AH=h|z,AI=E|AD,AJ=A|e,AK=J|A0,AL=F|AB,AM=x|f,AN=u|m,AO=g|AF,AP=q|l,AQ=c|AG,AR=E|VL,AS=J|A9,AT=P|A4,AU=F|UL,AV=y|UM,AW=w|VM,AX=A1|A3,AY=b|A8,AZ=L|A9,Aa=N|A3,Ab=N|AA,Ac=K|s,Ad=D|v,Ae=z|A7,Af=A1|A4,Ag=A2|A3,Ah=A2|A4,Ai=A2|A5,Aj=A2|A6,Ak=A6|A8,Al=A6|AC,Am=A7|AK,An=AA|AE,Ao=AH|AN,Ap=AH|AP,Aq=AO|Ad,Ar=AQ|Ac,f0=J|P|AJ|AL|AY,f1=AI|AM|Aa|Ae,f2=A5|AE|AL|Aa,f3=P|AI|AK|Al,f4=A5|AC|AR|Af,f5=AU|Aj|An,f6=AW|AX|Ak,f7=AV|Ai|Am,f8=A1|AO|AP|AZ,f9=AQ|Ah|Ao,fA=AN|AZ|Ar,fB=A4|Ap|Aq,fC=L|N|A5|AI|AY,fD=A6|AL|AT|Ae,fE=AE|AI|AJ|AT,fF=AC|AL|AM|Ab,fG=AC|AJ|AU|Ag,fH=A1|AE|AK|AM|AR,fI=A8|AM|AV|Ah,fJ=A1|A7|AA|AJ|AW,fK=A2|AP|AQ|AS,fL=AO|AX|Ao,fM=AN|AS|Aq,fN=A3|Ap|Ar,fO=E|A5|A7|AB|AT,fP=F|AD|Ab|Ak,fQ=A5|A8|AU|AX,fR=AR|Aj|Am,fS=AV|Af|Al,fT=AW|Ai|An,fU=m|g|q|A1|AG|AS,fV=u|l|c|AF|AH|Ag;MP16(0x496bb356,0xdf418452,0x4a0df79f,0xd98d0dc0,0x4a24502c,0xd9de42a6,0x4b151b82,0xdd3f2c86,0x48735f4b,0xdbf3a514,0x485af8f8,0xdba0ea72,0x962a3704,0x36644c9,0x90e6be96,0x34fe37a)
G0(0x10u)u32 A0=L|d,A1=J|z,A2=b|L,A3=s|u,A4=y|t,A5=v|w,A6=b|A1,A7=p|f,A8=e|r,A9=w|A3,AA=E|j,AB=d|A1,AC=F|k,AD=y|n,AE=g|l,AF=v|q,AG=z|A0,AH=b|J,AI=A|AC,AJ=d|J,AK=x|AA,AL=k|A2,AM=t|A9,AN=m|h,AO=n|PI,AP=c|i,AQ=QI|A4,AR=Q|e,AS=N|A8,AT=j|UO,AU=j|VN,AV=S|f,AW=P|A7,AX=k|VO,AY=K|A0,AZ=K|AH,Aa=s|D,Ab=s|q,Ac=s|UN,Ad=t|A5,Ae=u|A2,Af=m|QI,Ag=g|AN,Ah=D|A6,Ai=n|A9,Aj=q|AG,Ak=l|AD,Al=i|AE,Am=UK|AK,An=VK|AI,Ao=A4|AF,Ap=A5|AO,Aq=AD|AV,f0=A3|AP|AZ|Ak,f1=D|Ad|Ag|Aj,f2=v|VL|A8|AI|AZ,f3=UL|A7|AG|AK|Aa,f4=x|K|UM|A5|A7|AL,f5=A|j|y|VM|A8|AB|Aa,f6=c|AN|AY|Ao,f7=Ah|Ai|Al,f8=h|AE|AY|Ai,f9=m|AP|Ah|Ao,fA=M|A|QI|A0|AA|AW,fB=I|x|PI|A6|AC|AS,fC=PI|A2|AW|An,fD=QI|AB|AS|Am,fE=w|A8|AL|AO|Ac,fF=v|A7|AB|AQ|AU,fG=f|A3|AH|AQ|AX,fH=e|AT|Aj|Ap,fI=j|PI|VP|AF|AJ|Ak,fJ=UP|z|AL|AM|Af,fK=n|c|UQ|A5|Ae|Af,fL=PI|VQ|A4|AB|AE|Ab,fM=a|Ae|Ag|Ap,fN=l|AJ|AP|AQ|Ab,fO=N|p|e|S|A0|An,fP=Q|P|r|f|A6|Am,fQ=r|k|A0|Ac|Aq,fR=p|A6|AR|AU|Ad,fS=AJ|AM|AR|AX,fT=z|A2|AF|AT|Aq,fU=QI|AG|AM|Al;MP15S1(0x90b5f1f0,0x954c73cd,0x6cc8992,0x9565d47e,0x69fc6f4,0x4a26c7f9,0xde6b480b,0xd991324,0x1efcab9b,0x502bb5da,0xcd858958,0xcf89487d,0x944d8ff2,0x47bfd4dd,0x54da6c62,0x42d7c7c2)
G0(0x20u)u32 A0=b|S,A1=L|y,A2=Q|d,A3=u|m,A4=q|l,A5=J|w,A6=t|A1,A7=g|A3,A8=c|z,A9=A4|A5,AA=b|Q,AB=d|S,AC=k|z,AD=n|QK,AE=L|I,AF=M|J,AG=j|A0,AH=h|A0,AI=i|A2,AJ=e|AC,AK=t|A9,AL=h|AB,AM=v|n,AN=i|AA,AO=PK|A6,AP=L|M,AQ=N|QM,AR=p|AB,AS=j|r,AT=J|I,AU=P|PM,AV=f|UO,AW=f|AA,AX=s|A6,AY=s|AK,AZ=t|PL,Aa=u|l,Ab=n|QL,Ac=c|a,Ad=c|A4,Ae=UQ|A2,Af=VP|A3,Ag=VQ|A0,Ah=z|A7,Ai=A1|AD,Aj=A1|AM,Ak=A2|AC,Al=A3|Ac,Am=A4|A8,An=A7|AI,Ao=A8|Aa,Ap=A9|AD,Aq=AE|AJ,Ar=AH|Ah,As=AH|Am,At=AI|Ad,Au=AS|AW,f0=UP|A9|AG|AM,f1=AX|Af|Ak,f2=A7|Ae|Aj,f3=A8|AY|Ag,f4=AL|Aj|Al,f5=g|AN|AY,f6=QK|UN|A6|Au,f7=n|PK|VN|A5|AJ|AR,f8=e|u|VO|A5|AD|AG,f9=q|AO|AV|Ak,fA=k|PK|UP|A2|AK,fB=z|AG|Af|Ai,fC=A7|AO|Ag,fD=A8|Ae|Ap,fE=AN|AO|Al,fF=g|AL|Ap,fG=x|PL|VM|AF|Au,fH=A|QL|UM|AR|Aq,fI=AF|Ab|At,fJ=AE|AZ|Ar,fK=AT|AZ|An,fL=AP|Ab|As,fM=AP|AU|An,fN=AQ|AT|As,fO=AE|AQ|At,fP=AF|AU|Ar,fQ=P|F|PN|AF|AG|AV,fR=N|E|QN|VO|A2|Aq,fS=AN|AX|Ao,fT=AL|Ai|Ao;MP14S2(0x1a0d7223,0x87a34ea1,0x85af8f84,0xd3f25b2f,0xc097e390,0x8e40fdd1,0x13eec153,0x11e20076,0x9380fa5f,0x29a7b3,0x93d3b539,0x93a95dec,0x534f66,0x1365b8bf,0x8f1003b,0x9cbc8fc9)
G0(0x40u)u32 A0=J|P,A1=L|N,A2=M|E,A3=I|F,A4=Q|A0,A5=S|A1,A6=b|A,A7=d|x,A8=d|z,A9=Q|A1,AA=M|F,AB=S|A0,AC=A2|A4,AD=A3|A6,AE=b|j,AF=E|I,AG=A|A8,AH=r|A3,AI=m|g,AJ=h|c,AK=l|PN,AL=Z|A7,AM=b|i,AN=p|x,AO=p|A2,AP=p|AD,AQ=d|m,AR=r|A7,AS=f|a,AT=f|AH,AU=g|A9,AV=c|A5,AW=QN|A4,AX=QO|AD,AY=W|z,AZ=UP|A5,Aa=UQ|A2,Ab=A8|AA,Ac=AF|AK,Ad=AI|Ab,f0=k|VP|AF|AQ|AW,f1=z|AA|AE|AK|AZ,f2=b|VQ|AV|Ac,f3=UQ|AW|Ad,f4=a|AM|AU|Ac,f5=QN|AA|AB|AJ|AQ,f6=k|A3|AL|AZ,f7=j|QO|VP|z|A6|AC,f8=g|VQ|A4|AX,f9=z|AL|AV|Aa,fA=c|i|a|AB|AX,fB=h|A2|AL|AU,fC=V|AB|AR|Aa,fD=VQ|A9|AP|AY,fE=h|W|a|AC|AR,fF=i|V|A5|AP,fG=Y|A5|A6|AO|AS,fH=e|X|A4|A7|AH,fI=L|Q|P|x|AE|AT,fJ=N|e|J|S|k|AG|AO,fK=s|y|t|u|T|D|l|PA|a|AJ,fL=U|K|v|w|n|q|i|QA|AI,fM=h|PN|A5|Ad,fN=Z|AC|AG|AJ,fO=A3|AB|AM|AN|AY,fP=X|A9|AG|AT,fQ=AC|AE|AN|AS;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x5db2a6fe)CP(f2,f3,0xc01c9a7c)CP(f4,f5,0xc2105b59)CP(f6,f7,0x4ed71e41)CP(f8,f9,0xd37922c3)CP(fA,fB,0xd175e3e6)CP(fC,fD,0x9dae3c82)CP(fE,fF,0x9fa2fda7)CP(fG,fH,0x20cc125)CP(fI,fJ,0x93fa128a)CP(fK,fL,0x5cfad08e)C(fM,0x4f4ed4e6)C(fN,0x5c2b6c59)C(fO,0x12fc7218)C(fP,0x8f524e9a)C(fQ,0xaaaaaaaa)if(_w)inc_p2_s2c_hi();}}
G0(0x80u)u32 A0=L|PA,A1=J|QA,A2=a|A1,A3=N|E,A4=P|F,A5=M|S,A6=y|c,A7=t|h,A8=g|w,A9=n|i,AA=L|QA,AB=Q|I,AC=r|A0,AD=Q|M,AE=A|i,AF=J|PA,AG=S|I,AH=x|h,AI=s|l,AJ=u|A7,AK=m|v,AL=g|A3,AM=q|A6,AN=c|A4,AO=A8|A9,AP=E|P,AQ=A|A4,AR=p|A1,AS=x|A3,AT=a|A5,AU=Q|l,AV=Q|a,AW=N|F,AX=p|f,AY=e|Y,AZ=S|m,Aa=S|AA,Ab=f|AC,Ac=u|AO,Ad=m|A0,Ae=h|QN,Af=q|AO,Ag=l|A2,Ah=i|PN,Ai=PI|A0,Aj=PK|A2,Ak=Z|A5,Al=V|AH,Am=QI|A2,An=QK|A0,Ao=QO|a,Ap=W|AE,Aq=X|AS,Ar=A2|AD,As=A6|AJ,At=A7|AM,Au=A8|AJ,Av=A9|AM,Aw=AA|AB,Ax=AB|AR,Ay=AC|AT,Az=AD|Ad,D0=AE|AL,D1=AF|AK,D2=AF|Ak,D3=AG|Ag,D4=AH|AN,D5=AI|Aa,D6=AI|Ai,D7=AK|Am,D8=AL|Ae,D9=AN|Ah,DA=AP|Ap,DB=AQ|AY,DC=AU|An,DD=AV|D1,DE=AW|Al,DF=AZ|Aj,DG=Ao|Aw,f0=Af|D7,f1=As|D6,f2=Av|DD,f3=Au|D5,f4=At|DF,f5=Ac|DC,f6=D3|D8,f7=Az|D9,f8=D4|DG,f9=D0|D2,fA=Ay|DA,fB=Ax|DE,fC=AX|Aq|Ar,fD=AC|AG|DB,fE=e|k|A5|AR|AS,fF=j|z|AB|AQ|Ab,fG=As|D7,fH=Af|D6,fI=Au|DD,fJ=Av|D5,fK=Ac|DF,fL=At|DC,fM=D3|D9,fN=Az|D8,fO=D0|DG,fP=D2|D4,fQ=Ay|DE,fR=Ax|DA,fS=p|Ar|DB,fT=AG|Ab|Aq,fU=A|k|AA|AP|AT|AX;MP15S1(0x9306fee0,0xd9203919,0x4d6db6eb,0x9e9fedc4,0x8dfa557b,0xc32d4b3a,0x5e8377b8,0x5c8fb69d,0xdedb6cf,0x47cb7136,0xd386fec4,0x74a5eb,0x13111d54,0x5dc60315,0xc0683f97,0xf6251c37)
G0(0x100u)u32 A0=q|a,A1=u|g,A2=K|v,A3=s|D,A4=m|QA,A5=h|c,A6=l|PA,A7=i|A0,A8=Q|M,A9=S|I,AA=y|A2,AB=w|A3,AC=N|e,AD=p|j,AE=F|x,AF=t|A7,AG=m|PA,AH=h|A1,AI=l|QA,AJ=i|A1,AK=A4|AB,AL=A6|AA,AM=M|S,AN=E|A,AO=P|f,AP=r|k,AQ=t|A5,AR=n|VD,AS=QA|a,AT=L|AC,AU=Q|I,AV=N|A4,AW=P|a,AX=U|n,AY=U|A8,AZ=U|AF,Aa=y|A3,Ab=t|AH,Ac=u|A5,Ad=T|n,Ae=T|A9,Af=w|A2,Ag=n|UD,Ah=q|QM,Ai=c|A7,Aj=PA|UD,Ak=PL|A9,Al=PM|AJ,Am=QL|A8,An=UD|AF,Ao=VD|A8,Ap=A0|AQ,Aq=A5|Ah,Ar=AC|AN,As=AD|AE,At=AG|Aa,Au=AG|Am,Av=AI|Af,Aw=AI|Ak,Ax=AS|As,f0=A|J|F|QA|AD|AM|AO,f1=E|x|PA|z|AP|AT|AU,f2=g|A4|A7|AA|AR,f3=u|UD|A6|AB|AQ,f4=c|AK|An,f5=AH|AL|AR,f6=g|An|Av,f7=AR|Ac|At,f8=VD|AL|Ap,f9=AJ|AK|Ag,fA=Ag|Ai|Au,fB=VD|Ab|Aw,fC=A6|AW|Al|Ao,fD=UD|A9|AV|Aq,fE=j|r|AS|Ao|Ar,fF=p|k|A9|AE|AO|Aj,fG=VD|AO|AU|Ax,fH=AM|AP|Aj|Ar,fI=c|AL|AZ,fJ=AH|AK|Ad,fK=g|AZ|At,fL=Ac|Ad|Av,fM=T|AK|Ap,fN=AJ|AL|AX,fO=AX|Ai|Aw,fP=T|Ab|Au,fQ=a|AV|Ae|Al,fR=P|A6|AY|Aq,fS=e|PA|AD|AN|AW|Ae,fT=N|f|QA|AE|AP|AY,fU=AM|AT|Ax;MP15S1(0xc264feb2,0xc32ecccb,0xc150641f,0x8a457f9d,0x1c6f4899,0x89233b54,0x1aa3c10b,0x890a9ce7,0x1af08e6d,0xc06f3075,0x8b7a2bf7,0x1d501cf3,0x881c6f3e,0x1b9c9561,0x8835c88d,0x68ce5418)
G0(0x200u)u32 A0=Q|M,A1=S|I,A2=U|PA,A3=T|QA,A4=U|QA,A5=T|PA,A6=E|x,A7=A|F,A8=j|A2,A9=k|A3,AA=u|l,AB=m|q,AC=a|A1,AD=g|h,AE=c|i,AF=Q|I,AG=M|S,AH=N|p,AI=N|A5,AJ=e|r,AK=P|f,AL=P|A4,AM=g|i,AN=h|c,AO=K|v,AP=s|D,AQ=y|A4,AR=u|m,AS=w|A5,AT=n|a,AU=q|l,AV=PL|A2,AW=QL|A3,AX=a|A0,AY=a|A6,AZ=A7|A8,Aa=A7|A9,Ab=N|AJ,Ac=p|AK,Ad=e|AH,Ae=P|AJ,Af=r|AK,Ag=f|AG,Ah=t|AA,Ai=t|AB,Aj=t|AM,Ak=n|A0,Al=PM|A0,Am=QM|AA,An=A0|A6,Ao=A8|AY,Ap=AA|Ak,Aq=AB|AO,Ar=AB|Al,As=AC|Ai,At=AC|Am,Au=AD|AQ,Av=AD|AV,Aw=AE|AS,Ax=AE|AW,Ay=AI|AN,Az=AL|AM,D0=AP|Ah,D1=AT|Aq,f0=j|F|x|r|a|AI|Ag,f1=E|A|p|e|k|AF|AL,f2=Aw|D1,f3=Au|D0,f4=Au|D1,f5=Aw|D0,f6=AU|AW|AX|Aj,f7=n|A1|AN|AR|AV,f8=QM|AE|AL|AR|AX,f9=PM|A1|AD|AI|AU,fA=f|AH|AX|AZ,fB=A1|A6|A9|Ae,fC=AF|Ae|Ao,fD=AH|Aa|Ag,fE=AN|AP|AQ|AT|AU,fF=AO|AR|AS|Aj,fG=As|Ax,fH=Ap|Av,fI=At|Az,fJ=Ar|Ay,fK=AC|AZ|Ab,fL=A9|Ac|An,fM=AG|Ac|Ao,fN=AF|Aa|Ab,fO=As|Av,fP=Ap|Ax,fQ=At|Ay,fR=Ar|Az,fS=AC|Aa|Af,fT=A8|Ad|An,fU=A9|AG|AY|Ad,fV=AF|AZ|Af;MP16(0x1bcfda07,0x89048323,0x1f2eb427,0x8a62c7ea,0x19e23db5,0x8a4b6059,0x19b172d3,0x543bafa5,0xc177dc68,0x52f72637,0xc15e7bdb,0x52a46951,0x575deb6c,0xc4dd1133,0x57744cdf,0xc48e5e55)
G0(0x400u)u32 A0=E|I,A1=M|F,A2=N|PA,A3=A|U,A4=P|QA,A5=T|a,A6=p|A3,A7=x|r,A8=U|g,A9=c|i,AA=N|QA,AB=P|PA,AC=k|A0,AD=h|A1,AE=h|A5,AF=T|A7,AG=A1|A6,AH=u|m,AI=m|QN,AJ=q|l,AK=l|PN,AL=i|A0,AM=M|E,AN=A|T,AO=e|D,AP=e|VI,AQ=j|z,AR=I|F,AS=x|Z,AT=r|a,AU=f|K,AV=f|UI,AW=U|UI,AX=K|AA,AY=K|AE,AZ=y|n,Aa=t|w,Ab=g|VI,Ac=h|A8,Ad=D|A8,Ae=D|A9,Af=PA|VI,Ag=PK|AH,Ah=V|A2,Ai=Y|AG,Aj=QA|UI,Ak=QK|AJ,Al=QO|AN,Am=W|A4,An=X|A0,Ao=a|A6,Ap=a|AD,Aq=A3|AC,Ar=A5|A7,As=AC|AF,At=AD|AF,Au=AG|AQ,Av=AI|AM,Aw=AK|AR,Ax=AL|Ao,Ay=AS|Ap,Az=AT|Aq,D0=An|Ar,f0=s|A5|A9|AJ|AZ|Aj,f1=v|AH|Aa|Ac|Af,f2=y|t|c|AE|Af|Ak,f3=w|n|i|A8|Ag|Aj,f4=A2|AE|Ab|Av,f5=A4|A9|AW|Aw,f6=c|AB|AW|Ay,f7=AA|AL|Ab|Al,f8=VI|Am|Ax,f9=UI|Ah|At,fA=A2|AV|D0,fB=A4|AP|Ai,fC=A2|AP|As,fD=A4|AV|Au,fE=g|QA|AY|Aa|Ak,fF=U|PA|AZ|Ae|Ag,fG=c|A4|AY|Av,fH=i|A2|Ad|Aw,fI=AA|Ad|Ay,fJ=K|A0|A9|AB|Al,fK=K|Ah|Ax,fL=D|Am|At,fM=A4|AO|D0,fN=A2|AU|Ai,fO=A4|AU|As,fP=A2|AO|Au,fQ=F|VK|A5|AB|AI|Ae,fR=E|UK|AK|AX|Ac,fS=f|VI|AB|Az,fT=e|AX|Az;MP14S2(0x88375f58,0x1c7ad0aa,0xcf888b85,0xdced333a,0x923a2d7b,0xf9411f9,0xd98d0dc,0x565c1753,0x85ae4c7c,0x96cbf4c3,0xd81cea82,0x45b2d600,0x47be1725,0x11e3c38e,0xa7327a76,0xed14bd8f)
G0(0x800u)u32 A0=U|D,A1=K|PA,A2=A|p,A3=e|r,A4=T|v,A5=QA|a,A6=s|y,A7=F|UK,A8=x|A1,A9=f|A2,AA=w|A4,AB=E|VK,AC=j|D,AD=j|A0,AE=P|T,AF=k|U,AG=N|AB,AH=p|n,AI=K|QA,AJ=t|A6,AK=h|A5,AL=i|a,AM=VN|A1,AN=A3|A8,AO=A7|AE,AP=N|A7,AQ=E|s,AR=F|VL,AS=x|A3,AT=r|f,AU=r|W,AV=f|a,AW=U|AL,AX=y|v,AY=t|V,AZ=g|h,Aa=D|QA,Ab=n|UN,Ac=c|QO,Ad=PA|A0,Ae=PA|AC,Af=PA|AD,Ag=QA|X,Ah=UL|A9,Ai=UM|A9,Aj=UN|AJ,Ak=VM|A6,Al=z|AF,Am=A0|AK,An=A0|Ag,Ao=A5|AC,Ap=A5|AD,Aq=AA|AH,Ar=AI|Al,As=AQ|Ah,f0=g|Z|A8|AG|AW,f1=A|h|AO|Aa|Ac,f2=V|A2|AP|Am,f3=i|A8|AB|AE|AU,f4=Y|a|AN|AO,f5=A9|AG|An,f6=x|AO|AT|Ae,f7=e|A2|AG|Ar,f8=s|u|m|c|PM|VL|AL|Ad,f9=q|l|QM|UL|A4|AI|AZ,fA=Ap|As,fB=k|A4|AN|AR,fC=v|AR|AS|Ap,fD=k|T|A1|As,fE=T|AS|Ak|Ao,fF=v|w|A1|AF|Ai,fG=AA|Ai|Ao,fH=AF|AN|Ak,fI=AJ|AM|AW|Ac,fJ=Z|AA|AZ|Aa|Ab,fK=AU|AX|Ab|Am,fL=p|s|T|w|i|AM|AY,fM=Y|AM|AV|Aq,fN=A3|Aj|An,fO=e|VN|Ae|Aq,fP=AT|Aj|Ar,fQ=K|u|VO|AA|AK|AY,fR=n|q|i|W|UO|A6|Ad,fS=A|a|A3|AP|Af,fT=UN|AH|AV|AX|Af;MP14S2(0x2867b31,0x4c516570,0xd1ff59f2,0xd3f398d7,0x519162fe,0xc2383f12,0x51c22d98,0x51b8c54d,0xc242d7c7,0xd174201e,0x9fa33e5f,0x20d02dd,0x1c3f8,0x8cc686e0,0x7959327d,0xaaab6952)
G0(0x1000u)u32 A0=K|s,A1=t|v,A2=w|q,A3=y|u,A4=m|D,A5=n|A0,A6=g|h,A7=l|A2,A8=PA|A1,A9=u|w,AA=c|i,AB=U|QA,AC=y|q,AD=T|QA,AE=T|A8,AF=n|A4,AG=b|J,AH=L|d,AI=j|K,AJ=k|s,AK=t|A0,AL=m|a,AM=g|l,AN=A3|A5,AO=A3|AA,AP=A6|A7,AQ=b|L,AR=e|D,AS=d|J,AT=U|UO,AU=h|c,AV=v|AF,AW=l|AA,AX=i|AM,AY=PA|VQ,AZ=VO|A9,Aa=z|A1,Ab=a|A2,Ac=a|AC,Ad=a|AE,Ae=a|AP,Af=A3|AB,Ag=A7|AE,Ah=A8|AT,Ai=AD|AJ,f0=Y|AR|Ac|Ah,f1=f|X|A5|AD|AZ,f2=f|AC|AI|Ah,f3=n|z|AR|AZ|Ai,f4=X|UP|AB|AL|AN,f5=D|Y|VP|Ag,f6=VP|AF|AJ|Af,f7=UP|z|AI|Ag,f8=T|c|A5|A7|AY,f9=g|UQ|A4|Aa|Af,fA=A4|AO|Ad,fB=A5|AB|AP,fC=d|D|v|n|PD|Ae,fD=b|m|QD|AK|AO,fE=A5|A6|AC|AL|AQ,fF=D|A1|A9|AS|AW,fG=A1|A4|AG|AU|Ab,fH=AH|AN|AX,fI=AG|AK|Ae,fJ=AH|AO|AV,fK=AH|AK|AW|Ac,fL=A6|A9|AG|AV,fM=Q|I|n|q|QL|AL|AS|AU,fN=M|S|t|u|PL|AQ|AX,fO=e|UO|A9|AI|Ad,fP=UP|AF|Ab|Ai,fQ=U|a|AM|AN|AY,fR=K|m|A2|A6|AD|Aa;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR)==0u){u32 _w=0u;CP(f0,f1,0x1168ba62)CP(f2,f3,0x13647b47)CP(f4,f5,0x5fbfa423)CP(f6,f7,0x5db36506)CP(f8,f9,0xc01d5984)CP(fA,fB,0x51eb8a2b)CP(fC,fD,0x9e018409)CP(fE,fF,0x9f3ed063)CP(fG,fH,0x9d4078b7)CP(fI,fJ,0xd6556335)CP(fK,fL,0x407f5431)CP(fM,fN,0xd53327fc)C(fO,0xb9ced1ed)C(fP,0xf719cfac)C(fQ,0x6ab7f32e)C(fR,0x4f4f171e)if(_w)inc_p2_s2c_hi();}}
G0(0x2000u)u32 A0=b|S,A1=Q|d,A2=u|a,A3=N|E,A4=I|F,A5=t|i,A6=g|h,A7=b|Q,A8=M|P,A9=d|S,AA=m|c,AB=A|A7,AC=x|VD,AD=r|A3,AE=y|l,AF=n|q,AG=a|A4,AH=A2|A5,AI=N|AG,AJ=p|f,AK=e|AD,AL=P|UD,AM=F|A8,AN=A2|A6,AO=b|s,AP=L|I,AQ=M|AC,AR=E|A8,AS=p|e,AT=j|J,AU=d|v,AV=x|A9,AW=k|a,AX=k|A0,AY=U|A1,AZ=U|AH,Aa=s|w,Ab=y|QI,Ac=m|g,Ad=g|A0,Ae=h|c,Af=h|AA,Ag=T|AF,Ah=v|AE,Ai=w|l,Aj=w|QK,Ak=n|AN,Al=q|A0,Am=i|QN,An=PI|AU,Ao=PK|AE,Ap=UD|A0,Aq=UD|AH,Ar=VD|A1,As=VD|A6,At=A1|Aa,Au=A4|AL,Av=AA|Al,Aw=AC|AI,Ax=AJ|AM,Ay=AO|Ab,Az=Ai|An,f0=P|l|PM|A1|AN|AP,f1=M|N|J|i|QM|Av,f2=AB|AK|AP|AW,f3=AT|AV|Ax,f4=L|x|A7|AW|Ax,f5=A|I|A9|AK|AT,f6=AA|Aq|Ay,f7=AF|As|Az,f8=Ac|Aq|At,f9=VD|A0|AF|Ae|Ah,fA=m|Aj|Ak|Ap,fB=q|c|A5|Ao|Ar,fC=l|PN|a|AM|Ae|Ap,fD=I|A3|Ac|Am|Ar,fE=M|QO|a|A3|AB|As,fF=c|i|Z|AV|Au,fG=r|i|V|A9|Aw,fH=p|h|W|UD|AB|AR,fI=X|AB|AG|AL|AS,fJ=f|Y|A9|AD|AQ,fK=A|AJ|AX|Au,fL=j|z|A1|AK|AQ,fM=c|AZ|Az,fN=m|A6|Ag|Ay,fO=AZ|Ad|Ah,fP=Af|Ag|At,fQ=AY|Ak|Ao,fR=T|A5|Aj|Av,fS=PN|AI|AY|Af,fT=T|l|AR|Ad|Am,fU=AS|AX|Aw;MP15S1(0x46b3dda3,0xd51a804f,0x46e092c5,0x51fdaa67,0x1bdb6d9e,0x8f96e26c,0x5c64b943,0x4f0101fc,0x1d61fbd,0x9c78233f,0x9e74e21a,0x50c2fe0d,0x1ae439f4,0x8ea9b606,0x5d5bed29,0x34de48b0)
G0(0x4000u)u32 A0=N|U,A1=d|a,A2=P|T,A3=M|F,A4=E|I,A5=b|x,A6=Q|A3,A7=S|A4,A8=A|r,A9=p|A5,AA=U|q,AB=t|h,AC=u|T,AD=n|i,AE=b|w,AF=d|A8,AG=s|l,AH=m|g,AI=A0|A6,AJ=A1|A2,AK=AA|AB,AL=AC|AD,AM=Q|c,AN=S|AH,AO=c|A1,AP=A0|A7,AQ=A2|A7,AR=Q|f,AS=A|h,AT=e|S,AU=e|k,AV=j|z,AW=d|y,AX=x|r,AY=f|k,AZ=y|AL,Aa=m|v,Ab=g|QI,Ac=h|AF,Ad=v|AN,Ae=i|QO,Af=i|a,Ag=PI|Aa,Ah=Z|AS,Ai=V|A2,Aj=Y|A9,Ak=W|AP,Al=X|A8,Am=a|AE,An=A0|A3,Ao=A4|AR,Ap=A5|Ae,Aq=A6|Ai,Ar=A9|AV,As=A9|Af,At=AE|AK,Au=AG|AM,Av=AG|Ab,Aw=AK|AW,Ax=AL|Am,Ay=AT|An,f0=g|A7|AJ|Ah,f1=c|AI|Ap,f2=Aq|As,f3=Ac|Ak,f4=A1|Al|Ay,f5=A2|Aj|Ao,f6=AF|AI|AY,f7=e|AQ|Ar,f8=A1|AZ|Av,f9=c|Ag|At,fA=Au|Ax,fB=Ad|Aw,fC=S|w|l|QK|AB|AC|AO,fD=b|Q|y|PK|AA|AD|AH,fE=M|E|h|PN|AJ|AN,fF=b|I|F|l|i|QN|A0|AM,fG=AI|AO|Ah,fH=g|AQ|Ap,fI=Ak|As,fJ=Ac|Aq,fK=AJ|Al|Ao,fL=Aj|Ay,fM=AF|AQ|AU,fN=f|AI|Ar,fO=AO|AZ|Ag,fP=At|Av,fQ=Ad|Ax,fR=Au|Aw,fS=A6|AJ|AU|AX,fT=A1|AP|AX|AY;MP14S2(0x4e3e5596,0xe94bd7,0x9d477755,0x9f4bb670,0x52bc56d9,0x189a9120,0x8cd71ed2,0x5f2545fd,0x4c40fd42,0x297e303,0x9f39df81,0x9d351ea4,0x19a94d5b,0x538f8aa2,0x35e11cda,0x379fb40e)
G0(0x8000u)u32 A0=b|U,A1=d|T,A2=Q|E,A3=M|A2,A4=N|A0,A5=S|F,A6=P|A1,A7=A|p,A8=I|A5,A9=x|r,AA=h|a,AB=c|i,AC=b|T,AD=d|U,AE=x|A3,AF=u|m,AG=g|w,AH=q|l,AI=i|A4,AJ=Q|t,AK=N|AD,AL=S|n,AM=P|AC,AN=y|AB,AO=A6|A7,AP=A6|A9,AQ=AA|AF,AR=Q|I,AS=M|E,AT=M|m,AU=A|QO,AV=p|a,AW=e|j,AX=e|X,AY=S|a,AZ=I|l,Aa=F|AR,Ab=f|k,Ac=f|Y,Ad=s|AH,Ae=g|AI,Af=g|AK,Ag=v|AQ,Ah=c|A6,Ai=PK|AJ,Aj=PN|A2,Ak=Z|AE,Al=V|AI,Am=QK|AH,An=QN|A5,Ao=z|A8,Ap=A0|AN,Aq=A1|AG,Ar=A4|A7,As=A4|A9,At=A8|AU,Au=AB|AM,Av=AE|AV,Aw=AL|Am,Ax=AS|AY,Ay=AT|An,Az=AZ|Aj,f0=AQ|Ai|Aq,f1=Ap|Aw,f2=AA|Ah|Az,f3=Ae|Ay,f4=AA|Af|At,f5=Ak|Au,f6=a|A3|A9|Al,f7=h|W|A8|AO,f8=AO|AX|Ax,f9=Aa|Ac|As,fA=A3|AO|Ab,fB=AW|Ao|As,fC=n|PI|A0|AG|Ag,fD=t|QI|A1|AN|Ad,fE=y|c|AD|AL|Ag,fF=i|AC|AG|AJ|Ad,fG=a|AF|Ai|Ap,fH=h|Aq|Aw,fI=a|Ae|Az,fJ=h|Ah|Ay,fK=a|At|Au,fL=h|Af|Ak,fM=W|A3|AA|AP,fN=A7|A8|Al,fO=Ac|Ar|Ax,fP=AP|AX|Aa,fQ=A3|AW|Ar,fR=AP|Ab|Ao,fS=e|k|AK|Av,fT=j|f|AM|Av;MP14S2(0xc7c20550,0x14305e7f,0x755e6c0,0x4982f881,0xd42cc403,0xd6200526,0x8f837a5f,0xc5a5bda6,0x51e83254,0x821a697b,0x917fd1c4,0xdfa8cf85,0x4206f307,0x400a3222,0x7c8aaf8c,0xeaa09888)
G0(0x10000u)u32 A0=U|a,A1=b|T,A2=A|r,A3=p|x,A4=d|K,A5=N|e,A6=P|f,A7=u|l,A8=m|q,A9=b|A0,AA=E|D,AB=d|i,AC=F|A3,AD=K|h,AE=M|AC,AF=I|A2,AG=k|A4,AH=g|A8,AI=D|AB,AJ=c|A7,AK=a|A1,AL=E|A5,AM=j|A6,AN=F|VL,AO=M|t,AP=M|QM,AQ=N|AJ,AR=j|A5,AS=d|I,AT=d|UI,AU=I|AD,AV=P|PM,AW=F|UK,AX=k|VI,AY=U|n,AZ=U|UL,Aa=s|h,Ab=g|T,Ac=g|AK,Ad=h|VI,Ae=T|AG,Af=T|AI,Ag=D|A2,Ah=v|i,Ai=c|A8,Aj=c|AA,Ak=i|UI,Al=PL|AH,Am=QL|AJ,An=VK|A3,Ao=VK|AD,Ap=A0|AG,Aq=A0|AT,Ar=A1|AA,As=A1|AX,At=A4|Ah,Au=AF|AL,Av=AS|Ad,f0=PL|A7|AO|Ac|Ak,f1=QL|AY|Ai|Av,f2=N|A9|AP|Ai|Ak,f3=A7|AV|Ab|Av,f4=AE|AM|Aq,f5=As|Au,f6=j|Aq|Au,f7=A6|AE|As,f8=a|AO|Af|Am,f9=b|AU|AY|Al,fA=P|A0|AH|AI|AP,fB=PM|A1|AQ|AU,fC=D|A9|AE|AR,fD=E|A6|AF|Ae,fE=A9|AA|AF|AM,fF=A5|AE|Ae,fG=n|AK|Am|Ao,fH=U|t|UK|AI|Al,fI=A9|AH|AV|Ao,fJ=QM|UK|AQ|Af,fK=AL|An|Ap,fL=A1|AM|AW|Ag,fM=A2|A6|AW|Ap,fN=AR|An|Ar,fO=s|m|PN|AD|AN|Ac,fP=v|l|QN|AB|AZ|Aj,fQ=A|Z|UL|A9|Aa|Aj,fR=x|QO|AN|Ab|At,fS=W|UL|A0|AC|At,fT=V|VL|A2|Aa|Ar,fU=f|v|X|AK|AN|Ag,fV=E|e|s|Y|A3|A4|AZ;MP16(0x1acf0992,0x894ff3cd,0x1ae6ae21,0x891cbcab,0x50e9ce6b,0xc3693434,0x50c069d8,0xc33a7b52,0xc4a44199,0x5724bbc6,0xc48de62a,0x5777f4a0,0x17561ab6,0x433a209,0x4ae4bc48,0xd74a80ca)
G0(0x20000u)u32 A0=b|K,A1=y|T,A2=d|D,A3=U|w,A4=v|a,A5=s|n,A6=b|D,A7=d|K,A8=A|r,A9=p|e,AA=j|A0,AB=f|k,AC=U|y,AD=s|VM,AE=t|u,AF=m|q,AG=T|w,AH=UM|A3,AI=p|x,AJ=k|A2,AK=g|A1,AL=v|A0,AM=l|c,AN=a|A5,AO=A1|A4,AP=e|q,AQ=e|A8,AR=j|f,AS=x|A4,AT=r|s,AU=k|A9,AV=U|UL,AW=t|VN,AX=t|AF,AY=u|AM,AZ=h|a,Aa=v|i,Ab=v|AE,Ac=n|UN,Ad=l|UP,Ae=UM|AO,Af=UQ|A2,Ag=VO|AP,Ah=VP|AF,Ai=z|A2,Aj=A1|AD,Ak=A6|A9,Al=A6|AD,Am=A7|A8,An=AT|AW,f0=F|k|T|VL|AL|AQ,f1=E|s|AI|AR|AV|Ai,f2=s|QN|A0|AH|AM|AZ,f3=m|PN|VM|A2|AK|Aa,f4=x|QO|AK|AZ|Al,f5=A|c|Z|A7|AH|Aa,f6=i|V|Ae|Am,f7=h|W|A3|AI|Al,f8=X|AH|AS|Ak,f9=f|Y|Aj|Am,fA=AB|AH|AI|AL,fB=j|AQ|Ai|Aj,fC=a|A7|AB|AC|An,fD=j|v|AG|Ac|Ak,fE=A3|A4|A7|AU|Ac,fF=A1|A6|AR|An,fG=AG|AJ|AN|Ag,fH=f|UO|AA|AC|Ab,fI=UO|A2|AB|AE|AO,fJ=A3|A5|AA|Ag,fK=A4|AA|AE|AG|Ad,fL=A5|AC|AJ|Ah,fM=A1|AA|AN|Ah,fN=A3|AJ|Ab|Ad,fO=g|A4|AC|AX|Af,fP=VQ|A0|A5|AG|AY,fQ=A3|AN|AY|Af,fR=VQ|AK|AL|AX,fS=F|r|A0|AB|AS|AV,fT=A|A0|AU|Ae;MP14S2(0xd54641ef,0x84d6e0e9,0x97b35856,0xd9644617,0x44ca7a95,0x46c6bbb0,0x177fbd05,0x8485af8f,0x41a05ba,0x97e01730,0x4acd1bfb,0xd9370971,0xd7632779,0x449935f3,0x7feceb45,0xec6c111a)
G0(0x40000u)u32 A0=d|h,A1=b|i,A2=u|g,A3=q|c,A4=P|VD,A5=y|m,A6=w|l,A7=N|UD,A8=E|S,A9=s|n,AA=t|v,AB=a|A0,AC=b|a,AD=Q|F,AE=A|A4,AF=I|A8,AG=T|A2,AH=A3|A5,AI=M|A1,AJ=p|x,AK=d|i,AL=r|AE,AM=U|A6,AN=y|l,AO=m|w,AP=A7|AJ,AQ=Q|t,AR=M|d,AS=j|AF,AT=S|h,AU=S|A1,AV=f|AC,AW=K|A0,AX=K|AB,AY=u|c,AZ=g|q,Aa=g|A7,Ab=T|A1,Ac=D|z,Ad=v|n,Ae=c|A4,Af=PI|AN,Ag=QI|AO,Ah=UD|A9,Ai=VD|A2,Aj=a|AI,Ak=A3|AM,Al=A5|AG,Am=A6|Ai,An=AA|AH,Ao=AD|Ae,Ap=AK|AQ,Aq=AL|AR,f0=U|AW|An,f1=A1|A6|A9|AG|Ac,f2=A2|A9|AM|AW,f3=Ab|Ac|An,f4=h|AC|AZ|Ag|Ah,f5=VD|AA|AK|AY|Af,f6=Q|AB|AH|Ah,f7=AA|AU|Am,f8=t|QK|UD|a|AH|AU,f9=Q|n|PK|A0|Am,fA=l|QN|A8|Aa|Aj,fB=I|m|PN|A0|Ao,fC=x|QO|Aj|Ao,fD=A|Z|A0|AF|Aa,fE=W|AB|AF|AL,fF=V|AD|AI|AP,fG=Q|E|I|Y|AP|AV,fH=e|S|F|X|Aq,fI=b|e|AP|AS,fJ=f|k|z|AD|Aq,fK=U|AB|AZ|Ad|Af,fL=s|t|AY|Ab|Ag,fM=AC|AT|Ad|Ak,fN=s|Al|Ap,fO=PK|a|Ak|Ap,fP=b|n|QK|AT|Al,fQ=AA|AG|AO|AX,fR=T|A3|A9|AN|AX,fS=p|AE|AS|AV;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0xd56fe65c)CP(f2,f3,0x4695f4d6)CP(f4,f5,0xcf16e248)CP(f6,f7,0x853025b1)CP(f8,f9,0x117daa43)CP(fA,fB,0xc28ff16c)CP(fC,fD,0xd1ea49d3)CP(fE,fF,0x9f3d5792)CP(fG,fH,0x2936b10)CP(fI,fJ,0x9faa35)CP(fK,fL,0xce29b622)CP(fM,fN,0x840f71db)CP(fO,fP,0x1042fe29)C(fQ,0x7fc54cf6)C(fR,0xec3f5e7c)C(fS,0xaa35009f)if(_w)inc_p2_s2c_hi();}}
G0(0x80000u)u32 A0=N|T,A1=d|a,A2=P|U,A3=Q|E,A4=S|F,A5=b|A,A6=M|A3,A7=I|A4,A8=p|A5,A9=x|r,AA=i|A1,AB=b|h,AC=d|A9,AD=U|u,AE=g|A2,AF=T|q,AG=c|A0,AH=e|A2,AI=f|A0,AJ=s|l,AK=y|g,AL=t|w,AM=m|v,AN=n|i,AO=c|AD,AP=b|AN,AQ=Q|e,AR=Q|AB,AS=M|E,AT=M|A4,AU=A|j,AV=j|AC,AW=S|f,AX=I|F,AY=I|A3,AZ=x|Z,Aa=r|A1,Ab=k|z,Ac=m|QN,Ad=h|QO,Ae=h|a,Af=h|A1,Ag=l|PN,Ah=i|AC,Ai=PI|AM,Aj=V|A2,Ak=Y|A1,Al=QI|AJ,Am=W|A0,An=X|A8,Ao=A0|AQ,Ap=A2|AS,Aq=A5|Ad,Ar=A6|A8,As=A6|AE,At=A7|A8,Au=A7|AG,Av=A9|Ak,Aw=AA|AZ,Ax=AA|Ac,Ay=AB|Ag,Az=AE|AY,D0=AF|AK,D1=AF|AL,D2=AG|AT,D3=AU|Aa,D4=AW|Ap,D5=AX|Ao,D6=Af|D1,f0=Ax|Az,f1=Ay|D2,f2=Au|Aw,f3=Aq|As,f4=Ae|Am|Ar,f5=A7|Ah|Aj,f6=Av|D4,f7=An|D5,f8=A6|AH|AV,f9=AI|Ab|At,fA=c|Al|D6,fB=AD|AK|AP|Ai,fC=t|a|AJ|AR|D0,fD=d|S|w|AM|AN|AO,fE=S|n|l|QK|AA|D0,fF=m|PK|AL|AO|AR,fG=Ax|D2,fH=Ay|Az,fI=As|Aw,fJ=Aq|Au,fK=Ae|Aj|At,fL=A6|Ah|Am,fM=Av|D5,fN=An|D4,fO=A7|AI|AV,fP=AH|Ab|Ar,fQ=g|Ai|D6,fR=y|AO|AP|Al,fS=A6|AI|D3,fT=A7|AH|D3;MP14S2(0xc3b0a506,0xd0d51db9,0x9e0203f8,0x3ac3f7a,0x1a0fe5f,0xcc571ef6,0x8671d90f,0x123c56fd,0xc1ce0dd2,0xd2abb56d,0x9c7cab2c,0x1d297ae,0x3de568b,0x87420574,0xab0a54f5,0xa974fc21)
G0(0x100000u)u32 A0=b|U,A1=N|T,A2=d|i,A3=Q|F,A4=M|A3,A5=E|S,A6=P|A0,A7=A|A4,A8=p|x,A9=I|A5,AA=y|c,AB=u|l,AC=m|q,AD=g|h,AE=a|A1,AF=a|AC,AG=Q|n,AH=S|t,AI=U|A2,AJ=h|A6,AK=T|AA,AL=A|r,AM=d|f,AN=s|AB,AO=v|AF,AP=w|AD,AQ=b|h,AR=b|A7,AS=Q|E,AT=M|S,AU=M|m,AV=e|X,AW=I|l,AX=I|AL,AY=P|c,AZ=F|A8,Aa=x|QO,Ab=r|A7,Ac=g|w,Ad=g|A2,Ae=c|AJ,Af=PK|AF,Ag=PN|A5,Ah=V|A2,Ai=Y|AM,Aj=QK|AB,Ak=QN|A3,Al=W|AJ,Am=A0|AP,An=A1|A8,Ao=A2|AK,Ap=A6|AV,Aq=A9|Aa,Ar=AG|AN,As=AG|Af,At=AH|AO,Au=AH|Aj,Av=AI|AY,Aw=AI|Ac,Ax=AK|AQ,Ay=AS|AX,Az=AT|AZ,D0=AU|Ag,D1=AW|Ak,f0=At|Ax,f1=Ar|Aw,f2=Ao|As,f3=Am|Au,f4=AE|Ad|D1,f5=Ae|D0,f6=a|Aq|Av,f7=Z|A1|AD|AR,f8=a|Ab|Al,f9=A9|Ah|An,fA=AE|Ai|Az,fB=Ap|Ay,fC=e|j|d|A4|An,fD=f|k|z|A6|A9|AL,fE=t|i|PI|A0|AA|AO,fF=d|T|n|QI|AN|AP,fG=At|Aw,fH=Ar|Ax,fI=Am|As,fJ=Ao|Au,fK=a|Ae|D1,fL=A1|Ad|D0,fM=b|AD|AE|Aq,fN=Z|A7|Av,fO=AE|Ab|Ah,fP=A8|A9|Al,fQ=a|Ap|Az,fR=A1|Ai|Ay,fS=p|j|P|U|a|A7|AM,fT=p|e|k|AE|AR;MP14S2(0xcd64c28d,0x59294d7f,0x8adb1650,0x99beaeef,0xd769b0ae,0x4ac78c2c,0x48cb4d09,0x11683270,0x5b4ef589,0xcf037a7b,0x1cf12154,0xf9499eb,0x414387aa,0xdcedbb28,0xe261e7a3,0x744bd0a7)
G0(0x200000u)u32 A0=U|a,A1=b|T,A2=N|e,A3=E|A,A4=d|h,A5=P|f,A6=F|x,A7=u|m,A8=q|l,A9=b|A0,AA=M|p,AB=j|d,AC=I|r,AD=K|i,AE=D|A4,AF=k|D,AG=K|AB,AH=g|A8,AI=c|A7,AJ=A3|AA,AK=A6|AC,AL=a|A1,AM=b|U,AN=M|h,AO=M|AE,AP=N|QM,AQ=E|x,AR=A|p,AS=j|VI,AT=d|I,AU=d|k,AV=I|AD,AW=P|PM,AX=F|VK,AY=r|UK,AZ=U|g,Aa=K|v,Ab=s|D,Ac=t|PL,Ad=g|A9,Ae=T|c,Af=T|A2,Ag=T|AH,Ah=n|QL,Ai=c|AL,Aj=i|VI,Ak=i|A6,Al=UI|A0,Am=UI|AN,An=UK|AE,Ao=VK|AD,Ap=A0|AG,Aq=A1|A2,Ar=A1|A5,As=A3|A4,At=A5|AJ,Au=A9|AF,Av=AQ|AY,Aw=AR|AX,Ax=AT|Aj,Ay=AU|Al,Az=Aa|As,D0=Ab|Ak,f0=Q|k|A5|A6|AA|AM,f1=S|z|A3|AB|AC|Af,f2=A8|Ah|Ai|Am,f3=A7|AZ|Ac|Ax,f4=A7|AW|Ad|Am,f5=A8|AP|Ae|Ax,f6=A2|AJ|Ay,f7=AK|AS|Ar,f8=A5|AK|Ay,f9=AJ|AS|Aq,fA=n|PL|a|AO|Ag,fB=t|QL|AI|AM|AV,fC=N|PM|A0|AI|AO,fD=P|QM|A1|AH|AV,fE=At|Au,fF=AG|AK|Af,fG=A2|AK|Au,fH=T|AG|At,fI=AH|AL|Ac|Ao,fJ=U|AI|Ah|An,fK=A9|AI|AP|Ao,fL=AW|Ag|An,fM=A5|Ap|Aw,fN=AF|Aq|Av,fO=A2|Ap|Av,fP=AF|Ar|Aw,fQ=E|s|m|QN|UL|AD|Ai,fR=F|v|l|PN|VL|AE|AZ,fS=Z|VL|Ad|D0,fT=QO|UL|Ae|Az,fU=p|V|VL|A0|Az,fV=r|W|UL|A1|D0;MP16(0xdee17a0d,0x842441bd,0x17a4bbe2,0x840de60e,0x17f7f484,0xce028644,0x5d827c1b,0xce2b21f7,0x5dd1337d,0x5a4f09b6,0xc9cff3e9,0x5a66ae05,0xc99cbc8f,0x89bd5299,0x9ad8ea26,0xd40ff467)
G0(0x400000u)u32 A0=b|K,A1=T|w,A2=v|a,A3=d|U,A4=s|D,A5=A|p,A6=e|r,A7=d|A1,A8=f|y,A9=U|A0,AA=j|A2,AB=K|A3,AC=y|l,AD=t|u,AE=n|q,AF=b|D,AG=b|A4,AH=j|v,AI=x|r,AJ=s|a,AK=T|A0,AL=UM|A7,AM=E|UL,AN=p|t,AO=e|k,AP=j|w,AQ=F|VL,AR=x|VM,AS=x|A6,AT=f|AI,AU=k|A1,AV=k|A8,AW=U|A5,AX=s|X,AY=m|D,AZ=m|UP,Aa=g|AC,Ab=h|v,Ac=T|AF,Ad=D|AE,Ae=n|UN,Af=c|AY,Ag=i|UM,Ah=Y|A2,Ai=VM|A9,Aj=VN|AN,Ak=VO|AD,Al=VP|AC,Am=z|A4,An=A5|AQ,Ao=A6|Ae,Ap=AD|AZ,Aq=AG|Ag,f0=AM|AS|Ac|Ah,f1=f|AB|AX|An,f2=AH|AK|AM|AT,f3=A3|AO|Am|An,f4=i|PN|AJ|Aa|Ai,f5=QN|AL|Ab|Af,f6=A|c|QO|a|A1|Aq,f7=y|g|Z|AB|AR|Ab,f8=K|h|W|VM|A2|A7|AI,f9=y|V|AW|Aq,fA=VM|A8|AF|AW|Ah,fB=K|AL|AS|AX,fC=e|y|A5|AH|Ai,fD=k|AL|AT|Am,fE=AB|AJ|AP|Ao,fF=v|AV|Ac|Aj,fG=A8|AA|AB|Aj,fH=AG|AU|Ao,fI=j|d|T|a|A4|A8|Ak,fJ=v|w|UO|A9|AE|AO,fK=e|UO|A7|AA|Ad,fL=s|A9|AV|Ak,fM=k|A2|AE|AK|Al,fN=A3|A4|AP|Ap,fO=A0|AJ|AU|Ap,fP=A3|AH|Ad|Al,fQ=u|w|n|VQ|A2|A3|Af,fR=s|t|q|UQ|AK|Aa,fS=E|A|VL|A6|A9|AA,fT=p|f|A0|A1|AA|AR;MP14S2(0x49a1c8e5,0x4bad09c0,0x1a3da8c6,0x9581079,0x478f0e38,0xda2132ba,0xd82df39f,0x8994f52a,0x1a6ee7a0,0x9af14d95,0x90b5f1f,0xd42653d4,0x47dc415e,0x49886f56,0xe107a36a,0x72875935)
G0(0x800000u)u32 A0=d|i,A1=s|t,A2=u|g,A3=v|n,A4=q|c,A5=b|m,A6=K|A0,A7=l|A1,A8=PD|a,A9=Q|I,AA=M|S,AB=y|D,AC=u|c,AD=g|q,AE=w|QD,AF=d|h,AG=h|A5,AH=A2|A6,AI=b|h,AJ=b|QD,AK=m|A3,AL=T|w,AM=a|AE,AN=A4|A6,AO=N|p,AP=N|PM,AQ=E|A,AR=e|P,AS=j|d,AT=P|QM,AU=F|x,AV=r|AQ,AW=f|AO,AX=k|AJ,AY=U|A7,AZ=K|AC,Aa=y|AN,Ab=t|QL,Ac=m|AF,Ad=D|A3,Ae=n|l,Af=l|PD,Ag=l|A2,Ah=i|a,Ai=i|A8,Aj=PD|A4,Ak=PL|A9,Al=QD|A9,Am=A2|AG,An=A3|AB,Ao=A4|AI,Ap=A8|AS,Aq=AA|AT,Ar=AA|Ab,As=AP|Al,At=AR|AV,Au=AU|AW,f0=d|VQ|a|AB|AD|AY,f1=UQ|A3|A5|AL|AZ,f2=U|w|AH|AK,f3=T|z|A7|AB|Ao,f4=AY|Aa,f5=z|AL|Ad|Am,f6=s|AH|AM|Ae,f7=t|v|AB|AG|Aj,f8=D|A0|AC|AK|AM,f9=K|y|PD|A7|AD|AI,fA=A8|Am|An,fB=A7|AE|AN,fC=AJ|Ag|Ah|Ar,fD=n|Ac|Aj|Ak,fE=A4|A5|Ai|Aq,fF=AF|Ag|As,fG=AA|Ap|Au,fH=A9|AX|At,fI=S|I|Ap|At,fJ=Q|M|AX|Au,fK=y|m|A1|A8|AH,fL=l|AE|Ad|Ao,fM=A1|AG|AM|AZ,fN=A0|AD|Af|An,fO=b|AC|Ae|Ai|Ak,fP=QD|AD|Ac|Ar,fQ=A5|AD|Ah|As,fR=AC|AF|Af|Aq,fS=T|a|AK|Aa,fT=a|A7|AH|AL;MP14S2(0xda727ddc,0x4b84ae73,0xd87ebcf9,0x29464f2,0x49817f70,0xdfab4874,0x4ae73bb9,0xd967c1e6,0x4ace9c0a,0xd9348e80,0x4bffd7a4,0xddd5e0a0,0x4899936d,0xdb196932,0xe12e04d9,0x72d41653)
G0(0x1000000u)u32 A0=b|PD,A1=d|QD,A2=M|a,A3=Q|I,A4=b|QD,A5=E|x,A6=A|F,A7=j|A1,A8=d|PD,A9=S|A2,AA=k|A0,AB=m|c,AC=g|l,AD=h|A8,AE=i|A4,AF=N|e,AG=N|AE,AH=p|P,AI=I|a,AJ=P|AD,AK=r|f,AL=h|A1,AM=i|A0,AN=E|UI,AO=S|A6,AP=F|VI,AQ=y|q,AR=t|AC,AS=u|w,AT=n|AB,AU=a|AS,AV=A5|A7,AW=A5|AA,AX=Q|M,AY=N|AK,AZ=A|AN,Aa=p|AF,Ab=e|AH,Ac=P|AK,Ad=x|AP,Ae=r|AF,Af=f|AH,Ag=s|AQ,Ah=u|m,Ai=g|Ah,Aj=v|AR,Ak=q|l,Al=c|Ak,Am=PL|AM,An=PM|A9,Ao=QL|AL,Ap=QM|A3,Aq=A3|A6,Ar=AA|AO,As=AT|Ag,At=AU|Aj,f0=a|A3|AV|Ab,f1=M|AY|Ar,f2=Q|A2|A6|A7|AY,f3=S|I|AW|Ab,f4=h|D|A4|At,f5=K|i|A8|As,f6=n|A9|Ai|Am,f7=t|A3|Al|Ao,f8=AG|Al|An,f9=AJ|Ai|Ap,fA=A9|AV|Ac,fB=AA|Aa|Aq,fC=A7|AI|AO|Aa,fD=AW|AX|Ac,fE=u|A9|AT|Ao,fF=q|A3|AR|Am,fG=q|AC|AJ|An,fH=u|AB|AG|Ap,fI=A9|AW|Ae,fJ=A7|Af|Aq,fK=AI|Af|Ar,fL=AV|AX|Ae,fM=UI|AM|At,fN=VI|AL|As,fO=n|PK|VI|AC|AD|AU,fP=t|QK|UI|AB|AE|AQ,fQ=PN|AB|AI|AJ|AP,fR=M|QN|AC|AG|AN,fS=N|g|Z|AI|AL|AZ,fT=M|P|c|QO|AM|Ad,fU=p|V|A2|AG|Ad,fV=I|r|W|AJ|AZ;MP16(0x48b034de,0xdb4a2654,0x96c0fb22,0x38c88ef,0x900c72b0,0x3a52f5c,0x905f3dd6,0x95a6bfeb,0x62645b4,0x958f1858,0x6750ad2,0x4acc0bdf,0xde81842d,0xd73df02,0x1e1667bd,0x50c179fc)
G0(0x2000000u)u32 A0=P|QD,A1=N|PD,A2=E|D,A3=F|K,A4=A|r,A5=p|x,A6=b|h,A7=d|i,A8=a|A0,A9=A1|A4,AA=b|f,AB=M|F,AC=M|A3,AD=e|d,AE=d|f,AF=I|A5,AG=g|A1,AH=VK|A2,AI=b|e,AJ=N|QD,AK=E|Y,AL=I|A6,AM=x|r,AN=l|c,AO=UK|A3,AP=a|AB,AQ=A|c,AR=j|z,AS=j|AH,AT=P|PD,AU=x|QO,AV=k|VI,AW=k|AA,AX=K|a,AY=m|PN,AZ=D|X,Aa=Z|A8,Ab=V|A9,Ac=QN|A0,Ad=W|A5,Ae=a|AG,Af=A0|A5,Ag=A0|AF,Ah=A2|A7,Ai=A2|AL,Aj=A4|AT,Ak=A6|AH,Al=A6|AN,Am=A7|AC,An=A7|AO,Ao=A8|AM,Ap=A8|Ad,Aq=AD|AP,Ar=AF|AJ,As=AG|AU,At=AQ|Aa,Au=AY|Ae,f0=X|UI|Aj|Aq,f1=VI|AA|AK|Ar,f2=AB|AE|AV|Aj,f3=E|UI|AI|AR|Ar,f4=y|u|n|PD|PK|AX|Al,f5=t|m|g|D|w|q|QD|QK|A7,f6=A3|AL|Au,f7=M|AN|Ac|Ah,f8=Ai|At,f9=Am|As,fA=Am|Ap,fB=Ab|Ai,fC=A9|AA|AP|AZ,fD=K|AD|AK|Ag,fE=k|A9|AC|AI,fF=A2|AE|AR|Ag,fG=UK|Ah|Au,fH=VK|A3|Ac|Al,fI=An|At,fJ=Ak|As,fK=Ak|Ap,fL=Ab|An,fM=VK|A9|AE|AK|AX,fN=F|UK|AI|AZ|Af,fO=A9|AD|AS,fP=z|AO|AW|Af,fQ=AJ|AM|AV|Aq,fR=AC|AW|Ao,fS=AE|AS|Ao;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0xcd6f457e)CP(f2,f3,0xcf63845b)CP(f4,f5,0x94a743d4)CP(f6,f7,0x475518fb)CP(f8,f9,0x5430a044)CP(fA,fB,0x1ae7be05)CP(fC,fD,0x87498287)CP(fE,fF,0x854543a2)CP(fG,fH,0xd3189709)CP(fI,fJ,0xc07d2fb6)CP(fK,fL,0x8eaa31f7)CP(fM,fN,0x13040d75)CP(fO,fP,0x1108cc50)C(fQ,0x65c92ef1)C(fR,0x2fefe908)C(fS,0xbba266fa)if(_w)inc_p2_s2c_hi();}}
G0(0x4000000u)u32 A0=y|PD,A1=w|QD,A2=b|D,A3=d|K,A4=s|a,A5=p|e,A6=d|D,A7=t|A0,A8=v|a,A9=b|K,AA=r|f,AB=n|A1,AC=A|AA,AD=j|A2,AE=x|A5,AF=k|v,AG=t|A1,AH=n|A0,AI=s|u,AJ=m|A8,AK=q|VO,AL=UN|A3,AM=VN|A2,AN=E|UL,AO=e|A9,AP=j|f,AQ=F|VL,AR=k|s,AS=s|A7,AT=u|UO,AU=g|i,AV=h|c,AW=h|A4,AX=v|i,AY=v|X,AZ=q|AJ,Aa=l|AI,Ab=PD|A3,Ac=V|AG,Ad=Y|A4,Ae=QD|AD,Af=W|AH,Ag=UM|AC,Ah=UO|A3,Ai=VM|AE,Aj=z|AF,Ak=A2|A7,Al=A6|AT,Am=AC|AN,An=AE|AQ,f0=QD|QM|UL|A6|AU|AZ,f1=PD|PM|VL|A9|AV|Aa,f2=A8|Ae|An,f3=AR|Ab|Am,f4=A4|Ae|Am,f5=AF|Ab|An,f6=w|PD|A8|AD|Ag,f7=y|QD|A3|AR|Ai,f8=A0|A4|AD|Ai,f9=A1|A3|AF|Ag,fA=QO|A8|AB|AL|AU,fB=Z|AM|AS|AV,fC=r|AM|AW|Ac,fD=p|AL|AX|Af,fE=A5|A7|AL|Ad,fF=AA|AB|AM|AY,fG=p|UN|A6|AP|AS,fH=r|VN|AB|AO|Aj,fI=A9|AK|AW|Af,fJ=AX|Ac|Al,fK=f|AB|Ad|Al,fL=A7|AK|AO|AY,fM=e|j|AB|AI|Ah,fN=f|AK|Aj|Ak,fO=X|VP|A9|AG|AZ,fP=Y|UP|A6|AH|Aa,fQ=j|VN|A4|A5|A6|AG,fR=q|A4|AH|AP|Ah,fS=k|u|VP|AJ|Ak;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x936a3679)CP(f2,f3,0xc36b95)CP(f4,f5,0x9339791f)CP(f6,f7,0x934391ca)CP(f8,f9,0xb98340)CP(fA,fB,0x138f7499)CP(fC,fD,0x5d586ad8)CP(fE,fF,0xc0f6565a)CP(fG,fH,0xc2fa977f)CP(fI,fJ,0x4e3dd267)CP(fK,fL,0xd393eee5)CP(fM,fN,0xd19f2fc0)CP(fO,fP,0x9d44f0a4)C(fQ,0x68503dd5)C(fR,0x7b35856a)C(fS,0x35e29b2b)if(_w)inc_p2_s2c_hi();}}
G0(0x8000000u)u32 A0=d|a,A1=u|l,A2=m|q,A3=b|J,A4=Q|I,A5=M|S,A6=K|y,A7=s|n,A8=t|v,A9=h|c,AA=b|L,AB=g|i,AC=D|w,AD=L|d,AE=N|E,AF=A|P,AG=p|f,AH=e|r,AI=j|a,AJ=J|A0,AK=F|AF,AL=x|AE,AM=k|AD,AN=u|m,AO=q|l,AP=A1|A8,AQ=A2|A7,AR=A3|AI,AS=b|QD,AT=d|A6,AU=g|h,AV=c|i,AW=L|n,AX=Q|M,AY=N|QM,AZ=S|I,Aa=P|PM,Ab=K|w,Ac=t|PL,Ad=PD|z,Ae=QL|A0,Af=A3|Ac,Ag=A4|AG,Ah=A5|AH,Ai=A6|A9,Aj=A7|Ad,Ak=AA|AB,Al=AA|AY,Am=AC|AQ,An=AG|AZ,Ao=AH|AX,Ap=AJ|Aa,Aq=AK|AM,Ar=AK|AR,As=AL|AM,At=AL|AR,Au=AW|Ae,f0=k|UP|A2|A8|AC|AS,f1=j|VP|A1|AT|Aj,f2=g|PD|VQ|AP|AT,f3=c|UQ|z|AS|Am,f4=PD|A0|AB|Am,f5=AP|AS|Ai,f6=a|AC|AP|Ak,f7=J|A9|AQ|AT,f8=y|D|A9|AJ|AP,f9=AQ|Ab|Ak,fA=A5|AN|AV|Au,fB=A4|AO|AU|Af,fC=A5|AB|AO|Ap,fD=A4|A9|AN|Al,fE=Ah|At,fF=Ag|Aq,fG=An|Ar,fH=Ao|As,fI=s|t|A6|AJ|AN|AU,fJ=v|n|AA|AC|AO|AV,fK=A1|A4|AB|Au,fL=A2|A5|A9|Af,fM=A2|A4|AV|Ap,fN=A1|A5|AU|Al,fO=Ag|At,fP=Ah|Aq,fQ=Ao|Ar,fR=An|As,fS=c|QD|VQ|A0|A8|AO|Ab,fT=b|AN|Ai|Aj;MP14S2(0x9f483181,0x2e60d03,0x9310deac,0x4ac083ce,0xdceab4ca,0x49a6c707,0xda263d58,0x498f60b4,0xda75723e,0x97ffaf48,0x2b3dc85,0x913326da,0x29a7b36,0x916069bc,0xa84ca7a9,0x8db44399)
G0(0x10000000u)u32 A0=b|J,A1=L|a,A2=M|d,A3=N|F,A4=E|P,A5=I|x,A6=d|i,A7=m|g,A8=h|c,A9=b|A1,AA=A|p,AB=J|A2,AC=P|F,AD=a|A0,AE=b|L,AF=N|E,AG=p|e,AH=J|A6,AI=r|f,AJ=t|q,AK=u|n,AL=l|A8,AM=UI|A3,AN=VI|A4,AO=A5|AC,AP=L|A2,AQ=Q|I,AR=Q|k,AS=M|A,AT=j|S,AU=d|A1,AV=S|i,AW=I|QN,AX=I|AA,AY=x|AB,AZ=K|i,Aa=y|A7,Ab=g|h,Ac=h|A9,Ad=h|AA,Ae=D|i,Af=l|c,Ag=PK|AJ,Ah=QK|AK,Ai=UI|AO,Aj=A0|AT,Ak=A0|AZ,Al=A1|A2,Am=A3|AI,An=A4|A5,Ao=AG|An,f0=PL|AD|AK|AL|AQ,f1=QL|A7|AJ|AP|AV,f2=N|q|PM|A7|AQ|Ac,f3=P|u|QM|AB|AV|Af,f4=AR|AU|Ao,f5=AS|Aj|Am,f6=A|AR|Al|Am,f7=Aj|Ao,f8=s|t|u|VI|A1|A6|Aa,f9=v|w|n|q|UI|A0|AL,fA=UI|Aa|Ac|Ah,fB=w|VI|AH|Af|Ag,fC=M|PN|A9|AL|AM,fD=A7|AH|AN|AW,fE=QO|AD|AN|AS|Ab,fF=L|c|Z|A5|A6|AM,fG=r|V|a|AH|Ai,fH=M|W|VI|AE|AF|Ad,fI=e|X|VI|A3|A9|AX,fJ=Y|UI|A4|AI|AY,fK=f|k|AE|AM|AX,fL=e|j|r|z|AN|AY,fM=m|D|w|A8|AU|Ah,fN=y|g|l|Ag|Ak,fO=D|l|PN|AC|Ab|Al,fP=m|c|AF|AW|Ak,fQ=A|K|QO|a|A8|AB|AF,fR=g|Z|AE|AO|Ae,fS=r|W|A3|A5|AD|Ae,fT=K|V|A4|AP|Ad,fU=k|AD|AG|Ai;MP15S1(0x9499eb81,0x71911de,0x94b04c32,0x74a5eb8,0x4bf35fb5,0xdfbed047,0xc4c8b68,0x1f2933d7,0x51fe2d96,0xcc501114,0xce5cd031,0x959817be,0x466a4c91,0x550ff42e,0x1bd8ea6f,0x64f67a9b)
G0(0x20000000u)u32 A0=b|D,A1=d|K,A2=N|J,A3=A|p,A4=x|r,A5=L|P,A6=a|A1,A7=e|A4,A8=f|A3,A9=b|K,AA=E|UK,AB=d|D,AC=F|A2,AD=L|v,AE=j|A6,AF=J|s,AG=k|A0,AH=i|a,AI=L|s,AJ=j|A9,AK=J|v,AL=F|A5,AM=k|AB,AN=g|AH,AO=h|c,AP=VK|AC,AQ=A5|AA,AR=M|E,AS=E|VL,AT=p|x,AU=e|A3,AV=I|AL,AW=F|UL,AX=f|z,AY=f|a,AZ=y|UM,Aa=t|VN,Ab=m|AB,Ac=h|A6,Ad=w|VM,Ae=n|UN,Af=l|A9,Ag=i|A0,Ah=Y|A0,Ai=A2|A4,Aj=A7|AE,Ak=A7|AG,Al=A8|AE,Am=A8|AG,An=AD|AO,Ao=AF|AN,Ap=AT|AY,f0=X|A6|A8|AV,f1=A2|A7|AR|Ah,f2=AM|AU|AV,f3=AJ|AR|AX|Ai,f4=E|PN|VK|A5|AN|Af,f5=QN|UK|AC|AO|Ab,f6=A|c|QO|A0|AH|AP,f7=x|g|h|Z|A1|AQ,f8=W|AA|Ac|Ai,f9=V|VK|A3|AL|Ag,fA=a|A8|AQ|Ah,fB=X|A1|A7|AP,fC=AJ|AQ|AU,fD=A4|AM|AP|AX,fE=q|QM|VL|Af|Ao,fF=u|PM|UL|Ab|An,fG=AF|AW|Aj,fH=AD|AS|Am,fI=AK|AS|Al,fJ=AI|AW|Ak,fK=AI|AZ|Al,fL=AK|Ad|Ak,fM=AD|Ad|Aj,fN=AF|AZ|Am,fO=y|Z|A0|Ae|Ao,fP=w|QO|A1|Aa|An,fQ=p|y|V|AK|Aa|Ac,fR=r|w|W|AI|Ae|Ag,fS=I|AC|AM|Ap,fT=A2|AA|AJ|Ap;MP14S2(0x8676d6ed,0x847a17c8,0xd227c363,0xc1427bdc,0x8f95659d,0x123b591f,0x1037983a,0x92556213,0x1fc3fff,0x92062d75,0x927cc5a0,0x186d72a,0x12b020f3,0x5c673eb2,0x2ed0bd62,0xba9d3290)
G0(0x40000000u)u32 A0=L|w,A1=J|y,A2=s|t,A3=v|n,A4=D|A0,A5=b|K,A6=d|q,A7=u|A3,A8=A1|A2,A9=b|m,AA=d|c,AB=l|a,AC=a|A4,AD=e|A1,AE=r|t,AF=k|K,AG=u|A2,AH=g|q,AI=h|AA,AJ=v|AE,AK=i|A5,AL=UO|A6,AM=b|j,AN=L|AH,AO=p|d,AP=j|A5,AQ=f|VO,AR=f|A0,AS=K|A1,AT=s|n,AU=m|A7,AV=D|A8,AW=D|AD,AX=l|z,AY=l|A8,AZ=Y|A5,Aa=UN|AJ,Ab=VN|AO,Ac=VP|AB,Ad=VQ|A9,Ae=A2|AL,Af=A3|AC,Ag=A4|A7,Ah=AT|Ab,f0=b|e|Y|AC|Aa,f1=f|X|AS|Ah,f2=AP|AR|Aa,f3=k|z|AW|Ah,f4=h|W|AL|Af,f5=u|V|VO|A8|AK,f6=a|A1|A7|AQ|AZ,f7=e|X|A4|Ae,f8=VO|A7|AM|AW,f9=z|AF|AR|Ae,fA=X|A6|AV|Ac,fB=UP|A0|AU|AZ,fC=UP|A6|AF|AY,fD=j|VP|z|A9|Ag,fE=g|A4|AG|Ad,fF=c|UQ|A3|A6|AS|AX,fG=y|A3|AB|AK|AN,fH=J|m|D|w|AG|AI,fI=AC|AI|AU,fJ=AH|AK|AY,fK=M|J|S|t|u|i|PL|AA|AB,fL=Q|I|h|n|QL|A9|AN,fM=VN|a|AD|AJ|AP,fN=q|AM|AQ|Af,fO=d|A0|AF|AG|Ac,fP=q|c|a|AV|Ad,fQ=AI|AX|Ag;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0xc1c90230)CP(f2,f3,0xc3c5c315)CP(f4,f5,0x4f02860d)CP(f6,f7,0xd2acba8f)CP(f8,f9,0xd0a07baa)CP(fA,fB,0x9c7ba4ce)CP(fC,fD,0x9e7765eb)CP(fE,fF,0x3d95969)CP(fG,fH,0x922f8ac6)CP(fI,fJ,0x9581079c)CP(fK,fL,0xcd7451)C(fM,0x696f69bf)C(fN,0x7a0ad100)C(fO,0x34ddcf41)C(fP,0xa973f3c3)C(fQ,0x8c8b17f3)if(_w)inc_p2_s2c_hi();}}
G0(0x80000000u)u32 A0=L|N,A1=b|a,A2=J|P,A3=d|i,A4=M|p,A5=E|A,A6=I|r,A7=F|x,A8=m|c,A9=g|l,AA=h|A1,AB=M|A3,AC=E|VI,AD=d|k,AE=f|A0,AF=A4|A7,AG=A5|A6,AH=b|L,AI=b|A2,AJ=Q|I,AK=j|AE,AL=J|u,AM=S|a,AN=F|UI,AO=x|AC,AP=n|q,AQ=A0|AB,AR=L|S,AS=Q|e,AT=M|AA,AU=N|J,AV=A|I,AW=e|VI,AX=j|P,AY=d|A6,AZ=f|AD,Aa=k|A4,Ab=y|t,Ac=u|PM,Ad=m|g,Ae=h|AI,Af=h|Ab,Ag=w|A8,Ah=q|QM,Ai=l|c,Aj=PK|AL,Ak=QK|AP,Al=UI|A3,Am=A2|AD,An=A3|AJ,Ao=A7|AY,Ap=AN|AV,Aq=AU|AZ,f0=AM|AQ|Ad|Ah,f1=AJ|Ac|Ae|Ai,f2=e|A1|AF|AR|AX,f3=Q|AG|Aq,f4=S|A1|AG|AK,f5=AF|AS|Am,f6=t|u|QL|A9|AR|AT,f7=J|PL|A8|AP|An,f8=S|A2|A8|AT|Ah,f9=A0|A9|Ac|An,fA=AF|AM|Aq,fB=AG|AH|AS|AX,fC=e|AG|AM|Am,fD=b|Q|AF|AK,fE=v|n|a|AL|Ag|Al,fF=s|q|VI|A9|AH|Af,fG=t|VI|AA|Ag|Aj,fH=L|y|A9|Ak|Al,fI=I|PN|A2|A9|AA|AC,fJ=QN|A8|AN|AQ,fK=c|QO|A0|AA|Ap,fL=g|Z|A2|AB|AO,fM=r|W|a|AO|AQ,fN=p|V|Ae|Ap,fO=f|X|UI|A1|A2|A4|A5,fP=Y|A0|AW|Ao,fQ=A5|AI|AW|Aa,fR=UI|z|AK|Ao,fS=d|K|a|Ad|Af|Aj,fT=D|w|i|AH|Ai|Ak,fU=A1|AE|AO|Aa;MP15S1(0x934d8e0e,0xe4d3e2,0x931ec168,0x96e74355,0x567b90a,0x96cee4e6,0x534f66c,0x498df761,0xddc07893,0xe3223bc,0x1d579b03,0x53808542,0xce2eb9c0,0xcc2278e5,0x97e6bf6a,0x6688d24f)
G1(0x1u)u32 A0=L|P,A1=N|J,A2=E|K,A3=F|D,A4=A|p,A5=x|r,A6=d|a,A7=b|i,A8=A0|A5,A9=A1|A4,AA=b|e,AB=b|f,AC=M|A2,AD=e|A6,AE=j|A3,AF=d|h,AG=g|A0,AH=c|A1,AI=a|A7,AJ=E|D,AK=F|K,AL=h|A6,AM=UK|A2,AN=L|s,AO=L|v,AP=A|QO,AQ=p|x,AR=d|f,AS=J|k,AT=I|A3,AU=I|A8,AV=x|Z,AW=k|AC,AX=m|QN,AY=l|PN,AZ=V|A8,Aa=Y|AK,Ab=W|A9,Ac=X|AJ,Ad=UL|A4,Ae=VK|a,Af=VK|A3,Ag=VL|A5,Ah=A0|AQ,Ai=AA|AE,Aj=AG|AP,Ak=AG|AX,Al=AH|AV,Am=AH|AY,f0=I|A2|AL|Am,f1=M|A3|A7|Ak,f2=AL|AT|Aj,f3=A7|AC|Al,f4=AC|AI|AZ,f5=AF|AT|Ab,f6=M|A9|AD|Ac,f7=AB|AU|Aa,f8=A9|AR|AW,f9=z|AU|Ai,fA=UK|A3|AI|Am,fB=VK|A2|AF|Ak,fC=AI|AM|Aj,fD=AF|Af|Al,fE=AL|AZ|Af,fF=A7|AM|Ab,fG=A9|AA|Aa|Ae,fH=UK|A8|AR|Ac,fI=VK|A9|AB|AE,fJ=e|d|k|z|A8|AM,fK=D|q|l|c|PM|UL|AI|AO,fL=J|K|s|u|m|g|QM|VL|AF,fM=j|f|A6|AJ|AO|Ag,fN=s|AA|AK|AS|Ad,fO=AD|AE|AN|Ad,fP=v|A2|AB|AS|Ag,fQ=j|J|D|v|w|VM|A4|AD,fR=k|K|y|UM|A5|AB|AN,fS=AD|AW|Ah,fT=Ae|Ah|Ai;MP14S2(0x4414e445,0x57715cfa,0x19a642bb,0x84087e39,0x8604bf1c,0xd0596bb7,0xc33cd308,0x8debcd49,0x1045f1cb,0x124930ee,0x902bcac7,0x382972b,0x907885a1,0x90026d74,0x2cae15b6,0xb8e39a44)
G1(0x2u)u32 A0=L|w,A1=J|y,A2=b|K,A3=s|D,A4=v|n,A5=d|q,A6=t|A0,A7=b|A3,A8=t|A1,A9=d|VN,AA=s|A2,AB=u|m,AC=D|A4,AD=a|A0,AE=p|v,AF=j|r,AG=j|AA,AH=f|A1,AI=k|AC,AJ=K|A4,AK=u|VO,AL=l|A5,AM=UO|A5,AN=e|a,AO=e|A1,AP=e|AE,AQ=d|a,AR=r|UN,AS=f|A6,AT=g|h,AU=v|i,AV=n|A3,AW=n|A7,AX=c|a,AY=V|A8,AZ=Y|A7,Aa=X|AJ,Ab=VQ|A2,Ac=A2|AU,Ad=A4|Ab,Ae=A8|AB,Af=A9|AV,Ag=AF|AW,f0=x|UM|A3|AF|AH|AQ,f1=A|k|VM|A0|A2|AP,f2=Z|UN|A6|AX|Ac,f3=QO|A1|AT|Af,f4=p|h|W|AD|Af,f5=AR|AY|Ac,f6=n|Y|a|AA|AH|AR,f7=D|X|A6|A9|AP,f8=UN|AO|Ag,f9=k|K|z|A9|AE|AS,fA=K|s|h|a|AM|AY,fB=b|i|W|A0|AC|AK,fC=A6|AK|AN|AZ,fD=AH|AM|Aa,fE=AG|AK|AS,fF=z|AI|AM|AO,fG=UP|AD|AL|Aa,fH=VP|AZ|Ae,fI=VP|A0|AI|AL,fJ=UP|z|AG|Ae,fK=c|A1|AB|Ad,fL=g|UQ|z|A3|A6|AL,fM=J|t|w|q|l|i|A7|AX,fN=L|d|y|AB|AJ|AT,fO=f|VN|AD|Ag,fP=q|VO|A8|AG|AN,fQ=u|l|UP|A1|AI|AQ,fR=m|g|q|AD|Ad;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR)==0u){u32 _w=0u;CP(f0,f1,0x3f87ffe)CP(f2,f3,0x10ce8827)CP(f4,f5,0x5e199666)CP(f6,f7,0xc3b7aae4)CP(f8,f9,0xc1bb6bc1)CP(fA,fB,0x4d7c2ed9)CP(fC,fD,0xd0d2125b)CP(fE,fF,0xd2ded37e)CP(fG,fH,0x9e050c1a)CP(fI,fJ,0x9c09cd3f)CP(fK,fL,0x1a7f1bd)CP(fM,fN,0x90512212)C(fO,0x6b11c16b)C(fP,0x787479d4)C(fQ,0x36a36795)C(fR,0xab0d5b17)if(_w)inc_p2_s2c_hi();}}
G1(0x4u)u32 A0=J|a,A1=b|L,A2=L|d,A3=N|x,A4=E|I,A5=A|P,A6=g|l,A7=M|F,A8=d|A0,A9=t|h,AA=m|c,AB=b|A0,AC=M|E,AD=e|r,AE=I|F,AF=u|A9,AG=n|i,AH=UI|A4,AI=b|J,AJ=p|f,AK=d|J,AL=h|A7,AM=q|AG,AN=i|A2,AO=a|A1,AP=A3|AD,AQ=Q|I,AR=Q|k,AS=M|S,AT=N|g,AU=N|AN,AV=p|A3,AW=j|S,AX=P|h,AY=P|c,AZ=r|A5,Aa=k|AH,Ab=K|A1,Ac=s|A6,Ad=y|AA,Ae=y|AF,Af=D|A8,Ag=i|QO,Ah=PK|AM,Ai=PN|AC,Aj=Z|AL,Ak=QN|AE,Al=UI|AB,Am=VI|A2,An=A1|AW,Ao=A5|AC,Ap=A8|AR,Aq=AE|AP,Ar=AI|AZ,As=AJ|Ao,f0=QL|AA|AF|AO|AQ,f1=PL|A6|AK|AM|AS,f2=q|QM|A6|AB|AQ|AX,f3=u|PM|AA|AS|AU,f4=Ap|Aq,f5=An|As,f6=Ap|As,f7=An|Aq,f8=u|w|VI|A8|AG|Ac,f9=v|q|UI|A1|A9|Ad,fA=w|QK|A6|AF|Al,fB=Ad|Ah|Am,fC=AA|AX|Ai|Al,fD=VI|A6|AU|Ak,fE=A|VI|AO|AT|Aj,fF=x|AH|AK|AY|Ag,fG=V|a|AH|AN|AV,fH=W|VI|AL|Ar,fI=X|VI|A4|A5|AB|AD,fJ=Y|UI|A2|A3|A7|AJ,fK=f|Aa|Ar,fL=e|j|z|A7|AV|Am,fM=l|c|QK|Ae|Af,fN=m|g|w|Ab|Ah,fO=m|h|AT|Af|Ai,fP=l|i|AY|Ab|Ak,fQ=K|c|a|A2|A5|Aj,fR=g|D|A3|A4|AI|Ag,fS=K|z|AK|Ac|Ae,fT=AO|AP|Aa;MP14S2(0xddf258d7,0x4e72a288,0xdddbff64,0x4e21edee,0x298ece3,0x96d56311,0x4527383e,0x56428081,0x18959ec0,0x853ba242,0x87376367,0xdcf3a4e8,0xf01ffc7,0x1c644778,0x8ef5bf27,0x2d9dc9cd)
G1(0x8u)u32 A0=b|D,A1=L|P,A2=A|r,A3=p|x,A4=d|K,A5=N|J,A6=E|A1,A7=e|A3,A8=f|a,A9=A2|A5,AA=b|K,AB=d|D,AC=F|UK,AD=i|a,AE=L|s,AF=j|A4,AG=J|v,AH=k|A0,AI=h|A4,AJ=M|F,AK=E|A9,AL=j|AA,AM=k|AB,AN=g|AD,AO=VK|A6,AP=L|v,AQ=E|VL,AR=J|s,AS=I|A6,AT=I|AK,AU=F|UL,AV=x|r,AW=f|z,AX=f|A2,AY=y|UM,AZ=m|AA,Aa=h|l,Ab=w|VM,Ac=c|Z,Ad=c|AB,Ae=Y|A0,Af=W|A3,Ag=X|A4,Ah=a|A7,Ai=A0|AD,Aj=A1|AC,Ak=A1|AJ,Al=A2|A8,Am=A3|AW,An=A7|AH,Ao=A8|AV,Ap=A9|AC,Aq=AE|AN,Ar=AF|Ah,As=AF|Al,At=AH|AX,Au=Aa|Ad,f0=AS|Af|Ai,f1=V|A9|AI|AJ,f2=A8|AT|Ag,f3=A7|Ae|Ak,f4=e|AM|AT,f5=AL|Ak|Am,f6=F|PN|VK|A5|AN|AZ,f7=QN|UK|A6|Au,f8=A|AO|Ac|Ai,f9=x|g|QO|A5|AC|AI,fA=a|AI|Af|Aj,fB=i|V|VK|A0|AK,fC=A8|Ae|Ap,fD=A7|AO|Ag,fE=e|AL|Ap,fF=AM|AO|Am,fG=q|PM|UL|AZ|Aq,fH=u|QM|VL|AG|Au,fI=AE|AQ|Ar,fJ=AG|AU|At,fK=AP|AU|As,fL=AQ|AR|An,fM=AR|Ab|As,fN=AP|AY|An,fO=AG|AY|Ar,fP=AE|Ab|At,fQ=t|w|QO|UN|A0|Aq,fR=y|n|VN|AG|AI|Ac,fS=AM|AS|Ao,fT=AL|Aj|Ao;MP14S2(0x52b35939,0xcf1d65bb,0xcd11a49e,0x9b4c7035,0x8829c88a,0xc6fed6cb,0x5b50ea49,0x595c2b6c,0xdb3ed145,0x48978ca9,0xdb6d9e23,0xdb1776f6,0x48ed647c,0x5bdb93a5,0x67bb0e34,0xf3f681c6)
G1(0x10u)u32 A0=J|y,A1=L|w,A2=s|n,A3=t|v,A4=D|A0,A5=b|u,A6=d|q,A7=K|A1,A8=b|a,A9=K|A0,AA=m|A3,AB=D|A1,AC=v|n,AD=l|A2,AE=A2|A6,AF=A3|A5,AG=p|UN,AH=d|r,AI=d|u,AJ=s|t,AK=h|c,AL=q|A8,AM=VN|A7,AN=b|AG,AO=L|y,AP=e|j,AQ=e|A4,AR=j|f,AS=J|g,AT=k|m,AU=k|z,AV=h|a,AW=w|i,AX=l|AF,AY=W|A4,AZ=X|AE,Aa=UO|A7,Ab=VP|a,Ac=VQ|AD,Ad=z|A4,Ae=A6|AA,Af=A8|AC,Ag=AD|AK,Ah=AH|AJ,Ai=AO|Ag,Aj=AS|AW,f0=V|AC|AH|AM|AV,f1=i|AJ|AN|AY,f2=Y|AG|AQ|Af,f3=f|X|AM|Ah,f4=A9|AC|AN|AR,f5=e|VN|AB|AU|Ah,f6=VO|A3|A6|AV|AY,f7=i|V|A2|A5|Aa,f8=f|Y|a|AF|Aa,f9=VO|AQ|AZ,fA=UO|AB|AF|AP,fB=f|VO|A9|AE|AU,fC=m|AB|AZ|Ab,fD=Y|UP|A9|AX,fE=UP|A7|AE|AT,fF=j|VP|AX|Ad,fG=g|A4|A5|Ac,fH=c|UQ|z|A7|Ae,fI=K|AA|AL|Aj,fJ=D|AI|Ai,fK=VI|a|A5|Ai,fL=UI|Ae|Aj,fM=p|AM|AP|Af,fN=UO|A3|A4|AL|AR,fO=A2|A9|AI|AT|Ab,fP=c|AB|AL|Ac,fQ=AA|AI|AK|Ad;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x150c8de4)CP(f2,f3,0x88a2b166)CP(f4,f5,0x8aae7043)CP(f6,f7,0x669355b)CP(f8,f9,0x9bc709d9)CP(fA,fB,0x99cbc8fc)CP(fC,fD,0xd5101798)CP(fE,fF,0xd71cd6bd)CP(fG,fH,0x4ab2ea3f)CP(fI,fJ,0xdb443990)CP(fK,fL,0x94b2dbe7)C(fM,0x2004dae9)C(fN,0x33616256)C(fO,0x7db67c17)C(fP,0xe0184095)C(fQ,0xc5e0a4a5)if(_w)inc_p2_s2c_hi();}}
G1(0x20u)u32 A0=E|I,A1=b|P,A2=N|d,A3=M|F,A4=J|x,A5=L|i,A6=L|A0,A7=A|r,A8=p|A4,A9=b|g,AA=d|c,AB=J|h,AC=D|a,AD=UI|a,AE=A3|A8,AF=A6|A7,AG=N|A9,AH=A|Z,AI=J|i,AJ=P|AA,AK=F|K,AL=x|QO,AM=m|PN,AN=g|A2,AO=l|QN,AP=c|A1,AQ=M|E,AR=e|j,AS=e|K,AT=j|f,AU=I|AB,AV=r|A0,AW=f|VI,AX=k|z,AY=K|A3,AZ=y|AA,Aa=t|u,Ab=m|n,Ac=h|A0,Ad=h|A6,Ae=w|A9,Af=q|PK,Ag=l|QK,Ah=V|A2,Ai=Y|a,Aj=W|A1,Ak=X|AE,Al=VI|A3,Am=a|AH,An=A1|AF,Ao=A2|AF,Ap=A4|AV,Aq=A5|A7,Ar=A5|AC,As=A5|AD,At=A8|Ac,Au=AB|Ab,Av=AE|AX,Aw=AG|AI,Ax=AL|Ad,Ay=AM|AQ,Az=AO|AU,D0=Aa|Ag,D1=Af|Au,f0=AZ|As|D0,f1=VI|Ae|D1,f2=AN|As|Ay,f3=F|VI|AP|Az,f4=AI|AJ|Al|Am,f5=UI|AG|Ax,f6=AD|Aj|At,f7=Ah|Al|Aq,f8=AW|Ai|Ao,f9=e|UI|A1|Ak,fA=UI|AR|Ao,fB=A1|AW|Av,fC=Ae|Ar|D0,fD=K|AZ|D1,fE=AP|Ar|Ay,fF=AK|AN|Az,fG=AY|Am|Aw,fH=D|AJ|Ax,fI=AC|Ah|At,fJ=AY|Aj|Aq,fK=AS|Ai|An,fL=f|D|A2|Ak,fM=D|AT|An,fN=A2|AS|Av,fO=L|h|VK|a|AJ|AK|AM,fP=E|D|UK|AO|Aw,fQ=E|VK|AB|AC|AH|AN,fR=UK|A5|AK|AL|AP,fS=d|P|AD|AT|Ap,fT=b|N|AC|AR|Ap;MP14S2(0xff5415,0xd30d0f3a,0xc068b785,0x8ebfa9c4,0x13119546,0x111d5463,0x4ad993ec,0x992bc8c3,0x8a4e707c,0xc4996e3d,0x593752bf,0x5b3b939a,0xd664731,0x1e03ff8e,0xbbb7fec9,0xf1913930)
G1(0x40u)u32 A0=J|K,A1=L|D,A2=a|A0,A3=A|r,A4=p|x,A5=b|v,A6=e|d,A7=s|y,A8=L|K,A9=d|f,AA=d|h,AB=J|D,AC=b|f,AD=E|A4,AE=j|AB,AF=F|UK,AG=k|A2,AH=k|A8,AI=w|n,AJ=i|A5,AK=b|e,AL=p|v,AM=P|A3,AN=r|VN,AO=s|A1,AP=t|A7,AQ=a|A1,AR=N|VK,AS=N|AF,AT=F|VL,AU=y|n,AV=t|w,AW=u|UO,AX=g|AJ,AY=v|A6,AZ=w|UM,Aa=q|VO,Ab=c|AA,Ac=V|AV,Ad=Y|A0,Ae=W|AA,Af=X|AQ,Ag=UL|AD,Ah=UN|AI,Ai=VM|A3,Aj=z|AE,Ak=a|AH,Al=A3|AT,Am=A4|AZ,An=A7|Ai,Ao=A9|AL,Ap=AD|AR,Aq=AF|AM,Ar=AN|AP,f0=b|i|V|A2|A4|AS,f1=E|VK|A1|AM|Ae,f2=A6|Af|Aq,f3=AC|Ad|Ap,f4=A9|AH|Aq,f5=AK|Aj|Ap,f6=s|m|q|PM|VL|A2|Ab,f7=u|l|QM|UL|A1|AX,f8=s|AC|AG|Ag,f9=j|A1|AY|Al,fA=e|A5|AG|Al,fB=j|A9|AO|Ag,fC=AK|Ak|An,fD=v|A9|AE|Am,fE=f|A5|Ak|Am,fF=A6|AE|An,fG=QO|UN|a|AB|AP|Ab,fH=Z|VN|A8|AI|AX,fI=W|A2|AJ|AN|AU,fJ=p|UN|AA|AO|Ac,fK=Af|Ah|Ao,fL=AK|Ad|Ar,fM=A6|AH|AL|Ah,fN=AC|Aj|Ar,fO=AJ|AQ|Aa|Ac,fP=n|A0|A7|AW|Ae,fQ=y|t|X|A2|AW|AY,fR=Y|AC|AI|AO|Aa,fS=x|r|A6|AG|AS,fT=VN|AG|AU|Ao;MP14S2(0x50d4e1cf,0xcd7add4d,0xcf761c68,0x4d14e641,0xdebdbbad,0x4d47a927,0x4d3d41f2,0xdec75378,0xcdf1a4a1,0x8326bae0,0x1e888662,0x1c844747,0x9043025f,0xded3edd,0x65dcb6c2,0xb62eeded)
G1(0x80u)u32 A0=L|d,A1=b|J,A2=s|n,A3=t|v,A4=b|L,A5=u|m,A6=g|q,A7=d|J,A8=D|w,A9=l|A0,AA=y|m,AB=h|PI,AC=c|A5,AD=i|QI,AE=a|A0,AF=N|e,AG=A|p,AH=j|K,AI=j|QI,AJ=P|f,AK=x|r,AL=k|PI,AM=k|A3,AN=K|A3,AO=u|A8,AP=q|A2,AQ=l|A6,AR=UK|a,AS=A1|AA,AT=AF|AK,AU=AG|AJ,AV=M|E,AW=M|AB,AX=N|AC,AY=I|F,AZ=I|a,Aa=y|D,Ab=t|AD,Ac=g|i,Ad=w|A4,Ae=q|AE,Af=QL|AC,Ag=QM|AD,Ah=UO|AM,Ai=UP|a,Aj=UQ|A2,Ak=A1|AL,Al=A4|AQ,Am=A6|A9,An=A7|Aa,Ao=A9|AO,Ap=AB|AR,Aq=AE|AI,Ar=AH|AP,As=AT|AY,At=AU|AV,f0=f|u|Ah|An,f1=e|VO|z|Ad|Ar,f2=D|Y|AP|AS|Ai,f3=u|w|X|VP|A9|AN,f4=VP|AS|Ar,f5=UP|z|AM|Ao,f6=c|Aj|Ao,f7=VQ|z|A6|AN|AS,f8=h|c|AA|AN|Ae,f9=l|A1|A2|AO|Ac,fA=A1|AZ|Ab|Af,fB=n|PL|AW|Am,fC=P|AZ|Ag|Al,fD=PM|A7|AW|AX,fE=Aq|As,fF=Ak|At,fG=Aq|At,fH=Ak|As,fI=n|A7|Af|Ap,fJ=PL|VK|Ab|Al,fK=P|PM|Am|Ap,fL=VK|A1|AX|Ag,fM=E|A4|AL|AR|AT,fN=F|VK|A7|AI|AU,fO=e|A8|Ae|Ah,fP=A2|A5|AH|Ad|Ai,fQ=a|AQ|Aj|An,fR=z|A3|A4|A5|A8|Ac;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR)==0u){u32 _w=0u;CP(f0,f1,0xfe1fff8)CP(f2,f3,0x433a209c)CP(f4,f5,0x4136e1b9)CP(f6,f7,0xdc98dd3b)CP(f8,f9,0x4d6e0e94)CP(fA,fB,0x1fea82a)CP(fC,fD,0x927e5275)CP(fE,fF,0x1d70f99)CP(fG,fH,0x922d1d13)CP(fI,fJ,0x95b327d8)CP(fK,fL,0x633dd87)CP(fM,fN,0x959a806b)C(fO,0xa54b5552)C(fP,0xeb9c4b13)C(fQ,0x76327791)C(fR,0x53ca93a1)if(_w)inc_p2_s2c_hi();}}
G1(0x100u)u32 A0=L|PI,A1=d|J,A2=v|QI,A3=b|s,A4=A|p,A5=x|r,A6=k|a,A7=i|A3,A8=f|A0,A9=E|UL,AA=e|s,AB=d|w,AC=J|y,AD=F|VL,AE=h|a,AF=b|e,AG=L|A2,AH=j|A1,AI=s|A8,AJ=y|t,AK=w|n,AL=PI|A1,AM=UM|AB,AN=VM|AC,AO=b|f,AP=b|A6,AQ=L|QI,AR=A|c,AS=p|VN,AT=j|z,AU=d|AI,AV=F|UL,AW=x|g,AX=r|UN,AY=m|c,AZ=g|l,Aa=v|Y,Ab=v|AE,Ac=PI|A4,Ad=PN|AZ,Ae=Z|AW,Af=QI|AH,Ag=QN|AY,Ah=QO|AR,Ai=W|A5,Aj=X|a,Ak=UM|A7,Al=A1|A2,Am=A2|AF,An=A4|AD,Ao=A5|A9,Ap=A5|AM,Aq=A6|AK,Ar=A8|AP,As=AA|AL,At=AJ|AS,f0=P|F|VK|A4|Ar,f1=N|E|e|UK|A5|Af,f2=AD|AL|Ab|Ad,f3=A7|A9|AQ|Ag,f4=d|A9|AE|AG|Ah,f5=J|PI|A7|AD|Ae,f6=a|A0|A7|AV|Ai,f7=E|h|V|VL|A4|Al,f8=f|s|QI|A1|Aj|An,f9=A0|AF|Aa|Ao,fA=k|An|As,fB=AG|AO|AT|Ao,fC=A0|AM|Ab|Ag,fD=QI|A7|AN|Ad,fE=y|VM|AE|Ae|Al,fF=w|A0|Ah|Ak,fG=V|a|AC|Ac|Ak,fH=h|VM|AB|AG|Ai,fI=AA|AQ|Aj|Ap,fJ=AN|AO|Aa|Ac,fK=k|AI|Ap,fL=A4|AN|AT|Am,fM=v|Ar|At,fN=AA|AK|AX|Af,fO=e|A0|A3|AX|Aq,fP=f|A2|AH|At,fQ=J|q|UO|Am|Aq,fR=j|u|VO|AJ|AU,fS=p|x|A6|AU|AV,fT=A|r|y|UM|A6|As;MP14S2(0x66092e1,0x46417cf7,0x5524c448,0x1bf3da09,0x865de68b,0x845127ae,0xd5c186a8,0xc6a43e17,0x88732056,0x15dd1cd4,0x17d1ddf1,0x4668db44,0xd592c9ce,0x550d63fb,0x2efb8d04,0xbd7b775b)
G1(0x200u)u32 A0=b|h,A1=d|J,A2=s|t,A3=u|m,A4=v|n,A5=q|l,A6=L|a,A7=y|A5,A8=w|A3,A9=b|QI,AA=J|a,AB=PI|A4,AC=Q|E,AD=S|F,AE=g|A0,AF=c|A0,AG=i|A1,AH=PI|A2,AI=L|d,AJ=Q|VK,AK=A|p,AL=d|A6,AM=S|UK,AN=x|r,AO=k|A9,AP=b|j,AQ=L|A7,AR=L|A8,AS=N|e,AT=j|a,AU=J|AC,AV=P|f,AW=k|AL,AX=s|i,AY=y|AA,AZ=g|A7,Aa=g|AG,Ab=v|UL,Ac=q|AB,Ad=l|AA,Ae=c|A8,Af=c|AG,Ag=QI|z,Ah=UQ|A6,Ai=VL|AC,Aj=VQ|A1,Ak=A1|AT,Al=A2|AO,Am=A9|Ah,An=AK|AS,Ao=AN|AV,f0=f|u|VO|AY|Al,f1=e|j|w|UO|AI|Ac,f2=UP|A8|AH|Ak,f3=VP|A4|AO|AQ,f4=VP|A7|AB|Ak,f5=UP|AR|Al,f6=A2|AZ|Am,f7=AB|Ae|Aj,f8=A4|Ae|Am,f9=AH|AZ|Aj,fA=AF|AH|AQ,fB=A4|A8|Aa|Ag,fC=AB|AE|AR,fD=A2|A7|Af|Ag,fE=n|PL|A3|AA|AE|AM,fF=t|c|i|QL|A5|AI|AJ,fG=N|PM|A5|A6|AF|AM,fH=P|QM|A3|AJ|Aa,fI=E|AM|AW|Ao,fJ=J|F|AJ|AP|An,fK=VK|AD|AW|An,fL=UK|AP|AU|Ao,fM=PN|AD|AF|Ab|Ad,fN=m|g|QN|AI|AX|Ai,fO=A|v|QO|A6|AE|Ai,fP=x|s|Z|UL|AD|Af,fQ=V|VL|AD|AL|AN|AX,fR=W|A0|AK|AU|Ab,fS=u|w|AE|AH|Ad,fT=m|AF|AY|Ac;MP14S2(0xc6f77171,0x1bda7dba,0x88206f30,0x86744138,0x158e53b2,0x8478801d,0x17829297,0xdf95e021,0x4c151a7e,0xdfbc4792,0x4c465518,0xc67bb0e,0x1f0203b1,0x51d51df0,0x2ed22ab7,0xbd28383d)
G1(0x400u)u32 A0=b|S,A1=J|w,A2=s|a,A3=L|d,A4=Q|v,A5=L|y,A6=A|p,A7=d|A1,A8=x|r,A9=Q|A2,AA=e|k,AB=j|A0,AC=J|y,AD=S|A3,AE=f|k,AF=t|u,AG=n|q,AH=b|A4,AI=Q|s,AJ=v|a,AK=UM|A0,AL=VM|A7,AM=A5|A8,AN=b|f,AO=E|VL,AP=p|t,AQ=e|j,AR=e|A6,AS=J|F,AT=r|n,AU=f|v,AV=k|A3,AW=y|AD,AX=m|g,AY=m|VP,AZ=h|VM,Aa=w|l,Ab=i|UM,Ac=X|A9,Ad=UL|AS,Ae=UN|AT,Af=UO|AG,Ag=UP|AG,Ah=VN|AP,Ai=VO|AF,Aj=z|A4,Ak=A1|AH,Al=A2|AE,Am=A8|AO,An=AF|AY,f0=b|AR|Ac|Ad,f1=Y|AD|AU|Am,f2=s|A0|A6|AE|Ad,f3=A3|AQ|Aj|Am,f4=h|QN|A5|AJ|AK|AX,f5=l|c|i|PN|AI|AL,f6=x|c|Z|a|AZ|Ak,f7=A|s|g|QO|AW|Ab,f8=S|W|A2|A6|A7|Ab,f9=V|AH|AM|AZ,fA=UM|AM|AN|Ac,fB=S|v|Y|AL|AR,fC=s|AA|AK|AM,fD=j|f|A6|AL|Aj,fE=w|AA|AD|AJ|Ah,fF=j|AC|AI|AN|Ae,fG=AW|Ae|Al,fH=AQ|Ah|Ak,fI=d|a|A4|AC|AE|Af,fJ=L|e|s|w|AB|Ai,fK=A7|A9|AA|Ai,fL=A5|AB|AU|Af,fM=A2|AB|AC|An,fN=A4|AV|Aa|Ag,fO=l|A1|AB|AJ|Ag,fP=y|AI|AV|An,fQ=t|q|c|UQ|A3|A9|Aa,fR=u|v|n|VQ|A0|AC|AX,fS=L|p|F|x|VL|A0|A2|AA,fT=A|r|A1|AK|Al;MP14S2(0xcc7b2172,0xce77e057,0x9fe74151,0x8c82f9ee,0xc255e7af,0x5ffbdb2d,0x5df71a08,0xc4e1cbd,0x9fb40e37,0x1f2ba402,0x8cd1b688,0x51fcba43,0xc206a8c9,0xcc5286c1,0x64dd4afd,0xf75db0a2)
G1(0x800u)u32 A0=d|a,A1=b|Q,A2=J|w,A3=L|S,A4=h|QK,A5=i|PK,A6=Q|A0,A7=A|p,A8=J|UL,A9=x|r,AA=E|A8,AB=S|c,AC=F|VL,AD=s|t,AE=y|u,AF=m|g,AG=v|n,AH=l|AD,AI=A1|A4,AJ=L|A6,AK=j|QK,AL=d|A3,AM=y|VM,AN=q|A2,AO=UM|A2,AP=A3|AC,AQ=AE|AG,AR=b|A4,AS=L|A9,AT=E|VL,AU=A|g,AV=e|PK,AW=d|A7,AX=S|A0,AY=x|Z,AZ=f|AK,Aa=m|c,Ab=g|AH,Ac=h|AL,Ad=l|PN,Ae=c|AA,Af=i|z,Ag=Y|QK,Ah=QN|AF,Ai=QO|AU,Aj=X|A1,Ak=VM|A2,Al=a|AI,Am=A0|A5,An=A1|Af,Ao=AB|AH,Ap=AB|AO,Aq=AQ|Aa,f0=UQ|AF|AJ|AQ,f1=b|VQ|AN|Ao,f2=w|q|Ab|Ac,f3=J|An|Aq,f4=Ac|Aq,f5=AN|Ab|An,f6=A5|A6|Ad|Ae,f7=AP|AR|Ah,f8=AP|Ai|Am,f9=AI|AY|Ae,fA=V|AS|AT|Al,fB=S|F|W|A5|A8|AW,fC=e|A7|AA|AX|Ag,fD=f|PK|AC|AS|Aj,fE=Q|AA|AW|AZ,fF=b|k|z|A9|AP|AV,fG=A5|AJ|AM|Ah,fH=AR|Ad|Ap,fI=AY|Am|Ap,fJ=L|AI|AM|Ai,fK=W|A7|Ak|Al,fL=y|V|UM|A5|A9|AL,fM=f|A0|A3|A9|AM|Ag,fN=A7|AO|AV|Aj,fO=J|h|A0|AE|Ao,fP=h|AF|AG|AN|AX,fQ=p|e|x|AJ|AK|AT,fR=A|r|A6|AZ|Ak;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR)==0u){u32 _w=0u;CP(f0,f1,0x5fa8944b)CP(f2,f3,0xce5e47e4)CP(f4,f5,0x5da4556e)CP(f6,f7,0x982a34fc)CP(f8,f9,0x8b4f8c43)CP(fA,fB,0xc5989202)CP(fC,fD,0x5836ae80)CP(fE,fF,0x5a3a6fa5)CP(fG,fH,0xbaacea3)CP(fI,fJ,0x18cf761c)CP(fK,fL,0x5618685d)CP(fM,fN,0xcbb654df)C(fO,0x64f4ed4e)C(fP,0xf70effc4)C(fQ,0xf090c50f)C(fR,0x63103f50)if(_w)inc_p2_s2c_hi();}}
G1(0x1000u)u32 A0=b|a,A1=Q|J,A2=t|PK,A3=n|QK,A4=d|k,A5=L|Q,A6=L|S,A7=J|S,A8=y|u,A9=w|q,AA=j|A0,AB=m|A8,AC=l|A9,AD=p|e,AE=r|f,AF=A2|AB,AG=A3|AC,AH=M|PL,AI=A|UM,AJ=d|c,AK=I|QL,AL=x|VM,AM=y|QK,AN=g|A1,AO=w|PK,AP=z|A7,AQ=b|j,AR=b|i,AS=e|u,AT=f|y,AU=t|UN,AV=g|AG,AW=h|AP,AX=w|VO,AY=n|VN,AZ=q|UO,Aa=c|A0,Ab=UP|A2,Ac=VP|A3,Ad=VQ|A6,Ae=a|A1,Af=A1|AA,Ag=A2|AT,Ah=A3|AS,Ai=A4|A5,Aj=A4|A6,Ak=A4|A7,Al=A4|Ae,Am=A5|AA,An=A5|AR,Ao=A6|AQ,Ap=A7|AA,Aq=AB|Ac,Ar=AC|Ab,As=AD|AI,At=AD|AO,Au=AE|AH,Av=AE|AM,Aw=AK|As,Ax=AL|Au,Ay=AU|Av,Az=AX|Ah,D0=AY|At,D1=AZ|Ag,f0=e|j|d|r|A5|AL|AM,f1=b|p|f|k|AI|AO|AP,f2=Am|D0,f3=Ak|Ay,f4=Am|Ay,f5=Ak|D0,f6=Ap|D1,f7=Ai|Az,f8=Ap|Az,f9=Ai|D1,fA=Al|Aq,fB=Ao|Ar,fC=Al|Ar,fD=Ao|Aq,fE=AG|Aa|Ad,fF=d|UQ|AF|AN,fG=g|A0|AF|Ad,fH=UQ|A1|AG|AJ,fI=AV|An,fJ=AF|AJ|AW,fK=c|AF|An,fL=d|AV|AW,fM=Af|Aw,fN=Aj|Ax,fO=Af|Ax,fP=Aj|Aw,fQ=n|i|Z|UN|a|A6|AJ|AK,fR=b|t|h|QO|VN|AH|AN,fS=l|i|A1|A3|A8|Aa,fT=m|i|A0|A2|A9|AN;MP14S2(0xc9ba95fa,0x9803934f,0xbf981c5,0x8b662bf0,0x189c397a,0xc5b135b1,0x564b273b,0x581f0933,0xcbe51bb9,0x5a13c816,0xc9e9da9c,0xd871323f,0x4b8b20b5,0x58bdd76c,0xf0b962bc,0x63437036)
G1(0x2000u)u32 A0=J|PL,A1=L|QL,A2=M|d,A3=I|t,A4=S|A0,A5=b|Q,A6=n|A2,A7=q|a,A8=M|h,A9=S|A1,AA=u|m,AB=A1|A5,AC=b|n,AD=b|A3,AE=Q|A1,AF=p|VN,AG=j|A6,AH=d|i,AI=r|t,AJ=k|A3,AK=u|VO,AL=A2|AI,AM=Q|A0,AN=j|AL,AO=d|VQ,AP=S|g,AQ=I|n,AR=f|a,AS=f|A9,AT=u|l,AU=g|z,AV=q|l,AW=q|UO,AX=l|A7,AY=V|A4,AZ=Y|A6,Aa=X|AD,Ab=A0|A5,Ac=A3|AO,Ad=A4|AA,Ae=A8|AC,Af=AB|AF,Ag=AB|AV,Ah=AE|AK,Ai=AJ|Ab,f0=t|W|a|A8|Af,f1=r|UN|AH|AQ|AY,f2=Y|UN|A4|AL|AR,f3=e|X|AQ|Af,f4=e|UN|AM|AN,f5=I|k|z|AC|AF|AS,f6=UO|A7|AY|Ae,f7=W|A3|AH|Ah,f8=e|a|AZ|Ah,f9=f|A4|AW|Aa,fA=AG|AK|AS,fB=e|z|AW|Ai,fC=UP|A9|AX|Aa,fD=VP|AA|AM|AZ,fE=VP|AJ|Ag,fF=UP|z|AG|Ad,fG=c|Ac|Ad,fH=M|n|UQ|AU|Ag,fI=Q|J|c|i|QL|A6|AX,fJ=L|h|PL|AA|AD|AP,fK=J|I|P|PM|QO|VN|a|AH|AP,fL=L|N|c|Z|QM|UN|A5|A8,fM=VN|AE|AN|AR,fN=e|VO|A4|A7|AG,fO=UP|a|AT|Ai,fP=m|g|A7|A9|Ac,fQ=A4|AT|AU|Ae;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x166ac92d)CP(f2,f3,0x8bc4f5af)CP(f4,f5,0x89c8348a)CP(f6,f7,0x50f7192)CP(f8,f9,0x98a14d10)CP(fA,fB,0x9aad8c35)CP(fC,fD,0xd6765351)CP(fE,fF,0xd47a9274)CP(fG,fH,0x49d4aef6)CP(fI,fJ,0xd8227d59)CP(fK,fL,0xcb3d2d33)C(fM,0x23629e20)C(fN,0x3007269f)C(fO,0x7ed038de)C(fP,0xe37e045c)C(fQ,0xc686e06c)if(_w)inc_p2_s2c_hi();}}
G1(0x4000u)u32 A0=L|N,A1=J|P,A2=M|d,A3=b|I,A4=S|A0,A5=Q|QM,A6=PM|A2,A7=u|a,A8=b|M,A9=d|I,AA=S|A1,AB=k|A3,AC=q|l,AD=A1|A5,AE=Q|f,AF=p|VN,AG=e|j,AH=r|UN,AI=h|A8,AJ=q|UO,AK=PM|z,AL=QM|A3,AM=A0|A5,AN=L|P,AO=Q|m,AP=N|J,AQ=e|A4,AR=j|f,AS=S|AP,AT=u|VO,AU=m|q,AV=c|AK,AW=i|A9,AX=PM|W,AY=V|AD,AZ=Y|a,Aa=QM|VQ,Ab=X|AL,Ac=a|AG,Ad=A1|AE,Ae=A2|AF,Af=A4|A6,Ag=A4|AI,Ah=A6|AJ,Ai=A7|AA,Aj=A9|Aa,Ak=AB|AM,f0=a|AH|AI|AY,f1=A4|AF|AW|AX,f2=QM|AQ|AZ|Ae,f3=PM|X|A3|AH|Ad,f4=AM|AR|Ae,f5=e|AA|AB|AH|AK,f6=VO|A7|AX|Ag,f7=AJ|AW|AY,f8=AZ|Ad|Ah,f9=AQ|AT|Ab,fA=AA|AG|Ah,fB=f|z|AT|Ak,fC=m|VP|Ab|Ai,fD=Q|Y|UP|A0|A6|AC,fE=u|m|UP|AB|AD,fF=j|VP|z|AC|Af,fG=g|A4|AC|Aj,fH=u|UQ|A1|A8|AO|AV,fI=g|i|A6|A7|AN|AO,fJ=h|c|AC|AL|AS,fK=E|QN|VO|A3|AS|Ac,fL=F|k|PN|UO|A2|AE|AN,fM=p|UN|A2|AD|Ac,fN=UO|A7|AR|Af,fO=VP|a|AU|Ak,fP=l|c|Ai|Aj,fQ=AU|AV|Ag;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x85ea3372)CP(f2,f3,0x18440ff0)CP(f4,f5,0x1a48ced5)CP(f6,f7,0x968f8bcd)CP(f8,f9,0xb21b74f)CP(fA,fB,0x92d766a)CP(fC,fD,0x45f6a90e)CP(fE,fF,0x47fa682b)CP(fG,fH,0xda5454a9)CP(fI,fJ,0x4ba28706)CP(fK,fL,0x589470df)C(fM,0xb0e2647f)C(fN,0xa387dcc0)C(fO,0xed50c281)C(fP,0x70fefe03)C(fQ,0x55061a33)if(_w)inc_p2_s2c_hi();}}
G1(0x8000u)u32 A0=L|S,A1=Q|J,A2=b|M,A3=N|E,A4=P|F,A5=b|I,A6=d|I,A7=N|F,A8=E|P,A9=m|QN,AA=l|PN,AB=a|A0,AC=a|A1,AD=M|d,AE=A|QO,AF=x|Z,AG=L|Q,AH=J|S,AI=g|i,AJ=g|A4,AK=c|A3,AL=UP|A7,AM=VP|A8,AN=j|A2,AO=k|A6,AP=h|z,AQ=c|i,AR=j|A5,AS=k|AD,AT=c|A4,AU=UQ|A0,AV=UQ|A1,AW=VQ|A2,AX=VQ|A5,AY=A2|AI,AZ=A2|AQ,Aa=A3|AA,Ab=A5|AI,Ac=A6|AE,Ad=A9|AD,Ae=A9|AM,Af=AA|AK,Ag=AA|AL,Ah=AE|AM,Ai=AF|AK,Aj=AF|AL,Ak=AH|AP,f0=f|PN|UO|a|A4|AH|AN,f1=e|QN|VO|A3|AG|AO,f2=AC|AS|Ag,f3=A0|AR|Ae,f4=AC|AO|Ae,f5=A0|AN|Ag,f6=A9|AB|AJ|AW,f7=A6|AV|Af,f8=AB|AX|Af,f9=AJ|AV|Ad,fA=A4|A9|AG|AZ,fB=g|A6|Aa|Ak,fC=AG|Aa|Ab,fD=AT|Ad|Ak,fE=AB|AS|Ah,fF=A1|AR|Aj,fG=AB|AO|Aj,fH=A1|AN|Ah,fI=AC|AW|Ai,fJ=AJ|AU|Ac,fK=AC|AE|AJ|AX,fL=AD|AU|Ai,fM=A3|AF|AH|AY,fN=AG|AP|AT|Ac,fO=m|PN|A7|AC|AY,fP=l|QN|A5|A8|AC|AQ,fQ=A|Z|A8|AB|AZ,fR=x|QO|A7|AB|Ab;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR)==0u){u32 _w=0u;CP(f0,f1,0xcb6e6255)CP(f2,f3,0x16436e9e)CP(f4,f5,0x85b97c14)CP(f6,f7,0x8bed521c)CP(f8,f9,0x18174096)CP(fA,fB,0x89e19339)CP(fC,fD,0x1a1b81b3)CP(fE,fF,0x526d621)CP(fG,fH,0x96dcc4ab)CP(fI,fJ,0x9888eaa3)CP(fK,fL,0xb72f829)CP(fM,fN,0x9a842b86)C(fO,0x234b3993)C(fP,0xb0b12b19)C(fQ,0x302e812c)C(fR,0xa3d493a6)if(_w)inc_p2_s2c_hi();}}
G1(0x10000u)u32 A0=M|E,A1=I|F,A2=N|A,A3=P|x,A4=b|S,A5=Q|d,A6=L|A0,A7=p|A2,A8=r|A3,A9=L|A1,AA=J|A1,AB=h|A5,AC=d|S,AD=J|A0,AE=Y|A4,AF=p|A3,AG=r|A2,AH=i|A4,AI=z|A6,AJ=b|Q,AK=e|z,AL=e|AE,AM=f|A7,AN=k|AC,AO=V|a,AP=V|A7,AQ=W|a,AR=W|A8,AS=X|A5,AT=UQ|AC,AU=VQ|AJ,f0=A|P|c|QO|AA|AH,f1=N|x|g|Z|AB|AI,f2=A7|AA|AQ|AT,f3=V|A6|A8|AU,f4=A8|AD|AO|AT,f5=W|A7|A9|AU,f6=AA|AB|AP,f7=AH|AI|AR,f8=AB|AD|AR,f9=z|A9|AH|AP,fA=A8|A9|AL,fB=z|AD|AM|AS,fC=A6|AE|AM,fD=A8|AA|AK|AS,fE=A9|AB|AF|AQ,fF=A6|AB|AG|AO,fG=f|a|AA|AE|AG,fH=a|AD|AF|AL,fI=f|AF|AI|AN,fJ=A9|AG|AK|AN;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ)==0u){u32 _w=0u;CP(f0,f1,0x97e390c)CP(f2,f3,0xd65ff4e2)CP(f4,f5,0x45a5e668)CP(f6,f7,0xd45335c7)CP(f8,f9,0x47a9274d)CP(fA,fB,0x49fd0945)CP(fC,fD,0xda071bcf)C(fE,0x7ef99f6d)C(fF,0xed038de7)C(fG,0xe357a3ef)C(fH,0x70adb165)C(fI,0xc6af47df)C(fJ,0x55555555)if(_w)inc_p2_s2c_hi();}}
g_p2_cv_s2g_lo=_gl;g_p2_cv_s2c_lo=_cl;g_p2_s2_hit=_ht;g_p2_s2_w1=_w1;}
LOCAL_NOINLINE void r47v5_s2_pb1(u32 R,u32 ws,gmask64_t gm){u32 _gl=g_p2_cv_s2g_lo,_cl=g_p2_cv_s2c_lo,_ht=0u,_w1=0u;
u32 rA=(R>>10u)&1u,rB=(R>>11u)&1u,rC=(R>>12u)&1u,rD=(R>>13u)&1u,rE=(R>>14u)&1u,rF=(R>>15u)&1u,rG=(R>>16u)&1u,rH=(R>>17u)&1u,rI=(R>>18u)&1u,rJ=(R>>19u)&1u,rK=(R>>20u)&1u,rL=(R>>21u)&1u,rM=(R>>22u)&1u,rN=(R>>23u)&1u,rO=(R>>24u)&1u,rP=(R>>25u)&1u,rQ=(R>>26u)&1u,rR=(R>>27u)&1u,rS=(R>>28u)&1u,x=(R>>29u)&1u,rU=(R>>30u)&1u;
u32 a=x^1u;
u32 d0=rA^rU,d1=rC^rO,d2=rJ^rK,d3=rR^x,d4=rB^rD,d5=rE^rI,d6=rH^rL,d7=rM^rS,d8=rF^rN,d9=rG^d0,d10=rP^d3,d11=rJ^d1,d12=rM^d4,d13=rO^rQ,d14=d2^d5,d15=rC^rQ,d16=rP^d6,d17=rU^d8,d18=d5^d9,d19=rA^d8,d20=rB^x,d21=rD^rL,d22=rE^d11,d23=rF^rS;
u32 d24=rF^d13,d25=rH^rK,d26=rK^d1,d27=rN^rU,d28=rP^d15,d29=rS^d17,d30=d0^d1,d31=d0^d7,d32=d2^d9,d33=d3^d6,d34=d4^d7,d35=d7^d18,d36=d10^d14;
u32 w0=rI^rL^d10^d11^d12^d27,w1=rQ^d26^d35,w2=d8^d12^d30^d33,w3=rB^d22^d31,w4=rO^x^d2^d12^d17,w5=d14^d21^d30;
u32 w6=rM^d19^d36,w7=rB^rG^rL^d2^d13^d29,w8=d32^d33,w9=rN^d16^d32^d34,wA=rQ^d14^d16^d20^d27,wD=rA^d6^d12^d24;
u32 wI=d4^d9^d24^d36,wK=d10^d18^d21^d23,wL=rQ^rR^d6^d22^d23,wM=d10^d26^d29,wN=rR^d28^d34,wO=d3^d13^d35;
u32 wP=rG^d7^d11^d16^d19,wQ=d0^d20^d25^d28,wV=d15^d25^d31;
u32 w0_full=((ws&1u)<<11u)|(((ws>>1u)&1u)<<12u)|(((ws>>2u)&1u)<<14u)|(((ws>>3u)&1u)<<15u)|(((ws>>4u)&1u)<<16u)|(((ws>>5u)&1u)<<17u)|(((ws>>6u)&1u)<<19u)|(((ws>>7u)&1u)<<27u)|(((ws>>8u)&1u)<<28u)|(((ws>>9u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w9<<9u)|(wA<<10u)|(wD<<13u)|(wI<<18u)|(wK<<20u)|(wL<<21u)|(wM<<22u)|(wN<<23u)|(wO<<24u)|(wP<<25u)|(wQ<<26u)|(wV<<31u);
u32 d=wA&rA,b=(wA^1u)&rA,P=wD&rD,N=(wD^1u)&rD,U=wD&(rD^1u),T=(wD^1u)&(rD^1u),v=wI&rI,z=(wI^1u)&rI,D=wI&(rI^1u),u=(wI^1u)&(rI^1u),K=wK&rK,F=(wK^1u)&rK,w=wK&(rK^1u),t=(wK^1u)&(rK^1u),Q=wL&rL,S=(wL^1u)&rL,J=wL&(rL^1u),E=(wL^1u)&(rL^1u),L=wM&rM,I=(wM^1u)&rM;
u32 q=wM&(rM^1u),r=(wM^1u)&(rM^1u),M=wN&rN,A=(wN^1u)&rN,l=wN&(rN^1u),m=(wN^1u)&(rN^1u),y=wO&rO,s=(wO^1u)&rO,n=wO&(rO^1u),p=(wO^1u)&(rO^1u),g=wP&rP,f=(wP^1u)&rP,c=wP&(rP^1u),e=(wP^1u)&(rP^1u),h=wQ&rQ,i=(wQ^1u)&rQ,j=wQ&(rQ^1u),k=(wQ^1u)&(rQ^1u);
u32 PA=d^1u,QA=b^1u,PD=P^1u,QD=N^1u,UD=U^1u,VD=T^1u,PI=v^1u,QI=z^1u,UI=D^1u,VI=u^1u,PK=K^1u,QK=F^1u,UK=w^1u,VK=t^1u,PL=Q^1u,QL=S^1u,UL=J^1u,VL=E^1u,PM=L^1u,QM=I^1u,UM=q^1u,VM=r^1u,PN=M^1u,QN=A^1u,UN=l^1u,VN=m^1u,Z=y^1u,QO=s^1u,UO=n^1u,VO=p^1u,Y=g^1u,X=f^1u;
u32 UP=c^1u,VP=e^1u,W=h^1u,V=i^1u,UQ=j^1u,VQ=k^1u;
G0(0x1u)u32 A0=Q|L,A1=S|I,A2=K|y,A3=A|s,A4=d|P,A5=b|N,A6=M|h,A7=g|A0,A8=F|A3,A9=f|A1,AA=J|e,AB=q|k,AC=c|j,AD=v|a,AE=i|A7,AF=w|p,AG=l|n,AH=E|r,AI=m|AB,AJ=A2|A6,AK=AC|AH,AL=d|N,AM=P|v,AN=L|S,AO=M|z,AP=b|a,AQ=z|A5,AR=F|k,AS=U|D,AT=T|u,AU=t|AG,AV=PA|x,AW=AA|AI,AX=d|AT,AY=K|j,AZ=Q|I,Aa=N|z,Ab=A|A2,Ac=f|AN,Ad=i|A8,Ae=U|AJ,Af=e|A1,Ag=QA|x,Ah=QA|Aa,Ai=a|A4,Aj=A4|AD,Ak=A8|AE,Al=AF|AP,Am=AK|AU,An=AM|AV,Ao=AO|AR,Ap=AS|Al,f0=l|AK|Ap,f1=n|t|AW|AX,f2=AW|Ap,f3=AX|Am,f4=PI|Ai|Am,f5=QI|A5|AF|AW,f6=P|z|j|r|AA|AP|AU,f7=v|c|E|AF|AI|AL,f8=PK|AA|AB|AG|Aj,f9=m|p|QK|AK|AQ,fA=c|p|PN|A0|AR|Aj,fB=n|QN|AQ|AY|Af,fC=QO|a|AL|Af|Ao,fD=K|b|A|Z|A0|AC|AM,fE=X|A3|A5|AD|AN|AY,fF=y|Y|A4|AZ|Ao,fG=f|W|A0|A2|AO|Ai,fH=v|g|V|A1|A5|A8,fI=v|A4|A7|AJ,fJ=x|A9|AQ|Ad,fK=AE|Ab|Ah,fL=F|s|A6|A9|An,fM=A9|AJ|Ah,fN=Ak|An,fO=T|PA|VI|Ak,fP=UI|A9|Ae|Ag,fQ=D|T|QA|Ac|Ad,fR=g|u|AV|AZ|Ae,fS=h|PA|UK|A3|A9|AT,fT=M|y|VK|AE|AS|Ag,fU=h|AD|AL|Ab|Ac;MP15S1(0x9e9e2e3c,0x756613,0xcf89487d,0x85af8f84,0x11e20076,0xc2105b59,0xd175e3e6,0x9fa2fda7,0x20cc125,0x0,0x5c8fb69d,0xc264feb2,0xd98d0dc,0x47be1725,0xd3f398d7,0xaaaaaaaa)
G0(0x2u)u32 A0=T|x,A1=g|h,A2=f|i,A3=D|t,A4=d|y,A5=v|K,A6=b|s,A7=z|F,A8=U|J,A9=w|u,AA=E|r,AB=q|n,AC=Q|A,AD=L|A1,AE=M|S,AF=I|A2,AG=l|QA,AH=m|PA,AI=p|AA,AJ=g|i,AK=h|f,AL=U|x,AM=D|w,AN=c|AI,AO=j|A3,AP=u|t,AQ=m|AB,AR=A0|A9,AS=A4|A7,AT=A5|A6,AU=A8|AG,AV=d|I,AW=d|k,AX=Q|M,AY=L|y,AZ=b|AY,Aa=S|A,Ab=s|AV,Ac=U|A4,Ad=q|A3,Ae=l|AN,Af=T|AE,Ag=T|AH,Ah=E|A0,Ai=e|AO,Aj=UD|AS,Ak=VD|x,Al=A0|Aa,Am=A6|A7,An=AB|AU,Ao=AC|AD,Ap=AC|AL,Aq=AE|AF,Ar=AH|Ad,As=AT|Ak,f0=y|T|PA|VN|A1|AA|AP,f1=s|q|QA|UN|x|A2|A8|AM,f2=UO|A8|AK|Ar,f3=VO|AA|AG|AJ|AR,f4=i|n|r|VP|A9|AU,f5=h|p|UP|Ah|Ar,f6=e|VQ|AI|AM|Ag,f7=c|UQ|x|AP|An,f8=k|a|A9|AN|Ag,f9=Ai|An,fA=Aj|Aq,fB=Ao|As,fC=U|AF|AT|AX,fD=AD|AS|Al,fE=L|AJ|Af|Am,fF=I|A4|A5|AK|Ap,fG=A2|A5|AZ|Af,fH=A1|A7|Ab|Ap,fI=A5|AD|AX|Ac,fJ=AF|Al|Am,fK=M|T|VL|A3|AJ|Ab,fL=A|UL|A9|AK|AL|AZ,fM=A|E|UM|A2|A3|Ac,fN=M|J|VM|A1|A6|AR,fO=b|A8|AQ|Ai,fP=AR|AW|Ae,fQ=b|U|j|AM|Ae,fR=J|e|A0|AP|AQ|AW,fS=Aj|Ao,fT=Aq|As,fU=c|QA|AO|AQ|Ah;MP15S1(0x1c3f8,0x13647b47,0x5db36506,0xc01d5984,0xc21198a1,0x9e74e21a,0x9f4bb670,0x9d351ea4,0xd6200526,0x400a3222,0xd54641ef,0x46c6bbb0,0xd56fe65c,0x4695f4d6,0x9faa35,0x4f4f171e)
G0(0x4u)u32 A0=d|x,A1=h|b,A2=f|i,A3=M|g,A4=L|s,A5=y|I,A6=D|J,A7=w|u,A8=l|r,A9=v|K,AA=Q|F,AB=S|A,AC=A|T,AD=q|m,AE=n|E,AF=QD|A0,AG=d|t,AH=L|y,AI=M|A2,AJ=g|A1,AK=b|U,AL=z|AA,AM=I|s,AN=f|A1,AO=i|A3,AP=U|A9,AQ=w|A6,AR=c|t,AS=j|A0,AT=K|PD,AU=g|AF,AV=h|AG,AW=S|A0,AX=s|E,AY=D|A8,AZ=J|PD,Aa=T|AL,Ab=T|AS,Ac=u|QD,Ad=p|e,Ae=p|PD,Af=k|AK,Ag=x|A1,Ah=x|A7,Ai=A2|A5,Aj=A3|A4,Ak=A8|AQ,Al=AB|AP,Am=AD|Ad,An=AE|AR,Ao=AM|AT,f0=A4|AJ|Al,f1=A0|A5|AI|Aa,f2=AC|AL|AM|AN,f3=AH|AO|AP|AW,f4=Q|A5|A9|AC|AJ,f5=z|F|U|A4|AI|AW,f6=d|Ai|Al,f7=Aa|Ag|Aj,f8=f|D|UL|A4|AC|AV,f9=VL|A5|AK|AO|Ah,fA=y|U|VM|A3|A6|AV,fB=b|UM|A2|AC|AX|Ah,fC=AY|Af|An,fD=J|A7|Ab|Am,fE=AQ|Af|Am,fF=u|A8|Ab|An,fG=b|S|VI|AI|Ao,fH=h|A|UI|AA|AH|AU,fI=d|Q|D|AO|Ao,fJ=F|x|AB|AH|AN|Ac,fK=Q|u|PD|VK|A1|Aj,fL=D|UK|AB|AF|Ai,fM=y|q|UN|A7|AN|AZ,fN=i|D|t|r|VN|AU|AX,fO=w|E|QD|UO|AJ|AY,fP=u|t|VO|A0|A2|AD|AZ,fQ=i|UP|AD|AE|AG|Ac,fR=VP|Ae|Ag|Ak,fS=b|q|l|VQ|A6|AR|Ae,fT=r|m|e|UQ|A7|AE|AF,fU=n|e|PD|AS|Ak;MP15S1(0x1a0fe5f,0x3de568b,0x48cb4d09,0xdee17a0d,0x4bad09c0,0xd82df39f,0x4b84ae73,0xd87ebcf9,0xcf63845b,0x854543a2,0x1108cc50,0xc2fa977f,0xd19f2fc0,0x9f483181,0x2e60d03,0x8db44399)
G0(0x8u)u32 A0=d|h,A1=b|i,A2=P|E,A3=N|J,A4=u|r,A5=D|q,A6=Q|f,A7=M|y,A8=g|S,A9=A|s,AA=t|A4,AB=x|A1,AC=w|A5,AD=l|A2,AE=P|F,AF=K|L,AG=g|A3,AH=b|p,AI=N|A6,AJ=I|u,AK=x|A0,AL=d|n,AM=f|A2,AN=m|A3,AO=e|AH,AP=A7|A8,AQ=A8|A9,AR=d|i,AS=P|L,AT=y|VN,AU=h|b,AV=N|VI,AW=I|UI,AX=s|UN,AY=D|r,AZ=D|UK,Aa=D|AF,Ab=w|c,Ac=w|A4,Ad=q|u,Ae=n|AK,Af=j|AA,Ag=t|A5,Ah=t|AO,Ai=m|UO,Aj=p|A1,Ak=k|a,Al=UP|AC,Am=VK|AI,An=VO|A0,Ao=VP|AA,Ap=x|AU,Aq=A0|AX,Ar=A6|AE,As=AA|AG,At=AB|AM,Au=AC|AD,Av=AE|AJ,Aw=AF|AV,Ax=AG|Ac,Ay=AI|Aa,Az=AJ|Am,D0=AL|Ab,D1=AS|AZ,D2=AW|Ar,f0=J|l|PD|Ad|Ah|Ak,f1=j|E|m|QD|AY|D0,f2=A7|AR|D2,f3=AQ|Ap|Aw,f4=A1|AP|Av,f5=A9|AK|Ay,f6=A0|AP|D1,f7=A9|AB|Az,f8=AM|Ag|Aq,f9=AB|AT|Ax,fA=l|An|As,fB=AC|Ai|At,fC=AN|Aj|Al,fD=AD|Ae|Ao,fE=VQ|AD|Ad|D0,fF=UQ|x|AN|AY|Ah,fG=e|AL|Ak|Au,fH=c|AH|AN|Af,fI=AP|AR|Aw,fJ=A9|Ap|D2,fK=A1|A7|Ay,fL=AK|AQ|Av,fM=A0|A7|Az,fN=AB|AQ|D1,fO=Aq|Ax,fP=AT|Ag|At,fQ=f|An|Au,fR=AB|Ai|As,fS=m|A2|Aj|Ao,fT=l|A3|Ae|Al,fU=x|AD|AO|Af;MP15S1(0xeacc26,0xce5cd031,0x847a17c8,0x1037983a,0xc3c5c315,0xd0a07baa,0x9e7765eb,0x3d95969,0x1d5984c,0xcc2278e5,0x8604bf1c,0x124930ee,0xc1bb6bc1,0xd2ded37e,0x9c09cd3f,0x8c8b17f3)
G0(0x10u)u32 A0=d|N,A1=P|b,A2=J|l,A3=q|u,A4=E|A1,A5=Q|g,A6=M|s,A7=y|A,A8=S|f,A9=D|r,AA=x|A7,AB=h|A0,AC=b|N,AD=w|p,AE=n|t,AF=m|A4,AG=x|A3,AH=K|I,AI=L|F,AJ=i|A8,AK=A0|A2,AL=A6|AI,AM=AA|AH,AN=d|P,AO=h|AN,AP=f|J,AQ=i|w,AR=D|q,AS=c|AD,AT=e|AE,AU=L|u,AV=y|t,AW=g|A4,AX=h|A1,AY=I|D,AZ=s|VN,Aa=i|A5,Ab=D|AM,Ac=c|AE,Ad=j|A2,Ae=j|AF,Af=u|r,Ag=u|AL,Ah=e|AD,Ai=k|a,Aj=UI|AL,Ak=UK|A6,Al=UN|A9,Am=UQ|AF,An=VI|AM,Ao=VK|AA,Ap=VQ|AK,Aq=x|AC,Ar=A0|AJ,As=A1|AJ,At=A5|AB,Au=A5|AX,Av=A8|AO,Aw=A9|AQ,Ax=AB|AG,Ay=AC|Aa,Az=AK|Ai,D0=AU|Ao,D1=AV|Al,D2=AY|Ak,f0=A9|AT|Ap,f1=AG|AS|Am,f2=Ac|Af|Az,f3=AR|Ae|Ah,f4=Aj|Ar,f5=An|Au,f6=Ag|Ay,f7=Ab|Av,f8=At|D2,f9=As|D0,fA=AB|AP|D1,fB=AG|AQ|AW|AZ,fC=g|l|t|E|UO|A3|AO,fD=m|VO|AP|Aq|Aw,fE=n|UP|AF|Aw,fF=t|p|VP|A2|Ax,fG=AS|Af|Ap,fH=x|AR|AT|Am,fI=A9|Ah|Az,fJ=A3|Ac|Ae,fK=Aj|Au,fL=An|Ar,fM=Ag|Av,fN=Ab|Ay,fO=As|D2,fP=At|D0,fQ=i|AW|D1,fR=w|AP|AZ|Ax,fS=AR|AS|Ad|Aq,fT=AC|AG|AT|Ad;MP14S2(0x1a7f1bd,0x3ab3098,0x87376367,0xcd11a49e,0x595c2b6c,0x8aae7043,0x99cbc8fc,0xd71cd6bd,0x4ab2ea3f,0x48be2b1a,0x111d5463,0x5b3b939a,0xcf761c68,0x1c844747,0x8ef5bf27,0xc5e0a4a5)
G0(0x20u)u32 A0=d|x,A1=P|E,A2=N|J,A3=b|l,A4=n|t,A5=M|y,A6=A|s,A7=w|m,A8=P|A6,A9=N|A5,AA=q|p,AB=c|A1,AC=v|h,AD=g|A8,AE=b|AC,AF=z|i,AG=f|A9,AH=q|A2,AI=r|A3,AJ=k|A4,AK=A7|AA,AL=d|r,AM=h|A0,AN=z|j,AO=t|x,AP=d|w,AQ=d|e,AR=P|J,AS=v|k,AT=L|UL,AU=g|AM,AV=b|i,AW=b|AK,AX=N|c,AY=I|VL,AZ=f|t,Aa=i|u,Ab=D|A7,Ac=w|p,Ad=w|PI,Ae=J|AD,Af=l|A0,Ag=j|PI,Ah=u|AJ,Ai=E|A0,Aj=m|AH,Ak=e|x,Al=e|AI,Am=PK|AF,An=QI|A2,Ao=QK|AE,Ap=A3|AH,Aq=AB|AL,Ar=AE|AO,As=AF|AP,At=AV|Ad,f0=UO|AZ|Aa|Ap,f1=r|VO|A1|AU|Ab,f2=h|n|VP|A2|AL|Ab,f3=UP|A1|A3|AA|AO|Aa,f4=u|UQ|A1|Ac|Al,f5=D|c|VQ|A0|A4|Aj,f6=D|j|a|AB|AI|Ac,f7=AQ|Ah|Aj,f8=g|A9|AY|At,f9=QI|A8|AM|AT|AZ,fA=f|UM|A1|A6|At,fB=t|VM|A5|AU|An,fC=AK|AQ|AR|Ag,fD=E|QI|x|AI|AJ|AX,fE=l|A4|Ag|Aq,fF=k|AW|Ak|An,fG=I|UL|AG|As,fH=L|VL|AD|Ar,fI=UM|Ae|As,fJ=E|VM|AG|Ar,fK=AB|AN|AW,fL=v|r|e|A2|AJ|Af,fM=A4|AN|AR|Al,fN=AK|AS|AX|Ai,fO=AG|AT|Ao,fP=A0|AD|AY|Am,fQ=VM|Ae|Ao,fR=UM|AG|Ai|Am,fS=m|p|QK|AS|Aq,fT=n|PK|AN|Ak|Ap,fU=q|AB|Af|Ah;MP15S1(0xfe1fff8,0x4136e1b9,0xdc98dd3b,0xde941c1e,0x845127ae,0x17d1ddf1,0x8478801d,0x17829297,0xce77e057,0x5df71a08,0xce5e47e4,0x5da4556e,0x5a3a6fa5,0xc9ba95fa,0x5a13c816,0x53ca93a1)
G0(0x40u)u32 A0=K|z,A1=d|P,A2=v|F,A3=b|N,A4=d|N,A5=l|n,A6=m|p,A7=P|b,A8=j|x,A9=v|K,AA=z|F,AB=Q|c,AC=h|A0,AD=S|e,AE=i|x,AF=q|PL,AG=r|QL,AH=Q|QM,AI=L|AB,AJ=S|PM,AK=I|AD,AL=e|A1,AM=k|A2,AN=A0|A4,AO=A3|A5,AP=A3|A8,AQ=A6|A7,AR=Q|PM,AS=y|f,AT=g|s,AU=g|m,AV=h|A9,AW=f|l,AX=i|A2,AY=n|QN,AZ=c|r,Aa=p|PN,Ab=UN|AT,Ac=UO|AU,Ad=UQ|x,Ae=VN|AS,Af=VO|AW,Ag=VQ|AA,Ah=x|AC,Ai=a|AM,Aj=A0|AL,Ak=A1|A6,Al=A1|AE,Am=A4|A5,An=A4|AE,Ao=A9|Ad,Ap=AF|AO,Aq=AI|Aa,Ar=AK|AY,f0=v|J|q|k|PK|A5|AL,f1=z|E|QK|A6|AP|AZ,f2=A3|AF|AV|Ab,f3=AA|AG|Ae|Al,f4=A7|AC|AG|Af,f5=A2|AF|Ac|An,f6=q|QL|VP|AX|Ak,f7=r|PL|UP|AO|Ah,f8=e|Ag|Ap,f9=c|AG|Ak|Ao,fA=c|Ai|Ap,fB=j|A6|AG|Aj,fC=A7|AH|AV|Ae,fD=AA|AJ|Ab|An,fE=A3|AC|AJ|Ac,fF=A2|AH|Af|Al,fG=S|QM|UP|AX|Am,fH=VP|AQ|AR|Ah,fI=QM|AB|AQ|Ag,fJ=PM|AD|Am|Ao,fK=e|AH|AQ|Ai,fL=c|j|A5|AJ|AN,fM=k|A1|A9|Ar,fN=AA|AP|Aq,fO=A1|AM|Aq,fP=A0|AP|Ar,fQ=A|k|Z|AI|AN,fR=M|QO|A2|A7|A8|AK,fS=l|p|PL|A8|AN|AZ,fT=n|m|A8|AR|Aj;MP14S2(0xc9e9da9c,0x89c8348a,0x9aad8c35,0xd47a9274,0x49d4aef6,0x4bd86fd3,0x1a48ced5,0x92d766a,0x47fa682b,0xda5454a9,0xd858958c,0x89e19339,0x1a1b81b3,0x9a842b86,0xc686e06c,0x55061a33)
G0(0x80u)u32 A0=K|L,A1=F|I,A2=P|z,A3=Q|M,A4=S|A,A5=y|A3,A6=b|N,A7=s|A4,A8=j|a,A9=N|e,AA=D|t,AB=w|u,AC=l|k,AD=n|c,AE=m|A8,AF=p|PA,AG=d|A1,AH=P|v,AI=P|J,AJ=v|A6,AK=E|AB,AL=r|QA,AM=x|A0,AN=q|AA,AO=A0|A5,AP=d|A2,AQ=g|i,AR=g|A7,AS=h|a,AT=b|A2,AU=z|A6,AV=z|A9,AW=S|k,AX=f|i,AY=q|A9,AZ=n|QA,Aa=c|r,Ab=j|AJ,Ac=p|AL,Ad=e|AE,Ae=PA|AD,Af=Y|A5,Ag=X|A7,Ah=V|AJ,Ai=x|A1,Aj=A2|AG,Ak=AA|AI,Al=AC|AF,Am=AD|AL,An=AH|AS,Ao=AK|AY,f0=M|QO|AG|AV|AW,f1=Q|b|A|c|j|Z|AH|AM,f2=A1|Ab|Af,f3=k|AM|AP|Ag,f4=A0|Ab|Ag,f5=k|x|Af|Aj,f6=W|AR|Aj,f7=f|A5|AM|Ah,f8=f|W|AO|AP,f9=AR|Ah|Ai,fA=f|A7|AG|An,fB=AO|AQ|AU,fC=d|g|AO|An,fD=A1|A7|AU|AX,fE=J|QD|AF|AN|Ad,fF=PD|AC|AK|Am,fG=AE|AZ|Ao,fH=Aa|Ak|Al,fI=AE|Ak|Am,fJ=Al|Ao,fK=AB|AI|Ac|Ad,fL=N|E|AC|AN|Ae,fM=N|m|k|a|AF|AK|Aa,fN=l|j|e|AI|AN|AZ,fO=F|q|PL|A2|AE|Ae,fP=v|K|QL|A9|AC|Ac,fQ=Q|F|l|QM|A8|AF|AV,fR=K|m|PM|QA|AD|AH|AW,fS=y|A4|AM|AT|AX,fT=s|A3|AQ|AT|Ai;MP14S2(0x97e390c,0xd45335c7,0x47a9274d,0x49fd0945,0xda071bcf,0x4bf1c860,0xd80bdaea,0x5c657abb,0x5d5a2ed1,0x5f248605,0x14319d87,0x821baa83,0x1757d94e,0x84d72311,0xc6af47df,0x55555555)
G0(0x100u)u32 A0=QA|a,A1=c|k,A2=j|e,A3=p|PA,A4=Q|L,A5=S|I,A6=n|m,A7=P|v,A8=M|A5,A9=N|z,AA=F|PA,AB=A|A4,AC=D|t,AD=w|J,AE=q|A2,AF=l|r,AG=E|A1,AH=K|y,AI=g|AB,AJ=f|A8,AK=c|j,AL=u|AD,AM=e|k,AN=A0|A9,AO=P|AC,AP=v|p,AQ=N|AL,AR=z|UD,AS=r|A6,AT=m|A3,AU=VD|A0,AV=K|QA,AW=h|s,AX=h|AH,AY=z|a,AZ=F|AN,Aa=s|i,Ab=i|AH,Ac=w|q,Ad=l|n,Ae=l|A3,Af=n|AA,Ag=t|UD,Ah=E|AO,Ai=PA|A7,Aj=A0|A1,Ak=A3|AF,Al=A6|AE,Am=A7|AA,An=AE|Ae,Ao=AF|AM,Ap=AG|AS,Aq=AG|Ak,f0=AJ|AZ|Aa,f1=AI|AX|Ai,f2=AI|AN|Ab,f3=AJ|AW|Am,f4=QD|a|AC|Aq,f5=PD|QA|AL|Al,f6=n|AF|AQ|Aj,f7=AE|AT|Ah,f8=q|A0|AM|Ad|Ah,f9=r|AK|AQ|AT,fA=P|l|u|p|A0|AG|Ac,fB=N|J|PA|A2|AC|AS,fC=a|AQ|An,fD=QA|AO|Ap,fE=P|QL|AY|Af|Ao,fF=N|q|m|PL|AK|AP|AV,fG=F|S|PM|a|A1|A9|AT,fH=Q|QM|A2|A7|AV|Ad,fI=AI|AW|AZ,fJ=AJ|Ab|Ai,fK=AJ|AN|AX,fL=AI|Aa|Am,fM=PI|AD|AU|Al,fN=QI|Ag|Aq,fO=E|PA|VD|A6|AK|AY|Ac,fP=J|QA|AP|Ag|Ao,fQ=v|QK|AU|Ap,fR=J|PK|AR|An,fS=K|QN|A5|AM|AP|AU,fT=PN|A4|AK|AR|Af,fU=K|QO|AB|AR|Aj,fV=v|Z|VD|A2|A8|AA;MP16(0x177e7efd,0x84846c77,0xc28e3294,0xc3b166fe,0xc1cfce2a,0x8adad5a8,0x1cf0e2ac,0x89bc9161,0x1a3c6b3e,0x899536d2,0x1a6f2458,0xd721cfa,0x4754db03,0xd31954f1,0xeb0fde,0x138eb761)
G0(0x200u)u32 A0=PA|a,A1=y|QA,A2=v|F,A3=K|z,A4=Q|I,A5=S|U,A6=J|c,A7=l|n,A8=j|QA,A9=E|e,AA=m|p,AB=T|k,AC=v|q,AD=L|M,AE=z|r,AF=s|PA,AG=U|w,AH=A0|AA,AI=v|K,AJ=Q|AF,AK=L|A,AL=M|A3,AM=g|A1,AN=z|F,AO=S|VD,AP=s|A0,AQ=T|A4,AR=A6|A7,AS=A7|A9,AT=M|UD,AU=g|AP,AV=h|I,AW=I|a,AX=A|f,AY=A|W,AZ=f|V,Aa=i|x,Ab=U|QK,Ac=q|t,Ad=c|A5,Ae=j|Y,Af=j|AH,Ag=T|A8,Ah=t|AC,Ai=r|PI,Aj=k|AG,Ak=k|AK,Al=PK|AE,Am=QI|Ac,An=UD|AD,Ao=a|AA,Ap=A1|A5,Aq=A1|AO,Ar=A2|A4,As=AC|Ab,At=AJ|An,Au=AT|Ar,f0=AP|Ae|Au,f1=X|A3|Ak|Aq,f2=AM|AN|AO|AW|AY,f3=AI|AZ|At,f4=A2|AV|AX|Aq,f5=g|A3|Aa|At,f6=T|A9|Af|Am,f7=QA|AR|Ai|Aj,f8=A6|Ag|Ah|Ao,f9=PA|AE|AS|Aj,fA=A6|AB|AH|Al,fB=A8|AS|As,fC=n|e|QN|A0|A4|AB|AN,fD=L|p|PN|A8|AI|Ad,fE=Z|A0|A2|Ad|Ak,fF=e|QO|A8|AL|AQ,fG=AL|AW|Ae|Ap,fH=X|A2|AB|AJ|AK,fI=AI|AQ|AU|AY,fJ=AD|AN|AZ|Ap,fK=h|A3|AF|AQ|AX,fL=A2|A5|AD|AM|Aa,fM=A6|AG|Af|Ai,fN=QA|AB|AS|Am,fO=A8|A9|AE|AG|Ao,fP=PA|AB|AR|Ah,fQ=k|A9|AH|As,fR=AR|Ag|Al,fS=h|a|AM|Au,fT=A5|AL|AU|AV;MP14S2(0x5d59a920,0xc0f795a2,0xc2fb5487,0xc4d4890,0x466b8f69,0xd226009b,0x1d45bb4,0x12b1e30b,0x5c66fd4a,0xc1c8c1c8,0xc3c400ed,0xe33e044,0x441527bd,0xd058a84f,0x6851fe2d,0x696eaa47)
G0(0x400u)u32 A0=Q|T,A1=U|PA,A2=L|S,A3=M|QA,A4=I|A0,A5=v|F,A6=K|z,A7=A|A1,A8=k|a,A9=n|c,AA=j|e,AB=v|K,AC=L|a,AD=z|F,AE=l|p,AF=A0|AC,AG=A2|A7,AH=A3|A4,AI=y|g,AJ=s|f,AK=w|q,AL=J|AA,AM=j|A3,AN=T|QA,AO=t|r,AP=E|m,AQ=A1|A8,AR=A9|AP,AS=AE|AK,AT=M|h,AU=y|f,AV=y|X,AW=g|s,AX=h|AG,AY=S|I,AZ=A|PA,Aa=s|Y,Ab=i|x,Ac=U|A2,Ad=c|QO,Ae=j|QA,Af=p|AD,Ag=k|A7,Ah=k|AS,Ai=PA|AF,Aj=PN|A4,Ak=Z|A6,Al=W|a,Am=QI|AO,An=QN|A2,Ao=V|AH,Ap=A1|AL,Aq=A4|A8,Ar=A5|AM,As=A5|AW,At=A6|AU,Au=A6|Aa,Av=A9|AB,Aw=AB|AI,Ax=AD|AJ,Ay=AG|Al,Az=AH|Ab,D0=AQ|An,D1=AT|Ai,D2=AY|Ag,D3=AZ|Aq,f0=Av|D0,f1=QA|AA|Af|Aj,f2=e|Ak|D3,f3=Ac|Ad|Ar,f4=AF|AV|Ar,f5=Au|D2,f6=Ax|Ay,f7=Ao|Aw,f8=AX|As,f9=At|Az,fA=n|m|a|Am|Ap,fB=c|E|PI|AN|Ah,fC=v|U|a|AO|AR|Ae,fD=z|J|T|e|PA|Ah,fE=z|q|PK|AQ|AR,fF=v|r|QK|AE|AL|AN,fG=e|Af|D0,fH=Ae|Aj|Av,fI=A5|Ad|D3,fJ=A3|AA|Ac|Ak,fK=AF|AM|Au,fL=A5|AV|D2,fM=Aw|Ay,fN=Ao|Ax,fO=AX|At,fP=As|Az,fQ=A8|AN|AR|Am,fR=PI|AS|Ap,fS=A5|AJ|D1,fT=A6|AI|D1;MP14S2(0x3aaf360,0x10cf4bdf,0x5e18559e,0xc3b6691c,0xc1baa839,0x4526fbc6,0xf003c3f,0x9b4db3cd,0x48bfe8e2,0x5bda505d,0x150d4e1c,0x88a3729e,0x8aafb3bb,0xd30cccc2,0x6b100293,0x20051911)
G0(0x800u)u32 A0=T|a,A1=S|U,A2=Q|QA,A3=K|M,A4=k|PA,A5=L|A,A6=F|s,A7=y|I,A8=U|p,A9=n|e,AA=K|j,AB=L|z,AC=I|A1,AD=i|A0,AE=l|c,AF=PA|A6,AG=A3|A7,AH=v|A4,AI=g|A2,AJ=h|f,AK=F|j,AL=q|m,AM=QA|a,AN=A0|A2,AO=A3|AB,AP=v|A,AQ=K|y,AR=Q|g,AS=M|AC,AT=h|U,AU=z|j,AV=F|T,AW=F|m,AX=S|f,AY=D|PA,AZ=D|AD,Aa=J|A0,Ab=l|A9,Ac=n|AE,Ad=c|p,Ae=u|k,Af=E|A8,Ag=r|AH,Ah=r|AV,Ai=e|A8,Aj=PA|AG,Ak=PM|AW,Al=QA|AU,Am=QM|AA,An=UI|A1,Ao=VI|AD,Ap=A1|AO,Aq=A5|A6,Ar=A5|AF,As=A5|AQ,At=A9|Aa,Au=AA|AL,Av=AE|Af,Aw=AF|AS,Ax=AK|AP,f0=t|m|Ag|At,f1=w|q|Al|Av,f2=PK|AL|Al|At,f3=QK|Ag|Av,f4=QN|AB|AK|AN|Ad,f5=K|PN|A9|AC|AH,f6=e|QO|AC|AM|Ax,f7=Q|c|T|Z|A4|AO,f8=s|X|a|A4|Ap,f9=T|Y|A2|A7|Ax,fA=v|f|V|AN|As,fB=g|z|W|Aw,fC=z|i|T|AI|As,fD=v|x|AJ|Aw,fE=c|PL|VI|A8|AM|Au,fF=QL|UI|A4|Ab|Ah,fG=VI|AN|Ab|Am,fH=A4|Ad|Ak|An,fI=AX|Aj|Ao,fJ=UI|AI|AT|Aq,fK=AR|Ao|Ar,fL=QA|AG|AJ|An,fM=QL|a|AY|Ai|Au,fN=PL|QA|Ac|Ae|Ah,fO=S|A0|AY|Ac|Am,fP=A2|Ae|Ai|Ak,fQ=AG|AI|AZ,fR=u|A1|AJ|Ar,fS=QA|AX|AZ|Aq,fT=u|AR|AT|Aj,fU=y|f|i|AM|Ap;MP15S1(0x992a0b3b,0xd6784c9,0xde95dfe6,0xcdf06759,0x83277918,0x1e89459a,0x1c8584bf,0x4640bf0f,0xd5c04550,0x466918bc,0xd5930a36,0xc6678f6,0x9fe682a9,0xc4fdf45,0x9fb5cdcf,0xb62f2e15)
G0(0x1000u)u32 A0=u|a,A1=U|QA,A2=M|y,A3=A|s,A4=j|PA,A5=T|QA,A6=D|w,A7=t|A4,A8=L|T,A9=g|A2,AA=h|t,AB=I|f,AC=U|J,AD=n|c,AE=E|UM,AF=p|e,AG=k|A0,AH=k|A6,AI=VL|A1,AJ=D|UK,AK=PA|A3,AL=PA|A8,AM=VM|AC,AN=A3|AI,AO=A5|AE,AP=Q|VK,AQ=L|AH,AR=M|c,AS=g|AA,AT=h|A0,AU=S|AB,AV=I|u,AW=A|e,AX=f|u,AY=i|x,AZ=i|A1,Aa=D|t,Ab=D|A7,Ac=w|V,Ad=w|AG,Ae=J|A1,Af=l|AD,Ag=T|A7,Ah=m|AF,Ai=PN|AF,Aj=Z|AW,Ak=W|a,Al=QN|AD,Am=QO|AR,An=X|A2,Ao=UL|A0,Ap=UL|AL,Aq=UM|A0,Ar=VK|AG,As=VM|AH,At=A4|AJ,Au=A6|AY,Av=A9|AP,Aw=AK|AM,Ax=Aa|Ak,f0=r|QL|A1|Ah|Ar,f1=q|T|PL|Af|At,f2=S|PM|A5|Af|Ar,f3=Q|U|QM|Ah|At,f4=AL|AT|Av,f5=A3|AJ|AU|AZ,f6=T|UK|AK|AT|AU,f7=L|D|AZ|Av,f8=I|AI|Ad|Al,f9=UL|A8|Ab|Ai,fA=UL|a|A5|AQ|Aj,fB=U|VL|A7|AV|Am,fC=I|Ag|An|Ao,fD=Y|AN|AQ,fE=AB|AN|Ax,fF=u|A9|Ac|Ap,fG=AN|AS|AV,fH=f|A2|Ap|Au,fI=AO|Ad|Ai,fJ=AM|Ab|Al,fK=a|Ae|Am|As,fL=u|AE|Ag|Aj,fM=Y|A3|A7|AC|Aq,fN=E|A5|An|As,fO=A9|AO|Ax,fP=AX|Ac|Aw,fQ=A2|AA|AO|AX,fR=g|Au|Aw,fS=M|s|A5|AA|AB|Ao,fT=y|A|AS|Ae|Aq;MP14S2(0x982bf704,0xbab0d5b,0x980250b7,0xbf8423d,0x4bd9ac2b,0x58bc1494,0x166b0ad5,0x8bc53657,0x89c9f772,0xd8595674,0xcb3ceecb,0x85ebf08a,0x1845cc08,0x1a490d2d,0x23635dd8,0xb0e3a787)
G0(0x2000u)u32 A0=w|r,A1=q|t,A2=J|l,A3=E|m,A4=U|QA,A5=T|PA,A6=n|A1,A7=p|A0,A8=u|a,A9=c|A3,AA=e|A2,AB=P|a,AC=g|E,AD=h|D,AE=f|J,AF=i|A4,AG=U|PA,AH=k|A6,AI=d|v,AJ=b|N,AK=j|A7,AL=y|t,AM=h|A5,AN=z|k,AO=s|w,AP=i|T,AQ=D|VQ,AR=D|x,AS=D|AF,AT=q|UN,AU=l|VO,AV=n|VP,AW=c|A2,AX=c|AJ,AY=j|AB,AZ=u|QA,Aa=u|UQ,Ab=u|A5,Ac=r|VN,Ad=m|UO,Ae=p|UP,Af=e|A3,Ag=k|A7,Ah=a|A5,Ai=a|AD,Aj=A0|A2,Ak=A0|AC,Al=A1|A3,Am=A1|AE,An=A4|A6,Ao=A5|AD,Ap=A7|Af,Aq=A8|AF,Ar=A8|AG,As=A8|AM,At=A9|AH,Au=AC|AL,Av=AE|AO,Aw=AG|Ai,Ax=AI|AY,Ay=AP|AZ,Az=AQ|Ah,D0=AT|Av,D1=AU|Ak,D2=AV|Aj,D3=Ac|Au,D4=Ad|Am,D5=Ae|Al,f0=As|D0,f1=AS|D3,f2=As|D3,f3=AS|D0,f4=Aw|D1,f5=Ay|D4,f6=Aw|D4,f7=Ay|D1,f8=Aq|D5,f9=Ao|D2,fA=Aq|D2,fB=Ao|D5,fC=A6|AW|Az,fD=A4|Aa|Ap,fE=Ap|Az,fF=AW|Aa|An,fG=AA|AH|Ab,fH=A4|A9|AK|AR,fI=A9|Ab|Ag,fJ=j|AA|AR|An,fK=d|J|m|e|PI|AB|AH,fL=l|E|QI|AK|AX,fM=b|z|AB|At,fN=N|AA|AI|AK,fO=n|r|PK|A9|Ax,fP=q|p|QK|AA|AJ|AN,fQ=F|S|I|p|e|QN|Ax,fR=K|Q|L|n|PN|AN|AX,fS=Ar|At,fT=AA|Ag|Ar;MP14S2(0x4bf00b98,0xd80a1912,0x5895b327,0xcb6fa1ad,0x1642ad66,0x85b8bfec,0x8bec91e4,0x1816836e,0x89e050c1,0x1a1a424b,0x51620052,0x1b44c7ab,0x8f094859,0x5cfb1376,0x234afa6b,0xb0b0e8e1)
G0(0x4000u)u32 A0=d|a,A1=D|w,A2=c|j,A3=u|t,A4=e|k,A5=b|J,A6=q|l,A7=n|A1,A8=r|m,A9=p|A3,AA=v|K,AB=Q|L,AC=M|b,AD=y|S,AE=v|F,AF=K|z,AG=z|F,AH=I|AA,AI=s|AB,AJ=E|VD,AK=A5|A9,AL=d|A8,AM=P|A,AN=g|A0,AO=N|AC,AP=I|AD,AQ=U|E,AR=l|n,AS=c|k,AT=j|e,AU=m|p,AV=a|A6,AW=A0|A2,AX=d|AD,AY=d|AE,AZ=Q|AH,Aa=M|i,Ab=g|h,Ac=b|VD,Ad=b|AU,Ae=A|AI,Af=f|AE,Ag=T|A2,Ah=r|AR,Ai=UD|A4,Aj=UD|AF,Ak=UD|AS,Al=A0|A6,Am=A4|AQ,An=A5|A7,Ao=A7|AJ,Ap=A8|AK,Aq=AI|AO,Ar=AK|AV,As=AM|AX,f0=N|A|QO|AB|AG|AW,f1=P|S|Z|A4|AC|AH,f2=s|k|Y|a|AO|AZ,f3=L|j|X|AG|As,f4=V|AF|AM|AN|AP,f5=W|Af|Aq,f6=f|i|AH|As,f7=x|AG|Ab|Aq,f8=J|UD|A3|AW|Ah,f9=q|A1|A4|AJ|Ad,fA=AT|Al|Ao,fB=Ak|Ap,fC=A6|A9|AJ|AW,fD=A8|Ai|An,fE=Ai|Ar,fF=A2|AL|Ao,fG=QL|a|AF|AT|Ac|Ah,fH=q|PL|AU|AY|Ak,fI=S|PM|a|A2|Ad|Aj,fJ=Q|QM|VD|A4|AR|AY,fK=i|AN|Ae|Aj,fL=h|VD|AC|AP|Af,fM=f|UD|A0|AG|AP|Aa,fN=AA|Ab|Ac|Ae,fO=T|AT|Ar,fP=A7|AL|AQ|AS,fQ=AV|Ag|An,fR=A9|AL|Am,fS=A7|Al|Am,fT=Ag|Ap,fU=y|N|AN|AZ|Aa;MP15S1(0x4f9eabc9,0x149b588,0x9ce7890a,0x9eeb482f,0x9fa17a56,0x9ddfd282,0xd6cac900,0x40e0fe04,0xd5ac8dc9,0x462c7796,0xd5852a7a,0x467f38f0,0x9ce086e8,0xd7f59d6a,0x41dfaa6e,0x3441e285)
G0(0x8000u)u32 A0=v|F,A1=K|z,A2=T|a,A3=d|U,A4=b|U,A5=Q|I,A6=L|S,A7=l|e,A8=c|m,A9=d|A2,AA=b|A2,AB=n|j,AC=n|k,AD=j|p,AE=p|k,AF=M|s,AG=y|A,AH=g|A6,AI=h|A3,AJ=f|A5,AK=i|AA,AL=l|c,AM=m|e,AN=d|T,AO=v|K,AP=Q|PM,AQ=b|T,AR=z|F,AS=S|QM,AT=D|w,AU=q|QL,AV=u|t,AW=E|A4,AX=r|PL,AY=a|A0,AZ=M|y,Aa=g|A,Ab=h|AN,Ac=s|A5,Ad=f|A6,Ae=i|A4,Af=J|r,Ag=q|A8,Ah=A0|A9,Ai=A0|AC,Aj=A1|A3,Ak=A1|A4,Al=A1|AE,Am=A1|AJ,An=A3|AB,Ao=A9|Af,Ap=AB|AV,Aq=AC|Ak,Ar=AD|AM,As=AD|Ah,At=AE|AT,Au=AF|AH,Av=AG|AH,Aw=AJ|AO,Ax=AQ|AX,Ay=AW|Ap,Az=AY|An,D0=AZ|Ad,D1=Aa|Ac,f0=A7|AX|As,f1=A8|AU|Aq,f2=A8|AP|Az,f3=A7|AQ|AS|Al,f4=AY|Ae|Av,f5=AF|Ab|Am,f6=a|AF|Ae|Aw,f7=AR|Ab|Av,f8=r|a|A7|Ay,f9=J|AN|Ag|At,fA=AC|AL|AV|Ao,fB=q|AT|AW|Ar,fC=a|AD|AL|AU|Aj,fD=AM|Ai|Ax,fE=A1|A9|AB|AM|AS,fF=A0|A4|AE|AL|AP,fG=AG|AK|Am,fH=A0|AI|Au,fI=AK|AR|Au,fJ=AG|AI|Aw,fK=A7|Ao|At,fL=Ag|Ay,fM=A7|AU|Az,fN=A8|Al|Ax,fO=A8|AS|As,fP=A7|AP|Aq,fQ=A0|AK|D1,fR=A1|AI|D0,fS=AK|AO|D0,fT=AI|AR|D1,fU=q|PL|AA|AL|Ai,fV=r|QL|Aj|Ar;MP16(0xd493d9a3,0x471323fc,0xd4ba7e10,0x47406c9a,0xd58b35be,0x43a102ba,0xd6ed7177,0x456d8b28,0xd6c4d6c4,0x453ec44e,0x8b41938,0x9df86af5,0xe7890aa,0x9dd1cd46,0xe2bdfcc,0xbd25df1)
G0(0x10000u)u32 A0=U|a,A1=d|S,A2=Q|b,A3=L|F,A4=I|T,A5=K|M,A6=y|A,A7=j|T,A8=k|A0,A9=d|c,AA=K|A1,AB=b|S,AC=s|f,AD=p|e,AE=k|A5,AF=UI|A3,AG=F|A4,AH=A|AB,AI=s|U,AJ=n|c,AK=A4|A6,AL=d|A0,AM=v|h,AN=K|A2,AO=Q|A9,AP=L|y,AQ=L|PN,AR=M|g,AS=g|A5,AT=h|AF,AU=b|J,AV=z|i,AW=I|A1,AX=f|AK,AY=U|j,AZ=D|AE,Aa=q|l,Ab=n|r,Ac=j|QN,Ad=u|e,Ae=E|m,Af=PK|A7,Ag=Z|a,Ah=Y|A2,Ai=W|A0,Aj=QK|A8,Ak=QO|AY,Al=UI|AJ,Am=VI|AD,An=VI|AE,Ao=a|A6,Ap=A3|Ai,Aq=A4|Ag,Ar=A7|Ao,As=A8|AQ,At=AC|AH,Au=AG|Ac,Av=AP|AS,Aw=Aa|Aj,Ax=Ab|Af,f0=v|F|m|QM|A2|A8|AD,f1=z|l|PM|A7|AA|AJ,f2=F|A|A0|AC|AM|AW,f3=T|A2|AV|Av,f4=Q|AL|AM|Av,f5=AG|AV|At,f6=w|J|l|j|r|AL|Am,f7=b|q|T|t|k|Ae|Al,f8=UI|AD|AU|Aw,f9=VI|A9|Ae|Ax,fA=AN|Al|As,fB=A1|Am|Au,fC=e|AB|An|Aq,fD=A|AF|AO|Ak,fE=X|A1|AF|Ar,fF=I|AI|Ah|An,fG=M|VI|A2|AC|Ap,fH=g|V|UI|AA|AK,fI=A2|AI|AR|AT,fJ=i|VI|x|AA|AX,fK=u|E|p|A9|Aw,fL=D|m|e|AU|Ax,fM=n|AA|Ad|As,fN=D|c|p|A2|Au,fO=AO|AZ|Aq,fP=A3|AH|Ad|Ak,fQ=u|A3|Ah|Ar,fR=X|AI|AW|AZ,fS=s|D|A1|AR|Ap,fT=u|V|AN|AX,fU=T|a|AT|At;MP15S1(0x9852a7ae,0xbfbfa42,0x9801e8c8,0xd4b8e9c5,0x40f56637,0x93073d18,0x806285a7,0xceb59be6,0x531ba764,0x51176641,0xad3a1ce,0xd921fae1,0xca44425e,0x84935c1f,0x193d609d,0xfbbdcceb)
G0(0x20000u)u32 A0=d|D,A1=b|u,A2=T|a,A3=M|s,A4=y|A,A5=S|U,A6=d|u,A7=Q|L,A8=g|I,A9=b|D,AA=f|A4,AB=U|t,AC=h|A1,AD=i|A0,AE=w|J,AF=j|A1,AG=k|A0,AH=A3|A5,AI=g|T,AJ=h|A6,AK=I|UK,AL=s|A2,AM=i|A9,AN=E|AB,AO=VK|A7,AP=Q|A4,AQ=L|w,AR=L|AH,AS=y|UN,AT=F|AJ,AU=A|AL,AV=q|AE,AW=n|j,AX=c|p,AY=c|Z,AZ=T|AA,Aa=r|VN,Ab=e|QO,Ac=e|A9,Ad=k|A6,Ae=W|A0,Af=V|a,Ag=UK|A8,Ah=UL|AA,Ai=VL|A2,Aj=VM|A3,Ak=a|AD,Al=A1|Af,Am=A2|AF,An=A3|A8,Ao=AE|Aj,Ap=AG|AK,Aq=AG|Aa,Ar=AQ|Ah,As=AW|Ac,At=AX|Ad,f0=f|AR|AT,f1=K|T|x|A8|AM|AP,f2=I|PN|VK|a|A5|As,f3=T|QN|UK|A7|At,f4=M|AO|AY|Am,f5=A|A5|Ab|Ap,f6=Y|A2|AP|Ap,f7=X|VK|AF|AR,f8=AH|Ag|Al,f9=AO|AZ|Ae,fA=f|AH|AK|AM,fB=x|A4|AI|AJ|AO,fC=w|m|PM|Ai|As,fD=l|QM|UL|AB|At,fE=A2|AD|Ar,fF=VL|AB|AC|An,fG=t|AD|Ai|An,fH=U|AC|Ar,fI=g|U|Ak|Ao,fJ=t|E|UM|AC|AZ,fK=UM|AA|AN|Ak,fL=AC|AI|Ao,fM=UN|AV|Ab|Am,fN=AN|AY|Aq,fO=J|t|X|AL|Aq,fP=U|w|q|E|Y|AF|AS,fQ=f|r|AN|AS|Al,fR=s|VN|AI|AV|Ae,fS=g|A7|AT|AU,fT=Q|AM|AU|Ag;MP14S2(0x1b31a1b8,0x4d6c7513,0x5e09cdac,0x10ded3ed,0x8d70ef6f,0x8f7c2e4a,0xd1ed463,0x9eb7898f,0xd4d9b05,0xd3773d0,0x9ecd615a,0x8dfb9683,0xc32c88c2,0x5e82b440,0xb19b0b12,0x25d684e0)
G0(0x40000u)u32 A0=w|r,A1=q|t,A2=U|E,A3=d|m,A4=b|l,A5=J|T,A6=u|A1,A7=D|n,A8=u|A0,A9=p|A4,AA=a|A3,AB=b|a,AC=k|AA,AD=A2|A6,AE=d|l,AF=g|D,AG=h|A0,AH=f|A5,AI=J|VD,AJ=c|A7,AK=t|r,AL=E|UD,AM=m|AB,AN=UO|A4,AO=y|i,AP=i|AD,AQ=D|j,AR=w|q,AS=c|p,AT=j|e,AU=e|AC,AV=k|AE,AW=W|A8,AX=V|A1,AY=UQ|A8,AZ=VN|AH,Aa=VO|A2,Ab=x|A3,Ac=A0|AI,Ad=A2|A9,Ae=A5|AN,Af=A6|AL,Ag=A7|AG,Ah=AK|AO,f0=b|UN|A2|AF|Ah,f1=d|h|s|u|x|AR|AZ,f2=Y|VO|AC|AD,f3=X|A0|AQ|Ae,f4=a|AF|AX|Ae,f5=f|A3|AW|Aa,f6=i|A6|AH|AN,f7=AF|AG|Aa|Ab,f8=n|UP|A5|AA|AW,f9=D|VP|AX|Ad,fA=VP|A3|A5|Ag,fB=UP|x|A9|AP,fC=e|AY|Ad,fD=VQ|A1|A5|AJ|Ab,fE=U|J|A1|A7|AM|AT,fF=T|E|A8|AS|AV,fG=n|AU|Af,fH=c|A9|AQ|Ac,fI=AC|AJ|Ac,fJ=A9|AT|Af,fK=u|p|AI|AK|AU,fL=j|A4|AJ|AL|AR,fM=D|AB|AZ|Ah,fN=g|UO|AM|AP,fO=UP|a|A2|AE|Ag,fP=A5|AM|AS|AY,fQ=n|c|x|AD|AV;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x5c8e7565)CP(f2,f3,0xd049307d)CP(f4,f5,0x4de70cff)CP(f6,f7,0x4febcdda)CP(f8,f9,0x33012be)CP(fA,fB,0x13cd39b)CP(fC,fD,0x9c92ef19)CP(fE,fF,0xd643cb6)CP(fG,fH,0x14a3279)CP(fI,fJ,0x3349aad)CP(fK,fL,0x4821812f)C(fM,0xf624dfcf)C(fN,0xe5416770)C(fO,0xab967931)C(fP,0x363845b3)C(fQ,0x13c0a183)if(_w)inc_p2_s2c_hi();}}
G0(0x80000u)u32 A0=m|a,A1=v|F,A2=K|z,A3=l|e,A4=d|n,A5=b|c,A6=D|w,A7=j|p,A8=u|t,A9=p|k,AA=U|J,AB=T|E,AC=r|A0,AD=Q|y,AE=L|g,AF=M|I,AG=h|a,AH=b|U,AI=S|s,AJ=A|AE,AK=f|AF,AL=q|A0,AM=j|A4,AN=d|T,AO=d|UD,AP=Q|A2,AQ=S|A1,AR=q|A3,AS=n|k,AT=r|A3,AU=k|A4,AV=PL|A2,AW=QL|A1,AX=A5|A8,AY=A6|AA,AZ=d|A7,Aa=v|K,Ab=b|i,Ac=b|A9,Ad=z|F,Ae=i|AN,Af=q|l,Ag=n|j,Ah=c|PM,Ai=T|A5,Aj=m|A7,Ak=e|AB,Al=QM|a,Am=VD|Ab,An=A1|AD,Ao=A2|AI,Ap=A3|Al,Aq=A9|AC,Ar=AD|Ad,As=AG|AH,At=AG|AO,Au=AI|Aa,Av=AL|AS,Aw=AM|AY,f0=E|UD|A7|AC|AX,f1=J|VD|A6|AR|AU,f2=VD|A5|AV|Av,f3=A7|AO|AT|AW,f4=UD|AP|Ac|Ap,f5=m|VD|AM|AQ|Ah,f6=AK|Ao|At,f7=AJ|Am|An,f8=AJ|Ar|At,f9=AK|Am|Au,fA=AB|AX|Aq,fB=AR|Aw,fC=b|A6|AC|AS|Ak,fD=c|A8|AA|AZ|Af,fE=c|AC|Aw,fF=A8|AB|AR|Ac,fG=c|A9|AL|AN|AW,fH=AH|AT|AV|Ag,fI=U|AQ|AU|Ap,fJ=PM|AP|Ai|Aj,fK=AK|An|As,fL=AJ|Ae|Ao,fM=AJ|As|Au,fN=AK|Ae|Ar,fO=AA|AX|Av,fP=A6|AB|AT|AZ,fQ=A8|AL|AM|Ak,fR=l|r|A5|A9|AY,fS=d|U|e|AV|Aq,fT=AW|Af|Ag|Ai,fU=l|T|a|AP|AU|Ah,fV=e|QM|AH|AQ|Aj;MP16(0xde0bb62b,0x4b47c5e6,0xd8c73fb9,0x4b6e6255,0xd89470df,0x20bcec7,0x491ed545,0xdf34e241,0x4a78918c,0xd9f86bd3,0x4a51363f,0xd9ab24b5,0x4b607d91,0xdd4a4a95,0x48063958,0xdb86c307)
G0(0x100000u)u32 A0=d|U,A1=b|T,A2=v|a,A3=K|z,A4=Q|F,A5=d|T,A6=L|M,A7=h|A1,A8=b|U,A9=I|A,AA=i|A0,AB=n|e,AC=c|p,AD=j|A8,AE=k|A5,AF=K|S,AG=y|g,AH=F|S,AI=s|f,AJ=j|A1,AK=k|A0,AL=L|VI,AM=S|A3,AN=I|UI,AO=J|l,AP=q|AC,AQ=E|m,AR=r|AB,AS=a|AQ,AT=A4|AE,AU=A6|A7,AV=A6|AA,AW=A7|A9,AX=A9|AA,AY=K|Q,AZ=Q|A3,Aa=M|AN,Ab=y|f,Ac=g|s,Ad=z|A4,Ae=F|m,Af=A|AL,Ag=w|AP,Ah=l|p,Ai=n|c,Aj=t|AO,Ak=m|QM,Al=e|Ah,Am=PL|AK,An=PM|A2,Ao=QL|AJ,Ap=A2|Ae,Aq=AB|AE,Ar=AC|AD,As=AD|AF,At=AH|AI,Au=AR|Aj,Av=AS|Ag,f0=a|AG|AM|AU,f1=v|A4|AI|AX,f2=a|AI|AW|Ad,f3=v|AF|AG|AV,f4=D|j|A5|Av,f5=u|k|A8|Au,f6=r|Ai|Am|Ap,f7=q|A3|Al|Ao,f8=AT|Al|An,f9=AD|AM|Ai|Ak,fA=A2|AU|At,fB=AG|AX|AZ,fC=A2|AG|AW|AY,fD=z|AV|At,fE=AR|Ao|Ap,fF=l|A3|AP|Am,fG=l|AH|An|Ar,fH=AZ|Ak|Aq,fI=A2|A4|AV|Ac,fJ=AM|AW|Ab,fK=A2|AF|AX|Ab,fL=AU|Ac|Ad,fM=VI|AK|Av,fN=UI|AJ|Au,fO=r|QK|UI|AS|Ar,fP=q|PK|VI|AO|Aq,fQ=QN|a|AB|AN|As,fR=PN|AC|AL|AT,fS=c|Z|a|AJ|AY|Af,fT=e|QO|AH|AK|Aa,fU=y|Y|a|AT|Aa,fV=s|X|Af|As;MP16(0x482f9eeb,0xdbd58c61,0x965f5117,0x31322da,0x9093d885,0x33a8569,0x90c097e3,0x953915de,0x6b9ef81,0x9510b26d,0x6eaa0e7,0x4a53a1ea,0xde1e2e18,0xdec7537,0x1e89cd88,0x505ed3c9)
G0(0x200000u)u32 A0=S|T,A1=Q|U,A2=L|D,A3=I|u,A4=M|y,A5=A|s,A6=d|j,A7=b|k,A8=a|A0,A9=A1|A5,AA=d|f,AB=K|A4,AC=g|b,AD=b|f,AE=F|I,AF=F|A3,AG=c|A1,AH=UK|A2,AI=d|g,AJ=K|A6,AK=Q|T,AL=L|W,AM=M|s,AN=p|e,AO=VK|A3,AP=a|AE,AQ=M|QO,AR=h|x,AS=h|AH,AT=S|U,AU=A|e,AV=i|UI,AW=i|AA,AX=D|V,AY=n|QN,AZ=u|a,Aa=PN|A0,Ab=Z|A8,Ac=Y|A9,Ad=X|A4,Ae=a|AG,Af=A0|A4,Ag=A0|AB,Ah=A2|A7,Ai=A2|AJ,Aj=A5|AT,Ak=A6|AH,Al=A6|AN,Am=A7|AF,An=A7|AO,Ao=A8|AM,Ap=A8|Ad,Aq=AB|AK,Ar=AC|AP,As=AG|AQ,At=AU|Ab,Au=AY|Ae,f0=V|VI|Aj|Ar,f1=UI|AA|AL|Aq,f2=AD|AE|AV|Aj,f3=L|VI|AI|AR|Aq,f4=U|J|r|m|QK|AZ|Al,f5=D|q|l|n|c|T|E|PK|A7,f6=A3|AJ|Au,f7=F|AN|Aa|Ah,f8=Ai|At,f9=Am|As,fA=Am|Ap,fB=Ac|Ai,fC=A9|AA|AP|AX,fD=u|AC|AL|Ag,fE=i|A9|AF|AI,fF=A2|AD|AR|Ag,fG=VK|Ah|Au,fH=UK|A3|Aa|Al,fI=An|At,fJ=Ak|As,fK=Ak|Ap,fL=Ac|An,fM=UK|A9|AD|AL|AZ,fN=I|VK|AI|AX|Af,fO=A9|AC|AS,fP=x|AO|AW|Af,fQ=AK|AM|AV|Ar,fR=AF|AW|Ao,fS=AD|AS|Ao;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0xcdf0ef4b)CP(f2,f3,0xcffc2e6e)CP(f4,f5,0x9438e9e1)CP(f6,f7,0x47cab2ce)CP(f8,f9,0x54af0a71)CP(fA,fB,0x1a781430)CP(fC,fD,0x87d628b2)CP(fE,fF,0x85dae997)CP(fG,fH,0xd3873d3c)CP(fI,fJ,0xc0e28583)CP(fK,fL,0x8e359bc2)CP(fM,fN,0x139ba740)CP(fO,fP,0x11976665)C(fQ,0x655684c4)C(fR,0x2f70433d)C(fS,0xbb3dcccf)if(_w)inc_p2_s2c_hi();}}
G0(0x400000u)u32 A0=U|J,A1=T|E,A2=d|D,A3=b|u,A4=t|a,A5=y|g,A6=b|D,A7=w|a,A8=q|A0,A9=d|u,AA=s|f,AB=r|A1,AC=M|A5,AD=h|A2,AE=A|AA,AF=i|w,AG=q|A1,AH=r|A0,AI=l|VO,AJ=n|A7,AK=t|m,AL=UN|A2,AM=VN|A3,AN=L|UL,AO=g|A9,AP=h|f,AQ=I|VL,AR=i|t,AS=U|A3,AT=w|k,AU=w|V,AV=l|AJ,AW=c|k,AX=j|e,AY=j|A4,AZ=T|AC,Aa=t|A8,Ab=m|UO,Ac=p|AK,Ad=Y|AG,Ae=W|A4,Af=X|AH,Ag=UM|AE,Ah=UO|A3,Ai=x|AF,Aj=A2|A8,Ak=A4|AD,Al=A6|Ab,Am=A7|AD,An=AE|AN,f0=T|QM|UL|A6|AV|AW,f1=U|PM|VL|A9|AX|Ac,f2=AQ|AZ|Am,f3=AR|AS|An,f4=T|Ak|An,f5=AC|AF|AQ|AS,f6=U|E|Ag|Am,f7=J|VM|A3|AR|AZ,f8=VM|A0|AC|Ak,f9=A1|A3|AF|Ag,fA=QO|A7|AB|AM|AW,fB=Z|AL|AX|Aa,fC=s|AL|AY|Ad,fD=y|AM|AT|Af,fE=A5|A8|AM|Ae,fF=AA|AB|AL|AU,fG=y|VN|A6|AP|Aa,fH=s|UN|AB|AO|Ai,fI=A9|AI|AY|Af,fJ=AT|Ad|Al,fK=f|AB|Ae|Al,fL=A8|AI|AO|AU,fM=g|h|AB|AK|Ah,fN=f|AI|Ai|Aj,fO=V|VP|A9|AG|AV,fP=W|UP|A6|AH|Ac,fQ=h|UN|A4|A5|A6|AG,fR=l|A4|AH|AP|Ah,fS=i|m|VP|AJ|Aj;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x93f59c4c)CP(f2,f3,0x5cc1a0)CP(f4,f5,0x93a6d32a)CP(f6,f7,0x93dc3bff)CP(f8,f9,0x262975)CP(fA,fB,0x1310deac)CP(fC,fD,0x5dc7c0ed)CP(fE,fF,0xc069fc6f)CP(fG,fH,0xc2653d4a)CP(fI,fJ,0x4ea27852)CP(fK,fL,0xd30c44d0)CP(fM,fN,0xd10085f5)CP(fO,fP,0x9ddb5a91)C(fQ,0x68cf97e0)C(fR,0x7baa2f5f)C(fS,0x357d311e)if(_w)inc_p2_s2c_hi();}}
G0(0x800000u)u32 A0=b|a,A1=d|j,A2=J|m,A3=l|E,A4=Q|QD,A5=q|p,A6=n|r,A7=L|z,A8=S|PD,A9=e|A3,AA=v|I,AB=F|A7,AC=A|A4,AD=w|PD,AE=c|k,AF=u|A2,AG=t|QD,AH=K|AA,AI=M|s,AJ=y|AC,AK=U|t,AL=w|T,AM=q|n,AN=c|A1,AO=r|p,AP=e|k,AQ=e|A1,AR=A0|A5,AS=A8|AI,AT=A9|AR,AU=d|i,AV=d|A6,AW=v|A6,AX=h|b,AY=z|AG,AZ=f|A0,Aa=D|A3,Ab=J|l,Ac=E|m,Ad=PI|AG,Ae=QI|AD,Af=x|AF,Ag=a|A1,Ah=A0|AE,Ai=A2|AE,Aj=A5|AF,Ak=A6|AK,Al=AP|Ac,f0=UP|AL|AM|AU|Aa,f1=VP|AK|AO|AX|Af,f2=b|U|w|c|VQ|Aj,f3=D|T|t|UQ|x|A9|AV,f4=Aa|Ah|Ak,f5=AL|AQ|Aj,f6=c|j|A0|AO|Ab|Ae,f7=d|AM|Ad|Al,f8=v|A9|AD|AO|Ag,f9=b|AM|AY|Ai,fA=z|k|PD|QK|AT,fB=PK|QD|A2|AN|AW,fC=K|n|PN|A7|A8|Ah,fD=F|p|QN|A4|AA|AQ,fE=M|Z|A0|A4|AH|AP,fF=A|QO|A8|AB|AN,fG=X|AB|AJ|Ag,fH=b|k|Y|AH|AS,fI=v|L|F|W|AS|AZ,fJ=d|K|g|z|I|V|AJ,fK=g|AB|AS|AX,fL=f|x|AH|AJ|AU,fM=j|AT|Ad,fN=AV|Ae|Ai,fO=a|A5|AN|AY|Ab,fP=b|AD|AW|Al,fQ=u|VQ|AL|AT,fR=AQ|Af|Ak,fS=h|s|AB|AC|AZ;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x9fd79bb4)CP(f2,f3,0x279a736)CP(f4,f5,0x938f7499)CP(f6,f7,0xceb61c17)CP(f8,f9,0x8490dbee)CP(fA,fB,0x10dd541c)CP(fC,fD,0xc32f0f33)CP(fE,fF,0xd04ab78c)CP(fG,fH,0x9e9da9cd)CP(fI,fJ,0x333954f)CP(fK,fL,0x13f546a)CP(fM,fN,0xccc8b4c3)CP(fO,fP,0x86ee733a)C(fQ,0xa8d30d9c)C(fR,0x8d2be9ac)C(fS,0xab95fec0)if(_w)inc_p2_s2c_hi();}}
G0(0x1000000u)u32 A0=S|PD,A1=b|QD,A2=d|j,A3=Q|I,A4=L|A0,A5=v|K,A6=z|F,A7=a|A1,A8=n|e,A9=c|p,AA=d|A,AB=v|F,AC=K|z,AD=M|k,AE=M|A3,AF=b|a,AG=I|A,AH=r|k,AI=m|PD,AJ=A0|AG,AK=A4|AA,AL=y|f,AM=g|s,AN=J|l,AO=q|E,AP=QD|A2,AQ=v|PK,AR=Q|L,AS=y|g,AT=y|Y,AU=h|A1,AV=h|AF,AW=z|QK,AX=A|A3,AY=s|f,AZ=s|X,Aa=i|x,Ab=c|Z,Ac=t|AH,Ad=e|QO,Ae=k|PN,Af=W|A7,Ag=QN|A2,Ah=V|AK,Ai=a|A2,Aj=A1|AD,Ak=A2|AI,Al=A3|A7,Am=A4|AD,An=A4|Ag,Ao=A5|AJ,Ap=A5|AY,Aq=A5|Ad,Ar=A6|AJ,As=A6|AS,At=A6|Ab,Au=A7|AH,Av=A8|AB,Aw=A8|AN,Ax=A9|AC,Ay=A9|AQ,Az=AB|AL,D0=AC|AM,D1=AE|AU,D2=AE|Af,D3=AF|Am,D4=AI|Ac,D5=AK|Aa,D6=AO|Ak,D7=AP|AX,D8=AR|Aj,D9=Ae|Al,f0=AN|Au|Ay,f1=A8|AW|D6,f2=Av|D9,f3=An|Ax,f4=At|D3,f5=Aq|D7,f6=AT|Ai|Ao,f7=A6|AZ|D8,f8=D0|D2,f9=Ah|Az,fA=Ap|D1,fB=As|D5,fC=w|l|n|c|j|QI|A7|AO,fD=d|J|p|e|PI|D4,fE=v|w|q|a|AP|Aw,fF=b|z|E|A9|D4,fG=AW|Au|Aw,fH=Ay|D6,fI=Ax|D9,fJ=An|Av,fK=Aq|D3,fL=At|D7,fM=AZ|Ai|Ar,fN=A5|AT|D8,fO=Az|D2,fP=Ah|D0,fQ=As|D1,fR=Ap|D5,fS=AM|AV|Ao,fT=AL|AV|Ar;MP14S2(0x12a3fcc8,0xc151a7e7,0xd2341f58,0x9ce30119,0x14d3d9b,0x341fcbe,0x87ddaf41,0xcdfb68b8,0x59b6e74a,0x8a44bc65,0x992104da,0xd7f61a9b,0x4a582619,0x4854e73c,0xa9eb5614,0xe2fe4d96)
G0(0x2000000u)u32 A0=PD|a,A1=Q|QD,A2=d|S,A3=b|k,A4=y|F,A5=p|QD,A6=K|M,A7=L|A,A8=z|I,A9=n|c,AA=j|r,AB=d|e,AC=g|A1,AD=b|s,AE=i|A4,AF=A0|A2,AG=A5|AA,AH=v|L,AI=h|AC,AJ=F|a,AK=I|A6,AL=A|A8,AM=q|m,AN=l|A0,AO=e|A3,AP=A3|A9,AQ=d|a,AR=K|l,AS=K|PD,AT=K|A7,AU=Q|b,AV=b|c,AW=F|j,AX=f|A2,AY=f|AD,AZ=w|q,Aa=J|AB,Ab=l|AG,Ac=n|k,Ad=j|A6,Ae=t|m,Af=E|AN,Ag=m|PM,Ah=QL|AB,Ai=QM|AR,Aj=VI|A0,Ak=A1|AH,Al=A7|AE,Am=AD|AI,An=AG|Ae,Ao=AJ|Ab,Ap=AM|AS,Aq=AW|Ag,f0=QI|AN|AZ|Aa|Ac,f1=E|PI|AV|An,f2=v|AP|AZ|Af,f3=z|Aa|An,f4=d|z|QK|A9|AA|Af,f5=v|J|PK|A5|AM|AO,f6=K|j|p|e|PN|A8|AF,f7=F|QN|AP|Ak,f8=c|QO|AQ|Ad|Ak,f9=F|S|PD|Z|AL|AO,fA=s|Y|A1|A3|AJ|AL,fB=y|PD|X|A2|AH|Ad,fC=v|M|g|I|V|A4|AF,fD=z|W|A1|AT|AY,fE=M|PD|A8|AE|AX,fF=v|x|AT|Am,fG=VI|Ah|Ao,fH=PL|UI|AP|Ap,fI=VI|A9|AF|Aq,fJ=p|UI|A1|AO|Ai,fK=g|AU|Aj|Al,fL=h|s|QD|UI|AK|AX,fM=S|i|AK|AY|Aj,fN=d|UI|A4|A7|AI,fO=D|PL|AV|Ao,fP=u|Ac|Ah|Ap,fQ=D|n|e|A0|AU|Aq,fR=c|u|k|A2|A5|Ai,fS=f|D|AF|Al,fT=u|AK|Am,fU=AC|AE|AL|AQ;MP15S1(0x11f79845,0x5bd15fbc,0xcf9cd04e,0x1c6e8b61,0xf0b33de,0x41dc2d9f,0xdc72111d,0xde7ed038,0x84bbeb88,0x173b11d7,0x84924c3b,0x17685eb1,0xce9d2c71,0x5d1dd62e,0xceb48bc2,0x74d47a92)
G0(0x4000000u)u32 A0=d|a,A1=b|u,A2=M|s,A3=y|A,A4=D|PD,A5=D|QD,A6=w|j,A7=u|A0,A8=t|k,A9=g|A2,AA=f|A3,AB=PD|A1,AC=L|h,AD=I|VL,AE=n|e,AF=c|p,AG=QD|A1,AH=d|A5,AI=Q|A9,AJ=L|UL,AK=b|A4,AL=S|AA,AM=J|VM,AN=E|UM,AO=PD|A7,AP=QD|A7,AQ=a|AB,AR=A0|A4,AS=M|c,AT=b|A5,AU=I|i,AV=A|e,AW=f|w,AX=w|W,AY=l|AF,AZ=j|VK,Aa=t|V,Ab=E|VM,Ac=m|AE,Ad=k|UK,Ae=PN|AE,Af=Z|AS,Ag=Y|A3,Ah=QN|AF,Ai=QO|AV,Aj=X|A2,Ak=UK|AL,Al=VK|AI,Am=A0|A5,An=A6|AG,Ao=AD|AK,f0=K|AI|AR|AU,f1=F|AC|AG|AL,f2=q|PL|AP|AY|Ad,f3=r|QL|AK|AZ|Ac,f4=Q|QM|AO|Ac|Ad,f5=S|PM|AT|AY|AZ,f6=h|I|AQ|Ak,f7=L|i|AH|Al,f8=AC|AQ|Al,f9=AH|AU|Ak,fA=A8|AJ|AP|Ae,fB=A6|Ah|Ao,fC=A8|AD|AR|Af,fD=AJ|Ai|An,fE=L|VL|A6|AQ|Ag,fF=I|UL|A8|AH|Aj,fG=A9|AJ|AX|Am,fH=AA|AB|AD|Aa,fI=d|u|QD|UL|A2|AC|AW,fJ=g|i|t|x|A3|Ao,fK=A8|AM|AO|Ah,fL=A6|AN|AT|Ae,fM=A8|AN|Ai|Am,fN=A6|AB|AM|Af,fO=a|Ab|Aj|An,fP=d|J|UM|A4|A8|Ag,fQ=AA|AM|AR|AX,fR=A9|AG|AN|Aa,fS=g|A|s|w|VL|AC|AO,fT=M|y|h|AP|AW|Ab;MP14S2(0x5d4e9948,0x5ad0a383,0xc95059dc,0x5af90430,0xc90316ba,0x8922f8ac,0x9a474013,0xd4905e52,0x493e62d0,0x4b32a3f5,0x1aa202f3,0x9c7ba4c,0x4710a40d,0xdabe988f,0xe198095f,0x7218f300)
G0(0x8000000u)u32 A0=J|q,A1=E|r,A2=b|a,A3=d|QD,A4=w|l,A5=u|PD,A6=t|m,A7=n|A1,A8=p|A0,A9=g|A1,AA=h|D,AB=f|A0,AC=i|A3,AD=D|t,AE=w|m,AF=J|r,AG=q|E,AH=l|A8,AI=c|k,AJ=QD|A2,AK=A7|AE,AL=d|A5,AM=y|w,AN=n|A4,AO=j|e,AP=p|A6,AQ=e|k,AR=d|N,AS=P|b,AT=h|A2,AU=b|PD,AV=b|A5,AW=s|VN,AX=i|AL,AY=D|AK,AZ=n|UP,Aa=c|j,Ab=c|AH,Ac=u|UQ,Ad=u|a,Ae=u|AJ,Af=p|VP,Ag=PD|VQ,Ah=UN|AB,Ai=UO|A4,Aj=VO|A6,Ak=x|A3,Al=a|AR,Am=A2|Ag,An=A3|Ac,Ao=A4|AF,Ap=A5|AT,Aq=A6|AG,Ar=A9|AW,As=A9|Ai,At=AA|AJ,Au=AA|AU,Av=AB|Aj,Aw=AC|Ad,Ax=AF|AQ,Ay=AI|AP,Az=AM|Ah,D0=AZ|Aq,D1=Af|Ao,f0=g|h|A|J|VM|AL|AM,f1=M|b|s|f|i|E|QD|UM|x|AD,f2=t|Ap|Ar,f3=D|AC|Az,f4=Ap|Az,f5=AC|AD|Ar,f6=At|Av,f7=AX|As,f8=As|At,f9=AX|Av,fA=Aw|D1,fB=Au|D0,fC=Aw|D0,fD=Au|D1,fE=e|AY|Am,fF=t|Ab|An,fG=AD|Ab|Am,fH=e|AK|An,fI=AI|AK|AV,fJ=AD|AH|AO|Ak,fK=t|AH|AQ|AV,fL=AY|Aa|Ak,fM=QI|A0|AN|AO|Al,fN=PI|A1|AS|Ay,fO=v|N|A2|AG|AN|Aa,fP=d|P|z|AP|Ax,fQ=z|l|QK|A7|AI|Al,fR=v|m|PK|A8|AO|AS,fS=AN|Ae|Ax,fT=AG|Ae|Ay;MP14S2(0xd8b259aa,0x890b5f1f,0x1af14d95,0x9a6ee7a0,0x994f52a,0xd4b9f9e1,0x4743eb6b,0x4917c563,0xdaedd7e9,0x4b1b0446,0xd8e116cc,0xcdf7e0a9,0x87d12750,0x139ca8a2,0xe1b1aeec,0x724bbc66)
G0(0x10000000u)u32 A0=P|Q,A1=d|N,A2=L|A0,A3=b|A,A4=S|I,A5=v|K,A6=z|F,A7=M|A1,A8=k|a,A9=n|c,AA=p|e,AB=v|F,AC=K|z,AD=b|j,AE=I|a,AF=j|A3,AG=A0|AE,AH=A2|A3,AI=A4|A7,AJ=P|m,AK=y|g,AL=s|f,AM=w|r,AN=J|A9,AO=q|l,AP=t|AO,AQ=E|AA,AR=A1|A8,AS=d|M,AT=d|h,AU=L|S,AV=y|f,AW=y|X,AX=g|s,AY=h|AI,AZ=N|A4,Aa=z|AD,Ab=A|AG,Ac=s|Y,Ad=i|x,Ae=c|QO,Af=j|A1,Ag=e|Z,Ah=k|A7,Ai=k|AJ,Aj=PI|AP,Ak=PN|A4,Al=W|a,Am=QI|AM,An=QN|A2,Ao=V|AH,Ap=A2|A8,Aq=A5|AF,Ar=A5|AX,As=A6|AF,At=A6|AV,Au=A9|AB,Av=AA|AC,Aw=AB|AK,Ax=AC|AL,Ay=AD|An,Az=AH|Ad,D0=AI|Al,D1=AR|Ak,D2=AS|Ap,D3=AT|Ab,D4=AU|Ah,f0=Av|D1,f1=Au|Ay,f2=A5|Ae|D2,f3=AZ|Ag|As,f4=AG|Ac|As,f5=A5|AW|D4,f6=Aw|D0,f7=Ao|Ax,f8=AY|At,f9=Ar|Az,fA=J|c|p|a|Af|Aj,fB=b|n|E|e|Ai|Am,fC=N|a|AP|AQ|Aa,fD=d|v|AM|AN|Ai,fE=v|l|r|PK|AQ|AR,fF=q|QK|AJ|AN|Aa,fG=Au|D1,fH=Av|Ay,fI=A6|Ag|D2,fJ=AZ|Ae|Aq,fK=AG|AW|Aq,fL=A6|Ac|D4,fM=Ax|D0,fN=Ao|Aw,fO=AY|Ar,fP=At|Az,fQ=P|b|A8|AQ|Aj,fR=m|AN|Af|Am,fS=A6|AK|D3,fT=A5|AL|D3;MP14S2(0xc06ef38d,0xd30b4b32,0x9ddc5573,0x7269f1,0x27ea8d4,0x86e2fb2b,0xccc43cd2,0x5889b320,0x8b7be80f,0x981e50b0,0xd6c94ef1,0x4b677273,0x496bb356,0x10c8cc2f,0xa8d4027e,0xe3c119fc)
G0(0x20000000u)u32 A0=P|a,A1=d|N,A2=Q|b,A3=K|A,A4=L|S,A5=M|F,A6=v|I,A7=b|N,A8=s|A3,A9=n|e,AA=c|p,AB=d|A0,AC=K|j,AD=y|I,AE=F|k,AF=A0|A2,AG=A5|AD,AH=y|A1,AI=g|h,AJ=g|i,AK=z|k,AL=f|i,AM=q|m,AN=l|r,AO=a|A7,AP=d|P,AQ=P|s,AR=v|j,AS=K|M,AT=L|A8,AU=h|f,AV=b|A0,AW=N|A2,AX=z|j,AY=F|A,AZ=S|u,Aa=S|A1,Ab=S|A6,Ac=D|AE,Ad=J|AA,Ae=l|QM,Af=n|c,Ag=E|A9,Ah=m|PM,Ai=p|e,Aj=k|A3,Ak=UI|AB,Al=UI|AC,Am=VI|AE,An=A1|AK,Ao=A2|AQ,Ap=A4|A8,Aq=A4|AH,Ar=A5|AX,As=AY|Aq,f0=q|l|t|AB|AK|Ad,f1=w|r|m|A7|AR|Ag,f2=PK|AN|AR|AV|Ad,f3=QK|AM|Ag|An,f4=F|j|PN|A6|A9|AF,f5=K|QN|A4|AA|An,f6=c|Z|A4|AO|Ar,f7=Q|e|QO|A6|AP|Aj,f8=Y|a|AH|Ab|Aj,f9=L|X|Ao|Ar,fA=g|z|I|s|V|AF|AS,fB=v|f|W|As,fC=A6|AL|AS|Ao,fD=z|x|AI|As,fE=PL|A9|AN|AO|Al,fF=QL|AA|AM|AP|Am,fG=AA|AF|Ah|Al,fH=A9|Aa|Ae|Am,fI=AJ|Ak|Ap,fJ=VI|AG|AU|AW,fK=Q|AG|AL|Ak,fL=VI|A7|AI|Ap,fM=u|QL|a|A1|AC|AN|Af,fN=P|b|PL|AM|Ac|Ai,fO=AB|AC|AZ|Ah|Ai,fP=AW|Ac|Ae|Af,fQ=u|AF|AL|AT,fR=D|AG|AI|Aa,fS=AG|AJ|AV|AZ,fT=Q|D|A1|AT|AU,fU=A8|AJ|AO|Ab;MP15S1(0x5aee0bd6,0xcea38424,0x1d51df0b,0xe3467b4,0x40e379f5,0xdd4d4577,0xdf418452,0x8584bfe2,0x160445bd,0x85ad1851,0x16570adb,0xcfa2781b,0x5c228244,0xcf8bdfa8,0x5c71cd22,0x75eb2ef8)
G0(0x40000000u)u32 A0=b|a,A1=P|D,A2=d|j,A3=M|y,A4=N|u,A5=A|s,A6=N|D,A7=P|u,A8=w|k,A9=t|A2,AA=d|w,AB=L|g,AC=h|t,AD=I|UL,AE=f|A5,AF=J|UM,AG=n|c,AH=E|VM,AI=p|e,AJ=A0|A8,AK=A3|A4,AL=L|VL,AM=a|A1,AN=A1|AH,AO=A3|A6,AP=A7|AD,AQ=d|h,AR=Q|I,AS=M|c,AT=g|A5,AU=b|i,AV=b|A8,AW=b|AC,AX=S|UK,AY=A|e,AZ=i|x,Aa=J|VM,Ab=l|AG,Ac=t|W,Ad=m|AI,Ae=k|VK,Af=PN|AI,Ag=Z|AY,Ah=Y|A5,Ai=QN|AG,Aj=QO|AS,Ak=V|AA,Al=UK|A2,Am=VK|AE,An=VL|AK,Ao=A0|A1,Ap=A0|A6,Aq=A0|Ac,Ar=A4|AF,As=A6|AL,At=AA|AZ,Au=AB|AX,Av=AM|AQ,Aw=AR|Am,f0=q|QL|Ab|Ae|Ap,f1=r|PL|A7|Ad|Al,f2=S|QM|Ad|Ae|Ao,f3=Q|PM|A4|Ab|Al,f4=Av|Aw,f5=AK|AU|Au,f6=A3|Au|Av,f7=A4|AU|Aw,f8=AJ|Af|As,f9=A9|AP|Ai,fA=AJ|AP|Aj,fB=A9|Ag|As,fC=L|UL|A9|AM|Ah,fD=I|X|AV|An,fE=AB|An|Aq,fF=A1|AD|AE|Ak,fG=f|AL|AO|AW,fH=AP|AT|At,fI=AJ|AN|Ai,fJ=A9|Af|Ar,fK=AJ|Ag|Ar,fL=A9|AN|Aj,fM=X|a|A9|AO|Aa,fN=E|UM|A7|AV|Ah,fO=A7|AE|AH|Aq,fP=g|AF|AO|Ak,fQ=AN|AT|AW,fR=f|AF|AK|At,fS=y|A|UL|AB|AC|Ao,fT=M|s|f|AC|Aa|Ap;MP14S2(0x5beff7e9,0xc86f0db6,0x5bc6505a,0xc83c42d0,0x881dacc6,0x9b781479,0xd5af0a38,0x480136ba,0x4a0df79f,0x1b9d5699,0x8f8ee26,0x462ff067,0xdb81cce5,0xd98d0dc0,0xe0a75d35,0x7327a76a)
G0(0x80000000u)u32 A0=d|P,A1=b|N,A2=w|q,A3=J|r,A4=l|E,A5=a|A0,A6=D|t,A7=n|A4,A8=m|p,A9=d|N,AA=D|A2,AB=u|t,AC=g|A3,AD=f|E,AE=i|A1,AF=n|m,AG=c|k,AH=j|A1,AI=u|A2,AJ=e|k,AK=a|A9,AL=A3|A8,AM=P|b,AN=J|AG,AO=v|c,AP=y|w,AQ=h|A0,AR=h|A5,AS=h|AK,AT=z|q,AU=s|q,AV=i|AM,AW=w|j,AX=J|UP,AY=l|p,AZ=l|VO,Aa=c|A7,Ab=t|AF,Ac=r|p,Ad=r|VP,Ae=m|UO,Af=e|A5,Ag=e|AH,Ah=UN|AD,Ai=UQ|A1,Aj=VN|AC,Ak=a|AE,Al=A4|Ac,Am=A6|AL,An=A7|Ad,Ao=A8|AX,Ap=AB|AL,Aq=AC|AZ,Ar=AD|Ae,As=AP|Aj,At=AU|Ah,f0=D|AR|As,f1=AB|AE|At,f2=A6|AR|At,f3=u|AE|As,f4=AI|AS|Ar,f5=A6|AV|Aq,f6=AB|AS|Aq,f7=AA|AV|Ar,f8=A6|Ak|An,f9=AI|AQ|Ao,fA=AA|Ak|Ao,fB=AB|AQ|An,fC=VQ|Af|Ap,fD=AA|Aa|Ai,fE=VQ|A5|AI|Aa,fF=e|Ai|Am,fG=A0|AG|Am,fH=x|A7|AI|Ag,fI=A0|A7|AA|AJ,fJ=c|x|AH|Ap,fK=QI|AW|Af|Al,fL=q|PI|A1|AN|Ab,fM=a|A3|AM|AO|AW|AY,fN=E|A9|AJ|AT|Ab,fO=QK|A5|AN|AT|AY,fP=v|E|r|PK|AF|Ag,fQ=K|Q|L|z|n|PN|A5|AJ,fR=F|S|I|p|QN|AH|AO,fS=A6|AJ|AK|Al,fT=AA|AF|AK|AN;MP14S2(0x88340b75,0x1bce19ff,0x9b51b3ca,0x8aba140,0xd586ad8b,0x467cbf01,0x48289109,0xdbd28383,0x4a24502c,0xd9de42a6,0x849c53ff,0xceba9406,0x5af71bf4,0x890540db,0xe08efa86,0x7374e80c)
G1(0x1u)u32 A0=P|Q,A1=N|S,A2=L|F,A3=d|k,A4=b|j,A5=K|I,A6=z|A,A7=v|M,A8=s|A2,A9=a|A1,AA=n|c,AB=p|e,AC=d|A0,AD=y|A5,AE=l|a,AF=A0|A3,AG=A2|A6,AH=A5|A7,AI=P|q,AJ=g|A8,AK=b|f,AL=N|r,AM=z|A4,AN=v|A,AO=v|A3,AP=K|UI,AQ=M|z,AR=y|AG,AS=g|AD,AT=h|f,AU=b|i,AV=F|VI,AW=s|AH,AX=w|AE,AY=J|m,AZ=c|A3,Aa=t|AI,Ab=E|AB,Ac=m|AB,Ad=e|A0,Ae=Z|AH,Af=Y|A4,Ag=W|AC,Ah=QO|AG,Ai=X|AF,Aj=V|AK,Ak=x|AN,Al=A1|AU,Am=A4|AV,An=A4|Ad,Ao=AA|AM,Ap=AC|AT,Aq=AL|AX,f0=A9|AZ|Ae,f1=Ah|An,f2=A9|AR|Af,f3=AW|Ai,f4=a|A7|AJ|Ag,f5=A1|A6|AD|Aj,f6=A8|AQ|Ap,f7=AS|Ak|Al,f8=b|J|c|p|k|QI|Aq,f9=d|n|j|E|m|e|PI|Aa,fA=AO|Ab|Aq,fB=AY|Aa|Ao,fC=N|q|QK|AE|AM|Ab,fD=P|r|PK|AA|AO|AY,fE=K|L|PN|A9|Ao,fF=v|F|I|QN|AB|AF,fG=a|Ae|An,fH=A1|AZ|Ah,fI=a|AR|Ai,fJ=A1|AW|Af,fK=A7|A8|A9|Aj,fL=A6|AS|Ag,fM=AJ|AQ|Al,fN=AD|Ak|Ap,fO=QL|AA|AE|AI|Am,fP=PL|A3|AL|AP|Ac,fQ=QM|A9|Ac|Am,fR=l|PM|AA|AF|AP,fS=d|h|A6|A9|AJ,fT=i|a|A0|A6|A8|AK;MP14S2(0x9a60f864,0xd4b7e625,0x4919daa7,0x4b151b82,0x12b664fb,0x5890a302,0xccdd2cf0,0x1f2f77df,0xc4acf60,0x429dd121,0xdf33eda3,0xdd3f2c86,0x87fa1736,0x147aed69,0xe1bfb128,0x7795862c)
G1(0x2u)u32 A0=N|a,A1=P|b,A2=M|y,A3=A|s,A4=d|j,A5=I|u,A6=Q|f,A7=L|D,A8=g|S,A9=d|A3,AA=b|A0,AB=n|e,AC=c|p,AD=A1|A2,AE=h|A5,AF=D|A4,AG=l|AB,AH=u|k,AI=m|AC,AJ=d|A2,AK=K|L,AL=N|VL,AM=F|I,AN=i|A6,AO=i|A8,AP=w|UL,AQ=t|k,AR=P|F,AS=K|AH,AT=Q|AI,AU=L|u,AV=h|UI,AW=N|QL,AX=S|AG,AY=I|D,AZ=w|VL,Aa=q|AF,Ab=t|A9,Ac=PL|a,Ad=QM|AF,Ae=UK|A1,Af=UL|AQ,Ag=VI|A0,Ah=A3|AM,Ai=A4|A5,Aj=A6|AJ,Ak=A7|AA,Al=A7|AL,Am=A8|A9,An=AD|AP,Ao=AG|Ac,Ap=AI|AW,f0=A9|AM|AN|Ag,f1=A8|AD|AK|AV,f2=AJ|AK|AO|Ag,f3=A1|A6|AV|Ah,f4=AR|Aa|Ao,f5=b|r|AS|Ap,f6=F|A0|AT|Ad,f7=PM|A1|AS|AX,f8=D|AA|AO|Ah,f9=P|h|u|AK|Aj,fA=K|A2|AN|Ak,fB=AE|AR|Am,fC=r|AH|Ae|Ao,fD=VK|Aa|Ap,fE=PM|UK|AA|AH|AT,fF=P|VK|AX|Ad,fG=h|UK|A0|AU|Am,fH=VK|AD|AN|AY,fI=VK|A0|AE|Aj,fJ=A3|A7|AO|Ae,fK=PN|a|A1|A5|AC|Af,fL=w|QN|A4|AB|Al,fM=M|e|QO|VL|AQ|Ak,fN=P|A|c|Z|AP|Ai,fO=X|A0|A3|AZ|Ai,fP=Y|A7|AD|Af,fQ=f|W|a|AY|An,fR=g|V|AL|AU|Ab,fS=g|AE|An,fT=f|i|x|Ab|Al,fU=y|A|f|AA|AE|AZ;MP15S1(0x87d3b085,0x1429a20f,0xcddcd0cf,0x5e5c2a90,0xcdf5777c,0x5e0f65f6,0x59915f3d,0xca11a562,0x59b8f88e,0xca42ea04,0x8a630412,0x9906bcad,0xd7d1a2ec,0x4a7f9e6e,0x48735f4b,0xe2d9f5e1)
G1(0x4u)u32 A0=P|E,A1=w|u,A2=b|J,A3=d|N,A4=D|t,A5=D|w,A6=u|t,A7=d|A0,A8=h|a,A9=b|A0,AA=N|A2,AB=q|l,AC=m|p,AD=P|r,AE=g|s,AF=J|A3,AG=E|A3,AH=UM|A1,AI=M|y,AJ=A|AA,AK=q|AC,AL=l|n,AM=c|a,AN=VM|A4,AO=A1|AB,AP=A2|AD,AQ=A7|AI,AR=d|J,AS=P|AO,AT=M|AH,AU=y|f,AV=g|i,AW=s|AJ,AX=f|VO,AY=i|a,AZ=q|VN,Aa=n|UP,Ab=c|j,Ac=r|VP,Ad=r|AF,Ae=m|UO,Af=e|k,Ag=e|AL,Ah=k|AM,Ai=UM|a,Aj=UN|AE,Ak=A1|AK,Al=A5|A7,Am=A6|AA,An=AC|Ac,Ao=AU|AZ,f0=n|QN|Af|Ai|Am,f1=p|PN|VM|Ab|Al,f2=A|Z|A9|AN|Ah,f3=j|e|QO|AF|AT,f4=j|Y|a|AH|AQ,f5=k|X|AN|AW,f6=W|A5|AE|AJ|Ai,f7=f|V|VM|A6|AQ,f8=h|f|AH|AW,f9=x|AN|AQ|AV,fA=A6|A8|AG|Ao,fB=i|A5|AP|Aj,fC=A1|A8|Ad|Aj,fD=i|A4|A9|Ao,fE=g|A4|A8|AD|AR|Ae,fF=b|N|i|E|AO|AX,fG=A8|AB|AX|Al,fH=r|AV|Ae|Am,fI=A2|AS|AY|Aa,fJ=h|A4|AG|An,fK=A6|A9|AY|An,fL=h|A5|AB|AF|Aa,fM=VQ|A5|AG|AK|AM,fN=UQ|A6|AP|Ag,fO=VQ|a|A4|Ad|Ag,fP=c|UQ|A9|Ak,fQ=AG|Af|Ak,fR=x|A4|AL|AP|Ab,fS=A8|A9|AE|AT,fT=p|AR|AS|Ah;MP14S2(0x19e3fe4d,0xa8646f2,0x445158b3,0xd9ff6431,0xdbf3a514,0x8a4aa3a1,0x19b0b12b,0x992f1b1e,0xad50994,0xd7f8055f,0x440217d5,0x4a5639dd,0xd9ac2b57,0x485af8f8,0x71590fbe,0xe2f05252)
G1(0x8u)u32 A0=d|P,A1=b|N,A2=P|b,A3=K|a,A4=n|k,A5=d|N,A6=Q|I,A7=L|S,A8=q|j,A9=r|A4,AA=p|e,AB=v|A,AC=M|F,AD=y|g,AE=l|c,AF=t|A9,AG=v|A1,AH=z|A0,AI=A|A6,AJ=s|f,AK=w|m,AL=E|a,AM=UI|A3,AN=A2|A8,AO=AA|AN,AP=K|A7,AQ=Q|L,AR=h|VI,AS=z|j,AT=F|m,AU=F|A0,AV=S|A1,AW=i|A5,AX=J|AF,AY=c|A6,AZ=u|A0,Aa=E|AK,Ab=p|A8,Ac=e|A1,Ad=k|AA,Ae=k|AB,Af=a|A7,Ag=A2|AC,Ah=A2|AD,Ai=A3|AQ,Aj=A5|AE,Ak=A9|AT,Al=AF|AL,f0=u|AX|Aj,f1=D|x|AO|Aa,f2=l|PI|a|AX|Ac,f3=c|QI|A0|Aa|Ab,f4=z|Aj|Al,f5=v|J|AK|AO,f6=n|PK|A8|AE|AG|AL,f7=J|r|m|QK|AH|Ad,f8=F|j|PN|AA|AG|Af,f9=K|QN|A4|AH|AY,fA=QO|a|AS|AY|Ag,fB=e|Z|A5|AP|Ae,fC=s|Y|A0|Ae|Ai,fD=y|I|X|AC|AS|AV,fE=M|z|V|A1|A3|A7|AD,fF=W|A6|AB|AJ|AU,fG=M|y|f|i|AG|AP,fH=g|h|F|s|x|AH|AI,fI=l|QL|AM|AO,fJ=c|PL|VI|A5|Ak,fK=n|c|j|m|QM|AM|AV,fL=Q|l|PM|VI|AU|Ad,fM=AD|AI|AM|AW,fN=A7|AJ|AR|Ag,fO=UI|AC|AJ|AW|Af,fP=K|AI|AR|Ah,fQ=PL|A3|AE|AZ|Ab,fR=D|QL|Ac|Ak,fS=m|e|AZ|Al,fT=i|AB|Ah|Ai;MP14S2(0xdba0ea72,0x59a37f79,0x1385b880,0x87c83772,0x543a6c5d,0x475fd4e2,0x988caa3,0x9426f621,0x962a3704,0xccef0cb4,0x5f6ff6eb,0xccc6ab07,0x5f3cb98d,0x86c9cb4d,0x710a40d8,0x3c809dae)
G1(0x10u)u32 A0=b|a,A1=d|N,A2=P|D,A3=M|s,A4=y|A,A5=P|u,A6=N|A0,A7=w|k,A8=j|t,A9=g|A3,AA=f|A4,AB=D|A1,AC=n|e,AD=c|p,AE=d|A2,AF=Q|A9,AG=L|u,AH=h|I,AI=S|AA,AJ=b|A5,AK=I|UL,AL=D|A6,AM=l|AD,AN=m|AC,AO=VL|AG,AP=a|AB,AQ=d|A5,AR=K|u,AS=Q|AN,AT=L|h,AU=L|AJ,AV=M|c,AW=b|A2,AX=F|AF,AY=S|AM,AZ=I|i,Aa=A|e,Ab=J|UM,Ac=j|QM,Ad=t|AH,Ae=E|VM,Af=k|PM,Ag=PN|AC,Ah=Z|AV,Ai=Y|A4,Aj=QN|AD,Ak=QO|Aa,Al=X|A3,Am=UK|AF,An=VK|AI,Ao=A0|A2,Ap=A0|A5,Aq=A1|AO,Ar=A8|AE,f0=a|A1|AR|AS|Ac,f1=F|AW|AY|Af,f2=A6|AI|AR|AZ,f3=AE|AT|AX,f4=i|A6|AG|AX,f5=K|AE|AH|AI,f6=r|k|PL|VK|AM|Ao,f7=q|j|u|QL|UK|A1|AN,f8=VK|AL|AS|Af,f9=UK|AQ|AY|Ac,fA=AP|AT|An,fB=AJ|AZ|Am,fC=AH|AP|Am,fD=i|AU|An,fE=A7|AK|Ag|Ao,fF=A8|Aj|Aq,fG=A6|A7|AO|Ah,fH=AK|Ak|Ar,fI=I|VL|A8|AP|Ai,fJ=UL|A7|AU|Al,fK=t|W|A9|AK|Ap,fL=L|w|V|VL|AA|AB,fM=f|UL|A3|AW|Ad,fN=g|i|w|x|A4|Aq,fO=A7|AL|Ab|Aj,fP=A8|AQ|Ae|Ag,fQ=A7|Ae|Ak|Ap,fR=A8|AB|Ab|Ah,fS=E|UM|a|Al|Ar,fT=b|N|J|u|VM|A7|Ai,fU=g|A|s|VL|AL|Ad;MP15S1(0x15493112,0x86e06cfe,0x151a7e74,0x128444bf,0x8104bee0,0x12ade30c,0x8157f186,0xc1761f90,0xd213a72f,0x9cc4b96e,0x16a85ec,0x36644c9,0x52f6e5cf,0x41935d70,0xf444331,0xa9ccee63)
G1(0x20u)u32 A0=P|b,A1=d|N,A2=w|r,A3=q|t,A4=D|E,A5=D|J,A6=l|p,A7=n|m,A8=d|P,A9=J|u,AA=u|E,AB=y|t,AC=h|a,AD=b|N,AE=s|w,AF=f|AB,AG=i|A0,AH=A1|A6,AI=A3|A7,AJ=g|A4,AK=l|A3,AL=c|k,AM=j|A0,AN=m|A2,AO=M|VM,AP=g|AA,AQ=A|UM,AR=f|i,AS=q|VN,AT=c|A2,AU=r|UN,AV=e|k,AW=e|AI,AX=e|AM,AY=UO|AK,AZ=UP|A2,Aa=UQ|A0,Ab=VO|AN,Ac=VP|A3,Ad=VQ|a,Ae=x|AA,Af=a|A4,Ag=a|A5,Ah=A1|AA,Ai=A1|AC,Aj=A5|AD,Ak=A7|AZ,Al=A8|AC,Am=A8|AE,An=A9|AF,Ao=A9|AH,Ap=AE|AS,Aq=AO|Am,f0=W|a|AD|AQ|An,f1=V|AJ|Aq,f2=g|h|AB|AQ|Aj,f3=AR|Ae|Aq,f4=AJ|Ai|Ap,f5=AG|AU|An,f6=A5|AF|AU|Ai,f7=AG|AP|Ap,f8=f|A9|Ab|Al,f9=i|AD|AJ|AY,fA=AP|AY|Al,fB=AR|Ab|Aj,fC=A6|AG|Ac|Ag,fD=h|Ah|Ak,fE=AG|Af|Ak,fF=h|Ac|Ao,fG=AW|Ad|Ah,fH=A5|A6|AT|Aa,fI=AT|Ad|Ao,fJ=A4|AW|Aa,fK=A1|A4|AI|AL,fL=x|A2|A6|A9|AX,fM=A2|A5|AH|AV,fN=c|AI|AM|Ae,fO=K|q|PL|UI|a|AH|AL,fP=F|r|QL|VI|A7|AX,fQ=M|UM|A0|A4|AC|AF,fR=n|A8|AK|AV|Ag,fS=p|A8|AL|AN|Af;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x92ea7fb3)CP(f2,f3,0x90e6be96)CP(f4,f5,0xc15fb823)CP(f6,f7,0x52a5aaa9)CP(f8,f9,0xd23a009c)CP(fA,fB,0x41c01216)CP(fC,fD,0x9ced1edd)CP(fE,fF,0xf170c57)CP(fG,fH,0x143225f)CP(fI,fJ,0x92b930d5)CP(fK,fL,0x34fe37a)CP(fM,fN,0x90b5f1f0)CP(fO,fP,0x5ac53bb0)C(fQ,0x3a4c143c)C(fR,0xa9e549d0)C(fS,0x3a1f5b5a)if(_w)inc_p2_s2c_hi();}}
G1(0x40u)u32 A0=P|a,A1=d|N,A2=M|s,A3=y|A,A4=b|D,A5=d|A0,A6=Q|g,A7=S|f,A8=L|u,A9=b|k,AA=I|A3,AB=D|j,AC=l|p,AD=n|c,AE=K|AA,AF=F|A2,AG=i|A4,AH=u|A9,AI=m|AD,AJ=e|AC,AK=L|A6,AL=h|A7,AM=I|t,AN=VL|A1,AO=P|PL,AP=P|UL,AQ=K|QM,AR=Q|AJ,AS=h|A6,AT=b|UI,AU=N|c,AV=N|AG,AW=N|AH,AX=F|PM,AY=S|AI,AZ=I|UK,Aa=A|AM,Ab=i|VI,Ac=w|j,Ad=u|A2,Ae=r|AB,Af=e|A5,Ag=k|A4,Ah=QL|a,Ai=VK|A1,Aj=a|AN,Ak=A0|AG,Al=A0|AT,Am=A1|Ab,An=A8|Ac,Ao=AF|AK,Ap=AI|AO,Aq=AJ|Ah,f0=Q|n|m|k|UI|AQ|Af,f1=b|S|j|VI|AC|AU|AX,f2=AE|AL|Al,f3=Am|Ao,f4=h|Al|Ao,f5=A7|AE|Am,f6=K|q|AW|Aq,f7=d|F|Ae|Ap,f8=A0|AH|AQ|AY,f9=A1|AB|AR|AX,fA=u|A5|AE|AS,fB=L|A7|AF|AV,fC=A5|A8|AF|AL,fD=A6|AE|AV,fE=Ae|Ai|Aq,fF=q|UK|AH|Ap,fG=PM|VK|A5|AB|AY,fH=QM|UK|AR|AW,fI=VK|A3|AK|Ak,fJ=A1|AL|AZ|Ad,fK=A2|A7|AZ|Ak,fL=A3|A8|AS|Ai,fM=I|w|PN|AB|AD|Aj,fN=t|p|e|QN|A8|A9|AP,fO=M|Z|UL|Af|An,fP=QO|VL|AU|Aa|Ag,fQ=t|X|UL|A0|AA|Ag,fR=Y|A2|AN|An,fS=f|V|AM|Ad|Aj,fT=L|g|w|W|A3|A4|AP,fU=s|f|i|D|UL|A5|Aa;MP15S1(0xc945c1ef,0x5aec9c03,0xc9168e89,0x10e3fc49,0x83630616,0x10ca5bfa,0x83304970,0x84ae73bb,0x172e89e4,0x8487d408,0x177dc682,0x575c2894,0x4439902b,0xaee8e6a,0x9740b2e8,0x3fe6d967)
G1(0x80u)u32 A0=d|D,A1=N|J,A2=P|E,A3=b|u,A4=t|a,A5=b|D,A6=w|r,A7=d|u,A8=N|E,A9=q|l,AA=P|J,AB=M|s,AC=y|g,AD=h|A0,AE=f|w,AF=i|A3,AG=n|c,AH=m|A6,AI=UM|A2,AJ=VM|A1,AK=y|A,AL=i|A0,AM=w|j,AN=p|e,AO=A1|A4,AP=g|VO,AQ=g|AB,AR=h|x,AS=h|A7,AT=A|A7,AU=s|q,AV=f|t,AW=i|A5,AX=q|m,AY=l|A6,AZ=n|VP,Aa=t|k,Ab=r|UN,Ac=p|UP,Ad=UM|AO,Ae=UO|A9,Af=UQ|A3,Ag=VN|AE,Ah=VQ|A0,Ai=a|AH,Aj=a|AM,Ak=A3|AJ,Al=A4|A8,Am=A4|AC,An=A5|AB,Ao=A9|Ac,Ap=AG|AX,Aq=AN|AY,Ar=AU|Ag,f0=N|I|t|VL|AL|AQ,f1=P|L|UL|A3|AE|AK|AR,f2=QN|A0|AI|AN|Aj,f3=PN|AG|Aa|Ak,f4=c|QO|AJ|AT|Aj,f5=M|e|Z|A5|AI|Aa,f6=k|Y|Ad|An,f7=X|VM|A2|A7|AK|AM,f8=V|AI|AT|Am,f9=W|AE|AJ|An,fA=AI|AK|AL|AV,fB=w|AQ|AR|Ak,fC=a|AA|AW|Ar,fD=t|A8|AC|AS|Ab,fE=A2|AW|Ab|Am,fF=A1|AS|Ar,fG=A8|AF|AP|Ai,fH=AA|AD|AV|Ae,fI=f|AF|AO|Ae,fJ=A2|AD|AH|AP,fK=AD|Al|Ao,fL=AA|AF|AH|AZ,fM=A1|AD|AZ|Ai,fN=t|A2|AF|Ao,fO=A4|AA|Af|Ap,fP=A8|Ah|Aq,fQ=a|A2|Af|Aq,fR=t|A1|Ah|Ap,fS=M|AC|AL|Ad,fT=j|A5|A9|AG|Al;MP14S2(0x954c73cd,0xc4dcd2cb,0xd7b96a74,0x996e7435,0x4c048b7,0x6cc8992,0x57758f27,0xc48f9dad,0x44103798,0xd7ea2512,0xac729d9,0x993d3b53,0x9769155b,0x49307d1,0xac662338,0x3fcf7ed4)
G1(0x100u)u32 A0=Q|N,A1=P|S,A2=L|QI,A3=I|PI,A4=A|A0,A5=d|j,A6=b|k,A7=M|y,A8=s|A4,A9=A1|A7,AA=K|A2,AB=g|a,AC=J|m,AD=c|A0,AE=r|p,AF=e|A1,AG=e|AC,AH=VK|A3,AI=a|A6,AJ=d|i,AK=h|b,AL=b|D,AM=N|AE,AN=F|A3,AO=q|n,AP=l|c,AQ=j|AL,AR=E|AP,AS=UK|A2,AT=a|A5,AU=d|I,AV=d|u,AW=P|AO,AX=L|b,AY=M|QO,AZ=y|A4,Aa=g|x,Ab=A|Z,Ac=f|A8,Ad=f|A9,Ae=w|AM,Af=n|QN,Ag=t|AG,Ah=p|PN,Ai=k|x,Aj=PI|W,Ak=Y|A8,Al=QI|V,Am=X|A9,An=A8|Aa,Ao=A9|AB,Ap=AA|AK,Aq=AB|AZ,Ar=AD|AY,As=AD|Af,At=AF|Ab,Au=AF|Ah,Av=AH|AJ,Aw=AU|Al,Ax=AV|Ai,Ay=AX|Aj,f0=AQ|AW|Ag,f1=AR|Ae|Ax,f2=P|w|AE|AQ|AR,f3=N|AO|Ag|Ax,f4=PK|QI|AI|AR|AW,f5=PI|QK|A5|AG|AM,f6=F|A2|AI|Au,f7=K|A3|A5|As,f8=AI|AN|Ar,f9=A5|AA|At,fA=AA|AT|Ak,fB=A6|AN|Am,fC=K|Ao|Ay,fD=F|Ac|Aw,fE=Ad|Ap,fF=AJ|AN|An,fG=UK|A3|AT|Au,fH=VK|A2|A6|As,fI=AS|AT|Ar,fJ=A6|AH|At,fK=AH|AI|Ak,fL=A5|AS|Am,fM=VK|Ao|Aw,fN=UK|Ac|Ay,fO=Ad|Av,fP=AK|AS|An,fQ=a|AG|AQ|Ae,fR=Ap|Aq,fS=Aq|Av;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x9565d47e)CP(f2,f3,0x69fc6f4)CP(f4,f5,0x5bc4c78f)CP(f6,f7,0x88369ca0)CP(f8,f9,0x9b53241f)CP(fA,fB,0xd5843a5e)CP(fC,fD,0x482a06dc)CP(fE,fF,0x4a26c7f9)CP(fG,fH,0x1c7b1352)CP(fI,fJ,0xf1eabed)CP(fK,fL,0x41c9b5ac)CP(fM,fN,0xdc67892e)CP(fO,fP,0xde6b480b)C(fQ,0xac356c5e)C(fR,0xe08c6d53)C(fS,0x74c1e2a1)if(_w)inc_p2_s2c_hi();}}
G1(0x200u)u32 A0=P|E,A1=N|J,A2=d|w,A3=b|PI,A4=t|QI,A5=s|f,A6=i|a,A7=r|A0,A8=y|g,A9=q|A1,AA=t|A3,AB=QI|A2,AC=d|j,AD=M|A8,AE=A|A5,AF=w|k,AG=q|A0,AH=r|A1,AI=PI|A2,AJ=h|A4,AK=b|m,AL=l|VO,AM=p|a,AN=d|AJ,AO=P|UL,AP=P|AD,AQ=L|AE,AR=y|VN,AS=g|m,AT=g|AI,AU=h|A7,AV=h|AB,AW=N|VL,AX=s|UN,AY=f|A9,AZ=w|A3,Aa=l|n,Ab=c|AF,Ac=t|PI,Ad=e|AC,Ae=Y|AG,Af=W|A4,Ag=X|AH,Ah=V|a,Ai=UM|AE,Aj=UO|AK,Ak=UP|AM,Al=a|AF,Am=A6|AA,An=A6|AZ,Ao=AA|AU,f0=m|PM|AM|AW|Ac|Ad,f1=b|QI|QM|AO|Aa|Ab,f2=N|UL|AQ|Am,f3=I|VL|AP|AV,f4=I|AD|AW|An,f5=AN|AO|AQ,f6=J|VM|AP|Am,f7=N|E|AV|Ai,f8=A0|Ai|An,f9=VM|A1|AD|AN,fA=Z|UN|a|A4|A9|Ad,fB=QO|VN|A3|A7|Ab,fC=A3|AR|Ag|Al,fD=A4|AC|AX|Ae,fE=UN|A5|A7|AB|Ah,fF=W|VN|A8|A9|AA,fG=i|A7|AT|AX,fH=b|x|AJ|AR|AY,fI=QI|Ae|Aj|Al,fJ=AC|AL|Ac|Ag,fK=A9|AL|AT|Ah,fL=f|A7|Af|Aj,fM=i|AB|AL|AY,fN=UO|x|AS|Ao,fO=AH|AK|Af|Ak,fP=V|VP|AG|AI|Aa,fQ=VN|A5|A6|AH|AI,fR=VO|A6|AB|AG|AS,fS=l|Ak|Ao;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x5c09b222)CP(f2,f3,0xcfa0efce)CP(f4,f5,0x5c5afd44)CP(f6,f7,0x5c201591)CP(f8,f9,0xcfda071b)CP(fA,fB,0xdcecf0c2)CP(fC,fD,0x923bee83)CP(fE,fF,0xf95d201)CP(fG,fH,0xd991324)CP(fI,fJ,0x815e563c)CP(fK,fL,0x1cf06abe)CP(fM,fN,0x1efcab9b)CP(fO,fP,0x522774ff)C(fQ,0xa733b98e)C(fR,0xb4560131)C(fS,0xfa811f70)if(_w)inc_p2_s2c_hi();}}
G1(0x400u)u32 A0=b|N,A1=z|a,A2=d|P,A3=d|N,A4=P|b,A5=M|y,A6=A|s,A7=v|L,A8=g|A6,A9=I|VK,AA=f|A5,AB=i|A1,AC=Q|A4,AD=S|A3,AE=w|J,AF=l|n,AG=c|p,AH=t|E,AI=v|h,AJ=q|x,AK=j|UK,AL=t|m,AM=r|QI,AN=e|A2,AO=L|A8,AP=h|A7,AQ=z|A9,AR=S|A0,AS=I|w,AT=w|E,AU=J|AL,AV=c|k,AW=t|VL,AX=m|PI,AY=e|A7,AZ=k|AD,Aa=QI|AJ,Ab=UK|AD,Ac=UL|AA,Ad=UM|A8,Ae=UQ|AM,Af=VM|AA,Ag=A0|AE,Ah=A0|AH,Ai=A1|AG,Aj=A2|AB,Ak=A3|AB,Al=A5|AC,Am=AF|AN,An=AS|Ac,Ao=AT|Aa,f0=h|r|p|PI|VP|A0|AU,f1=i|UP|A2|AF|Ao,f2=AH|Ae|Am,f3=VQ|AG|AJ|AX|Ag,f4=q|j|p|a|AE|AN|AX,f5=AF|AM|AV|Ah,f6=I|PN|AC|AK|Ai,f7=n|QN|VK|AY|AZ,f8=M|QO|a|AK|AR|AY,f9=Q|A|Z|A2|AQ|AV,fA=X|A1|A6|A9|AZ,fB=Y|A7|AK|Al,fC=v|V|a|A9|AA|AC,fD=z|W|AO|Ab,fE=g|i|AQ|Al,fF=f|x|A6|AP|Ab,fG=j|PM|UL|A0|AL|Ai,fH=v|w|k|QM|VL|Am,fI=AO|AW|Ak,fJ=A4|AI|An,fK=Ak|An,fL=A4|A8|AP|AW,fM=AH|Af|Aj,fN=AI|Ad|Ag,fO=AE|Ad|Aj,fP=AI|Af|Ah,fQ=n|c|a|A3|AU|Ae,fR=l|k|A4|AG|Ao,fS=y|A|f|A9|AB|AR;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x502bb5da)CP(f2,f3,0xcd858958)CP(f4,f5,0x5c735af7)CP(f6,f7,0x565dd4ab)CP(f8,f9,0x45386c14)CP(fA,fB,0xbef7255)CP(fC,fD,0x96414ed7)CP(fE,fF,0x944d8ff2)CP(fG,fH,0x162f75db)CP(fI,fJ,0x85862837)CP(fK,fL,0x167c3abd)CP(fM,fN,0x1606d268)CP(fO,fP,0x85fcc0e2)C(fQ,0x672f23f2)C(fR,0x42d7c7c2)C(fS,0x3ee72558)if(_w)inc_p2_s2c_hi();}}
G1(0x800u)u32 A0=P|J,A1=N|E,A2=b|w,A3=t|r,A4=v|q,A5=d|z,A6=a|A1,A7=v|A3,A8=z|A2,A9=l|A0,AA=w|k,AB=m|p,AC=m|A0,AD=d|A4,AE=d|A7,AF=y|VN,AG=h|A3,AH=b|j,AI=s|r,AJ=i|A2,AK=q|A8,AL=l|VO,AM=n|A9,AN=UN|A0,AO=UO|AC,AP=A1|A5,AQ=A4|AJ,AR=g|A1,AS=g|AI,AT=b|UQ,AU=i|A8,AV=q|AP,AW=n|e,AX=t|A4,AY=t|AF,AZ=r|A5,Aa=p|A9,Ab=e|x,Ac=W|AE,Ad=V|AK,Ae=A5|AG,Af=A7|AT,Ag=AA|AD,Ah=AA|AZ,Ai=AH|AX,f0=c|Z|UN|A6|Ai,f1=e|QO|VN|A0|Ah,f2=Y|A6|AF|Ah,f3=s|X|AN|Ai,f4=v|V|a|A2|AN|AS,f5=f|W|AV|AY,f6=f|AI|AN|AU,f7=h|x|AD|AR|AY,f8=X|a|AO|Ag,f9=z|Y|A1|A3|AH|AL,fA=f|A6|AL|Ad,fB=g|AO|Ac,fC=AL|AQ|AR,fD=f|x|AO|Ae,fE=VP|A6|AB|Ac,fF=UP|AM|Ad,fG=UP|AB|AG|AP,fH=VP|x|AM|AQ,fI=c|AM|Af,fJ=w|VQ|AB|AV|Ab,fK=P|c|j|E|a|AB|AK,fL=N|J|l|k|AE|AW,fM=VN|A6|AS|AU,fN=f|VO|a|AC|AQ,fO=VP|a|Aa|Ae,fP=m|A6|AW|Af,fQ=Aa|Ab|Ag;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ)==0u){u32 _w=0u;CP(f0,f1,0x96ca373b)CP(f2,f3,0xd81d297a)CP(f4,f5,0x45b315f8)CP(f6,f7,0x47bfd4dd)CP(f8,f9,0xcb7891c5)CP(fA,fB,0x56d6ad47)CP(fC,fD,0x54da6c62)CP(fE,fF,0x1801b306)CP(fG,fH,0x1a0d7223)CP(fI,fJ,0x87a34ea1)CP(fK,fL,0x16559d0e)C(fM,0xed157e77)C(fN,0xfe70c6c8)C(fO,0xb0a7d889)C(fP,0x2d09e40b)C(fQ,0x8f1003b)if(_w)inc_p2_s2c_hi();}}
G1(0x1000u)u32 A0=P|J,A1=N|E,A2=d|z,A3=v|b,A4=QK|a,A5=d|v,A6=g|s,A7=q|A0,A8=PK|a,A9=y|f,AA=b|z,AB=r|A1,AC=M|A9,AD=h|A3,AE=A|A6,AF=i|PK,AG=q|A1,AH=r|A0,AI=l|QK,AJ=m|UO,AK=p|A8,AL=UN|A2,AM=VN|A3,AN=P|VL,AO=P|AC,AP=L|UL,AQ=g|AA,AR=h|f,AS=N|AD,AT=I|AE,AU=i|QK,AV=l|VO,AW=n|AI,AX=c|k,AY=j|e,AZ=j|A4,Aa=m|AK,Ab=k|PK,Ac=PK|V,Ad=Y|AG,Ae=W|A4,Af=QK|A7,Ag=X|AH,Ah=VM|AE,Ai=VO|A2,Aj=x|AF,Ak=A2|AF,Al=A2|AU,Am=A3|A7,An=A5|AV,f0=N|QM|UL|A5|AX|Aa,f1=PM|AA|AN|AW|AY,f2=VL|A8|AS|AT,f3=AO|AP|Al,f4=A4|AC|AP|AS,f5=AN|AT|Ak,f6=E|UM|A8|AD|AO,f7=N|J|Ah|Al,f8=A0|A4|AD|Ah,f9=UM|A1|AC|Ak,fA=Z|A8|AB|AL|AX,fB=QO|AM|AY|Af,fC=y|AM|AZ|Ad,fD=s|AL|Ab|Ag,fE=A6|A7|AL|Ae,fF=A9|AB|AM|Ac,fG=s|UN|A5|AR|Af,fH=y|VN|AB|AQ|Aj,fI=AA|AJ|AZ|Ag,fJ=Ab|Ad|An,fK=f|AB|Ae|An,fL=A7|AJ|AQ|Ac,fM=g|h|AB|AI|Ai,fN=f|AJ|Aj|Am,fO=V|VP|AA|AG|Aa,fP=W|UP|A5|AH|AW,fQ=h|VN|A4|A5|A6|AG,fR=m|A4|AH|AR|Ai,fS=i|l|VP|AK|Am;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x8262fa29)CP(f2,f3,0x11cba7c5)CP(f4,f5,0x8231b54f)CP(f6,f7,0x824b5d9a)CP(f8,f9,0x11b14f10)CP(fA,fB,0x287b8c9)CP(fC,fD,0x4c50a688)CP(fE,fF,0xd1fe9a0a)CP(fG,fH,0xd3f25b2f)CP(fI,fJ,0x5f351e37)CP(fK,fL,0xc29b22b5)CP(fM,fN,0xc097e390)CP(fO,fP,0x8c4c3cf4)C(fQ,0x7958f185)C(fR,0x6a3d493a)C(fS,0x24ea577b)if(_w)inc_p2_s2c_hi();}}
G1(0x2000u)u32 A0=P|z,A1=v|N,A2=d|PL,A3=b|QL,A4=K|a,A5=P|v,A6=N|z,A7=q|m,A8=l|r,A9=d|QL,AA=y|F,AB=g|s,AC=b|e,AD=d|n,AE=K|A1,AF=M|VM,AG=h|f,AH=F|k,AI=F|A7,AJ=A|A2,AK=i|A0,AL=J|A0,AM=j|AC,AN=E|p,AO=QK|x,AP=UM|A3,AQ=A4|A5,AR=M|AA,AS=g|UO,AT=h|b,AU=h|VP,AV=s|AJ,AW=f|A9,AX=i|UP,AY=q|l,AZ=q|UN,Aa=n|A2,Ab=c|a,Ac=r|m,Ad=r|VN,Ae=e|a,Af=PK|VQ,Ag=PL|AT,Ah=UM|AH,Ai=VO|A8,Aj=A1|AN,Ak=A3|AG,Al=A4|AB,Am=A8|AL,An=AA|Ad,Ao=AD|Af,Ap=AF|AQ,Aq=AI|AS,Ar=AO|Am,As=AP|AR,f0=b|PK|A7|AX|Aj,f1=AD|AU|Ar,f2=c|AL|AY|Ao,f3=UQ|AC|AO|Ac|Aj,f4=d|k|QK|A5|AN|Ab|Ac,f5=J|n|PK|A6|AM|AY,f6=QN|VM|A1|AH|Aa|Ae,f7=K|c|j|p|PN|A0|AP,f8=A|Z|A0|A9|Ab|Ah,f9=PL|QO|AE|AF|AM,fA=y|j|Y|A3|Ap,fB=X|A6|AV|Ah,fC=W|VM|A6|AJ|Al,fD=f|V|A5|As,fE=VM|AE|AG|AV,fF=g|x|AK|As,fG=a|A1|Ak|An,fH=K|A2|AB|AK|AZ,fI=A1|AZ|Ag|Al,fJ=AK|AW|An,fK=a|A0|Ag|Aq,fL=i|AE|AW|Ai,fM=A0|A4|Ai|Ak,fN=i|A1|A2|Aq,fO=A8|AQ|AX|Aa,fP=p|A3|A6|AI|AU,fQ=E|A6|A7|Ae|Ao,fR=p|AM|Ar,fS=h|A9|AB|Ap;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0x8e40fdd1)CP(f2,f3,0x13eec153)CP(f4,f5,0x821812fc)CP(f6,f7,0x5190a106)CP(f8,f9,0x42f519b9)CP(fA,fB,0xc2207f8)CP(fC,fD,0x918c3b7a)CP(fE,fF,0x9380fa5f)CP(fG,fH,0xc239fcea)CP(fI,fJ,0x51c3ee60)CP(fK,fL,0xd15c4455)CP(fM,fN,0x42a656df)CP(fO,fP,0x9f8b5a14)C(fQ,0xb9446bf9)C(fR,0x9cbc8fc9)C(fS,0x392a50f5)if(_w)inc_p2_s2c_hi();}}
G1(0x4000u)u32 A0=b|a,A1=d|v,A2=K|m,A3=l|n,A4=P|F,A5=N|z,A6=Q|QM,A7=S|PM,A8=p|A2,A9=v|k,AA=i|A1,AB=PL|A3,AC=g|A7,AD=h|A0,AE=f|A6,AF=q|A4,AG=r|QL,AH=e|A0,AI=UQ|A1,AJ=A8|AG,AK=P|K,AL=Q|PM,AM=h|b,AN=N|F,AO=F|A5,AP=c|p,AQ=a|AA,AR=d|z,AS=d|i,AT=P|AJ,AU=v|AD,AV=K|A5,AW=y|VN,AX=b|A9,AY=N|e,AZ=N|AL,Aa=z|VQ,Ab=z|AM,Ac=S|QM,Ad=s|UN,Ae=q|AB,Af=l|VO,Ag=n|A9,Ah=j|x,Ai=m|QL,Aj=m|A6,Ak=UO|A2,Al=UP|A3,Am=VP|A8,An=A0|AP,Ao=A3|A7,Ap=AB|AF,Aq=AC|Ad,Ar=AC|Ak,As=AE|AW,At=AE|Af,Au=AF|Ai,Av=AH|Ag,Aw=AR|Ah,Ax=Ac|Al,f0=p|VP|AQ|Au,f1=r|UP|AB|AM|AV,f2=c|VQ|A0|A5|AJ,f3=e|AI|Ap,f4=VQ|AH|AO|Ae,f5=c|AI|AT,f6=AJ|AX|AY,f7=c|Ap|Aw,f8=c|AN|AX|Ae,f9=e|AT|Aw,fA=A4|AU|Aq,fB=AS|AV|As,fC=AK|AU|As,fD=AO|AS|Aq,fE=AD|AO|At,fF=P|AA|Ar,fG=A5|AD|Ar,fH=A4|AA|At,fI=AQ|AZ|Am,fJ=A4|Ab|Ax,fK=AN|AQ|Ax,fL=P|AL|Ab|Am,fM=AH|AK|Aa|Ao,fN=AI|AN|AP|Aj,fO=A4|Aa|Aj|An,fP=K|AI|AY|Ao,fQ=l|r|PL|A9|AK|An,fR=Au|Av,fS=A2|AZ|Av;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP&fQ&fR&fS)==0u){u32 _w=0u;CP(f0,f1,0xc71489e)CP(f2,f3,0x2256696)CP(f4,f5,0x91df741c)CP(f6,f7,0x29a7b3)CP(f8,f9,0x93d3b539)CP(fA,fB,0x51b906b5)CP(fC,fD,0xc243143f)CP(fE,fF,0x42dcbe0a)CP(fG,fH,0xd126ac80)CP(fI,fJ,0xc0ba04b)CP(fK,fL,0x9ff1b2c1)CP(fM,fN,0x91a59cc9)CP(fO,fP,0x25f8e43)C(fQ,0xaa830d19)C(fR,0x39791f93)C(fS,0x3903f746)if(_w)inc_p2_s2c_hi();}}
G1(0x8000u)u32 A0=P|Q,A1=N|S,A2=b|F,A3=K|I,A4=d|z,A5=v|A2,A6=L|QN,A7=PN|A0,A8=a|A1,A9=d|v,AA=z|A2,AB=n|c,AC=p|A4,AD=QN|A3,AE=b|AB,AF=F|AC,AG=i|A5,AH=j|x,AI=PN|UO,AJ=VO|A0,AK=a|AD,AL=A1|A4,AM=A3|A7,AN=P|S,AO=v|AE,AP=K|l,AQ=Q|N,AR=L|UP,AS=I|Z,AT=n|A6,AU=c|p,AV=m|e,AW=k|QM,AX=k|A9,AY=PM|AP,AZ=W|A9,Aa=V|AA,Ab=VP|AS,Ac=VQ|AF,Ad=A0|A5,Ae=A3|AI,Af=A6|AJ,f0=k|AN|AO|AY,f1=QM|AF|AH|AQ|AV,f2=p|AV|AW|Ad,f3=AB|AH|AL|AY,f4=b|z|j|Y|AJ|AK,f5=L|F|X|A1|AI|AX,f6=g|A8|AZ|Ae,f7=f|Aa|Af,f8=h|f|AL|Ae,f9=g|x|AG|Af,fA=UP|A8|AT|Aa,fB=p|VP|AM|AZ,fC=VP|A1|AG|AT,fD=h|UP|x|AC|AM,fE=L|e|A7|Ac,fF=UQ|x|A1|AD|AO,fG=n|e|AK|AN|AX,fH=L|j|PN|AA|AQ|AU,fI=A|V|a|Ab|Ad,fJ=K|M|W|QO|AL|AR,fK=l|A5|A8|AU|AW,fL=g|h|UO|A0|A4|AK,fM=n|a|A7|AG|AR,fN=c|A6|A8|Ac,fO=z|AE|AH|AM,fP=M|i|A8|AA|Ab;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ&fK&fL&fM&fN&fO&fP)==0u){u32 _w=0u;CP(f0,f1,0x93a95dec)CP(f2,f3,0x534f66)CP(f4,f5,0x8cc74518)CP(f6,f7,0x1169799a)CP(f8,f9,0x1365b8bf)CP(fA,fB,0x5fbe67db)CP(fC,fD,0x5db2a6fe)CP(fE,fF,0xc01c9a7c)CP(fG,fH,0x51ea49d3)CP(fI,fJ,0x4cdbdf64)C(fK,0xaaf9e5cc)C(fL,0xb9cf1215)C(fM,0xf7180c54)C(fN,0x6ab630d6)C(fO,0x4f4ed4e6)C(fP,0xe47db4eb)if(_w)inc_p2_s2c_hi();}}
G1(0x10000u)u32 A0=F|I,A1=v|M,A2=K|L,A3=d|A0,A4=Q|b,A5=z|A,A6=N|A1,A7=P|s,A8=S|A2,A9=S|A3,AA=A2|A4,AB=P|e,AC=Q|a,AD=y|x,AE=N|A5,AF=A0|A4,AG=d|k,AH=v|A,AI=M|z,AJ=y|A6,AK=h|A6,AL=b|j,AM=f|V,AN=Z|x,AO=QO|VQ,AP=X|A7,AQ=X|AD,AR=UQ|AA,AS=A3|AC,AT=A7|A9,f0=P|i|Z|UP|A5|AF,f1=d|QO|VP|x|A8|AK,f2=c|A6|A9|AO,f3=A5|AB|AN|AR,f4=c|Z|A2|AC|AE|AG,f5=S|QO|A0|A1|AB|AL,f6=b|s|Y|UQ|A8|AE,f7=P|Q|VQ|A1|A3|AQ,f8=j|Y|a|AF|AJ,f9=A5|A8|AG|AP,fA=g|W|a|A5|AT,fB=AA|AJ|AM,fC=h|f|AH|AT,fD=g|N|i|AA|AD|AI,fE=AB|AH|AO|AS,fF=e|A6|A8|AL|AN,fG=a|AI|AP|AR,fH=k|A9|AE|AQ,fI=x|A1|A7|AF|AM,fJ=g|s|AK|AS;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF&fG&fH&fI&fJ)==0u){u32 _w=0u;CP(f0,f1,0x4ed71e41)CP(f2,f3,0xd37922c3)CP(f4,f5,0x428ff16c)CP(f6,f7,0x9dae3c82)CP(f8,f9,0xc58ef2d)CP(fA,fB,0x91f6d3af)CP(fC,fD,0x93fa128a)C(fE,0x79d38869)C(fF,0x5c2b6c59)C(fG,0x37049628)C(fH,0x12fc7218)C(fI,0x8f524e9a)C(fJ,0x3950b820)if(_w)inc_p2_s2c_hi();}}
g_p2_cv_s2g_lo=_gl;g_p2_cv_s2c_lo=_cl;g_p2_s2_hit=_ht;g_p2_s2_w1=_w1;}
#undef MP14S2
#undef MP15S1
#undef MP16
#undef CP
#undef C
#undef Z_VK
#undef G1
#undef G0
#undef B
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
g_sub_n_acc=0ULL;g_sub_n_lo10=0ULL;g_sub_n_s1=0ULL;g_sub_n_s2g_hi=0ULL;g_sub_n_s2c_hi=0ULL;g_sub_n_k1562=0ULL;g_sub_n_w17=0u;
#define SR(W,K) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(W),(K));
#define B0S(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);SR(wt,kv)}while(0)
for(u32 st=0u;st<R47_SUB_TOP&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;st++){
for(u32 so=0u;so<R47_SUB_OUT&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;so++){
for(u32 si=0u;si<R47_SUB_IN&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo10<R47_SUB_CAP_LO10&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k1562<R47_SUB_CAP_K1562;si++){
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
r47v5_p2k6_t P=prep_p2_k6_cv1(e_mid0,e_hi_seg,mode);
g_p2_cv_lo10=0u;g_p2_cv_s1=0u;g_p2_cv_s2g_lo=1u;g_p2_cv_s2g_hi=0u;g_p2_cv_s2c_lo=1u;g_p2_cv_s2c_hi=0u;g_p2_cv_k1562=0u;
for(u32 jo=0u;jo<256u;jo++){
u32 a0_lo=j_base+jo,e0_lo=(E_0+jo)&0xffffu,mj_lo=(AB^(AxB&a0_lo))&0xffffu,ch_lo=(Fv^(ExF&e0_lo))&0xffffu,p0_c=bool_S0_64(a0_lo)&0x3ffu,p1_c=bool_S1_64(e0_lo)&0x3ffu,w0_jo=w0_0+jo,K_sc_32=C_R+mj_lo+ch_lo-w0_jo,K_sc=K_sc_32&0x3ffu;
for(u32 uh=0u;(uh&16u)==0u;uh=bool_inc5(uh)){
u32 p0_u=bool_xor4_sh6(p0_c,uh),eu=bool_add4(P.e_hi_top4,uh);
u64 eq64=bool_r47_k6_lo10_step(P,p0_u,p1_c,K_sc,eu);
while(bool_ne64_0(eq64)){
u32 l=bool_ctz64_const(eq64);eq64=bool_clr_bit64(eq64,l);g_p2_cv_lo10=bool_inc19(g_p2_cv_lo10);
u32 el=bool_add6(P.e_hi_lo6,l),eu_l=bool_add4_c(eu,el>>6u),mem=bool_r47_lo10_rec_m6(l,el,eu_l,P.e_mid0,p0_u,p1_c,K_sc),mv=mem&63u,em_lo6=(mem>>6u)&63u,cA10=(mem>>12u)&1u,cB10=(mem>>13u)&1u,w_hi=(mv<<16u)|(l<<22u)|(uh<<28u),a0=a0_lo|w_hi,e0=e0_lo|(em_lo6<<16u)|((el&63u)<<22u)|(eu_l<<28u);
r47_r16_lo10_t ro=bool_r47_r16_lo10_hdr(a0,e0,w_hi,K_sc_32,AB,AxB,Fv,ExF,cA10,cB10);
gmask64_t gm=(ro.par0==0u)?bool_r47_s1_lo10_pb0(ro.R,ro.ws):bool_r47_s1_lo10_pb1(ro.R,ro.ws);
if(bool_ne32_0(gm.lo|gm.hi)){
g_p2_cv_s1=bool_inc19(g_p2_cv_s1);
if(ro.par0==0u)r47v5_s2_pb0(ro.R,ro.ws,gm);else r47v5_s2_pb1(ro.R,ro.ws,gm);
if(g_p2_s2_hit!=0u){
g_p2_cv_k1562=bool_inc19(g_p2_cv_k1562);
u32 w0_p=bool_add_hi16(w0_jo,w_hi);
if(bool_r47_w17_kill(a0,e0,ro.R,w0_p,g_p2_s2_w1,c_r_base,cv1.w[0],cv1.w[1],cv1.w[2],cv1.w[4],cv_a2_k2_h,w17_tgt)){
if(g_sub_n_w17<R47_SUB_CAP_W17){g_sub_n_w17++;if(confirm_candidate_r47(b0,cv1,w0_p,g_p2_s2_w1,w17_c))return 1u;}
}}}}}}
g_sub_n_lo10=g_sub_n_lo10+(u64)g_p2_cv_lo10;g_sub_n_s1=g_sub_n_s1+(u64)g_p2_cv_s1;g_sub_n_s2g_hi=g_sub_n_s2g_hi+(u64)g_p2_cv_s2g_hi;g_sub_n_s2c_hi=g_sub_n_s2c_hi+(u64)g_p2_cv_s2c_hi;g_sub_n_k1562=g_sub_n_k1562+(u64)g_p2_cv_k1562;
}}}
#undef B0S
#undef SR
return 0u;}
LOCAL_NOINLINE u32 run_window_r47(void){g_win_n_g1=0u;for(u32 sh=0u;sh<R47_P2_SUB_HI;sh++){for(u32 sl=0u;sl<R47_P2_SUB_LO;sl++){for(u32 sc_id=0u;sc_id<R47_P2_SUB_C;sc_id++){if(run_subwindow_r47(sh,sl,sc_id))return 1u;}}}return 0u;}
LOCAL_NOINLINE u32 phase2_online_r47(void){const u64 lim_hi=R47_G_WIN_HI,lim_lo=R47_G_WIN_LO;u64 hi=0ULL,lo=0ULL;while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){g_p2_win_hi=hi;g_p2_win_lo=lo;if(run_window_r47())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}return 0u;}
u32 r47_p10_v5_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_ncores=0u;g_p1_found_core=0u;g_r47_found=0u;
if(!preprocess_select_path_and_witness())return 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r47();}
```

---

## Appendix F: Phase-1 & Phase-2 Sub-Window Census Audit (`H8-phase1-window-cap-census`, Whole-Unit `B_det` Reserves)

- **1. Phase-1 `131,072`-Outer Census (`r47_v2_p1_tight.log`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`):** `u20/outer` mean `166,953.30` (`EB99_UCB=167,153.21 <= 170,000`); `u19/outer` mean `228,407.41` (`EB99_UCB=228,703.99 <= 233,000`); `eq19/outer` mean `0.252586`.
- **2. Phase-2 `2.35B`-Draw `lo10 + K = 1,562` Census (`r47_v5_p2_lo10_k1562_audit.log`, `72f4f2d77ac2e19b8430209be18bb4599d54dc90acf9721a5f66010f56c83226`):** `LO10/CV_1` mean `14,334.2 (Fano=0.506, max=14,689)`; `S1/CV_1` mean `13,797.2`; `S2G/CV_1` mean `51,075.8`; `S2C_HI/CV_1` mean `1,642.1 (e=1.718317)`; `K1562/CV_1` mean `2,448.1 (Fano=0.880, max=2,569, rat=1.000732)`.
- **3. Organizer-Run Census (`verify_r47_v5_h8_h10_census.py` — Enters No Bound):** `4,088` w21 calls (`2,143,289,344` leaves, `trips_det=0/256`, `eq8_kat_ok=256/256`) + `16,384` live `lo10+K=1,562` samples (`S1=15,807`, `K1562=2,800`). Trial 0: `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":217168,"u19_steps":293782,"eq19_hits":0,"lo10_samples":64,"mitm_s1_trigs":61,"mitm_k1562_trigs":12,"eq8_kat_ok":1,"trips_det":0,"complete":1}`.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, 100% Whole-Unit `B_det` Reserves)

### G.1 Whole-Unit `B_det` Reserve Lemma & Conditional-Mean First-Hit Qualification (`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1/2 sub-window (`2^42` units) runs with ZERO per-outer / per-`CV_1` caps (`0.00e+00` per-unit loss); every counter width (`bool_inc19/20/25/29/31`) strictly exceeds `B_det`. Conditioned on hitting unit `u*` (non-hit sibling mean `mu_cond <= mu/(1-m)`, `m <= 2^-174` under `H-PRG`), reserving `B_det` leaves sibling reserve `C_rem = C - B_det`:
- **Lemma G.1(1) (CP-Chernoff MGF Convexity, `0 <= Y_u <= B_det`):** `Pr[X^(-u*) >= C_rem] <= exp(-(C_rem/B_det)*ln(C_rem/mu_cond) + (C_rem - mu_cond)/B_det)`. All 10 bulk sub-window caps (`P1_SUB_U20_CAP_HI`: `exp(-3597)`, `P1_SUB_U19_CAP_HI`: `exp(-5025)`, `P1_CAP_EQ19`: `exp(-1327.3)`, `R47_SUB_CAP_ACC`: `exp(-2031)`, `R47_SUB_CAP_LO10`: `exp(-1.58e+05)`, `R47_SUB_CAP_S1`: `exp(-1.76e+05)`, `R47_SUB_CAP_S2G_HI`: `exp(-2.38e+04)`, `R47_SUB_CAP_S2C_HI`: `exp(-5743)`, `R47_SUB_CAP_K1562`: `exp(-9.26e+04)`, `R47_SUB_CAP_W17`: `exp(-1154)`) have exponents `>= 880` -> `0.00e+00`.
- **Lemma G.1(2) (`H4` Stage-Factor Markov):** `P1_CAP_EQ18=2^31` (`B_det=2^30, mu=256`) -> `<= 2^-22 = 2.39e-07` (`2x: 4.77e-07`); `P1_CAP_EQ17=2^31+1` (`B_det=2^31, mu<2^-23`) -> `<= 1.20e-07` (`2x: 2.39e-07`).

### G.2 Complete Table of All 14 Enforced Static Caps in `r47_p10_v5.c`
| Cap Constant | Limit `C` | `B_det` | `C_rem` | Bound Basis | `1x` | `2x` |
|---|---:|---:|---:|---|---:|---:|
| `P1_SUB_U20_CAP_HI` | `24,354,838,709,677,419` | `321,369,122` | `24,354,838,388,308,297` | G.1(1) `exp(-3597)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_U19_CAP_HI` | `33,387,096,774,193,548` | `328,292,286` | `33,387,096,445,901,262` | G.1(1) `exp(-5025)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ19` | `3,300,000,000,000` | `1,073,741,824` | `3,298,926,258,176` | G.1(1) `exp(-1327.3)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ18` | `2,147,483,648` | `1,073,741,824` | `1,073,741,824` | G.1(2) Markov `256/2^30` | `2.39e-07` | `4.77e-07` |
| `P1_CAP_EQ17` | `2,147,483,649` | `2,147,483,648` | `1` | G.1(2) Markov `<= 2^-23` | `1.20e-07` | `2.39e-07` |
| `R47_SUB_CAP_ACC` | `1,168,300,000,000` | `1` | `1,168,299,999,999` | G.1(1) `exp(-2031)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_LO10` | `16,785,000,000,000,000` | `262,144` | `16,784,999,999,737,856` | G.1(1) `exp(-1.58e+05)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S1` | `16,160,000,000,000,000` | `262,144` | `16,159,999,999,737,856` | G.1(1) `exp(-1.76e+05)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2G_HI` | `3,992,000,000,000,000` | `856,338` | `3,991,999,999,143,662` | G.1(1) `exp(-2.38e+04)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2C_HI` | `1,945,000,000,000,000` | `27,297,929` | `1,944,999,972,702,071` | G.1(1) `exp(-5743)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_K1562` | `2,870,000,000,000,000` | `262,144` | `2,869,999,999,737,856` | G.1(1) `exp(-9.26e+04)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_W17` | `80,000,000` | `262,144` | `79,737,856` | G.1(1) `exp(-1154)` | `0.00e+00` | `0.00e+00` |
| `R47_CAP_G1` | `3` | `1` | `2` | Pairwise-`H1` Markov `E[G1]/3` | `1.57e-25` | `3.14e-25` |
| `R47_MAX_CORES` | `1` | `1` | — | Zero bank-fill loss (`H11`) | `0` | `0` |
| **Grand Fresh-Coin Cap-Loss** | **All 14 Caps** | **Whole-Unit** | — | **Sum (`mu_cond <= mu/(1-m)`)** | **`<= 3.58e-07`** | **`<= 7.16e-07`** |
