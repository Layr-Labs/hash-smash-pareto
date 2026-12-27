# SHA-256 R = 43 v5c (`R43-P7` `FORTRESS-3B` `BitSlice-Unified v4` `58/41` + Per-Outer Fresh 256-Bit SHA-256 CTR + 100% Whole-Unit Deterministic `B_det` Caps + `M_max = 12` Campbell Shared-Draw Engine + `75`g Exact `F_7`) — `152.095002294702` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r43-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_43 = 66771`, `N_43 = 74831`, `target_config_sha256 = 8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`).
- **Probability Space (Fresh Independent Algorithmic Coins Input + Per-Outer 256-Bit Non-Wrapping CTR, Fixed Selected Target):** For the fixed selected target `sha256-r43-prefix-v1`, the exhibited entry point `u32 r43_r43p7_v5c_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` receives 256 fresh independent uniform random bits as explicit input arguments (`coins0..coins7`). The claimed success probability (`>= 0.39`) is defined strictly over the uniform choice of these fresh input coins `(coins0..coins7)`. On entry, `sha256_ctr_init_coins(coins0..coins7)` compresses keyed Block 0 `M0 = (coins0..coins7, 0x52343356u, 0x35435452u, 0..0)` once into `g_rng_iv_0..7` (billed in `top_ctr_init_*` and `top_level_dispatcher`) and zeroes the **256-bit CTR counter** `(g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3)`. EVERY pseudorandom word in both Phase 1 and Phase 2 is produced deterministically from `(g_rng_iv_0..7, 256-bit CTR counter)` through the exhibited, stock-cap-counted 64-round FIPS-180-4 SHA-256 Block-1 compression `sha256_ctr_rng_256()` (`M1 = (ctr_256, 0x80000000u, 0..0, 768u)`, exact standard 2-block `SHA-256(M0 || ctr_256)`, zero auxiliary PRNG, `nm -u = EMPTY`). Crucially, **every single one of the `2^85` Phase-1 outers per window (`2^28` independent `2^57`-outer epochs) invokes `sha256_ctr_rng_256()` freshly for its own independent 256-bit draw (`u0..u5`)** with zero PRF output sharing across outers. Total generator calls across the entire run are `P1_G_WIN * (2^85 + 1688849860263937) + R43_G_WIN * 524,288 = 1342118947970244319078661110483861194740006273` (`2^149.9113`, more than `106` bits below the `2^256` counter period, and `256 > time_log2 = 152.095002294702` by over `103` bits), so all generator inputs remain distinct and the 256-bit CTR counter cannot wrap within the charged run. Treating the keyed `SHA-256(M0(coins) || ctr_256)` stream as independent uniform across distinct counter values is a declared PRF heuristic (`H1`, `H4`, `H11`); the 9 deterministic public-seed sandbox experiments (`H12`, driving the keyed 2-block 64R CTR with the public seed passed as `coins0..coins7`) serve strictly as reproducibility and reduced-scale diagnostic evidence and do not supply algorithmic randomness.
- **Exact Ledger Totals:** `absolute_gate_work_bound = 407141865114136160796385895991930618231723629283109` gates, **`time_log2 = 152.095002294702`**, **`board_score = 152.095002294702`**, `preprocessing_log2 = 151.481043563674`, `online_log2 = 150.566340370180`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Profile Reference & `FORTRESS-3B` Margin (`sha256-r43-prefix-v1`, `memory_log2_bytes = 20`):** Sets `baseline_improved = sha256-r43-nominal-v2` (`nominal-reference-only` `128` b) per profile schema and sits well below the `2^256` output space, while retaining full `+1.000000 b` (`rho_chain_eff >= 0.500000`) H4 reserve (`H4 = 148.251256` b/outer) plus **`FORTRESS-3B` fixed-bound H4 immunity of `+3.050` b** total above `147.251256` b (`+2.050` b additional cushion beyond `+1.000 b`, holding `p_os99_288 = 0.405124 > 0.39` and `p_os99_strat = 0.400542 > 0.39` even at `Delta_P1 = +3.0000 b` / `rho_chain_eff = 0.1250`), and **`+2.667` b fixed online margin**.
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 34690647182665252225` (`2^85` independent fresh-PRF outers/win structured as `2^28` independent `2^57`-outer epochs of `2^54` disjoint `8`-outer checkpoint groups with ZERO per-group early-exit caps and wrap-proof `u32`/`u64` counters, `B_WIN_P1 = 7668551978498437372874538462886` g/win = `198,227.42` g/outer = `2.9688` `D_43`/outer, `B_PRE = 266027031088018862306937828588394768845534991421350` g); `R43_G_WIN = 170779051133149208853707927587127296` (`2^18` independent sub-windows x `2^16` draws = `2^34` draws/win across up to `M_max = 12` pairwise-distinct cores, `B_WIN_P2_TOT = 826300609411959` g/win = `48,097.03` g/draw = `0.7203` `D_43`/draw, `B_ONLINE = 141114834026117298489448067403535849386188637732864` g, `target_compressions = 1572866 * 170779051133149208853707927587127296` @ `N_43 = 74831`); `top_ctr_init = 121072` g; `top_level_dispatcher = 7823` g.
- **Fixed Target-Independent SHA-256 Specification Constants (Verified Algebraically):** `R43_DW7 = 0xffff7ce0u` (`|F_7| = 466944` = `13.167074 b`, `R43_W7_WIT = 0x4008d650u`), `R43_TGT8 = 0x8154c4a0u`, `R43_W18_L = 0xfd0c39adu`, `R43_K6_SUP = 0x40a11494u` (`64`-word disjoint-support `k6`), `CORE_ME4_2Q = 0x200c2000u`, `CORE_VE4_2Q = 0x20040000u`, and the `dim = 28` joint `F_17_joint x Br1(W[16])` affine basis (`VEC28`). Every constant is an explicit fixed specification parameter verified algebraically.
- **Exhibited C99 Binary & Memory Envelope:** `r43_r43p7_v5c.c` (`236,175` B, SHA-256 `bfc211a93cd856c475de384032023243a18e1b401444e77b85107d75f5c4094d`), compiled cleanly under both `-O2 -ffreestanding -Wall -Wextra -Werror` and `-Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, **`nm -u = EMPTY`** (zero external symbols); unified peak memory **`240,811 B <= 1,048,576 B`** (`807,765 B` spare; `.text = 138,255 B`, `.bss = 92,780 B` including the `18,432 B` `ab = 4` `M_max = 12` SoA core bank, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `9,232 B`, architectural register state `512 B` — this envelope counts the live scalar register working state in the bytes).
- **Fresh-Coin Success Probability vs. 99% Panel Confidence (Per-Outer Independent PRF + 100% Whole-Unit Deterministic `B_det` Cap Reserves + Exact `M_max = 12` Campbell Pointwise Bound):** Under declared `H4` and `H11`, every single one of the `2^85` outers in a Phase-1 window draws its own fresh independent 256-bit output from `sha256_ctr_rng_256()` (zero PRF sharing across outers) and succeeds independently with core density `p_outer >= 2^-148.251256`, so each `2^85`-outer Phase-1 window has nonempty emission probability `p_win = 1 - (1 - p_outer)^(2^85) >= 1 - exp(-2^85 * p_outer) >= 9.109083446500e-20` by `1 - x <= exp(-x)` (zero within-window outer coupling). Every Phase-1 per-group early exit is removed (`0.0000e+00` per-group truncation), EVERY SINGLE cap across both phases (all 5 per-epoch Stage-0 caps, all 8 downstream Phase-1 `u64` caps, and all 3 Phase-2 macro caps) explicitly reserves the **entire hitting independent unit's deterministic maximum `B_det`** (`C_rem = C - B_det`, ZERO conditioning transfer, ZERO Tier-2 caps!), and the grand whole-unit-`B_det` cap-loss budget `4.7327e-06` (`2x` stress `9.4653e-06 < 5.0000e-05`) is deducted conservatively inside `EPS_CAP_TOTAL = 5e-5`. Across `P1_G_WIN = 34690647182665252225` independent windows, emitting windows `N ~ Bin(P1_G_WIN, p_win)` have mean `lam = P1_G_WIN * p_win = 3.160000`. Retaining `min(N, 12)` pairwise-distinct cores (`M_max = 12`, key-collision loss `<= 66 * 2^-64 = 3.58e-18`), the exact pointwise identity `1 - (1 - q)^min(N, 12) >= 1 - (1 - q)^N - (1 - q)^12 * 1_{N >= 13}` combined with `(1 - p_win * q)^P1_G_WIN <= exp(-lam * q)`, independent-Bernoulli Chernoff `Pr(N >= 13) <= exp(13 - lam) * (lam / 13)^13 = 1.9414e-04` (giving effective truncation deduction `(1 - q_os99)^12 * Pr(N >= 13) <= 5.0449e-10`), and deduction of `EPS_CAP_TOTAL = 5e-5` yields 99.0% panel LCBs over the archival 288-core unmodified 43R FIPS-180-4 panel (`R_2q_mean = 18.226797`, `130,364` 43R hits, `F_28|43R = 16235/130364 = 0.124536`): **`p_os99_288 = 0.874763`**, **`p_os99_strat = 0.870861`**, **`p_eb99_bg1 = 0.886931`**, and single-cohort 96-core LCBs **`[0.866302, 0.876692, 0.869364]`** (all 3 cohort LCBs `> 0.800 >> 0.39`). Holdout claim: none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

## 2. Exact Direct Gate Components & Complete 2-Input Boolean Circuit Derivations
Every `direct_gate_components` ID in `gate-ledger.json` (11 total) is listed verbatim below with its exact gate-by-gate lowering from the exhibited C99 body (`AND`/`OR`/`XOR` = 1 g; `NOT` / constant wire tap / constant bit-shift = 0 g) and exact `3*(dc + wb) + frame` derivation:

- `p1_ctrl_wb_frame_direct` = `34690647182665252225` * `665072215191831272471884535781` = `3 * 47286189574728535168368821340 (dc) + 3 * 119738047777314861354733671812 (wb) + 163999503135701082902577056325 (frames)` g/win (`K_f = 1 -> 3 g/call` on all 22 acyclic `dfs_v5c_0..21` + `eq16_leaf_r43v5c`, exact `3 * K_f` frames on `W_a = 0, W_r = 0` `inc_p1_*_hi` helpers, plus exact `sha256_ctr_rng_256` and cold-helper frames).
- `p1_bool_v5_d1_const` = `34690647182665252225` * `8356095265176316855569088512` = `38685626227668133590597632 * (43 [CORE_DE18] + 2 * 57 [R43_NEG_K15] + 59 [R43_DW7P15])` = `38685626227668133590597632 * 216` g/win (exact `2*(31 - tz(K)) - 1` constant-adder lowering).
- `p1_bool_v4_quad` = `34690647182665252225` * `409780574853619809336206304070` = `1361397258649899698791383070 * (1 [lfsr5] + 4 [eq5_1] + 8 [pre_cs] + 6 * 4 [cond_tog] + 2 * 50 [pre17_from_cs] + 4 * 41 [post16_v4])` = `1361397258649899698791383070 * 301` g/win (exact `W_Q_CALLS = 31 * 43916040601609667702947840 + 30`, with `W_Q_HI = 2^28 * (P1_EP_CAP_Q_HI + B_det)` since `g_p1_q_lo` is initialized once per window to `1u`).
- `p1_bool_v4_pair16` = `34690647182665252225` * `229174086240430863504736522734` = `1497869844708698454279323678 * (1 [lfsr5] + 4 [eq5_1] + 58 [pre17_v4] + 2 * 4 [cond_tog] + 2 * 41 [post16_v4])` = `1497869844708698454279323678 * 153` g/win (exact `W_P16_CALLS = 31 * 48318382087377369492881408 + 30`).
- `p1_bool_v4_pair17` = `34690647182665252225` * `435323416521894831515219531722` = `2144450327694063209434578974 * (1 [lfsr5] + 4 [eq5_1] + 8 [pre_cs] + 2 * 4 [cond_tog] + 2 * 91 [slice1_from_cs])` = `2144450327694063209434578974 * 203` g/win (exact `W_P17_CALLS = 31 * 69175817022389135788212224 + 30`).
- `p1_bool_v4_ex1` = `34690647182665252225` * `290786465919154565803791092784` = `2796023710761101594267222046 * (1 [lfsr5] + 4 [eq5_1] + 99 [slice1_v4])` = `2796023710761101594267222046 * 104` g/win (exact `W_EX1_CALLS = 31 * 90194313250358115944103936 + 30`).
- `p1_bool_v4_inc_hi` = `34690647182665252225` * `11534054145418748296322613248` = `43916040601609667702947840 * 29 [bool_inc16] + 48318382087377369492881408 * 47 [bool_inc25] + 69175817022389135788212224 * 49 [bool_inc26] + 90194313250358115944103936 * 51 [bool_inc27]` g/win (wrap-proof half-adder incrementers strictly wider than `B_det` per 8-outer group, executed deterministically once every 31 LFSR ticks across all `2^28` epochs).
- `p2_ctrl_wb_frame_direct` = `170779051133149208853707927587127296` * `3754042922199` = `3 * 54629526153 (dc) + 3 * 1191651031552 (wb) + 15201249084 (frames)` g/win (Phase-2 dc/wb + call frames including `sha256_ctr_rng_256`, `run_window_r43`, `check_f7_hits_r43`, `confirm_candidate_r43`, and the external caller-side call/return interface of `compress43_reg`; `compress43_reg` internal body is charged exclusively in `target_compressions`).
- `p2_bool_a3_sweep` = `170779051133149208853707927587127296` * `62586263437312` = `17179869184 * (1359 [23x K43 const adders] + 4 * 108 [bool_add_u32_u16] + 23 * 54 [bool_s1_54] + 10 * 61 [bool_s0_61])` = `17179869184 * 3643` g/win (exact gate-by-gate lowering in Table 2.1).
- `p2_bool_f7_exact12` = `170779051133149208853707927587127296` * `15874199126016` = `17179869184 * (12 * 75 [bool_chk_f7_exact] + 24 [bool_pack12_any])` = `17179869184 * 924` g/win (exact 12-core `F_7(0xffff7ce0)` filter lowering in Table 2.1).
- `top_level_dispatcher` = `2190 + 1343 + 4290` = `7823` gates — exact gate-by-gate lowering of every statement in `r43_r43p7_v5c_attack(coins0..coins7)` (including `sha256_ctr_init_coins(coins0..7)` call frame + 512-bit write-enable for `g_rng_iv_0..7` and 256-bit CTR counter `g_rng_ctr_0..3`) and the one-time outer boundary init/exit (including 12-core `act_mask`) of `phase1_collect_routeB_cores()` and `phase2_online_r43()` (Table 2.2 below; one-time `sha256_ctr_init_coins` stock ops in Table 2.2B).

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering (`BitSlice-Unified v4` + Wrap-Proof `bool_inc16/25/26/27` + Phase-2 A3 + Exact 75g `F_7`)
| Circuit Primitive | Sub-Operation (from Exhibited C99 Body) | Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT` = 0 g) | Gates |
|---|---|---|---:|
| `bool_pre_cs_b` (`p1_bool_v4_quad`, `p1_bool_v4_pair17`) | 4x shared outer^borrow (`x0..3 = c^b`, `b0..3 = (~c)&b`) | `4 * (1 XOR + 1 AND)` | **`8`** |
| `bool_pre17_from_cs_b` (`p1_bool_v4_quad`) | 4x `u17` borrow (`12`) + 2x masked `SUB1` (`12`) + `xa/mR/mL/cR/cL` (`8`) + 2x `FA` `pA8` (`10`) + 4x `x/bx/z/g` (`8`) | `12 + 12 + 8 + 10 + 8` | **`50`** |
| `bool_pre17_v4_b` (`p1_bool_v4_pair16`) | Direct composition `bool_pre_cs_b + bool_pre17_from_cs_b` | `8 + 50` | **`58`** |
| `bool_post16_v4_b` (`p1_bool_v4_quad`, `p1_bool_v4_pair16`) | 2x `e12` (`6`) + 2x `a8` (`6`) + `maj/ch` (`8`) + 2x `FA` + `bok` (`11`) + `FA(c0_,c1_,c0)` + inductive `c2&c1==0` collapse (`10`) | `6 + 6 + 8 + 11 + 10` | **`41`** |
| `bool_slice1_from_cs_b` (`p1_bool_v4_pair17`) | Direct composition `bool_pre17_from_cs_b + bool_post16_v4_b` | `50 + 41` | **`91`** |
| `bool_slice1_v4_b` (`p1_bool_v4_ex1`) | Direct composition `bool_pre_cs_b + bool_pre17_from_cs_b + bool_post16_v4_b` | `8 + 50 + 41` | **`99`** |
| `bool_lfsr5` (`p1_bool_v4_quad/pair16/pair17/ex1`) | 5-bit maximal LFSR `x^5 + x^3 + 1` (period `31`, range `1..31`) | `1 XOR` (`(x>>4) ^ (x>>2)`) + free wire shift (`5b wb`) | **`1`** |
| `bool_eq5_1` (`p1_bool_v4_quad/pair16/pair17/ex1`) | Exact 5-bit wrap detector `(x & 0x1F) == 1` | `3 OR + 1 AND` (`0g` NOT) | **`4`** |
| `bool_inc16` / `bool_inc25` / `bool_inc26` / `bool_inc27` (`p1_bool_v4_inc_hi`) | Wrap-proof 16b/25b/26b/27b HA ripple `(x + 1) & mask` (`> B_det`, 1/31 calls) | `2*n - 3`: `29` / `47` / `49` / `51` | **`29`/`47`/`49`/`51`** |
| `bool_cond_tog_0..27` (`p1_bool_v4_quad/pair16/pair17`) | Sparse SSA toggle `w ^ (br ? VEC28[lv] : 0)` | `hw(VEC28[lv]) <= 4` 2-input `XOR` gates (`0 wb`) | **`4`** |
| `bool_add_const32_k` (`p1_bool_v5_d1_const`) | 4 constant adders in `D1_outer_v5` (`tz = 9, 2, 2, 1`) | `43 + 57 + 57 + 59` (`2*(31 - tz) - 1` each) | **`216`** |
| `bool_add_const32_k` (`p2_bool_a3_sweep`) | 23 `K43[19,21..42]` constant adders (`tz`: 11x `0`=`61g`, 7x `1`=`59g`, 3x `2`=`57g`, 1x `3`=`55g`, 1x `5`=`51g`) | `11*61 + 7*59 + 3*57 + 55 + 51` | **`1,359`** |
| `bool_add_u32_u16` (`p2_bool_a3_sweep`) | 32b + 16b ripple adder (`1 HA + 15 FA + 15 HA + 1 XOR`) | `2 + 15*5 + 15*2 + 1` (x 4 calls = `432` g) | **`108`** |
| `bool_s1_54` / `bool_s0_61` (`p2_bool_a3_sweep`) | Exact `s1` (`22*2 + 10*1`) / `s0` (`29*2 + 3*1`) XOR trees | `54` (x 23 = `1,242` g) / `61` (x 10 = `610` g) | **`54` / `61`** |
| `bool_chk_f7_exact` (`p2_bool_f7_exact12`) | Exact `ds0_add(w, 0xffff7ce0) == 0xdf37ef5e` (0 FPs over all `2^32` inputs!) | `2 carry + 1 k3 + 12 lin/carry-ok + 24 u_j XOR + 36 clause/AND` (x 12 = `900` g) | **`75`** |
| `bool_pack12_any` (`p2_bool_f7_exact12`) | 12b active-core mask AND (`12`) + 12-way OR tree (`11`) + open_bit AND (`1`) | `12 + 11 + 1` | **`24`** |
| `bool_bit_flip1` / `bool_concat_hi16_lo16` | `NOT` / disjoint-bit wire concat | `0` 2-input gates | **`0`** |

### Table 2.2: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`7823` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3` / Stock Caps) | Gates |
|---|---|---:|
| `r43_r43p7_v5c_attack(): sha256_ctr_init_coins(coins0..7)` | `K_f=1, W_a=256, W_r=0` call-frame (`3`) + `dc=0` (`0`) + `wb=512` (`8*32` `g_rng_iv_0..7` + `4*64` `g_rng_ctr_0..3` = `1536`) (stock ops in Table 2.2B) | `1,539` |
| `r43_r43p7_v5c_attack(): g_ncores = g_r43_found = 0u` | `2 x 32`-bit write-enable muxes (`2 * 3 * 32`) | `192` |
| `r43_r43p7_v5c_attack(): call p1 + branch + return p2` | `99 (p1 frame) + 162 (if !p1) + 198 (p2 frame + ret)` | `459` |
| `phase1_collect_routeB_cores()` boundary | `384 (hi/lo init) + 639 (+1 while exit) + 320 (return select)` | `1,343` |
| `phase2_online_r43()` boundary + 12-core `act_mask` | `384 (hi/lo) + 96 (act_mask=0) + 12*(125+32+3+96) + 639 (+1 exit) + 99 (ret)` | `4,290` |
| **Total `top_level_dispatcher`** | `1539 + 192 + 459 + 1343 + 4290 = 2190 + 1343 + 4290` | **`7823`** |

- **Strictly Disjoint Top-Level & Phase Partition (Zero Shared-Event Double-Counting):** Every operation and call-frame event is charged in exactly one ledger component. One-time startup `sha256_ctr_init_coins(coins0..7)` integer ops are billed exclusively in `top_ctr_init_*` (Table 2.2B), while its single call-frame (`3` g) and `512`-bit write-enable (`1,536` g) plus the one-time call frames and outer boundary init/exit of `phase1_collect_routeB_cores()` and `phase2_online_r43()` are billed exclusively in `top_level_dispatcher` (`7,823` g, never repeated in `p1_*` or `p2_*`).

### Table 2.2B: One-Time `sha256_ctr_init_coins` Keyed Block-0 Compression Stock Caps (`count = 1`, Total `121072` Gates)
| Ledger Category | Count | Unit Cap (g) | Gates |
|---|---:|---:|---:|
| `top_ctr_init_int32_add` | `600` | `154` | `92400` |
| `top_ctr_init_int32_and` | `256` | `32` | `8192` |
| `top_ctr_init_int32_or` | `128` | `32` | `4096` |
| `top_ctr_init_int32_xor` | `512` | `32` | `16384` |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58 `iterations + 1` Terminating Exit Tests)
Every counted `for`/`while` loop in `r43_r43p7_v5c.c` bills `iterations + 1` terminating exit tests (`int32_ucompare` / `int64_ucompare`) and `+ 1` terminating exit control decision (`dc`): `P1_WIN_EPOCHS + 1`, `P1_WIN_SUPER + 1`, `P1_WIN_BATCHES + 1`, and `P1_BATCH_OUTERS + 1` in Phase 1, `R43_K_MACRO + 1` in `A1_macro_ctrl`, `R43_WIN_DRAWS + 1` in `A2_s15_hoist_preload` + `A3_sweep_r16_42`, `R43_MAX_CORES + 1` in `A4a_check_f7_hits_wc`, and `+ 1` on every bounded helper loop in `D5a..D8`.
- **Complete Addressed-Memory Bank Coverage (`LOOPREAD = 0`, `LOCALARRAY = 0`, `BANKSELECT = 0`, `ROMREAD = 0`, `BANKCOVER = 0`):** Stage-0 (`phase1_run_window`, `dfs_v5c_0..21`, `eq16_leaf_r43v5c`), `find_rch_exact` (`r = 12, 11, 10`), `sha256_ctr_init_coins()`, `sha256_ctr_rng_256()`, and the Phase-2 hot sweep (`run_window_r43` hoisting `g_c_C7B[0u..11u]` via compile-time literal indices!) use zero runtime-indexed arrays. Every runtime-indexed static `.bss` global array in `r43_r43p7_v5c.c` is mapped 1-to-1 by verbatim identifier in Table 3.3B to explicit `addressed_memory_caps` rows in Tables 3.3 and 3.6, and ALL cold helpers are extracted to single-depth loops (`0` nested-loop bank reads, `0` runtime-indexed automatic arrays, `0` unpriced bank selections).

### Table 3.1: Phase-1 Per-`2^85`-Outer Window Breakdown (`2^28` Independent `2^57`-Outer Epochs = `2^85` i.i.d. Fresh-PRF Outers in `2^82` Uncapped `8`-Outer Checkpoint Groups, `B_WIN_P1 = 7668551978498437372874538462886` g/win = `198,227.42` g/outer, `iterations + 1` terminating exit tests included)
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_ep_sup_ctrl` | `1` | `216172788556234796` | `2305843112292911104` | `0` | `27363871959478711813` |
| `D0a_p1_ctr_rng_256` | `38685626229356983450861569` | `6` | `512` | `0` | `4817095492453302222317831710311` |
| `D1_batch_ctrl` | `4835703278458516698824704` | `16` | `512` | `0` | `25155328454541203867286110208` |
| `D1_outer_v5` | `38685626227668133590597632` | `5` | `832` | `216` | `747135499334954664035212066816` |
| `D2_v4_quad` | `1361397258649899698791383070` | `12` | `11` | `301` | `503716985700462888552811735900` |
| `D2_v4_pair16` | `1497869844708698454279323678` | `6` | `7` | `153` | `287591010184070103221630146176` |
| `D2_v4_pair17` | `2144450327694063209434578974` | `6` | `7` | `203` | `518956979301963296683168111708` |
| `D2_v4_ex1` | `2796023710761101594267222046` | `3` | `5` | `104` | `357891034977421004066204421888` |
| `D2_v4_inc_hi16` | `43916040601609667702947840` | `0` | `16` | `29` | `3381535126323944413126983680` |
| `D2_v4_inc_hi25` | `48318382087377369492881408` | `0` | `25` | `47` | `5894842614660039078131531776` |
| `D2_v4_inc_hi26` | `69175817022389135788212224` | `0` | `26` | `49` | `8785328761843420245102952448` |
| `D2_v4_inc_hi27` | `90194313250358115944103936` | `0` | `27` | `51` | `11905649349047271304621719552` |
| `D3_f15_32const` | `2442763226060752303423488` | `36` | `1152` | `0` | `149751156810428359209073508352` |
| `D5a_f15_setup_dp` | `36028797018963968` | `256` | `2048` | `0` | `84487889297440694599680` |
| `D5b_eq14_dfs_iters` | `4611686018427387904` | `12` | `256` | `0` | `137621934161910109831168` |
| `D5c_f14_roots` | `1125899906842624` | `128` | `1024` | `0` | `273496849970769166336` |
| `D6_ext13_c96` | `2251799813685248` | `4194368` | `8388608` | `0` | `244744419909901296697606144` |
| `D6b_rch_r12_r10` | `6756500026425344` | `17180000320` | `274882101504` | `0` | `57486799881253125834846240768` |
| `D7_stage3_r8_c64` | `1688849860263937` | `268435712` | `536872960` | `0` | `5090558844014733917736882365` |
| `D8_find_f8_verify` | `108086391056891968` | `353024` | `2697216` | `0` | `4469306737855930647427369472` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`K_f = 1` on all 22 `dfs_v5c_0..21` + `eq16_leaf_r43v5c`, `W_a=0, W_r=0` on `inc_p1_*_hi`)
| Function | `K_f` | `W_a` (bits) | `W_r` (bits) | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_v5c_0..21 (K_f=1 each)` | `1` | `96` | `0` | `12768915005632790256183935216` | `3` | `38306745016898370768551805648` |
| `inc_p1_q_hi` | `6` | `0` | `0` | `43916040601609667702947840` | `18` | `790488730828974018653061120` |
| `inc_p1_p16_hi` | `7` | `0` | `0` | `48318382087377369492881408` | `21` | `1014686023834924759350509568` |
| `inc_p1_p17_hi` | `9` | `0` | `0` | `69175817022389135788212224` | `27` | `1867747059604506666281730048` |
| `inc_p1_ex1_hi` | `10` | `0` | `0` | `90194313250358115944103936` | `30` | `2705829397510743478323118080` |
| `eq16_leaf_r43v5c` | `1` | `64` | `0` | `2442763226060752303423488` | `3` | `7328289678182256910270464` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `37154696925806592` | `1446` | `53725691754716332032` |
| `extract_lsbeq_fiber_eq14` | `1` | `480` | `32` | `36028797018963968` | `99` | `3566850904877432832` |
| `phase1_process_w14` | `1` | `32` | `32` | `1125899906842624` | `99` | `111464090777419776` |
| `extract_lsbeq_fiber_eq13` | `1` | `512` | `32` | `2251799813685248` | `99` | `222928181554839552` |
| `find_rch_exact` | `3` | `288` | `96` | `6756500026425344` | `2601` | `17573656568732319744` |
| `s3_clear_dp` | `1` | `0` | `0` | `442721857769029500928` | `3` | `1328165573307088502784` |
| `s3_dp_fwd_step` | `1` | `160` | `0` | `4869940435459324510208` | `3` | `14609821306377973530624` |
| `s3_dp_bwd_step` | `1` | `160` | `0` | `4869940435459324510208` | `3` | `14609821306377973530624` |
| `s3_scan_one_lo18` | `1` | `64` | `0` | `442721857769029500928` | `3` | `1328165573307088502784` |
| `scan_ch_s0_all` | `1` | `320` | `32` | `1688849860263937` | `99` | `167196136166129763` |
| `gf2_pivot_col` | `1` | `96` | `32` | `1770887431076118003712` | `99` | `175317855676535682367488` |
| `find_f8_r43` | `1` | `32` | `96` | `108086391056891968` | `291` | `31453139797555562688` |
| `verify_phase1_core_r43` | `1` | `256` | `32` | `108086391056891968` | `99` | `10700552714632304832` |
| `phase1_insert_distinct_core` | `1` | `256` | `32` | `108086391056891968` | `99` | `10700552714632304832` |
| `phase1_scan_f8_roots` | `1` | `0` | `32` | `1688849860263937` | `99` | `167196136166129763` |
| `phase1_scan_r13_roots` | `1` | `0` | `32` | `2251799813685248` | `99` | `222928181554839552` |
| `phase1_close_f15_survivor` | `1` | `0` | `32` | `36028797018963968` | `99` | `3566850904877432832` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `38685626229356983450861569` | `3084` | `119306471291336936962457078796` |

