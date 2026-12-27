# SHA-256 R = 44 v11 (`R44-P8` `25b-CG` Floating-`W[19]` + Exact `17,920`-Word `F15_full` 3-Split `K_f = 1` Tree + RFC 9861 `TurboSHAKE128` + `bool_eval_outer_r44` + Whole-Block `9*B_det` + `M_max = 1`) — `174.055406168824` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r44-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_44 = 68699`, `N_44 = 76759`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 1709419208275532183283463630663578519205176241246099740014` gates, **`time_log2 = 174.055406168824`**, `preprocessing_log2 = 173.814997772970`, `online_log2 = 171.351663617189`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Track Frontier & Architectural Upgrade:** Track `sha256-r44-prefix-v1` nominal reference `sha256-r44-nominal-v2` (status `nominal-reference-only`). Beats prior scored R44 v8 (`174.100876`) by **`-0.045469` bits** (`-4.884366` b vs v1) with **ZERO generator-seeded block-of-outers structure and ZERO rekeying**: (i) per-outer independent RFC 9861 `TurboSHAKE128` (`Keccak-p[1600, 12]`, `D = 0x1F`, exhibited `bool_turboshake128_1344 = 74,624 g/block` -> `9` disjoint 148-bit outers = `8,291.56 g/out`, `256`-bit counter); (ii) exact **`17,920`-word `F15_full` (`C0 [8,192] U C1 [8,192] U C2 [1,024] U C3 [512] = 2.1875x` of `8,192`)** unified 3-split prefix-sharing `K_f = 1` `BitSlice-Unified v6` tree (`69` acyclic DFS nodes, `587,202,560` disjoint `(w17, w18)` pairs/outer, `48,862 g / 2^28-equiv`); (iii) pure 2-input combinational `bool_eval_outer_r44` (`14280 g` exact); (iv) whole-block `9*B_det` reserve at EVERY early & downstream cap with block-level first-hit `(1 - 9q)^-1` sibling bounds; (v) Booleanized Phase-2 `A3` (`M_max = 1`, zero Phase-2 RAM, zero unused-slot arrays).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 77767354814984849593466880` (`P1_N_SUB = 17592186044416` x `P1_SUB_BLKS = 1099511627776` TurboSHAKE128 blocks -> `SUB_P1_OUT = 9895604649984` outers/sub-win, `WIN_P1_OUT = 9 * 2^84 = 174085318024506601157689344` independent outers/win, `B_WIN_P1 = 18607203795047896672997949248032` g/win = `106,885.54` g/outer = `48,861.96` g/`2^28`-equiv, `B_PRE = 1447033019644222413786549960027809081631496253795897180160` g); `R44_G_WIN = 1150278068121709257731853455764488192` (`2^52` draws/win, `B_WIN_P2_TOT = 228106747318724907304` g/win = `50,649.87` g/draw, `B_ONLINE = 262386188631309769496913670635769437573679987450202554368` g, `target_compressions = 6 * 1150278068121709257731853455764488192` @ `N_44 = 76759`); `top_level_dispatcher = 5230` g; `top_turboshake_init = 256` g; `0` rekeys. **256-Bit Counter Non-Wrap:** Total `turboshake128_block_1344()` calls = `1504318470978748256259732084287421495196784988782592 = 2^170.01 << 2^256` (`85.99` bits below `2^256`; zero wrap).
- **Exhibited C99 Binary & Memory Envelope:** `r44_p8_cg25_v11.c` (`253,791` B, SHA-256 `f93f929f3753f3a12772f04ec26b04b61f01c9deec7d9888e11662b4eb97054a`), compiled with `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (target `x86_64-linux-gnu`) under `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, `nm -u` EMPTY; unified peak **`471,581 B <= 1,048,576 B`** (`576,995 B` spare; `.text = 194,053 B`, `.bss = 269,520 B`, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `7,464 B`, regs `512 B`, Table 4.0).
- **Probability Space & Inclusion-Exclusion (`17,920`-Word `F15_full`, `M_max = 1`):** For fixed target `sha256-r44-prefix-v1` (`75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`), `r44_p8_cg25_v11_attack(coins0..coins7)` receives 256 fresh uniform random bits expanded via RFC 9861 `TurboSHAKE128` (`H1-b0-uniform-cv1`). Each independent outer tests `587,202,560` disjoint pairs across 4 disjoint `F15_full` cosets `C0..C3` (`280` distinct `ctz(dW12)==4` differences; exact `2^32` `|Im(ds0)|/2^32`: `C0=0.0414`, `C1=0.0467 [+12.8%]`, `C2=0.0411`, `C3=0.033`; `31.46M`-outer census confirms identical per-word `eq17` & `lo11` rates across all 5 branches and `0/31,457,286` cross-coset `f16` overlaps). By Inclusion-Exclusion (`Pr(E_t) >= sum_c Pr(E_{t,c}) - sum_{c<c'} Pr(E_{t,c} n E_{t,c'})`, pairwise cross-coset core overlap `<= 2^-200 << 2^-174`), `p_outer >= 2^-173.958201` (keeping FULL `+1.000000 b` `rho_chain_eff >= 0.50` reserve; further `+0.129 b` cushion). Exact monotone `M_max = 1` Binomial gives `P(N >= 1) >= 1 - exp(-0.582000) = 0.441220`, yielding 99.0% LCBs after `-8e-5` cap deduction: `p_os99_288 = 0.416914`, `p_os99_strat = 0.405025`, `p_eb99_bg1 = 0.415607`, cohorts `[0.406243, 0.405043, 0.403789]` (all `> 0.403 >> 0.39`).

## 2. Exact Direct Gate Components & Boolean Circuit Lowering
- `p1_ctrl_wb_frame_direct` = `77767354814984849593466880` * `3994923830878870079484694223199` = `3 * 410748523597858710060241045908 (dc) + 3 * 838168431656267144382314100928 (wb) + 248172965116492516157028782691 (frames)` g/win (all 69 DFS nodes strictly `K_f = 1 -> 3 g/call`).
- `p1_bool_turboshake128` = `77767354814984849593466880` * `1443438099172100820573240991744` = `19342813292936599761112256 * 74624` g/win (RFC 9861 `TurboSHAKE128`, 1 call -> 9 disjoint 148-bit outers = `8,291.56 g/out`).
- `p1_bool_eval_outer` = `77767354814984849593466880` * `2485938341389954264531803832320` = `174085318024506601157689344 * (22*64 + 65*154 + 846 + 63*32) = 174085318024506601157689344 * 14280` g/win.
- `p1_bool_v6_quad` = `77767354814984849593466880` * `1737932063038983384796246310912` = `11742784209722860708082745344 * 148` g/win.
- `p1_bool_v6_pair17` = `77767354814984849593466880` * `2375371790392262276258184822784` = `20477343020622950657398145024 * (54 + 1 + 3 + 3 + 22 + 31 + 2 [bool_chk_c15]) = 20477343020622950657398145024 * 116` g/win.
- `p1_bool_v6_pair18` = `77767354814984849593466880` * `3626206506156596035934828363776` = `27061242583258179372647972864 * 134` g/win.
- `p1_bool_v6_ex1` = `77767354814984849593466880` * `2277592936206765678704008888320` = `21691361297207292178133417984 * 105` g/win.
- `p1_bool_v6_inc_hi` = `77767354814984849593466880` * `274665262763191763154621169664` = `782852280648174294498541568 * 31 [inc17] + (1365156201374846957786234880 + 1804082838883862205469556736) * 53 [inc28] + 1446090753147136392501919744 * 57 [inc30]` g/win.
- `p1_bool_v6_leaf_lo11` = `77767354814984849593466880` * `55524304996349695915066392576` = `25249797633628783954100224 * (2*64 + 2*64 + 1943) = 25249797633628783954100224 * 2199` g/win.
- `p2_ctrl_wb_frame_direct` = `1150278068121709257731853455764488192` * `925120287530778594` = `3 * 18022438688391177 (dc) + 3 * 290332642388238784 (wb) + 55044300888711 (frames)` g/win.
- `p2_bool_turboshake128` = `1150278068121709257731853455764488192` * `5128122231947264` = `68719476736 * 74624` g/win.
- `p2_bool_a3_sweep` = `1150278068121709257731853455764488192` * `36677315365305319424` = `4503599627370496 * (3*108 + 24*54 + 12*61 + 29*64 + 30*64 + 2016) = 4503599627370496 * 8144` g/win.
- `top_level_dispatcher` = `5230` gates (Table 2.2).

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`5,230` Gates) & One-Time `turboshake128_init_coins`
| Lowered Operation | Circuit Basis | Gates |
|---|---|---:|
| `turboshake128_init_coins(coins0..7)` | `K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512` | `1539` |
| `g_ncores=0u; g_r44_found=0u; call phase1_collect_routeB_cores(); if(!ret_p1) return 0u; return phase2_online_r44();` | `96+96+99+162+198` | `651` |
| `phase1_collect_routeB_cores` (192b) & `phase2_online_r44` (128b) loop init/exit/return | `576+1022+320+384+639+99` | `3040` |
| **Total `top_level_dispatcher`** | `1539 + 651 + 3040 = 5230` | **`5230`** |
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.

### Table 2.1: Per-Operation 2-Input Boolean Circuit Lowering (Verified in `kat_r44_v11_prod.c` & `verify_r44_v11_kat.py`)
| Primitive | Exact Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT`/const shift = 0 g) | Gates |
|---|---|---:|
| `bool_turboshake128_1344` / `unpack_0..8` | R0 (`4224`, 17 const lanes folded) + 11x `6400` / wire-tap 9x148b | **`74,624 / 0`** |
| `bool_eval_outer_r44` | `22*64 [S0/S1] + 65*154 [var add/sub32] + 846 [14x const] + 63*32` | **`14280`** |
| `pre18_chk / dual / qctx / dual_q / p18ctx / chk1_p18 / carry / chk_c15` | BitSlice-Unified v6 + `cond15_split` 2-gate branch check | **`22/28/6/25/5/20/54/2`** |
| `f16_lo11_8pfx` / `lfsr4` / `eq4_1` / `inc17,28,30` | 8-prefix 11b filter / LFSR / non-wrapping `9*B_det` ripples | **`1943 / 1 / 3 / 31,53,57`** |
| Phase-2 `A3` (`u16`/`s1`/`s0`/`S0`/`S1`/`34x K`) | `3*108 + 24*54 + 12*61 + 29*64 + 30*64 + 2016` | **`8144`/draw** |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58/73/78)
### Table 3.1: Phase-1 Per-`9 * 2^84`-Outer Window (`B_WIN_P1 = 18607203795047896672997949248032` g/win = `106,885.54` g/out = `48,861.96` g/`2^28`-equiv)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `20` | `2240` | `0` | `14461` |
| `D0_p1_sub_loop` | `17592186044416` | `7` | `1024` | `0` | `66023474224693248` |
| `D0a_p1_turboshake128` | `19342813292936599761112256` | `2` | `1600` | `74624` | `1570539725319987217603509625920` |
| `D1_blk_loop` | `19342813113834066795298816` | `11` | `1024` | `0` | `126482654951360962774458957824` |
| `D1_eval_outer` | `174085318024506601157689344` | `0` | `800` | `14280` | `2903743104648770107310258257920` |
| `D2_v6_quad` | `11742784209722860708082745344` | `11` | `10` | `148` | `2477727468251523609405459267584` |
| `D2_v6_pair17` | `20477343020622950657398145024` | `5` | `6` | `116` | `3051124110072819647952323608576` |
| `D2_v6_pair18` | `27061242583258179372647972864` | `5` | `6` | `134` | `4519227511404115955232211468288` |
| `D2_v6_ex1` | `21691361297207292178133417984` | `2` | `4` | `105` | `2668037439556496937910410412032` |
| `D2_v6_inc_hi17` | `782852280648174294498541568` | `0` | `17` | `31` | `64193887013150292148880408576` |
| `D2_v6_inc_hi28_p17` | `1365156201374846957786234880` | `0` | `28` | `53` | `187026399588354033216714178560` |
| `D2_v6_inc_hi28_p18` | `1804082838883862205469556736` | `0` | `28` | `53` | `247159348927089122149329272832` |
| `D2_v6_inc_hi30` | `1446090753147136392501919744` | `0` | `30` | `57` | `212575340712629049697782202368` |
| `D3a_eq17_lo11` | `25249797633628783954100224` | `4` | `384` | `2199` | `228889415548844926543918530560` |
| `D3b_f16_full32` | `191487831962633554100224` | `44` | `1792` | `0` | `10835147483773657025207074816` |
| `D5_close_eq15` | `179102532965813440` | `4194368` | `8389632` | `0` | `20804758401615775619087819520` |
| `D6_ext14_r14` | `4525246262542336` | `4194368` | `8388608` | `0` | `492056232094324105437773824` |
| `D7_rch_exact_r13_10` | `7274368929366016` | `17180000272` | `412321054976` | `0` | `60893238301354897744251060224` |
| `D8_find_f9_exact` | `1818592232341504` | `8589934656` | `137438954496` | `0` | `9279223517357616927455838208` |

| Function | `K_f` | `W_a` | `W_r` | Calls / Win | g/Call | Total Frame g |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_* (69 stages, K_f=1 each)` | `1` | `128` | `0` | `80972731110811282916262281216` | `3` | `242918193332433848748786843648` |
| `eq17_leaf_v10` | `5` | `0` | `0` | `25249797633628783954100224` | `15` | `378746964504431759311503360` |
| `eq17_leaf_full32` | `1` | `0` | `0` | `191487831962633554100224` | `3` | `574463495887900662300672` |
| `phase1_eval_outer` | `9` | `0` | `0` | `174085318024506601157689344` | `27` | `4700303586661678231257612288` |
| `phase1_run_subwindow` | `1` | `0` | `0` | `17592186044416` | `3` | `52776558133248` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `733783077560937663680` | `1446` | `1061050330153115861681280` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `183627779228355776` | `1926` | `353667102793813224576` |
| `find_rch_exact` | `4` | `288` | `96` | `7274368929366016` | `3756` | `27322529698698756096` |
| `find_f9_wit` | `1` | `96` | `96` | `1818592232341504` | `291` | `529210339611377664` |
| `verify_phase1_core_r44` | `1` | `192` | `32` | `1818592232341504` | `99` | `180040631001808896` |
| `phase1_close_f16_survivor` | `1` | `0` | `32` | `179102532965813440` | `99` | `17731150763615530560` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `19342813292936599761112256` | `9` | `174085319636429397850010304` |

| Ledger Category | Count / Win | Cap (g) | Gates / Win |
|---|---:|---:|---:|
| `p1_int32_add` | `137537656060819334591465232` | `154` | `21180799033366177527085645728` |
| `p1_int32_and` | `554857115493746411530714880` | `32` | `17755427695799885168982876160` |
| `p1_int32_equal` | `87399649731377191998717968` | `63` | `5506177933076763095919231984` |
| `p1_int32_or` | `148129108389644350457982976` | `32` | `4740131468468619214655455232` |
| `p1_int32_select` | `11054161534953599059503104` | `96` | `1061199507355545509712297984` |
| `p1_int32_subtract` | `963484721240241446802423296` | `154` | `148376647070997182807573187584` |
| `p1_int32_ucompare` | `43700307188917271580217744` | `125` | `5462538398614658947527218000` |
| `p1_int32_xor` | `358616958075923352077385344` | `32` | `11475742658429547266476331008` |
| `p1_int64_add` | `180376012682512586822857475` | `314` | `56638067982308952262377247150` |
| `p1_int64_and` | `38873574947240699789668736` | `64` | `2487908796623404786538799104` |
| `p1_int64_equal` | `58799370450532684301440964` | `127` | `7467520047217650906283002428` |
| `p1_int64_or` | `258426793346962127466496` | `64` | `16539314774205576157855744` |
| `p1_int64_select` | `187942485278564960059392` | `192` | `36084957173484472331403264` |
| `p1_int64_ucompare` | `154935460614766096421067139` | `253` | `39198671535535822394529986167` |
| `p1_mem_r32_ab13` | `733748782908373204992` | `786336` | `576973082957038552520589312` |
| `p1_mem_r64_ab6` | `770202848362038616181120` | `12096` | `9316373653787219101326827520` |
| `p1_mem_r8_ab6` | `770190728928609544699904` | `1512` | `1164528382140057631586254848` |
| `p1_mem_w32_ab13` | `733748782908373204992` | `802814` | `589063795401802726192447488` |
| `p1_mem_w64_ab6` | `12119433429071481216` | `12414` | `150450646588493367815424` |
| `p1_mem_w8_ab6` | `1540381641484998317755584` | `1662` | `2560114288148067204109780608` |

