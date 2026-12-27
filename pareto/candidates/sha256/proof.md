# SHA-256 R = 41 v8 (`R4106` `25b-CG` Floating-`W[16]` + `BitSlice-Unified v5C` `SPLIT-CHK-CARRY-XOR` + `M_max = 256 [ab = 8]`) — `116.493915674998` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r41-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_41 = 62927`, `N_41 = 70987`, `target_config_sha256 = 55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 7362070264413143805639124772627737681692` gates, **`time_log2 = 116.493915674998`**, `preprocessing_log2 = 115.494979714926`, `online_log2 = 115.492850849723`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Track Frontier & Historical Context:** Track `sha256-r41-prefix-v1` nominal reference `sha256-r41-nominal-v2` (status `nominal-reference-only`). Historical context vs. prior R41 packages: `-0.190664` bits vs. prior v7e (`116.684580`), `-1.339044` bits vs. prior `117.832960`, `-7.430820` bits vs. prior v4 (`123.924736`), via **`BitSlice-Unified v5C` (`K_f = 1` `SPLIT-CHK-CARRY-XOR`, `carry = 55 g`, `quad = 155 g`, `pair14 = 115 g`, `pair15 = 140 g`, `ex1 = 106 g`)**, `P1_CAP_EQ11 = 8` (pure dependence-free Markov `9.05e-6` @ `EPS_CAP_TOTAL = 8e-5`), 2-block 256-bit non-wrapping FIPS-180-4 CTR RNG, and `M_max = 256 [ab = 8]` Phase 2, keeping identical paid `rho_chain_eff >= 0.87` (`H4 = 108.422021` b/outer; explicit margin: a further **`+0.117 b`** H4 drop beyond `0.87` — `+0.318 b` total above base `108.2210 b` — is needed before `p_os99` reaches `0.39`).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 223683686409960133696916113` (`2^28` outers/win = `262,144` i.i.d. `B = 1,024`-outer blocks, `B_WIN_P1 = 16468572606637` g/win = `61,350.21` g/outer, `B_PRE = 3683751030562650451596274810396736041981` g); `R41_G_MACRO = 4361570107599609273516032` (`K_MACRO = 262144` x `65,536` draws -> `R41_G_WIN = 1143359434286591973396586692608` windows, `B_MACRO_P2_TOT = 843347497141312` g/macro = `49,089.29` g/draw, `B_ONLINE = 3678319233850493354042849962231001513984` g, `target_compressions = 1572864 * 4361570107599609273516032` @ `N_41 = 70987`); `top_level_dispatcher = 4655` g; `top_ctr_key_init = 121072` g (1-call Block-0 key compression). **256-Bit CTR Counter Non-Wrap Proof:** Total worst-case `sha256_ctr_rng_256()` calls across the entire two-phase execution equal `P1_G_WIN * (262144 + 6) + R41_G_MACRO * (2 * 262144) = 60925397260944232995439732408166 = 2^105.59 << 2^256` (`150.41` bits below the `2^256` counter period; zero counter wrap anywhere in Phase 1 or Phase 2).
- **Exhibited C99 Binary & Memory Envelope:** `r41_b31_routeB_twophase_v8.c` (`271,000` B, SHA-256 `718376e7c82b08c333875e891c3ae20905b9188dd2b5ce1d9af8a04406466b6f`), compiled under `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, `nm -u` EMPTY (`0` external symbols; 100% counted 64R `sha256_ctr_rng_256()` ONLY); unified peak **`932,699 B <= 1,048,576 B`** (`115,877 B` spare; `.text = 363,115 B`, `.bss = 563,696 B`, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `4,832 B`, regs `1,024 B`, fully audited in Table 4.0).
- **Probability Space (Fresh Algorithmic Coins Input + 2-Block Non-Wrapping 256-Bit CTR):** For the fixed selected target `sha256-r41-prefix-v1` (`target_config_sha256 = 55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`), the exhibited attack entry point `r41_b31_routeB_twophase_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` receives 256 fresh independent uniform random bits as explicit input arguments (`coins0..coins7`). The claimed success probability (`>= 0.39`) is defined over the uniform choice of this fresh 256-bit `coins` input (the track's probability space). At startup, `sha256_ctr_init_coins(coins0..coins7)` compresses the 64-byte keyed Block 0 `M0 = (coins0..coins7, 0x52343158u, 0..0)` once into `g_rng_iv_0..7` (billed via `top_ctr_init_*`) and zeroes the 256-bit counter `g_rng_ctr_0..3`. Every pseudorandom word in Phase 1 and Phase 2 is produced by `sha256_ctr_rng_256()` compressing Block 1 `M1 = (ctr_256, 0x80000000u, 0..0, 768u)` from `g_rng_iv_0..7` — exact standard 2-block FIPS-180-4 `SHA-256(M0 || ctr_256)` with period `2^256 >> 2^105.59` (zero counter wrap). Treating the keyed `SHA-256(M0 || ctr_256)` stream as independent uniform for the Phase-1 and Phase-2 events used is a declared heuristic (`H1-b0-uniform-cv1`); the deterministic organizer-seeded in-sandbox experiments (`hashsmash-public-seed-v1`, driving the keyed CTR coins expansion with the public trial seed passed as `coins`) serve strictly as reproducibility and reduced-scale diagnostic evidence and do not supply algorithmic randomness.
- **Fresh-Coin Success Probability vs. 99% Panel Confidence (Monotone Truncation, Stochastic Dominance & Le Cam TV Bound):** Conditional on declared H1–H12 over the uniform choice of fresh input `coins0..coins7`, each Phase-1 window draws `262,144` independent `B = 1,024`-outer blocks (`2^28` outers) with marginal per-outer core density `p_outer >= 2^-108.422021`; `phase1_run_window()` returns `1u` immediately upon storing 1 core (at most 1 core per window/outer), with nonempty-window probability `p_win = 1 - (1 - p_outer)^(2^28) >= 2^28 * p_outer * (1 - 2^27 * p_outer)`. Across `P1_G_WIN = 223683686409960133696916113` independent Phase-1 windows under H1/H4, the total produced core count is `N ~ Bin(P1_G_WIN, p_win)` with mean `lam_true = P1_G_WIN * p_win >= lam_LCB = 138.1000`. Phase 1 retains `K = min(N, 256)` i.i.d. cores, and Phase-2 success probability `f(k) = Pr(Phase 2 succeeds | K = k)` is strictly non-decreasing in `k` (`0 <= f(0) <= f(1) <= ... <= f(256)`). Because `N_true ~ Bin(P1_G_WIN, p_win)` stochastically dominates `N_LCB ~ Bin(P1_G_WIN, lam_LCB / P1_G_WIN)` whenever `lam_true >= lam_LCB`, the monotone truncated expectation satisfies `E[f(min(N_true, 256))] >= E[f(min(N_LCB, 256))] >= E[f(min(N_Pois(lam_LCB), 256))] - d_TV`, where Le Cam's inequality at the fixed lower bound `lam_LCB` gives `d_TV <= lam_LCB^2 / P1_G_WIN = 8.526e-23` (summed into `EPS_CAP_TOTAL`, with `0.00e+00` additional bank-cap loss and zero upper-tail inversion). After deducting `EPS_CAP_TOTAL = 8e-5` (block-level worst-case cap-loss budget `3.561e-05 << 8e-5`; `2x` stress `7.122e-05 < 8e-5`), the 99.0% LCBs over the archival 288-core unmodified 41R FIPS-180-4 `25b-CG` panel (`R_mean = 13.936213`, `F_26|41R = 18389/148227 = 0.124060`) are: `p_os99 = 0.414970`, `p_eb99 = 0.425306` (`B_z = 0.02` > `z_max = 0.006116`), and single-cohort 96-core LCBs `[0.405014, 0.421836, 0.442927]` (every bound `> 0.402 >> 0.39`).

## 2. Exact Direct Gate Components & `BitSlice-Unified v5C` + `M_max = 256` 2-Input Boolean Circuit Derivations
Every `direct_gate_components` ID in `gate-ledger.json` is listed verbatim below with its complete per-operation 2-input Boolean gate breakdown (`AND`/`XOR`/`OR` = 1 g; `NOT` / constant wire tap / constant bit-shift = 0 g) and exact `3*(dc + wb) + frame` derivation:

- `p1_ctrl_wb_frame_direct` = `223683686409960133696916113` * `2959202371899` = `3 * 336417924592 (dc) + 3 * 582386403168 (wb) + 202789388619 (frames)` g/win (`K_f = 1 -> 3 g/call` on all 22 acyclic `dfs_v3_0..21` + `eq14_leaf_v8`; `W_a = 0, W_r = 0` on 1/15 `inc_p1_*_hi`; explicit `D0_surv_slot_mux` billing for all `CAP_F13 = 6` slots).
- `p1_bool_v5_outer_sig` = `223683686409960133696916113` * `206158430208` = `268435456 * (6 * 64 [bool_S0_64] + 6 * 64 [bool_S1_64]) = 268435456 * 768` g/win.
- `p1_bool_v5_quad` = `223683686409960133696916113` * `1514232648880` = `9769242896 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 2 * 3 [snap0] + 28 [pre15_dual] + 2 * 31 [post14_dual]) = 9769242896 * 155` g/win.
- `p1_bool_v5_pair14` = `223683686409960133696916113` * `1234000933040` = `10730442896 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 22 [pre15_chk] + 31 [post14_dual]) = 10730442896 * 115` g/win.
- `p1_bool_v5_pair15` = `223683686409960133696916113` * `2145471005440` = `15324792896 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 28 [pre15_dual] + 2 * 25 [post14_chk1]) = 15324792896 * 140` g/win.
- `p1_bool_v5_ex1` = `223683686409960133696916113` * `2125768072256` = `20054415776 * (55 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 22 [pre15_chk] + 25 [post14_chk1]) = 20054415776 * 106` g/win.
- `p1_bool_v5_inc_hi` = `223683686409960133696916113` * `95780456768` = `(651038192+715118192+1021408192) * 25 [bool_inc14] + 1336716384 * 27 [bool_inc15]` g/win.
- `p1_bool_v5_leaf_sig` = `223683686409960133696916113` * `9595928576` = `18742048 * (4 * 64 [bool_S0_64] + 4 * 64 [bool_S1_64]) = 18742048 * 512` g/win.
- `p2_ctrl_wb_frame_direct` = `4361570107599609273516032` * `3501542397810` = `3 * 51892722694 (dc) + 3 * 1112719720736 (wb) + 7705067520 (frames)` g/macro.
- `p2_bool_a3_sweep` = `4361570107599609273516032` * `261683767410688` = `17179869184 * (4 * 108 [u16] + 20 * 54 [s1_54] + 7 * 61 [s0_61] + 24 * 64 [S0_64] + 24 * 64 [S1_64] + 1184 [20x K41 const adders] + 845 [r40_a40_lo16] + 16 * 511 [chk16_16b] + 16 [or16_gate]) = 17179869184 * 15232` g/macro.
- `top_level_dispatcher` = `4655` gates — exact gate-by-gate lowering of every statement in `r41_b31_routeB_twophase_v8_attack()` and one-time outer boundary init/exit (Table 2.2 below).

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering (`BitSlice-Unified v5B` + `M_max = 256` Phase 2, Verified 1,000/1,000 Bit-Exact in `kat_r41_v8_prod.c` & Live Python KAT)
| Circuit ID / Primitive | Sub-Operation (from Exhibited C99 Body) | Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT` = 0 g) | Gates |
|---|---|---|---:|
| `bool_pre15_chk_b` (`p1_bool_v5_pair14`, `p1_bool_v5_ex1`) | Sum-only single `u15` half-tree + exports `x0..x5` at `[24..29]` | `8*XOR + 2*AND + 4*XOR + 2*AND + 6*(AND/XOR)` | **`22`** |
| `bool_pre15_chk_dual_b` (`p1_bool_v5_quad`, `p1_bool_v5_pair15`) | Sum-only BOTH `u15=0/1` half-trees + exports `x0..x5` at `[24..29]` | `4*XOR + 4*(ae) + 6*XOR(eb) + 4*(xa) + 10*(mR/mL/cR/cL)` | **`28`** |
| `bool_post14_chk1_b` (`p1_bool_v5_pair15`, `p1_bool_v5_ex1`) | Sum-only single `u14` + `bok` + exports `x6..x11` at `[24..29]` | `12*XOR + 8*(maj/ch) + 5*(s1_/bok)` | **`25`** |
| `bool_post14_chk_dual_pack_b` (`p1_bool_v5_quad`, `p1_bool_v5_pair14`) | Sum-only BOTH `u14=0/1` + `bok0/1` + exports `x6..x11` at `[24..29]` | `10*XOR + 8*(maj/ch) + 5*(s1_/bok0) + 4*(bok1) + 4*(q1)` | **`31`** |
| `bool_slice1_carry_b` (`p1_bool_v5_*`) | Lazy 15-bit carry update on surviving child reusing 12 `cx` XORs + `c in {0..4} => c2 & h1 == 0` (`u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2`) | `8*BOR3(24) + 4*ADD3(12) + 19*(c0,c1,c2 carry-save)` | **`55`** |
| `bool_snap0_0..27` (`p1_bool_v5_*`) | Grounds pivot bit (`<=3` upper XORs, `0 wb`) | `<= 3` 2-input `XOR` gates | **`3`** |
| `bool_tog_0..27` / `bool_pack_mid/cx` / `shr12_keep_x` / `adv_q` | Constant NOT / disjoint wire routing / const bit-shift | `0` 2-input gates | **`0`** |
| `bool_lfsr4` (`p1_bool_v5_*`) | 4-bit maximal LFSR `x^4 + x^3 + 1` (period 15) | `1 XOR` gate (`((x<<1)&0xE) \| (((x>>3)^(x>>2))&1)`) | **`1`** |
| `bool_eq4_1` (`p1_bool_v5_*`) | Exact 4-bit `x == 1u` check | `2 OR + 1 AND` (`NOT` = 0 g) | **`3`** |
| `bool_inc14` / `bool_inc15` (`p1_bool_v5_inc_hi`) | 14-bit (`25 g`) / 15-bit (`27 g`) half-adder ripple | `2*14 - 3 = 25` / `2*15 - 3 = 27` | **`25 / 27`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_v5_outer_sig/leaf_sig`, `p2_bool_a3_sweep`) | `Sigma0`/`Sigma1` pure wire-rotation 64-XOR | `32 * 2 = 64` XOR gates | **`64 / 64`** |
| `bool_add_u32_u16` (`p2_bool_a3_sweep`) | `u32 + (u16 << 0)` half/full-adder chain | `15*FA(75) + 16*HA(32) + XOR(1)` | **`108`** |
| `bool_s1_54` / `bool_s0_61` (`p2_bool_a3_sweep`) | `s1` (`20x`, `54 g`) / `s0` (`7x`, `61 g`) | `22*2+10 = 54` / `29*2+3 = 61` XOR gates | **`54 / 61`** |
| `bool_add_const32_k` (`p2_bool_a3_sweep`, 20x) | Compile-time constant adders `x + K41[r]` | `sum(2*(31-ctz(K))-1)` across 20 fixed `K41[r]` | **`1184`** |
| `bool_r40_a40_lo16` (`p2_bool_a3_sweep`) | 16-bit Round-40 `a40_lo16` | `4*32 + 2*48 + 29 + 8*74 = 845` exact | **`845`** |
| `bool_chk16_16b` (`p2_bool_a3_sweep`, 16x) | 16-core 16-bit equality OR-tree | `16 * (16 XOR + 15 AND) + 15 OR = 511` exact | **`511`** |
| `bool_or16_gate` (`p2_bool_a3_sweep`) | `open_bit`-gated 16-way OR combine (`16*511 + 16 = 8,192`) | `15 OR + 1 AND = 16` exact | **`16`** |

### Table 2.2: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`4,655` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3` / Stock Caps) | Gates |
|---|---|---:|
| `r41_b31_routeB_twophase_v8_attack(): sha256_ctr_init_coins(coins0..7)` | `K_f=1, W_a=256, W_r=0` call-frame (`3`) + `dc=0` (`0`) + `wb=512` (`1536`) (stock ops in Table 2.2B) | `1539` |
| `r41_b31_routeB_twophase_v8_attack(): g_ncores = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r41_b31_routeB_twophase_v8_attack(): g_r41_found = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r41_b31_routeB_twophase_v8_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call-frame (`3*1*32 + 3*1`) | `99` |
| `r41_b31_routeB_twophase_v8_attack(): if (!ret_p1) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r41_b31_routeB_twophase_v8_attack(): return phase2_online_r41()` | `K_f=1, W_r=32` frame (`99`) + `dc=1 (3) + wb=32 (96)` | `198` |
| `phase1_collect_routeB_cores(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores > 0u) ? 1u : 0u` | `int32_ucompare (125) + int32_select (96) + wb=32 (96) + dc=1 (3)` | `320` |
| `phase2_online_r41(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase2_online_r41(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase2_online_r41(): return 0u` | `dc=1 (3) + wb=32 (96)` | `99` |
| **Total `top_level_dispatcher`** | `1539+96+96+99+162+198+384+639+320+384+639+99 = 4655` | **`4655`** |

### Table 2.2B: One-Time `sha256_ctr_init_coins` Key-Block Compression Stock Caps (`count = 1`, Total `121,072` Gates)
| Ledger Category | Count | Unit Cap (g) | Gates |
|---|---:|---:|---:|
| `top_ctr_init_int32_add` | `600` | `154` | `92400` |
| `top_ctr_init_int32_and` | `256` | `32` | `8192` |
| `top_ctr_init_int32_or` | `128` | `32` | `4096` |
| `top_ctr_init_int32_xor` | `512` | `32` | `16384` |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58 `N+1`)
### Table 3.1: Phase-1 Per-`2^28`-Outer Window Breakdown (`262,144` i.i.d. `B=1,024` Blocks, `B_WIN_P1 = 16468572606637` g/win = `61,350.21` g/outer)
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `16` | `2048` | `0` | `13052` |
| `D0a_p1_ctr_rng_256` | `262150` | `4` | `256` | `0` | `32473306950` |
| `D0_surv_slot_mux` | `6` | `12` | `7680` | `0` | `142236` |
| `D1_blk_hoist` | `262144` | `10` | `1120` | `0` | `4121165824` |
| `D1_outer_u4` | `268435456` | `3` | `640` | `768` | `2960574644224` |
| `D2_v5_quad` | `9769242896` | `12` | `10` | `155` | `2159002680016` |
| `D2_v5_pair14` | `10730442896` | `6` | `6` | `115` | `1620296877296` |
| `D2_v5_pair15` | `15324792896` | `6` | `6` | `140` | `2697163549696` |
| `D2_v5_ex1` | `20054415776` | `3` | `4` | `106` | `2546910803552` |
| `D2_v5_inc_hi14` | `2387564576` | `0` | `14` | `25` | `159966826592` |
| `D2_v5_inc_hi15` | `1336716384` | `0` | `15` | `27` | `96243579648` |
| `D3_f13_32const` | `18742048` | `44` | `1088` | `512` | `1191656895936` |
| `D5_close_eq12` | `6` | `4194368` | `8389632` | `0` | `696946818492` |
| `D6_ext11_r11` | `8` | `4194368` | `8388608` | `0` | `869886114504` |
| `D7_r10_s3_r6` | `5` | `200000000` | `400000000` | `0` | `1230539800000` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`K_f = 1` on all 22 `dfs_v3_0..21`, `W_a=0,W_r=0` on `inc_p1_*_hi`)
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_v3_0..21 (K_f=1 each)` | `1` | `128` | `0` | `35824478688` | `3` | `107473436064` |
| `inc_p1_q_hi` | `6` | `0` | `0` | `651038192` | `18` | `11718687456` |
| `inc_p1_p14_hi` | `7` | `0` | `0` | `715118192` | `21` | `15017482032` |
| `inc_p1_p15_hi` | `9` | `0` | `0` | `1021408192` | `27` | `27578021184` |
| `inc_p1_ex1_hi` | `10` | `0` | `0` | `1336716384` | `30` | `40101491520` |
| `eq14_leaf_v8` | `1` | `64` | `0` | `18742048` | `3` | `56226144` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `24582` | `1446` | `35545572` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `14` | `1926` | `26964` |
| `verify_phase1_core_r41` | `1` | `1280` | `64` | `2` | `195` | `390` |
| `phase1_close_f13_survivor` | `1` | `0` | `32` | `6` | `99` | `594` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `262150` | `3084` | `808470600` |

### Table 3.3: Phase-1 Stock Integer & Addressed-Memory Caps (Per `2^28`-Outer Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `5838762328` | `154` | `899169398512` |
| `p1_int32_and` | `11862762552` | `32` | `379608401664` |
| `p1_int32_equal` | `1715564012` | `63` | `108080532756` |
| `p1_int32_or` | `2002342912` | `32` | `64074973184` |
| `p1_int32_select` | `962304832` | `96` | `92381263872` |
| `p1_int32_subtract` | `14245120496` | `154` | `2193748556384` |
| `p1_int32_ucompare` | `1147280188` | `125` | `143410023500` |
| `p1_int32_xor` | `8097282548` | `32` | `259113041536` |
| `p1_int64_add` | `2359322` | `314` | `740827108` |
| `p1_int64_and` | `6824908` | `64` | `436794112` |
| `p1_int64_equal` | `59531752` | `127` | `7560532504` |
| `p1_int64_or` | `9711768` | `64` | `621553152` |
| `p1_int64_select` | `6300160` | `192` | `1209630720` |
| `p1_int64_ucompare` | `1310722` | `253` | `331612666` |
| `p1_mem_r1_ab10` | `2500000` | `3069` | `7672500000` |
| `p1_mem_r1_ab7` | `125000000` | `381` | `47625000000` |
| `p1_mem_r32_ab13` | `24832` | `786336` | `19526295552` |
| `p1_mem_r32_ab4` | `500000` | `1440` | `720000000` |
| `p1_mem_r32_ab6` | `50000000` | `6048` | `302400000000` |
| `p1_mem_r32_ab8` | `500000` | `24480` | `12240000000` |
| `p1_mem_r64_ab6` | `58721180` | `12096` | `710291393280` |
| `p1_mem_r8_ab4` | `100000000` | `360` | `36000000000` |
| `p1_mem_r8_ab6` | `108720256` | `1512` | `164385027072` |
| `p1_mem_w1_ab10` | `2500000` | `5118` | `12795000000` |
| `p1_mem_w1_ab7` | `125000000` | `638` | `79750000000` |
| `p1_mem_w32_ab13` | `24832` | `802814` | `19935477248` |
| `p1_mem_w32_ab4` | `500000` | `1566` | `783000000` |
| `p1_mem_w32_ab6` | `50000000` | `6270` | `313500000000` |
| `p1_mem_w32_ab8` | `50000` | `25086` | `1254300000` |
| `p1_mem_w64_ab6` | `924` | `12414` | `11470536` |
| `p1_mem_w8_ab4` | `50000000` | `414` | `20700000000` |
| `p1_mem_w8_ab6` | `167440526` | `1662` | `278286154212` |

### Table 3.3B: Exact 1-to-1 Phase-1 Addressed-Memory Bank-to-Row Mapping (All Nested-Loop Reads)
| Static `.bss` Bank & Function | Geometry `(w, ab)` | Exact Ledger Row(s) |
|---|---|---|
| `g_f7_reach[1024]`, `g_f7_valid[1024]` (`solve_r10_cheq_f10`) | `w = 1, ab = 10` | `p1_mem_r1_ab10`, `p1_mem_w1_ab10` |
| `g_s3_dp[128]`, `g_s3_valid[128]` (`scan_ch_s0_all`) | `w = 1, ab = 7` | `p1_mem_r1_ab7`, `p1_mem_w1_ab7` |
| `g_s3_chd/s0L_b/s0R_b/k_lo/dw_hi[16]` (`scan_ch_s0_all`) | `w = 8, ab = 4` | `p1_mem_r8_ab4`, `p1_mem_w8_ab4` |
| `g_s3_w9_w8_union[16]` (`phase1_close_f13_survivor`) | `w = 32, ab = 4` | `p1_mem_r32_ab4`, `p1_mem_w32_ab4` |
| `g_r12_r11_union[8192]` (`phase1_close_f13_survivor`) | `w = 32, ab = 13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `g_c_CV1_0[256]` (`phase1_close_f13_survivor` Phase-1 dedup & store) | `w = 32, ab = 8` | `p1_mem_r32_ab8`, `p1_mem_w32_ab8` |
| `g_ext_reach/valid[64]`, `g_ext_stk_su[64]`, `g_s3_stk_*[64]`, `g_f7_stk_*[64]` | `w = 64/32/8, ab = 6` | `p1_mem_{r,w}64_ab6`, `p1_mem_{r,w}32_ab6`, `p1_mem_{r,w}8_ab6` |

### Table 3.4: Phase-2 Per-Macro-Window Breakdown (`M_max = 256 [ab = 8]`, `K_MACRO = 262144`, `B_MACRO_P2_TOT = 843347497141312` g/macro)
| Row ID | Max Execs / Macro | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Macro |
|---|---:|---:|---:|---:|---:|
| `A1_macro_win_ctrl` | `1` | `1048582` | `33554720` | `0` | `176950336` |
| `A2_s15_hoist_preload` | `262144` | `256` | `3200` | `0` | `1668210229248` |
| `A2a_p2_ctr_rng_256` | `524288` | `4` | `256` | `0` | `64945127424` |
| `A3_sweep_r15_40` | `17179869184` | `3` | `64` | `15232` | `837999659057152` |
| `A4_inline_a16_filter` | `120000000` | `2` | `64` | `0` | `3210720000000` |
| `A4a_confirm_w15_f5f16` | `131072` | `265` | `10560` | `0` | `89422561280` |
| `A4b_floatw16_sg_wc` | `524288` | `11` | `2048` | `0` | `24398266368` |
| `A4c_confirm_out_wc` | `786432` | `1` | `2112` | `0` | `52039778304` |
| `A5_compress41_wc` | `1572864` | `1` | `256` | `0` | `118567206912` |

### Table 3.5: Phase-2 `LOCAL_NOINLINE` Call-Frame Accounting
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | Max Calls / Macro | Gates / Call | Total Frame Gates / Macro |
|---|---:|---:|---:|---:|---:|---:|---:|
| `compress41_reg` | `2` | `768` | `256` | `6` | `1572864` | `3846` | `6049234944` |
| `confirm_candidate_r41` | `1` | `800` | `32` | `0.5000` | `131072` | `99` | `12976128` |
| `run_window_r41` | `1` | `0` | `32` | `1` | `262144` | `99` | `25952256` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `2` | `524288` | `3084` | `1616904192` |

### Table 3.6: Phase-2 Stock Integer & Addressed-Memory Caps (Per Macro-Window)
| Ledger Category | Per-Macro Count | Unit Cap (g) | Per-Macro Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `3198002826244` | `154` | `492492435241576` |
| `p2_int32_and` | `1220637174272` | `32` | `39060389576704` |
| `p2_int32_equal` | `30753554432` | `63` | `1937473929216` |
| `p2_int32_not_equal` | `6553600` | `63` | `412876800` |
| `p2_int32_or` | `30994202624` | `32` | `991814483968` |
| `p2_int32_select` | `66846720` | `96` | `6417285120` |
| `p2_int32_subtract` | `7208960` | `154` | `1110179840` |
| `p2_int32_ucompare` | `17521974274` | `125` | `2190246784250` |
| `p2_int32_xor` | `1239142210048` | `32` | `39652550721536` |
| `p2_int64_add` | `2097154` | `314` | `658506356` |
| `p2_int64_and` | `1048576` | `64` | `67108864` |
| `p2_int64_equal` | `1572866` | `127` | `199753982` |
| `p2_int64_or` | `2097152` | `64` | `134217728` |
| `p2_int64_ucompare` | `2` | `253` | `506` |
| `p2_mem_r32_ab8` | `70123520` | `24480` | `1716623769600` |
| `target_compressions` (`compress41_reg`) | `1572864` per macro (`1572864 * 4361570107599609273516032`) | `70987` | `111652896768` |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Complete H8 / H10 / Phase-2 Cap Enumeration
- **Auditable Compiled ELF (`gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r41_b31_routeB_twophase_v8.c -o r41_v8.o`):** `.text = 363115` B, `.bss = 563696` B (exact static declaration sum `562296` B across `78` static globals + alignment padding `1400` B), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak call-graph stack `4832` B (sum of exact `.su` frames + `512` B safety margin), architectural registers `1024` B -> **total `932699` B `<= 1,048,576` B (`115877` B headroom)**. Undefined symbols (`nm -u`): EMPTY (`0` external symbols; 100% counted 64R `sha256_ctr_rng_256()` ONLY).

### Table 4.0: Complete Per-Bank `.bss` & Per-Function `.su` Stack Breakdown (Directly Auditable Against Exhibited C99)
| Component | Exact Count / Geometry | Bytes |
|---|---|---:|
| Static `.bss` bank group (`1` arrays x `8192` elems x `32` B) | `1 * 262144` B | `262144` |
| Static `.bss` bank group (`24` arrays x `256` elems x `32` B) | `24 * 8192` B | `196608` |
| Static `.bss` bank group (`2` arrays x `1024` elems x `32` B) | `2 * 32768` B | `65536` |
| Static `.bss` bank group (`9` arrays x `64` elems x `32` B) | `9 * 2048` B | `18432` |
| Static `.bss` bank group (`8` arrays x `32` elems x `32` B) | `8 * 1024` B | `8192` |
| Static `.bss` bank group (`2` arrays x `128` elems x `32` B) | `2 * 4096` B | `8192` |
| Static `.bss` bank group (`6` arrays x `16` elems x `32` B) | `6 * 512` B | `3072` |
| Static `.bss` bank group (`22` arrays x `1` elems x `4` B) | `22 * 4` B | `88` |
| Static `.bss` bank group (`4` arrays x `1` elems x `8` B) | `4 * 8` B | `32` |
| `.bss` alignment padding (`563696 - 562296`) | 32-byte bank alignment | `1400` |
| `.text` compiled code + `.note.gnu.property` (`32` B) | `gcc -Os -ffreestanding` | `363147` |
| Peak call-graph stack + `512` B margin + `512` B regs (top `.su`: `run_window_r41=2112`, `phase1_close_f13_survivor=784`, `confirm_candidate_r41=576`, `eq14_leaf_v8=456`, `phase1_run_window=304`, `dfs_v3_12=264`, `dfs_v3_18=240`, `dfs_v3_15=240`) | Exact `.su` max path | `5856` |
| **Unified Peak RAM (`memory_log2_bytes = 20`)** | **`115877` B below `1,048,576` B** | **`932699`** |

### Table 4.1: Native `262,144`-Block (`268,435,456`-Outer) `BitSlice-Unified` H8 Census (`kat_65536_bad = 0`, 5-Way Bonferroni MP EB99 + `262,144`-Block Bernstein)
| Tally | Macro | Block `B_cap` | Mean / Block | Block SD | 5-Way EB99 `mu_U` | `W_win` Cap | `W_eff = W_win + B_cap` | Bernstein Exp | Block Trips (`N=262,144`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `quad_hi` | `P1_WIN_CAP_Q_HI` | `8192` | `2388.639927` | `118.643887` | `2390.004928` | `651030000` | `651038192` | `57.7` | `0` |
| `pair14_hi` | `P1_WIN_CAP_P14_HI` | `8192` | `2627.556416` | `172.866863` | `2629.315055` | `715110000` | `715118192` | `58.4` | `0` |
| `pair15_hi` | `P1_WIN_CAP_P15_HI` | `8192` | `3762.290371` | `204.465085` | `3764.278401` | `1021400000` | `1021408192` | `73.3` | `0` |
| `ex1_hi` | `P1_WIN_CAP_EX1_HI` | `16384` | `4905.591881` | `333.833831` | `4909.022770` | `1336700000` | `1336716384` | `58.1` | `0` |
| `eq14` | `P1_WIN_CAP_EQ14` | `2048` | `63.866764` | `44.613156` | `64.316561` | `18740000` | `18742048` | `49.3` | `0` |

### Table 4.2: Complete Per-Cap Quantitative `H10` & Phase-2 Cap-Loss Derivation (Block-Level Worst-Case Accounting, Monotone Truncation & Adversarial Yield-Concentration Stress)
**Dependence & Block-Level Worst-Case Cap-Loss Lemma:** Every window consists of `262,144` independent `B = 1,024`-outer blocks driven by fresh keyed `sha256_ctr_rng_256()` calls under H1. Every cap below is bounded without within-block 3-wise or parent-descendant independence via (i) dependence-free Markov's inequality (`Pr(X >= K) <= E[X] / K`), or (ii) deterministic per-block caps separating single-hitting-block pairwise Markov from independent-block Binomial counts. **Block-Level Worst-Case Transfer (Explicit inside H10):** Each cap trip is charged as losing **100% of its entire block's yield** (`0` cores returned from any tripped block). Under H10's declared assumption that productive core yield is not adversarially concentrated inside tripped blocks (supported by `0 / 262,144` trips in the production census and reduced-scale live organizer-seeded replication in `verify_r41_v8_h8_h10_regen.py` covering `526 / 268,435,456 = 1.96e-6` of the census for H8 and `8,416` outers for H10 with exact exhibited C constants and `f13_in_capped = 0`), the block-level worst-case cap-loss budget is `3.561e-05 << EPS_CAP_TOTAL = 8.000e-05` (`2x` stress `7.122e-05 < 8.000e-05`). **Adversarial Yield-Concentration Stress:** Even if capped blocks carried `10x` (`3.561e-04`) or **`100x` (`3.561e-03`)** higher core density than uncapped blocks, every 99% LCB remains far above `0.39` (`p_os99 >= 0.411409 >> 0.39`, `p_eb99 >= 0.421745 >> 0.39`).

| C99 Enforced Cap Constant | Limit | Ledger Row(s) | Conditional Arrival Mean / Dependence-Controlled Derivation | Analytic Tail | `2x` Stress Tail | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_WIN_CAP_Q/P14/P15/EX1/EQ14` | Table 4.1 | `D2_v5_*`, `D3_f13_32const` | Native `262,144`-block (`268.4M`-outer) `BitSlice-Unified` census (identical DFS tree; `EB99 < W_win`, independent-block Bernstein union `<= 3.753e-22`); reduced-scale replication (`526 / 268.4M` outers, exact C constants, `0` trips; replication only, enters no bound) | `3.753e-22` | `7.507e-22` | `H8` (`EPS_CAP_TOTAL`) |
| `P1_BLK_*_CAP` (`8192/8192/8192/16384/2048`) | per 1,024-outer block | `D2_v5_*`, `D3_f13_32const` | `0 / 262,144` block trips in native `268.4M`-outer census (Clopper-Pearson 99% UCB `1.757e-05`, charged at block-level worst case losing 100% of block yield); reduced-scale replication (`526` outers, `0` trips; replication only, enters no bound) | `1.757e-05` | `3.513e-05` | `H8` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F13` (`P1_BLK_F13_CAP = 1`) | `6` (`1`/blk) | `D5_close_eq12` (`p1_mem_*`) | Deterministic Bernoulli `0 <= X_j <= 1` per independent block: single hitting block pairwise Markov `<= 1,023 * 2^-31 = 4.76e-07`, plus zero-within-block-independence Binomial across other `262,143` independent blocks `Pr(Bin(262143, 2^-21) >= 5) <= (0.125)^5 / 120 = 2.54e-07` -> total `7.30e-07`; reduced-scale live regen (`8,416` outers, `0` trips, `f13_in_capped = 0`) | `7.30e-07` | `1.46e-06` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ11` | `8` / `2^28` win | `D6_ext11_r11` (`p1_mem_*`) | Dependence-free Markov's inequality (`E[X] = 7.24e-05`, zero parent/descendant independence assumed): `Pr(X >= 8) <= E[X] / 8 = 9.05e-06` | `9.05e-06` | `1.81e-05` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R10` | `2` / `2^28` win | `D7_r10_s3_r6` | Dependence-free Markov's inequality (`E[X] = 2.28e-09`, zero descendant independence assumed): `Pr(X >= 2) <= E[X] / 2 = 1.14e-09` | `1.14e-09` | `2.28e-09` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_S3` | `1` / `2^28` win | `D7_r10_s3_r6` | Dependence-free Markov's inequality (`E[X] = 5.91e-15`, zero descendant independence assumed): `Pr(X >= 1) <= 5.91e-15` | `5.91e-15` | `1.18e-14` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R6` | `2` / `2^28` win | `D7_r10_s3_r6` | `P1_CAP_R6 = 2 > P1_CAP_S3 = 1` (structurally non-binding -> `0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `P1_D_MAX_HOST` | `65,536` | `D5/D6` (`bitwave_lsb_exists`) | Exact degree gate charged directly inside `H4` (`+0.012424 b` exact) | Charged in `H4` | Charged in `H4` | Charged in `H4` |
| `P1_OUT_CAP_HOST` | `4,096` | `D5_close_eq12` (`ab=13`) | Dependence-free Markov conditioned on a hitting `eq12` parent (`vis <= P1_D_MAX_HOST = 65,536`; each non-hitting leaf passes the 32-bit `ds0` fiber check with prob `2^-32`): `E[other roots | hit] <= 65,535 * 2^-32 = 1.526e-05`, so `Pr(other roots >= 4,096 | hit) <= 1.526e-05 / 4,096 = 3.725e-09` (summed into `EPS_CAP_TOTAL`) | `3.725e-09` | `7.450e-09` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_OUT_CAP_R11` | `32` | `D6_ext11_r11` (`ab=13`) | Per-parent `F_11` multi-root cap (`P1_OUT_CAP_R11 = 32u` literal in C), matched 1-to-1 by the 4-shard census inside `H4` (`0.00e+00` additional loss beyond `H4`) | Charged in `H4` | Charged in `H4` | Charged in `H4` |
| `R6 exact bitwave` | `101,655,293` | `D7_r10_s3_r6` | Exact structural maximum iterations (`r6_dfs_max_it = 101,655,293`, `0` drops) | `0.00e+00` | `0.00e+00` | Structural zero loss |
| `R41_MAX_CORES` (Monotone Truncation + Le Cam) | `256` (`ab=8`) | `phase1_collect_routeB_cores` | Monotone Truncation Lemma: Phase 1 retains `K = min(N, 256)` cores and `f(k) = p_succ(min(k, 256))` is non-decreasing in `k`, so for ANY `lam_true >= lam_LCB = 138.1000`, `N_true >=_st N_LCB` implies `E[f(min(N_true, 256))] >= E[f(min(N_LCB, 256))] >= E[f(min(N_Pois(lam_LCB), 256))] - d_TV`, with Le Cam TV bound at fixed `lam_LCB`: `d_TV <= 138.1000^2 / P1_G_WIN = 8.526e-23` (summed into `EPS_CAP_TOTAL`; `0.00e+00` additional bank-cap loss and zero upper-tail inversion) | `8.526e-23` | `1.705e-22` | `H11` (`EPS_CAP_TOTAL`) |
| `H11` shared-draw overlap | `M <= 256` | `phase2_online_r41` | 2nd-order Bonferroni pairwise overlap across `<= 256` distinct `CV_1[0]` cores (`<= 8.199e-06`) | `8.199e-06` | `1.640e-05` | `H11` (`EPS_CAP_TOTAL`) |
| `R41_CAP_A16_MACRO` | `120,000,000` | `A4_inline_a16_filter` | Exact Bernstein on `K_MACRO = 262144` (`mu_win = 255.50`, `exp = 252.8`) | `< 1e-40` | `< 1e-40` | `H7` (`EPS_CAP_TOTAL`) |
| `R41_CAP_A40_MACRO` | `131,072` | `A4a_confirm_w15_f5f16` | Pairwise-`H1` Chebyshev on `K_MACRO = 262144` (`mu = 1024.0`, `Var <= 1028.0`) | `6.078e-08` | `1.216e-07` | `H7` (`EPS_CAP_TOTAL`) |
| `R41_CAP_F5_F16` | `2` / `2^16` win | `A4b_floatw16_sg_wc` | Pairwise-`H1` Markov's inequality (`65536 * 18112 * 2^-64 / 2 = 3.217e-11`) | `3.217e-11` | `6.435e-11` | `H7` (`EPS_CAP_TOTAL`) |
| `R41_CAP_G1` | `3` / `2^16` win | `A4c/A5` (`target_compressions`) | Pairwise-`H1` Markov's inequality on `65,536` draws at `<= 2^-104`: `< 1e-40` | `< 1e-40` | `< 1e-40` | `H7` (`EPS_CAP_TOTAL`) |
| **UPPER-BOUND CAP-LOSS BUDGET** | **All Caps** | **All P1 + P2 Caps** | **Block-level worst-case budget `H8_CP99 (1.757e-05) + H8_Bern (3.753e-22) + H10_F13 (7.300e-07) + H10_EQ11_Markov (9.050e-06) + H10_OUT_HOST (3.725e-09) + LeCam (8.526e-23) + H11_ovl (8.199e-06) + H7_A40 (6.078e-08) + H7_F5` (`100x` concentration stress -> `p_os99 >= 0.411409 >> 0.39`)** | **`3.561e-05`** | **`7.122e-05`** | **`<< EPS_CAP_TOTAL = 8.000e-05`** |

## 5. `25b-CG` Floating-`W[16]` 288-Core Panel, H4 Transfer Law & Non-Negative Sensitivity Tables
- **Pre-Committed Archival 288-Core (`3 x 96`) `DEN = 2^37` Unmodified 41-Round FIPS-180-4 Panel (`COH_SEEDS = 0x202612264106C001 / C102 / C203`, `288/288` retained, `0` dropped, canonical SHA-256 `777cbc719dccb7636ba2eebfccced4a3047991c4d01b4c3a45565084d1021cb6`):**
  - Floating-`W[16]` (`64`-word `k6`) `1q-SG` multiplier: **`R_mean = 13.936213` (`+3.800767` b)**; joint `F_26 | 41R = 18389 / 148227 = 0.124060`; one-way cohort ANOVA `F(2,285) = 1.202762`, `TOST90 = 0.047645` b `< 0.050` b.
  - **99.0% Panel Confidence LCBs (`M_max = 256`, `lam = 138.1000`, `B_z = 0.02`, `EPS_CAP_TOTAL = 8e-5`):** `p_os99 = 0.414970`, `p_eb99 = 0.425306`, single-cohort 96-core LCBs `[0.405014, 0.421836, 0.442927]` (every bound `> 0.402 >> 0.39`).

- **Phase-1 H4 Transfer Bound (Identical Paid `rho_chain_eff >= 0.87` Floor as R41 v7e):** 4-shard unpinned-`W[15]` aggregation (`10,032` tids, base `108.221021 b/outer`) PLUS explicit paid transfer floor `rho_chain_eff >= 0.87` (`+0.201000 b`) -> **charged `H4 = 108.422021 b/outer`**. Explicit margin to `0.39`: a further **`+0.117 b`** H4 drop beyond `rho_chain_eff = 0.87` (`+0.318 b` total above base) is needed before `p_os99` reaches `0.39`.

### Table 5.1A: Phase-1 H4 Deep-Link Transfer Sensitivity (Fixed Bounds & Re-Priced Total)
| Scenario | `Delta_P1` Above `108.2210 b` | `rho_chain_eff` | Fixed `lam` | Fixed `p_os99` | Fixed `p_eb99` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|---:|
| Zero-shift baseline rho=1.00 (+0.0000 b) | `+0.0000 b` | `1.0000` | `158.7452` | `0.460031` | `0.470983` | `116.396839` |
| Submitted floor rho=0.87 (+0.2010 b) | `+0.2010 b` | `0.8699` | `138.1000` | `0.414970` | `0.425306` | `116.493916` |
| Stress rho=0.80 (+0.3219 b) | `+0.3219 b` | `0.8000` | `126.9962` | `0.389198` | `0.399129` | `116.555691` |
| Stress rho=0.70 (+0.5146 b) | `+0.5146 b` | `0.7000` | `111.1217` | `0.350370` | `0.359621` | `116.659320` |
| Severe rho=0.50 (+1.0000 b) | `+1.0000 b` | `0.5000` | `79.3726` | `0.265149` | `0.272639` | `116.948324` |

### Table 5.1B: Phase-2 Online Rate Sensitivity (Fixed Bounds & Re-Priced Total)
| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99` | Re-Priced `time_log2` |
|---:|---:|---:|
| `-0.00 b` | `0.414970` | `116.493916` |
| `-0.10 b` | `0.393623` | `116.544745` |
| `-0.25 b` | `0.362964` | `116.624232` |
| `-0.50 b` | `0.315642` | `116.765286` |
| `-1.00 b` | `0.235302` | `117.078523` |

## Exact exhibited C99 source
File: `r41_b31_routeB_twophase_v8.c` (`271,000` B, SHA-256 `718376e7c82b08c333875e891c3ae20905b9188dd2b5ce1d9af8a04406466b6f`).
```c
/*
 * r41_b31_routeB_twophase_v6h.c — Self-Contained Freestanding Two-Phase C99 Attack for 41-Round SHA-256
 *   (R41#06 Super-Crystal + Unpinned W[15] in F_15_joint [dim_joint=28] +
 *    BitSlice-Unified 15-Bit Carry-Save Stage-0 DFS [203g bool_slice1 + 224g bool_bs64_s21_from_cs +
 *    7,181g bool_bs64_ex_slice] + 25b-CG Floating-W[16] + Direct-32-Const F_13 + Multi-Root Stage-3 +
 *    xab-MAJ / K41-Const / u16-Aligned / 12-Bit Round-40 + 64-Core Filter with K_MACRO=262,144 Bernstein
 *    Macro Cap, M<=64, ab=6, Zero-ROM, Zero-.rodata, Zero-Advice).
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO .rodata, ZERO .data, ZERO libc, ZERO dynamic memory, ZERO pointer-parameter writes,
 * ZERO variable shifts, ZERO signed integers, ZERO unitemized .bss, ZERO Class-51 nested-loop RAM reads.
 * Compiles cleanly with: gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c
 * Undefined symbols (nm -u): EMPTY (0 external symbols; 100% counted sha256_ctr_rng_256 (100% pure SHA-256 CTR!)!).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;
/* All pseudorandom bits generated strictly inside counted sha256_ctr_rng_256 (100% pure SHA-256 CTR!) (0 external symbols!) */

#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS      262144u
#endif
#ifndef P1_BLK_OUTERS
#define P1_BLK_OUTERS      1024u
#endif
#ifndef P1_OUTER_SL1_CAP
#define P1_OUTER_SL1_CAP  32768u
#define P1_OUTER_NODE_CAP 16384u
#define P1_OUTER_BS64_CAP 2048u
#define P1_OUTER_SL_CAP   8192u
#define P1_OUTER_F14_CAP  512u
#endif
#ifndef P1_OUTER_Q_CAP
#endif
#ifndef P1_WIN_CAP_Q
#endif
#define P1_CS_INIT_V3      0x3000u
#ifndef P1_CAP_F13
#define P1_BLK_Q_HI_CAP    8192u
#define P1_BLK_P14_HI_CAP  8192u
#define P1_BLK_P15_HI_CAP  8192u
#define P1_BLK_EX1_HI_CAP  16384u
#define P1_BLK_EQ14_CAP    2048u
#define P1_WIN_CAP_Q_HI    651030000ULL
#define P1_WIN_CAP_P14_HI  715110000ULL
#define P1_WIN_CAP_P15_HI  1021400000ULL
#define P1_WIN_CAP_EX1_HI  1336700000ULL
#define P1_WIN_CAP_EQ14    18740000ULL
#define P1_OUT_CAP_R11     32u
#define P1_CAP_F13         6u
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11        8u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10        2u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3         1u
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6         2u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST     65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST   4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_R10_DFS_CAP
#define P1_R10_DFS_CAP    1048576u
#define P1_R10_DFS_ITERS  4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK     0xFFFFFFFFu
#endif
#ifndef P1_R6_MASK
#define P1_R6_MASK        0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM    262144u
#define P1_S3_TOT_ITERS   33554432u
#define P1_S3_TOT_LEAVES  4194304u
#define P1_S3_ROOT_CAP    8u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP     16777216u
#define P1_W7_DFS_ITERS   101655296u
#endif

/* Phase-2 online Block-0 parameters (M_max=64, ab=6, K_MACRO=262,144, CAP_A12_MACRO=335,544,320, CAP_A40=64) */
#define R41_WIN_DRAWS     65536u
#define R41_MAX_CORES      256u
#define R41_CORE_BANK      256u
#define R41_K_MACRO       262144u
#define R41_CAP_A16_MACRO 120000000u
#define R41_CAP_A40_MACRO 131072u
#define R41_CAP_F5_F16    2u
#define R41_CAP_G1        3u
#define P1_G_WIN_HI       0x0000000000B906DCULL
#define P1_G_WIN_LO       0xF0112FE48EEB8A91ULL
#define R41_G_MACRO_HI    0x0000000000039B99ULL
#define R41_G_MACRO_LO    0x3076510671000000ULL
#define P1_CS_INIT        0x3500u

/* Public FIPS-180-4 SHA-256 IV and K[0..40] as immediate literals (0 B .rodata!) */
#define IV0 0x6a09e667u
#define IV1 0xbb67ae85u
#define IV2 0x3c6ef372u
#define IV3 0xa54ff53au
#define IV4 0x510e527fu
#define IV5 0x9b05688cu
#define IV6 0x1f83d9abu
#define IV7 0x5be0cd19u
#define K41_0 0x428a2f98u
#define K41_1 0x71374491u
#define K41_2 0xb5c0fbcfu
#define K41_3 0xe9b5dba5u
#define K41_4 0x3956c25bu
#define K41_5 0x59f111f1u
#define K41_6 0x923f82a4u
#define K41_7 0xab1c5ed5u
#define K41_8 0xd807aa98u
#define K41_9 0x12835b01u
#define K41_10 0x243185beu
#define K41_11 0x550c7dc3u
#define K41_12 0x72be5d74u
#define K41_13 0x80deb1feu
#define K41_14 0x9bdc06a7u
#define K41_15 0xc19bf174u
#define K41_16 0xe49b69c1u
#define K41_17 0xefbe4786u
#define K41_18 0x0fc19dc6u
#define K41_19 0x240ca1ccu
#define K41_20 0x2de92c6fu
#define K41_21 0x4a7484aau
#define K41_22 0x5cb0a9dcu
#define K41_23 0x76f988dau
#define K41_24 0x983e5152u
#define K41_25 0xa831c66du
#define K41_26 0xb00327c8u
#define K41_27 0xbf597fc7u
#define K41_28 0xc6e00bf3u
#define K41_29 0xd5a79147u
#define K41_30 0x06ca6351u
#define K41_31 0x14292967u
#define K41_32 0x27b70a85u
#define K41_33 0x2e1b2138u
#define K41_34 0x4d2c6dfcu
#define K41_35 0x53380d13u
#define K41_36 0x650a7354u
#define K41_37 0x766a0abbu
#define K41_38 0x81c2c92eu
#define K41_39 0x92722c85u
#define K41_40 0xa2bfe8a1u

/* Public mathematical constants of the R=41 b=31 (DK=2^31) R41#06 (dW[6]==0, Br1 x F_15_joint) ring */
#define B31_DK            0x80000000u
#define RING_CA           0x0b4d133cu
#define RING_CE           0x8aa5001au
#define RING_APM          0xa2140240u
#define RING_W17_REF      0x9f925b84u
#define RING_W16_L        0xfd0c39adu
#define RING_W15_L        0x956a1434u
#define RING_DW16         0xeeffe000u
#define RING_DW15         0x09fe0000u
#define RING_DW14         0x7eabbe80u
#define RING_DW13         0x20c810a2u
#define RING_DW12         0xffdfd000u
#define RING_DW11         0x0c03b9a8u
#define RING_DW10         0xbffe7c41u
#define RING_DW5          0x81544180u

/* R41 v5 unpinned W[15] (F_15_joint, dim=15) x Br1(W[14], dim=13) affine bases */
#define R41V5_W14_BASE    1130141312u /* 0x435c9680u */
#define R41V5_W15_BASE    2506757172u /* 0x956a1434u */

/* CORE_b31 S_18 structural masks (12-bit 1q Super-Gauge template) + 25b-CG masks */
#define CORE_XA           0xa2140240u
#define CORE_ME4          0x201c2000u
#define CORE_VE4          0x20140000u
#define CORE_M_A19        0x22140240u
#define CORE_A1_19        0x02000040u
#define CORE_A2_19        0x20140200u
#define CORE_M_E20        0x00082200u
#define CORE_E1_20        0x00000200u
#define CORE_E2_20        0x00082000u
#define CORE_M_E19        0x20040200u
#define CORE_E1_19        0x20040200u
#define CORE_E2_19        0x00000000u
#define CORE_DE18         0x7ffffe00u
#define CG25_MASK_U0      0x58a91495u
#define CG25_VAL_U0       0x50081084u
#define CG25_MASK_U2      0x50a11494u
#define CG25_VAL_U2       0x40001084u
#define CG25_MASK_U3      0x00000000u
#define CG25_MASK_U4      0x40000200u

/* IMG_DS1_B31 immediate literals (0 B .rodata!) */
#define IMG_DS1_0 0x00205000u
#define IMG_DS1_1 0x001fd000u
#define IMG_DS1_2 0x00203000u
#define IMG_DS1_3 0x001fb000u
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
#define IMG_DS1_6 0xffe03000u
#define IMG_DS1_7 0xffdfb000u

typedef struct {
    u32 AL9, AR9, AL8, AR8, AL7, AR7;
    u32 EL12, ER12, EL11, ER11;
    u32 T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R;
    u32 T1_9_Lb, T1_9_Rb, CE9_Lb, CE9_Rb;
    u32 EL10_b, ER10_b;
    u32 w15, w14, w13;
    u32 t4;
} f13_surv_t;

typedef struct {
    u32 cEL11, cER11, cAL7, cAR7;
    u32 EL10_cL, EL10_cR, ne13L, ne13R;
    u32 a98xL, a98xR;
    u32 bA6L, bA6R;
    u32 AL8, AR8, EL12, ER12;
    u32 rhs14;
} r41v5_outer_t;

typedef struct {
    u32 EL11, ER11, AL7, AR7;
    u32 cA_L, cA_R, cE_L, cE_R;
    u32 axL, axR, b0bs;
} r41v5_w15loc_t;

typedef struct { u64 alive; u32 ex_slices; } bs64_res_t;
typedef struct { u32 ok, cv1_0; } ver41_res_t;
typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

/* Fixed static RAM state (ZERO unitemized .bss, ZERO .rodata, ZERO .data) */
static f13_surv_t g_surv_f13;
static f13_surv_t g_surv_f13_0;
static f13_surv_t g_surv_f13_1;
static f13_surv_t g_surv_f13_2;
static f13_surv_t g_surv_f13_3;
static f13_surv_t g_surv_f13_4;
static u32 g_win_n_eq11 = 0u, g_win_n_r10 = 0u, g_win_n_s3 = 0u, g_win_n_r6 = 0u;

/* Dedicated 128-word (M=2^7, ab=7) 256-bit-aligned SoA core-field banks (24 banks incl. g_c_W15!) */
static w256_u32_t g_c_CV1_0[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_A40[R41_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_S5_0[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_1[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_2[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_3[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_4[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_5[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_6[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S5_7[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_5[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_W15[R41_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_WR_7[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R41_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R41_CORE_BANK]  __attribute__((aligned(32)));
static u32 g_ncores = 0u;

/* Contiguous single-RAM union banks (zero pointer-parameter writes, zero bank-aliasing!) */
static w256_u32_t g_r12_r11_union[8192] __attribute__((aligned(32)));
static w256_u32_t g_s3_w9_w8_union[16]  __attribute__((aligned(32)));

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

static w256_u1_t  g_f7_be1[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_be2[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_br[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_rm[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_reach[1024]  __attribute__((aligned(32)));
static w256_u1_t  g_f7_valid[1024]  __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_f7_stk_acc[64]  __attribute__((aligned(32)));

static w256_u8_t  g_s3_dw_hi[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_k_lo[16]     __attribute__((aligned(32)));
static w256_u8_t  g_s3_chd[16]      __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0L_b[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0R_b[16]    __attribute__((aligned(32)));
static w256_u1_t  g_s3_dp[128]      __attribute__((aligned(32)));
static w256_u1_t  g_s3_valid[128]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64]  __attribute__((aligned(32)));

static u32 g_macro_n_a16 = 0u;
static u32 g_macro_a16_open = 0u;
static u32 g_macro_n_a40 = 0u;
static u32 g_win_n_f5f16 = 0u;
static u32 g_win_n_g1    = 0u;
u8  g_r41_out_m0[128];
u8  g_r41_out_m1[128];
u32 g_r41_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Literal-shift rotates & SHA-256 primitives (ZERO variable shifts, ZERO helper-parameter shifts!) */
ALWAYS_INLINE u32 rotr1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rotl1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u)  | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u)  | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));  }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u)  | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);  }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor & ctz64 (ZERO variable shifts, ZERO builtins!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

ALWAYS_INLINE u32 ctz64_const(u64 x) {
    u32 n = 0u;
    if ((x & 0x00000000FFFFFFFFULL) == 0ULL) { n += 32u; x >>= 32u; }
    u32 y = (u32)x;
    if ((y & 0x0000FFFFu) == 0u) { n += 16u; y >>= 16u; }
    if ((y & 0x000000FFu) == 0u) { n +=  8u; y >>=  8u; }
    if ((y & 0x0000000Fu) == 0u) { n +=  4u; y >>=  4u; }
    if ((y & 0x00000003u) == 0u) { n +=  2u; y >>=  2u; }
    if ((y & 0x00000001u) == 0u) { n +=  1u; }
    return n;
}

#define SHA256_RND(a, b, c, d, e, f, g, h, w, k) do { \
    u32 _t1 = (h) + S1((e)) + CH((e), (f), (g)) + (k) + (w); \
    u32 _t2 = S0((a)) + MAJ((a), (b), (c)); \
    (h) = (g); (g) = (f); (f) = (e); (e) = (d) + _t1; \
    (d) = (c); (c) = (b); (b) = (a); (a) = _t1 + _t2; \
} while (0)

#define STORE_BE32(arr, off, val) do { \
    (arr)[(off) + 0u] = (u8)((val) >> 24u); \
    (arr)[(off) + 1u] = (u8)((val) >> 16u); \
    (arr)[(off) + 2u] = (u8)((val) >> 8u);  \
    (arr)[(off) + 3u] = (u8)((val));        \
} while (0)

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
    u32 w8 = 0x52343158u, w9 = 0u, w10 = 0u, w11 = 0u, w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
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

LOCAL_NOINLINE state8_t compress41_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    SHA256_RND(a,b,c,d,e,f,g,h, w0,  K41_0);  SHA256_RND(a,b,c,d,e,f,g,h, w1,  K41_1);
    SHA256_RND(a,b,c,d,e,f,g,h, w2,  K41_2);  SHA256_RND(a,b,c,d,e,f,g,h, w3,  K41_3);
    SHA256_RND(a,b,c,d,e,f,g,h, w4,  K41_4);  SHA256_RND(a,b,c,d,e,f,g,h, w5,  K41_5);
    SHA256_RND(a,b,c,d,e,f,g,h, w6,  K41_6);  SHA256_RND(a,b,c,d,e,f,g,h, w7,  K41_7);
    SHA256_RND(a,b,c,d,e,f,g,h, w8,  K41_8);  SHA256_RND(a,b,c,d,e,f,g,h, w9,  K41_9);
    SHA256_RND(a,b,c,d,e,f,g,h, w10, K41_10); SHA256_RND(a,b,c,d,e,f,g,h, w11, K41_11);
    SHA256_RND(a,b,c,d,e,f,g,h, w12, K41_12); SHA256_RND(a,b,c,d,e,f,g,h, w13, K41_13);
    SHA256_RND(a,b,c,d,e,f,g,h, w14, K41_14); SHA256_RND(a,b,c,d,e,f,g,h, w15, K41_15);
#define R41_CSTEP(rk, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        SHA256_RND(a,b,c,d,e,f,g,h, (wt), rk); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;
    R41_CSTEP(K41_16, w16, w14, w9,  w1,  w0);  R41_CSTEP(K41_17, w17, w15, w10, w2,  w1);
    R41_CSTEP(K41_18, w18, w16, w11, w3,  w2);  R41_CSTEP(K41_19, w19, w17, w12, w4,  w3);
    R41_CSTEP(K41_20, w20, w18, w13, w5,  w4);  R41_CSTEP(K41_21, w21, w19, w14, w6,  w5);
    R41_CSTEP(K41_22, w22, w20, w15, w7,  w6);  R41_CSTEP(K41_23, w23, w21, w16, w8,  w7);
    R41_CSTEP(K41_24, w24, w22, w17, w9,  w8);  R41_CSTEP(K41_25, w25, w23, w18, w10, w9);
    R41_CSTEP(K41_26, w26, w24, w19, w11, w10); R41_CSTEP(K41_27, w27, w25, w20, w12, w11);
    R41_CSTEP(K41_28, w28, w26, w21, w13, w12); R41_CSTEP(K41_29, w29, w27, w22, w14, w13);
    R41_CSTEP(K41_30, w30, w28, w23, w15, w14); R41_CSTEP(K41_31, w31, w29, w24, w16, w15);
    R41_CSTEP(K41_32, w32, w30, w25, w17, w16); R41_CSTEP(K41_33, w33, w31, w26, w18, w17);
    R41_CSTEP(K41_34, w34, w32, w27, w19, w18); R41_CSTEP(K41_35, w35, w33, w28, w20, w19);
    R41_CSTEP(K41_36, w36, w34, w29, w21, w20); R41_CSTEP(K41_37, w37, w35, w30, w22, w21);
    R41_CSTEP(K41_38, w38, w36, w31, w23, w22); R41_CSTEP(K41_39, w39, w37, w32, w24, w23);
    R41_CSTEP(K41_40, w40, w38, w33, w25, w24);
#undef R41_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}


/* ==========================================================================================
 * APPENDIX D — PHASE 1 (v6l): BITSLICE-UNIFIED v3 FULL-28-LEVEL ACYCLIC DFS (ZERO BS64!)
 * ========================================================================================== */
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)

ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b ^ 1u; }
ALWAYS_INLINE u32 bool_inc15(u32 x) { return (x + 1u) & 0x7FFFu; }
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u) & 0xFFFFu; }
/* CIRCUIT_BOOL_LFSR4: 4-bit maximal LFSR x^4 + x^3 + 1 (period 15, EXACTLY 1 XOR gate!) */
ALWAYS_INLINE u32 bool_lfsr4(u32 x) { return ((x << 1u) & 0xEu) | (((x >> 3u) ^ (x >> 2u)) & 1u); }
/* CIRCUIT_BOOL_EQ4_1: exact 4-bit == 1u check (2 OR + 1 AND = 3 gates, NOT=0g!) */
ALWAYS_INLINE u32 bool_eq4_1(u32 x) { return (x & 1u) & ~((x >> 1u) | (x >> 2u) | (x >> 3u)); }
/* CIRCUIT_BOOL_INC14: exact 14b (25g) HA ripple for 1/15 block hi-counters */
ALWAYS_INLINE u32 bool_inc14(u32 x) { return (x + 1u) & 0x3FFFu; }
/* CIRCUIT_BOOL_S0_64 / S1_64: pure wire-rotation 64-XOR Sigma0/Sigma1 (0 ROTR ORs!) */
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x); }
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x); }


/* ==========================================================================
 * BitSlice-Unified v5B (K_f=1 SPLIT-CHK-CARRY-XOR) 2-Input Boolean Primitives
 *   - bool_snap0_lv:               <= 3g (grounds pivot bit, <=3 XOR on upper bits)
 *   - bool_tog_lv:                    0g (constant NOT gates on VEC28[lv])
 *   - bool_pack_mid/cx/shr12/adv_q:   0g (pure disjoint wire routing / const NOT)
 *   - bool_pre15_chk_b:              22g (sum-only single u15 + x0..x5 at [24..29])
 *   - bool_pre15_chk_dual_b:         28g (sum-only BOTH u15=0/1 + x0..x5 at [24..29])
 *   - bool_post14_chk1_b:            25g (sum-only single u14 + bok[8] + x6..x11[24..29])
 *   - bool_post14_chk_dual_pack_b:   31g (BOTH u14=0/1 + bok0/1[16..17] + x6..x11[24..29])
 *   - bool_slice1_carry_b:           57g (12x 3g BOR3/ADD3 reusing cx + 21g c0..c2!)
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
ALWAYS_INLINE u32 bool_pre15_chk_0(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>0u)&1u, x0=((o.cEL11>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>0u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>0u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>0u)&1u)&eL, aeR=((o.ne13R>>0u)&1u)&eR;
    u32 x4=((o.EL10_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>0u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>0u)&1u)&aL, xaR=((o.a98xR>>0u)&1u)&aR;
    u32 ar8=(o.AR8>>0u)&1u, al8=(o.AL8>>0u)&1u, er12=(o.ER12>>0u)&1u, el12=(o.EL12>>0u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_2(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>2u)&1u, x0=((o.cEL11>>2u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>2u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>2u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>2u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>2u)&1u)&eL, aeR=((o.ne13R>>2u)&1u)&eR;
    u32 x4=((o.EL10_cL>>2u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>2u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>2u)&1u)&aL, xaR=((o.a98xR>>2u)&1u)&aR;
    u32 ar8=(o.AR8>>2u)&1u, al8=(o.AL8>>2u)&1u, er12=(o.ER12>>2u)&1u, el12=(o.EL12>>2u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_4(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>4u)&1u, x0=((o.cEL11>>4u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>4u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>4u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>4u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>4u)&1u)&eL, aeR=((o.ne13R>>4u)&1u)&eR;
    u32 x4=((o.EL10_cL>>4u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>4u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>4u)&1u)&aL, xaR=((o.a98xR>>4u)&1u)&aR;
    u32 ar8=(o.AR8>>4u)&1u, al8=(o.AL8>>4u)&1u, er12=(o.ER12>>4u)&1u, el12=(o.EL12>>4u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_12(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>12u)&1u, x0=((o.cEL11>>12u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>12u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>12u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>12u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>12u)&1u)&eL, aeR=((o.ne13R>>12u)&1u)&eR;
    u32 x4=((o.EL10_cL>>12u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>12u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>12u)&1u)&aL, xaR=((o.a98xR>>12u)&1u)&aR;
    u32 ar8=(o.AR8>>12u)&1u, al8=(o.AL8>>12u)&1u, er12=(o.ER12>>12u)&1u, el12=(o.EL12>>12u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_14(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>14u)&1u, x0=((o.cEL11>>14u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>14u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>14u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>14u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>14u)&1u)&eL, aeR=((o.ne13R>>14u)&1u)&eR;
    u32 x4=((o.EL10_cL>>14u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>14u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>14u)&1u)&aL, xaR=((o.a98xR>>14u)&1u)&aR;
    u32 ar8=(o.AR8>>14u)&1u, al8=(o.AL8>>14u)&1u, er12=(o.ER12>>14u)&1u, el12=(o.EL12>>14u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_15(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>15u)&1u, x0=((o.cEL11>>15u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>15u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>15u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>15u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>15u)&1u)&eL, aeR=((o.ne13R>>15u)&1u)&eR;
    u32 x4=((o.EL10_cL>>15u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>15u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>15u)&1u)&aL, xaR=((o.a98xR>>15u)&1u)&aR;
    u32 ar8=(o.AR8>>15u)&1u, al8=(o.AL8>>15u)&1u, er12=(o.ER12>>15u)&1u, el12=(o.EL12>>15u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_16(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>16u)&1u, x0=((o.cEL11>>16u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>16u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>16u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>16u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>16u)&1u)&eL, aeR=((o.ne13R>>16u)&1u)&eR;
    u32 x4=((o.EL10_cL>>16u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>16u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>16u)&1u)&aL, xaR=((o.a98xR>>16u)&1u)&aR;
    u32 ar8=(o.AR8>>16u)&1u, al8=(o.AL8>>16u)&1u, er12=(o.ER12>>16u)&1u, el12=(o.EL12>>16u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_17(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>17u)&1u, x0=((o.cEL11>>17u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>17u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>17u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>17u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>17u)&1u)&eL, aeR=((o.ne13R>>17u)&1u)&eR;
    u32 x4=((o.EL10_cL>>17u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>17u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>17u)&1u)&aL, xaR=((o.a98xR>>17u)&1u)&aR;
    u32 ar8=(o.AR8>>17u)&1u, al8=(o.AL8>>17u)&1u, er12=(o.ER12>>17u)&1u, el12=(o.EL12>>17u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_19(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>19u)&1u, x0=((o.cEL11>>19u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>19u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>19u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>19u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>19u)&1u)&eL, aeR=((o.ne13R>>19u)&1u)&eR;
    u32 x4=((o.EL10_cL>>19u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>19u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>19u)&1u)&aL, xaR=((o.a98xR>>19u)&1u)&aR;
    u32 ar8=(o.AR8>>19u)&1u, al8=(o.AL8>>19u)&1u, er12=(o.ER12>>19u)&1u, el12=(o.EL12>>19u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_20(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>20u)&1u, x0=((o.cEL11>>20u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>20u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>20u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>20u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>20u)&1u)&eL, aeR=((o.ne13R>>20u)&1u)&eR;
    u32 x4=((o.EL10_cL>>20u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>20u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>20u)&1u)&aL, xaR=((o.a98xR>>20u)&1u)&aR;
    u32 ar8=(o.AR8>>20u)&1u, al8=(o.AL8>>20u)&1u, er12=(o.ER12>>20u)&1u, el12=(o.EL12>>20u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_21(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>21u)&1u, x0=((o.cEL11>>21u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>21u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>21u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>21u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>21u)&1u)&eL, aeR=((o.ne13R>>21u)&1u)&eR;
    u32 x4=((o.EL10_cL>>21u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>21u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>21u)&1u)&aL, xaR=((o.a98xR>>21u)&1u)&aR;
    u32 ar8=(o.AR8>>21u)&1u, al8=(o.AL8>>21u)&1u, er12=(o.ER12>>21u)&1u, el12=(o.EL12>>21u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_23(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>23u)&1u, x0=((o.cEL11>>23u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>23u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>23u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>23u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>23u)&1u)&eL, aeR=((o.ne13R>>23u)&1u)&eR;
    u32 x4=((o.EL10_cL>>23u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>23u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>23u)&1u)&aL, xaR=((o.a98xR>>23u)&1u)&aR;
    u32 ar8=(o.AR8>>23u)&1u, al8=(o.AL8>>23u)&1u, er12=(o.ER12>>23u)&1u, el12=(o.EL12>>23u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_25(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>25u)&1u, x0=((o.cEL11>>25u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>25u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>25u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>25u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>25u)&1u)&eL, aeR=((o.ne13R>>25u)&1u)&eR;
    u32 x4=((o.EL10_cL>>25u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>25u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>25u)&1u)&aL, xaR=((o.a98xR>>25u)&1u)&aR;
    u32 ar8=(o.AR8>>25u)&1u, al8=(o.AL8>>25u)&1u, er12=(o.ER12>>25u)&1u, el12=(o.EL12>>25u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_26(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>26u)&1u, x0=((o.cEL11>>26u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>26u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>26u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>26u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>26u)&1u)&eL, aeR=((o.ne13R>>26u)&1u)&eR;
    u32 x4=((o.EL10_cL>>26u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>26u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>26u)&1u)&aL, xaR=((o.a98xR>>26u)&1u)&aR;
    u32 ar8=(o.AR8>>26u)&1u, al8=(o.AL8>>26u)&1u, er12=(o.ER12>>26u)&1u, el12=(o.EL12>>26u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_27(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>27u)&1u, x0=((o.cEL11>>27u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>27u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>27u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>27u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>27u)&1u)&eL, aeR=((o.ne13R>>27u)&1u)&eR;
    u32 x4=((o.EL10_cL>>27u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>27u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>27u)&1u)&aL, xaR=((o.a98xR>>27u)&1u)&aR;
    u32 ar8=(o.AR8>>27u)&1u, al8=(o.AL8>>27u)&1u, er12=(o.ER12>>27u)&1u, el12=(o.EL12>>27u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_28(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>28u)&1u, x0=((o.cEL11>>28u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>28u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>28u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>28u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>28u)&1u)&eL, aeR=((o.ne13R>>28u)&1u)&eR;
    u32 x4=((o.EL10_cL>>28u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>28u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>28u)&1u)&aL, xaR=((o.a98xR>>28u)&1u)&aR;
    u32 ar8=(o.AR8>>28u)&1u, al8=(o.AL8>>28u)&1u, er12=(o.ER12>>28u)&1u, el12=(o.EL12>>28u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_29(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>29u)&1u, x0=((o.cEL11>>29u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>29u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>29u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>29u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>29u)&1u)&eL, aeR=((o.ne13R>>29u)&1u)&eR;
    u32 x4=((o.EL10_cL>>29u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>29u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>29u)&1u)&aL, xaR=((o.a98xR>>29u)&1u)&aR;
    u32 ar8=(o.AR8>>29u)&1u, al8=(o.AL8>>29u)&1u, er12=(o.ER12>>29u)&1u, el12=(o.EL12>>29u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_31(r41v5_outer_t o, u32 cs, u32 w15) {
    u32 u=(w15>>31u)&1u, x0=((o.cEL11>>31u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>31u)&1u)^((cs>>1u)&1u);
    u32 x2=((o.cAL7>>31u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>31u)&1u)^((cs>>3u)&1u);
    u32 eL=x0^u, eR=x1^u, aL=x2^u, aR=x3^u;
    u32 aeL=((o.ne13L>>31u)&1u)&eL, aeR=((o.ne13R>>31u)&1u)&eR;
    u32 x4=((o.EL10_cL>>31u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>31u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
    u32 xaL=((o.a98xL>>31u)&1u)&aL, xaR=((o.a98xR>>31u)&1u)&aR;
    u32 ar8=(o.AR8>>31u)&1u, al8=(o.AL8>>31u)&1u, er12=(o.ER12>>31u)&1u, el12=(o.EL12>>31u)&1u;
    return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_0(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>0u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>0u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>0u)&1u, nR=(o.ne13R>>0u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>0u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>0u)&1u, axR=(o.a98xR>>0u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>0u)&1u, al8=(o.AL8>>0u)&1u, er12=(o.ER12>>0u)&1u, el12=(o.EL12>>0u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_1(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>1u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>1u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>1u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>1u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>1u)&1u, nR=(o.ne13R>>1u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>1u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>1u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>1u)&1u, axR=(o.a98xR>>1u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>1u)&1u, al8=(o.AL8>>1u)&1u, er12=(o.ER12>>1u)&1u, el12=(o.EL12>>1u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_3(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>3u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>3u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>3u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>3u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>3u)&1u, nR=(o.ne13R>>3u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>3u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>3u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>3u)&1u, axR=(o.a98xR>>3u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>3u)&1u, al8=(o.AL8>>3u)&1u, er12=(o.ER12>>3u)&1u, el12=(o.EL12>>3u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_5(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>5u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>5u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>5u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>5u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>5u)&1u, nR=(o.ne13R>>5u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>5u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>5u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>5u)&1u, axR=(o.a98xR>>5u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>5u)&1u, al8=(o.AL8>>5u)&1u, er12=(o.ER12>>5u)&1u, el12=(o.EL12>>5u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_6(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>6u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>6u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>6u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>6u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>6u)&1u, nR=(o.ne13R>>6u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>6u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>6u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>6u)&1u, axR=(o.a98xR>>6u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>6u)&1u, al8=(o.AL8>>6u)&1u, er12=(o.ER12>>6u)&1u, el12=(o.EL12>>6u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_7(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>7u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>7u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>7u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>7u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>7u)&1u, nR=(o.ne13R>>7u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>7u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>7u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>7u)&1u, axR=(o.a98xR>>7u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>7u)&1u, al8=(o.AL8>>7u)&1u, er12=(o.ER12>>7u)&1u, el12=(o.EL12>>7u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_8(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>8u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>8u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>8u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>8u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>8u)&1u, nR=(o.ne13R>>8u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>8u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>8u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>8u)&1u, axR=(o.a98xR>>8u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>8u)&1u, al8=(o.AL8>>8u)&1u, er12=(o.ER12>>8u)&1u, el12=(o.EL12>>8u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_9(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>9u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>9u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>9u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>9u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>9u)&1u, nR=(o.ne13R>>9u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>9u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>9u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>9u)&1u, axR=(o.a98xR>>9u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>9u)&1u, al8=(o.AL8>>9u)&1u, er12=(o.ER12>>9u)&1u, el12=(o.EL12>>9u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_10(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>10u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>10u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>10u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>10u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>10u)&1u, nR=(o.ne13R>>10u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>10u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>10u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>10u)&1u, axR=(o.a98xR>>10u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>10u)&1u, al8=(o.AL8>>10u)&1u, er12=(o.ER12>>10u)&1u, el12=(o.EL12>>10u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_11(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>11u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>11u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>11u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>11u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>11u)&1u, nR=(o.ne13R>>11u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>11u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>11u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>11u)&1u, axR=(o.a98xR>>11u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>11u)&1u, al8=(o.AL8>>11u)&1u, er12=(o.ER12>>11u)&1u, el12=(o.EL12>>11u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_13(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>13u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>13u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>13u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>13u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>13u)&1u, nR=(o.ne13R>>13u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>13u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>13u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>13u)&1u, axR=(o.a98xR>>13u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>13u)&1u, al8=(o.AL8>>13u)&1u, er12=(o.ER12>>13u)&1u, el12=(o.EL12>>13u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_18(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>18u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>18u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>18u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>18u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>18u)&1u, nR=(o.ne13R>>18u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>18u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>18u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>18u)&1u, axR=(o.a98xR>>18u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>18u)&1u, al8=(o.AL8>>18u)&1u, er12=(o.ER12>>18u)&1u, el12=(o.EL12>>18u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_22(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>22u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>22u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>22u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>22u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>22u)&1u, nR=(o.ne13R>>22u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>22u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>22u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>22u)&1u, axR=(o.a98xR>>22u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>22u)&1u, al8=(o.AL8>>22u)&1u, er12=(o.ER12>>22u)&1u, el12=(o.EL12>>22u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_24(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>24u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>24u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>24u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>24u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>24u)&1u, nR=(o.ne13R>>24u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>24u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>24u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>24u)&1u, axR=(o.a98xR>>24u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>24u)&1u, al8=(o.AL8>>24u)&1u, er12=(o.ER12>>24u)&1u, el12=(o.EL12>>24u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_pre15_chk_dual_30(r41v5_outer_t o, u32 cs) {
    u32 x0=((o.cEL11>>30u)&1u)^((cs>>0u)&1u), x1=((o.cER11>>30u)&1u)^((cs>>1u)&1u), x2=((o.cAL7>>30u)&1u)^((cs>>2u)&1u), x3=((o.cAR7>>30u)&1u)^((cs>>3u)&1u);
    u32 nL=(o.ne13L>>30u)&1u, nR=(o.ne13R>>30u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
    u32 x4=((o.EL10_cL>>30u)&1u)^((cs>>4u)&1u), x5=((o.EL10_cR>>30u)&1u)^((cs>>5u)&1u);
    u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
    u32 axL=(o.a98xL>>30u)&1u, axR=(o.a98xR>>30u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
    u32 ar8=(o.AR8>>30u)&1u, al8=(o.AL8>>30u)&1u, er12=(o.ER12>>30u)&1u, el12=(o.EL12>>30u)&1u, mRx0=ar8^x3, mLx0=al8^x2;
    u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
    u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
    return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_0(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>0u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>0u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>0u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>0u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>0u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>0u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_4(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>4u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>4u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>4u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>4u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>4u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>4u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_5(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>5u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>5u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>5u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>5u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>5u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>5u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_7(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>7u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>7u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>7u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>7u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>7u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>7u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_8(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>8u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>8u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>8u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>8u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>8u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>8u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_9(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>9u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>9u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>9u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>9u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>9u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>9u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_11(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>11u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>11u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>11u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>11u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>11u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>11u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_14(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>14u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>14u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>14u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>14u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>14u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>14u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_15(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>15u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>15u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>15u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>15u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>15u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>15u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_18(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>18u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>18u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>18u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>18u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>18u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>18u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_19(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>19u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>19u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>19u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>19u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>19u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>19u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_20(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>20u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>20u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>20u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>20u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>20u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>20u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_22(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>22u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>22u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>22u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>22u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>22u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>22u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_23(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>23u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>23u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>23u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>23u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>23u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>23u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_24(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>24u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>24u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>24u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>24u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>24u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>24u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_25(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>25u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>25u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>25u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>25u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>25u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>25u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_26(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>26u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>26u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>26u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>26u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>26u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>26u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_29(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>29u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>29u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>29u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>29u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>29u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>29u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_30(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>30u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>30u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>30u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>30u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>30u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>30u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk1_31(r41v5_outer_t o, u32 cs, u32 p, u32 w14) {
    u32 u=(w14>>31u)&1u, x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u), eL=x6^u, eR=x7^u;
    u32 x8=eL^((o.bA6L>>31u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=eR^((o.bA6R>>31u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
    u32 chR=((p>>10u)&1u)^((((o.ER12>>31u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL12>>31u)&1u)^1u)&eL);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>31u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
    return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_0(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>0u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>0u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>0u)&1u, el12=(o.EL12>>0u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>0u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_1(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>1u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>1u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>1u)&1u, el12=(o.EL12>>1u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>1u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_2(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>2u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>2u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>2u)&1u, el12=(o.EL12>>2u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>2u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_3(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>3u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>3u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>3u)&1u, el12=(o.EL12>>3u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>3u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_6(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>6u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>6u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>6u)&1u, el12=(o.EL12>>6u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>6u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_10(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>10u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>10u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>10u)&1u, el12=(o.EL12>>10u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>10u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_12(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>12u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>12u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>12u)&1u, el12=(o.EL12>>12u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>12u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_13(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>13u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>13u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>13u)&1u, el12=(o.EL12>>13u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>13u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_16(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>16u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>16u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>16u)&1u, el12=(o.EL12>>16u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>16u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_17(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>17u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>17u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>17u)&1u, el12=(o.EL12>>17u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>17u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_21(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>21u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>21u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>21u)&1u, el12=(o.EL12>>21u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>21u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_27(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>27u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>27u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>27u)&1u, el12=(o.EL12>>27u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>27u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_post14_chk_dual_pack_28(r41v5_outer_t o, u32 cs, u32 p) {
    u32 x6=((p>>2u)&1u)^((cs>>6u)&1u), x7=((p>>3u)&1u)^((cs>>7u)&1u);
    u32 x8=x6^((o.bA6L>>28u)&1u), tL=x8^((cs>>8u)&1u), x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u);
    u32 x10=x7^((o.bA6R>>28u)&1u), tR=x10^((cs>>10u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
    u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er12=(o.ER12>>28u)&1u, el12=(o.EL12>>28u)&1u;
    u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er12^1u)&x7), chL=((p>>11u)&1u)^((el12^1u)&x6);
    u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs14>>28u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er12^el12);
    u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
    u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
    return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(x6<<24u)|(x7<<25u)|(x8<<26u)|(x9<<27u)|(x10<<28u)|(x11<<29u); }

ALWAYS_INLINE u32 bool_slice1_carry_0(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>0u)&1u, u14=(w14>>0u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>0u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>0u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>0u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_1(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>1u)&1u, u14=(w14>>1u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>1u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>1u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>1u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_2(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>2u)&1u, u14=(w14>>2u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>2u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>2u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>2u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_3(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>3u)&1u, u14=(w14>>3u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>3u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>3u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>3u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_4(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>4u)&1u, u14=(w14>>4u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>4u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>4u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>4u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_5(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>5u)&1u, u14=(w14>>5u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>5u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>5u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>5u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_6(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>6u)&1u, u14=(w14>>6u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>6u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>6u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>6u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_7(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>7u)&1u, u14=(w14>>7u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>7u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>7u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>7u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_8(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>8u)&1u, u14=(w14>>8u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>8u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>8u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>8u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_9(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>9u)&1u, u14=(w14>>9u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>9u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>9u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>9u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_10(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>10u)&1u, u14=(w14>>10u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>10u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>10u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>10u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_11(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>11u)&1u, u14=(w14>>11u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>11u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>11u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>11u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_12(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>12u)&1u, u14=(w14>>12u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>12u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>12u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>12u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_13(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>13u)&1u, u14=(w14>>13u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>13u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>13u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>13u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_14(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>14u)&1u, u14=(w14>>14u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>14u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>14u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>14u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_15(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>15u)&1u, u14=(w14>>15u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>15u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>15u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>15u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_16(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>16u)&1u, u14=(w14>>16u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>16u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>16u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>16u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_17(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>17u)&1u, u14=(w14>>17u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>17u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>17u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>17u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_18(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>18u)&1u, u14=(w14>>18u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>18u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>18u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>18u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_19(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>19u)&1u, u14=(w14>>19u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>19u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>19u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>19u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_20(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>20u)&1u, u14=(w14>>20u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>20u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>20u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>20u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_21(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>21u)&1u, u14=(w14>>21u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>21u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>21u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>21u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_22(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>22u)&1u, u14=(w14>>22u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>22u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>22u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>22u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_23(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>23u)&1u, u14=(w14>>23u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>23u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>23u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>23u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_24(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>24u)&1u, u14=(w14>>24u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>24u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>24u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>24u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_25(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>25u)&1u, u14=(w14>>25u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>25u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>25u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>25u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_26(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>26u)&1u, u14=(w14>>26u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>26u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>26u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>26u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_27(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>27u)&1u, u14=(w14>>27u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>27u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>27u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>27u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_28(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>28u)&1u, u14=(w14>>28u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>28u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>28u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>28u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_29(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>29u)&1u, u14=(w14>>29u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>29u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>29u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>29u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

ALWAYS_INLINE u32 bool_slice1_carry_30(r41v5_outer_t o, u32 cm, u32 cx, u32 w14, u32 w15) {
    u32 u15=(w15>>30u)&1u, u14=(w14>>30u)&1u;
    u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15);
    u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
    u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
    u32 b6=BOR3((cm>>6u)&1u,(cx>>6u)&1u,u14), b7=BOR3((cm>>7u)&1u,(cx>>7u)&1u,u14);
    u32 b8=ADD3((cm>>21u)&1u,(o.bA6L>>30u)&1u,(cx>>8u)&1u,(cm>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
    u32 b10=ADD3((cm>>22u)&1u,(o.bA6R>>30u)&1u,(cx>>10u)&1u,(cm>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
    u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
    u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), c1_=MAJ1(s0_,chR^1u,((o.rhs14>>30u)&1u)^1u);
    u32 x1=c0_^c1_, sc=x1^c0, cc2=(c0_&c1_)|(x1&c0), nc0=c1^sc, h1=c1&sc, u2=c2|h1, nc1=u2^cc2, nc2=u2&cc2;
    return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }

#undef MAJ1
#undef BOR3
#undef ADD3

#undef SUB1_32
#undef FA_32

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

ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu;
    u32 g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu;
    u32 t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u);
    u32 t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32;
    u32 act = (E_lanes & ~p_odd32) | is_O;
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

ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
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
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = (~t2 & ~t1) & 0xFFFFu, m01 = (~t2 & t1) & 0xFFFFu;
    u32 m10 = ( t2 & ~t1) & 0xFFFFu, m11 = ( t2 & t1) & 0xFFFFu;
    u32 c0 = (~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2 = (~p_odd) & mid;
    u32 c1 =   p_odd  & mid;
    u32 c3 =   p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
           | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    for (u32 b = 0u; b < 32u; b++) st = bw_step1(st);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift u64 SWAR + exact adjoint extractor writing directly to g_r12_r11_union[bank_off..] (0 ptr writes!) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 bank_off, u32 out_cap, u32 d_max, u32 max_iters) {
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
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                            C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rotr1(a1_mb_w); a1_mx_w = rotr1(a1_mx_w);
        a2_mb_w = rotr1(a2_mb_w); a2_mx_w = rotr1(a2_mx_w);
        e1_cb_w = rotr1(e1_cb_w); e1_ce_w = rotr1(e1_ce_w);
        e2_cb_w = rotr1(e2_cb_w); e2_ce_w = rotr1(e2_ce_w);
        ca1_w = rotr1(ca1_w); ca2_w = rotr1(ca2_w);
        ce1_w = rotr1(ce1_w); ce2_w = rotr1(ce2_w); rhs_w = rotr1(rhs_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rotl1(a1_mb_w); a1_mx_w = rotl1(a1_mx_w);
        a2_mb_w = rotl1(a2_mb_w); a2_mx_w = rotl1(a2_mx_w);
        e1_cb_w = rotl1(e1_cb_w); e1_ce_w = rotl1(e1_ce_w);
        e2_cb_w = rotl1(e2_cb_w); e2_ce_w = rotl1(e2_ce_w);
        ca1_w = rotl1(ca1_w); ca2_w = rotl1(ca2_w);
        ce1_w = rotl1(ce1_w); ce2_w = rotl1(ce2_w); rhs_w = rotl1(rhs_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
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
            if (fmode == 12u) {
                ok = (((ds0_add(w, RING_DW12) + RING_DW11) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) g_r12_r11_union[bank_off + cnt++].v = w;
            sp--;
            acc <<= 1u;
            a1_mb_w = rotl1(a1_mb_w); a1_mx_w = rotl1(a1_mx_w);
            a2_mb_w = rotl1(a2_mb_w); a2_mx_w = rotl1(a2_mx_w);
            e1_cb_w = rotl1(e1_cb_w); e1_ce_w = rotl1(e1_ce_w);
            e2_cb_w = rotl1(e2_cb_w); e2_ce_w = rotl1(e2_ce_w);
            ca1_w = rotl1(ca1_w); ca2_w = rotl1(ca2_w);
            ce1_w = rotl1(ce1_w); ce2_w = rotl1(ce2_w); rhs_w = rotl1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rotl1(a1_mb_w); a1_mx_w = rotl1(a1_mx_w);
                a2_mb_w = rotl1(a2_mb_w); a2_mx_w = rotl1(a2_mx_w);
                e1_cb_w = rotl1(e1_cb_w); e1_ce_w = rotl1(e1_ce_w);
                e2_cb_w = rotl1(e2_cb_w); e2_ce_w = rotl1(e2_ce_w);
                ca1_w = rotl1(ca1_w); ca2_w = rotl1(ca2_w);
                ce1_w = rotl1(ce1_w); ce2_w = rotl1(ce2_w); rhs_w = rotl1(rhs_w);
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
                a1_mb_w = rotr1(a1_mb_w); a1_mx_w = rotr1(a1_mx_w);
                a2_mb_w = rotr1(a2_mb_w); a2_mx_w = rotr1(a2_mx_w);
                e1_cb_w = rotr1(e1_cb_w); e1_ce_w = rotr1(e1_ce_w);
                e2_cb_w = rotr1(e2_cb_w); e2_ce_w = rotr1(e2_ce_w);
                ca1_w = rotr1(ca1_w); ca2_w = rotr1(ca2_w);
                ce1_w = rotr1(ce1_w); ce2_w = rotr1(ce2_w); rhs_w = rotr1(rhs_w);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

LOCAL_NOINLINE root1_t solve_r10_cheq_f10(u32 er8, u32 er7, u32 el8, u32 el7, u32 ce6r_md10, u32 ce6l, u32 rhs10, u32 y10) {
    u32 ce1_w = ce6l, ce2_w = ce6r_md10, rhs_w = rhs10;
    u32 ec1 = el8 & el7, ee1 = ~el8, ec2 = er8 & er7, ee2 = ~er8;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = 1u;
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;
    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_R10_DFS_ITERS && sp <= 32u && vis < P1_R10_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w10 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w10, RING_DW10) - y10) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w10; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if ((sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

LOCAL_NOINLINE u32 count_cheq2_exists(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) g_f7_reach[(b << 4u) | s].v = 0u;
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 be1 = ce1_w & 1u, be2 = ce2_w & 1u, br = rhs_w & 1u, rm = msk_w & 1u;
        u32 c1b = ec1 & 1u, c1e = ee1 & 1u, c2b = ec2 & 1u, c2e = ee2 & 1u;
        u32 any_nxt = 0u;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if (!rm || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                        any_nxt = 1u;
                    }
                }
            }
        }
        if (!any_nxt) return 0u;
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    return 1u;
}

LOCAL_NOINLINE root1_t solve_cheq2_f7(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7, u32 dW7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = (u8)(msk_w & 1u);
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;

    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_W7_DFS_ITERS && sp <= 32u && vis < P1_W7_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w7 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w7, dW7) + RING_DW15) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w7; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Exact iterative multi-root Stage-3 solver writing directly to g_s3_w9_w8_union[bank_off..] (0 ptr writes!) */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, u32 bank_off, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b].v = (u8)(dw_sh & 1u);
        g_s3_k_lo[b].v  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            g_s3_chd[b].v   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            g_s3_s0L_b[b].v = (u8)((wl7 ^ wl3) & 1u);
            g_s3_s0R_b[b].v = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) {
                u32 idx = (b << 3u) | s;
                g_s3_dp[idx].v = 0u; g_s3_valid[idx].v = 0u;
            }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        g_s3_dp[init_s].v = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            g_s3_dp[((b + 1u) << 3u) | ns].v = 1u;
                        }
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) g_s3_valid[(11u << 3u) | s].v = g_s3_dp[(11u << 3u) | s].v;
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            if (g_s3_valid[((b + 1u) << 3u) | ns].v) g_s3_valid[(b << 3u) | s].v = 1u;
                        }
                    }
                }
            }
        }
        if (g_s3_valid[init_s].v) {
            u32 sp = 0u;
            g_s3_stk_st[0].v = (u8)init_s; g_s3_stk_u[0].v = 0u; g_s3_stk_acc[0].v = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; tot_it++) {
                if (sp == 11u) {
                    tot_leaves++;
                    u32 hi11 = g_s3_stk_acc[11].v >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt && n_found < out_cap) {
                            g_s3_w9_w8_union[bank_off + n_found++].v = w;
                        }
                    }
                    sp--; continue;
                }
                u32 wb = (u32)g_s3_stk_u[sp].v;
                if (wb >= 2u) { sp--; continue; }
                g_s3_stk_u[sp].v = (u8)(wb + 1u);
                u32 b = sp, s = (u32)g_s3_stk_st[sp].v;
                u32 cw = (s >> 2u) & 1u;
                u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                u32 chb = (u32)g_s3_chd[b].v;
                u32 sum_u = 6u + (s & 3u) + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v
                          + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    if (g_s3_valid[((b + 1u) << 3u) | ns].v) {
                        u32 prev_acc = g_s3_stk_acc[sp].v;
                        sp++;
                        g_s3_stk_st[sp].v = (u8)ns; g_s3_stk_u[sp].v = 0u;
                        g_s3_stk_acc[sp].v = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return n_found;
}

