# SHA-256 R = 42 v8 (`R4106` `25b-CG` Floating-`W[17]` `2q-SG` + Per-Outer ChaCha20 + Uncapped `B_det` + `BitSlice-Unified v6` + `M_max = 128` `chk8_w7_cx`) — `134.727817313120` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`, `target_config_sha256 = 4b23667e7a7a27c102fbc66e16e7ae806d13c69766389902198ae0bf09548f6f`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 2339075996574747872693312809661260414380090997` gates, **`time_log2 = 134.727817313120`**, `preprocessing_log2 = 133.736006952026`, `online_log2 = 133.719580919166`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Track Frontier & Architectural Upgrade (Zero Within-Block Dependence, Zero Per-Outer Caps):** Track `sha256-r42-prefix-v1` nominal reference `sha256-r42-nominal-v2` (status `nominal-reference-only`). Historical context vs. prior accepted R42 v5d (`136.771951`): **`-2.044134` bits** (`+0.253271` bits vs. prior v7 `134.474546`). R42 v8 permanently eliminates all shared-seed outer blocks, permanently eliminates all per-outer caps, draws every Phase-1 outer independently from RFC 8439 ChaCha20 + XChaCha20 HChaCha20 (256-bit counter `g_rng_ctr_0..3`, exhibited 2-input combinational `bool_chacha20_20r = 61,984 g/block`, `3` blocks -> `10` disjoint 148-bit outers via 0-gate wire routing), evaluates every outer 100% uncapped to completion inside `BitSlice-Unified v6` (`carry = 54 g`, `qctx = 6 g`, `dual_q = 25 g`, `p16ctx = 5 g`, `chk1_p16 = 20 g`, `bool_chk_f14_lo11_8pfx = 1,943 g`) with exact deterministic hitting-outer reserve `B_det` + pure unconditional-sibling Chebyshev (`0` size-bias assumption), keeps FULL `+1.000000 b` (`rho_eff >= 0.50`, `H4 = 127.290580 b/outer`, further **`+0.140 b`** H4 margin before `0.39`), keeps `M_max = 128 [ab = 7]` pre-XORed `bool_chk8_w7_cx` (`210 g/core`), and keeps exact zero-RAM full-`2^32` scalar `find_rch_exact` (`0.0000e+00` structural cap loss).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 150622948689231` (`P1_N_SUB = 8796093022208` sub-windows x `P1_SUB_TRIPLES = 1099511627776` ChaCha20 triples -> `SUB_P1_OUT = 10995116277760` outers/sub-win, `WIN_P1_OUT = 10 * 2^83 = 96714065569170333976494080` independent 148-bit ChaCha20 outers/window, `B_WIN_P1 = 7808875849568497990785862259155` g/win = `80,741.88` g/outer, `B_PRE = 1176195906410131005978188848883196719679659805` g); `R42_G_MACRO = 935017355786063218385149231104` (`K_MACRO = 262144` x `65,536` draws/macro, `B_MACRO_P2_TOT = 1243698935606378` g/macro = `72,392.81` g/draw, `B_ONLINE = 1162880090164616866715123960778063694698381312` g, `target_compressions = 6 * 935017355786063218385149231104` @ `N_42 = 72913`); `top_level_dispatcher = 4655` g; `top_chacha_init = 0` g; `top_chacha_rekey = 2045225` g across `13` HChaCha20 subkey derivations (`1 + floor(ctr_calls / 2^128)`). **256-Bit Counter Non-Wrap Proof:** Total worst-case `chacha20_block_512()` calls across the entire two-phase execution equal `P1_G_WIN * 29014219716237456697825688 + R42_G_MACRO * 262144 = 4370452436766624046847229190547359292904 = 2^131.68 << 2^256` (`124.32` bits below the `2^256` period; zero counter wrap anywhere in Phase 1 or Phase 2).
- **Exhibited C99 Binary & Memory Envelope:** `r42_b31_routeB_v8.c` (`248,485` B, SHA-256 `faed9105f7459d3be37b57913a8a094d4891a7f17a2c46ab63c9416f656232bb`), compiled under `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, `nm -u` EMPTY (`0` external symbols — 100% pure counted RFC 8439 ChaCha20 + HChaCha20!); unified peak **`475,127 B <= 1,048,576 B`** (`573,449 B` spare; `.text = 140,999 B`, `.bss = 326,832 B`, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `6,752 B`, regs `512 B`, fully audited in Table 4.0). Every automatic array uses strictly compile-time literal constant indices (`0` runtime-indexed automatic arrays anywhere).
- **Probability Space (Fresh Algorithmic Coins Input + 256-Bit Non-Wrapping RFC 8439 ChaCha20 + HChaCha20):** For the fixed selected target `sha256-r42-prefix-v1` (`target_config_sha256 = 4b23667e7a7a27c102fbc66e16e7ae806d13c69766389902198ae0bf09548f6f`), the exhibited attack entry point `r42_b31_routeB_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` receives 256 fresh independent uniform random bits as explicit input arguments (`coins0..coins7`). The claimed success probability (`>= 0.39`) is defined over the uniform choice of this fresh 256-bit `coins` input (the track's probability space). At startup, `chacha20_init_coins(coins0..coins7)` stores `coins0..coins7` into `g_rng_root_0..7`, zeroes the 256-bit counter `g_rng_ctr_0..3`, and invokes `chacha20_rekey()` (XChaCha20 HChaCha20) to derive the first 256-bit subkey `g_rng_sub_0..7`. Every 512-bit block in Phase 1 and Phase 2 is produced by `chacha20_block_512()` using `bool_chacha20_20r` (`61,984` gates exact) on `(g_rng_sub_0..7, g_rng_ctr_0, g_rng_ctr_1)` with automatic `chacha20_rekey()` on every `2^128` carry (`2^131.68 << 2^256`, zero counter wrap). Treating the keyed ChaCha20 + HChaCha20 output stream as independent uniform for the Phase-1 and Phase-2 events used is a declared heuristic (`H1-b0-uniform-cv1`); the deterministic organizer-seeded in-sandbox experiments (`hashsmash-public-seed-v1`) serve strictly as reproducibility and reduced-scale diagnostic evidence and do not supply algorithmic randomness.
- **Fresh-Coin Success Probability vs. 99% Panel Confidence (Monotone Truncation, Stochastic Dominance & Le Cam TV Bound):** Conditional on declared H1–H12 over the uniform choice of fresh input `coins0..coins7`, Phase 1 produces `N ~ Bin(P1_G_WIN, p_win)` cores with `lam_true = P1_G_WIN * p_win >= lam_LCB = 70` and retains `K = min(N, 128)` pairwise-distinct cores. Because Phase-2 success `f(k) = Pr(Phase 2 succeeds | K = k)` is strictly non-decreasing in `k`, stochastic dominance `N_true >=_st N_LCB` gives `E[f(min(N_true, 128))] >= E[f(min(N_Pois(lam_LCB), 128))] - d_TV` for ALL `lam_true >= lam_LCB`, with Le Cam TV `d_TV <= lam_LCB^2 / P1_G_WIN = 3.253e-11` and pairwise overlap `Delta_H11 = (70^2 / 2) * 2^-28 = 9.127e-06` included in Table 4.2. After deducting `EPS_CAP_TOTAL = 8e-5` (exact unconditional-sibling budget `1.698e-05 << 8e-5`; `2x` stress `3.395e-05 < 8e-5`), the 99.0% LCBs over the archival 288-core unmodified 42R FIPS-180-4 `25b-CG` `2q-SG` panel (`R_mean = 18.263858`, `F_27|42R = 16467/129531 = 0.127128`) are: `p_os99_288 = 0.420031`, `p_os99_strat = 0.425075`, `p_eb99_trunc = 0.431190`, and single-cohort min LCB `0.410000` (every bound `> 0.410 >> 0.39`).

## 2. Exact Direct Gate Components & `bool_chacha20_20r` + `BitSlice-Unified v6` + `chk8_w7_cx` 2-Input Boolean Circuit Derivations
Every `direct_gate_components` ID in `gate-ledger.json` is listed verbatim below with its complete per-operation 2-input Boolean gate breakdown (`AND`/`XOR`/`OR` = 1 g; `NOT` / constant wire tap / constant bit-shift = 0 g) and exact `3*(dc + wb) + frame` derivation:

- `p1_ctrl_wb_frame_direct` = `150622948689231` * `1356032988284635168228806025203` = `3 * 97953504955476663116114794816 (dc) + 3 * 329438729887300899672562020352 (wb) + 73856283756302479862775579699 (frames)` g/win (`K_f = 1 -> 3 g/call` on all 22 acyclic `dfs_v3_0..21`, `eq15_leaf_v8`, `eq15_leaf_full32`, `W_a=0,W_r=0` on `inc_p1_*_hi` and `phase1_eval_outer`).
- `p1_bool_chacha20_20r` = `150622948689231` * `1798417394891262515958027444992` = `29014219716237456697825688 * (80 * (4 * 154 + 4 * 32) + 16 * 154) = 29014219716237456697825688 * 61,984` g/win (exhibited 2-input combinational RFC 8439 ChaCha20 20-round core + feed-forward).
- `p1_bool_v6_outer_sig` = `150622948689231` * `136173404321391830238903664640` = `96714065569170333976494080 * (15 * 64 [bool_S0_64] + 7 * 64 [bool_S1_64]) = 96714065569170333976494080 * 1,408` g/win.
- `p1_bool_v6_quad` = `150622948689231` * `503922188080722162580776288256` = `3404879649194068666086326272 * (54 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 2 * 3 [snap0] + 28 [pre16_dual] + 6 [qctx] + 2 * 25 [dual_q]) = 3404879649194068666086326272 * 148` g/win (`W_Q = 15 * 226991976612929701385601024 + 14`).
- `p1_bool_v6_pair15` = `150622948689231` * `426947948533868107119709913088` = `3745157443279544799295700992 * (54 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 22 [pre16_chk] + 31 [post15_dual]) = 3745157443279544799295700992 * 114` g/win (`W_P15 = 15 * 249677162885294776932892672 + 14`).
- `p1_bool_v6_pair16` = `150622948689231` * `718521363430032383069061644288` = `5362099727089793903500460032 * (54 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 3 [snap0] + 28 [pre16_dual] + 5 [p16ctx] + 2 * 20 [chk1_p16]) = 5362099727089793903500460032 * 134` g/win (`W_P16 = 15 * 357473315139311383879876608 + 14`).
- `p1_bool_v6_ex1` = `150622948689231` * `734115784642615460549634293760` = `6991578901358242481425088512 * (54 [slice1_carry] + 1 [lfsr4] + 3 [eq4_1] + 22 [pre16_chk] + 25 [post15_chk1]) = 6991578901358242481425088512 * 105` g/win (`W_EX1 = 15 * 466105260090541289074851840 + 14`).
- `p1_bool_v6_inc_hi` = `150622948689231` * `55336374345096453382016598016` = `226991976612929701385601024 * 25 [inc14] + 249677162885294776932892672 * 43 [inc23] + 357473315139311383879876608 * 45 [inc24] + 466105260090541289074851840 * 49 [inc26]` g/win (1/15 LFSR wraps, strictly > B_det).
- `p1_bool_v6_leaf_lo11` = `150622948689231` * `13835157359350877846356623360` = `6291567694111358729584640 * (2 * 64 [bool_S0_64] + 2 * 64 [bool_S1_64] + 1,943 [bool_chk_f14_lo11_8pfx]) = 6291567694111358729584640 * 2,199` g/win.
- `p2_ctrl_wb_frame_direct` = `935017355786063218385149231104` * `4848079275318` = `3 * 136022097926 (dc) + 3 * 1474713682176 (wb) + 15871935012 (frames)` g/macro.
- `p2_bool_chacha20_20r` = `935017355786063218385149231104` * `16248733696` = `262144 * 61,984` g/macro (1x `bool_chacha20_20r` per 65,536-draw sub-window).
- `p2_bool_a3_sweep` = `935017355786063218385149231104` * `580868556980224` = `17179869184 * (22x K42 [1306] + 4 * 108 [u16] + 22 * 54 [s1_54] + 9 * 61 [s0_61] + 26 * 64 [S0_64] + 26 * 64 [S1_64] + 16 * 1680 [chk8_w7_cx] + 128 [pack128_any]) = 17179869184 * 33811` g/macro.
- `top_chacha_rekey_direct` = `13` * `94890` = `13 * (3 * 12 [dc] + 3 * 31616 [wb] + 6 [frame K_f=2])` gates (startup + every `2^128` counter carry).
- `top_level_dispatcher` = `4655` gates — exact gate-by-gate lowering of every statement in `r42_b31_routeB_v8_attack()` and one-time outer boundary init/exit (Table 2.2 below).

### Table 2.2: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`4,655` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3` / Stock Caps) | Gates |
|---|---|---:|
| `r42_b31_routeB_v8_attack(): chacha20_init_coins(coins0..7)` | `K_f=1, W_a=256, W_r=0` call-frame (`3`) + `dc=0` (`0`) + `wb=512` (`1536`) | `1539` |
| `r42_b31_routeB_v8_attack(): g_ncores = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r42_b31_routeB_v8_attack(): g_r42_found = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r42_b31_routeB_v8_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call-frame (`3*1*32 + 3*1`) | `99` |
| `r42_b31_routeB_v8_attack(): if (!ret_p1) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r42_b31_routeB_v8_attack(): return phase2_online_r42()` | `K_f=1, W_r=32` frame (`99`) + `dc=1 (3) + wb=32 (96)` | `198` |
| `phase1_collect_routeB_cores(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores > 0u) ? 1u : 0u` | `int32_ucompare (125) + int32_select (96) + wb=32 (96) + dc=1 (3)` | `320` |
| `phase2_online_r42(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase2_online_r42(): final while exit compare` | `2*int64_ucompare (506) + int64_equal (127) + dc=2 (6)` | `639` |
| `phase2_online_r42(): return 0u` | `dc=1 (3) + wb=32 (96)` | `99` |
| **Total `top_level_dispatcher`** | `1539+96+96+99+162+198+384+639+320+384+639+99 = 4655` | **`4655`** |

### Table 2.2B: One-Time `chacha20_init_coins` & Periodic `chacha20_rekey` (`13` Calls) Stock Caps
| Ledger Category | Calls | Ops / Call | Unit Cap (g) | Total Gates |
|---|---:|---:|---:|---:|
| `top_chacha_rekey_int32_add` | `13` | `330` | `154` | `660660` |
| `top_chacha_rekey_int32_ucompare` | `13` | `11` | `125` | `17875` |
| `top_chacha_rekey_int32_xor` | `13` | `320` | `32` | `133120` |

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering (`bool_chacha20_20r` + `BitSlice-Unified v6` + `chk8_w7_cx`, Verified 1,000/1,000 Bit-Exact in `kat_r42_v8_prod.c` & Live Python KAT)
| Circuit ID / Primitive | Sub-Operation (from Exhibited C99 Body) | Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT` = 0 g) | Gates |
|---|---|---|---:|
| `bool_chacha20_20r` (`p1/p2_bool_chacha20_20r`) | RFC 8439 ChaCha20 10 double-rounds (80 QR) + 16-word feed-forward | `80 * (4 * 154 [add32] + 4 * 32 [xor32]) + 16 * 154 = 59,520 + 2,464` | **`61,984`** |
| `bool_unpack_r42_outer_0..9` (`D1_triple_loop`) | Compile-time bit wire-routing of 10 disjoint 148-bit outers from 48 ChaCha20 words | Pure compile-time wire-tap routing (0 gates, 0 varshifts) | **`0`** |
| `bool_pre16_chk_b` (`p1_bool_v6_pair15/ex1`) | Sum-only single `u16` half-tree + exports `x0..x5` at `[24..29]` | `8*XOR + 2*AND + 4*XOR + 2*AND + 6*(AND/XOR)` | **`22`** |
| `bool_pre16_chk_dual_b` (`p1_bool_v6_quad/pair16`) | Sum-only BOTH `u16=0/1` half-trees + exports `x0..x5` at `[24..29]` | `4*XOR + 4*(AND/XOR) + 6*XOR + 4*(AND/XOR) + 10*(mR/mL/cR/cL)` | **`28`** |
| `bool_post15_qctx_b` / `bool_post15_chk_dual_q_b` | Hoisted quad context (`6 g`) + dual-`u15` check (`25 g`) | `6*XOR` / `10*XOR + 8*(maj/ch) + 5*(bok0/1) + 2*(q1)` | **`6 / 25`** |
| `bool_post15_p16ctx_b` / `bool_post15_chk1_p16_b` | Hoisted pair16 context (`5 g`) + single-`u15` check (`20 g`) | `5*XOR` / `7*XOR + 8*(maj/ch) + 5*(bok)` | **`5 / 20`** |
| `bool_post15_chk1_b` / `bool_post15_chk_dual_pack_b` | Unhoisted single (`25 g`) / dual (`31 g`) `u15` check | `12*XOR + 8*(maj/ch) + 5*XOR` / `+6` | **`25 / 31`** |
| `bool_slice1_carry_b` (`p1_bool_v6_*`) | Lazy 15-bit carry update (`BOR3_K` / `ADD3_K` + `bok==1` `ka/kl` carry-save) | `6*BOR3(18) + 2*BOR3_K(6) + 2*ADD3_K(6) + 2*ADD3(6) + 18*(c0,c1,c2)` | **`54`** |
| `bool_chk_f14_lo11_8pfx` (`p1_bool_v6_leaf_lo11`) | 8-prefix 11-bit MSB-split `F_14` prefilter (`{0x479..0x6fc}`, 1/256 pass) | 2-branch `b=0..1`, 4-branch `b=2..6`, 8-branch `b=7..10` + 7-OR | **`1,943`** |
| `bool_lfsr4` / `bool_eq4_1` / `bool_snap0` | 4-bit LFSR (`1 g`) / wrap check (`3 g`) / pivot snap (`<=3 g`) | `1 XOR` / `2 OR + 1 AND` / `<= 3 XOR` | **`1 / 3 / 3`** |
| `bool_inc14/23/24/26` (`p1_bool_v6_inc_hi`) | Non-wrapping `> B_det` half-adder ripple counters (1/15 LFSR wraps) | `2*n - 3` for `n in {14, 23, 24, 26}` | **`25 / 43 / 45 / 49`** |
| `bool_add_const32_k` (`p2_bool_a3_sweep`, 22x) | Compile-time constant adders `x + K42[r]` | `sum(2*(31-ctz(K))-1)` across 22 fixed `K42[19,21..41]` | **`1306`** |
| `bool_add_u32_u16` (`p2_bool_a3_sweep`, 4x) | `u32 + (u16 << 0)` half/full-adder chain | `15*FA(75) + 16*HA(32) + XOR(1)` | **`108`** |
| `bool_s1_54` / `bool_s0_61` / `bool_S0_64` / `bool_S1_64` | Wire-rotation XOR chains (`s1`, `s0`, `Sigma0`, `Sigma1`) | `54 / 61 / 64 / 64` 2-input `XOR` gates | **`54 / 61 / 64 / 64`** |
| `bool_chk8_w7_cx` (`p2_bool_a3_sweep`, 16x) + `bool_pack128_any` | 128 cores x pre-XORed `cx=c7^vf` 31b check (`210 g/core`) + 128b OR-gate (`128 g`) | `16 * 1,680 + 128 = 27,008` g across 128 cores | **`1,680 / 128`** |

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58 `N+1`, Class-77/78 Disjoint)
### Table 3.1: Phase-1 Per-`10 * 2^83`-Outer Window Breakdown (`P1_N_SUB = 8,796,093,022,208` Sub-Windows x `P1_SUB_TRIPLES = 1,099,511,627,776` ChaCha20 Triples, `B_WIN_P1 = 7808875849568497990785862259155` g/win = `80,741.88` g/outer)
| Row ID | Max Execs / Win | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `16` | `2048` | `0` | `14440` |
| `D0_p1_sub_loop` | `8796093022208` | `5` | `1024` | `0` | `32958960554213376` |
| `D0a_p1_chacha20_512` | `29014219716237456697825688` | `2` | `768` | `61984` | `1916650340234930152001667123592` |
| `D1_triple_loop` | `9671406556917033397649408` | `92` | `2048` | `0` | `237307302687073248478123524096` |
| `D1_eval_outer` | `96714065569170333976494080` | `0` | `1440` | `1408` | `2348991224544009071621088215040` |
| `D2_v6_quad` | `3404879649194068666086326272` | `11` | `10` | `148` | `718429605979948488544214843392` |
| `D2_v6_pair15` | `3745157443279544799295700992` | `5` | `6` | `114` | `550538144162093085496468045824` |
| `D2_v6_pair16` | `5362099727089793903500460032` | `5` | `6` | `134` | `895470654423995581884576825344` |
| `D2_v6_ex1` | `6991578901358242481425088512` | `2` | `4` | `105` | `859964204867063825215285886976` |
| `D2_v6_inc_hi14` | `226991976612929701385601024` | `0` | `14` | `25` | `15208462433066289992835268608` |
| `D2_v6_inc_hi23` | `249677162885294776932892672` | `0` | `23` | `43` | `27963842243153015016483979264` |
| `D2_v6_inc_hi24` | `357473315139311383879876608` | `0` | `24` | `45` | `41824377871299431913945563136` |
| `D2_v6_inc_hi26` | `466105260090541289074851840` | `0` | `26` | `49` | `59195368031498743712506183680` |
| `D3a_eq15_lo11` | `6291567694111358729584640` | `4` | `256` | `2199` | `53610448321522887734790717440` |
| `D3b_f14_full32` | `26814321834376969584640` | `44` | `1760` | `0` | `1510397120286785942763601920` |
| `D5_close_eq13` | `45486356504877464` | `4194368` | `8389632` | `0` | `5283748092344150965886471088` |
| `D6_ext12_r12` | `1126999418470400` | `4194368` | `8388608` | `0` | `122545174568429260321587200` |
| `D7_rch_exact_r11_10` | `351843720888320` | `17180000272` | `412321054976` | `0` | `2945259409781394464875479040` |
| `D8_s3_r8_f7_ver` | `12842295812423680` | `80000` | `160000` | `0` | `3640215527969716699136000` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`K_f = 1` on all 22 `dfs_v3_0..21`, `W_a=0,W_r=0` on `phase1_eval_outer` & `inc_p1_*_hi`)
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_v3_0..21 (K_f=1 each)` | `1` | `128` | `0` | `12512136819563407368882487296` | `3` | `37536410458690222106647461888` |
| `inc_p1_q_hi` | `6` | `0` | `0` | `226991976612929701385601024` | `18` | `4085855579032734624940818432` |
| `inc_p1_p15_hi` | `7` | `0` | `0` | `249677162885294776932892672` | `21` | `5243220420591190315590746112` |
| `inc_p1_p16_hi` | `9` | `0` | `0` | `357473315139311383879876608` | `27` | `9651779508761407364756668416` |
| `inc_p1_ex1_hi` | `10` | `0` | `0` | `466105260090541289074851840` | `30` | `13983157802716238672245555200` |
| `eq15_leaf_v8` | `1` | `64` | `0` | `6291567694111358729584640` | `3` | `18874703082334076188753920` |
| `eq15_leaf_full32` | `1` | `0` | `0` | `26814321834376969584640` | `3` | `80442965503130908753920` |
| `phase1_eval_outer` | `10` | `0` | `0` | `96714065569170333976494080` | `30` | `2901421967075110019294822400` |
| `phase1_run_subwindow` | `1` | `0` | `0` | `8796093022208` | `3` | `26388279066624` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `186357602600482970008` | `1446` | `269473093360298374631568` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `46613355923347864` | `1926` | `89777323508367986064` |
| `find_rch_exact` | `2` | `288` | `96` | `351843720888320` | `1446` | `508766020404510720` |
| `verify_phase1_core_r42` | `1` | `128` | `288` | `11258999068426240` | `867` | `9761552192325550080` |
| `phase1_close_f14_survivor` | `1` | `0` | `32` | `45486356504877464` | `99` | `4503149293982868936` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `chacha20_block_512` | `5` | `0` | `0` | `29014219716237456697825688` | `15` | `435213295743561850467385320` |

### Table 3.3: Phase-1 Stock Integer & Addressed-Memory Caps (Per `10 * 2^83`-Outer Window)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `2539681222702281028332263664` | `154` | `391110908296151278363168604256` |
| `p1_int32_and` | `2618897407847591814497218528` | `32` | `83804717051122938063910992896` |
| `p1_int32_equal` | `6645035366357856809484304` | `63` | `418637228080544978997511152` |
| `p1_int32_or` | `707012361123789655900366336` | `32` | `22624395555961268988811722752` |
| `p1_int32_select` | `2108685354910322003854592` | `96` | `202433794071390912370040832` |
| `p1_int32_subtract` | `6391841016869476840954396608` | `154` | `984343516597899433506977077632` |
| `p1_int32_ucompare` | `2691193253577120351564352` | `125` | `336399156697140043945544000` |
| `p1_int32_xor` | `5372483327978449978716477392` | `32` | `171919466495310399318927276544` |
| `p1_int64_add` | `696368273248689877834471828` | `314` | `218659637800088621640024153992` |
| `p1_int64_and` | `58076172336406259337211440` | `64` | `3716875029530000597581532160` |
| `p1_int64_equal` | `87238360917386165666755324` | `127` | `11079271836508043039677926148` |
| `p1_int64_or` | `65632389022062588249600` | `64` | `4200472897412005647974400` |
| `p1_int64_select` | `47731412303956394428416` | `192` | `9164431162359627730255872` |
| `p1_int64_ucompare` | `686697053156728680817976932` | `253` | `173734354448652356246948163796` |
| `p1_mem_r1_ab5` | `205476732998778880000` | `93` | `19109336168886435840000` |
| `p1_mem_r1_ab7` | `205476732998778880000` | `381` | `78286635272534753280000` |
| `p1_mem_r32_ab13` | `186348180225369145344` | `786336` | `146532282645695872273219584` |
| `p1_mem_r32_ab4` | `51369183249694720000` | `1440` | `73971623879560396800000` |
| `p1_mem_r32_ab5` | `205476732998778880000` | `2976` | `611498757404365946880000` |
| `p1_mem_r32_ab7` | `51369183249694720000` | `12192` | `626293082180278026240000` |
| `p1_mem_r64_ab6` | `195513661684212580325680` | `12096` | `2364933251732235371619425280` |
| `p1_mem_r64_ab7` | `3287627727980462080` | `24384` | `80165514519075587358720` |
| `p1_mem_r8_ab4` | `205476732998778880000` | `360` | `73971623879560396800000` |
| `p1_mem_r8_ab6` | `195510585202721639366656` | `1512` | `295612004826515118722383872` |
| `p1_mem_w1_ab5` | `51369183249694720000` | `158` | `8116330953451765760000` |
| `p1_mem_w1_ab7` | `205476732998778880000` | `638` | `131094155653220925440000` |
| `p1_mem_w32_ab13` | `186348180225369145344` | `802814` | `149602927959449505050198016` |
| `p1_mem_w32_ab4` | `51369183249694720000` | `1566` | `80444140969021931520000` |
| `p1_mem_w32_ab5` | `51369183249694720000` | `3134` | `160991020304543252480000` |
| `p1_mem_w32_ab7` | `51369183249694720000` | `12542` | `644272296317671178240000` |
| `p1_mem_w64_ab6` | `3076481490940959024` | `12414` | `38191441228541065323936` |
| `p1_mem_w64_ab7` | `1643813863990231040` | `24830` | `40815898242877436723200` |
| `p1_mem_w8_ab4` | `102738366499389440000` | `414` | `42533683730747228160000` |
| `p1_mem_w8_ab6` | `391021217018799202081176` | `1662` | `649877262685244273858914512` |

### Table 3.3B: Exact 1-to-1 Phase-1 & Phase-2 Addressed-Memory Bank-to-Row Mapping (Class-73 Complete Bank Coverage)
| Static `.bss` Bank & Function | Geometry `(w, ab)` | Exact Ledger Row(s) |
|---|---|---|
| `g_s3_dp[128]`, `g_s3_valid[128]` (`scan_ch_s0_all`) | `w = 1, ab = 7` | `p1_mem_r1_ab7`, `p1_mem_w1_ab7` |
| `g_s3_chd/s0L_b/s0R_b/dw_hi/k_lo[16]` (`scan_ch_s0_all`) | `w = 8, ab = 4` | `p1_mem_r8_ab4`, `p1_mem_w8_ab4` |
| `g_f7_piv_m[32]` (`count_f7_t2p8`) | `w = 32, ab = 5` | `p1_mem_r32_ab5`, `p1_mem_w32_ab5` |
| `g_f7_piv_v[32]` (`count_f7_t2p8`) | `w = 1, ab = 5` | `p1_mem_r1_ab5`, `p1_mem_w1_ab5` |
| `g_s3_w9[16]`, `g_s3_w8[16]` (`phase1_close_f14_survivor`) | `w = 32, ab = 4` | `p1_mem_r32_ab4`, `p1_mem_w32_ab4` |
| `g_r12_buf[8192]`, `g_r13_buf[4096]` (`phase1_close_f14_survivor`) | `w = 32, ab = 13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `g_c_KEY[128]` (`phase1_close_f14_survivor` Phase-1 dedup) | `w = 64, ab = 7` | `p1_mem_r64_ab7`, `p1_mem_w64_ab7` |
| `g_c_CV1_0..7[128]`, `g_c_S6_0`..`g_c_S6_7[128]`, `g_c_L17_0`, `g_c_L17_1`, `g_c_L17_2`, `g_c_L17_3`, `g_c_L17_4`, `g_c_L17_5`, `g_c_L17_6`, `g_c_L17_7`, `g_c_WL_6`..`g_c_WL_15[128]`, `g_c_WR_8`..`g_c_WR_10[128]`, `g_c_W16`, `g_c_A42`, `g_c_MF`, `g_c_VF`, `g_c_C7`, `g_c_CX`, `g_c_C6B`, `g_c_C7B`, `g_c_CGIV`, `g_c_CH54B`, `g_c_CH54X`, `g_c_DW7`, `g_c_M54B`, `g_c_M54X`, `g_r42_out_m0[128]`, `g_r42_out_m1[128]` | `w = 32, ab = 7` | `p1_mem_r32_ab7`, `p1_mem_w32_ab7`, `p2_mem_r32_ab7`, `p2_mem_w32_ab7` |
| `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `g_s3_stk_acc`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_union` | `w = 64/8, ab = 6` | `p1_mem_{r,w}64_ab6`, `p1_mem_{r,w}8_ab6` |