### Table 3.3B: Complete `.bss` Bank-to-Row Mapping (Class-73)
| Static `.bss` Bank | `(w, ab)` | Ledger Row(s) |
|---|---|---|
| `g_r15_r14_union[8192]` | `w=32, ab=13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `g_ext_reach[64]`, `g_ext_valid[64]`, `g_ext_stk_su[64]` | `w=64/8, ab=6` | `p1_mem_{r,w}64_ab6`, `p1_mem_{r,w}8_ab6` |
| `g_r44_out_m0[128]`, `g_r44_out_m1[128]` | literal offsets | `p2_ctrl_wb_frame_direct` |

### Table 3.4: Phase-2 Per-`2^52`-Draw Window (`M_max = 1`, Zero Phase-2 RAM, Zero Dummy Slots, `B_WIN_P2_TOT = 228106747318724907304` g/win)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `137439084550` | `4398050705664` | `0` | `32779229858659` |
| `A2_s15_hoist_preload` | `68719476736` | `1` | `3840` | `0` | `2837908230766592` |
| `A2a_p2_turboshake128` | `68719476736` | `2` | `1600` | `74624` | `5579677913579520` |
| `A3_sweep_r15_43` | `4503599627370496` | `4` | `64` | `8144` | `228075795928924028928` |
| `A4a_confirm_w16_sg_wc` | `549755813888` | `14` | `3136` | `0` | `22445980125233152` |
| `A4b_confirm_out_wc` | `3` | `1` | `8256` | `0` | `91188` |

| Function | `K_f` | `W_a` | `W_r` | Calls / Win | g/Call | Total Frame g |
|---|---:|---:|---:|---:|---:|---:|
| `compress44_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r44` | `1` | `768` | `32` | `549755813888` | `99` | `54425825574912` |
| `run_window_r44` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `68719476736` | `9` | `618475290624` |

| Ledger Category | Count / Win | Cap (g) | Gates / Win |
|---|---:|---:|---:|
| `p2_int32_add` | `1035895740418818151` | `154` | `159527944024497995254` |
| `p2_int32_and` | `405371245463339008` | `32` | `12971879854826848256` |
| `p2_int32_equal` | `4504149383184384` | `63` | `283761411140616192` |
| `p2_int32_not_equal` | `6047313952771` | `63` | `380980779024573` |
| `p2_int32_or` | `9029189487296533` | `32` | `288934063593489056` |
| `p2_int32_subtract` | `22542187392663552` | `154` | `3471496858470187008` |
| `p2_int32_ucompare` | `9007955169116161` | `125` | `1125994396139520125` |
| `p2_int32_xor` | `400895958260383768` | `32` | `12828670664332280576` |
| `p2_int64_add` | `274877906946` | `314` | `86311662781044` |
| `p2_int64_and` | `137438953472` | `64` | `8796093022208` |
| `p2_int64_equal` | `206158430210` | `127` | `26182120636670` |
| `p2_int64_ucompare` | `2` | `253` | `506` |
| `target_compressions` (`compress44_reg`, disjoint Class-78) | `6` (`6 * 1150278068121709257731853455764488192`) | `76759` | `460554` |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Whole-Block `9*B_det` H8 / H10 Enumeration
- **Auditable Compiled ELF (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, target `x86_64-linux-gnu`, `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r44_p8_cg25_v11.c -o r44_p8_cg25_v11.o`):** `.text = 194053` B, `.bss = 269520` B (static sum `268452` B across `37` globals + `1068` B align), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak stack `7464` B, regs `512` B -> **total `471581` B `<= 1,048,576` B (`576995` B spare)**; `nm -u` EMPTY.

### Table 4.0: Per-Bank `.bss` & `.su` Stack Breakdown
| Component | Geometry | Bytes |
|---|---|---:|
| Static `.bss` bank (`1` x `8192` x `32` B) | `1 * 262144` B | `262144` |
| Static `.bss` bank (`3` x `64` x `32` B) | `3 * 2048` B | `6144` |
| Static `.bss` bank (`25` x `1` x `4` B) | `25 * 4` B | `100` |
| Static `.bss` bank (`8` x `1` x `8` B) | `8 * 8` B | `64` |
| `.bss` align + `.text` + `.note.gnu.property` | `1068 + 194053 + 32` | `195153` |
| Peak stack + 512 B margin + 512 B regs (top `.su`: `eq17_leaf_v10=824`, `phase1_close_f16_survivor=792`, `run_window_r44=544`, `confirm_candidate_r44=512`, `eq17_leaf_full32=320`, `dfs_D0_b24=256`) | Exact `.su` max path | `7976` |
| **Unified Peak RAM (`memory_log2_bytes = 20`)** | **`576995` B spare** | **`471581`** |

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^40 = 9,895,604,649,984` Outers) Whole-Block `9*B_det` & `31,457,286`-Outer Synced `17,920`-Word H8 Census
`phase1_run_subwindow()` checks `P1_SUB_STOP()` once per 9-outer `TurboSHAKE128` block; all 9 outers run 100% uncapped with non-wrapping `bool_inc17/28/30` (`> ceil(9*B_det/15)`) and `u64` `g_win_eq17`/`g_win_f16_lo11`. Under block-level first-hit conditioning (`m_block = Pr(any hit in 9-outer block) <= 9q`, `E[Y_b | non-hit] <= E[Y_b] / (1 - 9q)`, `Var(Y_b | non-hit) <= Var(Y_b) / (1 - 9q)` across all `P1_SUB_BLKS - 1` earlier non-hitting 9-outer blocks), `10x`-var Chebyshev sums to `5.918e-07`.
| Counter | Macro | Stride | `9*B_det` | Mean/Out | SD/Out | `P1_SUB_CAP` | `W_eff` / Sub-Win | Block First-Hit Cheb |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `quad` | `P1_SUB_CAP_Q_HI` | `15` | `1425357` | `66.987305` | `81.035484` | `44500000000000` | `44500000095023` (`667500001425359`) | `3.965e-08` |
| `pair17` | `P1_SUB_CAP_P17_HI` | `15` | `2186477712` | `116.779615` | `189.635008` | `77600000000000` | `77600145765180` (`1164002186477714`) | `7.146e-08` |
| `pair18` | `P1_SUB_CAP_P18_HI` | `15` | `3547054080` | `154.367767` | `213.559254` | `102550000000000` | `102550236470271` (`1538253547054079`) | `5.355e-08` |
| `ex1` | `P1_SUB_CAP_EX1_HI` | `15` | `11135878272` | `123.725343` | `215.537784` | `82200000000000` | `82200742391884` (`1233011135878274`) | `9.013e-08` |
| `eq17` | `P1_SUB_CAP_EQ17` | `1` | `5284823040` | `0.136444` | `2.200894` | `1430000000000` | `1435284823039` (`1435284823039`) | `1.160e-07` |
| `f16_lo11` | `P1_SUB_CAP_F16_LO11` | `1` | `5284823040` | `0.000456` | `0.038547` | `5600000000` | `10884823039` (`10884823039`) | `2.210e-07` |

### Table 4.2: Complete Per-Cap Quantitative `H10` & Phase-2 Cap-Loss Derivation (Whole-Block `9*B_det` + Block First-Hit `(1 - 9q)^-1`)
Reserving full `9*B_det` at EVERY downstream cap (`F16: 9*587,202,560`, `EQ14: 9*4096*587,202,560`, `R13: 9*131072*587,202,560`, `R12=R11=R10=F9=R13` pathwise non-binding) guarantees no cap fires inside the 9-outer block containing the first hitting outer `t*` whenever preceding blocks stay below `C - 9*B_det = C_rem`. Under declared H4 conditional stage-factor first-moment premises scaled by `2.1875x` (`E[F16/outer]=2.1875*2^-31`, `E[EQ14/outer]<=2.1875*2^-41.755`, `E[R13/outer]<=2.1875*2^-56.708`, exercised live with exact per-stage counts in complete-outer experiment `r44-v11-h8-h10-live-regen`), bounded `[0, 9*B_det]` Block First-Hit Bernstein gives `expo(F16)=1672.1` (`<1e-200`), `expo(EQ14)=285.0` (`<1e-100`), and Markov gives `R13 <= 2.873e-06`. Total budget **`5.376e-06 << 8.000e-05`** (`2x` stress `1.075e-05 < 8.000e-05`).
| Cap Constant | Exact Limit (`9*B_det + C_rem`) | Bound Basis | Analytic Tail | `2x` Stress |
|---|---:|---|---:|---:|
| `P1_SUB_CAP_*` (6 counters) | Table 4.1 | `31.46M`-outer census + `9*B_det` + `10x`-var Block First-Hit Cheb | `5.918e-07` | `1.184e-06` |
| `P1_CAP_F16` | `179,102,532,965,813,440` (`5,284,823,040 + 179,102,527,680,990,400`) | Bounded Block First-Hit Bernstein (`mu_sib=1.773e+17`, `expo=1672.1`) | `0.000e+00` | `0.000e+00` |
| `P1_CAP_EQ14` | `4,525,246,262,542,336` (`21,646,635,171,840 + 2^52`) | Bounded Block First-Hit Bernstein (`mu_sib<=1.026e+14`, `expo=285.0`) | `1.636e-124` | `3.271e-124` |
| `P1_CAP_R13` (`R12..F9` non-binding) | `1,818,592,232,341,504` (`692,692,325,498,880 + 2^50`) | Block First-Hit Markov (`mu_sib<=3.235e+09` / `2^50`); child caps `0.00e+00` | `2.873e-06` | `5.747e-06` |
| `find_rch_exact` / `find_f9_wit` / `P1_OUT_CAP_HOST` | Full `2^32` / `4,096` | Zero-RAM exact (`0.0000e+00`) + Markov `3.725e-09` | `3.725e-09` | `7.450e-09` |
| `R44_MAX_CORES=1` / `R44_CAP_W16=8` / `R44_CAP_G1=3` | `M_max=1` (`0` dummy slots) | Structural zero (`0`) + Pairwise-H1 Markov `W16 <= 1.907e-06`, `G1 < 1e-27` | `1.907e-06` | `3.815e-06` |
| **TOTAL CAP-LOSS BUDGET** | **All P1 + P2 Caps** | **Exact unconditional-sibling total `<< EPS_CAP_TOTAL = 8.000e-05`** | **`5.376e-06`** | **`1.075e-05`** |

## 5. `25b-CG` Floating-`W[19]` 288-Core Panel, `17,920`-Word H4 Transfer Law & Sensitivity Tables
- **Pre-Committed 288-Core (`3 x 96`) `DEN = 2^35` Unmodified 44R FIPS-180-4 Panel (`COH_SEEDS = 0x202612274419C001 / C102 / C203`, SHA `864ed69918e8be8ee8cb7731305b869a44501f701cf549cab085fc58005cd74c`):** `R_mean = 13.954410` (`+3.802649` b), `F_29|44R = 4648/36680 = 0.126718`, ANOVA `F = 1.885296`, `TOST90 = 0.065233` b. **99.0% LCBs (`M_max = 1`, `lam = 0.582000`, `-8e-5`):** `p_os99_288 = 0.416914`, `p_os99_strat = 0.405025`, `p_eb99_bg1 = 0.415607`, cohorts `[0.406243, 0.405043, 0.403789]` (`>> 0.39`).
- **Phase-1 `17,920`-Word `F15_full` H4 Transfer Bound:** Base `174.087484 - log2(2.1875) = 172.958201 b/outer` (Inclusion-Exclusion across 4 disjoint `ctz(dW12)==4` cosets `C0..C3`, exact `|Im(ds0)|` mean `C1 = 0.0467 > C0 = 0.0414`, `ovl_xcoset_f16 = 0 / 31,457,286`) PLUS FULL `+1.000000 b` (`rho_chain_eff >= 0.500000`) = **`173.958201 b/outer`** (further `+0.129 b` cushion before `0.39`).

### Table 5.1A: Phase-1 H4 Sensitivity & Table 5.1B: Online Sensitivity
| Scenario | `Delta_P1` | `rho_chain_eff` | Fixed `lam` | Fixed `p_os99` | Fixed `p_eb99` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `1.0476` | `0.613494` | `0.611571` | `173.374504` |
| Conservative rho=0.6561 (+0.6080 b) | `+0.6080 b` | `0.6561` | `0.7637` | `0.504657` | `0.503075` | `173.730948` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `0.5820` | `0.416914` | `0.415607` | `174.055406` |
| Fixed-bound cushion (+1.2000 b) | `+1.2000 b` | `0.4353` | `0.5067` | `0.375590` | `0.374412` | `174.226452` |
| Stress departure (+2.0000 b) | `+2.0000 b` | `0.2500` | `0.2910` | `0.238541` | `0.237793` | `174.940204` |
| Severe departure (+3.0000 b) | `+3.0000 b` | `0.1250` | `0.1455` | `0.127895` | `0.127494` | `175.878959` |

| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99` | Re-Priced `time_log2` |
|---:|---:|---:|
| `-0.00 b` | `0.416914` | `174.055406` |
| `-0.10 b` | `0.412758` | `174.071213` |
| `-0.50 b` | `0.389811` | `174.144334` |
| `-1.00 b` | `0.347652` | `174.261417` |

## Exact exhibited C99 source
File: `r44_p8_cg25_v11.c` (`253,791` B, SHA-256 `f93f929f3753f3a12772f04ec26b04b61f01c9deec7d9888e11662b4eb97054a`).
```c
/* r44_p8_cg25_v11.c: Freestanding SHA-256 R=44 v11 (RFC 9861 TurboSHAKE128 + 17,920-word F15_full K_f=1 BitSlice-Unified v6 + bool_eval_outer_r44 + 9*B_det + M_max=1) */
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0,w1,w2,w3;} u256_t;
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS        1099511627776ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB           17592186044416ULL
#endif
#define P1_SUB_CAP_Q_HI    44500000000000ULL
#define P1_SUB_CAP_P17_HI  77600000000000ULL
#define P1_SUB_CAP_P18_HI  102550000000000ULL
#define P1_SUB_CAP_EX1_HI  82200000000000ULL
#define P1_SUB_CAP_EQ17    1430000000000ULL
#define P1_SUB_CAP_F16_LO11 5600000000ULL
#ifndef P1_CAP_F16
#define P1_CAP_F16         179102532965813440ULL
#endif
#ifndef P1_CAP_EQ14
#define P1_CAP_EQ14        4525246262542336ULL
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14     32u
#endif
#ifndef P1_CAP_R13
#define P1_CAP_R13         1818592232341504ULL
#endif
#ifndef P1_CAP_R12
#define P1_CAP_R12         1818592232341504ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11         1818592232341504ULL
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10         1818592232341504ULL
#endif
#ifndef P1_CAP_F9
#define P1_CAP_F9          1818592232341504ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST    4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST  4194304u
#endif
#ifndef P1_RCH_DFS_CAP
#define P1_RCH_DFS_CAP     536870912u
#define P1_RCH_DFS_ITERS   2147483648u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK      0xFFFFFFFFu
#endif
#ifndef R44_SUB_OUT
#define R44_SUB_OUT        65536u
#endif
#ifndef R44_SUB_IN
#define R44_SUB_IN         1048576u
#endif
#define R44_WIN_DRAWS      65536u
#define R44_MAX_CORES      1u
#define R44_CORE_BANK      1u
#ifndef R44_CAP_W16
#define R44_CAP_W16        8u
#endif
#ifndef R44_CAP_G1
#define R44_CAP_G1         3u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_W2        0x0000000000000000ULL
#define P1_G_WIN_HI        0x00000000004053E0ULL
#define P1_G_WIN_LO        0xC07F542400000000ULL
#endif
#ifndef R44_G_WIN_HI
#define R44_G_WIN_HI       0x00DD89165E833A90ULL
#define R44_G_WIN_LO       0x0000000000000000ULL
#endif
#define P1_CS_INIT_V3      0x3000u
#define CG25_MASK_U0       0x58A91495u
#define CG25_VAL_U0        0x50081084u
#define CG25_MASK_U2       0x50A11494u
#define CG25_VAL_U2        0x40001084u
#define CG25_MASK_U4       0x40000200u
#define R44_K6_SUP         0x40A11494u
#define SHA256_IV_0        0x6a09e667u
#define SHA256_IV_1        0xbb67ae85u
#define SHA256_IV_2        0x3c6ef372u
#define SHA256_IV_3        0xa54ff53au
#define SHA256_IV_4        0x510e527fu
#define SHA256_IV_5        0x9b05688cu
#define SHA256_IV_6        0x1f83d9abu
#define SHA256_IV_7        0x5be0cd19u
#define SHA256_K_0         0x428a2f98u
#define SHA256_K_1         0x71374491u
#define SHA256_K_2         0xb5c0fbcfu
#define SHA256_K_3         0xe9b5dba5u
#define SHA256_K_4         0x3956c25bu
#define SHA256_K_5         0x59f111f1u
#define SHA256_K_6         0x923f82a4u
#define SHA256_K_7         0xab1c5ed5u
#define SHA256_K_8         0xd807aa98u
#define SHA256_K_9         0x12835b01u
#define SHA256_K_10        0x243185beu
#define SHA256_K_11        0x550c7dc3u
#define SHA256_K_12        0x72be5d74u
#define SHA256_K_13        0x80deb1feu
#define SHA256_K_14        0x9bdc06a7u
#define SHA256_K_15        0xc19bf174u
#define SHA256_K_16        0xe49b69c1u
#define SHA256_K_17        0xefbe4786u
#define SHA256_K_18        0x0fc19dc6u
#define SHA256_K_19        0x240ca1ccu
#define SHA256_K_20        0x2de92c6fu
#define SHA256_K_21        0x4a7484aau
#define SHA256_K_22        0x5cb0a9dcu
#define SHA256_K_23        0x76f988dau
#define SHA256_K_24        0x983e5152u
#define SHA256_K_25        0xa831c66du
#define SHA256_K_26        0xb00327c8u
#define SHA256_K_27        0xbf597fc7u
#define SHA256_K_28        0xc6e00bf3u
#define SHA256_K_29        0xd5a79147u
#define SHA256_K_30        0x06ca6351u
#define SHA256_K_31        0x14292967u
#define SHA256_K_32        0x27b70a85u
#define SHA256_K_33        0x2e1b2138u
#define SHA256_K_34        0x4d2c6dfcu
#define SHA256_K_35        0x53380d13u
#define SHA256_K_36        0x650a7354u
#define SHA256_K_37        0x766a0abbu
#define SHA256_K_38        0x81c2c92eu
#define SHA256_K_39        0x92722c85u
#define SHA256_K_40        0xa2bfe8a1u
#define SHA256_K_41        0xa81a664bu
#define SHA256_K_42        0xc24b8b70u
#define SHA256_K_43        0xc76c51a3u
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define RING_APM           0xa2140240u
#define R44_W20_REF        0x9f925b84u
#define R44_W19_L          0xfd0c39adu
#define R44V1_W17_BASE     0x435c9680u
#define R44V1_W18_BASE     0x956a1434u
#define R44_DW19           0xeeffe000u
#define R44_DW18           0x09fe0000u
#define R44_DW17           0x7eabbe80u
#define R44_DW16           0x20c810a2u
#define R44_DW15           0xffdfd000u
#define R44_DW14           0x0c03b9a8u
#define R44_DW13           0xbffe7c41u
#define R44_DW8            0x69929b1fu
#define R44_T9             0x17c1a661u
#define R44_W8_WIT         0x0046cbe2u
#define R44_NEG_DW16       0xdf37ef5eu
#define CORE_XA            0xa2140240u
#define CORE_ME4           0x201c2000u
#define CORE_VE4           0x20140000u
#define CORE_M_A19         0x22140240u
#define CORE_A1_19         0x02000040u
#define CORE_A2_19         0x20140200u
#define CORE_M_E20         0x00082200u
#define CORE_E1_20         0x00000200u
#define CORE_E2_20         0x00082000u
#define CORE_M_E19         0x20040200u
#define CORE_E1_19         0x20040200u
#define CORE_E2_19         0x00000000u
#define CORE_DE18          0x7ffffe00u
#define IMG_DS1_4          0xffe05000u
#define IMG_DS1_5          0xffdfd000u
typedef struct {
u32 AL12,AR12,AL11,AR11,AL10,AR10;
u32 EL15,ER15,EL14,ER14;
u32 T1_16_L,T1_16_R,T1_15_L,T1_15_R,T1_14_L,T1_14_R,T1_13_L,T1_13_R;
u32 T1_12_Lb,T1_12_Rb,CE12_Lb,CE12_Rb;
u32 EL13_b,ER13_b;
u32 w17,w18,w16;
u32 t4;
} f16_surv_t;
typedef struct { u8 v;u8 _pad[31];} __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8 v;u8 _pad[31];} __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v;u32 _pad[7];} __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v;u64 _pad[3];} __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");
static f16_surv_t g_surv_f16;
static u64 g_win_n_eq14=0ULL,g_win_n_r13=0ULL,g_win_n_r12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_f9=0ULL;
static u32 g_c_A0=0u,g_c_A1=0u,g_c_A2=0u,g_c_A3=0u;
static u32 g_c_A4=0u,g_c_A5=0u,g_c_A6=0u,g_c_A7=0u;
static u32 g_c_WL_9=0u,g_c_WL_10=0u,g_c_WL_11=0u,g_c_WL_12=0u;
static u32 g_c_WL_13=0u,g_c_WL_14=0u,g_c_WL_15=0u;
static u32 g_c_W16=0u,g_c_W17=0u,g_c_W18=0u;
static u32 g_c_DW9=0u,g_c_DW10=0u,g_c_DW11=0u,g_c_DW12=0u;
static u32 g_c_L19_0=0u,g_c_L19_1=0u,g_c_L19_2=0u,g_c_L19_3=0u;
static u32 g_c_L19_4=0u,g_c_L19_5=0u,g_c_L19_6=0u,g_c_L19_7=0u;
static u32 g_p1_L19_0=0u,g_p1_L19_1=0u,g_p1_L19_2=0u,g_p1_L19_3=0u;
static u32 g_p1_L19_4=0u,g_p1_L19_5=0u,g_p1_L19_6=0u,g_p1_L19_7=0u;
static u32 g_c_A1MS0=0u,g_c_W16N=0u;
static u32 g_ncores=0u;
static w256_u32_t g_r15_r14_union[8192] __attribute__((aligned(32)));
#define g_r15_buf (&g_r15_r14_union[0])
#define g_r14_buf (&g_r15_r14_union[4096])
static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));
static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));
static u32 g_win_n_g1=0u;
u8 g_r44_out_m0[128];
u8 g_r44_out_m1[128];
u32 g_r44_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x) { return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x) { return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d) { return s0(w + d) - s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d) { return s1(w + d) - s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx) {
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;
x32=((idx>>4u)&1u)?(x32>>16u):x32;
x32=((idx>>3u)&1u)?(x32>>8u):x32;
x32=((idx>>2u)&1u)?(x32>>4u):x32;
x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k) {
u32 t1=*h + S1(*e) + CH(*e,*f,*g) + k + w;
u32 t2=S0(*a) + MAJ(*a,*b,*c);
*h=*g;*g=*f;*f=*e;*e=*d + t1;
*d=*c;*c=*b;*b=*a;*a=t1 + t2;
}
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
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
} while (0)
#define TS_RND(rc) do { \
_tc0=_k0^_k5^_k10^_k15^_k20;_tc1=_k1^_k6^_k11^_k16^_k21;_tc2=_k2^_k7^_k12^_k17^_k22;_tc3=_k3^_k8^_k13^_k18^_k23;_tc4=_k4^_k9^_k14^_k19^_k24;\
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);\
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8^=_td3;_k9^=_td4;\
_k10^=_td0;_k11^=_td1;_k12^=_td2;_k13^=_td3;_k14^=_td4;_k15^=_td0;_k16^=_td1;_k17^=_td2;_k18^=_td3;_k19^=_td4;\
_k20^=_td0;_k21^=_td1;_k22^=_td2;_k23^=_td3;_k24^=_td4;\
TS_RHO_PI_CHI(rc);\
} while (0)
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3) {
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
LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7) {
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);
g_rng_root_2=(u64)c4|((u64)c5<<32u);
g_rng_root_3=(u64)c6|((u64)c7<<32u);
}
LOCAL_NOINLINE void turboshake128_block_1344(void) {
u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;
u64 n0=c0 + 1ULL;
u64 z0=(u64)(n0==0ULL);
u64 n1=c1 + z0;
u64 z1=z0&(u64)(n1==0ULL);
u64 n2=c2 + z1;
u64 z2=z1&(u64)(n2==0ULL);
u64 n3=c3 + z2;
g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);
}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
ALWAYS_INLINE u32 bool_add_u32_u16(u32 a,u32 b16) { return a + (b16&0xFFFFu);}
ALWAYS_INLINE u32 bool_add_const32_k(u32 a,u32 k) { return a + k;}
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x);}
LOCAL_NOINLINE state8_t compress44_reg(state8_t cv,blk16_t blk) {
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
#define R44_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2) + (wm7) + s0(wm15) + (wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
} while (0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43;
R44_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R44_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);
R44_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R44_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);
R44_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R44_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);
R44_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R44_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R44_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R44_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);
R44_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R44_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);
R44_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R44_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);
R44_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R44_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);
R44_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R44_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R44_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R44_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);
R44_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R44_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);
R44_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R44_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);
R44_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R44_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
R44_CSTEP(SHA256_K_42,w42,w40,w35,w27,w26);R44_CSTEP(SHA256_K_43,w43,w41,w36,w28,w27);
#undef R44_CSTEP
state8_t out;
out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_u32_be(u8 *dst,u32 v) {
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);
dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);
}
typedef struct {
u32 cEL14,cER14,cAL10,cAR10;
u32 EL13_cL,EL13_cR,ne16L,ne16R;
u32 bA9L,bA9R,a1211xL,a1211xR;
u32 AL11,AR11,EL15,ER15,rhs17;
} r44v3_outer_t;
typedef struct {
u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;
u32 CA1,CA2,CE1,CE2;
u32 rhs;
} lsbeq_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx;
u32 e1_cb,e1_ce,e2_cb,e2_ce;
u32 ca1,ca2,ce1,ce2,rhs;
u64 cur;
} bw_stream_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b^1u;}
ALWAYS_INLINE u32 bool_inc15(u32 x) { return (x + 1u)&0x7FFFu;}
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u)&0xFFFFu;}
ALWAYS_INLINE u32 bool_lfsr4(u32 x) { return ((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
ALWAYS_INLINE u32 bool_eq4_1(u32 x) { return (x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
ALWAYS_INLINE u32 bool_inc17(u32 x) { return (x + 1u)&0x1FFFFu;}
ALWAYS_INLINE u32 bool_inc28(u32 x) { return (x + 1u)&0xFFFFFFFu;}
ALWAYS_INLINE u32 bool_inc30(u32 x) { return (x + 1u)&0x3FFFFFFFu;}
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x);}
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w,u32 br) { return (w^(br<<0u));}
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w,u32 br) { return ((((w^(br<<0u))^(br<<2u))^(br<<4u))^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w,u32 br) { return (w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w,u32 br) { return (w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w,u32 br) { return (w^(br<<2u));}
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w,u32 br) { return (w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w,u32 br) { return (w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w,u32 br) { return (w^(br<<5u));}
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w,u32 br) { return (w^(br<<6u));}
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w,u32 br) { return ((((w^(br<<6u))^(br<<12u))^(br<<16u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w,u32 br) { return (w^(br<<7u));}
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w,u32 br) { return (((w^(br<<8u))^(br<<20u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w,u32 br) { return (w^(br<<9u));}
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w,u32 br) { return ((((w^(br<<10u))^(br<<25u))^(br<<27u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w,u32 br) { return ((((w^(br<<10u))^(br<<14u))^(br<<19u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w,u32 br) { return (w^(br<<11u));}
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w,u32 br) { return ((w^(br<<12u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w,u32 br) { return (w^(br<<13u));}
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w,u32 br) { return ((w^(br<<13u))^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w,u32 br) { return (w^(br<<16u));}
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w,u32 br) { return (w^(br<<17u));}
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w,u32 br) { return (w^(br<<18u));}
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w,u32 br) { return (w^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w,u32 br) { return (w^(br<<22u));}
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w,u32 br) { return ((w^(br<<24u))^(br<<26u));}
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w,u32 br) { return ((w^(br<<27u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w,u32 br) { return (w^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w,u32 br) { return (w^(br<<30u));}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el17_from_er17(u32 er17) { return er17^0x80000200u;}
ALWAYS_INLINE u32 bool_s1_el17_from_er17(u32 s1_er17) { return s1_er17^0x42110048u;}
ALWAYS_INLINE u32 bool_chk_c15(u32 w,u32 qd) { return ((((w>>10u)^(w>>12u))&1u)^1u)&((qd>>16u)&1u);}
ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q) { return (cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q) { return ((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd) { return ((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q) { return ((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
ALWAYS_INLINE u32 bool_snap0_0_00000001(u32 w) { return ((w>>0u)&1u)?(w^0x00000001u):w;}
ALWAYS_INLINE u32 bool_snap0_0_00200015(u32 w) { return ((w>>0u)&1u)?(w^0x00200015u):w;}
ALWAYS_INLINE u32 bool_snap0_1_00000002(u32 w) { return ((w>>1u)&1u)?(w^0x00000002u):w;}
ALWAYS_INLINE u32 bool_snap0_2_00000004(u32 w) { return ((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00000008(u32 w) { return ((w>>3u)&1u)?(w^0x00000008u):w;}
ALWAYS_INLINE u32 bool_snap0_5_00000020(u32 w) { return ((w>>5u)&1u)?(w^0x00000020u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00000040(u32 w) { return ((w>>6u)&1u)?(w^0x00000040u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00811040(u32 w) { return ((w>>6u)&1u)?(w^0x00811040u):w;}
ALWAYS_INLINE u32 bool_snap0_7_00000080(u32 w) { return ((w>>7u)&1u)?(w^0x00000080u):w;}
ALWAYS_INLINE u32 bool_snap0_8_20100100(u32 w) { return ((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 bool_snap0_9_00000200(u32 w) { return ((w>>9u)&1u)?(w^0x00000200u):w;}
ALWAYS_INLINE u32 bool_snap0_10_2a000400(u32 w) { return ((w>>10u)&1u)?(w^0x2a000400u):w;}
ALWAYS_INLINE u32 bool_snap0_10_80084400(u32 w) { return ((w>>10u)&1u)?(w^0x80084400u):w;}
ALWAYS_INLINE u32 bool_snap0_11_00000800(u32 w) { return ((w>>11u)&1u)?(w^0x00000800u):w;}
ALWAYS_INLINE u32 bool_snap0_12_00801000(u32 w) { return ((w>>12u)&1u)?(w^0x00801000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_00002000(u32 w) { return ((w>>13u)&1u)?(w^0x00002000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_10002000(u32 w) { return ((w>>13u)&1u)?(w^0x10002000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_00010000(u32 w) { return ((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 bool_snap0_17_00020000(u32 w) { return ((w>>17u)&1u)?(w^0x00020000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00040000(u32 w) { return ((w>>18u)&1u)?(w^0x00040000u):w;}
ALWAYS_INLINE u32 bool_snap0_21_00200000(u32 w) { return ((w>>21u)&1u)?(w^0x00200000u):w;}
ALWAYS_INLINE u32 bool_snap0_22_00400000(u32 w) { return ((w>>22u)&1u)?(w^0x00400000u):w;}
ALWAYS_INLINE u32 bool_snap0_24_05000000(u32 w) { return ((w>>24u)&1u)?(w^0x05000000u):w;}
ALWAYS_INLINE u32 bool_snap0_27_88000000(u32 w) { return ((w>>27u)&1u)?(w^0x88000000u):w;}
ALWAYS_INLINE u32 bool_snap0_28_10000000(u32 w) { return ((w>>28u)&1u)?(w^0x10000000u):w;}
ALWAYS_INLINE u32 bool_snap0_30_40000000(u32 w) { return ((w>>30u)&1u)?(w^0x40000000u):w;}
ALWAYS_INLINE u32 bool_tog_00000001(u32 w) { return w^0x00000001u;}
ALWAYS_INLINE u32 bool_tog_00000002(u32 w) { return w^0x00000002u;}
ALWAYS_INLINE u32 bool_tog_00000004(u32 w) { return w^0x00000004u;}
ALWAYS_INLINE u32 bool_tog_00000008(u32 w) { return w^0x00000008u;}
ALWAYS_INLINE u32 bool_tog_00000020(u32 w) { return w^0x00000020u;}
ALWAYS_INLINE u32 bool_tog_00000040(u32 w) { return w^0x00000040u;}
ALWAYS_INLINE u32 bool_tog_00000080(u32 w) { return w^0x00000080u;}
ALWAYS_INLINE u32 bool_tog_00000200(u32 w) { return w^0x00000200u;}
ALWAYS_INLINE u32 bool_tog_00000300(u32 w) { return w^0x00000300u;}
ALWAYS_INLINE u32 bool_tog_00000800(u32 w) { return w^0x00000800u;}
ALWAYS_INLINE u32 bool_tog_00002000(u32 w) { return w^0x00002000u;}
ALWAYS_INLINE u32 bool_tog_00010000(u32 w) { return w^0x00010000u;}
ALWAYS_INLINE u32 bool_tog_00020000(u32 w) { return w^0x00020000u;}
ALWAYS_INLINE u32 bool_tog_00040000(u32 w) { return w^0x00040000u;}
ALWAYS_INLINE u32 bool_tog_00200000(u32 w) { return w^0x00200000u;}
ALWAYS_INLINE u32 bool_tog_00200015(u32 w) { return w^0x00200015u;}
ALWAYS_INLINE u32 bool_tog_00400000(u32 w) { return w^0x00400000u;}
ALWAYS_INLINE u32 bool_tog_00801000(u32 w) { return w^0x00801000u;}
ALWAYS_INLINE u32 bool_tog_00811040(u32 w) { return w^0x00811040u;}
ALWAYS_INLINE u32 bool_tog_04002920(u32 w) { return w^0x04002920u;}
ALWAYS_INLINE u32 bool_tog_05000000(u32 w) { return w^0x05000000u;}
ALWAYS_INLINE u32 bool_tog_10000000(u32 w) { return w^0x10000000u;}
ALWAYS_INLINE u32 bool_tog_10002000(u32 w) { return w^0x10002000u;}
ALWAYS_INLINE u32 bool_tog_20100100(u32 w) { return w^0x20100100u;}
ALWAYS_INLINE u32 bool_tog_2a000400(u32 w) { return w^0x2a000400u;}
ALWAYS_INLINE u32 bool_tog_40000000(u32 w) { return w^0x40000000u;}
ALWAYS_INLINE u32 bool_tog_80084400(u32 w) { return w^0x80084400u;}
ALWAYS_INLINE u32 bool_tog_88000000(u32 w) { return w^0x88000000u;}
ALWAYS_INLINE u32 bool_tog_88018000(u32 w) { return w^0x88018000u;}
ALWAYS_INLINE u32 bool_pre18_chk_2(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>2u)&1u,x0=((o.cEL14>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>2u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>2u)&1u)&eL,aeR=((o.ne16R>>2u)&1u)&eR;
u32 x4=((o.EL13_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>2u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>2u)&1u)&aL,xaR=((o.a1211xR>>2u)&1u)&aR;
u32 ar11=(o.AR11>>2u)&1u,al11=(o.AL11>>2u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_4(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>4u)&1u,x0=((o.cEL14>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>4u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>4u)&1u)&eL,aeR=((o.ne16R>>4u)&1u)&eR;
u32 x4=((o.EL13_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>4u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>4u)&1u)&aL,xaR=((o.a1211xR>>4u)&1u)&aR;
u32 ar11=(o.AR11>>4u)&1u,al11=(o.AL11>>4u)&1u,er15=(o.ER15>>4u)&1u,el15=(o.EL15>>4u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_12(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>12u)&1u,x0=((o.cEL14>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>12u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>12u)&1u)&eL,aeR=((o.ne16R>>12u)&1u)&eR;
u32 x4=((o.EL13_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>12u)&1u)&aL,xaR=((o.a1211xR>>12u)&1u)&aR;
u32 ar11=(o.AR11>>12u)&1u,al11=(o.AL11>>12u)&1u,er15=(o.ER15>>12u)&1u,el15=(o.EL15>>12u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_14(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>14u)&1u,x0=((o.cEL14>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>14u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>14u)&1u)&eL,aeR=((o.ne16R>>14u)&1u)&eR;
u32 x4=((o.EL13_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>14u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>14u)&1u)&aL,xaR=((o.a1211xR>>14u)&1u)&aR;
u32 ar11=(o.AR11>>14u)&1u,al11=(o.AL11>>14u)&1u,er15=(o.ER15>>14u)&1u,el15=(o.EL15>>14u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_15(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>15u)&1u,x0=((o.cEL14>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>15u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>15u)&1u)&eL,aeR=((o.ne16R>>15u)&1u)&eR;
u32 x4=((o.EL13_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>15u)&1u)&aL,xaR=((o.a1211xR>>15u)&1u)&aR;
u32 ar11=(o.AR11>>15u)&1u,al11=(o.AL11>>15u)&1u,er15=(o.ER15>>15u)&1u,el15=(o.EL15>>15u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_16(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>16u)&1u,x0=((o.cEL14>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>16u)&1u)&eL,aeR=((o.ne16R>>16u)&1u)&eR;
u32 x4=((o.EL13_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>16u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>16u)&1u)&aL,xaR=((o.a1211xR>>16u)&1u)&aR;
u32 ar11=(o.AR11>>16u)&1u,al11=(o.AL11>>16u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_17(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>17u)&1u,x0=((o.cEL14>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>17u)&1u)&eL,aeR=((o.ne16R>>17u)&1u)&eR;
u32 x4=((o.EL13_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>17u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>17u)&1u)&aL,xaR=((o.a1211xR>>17u)&1u)&aR;
u32 ar11=(o.AR11>>17u)&1u,al11=(o.AL11>>17u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_19(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>19u)&1u,x0=((o.cEL14>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>19u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>19u)&1u)&eL,aeR=((o.ne16R>>19u)&1u)&eR;
u32 x4=((o.EL13_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>19u)&1u)&aL,xaR=((o.a1211xR>>19u)&1u)&aR;
u32 ar11=(o.AR11>>19u)&1u,al11=(o.AL11>>19u)&1u,er15=(o.ER15>>19u)&1u,el15=(o.EL15>>19u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_20(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>20u)&1u,x0=((o.cEL14>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>20u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>20u)&1u)&eL,aeR=((o.ne16R>>20u)&1u)&eR;
u32 x4=((o.EL13_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>20u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>20u)&1u)&aL,xaR=((o.a1211xR>>20u)&1u)&aR;
u32 ar11=(o.AR11>>20u)&1u,al11=(o.AL11>>20u)&1u,er15=(o.ER15>>20u)&1u,el15=(o.EL15>>20u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_21(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>21u)&1u,x0=((o.cEL14>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>21u)&1u)&eL,aeR=((o.ne16R>>21u)&1u)&eR;
u32 x4=((o.EL13_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>21u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>21u)&1u)&aL,xaR=((o.a1211xR>>21u)&1u)&aR;
u32 ar11=(o.AR11>>21u)&1u,al11=(o.AL11>>21u)&1u,er15=(o.ER15>>21u)&1u,el15=(o.EL15>>21u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_23(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>23u)&1u,x0=((o.cEL14>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>23u)&1u)&eL,aeR=((o.ne16R>>23u)&1u)&eR;
u32 x4=((o.EL13_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>23u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>23u)&1u)&aL,xaR=((o.a1211xR>>23u)&1u)&aR;
u32 ar11=(o.AR11>>23u)&1u,al11=(o.AL11>>23u)&1u,er15=(o.ER15>>23u)&1u,el15=(o.EL15>>23u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_25(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>25u)&1u,x0=((o.cEL14>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>25u)&1u)&eL,aeR=((o.ne16R>>25u)&1u)&eR;
u32 x4=((o.EL13_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>25u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>25u)&1u)&aL,xaR=((o.a1211xR>>25u)&1u)&aR;
u32 ar11=(o.AR11>>25u)&1u,al11=(o.AL11>>25u)&1u,er15=(o.ER15>>25u)&1u,el15=(o.EL15>>25u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_26(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>26u)&1u,x0=((o.cEL14>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>26u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>26u)&1u)&eL,aeR=((o.ne16R>>26u)&1u)&eR;
u32 x4=((o.EL13_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>26u)&1u)&aL,xaR=((o.a1211xR>>26u)&1u)&aR;
u32 ar11=(o.AR11>>26u)&1u,al11=(o.AL11>>26u)&1u,er15=(o.ER15>>26u)&1u,el15=(o.EL15>>26u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_27(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>27u)&1u,x0=((o.cEL14>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>27u)&1u)&eL,aeR=((o.ne16R>>27u)&1u)&eR;
u32 x4=((o.EL13_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>27u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>27u)&1u)&aL,xaR=((o.a1211xR>>27u)&1u)&aR;
u32 ar11=(o.AR11>>27u)&1u,al11=(o.AL11>>27u)&1u,er15=(o.ER15>>27u)&1u,el15=(o.EL15>>27u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_28(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>28u)&1u,x0=((o.cEL14>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>28u)&1u)&eL,aeR=((o.ne16R>>28u)&1u)&eR;
u32 x4=((o.EL13_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>28u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>28u)&1u)&aL,xaR=((o.a1211xR>>28u)&1u)&aR;
u32 ar11=(o.AR11>>28u)&1u,al11=(o.AL11>>28u)&1u,er15=(o.ER15>>28u)&1u,el15=(o.EL15>>28u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_29(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>29u)&1u,x0=((o.cEL14>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>29u)&1u)&eL,aeR=((o.ne16R>>29u)&1u)&eR;
u32 x4=((o.EL13_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>29u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>29u)&1u)&aL,xaR=((o.a1211xR>>29u)&1u)&aR;
u32 ar11=(o.AR11>>29u)&1u,al11=(o.AL11>>29u)&1u,er15=(o.ER15>>29u)&1u,el15=(o.EL15>>29u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_31(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>31u)&1u,x0=((o.cEL14>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>31u)&1u)&eL,aeR=((o.ne16R>>31u)&1u)&eR;
u32 x4=((o.EL13_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>31u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>31u)&1u)&aL,xaR=((o.a1211xR>>31u)&1u)&aR;
u32 ar11=(o.AR11>>31u)&1u,al11=(o.AL11>>31u)&1u,er15=(o.ER15>>31u)&1u,el15=(o.EL15>>31u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_0(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>0u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>0u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>0u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>0u)&1u,nR=(o.ne16R>>0u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>0u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>0u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>0u)&1u,axR=(o.a1211xR>>0u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>0u)&1u,al11=(o.AL11>>0u)&1u,er15=(o.ER15>>0u)&1u,el15=(o.EL15>>0u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_1(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>1u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>1u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>1u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>1u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>1u)&1u,nR=(o.ne16R>>1u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>1u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>1u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>1u)&1u,axR=(o.a1211xR>>1u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>1u)&1u,al11=(o.AL11>>1u)&1u,er15=(o.ER15>>1u)&1u,el15=(o.EL15>>1u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_3(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>3u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>3u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>3u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>3u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>3u)&1u,nR=(o.ne16R>>3u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>3u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>3u)&1u,axR=(o.a1211xR>>3u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>3u)&1u,al11=(o.AL11>>3u)&1u,er15=(o.ER15>>3u)&1u,el15=(o.EL15>>3u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_5(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>5u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>5u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>5u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>5u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>5u)&1u,nR=(o.ne16R>>5u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>5u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>5u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>5u)&1u,axR=(o.a1211xR>>5u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>5u)&1u,al11=(o.AL11>>5u)&1u,er15=(o.ER15>>5u)&1u,el15=(o.EL15>>5u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_6(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>6u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>6u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>6u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>6u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>6u)&1u,nR=(o.ne16R>>6u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>6u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>6u)&1u,axR=(o.a1211xR>>6u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>6u)&1u,al11=(o.AL11>>6u)&1u,er15=(o.ER15>>6u)&1u,el15=(o.EL15>>6u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_7(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>7u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>7u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>7u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>7u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>7u)&1u,nR=(o.ne16R>>7u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>7u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>7u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>7u)&1u,axR=(o.a1211xR>>7u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>7u)&1u,al11=(o.AL11>>7u)&1u,er15=(o.ER15>>7u)&1u,el15=(o.EL15>>7u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_8(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>8u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>8u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>8u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>8u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>8u)&1u,nR=(o.ne16R>>8u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>8u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>8u)&1u,axR=(o.a1211xR>>8u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>8u)&1u,al11=(o.AL11>>8u)&1u,er15=(o.ER15>>8u)&1u,el15=(o.EL15>>8u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_9(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>9u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>9u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>9u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>9u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>9u)&1u,nR=(o.ne16R>>9u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>9u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>9u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>9u)&1u,axR=(o.a1211xR>>9u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>9u)&1u,al11=(o.AL11>>9u)&1u,er15=(o.ER15>>9u)&1u,el15=(o.EL15>>9u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_10(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>10u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>10u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>10u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>10u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>10u)&1u,nR=(o.ne16R>>10u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>10u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>10u)&1u,axR=(o.a1211xR>>10u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>10u)&1u,al11=(o.AL11>>10u)&1u,er15=(o.ER15>>10u)&1u,el15=(o.EL15>>10u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_11(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>11u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>11u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>11u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>11u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>11u)&1u,nR=(o.ne16R>>11u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>11u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>11u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>11u)&1u,axR=(o.a1211xR>>11u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>11u)&1u,al11=(o.AL11>>11u)&1u,er15=(o.ER15>>11u)&1u,el15=(o.EL15>>11u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_13(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>13u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>13u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>13u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>13u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>13u)&1u,nR=(o.ne16R>>13u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>13u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>13u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>13u)&1u,axR=(o.a1211xR>>13u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>13u)&1u,al11=(o.AL11>>13u)&1u,er15=(o.ER15>>13u)&1u,el15=(o.EL15>>13u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_18(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>18u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>18u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>18u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>18u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>18u)&1u,nR=(o.ne16R>>18u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>18u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>18u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>18u)&1u,axR=(o.a1211xR>>18u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>18u)&1u,al11=(o.AL11>>18u)&1u,er15=(o.ER15>>18u)&1u,el15=(o.EL15>>18u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_22(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>22u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>22u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>22u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>22u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>22u)&1u,nR=(o.ne16R>>22u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>22u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>22u)&1u,axR=(o.a1211xR>>22u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>22u)&1u,al11=(o.AL11>>22u)&1u,er15=(o.ER15>>22u)&1u,el15=(o.EL15>>22u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_24(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>24u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>24u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>24u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>24u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>24u)&1u,nR=(o.ne16R>>24u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>24u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>24u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>24u)&1u,axR=(o.a1211xR>>24u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>24u)&1u,al11=(o.AL11>>24u)&1u,er15=(o.ER15>>24u)&1u,el15=(o.EL15>>24u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_30(r44v3_outer_t o,u32 cs) {
u32 x0=((o.cEL14>>30u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>30u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>30u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>30u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>30u)&1u,nR=(o.ne16R>>30u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>30u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>30u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>30u)&1u,axR=(o.a1211xR>>30u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>30u)&1u,al11=(o.AL11>>30u)&1u,er15=(o.ER15>>30u)&1u,el15=(o.EL15>>30u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_0(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>0u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>0u)&1u)^((o.EL15>>0u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_0(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>0u)&1u,el15=(o.EL15>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_1(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>1u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>1u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>1u)&1u)^((o.EL15>>1u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_1(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>1u)&1u,el15=(o.EL15>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_3(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>3u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>3u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>3u)&1u)^((o.EL15>>3u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_3(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>3u)&1u,el15=(o.EL15>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_5(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>5u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>5u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>5u)&1u)^((o.EL15>>5u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_5(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>5u)&1u,el15=(o.EL15>>5u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_6(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>6u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>6u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>6u)&1u)^((o.EL15>>6u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_6(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>6u)&1u,el15=(o.EL15>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_8(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>8u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>8u)&1u)^((o.EL15>>8u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_8(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>8u)&1u,el15=(o.EL15>>8u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_10(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>10u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>10u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>10u)&1u)^((o.EL15>>10u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_10(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>10u)&1u,el15=(o.EL15>>10u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_13(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>13u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>13u)&1u)^((o.EL15>>13u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_13(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>13u)&1u,el15=(o.EL15>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_7(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>7u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>7u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_7(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_8(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>8u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>8u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_8(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>8u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>8u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_9(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>9u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>9u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_9(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_11(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>11u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>11u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_11(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_13(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>13u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>13u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_13(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>13u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>13u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_18(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>18u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>18u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_18(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_22(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>22u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>22u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_22(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_24(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>24u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>24u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_24(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_30(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>30u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>30u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_30(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_4(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>4u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>4u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>4u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>4u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>4u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_14(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>14u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_15(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>15u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>15u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>15u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>15u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_16(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>16u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>16u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>16u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>16u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>16u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_19(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>19u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>19u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>19u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>19u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>19u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>19u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_20(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>20u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>20u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>20u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>20u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_23(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>23u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>23u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>23u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>23u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>23u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_25(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>25u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>25u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>25u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>25u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>25u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_26(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>26u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>26u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>26u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>26u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_27(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>27u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>27u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>27u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>27u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>27u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_29(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>29u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>29u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>29u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>29u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>29u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_31(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>31u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>31u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>31u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>31u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>31u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_2(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>2u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>2u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>2u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_12(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>12u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>12u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>12u)&1u,el15=(o.EL15>>12u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>12u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_15(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>15u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>15u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>15u)&1u,el15=(o.EL15>>15u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>15u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_16(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_17(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>17u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>17u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_21(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>21u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>21u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>21u)&1u,el15=(o.EL15>>21u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_27(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>27u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>27u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>27u)&1u,el15=(o.EL15>>27u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_28(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>28u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>28u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>28u)&1u,el15=(o.EL15>>28u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_slice1_carry_0(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>0u)&1u,u17=(w17>>0u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>0u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>0u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_1(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>1u)&1u,u17=(w17>>1u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>1u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>1u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>2u)&1u,u17=(w17>>2u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>2u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>2u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_3(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>3u)&1u,u17=(w17>>3u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>3u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>3u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_4(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>4u)&1u,u17=(w17>>4u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>4u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>4u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>5u)&1u,u17=(w17>>5u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>5u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>5u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_6(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>6u)&1u,u17=(w17>>6u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>6u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>6u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_7(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>7u)&1u,u17=(w17>>7u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>7u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>7u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>8u)&1u,u17=(w17>>8u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>8u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>8u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_9(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>9u)&1u,u17=(w17>>9u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>9u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>9u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_10(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>10u)&1u,u17=(w17>>10u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>10u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>10u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>11u)&1u,u17=(w17>>11u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>11u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>11u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_12(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>12u)&1u,u17=(w17>>12u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>12u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>12u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_13(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>13u)&1u,u17=(w17>>13u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>13u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>13u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>14u)&1u,u17=(w17>>14u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>14u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>14u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_15(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>15u)&1u,u17=(w17>>15u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>15u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>15u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_16(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>16u)&1u,u17=(w17>>16u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>16u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>16u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>17u)&1u,u17=(w17>>17u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>17u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>17u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_18(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>18u)&1u,u17=(w17>>18u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>18u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>18u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_19(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>19u)&1u,u17=(w17>>19u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>19u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>19u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>20u)&1u,u17=(w17>>20u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>20u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>20u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_21(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>21u)&1u,u17=(w17>>21u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>21u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>21u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_22(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>22u)&1u,u17=(w17>>22u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>22u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>22u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>23u)&1u,u17=(w17>>23u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>23u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>23u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_24(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>24u)&1u,u17=(w17>>24u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>24u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>24u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_25(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>25u)&1u,u17=(w17>>25u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>25u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>25u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>26u)&1u,u17=(w17>>26u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>26u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>26u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_27(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>27u)&1u,u17=(w17>>27u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>27u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>27u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_28(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>28u)&1u,u17=(w17>>28u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>28u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>28u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>29u)&1u,u17=(w17>>29u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>29u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>29u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_30(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
u32 u18=(w18>>30u)&1u,u17=(w17>>30u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>30u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>30u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
#define LO11_S(b,pid,qid,iv,op) do { \
u32 _d0=(c0_##b^p##qid##_b0)iv,_d1=(c1_##b^p##qid##_b1)iv,_d2=(c2_##b^p##qid##_b2)iv,_d3=(c3_##b^p##qid##_b3)iv;\
u32 _mR=mb##b^(mx##b&_d0),_mL=lb##b^(lx##b&_d1),_cR=rb##b^(re##b&_d2),_cL=cb##b^(le##b&_d3);\
u32 _x0=_mR^_cL,_s0=_x0^(_mL^1u),_t=_s0^(_cR^1u),_u=_t^(rh##b^1u);\
u32 _ok=p##qid##_ok&((p##qid##_c0^_u)^1u);\
u32 _b0=(c0_##b^1u)op p##qid##_b0,_b1=(c1_##b^1u)op p##qid##_b1,_b2=(c2_##b^1u)op p##qid##_b2,_b3=(c3_##b^1u)op p##qid##_b3;\
u32 _g0=(_mR&_cL)|(_x0&(_mL^1u)),_g1=(_s0&(_cR^1u))|(_t&(rh##b^1u));\
u32 _x1=_g0^_g1,_sc=_x1^p##qid##_c0,_cc2=(_g0&_g1)|(_x1&p##qid##_c0);\
u32 _c0=p##qid##_c1^_sc,_h1=p##qid##_c1&_sc,_u2=p##qid##_c2|_h1,_c1=_u2^_cc2,_c2=_u2&_cc2;\
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2;\
} while (0)
#define LO11_E(pid,iv) do { \
u32 _d0=(c0_10^p##pid##_b0)iv,_d1=(c1_10^p##pid##_b1)iv,_d2=(c2_10^p##pid##_b2)iv,_d3=(c3_10^p##pid##_b3)iv;\
u32 _mR=mb10^(mx10&_d0),_mL=lb10^(lx10&_d1),_cR=rb10^(re10&_d2),_cL=cb10^(le10&_d3);\
u32 _u=(((_mR^_cL)^(_mL^1u))^(_cR^1u))^(rh10^1u);\
p##pid##_ok=p##pid##_ok&((p##pid##_c0^_u)^1u);\
} while (0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,^0u,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,^1u,|)
#define LO11_E0(pid)       LO11_E(pid,^0u)
#define LO11_E1(pid)       LO11_E(pid,^1u)
ALWAYS_INLINE u32 bool_chk_f16_lo11_8pfx(
u32 ca1,u32 ca2,u32 ce1,u32 ce2,
u32 mar_b,u32 mar_x,u32 mal_b,u32 mal_x,
u32 cer_b,u32 cer_e,u32 cel_b,u32 cel_e,u32 rhs16) {
u32 c0_0=(ca1>>0u)&1u,c1_0=(ca2>>0u)&1u,c2_0=(ce1>>0u)&1u,c3_0=(ce2>>0u)&1u,mb0=(mar_b>>0u)&1u,mx0=(mar_x>>0u)&1u,lb0=(mal_b>>0u)&1u,lx0=(mal_x>>0u)&1u,rb0=(cer_b>>0u)&1u,re0=(cer_e>>0u)&1u,cb0=(cel_b>>0u)&1u,le0=(cel_e>>0u)&1u,rh0=(rhs16>>0u)&1u;
u32 c0_1=(ca1>>1u)&1u,c1_1=(ca2>>1u)&1u,c2_1=(ce1>>1u)&1u,c3_1=(ce2>>1u)&1u,mb1=(mar_b>>1u)&1u,mx1=(mar_x>>1u)&1u,lb1=(mal_b>>1u)&1u,lx1=(mal_x>>1u)&1u,rb1=(cer_b>>1u)&1u,re1=(cer_e>>1u)&1u,cb1=(cel_b>>1u)&1u,le1=(cel_e>>1u)&1u,rh1=(rhs16>>1u)&1u;
u32 c0_2=(ca1>>2u)&1u,c1_2=(ca2>>2u)&1u,c2_2=(ce1>>2u)&1u,c3_2=(ce2>>2u)&1u,mb2=(mar_b>>2u)&1u,mx2=(mar_x>>2u)&1u,lb2=(mal_b>>2u)&1u,lx2=(mal_x>>2u)&1u,rb2=(cer_b>>2u)&1u,re2=(cer_e>>2u)&1u,cb2=(cel_b>>2u)&1u,le2=(cel_e>>2u)&1u,rh2=(rhs16>>2u)&1u;
u32 c0_3=(ca1>>3u)&1u,c1_3=(ca2>>3u)&1u,c2_3=(ce1>>3u)&1u,c3_3=(ce2>>3u)&1u,mb3=(mar_b>>3u)&1u,mx3=(mar_x>>3u)&1u,lb3=(mal_b>>3u)&1u,lx3=(mal_x>>3u)&1u,rb3=(cer_b>>3u)&1u,re3=(cer_e>>3u)&1u,cb3=(cel_b>>3u)&1u,le3=(cel_e>>3u)&1u,rh3=(rhs16>>3u)&1u;
u32 c0_4=(ca1>>4u)&1u,c1_4=(ca2>>4u)&1u,c2_4=(ce1>>4u)&1u,c3_4=(ce2>>4u)&1u,mb4=(mar_b>>4u)&1u,mx4=(mar_x>>4u)&1u,lb4=(mal_b>>4u)&1u,lx4=(mal_x>>4u)&1u,rb4=(cer_b>>4u)&1u,re4=(cer_e>>4u)&1u,cb4=(cel_b>>4u)&1u,le4=(cel_e>>4u)&1u,rh4=(rhs16>>4u)&1u;
u32 c0_5=(ca1>>5u)&1u,c1_5=(ca2>>5u)&1u,c2_5=(ce1>>5u)&1u,c3_5=(ce2>>5u)&1u,mb5=(mar_b>>5u)&1u,mx5=(mar_x>>5u)&1u,lb5=(mal_b>>5u)&1u,lx5=(mal_x>>5u)&1u,rb5=(cer_b>>5u)&1u,re5=(cer_e>>5u)&1u,cb5=(cel_b>>5u)&1u,le5=(cel_e>>5u)&1u,rh5=(rhs16>>5u)&1u;
u32 c0_6=(ca1>>6u)&1u,c1_6=(ca2>>6u)&1u,c2_6=(ce1>>6u)&1u,c3_6=(ce2>>6u)&1u,mb6=(mar_b>>6u)&1u,mx6=(mar_x>>6u)&1u,lb6=(mal_b>>6u)&1u,lx6=(mal_x>>6u)&1u,rb6=(cer_b>>6u)&1u,re6=(cer_e>>6u)&1u,cb6=(cel_b>>6u)&1u,le6=(cel_e>>6u)&1u,rh6=(rhs16>>6u)&1u;
u32 c0_7=(ca1>>7u)&1u,c1_7=(ca2>>7u)&1u,c2_7=(ce1>>7u)&1u,c3_7=(ce2>>7u)&1u,mb7=(mar_b>>7u)&1u,mx7=(mar_x>>7u)&1u,lb7=(mal_b>>7u)&1u,lx7=(mal_x>>7u)&1u,rb7=(cer_b>>7u)&1u,re7=(cer_e>>7u)&1u,cb7=(cel_b>>7u)&1u,le7=(cel_e>>7u)&1u,rh7=(rhs16>>7u)&1u;
u32 c0_8=(ca1>>8u)&1u,c1_8=(ca2>>8u)&1u,c2_8=(ce1>>8u)&1u,c3_8=(ce2>>8u)&1u,mb8=(mar_b>>8u)&1u,mx8=(mar_x>>8u)&1u,lb8=(mal_b>>8u)&1u,lx8=(mal_x>>8u)&1u,rb8=(cer_b>>8u)&1u,re8=(cer_e>>8u)&1u,cb8=(cel_b>>8u)&1u,le8=(cel_e>>8u)&1u,rh8=(rhs16>>8u)&1u;
u32 c0_9=(ca1>>9u)&1u,c1_9=(ca2>>9u)&1u,c2_9=(ce1>>9u)&1u,c3_9=(ce2>>9u)&1u,mb9=(mar_b>>9u)&1u,mx9=(mar_x>>9u)&1u,lb9=(mal_b>>9u)&1u,lx9=(mal_x>>9u)&1u,rb9=(cer_b>>9u)&1u,re9=(cer_e>>9u)&1u,cb9=(cel_b>>9u)&1u,le9=(cel_e>>9u)&1u,rh9=(rhs16>>9u)&1u;
u32 c0_10=(ca1>>10u)&1u,c1_10=(ca2>>10u)&1u,c2_10=(ce1>>10u)&1u,c3_10=(ce2>>10u)&1u,mb10=(mar_b>>10u)&1u,mx10=(mar_x>>10u)&1u,lb10=(mal_b>>10u)&1u,lx10=(mal_x>>10u)&1u,rb10=(cer_b>>10u)&1u,re10=(cer_e>>10u)&1u,cb10=(cel_b>>10u)&1u,le10=(cel_e>>10u)&1u,rh10=(rhs16>>10u)&1u;
u32 p0_mR=mb0^(mx0&(c0_0^1u)),p0_mL=lb0^(lx0&(c1_0^1u)),p0_cR=rb0^(re0&(c2_0^1u)),p0_cL=cb0^(le0&(c3_0^1u));
u32 p0_x0=p0_mR^p0_cL,p0_s0=p0_x0^(p0_mL^1u),p0_t=p0_s0^(p0_cR^1u),p0_ok=p0_t^(rh0^1u);
u32 p0_g0=(p0_mR&p0_cL)|(p0_x0&(p0_mL^1u)),p0_g1=(p0_s0&(p0_cR^1u))|(p0_t&(rh0^1u));
u32 p0_sc=(p0_g0^p0_g1)^1u,p0_cc2=p0_g0|p0_g1;
u32 p0_c0=p0_sc^1u,p0_c1=p0_sc^p0_cc2,p0_c2=p0_sc&p0_cc2,p0_b0=(c0_0^1u),p0_b1=(c1_0^1u),p0_b2=(c2_0^1u),p0_b3=(c3_0^1u);
u32 p1_mR=mb0^(mx0&c0_0),p1_mL=lb0^(lx0&c1_0),p1_cR=rb0^(re0&c2_0),p1_cL=cb0^(le0&c3_0);
u32 p1_x0=p1_mR^p1_cL,p1_s0=p1_x0^(p1_mL^1u),p1_t=p1_s0^(p1_cR^1u),p1_ok=p1_t^(rh0^1u);
u32 p1_g0=(p1_mR&p1_cL)|(p1_x0&(p1_mL^1u)),p1_g1=(p1_s0&(p1_cR^1u))|(p1_t&(rh0^1u));
u32 p1_sc=(p1_g0^p1_g1)^1u,p1_cc2=p1_g0|p1_g1;
u32 p1_c0=p1_sc^1u,p1_c1=p1_sc^p1_cc2,p1_c2=p1_sc&p1_cc2,p1_b0=0u,p1_b1=0u,p1_b2=0u,p1_b3=0u;
u32 p2_ok=0u,p2_b0=0u,p2_b1=0u,p2_b2=0u,p2_b3=0u,p2_c0=0u,p2_c1=0u,p2_c2=0u;
u32 p3_ok=0u,p3_b0=0u,p3_b1=0u,p3_b2=0u,p3_b3=0u,p3_c0=0u,p3_c1=0u,p3_c2=0u;
u32 p4_ok=0u,p4_b0=0u,p4_b1=0u,p4_b2=0u,p4_b3=0u,p4_c0=0u,p4_c1=0u,p4_c2=0u;
u32 p5_ok=0u,p5_b0=0u,p5_b1=0u,p5_b2=0u,p5_b3=0u,p5_c0=0u,p5_c1=0u,p5_c2=0u;
u32 p6_ok=0u,p6_b0=0u,p6_b1=0u,p6_b2=0u,p6_b3=0u,p6_c0=0u,p6_c1=0u,p6_c2=0u;
u32 p7_ok=0u,p7_b0=0u,p7_b1=0u,p7_b2=0u,p7_b3=0u,p7_c0=0u,p7_c1=0u,p7_c2=0u;
LO11_S0(1,0,0);LO11_S0(1,1,1);
LO11_S1(2,2,0);LO11_S1(2,3,1);LO11_S0(2,0,0);LO11_S0(2,1,1);
LO11_S1(3,0,0);LO11_S1(3,1,1);LO11_S1(3,2,2);LO11_S1(3,3,3);
LO11_S1(4,0,0);LO11_S1(4,1,1);LO11_S1(4,2,2);LO11_S1(4,3,3);
LO11_S1(5,0,0);LO11_S1(5,1,1);LO11_S1(5,2,2);LO11_S1(5,3,3);
LO11_S1(6,0,0);LO11_S1(6,1,1);LO11_S1(6,2,2);LO11_S1(6,3,3);
LO11_S1(7,4,0);LO11_S1(7,5,1);LO11_S1(7,6,2);LO11_S1(7,7,3);LO11_S0(7,0,0);LO11_S0(7,1,1);LO11_S0(7,2,2);LO11_S0(7,3,3);
LO11_S0(8,0,0);LO11_S0(8,1,1);LO11_S0(8,2,2);LO11_S0(8,3,3);LO11_S0(8,4,4);LO11_S0(8,5,5);LO11_S0(8,6,6);LO11_S0(8,7,7);
LO11_S0(9,0,0);LO11_S0(9,1,1);LO11_S1(9,2,2);LO11_S1(9,3,3);LO11_S0(9,4,4);LO11_S0(9,5,5);LO11_S1(9,6,6);LO11_S1(9,7,7);
LO11_E1(0);LO11_E1(1);LO11_E1(2);LO11_E1(3);LO11_E1(4);LO11_E1(5);LO11_E1(6);LO11_E1(7);
return (p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok);
}
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u) {
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);
u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 p_odd32=p_odd|(p_odd<<16u),t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);
u32 is_O=O_lanes&p_odd32,act=(E_lanes&~p_odd32)|is_O;
u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);
u32 an2=act&~u2,ay2=act&u2;
u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));
u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));
u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if (u==0u) {
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);
nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);
nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
} else {
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;
nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;
nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u) {
u64 v=v_nxt;
if (u==0u) {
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
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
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
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL<<32u;
return st;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b < 32u;b++) st=bw_step1_free_u32(st);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t *out_w,u32 out_cap,u32 d_max,u32 max_iters) {
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL<<32u;
g_ext_reach[0].v=cur;
for (u32 b=0u;b < 32u;b++) {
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
g_ext_reach[b + 1u].v=cur;
if (!cur) return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
u64 vnext=g_ext_reach[32].v;
g_ext_valid[32].v=vnext;
for (u32 step=0u;step < 32u;step++) {
u32 b=31u - step;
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
if ((g_ext_valid[0].v&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;
g_ext_stk_su[0].v=2u;
for (u32 iter=0u;iter < max_iters&&sp<=32u;iter++) {
if (sp==32u) {
if (vis>=d_max) { high_deg=1u;break;}
vis++;
u32 w=0u - acc;
u32 ok=0u;
if (fmode==15u) {
ok=(((ds0_add(w,R44_DW15) + R44_DW14)&P1_FIBER_MASK)==0u)?1u:0u;
} else if (fmode==14u) {
ok=(((ds0_add(w,R44_DW14) + R44_DW13 - B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if (ok&&cnt < out_cap) out_w[cnt++].v=w;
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
if (u>=2u) {
sp--;
if (sp<=32u) {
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
g_ext_stk_su[sp].v=(u8)(((u + 1u)<<6u)|s);
u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u) + u + c_a1,sa2=(ca2_w&1u) + u + c_a2;
u32 se1=(ce1_w&1u) + u + c_e1,se2=(ce2_w&1u) + u + c_e2;
u32 sum_u=6u + (s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if ((sum_u&1u)==0u) {
u32 nceq=((sum_u>>1u) - 2u)&3u;
u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);
u32 sw=(nceq<<4u)|lane;
if (bit_u64_const(g_ext_valid[sp + 1u].v,sw)) {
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
if (high_deg||sp<=32u) return 0u;
return cnt;
}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt) {
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;
for (u32 hi=0u;hi < 65536u;hi++) {
u32 base=hi<<16u;
for (u32 lo=0u;lo < 65536u;lo++) {
u32 w=base|lo;
u32 chR=ec2^(ee2&(cer_md - w));
u32 chL=ec1^(ee1&(cel - w));
if ((chR - chL)==rhs) {
if (((ds0_add(w,dW) - ytgt)&P1_FIBER_MASK)==0u) {
res.ok=1u;res.w=w;return res;
}
}
}
}
return res;
}
LOCAL_NOINLINE root1_t find_f9_wit(u32 d9,u32 tgt,u32 start_w) {
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 w=start_w;
for (u32 hi=0u;hi < 65536u;hi++) {
for (u32 lo=0u;lo < 65536u;lo++) {
if (((ds0_add(w,d9) - tgt)&P1_FIBER_MASK)==0u) {
res.ok=1u;res.w=w;return res;
}
w++;
}
}
return res;
}
LOCAL_NOINLINE u32 verify_phase1_core_r44(const u32 S8[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 w17_core,u32 w18_core) {
u32 L[8],R[8];
L[0]=S8[0];L[1]=S8[1];L[2]=S8[2];L[3]=S8[3];L[4]=S8[4];L[5]=S8[5];L[6]=S8[6];L[7]=S8[7];
R[0]=S8[0];R[1]=S8[1];R[2]=S8[2];R[3]=S8[3];R[4]=S8[4];R[5]=S8[5];R[6]=S8[6];R[7]=S8[7];
#define V44_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
} while (0)
V44_STEP(SHA256_K_8,WL[8],WR[8]);V44_STEP(SHA256_K_9,WL[9],WR[9]);V44_STEP(SHA256_K_10,WL[10],WR[10]);
V44_STEP(SHA256_K_11,WL[11],WR[11]);V44_STEP(SHA256_K_12,WL[12],WR[12]);V44_STEP(SHA256_K_13,WL[13],WR[13]);
V44_STEP(SHA256_K_14,WL[14],WR[14]);V44_STEP(SHA256_K_15,WL[15],WR[15]);
V44_STEP(SHA256_K_16,w16_core,w16_core + R44_DW16);
V44_STEP(SHA256_K_17,w17_core,w17_core + R44_DW17);
V44_STEP(SHA256_K_18,w18_core,w18_core + R44_DW18);
g_p1_L19_0=L[0];g_p1_L19_1=L[1];g_p1_L19_2=L[2];g_p1_L19_3=L[3];
g_p1_L19_4=L[4];g_p1_L19_5=L[5];g_p1_L19_6=L[6];g_p1_L19_7=L[7];
V44_STEP(SHA256_K_19,R44_W19_L,R44_W19_L + R44_DW19);
V44_STEP(SHA256_K_20,R44_W20_REF,R44_W20_REF + B31_DK);
#undef V44_STEP
u32 bad=0u;
bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);
bad|=((L[0]&CORE_XA)^RING_APM)|((L[1]&CORE_XA)^RING_APM);
bad|=((L[4]&CORE_ME4)^CORE_VE4);
bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);
bad|=((L[3]^R[3])^B31_DK);
bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);
bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);
bad|=((L[7] - R[7])^CORE_DE18);
bad|=((L[0] - R44_W20_REF)^RING_CA)|((L[4] - R44_W20_REF)^RING_CE);
bad|=((L[1]&CG25_MASK_U0)^CG25_VAL_U0)|((L[5]&CG25_MASK_U2)^CG25_VAL_U2);
bad|=((R[7]&CG25_MASK_U4)^CG25_MASK_U4);
if (bad!=0u) return 0u;
u32 w21=0x11111111u,w22=0x22222222u,w23=0x33333333u;
u32 w7=w23 - s1(w21) - w16_core - s0(WL[8]);
u32 w6=w22 - s1(R44_W20_REF)- WL[15] - s0(w7);
u32 w5=w21 - s1(R44_W19_L) - WL[14] - s0(w6);
u32 w4=R44_W20_REF - s1(w18_core) - WL[13] - s0(w5);
u32 w3=R44_W19_L - s1(w17_core) - WL[12] - s0(w4);
u32 w2=w18_core - s1(w16_core) - WL[11] - s0(w3);
u32 w1=w17_core - s1(WL[15]) - WL[10] - s0(w2);
u32 w0=w16_core - s1(WL[14]) - WL[9] - s0(w1);
u32 ML[31],MR[31];
ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;
ML[4]=w4;MR[4]=w4;ML[5]=w5;MR[5]=w5;ML[6]=w6;MR[6]=w6;ML[7]=w7;MR[7]=w7;
ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];
ML[11]=WL[11];MR[11]=WR[11];ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];
ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];
ML[16]=s1(ML[14]) + ML[9] + s0(ML[1]) + ML[0];
MR[16]=s1(MR[14]) + MR[9] + s0(MR[1]) + MR[0];
ML[17]=s1(ML[15]) + ML[10] + s0(ML[2]) + ML[1];
MR[17]=s1(MR[15]) + MR[10] + s0(MR[2]) + MR[1];
ML[18]=s1(ML[16]) + ML[11] + s0(ML[3]) + ML[2];
MR[18]=s1(MR[16]) + MR[11] + s0(MR[3]) + MR[2];
ML[19]=s1(ML[17]) + ML[12] + s0(ML[4]) + ML[3];
MR[19]=s1(MR[17]) + MR[12] + s0(MR[4]) + MR[3];
ML[20]=s1(ML[18]) + ML[13] + s0(ML[5]) + ML[4];
MR[20]=s1(MR[18]) + MR[13] + s0(MR[5]) + MR[4];
ML[21]=s1(ML[19]) + ML[14] + s0(ML[6]) + ML[5];
MR[21]=s1(MR[19]) + MR[14] + s0(MR[6]) + MR[5];
ML[22]=s1(ML[20]) + ML[15] + s0(ML[7]) + ML[6];
MR[22]=s1(MR[20]) + MR[15] + s0(MR[7]) + MR[6];
ML[23]=s1(ML[21]) + ML[16] + s0(ML[8]) + ML[7];
MR[23]=s1(MR[21]) + MR[16] + s0(MR[8]) + MR[7];
ML[24]=s1(ML[22]) + ML[17] + s0(ML[9]) + ML[8];
MR[24]=s1(MR[22]) + MR[17] + s0(MR[9]) + MR[8];
ML[25]=s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9];
MR[25]=s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
ML[26]=s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10];
MR[26]=s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
ML[27]=s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11];
MR[27]=s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
ML[28]=s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12];
MR[28]=s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
ML[29]=s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13];
MR[29]=s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
ML[30]=s1(ML[28]) + ML[23] + s0(ML[15]) + ML[14];
MR[30]=s1(MR[28]) + MR[23] + s0(MR[15]) + MR[14];
u32 sbad=0u;
sbad|=((MR[16] - ML[16])^R44_DW16)&P1_FIBER_MASK;
sbad|=((MR[17] - ML[17])^R44_DW17)&P1_FIBER_MASK;
sbad|=((MR[18] - ML[18])^R44_DW18)&P1_FIBER_MASK;
sbad|=((MR[19] - ML[19])^R44_DW19)&P1_FIBER_MASK;
sbad|=((MR[20] - ML[20])^B31_DK)&P1_FIBER_MASK;
sbad|=((MR[21] - ML[21])|(MR[22] - ML[22])|(MR[23] - ML[23])|(MR[24] - ML[24]))&P1_FIBER_MASK;
sbad|=((MR[25] - ML[25])|(MR[26] - ML[26])|(MR[27] - ML[27])|(MR[28] - ML[28]))&P1_FIBER_MASK;
sbad|=((MR[29] - ML[29])^B31_DK)&P1_FIBER_MASK;
sbad|=(MR[30] - ML[30])&P1_FIBER_MASK;
u32 y16=ds0_add(w16_core,R44_DW16) + R44_DW15;
u32 f16_ok=((((y16 + IMG_DS1_4)&P1_FIBER_MASK)==0u)||
(((y16 + IMG_DS1_5)&P1_FIBER_MASK)==0u))?1u:0u;
if (!f16_ok) sbad|=1u;
sbad|=(ds0_add(WL[8],R44_DW8) - R44_NEG_DW16)&P1_FIBER_MASK;
sbad|=(ds0_add(WL[9],WR[9] - WL[9]) - R44_T9)&P1_FIBER_MASK;
if (sbad!=0u) return 0u;
return 1u;
}
LOCAL_NOINLINE u32 phase1_close_f16_survivor(void) {
f16_surv_t sv=g_surv_f16;
u32 EL13=sv.EL13_b - sv.w17,ER13=sv.ER13_b - sv.w17;
u32 AL9=EL13 - sv.T1_13_L,AR9=ER13 - sv.T1_13_R;
u32 T1_12_L=sv.T1_12_Lb - MAJ(sv.AL11,sv.AL10,AL9);
u32 T1_12_R=sv.T1_12_Rb - MAJ(sv.AR11,sv.AR10,AR9);
u32 CE12_L=sv.CE12_Lb - CH(sv.EL15,sv.EL14,EL13);
u32 CE12_R=sv.CE12_Rb - CH(sv.ER15,sv.ER14,ER13);
u32 EL12=CE12_L - sv.w16,ER12=CE12_R - (sv.w16 + R44_DW16);
u32 AL8=EL12 - T1_12_L,AR8=ER12 - T1_12_R;
u32 T1_11_L=sv.AL11 - S0(sv.AL10) - MAJ(sv.AL10,AL9,AL8);
u32 T1_11_R=sv.AR11 - S0(sv.AR10) - MAJ(sv.AR10,AR9,AR8);
u32 CE11_L=sv.T1_15_L - S1(sv.EL14) - CH(sv.EL14,EL13,EL12) - SHA256_K_15;
u32 CE11_R=sv.T1_15_R - S1(sv.ER14) - CH(sv.ER14,ER13,ER12) - SHA256_K_15;
u32 rhs15=((sv.AR10 - sv.AL10) - (S0(AR9) - S0(AL9))) - ((sv.T1_14_R - sv.T1_14_L) - (S1(ER13) - S1(EL13)) - R44_DW14);
lsbeq_t eq15={AR9,AR8,AL9,AL8,ER13,ER12,EL13,EL12,CE11_R - T1_11_R - R44_DW15,CE11_L - T1_11_L,CE11_R - R44_DW15,CE11_L,rhs15};
if (!bitwave_lsb_exists_full(eq15)) return 0u;
u32 n15=extract_lsbeq_fiber(eq15,15u,g_r15_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW12=R44_DW19 - ds1_add(sv.w17,R44_DW17);
u32 dW11=R44_DW18 - ds1_add(sv.w16,R44_DW16);
u32 y13=0u - dW12;
u32 y12=B31_DK - dW11;
for (u32 i15=0u;i15 < n15&&g_win_n_eq14 < P1_CAP_EQ14&&g_win_n_f9 < P1_CAP_F9;i15++) {
u32 w15=g_r15_buf[i15].v;
u32 EL11=CE11_L - w15,ER11=CE11_R - (w15 + R44_DW15);
u32 AL7=EL11 - T1_11_L,AR7=ER11 - T1_11_R;
if (AL7!=AR7) continue;
u32 T1_10_L=sv.AL10 - S0(AL9) - MAJ(AL9,AL8,AL7);
u32 T1_10_R=sv.AR10 - S0(AR9) - MAJ(AR9,AR8,AL7);
u32 CE10_L=sv.T1_14_L - S1(EL13) - CH(EL13,EL12,EL11) - SHA256_K_14;
u32 CE10_R=sv.T1_14_R - S1(ER13) - CH(ER13,ER12,ER11) - SHA256_K_14;
u32 rhs14=((AR9 - AL9) - (S0(AR8) - S0(AL8))) - ((sv.T1_13_R - sv.T1_13_L) - (S1(ER12) - S1(EL12)) - R44_DW13);
lsbeq_t eq14={AR8,AL7,AL8,AL7,ER12,ER11,EL12,EL11,CE10_R - T1_10_R - R44_DW14,CE10_L - T1_10_L,CE10_R - R44_DW14,CE10_L,rhs14};
if (!bitwave_lsb_exists_full(eq14)) continue;
g_win_n_eq14++;
u32 n14=extract_lsbeq_fiber(eq14,14u,g_r14_buf,P1_OUT_CAP_R14,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW10=R44_DW17 - ds1_add(w15,R44_DW15);
u32 y11=0u - R44_DW19 - dW10;
for (u32 i14=0u;i14 < n14&&g_win_n_r13 < P1_CAP_R13&&g_win_n_f9 < P1_CAP_F9;i14++) {
u32 w14=g_r14_buf[i14].v;
u32 EL10=CE10_L - w14,ER10=CE10_R - (w14 + R44_DW14);
u32 AL6=EL10 - T1_10_L,AR6=ER10 - T1_10_R;
if (AL6!=AR6) continue;
u32 T1_9_L=AL9 - S0(AL8) - MAJ(AL8,AL7,AL6);
u32 T1_9_R=AR9 - S0(AR8) - MAJ(AR8,AL7,AL6);
u32 CE9_L=sv.T1_13_L - S1(EL12) - CH(EL12,EL11,EL10) - SHA256_K_13;
u32 CE9_R=sv.T1_13_R - S1(ER12) - CH(ER12,ER11,ER10) - SHA256_K_13;
if ((CE9_R - CE9_L - R44_DW13)!=(T1_9_R - T1_9_L)) continue;
g_win_n_r13++;
u32 dW9=R44_DW16 - ds1_add(w14,R44_DW14);
u32 y10=0u - R44_DW18 - dW9;
u32 rhs13=(T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - dW12 - R44_DW8;
root1_t r13=find_rch_exact(ER11,ER10,EL11,EL10,CE9_R - R44_DW13,CE9_L,rhs13,R44_DW13,y13);
if (!r13.ok) continue;
u32 w13=r13.w;
u32 EL9=CE9_L - w13,ER9=CE9_R - (w13 + R44_DW13);
u32 A5=EL9 - T1_9_L;
u32 T1_8_L=AL8 - S0(AL7) - MAJ(AL7,AL6,A5);
u32 CE8_L=T1_12_L - S1(EL11) - CH(EL11,EL10,EL9) - SHA256_K_12;
u32 CE8_R=T1_12_R - S1(ER11) - CH(ER11,ER10,ER9) - SHA256_K_12;
if ((CE8_R - CE8_L - dW12)!=R44_DW8) continue;
if (g_win_n_r12>=P1_CAP_R12) continue;
g_win_n_r12++;
u32 rhs12=(T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - dW11;
root1_t r12=find_rch_exact(ER10,ER9,EL10,EL9,CE8_R - dW12,CE8_L,rhs12,dW12,y12);
if (!r12.ok) continue;
u32 w12=r12.w;
u32 EL8=CE8_L - w12,ER8=CE8_R - (w12 + dW12);
if ((ER8 - EL8)!=R44_DW8) continue;
u32 A4=EL8 - T1_8_L;
u32 CE7_L=T1_11_L - S1(EL10) - CH(EL10,EL9,EL8) - SHA256_K_11;
u32 CE7_R=T1_11_R - S1(ER10) - CH(ER10,ER9,ER8) - SHA256_K_11;
if ((CE7_R - CE7_L)!=dW11) continue;
if (g_win_n_r11>=P1_CAP_R11) continue;
g_win_n_r11++;
u32 rhs11=(T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - dW10;
root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R - dW11,CE7_L,rhs11,dW11,y11);
if (!r11.ok) continue;
u32 w11=r11.w;
u32 E7=CE7_L - w11;
u32 CE6_L=T1_10_L - S1(EL9) - CH(EL9,EL8,E7) - SHA256_K_10;
u32 CE6_R=T1_10_R - S1(ER9) - CH(ER9,ER8,E7) - SHA256_K_10;
if ((CE6_R - CE6_L)!=dW10) continue;
if (g_win_n_r10>=P1_CAP_R10) continue;
g_win_n_r10++;
u32 rhs10=(T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
root1_t r10=find_rch_exact(ER8,E7,EL8,E7,CE6_R - dW10,CE6_L,rhs10,dW10,y10);
if (!r10.ok) continue;
u32 w10=r10.w;
u32 E6=CE6_L - w10;
g_win_n_f9++;
root1_t r9=find_f9_wit(dW9,R44_T9,sv.t4);
if (!r9.ok) continue;
u32 w9=r9.w;
u32 E5=T1_9_L - S1(EL8) - CH(EL8,E7,E6) - SHA256_K_9 - w9;
u32 E4=T1_8_L - S1(E7) - CH(E7,E6,E5) - SHA256_K_8 - R44_W8_WIT;
u32 S8[8]={AL7,AL6,A5,A4,E7,E6,E5,E4};
u32 WL[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT,w9,w10,w11,w12,w13,w14,w15};
u32 WR[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT + R44_DW8,w9 + dW9,w10 + dW10,
w11 + dW11,w12 + dW12,w13 + R44_DW13,w14 + R44_DW14,w15 + R44_DW15};
if (!verify_phase1_core_r44(S8,WL,WR,sv.w16,sv.w17,sv.w18)) continue;
if (g_ncores==0u) {
u32 A3=E7 - (AL7 - S0(AL6) - MAJ(AL6,A5,A4));
u32 A2=E6 - (AL6 - S0(A5) - MAJ(A5,A4,A3));
u32 A1=E5 - (A5 - S0(A4) - MAJ(A4,A3,A2));
u32 A0=E4 - (A4 - S0(A3) - MAJ(A3,A2,A1));
g_c_A0=A0;g_c_A1=A1;g_c_A2=A2;g_c_A3=A3;
g_c_A4=A4;g_c_A5=A5;g_c_A6=AL6;g_c_A7=AL7;
g_c_WL_9=w9;g_c_WL_10=w10;g_c_WL_11=w11;g_c_WL_12=w12;
g_c_WL_13=w13;g_c_WL_14=w14;g_c_WL_15=w15;
g_c_W16=sv.w16;g_c_W17=sv.w17;g_c_W18=sv.w18;
g_c_DW9=dW9;g_c_DW10=dW10;g_c_DW11=dW11;g_c_DW12=dW12;
g_c_A1MS0=A1 - S0(A0);
g_c_W16N=sv.w16 - s1(w14) - w9 - A0;
g_c_L19_0=g_p1_L19_0;g_c_L19_1=g_p1_L19_1;g_c_L19_2=g_p1_L19_2;g_c_L19_3=g_p1_L19_3;
g_c_L19_4=g_p1_L19_4;g_c_L19_5=g_p1_L19_5;g_c_L19_6=g_p1_L19_6;g_c_L19_7=g_p1_L19_7;
g_ncores=1u;
return 1u;
}
}
}
return 0u;
}
static r44v3_outer_t g_p1_o;
static u32 g_out_AL12,g_out_AR12,g_out_T1_16_L,g_out_T1_16_R,g_out_T1_15_L,g_out_T1_15_R;
static u32 g_out_T1_12_Lb,g_out_T1_12_Rb,g_out_CE12_Lb,g_out_CE12_Rb;
static u64 g_p1_n_f16;
static u32 g_p1_win_done;
static u32 g_p1_q_lo,g_p1_p17_lo,g_p1_p18_lo,g_p1_ex1_lo;
static u32 g_p1_q_hi,g_p1_p17_hi,g_p1_p18_hi,g_p1_ex1_hi;
static u64 g_win_q_hi,g_win_p17_hi,g_win_p18_hi,g_win_ex1_hi,g_win_eq17,g_win_f16_lo11;
static u32 g_leaf_w17,g_leaf_w18;
static u32 g_f16_ca1,g_f16_ca2,g_f16_ce1,g_f16_ce2;
static u32 g_f16_mar_b,g_f16_mar_x,g_f16_mal_b,g_f16_mal_x;
static u32 g_f16_cer_b,g_f16_cer_e,g_f16_cel_b,g_f16_cel_e,g_f16_rhs16;
static u32 g_f16_h_AL10,g_f16_h_AR10,g_f16_h_EL14,g_f16_h_ER14;
static u32 g_f16_h_T1_13_L,g_f16_h_T1_13_R,g_f16_h_EL13_b,g_f16_h_ER13_b,g_f16_cw17,g_f16_cw18;
static u32 g_in_A19,g_in_db,g_in_gb,g_in_hb,g_in_ER17,g_in_AL17;
ALWAYS_INLINE void bool_unpack_r44_outer_0(void) { g_in_A19=0xf21c12c4u|(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r44_outer_1(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_2(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_3(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r44_outer_4(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_5(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_6(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r44_outer_7(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL17=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_8(void) { g_in_A19=0xf21c12c4u|(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER17=0x40000200u|((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void eq17_leaf_full32(void) {
u32 ca1=g_f16_ca1,ca2=g_f16_ca2,ce1=g_f16_ce1,ce2=g_f16_ce2;
u32 mar_b=g_f16_mar_b,mar_x=g_f16_mar_x,mal_b=g_f16_mal_b,mal_x=g_f16_mal_x;
u32 cer_b=g_f16_cer_b,cer_e=g_f16_cer_e,cel_b=g_f16_cel_b,cel_e=g_f16_cel_e,rhs16=g_f16_rhs16;
u32 w16=0x8f387479u;
u32 hit16=0u,win_w16=0u;
#define CHK_F16_STEP(gx) do { \
w16^=(gx);\
u32 mR=mar_b^(mar_x&(ca1 - w16));\
u32 mL=mal_b^(mal_x&(ca2 - w16));\
u32 cR=cer_b^(cer_e&(ce1 - w16));\
u32 cL=cel_b^(cel_e&(ce2 - w16));\
u32 eq=(u32)((mR + cL)==(mL + cR + rhs16));\
hit16|=eq;\
win_w16=eq?w16:win_w16;\
} while (0)
CHK_F16_STEP(0x00000000u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00440000u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00840801u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00440000u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x40800204u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00440000u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00840801u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
CHK_F16_STEP(0x00440000u);CHK_F16_STEP(0x00000080u);CHK_F16_STEP(0x00020801u);CHK_F16_STEP(0x00000080u);
#undef CHK_F16_STEP
if (hit16&&g_p1_n_f16 < P1_CAP_F16&&!g_p1_win_done) {
g_p1_n_f16++;
turboshake128_block_1344();
g_surv_f16.AL12=g_out_AL12;g_surv_f16.AR12=g_out_AR12;
g_surv_f16.AL11=g_p1_o.AL11;g_surv_f16.AR11=g_p1_o.AR11;
g_surv_f16.AL10=g_f16_h_AL10;g_surv_f16.AR10=g_f16_h_AR10;
g_surv_f16.EL15=g_p1_o.EL15;g_surv_f16.ER15=g_p1_o.ER15;
g_surv_f16.EL14=g_f16_h_EL14;g_surv_f16.ER14=g_f16_h_ER14;
g_surv_f16.T1_16_L=g_out_T1_16_L;g_surv_f16.T1_16_R=g_out_T1_16_R;
g_surv_f16.T1_15_L=g_out_T1_15_L;g_surv_f16.T1_15_R=g_out_T1_15_R;
g_surv_f16.T1_14_L=g_p1_o.cEL14 - g_p1_o.cAL10;g_surv_f16.T1_14_R=g_p1_o.cER14 - g_p1_o.cAR10;
g_surv_f16.T1_13_L=g_f16_h_T1_13_L;g_surv_f16.T1_13_R=g_f16_h_T1_13_R;
g_surv_f16.T1_12_Lb=g_out_T1_12_Lb;g_surv_f16.T1_12_Rb=g_out_T1_12_Rb;
g_surv_f16.CE12_Lb=g_out_CE12_Lb;g_surv_f16.CE12_Rb=g_out_CE12_Rb;
g_surv_f16.EL13_b=g_f16_h_EL13_b;g_surv_f16.ER13_b=g_f16_h_ER13_b;
g_surv_f16.w17=g_f16_cw17;g_surv_f16.w18=g_f16_cw18;g_surv_f16.w16=win_w16;g_surv_f16.t4=(u32)(g_ts_0);
if (phase1_close_f16_survivor()) g_p1_win_done=1u;
}
}
LOCAL_NOINLINE void eq17_leaf_v10(void) {
u32 cw17=g_leaf_w17,cw18=g_leaf_w18;
g_win_eq17++;
u32 h_EL14=g_p1_o.cEL14 - cw18,h_ER14=g_p1_o.cER14 - cw18;
u32 h_AL10=g_p1_o.cAL10 - cw18,h_AR10=g_p1_o.cAR10 - cw18;
u32 h_EL13_b=g_p1_o.EL13_cL - (g_p1_o.ne16L&h_EL14),h_ER13_b=g_p1_o.EL13_cR - (g_p1_o.ne16R&h_ER14);
u32 T1_13_cL=0u - g_p1_o.bA9L,T1_13_cR=0u - g_p1_o.bA9R;
u32 h_T1_13_L=T1_13_cL - (g_p1_o.a1211xL&h_AL10),h_T1_13_R=T1_13_cR - (g_p1_o.a1211xR&h_AR10);
u32 EL13=h_EL13_b - cw17,ER13=h_ER13_b - cw17;
u32 AL9=EL13 - h_T1_13_L,AR9=ER13 - h_T1_13_R;
u32 T1_12_L=g_out_T1_12_Lb - MAJ(g_p1_o.AL11,h_AL10,AL9),T1_12_R=g_out_T1_12_Rb - MAJ(g_p1_o.AR11,h_AR10,AR9);
u32 CE12_L=g_out_CE12_Lb - CH(g_p1_o.EL15,h_EL14,EL13),CE12_R=g_out_CE12_Rb - CH(g_p1_o.ER15,h_ER14,ER13);
u32 rhs16=((g_p1_o.AR11 - g_p1_o.AL11) - (bool_S0_64(h_AR10) - bool_S0_64(h_AL10)))
- ((g_out_T1_15_R - g_out_T1_15_L) - (bool_S1_64(h_ER14) - bool_S1_64(h_EL14)) - R44_DW15);
u32 ca1=CE12_R - T1_12_R - R44_DW16,ca2=CE12_L - T1_12_L;
u32 ce1=CE12_R - R44_DW16,ce2=CE12_L;
u32 mar_b=h_AR10&AR9,mar_x=h_AR10^AR9;
u32 mal_b=h_AL10&AL9,mal_x=h_AL10^AL9;
u32 cer_b=h_ER14&ER13,cer_e=~h_ER14;
u32 cel_b=h_EL14&EL13,cel_e=~h_EL14;
if (bool_chk_f16_lo11_8pfx(ca1,ca2,ce1,ce2,mar_b,mar_x,mal_b,mal_x,cer_b,cer_e,cel_b,cel_e,rhs16)) {
g_win_f16_lo11++;
g_f16_ca1=ca1;g_f16_ca2=ca2;g_f16_ce1=ce1;g_f16_ce2=ce2;
g_f16_mar_b=mar_b;g_f16_mar_x=mar_x;g_f16_mal_b=mal_b;g_f16_mal_x=mal_x;
g_f16_cer_b=cer_b;g_f16_cer_e=cer_e;g_f16_cel_b=cel_b;g_f16_cel_e=cel_e;g_f16_rhs16=rhs16;
g_f16_h_AL10=h_AL10;g_f16_h_AR10=h_AR10;g_f16_h_EL14=h_EL14;g_f16_h_ER14=h_ER14;
g_f16_h_T1_13_L=h_T1_13_L;g_f16_h_T1_13_R=h_T1_13_R;
g_f16_h_EL13_b=h_EL13_b;g_f16_h_ER13_b=h_ER13_b;g_f16_cw17=cw17;g_f16_cw18=cw18;
eq17_leaf_full32();
}
}
LOCAL_NOINLINE void dfs_D1_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v10();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b28(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_28(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_28(g_p1_o,cs,p0);
u32 cw17=bool_snap0_28_10000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_29(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_29(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D1_b30(mx0,xx0,cw17,w18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_25(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_25(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_26(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_26(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx2=bool_slice1_carry_26(g_p1_o,mx1,xx1,w17,cw18);
u32 px2=bool_pre18_chk_27(g_p1_o,csx2,cw18);
u32 qx2=bool_post17_chk1_27(g_p1_o,csx2,px2,w17);
if ((qx2>>8u)&1u) {
u32 mx2=bool_pack_mid(csx2,px2,qx2);
u32 xx2=bool_pack_cx(px2,qx2);
dfs_D1_b28(mx2,xx2,w17,cw18);
}
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D1_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b21(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_21(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_21(g_p1_o,cs,p0);
u32 cw17=bool_snap0_21_00200000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D1_b22(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00200000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_D1_b21(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D1_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D1_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v10();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b28(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_28(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_28(g_p1_o,cs,p0);
u32 cw17=bool_snap0_28_10000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_29(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_29(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D0_b30(mx0,xx0,cw17,w18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b27(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_27(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_27(g_p1_o,cs,p0);
u32 cw17=bool_snap0_27_88000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D0_b28(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_88000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_25(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_25(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_26(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_26(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_D0_b27(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D0_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b21(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_21(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_21(g_p1_o,cs,p0);
u32 cw17=bool_snap0_21_00200000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D0_b22(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00200000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_D0_b21(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D0_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D0_b16(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_16(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw17=bool_snap0_16_00010000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D0_b17(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00010000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D_split_b15(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_14(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_15(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_15(g_p1_o,cs,p0);
if (bool_chk_c15(w17,qd)) {
u32 cm1=bool_pack_mid(cs,p0,qd);
u32 cx1=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_15(g_p1_o,cm1,cx1,bool_tog_88018000(w17),w18);
u32 px0=bool_pre18_chk_16(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_16(g_p1_o,csx0,px0,bool_tog_88018000(w17));
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D1_b17(mx0,xx0,bool_tog_88018000(w17),w18);
}
}
qd=bool_adv_q(qd);
if ((qd>>16u)&1u) {
u32 cm0=bool_pack_mid(cs,p0,qd);
u32 cx0=bool_pack_cx(p0,qd);
dfs_D0_b16(cm0,cx0,w17,w18);
}
}
LOCAL_NOINLINE void dfs_D_b13(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_13(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_13(g_p1_o,cs,w17);
u32 cw18=bool_snap0_13_10002000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_13(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_14(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_14(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_D_split_b15(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_10002000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D_b12(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_12(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_12(g_p1_o,cs,p0);
u32 cw17=bool_snap0_12_00801000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_D_b13(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00801000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D_b11(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_11(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_11(g_p1_o,cs,w17);
u32 cw18=bool_snap0_11_00000800(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_11(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_D_b12(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000800(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_D_b10(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_10(g_p1_o,cs);
u32 qctx=bool_post17_qctx_10(g_p1_o,cs,pd);
u32 cw18=bool_snap0_10_80084400(w18);
u32 cw17_0=bool_snap0_10_2a000400(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_10(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_D_b11(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_2a000400(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_80084400(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_D_b9(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_9(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_9(g_p1_o,cs,w17);
u32 cw18=bool_snap0_9_00000200(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_9(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_D_b10(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000200(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v10();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b28(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_28(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_28(g_p1_o,cs,p0);
u32 cw17=bool_snap0_28_10000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_29(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_29(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B1_b30(mx0,xx0,cw17,w18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_25(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_25(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_26(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_26(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx2=bool_slice1_carry_26(g_p1_o,mx1,xx1,w17,cw18);
u32 px2=bool_pre18_chk_27(g_p1_o,csx2,cw18);
u32 qx2=bool_post17_chk1_27(g_p1_o,csx2,px2,w17);
if ((qx2>>8u)&1u) {
u32 mx2=bool_pack_mid(csx2,px2,qx2);
u32 xx2=bool_pack_cx(px2,qx2);
dfs_B1_b28(mx2,xx2,w17,cw18);
}
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B1_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b21(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_21(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_21(g_p1_o,cs,p0);
u32 cw17=bool_snap0_21_00200000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B1_b22(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00200000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_B1_b21(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B1_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B1_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v10();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b28(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_28(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_28(g_p1_o,cs,p0);
u32 cw17=bool_snap0_28_10000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_29(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_29(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B0_b30(mx0,xx0,cw17,w18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b27(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_27(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_27(g_p1_o,cs,p0);
u32 cw17=bool_snap0_27_88000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B0_b28(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_88000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_25(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_25(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_26(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_26(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_B0_b27(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B0_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b21(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_21(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_21(g_p1_o,cs,p0);
u32 cw17=bool_snap0_21_00200000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B0_b22(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00200000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_B0_b21(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B0_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B0_b16(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_16(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw17=bool_snap0_16_00010000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B0_b17(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00010000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B_split_b15(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_14(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_15(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_15(g_p1_o,cs,p0);
if (bool_chk_c15(w17,qd)) {
u32 cm1=bool_pack_mid(cs,p0,qd);
u32 cx1=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_15(g_p1_o,cm1,cx1,bool_tog_88018000(w17),w18);
u32 px0=bool_pre18_chk_16(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_16(g_p1_o,csx0,px0,bool_tog_88018000(w17));
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B1_b17(mx0,xx0,bool_tog_88018000(w17),w18);
}
}
qd=bool_adv_q(qd);
if ((qd>>16u)&1u) {
u32 cm0=bool_pack_mid(cs,p0,qd);
u32 cx0=bool_pack_cx(p0,qd);
dfs_B0_b16(cm0,cx0,w17,w18);
}
}
LOCAL_NOINLINE void dfs_B_b13(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_13(g_p1_o,cs);
u32 qctx=bool_post17_qctx_13(g_p1_o,cs,pd);
u32 cw18=bool_snap0_13_10002000(w18);
u32 cw17_0=bool_snap0_13_00002000(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_13(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_14(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_14(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_B_split_b15(mx0,xx0,cw17,cw18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_00002000(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_10002000(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_B_b12(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_12(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_12(g_p1_o,cs,p0);
u32 cw17=bool_snap0_12_00801000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_B_b13(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00801000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B_b11(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_11(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_11(g_p1_o,cs,w17);
u32 cw18=bool_snap0_11_00000800(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_11(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_B_b12(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000800(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_B_b10(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_10(g_p1_o,cs);
u32 qctx=bool_post17_qctx_10(g_p1_o,cs,pd);
u32 cw18=bool_snap0_10_80084400(w18);
u32 cw17_0=bool_snap0_10_2a000400(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_10(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_B_b11(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_2a000400(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_80084400(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_B_b9(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_9(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_9(g_p1_o,cs,w17);
u32 cw18=bool_snap0_9_00000200(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_9(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_B_b10(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000200(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_split_b8(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_8(g_p1_o,cs);
u32 qctx=bool_post17_qctx_8(g_p1_o,cs,pd);
u32 cw18=bool_snap0_8_20100100(w18);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_8(g_p1_o,cs,pd,qctx);
if ((qd>>16u)&1u) {
u32 cm0=bool_pack_mid(cs,pd,qd);
u32 cx0=bool_pack_cx(pd,qd);
dfs_B_b9(cm0,cx0,w17,cw18);
}
qd=bool_adv_q(qd);
if ((qd>>16u)&1u) {
u32 cm1=bool_pack_mid(cs,pd,qd);
u32 cx1=bool_pack_cx(pd,qd);
dfs_D_b9(cm1,cx1,bool_tog_00000300(w17),cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_20100100(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_S_b7(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_7(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_7(g_p1_o,cs,w17);
u32 cw18=bool_snap0_7_00000080(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_7(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_split_b8(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000080(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_S_b6(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_6(g_p1_o,cs);
u32 qctx=bool_post17_qctx_6(g_p1_o,cs,pd);
u32 cw18=bool_snap0_6_00811040(w18);
u32 cw17_0=bool_snap0_6_00000040(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_6(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_S_b7(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000040(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00811040(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_A_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v10();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b28(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_28(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_28(g_p1_o,cs,p0);
u32 cw17=bool_snap0_28_10000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_29(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_29(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_A_b30(mx0,xx0,cw17,w18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b27(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_27(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_27(g_p1_o,cs,p0);
u32 cw17=bool_snap0_27_88000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_A_b28(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_88000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_25(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_25(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_26(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_26(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_A_b27(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_A_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b21(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_21(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_21(g_p1_o,cs,p0);
u32 cw17=bool_snap0_21_00200000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_A_b22(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00200000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_A_b21(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_A_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b16(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_16(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw17=bool_snap0_16_00010000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_A_b17(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00010000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b13(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_13(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_13(g_p1_o,cs,w17);
u32 cw18=bool_snap0_13_10002000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_13(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_14(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_14(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_14(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_15(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_15(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_A_b16(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_10002000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b12(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_12(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_12(g_p1_o,cs,p0);
u32 cw17=bool_snap0_12_00801000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_A_b13(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00801000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b11(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_11(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_11(g_p1_o,cs,w17);
u32 cw18=bool_snap0_11_00000800(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_11(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_A_b12(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000800(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b10(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_10(g_p1_o,cs);
u32 qctx=bool_post17_qctx_10(g_p1_o,cs,pd);
u32 cw18=bool_snap0_10_80084400(w18);
u32 cw17_0=bool_snap0_10_2a000400(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_10(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_A_b11(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_2a000400(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_80084400(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_A_b9(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_9(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_9(g_p1_o,cs,w17);
u32 cw18=bool_snap0_9_00000200(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_9(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_A_b10(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000200(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b8(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_8(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_8(g_p1_o,cs,w17);
u32 cw18=bool_snap0_8_20100100(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_8(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_A_b9(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_20100100(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b7(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_7(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_7(g_p1_o,cs,w17);
u32 cw18=bool_snap0_7_00000080(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_7(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_A_b8(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000080(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_A_b6(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_6(g_p1_o,cs);
u32 qctx=bool_post17_qctx_6(g_p1_o,cs,pd);
u32 cw18=bool_snap0_6_00811040(w18);
u32 cw17_0=bool_snap0_6_00000040(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_6(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_A_b7(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000040(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00811040(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_split_b5(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_5(g_p1_o,cs);
u32 qctx=bool_post17_qctx_5(g_p1_o,cs,pd);
u32 cw18=bool_snap0_5_00000020(w18);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_5(g_p1_o,cs,pd,qctx);
if ((qd>>16u)&1u) {
u32 cm0=bool_pack_mid(cs,pd,qd);
u32 cx0=bool_pack_cx(pd,qd);
dfs_S_b6(cm0,cx0,w17,cw18);
}
qd=bool_adv_q(qd);
if ((qd>>16u)&1u) {
u32 cm1=bool_pack_mid(cs,pd,qd);
u32 cx1=bool_pack_cx(pd,qd);
dfs_A_b6(cm1,cx1,bool_tog_04002920(w17),cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000020(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_T_b3(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_3(g_p1_o,cs);
u32 qctx=bool_post17_qctx_3(g_p1_o,cs,pd);
u32 cw18=bool_snap0_3_00000008(w18);
u32 cw17_0=bool_snap0_3_00000008(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_3(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_3(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_4(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_4(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_split_b5(mx0,xx0,cw17,cw18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000008(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000008(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_T_b2(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_2(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_2(g_p1_o,cs,p0);
u32 cw17=bool_snap0_2_00000004(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_T_b3(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000004(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_T_b1(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_1(g_p1_o,cs);
u32 qctx=bool_post17_qctx_1(g_p1_o,cs,pd);
u32 cw18=bool_snap0_1_00000002(w18);
u32 cw17_0=bool_snap0_1_00000002(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_1(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_T_b2(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000002(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000002(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_T_b0(u32 cs_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=cs_in;
u32 pd=bool_pre18_chk_dual_0(g_p1_o,cs);
u32 qctx=bool_post17_qctx_0(g_p1_o,cs,pd);
u32 cw18=bool_snap0_0_00200015(w18);
u32 cw17_0=bool_snap0_0_00000001(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_0(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_T_b1(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000001(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00200015(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
ALWAYS_INLINE void bool_eval_outer_r44(void) {
const u32 A20=RING_CA + R44_W20_REF,E20=RING_CE + R44_W20_REF;
const u32 KW20L=SHA256_K_20 + R44_W20_REF,KW20R=SHA256_K_20 + (R44_W20_REF + B31_DK);
const u32 KW19L=SHA256_K_19 + R44_W19_L,KW19R=SHA256_K_19 + (R44_W19_L + R44_DW19);
const u32 K18R=SHA256_K_18 + R44_DW18;
const u32 K17R=SHA256_K_17 + R44_DW17;
const u32 DW8P16=R44_DW8 + R44_DW16;
const u32 S0_MA19=S0(CORE_M_A19),S0_DK=S0(B31_DK);
const u32 S1_ME20=S1(CORE_M_E20),S1_ME19=S1(CORE_M_E19);
u32 A19=g_in_A19;
u32 AL18=g_in_db|CORE_A1_19,AR18=g_in_db|CORE_A2_19;
u32 EL19=g_in_gb|(CORE_E1_20|CG25_VAL_U2),ER19=g_in_gb|(CORE_E2_20|CG25_VAL_U2);
u32 EL18=g_in_hb|CORE_E1_19,ER18=g_in_hb;
u32 ER17=g_in_ER17,EL17=bool_el17_from_er17(ER17);
u32 AL17=g_in_AL17,AR17=AL17^B31_DK;
u32 a20s=A20 - bool_S0_64(A19);
u32 xL18_17=AL18^AL17,xR18_17=xL18_17^(CORE_M_A19^B31_DK);
u32 x19_18L=A19^AL18,x19_18R=x19_18L^CORE_M_A19;
u32 T1_20_L=a20s - ((x19_18L&xL18_17)^AL18);
u32 T1_20_R=a20s - ((x19_18R&xR18_17)^AR18);
u32 AL16=E20 - T1_20_L,AR16=E20 - T1_20_R;
u32 s1e19L=bool_S1_64(EL19),s1e19R=s1e19L^S1_ME20;
u32 e18_17L=EL18^EL17,e18_17R=e18_17L^(CORE_M_E19^0x80000200u);
u32 EL16=T1_20_L - s1e19L - (EL17^(EL19&e18_17L)) - KW20L;
u32 ER16=T1_20_R - s1e19R - (ER17^(ER19&e18_17R)) - KW20R;
u32 xL17_16=AL17^AL16,xR17_16=AR17^AR16;
u32 s0a18L=bool_S0_64(AL18),s0a18R=s0a18L^S0_MA19;
u32 T1_19_L=A19 - (s0a18L + ((xL18_17&xL17_16)^AL17));
u32 T1_19_R=A19 - (s0a18R + ((xR18_17&xR17_16)^AR17));
u32 AL15=EL19 - T1_19_L,AR15=ER19 - T1_19_R;
u32 s1e18L=bool_S1_64(EL18),s1e18R=s1e18L^S1_ME19;
u32 EL15=T1_19_L - s1e18L - CH(EL18,EL17,EL16) - KW19L;
u32 ER15=T1_19_R - s1e18R - CH(ER18,ER17,ER16) - KW19R;
u32 xL16_15=AL16^AL15,xR16_15=AR16^AR15;
u32 s0a17L=bool_S0_64(AL17),s0a17R=s0a17L^S0_DK;
u32 T1_18_L=AL18 - (s0a17L + ((xL17_16&xL16_15)^AL16));
u32 T1_18_R=AR18 - (s0a17R + ((xR17_16&xR16_15)^AR16));
u32 AL14=EL18 - T1_18_L,AR14=ER18 - T1_18_R;
u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;
u32 T1_17_L=AL17 - (bool_S0_64(AL16) + ((xL16_15&xL15_14)^AL15));
u32 T1_17_R=AR17 - (bool_S0_64(AR16) + ((xR16_15&xR15_14)^AR15));
u32 AL13=EL17 - T1_17_L,AR13=ER17 - T1_17_R;
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T1_16_L=AL16 - (bool_S0_64(AL15) + ((xL15_14&xL14_13)^AL14));
u32 T1_16_R=AR16 - (bool_S0_64(AR15) + ((xR15_14&xR14_13)^AR14));
u32 AL12=EL16 - T1_16_L,AR12=ER16 - T1_16_R;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=AL15 - (bool_S0_64(AL14) + ((xL14_13&xL13_12)^AL13));
u32 T1_15_R=AR15 - (bool_S0_64(AR14) + ((xR14_13&xR13_12)^AR13));
u32 AL11=EL15 - T1_15_L,AR11=ER15 - T1_15_R;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 T1_14_L=AL14 - (bool_S0_64(AL13) + ((xL13_12&xL12_11)^AL12));
u32 T1_14_R=AR14 - (bool_S0_64(AR13) + ((xR13_12&xR12_11)^AR12));
u32 s1_er17=bool_S1_64(ER17);
u32 cEL14=T1_18_L - SHA256_K_18 - bool_s1_el17_from_er17(s1_er17) - CH(EL17,EL16,EL15);
u32 cER14=T1_18_R - K18R - s1_er17 - CH(ER17,ER16,ER15);
u32 T1_12_Lb=AL12 - bool_S0_64(AL11),T1_12_Rb=AR12 - bool_S0_64(AR11);
u32 CE12_Lb_nk=T1_16_L - bool_S1_64(EL15);
u32 CE12_Rb_nk=T1_16_R - bool_S1_64(ER15);
g_out_AL12=AL12;g_out_AR12=AR12;
g_out_T1_16_L=T1_16_L;g_out_T1_16_R=T1_16_R;
g_out_T1_15_L=T1_15_L;g_out_T1_15_R=T1_15_R;
g_out_T1_12_Lb=T1_12_Lb;g_out_T1_12_Rb=T1_12_Rb;
g_out_CE12_Lb=CE12_Lb_nk - SHA256_K_16;g_out_CE12_Rb=CE12_Rb_nk - SHA256_K_16;
g_p1_o.cEL14=cEL14;g_p1_o.cER14=cER14;
g_p1_o.cAL10=cEL14 - T1_14_L;g_p1_o.cAR10=cER14 - T1_14_R;
g_p1_o.EL13_cL=T1_17_L - SHA256_K_17 - bool_S1_64(EL16) - (EL16&EL15);
g_p1_o.EL13_cR=T1_17_R - K17R - bool_S1_64(ER16) - (ER16&ER15);
g_p1_o.ne16L=~EL16;g_p1_o.ne16R=~ER16;
g_p1_o.bA9L=bool_S0_64(AL12) + (AL12&AL11) - AL13;
g_p1_o.bA9R=bool_S0_64(AR12) + (AR12&AR11) - AR13;
g_p1_o.a1211xL=xL12_11;g_p1_o.a1211xR=xR12_11;
g_p1_o.AL11=AL11;g_p1_o.AR11=AR11;g_p1_o.EL15=EL15;g_p1_o.ER15=ER15;
g_p1_o.rhs17=DW8P16 - (CE12_Rb_nk - CE12_Lb_nk) + (T1_12_Rb - T1_12_Lb);
}
LOCAL_NOINLINE void phase1_eval_outer(void) {
bool_eval_outer_r44();
dfs_T_b0(P1_CS_INIT_V3,0x435c9680u,0x956a1434u);
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p17_hi >= P1_SUB_CAP_P17_HI || \
g_win_p18_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f16_lo11>=P1_SUB_CAP_F16_LO11||\
g_p1_n_f16>=P1_CAP_F16||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void) {
g_p1_q_lo=1u;g_p1_p17_lo=1u;g_p1_p18_lo=1u;g_p1_ex1_lo=1u;
g_win_q_hi=0ULL;g_win_p17_hi=0ULL;g_win_p18_hi=0ULL;g_win_ex1_hi=0ULL;
g_win_eq17=0ULL;g_win_f16_lo11=0ULL;
for (u64 blk=0ULL;blk < P1_SUB_BLKS;blk++) {
if (P1_SUB_STOP()) break;
turboshake128_block_1344();
g_p1_q_hi=0u;g_p1_p17_hi=0u;g_p1_p18_hi=0u;g_p1_ex1_hi=0u;
bool_unpack_r44_outer_0();phase1_eval_outer();
bool_unpack_r44_outer_1();phase1_eval_outer();
bool_unpack_r44_outer_2();phase1_eval_outer();
bool_unpack_r44_outer_3();phase1_eval_outer();
bool_unpack_r44_outer_4();phase1_eval_outer();
bool_unpack_r44_outer_5();phase1_eval_outer();
bool_unpack_r44_outer_6();phase1_eval_outer();
bool_unpack_r44_outer_7();phase1_eval_outer();
bool_unpack_r44_outer_8();phase1_eval_outer();
g_win_q_hi+=(u64)g_p1_q_hi;
g_win_p17_hi+=(u64)g_p1_p17_hi;
g_win_p18_hi+=(u64)g_p1_p18_hi;
g_win_ex1_hi+=(u64)g_p1_ex1_hi;
}
}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void) {
g_p1_n_f16=0ULL;g_p1_win_done=0u;
g_win_n_eq14=0ULL;g_win_n_r13=0ULL;g_win_n_r12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_f9=0ULL;
for (u64 sub=0ULL;sub < P1_N_SUB;sub++) {
if (g_p1_n_f16>=P1_CAP_F16||g_p1_win_done) break;
phase1_run_subwindow();
}
return g_p1_win_done;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
const u64 lim_w2=P1_G_WIN_W2,lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 w2=0ULL,w1=0ULL,w0=0ULL;
while (w2 < lim_w2||(w2==lim_w2&&(w1 < lim_hi||(w1==lim_hi&&w0 < lim_lo)))) {
if (phase1_run_window()) return 1u;
w0++;
if (w0==0ULL) { w1++;if (w1==0ULL) w2++;}
}
return (g_ncores > 0u)?1u:0u;
}
LOCAL_NOINLINE u32 confirm_candidate_r44(blk16_t b0,state8_t cv1) {
if (g_ncores==0u) return 0u;
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml,mr;
#define R44_BACK_STEP(rk, kval, tgt) do { \
u32 t2=S0(sa) + MAJ(sa,sb,sc);\
u32 t1=(tgt) - t2;\
u32 wr=t1 - sh - S1(se) - CH(se,sf,sg) - (kval);\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));\
} while (0)
R44_BACK_STEP(0,SHA256_K_0,g_c_A0);
R44_BACK_STEP(1,SHA256_K_1,g_c_A1);
R44_BACK_STEP(2,SHA256_K_2,g_c_A2);
R44_BACK_STEP(3,SHA256_K_3,g_c_A3);
R44_BACK_STEP(4,SHA256_K_4,g_c_A4);
R44_BACK_STEP(5,SHA256_K_5,g_c_A5);
R44_BACK_STEP(6,SHA256_K_6,g_c_A6);
R44_BACK_STEP(7,SHA256_K_7,g_c_A7);
#undef R44_BACK_STEP
ml.w[8]=R44_W8_WIT;mr.w[8]=R44_W8_WIT + R44_DW8;
ml.w[9]=g_c_WL_9;mr.w[9]=ml.w[9] + g_c_DW9;
ml.w[10]=g_c_WL_10;mr.w[10]=ml.w[10] + g_c_DW10;
ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11] + g_c_DW11;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12] + g_c_DW12;
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13] + R44_DW13;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14] + R44_DW14;
ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15] + R44_DW15;
u32 w16=s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
if (w16!=g_c_W16) return 0u;
u32 w17=s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
if (w17!=g_c_W17) return 0u;
u32 w18=s1(w16) + ml.w[11] + s0(ml.w[3]) + ml.w[2];
if (w18!=g_c_W18) return 0u;
u32 w19=s1(w17) + ml.w[12] + s0(ml.w[4]) + ml.w[3];
u32 dw19_k=w19^R44_W19_L;
if ((dw19_k&~R44_K6_SUP)!=0u) return 0u;
if ((((dw19_k>>4u)^(dw19_k>>23u))&1u)!=0u) return 0u;
if ((((dw19_k>>2u)^(dw19_k>>21u))&1u)!=0u) return 0u;
if ((((dw19_k>>2u)^(dw19_k>>30u))&1u)!=0u) return 0u;
u32 t1_19v=g_c_L19_7 + S1(g_c_L19_4) + CH(g_c_L19_4,g_c_L19_5,g_c_L19_6) + SHA256_K_19 + w19;
u32 a19_v=t1_19v + S0(g_c_L19_0) + MAJ(g_c_L19_0,g_c_L19_1,g_c_L19_2);
u32 e19_v=g_c_L19_3 + t1_19v;
u32 t1_20v=g_c_L19_6 + S1(e19_v) + CH(e19_v,g_c_L19_4,g_c_L19_5) + SHA256_K_20;
u32 ca_v=t1_20v + S0(a19_v) + MAJ(a19_v,g_c_L19_0,g_c_L19_1);
u32 ce_v=g_c_L19_2 + t1_20v;
u32 w20=s1(w18) + ml.w[13] + s0(ml.w[5]) + ml.w[4];
if (ds0_add(w20,B31_DK)!=(0u - R44_DW19)||ds1_add(w20,B31_DK)!=(0u - R44_DW15)) return 0u;
if (((ca_v + w20)&CORE_XA)!=RING_APM||((ce_v + w20)&CORE_ME4)!=CORE_VE4) return 0u;
if (g_win_n_g1>=R44_CAP_G1) return 0u;
g_win_n_g1++;
state8_t hl=compress44_reg(cv1,ml);
state8_t hr=compress44_reg(cv1,mr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if (diff!=0u) return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r44_out_m0[4u * (i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m1[4u * (i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m0[64u + 4u * (i)],ml.w[(i)]);\
store_u32_be(&g_r44_out_m1[64u + 4u * (i)],mr.w[(i)]);\
} while (0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);
OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);
OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r44_found=1u;
return 1u;
}
LOCAL_NOINLINE u32 run_window_r44(void) {
u32 a0_0=g_c_A0,a1s_0=g_c_A1MS0,w16n_0=g_c_W16N;
g_win_n_g1=0u;
#define R44_RND_MAJ(w, k) do { \
u32 _t1=h + bool_S1_64(e) + CH(e,f,g) + bool_add_const32_k((w),(k));\
u32 _xn=a^b;\
u32 _t2=bool_S0_64(a) + ((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
} while (0)
for (u32 so=0u;so < R44_SUB_OUT;so++) {
for (u32 si=0u;si < R44_SUB_IN;si++) {
turboshake128_block_1344();
blk16_t b0;
b0.w[0]=((u32)(g_ts_0));b0.w[1]=((u32)(g_ts_0>>32u));b0.w[2]=((u32)(g_ts_1));b0.w[3]=((u32)(g_ts_1>>32u));
b0.w[4]=((u32)(g_ts_2));b0.w[5]=((u32)(g_ts_2>>32u));b0.w[6]=((u32)(g_ts_3));b0.w[7]=((u32)(g_ts_3>>32u));
b0.w[8]=((u32)(g_ts_4));b0.w[9]=((u32)(g_ts_4>>32u));b0.w[10]=((u32)(g_ts_5));b0.w[11]=((u32)(g_ts_5>>32u));
b0.w[12]=((u32)(g_ts_6));b0.w[13]=((u32)(g_ts_6>>32u));b0.w[14]=((u32)(g_ts_7));
u32 w15_base=((u32)(g_ts_7>>32u));b0.w[15]=w15_base;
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
u32 t1_15_base=h15 + S1(e15) + CH(e15,f15,g15) + SHA256_K_15 + w15_base;
u32 a16_base=t1_15_base + S0(a15) + MAJ(a15,b15,c15);
u32 e16_base=d15 + t1_15_base;
u32 hw16=s1(b0.w[14]) + b0.w[9] + s0(b0.w[1]) + b0.w[0];
u32 c17=b0.w[10] + s0(b0.w[2]) + b0.w[1];
u32 hw18=s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
u32 c19=b0.w[12] + s0(b0.w[4]) + b0.w[3];
u32 hw20=s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
u32 hw20_k20=hw20 + SHA256_K_20;
u32 c21=b0.w[14] + s0(b0.w[6]) + b0.w[5];
u32 c22=s1(hw20) + s0(b0.w[7]) + b0.w[6];
u32 c23=hw16 + s0(b0.w[8]) + b0.w[7];
u32 c24=s0(b0.w[9]) + b0.w[8];
u32 c25=hw18 + s0(b0.w[10]) + b0.w[9];
u32 c26=s0(b0.w[11]) + b0.w[10];
u32 c27=hw20 + s0(b0.w[12]) + b0.w[11];
u32 c28=s0(b0.w[13]) + b0.w[12];
u32 c29=s0(b0.w[14]) + b0.w[13];
u32 s0_w16=s0(hw16),s0_w18=s0(hw18),s0_w20=s0(hw20);
u32 c_r16=g15 + SHA256_K_16 + hw16;
u32 c_r17=f15 + SHA256_K_17 + c17;
u32 c_r18=e15 + SHA256_K_18 + hw18;
u32 a15_xor_b15=a15^b15,e15_xor_f15=e15^f15;
u32 n_w16=0u;
for (u32 cvi=0u;cvi < R44_WIN_DRAWS;cvi++) {
u32 w15=bool_add_u32_u16(w15_base,cvi);
u32 a=bool_add_u32_u16(a16_base,cvi),b=a15,c=b15,d=c15;
u32 e=bool_add_u32_u16(e16_base,cvi),f=e15,g=f15,h=g15;
u32 xab=a^a15;
{ u32 t1=c_r16 + bool_S1_64(e) + (f15^(e&e15_xor_f15));
u32 t2=bool_S0_64(a) + ((xab&a15_xor_b15)^a15);
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 s1_w15=bool_s1_54(w15),w17=s1_w15 + c17;
{ u32 t1=c_r17 + s1_w15 + bool_S1_64(e) + CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a) + ((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
{ u32 t1=c_r18 + bool_S1_64(e) + CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a) + ((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w19=bool_s1_54(w17) + c19;R44_RND_MAJ(w19,SHA256_K_19);
{ u32 t1=h + bool_S1_64(e) + CH(e,f,g) + hw20_k20;
u32 xn=a^b,t2=bool_S0_64(a) + ((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w21=bool_s1_54(w19) + c21;R44_RND_MAJ(w21,SHA256_K_21);
u32 w22=w15 + c22;R44_RND_MAJ(w22,SHA256_K_22);
u32 w23=bool_s1_54(w21) + c23;R44_RND_MAJ(w23,SHA256_K_23);
u32 w24=bool_s1_54(w22) + w17 + c24;R44_RND_MAJ(w24,SHA256_K_24);
u32 w25=bool_s1_54(w23) + c25;R44_RND_MAJ(w25,SHA256_K_25);
u32 w26=bool_s1_54(w24) + w19 + c26;R44_RND_MAJ(w26,SHA256_K_26);
u32 w27=bool_s1_54(w25) + c27;R44_RND_MAJ(w27,SHA256_K_27);
u32 w28=bool_s1_54(w26) + w21 + c28;R44_RND_MAJ(w28,SHA256_K_28);
u32 w29=bool_s1_54(w27) + w22 + c29;R44_RND_MAJ(w29,SHA256_K_29);
u32 w30=bool_s1_54(w28) + w23 + bool_s0_61(w15) + b0.w[14];R44_RND_MAJ(w30,SHA256_K_30);
u32 w31=bool_s1_54(w29) + w24 + s0_w16 + w15;R44_RND_MAJ(w31,SHA256_K_31);
u32 w32=bool_s1_54(w30) + w25 + bool_s0_61(w17) + hw16;R44_RND_MAJ(w32,SHA256_K_32);
u32 w33=bool_s1_54(w31) + w26 + s0_w18 + w17;R44_RND_MAJ(w33,SHA256_K_33);
u32 w34=bool_s1_54(w32) + w27 + bool_s0_61(w19) + hw18;R44_RND_MAJ(w34,SHA256_K_34);
u32 w35=bool_s1_54(w33) + w28 + s0_w20 + w19;R44_RND_MAJ(w35,SHA256_K_35);
u32 w36=bool_s1_54(w34) + w29 + bool_s0_61(w21) + hw20;R44_RND_MAJ(w36,SHA256_K_36);
u32 w37=bool_s1_54(w35) + w30 + bool_s0_61(w22) + w21;R44_RND_MAJ(w37,SHA256_K_37);
u32 w38=bool_s1_54(w36) + w31 + bool_s0_61(w23) + w22;R44_RND_MAJ(w38,SHA256_K_38);
u32 w39=bool_s1_54(w37) + w32 + bool_s0_61(w24) + w23;R44_RND_MAJ(w39,SHA256_K_39);
u32 w40=bool_s1_54(w38) + w33 + bool_s0_61(w25) + w24;R44_RND_MAJ(w40,SHA256_K_40);
u32 w41=bool_s1_54(w39) + w34 + bool_s0_61(w26) + w25;R44_RND_MAJ(w41,SHA256_K_41);
u32 w42=bool_s1_54(w40) + w35 + bool_s0_61(w27) + w26;R44_RND_MAJ(w42,SHA256_K_42);
u32 w43=bool_s1_54(w41) + w36 + bool_s0_61(w28) + w27;R44_RND_MAJ(w43,SHA256_K_43);
u32 cv0=bool_add_const32_k(a,SHA256_IV_0),cv1_=bool_add_const32_k(b,SHA256_IV_1);
u32 cv2=bool_add_const32_k(c,SHA256_IV_2),cv3=bool_add_const32_k(d,SHA256_IV_3);
u32 cv4=bool_add_const32_k(e,SHA256_IV_4),cv5=bool_add_const32_k(f,SHA256_IV_5);
u32 cv6=bool_add_const32_k(g,SHA256_IV_6),cv7=bool_add_const32_k(h,SHA256_IV_7);
u32 s0a_mj=bool_S0_64(cv0) + MAJ(cv0,cv1_,cv2);
u32 c0_draw=s0a_mj + bool_add_const32_k(cv7,SHA256_K_0) + bool_S1_64(cv4) + CH(cv4,cv5,cv6);
u32 e0_draw=cv3 - s0a_mj;
u32 m01_b=cv0&cv1_,m01_x=cv0^cv1_;
u32 e4_xor_e5=cv4^cv5;
u32 q1_draw=bool_add_const32_k(cv6,SHA256_K_1);
u32 e0_c=a0_0 + e0_draw;
u32 w1_c=a1s_0 - (m01_b^(m01_x&a0_0)) - bool_S1_64(e0_c) - (cv5^(e0_c&e4_xor_e5)) - q1_draw;
u32 hit_w16=(u32)(bool_s0_61(w1_c)==(c0_draw + w16n_0));
if (hit_w16&&n_w16 < R44_CAP_W16) {
n_w16++;
state8_t cv1;
cv1.w[0]=cv0;cv1.w[1]=cv1_;cv1.w[2]=cv2;cv1.w[3]=cv3;
cv1.w[4]=cv4;cv1.w[5]=cv5;cv1.w[6]=cv6;cv1.w[7]=cv7;
b0.w[15]=w15;
if (confirm_candidate_r44(b0,cv1)) return 1u;
}
}
}
}
#undef R44_RND_MAJ
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r44(void) {
const u64 lim_hi=R44_G_WIN_HI,lim_lo=R44_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while (hi < lim_hi||(hi==lim_hi&&lo < lim_lo)) {
if (run_window_r44()) return 1u;
lo++;
if (lo==0ULL) hi++;
}
return 0u;
}
u32 r44_p8_cg25_v11_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7) {
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;
g_r44_found=0u;
if (!phase1_collect_routeB_cores()) return 0u;
return phase2_online_r44();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`, All 8 Manifest Experiments)

Every numeric Trial-0 observation emitted by all eight manifest experiments under the exact `sha256-r44-prefix-v1` public-seed binding is quoted verbatim below (replication only; none enters any charged bound).

- `r44-p8-v1-consistency` (`experiments/verify_r44_p8_v1.py`): `hoist44_ok=1`, `core21_ok=1`, `h11_m1_hit=1`, `complete=1`, `sched7_ok=7`, `br1_8192_ok=1`, `f18_32768_ok=1`, `f16_gray32_ok=1`, `dim_joint=28`, `fixed_w8_w9_ok=1`, `h8_min_exp_e6=1105.6655`, `h11_p1_miss=0.537944`, `all_kat_ok=1`
- `r44-p8-fips-s30-witness` (`experiments/verify_r44_fips_s30_witness.py`): `fips_sched_dw_ok=1`, `s21_core_ok=1`, `s22_r21_det_ok=1`, `s29_only_h_msb=1`, `s30_r29_cancel_eq=1`, `s44_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=6476`, `p2_prefix_hits=1613`, `backsolve_s8_ok=1`, `mask_hit_ok=1`, `complete=1`
- `r44-p8-iv-to-s8-binding` (`experiments/verify_r44_binding_path_v1.py`): `messages=32`, `back_solve_s8_ok=32`, `w8_w9_zero_eq_ok=32`, `filter3_ok=32`, `pin_w16_hit_ok=32`, `tail44_ok=1`, `direct_pin_hits=0`, `self_test_binding_ok=1`, `complete=1`
- `r44-v2-h6-panel` (`experiments/verify_r44_v2_h6_panel.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_288=0.416914`, `p_os99_strat=0.405025`, `p_eb99_bg1=0.415607`, `coh_min_p_os99=0.403789`, `anova_F=1.885296`, `tost90_b=0.065233`, `f29_given_44r=0.126718`, `R_mean=13.95441`, `a_g8=0`, `r_g8=0`, `r_nocore=1`, `fail_cnt=0`
- `r44-v2-h1-h2-live` (`experiments/verify_r44_v2_h1_h2_live.py`): `h1_draws=2048`, `h1_par_err=0`, `h1_max_bit_z=2.8284`, `h1_col16=0`, `h1_col24=0`, `h2_w16_lo2=515`, `h2_w19_lo2=516`, `h2_sg_lo2=523`, `h2_joint=41`, `h2_exp_jnt=33.1359`, `h2_jnt_ratio=1.2373`
- `r44-v2-h4-h8-reduced` (`experiments/verify_r44_v2_h4_h8_reduced.py`): `h4_ctx=1024`, `p_sol8=1041`, `q_sol8=995`, `rho8=1.0462`, `p_sol12=891`, `q_sol12=876`, `rho12=1.0171`, `p_sol16=830`, `q_sol16=1002`, `rho16=0.8283`, `h8_lo8_hits=7`
- `r44-v11-h8-h10-live-regen` (`experiments/verify_r44_v11_h8_h10_regen.py`): `n_outers=18`, `mean_q=84.167`, `mean_p17=139.889`, `mean_p18=189.5`, `mean_ex1=162.389`, `eq17_full=0`, `f16_lo11_full=0`, `f16_full=0`, `eq14_r13_full=0`, `bdet_viol=0`, `trips_h10=0`, `cond_f16_lo4=9`, `cond_eq14_lo4=9`, `cond_r13_r10_lo2=12`, `rch_exact_ok=4`, `rch_miss=0`
- `r44-v11-integrated-kat` (`experiments/verify_r44_v11_kat.py`): `kat_bad=0`, `g_ts128=74624`, `g_eval_outer=14280`, `g_pre18_chk=22`, `g_pre18_dual=28`, `g_dual_q=25`, `g_carry=54`, `g_chkc15=2`, `g_f16_lo11=1943`, `g_u16=108`, `g_s1=54`, `g_s0=61`, `g_k34=2016`, `k6_ok=64`, `turboshake128_rfc_ok=1`