/* Value-returning R=41 Phase-1 core verifier supporting arbitrary unpinned WL.w[15] in F_15_joint (0 ptr writes!) */
LOCAL_NOINLINE ver41_res_t verify_phase1_core_r41(state8_t S5, blk16_t WL, blk16_t WR) {
    ver41_res_t res; res.ok = 0u; res.cv1_0 = 0u;
    u32 La=S5.w[0], Lb=S5.w[1], Lc=S5.w[2], Ld=S5.w[3], Le=S5.w[4], Lf=S5.w[5], Lg=S5.w[6], Lh=S5.w[7];
    u32 Ra=S5.w[0], Rb=S5.w[1], Rc=S5.w[2], Rd=S5.w[3], Re=S5.w[4], Rf=S5.w[5], Rg=S5.w[6], Rh=S5.w[7];
#define V41_STEP(rk, wl, wr) do { \
        SHA256_RND(La,Lb,Lc,Ld,Le,Lf,Lg,Lh, (wl), rk); \
        SHA256_RND(Ra,Rb,Rc,Rd,Re,Rf,Rg,Rh, (wr), rk); \
    } while (0)
    V41_STEP(K41_5,  WL.w[5],  WR.w[5]);  V41_STEP(K41_6,  WL.w[6],  WR.w[6]);  V41_STEP(K41_7,  WL.w[7],  WR.w[7]);
    V41_STEP(K41_8,  WL.w[8],  WR.w[8]);  V41_STEP(K41_9,  WL.w[9],  WR.w[9]);  V41_STEP(K41_10, WL.w[10], WR.w[10]);
    V41_STEP(K41_11, WL.w[11], WR.w[11]); V41_STEP(K41_12, WL.w[12], WR.w[12]); V41_STEP(K41_13, WL.w[13], WR.w[13]);
    V41_STEP(K41_14, WL.w[14], WR.w[14]); V41_STEP(K41_15, WL.w[15], WR.w[15]);
    V41_STEP(K41_16, RING_W16_L, RING_W16_L + RING_DW16);
    V41_STEP(K41_17, RING_W17_REF, RING_W17_REF + B31_DK);
