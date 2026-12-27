# SHA-256 R = 44 v8 (`R44-P8` `25b-CG` Floating-`W[19]` + `BitSlice-Unified v5C` `SPLIT-CHK-CARRY-XOR` + `U4_WEYL_B1024` + 2-Block Non-Wrapping 256-Bit CTR RNG) — `174.100875582647` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r44-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_44 = 68699`, `N_44 = 76759`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 1764152957687160745098907338317687338809342773541783098175` gates, **`time_log2 = 174.100875582647`**, `preprocessing_log2 = 173.869728150074`, `online_log2 = 171.344963500707`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Track Frontier & Historical Comparison:** Track `sha256-r44-prefix-v1` nominal reference `sha256-r44-nominal-v2` (status `nominal-reference-only`, `2^224`, `-49.899124` bits). Historical context vs. prior R44 packages: `-4.838897` bits vs. prior v1 (`178.939772`), `-0.764330` bits vs. prior v4c (`174.865205`), `-0.067322` bits vs. prior v7 (`174.168198`), stacking **`BitSlice-Unified v5C` (`K_f = 1` `SPLIT-CHK-CARRY-XOR`, `carry = 55 g`)**: sum-only dual checks (`28g/31g`) plus lazy `55g` carry strictly on surviving children (`8*BOR3 + 4*ADD3 = 36g` reusing all 12 already-computed pairwise XORs + `c in {0..4} => c2 & h1 == 0` `19g` carry-save), `U4_WEYL_B1024` block hoisting + 4-bit maximal LFSR hierarchical block tallies, 100% pure counted 2-block non-wrapping 256-bit FIPS-180-4 CTR randomness (`nm -u == []`, ZERO zero-cap rows, ZERO auxiliary PRNG), ZERO `solve_rch_fiber` / ZERO RCH RAM banks (exact zero-RAM full-`2^32` scalar `find_rch_exact`, `0.00e+00` structural cap loss), `M_max = 1` zero Phase-2 RAM, and full `+1.000000 b` (`rho_chain_eff = 0.500000`, `H4 = 175.087484` b/outer; explicit margin: a further **`+0.128 b`** H4 loss beyond `rho_chain_eff = 0.50` — `+1.128 b` total above base `174.0875 b` — is required before `p_os99_288` reaches `0.39`).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 106658818642162288399202660008641007421` (`2^38` i.i.d. `B = 1,024`-outer blocks = `2^48` outers/win, `B_WIN_P1 = 14091497807624309408` g/win = `50,063.06` g/outer [`30.89x` faster than v1!], `B_PRE = 1502982509059828708639933526170762837465312167974528116768` g); `R44_G_WIN = 1068248654959251475651381838438465536` (`2^52` draws/win, `B_WIN_P2_TOT = 244484696905417051130` g/win = `54,286.51` g/draw, `B_ONLINE = 261170448627332036458973812146924501344030605567254855680` g, `target_compressions = 6 * 1068248654959251475651381838438465536` @ `N_44 = 76759`); `top_level_dispatcher = 4655` g; `top_ctr_key_init = 121072` g (1-call Block-0 key compression). **256-Bit CTR Counter Non-Wrap Proof:** Total worst-case `sha256_ctr_rng_256()` calls across the entire two-phase execution equal `P1_G_WIN * (274877906944 + 327680) + R44_G_WIN * (2 * 68719476736) = 29465006752624421754898779761765774791194742685696 = 2^164.33 << 2^256` (`91.67` bits below the `2^256` counter period; zero counter wrap anywhere in Phase 1 or Phase 2).
- **Exhibited C99 Binary & Memory Envelope:** `r44_p8_cg25_v8.c` (`222,697` B, SHA-256 `75f3e15acf654e041684e42018b51b54d9ac529131ffc57598cb1b712d36d6a1`), compiled under `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, **`nm -u = EMPTY` (0 external symbols — 100% counted `sha256_ctr_rng_256()`)**; unified peak **`398,305 B <= 1,048,576 B`** (`650,271 B` spare; `.text = 122,833 B`, `.bss = 269,168 B`, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `5,760 B`, regs `512 B`, fully audited in Table 4.0).
- **Probability Space (Fresh Algorithmic Coins Input + 2-Block Non-Wrapping 256-Bit CTR):** For the fixed selected target `sha256-r44-prefix-v1` (`target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`), the exhibited attack entry point `r44_p8_cg25_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` receives 256 fresh independent uniform random bits as explicit input arguments (`coins0..coins7`). The claimed success probability (`>= 0.39`) is defined over the uniform choice of this fresh 256-bit `coins` input (the track's probability space). At startup, `sha256_ctr_init_coins(coins0..coins7)` compresses the 64-byte keyed Block 0 `M0 = (coins0..coins7, 0x52343458u, 0..0)` once into `g_rng_iv_0..7` (billed via `top_ctr_init_*`) and zeroes the 256-bit counter `g_rng_ctr_0..3`. Every pseudorandom word in Phase 1 and Phase 2 is produced by `sha256_ctr_rng_256()` compressing Block 1 `M1 = (ctr_256, 0x80000000u, 0..0, 768u)` from `g_rng_iv_0..7` — exact standard 2-block FIPS-180-4 `SHA-256(M0 || ctr_256)` with period `2^256 >> 2^164.33` (zero counter wrap). Treating the keyed `SHA-256(M0 || ctr_256)` stream as independent uniform for the Phase-1 and Phase-2 events used is a declared heuristic (`H1-b0-uniform-cv1`); the deterministic organizer-seeded in-sandbox experiments (`hashsmash-public-seed-v1`, driving the keyed CTR coins expansion with the public trial seed passed as `coins`) serve strictly as reproducibility and reduced-scale diagnostic evidence and do not supply algorithmic randomness.
- **Counted Pseudorandomness & 99% Panel Confidence (Explicit Separation):** Conditional on declared H1–H12 over the uniform choice of fresh input `coins0..coins7`, the algorithm expands `(coins, ctr_256)` via the exhibited, fully counted 2-block 64-round FIPS-180-4 CTR generator `sha256_ctr_rng_256()` called once per `B = 1,024`-outer Phase-1 block (`U4_WEYL_B1024` bijective 20-bit Weyl step on `ER17` giving exact uniform outer marginals, `lam >= 0.590000`, exact `M_max = 1` Binomial `P(N>=1) = 1 - (1 - p_win)^(P1_G_WIN) >= 0.445673` strictly monotone in `p_win`), once per rare `hit16`, and twice per Phase-2 subwindow (`M_max = 1`, zero shared draws). After deducting `EPS_CAP_TOTAL = 5e-5` (block-level worst-case cap-loss budget `2.407e-05 << 5e-5`, `2x` stress `4.815e-05 < 5e-5`), the 99.0% LCBs over the archival 288-core unmodified 44R FIPS-180-4 `25b-CG` panel (`R_mean = 13.954410`, `F_29|44R = 4648/36680 = 0.126718`) are: `p_os99_288 = 0.416649`, `p_os99_strat = 0.405000`, `p_eb99_bg1 = 0.417565`, and single-cohort 96-core LCBs `[0.406448, 0.405018, 0.403534]` (every bound `> 0.400 >> 0.39`).

## 2. Exact Direct Gate Components & `BitSlice-Unified v5C` (`SPLIT-CHK-CARRY-XOR`) 2-Input Boolean Circuit Derivations
Every `direct_gate_components` ID in `gate-ledger.json` is listed verbatim below with its complete per-operation 2-input Boolean gate breakdown (`AND`/`XOR`/`OR` = 1 g; `NOT` / constant wire tap / constant bit-shift = 0 g) and exact `3*(dc + wb) + frame` derivation:

- `p1_ctrl_wb_frame_direct` = `106658818642162288399202660008641007421` * `3038255662050400221` = `3 * 344550422207709376 (dc) + 3 * 598839484124039936 (wb) + 208085943055152285 (frames)` g/win (`K_f = 1 -> 3 g/call` on all 22 acyclic `dfs_v3_0..21` + `eq17_leaf_r44v8`, exact `3 * K_f` frames on `W_a = 0, W_r = 0` `inc_p1_*_hi` helpers, plus exact `find_rch_exact` and `sha256_ctr_rng_256` call frames).
- `p1_bool_v5_d1_leaf_s01` = `106658818642162288399202660008641007421` * `225375470114832384` = `281474976710656 * (6 * 64 [bool_S0_64] + 6 * 64 [bool_S1_64]) + 17974000002048 * (4 * 64 [bool_S0_64] + 4 * 64 [bool_S1_64])` g/win.
- `p1_bool_v5_quad` = `106658818642162288399202660008641007421` * `1550952985077114880` = `10006148290820096 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 2 * 3 [snap0] + 28 [pre18_dual] + 2 * 31 [post17_dual]) = 10006148290820096 * 155` g/win (exact deterministic `W_Q = 15 * 666820000008192 + 14 * 274877906944`).
- `p1_bool_v5_pair17` = `106658818642162288399202660008641007421` * `1265919803444311040` = `11007998290820096 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 22 [pre18_chk] + 31 [post17_dual]) = 11007998290820096 * 115` g/win (exact deterministic `W_P17 = 15 * 733610000008192 + 14 * 274877906944`).
- `p1_bool_v5_pair18` = `106658818642162288399202660008641007421` * `2206378760714813440` = `15759848290820096 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 28 [pre18_dual] + 2 * 25 [post17_chk1]) = 15759848290820096 * 140` g/win (exact deterministic `W_P18 = 15 * 1050400000008192 + 14 * 274877906944`).
- `p1_bool_v5_ex1` = `106658818642162288399202660008641007421` * `2178230918839955456` = `20549348290942976 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 22 [pre18_chk] + 25 [post17_chk1]) = 20549348290942976 * 106` g/win (exact deterministic `W_EX1 = 15 * 1369700000016384 + 14 * 274877906944`).
- `p1_bool_v5_inc_hi` = `106658818642162288399202660008641007421` * `98252650001056768` = `(666820000008192 + 733610000008192 + 1050400000008192) * 25 [bool_inc14] + 1369700000016384 * 27 [bool_inc15]` g/win (executed deterministically once every 15 LFSR ticks).
- `p2_ctrl_wb_frame_direct` = `1068248654959251475651381838438465536` * `925320467366713332` = `3 * 18022851005251599 (dc) + 3 * 290257875597617600 (wb) + 478287558105735 (frames)` g/win (100% pure stock-cap Phase 2 including counted `sha256_ctr_rng_256` calls).
- `top_level_dispatcher` = `4655` gates — exact gate-by-gate lowering of every statement in `r44_p8_cg25_v8_attack()` (including `sha256_ctr_init_coins(coins0..7)`) and the one-time outer boundary init/exit of `phase1_collect_routeB_cores()` and `phase2_online_r44()` (Table 2.2 below).

### Table 2.2: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`4,655` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3` / Stock Caps) | Gates |
|---|---|---:|
| `r44_p8_cg25_v8_attack(): sha256_ctr_init_coins(coins0..7)` | `K_f=1, W_a=256, W_r=0` call-frame (`3`) + `dc=0` (`0`) + `wb=512` (`1536`) (stock ops in Table 2.2B) | `1539` |
| `r44_p8_cg25_v8_attack(): g_ncores = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r44_p8_cg25_v8_attack(): g_r44_found = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r44_p8_cg25_v8_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call-frame (`3*1*32 + 3*1`) | `99` |
| `r44_p8_cg25_v8_attack(): if (!ret_p1) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r44_p8_cg25_v8_attack(): return phase2_online_r44()` | `K_f=1, W_r=32` frame (`99`) + `dc=1 (3) + wb=32 (96)` | `198` |
| `phase1_collect_routeB_cores(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores > 0u) ? 1u : 0u` | `int32_ucompare (125) + int32_select (96) + wb=32 (96) + dc=1 (3)` | `320` |
| `phase2_online_r44(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase2_online_r44(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase2_online_r44(): return 0u` | `dc=1 (3) + wb=32 (96)` | `99` |
| **Total `top_level_dispatcher`** | `1539+96+96+99+162+198+384+639+320+384+639+99 = 4655` | **`4655`** |

### Table 2.2B: One-Time `sha256_ctr_init_coins` Key-Block Compression Stock Caps (`count = 1`, Total `121,072` Gates)
| Ledger Category | Count | Unit Cap (g) | Gates |
|---|---:|---:|---:|
| `top_ctr_init_int32_add` | `600` | `154` | `92400` |
| `top_ctr_init_int32_and` | `256` | `32` | `8192` |
| `top_ctr_init_int32_or` | `128` | `32` | `4096` |
| `top_ctr_init_int32_xor` | `512` | `32` | `16384` |

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering (`BitSlice-Unified v5C` `SPLIT-CHK-CARRY-XOR`, Verified 1,000/1,000 Bit-Exact in `kat_r44_v8_prod.c` & Live Python KAT)
| Circuit ID / Primitive | Sub-Operation (from Exhibited C99 Body) | Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT` = 0 g) | Gates |
|---|---|---|---:|
| `bool_pre18_chk_b` (`p1_bool_v5_pair17`, `p1_bool_v5_ex1`) | Sum-only single-`u18` half-tree + exported `x0..x5` at `[24..29]` | `4*2*XOR(8) + 2*(AND+2*XOR)(6) + 2*AND(2) + 2*(AND+XOR)(4) + 2*AND(2)` | **`22`** |
| `bool_pre18_chk_dual_b` (`p1_bool_v5_quad`, `p1_bool_v5_pair18`) | Joint `u18=0/1` sum-only half-tree + `x0..x5` at `[24..29]` | `4*XOR(4) + 2*(AND+XOR)(4) + 2*(2*XOR+XOR)(6) + 2*(AND+XOR)(4) + 2*XOR(2) + 8*AND(8)` | **`28`** |
| `bool_post17_chk1_b` (`p1_bool_v5_pair18`, `p1_bool_v5_ex1`) | Sum-only single-`u17` half-tree + exact `bok` + `x6..x11` at `[24..29]` | `2*2*XOR(4) + 4*2*XOR(8) + 4*(AND+XOR)(8) + 4*XOR(4) + XOR(1)` (`NOT=0g`) | **`25`** |
| `bool_post17_chk_dual_pack_b` (`p1_bool_v5_quad`, `p1_bool_v5_pair17`) | Joint `u17=0/1` check (`bok0, bok1`) + `q0/q1` + `x6..x11` at `[24..29]` | `2*XOR(2) + 8*XOR(8) + 8(MAJ/CH) + 5(s1_/bok0) + 4(bok1) + 4(q1 flips)` | **`31`** |
| `bool_slice1_carry_b` (`p1_bool_v5_*`, `b=0..30` only) | Lazy 15-bit next carry reusing `x0..x11` + `c in {0..4} => c2 & h1 == 0` (`u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2`) | `8*BOR3(24) + 4*ADD3(12) + 19g [c0/c1/c2: FA(5)+MAJ1(3)+FA(5)+HA(2)+OR+XOR+AND(3)+1=19] = 55` | **`55`** |
| `bool_snap0_0..27` (`p1_bool_v5_quad/pair17/pair18`) | Ground pivot bit `b_first` (`<= 3` upper bits toggled via `AND`+`XOR` or 1-bit `XOR`) | `<= 3` gates (`hw(VEC28[lv]) <= 4`, pivot bit grounded to 0) | **`3`** |
| `bool_tog_0..27`, `bool_pack_mid/cx`, `bool_shr12_keep_x`, `bool_adv_q`, `bool_bit_flip1` | Constant `XOR`-with-mask (`NOT` = 0 g) and pure disjoint wire concat / constant shifts | `0` 2-input gates (pure wire/NOT rewiring) | **`0`** |
| `bool_lfsr4` (`p1_bool_v5_quad/pair17/pair18/ex1`) | 4-bit maximal LFSR `x^4 + x^3 + 1` (`period = 15`, range `1..15`) | `1 XOR` (`(x>>3) ^ (x>>2)`) + free wire shift (`4b wb`) | **`1`** |
| `bool_eq4_1` (`p1_bool_v5_quad/pair17/pair18/ex1`) | Exact 4-bit wrap detector `(x & 0xF) == 1` | `2 OR + 1 AND` (`0g` NOT) | **`3`** |
| `bool_inc14` (`p1_bool_v5_inc_hi`) | 14-bit half-adder ripple `(x + 1) & 0x3FFF` (1/15 calls) | `12 * (1 XOR + 1 AND) + 1 XOR = 2*14 - 3` | **`25`** |
| `bool_inc15` (`p1_bool_v5_inc_hi`) | 15-bit half-adder ripple `(x + 1) & 0x7FFF` (1/15 calls) | `13 * (1 XOR + 1 AND) + 1 XOR = 2*15 - 3` | **`27`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_v5_d1_leaf_s01`) | Pure wire-rotation `ROTR(2/13/22)` / `ROTR(6/11/25)` | `32 * 2 = 64` 2-input `XOR` gates (`0` `ROTR` `OR`s) | **`64`** |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58 `N+1` + Class-70 `u64` Audit)
### Table 3.1: Phase-1 Per-`2^48`-Outer Window Breakdown (`2^38` i.i.d. `B=1,024` Blocks, `B_WIN_P1 = 14091497807624309408` g/win = `50,063.06` g/outer)
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_sup_ctrl` | `1` | `393232` | `8390656` | `0` | `73413372` |
| `D0a_p1_ctr_rng_256` | `274878234624` | `4` | `256` | `0` | `34049991557578752` |
| `D1_blk_hoist` | `274877906944` | `11` | `1248` | `0` | `4444775755284480` |
| `D1_outer_u4` | `281474976710656` | `5` | `640` | `768` | `3141542215067631616` |
| `D2_v5_quad` | `10006148290820096` | `12` | `10` | `155` | `2211358772271241216` |
| `D2_v5_pair17` | `11007998290820096` | `6` | `6` | `115` | `1662207741913834496` |
| `D2_v5_pair18` | `15759848290820096` | `6` | `6` | `140` | `2773733299184336896` |
| `D2_v5_ex1` | `20549348290942976` | `3` | `4` | `106` | `2609767232949757952` |
| `D2_v5_inc_hi14` | `2450830000024576` | `0` | `14` | `25` | `164205610001646592` |
| `D2_v5_inc_hi15` | `1369700000016384` | `0` | `15` | `27` | `98618400001179648` |
| `D3_f16_32const` | `17974000002048` | `44` | `1120` | `512` | `1135004178129325056` |
| `D5_close_eq15` | `327680` | `4194368` | `8389632` | `0` | `38062588913909760` |
| `D6_ext14_r14` | `16384` | `4194368` | `8388608` | `0` | `1781526762504192` |
| `D7_rch_exact_r13_10` | `1031` | `17180000272` | `412321054976` | `0` | `8630429566337107` |
| `D8_find_f9_exact` | `1` | `8589934656` | `137438954496` | `0` | `5102421175988` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`K_f = 1` on all 22 `dfs_v3_0..21`, `W_a=0,W_r=0` on `inc_p1_*_hi`)
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_v3_0..21 (K_f=1 each)` | `1` | `128` | `0` | `36773994872460288` | `3` | `110321984617380864` |
| `inc_p1_q_hi` | `6` | `0` | `0` | `666820000008192` | `18` | `12002760000147456` |
| `inc_p1_p17_hi` | `7` | `0` | `0` | `733610000008192` | `21` | `15405810000172032` |
| `inc_p1_p18_hi` | `9` | `0` | `0` | `1050400000008192` | `27` | `28360800000221184` |
| `inc_p1_ex1_hi` | `10` | `0` | `0` | `1369700000016384` | `30` | `41091000000491520` |
| `eq17_leaf_r44v8` | `1` | `64` | `0` | `17974000002048` | `3` | `53922000006144` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `1342504960` | `1446` | `1941262172160` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `344064` | `1926` | `662667264` |
| `find_rch_exact` | `4` | `288` | `96` | `1031` | `3756` | `3872436` |
| `find_f9_wit` | `1` | `96` | `96` | `1` | `291` | `291` |
| `verify_phase1_core_r44` | `1` | `192` | `32` | `1` | `99` | `99` |
| `phase1_close_f16_survivor` | `1` | `0` | `32` | `327680` | `99` | `32440320` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `274878234624` | `3084` | `847724475580416` |

### Table 3.3: Phase-1 Stock Integer & Addressed-Memory Caps (Per `2^48`-Outer Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `4232975763471504` | `154` | `651878267574611616` |
| `p1_int32_and` | `8756750405607438` | `32` | `280216012979438016` |
| `p1_int32_equal` | `886258118656018` | `63` | `55834261475329134` |
| `p1_int32_not_equal` | `299448976712704` | `63` | `18865285532900352` |
| `p1_int32_or` | `989712953053184` | `32` | `31670814497701888` |
| `p1_int32_select` | `584385422458880` | `96` | `56101000556052480` |
| `p1_int32_subtract` | `13627117545242674` | `154` | `2098576101967371796` |
| `p1_int32_ucompare` | `613133007735833` | `125` | `76641625966979125` |
| `p1_int32_xor` | `7191956586686514` | `32` | `230142610773968448` |
| `p1_int64_add` | `2473902473218` | `314` | `776805376590452` |
| `p1_int64_and` | `893624909824` | `64` | `57191994228736` |
| `p1_int64_equal` | `2269097574402` | `127` | `288175391949054` |
| `p1_int64_or` | `1572327915520` | `64` | `100628986593280` |
| `p1_int64_select` | `343857430528` | `192` | `66020626661376` |
| `p1_int64_ucompare` | `1374389534722` | `253` | `347720552284666` |
| `p1_mem_r32_ab13` | `1342701568` | `786336` | `1055814580174848` |
| `p1_mem_r64_ab6` | `1443131719680` | `12096` | `17456121281249280` |
| `p1_mem_r8_ab6` | `1443109011456` | `1512` | `2181980825321472` |
| `p1_mem_w32_ab13` | `1342701568` | `802814` | `1077939616612352` |
| `p1_mem_w64_ab6` | `22708224` | `12414` | `281899892736` |
| `p1_mem_w8_ab6` | `2886218366976` | `1662` | `4796894925914112` |

### Table 3.4: Phase-2 Per-`2^52`-Draw Window Breakdown (`M_max = 1`, Zero Phase-2 RAM, `B_WIN_P2_TOT = 244484696905417051130` g/win)
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `137439084550` | `4398050705664` | `0` | `32779229858659` |
| `A2_s15_hoist_preload` | `68719476736` | `1` | `3840` | `0` | `2837908230766592` |
| `A2a_p2_ctr_rng_256` | `137438953472` | `4` | `256` | `0` | `17024975483437056` |
| `A3_sweep_r15_43` | `4503599627370496` | `4` | `64` | `0` | `244441876974788411392` |
| `A4a_confirm_w16_sg_wc` | `549755813888` | `14` | `3136` | `0` | `22445980125233152` |
| `A4b_confirm_out_wc` | `3` | `1` | `8256` | `0` | `91188` |
| `A5_compress44_wc` | `6` | `1` | `11264` | `0` | `686802` |

### Table 3.5: Phase-2 `LOCAL_NOINLINE` Call-Frame Accounting
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `compress44_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r44` | `1` | `768` | `32` | `549755813888` | `99` | `54425825574912` |
| `run_window_r44` | `1` | `0` | `32` | `1` | `99` | `99` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `137438953472` | `3084` | `423861732507648` |

### Table 3.6: Phase-2 Stock Integer & Addressed-Memory Caps (Per `2^52`-Draw Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `1202611390003612103` | `154` | `185202154060556263862` |
| `p2_int32_and` | `405406429835428896` | `32` | `12973005754733724672` |
| `p2_int32_equal` | `4504149383184384` | `63` | `283761411140616192` |
| `p2_int32_not_equal` | `6047313952771` | `63` | `380980779024573` |
| `p2_int32_or` | `9046781673341477` | `32` | `289497013546927264` |
| `p2_int32_subtract` | `22542187392663552` | `154` | `3471496858470187008` |
| `p2_int32_ucompare` | `9007955169116161` | `125` | `1125994396139520125` |
| `p2_int32_xor` | `1256650256204957664` | `32` | `40212808198558645248` |
| `p2_int64_add` | `549755813890` | `314` | `172623325561460` |
| `p2_int64_and` | `274877906944` | `64` | `17592186044416` |
| `p2_int64_equal` | `412316860418` | `127` | `52364241273086` |
| `p2_int64_or` | `549755813888` | `64` | `35184372088832` |
| `p2_int64_ucompare` | `2` | `253` | `506` |
| `target_compressions` (`compress44_reg`) | `6` per win (`6 * 1068248654959251475651381838438465536`) | `76759` | `460554` |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Complete H8 / H10 / Phase-2 Cap Enumeration
- **Auditable Compiled ELF (`gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r44_p8_cg25_v8.c -o r44_v8.o`):** `.text = 122833` B, `.bss = 269168` B (exact static declaration sum `268444` B across `39` static globals + alignment padding `724` B), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak call-graph stack `5760` B (exact `.su` max path + `512` B safety margin), architectural registers `512` B -> **total `398305` B `<= 1,048,576` B (`650271` B headroom)**. Undefined symbols (`nm -u`): **EMPTY (0 external symbols — 100% counted `sha256_ctr_rng_256()`)**.

### Table 4.0: Complete Per-Bank `.bss` & Per-Function `.su` Stack Breakdown (Directly Auditable Against Exhibited C99)
| Component | Exact Count / Geometry | Bytes |
|---|---|---:|
| Static `.bss` bank group (`1` arrays x `8192` elems x `32` B) | `1 * 262144` B | `262144` |
| Static `.bss` bank group (`3` arrays x `64` elems x `32` B) | `3 * 2048` B | `6144` |
| Static `.bss` bank group (`31` arrays x `1` elems x `4` B) | `31 * 4` B | `124` |
| Static `.bss` bank group (`4` arrays x `1` elems x `8` B) | `4 * 8` B | `32` |
| `.bss` alignment padding (`269168 - 268444`) | 32-byte bank alignment | `724` |
| `.text` compiled code + `.note.gnu.property` (`32` B) | `gcc -Os -ffreestanding` | `122865` |
| Peak call-graph stack + `512` B margin + `512` B regs (top `.su`: `phase1_close_f16_survivor=776`, `run_window_r44=608`, `confirm_candidate_r44=512`, `eq17_leaf_r44v8=464`, `phase1_run_window=304`, `dfs_v3_12=272`, `dfs_v3_18=256`, `dfs_v3_15=256`) | Exact `.su` max path | `6272` |
| **Unified Peak RAM (`memory_log2_bytes = 20`)** | **`650271` B below `1,048,576` B** | **`398305`** |

### Table 4.1: Native `262,144`-Block (`268,435,456`-Outer) `U4_WEYL_B1024` H8 Block Census (Bit-Identical Visited DFS Node Counts to `BitSlice-Unified v5C`, `kat_100k_bad = 0`, 5-Way Bonferroni MP EB99 + `2^38`-Block Bernstein)
| Block Tally | Macro | Block `B_cap` | Mean / Block | Per-Block SD | 5-Way EB99 `mu_U` | `W_win` Cap | `W_eff = W_win + B_cap` | Bernstein Exp | Max Obs / Block | Block Trips (`N=262,144`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `quad_hi` | `P1_WIN_CAP_Q_HI` | `8192` | `2388.638` | `118.685` | `2390.003` | `666820000000000` | `666820000008192` | `8988951.8` | `3605` | `0` |
| `pair17_hi` | `P1_WIN_CAP_P17_HI` | `8192` | `2627.638` | `172.920` | `2629.397` | `733610000000000` | `733610000008192` | `9885852.9` | `4173` | `0` |
| `pair18_hi` | `P1_WIN_CAP_P18_HI` | `8192` | `3762.589` | `204.702` | `3764.579` | `1050400000000000` | `1050400000008192` | `14283147.1` | `5902` | `0` |
| `ex1_hi` | `P1_WIN_CAP_EX1_HI` | `16384` | `4905.853` | `334.312` | `4909.288` | `1369700000000000` | `1369700000016384` | `9222986.5` | `7845` | `0` |
| `eq17` | `P1_WIN_CAP_EQ17` | `2048` | `63.970` | `44.953` | `64.422` | `17974000000000` | `17974000002048` | `968929.2` | `1317` | `0` |

### Table 4.2: Complete Per-Cap Quantitative `H10` & Phase-2 Cap-Loss Derivation (Block-Level Worst-Case Accounting, Dependence-Free Markov & Adversarial Yield-Concentration Stress)
**Dependence & Block-Level Worst-Case Cap-Loss Lemma:** Every `2^48`-outer window consists of `2^38` independent `B = 1,024`-outer blocks driven by fresh keyed `sha256_ctr_rng_256()` calls under H1. Every window-wide Phase-1 cap below is bounded without within-block 3-wise or parent-descendant independence via (i) dependence-free Markov's inequality (`Pr(X >= K) <= E[X] / K`), or (ii) deterministic per-block caps separating single-hitting-block Markov tails from independent-block Bernstein/Binomial counts. **Block-Level Worst-Case Transfer (Explicit inside H10):** Each cap trip is charged as losing **100% of its entire block's yield** (`0` cores returned from any tripped block). Under H10's declared assumption that productive core yield is not adversarially concentrated inside tripped blocks (supported by `0 / 262,144` trips in the production census and reduced-scale live replication in `verify_r44_v8_h8_h10_regen.py` covering `526 / 268,435,456 = 1.96e-6` of the census with exact exhibited C constants and `f16_in_capped = 0`; replication only, enters no bound), the block-level worst-case cap-loss budget is `2.407e-05 << EPS_CAP_TOTAL = 5.000e-05` (`2x` stress `4.815e-05 < 5.000e-05`). **Adversarial Yield-Concentration Stress:** Even if capped blocks carried `10x` (`2.407e-04`) or **`100x` (`2.407e-03`)** higher core density than uncapped blocks, every 99% LCB remains far above `0.39` (`p_os99_288 >= 0.414242 >> 0.39`, `p_eb99_bg1 >= 0.415158 >> 0.39`).

| C99 Enforced Cap Constant | Limit | Ledger Row(s) | Conditional Arrival Mean / Dependence-Controlled Derivation | Analytic Tail | `2x` Stress Tail | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_WIN_CAP_{Q,P17,P18,EX1}_HI`, `P1_WIN_CAP_EQ17` | Table 4.1 | `D2_v5_*`, `D3_f16_32const` | Native `262,144`-block (`268.4M`-outer) census (`EB99 < W_win`, independent-block `2^38`-block Bernstein `exp >= 1.0e+05`); reduced-scale replication (`526 / 268.4M` outers, exact C constants, `0` trips; replication only, enters no bound) | `< 1e-40` | `< 1e-40` | `H8` (`EPS_CAP_TOTAL`) |
| `P1_BLK_*_CAP` (`8192/8192/8192/16384` hi-quanta; `2048` eq17) | per 1,024-blk | `D2_v5_*`, `D3_f16_32const` | `0 / 262,144` block trips in native `268.4M`-outer census (Clopper-Pearson 99% UCB `1.757e-05`, charged at block-level worst case losing 100% of block yield); reduced-scale replication (`526` outers, `0` trips; replication only, enters no bound) | `1.757e-05` | `3.513e-05` | `H8` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F16` | `327,680` | `D5_close_eq15` (`p1_mem_*`) | Zero-within-block-independence Bernstein on other `2^38 - 1` independent blocks (`0 <= X_j <= 2,048` deterministically from `P1_BLK_EQ17_CAP = 2,048`, `E[X_j] = 1,024 * 2^-31 = 2^-21` by linearity of expectation, `t = 194,560`, `exp(-47.17) = 3.27e-21`); reduced-scale replication (`8,416` outers, `0` trips, `f16_in_capped = 0`; replication only, enters no bound) | `3.27e-21` | `6.54e-21` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ14` (`P1_BLK_EQ14_CAP = 256`) | `16384` (`256`/blk) | `D6_ext14_r14` (`p1_mem_*`) | Zero-within-block-independence Bernstein on other `2^38 - 1` independent blocks (`0 <= Y_j <= 256` deterministically, `E[S] <= 75.94`, `t = 16,052`, `exp(-92.75) < 1e-40`) + single hitting block Markov (`E[other EQ14 in j* | i* hits] <= 2^-10.755 + 1023*2^-41.755 = 5.79e-04`, divided by `256` = `2.26e-06`) | `2.26e-06` | `4.52e-06` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R13` | `1024` | `D7_rch_exact_r13_10` | Dependence-free Markov's inequality (`E[X] = 75.94 * 2^-14.953 = 2.39e-03`, zero descendant independence assumed): `Pr(X >= 1024) <= E[X] / 1024 = 2.33e-06` | `2.33e-06` | `4.67e-06` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R12` | `4` | `D7_rch_exact_r13_10` | Dependence-free Markov's inequality (`E[X] <= 6.3e-09`, zero descendant independence assumed): `Pr(X >= 4) <= E[X] / 4 = 1.58e-09` | `1.58e-09` | `3.15e-09` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R11` | `2` | `D7_rch_exact_r13_10` | Dependence-free Markov's inequality (`E[X] <= 1.0e-18`, zero descendant independence assumed): `Pr(X >= 2) <= E[X] / 2 = 5.00e-19` | `5.00e-19` | `1.00e-18` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R10` | `1` | `D7_rch_exact_r13_10` | Dependence-free Markov's inequality (`E[X] <= 5.1e-28`, zero descendant independence assumed): `Pr(X >= 1) <= 5.10e-28` | `5.10e-28` | `1.02e-27` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F9` | `1` | `D8_find_f9_exact` | `P1_CAP_F9 = 1 == P1_CAP_R10` (structurally non-binding -> `0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `P1_D_MAX_HOST` | `65,536` | `D5/D6` (`bitwave_lsb_exists`) | Exact degree gate (`1/100M` in native `100M` `F_14` census; absorbed directly in `H4`) | Charged in `H4` | Charged in `H4` | Charged in `H4` (`15.535 b`) |
| `P1_OUT_CAP_HOST` | `4,096` | `D5_close_eq15` (`ab=13`) | Dependence-free Markov conditioned on a hitting `eq15` parent (`vis <= 65,536`, 32-bit `ds0` fiber check `2^-32`): `E[other roots | hit] <= 65,535 * 2^-32 = 1.526e-05`, so `Pr(other roots >= 4,096 | hit) <= 1.526e-05 / 4,096 = 3.725e-09` (summed explicitly into `EPS_CAP_TOTAL`) | `3.725e-09` | `7.450e-09` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_OUT_CAP_R14` | `32` | `D6_ext14_r14` (`ab=13`) | Multi-root `F_14` cap `32`, matched 1-to-1 by native `100M` `c32_eb99_b = 15.535083 b` | Charged in `H4` | Charged in `H4` | Charged in `H4` (`15.535 b`) |
| `P1_DFS_ITERS_HOST` | `4,194,304` | `D5/D6` (`extract_lsbeq_fiber`) | Exact structural DFS bound for `d <= 65,536` (`0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `find_rch_exact` (`r = 13..10`) | `2^32` | `D7_rch_exact_r13_10` | Exact zero-RAM full-`2^32` scalar enumeration (`65536 x 65536`, `ds0_add` billed unconditionally every iter; ZERO RCH DFS cap, ZERO RCH RAM banks -> `0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `find_f9_wit` | `2^32` | `D8_find_f9_exact` | Exhaustive `2^32` zero-RAM scan for zero-state-eq `W[9]` (`0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `R44_MAX_CORES` | `1` | `phase1_collect_routeB_cores` | Exact monotone `M_max = 1` Binomial: `phase1_run_window()` returns `1u` on the first stored core (at most 1 core per window); distinct windows are independent under H1 with `p_win = 1 - (1 - p_outer)^(2^48)`, so for ALL `p_win >= p_win_LCB`, `P(N >= 1) = 1 - (1 - p_win)^(P1_G_WIN) >= 1 - exp(-0.590000) = 0.445673` monotonically (zero Poisson/Le Cam approximation, `0` bank-fill loss) | `0.00e+00` | `0.00e+00` | Structural zero (`H11`) |
| `R44_CAP_W16` | `8` / `2^16` | `A4a_confirm_w16_sg_wc` | Pairwise-`H1` Markov's inequality on `65,536` draws at `2^-32`: `65536*2^-32 / 8 = 1.907e-06` | `1.907e-06` | `3.815e-06` | `H7` (`EPS_CAP_TOTAL`) |
| `R44_CAP_G1` | `3` / `2^52` | `A4b/A5` (`target_compressions`) | Pairwise-`H1` Markov's inequality on `2^52` draws at `2^-142.46`: `<= 1.956e-28` | `1.96e-28` | `3.91e-28` | `H7` (`EPS_CAP_TOTAL`) |
| **UPPER-BOUND CAP-LOSS BUDGET** | **All Caps** | **All P1 + P2 Caps** | **Block-level worst-case budget: `H8_CP99 (1.757e-05) + H7_W16 (1.907e-06) + R13_Markov (2.334e-06) + EQ14/OUT_HOST/F16/R12 = 2.407e-05` (`find_rch_exact` = `0.00e+00`) — `<< 5.000e-05` (`100x` concentration stress -> `p_os99_288 >= 0.414242 >> 0.39`)** | **`2.407e-05`** | **`4.815e-05`** | **`<< EPS_CAP_TOTAL = 5.000e-05`** |

## 5. `25b-CG` Floating-`W[19]` 288-Core Panel, H4 Transfer Law & Non-Negative Sensitivity Tables
- **Pre-Committed Archival 288-Core (`3 x 96`) `DEN = 2^35` Unmodified 44-Round FIPS-180-4 Panel (`COH_SEEDS = 0x202612274419C001 / C102 / C203`, `288/288` retained, `0` dropped, canonical SHA-256 `864ed69918e8be8ee8cb7731305b869a44501f701cf549cab085fc58005cd74c`):**
  - Floating-`W[19]` (`64`-word `k6` disjoint-support set `R44_K6_SUP = 0x40A11494u`) `1q-SG` multiplier: **`R_mean = 13.954410` (`+3.802649` b)** (`R_min = 13.1357`, `R_max = 15.0251`).
  - Unmodified 44-round FIPS tail convergences: `fl_r44 = 36680` (`mean_p = 2^-28.007219`) vs pinned reference `pin_r44 = 36832`; joint `F_29 | 44R = 4648 / 36680 = 0.126718` (`2.980312` b vs exact `3.000000` b).
  - Same-core joint product `prod_i = R(c_i) * p_fl(c_i)`: `mean = 5.172536e-08` (`2^-24.204553`), `min = 3.824037e-08` (`2^-24.640328`); one-way cohort ANOVA `F(2,285) = 1.885296`, `TOST90 = 0.065233` b `> 0.065` b (exceeding `0.065` b by `0.000233` b while `< 0.070` b; all three 96-core cohort LCBs exceed `0.400 >> 0.39`).
  - **99.0% Panel Confidence LCBs (`M_max = 1`, `lam = 0.590000`, `EPS_CAP_TOTAL = 5e-5`):** `p_os99_288 = 0.416649`, `p_os99_strat = 0.405000`, `p_eb99_bg1 = 0.417565`, single-cohort 96-core LCBs `[0.406448, 0.405018, 0.403534]` (every bound `> 0.400 >> 0.39`).

- **Phase-1 H4 Transfer Bound (Identical Full `+1.000000 b` Reserve as R44 v1 + Uniform `U4_WEYL_B1024` Marginal):** Because each `B = 1,024`-outer block draws `(u0..u3, u4_base, u5)` from counted `sha256_ctr_rng_256()` and applies an odd-step 20-bit bijection to `u4` (bits `10..29`, disjoint from `CG25_MASK_U4`), every outer has an exact uniform marginal distribution over `(u0..u5)` and expected `f16` hits per block equals `1,024 * 2^-31 = 2^-21` identically (so `> 99.9999%` of `f16` survivors originate from distinct i.i.d. blocks; native `4.19M` A/B confirmed `eq17` ratio `1.0036x` and `f16_lo16` `VarRatio = 0.9978x`). Exact 9-word `J_6 = 171.986477 b/outer` + native 100M `eq14 + F_14|F_15 [CAP=32]` EB99 excess `+0.582207 b` (`15.535083 b`) + 320B L7 clustering `+1.518800 b` = `174.087484 b/outer`, PLUS explicit collective effective floor `rho_chain_eff >= 0.500000` (`+1.000000 b`) -> **charged `H4 = 175.087484 b/outer`**. Explicit margin to `0.39`: a further **`+0.128 b`** H4 loss beyond `rho_chain_eff = 0.50` (`+1.128 b` total above base) is required before `p_os99_288` reaches `0.39`.

### Table 5.1A: Phase-1 H4 Deep-Link Transfer Sensitivity (Fixed Bounds & Re-Priced Total)
| Scenario | `Delta_P1` Above `174.0875 b` | `rho_chain_eff` | Fixed `lam` | Fixed `p_os99` | Fixed `p_eb99` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `1.0620` | `0.611654` | `0.612999` | `173.414359` |
| Conservative rho=0.6561 = 0.90^4 (+0.6080 b) | `+0.6080 b` | `0.6561` | `0.7742` | `0.503841` | `0.504949` | `173.774073` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `0.5900` | `0.416649` | `0.417565` | `174.100876` |
| Fixed-bound cushion (+1.2000 b) | `+1.2000 b` | `0.4353` | `0.5136` | `0.375514` | `0.376340` | `174.272959` |
| Stress departure (+2.0000 b) | `+2.0000 b` | `0.2500` | `0.2950` | `0.238810` | `0.239335` | `174.989926` |
| Severe departure (+3.0000 b) | `+3.0000 b` | `0.1250` | `0.1475` | `0.128172` | `0.128454` | `175.931079` |

### Table 5.1B: Phase-2 Online Rate Sensitivity (Fixed Bounds & Re-Priced Total)
| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99` | Re-Priced `time_log2` |
|---:|---:|---:|
| `-0.00 b` | `0.416649` | `174.100876` |
| `-0.10 b` | `0.411781` | `174.116124` |
| `-0.50 b` | `0.385862` | `174.186737` |
| `-1.00 b` | `0.340538` | `174.300052` |

## Exact exhibited C99 source
File: `r44_p8_cg25_v8.c` (`222,697` B, SHA-256 `75f3e15acf654e041684e42018b51b54d9ac529131ffc57598cb1b712d36d6a1`).
```c
/*
 * r44_p8_cg25_v3.c — Self-Contained Freestanding Two-Phase C99 Attack for 44-Round SHA-256
 *   BitSlice-Unified v3: 101g 1-bit slice + 40g/61g pre18/post17 shared-half-tree split +
 *   Full 28-Level Acyclic K_f=1 DFS across all 32 bits (ZERO bs64!) + 32-bit Block-Hoisted Caps!
 *
 * ZERO .rodata, ZERO .data, ZERO .eh_frame, ZERO varshifts, ZERO signed ints,
 * nm -u = EMPTY (0 external symbols; 100% counted sha256_ctr_rng_256 (100% pure SHA-256 CTR!)!).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;
/* All pseudorandom bits generated strictly inside counted sha256_ctr_rng_256 (100% pure SHA-256 CTR!) (0 external symbols!) */

#ifndef P1_WIN_SUPER
#define P1_WIN_SUPER        65536u
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS       4194304u
#endif
#ifndef P1_BLK_OUTERS
#define P1_BLK_OUTERS       1024u
#endif
#ifndef P1_BLK_Q_HI_CAP
#define P1_BLK_Q_HI_CAP     8192u
#define P1_BLK_P17_HI_CAP   8192u
#define P1_BLK_P18_HI_CAP   8192u
#define P1_BLK_EX1_HI_CAP   16384u
#define P1_BLK_EQ17_CAP     2048u
#endif
#ifndef P1_WIN_CAP_Q_HI
#define P1_WIN_CAP_Q_HI     666820000000000ULL
#define P1_WIN_CAP_P17_HI   733610000000000ULL
#define P1_WIN_CAP_P18_HI   1050400000000000ULL
#define P1_WIN_CAP_EX1_HI   1369700000000000ULL
#define P1_WIN_CAP_EQ17     17974000000000ULL
#endif
#ifndef P1_CAP_F16
#define P1_CAP_F16         327680u
#endif
#ifndef P1_CAP_EQ14
#define P1_CAP_EQ14        16384u
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14     32u
#endif
#ifndef P1_CAP_R13
#define P1_CAP_R13         1024u
#endif
#ifndef P1_CAP_R12
#define P1_CAP_R12         4u
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11         2u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10         1u
#endif
#ifndef P1_CAP_F9
#define P1_CAP_F9          1u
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
#define P1_G_WIN_HI        0x503DBDC394EE16D5ULL
#define P1_G_WIN_LO        0xC89B98C2CC158F3DULL
#endif
#ifndef R44_G_WIN_HI
#define R44_G_WIN_HI       0x00CDBCB99D80243CULL
#define R44_G_WIN_LO       0x00021F1A61B00000ULL
#endif
#define P1_CS_INIT_V3      0x3000u

#define CG25_MASK_U0       0x58A91495u
#define CG25_VAL_U0        0x50081084u
#define CG25_MASK_U2       0x50A11494u
#define CG25_VAL_U2        0x40001084u
#define CG25_MASK_U4       0x40000200u
#define R44_K6_SUP         0x40A11494u

/* Public FIPS-180-4 SHA-256 IV and K[0..43] as compile-time hex literals (ZERO .rodata arrays!) */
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

/* Public mathematical constants of the R=44 v1 R44-P8 (p=8, K=29, Q=14, b=31, FIXED W[8]=0x0046cbe2) ring */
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
#define R44_W8_WIT         0x0046cbe2u            /* FIXED W[8]^L in F_8(0x69929b1f, -dW[16]) -> 0.0000 b online F_8! */
#define R44_NEG_DW16       0xdf37ef5eu

/* CORE_b31 S_21 structural masks (12-bit 1q Super-Gauge template; Pinned-W[19], Unpinned-W[18] in F_18_joint) */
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

/* Exact R=44 k29 in {4, 5} ds1_add(W[16], DW16) image targets as compile-time hex literals */
#define IMG_DS1_4          0xffe05000u
#define IMG_DS1_5          0xffdfd000u

typedef struct {
    u32 AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL15, ER15, EL14, ER14;
    u32 T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R;
    u32 T1_12_Lb, T1_12_Rb, CE12_Lb, CE12_Rb;
    u32 EL13_b, ER13_b;
    u32 w17, w18, w16;
    u32 t4;
} f16_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

static f16_surv_t g_surv_f16;
static u32 g_p1_blk_eq14 = 0u;
static u32 g_win_n_eq14 = 0u, g_win_n_r13 = 0u, g_win_n_r12 = 0u, g_win_n_r11 = 0u, g_win_n_r10 = 0u, g_win_n_f9 = 0u;

/* Single-core M_max=1 plain static scalar state (ZERO Phase-2 addressed memory, ZERO multi-core coupling!) */
static u32 g_c_A0 = 0u, g_c_A1 = 0u, g_c_A2 = 0u, g_c_A3 = 0u;
static u32 g_c_A4 = 0u, g_c_A5 = 0u, g_c_A6 = 0u, g_c_A7 = 0u;
static u32 g_c_WL_9 = 0u, g_c_WL_10 = 0u, g_c_WL_11 = 0u, g_c_WL_12 = 0u;
static u32 g_c_WL_13 = 0u, g_c_WL_14 = 0u, g_c_WL_15 = 0u;
static u32 g_c_W16 = 0u, g_c_W17 = 0u, g_c_W18 = 0u;
static u32 g_c_DW9 = 0u, g_c_DW10 = 0u, g_c_DW11 = 0u, g_c_DW12 = 0u;
static u32 g_c_L19_0 = 0u, g_c_L19_1 = 0u, g_c_L19_2 = 0u, g_c_L19_3 = 0u;
static u32 g_c_L19_4 = 0u, g_c_L19_5 = 0u, g_c_L19_6 = 0u, g_c_L19_7 = 0u;
static u32 g_p1_L19_0 = 0u, g_p1_L19_1 = 0u, g_p1_L19_2 = 0u, g_p1_L19_3 = 0u;
static u32 g_p1_L19_4 = 0u, g_p1_L19_5 = 0u, g_p1_L19_6 = 0u, g_p1_L19_7 = 0u;
static u32 g_c_A1MS0 = 0u, g_c_W16N = 0u;
static u32 g_ncores = 0u;

/* ONE single contiguous 8,192-word union RAM (ab=13) for extract_lsbeq_fiber (K_f=2: bank_bit=0 eq15 [0..4095], bank_bit=1 eq14 [4096..4127]) */
static w256_u32_t g_r15_r14_union[8192] __attribute__((aligned(32)));
#define g_r15_buf (&g_r15_r14_union[0])
#define g_r14_buf (&g_r15_r14_union[4096])

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));


static u32 g_win_n_g1 = 0u;
u8  g_r44_out_m0[128];
u8  g_r44_out_m1[128];
u32 g_r44_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

/* Exhibited pure-scalar 64-round FIPS-180-4 SHA-256 CTR PRNG (0 arrays, 0 static const, 100% counted!) */
static u64 g_rng_ctr_0;
static u64 g_rng_ctr_1;
static u64 g_rng_ctr_2;
static u64 g_rng_ctr_3;
static u32 g_rng_iv_0;
static u32 g_rng_iv_1;
static u32 g_rng_iv_2;
static u32 g_rng_iv_3;
static u32 g_rng_iv_4;
static u32 g_rng_iv_5;
static u32 g_rng_iv_6;
static u32 g_rng_iv_7;

#define SHA256_CTR_COMP64_BODY() do { \
    u32 t1, t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x428a2f98u + w0; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x71374491u + w1; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0xb5c0fbcfu + w2; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0xe9b5dba5u + w3; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x3956c25bu + w4; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x59f111f1u + w5; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x923f82a4u + w6; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0xab1c5ed5u + w7; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0xd807aa98u + w8; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x12835b01u + w9; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x243185beu + w10; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x550c7dc3u + w11; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x72be5d74u + w12; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x80deb1feu + w13; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x9bdc06a7u + w14; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    t1 = h + S1(e) + CH(e, f, g) + 0xc19bf174u + w15; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w0 = s1(w14) + w9 + s0(w1) + w0; \
    t1 = h + S1(e) + CH(e, f, g) + 0xe49b69c1u + w0; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w1 = s1(w15) + w10 + s0(w2) + w1; \
    t1 = h + S1(e) + CH(e, f, g) + 0xefbe4786u + w1; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w2 = s1(w0) + w11 + s0(w3) + w2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x0fc19dc6u + w2; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w3 = s1(w1) + w12 + s0(w4) + w3; \
    t1 = h + S1(e) + CH(e, f, g) + 0x240ca1ccu + w3; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w4 = s1(w2) + w13 + s0(w5) + w4; \
    t1 = h + S1(e) + CH(e, f, g) + 0x2de92c6fu + w4; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w5 = s1(w3) + w14 + s0(w6) + w5; \
    t1 = h + S1(e) + CH(e, f, g) + 0x4a7484aau + w5; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w6 = s1(w4) + w15 + s0(w7) + w6; \
    t1 = h + S1(e) + CH(e, f, g) + 0x5cb0a9dcu + w6; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w7 = s1(w5) + w0 + s0(w8) + w7; \
    t1 = h + S1(e) + CH(e, f, g) + 0x76f988dau + w7; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w8 = s1(w6) + w1 + s0(w9) + w8; \
    t1 = h + S1(e) + CH(e, f, g) + 0x983e5152u + w8; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w9 = s1(w7) + w2 + s0(w10) + w9; \
    t1 = h + S1(e) + CH(e, f, g) + 0xa831c66du + w9; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w10 = s1(w8) + w3 + s0(w11) + w10; \
    t1 = h + S1(e) + CH(e, f, g) + 0xb00327c8u + w10; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w11 = s1(w9) + w4 + s0(w12) + w11; \
    t1 = h + S1(e) + CH(e, f, g) + 0xbf597fc7u + w11; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w12 = s1(w10) + w5 + s0(w13) + w12; \
    t1 = h + S1(e) + CH(e, f, g) + 0xc6e00bf3u + w12; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w13 = s1(w11) + w6 + s0(w14) + w13; \
    t1 = h + S1(e) + CH(e, f, g) + 0xd5a79147u + w13; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w14 = s1(w12) + w7 + s0(w15) + w14; \
    t1 = h + S1(e) + CH(e, f, g) + 0x06ca6351u + w14; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w15 = s1(w13) + w8 + s0(w0) + w15; \
    t1 = h + S1(e) + CH(e, f, g) + 0x14292967u + w15; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w0 = s1(w14) + w9 + s0(w1) + w0; \
    t1 = h + S1(e) + CH(e, f, g) + 0x27b70a85u + w0; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w1 = s1(w15) + w10 + s0(w2) + w1; \
    t1 = h + S1(e) + CH(e, f, g) + 0x2e1b2138u + w1; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w2 = s1(w0) + w11 + s0(w3) + w2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x4d2c6dfcu + w2; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w3 = s1(w1) + w12 + s0(w4) + w3; \
    t1 = h + S1(e) + CH(e, f, g) + 0x53380d13u + w3; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w4 = s1(w2) + w13 + s0(w5) + w4; \
    t1 = h + S1(e) + CH(e, f, g) + 0x650a7354u + w4; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w5 = s1(w3) + w14 + s0(w6) + w5; \
    t1 = h + S1(e) + CH(e, f, g) + 0x766a0abbu + w5; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w6 = s1(w4) + w15 + s0(w7) + w6; \
    t1 = h + S1(e) + CH(e, f, g) + 0x81c2c92eu + w6; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w7 = s1(w5) + w0 + s0(w8) + w7; \
    t1 = h + S1(e) + CH(e, f, g) + 0x92722c85u + w7; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w8 = s1(w6) + w1 + s0(w9) + w8; \
    t1 = h + S1(e) + CH(e, f, g) + 0xa2bfe8a1u + w8; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w9 = s1(w7) + w2 + s0(w10) + w9; \
    t1 = h + S1(e) + CH(e, f, g) + 0xa81a664bu + w9; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w10 = s1(w8) + w3 + s0(w11) + w10; \
    t1 = h + S1(e) + CH(e, f, g) + 0xc24b8b70u + w10; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w11 = s1(w9) + w4 + s0(w12) + w11; \
    t1 = h + S1(e) + CH(e, f, g) + 0xc76c51a3u + w11; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w12 = s1(w10) + w5 + s0(w13) + w12; \
    t1 = h + S1(e) + CH(e, f, g) + 0xd192e819u + w12; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w13 = s1(w11) + w6 + s0(w14) + w13; \
    t1 = h + S1(e) + CH(e, f, g) + 0xd6990624u + w13; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w14 = s1(w12) + w7 + s0(w15) + w14; \
    t1 = h + S1(e) + CH(e, f, g) + 0xf40e3585u + w14; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w15 = s1(w13) + w8 + s0(w0) + w15; \
    t1 = h + S1(e) + CH(e, f, g) + 0x106aa070u + w15; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w0 = s1(w14) + w9 + s0(w1) + w0; \
    t1 = h + S1(e) + CH(e, f, g) + 0x19a4c116u + w0; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w1 = s1(w15) + w10 + s0(w2) + w1; \
    t1 = h + S1(e) + CH(e, f, g) + 0x1e376c08u + w1; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w2 = s1(w0) + w11 + s0(w3) + w2; \
    t1 = h + S1(e) + CH(e, f, g) + 0x2748774cu + w2; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w3 = s1(w1) + w12 + s0(w4) + w3; \
    t1 = h + S1(e) + CH(e, f, g) + 0x34b0bcb5u + w3; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w4 = s1(w2) + w13 + s0(w5) + w4; \
    t1 = h + S1(e) + CH(e, f, g) + 0x391c0cb3u + w4; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w5 = s1(w3) + w14 + s0(w6) + w5; \
    t1 = h + S1(e) + CH(e, f, g) + 0x4ed8aa4au + w5; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w6 = s1(w4) + w15 + s0(w7) + w6; \
    t1 = h + S1(e) + CH(e, f, g) + 0x5b9cca4fu + w6; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w7 = s1(w5) + w0 + s0(w8) + w7; \
    t1 = h + S1(e) + CH(e, f, g) + 0x682e6ff3u + w7; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w8 = s1(w6) + w1 + s0(w9) + w8; \
    t1 = h + S1(e) + CH(e, f, g) + 0x748f82eeu + w8; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w9 = s1(w7) + w2 + s0(w10) + w9; \
    t1 = h + S1(e) + CH(e, f, g) + 0x78a5636fu + w9; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w10 = s1(w8) + w3 + s0(w11) + w10; \
    t1 = h + S1(e) + CH(e, f, g) + 0x84c87814u + w10; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w11 = s1(w9) + w4 + s0(w12) + w11; \
    t1 = h + S1(e) + CH(e, f, g) + 0x8cc70208u + w11; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w12 = s1(w10) + w5 + s0(w13) + w12; \
    t1 = h + S1(e) + CH(e, f, g) + 0x90befffau + w12; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w13 = s1(w11) + w6 + s0(w14) + w13; \
    t1 = h + S1(e) + CH(e, f, g) + 0xa4506cebu + w13; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w14 = s1(w12) + w7 + s0(w15) + w14; \
    t1 = h + S1(e) + CH(e, f, g) + 0xbef9a3f7u + w14; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    w15 = s1(w13) + w8 + s0(w0) + w15; \
    t1 = h + S1(e) + CH(e, f, g) + 0xc67178f2u + w15; t2 = S0(a) + MAJ(a, b, c); h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
} while (0)

LOCAL_NOINLINE void sha256_ctr_init_coins(u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
    g_rng_ctr_0 = 0ULL; g_rng_ctr_1 = 0ULL; g_rng_ctr_2 = 0ULL; g_rng_ctr_3 = 0ULL;
    u32 w0 = c0, w1 = c1, w2 = c2, w3 = c3, w4 = c4, w5 = c5, w6 = c6, w7 = c7;
    u32 w8 = 0x52343458u, w9 = 0u, w10 = 0u, w11 = 0u, w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
    u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
    u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
    SHA256_CTR_COMP64_BODY();
    g_rng_iv_0 = a + 0x6a09e667u; g_rng_iv_1 = b + 0xbb67ae85u;
    g_rng_iv_2 = c + 0x3c6ef372u; g_rng_iv_3 = d + 0xa54ff53au;
    g_rng_iv_4 = e + 0x510e527fu; g_rng_iv_5 = f + 0x9b05688cu;
    g_rng_iv_6 = g + 0x1f83d9abu; g_rng_iv_7 = h + 0x5be0cd19u;
}

LOCAL_NOINLINE u256_t sha256_ctr_rng_256(void) {
    u64 c0 = g_rng_ctr_0, c1 = g_rng_ctr_1, c2 = g_rng_ctr_2, c3 = g_rng_ctr_3;
    u64 n0 = c0 + 1ULL;
    u64 z0 = (u64)(n0 == 0ULL);
    u64 n1 = c1 + z0;
    u64 z1 = z0 & (u64)(n1 == 0ULL);
    u64 n2 = c2 + z1;
    u64 z2 = z1 & (u64)(n2 == 0ULL);
    u64 n3 = c3 + z2;
    g_rng_ctr_0 = n0; g_rng_ctr_1 = n1; g_rng_ctr_2 = n2; g_rng_ctr_3 = n3;
    u32 w0 = (u32)(c0), w1 = (u32)(c0 >> 32u), w2 = (u32)(c1), w3 = (u32)(c1 >> 32u);
    u32 w4 = (u32)(c2), w5 = (u32)(c2 >> 32u), w6 = (u32)(c3), w7 = (u32)(c3 >> 32u);
    u32 w8 = 0x80000000u, w9 = 0u, w10 = 0u, w11 = 0u, w12 = 0u, w13 = 0u, w14 = 0u, w15 = 768u;
    u32 h0 = g_rng_iv_0, h1 = g_rng_iv_1, h2 = g_rng_iv_2, h3 = g_rng_iv_3;
    u32 h4 = g_rng_iv_4, h5 = g_rng_iv_5, h6 = g_rng_iv_6, h7 = g_rng_iv_7;
    u32 a = h0, b = h1, c = h2, d = h3, e = h4, f = h5, g = h6, h = h7;
    SHA256_CTR_COMP64_BODY();
    u256_t out;
    out.w0 = ((u64)(a + h0) << 32u) | (u64)(b + h1);
    out.w1 = ((u64)(c + h2) << 32u) | (u64)(d + h3);
    out.w2 = ((u64)(e + h4) << 32u) | (u64)(f + h5);
    out.w3 = ((u64)(g + h6) << 32u) | (u64)(h + h7);
    return out;
}
#undef SHA256_CTR_COMP64_BODY

LOCAL_NOINLINE state8_t compress44_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R44_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43;
    R44_CSTEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R44_CSTEP(SHA256_K_17, w17, w15, w10, w2,  w1);
    R44_CSTEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R44_CSTEP(SHA256_K_19, w19, w17, w12, w4,  w3);
    R44_CSTEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R44_CSTEP(SHA256_K_21, w21, w19, w14, w6,  w5);
    R44_CSTEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R44_CSTEP(SHA256_K_23, w23, w21, w16, w8,  w7);
    R44_CSTEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R44_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R44_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R44_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R44_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R44_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R44_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R44_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R44_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R44_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R44_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R44_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R44_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R44_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R44_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R44_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R44_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R44_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R44_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26); R44_CSTEP(SHA256_K_43, w43, w41, w36, w28, w27);
#undef R44_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: STAGE-0 MIXED_BS64_WC (Br1 x F_18_joint, dim=28) + PURE-U32 BITWAVE
 *   (eq15, eq14) + UNIFIED PURE-CH/FIBER SOLVER (r=13, 12, 11, 10) + ZERO-STATE-EQ W[9] WITNESS
 * ========================================================================================== */

/* ==========================================================================================
 * APPENDIX D — PHASE 1 (v3): BITSLICE-UNIFIED v3 FULL-28-LEVEL ACYCLIC BOOLEAN DFS (ZERO BS64!)
 * ========================================================================================== */
typedef struct {
    u32 cEL14, cER14, cAL10, cAR10;
    u32 EL13_cL, EL13_cR, ne16L, ne16R;
    u32 bA9L, bA9R, a1211xL, a1211xR;
    u32 AL11, AR11, EL15, ER15, rhs17;
} r44v3_outer_t;

typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 a1_mb, a1_mx, a2_mb, a2_mx;
    u32 e1_cb, e1_ce, e2_cb, e2_ce;
    u32 ca1, ca2, ce1, ce2, rhs;
    u64 cur;
} bw_stream_t;

typedef struct { u32 ok, w, cap_hit; } root1_t;


#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)

ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b ^ 1u; }           /* 0g NOT */
ALWAYS_INLINE u32 bool_inc15(u32 x) { return (x + 1u) & 0x7FFFu; }   /* 27g exact 15b HA ripple */
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u) & 0xFFFFu; }   /* 29g exact 16b HA ripple */
/* CIRCUIT_BOOL_LFSR4: 4-bit maximal LFSR x^4 + x^3 + 1 (period 15, EXACTLY 1 XOR gate!) */
ALWAYS_INLINE u32 bool_lfsr4(u32 x) { return ((x << 1u) & 0xEu) | (((x >> 3u) ^ (x >> 2u)) & 1u); }
/* CIRCUIT_BOOL_EQ4_1: exact 4-bit == 1u check (2 OR + 1 AND = 3 gates, NOT=0g!) */
ALWAYS_INLINE u32 bool_eq4_1(u32 x) { return (x & 1u) & ~((x >> 1u) | (x >> 2u) | (x >> 3u)); }
/* CIRCUIT_BOOL_INC14 / INC15: exact 14b (25g) / 15b (27g) HA ripple for 1/15 block hi-counters */
ALWAYS_INLINE u32 bool_inc14(u32 x) { return (x + 1u) & 0x3FFFu; }
/* CIRCUIT_BOOL_S0_64 / S1_64: pure wire-rotation 64-XOR Sigma0/Sigma1 (0 ROTR ORs!) */
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x); }
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x); }


/* CIRCUIT_BOOL_TOG: sparse SSA conditional toggle (<=4 XOR gates, 0 wb!) */
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w, u32 br) { return (w ^ (br << 0u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w, u32 br) { return ((((w ^ (br << 0u)) ^ (br << 2u)) ^ (br << 4u)) ^ (br << 21u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w, u32 br) { return (w ^ (br << 1u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w, u32 br) { return (w ^ (br << 1u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w, u32 br) { return (w ^ (br << 2u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w, u32 br) { return (w ^ (br << 3u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w, u32 br) { return (w ^ (br << 3u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w, u32 br) { return (w ^ (br << 5u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w, u32 br) { return (w ^ (br << 6u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w, u32 br) { return ((((w ^ (br << 6u)) ^ (br << 12u)) ^ (br << 16u)) ^ (br << 23u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w, u32 br) { return (w ^ (br << 7u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w, u32 br) { return (((w ^ (br << 8u)) ^ (br << 20u)) ^ (br << 29u)); } /* 3 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w, u32 br) { return (w ^ (br << 9u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w, u32 br) { return ((((w ^ (br << 10u)) ^ (br << 25u)) ^ (br << 27u)) ^ (br << 29u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w, u32 br) { return ((((w ^ (br << 10u)) ^ (br << 14u)) ^ (br << 19u)) ^ (br << 31u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w, u32 br) { return (w ^ (br << 11u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w, u32 br) { return ((w ^ (br << 12u)) ^ (br << 23u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w, u32 br) { return (w ^ (br << 13u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w, u32 br) { return ((w ^ (br << 13u)) ^ (br << 28u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w, u32 br) { return (w ^ (br << 16u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w, u32 br) { return (w ^ (br << 17u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w, u32 br) { return (w ^ (br << 18u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w, u32 br) { return (w ^ (br << 21u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w, u32 br) { return (w ^ (br << 22u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w, u32 br) { return ((w ^ (br << 24u)) ^ (br << 26u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w, u32 br) { return ((w ^ (br << 27u)) ^ (br << 31u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w, u32 br) { return (w ^ (br << 28u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w, u32 br) { return (w ^ (br << 30u)); } /* 1 XOR gates */

/* CIRCUIT_BOOL_PRE18: 40g exact shared u18 half-tree */
/* ==========================================================================
 * BitSlice-Unified v5C (K_f=1 SPLIT-CHK-CARRY-XOR, carry=55g) Boolean Primitives
 *   - bool_snap0_lv:               <= 3g (grounds pivot bit, <=3 XOR on upper bits)
 *   - bool_tog_lv:                    0g (constant NOT gates on VEC28[lv])
 *   - bool_pack_mid/cx/shr12/adv_q:   0g (pure disjoint wire routing / const NOT)
 *   - bool_pre18_chk_b:              22g (sum-only single u18 + x0..x5 at [24..29])
 *   - bool_pre18_chk_dual_b:         28g (sum-only BOTH u18=0/1 + x0..x5 at [24..29])
 *   - bool_post17_chk1_b:            25g (sum-only single u17 + bok[8] + x6..x11[24..29])
 *   - bool_post17_chk_dual_pack_b:   31g (BOTH u17=0/1 + bok0/1[16..17] + x6..x11[24..29])
 *   - bool_slice1_carry_b:           55g (12x 3g BOR3/ADD3 reusing cx + 19g c0..c2!)
 * ========================================================================== */
#define MAJ1(a,b,c) (((a) & (b)) | (((a) ^ (b)) & (c)))
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
ALWAYS_INLINE u32 bool_pack_mid(u32 cs, u32 p, u32 q) { return (cs & 0x7FFFu) | ((p & 0x3Fu) << 15u) | ((q & 0xFFu) << 21u); }
ALWAYS_INLINE u32 bool_pack_cx(u32 p, u32 q) { return ((p >> 24u) & 0x3Fu) | (((q >> 24u) & 0x3Fu) << 6u); }
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd) { return ((pd >> 12u) & 0xFFFu) | (pd & 0x3F000000u); }
ALWAYS_INLINE u32 bool_adv_q(u32 q) { return ((q >> 8u) & 0xFFu) | (((q >> 17u) & 1u) << 16u) | ((q & 0x3F000000u) ^ 0x3C000000u); }
ALWAYS_INLINE u32 bool_snap0_0(u32 w) { return ((w >> 0u) & 1u) ? (w ^ 0x00000001u) : w; }
ALWAYS_INLINE u32 bool_tog_0(u32 w) { return w ^ 0x00000001u; }
ALWAYS_INLINE u32 bool_snap0_1(u32 w) { return ((w >> 0u) & 1u) ? (w ^ 0x00200015u) : w; }
ALWAYS_INLINE u32 bool_tog_1(u32 w) { return w ^ 0x00200015u; }
ALWAYS_INLINE u32 bool_snap0_2(u32 w) { return ((w >> 1u) & 1u) ? (w ^ 0x00000002u) : w; }
ALWAYS_INLINE u32 bool_tog_2(u32 w) { return w ^ 0x00000002u; }
ALWAYS_INLINE u32 bool_snap0_3(u32 w) { return ((w >> 1u) & 1u) ? (w ^ 0x00000002u) : w; }
ALWAYS_INLINE u32 bool_tog_3(u32 w) { return w ^ 0x00000002u; }
ALWAYS_INLINE u32 bool_snap0_4(u32 w) { return ((w >> 2u) & 1u) ? (w ^ 0x00000004u) : w; }
ALWAYS_INLINE u32 bool_tog_4(u32 w) { return w ^ 0x00000004u; }
ALWAYS_INLINE u32 bool_snap0_5(u32 w) { return ((w >> 3u) & 1u) ? (w ^ 0x00000008u) : w; }
ALWAYS_INLINE u32 bool_tog_5(u32 w) { return w ^ 0x00000008u; }
ALWAYS_INLINE u32 bool_snap0_6(u32 w) { return ((w >> 3u) & 1u) ? (w ^ 0x00000008u) : w; }
ALWAYS_INLINE u32 bool_tog_6(u32 w) { return w ^ 0x00000008u; }
ALWAYS_INLINE u32 bool_snap0_7(u32 w) { return ((w >> 5u) & 1u) ? (w ^ 0x00000020u) : w; }
ALWAYS_INLINE u32 bool_tog_7(u32 w) { return w ^ 0x00000020u; }
ALWAYS_INLINE u32 bool_snap0_8(u32 w) { return ((w >> 6u) & 1u) ? (w ^ 0x00000040u) : w; }
ALWAYS_INLINE u32 bool_tog_8(u32 w) { return w ^ 0x00000040u; }
ALWAYS_INLINE u32 bool_snap0_9(u32 w) { return ((w >> 6u) & 1u) ? (w ^ 0x00811040u) : w; }
ALWAYS_INLINE u32 bool_tog_9(u32 w) { return w ^ 0x00811040u; }
ALWAYS_INLINE u32 bool_snap0_10(u32 w) { return ((w >> 7u) & 1u) ? (w ^ 0x00000080u) : w; }
ALWAYS_INLINE u32 bool_tog_10(u32 w) { return w ^ 0x00000080u; }
ALWAYS_INLINE u32 bool_snap0_11(u32 w) { return ((w >> 8u) & 1u) ? (w ^ 0x20100100u) : w; }
ALWAYS_INLINE u32 bool_tog_11(u32 w) { return w ^ 0x20100100u; }
ALWAYS_INLINE u32 bool_snap0_12(u32 w) { return ((w >> 9u) & 1u) ? (w ^ 0x00000200u) : w; }
ALWAYS_INLINE u32 bool_tog_12(u32 w) { return w ^ 0x00000200u; }
ALWAYS_INLINE u32 bool_snap0_13(u32 w) { return ((w >> 10u) & 1u) ? (w ^ 0x2a000400u) : w; }
ALWAYS_INLINE u32 bool_tog_13(u32 w) { return w ^ 0x2a000400u; }
ALWAYS_INLINE u32 bool_snap0_14(u32 w) { return ((w >> 10u) & 1u) ? (w ^ 0x80084400u) : w; }
ALWAYS_INLINE u32 bool_tog_14(u32 w) { return w ^ 0x80084400u; }
ALWAYS_INLINE u32 bool_snap0_15(u32 w) { return ((w >> 11u) & 1u) ? (w ^ 0x00000800u) : w; }
ALWAYS_INLINE u32 bool_tog_15(u32 w) { return w ^ 0x00000800u; }
ALWAYS_INLINE u32 bool_snap0_16(u32 w) { return ((w >> 12u) & 1u) ? (w ^ 0x00801000u) : w; }
ALWAYS_INLINE u32 bool_tog_16(u32 w) { return w ^ 0x00801000u; }
ALWAYS_INLINE u32 bool_snap0_17(u32 w) { return ((w >> 13u) & 1u) ? (w ^ 0x00002000u) : w; }
ALWAYS_INLINE u32 bool_tog_17(u32 w) { return w ^ 0x00002000u; }
ALWAYS_INLINE u32 bool_snap0_18(u32 w) { return ((w >> 13u) & 1u) ? (w ^ 0x10002000u) : w; }
ALWAYS_INLINE u32 bool_tog_18(u32 w) { return w ^ 0x10002000u; }
ALWAYS_INLINE u32 bool_snap0_19(u32 w) { return ((w >> 16u) & 1u) ? (w ^ 0x00010000u) : w; }
ALWAYS_INLINE u32 bool_tog_19(u32 w) { return w ^ 0x00010000u; }
ALWAYS_INLINE u32 bool_snap0_20(u32 w) { return ((w >> 17u) & 1u) ? (w ^ 0x00020000u) : w; }
ALWAYS_INLINE u32 bool_tog_20(u32 w) { return w ^ 0x00020000u; }
ALWAYS_INLINE u32 bool_snap0_21(u32 w) { return ((w >> 18u) & 1u) ? (w ^ 0x00040000u) : w; }
ALWAYS_INLINE u32 bool_tog_21(u32 w) { return w ^ 0x00040000u; }
ALWAYS_INLINE u32 bool_snap0_22(u32 w) { return ((w >> 21u) & 1u) ? (w ^ 0x00200000u) : w; }
ALWAYS_INLINE u32 bool_tog_22(u32 w) { return w ^ 0x00200000u; }
ALWAYS_INLINE u32 bool_snap0_23(u32 w) { return ((w >> 22u) & 1u) ? (w ^ 0x00400000u) : w; }
ALWAYS_INLINE u32 bool_tog_23(u32 w) { return w ^ 0x00400000u; }
ALWAYS_INLINE u32 bool_snap0_24(u32 w) { return ((w >> 24u) & 1u) ? (w ^ 0x05000000u) : w; }
ALWAYS_INLINE u32 bool_tog_24(u32 w) { return w ^ 0x05000000u; }
ALWAYS_INLINE u32 bool_snap0_25(u32 w) { return ((w >> 27u) & 1u) ? (w ^ 0x88000000u) : w; }
ALWAYS_INLINE u32 bool_tog_25(u32 w) { return w ^ 0x88000000u; }
ALWAYS_INLINE u32 bool_snap0_26(u32 w) { return ((w >> 28u) & 1u) ? (w ^ 0x10000000u) : w; }
ALWAYS_INLINE u32 bool_tog_26(u32 w) { return w ^ 0x10000000u; }
ALWAYS_INLINE u32 bool_snap0_27(u32 w) { return ((w >> 30u) & 1u) ? (w ^ 0x40000000u) : w; }
ALWAYS_INLINE u32 bool_tog_27(u32 w) { return w ^ 0x40000000u; }
ALWAYS_INLINE u32 bool_pre18_chk_0(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>0u)&1u, x0=((o.cEL14>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>0u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>0u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>0u)&1u)&eL, aeR=((o.ne16R>>0u)&1u)&eR;
    u32 x4=((o.EL13_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>0u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>0u)&1u)&aL, xaR=((o.a1211xR>>0u)&1u)&aR;
    u32 ar11=(o.AR11>>0u)&1u, al11=(o.AL11>>0u)&1u, er15=(o.ER15>>0u)&1u, el15=(o.EL15>>0u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_2(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>2u)&1u, x0=((o.cEL14>>2u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>2u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>2u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>2u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>2u)&1u)&eL, aeR=((o.ne16R>>2u)&1u)&eR;
    u32 x4=((o.EL13_cL>>2u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>2u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>2u)&1u)&aL, xaR=((o.a1211xR>>2u)&1u)&aR;
    u32 ar11=(o.AR11>>2u)&1u, al11=(o.AL11>>2u)&1u, er15=(o.ER15>>2u)&1u, el15=(o.EL15>>2u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_4(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>4u)&1u, x0=((o.cEL14>>4u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>4u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>4u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>4u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>4u)&1u)&eL, aeR=((o.ne16R>>4u)&1u)&eR;
    u32 x4=((o.EL13_cL>>4u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>4u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>4u)&1u)&aL, xaR=((o.a1211xR>>4u)&1u)&aR;
    u32 ar11=(o.AR11>>4u)&1u, al11=(o.AL11>>4u)&1u, er15=(o.ER15>>4u)&1u, el15=(o.EL15>>4u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_12(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>12u)&1u, x0=((o.cEL14>>12u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>12u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>12u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>12u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>12u)&1u)&eL, aeR=((o.ne16R>>12u)&1u)&eR;
    u32 x4=((o.EL13_cL>>12u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>12u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>12u)&1u)&aL, xaR=((o.a1211xR>>12u)&1u)&aR;
    u32 ar11=(o.AR11>>12u)&1u, al11=(o.AL11>>12u)&1u, er15=(o.ER15>>12u)&1u, el15=(o.EL15>>12u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_14(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>14u)&1u, x0=((o.cEL14>>14u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>14u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>14u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>14u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>14u)&1u)&eL, aeR=((o.ne16R>>14u)&1u)&eR;
    u32 x4=((o.EL13_cL>>14u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>14u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>14u)&1u)&aL, xaR=((o.a1211xR>>14u)&1u)&aR;
    u32 ar11=(o.AR11>>14u)&1u, al11=(o.AL11>>14u)&1u, er15=(o.ER15>>14u)&1u, el15=(o.EL15>>14u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_15(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>15u)&1u, x0=((o.cEL14>>15u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>15u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>15u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>15u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>15u)&1u)&eL, aeR=((o.ne16R>>15u)&1u)&eR;
    u32 x4=((o.EL13_cL>>15u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>15u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>15u)&1u)&aL, xaR=((o.a1211xR>>15u)&1u)&aR;
    u32 ar11=(o.AR11>>15u)&1u, al11=(o.AL11>>15u)&1u, er15=(o.ER15>>15u)&1u, el15=(o.EL15>>15u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_16(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>16u)&1u, x0=((o.cEL14>>16u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>16u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>16u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>16u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>16u)&1u)&eL, aeR=((o.ne16R>>16u)&1u)&eR;
    u32 x4=((o.EL13_cL>>16u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>16u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>16u)&1u)&aL, xaR=((o.a1211xR>>16u)&1u)&aR;
    u32 ar11=(o.AR11>>16u)&1u, al11=(o.AL11>>16u)&1u, er15=(o.ER15>>16u)&1u, el15=(o.EL15>>16u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_17(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>17u)&1u, x0=((o.cEL14>>17u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>17u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>17u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>17u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>17u)&1u)&eL, aeR=((o.ne16R>>17u)&1u)&eR;
    u32 x4=((o.EL13_cL>>17u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>17u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>17u)&1u)&aL, xaR=((o.a1211xR>>17u)&1u)&aR;
    u32 ar11=(o.AR11>>17u)&1u, al11=(o.AL11>>17u)&1u, er15=(o.ER15>>17u)&1u, el15=(o.EL15>>17u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_19(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>19u)&1u, x0=((o.cEL14>>19u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>19u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>19u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>19u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>19u)&1u)&eL, aeR=((o.ne16R>>19u)&1u)&eR;
    u32 x4=((o.EL13_cL>>19u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>19u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>19u)&1u)&aL, xaR=((o.a1211xR>>19u)&1u)&aR;
    u32 ar11=(o.AR11>>19u)&1u, al11=(o.AL11>>19u)&1u, er15=(o.ER15>>19u)&1u, el15=(o.EL15>>19u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_20(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>20u)&1u, x0=((o.cEL14>>20u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>20u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>20u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>20u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>20u)&1u)&eL, aeR=((o.ne16R>>20u)&1u)&eR;
    u32 x4=((o.EL13_cL>>20u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>20u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>20u)&1u)&aL, xaR=((o.a1211xR>>20u)&1u)&aR;
    u32 ar11=(o.AR11>>20u)&1u, al11=(o.AL11>>20u)&1u, er15=(o.ER15>>20u)&1u, el15=(o.EL15>>20u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_21(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>21u)&1u, x0=((o.cEL14>>21u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>21u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>21u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>21u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>21u)&1u)&eL, aeR=((o.ne16R>>21u)&1u)&eR;
    u32 x4=((o.EL13_cL>>21u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>21u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>21u)&1u)&aL, xaR=((o.a1211xR>>21u)&1u)&aR;
    u32 ar11=(o.AR11>>21u)&1u, al11=(o.AL11>>21u)&1u, er15=(o.ER15>>21u)&1u, el15=(o.EL15>>21u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_23(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>23u)&1u, x0=((o.cEL14>>23u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>23u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>23u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>23u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>23u)&1u)&eL, aeR=((o.ne16R>>23u)&1u)&eR;
    u32 x4=((o.EL13_cL>>23u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>23u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>23u)&1u)&aL, xaR=((o.a1211xR>>23u)&1u)&aR;
    u32 ar11=(o.AR11>>23u)&1u, al11=(o.AL11>>23u)&1u, er15=(o.ER15>>23u)&1u, el15=(o.EL15>>23u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_25(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>25u)&1u, x0=((o.cEL14>>25u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>25u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>25u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>25u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>25u)&1u)&eL, aeR=((o.ne16R>>25u)&1u)&eR;
    u32 x4=((o.EL13_cL>>25u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>25u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>25u)&1u)&aL, xaR=((o.a1211xR>>25u)&1u)&aR;
    u32 ar11=(o.AR11>>25u)&1u, al11=(o.AL11>>25u)&1u, er15=(o.ER15>>25u)&1u, el15=(o.EL15>>25u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_26(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>26u)&1u, x0=((o.cEL14>>26u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>26u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>26u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>26u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>26u)&1u)&eL, aeR=((o.ne16R>>26u)&1u)&eR;
    u32 x4=((o.EL13_cL>>26u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>26u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>26u)&1u)&aL, xaR=((o.a1211xR>>26u)&1u)&aR;
    u32 ar11=(o.AR11>>26u)&1u, al11=(o.AL11>>26u)&1u, er15=(o.ER15>>26u)&1u, el15=(o.EL15>>26u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_27(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>27u)&1u, x0=((o.cEL14>>27u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>27u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>27u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>27u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>27u)&1u)&eL, aeR=((o.ne16R>>27u)&1u)&eR;
    u32 x4=((o.EL13_cL>>27u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>27u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>27u)&1u)&aL, xaR=((o.a1211xR>>27u)&1u)&aR;
    u32 ar11=(o.AR11>>27u)&1u, al11=(o.AL11>>27u)&1u, er15=(o.ER15>>27u)&1u, el15=(o.EL15>>27u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_28(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>28u)&1u, x0=((o.cEL14>>28u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>28u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>28u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>28u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>28u)&1u)&eL, aeR=((o.ne16R>>28u)&1u)&eR;
    u32 x4=((o.EL13_cL>>28u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>28u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>28u)&1u)&aL, xaR=((o.a1211xR>>28u)&1u)&aR;
    u32 ar11=(o.AR11>>28u)&1u, al11=(o.AL11>>28u)&1u, er15=(o.ER15>>28u)&1u, el15=(o.EL15>>28u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_29(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>29u)&1u, x0=((o.cEL14>>29u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>29u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>29u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>29u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>29u)&1u)&eL, aeR=((o.ne16R>>29u)&1u)&eR;
    u32 x4=((o.EL13_cL>>29u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>29u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>29u)&1u)&aL, xaR=((o.a1211xR>>29u)&1u)&aR;
    u32 ar11=(o.AR11>>29u)&1u, al11=(o.AL11>>29u)&1u, er15=(o.ER15>>29u)&1u, el15=(o.EL15>>29u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_31(r44v3_outer_t o, u32 cs, u32 w18) {
    u32 u=(w18>>31u)&1u, x0=((o.cEL14>>31u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>31u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL10>>31u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>31u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne16L>>31u)&1u)&eL, aeR=((o.ne16R>>31u)&1u)&eR;
    u32 x4=((o.EL13_cL>>31u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>31u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a1211xL>>31u)&1u)&aL, xaR=((o.a1211xR>>31u)&1u)&aR;
    u32 ar11=(o.AR11>>31u)&1u, al11=(o.AL11>>31u)&1u, er15=(o.ER15>>31u)&1u, el15=(o.EL15>>31u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_0(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>0u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>0u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>0u)&1u, nR=(o.ne16R>>0u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>0u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>0u)&1u, axR=(o.a1211xR>>0u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>0u)&1u, al11=(o.AL11>>0u)&1u, er15=(o.ER15>>0u)&1u, el15=(o.EL15>>0u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_1(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>1u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>1u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>1u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>1u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>1u)&1u, nR=(o.ne16R>>1u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>1u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>1u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>1u)&1u, axR=(o.a1211xR>>1u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>1u)&1u, al11=(o.AL11>>1u)&1u, er15=(o.ER15>>1u)&1u, el15=(o.EL15>>1u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_3(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>3u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>3u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>3u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>3u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>3u)&1u, nR=(o.ne16R>>3u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>3u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>3u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>3u)&1u, axR=(o.a1211xR>>3u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>3u)&1u, al11=(o.AL11>>3u)&1u, er15=(o.ER15>>3u)&1u, el15=(o.EL15>>3u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_5(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>5u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>5u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>5u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>5u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>5u)&1u, nR=(o.ne16R>>5u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>5u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>5u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>5u)&1u, axR=(o.a1211xR>>5u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>5u)&1u, al11=(o.AL11>>5u)&1u, er15=(o.ER15>>5u)&1u, el15=(o.EL15>>5u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_6(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>6u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>6u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>6u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>6u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>6u)&1u, nR=(o.ne16R>>6u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>6u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>6u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>6u)&1u, axR=(o.a1211xR>>6u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>6u)&1u, al11=(o.AL11>>6u)&1u, er15=(o.ER15>>6u)&1u, el15=(o.EL15>>6u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_7(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>7u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>7u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>7u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>7u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>7u)&1u, nR=(o.ne16R>>7u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>7u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>7u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>7u)&1u, axR=(o.a1211xR>>7u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>7u)&1u, al11=(o.AL11>>7u)&1u, er15=(o.ER15>>7u)&1u, el15=(o.EL15>>7u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_8(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>8u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>8u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>8u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>8u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>8u)&1u, nR=(o.ne16R>>8u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>8u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>8u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>8u)&1u, axR=(o.a1211xR>>8u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>8u)&1u, al11=(o.AL11>>8u)&1u, er15=(o.ER15>>8u)&1u, el15=(o.EL15>>8u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_9(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>9u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>9u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>9u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>9u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>9u)&1u, nR=(o.ne16R>>9u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>9u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>9u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>9u)&1u, axR=(o.a1211xR>>9u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>9u)&1u, al11=(o.AL11>>9u)&1u, er15=(o.ER15>>9u)&1u, el15=(o.EL15>>9u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_10(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>10u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>10u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>10u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>10u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>10u)&1u, nR=(o.ne16R>>10u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>10u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>10u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>10u)&1u, axR=(o.a1211xR>>10u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>10u)&1u, al11=(o.AL11>>10u)&1u, er15=(o.ER15>>10u)&1u, el15=(o.EL15>>10u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_11(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>11u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>11u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>11u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>11u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>11u)&1u, nR=(o.ne16R>>11u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>11u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>11u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>11u)&1u, axR=(o.a1211xR>>11u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>11u)&1u, al11=(o.AL11>>11u)&1u, er15=(o.ER15>>11u)&1u, el15=(o.EL15>>11u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_13(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>13u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>13u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>13u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>13u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>13u)&1u, nR=(o.ne16R>>13u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>13u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>13u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>13u)&1u, axR=(o.a1211xR>>13u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>13u)&1u, al11=(o.AL11>>13u)&1u, er15=(o.ER15>>13u)&1u, el15=(o.EL15>>13u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_18(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>18u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>18u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>18u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>18u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>18u)&1u, nR=(o.ne16R>>18u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>18u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>18u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>18u)&1u, axR=(o.a1211xR>>18u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>18u)&1u, al11=(o.AL11>>18u)&1u, er15=(o.ER15>>18u)&1u, el15=(o.EL15>>18u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_22(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>22u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>22u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>22u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>22u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>22u)&1u, nR=(o.ne16R>>22u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>22u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>22u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>22u)&1u, axR=(o.a1211xR>>22u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>22u)&1u, al11=(o.AL11>>22u)&1u, er15=(o.ER15>>22u)&1u, el15=(o.EL15>>22u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_24(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>24u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>24u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>24u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>24u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>24u)&1u, nR=(o.ne16R>>24u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>24u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>24u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>24u)&1u, axR=(o.a1211xR>>24u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>24u)&1u, al11=(o.AL11>>24u)&1u, er15=(o.ER15>>24u)&1u, el15=(o.EL15>>24u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre18_chk_dual_30(r44v3_outer_t o, u32 cs) {
    u32 x0=((o.cEL14>>30u)&1u)^((cs>>0u)&1u), x1=((o.cER14>>30u)&1u)^((cs>>1u)&1u), x2=((o.cAL10>>30u)&1u)^((cs>>2u)&1u), x3=((o.cAR10>>30u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne16L>>30u)&1u, nR=(o.ne16R>>30u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL13_cL>>30u)&1u)^((cs>>4u)&1u), x5=((o.EL13_cR>>30u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a1211xL>>30u)&1u, axR=(o.a1211xR>>30u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar11=(o.AR11>>30u)&1u, al11=(o.AL11>>30u)&1u, er15=(o.ER15>>30u)&1u, el15=(o.EL15>>30u)&1u, mRx0=ar11^x3, mLx0=al11^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_0(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>0u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>0u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>0u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>0u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>0u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>0u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_4(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>4u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>4u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>4u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>4u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>4u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>4u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_5(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>5u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>5u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>5u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>5u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>5u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>5u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_7(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>7u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>7u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>7u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>7u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>7u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>7u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_8(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>8u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>8u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>8u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>8u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>8u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>8u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_9(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>9u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>9u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>9u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>9u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>9u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>9u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_11(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>11u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>11u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>11u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>11u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>11u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>11u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_14(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>14u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>14u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>14u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>14u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>14u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>14u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_15(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>15u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>15u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>15u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>15u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>15u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>15u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_18(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>18u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>18u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>18u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>18u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>18u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>18u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_19(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>19u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>19u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>19u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>19u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>19u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>19u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_20(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>20u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>20u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>20u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>20u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>20u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>20u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_22(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>22u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>22u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>22u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>22u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>22u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>22u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_23(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>23u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>23u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>23u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>23u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>23u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>23u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_24(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>24u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>24u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>24u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>24u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>24u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>24u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_25(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>25u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>25u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>25u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>25u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>25u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>25u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_26(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>26u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>26u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>26u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>26u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>26u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>26u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_29(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>29u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>29u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>29u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>29u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>29u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>29u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_30(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>30u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>30u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>30u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>30u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>30u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>30u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk1_31(r44v3_outer_t o, u32 cs, u32 p, u32 w17) {
    u32 u=(w17>>31u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA9L>>31u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA9R>>31u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER15>>31u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL15>>31u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>31u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_0(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>0u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>0u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>0u)&1u, el15=(o.EL15>>0u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>0u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_1(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>1u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>1u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>1u)&1u, el15=(o.EL15>>1u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>1u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_2(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>2u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>2u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>2u)&1u, el15=(o.EL15>>2u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>2u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_3(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>3u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>3u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>3u)&1u, el15=(o.EL15>>3u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>3u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_6(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>6u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>6u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>6u)&1u, el15=(o.EL15>>6u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>6u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_10(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>10u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>10u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>10u)&1u, el15=(o.EL15>>10u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>10u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_12(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>12u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>12u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>12u)&1u, el15=(o.EL15>>12u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>12u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_13(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>13u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>13u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>13u)&1u, el15=(o.EL15>>13u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>13u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_16(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>16u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>16u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>16u)&1u, el15=(o.EL15>>16u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>16u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_17(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>17u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>17u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>17u)&1u, el15=(o.EL15>>17u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>17u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_21(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>21u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>21u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>21u)&1u, el15=(o.EL15>>21u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>21u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_27(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>27u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>27u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>27u)&1u, el15=(o.EL15>>27u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>27u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post17_chk_dual_pack_28(r44v3_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA9L>>28u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA9R>>28u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er15=(o.ER15>>28u)&1u, el15=(o.EL15>>28u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er15^1u)&x7), chL=((p>>11u)&1u)^((el15^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs17>>28u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er15^el15);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_slice1_carry_0(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>0u)&1u, u17=(w17>>0u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>0u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>0u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>0u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_1(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>1u)&1u, u17=(w17>>1u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>1u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>1u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>1u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_2(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>2u)&1u, u17=(w17>>2u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>2u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>2u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>2u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_3(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>3u)&1u, u17=(w17>>3u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>3u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>3u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>3u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_4(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>4u)&1u, u17=(w17>>4u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>4u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>4u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>4u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_5(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>5u)&1u, u17=(w17>>5u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>5u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>5u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>5u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_6(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>6u)&1u, u17=(w17>>6u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>6u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>6u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>6u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_7(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>7u)&1u, u17=(w17>>7u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>7u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>7u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>7u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_8(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>8u)&1u, u17=(w17>>8u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>8u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>8u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>8u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_9(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>9u)&1u, u17=(w17>>9u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>9u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>9u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>9u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_10(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>10u)&1u, u17=(w17>>10u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>10u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>10u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>10u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_11(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>11u)&1u, u17=(w17>>11u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>11u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>11u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>11u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_12(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>12u)&1u, u17=(w17>>12u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>12u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>12u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>12u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_13(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>13u)&1u, u17=(w17>>13u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>13u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>13u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>13u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_14(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>14u)&1u, u17=(w17>>14u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>14u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>14u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>14u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_15(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>15u)&1u, u17=(w17>>15u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>15u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>15u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>15u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_16(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>16u)&1u, u17=(w17>>16u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>16u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>16u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>16u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_17(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>17u)&1u, u17=(w17>>17u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>17u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>17u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>17u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_18(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>18u)&1u, u17=(w17>>18u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>18u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>18u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>18u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_19(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>19u)&1u, u17=(w17>>19u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>19u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>19u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>19u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_20(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>20u)&1u, u17=(w17>>20u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>20u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>20u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>20u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_21(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>21u)&1u, u17=(w17>>21u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>21u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>21u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>21u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_22(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>22u)&1u, u17=(w17>>22u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>22u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>22u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>22u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_23(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>23u)&1u, u17=(w17>>23u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>23u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>23u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>23u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_24(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>24u)&1u, u17=(w17>>24u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>24u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>24u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>24u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_25(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>25u)&1u, u17=(w17>>25u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>25u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>25u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>25u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_26(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>26u)&1u, u17=(w17>>26u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>26u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>26u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>26u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_27(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>27u)&1u, u17=(w17>>27u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>27u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>27u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>27u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_28(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>28u)&1u, u17=(w17>>28u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>28u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>28u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>28u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_29(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>29u)&1u, u17=(w17>>29u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>29u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>29u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>29u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_30(r44v3_outer_t o, u32 cm, u32 cx, u32 w17, u32 w18) {
    u32 u18=(w18>>30u)&1u, u17=(w17>>30u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u17), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u17);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA9L>>30u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA9R>>30u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs17>>30u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

#undef MAJ1
#undef BOR3
#undef ADD3

ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                  u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u), t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32, act = (E_lanes & ~p_odd32) | is_O;
    u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
    u32 an2 = act & ~u2, ay2 = act & u2;
    u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
    u32 nxt_lo = (m00 & 0xFFFFu) | (m11 >> 16u) | ((m01 << 16u) | (m00 & 0xFFFF0000u));
    u32 nxt_hi = (m10 & 0xFFFFu) | (m01 >> 16u) | ((m11 << 16u) | (m10 & 0xFFFF0000u));
    u64 nxt = (u64)nxt_lo | ((u64)nxt_hi << 32u);
    if (u == 0u) {
        nxt = ba1 ? nxt : ((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL);
        nxt = ba2 ? nxt : ((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL);
        nxt = be1 ? nxt : ((nxt | (nxt >> 2u)) & 0x3333333333333333ULL);
        nxt = be2 ? nxt : ((nxt | (nxt >> 1u)) & 0x5555555555555555ULL);
    } else {
        nxt = ba1 ? ((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) : nxt;
        nxt = ba2 ? ((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) : nxt;
        nxt = be1 ? ((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) : nxt;
        nxt = be2 ? ((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) : nxt;
    }
    return nxt;
}

ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                      u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        { u64 t = v & 0x5555555555555555ULL; v = be2 ? v : (t | (t << 1u)); }
        { u64 t = v & 0x3333333333333333ULL; v = be1 ? v : (t | (t << 2u)); }
        { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = ba2 ? v : (t | (t << 4u)); }
        { u64 t = v & 0x00FF00FF00FF00FFULL; v = ba1 ? v : (t | (t << 8u)); }
    } else {
        { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = be2 ? (t | (t >> 1u)) : v; }
        { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = be1 ? (t | (t >> 2u)) : v; }
        { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = ba2 ? (t | (t >> 4u)) : v; }
        { u64 t = v & 0xFF00FF00FF00FF00ULL; v = ba1 ? (t | (t >> 8u)) : v; }
    }
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = ((~t2) & (~t1)) & 0xFFFFu, m01 = ((~t2) & t1) & 0xFFFFu;
    u32 m10 = (t2 & (~t1)) & 0xFFFFu,    m11 = (t2 & t1) & 0xFFFFu;
    u32 c0  = ((~p_odd) & 0xFFFFu) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2  = ((~p_odd) & 0xFFFFu) & mid;
    u32 c1  = p_odd & mid;
    u32 c3  = p_odd & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m  = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u;
    u32 A0    = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u;
    u32 B0    = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u;
    u32 C0    = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u;
    u32 D0    = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    st.cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
           | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}

ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    return st;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1_free_u32(st);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift pure-u32/u64 SWAR + exact adjoint multi-root extractor for eq15 (fmode=15u) and eq14 (fmode=14u) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, w256_u32_t *out_w, u32 out_cap, u32 d_max, u32 max_iters) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
        a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
        e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
        e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
        ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
        ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
        a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
        e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
        e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
        ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
        ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u32(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u32(vnext, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 15u) {
                ok = (((ds0_add(w, R44_DW15) + R44_DW14) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 14u) {
                ok = (((ds0_add(w, R44_DW14) + R44_DW13 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) out_w[cnt++].v = w;
            sp--; acc <<= 1u;
            a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
            a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
            e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
            e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
            ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
            ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
                a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
                e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
                e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
                ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
                ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
                a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
                e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
                e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
                ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
                ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Unified constant-shift 16-state pure-CH + ds0-fiber DFS solver for r=13, 12, 11, and 10 (K_f=4) */
/* Exact zero-RAM full-2^32 scalar enumeration for r=13, 12, 11, 10 (unconditional 0.0000e+00 structural cap loss!) */
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel, u32 rhs, u32 dW, u32 ytgt) {
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    u32 ec1 = el_a & el_b, ee1 = ~el_a, ec2 = er_a & er_b, ee2 = ~er_a;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 w = base | lo;
            u32 chR = ec2 ^ (ee2 & (cer_md - w));
            u32 chL = ec1 ^ (ee1 & (cel - w));
            if ((chR - chL) == rhs) {
                if (((ds0_add(w, dW) - ytgt) & P1_FIBER_MASK) == 0u) {
                    res.ok = 1u; res.w = w; return res;
                }
            }
        }
    }
    return res;
}

/* Exact zero-RAM exhaustive 2^32 witness finder for ZERO-STATE-EQ W[9] in F_9(d9, T_9) (0 cap loss, K_f=1!) */
LOCAL_NOINLINE root1_t find_f9_wit(u32 d9, u32 tgt, u32 start_w) {
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    u32 w = start_w;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            if (((ds0_add(w, d9) - tgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact R=44 v1 Phase-1 core verifier (r=8..20 -> S_21 in CORE_b31, W[0..30] FIPS-180-4 exact!) */
LOCAL_NOINLINE u32 verify_phase1_core_r44(const u32 S8[8], const u32 WL[16], const u32 WR[16], u32 w16_core, u32 w17_core, u32 w18_core) {
    u32 L[8], R[8];
    L[0]=S8[0]; L[1]=S8[1]; L[2]=S8[2]; L[3]=S8[3]; L[4]=S8[4]; L[5]=S8[5]; L[6]=S8[6]; L[7]=S8[7];
    R[0]=S8[0]; R[1]=S8[1]; R[2]=S8[2]; R[3]=S8[3]; R[4]=S8[4]; R[5]=S8[5]; R[6]=S8[6]; R[7]=S8[7];
#define V44_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V44_STEP(SHA256_K_8,  WL[8],  WR[8]);  V44_STEP(SHA256_K_9,  WL[9],  WR[9]);  V44_STEP(SHA256_K_10, WL[10], WR[10]);
    V44_STEP(SHA256_K_11, WL[11], WR[11]); V44_STEP(SHA256_K_12, WL[12], WR[12]); V44_STEP(SHA256_K_13, WL[13], WR[13]);
    V44_STEP(SHA256_K_14, WL[14], WR[14]); V44_STEP(SHA256_K_15, WL[15], WR[15]);
    V44_STEP(SHA256_K_16, w16_core,    w16_core    + R44_DW16);
    V44_STEP(SHA256_K_17, w17_core,    w17_core    + R44_DW17);
    V44_STEP(SHA256_K_18, w18_core,    w18_core    + R44_DW18);
    g_p1_L19_0 = L[0]; g_p1_L19_1 = L[1]; g_p1_L19_2 = L[2]; g_p1_L19_3 = L[3];
    g_p1_L19_4 = L[4]; g_p1_L19_5 = L[5]; g_p1_L19_6 = L[6]; g_p1_L19_7 = L[7];
    V44_STEP(SHA256_K_19, R44_W19_L,   R44_W19_L   + R44_DW19);
    V44_STEP(SHA256_K_20, R44_W20_REF, R44_W20_REF + B31_DK);
#undef V44_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - R44_W20_REF) ^ RING_CA) | ((L[4] - R44_W20_REF) ^ RING_CE);
    bad |= ((L[1] & CG25_MASK_U0) ^ CG25_VAL_U0) | ((L[5] & CG25_MASK_U2) ^ CG25_VAL_U2);
    bad |= ((R[7] & CG25_MASK_U4) ^ CG25_MASK_U4);
    if (bad != 0u) return 0u;

    /* Exact 8-word triangular schedule witness W[0..30] anchored at (w16_core, w17_core, w18_core, R44_W19_L, R44_W20_REF) */
    u32 w21 = 0x11111111u, w22 = 0x22222222u, w23 = 0x33333333u;
    u32 w7 = w23         - s1(w21)        - w16_core - s0(WL[8]);
    u32 w6 = w22         - s1(R44_W20_REF)- WL[15]   - s0(w7);
    u32 w5 = w21         - s1(R44_W19_L)  - WL[14]   - s0(w6);
    u32 w4 = R44_W20_REF - s1(w18_core)   - WL[13]   - s0(w5);
    u32 w3 = R44_W19_L   - s1(w17_core)   - WL[12]   - s0(w4);
    u32 w2 = w18_core    - s1(w16_core)   - WL[11]   - s0(w3);
    u32 w1 = w17_core    - s1(WL[15])     - WL[10]   - s0(w2);
    u32 w0 = w16_core    - s1(WL[14])     - WL[9]    - s0(w1);
    u32 ML[31], MR[31];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=w4; MR[4]=w4; ML[5]=w5; MR[5]=w5; ML[6]=w6; MR[6]=w6; ML[7]=w7; MR[7]=w7;
    ML[8]=WL[8];   MR[8]=WR[8];   ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10];
    ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
    ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
    ML[16] = s1(ML[14]) + ML[9] + s0(ML[1]) + ML[0];
    MR[16] = s1(MR[14]) + MR[9] + s0(MR[1]) + MR[0];
    ML[17] = s1(ML[15]) + ML[10] + s0(ML[2]) + ML[1];
    MR[17] = s1(MR[15]) + MR[10] + s0(MR[2]) + MR[1];
    ML[18] = s1(ML[16]) + ML[11] + s0(ML[3]) + ML[2];
    MR[18] = s1(MR[16]) + MR[11] + s0(MR[3]) + MR[2];
    ML[19] = s1(ML[17]) + ML[12] + s0(ML[4]) + ML[3];
    MR[19] = s1(MR[17]) + MR[12] + s0(MR[4]) + MR[3];
    ML[20] = s1(ML[18]) + ML[13] + s0(ML[5]) + ML[4];
    MR[20] = s1(MR[18]) + MR[13] + s0(MR[5]) + MR[4];
    ML[21] = s1(ML[19]) + ML[14] + s0(ML[6]) + ML[5];
    MR[21] = s1(MR[19]) + MR[14] + s0(MR[6]) + MR[5];
    ML[22] = s1(ML[20]) + ML[15] + s0(ML[7]) + ML[6];
    MR[22] = s1(MR[20]) + MR[15] + s0(MR[7]) + MR[6];
    ML[23] = s1(ML[21]) + ML[16] + s0(ML[8]) + ML[7];
    MR[23] = s1(MR[21]) + MR[16] + s0(MR[8]) + MR[7];
    ML[24] = s1(ML[22]) + ML[17] + s0(ML[9]) + ML[8];
    MR[24] = s1(MR[22]) + MR[17] + s0(MR[9]) + MR[8];
    ML[25] = s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9];
    MR[25] = s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
    ML[26] = s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10];
    MR[26] = s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
    ML[27] = s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11];
    MR[27] = s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
    ML[28] = s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12];
    MR[28] = s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
    ML[29] = s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13];
    MR[29] = s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
    ML[30] = s1(ML[28]) + ML[23] + s0(ML[15]) + ML[14];
    MR[30] = s1(MR[28]) + MR[23] + s0(MR[15]) + MR[14];
    u32 sbad = 0u;
    sbad |= ((MR[16] - ML[16]) ^ R44_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R44_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ R44_DW18) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) ^ R44_DW19) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24])) & P1_FIBER_MASK;
    sbad |= ((MR[25] - ML[25]) | (MR[26] - ML[26]) | (MR[27] - ML[27]) | (MR[28] - ML[28])) & P1_FIBER_MASK;
    sbad |= ((MR[29] - ML[29]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= (MR[30] - ML[30]) & P1_FIBER_MASK;
    u32 y16 = ds0_add(w16_core, R44_DW16) + R44_DW15;
    u32 f16_ok = ((((y16 + IMG_DS1_4) & P1_FIBER_MASK) == 0u) ||
                  (((y16 + IMG_DS1_5) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f16_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[8], R44_DW8) - R44_NEG_DW16) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[9], WR[9] - WL[9]) - R44_T9) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f16_survivor(void) {
    f16_surv_t sv = g_surv_f16;
    u32 EL13 = sv.EL13_b - sv.w17, ER13 = sv.ER13_b - sv.w17;
    u32 AL9  = EL13 - sv.T1_13_L,  AR9  = ER13 - sv.T1_13_R;
    u32 T1_12_L = sv.T1_12_Lb - MAJ(sv.AL11, sv.AL10, AL9);
    u32 T1_12_R = sv.T1_12_Rb - MAJ(sv.AR11, sv.AR10, AR9);
    u32 CE12_L  = sv.CE12_Lb  - CH(sv.EL15, sv.EL14, EL13);
    u32 CE12_R  = sv.CE12_Rb  - CH(sv.ER15, sv.ER14, ER13);

    u32 EL12 = CE12_L - sv.w16, ER12 = CE12_R - (sv.w16 + R44_DW16);
    u32 AL8  = EL12 - T1_12_L,  AR8  = ER12 - T1_12_R;
    u32 T1_11_L = sv.AL11 - S0(sv.AL10) - MAJ(sv.AL10, AL9, AL8);
    u32 T1_11_R = sv.AR11 - S0(sv.AR10) - MAJ(sv.AR10, AR9, AR8);
    u32 CE11_L  = sv.T1_15_L - S1(sv.EL14) - CH(sv.EL14, EL13, EL12) - SHA256_K_15;
    u32 CE11_R  = sv.T1_15_R - S1(sv.ER14) - CH(sv.ER14, ER13, ER12) - SHA256_K_15;

    u32 rhs15 = ((sv.AR10 - sv.AL10) - (S0(AR9) - S0(AL9))) - ((sv.T1_14_R - sv.T1_14_L) - (S1(ER13) - S1(EL13)) - R44_DW14);
    lsbeq_t eq15 = {AR9, AR8, AL9, AL8, ER13, ER12, EL13, EL12, CE11_R - T1_11_R - R44_DW15, CE11_L - T1_11_L, CE11_R - R44_DW15, CE11_L, rhs15};
    if (!bitwave_lsb_exists_full(eq15)) return 0u;
    u32 n15 = extract_lsbeq_fiber(eq15, 15u, g_r15_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW12 = R44_DW19 - ds1_add(sv.w17, R44_DW17);
    u32 dW11 = R44_DW18 - ds1_add(sv.w16, R44_DW16);
    u32 y13  = 0u - dW12;
    u32 y12  = B31_DK - dW11;

    for (u32 i15 = 0u; i15 < n15 && g_win_n_eq14 < P1_CAP_EQ14 && g_p1_blk_eq14 < 256u && g_win_n_f9 < P1_CAP_F9; i15++) {
        u32 w15 = g_r15_buf[i15].v;
        u32 EL11 = CE11_L - w15, ER11 = CE11_R - (w15 + R44_DW15);
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        if (AL7 != AR7) continue;
        u32 T1_10_L = sv.AL10 - S0(AL9) - MAJ(AL9, AL8, AL7);
        u32 T1_10_R = sv.AR10 - S0(AR9) - MAJ(AR9, AR8, AL7);
        u32 CE10_L  = sv.T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K_14;
        u32 CE10_R  = sv.T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K_14;
        u32 rhs14  = ((AR9 - AL9) - (S0(AR8) - S0(AL8))) - ((sv.T1_13_R - sv.T1_13_L) - (S1(ER12) - S1(EL12)) - R44_DW13);
        lsbeq_t eq14 = {AR8, AL7, AL8, AL7, ER12, ER11, EL12, EL11, CE10_R - T1_10_R - R44_DW14, CE10_L - T1_10_L, CE10_R - R44_DW14, CE10_L, rhs14};
        if (!bitwave_lsb_exists_full(eq14)) continue;
        g_win_n_eq14++;
        g_p1_blk_eq14++;
        u32 n14 = extract_lsbeq_fiber(eq14, 14u, g_r14_buf, P1_OUT_CAP_R14, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        u32 dW10 = R44_DW17 - ds1_add(w15, R44_DW15);
        u32 y11  = 0u - R44_DW19 - dW10;

        for (u32 i14 = 0u; i14 < n14 && g_win_n_r13 < P1_CAP_R13 && g_win_n_f9 < P1_CAP_F9; i14++) {
            u32 w14 = g_r14_buf[i14].v;
            u32 EL10 = CE10_L - w14, ER10 = CE10_R - (w14 + R44_DW14);
            u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
            if (AL6 != AR6) continue;
            u32 T1_9_L = AL9 - S0(AL8) - MAJ(AL8, AL7, AL6);
            u32 T1_9_R = AR9 - S0(AR8) - MAJ(AR8, AL7, AL6);
            u32 CE9_L  = sv.T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K_13;
            u32 CE9_R  = sv.T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - SHA256_K_13;
            if ((CE9_R - CE9_L - R44_DW13) != (T1_9_R - T1_9_L)) continue;
            g_win_n_r13++;

            u32 dW9 = R44_DW16 - ds1_add(w14, R44_DW14);
            u32 y10 = 0u - R44_DW18 - dW9;
            u32 rhs13 = (T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - dW12 - R44_DW8;
            root1_t r13 = find_rch_exact(ER11, ER10, EL11, EL10, CE9_R - R44_DW13, CE9_L, rhs13, R44_DW13, y13);
            if (!r13.ok) continue;
            u32 w13 = r13.w;
            u32 EL9 = CE9_L - w13, ER9 = CE9_R - (w13 + R44_DW13);
            u32 A5  = EL9 - T1_9_L;
            u32 T1_8_L = AL8 - S0(AL7) - MAJ(AL7, AL6, A5);
            u32 CE8_L  = T1_12_L - S1(EL11) - CH(EL11, EL10, EL9) - SHA256_K_12;
            u32 CE8_R  = T1_12_R - S1(ER11) - CH(ER11, ER10, ER9) - SHA256_K_12;
            if ((CE8_R - CE8_L - dW12) != R44_DW8) continue;
            if (g_win_n_r12 >= P1_CAP_R12) continue;
            g_win_n_r12++;

            u32 rhs12 = (T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - dW11;
            root1_t r12 = find_rch_exact(ER10, ER9, EL10, EL9, CE8_R - dW12, CE8_L, rhs12, dW12, y12);
            if (!r12.ok) continue;
            u32 w12 = r12.w;
            u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + dW12);
            if ((ER8 - EL8) != R44_DW8) continue;
            u32 A4 = EL8 - T1_8_L;
            u32 CE7_L = T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K_11;
            u32 CE7_R = T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K_11;
            if ((CE7_R - CE7_L) != dW11) continue;
            if (g_win_n_r11 >= P1_CAP_R11) continue;
            g_win_n_r11++;

            u32 rhs11 = (T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - dW10;
            root1_t r11 = find_rch_exact(ER9, ER8, EL9, EL8, CE7_R - dW11, CE7_L, rhs11, dW11, y11);
            if (!r11.ok) continue;
            u32 w11 = r11.w;
            u32 E7 = CE7_L - w11;
            u32 CE6_L = T1_10_L - S1(EL9) - CH(EL9, EL8, E7) - SHA256_K_10;
            u32 CE6_R = T1_10_R - S1(ER9) - CH(ER9, ER8, E7) - SHA256_K_10;
            if ((CE6_R - CE6_L) != dW10) continue;
            if (g_win_n_r10 >= P1_CAP_R10) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
            root1_t r10 = find_rch_exact(ER8, E7, EL8, E7, CE6_R - dW10, CE6_L, rhs10, dW10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 E6 = CE6_L - w10;
            g_win_n_f9++;

            /* ZERO STATE EQUATION ON W[9]: any w9 with ds0(w9, dW9) == R44_T9 yields E5L==E5R & E4L==E4R identically! */
            root1_t r9 = find_f9_wit(dW9, R44_T9, sv.t4);
            if (!r9.ok) continue;
            u32 w9 = r9.w;
            u32 E5 = T1_9_L - S1(EL8) - CH(EL8, E7, E6) - SHA256_K_9 - w9;
            u32 E4 = T1_8_L - S1(E7)  - CH(E7,  E6, E5) - SHA256_K_8 - R44_W8_WIT;

            u32 S8[8]  = {AL7, AL6, A5, A4, E7, E6, E5, E4};
            u32 WL[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, R44_W8_WIT, w9, w10, w11, w12, w13, w14, w15};
            u32 WR[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, R44_W8_WIT + R44_DW8, w9 + dW9, w10 + dW10,
                           w11 + dW11, w12 + dW12, w13 + R44_DW13, w14 + R44_DW14, w15 + R44_DW15};
            if (!verify_phase1_core_r44(S8, WL, WR, sv.w16, sv.w17, sv.w18)) continue;

            if (g_ncores == 0u) {
                u32 A3 = E7 - (AL7 - S0(AL6) - MAJ(AL6, A5, A4));
                u32 A2 = E6 - (AL6 - S0(A5)  - MAJ(A5,  A4, A3));
                u32 A1 = E5 - (A5  - S0(A4)  - MAJ(A4,  A3, A2));
                u32 A0 = E4 - (A4  - S0(A3)  - MAJ(A3,  A2, A1));
                g_c_A0 = A0; g_c_A1 = A1; g_c_A2 = A2; g_c_A3 = A3;
                g_c_A4 = A4; g_c_A5 = A5; g_c_A6 = AL6; g_c_A7 = AL7;
                g_c_WL_9 = w9; g_c_WL_10 = w10; g_c_WL_11 = w11; g_c_WL_12 = w12;
                g_c_WL_13 = w13; g_c_WL_14 = w14; g_c_WL_15 = w15;
                g_c_W16 = sv.w16; g_c_W17 = sv.w17; g_c_W18 = sv.w18;
                g_c_DW9 = dW9; g_c_DW10 = dW10; g_c_DW11 = dW11; g_c_DW12 = dW12;
                g_c_A1MS0 = A1 - S0(A0);
                g_c_W16N  = sv.w16 - s1(w14) - w9 - A0;
                g_c_L19_0 = g_p1_L19_0; g_c_L19_1 = g_p1_L19_1; g_c_L19_2 = g_p1_L19_2; g_c_L19_3 = g_p1_L19_3;
                g_c_L19_4 = g_p1_L19_4; g_c_L19_5 = g_p1_L19_5; g_c_L19_6 = g_p1_L19_6; g_c_L19_7 = g_p1_L19_7;
                g_ncores  = 1u;
                return 1u;
            }
        }
    }
    return 0u;
}


/* Scalar working state for acyclic BitSlice-Unified v4 Stage-0 DFS (zero arrays, zero .rodata!) */
static r44v3_outer_t g_p1_o;
/* Block-hoisted context (written ONCE per B = 1,024-outer block, read only on rare eq17_leaf hits!) */
static u32 g_blk_AL14, g_blk_AR14, g_blk_EL18, g_blk_ER18, g_blk_ne18L, g_blk_ne18R;
static u32 g_blk_T1_17_L, g_blk_T1_17_R, g_blk_cEL16_b, g_blk_cER16_b, g_blk_ne19L, g_blk_ne19R;
static u32 g_blk_cT1_16_mL, g_blk_cT1_16_mR, g_blk_mx15_14_L, g_blk_mx15_14_R;
static u32 g_blk_cT1_15_bL, g_blk_cT1_15_bR;
/* Only 1 per-outer scalar saved for lazy eq17_leaf recompute (saves 11 x 32b wb/outer!) */
static u32 g_p1_ER17_cur;
static u32 g_p1_n_f16, g_p1_found_core;
/* 4-bit LFSR lo (range 1..15, 4-bit wb!) + 14/15-bit block hi counters (updated 1/15 via W_a=0,W_r=0 helpers!) */
static u32 g_p1_q_lo, g_p1_p17_lo, g_p1_p18_lo, g_p1_ex1_lo;
static u32 g_p1_q_hi, g_p1_p17_hi, g_p1_p18_hi, g_p1_ex1_hi, g_p1_blk_eq17;

LOCAL_NOINLINE void inc_p1_q_hi(void)   { g_p1_q_hi   = bool_inc14(g_p1_q_hi); }
LOCAL_NOINLINE void inc_p1_p17_hi(void) { g_p1_p17_hi = bool_inc14(g_p1_p17_hi); }
LOCAL_NOINLINE void inc_p1_p18_hi(void) { g_p1_p18_hi = bool_inc14(g_p1_p18_hi); }
LOCAL_NOINLINE void inc_p1_ex1_hi(void) { g_p1_ex1_hi = bool_inc15(g_p1_ex1_hi); }

LOCAL_NOINLINE void eq17_leaf_r44v8(u32 cw17, u32 cw18) {
    if (g_p1_found_core != 0u || g_p1_blk_eq17 >= P1_BLK_EQ17_CAP) return;
    g_p1_blk_eq17++;
    /* Lazy recompute of 12 outer words from g_p1_ER17_cur + block constants (only 0.062x/outer!) */
    u32 ER17 = g_p1_ER17_cur, EL17 = ER17 + CORE_DE18;
    u32 EL16 = g_blk_cEL16_b - (g_blk_ne19L & EL17), ER16 = g_blk_cER16_b - (g_blk_ne19R & ER17);
    u32 AL13 = EL17 - g_blk_T1_17_L, AR13 = ER17 - g_blk_T1_17_R;
    u32 T1_16_L = g_blk_cT1_16_mL - (g_blk_mx15_14_L & AL13);
    u32 T1_16_R = g_blk_cT1_16_mR - (g_blk_mx15_14_R & AR13);
    u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
    u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
    u32 T1_15_L = g_blk_cT1_15_bL - (((g_blk_AL14 ^ AL13) & xL13_12) ^ AL13);
    u32 T1_15_R = g_blk_cT1_15_bR - (((g_blk_AR14 ^ AR13) & xR13_12) ^ AR13);
    u32 T1_14_L = g_p1_o.cEL14 - g_p1_o.cAL10, T1_14_R = g_p1_o.cER14 - g_p1_o.cAR10;
    u32 T1_12_Lb = AL12 - bool_S0_64(g_p1_o.AL11), T1_12_Rb = AR12 - bool_S0_64(g_p1_o.AR11);
    u32 CE12_Lb  = T1_16_L - bool_S1_64(g_p1_o.EL15) - SHA256_K_16;
    u32 CE12_Rb  = T1_16_R - bool_S1_64(g_p1_o.ER15) - SHA256_K_16;

    u32 h_EL14 = g_p1_o.cEL14 - cw18, h_ER14 = g_p1_o.cER14 - cw18;
    u32 h_AL10 = g_p1_o.cAL10 - cw18, h_AR10 = g_p1_o.cAR10 - cw18;
    u32 h_EL13_b = g_p1_o.EL13_cL - (g_p1_o.ne16L & h_EL14), h_ER13_b = g_p1_o.EL13_cR - (g_p1_o.ne16R & h_ER14);
    u32 T1_13_cL = 0u - g_p1_o.bA9L, T1_13_cR = 0u - g_p1_o.bA9R;
    u32 h_T1_13_L = T1_13_cL - (g_p1_o.a1211xL & h_AL10), h_T1_13_R = T1_13_cR - (g_p1_o.a1211xR & h_AR10);
    u32 EL13 = h_EL13_b - cw17, ER13 = h_ER13_b - cw17;
    u32 AL9  = EL13 - h_T1_13_L, AR9 = ER13 - h_T1_13_R;
    u32 T1_12_L = T1_12_Lb - MAJ(g_p1_o.AL11, h_AL10, AL9), T1_12_R = T1_12_Rb - MAJ(g_p1_o.AR11, h_AR10, AR9);
    u32 CE12_L  = CE12_Lb  - CH(g_p1_o.EL15, h_EL14, EL13), CE12_R  = CE12_Rb  - CH(g_p1_o.ER15, h_ER14, ER13);
    u32 rhs16   = ((g_p1_o.AR11 - g_p1_o.AL11) - (bool_S0_64(h_AR10) - bool_S0_64(h_AL10)))
                - ((T1_15_R - T1_15_L) - (bool_S1_64(h_ER14) - bool_S1_64(h_EL14)) - R44_DW15);
    u32 ca1 = CE12_R - T1_12_R - R44_DW16, ca2 = CE12_L - T1_12_L;
    u32 ce1 = CE12_R - R44_DW16,           ce2 = CE12_L;
    u32 mar_b = h_AR10 & AR9, mar_x = h_AR10 ^ AR9;
    u32 mal_b = h_AL10 & AL9, mal_x = h_AL10 ^ AL9;
    u32 cer_b = h_ER14 & ER13, cer_e = ~h_ER14;
    u32 cel_b = h_EL14 & EL13, cel_e = ~h_EL14;

    u32 w16 = 0x8f387479u;
    u32 hit16 = 0u, win_w16 = 0u;
#define CHK_F16_STEP(gx) do { \
    w16 ^= (gx); \
    u32 mR = mar_b ^ (mar_x & (ca1 - w16)); \
    u32 mL = mal_b ^ (mal_x & (ca2 - w16)); \
    u32 cR = cer_b ^ (cer_e & (ce1 - w16)); \
    u32 cL = cel_b ^ (cel_e & (ce2 - w16)); \
    u32 eq = (u32)((mR + cL) == (mL + cR + rhs16)); \
    hit16 |= eq; \
    win_w16 = eq ? w16 : win_w16; \
} while (0)
    CHK_F16_STEP(0x00000000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00840801u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x40800204u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00840801u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
    CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
#undef CHK_F16_STEP
    if (hit16 && g_p1_n_f16 < P1_CAP_F16) {
        g_p1_n_f16++;
        u256_t _t4r = sha256_ctr_rng_256();
        g_surv_f16.AL12 = AL12; g_surv_f16.AR12 = AR12;
        g_surv_f16.AL11 = g_p1_o.AL11; g_surv_f16.AR11 = g_p1_o.AR11;
        g_surv_f16.AL10 = h_AL10; g_surv_f16.AR10 = h_AR10;
        g_surv_f16.EL15 = g_p1_o.EL15; g_surv_f16.ER15 = g_p1_o.ER15;
        g_surv_f16.EL14 = h_EL14; g_surv_f16.ER14 = h_ER14;
        g_surv_f16.T1_16_L = T1_16_L; g_surv_f16.T1_16_R = T1_16_R;
        g_surv_f16.T1_15_L = T1_15_L; g_surv_f16.T1_15_R = T1_15_R;
        g_surv_f16.T1_14_L = T1_14_L; g_surv_f16.T1_14_R = T1_14_R;
        g_surv_f16.T1_13_L = h_T1_13_L; g_surv_f16.T1_13_R = h_T1_13_R;
        g_surv_f16.T1_12_Lb = T1_12_Lb; g_surv_f16.T1_12_Rb = T1_12_Rb;
        g_surv_f16.CE12_Lb  = CE12_Lb;  g_surv_f16.CE12_Rb  = CE12_Rb;
        g_surv_f16.EL13_b   = h_EL13_b; g_surv_f16.ER13_b   = h_ER13_b;
        g_surv_f16.w17 = cw17; g_surv_f16.w18 = cw18; g_surv_f16.w16 = win_w16; g_surv_f16.t4 = (u32)(_t4r.w0);
        if (phase1_close_f16_survivor()) {
            g_p1_found_core = 1u;
            g_p1_q_hi = 0x2000u; g_p1_p17_hi = 0x2000u; g_p1_p18_hi = 0x2000u; g_p1_ex1_hi = 0x4000u;
        }
    }
}

LOCAL_NOINLINE void dfs_v3_21(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_29(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_30(g_p1_o, cs);
    u32 cw18 = bool_snap0_27(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_30(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_30(g_p1_o, cm, cx, w17, cw18);
                u32 px0  = bool_pre18_chk_31(g_p1_o, csx0, cw18);
                u32 qx0  = bool_post17_chk1_31(g_p1_o, csx0, px0, w17);
                if ((qx0 >> 8u) & 1u) {
                    eq17_leaf_r44v8(w17, cw18);
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_27(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_20(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_27(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_28(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_28(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_26(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_28(g_p1_o, cm, cx, cw17, w18);
                u32 px0  = bool_pre18_chk_29(g_p1_o, csx0, w18);
                u32 qx0  = bool_post17_chk1_29(g_p1_o, csx0, px0, cw17);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    dfs_v3_21(mx0, xx0, cw17, w18);
                }
            }
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_26(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_19(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_26(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_27(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_27(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_25(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_20(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_25(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_18(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_23(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_24(g_p1_o, cs);
    u32 cw18 = bool_snap0_24(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_24(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_24(g_p1_o, cm, cx, w17, cw18);
                u32 px0  = bool_pre18_chk_25(g_p1_o, csx0, cw18);
                u32 qx0  = bool_post17_chk1_25(g_p1_o, csx0, px0, w17);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                        g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                        if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                        u32 csx1 = bool_slice1_carry_25(g_p1_o, mx0, xx0, w17, cw18);
                        u32 px1  = bool_pre18_chk_26(g_p1_o, csx1, cw18);
                        u32 qx1  = bool_post17_chk1_26(g_p1_o, csx1, px1, w17);
                        if ((qx1 >> 8u) & 1u) {
                            u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                            u32 xx1 = bool_pack_cx(px1, qx1);
                            dfs_v3_19(mx1, xx1, w17, cw18);
                        }
                    }
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_24(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_17(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_21(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_22(g_p1_o, cs);
    u32 cw18 = bool_snap0_23(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_22(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_22(g_p1_o, cm, cx, w17, cw18);
                u32 px0  = bool_pre18_chk_23(g_p1_o, csx0, cw18);
                u32 qx0  = bool_post17_chk1_23(g_p1_o, csx0, px0, w17);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    dfs_v3_18(mx0, xx0, w17, cw18);
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_23(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_16(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_20(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_21(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_21(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_22(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_17(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_22(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_15(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_17(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_18(g_p1_o, cs);
    u32 cw18 = bool_snap0_21(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_18(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_18(g_p1_o, cm, cx, w17, cw18);
                u32 px0  = bool_pre18_chk_19(g_p1_o, csx0, cw18);
                u32 qx0  = bool_post17_chk1_19(g_p1_o, csx0, px0, w17);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                        g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                        if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                        u32 csx1 = bool_slice1_carry_19(g_p1_o, mx0, xx0, w17, cw18);
                        u32 px1  = bool_pre18_chk_20(g_p1_o, csx1, cw18);
                        u32 qx1  = bool_post17_chk1_20(g_p1_o, csx1, px1, w17);
                        if ((qx1 >> 8u) & 1u) {
                            u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                            u32 xx1 = bool_pack_cx(px1, qx1);
                            dfs_v3_16(mx1, xx1, w17, cw18);
                        }
                    }
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_21(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_14(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_16(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_17(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_17(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_20(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_15(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_20(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_13(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_15(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_16(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_16(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_19(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_14(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_19(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_12(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_12(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_13(g_p1_o, cs);
    u32 cw18 = bool_snap0_18(w18);
    u32 cw17_0 = bool_snap0_17(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_13(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                    g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                    if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                    u32 csx0 = bool_slice1_carry_13(g_p1_o, cm, cx, cw17, cw18);
                    u32 px0  = bool_pre18_chk_14(g_p1_o, csx0, cw18);
                    u32 qx0  = bool_post17_chk1_14(g_p1_o, csx0, px0, cw17);
                    if ((qx0 >> 8u) & 1u) {
                        u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                        u32 xx0 = bool_pack_cx(px0, qx0);
                        if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                            g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                            if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                            u32 csx1 = bool_slice1_carry_14(g_p1_o, mx0, xx0, cw17, cw18);
                            u32 px1  = bool_pre18_chk_15(g_p1_o, csx1, cw18);
                            u32 qx1  = bool_post17_chk1_15(g_p1_o, csx1, px1, cw17);
                            if ((qx1 >> 8u) & 1u) {
                                u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                                u32 xx1 = bool_pack_cx(px1, qx1);
                                dfs_v3_13(mx1, xx1, cw17, cw18);
                            }
                        }
                    }
                }
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_17(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_18(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_11(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_11(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_12(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_12(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_16(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_12(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_16(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_10(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_10(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_11(g_p1_o, cs);
    u32 cw18 = bool_snap0_15(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_11(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_11(cm, cx, w17, cw18);
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_15(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_9(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_9(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_10(g_p1_o, cs);
    u32 cw18 = bool_snap0_14(w18);
    u32 cw17_0 = bool_snap0_13(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_10(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_10(cm, cx, cw17, cw18);
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_13(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_14(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_8(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_8(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_9(g_p1_o, cs);
    u32 cw18 = bool_snap0_12(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_9(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_9(cm, cx, w17, cw18);
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_12(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_7(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_7(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_8(g_p1_o, cs);
    u32 cw18 = bool_snap0_11(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_8(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_8(cm, cx, w17, cw18);
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_11(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_6(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_6(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_7(g_p1_o, cs);
    u32 cw18 = bool_snap0_10(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_7(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_7(cm, cx, w17, cw18);
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_10(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_5(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_5(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_6(g_p1_o, cs);
    u32 cw18 = bool_snap0_9(w18);
    u32 cw17_0 = bool_snap0_8(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_6(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_6(cm, cx, cw17, cw18);
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_8(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_9(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_4(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p18_hi >> 13u) & 1u) return;
    g_p1_p18_lo = bool_lfsr4(g_p1_p18_lo);
    if (bool_eq4_1(g_p1_p18_lo)) inc_p1_p18_hi();
    u32 cs = bool_slice1_carry_4(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_5(g_p1_o, cs);
    u32 cw18 = bool_snap0_7(w18);
    u32 br = 0u;
    do {
        u32 q0 = bool_post17_chk1_5(g_p1_o, cs, pd, w17);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_5(cm, cx, w17, cw18);
        }
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_7(cw18);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_3(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_2(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_3(g_p1_o, cs);
    u32 cw18 = bool_snap0_6(w18);
    u32 cw17_0 = bool_snap0_5(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_3(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                    g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                    if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                    u32 csx0 = bool_slice1_carry_3(g_p1_o, cm, cx, cw17, cw18);
                    u32 px0  = bool_pre18_chk_4(g_p1_o, csx0, cw18);
                    u32 qx0  = bool_post17_chk1_4(g_p1_o, csx0, px0, cw17);
                    if ((qx0 >> 8u) & 1u) {
                        u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                        u32 xx0 = bool_pack_cx(px0, qx0);
                        dfs_v3_4(mx0, xx0, cw17, cw18);
                    }
                }
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_5(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_6(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_2(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_p17_hi >> 13u) & 1u) return;
    g_p1_p17_lo = bool_lfsr4(g_p1_p17_lo);
    if (bool_eq4_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 cs = bool_slice1_carry_1(g_p1_o, cm_in, cx_in, w17, w18);
    u32 p0 = bool_pre18_chk_2(g_p1_o, cs, w18);
    u32 qd = bool_post17_chk_dual_pack_2(g_p1_o, cs, p0);
    u32 cw17 = bool_snap0_4(w17);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_3(cm, cx, cw17, w18);
        }
        qd = bool_adv_q(qd);
        cw17 = bool_tog_4(cw17);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_1(u32 cm_in, u32 cx_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_0(g_p1_o, cm_in, cx_in, w17, w18);
    u32 pd = bool_pre18_chk_dual_1(g_p1_o, cs);
    u32 cw18 = bool_snap0_3(w18);
    u32 cw17_0 = bool_snap0_2(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_1(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_2(cm, cx, cw17, cw18);
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_2(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_3(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_0(u32 cs_in, u32 w17, u32 w18) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = cs_in;
    u32 pd = bool_pre18_chk_dual_0(g_p1_o, cs);
    u32 cw18 = bool_snap0_1(w18);
    u32 cw17_0 = bool_snap0_0(w17);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post17_chk_dual_pack_0(g_p1_o, cs, pd);
        u32 cw17 = cw17_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_1(cm, cx, cw17, cw18);
            }
            qd = bool_adv_q(qd);
            cw17 = bool_tog_0(cw17);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw18 = bool_tog_1(cw18);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A20   = RING_CA + R44_W20_REF, E20 = RING_CE + R44_W20_REF;
    const u32 KW20L = SHA256_K_20 + R44_W20_REF, KW20R = SHA256_K_20 + (R44_W20_REF + B31_DK);
    const u32 KW19L = SHA256_K_19 + R44_W19_L,   KW19R = SHA256_K_19 + (R44_W19_L + R44_DW19);
    const u32 K18R  = SHA256_K_18 + R44_DW18;
    const u32 K17R  = SHA256_K_17 + R44_DW17;
    const u32 DW8P16 = R44_DW8 + R44_DW16;
    const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
    const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);

    g_p1_n_f16 = 0u; g_p1_found_core = 0u;
    u64 n_q_hi_win = 0ULL, n_p17_hi_win = 0ULL, n_p18_hi_win = 0ULL, n_ex1_hi_win = 0ULL, n_eq17_win = 0ULL;
    g_win_n_eq14 = 0u; g_win_n_r13 = 0u; g_win_n_r12 = 0u; g_win_n_r11 = 0u; g_win_n_r10 = 0u; g_win_n_f9 = 0u;

    for (u32 sup = 0u; sup < P1_WIN_SUPER  && g_p1_n_f16 < P1_CAP_F16 && g_p1_found_core == 0u; sup++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && g_p1_n_f16 < P1_CAP_F16 && g_p1_found_core == 0u; blk++) {
        if (n_q_hi_win >= P1_WIN_CAP_Q_HI || n_p17_hi_win >= P1_WIN_CAP_P17_HI ||
            n_p18_hi_win >= P1_WIN_CAP_P18_HI || n_ex1_hi_win >= P1_WIN_CAP_EX1_HI ||
            n_eq17_win >= P1_WIN_CAP_EQ17) return 0u;

        /* Draw 1 counted 256-bit SHA-256 CTR block -> hoists u0..u3, u5 across B = 1,024 outers! */
        u256_t rv = sha256_ctr_rng_256();
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4_base = (u32)(rv.w2),  u5 = (u32)(rv.w2 >> 32u);

        u32 A19 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
        u32 d_base = u1 & ~CORE_M_A19, AL18 = d_base | CORE_A1_19, AR18 = d_base | CORE_A2_19;
        u32 g_base = u2 & ~(CORE_M_E20 | CG25_MASK_U2);
        u32 EL19 = g_base | (CORE_E1_20 | CG25_VAL_U2), ER19 = g_base | (CORE_E2_20 | CG25_VAL_U2);
        u32 h_base = u3 & ~CORE_M_E19, EL18 = h_base | CORE_E1_19, ER18 = h_base;
        u32 AL17 = u5, AR17 = AL17 ^ B31_DK;

        u32 a20s = A20 - S0(A19);
        u32 xL18_17 = AL18 ^ AL17, xR18_17 = AR18 ^ AR17;
        u32 T1_20_L = a20s - (((A19 ^ AL18) & xL18_17) ^ AL18);
        u32 T1_20_R = a20s - (((A19 ^ AR18) & xR18_17) ^ AR18);
        u32 AL16 = E20 - T1_20_L, AR16 = E20 - T1_20_R;
        u32 s1e19L = S1(EL19), s1e19R = s1e19L ^ S1_ME20;
        u32 cEL16_b = T1_20_L - s1e19L - (EL19 & EL18) - KW20L;
        u32 cER16_b = T1_20_R - s1e19R - (ER19 & ER18) - KW20R;
        u32 ne19L = ~EL19, ne19R = ~ER19;
        u32 xL17_16 = AL17 ^ AL16, xR17_16 = AR17 ^ AR16;
        u32 s0a18L = S0(AL18), s0a18R = s0a18L ^ S0_MA19;
        u32 T1_19_L = A19 - (s0a18L + ((xL18_17 & xL17_16) ^ AL17));
        u32 T1_19_R = A19 - (s0a18R + ((xR18_17 & xR17_16) ^ AR17));
        u32 AL15 = EL19 - T1_19_L, AR15 = ER19 - T1_19_R;
        u32 s1e18L = S1(EL18), s1e18R = s1e18L ^ S1_ME19;
        u32 cEL15_b = T1_19_L - s1e18L - KW19L;
        u32 cER15_b = T1_19_R - s1e18R - KW19R;
        u32 ne18L = ~EL18, ne18R = ~ER18;
        u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
        u32 s0a17L = S0(AL17), s0a17R = s0a17L ^ S0_DK;
        u32 T1_18_L = AL18 - (s0a17L + ((xL17_16 & xL16_15) ^ AL16));
        u32 T1_18_R = AR18 - (s0a17R + ((xR17_16 & xR16_15) ^ AR16));
        u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
        u32 cEL14_b = T1_18_L - SHA256_K_18, cER14_b = T1_18_R - K18R;
        u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
        u32 T1_17_L = AL17 - (S0(AL16) + ((xL16_15 & xL15_14) ^ AL15));
        u32 T1_17_R = AR17 - (S0(AR16) + ((xR16_15 & xR15_14) ^ AR15));
        u32 cEL13_kL = T1_17_L - SHA256_K_17, cEL13_kR = T1_17_R - K17R;
        u32 cT1_16_mL = AL16 - S0(AL15) - (AL15 & AL14);
        u32 cT1_16_mR = AR16 - S0(AR15) - (AR15 & AR14);
        u32 mx15_14_L = AL15 ^ AL14, mx15_14_R = AR15 ^ AR14;
        u32 cT1_15_bL = AL15 - S0(AL14), cT1_15_bR = AR15 - S0(AR14);

        g_blk_AL14 = AL14; g_blk_AR14 = AR14;
        g_blk_EL18 = EL18; g_blk_ER18 = ER18; g_blk_ne18L = ne18L; g_blk_ne18R = ne18R;
        g_blk_T1_17_L = T1_17_L; g_blk_T1_17_R = T1_17_R;
        g_blk_cEL16_b = cEL16_b; g_blk_cER16_b = cER16_b; g_blk_ne19L = ne19L; g_blk_ne19R = ne19R;
        g_blk_cT1_16_mL = cT1_16_mL; g_blk_cT1_16_mR = cT1_16_mR;
        g_blk_mx15_14_L = mx15_14_L; g_blk_mx15_14_R = mx15_14_R;
        g_blk_cT1_15_bL = cT1_15_bL; g_blk_cT1_15_bR = cT1_15_bR;

        u32 u4_fixed = (u4_base & ~0x3FFFFC00u) | CG25_MASK_U4;
        u32 u4_w     = u4_base & 0x3FFFFC00u;

        g_p1_q_lo = 1u; g_p1_p17_lo = 1u; g_p1_p18_lo = 1u; g_p1_ex1_lo = 1u;
        g_p1_q_hi = 0u; g_p1_p17_hi = 0u; g_p1_p18_hi = 0u; g_p1_ex1_hi = 0u; g_p1_blk_eq17 = 0u; g_p1_blk_eq14 = 0u;

        for (u32 tr = 0u; tr < P1_BLK_OUTERS && g_p1_n_f16 < P1_CAP_F16 && g_p1_found_core == 0u; tr++) {
            u32 ER17 = u4_fixed | u4_w;
            u4_w = (u4_w + 0x278DDC00u) & 0x3FFFFC00u;
            u32 EL17 = ER17 + CORE_DE18;

            u32 EL16 = cEL16_b - (ne19L & EL17), ER16 = cER16_b - (ne19R & ER17);
            u32 EL15 = cEL15_b - ((EL18 & EL17) ^ (ne18L & EL16));
            u32 ER15 = cER15_b - ((ER18 & ER17) ^ (ne18R & ER16));
            u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
            u32 T1_16_L = cT1_16_mL - (mx15_14_L & AL13);
            u32 T1_16_R = cT1_16_mR - (mx15_14_R & AR13);
            u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
            u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
            u32 T1_15_L = cT1_15_bL - (((AL14 ^ AL13) & xL13_12) ^ AL13);
            u32 T1_15_R = cT1_15_bR - (((AR14 ^ AR13) & xR13_12) ^ AR13);
            u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
            u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
            u32 T1_14_L = AL14 - (bool_S0_64(AL13) + ((xL13_12 & xL12_11) ^ AL12));
            u32 T1_14_R = AR14 - (bool_S0_64(AR13) + ((xR13_12 & xR12_11) ^ AR12));
            u32 cEL14 = cEL14_b - bool_S1_64(EL17) - CH(EL17, EL16, EL15);
            u32 cER14 = cER14_b - bool_S1_64(ER17) - CH(ER17, ER16, ER15);
            u32 T1_12_Lb = AL12 - bool_S0_64(AL11), T1_12_Rb = AR12 - bool_S0_64(AR11);
            u32 CE12_Lb = T1_16_L - bool_S1_64(EL15) - SHA256_K_16;
            u32 CE12_Rb = T1_16_R - bool_S1_64(ER15) - SHA256_K_16;

            g_p1_ER17_cur = ER17;
            g_p1_o.cEL14 = cEL14; g_p1_o.cER14 = cER14;
            g_p1_o.cAL10 = cEL14 - T1_14_L; g_p1_o.cAR10 = cER14 - T1_14_R;
            g_p1_o.EL13_cL = cEL13_kL - bool_S1_64(EL16) - (EL16 & EL15);
            g_p1_o.EL13_cR = cEL13_kR - bool_S1_64(ER16) - (ER16 & ER15);
            g_p1_o.ne16L = ~EL16; g_p1_o.ne16R = ~ER16;
            g_p1_o.bA9L = bool_S0_64(AL12) + (AL12 & AL11) - AL13;
            g_p1_o.bA9R = bool_S0_64(AR12) + (AR12 & AR11) - AR13;
            g_p1_o.a1211xL = xL12_11; g_p1_o.a1211xR = xR12_11;
            g_p1_o.AL11 = AL11; g_p1_o.AR11 = AR11;
            g_p1_o.EL15 = EL15; g_p1_o.ER15 = ER15;
            g_p1_o.rhs17 = DW8P16 - (CE12_Rb - CE12_Lb) + (T1_12_Rb - T1_12_Lb);

            dfs_v3_0(P1_CS_INIT_V3, 0x435c9680u, 0x956a1434u);
            if (g_p1_found_core != 0u) return 1u;
        }
        n_q_hi_win += (u64)g_p1_q_hi; n_p17_hi_win += (u64)g_p1_p17_hi;
        n_p18_hi_win += (u64)g_p1_p18_hi; n_ex1_hi_win += (u64)g_p1_ex1_hi;
        n_eq17_win += (u64)g_p1_blk_eq17;
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

LOCAL_NOINLINE u32 confirm_candidate_r44(blk16_t b0, state8_t cv1) {
    if (g_ncores == 0u) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R44_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, (kval)); \
    } while (0)
    R44_BACK_STEP(0, SHA256_K_0, g_c_A0);
    R44_BACK_STEP(1, SHA256_K_1, g_c_A1);
    R44_BACK_STEP(2, SHA256_K_2, g_c_A2);
    R44_BACK_STEP(3, SHA256_K_3, g_c_A3);
    R44_BACK_STEP(4, SHA256_K_4, g_c_A4);
    R44_BACK_STEP(5, SHA256_K_5, g_c_A5);
    R44_BACK_STEP(6, SHA256_K_6, g_c_A6);
    R44_BACK_STEP(7, SHA256_K_7, g_c_A7);
#undef R44_BACK_STEP

    /* FIXED W[8] & core W[9..15] (ZERO online F_8 or F_9 cost!) */
    ml.w[8]  = R44_W8_WIT; mr.w[8]  = R44_W8_WIT + R44_DW8;
    ml.w[9]  = g_c_WL_9;   mr.w[9]  = ml.w[9]  + g_c_DW9;
    ml.w[10] = g_c_WL_10;  mr.w[10] = ml.w[10] + g_c_DW10;
    ml.w[11] = g_c_WL_11;  mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;  mr.w[12] = ml.w[12] + g_c_DW12;
    ml.w[13] = g_c_WL_13;  mr.w[13] = ml.w[13] + R44_DW13;
    ml.w[14] = g_c_WL_14;  mr.w[14] = ml.w[14] + R44_DW14;
    ml.w[15] = g_c_WL_15;  mr.w[15] = ml.w[15] + R44_DW15;

    /* Per-core W[16..18] == core + Pinned W[19] == R44_W19_L + fixed 1q-SG(W[20]) check (142.460841 b exact!) */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    /* 25b-CG Floating-W[19] (64 disjoint-support k6 words) + exact dynamic 1q-SG(ca_v, ce_v) */
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    u32 dw19_k = w19 ^ R44_W19_L;
    if ((dw19_k & ~R44_K6_SUP) != 0u) return 0u;
    if ((((dw19_k >> 4u) ^ (dw19_k >> 23u)) & 1u) != 0u) return 0u;
    if ((((dw19_k >> 2u) ^ (dw19_k >> 21u)) & 1u) != 0u) return 0u;
    if ((((dw19_k >> 2u) ^ (dw19_k >> 30u)) & 1u) != 0u) return 0u;
    u32 t1_19v = g_c_L19_7 + S1(g_c_L19_4) + CH(g_c_L19_4, g_c_L19_5, g_c_L19_6) + SHA256_K_19 + w19;
    u32 a19_v  = t1_19v + S0(g_c_L19_0) + MAJ(g_c_L19_0, g_c_L19_1, g_c_L19_2);
    u32 e19_v  = g_c_L19_3 + t1_19v;
    u32 t1_20v = g_c_L19_6 + S1(e19_v) + CH(e19_v, g_c_L19_4, g_c_L19_5) + SHA256_K_20;
    u32 ca_v   = t1_20v + S0(a19_v) + MAJ(a19_v, g_c_L19_0, g_c_L19_1);
    u32 ce_v   = g_c_L19_2 + t1_20v;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (ds0_add(w20, B31_DK) != (0u - R44_DW19) || ds1_add(w20, B31_DK) != (0u - R44_DW15)) return 0u;
    if (((ca_v + w20) & CORE_XA) != RING_APM || ((ce_v + w20) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R44_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress44_reg(cv1, ml);
    state8_t hr = compress44_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r44_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r44_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r44_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r44_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r44_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_r44(void) {
    /* Load 3 scalar filter constants of the single retained core M_max=1 ONCE per window (ZERO dynamic RAM reads!) */
    u32 a0_0 = g_c_A0, a1s_0 = g_c_A1MS0, w16n_0 = g_c_W16N;
    g_win_n_g1 = 0u;

#define R44_RND_MAJ(w, k) do { \
        u32 _t1 = h + S1(e) + CH(e, f, g) + (k) + (w); \
        u32 _xn = a ^ b; \
        u32 _t2 = S0(a) + ((_xn & xab) ^ b); \
        xab = _xn; \
        h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; \
    } while (0)

    for (u32 so = 0u; so < R44_SUB_OUT; so++) {
    for (u32 si = 0u; si < R44_SUB_IN;  si++) {
        u256_t r0 = sha256_ctr_rng_256();
        u256_t r1 = sha256_ctr_rng_256();
        blk16_t b0;
        b0.w[0]  = (u32)(r0.w0);       b0.w[1]  = (u32)(r0.w0 >> 32u);
        b0.w[2]  = (u32)(r0.w1);       b0.w[3]  = (u32)(r0.w1 >> 32u);
        b0.w[4]  = (u32)(r0.w2);       b0.w[5]  = (u32)(r0.w2 >> 32u);
        b0.w[6]  = (u32)(r0.w3);       b0.w[7]  = (u32)(r0.w3 >> 32u);
        b0.w[8]  = (u32)(r1.w0);       b0.w[9]  = (u32)(r1.w0 >> 32u);
        b0.w[10] = (u32)(r1.w1);       b0.w[11] = (u32)(r1.w1 >> 32u);
        b0.w[12] = (u32)(r1.w2);       b0.w[13] = (u32)(r1.w2 >> 32u);
        b0.w[14] = (u32)(r1.w3);       u32 w15_base = (u32)(r1.w3 >> 32u); b0.w[15] = w15_base;

        u32 a15 = SHA256_IV_0, b15 = SHA256_IV_1, c15 = SHA256_IV_2, d15 = SHA256_IV_3;
        u32 e15 = SHA256_IV_4, f15 = SHA256_IV_5, g15 = SHA256_IV_6, h15 = SHA256_IV_7;
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K_0);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K_1);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K_2);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K_3);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K_4);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K_5);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6],  SHA256_K_6);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7],  SHA256_K_7);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8],  SHA256_K_8);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9],  SHA256_K_9);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K_10);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K_11);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K_12);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K_13);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K_14);

        u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K_15 + w15_base;
        u32 a16_base   = t1_15_base + S0(a15) + MAJ(a15, b15, c15);
        u32 e16_base   = d15 + t1_15_base;
        u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
        u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
        u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
        u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
        u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
        u32 hw20_k20 = hw20 + SHA256_K_20;
        u32 c21  = b0.w[14] + s0(b0.w[6])  + b0.w[5];
        u32 c22  = s1(hw20) + s0(b0.w[7])  + b0.w[6];
        u32 c23  = hw16     + s0(b0.w[8])  + b0.w[7];
        u32 c24  = s0(b0.w[9])  + b0.w[8];
        u32 c25  = hw18     + s0(b0.w[10]) + b0.w[9];
        u32 c26  = s0(b0.w[11]) + b0.w[10];
        u32 c27  = hw20     + s0(b0.w[12]) + b0.w[11];
        u32 c28  = s0(b0.w[13]) + b0.w[12];
        u32 c29  = s0(b0.w[14]) + b0.w[13];
        u32 s0_w16 = s0(hw16), s0_w18 = s0(hw18), s0_w20 = s0(hw20);
        u32 c_r16 = g15 + SHA256_K_16 + hw16;
        u32 c_r17 = f15 + SHA256_K_17 + c17;
        u32 c_r18 = e15 + SHA256_K_18 + hw18;
        u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;
        u32 n_w16 = 0u;

        for (u32 cvi = 0u; cvi < R44_WIN_DRAWS; cvi++) {
            u32 w15 = w15_base + cvi;
            u32 a = a16_base + cvi, b = a15, c = b15, d = c15;
            u32 e = e16_base + cvi, f = e15, g = f15, h = g15;
            u32 xab = a ^ a15;
            { u32 t1 = c_r16 + S1(e) + (f15 ^ (e & e15_xor_f15));
               u32 t2 = S0(a) + ((xab & a15_xor_b15) ^ a15);
               h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 s1_w15 = s1(w15), w17 = s1_w15 + c17;
            { u32 t1 = c_r17 + s1_w15 + S1(e) + CH(e, f, g);
               u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
               h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            { u32 t1 = c_r18 + S1(e) + CH(e, f, g);
               u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
               h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 w19 = s1(w17) + c19;       R44_RND_MAJ(w19, SHA256_K_19);
            { u32 t1 = h + S1(e) + CH(e, f, g) + hw20_k20;
               u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
               h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 w21 = s1(w19) + c21;       R44_RND_MAJ(w21, SHA256_K_21);
            u32 w22 = w15     + c22;       R44_RND_MAJ(w22, SHA256_K_22);
            u32 w23 = s1(w21) + c23;       R44_RND_MAJ(w23, SHA256_K_23);
            u32 w24 = s1(w22) + w17 + c24; R44_RND_MAJ(w24, SHA256_K_24);
            u32 w25 = s1(w23) + c25;       R44_RND_MAJ(w25, SHA256_K_25);
            u32 w26 = s1(w24) + w19 + c26; R44_RND_MAJ(w26, SHA256_K_26);
            u32 w27 = s1(w25) + c27;       R44_RND_MAJ(w27, SHA256_K_27);
            u32 w28 = s1(w26) + w21 + c28; R44_RND_MAJ(w28, SHA256_K_28);
            u32 w29 = s1(w27) + w22 + c29; R44_RND_MAJ(w29, SHA256_K_29);
            u32 w30 = s1(w28) + w23 + s0(w15) + b0.w[14]; R44_RND_MAJ(w30, SHA256_K_30);
            u32 w31 = s1(w29) + w24 + s0_w16  + w15;      R44_RND_MAJ(w31, SHA256_K_31);
            u32 w32 = s1(w30) + w25 + s0(w17) + hw16;     R44_RND_MAJ(w32, SHA256_K_32);
            u32 w33 = s1(w31) + w26 + s0_w18  + w17;      R44_RND_MAJ(w33, SHA256_K_33);
            u32 w34 = s1(w32) + w27 + s0(w19) + hw18;     R44_RND_MAJ(w34, SHA256_K_34);
            u32 w35 = s1(w33) + w28 + s0_w20  + w19;      R44_RND_MAJ(w35, SHA256_K_35);
            u32 w36 = s1(w34) + w29 + s0(w21) + hw20;     R44_RND_MAJ(w36, SHA256_K_36);
            u32 w37 = s1(w35) + w30 + s0(w22) + w21;      R44_RND_MAJ(w37, SHA256_K_37);
            u32 w38 = s1(w36) + w31 + s0(w23) + w22;      R44_RND_MAJ(w38, SHA256_K_38);
            u32 w39 = s1(w37) + w32 + s0(w24) + w23;      R44_RND_MAJ(w39, SHA256_K_39);
            u32 w40 = s1(w38) + w33 + s0(w25) + w24;      R44_RND_MAJ(w40, SHA256_K_40);
            u32 w41 = s1(w39) + w34 + s0(w26) + w25;      R44_RND_MAJ(w41, SHA256_K_41);
            u32 w42 = s1(w40) + w35 + s0(w27) + w26;      R44_RND_MAJ(w42, SHA256_K_42);
            u32 w43 = s1(w41) + w36 + s0(w28) + w27;      R44_RND_MAJ(w43, SHA256_K_43);

            u32 cv0 = a + SHA256_IV_0, cv1_ = b + SHA256_IV_1, cv2 = c + SHA256_IV_2, cv3 = d + SHA256_IV_3;
            u32 cv4 = e + SHA256_IV_4, cv5  = f + SHA256_IV_5, cv6 = g + SHA256_IV_6, cv7 = h + SHA256_IV_7;

            u32 s0a_mj = S0(cv0) + MAJ(cv0, cv1_, cv2);
            u32 c0_draw = s0a_mj + cv7 + S1(cv4) + CH(cv4, cv5, cv6) + SHA256_K_0;
            u32 e0_draw = cv3 - s0a_mj;
            u32 m01_b = cv0 & cv1_, m01_x = cv0 ^ cv1_;
            u32 e4_xor_e5 = cv4 ^ cv5;
            u32 q1_draw = cv6 + SHA256_K_1;

            /* Register-only 32-bit inline W[16]'==W[16]_core filter for M_max=1 (ZERO dynamic RAM!) */
            u32 e0_c = a0_0 + e0_draw;
            u32 w1_c = a1s_0 - (m01_b ^ (m01_x & a0_0)) - S1(e0_c) - (cv5 ^ (e0_c & e4_xor_e5)) - q1_draw;
            u32 hit_w16 = (u32)(s0(w1_c) == (c0_draw + w16n_0));

            if (hit_w16 && n_w16 < R44_CAP_W16) {
                n_w16++;
                state8_t cv1;
                cv1.w[0] = cv0; cv1.w[1] = cv1_; cv1.w[2] = cv2; cv1.w[3] = cv3;
                cv1.w[4] = cv4; cv1.w[5] = cv5;  cv1.w[6] = cv6; cv1.w[7] = cv7;
                b0.w[15] = w15;
                if (confirm_candidate_r44(b0, cv1)) return 1u;
            }
        }
    }
    }
#undef R44_RND_MAJ
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r44(void) {
    const u64 lim_hi = R44_G_WIN_HI, lim_lo = R44_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r44()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r44_p8_cg25_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
    sha256_ctr_init_coins(coins0, coins1, coins2, coins3, coins4, coins5, coins6, coins7);
    g_ncores    = 0u;
    g_r44_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r44();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`, All 8 Manifest Experiments)

Every numeric Trial-0 observation emitted by all eight manifest experiments under the exact `sha256-r44-prefix-v1` public-seed binding is quoted verbatim below (replication only; none enters any charged bound). For reference against `r44-v8-h8-h10-live-regen`, the participant-run `262,144`-block (`268.4M`-outer) block-level means and SDs (Table 4.1) are: `quad_hi: mean_blk=2388.64, sd_blk=118.69`, `pair17_hi: mean_blk=2627.64, sd_blk=172.92`, `pair18_hi: mean_blk=3762.59, sd_blk=204.70`, `ex1_hi: mean_blk=4905.85, sd_blk=334.31`, `eq17: mean_blk=63.97, sd_blk=44.95`.

- `r44-p8-v1-consistency` (`experiments/verify_r44_p8_v1.py`): `hoist44_ok=1`, `core21_ok=1`, `h11_m1_hit=1`, `complete=1`, `sched7_ok=7`, `br1_8192_ok=1`, `f18_32768_ok=1`, `f16_gray32_ok=1`, `dim_joint=28`, `fixed_w8_w9_ok=1`, `h8_min_exp_e6=1105.6655`, `h11_p1_miss=0.537944`, `all_kat_ok=1`
- `r44-p8-fips-s30-witness` (`experiments/verify_r44_fips_s30_witness.py`): `fips_sched_dw_ok=1`, `s21_core_ok=1`, `s22_r21_det_ok=1`, `s29_only_h_msb=1`, `s30_r29_cancel_eq=1`, `s44_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=6476`, `p2_prefix_hits=1613`, `backsolve_s8_ok=1`, `mask_hit_ok=1`, `complete=1`
- `r44-p8-iv-to-s8-binding` (`experiments/verify_r44_binding_path_v1.py`): `messages=32`, `back_solve_s8_ok=32`, `w8_w9_zero_eq_ok=32`, `filter3_ok=32`, `pin_w16_hit_ok=32`, `tail44_ok=1`, `direct_pin_hits=0`, `self_test_binding_ok=1`, `complete=1`
- `r44-v2-h6-panel` (`experiments/verify_r44_v2_h6_panel.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_288=0.416649`, `p_os99_strat=0.405`, `p_eb99_bg1=0.417565`, `coh_min_p_os99=0.403534`, `anova_F=1.885296`, `tost90_b=0.065233`, `f29_given_44r=0.126718`, `R_mean=13.95441`, `a_g8=0`, `r_g8=0`, `r_nocore=1`, `fail_cnt=0`
- `r44-v2-h1-h2-live` (`experiments/verify_r44_v2_h1_h2_live.py`): `h1_draws=2048`, `h1_par_err=0`, `h1_max_bit_z=2.8284`, `h1_col16=0`, `h1_col24=0`, `h2_w16_lo2=515`, `h2_w19_lo2=516`, `h2_sg_lo2=523`, `h2_joint=41`, `h2_exp_jnt=33.1359`, `h2_jnt_ratio=1.2373`
- `r44-v2-h4-h8-reduced` (`experiments/verify_r44_v2_h4_h8_reduced.py`): `h4_ctx=1024`, `p_sol8=1041`, `q_sol8=995`, `rho8=1.0462`, `p_sol12=891`, `q_sol12=876`, `rho12=1.0171`, `p_sol16=830`, `q_sol16=1002`, `rho16=0.8283`, `h8_lo8_hits=7`
- `r44-v8-h8-h10-live-regen` (`experiments/verify_r44_v8_h8_h10_regen.py`): `n8=16`, `mean_q=43.312`, `mean_p17=73.438`, `mean_p18=78.438`, `mean_ex1=140.625`, `eq17_hits=4`, `trips_h8=0`, `n10=256`, `eq17_lo4=15`, `f16_lo4=1`, `trips_h10=0`, `f16_in_capped=0`, `rch_exact_n=4`, `rch_exact_ok=4`, `rch_miss=0`
- `r44-v8-integrated-kat` (`experiments/verify_r44_v8_kat.py`): `kat_bad=0`, `g_pre18_chk=22`, `g_pre18_dual=28`, `g_post17_chk1=25`, `g_post17_dual=31`, `g_carry=55`, `g_lfsr4=1`, `g_eq4_1=3`, `g_inc14=25`, `g_inc15=27`, `g_s0=64`, `g_s1=64`, `k6_ok=64`, `coins_ctr_ok=1`