### Table 3.4: Phase-2 Per-Macro-Window Breakdown (`M_max = 128 [ab = 7]`, `K_MACRO = 262144`, `B_MACRO_P2_TOT = 1243698935606378` g/macro, Disjoint Class-78 Partition)
| Row ID | Max Execs / Macro | `dc`/exec | `wb` bits/exec | Boolean g/exec | Total Row Gates / Macro |
|---|---:|---:|---:|---:|---:|
| `A1_macro_win_ctrl` | `1` | `1048582` | `33554688` | `0` | `180196704` |
| `A2_s15_hoist_preload` | `262144` | `1` | `3840` | `0` | `1239275536384` |
| `A2a_p2_chacha20_512` | `262144` | `2` | `768` | `61984` | `17316970496` |
| `A3_sweep_r15_41` | `17179869184` | `3` | `64` | `33811` | `1209308171730944` |
| `A4a_w7_loop_scan` | `160000000` | `516` | `288` | `0` | `15920800000000` |
| `A4b_w7_f67_verify` | `160000000` | `12` | `2048` | `0` | `17184320000000` |
| `A4c_confirm_bridge` | `20480` | `32` | `9792` | `0` | `12998799360` |

### Table 3.5: Phase-2 `LOCAL_NOINLINE` Call-Frame Accounting
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Macro | Gates / Call | Total Frame Gates / Macro |
|---|---:|---:|---:|---:|---:|---:|
| `compress42_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r42` | `1` | `800` | `32` | `20480` | `99` | `2027520` |
| `check_w7_hits_r42` | `1` | `928` | `32` | `160000000` | `99` | `15840000000` |
| `run_window_r42` | `1` | `0` | `32` | `262144` | `99` | `25952256` |
| `chacha20_block_512` | `5` | `0` | `0` | `262144` | `15` | `3932160` |

### Table 3.6: Phase-2 Stock Integer & Addressed-Memory Caps (Per Macro-Window)
| Ledger Category | Per-Macro Count | Unit Cap (g) | Per-Macro Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `3510754920580` | `154` | `540656257769320` |
| `p2_int32_and` | `893687025664` | `32` | `28597984821248` |
| `p2_int32_equal` | `320000000` | `63` | `20160000000` |
| `p2_int32_not_equal` | `20480204800` | `63` | `1290252902400` |
| `p2_int32_or` | `17189056512` | `32` | `550049808384` |
| `p2_int32_select` | `20480000000` | `96` | `1966080000000` |
| `p2_int32_subtract` | `800860160` | `154` | `123332464640` |
| `p2_int32_ucompare` | `79420676226` | `125` | `9927584528250` |
| `p2_int32_xor` | `1771199361024` | `32` | `56678379552768` |
| `p2_int64_add` | `1048578` | `314` | `329253492` |
| `p2_int64_and` | `20480524288` | `64` | `1310753554432` |
| `p2_int64_equal` | `786434` | `127` | `99877118` |
| `p2_int64_ucompare` | `2` | `253` | `506` |
| `p2_mem_r32_ab7` | `1381298176` | `12192` | `16840787361792` |
| `p2_mem_r8_ab7` | `1310720` | `3048` | `3995074560` |
| `p2_mem_w32_ab7` | `256` | `12542` | `3210752` |
| `target_compressions` (`compress42_reg`, disjoint Class-78 partition) | `6` per macro (`6 * 935017355786063218385149231104`) | `72913` | `437478` |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Uncapped Per-Outer `B_det` H8 / H10 Enumeration
- **Auditable Compiled ELF (`gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r42_b31_routeB_v8.c -o r42_v8.o`):** `.text = 140999` B, `.bss = 326832` B (exact static declaration sum `325776` B across `90` static globals + alignment padding `1056` B), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak stack `6752` B, architectural registers `512` B -> **total `475127` B `<= 1,048,576` B (`573449` B headroom)**. Undefined symbols (`nm -u`): EMPTY (`0` external symbols).

### Table 4.0: Complete Per-Bank `.bss` & Per-Function `.su` Stack Breakdown (Directly Auditable Against Exhibited C99)
| Component | Exact Count / Geometry | Bytes |
|---|---|---:|
| Static `.bss` bank group (`43` arrays x `128` elems x `32` B) | `43 * 4096` B | `176128` |
| Static `.bss` bank group (`1` arrays x `4096` elems x `32` B) | `1 * 131072` B | `131072` |
| Static `.bss` bank group (`6` arrays x `64` elems x `32` B) | `6 * 2048` B | `12288` |
| Static `.bss` bank group (`3` arrays x `32` elems x `32` B) | `3 * 1024` B | `3072` |
| Static `.bss` bank group (`6` arrays x `16` elems x `32` B) | `6 * 512` B | `3072` |
| Static `.bss` bank group (`26` arrays x `1` elems x `4` B) | `26 * 4` B | `104` |
| Static `.bss` bank group (`5` arrays x `1` elems x `8` B) | `5 * 8` B | `40` |
| `.bss` alignment padding (`326832 - 325776`) | 32-byte bank alignment | `1056` |
| `.text` compiled code + `.note.gnu.property` (`32` B) | `gcc -Os -ffreestanding` | `141031` |
| Peak call-graph stack + `512` B margin + `512` B regs (top `.su`: `run_window_r42=2016`, `phase1_close_f14_survivor=904`, `eq15_leaf_v8=824`, `confirm_candidate_r42=544`, `eq15_leaf_full32=320`, `dfs_v3_12=272`, `dfs_v3_18=256`, `dfs_v3_15=256`) | Exact `.su` max path | `7264` |
| **Unified Peak RAM (`memory_log2_bytes = 20`)** | **`573449` B below `1,048,576` B** | **`475127`** |

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 10 * 2^40 = 10,995,116,277,760` Outers) Exact Uncapped `B_det` Geometry & Native `31,457,280`-Outer Per-Outer `ChaCha20` H8 Census
Inside `phase1_run_subwindow()`, the 6 early `u64` counters and 4 LFSRs reset once per sub-window (`SUB_P1_OUT = 10,995,116,277,760` outers); an early cap trip in any earlier sub-window `s < s*` exits only sub-window `s` and never aborts `s*` (monotonically reducing earlier downstream siblings). Conditioning on `T = t*` being the **first** hitting outer conditions strictly earlier siblings `t < t*` on `H_t^c` (`q = Pr(H_t) <= 2^-100`), inflating each earlier sibling mean/variance by at most `1 / (1 - q)` while preserving mutual independence across `t < t*`. Thus `W_eff_sub = (W_cap - 1) + ceil(B_det/s)` (scaled by `P1_N_SUB = 8,796,093,022,208` per full window) is an exact deterministic ledger upper bound, and Level-1 cap-loss is bounded by First-Hit `(1 - q)^-1` `10x`-var Chebyshev (`sum = 1.618e-06`).
| Counter | Sub-Window Macro | Stride | Exact `B_det` | Mean / Outer | SD / Outer | Max Obs | `P1_SUB_CAP` | `W_eff` / Sub-Win | First-Hit Cheb (`10x Var`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `quad` | `P1_SUB_CAP_Q_HI` | `15` | `139557` | `34.993781` | `48.406813` | `4434` | `25806000000000` | `25806000009303` (`387090000139559` calls) | `6.777e-08` |
| `pair15` | `P1_SUB_CAP_P15_HI` | `15` | `106496016` | `38.492199` | `74.536481` | `9707` | `28385000000000` | `28385007099734` (`425775106496024` calls) | `1.583e-07` |
| `pair16` | `P1_SUB_CAP_P16_HI` | `15` | `161520768` | `55.111148` | `84.643877` | `8472` | `40640000000000` | `40640010768051` (`609600161520779` calls) | `8.854e-08` |
| `ex1` | `P1_SUB_CAP_EX1_HI` | `15` | `495976576` | `71.857246` | `144.711434` | `13854` | `52990000000000` | `52990033065105` (`794850495976589` calls) | `1.741e-07` |
| `eq15` | `P1_SUB_CAP_EQ15` | `1` | `268435456` | `0.062045` | `1.406783` | `1024` | `715000000000` | `715268435455` (`715268435455` calls) | `4.588e-07` |
| `f14_lo11` | `P1_SUB_CAP_F14_LO11` | `1` | `268435456` | `0.000203` | `0.026489` | `32` | `2780000000` | `3048435455` (`3048435455` calls) | `6.706e-07` |

### Table 4.2: Complete Per-Cap Quantitative `H10` & Phase-2 Cap-Loss Derivation (100% Whole-Hitting-Outer `B_det` at EVERY Early & Downstream Cap + First-Hit `(1 - q)^-1` Conditioning)
**Exact Whole-Hitting-Outer Downstream `B_det` Geometry & First-Hit Lemma:** Every full window runs `P1_N_SUB = 2^43 = 8,796,093,022,208` sub-windows totaling `WIN_P1_OUT = 10 * 2^83 = 96,714,065,569,170,333,976,494,080` independent uniform 148-bit ChaCha20 outers. Inside any single outer `t*`, `eq15_leaf_v8` executes at most `2^28` times (`B_det(F14) = 2^28`); each `phase1_close_f14_survivor()` runs `i13 < n13 <= P1_OUT_CAP_HOST = 4,096 = 2^12` (`B_det(EQ12) = 2^40`); each `i13` runs `i12 < n12 <= P1_OUT_CAP_R12 = 32 = 2^5` (`B_det(R11) = 2^45`); `N_S3 <= N_R10 <= N_R11` (`B_det(R10) = B_det(S3) = 2^45`); `j9 < P1_S3_ROOT_CAP(8)` gives `N_R8 <= 8 * N_S3 <= 8 * N_R11` (`B_det(R8) = 2^48`); and `j8 < P1_S3_ROOT_CAP(8)` gives `N_F7 <= 8 * N_R8 <= 64 * N_R11` (`B_det(F7) = 2^51`). Because every downstream check in `r42_b31_routeB_v8.c` is a strict pre-increment guard (`g_p1_n_f14 < P1_CAP_F14`, `g_win_n_eq12 < P1_CAP_EQ12`, `g_win_n_r11 < P1_CAP_R11`, `g_win_n_r10 < P1_CAP_R10`, `g_win_n_s3 < P1_CAP_S3`, `g_win_n_r8 < P1_CAP_R8`, `g_win_n_f7 < P1_CAP_F7`), reserving full `B_det` at EVERY downstream cap guarantees that NO downstream cap comparison can fire inside the first hitting outer `t*` whenever preceding siblings `S_{-t*} = sum_{t < t*} X_t` satisfy `S_{-t*} <= C - B_det = C_rem` (and early sub-window trips in `s < s*` only decrease `S_{-t*}`). Setting `P1_CAP_R10 = P1_CAP_S3 = P1_CAP_R11`, `P1_CAP_R8 = 8 * P1_CAP_R11`, and `P1_CAP_F7 = 64 * P1_CAP_R11` makes all four child caps pathwise non-binding (`0.00e+00`) whenever `R11` holds.
**Explicit H4 Stage-Factor Derivation of Downstream First-Moment Sibling Rates (Score-Critical Premise Declared in `claim.json` `H10`):** The 31.46M-outer census directly measures Level-1 `eq15` (`0.062045 ~= 2^-4`); the rare downstream per-outer sibling expectations below are derived analytically from `H4` conditional stage factors (derived analytically from `H4` conditional stage factors rather than direct 31.46M-outer census sampling) as score-critical `H4`-derived first-moment upper bounds under `H10`: (1) `E[eq15 / outer] = 2^28 * 2^-32 = 2^-4`; (2) `E[F14 / outer] = 2^-4 * (32 * 2^-32) = 2^-31`, giving `mu_sib(F14) = (WIN_P1_OUT - 1) * 2^-31 = 4.503600e+16`; (3) `E[EQ12 / outer] <= 2^-31 * 2^-10.755 = 2^-41.755`, giving `mu_sib(EQ12) <= 2.606047e+13`; (4) `E[R11 / outer] <= 2^-41.755 * 2^-14.953 = 2^-56.708`, giving `mu_sib(R11) <= 8.216382e+08`. Because every sibling `X_t` is pathwise bounded in `[0, B_det]` and independent across `t < t*` conditioned on `H_t^c` (`q <= 2^-100`), `Var(X_t | H_t^c) <= B_det * E[X_t] / (1 - q)` holds unconditionally with ZERO second-moment heuristic, giving bounded First-Hit Bernstein `< 1e-3600` on `F14`, `< 1e-600` on `EQ12`, and pure First-Hit Markov `<= mu_sib(R11) / (2^47 * (1 - q)) = 5.838e-06` on `R11`. Total upper-bound cap-loss budget is **`1.698e-05 << EPS_CAP_TOTAL = 8.000e-05`** (`2x` stress `3.395e-05 < 8.000e-05`).

| C99 Enforced Cap Constant | Exact Limit (`B_det + C_rem`) | Ledger Row(s) | Exact Whole-Outer `B_det` & First-Hit `(1 - q)^-1` Sibling Bound | Analytic Tail | `2x` Stress Tail | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_SUB_CAP_{Q,P15,P16,EX1}_HI`, `EQ15`, `F14_LO11` | Table 4.1 (`u64` / sub-win) | `D2_v6_*`, `D3a/D3b` | `31,457,280`-outer per-outer ChaCha20 uncapped census + full `B_det` reserve; `10x`-var First-Hit `(1-q)^-1` Chebyshev across `SUB_P1_OUT - 1` siblings | `1.618e-06` | `3.236e-06` | `H8` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F14` | `45,486,356,504,877,464` (`2^28 + 45,486,356,236,442,008`) | `D5_close_eq13` (`p1_mem_*`) | Full `B_det = 2^28` reserved for `t*`; bounded `[0, 2^28]` First-Hit Bernstein on `mu_sib = 4.504e+16` (`expo = 8360.7`) | `0.000e+00` | `0.000e+00` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ12` | `1,126,999,418,470,400` (`2^40 + 2^50`) | `D6_ext12_r12` (`p1_mem_*`) | Full `B_det = 2^40` reserved for `t*`; bounded `[0, 2^40]` First-Hit Bernstein on H4-derived `mu_sib <= 2.606e+13` (`expo = 1400.9`) | `0.000e+00` | `0.000e+00` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R11` | `175,921,860,444,160` (`2^45 + 2^47`) | `D7_rch_exact_r11_10` | Full `B_det = 2^45` reserved for `t*`; First-Hit Markov on H4-derived `mu_sib <= 8.216e+08`: `mu_sib / (2^47 * (1 - q)) = 5.838e-06` | `5.838e-06` | `1.168e-05` | `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R10` / `S3` / `R8` / `F7` | `175,921,860,444,160` / `175,921,860,444,160` / `1,407,374,883,553,280` / `11,258,999,068,426,240` | `D7/D8` | Pathwise `N_S3 <= N_R10 <= N_R11` (`1 * P1_CAP_R11`), `N_R8 <= 8 * N_R11` (`8 * P1_CAP_R11`), `N_F7 <= 64 * N_R11` (`64 * P1_CAP_R11`): strictly non-binding whenever `R11` holds | `0.00e+00` | `0.00e+00` | Structural zero |
| `find_rch_exact` (`r = 11, 10`, `6` calls/win) | Full `2^32` scalar enum | `D7_rch_exact_r11_10` | Exact zero-RAM `65,536 x 65,536` scalar enumeration across all `w in [0, 2^32 - 1]`; zero DFS cap, zero RAM | `0.0000e+00` | `0.0000e+00` | Structural zero |
| `P1_D_MAX_HOST / OUT_CAP_R12` | `65,536 / 32` | `D5/D6` (`bitwave_lsb_exists`) | Exact degree & per-parent multi-root cap `32`, matched 1-to-1 by 500M `c32_eb99_b = 15.285862 b` inside `H4` | Charged in `H4` | Charged in `H4` | Charged in `H4` |
| `P1_OUT_CAP_HOST / DFS_ITERS` | `4,096 / 4,194,304` | `D5/D6` (`extract_lsbeq_fiber`) | Dependence-free Markov conditioned on hitting `eq13` parent: `<= 3.725e-09` | `3.725e-09` | `7.450e-09` | `H10` (`EPS_CAP_TOTAL`) |
| `R42_MAX_CORES` (Monotone Truncation + Le Cam) | `128` (`ab=7`) | `phase1_collect_routeB_cores` | Monotone Truncation + Le Cam TV bound at fixed `lam_LCB = 70`: `d_TV <= 70^2 / P1_G_WIN = 3.253e-11` | `3.253e-11` | `6.506e-11` | `H11` (`EPS_CAP_TOTAL`) |
| `H11` shared-draw overlap | `M <= 128` | `phase2_online_r42` | 2nd-order Bonferroni pairwise overlap `(70^2 / 2) * 2^-28 = 9.127e-06` | `9.127e-06` | `1.825e-05` | `H11` (`EPS_CAP_TOTAL`) |
| `R42_CAP_W7_MACRO` / `F67` / `G1` | `160M / 20,480 / 3` | `A4a/b/c`, `target_compressions` | Pairwise-`H1` Chebyshev/Markov across `K_MACRO = 262144` x `65,536` draws (`<= 3.900e-07`) | `3.900e-07` | `7.800e-07` | `H7` (`EPS_CAP_TOTAL`) |
| **UPPER-BOUND CAP-LOSS BUDGET** | **All Caps** | **All P1 + P2 Caps** | **Exact unconditional-sibling budget `= 1.698e-05 << 8.000e-05` (`2x` stress `3.395e-05 < 8.000e-05`, zero size-bias assumption!)** | **`1.698e-05`** | **`3.395e-05`** | **`<< EPS_CAP_TOTAL = 8.000e-05`** |

## 5. `25b-CG` Floating-`W[17]` `2q-SG` 288-Core Panel, H4 Transfer Law & Non-Negative Sensitivity Tables
- **Pre-Committed Archival 288-Core (`3 x 96`) `DEN = 2^37` Unmodified 42-Round FIPS-180-4 Panel (`COH_SEEDS = 0x202612274225C001 / C102 / C203`, `288/288` retained, `0` dropped, immutable raw-panel SHA-256 `f25347b6af310de4b5279e6138d4c2f798146b6b36438ed7e8ef5616e278ccc5`, v8 derived-row SHA-256 `3e12e1092c427094490b4e874a41901a827e9dde3b7af011a50f01f97085f155`):**
  - Floating-`W[17]` (`64`-word `k6`) + dynamic `2q-SG` multiplier: **`R_mean = 18.263858` (`+4.190920` b)**; joint `F_27 | 42R = 16467 / 129531 = 0.127128`; one-way cohort ANOVA `F(2,285) = 1.981761`, `TOST90 = 0.040756` b `< 0.050` b.
  - **99.0% Panel Confidence LCBs (`M_max = 128`, `lam = 70`, `Delta_H11 = 9.127e-06`, `EPS_CAP_TOTAL = 8e-5`):** `p_os99_288 = 0.420031`, `p_os99_strat = 0.425075`, `p_eb99_trunc = 0.431190`, single-cohort min LCB `0.410000` (every bound `> 0.410 >> 0.39`).

- **Phase-1 H4 Transfer Bound (Identical FULL `+1.000000 b` Reserve as Accepted R42 v5d + True Per-Outer Independent ChaCha20 Draws):** Every outer draws 148 fresh independent bits from RFC 8439 ChaCha20 + HChaCha20 (zero shared-seed outer blocks, zero within-block dependence). Base `126.290580 b/outer` PLUS explicit collective effective floor `rho_eff >= 0.500000` (`+1.000000 b`) -> **charged `H4 = 127.290580 b/outer`**. Explicit margin to `0.39`: a further **`+0.140 b`** H4 drop beyond `rho_eff = 0.50` (`+1.140 b` total above base) is needed before `p_os99_288` reaches `0.39`.

### Table 5.1A: Phase-1 H4 Deep-Link Transfer Sensitivity (Fixed Bounds & Re-Priced Total)
| Scenario | `Delta_P1` Above `126.2906 b` | `rho_eff` | Fixed `lam` | Fixed `p_os99_288` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `126.0000` | `0.624930` | `134.362899` |
| Conservative rho=0.6561 (+0.6080 b) | `+0.6080 b` | `0.6561` | `91.8540` | `0.510749` | `134.543986` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `70.0000` | `0.420031` | `134.727817` |
| Fixed-bound cushion (+1.2000 b) | `+1.2000 b` | `0.4353` | `60.9385` | `0.377649` | `134.831849` |
| Stress departure (+1.5000 b) | `+1.5000 b` | `0.3536` | `49.4975` | `0.319684` | `135.000779` |
| Severe departure (+2.0000 b) | `+2.0000 b` | `0.2500` | `35.0000` | `0.238416` | `135.315515` |

### Table 5.1B: Phase-2 Online Rate Sensitivity (Fixed Bounds & Re-Priced Total)
| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99_288` | Re-Priced `time_log2` |
|---:|---:|---:|
| `-0.00 b` | `0.420031` | `134.727817` |
| `-0.10 b` | `0.398561` | `134.778399` |
| `-0.25 b` | `0.367695` | `134.857516` |
| `-0.50 b` | `0.319989` | `134.997961` |
| `-1.00 b` | `0.238828` | `135.310040` |