### Table 3.3: Phase-1 Stock Integer & Addressed-Memory Caps (Per `2^85`-Outer Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `24093526587878652137991180904` | `154` | `3710403094533312429250641859216` |
| `p1_int32_and` | `11660342214515110453452409088` | `32` | `373130950864483534510477090816` |
| `p1_int32_equal` | `185220110659655340874957329` | `63` | `11668866971558286475122311727` |
| `p1_int32_not_equal` | `41128389473995084485623812` | `63` | `2591088536861690322594300156` |
| `p1_int32_or` | `5650281727016120022046441600` | `32` | `180809015264515840705486131200` |
| `p1_int32_select` | `116947179038018631618838528` | `96` | `11226929187649788635408498688` |
| `p1_int32_subtract` | `2950053517773452462592754688` | `154` | `454308241737111679239284221952` |
| `p1_int32_ucompare` | `116786988289073100113412625` | `125` | `14598373536134137514176578125` |
| `p1_int32_xor` | `23787963802513654288210203136` | `32` | `761214841680436937222726500352` |
| `p1_int64_add` | `181363794733056725874638918` | `314` | `56948231546179811924636620252` |
| `p1_int64_and` | `29111267991322886144` | `64` | `1863121151444664713216` |
| `p1_int64_equal` | `116066331025364660458095621` | `127` | `14740424040221311878178143867` |
| `p1_int64_or` | `154742546602746084744757508` | `64` | `9903522982575749423664480512` |
| `p1_int64_select` | `29111267991322886144` | `192` | `5589363454333994139648` |
| `p1_int64_ucompare` | `31457002394583489780383812` | `253` | `7958621605829622914437104436` |
| `p1_mem_r1_ab7` | `340010386766614656712704` | `381` | `129543957358080184207540224` |
| `p1_mem_r32_ab5` | `3541774862152236007424` | `2976` | `10540321989765054358093824` |
| `p1_mem_r32_ab6` | `537160072140776663236672` | `6048` | `3248744116307417259255392256` |
| `p1_mem_r32_ab7` | `216172782113783808` | `12192` | `2635578559531252187136` |
| `p1_mem_r64_ab4` | `1297036692682703616` | `2880` | `3735465674926186414080` |
| `p1_mem_r64_ab6` | `9451871171148672663552` | `12096` | `114329833686214344538324992` |
| `p1_mem_r8_ab4` | `623352375738793537306624` | `360` | `224406855265965673430384640` |
| `p1_mem_r8_ab6` | `577018766311653538004992` | `1512` | `872452374663220149463547904` |
| `p1_mem_w1_ab7` | `226673591177743104475136` | `638` | `144617751171400100655136768` |
| `p1_mem_w32_ab4` | `3783023686991218880` | `1566` | `5924215093828248766080` |
| `p1_mem_w32_ab5` | `3541774862152236007424` | `3134` | `11099922417985107647266816` |
| `p1_mem_w32_ab6` | `522993080778558776098944` | `6270` | `3279166616481563526140378880` |
| `p1_mem_w32_ab7` | `216172782113783808` | `12542` | `2711239033271076519936` |
| `p1_mem_w64_ab4` | `108086391056891968` | `3102` | `335283985058478884736` |
| `p1_mem_w64_ab6` | `2526519390954848256` | `12414` | `31364211719313486249984` |
| `p1_mem_w8_ab4` | `28334198897217888059392` | `414` | `11730358343448205656588288` |
| `p1_mem_w8_ab6` | `587353554678949314822144` | `1662` | `976181607876413761234403328` |

### Table 3.3B: Complete One-to-One Addressed-Memory Bank-to-Row Mapping (Every Variable-Indexed Global `g_*` Array Named Verbatim — Class 73)
| Verbatim Global Bank(s) in `r43_r43p7_v5c.c` | Geometry (`w`, `ab`) | Billed Ledger Row(s) | Enclosing Function(s) |
|---|---|---|---|
| `g_c_S8_0`, `g_c_S8_1`, `g_c_S8_2`, `g_c_S8_3`, `g_c_S8_4`, `g_c_S8_5`, `g_c_S8_6`, `g_c_S8_7`, `g_c_WL_8`, `g_c_WL_9`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_c_W16`, `g_c_W17`, `g_c_WR_8`, `g_c_WR_9`, `g_c_WR_10`, `g_c_WR_11`, `g_c_C7`, `g_c_C7B`, `g_c_A0`, `g_c_A1MS0`, `g_c_W16B`, `g_c_L18_0`, `g_c_L18_1`, `g_c_L18_2`, `g_c_L18_3`, `g_c_L18_4`, `g_c_L18_5`, `g_c_L18_6`, `g_c_L18_7` (`35 x [16]`) | `w = 32, ab = 4` | `p1_mem_w32_ab4`, `p2_mem_r32_ab4` (`g_c_C7B` literal-hoisted in `run_window_r43`) | `phase1_insert_distinct_core`, `check_f7_hits_r43`, `confirm_candidate_r43` |
| `g_c_KEY` (`[16]`) | `w = 64, ab = 4` | `p1_mem_r64_ab4`, `p1_mem_w64_ab4` | `phase1_insert_distinct_core` (`D8_find_f8_verify`) |
| `g_r13_buf` (`[128]`) | `w = 32, ab = 7` | `p1_mem_r32_ab7`, `p1_mem_w32_ab7` | `extract_lsbeq_fiber_eq13`, `phase1_scan_r13_roots` (`D6_ext13_c96`) |
| `g_ext_reach`, `g_ext_valid`, `g_ext13_reach`, `g_ext13_valid` (`4 x [64]`) | `w = 64, ab = 6` | `p1_mem_r64_ab6`, `p1_mem_w64_ab6` | `extract_lsbeq_fiber_eq14`, `extract_lsbeq_fiber_eq13` (`D5a/D5b/D6`) |
| `g_ext_stk_su`, `g_ext13_stk_su` (`2 x [64]`) | `w = 8, ab = 6` | `p1_mem_r8_ab6`, `p1_mem_w8_ab6` | `extract_lsbeq_fiber_eq14`, `extract_lsbeq_fiber_eq13` (`D5b/D6`) |
| `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b` (`5 x [16]`) | `w = 8, ab = 4` | `p1_mem_r8_ab4`, `p1_mem_w8_ab4` | `scan_ch_s0_all`, `s3_scan_one_lo18` (`D7_stage3_r8_c64`) |
| `g_s3_dp`, `g_s3_valid` (`2 x [128]`) | `w = 1, ab = 7` | `p1_mem_r1_ab7`, `p1_mem_w1_ab7` | `s3_clear_dp`, `s3_dp_fwd_step`, `s3_dp_bwd_step`, `s3_scan_one_lo18` (`D7`) |
| `g_s3_stk_st`, `g_s3_stk_u` (`2 x [64]`) | `w = 8, ab = 6` | `p1_mem_r8_ab6`, `p1_mem_w8_ab6` | `s3_scan_one_lo18` (`D7_stage3_r8_c64`) |
| `g_s3_stk_acc`, `g_s3_w9` (`2 x [64]`) | `w = 32, ab = 6` | `p1_mem_r32_ab6`, `p1_mem_w32_ab6` | `s3_scan_one_lo18`, `phase1_scan_f8_roots` (`D7/D8`) |
| `g_f8_sk0`, `g_f8_sk1`, `g_f8_sk2`, `g_f8_sk3`, `g_f8_sk4`, `g_f8_sk5`, `g_f8_sk6`, `g_f8_sk7`, `g_f8_sv0`, `g_f8_sv1`, `g_f8_sv2`, `g_f8_sv3`, `g_f8_sv4`, `g_f8_sv5`, `g_f8_sv6`, `g_f8_sv7`, `g_gf2_a` (`17 x [64]`) | `w = 32, ab = 6` | `p1_mem_r32_ab6`, `p1_mem_w32_ab6` | `find_f8_r43`, `gf2_pivot_col` (`D8_find_f8_verify`) |
| `g_gf2_b` (`[64]`) | `w = 8, ab = 6` | `p1_mem_r8_ab6`, `p1_mem_w8_ab6` | `find_f8_r43`, `gf2_pivot_col` (`D8_find_f8_verify`) |
| `g_gf2_pcol` (`[32]`) | `w = 32, ab = 5` | `p1_mem_r32_ab5`, `p1_mem_w32_ab5` | `find_f8_r43`, `gf2_pivot_col` (`D8_find_f8_verify`) |
| `g_r43_out_m0`, `g_r43_out_m1` (`2 x [128]`) | `w = 8` (literal indices only — fixed wiring) | `A4c_confirm_out_wc` (`p2_ctrl_wb_frame_direct`) | `confirm_candidate_r43` |

### Table 3.4: Phase-2 Per-`2^34`-Draw Window Breakdown (`M_max = 12` Shared-Draw Engine, `B_WIN_P2_TOT = 826300609411959` g/win = `48,097.03` g/draw, `iterations + 1` terminating exit tests included; `compress43_reg` internal body strictly disjoint in `target_compressions`)
Every internal integer operation, control decision (`dc`), and write-enable (`wb`) inside `compress43_reg` is **excluded** from `P2_ROWS` (`p2_int32_*` and `p2_ctrl_wb_frame_direct`) and charged **exclusively** in `target_compressions` (`1572866 * R43_G_WIN` at `N_43 = 74831` gates each); Table 3.5 bills only the external caller-side call/return argument-mux interface (`3,846` g/call inside `confirm_candidate_r43`), preserving a 100% strictly disjoint charged-work partition.
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_macro_ctrl` | `1` | `524296` | `8388864` | `0` | `99879169` |
| `A2a_p2_ctr_rng_256` | `524288` | `6` | `512` | `0` | `65283817472` |
| `A2_s15_hoist_preload` | `262144` | `1` | `3840` | `0` | `10882121728` |
| `A3_sweep_r16_42` | `17179869184` | `3` | `64` | `4567` | `824582181224448` |
| `A4a_check_f7_hits_wc` | `75000000` | `41` | `1153` | `0` | `1427700000000` |
| `A4b_confirm_w16_sg_wc` | `850000` | `12` | `3200` | `0` | `72153100000` |
| `A4c_confirm_out_wc` | `786433` | `1` | `2112` | `0` | `9408884412` |

### Table 3.5: Phase-2 `LOCAL_NOINLINE` Call-Frame Accounting (External Caller-Side Call/Return Interface Only; `compress43_reg` Body Charged Exclusively in `target_compressions`)
| Function | `K_f` | `W_a` (bits) | `W_r` (bits) | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `compress43_reg` | `2` | `768` | `256` | `1572866` | `3846` | `6049242636` |
| `confirm_candidate_r43` | `1` | `800` | `32` | `850000` | `99` | `84150000` |
| `check_f7_hits_r43` | `1` | `832` | `32` | `75000000` | `99` | `7425000000` |
| `run_window_r43` | `1` | `32` | `32` | `262144` | `99` | `25952256` |
| `sha256_ctr_rng_256` | `4` | `0` | `256` | `524288` | `3084` | `1616904192` |
- **Complete `LOCAL_NOINLINE` Call-Frame Enumeration:** Every `LOCAL_NOINLINE` callee in `r43_r43p7_v5c.c` is billed in Tables 2.2, 3.2, 3.5, and `top_level_dispatcher`: `dfs_v5c_0`, `dfs_v5c_1`, `dfs_v5c_2`, `dfs_v5c_3`, `dfs_v5c_4`, `dfs_v5c_5`, `dfs_v5c_6`, `dfs_v5c_7`, `dfs_v5c_8`, `dfs_v5c_9`, `dfs_v5c_10`, `dfs_v5c_11`, `dfs_v5c_12`, `dfs_v5c_13`, `dfs_v5c_14`, `dfs_v5c_15`, `dfs_v5c_16`, `dfs_v5c_17`, `dfs_v5c_18`, `dfs_v5c_19`, `dfs_v5c_20`, `dfs_v5c_21`, `inc_p1_q_hi`, `inc_p1_p16_hi`, `inc_p1_p17_hi`, `inc_p1_ex1_hi`, `eq16_leaf_r43v5c`, `bitwave_lsb_exists_full`, `extract_lsbeq_fiber_eq13`, `extract_lsbeq_fiber_eq14`, `phase1_process_w14`, `find_rch_exact`, `s3_clear_dp`, `s3_dp_fwd_step`, `s3_dp_bwd_step`, `s3_scan_one_lo18`, `scan_ch_s0_all`, `gf2_pivot_col`, `find_f8_r43`, `verify_phase1_core_r43`, `phase1_insert_distinct_core`, `phase1_scan_f8_roots`, `phase1_scan_r13_roots`, `phase1_close_f15_survivor`, `phase1_run_window`, `phase1_collect_routeB_cores`, `sha256_ctr_init_coins`, `sha256_ctr_rng_256`, `compress43_reg`, `confirm_candidate_r43`, `check_f7_hits_r43`, `run_window_r43`, `phase2_online_r43`.

### Table 3.6: Phase-2 Stock Integer & Addressed-Memory Caps (Per `2^34`-Draw Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `3644989201553` | `154` | `561328337039162` |
| `p2_int32_and` | `1376032091808` | `32` | `44033026937856` |
| `p2_int32_equal` | `75000000` | `63` | `4725000000` |
| `p2_int32_not_equal` | `910136433` | `63` | `57338595279` |
| `p2_int32_or` | `265002503` | `32` | `8480080096` |
| `p2_int32_subtract` | `206653480208` | `154` | `31824635952032` |
| `p2_int32_ucompare` | `19206243473` | `125` | `2400780434125` |
| `p2_int32_xor` | `3248379508552` | `32` | `103948144273664` |
| `p2_int64_add` | `2097154` | `314` | `658506356` |
| `p2_int64_equal` | `1572866` | `127` | `199753982` |
| `p2_int64_or` | `2097152` | `64` | `134217728` |
| `p2_int64_ucompare` | `2` | `253` | `506` |
| `p2_mem_r32_ab4` | `251350000` | `1440` | `361944000000` |
| `target_compressions` (`compress43_reg`) | `1572866` per win (`1572866 * 170779051133149208853707927587127296`) | `74831` | `117699135646` |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Complete 100%-Whole-Unit Deterministic `B_det` Cap Enumeration
- **Compiled ELF (`gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Werror`):** `.text = 138255` B, `.bss = 92780` B (including the `18,432` B `ab = 4` `M_max = 12` SoA core bank and `4,096` B `ab = 7` `g_r13_buf`), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak stack `9232` B, architectural registers `512` B -> **total `240811` B `<= 1,048,576` B (`807765` B headroom)** (this envelope counts the live scalar register working state in the bytes). Undefined symbols (`nm -u`): **EMPTY (0 external symbols — 100% counted 2-block `sha256_ctr_init_coins` + `sha256_ctr_rng_256`)**.

### Table 4.1: Exact Uncapped Inner-Loop Geometry `B_det`, Wrap-Proof Counter Widths, and Per-Epoch `C_rem = W_ep - B_det` Bounds Across `2^28` Independent `2^57`-Outer Epochs (`2^54` Disjoint `8`-Outer Checkpoint Groups/Epoch; `268,435,456`-Outer Archival Census Corroboration, `f7_exact_2p32_bad = 0`)
Every Phase-1 outer runs the **completely uncapped** 22-stage binary-split/quad `BitSlice-Unified v4` DFS (`dfs_v5c_0..21`, `dim = 28` basis vectors: 6 quad levels at `lv in {0, 2, 5, 8, 13, 17}`, 7 `pair16` levels + 9 `pair17` levels = 16 binary-split stages, and 11 extra 1-bit slice evaluations summed across the full `2^28` tree). With ZERO per-group early exits inside `dfs_v5c_0..21` or `eq16_leaf_r43v5c`, the **exact deterministic worst-case single-outer counts `M_out`** follow directly by summing `2^lv` over each stage type: `M_out(quad) = 1+4+32+256+8192+131072 = 139,557`; `M_out(pair16) = 16+65536+524288+1048576+4194304+33554432+67108864 = 106,496,016`; `M_out(pair17) = 128+1024+2048+4096+32768+2097152+8388608+16777216+134217728 = 161,520,768`; `M_out(ex1) = 128+1048576+8388608+16777216+67108864+134217728+268435456 = 495,976,576`; and `M_out(eq16) = 2^28 = 268,435,456`. Over one `8`-outer checkpoint group (`P1_BATCH_OUTERS = 8`), the 5-bit maximal LFSR (period `31`) fires `inc_p1_*_hi()` at most `B_det = ceil(8 * M_out / 31)` times (and `g_p1_batch_eq16 <= 8 * 2^28 = 2^31`). Every group counter width strictly exceeds `B_det` (`bool_inc16: 65,536 > 36,015`; `bool_inc25: 33,554,432 > 27,482,843`; `bool_inc26: 67,108,864 > 41,682,779`; `bool_inc27: 134,217,728 > 127,993,956`; `u32 g_p1_batch_eq16: 2^32 > 2^31`), so **per-group truncation and counter wrap are mathematically impossible (`0.0000e+00`)**. Each `2^85`-outer Phase-1 window runs `P1_WIN_EPOCHS = 2^28` completely independent epochs (`2^57` i.i.d. fresh-PRF outers = `2^54` disjoint `8`-outer checkpoint groups per epoch); resetting all 5 `u64` epoch accumulators (`n_q_hi_ep..n_eq16_ep`, all `< 2^59 << 2^64`) to `0ULL` at every epoch boundary ensures hitting any `P1_EP_CAP_*` terminates only that epoch (`ep_open = 0u; break;`) with zero spill across epochs. Inside the hitting epoch `e*`, we reserve the full hitting `8`-outer group `B_det` explicitly (`C_rem = W_ep - B_det`), bill the full `+B_det` overshoot on every epoch (`W_eff_ep = W_ep + B_det`, `W_eff_win = 2^28 * W_eff_ep`) in `gate-ledger.json`, and apply exact **bounded-summand Chernoff MGF convexity** and **Bernstein's inequality** across the `2^54 - 1` independent non-hitting `8`-outer groups in `e*` using the declared `+0.2%` `H8` upper mean above exact uniform-bit theory (all 5 empirical `268,435,456`-outer census means sit strictly below uniform-bit theory at `0.99875x..0.99967x`):
| Counter | Macro | `M_out` (1-Outer Max) | `B_det` (8-Outer Max) | Counter Cap (`> B_det`) | Theory / Obs (per 1,024 outers) | `W_ep` | `C_rem = W_ep - B_det` | `W_eff_ep` | `W_eff_win` (`2^28` Epochs) | Atomic 8-Group MGF / Bernstein Exp | Per-Outer MGF Exp |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `quad_hi` | `P1_EP_CAP_Q_HI` | `139,557` | `36,015` | `bool_inc16` (`65,536`) | `1156.129` / `1155.560` | `163,600,000,000,000,000` | `163,599,999,999,963,985` | `163,600,000,000,036,015` | `43,916,040,601,609,667,702,947,840` | `27044547.3` / `27044529.4` | `216358122.4` |
| `pair16_hi` | `P1_EP_CAP_P16_HI` | `106,496,016` | `27,482,843` | `bool_inc25` (`33.55M`) | `1271.742` / `1271.106` | `180,000,000,000,000,000` | `179,999,999,972,517,157` | `180,000,000,027,482,843` | `48,318,382,087,377,369,492,881,408` | `44171.6` / `44171.6` | `353373.1` |
| `pair17_hi` | `P1_EP_CAP_P17_HI` | `161,520,768` | `41,682,779` | `bool_inc26` (`67.11M`) | `1820.903` / `1820.301` | `257,700,000,000,000,000` | `257,699,999,958,317,221` | `257,700,000,041,682,779` | `69,175,817,022,389,135,788,212,224` | `39330.2` / `39330.1` | `314641.4` |
| `ex1_hi` | `P1_EP_CAP_EX1_HI` | `495,976,576` | `127,993,956` | `bool_inc27` (`134.22M`) | `2374.194` / `2373.408` | `336,000,000,000,000,000` | `335,999,999,872,006,044` | `336,000,000,127,993,956` | `90,194,313,250,358,115,944,103,936` | `16605.5` / `16605.5` | `132844.1` |
| `eq16` | `P1_EP_CAP_EQ16` | `268,435,456` | `2,147,483,648` | `u32` (`4,294,967,296`) | `64.000` / `63.920` | `9,100,000,000,000,000` | `9,099,997,852,516,352` | `9,100,002,147,483,648` | `2,442,763,226,060,752,303,423,488` | `143.9` / `143.9` | `1151.1` |

### Table 4.2: Complete 100%-Whole-Unit Deterministic `B_det`-Reserved Cap-Loss Budget (Zero Conditioning Transfer, Zero Empirical Trip Transfer, Zero Dependent Factorial Tails)
Every Phase-1 window runs `2^85` mutually independent fresh-PRF outers (`sha256_ctr_rng_256()` called freshly once per outer -> independent unit = **1 single outer**; structured as `2^28` independent `2^57`-outer epochs of `2^54` uncapped `8`-outer checkpoint groups), and every Phase-2 macro-window runs `262,144` mutually independent fresh-PRF sub-windows (`2^16` draws x `12` cores -> independent unit = **1 sub-window** with deterministic maximum `B_det_sub = 786,432`). **Exact Whole-Unit `B_det` Decoupling Identity (Uniform Across EVERY Cap in Both Phases):** Fix any hitting independent unit `u*` (`1` outer for every Phase-1 downstream cap; `1` `8`-outer group inside hitting epoch `e*` for every Phase-1 Stage-0 epoch cap; `1` sub-window for every Phase-2 macro cap) and let `B_det(u*)` be its exact deterministic uncapped worst-case contribution derived directly from C99 inner-loop bounds:
- **Exact Whole-1-Outer `B_det_1outer` Derivations (`u64` Wrap-Proof Guards `< cap`, All Caps `< 2^64`):** `B_det_1outer(F15) = 2^28 = 268,435,456` (`2^28` uncapped `eq16` leaves x `<= 1` `win_w15` survivor/leaf); `B_det_1outer(EQ14_ITERS) = 2^28 * 2^22 = 2^50 = 1,125,899,906,842,624` (`<= 2^28` `F_15` survivors x `P1_DFS_ITERS_HOST = 2^22` iterations/survivor); `B_det_1outer(F14_ROOTS) = 2^28 * 2^16 = 2^44 = 17,592,186,044,416` (`<= 2^28` `F_15` survivors x `P1_D_MAX_HOST = 2^16` leaves/survivor, strictly capped by `if (vis >= d_max) break;`); `B_det_1outer(EQ13) = 2^44 = 17,592,186,044,416` (`<= 1` `g_win_n_eq13++` per `F_14` root); `B_det_1outer(R12) = B_det_1outer(R11) = B_det_1outer(R10) = B_det_1outer(S3) = 96 * 2^44 = 3 * 2^49 = 1,688,849,860,263,936` (`<= P1_OUT_CAP_R13 = 96` `w13` roots per `eq13` x `<= 1` increment/root); `P1_CAP_F8 = 64 * P1_CAP_S3 = 3 * 2^55 + 64 = 108,086,391,056,891,968` (exact non-binding structural equality: `<= P1_S3_ROOT_CAP = 64` `w9` roots per `s3` -> `0.0000e+00`).
- **Exact Independence & Non-Hitting Tail:** Because `S_{-u*}` depends solely on the `N - 1` mutually independent non-hitting units under `H1`/`H4`/`H11`, conditioning on the hitting event `H_{u*}` leaves `S_{-u*}` identically distributed (`Pr[S_{-u*} >= C - B_det | H_{u*}] = Pr[S_{-u*} >= C - B_det]`), which we bound via exact bounded-summand Chernoff MGF convexity (zero Poisson approximation!) or pure unconditional 1st-moment Markov `E[S_{-u*}] / (C - B_det)` (requiring ZERO intra-unit or cross-branch independence!). Every downstream cap strictly enforces `< cap` (or `>= cap` continue) before executing its body (`0` overshoot), while every Stage-0 epoch cap bills its full `+B_det` overshoot (`W_eff_ep = W_ep + B_det`) in `gate-ledger.json`:
| C99 Enforced Cap Constant | Limit `C` | Whole-Unit `B_det` & `C_rem = C - B_det` | Ledger Row(s) | Exact Transfer-Free Bound on `N - 1` Independent Non-Hitting Units | Charged Budget | `2x` Stress |
|---|---:|---|---|---|---:|---:|
| Per-group Stage-0 caps (REMOVED) | none | Whole `8`-outer `B_det` (Table 4.1) | `D2_v4_*`, `D3_f15_32const` | Early exits removed & `bool_inc16/25/26/27`, `u32 > B_det` -> impossible to trip or wrap | `0.0000e+00` | `0.0000e+00` |
| `P1_EP_CAP_*` (all 5 per-epoch sums) | Table 4.1 | Whole `8`-outer `B_det` -> `C_rem = W_ep - B_det` | `D2_v4_*`, `D3_f15_32const` | Atomic 8-outer-group Chernoff MGF & Bernstein on `2^54 - 1` independent non-hitting groups in hitting epoch `e*` (all 5 exp `> 140`; per-outer MGF `> 1,100`) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_CAP_F15` (`2^55`) | `36,028,797,018,963,968` | Whole `1`-outer `B_det = 268,435,456` (`C_rem = 36,028,796,750,528,512`) | `D5a_f15_setup_dp` | Atomic 1-outer Chernoff MGF on `2^85 - 1` independent non-hitting outers (`E = 1.8014e+16`, `exp = 25923775.1`) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_OUT_CAP_HOST` (`eq14` buffer) | REMOVED | Streaming `eq14` (`0` buffer cap) | `D5b/D5c` | `extract_lsbeq_fiber_eq14` streams every `F_14` root directly into `phase1_process_w14` | `0.0000e+00` | `0.0000e+00` |
| `P1_WIN_CAP_EQ14_ITERS` (`2^62`) | `4,611,686,018,427,387,904` | Whole `1`-outer `B_det = 1,125,899,906,842,624` (`C_rem = 4,610,560,118,520,545,280`) | `D5b_eq14_dfs_iters` | Atomic 1-outer Chernoff MGF on `2^85 - 1` independent non-hitting outers (`<= 97*L`, `E = 1.7474e+18`, `exp = 1430.1`) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_WIN_CAP_F14_ROOTS` (`2^50`) | `1,125,899,906,842,624` | Whole `1`-outer `B_det = 17,592,186,044,416` (`C_rem = 1,108,307,720,798,208`) | `D5c_f14_roots` | Atomic 1-outer Chernoff MGF on `2^85 - 1` independent non-hitting outers (`E = 1.0425e+13`, `exp = 231.6`) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_CAP_EQ13` (`2^51`) | `2,251,799,813,685,248` | Whole `1`-outer `B_det = 17,592,186,044,416` (`C_rem = 2,234,207,627,640,832`) | `D6_ext13_c96` | Structurally non-binding given `F14_ROOTS <= 2^50 < 2^51` & atomic 1-outer MGF `exp = 1437.8` (`< 1e-40`); conservatively charged at pure 1st-moment Markov `9.9595e+09 / 2,234,207,627,640,832` | `4.4577e-06` | `8.9155e-06` |
| `P1_CAP_R12` (`6 * 2^49`, `OUT_CAP_R13=96` in H4) | `3,377,699,720,527,872` | Whole `1`-outer `B_det = 1,688,849,860,263,936` (`C_rem = 1,688,849,860,263,936`) | `D6b_rch_r12_r10` | Pure 1st-moment Markov on `2^85 - 1` independent non-hitting outers (`3.2435e+08 / 1,688,849,860,263,936`; `CAP=96` in 4B H4 EB99) | `1.9205e-07` | `3.8411e-07` |
| `P1_CAP_R11` (`3 * 2^49 + 2^40`) | `1,689,949,371,891,712` | Whole `1`-outer `B_det = 1,688,849,860,263,936` (`C_rem = 1,099,511,627,776`) | `D6b_rch_r12_r10` | Pure 1st-moment Markov on `2^85 - 1` independent non-hitting outers (`865.8654 / 1,099,511,627,776`) | `7.8750e-10` | `1.5750e-09` |
| `P1_CAP_R10` (`3 * 2^49 + 2^30`) | `1,688,850,934,005,760` | Whole `1`-outer `B_det = 1,688,849,860,263,936` (`C_rem = 1,073,741,824`) | `D6b_rch_r12_r10` | Pure 1st-moment Markov on `2^85 - 1` independent non-hitting outers (`3.2985e-03 / 1,073,741,824`) | `3.0720e-12` | `6.1440e-12` |
| `P1_CAP_S3` (`3 * 2^49 + 1`) | `1,688,849,860,263,937` | Whole `1`-outer `B_det = 1,688,849,860,263,936` (`C_rem = 1`) | `D7_stage3_r8_c64` | Pure 1st-moment Markov on `2^85 - 1` independent non-hitting outers (`5.4976e-17 / 1`) | `5.4976e-17` | `1.0995e-16` |
| `P1_CAP_F8` (`= 64 * P1_CAP_S3`) | `108,086,391,056,891,968` | Structural `64 * (3 * 2^49 + 1)` | `D8_find_f8_verify` | Exact deterministic equality `64 * P1_CAP_S3` (non-binding structural cap -> `0` drops) | `0.0000e+00` | `0.0000e+00` |
| `find_rch_exact` (`r = 12, 11, 10`) | `2^32` | Full `2^32` scan | `D6b_rch_r12_r10` | Complete zero-RAM `65536 x 65536` scalar scan across all `2^32` words (zero DFS cap) | `0.0000e+00` | `0.0000e+00` |
| `R43_CAP_F7_MACRO` (`M <= 12` draws) | `75,000,000` | Whole sub-window `B_det_sub = 786,432` (`C_rem = 74,213,568`) | `A4a_check_f7_hits_wc` | Atomic sub-window Chernoff MGF on `262,143` independent non-hitting sub-windows (`0 <= Y_k <= 786,432`, `exp = 47.12`) | `3.4422e-21` | `6.8844e-21` |
| `R43_CAP_W16_MACRO` (`M <= 12` draws) | `850,000` | Whole sub-window `B_det_sub = 786,432` (`C_rem = 63,568`) | `A4b_confirm_w16_sg_wc` | Pure 1st-moment Markov on `262,143` independent non-hitting sub-windows (`0.005218 / 63,568`) | `8.2093e-08` | `1.6419e-07` |
| `R43_CAP_G1_MACRO` (`M <= 12` draws) | `786,433` | Whole sub-window `B_det_sub = 786,432` (`C_rem = 1`) | `A4c` / `target_compressions` | Pure 1st-moment Markov on `262,143` independent non-hitting sub-windows (`2^-85 / 1`) | `2.5849e-26` | `5.1699e-26` |
| **GRAND CAP-LOSS BUDGET (100% WHOLE-UNIT `B_det`)** | **All Caps** | **Every P1 & P2 Cap Reserves Full Unit `B_det`** | **All P1 + P2 Caps** | **Direct sum of all transfer-free whole-unit `B_det` bounds (`0` conditioning transfers, `0` empirical trip transfers; `M_max=12` bank truncation `5.0449e-10` deducted separately in Campbell LCB)** | **`4.7327e-06`** | **`9.4653e-06 < 5.0000e-05`** |