#undef V41_STEP

    u32 bad = 0u;
    bad |= (La ^ Ra) | (Lb ^ Rb) | (Le ^ Re);
    bad |= ((La & CORE_XA) ^ RING_APM) | ((Lb & CORE_XA) ^ RING_APM);
    bad |= ((Le & CORE_ME4) ^ CORE_VE4);
    bad |= ((Lc & CORE_M_A19) ^ CORE_A1_19) | ((Rc & CORE_M_A19) ^ CORE_A2_19) | ((Lc ^ Rc) ^ CORE_M_A19);
    bad |= ((Ld ^ Rd) ^ B31_DK);
    bad |= ((Lf & CORE_M_E20) ^ CORE_E1_20) | ((Rf & CORE_M_E20) ^ CORE_E2_20) | ((Lf ^ Rf) ^ CORE_M_E20);
    bad |= ((Lg & CORE_M_E19) ^ CORE_E1_19) | ((Rg & CORE_M_E19) ^ CORE_E2_19) | ((Lg ^ Rg) ^ CORE_M_E19);
    bad |= ((Lh - Rh) ^ CORE_DE18);
    bad |= ((La - RING_W17_REF) ^ RING_CA) | ((Le - RING_W17_REF) ^ RING_CE);
    bad |= ((WL.w[6] ^ WR.w[6]) & P1_R6_MASK);
    if (bad != 0u) return res;

    u32 a8 = S5.w[0], a7 = S5.w[1], a6 = S5.w[2], a5 = S5.w[3], e8 = S5.w[4], e7 = S5.w[5];
    u32 a4 = e8 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 cv1_0 = e7 - a7 + S0(a6) + MAJ(a6, a5, a4);

    u32 w2 = 0x22222222u;
    u32 w1 = RING_W17_REF - s1(WL.w[15]) - WL.w[10] - s0(w2);
    u32 w0 = RING_W16_L   - s1(WL.w[14]) - WL.w[9]  - s0(w1);
    u32 ml0=w0, mr0=w0, ml1=w1, mr1=w1, ml2=w2, mr2=w2, ml3=0x33333333u, mr3=0x33333333u, ml4=0x44444444u, mr4=0x44444444u;
    u32 ml5=WL.w[5], mr5=WR.w[5], ml6=WL.w[6], mr6=WR.w[6], ml7=WL.w[7], mr7=WR.w[7], ml8=WL.w[8], mr8=WR.w[8];
    u32 ml9=WL.w[9], mr9=WR.w[9], ml10=WL.w[10], mr10=WR.w[10], ml11=WL.w[11], mr11=WR.w[11], ml12=WL.w[12], mr12=WR.w[12];
    u32 ml13=WL.w[13], mr13=WR.w[13], ml14=WL.w[14], mr14=WR.w[14], ml15=WL.w[15], mr15=WR.w[15];
    u32 ml16=s1(ml14)+ml9 +s0(ml1)+ml0,  mr16=s1(mr14)+mr9 +s0(mr1)+mr0;
    u32 ml17=s1(ml15)+ml10+s0(ml2)+ml1,  mr17=s1(mr15)+mr10+s0(mr2)+mr1;
    u32 ml18=s1(ml16)+ml11+s0(ml3)+ml2,  mr18=s1(mr16)+mr11+s0(mr3)+mr2;
    u32 ml19=s1(ml17)+ml12+s0(ml4)+ml3,  mr19=s1(mr17)+mr12+s0(mr4)+mr3;
    u32 ml20=s1(ml18)+ml13+s0(ml5)+ml4,  mr20=s1(mr18)+mr13+s0(mr5)+mr4;
    u32 ml21=s1(ml19)+ml14+s0(ml6)+ml5,  mr21=s1(mr19)+mr14+s0(mr6)+mr5;
    u32 ml22=s1(ml20)+ml15+s0(ml7)+ml6,  mr22=s1(mr20)+mr15+s0(mr7)+mr6;
    u32 ml23=s1(ml21)+ml16+s0(ml8)+ml7,  mr23=s1(mr21)+mr16+s0(mr8)+mr7;
    u32 ml24=s1(ml22)+ml17+s0(ml9)+ml8,  mr24=s1(mr22)+mr17+s0(mr9)+mr8;
    u32 ml25=s1(ml23)+ml18+s0(ml10)+ml9, mr25=s1(mr23)+mr18+s0(mr10)+mr9;
    u32 ml26=s1(ml24)+ml19+s0(ml11)+ml10,mr26=s1(mr24)+mr19+s0(mr11)+mr10;
    u32 ml27=s1(ml25)+ml20+s0(ml12)+ml11,mr27=s1(mr25)+mr20+s0(mr12)+mr11;

    u32 sbad = 0u;
    u32 m21 = (WL.w[6] == WR.w[6]) ? P1_FIBER_MASK : 0u;
    sbad |= ((mr16 - ml16) ^ RING_DW16) & P1_FIBER_MASK;
    sbad |= ((mr17 - ml17) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= ((mr18 - ml18) | (mr19 - ml19) | (mr20 - ml20)) & P1_FIBER_MASK;
    sbad |= ((mr21 - ml21) | (mr22 - ml22) | (mr23 - ml23) | (mr24 - ml24) | (mr25 - ml25)) & m21;
    sbad |= ((mr26 - ml26) ^ B31_DK) & m21;
    sbad |= (mr27 - ml27) & m21;
    u32 y13 = ds0_add(WL.w[13], RING_DW13) + RING_DW12;
    u32 f13_ok = ((((y13 + IMG_DS1_0) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_1) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_2) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_3) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_4) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_5) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_6) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_7) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f13_ok) sbad |= 1u;
    sbad |= (ds0_add(WL.w[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL.w[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_L, RING_DW16) + RING_DW15) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W17_REF, B31_DK) + RING_DW16) & P1_FIBER_MASK;
    if (sbad != 0u) return res;

    res.ok = 1u;
    res.cv1_0 = cv1_0;
    return res;
}