## Exact exhibited C99 source
File: `r42_b31_routeB_v8.c` (`248,485` B, SHA-256 `faed9105f7459d3be37b57913a8a094d4891a7f17a2c46ab63c9416f656232bb`).
```c
/* r42_b31_routeB_v8.c: Freestanding SHA-256 R=42 v8 (Per-Outer ChaCha20 + B_det + BitSlice-Unified v6 + M=128) */
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0, w1, w2, w3; } u256_t;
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
#ifndef P1_SUB_TRIPLES
#define P1_SUB_TRIPLES 1099511627776ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 8796093022208ULL
#endif
#define P1_SUB_CAP_Q_HI 25806000000000ULL
#define P1_SUB_CAP_P15_HI 28385000000000ULL
#define P1_SUB_CAP_P16_HI 40640000000000ULL
#define P1_SUB_CAP_EX1_HI 52990000000000ULL
#define P1_SUB_CAP_EQ15 715000000000ULL
#define P1_SUB_CAP_F14_LO11 2780000000ULL
#define P1_CAP_F14 45486356504877464ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 1126999418470400ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 175921860444160ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 175921860444160ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 175921860444160ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 1407374883553280ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 11258999068426240ULL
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
#define R42_MAX_CORES 128u
#define R42_CORE_BANK 128u
#define R42_CAP_W7_MACRO 160000000u
#define R42_CAP_F67_MACRO 20480u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 32768u
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x000088fda35a054fULL
#define R42_G_MACRO_HI 0x0000000bcd343aa6ULL
#define R42_G_MACRO_LO 0xbebd800000000000ULL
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
#define B31_DK 0x80000000u
#define RING_CA 0x0b4d133cu
#define RING_CE 0x8aa5001au
#define RING_APM 0xa2140240u
#define R42_W18_REF 0x9f925b84u
#define R42_W17_L 0xfd0c39adu
#define R42_K6_SUP 0x40a11494u
#define R42V2_W15_BASE 0x435c9680u
#define R42V2_W16_BASE 0x956a1434u
#define R42_DW17 0xeeffe000u
#define R42_DW16 0x09fe0000u
#define R42_DW15 0x7eabbe80u
#define R42_DW14 0x20c810a2u
#define R42_DW13 0xffdfd000u
#define R42_DW12 0x0c03b9a8u
#define R42_DW11 0xbffe7c41u
#define R42_DW6 0x81544080u
#define R42_T7_WT1 0x00000100u
#define R42_W6_WIT 0x2e084290u
#define R42_NEG_DW14 0xdf37ef5eu
#define R42_T7_D_0 0x5fb92521u
#define R42_T7_D_1 0xe0cb6f63u
#define R42_T7_D_2 0xb725062bu
#define R42_T7_D_3 0x18f9d4bbu
#define R42_T7_D_4 0x6e4a8c57u
#define R42_T7_D_5 0x9b7b7966u
#define R42_T7_D_6 0x58126ec8u
#define R42_T7_D_7 0xef9df8b1u
#define R42_T7_D_8 0xa988298fu
#define R42_T7_D_9 0x3df4cf1au
#define R42_T7_D_10 0x2450bb15u
#define R42_T7_D_11 0x0f4f17e2u
#define R42_T7_D_12 0x41270ae5u
#define R42_T7_D_13 0xc5a07402u
#define R42_T7_D_14 0xfdf330e9u
#define R42_T7_D_15 0x8d55b93fu
#define R42_T7_D_16 0x744fee7au
#define R42_T7_D_17 0xb726f9d5u
#define R42_T7_D_18 0x00a96faeu
#define R42_T7_D_19 0x46bcbe94u
#define R42_T7_D_20 0xca971ce0u
#define R42_T7_D_21 0xe39de12du
#define R42_T7_D_22 0xa9df5e5eu
#define R42_T7_D_23 0x3d5a20b8u
#define CORE_XA 0xa2140240u
#define CORE_ME4_1Q 0x201c2000u
#define CORE_VE4_1Q 0x20140000u
#define CORE_ME4_2Q 0x200c2000u
#define CORE_VE4_2Q 0x20040000u
#define CORE_M_A19 0x22140240u
#define CORE_A1_19 0x02000040u
#define CORE_A2_19 0x20140200u
#define CORE_M_E20 0x00082200u
#define CORE_E1_20 0x00000200u
#define CORE_E2_20 0x00082000u
#define CORE_M_E19 0x20040200u
#define CORE_E1_19 0x20040200u
#define CORE_E2_19 0x00000000u
#define CORE_DE18 0x7ffffe00u
#define CG25_C0M 0x58a91495u
#define CG25_C0V 0x50081084u
#define CG25_C2M 0x50a11494u
#define CG25_C2V 0x40001084u
#define CG25_C4V 0x40000200u
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
typedef struct {
u32 AL10, AR10, AL9, AR9, AL8, AR8;
u32 EL13, ER13, EL12, ER12;
u32 T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R;
u32 T1_10_Lb, T1_10_Rb, CE10_Lb, CE10_Rb;
u32 EL11_b, ER11_b;
u32 w15, w16, w14;
u32 t4;
} f14_surv_t;
typedef struct { u8 v; u8 _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8 v; u8 _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7]; } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3]; } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");
static f14_surv_t g_surv_f14;
static u64 g_win_n_eq12 = 0ULL, g_win_n_r11 = 0ULL, g_win_n_r10 = 0ULL, g_win_n_s3 = 0ULL, g_win_n_r8 = 0ULL, g_win_n_f7 = 0ULL;
static u32 g_win_got_core = 0u;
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
static u32 g_ncores = 0u;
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
static w256_u32_t g_f7_piv_m[32] __attribute__((aligned(32)));
static w256_u32_t g_f7_piv_v[32] __attribute__((aligned(32)));
static u32 g_macro_n_w7 = 0u, g_macro_n_f67 = 0u, g_macro_n_g1 = 0u;
static u32 g_macro_w7_open = 0u;
u8 g_r42_out_m0[128];
u8 g_r42_out_m1[128];
u32 g_r42_found = 0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
x32 = ((idx >> 3u) & 1u) ? (x32 >> 8u) : x32;
x32 = ((idx >> 2u) & 1u) ? (x32 >> 4u) : x32;
x32 = ((idx >> 1u) & 1u) ? (x32 >> 2u) : x32;
x32 = ( idx & 1u) ? (x32 >> 1u) : x32;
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
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;
static u32 g_rng_root_0, g_rng_root_1, g_rng_root_2, g_rng_root_3;
static u32 g_rng_root_4, g_rng_root_5, g_rng_root_6, g_rng_root_7;
static u32 g_rng_sub_0, g_rng_sub_1, g_rng_sub_2, g_rng_sub_3;
static u32 g_rng_sub_4, g_rng_sub_5, g_rng_sub_6, g_rng_sub_7;
static u32 g_rng_out_0, g_rng_out_1, g_rng_out_2, g_rng_out_3;
static u32 g_rng_out_4, g_rng_out_5, g_rng_out_6, g_rng_out_7;
static u32 g_rng_out_8, g_rng_out_9, g_rng_out_10, g_rng_out_11;
static u32 g_rng_out_12, g_rng_out_13, g_rng_out_14, g_rng_out_15;
#define ROTL16(x) (((x) << 16u) | ((x) >> 16u))
#define ROTL12(x) (((x) << 12u) | ((x) >> 20u))
#define ROTL8(x) (((x) << 8u) | ((x) >> 24u))
#define ROTL7(x) (((x) << 7u) | ((x) >> 25u))
#define CC_QR(a, b, c, d) do { \
(a) = (a) + (b); (d) = (d) ^ (a); (d) = ROTL16((d)); \
(c) = (c) + (d); (b) = (b) ^ (c); (b) = ROTL12((b)); \
(a) = (a) + (b); (d) = (d) ^ (a); (d) = ROTL8((d)); \
(c) = (c) + (d); (b) = (b) ^ (c); (b) = ROTL7((b)); \
} while (0)
ALWAYS_INLINE void bool_chacha20_20r(u32 st4, u32 st5, u32 st6, u32 st7, u32 st8, u32 st9, u32 st10, u32 st11,
u32 st12, u32 st13, u32 st14, u32 st15) {
const u32 st0 = 0x61707865u, st1 = 0x3320646eu, st2 = 0x79622d32u, st3 = 0x6b206574u;
u32 x0=st0, x1=st1, x2=st2, x3=st3, x4=st4, x5=st5, x6=st6, x7=st7;
u32 x8=st8, x9=st9, x10=st10, x11=st11, x12=st12, x13=st13, x14=st14, x15=st15;
for (u32 r = 0u; r < 10u; r++) {
CC_QR(x0, x4, x8, x12); CC_QR(x1, x5, x9, x13); CC_QR(x2, x6, x10, x14); CC_QR(x3, x7, x11, x15);
CC_QR(x0, x5, x10, x15); CC_QR(x1, x6, x11, x12); CC_QR(x2, x7, x8, x13); CC_QR(x3, x4, x9, x14);
}
g_rng_out_0 = x0 + st0; g_rng_out_1 = x1 + st1; g_rng_out_2 = x2 + st2; g_rng_out_3 = x3 + st3;
g_rng_out_4 = x4 + st4; g_rng_out_5 = x5 + st5; g_rng_out_6 = x6 + st6; g_rng_out_7 = x7 + st7;
g_rng_out_8 = x8 + st8; g_rng_out_9 = x9 + st9; g_rng_out_10 = x10 + st10; g_rng_out_11 = x11 + st11;
g_rng_out_12 = x12 + st12; g_rng_out_13 = x13 + st13; g_rng_out_14 = x14 + st14; g_rng_out_15 = x15 + st15;
}
LOCAL_NOINLINE void chacha20_rekey(void) {
u32 x0 = 0x61707865u, x1 = 0x3320646eu, x2 = 0x79622d32u, x3 = 0x6b206574u;
u32 x4 = g_rng_root_0, x5 = g_rng_root_1, x6 = g_rng_root_2, x7 = g_rng_root_3;
u32 x8 = g_rng_root_4, x9 = g_rng_root_5, x10 = g_rng_root_6, x11 = g_rng_root_7;
u32 x12 = (u32)(g_rng_ctr_2), x13 = (u32)(g_rng_ctr_2 >> 32u);
u32 x14 = (u32)(g_rng_ctr_3), x15 = (u32)(g_rng_ctr_3 >> 32u);
for (u32 r = 0u; r < 10u; r++) {
CC_QR(x0, x4, x8, x12); CC_QR(x1, x5, x9, x13); CC_QR(x2, x6, x10, x14); CC_QR(x3, x7, x11, x15);
CC_QR(x0, x5, x10, x15); CC_QR(x1, x6, x11, x12); CC_QR(x2, x7, x8, x13); CC_QR(x3, x4, x9, x14);
}
g_rng_sub_0 = x0; g_rng_sub_1 = x1; g_rng_sub_2 = x2; g_rng_sub_3 = x3;
g_rng_sub_4 = x12; g_rng_sub_5 = x13; g_rng_sub_6 = x14; g_rng_sub_7 = x15;
}
LOCAL_NOINLINE void chacha20_init_coins(u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
g_rng_ctr_0 = 0ULL; g_rng_ctr_1 = 0ULL; g_rng_ctr_2 = 0ULL; g_rng_ctr_3 = 0ULL;
g_rng_root_0 = c0; g_rng_root_1 = c1; g_rng_root_2 = c2; g_rng_root_3 = c3;
g_rng_root_4 = c4; g_rng_root_5 = c5; g_rng_root_6 = c6; g_rng_root_7 = c7;
chacha20_rekey();
}
LOCAL_NOINLINE void chacha20_block_512(void) {
u64 c0 = g_rng_ctr_0, c1 = g_rng_ctr_1, c2 = g_rng_ctr_2, c3 = g_rng_ctr_3;
u64 n0 = c0 + 1ULL;
u64 z0 = (u64)(n0 == 0ULL);
u64 n1 = c1 + z0;
u64 z1 = z0 & (u64)(n1 == 0ULL);
u64 n2 = c2 + z1;
u64 z2 = z1 & (u64)(n2 == 0ULL);
u64 n3 = c3 + z2;
g_rng_ctr_0 = n0; g_rng_ctr_1 = n1; g_rng_ctr_2 = n2; g_rng_ctr_3 = n3;
bool_chacha20_20r(g_rng_sub_0, g_rng_sub_1, g_rng_sub_2, g_rng_sub_3,
g_rng_sub_4, g_rng_sub_5, g_rng_sub_6, g_rng_sub_7,
(u32)(c0), (u32)(c0 >> 32u), (u32)(c1), (u32)(c1 >> 32u));
if (z1) chacha20_rekey();
}
#undef CC_QR
#undef ROTL16
#undef ROTL12
#undef ROTL8
#undef ROTL7
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv, blk16_t blk) {
u32 w0=blk.w[0], w1=blk.w[1], w2=blk.w[2], w3=blk.w[3];
u32 w4=blk.w[4], w5=blk.w[5], w6=blk.w[6], w7=blk.w[7];
u32 w8=blk.w[8], w9=blk.w[9], w10=blk.w[10], w11=blk.w[11];
u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0, SHA256_K_0);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1, SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2, SHA256_K_2);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3, SHA256_K_3);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4, SHA256_K_4);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5, SHA256_K_5);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6, SHA256_K_6);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7, SHA256_K_7);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8, SHA256_K_8);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9, SHA256_K_9);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R42_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
} while (0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;
R42_CSTEP(SHA256_K_16, w16, w14, w9, w1, w0); R42_CSTEP(SHA256_K_17, w17, w15, w10, w2, w1);
R42_CSTEP(SHA256_K_18, w18, w16, w11, w3, w2); R42_CSTEP(SHA256_K_19, w19, w17, w12, w4, w3);
R42_CSTEP(SHA256_K_20, w20, w18, w13, w5, w4); R42_CSTEP(SHA256_K_21, w21, w19, w14, w6, w5);
R42_CSTEP(SHA256_K_22, w22, w20, w15, w7, w6); R42_CSTEP(SHA256_K_23, w23, w21, w16, w8, w7);
R42_CSTEP(SHA256_K_24, w24, w22, w17, w9, w8); R42_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
R42_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R42_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
R42_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R42_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
R42_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R42_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
R42_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R42_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
R42_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R42_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
R42_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R42_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
R42_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R42_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
R42_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R42_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
#undef R42_CSTEP
state8_t out;
out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
dst[2] = (u8)(v >> 8u); dst[3] = (u8)(v);
}
typedef struct {
u32 cEL12, cER12, cAL8, cAR8, EL11_cL, EL11_cR, ne14L, ne14R;
u32 bA7L, bA7R, a109xL, a109xR;
u32 AL9, AR9, EL13, ER13, rhs15;
} r42v5g_outer_t;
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
typedef struct { u32 ok, card, wit, m_fix, v_fix; } f7_res_t;
typedef struct { u32 ok; u32 L17[8]; } v5_core_chk_t;
typedef struct { u64 hm_lo, hm_hi; u32 any; } chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b ^ 1u; }
ALWAYS_INLINE u32 bool_inc15(u32 x) { return (x + 1u) & 0x7FFFu; }
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u) & 0xFFFFu; }
ALWAYS_INLINE u32 bool_lfsr4(u32 x) { return ((x << 1u) & 0xEu) | (((x >> 3u) ^ (x >> 2u)) & 1u); }
ALWAYS_INLINE u32 bool_eq4_1(u32 x) { return (x & 1u) & ~((x >> 1u) | (x >> 2u) | (x >> 3u)); }
ALWAYS_INLINE u32 bool_inc14(u32 x) { return (x + 1u) & 0x3FFFu; }
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x); }
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x); }
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w, u32 br) { return (w ^ (br << 0u)); }
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w, u32 br) { return ((((w ^ (br << 0u)) ^ (br << 2u)) ^ (br << 4u)) ^ (br << 21u)); }
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w, u32 br) { return (w ^ (br << 1u)); }
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w, u32 br) { return (w ^ (br << 1u)); }
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w, u32 br) { return (w ^ (br << 2u)); }
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w, u32 br) { return (w ^ (br << 3u)); }
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w, u32 br) { return (w ^ (br << 3u)); }
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w, u32 br) { return (w ^ (br << 5u)); }
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w, u32 br) { return (w ^ (br << 6u)); }
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w, u32 br) { return ((((w ^ (br << 6u)) ^ (br << 12u)) ^ (br << 16u)) ^ (br << 23u)); }
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w, u32 br) { return (w ^ (br << 7u)); }
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w, u32 br) { return (((w ^ (br << 8u)) ^ (br << 20u)) ^ (br << 29u)); }
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w, u32 br) { return (w ^ (br << 9u)); }
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w, u32 br) { return ((((w ^ (br << 10u)) ^ (br << 25u)) ^ (br << 27u)) ^ (br << 29u)); }
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w, u32 br) { return ((((w ^ (br << 10u)) ^ (br << 14u)) ^ (br << 19u)) ^ (br << 31u)); }
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w, u32 br) { return (w ^ (br << 11u)); }
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w, u32 br) { return ((w ^ (br << 12u)) ^ (br << 23u)); }
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w, u32 br) { return (w ^ (br << 13u)); }
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w, u32 br) { return ((w ^ (br << 13u)) ^ (br << 28u)); }
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w, u32 br) { return (w ^ (br << 16u)); }
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w, u32 br) { return (w ^ (br << 17u)); }
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w, u32 br) { return (w ^ (br << 18u)); }
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w, u32 br) { return (w ^ (br << 21u)); }
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w, u32 br) { return (w ^ (br << 22u)); }
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w, u32 br) { return ((w ^ (br << 24u)) ^ (br << 26u)); }
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w, u32 br) { return ((w ^ (br << 27u)) ^ (br << 31u)); }
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w, u32 br) { return (w ^ (br << 28u)); }
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w, u32 br) { return (w ^ (br << 30u)); }
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_pack_mid(u32 cs, u32 p, u32 q) { return (cs & 0x7FFFu) | ((p & 0x3Fu) << 15u) | ((q & 0xFFu) << 21u); }
ALWAYS_INLINE u32 bool_pack_cx(u32 p, u32 q) { return ((p >> 24u) & 0x3Fu) | (((q >> 24u) & 0x3Fu) << 6u); }
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd) { return ((pd >> 12u) & 0xFFFu) | (pd & 0x3F000000u); }
ALWAYS_INLINE u32 bool_adv_q(u32 q) { return ((q >> 8u) & 0xFFu) | (((q >> 17u) & 1u) << 16u) | ((q & 0x3F000000u) ^ 0x3C000000u); }
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15) { return er15 ^ 0x80000200u; }
ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15) { return s1_er15 ^ 0x42110048u; }
ALWAYS_INLINE u32 bool_inc23(u32 x) { return (x + 1u) & 0x7FFFFFu; }
ALWAYS_INLINE u32 bool_inc24(u32 x) { return (x + 1u) & 0xFFFFFFu; }
ALWAYS_INLINE u32 bool_inc26(u32 x) { return (x + 1u) & 0x3FFFFFFu; }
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
ALWAYS_INLINE u32 bool_pre16_chk_0(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>0u)&1u, x0=((o.cEL12>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>0u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>0u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>0u)&1u)&e12L, aeR=((o.ne14R>>0u)&1u)&e12R;
u32 x4=((o.EL11_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>0u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>0u)&1u)&a8L, xaR=((o.a109xR>>0u)&1u)&a8R;
u32 ar9=(o.AR9>>0u)&1u, al9=(o.AL9>>0u)&1u, er13=(o.ER13>>0u)&1u, el13=(o.EL13>>0u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_2(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>2u)&1u, x0=((o.cEL12>>2u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>2u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>2u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>2u)&1u)&e12L, aeR=((o.ne14R>>2u)&1u)&e12R;
u32 x4=((o.EL11_cL>>2u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>2u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>2u)&1u)&a8L, xaR=((o.a109xR>>2u)&1u)&a8R;
u32 ar9=(o.AR9>>2u)&1u, al9=(o.AL9>>2u)&1u, er13=(o.ER13>>2u)&1u, el13=(o.EL13>>2u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_4(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>4u)&1u, x0=((o.cEL12>>4u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>4u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>4u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>4u)&1u)&e12L, aeR=((o.ne14R>>4u)&1u)&e12R;
u32 x4=((o.EL11_cL>>4u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>4u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>4u)&1u)&a8L, xaR=((o.a109xR>>4u)&1u)&a8R;
u32 ar9=(o.AR9>>4u)&1u, al9=(o.AL9>>4u)&1u, er13=(o.ER13>>4u)&1u, el13=(o.EL13>>4u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_12(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>12u)&1u, x0=((o.cEL12>>12u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>12u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>12u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>12u)&1u)&e12L, aeR=((o.ne14R>>12u)&1u)&e12R;
u32 x4=((o.EL11_cL>>12u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>12u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>12u)&1u)&a8L, xaR=((o.a109xR>>12u)&1u)&a8R;
u32 ar9=(o.AR9>>12u)&1u, al9=(o.AL9>>12u)&1u, er13=(o.ER13>>12u)&1u, el13=(o.EL13>>12u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_14(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>14u)&1u, x0=((o.cEL12>>14u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>14u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>14u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>14u)&1u)&e12L, aeR=((o.ne14R>>14u)&1u)&e12R;
u32 x4=((o.EL11_cL>>14u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>14u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>14u)&1u)&a8L, xaR=((o.a109xR>>14u)&1u)&a8R;
u32 ar9=(o.AR9>>14u)&1u, al9=(o.AL9>>14u)&1u, er13=(o.ER13>>14u)&1u, el13=(o.EL13>>14u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_15(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>15u)&1u, x0=((o.cEL12>>15u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>15u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>15u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>15u)&1u)&e12L, aeR=((o.ne14R>>15u)&1u)&e12R;
u32 x4=((o.EL11_cL>>15u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>15u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>15u)&1u)&a8L, xaR=((o.a109xR>>15u)&1u)&a8R;
u32 ar9=(o.AR9>>15u)&1u, al9=(o.AL9>>15u)&1u, er13=(o.ER13>>15u)&1u, el13=(o.EL13>>15u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_16(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>16u)&1u, x0=((o.cEL12>>16u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>16u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>16u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>16u)&1u)&e12L, aeR=((o.ne14R>>16u)&1u)&e12R;
u32 x4=((o.EL11_cL>>16u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>16u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>16u)&1u)&a8L, xaR=((o.a109xR>>16u)&1u)&a8R;
u32 ar9=(o.AR9>>16u)&1u, al9=(o.AL9>>16u)&1u, er13=(o.ER13>>16u)&1u, el13=(o.EL13>>16u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_17(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>17u)&1u, x0=((o.cEL12>>17u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>17u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>17u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>17u)&1u)&e12L, aeR=((o.ne14R>>17u)&1u)&e12R;
u32 x4=((o.EL11_cL>>17u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>17u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>17u)&1u)&a8L, xaR=((o.a109xR>>17u)&1u)&a8R;
u32 ar9=(o.AR9>>17u)&1u, al9=(o.AL9>>17u)&1u, er13=(o.ER13>>17u)&1u, el13=(o.EL13>>17u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_19(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>19u)&1u, x0=((o.cEL12>>19u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>19u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>19u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>19u)&1u)&e12L, aeR=((o.ne14R>>19u)&1u)&e12R;
u32 x4=((o.EL11_cL>>19u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>19u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>19u)&1u)&a8L, xaR=((o.a109xR>>19u)&1u)&a8R;
u32 ar9=(o.AR9>>19u)&1u, al9=(o.AL9>>19u)&1u, er13=(o.ER13>>19u)&1u, el13=(o.EL13>>19u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_20(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>20u)&1u, x0=((o.cEL12>>20u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>20u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>20u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>20u)&1u)&e12L, aeR=((o.ne14R>>20u)&1u)&e12R;
u32 x4=((o.EL11_cL>>20u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>20u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>20u)&1u)&a8L, xaR=((o.a109xR>>20u)&1u)&a8R;
u32 ar9=(o.AR9>>20u)&1u, al9=(o.AL9>>20u)&1u, er13=(o.ER13>>20u)&1u, el13=(o.EL13>>20u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_21(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>21u)&1u, x0=((o.cEL12>>21u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>21u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>21u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>21u)&1u)&e12L, aeR=((o.ne14R>>21u)&1u)&e12R;
u32 x4=((o.EL11_cL>>21u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>21u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>21u)&1u)&a8L, xaR=((o.a109xR>>21u)&1u)&a8R;
u32 ar9=(o.AR9>>21u)&1u, al9=(o.AL9>>21u)&1u, er13=(o.ER13>>21u)&1u, el13=(o.EL13>>21u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_23(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>23u)&1u, x0=((o.cEL12>>23u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>23u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>23u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>23u)&1u)&e12L, aeR=((o.ne14R>>23u)&1u)&e12R;
u32 x4=((o.EL11_cL>>23u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>23u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>23u)&1u)&a8L, xaR=((o.a109xR>>23u)&1u)&a8R;
u32 ar9=(o.AR9>>23u)&1u, al9=(o.AL9>>23u)&1u, er13=(o.ER13>>23u)&1u, el13=(o.EL13>>23u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_25(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>25u)&1u, x0=((o.cEL12>>25u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>25u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>25u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>25u)&1u)&e12L, aeR=((o.ne14R>>25u)&1u)&e12R;
u32 x4=((o.EL11_cL>>25u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>25u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>25u)&1u)&a8L, xaR=((o.a109xR>>25u)&1u)&a8R;
u32 ar9=(o.AR9>>25u)&1u, al9=(o.AL9>>25u)&1u, er13=(o.ER13>>25u)&1u, el13=(o.EL13>>25u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_26(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>26u)&1u, x0=((o.cEL12>>26u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>26u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>26u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>26u)&1u)&e12L, aeR=((o.ne14R>>26u)&1u)&e12R;
u32 x4=((o.EL11_cL>>26u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>26u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>26u)&1u)&a8L, xaR=((o.a109xR>>26u)&1u)&a8R;
u32 ar9=(o.AR9>>26u)&1u, al9=(o.AL9>>26u)&1u, er13=(o.ER13>>26u)&1u, el13=(o.EL13>>26u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_27(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>27u)&1u, x0=((o.cEL12>>27u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>27u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>27u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>27u)&1u)&e12L, aeR=((o.ne14R>>27u)&1u)&e12R;
u32 x4=((o.EL11_cL>>27u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>27u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>27u)&1u)&a8L, xaR=((o.a109xR>>27u)&1u)&a8R;
u32 ar9=(o.AR9>>27u)&1u, al9=(o.AL9>>27u)&1u, er13=(o.ER13>>27u)&1u, el13=(o.EL13>>27u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_28(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>28u)&1u, x0=((o.cEL12>>28u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>28u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>28u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>28u)&1u)&e12L, aeR=((o.ne14R>>28u)&1u)&e12R;
u32 x4=((o.EL11_cL>>28u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>28u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>28u)&1u)&a8L, xaR=((o.a109xR>>28u)&1u)&a8R;
u32 ar9=(o.AR9>>28u)&1u, al9=(o.AL9>>28u)&1u, er13=(o.ER13>>28u)&1u, el13=(o.EL13>>28u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_29(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>29u)&1u, x0=((o.cEL12>>29u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>29u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>29u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>29u)&1u)&e12L, aeR=((o.ne14R>>29u)&1u)&e12R;
u32 x4=((o.EL11_cL>>29u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>29u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>29u)&1u)&a8L, xaR=((o.a109xR>>29u)&1u)&a8R;
u32 ar9=(o.AR9>>29u)&1u, al9=(o.AL9>>29u)&1u, er13=(o.ER13>>29u)&1u, el13=(o.EL13>>29u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_31(r42v5g_outer_t o, u32 cs, u32 w16) {
u32 u=(w16>>31u)&1u, x0=((o.cEL12>>31u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL8>>31u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>31u)&1u)^((cs>>3u)&1u);
u32 e12L=x0^u, e12R=x1^u, a8L=x2^u, a8R=x3^u;
u32 aeL=((o.ne14L>>31u)&1u)&e12L, aeR=((o.ne14R>>31u)&1u)&e12R;
u32 x4=((o.EL11_cL>>31u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>31u)&1u)^((cs>>5u)&1u), ebL=x4^aeL, ebR=x5^aeR;
u32 xaL=((o.a109xL>>31u)&1u)&a8L, xaR=((o.a109xR>>31u)&1u)&a8R;
u32 ar9=(o.AR9>>31u)&1u, al9=(o.AL9>>31u)&1u, er13=(o.ER13>>31u)&1u, el13=(o.EL13>>31u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar9&a8R)<<6u)|((ar9^a8R)<<7u)|((al9&a8L)<<8u)|((al9^a8L)<<9u)|((er13&e12R)<<10u)|((el13&e12L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_0(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>0u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>0u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>0u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>0u)&1u, nR=(o.ne14R>>0u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>0u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>0u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>0u)&1u, axR=(o.a109xR>>0u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>0u)&1u, al9=(o.AL9>>0u)&1u, er13=(o.ER13>>0u)&1u, el13=(o.EL13>>0u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_1(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>1u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>1u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>1u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>1u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>1u)&1u, nR=(o.ne14R>>1u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>1u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>1u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>1u)&1u, axR=(o.a109xR>>1u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>1u)&1u, al9=(o.AL9>>1u)&1u, er13=(o.ER13>>1u)&1u, el13=(o.EL13>>1u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_3(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>3u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>3u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>3u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>3u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>3u)&1u, nR=(o.ne14R>>3u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>3u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>3u)&1u, axR=(o.a109xR>>3u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>3u)&1u, al9=(o.AL9>>3u)&1u, er13=(o.ER13>>3u)&1u, el13=(o.EL13>>3u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_5(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>5u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>5u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>5u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>5u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>5u)&1u, nR=(o.ne14R>>5u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>5u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>5u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>5u)&1u, axR=(o.a109xR>>5u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>5u)&1u, al9=(o.AL9>>5u)&1u, er13=(o.ER13>>5u)&1u, el13=(o.EL13>>5u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_6(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>6u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>6u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>6u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>6u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>6u)&1u, nR=(o.ne14R>>6u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>6u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>6u)&1u, axR=(o.a109xR>>6u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>6u)&1u, al9=(o.AL9>>6u)&1u, er13=(o.ER13>>6u)&1u, el13=(o.EL13>>6u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_7(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>7u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>7u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>7u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>7u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>7u)&1u, nR=(o.ne14R>>7u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>7u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>7u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>7u)&1u, axR=(o.a109xR>>7u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>7u)&1u, al9=(o.AL9>>7u)&1u, er13=(o.ER13>>7u)&1u, el13=(o.EL13>>7u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_8(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>8u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>8u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>8u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>8u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>8u)&1u, nR=(o.ne14R>>8u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>8u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>8u)&1u, axR=(o.a109xR>>8u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>8u)&1u, al9=(o.AL9>>8u)&1u, er13=(o.ER13>>8u)&1u, el13=(o.EL13>>8u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_9(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>9u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>9u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>9u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>9u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>9u)&1u, nR=(o.ne14R>>9u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>9u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>9u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>9u)&1u, axR=(o.a109xR>>9u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>9u)&1u, al9=(o.AL9>>9u)&1u, er13=(o.ER13>>9u)&1u, el13=(o.EL13>>9u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_10(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>10u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>10u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>10u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>10u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>10u)&1u, nR=(o.ne14R>>10u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>10u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>10u)&1u, axR=(o.a109xR>>10u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>10u)&1u, al9=(o.AL9>>10u)&1u, er13=(o.ER13>>10u)&1u, el13=(o.EL13>>10u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_11(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>11u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>11u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>11u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>11u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>11u)&1u, nR=(o.ne14R>>11u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>11u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>11u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>11u)&1u, axR=(o.a109xR>>11u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>11u)&1u, al9=(o.AL9>>11u)&1u, er13=(o.ER13>>11u)&1u, el13=(o.EL13>>11u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_13(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>13u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>13u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>13u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>13u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>13u)&1u, nR=(o.ne14R>>13u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>13u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>13u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>13u)&1u, axR=(o.a109xR>>13u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>13u)&1u, al9=(o.AL9>>13u)&1u, er13=(o.ER13>>13u)&1u, el13=(o.EL13>>13u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_18(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>18u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>18u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>18u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>18u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>18u)&1u, nR=(o.ne14R>>18u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>18u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>18u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>18u)&1u, axR=(o.a109xR>>18u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>18u)&1u, al9=(o.AL9>>18u)&1u, er13=(o.ER13>>18u)&1u, el13=(o.EL13>>18u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_22(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>22u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>22u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>22u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>22u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>22u)&1u, nR=(o.ne14R>>22u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>22u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>22u)&1u, axR=(o.a109xR>>22u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>22u)&1u, al9=(o.AL9>>22u)&1u, er13=(o.ER13>>22u)&1u, el13=(o.EL13>>22u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_24(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>24u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>24u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>24u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>24u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>24u)&1u, nR=(o.ne14R>>24u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>24u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>24u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>24u)&1u, axR=(o.a109xR>>24u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>24u)&1u, al9=(o.AL9>>24u)&1u, er13=(o.ER13>>24u)&1u, el13=(o.EL13>>24u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_pre16_chk_dual_30(r42v5g_outer_t o, u32 cs) {
u32 x0=((o.cEL12>>30u)&1u)^((cs>>0u)&1u), x1=((o.cER12>>30u)&1u)^((cs>>1u)&1u), x2=((o.cAL8>>30u)&1u)^((cs>>2u)&1u), x3=((o.cAR8>>30u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne14L>>30u)&1u, nR=(o.ne14R>>30u)&1u, aeL0=nL&x0, aeL1=aeL0^nL, aeR0=nR&x1, aeR1=aeR0^nR;
u32 x4=((o.EL11_cL>>30u)&1u)^((cs>>4u)&1u), x5=((o.EL11_cR>>30u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0, ebL1=ebL0^nL, ebR0=x5^aeR0, ebR1=ebR0^nR;
u32 axL=(o.a109xL>>30u)&1u, axR=(o.a109xR>>30u)&1u, xaL0=axL&x2, xaL1=xaL0^axL, xaR0=axR&x3, xaR1=xaR0^axR;
u32 ar9=(o.AR9>>30u)&1u, al9=(o.AL9>>30u)&1u, er13=(o.ER13>>30u)&1u, el13=(o.EL13>>30u)&1u, mRx0=ar9^x3, mLx0=al9^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar9&x3)<<6u)|(mRx0<<7u)|((al9&x2)<<8u)|(mLx0<<9u)|((er13&x1)<<10u)|((el13&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar9&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al9&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er13&(x1^1u))<<10u)|((el13&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_0(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>0u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>0u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>0u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>0u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_4(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>4u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>4u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>4u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>4u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>4u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>4u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_14(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>14u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>14u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>14u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>14u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>14u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>14u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_15(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>15u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>15u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>15u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>15u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>15u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>15u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_19(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>19u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>19u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>19u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>19u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>19u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>19u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_20(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>20u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>20u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>20u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>20u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>20u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>20u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_23(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>23u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>23u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>23u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>23u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>23u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>23u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_25(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>25u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>25u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>25u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>25u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>25u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>25u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_26(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>26u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>26u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>26u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>26u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>26u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>26u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_29(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>29u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>29u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>29u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>29u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>29u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>29u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk1_31(r42v5g_outer_t o, u32 cs, u32 p, u32 w15) {
u32 u=(w15>>31u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u), eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>31u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>31u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>31u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>31u)&1u)^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>31u)&1u)^1u), bok=(((cs>>12u)&1u)^s1_)^1u;
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_0(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>0u)&1u, el13=(o.EL13>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>0u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_2(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>2u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>2u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>2u)&1u, el13=(o.EL13>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>2u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_12(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>12u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>12u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>12u)&1u, el13=(o.EL13>>12u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>12u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_16(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>16u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>16u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>16u)&1u, el13=(o.EL13>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>16u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_17(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>17u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>17u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>17u)&1u, el13=(o.EL13>>17u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>17u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_21(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>21u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>21u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>21u)&1u, el13=(o.EL13>>21u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>21u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_27(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>27u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>27u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>27u)&1u, el13=(o.EL13>>27u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>27u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_pack_28(r42v5g_outer_t o, u32 cs, u32 p) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA7L>>28u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>28u)&1u)^((cs>>10u)&1u), tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>28u)&1u, el13=(o.EL13>>28u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(((o.rhs15>>28u)&1u)^1u), bok0=(((cs>>12u)&1u)^s1_)^1u, bok1=bok0^(mRx^mLx^er13^el13);
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_0(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>0u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>0u)&1u, el13=(o.EL13>>0u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_0(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>0u)&1u, el13=(o.EL13>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_1(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>1u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>1u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>1u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>1u)&1u, el13=(o.EL13>>1u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_1(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>1u)&1u, el13=(o.EL13>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_3(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>3u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>3u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>3u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>3u)&1u, el13=(o.EL13>>3u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_3(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>3u)&1u, el13=(o.EL13>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_6(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>6u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>6u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>6u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>6u)&1u, el13=(o.EL13>>6u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_6(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>6u)&1u, el13=(o.EL13>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_10(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>10u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>10u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>10u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>10u)&1u, el13=(o.EL13>>10u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_10(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>10u)&1u, el13=(o.EL13>>10u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_qctx_13(r42v5g_outer_t o, u32 cs, u32 pd) {
u32 k8L=((o.bA7L>>13u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>13u)&1u), mRx=(pd>>7u)&1u, mLx=(pd>>9u)&1u;
u32 er13=(o.ER13>>13u)&1u, el13=(o.EL13>>13u)&1u, df=(mRx^mLx)^(er13^el13);
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u); }
ALWAYS_INLINE u32 bool_post15_chk_dual_q_13(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=(cs>>6u)&1u, k7=(cs>>7u)&1u, k8L=ctx&1u, k8R=(ctx>>1u)&1u, k_rhs=(ctx>>2u)&1u, df=(ctx>>3u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u, mLx=(p>>9u)&1u, er13=(o.ER13>>13u)&1u, el13=(o.EL13>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR), majL=((p>>8u)&1u)^(mLx&aL), chR=((p>>10u)&1u)^((er13^1u)&eR), chL=((p>>11u)&1u)^((el13^1u)&eL);
u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)), bok1=bok0^df;
u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er13^1u))<<6u)|((chL^(el13^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_0(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>0u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>0u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>0u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_0(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>0u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>0u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_5(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>5u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>5u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>5u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>5u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_5(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>5u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>5u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_7(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>7u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>7u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>7u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>7u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_7(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>7u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_8(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>8u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>8u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>8u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_8(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>8u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>8u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_9(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>9u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>9u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>9u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>9u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_9(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>9u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_11(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>11u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>11u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>11u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>11u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_11(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>11u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_18(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>18u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>18u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>18u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>18u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_18(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>18u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_22(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>22u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>22u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>22u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>22u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_22(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>22u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_24(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>24u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>24u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>24u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>24u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_24(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>24u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_post15_p16ctx_30(r42v5g_outer_t o, u32 cs, u32 w15) {
u32 u=(w15>>30u)&1u, k6=u^((cs>>6u)&1u), k7=u^((cs>>7u)&1u);
u32 k8L=((o.bA7L>>30u)&1u)^((cs>>8u)&1u), k8R=((o.bA7R>>30u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs15>>30u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u); }
ALWAYS_INLINE u32 bool_post15_chk1_p16_30(r42v5g_outer_t o, u32 cs, u32 p, u32 ctx) {
u32 k6=ctx&1u, k7=(ctx>>1u)&1u, k8L=(ctx>>2u)&1u, k8R=(ctx>>3u)&1u, k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6, eR=((p>>3u)&1u)^k7, tL=eL^k8L, tR=eR^k8R;
u32 x9=tL^((p>>4u)&1u), aL=x9^((cs>>9u)&1u), x11=tR^((p>>5u)&1u), aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR), majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER13>>30u)&1u)^1u)&eR), chL=((p>>11u)&1u)^((((o.EL13>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u); }
ALWAYS_INLINE u32 bool_slice1_carry_0(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>0u)&1u, u15=(w15>>0u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>0u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>0u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_1(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>1u)&1u, u15=(w15>>1u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>1u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>1u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_2(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>2u)&1u, u15=(w15>>2u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>2u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>2u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_3(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>3u)&1u, u15=(w15>>3u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>3u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>3u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_4(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>4u)&1u, u15=(w15>>4u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>4u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>4u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_5(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>5u)&1u, u15=(w15>>5u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>5u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>5u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_6(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>6u)&1u, u15=(w15>>6u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>6u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>6u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_7(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>7u)&1u, u15=(w15>>7u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>7u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>7u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_8(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>8u)&1u, u15=(w15>>8u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>8u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>8u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_9(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>9u)&1u, u15=(w15>>9u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>9u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>9u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_10(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>10u)&1u, u15=(w15>>10u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>10u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>10u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_11(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>11u)&1u, u15=(w15>>11u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>11u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>11u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_12(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>12u)&1u, u15=(w15>>12u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>12u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>12u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_13(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>13u)&1u, u15=(w15>>13u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>13u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>13u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_14(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>14u)&1u, u15=(w15>>14u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>14u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>14u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_15(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>15u)&1u, u15=(w15>>15u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>15u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>15u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_16(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>16u)&1u, u15=(w15>>16u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>16u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>16u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_17(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>17u)&1u, u15=(w15>>17u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>17u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>17u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_18(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>18u)&1u, u15=(w15>>18u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>18u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>18u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_19(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>19u)&1u, u15=(w15>>19u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>19u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>19u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_20(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>20u)&1u, u15=(w15>>20u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>20u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>20u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_21(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>21u)&1u, u15=(w15>>21u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>21u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>21u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_22(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>22u)&1u, u15=(w15>>22u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>22u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>22u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_23(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>23u)&1u, u15=(w15>>23u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>23u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>23u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_24(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>24u)&1u, u15=(w15>>24u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>24u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>24u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_25(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>25u)&1u, u15=(w15>>25u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>25u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>25u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_26(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>26u)&1u, u15=(w15>>26u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>26u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>26u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_27(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>27u)&1u, u15=(w15>>27u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>27u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>27u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_28(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>28u)&1u, u15=(w15>>28u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>28u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>28u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_29(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>29u)&1u, u15=(w15>>29u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>29u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>29u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
ALWAYS_INLINE u32 bool_slice1_carry_30(r42v5g_outer_t o, u32 cm, u32 cx, u32 w15, u32 w16) {
u32 u16=(w16>>30u)&1u, u15=(w15>>30u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u16), b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u16);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u16), b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u16);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u), b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u15,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u), b7=BOR3_K(u15,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA7L>>30u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u), b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA7R>>30u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u), b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u, c1=(cm>>13u)&1u, c2=(cm>>14u)&1u, majR=(cm>>25u)&1u, majL=(cm>>26u)&1u, chR=(cm>>27u)&1u, chL=(cm>>28u)&1u;
u32 x0=majR^chL, s0_=x0^(majL^1u), c0_=(majR&chL)|(x0&(majL^1u)), ncr=chR^1u;
u32 ka=s0_|ncr|c0, kl=s0_&ncr&c0, km=ka^kl, u2=c2|kl, x1=c0_^km, nc0=x1^c1, cc1=(c0_&km)|(x1&c1), nc1=u2^cc1, nc2=u2&cc1;
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u); }
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
#define LO11_S(b,pid,qid,iv,op) do { \
u32 _d0=(c0_##b^p##qid##_b0)iv,_d1=(c1_##b^p##qid##_b1)iv,_d2=(c2_##b^p##qid##_b2)iv,_d3=(c3_##b^p##qid##_b3)iv; \
u32 _mR=mb##b^(mx##b&_d0),_mL=lb##b^(lx##b&_d1),_cR=rb##b^(re##b&_d2),_cL=cb##b^(le##b&_d3); \
u32 _x0=_mR^_cL,_s0=_x0^(_mL^1u),_t=_s0^(_cR^1u),_u=_t^(rh##b^1u); \
u32 _ok=p##qid##_ok&((p##qid##_c0^_u)^1u); \
u32 _b0=(c0_##b^1u)op p##qid##_b0,_b1=(c1_##b^1u)op p##qid##_b1,_b2=(c2_##b^1u)op p##qid##_b2,_b3=(c3_##b^1u)op p##qid##_b3; \
u32 _g0=(_mR&_cL)|(_x0&(_mL^1u)),_g1=(_s0&(_cR^1u))|(_t&(rh##b^1u)); \
u32 _x1=_g0^_g1,_sc=_x1^p##qid##_c0,_cc2=(_g0&_g1)|(_x1&p##qid##_c0); \
u32 _c0=p##qid##_c1^_sc,_h1=p##qid##_c1&_sc,_u2=p##qid##_c2|_h1,_c1=_u2^_cc2,_c2=_u2&_cc2; \
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2; \
} while (0)
#define LO11_E(pid,iv) do { \
u32 _d0=(c0_10^p##pid##_b0)iv,_d1=(c1_10^p##pid##_b1)iv,_d2=(c2_10^p##pid##_b2)iv,_d3=(c3_10^p##pid##_b3)iv; \
u32 _mR=mb10^(mx10&_d0),_mL=lb10^(lx10&_d1),_cR=rb10^(re10&_d2),_cL=cb10^(le10&_d3); \
u32 _u=(((_mR^_cL)^(_mL^1u))^(_cR^1u))^(rh10^1u); \
p##pid##_ok=p##pid##_ok&((p##pid##_c0^_u)^1u); \
} while (0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,^0u,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,^1u,|)
#define LO11_E0(pid) LO11_E(pid,^0u)
#define LO11_E1(pid) LO11_E(pid,^1u)
ALWAYS_INLINE u32 bool_chk_f14_lo11_8pfx(
u32 ca1, u32 ca2, u32 ce1, u32 ce2,
u32 mar_b, u32 mar_x, u32 mal_b, u32 mal_x,
u32 cer_b, u32 cer_e, u32 cel_b, u32 cel_e, u32 rhs14) {
u32 c0_0=(ca1>>0u)&1u,c1_0=(ca2>>0u)&1u,c2_0=(ce1>>0u)&1u,c3_0=(ce2>>0u)&1u,mb0=(mar_b>>0u)&1u,mx0=(mar_x>>0u)&1u,lb0=(mal_b>>0u)&1u,lx0=(mal_x>>0u)&1u,rb0=(cer_b>>0u)&1u,re0=(cer_e>>0u)&1u,cb0=(cel_b>>0u)&1u,le0=(cel_e>>0u)&1u,rh0=(rhs14>>0u)&1u;
u32 c0_1=(ca1>>1u)&1u,c1_1=(ca2>>1u)&1u,c2_1=(ce1>>1u)&1u,c3_1=(ce2>>1u)&1u,mb1=(mar_b>>1u)&1u,mx1=(mar_x>>1u)&1u,lb1=(mal_b>>1u)&1u,lx1=(mal_x>>1u)&1u,rb1=(cer_b>>1u)&1u,re1=(cer_e>>1u)&1u,cb1=(cel_b>>1u)&1u,le1=(cel_e>>1u)&1u,rh1=(rhs14>>1u)&1u;
u32 c0_2=(ca1>>2u)&1u,c1_2=(ca2>>2u)&1u,c2_2=(ce1>>2u)&1u,c3_2=(ce2>>2u)&1u,mb2=(mar_b>>2u)&1u,mx2=(mar_x>>2u)&1u,lb2=(mal_b>>2u)&1u,lx2=(mal_x>>2u)&1u,rb2=(cer_b>>2u)&1u,re2=(cer_e>>2u)&1u,cb2=(cel_b>>2u)&1u,le2=(cel_e>>2u)&1u,rh2=(rhs14>>2u)&1u;
u32 c0_3=(ca1>>3u)&1u,c1_3=(ca2>>3u)&1u,c2_3=(ce1>>3u)&1u,c3_3=(ce2>>3u)&1u,mb3=(mar_b>>3u)&1u,mx3=(mar_x>>3u)&1u,lb3=(mal_b>>3u)&1u,lx3=(mal_x>>3u)&1u,rb3=(cer_b>>3u)&1u,re3=(cer_e>>3u)&1u,cb3=(cel_b>>3u)&1u,le3=(cel_e>>3u)&1u,rh3=(rhs14>>3u)&1u;
u32 c0_4=(ca1>>4u)&1u,c1_4=(ca2>>4u)&1u,c2_4=(ce1>>4u)&1u,c3_4=(ce2>>4u)&1u,mb4=(mar_b>>4u)&1u,mx4=(mar_x>>4u)&1u,lb4=(mal_b>>4u)&1u,lx4=(mal_x>>4u)&1u,rb4=(cer_b>>4u)&1u,re4=(cer_e>>4u)&1u,cb4=(cel_b>>4u)&1u,le4=(cel_e>>4u)&1u,rh4=(rhs14>>4u)&1u;
u32 c0_5=(ca1>>5u)&1u,c1_5=(ca2>>5u)&1u,c2_5=(ce1>>5u)&1u,c3_5=(ce2>>5u)&1u,mb5=(mar_b>>5u)&1u,mx5=(mar_x>>5u)&1u,lb5=(mal_b>>5u)&1u,lx5=(mal_x>>5u)&1u,rb5=(cer_b>>5u)&1u,re5=(cer_e>>5u)&1u,cb5=(cel_b>>5u)&1u,le5=(cel_e>>5u)&1u,rh5=(rhs14>>5u)&1u;
u32 c0_6=(ca1>>6u)&1u,c1_6=(ca2>>6u)&1u,c2_6=(ce1>>6u)&1u,c3_6=(ce2>>6u)&1u,mb6=(mar_b>>6u)&1u,mx6=(mar_x>>6u)&1u,lb6=(mal_b>>6u)&1u,lx6=(mal_x>>6u)&1u,rb6=(cer_b>>6u)&1u,re6=(cer_e>>6u)&1u,cb6=(cel_b>>6u)&1u,le6=(cel_e>>6u)&1u,rh6=(rhs14>>6u)&1u;
u32 c0_7=(ca1>>7u)&1u,c1_7=(ca2>>7u)&1u,c2_7=(ce1>>7u)&1u,c3_7=(ce2>>7u)&1u,mb7=(mar_b>>7u)&1u,mx7=(mar_x>>7u)&1u,lb7=(mal_b>>7u)&1u,lx7=(mal_x>>7u)&1u,rb7=(cer_b>>7u)&1u,re7=(cer_e>>7u)&1u,cb7=(cel_b>>7u)&1u,le7=(cel_e>>7u)&1u,rh7=(rhs14>>7u)&1u;
u32 c0_8=(ca1>>8u)&1u,c1_8=(ca2>>8u)&1u,c2_8=(ce1>>8u)&1u,c3_8=(ce2>>8u)&1u,mb8=(mar_b>>8u)&1u,mx8=(mar_x>>8u)&1u,lb8=(mal_b>>8u)&1u,lx8=(mal_x>>8u)&1u,rb8=(cer_b>>8u)&1u,re8=(cer_e>>8u)&1u,cb8=(cel_b>>8u)&1u,le8=(cel_e>>8u)&1u,rh8=(rhs14>>8u)&1u;
u32 c0_9=(ca1>>9u)&1u,c1_9=(ca2>>9u)&1u,c2_9=(ce1>>9u)&1u,c3_9=(ce2>>9u)&1u,mb9=(mar_b>>9u)&1u,mx9=(mar_x>>9u)&1u,lb9=(mal_b>>9u)&1u,lx9=(mal_x>>9u)&1u,rb9=(cer_b>>9u)&1u,re9=(cer_e>>9u)&1u,cb9=(cel_b>>9u)&1u,le9=(cel_e>>9u)&1u,rh9=(rhs14>>9u)&1u;
u32 c0_10=(ca1>>10u)&1u,c1_10=(ca2>>10u)&1u,c2_10=(ce1>>10u)&1u,c3_10=(ce2>>10u)&1u,mb10=(mar_b>>10u)&1u,mx10=(mar_x>>10u)&1u,lb10=(mal_b>>10u)&1u,lx10=(mal_x>>10u)&1u,rb10=(cer_b>>10u)&1u,re10=(cer_e>>10u)&1u,cb10=(cel_b>>10u)&1u,le10=(cel_e>>10u)&1u,rh10=(rhs14>>10u)&1u;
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
LO11_S0(1,0,0); LO11_S0(1,1,1);
LO11_S1(2,2,0); LO11_S1(2,3,1); LO11_S0(2,0,0); LO11_S0(2,1,1);
LO11_S1(3,0,0); LO11_S1(3,1,1); LO11_S1(3,2,2); LO11_S1(3,3,3);
LO11_S1(4,0,0); LO11_S1(4,1,1); LO11_S1(4,2,2); LO11_S1(4,3,3);
LO11_S1(5,0,0); LO11_S1(5,1,1); LO11_S1(5,2,2); LO11_S1(5,3,3);
LO11_S1(6,0,0); LO11_S1(6,1,1); LO11_S1(6,2,2); LO11_S1(6,3,3);
LO11_S1(7,4,0); LO11_S1(7,5,1); LO11_S1(7,6,2); LO11_S1(7,7,3); LO11_S0(7,0,0); LO11_S0(7,1,1); LO11_S0(7,2,2); LO11_S0(7,3,3);
LO11_S0(8,0,0); LO11_S0(8,1,1); LO11_S0(8,2,2); LO11_S0(8,3,3); LO11_S0(8,4,4); LO11_S0(8,5,5); LO11_S0(8,6,6); LO11_S0(8,7,7);
LO11_S0(9,0,0); LO11_S0(9,1,1); LO11_S1(9,2,2); LO11_S1(9,3,3); LO11_S0(9,4,4); LO11_S0(9,5,5); LO11_S1(9,6,6); LO11_S1(9,7,7);
LO11_E1(0); LO11_E1(1); LO11_E1(2); LO11_E1(3); LO11_E1(4); LO11_E1(5); LO11_E1(6); LO11_E1(7);
return (p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok);
}
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
u32 s0_ = p1 ^ p2, c_ab = p1 & p2;
u32 gx = g1 ^ g2;
u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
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
u32 m10 = (t2 & (~t1)) & 0xFFFFu, m11 = (t2 & t1) & 0xFFFFu;
u32 c0 = ((~p_odd) & 0xFFFFu) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
u32 c2 = ((~p_odd) & 0xFFFFu) & mid;
u32 c1 = p_odd & mid;
u32 c3 = p_odd & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}
ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
u32 br_m = br ? 0xFFFFu : 0u;
u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u;
u32 A0 = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u;
u32 B0 = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u;
u32 C0 = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u;
u32 D0 = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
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
u32 br_m = br_ ? 0xFFFFu : 0u;
u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
u32 A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
u32 B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
u32 C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
u32 D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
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
u32 br_m = br_ ? 0xFFFFu : 0u;
u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
u32 A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
u32 B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
u32 C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
u32 D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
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
if (fmode == 13u) {
ok = (((ds0_add(w, R42_DW13) + R42_DW12) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
} else if (fmode == 12u) {
ok = (((ds0_add(w, R42_DW12) + R42_DW11 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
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
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, w256_u32_t *out_w, u32 out_cap) {
u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
u32 dW_lo18 = dW & 0x3FFFFu;
u32 dw_sh = dW >> 18u, k_sh = K_tgt;
for (u32 b = 0u; b < 11u; b++) {
g_s3_dw_hi[b].v = (u8)(dw_sh & 1u);
g_s3_k_lo[b].v = (u8)(k_sh & 1u);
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
g_s3_chd[b].v = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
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
u32 dwh = (u32)g_s3_dw_hi[b].v, s0lb = (u32)g_s3_s0L_b[b].v, s0rb = (u32)g_s3_s0R_b[b].v;
u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
for (u32 s = 0u; s < 8u; s++) {
if (g_s3_dp[(b << 3u) | s].v) {
u32 cw = (s >> 2u) & 1u;
for (u32 wb = 0u; wb < 2u; wb++) {
u32 sr = wb + dwh + cw;
u32 rb = sr & 1u, ncw = sr >> 1u;
u32 sum_u = dch_u + (s & 3u) + (s0lb ^ wb) - (s0rb ^ rb);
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
u32 dwh = (u32)g_s3_dw_hi[b].v, s0lb = (u32)g_s3_s0L_b[b].v, s0rb = (u32)g_s3_s0R_b[b].v;
u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
for (u32 s = 0u; s < 8u; s++) {
if (g_s3_dp[(b << 3u) | s].v) {
u32 cw = (s >> 2u) & 1u;
for (u32 wb = 0u; wb < 2u; wb++) {
u32 sr = wb + dwh + cw;
u32 rb = sr & 1u, ncw = sr >> 1u;
u32 sum_u = dch_u + (s & 3u) + (s0lb ^ wb) - (s0rb ^ rb);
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
out_w[n_found++].v = w;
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
LOCAL_NOINLINE f7_res_t count_f7_t2p8(u32 d7) {
f7_res_t res; res.ok = 0u; res.card = 0u; res.wit = 0u; res.m_fix = 0u; res.v_fix = 1u;
for (u32 j = 0u; j < 24u; j++) {
u32 D = R42_T7_D_0;
if (j == 1u) D = R42_T7_D_1; else if (j == 2u) D = R42_T7_D_2; else if (j == 3u) D = R42_T7_D_3;
else if (j == 4u) D = R42_T7_D_4; else if (j == 5u) D = R42_T7_D_5; else if (j == 6u) D = R42_T7_D_6;
else if (j == 7u) D = R42_T7_D_7; else if (j == 8u) D = R42_T7_D_8; else if (j == 9u) D = R42_T7_D_9;
else if (j == 10u) D = R42_T7_D_10; else if (j == 11u) D = R42_T7_D_11; else if (j == 12u) D = R42_T7_D_12;
else if (j == 13u) D = R42_T7_D_13; else if (j == 14u) D = R42_T7_D_14; else if (j == 15u) D = R42_T7_D_15;
else if (j == 16u) D = R42_T7_D_16; else if (j == 17u) D = R42_T7_D_17; else if (j == 18u) D = R42_T7_D_18;
else if (j == 19u) D = R42_T7_D_19; else if (j == 20u) D = R42_T7_D_20; else if (j == 21u) D = R42_T7_D_21;
else if (j == 22u) D = R42_T7_D_22; else if (j == 23u) D = R42_T7_D_23;
u32 c = d7 ^ D;
if (c & 1u) continue;
u32 fix = (d7 ^ c) & 0x7FFFFFFFu;
if ((((c >> 1u) ^ d7) & (~fix & 0x7FFFFFFFu)) != 0u) continue;
for (u32 b = 0u; b < 32u; b++) { g_f7_piv_m[b].v = 0u; g_f7_piv_v[b].v = 0u; }
u32 rank = 0u, bit_m = 1u, fm = fix, cv = c >> 1u;
for (u32 b = 0u; b < 31u; b++) {
if (fm & 1u) {
g_f7_piv_m[b].v = bit_m;
g_f7_piv_v[b].v = cv & 1u;
rank++;
}
bit_m <<= 1u; fm >>= 1u; cv >>= 1u;
}
u32 m7 = 0x00008000u, m18 = 0x04000000u, m3 = 0x00000800u;
u32 ok = 1u;
for (u32 k = 0u; k < 24u; k++) {
if (k <= j && ok) {
u32 m = m7 ^ m18 ^ m3;
u32 v = (j < 23u && k == j) ? 0u : 1u;
u32 pbit = 0x80000000u, ins = 0u;
for (u32 step = 0u; step < 32u; step++) {
u32 p = 31u - step;
if (!ins && (m & pbit)) {
u32 pm = g_f7_piv_m[p].v;
if (pm != 0u) {
m ^= pm;
v ^= g_f7_piv_v[p].v;
} else {
g_f7_piv_m[p].v = m;
g_f7_piv_v[p].v = v;
rank++;
ins = 1u;
}
}
pbit >>= 1u;
}
if (!ins && v != 0u) ok = 0u;
}
m7 = rl32_1(m7); m18 = rl32_1(m18); m3 <<= 1u;
}
if (!ok || rank == 0u || rank > 17u) continue;
u32 sh_add = 1u, nullity = 32u - rank;
for (u32 q = 0u; q < 31u; q++) { if (q < nullity) sh_add <<= 1u; }
u32 w = 0u, bit_p = 1u;
for (u32 p = 0u; p < 32u; p++) {
u32 pm = g_f7_piv_m[p].v;
if (pm != 0u) {
u32 x = pm & w;
x ^= (x >> 16u); x ^= (x >> 8u); x ^= (x >> 4u); x ^= (x >> 2u); x ^= (x >> 1u);
if (g_f7_piv_v[p].v ^ (x & 1u)) w |= bit_p;
}
bit_p <<= 1u;
}
res.ok = 1u; res.card = sh_add; res.wit = w;
res.m_fix = fix; res.v_fix = (c >> 1u) & fix;
return res;
}
return res;
}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8], const u32 WL[16], const u32 WR[16], u32 w16_core) {
v5_core_chk_t out_chk = { 0u, {0u,0u,0u,0u,0u,0u,0u,0u} };
u32 L[8], R[8];
L[0]=S6[0]; L[1]=S6[1]; L[2]=S6[2]; L[3]=S6[3]; L[4]=S6[4]; L[5]=S6[5]; L[6]=S6[6]; L[7]=S6[7];
R[0]=S6[0]; R[1]=S6[1]; R[2]=S6[2]; R[3]=S6[3]; R[4]=S6[4]; R[5]=S6[5]; R[6]=S6[6]; R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
} while (0)
V42_STEP(SHA256_K_6, WL[6], WR[6]); V42_STEP(SHA256_K_7, WL[7], WR[7]); V42_STEP(SHA256_K_8, WL[8], WR[8]);
V42_STEP(SHA256_K_9, WL[9], WR[9]); V42_STEP(SHA256_K_10, WL[10], WR[10]); V42_STEP(SHA256_K_11, WL[11], WR[11]);
V42_STEP(SHA256_K_12, WL[12], WR[12]); V42_STEP(SHA256_K_13, WL[13], WR[13]); V42_STEP(SHA256_K_14, WL[14], WR[14]);
V42_STEP(SHA256_K_15, WL[15], WR[15]);
V42_STEP(SHA256_K_16, w16_core, w16_core + R42_DW16);
V42_STEP(SHA256_K_17, R42_W17_L, R42_W17_L + R42_DW17);
out_chk.L17[0]=L[0]; out_chk.L17[1]=L[1]; out_chk.L17[2]=L[2]; out_chk.L17[3]=L[3];
out_chk.L17[4]=L[4]; out_chk.L17[5]=L[5]; out_chk.L17[6]=L[6]; out_chk.L17[7]=L[7];
u32 cg_bad = ((L[0] & CG25_C0M) ^ CG25_C0V) | ((L[4] & CG25_C2M) ^ CG25_C2V) | (((L[6] - CORE_DE18) & CG25_C4V) ^ CG25_C4V);
V42_STEP(SHA256_K_18, R42_W18_REF, R42_W18_REF + B31_DK);
#undef V42_STEP
u32 bad = 0u;
bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
bad |= ((L[4] & CORE_ME4_1Q) ^ CORE_VE4_1Q);
bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
bad |= ((L[3] ^ R[3]) ^ B31_DK);
bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
bad |= ((L[7] - R[7]) ^ CORE_DE18);
bad |= ((L[0] - R42_W18_REF) ^ RING_CA) | ((L[4] - R42_W18_REF) ^ RING_CE);
bad |= cg_bad;
if (bad != 0u) return out_chk;
u32 w3 = 0x33333333u;
u32 w2 = R42_W18_REF - s1(w16_core) - WL[11] - s0(w3);
u32 w1 = R42_W17_L - s1(WL[15]) - WL[10] - s0(w2);
u32 w0 = w16_core - s1(WL[14]) - WL[9] - s0(w1);
u32 ML[29], MR[29];
ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
ML[4]=0x44444444u; MR[4]=0x44444444u; ML[5]=0x55555555u; MR[5]=0x55555555u;
ML[6]=WL[6]; MR[6]=WR[6]; ML[7]=WL[7]; MR[7]=WR[7]; ML[8]=WL[8]; MR[8]=WR[8];
ML[9]=WL[9]; MR[9]=WR[9]; ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11];
ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14];
ML[15]=WL[15]; MR[15]=WR[15];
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
u32 sbad = 0u;
sbad |= ((MR[16] - ML[16]) ^ R42_DW16) & P1_FIBER_MASK;
sbad |= ((MR[17] - ML[17]) ^ R42_DW17) & P1_FIBER_MASK;
sbad |= ((MR[18] - ML[18]) ^ B31_DK) & P1_FIBER_MASK;
sbad |= ((MR[19] - ML[19]) | (MR[20] - ML[20]) | (MR[21] - ML[21])) & P1_FIBER_MASK;
sbad |= ((MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26])) & P1_FIBER_MASK;
sbad |= ((MR[27] - ML[27]) ^ B31_DK) & P1_FIBER_MASK;
sbad |= (MR[28] - ML[28]) & P1_FIBER_MASK;
u32 y14 = ds0_add(WL[14], R42_DW14) + R42_DW13;
u32 f14_ok = ((((y14 + IMG_DS1_4) & P1_FIBER_MASK) == 0u) ||
(((y14 + IMG_DS1_5) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
if (!f14_ok) sbad |= 1u;
sbad |= (ds0_add(WL[6], R42_DW6) - R42_NEG_DW14) & P1_FIBER_MASK;
sbad |= (ds0_add(WL[7], WR[7] - WL[7]) - R42_T7_WT1) & P1_FIBER_MASK;
sbad |= (ds0_add(WL[15], R42_DW15) + R42_DW14) & P1_FIBER_MASK;
sbad |= (ds0_add(w16_core, R42_DW16) + R42_DW15) & P1_FIBER_MASK;
sbad |= (ds1_add(w16_core, R42_DW16) + R42_DW11 - B31_DK) & P1_FIBER_MASK;
sbad |= (ds0_add(R42_W17_L, R42_DW17) + R42_DW16) & P1_FIBER_MASK;
sbad |= (ds0_add(R42_W18_REF, B31_DK) + R42_DW17) & P1_FIBER_MASK;
if (sbad != 0u) return out_chk;
out_chk.ok = 1u;
return out_chk;
}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void) {
f14_surv_t sv = g_surv_f14;
u32 EL11 = sv.EL11_b - sv.w15, ER11 = sv.ER11_b - sv.w15;
u32 AL7 = EL11 - sv.T1_11_L, AR7 = ER11 - sv.T1_11_R;
u32 T1_10_L = sv.T1_10_Lb - MAJ(sv.AL9, sv.AL8, AL7);
u32 T1_10_R = sv.T1_10_Rb - MAJ(sv.AR9, sv.AR8, AR7);
u32 CE10_L = sv.CE10_Lb - CH(sv.EL13, sv.EL12, EL11);
u32 CE10_R = sv.CE10_Rb - CH(sv.ER13, sv.ER12, ER11);
u32 EL10 = CE10_L - sv.w14, ER10 = CE10_R - (sv.w14 + R42_DW14);
u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
u32 T1_9_L = sv.AL9 - S0(sv.AL8) - MAJ(sv.AL8, AL7, AL6);
u32 T1_9_R = sv.AR9 - S0(sv.AR8) - MAJ(sv.AR8, AR7, AR6);
u32 CE9_L = sv.T1_13_L - S1(sv.EL12) - CH(sv.EL12, EL11, EL10) - SHA256_K_13;
u32 CE9_R = sv.T1_13_R - S1(sv.ER12) - CH(sv.ER12, ER11, ER10) - SHA256_K_13;
u32 rhs13 = ((sv.AR8 - sv.AL8) - (S0(AR7) - S0(AL7))) - ((sv.T1_12_R - sv.T1_12_L) - (S1(ER11) - S1(EL11)) - R42_DW12);
lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, CE9_R - T1_9_R - R42_DW13, CE9_L - T1_9_L, CE9_R - R42_DW13, CE9_L, rhs13};
if (!bitwave_lsb_exists_full(eq13)) return 0u;
u32 n13 = extract_lsbeq_fiber(eq13, 13u, g_r13_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
u32 dW10 = R42_DW17 - ds1_add(sv.w15, R42_DW15);
u32 dW9 = R42_DW16 - ds1_add(sv.w14, R42_DW14);
u32 y11 = 0u - dW10;
u32 y10 = B31_DK - dW9;
for (u32 i13 = 0u; i13 < n13 && g_win_n_eq12 < P1_CAP_EQ12 && g_win_n_s3 < P1_CAP_S3 && !g_win_got_core; i13++) {
u32 w13 = g_r13_buf[i13].v;
u32 EL9 = CE9_L - w13, ER9 = CE9_R - (w13 + R42_DW13);
u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
if (AL5 != AR5) continue;
u32 T1_8_L = sv.AL8 - S0(AL7) - MAJ(AL7, AL6, AL5);
u32 T1_8_R = sv.AR8 - S0(AR7) - MAJ(AR7, AR6, AR5);
u32 CE8_L = sv.T1_12_L - S1(EL11) - CH(EL11, EL10, EL9) - SHA256_K_12;
u32 CE8_R = sv.T1_12_R - S1(ER11) - CH(ER11, ER10, ER9) - SHA256_K_12;
u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((sv.T1_11_R - sv.T1_11_L) - (S1(ER10) - S1(EL10)) - R42_DW11);
lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - R42_DW12, CE8_L - T1_8_L, CE8_R - R42_DW12, CE8_L, rhs12};
if (!bitwave_lsb_exists_full(eq12)) continue;
g_win_n_eq12++;
u32 n12 = extract_lsbeq_fiber(eq12, 12u, g_r12_buf, P1_OUT_CAP_R12, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
for (u32 i12 = 0u; i12 < n12 && g_win_n_r11 < P1_CAP_R11 && g_win_n_s3 < P1_CAP_S3 && !g_win_got_core; i12++) {
u32 w12 = g_r12_buf[i12].v;
u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + R42_DW12);
u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
if (AL4 != AR4) continue;
u32 T1_7_L = AL7 - S0(AL6) - MAJ(AL6, AL5, AL4);
u32 T1_7_R = AR7 - S0(AR6) - MAJ(AR6, AR5, AL4);
u32 CE7_L = sv.T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K_11;
u32 CE7_R = sv.T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K_11;
if ((CE7_R - CE7_L - R42_DW11) != (T1_7_R - T1_7_L)) continue;
g_win_n_r11++;
u32 rhs11 = (T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - R42_DW6 - dW10;
root1_t r11 = find_rch_exact(ER9, ER8, EL9, EL8, CE7_R - R42_DW11, CE7_L, rhs11, R42_DW11, y11);
if (!r11.ok) continue;
u32 w11 = r11.w;
u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + R42_DW11);
u32 A3 = EL7 - T1_7_L;
u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, A3);
u32 CE6_L = T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K_10;
u32 CE6_R = T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K_10;
if ((CE6_R - CE6_L - dW10) != R42_DW6) continue;
if (g_win_n_r10 >= P1_CAP_R10) continue;
g_win_n_r10++;
u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
root1_t r10 = find_rch_exact(ER8, ER7, EL8, EL7, CE6_R - dW10, CE6_L, rhs10, dW10, y10);
if (!r10.ok) continue;
u32 w10 = r10.w;
u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + dW10);
if ((ER6 - EL6) != R42_DW6) continue;
u32 rhs8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6));
u32 A2 = EL6 - T1_6_L;
u32 CE5_L = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K_9;
u32 CE5_R = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K_9;
if ((CE5_R - CE5_L) != dW9) continue;
g_win_n_s3++;
u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) + R42_DW17;
u32 nw9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, dW9, K9, sv.t4, g_s3_w9, P1_S3_ROOT_CAP);
for (u32 j9 = 0u; j9 < nw9 && g_win_n_r8 < P1_CAP_R8 && !g_win_got_core; j9++) {
u32 w9 = g_s3_w9[j9].v, w9_R = w9 + dW9, dW8 = 0u - R42_DW17 - ds0_add(w9, dW9);
u32 E5 = CE5_L - w9;
u32 CE4_L = T1_8_L - S1(EL7) - CH(EL7, EL6, E5) - SHA256_K_8;
u32 CE4_R = T1_8_R - S1(ER7) - CH(ER7, ER6, E5) - SHA256_K_8;
if ((CE4_R - CE4_L) != dW8) continue;
g_win_n_r8++;
u32 K8 = rhs8 + R42_DW16;
u32 nw8 = scan_ch_s0_all(ER6, E5, EL6, E5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x9e3779b9u, g_s3_w8, P1_S3_ROOT_CAP);
for (u32 j8 = 0u; j8 < nw8 && g_win_n_f7 < P1_CAP_F7 && !g_win_got_core; j8++) {
g_win_n_f7++;
u32 w8 = g_s3_w8[j8].v, w8_R = w8 + dW8;
u32 E4 = CE4_L - w8;
u32 dW7 = 0u - R42_DW16 - ds0_add(w8, dW8);
f7_res_t f7 = count_f7_t2p8(dW7);
if (!f7.ok) continue;
u32 w6 = R42_W6_WIT, w7 = f7.wit, w7_R = w7 + dW7;
u32 E3 = T1_7_L - S1(EL6) - CH(EL6, E5, E4) - SHA256_K_7 - w7;
u32 E2 = T1_6_L - S1(E5) - CH(E5, E4, E3) - SHA256_K_6 - w6;
u32 S6[8] = {AL5, AL4, A3, A2, E5, E4, E3, E2};
u32 WL[16] = {0u, 0u, 0u, 0u, 0u, 0u, w6, w7, w8, w9, w10, w11, w12, w13, sv.w14, sv.w15};
u32 WR[16] = {0u, 0u, 0u, 0u, 0u, 0u, w6 + R42_DW6, w7_R, w8_R, w9_R, w10 + dW10,
w11 + R42_DW11, w12 + R42_DW12, w13 + R42_DW13, sv.w14 + R42_DW14, sv.w15 + R42_DW15};
v5_core_chk_t vc = verify_phase1_core_r42(S6, WL, WR, sv.w16);
if (!vc.ok) continue;
if (g_ncores < R42_MAX_CORES) {
u32 a9 = S6[0], a8 = S6[1], a7 = S6[2], a6 = S6[3], e9 = S6[4], e8 = S6[5];
u32 a5 = e9 - a9 + S0(a8) + MAJ(a8, a7, a6);
u32 a4 = e8 - a8 + S0(a7) + MAJ(a7, a6, a5);
u32 cg_iv = SHA256_IV_0 + a7 - (S0(a6) + MAJ(a6, a5, a4));
u32 c7_base = w7 + S6[6] - cg_iv;
u32 c6_base = w6 + S6[7] + CH(S6[4], S6[5], S6[6]) - (SHA256_IV_1 + a6 - S0(a5));
u64 key = (((u64)c7_base) << 32u) | (u64)sv.w16;
u32 dup = 0u;
for (u32 di = 0u; di < g_ncores; di++) {
if (g_c_KEY[di].v == key) dup = 1u;
}
if (!dup) {
u32 ci = g_ncores++;
g_c_KEY[ci].v = key;
g_c_C7B[ci].v = c7_base;
g_c_MF[ci].v = f7.m_fix;
g_c_VF[ci].v = f7.v_fix;
g_c_DW7[ci].v = dW7;
g_c_C6B[ci].v = c6_base;
g_c_CGIV[ci].v = cg_iv;
g_c_M54B[ci].v = a5 & a4;
g_c_M54X[ci].v = a5 ^ a4;
g_c_CH54B[ci].v = S6[4] & S6[5];
g_c_CH54X[ci].v = ~S6[4];
g_c_S6_0[ci].v = S6[0]; g_c_S6_1[ci].v = S6[1]; g_c_S6_2[ci].v = S6[2]; g_c_S6_3[ci].v = S6[3];
g_c_S6_4[ci].v = S6[4]; g_c_S6_5[ci].v = S6[5]; g_c_S6_6[ci].v = S6[6]; g_c_S6_7[ci].v = S6[7];
g_c_WL_6[ci].v = WL[6]; g_c_WL_7[ci].v = WL[7]; g_c_WL_8[ci].v = WL[8]; g_c_WL_9[ci].v = WL[9];
g_c_WL_10[ci].v = WL[10]; g_c_WL_11[ci].v = WL[11]; g_c_WL_12[ci].v = WL[12]; g_c_WL_13[ci].v = WL[13];
g_c_WL_14[ci].v = WL[14]; g_c_WL_15[ci].v = WL[15];
g_c_W16[ci].v = sv.w16;
g_c_WR_8[ci].v = WR[8]; g_c_WR_9[ci].v = WR[9]; g_c_WR_10[ci].v = WR[10];
g_c_L17_0[ci].v = vc.L17[0]; g_c_L17_1[ci].v = vc.L17[1]; g_c_L17_2[ci].v = vc.L17[2]; g_c_L17_3[ci].v = vc.L17[3];
g_c_L17_4[ci].v = vc.L17[4]; g_c_L17_5[ci].v = vc.L17[5]; g_c_L17_6[ci].v = vc.L17[6]; g_c_L17_7[ci].v = vc.L17[7];
g_win_got_core = 1u;
return (g_ncores >= R42_MAX_CORES) ? 1u : 0u;
}
}
}
}
}
}
return 0u;
}
static r42v5g_outer_t g_p1_o;
static u32 g_out_AL10, g_out_AR10, g_out_T1_14_L, g_out_T1_14_R, g_out_T1_13_L, g_out_T1_13_R;
static u32 g_out_T1_10_Lb, g_out_T1_10_Rb, g_out_CE10_Lb, g_out_CE10_Rb;
static u64 g_p1_n_f14;
static u32 g_p1_found_core;
static u32 g_p1_q_lo, g_p1_p15_lo, g_p1_p16_lo, g_p1_ex1_lo;
static u32 g_p1_q_hi, g_p1_p15_hi, g_p1_p16_hi, g_p1_ex1_hi, g_p1_out_eq15, g_p1_out_f14_lo11;
static u64 g_win_q_hi, g_win_p15_hi, g_win_p16_hi, g_win_ex1_hi;
static u64 g_win_eq15, g_win_f14_lo11;
static u32 g_f14_ca1, g_f14_ca2, g_f14_ce1, g_f14_ce2;
static u32 g_f14_mar_b, g_f14_mar_x, g_f14_mal_b, g_f14_mal_x;
static u32 g_f14_cer_b, g_f14_cer_e, g_f14_cel_b, g_f14_cel_e, g_f14_rhs14;
static u32 g_f14_AL8, g_f14_AR8, g_f14_EL12, g_f14_ER12;
static u32 g_f14_T1_11_L, g_f14_T1_11_R, g_f14_EL11_b, g_f14_ER11_b, g_f14_cw15, g_f14_cw16;
static u32 g_p1_cc_0, g_p1_cc_1, g_p1_cc_2, g_p1_cc_3, g_p1_cc_4, g_p1_cc_5, g_p1_cc_6, g_p1_cc_7, g_p1_cc_8, g_p1_cc_9, g_p1_cc_10, g_p1_cc_11, g_p1_cc_12, g_p1_cc_13, g_p1_cc_14, g_p1_cc_15;
static u32 g_p1_cc_16, g_p1_cc_17, g_p1_cc_18, g_p1_cc_19, g_p1_cc_20, g_p1_cc_21, g_p1_cc_22, g_p1_cc_23, g_p1_cc_24, g_p1_cc_25, g_p1_cc_26, g_p1_cc_27, g_p1_cc_28, g_p1_cc_29, g_p1_cc_30, g_p1_cc_31;
static u32 g_p1_cc_32, g_p1_cc_33, g_p1_cc_34, g_p1_cc_35, g_p1_cc_36, g_p1_cc_37, g_p1_cc_38, g_p1_cc_39, g_p1_cc_40, g_p1_cc_41, g_p1_cc_42, g_p1_cc_43, g_p1_cc_44, g_p1_cc_45, g_p1_cc_46, g_p1_cc_47;
static u32 g_in_A17, g_in_db, g_in_gb, g_in_hb, g_in_ER15, g_in_AL15;
ALWAYS_INLINE void bool_unpack_r42_outer_0(void) {
g_in_A17 = 0xf21c12c4u | ((g_p1_cc_0 & 0x1u) << 1u) | (((g_p1_cc_0 >> 1u) & 0x1u) << 3u) | (((g_p1_cc_0 >> 2u) & 0x1u) << 5u) | (((g_p1_cc_0 >> 3u) & 0x1u) << 8u) | (((g_p1_cc_0 >> 4u) & 0x1u) << 11u) | (((g_p1_cc_0 >> 5u) & 0x7u) << 13u) | (((g_p1_cc_0 >> 8u) & 0x1u) << 17u) | (((g_p1_cc_0 >> 9u) & 0x1u) << 22u) | (((g_p1_cc_0 >> 10u) & 0x1u) << 24u) | (((g_p1_cc_0 >> 11u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_0 >> 12u) & 0x3fu) | (((g_p1_cc_0 >> 18u) & 0x3u) << 7u) | (((g_p1_cc_0 >> 20u) & 0xffu) << 10u) | (((g_p1_cc_0 >> 28u) & 0x1u) << 19u) | (((g_p1_cc_0 >> 29u) & 0x7u) << 21u) | ((g_p1_cc_1 & 0x1u) << 24u) | (((g_p1_cc_1 >> 1u) & 0x7u) << 26u) | (((g_p1_cc_1 >> 4u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_1 >> 6u) & 0x3u) | (((g_p1_cc_1 >> 8u) & 0x1u) << 3u) | (((g_p1_cc_1 >> 9u) & 0x3u) << 5u) | (((g_p1_cc_1 >> 11u) & 0x1u) << 8u) | (((g_p1_cc_1 >> 12u) & 0x1u) << 11u) | (((g_p1_cc_1 >> 13u) & 0x3u) << 14u) | (((g_p1_cc_1 >> 15u) & 0x3u) << 17u) | (((g_p1_cc_1 >> 17u) & 0x1u) << 20u) | (((g_p1_cc_1 >> 18u) & 0x1u) << 22u) | (((g_p1_cc_1 >> 19u) & 0xfu) << 24u) | (((g_p1_cc_1 >> 23u) & 0x1u) << 29u) | (((g_p1_cc_1 >> 24u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_1 >> 25u) & 0x7fu) | ((g_p1_cc_2 & 0x3u) << 7u) | (((g_p1_cc_2 >> 2u) & 0xffu) << 10u) | (((g_p1_cc_2 >> 10u) & 0x3ffu) << 19u) | (((g_p1_cc_2 >> 20u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_2 >> 22u) & 0x1ffu) | (((g_p1_cc_2 >> 31u) & 0x1u) << 10u) | ((g_p1_cc_3 & 0x7ffffu) << 11u) | (((g_p1_cc_3 >> 19u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_3 >> 20u) & 0xfffu) | ((g_p1_cc_4 & 0xfffffu) << 12u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_4 >> 20u) & 0x1u) << 1u) | (((g_p1_cc_4 >> 21u) & 0x1u) << 3u) | (((g_p1_cc_4 >> 22u) & 0x1u) << 5u) | (((g_p1_cc_4 >> 23u) & 0x1u) << 8u) | (((g_p1_cc_4 >> 24u) & 0x1u) << 11u) | (((g_p1_cc_4 >> 25u) & 0x7u) << 13u) | (((g_p1_cc_4 >> 28u) & 0x1u) << 17u) | (((g_p1_cc_4 >> 29u) & 0x1u) << 22u) | (((g_p1_cc_4 >> 30u) & 0x1u) << 24u) | (((g_p1_cc_4 >> 31u) & 0x1u) << 26u);
g_in_db = (g_p1_cc_5 & 0x3fu) | (((g_p1_cc_5 >> 6u) & 0x3u) << 7u) | (((g_p1_cc_5 >> 8u) & 0xffu) << 10u) | (((g_p1_cc_5 >> 16u) & 0x1u) << 19u) | (((g_p1_cc_5 >> 17u) & 0xfu) << 21u) | (((g_p1_cc_5 >> 21u) & 0x7u) << 26u) | (((g_p1_cc_5 >> 24u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_5 >> 26u) & 0x3u) | (((g_p1_cc_5 >> 28u) & 0x1u) << 3u) | (((g_p1_cc_5 >> 29u) & 0x3u) << 5u) | (((g_p1_cc_5 >> 31u) & 0x1u) << 8u) | ((g_p1_cc_6 & 0x1u) << 11u) | (((g_p1_cc_6 >> 1u) & 0x3u) << 14u) | (((g_p1_cc_6 >> 3u) & 0x3u) << 17u) | (((g_p1_cc_6 >> 5u) & 0x1u) << 20u) | (((g_p1_cc_6 >> 6u) & 0x1u) << 22u) | (((g_p1_cc_6 >> 7u) & 0xfu) << 24u) | (((g_p1_cc_6 >> 11u) & 0x1u) << 29u) | (((g_p1_cc_6 >> 12u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_6 >> 13u) & 0x1ffu) | (((g_p1_cc_6 >> 22u) & 0xffu) << 10u) | (((g_p1_cc_6 >> 30u) & 0x3u) << 19u) | ((g_p1_cc_7 & 0xffu) << 21u) | (((g_p1_cc_7 >> 8u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_7 >> 10u) & 0x1ffu) | (((g_p1_cc_7 >> 19u) & 0x1fffu) << 10u) | ((g_p1_cc_8 & 0x7fu) << 23u) | (((g_p1_cc_8 >> 7u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_8 >> 8u) & 0xffffffu) | ((g_p1_cc_9 & 0xffu) << 24u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_9 >> 8u) & 0x1u) << 1u) | (((g_p1_cc_9 >> 9u) & 0x1u) << 3u) | (((g_p1_cc_9 >> 10u) & 0x1u) << 5u) | (((g_p1_cc_9 >> 11u) & 0x1u) << 8u) | (((g_p1_cc_9 >> 12u) & 0x1u) << 11u) | (((g_p1_cc_9 >> 13u) & 0x7u) << 13u) | (((g_p1_cc_9 >> 16u) & 0x1u) << 17u) | (((g_p1_cc_9 >> 17u) & 0x1u) << 22u) | (((g_p1_cc_9 >> 18u) & 0x1u) << 24u) | (((g_p1_cc_9 >> 19u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_9 >> 20u) & 0x3fu) | (((g_p1_cc_9 >> 26u) & 0x3u) << 7u) | (((g_p1_cc_9 >> 28u) & 0xfu) << 10u) | ((g_p1_cc_10 & 0xfu) << 14u) | (((g_p1_cc_10 >> 4u) & 0x1u) << 19u) | (((g_p1_cc_10 >> 5u) & 0xfu) << 21u) | (((g_p1_cc_10 >> 9u) & 0x7u) << 26u) | (((g_p1_cc_10 >> 12u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_10 >> 14u) & 0x3u) | (((g_p1_cc_10 >> 16u) & 0x1u) << 3u) | (((g_p1_cc_10 >> 17u) & 0x3u) << 5u) | (((g_p1_cc_10 >> 19u) & 0x1u) << 8u) | (((g_p1_cc_10 >> 20u) & 0x1u) << 11u) | (((g_p1_cc_10 >> 21u) & 0x3u) << 14u) | (((g_p1_cc_10 >> 23u) & 0x3u) << 17u) | (((g_p1_cc_10 >> 25u) & 0x1u) << 20u) | (((g_p1_cc_10 >> 26u) & 0x1u) << 22u) | (((g_p1_cc_10 >> 27u) & 0xfu) << 24u) | (((g_p1_cc_10 >> 31u) & 0x1u) << 29u) | ((g_p1_cc_11 & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_11 >> 1u) & 0x1ffu) | (((g_p1_cc_11 >> 10u) & 0xffu) << 10u) | (((g_p1_cc_11 >> 18u) & 0x3ffu) << 19u) | (((g_p1_cc_11 >> 28u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_11 >> 30u) & 0x3u) | ((g_p1_cc_12 & 0x7fu) << 2u) | (((g_p1_cc_12 >> 7u) & 0xfffffu) << 10u) | (((g_p1_cc_12 >> 27u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_12 >> 28u) & 0xfu) | ((g_p1_cc_13 & 0xfffffffu) << 4u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_13 >> 28u) & 0x1u) << 1u) | (((g_p1_cc_13 >> 29u) & 0x1u) << 3u) | (((g_p1_cc_13 >> 30u) & 0x1u) << 5u) | (((g_p1_cc_13 >> 31u) & 0x1u) << 8u) | ((g_p1_cc_14 & 0x1u) << 11u) | (((g_p1_cc_14 >> 1u) & 0x7u) << 13u) | (((g_p1_cc_14 >> 4u) & 0x1u) << 17u) | (((g_p1_cc_14 >> 5u) & 0x1u) << 22u) | (((g_p1_cc_14 >> 6u) & 0x1u) << 24u) | (((g_p1_cc_14 >> 7u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_14 >> 8u) & 0x3fu) | (((g_p1_cc_14 >> 14u) & 0x3u) << 7u) | (((g_p1_cc_14 >> 16u) & 0xffu) << 10u) | (((g_p1_cc_14 >> 24u) & 0x1u) << 19u) | (((g_p1_cc_14 >> 25u) & 0xfu) << 21u) | (((g_p1_cc_14 >> 29u) & 0x7u) << 26u) | ((g_p1_cc_15 & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_15 >> 2u) & 0x3u) | (((g_p1_cc_15 >> 4u) & 0x1u) << 3u) | (((g_p1_cc_15 >> 5u) & 0x3u) << 5u) | (((g_p1_cc_15 >> 7u) & 0x1u) << 8u) | (((g_p1_cc_15 >> 8u) & 0x1u) << 11u) | (((g_p1_cc_15 >> 9u) & 0x3u) << 14u) | (((g_p1_cc_15 >> 11u) & 0x3u) << 17u) | (((g_p1_cc_15 >> 13u) & 0x1u) << 20u) | (((g_p1_cc_15 >> 14u) & 0x1u) << 22u) | (((g_p1_cc_15 >> 15u) & 0xfu) << 24u) | (((g_p1_cc_15 >> 19u) & 0x1u) << 29u) | (((g_p1_cc_15 >> 20u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_15 >> 21u) & 0x1ffu) | (((g_p1_cc_15 >> 30u) & 0x3u) << 10u) | ((g_p1_cc_16 & 0x3fu) << 12u) | (((g_p1_cc_16 >> 6u) & 0x3ffu) << 19u) | (((g_p1_cc_16 >> 16u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_16 >> 18u) & 0x1ffu) | (((g_p1_cc_16 >> 27u) & 0x1fu) << 10u) | ((g_p1_cc_17 & 0x7fffu) << 15u) | (((g_p1_cc_17 >> 15u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_17 >> 16u) & 0xffffu) | ((g_p1_cc_18 & 0xffffu) << 16u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_18 >> 16u) & 0x1u) << 1u) | (((g_p1_cc_18 >> 17u) & 0x1u) << 3u) | (((g_p1_cc_18 >> 18u) & 0x1u) << 5u) | (((g_p1_cc_18 >> 19u) & 0x1u) << 8u) | (((g_p1_cc_18 >> 20u) & 0x1u) << 11u) | (((g_p1_cc_18 >> 21u) & 0x7u) << 13u) | (((g_p1_cc_18 >> 24u) & 0x1u) << 17u) | (((g_p1_cc_18 >> 25u) & 0x1u) << 22u) | (((g_p1_cc_18 >> 26u) & 0x1u) << 24u) | (((g_p1_cc_18 >> 27u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_18 >> 28u) & 0xfu) | ((g_p1_cc_19 & 0x3u) << 4u) | (((g_p1_cc_19 >> 2u) & 0x3u) << 7u) | (((g_p1_cc_19 >> 4u) & 0xffu) << 10u) | (((g_p1_cc_19 >> 12u) & 0x1u) << 19u) | (((g_p1_cc_19 >> 13u) & 0xfu) << 21u) | (((g_p1_cc_19 >> 17u) & 0x7u) << 26u) | (((g_p1_cc_19 >> 20u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_19 >> 22u) & 0x3u) | (((g_p1_cc_19 >> 24u) & 0x1u) << 3u) | (((g_p1_cc_19 >> 25u) & 0x3u) << 5u) | (((g_p1_cc_19 >> 27u) & 0x1u) << 8u) | (((g_p1_cc_19 >> 28u) & 0x1u) << 11u) | (((g_p1_cc_19 >> 29u) & 0x3u) << 14u) | (((g_p1_cc_19 >> 31u) & 0x1u) << 17u) | ((g_p1_cc_20 & 0x1u) << 18u) | (((g_p1_cc_20 >> 1u) & 0x1u) << 20u) | (((g_p1_cc_20 >> 2u) & 0x1u) << 22u) | (((g_p1_cc_20 >> 3u) & 0xfu) << 24u) | (((g_p1_cc_20 >> 7u) & 0x1u) << 29u) | (((g_p1_cc_20 >> 8u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_20 >> 9u) & 0x1ffu) | (((g_p1_cc_20 >> 18u) & 0xffu) << 10u) | (((g_p1_cc_20 >> 26u) & 0x3fu) << 19u) | ((g_p1_cc_21 & 0xfu) << 25u) | (((g_p1_cc_21 >> 4u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_21 >> 6u) & 0x1ffu) | (((g_p1_cc_21 >> 15u) & 0x1ffffu) << 10u) | ((g_p1_cc_22 & 0x7u) << 27u) | (((g_p1_cc_22 >> 3u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_22 >> 4u) & 0xfffffffu) | ((g_p1_cc_23 & 0xfu) << 28u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_23 >> 4u) & 0x1u) << 1u) | (((g_p1_cc_23 >> 5u) & 0x1u) << 3u) | (((g_p1_cc_23 >> 6u) & 0x1u) << 5u) | (((g_p1_cc_23 >> 7u) & 0x1u) << 8u) | (((g_p1_cc_23 >> 8u) & 0x1u) << 11u) | (((g_p1_cc_23 >> 9u) & 0x7u) << 13u) | (((g_p1_cc_23 >> 12u) & 0x1u) << 17u) | (((g_p1_cc_23 >> 13u) & 0x1u) << 22u) | (((g_p1_cc_23 >> 14u) & 0x1u) << 24u) | (((g_p1_cc_23 >> 15u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_23 >> 16u) & 0x3fu) | (((g_p1_cc_23 >> 22u) & 0x3u) << 7u) | (((g_p1_cc_23 >> 24u) & 0xffu) << 10u) | ((g_p1_cc_24 & 0x1u) << 19u) | (((g_p1_cc_24 >> 1u) & 0xfu) << 21u) | (((g_p1_cc_24 >> 5u) & 0x7u) << 26u) | (((g_p1_cc_24 >> 8u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_24 >> 10u) & 0x3u) | (((g_p1_cc_24 >> 12u) & 0x1u) << 3u) | (((g_p1_cc_24 >> 13u) & 0x3u) << 5u) | (((g_p1_cc_24 >> 15u) & 0x1u) << 8u) | (((g_p1_cc_24 >> 16u) & 0x1u) << 11u) | (((g_p1_cc_24 >> 17u) & 0x3u) << 14u) | (((g_p1_cc_24 >> 19u) & 0x3u) << 17u) | (((g_p1_cc_24 >> 21u) & 0x1u) << 20u) | (((g_p1_cc_24 >> 22u) & 0x1u) << 22u) | (((g_p1_cc_24 >> 23u) & 0xfu) << 24u) | (((g_p1_cc_24 >> 27u) & 0x1u) << 29u) | (((g_p1_cc_24 >> 28u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_24 >> 29u) & 0x7u) | ((g_p1_cc_25 & 0x3fu) << 3u) | (((g_p1_cc_25 >> 6u) & 0xffu) << 10u) | (((g_p1_cc_25 >> 14u) & 0x3ffu) << 19u) | (((g_p1_cc_25 >> 24u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_25 >> 26u) & 0x3fu) | ((g_p1_cc_26 & 0x7u) << 6u) | (((g_p1_cc_26 >> 3u) & 0xfffffu) << 10u) | (((g_p1_cc_26 >> 23u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_26 >> 24u) & 0xffu) | ((g_p1_cc_27 & 0xffffffu) << 8u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_27 >> 24u) & 0x1u) << 1u) | (((g_p1_cc_27 >> 25u) & 0x1u) << 3u) | (((g_p1_cc_27 >> 26u) & 0x1u) << 5u) | (((g_p1_cc_27 >> 27u) & 0x1u) << 8u) | (((g_p1_cc_27 >> 28u) & 0x1u) << 11u) | (((g_p1_cc_27 >> 29u) & 0x7u) << 13u) | ((g_p1_cc_28 & 0x1u) << 17u) | (((g_p1_cc_28 >> 1u) & 0x1u) << 22u) | (((g_p1_cc_28 >> 2u) & 0x1u) << 24u) | (((g_p1_cc_28 >> 3u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_28 >> 4u) & 0x3fu) | (((g_p1_cc_28 >> 10u) & 0x3u) << 7u) | (((g_p1_cc_28 >> 12u) & 0xffu) << 10u) | (((g_p1_cc_28 >> 20u) & 0x1u) << 19u) | (((g_p1_cc_28 >> 21u) & 0xfu) << 21u) | (((g_p1_cc_28 >> 25u) & 0x7u) << 26u) | (((g_p1_cc_28 >> 28u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_28 >> 30u) & 0x3u) | ((g_p1_cc_29 & 0x1u) << 3u) | (((g_p1_cc_29 >> 1u) & 0x3u) << 5u) | (((g_p1_cc_29 >> 3u) & 0x1u) << 8u) | (((g_p1_cc_29 >> 4u) & 0x1u) << 11u) | (((g_p1_cc_29 >> 5u) & 0x3u) << 14u) | (((g_p1_cc_29 >> 7u) & 0x3u) << 17u) | (((g_p1_cc_29 >> 9u) & 0x1u) << 20u) | (((g_p1_cc_29 >> 10u) & 0x1u) << 22u) | (((g_p1_cc_29 >> 11u) & 0xfu) << 24u) | (((g_p1_cc_29 >> 15u) & 0x1u) << 29u) | (((g_p1_cc_29 >> 16u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_29 >> 17u) & 0x1ffu) | (((g_p1_cc_29 >> 26u) & 0x3fu) << 10u) | ((g_p1_cc_30 & 0x3u) << 16u) | (((g_p1_cc_30 >> 2u) & 0x3ffu) << 19u) | (((g_p1_cc_30 >> 12u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_30 >> 14u) & 0x1ffu) | (((g_p1_cc_30 >> 23u) & 0x1ffu) << 10u) | ((g_p1_cc_31 & 0x7ffu) << 19u) | (((g_p1_cc_31 >> 11u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_31 >> 12u) & 0xfffffu) | ((g_p1_cc_32 & 0xfffu) << 20u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_32 >> 12u) & 0x1u) << 1u) | (((g_p1_cc_32 >> 13u) & 0x1u) << 3u) | (((g_p1_cc_32 >> 14u) & 0x1u) << 5u) | (((g_p1_cc_32 >> 15u) & 0x1u) << 8u) | (((g_p1_cc_32 >> 16u) & 0x1u) << 11u) | (((g_p1_cc_32 >> 17u) & 0x7u) << 13u) | (((g_p1_cc_32 >> 20u) & 0x1u) << 17u) | (((g_p1_cc_32 >> 21u) & 0x1u) << 22u) | (((g_p1_cc_32 >> 22u) & 0x1u) << 24u) | (((g_p1_cc_32 >> 23u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_32 >> 24u) & 0x3fu) | (((g_p1_cc_32 >> 30u) & 0x3u) << 7u) | ((g_p1_cc_33 & 0xffu) << 10u) | (((g_p1_cc_33 >> 8u) & 0x1u) << 19u) | (((g_p1_cc_33 >> 9u) & 0xfu) << 21u) | (((g_p1_cc_33 >> 13u) & 0x7u) << 26u) | (((g_p1_cc_33 >> 16u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_33 >> 18u) & 0x3u) | (((g_p1_cc_33 >> 20u) & 0x1u) << 3u) | (((g_p1_cc_33 >> 21u) & 0x3u) << 5u) | (((g_p1_cc_33 >> 23u) & 0x1u) << 8u) | (((g_p1_cc_33 >> 24u) & 0x1u) << 11u) | (((g_p1_cc_33 >> 25u) & 0x3u) << 14u) | (((g_p1_cc_33 >> 27u) & 0x3u) << 17u) | (((g_p1_cc_33 >> 29u) & 0x1u) << 20u) | (((g_p1_cc_33 >> 30u) & 0x1u) << 22u) | (((g_p1_cc_33 >> 31u) & 0x1u) << 24u) | ((g_p1_cc_34 & 0x7u) << 25u) | (((g_p1_cc_34 >> 3u) & 0x1u) << 29u) | (((g_p1_cc_34 >> 4u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_34 >> 5u) & 0x1ffu) | (((g_p1_cc_34 >> 14u) & 0xffu) << 10u) | (((g_p1_cc_34 >> 22u) & 0x3ffu) << 19u) | ((g_p1_cc_35 & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_35 >> 2u) & 0x1ffu) | (((g_p1_cc_35 >> 11u) & 0xfffffu) << 10u) | (((g_p1_cc_35 >> 31u) & 0x1u) << 31u);
g_in_AL15 = (g_p1_cc_36 & 0xffffffffu);
}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void) {
g_in_A17 = 0xf21c12c4u | ((g_p1_cc_37 & 0x1u) << 1u) | (((g_p1_cc_37 >> 1u) & 0x1u) << 3u) | (((g_p1_cc_37 >> 2u) & 0x1u) << 5u) | (((g_p1_cc_37 >> 3u) & 0x1u) << 8u) | (((g_p1_cc_37 >> 4u) & 0x1u) << 11u) | (((g_p1_cc_37 >> 5u) & 0x7u) << 13u) | (((g_p1_cc_37 >> 8u) & 0x1u) << 17u) | (((g_p1_cc_37 >> 9u) & 0x1u) << 22u) | (((g_p1_cc_37 >> 10u) & 0x1u) << 24u) | (((g_p1_cc_37 >> 11u) & 0x1u) << 26u);
g_in_db = ((g_p1_cc_37 >> 12u) & 0x3fu) | (((g_p1_cc_37 >> 18u) & 0x3u) << 7u) | (((g_p1_cc_37 >> 20u) & 0xffu) << 10u) | (((g_p1_cc_37 >> 28u) & 0x1u) << 19u) | (((g_p1_cc_37 >> 29u) & 0x7u) << 21u) | ((g_p1_cc_38 & 0x1u) << 24u) | (((g_p1_cc_38 >> 1u) & 0x7u) << 26u) | (((g_p1_cc_38 >> 4u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_38 >> 6u) & 0x3u) | (((g_p1_cc_38 >> 8u) & 0x1u) << 3u) | (((g_p1_cc_38 >> 9u) & 0x3u) << 5u) | (((g_p1_cc_38 >> 11u) & 0x1u) << 8u) | (((g_p1_cc_38 >> 12u) & 0x1u) << 11u) | (((g_p1_cc_38 >> 13u) & 0x3u) << 14u) | (((g_p1_cc_38 >> 15u) & 0x3u) << 17u) | (((g_p1_cc_38 >> 17u) & 0x1u) << 20u) | (((g_p1_cc_38 >> 18u) & 0x1u) << 22u) | (((g_p1_cc_38 >> 19u) & 0xfu) << 24u) | (((g_p1_cc_38 >> 23u) & 0x1u) << 29u) | (((g_p1_cc_38 >> 24u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_38 >> 25u) & 0x7fu) | ((g_p1_cc_39 & 0x3u) << 7u) | (((g_p1_cc_39 >> 2u) & 0xffu) << 10u) | (((g_p1_cc_39 >> 10u) & 0x3ffu) << 19u) | (((g_p1_cc_39 >> 20u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_39 >> 22u) & 0x1ffu) | (((g_p1_cc_39 >> 31u) & 0x1u) << 10u) | ((g_p1_cc_40 & 0x7ffffu) << 11u) | (((g_p1_cc_40 >> 19u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_40 >> 20u) & 0xfffu) | ((g_p1_cc_41 & 0xfffffu) << 12u);
}
ALWAYS_INLINE void bool_unpack_r42_outer_9(void) {
g_in_A17 = 0xf21c12c4u | (((g_p1_cc_41 >> 20u) & 0x1u) << 1u) | (((g_p1_cc_41 >> 21u) & 0x1u) << 3u) | (((g_p1_cc_41 >> 22u) & 0x1u) << 5u) | (((g_p1_cc_41 >> 23u) & 0x1u) << 8u) | (((g_p1_cc_41 >> 24u) & 0x1u) << 11u) | (((g_p1_cc_41 >> 25u) & 0x7u) << 13u) | (((g_p1_cc_41 >> 28u) & 0x1u) << 17u) | (((g_p1_cc_41 >> 29u) & 0x1u) << 22u) | (((g_p1_cc_41 >> 30u) & 0x1u) << 24u) | (((g_p1_cc_41 >> 31u) & 0x1u) << 26u);
g_in_db = (g_p1_cc_42 & 0x3fu) | (((g_p1_cc_42 >> 6u) & 0x3u) << 7u) | (((g_p1_cc_42 >> 8u) & 0xffu) << 10u) | (((g_p1_cc_42 >> 16u) & 0x1u) << 19u) | (((g_p1_cc_42 >> 17u) & 0xfu) << 21u) | (((g_p1_cc_42 >> 21u) & 0x7u) << 26u) | (((g_p1_cc_42 >> 24u) & 0x3u) << 30u);
g_in_gb = ((g_p1_cc_42 >> 26u) & 0x3u) | (((g_p1_cc_42 >> 28u) & 0x1u) << 3u) | (((g_p1_cc_42 >> 29u) & 0x3u) << 5u) | (((g_p1_cc_42 >> 31u) & 0x1u) << 8u) | ((g_p1_cc_43 & 0x1u) << 11u) | (((g_p1_cc_43 >> 1u) & 0x3u) << 14u) | (((g_p1_cc_43 >> 3u) & 0x3u) << 17u) | (((g_p1_cc_43 >> 5u) & 0x1u) << 20u) | (((g_p1_cc_43 >> 6u) & 0x1u) << 22u) | (((g_p1_cc_43 >> 7u) & 0xfu) << 24u) | (((g_p1_cc_43 >> 11u) & 0x1u) << 29u) | (((g_p1_cc_43 >> 12u) & 0x1u) << 31u);
g_in_hb = ((g_p1_cc_43 >> 13u) & 0x1ffu) | (((g_p1_cc_43 >> 22u) & 0xffu) << 10u) | (((g_p1_cc_43 >> 30u) & 0x3u) << 19u) | ((g_p1_cc_44 & 0xffu) << 21u) | (((g_p1_cc_44 >> 8u) & 0x3u) << 30u);
g_in_ER15 = 0x40000200u | ((g_p1_cc_44 >> 10u) & 0x1ffu) | (((g_p1_cc_44 >> 19u) & 0x1fffu) << 10u) | ((g_p1_cc_45 & 0x7fu) << 23u) | (((g_p1_cc_45 >> 7u) & 0x1u) << 31u);
g_in_AL15 = ((g_p1_cc_45 >> 8u) & 0xffffffu) | ((g_p1_cc_46 & 0xffu) << 24u);
}
LOCAL_NOINLINE void inc_p1_q_hi(void) { g_p1_q_hi = bool_inc14(g_p1_q_hi); }
LOCAL_NOINLINE void inc_p1_p15_hi(void) { g_p1_p15_hi = bool_inc23(g_p1_p15_hi); }
LOCAL_NOINLINE void inc_p1_p16_hi(void) { g_p1_p16_hi = bool_inc24(g_p1_p16_hi); }
LOCAL_NOINLINE void inc_p1_ex1_hi(void) { g_p1_ex1_hi = bool_inc26(g_p1_ex1_hi); }
LOCAL_NOINLINE void eq15_leaf_full32(void) {
u32 ca1 = g_f14_ca1, ca2 = g_f14_ca2, ce1 = g_f14_ce1, ce2 = g_f14_ce2;
u32 mar_b = g_f14_mar_b, mar_x = g_f14_mar_x, mal_b = g_f14_mal_b, mal_x = g_f14_mal_x;
u32 cer_b = g_f14_cer_b, cer_e = g_f14_cer_e, cel_b = g_f14_cel_b, cel_e = g_f14_cel_e, rhs14 = g_f14_rhs14;
u32 w14 = 0x8f387479u;
u32 hit14 = 0u, win_w14 = 0u;
#define CHK_F14_STEP(gx) do { \
w14 ^= (gx); \
u32 mR = mar_b ^ (mar_x & (ca1 - w14)); \
u32 mL = mal_b ^ (mal_x & (ca2 - w14)); \
u32 cR = cer_b ^ (cer_e & (ce1 - w14)); \
u32 cL = cel_b ^ (cel_e & (ce2 - w14)); \
u32 eq = (u32)((mR + cL) == (mL + cR + rhs14)); \
hit14 |= eq; \
win_w14 = eq ? w14 : win_w14; \
} while (0)
CHK_F14_STEP(0x00000000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00840801u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x40800204u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00840801u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
#undef CHK_F14_STEP
if (hit14 && g_p1_n_f14 < P1_CAP_F14 && !g_p1_found_core) {
g_p1_n_f14++;
chacha20_block_512();
g_surv_f14.AL10 = g_out_AL10; g_surv_f14.AR10 = g_out_AR10;
g_surv_f14.AL9 = g_p1_o.AL9; g_surv_f14.AR9 = g_p1_o.AR9;
g_surv_f14.AL8 = g_f14_AL8; g_surv_f14.AR8 = g_f14_AR8;
g_surv_f14.EL13 = g_p1_o.EL13; g_surv_f14.ER13 = g_p1_o.ER13;
g_surv_f14.EL12 = g_f14_EL12; g_surv_f14.ER12 = g_f14_ER12;
g_surv_f14.T1_14_L = g_out_T1_14_L; g_surv_f14.T1_14_R = g_out_T1_14_R;
g_surv_f14.T1_13_L = g_out_T1_13_L; g_surv_f14.T1_13_R = g_out_T1_13_R;
g_surv_f14.T1_12_L = g_p1_o.cEL12 - g_p1_o.cAL8; g_surv_f14.T1_12_R = g_p1_o.cER12 - g_p1_o.cAR8;
g_surv_f14.T1_11_L = g_f14_T1_11_L; g_surv_f14.T1_11_R = g_f14_T1_11_R;
g_surv_f14.T1_10_Lb = g_out_T1_10_Lb; g_surv_f14.T1_10_Rb = g_out_T1_10_Rb;
g_surv_f14.CE10_Lb = g_out_CE10_Lb; g_surv_f14.CE10_Rb = g_out_CE10_Rb;
g_surv_f14.EL11_b = g_f14_EL11_b; g_surv_f14.ER11_b = g_f14_ER11_b;
g_surv_f14.w15 = g_f14_cw15; g_surv_f14.w16 = g_f14_cw16;
g_surv_f14.w14 = win_w14; g_surv_f14.t4 = g_rng_out_0;
if (phase1_close_f14_survivor()) g_p1_found_core = 1u;
}
}
LOCAL_NOINLINE void eq15_leaf_v8(u32 cw15, u32 cw16) {
g_p1_out_eq15++;
u32 EL12 = g_p1_o.cEL12 - cw16, ER12 = g_p1_o.cER12 - cw16;
u32 AL8 = g_p1_o.cAL8 - cw16, AR8 = g_p1_o.cAR8 - cw16;
u32 EL11_b = g_p1_o.EL11_cL - (g_p1_o.ne14L & EL12), ER11_b = g_p1_o.EL11_cR - (g_p1_o.ne14R & ER12);
u32 T1_11_cL = 0u - g_p1_o.bA7L, T1_11_cR = 0u - g_p1_o.bA7R;
u32 T1_11_L = T1_11_cL - (g_p1_o.a109xL & AL8), T1_11_R = T1_11_cR - (g_p1_o.a109xR & AR8);
u32 EL11 = EL11_b - cw15, ER11 = ER11_b - cw15;
u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
u32 T1_10_L = g_out_T1_10_Lb - MAJ(g_p1_o.AL9, AL8, AL7), T1_10_R = g_out_T1_10_Rb - MAJ(g_p1_o.AR9, AR8, AR7);
u32 CE10_L = g_out_CE10_Lb - CH(g_p1_o.EL13, EL12, EL11), CE10_R = g_out_CE10_Rb - CH(g_p1_o.ER13, ER12, ER11);
u32 rhs14 = ((g_p1_o.AR9 - g_p1_o.AL9) - (bool_S0_64(AR8) - bool_S0_64(AL8)))
- ((g_out_T1_13_R - g_out_T1_13_L) - (bool_S1_64(ER12) - bool_S1_64(EL12)) - R42_DW13);
u32 ca1 = CE10_R - T1_10_R - R42_DW14, ca2 = CE10_L - T1_10_L;
u32 ce1 = CE10_R - R42_DW14, ce2 = CE10_L;
u32 mar_b = AR8 & AR7, mar_x = AR8 ^ AR7;
u32 mal_b = AL8 & AL7, mal_x = AL8 ^ AL7;
u32 cer_b = ER12 & ER11, cer_e = ~ER12;
u32 cel_b = EL12 & EL11, cel_e = ~EL12;
if (bool_chk_f14_lo11_8pfx(ca1, ca2, ce1, ce2, mar_b, mar_x, mal_b, mal_x, cer_b, cer_e, cel_b, cel_e, rhs14)) {
g_p1_out_f14_lo11++;
g_f14_ca1 = ca1; g_f14_ca2 = ca2; g_f14_ce1 = ce1; g_f14_ce2 = ce2;
g_f14_mar_b = mar_b; g_f14_mar_x = mar_x; g_f14_mal_b = mal_b; g_f14_mal_x = mal_x;
g_f14_cer_b = cer_b; g_f14_cer_e = cer_e; g_f14_cel_b = cel_b; g_f14_cel_e = cel_e; g_f14_rhs14 = rhs14;
g_f14_AL8 = AL8; g_f14_AR8 = AR8; g_f14_EL12 = EL12; g_f14_ER12 = ER12;
g_f14_T1_11_L = T1_11_L; g_f14_T1_11_R = T1_11_R;
g_f14_EL11_b = EL11_b; g_f14_ER11_b = ER11_b; g_f14_cw15 = cw15; g_f14_cw16 = cw16;
eq15_leaf_full32();
}
}
LOCAL_NOINLINE void dfs_v3_21(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_29(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_30(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_30(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_27(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_30(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_30(g_p1_o, cm, cx, w15, cw16);
u32 px0 = bool_pre16_chk_31(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_31(g_p1_o, csx0, px0, w15);
if ((qx0 >> 8u) & 1u) {
eq15_leaf_v8(w15, cw16);
}
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_27(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_20(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_27(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_28(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_28(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_26(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_28(g_p1_o, cm, cx, cw15, w16);
u32 px0 = bool_pre16_chk_29(g_p1_o, csx0, w16);
u32 qx0 = bool_post15_chk1_29(g_p1_o, csx0, px0, cw15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
dfs_v3_21(mx0, xx0, cw15, w16);
}
}
qd = bool_adv_q(qd);
cw15 = bool_tog_26(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_19(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_26(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_27(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_27(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_25(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_20(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_25(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_18(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_23(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_24(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_24(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_24(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_24(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_24(g_p1_o, cm, cx, w15, cw16);
u32 px0 = bool_pre16_chk_25(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_25(g_p1_o, csx0, px0, w15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1 = bool_slice1_carry_25(g_p1_o, mx0, xx0, w15, cw16);
u32 px1 = bool_pre16_chk_26(g_p1_o, csx1, cw16);
u32 qx1 = bool_post15_chk1_26(g_p1_o, csx1, px1, w15);
if ((qx1 >> 8u) & 1u) {
u32 mx1 = bool_pack_mid(csx1, px1, qx1);
u32 xx1 = bool_pack_cx(px1, qx1);
dfs_v3_19(mx1, xx1, w15, cw16);
}
}
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_24(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_17(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_21(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_22(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_22(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_23(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_22(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_22(g_p1_o, cm, cx, w15, cw16);
u32 px0 = bool_pre16_chk_23(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_23(g_p1_o, csx0, px0, w15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
dfs_v3_18(mx0, xx0, w15, cw16);
}
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_23(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_16(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_20(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_21(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_21(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_22(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_17(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_22(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_15(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_17(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_18(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_18(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_21(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_18(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_18(g_p1_o, cm, cx, w15, cw16);
u32 px0 = bool_pre16_chk_19(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_19(g_p1_o, csx0, px0, w15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1 = bool_slice1_carry_19(g_p1_o, mx0, xx0, w15, cw16);
u32 px1 = bool_pre16_chk_20(g_p1_o, csx1, cw16);
u32 qx1 = bool_post15_chk1_20(g_p1_o, csx1, px1, w15);
if ((qx1 >> 8u) & 1u) {
u32 mx1 = bool_pack_mid(csx1, px1, qx1);
u32 xx1 = bool_pack_cx(px1, qx1);
dfs_v3_16(mx1, xx1, w15, cw16);
}
}
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_21(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_14(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_16(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_17(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_17(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_20(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_15(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_20(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_13(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_15(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_16(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_16(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_19(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_14(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_19(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_12(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = bool_slice1_carry_12(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_13(g_p1_o, cs);
u32 qctx = bool_post15_qctx_13(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_18(w16);
u32 cw15_0 = bool_snap0_17(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_13(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_13(g_p1_o, cm, cx, cw15, cw16);
u32 px0 = bool_pre16_chk_14(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_14(g_p1_o, csx0, px0, cw15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1 = bool_slice1_carry_14(g_p1_o, mx0, xx0, cw15, cw16);
u32 px1 = bool_pre16_chk_15(g_p1_o, csx1, cw16);
u32 qx1 = bool_post15_chk1_15(g_p1_o, csx1, px1, cw15);
if ((qx1 >> 8u) & 1u) {
u32 mx1 = bool_pack_mid(csx1, px1, qx1);
u32 xx1 = bool_pack_cx(px1, qx1);
dfs_v3_13(mx1, xx1, cw15, cw16);
}
}
}
qd = bool_adv_q(qd);
cw15 = bool_tog_17(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_18(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_v3_11(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_11(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_12(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_12(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_16(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_12(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_16(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_10(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_10(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_11(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_11(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_15(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_11(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
dfs_v3_11(cm, cx, w15, cw16);
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_15(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_9(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = bool_slice1_carry_9(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_10(g_p1_o, cs);
u32 qctx = bool_post15_qctx_10(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_14(w16);
u32 cw15_0 = bool_snap0_13(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_10(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
dfs_v3_10(cm, cx, cw15, cw16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_13(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_14(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_v3_8(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_8(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_9(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_9(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_12(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_9(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
dfs_v3_9(cm, cx, w15, cw16);
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_12(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_7(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_7(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_8(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_8(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_11(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_8(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
dfs_v3_8(cm, cx, w15, cw16);
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_11(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_6(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_6(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_7(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_7(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_10(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_7(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
dfs_v3_7(cm, cx, w15, cw16);
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_10(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_5(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = bool_slice1_carry_5(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_6(g_p1_o, cs);
u32 qctx = bool_post15_qctx_6(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_9(w16);
u32 cw15_0 = bool_snap0_8(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_6(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
dfs_v3_6(cm, cx, cw15, cw16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_8(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_9(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_v3_4(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p16_lo = bool_lfsr4(g_p1_p16_lo);
if (bool_eq4_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs = bool_slice1_carry_4(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_5(g_p1_o, cs);
u32 pctx = bool_post15_p16ctx_5(g_p1_o, cs, w15);
u32 cw16 = bool_snap0_7(w16);
u32 br = 0u;
do {
u32 q0 = bool_post15_chk1_p16_5(g_p1_o, cs, pd, pctx);
if ((q0 >> 8u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, q0);
u32 cx = bool_pack_cx(pd, q0);
dfs_v3_5(cm, cx, w15, cw16);
}
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_7(cw16);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_3(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = bool_slice1_carry_2(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_3(g_p1_o, cs);
u32 qctx = bool_post15_qctx_3(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_6(w16);
u32 cw15_0 = bool_snap0_5(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_3(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
g_p1_ex1_lo = bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0 = bool_slice1_carry_3(g_p1_o, cm, cx, cw15, cw16);
u32 px0 = bool_pre16_chk_4(g_p1_o, csx0, cw16);
u32 qx0 = bool_post15_chk1_4(g_p1_o, csx0, px0, cw15);
if ((qx0 >> 8u) & 1u) {
u32 mx0 = bool_pack_mid(csx0, px0, qx0);
u32 xx0 = bool_pack_cx(px0, qx0);
dfs_v3_4(mx0, xx0, cw15, cw16);
}
}
qd = bool_adv_q(qd);
cw15 = bool_tog_5(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_6(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_v3_2(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_p15_lo = bool_lfsr4(g_p1_p15_lo);
if (bool_eq4_1(g_p1_p15_lo)) inc_p1_p15_hi();
u32 cs = bool_slice1_carry_1(g_p1_o, cm_in, cx_in, w15, w16);
u32 p0 = bool_pre16_chk_2(g_p1_o, cs, w16);
u32 qd = bool_post15_chk_dual_pack_2(g_p1_o, cs, p0);
u32 cw15 = bool_snap0_4(w15);
u32 br = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, p0, qd);
u32 cx = bool_pack_cx(p0, qd);
dfs_v3_3(cm, cx, cw15, w16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_4(cw15);
br = bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_v3_1(u32 cm_in, u32 cx_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = bool_slice1_carry_0(g_p1_o, cm_in, cx_in, w15, w16);
u32 pd = bool_pre16_chk_dual_1(g_p1_o, cs);
u32 qctx = bool_post15_qctx_1(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_3(w16);
u32 cw15_0 = bool_snap0_2(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_1(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
dfs_v3_2(cm, cx, cw15, cw16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_2(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_3(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_v3_0(u32 cs_in, u32 w15, u32 w16) {
g_p1_q_lo = bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs = cs_in;
u32 pd = bool_pre16_chk_dual_0(g_p1_o, cs);
u32 qctx = bool_post15_qctx_0(g_p1_o, cs, pd);
u32 cw16 = bool_snap0_1(w16);
u32 cw15_0 = bool_snap0_0(w15);
u32 b1 = 0u;
do {
u32 qd = bool_post15_chk_dual_q_0(g_p1_o, cs, pd, qctx);
u32 cw15 = cw15_0;
u32 b0 = 0u;
do {
if ((qd >> 16u) & 1u) {
u32 cm = bool_pack_mid(cs, pd, qd);
u32 cx = bool_pack_cx(pd, qd);
dfs_v3_1(cm, cx, cw15, cw16);
}
qd = bool_adv_q(qd);
cw15 = bool_tog_0(cw15);
b0 = bool_bit_flip1(b0);
} while (b0);
pd = bool_shr12_keep_x(pd);
cw16 = bool_tog_1(cw16);
b1 = bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void phase1_eval_outer(void) {
const u32 A18 = RING_CA + R42_W18_REF, E18 = RING_CE + R42_W18_REF;
const u32 KW18L = SHA256_K_18 + R42_W18_REF, KW18R = SHA256_K_18 + (R42_W18_REF + B31_DK);
const u32 KW17L = SHA256_K_17 + R42_W17_L, KW17R = SHA256_K_17 + (R42_W17_L + R42_DW17);
const u32 K16R = SHA256_K_16 + R42_DW16;
const u32 K15R = SHA256_K_15 + R42_DW15;
const u32 DW6P14 = R42_DW6 + R42_DW14;
const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);
u32 A17 = g_in_A17;
u32 AL16 = g_in_db | CORE_A1_19, AR16 = g_in_db | CORE_A2_19;
u32 EL17 = g_in_gb | (CORE_E1_20 | CG25_C2V), ER17 = g_in_gb | (CORE_E2_20 | CG25_C2V);
u32 EL16 = g_in_hb | CORE_E1_19, ER16 = g_in_hb;
u32 ER15 = g_in_ER15, EL15 = bool_el15_from_er15(ER15);
u32 AL15 = g_in_AL15, AR15 = AL15 ^ B31_DK;
u32 a18s = A18 - bool_S0_64(A17);
u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
u32 T1_18_L = a18s - (((A17 ^ AL16) & xL16_15) ^ AL16);
u32 T1_18_R = a18s - (((A17 ^ AR16) & xR16_15) ^ AR16);
u32 AL14 = E18 - T1_18_L, AR14 = E18 - T1_18_R;
u32 s1e17L = bool_S1_64(EL17), s1e17R = s1e17L ^ S1_ME20;
u32 EL14 = T1_18_L - s1e17L - CH(EL17, EL16, EL15) - KW18L;
u32 ER14 = T1_18_R - s1e17R - CH(ER17, ER16, ER15) - KW18R;
u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
u32 s0a16L = bool_S0_64(AL16), s0a16R = s0a16L ^ S0_MA19;
u32 T1_17_L = A17 - (s0a16L + ((xL16_15 & xL15_14) ^ AL15));
u32 T1_17_R = A17 - (s0a16R + ((xR16_15 & xR15_14) ^ AR15));
u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
u32 s1e16L = bool_S1_64(EL16), s1e16R = s1e16L ^ S1_ME19;
u32 EL13 = T1_17_L - s1e16L - CH(EL16, EL15, EL14) - KW17L;
u32 ER13 = T1_17_R - s1e16R - CH(ER16, ER15, ER14) - KW17R;
u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
u32 s0a15L = bool_S0_64(AL15), s0a15R = s0a15L ^ S0_DK;
u32 T1_16_L = AL16 - (s0a15L + ((xL15_14 & xL14_13) ^ AL14));
u32 T1_16_R = AR16 - (s0a15R + ((xR15_14 & xR14_13) ^ AR14));
u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
u32 T1_15_L = AL15 - (bool_S0_64(AL14) + ((xL14_13 & xL13_12) ^ AL13));
u32 T1_15_R = AR15 - (bool_S0_64(AR14) + ((xR14_13 & xR13_12) ^ AR13));
u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
u32 T1_14_L = AL14 - (bool_S0_64(AL13) + ((AL13 & AL12) ^ (xL13_12 & AL11)));
u32 T1_14_R = AR14 - (bool_S0_64(AR13) + ((AR13 & AR12) ^ (xR13_12 & AR11)));
u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
u32 xL11_10 = AL11 ^ AL10, xR11_10 = AR11 ^ AR10;
u32 T1_13_L = AL13 - (bool_S0_64(AL12) + (((AL12 ^ AL11) & xL11_10) ^ AL11));
u32 T1_13_R = AR13 - (bool_S0_64(AR12) + (((AR12 ^ AR11) & xR11_10) ^ AR11));
u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
u32 xL10_9 = AL10 ^ AL9, xR10_9 = AR10 ^ AR9;
u32 T1_12_L = AL12 - (bool_S0_64(AL11) + ((xL11_10 & xL10_9) ^ AL10));
u32 T1_12_R = AR12 - (bool_S0_64(AR11) + ((xR11_10 & xR10_9) ^ AR10));
u32 s1_er15 = bool_S1_64(ER15);
u32 cEL12 = T1_16_L - SHA256_K_16 - bool_s1_el15_from_er15(s1_er15) - CH(EL15, EL14, EL13);
u32 cER12 = T1_16_R - K16R - s1_er15 - CH(ER15, ER14, ER13);
u32 T1_10_Lb = AL10 - bool_S0_64(AL9), T1_10_Rb = AR10 - bool_S0_64(AR9);
u32 CE10_Lb_nk = T1_14_L - bool_S1_64(EL13);
u32 CE10_Rb_nk = T1_14_R - bool_S1_64(ER13);
g_out_AL10 = AL10; g_out_AR10 = AR10;
g_out_T1_14_L = T1_14_L; g_out_T1_14_R = T1_14_R;
g_out_T1_13_L = T1_13_L; g_out_T1_13_R = T1_13_R;
g_out_T1_10_Lb = T1_10_Lb; g_out_T1_10_Rb = T1_10_Rb;
g_out_CE10_Lb = CE10_Lb_nk - SHA256_K_14; g_out_CE10_Rb = CE10_Rb_nk - SHA256_K_14;
g_p1_o.cEL12 = cEL12; g_p1_o.cER12 = cER12; g_p1_o.cAL8 = cEL12 - T1_12_L; g_p1_o.cAR8 = cER12 - T1_12_R;
g_p1_o.EL11_cL = T1_15_L - SHA256_K_15 - bool_S1_64(EL14) - (EL14 & EL13);
g_p1_o.EL11_cR = T1_15_R - K15R - bool_S1_64(ER14) - (ER14 & ER13);
g_p1_o.ne14L = ~EL14; g_p1_o.ne14R = ~ER14;
g_p1_o.bA7L = bool_S0_64(AL10) + (AL10 & AL9) - AL11;
g_p1_o.bA7R = bool_S0_64(AR10) + (AR10 & AR9) - AR11;
g_p1_o.a109xL = xL10_9; g_p1_o.a109xR = xR10_9;
g_p1_o.AL9 = AL9; g_p1_o.AR9 = AR9; g_p1_o.EL13 = EL13; g_p1_o.ER13 = ER13;
g_p1_o.rhs15 = DW6P14 - (CE10_Rb_nk - CE10_Lb_nk) + (T1_10_Rb - T1_10_Lb);
g_p1_q_hi = 0u; g_p1_p15_hi = 0u; g_p1_p16_hi = 0u; g_p1_ex1_hi = 0u;
g_p1_out_eq15 = 0u; g_p1_out_f14_lo11 = 0u;
dfs_v3_0(P1_CS_INIT_V3, R42V2_W15_BASE, R42V2_W16_BASE);
g_win_q_hi += (u64)g_p1_q_hi;
g_win_p15_hi += (u64)g_p1_p15_hi;
g_win_p16_hi += (u64)g_p1_p16_hi;
g_win_ex1_hi += (u64)g_p1_ex1_hi;
g_win_eq15 += (u64)g_p1_out_eq15;
g_win_f14_lo11 += (u64)g_p1_out_f14_lo11;
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p15_hi >= P1_SUB_CAP_P15_HI || \
g_win_p16_hi >= P1_SUB_CAP_P16_HI || g_win_ex1_hi >= P1_SUB_CAP_EX1_HI || \
g_win_eq15 >= P1_SUB_CAP_EQ15 || g_win_f14_lo11 >= P1_SUB_CAP_F14_LO11 || \
g_p1_n_f14 >= P1_CAP_F14 || g_p1_found_core)
LOCAL_NOINLINE void phase1_run_subwindow(void) {
g_p1_q_lo = 1u; g_p1_p15_lo = 1u; g_p1_p16_lo = 1u; g_p1_ex1_lo = 1u;
g_win_q_hi = 0ULL; g_win_p15_hi = 0ULL; g_win_p16_hi = 0ULL; g_win_ex1_hi = 0ULL;
g_win_eq15 = 0ULL; g_win_f14_lo11 = 0ULL;
for (u64 trp = 0ULL; trp < P1_SUB_TRIPLES; trp++) {
if (P1_SUB_STOP()) break;
chacha20_block_512();
g_p1_cc_0 = g_rng_out_0; g_p1_cc_1 = g_rng_out_1; g_p1_cc_2 = g_rng_out_2; g_p1_cc_3 = g_rng_out_3;
g_p1_cc_4 = g_rng_out_4; g_p1_cc_5 = g_rng_out_5; g_p1_cc_6 = g_rng_out_6; g_p1_cc_7 = g_rng_out_7;
g_p1_cc_8 = g_rng_out_8; g_p1_cc_9 = g_rng_out_9; g_p1_cc_10 = g_rng_out_10; g_p1_cc_11 = g_rng_out_11;
g_p1_cc_12 = g_rng_out_12; g_p1_cc_13 = g_rng_out_13; g_p1_cc_14 = g_rng_out_14; g_p1_cc_15 = g_rng_out_15;
chacha20_block_512();
g_p1_cc_16 = g_rng_out_0; g_p1_cc_17 = g_rng_out_1; g_p1_cc_18 = g_rng_out_2; g_p1_cc_19 = g_rng_out_3;
g_p1_cc_20 = g_rng_out_4; g_p1_cc_21 = g_rng_out_5; g_p1_cc_22 = g_rng_out_6; g_p1_cc_23 = g_rng_out_7;
g_p1_cc_24 = g_rng_out_8; g_p1_cc_25 = g_rng_out_9; g_p1_cc_26 = g_rng_out_10; g_p1_cc_27 = g_rng_out_11;
g_p1_cc_28 = g_rng_out_12; g_p1_cc_29 = g_rng_out_13; g_p1_cc_30 = g_rng_out_14; g_p1_cc_31 = g_rng_out_15;
chacha20_block_512();
g_p1_cc_32 = g_rng_out_0; g_p1_cc_33 = g_rng_out_1; g_p1_cc_34 = g_rng_out_2; g_p1_cc_35 = g_rng_out_3;
g_p1_cc_36 = g_rng_out_4; g_p1_cc_37 = g_rng_out_5; g_p1_cc_38 = g_rng_out_6; g_p1_cc_39 = g_rng_out_7;
g_p1_cc_40 = g_rng_out_8; g_p1_cc_41 = g_rng_out_9; g_p1_cc_42 = g_rng_out_10; g_p1_cc_43 = g_rng_out_11;
g_p1_cc_44 = g_rng_out_12; g_p1_cc_45 = g_rng_out_13; g_p1_cc_46 = g_rng_out_14; g_p1_cc_47 = g_rng_out_15;
bool_unpack_r42_outer_0(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_1(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_2(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_3(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_4(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_5(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_6(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_7(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_8(); phase1_eval_outer(); if (P1_SUB_STOP()) break;
bool_unpack_r42_outer_9(); phase1_eval_outer();
}
}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void) {
g_p1_n_f14 = 0ULL; g_p1_found_core = 0u;
g_win_n_eq12 = 0ULL; g_win_n_r11 = 0ULL; g_win_n_r10 = 0ULL; g_win_n_s3 = 0ULL; g_win_n_r8 = 0ULL; g_win_n_f7 = 0ULL;
g_win_got_core = 0u;
for (u64 sub = 0ULL; sub < P1_N_SUB; sub++) {
if (g_p1_n_f14 >= P1_CAP_F14 || g_p1_found_core) break;
phase1_run_subwindow();
}
return g_p1_found_core;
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
ALWAYS_INLINE u32 bool_add_const32_k(u32 x, u32 K) { return x + K; }
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x, u32 y16) { return x + y16; }
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x); }
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x); }
ALWAYS_INLINE u32 bool_chk8_w7_cx(u32 a42,
u32 c0, u32 m0, u32 x0, u32 c1, u32 m1, u32 x1, u32 c2, u32 m2, u32 x2, u32 c3, u32 m3, u32 x3,
u32 c4, u32 m4, u32 x4, u32 c5, u32 m5, u32 x5, u32 c6, u32 m6, u32 x6, u32 c7, u32 m7, u32 x7) {
u32 hm = 0u;
if ((((c0 - a42) & m0) == ((c0 ^ x0) & m0))) hm |= 1u;
if ((((c1 - a42) & m1) == ((c1 ^ x1) & m1))) hm |= 2u;
if ((((c2 - a42) & m2) == ((c2 ^ x2) & m2))) hm |= 4u;
if ((((c3 - a42) & m3) == ((c3 ^ x3) & m3))) hm |= 8u;
if ((((c4 - a42) & m4) == ((c4 ^ x4) & m4))) hm |= 16u;
if ((((c5 - a42) & m5) == ((c5 ^ x5) & m5))) hm |= 32u;
if ((((c6 - a42) & m6) == ((c6 ^ x6) & m6))) hm |= 64u;
if ((((c7 - a42) & m7) == ((c7 ^ x7) & m7))) hm |= 128u;
return hm;
}
ALWAYS_INLINE chk128_res_t bool_pack128_any(
u32 m0, u32 m1, u32 m2, u32 m3, u32 m4, u32 m5, u32 m6, u32 m7,
u32 m8, u32 m9, u32 m10, u32 m11, u32 m12, u32 m13, u32 m14, u32 m15, u32 open_bit) {
chk128_res_t R;
u32 lo0 = m0 | (m1 << 8u) | (m2 << 16u) | (m3 << 24u);
u32 hi0 = m4 | (m5 << 8u) | (m6 << 16u) | (m7 << 24u);
u32 lo1 = m8 | (m9 << 8u) | (m10 << 16u) | (m11 << 24u);
u32 hi1 = m12 | (m13 << 8u) | (m14 << 16u) | (m15 << 24u);
R.hm_lo = ((u64)hi0 << 32u) | (u64)lo0;
R.hm_hi = ((u64)hi1 << 32u) | (u64)lo1;
R.any = ((lo0 | hi0 | lo1 | hi1) != 0u) ? open_bit : 0u;
return R;
}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0, state8_t cv1, u32 ci) {
u32 s6_0 = g_c_S6_0[ci].v, s6_1 = g_c_S6_1[ci].v, s6_2 = g_c_S6_2[ci].v, s6_3 = g_c_S6_3[ci].v;
u32 s6_4 = g_c_S6_4[ci].v, s6_5 = g_c_S6_5[ci].v, s6_6 = g_c_S6_6[ci].v, s6_7 = g_c_S6_7[ci].v;
u32 wl6 = g_c_WL_6[ci].v, wl7 = g_c_WL_7[ci].v;
u32 w16_core = g_c_W16[ci].v, dw7_core = g_c_DW7[ci].v;
u32 a9 = s6_0, a8 = s6_1, a7 = s6_2, a6 = s6_3;
u32 a5 = s6_4 - a9 + S0(a8) + MAJ(a8, a7, a6);
u32 a4 = s6_5 - a8 + S0(a7) + MAJ(a7, a6, a5);
u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
blk16_t ml, mr;
#define R42_BACK_STEP(rk, kval, tgt) do { \
u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
u32 t1 = (tgt) - t2; \
u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, (kval)); \
} while (0)
R42_BACK_STEP(0, SHA256_K_0, a4);
R42_BACK_STEP(1, SHA256_K_1, a5);
R42_BACK_STEP(2, SHA256_K_2, a6);
R42_BACK_STEP(3, SHA256_K_3, a7);
R42_BACK_STEP(4, SHA256_K_4, a8);
R42_BACK_STEP(5, SHA256_K_5, a9);
#undef R42_BACK_STEP
u32 d_w6 = s6_7 + CH(s6_4, s6_5, s6_6) - sh - CH(s6_4, s6_5, sg);
u32 d_w7 = s6_6 - sg;
u32 w6p = wl6 + d_w6;
u32 w7p = wl7 + d_w7;
if (ds0_add(w6p, R42_DW6) != R42_NEG_DW14) return 0u;
if (ds0_add(w7p, dw7_core) != R42_T7_WT1) return 0u;
ml.w[6] = w6p; mr.w[6] = w6p + R42_DW6;
ml.w[7] = w7p; mr.w[7] = w7p + dw7_core;
ml.w[8] = g_c_WL_8[ci].v; mr.w[8] = g_c_WR_8[ci].v;
ml.w[9] = g_c_WL_9[ci].v; mr.w[9] = g_c_WR_9[ci].v;
ml.w[10] = g_c_WL_10[ci].v; mr.w[10] = g_c_WR_10[ci].v;
ml.w[11] = g_c_WL_11[ci].v; mr.w[11] = ml.w[11] + R42_DW11;
ml.w[12] = g_c_WL_12[ci].v; mr.w[12] = ml.w[12] + R42_DW12;
ml.w[13] = g_c_WL_13[ci].v; mr.w[13] = ml.w[13] + R42_DW13;
ml.w[14] = g_c_WL_14[ci].v; mr.w[14] = ml.w[14] + R42_DW14;
ml.w[15] = g_c_WL_15[ci].v; mr.w[15] = ml.w[15] + R42_DW15;
u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
if (w16 != w16_core) return 0u;
u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
u32 dw17_k = w17 ^ R42_W17_L;
if ((dw17_k & ~R42_K6_SUP) != 0u) return 0u;
u32 b23 = (dw17_k >> 23u) & 1u, b4 = (dw17_k >> 4u) & 1u;
u32 b30 = (dw17_k >> 30u) & 1u, b21 = (dw17_k >> 21u) & 1u, b2 = (dw17_k >> 2u) & 1u;
if (((b23 ^ b4) | (b30 ^ b21) | (b30 ^ b2)) != 0u) return 0u;
u32 dw17_a = w17 - R42_W17_L;
u32 a17_v = g_c_L17_0[ci].v + dw17_a, e17_v = g_c_L17_4[ci].v + dw17_a;
u32 t1_18v = g_c_L17_7[ci].v + S1(e17_v) + CH(e17_v, g_c_L17_5[ci].v, g_c_L17_6[ci].v) + SHA256_K_18;
u32 t2_18v = S0(a17_v) + MAJ(a17_v, g_c_L17_1[ci].v, g_c_L17_2[ci].v);
u32 ca_v = t1_18v + t2_18v, ce_v = g_c_L17_3[ci].v + t1_18v;
u32 w18 = s1(w16) + ml.w[11] + s0(ml.w[3]) + ml.w[2];
if (ds0_add(w18, B31_DK) != (0u - R42_DW17) || ds1_add(w18, B31_DK) != (0u - R42_DW13)) return 0u;
if (((ca_v + w18) & CORE_XA) != RING_APM || ((ce_v + w18) & CORE_ME4_2Q) != CORE_VE4_2Q) return 0u;
if (g_macro_n_g1 >= R42_CAP_G1_MACRO) return 0u;
g_macro_n_g1++;
state8_t hl = compress42_reg(cv1, ml);
state8_t hr = compress42_reg(cv1, mr);
u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
(hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
if (diff != 0u) return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r42_out_m0[4u * (i)], b0.w[(i)]); \
store_u32_be(&g_r42_out_m1[4u * (i)], b0.w[(i)]); \
store_u32_be(&g_r42_out_m0[64u + 4u * (i)], ml.w[(i)]); \
store_u32_be(&g_r42_out_m1[64u + 4u * (i)], mr.w[(i)]); \
} while (0)
OUT_W(0); OUT_W(1); OUT_W(2); OUT_W(3);
OUT_W(4); OUT_W(5); OUT_W(6); OUT_W(7);
OUT_W(8); OUT_W(9); OUT_W(10); OUT_W(11);
OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
g_r42_found = 1u;
return 1u;
}
LOCAL_NOINLINE u32 check_w7_hits_r42(blk16_t b0, u32 w15, u32 a42, u32 b42, u32 c42, u32 d42,
u32 e42, u32 f42, u32 g42, u32 h42, u64 hm_lo, u64 hm_hi) {
u64 m_lo = hm_lo, m_hi = hm_hi;
for (u32 ci = 0u; ci < R42_MAX_CORES; ci++) {
u32 bit = (ci < 64u) ? (u32)(m_lo & 1ULL) : (u32)(m_hi & 1ULL);
if (ci < 64u) m_lo >>= 1u; else m_hi >>= 1u;
if (bit != 0u && g_macro_n_w7 < R42_CAP_W7_MACRO) {
g_macro_n_w7++;
g_macro_w7_open = (u32)(g_macro_n_w7 < R42_CAP_W7_MACRO);
u32 w7p = g_c_C7B[ci].v - a42;
u32 dw7 = g_c_DW7[ci].v;
if (ds0_add(w7p, dw7) == R42_T7_WT1) {
u32 a3 = a42 + SHA256_IV_0;
u32 sg_f = a42 + g_c_CGIV[ci].v;
u32 maj_f = g_c_M54B[ci].v ^ (g_c_M54X[ci].v & a3);
u32 ch_f = g_c_CH54B[ci].v ^ (g_c_CH54X[ci].v & sg_f);
u32 w6p = g_c_C6B[ci].v - b42 + maj_f - ch_f;
if (ds0_add(w6p, R42_DW6) == R42_NEG_DW14 && g_macro_n_f67 < R42_CAP_F67_MACRO) {
g_macro_n_f67++;
state8_t cv1;
cv1.w[0] = a3; cv1.w[1] = b42 + SHA256_IV_1;
cv1.w[2] = c42 + SHA256_IV_2; cv1.w[3] = d42 + SHA256_IV_3;
cv1.w[4] = e42 + SHA256_IV_4; cv1.w[5] = f42 + SHA256_IV_5;
cv1.w[6] = g42 + SHA256_IV_6; cv1.w[7] = h42 + SHA256_IV_7;
b0.w[15] = w15;
if (confirm_candidate_r42(b0, cv1, ci)) return 1u;
}
}
}
}
return 0u;
}
#define R42_RND_MAJ_K(w, k) do { \
u32 _t1 = h + bool_S1_64(e) + bool_add_const32_k(CH(e, f, g), (k)) + (w); \
u32 _xn = a ^ b; \
u32 _t2 = bool_S0_64(a) + ((_xn & xab) ^ b); \
xab = _xn; \
h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; \
} while (0)
LOCAL_NOINLINE u32 run_window_r42(void) {
chacha20_block_512();
blk16_t b0;
b0.w[0] = g_rng_out_0; b0.w[1] = g_rng_out_1; b0.w[2] = g_rng_out_2; b0.w[3] = g_rng_out_3;
b0.w[4] = g_rng_out_4; b0.w[5] = g_rng_out_5; b0.w[6] = g_rng_out_6; b0.w[7] = g_rng_out_7;
b0.w[8] = g_rng_out_8; b0.w[9] = g_rng_out_9; b0.w[10] = g_rng_out_10; b0.w[11] = g_rng_out_11;
b0.w[12] = g_rng_out_12; b0.w[13] = g_rng_out_13; b0.w[14] = g_rng_out_14;
u32 w15_hi = g_rng_out_15 & 0xFFFF0000u; b0.w[15] = w15_hi;
u32 a15 = SHA256_IV_0, b15 = SHA256_IV_1, c15 = SHA256_IV_2, d15 = SHA256_IV_3;
u32 e15 = SHA256_IV_4, f15 = SHA256_IV_5, g15 = SHA256_IV_6, h15 = SHA256_IV_7;
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0], SHA256_K_0);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1], SHA256_K_1);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2], SHA256_K_2);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3], SHA256_K_3);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4], SHA256_K_4);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5], SHA256_K_5);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6], SHA256_K_6);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7], SHA256_K_7);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8], SHA256_K_8);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9], SHA256_K_9);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K_10);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K_11);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K_12);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K_13);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K_14);
u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K_15 + w15_hi;
u32 a16_base = t1_15_base + S0(a15) + MAJ(a15, b15, c15);
u32 e16_base = d15 + t1_15_base;
u32 hw16 = s1(b0.w[14]) + b0.w[9] + s0(b0.w[1]) + b0.w[0];
u32 c17 = b0.w[10] + s0(b0.w[2]) + b0.w[1];
u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
u32 c19 = b0.w[12] + s0(b0.w[4]) + b0.w[3];
u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
u32 hw20_k20 = hw20 + SHA256_K_20;
u32 c21 = b0.w[14] + s0(b0.w[6]) + b0.w[5];
u32 c22p = w15_hi + s1(hw20) + s0(b0.w[7]) + b0.w[6];
u32 c23 = hw16 + s0(b0.w[8]) + b0.w[7];
u32 c24 = s0(b0.w[9]) + b0.w[8];
u32 c25 = hw18 + s0(b0.w[10]) + b0.w[9];
u32 c26 = s0(b0.w[11]) + b0.w[10];
u32 c27 = hw20 + s0(b0.w[12]) + b0.w[11];
u32 c28 = s0(b0.w[13]) + b0.w[12];
u32 c29 = s0(b0.w[14]) + b0.w[13];
u32 s0_w16p = s0(hw16) + w15_hi;
u32 s0_w18 = s0(hw18), s0_w20 = s0(hw20);
u32 c_r16 = g15 + SHA256_K_16 + hw16;
u32 c_r17 = f15 + SHA256_K_17 + c17;
u32 c_r18 = e15 + SHA256_K_18 + hw18;
u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;
u32 c7_0 = g_c_C7B[0u].v, mf_0 = g_c_MF[0u].v, cx_0 = c7_0 ^ g_c_VF[0u].v;
u32 c7_1 = g_c_C7B[1u].v, mf_1 = g_c_MF[1u].v, cx_1 = c7_1 ^ g_c_VF[1u].v;
u32 c7_2 = g_c_C7B[2u].v, mf_2 = g_c_MF[2u].v, cx_2 = c7_2 ^ g_c_VF[2u].v;
u32 c7_3 = g_c_C7B[3u].v, mf_3 = g_c_MF[3u].v, cx_3 = c7_3 ^ g_c_VF[3u].v;
u32 c7_4 = g_c_C7B[4u].v, mf_4 = g_c_MF[4u].v, cx_4 = c7_4 ^ g_c_VF[4u].v;
u32 c7_5 = g_c_C7B[5u].v, mf_5 = g_c_MF[5u].v, cx_5 = c7_5 ^ g_c_VF[5u].v;
u32 c7_6 = g_c_C7B[6u].v, mf_6 = g_c_MF[6u].v, cx_6 = c7_6 ^ g_c_VF[6u].v;
u32 c7_7 = g_c_C7B[7u].v, mf_7 = g_c_MF[7u].v, cx_7 = c7_7 ^ g_c_VF[7u].v;
u32 c7_8 = g_c_C7B[8u].v, mf_8 = g_c_MF[8u].v, cx_8 = c7_8 ^ g_c_VF[8u].v;
u32 c7_9 = g_c_C7B[9u].v, mf_9 = g_c_MF[9u].v, cx_9 = c7_9 ^ g_c_VF[9u].v;
u32 c7_10 = g_c_C7B[10u].v, mf_10 = g_c_MF[10u].v, cx_10 = c7_10 ^ g_c_VF[10u].v;
u32 c7_11 = g_c_C7B[11u].v, mf_11 = g_c_MF[11u].v, cx_11 = c7_11 ^ g_c_VF[11u].v;
u32 c7_12 = g_c_C7B[12u].v, mf_12 = g_c_MF[12u].v, cx_12 = c7_12 ^ g_c_VF[12u].v;
u32 c7_13 = g_c_C7B[13u].v, mf_13 = g_c_MF[13u].v, cx_13 = c7_13 ^ g_c_VF[13u].v;
u32 c7_14 = g_c_C7B[14u].v, mf_14 = g_c_MF[14u].v, cx_14 = c7_14 ^ g_c_VF[14u].v;
u32 c7_15 = g_c_C7B[15u].v, mf_15 = g_c_MF[15u].v, cx_15 = c7_15 ^ g_c_VF[15u].v;
u32 c7_16 = g_c_C7B[16u].v, mf_16 = g_c_MF[16u].v, cx_16 = c7_16 ^ g_c_VF[16u].v;
u32 c7_17 = g_c_C7B[17u].v, mf_17 = g_c_MF[17u].v, cx_17 = c7_17 ^ g_c_VF[17u].v;
u32 c7_18 = g_c_C7B[18u].v, mf_18 = g_c_MF[18u].v, cx_18 = c7_18 ^ g_c_VF[18u].v;
u32 c7_19 = g_c_C7B[19u].v, mf_19 = g_c_MF[19u].v, cx_19 = c7_19 ^ g_c_VF[19u].v;
u32 c7_20 = g_c_C7B[20u].v, mf_20 = g_c_MF[20u].v, cx_20 = c7_20 ^ g_c_VF[20u].v;
u32 c7_21 = g_c_C7B[21u].v, mf_21 = g_c_MF[21u].v, cx_21 = c7_21 ^ g_c_VF[21u].v;
u32 c7_22 = g_c_C7B[22u].v, mf_22 = g_c_MF[22u].v, cx_22 = c7_22 ^ g_c_VF[22u].v;
u32 c7_23 = g_c_C7B[23u].v, mf_23 = g_c_MF[23u].v, cx_23 = c7_23 ^ g_c_VF[23u].v;
u32 c7_24 = g_c_C7B[24u].v, mf_24 = g_c_MF[24u].v, cx_24 = c7_24 ^ g_c_VF[24u].v;
u32 c7_25 = g_c_C7B[25u].v, mf_25 = g_c_MF[25u].v, cx_25 = c7_25 ^ g_c_VF[25u].v;
u32 c7_26 = g_c_C7B[26u].v, mf_26 = g_c_MF[26u].v, cx_26 = c7_26 ^ g_c_VF[26u].v;
u32 c7_27 = g_c_C7B[27u].v, mf_27 = g_c_MF[27u].v, cx_27 = c7_27 ^ g_c_VF[27u].v;
u32 c7_28 = g_c_C7B[28u].v, mf_28 = g_c_MF[28u].v, cx_28 = c7_28 ^ g_c_VF[28u].v;
u32 c7_29 = g_c_C7B[29u].v, mf_29 = g_c_MF[29u].v, cx_29 = c7_29 ^ g_c_VF[29u].v;
u32 c7_30 = g_c_C7B[30u].v, mf_30 = g_c_MF[30u].v, cx_30 = c7_30 ^ g_c_VF[30u].v;
u32 c7_31 = g_c_C7B[31u].v, mf_31 = g_c_MF[31u].v, cx_31 = c7_31 ^ g_c_VF[31u].v;
u32 c7_32 = g_c_C7B[32u].v, mf_32 = g_c_MF[32u].v, cx_32 = c7_32 ^ g_c_VF[32u].v;
u32 c7_33 = g_c_C7B[33u].v, mf_33 = g_c_MF[33u].v, cx_33 = c7_33 ^ g_c_VF[33u].v;
u32 c7_34 = g_c_C7B[34u].v, mf_34 = g_c_MF[34u].v, cx_34 = c7_34 ^ g_c_VF[34u].v;
u32 c7_35 = g_c_C7B[35u].v, mf_35 = g_c_MF[35u].v, cx_35 = c7_35 ^ g_c_VF[35u].v;
u32 c7_36 = g_c_C7B[36u].v, mf_36 = g_c_MF[36u].v, cx_36 = c7_36 ^ g_c_VF[36u].v;
u32 c7_37 = g_c_C7B[37u].v, mf_37 = g_c_MF[37u].v, cx_37 = c7_37 ^ g_c_VF[37u].v;
u32 c7_38 = g_c_C7B[38u].v, mf_38 = g_c_MF[38u].v, cx_38 = c7_38 ^ g_c_VF[38u].v;
u32 c7_39 = g_c_C7B[39u].v, mf_39 = g_c_MF[39u].v, cx_39 = c7_39 ^ g_c_VF[39u].v;
u32 c7_40 = g_c_C7B[40u].v, mf_40 = g_c_MF[40u].v, cx_40 = c7_40 ^ g_c_VF[40u].v;
u32 c7_41 = g_c_C7B[41u].v, mf_41 = g_c_MF[41u].v, cx_41 = c7_41 ^ g_c_VF[41u].v;
u32 c7_42 = g_c_C7B[42u].v, mf_42 = g_c_MF[42u].v, cx_42 = c7_42 ^ g_c_VF[42u].v;
u32 c7_43 = g_c_C7B[43u].v, mf_43 = g_c_MF[43u].v, cx_43 = c7_43 ^ g_c_VF[43u].v;
u32 c7_44 = g_c_C7B[44u].v, mf_44 = g_c_MF[44u].v, cx_44 = c7_44 ^ g_c_VF[44u].v;
u32 c7_45 = g_c_C7B[45u].v, mf_45 = g_c_MF[45u].v, cx_45 = c7_45 ^ g_c_VF[45u].v;
u32 c7_46 = g_c_C7B[46u].v, mf_46 = g_c_MF[46u].v, cx_46 = c7_46 ^ g_c_VF[46u].v;
u32 c7_47 = g_c_C7B[47u].v, mf_47 = g_c_MF[47u].v, cx_47 = c7_47 ^ g_c_VF[47u].v;
u32 c7_48 = g_c_C7B[48u].v, mf_48 = g_c_MF[48u].v, cx_48 = c7_48 ^ g_c_VF[48u].v;
u32 c7_49 = g_c_C7B[49u].v, mf_49 = g_c_MF[49u].v, cx_49 = c7_49 ^ g_c_VF[49u].v;
u32 c7_50 = g_c_C7B[50u].v, mf_50 = g_c_MF[50u].v, cx_50 = c7_50 ^ g_c_VF[50u].v;
u32 c7_51 = g_c_C7B[51u].v, mf_51 = g_c_MF[51u].v, cx_51 = c7_51 ^ g_c_VF[51u].v;
u32 c7_52 = g_c_C7B[52u].v, mf_52 = g_c_MF[52u].v, cx_52 = c7_52 ^ g_c_VF[52u].v;
u32 c7_53 = g_c_C7B[53u].v, mf_53 = g_c_MF[53u].v, cx_53 = c7_53 ^ g_c_VF[53u].v;
u32 c7_54 = g_c_C7B[54u].v, mf_54 = g_c_MF[54u].v, cx_54 = c7_54 ^ g_c_VF[54u].v;
u32 c7_55 = g_c_C7B[55u].v, mf_55 = g_c_MF[55u].v, cx_55 = c7_55 ^ g_c_VF[55u].v;
u32 c7_56 = g_c_C7B[56u].v, mf_56 = g_c_MF[56u].v, cx_56 = c7_56 ^ g_c_VF[56u].v;
u32 c7_57 = g_c_C7B[57u].v, mf_57 = g_c_MF[57u].v, cx_57 = c7_57 ^ g_c_VF[57u].v;
u32 c7_58 = g_c_C7B[58u].v, mf_58 = g_c_MF[58u].v, cx_58 = c7_58 ^ g_c_VF[58u].v;
u32 c7_59 = g_c_C7B[59u].v, mf_59 = g_c_MF[59u].v, cx_59 = c7_59 ^ g_c_VF[59u].v;
u32 c7_60 = g_c_C7B[60u].v, mf_60 = g_c_MF[60u].v, cx_60 = c7_60 ^ g_c_VF[60u].v;
u32 c7_61 = g_c_C7B[61u].v, mf_61 = g_c_MF[61u].v, cx_61 = c7_61 ^ g_c_VF[61u].v;
u32 c7_62 = g_c_C7B[62u].v, mf_62 = g_c_MF[62u].v, cx_62 = c7_62 ^ g_c_VF[62u].v;
u32 c7_63 = g_c_C7B[63u].v, mf_63 = g_c_MF[63u].v, cx_63 = c7_63 ^ g_c_VF[63u].v;
u32 c7_64 = g_c_C7B[64u].v, mf_64 = g_c_MF[64u].v, cx_64 = c7_64 ^ g_c_VF[64u].v;
u32 c7_65 = g_c_C7B[65u].v, mf_65 = g_c_MF[65u].v, cx_65 = c7_65 ^ g_c_VF[65u].v;
u32 c7_66 = g_c_C7B[66u].v, mf_66 = g_c_MF[66u].v, cx_66 = c7_66 ^ g_c_VF[66u].v;
u32 c7_67 = g_c_C7B[67u].v, mf_67 = g_c_MF[67u].v, cx_67 = c7_67 ^ g_c_VF[67u].v;
u32 c7_68 = g_c_C7B[68u].v, mf_68 = g_c_MF[68u].v, cx_68 = c7_68 ^ g_c_VF[68u].v;
u32 c7_69 = g_c_C7B[69u].v, mf_69 = g_c_MF[69u].v, cx_69 = c7_69 ^ g_c_VF[69u].v;
u32 c7_70 = g_c_C7B[70u].v, mf_70 = g_c_MF[70u].v, cx_70 = c7_70 ^ g_c_VF[70u].v;
u32 c7_71 = g_c_C7B[71u].v, mf_71 = g_c_MF[71u].v, cx_71 = c7_71 ^ g_c_VF[71u].v;
u32 c7_72 = g_c_C7B[72u].v, mf_72 = g_c_MF[72u].v, cx_72 = c7_72 ^ g_c_VF[72u].v;
u32 c7_73 = g_c_C7B[73u].v, mf_73 = g_c_MF[73u].v, cx_73 = c7_73 ^ g_c_VF[73u].v;
u32 c7_74 = g_c_C7B[74u].v, mf_74 = g_c_MF[74u].v, cx_74 = c7_74 ^ g_c_VF[74u].v;
u32 c7_75 = g_c_C7B[75u].v, mf_75 = g_c_MF[75u].v, cx_75 = c7_75 ^ g_c_VF[75u].v;
u32 c7_76 = g_c_C7B[76u].v, mf_76 = g_c_MF[76u].v, cx_76 = c7_76 ^ g_c_VF[76u].v;
u32 c7_77 = g_c_C7B[77u].v, mf_77 = g_c_MF[77u].v, cx_77 = c7_77 ^ g_c_VF[77u].v;
u32 c7_78 = g_c_C7B[78u].v, mf_78 = g_c_MF[78u].v, cx_78 = c7_78 ^ g_c_VF[78u].v;
u32 c7_79 = g_c_C7B[79u].v, mf_79 = g_c_MF[79u].v, cx_79 = c7_79 ^ g_c_VF[79u].v;
u32 c7_80 = g_c_C7B[80u].v, mf_80 = g_c_MF[80u].v, cx_80 = c7_80 ^ g_c_VF[80u].v;
u32 c7_81 = g_c_C7B[81u].v, mf_81 = g_c_MF[81u].v, cx_81 = c7_81 ^ g_c_VF[81u].v;
u32 c7_82 = g_c_C7B[82u].v, mf_82 = g_c_MF[82u].v, cx_82 = c7_82 ^ g_c_VF[82u].v;
u32 c7_83 = g_c_C7B[83u].v, mf_83 = g_c_MF[83u].v, cx_83 = c7_83 ^ g_c_VF[83u].v;
u32 c7_84 = g_c_C7B[84u].v, mf_84 = g_c_MF[84u].v, cx_84 = c7_84 ^ g_c_VF[84u].v;
u32 c7_85 = g_c_C7B[85u].v, mf_85 = g_c_MF[85u].v, cx_85 = c7_85 ^ g_c_VF[85u].v;
u32 c7_86 = g_c_C7B[86u].v, mf_86 = g_c_MF[86u].v, cx_86 = c7_86 ^ g_c_VF[86u].v;
u32 c7_87 = g_c_C7B[87u].v, mf_87 = g_c_MF[87u].v, cx_87 = c7_87 ^ g_c_VF[87u].v;
u32 c7_88 = g_c_C7B[88u].v, mf_88 = g_c_MF[88u].v, cx_88 = c7_88 ^ g_c_VF[88u].v;
u32 c7_89 = g_c_C7B[89u].v, mf_89 = g_c_MF[89u].v, cx_89 = c7_89 ^ g_c_VF[89u].v;
u32 c7_90 = g_c_C7B[90u].v, mf_90 = g_c_MF[90u].v, cx_90 = c7_90 ^ g_c_VF[90u].v;
u32 c7_91 = g_c_C7B[91u].v, mf_91 = g_c_MF[91u].v, cx_91 = c7_91 ^ g_c_VF[91u].v;
u32 c7_92 = g_c_C7B[92u].v, mf_92 = g_c_MF[92u].v, cx_92 = c7_92 ^ g_c_VF[92u].v;
u32 c7_93 = g_c_C7B[93u].v, mf_93 = g_c_MF[93u].v, cx_93 = c7_93 ^ g_c_VF[93u].v;
u32 c7_94 = g_c_C7B[94u].v, mf_94 = g_c_MF[94u].v, cx_94 = c7_94 ^ g_c_VF[94u].v;
u32 c7_95 = g_c_C7B[95u].v, mf_95 = g_c_MF[95u].v, cx_95 = c7_95 ^ g_c_VF[95u].v;
u32 c7_96 = g_c_C7B[96u].v, mf_96 = g_c_MF[96u].v, cx_96 = c7_96 ^ g_c_VF[96u].v;
u32 c7_97 = g_c_C7B[97u].v, mf_97 = g_c_MF[97u].v, cx_97 = c7_97 ^ g_c_VF[97u].v;
u32 c7_98 = g_c_C7B[98u].v, mf_98 = g_c_MF[98u].v, cx_98 = c7_98 ^ g_c_VF[98u].v;
u32 c7_99 = g_c_C7B[99u].v, mf_99 = g_c_MF[99u].v, cx_99 = c7_99 ^ g_c_VF[99u].v;
u32 c7_100 = g_c_C7B[100u].v, mf_100 = g_c_MF[100u].v, cx_100 = c7_100 ^ g_c_VF[100u].v;
u32 c7_101 = g_c_C7B[101u].v, mf_101 = g_c_MF[101u].v, cx_101 = c7_101 ^ g_c_VF[101u].v;
u32 c7_102 = g_c_C7B[102u].v, mf_102 = g_c_MF[102u].v, cx_102 = c7_102 ^ g_c_VF[102u].v;
u32 c7_103 = g_c_C7B[103u].v, mf_103 = g_c_MF[103u].v, cx_103 = c7_103 ^ g_c_VF[103u].v;
u32 c7_104 = g_c_C7B[104u].v, mf_104 = g_c_MF[104u].v, cx_104 = c7_104 ^ g_c_VF[104u].v;
u32 c7_105 = g_c_C7B[105u].v, mf_105 = g_c_MF[105u].v, cx_105 = c7_105 ^ g_c_VF[105u].v;
u32 c7_106 = g_c_C7B[106u].v, mf_106 = g_c_MF[106u].v, cx_106 = c7_106 ^ g_c_VF[106u].v;
u32 c7_107 = g_c_C7B[107u].v, mf_107 = g_c_MF[107u].v, cx_107 = c7_107 ^ g_c_VF[107u].v;
u32 c7_108 = g_c_C7B[108u].v, mf_108 = g_c_MF[108u].v, cx_108 = c7_108 ^ g_c_VF[108u].v;
u32 c7_109 = g_c_C7B[109u].v, mf_109 = g_c_MF[109u].v, cx_109 = c7_109 ^ g_c_VF[109u].v;
u32 c7_110 = g_c_C7B[110u].v, mf_110 = g_c_MF[110u].v, cx_110 = c7_110 ^ g_c_VF[110u].v;
u32 c7_111 = g_c_C7B[111u].v, mf_111 = g_c_MF[111u].v, cx_111 = c7_111 ^ g_c_VF[111u].v;
u32 c7_112 = g_c_C7B[112u].v, mf_112 = g_c_MF[112u].v, cx_112 = c7_112 ^ g_c_VF[112u].v;
u32 c7_113 = g_c_C7B[113u].v, mf_113 = g_c_MF[113u].v, cx_113 = c7_113 ^ g_c_VF[113u].v;
u32 c7_114 = g_c_C7B[114u].v, mf_114 = g_c_MF[114u].v, cx_114 = c7_114 ^ g_c_VF[114u].v;
u32 c7_115 = g_c_C7B[115u].v, mf_115 = g_c_MF[115u].v, cx_115 = c7_115 ^ g_c_VF[115u].v;
u32 c7_116 = g_c_C7B[116u].v, mf_116 = g_c_MF[116u].v, cx_116 = c7_116 ^ g_c_VF[116u].v;
u32 c7_117 = g_c_C7B[117u].v, mf_117 = g_c_MF[117u].v, cx_117 = c7_117 ^ g_c_VF[117u].v;
u32 c7_118 = g_c_C7B[118u].v, mf_118 = g_c_MF[118u].v, cx_118 = c7_118 ^ g_c_VF[118u].v;
u32 c7_119 = g_c_C7B[119u].v, mf_119 = g_c_MF[119u].v, cx_119 = c7_119 ^ g_c_VF[119u].v;
u32 c7_120 = g_c_C7B[120u].v, mf_120 = g_c_MF[120u].v, cx_120 = c7_120 ^ g_c_VF[120u].v;
u32 c7_121 = g_c_C7B[121u].v, mf_121 = g_c_MF[121u].v, cx_121 = c7_121 ^ g_c_VF[121u].v;
u32 c7_122 = g_c_C7B[122u].v, mf_122 = g_c_MF[122u].v, cx_122 = c7_122 ^ g_c_VF[122u].v;
u32 c7_123 = g_c_C7B[123u].v, mf_123 = g_c_MF[123u].v, cx_123 = c7_123 ^ g_c_VF[123u].v;
u32 c7_124 = g_c_C7B[124u].v, mf_124 = g_c_MF[124u].v, cx_124 = c7_124 ^ g_c_VF[124u].v;
u32 c7_125 = g_c_C7B[125u].v, mf_125 = g_c_MF[125u].v, cx_125 = c7_125 ^ g_c_VF[125u].v;
u32 c7_126 = g_c_C7B[126u].v, mf_126 = g_c_MF[126u].v, cx_126 = c7_126 ^ g_c_VF[126u].v;
u32 c7_127 = g_c_C7B[127u].v, mf_127 = g_c_MF[127u].v, cx_127 = c7_127 ^ g_c_VF[127u].v;
for (u32 cvi = 0u; cvi < R42_WIN_DRAWS; cvi++) {
u32 w15 = w15_hi | cvi;
u32 a = bool_add_u32_u16(a16_base, cvi), b = a15, c = b15, d = c15;
u32 e = bool_add_u32_u16(e16_base, cvi), f = e15, g = f15, h = g15;
u32 xab = a ^ a15;
{ u32 t1 = c_r16 + bool_S1_64(e) + (f15 ^ (e & e15_xor_f15));
u32 t2 = bool_S0_64(a) + ((xab & a15_xor_b15) ^ a15);
h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
u32 s1_w15 = bool_s1_54(w15), w17 = s1_w15 + c17;
{ u32 t1 = c_r17 + s1_w15 + bool_S1_64(e) + CH(e, f, g);
u32 xn = a ^ b, t2 = bool_S0_64(a) + ((xn & xab) ^ b); xab = xn;
h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
{ u32 t1 = c_r18 + bool_S1_64(e) + CH(e, f, g);
u32 xn = a ^ b, t2 = bool_S0_64(a) + ((xn & xab) ^ b); xab = xn;
h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
u32 w19 = bool_s1_54(w17) + c19; R42_RND_MAJ_K(w19, SHA256_K_19);
{ u32 t1 = h + bool_S1_64(e) + CH(e, f, g) + hw20_k20;
u32 xn = a ^ b, t2 = bool_S0_64(a) + ((xn & xab) ^ b); xab = xn;
h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
u32 w21 = bool_s1_54(w19) + c21; R42_RND_MAJ_K(w21, SHA256_K_21);
u32 w22 = bool_add_u32_u16(c22p, cvi); R42_RND_MAJ_K(w22, SHA256_K_22);
u32 w23 = bool_s1_54(w21) + c23; R42_RND_MAJ_K(w23, SHA256_K_23);
u32 w24 = bool_s1_54(w22) + w17 + c24; R42_RND_MAJ_K(w24, SHA256_K_24);
u32 w25 = bool_s1_54(w23) + c25; R42_RND_MAJ_K(w25, SHA256_K_25);
u32 w26 = bool_s1_54(w24) + w19 + c26; R42_RND_MAJ_K(w26, SHA256_K_26);
u32 w27 = bool_s1_54(w25) + c27; R42_RND_MAJ_K(w27, SHA256_K_27);
u32 w28 = bool_s1_54(w26) + w21 + c28; R42_RND_MAJ_K(w28, SHA256_K_28);
u32 w29 = bool_s1_54(w27) + w22 + c29; R42_RND_MAJ_K(w29, SHA256_K_29);
u32 w30 = bool_s1_54(w28) + w23 + bool_s0_61(w15) + b0.w[14]; R42_RND_MAJ_K(w30, SHA256_K_30);
u32 w31 = bool_s1_54(w29) + w24 + bool_add_u32_u16(s0_w16p, cvi); R42_RND_MAJ_K(w31, SHA256_K_31);
u32 w32 = bool_s1_54(w30) + w25 + bool_s0_61(w17) + hw16; R42_RND_MAJ_K(w32, SHA256_K_32);
u32 w33 = bool_s1_54(w31) + w26 + s0_w18 + w17; R42_RND_MAJ_K(w33, SHA256_K_33);
u32 w34 = bool_s1_54(w32) + w27 + bool_s0_61(w19) + hw18; R42_RND_MAJ_K(w34, SHA256_K_34);
u32 w35 = bool_s1_54(w33) + w28 + s0_w20 + w19; R42_RND_MAJ_K(w35, SHA256_K_35);
u32 w36 = bool_s1_54(w34) + w29 + bool_s0_61(w21) + hw20; R42_RND_MAJ_K(w36, SHA256_K_36);
u32 w37 = bool_s1_54(w35) + w30 + bool_s0_61(w22) + w21; R42_RND_MAJ_K(w37, SHA256_K_37);
u32 w38 = bool_s1_54(w36) + w31 + bool_s0_61(w23) + w22; R42_RND_MAJ_K(w38, SHA256_K_38);
u32 w39 = bool_s1_54(w37) + w32 + bool_s0_61(w24) + w23; R42_RND_MAJ_K(w39, SHA256_K_39);
u32 w40 = bool_s1_54(w38) + w33 + bool_s0_61(w25) + w24; R42_RND_MAJ_K(w40, SHA256_K_40);
u32 w41 = bool_s1_54(w39) + w34 + bool_s0_61(w26) + w25;
u32 t1_41 = h + bool_S1_64(e) + bool_add_const32_k(CH(e, f, g), SHA256_K_41) + w41;
u32 t2_41 = bool_S0_64(a) + (((a ^ b) & xab) ^ b);
u32 a42 = t1_41 + t2_41;
u32 hm0 = bool_chk8_w7_cx(a42, c7_0, mf_0, cx_0, c7_1, mf_1, cx_1, c7_2, mf_2, cx_2, c7_3, mf_3, cx_3, c7_4, mf_4, cx_4, c7_5, mf_5, cx_5, c7_6, mf_6, cx_6, c7_7, mf_7, cx_7);
u32 hm1 = bool_chk8_w7_cx(a42, c7_8, mf_8, cx_8, c7_9, mf_9, cx_9, c7_10, mf_10, cx_10, c7_11, mf_11, cx_11, c7_12, mf_12, cx_12, c7_13, mf_13, cx_13, c7_14, mf_14, cx_14, c7_15, mf_15, cx_15);
u32 hm2 = bool_chk8_w7_cx(a42, c7_16, mf_16, cx_16, c7_17, mf_17, cx_17, c7_18, mf_18, cx_18, c7_19, mf_19, cx_19, c7_20, mf_20, cx_20, c7_21, mf_21, cx_21, c7_22, mf_22, cx_22, c7_23, mf_23, cx_23);
u32 hm3 = bool_chk8_w7_cx(a42, c7_24, mf_24, cx_24, c7_25, mf_25, cx_25, c7_26, mf_26, cx_26, c7_27, mf_27, cx_27, c7_28, mf_28, cx_28, c7_29, mf_29, cx_29, c7_30, mf_30, cx_30, c7_31, mf_31, cx_31);
u32 hm4 = bool_chk8_w7_cx(a42, c7_32, mf_32, cx_32, c7_33, mf_33, cx_33, c7_34, mf_34, cx_34, c7_35, mf_35, cx_35, c7_36, mf_36, cx_36, c7_37, mf_37, cx_37, c7_38, mf_38, cx_38, c7_39, mf_39, cx_39);
u32 hm5 = bool_chk8_w7_cx(a42, c7_40, mf_40, cx_40, c7_41, mf_41, cx_41, c7_42, mf_42, cx_42, c7_43, mf_43, cx_43, c7_44, mf_44, cx_44, c7_45, mf_45, cx_45, c7_46, mf_46, cx_46, c7_47, mf_47, cx_47);
u32 hm6 = bool_chk8_w7_cx(a42, c7_48, mf_48, cx_48, c7_49, mf_49, cx_49, c7_50, mf_50, cx_50, c7_51, mf_51, cx_51, c7_52, mf_52, cx_52, c7_53, mf_53, cx_53, c7_54, mf_54, cx_54, c7_55, mf_55, cx_55);
u32 hm7 = bool_chk8_w7_cx(a42, c7_56, mf_56, cx_56, c7_57, mf_57, cx_57, c7_58, mf_58, cx_58, c7_59, mf_59, cx_59, c7_60, mf_60, cx_60, c7_61, mf_61, cx_61, c7_62, mf_62, cx_62, c7_63, mf_63, cx_63);
u32 hm8 = bool_chk8_w7_cx(a42, c7_64, mf_64, cx_64, c7_65, mf_65, cx_65, c7_66, mf_66, cx_66, c7_67, mf_67, cx_67, c7_68, mf_68, cx_68, c7_69, mf_69, cx_69, c7_70, mf_70, cx_70, c7_71, mf_71, cx_71);
u32 hm9 = bool_chk8_w7_cx(a42, c7_72, mf_72, cx_72, c7_73, mf_73, cx_73, c7_74, mf_74, cx_74, c7_75, mf_75, cx_75, c7_76, mf_76, cx_76, c7_77, mf_77, cx_77, c7_78, mf_78, cx_78, c7_79, mf_79, cx_79);
u32 hm10 = bool_chk8_w7_cx(a42, c7_80, mf_80, cx_80, c7_81, mf_81, cx_81, c7_82, mf_82, cx_82, c7_83, mf_83, cx_83, c7_84, mf_84, cx_84, c7_85, mf_85, cx_85, c7_86, mf_86, cx_86, c7_87, mf_87, cx_87);
u32 hm11 = bool_chk8_w7_cx(a42, c7_88, mf_88, cx_88, c7_89, mf_89, cx_89, c7_90, mf_90, cx_90, c7_91, mf_91, cx_91, c7_92, mf_92, cx_92, c7_93, mf_93, cx_93, c7_94, mf_94, cx_94, c7_95, mf_95, cx_95);
u32 hm12 = bool_chk8_w7_cx(a42, c7_96, mf_96, cx_96, c7_97, mf_97, cx_97, c7_98, mf_98, cx_98, c7_99, mf_99, cx_99, c7_100, mf_100, cx_100, c7_101, mf_101, cx_101, c7_102, mf_102, cx_102, c7_103, mf_103, cx_103);
u32 hm13 = bool_chk8_w7_cx(a42, c7_104, mf_104, cx_104, c7_105, mf_105, cx_105, c7_106, mf_106, cx_106, c7_107, mf_107, cx_107, c7_108, mf_108, cx_108, c7_109, mf_109, cx_109, c7_110, mf_110, cx_110, c7_111, mf_111, cx_111);
u32 hm14 = bool_chk8_w7_cx(a42, c7_112, mf_112, cx_112, c7_113, mf_113, cx_113, c7_114, mf_114, cx_114, c7_115, mf_115, cx_115, c7_116, mf_116, cx_116, c7_117, mf_117, cx_117, c7_118, mf_118, cx_118, c7_119, mf_119, cx_119);
u32 hm15 = bool_chk8_w7_cx(a42, c7_120, mf_120, cx_120, c7_121, mf_121, cx_121, c7_122, mf_122, cx_122, c7_123, mf_123, cx_123, c7_124, mf_124, cx_124, c7_125, mf_125, cx_125, c7_126, mf_126, cx_126, c7_127, mf_127, cx_127);
chk128_res_t chk = bool_pack128_any(hm0, hm1, hm2, hm3, hm4, hm5, hm6, hm7, hm8, hm9, hm10, hm11, hm12, hm13, hm14, hm15, g_macro_w7_open);
if (chk.any) {
u32 e42 = d + t1_41;
if (check_w7_hits_r42(b0, w15, a42, a, b, c, e42, e, f, g, chk.hm_lo, chk.hm_hi)) return 1u;
}
}
#undef R42_RND_MAJ_K
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r42(void) {
const u64 lim_hi = R42_G_MACRO_HI, lim_lo = R42_G_MACRO_LO;
u64 hi = 0ULL, lo = 0ULL;
while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
for (u32 ci = g_ncores; ci < R42_MAX_CORES; ci++) { g_c_MF[ci].v = 0u; g_c_VF[ci].v = 1u; }
g_macro_n_w7 = 0u; g_macro_n_f67 = 0u; g_macro_n_g1 = 0u; g_macro_w7_open = 1u;
for (u32 kw = 0u; kw < R42_K_MACRO; kw++) {
if (run_window_r42()) return 1u;
}
lo++;
if (lo == 0ULL) hi++;
}
return 0u;
}
u32 r42_b31_routeB_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
chacha20_init_coins(coins0, coins1, coins2, coins3, coins4, coins5, coins6, coins7);
g_ncores = 0u;
g_r42_found = 0u;
if (!phase1_collect_routeB_cores()) return 0u;
return phase2_online_r42();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 4b23667e7a7a27c102fbc66e16e7ae806d13c69766389902198ae0bf09548f6f`, All 9 Manifest Experiments)

