# SHA-256 R = 43 v6h (`R43-P7` [Scoped `H1`/`H-PRG` Per-Window Pairwise + Counter-Distinctness & Organizer-Run ChaCha20+HChaCha20 Balance Gate + Class-94 Itemized Recovery Stores + Class-95 Complete Category Derivations + Class-88 Zero-Ordinal] `FORTRESS-3B` Route-B Exhibited + RFC-8439 ChaCha20-256-CTR + `BitSlice-Unified v6` `54`g Carry + `1,943`g `lo11_8pfx` + 100% Whole-Unit `B_det` Caps + `M_max = 12` Campbell Shared-Draw + `75`g Exact `F_7`) — `151.135445596454` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r43-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_43 = 66771`, `N_43 = 74831`, `target_config_sha256 = 8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6`).
- **Probability Space (Fresh Independent Algorithmic Coins Input + 256-Bit Non-Wrapping ChaCha20-256-CTR, Fixed Selected Target):** For the fixed target `sha256-r43-prefix-v1`, the exhibited entry point `u32 r43_r43p7_v6_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` receives 256 fresh independent uniform random bits (`coins0..coins7`). Claimed `success_probability = 0.39` is strictly over uniform `(coins0..coins7)` under declared heuristics `H1..H12`. At entry, it invokes the exhibited deterministic zero-hardcode constructive generator `preprocess_select_path_and_witness(&g_pre)` (taking ONLY public FIPS-180-4 SHA-256 primitives `SHA256_IV_0..7`, `SHA256_K_0..42`, `B31_DK = 1<<31`, `s0/s1/S0/S1` and writing ALL 55 path/CORE/CG25/K6/fiber/gauge constants into `g_pre`, consumed downstream by Phase 1 & Phase 2; standalone runtime `0.3499 s`), then `chacha20_init_coins(coins0..coins7)` latches the 256-bit root key, zeroes the **256-bit CTR counter** `(g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3)`, and derives the initial 256-bit subkey via XChaCha20 `chacha20_rekey()` (`HChaCha20`, re-invoked automatically whenever low `(c0, c1)` carries every `2^128` blocks, billed for all `n_rekey = 1416243` calls in `top_chacha_rekey_*` and `top_chacha_rekey_direct`). EVERY pseudorandom word in both phases is expanded through the exhibited, stock-cap-counted 20-round RFC-8439 `chacha20_block_512()` (`336 int32_add + 320 int32_xor = 61,984 g/block`, `nm -u = EMPTY`). In Phase 1, each 3-block ChaCha20 triple (`1,536` bits) unpacks `10` strictly disjoint `148`-bit generated outers (`1,480 <= 1,536` bits via `bool_unpack_r43_outer_0..9` consuming `g_pre.a18_fix` and `g_pre.cg25_mask_u4`, `0` shared bits across outers!). Total generator calls across the entire run are `P1_G_WIN * (3 * 2^82 + 1688849860263937) + R43_G_WIN * 2^18 = 481922230798106895723157012511108640733173817` (`2^148.4336`, more than `106` bits below the `2^256` counter period, and `256 > time_log2 = 151.135445596454`), so all generator inputs remain distinct and the 256-bit CTR counter cannot wrap within the charged run. Under the declared PRF heuristic (`H-PRG` over the uniform 256-bit seed in `H1`, `H4`, `H11`), keyed RFC-8439 ChaCha20+HChaCha20 stream expansion and 43R `compress43(IV, B_0)` are modeled as behaving as random for the counted events: per-window pairwise-independent uniform words within each `2^16`-step window, and separated across windows by the counter-distinctness argument under `H-PRG`. At the empirical scale, `verify_r43_v6h_h1_chacha_balance.py` (`4,096` Trial-0 / `12,256` across 256 trials, `bal_eps_b=0.0577`, `bal_margin_rem_b=2.3673`, `bal_bound_ok=1`) enters the `H1` empirical balance margin audit (corroborating per-window pairwise balance and cross-window distinctness at the measured scale, with extrapolation to full scale explicitly declared under `H1` `H-PRG`), while the remaining 9 public-seed scripts including the `18,368`-draw `verify_r43_v4_h1_h2_live.py` are replication audits only and enter no bound (`H12`).
- **Setup and Advice Accounting (Route-B Exhibited Zero-Hardcode Constructive Generator):** (1) The `R43-P7` differential path (`dW[18..7]`, `T_8=0x8154c4a0u`, `25b-CG` Floating-`W[18]` `k6` + `2q-SG`), (2) all runtime schedule/CORE/CG25/K6/fiber/gauge constants (`g_pre.*`, e.g., `w16_base=0x435c9680u`, `w17_base=0xc5ffa67eu`, `w15_base=0x8f387479u`, `w7_wit=0xd92ed679u`, `w18_l=0xb9266869u`, `w19_ref=0x68a2be24u`, `ring_ca=0x8ed5084bu`, `ring_ce=0x8ed5084bu`, `a18_fix=0xb23c0240u`, `est |2q-SG|=187,474`), and (3) the archival 288-core panel are accounted for as follows. Generation of the path and all witness constants is explicitly charged inside `preprocessing_log2 = 150.375048925744` and exact `absolute_gate_work_bound` via direct gate component `preprocessing_path_witness_generation` = `57033167801606` gates (Table 2.2C, `[LEDGER-CITE:PREPROC_PATH_SETUP]`) and exhibited in freestanding C99 (`preprocess_select_path_and_witness(&g_pre)` in `r43_r43p7_v6e.c`, `0 B` RAM arrays, `0` varshifts, placed BEFORE all Phase-1/2 macros so it receives ZERO hardcoded target inputs, with 21 enforced `u32` `for` loops); this constructive procedure remains **uniform algorithm design** derived solely from public FIPS-180-4 SHA-256 primitives (target-independent), while every runtime `S_19` core is generated from scratch inside `phase1_collect_routeB_cores()` and charged in full inside `preprocessing_log2`. **Zero target-specific material or archival panel data is retained at runtime (`nonuniform_advice_log2_bytes = 0`)** — the archival 288-core panel is offline validation evidence only and never enters `r43_r43p7_v6e.c`.
- **Exact Ledger Totals:** `absolute_gate_work_bound = 209358410846954491139413392191860062955202067124891` gates (`B_PRE + B_ONLINE + top_chacha_rekey + top_level_dispatcher`, where `B_PRE = B_PRE_P1 + preprocessing_path_witness_generation = 123591387139066205955106142853113654342876840500568` g), **`time_log2 = 151.135445596454`**, **`board_score = 151.135445596454`**, `preprocessing_log2 = 150.375048925744`, `online_log2 = 149.847965680002`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Profile Reference & `FORTRESS-3B` Margin (`sha256-r43-prefix-v1`, `memory_log2_bytes = 20`):** Sets `baseline_improved = sha256-r43-nominal-v2` (`nominal-reference-only` `128` b) per profile schema, retains full `+1.000000 b` (`rho_chain_eff >= 0.500000`) H4 reserve (`H4 = 148.066184` b/outer) plus **`FORTRESS-3B` fixed-bound H4 immunity of `+3.050` b** above `147.066184` b (`+2.050` b extra beyond `+1.000 b`, holding `p_os99_288 = 0.403564 > 0.39` and `p_os99_strat = 0.400542 > 0.39` at `Delta_P1 = +3.0000 b` / `rho_chain_eff = 0.1250`), and **`+2.425` b fixed online margin**.
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 33217851452439435321` (`WIN_P1_OUT = 10 * 2^82` disjoint generated ChaCha20 outers/win across `2^28` generated `2^54`-triple epochs modeled as independent under `H1`/`H4`, `B_WIN_P1 = 3720631580161695432653626973922` g/win = `76,940.86` g/outer = `1.1523` `D_43`/outer, `B_PRE_P1 = 123591387139066205955106142853113654285843672698962` g + `preprocessing_path_witness_generation = 57033167801606` g -> `B_PRE = 123591387139066205955106142853113654342876840500568` g); `R43_G_WIN = 103802590480032862413871994590461952` (`2^18` sub-windows x `2^16` draws = `2^34` draws/win across up to `M_max = 12` pairwise-distinct cores, `B_WIN_P2_TOT = 826251284397244` g/win = `48,094.15` g/draw = `0.7203` `D_43`/draw, `B_ONLINE = 85767023707888285184307249338746408612239835660288` g, `target_compressions = 1572866 * 103802590480032862413871994590461952` @ `N_43 = 74831`); `top_chacha_rekey = 85390955442` g (`n_rekey = 1416243`); `top_level_dispatcher = 8593` g.
- **Exhibited C99 Binary & Memory Envelope (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, `x86_64`):** `r43_r43p7_v6e.c` (`180,845` B, SHA-256 `58aa32aa7256f5b628ca7d4b7fa56361a7ee19e8361fd2605c30d86d3bbfa782`), compiled cleanly under both `-O2 -std=c99 -ffreestanding -Werror` and `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`, **`nm -u = EMPTY`**; unified peak memory **`267,524 B <= 1,048,576 B`** (`781,052 B` spare; `.text = 166,216 B`, `.bss = 93,484 B` including the `18,432 B` `ab = 4` `M_max = 12` SoA core bank, `.note.gnu.property = 32 B`, `.rodata = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, peak stack `7,280 B`, registers `512 B` — this envelope counts the live scalar register working state in the bytes).
- **Fresh-Coin Success Probability vs. 99% Panel Confidence (Disjoint Generated-PRF Outers + 100% Whole-Unit `B_det` Reserves + True `K = min(N, 12)` Multi-Core Campbell Bound):** Under `H1`, `H4`, and `H11`'s declared PRF event model, every one of the `10 * 2^82` generated outers in a Phase-1 window reads its own strictly disjoint `148` bits from keyed RFC-8439 ChaCha20+HChaCha20 (`0` shared bits) and is modeled as succeeding independently with `p_outer >= 2^-148.066184`, giving `p_win = 1 - (1 - p_outer)^(10 * 2^82) >= 1 - exp(-10 * 2^82 * p_outer) >= 1.294484685789e-19`. `phase1_run_window()` emits at most 1 distinct core per window (`g_win_emitted = 1u`) and returns `(g_ncores >= 12u) ? 1u : 0u`, so `phase1_collect_routeB_cores()` continues across windows until `K = min(N, 12)` distinct cores are collected (`N ~ Bin(P1_G_WIN, p_win)` under `H1`/`H11`, `lam = 4.300000`, `Pr(N >= 13) <= 3.4056e-03`, effective truncation `<= 1.3066e-06`). Deducting `EPS_CAP_TOTAL = 5e-5` (whole-unit `B_det` grand cap budget `5.9069e-06`, `2x` stress `1.1814e-05 < 5e-5`) gives 99.0% panel LCBs **`p_os99_288 = 0.873443`**, **`p_os99_strat = 0.870859`**, **`p_eb99_bg1 = 0.887954`**, and cohort LCBs **`[0.864937, 0.878380, 0.868886]`** (`> 0.800 >> 0.39`). Holdout claim: none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

## 2. Exact Direct Gate Components & Complete 2-Input Boolean Circuit Derivations
Every `direct_gate_components` ID in `gate-ledger.json` (15 total) is listed verbatim below with its exact gate-by-gate lowering (`AND`/`OR`/`XOR` = 1 g; `NOT`/constant wire tap/constant shift = 0 g) and `3*(dc + wb) + frame` derivation:

- `p1_ctrl_wb_frame_direct` = `33217851452439435321` * `745652424632712470435120876913` = `3 * 48736139223059292672872727519 (dc, incl. +1 terminating exit tests) + 3 * 180644723411764010704039450244 (wb) + 57509836728242560304384343624 (frames)` g/win (`K_f = 1 -> 3 g/call` on all 22 `dfs_v6_0..21`, `eq16_leaf_v6`, `eq16_leaf_full32`, plus exact `chacha20_block_512` and cold-helper frames).
- `p1_bool_v6_outer` = `33217851452439435321` * `99083560175615007158918184960` = `48357032784585166988247040 * (15 * 64 [bool_S0_64] + 7 * 64 [bool_S1_64] + 641 [11x const adders: 2*53g + 2*57g + 3*59g + 4*61g] + 0 [bool_el16_from_er16/s1_el16])` = `48357032784585166988247040 * 2049` g/win.
- `p1_bool_v6_quad` = `33217851452439435321` * `253436249086417419209870938486` = `1700914423398774625569603614 * (54 [slice1_carry] + 1 [lfsr5] + 4 [eq5_1] + 2 * 3 [snap0] + 28 [pre17_dual] + 6 [qctx] + 2 * 25 [chk_dual_q])` = `1700914423398774625569603614 * 149` g/win (`W_Q_CALLS = 31 * 54868207206412084695793664 + 30`).
- `p1_bool_v6_pair16` = `33217851452439435321` * `215223092936811403041895878010` = `1871505155972273069929529374 * (54 [slice1_carry] + 1 [lfsr5] + 4 [eq5_1] + 3 [snap0] + 22 [pre17_chk] + 31 [chk_dual_pack])` = `1871505155972273069929529374 * 115` g/win (`W_P16_CALLS = 31 * 60371134063621711933210624 + 30`).
- `p1_bool_v6_pair17` = `33217851452439435321` * `361735567500453166872935796690` = `2679522722225579013873598494 * (54 [slice1_carry] + 1 [lfsr5] + 4 [eq5_1] + 3 [snap0] + 28 [pre17_dual] + 5 [p17ctx] + 2 * 20 [chk1_p17])` = `2679522722225579013873598494 * 135` g/win (`W_P17_CALLS = 31 * 86436216845986419802374144 + 30`).
- `p1_bool_v6_ex1` = `33217851452439435321` * `370296725894162760358328011884` = `3493365338624176984512528414 * (54 [slice1_carry] + 1 [lfsr5] + 4 [eq5_1] + 22 [pre17_chk] + 25 [post16_chk1])` = `3493365338624176984512528414 * 106` g/win (`W_EX1_CALLS = 31 * 112689204471747644661694464 + 30`).
- `p1_bool_v6_inc_hi` = `33217851452439435321` * `14757266040559374078291476480` = `54868207206412084695793664 * 29 [bool_inc16] + 146807350909608131735584768 * 49 [bool_inc26] + 112689204471747644661694464 * 53 [bool_inc28]` g/win.
- `p1_bool_v6_leaf_lo11` = `33217851452439435321` * `6729302656828092894035312640` = `3060164918975940379279360 * (2 * 64 [bool_S0_64] + 2 * 64 [bool_S1_64] + 1943 [bool_chk_f15_lo11_8pfx])` = `3060164918975940379279360 * 2199` g/win.
- `p2_ctrl_wb_frame_direct` = `103802590480032862413871994590461952` * `3747388128471` = `3 * 54626642569 (dc) + 3 * 1189973307904 (wb) + 13588277052 (frames)` g/win (itemized per Phase-2 region in Table 3.4A; strictly excludes `compress43_reg` in `target_compressions` and the `65` conditional recovery-output stores itemized in `p2_recovery_out_stores_direct`).
- `p2_recovery_out_stores_direct` = `103802590480032862413871994590461952` * `5087435077` = `786433 * 6469` g/win (Table 3.4B: `diff!=0` OR-tree + branch enable + `65` fixed-dest conditional write-enable gates for `g_r43_out_m0`/`g_r43_out_m1` packed into 32 fixed big-endian 32-bit word registers, 4 byte elements per aligned 32-bit word, constant compile-time offsets `0..127`, `0` variable lane-select / `0` read-modify-write, plus `g_r43_found`; `+1` terminating exit tests billed in Table 3.4; strictly disjoint from `p2_ctrl_wb_frame_direct`).
- `p2_bool_a3_sweep` = `103802590480032862413871994590461952` * `62586263437312` = `17179869184 * (1359 [23x K43] + 4 * 108 [u16] + 23 * 54 [s1] + 10 * 61 [s0])` = `17179869184 * 3643` g/win.
- `p2_bool_f7_exact12` = `103802590480032862413871994590461952` * `15874199126016` = `17179869184 * (12 * 75 [bool_chk_f7_exact] + 24 [bool_pack12_any])` = `17179869184 * 924` g/win.
- `top_chacha_rekey_direct` = `1416243` * `774` = `1416243 * (3 * 0 [dc] + 3 * 256 [wb: g_rng_sub_0..7] + 3 * 2 [chacha20_rekey K_f=2 frame])` = `1096172082` gates (covering startup + every `2^128`-block HChaCha20 rekey; stock ops in Table 2.2B).
- `top_level_dispatcher` = `2190 + 770 + 1343 + 4290` = `8593` gates — exact gate-by-gate lowering of post-preprocessing `r43_r43p7_v6_attack(coins0..coins7)` (`chacha20_init_coins` frame/wb + `g_ncores/g_r43_found`) and one-time boundary init/exit of `phase1_collect_routeB_cores()` and `phase2_online_r43()` (Table 2.2; strictly disjoint from `preprocessing_path_witness_generation`, `top_chacha_rekey_direct`, `p1_*`, `p2_*`).
- `preprocessing_path_witness_generation` = `907264 + 27712 + 310800 + 308064 + 20394112 + 21228173440 + 36652311424 + 648292625024 + 648292799104 + 27660617187456 + 27660700418176 + 989200512 + 2384461952 + 110231680 + 1817036672 + 165937280 + 73408 + 2298880 + 74699776 + 351113707840 + 704643200 + 47569 + 99 + 162` = `57033167801606` gates — `[LEDGER-CITE:PREPROC_PATH_SETUP]` exact unconditional worst-case stock-cap + `3*(dc+wb)` + `K_f=1` call-frame gate-by-gate lowering of exhibited zero-hardcode constructive generator `preprocess_select_path_and_witness(&g_pre)` (21 enforced `u32` `for` loops, `526,736` top-level iterations + nested worst-case bounds + terminating exit tests, outputting all 55 `g_pre.*` constants consumed downstream by Phase 1/2; Table 2.2C; strictly disjoint from `top_level_dispatcher`, `top_chacha_rekey_direct`, `p1_*`, `p2_*`; included in `preprocessing_log2` and `B_TOTAL`).

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering (`BitSlice-Unified v6` + `1,943`g `lo11_8pfx` + Phase-2 A3 + Exact `75`g `F_7`)
| Circuit Primitive | Sub-Operation (from Exhibited C99 Body) | Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT` = 0 g) | Gates |
|---|---|---|---:|
| `bool_pre17_chk_b` (`p1_bool_v6_pair16/ex1`) | 4x `x0..3` (`4`) + 4x `e13/a9` (`4`) + 2x `ae` (`2`) + 4x `x4/5,eb` (`4`) + 2x `xa` (`2`) + `maj/ch` terms (`6`) | `4 + 4 + 2 + 4 + 2 + 6` | **`22`** |
| `bool_pre17_chk_dual_b` (`p1_bool_v6_quad/pair17`) | 4x `x0..3` (`4`) + `ae0/1` (`4`) + `x4/5,eb0/1` (`6`) + `xa0/1` (`4`) + `mRx/Lx` (`2`) + 8x `AND` (`8`) | `4 + 4 + 6 + 4 + 2 + 8` | **`28`** |
| `bool_post16_qctx_b` (`p1_bool_v6_quad`) | `k8L, k8R, k_rhs` (`3`) + `df` 3-XOR (`3`) | `3 + 3` | **`6`** |
| `bool_post16_chk_dual_q_b` (`p1_bool_v6_quad`) | `e/t/x/a` (`8`) + `maj/ch` (`8`) + `bok0/1` (`5`) + `q1` 4x XOR (`4`) | `8 + 8 + 5 + 4` | **`25`** |
| `bool_post16_p17ctx_b` (`p1_bool_v6_pair17`) | `k6, k7, k8L, k8R, k_rhs` (`5` XOR) | `5` | **`5`** |
| `bool_post16_chk1_p17_b` (`p1_bool_v6_pair17`) | `e/t/x/a` (`8`) + `maj/ch` (`8`) + `bok` (`4`) | `8 + 8 + 4` | **`20`** |
| `bool_post16_chk1_b` (`p1_bool_v6_ex1`) | `k6/k7/k8L/k8R` (`4`) + `e/t/x/a` (`8`) + `maj/ch` (`8`) + `s1_/bok` (`5`) | `4 + 8 + 8 + 5` | **`25`** |
| `bool_post16_chk_dual_pack_b` (`p1_bool_v6_pair16`) | `k8L/k8R` (`2`) + `e/t/x/a` (`8`) + `maj/ch` (`8`) + `bok0/1` (`9`) + `q1` (`4`) | `2 + 8 + 8 + 9 + 4` | **`31`** |
| `bool_slice1_carry_b` (`p1_bool_v6_*`) | 6x `BOR3` (`18`) + 2x `BOR3_K` (`6`) + 4x `ADD3`/`ADD3_K` (`12`) + `bok=1` carry collapse (`18`) | `18 + 6 + 12 + 18` | **`54`** |
| `bool_chk_f15_lo11_8pfx` (`p1_bool_v6_leaf_lo11`) | Bit-0 2 paths (`44`) + 46x `LO11_S` bits 1..9 (`46*38=1,748`) + 8x `LO11_E1` bit 10 (`8*18=144`) + 7 OR | `44 + 1748 + 144 + 7` | **`1,943`** |
| `bool_lfsr5` / `bool_eq5_1` / `bool_snap0` | 5b LFSR (`1`) / `==1` (`4`) / conditional toggle (`<=3`) | `1` / `4` / `3` | **`1`/`4`/`3`** |
| `bool_inc16` / `bool_inc26` / `bool_inc28` (`p1_bool_v6_inc_hi`) | Wrap-proof 16b/26b/28b HA ripple (`2*n - 3`, strictly `> B_det_10out`) | `29` / `49` / `53` | **`29`/`49`/`53`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_v6_outer/leaf_lo11`) | Wire-rotated 32-bit 3-input XOR trees (`32 * 2`) | `64` / `64` | **`64`/`64`** |
| `bool_add_const32_k` (`p1_bool_v6_outer` / `p2_bool_a3_sweep`) | 11 P1 const adders (`641`) / 23 `K43` const adders (`1,359`) (`2*(31-tz)-1`) | `641` / `1,359` | **`641`/`1,359`** |
| `bool_add_u32_u16` / `bool_s1_54` / `bool_s0_61` (`p2_bool_a3_sweep`) | 32b+16b adder (`108` x 4) / `s1` (`54` x 23) / `s0` (`61` x 10) | `108` / `54` / `61` | **`108`/`54`/`61`** |
| `bool_chk_f7_exact` / `bool_pack12_any` (`p2_bool_f7_exact12`) | Exact `F_7(0xffff7ce0)` (0 FPs over `2^32`, x 12) / 12b pack-any | `12 * 75 + 24 = 924` | **`75`/`24`** |
| `bool_unpack_r43_outer_0..9` / `bool_el16_from_er16` / `bool_s1_el16` / `bool_adv_q` / `bool_pack_*` / `bool_tog_*` | Compile-time disjoint bit-wire routing, `^const` (`NOT`), & bit-shifts | `0` 2-input gates | **`0`** |

### Table 2.2: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`8593` g) & `top_chacha_rekey_direct` (`1096172082` g)
| Lowered C99 Operation | Exact Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r43_r43p7_v6_attack(): chacha20_init_coins(coins0..7)` | `K_f=1, W_a=256, W_r=0` call-frame (`3`) + `wb=512` (`g_rng_root_0..7` + `g_rng_ctr_0..3` = `1536`) | `1,539` |
| `r43_r43p7_v6_attack(): g_ncores = g_r43_found = 0u` | `2 x 32`-bit write-enable muxes (`2 * 3 * 32`) | `192` |
| `r43_r43p7_v6_attack(): 10-macro spec_bad runtime guard` | `10*32 (XOR) + 9*32 (OR) + 63 (not_equal) + 3 (dc) + 96 (wb)` | `770` |
| `r43_r43p7_v6_attack(): call p1 + branch + return p2` | `99 (p1 frame) + 162 (if !p1) + 198 (p2 frame + ret)` | `459` |
| `phase1_collect_routeB_cores()` boundary | `384 (hi/lo init) + 639 (+1 while exit) + 320 (return select)` | `1,343` |
| `phase2_online_r43()` boundary + 12-core `act_mask` | `384 (hi/lo) + 96 (act_mask=0) + 12*(125+32+3+96) + 639 (+1 exit) + 99 (ret)` | `4,290` |
| **Total `top_level_dispatcher`** | `1539 + 192 + 770 + 459 + 1343 + 4290 = 2960 + 1343 + 4290` | **`8593`** |

| Lowered Operation (`top_chacha_rekey_direct`, `n_rekey = 1416243`) | Exact Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `chacha20_rekey()` call-frame mux (`K_f = 2`, `W_a = 0`, `W_r = 0`) | `1416243 * (3 * 2)` | `8497458` |
| `chacha20_rekey()` write-enable (`g_rng_sub_0..7`: `wb = 256` b, `dc = 0`) | `1416243 * (3 * 256)` | `1087674624` |
| **Total `top_chacha_rekey_direct`** | `1416243 * (6 + 768) = 1416243 * 774` | **`1096172082`** |

### Table 2.2B: Periodic HChaCha20 `chacha20_rekey` Stock Caps (`n_rekey = 1416243`, Total Stock `84294783360` g)
| Ledger Category | Per-Call Count | Total Count (`n_rekey`) | Unit Cap (g) | Total Gates |
|---|---:|---:|---:|---:|
| `top_chacha_rekey_int32_add` | `320` | `453197760` | `154` | `69792455040` |
| `top_chacha_rekey_int32_xor` | `320` | `453197760` | `32` | `14502328320` |

### Table 2.2C: `[LEDGER-CITE:PREPROC_PATH_SETUP]` Exact Gate-by-Gate Lowering of Exhibited Zero-Hardcode `preprocessing_path_witness_generation` (`57033167801606` g, `preprocess_select_path_and_witness(&g_pre)`)
| Exhibited C99 Stage (`preprocess_select_path_and_witness(&g_pre)`) | Enforced `for` Bound (`N + 1` Exit Tests) | Per-Iter x Trips + Init/Exit (`g`) | Stage Gates |
|---|---|---|---:|
| Stage 0: FIPS s0^{-1} Cayley-Hamilton 32-basis verification | `PRE_S0INV_BITS = 32` (`+1` exit test) | `32 * 28348 + 128` | `907264` |
| Stage 1: Closed-form b=31 E8-SUPER#2 CORE_* S_20 mask split | `PRE_CORE_BITS = 32` (`+1` exit test) | `32 * 862 + 128` | `27712` |
| Stage 2a: DW14 & IMG_DS1_4/5 signed-subset sign-class search | `PRE_DW14_SUBS = 8` (`+1` exit test) | `8 * 38834 + 128` | `310800` |
| Stage 2b: DW17 positive sign-class selection over s0(s0(B31)) | `PRE_DW17_SUBS = 8` (`+1` exit test) | `8 * 38492 + 128` | `308064` |
| Stage 3a: DW16 minimum modular-weight scan over s0^3(B31) | `PRE_DW16_SUBS = 512` (`+1` exit test) | `512 * 39832 + 128` | `20394112` |
| Stage 3b: Joint (DW16, DW15) carry-compat discovery against D_f15 | `PRE_DW16_SUBS * (32 + PRE_DW15_SUBS) = 512 * 1,056` (`+1` exit test) | `512 * 41461276 + 128` | `21228173440` |
| Stage 3c: Zero-ordinal minimax-(NAF,hw) DW12 + F_17_joint W17_BASE | `PRE_DW12_SUBS * PRE_W17_SEARCH = 128 * 131,072` (`+1` exit test) | `128 * 286346182 + 128` | `36652311424` |
| Stage 4a: DW13 Pass 1 max (F_14, F_13) density over s1(s0(B31)) | `PRE_DW13_SUBS * (PRE_DW13_SAMP + PRE_DW13_F13) = 512 * 786,432` (`+1` exit test) | `512 * 1266196533 + 128` | `648292625024` |
| Stage 4b: DW13 Pass 2 best (F_14, F_13) minimum selection | `PRE_DW13_SUBS * (PRE_DW13_SAMP + PRE_DW13_F13) = 512 * 786,432` (`+1` exit test) | `512 * 1266196873 + 128` | `648292799104` |
| Stage 5a: DW7 Pass 1 s0^{-1} inversion + F_7 peak density | `PRE_DW7_DISCOV * PRE_DW7_EVAL = 32,768 * 524,288` (`+1` exit test) | `32768 * 844135046 + 128` | `27660617187456` |
| Stage 5b: DW7 Pass 2 best (|F_7|, hw(T_8)) + W7_WIT selection | `PRE_DW7_DISCOV * PRE_DW7_EVAL = 32,768 * 524,288` (`+1` exit test) | `32768 * 844137586 + 128` | `27660700418176` |
| Stage 6a: Full F_15(D_f15) 2^15 scan for min W15_BASE | `PRE_F15_ENUM = 32,768` (`+1` exit test) | `32768 * 30188 + 128` | `989200512` |
| Stage 6b: Full F_15(D_f15) 2^15 scan for 5-vector F15B basis | `PRE_F15_ENUM * 32 = 1,048,576` (`+1` exit test) | `32768 * 72768 + 128` | `2384461952` |
| Stage 7a: Br1(W[16]) fiber witness discovery over free_m16 | `PRE_W16_SEARCH = 65,536` (`+1` exit test) | `65536 * 1682 + 128` | `110231680` |
| Stage 7b: Br1(W[16]) 1..4-bit kernel descent to min W16_BASE | `32 * (32 + 32^2 + 32^3) = 1,082,368` (`+1` exit test) | `32 * 56782392 + 128` | `1817036672` |
| Stage 8a: F_18(W[18]) witness discovery (tz(K18+w18)==0) | `PRE_W18_SEARCH = 65,536` (`+1` exit test) | `65536 * 2532 + 128` | `165937280` |
| Stage 8b: k6 1-bit invariance scan (4 singleton basis vectors) | `32` (`+1` exit test) | `32 * 2290 + 128` | `73408` |
| Stage 8c: k6 2-bit invariance scan (2-bit basis vector) | `32 * 32 = 1,024` (`+1` exit test) | `32 * 71836 + 128` | `2298880` |
| Stage 8d: k6 3-bit invariance scan (3-bit basis vector) | `32 * 32 * 32 = 32,768` (`+1` exit test) | `32 * 2334364 + 128` | `74699776` |
| Stage 9a: High-|2q-SG| gauge anchor (ring_ca, ring_ce) search | `PRE_GAUGE_CANDS * PRE_GAUGE_SAMP = 64 * 2,097,152` (`+1` exit test) | `64 * 5486151683 + 128` | `351113707840` |
| Stage 9b: W19_REF 2q-SG witness search (tz(K19+w19)==4) | `PRE_W19_SEARCH = 262,144` (`+1` exit test) | `262144 * 2688 + 128` | `704643200` |
| Straight-line `CORE_*`/`CG25`/`g_pre` field writes & `SHA256_K_15..19` derivations | `1` (acyclic) | `46*154[add] + 55*32[and] + 2*63[eq] + 34*63[neq] + 33*32[or] + 31*154[sub] + 39*125[ucmp] + 147*32[xor] + 3*72[dc] + 3*6944[wb]` | `47569` |
| Call-frame (`K_f=1, W_a=64, W_r=32`) + caller `if (!...(&g_pre)) return 0u` guard | `1` call | `99 [3*0*64 + 3*1*32 + 3] + 162 [63 eq + 3 dc + 96 wb]` | `261` |
| **Total `preprocessing_path_witness_generation`** | `21 enforced u32 loops (whole-body ops: 106397250078*154[add] + 337801543*32[and] + 35759409586*63[eq] + 42312074*63[neq] + 19468449*32[or] + 5243200*96[sel] + 35486615567*154[sub] + 35342498484*125[ucmp] + 247846416563*32[xor] + 3*71148939053[dc] + 3*6784421194272[wb])` | `907264 + 27712 + 310800 + 308064 + 20394112 + 21228173440 + 36652311424 + 648292625024 + 648292799104 + 27660617187456 + 27660700418176 + 989200512 + 2384461952 + 110231680 + 1817036672 + 165937280 + 73408 + 2298880 + 74699776 + 351113707840 + 704643200 + 47569 + 99 + 162` | **`57033167801606`** |

Every search domain and deterministic selection objective in Table 2.2C is defined purely from public FIPS-180-4 SHA-256 primitives (`SHA256_IV_0..7`, `SHA256_K_0..42`, `B31_DK = 1<<31`, `s0/s1/S0/S1`) with zero target-constant or archival-panel inputs: `s0^{-1}` Cayley-Hamilton verification -> closed-form `b=31` `S_20` masks -> signed-subset sign-class / sign-class (`DW14, DW17`) -> unique minimum modular-weight `(DW16, DW15)` -> zero-ordinal minimax-`(NAF, max(hw(DW12), hw(dK-DW12)))` `F_17_joint`-feasible `(DW12, W17_BASE)` carry-compat against `D_f15` -> joint `(F_14, F_13)` density `DW13` -> `s0^{-1}` inversion + `|F_7|` peak density + min `hw(T_8)` `DW7` & `W7_WIT` -> full `2^15` `F_15` Gray basis -> `Br1`/`F_17_joint` witnesses & kernel descent -> `F_18` + `1..3`-bit `ds0`/`ds1` invariance `k6` & `25b-CG` masks -> `64 x 2^21` `2q-SG` density-maximizing gauge `(ring_ca, ring_ce)` & `W19_REF`, written into `g_pre` and consumed downstream by Phase 1 & Phase 2.

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58 `iterations + 1`)
Every counted `for`/`while` loop in `r43_r43p7_v6e.c` bills `iterations + 1` terminating exit tests (`int32_ucompare`/`int64_ucompare`) and `+ 1` exit `dc`: all 22 enforced `PRE_*` loops in `preprocess_select_path_and_witness(&g_pre)` (Table 2.2C), `P1_WIN_EPOCHS+1`, `P1_EP_SUPER+1`, `P1_EP_TRIPLES+1` in Phase 1, `R43_K_MACRO+1`, `R43_WIN_DRAWS+1`, `R43_MAX_CORES+1` in Phase 2, and `+ 1` on every bounded cold helper. Every runtime-indexed static `.bss` global array is mapped 1-to-1 verbatim in Table 3.3B (`LOOPREAD=0, LOCALARRAY=0, BANKSELECT=0, ROMREAD=0, BANKCOVER=0`).

### Table 3.1: Phase-1 Per-`10*2^82`-Outer Window Breakdown (`2^28` Epochs x `2^54` ChaCha20 Triples, `B_WIN_P1 = 3720631580161695432653626973922` g/win = `76,940.86` g/outer; Every Row Satisfies `Execs * (Stock_Ops + 3*dc + 3*wb + Bool) == Total`)
| Row ID | Max Execs / Win | Stock Ops (g)/exec | `dc`/exec | `wb` b/exec | Bool g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `D0_p1_ep_sup_ctrl` | `1` | `39595648218851974529` | `432345570670018604` | `4611686138686474240` | `0` | `54727743346921453061` |
| `D0a_p1_chacha20_512` | `14507109837064399956738049` | `63749` | `1` | `768` | `0` | `958281647397126003542288564744` |
| `D1_triple_loop` | `4835703278458516698824704` | `4564` | `29` | `4064` | `0` | `81447750319076796758304489472` |
| `D1_eval_outer` | `48357032784585166988247040` | `12968` | `0` | `1440` | `2049` | `935079942955523374051733012480` |
| `D2_v6_quad` | `1700914423398774625569603614` | `0` | `11` | `11` | `149` | `365696601030736544497464777010` |
| `D2_v6_pair16` | `1871505155972273069929529374` | `0` | `5` | `7` | `115` | `282597278551813233559358935474` |
| `D2_v6_pair17` | `2679522722225579013873598494` | `0` | `5` | `7` | `135` | `458198385500574011372385342474` |
| `D2_v6_ex1` | `3493365338624176984512528414` | `0` | `2` | `5` | `106` | `443657398005270477033091108578` |
| `D2_v6_inc_hi16` | `54868207206412084695793664` | `0` | `0` | `16` | `29` | `4224851954893730521576112128` |
| `D2_v6_inc_hi26` | `146807350909608131735584768` | `0` | `0` | `26` | `49` | `18644533565520232730419265536` |
| `D2_v6_inc_hi28` | `112689204471747644661694464` | `0` | `0` | `28` | `53` | `15438421012629427318652141568` |
| `D3a_eq16_lo11` | `3060164918975940379279360` | `5759` | `4` | `800` | `2199` | `31733910209780501733126963200` |
| `D3b_f15_full32` | `14764670655940379279360` | `50762` | `44` | `1760` | `0` | `829390609426794865638768640` |
| `D5a_f15_setup_dp` | `36028797018963968` | `2338098` | `256` | `2048` | `0` | `84487889297440694599680` |
| `D5b_eq14_dfs_iters` | `4611686018427387904` | `29038` | `12` | `256` | `0` | `137621934161910109831168` |
| `D5c_f14_roots` | `1125899906842624` | `239458` | `128` | `1024` | `0` | `273496849970769166336` |
| `D6_ext13_c96` | `2251799813685248` | `108650607125` | `4194368` | `8388608` | `0` | `244744419909901296697606144` |
| `D6b_rch_r12_r10` | `6756500026425344` | `7632183361725` | `17180000320` | `274882101504` | `0` | `57486799881253125834846240768` |
| `D7_stage3_r8_c64` | `1688849860263937` | `3011800413629` | `268435712` | `536872960` | `0` | `5090558844014733917736882365` |
| `D8_find_f8_verify` | `108086391056891968` | `41340242984` | `353024` | `2697216` | `0` | `4469306737855930647427369472` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (`K_f=1` on `dfs_v6_0..21`, `eq16_leaf_v6`, `eq16_leaf_full32`)
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_v6_0..21 (K_f=1 each)` | `1` | `128` | `0` | `15954070482775387836872917232` | `3` | `47862211448326163510618751696` |
| `inc_p1_q_hi` | `6` | `0` | `0` | `54868207206412084695793664` | `18` | `987627729715417524524285952` |
| `inc_p1_p16_hi` | `7` | `0` | `0` | `60371134063621711933210624` | `21` | `1267793815336055950597423104` |
| `inc_p1_p17_hi` | `9` | `0` | `0` | `86436216845986419802374144` | `27` | `2333777854841633334664101888` |
| `inc_p1_ex1_hi` | `10` | `0` | `0` | `112689204471747644661694464` | `30` | `3380676134152429339850833920` |
| `eq16_leaf_v6` | `1` | `64` | `0` | `3060164918975940379279360` | `3` | `9180494756927821137838080` |
| `eq16_leaf_full32` | `1` | `0` | `0` | `14764670655940379279360` | `3` | `44294011967821137838080` |
| `phase1_eval_outer` | `10` | `0` | `0` | `48357032784585166988247040` | `30` | `1450710983537555009647411200` |
| `phase1_run_epoch` | `1` | `0` | `0` | `268435456` | `3` | `805306368` |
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
| `chacha20_block_512` | `5` | `0` | `0` | `14507109837064399956738049` | `15` | `217606647555965999351070735` |

### Table 3.2B: Explicit Per-Region Gate-by-Gate Lowering of `p1_ctrl_wb_frame_direct`
| Lowered Event (`p1_ctrl_wb_frame_direct`) | Max Calls / Win | Per-Call `3*dc + 3*wb` or Interface (g) | Gates / Win |
|---|---:|---|---:|
| `D0_p1_ep_sup_ctrl` (phase1_run_window/epoch loop; `dc=432345570670018604`, `wb=4611686138686474240` b) | `1` | `3*432345570670018604 + 3*4611686138686474240 = 15132095128069478532` | `15132095128069478532` |
| `D0a_p1_chacha20_512` (chacha20_block_512; `dc=1`, `wb=768` b) | `14507109837064399956738049` | `3*1 + 3*768 = 2307` | `33467902394107570700194679043` |
| `D1_triple_loop` (phase1_run_epoch (triple); `dc=29`, `wb=4064` b) | `4835703278458516698824704` | `3*29 + 3*4064 = 12279` | `59377600556192126544868540416` |
| `D1_eval_outer` (phase1_eval_outer; `dc=0`, `wb=1440` b) | `48357032784585166988247040` | `3*0 + 3*1440 = 4320` | `208902381629407921389227212800` |
| `D2_v6_quad` (dfs_v6 (quad); `dc=11`, `wb=11` b) | `1700914423398774625569603614` | `3*11 + 3*11 = 66` | `112260351944319125287593838524` |
| `D2_v6_pair16` (dfs_v6 (pair16); `dc=5`, `wb=7` b) | `1871505155972273069929529374` | `3*5 + 3*7 = 36` | `67374185615001830517463057464` |
| `D2_v6_pair17` (dfs_v6 (pair17); `dc=5`, `wb=7` b) | `2679522722225579013873598494` | `3*5 + 3*7 = 36` | `96462818000120844499449545784` |
| `D2_v6_ex1` (dfs_v6 (ex1); `dc=2`, `wb=5` b) | `3493365338624176984512528414` | `3*2 + 3*5 = 21` | `73360672111107716674763096694` |
| `D2_v6_inc_hi16` (inc_p1_q_hi; `dc=0`, `wb=16` b) | `54868207206412084695793664` | `3*0 + 3*16 = 48` | `2633673945907780065398095872` |
| `D2_v6_inc_hi26` (inc_p1_p16/p17_hi; `dc=0`, `wb=26` b) | `146807350909608131735584768` | `3*0 + 3*26 = 78` | `11450973370949434275375611904` |
| `D2_v6_inc_hi28` (inc_p1_ex1_hi; `dc=0`, `wb=28` b) | `112689204471747644661694464` | `3*0 + 3*28 = 84` | `9465893175626802151582334976` |
| `D3a_eq16_lo11` (eq16_leaf_v6; `dc=4`, `wb=800` b) | `3060164918975940379279360` | `3*4 + 3*800 = 2412` | `7381117784569968194821816320` |
| `D3b_f15_full32` (eq16_leaf_full32; `dc=44`, `wb=1760` b) | `14764670655940379279360` | `3*44 + 3*1760 = 5412` | `79906397589949332659896320` |
| `D5a_f15_setup_dp` (phase1_close_f15_survivor+ext14_fb; `dc=256`, `wb=2048` b) | `36028797018963968` | `3*256 + 3*2048 = 6912` | `249031044995078946816` |
| `D5b_eq14_dfs_iters` (extract_lsbeq_fiber_eq14 (iter); `dc=12`, `wb=256` b) | `4611686018427387904` | `3*12 + 3*256 = 804` | `3707795558815619874816` |
| `D5c_f14_roots` (phase1_process_w14; `dc=128`, `wb=1024` b) | `1125899906842624` | `3*128 + 3*1024 = 3456` | `3891110078048108544` |
| `D6_ext13_c96` (extract_lsbeq_fiber_eq13+scan_r13; `dc=4194368`, `wb=8388608` b) | `2251799813685248` | `3*4194368 + 3*8388608 = 37748928` | `85003029037217841414144` |
| `D6b_rch_r12_r10` (find_rch_exact (r12/11/10); `dc=17180000320`, `wb=274882101504` b) | `6756500026425344` | `3*17180000320 + 3*274882101504 = 876186305472` | `5919952796075092530186682368` |
| `D7_stage3_r8_c64` (scan_ch_s0_all+s3_*; `dc=268435712`, `wb=536872960` b) | `1688849860263937` | `3*268435712 + 3*536872960 = 2415926016` | `4080136314529610024884992` |
| `D8_find_f8_verify` (find_f8_r43+verify+insert_core; `dc=353024`, `wb=2697216` b) | `108086391056891968` | `3*353024 + 3*2697216 = 9150720` | `989068300372122469416960` |
| `dfs_v6_0..21 (K_f=1 each)` callee interface (`K_f=1, W_a=128, W_r=0`, Table 3.2) | `15954070482775387836872917232` | `3` | `47862211448326163510618751696` |
| `inc_p1_q_hi` callee interface (`K_f=6, W_a=0, W_r=0`, Table 3.2) | `54868207206412084695793664` | `18` | `987627729715417524524285952` |
| `inc_p1_p16_hi` callee interface (`K_f=7, W_a=0, W_r=0`, Table 3.2) | `60371134063621711933210624` | `21` | `1267793815336055950597423104` |
| `inc_p1_p17_hi` callee interface (`K_f=9, W_a=0, W_r=0`, Table 3.2) | `86436216845986419802374144` | `27` | `2333777854841633334664101888` |
| `inc_p1_ex1_hi` callee interface (`K_f=10, W_a=0, W_r=0`, Table 3.2) | `112689204471747644661694464` | `30` | `3380676134152429339850833920` |
| `eq16_leaf_v6` callee interface (`K_f=1, W_a=64, W_r=0`, Table 3.2) | `3060164918975940379279360` | `3` | `9180494756927821137838080` |
| `eq16_leaf_full32` callee interface (`K_f=1, W_a=0, W_r=0`, Table 3.2) | `14764670655940379279360` | `3` | `44294011967821137838080` |
| `phase1_eval_outer` callee interface (`K_f=10, W_a=0, W_r=0`, Table 3.2) | `48357032784585166988247040` | `30` | `1450710983537555009647411200` |
| `phase1_run_epoch` callee interface (`K_f=1, W_a=0, W_r=0`, Table 3.2) | `268435456` | `3` | `805306368` |
| `bitwave_lsb_exists_full` callee interface (`K_f=2, W_a=416, W_r=32`, Table 3.2) | `37154696925806592` | `1446` | `53725691754716332032` |
| `extract_lsbeq_fiber_eq14` callee interface (`K_f=1, W_a=480, W_r=32`, Table 3.2) | `36028797018963968` | `99` | `3566850904877432832` |
| `phase1_process_w14` callee interface (`K_f=1, W_a=32, W_r=32`, Table 3.2) | `1125899906842624` | `99` | `111464090777419776` |
| `extract_lsbeq_fiber_eq13` callee interface (`K_f=1, W_a=512, W_r=32`, Table 3.2) | `2251799813685248` | `99` | `222928181554839552` |
| `find_rch_exact` callee interface (`K_f=3, W_a=288, W_r=96`, Table 3.2) | `6756500026425344` | `2601` | `17573656568732319744` |
| `s3_clear_dp` callee interface (`K_f=1, W_a=0, W_r=0`, Table 3.2) | `442721857769029500928` | `3` | `1328165573307088502784` |
| `s3_dp_fwd_step` callee interface (`K_f=1, W_a=160, W_r=0`, Table 3.2) | `4869940435459324510208` | `3` | `14609821306377973530624` |
| `s3_dp_bwd_step` callee interface (`K_f=1, W_a=160, W_r=0`, Table 3.2) | `4869940435459324510208` | `3` | `14609821306377973530624` |
| `s3_scan_one_lo18` callee interface (`K_f=1, W_a=64, W_r=0`, Table 3.2) | `442721857769029500928` | `3` | `1328165573307088502784` |
| `scan_ch_s0_all` callee interface (`K_f=1, W_a=320, W_r=32`, Table 3.2) | `1688849860263937` | `99` | `167196136166129763` |
| `gf2_pivot_col` callee interface (`K_f=1, W_a=96, W_r=32`, Table 3.2) | `1770887431076118003712` | `99` | `175317855676535682367488` |
| `find_f8_r43` callee interface (`K_f=1, W_a=32, W_r=96`, Table 3.2) | `108086391056891968` | `291` | `31453139797555562688` |
| `verify_phase1_core_r43` callee interface (`K_f=1, W_a=256, W_r=32`, Table 3.2) | `108086391056891968` | `99` | `10700552714632304832` |
| `phase1_insert_distinct_core` callee interface (`K_f=1, W_a=256, W_r=32`, Table 3.2) | `108086391056891968` | `99` | `10700552714632304832` |
| `phase1_scan_f8_roots` callee interface (`K_f=1, W_a=0, W_r=32`, Table 3.2) | `1688849860263937` | `99` | `167196136166129763` |
| `phase1_scan_r13_roots` callee interface (`K_f=1, W_a=0, W_r=32`, Table 3.2) | `2251799813685248` | `99` | `222928181554839552` |
| `phase1_close_f15_survivor` callee interface (`K_f=1, W_a=0, W_r=32`, Table 3.2) | `36028797018963968` | `99` | `3566850904877432832` |
| `phase1_run_window` callee interface (`K_f=1, W_a=0, W_r=32`, Table 3.2) | `1` | `99` | `99` |
| `chacha20_block_512` callee interface (`K_f=5, W_a=0, W_r=0`, Table 3.2) | `14507109837064399956738049` | `15` | `217606647555965999351070735` |
| **Total `p1_ctrl_wb_frame_direct`** | `33217851452439435321` win | `3*48736139223059292672872727519 + 3*180644723411764010704039450244 + 57509836728242560304384343624` | **`745652424632712470435120876913`** |

### Table 3.3: Phase-1 Stock Integer & Addressed-Memory Caps (Per `10*2^82`-Outer Window; Derived in Table 3.3C)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `sum(3.3C) = 5623843526398314369161498976` | `154` | `866071903065340412850870842304` |
| `p1_int32_and` | `sum(3.3C) = 1591316203591388240522184704` | `32` | `50922118514924423696709910528` |
| `p1_int32_equal` | `sum(3.3C) = 64017592087259446411166225` | `63` | `4033108301497345123903472175` |
| `p1_int32_not_equal` | `sum(3.3C) = 46581494463383187769786372` | `63` | `2934634151193140829496541436` |
| `p1_int32_or` | `sum(3.3C) = 497566937417211476897529856` | `32` | `15922141997350767260720955392` |
| `p1_int32_select` | `sum(3.3C) = 565599037396516455628800` | `96` | `54297507590065579740364800` |
| `p1_int32_subtract` | `sum(3.3C) = 2851050121254092775657440256` | `154` | `439061718673130287451245799424` |
| `p1_int32_ucompare` | `sum(3.3C) = 34580032591307113252356625` | `125` | `4322504073913389156544578125` |
| `p1_int32_xor` | `sum(3.3C) = 6815092809594269779246977344` | `32` | `218082969907016632935903275008` |
| `p1_int64_add` | `sum(3.3C) = 87057433886940096672825414` | `314` | `27336034240499190355267179996` |
| `p1_int64_and` | `sum(3.3C) = 29014248785396791236362242` | `64` | `1856911922265394639127183488` |
| `p1_int64_equal` | `sum(3.3C) = 43530781848486909975725061` | `127` | `5528409294757837566917082747` |
| `p1_int64_or` | `sum(3.3C) = 41685318150941311232` | `64` | `2667860361660243918848` |
| `p1_int64_select` | `sum(3.3C) = 29111267991322886144` | `192` | `5589363454333994139648` |
| `p1_int64_ucompare` (`+1` terminating exit tests included) | `sum(3.3C) = 33864707153665991574028356` | `253` | `8567770909877495868229174068` |
| `p1_mem_r1_ab7` | `sum(3.3C) = 340010386766614656712704` | `381` | `129543957358080184207540224` |
| `p1_mem_r32_ab5` | `sum(3.3C) = 3541774862152236007424` | `2976` | `10540321989765054358093824` |
| `p1_mem_r32_ab6` | `sum(3.3C) = 537160072140776663236672` | `6048` | `3248744116307417259255392256` |
| `p1_mem_r32_ab7` | `sum(3.3C) = 216172782113783808` | `12192` | `2635578559531252187136` |
| `p1_mem_r64_ab4` | `sum(3.3C) = 1297036692682703616` | `2880` | `3735465674926186414080` |
| `p1_mem_r64_ab6` | `sum(3.3C) = 9451871171148672663552` | `12096` | `114329833686214344538324992` |
| `p1_mem_r8_ab4` | `sum(3.3C) = 623352375738793537306624` | `360` | `224406855265965673430384640` |
| `p1_mem_r8_ab6` | `sum(3.3C) = 577018766311653538004992` | `1512` | `872452374663220149463547904` |
| `p1_mem_w1_ab7` | `sum(3.3C) = 226673591177743104475136` | `638` | `144617751171400100655136768` |
| `p1_mem_w32_ab4` | `sum(3.3C) = 3783023686991218880` | `1566` | `5924215093828248766080` |
| `p1_mem_w32_ab5` | `sum(3.3C) = 3541774862152236007424` | `3134` | `11099922417985107647266816` |
| `p1_mem_w32_ab6` | `sum(3.3C) = 522993080778558776098944` | `6270` | `3279166616481563526140378880` |
| `p1_mem_w32_ab7` | `sum(3.3C) = 216172782113783808` | `12542` | `2711239033271076519936` |
| `p1_mem_w64_ab4` | `sum(3.3C) = 108086391056891968` | `3102` | `335283985058478884736` |
| `p1_mem_w64_ab6` | `sum(3.3C) = 2526519390954848256` | `12414` | `31364211719313486249984` |
| `p1_mem_w8_ab4` | `sum(3.3C) = 28334198897217888059392` | `414` | `11730358343448205656588288` |
| `p1_mem_w8_ab6` | `sum(3.3C) = 587353554678949314822144` | `1662` | `976181607876413761234403328` |

### Table 3.3C: Class-95 Per-Region / Per-Function / Per-Bank AST Op Matrices (`sum_r Mult_r * Ops_r == Table 3.3`; `Mult_r` in Table 3.1; `+1` terminating exit tests included in `D0`/`D6b`)
| Region (`C Function`) | add | and | eq | neq | or | sel | sub | ucmp | xor | i64a | i64& | i64== | i64| | i64? | i64< |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `D0_p1_ep_sup_ctrl` (`phase1_run_window/epoch loop`) (`+1` terminating exit tests) | 36028797287399440 | . | 72057594574798865 | 36028797287399428 | . | . | . | 72057594574798865 | . | 2 | . | 2 | . | . | 72057594574798851 |
| `D0a_p1_chacha20_512` (`chacha20_block_512`) | 336 | . | . | . | . | . | . | . | 320 | 4 | 2 | 3 | . | . | . |
| `D1_triple_loop` (`phase1_run_epoch (triple)`) | 1 | . | 1 | 9 | . | . | . | 1 | . | 6 | . | . | . | . | 7 |
| `D1_eval_outer` (`phase1_eval_outer`) | 14 | 30 | . | . | 7 | . | 54 | . | 41 | . | . | . | . | . | . |
| `D3a_eq16_lo11` (`eq16_leaf_v6`) | 2 | 16 | . | 1 | 4 | . | 30 | . | 4 | . | . | . | . | . | . |
| `D3b_f15_full32` (`eq16_leaf_full32`) | 96 | 128 | 33 | . | 32 | 32 | 130 | . | 160 | 1 | . | . | . | . | 1 |
| `D5a_f15_setup_dp` (`phase1_close_f15_survivor+ext14_fb`) | 120 | 4632 | 4 | . | 2124 | 1248 | 48 | 102 | 2340 | . | 768 | 33 | 1088 | 768 | 1 |
| `D5b_eq14_dfs_iters` (`extract_lsbeq_fiber_eq14 (iter)`) | 22 | 45 | 16 | . | 12 | 6 | 14 | 7 | 16 | 2 | . | 1 | . | . | 4 |
| `D5c_f14_roots` (`phase1_process_w14`) | 48 | 1424 | 4 | 2 | 712 | 416 | 32 | 38 | 792 | 1 | 256 | . | 352 | 256 | . |
| `D6_ext13_c96` (`extract_lsbeq_fiber_eq13+scan_r13`) (`+1` terminating exit tests) | 75499072 | 171970432 | 58720640 | . | 50333056 | 25166656 | 50334720 | 25166336 | 41946112 | 384 | 512 | 4194337 | 736 | 512 | 386 |
| `D6b_rch_r12_r10` (`find_rch_exact (r12/11/10)`) (`+1` terminating exit tests) | 8590000128 | 12884901890 | 8589934592 | . | 21474836480 | . | 21474836480 | 4295098369 | 25769803776 | . | . | . | . | . | . |
| `D7_stage3_r8_c64` (`scan_ch_s0_all+s3_*`) | 1023414272 | 1157629952 | 226492928 | . | 553680896 | . | 452985856 | 352322048 | 637538304 | 64 | . | . | . | . | 65 |
| `D8_find_f8_verify` (`find_f8_r43+verify+insert_core`) | 1349632 | 3267584 | 1313280 | . | 1954816 | 336640 | 673792 | 673280 | 2695168 | . | . | 16 | 4 | . | . |

| Memory Region (`C Function`; banks mapped 1-to-1 in Table 3.3B) | r1_7 | r32_5 | r32_6 | r32_7 | r64_4 | r64_6 | r8_4 | r8_6 | w1_7 | w32_4 | w32_5 | w32_6 | w32_7 | w64_4 | w64_6 | w8_4 | w8_6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `D5a_f15_setup_dp` (`phase1_close_f15_survivor+ext14_fb`) | . | . | . | . | . | 66 | . | . | . | . | . | . | . | . | 66 | . | . |
| `D5b_eq14_dfs_iters` (`extract_lsbeq_fiber_eq14 (iter)`) | . | . | . | . | . | 1 | . | 1 | . | . | . | . | . | . | . | . | 2 |
| `D6_ext13_c96` (`extract_lsbeq_fiber_eq13+scan_r13`) (`+1` terminating exit tests) | . | . | . | 96 | . | 4194370 | . | 4194304 | . | . | . | . | 96 | . | 66 | . | 8388608 |
| `D7_stage3_r8_c64` (`scan_ch_s0_all+s3_*`) | 201326592 | . | 142868544 | . | . | . | 369098752 | 201850880 | 134217728 | . | . | 134480000 | . | . | . | 16777216 | 202375168 |
| `D8_find_f8_verify` (`find_f8_r43+verify+insert_core`) | . | 32768 | 2737408 | . | 12 | . | . | 2097152 | . | 35 | 32768 | 2737408 | . | 1 | . | . | 2097152 |

### Table 3.3B: Complete 1-to-1 Addressed-Memory Bank-to-Row Mapping (Class 73)
| Verbatim Global Bank(s) in `r43_r43p7_v6e.c` | Geometry (`w`, `ab`) | Billed Ledger Row(s) | Enclosing Function(s) |
|---|---|---|---|
| `g_c_S8_0..7`, `g_c_WL_8..15`, `g_c_W16`, `g_c_W17`, `g_c_WR_8..11`, `g_c_C7`, `g_c_C7B`, `g_c_A0`, `g_c_A1MS0`, `g_c_W16B`, `g_c_L18_0..7` (verbatim: `g_c_S8_0`, `g_c_S8_1`, `g_c_S8_2`, `g_c_S8_3`, `g_c_S8_4`, `g_c_S8_5`, `g_c_S8_6`, `g_c_S8_7`, `g_c_WL_8`, `g_c_WL_9`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_c_W16`, `g_c_W17`, `g_c_WR_8`, `g_c_WR_9`, `g_c_WR_10`, `g_c_WR_11`, `g_c_C7`, `g_c_C7B`, `g_c_A0`, `g_c_A1MS0`, `g_c_W16B`, `g_c_L18_0`, `g_c_L18_1`, `g_c_L18_2`, `g_c_L18_3`, `g_c_L18_4`, `g_c_L18_5`, `g_c_L18_6`, `g_c_L18_7`) | `w = 32, ab = 4` | `p1_mem_w32_ab4`, `p2_mem_r32_ab4` | `phase1_insert_distinct_core`, `check_f7_hits_r43`, `confirm_candidate_r43` |
| `g_c_KEY` (`[16]`) | `w = 64, ab = 4` | `p1_mem_r64_ab4`, `p1_mem_w64_ab4` | `phase1_insert_distinct_core` |
| `g_r13_buf` (`[128]`) | `w = 32, ab = 7` | `p1_mem_r32_ab7`, `p1_mem_w32_ab7` | `extract_lsbeq_fiber_eq13`, `phase1_scan_r13_roots` |
| `g_ext_reach`, `g_ext_valid`, `g_ext13_reach`, `g_ext13_valid` (`4 x [64]`) | `w = 64, ab = 6` | `p1_mem_r64_ab6`, `p1_mem_w64_ab6` | `extract_lsbeq_fiber_eq14`, `extract_lsbeq_fiber_eq13` |
| `g_ext_stk_su`, `g_ext13_stk_su`, `g_s3_stk_st`, `g_s3_stk_u`, `g_gf2_b` (`5 x [64]`) | `w = 8, ab = 6` | `p1_mem_r8_ab6`, `p1_mem_w8_ab6` | `extract_lsbeq_fiber_*`, `s3_scan_one_lo18`, `find_f8_r43` |
| `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b` (`5 x [16]`) | `w = 8, ab = 4` | `p1_mem_r8_ab4`, `p1_mem_w8_ab4` | `scan_ch_s0_all`, `s3_scan_one_lo18` |
| `g_s3_dp`, `g_s3_valid` (`2 x [128]`) | `w = 1, ab = 7` | `p1_mem_r1_ab7`, `p1_mem_w1_ab7` | `s3_clear_dp`, `s3_dp_fwd_step`, `s3_dp_bwd_step`, `s3_scan_one_lo18` |
| `g_s3_stk_acc`, `g_s3_w9`, `g_f8_sk0`, `g_f8_sk1`, `g_f8_sk2`, `g_f8_sk3`, `g_f8_sk4`, `g_f8_sk5`, `g_f8_sk6`, `g_f8_sk7`, `g_f8_sv0`, `g_f8_sv1`, `g_f8_sv2`, `g_f8_sv3`, `g_f8_sv4`, `g_f8_sv5`, `g_f8_sv6`, `g_f8_sv7`, `g_gf2_a` (`19 x [64]`) | `w = 32, ab = 6` | `p1_mem_r32_ab6`, `p1_mem_w32_ab6` | `s3_scan_one_lo18`, `phase1_scan_f8_roots`, `find_f8_r43`, `gf2_pivot_col` |
| `g_gf2_pcol` (`[32]`) | `w = 32, ab = 5` | `p1_mem_r32_ab5`, `p1_mem_w32_ab5` | `find_f8_r43`, `gf2_pivot_col` |
| `g_r43_out_m0`, `g_r43_out_m1` (`2 x [128]`) | `w = 8` (packed into 32 fixed big-endian 32-bit words, 4 byte elements per aligned 32-bit word, literal indices `0..127`, `0` variable lane-select / `0` read-modify-write) | `p2_recovery_out_stores_direct` (Table 3.4B) | `confirm_candidate_r43` |

### Table 3.4: Phase-2 Per-`2^34`-Draw Window Breakdown (`M_max = 12`, `B_WIN_P2_TOT = 826251284397244` g/win = `48,094.15` g/draw; `compress43_reg` Internals Strictly Disjoint in `target_compressions`; Every Row Satisfies `Execs * (Stock_Ops + 3*dc + 3*wb + Bool) == Total`)
Every internal integer op, `dc`, and `wb` inside `compress43_reg` is **excluded** from `p2_*` and charged **exclusively** in `target_compressions` (`1572866 * R43_G_WIN` at `N_43 = 74831`); Table 3.5 bills only the external caller-side call/return argument-mux interface (`3,846` g/call), preserving a 100% strictly disjoint charged-work partition.
| Row ID | Max Execs / Win | Stock Ops (g)/exec | `dc`/exec | `wb` b/exec | Bool g/exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `A1_macro_ctrl` | `1` | `73139689` | `524296` | `8388864` | `0` | `99879169` |
| `A2a_p2_chacha20_512` | `262144` | `63749` | `1` | `768` | `0` | `17316184064` |
| `A2_s15_hoist_preload` | `262144` | `29989` | `1` | `3840` | `0` | `10882121728` |
| `A3_sweep_r16_42` | `17179869184` | `43229` | `3` | `64` | `4567` | `824582181224448` |
| `A4a_check_f7_hits_wc` | `75000000` | `15454` | `41` | `1153` | `0` | `1427700000000` |
| `A4b_confirm_w16_sg_wc` | `850000` | `75250` | `12` | `3200` | `0` | `72153100000` |
| `A4c_confirm_diff_ctrl` (`+1` terminating exit tests included) | `786433` | `5625` | `1` | `64` | `0` | `4577040060` |
| `A4d_recovery_out_stores` (`g_r43_out_m0`/`g_r43_out_m1`, `g_r43_found`; `+1` terminating exit tests included) | `786433` | `0` | `itemized (229 g)` | `2,080` (`256 B + 4 B`) | `0` | `5087435077` (billed exclusively in `p2_recovery_out_stores_direct`) |
*(Row `A4c_confirm_diff_ctrl` breakdown: `786,433 * (5,625 stock ops [in p2_int32_*] + 195 g/call [= 3*1 + 3*64 -> 153,354,435 g/win in p2_ctrl_wb_frame_direct, +1 terminating exit tests included]) = 4,577,040,060 g/win`; the `65` conditional output stores are billed separately in `A4d_recovery_out_stores` / `p2_recovery_out_stores_direct` = `5,087,435,077 g/win`.)*

### Table 3.4A: Explicit Per-Region Gate-by-Gate Lowering of `p2_ctrl_wb_frame_direct` (Strictly Excludes `compress43_reg` & `p2_recovery_out_stores_direct`)
| Lowered Event (`p2_ctrl_wb_frame_direct`) | Max Calls / Win | Per-Call `3*dc + 3*wb` or Interface (g) | Gates / Win |
|---|---:|---|---:|
| `A1_macro_ctrl` (`dc=524296`, `wb=8388864` b) | `1` | `3*524296 + 3*8388864 = 26739480` | `26739480` |
| `A2a_p2_chacha20_512` (`dc=1`, `wb=768` b) | `262144` | `3*1 + 3*768 = 2307` | `604766208` |
| `A2_s15_hoist_preload` (`dc=1`, `wb=3840` b) | `262144` | `3*1 + 3*3840 = 11523` | `3020685312` |
| `A3_sweep_r16_42` (`dc=3`, `wb=64` b) | `17179869184` | `3*3 + 3*64 = 201` | `3453153705984` |
| `A4a_check_f7_hits_wc` (`dc=41`, `wb=1153` b) | `75000000` | `3*41 + 3*1153 = 3582` | `268650000000` |
| `A4b_confirm_w16_sg_wc` (`dc=12`, `wb=3200` b) | `850000` | `3*12 + 3*3200 = 9636` | `8190600000` |
| `A4c_confirm_diff_ctrl` (`+1` terminating exit tests included) (`dc=1`, `wb=64` b) | `786433` | `3*1 + 3*64 = 195` | `153354435` |
| `compress43_reg` callee interface (`K_f=2, W_a=768, W_r=256`, Table 3.5) | `1572866` | `3846` | `6049242636` |
| `confirm_candidate_r43` callee interface (`K_f=1, W_a=800, W_r=32`, Table 3.5) | `850000` | `99` | `84150000` |
| `check_f7_hits_r43` callee interface (`K_f=1, W_a=832, W_r=32`, Table 3.5) | `75000000` | `99` | `7425000000` |
| `run_window_r43` callee interface (`K_f=1, W_a=32, W_r=32`, Table 3.5) | `262144` | `99` | `25952256` |
| `chacha20_block_512` callee interface (`K_f=5, W_a=0, W_r=0`, Table 3.5) | `262144` | `15` | `3932160` |
| **Total `p2_ctrl_wb_frame_direct`** | `103802590480032862413871994590461952` win | `3*54626642569 + 3*1189973307904 + 13588277052` | **`3747388128471`** |

### Table 3.4B: Explicit Per-Site Lowering of `p2_recovery_out_stores_direct` (`confirm_candidate_r43` Conditional Materialization of `g_r43_out_m0[0..127]`, `g_r43_out_m1[0..127]`, `g_r43_found`)
| Conditional Store / Control Site (`confirm_candidate_r43`) | Width (b) | Fixed-Address Basis (`collision-gates-v3`) | Gates / Call | Calls / Win | Gates / Win |
|---|---:|---|---:|---:|---:|
| Condition guard `if (diff!=0u) return 0u` (`32`-bit zero-test + branch enable) | `32` | `31`-gate OR-reduction tree (`diff!=0u`) + `3`-gate branch-control decode | `34` | `786433` | `26738722` |
| Per-site conditional write-enable control across `65` fixed destinations | `65` sites | `65 * 3 = 195` conditional store-enable control gates (`3 g/site`) | `195` | `786433` | `153354435` |
| `16` sites `store_u32_be(&g_r43_out_m0[4*i], b0.w[i])`, `i=0..15` (offsets `0..60`, `64` B; write-enable `1,536` g) | `512` | `16` fixed-dest sites x (`32` b x `3` gates per bit = `96` g/site; const shifts `0` g) | `1536` | `786433` | `1207961088` |
| `16` sites `store_u32_be(&g_r43_out_m1[4*i], b0.w[i])`, `i=0..15` (offsets `0..60`, `64` B; write-enable `1,536` g) | `512` | `16` fixed-dest sites x (`32` b x `3` gates per bit = `96` g/site; const shifts `0` g) | `1536` | `786433` | `1207961088` |
| `16` sites `store_u32_be(&g_r43_out_m0[64+4*i], ml.w[i])`, `i=0..15` (offsets `64..124`, `64` B; write-enable `1,536` g) | `512` | `16` fixed-dest sites x (`32` b x `3` gates per bit = `96` g/site; const shifts `0` g) | `1536` | `786433` | `1207961088` |
| `16` sites `store_u32_be(&g_r43_out_m1[64+4*i], mr.w[i])`, `i=0..15` (offsets `64..124`, `64` B; write-enable `1,536` g) | `512` | `16` fixed-dest sites x (`32` b x `3` gates per bit = `96` g/site; const shifts `0` g) | `1536` | `786433` | `1207961088` |
| `1` site `g_r43_found = 1u` (collision-found flag; write-enable `96` g) | `32` | `1` fixed-dest site x (`32` b x `3` gates per bit = `96` g/site) | `96` | `786433` | `75497568` |
| **Total `p2_recovery_out_stores_direct`** | **`2080` b (`256 B + 4 B`)** | `34 + 195 + 1536 + 1536 + 1536 + 1536 + 96 = 6469 g/call` x `786433` = `5087435077` g/win | **`6469`** | **`786433`** | **`5087435077`** |

### Table 3.5: Phase-2 `LOCAL_NOINLINE` Call-Frame Accounting (External Caller-Side Interface Only)
| Function | `K_f` | `W_a` | `W_r` | Max Calls / Win | g/Call | Total Frame Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| `compress43_reg` | `2` | `768` | `256` | `1572866` | `3846` | `6049242636` |
| `confirm_candidate_r43` | `1` | `800` | `32` | `850000` | `99` | `84150000` |
| `check_f7_hits_r43` | `1` | `832` | `32` | `75000000` | `99` | `7425000000` |
| `run_window_r43` | `1` | `32` | `32` | `262144` | `99` | `25952256` |
| `chacha20_block_512` | `5` | `0` | `0` | `262144` | `15` | `3932160` |
- **Complete `LOCAL_NOINLINE` Call-Frame Enumeration:** Every `LOCAL_NOINLINE` callee in `r43_r43p7_v6e.c` is billed in Tables 2.2, 2.2C, 3.2, 3.5, `preprocessing_path_witness_generation`, `top_chacha_rekey_direct`, and `top_level_dispatcher`: `dfs_v6_0`, `dfs_v6_1`, `dfs_v6_2`, `dfs_v6_3`, `dfs_v6_4`, `dfs_v6_5`, `dfs_v6_6`, `dfs_v6_7`, `dfs_v6_8`, `dfs_v6_9`, `dfs_v6_10`, `dfs_v6_11`, `dfs_v6_12`, `dfs_v6_13`, `dfs_v6_14`, `dfs_v6_15`, `dfs_v6_16`, `dfs_v6_17`, `dfs_v6_18`, `dfs_v6_19`, `dfs_v6_20`, `dfs_v6_21`, `inc_p1_q_hi`, `inc_p1_p16_hi`, `inc_p1_p17_hi`, `inc_p1_ex1_hi`, `eq16_leaf_v6`, `eq16_leaf_full32`, `phase1_eval_outer`, `phase1_run_epoch`, `bitwave_lsb_exists_full`, `extract_lsbeq_fiber_eq13`, `extract_lsbeq_fiber_eq14`, `phase1_process_w14`, `find_rch_exact`, `s3_clear_dp`, `s3_dp_fwd_step`, `s3_dp_bwd_step`, `s3_scan_one_lo18`, `scan_ch_s0_all`, `gf2_pivot_col`, `find_f8_r43`, `verify_phase1_core_r43`, `phase1_insert_distinct_core`, `phase1_scan_f8_roots`, `phase1_scan_r13_roots`, `phase1_close_f15_survivor`, `phase1_run_window`, `phase1_collect_routeB_cores`, `chacha20_rekey`, `chacha20_init_coins`, `chacha20_block_512`, `compress43_reg`, `confirm_candidate_r43`, `check_f7_hits_r43`, `run_window_r43`, `phase2_online_r43`, `preprocess_select_path_and_witness`.

### Table 3.6: Phase-2 Stock Integer & Addressed-Memory Caps (Per `2^34`-Draw Window; Derived in Table 3.6B)
| Ledger Category | Per-Window Count | Unit Cap (g) | Per-Window Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `sum(3.6B) = 3644762709137` | `154` | `561293457207098` |
| `p2_int32_and` | `sum(3.6B) = 1375897874080` | `32` | `44028731970560` |
| `p2_int32_equal` | `sum(3.6B) = 75000000` | `63` | `4725000000` |
| `p2_int32_not_equal` | `sum(3.6B) = 910136433` | `63` | `57338595279` |
| `p2_int32_or` | `sum(3.6B) = 197893639` | `32` | `6332596448` |
| `p2_int32_subtract` | `sum(3.6B) = 206653480208` | `154` | `31824635952032` |
| `p2_int32_ucompare` | `sum(3.6B) = 19206243473` | `125` | `2400780434125` |
| `p2_int32_xor` | `sum(3.6B) = 3248194959176` | `32` | `103942238693632` |
| `p2_int64_add` | `sum(3.6B) = 1048578` | `314` | `329253492` |
| `p2_int64_and` | `sum(3.6B) = 524288` | `64` | `33554432` |
| `p2_int64_equal` | `sum(3.6B) = 786434` | `127` | `99877118` |
| `p2_int64_ucompare` (`+1` terminating exit tests included) | `sum(3.6B) = 2` | `253` | `506` |
| `p2_mem_r32_ab4` | `sum(3.6B) = 251350000` | `1440` | `361944000000` |
| `target_compressions` (`compress43_reg`) | `1572866` per win (`1572866 * 103802590480032862413871994590461952`) | `74831` | `117699135646` |

### Table 3.6B: Class-95 Per-Region / Per-Function / Per-Bank AST Op Matrix (`sum_r Mult_r * Ops_r == Table 3.6`; `Mult_r` in Table 3.4; `r32_4` = Table 3.3B `ab=4` core banks; `+1` terminating exit tests included)
| Region (`C Function`) | add | and | eq | neq | or | sub | ucmp | xor | i64a | i64& | i64== | i64< | r32_4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `A1_macro_ctrl` (`phase2_online_r43/macro loop`) (`+1` terminating exit tests) | 262144 | . | . | . | . | . | 262145 | . | 2 | . | 2 | 2 | . |
| `A2a_p2_chacha20_512` (`chacha20_block_512`) | 336 | . | . | . | . | . | . | 320 | 4 | 2 | 3 | . | . |
| `A2_s15_hoist_preload` (`run_window_r43 (S15 preload)`) | 148 | 65 | . | . | 32 | . | 1 | 124 | . | . | . | . | . |
| `A3_sweep_r16_42` (`run_window_r43 (draw loop)`) | 212 | 80 | . | . | . | 12 | 1 | 189 | . | . | . | . | . |
| `A4a_check_f7_hits_wc` (`check_f7_hits_r43`) | 32 | 19 | 1 | 12 | 2 | 6 | 27 | 13 | . | . | . | . | 3 |
| `A4b_confirm_w16_sg_wc` (`confirm_candidate_r43 (SG)`) | 91 | 78 | . | 11 | 40 | 53 | 1 | 120 | . | . | . | . | 31 |
| `A4c_confirm_diff_ctrl` (`confirm_candidate_r43 (diff+pack)`) (`+1` terminating exit tests) | 33 | . | . | 1 | 7 | . | . | 8 | . | . | . | . | . |

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & 100%-Whole-Unit `B_det` Cap Enumeration
- **Compiled ELF (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, `x86_64`, `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Werror`):** `.text = 166216` B, `.bss = 93484` B (`18,432` B `ab = 4` `M_max = 12` SoA bank + `4,096` B `ab = 7` `g_r13_buf`), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak stack `7280` B, registers `512` B -> **total `267524` B `<= 1,048,576` B (`781052` B spare)** (this envelope counts the live scalar register working state in the bytes). `nm -u`: **EMPTY**.

Complete `.bss` symbol map (`0 B` unitemized; ALL variable-addressed global arrays are mapped 1-to-1 in Table 3.3B, and BOTH fixed-address conditional-update recovery output arrays `g_r43_out_m0` (`128 B`) and `g_r43_out_m1` (`128 B`) are live in `.bss` and itemized per store site in `p2_recovery_out_stores_direct` [Table 3.4B]):
| `.bss` Symbol Group (`nm -S --size-sort`) | Size |
|---|---:|
| `g_r43_out_m0` (fixed-address conditional recovery output array, `128 B = 1,024 b`, packed into 32 fixed big-endian 32-bit word registers, 4 byte elements per aligned 32-bit word, `0` variable lane-select / `0` read-modify-write; itemized in Table 3.4B `p2_recovery_out_stores_direct`) | `128` B |
| `g_r43_out_m1` (fixed-address conditional recovery output array, `128 B = 1,024 b`, packed into 32 fixed big-endian 32-bit word registers, 4 byte elements per aligned 32-bit word, `0` variable lane-select / `0` read-modify-write; itemized in Table 3.4B `p2_recovery_out_stores_direct`) | `128` B |
| Variable-addressed global arrays (`73` banks >= 512 B, mapped in Table 3.3B: `g_c_A0`, `g_c_A1MS0`, `g_c_C7`, `g_c_C7B`, `g_c_KEY`, `g_c_L18_0`, `g_c_L18_1`, `g_c_L18_2`, `g_c_L18_3`, `g_c_L18_4`, `g_c_L18_5`, `g_c_L18_6`, `g_c_L18_7`, `g_c_S8_0`, `g_c_S8_1`, `g_c_S8_2`, `g_c_S8_3`, `g_c_S8_4`, `g_c_S8_5`, `g_c_S8_6`, `g_c_S8_7`, `g_c_W16`, `g_c_W16B`, `g_c_W17`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_c_WL_8`, `g_c_WL_9`, `g_c_WR_10`, `g_c_WR_11`, `g_c_WR_8`, `g_c_WR_9`, `g_s3_chd`, `g_s3_dw_hi`, `g_s3_k_lo`, `g_s3_s0L_b`, `g_s3_s0R_b`, `g_gf2_pcol`, `g_ext13_reach`, `g_ext13_stk_su`, `g_ext13_valid`, `g_ext_reach`, `g_ext_stk_su`, `g_ext_valid`, `g_f8_sk0`, `g_f8_sk1`, `g_f8_sk2`, `g_f8_sk3`, `g_f8_sk4`, `g_f8_sk5`, `g_f8_sk6`, `g_f8_sk7`, `g_f8_sv0`, `g_f8_sv1`, `g_f8_sv2`, `g_f8_sv3`, `g_f8_sv4`, `g_f8_sv5`, `g_f8_sv6`, `g_f8_sv7`, `g_gf2_a`, `g_gf2_b`, `g_s3_stk_acc`, `g_s3_stk_st`, `g_s3_stk_u`, `g_s3_w9`, `g_r13_buf`, `g_s3_dp`, `g_s3_valid`) | `91,648` B |
| Scalar / small `.bss` symbols (`174` symbols: `g_f15_AL9`, `g_f15_AR9`, `g_f15_EL12_b`, `g_f15_EL13`, `g_f15_ER12_b`, `g_f15_ER13`, `g_f15_T1_12_L`, `g_f15_T1_12_R`, `g_f15_ca1`, `g_f15_ca2`, `g_f15_ce1`, `g_f15_ce2`, `g_f15_cel_b`, `g_f15_cel_e`, `g_f15_cer_b`, `g_f15_cer_e`, `g_f15_cw16`, `g_f15_cw17`, `g_f15_mal_b`, `g_f15_mal_x`, `g_f15_mar_b`, `g_f15_mar_x`, `g_f15_rhs15`, `g_in_A18`, `g_in_AL16`, `g_in_ER16`, `g_in_db`, `g_in_gb`, `g_in_hb`, `g_macro_f7_open`, `g_macro_n_f7`, `g_macro_n_g1`, `g_macro_n_w16`, `g_ncores`, `g_p1_AL11`, `g_p1_AR11`, `g_p1_CE11_Lb`, `g_p1_CE11_Rb`, `g_p1_L18_0`, `g_p1_L18_1`, `g_p1_L18_2`, `g_p1_L18_3`, `g_p1_L18_4`, `g_p1_L18_5`, `g_p1_L18_6`, `g_p1_L18_7`, `g_p1_T1_11_Lb`, `g_p1_T1_11_Rb`, `g_p1_T1_14_L`, `g_p1_T1_14_R`, `g_p1_T1_15_L`, `g_p1_T1_15_R`, `g_p1_bat_eq16`, `g_p1_bat_f15_lo11`, `g_p1_cc_0`, `g_p1_cc_1`, `g_p1_cc_10`, `g_p1_cc_11`, `g_p1_cc_12`, `g_p1_cc_13`, `g_p1_cc_14`, `g_p1_cc_15`, `g_p1_cc_16`, `g_p1_cc_17`, `g_p1_cc_18`, `g_p1_cc_19`, `g_p1_cc_2`, `g_p1_cc_20`, `g_p1_cc_21`, `g_p1_cc_22`, `g_p1_cc_23`, `g_p1_cc_24`, `g_p1_cc_25`, `g_p1_cc_26`, `g_p1_cc_27`, `g_p1_cc_28`, `g_p1_cc_29`, `g_p1_cc_3`, `g_p1_cc_30`, `g_p1_cc_31`, `g_p1_cc_32`, `g_p1_cc_33`, `g_p1_cc_34`, `g_p1_cc_35`, `g_p1_cc_36`, `g_p1_cc_37`, `g_p1_cc_38`, `g_p1_cc_39`, `g_p1_cc_4`, `g_p1_cc_40`, `g_p1_cc_41`, `g_p1_cc_42`, `g_p1_cc_43`, `g_p1_cc_44`, `g_p1_cc_45`, `g_p1_cc_46`, `g_p1_cc_5`, `g_p1_cc_6`, `g_p1_cc_7`, `g_p1_cc_8`, `g_p1_cc_9`, `g_p1_ex1_hi`, `g_p1_ex1_lo`, `g_p1_p16_hi`, `g_p1_p16_lo`, `g_p1_p17_hi`, `g_p1_p17_lo`, `g_p1_q_hi`, `g_p1_q_lo`, `g_r43_found`, `g_rng_out_0`, `g_rng_out_1`, `g_rng_out_10`, `g_rng_out_11`, `g_rng_out_12`, `g_rng_out_13`, `g_rng_out_14`, `g_rng_out_15`, `g_rng_out_2`, `g_rng_out_3`, `g_rng_out_4`, `g_rng_out_5`, `g_rng_out_6`, `g_rng_out_7`, `g_rng_out_8`, `g_rng_out_9`, `g_rng_root_0`, `g_rng_root_1`, `g_rng_root_2`, `g_rng_root_3`, `g_rng_root_4`, `g_rng_root_5`, `g_rng_root_6`, `g_rng_root_7`, `g_rng_sub_0`, `g_rng_sub_1`, `g_rng_sub_2`, `g_rng_sub_3`, `g_rng_sub_4`, `g_rng_sub_5`, `g_rng_sub_6`, `g_rng_sub_7`, `g_s3_CEL`, `g_s3_CER`, `g_s3_K_tgt`, `g_s3_cL`, `g_s3_cR`, `g_s3_dW`, `g_s3_mL`, `g_s3_mR`, `g_s3_n_found`, `g_s3_out_cap`, `g_s3_tot_it`, `g_s3_tot_lv`, `g_win_emitted`, `g_p1_n_f15`, `g_rng_ctr_0`, `g_rng_ctr_1`, `g_rng_ctr_2`, `g_rng_ctr_3`, `g_win_eq14_iters`, `g_win_n_eq13`, `g_win_n_f14_roots`, `g_win_n_f8`, `g_win_n_r10`, `g_win_n_r11`, `g_win_n_r12`, `g_win_n_s3`, `g_f8_ctx`, `g_p1_o`, `g_eq14_ctx`, `g_r13_ctx`, `g_surv_f15`, `g_pre`) | `1,416` B |
| ELF 32-byte section-alignment padding | `164` B |
| **Total `.bss` (`0 B` unitemized)** | **`93,484` B** |

### Table 4.1: Exact Uncapped Inner-Loop Geometry `B_det_10out` & Per-Epoch `C_rem = W_ep - B_det` Across `2^28` Epochs (`2^54` 10-Outer Triples/Epoch; `268.4M`-Outer Archival Census Corroboration, `f7_exact_2p32_bad = 0`)
Every Phase-1 outer runs the completely uncapped 22-stage `BitSlice-Unified v6` DFS (`dfs_v6_0..21`, `dim = 28`: `M_out = (139,557; 106,496,016; 161,520,768; 495,976,576; 2^28; 2^28)`). Over one `10`-outer ChaCha20 triple, the 5-bit LFSR (period `31`) fires `inc_p1_*_hi()` at most `B_det = ceil(10 * M_out / 31)` times (`bool_inc16: 65,536 > 45,019`; `bool_inc26: 67,108,864 > 34,353,554 & 52,103,474`; `bool_inc28: 268,435,456 > 159,992,445`; `u32: 2^32 > 10 * 2^28 = 2,684,354,560`), so per-triple truncation and wrap are mathematically impossible (`0.0000e+00`). Inside hitting epoch `e*`, reserving full `B_det` (`C_rem = W_ep - B_det`, billing full `W_eff_ep = W_ep + B_det`) and applying exact bounded-summand Chernoff MGF across the `2^54 - 1` non-hitting generated triples (modeled as independent under `H1`/`H4`) under `+0.2%` `H8` upper mean gives MGF exponents `> 220` (`< 1e-40`) on all 6 epoch caps:
| Counter | Macro | `M_out` | `B_det_10out` | Counter Cap | Th / Obs (1024 out) | `W_ep` | `C_rem` | `W_eff_win` | 10-Triple / 1-Out MGF |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| `quad_hi` | `P1_EP_CAP_Q_HI` | `139,557` | `45,019` | `inc16` (`65.5k`) | `1156.129`/`1155.560` | `204,400,000,000,000,000` | `204,399,999,999,954,981` | `54,868,207,206,412,084,695,793,664` | `19918230.7` / `199185018.7` |
| `pair16_hi` | `P1_EP_CAP_P16_HI` | `106,496,016` | `34,353,554` | `inc26` (`67.1M`) | `1271.742`/`1271.089` | `224,900,000,000,000,000` | `224,899,999,965,646,446` | `60,371,134,063,621,711,933,210,624` | `34121.3` / `341212.6` |
| `pair17_hi` | `P1_EP_CAP_P17_HI` | `161,520,768` | `52,103,474` | `inc26` (`67.1M`) | `1820.903`/`1820.293` | `322,000,000,000,000,000` | `321,999,999,947,896,526` | `86,436,216,845,986,419,802,374,144` | `31233.2` / `312332.1` |
| `ex1_hi` | `P1_EP_CAP_EX1_HI` | `495,976,576` | `159,992,444` | `inc28` (`268.4M`) | `2374.194`/`2373.464` | `419,800,000,000,000,000` | `419,799,999,840,007,556` | `112,689,204,471,747,644,661,694,464` | `12454.3` / `124542.8` |
| `eq16` | `P1_EP_CAP_EQ16` | `268,435,456` | `2,684,354,560` | `u32` (`4.29G`) | `64.000`/`64.005` | `11,400,000,000,000,000` | `11,399,997,315,645,440` | `3,060,164,918,975,940,379,279,360` | `231.0` / `2309.6` |
| `f15_lo11` | `P1_EP_CAP_F15_LO11` | `268,435,456` | `2,684,354,560` | `u32` (`4.29G`) | `0.250`/`0.250` | `55,000,000,000,000` | `54,997,315,645,440` | `14,764,670,655,940,379,279,360` | `467.6` / `4676.2` |

### Table 4.2: Complete 100%-Whole-Unit Deterministic `B_det`-Reserved Cap-Loss Budget (Zero Conditioning Transfer, Zero Empirical Trip Transfer, Zero Dependent Factorial Tails)
Every Phase-1 window runs `WIN_P1_OUT = 10 * 2^82` disjoint-bit generated ChaCha20 outers (modeled as independent under `H1`/`H4`; unit = `1` outer for downstream caps; `1` 10-outer triple in hitting epoch `e*` for Stage-0 caps), and every Phase-2 macro-window runs `262,144` generated sub-windows modeled as independent under `H1` (`B_det_sub = 65,536 * 12 = 786,432`). Fixing hitting unit `u*`, reserving its full uncapped worst-case `B_det(u*)` (`B_det_1outer`: `F15 = 2^28`, `EQ14_ITERS = 2^28 * 2^22 = 2^50`, `F14_ROOTS = 2^28 * 2^16 = 2^44`, `EQ13 = 2^44`, `R12 = R11 = R10 = S3 = 96 * 2^44 = 3 * 2^49`; `P1_CAP_F8 = 64 * P1_CAP_S3`), leaves `N - 1` non-hitting generated units `S_{-u*}` modeled as independent under `H1`/`H4`/`H11`, bounded directly by atomic bounded-summand Chernoff MGF or 1-line algebraic sibling-mean Markov `E[S_{-u*}] / (C - B_det)`. Because `g_win_emitted = 1u` stops a Phase-1 window on its first emitted core, earlier generated units remain modeled as independent under `H1` conditioned on non-hit; each conditional unit mean satisfies `E[Y_j | non-hit] <= E[Y_j] / (1 - m)` (with single-unit hit probability `m <= 10 * 2^-148.25 < 10^-43` per triple / `< 10^-44` per outer, and `m_sub < 10^-30` in Phase 2). Applying the bounded-variable MGF/Bennett/Markov bound with `mu_cond <= mu / (1 - m)` (and `Var_cond <= B * mu_cond` where variance is used) leaves all numeric cap bounds unchanged at the reported precision:
| Cap Constant | Limit `C` | Whole-Unit `B_det` & `C_rem` | Algebraic Sibling-Mean / Exact Bound on `N - 1` Non-Hitting Units (under `H1`/`H4`) | Budget | `2x` Stress |
|---|---:|---|---|---:|---:|
| Per-triple Stage-0 caps | REMOVED | Whole `10`-outer `B_det` (Table 4.1) | Early exits removed & `inc16/26/28`, `u32 > B_det` -> impossible to trip/wrap | `0.0000e+00` | `0.0000e+00` |
| `P1_EP_CAP_*` (all 6) | Table 4.1 | `C_rem = W_ep - B_det_10out` | Atomic 10-outer-triple Chernoff MGF on `2^54 - 1` non-hitting triples (all 6 exp `> 220`) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_CAP_F15` (`2^55`) | `36,028,797,018,963,968` | `B_det=2^28`, `C_rem=36,028,796,750,528,512` | `E=(10*2^82-1)*2^-31=2.2518e+16`; 1-outer MGF exp `12751170.8` | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_WIN_CAP_EQ14_ITERS` (`2^62`) | `4,611,686,018,427,387,904` | `B_det=2^50`, `C_rem=4,610,560,118,520,545,280` | `E=97*mu_f15=2.1842e+18`; 1-outer MGF exp `904.3` (streaming `eq14`: 0 buffer cap) | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_WIN_CAP_F14_ROOTS` (`2^50`) | `1,125,899,906,842,624` | `B_det=2^44`, `C_rem=1,108,307,720,798,208` | `E=mu_f15*2^-10.754856=1.3032e+13`; 1-outer MGF exp `217.7` | `< 1.0000e-40` | `< 1.0000e-40` |
| `P1_CAP_EQ13` (`2^51`) | `2,251,799,813,685,248` | `B_det=2^44`, `C_rem=2,234,207,627,640,832` | `E=mu_f14r*(eq13_ex/n_f14)=1.2453e+10`; 1st-moment Markov `E/C_rem` | `5.5738e-06` | `1.1148e-05` |
| `P1_CAP_R12` (`6*2^49`) | `3,377,699,720,527,872` | `B_det=3*2^49`, `C_rem=1,688,849,860,263,936` | `E=mu_f14r*(true_f13/n_f14)=4.2225e+08`; Markov `E/C_rem` (`CAP=96` in 4B H4 EB99) | `2.5002e-07` | `5.0004e-07` |
| `P1_CAP_R11` (`3*2^49+2^40`) | `1,689,949,371,891,712` | `B_det=3*2^49`, `C_rem=1,099,511,627,776` | `E=1.25*6.3e-9*2^37=1082.33`; Markov `E/C_rem` (`find_rch_exact` full `2^32`: 0 drop) | `9.8437e-10` | `1.9687e-09` |
| `P1_CAP_R10` (`3*2^49+2^30`) | `1,688,850,934,005,760` | `B_det=3*2^49`, `C_rem=1,073,741,824` | `E=1.25*2.4e-14*2^37=4.1232e-03`; Markov `E/C_rem` | `3.8400e-12` | `7.6800e-12` |
| `P1_CAP_S3` (`3*2^49+1`) & `P1_CAP_F8` | `1,688,849,860,263,937` | `B_det=3*2^49`, `C_rem=1` (`F8=64*S3`) | `E=1.25*4.0e-28*2^37=6.8719e-17`; Markov `E/1` (`F8` non-binding structural `0`) | `6.8719e-17` | `1.3744e-16` |
| `R43_CAP_F7_MACRO` | `75,000,000` | `B_det_sub=786,432`, `C_rem=74,213,568` | Atomic sub-window Chernoff MGF on `262,143` non-hitting sub-windows (`exp=47.12`) | `3.4422e-21` | `6.8844e-21` |
| `R43_CAP_W16_MACRO` | `850,000` | `B_det_sub=786,432`, `C_rem=63,568` | `E=mu_f7_non*2^-32=0.005218`; Markov `E/C_rem` | `8.2093e-08` | `1.6419e-07` |
| `R43_CAP_G1_MACRO` | `786,433` | `B_det_sub=786,432`, `C_rem=1` | `E<=2^-85`; Markov `2^-85/1` | `2.5849e-26` | `5.1699e-26` |
| **GRAND CAP-LOSS BUDGET** | **All Caps** | **100% Whole-Unit `B_det`** | **Direct sum (`0` empirical trip transfers, `0` conditioning transfers; `M_max=12` trunc `1.3066e-06` in Campbell)** | **`5.9069e-06`** | **`1.1814e-05 < 5e-5`** |

## 5. `25b-CG` Floating-`W[18]` + `2q-SG` 288-Core Panel, Route-Own H4 Transfer, Sensitivity & Calibration
### 5.1 Pre-Committed 288-Core Unmodified 43R FIPS-180-4 Panel (`COH_SEEDS = 0x202612274325C001 / 0x202612274325C102 / 0x202612274325C203`)
- **Archival Provenance:** `288/288` cores (`3 x 96`, `0` dropped, `DEN = 2^37`, `valid_w18 = 18,432/18,432`, `bad0 = 0`, `berr = 0`, SHA-256 `fb574fc3a2597ca231d1329bea9d2269d24a550d1e2d2b447fcaeb52025029c8`). Holdout claim: none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.
- **Stats:** `R_2q_mean = 18.226797` (`+4.187989` b, min `17.2306`, max `19.7276`); `tot_r43 = 130,364` (`e1 = 113,180`, `e0 = 17,184`, `mean_p2q = 2^-28.177739`); `F_28|43R = 16,235/130,364 = 0.124536`; `prod_i` mean `2^-23.989762`, min `2^-24.270025`; ANOVA `F(2,285) = 0.518922`, `TOST90 = 0.034786` b `< 0.065` b.
- **Exact `M_max = 12` Campbell 99.0% Panel LCBs (`lam = 4.300000`, `trunc12_eff <= 1.3066e-06`, `EPS_CAP_TOTAL = 5e-5`):** Under `H1`, `H4`, and `H11`'s declared PRF event model, disjoint per-outer ChaCha20 outputs give `p_win = 1 - (1 - p_outer)^(10*2^82) >= 1 - exp(-10*2^82*p_outer) >= 1.294484685789e-19`, `N ~ Bin(P1_G_WIN, p_win)` across generated windows modeled as independent under `H1`, retaining `K = min(N, 12)` distinct cores (`dedup <= 66*2^-64 = 3.58e-18`, double-hit overlap `< 10^-39`), yielding **`p_os99_288 = 0.873443`**, **`p_os99_strat = 0.870859`**, **`p_eb99_bg1 = 0.887954`**, and cohort LCBs **`[0.864937, 0.878380, 0.868886]`** (`> 0.800 >> 0.39`).
- **Paired Two-Arm Diagnostic (Replication Only — Enters No Bound):** Arm A `a_g8 = 12/8192` (`0.001465`) vs runtime Arm R `r_g8 = 24/8096` (`0.002964`, `r_nocore = 6`, `fail_cnt = 0`), diff `-0.001500`, 95% CI `[-0.002945, -0.000054]` (tolerated online shift `-2.425` b).

### 5.2 Route-Own Phase-1 H4 Transfer Law & `2^27`-Outer Production-vs-`Q` Assay
- **Exact Component Chain (`H4_base = 147.066184` b/outer):** `J_5 = 112.962611` b (`lim=0`) + `|F_14| = 2,485,568` (`10.754856` b) + `4B`-state native `F_13|F_14 [CAP=96]` EB99 `15.091259` b (`bad=0`, `true_f13_hits = 129,608`, `kish_neff = 4101.02`) + `N = 128k` full32 `R8(cap=64)+F_8(0x8154c4a0)` CP99 `8.257458` b (`429/128,000`, `bad=0`) = **`147.066184` b/outer**; plus `rho_chain_eff >= 0.500000` (`+1.000000 b`) -> `H4_charged = 148.066184` b/outer, **`FORTRESS-3B` fixed H4 margin `+3.050` b** (`p_os99_288 = 0.403564`, `p_os99_strat = 0.400542` at `Delta_P1 = +3.0000 b`).
- **Production-vs-`Q` Assay & 3-Width Diagnostic (Replication Only — Enters No Bound):** Archival `2^27`-outer `eq13_F14_full32` (`verify_bad=0`, `rho = 1.163399`, `lcb99_t31 = 0.904898`) and `eq15_F15_lo16` (`rho = 0.933649`); organizer 3-width DP (`32,704` contexts; Trial 0 `16,384`: `rho8=1.0146`, `rho12=0.95`, `rho16=1.0191`; pooled `8b=1.0388x`, `12b=1.0235x`, `16b=1.0328x`).

### 5.3 Non-Negative Fixed-Bound & Re-Priced Sensitivity Tables (Class 59 Compliant)
| Phase-1 H4 Scenario | `Delta_P1` | `rho_chain_eff` | Fixed `lam` | Fixed `p_os99` | Fixed `p_strat` | Fixed `p_eb99` | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `7.7400` | `0.975664` | `0.974757` | `0.980471` | `150.696413` |
| Conservative rho=0.6561 (+0.6080 b) | `+0.6080 b` | `0.6561` | `5.6425` | `0.933596` | `0.931811` | `0.943403` | `150.917094` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `4.3000` | `0.873443` | `0.870859` | `0.887954` | `151.135446` |
| Stress departure (+2.0000 b, rho=0.2500) | `+2.0000 b` | `0.2500` | `2.1500` | `0.644274` | `0.640660` | `0.665292` | `151.804775` |
| FORTRESS-3B (+3.0000 b, rho=0.1250) | `+3.0000 b` | `0.1250` | `1.0750` | `0.403564` | `0.400542` | `0.421454` | `152.605853` |
| Extreme (+4.0000 b, rho=0.0625) | `+4.0000 b` | `0.0625` | `0.5375` | `0.227690` | `0.225735` | `0.239361` | `153.495062` |

| Adverse Online Shift (`-Delta_onl`) | Fixed `p_os99` | Fixed `p_strat` | Re-Priced `time_log2` |
|---:|---:|---:|---:|
| `-0.00 b` | `0.873443` | `0.870859` | `151.135446` |
| `-0.50 b` | `0.797597` | `0.795267` | `151.361571` |
| `-1.00 b` | `0.700316` | `0.698439` | `151.630799` |
| `-2.00 b` | `0.479051` | `0.478156` | `152.291841` |
| `-2.50 b` | `0.375988` | `0.375443` | `152.675351` |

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

### 5.5 Organizer-Run Pure-Python Stdlib Sandbox Experiments (`10/10` Scripts, `0` File Reads, `0` Compiler Calls)
All 10 scripts (`65,485 B <= 64 KiB`) execute strictly in pure Python stdlib under `target_config_sha256 = 8d899729240ce065d44a256cc7a72d212ec8f48cb298b815e26122eebda843f6` (`hashsmash-public-seed-v1`). Nine scripts (including the `18,368`-draw `r43-v4-h1-h2-live` sweep) are deterministic replication audits only and enter no bound; `r43-v6h-h1-chacha-balance` (`verify_r43_v6h_h1_chacha_balance.py`) is the organizer-run empirical balance margin audit entering `H1` (`bal_eps_b=0.0577`, `bal_margin_rem_b=2.3673`, `bal_bound_ok=1`, corroborating per-window pairwise balance and cross-window counter-distinctness at measured scale `4,096`/`12,256` draws, with extrapolation to full scale declared under `H1` `H-PRG`):
- **`r43-v4-routeB-consistency` (`experiments/verify_r43_v4_routeB.py`):** Replication check only; enters no bound. Trial-0: `{"hoist43_ok":1,"core20_ok":1,"sched7_ok":7,"br1_8192_ok":1,"f17_32768_ok":1,"f15_gray32_ok":1,"dim_joint":28,"f7_exact_cnt":466944,"all_kat_ok":1}`
- **`r43-v4-fips-s29-witness` (`experiments/verify_r43_v4_fips_s29_witness.py`):** Replication check only; enters no bound. Trial-0: `{"fips_sched_dw_ok":1,"s19_backsolve_ok":1,"s21_r20_det_ok":1,"s28_only_h_msb":1,"s29_r28_cancel_eq":1,"s43_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":1653,"p2_prefix_hits":387,"backsolve_s7_ok":1,"mask_hit_ok":1}`
- **`r43-v4-iv-to-s8-binding` (`experiments/verify_r43_v4_binding_path.py`):** Replication check only; enters no bound. Trial-0: `{"messages":32,"back_solve_ok":32,"w8_untouched_ok":32,"w7p_fast_eq_ok":32,"core_agree":32,"tail_agree":32,"direct_pin_hits":0,"self_test_binding_ok":1}`
- **`r43-v4-h1-h2-live` (`experiments/verify_r43_v4_h1_h2_live.py`):** Replication check only; enters no bound. Trial-0: `{"h1_draws":2048,"h1_par_err":0,"h1_max_bit_z":2.3865,"h1_col16":0,"h1_col24":0,"h2_f7_lo1":1021,"h2_w16_lo1":993,"h2_w18_lo2":494,"h2_joint":125,"h2_exp_jnt":119.4104,"h2_jnt_ratio":1.0468,"h2_cp99_rat_lo":0.8463}`
- **`r43-v6h-h1-chacha-balance` (`experiments/verify_r43_v6h_h1_chacha_balance.py`):** Bound-entering empirical ChaCha20+HChaCha20 balance margin audit (`bal_bound_ok=256/256`, `ctr_distinct_ok=256/256`, `12,256` draws; corroborating per-window pairwise balance at measured scale; extrapolation to full scale declared under `H1` `H-PRG`). Trial-0: `{"n_draws":4096,"n_win":64,"ctr_distinct_ok":1,"cross_win_hd_min":104,"max_bit_dev":0.01782,"max_pair_dev":0.01959,"col16":0,"col24":0,"bal_eps_b":0.0577,"bal_margin_rem_b":2.3673,"bal_bound_ok":1}`
- **`r43-v4-h4-f13-live` (`experiments/verify_r43_v4_h4_f13_live.py`):** Replication check only; enters no bound. Trial-0: `{"h4_ctx":16384,"p_sol8":16361,"q_sol8":16126,"rho8":1.0146,"p_sol12":15631,"q_sol12":16454,"rho12":0.95,"p_sol16":16358,"q_sol16":16052,"rho16":1.0191,"h8_lo8_hits":53}`
- **`r43-v4-h4-r8-f8-live` (`experiments/verify_r43_v4_h4_r8_f8_live.py`):** Replication check only; enters no bound. Trial-0: `{"n_ctx":32,"f8_hits":2,"tot_nodes":908,"max_nodes":72,"cap_hits":0,"bad_f8":0}`
- **`r43-v4-h6-panel-provenance` (`experiments/verify_r43_v4_h6_panel_provenance.py`):** Replication check only; enters no bound. Trial-0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.873443,"p_os99_strat":0.870859,"p_eb99_bg1":0.887954,"coh_min_p_os99":0.864937,"anova_F":0.518922,"tost90_b":0.034786,"f28_given_43r":0.124536,"R_2q_mean":18.226797,"a_g8":0,"r_g8":0,"r_nocore":0,"fail_cnt":0}`
- **`r43-v6-h8-h10-census` (`experiments/verify_r43_v6_h8_h10_census.py`):** Replication check only; enters no bound. Trial-0: `{"h8_outers":1000,"q_hi":1130,"p16_hi":1263,"p17_hi":1780,"ex1_hi":2252,"eq16_hits":25,"f15_lo11_hits":0,"f15_hits":0,"trips_h8":0,"eq16_lo4":10,"f14_lo4":2,"trips_h10":0,"rch_exact_n":4,"rch_exact_ok":4,"rch_miss":0}`
- **`r43-v6-integrated-kat` (`experiments/verify_r43_v6_kat.py`):** Replication check only; enters no bound. Trial-0: `{"kat_bad":0,"chacha20_ok":1,"unpack_bits":1480,"cc_pop":278,"g_carry":54,"g_lo11":1943,"g_i16":29,"g_i26":49,"g_i28":53,"g_u16":108,"g_k43_23":1359,"g_f7":75,"g_p12":24,"k6_valid":64}`
- **256-Trial Live Aggregates:** `H1-ChaCha20-Balance` (`12,256` draws across `574` windows): `bal_bound_ok=256/256`, `ctr_distinct_ok=256/256`, Trial-0 `bal_eps_b=0.0577`, `bal_margin_rem_b=2.3673` (bound-entering empirical balance audit; extrapolation declared under `H1` `H-PRG`); replication-only aggregates (enter no bound): `H1/H2` (`18,368` draws): `joint=1175` vs `1155.36` (`1.0170x`); `H4` (`32,704` ctx): `8b=1.0388x`, `12b=1.0235x`, `16b=1.0328x`; `H6` (`2^9` slots): `a_g8=12/8192` vs `r_g8=24/8096` (`diff=-0.001500`); `H8/H10` (`3,550` complete uncapped production outers; Trial 0 `1,000` outers: `q_hi=1130`, `p16_hi=1263`, `p17_hi=1780`, `ex1_hi=2252`, `eq16_hits=25`, `f15_lo11_hits=0`; all 256 trials `trips_h8=0`, `trips_h10=0`, `rch_miss=0`).

## 6. Exact Exhibited C99 Source
File: `r43_r43p7_v6e.c` (`180,845` B, SHA-256 `58aa32aa7256f5b628ca7d4b7fa56361a7ee19e8361fd2605c30d86d3bbfa782`).
```c
/*
 * r43_r43p7_v6e.c — Self-Contained Freestanding Two-Phase C99 Program for 43-Round SHA-256 Ordinary Collision
 *   (R43-P7 v6e Route-B Exhibited Zero-Hardcode preprocess_select_path_and_witness(&g_pre) + Per-Outer Independent RFC-8439 ChaCha20-256-CTR + XChaCha20 HChaCha20 + BitSlice-Unified v6
 *    + bool_chk_f15_lo11_8pfx + 2^28 Independent 2^54-Triple Epochs + 100% Whole-Unit B_det Caps
 *    + True M_max=12 Retention + FORTRESS-3B Campbell Shared-Draw Phase 2 + Exact 75g F_7).
 *   ZERO .rodata, ZERO .data, ZERO .eh_frame, ZERO varshifts, ZERO signed ints, ZERO 16-bit ints, nm -u == EMPTY.
 */
#include <stdint.h>
typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
#define ALWAYS_INLINE  static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
#ifndef P1_WIN_EPOCHS
#define P1_WIN_EPOCHS         268435456u
#endif
#ifndef P1_EP_SUPER
#define P1_EP_SUPER           134217728u
#endif
#ifndef P1_EP_TRIPLES
#define P1_EP_TRIPLES         134217728u
#endif
#define P1_EP_CAP_Q_HI        204400000000000000ULL
#define P1_EP_CAP_P16_HI      224900000000000000ULL
#define P1_EP_CAP_P17_HI      322000000000000000ULL
#define P1_EP_CAP_EX1_HI      419800000000000000ULL
#define P1_EP_CAP_EQ16        11400000000000000ULL
#define P1_EP_CAP_F15_LO11    55000000000000ULL
#define P1_CAP_F15            36028797018963968ULL
#define P1_WIN_CAP_EQ14_ITERS 4611686018427387904ULL
#define P1_WIN_CAP_F14_ROOTS  1125899906842624ULL
#define P1_CAP_EQ13           2251799813685248ULL
#define P1_OUT_CAP_R13        96u
#define P1_CAP_R12            3377699720527872ULL
#define P1_CAP_R11            1689949371891712ULL
#define P1_CAP_R10            1688850934005760ULL
#define P1_CAP_S3             1688849860263937ULL
#define P1_S3_ROOT_CAP        64u
#define P1_CAP_F8             108086391056891968ULL
#define P1_D_MAX_HOST         65536u
#define P1_DFS_ITERS_HOST     4194304u
#define P1_FIBER_MASK         0x0000001Fu
#define P1_S3_LO18_LIM        262144u
#define P1_S3_TOT_ITERS       67108864u
#define P1_S3_TOT_LEAVES      8388608u
#define P1_F8_MAX_NODES       20000u
#define P1_F8_MAX_GF2         512u
#define P1_F8_PROP_MAX        32u
#define R43_MAX_CORES         12u
#define R43_CORE_BANK         16u
#ifndef R43_K_MACRO
#define R43_K_MACRO           262144u
#endif
#define R43_WIN_DRAWS         65536u
#ifndef R43_CAP_F7_MACRO
#define R43_CAP_F7_MACRO      75000000u
#endif
#ifndef R43_CAP_W16_MACRO
#define R43_CAP_W16_MACRO     850000u
#endif
#ifndef R43_CAP_G1_MACRO
#define R43_CAP_G1_MACRO      786433u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI           0x0000000000000001ULL
#define P1_G_WIN_LO           0xCCFD83E678589839ULL
#endif
#ifndef R43_G_WIN_HI
#define R43_G_WIN_HI          0x0013FDDCE349DD5AULL
#define R43_G_WIN_LO          0x80000ADB6AC40000ULL
#endif
#define P1_CS_INIT_V6         0x3000u

/* Public FIPS-180-4 SHA-256 IV and K[0..42] as compile-time hex literals (ZERO .rodata arrays!) */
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
/* Public b=31 injection bit (1<<31); all path/CORE/CG25/K6/fiber/gauge constants derived in preprocess_select_path_and_witness(&g_pre)! */
#define B31_DK 0x80000000u
typedef struct {
u32 AL11, AR11, AL10, AR10, AL9, AR9;
u32 EL14, ER14, EL13, ER13;
u32 T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R;
u32 T1_11_Lb, T1_11_Rb, CE11_Lb, CE11_Rb;
u32 EL12_b, ER12_b;
u32 w16, w17, w15;
} f15_surv_t;
/* Exact 256-bit (32-byte) aligned logical-word containers */
typedef struct { u8 v; u8 _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8 v; u8 _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7]; } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3]; } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t) == 32u, "w256_u1_t must be 32 bytes");
_Static_assert(sizeof(w256_u8_t) == 32u, "w256_u8_t must be 32 bytes");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be 32 bytes");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be 32 bytes");
static f15_surv_t g_surv_f15;
static u64 g_win_n_f14_roots = 0ULL, g_win_n_eq13 = 0ULL, g_win_n_r12 = 0ULL, g_win_n_r11 = 0ULL, g_win_n_r10 = 0ULL, g_win_n_s3 = 0ULL, g_win_n_f8 = 0ULL;
/* Retained Phase-1 pairwise-distinct core bank (M_max=12 in R43_CORE_BANK=16, ab=4 SoA -> 18,432 B .bss!) */
static w256_u32_t g_c_S8_0[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_1[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_2[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_3[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S8_4[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_5[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_6[R43_CORE_BANK] __attribute__((aligned(32))), g_c_S8_7[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_9[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_10[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_11[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_13[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_14[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WL_15[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_W16[R43_CORE_BANK] __attribute__((aligned(32))), g_c_W17[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WR_8[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WR_9[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_10[R43_CORE_BANK] __attribute__((aligned(32))), g_c_WR_11[R43_CORE_BANK] __attribute__((aligned(32))), g_c_C7[R43_CORE_BANK] __attribute__((aligned(32))), g_c_C7B[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_A0[R43_CORE_BANK] __attribute__((aligned(32))), g_c_A1MS0[R43_CORE_BANK] __attribute__((aligned(32))), g_c_W16B[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_0[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_1[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_2[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_3[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_L18_4[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_5[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_6[R43_CORE_BANK] __attribute__((aligned(32))), g_c_L18_7[R43_CORE_BANK] __attribute__((aligned(32)));
static w256_u64_t g_c_KEY[R43_CORE_BANK] __attribute__((aligned(32)));
static u32 g_p1_L18_0=0u, g_p1_L18_1=0u, g_p1_L18_2=0u, g_p1_L18_3=0u, g_p1_L18_4=0u, g_p1_L18_5=0u, g_p1_L18_6=0u, g_p1_L18_7=0u, g_ncores=0u;
/* Dedicated eq13 root bank (ab=7, >= P1_OUT_CAP_R13=96) + eq13 DP/DFS workspace (ab=6; streaming eq14!) */
static w256_u32_t g_r13_buf[128] __attribute__((aligned(32)));
static w256_u64_t g_ext13_reach[64] __attribute__((aligned(32))), g_ext13_valid[64] __attribute__((aligned(32)));
static w256_u8_t g_ext13_stk_su[64] __attribute__((aligned(32)));
static w256_u32_t g_s3_w9[64] __attribute__((aligned(32)));
/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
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
/* Iterative F_8(W[8]) carry-DFS stack (16 SoA banks ab=6) + GF(2) workspace (ab=6/ab=5) */
static w256_u32_t g_f8_sk0[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk1[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk2[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk3[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk4[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk5[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk6[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sk7[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv0[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv1[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv2[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv3[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv4[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv5[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv6[64] __attribute__((aligned(32)));
static w256_u32_t g_f8_sv7[64] __attribute__((aligned(32)));
static w256_u32_t g_gf2_a[64] __attribute__((aligned(32)));
static w256_u8_t g_gf2_b[64] __attribute__((aligned(32)));
static w256_u32_t g_gf2_pcol[32] __attribute__((aligned(32)));
static u32 g_macro_n_f7 = 0u, g_macro_n_w16 = 0u, g_macro_n_g1 = 0u, g_macro_f7_open = 0u;
u8 g_r43_out_m0[128];
u8 g_r43_out_m1[128];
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
/* ==========================================================================================
 * EXHIBITED ROUTE-B CONSTRUCTIVE PREPROCESSING GENERATOR ([LEDGER-CITE:PREPROC_PATH_SETUP])
 * Inputs: public FIPS-180-4 SHA-256 primitives ONLY (SHA256_IV_0..7, SHA256_K_0..42, B31_DK,
 *         s0, s1, S0, S1). ZERO hardcoded target path/witness/CORE/CG25/K6 constants!
 * ========================================================================================== */
#define PRE_S0INV_BITS   32u
#define PRE_CORE_BITS    32u
#define PRE_DW14_SUBS    8u
#define PRE_DW17_SUBS    8u
#define PRE_DW12_SUBS    128u
#define PRE_DW16_SUBS    512u
#define PRE_DW15_SUBS    1024u
#define PRE_DW13_SUBS    512u
#define PRE_DW13_SAMP    262144u
#define PRE_DW13_F13     524288u
#define PRE_DW7_DISCOV   32768u
#define PRE_DW7_EVAL     524288u
#define PRE_DW7_CAP      64u
#define PRE_F15_ENUM     32768u
#define PRE_W16_SEARCH   65536u
#define PRE_W17_SEARCH   131072u
#define PRE_W18_SEARCH   65536u
#define PRE_GAUGE_CANDS  64u
#define PRE_GAUGE_SAMP   2097152u
#define PRE_W19_SEARCH   262144u
typedef struct {
 u32 dw18,dw17,dw16,dw15,dw14,dw13,dw12,dw7,neg_dw15,tgt8,dw7p15,img_ds1_4,img_ds1_5;
 u32 xa,ring_apm,me4_2q,ve4_2q,m_a19,a1_19,a2_19,m_e20,e1_20,e2_20,m_e19,e1_19,e2_19,de18;
 u32 s0_ma19,s0_dk,s1_me20,s1_me19;
 u32 k6_b0,k6_b1,k6_b2,k6_b3,k6_b4,k6_b5,k6_sup;
 u32 cg25_mask_u0,cg25_val_u0,cg25_mask_u2,cg25_val_u2,cg25_mask_u4,a18_fix;
 u32 w16_base,w17_base,w15_base,f15_b0,f15_b1,f15_b2,f15_b3,f15_b4,w7_wit;
 u32 ring_ca,ring_ce,w19_ref,w18_l,a19_c,e19_c;
 u32 neg_kw19l,neg_kw19r,neg_kw18l,neg_kw18r,neg_k17l,neg_k17r,neg_k16l,neg_k16r,neg_k15;
} r43_preproc_t;
static r43_preproc_t g_pre;
ALWAYS_INLINE u32 pre_xs32(u32 x) { x^=x<<13u; x^=x>>17u; x^=x<<5u; return x; }
ALWAYS_INLINE u32 pre_popcnt32(u32 x) {
 x=x-((x>>1u)&0x55555555u); x=(x&0x33333333u)+((x>>2u)&0x33333333u);
 x=(x+(x>>4u))&0x0F0F0F0Fu; x=x+(x>>8u); x=x+(x>>16u); return x&0x3Fu;
}
ALWAYS_INLINE u32 pre_naf_wt32(u32 d) {
 u32 x=d, c=0u;
 for (u32 b=0u; b<32u; b++) {
  if ((x&1u)!=0u) { c++; if ((x&3u)==1u) { x-=1u; } else { x+=1u; } }
  x>>=1u;
 }
 return c;
}
ALWAYS_INLINE u32 pre_msb32(u32 x) { x|=x>>1u; x|=x>>2u; x|=x>>4u; x|=x>>8u; x|=x>>16u; return x-(x>>1u); }
ALWAYS_INLINE u32 pre_carry_compat(u32 dw, u32 dx) {
 u32 c=dw^dx; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^dw)&(~(dw^c)&0x7FFFFFFFu))==0u);
}
ALWAYS_INLINE u32 pre_s0_inv(u32 y) {
 u32 m=0x80082a0au, acc=0u, cur=y;
 for (u32 k=0u; k<32u; k++) { if ((m&1u)!=0u) { acc^=cur; } cur=s0(cur); m>>=1u; }
 return acc;
}
ALWAYS_INLINE u32 pre_signed_subset(u32 mask, u32 k) {
 u32 val=0u, kk=k, mk=1u;
 for (u32 b=0u; b<32u; b++) {
  if ((mask&mk)!=0u) { if ((kk&1u)!=0u) { val+=mk; } else { val-=mk; } kk>>=1u; }
  mk<<=1u;
 }
 return val;
}
ALWAYS_INLINE u32 pre_expand_free(u32 fm, u32 idx) {
 u32 out=0u, mk=1u, ii=idx;
 for (u32 b=0u; b<32u; b++) {
  if ((fm&mk)!=0u) { if ((ii&1u)!=0u) { out|=mk; } ii>>=1u; }
  mk<<=1u;
 }
 return out;
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(r43_preproc_t *out) {
 u32 inv_ok=1u, bmk=1u;
 for (u32 b=0u; b<PRE_S0INV_BITS; b++) { if (s0(pre_s0_inv(bmk))!=bmk) { inv_ok=0u; } bmk<<=1u; }
 if (!inv_ok) return 0u;
 u32 dk=B31_DK, s0_dk=S0(dk), s1_dk=S1(dk);
 u32 m_e19=s0_dk, e1_19=m_e19, e2_19=0u, m_e20=S1(s1_dk), e1_20=m_e20&m_e19, e2_20=m_e20&~m_e19;
 u32 me4_2q=m_e20^m_e19, ve4_2q=m_e19&~m_e20, de18=dk-e1_20, m_a19=s0_dk|s1_dk, xa=dk|m_a19;
 u32 a1_19=0u, a2_19=m_e19, amk=1u;
 for (u32 b=0u; b<PRE_CORE_BITS; b++) {
  if ((s1_dk&amk)!=0u) { if ((S1(amk)&e1_20)!=0u) a2_19|=amk; else a1_19|=amk; }
  amk<<=1u;
 }
 out->xa=xa; out->ring_apm=xa; out->me4_2q=me4_2q; out->ve4_2q=ve4_2q;
 out->m_a19=m_a19; out->a1_19=a1_19; out->a2_19=a2_19; out->m_e20=m_e20; out->e1_20=e1_20; out->e2_20=e2_20;
 out->m_e19=m_e19; out->e1_19=e1_19; out->e2_19=e2_19; out->de18=de18;
 out->s0_ma19=S0(m_a19); out->s0_dk=s0_dk; out->s1_me20=S1(m_e20); out->s1_me19=S1(m_e19);
 u32 ms0_k=s0(dk), ms1_k=s1(dk), dw18=0u-ms0_k, lsb1=ms1_k&(0u-ms1_k);
 u32 img4=0u, img5=0u, best_m4=0xFFFFFFFFu;
 for (u32 k=0u; k<PRE_DW14_SUBS; k++) {
  u32 v=pre_signed_subset(ms1_k,k);
  if ((v&dk)!=0u) {
   u32 mag=0u-v;
   if (mag<best_m4) { best_m4=mag; img4=v; }
   if (mag==(ms1_k-(lsb1<<1u))) img5=v;
  }
 }
 u32 dw14=img5, ms00=s0(ms0_k), dw17=0u, best_v17=0u;
 for (u32 k=0u; k<PRE_DW17_SUBS; k++) {
  u32 v=pre_signed_subset(ms00,k);
  if ((v&dk)==0u && v<ms00 && v>best_v17) { best_v17=v; dw17=v; }
 }
 u32 t4=0u-(dw14+img4), t5=0u-(dw14+img5), hb_f15=pre_msb32(t5), lb_f15=t4&(0u-t4), d45=t5-t4;
 u32 y_f15=(0u-hb_f15)|(d45<<1u)|d45|(d45>>1u)|lb_f15, d_f15=pre_s0_inv(y_f15);
 u32 ms000=s0(ms00), min_hw16=33u;
 for (u32 k=0u; k<PRE_DW16_SUBS; k++) {
  u32 v=pre_signed_subset(ms000,k);
  if ((v&dk)==0u) { u32 h=pre_popcnt32(0u-v); if (h<min_hw16) min_hw16=h; }
 }
 u32 dw16=0u, dw15=0u, best_hw15=33u, best_d16=0u;
 for (u32 k16=0u; k16<PRE_DW16_SUBS; k16++) {
  u32 v16=pre_signed_subset(ms000,k16);
  if ((v16&dk)!=0u || pre_popcnt32(0u-v16)!=min_hw16) continue;
  u32 nv16=0u-v16, d16x=nv16, seen=0u, mk=1u;
  for (u32 b=0u; b<32u; b++) {
   if ((nv16&mk)!=0u) { if (seen==1u || seen==2u) { d16x^=(mk<<1u); } seen++; }
   mk<<=1u;
  }
  u32 s0_d16=s0(d16x);
  if (pre_popcnt32(s0_d16)>10u) continue;
  for (u32 k15=0u; k15<PRE_DW15_SUBS; k15++) {
   u32 v15=pre_signed_subset(s0_d16,k15);
   if (pre_carry_compat(v15,d_f15)) {
    u32 h15=pre_popcnt32(v15);
    if (h15<best_hw15 || (h15==best_hw15 && v15<dw15)) { best_hw15=h15; dw16=v16; dw15=v15; best_d16=d16x; }
   }
  }
 }
 u32 ms100=s1(ms00), c17=dw17^ms00, fix_m17=(dw17^c17)&0x7FFFFFFFu, fix_v17=(c17>>1u)&fix_m17, free_m17=~fix_m17;
 u32 neg_dw16=0u-dw16, dw12=0xFFFFFFFFu, w17=0u, got17=0u, best_nf12=33u, best_mx12=33u;
 for (u32 k=0u; k<PRE_DW12_SUBS; k++) {
  u32 v=pre_signed_subset(ms100,k);
  if ((v&dk)!=0u) continue;
  u32 t13=dk-v, nf=pre_naf_wt32(v), h1=pre_popcnt32(v), h2=pre_popcnt32(t13), mx=(h1>h2)?h1:h2;
  if (nf<best_nf12 || (nf==best_nf12 && mx<best_mx12) || (nf==best_nf12 && mx==best_mx12 && v<dw12)) {
   u32 x17=SHA256_IV_2, gw=0u, wc=0u;
   for (u32 i=0u; i<PRE_W17_SEARCH; i++) {
    x17=pre_xs32(x17); u32 cnd=(x17&free_m17)|fix_v17;
    if (!gw && ds0_add(cnd,dw17)==neg_dw16 && ds1_add(cnd,dw17)==t13) { wc=cnd; gw=1u; }
   }
   if (gw) { best_nf12=nf; best_mx12=mx; dw12=v; w17=wc; got17=1u; }
  }
 }
 u32 neg_dw15=0u-dw15, ms10=s1(ms0_k), y14_min=s0(0u-dw14), tgt13=dk-dw12;
 u32 max_h14=0u, max_h13=0u;
 for (u32 k=0u; k<PRE_DW13_SUBS; k++) {
  u32 v=pre_signed_subset(ms10,k);
  if ((v&0xF0000000u)!=0u || pre_popcnt32(v)>12u || !pre_carry_compat(0u-v,y14_min)) continue;
  u32 tgt=0u-v, x=SHA256_IV_0, h14=0u, y=SHA256_IV_1, h13=0u;
  for (u32 s=0u; s<PRE_DW13_SAMP; s++) { x=pre_xs32(x); if (ds0_add(x,dw14)==tgt) h14++; }
  for (u32 s=0u; s<PRE_DW13_F13; s++) { y=pre_xs32(y); if (ds0_add(y,v)==tgt13) h13++; }
  if (h14>max_h14) max_h14=h14;
  if (h13>max_h13) max_h13=h13;
 }
 u32 dw13=0xFFFFFFFFu;
 for (u32 k=0u; k<PRE_DW13_SUBS; k++) {
  u32 v=pre_signed_subset(ms10,k);
  if ((v&0xF0000000u)!=0u || pre_popcnt32(v)>12u || !pre_carry_compat(0u-v,y14_min)) continue;
  u32 tgt=0u-v, x=SHA256_IV_0, h14=0u, y=SHA256_IV_1, h13=0u;
  for (u32 s=0u; s<PRE_DW13_SAMP; s++) { x=pre_xs32(x); if (ds0_add(x,dw14)==tgt) h14++; }
  for (u32 s=0u; s<PRE_DW13_F13; s++) { y=pre_xs32(y); if (ds0_add(y,v)==tgt13) h13++; }
  if ((h14+(h14<<2u))>=(max_h14<<2u) && (h13+(h13<<1u))>=max_h13 && v<dw13) dw13=v;
 }
 u32 max_f7=0u, n_ev1=0u, x7=SHA256_IV_3;
 for (u32 i=0u; i<PRE_DW7_DISCOV; i++) {
  x7=pre_xs32(x7); u32 d=pre_s0_inv(s0(x7)+neg_dw15)-x7;
  if ((d>>16u)==0xFFFFu && pre_popcnt32(0u-d)<=4u && n_ev1<PRE_DW7_CAP) {
   n_ev1++; u32 xe=SHA256_IV_6, f7h=0u;
   for (u32 j=0u; j<PRE_DW7_EVAL; j++) { xe=pre_xs32(xe); if (ds0_add(xe,d)==neg_dw15) f7h++; }
   if (f7h>max_f7) max_f7=f7h;
  }
 }
 u32 dw7=0xFFFFFFFFu, w7_wit=0u, best_ht8=33u, n_ev2=0u; x7=SHA256_IV_3;
 for (u32 i=0u; i<PRE_DW7_DISCOV; i++) {
  x7=pre_xs32(x7); u32 d=pre_s0_inv(s0(x7)+neg_dw15)-x7;
  if ((d>>16u)==0xFFFFu && pre_popcnt32(0u-d)<=4u && n_ev2<PRE_DW7_CAP) {
   n_ev2++; u32 xe=SHA256_IV_6, f7h=0u;
   for (u32 j=0u; j<PRE_DW7_EVAL; j++) { xe=pre_xs32(xe); if (ds0_add(xe,d)==neg_dw15) f7h++; }
   if (((f7h<<3u)+(f7h<<1u))>=((max_f7<<3u)+max_f7)) {
    u32 ht=pre_popcnt32(0u-(dw16+d));
    if (ht<best_ht8 || (ht==best_ht8 && d<dw7)) { best_ht8=ht; dw7=d; w7_wit=x7; }
   }
  }
 }
 u32 tgt8=0u-(dw16+dw7), dw7p15=dw7+dw15;
 out->dw18=dw18; out->dw17=dw17; out->dw16=dw16; out->dw15=dw15; out->dw14=dw14; out->dw13=dw13; out->dw12=dw12; out->dw7=dw7;
 out->neg_dw15=neg_dw15; out->tgt8=tgt8; out->dw7p15=dw7p15; out->img_ds1_4=img4; out->img_ds1_5=img5; out->w7_wit=w7_wit;
 u32 c15=dw15^d_f15, fix_m15=(dw15^c15)&0x7FFFFFFFu, fix_v15=(c15>>1u)&fix_m15, free_m15=~fix_m15;
 u32 w15_min=0xFFFFFFFFu, f15_cnt=0u;
 for (u32 idx=0u; idx<PRE_F15_ENUM; idx++) {
  u32 w=pre_expand_free(free_m15,idx)|fix_v15, d=ds0_add(w,dw15);
  if (d==t4 || d==t5) { f15_cnt++; if (w<w15_min) w15_min=w; }
 }
 u32 fb0=0u, fb1=0u, fb2=0u, fb3=0u, fb4=0u;
 for (u32 idx=0u; idx<PRE_F15_ENUM; idx++) {
  u32 w=pre_expand_free(free_m15,idx)|fix_v15, d=ds0_add(w,dw15);
  if (d==t4 || d==t5) {
   u32 df=w^w15_min;
   if (df!=0u) {
    u32 insp=0u;
    for (u32 m=0u; m<32u; m++) {
     u32 s=((m&1u)?fb0:0u)^((m&2u)?fb1:0u)^((m&4u)?fb2:0u)^((m&8u)?fb3:0u)^((m&16u)?fb4:0u);
     if (s==df) insp=1u;
    }
    if (!insp) { if (fb0==0u) fb0=df; else if (fb1==0u) fb1=df; else if (fb2==0u) fb2=df; else if (fb3==0u) fb3=df; else if (fb4==0u) fb4=df; }
   }
  }
 }
 out->w15_base=w15_min; out->f15_b0=fb0; out->f15_b1=fb1; out->f15_b2=fb2; out->f15_b3=fb3; out->f15_b4=fb4;
 u32 c16=dw16^best_d16, fix_m16=(dw16^c16)&0x7FFFFFFFu, fix_v16=(c16>>1u)&fix_m16, free_m16=~fix_m16;
 u32 w16=0u, x16=SHA256_IV_0, got16=0u;
 for (u32 i=0u; i<PRE_W16_SEARCH; i++) {
  x16=pre_xs32(x16); u32 cnd=(x16&free_m16)|fix_v16;
  if (!got16 && ds0_add(cnd,dw16)==neg_dw15) { w16=cnd; got16=1u; }
 }
 u32 m1=0x80000000u;
 for (u32 i1=0u; i1<32u; i1++) {
  if ((free_m16&m1)!=0u && (w16&m1)!=0u) {
   if (ds0_add(w16^m1,dw16)==neg_dw15) { w16^=m1; }
   else {
    u32 dn=0u, m2=m1>>1u;
    for (u32 i2=0u; i2<32u; i2++) { if (m2!=0u && !dn && (free_m16&m2)!=0u && ds0_add(w16^m1^m2,dw16)==neg_dw15) { w16^=m1^m2; dn=1u; } m2>>=1u; }
    if (!dn) { m2=m1>>1u; for (u32 i2=0u; i2<32u; i2++) { if (m2!=0u && !dn && (free_m16&m2)!=0u) { u32 m3=m2>>1u; for (u32 i3=0u; i3<32u; i3++) { if (m3!=0u && !dn && (free_m16&m3)!=0u && ds0_add(w16^m1^m2^m3,dw16)==neg_dw15) { w16^=m1^m2^m3; dn=1u; } m3>>=1u; } } m2>>=1u; } }
    if (!dn) { m2=m1>>1u; for (u32 i2=0u; i2<32u; i2++) { if (m2!=0u && !dn && (free_m16&m2)!=0u) { u32 m3=m2>>1u; for (u32 i3=0u; i3<32u; i3++) { if (m3!=0u && !dn && (free_m16&m3)!=0u) { u32 m4=m3>>1u; for (u32 i4=0u; i4<32u; i4++) { if (m4!=0u && !dn && (free_m16&m4)!=0u && ds0_add(w16^m1^m2^m3^m4,dw16)==neg_dw15) { w16^=m1^m2^m3^m4; dn=1u; } m4>>=1u; } } m3>>=1u; } } m2>>=1u; } }
   }
  }
  m1>>=1u;
 }
 out->w16_base=w16; out->w17_base=w17;
 u32 neg_dw17=0u-dw17, neg_dw13=0u-dw13, w18_l=0u, x18=SHA256_IV_1, got18=0u;
 for (u32 i=0u; i<PRE_W18_SEARCH; i++) {
  x18=pre_xs32(x18); u32 cnd=x18|ms0_k; if (((SHA256_K_18+cnd)&1u)==0u) cnd^=1u;
  if (!got18 && ds0_add(cnd,dw18)==neg_dw17 && ds1_add(cnd,dw18)==neg_dw13) { w18_l=cnd; got18=1u; }
 }
 u32 b30=pre_msb32(S1(e1_20)), b28=pre_msb32(m_e19>>1u), s0_me19_hi=S0(m_e19)&~0x3Fu;
 u32 ex_m=xa|m_e20|(e1_20>>1u)|((e2_20&(0u-e2_20))<<1u)|s0_me19_hi;
 u32 k0=0u, k1=0u, k2=0u, k3=0u, k4=0u, k5=0u, k_sup=0u, km1=1u;
 for (u32 b=0u; b<32u; b++) {
  if ((km1&ex_m)==0u && (S1(km1)&b30)==0u && ds0_add(w18_l^km1,dw18)==neg_dw17 && ds1_add(w18_l^km1,dw18)==neg_dw13) {
   if (k0==0u) k0=km1; else if (k1==0u) k1=km1; else if (k2==0u) k2=km1; else if (k3==0u) k3=km1;
   k_sup|=km1;
  }
  km1<<=1u;
 }
 km1=1u;
 for (u32 i=0u; i<32u; i++) {
  if ((km1&(ex_m|k_sup))==0u) {
   u32 km2=km1<<1u;
   for (u32 j=0u; j<32u; j++) {
    if (km2!=0u && (km2&(ex_m|k_sup))==0u) {
     u32 mm=km1|km2;
     if ((S1(mm)&b30)==0u && ds0_add(w18_l^mm,dw18)==neg_dw17 && ds1_add(w18_l^mm,dw18)==neg_dw13 && k4==0u) { k4=mm; k_sup|=mm; }
    }
    km2<<=1u;
   }
  }
  km1<<=1u;
 }
 km1=1u;
 for (u32 i=0u; i<32u; i++) {
  if ((km1&(ex_m|k_sup))==0u) {
   u32 km2=km1<<1u;
   for (u32 j=0u; j<32u; j++) {
    if (km2!=0u && (km2&(ex_m|k_sup))==0u) {
     u32 km3=km2<<1u;
     for (u32 l=0u; l<32u; l++) {
      if (km3!=0u && (km3&(ex_m|k_sup))==0u) {
       u32 mm=km1|km2|km3;
       if ((S1(mm)&b30)==0u && ds0_add(w18_l^mm,dw18)==neg_dw17 && ds1_add(w18_l^mm,dw18)==neg_dw13 && k5==0u) { k5=mm; k_sup|=mm; }
      }
      km3<<=1u;
     }
    }
    km2<<=1u;
   }
  }
  km1<<=1u;
 }
 if ((w18_l^k5)<w18_l) { w18_l^=k5; } if ((w18_l^k4)<w18_l) { w18_l^=k4; } if ((w18_l^k3)<w18_l) { w18_l^=k3; }
 if ((w18_l^k2)<w18_l) { w18_l^=k2; } if ((w18_l^k1)<w18_l) { w18_l^=k1; } if ((w18_l^k0)<w18_l) { w18_l^=k0; }
 u32 cg25_m4=e1_20|b30, cg25_m2=k_sup|b28, cg25_m0=k_sup|s0_me19_hi|b28|1u;
 u32 cg25_v2=w18_l&k_sup, cg25_v0=cg25_v2|b28|(S0(m_e19)&m_e20);
 out->k6_b0=k0; out->k6_b1=k1; out->k6_b2=k2; out->k6_b3=k3; out->k6_b4=k4; out->k6_b5=k5; out->k6_sup=k_sup;
 out->cg25_mask_u0=cg25_m0; out->cg25_val_u0=cg25_v0; out->cg25_mask_u2=cg25_m2; out->cg25_val_u2=cg25_v2;
 out->cg25_mask_u4=cg25_m4; out->a18_fix=xa|cg25_v0; out->w18_l=w18_l;
 u32 neg_dw18=0u-dw18, neg_dw14=0u-dw14, best_ca=0u, best_ce=0u, best_sg=0u, me4_nx=me4_2q&~xa;
 for (u32 ci=0u; ci<PRE_GAUGE_CANDS; ci++) {
  u32 ca=(ci==0u)?0u:pre_xs32(SHA256_IV_0^ci), ce=(ci==0u)?0u:(ca^((ci&1u)?dk:0u));
  if ((ci&2u)!=0u) { ce^=me4_nx; }
  u32 xg=SHA256_IV_4, cnt=0u;
  for (u32 s=0u; s<PRE_GAUGE_SAMP; s++) {
   xg=pre_xs32(xg);
   if (ds0_add(xg,dk)==neg_dw18 && ds1_add(xg,dk)==neg_dw14 && ((ca+xg)&xa)==xa && ((ce+xg)&me4_2q)==ve4_2q) cnt++;
  }
  if (cnt>best_sg) { best_sg=cnt; best_ca=ca; best_ce=ce; }
 }
 u32 w19_ref=0u, x19=SHA256_IV_5, got19=0u, w19_lo5=(0x10u-SHA256_K_19)&0x1Fu;
 for (u32 i=0u; i<PRE_W19_SEARCH; i++) {
  x19=pre_xs32(x19); u32 cnd=(x19&~0x1Fu)|w19_lo5;
  if (!got19 && ds0_add(cnd,dk)==neg_dw18 && ds1_add(cnd,dk)==neg_dw14 && ((best_ca+cnd)&xa)==xa && ((best_ce+cnd)&me4_2q)==ve4_2q) { w19_ref=cnd; got19=1u; }
 }
 out->ring_ca=best_ca; out->ring_ce=best_ce; out->w19_ref=w19_ref; out->a19_c=best_ca+w19_ref; out->e19_c=best_ce+w19_ref;
 out->neg_kw19l=0u-(SHA256_K_19+w19_ref); out->neg_kw19r=0u-(SHA256_K_19+w19_ref+dk);
 out->neg_kw18l=0u-(SHA256_K_18+w18_l); out->neg_kw18r=0u-(SHA256_K_18+w18_l+dw18);
 out->neg_k17l=0u-SHA256_K_17; out->neg_k17r=0u-(SHA256_K_17+dw17);
 out->neg_k16l=0u-SHA256_K_16; out->neg_k16r=0u-(SHA256_K_16+dw16); out->neg_k15=0u-SHA256_K_15;
 return (u32)(f15_cnt==32u)&got16&got17&got18&got19&(u32)(k5!=0u)&(u32)(w7_wit!=0u);
}

/* Compile-time bool_add_const32_k specialization macros matching preprocess_select_path_and_witness(&g_pre) outputs */
#define R43_NEG_KW19L  0x7350A010u
#define R43_NEG_KW19R  0xF350A010u
#define R43_NEG_KW18L  0x3717F9D1u
#define R43_NEG_KW18R  0x481819D1u
#define R43_NEG_K17L   0x1041B87Au
#define R43_NEG_K17R   0x0643B87Au
#define R43_NEG_K16L   0x1B64963Fu
#define R43_NEG_K16R   0x9CB8D7BFu
#define R43_NEG_K15    0x3E640E8Cu
#define R43_DW7P15     0x20C78D82u

ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
x32 = ((idx >> 3u) & 1u) ? (x32 >> 8u) : x32;
x32 = ((idx >> 2u) & 1u) ? (x32 >> 4u) : x32;
x32 = ((idx >> 1u) & 1u) ? (x32 >> 2u) : x32;
x32 = ( idx & 1u) ? (x32 >> 1u) : x32;
return x32 & 1u;
}
ALWAYS_INLINE u32 ctz64_const(u64 x) {
u32 n = 0u;
if ((x & 0x00000000FFFFFFFFULL) == 0ULL) { n += 32u; x >>= 32u; }
if ((x & 0x000000000000FFFFULL) == 0ULL) { n += 16u; x >>= 16u; }
if ((x & 0x00000000000000FFULL) == 0ULL) { n += 8u; x >>= 8u; }
if ((x & 0x000000000000000FULL) == 0ULL) { n += 4u; x >>= 4u; }
if ((x & 0x0000000000000003ULL) == 0ULL) { n += 2u; x >>= 2u; }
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
/* Exhibited pure-scalar RFC 8439 ChaCha20-256-CTR + XChaCha20 HChaCha20 (256-bit monotonic ctr, 0 arrays, 0 ROM!) */
static u32 g_rng_root_0, g_rng_root_1, g_rng_root_2, g_rng_root_3;
static u32 g_rng_root_4, g_rng_root_5, g_rng_root_6, g_rng_root_7;
static u32 g_rng_sub_0, g_rng_sub_1, g_rng_sub_2, g_rng_sub_3;
static u32 g_rng_sub_4, g_rng_sub_5, g_rng_sub_6, g_rng_sub_7;
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;
static u32 g_rng_out_0, g_rng_out_1, g_rng_out_2, g_rng_out_3, g_rng_out_4, g_rng_out_5, g_rng_out_6, g_rng_out_7;
static u32 g_rng_out_8, g_rng_out_9, g_rng_out_10, g_rng_out_11, g_rng_out_12, g_rng_out_13, g_rng_out_14, g_rng_out_15;
#define ROTL16(v) (((v) << 16u) | ((v) >> 16u))
#define ROTL12(v) (((v) << 12u) | ((v) >> 20u))
#define ROTL8(v) (((v) << 8u) | ((v) >> 24u))
#define ROTL7(v) (((v) << 7u) | ((v) >> 25u))
#define CC_QR(a,b,c,d) do { \
(a)=(a)+(b); (d)=(d)^(a); (d)=ROTL16((d)); (c)=(c)+(d); (b)=(b)^(c); (b)=ROTL12((b)); \
(a)=(a)+(b); (d)=(d)^(a); (d)=ROTL8((d)); (c)=(c)+(d); (b)=(b)^(c); (b)=ROTL7((b)); } while (0)
#define CC_DR() do { \
CC_QR(x0,x4,x8,x12); CC_QR(x1,x5,x9,x13); CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15); \
CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13); CC_QR(x3,x4,x9,x14); } while (0)
LOCAL_NOINLINE void chacha20_rekey(void) {
u32 x0=0x61707865u, x1=0x3320646eu, x2=0x79622d32u, x3=0x6b206574u;
u32 x4=g_rng_root_0, x5=g_rng_root_1, x6=g_rng_root_2, x7=g_rng_root_3;
u32 x8=g_rng_root_4, x9=g_rng_root_5, x10=g_rng_root_6, x11=g_rng_root_7;
u32 x12=(u32)(g_rng_ctr_2), x13=(u32)(g_rng_ctr_2>>32u), x14=(u32)(g_rng_ctr_3), x15=(u32)(g_rng_ctr_3>>32u);
CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR();
g_rng_sub_0=x0; g_rng_sub_1=x1; g_rng_sub_2=x2; g_rng_sub_3=x3;
g_rng_sub_4=x12; g_rng_sub_5=x13; g_rng_sub_6=x14; g_rng_sub_7=x15;
}
LOCAL_NOINLINE void chacha20_init_coins(u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
g_rng_ctr_0=0ULL; g_rng_ctr_1=0ULL; g_rng_ctr_2=0ULL; g_rng_ctr_3=0ULL;
g_rng_root_0=c0; g_rng_root_1=c1; g_rng_root_2=c2; g_rng_root_3=c3;
g_rng_root_4=c4; g_rng_root_5=c5; g_rng_root_6=c6; g_rng_root_7=c7;
chacha20_rekey();
}
LOCAL_NOINLINE void chacha20_block_512(void) {
u64 c0=g_rng_ctr_0, c1=g_rng_ctr_1, c2=g_rng_ctr_2, c3=g_rng_ctr_3;
u64 n0=c0+1ULL, z0=(u64)(n0==0ULL);
u64 n1=c1+z0, z1=z0&(u64)(n1==0ULL);
u64 n2=c2+z1, z2=z1&(u64)(n2==0ULL);
u64 n3=c3+z2;
g_rng_ctr_0=n0; g_rng_ctr_1=n1; g_rng_ctr_2=n2; g_rng_ctr_3=n3;
const u32 st0=0x61707865u, st1=0x3320646eu, st2=0x79622d32u, st3=0x6b206574u;
u32 st4=g_rng_sub_0, st5=g_rng_sub_1, st6=g_rng_sub_2, st7=g_rng_sub_3;
u32 st8=g_rng_sub_4, st9=g_rng_sub_5, st10=g_rng_sub_6, st11=g_rng_sub_7;
u32 st12=(u32)(c0), st13=(u32)(c0>>32u), st14=(u32)(c1), st15=(u32)(c1>>32u);
u32 x0=st0, x1=st1, x2=st2, x3=st3, x4=st4, x5=st5, x6=st6, x7=st7;
u32 x8=st8, x9=st9, x10=st10, x11=st11, x12=st12, x13=st13, x14=st14, x15=st15;
CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR(); CC_DR();
g_rng_out_0=x0+st0; g_rng_out_1=x1+st1; g_rng_out_2=x2+st2; g_rng_out_3=x3+st3;
g_rng_out_4=x4+st4; g_rng_out_5=x5+st5; g_rng_out_6=x6+st6; g_rng_out_7=x7+st7;
g_rng_out_8=x8+st8; g_rng_out_9=x9+st9; g_rng_out_10=x10+st10; g_rng_out_11=x11+st11;
g_rng_out_12=x12+st12; g_rng_out_13=x13+st13; g_rng_out_14=x14+st14; g_rng_out_15=x15+st15;
if (z1) chacha20_rekey();
}
#undef CC_DR
#undef CC_QR
#undef ROTL16
#undef ROTL12
#undef ROTL8
#undef ROTL7
LOCAL_NOINLINE state8_t compress43_reg(state8_t cv, blk16_t blk) {
u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3],w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];
u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11],w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3],e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
#define R43_R(wi,ki) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wi),(ki))
#define R43_W(j,a_,b_,c_,ki) do { j=s1(a_)+b_+s0(c_)+j; R43_R(j,(ki)); } while(0)
R43_R(w0,SHA256_K_0); R43_R(w1,SHA256_K_1); R43_R(w2,SHA256_K_2); R43_R(w3,SHA256_K_3);
R43_R(w4,SHA256_K_4); R43_R(w5,SHA256_K_5); R43_R(w6,SHA256_K_6); R43_R(w7,SHA256_K_7);
R43_R(w8,SHA256_K_8); R43_R(w9,SHA256_K_9); R43_R(w10,SHA256_K_10); R43_R(w11,SHA256_K_11);
R43_R(w12,SHA256_K_12); R43_R(w13,SHA256_K_13); R43_R(w14,SHA256_K_14); R43_R(w15,SHA256_K_15);
R43_W(w0,w14,w9,w1,SHA256_K_16); R43_W(w1,w15,w10,w2,SHA256_K_17); R43_W(w2,w0,w11,w3,SHA256_K_18);
R43_W(w3,w1,w12,w4,SHA256_K_19); R43_W(w4,w2,w13,w5,SHA256_K_20); R43_W(w5,w3,w14,w6,SHA256_K_21);
R43_W(w6,w4,w15,w7,SHA256_K_22); R43_W(w7,w5,w0,w8,SHA256_K_23); R43_W(w8,w6,w1,w9,SHA256_K_24);
R43_W(w9,w7,w2,w10,SHA256_K_25); R43_W(w10,w8,w3,w11,SHA256_K_26); R43_W(w11,w9,w4,w12,SHA256_K_27);
R43_W(w12,w10,w5,w13,SHA256_K_28); R43_W(w13,w11,w6,w14,SHA256_K_29); R43_W(w14,w12,w7,w15,SHA256_K_30);
R43_W(w15,w13,w8,w0,SHA256_K_31); R43_W(w0,w14,w9,w1,SHA256_K_32); R43_W(w1,w15,w10,w2,SHA256_K_33);
R43_W(w2,w0,w11,w3,SHA256_K_34); R43_W(w3,w1,w12,w4,SHA256_K_35); R43_W(w4,w2,w13,w5,SHA256_K_36);
R43_W(w5,w3,w14,w6,SHA256_K_37); R43_W(w6,w4,w15,w7,SHA256_K_38); R43_W(w7,w5,w0,w8,SHA256_K_39);
R43_W(w8,w6,w1,w9,SHA256_K_40); R43_W(w9,w7,w2,w10,SHA256_K_41); R43_W(w10,w8,w3,w11,SHA256_K_42);
#undef R43_W
#undef R43_R
state8_t out;
out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
dst[2] = (u8)(v >> 8u); dst[3] = (u8)(v);
}
/* ==========================================================================================
 * APPENDIX D — PHASE 1: PER-OUTER CHACHA20-256-CTR (10/3) + BITSLICE-UNIFIED v6 + LO11_8PFX
 * ========================================================================================== */
typedef struct { u32 cEL13,cER13,cAL9,cAR9,EL12_cL,EL12_cR,ne15L,ne15R,bA8L,bA8R,a1110xL,a1110xR,AL10,AR10,EL14,ER14,rhs16; } r43v6_outer_t;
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
#define BOR3(bi,x,u)     ((bi)^(((x)^1u)&((u)^(bi))))
#define BOR3_K(u,cs,eb,k) (((u)&(cs))|(((eb)^1u)&(k)))
#define ADD3(a,b,x,c)    (((a)&(b))|((x)&(c)))
#define ADD3_K(a,cs,e,k) (((a)&(cs))|((e)&(k)))
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b^1u; }
ALWAYS_INLINE u32 bool_lfsr5(u32 x) { return ((x<<1u)&0x1Eu)|(((x>>4u)^(x>>2u))&1u); }
ALWAYS_INLINE u32 bool_eq5_1(u32 x) { return (x&1u)&~((x>>1u)|(x>>2u)|(x>>3u)|(x>>4u)); }
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x+1u)&0xFFFFu; }
ALWAYS_INLINE u32 bool_inc26(u32 x) { return (x+1u)&0x3FFFFFFu; }
ALWAYS_INLINE u32 bool_inc28(u32 x) { return (x+1u)&0xFFFFFFFu; }
ALWAYS_INLINE u32 bool_add_const32_k(u32 x, u32 K) { return x+K; }
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x, u32 y16) { return x+y16; }
ALWAYS_INLINE u32 bool_concat_hi16_lo16(u32 hi16, u32 lo16) { return hi16|lo16; }
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x); }
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x); }
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x); }
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x); }
ALWAYS_INLINE u32 bool_el16_from_er16(u32 er16) { return er16^0x80000200u; }
ALWAYS_INLINE u32 bool_s1_el16_from_er16(u32 s1_er16) { return s1_er16^0x42110048u; }
ALWAYS_INLINE u32 bool_pack_mid(u32 cs, u32 p, u32 q) { return (cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u); }
ALWAYS_INLINE u32 bool_pack_cx(u32 p, u32 q) { return ((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u); }
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd) { return ((pd>>12u)&0xFFFu)|(pd&0x3F000000u); }
ALWAYS_INLINE u32 bool_adv_q(u32 q) { return ((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u); }
ALWAYS_INLINE u32 bool_snap0_0(u32 w) { return ((w>>0u)&1u)?(w^0x00000001u):w; } ALWAYS_INLINE u32 bool_tog_0(u32 w) { return w^0x00000001u; }
ALWAYS_INLINE u32 bool_snap0_1(u32 w) { return ((w>>0u)&1u)?(w^0x00200015u):w; } ALWAYS_INLINE u32 bool_tog_1(u32 w) { return w^0x00200015u; }
ALWAYS_INLINE u32 bool_snap0_2(u32 w) { return ((w>>1u)&1u)?(w^0x00000002u):w; } ALWAYS_INLINE u32 bool_tog_2(u32 w) { return w^0x00000002u; }
ALWAYS_INLINE u32 bool_snap0_3(u32 w) { return ((w>>1u)&1u)?(w^0x00000002u):w; } ALWAYS_INLINE u32 bool_tog_3(u32 w) { return w^0x00000002u; }
ALWAYS_INLINE u32 bool_snap0_4(u32 w) { return ((w>>2u)&1u)?(w^0x00000004u):w; } ALWAYS_INLINE u32 bool_tog_4(u32 w) { return w^0x00000004u; }
ALWAYS_INLINE u32 bool_snap0_5(u32 w) { return ((w>>3u)&1u)?(w^0x00000008u):w; } ALWAYS_INLINE u32 bool_tog_5(u32 w) { return w^0x00000008u; }
ALWAYS_INLINE u32 bool_snap0_6(u32 w) { return ((w>>3u)&1u)?(w^0x00000008u):w; } ALWAYS_INLINE u32 bool_tog_6(u32 w) { return w^0x00000008u; }
ALWAYS_INLINE u32 bool_snap0_7(u32 w) { return ((w>>5u)&1u)?(w^0x00000020u):w; } ALWAYS_INLINE u32 bool_tog_7(u32 w) { return w^0x00000020u; }
ALWAYS_INLINE u32 bool_snap0_8(u32 w) { return ((w>>6u)&1u)?(w^0x00000040u):w; } ALWAYS_INLINE u32 bool_tog_8(u32 w) { return w^0x00000040u; }
ALWAYS_INLINE u32 bool_snap0_9(u32 w) { return ((w>>6u)&1u)?(w^0x00811040u):w; } ALWAYS_INLINE u32 bool_tog_9(u32 w) { return w^0x00811040u; }
ALWAYS_INLINE u32 bool_snap0_10(u32 w) { return ((w>>7u)&1u)?(w^0x00000080u):w; } ALWAYS_INLINE u32 bool_tog_10(u32 w) { return w^0x00000080u; }
ALWAYS_INLINE u32 bool_snap0_11(u32 w) { return ((w>>8u)&1u)?(w^0x20100100u):w; } ALWAYS_INLINE u32 bool_tog_11(u32 w) { return w^0x20100100u; }
ALWAYS_INLINE u32 bool_snap0_12(u32 w) { return ((w>>9u)&1u)?(w^0x00000200u):w; } ALWAYS_INLINE u32 bool_tog_12(u32 w) { return w^0x00000200u; }
ALWAYS_INLINE u32 bool_snap0_13(u32 w) { return ((w>>10u)&1u)?(w^0x2a000400u):w; } ALWAYS_INLINE u32 bool_tog_13(u32 w) { return w^0x2a000400u; }
ALWAYS_INLINE u32 bool_snap0_14(u32 w) { return ((w>>10u)&1u)?(w^0x80084400u):w; } ALWAYS_INLINE u32 bool_tog_14(u32 w) { return w^0x80084400u; }
ALWAYS_INLINE u32 bool_snap0_15(u32 w) { return ((w>>11u)&1u)?(w^0x00000800u):w; } ALWAYS_INLINE u32 bool_tog_15(u32 w) { return w^0x00000800u; }
ALWAYS_INLINE u32 bool_snap0_16(u32 w) { return ((w>>12u)&1u)?(w^0x00801000u):w; } ALWAYS_INLINE u32 bool_tog_16(u32 w) { return w^0x00801000u; }
ALWAYS_INLINE u32 bool_snap0_17(u32 w) { return ((w>>13u)&1u)?(w^0x00002000u):w; } ALWAYS_INLINE u32 bool_tog_17(u32 w) { return w^0x00002000u; }
ALWAYS_INLINE u32 bool_snap0_18(u32 w) { return ((w>>13u)&1u)?(w^0x10002000u):w; } ALWAYS_INLINE u32 bool_tog_18(u32 w) { return w^0x10002000u; }
ALWAYS_INLINE u32 bool_snap0_19(u32 w) { return ((w>>16u)&1u)?(w^0x00010000u):w; } ALWAYS_INLINE u32 bool_tog_19(u32 w) { return w^0x00010000u; }
ALWAYS_INLINE u32 bool_snap0_20(u32 w) { return ((w>>17u)&1u)?(w^0x00020000u):w; } ALWAYS_INLINE u32 bool_tog_20(u32 w) { return w^0x00020000u; }
ALWAYS_INLINE u32 bool_snap0_21(u32 w) { return ((w>>18u)&1u)?(w^0x00040000u):w; } ALWAYS_INLINE u32 bool_tog_21(u32 w) { return w^0x00040000u; }
ALWAYS_INLINE u32 bool_snap0_22(u32 w) { return ((w>>21u)&1u)?(w^0x00200000u):w; } ALWAYS_INLINE u32 bool_tog_22(u32 w) { return w^0x00200000u; }
ALWAYS_INLINE u32 bool_snap0_23(u32 w) { return ((w>>22u)&1u)?(w^0x00400000u):w; } ALWAYS_INLINE u32 bool_tog_23(u32 w) { return w^0x00400000u; }
ALWAYS_INLINE u32 bool_snap0_24(u32 w) { return ((w>>24u)&1u)?(w^0x05000000u):w; } ALWAYS_INLINE u32 bool_tog_24(u32 w) { return w^0x05000000u; }
ALWAYS_INLINE u32 bool_snap0_25(u32 w) { return ((w>>27u)&1u)?(w^0x88000000u):w; } ALWAYS_INLINE u32 bool_tog_25(u32 w) { return w^0x88000000u; }
ALWAYS_INLINE u32 bool_snap0_26(u32 w) { return ((w>>28u)&1u)?(w^0x10000000u):w; } ALWAYS_INLINE u32 bool_tog_26(u32 w) { return w^0x10000000u; }
ALWAYS_INLINE u32 bool_snap0_27(u32 w) { return ((w>>30u)&1u)?(w^0x40000000u):w; } ALWAYS_INLINE u32 bool_tog_27(u32 w) { return w^0x40000000u; }
ALWAYS_INLINE u32 pre17_chk_core(u32 u,u32 c0,u32 c1,u32 c2,u32 c3,u32 nL,u32 nR,u32 e4,u32 e5,u32 axL,u32 axR,u32 ar10,u32 al10,u32 er14,u32 el14,u32 cs){u32 x0=c0^((cs>>0u)&1u),x1=c1^((cs>>1u)&1u),x2=c2^((cs>>2u)&1u),x3=c3^((cs>>3u)&1u);u32 e13L=x0^u,e13R=x1^u,a9L=x2^u,a9R=x3^u,aeL=nL&e13L,aeR=nR&e13R;u32 x4=e4^((cs>>4u)&1u),x5=e5^((cs>>5u)&1u),ebL=x4^aeL,ebR=x5^aeR,xaL=axL&a9L,xaR=axR&a9R;return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar10&a9R)<<6u)|((ar10^a9R)<<7u)|((al10&a9L)<<8u)|((al10^a9L)<<9u)|((er14&e13R)<<10u)|((el14&e13L)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 pre17_dual_core(u32 c0,u32 c1,u32 c2,u32 c3,u32 nL,u32 nR,u32 e4,u32 e5,u32 axL,u32 axR,u32 ar10,u32 al10,u32 er14,u32 el14,u32 cs){u32 x0=c0^((cs>>0u)&1u),x1=c1^((cs>>1u)&1u),x2=c2^((cs>>2u)&1u),x3=c3^((cs>>3u)&1u);u32 aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;u32 x4=e4^((cs>>4u)&1u),x5=e5^((cs>>5u)&1u),ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;u32 xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR,mRx0=ar10^x3,mLx0=al10^x2;u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar10&x3)<<6u)|(mRx0<<7u)|((al10&x2)<<8u)|(mLx0<<9u)|((er14&x1)<<10u)|((el14&x0)<<11u);u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar10&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al10&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er14&(x1^1u))<<10u)|((el14&(x0^1u))<<11u);return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 post16_chk1_core(u32 u,u32 b8L,u32 b8R,u32 er14,u32 el14,u32 rh,u32 cs,u32 p){u32 k6=u^((cs>>6u)&1u),k7=u^((cs>>7u)&1u),eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=b8L^((cs>>8u)&1u),k8R=b8R^((cs>>10u)&1u),tL=eL^k8L,tR=eR^k8R;u32 x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((er14^1u)&eR),chL=((p>>11u)&1u)^((el14^1u)&eL);u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(rh^1u),bok=(((cs>>12u)&1u)^s1_)^1u;return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 post16_dpk_core(u32 b8L,u32 b8R,u32 er14,u32 el14,u32 rh,u32 cs,u32 p){u32 k6=(cs>>6u)&1u,k7=(cs>>7u)&1u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;u32 k8L=b8L^((cs>>8u)&1u),k8R=b8R^((cs>>10u)&1u),tL=eL^k8L,tR=eR^k8R;u32 x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL);u32 chR=((p>>10u)&1u)^((er14^1u)&eR),chL=((p>>11u)&1u)^((el14^1u)&eL);u32 s1_=majR^chL^(majL^1u)^(chR^1u)^(rh^1u),bok0=(((cs>>12u)&1u)^s1_)^1u,bok1=bok0^(mRx^mLx^er14^el14);u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er14^1u))<<6u)|((chL^(el14^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 post16_qctx_core(u32 b8L,u32 b8R,u32 er14,u32 el14,u32 rh,u32 cs,u32 pd){u32 k8L=b8L^((cs>>8u)&1u),k8R=b8R^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^rh,df=(((pd>>7u)&1u)^((pd>>9u)&1u))^(er14^el14);return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(df<<3u);}
ALWAYS_INLINE u32 post16_dualq_core(u32 er14,u32 el14,u32 cs,u32 p,u32 ctx){u32 k6=(cs>>6u)&1u,k7=(cs>>7u)&1u,k8L=ctx&1u,k8R=(ctx>>1u)&1u,k_rhs=(ctx>>2u)&1u,df=(ctx>>3u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,tR=eR^k8R;u32 x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL);u32 chR=((p>>10u)&1u)^((er14^1u)&eR),chL=((p>>11u)&1u)^((el14^1u)&eL);u32 bok0=k_rhs^(majR^chL^(majL^1u)^(chR^1u)),bok1=bok0^df;u32 q0=(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);u32 q1=((eL^1u)<<0u)|((eR^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er14^1u))<<6u)|((chL^(el14^1u))<<7u);return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 post16_p17ctx_core(u32 u,u32 b8L,u32 b8R,u32 rh,u32 cs){u32 k6=u^((cs>>6u)&1u),k7=u^((cs>>7u)&1u),k8L=b8L^((cs>>8u)&1u),k8R=b8R^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^rh;return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 post16_chk1p17_core(u32 er14,u32 el14,u32 cs,u32 p,u32 ctx){u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,tR=eR^k8R;u32 x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);u32 chR=((p>>10u)&1u)^((er14^1u)&eR),chL=((p>>11u)&1u)^((el14^1u)&eL),bok=k_rhs^(majR^chL^(majL^1u)^(chR^1u));return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 slice1_carry_core(u32 w17b,u32 w16b,u32 b8L,u32 b8R,u32 cm,u32 cx){u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,w17b),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,w17b),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,w17b),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,w17b);u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);u32 b6=BOR3_K(w16b,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(w16b,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);u32 b8=ADD3_K(b8L,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);u32 b10=ADD3_K(b8R,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;u32 ka=s0_|ncr|c0,kl=s0_&ncr&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,cc1=(c0_&km)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_pre17_chk_2(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>2u)&1u,(o.cEL13>>2u)&1u,(o.cER13>>2u)&1u,(o.cAL9>>2u)&1u,(o.cAR9>>2u)&1u,(o.ne15L>>2u)&1u,(o.ne15R>>2u)&1u,(o.EL12_cL>>2u)&1u,(o.EL12_cR>>2u)&1u,(o.a1110xL>>2u)&1u,(o.a1110xR>>2u)&1u,(o.AR10>>2u)&1u,(o.AL10>>2u)&1u,(o.ER14>>2u)&1u,(o.EL14>>2u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_4(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>4u)&1u,(o.cEL13>>4u)&1u,(o.cER13>>4u)&1u,(o.cAL9>>4u)&1u,(o.cAR9>>4u)&1u,(o.ne15L>>4u)&1u,(o.ne15R>>4u)&1u,(o.EL12_cL>>4u)&1u,(o.EL12_cR>>4u)&1u,(o.a1110xL>>4u)&1u,(o.a1110xR>>4u)&1u,(o.AR10>>4u)&1u,(o.AL10>>4u)&1u,(o.ER14>>4u)&1u,(o.EL14>>4u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_12(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>12u)&1u,(o.cEL13>>12u)&1u,(o.cER13>>12u)&1u,(o.cAL9>>12u)&1u,(o.cAR9>>12u)&1u,(o.ne15L>>12u)&1u,(o.ne15R>>12u)&1u,(o.EL12_cL>>12u)&1u,(o.EL12_cR>>12u)&1u,(o.a1110xL>>12u)&1u,(o.a1110xR>>12u)&1u,(o.AR10>>12u)&1u,(o.AL10>>12u)&1u,(o.ER14>>12u)&1u,(o.EL14>>12u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_14(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>14u)&1u,(o.cEL13>>14u)&1u,(o.cER13>>14u)&1u,(o.cAL9>>14u)&1u,(o.cAR9>>14u)&1u,(o.ne15L>>14u)&1u,(o.ne15R>>14u)&1u,(o.EL12_cL>>14u)&1u,(o.EL12_cR>>14u)&1u,(o.a1110xL>>14u)&1u,(o.a1110xR>>14u)&1u,(o.AR10>>14u)&1u,(o.AL10>>14u)&1u,(o.ER14>>14u)&1u,(o.EL14>>14u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_15(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>15u)&1u,(o.cEL13>>15u)&1u,(o.cER13>>15u)&1u,(o.cAL9>>15u)&1u,(o.cAR9>>15u)&1u,(o.ne15L>>15u)&1u,(o.ne15R>>15u)&1u,(o.EL12_cL>>15u)&1u,(o.EL12_cR>>15u)&1u,(o.a1110xL>>15u)&1u,(o.a1110xR>>15u)&1u,(o.AR10>>15u)&1u,(o.AL10>>15u)&1u,(o.ER14>>15u)&1u,(o.EL14>>15u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_16(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>16u)&1u,(o.cEL13>>16u)&1u,(o.cER13>>16u)&1u,(o.cAL9>>16u)&1u,(o.cAR9>>16u)&1u,(o.ne15L>>16u)&1u,(o.ne15R>>16u)&1u,(o.EL12_cL>>16u)&1u,(o.EL12_cR>>16u)&1u,(o.a1110xL>>16u)&1u,(o.a1110xR>>16u)&1u,(o.AR10>>16u)&1u,(o.AL10>>16u)&1u,(o.ER14>>16u)&1u,(o.EL14>>16u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_17(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>17u)&1u,(o.cEL13>>17u)&1u,(o.cER13>>17u)&1u,(o.cAL9>>17u)&1u,(o.cAR9>>17u)&1u,(o.ne15L>>17u)&1u,(o.ne15R>>17u)&1u,(o.EL12_cL>>17u)&1u,(o.EL12_cR>>17u)&1u,(o.a1110xL>>17u)&1u,(o.a1110xR>>17u)&1u,(o.AR10>>17u)&1u,(o.AL10>>17u)&1u,(o.ER14>>17u)&1u,(o.EL14>>17u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_19(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>19u)&1u,(o.cEL13>>19u)&1u,(o.cER13>>19u)&1u,(o.cAL9>>19u)&1u,(o.cAR9>>19u)&1u,(o.ne15L>>19u)&1u,(o.ne15R>>19u)&1u,(o.EL12_cL>>19u)&1u,(o.EL12_cR>>19u)&1u,(o.a1110xL>>19u)&1u,(o.a1110xR>>19u)&1u,(o.AR10>>19u)&1u,(o.AL10>>19u)&1u,(o.ER14>>19u)&1u,(o.EL14>>19u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_20(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>20u)&1u,(o.cEL13>>20u)&1u,(o.cER13>>20u)&1u,(o.cAL9>>20u)&1u,(o.cAR9>>20u)&1u,(o.ne15L>>20u)&1u,(o.ne15R>>20u)&1u,(o.EL12_cL>>20u)&1u,(o.EL12_cR>>20u)&1u,(o.a1110xL>>20u)&1u,(o.a1110xR>>20u)&1u,(o.AR10>>20u)&1u,(o.AL10>>20u)&1u,(o.ER14>>20u)&1u,(o.EL14>>20u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_21(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>21u)&1u,(o.cEL13>>21u)&1u,(o.cER13>>21u)&1u,(o.cAL9>>21u)&1u,(o.cAR9>>21u)&1u,(o.ne15L>>21u)&1u,(o.ne15R>>21u)&1u,(o.EL12_cL>>21u)&1u,(o.EL12_cR>>21u)&1u,(o.a1110xL>>21u)&1u,(o.a1110xR>>21u)&1u,(o.AR10>>21u)&1u,(o.AL10>>21u)&1u,(o.ER14>>21u)&1u,(o.EL14>>21u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_23(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>23u)&1u,(o.cEL13>>23u)&1u,(o.cER13>>23u)&1u,(o.cAL9>>23u)&1u,(o.cAR9>>23u)&1u,(o.ne15L>>23u)&1u,(o.ne15R>>23u)&1u,(o.EL12_cL>>23u)&1u,(o.EL12_cR>>23u)&1u,(o.a1110xL>>23u)&1u,(o.a1110xR>>23u)&1u,(o.AR10>>23u)&1u,(o.AL10>>23u)&1u,(o.ER14>>23u)&1u,(o.EL14>>23u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_25(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>25u)&1u,(o.cEL13>>25u)&1u,(o.cER13>>25u)&1u,(o.cAL9>>25u)&1u,(o.cAR9>>25u)&1u,(o.ne15L>>25u)&1u,(o.ne15R>>25u)&1u,(o.EL12_cL>>25u)&1u,(o.EL12_cR>>25u)&1u,(o.a1110xL>>25u)&1u,(o.a1110xR>>25u)&1u,(o.AR10>>25u)&1u,(o.AL10>>25u)&1u,(o.ER14>>25u)&1u,(o.EL14>>25u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_26(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>26u)&1u,(o.cEL13>>26u)&1u,(o.cER13>>26u)&1u,(o.cAL9>>26u)&1u,(o.cAR9>>26u)&1u,(o.ne15L>>26u)&1u,(o.ne15R>>26u)&1u,(o.EL12_cL>>26u)&1u,(o.EL12_cR>>26u)&1u,(o.a1110xL>>26u)&1u,(o.a1110xR>>26u)&1u,(o.AR10>>26u)&1u,(o.AL10>>26u)&1u,(o.ER14>>26u)&1u,(o.EL14>>26u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_27(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>27u)&1u,(o.cEL13>>27u)&1u,(o.cER13>>27u)&1u,(o.cAL9>>27u)&1u,(o.cAR9>>27u)&1u,(o.ne15L>>27u)&1u,(o.ne15R>>27u)&1u,(o.EL12_cL>>27u)&1u,(o.EL12_cR>>27u)&1u,(o.a1110xL>>27u)&1u,(o.a1110xR>>27u)&1u,(o.AR10>>27u)&1u,(o.AL10>>27u)&1u,(o.ER14>>27u)&1u,(o.EL14>>27u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_28(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>28u)&1u,(o.cEL13>>28u)&1u,(o.cER13>>28u)&1u,(o.cAL9>>28u)&1u,(o.cAR9>>28u)&1u,(o.ne15L>>28u)&1u,(o.ne15R>>28u)&1u,(o.EL12_cL>>28u)&1u,(o.EL12_cR>>28u)&1u,(o.a1110xL>>28u)&1u,(o.a1110xR>>28u)&1u,(o.AR10>>28u)&1u,(o.AL10>>28u)&1u,(o.ER14>>28u)&1u,(o.EL14>>28u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_29(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>29u)&1u,(o.cEL13>>29u)&1u,(o.cER13>>29u)&1u,(o.cAL9>>29u)&1u,(o.cAR9>>29u)&1u,(o.ne15L>>29u)&1u,(o.ne15R>>29u)&1u,(o.EL12_cL>>29u)&1u,(o.EL12_cR>>29u)&1u,(o.a1110xL>>29u)&1u,(o.a1110xR>>29u)&1u,(o.AR10>>29u)&1u,(o.AL10>>29u)&1u,(o.ER14>>29u)&1u,(o.EL14>>29u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_31(r43v6_outer_t o,u32 cs,u32 w17){return pre17_chk_core((w17>>31u)&1u,(o.cEL13>>31u)&1u,(o.cER13>>31u)&1u,(o.cAL9>>31u)&1u,(o.cAR9>>31u)&1u,(o.ne15L>>31u)&1u,(o.ne15R>>31u)&1u,(o.EL12_cL>>31u)&1u,(o.EL12_cR>>31u)&1u,(o.a1110xL>>31u)&1u,(o.a1110xR>>31u)&1u,(o.AR10>>31u)&1u,(o.AL10>>31u)&1u,(o.ER14>>31u)&1u,(o.EL14>>31u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_0(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>0u)&1u,(o.cER13>>0u)&1u,(o.cAL9>>0u)&1u,(o.cAR9>>0u)&1u,(o.ne15L>>0u)&1u,(o.ne15R>>0u)&1u,(o.EL12_cL>>0u)&1u,(o.EL12_cR>>0u)&1u,(o.a1110xL>>0u)&1u,(o.a1110xR>>0u)&1u,(o.AR10>>0u)&1u,(o.AL10>>0u)&1u,(o.ER14>>0u)&1u,(o.EL14>>0u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_1(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>1u)&1u,(o.cER13>>1u)&1u,(o.cAL9>>1u)&1u,(o.cAR9>>1u)&1u,(o.ne15L>>1u)&1u,(o.ne15R>>1u)&1u,(o.EL12_cL>>1u)&1u,(o.EL12_cR>>1u)&1u,(o.a1110xL>>1u)&1u,(o.a1110xR>>1u)&1u,(o.AR10>>1u)&1u,(o.AL10>>1u)&1u,(o.ER14>>1u)&1u,(o.EL14>>1u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_3(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>3u)&1u,(o.cER13>>3u)&1u,(o.cAL9>>3u)&1u,(o.cAR9>>3u)&1u,(o.ne15L>>3u)&1u,(o.ne15R>>3u)&1u,(o.EL12_cL>>3u)&1u,(o.EL12_cR>>3u)&1u,(o.a1110xL>>3u)&1u,(o.a1110xR>>3u)&1u,(o.AR10>>3u)&1u,(o.AL10>>3u)&1u,(o.ER14>>3u)&1u,(o.EL14>>3u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_5(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>5u)&1u,(o.cER13>>5u)&1u,(o.cAL9>>5u)&1u,(o.cAR9>>5u)&1u,(o.ne15L>>5u)&1u,(o.ne15R>>5u)&1u,(o.EL12_cL>>5u)&1u,(o.EL12_cR>>5u)&1u,(o.a1110xL>>5u)&1u,(o.a1110xR>>5u)&1u,(o.AR10>>5u)&1u,(o.AL10>>5u)&1u,(o.ER14>>5u)&1u,(o.EL14>>5u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_6(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>6u)&1u,(o.cER13>>6u)&1u,(o.cAL9>>6u)&1u,(o.cAR9>>6u)&1u,(o.ne15L>>6u)&1u,(o.ne15R>>6u)&1u,(o.EL12_cL>>6u)&1u,(o.EL12_cR>>6u)&1u,(o.a1110xL>>6u)&1u,(o.a1110xR>>6u)&1u,(o.AR10>>6u)&1u,(o.AL10>>6u)&1u,(o.ER14>>6u)&1u,(o.EL14>>6u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_7(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>7u)&1u,(o.cER13>>7u)&1u,(o.cAL9>>7u)&1u,(o.cAR9>>7u)&1u,(o.ne15L>>7u)&1u,(o.ne15R>>7u)&1u,(o.EL12_cL>>7u)&1u,(o.EL12_cR>>7u)&1u,(o.a1110xL>>7u)&1u,(o.a1110xR>>7u)&1u,(o.AR10>>7u)&1u,(o.AL10>>7u)&1u,(o.ER14>>7u)&1u,(o.EL14>>7u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_8(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>8u)&1u,(o.cER13>>8u)&1u,(o.cAL9>>8u)&1u,(o.cAR9>>8u)&1u,(o.ne15L>>8u)&1u,(o.ne15R>>8u)&1u,(o.EL12_cL>>8u)&1u,(o.EL12_cR>>8u)&1u,(o.a1110xL>>8u)&1u,(o.a1110xR>>8u)&1u,(o.AR10>>8u)&1u,(o.AL10>>8u)&1u,(o.ER14>>8u)&1u,(o.EL14>>8u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_9(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>9u)&1u,(o.cER13>>9u)&1u,(o.cAL9>>9u)&1u,(o.cAR9>>9u)&1u,(o.ne15L>>9u)&1u,(o.ne15R>>9u)&1u,(o.EL12_cL>>9u)&1u,(o.EL12_cR>>9u)&1u,(o.a1110xL>>9u)&1u,(o.a1110xR>>9u)&1u,(o.AR10>>9u)&1u,(o.AL10>>9u)&1u,(o.ER14>>9u)&1u,(o.EL14>>9u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_10(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>10u)&1u,(o.cER13>>10u)&1u,(o.cAL9>>10u)&1u,(o.cAR9>>10u)&1u,(o.ne15L>>10u)&1u,(o.ne15R>>10u)&1u,(o.EL12_cL>>10u)&1u,(o.EL12_cR>>10u)&1u,(o.a1110xL>>10u)&1u,(o.a1110xR>>10u)&1u,(o.AR10>>10u)&1u,(o.AL10>>10u)&1u,(o.ER14>>10u)&1u,(o.EL14>>10u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_11(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>11u)&1u,(o.cER13>>11u)&1u,(o.cAL9>>11u)&1u,(o.cAR9>>11u)&1u,(o.ne15L>>11u)&1u,(o.ne15R>>11u)&1u,(o.EL12_cL>>11u)&1u,(o.EL12_cR>>11u)&1u,(o.a1110xL>>11u)&1u,(o.a1110xR>>11u)&1u,(o.AR10>>11u)&1u,(o.AL10>>11u)&1u,(o.ER14>>11u)&1u,(o.EL14>>11u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_13(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>13u)&1u,(o.cER13>>13u)&1u,(o.cAL9>>13u)&1u,(o.cAR9>>13u)&1u,(o.ne15L>>13u)&1u,(o.ne15R>>13u)&1u,(o.EL12_cL>>13u)&1u,(o.EL12_cR>>13u)&1u,(o.a1110xL>>13u)&1u,(o.a1110xR>>13u)&1u,(o.AR10>>13u)&1u,(o.AL10>>13u)&1u,(o.ER14>>13u)&1u,(o.EL14>>13u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_18(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>18u)&1u,(o.cER13>>18u)&1u,(o.cAL9>>18u)&1u,(o.cAR9>>18u)&1u,(o.ne15L>>18u)&1u,(o.ne15R>>18u)&1u,(o.EL12_cL>>18u)&1u,(o.EL12_cR>>18u)&1u,(o.a1110xL>>18u)&1u,(o.a1110xR>>18u)&1u,(o.AR10>>18u)&1u,(o.AL10>>18u)&1u,(o.ER14>>18u)&1u,(o.EL14>>18u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_22(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>22u)&1u,(o.cER13>>22u)&1u,(o.cAL9>>22u)&1u,(o.cAR9>>22u)&1u,(o.ne15L>>22u)&1u,(o.ne15R>>22u)&1u,(o.EL12_cL>>22u)&1u,(o.EL12_cR>>22u)&1u,(o.a1110xL>>22u)&1u,(o.a1110xR>>22u)&1u,(o.AR10>>22u)&1u,(o.AL10>>22u)&1u,(o.ER14>>22u)&1u,(o.EL14>>22u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_24(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>24u)&1u,(o.cER13>>24u)&1u,(o.cAL9>>24u)&1u,(o.cAR9>>24u)&1u,(o.ne15L>>24u)&1u,(o.ne15R>>24u)&1u,(o.EL12_cL>>24u)&1u,(o.EL12_cR>>24u)&1u,(o.a1110xL>>24u)&1u,(o.a1110xR>>24u)&1u,(o.AR10>>24u)&1u,(o.AL10>>24u)&1u,(o.ER14>>24u)&1u,(o.EL14>>24u)&1u,cs);}
ALWAYS_INLINE u32 bool_pre17_chk_dual_30(r43v6_outer_t o,u32 cs){return pre17_dual_core((o.cEL13>>30u)&1u,(o.cER13>>30u)&1u,(o.cAL9>>30u)&1u,(o.cAR9>>30u)&1u,(o.ne15L>>30u)&1u,(o.ne15R>>30u)&1u,(o.EL12_cL>>30u)&1u,(o.EL12_cR>>30u)&1u,(o.a1110xL>>30u)&1u,(o.a1110xR>>30u)&1u,(o.AR10>>30u)&1u,(o.AL10>>30u)&1u,(o.ER14>>30u)&1u,(o.EL14>>30u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_4(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>4u)&1u,(o.bA8L>>4u)&1u,(o.bA8R>>4u)&1u,(o.ER14>>4u)&1u,(o.EL14>>4u)&1u,(o.rhs16>>4u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_14(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>14u)&1u,(o.bA8L>>14u)&1u,(o.bA8R>>14u)&1u,(o.ER14>>14u)&1u,(o.EL14>>14u)&1u,(o.rhs16>>14u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_15(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>15u)&1u,(o.bA8L>>15u)&1u,(o.bA8R>>15u)&1u,(o.ER14>>15u)&1u,(o.EL14>>15u)&1u,(o.rhs16>>15u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_19(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>19u)&1u,(o.bA8L>>19u)&1u,(o.bA8R>>19u)&1u,(o.ER14>>19u)&1u,(o.EL14>>19u)&1u,(o.rhs16>>19u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_20(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>20u)&1u,(o.bA8L>>20u)&1u,(o.bA8R>>20u)&1u,(o.ER14>>20u)&1u,(o.EL14>>20u)&1u,(o.rhs16>>20u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_23(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>23u)&1u,(o.bA8L>>23u)&1u,(o.bA8R>>23u)&1u,(o.ER14>>23u)&1u,(o.EL14>>23u)&1u,(o.rhs16>>23u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_25(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>25u)&1u,(o.bA8L>>25u)&1u,(o.bA8R>>25u)&1u,(o.ER14>>25u)&1u,(o.EL14>>25u)&1u,(o.rhs16>>25u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_26(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>26u)&1u,(o.bA8L>>26u)&1u,(o.bA8R>>26u)&1u,(o.ER14>>26u)&1u,(o.EL14>>26u)&1u,(o.rhs16>>26u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_29(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>29u)&1u,(o.bA8L>>29u)&1u,(o.bA8R>>29u)&1u,(o.ER14>>29u)&1u,(o.EL14>>29u)&1u,(o.rhs16>>29u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk1_31(r43v6_outer_t o,u32 cs,u32 p,u32 w16){return post16_chk1_core((w16>>31u)&1u,(o.bA8L>>31u)&1u,(o.bA8R>>31u)&1u,(o.ER14>>31u)&1u,(o.EL14>>31u)&1u,(o.rhs16>>31u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_2(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>2u)&1u,(o.bA8R>>2u)&1u,(o.ER14>>2u)&1u,(o.EL14>>2u)&1u,(o.rhs16>>2u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_12(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>12u)&1u,(o.bA8R>>12u)&1u,(o.ER14>>12u)&1u,(o.EL14>>12u)&1u,(o.rhs16>>12u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_16(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>16u)&1u,(o.bA8R>>16u)&1u,(o.ER14>>16u)&1u,(o.EL14>>16u)&1u,(o.rhs16>>16u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_17(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>17u)&1u,(o.bA8R>>17u)&1u,(o.ER14>>17u)&1u,(o.EL14>>17u)&1u,(o.rhs16>>17u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_21(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>21u)&1u,(o.bA8R>>21u)&1u,(o.ER14>>21u)&1u,(o.EL14>>21u)&1u,(o.rhs16>>21u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_27(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>27u)&1u,(o.bA8R>>27u)&1u,(o.ER14>>27u)&1u,(o.EL14>>27u)&1u,(o.rhs16>>27u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_chk_dual_pack_28(r43v6_outer_t o,u32 cs,u32 p){return post16_dpk_core((o.bA8L>>28u)&1u,(o.bA8R>>28u)&1u,(o.ER14>>28u)&1u,(o.EL14>>28u)&1u,(o.rhs16>>28u)&1u,cs,p);}
ALWAYS_INLINE u32 bool_post16_qctx_0(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>0u)&1u,(o.bA8R>>0u)&1u,(o.ER14>>0u)&1u,(o.EL14>>0u)&1u,(o.rhs16>>0u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_0(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>0u)&1u,(o.EL14>>0u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_qctx_1(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>1u)&1u,(o.bA8R>>1u)&1u,(o.ER14>>1u)&1u,(o.EL14>>1u)&1u,(o.rhs16>>1u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_1(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>1u)&1u,(o.EL14>>1u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_qctx_3(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>3u)&1u,(o.bA8R>>3u)&1u,(o.ER14>>3u)&1u,(o.EL14>>3u)&1u,(o.rhs16>>3u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_3(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>3u)&1u,(o.EL14>>3u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_qctx_6(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>6u)&1u,(o.bA8R>>6u)&1u,(o.ER14>>6u)&1u,(o.EL14>>6u)&1u,(o.rhs16>>6u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_6(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>6u)&1u,(o.EL14>>6u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_qctx_10(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>10u)&1u,(o.bA8R>>10u)&1u,(o.ER14>>10u)&1u,(o.EL14>>10u)&1u,(o.rhs16>>10u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_10(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>10u)&1u,(o.EL14>>10u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_qctx_13(r43v6_outer_t o,u32 cs,u32 pd){return post16_qctx_core((o.bA8L>>13u)&1u,(o.bA8R>>13u)&1u,(o.ER14>>13u)&1u,(o.EL14>>13u)&1u,(o.rhs16>>13u)&1u,cs,pd);}
ALWAYS_INLINE u32 bool_post16_chk_dual_q_13(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_dualq_core((o.ER14>>13u)&1u,(o.EL14>>13u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_5(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>5u)&1u,(o.bA8L>>5u)&1u,(o.bA8R>>5u)&1u,(o.rhs16>>5u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_5(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>5u)&1u,(o.EL14>>5u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_7(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>7u)&1u,(o.bA8L>>7u)&1u,(o.bA8R>>7u)&1u,(o.rhs16>>7u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_7(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>7u)&1u,(o.EL14>>7u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_8(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>8u)&1u,(o.bA8L>>8u)&1u,(o.bA8R>>8u)&1u,(o.rhs16>>8u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_8(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>8u)&1u,(o.EL14>>8u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_9(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>9u)&1u,(o.bA8L>>9u)&1u,(o.bA8R>>9u)&1u,(o.rhs16>>9u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_9(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>9u)&1u,(o.EL14>>9u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_11(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>11u)&1u,(o.bA8L>>11u)&1u,(o.bA8R>>11u)&1u,(o.rhs16>>11u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_11(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>11u)&1u,(o.EL14>>11u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_18(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>18u)&1u,(o.bA8L>>18u)&1u,(o.bA8R>>18u)&1u,(o.rhs16>>18u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_18(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>18u)&1u,(o.EL14>>18u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_22(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>22u)&1u,(o.bA8L>>22u)&1u,(o.bA8R>>22u)&1u,(o.rhs16>>22u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_22(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>22u)&1u,(o.EL14>>22u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_24(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>24u)&1u,(o.bA8L>>24u)&1u,(o.bA8R>>24u)&1u,(o.rhs16>>24u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_24(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>24u)&1u,(o.EL14>>24u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_post16_p17ctx_30(r43v6_outer_t o,u32 cs,u32 w16){return post16_p17ctx_core((w16>>30u)&1u,(o.bA8L>>30u)&1u,(o.bA8R>>30u)&1u,(o.rhs16>>30u)&1u,cs);}
ALWAYS_INLINE u32 bool_post16_chk1_p17_30(r43v6_outer_t o,u32 cs,u32 p,u32 ctx){return post16_chk1p17_core((o.ER14>>30u)&1u,(o.EL14>>30u)&1u,cs,p,ctx);}
ALWAYS_INLINE u32 bool_slice1_carry_0(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>0u)&1u,(w16>>0u)&1u,(o.bA8L>>0u)&1u,(o.bA8R>>0u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_1(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>1u)&1u,(w16>>1u)&1u,(o.bA8L>>1u)&1u,(o.bA8R>>1u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>2u)&1u,(w16>>2u)&1u,(o.bA8L>>2u)&1u,(o.bA8R>>2u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_3(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>3u)&1u,(w16>>3u)&1u,(o.bA8L>>3u)&1u,(o.bA8R>>3u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_4(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>4u)&1u,(w16>>4u)&1u,(o.bA8L>>4u)&1u,(o.bA8R>>4u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>5u)&1u,(w16>>5u)&1u,(o.bA8L>>5u)&1u,(o.bA8R>>5u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_6(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>6u)&1u,(w16>>6u)&1u,(o.bA8L>>6u)&1u,(o.bA8R>>6u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_7(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>7u)&1u,(w16>>7u)&1u,(o.bA8L>>7u)&1u,(o.bA8R>>7u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>8u)&1u,(w16>>8u)&1u,(o.bA8L>>8u)&1u,(o.bA8R>>8u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_9(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>9u)&1u,(w16>>9u)&1u,(o.bA8L>>9u)&1u,(o.bA8R>>9u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_10(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>10u)&1u,(w16>>10u)&1u,(o.bA8L>>10u)&1u,(o.bA8R>>10u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>11u)&1u,(w16>>11u)&1u,(o.bA8L>>11u)&1u,(o.bA8R>>11u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_12(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>12u)&1u,(w16>>12u)&1u,(o.bA8L>>12u)&1u,(o.bA8R>>12u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_13(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>13u)&1u,(w16>>13u)&1u,(o.bA8L>>13u)&1u,(o.bA8R>>13u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>14u)&1u,(w16>>14u)&1u,(o.bA8L>>14u)&1u,(o.bA8R>>14u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_15(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>15u)&1u,(w16>>15u)&1u,(o.bA8L>>15u)&1u,(o.bA8R>>15u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_16(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>16u)&1u,(w16>>16u)&1u,(o.bA8L>>16u)&1u,(o.bA8R>>16u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>17u)&1u,(w16>>17u)&1u,(o.bA8L>>17u)&1u,(o.bA8R>>17u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_18(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>18u)&1u,(w16>>18u)&1u,(o.bA8L>>18u)&1u,(o.bA8R>>18u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_19(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>19u)&1u,(w16>>19u)&1u,(o.bA8L>>19u)&1u,(o.bA8R>>19u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>20u)&1u,(w16>>20u)&1u,(o.bA8L>>20u)&1u,(o.bA8R>>20u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_21(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>21u)&1u,(w16>>21u)&1u,(o.bA8L>>21u)&1u,(o.bA8R>>21u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_22(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>22u)&1u,(w16>>22u)&1u,(o.bA8L>>22u)&1u,(o.bA8R>>22u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>23u)&1u,(w16>>23u)&1u,(o.bA8L>>23u)&1u,(o.bA8R>>23u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_24(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>24u)&1u,(w16>>24u)&1u,(o.bA8L>>24u)&1u,(o.bA8R>>24u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_25(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>25u)&1u,(w16>>25u)&1u,(o.bA8L>>25u)&1u,(o.bA8R>>25u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>26u)&1u,(w16>>26u)&1u,(o.bA8L>>26u)&1u,(o.bA8R>>26u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_27(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>27u)&1u,(w16>>27u)&1u,(o.bA8L>>27u)&1u,(o.bA8R>>27u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_28(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>28u)&1u,(w16>>28u)&1u,(o.bA8L>>28u)&1u,(o.bA8R>>28u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>29u)&1u,(w16>>29u)&1u,(o.bA8L>>29u)&1u,(o.bA8R>>29u)&1u,cm,cx);}
ALWAYS_INLINE u32 bool_slice1_carry_30(r43v6_outer_t o,u32 cm,u32 cx,u32 w16,u32 w17){return slice1_carry_core((w17>>30u)&1u,(w16>>30u)&1u,(o.bA8L>>30u)&1u,(o.bA8R>>30u)&1u,cm,cx);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
#define LO11_S(b,pid,qid,iv,op) do { \
u32 _d0=(c0_##b^p##qid##_b0)iv,_d1=(c1_##b^p##qid##_b1)iv,_d2=(c2_##b^p##qid##_b2)iv,_d3=(c3_##b^p##qid##_b3)iv; \
u32 _mR=mb##b^(mx##b&_d0),_mL=lb##b^(lx##b&_d1),_cR=rb##b^(re##b&_d2),_cL=cb##b^(le##b&_d3); \
u32 _x0=_mR^_cL,_s0=_x0^(_mL^1u),_t=_s0^(_cR^1u),_u=_t^(rh##b^1u),_ok=p##qid##_ok&((p##qid##_c0^_u)^1u); \
u32 _b0=(c0_##b^1u)op p##qid##_b0,_b1=(c1_##b^1u)op p##qid##_b1,_b2=(c2_##b^1u)op p##qid##_b2,_b3=(c3_##b^1u)op p##qid##_b3; \
u32 _g0=(_mR&_cL)|(_x0&(_mL^1u)),_g1=(_s0&(_cR^1u))|(_t&(rh##b^1u)),_x1=_g0^_g1,_sc=_x1^p##qid##_c0,_cc2=(_g0&_g1)|(_x1&p##qid##_c0); \
u32 _c0=p##qid##_c1^_sc,_h1=p##qid##_c1&_sc,_u2=p##qid##_c2|_h1,_c1=_u2^_cc2,_c2=_u2&_cc2; \
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2; } while(0)
#define LO11_E(pid,iv) do { \
u32 _d0=(c0_10^p##pid##_b0)iv,_d1=(c1_10^p##pid##_b1)iv,_d2=(c2_10^p##pid##_b2)iv,_d3=(c3_10^p##pid##_b3)iv; \
u32 _mR=mb10^(mx10&_d0),_mL=lb10^(lx10&_d1),_cR=rb10^(re10&_d2),_cL=cb10^(le10&_d3); \
u32 _u=(((_mR^_cL)^(_mL^1u))^(_cR^1u))^(rh10^1u); p##pid##_ok=p##pid##_ok&((p##pid##_c0^_u)^1u); } while(0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,^0u,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,^1u,|)
#define LO11_E1(pid) LO11_E(pid,^1u)
ALWAYS_INLINE u32 bool_chk_f15_lo11_8pfx(u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 mar_b,u32 mar_x,u32 mal_b,u32 mal_x,u32 cer_b,u32 cer_e,u32 cel_b,u32 cel_e,u32 rhs15) {
u32 c0_0=(ca1>>0u)&1u,c1_0=(ca2>>0u)&1u,c2_0=(ce1>>0u)&1u,c3_0=(ce2>>0u)&1u,mb0=(mar_b>>0u)&1u,mx0=(mar_x>>0u)&1u,lb0=(mal_b>>0u)&1u,lx0=(mal_x>>0u)&1u,rb0=(cer_b>>0u)&1u,re0=(cer_e>>0u)&1u,cb0=(cel_b>>0u)&1u,le0=(cel_e>>0u)&1u,rh0=(rhs15>>0u)&1u;
u32 c0_1=(ca1>>1u)&1u,c1_1=(ca2>>1u)&1u,c2_1=(ce1>>1u)&1u,c3_1=(ce2>>1u)&1u,mb1=(mar_b>>1u)&1u,mx1=(mar_x>>1u)&1u,lb1=(mal_b>>1u)&1u,lx1=(mal_x>>1u)&1u,rb1=(cer_b>>1u)&1u,re1=(cer_e>>1u)&1u,cb1=(cel_b>>1u)&1u,le1=(cel_e>>1u)&1u,rh1=(rhs15>>1u)&1u;
u32 c0_2=(ca1>>2u)&1u,c1_2=(ca2>>2u)&1u,c2_2=(ce1>>2u)&1u,c3_2=(ce2>>2u)&1u,mb2=(mar_b>>2u)&1u,mx2=(mar_x>>2u)&1u,lb2=(mal_b>>2u)&1u,lx2=(mal_x>>2u)&1u,rb2=(cer_b>>2u)&1u,re2=(cer_e>>2u)&1u,cb2=(cel_b>>2u)&1u,le2=(cel_e>>2u)&1u,rh2=(rhs15>>2u)&1u;
u32 c0_3=(ca1>>3u)&1u,c1_3=(ca2>>3u)&1u,c2_3=(ce1>>3u)&1u,c3_3=(ce2>>3u)&1u,mb3=(mar_b>>3u)&1u,mx3=(mar_x>>3u)&1u,lb3=(mal_b>>3u)&1u,lx3=(mal_x>>3u)&1u,rb3=(cer_b>>3u)&1u,re3=(cer_e>>3u)&1u,cb3=(cel_b>>3u)&1u,le3=(cel_e>>3u)&1u,rh3=(rhs15>>3u)&1u;
u32 c0_4=(ca1>>4u)&1u,c1_4=(ca2>>4u)&1u,c2_4=(ce1>>4u)&1u,c3_4=(ce2>>4u)&1u,mb4=(mar_b>>4u)&1u,mx4=(mar_x>>4u)&1u,lb4=(mal_b>>4u)&1u,lx4=(mal_x>>4u)&1u,rb4=(cer_b>>4u)&1u,re4=(cer_e>>4u)&1u,cb4=(cel_b>>4u)&1u,le4=(cel_e>>4u)&1u,rh4=(rhs15>>4u)&1u;
u32 c0_5=(ca1>>5u)&1u,c1_5=(ca2>>5u)&1u,c2_5=(ce1>>5u)&1u,c3_5=(ce2>>5u)&1u,mb5=(mar_b>>5u)&1u,mx5=(mar_x>>5u)&1u,lb5=(mal_b>>5u)&1u,lx5=(mal_x>>5u)&1u,rb5=(cer_b>>5u)&1u,re5=(cer_e>>5u)&1u,cb5=(cel_b>>5u)&1u,le5=(cel_e>>5u)&1u,rh5=(rhs15>>5u)&1u;
u32 c0_6=(ca1>>6u)&1u,c1_6=(ca2>>6u)&1u,c2_6=(ce1>>6u)&1u,c3_6=(ce2>>6u)&1u,mb6=(mar_b>>6u)&1u,mx6=(mar_x>>6u)&1u,lb6=(mal_b>>6u)&1u,lx6=(mal_x>>6u)&1u,rb6=(cer_b>>6u)&1u,re6=(cer_e>>6u)&1u,cb6=(cel_b>>6u)&1u,le6=(cel_e>>6u)&1u,rh6=(rhs15>>6u)&1u;
u32 c0_7=(ca1>>7u)&1u,c1_7=(ca2>>7u)&1u,c2_7=(ce1>>7u)&1u,c3_7=(ce2>>7u)&1u,mb7=(mar_b>>7u)&1u,mx7=(mar_x>>7u)&1u,lb7=(mal_b>>7u)&1u,lx7=(mal_x>>7u)&1u,rb7=(cer_b>>7u)&1u,re7=(cer_e>>7u)&1u,cb7=(cel_b>>7u)&1u,le7=(cel_e>>7u)&1u,rh7=(rhs15>>7u)&1u;
u32 c0_8=(ca1>>8u)&1u,c1_8=(ca2>>8u)&1u,c2_8=(ce1>>8u)&1u,c3_8=(ce2>>8u)&1u,mb8=(mar_b>>8u)&1u,mx8=(mar_x>>8u)&1u,lb8=(mal_b>>8u)&1u,lx8=(mal_x>>8u)&1u,rb8=(cer_b>>8u)&1u,re8=(cer_e>>8u)&1u,cb8=(cel_b>>8u)&1u,le8=(cel_e>>8u)&1u,rh8=(rhs15>>8u)&1u;
u32 c0_9=(ca1>>9u)&1u,c1_9=(ca2>>9u)&1u,c2_9=(ce1>>9u)&1u,c3_9=(ce2>>9u)&1u,mb9=(mar_b>>9u)&1u,mx9=(mar_x>>9u)&1u,lb9=(mal_b>>9u)&1u,lx9=(mal_x>>9u)&1u,rb9=(cer_b>>9u)&1u,re9=(cer_e>>9u)&1u,cb9=(cel_b>>9u)&1u,le9=(cel_e>>9u)&1u,rh9=(rhs15>>9u)&1u;
u32 c0_10=(ca1>>10u)&1u,c1_10=(ca2>>10u)&1u,c2_10=(ce1>>10u)&1u,c3_10=(ce2>>10u)&1u,mb10=(mar_b>>10u)&1u,mx10=(mar_x>>10u)&1u,lb10=(mal_b>>10u)&1u,lx10=(mal_x>>10u)&1u,rb10=(cer_b>>10u)&1u,re10=(cer_e>>10u)&1u,cb10=(cel_b>>10u)&1u,le10=(cel_e>>10u)&1u,rh10=(rhs15>>10u)&1u;
u32 p0_mR=mb0^(mx0&(c0_0^1u)),p0_mL=lb0^(lx0&(c1_0^1u)),p0_cR=rb0^(re0&(c2_0^1u)),p0_cL=cb0^(le0&(c3_0^1u));
u32 p0_x0=p0_mR^p0_cL,p0_s0=p0_x0^(p0_mL^1u),p0_t=p0_s0^(p0_cR^1u),p0_ok=p0_t^(rh0^1u);
u32 p0_g0=(p0_mR&p0_cL)|(p0_x0&(p0_mL^1u)),p0_g1=(p0_s0&(p0_cR^1u))|(p0_t&(rh0^1u)),p0_sc=(p0_g0^p0_g1)^1u,p0_cc2=p0_g0|p0_g1;
u32 p0_c0=p0_sc^1u,p0_c1=p0_sc^p0_cc2,p0_c2=p0_sc&p0_cc2,p0_b0=c0_0^1u,p0_b1=c1_0^1u,p0_b2=c2_0^1u,p0_b3=c3_0^1u;
u32 p1_mR=mb0^(mx0&c0_0),p1_mL=lb0^(lx0&c1_0),p1_cR=rb0^(re0&c2_0),p1_cL=cb0^(le0&c3_0);
u32 p1_x0=p1_mR^p1_cL,p1_s0=p1_x0^(p1_mL^1u),p1_t=p1_s0^(p1_cR^1u),p1_ok=p1_t^(rh0^1u);
u32 p1_g0=(p1_mR&p1_cL)|(p1_x0&(p1_mL^1u)),p1_g1=(p1_s0&(p1_cR^1u))|(p1_t&(rh0^1u)),p1_sc=(p1_g0^p1_g1)^1u,p1_cc2=p1_g0|p1_g1;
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
return (p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok); }
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E1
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
u32 ok = (((ds0_add(w, g_pre.dw13) + g_pre.dw12 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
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
LOCAL_NOINLINE void s3_clear_dp(void) { for (u32 idx=0u; idx<96u; idx++) { g_s3_dp[idx].v=0u; g_s3_valid[idx].v=0u; } }
LOCAL_NOINLINE void s3_dp_fwd_step(u32 b, u32 dch_u, u32 dwh, u32 s0lb, u32 s0rb) {
 u32 base=b<<3u, nbase=(b+1u)<<3u;
 for (u32 s=0u; s<8u; s++) {
  if (g_s3_dp[base|s].v) {
   u32 cw=(s>>2u)&1u, sr0=dwh+cw, su0=dch_u+(s&3u)+s0lb-(s0rb^(sr0&1u));
   if ((su0&1u)==0u) g_s3_dp[nbase|(((sr0>>1u)<<2u)|(((su0>>1u)-2u)&3u))].v=1u;
   u32 sr1=1u+dwh+cw, su1=dch_u+(s&3u)+(s0lb^1u)-(s0rb^(sr1&1u));
   if ((su1&1u)==0u) g_s3_dp[nbase|(((sr1>>1u)<<2u)|(((su1>>1u)-2u)&3u))].v=1u;
  }
 }
}
LOCAL_NOINLINE void s3_dp_bwd_step(u32 b, u32 dch_u, u32 dwh, u32 s0lb, u32 s0rb) {
 u32 base=b<<3u, nbase=(b+1u)<<3u;
 for (u32 s=0u; s<8u; s++) {
  if (g_s3_dp[base|s].v) {
   u32 cw=(s>>2u)&1u, sr0=dwh+cw, su0=dch_u+(s&3u)+s0lb-(s0rb^(sr0&1u));
   if ((su0&1u)==0u && g_s3_valid[nbase|(((sr0>>1u)<<2u)|(((su0>>1u)-2u)&3u))].v) g_s3_valid[base|s].v=1u;
   u32 sr1=1u+dwh+cw, su1=dch_u+(s&3u)+(s0lb^1u)-(s0rb^(sr1&1u));
   if ((su1&1u)==0u && g_s3_valid[nbase|(((sr1>>1u)<<2u)|(((su1>>1u)-2u)&3u))].v) g_s3_valid[base|s].v=1u;
  }
 }
}
static u32 g_s3_cR, g_s3_mR, g_s3_cL, g_s3_mL, g_s3_CER, g_s3_CEL, g_s3_dW, g_s3_K_tgt;
static u32 g_s3_tot_it, g_s3_tot_lv, g_s3_n_found, g_s3_out_cap;
LOCAL_NOINLINE void s3_scan_one_lo18(u32 lo, u32 dW_lo18) {
 u32 r_sum=lo+dW_lo18, r_lo18=r_sum&0x3FFFFu, cw18=r_sum>>18u;
 u32 cr_t=g_s3_cR^(g_s3_mR&(g_s3_CER-r_lo18)), cl_t=g_s3_cL^(g_s3_mL&(g_s3_CEL-lo));
 u32 wl7=lo>>7u, wl3=lo>>3u, wr7=r_lo18>>7u, wr3=r_lo18>>3u;
 for (u32 b=0u; b<11u; b++) {
  g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u)); g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u); g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);
  cr_t>>=1u; cl_t>>=1u; wl7>>=1u; wl3>>=1u; wr7>>=1u; wr3>>=1u;
 }
 s3_clear_dp();
 u32 init_s=(cw18<<2u)|2u; g_s3_dp[init_s].v=1u;
 for (u32 b=0u; b<11u; b++) {
  u32 chb=(u32)g_s3_chd[b].v, dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
  s3_dp_fwd_step(b,dch_u,(u32)g_s3_dw_hi[b].v,(u32)g_s3_s0L_b[b].v,(u32)g_s3_s0R_b[b].v);
 }
 for (u32 s=0u; s<8u; s++) g_s3_valid[88u|s].v=g_s3_dp[88u|s].v;
 for (u32 bk=0u; bk<11u; bk++) {
  u32 b=10u-bk, chb=(u32)g_s3_chd[b].v, dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
  s3_dp_bwd_step(b,dch_u,(u32)g_s3_dw_hi[b].v,(u32)g_s3_s0L_b[b].v,(u32)g_s3_s0R_b[b].v);
 }
 if (g_s3_valid[init_s].v) {
  u32 sp=0u; g_s3_stk_st[0].v=(u8)init_s; g_s3_stk_u[0].v=0u; g_s3_stk_acc[0].v=0u;
  for (; g_s3_tot_it<P1_S3_TOT_ITERS && sp<=11u && g_s3_tot_lv<P1_S3_TOT_LEAVES && g_s3_n_found<g_s3_out_cap; g_s3_tot_it++) {
   if (sp==11u) {
    g_s3_tot_lv++;
    u32 base=lo|((g_s3_stk_acc[11].v>>21u)<<18u), cR=g_s3_cR, mR=g_s3_mR, cL=g_s3_cL, mL=g_s3_mL, CER=g_s3_CER, CEL=g_s3_CEL, dW=g_s3_dW, Kt=g_s3_K_tgt;
#define S3_TRY_HI3(h3) do { u32 _w=base|((h3)<<29u), _r=_w+dW; if (((cR^(mR&(CER-_r)))-(cL^(mL&(CEL-_w)))+s0(_w)-s0(_r))==Kt && g_s3_n_found<g_s3_out_cap) g_s3_w9[g_s3_n_found++].v=_w; } while(0)
    S3_TRY_HI3(0u); S3_TRY_HI3(1u); S3_TRY_HI3(2u); S3_TRY_HI3(3u); S3_TRY_HI3(4u); S3_TRY_HI3(5u); S3_TRY_HI3(6u); S3_TRY_HI3(7u);
#undef S3_TRY_HI3
    sp--; continue;
   }
   u32 wb=(u32)g_s3_stk_u[sp].v; if (wb>=2u) { sp--; continue; }
   g_s3_stk_u[sp].v=(u8)(wb+1u);
   u32 b=sp, s=(u32)g_s3_stk_st[sp].v, cw=(s>>2u)&1u, sr=wb+(u32)g_s3_dw_hi[b].v+cw, chb=(u32)g_s3_chd[b].v;
   u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^(sr&1u));
   if ((sum_u&1u)==0u) {
    u32 ns=((sr>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);
    if (g_s3_valid[((b+1u)<<3u)|ns].v) { u32 pa=g_s3_stk_acc[sp].v; sp++; g_s3_stk_st[sp].v=(u8)ns; g_s3_stk_u[sp].v=0u; g_s3_stk_acc[sp].v=(pa>>1u)|(wb<<31u); }
   }
  }
 }
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, u32 out_cap) {
 g_s3_cR=ERa&ERb; g_s3_mR=~ERa; g_s3_cL=ELa&ELb; g_s3_mL=~ELa; g_s3_CER=CER; g_s3_CEL=CEL; g_s3_dW=dW; g_s3_K_tgt=K_tgt;
 g_s3_tot_it=0u; g_s3_tot_lv=0u; g_s3_n_found=0u; g_s3_out_cap=out_cap;
 u32 dW_lo18=dW&0x3FFFFu, dw_sh=dW>>18u, k_sh=K_tgt;
 for (u32 b=0u; b<11u; b++) { g_s3_dw_hi[b].v=(u8)(dw_sh&1u); g_s3_k_lo[b].v=(u8)(k_sh&1u); dw_sh>>=1u; k_sh>>=1u; }
 for (u32 step=0u; step<P1_S3_LO18_LIM && g_s3_tot_it<P1_S3_TOT_ITERS && g_s3_tot_lv<P1_S3_TOT_LEAVES && g_s3_n_found<out_cap; step++) s3_scan_one_lo18((step+start_lo)&0x3FFFFu, dW_lo18);
 return g_s3_n_found;
}
/* Iterative zero-varshift exact F_8(W[8]) solver: finds w8 with ds0_add(w8, dW8) == g_pre.tgt8 (0x8154c4a0, ZERO state eq!) */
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
LOCAL_NOINLINE u32 gf2_pivot_col(u32 cmask, u32 pr, u32 nr) {
 u32 piv=64u; for (u32 r=pr; r<nr; r++) { if ((g_gf2_a[r].v&cmask)!=0u && piv==64u) piv=r; }
 if (piv>=nr) return pr;
 u32 ta=g_gf2_a[pr].v; g_gf2_a[pr].v=g_gf2_a[piv].v; g_gf2_a[piv].v=ta;
 u8 tb=g_gf2_b[pr].v; g_gf2_b[pr].v=g_gf2_b[piv].v; g_gf2_b[piv].v=tb;
 u32 pa=g_gf2_a[pr].v; u8 pb=g_gf2_b[pr].v;
 for (u32 r=0u; r<nr; r++) { if (r!=pr && (g_gf2_a[r].v&cmask)!=0u) { g_gf2_a[r].v^=pa; g_gf2_b[r].v^=pb; } }
 g_gf2_pcol[pr].v=cmask; return pr+1u;
}
LOCAL_NOINLINE root1_t find_f8_r43(u32 dW8) {
 root1_t res; res.ok=0u; res.w=0u; res.cap_hit=0u; if (dW8==0u) return res;
 g_f8_sk0[0].v=0u; g_f8_sk1[0].v=0u; g_f8_sk2[0].v=0u; g_f8_sk3[0].v=1u; g_f8_sk4[0].v=0u; g_f8_sk5[0].v=0u; g_f8_sk6[0].v=0u; g_f8_sk7[0].v=1u;
 g_f8_sv0[0].v=0u; g_f8_sv1[0].v=0u; g_f8_sv2[0].v=0u; g_f8_sv3[0].v=0u; g_f8_sv4[0].v=0u; g_f8_sv5[0].v=0u; g_f8_sv6[0].v=0u; g_f8_sv7[0].v=0u;
 u32 top=1u, nodes=0u, gf2_cnt=0u;
 while (top>0u && nodes<P1_F8_MAX_NODES && gf2_cnt<P1_F8_MAX_GF2) {
  top--;
  u32 k0=g_f8_sk0[top].v,k1=g_f8_sk1[top].v,k2=g_f8_sk2[top].v,k3=g_f8_sk3[top].v,k4=g_f8_sk4[top].v,k5=g_f8_sk5[top].v,k6=g_f8_sk6[top].v,k7=g_f8_sk7[top].v;
  u32 v0=g_f8_sv0[top].v,v1=g_f8_sv1[top].v,v2=g_f8_sv2[top].v,v3=g_f8_sv3[top].v,v4=g_f8_sv4[top].v,v5=g_f8_sv5[top].v,v6=g_f8_sv6[top].v,v7=g_f8_sv7[top].v;
  u32 okp=1u, chg=1u;
  for (u32 pit=0u; pit<P1_F8_PROP_MAX && chg && okp; pit++) {
   chg=0u;
   if (!f8_add_const(&k0,&v0,&k1,&v1,&k2,&v2,&k3,&v3,dW8,&chg)) okp=0u;
   else if (!f8_add_const(&k4,&v4,&k5,&v5,&k6,&v6,&k7,&v7,g_pre.tgt8,&chg)) okp=0u;
   else if (!f8_lin_s0(&k0,&v0,&k4,&v4,&chg)) okp=0u;
   else if (!f8_lin_s0(&k1,&v1,&k5,&v5,&chg)) okp=0u;
   else if (!f8_lin_s0(&k2,&v2,&k6,&v6,&chg)) okp=0u;
  }
  if (!okp) continue;
  u32 unk_c=(~k3)&0xFFFFFFFEu, unk_u=(~k7)&0xFFFFFFFEu;
  if (unk_c!=0u || unk_u!=0u) {
   nodes++;
   if (top+2u<=64u) {
    u32 lb=(unk_c!=0u)?(unk_c&(0u-unk_c)):(unk_u&(0u-unk_u));
    u32 k3_1=(unk_c!=0u)?(k3|lb):k3, v3_1=(unk_c!=0u)?(v3|lb):v3, k7_1=(unk_c!=0u)?k7:(k7|lb), v7_1=(unk_c!=0u)?v7:(v7|lb);
    g_f8_sk0[top].v=k0; g_f8_sk1[top].v=k1; g_f8_sk2[top].v=k2; g_f8_sk3[top].v=k3_1; g_f8_sk4[top].v=k4; g_f8_sk5[top].v=k5; g_f8_sk6[top].v=k6; g_f8_sk7[top].v=k7_1;
    g_f8_sv0[top].v=v0; g_f8_sv1[top].v=v1; g_f8_sv2[top].v=v2; g_f8_sv3[top].v=v3_1; g_f8_sv4[top].v=v4; g_f8_sv5[top].v=v5; g_f8_sv6[top].v=v6; g_f8_sv7[top].v=v7_1; top++;
    u32 k3_0=(unk_c!=0u)?(k3|lb):k3, v3_0=(unk_c!=0u)?(v3&(~lb)):v3, k7_0=(unk_c!=0u)?k7:(k7|lb), v7_0=(unk_c!=0u)?v7:(v7&(~lb));
    g_f8_sk0[top].v=k0; g_f8_sk1[top].v=k1; g_f8_sk2[top].v=k2; g_f8_sk3[top].v=k3_0; g_f8_sk4[top].v=k4; g_f8_sk5[top].v=k5; g_f8_sk6[top].v=k6; g_f8_sk7[top].v=k7_0;
    g_f8_sv0[top].v=v0; g_f8_sv1[top].v=v1; g_f8_sv2[top].v=v2; g_f8_sv3[top].v=v3_0; g_f8_sv4[top].v=v4; g_f8_sv5[top].v=v5; g_f8_sv6[top].v=v6; g_f8_sv7[top].v=v7_0; top++;
   }
   continue;
  }
  gf2_cnt++; u32 nr=0u, rmask=1u;
  for (u32 b=0u; b<32u; b++) {
   if ((k0&rmask)!=0u && nr<64u) { g_gf2_a[nr].v=rmask; g_gf2_b[nr].v=(u8)(((v0&rmask)!=0u)?1u:0u); nr++; }
   u32 s0row=rl32_7(rmask)^rl32_18(rmask)^(rmask<<3u);
   if ((k4&rmask)!=0u && nr<64u) { g_gf2_a[nr].v=s0row; g_gf2_b[nr].v=(u8)(((v4&rmask)!=0u)?1u:0u); nr++; }
   rmask<<=1u;
  }
  u32 pr=0u, cmask=1u;
  for (u32 col=0u; col<32u; col++) { pr=gf2_pivot_col(cmask,pr,nr); cmask<<=1u; }
  u32 cons=1u; for (u32 r=pr; r<nr; r++) { if (g_gf2_b[r].v!=0u) cons=0u; }
  if (cons) {
   u32 w8=0u; for (u32 r=0u; r<pr; r++) { if (g_gf2_b[r].v!=0u) w8|=g_gf2_pcol[r].v; }
   if (ds0_add(w8,dW8)==g_pre.tgt8) { res.ok=1u; res.w=w8; return res; }
  }
 }
 if (top>0u) res.cap_hit=1u;
 return res;
}
/* Exact R=43 v2 Phase-1 core verifier (25b-CG + 2q-SG + dW[7]=0xffff7ce0, saves g_p1_L18_0..7!) */
LOCAL_NOINLINE u32 verify_phase1_core_r43(const u32 S8L[8], const u32 WL[16], const u32 WR[16], u32 w16_core, u32 w17_core) {
u32 L[8], R[8];
L[0]=S8L[0]; L[1]=S8L[1]; L[2]=S8L[2]; L[3]=S8L[3]; L[4]=S8L[4]; L[5]=S8L[5]; L[6]=S8L[6]; L[7]=S8L[7];
R[0]=S8L[0]+g_pre.dw7; R[1]=S8L[1]; R[2]=S8L[2]; R[3]=S8L[3]; R[4]=S8L[4]+g_pre.dw7; R[5]=S8L[5]; R[6]=S8L[6]; R[7]=S8L[7];
#define V43_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
} while (0)
V43_STEP(SHA256_K_8, WL[8], WR[8]); V43_STEP(SHA256_K_9, WL[9], WR[9]);
V43_STEP(SHA256_K_10, WL[10], WR[10]); V43_STEP(SHA256_K_11, WL[11], WR[11]);
V43_STEP(SHA256_K_12, WL[12], WR[12]); V43_STEP(SHA256_K_13, WL[13], WR[13]);
V43_STEP(SHA256_K_14, WL[14], WR[14]); V43_STEP(SHA256_K_15, WL[15], WR[15]);
V43_STEP(SHA256_K_16, w16_core, w16_core + g_pre.dw16);
V43_STEP(SHA256_K_17, w17_core, w17_core + g_pre.dw17);
g_p1_L18_0 = L[0]; g_p1_L18_1 = L[1]; g_p1_L18_2 = L[2]; g_p1_L18_3 = L[3];
g_p1_L18_4 = L[4]; g_p1_L18_5 = L[5]; g_p1_L18_6 = L[6]; g_p1_L18_7 = L[7];
V43_STEP(SHA256_K_18, g_pre.w18_l, g_pre.w18_l + g_pre.dw18);
V43_STEP(SHA256_K_19, g_pre.w19_ref, g_pre.w19_ref + B31_DK);
#undef V43_STEP
u32 bad = 0u;
bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
bad |= ((L[0] & g_pre.xa) ^ g_pre.ring_apm) | ((L[1] & g_pre.xa) ^ g_pre.ring_apm);
bad |= ((L[4] & g_pre.me4_2q) ^ g_pre.ve4_2q);
bad |= ((L[2] & g_pre.m_a19) ^ g_pre.a1_19) | ((R[2] & g_pre.m_a19) ^ g_pre.a2_19) | ((L[2] ^ R[2]) ^ g_pre.m_a19);
bad |= ((L[3] ^ R[3]) ^ B31_DK);
bad |= ((L[5] & g_pre.m_e20) ^ g_pre.e1_20) | ((R[5] & g_pre.m_e20) ^ g_pre.e2_20) | ((L[5] ^ R[5]) ^ g_pre.m_e20);
bad |= ((L[6] & g_pre.m_e19) ^ g_pre.e1_19) | ((R[6] & g_pre.m_e19) ^ g_pre.e2_19) | ((L[6] ^ R[6]) ^ g_pre.m_e19);
bad |= ((L[7] - R[7]) ^ g_pre.de18);
bad |= ((L[0] - g_pre.w19_ref) ^ g_pre.ring_ca) | ((L[4] - g_pre.w19_ref) ^ g_pre.ring_ce);
bad |= ((L[1] & g_pre.cg25_mask_u0) ^ g_pre.cg25_val_u0) | ((L[5] & g_pre.cg25_mask_u2) ^ g_pre.cg25_val_u2);
bad |= ((R[7] & g_pre.cg25_mask_u4) ^ g_pre.cg25_mask_u4);
if (bad != 0u) return 0u;
u32 w4 = 0x44444444u;
u32 w3 = g_pre.w19_ref - s1(w17_core) - WL[12] - s0(w4);
u32 w2 = g_pre.w18_l - s1(w16_core) - WL[11] - s0(w3);
u32 w1 = w17_core - s1(WL[15]) - WL[10] - s0(w2);
u32 w0 = w16_core - s1(WL[14]) - WL[9] - s0(w1);
u32 ML[30], MR[30];
ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3; ML[4]=w4; MR[4]=w4;
ML[5]=0x55555555u; MR[5]=0x55555555u; ML[6]=0x66666666u; MR[6]=0x66666666u;
ML[7]=g_pre.w7_wit; MR[7]=g_pre.w7_wit + g_pre.dw7;
ML[8]=WL[8]; MR[8]=WR[8]; ML[9]=WL[9]; MR[9]=WR[9]; ML[10]=WL[10]; MR[10]=WR[10];
ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
ML[16] = s1(ML[14]) + ML[9] + s0(ML[1]) + ML[0]; MR[16] = s1(MR[14]) + MR[9] + s0(MR[1]) + MR[0];
ML[17] = s1(ML[15]) + ML[10] + s0(ML[2]) + ML[1]; MR[17] = s1(MR[15]) + MR[10] + s0(MR[2]) + MR[1];
ML[18] = s1(ML[16]) + ML[11] + s0(ML[3]) + ML[2]; MR[18] = s1(MR[16]) + MR[11] + s0(MR[3]) + MR[2];
ML[19] = s1(ML[17]) + ML[12] + s0(ML[4]) + ML[3]; MR[19] = s1(MR[17]) + MR[12] + s0(MR[4]) + MR[3];
ML[20] = s1(ML[18]) + ML[13] + s0(ML[5]) + ML[4]; MR[20] = s1(MR[18]) + MR[13] + s0(MR[5]) + MR[4];
ML[21] = s1(ML[19]) + ML[14] + s0(ML[6]) + ML[5]; MR[21] = s1(MR[19]) + MR[14] + s0(MR[6]) + MR[5];
ML[22] = s1(ML[20]) + ML[15] + s0(ML[7]) + ML[6]; MR[22] = s1(MR[20]) + MR[15] + s0(MR[7]) + MR[6];
ML[23] = s1(ML[21]) + ML[16] + s0(ML[8]) + ML[7]; MR[23] = s1(MR[21]) + MR[16] + s0(MR[8]) + MR[7];
ML[24] = s1(ML[22]) + ML[17] + s0(ML[9]) + ML[8]; MR[24] = s1(MR[22]) + MR[17] + s0(MR[9]) + MR[8];
ML[25] = s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9]; MR[25] = s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
ML[26] = s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10]; MR[26] = s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
ML[27] = s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11]; MR[27] = s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
ML[28] = s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12]; MR[28] = s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
ML[29] = s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13]; MR[29] = s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
u32 sbad = 0u;
sbad |= ((MR[16] - ML[16]) ^ g_pre.dw16) & P1_FIBER_MASK;
sbad |= ((MR[17] - ML[17]) ^ g_pre.dw17) & P1_FIBER_MASK;
sbad |= ((MR[18] - ML[18]) ^ g_pre.dw18) & P1_FIBER_MASK;
sbad |= ((MR[19] - ML[19]) ^ B31_DK) & P1_FIBER_MASK;
sbad |= ((MR[20] - ML[20]) | (MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23])) & P1_FIBER_MASK;
sbad |= ((MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26]) | (MR[27] - ML[27])) & P1_FIBER_MASK;
sbad |= ((MR[28] - ML[28]) ^ B31_DK) & P1_FIBER_MASK;
sbad |= (MR[29] - ML[29]) & P1_FIBER_MASK;
u32 y15 = ds0_add(WL[15], g_pre.dw15) + g_pre.dw14;
u32 f15_ok = ((((y15 + g_pre.img_ds1_4) & P1_FIBER_MASK) == 0u) ||
(((y15 + g_pre.img_ds1_5) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
if (!f15_ok) sbad |= 1u;
sbad |= (ds0_add(w16_core, g_pre.dw16) + g_pre.dw15) & P1_FIBER_MASK;
sbad |= (ds0_add(w17_core, g_pre.dw17) + g_pre.dw16) & P1_FIBER_MASK;
sbad |= (ds1_add(w17_core, g_pre.dw17) + g_pre.dw12 - B31_DK) & P1_FIBER_MASK;
sbad |= (ds0_add(g_pre.w18_l, g_pre.dw18) + g_pre.dw17) & P1_FIBER_MASK;
sbad |= (ds0_add(g_pre.w19_ref, B31_DK) + g_pre.dw18) & P1_FIBER_MASK;
if (sbad != 0u) return 0u;
return 1u;
}
typedef struct { u32 n13,w14,AL7,AL6,AL8,AR8,EL12,ER12,EL11,ER11,EL10,ER10,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R,CE9_L,CE9_R,dW11,dW10,dW9,y12,y11,y10; } r13_scan_ctx_t;
static r13_scan_ctx_t g_r13_ctx;
typedef struct { u32 nw9,AL7,AL6,AL5,A4,EL7,E6,T1_8_L,CE5_L,w10,w11,w12,w13,w14,dW11,dW10,dW9; } f8_scan_ctx_t;
static f8_scan_ctx_t g_f8_ctx;
LOCAL_NOINLINE u32 phase1_insert_distinct_core(const u32 S8L[8], const u32 WL[16], const u32 WR[16], u32 w16_c, u32 w17_c) {
 if (g_ncores>=R43_MAX_CORES) return 0u;
 u32 t1_7=S8L[0]-S0(S8L[1])-MAJ(S8L[1],S8L[2],S8L[3]), a3=S8L[4]-t1_7;
 u32 t1_6=S8L[1]-S0(S8L[2])-MAJ(S8L[2],S8L[3],a3),     a2=S8L[5]-t1_6;
 u32 t1_5=S8L[2]-S0(S8L[3])-MAJ(S8L[3],a3,a2),         a1=S8L[6]-t1_5;
 u32 t1_4=S8L[3]-S0(a3)-MAJ(a3,a2,a1),                 a0=S8L[7]-t1_4;
 u32 t1_3=a3-S0(a2)-MAJ(a2,a1,a0);
 u32 c7=t1_7-S1(S8L[5])-CH(S8L[5],S8L[6],S8L[7])-SHA256_K_7-t1_3;
 u64 key=((u64)c7<<32u)|(u64)(WL[8]^w16_c);
 for (u32 ci=0u; ci<g_ncores; ci++) { if (g_c_KEY[ci].v==key) return 0u; }
 u32 slot=g_ncores;
 g_c_S8_0[slot].v=S8L[0]; g_c_S8_1[slot].v=S8L[1]; g_c_S8_2[slot].v=S8L[2]; g_c_S8_3[slot].v=S8L[3];
 g_c_S8_4[slot].v=S8L[4]; g_c_S8_5[slot].v=S8L[5]; g_c_S8_6[slot].v=S8L[6]; g_c_S8_7[slot].v=S8L[7];
 g_c_WL_8[slot].v=WL[8]; g_c_WL_9[slot].v=WL[9]; g_c_WL_10[slot].v=WL[10]; g_c_WL_11[slot].v=WL[11];
 g_c_WL_12[slot].v=WL[12]; g_c_WL_13[slot].v=WL[13]; g_c_WL_14[slot].v=WL[14]; g_c_WL_15[slot].v=WL[15];
 g_c_W16[slot].v=w16_c; g_c_W17[slot].v=w17_c;
 g_c_WR_8[slot].v=WR[8]; g_c_WR_9[slot].v=WR[9]; g_c_WR_10[slot].v=WR[10]; g_c_WR_11[slot].v=WR[11];
 g_c_C7[slot].v=c7; g_c_C7B[slot].v=c7-SHA256_IV_0; g_c_A0[slot].v=a0; g_c_A1MS0[slot].v=a1-S0(a0);
 g_c_W16B[slot].v=s1(WL[14])+WL[9]-w16_c;
 g_c_L18_0[slot].v=g_p1_L18_0; g_c_L18_1[slot].v=g_p1_L18_1; g_c_L18_2[slot].v=g_p1_L18_2; g_c_L18_3[slot].v=g_p1_L18_3;
 g_c_L18_4[slot].v=g_p1_L18_4; g_c_L18_5[slot].v=g_p1_L18_5; g_c_L18_6[slot].v=g_p1_L18_6; g_c_L18_7[slot].v=g_p1_L18_7;
 g_c_KEY[slot].v=key; g_ncores=slot+1u; return 1u;
}
LOCAL_NOINLINE u32 phase1_scan_f8_roots(void) {
 f15_surv_t sv=g_surv_f15; f8_scan_ctx_t f=g_f8_ctx;
 for (u32 j9=0u; j9<f.nw9 && g_win_n_f8<P1_CAP_F8; j9++) {
  u32 w9=g_s3_w9[j9].v, w9_R=w9+f.dW9, dW8=0u-g_pre.dw17-ds0_add(w9,f.dW9), E5=f.CE5_L-w9;
  g_win_n_f8++;
  root1_t r8=find_f8_r43(dW8); if (!r8.ok) continue;
  u32 w8=r8.w, w8_R=w8+dW8, E4=f.T1_8_L-S1(f.EL7)-CH(f.EL7,f.E6,E5)-SHA256_K_8-w8;
  u32 S8L[8]={f.AL7,f.AL6,f.AL5,f.A4,f.EL7,f.E6,E5,E4};
  u32 WL[16]={0u,0u,0u,0u,0u,0u,0u,g_pre.w7_wit,w8,w9,f.w10,f.w11,f.w12,f.w13,f.w14,sv.w15};
  u32 WR[16]={0u,0u,0u,0u,0u,0u,0u,g_pre.w7_wit+g_pre.dw7,w8_R,w9_R,f.w10+f.dW10,f.w11+f.dW11,f.w12+g_pre.dw12,f.w13+g_pre.dw13,f.w14+g_pre.dw14,sv.w15+g_pre.dw15};
  if (!verify_phase1_core_r43(S8L,WL,WR,sv.w16,sv.w17)) continue;
  if (phase1_insert_distinct_core(S8L,WL,WR,sv.w16,sv.w17)) return 1u;
 }
 return 0u;
}
LOCAL_NOINLINE u32 phase1_scan_r13_roots(void) {
 f15_surv_t sv=g_surv_f15; r13_scan_ctx_t c=g_r13_ctx;
 for (u32 i13=0u; i13<c.n13 && g_win_n_r12<P1_CAP_R12 && g_win_n_s3<P1_CAP_S3; i13++) {
  u32 w13=g_r13_buf[i13].v, EL9=c.CE9_L-w13, ER9=c.CE9_R-(w13+g_pre.dw13), AL5=EL9-c.T1_9_L, AR5=ER9-c.T1_9_R;
  if (AL5!=AR5) continue;
  u32 T1_8_L=c.AL8-S0(c.AL7)-MAJ(c.AL7,c.AL6,AL5), T1_8_R=c.AR8-S0(c.AL7)-MAJ(c.AL7,c.AL6,AL5);
  u32 CE8_L=sv.T1_12_L-S1(c.EL11)-CH(c.EL11,c.EL10,EL9)-SHA256_K_12, CE8_R=sv.T1_12_R-S1(c.ER11)-CH(c.ER11,c.ER10,ER9)-SHA256_K_12;
  if ((CE8_R-CE8_L-g_pre.dw12)!=(T1_8_R-T1_8_L)) continue;
  g_win_n_r12++;
  u32 rhs12=(c.T1_11_R-c.T1_11_L)-(S1(c.ER10)-S1(c.EL10))-c.dW11-g_pre.dw7;
  root1_t r12=find_rch_exact(c.ER10,ER9,c.EL10,EL9,CE8_R-g_pre.dw12,CE8_L,rhs12,g_pre.dw12,c.y12);
  if (!r12.ok) continue;
  u32 w12=r12.w, EL8=CE8_L-w12, ER8=CE8_R-(w12+g_pre.dw12), A4=EL8-T1_8_L;
  u32 CE7_L=c.T1_11_L-S1(c.EL10)-CH(c.EL10,EL9,EL8)-SHA256_K_11, CE7_R=c.T1_11_R-S1(c.ER10)-CH(c.ER10,ER9,ER8)-SHA256_K_11;
  if ((CE7_R-CE7_L-c.dW11)!=g_pre.dw7 || g_win_n_r11>=P1_CAP_R11) continue;
  g_win_n_r11++;
  u32 rhs11=(c.T1_10_R-c.T1_10_L)-(S1(ER9)-S1(EL9))-c.dW10;
  root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-c.dW11,CE7_L,rhs11,c.dW11,c.y11);
  if (!r11.ok) continue;
  u32 w11=r11.w, EL7=CE7_L-w11, ER7=CE7_R-(w11+c.dW11);
  if ((ER7-EL7)!=g_pre.dw7) continue;
  u32 CE6_L=c.T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10, CE6_R=c.T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
  if ((CE6_R-CE6_L)!=c.dW10 || g_win_n_r10>=P1_CAP_R10) continue;
  g_win_n_r10++;
  u32 rhs10=(c.T1_9_R-c.T1_9_L)-(S1(ER8)-S1(EL8))-c.dW9;
  root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-c.dW10,CE6_L,rhs10,c.dW10,c.y10);
  if (!r10.ok) continue;
  u32 w10=r10.w, E6=CE6_L-w10;
  u32 CE5_L=c.T1_9_L-S1(EL8)-CH(EL8,EL7,E6)-SHA256_K_9, CE5_R=c.T1_9_R-S1(ER8)-CH(ER8,ER7,E6)-SHA256_K_9;
  if ((CE5_R-CE5_L)!=c.dW9) continue;
  g_win_n_s3++;
  chacha20_block_512();
  u32 K8=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+g_pre.dw17;
  u32 nw9=scan_ch_s0_all(ER7,E6,EL7,E6,CE5_R,CE5_L,c.dW9,K8,g_rng_out_0,P1_S3_ROOT_CAP);
  g_f8_ctx.nw9=nw9; g_f8_ctx.AL7=c.AL7; g_f8_ctx.AL6=c.AL6; g_f8_ctx.AL5=AL5; g_f8_ctx.A4=A4;
  g_f8_ctx.EL7=EL7; g_f8_ctx.E6=E6; g_f8_ctx.T1_8_L=T1_8_L; g_f8_ctx.CE5_L=CE5_L;
  g_f8_ctx.w10=w10; g_f8_ctx.w11=w11; g_f8_ctx.w12=w12; g_f8_ctx.w13=w13; g_f8_ctx.w14=c.w14;
  g_f8_ctx.dW11=c.dW11; g_f8_ctx.dW10=c.dW10; g_f8_ctx.dW9=c.dW9;
  if (phase1_scan_f8_roots()) return 1u;
 }
 return 0u;
}
typedef struct { u32 AL8,AR8,AL7,AR7,EL12,ER12,EL11,ER11,T1_11_L,T1_11_R,T1_10_L,T1_10_R,CE10_L,CE10_R,dW11,dW10,y12,y11; } eq14_ctx_t;
static eq14_ctx_t g_eq14_ctx;
static u64 g_p1_n_f15=0ULL, g_win_eq14_iters=0ULL;
LOCAL_NOINLINE u32 phase1_process_w14(u32 w14) {
 f15_surv_t sv=g_surv_f15; eq14_ctx_t q=g_eq14_ctx;
 u32 dW9=g_pre.dw16-ds1_add(w14,g_pre.dw14), y10=0u-g_pre.dw18-dW9;
 u32 EL10=q.CE10_L-w14, ER10=q.CE10_R-(w14+g_pre.dw14), AL6=EL10-q.T1_10_L, AR6=ER10-q.T1_10_R;
 if (AL6!=AR6) return 0u;
 u32 T1_9_L=sv.AL9-S0(q.AL8)-MAJ(q.AL8,q.AL7,AL6), T1_9_R=sv.AR9-S0(q.AR8)-MAJ(q.AR8,q.AR7,AR6);
 u32 CE9_L=sv.T1_13_L-S1(q.EL12)-CH(q.EL12,q.EL11,EL10)-SHA256_K_13, CE9_R=sv.T1_13_R-S1(q.ER12)-CH(q.ER12,q.ER11,ER10)-SHA256_K_13;
 u32 rhs13=((q.AR8-q.AL8)-(S0(q.AR7)-S0(q.AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(q.ER11)-S1(q.EL11))-g_pre.dw12);
 lsbeq_t eq13={q.AR7,AR6,q.AL7,AL6,q.ER11,ER10,q.EL11,EL10,CE9_R-T1_9_R-g_pre.dw13,CE9_L-T1_9_L,CE9_R-g_pre.dw13,CE9_L,rhs13};
 if (!bitwave_lsb_exists_full(eq13)) return 0u;
 g_win_n_eq13++;
 u32 n13=extract_lsbeq_fiber_eq13(eq13,P1_OUT_CAP_R13,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
 g_r13_ctx.n13=n13; g_r13_ctx.w14=w14; g_r13_ctx.AL7=q.AL7; g_r13_ctx.AL6=AL6;
 g_r13_ctx.AL8=q.AL8; g_r13_ctx.AR8=q.AR8; g_r13_ctx.EL12=q.EL12; g_r13_ctx.ER12=q.ER12;
 g_r13_ctx.EL11=q.EL11; g_r13_ctx.ER11=q.ER11; g_r13_ctx.EL10=EL10; g_r13_ctx.ER10=ER10;
 g_r13_ctx.T1_11_L=q.T1_11_L; g_r13_ctx.T1_11_R=q.T1_11_R; g_r13_ctx.T1_10_L=q.T1_10_L; g_r13_ctx.T1_10_R=q.T1_10_R;
 g_r13_ctx.T1_9_L=T1_9_L; g_r13_ctx.T1_9_R=T1_9_R; g_r13_ctx.CE9_L=CE9_L; g_r13_ctx.CE9_R=CE9_R;
 g_r13_ctx.dW11=q.dW11; g_r13_ctx.dW10=q.dW10; g_r13_ctx.dW9=dW9; g_r13_ctx.y12=q.y12; g_r13_ctx.y11=q.y11; g_r13_ctx.y10=y10;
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
u32 sp = 0u, acc = 0u, vis = 0u, high_deg = 0u;
g_ext_stk_su[0].v = 2u;
for (u32 iter = 0u; iter < max_iters && g_win_eq14_iters < P1_WIN_CAP_EQ14_ITERS && sp <= 32u; iter++) {
g_win_eq14_iters++;
if (sp == 32u) {
if (vis >= d_max) { high_deg = 1u; break; }
vis++;
u32 w = 0u - acc;
if ((((ds0_add(w, g_pre.dw14) + g_pre.dw13) & P1_FIBER_MASK) == 0u)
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
 f15_surv_t sv=g_surv_f15;
 u32 EL12=sv.EL12_b-sv.w16, ER12=sv.ER12_b-sv.w16, AL8=EL12-sv.T1_12_L, AR8=ER12-sv.T1_12_R;
 u32 T1_11_L=sv.T1_11_Lb-MAJ(sv.AL10,sv.AL9,AL8), T1_11_R=sv.T1_11_Rb-MAJ(sv.AR10,sv.AR9,AR8);
 u32 CE11_L=sv.CE11_Lb-CH(sv.EL14,sv.EL13,EL12), CE11_R=sv.CE11_Rb-CH(sv.ER14,sv.ER13,ER12);
 u32 EL11=CE11_L-sv.w15, ER11=CE11_R-(sv.w15+g_pre.dw15), AL7=EL11-T1_11_L, AR7=ER11-T1_11_R;
 u32 T1_10_L=sv.AL10-S0(sv.AL9)-MAJ(sv.AL9,AL8,AL7), T1_10_R=sv.AR10-S0(sv.AR9)-MAJ(sv.AR9,AR8,AR7);
 u32 CE10_L=sv.T1_14_L-S1(sv.EL13)-CH(sv.EL13,EL12,EL11)-SHA256_K_14, CE10_R=sv.T1_14_R-S1(sv.ER13)-CH(sv.ER13,ER12,ER11)-SHA256_K_14;
 u32 rhs14=((sv.AR9-sv.AL9)-(S0(AR8)-S0(AL8)))-((sv.T1_13_R-sv.T1_13_L)-(S1(ER12)-S1(EL12))-g_pre.dw13);
 lsbeq_t eq14={AR8,AR7,AL8,AL7,ER12,ER11,EL12,EL11,CE10_R-T1_10_R-g_pre.dw14,CE10_L-T1_10_L,CE10_R-g_pre.dw14,CE10_L,rhs14};
 if (!bitwave_lsb_exists_full(eq14)) return 0u;
 u32 dW11=g_pre.dw18-ds1_add(sv.w16,g_pre.dw16), dW10=g_pre.dw17-ds1_add(sv.w15,g_pre.dw15);
 g_eq14_ctx.AL8=AL8; g_eq14_ctx.AR8=AR8; g_eq14_ctx.AL7=AL7; g_eq14_ctx.AR7=AR7;
 g_eq14_ctx.EL12=EL12; g_eq14_ctx.ER12=ER12; g_eq14_ctx.EL11=EL11; g_eq14_ctx.ER11=ER11;
 g_eq14_ctx.T1_11_L=T1_11_L; g_eq14_ctx.T1_11_R=T1_11_R; g_eq14_ctx.T1_10_L=T1_10_L; g_eq14_ctx.T1_10_R=T1_10_R;
 g_eq14_ctx.CE10_L=CE10_L; g_eq14_ctx.CE10_R=CE10_R;
 g_eq14_ctx.dW11=dW11; g_eq14_ctx.dW10=dW10; g_eq14_ctx.y12=0u-dW11; g_eq14_ctx.y11=B31_DK-dW10;
 return extract_lsbeq_fiber_eq14(eq14,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
}

static r43v6_outer_t g_p1_o;
static u32 g_p1_AL11, g_p1_AR11, g_p1_T1_15_L, g_p1_T1_15_R, g_p1_T1_14_L, g_p1_T1_14_R;
static u32 g_p1_T1_11_Lb, g_p1_T1_11_Rb, g_p1_CE11_Lb, g_p1_CE11_Rb;
static u32 g_win_emitted;
static u32 g_p1_q_lo, g_p1_p16_lo, g_p1_p17_lo, g_p1_ex1_lo;
static u32 g_p1_q_hi, g_p1_p16_hi, g_p1_p17_hi, g_p1_ex1_hi, g_p1_bat_eq16, g_p1_bat_f15_lo11;
static u32 g_f15_ca1,g_f15_ca2,g_f15_ce1,g_f15_ce2,g_f15_mar_b,g_f15_mar_x,g_f15_mal_b,g_f15_mal_x;
static u32 g_f15_cer_b,g_f15_cer_e,g_f15_cel_b,g_f15_cel_e,g_f15_rhs15;
static u32 g_f15_AL9,g_f15_AR9,g_f15_EL13,g_f15_ER13,g_f15_T1_12_L,g_f15_T1_12_R,g_f15_EL12_b,g_f15_ER12_b,g_f15_cw16,g_f15_cw17;
static u32 g_p1_cc_0,g_p1_cc_1,g_p1_cc_2,g_p1_cc_3,g_p1_cc_4,g_p1_cc_5,g_p1_cc_6,g_p1_cc_7,g_p1_cc_8,g_p1_cc_9,g_p1_cc_10,g_p1_cc_11,g_p1_cc_12,g_p1_cc_13,g_p1_cc_14,g_p1_cc_15;
static u32 g_p1_cc_16,g_p1_cc_17,g_p1_cc_18,g_p1_cc_19,g_p1_cc_20,g_p1_cc_21,g_p1_cc_22,g_p1_cc_23,g_p1_cc_24,g_p1_cc_25,g_p1_cc_26,g_p1_cc_27,g_p1_cc_28,g_p1_cc_29,g_p1_cc_30,g_p1_cc_31;
static u32 g_p1_cc_32,g_p1_cc_33,g_p1_cc_34,g_p1_cc_35,g_p1_cc_36,g_p1_cc_37,g_p1_cc_38,g_p1_cc_39,g_p1_cc_40,g_p1_cc_41,g_p1_cc_42,g_p1_cc_43,g_p1_cc_44,g_p1_cc_45,g_p1_cc_46,g_p1_cc_47;
static u32 g_in_A18, g_in_db, g_in_gb, g_in_hb, g_in_ER16, g_in_AL16;
ALWAYS_INLINE void bool_unpack_r43_outer_0(void) {
g_in_A18=g_pre.a18_fix|((g_p1_cc_0&0x1u)<<1u)|(((g_p1_cc_0>>1u)&0x1u)<<3u)|(((g_p1_cc_0>>2u)&0x1u)<<5u)|(((g_p1_cc_0>>3u)&0x1u)<<8u)|(((g_p1_cc_0>>4u)&0x1u)<<11u)|(((g_p1_cc_0>>5u)&0x7u)<<13u)|(((g_p1_cc_0>>8u)&0x1u)<<17u)|(((g_p1_cc_0>>9u)&0x1u)<<22u)|(((g_p1_cc_0>>10u)&0x1u)<<24u)|(((g_p1_cc_0>>11u)&0x1u)<<26u);
g_in_db=((g_p1_cc_0>>12u)&0x3fu)|(((g_p1_cc_0>>18u)&0x3u)<<7u)|(((g_p1_cc_0>>20u)&0xffu)<<10u)|(((g_p1_cc_0>>28u)&0x1u)<<19u)|(((g_p1_cc_0>>29u)&0x7u)<<21u)|((g_p1_cc_1&0x1u)<<24u)|(((g_p1_cc_1>>1u)&0x7u)<<26u)|(((g_p1_cc_1>>4u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_1>>6u)&0x3u)|(((g_p1_cc_1>>8u)&0x1u)<<3u)|(((g_p1_cc_1>>9u)&0x3u)<<5u)|(((g_p1_cc_1>>11u)&0x1u)<<8u)|(((g_p1_cc_1>>12u)&0x1u)<<11u)|(((g_p1_cc_1>>13u)&0x3u)<<14u)|(((g_p1_cc_1>>15u)&0x3u)<<17u)|(((g_p1_cc_1>>17u)&0x1u)<<20u)|(((g_p1_cc_1>>18u)&0x1u)<<22u)|(((g_p1_cc_1>>19u)&0xfu)<<24u)|(((g_p1_cc_1>>23u)&0x1u)<<29u)|(((g_p1_cc_1>>24u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_1>>25u)&0x7fu)|((g_p1_cc_2&0x3u)<<7u)|(((g_p1_cc_2>>2u)&0xffu)<<10u)|(((g_p1_cc_2>>10u)&0x3ffu)<<19u)|(((g_p1_cc_2>>20u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_2>>22u)&0x1ffu)|(((g_p1_cc_2>>31u)&0x1u)<<10u)|((g_p1_cc_3&0x7ffffu)<<11u)|(((g_p1_cc_3>>19u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_3>>20u)&0xfffu)|((g_p1_cc_4&0xfffffu)<<12u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_1(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_4>>20u)&0x1u)<<1u)|(((g_p1_cc_4>>21u)&0x1u)<<3u)|(((g_p1_cc_4>>22u)&0x1u)<<5u)|(((g_p1_cc_4>>23u)&0x1u)<<8u)|(((g_p1_cc_4>>24u)&0x1u)<<11u)|(((g_p1_cc_4>>25u)&0x7u)<<13u)|(((g_p1_cc_4>>28u)&0x1u)<<17u)|(((g_p1_cc_4>>29u)&0x1u)<<22u)|(((g_p1_cc_4>>30u)&0x1u)<<24u)|(((g_p1_cc_4>>31u)&0x1u)<<26u);
g_in_db=(g_p1_cc_5&0x3fu)|(((g_p1_cc_5>>6u)&0x3u)<<7u)|(((g_p1_cc_5>>8u)&0xffu)<<10u)|(((g_p1_cc_5>>16u)&0x1u)<<19u)|(((g_p1_cc_5>>17u)&0xfu)<<21u)|(((g_p1_cc_5>>21u)&0x7u)<<26u)|(((g_p1_cc_5>>24u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_5>>26u)&0x3u)|(((g_p1_cc_5>>28u)&0x1u)<<3u)|(((g_p1_cc_5>>29u)&0x3u)<<5u)|(((g_p1_cc_5>>31u)&0x1u)<<8u)|((g_p1_cc_6&0x1u)<<11u)|(((g_p1_cc_6>>1u)&0x3u)<<14u)|(((g_p1_cc_6>>3u)&0x3u)<<17u)|(((g_p1_cc_6>>5u)&0x1u)<<20u)|(((g_p1_cc_6>>6u)&0x1u)<<22u)|(((g_p1_cc_6>>7u)&0xfu)<<24u)|(((g_p1_cc_6>>11u)&0x1u)<<29u)|(((g_p1_cc_6>>12u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_6>>13u)&0x1ffu)|(((g_p1_cc_6>>22u)&0xffu)<<10u)|(((g_p1_cc_6>>30u)&0x3u)<<19u)|((g_p1_cc_7&0xffu)<<21u)|(((g_p1_cc_7>>8u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_7>>10u)&0x1ffu)|(((g_p1_cc_7>>19u)&0x1fffu)<<10u)|((g_p1_cc_8&0x7fu)<<23u)|(((g_p1_cc_8>>7u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_8>>8u)&0xffffffu)|((g_p1_cc_9&0xffu)<<24u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_2(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_9>>8u)&0x1u)<<1u)|(((g_p1_cc_9>>9u)&0x1u)<<3u)|(((g_p1_cc_9>>10u)&0x1u)<<5u)|(((g_p1_cc_9>>11u)&0x1u)<<8u)|(((g_p1_cc_9>>12u)&0x1u)<<11u)|(((g_p1_cc_9>>13u)&0x7u)<<13u)|(((g_p1_cc_9>>16u)&0x1u)<<17u)|(((g_p1_cc_9>>17u)&0x1u)<<22u)|(((g_p1_cc_9>>18u)&0x1u)<<24u)|(((g_p1_cc_9>>19u)&0x1u)<<26u);
g_in_db=((g_p1_cc_9>>20u)&0x3fu)|(((g_p1_cc_9>>26u)&0x3u)<<7u)|(((g_p1_cc_9>>28u)&0xfu)<<10u)|((g_p1_cc_10&0xfu)<<14u)|(((g_p1_cc_10>>4u)&0x1u)<<19u)|(((g_p1_cc_10>>5u)&0xfu)<<21u)|(((g_p1_cc_10>>9u)&0x7u)<<26u)|(((g_p1_cc_10>>12u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_10>>14u)&0x3u)|(((g_p1_cc_10>>16u)&0x1u)<<3u)|(((g_p1_cc_10>>17u)&0x3u)<<5u)|(((g_p1_cc_10>>19u)&0x1u)<<8u)|(((g_p1_cc_10>>20u)&0x1u)<<11u)|(((g_p1_cc_10>>21u)&0x3u)<<14u)|(((g_p1_cc_10>>23u)&0x3u)<<17u)|(((g_p1_cc_10>>25u)&0x1u)<<20u)|(((g_p1_cc_10>>26u)&0x1u)<<22u)|(((g_p1_cc_10>>27u)&0xfu)<<24u)|(((g_p1_cc_10>>31u)&0x1u)<<29u)|((g_p1_cc_11&0x1u)<<31u);
g_in_hb=((g_p1_cc_11>>1u)&0x1ffu)|(((g_p1_cc_11>>10u)&0xffu)<<10u)|(((g_p1_cc_11>>18u)&0x3ffu)<<19u)|(((g_p1_cc_11>>28u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_11>>30u)&0x3u)|((g_p1_cc_12&0x7fu)<<2u)|(((g_p1_cc_12>>7u)&0xfffffu)<<10u)|(((g_p1_cc_12>>27u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_12>>28u)&0xfu)|((g_p1_cc_13&0xfffffffu)<<4u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_3(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_13>>28u)&0x1u)<<1u)|(((g_p1_cc_13>>29u)&0x1u)<<3u)|(((g_p1_cc_13>>30u)&0x1u)<<5u)|(((g_p1_cc_13>>31u)&0x1u)<<8u)|((g_p1_cc_14&0x1u)<<11u)|(((g_p1_cc_14>>1u)&0x7u)<<13u)|(((g_p1_cc_14>>4u)&0x1u)<<17u)|(((g_p1_cc_14>>5u)&0x1u)<<22u)|(((g_p1_cc_14>>6u)&0x1u)<<24u)|(((g_p1_cc_14>>7u)&0x1u)<<26u);
g_in_db=((g_p1_cc_14>>8u)&0x3fu)|(((g_p1_cc_14>>14u)&0x3u)<<7u)|(((g_p1_cc_14>>16u)&0xffu)<<10u)|(((g_p1_cc_14>>24u)&0x1u)<<19u)|(((g_p1_cc_14>>25u)&0xfu)<<21u)|(((g_p1_cc_14>>29u)&0x7u)<<26u)|((g_p1_cc_15&0x3u)<<30u);
g_in_gb=((g_p1_cc_15>>2u)&0x3u)|(((g_p1_cc_15>>4u)&0x1u)<<3u)|(((g_p1_cc_15>>5u)&0x3u)<<5u)|(((g_p1_cc_15>>7u)&0x1u)<<8u)|(((g_p1_cc_15>>8u)&0x1u)<<11u)|(((g_p1_cc_15>>9u)&0x3u)<<14u)|(((g_p1_cc_15>>11u)&0x3u)<<17u)|(((g_p1_cc_15>>13u)&0x1u)<<20u)|(((g_p1_cc_15>>14u)&0x1u)<<22u)|(((g_p1_cc_15>>15u)&0xfu)<<24u)|(((g_p1_cc_15>>19u)&0x1u)<<29u)|(((g_p1_cc_15>>20u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_15>>21u)&0x1ffu)|(((g_p1_cc_15>>30u)&0x3u)<<10u)|((g_p1_cc_16&0x3fu)<<12u)|(((g_p1_cc_16>>6u)&0x3ffu)<<19u)|(((g_p1_cc_16>>16u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_16>>18u)&0x1ffu)|(((g_p1_cc_16>>27u)&0x1fu)<<10u)|((g_p1_cc_17&0x7fffu)<<15u)|(((g_p1_cc_17>>15u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_17>>16u)&0xffffu)|((g_p1_cc_18&0xffffu)<<16u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_4(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_18>>16u)&0x1u)<<1u)|(((g_p1_cc_18>>17u)&0x1u)<<3u)|(((g_p1_cc_18>>18u)&0x1u)<<5u)|(((g_p1_cc_18>>19u)&0x1u)<<8u)|(((g_p1_cc_18>>20u)&0x1u)<<11u)|(((g_p1_cc_18>>21u)&0x7u)<<13u)|(((g_p1_cc_18>>24u)&0x1u)<<17u)|(((g_p1_cc_18>>25u)&0x1u)<<22u)|(((g_p1_cc_18>>26u)&0x1u)<<24u)|(((g_p1_cc_18>>27u)&0x1u)<<26u);
g_in_db=((g_p1_cc_18>>28u)&0xfu)|((g_p1_cc_19&0x3u)<<4u)|(((g_p1_cc_19>>2u)&0x3u)<<7u)|(((g_p1_cc_19>>4u)&0xffu)<<10u)|(((g_p1_cc_19>>12u)&0x1u)<<19u)|(((g_p1_cc_19>>13u)&0xfu)<<21u)|(((g_p1_cc_19>>17u)&0x7u)<<26u)|(((g_p1_cc_19>>20u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_19>>22u)&0x3u)|(((g_p1_cc_19>>24u)&0x1u)<<3u)|(((g_p1_cc_19>>25u)&0x3u)<<5u)|(((g_p1_cc_19>>27u)&0x1u)<<8u)|(((g_p1_cc_19>>28u)&0x1u)<<11u)|(((g_p1_cc_19>>29u)&0x3u)<<14u)|(((g_p1_cc_19>>31u)&0x1u)<<17u)|((g_p1_cc_20&0x1u)<<18u)|(((g_p1_cc_20>>1u)&0x1u)<<20u)|(((g_p1_cc_20>>2u)&0x1u)<<22u)|(((g_p1_cc_20>>3u)&0xfu)<<24u)|(((g_p1_cc_20>>7u)&0x1u)<<29u)|(((g_p1_cc_20>>8u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_20>>9u)&0x1ffu)|(((g_p1_cc_20>>18u)&0xffu)<<10u)|(((g_p1_cc_20>>26u)&0x3fu)<<19u)|((g_p1_cc_21&0xfu)<<25u)|(((g_p1_cc_21>>4u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_21>>6u)&0x1ffu)|(((g_p1_cc_21>>15u)&0x1ffffu)<<10u)|((g_p1_cc_22&0x7u)<<27u)|(((g_p1_cc_22>>3u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_22>>4u)&0xfffffffu)|((g_p1_cc_23&0xfu)<<28u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_5(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_23>>4u)&0x1u)<<1u)|(((g_p1_cc_23>>5u)&0x1u)<<3u)|(((g_p1_cc_23>>6u)&0x1u)<<5u)|(((g_p1_cc_23>>7u)&0x1u)<<8u)|(((g_p1_cc_23>>8u)&0x1u)<<11u)|(((g_p1_cc_23>>9u)&0x7u)<<13u)|(((g_p1_cc_23>>12u)&0x1u)<<17u)|(((g_p1_cc_23>>13u)&0x1u)<<22u)|(((g_p1_cc_23>>14u)&0x1u)<<24u)|(((g_p1_cc_23>>15u)&0x1u)<<26u);
g_in_db=((g_p1_cc_23>>16u)&0x3fu)|(((g_p1_cc_23>>22u)&0x3u)<<7u)|(((g_p1_cc_23>>24u)&0xffu)<<10u)|((g_p1_cc_24&0x1u)<<19u)|(((g_p1_cc_24>>1u)&0xfu)<<21u)|(((g_p1_cc_24>>5u)&0x7u)<<26u)|(((g_p1_cc_24>>8u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_24>>10u)&0x3u)|(((g_p1_cc_24>>12u)&0x1u)<<3u)|(((g_p1_cc_24>>13u)&0x3u)<<5u)|(((g_p1_cc_24>>15u)&0x1u)<<8u)|(((g_p1_cc_24>>16u)&0x1u)<<11u)|(((g_p1_cc_24>>17u)&0x3u)<<14u)|(((g_p1_cc_24>>19u)&0x3u)<<17u)|(((g_p1_cc_24>>21u)&0x1u)<<20u)|(((g_p1_cc_24>>22u)&0x1u)<<22u)|(((g_p1_cc_24>>23u)&0xfu)<<24u)|(((g_p1_cc_24>>27u)&0x1u)<<29u)|(((g_p1_cc_24>>28u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_24>>29u)&0x7u)|((g_p1_cc_25&0x3fu)<<3u)|(((g_p1_cc_25>>6u)&0xffu)<<10u)|(((g_p1_cc_25>>14u)&0x3ffu)<<19u)|(((g_p1_cc_25>>24u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_25>>26u)&0x3fu)|((g_p1_cc_26&0x7u)<<6u)|(((g_p1_cc_26>>3u)&0xfffffu)<<10u)|(((g_p1_cc_26>>23u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_26>>24u)&0xffu)|((g_p1_cc_27&0xffffffu)<<8u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_6(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_27>>24u)&0x1u)<<1u)|(((g_p1_cc_27>>25u)&0x1u)<<3u)|(((g_p1_cc_27>>26u)&0x1u)<<5u)|(((g_p1_cc_27>>27u)&0x1u)<<8u)|(((g_p1_cc_27>>28u)&0x1u)<<11u)|(((g_p1_cc_27>>29u)&0x7u)<<13u)|((g_p1_cc_28&0x1u)<<17u)|(((g_p1_cc_28>>1u)&0x1u)<<22u)|(((g_p1_cc_28>>2u)&0x1u)<<24u)|(((g_p1_cc_28>>3u)&0x1u)<<26u);
g_in_db=((g_p1_cc_28>>4u)&0x3fu)|(((g_p1_cc_28>>10u)&0x3u)<<7u)|(((g_p1_cc_28>>12u)&0xffu)<<10u)|(((g_p1_cc_28>>20u)&0x1u)<<19u)|(((g_p1_cc_28>>21u)&0xfu)<<21u)|(((g_p1_cc_28>>25u)&0x7u)<<26u)|(((g_p1_cc_28>>28u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_28>>30u)&0x3u)|((g_p1_cc_29&0x1u)<<3u)|(((g_p1_cc_29>>1u)&0x3u)<<5u)|(((g_p1_cc_29>>3u)&0x1u)<<8u)|(((g_p1_cc_29>>4u)&0x1u)<<11u)|(((g_p1_cc_29>>5u)&0x3u)<<14u)|(((g_p1_cc_29>>7u)&0x3u)<<17u)|(((g_p1_cc_29>>9u)&0x1u)<<20u)|(((g_p1_cc_29>>10u)&0x1u)<<22u)|(((g_p1_cc_29>>11u)&0xfu)<<24u)|(((g_p1_cc_29>>15u)&0x1u)<<29u)|(((g_p1_cc_29>>16u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_29>>17u)&0x1ffu)|(((g_p1_cc_29>>26u)&0x3fu)<<10u)|((g_p1_cc_30&0x3u)<<16u)|(((g_p1_cc_30>>2u)&0x3ffu)<<19u)|(((g_p1_cc_30>>12u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_30>>14u)&0x1ffu)|(((g_p1_cc_30>>23u)&0x1ffu)<<10u)|((g_p1_cc_31&0x7ffu)<<19u)|(((g_p1_cc_31>>11u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_31>>12u)&0xfffffu)|((g_p1_cc_32&0xfffu)<<20u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_7(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_32>>12u)&0x1u)<<1u)|(((g_p1_cc_32>>13u)&0x1u)<<3u)|(((g_p1_cc_32>>14u)&0x1u)<<5u)|(((g_p1_cc_32>>15u)&0x1u)<<8u)|(((g_p1_cc_32>>16u)&0x1u)<<11u)|(((g_p1_cc_32>>17u)&0x7u)<<13u)|(((g_p1_cc_32>>20u)&0x1u)<<17u)|(((g_p1_cc_32>>21u)&0x1u)<<22u)|(((g_p1_cc_32>>22u)&0x1u)<<24u)|(((g_p1_cc_32>>23u)&0x1u)<<26u);
g_in_db=((g_p1_cc_32>>24u)&0x3fu)|(((g_p1_cc_32>>30u)&0x3u)<<7u)|((g_p1_cc_33&0xffu)<<10u)|(((g_p1_cc_33>>8u)&0x1u)<<19u)|(((g_p1_cc_33>>9u)&0xfu)<<21u)|(((g_p1_cc_33>>13u)&0x7u)<<26u)|(((g_p1_cc_33>>16u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_33>>18u)&0x3u)|(((g_p1_cc_33>>20u)&0x1u)<<3u)|(((g_p1_cc_33>>21u)&0x3u)<<5u)|(((g_p1_cc_33>>23u)&0x1u)<<8u)|(((g_p1_cc_33>>24u)&0x1u)<<11u)|(((g_p1_cc_33>>25u)&0x3u)<<14u)|(((g_p1_cc_33>>27u)&0x3u)<<17u)|(((g_p1_cc_33>>29u)&0x1u)<<20u)|(((g_p1_cc_33>>30u)&0x1u)<<22u)|(((g_p1_cc_33>>31u)&0x1u)<<24u)|((g_p1_cc_34&0x7u)<<25u)|(((g_p1_cc_34>>3u)&0x1u)<<29u)|(((g_p1_cc_34>>4u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_34>>5u)&0x1ffu)|(((g_p1_cc_34>>14u)&0xffu)<<10u)|(((g_p1_cc_34>>22u)&0x3ffu)<<19u)|((g_p1_cc_35&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_35>>2u)&0x1ffu)|(((g_p1_cc_35>>11u)&0xfffffu)<<10u)|(((g_p1_cc_35>>31u)&0x1u)<<31u);
g_in_AL16=g_p1_cc_36;
}
ALWAYS_INLINE void bool_unpack_r43_outer_8(void) {
g_in_A18=g_pre.a18_fix|((g_p1_cc_37&0x1u)<<1u)|(((g_p1_cc_37>>1u)&0x1u)<<3u)|(((g_p1_cc_37>>2u)&0x1u)<<5u)|(((g_p1_cc_37>>3u)&0x1u)<<8u)|(((g_p1_cc_37>>4u)&0x1u)<<11u)|(((g_p1_cc_37>>5u)&0x7u)<<13u)|(((g_p1_cc_37>>8u)&0x1u)<<17u)|(((g_p1_cc_37>>9u)&0x1u)<<22u)|(((g_p1_cc_37>>10u)&0x1u)<<24u)|(((g_p1_cc_37>>11u)&0x1u)<<26u);
g_in_db=((g_p1_cc_37>>12u)&0x3fu)|(((g_p1_cc_37>>18u)&0x3u)<<7u)|(((g_p1_cc_37>>20u)&0xffu)<<10u)|(((g_p1_cc_37>>28u)&0x1u)<<19u)|(((g_p1_cc_37>>29u)&0x7u)<<21u)|((g_p1_cc_38&0x1u)<<24u)|(((g_p1_cc_38>>1u)&0x7u)<<26u)|(((g_p1_cc_38>>4u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_38>>6u)&0x3u)|(((g_p1_cc_38>>8u)&0x1u)<<3u)|(((g_p1_cc_38>>9u)&0x3u)<<5u)|(((g_p1_cc_38>>11u)&0x1u)<<8u)|(((g_p1_cc_38>>12u)&0x1u)<<11u)|(((g_p1_cc_38>>13u)&0x3u)<<14u)|(((g_p1_cc_38>>15u)&0x3u)<<17u)|(((g_p1_cc_38>>17u)&0x1u)<<20u)|(((g_p1_cc_38>>18u)&0x1u)<<22u)|(((g_p1_cc_38>>19u)&0xfu)<<24u)|(((g_p1_cc_38>>23u)&0x1u)<<29u)|(((g_p1_cc_38>>24u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_38>>25u)&0x7fu)|((g_p1_cc_39&0x3u)<<7u)|(((g_p1_cc_39>>2u)&0xffu)<<10u)|(((g_p1_cc_39>>10u)&0x3ffu)<<19u)|(((g_p1_cc_39>>20u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_39>>22u)&0x1ffu)|(((g_p1_cc_39>>31u)&0x1u)<<10u)|((g_p1_cc_40&0x7ffffu)<<11u)|(((g_p1_cc_40>>19u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_40>>20u)&0xfffu)|((g_p1_cc_41&0xfffffu)<<12u);
}
ALWAYS_INLINE void bool_unpack_r43_outer_9(void) {
g_in_A18=g_pre.a18_fix|(((g_p1_cc_41>>20u)&0x1u)<<1u)|(((g_p1_cc_41>>21u)&0x1u)<<3u)|(((g_p1_cc_41>>22u)&0x1u)<<5u)|(((g_p1_cc_41>>23u)&0x1u)<<8u)|(((g_p1_cc_41>>24u)&0x1u)<<11u)|(((g_p1_cc_41>>25u)&0x7u)<<13u)|(((g_p1_cc_41>>28u)&0x1u)<<17u)|(((g_p1_cc_41>>29u)&0x1u)<<22u)|(((g_p1_cc_41>>30u)&0x1u)<<24u)|(((g_p1_cc_41>>31u)&0x1u)<<26u);
g_in_db=(g_p1_cc_42&0x3fu)|(((g_p1_cc_42>>6u)&0x3u)<<7u)|(((g_p1_cc_42>>8u)&0xffu)<<10u)|(((g_p1_cc_42>>16u)&0x1u)<<19u)|(((g_p1_cc_42>>17u)&0xfu)<<21u)|(((g_p1_cc_42>>21u)&0x7u)<<26u)|(((g_p1_cc_42>>24u)&0x3u)<<30u);
g_in_gb=((g_p1_cc_42>>26u)&0x3u)|(((g_p1_cc_42>>28u)&0x1u)<<3u)|(((g_p1_cc_42>>29u)&0x3u)<<5u)|(((g_p1_cc_42>>31u)&0x1u)<<8u)|((g_p1_cc_43&0x1u)<<11u)|(((g_p1_cc_43>>1u)&0x3u)<<14u)|(((g_p1_cc_43>>3u)&0x3u)<<17u)|(((g_p1_cc_43>>5u)&0x1u)<<20u)|(((g_p1_cc_43>>6u)&0x1u)<<22u)|(((g_p1_cc_43>>7u)&0xfu)<<24u)|(((g_p1_cc_43>>11u)&0x1u)<<29u)|(((g_p1_cc_43>>12u)&0x1u)<<31u);
g_in_hb=((g_p1_cc_43>>13u)&0x1ffu)|(((g_p1_cc_43>>22u)&0xffu)<<10u)|(((g_p1_cc_43>>30u)&0x3u)<<19u)|((g_p1_cc_44&0xffu)<<21u)|(((g_p1_cc_44>>8u)&0x3u)<<30u);
g_in_ER16=g_pre.cg25_mask_u4|((g_p1_cc_44>>10u)&0x1ffu)|(((g_p1_cc_44>>19u)&0x1fffu)<<10u)|((g_p1_cc_45&0x7fu)<<23u)|(((g_p1_cc_45>>7u)&0x1u)<<31u);
g_in_AL16=((g_p1_cc_45>>8u)&0xffffffu)|((g_p1_cc_46&0xffu)<<24u);
}
LOCAL_NOINLINE void inc_p1_q_hi(void)   { g_p1_q_hi   = bool_inc16(g_p1_q_hi); }
LOCAL_NOINLINE void inc_p1_p16_hi(void) { g_p1_p16_hi = bool_inc26(g_p1_p16_hi); }
LOCAL_NOINLINE void inc_p1_p17_hi(void) { g_p1_p17_hi = bool_inc26(g_p1_p17_hi); }
LOCAL_NOINLINE void inc_p1_ex1_hi(void) { g_p1_ex1_hi = bool_inc28(g_p1_ex1_hi); }

LOCAL_NOINLINE void eq16_leaf_full32(void) {
 u32 ca1=g_f15_ca1,ca2=g_f15_ca2,ce1=g_f15_ce1,ce2=g_f15_ce2;
 u32 mar_b=g_f15_mar_b,mar_x=g_f15_mar_x,mal_b=g_f15_mal_b,mal_x=g_f15_mal_x;
 u32 cer_b=g_f15_cer_b,cer_e=g_f15_cer_e,cel_b=g_f15_cel_b,cel_e=g_f15_cel_e,rhs15=g_f15_rhs15;
 u32 w15=g_pre.w15_base, hit15=0u, win_w15=0u;
#define CHK_F15_STEP(gx) do { w15^=(gx); u32 mR=mar_b^(mar_x&(ca1-w15)),mL=mal_b^(mal_x&(ca2-w15)),cR=cer_b^(cer_e&(ce1-w15)),cL=cel_b^(cel_e&(ce2-w15)); u32 eq=(u32)((mR+cL)==(mL+cR+rhs15)); hit15|=eq; win_w15=eq?w15:win_w15; } while(0)
 CHK_F15_STEP(0x00000000u); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b2); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b3); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b2); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b4); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b2); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b3); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
 CHK_F15_STEP(g_pre.f15_b2); CHK_F15_STEP(g_pre.f15_b0); CHK_F15_STEP(g_pre.f15_b1); CHK_F15_STEP(g_pre.f15_b0);
#undef CHK_F15_STEP
 if (hit15 && g_p1_n_f15<P1_CAP_F15 && g_win_emitted==0u) {
  g_p1_n_f15++;
  g_surv_f15.AL11=g_p1_AL11; g_surv_f15.AR11=g_p1_AR11; g_surv_f15.AL10=g_p1_o.AL10; g_surv_f15.AR10=g_p1_o.AR10;
  g_surv_f15.AL9=g_f15_AL9; g_surv_f15.AR9=g_f15_AR9; g_surv_f15.EL14=g_p1_o.EL14; g_surv_f15.ER14=g_p1_o.ER14;
  g_surv_f15.EL13=g_f15_EL13; g_surv_f15.ER13=g_f15_ER13;
  g_surv_f15.T1_15_L=g_p1_T1_15_L; g_surv_f15.T1_15_R=g_p1_T1_15_R;
  g_surv_f15.T1_14_L=g_p1_T1_14_L; g_surv_f15.T1_14_R=g_p1_T1_14_R;
  g_surv_f15.T1_13_L=g_p1_o.cEL13-g_p1_o.cAL9; g_surv_f15.T1_13_R=g_p1_o.cER13-g_p1_o.cAR9;
  g_surv_f15.T1_12_L=g_f15_T1_12_L; g_surv_f15.T1_12_R=g_f15_T1_12_R;
  g_surv_f15.T1_11_Lb=g_p1_T1_11_Lb; g_surv_f15.T1_11_Rb=g_p1_T1_11_Rb;
  g_surv_f15.CE11_Lb=g_p1_CE11_Lb; g_surv_f15.CE11_Rb=g_p1_CE11_Rb;
  g_surv_f15.EL12_b=g_f15_EL12_b; g_surv_f15.ER12_b=g_f15_ER12_b;
  g_surv_f15.w16=g_f15_cw16; g_surv_f15.w17=g_f15_cw17; g_surv_f15.w15=win_w15;
  if (phase1_close_f15_survivor()) g_win_emitted=1u;
 }
}

LOCAL_NOINLINE void eq16_leaf_v6(u32 cw16, u32 cw17) {
 if (g_win_emitted!=0u) return;
 g_p1_bat_eq16++;
 u32 h_EL13=g_p1_o.cEL13-cw17, h_ER13=g_p1_o.cER13-cw17, h_AL9=g_p1_o.cAL9-cw17, h_AR9=g_p1_o.cAR9-cw17;
 u32 h_EL12_b=g_p1_o.EL12_cL-(g_p1_o.ne15L&h_EL13), h_ER12_b=g_p1_o.EL12_cR-(g_p1_o.ne15R&h_ER13);
 u32 T1_12_cL=0u-g_p1_o.bA8L, T1_12_cR=0u-g_p1_o.bA8R;
 u32 h_T1_12_L=T1_12_cL-(g_p1_o.a1110xL&h_AL9), h_T1_12_R=T1_12_cR-(g_p1_o.a1110xR&h_AR9);
 u32 EL12=h_EL12_b-cw16, ER12=h_ER12_b-cw16, AL8=EL12-h_T1_12_L, AR8=ER12-h_T1_12_R;
 u32 T1_11_L=g_p1_T1_11_Lb-MAJ(g_p1_o.AL10,h_AL9,AL8), T1_11_R=g_p1_T1_11_Rb-MAJ(g_p1_o.AR10,h_AR9,AR8);
 u32 CE11_L=g_p1_CE11_Lb-CH(g_p1_o.EL14,h_EL13,EL12), CE11_R=g_p1_CE11_Rb-CH(g_p1_o.ER14,h_ER13,ER12);
 u32 rhs15=((g_p1_o.AR10-g_p1_o.AL10)-(bool_S0_64(h_AR9)-bool_S0_64(h_AL9)))-((g_p1_T1_14_R-g_p1_T1_14_L)-(bool_S1_64(h_ER13)-bool_S1_64(h_EL13))-g_pre.dw14);
 u32 ca1=CE11_R-T1_11_R-g_pre.dw15, ca2=CE11_L-T1_11_L, ce1=CE11_R-g_pre.dw15, ce2=CE11_L;
 u32 mar_b=h_AR9&AR8, mar_x=h_AR9^AR8, mal_b=h_AL9&AL8, mal_x=h_AL9^AL8;
 u32 cer_b=h_ER13&ER12, cer_e=~h_ER13, cel_b=h_EL13&EL12, cel_e=~h_EL13;
 if (bool_chk_f15_lo11_8pfx(ca1,ca2,ce1,ce2,mar_b,mar_x,mal_b,mal_x,cer_b,cer_e,cel_b,cel_e,rhs15)) {
  g_p1_bat_f15_lo11++;
  g_f15_ca1=ca1; g_f15_ca2=ca2; g_f15_ce1=ce1; g_f15_ce2=ce2;
  g_f15_mar_b=mar_b; g_f15_mar_x=mar_x; g_f15_mal_b=mal_b; g_f15_mal_x=mal_x;
  g_f15_cer_b=cer_b; g_f15_cer_e=cer_e; g_f15_cel_b=cel_b; g_f15_cel_e=cel_e; g_f15_rhs15=rhs15;
  g_f15_AL9=h_AL9; g_f15_AR9=h_AR9; g_f15_EL13=h_EL13; g_f15_ER13=h_ER13;
  g_f15_T1_12_L=h_T1_12_L; g_f15_T1_12_R=h_T1_12_R; g_f15_EL12_b=h_EL12_b; g_f15_ER12_b=h_ER12_b;
  g_f15_cw16=cw16; g_f15_cw17=cw17;
  eq16_leaf_full32();
 }
}

LOCAL_NOINLINE void dfs_v6_21(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_30(g_p1_o,cs), pctx=bool_post16_p17ctx_30(g_p1_o,cs,w16), cw17=bool_snap0_27(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_30(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w16,cw17);
u32 px0=bool_pre17_chk_31(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_31(g_p1_o,csx0,px0,w16);
if ((qx0>>8u)&1u) {
eq16_leaf_v6(w16,cw17);
}
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_27(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_20(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_27(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_28(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_28(g_p1_o,cs,p0), cw16=bool_snap0_26(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_28(g_p1_o,cm,cx,cw16,w17);
u32 px0=bool_pre17_chk_29(g_p1_o,csx0,w17), qx0=bool_post16_chk1_29(g_p1_o,csx0,px0,cw16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
dfs_v6_21(mx0,xx0,cw16,w17);
}
}
qd=bool_adv_q(qd); cw16=bool_tog_26(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_19(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_26(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_27(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_27(g_p1_o,cs,p0), cw16=bool_snap0_25(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_20(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_25(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_18(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_24(g_p1_o,cs), pctx=bool_post16_p17ctx_24(g_p1_o,cs,w16), cw17=bool_snap0_24(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_24(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_24(g_p1_o,cm,cx,w16,cw17);
u32 px0=bool_pre17_chk_25(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_25(g_p1_o,csx0,px0,w16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1=bool_slice1_carry_25(g_p1_o,mx0,xx0,w16,cw17);
u32 px1=bool_pre17_chk_26(g_p1_o,csx1,cw17), qx1=bool_post16_chk1_26(g_p1_o,csx1,px1,w16);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1), xx1=bool_pack_cx(px1,qx1);
dfs_v6_19(mx1,xx1,w16,cw17);
}
}
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_24(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_17(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_22(g_p1_o,cs), pctx=bool_post16_p17ctx_22(g_p1_o,cs,w16), cw17=bool_snap0_23(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_22(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w16,cw17);
u32 px0=bool_pre17_chk_23(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_23(g_p1_o,csx0,px0,w16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
dfs_v6_18(mx0,xx0,w16,cw17);
}
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_23(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_16(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_20(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_21(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_21(g_p1_o,cs,p0), cw16=bool_snap0_22(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_17(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_22(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_15(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_18(g_p1_o,cs), pctx=bool_post16_p17ctx_18(g_p1_o,cs,w16), cw17=bool_snap0_21(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_18(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w16,cw17);
u32 px0=bool_pre17_chk_19(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_19(g_p1_o,csx0,px0,w16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w16,cw17);
u32 px1=bool_pre17_chk_20(g_p1_o,csx1,cw17), qx1=bool_post16_chk1_20(g_p1_o,csx1,px1,w16);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1), xx1=bool_pack_cx(px1,qx1);
dfs_v6_16(mx1,xx1,w16,cw17);
}
}
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_21(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_14(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_17(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_17(g_p1_o,cs,p0), cw16=bool_snap0_20(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_15(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_20(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_13(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_16(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_16(g_p1_o,cs,p0), cw16=bool_snap0_19(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_14(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_19(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_12(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_13(g_p1_o,cs), qctx=bool_post16_qctx_13(g_p1_o,cs,pd);
u32 cw17=bool_snap0_18(w17), cw16_0=bool_snap0_17(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_13(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw16,cw17);
u32 px0=bool_pre17_chk_14(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_14(g_p1_o,csx0,px0,cw16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx1=bool_slice1_carry_14(g_p1_o,mx0,xx0,cw16,cw17);
u32 px1=bool_pre17_chk_15(g_p1_o,csx1,cw17), qx1=bool_post16_chk1_15(g_p1_o,csx1,px1,cw16);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1), xx1=bool_pack_cx(px1,qx1);
dfs_v6_13(mx1,xx1,cw16,cw17);
}
}
}
qd=bool_adv_q(qd); cw16=bool_tog_17(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_18(cw17); b1=bool_bit_flip1(b1);
} while (b1); }
LOCAL_NOINLINE void dfs_v6_11(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_11(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_12(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_12(g_p1_o,cs,p0), cw16=bool_snap0_16(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_12(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_16(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_10(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_11(g_p1_o,cs), pctx=bool_post16_p17ctx_11(g_p1_o,cs,w16), cw17=bool_snap0_15(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_11(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
dfs_v6_11(cm,cx,w16,cw17);
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_15(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_9(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_10(g_p1_o,cs), qctx=bool_post16_qctx_10(g_p1_o,cs,pd);
u32 cw17=bool_snap0_14(w17), cw16_0=bool_snap0_13(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_10(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
dfs_v6_10(cm,cx,cw16,cw17);
}
qd=bool_adv_q(qd); cw16=bool_tog_13(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_14(cw17); b1=bool_bit_flip1(b1);
} while (b1); }
LOCAL_NOINLINE void dfs_v6_8(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_9(g_p1_o,cs), pctx=bool_post16_p17ctx_9(g_p1_o,cs,w16), cw17=bool_snap0_12(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_9(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
dfs_v6_9(cm,cx,w16,cw17);
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_12(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_7(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_8(g_p1_o,cs), pctx=bool_post16_p17ctx_8(g_p1_o,cs,w16), cw17=bool_snap0_11(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_8(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
dfs_v6_8(cm,cx,w16,cw17);
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_11(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_6(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_7(g_p1_o,cs), pctx=bool_post16_p17ctx_7(g_p1_o,cs,w16), cw17=bool_snap0_10(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_7(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
dfs_v6_7(cm,cx,w16,cw17);
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_10(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_5(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_6(g_p1_o,cs), qctx=bool_post16_qctx_6(g_p1_o,cs,pd);
u32 cw17=bool_snap0_9(w17), cw16_0=bool_snap0_8(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_6(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
dfs_v6_6(cm,cx,cw16,cw17);
}
qd=bool_adv_q(qd); cw16=bool_tog_8(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_9(cw17); b1=bool_bit_flip1(b1);
} while (b1); }
LOCAL_NOINLINE void dfs_v6_4(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p17_lo=bool_lfsr5(g_p1_p17_lo); if (bool_eq5_1(g_p1_p17_lo)) inc_p1_p17_hi();
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_5(g_p1_o,cs), pctx=bool_post16_p17ctx_5(g_p1_o,cs,w16), cw17=bool_snap0_7(w17), br=0u;
do {
u32 q0=bool_post16_chk1_p17_5(g_p1_o,cs,pd,pctx);
if ((q0>>8u)&1u) { u32 cm=bool_pack_mid(cs,pd,q0), cx=bool_pack_cx(pd,q0);
dfs_v6_5(cm,cx,w16,cw17);
}
pd=bool_shr12_keep_x(pd); cw17=bool_tog_7(cw17); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_3(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_3(g_p1_o,cs), qctx=bool_post16_qctx_3(g_p1_o,cs,pd);
u32 cw17=bool_snap0_6(w17), cw16_0=bool_snap0_5(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_3(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr5(g_p1_ex1_lo); if (bool_eq5_1(g_p1_ex1_lo)) inc_p1_ex1_hi();
u32 csx0=bool_slice1_carry_3(g_p1_o,cm,cx,cw16,cw17);
u32 px0=bool_pre17_chk_4(g_p1_o,csx0,cw17), qx0=bool_post16_chk1_4(g_p1_o,csx0,px0,cw16);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0), xx0=bool_pack_cx(px0,qx0);
dfs_v6_4(mx0,xx0,cw16,cw17);
}
}
qd=bool_adv_q(qd); cw16=bool_tog_5(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_6(cw17); b1=bool_bit_flip1(b1);
} while (b1); }
LOCAL_NOINLINE void dfs_v6_2(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_p16_lo=bool_lfsr5(g_p1_p16_lo); if (bool_eq5_1(g_p1_p16_lo)) inc_p1_p16_hi();
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w16,w17);
u32 p0=bool_pre17_chk_2(g_p1_o,cs,w17), qd=bool_post16_chk_dual_pack_2(g_p1_o,cs,p0), cw16=bool_snap0_4(w16), br=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,p0,qd), cx=bool_pack_cx(p0,qd);
dfs_v6_3(cm,cx,cw16,w17);
}
qd=bool_adv_q(qd); cw16=bool_tog_4(cw16); br=bool_bit_flip1(br);
} while (br); }
LOCAL_NOINLINE void dfs_v6_1(u32 cm_in, u32 cx_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w16,w17);
u32 pd=bool_pre17_chk_dual_1(g_p1_o,cs), qctx=bool_post16_qctx_1(g_p1_o,cs,pd);
u32 cw17=bool_snap0_3(w17), cw16_0=bool_snap0_2(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_1(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
dfs_v6_2(cm,cx,cw16,cw17);
}
qd=bool_adv_q(qd); cw16=bool_tog_2(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_3(cw17); b1=bool_bit_flip1(b1);
} while (b1); }
LOCAL_NOINLINE void dfs_v6_0(u32 cs_in, u32 w16, u32 w17) {
g_p1_q_lo=bool_lfsr5(g_p1_q_lo); if (bool_eq5_1(g_p1_q_lo)) inc_p1_q_hi();
u32 cs=cs_in;
u32 pd=bool_pre17_chk_dual_0(g_p1_o,cs), qctx=bool_post16_qctx_0(g_p1_o,cs,pd);
u32 cw17=bool_snap0_1(w17), cw16_0=bool_snap0_0(w16), b1=0u;
do {
u32 qd=bool_post16_chk_dual_q_0(g_p1_o,cs,pd,qctx), cw16=cw16_0, b0=0u;
do {
if ((qd>>16u)&1u) { u32 cm=bool_pack_mid(cs,pd,qd), cx=bool_pack_cx(pd,qd);
dfs_v6_1(cm,cx,cw16,cw17);
}
qd=bool_adv_q(qd); cw16=bool_tog_0(cw16); b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd); cw17=bool_tog_1(cw17); b1=bool_bit_flip1(b1);
} while (b1); }

LOCAL_NOINLINE void phase1_eval_outer(void) {
 const u32 A19=g_pre.a19_c, E19=g_pre.e19_c;
 const u32 S0_MA19=g_pre.s0_ma19, S0_DK=g_pre.s0_dk, S1_ME20=g_pre.s1_me20, S1_ME19=g_pre.s1_me19;
 u32 A18=g_in_A18;
 u32 AL17=g_in_db|g_pre.a1_19, AR17=g_in_db|g_pre.a2_19;
 u32 EL18=g_in_gb|(g_pre.e1_20|g_pre.cg25_val_u2), ER18=g_in_gb|(g_pre.e2_20|g_pre.cg25_val_u2);
 u32 EL17=g_in_hb|g_pre.e1_19, ER17=g_in_hb;
 u32 ER16=g_in_ER16, EL16=bool_el16_from_er16(ER16);
 u32 AL16=g_in_AL16, AR16=AL16^B31_DK;
 u32 a19s=A19-bool_S0_64(A18), xL17_16=AL17^AL16, xR17_16=AR17^AR16;
 u32 T1_19_L=a19s-(((A18^AL17)&xL17_16)^AL17), T1_19_R=a19s-(((A18^AR17)&xR17_16)^AR17);
 u32 AL15=E19-T1_19_L, AR15=E19-T1_19_R;
 u32 s1e18L=bool_S1_64(EL18), s1e18R=s1e18L^S1_ME20;
 u32 EL15=bool_add_const32_k(T1_19_L-s1e18L-CH(EL18,EL17,EL16),R43_NEG_KW19L);
 u32 ER15=bool_add_const32_k(T1_19_R-s1e18R-CH(ER18,ER17,ER16),R43_NEG_KW19R);
 u32 xL16_15=AL16^AL15, xR16_15=AR16^AR15, s0a17L=bool_S0_64(AL17), s0a17R=s0a17L^S0_MA19;
 u32 T1_18_L=A18-(s0a17L+((xL17_16&xL16_15)^AL16)), T1_18_R=A18-(s0a17R+((xR17_16&xR16_15)^AR16));
 u32 AL14=EL18-T1_18_L, AR14=ER18-T1_18_R;
 u32 s1e17L=bool_S1_64(EL17), s1e17R=s1e17L^S1_ME19;
 u32 EL14=bool_add_const32_k(T1_18_L-s1e17L-CH(EL17,EL16,EL15),R43_NEG_KW18L);
 u32 ER14=bool_add_const32_k(T1_18_R-s1e17R-CH(ER17,ER16,ER15),R43_NEG_KW18R);
 u32 xL15_14=AL15^AL14, xR15_14=AR15^AR14, s0a16L=bool_S0_64(AL16), s0a16R=s0a16L^S0_DK;
 u32 T1_17_L=AL17-(s0a16L+((xL16_15&xL15_14)^AL15)), T1_17_R=AR17-(s0a16R+((xR16_15&xR15_14)^AR15));
 u32 AL13=EL17-T1_17_L, AR13=ER17-T1_17_R;
 u32 s1_er16=bool_S1_64(ER16);
 u32 cEL13=bool_add_const32_k(T1_17_L-bool_s1_el16_from_er16(s1_er16)-CH(EL16,EL15,EL14),R43_NEG_K17L);
 u32 cER13=bool_add_const32_k(T1_17_R-s1_er16-CH(ER16,ER15,ER14),R43_NEG_K17R);
 u32 xL14_13=AL14^AL13, xR14_13=AR14^AR13;
 u32 T1_16_L=AL16-(bool_S0_64(AL15)+((xL15_14&xL14_13)^AL14)), T1_16_R=AR16-(bool_S0_64(AR15)+((xR15_14&xR14_13)^AR14));
 u32 AL12=EL16-T1_16_L, AR12=ER16-T1_16_R, xL13_12=AL13^AL12, xR13_12=AR13^AR12;
 u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13)), T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));
 u32 AL11=EL15-T1_15_L, AR11=ER15-T1_15_R, xL12_11=AL12^AL11, xR12_11=AR12^AR11;
 u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12)), T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));
 u32 AL10=EL14-T1_14_L, AR10=ER14-T1_14_R, xL11_10=AL11^AL10, xR11_10=AR11^AR10;
 u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11)), T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));
 u32 T1_11_Lb=AL11-bool_S0_64(AL10), T1_11_Rb=AR11-bool_S0_64(AR10);
 u32 CE11_Lb=bool_add_const32_k(T1_15_L-bool_S1_64(EL14),R43_NEG_K15), CE11_Rb=bool_add_const32_k(T1_15_R-bool_S1_64(ER14),R43_NEG_K15);
 g_p1_AL11=AL11; g_p1_AR11=AR11; g_p1_T1_15_L=T1_15_L; g_p1_T1_15_R=T1_15_R; g_p1_T1_14_L=T1_14_L; g_p1_T1_14_R=T1_14_R;
 g_p1_T1_11_Lb=T1_11_Lb; g_p1_T1_11_Rb=T1_11_Rb; g_p1_CE11_Lb=CE11_Lb; g_p1_CE11_Rb=CE11_Rb;
 g_p1_o.cEL13=cEL13; g_p1_o.cER13=cER13; g_p1_o.cAL9=cEL13-T1_13_L; g_p1_o.cAR9=cER13-T1_13_R;
 g_p1_o.EL12_cL=bool_add_const32_k(T1_16_L-bool_S1_64(EL15)-(EL15&EL14),R43_NEG_K16L);
 g_p1_o.EL12_cR=bool_add_const32_k(T1_16_R-bool_S1_64(ER15)-(ER15&ER14),R43_NEG_K16R);
 g_p1_o.ne15L=~EL15; g_p1_o.ne15R=~ER15;
 g_p1_o.bA8L=bool_S0_64(AL11)+(AL11&AL10)-AL12; g_p1_o.bA8R=bool_S0_64(AR11)+(AR11&AR10)-AR12;
 g_p1_o.a1110xL=xL11_10; g_p1_o.a1110xR=xR11_10; g_p1_o.AL10=AL10; g_p1_o.AR10=AR10; g_p1_o.EL14=EL14; g_p1_o.ER14=ER14;
 g_p1_o.rhs16=bool_add_const32_k((T1_11_Rb-T1_11_Lb)-(CE11_Rb-CE11_Lb),R43_DW7P15);
 dfs_v6_0(P1_CS_INIT_V6,g_pre.w16_base,g_pre.w17_base);
}

LOCAL_NOINLINE void phase1_run_epoch(void) {
 u64 n_q_hi_ep=0ULL, n_p16_hi_ep=0ULL, n_p17_hi_ep=0ULL, n_ex1_hi_ep=0ULL, n_eq16_ep=0ULL, n_f15_lo11_ep=0ULL;
 u32 ep_open=1u;
 for (u32 sup=0u; sup<P1_EP_SUPER && ep_open!=0u && g_p1_n_f15<P1_CAP_F15 && g_win_emitted==0u; sup++) {
  for (u32 trp=0u; trp<P1_EP_TRIPLES && g_p1_n_f15<P1_CAP_F15 && g_win_emitted==0u; trp++) {
   if (n_q_hi_ep>=P1_EP_CAP_Q_HI || n_p16_hi_ep>=P1_EP_CAP_P16_HI || n_p17_hi_ep>=P1_EP_CAP_P17_HI ||
       n_ex1_hi_ep>=P1_EP_CAP_EX1_HI || n_eq16_ep>=P1_EP_CAP_EQ16 || n_f15_lo11_ep>=P1_EP_CAP_F15_LO11) { ep_open=0u; break; }
   g_p1_q_hi=0u; g_p1_p16_hi=0u; g_p1_p17_hi=0u; g_p1_ex1_hi=0u; g_p1_bat_eq16=0u; g_p1_bat_f15_lo11=0u;
   chacha20_block_512();
   g_p1_cc_0=g_rng_out_0; g_p1_cc_1=g_rng_out_1; g_p1_cc_2=g_rng_out_2; g_p1_cc_3=g_rng_out_3; g_p1_cc_4=g_rng_out_4; g_p1_cc_5=g_rng_out_5; g_p1_cc_6=g_rng_out_6; g_p1_cc_7=g_rng_out_7;
   g_p1_cc_8=g_rng_out_8; g_p1_cc_9=g_rng_out_9; g_p1_cc_10=g_rng_out_10; g_p1_cc_11=g_rng_out_11; g_p1_cc_12=g_rng_out_12; g_p1_cc_13=g_rng_out_13; g_p1_cc_14=g_rng_out_14; g_p1_cc_15=g_rng_out_15;
   chacha20_block_512();
   g_p1_cc_16=g_rng_out_0; g_p1_cc_17=g_rng_out_1; g_p1_cc_18=g_rng_out_2; g_p1_cc_19=g_rng_out_3; g_p1_cc_20=g_rng_out_4; g_p1_cc_21=g_rng_out_5; g_p1_cc_22=g_rng_out_6; g_p1_cc_23=g_rng_out_7;
   g_p1_cc_24=g_rng_out_8; g_p1_cc_25=g_rng_out_9; g_p1_cc_26=g_rng_out_10; g_p1_cc_27=g_rng_out_11; g_p1_cc_28=g_rng_out_12; g_p1_cc_29=g_rng_out_13; g_p1_cc_30=g_rng_out_14; g_p1_cc_31=g_rng_out_15;
   chacha20_block_512();
   g_p1_cc_32=g_rng_out_0; g_p1_cc_33=g_rng_out_1; g_p1_cc_34=g_rng_out_2; g_p1_cc_35=g_rng_out_3; g_p1_cc_36=g_rng_out_4; g_p1_cc_37=g_rng_out_5; g_p1_cc_38=g_rng_out_6; g_p1_cc_39=g_rng_out_7;
   g_p1_cc_40=g_rng_out_8; g_p1_cc_41=g_rng_out_9; g_p1_cc_42=g_rng_out_10; g_p1_cc_43=g_rng_out_11; g_p1_cc_44=g_rng_out_12; g_p1_cc_45=g_rng_out_13; g_p1_cc_46=g_rng_out_14; g_p1_cc_47=g_rng_out_15;
   bool_unpack_r43_outer_0(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_1(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_2(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_3(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_4(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_5(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_6(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_7(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_8(); phase1_eval_outer(); if (g_win_emitted!=0u) break;
   bool_unpack_r43_outer_9(); phase1_eval_outer();
   n_q_hi_ep+=(u64)g_p1_q_hi; n_p16_hi_ep+=(u64)g_p1_p16_hi; n_p17_hi_ep+=(u64)g_p1_p17_hi;
   n_ex1_hi_ep+=(u64)g_p1_ex1_hi; n_eq16_ep+=(u64)g_p1_bat_eq16; n_f15_lo11_ep+=(u64)g_p1_bat_f15_lo11;
  }
 }
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
 g_p1_n_f15=0ULL; g_win_eq14_iters=0ULL; g_win_emitted=0u;
 g_win_n_f14_roots=0ULL; g_win_n_eq13=0ULL; g_win_n_r12=0ULL; g_win_n_r11=0ULL; g_win_n_r10=0ULL; g_win_n_s3=0ULL; g_win_n_f8=0ULL;
 g_p1_q_lo=1u; g_p1_p16_lo=1u; g_p1_p17_lo=1u; g_p1_ex1_lo=1u;
 for (u32 ep=0u; ep<P1_WIN_EPOCHS && g_p1_n_f15<P1_CAP_F15 && g_win_emitted==0u; ep++) {
  phase1_run_epoch();
 }
 return (g_ncores>=R43_MAX_CORES)?1u:0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
 const u64 lim_hi=P1_G_WIN_HI, lim_lo=P1_G_WIN_LO;
 u64 hi=0ULL, lo=0ULL;
 while (hi<lim_hi || (hi==lim_hi && lo<lim_lo)) {
  if (phase1_run_window()) return 1u;
  lo++; if (lo==0ULL) hi++;
 }
 return (g_ncores>0u)?1u:0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: M_max=12 (ab=4) FORTRESS-3B CAMPBELL SHARED-DRAW ENGINE + A3 BOOLEAN
 * ========================================================================================== */
typedef struct { u32 hm, any; } chk12_res_t;
ALWAYS_INLINE u32 bool_chk_f7_exact(u32 w) {
 u32 c6=(w>>5u)&1u, c9=(w>>8u)&1u, c10=((w>>9u)&1u)&c9, c11=((w>>10u)&1u)|c10, c16=(w>>15u)&1u, k3=(c6^c10)^1u;
 u32 ok=(c6|((w>>6u)&1u))&(((w>>11u)&1u)|c11)&(c16|((w>>16u)&1u))&((w>>4u)&1u)&((w>>19u)&1u)&((w>>30u)&1u);
 ok&=(((w>>12u)&1u)^((w>>23u)&1u))&((((w>>22u)&1u)^((w>>26u)&1u))^1u)&((((w>>25u)&1u)^((w>>29u)&1u))^1u);
 u32 u2=(((w>>9u)&1u)^((w>>20u)&1u))^((w>>5u)&1u), u3=(((w>>10u)&1u)^((w>>21u)&1u))^((w>>6u)&1u);
 u32 u4=(((w>>11u)&1u)^((w>>22u)&1u))^((w>>7u)&1u), u6=(((w>>13u)&1u)^((w>>24u)&1u))^((w>>9u)&1u);
 u32 u7=(((w>>14u)&1u)^((w>>25u)&1u))^((w>>10u)&1u), u8=(((w>>15u)&1u)^((w>>26u)&1u))^((w>>11u)&1u);
 u32 u9=(((w>>16u)&1u)^((w>>27u)&1u))^((w>>12u)&1u), u13=(((w>>20u)&1u)^((w>>31u)&1u))^((w>>16u)&1u);
 u32 u20=(((w>>27u)&1u)^((w>>6u)&1u))^((w>>23u)&1u), u23=(((w>>9u)&1u)^((w>>26u)&1u))^1u;
 u32 u24=(((w>>31u)&1u)^((w>>10u)&1u))^((w>>27u)&1u), u25=(((w>>0u)&1u)^((w>>11u)&1u))^((w>>28u)&1u), u30=((w>>5u)&1u)^((w>>16u)&1u);
 ok&=(((u2|c9)^k3)^1u)&(((u3|k3)^c11)^1u)&(u4|c11)&(((u6|(c9^1u))^(c10^1u))^1u)&(((u7&(c10^1u))^(c11^1u))^1u);
 ok&=(((u8|(c11^1u))^c16)^1u)&(u9|c16)&(u13|c16)&(u20|c6)&(((u23&c9)^c10)^1u)&(((u24|c10)^c11)^1u)&(u25|c11)&(((u30|(c16^1u))^c6)^1u);
 return ok;
}
ALWAYS_INLINE chk12_res_t bool_pack12_any(u32 m0,u32 m1,u32 m2,u32 m3,u32 m4,u32 m5,u32 m6,u32 m7,u32 m8,u32 m9,u32 m10,u32 m11,u32 act_mask,u32 open_bit) {
 chk12_res_t R;
 u32 raw=m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u)|(m6<<6u)|(m7<<7u)|(m8<<8u)|(m9<<9u)|(m10<<10u)|(m11<<11u);
 R.hm=raw&act_mask; R.any=(R.hm!=0u)?open_bit:0u; return R;
}
LOCAL_NOINLINE u32 confirm_candidate_r43(blk16_t b0, state8_t cv1, u32 ci) {
 u32 a7L=g_c_S8_0[ci].v,a6=g_c_S8_1[ci].v,a5=g_c_S8_2[ci].v,a4=g_c_S8_3[ci].v;
 u32 e7L=g_c_S8_4[ci].v,e6=g_c_S8_5[ci].v,e5=g_c_S8_6[ci].v,e4=g_c_S8_7[ci].v;
 u32 w16_core=g_c_W16[ci].v, w17_core=g_c_W17[ci].v, c7_core=g_c_C7[ci].v;
 u32 a3=e7L-(a7L-S0(a6)-MAJ(a6,a5,a4)), a2=e6-(a6-S0(a5)-MAJ(a5,a4,a3));
 u32 a1=e5-(a5-S0(a4)-MAJ(a4,a3,a2)), a0=e4-(a4-S0(a3)-MAJ(a3,a2,a1));
 u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
 blk16_t ml, mr;
#define R43_BACK_STEP(rk,kval,tgt) do { u32 t2=S0(sa)+MAJ(sa,sb,sc), wr=((tgt)-t2)-sh-S1(se)-CH(se,sf,sg)-(kval); ml.w[(rk)]=wr; mr.w[(rk)]=wr; sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval)); } while(0)
 R43_BACK_STEP(0,SHA256_K_0,a0); R43_BACK_STEP(1,SHA256_K_1,a1); R43_BACK_STEP(2,SHA256_K_2,a2); R43_BACK_STEP(3,SHA256_K_3,a3);
 R43_BACK_STEP(4,SHA256_K_4,a4); R43_BACK_STEP(5,SHA256_K_5,a5); R43_BACK_STEP(6,SHA256_K_6,a6);
#undef R43_BACK_STEP
 u32 w7p=c7_core-cv1.w[0]; if (ds0_add(w7p,g_pre.dw7)!=g_pre.neg_dw15) return 0u;
 ml.w[7]=w7p; mr.w[7]=w7p+g_pre.dw7;
 ml.w[8]=g_c_WL_8[ci].v; mr.w[8]=g_c_WR_8[ci].v; ml.w[9]=g_c_WL_9[ci].v; mr.w[9]=g_c_WR_9[ci].v;
 ml.w[10]=g_c_WL_10[ci].v; mr.w[10]=g_c_WR_10[ci].v; ml.w[11]=g_c_WL_11[ci].v; mr.w[11]=g_c_WR_11[ci].v;
 ml.w[12]=g_c_WL_12[ci].v; mr.w[12]=ml.w[12]+g_pre.dw12; ml.w[13]=g_c_WL_13[ci].v; mr.w[13]=ml.w[13]+g_pre.dw13;
 ml.w[14]=g_c_WL_14[ci].v; mr.w[14]=ml.w[14]+g_pre.dw14; ml.w[15]=g_c_WL_15[ci].v; mr.w[15]=ml.w[15]+g_pre.dw15;
 u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0]; if (w16!=w16_core) return 0u;
 u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1]; if (w17!=w17_core) return 0u;
 u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2], dw18_k=w18^g_pre.w18_l;
 if ((dw18_k&~g_pre.k6_sup)!=0u) return 0u;
 if ((((dw18_k>>4u)^(dw18_k>>23u))&1u)!=0u || (((dw18_k>>2u)^(dw18_k>>21u))&1u)!=0u || (((dw18_k>>2u)^(dw18_k>>30u))&1u)!=0u) return 0u;
 u32 l0=g_c_L18_0[ci].v,l1=g_c_L18_1[ci].v,l2=g_c_L18_2[ci].v,l3=g_c_L18_3[ci].v,l4=g_c_L18_4[ci].v,l5=g_c_L18_5[ci].v,l6=g_c_L18_6[ci].v,l7=g_c_L18_7[ci].v;
 u32 t1_18v=l7+S1(l4)+CH(l4,l5,l6)+SHA256_K_18+w18, a18_v=t1_18v+S0(l0)+MAJ(l0,l1,l2), e18_v=l3+t1_18v;
 u32 t1_19v=l6+S1(e18_v)+CH(e18_v,l4,l5)+SHA256_K_19, ca_v=t1_19v+S0(a18_v)+MAJ(a18_v,l0,l1), ce_v=l2+t1_19v;
 u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];
 if (ds0_add(w19,B31_DK)!=(0u-g_pre.dw18) || ds1_add(w19,B31_DK)!=(0u-g_pre.dw14)) return 0u;
 if (((ca_v+w19)&g_pre.xa)!=g_pre.ring_apm || ((ce_v+w19)&g_pre.me4_2q)!=g_pre.ve4_2q) return 0u;
 if (g_macro_n_g1>=R43_CAP_G1_MACRO) return 0u;
 g_macro_n_g1++;
 state8_t hl=compress43_reg(cv1,ml), hr=compress43_reg(cv1,mr);
 u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
 if (diff!=0u) return 0u;
#define OUT_W(i) do { store_u32_be(&g_r43_out_m0[4u*(i)],b0.w[(i)]); store_u32_be(&g_r43_out_m1[4u*(i)],b0.w[(i)]); store_u32_be(&g_r43_out_m0[64u+4u*(i)],ml.w[(i)]); store_u32_be(&g_r43_out_m1[64u+4u*(i)],mr.w[(i)]); } while(0)
 OUT_W(0); OUT_W(1); OUT_W(2); OUT_W(3); OUT_W(4); OUT_W(5); OUT_W(6); OUT_W(7);
 OUT_W(8); OUT_W(9); OUT_W(10); OUT_W(11); OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
 g_r43_found=1u; return 1u;
}
LOCAL_NOINLINE u32 check_f7_hits_r43(blk16_t b0,u32 w15,u32 a43,u32 b43,u32 c43,u32 d43,u32 e43,u32 f43,u32 g43,u32 h43,u32 hm) {
 u32 s0_0=a43+SHA256_IV_0,s0_1=b43+SHA256_IV_1,s0_2=c43+SHA256_IV_2,s0_3=d43+SHA256_IV_3;
 u32 s0_4=e43+SHA256_IV_4,s0_5=f43+SHA256_IV_5,s0_6=g43+SHA256_IV_6,s0_7=h43+SHA256_IV_7;
 u32 s0_mj012=S0(s0_0)+MAJ(s0_0,s0_1,s0_2), c0_draw=s0_mj012+s0_7+S1(s0_4)+CH(s0_4,s0_5,s0_6)+SHA256_K_0, e0_draw=s0_3-s0_mj012;
 u32 s01_a=s0_0&s0_1, s01_x=s0_0^s0_1, s45_x=s0_4^s0_5, s6_k1=s0_6+SHA256_K_1;
 b0.w[15]=w15;
 state8_t cv1; cv1.w[0]=s0_0; cv1.w[1]=s0_1; cv1.w[2]=s0_2; cv1.w[3]=s0_3; cv1.w[4]=s0_4; cv1.w[5]=s0_5; cv1.w[6]=s0_6; cv1.w[7]=s0_7;
 u32 m_cur=hm;
 for (u32 ci=0u; ci<R43_MAX_CORES; ci++) {
  u32 bit=m_cur&1u; m_cur>>=1u;
  if (bit!=0u && g_macro_n_f7<R43_CAP_F7_MACRO) {
   g_macro_n_f7++; g_macro_f7_open=(u32)(g_macro_n_f7<R43_CAP_F7_MACRO);
   u32 a0_c=g_c_A0[ci].v, _w0=a0_c-c0_draw, _e0=a0_c+e0_draw;
   u32 _w1=g_c_A1MS0[ci].v-(s01_a^(s01_x&a0_c))-S1(_e0)-(s0_5^(_e0&s45_x))-s6_k1;
   u32 _w16d=g_c_W16B[ci].v+s0(_w1)+_w0;
   if (_w16d==0u && g_macro_n_w16<R43_CAP_W16_MACRO) { g_macro_n_w16++; if (confirm_candidate_r43(b0,cv1,ci)) return 1u; }
  }
 }
 return 0u;
}
LOCAL_NOINLINE u32 run_window_r43(u32 act_mask) {
 chacha20_block_512();
 blk16_t b0;
 b0.w[0]=g_rng_out_0; b0.w[1]=g_rng_out_1; b0.w[2]=g_rng_out_2; b0.w[3]=g_rng_out_3;
 b0.w[4]=g_rng_out_4; b0.w[5]=g_rng_out_5; b0.w[6]=g_rng_out_6; b0.w[7]=g_rng_out_7;
 b0.w[8]=g_rng_out_8; b0.w[9]=g_rng_out_9; b0.w[10]=g_rng_out_10; b0.w[11]=g_rng_out_11;
 b0.w[12]=g_rng_out_12; b0.w[13]=g_rng_out_13; b0.w[14]=g_rng_out_14;
 u32 w15_hi=g_rng_out_15&0xFFFF0000u; b0.w[15]=w15_hi;
 u32 a15=SHA256_IV_0,b15=SHA256_IV_1,c15=SHA256_IV_2,d15=SHA256_IV_3,e15=SHA256_IV_4,f15=SHA256_IV_5,g15=SHA256_IV_6,h15=SHA256_IV_7;
#define R43_H(i,k) sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[(i)],(k))
 R43_H(0,SHA256_K_0); R43_H(1,SHA256_K_1); R43_H(2,SHA256_K_2); R43_H(3,SHA256_K_3); R43_H(4,SHA256_K_4);
 R43_H(5,SHA256_K_5); R43_H(6,SHA256_K_6); R43_H(7,SHA256_K_7); R43_H(8,SHA256_K_8); R43_H(9,SHA256_K_9);
 R43_H(10,SHA256_K_10); R43_H(11,SHA256_K_11); R43_H(12,SHA256_K_12); R43_H(13,SHA256_K_13); R43_H(14,SHA256_K_14);
#undef R43_H
 u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+SHA256_K_15+w15_hi;
 u32 a16_base=t1_15_base+S0(a15)+MAJ(a15,b15,c15), e16_base=d15+t1_15_base;
 u32 hw16=s1(b0.w[14])+b0.w[9]+s0(b0.w[1])+b0.w[0], c17=b0.w[10]+s0(b0.w[2])+b0.w[1];
 u32 hw18=s1(hw16)+b0.w[11]+s0(b0.w[3])+b0.w[2], c19=b0.w[12]+s0(b0.w[4])+b0.w[3];
 u32 hw20=s1(hw18)+b0.w[13]+s0(b0.w[5])+b0.w[4], hw20_k20=hw20+SHA256_K_20, c21=b0.w[14]+s0(b0.w[6])+b0.w[5];
 u32 c22p=w15_hi+s1(hw20)+s0(b0.w[7])+b0.w[6], c23=hw16+s0(b0.w[8])+b0.w[7], c24=s0(b0.w[9])+b0.w[8];
 u32 c25=hw18+s0(b0.w[10])+b0.w[9], c26=s0(b0.w[11])+b0.w[10], c27=hw20+s0(b0.w[12])+b0.w[11];
 u32 c28=s0(b0.w[13])+b0.w[12], c29=s0(b0.w[14])+b0.w[13], s0_w16p=s0(hw16)+w15_hi, s0_w18=s0(hw18), s0_w20=s0(hw20);
 u32 c_r16=g15+SHA256_K_16+hw16, c_r17=f15+SHA256_K_17+c17, c_r18=e15+SHA256_K_18+hw18;
 u32 a15_xor_b15=a15^b15, e15_xor_f15=e15^f15;
 u32 c7b_0=g_c_C7B[0u].v;
 u32 c7b_1=g_c_C7B[1u].v;
 u32 c7b_2=g_c_C7B[2u].v;
 u32 c7b_3=g_c_C7B[3u].v;
 u32 c7b_4=g_c_C7B[4u].v;
 u32 c7b_5=g_c_C7B[5u].v;
 u32 c7b_6=g_c_C7B[6u].v;
 u32 c7b_7=g_c_C7B[7u].v;
 u32 c7b_8=g_c_C7B[8u].v;
 u32 c7b_9=g_c_C7B[9u].v;
 u32 c7b_10=g_c_C7B[10u].v;
 u32 c7b_11=g_c_C7B[11u].v;
 for (u32 cvi=0u; cvi<R43_WIN_DRAWS; cvi++) {
 u32 w15=bool_concat_hi16_lo16(w15_hi,cvi);
 u32 a16=bool_add_u32_u16(a16_base,cvi), e16=bool_add_u32_u16(e16_base,cvi), xab16=a16^a15;
 u32 t1_16=c_r16+S1(e16)+(f15^(e16&e15_xor_f15)), t2_16=S0(a16)+((xab16&a15_xor_b15)^a15);
 u32 a17=t1_16+t2_16, e17=c15+t1_16;
 u32 s1_w15=bool_s1_54(w15), w17=s1_w15+c17; u32 t1_17=c_r17+s1_w15+S1(e17)+CH(e17,e16,e15), xab17=a17^a16, t2_17=S0(a17)+((xab17&xab16)^a16), a18=t1_17+t2_17, e18=b15+t1_17;
 u32 t1_18=c_r18+S1(e18)+CH(e18,e17,e16), xab18=a18^a17, t2_18=S0(a18)+((xab18&xab17)^a17), a19=t1_18+t2_18, e19=a15+t1_18;
 u32 w19=bool_s1_54(w17)+c19; u32 t1_19=e16+S1(e19)+bool_add_const32_k(CH(e19,e18,e17),SHA256_K_19)+w19, xab19=a19^a18, t2_19=S0(a19)+((xab19&xab18)^a18), a20=t1_19+t2_19, e20=a16+t1_19;
 u32 t1_20=e17+S1(e20)+CH(e20,e19,e18)+hw20_k20, xab20=a20^a19, t2_20=S0(a20)+((xab20&xab19)^a19), a21=t1_20+t2_20, e21=a17+t1_20;
 u32 w21=bool_s1_54(w19)+c21; u32 t1_21=e18+S1(e21)+bool_add_const32_k(CH(e21,e20,e19),SHA256_K_21)+w21, xab21=a21^a20, t2_21=S0(a21)+((xab21&xab20)^a20), a22=t1_21+t2_21, e22=a18+t1_21;
 u32 w22=bool_add_u32_u16(c22p,cvi); u32 t1_22=e19+S1(e22)+bool_add_const32_k(CH(e22,e21,e20),SHA256_K_22)+w22, xab22=a22^a21, t2_22=S0(a22)+((xab22&xab21)^a21), a23=t1_22+t2_22, e23=a19+t1_22;
 u32 w23=bool_s1_54(w21)+c23; u32 t1_23=e20+S1(e23)+bool_add_const32_k(CH(e23,e22,e21),SHA256_K_23)+w23, xab23=a23^a22, t2_23=S0(a23)+((xab23&xab22)^a22), a24=t1_23+t2_23, e24=a20+t1_23;
 u32 w24=bool_s1_54(w22)+w17+c24; u32 t1_24=e21+S1(e24)+bool_add_const32_k(CH(e24,e23,e22),SHA256_K_24)+w24, xab24=a24^a23, t2_24=S0(a24)+((xab24&xab23)^a23), a25=t1_24+t2_24, e25=a21+t1_24;
 u32 w25=bool_s1_54(w23)+c25; u32 t1_25=e22+S1(e25)+bool_add_const32_k(CH(e25,e24,e23),SHA256_K_25)+w25, xab25=a25^a24, t2_25=S0(a25)+((xab25&xab24)^a24), a26=t1_25+t2_25, e26=a22+t1_25;
 u32 w26=bool_s1_54(w24)+w19+c26; u32 t1_26=e23+S1(e26)+bool_add_const32_k(CH(e26,e25,e24),SHA256_K_26)+w26, xab26=a26^a25, t2_26=S0(a26)+((xab26&xab25)^a25), a27=t1_26+t2_26, e27=a23+t1_26;
 u32 w27=bool_s1_54(w25)+c27; u32 t1_27=e24+S1(e27)+bool_add_const32_k(CH(e27,e26,e25),SHA256_K_27)+w27, xab27=a27^a26, t2_27=S0(a27)+((xab27&xab26)^a26), a28=t1_27+t2_27, e28=a24+t1_27;
 u32 w28=bool_s1_54(w26)+w21+c28; u32 t1_28=e25+S1(e28)+bool_add_const32_k(CH(e28,e27,e26),SHA256_K_28)+w28, xab28=a28^a27, t2_28=S0(a28)+((xab28&xab27)^a27), a29=t1_28+t2_28, e29=a25+t1_28;
 u32 w29=bool_s1_54(w27)+w22+c29; u32 t1_29=e26+S1(e29)+bool_add_const32_k(CH(e29,e28,e27),SHA256_K_29)+w29, xab29=a29^a28, t2_29=S0(a29)+((xab29&xab28)^a28), a30=t1_29+t2_29, e30=a26+t1_29;
 u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+b0.w[14]; u32 t1_30=e27+S1(e30)+bool_add_const32_k(CH(e30,e29,e28),SHA256_K_30)+w30, xab30=a30^a29, t2_30=S0(a30)+((xab30&xab29)^a29), a31=t1_30+t2_30, e31=a27+t1_30;
 u32 w31=bool_s1_54(w29)+w24+bool_add_u32_u16(s0_w16p,cvi); u32 t1_31=e28+S1(e31)+bool_add_const32_k(CH(e31,e30,e29),SHA256_K_31)+w31, xab31=a31^a30, t2_31=S0(a31)+((xab31&xab30)^a30), a32=t1_31+t2_31, e32=a28+t1_31;
 u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17)+hw16; u32 t1_32=e29+S1(e32)+bool_add_const32_k(CH(e32,e31,e30),SHA256_K_32)+w32, xab32=a32^a31, t2_32=S0(a32)+((xab32&xab31)^a31), a33=t1_32+t2_32, e33=a29+t1_32;
 u32 w33=bool_s1_54(w31)+w26+s0_w18+w17; u32 t1_33=e30+S1(e33)+bool_add_const32_k(CH(e33,e32,e31),SHA256_K_33)+w33, xab33=a33^a32, t2_33=S0(a33)+((xab33&xab32)^a32), a34=t1_33+t2_33, e34=a30+t1_33;
 u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19)+hw18; u32 t1_34=e31+S1(e34)+bool_add_const32_k(CH(e34,e33,e32),SHA256_K_34)+w34, xab34=a34^a33, t2_34=S0(a34)+((xab34&xab33)^a33), a35=t1_34+t2_34, e35=a31+t1_34;
 u32 w35=bool_s1_54(w33)+w28+s0_w20+w19; u32 t1_35=e32+S1(e35)+bool_add_const32_k(CH(e35,e34,e33),SHA256_K_35)+w35, xab35=a35^a34, t2_35=S0(a35)+((xab35&xab34)^a34), a36=t1_35+t2_35, e36=a32+t1_35;
 u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21)+hw20; u32 t1_36=e33+S1(e36)+bool_add_const32_k(CH(e36,e35,e34),SHA256_K_36)+w36, xab36=a36^a35, t2_36=S0(a36)+((xab36&xab35)^a35), a37=t1_36+t2_36, e37=a33+t1_36;
 u32 w37=bool_s1_54(w35)+w30+bool_s0_61(w22)+w21; u32 t1_37=e34+S1(e37)+bool_add_const32_k(CH(e37,e36,e35),SHA256_K_37)+w37, xab37=a37^a36, t2_37=S0(a37)+((xab37&xab36)^a36), a38=t1_37+t2_37, e38=a34+t1_37;
 u32 w38=bool_s1_54(w36)+w31+bool_s0_61(w23)+w22; u32 t1_38=e35+S1(e38)+bool_add_const32_k(CH(e38,e37,e36),SHA256_K_38)+w38, xab38=a38^a37, t2_38=S0(a38)+((xab38&xab37)^a37), a39=t1_38+t2_38, e39=a35+t1_38;
 u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23; u32 t1_39=e36+S1(e39)+bool_add_const32_k(CH(e39,e38,e37),SHA256_K_39)+w39, xab39=a39^a38, t2_39=S0(a39)+((xab39&xab38)^a38), a40=t1_39+t2_39, e40=a36+t1_39;
 u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24; u32 t1_40=e37+S1(e40)+bool_add_const32_k(CH(e40,e39,e38),SHA256_K_40)+w40, xab40=a40^a39, t2_40=S0(a40)+((xab40&xab39)^a39), a41=t1_40+t2_40, e41=a37+t1_40;
 u32 w41=bool_s1_54(w39)+w34+bool_s0_61(w26)+w25; u32 t1_41=e38+S1(e41)+bool_add_const32_k(CH(e41,e40,e39),SHA256_K_41)+w41, xab41=a41^a40, t2_41=S0(a41)+((xab41&xab40)^a40), a42=t1_41+t2_41, e42=a38+t1_41;
 u32 w42=bool_s1_54(w40)+w35+bool_s0_61(w27)+w26; u32 t1_42=e39+S1(e42)+bool_add_const32_k(CH(e42,e41,e40),SHA256_K_42)+w42, xab42=a42^a41, t2_42=S0(a42)+((xab42&xab41)^a41), a43=t1_42+t2_42;
 u32 m0=bool_chk_f7_exact(c7b_0-a43), m1=bool_chk_f7_exact(c7b_1-a43), m2=bool_chk_f7_exact(c7b_2-a43), m3=bool_chk_f7_exact(c7b_3-a43);
 u32 m4=bool_chk_f7_exact(c7b_4-a43), m5=bool_chk_f7_exact(c7b_5-a43), m6=bool_chk_f7_exact(c7b_6-a43), m7=bool_chk_f7_exact(c7b_7-a43);
 u32 m8=bool_chk_f7_exact(c7b_8-a43), m9=bool_chk_f7_exact(c7b_9-a43), m10=bool_chk_f7_exact(c7b_10-a43), m11=bool_chk_f7_exact(c7b_11-a43);
 chk12_res_t chk=bool_pack12_any(m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,m10,m11,act_mask,g_macro_f7_open);
 if (chk.any) { u32 e43=a39+t1_42; if (check_f7_hits_r43(b0,w15,a43,a42,a41,a40,e43,e42,e41,e40,chk.hm)) return 1u; }
 }
 return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r43(void) {
 const u64 lim_hi=R43_G_WIN_HI, lim_lo=R43_G_WIN_LO;
 u64 hi=0ULL, lo=0ULL;
 u32 act_mask=0u;
 if (0u < g_ncores) act_mask |= (1u << 0u);
 if (1u < g_ncores) act_mask |= (1u << 1u);
 if (2u < g_ncores) act_mask |= (1u << 2u);
 if (3u < g_ncores) act_mask |= (1u << 3u);
 if (4u < g_ncores) act_mask |= (1u << 4u);
 if (5u < g_ncores) act_mask |= (1u << 5u);
 if (6u < g_ncores) act_mask |= (1u << 6u);
 if (7u < g_ncores) act_mask |= (1u << 7u);
 if (8u < g_ncores) act_mask |= (1u << 8u);
 if (9u < g_ncores) act_mask |= (1u << 9u);
 if (10u < g_ncores) act_mask |= (1u << 10u);
 if (11u < g_ncores) act_mask |= (1u << 11u);
 while (hi<lim_hi || (hi==lim_hi && lo<lim_lo)) {
  g_macro_n_f7=0u; g_macro_n_w16=0u; g_macro_n_g1=0u; g_macro_f7_open=1u;
  for (u32 kw=0u; kw<R43_K_MACRO; kw++) { if (run_window_r43(act_mask)) return 1u; }
  lo++; if (lo==0ULL) hi++;
 }
 return 0u;
}
u32 r43_r43p7_v6_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7) {
 if (!preprocess_select_path_and_witness(&g_pre)) return 0u;
 u32 spec_bad=(g_pre.neg_kw19l^R43_NEG_KW19L)|(g_pre.neg_kw19r^R43_NEG_KW19R)|(g_pre.neg_kw18l^R43_NEG_KW18L)|(g_pre.neg_kw18r^R43_NEG_KW18R)|(g_pre.neg_k17l^R43_NEG_K17L)|(g_pre.neg_k17r^R43_NEG_K17R)|(g_pre.neg_k16l^R43_NEG_K16L)|(g_pre.neg_k16r^R43_NEG_K16R)|(g_pre.neg_k15^R43_NEG_K15)|(g_pre.dw7p15^R43_DW7P15);
 if (spec_bad!=0u) return 0u;
 chacha20_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
 g_ncores=0u; g_r43_found=0u;
 if (!phase1_collect_routeB_cores()) return 0u;
 return phase2_online_r43();
}
```