LOCAL_NOINLINE u32 phase1_close_f13_survivor(void) {
    f13_surv_t sv = g_surv_f13;
    u32 EL10 = sv.EL10_b - sv.w14, ER10 = sv.ER10_b - sv.w14;
    u32 AL6  = EL10 - sv.T1_10_L,  AR6  = ER10 - sv.T1_10_R;
    u32 T1_9_L = sv.T1_9_Lb - MAJ(sv.AL8, sv.AL7, AL6);
    u32 T1_9_R = sv.T1_9_Rb - MAJ(sv.AR8, sv.AR7, AR6);
    u32 CE9_L  = sv.CE9_Lb  - CH(sv.EL12, sv.EL11, EL10);
    u32 CE9_R  = sv.CE9_Rb  - CH(sv.ER12, sv.ER11, ER10);

    u32 EL9 = CE9_L - sv.w13, ER9 = CE9_R - (sv.w13 + RING_DW13);
    u32 AL5 = EL9 - T1_9_L,   AR5 = ER9 - T1_9_R;
    u32 T1_8_L = sv.AL8 - S0(sv.AL7) - MAJ(sv.AL7, AL6, AL5);
    u32 T1_8_R = sv.AR8 - S0(sv.AR7) - MAJ(sv.AR7, AR6, AR5);
    u32 CE8_L  = sv.T1_12_L - S1(sv.EL11) - CH(sv.EL11, EL10, EL9) - K41_12;
    u32 CE8_R  = sv.T1_12_R - S1(sv.ER11) - CH(sv.ER11, ER10, ER9) - K41_12;

    u32 rhs12 = ((sv.AR7 - sv.AL7) - (S0(AR6) - S0(AL6))) - ((sv.T1_11_R - sv.T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
    lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
    if (!bitwave_lsb_exists_full(eq12)) return 0u;
    u32 n12 = extract_lsbeq_fiber(eq12, 12u, 0u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW9 = RING_DW16 - ds1_add(sv.w14, RING_DW14);
    u32 y10 = 0u - dW9;

    for (u32 i12 = 0u; i12 < n12 && g_win_n_eq11 < P1_CAP_EQ11 && g_win_n_s3 < P1_CAP_S3; i12++) {
        u32 w12 = g_r12_r11_union[i12].v;
        u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + RING_DW12);
        u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
        if (AL4 != AR4) continue;
        u32 T1_7_L = sv.AL7 - S0(AL6) - MAJ(AL6, AL5, AL4);
        u32 T1_7_R = sv.AR7 - S0(AR6) - MAJ(AR6, AR5, AR4);
        u32 CE7_L  = sv.T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - K41_11;
        u32 CE7_R  = sv.T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - K41_11;
        u32 rhs11  = ((AR6 - AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
        lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
        if (!bitwave_lsb_exists_full(eq11)) continue;
        g_win_n_eq11++;
        u32 n11 = extract_lsbeq_fiber(eq11, 11u, 4096u, P1_OUT_CAP_R11, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);

        for (u32 i11 = 0u; i11 < n11 && g_win_n_r10 < P1_CAP_R10 && g_win_n_s3 < P1_CAP_S3; i11++) {
            u32 w11 = g_r12_r11_union[4096u + i11].v;
            u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
            u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
            if (AL3 != AR3) continue;
            u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
            u32 T1_6_R = AR6 - S0(AR5) - MAJ(AR5, AR4, AL3);
            u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - K41_10;
            u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - K41_10;
            if ((CE6_R - CE6_L - RING_DW10) != (T1_6_R - T1_6_L)) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW5 - dW9;
            root1_t r10 = solve_r10_cheq_f10(ER8, ER7, EL8, EL7, CE6_R - RING_DW10, CE6_L, rhs10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 A2  = EL6 - T1_6_L;
            u32 CE5_L = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - K41_9;
            u32 CE5_R = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - K41_9;
            if ((CE5_R - CE5_L - dW9) != RING_DW5) continue;
            g_win_n_s3++;

            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - B31_DK;
            u32 nw9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, dW9, K9, sv.t4, 0u, P1_S3_ROOT_CAP);
            for (u32 j9 = 0u; j9 < nw9 && g_win_n_r6 < P1_CAP_R6; j9++) {
                u32 w9 = g_s3_w9_w8_union[j9].v, w9_R = w9 + dW9, dW8 = B31_DK - ds0_add(w9, dW9);
                u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R;
                if ((ER5 - EL5) != RING_DW5) continue;
                u32 rhs7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5));
                if ((rhs7 & 0x7Fu & P1_R6_MASK) != 0u) continue;
                u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, A2);
                u32 A1_s5  = EL5 - T1_5_L;
                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - K41_8;
                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - K41_8;
                if ((CE4_R - CE4_L) != dW8) continue;

                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) + RING_DW16;
                u32 nw8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u, 8u, P1_S3_ROOT_CAP);
                for (u32 j8 = 0u; j8 < nw8 && g_win_n_r6 < P1_CAP_R6; j8++) {
                    u32 w8 = g_s3_w9_w8_union[8u + j8].v, w8_R = w8 + dW8, dW7 = 0u - RING_DW16 - ds0_add(w8, dW8);
                    u32 E4 = CE4_L - w8;
                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, E4) - K41_7;
                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, E4) - K41_7;
                    if ((CE3_R - CE3_L) != dW7) continue;
                    if (!count_cheq2_exists(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7)) continue;
                    g_win_n_r6++;

                    root1_t r7 = solve_cheq2_f7(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7, dW7);
                    if (!r7.ok) continue;
                    u32 w7 = r7.w, w7_R = w7 + dW7;
                    u32 w5 = 0x04084610u, w6 = 0x55555555u;
                    u32 E3 = CE3_L - w7;
                    u32 dW6_res = rhs7 - (CH(ER5, E4, E3) - CH(EL5, E4, E3));
                    u32 w6_R = w6 + dW6_res;
                    u32 E2 = T1_6_L - S1(EL5) - CH(EL5, E4, E3) - K41_6 - w6;
                    u32 E1 = T1_5_L - S1(E4)  - CH(E4,  E3, E2) - K41_5 - w5;

                    state8_t S5;
                    S5.w[0]=AL4; S5.w[1]=AL3; S5.w[2]=A2; S5.w[3]=A1_s5;
                    S5.w[4]=E4;  S5.w[5]=E3;  S5.w[6]=E2; S5.w[7]=E1;
                    blk16_t WL, WR;
                    WL.w[0]=0u; WL.w[1]=0u; WL.w[2]=0u; WL.w[3]=0u; WL.w[4]=0u;
                    WL.w[5]=w5; WL.w[6]=w6; WL.w[7]=w7; WL.w[8]=w8; WL.w[9]=w9;
                    WL.w[10]=w10; WL.w[11]=w11; WL.w[12]=w12; WL.w[13]=sv.w13; WL.w[14]=sv.w14; WL.w[15]=sv.w15;
                    WR.w[0]=0u; WR.w[1]=0u; WR.w[2]=0u; WR.w[3]=0u; WR.w[4]=0u;
                    WR.w[5]=w5+RING_DW5; WR.w[6]=w6_R; WR.w[7]=w7_R; WR.w[8]=w8_R; WR.w[9]=w9_R;
                    WR.w[10]=w10+RING_DW10; WR.w[11]=w11+RING_DW11; WR.w[12]=w12+RING_DW12;
                    WR.w[13]=sv.w13+RING_DW13; WR.w[14]=sv.w14+RING_DW14; WR.w[15]=sv.w15+RING_DW15;
                    ver41_res_t vr = verify_phase1_core_r41(S5, WL, WR);
                    if (!vr.ok) continue;

                    u32 cv1_0 = vr.cv1_0;
                    u32 dup = 0u;
                    for (u32 m = 0u; m < g_ncores && m < R41_MAX_CORES; m++) {
                        if (g_c_CV1_0[m].v == cv1_0) dup = 1u;
                    }
                    if (!dup && g_ncores < R41_MAX_CORES) {
                        u32 idx = g_ncores;
                        g_c_CV1_0[idx].v = cv1_0;
                        g_c_A40[idx].v   = cv1_0 - IV0;
                        g_c_S5_0[idx].v  = S5.w[0]; g_c_S5_1[idx].v = S5.w[1]; g_c_S5_2[idx].v = S5.w[2]; g_c_S5_3[idx].v = S5.w[3];
                        g_c_S5_4[idx].v  = S5.w[4]; g_c_S5_5[idx].v = S5.w[5]; g_c_S5_6[idx].v = S5.w[6]; g_c_S5_7[idx].v = S5.w[7];
                        g_c_WL_5[idx].v  = WL.w[5];  g_c_WL_6[idx].v  = WL.w[6];  g_c_WL_7[idx].v  = WL.w[7];
                        g_c_WL_8[idx].v  = WL.w[8];  g_c_WL_9[idx].v  = WL.w[9];  g_c_WL_10[idx].v = WL.w[10];
                        g_c_WL_11[idx].v = WL.w[11]; g_c_WL_12[idx].v = WL.w[12]; g_c_WL_13[idx].v = WL.w[13];
                        g_c_WL_14[idx].v = WL.w[14]; g_c_W15[idx].v   = WL.w[15];
                        g_c_WR_7[idx].v  = WR.w[7];  g_c_WR_8[idx].v  = WR.w[8];  g_c_WR_9[idx].v  = WR.w[9];
                        g_ncores = idx + 1u;
                        return 1u;
                    }
                }
            }
        }
    }
    return 0u;
}