## 5. `25b-CG` Floating-`W[18]` + `2q-SG` 288-Core Panel, Route-Own H4 Transfer, Sensitivity & Calibration
### 5.1 Pre-Committed 288-Core Unmodified 43R FIPS-180-4 Panel (`COH_SEEDS = 0x202612274325C001 / 0x202612274325C102 / 0x202612274325C203`)
- **Archival Panel Provenance:** `288 / 288` cores retained (`3 x 96`, `0` dropped, `DEN = 2^37` per core, `valid_w18 = 18,432 / 18,432`, `bad0 = 0`, `berr = 0`, canonical SHA-256 `fb574fc3a2597ca231d1329bea9d2269d24a550d1e2d2b447fcaeb52025029c8`). Holdout claim: none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.
- **Floating-`W[18]` (`64`-word `k6`) + Dynamic `2q-SG(W[19])` Multiplier:** `R_2q_mean = 18.226797` (`+4.187989` b; `R_min = 17.2306`, `R_max = 19.7276`).
- **Unmodified 43R FIPS Convergences:** `tot_r43 = 130,364` (`e1 = 113,180`, `e0 = 17,184`, `mean_p2q = 2^-28.177739`), joint `F_28 | 43R = 16,235 / 130,364 = 0.124536` (`3.005366` b vs exact `3.000000` b).
- **Joint Core Product `prod_i = R_2q(c_i) * p_2q(c_i)`:** `mean = 6.002914e-08` (`2^-23.989762`), `min = 4.943043e-08` (`2^-24.270025`); one-way cohort ANOVA `F(2, 285) = 0.518922`, `TOST90 = 0.034786` b `< 0.065` b.
- **Exact `M_max = 12` Campbell Binomial-to-Exponential 99.0% Panel LCBs (`lam = 3.160000`, `trunc12_eff <= 5.0449e-10`, `EPS_CAP_TOTAL = 5e-5`):** Because every single one of the `2^85` outers in a Phase-1 window draws its own fresh independent 256-bit `sha256_ctr_rng_256()` output, per-window nonempty probability is `p_win = 1 - (1 - p_outer)^(2^85) >= 1 - exp(-2^85 * p_outer) >= 9.109083446500e-20` directly from single-outer density and per-outer PRF independence (`H4`, `H11`). Cross-window independence makes the emitting-window count `N ~ Bin(P1_G_WIN, p_win)` with mean `lam = P1_G_WIN * p_win = 3.160000`, and exact inclusion-exclusion double-hit overlap `<= 66 * D_tot * r_max^2 < 10^-39` plus the pointwise identity `1 - (1 - q)^min(N, 12) >= 1 - (1 - q)^N - (1 - q)^12 * 1_{N >= 13}`, `(1 - p_win * q)^P1_G_WIN <= exp(-lam * q)`, and independent-Bernoulli Chernoff `Pr(N >= 13) <= exp(13 - lam) * (lam / 13)^13 = 1.9414e-04` give **`p_os99_288 = 0.874763`**, **`p_os99_strat = 0.870861`**, **`p_eb99_bg1 = 0.886931`**, and single-cohort 96-core LCBs **`[0.866302, 0.876692, 0.869364]`** (all 3 cohort LCBs `> 0.800 >> 0.39`).
- **Paired Two-Arm Diagnostic Interval (`F-CRYPTO-04`, Replication Only — Enters No Bound):** Across 256 organizer-seeded trials (`512` slots), Arm A (archival cores) records `a_g8 = 32 / 8192` (`0.003906`) vs runtime low-4-bit Arm R `r_g8 = 38 / 8096` (`0.004694`, `r_nocore = 6`, `fail_cnt = 0`), difference `-0.000787` with 95% confidence interval `[-0.002798, +0.001223]` (covering `0`, consistent with uniform 8-bit residual `1/256 = 0.003906`; the declared `H6` premise and fixed online margin tolerate up to `-2.667` b adverse online shift before `p_os99_288` or `p_os99_strat` reaches `0.39`).

### 5.2 Route-Own Phase-1 H4 Transfer Law & `2^27`-Outer Production-vs-`Q` Assay (`F-CRYPTO-05`)
- **Exact Component Chain (`H4_base = 147.251256` b/outer):** Exact 100%-coverage `J_5 = 112.971009` b/outer (`lim = 0`, `n_d11 = 128`, `n_d10 = 32`, `n_d9 = 1334`) + exact `|F_14| = 2,485,568` (`10.754856` b) + **`4,000,000,000`-state native `F_13 | F_14 [CAP=96]` Maurer-Pontil EB99 `15.138393` b** (`key = 0x202612274340f130`, `bad = 0`, `true_f13_hits = 124,448`, `z = +0.8774`, `kish_neff = 4304.51`, `d65k_clip_loss = 0.073215` b) + `N = 128,000` participant-run post-`J_5` full-32-bit `R8(cap=64) + F_8(0x8154c4a0)` Bernoulli CP99 `8.386998` b (`429 / 128,000` hits, `lim = 0`, `bad = 0`, `max_f8_nodes = 244 << 20,000`) = **`147.251256` b/outer**.
- **Explicit `H4` Collective Floor & `FORTRESS-3B` Fixed Bit Cushion (`F-CRYPTO-03`):** Charging the collective effective floor `rho_chain_eff >= 0.500000` (`+1.000000 b` directly in `H4_charged = 148.251256` b/outer) with `FORTRESS-3B` window balance yields `lam = 3.160000` and an explicit fixed bit margin of **`+3.050` b** total above `H4_base = 147.251256` b (`+2.050` b additional reserve beyond `rho_chain_eff >= 0.500000`, holding `p_os99_288 = 0.405124 > 0.39` and `p_os99_strat = 0.400542 > 0.39` even at `Delta_P1 = +3.0000 b` where the effective chain transfer factor drops to `1/8 = 0.1250`).
- **Participant-Run `2^27`-Outer Assay & Three-Width Diagnostic Reconciliation (`F-EXP-05`, Replication Only — Enters No Bound):** Alongside the participant-run `2^27 = 134,217,728`-outer full-32-bit `eq13_F14_full32` assay (`verify_bad = 0`, `prod = 178` vs `q = 153`, `rho = 1.163399`, `lcb99_t31 = 0.904898`) and reduced-width `eq15_F15_lo16` (`rho = 0.933649`), the organizer-run three-width diagnostic (`32,704` total contexts across 256 trials, replication only; enters no bound) expands Trial 0 to `16,384` contexts (`rho8 = 1.0146` [2-SE sampling band `[0.9526, 1.0766]`], `rho12 = 0.95` [2-SE sampling band `[0.8576, 1.0424]`], `rho16 = 1.0191` [2-SE sampling band `[0.8623, 1.1759]`], aligning cleanly with the 256-trial pooled means `8b = 1.0388x`, `12b = 1.0235x`, `16b = 1.0328x`), while full-width `H4` transfer across deep links remains a declared premise under `rho_chain_eff >= 0.500000`.

### 5.3 Non-Negative Fixed-Bound & Re-Priced Sensitivity Tables (Class 59 Compliant)
| Phase-1 H4 Scenario | `Delta_P1` Above `147.2513 b` | `rho_chain_eff` | Fixed `lam` | Fixed `p_os99` | Fixed `p_strat` | Fixed `p_eb99` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `5.6880` | `0.976203` | `0.974854` | `0.980195` | `151.600079` |
| Conservative rho=0.6561 = 0.90^4 (+0.6080 b) | `+0.6080 b` | `0.6561` | `4.1466` | `0.934514` | `0.931824` | `0.942730` | `151.851243` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `3.1600` | `0.874763` | `0.870861` | `0.886931` | `152.095002` |
| Stress departure (+2.0000 b, rho=0.2500) | `+2.0000 b` | `0.2500` | `1.5800` | `0.646133` | `0.640660` | `0.663767` | `152.820439` |
| FORTRESS-3B departure (+3.0000 b, rho=0.1250) | `+3.0000 b` | `0.1250` | `0.7900` | `0.405124` | `0.400542` | `0.420137` | `153.660699` |
| Extreme departure (+4.0000 b, rho=0.0625) | `+4.0000 b` | `0.0625` | `0.3950` | `0.228701` | `0.225735` | `0.238495` | `154.573666` |

| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99` | Fixed `p_strat` | Re-Priced `time_log2` |
|---:|---:|---:|---:|
| `-0.00 b` | `0.874763` | `0.870861` | `152.095002` |
| `-0.50 b` | `0.814387` | `0.810872` | `152.288542` |
| `-1.00 b` | `0.732403` | `0.729487` | `152.524322` |
| `-2.00 b` | `0.527370` | `0.525847` | `153.123427` |
| `-2.50 b` | `0.423554` | `0.422583` | `153.481294` |

### 5.4 End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

To validate the identical two-phase standard-IV `B_0 -> CV_1` + constructive `S_p` core-collection + online fiber/tail closure pipeline and `hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_31 = 43,779`) cost model against realized end-to-end work with zero retroactive tuning, we executed a pre-declared 12-seed calibration benchmark against the official `sha256-r31-prefix-v1` profile (`M = 2^20 = 1,048,576` distinct 32-bit `CV_1[0]` targets, direct-mapped 1-probe `2^21`-slot `u64` table, `memory_log2_bytes = 26`, pure-C99 zero-SAT solver).

- **Pre-Declaration Lock (Before Running Any Benchmark Seed):** All stage probabilities (`P(CV_1[0]) = 2^-12`, `P(F_6) = 2^-9`, `P(W[20]_relax64) = 2^-12.661938` via exact `W_5 x 2^26` stratified integration, `P(E_13 & E_15 | W[20]) = 1 - 1.1e-14`), exact `v3 --addressed-memory` gate ledger (`46.831470 log2 D_31`, `norm_tm = 52.831470`), ALU-only prediction (`33.550938 log2 D_31`), and 12 fresh pre-committed seeds (`ca11b20261226001..00c`) were locked and hashed (`predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`) at `2026-12-26T10:12:07Z`, prior to execution (`10:14:21Z..10:20:24Z`, `362 s` total).
- **12/12 Real Verified Ordinary `sha256-r31` Collisions:** All 12 seeds produced strictly distinct 128-byte two-block ordinary collisions `(m0 = B_0 || M_L, m1 = B_0 || M_R)` (3 padded blocks under standard IV) verified bit-exact by `verifier/hash_functions.py:digest(m, "sha256", 31)` with `m0 != m1`, shared `B_0`, and unequal digests at `r in {29, 30, 32, 64}`.
- **Measured vs. Pre-Declared Calibration (`169.17B` Total Sweeps Executed):**
  - Official `hashsmash-gate-ledger-v3 --addressed-memory`: realized 12-seed mean **`46.883524 log2 D_31`** (engine-verified) vs pre-declared **`46.831470 log2 D_31`** -> **`1.0367x` (`+0.0521 b`)**, 95% CI `[0.436x, 1.637x]`.
  - Word-RAM ALU-only: realized **`33.6392 log2 D_31`** vs pre-declared **`33.5509 log2 D_31`** -> **`1.0631x` (`+0.0883 b`)**, 95% CI `[0.503x, 1.623x]`.
  - Phase-2 sweeps to first collision: mean `14,097,276,650` vs predicted `13,591,050,351` -> **`1.0372x` (`+0.0528 b`)**, inside the 95% `Gamma(12,12)` band `[0.517x, 1.637x]`, KS `D = 0.1682` (`p > 0.80`) vs `Exp(1)`.
  - Pooled conditional stage rates across `169.17B` sweeps (zero hidden dependencies): `P(CV_1[0]) = 1.00010x` (`z = +0.67`), `P(F_6 | CV_1[0]) = 1.00062x` (`z = +0.18`), `P(W[20]_relax64 | F_6) = 0.96339x` (`z = -0.13`), `P(E_13 & E_15 | W[20]) = 12/12 = 100%`, combined `P(collision/sweep) = 0.96409x` (`z = -0.13`).
  - Fixed-budget success rates: `8/12 (66.7%)` at `lambda = 1` vs `63.2%` (`p = 1.0000`); `9/12 (75.0%)` at `lambda = 2` vs `86.5%` (`p = 0.2149`; `12/12` by `2.60x`).
  - Phase-1 single-pilot variance note: anchoring Phase 1 to one disjoint pilot yielded `1.106x` on `anchors` and `1.014x` on `cores/anchor` (`2,760.8 vs 2,723.6`), while `outer` ran `1.786x` (`CV = 47.9%`) and `f7_pass` ran `0.500x` (`p1_tot = 0.642x`), empirically demonstrating why multi-seed CIs and cluster `DEFF` are enforced whenever Phase 1 is material.
- **Verified Witness #1 (`seed = ca11b20261226001`, full 128-byte hex):**
  - `m0 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `m1 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `digest(m0, "sha256", 31) == digest(m1, "sha256", 31) = d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`

### 5.5 Organizer-Run Pure-Python Stdlib Sandbox Experiments (`9/9` Scripts, `0` File Reads, `0` Compiler Calls)
All 9 organizer-run scripts under `sha256/experiments/` (`64,956 B <= 65,536 B` source budget) execute strictly in pure Python stdlib with zero file reads and zero compiler invocations under `target_config_sha256 = 8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6` (`hashsmash-public-seed-v1`). Every organizer-run experiment is a deterministic replication and consistency check only and enters no bound:
- **`r43-v4-routeB-consistency` (`experiments/verify_r43_v4_routeB.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"hoist43_ok":1,"core20_ok":1,"sched7_ok":7,"br1_8192_ok":1,"f17_32768_ok":1,"f15_gray32_ok":1,"dim_joint":28,"f7_exact_cnt":466944,"all_kat_ok":1}`
- **`r43-v4-fips-s29-witness` (`experiments/verify_r43_v4_fips_s29_witness.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"fips_sched_dw_ok":1,"s19_backsolve_ok":1,"s21_r20_det_ok":1,"s28_only_h_msb":1,"s29_r28_cancel_eq":1,"s43_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":150,"p2_prefix_hits":37,"backsolve_s7_ok":1,"mask_hit_ok":1}`
- **`r43-v4-iv-to-s8-binding` (`experiments/verify_r43_v4_binding_path.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"messages":32,"back_solve_ok":32,"w8_untouched_ok":32,"w7p_fast_eq_ok":32,"core_agree":32,"tail_agree":32,"direct_pin_hits":0,"self_test_binding_ok":1}`
- **`r43-v4-h1-h2-live` (`experiments/verify_r43_v4_h1_h2_live.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"h1_draws":2048,"h1_par_err":0,"h1_max_bit_z":2.3865,"h1_col16":0,"h1_col24":0,"h2_f7_lo1":1021,"h2_w16_lo1":993,"h2_w18_lo2":494,"h2_joint":125,"h2_exp_jnt":119.4104,"h2_jnt_ratio":1.0468,"h2_cp99_rat_lo":0.8463}`
- **`r43-v4-h4-f13-live` (`experiments/verify_r43_v4_h4_f13_live.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"h4_ctx":16384,"p_sol8":16361,"q_sol8":16126,"rho8":1.0146,"p_sol12":15631,"q_sol12":16454,"rho12":0.95,"p_sol16":16358,"q_sol16":16052,"rho16":1.0191,"h8_lo8_hits":53}`
- **`r43-v4-h4-r8-f8-live` (`experiments/verify_r43_v4_h4_r8_f8_live.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"n_ctx":32,"f8_hits":2,"tot_nodes":908,"max_nodes":72,"cap_hits":0,"bad_f8":0}`
- **`r43-v4-h6-panel-provenance` (`experiments/verify_r43_v4_h6_panel_provenance.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.874763,"p_os99_strat":0.870861,"p_eb99_bg1":0.886931,"coh_min_p_os99":0.866302,"anova_F":0.518922,"tost90_b":0.034786,"f28_given_43r":0.124536,"R_2q_mean":18.226797,"a_g8":0,"r_g8":0,"r_nocore":0,"fail_cnt":0}`
- **`r43-v5c-h8-h10-census` (`experiments/verify_r43_v5c_h8_h10_census.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"h8_outers":1024,"q_hi":1143,"p16_hi":1266,"p17_hi":1765,"ex1_hi":2327,"eq16_hits":64,"trips_h8":0,"n10":256,"eq16_lo4":22,"f15_lo4":3,"trips_h10":0,"rch_exact_n":4,"rch_exact_ok":4,"rch_miss":0}`
- **`r43-v5c-integrated-kat` (`experiments/verify_r43_v5c_kat.py`):** Deterministic replication check only; enters no bound. Trial-0 verbatim (`8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`): `{"kat_bad":0,"g_p17v4":58,"g_p16v4":41,"g_slv4":99,"g_lfsr5":1,"g_i16":29,"g_i25":47,"g_i26":49,"g_i27":51,"g_u16":108,"g_k43_23":1359,"g_f7":75,"g_p12":24,"k6_valid":64,"ctr_rng_ok":1}`
- **256-Trial Live Diagnostic Aggregates (replication only; enters no bound):** `H1/H2` live 43R 3-way joint across `18,368` draws: `joint = 1175` vs expected `1155.36` (`1.0170x`, Trial 0 `h2_joint = 125 >= 100`); `H4` diagnostic-only 3-width carry-automaton DP across `32,704` contexts (Trial 0 `16,384` contexts within 2 per-context sampling SEs of `1.0`, full-width `H4` transfer remains a declared premise): `8b = 1.0388x`, `12b = 1.0235x`, `16b = 1.0328x`; `H6` paired Arm A vs runtime Arm R (`512` slots): `a_g8 = 32/8192` vs `r_g8 = 38/8096` (`diff = -0.000787`, 95% CI `[-0.002798, +0.001223]`, `r_nocore = 6`, `fail_cnt = 0`); `H8/H10` live reduced-scale uncapped BitSlice-Unified v4 + per-outer fresh 256-bit SHA-256 CTR `8`-outer checkpoint-group census across `3,064` fresh-PRF outers (Trial 0 `128` uncapped `8`-outer groups = `1,024` outers: `q_hi=1143<4096`, `p16_hi=1266<4096`, `p17_hi=1765<4096`, `ex1_hi=2327<8192`, `eq16_hits=64<2048`; all 256 trials `trips_h8=0`, `trips_h10=0`, exact 12-bit `find_rch_exact` `259/259`, `rch_miss=0`).

## 6. Exact Exhibited C99 Source
File: `r43_r43p7_v5c.c` (`236,175` B, SHA-256 `bfc211a93cd856c475de384032023243a18e1b401444e77b85107d75f5c4094d`).
```c
/*
 * r43_r43p7_v5c.c — Self-Contained Freestanding Two-Phase C99 Non-Birthday Ordinary 2-Block
 *   Collision Attack on 43-Round SHA-256 (R43-P7 v5c — 100% Whole-Unit Deterministic B_det Caps):
 *   - Explicit 256-bit fresh independent algorithmic coins input (coins0..coins7) into pure-scalar
 *     2-block FIPS-180-4 SHA-256 CTR PRNG (sha256_ctr_init_coins + sha256_ctr_rng_256 with 256-bit
 *     monotonic CTR counter g_rng_ctr_0..3; ZERO external symbols, 100% pure FIPS CTR!)
 *   - High-|F_7| fixed schedule constant dW[7]=0xffff7ce0 (|F_7|=466,944 = 13.1671 b, T_8=0x8154c4a0)
 *   - 25b-CG Floating-W[18] (64-word k6) + dynamic 2q-SG(W[19]) (mean R_2q=18.2268 = +4.1880 b)
 *   - Phase 1: BitSlice-Unified v4 (58/41 shared-half-tree + pre_cs + inductive c2&c1==0 carry collapse)
 *     + ONE FRESH INDEPENDENT 256-BIT sha256_ctr_rng_256() CALL PER OUTER (2^85 i.i.d. outers/win =
 *       2^28 independent 2^57-outer epochs, ZERO shared PRF outputs, ZERO per-group early exits!)
 *     + 100% WHOLE-1-OUTER deterministic B_det reservation on EVERY Phase-1 cap (u64 wrap-proof!)
 *     + streaming eq14 extraction (ZERO eq14 output buffer cap!) + zero-RAM full-2^32 find_rch_exact
 *     + M_max=12 (ab=4) pairwise-distinct core collector (ZERO LOOPREAD/LOCALARRAY/BANKSELECT!)
 *   - Phase 2: M_max=12 (ab=4) FORTRESS-3B Campbell Shared-Draw Engine + Pure SSA r=16..42 with
 *     A3 Boolean circuits + 12x full-2^32-verified exact 75g bool_chk_f7_exact + 24g bool_pack12_any
 *     + full hitting-subwindow B_det_sub = 786,432 reservation on all three macro caps!
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO .rodata, ZERO .data, ZERO .eh_frame, ZERO libc, ZERO dynamic memory, ZERO varshifts,
 * ZERO signed integers, ZERO 16-bit integer arithmetic, ZERO ROM constant tables, nm -u == EMPTY.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0, w1, w2, w3; } u256_t;

#ifndef P1_WIN_EPOCHS
#define P1_WIN_EPOCHS         268435456u
#endif
#ifndef P1_WIN_SUPER
#define P1_WIN_SUPER          67108864u
#endif
#ifndef P1_WIN_BATCHES
#define P1_WIN_BATCHES        268435456u
#endif
#ifndef P1_BATCH_OUTERS
#define P1_BATCH_OUTERS       8u
#endif
#ifndef P1_EP_CAP_Q_HI
#define P1_EP_CAP_Q_HI        163600000000000000ULL
#define P1_EP_CAP_P16_HI      180000000000000000ULL
#define P1_EP_CAP_P17_HI      257700000000000000ULL
#define P1_EP_CAP_EX1_HI      336000000000000000ULL
#define P1_EP_CAP_EQ16        9100000000000000ULL
#endif
#ifndef P1_CAP_F15
#define P1_CAP_F15            36028797018963968ULL
#endif
#ifndef P1_WIN_CAP_EQ14_ITERS
#define P1_WIN_CAP_EQ14_ITERS 4611686018427387904ULL
#endif
#ifndef P1_WIN_CAP_F14_ROOTS
#define P1_WIN_CAP_F14_ROOTS  1125899906842624ULL
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13           2251799813685248ULL
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13        96u
#endif
#ifndef P1_CAP_R12
#define P1_CAP_R12            3377699720527872ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11            1689949371891712ULL
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10            1688850934005760ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3             1688849860263937ULL
#endif
#ifndef P1_S3_ROOT_CAP
#define P1_S3_ROOT_CAP        64u
#endif
#ifndef P1_CAP_F8
#define P1_CAP_F8             108086391056891968ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST         65536u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST     4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK       0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM      262144u
#define P1_S3_TOT_ITERS     67108864u
#define P1_S3_TOT_LEAVES    8388608u
#endif
#ifndef P1_F8_MAX_NODES
#define P1_F8_MAX_NODES     20000u
#define P1_F8_PROP_MAX      32u
#define P1_F8_MAX_GF2       512u
#endif

#define R43_MAX_CORES       12u
#define R43_CORE_BANK       16u
#ifndef R43_K_MACRO
#define R43_K_MACRO         262144u
#endif
#define R43_WIN_DRAWS       65536u
#ifndef R43_CAP_F7_MACRO
#define R43_CAP_F7_MACRO    75000000u
#endif
#ifndef R43_CAP_W16_MACRO
#define R43_CAP_W16_MACRO   850000u
#endif
#ifndef R43_CAP_G1_MACRO
#define R43_CAP_G1_MACRO    786433u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI         0x0000000000000001ULL
#define P1_G_WIN_LO         0xE16DEFD04F2AFD81ULL
#endif
#ifndef R43_G_WIN_HI
#define R43_G_WIN_HI        0x0020E40EAB7F8B0FULL
#define R43_G_WIN_LO        0x0000010477240000ULL
#endif
#define P1_CS_INIT_V5       0x3000u
#define R43_NEG_K15         0x3E640E8Cu
#define R43_DW7P15          0x20C78D82u

/* Public FIPS-180-4 SHA-256 IV and K[0..42] as compile-time hex literals (ZERO .rodata arrays!) */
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

/* Public mathematical constants of R=43 b=31 R43-P7 v2 (dW[7]=0xffff7ce0, 25b-CG, 2q-SG) */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define RING_APM           0xa2140240u
#define R43_W19_REF        0x9f925b84u
#define R43_W18_L          0xfd0c39adu
#define R43V2_W16_BASE     0x435c9680u
#define R43V2_W17_BASE     0x956a1434u
#define R43_DW18           0xeeffe000u
#define R43_DW17           0x09fe0000u
#define R43_DW16           0x7eabbe80u
#define R43_DW15           0x20c810a2u
#define R43_DW14           0xffdfd000u
#define R43_DW13           0x0c03b9a8u
#define R43_DW12           0xbffe7c41u
#define R43_DW7            0xffff7ce0u
#define R43_NEG_DW15       0xdf37ef5eu
#define R43_TGT8           0x8154c4a0u
#define R43_W7_WIT         0x4008d650u