Every numeric Trial-0 observation emitted by all nine manifest experiments under the exact `sha256-r42-prefix-v1` public-seed binding is quoted verbatim below (none enters any charged bound). For reference against `r42-v8-h8-h10-live-regen`, the participant-run `31,457,280`-outer per-outer ChaCha20 uncapped means and SDs (Table 4.1) are: `quad: mean=34.993781, sd=48.406813`, `pair15: mean=38.492199, sd=74.536481`, `pair16: mean=55.111148, sd=84.643877`, `ex1: mean=71.857246, sd=144.711434`, `eq15: mean=0.062045, sd=1.406783`, `f14_lo11: mean=0.000203, sd=0.026489`.

- `r42-b31-routeB-consistency` (`experiments/verify_r42_b31_routeB.py`): `hoist42_ok=1`, `core19_ok=1`, `complete=1`, `sched7_ok=7`, `br1_8192_ok=1`, `f16_32768_ok=1`, `k6_64_ok=1`, `f14_gray32_ok=1`, `anchor_f7_card=32768`, `h8_exp_qhi=5456511.92`, `h8_exp_p15hi=27427.29`, `h8_exp_p16hi=27565.09`, `h8_exp_eq15=121.68`, `d2_ovf_e10=1.7856`, `all_kat_ok=1`
- `r42-b31-fips-s28-witness` (`experiments/verify_r42_fips_s28_witness.py`): `fips_sched_dw_ok=1`, `s18_backsolve_ok=1`, `s20_r19_det_ok=1`, `s27_only_h_msb=1`, `s28_r27_cancel_eq=1`, `s42_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=21`, `p2_prefix_hits=8`, `backsolve_s6_ok=1`, `mask_hit_ok=1`, `complete=1`
- `r42-b31-h1h2-h3-smc` (`experiments/verify_r42_h3_smc_tail.py`): `real_cores_ok=4`, `biject_err=0`, `smc_bad0=0`, `smc_r42_eq=12`, `smc_f27_42r=3`, `smc_pool_b=28.0`, `h1_wins=1`, `h1_col24=153`, `h1_hit16=2`, `h2_f67_lo2=546`, `h2_w16_lo2=499`, `h2_joint_lo6=116`, `h2_joint_ratio=0.872`, `complete=1`
- `r42-b31-h4-f12-live` (`experiments/verify_r42_h4_f12_live.py`): `n_tid=512`, `n_f13=512`, `n_eq12_ex=0`, `n_f12_root=0`, `n_f12_tid=0`, `n_f12_c32=0`, `sum_f12_c32_sq=0`, `n_f12_xor=0`, `n_cap=0`, `n_bridge_fail=0`, `complete=1`, `f13_card_exact=2485568`, `c32_eb99_b=15.285862`
- `r42-v5-h4-r8-f7-live` (`experiments/verify_r42v5_r8_f7_live.py`): `n_f7_ctx=1024`, `n_sheets=24`, `mask_bits=32`, `f7_nz=0`, `f7_ss15=0`, `f7_sum=0`, `f7_max=0`, `bad_f7=0`, `bad_fix14=0`, `r8_id_ok=64`, `r8_id_bad=0`, `complete=1`, `kat_40960_ok=1`
- `r42-b31-iv-to-s6-binding` (`experiments/verify_r42_binding_path_v1.py`): `messages=32`, `back_solve_ok=32`, `dw7_const_ok=32`, `core_agree=32`, `tail_agree=32`, `fast_w76_id_ok=32`, `self_test_binding_ok=1`, `complete=1`
- `r42-v5-h6-panel-provenance` (`experiments/verify_r42_h6_panel_provenance.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_288=0.420031`, `p_os99_strat=0.41139`, `p_eb99_trunc=0.367887`, `coh_min_p_os99=0.41`, `anova_F=1.981761`, `tost90_b=0.040756`, `f27_given_42r=0.127128`, `mean_R2q=18.2639`, `armA_valid_w17=64`, `armR_valid_w17=64`, `armR_no_core=0`, `fwd_fail=0`, `complete=1`
- `r42-v8-h8-h10-live-regen` (`experiments/verify_r42_v8_h8_h10_regen.py`): `n8_outers=30`, `mean_q=50.767`, `mean_p15=18.3`, `mean_p16=111.3`, `mean_ex1=112.6`, `eq15_hits=71`, `bdet_viol=0`, `eq15_lo4=5`, `f14_lo11=0`, `f14_lo4=0`, `trips_h10=0`, `rch_exact_ok=4`, `rch_miss=0`, `h11_arr=4`, `h11_hits=2`, `h11_ovl=0`
- `r42-v8-kat` (`experiments/verify_r42_v8_kat.py`): `kat_bad=0`, `g_cc20=61984`, `g_pre16_chk=22`, `g_pre16_dual=28`, `g_qctx=6`, `g_dual_q=25`, `g_p16ctx=5`, `g_chk1_p16=20`, `g_carry=54`, `g_f14_lo11=1943`, `g_chk128_cx=27008`, `chacha20_rfc_ok=1`