static r41v5_outer_t g_p1_o;
static u32 g_blk_AL11, g_blk_AR11;
static u32 g_blk_T1_14_L, g_blk_T1_14_R, g_blk_cEL13_b, g_blk_cER13_b, g_blk_ne16L, g_blk_ne16R;
static u32 g_blk_cT1_13_mL, g_blk_cT1_13_mR, g_blk_mx12_11_L, g_blk_mx12_11_R;
static u32 g_blk_cT1_12_bL, g_blk_cT1_12_bR;
static f13_surv_t g_surv_f13_5;
static u32 g_p1_ER14_cur, g_p1_n_f13, g_p1_blk_f13;
static u32 g_p1_q_lo, g_p1_p14_lo, g_p1_p15_lo, g_p1_ex1_lo;
static u32 g_p1_q_hi, g_p1_p14_hi, g_p1_p15_hi, g_p1_ex1_hi, g_p1_blk_eq14;

LOCAL_NOINLINE void inc_p1_q_hi(void)   { g_p1_q_hi   = bool_inc14(g_p1_q_hi); }
LOCAL_NOINLINE void inc_p1_p14_hi(void) { g_p1_p14_hi = bool_inc14(g_p1_p14_hi); }
LOCAL_NOINLINE void inc_p1_p15_hi(void) { g_p1_p15_hi = bool_inc14(g_p1_p15_hi); }
LOCAL_NOINLINE void inc_p1_ex1_hi(void) { g_p1_ex1_hi = bool_inc15(g_p1_ex1_hi); }

LOCAL_NOINLINE void eq14_leaf_v8(u32 cw14, u32 cw15) {
    if (g_p1_blk_eq14 >= P1_BLK_EQ14_CAP) return;
    g_p1_blk_eq14++;
    u32 ER14 = g_p1_ER14_cur, EL14 = ER14 + CORE_DE18;
    u32 EL13 = g_blk_cEL13_b - (g_blk_ne16L & EL14), ER13 = g_blk_cER13_b - (g_blk_ne16R & ER14);
    u32 AL10 = EL14 - g_blk_T1_14_L, AR10 = ER14 - g_blk_T1_14_R;
    u32 T1_13_L = g_blk_cT1_13_mL - (g_blk_mx12_11_L & AL10);
    u32 T1_13_R = g_blk_cT1_13_mR - (g_blk_mx12_11_R & AR10);
    u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
    u32 xL10_9 = AL10 ^ AL9, xR10_9 = AR10 ^ AR9;
    u32 T1_12_L = g_blk_cT1_12_bL - (((g_blk_AL11 ^ AL10) & xL10_9) ^ AL10);
    u32 T1_12_R = g_blk_cT1_12_bR - (((g_blk_AR11 ^ AR10) & xR10_9) ^ AR10);
    u32 T1_11_L = g_p1_o.cEL11 - g_p1_o.cAL7, T1_11_R = g_p1_o.cER11 - g_p1_o.cAR7;
    u32 T1_9_Lb = AL9 - bool_S0_64(g_p1_o.AL8), T1_9_Rb = AR9 - bool_S0_64(g_p1_o.AR8);
    u32 CE9_Lb  = T1_13_L - bool_S1_64(g_p1_o.EL12) - K41_13;
    u32 CE9_Rb  = T1_13_R - bool_S1_64(g_p1_o.ER12) - K41_13;

    u32 EL11 = g_p1_o.cEL11 - cw15, ER11 = g_p1_o.cER11 - cw15;
    u32 AL7  = g_p1_o.cAL7  - cw15, AR7  = g_p1_o.cAR7  - cw15;
    u32 EL10_b = g_p1_o.EL10_cL - (g_p1_o.ne13L & EL11), ER10_b = g_p1_o.EL10_cR - (g_p1_o.ne13R & ER11);
    u32 T1_10_cL = 0u - g_p1_o.bA6L, T1_10_cR = 0u - g_p1_o.bA6R;
    u32 T1_10_L = T1_10_cL - (g_p1_o.a98xL & AL7), T1_10_R = T1_10_cR - (g_p1_o.a98xR & AR7);
    u32 EL10 = EL10_b - cw14, ER10 = ER10_b - cw14;
    u32 AL6  = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
    u32 T1_9_L = T1_9_Lb - MAJ(g_p1_o.AL8, AL7, AL6), T1_9_R = T1_9_Rb - MAJ(g_p1_o.AR8, AR7, AR6);
    u32 CE9_L  = CE9_Lb  - CH(g_p1_o.EL12, EL11, EL10), CE9_R = CE9_Rb - CH(g_p1_o.ER12, ER11, ER10);
    u32 rhs13  = ((g_p1_o.AR8 - g_p1_o.AL8) - (bool_S0_64(AR7) - bool_S0_64(AL7)))
               - ((T1_12_R - T1_12_L) - (bool_S1_64(ER11) - bool_S1_64(EL11)) - RING_DW12);
    u32 ca1 = CE9_R - T1_9_R - RING_DW13, ca2 = CE9_L - T1_9_L;
    u32 ce1 = CE9_R - RING_DW13,          ce2 = CE9_L;
    u32 mar_b = AR7 & AR6, mar_x = AR7 ^ AR6;
    u32 mal_b = AL7 & AL6, mal_x = AL7 ^ AL6;
    u32 cer_b = ER11 & ER10, cer_e = ~ER11;
    u32 cel_b = EL11 & EL10, cel_e = ~EL11;
    u32 w13 = 0x8f387479u;
            u32 hit13 = 0u, win_w13 = 0u;
#define CHK_F13_STEP(gx) do { \
            w13 ^= (gx); \
            u32 mR = mar_b ^ (mar_x & (ca1 - w13)); \
            u32 mL = mal_b ^ (mal_x & (ca2 - w13)); \
            u32 cR = cer_b ^ (cer_e & (ce1 - w13)); \
            u32 cL = cel_b ^ (cel_e & (ce2 - w13)); \
            u32 eq = (u32)((mR + cL) == (mL + cR + rhs13)); \
            hit13 |= eq; \
            win_w13 = eq ? w13 : win_w13; \
        } while (0)
            CHK_F13_STEP(0x00000000u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00440000u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00840801u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00440000u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x40800204u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00440000u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00840801u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
            CHK_F13_STEP(0x00440000u); CHK_F13_STEP(0x00000080u); CHK_F13_STEP(0x00020801u); CHK_F13_STEP(0x00000080u);
#undef CHK_F13_STEP
    if (hit13 && g_p1_n_f13 < P1_CAP_F13 && g_p1_blk_f13 < 1u) {
        u256_t _t4r = sha256_ctr_rng_256();
        f13_surv_t sv;
        sv.AL9 = AL9; sv.AR9 = AR9; sv.AL8 = g_p1_o.AL8; sv.AR8 = g_p1_o.AR8;
        sv.AL7 = AL7; sv.AR7 = AR7; sv.EL12 = g_p1_o.EL12; sv.ER12 = g_p1_o.ER12;
        sv.EL11 = EL11; sv.ER11 = ER11;
        sv.T1_13_L = T1_13_L; sv.T1_13_R = T1_13_R;
        sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
        sv.T1_11_L = T1_11_L; sv.T1_11_R = T1_11_R;
        sv.T1_10_L = T1_10_L; sv.T1_10_R = T1_10_R;
        sv.T1_9_Lb = T1_9_Lb; sv.T1_9_Rb = T1_9_Rb;
        sv.CE9_Lb  = CE9_Lb;  sv.CE9_Rb  = CE9_Rb;
        sv.EL10_b  = EL10_b;  sv.ER10_b  = ER10_b;
        sv.w14 = cw14; sv.w15 = cw15; sv.w13 = win_w13; sv.t4 = (u32)(_t4r.w0);
        if (g_p1_n_f13 == 0u) g_surv_f13_0 = sv;
        else if (g_p1_n_f13 == 1u) g_surv_f13_1 = sv;
        else if (g_p1_n_f13 == 2u) g_surv_f13_2 = sv;
        else if (g_p1_n_f13 == 3u) g_surv_f13_3 = sv;
        else if (g_p1_n_f13 == 4u) g_surv_f13_4 = sv;
        else g_surv_f13_5 = sv;
        g_p1_n_f13++;
        g_p1_blk_f13++;
    }
}