/* CORE_b31 S_20 2q-SG structural masks + 25b-CG Floating-W[18] carry-guard masks */
#define CORE_XA            0xa2140240u
#define CORE_ME4_2Q        0x200c2000u
#define CORE_VE4_2Q        0x20040000u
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
#define CG25_MASK_U0       0x58a91495u
#define CG25_VAL_U0        0x50081084u
#define CG25_MASK_U2       0x50a11494u
#define CG25_VAL_U2        0x40001084u
#define CG25_MASK_U4       0x40000200u
#define R43_K6_SUP         0x40a11494u

/* Exact R=43 k28 in {4, 5} ds1_add(W[15], DW15) image targets */
#define IMG_DS1_4          0xffe05000u
#define IMG_DS1_5          0xffdfd000u

typedef struct {
    u32 AL11, AR11, AL10, AR10, AL9, AR9;
    u32 EL14, ER14, EL13, ER13;
    u32 T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R;
    u32 T1_11_Lb, T1_11_Rb, CE11_Lb, CE11_Rb;
    u32 EL12_b, ER12_b;
    u32 w16, w17, w15;
} f15_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be 32 bytes");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be 32 bytes");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be 32 bytes");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be 32 bytes");

static f15_surv_t g_surv_f15;
static u64 g_win_n_f14_roots = 0ULL, g_win_n_eq13 = 0ULL, g_win_n_r12 = 0ULL, g_win_n_r11 = 0ULL, g_win_n_r10 = 0ULL, g_win_n_s3 = 0ULL, g_win_n_f8 = 0ULL;

/* Retained Phase-1 pairwise-distinct core bank (M_max=12 in R43_CORE_BANK=16, ab=4 SoA -> 18,432 B .bss!) */
static w256_u32_t g_c_S8_0[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_1[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_2[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_3[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_4[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_5[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_6[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S8_7[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_W16[R43_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_W17[R43_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_10[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_11[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_C7[R43_CORE_BANK]    __attribute__((aligned(32)));
static w256_u32_t g_c_C7B[R43_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_A0[R43_CORE_BANK]    __attribute__((aligned(32)));
static w256_u32_t g_c_A1MS0[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_W16B[R43_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_L18_0[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_1[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_2[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_3[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_4[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_5[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_6[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_7[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u64_t g_c_KEY[R43_CORE_BANK]   __attribute__((aligned(32)));
static u32 g_p1_L18_0 = 0u, g_p1_L18_1 = 0u, g_p1_L18_2 = 0u, g_p1_L18_3 = 0u;
static u32 g_p1_L18_4 = 0u, g_p1_L18_5 = 0u, g_p1_L18_6 = 0u, g_p1_L18_7 = 0u;
static u32 g_ncores = 0u;

/* Dedicated eq13 root bank (ab=7, >= P1_OUT_CAP_R13=96) + eq13 DP/DFS workspace (ab=6; eq14 streams directly with ZERO buffer cap!) */
static w256_u32_t g_r13_buf[128]        __attribute__((aligned(32)));
static w256_u64_t g_ext13_reach[64]     __attribute__((aligned(32)));
static w256_u64_t g_ext13_valid[64]     __attribute__((aligned(32)));
static w256_u8_t  g_ext13_stk_su[64]    __attribute__((aligned(32)));
static w256_u32_t g_s3_w9[64]           __attribute__((aligned(32)));

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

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

/* Iterative F_8(W[8]) carry-DFS stack (16 SoA banks ab=6) + GF(2) workspace (ab=6/ab=5) */
static w256_u32_t g_f8_sk0[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk1[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk2[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk3[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk4[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk5[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk6[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sk7[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv0[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv1[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv2[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv3[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv4[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv5[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv6[64]      __attribute__((aligned(32)));
static w256_u32_t g_f8_sv7[64]      __attribute__((aligned(32)));
static w256_u32_t g_gf2_a[64]       __attribute__((aligned(32)));
static w256_u8_t  g_gf2_b[64]       __attribute__((aligned(32)));
static w256_u32_t g_gf2_pcol[32]    __attribute__((aligned(32)));

static u32 g_macro_n_f7 = 0u, g_macro_n_w16 = 0u, g_macro_n_g1 = 0u, g_macro_f7_open = 0u;
u8  g_r43_out_m0[128];
u8  g_r43_out_m1[128];
u32 g_r43_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 rr32_7(u32 x) { return (x >> 7u) | (x << 25u); }
ALWAYS_INLINE u32 rl32_7(u32 x) { return (x << 7u) | (x >> 25u); }
ALWAYS_INLINE u32 rr32_18(u32 x) { return (x >> 18u) | (x << 14u); }
ALWAYS_INLINE u32 rl32_18(u32 x) { return (x << 18u) | (x >> 14u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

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
    if ((x & 0x000000000000FFFFULL) == 0ULL) { n += 16u; x >>= 16u; }
    if ((x & 0x00000000000000FFULL) == 0ULL) { n += 8u;  x >>= 8u;  }
    if ((x & 0x000000000000000FULL) == 0ULL) { n += 4u;  x >>= 4u;  }
    if ((x & 0x0000000000000003ULL) == 0ULL) { n += 2u;  x >>= 2u;  }
    if ((x & 0x0000000000000001ULL) == 0ULL) { n += 1u; }
    return n;
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

/* Exhibited pure-scalar 2-block FIPS-180-4 SHA-256(M0(coins) || ctr_256) with 256-bit monotonic CTR counter (0 arrays, 0 ROM!) */
static u32 g_rng_iv_0, g_rng_iv_1, g_rng_iv_2, g_rng_iv_3;
static u32 g_rng_iv_4, g_rng_iv_5, g_rng_iv_6, g_rng_iv_7;
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;
LOCAL_NOINLINE void sha256_ctr_init_coins(u32 coins0, u32 coins1, u32 coins2, u32 coins3,
                                          u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
    u32 w0 = coins0, w1 = coins1, w2 = coins2, w3 = coins3;
    u32 w4 = coins4, w5 = coins5, w6 = coins6, w7 = coins7;
    u32 w8 = 0x52343356u, w9 = 0x35435452u, w10 = 0u, w11 = 0u;
    u32 w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
    u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
    u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
    u32 t1, t2;
    t1=h+S1(e)+CH(e,f,g)+0x428a2f98u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x71374491u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xb5c0fbcfu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xe9b5dba5u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x3956c25bu+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x59f111f1u+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x923f82a4u+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xab1c5ed5u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xd807aa98u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x12835b01u+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x243185beu+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x550c7dc3u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x72be5d74u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x80deb1feu+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x9bdc06a7u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xc19bf174u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0xe49b69c1u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0xefbe4786u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x0fc19dc6u+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x240ca1ccu+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x2de92c6fu+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x4a7484aau+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x5cb0a9dcu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x76f988dau+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0x983e5152u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0xa831c66du+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0xb00327c8u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0xbf597fc7u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0xc6e00bf3u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xd5a79147u+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0x06ca6351u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0x14292967u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0x27b70a85u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0x2e1b2138u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x4d2c6dfcu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x53380d13u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x650a7354u+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x766a0abbu+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x81c2c92eu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x92722c85u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0xa2bfe8a1u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0xa81a664bu+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0xc24b8b70u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0xc76c51a3u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0xd192e819u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xd6990624u+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0xf40e3585u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0x106aa070u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0x19a4c116u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0x1e376c08u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x2748774cu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x34b0bcb5u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x391c0cb3u+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x4ed8aa4au+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x5b9cca4fu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x682e6ff3u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0x748f82eeu+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0x78a5636fu+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0x84c87814u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0x8cc70208u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0x90befffau+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xa4506cebu+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0xbef9a3f7u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0xc67178f2u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    g_rng_iv_0 = a + SHA256_IV_0; g_rng_iv_1 = b + SHA256_IV_1;
    g_rng_iv_2 = c + SHA256_IV_2; g_rng_iv_3 = d + SHA256_IV_3;
    g_rng_iv_4 = e + SHA256_IV_4; g_rng_iv_5 = f + SHA256_IV_5;
    g_rng_iv_6 = g + SHA256_IV_6; g_rng_iv_7 = h + SHA256_IV_7;
    g_rng_ctr_0 = 0ULL; g_rng_ctr_1 = 0ULL; g_rng_ctr_2 = 0ULL; g_rng_ctr_3 = 0ULL;
}

LOCAL_NOINLINE u256_t sha256_ctr_rng_256(void) {
    u64 c0 = g_rng_ctr_0, c1 = g_rng_ctr_1, c2 = g_rng_ctr_2, c3 = g_rng_ctr_3;
    u64 n0 = c0 + 1ULL;
    g_rng_ctr_0 = n0;
    if (n0 == 0ULL) {
        u64 n1 = c1 + 1ULL;
        g_rng_ctr_1 = n1;
        if (n1 == 0ULL) {
            u64 n2 = c2 + 1ULL;
            g_rng_ctr_2 = n2;
            if (n2 == 0ULL) g_rng_ctr_3 = c3 + 1ULL;
        }
    }
    u32 w0 = (u32)(c0), w1 = (u32)(c0 >> 32u), w2 = (u32)(c1), w3 = (u32)(c1 >> 32u);
    u32 w4 = (u32)(c2), w5 = (u32)(c2 >> 32u), w6 = (u32)(c3), w7 = (u32)(c3 >> 32u);
    u32 w8 = 0x80000000u, w9 = 0u, w10 = 0u, w11 = 0u;
    u32 w12 = 0u, w13 = 0u, w14 = 0u, w15 = 768u;
    u32 a = g_rng_iv_0, b = g_rng_iv_1, c = g_rng_iv_2, d = g_rng_iv_3;
    u32 e = g_rng_iv_4, f = g_rng_iv_5, g = g_rng_iv_6, h = g_rng_iv_7;
    u32 t1, t2;
    t1=h+S1(e)+CH(e,f,g)+0x428a2f98u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x71374491u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xb5c0fbcfu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xe9b5dba5u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x3956c25bu+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x59f111f1u+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x923f82a4u+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xab1c5ed5u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xd807aa98u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x12835b01u+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x243185beu+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x550c7dc3u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x72be5d74u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x80deb1feu+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0x9bdc06a7u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    t1=h+S1(e)+CH(e,f,g)+0xc19bf174u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0xe49b69c1u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0xefbe4786u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x0fc19dc6u+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x240ca1ccu+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x2de92c6fu+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x4a7484aau+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x5cb0a9dcu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x76f988dau+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0x983e5152u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0xa831c66du+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0xb00327c8u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0xbf597fc7u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0xc6e00bf3u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xd5a79147u+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0x06ca6351u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0x14292967u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0x27b70a85u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0x2e1b2138u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x4d2c6dfcu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x53380d13u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x650a7354u+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x766a0abbu+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x81c2c92eu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x92722c85u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0xa2bfe8a1u+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0xa81a664bu+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0xc24b8b70u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0xc76c51a3u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0xd192e819u+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xd6990624u+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0xf40e3585u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0x106aa070u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w0=s1(w14)+w9+s0(w1)+w0;
    t1=h+S1(e)+CH(e,f,g)+0x19a4c116u+w0;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w1=s1(w15)+w10+s0(w2)+w1;
    t1=h+S1(e)+CH(e,f,g)+0x1e376c08u+w1;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w2=s1(w0)+w11+s0(w3)+w2;
    t1=h+S1(e)+CH(e,f,g)+0x2748774cu+w2;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w3=s1(w1)+w12+s0(w4)+w3;
    t1=h+S1(e)+CH(e,f,g)+0x34b0bcb5u+w3;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w4=s1(w2)+w13+s0(w5)+w4;
    t1=h+S1(e)+CH(e,f,g)+0x391c0cb3u+w4;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w5=s1(w3)+w14+s0(w6)+w5;
    t1=h+S1(e)+CH(e,f,g)+0x4ed8aa4au+w5;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w6=s1(w4)+w15+s0(w7)+w6;
    t1=h+S1(e)+CH(e,f,g)+0x5b9cca4fu+w6;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w7=s1(w5)+w0+s0(w8)+w7;
    t1=h+S1(e)+CH(e,f,g)+0x682e6ff3u+w7;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w8=s1(w6)+w1+s0(w9)+w8;
    t1=h+S1(e)+CH(e,f,g)+0x748f82eeu+w8;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w9=s1(w7)+w2+s0(w10)+w9;
    t1=h+S1(e)+CH(e,f,g)+0x78a5636fu+w9;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w10=s1(w8)+w3+s0(w11)+w10;
    t1=h+S1(e)+CH(e,f,g)+0x84c87814u+w10;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w11=s1(w9)+w4+s0(w12)+w11;
    t1=h+S1(e)+CH(e,f,g)+0x8cc70208u+w11;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w12=s1(w10)+w5+s0(w13)+w12;
    t1=h+S1(e)+CH(e,f,g)+0x90befffau+w12;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w13=s1(w11)+w6+s0(w14)+w13;
    t1=h+S1(e)+CH(e,f,g)+0xa4506cebu+w13;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w14=s1(w12)+w7+s0(w15)+w14;
    t1=h+S1(e)+CH(e,f,g)+0xbef9a3f7u+w14;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    w15=s1(w13)+w8+s0(w0)+w15;
    t1=h+S1(e)+CH(e,f,g)+0xc67178f2u+w15;t2=S0(a)+MAJ(a,b,c);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;
    u256_t out;
    out.w0 = ((u64)(a + g_rng_iv_0) << 32u) | (u64)(b + g_rng_iv_1);
    out.w1 = ((u64)(c + g_rng_iv_2) << 32u) | (u64)(d + g_rng_iv_3);
    out.w2 = ((u64)(e + g_rng_iv_4) << 32u) | (u64)(f + g_rng_iv_5);
    out.w3 = ((u64)(g + g_rng_iv_6) << 32u) | (u64)(h + g_rng_iv_7);
    return out;
}

LOCAL_NOINLINE state8_t compress43_reg(state8_t cv, blk16_t blk) {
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
#define R43_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42;
    R43_CSTEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R43_CSTEP(SHA256_K_17, w17, w15, w10, w2,  w1);
    R43_CSTEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R43_CSTEP(SHA256_K_19, w19, w17, w12, w4,  w3);
    R43_CSTEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R43_CSTEP(SHA256_K_21, w21, w19, w14, w6,  w5);
    R43_CSTEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R43_CSTEP(SHA256_K_23, w23, w21, w16, w8,  w7);
    R43_CSTEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R43_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R43_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R43_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R43_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R43_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R43_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R43_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R43_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R43_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R43_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R43_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R43_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R43_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R43_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R43_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R43_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R43_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R43_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26);
#undef R43_CSTEP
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
 * APPENDIX D — PHASE 1: BITSLICE-UNIFIED v4 (58/41) + PER-OUTER FRESH 256-BIT SHA-256 CTR
 *   + 5-BIT LFSR CHECKPOINT COUNTERS + PURE-U32 BITWAVE + ZERO-RAM FULL-2^32 find_rch_exact
 *   + ZERO-LOOPREAD STAGE-3/F8 + M_max=12
 * ========================================================================================== */
typedef struct {
    u32 cEL13, cER13, cAL9, cAR9;
    u32 EL12_cL, EL12_cR, ne15L, ne15R;
    u32 bA8L, bA8R, a1110xL, a1110xR;
    u32 AL10, AR10, EL14, ER14, rhs16;
} r43v5_outer_t;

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

/* Shared Boolean Circuit Primitives (100% verified bit-exact & gate-counted in kat_r43_v5c_prod.c!) */
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b ^ 1u; }                            /* 0g NOT */
ALWAYS_INLINE u32 bool_lfsr5(u32 x) { return ((x << 1u) & 0x1Eu) | (((x >> 4u) ^ (x >> 2u)) & 1u); } /* 1g XOR (period 31!) */
ALWAYS_INLINE u32 bool_eq5_1(u32 x) { return (x & 1u) & ~((x >> 1u) | (x >> 2u) | (x >> 3u) | (x >> 4u)); } /* 4g (3 OR + 1 AND) */
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u) & 0xFFFFu; }                    /* 29g exact 16b HA ripple (> B_det=36,015!) */
ALWAYS_INLINE u32 bool_inc25(u32 x) { return (x + 1u) & 0x1FFFFFFu; }                 /* 47g exact 25b HA ripple (> B_det=27,482,843!) */
ALWAYS_INLINE u32 bool_inc26(u32 x) { return (x + 1u) & 0x3FFFFFFu; }                 /* 49g exact 26b HA ripple (> B_det=41,682,779!) */
ALWAYS_INLINE u32 bool_inc27(u32 x) { return (x + 1u) & 0x7FFFFFFu; }                 /* 51g exact 27b HA ripple (> B_det=127,993,956!) */
ALWAYS_INLINE u32 bool_add_const32_k(u32 x, u32 K) { return x + K; }                  /* 2*(31-tz(K))-1 exact const adder */
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x, u32 y16) { return x + y16; }                /* 108g exact 32+16 adder */
ALWAYS_INLINE u32 bool_concat_hi16_lo16(u32 hi16, u32 lo16) { return hi16 | lo16; }   /* 0g disjoint-bit wire concat */
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x); }                                 /* 54g exact sigma1 */
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x); }                                 /* 61g exact sigma0 */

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

/* CIRCUIT_BOOL_PRE_CS: 8g exact shared outer^borrow pre-extraction */
ALWAYS_INLINE u32 bool_pre_cs_0(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>0u)&1u, c1=(o.cER13>>0u)&1u, c2=(o.cAL9>>0u)&1u, c3=(o.cAR9>>0u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_1(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>1u)&1u, c1=(o.cER13>>1u)&1u, c2=(o.cAL9>>1u)&1u, c3=(o.cAR9>>1u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_3(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>3u)&1u, c1=(o.cER13>>3u)&1u, c2=(o.cAL9>>3u)&1u, c3=(o.cAR9>>3u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_5(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>5u)&1u, c1=(o.cER13>>5u)&1u, c2=(o.cAL9>>5u)&1u, c3=(o.cAR9>>5u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_6(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>6u)&1u, c1=(o.cER13>>6u)&1u, c2=(o.cAL9>>6u)&1u, c3=(o.cAR9>>6u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_7(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>7u)&1u, c1=(o.cER13>>7u)&1u, c2=(o.cAL9>>7u)&1u, c3=(o.cAR9>>7u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_8(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>8u)&1u, c1=(o.cER13>>8u)&1u, c2=(o.cAL9>>8u)&1u, c3=(o.cAR9>>8u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_9(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>9u)&1u, c1=(o.cER13>>9u)&1u, c2=(o.cAL9>>9u)&1u, c3=(o.cAR9>>9u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_10(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>10u)&1u, c1=(o.cER13>>10u)&1u, c2=(o.cAL9>>10u)&1u, c3=(o.cAR9>>10u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_11(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>11u)&1u, c1=(o.cER13>>11u)&1u, c2=(o.cAL9>>11u)&1u, c3=(o.cAR9>>11u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_13(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>13u)&1u, c1=(o.cER13>>13u)&1u, c2=(o.cAL9>>13u)&1u, c3=(o.cAR9>>13u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_18(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>18u)&1u, c1=(o.cER13>>18u)&1u, c2=(o.cAL9>>18u)&1u, c3=(o.cAR9>>18u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_22(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>22u)&1u, c1=(o.cER13>>22u)&1u, c2=(o.cAL9>>22u)&1u, c3=(o.cAR9>>22u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_24(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>24u)&1u, c1=(o.cER13>>24u)&1u, c2=(o.cAL9>>24u)&1u, c3=(o.cAR9>>24u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}
ALWAYS_INLINE u32 bool_pre_cs_30(r43v5_outer_t o, u32 cs) {
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>30u)&1u, c1=(o.cER13>>30u)&1u, c2=(o.cAL9>>30u)&1u, c3=(o.cAR9>>30u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
return (x0<<0u)|(b0<<1u)|(x1<<2u)|(b1<<3u)|(x2<<4u)|(b2<<5u)|(x3<<6u)|(b3<<7u);
}

/* CIRCUIT_BOOL_PRE17_FROM_CS: 50g exact w17 half-tree from pre_cs */
ALWAYS_INLINE u32 bool_pre17_from_cs_0(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 0u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>0u)&1u, ((o.ne15L>>0u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>0u)&1u, ((o.ne15R>>0u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>0u)&1u)&a9L, xaR = ((o.a1110xR>>0u)&1u)&a9R;
u32 ar10=(o.AR10>>0u)&1u, al10=(o.AL10>>0u)&1u, er14=(o.ER14>>0u)&1u, el14=(o.EL14>>0u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>0u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>0u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_from_cs_1(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 1u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>1u)&1u, ((o.ne15L>>1u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>1u)&1u, ((o.ne15R>>1u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>1u)&1u)&a9L, xaR = ((o.a1110xR>>1u)&1u)&a9R;
u32 ar10=(o.AR10>>1u)&1u, al10=(o.AL10>>1u)&1u, er14=(o.ER14>>1u)&1u, el14=(o.EL14>>1u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>1u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>1u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_from_cs_3(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 3u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>3u)&1u, ((o.ne15L>>3u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>3u)&1u, ((o.ne15R>>3u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>3u)&1u)&a9L, xaR = ((o.a1110xR>>3u)&1u)&a9R;
u32 ar10=(o.AR10>>3u)&1u, al10=(o.AL10>>3u)&1u, er14=(o.ER14>>3u)&1u, el14=(o.EL14>>3u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>3u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>3u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_from_cs_6(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 6u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>6u)&1u, ((o.ne15L>>6u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>6u)&1u, ((o.ne15R>>6u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>6u)&1u)&a9L, xaR = ((o.a1110xR>>6u)&1u)&a9R;
u32 ar10=(o.AR10>>6u)&1u, al10=(o.AL10>>6u)&1u, er14=(o.ER14>>6u)&1u, el14=(o.EL14>>6u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>6u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>6u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_from_cs_10(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 10u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>10u)&1u, ((o.ne15L>>10u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>10u)&1u, ((o.ne15R>>10u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>10u)&1u)&a9L, xaR = ((o.a1110xR>>10u)&1u)&a9R;
u32 ar10=(o.AR10>>10u)&1u, al10=(o.AL10>>10u)&1u, er14=(o.ER14>>10u)&1u, el14=(o.EL14>>10u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>10u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>10u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_from_cs_13(r43v5_outer_t o, u32 cs, u32 pcs, u32 w17) {
u32 u17 = (w17 >> 13u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>13u)&1u, ((o.ne15L>>13u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>13u)&1u, ((o.ne15R>>13u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>13u)&1u)&a9L, xaR = ((o.a1110xR>>13u)&1u)&a9R;
u32 ar10=(o.AR10>>13u)&1u, al10=(o.AL10>>13u)&1u, er14=(o.ER14>>13u)&1u, el14=(o.EL14>>13u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>13u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>13u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}

/* CIRCUIT_BOOL_PRE17_V4: 58g exact combined w17 half-tree (8g + 50g) */
ALWAYS_INLINE u32 bool_pre17_v4_2(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 2u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>2u)&1u, c1=(o.cER13>>2u)&1u, c2=(o.cAL9>>2u)&1u, c3=(o.cAR9>>2u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>2u)&1u, ((o.ne15L>>2u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>2u)&1u, ((o.ne15R>>2u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>2u)&1u)&a9L, xaR = ((o.a1110xR>>2u)&1u)&a9R;
u32 ar10=(o.AR10>>2u)&1u, al10=(o.AL10>>2u)&1u, er14=(o.ER14>>2u)&1u, el14=(o.EL14>>2u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>2u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>2u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_12(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 12u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>12u)&1u, c1=(o.cER13>>12u)&1u, c2=(o.cAL9>>12u)&1u, c3=(o.cAR9>>12u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>12u)&1u, ((o.ne15L>>12u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>12u)&1u, ((o.ne15R>>12u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>12u)&1u)&a9L, xaR = ((o.a1110xR>>12u)&1u)&a9R;
u32 ar10=(o.AR10>>12u)&1u, al10=(o.AL10>>12u)&1u, er14=(o.ER14>>12u)&1u, el14=(o.EL14>>12u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>12u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>12u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_16(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 16u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>16u)&1u, c1=(o.cER13>>16u)&1u, c2=(o.cAL9>>16u)&1u, c3=(o.cAR9>>16u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>16u)&1u, ((o.ne15L>>16u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>16u)&1u, ((o.ne15R>>16u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>16u)&1u)&a9L, xaR = ((o.a1110xR>>16u)&1u)&a9R;
u32 ar10=(o.AR10>>16u)&1u, al10=(o.AL10>>16u)&1u, er14=(o.ER14>>16u)&1u, el14=(o.EL14>>16u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>16u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>16u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_17(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 17u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>17u)&1u, c1=(o.cER13>>17u)&1u, c2=(o.cAL9>>17u)&1u, c3=(o.cAR9>>17u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>17u)&1u, ((o.ne15L>>17u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>17u)&1u, ((o.ne15R>>17u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>17u)&1u)&a9L, xaR = ((o.a1110xR>>17u)&1u)&a9R;
u32 ar10=(o.AR10>>17u)&1u, al10=(o.AL10>>17u)&1u, er14=(o.ER14>>17u)&1u, el14=(o.EL14>>17u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>17u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>17u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_21(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 21u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>21u)&1u, c1=(o.cER13>>21u)&1u, c2=(o.cAL9>>21u)&1u, c3=(o.cAR9>>21u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>21u)&1u, ((o.ne15L>>21u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>21u)&1u, ((o.ne15R>>21u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>21u)&1u)&a9L, xaR = ((o.a1110xR>>21u)&1u)&a9R;
u32 ar10=(o.AR10>>21u)&1u, al10=(o.AL10>>21u)&1u, er14=(o.ER14>>21u)&1u, el14=(o.EL14>>21u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>21u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>21u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_27(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 27u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>27u)&1u, c1=(o.cER13>>27u)&1u, c2=(o.cAL9>>27u)&1u, c3=(o.cAR9>>27u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>27u)&1u, ((o.ne15L>>27u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>27u)&1u, ((o.ne15R>>27u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>27u)&1u)&a9L, xaR = ((o.a1110xR>>27u)&1u)&a9R;
u32 ar10=(o.AR10>>27u)&1u, al10=(o.AL10>>27u)&1u, er14=(o.ER14>>27u)&1u, el14=(o.EL14>>27u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>27u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>27u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}
ALWAYS_INLINE u32 bool_pre17_v4_28(r43v5_outer_t o, u32 cs, u32 w17) {
u32 u17 = (w17 >> 28u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 c0=(o.cEL13>>28u)&1u, c1=(o.cER13>>28u)&1u, c2=(o.cAL9>>28u)&1u, c3=(o.cAR9>>28u)&1u;
u32 x0=c0^be13L, b0=(c0^1u)&be13L, x1=c1^be13R, b1=(c1^1u)&be13R;
u32 x2=c2^ba9L, b2=(c2^1u)&ba9L, x3=c3^ba9R, b3=(c3^1u)&ba9R;
u32 e13L = x0 ^ u17, nbe13L = b0 | ((x0 ^ 1u) & u17);
u32 e13R = x1 ^ u17, nbe13R = b1 | ((x1 ^ 1u) & u17);
u32 a9L = x2 ^ u17, nba9L = b2 | ((x2 ^ 1u) & u17);
u32 a9R = x3 ^ u17, nba9R = b3 | ((x3 ^ 1u) & u17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>28u)&1u, ((o.ne15L>>28u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>28u)&1u, ((o.ne15R>>28u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>28u)&1u)&a9L, xaR = ((o.a1110xR>>28u)&1u)&a9R;
u32 ar10=(o.AR10>>28u)&1u, al10=(o.AL10>>28u)&1u, er14=(o.ER14>>28u)&1u, el14=(o.EL14>>28u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>28u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>28u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)
| (ncaL0<<6u)|(ncaR0<<7u)|(xL<<8u)|(bxL<<9u)|(xR<<10u)|(bxR<<11u)
| (zL<<12u)|(gL<<13u)|(zR<<14u)|(gR<<15u)
| (mRa<<16u)|(mRx<<17u)|(mLa<<18u)|(mLx<<19u)|(cRa<<20u)|(cLa<<21u);
}

/* CIRCUIT_BOOL_POST16_V4: 41g exact w16 half-tree (inductive c2 & c1 == 0!) */
ALWAYS_INLINE u32 bool_post16_v4_0(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 0u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>0u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>0u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>0u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_1(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 1u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>1u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>1u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>1u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_2(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 2u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>2u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>2u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>2u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_3(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 3u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>3u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>3u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>3u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_6(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 6u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>6u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>6u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>6u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_10(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 10u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>10u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>10u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>10u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_12(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 12u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>12u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>12u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>12u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_13(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 13u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>13u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>13u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>13u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_16(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 16u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>16u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>16u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>16u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_17(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 17u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>17u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>17u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>17u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_21(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 21u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>21u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>21u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>21u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_27(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 27u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>27u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>27u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>27u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_post16_v4_28(r43v5_outer_t o, u32 cs, u32 pre, u32 w16) {
u32 b16 = (w16 >> 28u) & 1u;
u32 ncaL0=(pre>>6u)&1u, ncaR0=(pre>>7u)&1u;
u32 xL=(pre>>8u)&1u, bxL=(pre>>9u)&1u, xR=(pre>>10u)&1u, bxR=(pre>>11u)&1u;
u32 zL=(pre>>12u)&1u, gL=(pre>>13u)&1u, zR=(pre>>14u)&1u, gR=(pre>>15u)&1u;
u32 mRa=(pre>>16u)&1u, mRx=(pre>>17u)&1u, mLa=(pre>>18u)&1u, mLx=(pre>>19u)&1u;
u32 cRa=(pre>>20u)&1u, cLa=(pre>>21u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((((o.ER14>>28u)&1u) ^ 1u) & e12R);
u32 chL = cLa ^ ((((o.EL14>>28u)&1u) ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>28u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (pre & 0x3Fu)|(nbewL<<6u)|(nbewR<<7u)|(ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)
| (nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}

/* CIRCUIT_BOOL_SLICE1_FROM_CS: 91g exact 1-bit slice from pre_cs (50g + 41g) */
ALWAYS_INLINE u32 bool_slice1_from_cs_5(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 5u) & 1u, b17 = (w17 >> 5u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>5u)&1u, ((o.ne15L>>5u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>5u)&1u, ((o.ne15R>>5u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>5u)&1u)&a9L, xaR = ((o.a1110xR>>5u)&1u)&a9R;
u32 ar10=(o.AR10>>5u)&1u, al10=(o.AL10>>5u)&1u, er14=(o.ER14>>5u)&1u, el14=(o.EL14>>5u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>5u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>5u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>5u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_7(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 7u) & 1u, b17 = (w17 >> 7u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>7u)&1u, ((o.ne15L>>7u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>7u)&1u, ((o.ne15R>>7u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>7u)&1u)&a9L, xaR = ((o.a1110xR>>7u)&1u)&a9R;
u32 ar10=(o.AR10>>7u)&1u, al10=(o.AL10>>7u)&1u, er14=(o.ER14>>7u)&1u, el14=(o.EL14>>7u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>7u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>7u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>7u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_8(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 8u) & 1u, b17 = (w17 >> 8u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>8u)&1u, ((o.ne15L>>8u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>8u)&1u, ((o.ne15R>>8u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>8u)&1u)&a9L, xaR = ((o.a1110xR>>8u)&1u)&a9R;
u32 ar10=(o.AR10>>8u)&1u, al10=(o.AL10>>8u)&1u, er14=(o.ER14>>8u)&1u, el14=(o.EL14>>8u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>8u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>8u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>8u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_9(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 9u) & 1u, b17 = (w17 >> 9u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>9u)&1u, ((o.ne15L>>9u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>9u)&1u, ((o.ne15R>>9u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>9u)&1u)&a9L, xaR = ((o.a1110xR>>9u)&1u)&a9R;
u32 ar10=(o.AR10>>9u)&1u, al10=(o.AL10>>9u)&1u, er14=(o.ER14>>9u)&1u, el14=(o.EL14>>9u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>9u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>9u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>9u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_11(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 11u) & 1u, b17 = (w17 >> 11u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>11u)&1u, ((o.ne15L>>11u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>11u)&1u, ((o.ne15R>>11u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>11u)&1u)&a9L, xaR = ((o.a1110xR>>11u)&1u)&a9R;
u32 ar10=(o.AR10>>11u)&1u, al10=(o.AL10>>11u)&1u, er14=(o.ER14>>11u)&1u, el14=(o.EL14>>11u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>11u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>11u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>11u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_18(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 18u) & 1u, b17 = (w17 >> 18u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>18u)&1u, ((o.ne15L>>18u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>18u)&1u, ((o.ne15R>>18u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>18u)&1u)&a9L, xaR = ((o.a1110xR>>18u)&1u)&a9R;
u32 ar10=(o.AR10>>18u)&1u, al10=(o.AL10>>18u)&1u, er14=(o.ER14>>18u)&1u, el14=(o.EL14>>18u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>18u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>18u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>18u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_22(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 22u) & 1u, b17 = (w17 >> 22u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>22u)&1u, ((o.ne15L>>22u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>22u)&1u, ((o.ne15R>>22u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>22u)&1u)&a9L, xaR = ((o.a1110xR>>22u)&1u)&a9R;
u32 ar10=(o.AR10>>22u)&1u, al10=(o.AL10>>22u)&1u, er14=(o.ER14>>22u)&1u, el14=(o.EL14>>22u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>22u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>22u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>22u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_24(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 24u) & 1u, b17 = (w17 >> 24u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>24u)&1u, ((o.ne15L>>24u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>24u)&1u, ((o.ne15R>>24u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>24u)&1u)&a9L, xaR = ((o.a1110xR>>24u)&1u)&a9R;
u32 ar10=(o.AR10>>24u)&1u, al10=(o.AL10>>24u)&1u, er14=(o.ER14>>24u)&1u, el14=(o.EL14>>24u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>24u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>24u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>24u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_from_cs_30(r43v5_outer_t o, u32 cs, u32 pcs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 30u) & 1u, b17 = (w17 >> 30u) & 1u;
u32 x0=(pcs>>0u)&1u, b0=(pcs>>1u)&1u, x1=(pcs>>2u)&1u, b1=(pcs>>3u)&1u;
u32 x2=(pcs>>4u)&1u, b2=(pcs>>5u)&1u, x3=(pcs>>6u)&1u, b3=(pcs>>7u)&1u;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>30u)&1u, ((o.ne15L>>30u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>30u)&1u, ((o.ne15R>>30u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>30u)&1u)&a9L, xaR = ((o.a1110xR>>30u)&1u)&a9R;
u32 ar10=(o.AR10>>30u)&1u, al10=(o.AL10>>30u)&1u, er14=(o.ER14>>30u)&1u, el14=(o.EL14>>30u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>30u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>30u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>30u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}

/* CIRCUIT_BOOL_SLICE1_V4: 99g exact full 1-bit slice (8g + 50g + 41g) */
ALWAYS_INLINE u32 bool_slice1_v4_4(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 4u) & 1u, b17 = (w17 >> 4u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>4u)&1u, k1=(o.cER13>>4u)&1u, k2=(o.cAL9>>4u)&1u, k3=(o.cAR9>>4u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>4u)&1u, ((o.ne15L>>4u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>4u)&1u, ((o.ne15R>>4u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>4u)&1u)&a9L, xaR = ((o.a1110xR>>4u)&1u)&a9R;
u32 ar10=(o.AR10>>4u)&1u, al10=(o.AL10>>4u)&1u, er14=(o.ER14>>4u)&1u, el14=(o.EL14>>4u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>4u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>4u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>4u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_14(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 14u) & 1u, b17 = (w17 >> 14u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>14u)&1u, k1=(o.cER13>>14u)&1u, k2=(o.cAL9>>14u)&1u, k3=(o.cAR9>>14u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>14u)&1u, ((o.ne15L>>14u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>14u)&1u, ((o.ne15R>>14u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>14u)&1u)&a9L, xaR = ((o.a1110xR>>14u)&1u)&a9R;
u32 ar10=(o.AR10>>14u)&1u, al10=(o.AL10>>14u)&1u, er14=(o.ER14>>14u)&1u, el14=(o.EL14>>14u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>14u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>14u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>14u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_15(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 15u) & 1u, b17 = (w17 >> 15u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>15u)&1u, k1=(o.cER13>>15u)&1u, k2=(o.cAL9>>15u)&1u, k3=(o.cAR9>>15u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>15u)&1u, ((o.ne15L>>15u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>15u)&1u, ((o.ne15R>>15u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>15u)&1u)&a9L, xaR = ((o.a1110xR>>15u)&1u)&a9R;
u32 ar10=(o.AR10>>15u)&1u, al10=(o.AL10>>15u)&1u, er14=(o.ER14>>15u)&1u, el14=(o.EL14>>15u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>15u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>15u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>15u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_19(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 19u) & 1u, b17 = (w17 >> 19u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>19u)&1u, k1=(o.cER13>>19u)&1u, k2=(o.cAL9>>19u)&1u, k3=(o.cAR9>>19u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>19u)&1u, ((o.ne15L>>19u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>19u)&1u, ((o.ne15R>>19u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>19u)&1u)&a9L, xaR = ((o.a1110xR>>19u)&1u)&a9R;
u32 ar10=(o.AR10>>19u)&1u, al10=(o.AL10>>19u)&1u, er14=(o.ER14>>19u)&1u, el14=(o.EL14>>19u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>19u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>19u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>19u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_20(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 20u) & 1u, b17 = (w17 >> 20u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>20u)&1u, k1=(o.cER13>>20u)&1u, k2=(o.cAL9>>20u)&1u, k3=(o.cAR9>>20u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>20u)&1u, ((o.ne15L>>20u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>20u)&1u, ((o.ne15R>>20u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>20u)&1u)&a9L, xaR = ((o.a1110xR>>20u)&1u)&a9R;
u32 ar10=(o.AR10>>20u)&1u, al10=(o.AL10>>20u)&1u, er14=(o.ER14>>20u)&1u, el14=(o.EL14>>20u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>20u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>20u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>20u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_23(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 23u) & 1u, b17 = (w17 >> 23u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>23u)&1u, k1=(o.cER13>>23u)&1u, k2=(o.cAL9>>23u)&1u, k3=(o.cAR9>>23u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>23u)&1u, ((o.ne15L>>23u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>23u)&1u, ((o.ne15R>>23u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>23u)&1u)&a9L, xaR = ((o.a1110xR>>23u)&1u)&a9R;
u32 ar10=(o.AR10>>23u)&1u, al10=(o.AL10>>23u)&1u, er14=(o.ER14>>23u)&1u, el14=(o.EL14>>23u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>23u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>23u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>23u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_25(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 25u) & 1u, b17 = (w17 >> 25u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>25u)&1u, k1=(o.cER13>>25u)&1u, k2=(o.cAL9>>25u)&1u, k3=(o.cAR9>>25u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>25u)&1u, ((o.ne15L>>25u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>25u)&1u, ((o.ne15R>>25u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>25u)&1u)&a9L, xaR = ((o.a1110xR>>25u)&1u)&a9R;
u32 ar10=(o.AR10>>25u)&1u, al10=(o.AL10>>25u)&1u, er14=(o.ER14>>25u)&1u, el14=(o.EL14>>25u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>25u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>25u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>25u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_26(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 26u) & 1u, b17 = (w17 >> 26u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>26u)&1u, k1=(o.cER13>>26u)&1u, k2=(o.cAL9>>26u)&1u, k3=(o.cAR9>>26u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>26u)&1u, ((o.ne15L>>26u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>26u)&1u, ((o.ne15R>>26u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>26u)&1u)&a9L, xaR = ((o.a1110xR>>26u)&1u)&a9R;
u32 ar10=(o.AR10>>26u)&1u, al10=(o.AL10>>26u)&1u, er14=(o.ER14>>26u)&1u, el14=(o.EL14>>26u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>26u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>26u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>26u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_29(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 29u) & 1u, b17 = (w17 >> 29u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>29u)&1u, k1=(o.cER13>>29u)&1u, k2=(o.cAL9>>29u)&1u, k3=(o.cAR9>>29u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>29u)&1u, ((o.ne15L>>29u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>29u)&1u, ((o.ne15R>>29u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>29u)&1u)&a9L, xaR = ((o.a1110xR>>29u)&1u)&a9R;
u32 ar10=(o.AR10>>29u)&1u, al10=(o.AL10>>29u)&1u, er14=(o.ER14>>29u)&1u, el14=(o.EL14>>29u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>29u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>29u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>29u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}
ALWAYS_INLINE u32 bool_slice1_v4_31(r43v5_outer_t o, u32 cs, u32 w16, u32 w17) {
u32 b16 = (w16 >> 31u) & 1u, b17 = (w17 >> 31u) & 1u;
u32 be13L=(cs>>0u)&1u, be13R=(cs>>1u)&1u, ba9L=(cs>>2u)&1u, ba9R=(cs>>3u)&1u;
u32 k0=(o.cEL13>>31u)&1u, k1=(o.cER13>>31u)&1u, k2=(o.cAL9>>31u)&1u, k3=(o.cAR9>>31u)&1u;
u32 x0=k0^be13L, b0=(k0^1u)&be13L, x1=k1^be13R, b1=(k1^1u)&be13R;
u32 x2=k2^ba9L, b2=(k2^1u)&ba9L, x3=k3^ba9R, b3=(k3^1u)&ba9R;
u32 e13L = x0 ^ b17, nbe13L = b0 | ((x0 ^ 1u) & b17);
u32 e13R = x1 ^ b17, nbe13R = b1 | ((x1 ^ 1u) & b17);
u32 a9L = x2 ^ b17, nba9L = b2 | ((x2 ^ 1u) & b17);
u32 a9R = x3 ^ b17, nba9R = b3 | ((x3 ^ 1u) & b17);
u32 be12L=(cs>>4u)&1u, be12R=(cs>>5u)&1u, bewL=(cs>>6u)&1u, bewR=(cs>>7u)&1u;
u32 caL0=(cs>>8u)&1u, caL1=(cs>>9u)&1u, caR0=(cs>>10u)&1u, caR1=(cs>>11u)&1u;
u32 c0=(cs>>12u)&1u, c1=(cs>>13u)&1u, c2=(cs>>14u)&1u;
u32 e12bL, e12bR;
SUB1_32((o.EL12_cL>>31u)&1u, ((o.ne15L>>31u)&1u)&e13L, be12L, e12bL, be12L);
SUB1_32((o.EL12_cR>>31u)&1u, ((o.ne15R>>31u)&1u)&e13R, be12R, e12bR, be12R);
u32 xaL = ((o.a1110xL>>31u)&1u)&a9L, xaR = ((o.a1110xR>>31u)&1u)&a9R;
u32 ar10=(o.AR10>>31u)&1u, al10=(o.AL10>>31u)&1u, er14=(o.ER14>>31u)&1u, el14=(o.EL14>>31u)&1u;
u32 mRa = ar10 & a9R, mRx = ar10 ^ a9R, mLa = al10 & a9L, mLx = al10 ^ a9L;
u32 cRa = er14 & e13R, cLa = el14 & e13L;
u32 pA8L, ncaL0, pA8R, ncaR0;
FA_32((o.bA8L>>31u)&1u, xaL, caL0, pA8L, ncaL0);
FA_32((o.bA8R>>31u)&1u, xaR, caR0, pA8R, ncaR0);
u32 xL = e12bL ^ bewL, bxL = (e12bL ^ 1u) & bewL;
u32 xR = e12bR ^ bewR, bxR = (e12bR ^ 1u) & bewR;
u32 zL = pA8L ^ caL1, gL = pA8L & caL1;
u32 zR = pA8R ^ caR1, gR = pA8R & caR1;
u32 e12L = xL ^ b16, nbewL = bxL | ((xL ^ 1u) & b16);
u32 e12R = xR ^ b16, nbewR = bxR | ((xR ^ 1u) & b16);
u32 a8L = e12L ^ zL, ncaL1 = gL | (zL & e12L);
u32 a8R = e12R ^ zR, ncaR1 = gR | (zR & e12R);
u32 majR = mRa ^ (mRx & a8R), majL = mLa ^ (mLx & a8L);
u32 chR = cRa ^ ((er14 ^ 1u) & e12R), chL = cLa ^ ((el14 ^ 1u) & e12L);
u32 s0_, c0_, s1_, c1_, sc, cc2;
FA_32(majR, chL, majL ^ 1u, s0_, c0_);
FA_32(s0_, chR ^ 1u, ((o.rhs16>>31u)&1u) ^ 1u, s1_, c1_);
u32 bok = (c0 ^ s1_) ^ 1u;
FA_32(c0_, c1_, c0, sc, cc2);
u32 nc0 = c1 ^ sc;
u32 h = c1 & sc, t = c2 ^ h, nc1 = t ^ cc2, nc2 = cc2 & t;
return (nbe13L<<0u)|(nbe13R<<1u)|(nba9L<<2u)|(nba9R<<3u)|(be12L<<4u)|(be12R<<5u)|(nbewL<<6u)|(nbewR<<7u)
| (ncaL0<<8u)|(ncaL1<<9u)|(ncaR0<<10u)|(ncaR1<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u)|(bok<<15u);
}

#undef SUB1_32
#undef FA_32

/* Pure u32/u64 BitWave SWAR forward & backward adjoint steps (for eq14 & eq13 ONLY) */
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                  u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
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

/* Single-target union-RAM extractor for eq14 (off=0) & eq13 (off=4096) — ZERO pointer writes! */
LOCAL_NOINLINE u32 extract_lsbeq_fiber_eq13(lsbeq_t eq, u32 out_cap, u32 d_max, u32 max_iters) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    g_ext13_reach[0].v = cur;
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
        g_ext13_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
        a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
        e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
        e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
        ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
        ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
    }
    u64 vnext = g_ext13_reach[32].v;
    g_ext13_valid[32].v = vnext;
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
        vnext = g_ext13_reach[b].v & rev;
        g_ext13_valid[b].v = vnext;
    }
    if ((g_ext13_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext13_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = (((ds0_add(w, R43_DW13) + R43_DW12 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            if (ok && cnt < out_cap) { g_r13_buf[cnt].v = w; cnt++; }
            sp--; acc <<= 1u;
            a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
            a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
            e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
            e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
            ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
            ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext13_stk_su[sp].v;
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
        g_ext13_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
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
            if (bit_u64_const(g_ext13_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext13_stk_su[sp].v = (u8)((lane << 2u) | nceq);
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

/* Exact zero-RAM full-2^32 scalar enumeration for r=12, r=11, and r=10 (unconditional 0 cap loss!) */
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


/* Zero-LOOPREAD single-depth helpers for Stage-3 R8 (W[9]) */
LOCAL_NOINLINE void s3_clear_dp(void) {
    for (u32 idx = 0u; idx < 96u; idx++) { g_s3_dp[idx].v = 0u; g_s3_valid[idx].v = 0u; }
}
LOCAL_NOINLINE void s3_dp_fwd_step(u32 b, u32 dch_u, u32 dwh, u32 s0lb, u32 s0rb) {
    u32 base = b << 3u, nbase = (b + 1u) << 3u;
    for (u32 s = 0u; s < 8u; s++) {
        if (g_s3_dp[base | s].v) {
            u32 cw = (s >> 2u) & 1u;
            u32 sr0 = dwh + cw, su0 = dch_u + (s & 3u) + s0lb - (s0rb ^ (sr0 & 1u));
            if ((su0 & 1u) == 0u) g_s3_dp[nbase | (((sr0 >> 1u) << 2u) | (((su0 >> 1u) - 2u) & 3u))].v = 1u;
            u32 sr1 = 1u + dwh + cw, su1 = dch_u + (s & 3u) + (s0lb ^ 1u) - (s0rb ^ (sr1 & 1u));
            if ((su1 & 1u) == 0u) g_s3_dp[nbase | (((sr1 >> 1u) << 2u) | (((su1 >> 1u) - 2u) & 3u))].v = 1u;
        }
    }
}
LOCAL_NOINLINE void s3_dp_bwd_step(u32 b, u32 dch_u, u32 dwh, u32 s0lb, u32 s0rb) {
    u32 base = b << 3u, nbase = (b + 1u) << 3u;
    for (u32 s = 0u; s < 8u; s++) {
        if (g_s3_dp[base | s].v) {
            u32 cw = (s >> 2u) & 1u;
            u32 sr0 = dwh + cw, su0 = dch_u + (s & 3u) + s0lb - (s0rb ^ (sr0 & 1u));
            if ((su0 & 1u) == 0u && g_s3_valid[nbase | (((sr0 >> 1u) << 2u) | (((su0 >> 1u) - 2u) & 3u))].v) g_s3_valid[base | s].v = 1u;
            u32 sr1 = 1u + dwh + cw, su1 = dch_u + (s & 3u) + (s0lb ^ 1u) - (s0rb ^ (sr1 & 1u));
            if ((su1 & 1u) == 0u && g_s3_valid[nbase | (((sr1 >> 1u) << 2u) | (((su1 >> 1u) - 2u) & 3u))].v) g_s3_valid[base | s].v = 1u;
        }
    }
}
static u32 g_s3_cR, g_s3_mR, g_s3_cL, g_s3_mL, g_s3_CER, g_s3_CEL, g_s3_dW, g_s3_K_tgt;
static u32 g_s3_tot_it, g_s3_tot_lv, g_s3_n_found, g_s3_out_cap;
LOCAL_NOINLINE void s3_scan_one_lo18(u32 lo, u32 dW_lo18) {
    u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3FFFFu, cw18 = r_sum >> 18u;
    u32 chR = g_s3_cR ^ (g_s3_mR & (g_s3_CER - r_lo18));
    u32 chL = g_s3_cL ^ (g_s3_mL & (g_s3_CEL - lo));
    u32 cr_t = chR, cl_t = chL;
    u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_chd[b].v   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
        g_s3_s0L_b[b].v = (u8)((wl7 ^ wl3) & 1u);
        g_s3_s0R_b[b].v = (u8)((wr7 ^ wr3) & 1u);
        cr_t >>= 1u; cl_t >>= 1u; wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
    }
    s3_clear_dp();
    u32 init_s = (cw18 << 2u) | 2u;
    g_s3_dp[init_s].v = 1u;
    for (u32 b = 0u; b < 11u; b++) {
        u32 chb = (u32)g_s3_chd[b].v;
        u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
        s3_dp_fwd_step(b, dch_u, (u32)g_s3_dw_hi[b].v, (u32)g_s3_s0L_b[b].v, (u32)g_s3_s0R_b[b].v);
    }
    for (u32 s = 0u; s < 8u; s++) g_s3_valid[88u | s].v = g_s3_dp[88u | s].v;
    for (u32 bk = 0u; bk < 11u; bk++) {
        u32 b = 10u - bk;
        u32 chb = (u32)g_s3_chd[b].v;
        u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
        s3_dp_bwd_step(b, dch_u, (u32)g_s3_dw_hi[b].v, (u32)g_s3_s0L_b[b].v, (u32)g_s3_s0R_b[b].v);
    }
    if (g_s3_valid[init_s].v) {
        u32 sp = 0u;
        g_s3_stk_st[0].v = (u8)init_s; g_s3_stk_u[0].v = 0u; g_s3_stk_acc[0].v = 0u;
        for (; g_s3_tot_it < P1_S3_TOT_ITERS && sp <= 11u && g_s3_tot_lv < P1_S3_TOT_LEAVES && g_s3_n_found < g_s3_out_cap; g_s3_tot_it++) {
            if (sp == 11u) {
                g_s3_tot_lv++;
                u32 base = lo | ((g_s3_stk_acc[11].v >> 21u) << 18u);
                u32 cR = g_s3_cR, mR = g_s3_mR, cL = g_s3_cL, mL = g_s3_mL;
                u32 CER = g_s3_CER, CEL = g_s3_CEL, dW = g_s3_dW, Kt = g_s3_K_tgt;
#define S3_TRY_HI3(h3) do { \
                    u32 _w = base | ((h3) << 29u), _r = _w + dW; \
                    u32 _lhs = (cR ^ (mR & (CER - _r))) - (cL ^ (mL & (CEL - _w))) + s0(_w) - s0(_r); \
                    if (_lhs == Kt && g_s3_n_found < g_s3_out_cap) g_s3_w9[g_s3_n_found++].v = _w; \
                } while (0)
                S3_TRY_HI3(0u); S3_TRY_HI3(1u); S3_TRY_HI3(2u); S3_TRY_HI3(3u);
                S3_TRY_HI3(4u); S3_TRY_HI3(5u); S3_TRY_HI3(6u); S3_TRY_HI3(7u);
#undef S3_TRY_HI3
                sp--; continue;
            }
            u32 wb = (u32)g_s3_stk_u[sp].v;
            if (wb >= 2u) { sp--; continue; }
            g_s3_stk_u[sp].v = (u8)(wb + 1u);
            u32 b = sp, s = (u32)g_s3_stk_st[sp].v;
            u32 cw = (s >> 2u) & 1u, sr = wb + (u32)g_s3_dw_hi[b].v + cw;
            u32 chb = (u32)g_s3_chd[b].v;
            u32 sum_u = 6u + (s & 3u) + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v
                      + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ (sr & 1u));
            if ((sum_u & 1u) == 0u) {
                u32 ns = ((sr >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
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
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, u32 out_cap) {
    g_s3_cR = ERa & ERb; g_s3_mR = ~ERa; g_s3_cL = ELa & ELb; g_s3_mL = ~ELa;
    g_s3_CER = CER; g_s3_CEL = CEL; g_s3_dW = dW; g_s3_K_tgt = K_tgt;
    g_s3_tot_it = 0u; g_s3_tot_lv = 0u; g_s3_n_found = 0u; g_s3_out_cap = out_cap;
    u32 dW_lo18 = dW & 0x3FFFFu, dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b].v = (u8)(dw_sh & 1u); g_s3_k_lo[b].v = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }
    for (u32 step = 0u; step < P1_S3_LO18_LIM && g_s3_tot_it < P1_S3_TOT_ITERS && g_s3_tot_lv < P1_S3_TOT_LEAVES && g_s3_n_found < out_cap; step++) {
        s3_scan_one_lo18((step + start_lo) & 0x3FFFFu, dW_lo18);
    }
    return g_s3_n_found;
}

/* Iterative zero-varshift exact F_8(W[8]) solver: finds w8 with ds0_add(w8, dW8) == R43_TGT8 (0x8154c4a0, ZERO state eq!) */
ALWAYS_INLINE u32 f8_set_word(u32 *kw, u32 *vw, u32 mask, u32 val, u32 *chg) {
    if (((*kw) & mask) & ((*vw) ^ val)) return 0u;
    u32 add = mask & (~(*kw));
    if (add) { (*kw) |= add; (*vw) |= (val & add); (*chg) = 1u; }
    return 1u;
}
ALWAYS_INLINE u32 f8_xor3(u32 *ka, u32 *va, u32 *kb, u32 *vb, u32 *kc, u32 *vc, u32 *chg) {
    if (((*va) ^ (*vb) ^ (*vc)) & ((*ka) & (*kb) & (*kc))) return 0u;
    u32 dc = (*ka) & (*kb) & (~(*kc)); if (dc) { (*kc) |= dc; (*vc) |= (((*va) ^ (*vb)) & dc); (*chg) = 1u; }
    u32 db = (*ka) & (*kc) & (~(*kb)); if (db) { (*kb) |= db; (*vb) |= (((*va) ^ (*vc)) & db); (*chg) = 1u; }
    u32 da = (*kb) & (*kc) & (~(*ka)); if (da) { (*ka) |= da; (*va) |= (((*vb) ^ (*vc)) & da); (*chg) = 1u; }
    return 1u;
}
ALWAYS_INLINE u32 f8_add_const(u32 *kx, u32 *vx, u32 *ky, u32 *vy, u32 *kdx, u32 *vdx, u32 *kc, u32 *vc, u32 d, u32 *chg) {
    if (!f8_xor3(kx, vx, ky, vy, kdx, vdx, chg)) return 0u;
    if (((*vdx) ^ (*vc) ^ d) & ((*kdx) & (*kc))) return 0u;
    u32 dc = (*kdx) & (~(*kc)); if (dc) { (*kc) |= dc; (*vc) |= (((*vdx) ^ d) & dc); (*chg) = 1u; }
    u32 ddx = (*kc) & (~(*kdx)); if (ddx) { (*kdx) |= ddx; (*vdx) |= (((*vc) ^ d) & ddx); (*chg) = 1u; }
    u32 dx0 = (*kdx) & (~(*vdx)) & 0x7FFFFFFFu, dx1 = (*kdx) & (*vdx) & 0x7FFFFFFFu;
    if (dx0 && !f8_set_word(kc, vc, dx0 << 1u, (d & dx0) << 1u, chg)) return 0u;
    if (dx1) {
        u32 kxa = (*kx) & dx1;
        if (kxa && !f8_set_word(kc, vc, kxa << 1u, ((*vx) & kxa) << 1u, chg)) return 0u;
        u32 kcp = ((*kc) >> 1u) & dx1;
        if (kcp && !f8_set_word(kx, vx, kcp, ((*vc) >> 1u) & kcp, chg)) return 0u;
    }
    u32 cd = ((*kc) >> 1u) & (((*vc) >> 1u) ^ d) & 0x7FFFFFFFu;
    if (cd) {
        if (!f8_set_word(kdx, vdx, cd, cd, chg)) return 0u;
        if (!f8_set_word(kx, vx, cd, ((*vc) >> 1u) & cd, chg)) return 0u;
    }
    u32 f0 = (((*kc) >> 1u) & (~(((*vc) >> 1u) ^ d))) & ((*kx) & ((*vx) ^ d)) & 0x7FFFFFFFu;
    if (f0 && !f8_set_word(kdx, vdx, f0, 0u, chg)) return 0u;
    return 1u;
}
ALWAYS_INLINE u32 f8_lin_s0(u32 *ks, u32 *vs, u32 *kd, u32 *vd, u32 *chg) {
    u32 k0 = rr32_7(*ks), v0 = rr32_7(*vs), k1 = rr32_18(*ks), v1 = rr32_18(*vs);
    u32 k2 = ((*ks) >> 3u) | 0xE0000000u, v2 = (*vs) >> 3u;
    if ((v0 ^ v1 ^ v2 ^ (*vd)) & (k0 & k1 & k2 & (*kd))) return 0u;
    u32 dd = k0 & k1 & k2 & (~(*kd));
    if (dd) { (*kd) |= dd; (*vd) |= ((v0 ^ v1 ^ v2) & dd); (*chg) = 1u; }
    u32 d0 = k1 & k2 & (*kd) & (~k0);
    if (d0) { u32 val = (v1 ^ v2 ^ (*vd)) & d0; if (!f8_set_word(ks, vs, rl32_7(d0), rl32_7(val), chg)) return 0u; }
    u32 d1 = k0 & k2 & (*kd) & (~k1);
    if (d1) { u32 val = (v0 ^ v2 ^ (*vd)) & d1; if (!f8_set_word(ks, vs, rl32_18(d1), rl32_18(val), chg)) return 0u; }
    u32 d2 = k0 & k1 & (*kd) & (~k2);
    if (d2) { u32 val = (v0 ^ v1 ^ (*vd)) & d2; if (!f8_set_word(ks, vs, d2 << 3u, val << 3u, chg)) return 0u; }
    return 1u;
}


/* Zero-LOOPREAD single-column GF(2) pivot helper for find_f8_r43 */
LOCAL_NOINLINE u32 gf2_pivot_col(u32 cmask, u32 pr, u32 nr) {
    u32 piv = 64u;
    for (u32 r = pr; r < nr; r++) {
        if ((g_gf2_a[r].v & cmask) != 0u && piv == 64u) piv = r;
    }
    if (piv >= nr) return pr;
    u32 ta = g_gf2_a[pr].v; g_gf2_a[pr].v = g_gf2_a[piv].v; g_gf2_a[piv].v = ta;
    u8  tb = g_gf2_b[pr].v; g_gf2_b[pr].v = g_gf2_b[piv].v; g_gf2_b[piv].v = tb;
    u32 pa = g_gf2_a[pr].v; u8 pb = g_gf2_b[pr].v;
    for (u32 r = 0u; r < nr; r++) {
        if (r != pr && (g_gf2_a[r].v & cmask) != 0u) {
            g_gf2_a[r].v ^= pa;
            g_gf2_b[r].v ^= pb;
        }
    }
    g_gf2_pcol[pr].v = cmask;
    return pr + 1u;
}

LOCAL_NOINLINE root1_t find_f8_r43(u32 dW8) {
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (dW8 == 0u) return res;
    g_f8_sk0[0].v = 0u; g_f8_sk1[0].v = 0u; g_f8_sk2[0].v = 0u; g_f8_sk3[0].v = 1u;
    g_f8_sk4[0].v = 0u; g_f8_sk5[0].v = 0u; g_f8_sk6[0].v = 0u; g_f8_sk7[0].v = 1u;
    g_f8_sv0[0].v = 0u; g_f8_sv1[0].v = 0u; g_f8_sv2[0].v = 0u; g_f8_sv3[0].v = 0u;
    g_f8_sv4[0].v = 0u; g_f8_sv5[0].v = 0u; g_f8_sv6[0].v = 0u; g_f8_sv7[0].v = 0u;
    u32 top = 1u, nodes = 0u, gf2_cnt = 0u;
    while (top > 0u && nodes < P1_F8_MAX_NODES && gf2_cnt < P1_F8_MAX_GF2) {
        top--;
        u32 k0 = g_f8_sk0[top].v, k1 = g_f8_sk1[top].v, k2 = g_f8_sk2[top].v, k3 = g_f8_sk3[top].v;
        u32 k4 = g_f8_sk4[top].v, k5 = g_f8_sk5[top].v, k6 = g_f8_sk6[top].v, k7 = g_f8_sk7[top].v;
        u32 v0 = g_f8_sv0[top].v, v1 = g_f8_sv1[top].v, v2 = g_f8_sv2[top].v, v3 = g_f8_sv3[top].v;
        u32 v4 = g_f8_sv4[top].v, v5 = g_f8_sv5[top].v, v6 = g_f8_sv6[top].v, v7 = g_f8_sv7[top].v;
        u32 okp = 1u, chg = 1u;
        for (u32 pit = 0u; pit < P1_F8_PROP_MAX && chg && okp; pit++) {
            chg = 0u;
            if (!f8_add_const(&k0, &v0, &k1, &v1, &k2, &v2, &k3, &v3, dW8, &chg)) okp = 0u;
            else if (!f8_add_const(&k4, &v4, &k5, &v5, &k6, &v6, &k7, &v7, R43_TGT8, &chg)) okp = 0u;
            else if (!f8_lin_s0(&k0, &v0, &k4, &v4, &chg)) okp = 0u;
            else if (!f8_lin_s0(&k1, &v1, &k5, &v5, &chg)) okp = 0u;
            else if (!f8_lin_s0(&k2, &v2, &k6, &v6, &chg)) okp = 0u;
        }
        if (!okp) continue;
        u32 unk_c = (~k3) & 0xFFFFFFFEu, unk_u = (~k7) & 0xFFFFFFFEu;
        if (unk_c != 0u || unk_u != 0u) {
            nodes++;
            if (top + 2u <= 64u) {
                u32 lb = (unk_c != 0u) ? (unk_c & (0u - unk_c)) : (unk_u & (0u - unk_u));
                u32 k3_1 = (unk_c != 0u) ? (k3 | lb) : k3, v3_1 = (unk_c != 0u) ? (v3 | lb) : v3;
                u32 k7_1 = (unk_c != 0u) ? k7 : (k7 | lb), v7_1 = (unk_c != 0u) ? v7 : (v7 | lb);
                g_f8_sk0[top].v = k0; g_f8_sk1[top].v = k1; g_f8_sk2[top].v = k2; g_f8_sk3[top].v = k3_1;
                g_f8_sk4[top].v = k4; g_f8_sk5[top].v = k5; g_f8_sk6[top].v = k6; g_f8_sk7[top].v = k7_1;
                g_f8_sv0[top].v = v0; g_f8_sv1[top].v = v1; g_f8_sv2[top].v = v2; g_f8_sv3[top].v = v3_1;
                g_f8_sv4[top].v = v4; g_f8_sv5[top].v = v5; g_f8_sv6[top].v = v6; g_f8_sv7[top].v = v7_1;
                top++;
                u32 k3_0 = (unk_c != 0u) ? (k3 | lb) : k3, v3_0 = (unk_c != 0u) ? (v3 & (~lb)) : v3;
                u32 k7_0 = (unk_c != 0u) ? k7 : (k7 | lb), v7_0 = (unk_c != 0u) ? v7 : (v7 & (~lb));
                g_f8_sk0[top].v = k0; g_f8_sk1[top].v = k1; g_f8_sk2[top].v = k2; g_f8_sk3[top].v = k3_0;
                g_f8_sk4[top].v = k4; g_f8_sk5[top].v = k5; g_f8_sk6[top].v = k6; g_f8_sk7[top].v = k7_0;
                g_f8_sv0[top].v = v0; g_f8_sv1[top].v = v1; g_f8_sv2[top].v = v2; g_f8_sv3[top].v = v3_0;
                g_f8_sv4[top].v = v4; g_f8_sv5[top].v = v5; g_f8_sv6[top].v = v6; g_f8_sv7[top].v = v7_0;
                top++;
            }
            continue;
        }
        gf2_cnt++;
        u32 nr = 0u, rmask = 1u;
        for (u32 b = 0u; b < 32u; b++) {
            if ((k0 & rmask) != 0u && nr < 64u) {
                g_gf2_a[nr].v = rmask; g_gf2_b[nr].v = (u8)(((v0 & rmask) != 0u) ? 1u : 0u); nr++;
            }
            u32 s0row = rl32_7(rmask) ^ rl32_18(rmask) ^ (rmask << 3u);
            if ((k4 & rmask) != 0u && nr < 64u) {
                g_gf2_a[nr].v = s0row; g_gf2_b[nr].v = (u8)(((v4 & rmask) != 0u) ? 1u : 0u); nr++;
            }
            rmask <<= 1u;
        }
        u32 pr = 0u, cmask = 1u;
        for (u32 col = 0u; col < 32u; col++) {
            pr = gf2_pivot_col(cmask, pr, nr);
            cmask <<= 1u;
        }
        u32 cons = 1u;
        for (u32 r = pr; r < nr; r++) { if (g_gf2_b[r].v != 0u) cons = 0u; }
        if (cons) {
            u32 w8 = 0u;
            for (u32 r = 0u; r < pr; r++) { if (g_gf2_b[r].v != 0u) w8 |= g_gf2_pcol[r].v; }
            if (ds0_add(w8, dW8) == R43_TGT8) { res.ok = 1u; res.w = w8; return res; }
        }
    }
    if (top > 0u) res.cap_hit = 1u;
    return res;
}

/* Exact R=43 v2 Phase-1 core verifier (25b-CG + 2q-SG + dW[7]=0xffff7ce0, saves g_p1_L18_0..7!) */
LOCAL_NOINLINE u32 verify_phase1_core_r43(const u32 S8L[8], const u32 WL[16], const u32 WR[16], u32 w16_core, u32 w17_core) {
    u32 L[8], R[8];
    L[0]=S8L[0]; L[1]=S8L[1]; L[2]=S8L[2]; L[3]=S8L[3]; L[4]=S8L[4]; L[5]=S8L[5]; L[6]=S8L[6]; L[7]=S8L[7];
    R[0]=S8L[0]+R43_DW7; R[1]=S8L[1]; R[2]=S8L[2]; R[3]=S8L[3]; R[4]=S8L[4]+R43_DW7; R[5]=S8L[5]; R[6]=S8L[6]; R[7]=S8L[7];
#define V43_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V43_STEP(SHA256_K_8,  WL[8],  WR[8]);  V43_STEP(SHA256_K_9,  WL[9],  WR[9]);
    V43_STEP(SHA256_K_10, WL[10], WR[10]); V43_STEP(SHA256_K_11, WL[11], WR[11]);
    V43_STEP(SHA256_K_12, WL[12], WR[12]); V43_STEP(SHA256_K_13, WL[13], WR[13]);
    V43_STEP(SHA256_K_14, WL[14], WR[14]); V43_STEP(SHA256_K_15, WL[15], WR[15]);
    V43_STEP(SHA256_K_16, w16_core,    w16_core    + R43_DW16);
    V43_STEP(SHA256_K_17, w17_core,    w17_core    + R43_DW17);
    g_p1_L18_0 = L[0]; g_p1_L18_1 = L[1]; g_p1_L18_2 = L[2]; g_p1_L18_3 = L[3];
    g_p1_L18_4 = L[4]; g_p1_L18_5 = L[5]; g_p1_L18_6 = L[6]; g_p1_L18_7 = L[7];
    V43_STEP(SHA256_K_18, R43_W18_L,   R43_W18_L   + R43_DW18);
    V43_STEP(SHA256_K_19, R43_W19_REF, R43_W19_REF + B31_DK);
#undef V43_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4_2Q) ^ CORE_VE4_2Q);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - R43_W19_REF) ^ RING_CA) | ((L[4] - R43_W19_REF) ^ RING_CE);
    bad |= ((L[1] & CG25_MASK_U0) ^ CG25_VAL_U0) | ((L[5] & CG25_MASK_U2) ^ CG25_VAL_U2);
    bad |= ((R[7] & CG25_MASK_U4) ^ CG25_MASK_U4);
    if (bad != 0u) return 0u;

    u32 w4 = 0x44444444u;
    u32 w3 = R43_W19_REF - s1(w17_core) - WL[12] - s0(w4);
    u32 w2 = R43_W18_L   - s1(w16_core) - WL[11] - s0(w3);
    u32 w1 = w17_core    - s1(WL[15])   - WL[10] - s0(w2);
    u32 w0 = w16_core    - s1(WL[14])   - WL[9]  - s0(w1);
    u32 ML[30], MR[30];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3; ML[4]=w4; MR[4]=w4;
    ML[5]=0x55555555u; MR[5]=0x55555555u; ML[6]=0x66666666u; MR[6]=0x66666666u;
    ML[7]=R43_W7_WIT;  MR[7]=R43_W7_WIT + R43_DW7;
    ML[8]=WL[8];   MR[8]=WR[8];   ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10];
    ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
    ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
    ML[16] = s1(ML[14]) + ML[9]  + s0(ML[1])  + ML[0];  MR[16] = s1(MR[14]) + MR[9]  + s0(MR[1])  + MR[0];
    ML[17] = s1(ML[15]) + ML[10] + s0(ML[2])  + ML[1];  MR[17] = s1(MR[15]) + MR[10] + s0(MR[2])  + MR[1];
    ML[18] = s1(ML[16]) + ML[11] + s0(ML[3])  + ML[2];  MR[18] = s1(MR[16]) + MR[11] + s0(MR[3])  + MR[2];
    ML[19] = s1(ML[17]) + ML[12] + s0(ML[4])  + ML[3];  MR[19] = s1(MR[17]) + MR[12] + s0(MR[4])  + MR[3];
    ML[20] = s1(ML[18]) + ML[13] + s0(ML[5])  + ML[4];  MR[20] = s1(MR[18]) + MR[13] + s0(MR[5])  + MR[4];
    ML[21] = s1(ML[19]) + ML[14] + s0(ML[6])  + ML[5];  MR[21] = s1(MR[19]) + MR[14] + s0(MR[6])  + MR[5];
    ML[22] = s1(ML[20]) + ML[15] + s0(ML[7])  + ML[6];  MR[22] = s1(MR[20]) + MR[15] + s0(MR[7])  + MR[6];
    ML[23] = s1(ML[21]) + ML[16] + s0(ML[8])  + ML[7];  MR[23] = s1(MR[21]) + MR[16] + s0(MR[8])  + MR[7];
    ML[24] = s1(ML[22]) + ML[17] + s0(ML[9])  + ML[8];  MR[24] = s1(MR[22]) + MR[17] + s0(MR[9])  + MR[8];
    ML[25] = s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9];  MR[25] = s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
    ML[26] = s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10]; MR[26] = s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
    ML[27] = s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11]; MR[27] = s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
    ML[28] = s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12]; MR[28] = s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
    ML[29] = s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13]; MR[29] = s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
    u32 sbad = 0u;
    sbad |= ((MR[16] - ML[16]) ^ R43_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R43_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ R43_DW18) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) | (MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23])) & P1_FIBER_MASK;
    sbad |= ((MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26]) | (MR[27] - ML[27])) & P1_FIBER_MASK;
    sbad |= ((MR[28] - ML[28]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= (MR[29] - ML[29])              & P1_FIBER_MASK;
    u32 y15 = ds0_add(WL[15], R43_DW15) + R43_DW14;
    u32 f15_ok = ((((y15 + IMG_DS1_4) & P1_FIBER_MASK) == 0u) ||
                  (((y15 + IMG_DS1_5) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f15_ok) sbad |= 1u;
    sbad |= (ds0_add(w16_core, R43_DW16) + R43_DW15) & P1_FIBER_MASK;
    sbad |= (ds0_add(w17_core, R43_DW17) + R43_DW16) & P1_FIBER_MASK;
    sbad |= (ds1_add(w17_core, R43_DW17) + R43_DW12 - B31_DK) & P1_FIBER_MASK;
    sbad |= (ds0_add(R43_W18_L, R43_DW18) + R43_DW17) & P1_FIBER_MASK;
    sbad |= (ds0_add(R43_W19_REF, B31_DK) + R43_DW18) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}


/* Zero-LOOPREAD single-depth Phase-1 core insertion + dedup (M_max=12 in ab=4 SoA bank!) */
typedef struct {
    u32 n13, w14, AL7, AL6, AL8, AR8, EL12, ER12, EL11, ER11, EL10, ER10;
    u32 T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R, CE9_L, CE9_R;
    u32 dW11, dW10, dW9, y12, y11, y10;
} r13_scan_ctx_t;
static r13_scan_ctx_t g_r13_ctx;

typedef struct {
    u32 nw9, AL7, AL6, AL5, A4, EL7, E6, T1_8_L, CE5_L;
    u32 w10, w11, w12, w13, w14, dW11, dW10, dW9;
} f8_scan_ctx_t;
static f8_scan_ctx_t g_f8_ctx;

LOCAL_NOINLINE u32 phase1_insert_distinct_core(const u32 S8L[8], const u32 WL[16], const u32 WR[16], u32 w16_c, u32 w17_c) {
    if (g_ncores >= R43_MAX_CORES) return 0u;
    u32 t1_7 = S8L[0] - S0(S8L[1]) - MAJ(S8L[1], S8L[2], S8L[3]); u32 a3 = S8L[4] - t1_7;
    u32 t1_6 = S8L[1] - S0(S8L[2]) - MAJ(S8L[2], S8L[3], a3);     u32 a2 = S8L[5] - t1_6;
    u32 t1_5 = S8L[2] - S0(S8L[3]) - MAJ(S8L[3], a3,     a2);     u32 a1 = S8L[6] - t1_5;
    u32 t1_4 = S8L[3] - S0(a3)     - MAJ(a3,     a2,     a1);     u32 a0 = S8L[7] - t1_4;
    u32 t1_3 = a3     - S0(a2)     - MAJ(a2,     a1,     a0);
    u32 c7   = t1_7 - S1(S8L[5]) - CH(S8L[5], S8L[6], S8L[7]) - SHA256_K_7 - t1_3;
    u64 key  = ((u64)c7 << 32u) | (u64)(WL[8] ^ w16_c);
    for (u32 ci = 0u; ci < g_ncores; ci++) {
        if (g_c_KEY[ci].v == key) return 0u;
    }
    u32 slot = g_ncores;
    g_c_S8_0[slot].v  = S8L[0]; g_c_S8_1[slot].v  = S8L[1]; g_c_S8_2[slot].v  = S8L[2]; g_c_S8_3[slot].v  = S8L[3];
    g_c_S8_4[slot].v  = S8L[4]; g_c_S8_5[slot].v  = S8L[5]; g_c_S8_6[slot].v  = S8L[6]; g_c_S8_7[slot].v  = S8L[7];
    g_c_WL_8[slot].v  = WL[8];  g_c_WL_9[slot].v  = WL[9];  g_c_WL_10[slot].v = WL[10]; g_c_WL_11[slot].v = WL[11];
    g_c_WL_12[slot].v = WL[12]; g_c_WL_13[slot].v = WL[13]; g_c_WL_14[slot].v = WL[14]; g_c_WL_15[slot].v = WL[15];
    g_c_W16[slot].v   = w16_c;  g_c_W17[slot].v   = w17_c;
    g_c_WR_8[slot].v  = WR[8];  g_c_WR_9[slot].v  = WR[9];  g_c_WR_10[slot].v = WR[10]; g_c_WR_11[slot].v = WR[11];
    g_c_C7[slot].v    = c7;
    g_c_C7B[slot].v   = c7 - SHA256_IV_0;
    g_c_A0[slot].v    = a0;
    g_c_A1MS0[slot].v = a1 - S0(a0);
    g_c_W16B[slot].v  = s1(WL[14]) + WL[9] - w16_c;
    g_c_L18_0[slot].v = g_p1_L18_0; g_c_L18_1[slot].v = g_p1_L18_1; g_c_L18_2[slot].v = g_p1_L18_2; g_c_L18_3[slot].v = g_p1_L18_3;
    g_c_L18_4[slot].v = g_p1_L18_4; g_c_L18_5[slot].v = g_p1_L18_5; g_c_L18_6[slot].v = g_p1_L18_6; g_c_L18_7[slot].v = g_p1_L18_7;
    g_c_KEY[slot].v   = key;
    g_ncores = slot + 1u;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_scan_f8_roots(void) {
    f15_surv_t sv = g_surv_f15;
    f8_scan_ctx_t f = g_f8_ctx;
    for (u32 j9 = 0u; j9 < f.nw9 && g_win_n_f8 < P1_CAP_F8; j9++) {
        u32 w9 = g_s3_w9[j9].v, w9_R = w9 + f.dW9, dW8 = 0u - R43_DW17 - ds0_add(w9, f.dW9);
        u32 E5 = f.CE5_L - w9;
        g_win_n_f8++;
        root1_t r8 = find_f8_r43(dW8);
        if (!r8.ok) continue;
        u32 w8 = r8.w, w8_R = w8 + dW8;
        u32 E4 = f.T1_8_L - S1(f.EL7) - CH(f.EL7, f.E6, E5) - SHA256_K_8 - w8;
        u32 S8L[8] = {f.AL7, f.AL6, f.AL5, f.A4, f.EL7, f.E6, E5, E4};
        u32 WL[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, R43_W7_WIT, w8, w9, f.w10, f.w11, f.w12, f.w13, f.w14, sv.w15};
        u32 WR[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, R43_W7_WIT + R43_DW7, w8_R, w9_R, f.w10 + f.dW10,
                      f.w11 + f.dW11, f.w12 + R43_DW12, f.w13 + R43_DW13, f.w14 + R43_DW14, sv.w15 + R43_DW15};
        if (!verify_phase1_core_r43(S8L, WL, WR, sv.w16, sv.w17)) continue;
        if (phase1_insert_distinct_core(S8L, WL, WR, sv.w16, sv.w17)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_scan_r13_roots(void) {
    f15_surv_t sv = g_surv_f15;
    r13_scan_ctx_t c = g_r13_ctx;
    for (u32 i13 = 0u; i13 < c.n13 && g_win_n_r12 < P1_CAP_R12 && g_win_n_s3 < P1_CAP_S3; i13++) {
        u32 w13 = g_r13_buf[i13].v;
        u32 EL9 = c.CE9_L - w13, ER9 = c.CE9_R - (w13 + R43_DW13);
        u32 AL5 = EL9 - c.T1_9_L, AR5 = ER9 - c.T1_9_R;
        if (AL5 != AR5) continue;
        u32 T1_8_L = c.AL8 - S0(c.AL7) - MAJ(c.AL7, c.AL6, AL5);
        u32 T1_8_R = c.AR8 - S0(c.AL7) - MAJ(c.AL7, c.AL6, AL5);
        u32 CE8_L  = sv.T1_12_L - S1(c.EL11) - CH(c.EL11, c.EL10, EL9) - SHA256_K_12;
        u32 CE8_R  = sv.T1_12_R - S1(c.ER11) - CH(c.ER11, c.ER10, ER9) - SHA256_K_12;
        if ((CE8_R - CE8_L - R43_DW12) != (T1_8_R - T1_8_L)) continue;
        g_win_n_r12++;

        u32 rhs12 = (c.T1_11_R - c.T1_11_L) - (S1(c.ER10) - S1(c.EL10)) - c.dW11 - R43_DW7;
        root1_t r12 = find_rch_exact(c.ER10, ER9, c.EL10, EL9, CE8_R - R43_DW12, CE8_L, rhs12, R43_DW12, c.y12);
        if (!r12.ok) continue;
        u32 w12 = r12.w;
        u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + R43_DW12);
        u32 A4  = EL8 - T1_8_L;
        u32 CE7_L = c.T1_11_L - S1(c.EL10) - CH(c.EL10, EL9, EL8) - SHA256_K_11;
        u32 CE7_R = c.T1_11_R - S1(c.ER10) - CH(c.ER10, ER9, ER8) - SHA256_K_11;
        if ((CE7_R - CE7_L - c.dW11) != R43_DW7) continue;
        if (g_win_n_r11 >= P1_CAP_R11) continue;
        g_win_n_r11++;

        u32 rhs11 = (c.T1_10_R - c.T1_10_L) - (S1(ER9) - S1(EL9)) - c.dW10;
        root1_t r11 = find_rch_exact(ER9, ER8, EL9, EL8, CE7_R - c.dW11, CE7_L, rhs11, c.dW11, c.y11);
        if (!r11.ok) continue;
        u32 w11 = r11.w;
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + c.dW11);
        if ((ER7 - EL7) != R43_DW7) continue;
        u32 CE6_L = c.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K_10;
        u32 CE6_R = c.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K_10;
        if ((CE6_R - CE6_L) != c.dW10) continue;
        if (g_win_n_r10 >= P1_CAP_R10) continue;
        g_win_n_r10++;

        u32 rhs10 = (c.T1_9_R - c.T1_9_L) - (S1(ER8) - S1(EL8)) - c.dW9;
        root1_t r10 = find_rch_exact(ER8, ER7, EL8, EL7, CE6_R - c.dW10, CE6_L, rhs10, c.dW10, c.y10);
        if (!r10.ok) continue;
        u32 w10 = r10.w;
        u32 E6  = CE6_L - w10;
        u32 CE5_L = c.T1_9_L - S1(EL8) - CH(EL8, EL7, E6) - SHA256_K_9;
        u32 CE5_R = c.T1_9_R - S1(ER8) - CH(ER8, ER7, E6) - SHA256_K_9;
        if ((CE5_R - CE5_L) != c.dW9) continue;
        g_win_n_s3++;

        u256_t _t4r = sha256_ctr_rng_256();
        u32 K8 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) + R43_DW17;
        u32 nw9 = scan_ch_s0_all(ER7, E6, EL7, E6, CE5_R, CE5_L, c.dW9, K8, (u32)(_t4r.w0), P1_S3_ROOT_CAP);
        g_f8_ctx.nw9 = nw9; g_f8_ctx.AL7 = c.AL7; g_f8_ctx.AL6 = c.AL6; g_f8_ctx.AL5 = AL5; g_f8_ctx.A4 = A4;
        g_f8_ctx.EL7 = EL7; g_f8_ctx.E6 = E6; g_f8_ctx.T1_8_L = T1_8_L; g_f8_ctx.CE5_L = CE5_L;
        g_f8_ctx.w10 = w10; g_f8_ctx.w11 = w11; g_f8_ctx.w12 = w12; g_f8_ctx.w13 = w13; g_f8_ctx.w14 = c.w14;
        g_f8_ctx.dW11 = c.dW11; g_f8_ctx.dW10 = c.dW10; g_f8_ctx.dW9 = c.dW9;
        if (phase1_scan_f8_roots()) return 1u;
    }
    return 0u;
}

typedef struct {
    u32 AL8, AR8, AL7, AR7, EL12, ER12, EL11, ER11;
    u32 T1_11_L, T1_11_R, T1_10_L, T1_10_R, CE10_L, CE10_R;
    u32 dW11, dW10, y12, y11;
} eq14_ctx_t;
static eq14_ctx_t g_eq14_ctx;
static u64 g_p1_n_f15 = 0ULL, g_win_eq14_iters = 0ULL;

LOCAL_NOINLINE u32 phase1_process_w14(u32 w14) {
    f15_surv_t sv = g_surv_f15;
    eq14_ctx_t q  = g_eq14_ctx;
    u32 dW9 = R43_DW16 - ds1_add(w14, R43_DW14);
    u32 y10 = 0u - R43_DW18 - dW9;
    u32 EL10 = q.CE10_L - w14, ER10 = q.CE10_R - (w14 + R43_DW14);
    u32 AL6  = EL10 - q.T1_10_L, AR6 = ER10 - q.T1_10_R;
    if (AL6 != AR6) return 0u;
    u32 T1_9_L = sv.AL9 - S0(q.AL8) - MAJ(q.AL8, q.AL7, AL6);
    u32 T1_9_R = sv.AR9 - S0(q.AR8) - MAJ(q.AR8, q.AR7, AR6);
    u32 CE9_L  = sv.T1_13_L - S1(q.EL12) - CH(q.EL12, q.EL11, EL10) - SHA256_K_13;
    u32 CE9_R  = sv.T1_13_R - S1(q.ER12) - CH(q.ER12, q.ER11, ER10) - SHA256_K_13;
    u32 rhs13  = ((q.AR8 - q.AL8) - (S0(q.AR7) - S0(q.AL7))) - ((sv.T1_12_R - sv.T1_12_L) - (S1(q.ER11) - S1(q.EL11)) - R43_DW12);
    lsbeq_t eq13 = {q.AR7, AR6, q.AL7, AL6, q.ER11, ER10, q.EL11, EL10, CE9_R - T1_9_R - R43_DW13, CE9_L - T1_9_L, CE9_R - R43_DW13, CE9_L, rhs13};
    if (!bitwave_lsb_exists_full(eq13)) return 0u;
    g_win_n_eq13++;
    u32 n13 = extract_lsbeq_fiber_eq13(eq13, P1_OUT_CAP_R13, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    g_r13_ctx.n13 = n13; g_r13_ctx.w14 = w14; g_r13_ctx.AL7 = q.AL7; g_r13_ctx.AL6 = AL6;
    g_r13_ctx.AL8 = q.AL8; g_r13_ctx.AR8 = q.AR8; g_r13_ctx.EL12 = q.EL12; g_r13_ctx.ER12 = q.ER12;
    g_r13_ctx.EL11 = q.EL11; g_r13_ctx.ER11 = q.ER11; g_r13_ctx.EL10 = EL10; g_r13_ctx.ER10 = ER10;
    g_r13_ctx.T1_11_L = q.T1_11_L; g_r13_ctx.T1_11_R = q.T1_11_R; g_r13_ctx.T1_10_L = q.T1_10_L; g_r13_ctx.T1_10_R = q.T1_10_R;
    g_r13_ctx.T1_9_L = T1_9_L; g_r13_ctx.T1_9_R = T1_9_R; g_r13_ctx.CE9_L = CE9_L; g_r13_ctx.CE9_R = CE9_R;
    g_r13_ctx.dW11 = q.dW11; g_r13_ctx.dW10 = q.dW10; g_r13_ctx.dW9 = dW9;
    g_r13_ctx.y12 = q.y12; g_r13_ctx.y11 = q.y11; g_r13_ctx.y10 = y10;
    return phase1_scan_r13_roots();
}

LOCAL_NOINLINE u32 extract_lsbeq_fiber_eq14(lsbeq_t eq, u32 d_max, u32 max_iters) {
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

    u32 sp = 0u, acc = 0u, vis = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && g_win_eq14_iters < P1_WIN_CAP_EQ14_ITERS && sp <= 32u; iter++) {
        g_win_eq14_iters++;
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            if ((((ds0_add(w, R43_DW14) + R43_DW13) & P1_FIBER_MASK) == 0u)
                && g_win_n_f14_roots < P1_WIN_CAP_F14_ROOTS && g_win_n_eq13 < P1_CAP_EQ13 && g_win_n_s3 < P1_CAP_S3) {
                g_win_n_f14_roots++;
                if (phase1_process_w14(w)) return 1u;
            }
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
    return 0u;
}


LOCAL_NOINLINE u32 phase1_close_f15_survivor(void) {
    f15_surv_t sv = g_surv_f15;
    u32 EL12 = sv.EL12_b - sv.w16, ER12 = sv.ER12_b - sv.w16;
    u32 AL8  = EL12 - sv.T1_12_L,  AR8  = ER12 - sv.T1_12_R;
    u32 T1_11_L = sv.T1_11_Lb - MAJ(sv.AL10, sv.AL9, AL8);
    u32 T1_11_R = sv.T1_11_Rb - MAJ(sv.AR10, sv.AR9, AR8);
    u32 CE11_L  = sv.CE11_Lb  - CH(sv.EL14, sv.EL13, EL12);
    u32 CE11_R  = sv.CE11_Rb  - CH(sv.ER14, sv.ER13, ER12);

    u32 EL11 = CE11_L - sv.w15, ER11 = CE11_R - (sv.w15 + R43_DW15);
    u32 AL7  = EL11 - T1_11_L,  AR7  = ER11 - T1_11_R;
    u32 T1_10_L = sv.AL10 - S0(sv.AL9) - MAJ(sv.AL9, AL8, AL7);
    u32 T1_10_R = sv.AR10 - S0(sv.AR9) - MAJ(sv.AR9, AR8, AR7);
    u32 CE10_L  = sv.T1_14_L - S1(sv.EL13) - CH(sv.EL13, EL12, EL11) - SHA256_K_14;
    u32 CE10_R  = sv.T1_14_R - S1(sv.ER13) - CH(sv.ER13, ER12, ER11) - SHA256_K_14;

    u32 rhs14 = ((sv.AR9 - sv.AL9) - (S0(AR8) - S0(AL8))) - ((sv.T1_13_R - sv.T1_13_L) - (S1(ER12) - S1(EL12)) - R43_DW13);
    lsbeq_t eq14 = {AR8, AR7, AL8, AL7, ER12, ER11, EL12, EL11, CE10_R - T1_10_R - R43_DW14, CE10_L - T1_10_L, CE10_R - R43_DW14, CE10_L, rhs14};
    if (!bitwave_lsb_exists_full(eq14)) return 0u;
    u32 dW11 = R43_DW18 - ds1_add(sv.w16, R43_DW16);
    u32 dW10 = R43_DW17 - ds1_add(sv.w15, R43_DW15);
    g_eq14_ctx.AL8 = AL8; g_eq14_ctx.AR8 = AR8; g_eq14_ctx.AL7 = AL7; g_eq14_ctx.AR7 = AR7;
    g_eq14_ctx.EL12 = EL12; g_eq14_ctx.ER12 = ER12; g_eq14_ctx.EL11 = EL11; g_eq14_ctx.ER11 = ER11;
    g_eq14_ctx.T1_11_L = T1_11_L; g_eq14_ctx.T1_11_R = T1_11_R; g_eq14_ctx.T1_10_L = T1_10_L; g_eq14_ctx.T1_10_R = T1_10_R;
    g_eq14_ctx.CE10_L = CE10_L; g_eq14_ctx.CE10_R = CE10_R;
    g_eq14_ctx.dW11 = dW11; g_eq14_ctx.dW10 = dW10; g_eq14_ctx.y12 = 0u - dW11; g_eq14_ctx.y11 = B31_DK - dW10;
    return extract_lsbeq_fiber_eq14(eq14, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
}

/* Scalar working state for acyclic BitSlice-Unified v4 Stage-0 DFS (zero arrays, zero .rodata!) */
static r43v5_outer_t g_p1_o;
static u32 g_p1_AL11, g_p1_AR11, g_p1_T1_15_L, g_p1_T1_15_R, g_p1_T1_14_L, g_p1_T1_14_R;
static u32 g_win_got_core;
static u32 g_p1_q_lo, g_p1_p16_lo, g_p1_p17_lo, g_p1_ex1_lo;
static u32 g_p1_q_hi, g_p1_p16_hi, g_p1_p17_hi, g_p1_ex1_hi, g_p1_batch_eq16;

LOCAL_NOINLINE void inc_p1_q_hi(void)   { g_p1_q_hi   = bool_inc16(g_p1_q_hi); }
LOCAL_NOINLINE void inc_p1_p16_hi(void) { g_p1_p16_hi = bool_inc25(g_p1_p16_hi); }
LOCAL_NOINLINE void inc_p1_p17_hi(void) { g_p1_p17_hi = bool_inc26(g_p1_p17_hi); }
LOCAL_NOINLINE void inc_p1_ex1_hi(void) { g_p1_ex1_hi = bool_inc27(g_p1_ex1_hi); }

LOCAL_NOINLINE void eq16_leaf_r43v5c(u32 cw16, u32 cw17) {
    if (g_win_got_core != 0u) return;
    g_p1_batch_eq16++;
    u32 AL11 = g_p1_AL11, AR11 = g_p1_AR11;
    u32 T1_15_L = g_p1_T1_15_L, T1_15_R = g_p1_T1_15_R;
    u32 T1_14_L = g_p1_T1_14_L, T1_14_R = g_p1_T1_14_R;
    u32 T1_13_L = g_p1_o.cEL13 - g_p1_o.cAL9, T1_13_R = g_p1_o.cER13 - g_p1_o.cAR9;
    u32 T1_11_Lb = AL11 - S0(g_p1_o.AL10), T1_11_Rb = AR11 - S0(g_p1_o.AR10);
    u32 CE11_Lb  = T1_15_L - S1(g_p1_o.EL14) - SHA256_K_15;
    u32 CE11_Rb  = T1_15_R - S1(g_p1_o.ER14) - SHA256_K_15;

    u32 h_EL13 = g_p1_o.cEL13 - cw17, h_ER13 = g_p1_o.cER13 - cw17;
    u32 h_AL9  = g_p1_o.cAL9  - cw17, h_AR9  = g_p1_o.cAR9  - cw17;
    u32 h_EL12_b = g_p1_o.EL12_cL - (g_p1_o.ne15L & h_EL13), h_ER12_b = g_p1_o.EL12_cR - (g_p1_o.ne15R & h_ER13);
    u32 T1_12_cL = 0u - g_p1_o.bA8L, T1_12_cR = 0u - g_p1_o.bA8R;
    u32 h_T1_12_L = T1_12_cL - (g_p1_o.a1110xL & h_AL9), h_T1_12_R = T1_12_cR - (g_p1_o.a1110xR & h_AR9);
    u32 EL12 = h_EL12_b - cw16, ER12 = h_ER12_b - cw16;
    u32 AL8  = EL12 - h_T1_12_L, AR8 = ER12 - h_T1_12_R;
    u32 T1_11_L = T1_11_Lb - MAJ(g_p1_o.AL10, h_AL9, AL8), T1_11_R = T1_11_Rb - MAJ(g_p1_o.AR10, h_AR9, AR8);
    u32 CE11_L  = CE11_Lb  - CH(g_p1_o.EL14, h_EL13, EL12), CE11_R  = CE11_Rb  - CH(g_p1_o.ER14, h_ER13, ER12);
    u32 rhs15   = ((g_p1_o.AR10 - g_p1_o.AL10) - (S0(h_AR9) - S0(h_AL9)))
                - ((T1_14_R - T1_14_L) - (S1(h_ER13) - S1(h_EL13)) - R43_DW14);
    u32 ca1 = CE11_R - T1_11_R - R43_DW15, ca2 = CE11_L - T1_11_L;
    u32 ce1 = CE11_R - R43_DW15,           ce2 = CE11_L;
    u32 mar_b = h_AR9 & AR8, mar_x = h_AR9 ^ AR8;
    u32 mal_b = h_AL9 & AL8, mal_x = h_AL9 ^ AL8;
    u32 cer_b = h_ER13 & ER12, cer_e = ~h_ER13;
    u32 cel_b = h_EL13 & EL12, cel_e = ~h_EL13;

    u32 w15 = 0x8f387479u;
    u32 hit15 = 0u, win_w15 = 0u;
#define CHK_F15_STEP(gx) do { \
    w15 ^= (gx); \
    u32 mR = mar_b ^ (mar_x & (ca1 - w15)); \
    u32 mL = mal_b ^ (mal_x & (ca2 - w15)); \
    u32 cR = cer_b ^ (cer_e & (ce1 - w15)); \
    u32 cL = cel_b ^ (cel_e & (ce2 - w15)); \
    u32 eq = (u32)((mR + cL) == (mL + cR + rhs15)); \
    hit15 |= eq; \
    win_w15 = eq ? w15 : win_w15; \
} while (0)
    CHK_F15_STEP(0x00000000u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00440000u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00840801u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00440000u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x40800204u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00440000u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00840801u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
    CHK_F15_STEP(0x00440000u); CHK_F15_STEP(0x00000080u); CHK_F15_STEP(0x00020801u); CHK_F15_STEP(0x00000080u);
#undef CHK_F15_STEP
    if (hit15 && g_p1_n_f15 < P1_CAP_F15) {
        g_p1_n_f15++;
        g_surv_f15.AL11 = AL11; g_surv_f15.AR11 = AR11;
        g_surv_f15.AL10 = g_p1_o.AL10; g_surv_f15.AR10 = g_p1_o.AR10;
        g_surv_f15.AL9  = h_AL9; g_surv_f15.AR9 = h_AR9;
        g_surv_f15.EL14 = g_p1_o.EL14; g_surv_f15.ER14 = g_p1_o.ER14;
        g_surv_f15.EL13 = h_EL13; g_surv_f15.ER13 = h_ER13;
        g_surv_f15.T1_15_L = T1_15_L; g_surv_f15.T1_15_R = T1_15_R;
        g_surv_f15.T1_14_L = T1_14_L; g_surv_f15.T1_14_R = T1_14_R;
        g_surv_f15.T1_13_L = T1_13_L; g_surv_f15.T1_13_R = T1_13_R;
        g_surv_f15.T1_12_L = h_T1_12_L; g_surv_f15.T1_12_R = h_T1_12_R;
        g_surv_f15.T1_11_Lb = T1_11_Lb; g_surv_f15.T1_11_Rb = T1_11_Rb;
        g_surv_f15.CE11_Lb  = CE11_Lb;  g_surv_f15.CE11_Rb  = CE11_Rb;
        g_surv_f15.EL12_b   = h_EL12_b; g_surv_f15.ER12_b   = h_ER12_b;
        g_surv_f15.w16 = cw16; g_surv_f15.w17 = cw17; g_surv_f15.w15 = win_w15;
        if (phase1_close_f15_survivor()) g_win_got_core = 1u;
    }
}

LOCAL_NOINLINE void dfs_v5c_21(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_30(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_27(w17, br);
        u32 r0   = bool_slice1_from_cs_30(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
            if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
            u32 rx0 = bool_slice1_v4_31(g_p1_o, r0, w16, cw17);
            if ((rx0 >> 15u) & 1u) {
                eq16_leaf_r43v5c(w16, cw17);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_20(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_28(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_26(w16, br);
        u32 r0   = bool_post16_v4_28(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
            if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
            u32 rx0 = bool_slice1_v4_29(g_p1_o, r0, cw16, w17);
            if ((rx0 >> 15u) & 1u) {
                dfs_v5c_21(rx0, cw16, w17);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_19(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_27(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_25(w16, br);
        u32 r0   = bool_post16_v4_27(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_20(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_18(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_24(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_24(w17, br);
        u32 r0   = bool_slice1_from_cs_24(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
            if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
            u32 rx0 = bool_slice1_v4_25(g_p1_o, r0, w16, cw17);
            if ((rx0 >> 15u) & 1u) {
                g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
                if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 rx1 = bool_slice1_v4_26(g_p1_o, rx0, w16, cw17);
                if ((rx1 >> 15u) & 1u) {
                    dfs_v5c_19(rx1, w16, cw17);
                }
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_17(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_22(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_23(w17, br);
        u32 r0   = bool_slice1_from_cs_22(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
            if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
            u32 rx0 = bool_slice1_v4_23(g_p1_o, r0, w16, cw17);
            if ((rx0 >> 15u) & 1u) {
                dfs_v5c_18(rx0, w16, cw17);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_16(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_21(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_22(w16, br);
        u32 r0   = bool_post16_v4_21(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_17(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_15(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_18(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_21(w17, br);
        u32 r0   = bool_slice1_from_cs_18(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
            if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
            u32 rx0 = bool_slice1_v4_19(g_p1_o, r0, w16, cw17);
            if ((rx0 >> 15u) & 1u) {
                g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
                if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 rx1 = bool_slice1_v4_20(g_p1_o, rx0, w16, cw17);
                if ((rx1 >> 15u) & 1u) {
                    dfs_v5c_16(rx1, w16, cw17);
                }
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_14(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_17(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_20(w16, br);
        u32 r0   = bool_post16_v4_17(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_15(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_13(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_16(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_19(w16, br);
        u32 r0   = bool_post16_v4_16(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_14(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_12(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_13(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_18(w17, b1);
        u32 pre  = bool_pre17_from_cs_13(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_17(w16, b0);
            u32 r0   = bool_post16_v4_13(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
                if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 rx0 = bool_slice1_v4_14(g_p1_o, r0, cw16, cw17);
                if ((rx0 >> 15u) & 1u) {
                    g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
                    if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                    u32 rx1 = bool_slice1_v4_15(g_p1_o, rx0, cw16, cw17);
                    if ((rx1 >> 15u) & 1u) {
                        dfs_v5c_13(rx1, cw16, cw17);
                    }
                }
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v5c_11(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_12(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_16(w16, br);
        u32 r0   = bool_post16_v4_12(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_12(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_10(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_11(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_15(w17, br);
        u32 r0   = bool_slice1_from_cs_11(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_11(r0, w16, cw17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_9(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_10(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_14(w17, b1);
        u32 pre  = bool_pre17_from_cs_10(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_13(w16, b0);
            u32 r0   = bool_post16_v4_10(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                dfs_v5c_10(r0, cw16, cw17);
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v5c_8(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_9(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_12(w17, br);
        u32 r0   = bool_slice1_from_cs_9(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_9(r0, w16, cw17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_7(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_8(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_11(w17, br);
        u32 r0   = bool_slice1_from_cs_8(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_8(r0, w16, cw17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_6(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_7(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_10(w17, br);
        u32 r0   = bool_slice1_from_cs_7(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_7(r0, w16, cw17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_5(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_6(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_9(w17, b1);
        u32 pre  = bool_pre17_from_cs_6(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_8(w16, b0);
            u32 r0   = bool_post16_v4_6(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                dfs_v5c_6(r0, cw16, cw17);
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v5c_4(u32 cs, u32 w16, u32 w17) {
    g_p1_p17_lo = bool_lfsr5(g_p1_p17_lo);
    if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
    u32 pcs = bool_pre_cs_5(g_p1_o, cs);
    u32 br = 0u;
    do {
        u32 cw17 = bool_cond_tog_7(w17, br);
        u32 r0   = bool_slice1_from_cs_5(g_p1_o, cs, pcs, w16, cw17);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_5(r0, w16, cw17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_3(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_3(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_6(w17, b1);
        u32 pre  = bool_pre17_from_cs_3(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_5(w16, b0);
            u32 r0   = bool_post16_v4_3(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                g_p1_ex1_lo = bool_lfsr5(g_p1_ex1_lo);
                if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
                u32 rx0 = bool_slice1_v4_4(g_p1_o, r0, cw16, cw17);
                if ((rx0 >> 15u) & 1u) {
                    dfs_v5c_4(rx0, cw16, cw17);
                }
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v5c_2(u32 cs, u32 w16, u32 w17) {
    g_p1_p16_lo = bool_lfsr5(g_p1_p16_lo);
    if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
    u32 pre = bool_pre17_v4_2(g_p1_o, cs, w17);
    u32 br = 0u;
    do {
        u32 cw16 = bool_cond_tog_4(w16, br);
        u32 r0   = bool_post16_v4_2(g_p1_o, cs, pre, cw16);
        if ((r0 >> 15u) & 1u) {
            dfs_v5c_3(r0, cw16, w17);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v5c_1(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_1(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_3(w17, b1);
        u32 pre  = bool_pre17_from_cs_1(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_2(w16, b0);
            u32 r0   = bool_post16_v4_1(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                dfs_v5c_2(r0, cw16, cw17);
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v5c_0(u32 cs, u32 w16, u32 w17) {
    g_p1_q_lo = bool_lfsr5(g_p1_q_lo);
    if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
    u32 pcs = bool_pre_cs_0(g_p1_o, cs);
    u32 b1 = 0u;
    do {
        u32 cw17 = bool_cond_tog_1(w17, b1);
        u32 pre  = bool_pre17_from_cs_0(g_p1_o, cs, pcs, cw17);
        u32 b0 = 0u;
        do {
            u32 cw16 = bool_cond_tog_0(w16, b0);
            u32 r0   = bool_post16_v4_0(g_p1_o, cs, pre, cw16);
            if ((r0 >> 15u) & 1u) {
                dfs_v5c_1(r0, cw16, cw17);
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A19   = RING_CA + R43_W19_REF, E19 = RING_CE + R43_W19_REF;
    const u32 KW19L = SHA256_K_19 + R43_W19_REF, KW19R = SHA256_K_19 + (R43_W19_REF + B31_DK);
    const u32 KW18L = SHA256_K_18 + R43_W18_L,   KW18R = SHA256_K_18 + (R43_W18_L + R43_DW18);
    const u32 K17R  = SHA256_K_17 + R43_DW17;
    const u32 K16R  = SHA256_K_16 + R43_DW16;
    const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
    const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);

    g_p1_n_f15 = 0ULL; g_win_eq14_iters = 0ULL; g_win_got_core = 0u;
    g_win_n_f14_roots = 0ULL; g_win_n_eq13 = 0ULL; g_win_n_r12 = 0ULL; g_win_n_r11 = 0ULL; g_win_n_r10 = 0ULL; g_win_n_s3 = 0ULL; g_win_n_f8 = 0ULL;
    g_p1_q_lo = 1u; g_p1_p16_lo = 1u; g_p1_p17_lo = 1u; g_p1_ex1_lo = 1u;

    for (u32 ep = 0u; ep < P1_WIN_EPOCHS && g_p1_n_f15 < P1_CAP_F15 && g_win_got_core == 0u; ep++) {
        u64 n_q_hi_ep = 0ULL, n_p16_hi_ep = 0ULL, n_p17_hi_ep = 0ULL, n_ex1_hi_ep = 0ULL, n_eq16_ep = 0ULL;
        u32 ep_open = 1u;
        for (u32 sup = 0u; sup < P1_WIN_SUPER && ep_open != 0u && g_p1_n_f15 < P1_CAP_F15 && g_win_got_core == 0u; sup++) {
        for (u32 bat = 0u; bat < P1_WIN_BATCHES && g_p1_n_f15 < P1_CAP_F15 && g_win_got_core == 0u; bat++) {
            if (n_q_hi_ep >= P1_EP_CAP_Q_HI || n_p16_hi_ep >= P1_EP_CAP_P16_HI ||
                n_p17_hi_ep >= P1_EP_CAP_P17_HI || n_ex1_hi_ep >= P1_EP_CAP_EX1_HI ||
                n_eq16_ep >= P1_EP_CAP_EQ16) { ep_open = 0u; break; }

            g_p1_q_hi = 0u; g_p1_p16_hi = 0u; g_p1_p17_hi = 0u; g_p1_ex1_hi = 0u; g_p1_batch_eq16 = 0u;

            for (u32 tr = 0u; tr < P1_BATCH_OUTERS && g_win_got_core == 0u; tr++) {
                /* One fresh independent 256-bit FIPS-180-4 SHA-256 CTR call per outer (ZERO shared PRF across outers!) */
                u256_t rv = sha256_ctr_rng_256();
                u32 u0 = (u32)(rv.w0), u1 = (u32)(rv.w0 >> 32u);
                u32 u2 = (u32)(rv.w1), u3 = (u32)(rv.w1 >> 32u);
                u32 u4 = (u32)(rv.w2), u5 = (u32)(rv.w2 >> 32u);

                u32 A18 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
                u32 d_base = u1 & ~CORE_M_A19, AL17 = d_base | CORE_A1_19, AR17 = d_base | CORE_A2_19;
                u32 g_base = u2 & ~(CORE_M_E20 | CG25_MASK_U2);
                u32 EL18 = g_base | (CORE_E1_20 | CG25_VAL_U2), ER18 = g_base | (CORE_E2_20 | CG25_VAL_U2);
                u32 h_base = u3 & ~CORE_M_E19, EL17 = h_base | CORE_E1_19, ER17 = h_base;
                u32 ER16 = u4 | CG25_MASK_U4;
                u32 EL16 = bool_add_const32_k(ER16, CORE_DE18);
                u32 AL16 = u5, AR16 = AL16 ^ B31_DK;

                u32 a19s = A19 - S0(A18);
                u32 xL17_16 = AL17 ^ AL16, xR17_16 = AR17 ^ AR16;
                u32 T1_19_L = a19s - (((A18 ^ AL17) & xL17_16) ^ AL17);
                u32 T1_19_R = a19s - (((A18 ^ AR17) & xR17_16) ^ AR17);
                u32 AL15 = E19 - T1_19_L, AR15 = E19 - T1_19_R;
                u32 s1e18L = S1(EL18), s1e18R = s1e18L ^ S1_ME20;
                u32 EL15 = T1_19_L - s1e18L - CH(EL18, EL17, EL16) - KW19L;
                u32 ER15 = T1_19_R - s1e18R - CH(ER18, ER17, ER16) - KW19R;
                u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
                u32 s0a17L = S0(AL17), s0a17R = s0a17L ^ S0_MA19;
                u32 T1_18_L = A18 - (s0a17L + ((xL17_16 & xL16_15) ^ AL16));
                u32 T1_18_R = A18 - (s0a17R + ((xR17_16 & xR16_15) ^ AR16));
                u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
                u32 s1e17L = S1(EL17), s1e17R = s1e17L ^ S1_ME19;
                u32 EL14 = T1_18_L - s1e17L - CH(EL17, EL16, EL15) - KW18L;
                u32 ER14 = T1_18_R - s1e17R - CH(ER17, ER16, ER15) - KW18R;
                u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
                u32 s0a16L = S0(AL16), s0a16R = s0a16L ^ S0_DK;
                u32 T1_17_L = AL17 - (s0a16L + ((xL16_15 & xL15_14) ^ AL15));
                u32 T1_17_R = AR17 - (s0a16R + ((xR16_15 & xR15_14) ^ AR15));
                u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
                u32 cEL13 = T1_17_L - S1(EL16) - CH(EL16, EL15, EL14) - SHA256_K_17;
                u32 cER13 = T1_17_R - S1(ER16) - CH(ER16, ER15, ER14) - K17R;
                u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
                u32 T1_16_L = AL16 - (S0(AL15) + ((xL15_14 & xL14_13) ^ AL14));
                u32 T1_16_R = AR16 - (S0(AR15) + ((xR15_14 & xR14_13) ^ AR14));
                u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
                u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
                u32 T1_15_L = AL15 - (S0(AL14) + ((xL14_13 & xL13_12) ^ AL13));
                u32 T1_15_R = AR15 - (S0(AR14) + ((xR14_13 & xR13_12) ^ AR13));
                u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
                u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
                u32 T1_14_L = AL14 - (S0(AL13) + ((xL13_12 & xL12_11) ^ AL12));
                u32 T1_14_R = AR14 - (S0(AR13) + ((xR13_12 & xR12_11) ^ AR12));
                u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
                u32 xL11_10 = AL11 ^ AL10, xR11_10 = AR11 ^ AR10;
                u32 T1_13_L = AL13 - (S0(AL12) + ((xL12_11 & xL11_10) ^ AL11));
                u32 T1_13_R = AR13 - (S0(AR12) + ((xR12_11 & xR11_10) ^ AR11));
                u32 T1_11_Lb = AL11 - S0(AL10), T1_11_Rb = AR11 - S0(AR10);
                u32 CE11_Lb = bool_add_const32_k(T1_15_L - S1(EL14), R43_NEG_K15);
                u32 CE11_Rb = bool_add_const32_k(T1_15_R - S1(ER14), R43_NEG_K15);

                g_p1_AL11 = AL11; g_p1_AR11 = AR11;
                g_p1_T1_15_L = T1_15_L; g_p1_T1_15_R = T1_15_R;
                g_p1_T1_14_L = T1_14_L; g_p1_T1_14_R = T1_14_R;
                g_p1_o.cEL13 = cEL13; g_p1_o.cER13 = cER13;
                g_p1_o.cAL9 = cEL13 - T1_13_L; g_p1_o.cAR9 = cER13 - T1_13_R;
                g_p1_o.EL12_cL = T1_16_L - S1(EL15) - (EL15 & EL14) - SHA256_K_16;
                g_p1_o.EL12_cR = T1_16_R - S1(ER15) - (ER15 & ER14) - K16R;
                g_p1_o.ne15L = ~EL15; g_p1_o.ne15R = ~ER15;
                g_p1_o.bA8L = S0(AL11) + (AL11 & AL10) - AL12;
                g_p1_o.bA8R = S0(AR11) + (AR11 & AR10) - AR12;
                g_p1_o.a1110xL = xL11_10; g_p1_o.a1110xR = xR11_10;
                g_p1_o.AL10 = AL10; g_p1_o.AR10 = AR10;
                g_p1_o.EL14 = EL14; g_p1_o.ER14 = ER14;
                g_p1_o.rhs16 = bool_add_const32_k((T1_11_Rb - T1_11_Lb) - (CE11_Rb - CE11_Lb), R43_DW7P15);

                dfs_v5c_0(P1_CS_INIT_V5, R43V2_W16_BASE, R43V2_W17_BASE);
                if (g_win_got_core != 0u) return (g_ncores >= R43_MAX_CORES) ? 1u : 0u;
            }
            n_q_hi_ep += (u64)g_p1_q_hi; n_p16_hi_ep += (u64)g_p1_p16_hi;
            n_p17_hi_ep += (u64)g_p1_p17_hi; n_ex1_hi_ep += (u64)g_p1_ex1_hi;
            n_eq16_ep += (u64)g_p1_batch_eq16;
        }
        }
    }
    return (g_ncores >= R43_MAX_CORES) ? 1u : 0u;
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

/* ==========================================================================================
 * APPENDIX A — PHASE 2: M_max=12 (ab=4) CAMPBELL SHARED-DRAW ENGINE + A3 BOOLEAN
 *   (Pure SSA r=16..42, 23x K43 const adders, 4x 16-bit adders, 23x s1_54, 10x s0_61,
 *    12x full-2^32-verified exact 75g bool_chk_f7_exact + 24g bool_pack12_any, ZERO F_7 FPs!)
 * ========================================================================================== */
typedef struct { u32 hm, any; } chk12_res_t;

/* CIRCUIT_BOOL_CHK_F7_EXACT: 100.000% exact ds0_add(w, 0xffff7ce0) == 0xdf37ef5e (75 gates exact, 2^32 KAT verified!) */
ALWAYS_INLINE u32 bool_chk_f7_exact(u32 w) {
    u32 c6  = (w >> 5u) & 1u, c9 = (w >> 8u) & 1u;
    u32 c10 = ((w >> 9u) & 1u) & c9;
    u32 c11 = ((w >> 10u) & 1u) | c10;
    u32 c16 = (w >> 15u) & 1u;
    u32 k3  = (c6 ^ c10) ^ 1u;
    u32 ok  = c6 | ((w >> 6u) & 1u);
    ok &= ((w >> 11u) & 1u) | c11;
    ok &= c16 | ((w >> 16u) & 1u);
    ok &= (w >> 4u) & 1u;
    ok &= (w >> 19u) & 1u;
    ok &= (w >> 30u) & 1u;
    ok &= ((w >> 12u) & 1u) ^ ((w >> 23u) & 1u);
    ok &= (((w >> 22u) & 1u) ^ ((w >> 26u) & 1u)) ^ 1u;
    ok &= (((w >> 25u) & 1u) ^ ((w >> 29u) & 1u)) ^ 1u;
    u32 u2  = (((w >> 9u) & 1u) ^ ((w >> 20u) & 1u)) ^ ((w >> 5u) & 1u);
    u32 u3  = (((w >> 10u) & 1u) ^ ((w >> 21u) & 1u)) ^ ((w >> 6u) & 1u);
    u32 u4  = (((w >> 11u) & 1u) ^ ((w >> 22u) & 1u)) ^ ((w >> 7u) & 1u);
    u32 u6  = (((w >> 13u) & 1u) ^ ((w >> 24u) & 1u)) ^ ((w >> 9u) & 1u);
    u32 u7  = (((w >> 14u) & 1u) ^ ((w >> 25u) & 1u)) ^ ((w >> 10u) & 1u);
    u32 u8  = (((w >> 15u) & 1u) ^ ((w >> 26u) & 1u)) ^ ((w >> 11u) & 1u);
    u32 u9  = (((w >> 16u) & 1u) ^ ((w >> 27u) & 1u)) ^ ((w >> 12u) & 1u);
    u32 u13 = (((w >> 20u) & 1u) ^ ((w >> 31u) & 1u)) ^ ((w >> 16u) & 1u);
    u32 u20 = (((w >> 27u) & 1u) ^ ((w >> 6u) & 1u))  ^ ((w >> 23u) & 1u);
    u32 u23 = (((w >> 9u) & 1u)  ^ ((w >> 26u) & 1u)) ^ 1u;
    u32 u24 = (((w >> 31u) & 1u) ^ ((w >> 10u) & 1u)) ^ ((w >> 27u) & 1u);
    u32 u25 = (((w >> 0u) & 1u)  ^ ((w >> 11u) & 1u)) ^ ((w >> 28u) & 1u);
    u32 u30 = ((w >> 5u) & 1u)   ^ ((w >> 16u) & 1u);
    ok &= ((u2 | c9) ^ k3) ^ 1u;
    ok &= ((u3 | k3) ^ c11) ^ 1u;
    ok &= u4 | c11;
    ok &= ((u6 | (c9 ^ 1u)) ^ (c10 ^ 1u)) ^ 1u;
    ok &= ((u7 & (c10 ^ 1u)) ^ (c11 ^ 1u)) ^ 1u;
    ok &= ((u8 | (c11 ^ 1u)) ^ c16) ^ 1u;
    ok &= u9 | c16;
    ok &= u13 | c16;
    ok &= u20 | c6;
    ok &= ((u23 & c9) ^ c10) ^ 1u;
    ok &= ((u24 | c10) ^ c11) ^ 1u;
    ok &= u25 | c11;
    ok &= ((u30 | (c16 ^ 1u)) ^ c6) ^ 1u;
    return ok;
}

/* CIRCUIT_BOOL_PACK12_ANY: 12b active-core mask AND (12g) + 12-way OR tree (11g) + open_bit AND (1g) = 24g exact! */
ALWAYS_INLINE chk12_res_t bool_pack12_any(u32 m0, u32 m1, u32 m2, u32 m3, u32 m4, u32 m5,
                                          u32 m6, u32 m7, u32 m8, u32 m9, u32 m10, u32 m11,
                                          u32 act_mask, u32 open_bit) {
    chk12_res_t R;
    u32 raw = m0 | (m1 << 1u) | (m2 << 2u) | (m3 << 3u) | (m4 << 4u) | (m5 << 5u)
            | (m6 << 6u) | (m7 << 7u) | (m8 << 8u) | (m9 << 9u) | (m10 << 10u) | (m11 << 11u);
    R.hm  = raw & act_mask;
    R.any = (R.hm != 0u) ? open_bit : 0u;
    return R;
}

LOCAL_NOINLINE u32 confirm_candidate_r43(blk16_t b0, state8_t cv1, u32 ci) {
    u32 a7L = g_c_S8_0[ci].v, a6 = g_c_S8_1[ci].v, a5 = g_c_S8_2[ci].v, a4 = g_c_S8_3[ci].v;
    u32 e7L = g_c_S8_4[ci].v, e6 = g_c_S8_5[ci].v, e5 = g_c_S8_6[ci].v, e4 = g_c_S8_7[ci].v;
    u32 w16_core = g_c_W16[ci].v, w17_core = g_c_W17[ci].v, c7_core = g_c_C7[ci].v;

    u32 t1_7 = a7L - S0(a6) - MAJ(a6, a5, a4); u32 a3 = e7L - t1_7;
    u32 t1_6 = a6  - S0(a5) - MAJ(a5, a4, a3); u32 a2 = e6  - t1_6;
    u32 t1_5 = a5  - S0(a4) - MAJ(a4, a3, a2); u32 a1 = e5  - t1_5;
    u32 t1_4 = a4  - S0(a3) - MAJ(a3, a2, a1); u32 a0 = e4  - t1_4;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R43_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, (kval)); \
    } while (0)
    R43_BACK_STEP(0, SHA256_K_0, a0); R43_BACK_STEP(1, SHA256_K_1, a1);
    R43_BACK_STEP(2, SHA256_K_2, a2); R43_BACK_STEP(3, SHA256_K_3, a3);
    R43_BACK_STEP(4, SHA256_K_4, a4); R43_BACK_STEP(5, SHA256_K_5, a5);
    R43_BACK_STEP(6, SHA256_K_6, a6);
#undef R43_BACK_STEP

    u32 w7p = c7_core - cv1.w[0];
    if (ds0_add(w7p, R43_DW7) != R43_NEG_DW15) return 0u;

    ml.w[7]  = w7p;              mr.w[7]  = w7p + R43_DW7;
    ml.w[8]  = g_c_WL_8[ci].v;   mr.w[8]  = g_c_WR_8[ci].v;
    ml.w[9]  = g_c_WL_9[ci].v;   mr.w[9]  = g_c_WR_9[ci].v;
    ml.w[10] = g_c_WL_10[ci].v;  mr.w[10] = g_c_WR_10[ci].v;
    ml.w[11] = g_c_WL_11[ci].v;  mr.w[11] = g_c_WR_11[ci].v;
    ml.w[12] = g_c_WL_12[ci].v;  mr.w[12] = ml.w[12] + R43_DW12;
    ml.w[13] = g_c_WL_13[ci].v;  mr.w[13] = ml.w[13] + R43_DW13;
    ml.w[14] = g_c_WL_14[ci].v;  mr.w[14] = ml.w[14] + R43_DW14;
    ml.w[15] = g_c_WL_15[ci].v;  mr.w[15] = ml.w[15] + R43_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != w16_core) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != w17_core) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    u32 dw18_k = w18 ^ R43_W18_L;
    if ((dw18_k & ~R43_K6_SUP) != 0u) return 0u;
    if ((((dw18_k >> 4u) ^ (dw18_k >> 23u)) & 1u) != 0u) return 0u;
    if ((((dw18_k >> 2u) ^ (dw18_k >> 21u)) & 1u) != 0u) return 0u;
    if ((((dw18_k >> 2u) ^ (dw18_k >> 30u)) & 1u) != 0u) return 0u;
    u32 l0 = g_c_L18_0[ci].v, l1 = g_c_L18_1[ci].v, l2 = g_c_L18_2[ci].v, l3 = g_c_L18_3[ci].v;
    u32 l4 = g_c_L18_4[ci].v, l5 = g_c_L18_5[ci].v, l6 = g_c_L18_6[ci].v, l7 = g_c_L18_7[ci].v;
    u32 t1_18v = l7 + S1(l4) + CH(l4, l5, l6) + SHA256_K_18 + w18;
    u32 a18_v  = t1_18v + S0(l0) + MAJ(l0, l1, l2);
    u32 e18_v  = l3 + t1_18v;
    u32 t1_19v = l6 + S1(e18_v) + CH(e18_v, l4, l5) + SHA256_K_19;
    u32 ca_v   = t1_19v + S0(a18_v) + MAJ(a18_v, l0, l1);
    u32 ce_v   = l2 + t1_19v;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (ds0_add(w19, B31_DK) != (0u - R43_DW18) || ds1_add(w19, B31_DK) != (0u - R43_DW14)) return 0u;
    if (((ca_v + w19) & CORE_XA) != RING_APM || ((ce_v + w19) & CORE_ME4_2Q) != CORE_VE4_2Q) return 0u;

    if (g_macro_n_g1 >= R43_CAP_G1_MACRO) return 0u;
    g_macro_n_g1++;

    state8_t hl = compress43_reg(cv1, ml);
    state8_t hr = compress43_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r43_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r43_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r43_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r43_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);  OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11); OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r43_found = 1u;
    return 1u;
}

/* Cold F_7 exact-hit handler (single non-nested loop ci < 12; called <= R43_CAP_F7_MACRO per 2^34 draws!) */
LOCAL_NOINLINE u32 check_f7_hits_r43(blk16_t b0, u32 w15, u32 a43, u32 b43, u32 c43, u32 d43,
                                     u32 e43, u32 f43, u32 g43, u32 h43, u32 hm) {
    u32 s0_0 = a43 + SHA256_IV_0, s0_1 = b43 + SHA256_IV_1, s0_2 = c43 + SHA256_IV_2, s0_3 = d43 + SHA256_IV_3;
    u32 s0_4 = e43 + SHA256_IV_4, s0_5 = f43 + SHA256_IV_5, s0_6 = g43 + SHA256_IV_6, s0_7 = h43 + SHA256_IV_7;
    u32 s0_mj012 = S0(s0_0) + MAJ(s0_0, s0_1, s0_2);
    u32 c0_draw  = s0_mj012 + s0_7 + S1(s0_4) + CH(s0_4, s0_5, s0_6) + SHA256_K_0;
    u32 e0_draw  = s0_3 - s0_mj012;
    u32 s01_a    = s0_0 & s0_1, s01_x = s0_0 ^ s0_1, s45_x = s0_4 ^ s0_5, s6_k1 = s0_6 + SHA256_K_1;
    b0.w[15] = w15;
    state8_t cv1;
    cv1.w[0] = s0_0; cv1.w[1] = s0_1; cv1.w[2] = s0_2; cv1.w[3] = s0_3;
    cv1.w[4] = s0_4; cv1.w[5] = s0_5; cv1.w[6] = s0_6; cv1.w[7] = s0_7;

    u32 m_cur = hm;
    for (u32 ci = 0u; ci < R43_MAX_CORES; ci++) {
        u32 bit = m_cur & 1u;
        m_cur >>= 1u;
        if (bit != 0u && g_macro_n_f7 < R43_CAP_F7_MACRO) {
            g_macro_n_f7++;
            g_macro_f7_open = (u32)(g_macro_n_f7 < R43_CAP_F7_MACRO);
            u32 a0_c = g_c_A0[ci].v;
            u32 _w0  = a0_c - c0_draw;
            u32 _e0  = a0_c + e0_draw;
            u32 _w1  = g_c_A1MS0[ci].v - (s01_a ^ (s01_x & a0_c)) - S1(_e0) - (s0_5 ^ (_e0 & s45_x)) - s6_k1;
            u32 _w16d = g_c_W16B[ci].v + s0(_w1) + _w0;
            if (_w16d == 0u && g_macro_n_w16 < R43_CAP_W16_MACRO) {
                g_macro_n_w16++;
                if (confirm_candidate_r43(b0, cv1, ci)) return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r43(u32 act_mask) {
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
    b0.w[14] = (u32)(r1.w3);
    u32 w15_hi = (u32)(r1.w3 >> 32u) & 0xFFFF0000u;
    b0.w[15] = w15_hi;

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

    u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K_15 + w15_hi;
    u32 a16_base   = t1_15_base + S0(a15) + MAJ(a15, b15, c15);
    u32 e16_base   = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + SHA256_K_20;
    u32 c21  = b0.w[14] + s0(b0.w[6])  + b0.w[5];
    u32 c22p = w15_hi + s1(hw20) + s0(b0.w[7]) + b0.w[6];
    u32 c23  = hw16     + s0(b0.w[8])  + b0.w[7];
    u32 c24  = s0(b0.w[9])  + b0.w[8];
    u32 c25  = hw18     + s0(b0.w[10]) + b0.w[9];
    u32 c26  = s0(b0.w[11]) + b0.w[10];
    u32 c27  = hw20     + s0(b0.w[12]) + b0.w[11];
    u32 c28  = s0(b0.w[13]) + b0.w[12];
    u32 c29  = s0(b0.w[14]) + b0.w[13];
    u32 s0_w16p = s0(hw16) + w15_hi;
    u32 s0_w18 = s0(hw18), s0_w20 = s0(hw20);
    u32 c_r16 = g15 + SHA256_K_16 + hw16;
    u32 c_r17 = f15 + SHA256_K_17 + c17;
    u32 c_r18 = e15 + SHA256_K_18 + hw18;
    u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;

    /* Hoist all 12 core C7B filter constants ONCE per 65,536-draw sub-window via literal indices (ZERO hot RAM reads!) */
    u32 c7b_0 = g_c_C7B[0u].v;
    u32 c7b_1 = g_c_C7B[1u].v;
    u32 c7b_2 = g_c_C7B[2u].v;
    u32 c7b_3 = g_c_C7B[3u].v;
    u32 c7b_4 = g_c_C7B[4u].v;
    u32 c7b_5 = g_c_C7B[5u].v;
    u32 c7b_6 = g_c_C7B[6u].v;
    u32 c7b_7 = g_c_C7B[7u].v;
    u32 c7b_8 = g_c_C7B[8u].v;
    u32 c7b_9 = g_c_C7B[9u].v;
    u32 c7b_10 = g_c_C7B[10u].v;
    u32 c7b_11 = g_c_C7B[11u].v;

    for (u32 cvi = 0u; cvi < R43_WIN_DRAWS; cvi++) {
        u32 w15 = bool_concat_hi16_lo16(w15_hi, cvi);
        u32 a16 = bool_add_u32_u16(a16_base, cvi), e16 = bool_add_u32_u16(e16_base, cvi);
        u32 xab16 = a16 ^ a15;
        u32 t1_16 = c_r16 + S1(e16) + (f15 ^ (e16 & e15_xor_f15));
        u32 t2_16 = S0(a16) + ((xab16 & a15_xor_b15) ^ a15);
        u32 a17 = t1_16 + t2_16, e17 = c15 + t1_16;
        u32 s1_w15 = bool_s1_54(w15), w17 = s1_w15 + c17;
        u32 t1_17 = c_r17 + s1_w15 + S1(e17) + CH(e17, e16, e15);
        u32 xab17 = a17 ^ a16;
        u32 t2_17 = S0(a17) + ((xab17 & xab16) ^ a16);
        u32 a18 = t1_17 + t2_17, e18 = b15 + t1_17;
        u32 t1_18 = c_r18 + S1(e18) + CH(e18, e17, e16);
        u32 xab18 = a18 ^ a17;
        u32 t2_18 = S0(a18) + ((xab18 & xab17) ^ a17);
        u32 a19 = t1_18 + t2_18, e19 = a15 + t1_18;
        u32 w19 = bool_s1_54(w17) + c19;
        u32 t1_19 = e16 + S1(e19) + bool_add_const32_k(CH(e19, e18, e17), SHA256_K_19) + w19;
        u32 xab19 = a19 ^ a18;
        u32 t2_19 = S0(a19) + ((xab19 & xab18) ^ a18);
        u32 a20 = t1_19 + t2_19, e20 = a16 + t1_19;
        u32 t1_20 = e17 + S1(e20) + CH(e20, e19, e18) + hw20_k20;
        u32 xab20 = a20 ^ a19;
        u32 t2_20 = S0(a20) + ((xab20 & xab19) ^ a19);
        u32 a21 = t1_20 + t2_20, e21 = a17 + t1_20;
        u32 w21 = bool_s1_54(w19) + c21;
        u32 t1_21 = e18 + S1(e21) + bool_add_const32_k(CH(e21, e20, e19), SHA256_K_21) + w21;
        u32 xab21 = a21 ^ a20;
        u32 t2_21 = S0(a21) + ((xab21 & xab20) ^ a20);
        u32 a22 = t1_21 + t2_21, e22 = a18 + t1_21;
        u32 w22 = bool_add_u32_u16(c22p, cvi);
        u32 t1_22 = e19 + S1(e22) + bool_add_const32_k(CH(e22, e21, e20), SHA256_K_22) + w22;
        u32 xab22 = a22 ^ a21;
        u32 t2_22 = S0(a22) + ((xab22 & xab21) ^ a21);
        u32 a23 = t1_22 + t2_22, e23 = a19 + t1_22;
        u32 w23 = bool_s1_54(w21) + c23;
        u32 t1_23 = e20 + S1(e23) + bool_add_const32_k(CH(e23, e22, e21), SHA256_K_23) + w23;
        u32 xab23 = a23 ^ a22;
        u32 t2_23 = S0(a23) + ((xab23 & xab22) ^ a22);
        u32 a24 = t1_23 + t2_23, e24 = a20 + t1_23;
        u32 w24 = bool_s1_54(w22) + w17 + c24;
        u32 t1_24 = e21 + S1(e24) + bool_add_const32_k(CH(e24, e23, e22), SHA256_K_24) + w24;
        u32 xab24 = a24 ^ a23;
        u32 t2_24 = S0(a24) + ((xab24 & xab23) ^ a23);
        u32 a25 = t1_24 + t2_24, e25 = a21 + t1_24;
        u32 w25 = bool_s1_54(w23) + c25;
        u32 t1_25 = e22 + S1(e25) + bool_add_const32_k(CH(e25, e24, e23), SHA256_K_25) + w25;
        u32 xab25 = a25 ^ a24;
        u32 t2_25 = S0(a25) + ((xab25 & xab24) ^ a24);
        u32 a26 = t1_25 + t2_25, e26 = a22 + t1_25;
        u32 w26 = bool_s1_54(w24) + w19 + c26;
        u32 t1_26 = e23 + S1(e26) + bool_add_const32_k(CH(e26, e25, e24), SHA256_K_26) + w26;
        u32 xab26 = a26 ^ a25;
        u32 t2_26 = S0(a26) + ((xab26 & xab25) ^ a25);
        u32 a27 = t1_26 + t2_26, e27 = a23 + t1_26;
        u32 w27 = bool_s1_54(w25) + c27;
        u32 t1_27 = e24 + S1(e27) + bool_add_const32_k(CH(e27, e26, e25), SHA256_K_27) + w27;
        u32 xab27 = a27 ^ a26;
        u32 t2_27 = S0(a27) + ((xab27 & xab26) ^ a26);
        u32 a28 = t1_27 + t2_27, e28 = a24 + t1_27;
        u32 w28 = bool_s1_54(w26) + w21 + c28;
        u32 t1_28 = e25 + S1(e28) + bool_add_const32_k(CH(e28, e27, e26), SHA256_K_28) + w28;
        u32 xab28 = a28 ^ a27;
        u32 t2_28 = S0(a28) + ((xab28 & xab27) ^ a27);
        u32 a29 = t1_28 + t2_28, e29 = a25 + t1_28;
        u32 w29 = bool_s1_54(w27) + w22 + c29;
        u32 t1_29 = e26 + S1(e29) + bool_add_const32_k(CH(e29, e28, e27), SHA256_K_29) + w29;
        u32 xab29 = a29 ^ a28;
        u32 t2_29 = S0(a29) + ((xab29 & xab28) ^ a28);
        u32 a30 = t1_29 + t2_29, e30 = a26 + t1_29;
        u32 w30 = bool_s1_54(w28) + w23 + bool_s0_61(w15) + b0.w[14];
        u32 t1_30 = e27 + S1(e30) + bool_add_const32_k(CH(e30, e29, e28), SHA256_K_30) + w30;
        u32 xab30 = a30 ^ a29;
        u32 t2_30 = S0(a30) + ((xab30 & xab29) ^ a29);
        u32 a31 = t1_30 + t2_30, e31 = a27 + t1_30;
        u32 w31 = bool_s1_54(w29) + w24 + bool_add_u32_u16(s0_w16p, cvi);
        u32 t1_31 = e28 + S1(e31) + bool_add_const32_k(CH(e31, e30, e29), SHA256_K_31) + w31;
        u32 xab31 = a31 ^ a30;
        u32 t2_31 = S0(a31) + ((xab31 & xab30) ^ a30);
        u32 a32 = t1_31 + t2_31, e32 = a28 + t1_31;
        u32 w32 = bool_s1_54(w30) + w25 + bool_s0_61(w17) + hw16;
        u32 t1_32 = e29 + S1(e32) + bool_add_const32_k(CH(e32, e31, e30), SHA256_K_32) + w32;
        u32 xab32 = a32 ^ a31;
        u32 t2_32 = S0(a32) + ((xab32 & xab31) ^ a31);
        u32 a33 = t1_32 + t2_32, e33 = a29 + t1_32;
        u32 w33 = bool_s1_54(w31) + w26 + s0_w18          + w17;
        u32 t1_33 = e30 + S1(e33) + bool_add_const32_k(CH(e33, e32, e31), SHA256_K_33) + w33;
        u32 xab33 = a33 ^ a32;
        u32 t2_33 = S0(a33) + ((xab33 & xab32) ^ a32);
        u32 a34 = t1_33 + t2_33, e34 = a30 + t1_33;
        u32 w34 = bool_s1_54(w32) + w27 + bool_s0_61(w19) + hw18;
        u32 t1_34 = e31 + S1(e34) + bool_add_const32_k(CH(e34, e33, e32), SHA256_K_34) + w34;
        u32 xab34 = a34 ^ a33;
        u32 t2_34 = S0(a34) + ((xab34 & xab33) ^ a33);
        u32 a35 = t1_34 + t2_34, e35 = a31 + t1_34;
        u32 w35 = bool_s1_54(w33) + w28 + s0_w20          + w19;
        u32 t1_35 = e32 + S1(e35) + bool_add_const32_k(CH(e35, e34, e33), SHA256_K_35) + w35;
        u32 xab35 = a35 ^ a34;
        u32 t2_35 = S0(a35) + ((xab35 & xab34) ^ a34);
        u32 a36 = t1_35 + t2_35, e36 = a32 + t1_35;
        u32 w36 = bool_s1_54(w34) + w29 + bool_s0_61(w21) + hw20;
        u32 t1_36 = e33 + S1(e36) + bool_add_const32_k(CH(e36, e35, e34), SHA256_K_36) + w36;
        u32 xab36 = a36 ^ a35;
        u32 t2_36 = S0(a36) + ((xab36 & xab35) ^ a35);
        u32 a37 = t1_36 + t2_36, e37 = a33 + t1_36;
        u32 w37 = bool_s1_54(w35) + w30 + bool_s0_61(w22) + w21;
        u32 t1_37 = e34 + S1(e37) + bool_add_const32_k(CH(e37, e36, e35), SHA256_K_37) + w37;
        u32 xab37 = a37 ^ a36;
        u32 t2_37 = S0(a37) + ((xab37 & xab36) ^ a36);
        u32 a38 = t1_37 + t2_37, e38 = a34 + t1_37;
        u32 w38 = bool_s1_54(w36) + w31 + bool_s0_61(w23) + w22;
        u32 t1_38 = e35 + S1(e38) + bool_add_const32_k(CH(e38, e37, e36), SHA256_K_38) + w38;
        u32 xab38 = a38 ^ a37;
        u32 t2_38 = S0(a38) + ((xab38 & xab37) ^ a37);
        u32 a39 = t1_38 + t2_38, e39 = a35 + t1_38;
        u32 w39 = bool_s1_54(w37) + w32 + bool_s0_61(w24) + w23;
        u32 t1_39 = e36 + S1(e39) + bool_add_const32_k(CH(e39, e38, e37), SHA256_K_39) + w39;
        u32 xab39 = a39 ^ a38;
        u32 t2_39 = S0(a39) + ((xab39 & xab38) ^ a38);
        u32 a40 = t1_39 + t2_39, e40 = a36 + t1_39;
        u32 w40 = bool_s1_54(w38) + w33 + bool_s0_61(w25) + w24;
        u32 t1_40 = e37 + S1(e40) + bool_add_const32_k(CH(e40, e39, e38), SHA256_K_40) + w40;
        u32 xab40 = a40 ^ a39;
        u32 t2_40 = S0(a40) + ((xab40 & xab39) ^ a39);
        u32 a41 = t1_40 + t2_40, e41 = a37 + t1_40;
        u32 w41 = bool_s1_54(w39) + w34 + bool_s0_61(w26) + w25;
        u32 t1_41 = e38 + S1(e41) + bool_add_const32_k(CH(e41, e40, e39), SHA256_K_41) + w41;
        u32 xab41 = a41 ^ a40;
        u32 t2_41 = S0(a41) + ((xab41 & xab40) ^ a40);
        u32 a42 = t1_41 + t2_41, e42 = a38 + t1_41;
        u32 w42 = bool_s1_54(w40) + w35 + bool_s0_61(w27) + w26;
        u32 t1_42 = e39 + S1(e42) + bool_add_const32_k(CH(e42, e41, e40), SHA256_K_42) + w42;
        u32 xab42 = a42 ^ a41;
        u32 t2_42 = S0(a42) + ((xab42 & xab41) ^ a41);
        u32 a43 = t1_42 + t2_42;
        u32 m0  = bool_chk_f7_exact(c7b_0  - a43); u32 m1  = bool_chk_f7_exact(c7b_1  - a43);
        u32 m2  = bool_chk_f7_exact(c7b_2  - a43); u32 m3  = bool_chk_f7_exact(c7b_3  - a43);
        u32 m4  = bool_chk_f7_exact(c7b_4  - a43); u32 m5  = bool_chk_f7_exact(c7b_5  - a43);
        u32 m6  = bool_chk_f7_exact(c7b_6  - a43); u32 m7  = bool_chk_f7_exact(c7b_7  - a43);
        u32 m8  = bool_chk_f7_exact(c7b_8  - a43); u32 m9  = bool_chk_f7_exact(c7b_9  - a43);
        u32 m10 = bool_chk_f7_exact(c7b_10 - a43); u32 m11 = bool_chk_f7_exact(c7b_11 - a43);
        chk12_res_t chk = bool_pack12_any(m0, m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, act_mask, g_macro_f7_open);
        if (chk.any) {
            u32 e43 = a39 + t1_42;
            if (check_f7_hits_r43(b0, w15, a43, a42, a41, a40, e43, e42, e41, e40, chk.hm)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r43(void) {
    const u64 lim_hi = R43_G_WIN_HI, lim_lo = R43_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    u32 act_mask = 0u;
        if (g_ncores > 0u) act_mask |= 1u;
        if (g_ncores > 1u) act_mask |= 2u;
        if (g_ncores > 2u) act_mask |= 4u;
        if (g_ncores > 3u) act_mask |= 8u;
        if (g_ncores > 4u) act_mask |= 16u;
        if (g_ncores > 5u) act_mask |= 32u;
        if (g_ncores > 6u) act_mask |= 64u;
        if (g_ncores > 7u) act_mask |= 128u;
        if (g_ncores > 8u) act_mask |= 256u;
        if (g_ncores > 9u) act_mask |= 512u;
        if (g_ncores > 10u) act_mask |= 1024u;
        if (g_ncores > 11u) act_mask |= 2048u;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        g_macro_n_f7 = 0u; g_macro_n_w16 = 0u; g_macro_n_g1 = 0u; g_macro_f7_open = 1u;
        for (u32 kw = 0u; kw < R43_K_MACRO; kw++) {
            if (run_window_r43(act_mask)) return 1u;
        }
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r43_r43p7_v5c_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
    sha256_ctr_init_coins(coins0, coins1, coins2, coins3, coins4, coins5, coins6, coins7);
    g_ncores    = 0u;
    g_r43_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r43();
}
```