LOCAL_NOINLINE void dfs_v3_21(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_29(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_30(g_p1_o, cs);
    u32 cw15 = bool_snap0_27(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_30(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_30(g_p1_o, cm, cx, w14, cw15);
                u32 px0  = bool_pre15_chk_31(g_p1_o, csx0, cw15);
                u32 qx0  = bool_post14_chk1_31(g_p1_o, csx0, px0, w14);
                if ((qx0 >> 8u) & 1u) {
                    eq14_leaf_v8(w14, cw15);
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_27(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_20(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_27(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_28(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_28(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_26(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_28(g_p1_o, cm, cx, cw14, w15);
                u32 px0  = bool_pre15_chk_29(g_p1_o, csx0, w15);
                u32 qx0  = bool_post14_chk1_29(g_p1_o, csx0, px0, cw14);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    dfs_v3_21(mx0, xx0, cw14, w15);
                }
            }
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_26(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_19(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_26(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_27(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_27(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_25(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_20(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_25(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_18(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_23(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_24(g_p1_o, cs);
    u32 cw15 = bool_snap0_24(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_24(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_24(g_p1_o, cm, cx, w14, cw15);
                u32 px0  = bool_pre15_chk_25(g_p1_o, csx0, cw15);
                u32 qx0  = bool_post14_chk1_25(g_p1_o, csx0, px0, w14);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                        g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                        if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                        u32 csx1 = bool_slice1_carry_25(g_p1_o, mx0, xx0, w14, cw15);
                        u32 px1  = bool_pre15_chk_26(g_p1_o, csx1, cw15);
                        u32 qx1  = bool_post14_chk1_26(g_p1_o, csx1, px1, w14);
                        if ((qx1 >> 8u) & 1u) {
                            u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                            u32 xx1 = bool_pack_cx(px1, qx1);
                            dfs_v3_19(mx1, xx1, w14, cw15);
                        }
                    }
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_24(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_17(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_21(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_22(g_p1_o, cs);
    u32 cw15 = bool_snap0_23(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_22(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_22(g_p1_o, cm, cx, w14, cw15);
                u32 px0  = bool_pre15_chk_23(g_p1_o, csx0, cw15);
                u32 qx0  = bool_post14_chk1_23(g_p1_o, csx0, px0, w14);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    dfs_v3_18(mx0, xx0, w14, cw15);
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_23(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_16(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_20(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_21(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_21(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_22(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_17(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_22(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_15(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_17(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_18(g_p1_o, cs);
    u32 cw15 = bool_snap0_21(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_18(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 csx0 = bool_slice1_carry_18(g_p1_o, cm, cx, w14, cw15);
                u32 px0  = bool_pre15_chk_19(g_p1_o, csx0, cw15);
                u32 qx0  = bool_post14_chk1_19(g_p1_o, csx0, px0, w14);
                if ((qx0 >> 8u) & 1u) {
                    u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                    u32 xx0 = bool_pack_cx(px0, qx0);
                    if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                        g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                        if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                        u32 csx1 = bool_slice1_carry_19(g_p1_o, mx0, xx0, w14, cw15);
                        u32 px1  = bool_pre15_chk_20(g_p1_o, csx1, cw15);
                        u32 qx1  = bool_post14_chk1_20(g_p1_o, csx1, px1, w14);
                        if ((qx1 >> 8u) & 1u) {
                            u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                            u32 xx1 = bool_pack_cx(px1, qx1);
                            dfs_v3_16(mx1, xx1, w14, cw15);
                        }
                    }
                }
            }
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_21(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_14(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_16(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_17(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_17(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_20(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_15(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_20(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_13(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_15(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_16(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_16(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_19(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_14(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_19(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_12(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_12(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_13(g_p1_o, cs);
    u32 cw15 = bool_snap0_18(w15);
    u32 cw14_0 = bool_snap0_17(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_13(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                    g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                    if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                    u32 csx0 = bool_slice1_carry_13(g_p1_o, cm, cx, cw14, cw15);
                    u32 px0  = bool_pre15_chk_14(g_p1_o, csx0, cw15);
                    u32 qx0  = bool_post14_chk1_14(g_p1_o, csx0, px0, cw14);
                    if ((qx0 >> 8u) & 1u) {
                        u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                        u32 xx0 = bool_pack_cx(px0, qx0);
                        if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                            g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                            if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                            u32 csx1 = bool_slice1_carry_14(g_p1_o, mx0, xx0, cw14, cw15);
                            u32 px1  = bool_pre15_chk_15(g_p1_o, csx1, cw15);
                            u32 qx1  = bool_post14_chk1_15(g_p1_o, csx1, px1, cw14);
                            if ((qx1 >> 8u) & 1u) {
                                u32 mx1 = bool_pack_mid(csx1, px1, qx1);
                                u32 xx1 = bool_pack_cx(px1, qx1);
                                dfs_v3_13(mx1, xx1, cw14, cw15);
                            }
                        }
                    }
                }
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_17(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_18(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_11(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_11(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_12(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_12(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_16(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_12(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_16(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_10(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_10(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_11(g_p1_o, cs);
    u32 cw15 = bool_snap0_15(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_11(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_11(cm, cx, w14, cw15);
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_15(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_9(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_9(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_10(g_p1_o, cs);
    u32 cw15 = bool_snap0_14(w15);
    u32 cw14_0 = bool_snap0_13(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_10(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_10(cm, cx, cw14, cw15);
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_13(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_14(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_8(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_8(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_9(g_p1_o, cs);
    u32 cw15 = bool_snap0_12(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_9(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_9(cm, cx, w14, cw15);
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_12(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_7(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_7(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_8(g_p1_o, cs);
    u32 cw15 = bool_snap0_11(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_8(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_8(cm, cx, w14, cw15);
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_11(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_6(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_6(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_7(g_p1_o, cs);
    u32 cw15 = bool_snap0_10(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_7(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_7(cm, cx, w14, cw15);
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_10(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_5(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_5(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_6(g_p1_o, cs);
    u32 cw15 = bool_snap0_9(w15);
    u32 cw14_0 = bool_snap0_8(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_6(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_6(cm, cx, cw14, cw15);
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_8(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_9(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_4(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p15_hi >> 13u) & 1u) return;
    g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
    if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
    u32 cs = bool_slice1_carry_4(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_5(g_p1_o, cs);
    u32 cw15 = bool_snap0_7(w15);
    u32 br = 0u;
    do {
        u32 q0 = bool_post14_chk1_5(g_p1_o, cs, pd, w14);
        if ((q0 >> 8u) & 1u) {
            u32 cm = bool_pack_mid(cs, pd, q0);
            u32 cx = bool_pack_cx(pd, q0);
            dfs_v3_5(cm, cx, w14, cw15);
        }
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_7(cw15);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_3(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_2(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_3(g_p1_o, cs);
    u32 cw15 = bool_snap0_6(w15);
    u32 cw14_0 = bool_snap0_5(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_3(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                if (bool_bit_flip1((g_p1_ex1_hi >> 14u) & 1u)) {
                    g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
                    if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                    u32 csx0 = bool_slice1_carry_3(g_p1_o, cm, cx, cw14, cw15);
                    u32 px0  = bool_pre15_chk_4(g_p1_o, csx0, cw15);
                    u32 qx0  = bool_post14_chk1_4(g_p1_o, csx0, px0, cw14);
                    if ((qx0 >> 8u) & 1u) {
                        u32 mx0 = bool_pack_mid(csx0, px0, qx0);
                        u32 xx0 = bool_pack_cx(px0, qx0);
                        dfs_v3_4(mx0, xx0, cw14, cw15);
                    }
                }
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_5(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_6(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_2(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_p14_hi >> 13u) & 1u) return;
    g_p1_p14_lo = bool_lfsr4(g_p1_p14_lo);
    if (bool_eq4_1(g_p1_p14_lo)) inc_p1_p14_hi();
    u32 cs = bool_slice1_carry_1(g_p1_o, cm_in, cx_in, w14, w15);
    u32 p0 = bool_pre15_chk_2(g_p1_o, cs, w15);
    u32 qd = bool_post14_chk_dual_pack_2(g_p1_o, cs, p0);
    u32 cw14 = bool_snap0_4(w14);
    u32 br = 0u;
    do {
        if ((qd >> 16u) & 1u) {
            u32 cm = bool_pack_mid(cs, p0, qd);
            u32 cx = bool_pack_cx(p0, qd);
            dfs_v3_3(cm, cx, cw14, w15);
        }
        qd = bool_adv_q(qd);
        cw14 = bool_tog_4(cw14);
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v3_1(u32 cm_in, u32 cx_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = bool_slice1_carry_0(g_p1_o, cm_in, cx_in, w14, w15);
    u32 pd = bool_pre15_chk_dual_1(g_p1_o, cs);
    u32 cw15 = bool_snap0_3(w15);
    u32 cw14_0 = bool_snap0_2(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_1(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_2(cm, cx, cw14, cw15);
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_2(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_3(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v3_0(u32 cs_in, u32 w14, u32 w15) {
    if ((g_p1_q_hi >> 13u) & 1u) return;
    g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
    if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 cs = cs_in;
    u32 pd = bool_pre15_chk_dual_0(g_p1_o, cs);
    u32 cw15 = bool_snap0_1(w15);
    u32 cw14_0 = bool_snap0_0(w14);
    u32 b1 = 0u;
    do {
        u32 qd = bool_post14_chk_dual_pack_0(g_p1_o, cs, pd);
        u32 cw14 = cw14_0;
        u32 b0 = 0u;
        do {
            if ((qd >> 16u) & 1u) {
                u32 cm = bool_pack_mid(cs, pd, qd);
                u32 cx = bool_pack_cx(pd, qd);
                dfs_v3_1(cm, cx, cw14, cw15);
            }
            qd = bool_adv_q(qd);
            cw14 = bool_tog_0(cw14);
            b0 = bool_bit_flip1(b0);
        } while (b0);
        pd = bool_shr12_keep_x(pd);
        cw15 = bool_tog_1(cw15);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A17   = RING_CA + RING_W17_REF, E17 = RING_CE + RING_W17_REF;
    const u32 KW17L = K41_17 + RING_W17_REF,      KW17R = K41_17 + (RING_W17_REF + B31_DK);
    const u32 KW16L = K41_16 + RING_W16_L,        KW16R = K41_16 + (RING_W16_L + RING_DW16);
    const u32 K15R  = K41_15 + RING_DW15;
    const u32 KW14R = K41_14 + RING_DW14;
    const u32 DW5P13 = RING_DW5 + RING_DW13;
    const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
    const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);

    g_p1_n_f13 = 0u;
    g_win_n_eq11 = 0u; g_win_n_r10 = 0u; g_win_n_s3 = 0u; g_win_n_r6 = 0u;
    u64 win_q_hi = 0ULL, win_p14_hi = 0ULL, win_p15_hi = 0ULL, win_ex1_hi = 0ULL, win_eq14 = 0ULL;

    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && g_p1_n_f13 < P1_CAP_F13; blk++) {
        if (win_q_hi >= P1_WIN_CAP_Q_HI || win_p14_hi >= P1_WIN_CAP_P14_HI ||
            win_p15_hi >= P1_WIN_CAP_P15_HI || win_ex1_hi >= P1_WIN_CAP_EX1_HI ||
            win_eq14 >= P1_WIN_CAP_EQ14) break;

        u256_t rv = sha256_ctr_rng_256();
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4_base = (u32)(rv.w2),  u5 = (u32)(rv.w2 >> 32u);

        u32 A16 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
        u32 d_base = u1 & ~CORE_M_A19, AL15 = d_base | CORE_A1_19, AR15 = d_base | CORE_A2_19;
        u32 g_base = u2 & ~(CORE_M_E20 | CG25_MASK_U2);
        u32 EL16 = g_base | (CORE_E1_20 | CG25_VAL_U2), ER16 = g_base | (CORE_E2_20 | CG25_VAL_U2);
        u32 h_base = u3 & ~(CORE_M_E19 | CG25_MASK_U3), EL15 = h_base | CORE_E1_19, ER15 = h_base | CORE_E2_19;
        u32 AL14 = u5, AR14 = AL14 ^ B31_DK;

        u32 a17s = A17 - S0(A16);
        u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
        u32 T1_17_L = a17s - (((A16 ^ AL15) & xL15_14) ^ AL15);
        u32 T1_17_R = a17s - (((A16 ^ AR15) & xR15_14) ^ AR15);
        u32 AL13 = E17 - T1_17_L, AR13 = E17 - T1_17_R;
        u32 s1e16L = S1(EL16), s1e16R = s1e16L ^ S1_ME20;
        u32 cEL13_b = T1_17_L - s1e16L - (EL16 & EL15) - KW17L;
        u32 cER13_b = T1_17_R - s1e16R - (ER16 & ER15) - KW17R;
        u32 ne16L = ~EL16, ne16R = ~ER16;
        u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
        u32 s0a15L = S0(AL15), s0a15R = s0a15L ^ S0_MA19;
        u32 T1_16_L = A16 - (s0a15L + ((xL15_14 & xL14_13) ^ AL14));
        u32 T1_16_R = A16 - (s0a15R + ((xR15_14 & xR14_13) ^ AR14));
        u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
        u32 s1e15L = S1(EL15), s1e15R = s1e15L ^ S1_ME19;
        u32 cEL12_b = T1_16_L - s1e15L - KW16L, cER12_b = T1_16_R - s1e15R - KW16R;
        u32 ne15L = ~EL15, ne15R = ~ER15;
        u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
        u32 s0a14L = S0(AL14), s0a14R = s0a14L ^ S0_DK;
        u32 T1_15_L = AL15 - (s0a14L + ((xL14_13 & xL13_12) ^ AL13));
        u32 T1_15_R = AR15 - (s0a14R + ((xR14_13 & xR13_12) ^ AR13));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 cEL11_b = T1_15_L - K41_15, cER11_b = T1_15_R - K15R;
        u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
        u32 T1_14_L = AL14 - (S0(AL13) + ((xL13_12 & xL12_11) ^ AL12));
        u32 T1_14_R = AR14 - (S0(AR13) + ((xR13_12 & xR12_11) ^ AR12));
        u32 cEL10_kL = T1_14_L - K41_14, cEL10_kR = T1_14_R - KW14R;
        u32 cT1_13_mL = AL13 - S0(AL12) - (AL12 & AL11);
        u32 cT1_13_mR = AR13 - S0(AR12) - (AR12 & AR11);
        u32 mx12_11_L = AL12 ^ AL11, mx12_11_R = AR12 ^ AR11;
        u32 cT1_12_bL = AL12 - S0(AL11), cT1_12_bR = AR12 - S0(AR11);

        g_blk_AL11 = AL11; g_blk_AR11 = AR11;
        g_blk_T1_14_L = T1_14_L; g_blk_T1_14_R = T1_14_R;
        g_blk_cEL13_b = cEL13_b; g_blk_cER13_b = cER13_b; g_blk_ne16L = ne16L; g_blk_ne16R = ne16R;
        g_blk_cT1_13_mL = cT1_13_mL; g_blk_cT1_13_mR = cT1_13_mR;
        g_blk_mx12_11_L = mx12_11_L; g_blk_mx12_11_R = mx12_11_R;
        g_blk_cT1_12_bL = cT1_12_bL; g_blk_cT1_12_bR = cT1_12_bR;

        u32 u4_fixed = (u4_base & ~0x3FFFFC00u) | CG25_MASK_U4;
        u32 u4_w     = u4_base & 0x3FFFFC00u;

        g_p1_q_lo = 1u; g_p1_p14_lo = 1u; g_p1_p15_lo = 1u; g_p1_ex1_lo = 1u;
        g_p1_q_hi = 0u; g_p1_p14_hi = 0u; g_p1_p15_hi = 0u; g_p1_ex1_hi = 0u; g_p1_blk_eq14 = 0u; g_p1_blk_f13 = 0u;

        for (u32 tr = 0u; tr < P1_BLK_OUTERS && g_p1_n_f13 < P1_CAP_F13; tr++) {
            u32 ER14 = u4_fixed | u4_w;
            u4_w = (u4_w + 0x278DDC00u) & 0x3FFFFC00u;
            u32 EL14 = ER14 + CORE_DE18;

            u32 EL13 = cEL13_b - (ne16L & EL14), ER13 = cER13_b - (ne16R & ER14);
            u32 EL12 = cEL12_b - ((EL15 & EL14) ^ (ne15L & EL13));
            u32 ER12 = cER12_b - ((ER15 & ER14) ^ (ne15R & ER13));
            u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
            u32 T1_13_L = cT1_13_mL - (mx12_11_L & AL10);
            u32 T1_13_R = cT1_13_mR - (mx12_11_R & AR10);
            u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
            u32 xL10_9 = AL10 ^ AL9, xR10_9 = AR10 ^ AR9;
            u32 T1_12_L = cT1_12_bL - (((AL11 ^ AL10) & xL10_9) ^ AL10);
            u32 T1_12_R = cT1_12_bR - (((AR11 ^ AR10) & xR10_9) ^ AR10);
            u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
            u32 xL9_8 = AL9 ^ AL8, xR9_8 = AR9 ^ AR8;
            u32 T1_11_L = AL11 - (bool_S0_64(AL10) + ((xL10_9 & xL9_8) ^ AL9));
            u32 T1_11_R = AR11 - (bool_S0_64(AR10) + ((xR10_9 & xR9_8) ^ AR9));
            u32 cEL11 = cEL11_b - bool_S1_64(EL14) - CH(EL14, EL13, EL12);
            u32 cER11 = cER11_b - bool_S1_64(ER14) - CH(ER14, ER13, ER12);
            u32 T1_9_Lb = AL9 - bool_S0_64(AL8), T1_9_Rb = AR9 - bool_S0_64(AR8);
            u32 CE9_Lb = T1_13_L - bool_S1_64(EL12) - K41_13;
            u32 CE9_Rb = T1_13_R - bool_S1_64(ER12) - K41_13;

            g_p1_ER14_cur = ER14;
            g_p1_o.cEL11 = cEL11; g_p1_o.cER11 = cER11; g_p1_o.cAL7 = cEL11 - T1_11_L; g_p1_o.cAR7 = cER11 - T1_11_R;
            g_p1_o.EL10_cL = cEL10_kL - bool_S1_64(EL13) - (EL13 & EL12);
            g_p1_o.EL10_cR = cEL10_kR - bool_S1_64(ER13) - (ER13 & ER12);
            g_p1_o.ne13L = ~EL13; g_p1_o.ne13R = ~ER13;
            g_p1_o.bA6L = bool_S0_64(AL9) + (AL9 & AL8) - AL10;
            g_p1_o.bA6R = bool_S0_64(AR9) + (AR9 & AR8) - AR10;
            g_p1_o.a98xL = xL9_8; g_p1_o.a98xR = xR9_8;
            g_p1_o.AL8 = AL8; g_p1_o.AR8 = AR8; g_p1_o.EL12 = EL12; g_p1_o.ER12 = ER12;
            g_p1_o.rhs14 = DW5P13 - (CE9_Rb - CE9_Lb) + (T1_9_Rb - T1_9_Lb);

            dfs_v3_0(P1_CS_INIT_V3, R41V5_W14_BASE, R41V5_W15_BASE);
        }
        win_q_hi   += (u64)g_p1_q_hi;
        win_p14_hi += (u64)g_p1_p14_hi;
        win_p15_hi += (u64)g_p1_p15_hi;
        win_ex1_hi += (u64)g_p1_ex1_hi;
        win_eq14   += (u64)g_p1_blk_eq14;
    }

    for (u32 si = 0u; si < g_p1_n_f13; si++) {
        if (si == 0u) g_surv_f13 = g_surv_f13_0;
        else if (si == 1u) g_surv_f13 = g_surv_f13_1;
        else if (si == 2u) g_surv_f13 = g_surv_f13_2;
        else if (si == 3u) g_surv_f13 = g_surv_f13_3;
        else if (si == 4u) g_surv_f13 = g_surv_f13_4;
        else g_surv_f13 = g_surv_f13_5;
        if (phase1_close_f13_survivor()) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        (void)phase1_run_window();
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2 (v6h): BIT-IDENTICAL TO v6g (M=64, ab=6, K_MACRO=262,144)
 * ========================================================================================== */
ALWAYS_INLINE u32 bool_add_const32_k(u32 x, u32 K) { return x + K; }
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x, u32 y16) { return x + y16; }
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x); }
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x); }

ALWAYS_INLINE u32 bool_r40_a40_lo16(u32 w38, u32 w33, u32 w25, u32 w24,
                                    u32 e, u32 f, u32 g, u32 h, u32 a, u32 b, u32 xab) {
    u32 w40 = s1(w38) + w33 + s0(w25) + w24;
    u32 ch  = g ^ (e & (f ^ g));
    u32 mj  = b ^ ((a ^ b) & xab);
    u32 t1  = h + S1(e) + (ch + K41_40) + w40;
    u32 t2  = S0(a) + mj;
    return (t1 + t2) & 0xFFFFu;
}

/* CIRCUIT_BOOL_CHK16_16B: 16-core 16-bit equality OR-tree (16*(16 XOR + 15 AND) + 15 OR = 511 g exact!) */
ALWAYS_INLINE u32 bool_chk16_16b(u32 a40_lo16,
    u32 t0, u32 t1, u32 t2, u32 t3, u32 t4, u32 t5, u32 t6, u32 t7,
    u32 t8, u32 t9, u32 t10, u32 t11, u32 t12, u32 t13, u32 t14, u32 t15) {
    u32 hit = 0u;
#define C16(tv) do { hit |= (u32)(a40_lo16 == ((tv) & 0xFFFFu)); } while (0)
    C16(t0);  C16(t1);  C16(t2);  C16(t3);  C16(t4);  C16(t5);  C16(t6);  C16(t7);
    C16(t8);  C16(t9);  C16(t10); C16(t11); C16(t12); C16(t13); C16(t14); C16(t15);
#undef C16
    return hit;
}
/* CIRCUIT_BOOL_OR16_GATE: 16-way OR-tree (15 OR) + open_bit AND (1 AND) = 16 g exact (total 16*511+16 = 8,192 g!) */
ALWAYS_INLINE u32 bool_or16_gate(u32 open_bit,
    u32 h0, u32 h1, u32 h2, u32 h3, u32 h4, u32 h5, u32 h6, u32 h7,
    u32 h8, u32 h9, u32 h10, u32 h11, u32 h12, u32 h13, u32 h14, u32 h15) {
    return ((h0|h1|h2|h3)|(h4|h5|h6|h7)|(h8|h9|h10|h11)|(h12|h13|h14|h15)) & open_bit;
}

LOCAL_NOINLINE u32 confirm_candidate_r41(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R41_MAX_CORES) return 0u;
    u32 tc_cv0 = g_c_CV1_0[core_idx].v;
    if (cv1.w[0] != tc_cv0) return 0u;

    u32 s5_0 = g_c_S5_0[core_idx].v, s5_1 = g_c_S5_1[core_idx].v;
    u32 s5_2 = g_c_S5_2[core_idx].v, s5_3 = g_c_S5_3[core_idx].v;
    u32 s5_4 = g_c_S5_4[core_idx].v, s5_5 = g_c_S5_5[core_idx].v;
    u32 s5_6 = g_c_S5_6[core_idx].v, s5_7 = g_c_S5_7[core_idx].v;
    u32 wl5  = g_c_WL_5[core_idx].v, wl6  = g_c_WL_6[core_idx].v;

    u32 a8 = s5_0, a7 = s5_1, a6 = s5_2, a5 = s5_3;
    u32 a4 = s5_4 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 a3 = cv1.w[0], a2 = cv1.w[1], a1 = cv1.w[2];
    u32 e5 = a1 + a5 - S0(a4) - MAJ(a4, a3, a2);
    u32 e6 = a2 + a6 - S0(a5) - MAJ(a5, a4, a3);

    u32 d_w5 = s5_7 + CH(s5_4, s5_5, s5_6) - e5 - CH(s5_4, s5_5, e6);
    u32 d_w6 = s5_6 - e6;
    u32 w5p  = wl5 + d_w5;
    u32 w6p  = wl6 + d_w6;
    if (ds0_add(w5p, RING_DW5) != (0u - RING_DW13)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R41_BACK_STEP(idx_r, rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (rk); \
        ml.w[(idx_r)] = wr; mr.w[(idx_r)] = wr; \
        SHA256_RND(sa, sb, sc, sd, se, sf, sg, sh, wr, (rk)); \
    } while (0)
    R41_BACK_STEP(0, K41_0, a4);
    R41_BACK_STEP(1, K41_1, a5);
    R41_BACK_STEP(2, K41_2, a6);
    R41_BACK_STEP(3, K41_3, a7);
    R41_BACK_STEP(4, K41_4, a8);
#undef R41_BACK_STEP
    ml.w[5]  = w5p; mr.w[5]  = w5p + RING_DW5;
    ml.w[6]  = w6p; mr.w[6]  = w6p;
    ml.w[7]  = g_c_WL_7[core_idx].v;  mr.w[7]  = g_c_WR_7[core_idx].v;
    ml.w[8]  = g_c_WL_8[core_idx].v;  mr.w[8]  = g_c_WR_8[core_idx].v;
    ml.w[9]  = g_c_WL_9[core_idx].v;  mr.w[9]  = g_c_WR_9[core_idx].v;
    ml.w[10] = g_c_WL_10[core_idx].v; mr.w[10] = ml.w[10] + RING_DW10;
    ml.w[11] = g_c_WL_11[core_idx].v; mr.w[11] = ml.w[11] + RING_DW11;
    ml.w[12] = g_c_WL_12[core_idx].v; mr.w[12] = ml.w[12] + RING_DW12;
    ml.w[13] = g_c_WL_13[core_idx].v; mr.w[13] = ml.w[13] + RING_DW13;
    ml.w[14] = g_c_WL_14[core_idx].v; mr.w[14] = ml.w[14] + RING_DW14;
    ml.w[15] = g_c_W15[core_idx].v;   mr.w[15] = ml.w[15] + RING_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, RING_DW16) != (0u - RING_DW15) || ds1_add(w16, RING_DW16) != (0u - RING_DW11)) return 0u;

    if (g_win_n_f5f16 >= R41_CAP_F5_F16) return 0u;
    g_win_n_f5f16++;
    u32 aL=sa, bL=sb, cL=sc, dL=sd, eL=se, fL=sf, gL=sg, hL=sh;
    u32 aR=sa, bR=sb, cR=sc, dR=sd, eR=se, fR=sf, gR=sg, hR=sh;
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[5],  K41_5);  SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[5],  K41_5);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[6],  K41_6);  SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[6],  K41_6);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[7],  K41_7);  SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[7],  K41_7);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[8],  K41_8);  SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[8],  K41_8);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[9],  K41_9);  SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[9],  K41_9);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[10], K41_10); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[10], K41_10);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[11], K41_11); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[11], K41_11);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[12], K41_12); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[12], K41_12);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[13], K41_13); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[13], K41_13);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[14], K41_14); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[14], K41_14);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, ml.w[15], K41_15); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, mr.w[15], K41_15);
    SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL, w16,      K41_16); SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR, w16 + RING_DW16, K41_16);
    if (aL != aR || (eL & CORE_M_E20) != CORE_E1_20 || (eR & CORE_M_E20) != CORE_E2_20 || (eL ^ eR) != CORE_M_E20) return 0u;
    u32 t1_17L = hL + S1(eL) + CH(eL, fL, gL) + K41_17;
    u32 t1_17R = hR + S1(eR) + CH(eR, fR, gR) + K41_17 + B31_DK;
    u32 caL = t1_17L + S0(aL) + MAJ(aL, bL, cL), caR = t1_17R + S0(aR) + MAJ(aR, bR, cR);
    u32 ceL = dL + t1_17L,                       ceR = dR + t1_17R;
    if (caL != caR || ceL != ceR) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (ds0_add(w17, B31_DK) != (0u - RING_DW16) || ds1_add(w17, B31_DK) != (0u - RING_DW12)) return 0u;
    if (((caL + w17) & CORE_XA) != (aL & CORE_XA) || ((ceL + w17) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R41_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress41_reg(cv1, ml);
    state8_t hr = compress41_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        STORE_BE32(g_r41_out_m0, 4u * (i),       b0.w[(i)]); \
        STORE_BE32(g_r41_out_m1, 4u * (i),       b0.w[(i)]); \
        STORE_BE32(g_r41_out_m0, 64u + 4u * (i), ml.w[(i)]); \
        STORE_BE32(g_r41_out_m1, 64u + 4u * (i), mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r41_found = 1u;
    return 1u;
}


#define SHA256_RND_XAB_K(a, b, c, d, e, f, g, h, xab, w, k) do { \
    u32 _t1 = (h) + bool_S1_64((e)) + bool_add_const32_k(CH((e), (f), (g)), (k)) + (w); \
    u32 _xn = (a) ^ (b); \
    u32 _t2 = bool_S0_64((a)) + ((b) ^ (_xn & (xab))); \
    (xab) = _xn; \
    (h) = (g); (g) = (f); (f) = (e); (e) = (d) + _t1; \
    (d) = (c); (c) = (b); (b) = (a); (a) = _t1 + _t2; \
} while (0)

LOCAL_NOINLINE u32 run_window_r41(void) {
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
    b0.w[14] = (u32)(r1.w3);       u32 w15_hi = (u32)(r1.w3 >> 32u) & 0xFFFF0000u; b0.w[15] = w15_hi;

    u32 a15 = IV0, b15 = IV1, c15 = IV2, d15 = IV3;
    u32 e15 = IV4, f15 = IV5, g15 = IV6, h15 = IV7;
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[0],  K41_0);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[1],  K41_1);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[2],  K41_2);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[3],  K41_3);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[4],  K41_4);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[5],  K41_5);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[6],  K41_6);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[7],  K41_7);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[8],  K41_8);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[9],  K41_9);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[10], K41_10);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[11], K41_11);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[12], K41_12);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[13], K41_13);
    SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15, b0.w[14], K41_14);

    u32 t1_15_base  = h15 + S1(e15) + CH(e15, f15, g15) + K41_15 + w15_hi;
    u32 t2_15       = S0(a15) + MAJ(a15, b15, c15);
    u32 a16_base    = t1_15_base + t2_15;
    u32 e16_base    = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + K41_20;
    u32 c21  = b0.w[14] + s0(b0.w[6])  + b0.w[5];
    u32 c22_w15hi = s1(hw20) + s0(b0.w[7]) + b0.w[6] + w15_hi;
    u32 c23  = hw16     + s0(b0.w[8])  + b0.w[7];
    u32 c24  = s0(b0.w[9])  + b0.w[8];
    u32 c25  = hw18     + s0(b0.w[10]) + b0.w[9];
    u32 c26  = s0(b0.w[11]) + b0.w[10];
    u32 c27  = hw20     + s0(b0.w[12]) + b0.w[11];
    u32 c28  = s0(b0.w[13]) + b0.w[12];
    u32 c29  = s0(b0.w[14]) + b0.w[13];
    u32 s0_w16 = s0(hw16), s0_w18 = s0(hw18), s0_w20 = s0(hw20);
    u32 c31_hoist = s0_w16 + w15_hi;
    u32 c_r16 = g15 + K41_16 + hw16;
    u32 c_r17 = f15 + K41_17 + c17;
    u32 c_r18 = e15 + K41_18 + hw18;
    u32 xab15 = a15 ^ b15;
    u32 e15_xor_f15 = e15 ^ f15;

    u32 ta0 = g_c_A40[0u].v;
    u32 ta1 = (1u < g_ncores) ? g_c_A40[1u].v : ta0;
    u32 ta2 = (2u < g_ncores) ? g_c_A40[2u].v : ta0;
    u32 ta3 = (3u < g_ncores) ? g_c_A40[3u].v : ta0;
    u32 ta4 = (4u < g_ncores) ? g_c_A40[4u].v : ta0;
    u32 ta5 = (5u < g_ncores) ? g_c_A40[5u].v : ta0;
    u32 ta6 = (6u < g_ncores) ? g_c_A40[6u].v : ta0;
    u32 ta7 = (7u < g_ncores) ? g_c_A40[7u].v : ta0;
    u32 ta8 = (8u < g_ncores) ? g_c_A40[8u].v : ta0;
    u32 ta9 = (9u < g_ncores) ? g_c_A40[9u].v : ta0;
    u32 ta10 = (10u < g_ncores) ? g_c_A40[10u].v : ta0;
    u32 ta11 = (11u < g_ncores) ? g_c_A40[11u].v : ta0;
    u32 ta12 = (12u < g_ncores) ? g_c_A40[12u].v : ta0;
    u32 ta13 = (13u < g_ncores) ? g_c_A40[13u].v : ta0;
    u32 ta14 = (14u < g_ncores) ? g_c_A40[14u].v : ta0;
    u32 ta15 = (15u < g_ncores) ? g_c_A40[15u].v : ta0;
    u32 ta16 = (16u < g_ncores) ? g_c_A40[16u].v : ta0;
    u32 ta17 = (17u < g_ncores) ? g_c_A40[17u].v : ta0;
    u32 ta18 = (18u < g_ncores) ? g_c_A40[18u].v : ta0;
    u32 ta19 = (19u < g_ncores) ? g_c_A40[19u].v : ta0;
    u32 ta20 = (20u < g_ncores) ? g_c_A40[20u].v : ta0;
    u32 ta21 = (21u < g_ncores) ? g_c_A40[21u].v : ta0;
    u32 ta22 = (22u < g_ncores) ? g_c_A40[22u].v : ta0;
    u32 ta23 = (23u < g_ncores) ? g_c_A40[23u].v : ta0;
    u32 ta24 = (24u < g_ncores) ? g_c_A40[24u].v : ta0;
    u32 ta25 = (25u < g_ncores) ? g_c_A40[25u].v : ta0;
    u32 ta26 = (26u < g_ncores) ? g_c_A40[26u].v : ta0;
    u32 ta27 = (27u < g_ncores) ? g_c_A40[27u].v : ta0;
    u32 ta28 = (28u < g_ncores) ? g_c_A40[28u].v : ta0;
    u32 ta29 = (29u < g_ncores) ? g_c_A40[29u].v : ta0;
    u32 ta30 = (30u < g_ncores) ? g_c_A40[30u].v : ta0;
    u32 ta31 = (31u < g_ncores) ? g_c_A40[31u].v : ta0;
    u32 ta32 = (32u < g_ncores) ? g_c_A40[32u].v : ta0;
    u32 ta33 = (33u < g_ncores) ? g_c_A40[33u].v : ta0;
    u32 ta34 = (34u < g_ncores) ? g_c_A40[34u].v : ta0;
    u32 ta35 = (35u < g_ncores) ? g_c_A40[35u].v : ta0;
    u32 ta36 = (36u < g_ncores) ? g_c_A40[36u].v : ta0;
    u32 ta37 = (37u < g_ncores) ? g_c_A40[37u].v : ta0;
    u32 ta38 = (38u < g_ncores) ? g_c_A40[38u].v : ta0;
    u32 ta39 = (39u < g_ncores) ? g_c_A40[39u].v : ta0;
    u32 ta40 = (40u < g_ncores) ? g_c_A40[40u].v : ta0;
    u32 ta41 = (41u < g_ncores) ? g_c_A40[41u].v : ta0;
    u32 ta42 = (42u < g_ncores) ? g_c_A40[42u].v : ta0;
    u32 ta43 = (43u < g_ncores) ? g_c_A40[43u].v : ta0;
    u32 ta44 = (44u < g_ncores) ? g_c_A40[44u].v : ta0;
    u32 ta45 = (45u < g_ncores) ? g_c_A40[45u].v : ta0;
    u32 ta46 = (46u < g_ncores) ? g_c_A40[46u].v : ta0;
    u32 ta47 = (47u < g_ncores) ? g_c_A40[47u].v : ta0;
    u32 ta48 = (48u < g_ncores) ? g_c_A40[48u].v : ta0;
    u32 ta49 = (49u < g_ncores) ? g_c_A40[49u].v : ta0;
    u32 ta50 = (50u < g_ncores) ? g_c_A40[50u].v : ta0;
    u32 ta51 = (51u < g_ncores) ? g_c_A40[51u].v : ta0;
    u32 ta52 = (52u < g_ncores) ? g_c_A40[52u].v : ta0;
    u32 ta53 = (53u < g_ncores) ? g_c_A40[53u].v : ta0;
    u32 ta54 = (54u < g_ncores) ? g_c_A40[54u].v : ta0;
    u32 ta55 = (55u < g_ncores) ? g_c_A40[55u].v : ta0;
    u32 ta56 = (56u < g_ncores) ? g_c_A40[56u].v : ta0;
    u32 ta57 = (57u < g_ncores) ? g_c_A40[57u].v : ta0;
    u32 ta58 = (58u < g_ncores) ? g_c_A40[58u].v : ta0;
    u32 ta59 = (59u < g_ncores) ? g_c_A40[59u].v : ta0;
    u32 ta60 = (60u < g_ncores) ? g_c_A40[60u].v : ta0;
    u32 ta61 = (61u < g_ncores) ? g_c_A40[61u].v : ta0;
    u32 ta62 = (62u < g_ncores) ? g_c_A40[62u].v : ta0;
    u32 ta63 = (63u < g_ncores) ? g_c_A40[63u].v : ta0;
    u32 ta64 = (64u < g_ncores) ? g_c_A40[64u].v : ta0;
    u32 ta65 = (65u < g_ncores) ? g_c_A40[65u].v : ta0;
    u32 ta66 = (66u < g_ncores) ? g_c_A40[66u].v : ta0;
    u32 ta67 = (67u < g_ncores) ? g_c_A40[67u].v : ta0;
    u32 ta68 = (68u < g_ncores) ? g_c_A40[68u].v : ta0;
    u32 ta69 = (69u < g_ncores) ? g_c_A40[69u].v : ta0;
    u32 ta70 = (70u < g_ncores) ? g_c_A40[70u].v : ta0;
    u32 ta71 = (71u < g_ncores) ? g_c_A40[71u].v : ta0;
    u32 ta72 = (72u < g_ncores) ? g_c_A40[72u].v : ta0;
    u32 ta73 = (73u < g_ncores) ? g_c_A40[73u].v : ta0;
    u32 ta74 = (74u < g_ncores) ? g_c_A40[74u].v : ta0;
    u32 ta75 = (75u < g_ncores) ? g_c_A40[75u].v : ta0;
    u32 ta76 = (76u < g_ncores) ? g_c_A40[76u].v : ta0;
    u32 ta77 = (77u < g_ncores) ? g_c_A40[77u].v : ta0;
    u32 ta78 = (78u < g_ncores) ? g_c_A40[78u].v : ta0;
    u32 ta79 = (79u < g_ncores) ? g_c_A40[79u].v : ta0;
    u32 ta80 = (80u < g_ncores) ? g_c_A40[80u].v : ta0;
    u32 ta81 = (81u < g_ncores) ? g_c_A40[81u].v : ta0;
    u32 ta82 = (82u < g_ncores) ? g_c_A40[82u].v : ta0;
    u32 ta83 = (83u < g_ncores) ? g_c_A40[83u].v : ta0;
    u32 ta84 = (84u < g_ncores) ? g_c_A40[84u].v : ta0;
    u32 ta85 = (85u < g_ncores) ? g_c_A40[85u].v : ta0;
    u32 ta86 = (86u < g_ncores) ? g_c_A40[86u].v : ta0;
    u32 ta87 = (87u < g_ncores) ? g_c_A40[87u].v : ta0;
    u32 ta88 = (88u < g_ncores) ? g_c_A40[88u].v : ta0;
    u32 ta89 = (89u < g_ncores) ? g_c_A40[89u].v : ta0;
    u32 ta90 = (90u < g_ncores) ? g_c_A40[90u].v : ta0;
    u32 ta91 = (91u < g_ncores) ? g_c_A40[91u].v : ta0;
    u32 ta92 = (92u < g_ncores) ? g_c_A40[92u].v : ta0;
    u32 ta93 = (93u < g_ncores) ? g_c_A40[93u].v : ta0;
    u32 ta94 = (94u < g_ncores) ? g_c_A40[94u].v : ta0;
    u32 ta95 = (95u < g_ncores) ? g_c_A40[95u].v : ta0;
    u32 ta96 = (96u < g_ncores) ? g_c_A40[96u].v : ta0;
    u32 ta97 = (97u < g_ncores) ? g_c_A40[97u].v : ta0;
    u32 ta98 = (98u < g_ncores) ? g_c_A40[98u].v : ta0;
    u32 ta99 = (99u < g_ncores) ? g_c_A40[99u].v : ta0;
    u32 ta100 = (100u < g_ncores) ? g_c_A40[100u].v : ta0;
    u32 ta101 = (101u < g_ncores) ? g_c_A40[101u].v : ta0;
    u32 ta102 = (102u < g_ncores) ? g_c_A40[102u].v : ta0;
    u32 ta103 = (103u < g_ncores) ? g_c_A40[103u].v : ta0;
    u32 ta104 = (104u < g_ncores) ? g_c_A40[104u].v : ta0;
    u32 ta105 = (105u < g_ncores) ? g_c_A40[105u].v : ta0;
    u32 ta106 = (106u < g_ncores) ? g_c_A40[106u].v : ta0;
    u32 ta107 = (107u < g_ncores) ? g_c_A40[107u].v : ta0;
    u32 ta108 = (108u < g_ncores) ? g_c_A40[108u].v : ta0;
    u32 ta109 = (109u < g_ncores) ? g_c_A40[109u].v : ta0;
    u32 ta110 = (110u < g_ncores) ? g_c_A40[110u].v : ta0;
    u32 ta111 = (111u < g_ncores) ? g_c_A40[111u].v : ta0;
    u32 ta112 = (112u < g_ncores) ? g_c_A40[112u].v : ta0;
    u32 ta113 = (113u < g_ncores) ? g_c_A40[113u].v : ta0;
    u32 ta114 = (114u < g_ncores) ? g_c_A40[114u].v : ta0;
    u32 ta115 = (115u < g_ncores) ? g_c_A40[115u].v : ta0;
    u32 ta116 = (116u < g_ncores) ? g_c_A40[116u].v : ta0;
    u32 ta117 = (117u < g_ncores) ? g_c_A40[117u].v : ta0;
    u32 ta118 = (118u < g_ncores) ? g_c_A40[118u].v : ta0;
    u32 ta119 = (119u < g_ncores) ? g_c_A40[119u].v : ta0;
    u32 ta120 = (120u < g_ncores) ? g_c_A40[120u].v : ta0;
    u32 ta121 = (121u < g_ncores) ? g_c_A40[121u].v : ta0;
    u32 ta122 = (122u < g_ncores) ? g_c_A40[122u].v : ta0;
    u32 ta123 = (123u < g_ncores) ? g_c_A40[123u].v : ta0;
    u32 ta124 = (124u < g_ncores) ? g_c_A40[124u].v : ta0;
    u32 ta125 = (125u < g_ncores) ? g_c_A40[125u].v : ta0;
    u32 ta126 = (126u < g_ncores) ? g_c_A40[126u].v : ta0;
    u32 ta127 = (127u < g_ncores) ? g_c_A40[127u].v : ta0;
    u32 ta128 = (128u < g_ncores) ? g_c_A40[128u].v : ta0;
    u32 ta129 = (129u < g_ncores) ? g_c_A40[129u].v : ta0;
    u32 ta130 = (130u < g_ncores) ? g_c_A40[130u].v : ta0;
    u32 ta131 = (131u < g_ncores) ? g_c_A40[131u].v : ta0;
    u32 ta132 = (132u < g_ncores) ? g_c_A40[132u].v : ta0;
    u32 ta133 = (133u < g_ncores) ? g_c_A40[133u].v : ta0;
    u32 ta134 = (134u < g_ncores) ? g_c_A40[134u].v : ta0;
    u32 ta135 = (135u < g_ncores) ? g_c_A40[135u].v : ta0;
    u32 ta136 = (136u < g_ncores) ? g_c_A40[136u].v : ta0;
    u32 ta137 = (137u < g_ncores) ? g_c_A40[137u].v : ta0;
    u32 ta138 = (138u < g_ncores) ? g_c_A40[138u].v : ta0;
    u32 ta139 = (139u < g_ncores) ? g_c_A40[139u].v : ta0;
    u32 ta140 = (140u < g_ncores) ? g_c_A40[140u].v : ta0;
    u32 ta141 = (141u < g_ncores) ? g_c_A40[141u].v : ta0;
    u32 ta142 = (142u < g_ncores) ? g_c_A40[142u].v : ta0;
    u32 ta143 = (143u < g_ncores) ? g_c_A40[143u].v : ta0;
    u32 ta144 = (144u < g_ncores) ? g_c_A40[144u].v : ta0;
    u32 ta145 = (145u < g_ncores) ? g_c_A40[145u].v : ta0;
    u32 ta146 = (146u < g_ncores) ? g_c_A40[146u].v : ta0;
    u32 ta147 = (147u < g_ncores) ? g_c_A40[147u].v : ta0;
    u32 ta148 = (148u < g_ncores) ? g_c_A40[148u].v : ta0;
    u32 ta149 = (149u < g_ncores) ? g_c_A40[149u].v : ta0;
    u32 ta150 = (150u < g_ncores) ? g_c_A40[150u].v : ta0;
    u32 ta151 = (151u < g_ncores) ? g_c_A40[151u].v : ta0;
    u32 ta152 = (152u < g_ncores) ? g_c_A40[152u].v : ta0;
    u32 ta153 = (153u < g_ncores) ? g_c_A40[153u].v : ta0;
    u32 ta154 = (154u < g_ncores) ? g_c_A40[154u].v : ta0;
    u32 ta155 = (155u < g_ncores) ? g_c_A40[155u].v : ta0;
    u32 ta156 = (156u < g_ncores) ? g_c_A40[156u].v : ta0;
    u32 ta157 = (157u < g_ncores) ? g_c_A40[157u].v : ta0;
    u32 ta158 = (158u < g_ncores) ? g_c_A40[158u].v : ta0;
    u32 ta159 = (159u < g_ncores) ? g_c_A40[159u].v : ta0;
    u32 ta160 = (160u < g_ncores) ? g_c_A40[160u].v : ta0;
    u32 ta161 = (161u < g_ncores) ? g_c_A40[161u].v : ta0;
    u32 ta162 = (162u < g_ncores) ? g_c_A40[162u].v : ta0;
    u32 ta163 = (163u < g_ncores) ? g_c_A40[163u].v : ta0;
    u32 ta164 = (164u < g_ncores) ? g_c_A40[164u].v : ta0;
    u32 ta165 = (165u < g_ncores) ? g_c_A40[165u].v : ta0;
    u32 ta166 = (166u < g_ncores) ? g_c_A40[166u].v : ta0;
    u32 ta167 = (167u < g_ncores) ? g_c_A40[167u].v : ta0;
    u32 ta168 = (168u < g_ncores) ? g_c_A40[168u].v : ta0;
    u32 ta169 = (169u < g_ncores) ? g_c_A40[169u].v : ta0;
    u32 ta170 = (170u < g_ncores) ? g_c_A40[170u].v : ta0;
    u32 ta171 = (171u < g_ncores) ? g_c_A40[171u].v : ta0;
    u32 ta172 = (172u < g_ncores) ? g_c_A40[172u].v : ta0;
    u32 ta173 = (173u < g_ncores) ? g_c_A40[173u].v : ta0;
    u32 ta174 = (174u < g_ncores) ? g_c_A40[174u].v : ta0;
    u32 ta175 = (175u < g_ncores) ? g_c_A40[175u].v : ta0;
    u32 ta176 = (176u < g_ncores) ? g_c_A40[176u].v : ta0;
    u32 ta177 = (177u < g_ncores) ? g_c_A40[177u].v : ta0;
    u32 ta178 = (178u < g_ncores) ? g_c_A40[178u].v : ta0;
    u32 ta179 = (179u < g_ncores) ? g_c_A40[179u].v : ta0;
    u32 ta180 = (180u < g_ncores) ? g_c_A40[180u].v : ta0;
    u32 ta181 = (181u < g_ncores) ? g_c_A40[181u].v : ta0;
    u32 ta182 = (182u < g_ncores) ? g_c_A40[182u].v : ta0;
    u32 ta183 = (183u < g_ncores) ? g_c_A40[183u].v : ta0;
    u32 ta184 = (184u < g_ncores) ? g_c_A40[184u].v : ta0;
    u32 ta185 = (185u < g_ncores) ? g_c_A40[185u].v : ta0;
    u32 ta186 = (186u < g_ncores) ? g_c_A40[186u].v : ta0;
    u32 ta187 = (187u < g_ncores) ? g_c_A40[187u].v : ta0;
    u32 ta188 = (188u < g_ncores) ? g_c_A40[188u].v : ta0;
    u32 ta189 = (189u < g_ncores) ? g_c_A40[189u].v : ta0;
    u32 ta190 = (190u < g_ncores) ? g_c_A40[190u].v : ta0;
    u32 ta191 = (191u < g_ncores) ? g_c_A40[191u].v : ta0;
    u32 ta192 = (192u < g_ncores) ? g_c_A40[192u].v : ta0;
    u32 ta193 = (193u < g_ncores) ? g_c_A40[193u].v : ta0;
    u32 ta194 = (194u < g_ncores) ? g_c_A40[194u].v : ta0;
    u32 ta195 = (195u < g_ncores) ? g_c_A40[195u].v : ta0;
    u32 ta196 = (196u < g_ncores) ? g_c_A40[196u].v : ta0;
    u32 ta197 = (197u < g_ncores) ? g_c_A40[197u].v : ta0;
    u32 ta198 = (198u < g_ncores) ? g_c_A40[198u].v : ta0;
    u32 ta199 = (199u < g_ncores) ? g_c_A40[199u].v : ta0;
    u32 ta200 = (200u < g_ncores) ? g_c_A40[200u].v : ta0;
    u32 ta201 = (201u < g_ncores) ? g_c_A40[201u].v : ta0;
    u32 ta202 = (202u < g_ncores) ? g_c_A40[202u].v : ta0;
    u32 ta203 = (203u < g_ncores) ? g_c_A40[203u].v : ta0;
    u32 ta204 = (204u < g_ncores) ? g_c_A40[204u].v : ta0;
    u32 ta205 = (205u < g_ncores) ? g_c_A40[205u].v : ta0;
    u32 ta206 = (206u < g_ncores) ? g_c_A40[206u].v : ta0;
    u32 ta207 = (207u < g_ncores) ? g_c_A40[207u].v : ta0;
    u32 ta208 = (208u < g_ncores) ? g_c_A40[208u].v : ta0;
    u32 ta209 = (209u < g_ncores) ? g_c_A40[209u].v : ta0;
    u32 ta210 = (210u < g_ncores) ? g_c_A40[210u].v : ta0;
    u32 ta211 = (211u < g_ncores) ? g_c_A40[211u].v : ta0;
    u32 ta212 = (212u < g_ncores) ? g_c_A40[212u].v : ta0;
    u32 ta213 = (213u < g_ncores) ? g_c_A40[213u].v : ta0;
    u32 ta214 = (214u < g_ncores) ? g_c_A40[214u].v : ta0;
    u32 ta215 = (215u < g_ncores) ? g_c_A40[215u].v : ta0;
    u32 ta216 = (216u < g_ncores) ? g_c_A40[216u].v : ta0;
    u32 ta217 = (217u < g_ncores) ? g_c_A40[217u].v : ta0;
    u32 ta218 = (218u < g_ncores) ? g_c_A40[218u].v : ta0;
    u32 ta219 = (219u < g_ncores) ? g_c_A40[219u].v : ta0;
    u32 ta220 = (220u < g_ncores) ? g_c_A40[220u].v : ta0;
    u32 ta221 = (221u < g_ncores) ? g_c_A40[221u].v : ta0;
    u32 ta222 = (222u < g_ncores) ? g_c_A40[222u].v : ta0;
    u32 ta223 = (223u < g_ncores) ? g_c_A40[223u].v : ta0;
    u32 ta224 = (224u < g_ncores) ? g_c_A40[224u].v : ta0;
    u32 ta225 = (225u < g_ncores) ? g_c_A40[225u].v : ta0;
    u32 ta226 = (226u < g_ncores) ? g_c_A40[226u].v : ta0;
    u32 ta227 = (227u < g_ncores) ? g_c_A40[227u].v : ta0;
    u32 ta228 = (228u < g_ncores) ? g_c_A40[228u].v : ta0;
    u32 ta229 = (229u < g_ncores) ? g_c_A40[229u].v : ta0;
    u32 ta230 = (230u < g_ncores) ? g_c_A40[230u].v : ta0;
    u32 ta231 = (231u < g_ncores) ? g_c_A40[231u].v : ta0;
    u32 ta232 = (232u < g_ncores) ? g_c_A40[232u].v : ta0;
    u32 ta233 = (233u < g_ncores) ? g_c_A40[233u].v : ta0;
    u32 ta234 = (234u < g_ncores) ? g_c_A40[234u].v : ta0;
    u32 ta235 = (235u < g_ncores) ? g_c_A40[235u].v : ta0;
    u32 ta236 = (236u < g_ncores) ? g_c_A40[236u].v : ta0;
    u32 ta237 = (237u < g_ncores) ? g_c_A40[237u].v : ta0;
    u32 ta238 = (238u < g_ncores) ? g_c_A40[238u].v : ta0;
    u32 ta239 = (239u < g_ncores) ? g_c_A40[239u].v : ta0;
    u32 ta240 = (240u < g_ncores) ? g_c_A40[240u].v : ta0;
    u32 ta241 = (241u < g_ncores) ? g_c_A40[241u].v : ta0;
    u32 ta242 = (242u < g_ncores) ? g_c_A40[242u].v : ta0;
    u32 ta243 = (243u < g_ncores) ? g_c_A40[243u].v : ta0;
    u32 ta244 = (244u < g_ncores) ? g_c_A40[244u].v : ta0;
    u32 ta245 = (245u < g_ncores) ? g_c_A40[245u].v : ta0;
    u32 ta246 = (246u < g_ncores) ? g_c_A40[246u].v : ta0;
    u32 ta247 = (247u < g_ncores) ? g_c_A40[247u].v : ta0;
    u32 ta248 = (248u < g_ncores) ? g_c_A40[248u].v : ta0;
    u32 ta249 = (249u < g_ncores) ? g_c_A40[249u].v : ta0;
    u32 ta250 = (250u < g_ncores) ? g_c_A40[250u].v : ta0;
    u32 ta251 = (251u < g_ncores) ? g_c_A40[251u].v : ta0;
    u32 ta252 = (252u < g_ncores) ? g_c_A40[252u].v : ta0;
    u32 ta253 = (253u < g_ncores) ? g_c_A40[253u].v : ta0;
    u32 ta254 = (254u < g_ncores) ? g_c_A40[254u].v : ta0;
    u32 ta255 = (255u < g_ncores) ? g_c_A40[255u].v : ta0;

    g_win_n_f5f16 = 0u;
    g_win_n_g1 = 0u;
    for (u32 cvi = 0u; cvi < R41_WIN_DRAWS; cvi++) {
        u32 w15 = w15_hi | cvi;
        u32 a = bool_add_u32_u16(a16_base, cvi), b = a15, c = b15, d = c15;
        u32 e = bool_add_u32_u16(e16_base, cvi), f = e15, g = f15, h = g15;
        u32 xab = xab15;
        { u32 t1 = c_r16 + bool_S1_64(e) + (f15 ^ (e & e15_xor_f15));
           u32 _xn = a ^ b;
           u32 t2 = bool_S0_64(a) + (b ^ (_xn & xab));
           xab = _xn;
           h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 s1_w15 = bool_s1_54(w15), w17 = s1_w15 + c17;
        { u32 t1 = c_r17 + s1_w15 + bool_S1_64(e) + CH(e, f, g);
           u32 _xn = a ^ b;
           u32 t2 = bool_S0_64(a) + (b ^ (_xn & xab));
           xab = _xn;
           h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        { u32 t1 = c_r18 + bool_S1_64(e) + CH(e, f, g);
           u32 _xn = a ^ b;
           u32 t2 = bool_S0_64(a) + (b ^ (_xn & xab));
           xab = _xn;
           h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w19 = bool_s1_54(w17) + c19; SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w19, K41_19);
        { u32 t1 = h + bool_S1_64(e) + CH(e, f, g) + hw20_k20;
           u32 _xn = a ^ b;
           u32 t2 = bool_S0_64(a) + (b ^ (_xn & xab));
           xab = _xn;
           h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w21 = bool_s1_54(w19) + c21;         SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w21, K41_21);
        u32 w22 = bool_add_u32_u16(c22_w15hi, cvi); SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w22, K41_22);
        u32 w23 = bool_s1_54(w21) + c23;         SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w23, K41_23);
        u32 w24 = bool_s1_54(w22) + w17 + c24;   SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w24, K41_24);
        u32 w25 = bool_s1_54(w23) + c25;         SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w25, K41_25);
        u32 w26 = bool_s1_54(w24) + w19 + c26;   SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w26, K41_26);
        u32 w27 = bool_s1_54(w25) + c27;         SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w27, K41_27);
        u32 w28 = bool_s1_54(w26) + w21 + c28;   SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w28, K41_28);
        u32 w29 = bool_s1_54(w27) + w22 + c29;   SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w29, K41_29);
        u32 w30 = bool_s1_54(w28) + w23 + bool_s0_61(w15) + b0.w[14]; SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w30, K41_30);
        u32 w31 = bool_s1_54(w29) + w24 + bool_add_u32_u16(c31_hoist, cvi); SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w31, K41_31);
        u32 w32 = bool_s1_54(w30) + w25 + bool_s0_61(w17) + hw16;     SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w32, K41_32);
        u32 w33 = bool_s1_54(w31) + w26 + s0_w18          + w17;      SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w33, K41_33);
        u32 w34 = bool_s1_54(w32) + w27 + bool_s0_61(w19) + hw18;     SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w34, K41_34);
        u32 w35 = bool_s1_54(w33) + w28 + s0_w20          + w19;      SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w35, K41_35);
        u32 w36 = bool_s1_54(w34) + w29 + bool_s0_61(w21) + hw20;     SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w36, K41_36);
        u32 w37 = bool_s1_54(w35) + w30 + bool_s0_61(w22) + w21;      SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w37, K41_37);
        u32 w38 = bool_s1_54(w36) + w31 + bool_s0_61(w23) + w22;      SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w38, K41_38);
        u32 w39 = bool_s1_54(w37) + w32 + bool_s0_61(w24) + w23;      SHA256_RND_XAB_K(a,b,c,d,e,f,g,h, xab, w39, K41_39);

        u32 a40_lo16 = bool_r40_a40_lo16(w38, w33, w25, w24, e, f, g, h, a, b, xab);
        u32 hh0 = bool_chk16_16b(a40_lo16, ta0, ta1, ta2, ta3, ta4, ta5, ta6, ta7, ta8, ta9, ta10, ta11, ta12, ta13, ta14, ta15);
        u32 hh1 = bool_chk16_16b(a40_lo16, ta16, ta17, ta18, ta19, ta20, ta21, ta22, ta23, ta24, ta25, ta26, ta27, ta28, ta29, ta30, ta31);
        u32 hh2 = bool_chk16_16b(a40_lo16, ta32, ta33, ta34, ta35, ta36, ta37, ta38, ta39, ta40, ta41, ta42, ta43, ta44, ta45, ta46, ta47);
        u32 hh3 = bool_chk16_16b(a40_lo16, ta48, ta49, ta50, ta51, ta52, ta53, ta54, ta55, ta56, ta57, ta58, ta59, ta60, ta61, ta62, ta63);
        u32 hh4 = bool_chk16_16b(a40_lo16, ta64, ta65, ta66, ta67, ta68, ta69, ta70, ta71, ta72, ta73, ta74, ta75, ta76, ta77, ta78, ta79);
        u32 hh5 = bool_chk16_16b(a40_lo16, ta80, ta81, ta82, ta83, ta84, ta85, ta86, ta87, ta88, ta89, ta90, ta91, ta92, ta93, ta94, ta95);
        u32 hh6 = bool_chk16_16b(a40_lo16, ta96, ta97, ta98, ta99, ta100, ta101, ta102, ta103, ta104, ta105, ta106, ta107, ta108, ta109, ta110, ta111);
        u32 hh7 = bool_chk16_16b(a40_lo16, ta112, ta113, ta114, ta115, ta116, ta117, ta118, ta119, ta120, ta121, ta122, ta123, ta124, ta125, ta126, ta127);
        u32 hh8 = bool_chk16_16b(a40_lo16, ta128, ta129, ta130, ta131, ta132, ta133, ta134, ta135, ta136, ta137, ta138, ta139, ta140, ta141, ta142, ta143);
        u32 hh9 = bool_chk16_16b(a40_lo16, ta144, ta145, ta146, ta147, ta148, ta149, ta150, ta151, ta152, ta153, ta154, ta155, ta156, ta157, ta158, ta159);
        u32 hh10 = bool_chk16_16b(a40_lo16, ta160, ta161, ta162, ta163, ta164, ta165, ta166, ta167, ta168, ta169, ta170, ta171, ta172, ta173, ta174, ta175);
        u32 hh11 = bool_chk16_16b(a40_lo16, ta176, ta177, ta178, ta179, ta180, ta181, ta182, ta183, ta184, ta185, ta186, ta187, ta188, ta189, ta190, ta191);
        u32 hh12 = bool_chk16_16b(a40_lo16, ta192, ta193, ta194, ta195, ta196, ta197, ta198, ta199, ta200, ta201, ta202, ta203, ta204, ta205, ta206, ta207);
        u32 hh13 = bool_chk16_16b(a40_lo16, ta208, ta209, ta210, ta211, ta212, ta213, ta214, ta215, ta216, ta217, ta218, ta219, ta220, ta221, ta222, ta223);
        u32 hh14 = bool_chk16_16b(a40_lo16, ta224, ta225, ta226, ta227, ta228, ta229, ta230, ta231, ta232, ta233, ta234, ta235, ta236, ta237, ta238, ta239);
        u32 hh15 = bool_chk16_16b(a40_lo16, ta240, ta241, ta242, ta243, ta244, ta245, ta246, ta247, ta248, ta249, ta250, ta251, ta252, ta253, ta254, ta255);
        u32 hit16 = bool_or16_gate(g_macro_a16_open, hh0, hh1, hh2, hh3, hh4, hh5, hh6, hh7, hh8, hh9, hh10, hh11, hh12, hh13, hh14, hh15);

        if (hit16) {
            g_macro_n_a16++;
            g_macro_a16_open = (u32)(g_macro_n_a16 < R41_CAP_A16_MACRO);
            u32 w40 = s1(w38) + w33 + s0(w25) + w24;
            u32 t1_40 = h + S1(e) + CH(e, f, g) + K41_40 + w40;
            u32 t2_40 = S0(a) + (b ^ ((a ^ b) & xab));
            u32 a40_val = t1_40 + t2_40;
            u32 hit40 = 0u;
#define CHK_A40(tav) do { hit40 |= (u32)(a40_val == (tav)); } while (0)
                CHK_A40(ta0); CHK_A40(ta1); CHK_A40(ta2); CHK_A40(ta3); CHK_A40(ta4); CHK_A40(ta5); CHK_A40(ta6); CHK_A40(ta7);
                CHK_A40(ta8); CHK_A40(ta9); CHK_A40(ta10); CHK_A40(ta11); CHK_A40(ta12); CHK_A40(ta13); CHK_A40(ta14); CHK_A40(ta15);
                CHK_A40(ta16); CHK_A40(ta17); CHK_A40(ta18); CHK_A40(ta19); CHK_A40(ta20); CHK_A40(ta21); CHK_A40(ta22); CHK_A40(ta23);
                CHK_A40(ta24); CHK_A40(ta25); CHK_A40(ta26); CHK_A40(ta27); CHK_A40(ta28); CHK_A40(ta29); CHK_A40(ta30); CHK_A40(ta31);
                CHK_A40(ta32); CHK_A40(ta33); CHK_A40(ta34); CHK_A40(ta35); CHK_A40(ta36); CHK_A40(ta37); CHK_A40(ta38); CHK_A40(ta39);
                CHK_A40(ta40); CHK_A40(ta41); CHK_A40(ta42); CHK_A40(ta43); CHK_A40(ta44); CHK_A40(ta45); CHK_A40(ta46); CHK_A40(ta47);
                CHK_A40(ta48); CHK_A40(ta49); CHK_A40(ta50); CHK_A40(ta51); CHK_A40(ta52); CHK_A40(ta53); CHK_A40(ta54); CHK_A40(ta55);
                CHK_A40(ta56); CHK_A40(ta57); CHK_A40(ta58); CHK_A40(ta59); CHK_A40(ta60); CHK_A40(ta61); CHK_A40(ta62); CHK_A40(ta63);
                CHK_A40(ta64); CHK_A40(ta65); CHK_A40(ta66); CHK_A40(ta67); CHK_A40(ta68); CHK_A40(ta69); CHK_A40(ta70); CHK_A40(ta71);
                CHK_A40(ta72); CHK_A40(ta73); CHK_A40(ta74); CHK_A40(ta75); CHK_A40(ta76); CHK_A40(ta77); CHK_A40(ta78); CHK_A40(ta79);
                CHK_A40(ta80); CHK_A40(ta81); CHK_A40(ta82); CHK_A40(ta83); CHK_A40(ta84); CHK_A40(ta85); CHK_A40(ta86); CHK_A40(ta87);
                CHK_A40(ta88); CHK_A40(ta89); CHK_A40(ta90); CHK_A40(ta91); CHK_A40(ta92); CHK_A40(ta93); CHK_A40(ta94); CHK_A40(ta95);
                CHK_A40(ta96); CHK_A40(ta97); CHK_A40(ta98); CHK_A40(ta99); CHK_A40(ta100); CHK_A40(ta101); CHK_A40(ta102); CHK_A40(ta103);
                CHK_A40(ta104); CHK_A40(ta105); CHK_A40(ta106); CHK_A40(ta107); CHK_A40(ta108); CHK_A40(ta109); CHK_A40(ta110); CHK_A40(ta111);
                CHK_A40(ta112); CHK_A40(ta113); CHK_A40(ta114); CHK_A40(ta115); CHK_A40(ta116); CHK_A40(ta117); CHK_A40(ta118); CHK_A40(ta119);
                CHK_A40(ta120); CHK_A40(ta121); CHK_A40(ta122); CHK_A40(ta123); CHK_A40(ta124); CHK_A40(ta125); CHK_A40(ta126); CHK_A40(ta127);
                CHK_A40(ta128); CHK_A40(ta129); CHK_A40(ta130); CHK_A40(ta131); CHK_A40(ta132); CHK_A40(ta133); CHK_A40(ta134); CHK_A40(ta135);
                CHK_A40(ta136); CHK_A40(ta137); CHK_A40(ta138); CHK_A40(ta139); CHK_A40(ta140); CHK_A40(ta141); CHK_A40(ta142); CHK_A40(ta143);
                CHK_A40(ta144); CHK_A40(ta145); CHK_A40(ta146); CHK_A40(ta147); CHK_A40(ta148); CHK_A40(ta149); CHK_A40(ta150); CHK_A40(ta151);
                CHK_A40(ta152); CHK_A40(ta153); CHK_A40(ta154); CHK_A40(ta155); CHK_A40(ta156); CHK_A40(ta157); CHK_A40(ta158); CHK_A40(ta159);
                CHK_A40(ta160); CHK_A40(ta161); CHK_A40(ta162); CHK_A40(ta163); CHK_A40(ta164); CHK_A40(ta165); CHK_A40(ta166); CHK_A40(ta167);
                CHK_A40(ta168); CHK_A40(ta169); CHK_A40(ta170); CHK_A40(ta171); CHK_A40(ta172); CHK_A40(ta173); CHK_A40(ta174); CHK_A40(ta175);
                CHK_A40(ta176); CHK_A40(ta177); CHK_A40(ta178); CHK_A40(ta179); CHK_A40(ta180); CHK_A40(ta181); CHK_A40(ta182); CHK_A40(ta183);
                CHK_A40(ta184); CHK_A40(ta185); CHK_A40(ta186); CHK_A40(ta187); CHK_A40(ta188); CHK_A40(ta189); CHK_A40(ta190); CHK_A40(ta191);
                CHK_A40(ta192); CHK_A40(ta193); CHK_A40(ta194); CHK_A40(ta195); CHK_A40(ta196); CHK_A40(ta197); CHK_A40(ta198); CHK_A40(ta199);
                CHK_A40(ta200); CHK_A40(ta201); CHK_A40(ta202); CHK_A40(ta203); CHK_A40(ta204); CHK_A40(ta205); CHK_A40(ta206); CHK_A40(ta207);
                CHK_A40(ta208); CHK_A40(ta209); CHK_A40(ta210); CHK_A40(ta211); CHK_A40(ta212); CHK_A40(ta213); CHK_A40(ta214); CHK_A40(ta215);
                CHK_A40(ta216); CHK_A40(ta217); CHK_A40(ta218); CHK_A40(ta219); CHK_A40(ta220); CHK_A40(ta221); CHK_A40(ta222); CHK_A40(ta223);
                CHK_A40(ta224); CHK_A40(ta225); CHK_A40(ta226); CHK_A40(ta227); CHK_A40(ta228); CHK_A40(ta229); CHK_A40(ta230); CHK_A40(ta231);
                CHK_A40(ta232); CHK_A40(ta233); CHK_A40(ta234); CHK_A40(ta235); CHK_A40(ta236); CHK_A40(ta237); CHK_A40(ta238); CHK_A40(ta239);
                CHK_A40(ta240); CHK_A40(ta241); CHK_A40(ta242); CHK_A40(ta243); CHK_A40(ta244); CHK_A40(ta245); CHK_A40(ta246); CHK_A40(ta247);
                CHK_A40(ta248); CHK_A40(ta249); CHK_A40(ta250); CHK_A40(ta251); CHK_A40(ta252); CHK_A40(ta253); CHK_A40(ta254); CHK_A40(ta255);
#undef CHK_A40
            if (hit40 && g_macro_n_a40 < R41_CAP_A40_MACRO) {
                g_macro_n_a40++;
                h=g; g=f; f=e; e=d+t1_40; d=c; c=b; b=a; a=a40_val;
                u32 hit = 0u, hit_m = 0u;
#define CHK_CORE(idx_m, tav) do { \
                    u32 eq = (u32)((idx_m) < g_ncores) & (u32)(a40_val == (tav)); \
                    hit |= eq; \
                    if (eq) hit_m = (idx_m); \
                } while (0)
                    CHK_CORE(0u, ta0);
                    CHK_CORE(1u, ta1);
                    CHK_CORE(2u, ta2);
                    CHK_CORE(3u, ta3);
                    CHK_CORE(4u, ta4);
                    CHK_CORE(5u, ta5);
                    CHK_CORE(6u, ta6);
                    CHK_CORE(7u, ta7);
                    CHK_CORE(8u, ta8);
                    CHK_CORE(9u, ta9);
                    CHK_CORE(10u, ta10);
                    CHK_CORE(11u, ta11);
                    CHK_CORE(12u, ta12);
                    CHK_CORE(13u, ta13);
                    CHK_CORE(14u, ta14);
                    CHK_CORE(15u, ta15);
                    CHK_CORE(16u, ta16);
                    CHK_CORE(17u, ta17);
                    CHK_CORE(18u, ta18);
                    CHK_CORE(19u, ta19);
                    CHK_CORE(20u, ta20);
                    CHK_CORE(21u, ta21);
                    CHK_CORE(22u, ta22);
                    CHK_CORE(23u, ta23);
                    CHK_CORE(24u, ta24);
                    CHK_CORE(25u, ta25);
                    CHK_CORE(26u, ta26);
                    CHK_CORE(27u, ta27);
                    CHK_CORE(28u, ta28);
                    CHK_CORE(29u, ta29);
                    CHK_CORE(30u, ta30);
                    CHK_CORE(31u, ta31);
                    CHK_CORE(32u, ta32);
                    CHK_CORE(33u, ta33);
                    CHK_CORE(34u, ta34);
                    CHK_CORE(35u, ta35);
                    CHK_CORE(36u, ta36);
                    CHK_CORE(37u, ta37);
                    CHK_CORE(38u, ta38);
                    CHK_CORE(39u, ta39);
                    CHK_CORE(40u, ta40);
                    CHK_CORE(41u, ta41);
                    CHK_CORE(42u, ta42);
                    CHK_CORE(43u, ta43);
                    CHK_CORE(44u, ta44);
                    CHK_CORE(45u, ta45);
                    CHK_CORE(46u, ta46);
                    CHK_CORE(47u, ta47);
                    CHK_CORE(48u, ta48);
                    CHK_CORE(49u, ta49);
                    CHK_CORE(50u, ta50);
                    CHK_CORE(51u, ta51);
                    CHK_CORE(52u, ta52);
                    CHK_CORE(53u, ta53);
                    CHK_CORE(54u, ta54);
                    CHK_CORE(55u, ta55);
                    CHK_CORE(56u, ta56);
                    CHK_CORE(57u, ta57);
                    CHK_CORE(58u, ta58);
                    CHK_CORE(59u, ta59);
                    CHK_CORE(60u, ta60);
                    CHK_CORE(61u, ta61);
                    CHK_CORE(62u, ta62);
                    CHK_CORE(63u, ta63);
                    CHK_CORE(64u, ta64);
                    CHK_CORE(65u, ta65);
                    CHK_CORE(66u, ta66);
                    CHK_CORE(67u, ta67);
                    CHK_CORE(68u, ta68);
                    CHK_CORE(69u, ta69);
                    CHK_CORE(70u, ta70);
                    CHK_CORE(71u, ta71);
                    CHK_CORE(72u, ta72);
                    CHK_CORE(73u, ta73);
                    CHK_CORE(74u, ta74);
                    CHK_CORE(75u, ta75);
                    CHK_CORE(76u, ta76);
                    CHK_CORE(77u, ta77);
                    CHK_CORE(78u, ta78);
                    CHK_CORE(79u, ta79);
                    CHK_CORE(80u, ta80);
                    CHK_CORE(81u, ta81);
                    CHK_CORE(82u, ta82);
                    CHK_CORE(83u, ta83);
                    CHK_CORE(84u, ta84);
                    CHK_CORE(85u, ta85);
                    CHK_CORE(86u, ta86);
                    CHK_CORE(87u, ta87);
                    CHK_CORE(88u, ta88);
                    CHK_CORE(89u, ta89);
                    CHK_CORE(90u, ta90);
                    CHK_CORE(91u, ta91);
                    CHK_CORE(92u, ta92);
                    CHK_CORE(93u, ta93);
                    CHK_CORE(94u, ta94);
                    CHK_CORE(95u, ta95);
                    CHK_CORE(96u, ta96);
                    CHK_CORE(97u, ta97);
                    CHK_CORE(98u, ta98);
                    CHK_CORE(99u, ta99);
                    CHK_CORE(100u, ta100);
                    CHK_CORE(101u, ta101);
                    CHK_CORE(102u, ta102);
                    CHK_CORE(103u, ta103);
                    CHK_CORE(104u, ta104);
                    CHK_CORE(105u, ta105);
                    CHK_CORE(106u, ta106);
                    CHK_CORE(107u, ta107);
                    CHK_CORE(108u, ta108);
                    CHK_CORE(109u, ta109);
                    CHK_CORE(110u, ta110);
                    CHK_CORE(111u, ta111);
                    CHK_CORE(112u, ta112);
                    CHK_CORE(113u, ta113);
                    CHK_CORE(114u, ta114);
                    CHK_CORE(115u, ta115);
                    CHK_CORE(116u, ta116);
                    CHK_CORE(117u, ta117);
                    CHK_CORE(118u, ta118);
                    CHK_CORE(119u, ta119);
                    CHK_CORE(120u, ta120);
                    CHK_CORE(121u, ta121);
                    CHK_CORE(122u, ta122);
                    CHK_CORE(123u, ta123);
                    CHK_CORE(124u, ta124);
                    CHK_CORE(125u, ta125);
                    CHK_CORE(126u, ta126);
                    CHK_CORE(127u, ta127);
                    CHK_CORE(128u, ta128);
                    CHK_CORE(129u, ta129);
                    CHK_CORE(130u, ta130);
                    CHK_CORE(131u, ta131);
                    CHK_CORE(132u, ta132);
                    CHK_CORE(133u, ta133);
                    CHK_CORE(134u, ta134);
                    CHK_CORE(135u, ta135);
                    CHK_CORE(136u, ta136);
                    CHK_CORE(137u, ta137);
                    CHK_CORE(138u, ta138);
                    CHK_CORE(139u, ta139);
                    CHK_CORE(140u, ta140);
                    CHK_CORE(141u, ta141);
                    CHK_CORE(142u, ta142);
                    CHK_CORE(143u, ta143);
                    CHK_CORE(144u, ta144);
                    CHK_CORE(145u, ta145);
                    CHK_CORE(146u, ta146);
                    CHK_CORE(147u, ta147);
                    CHK_CORE(148u, ta148);
                    CHK_CORE(149u, ta149);
                    CHK_CORE(150u, ta150);
                    CHK_CORE(151u, ta151);
                    CHK_CORE(152u, ta152);
                    CHK_CORE(153u, ta153);
                    CHK_CORE(154u, ta154);
                    CHK_CORE(155u, ta155);
                    CHK_CORE(156u, ta156);
                    CHK_CORE(157u, ta157);
                    CHK_CORE(158u, ta158);
                    CHK_CORE(159u, ta159);
                    CHK_CORE(160u, ta160);
                    CHK_CORE(161u, ta161);
                    CHK_CORE(162u, ta162);
                    CHK_CORE(163u, ta163);
                    CHK_CORE(164u, ta164);
                    CHK_CORE(165u, ta165);
                    CHK_CORE(166u, ta166);
                    CHK_CORE(167u, ta167);
                    CHK_CORE(168u, ta168);
                    CHK_CORE(169u, ta169);
                    CHK_CORE(170u, ta170);
                    CHK_CORE(171u, ta171);
                    CHK_CORE(172u, ta172);
                    CHK_CORE(173u, ta173);
                    CHK_CORE(174u, ta174);
                    CHK_CORE(175u, ta175);
                    CHK_CORE(176u, ta176);
                    CHK_CORE(177u, ta177);
                    CHK_CORE(178u, ta178);
                    CHK_CORE(179u, ta179);
                    CHK_CORE(180u, ta180);
                    CHK_CORE(181u, ta181);
                    CHK_CORE(182u, ta182);
                    CHK_CORE(183u, ta183);
                    CHK_CORE(184u, ta184);
                    CHK_CORE(185u, ta185);
                    CHK_CORE(186u, ta186);
                    CHK_CORE(187u, ta187);
                    CHK_CORE(188u, ta188);
                    CHK_CORE(189u, ta189);
                    CHK_CORE(190u, ta190);
                    CHK_CORE(191u, ta191);
                    CHK_CORE(192u, ta192);
                    CHK_CORE(193u, ta193);
                    CHK_CORE(194u, ta194);
                    CHK_CORE(195u, ta195);
                    CHK_CORE(196u, ta196);
                    CHK_CORE(197u, ta197);
                    CHK_CORE(198u, ta198);
                    CHK_CORE(199u, ta199);
                    CHK_CORE(200u, ta200);
                    CHK_CORE(201u, ta201);
                    CHK_CORE(202u, ta202);
                    CHK_CORE(203u, ta203);
                    CHK_CORE(204u, ta204);
                    CHK_CORE(205u, ta205);
                    CHK_CORE(206u, ta206);
                    CHK_CORE(207u, ta207);
                    CHK_CORE(208u, ta208);
                    CHK_CORE(209u, ta209);
                    CHK_CORE(210u, ta210);
                    CHK_CORE(211u, ta211);
                    CHK_CORE(212u, ta212);
                    CHK_CORE(213u, ta213);
                    CHK_CORE(214u, ta214);
                    CHK_CORE(215u, ta215);
                    CHK_CORE(216u, ta216);
                    CHK_CORE(217u, ta217);
                    CHK_CORE(218u, ta218);
                    CHK_CORE(219u, ta219);
                    CHK_CORE(220u, ta220);
                    CHK_CORE(221u, ta221);
                    CHK_CORE(222u, ta222);
                    CHK_CORE(223u, ta223);
                    CHK_CORE(224u, ta224);
                    CHK_CORE(225u, ta225);
                    CHK_CORE(226u, ta226);
                    CHK_CORE(227u, ta227);
                    CHK_CORE(228u, ta228);
                    CHK_CORE(229u, ta229);
                    CHK_CORE(230u, ta230);
                    CHK_CORE(231u, ta231);
                    CHK_CORE(232u, ta232);
                    CHK_CORE(233u, ta233);
                    CHK_CORE(234u, ta234);
                    CHK_CORE(235u, ta235);
                    CHK_CORE(236u, ta236);
                    CHK_CORE(237u, ta237);
                    CHK_CORE(238u, ta238);
                    CHK_CORE(239u, ta239);
                    CHK_CORE(240u, ta240);
                    CHK_CORE(241u, ta241);
                    CHK_CORE(242u, ta242);
                    CHK_CORE(243u, ta243);
                    CHK_CORE(244u, ta244);
                    CHK_CORE(245u, ta245);
                    CHK_CORE(246u, ta246);
                    CHK_CORE(247u, ta247);
                    CHK_CORE(248u, ta248);
                    CHK_CORE(249u, ta249);
                    CHK_CORE(250u, ta250);
                    CHK_CORE(251u, ta251);
                    CHK_CORE(252u, ta252);
                    CHK_CORE(253u, ta253);
                    CHK_CORE(254u, ta254);
                    CHK_CORE(255u, ta255);
#undef CHK_CORE
                if (hit) {
                    state8_t cv1;
                    cv1.w[0] = a + IV0; cv1.w[1] = b + IV1;
                    cv1.w[2] = c + IV2; cv1.w[3] = d + IV3;
                    cv1.w[4] = e + IV4; cv1.w[5] = f + IV5;
                    cv1.w[6] = g + IV6; cv1.w[7] = h + IV7;
                    b0.w[15] = w15;
                    if (confirm_candidate_r41(b0, cv1, hit_m)) return 1u;
                }
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r41(void) {
    const u64 lim_hi = R41_G_MACRO_HI, lim_lo = R41_G_MACRO_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        g_macro_n_a16 = 0u;
        g_macro_a16_open = 1u;
        g_macro_n_a40 = 0u;
        for (u32 mw = 0u; mw < R41_K_MACRO; mw++) {
            if (run_window_r41()) return 1u;
        }
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r41_b31_routeB_twophase_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
    sha256_ctr_init_coins(coins0, coins1, coins2, coins3, coins4, coins5, coins6, coins7);
    g_ncores    = 0u;
    g_r41_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r41();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`, All 8 Manifest Experiments)

All 8 manifest experiments below are pure-Python stdlib deterministic consistency/replication checks (`0` file reads, `0` compiler calls, `0` hardcoded census replay scripts, `2x` byte-identical across 256 organizer-seeded trials); none enters any charged probability or gate bound.

- `r41-b31-routeB-consistency` (`experiments/verify_r41_b31_routeB.py`): `hoist41_ok=1`, `core18_ok=1`, `bw14_ok=1`, `sched7_ok=7`, `br1_bij_8192_ok=1`, `f13_gray32_ok=1`, `cg25_64w16_ok=1`, `bp_uncap=109949`, `bp_cap=2048`, `r6_dfs_max_it=101655293`, `h8_exp_1x=21953.125`, `h8_exp_1p25x=7697.601`, `h8_exp_1p5x=1186.912`, `h11_pois_gt12_e10=7.3688`, `all_kat_ok=1`
- `r41-b31-fips-s27-witness` (`experiments/verify_r41_fips_s27_witness.py`): `fips_sched_dw_ok=1`, `s17_backsolve_ok=1`, `s19_r18_det_ok=1`, `s26_only_h_msb=1`, `s27_r26_cancel_eq=1`, `s41_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=53`, `p2_prefix_hits=10`, `backsolve_s5_ok=1`, `mask_hit_ok=1`
- `r41-v6h-h6-panel` (`experiments/verify_r41_v6h_h6_panel.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_1f=0.41497`, `p_eb99_1f=0.425306`, `coh_min_p_os99=0.405014`, `anova_F=1.202762`, `tost90_b=0.047645`, `f26_given_41r=0.12406`, `R_mean=13.936213`, `a_g8=0`, `r_g8=0`, `r_nocore=0`, `fail_cnt=0`, `complete=1`
- `r41-v6h-h1-h2-live` (`experiments/verify_r41_v6h_h1_h2_live.py`): `h1_draws=2048`, `h1_par_err=0`, `h1_max_bit_z=2.4307`, `h1_col16=0`, `h1_col24=0`, `h2_f5_lo2=962`, `h2_w15_lo2=504`, `h2_sg_lo2=522`, `h2_joint=67`, `h2_exp_jnt=60.3415`, `h2_jnt_ratio=1.1103`, `complete=1`
- `r41-v6h-h4-h8-reduced` (`experiments/verify_r41_v6h_h4_h8_reduced.py`): `h4_ctx=1024`, `p_sol8=1007`, `q_sol8=1010`, `rho8=0.997`, `p_sol12=980`, `q_sol12=1120`, `rho12=0.875`, `p_sol16=1098`, `q_sol16=1252`, `rho16=0.877`, `h8_lo8_hits=4`, `complete=1`
- `r41-v6k-h11-real` (`experiments/verify_r41_v6k_h11_real.py`): `h11_wins=32`, `h11_arr_sum=15`, `h11_disp=1.2366`, `h11_key_col=0`, `h11_bank_uniq8=15`, `h11_p2_draws=64`, `h11_p2_hits=4`, `h11_p2_ovl=0`, `h11_ovl_rate=0.0`, `h11_p_union_th=0.979024`, `complete=1`
- `r41-v8-h8-h10-live-regen` (`experiments/verify_r41_v8_h8_h10_regen.py`): `n8_outers=16`, `mean_q=27.5`, `mean_p14=28.938`, `mean_p15=41.188`, `mean_ex1=57.125`, `eq14_hits=0`, `trips_h8=0`, `h8_cp99_ucb=0.250106`, `n10_outers=256`, `eq14_lo4=10`, `f13_lo4=0`, `trips_h10=0`, `h10_cp99_ucb=0.017828`, `f13_in_capped=0`, `f13_in_uncapped=0`
- `r41-v8-integrated-kat` (`experiments/verify_r41_v8_kat.py`): `kat_bad=0`, `g_pre15_chk=22`, `g_pre15_dual=28`, `g_post14_chk1=25`, `g_post14_dual=31`, `g_carry=55`, `g_lfsr4=1`, `g_eq4_1=3`, `g_inc14=25`, `g_inc15=27`, `g_S0=64`, `g_S1=64`, `g_r40_lo16=845`, `g_chk16_16b=511`, `g_or16_gate=16`, `coins_ctr_ok=1`

Archival participant-run `262,144`-block (`268,435,456`-outer) `BitSlice-Unified` H8 census per-block means and SDs (Table 4.1, `kat_65536_bad = 0`, `0 / 262,144` block trips):
- `quad_hi` (`P1_WIN_CAP_Q_HI`): `mean_blk = 2388.639927`, `sd_blk = 118.643887`, `eb99_blk = 2390.004928`, `trips = 0/262144`.
- `pair14_hi` (`P1_WIN_CAP_P14_HI`): `mean_blk = 2627.556416`, `sd_blk = 172.866863`, `eb99_blk = 2629.315055`, `trips = 0/262144`.
- `pair15_hi` (`P1_WIN_CAP_P15_HI`): `mean_blk = 3762.290371`, `sd_blk = 204.465085`, `eb99_blk = 3764.278401`, `trips = 0/262144`.
- `ex1_hi` (`P1_WIN_CAP_EX1_HI`): `mean_blk = 4905.591881`, `sd_blk = 333.833831`, `eb99_blk = 4909.022770`, `trips = 0/262144`.
- `eq14` (`P1_WIN_CAP_EQ14`): `mean_blk = 63.866764`, `sd_blk = 44.613156`, `eb99_blk = 64.316561`, `trips = 0/262144`.
